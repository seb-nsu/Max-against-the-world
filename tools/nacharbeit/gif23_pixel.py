"""Paket P23 (22.12.2026): Sebastians Gemini-Chat-GIFs zu Nr. 74–83 der GIF-Liste im Spielraster.

Moderwort und Pixel (74, 81–83): Die GIFs entstanden aus den Spielfiguren selbst (Vorlagen = Sprite vergrößert auf
Magenta) und lassen sich direkt zurückrechnen: gleiches Raster wie die Vorlage, Figurenpalette, Umriss in
Umrissfarbe. Wo sich ein GIF-Bild nicht vom Anfangs- oder Endbild unterscheidet, gelten die gezeichneten Pixel der
Spielpose (misch).

Oma, Opa und Orakel-Oma (75–80): Zurückgerechnet wirkten Gesicht, Brille und Jacke verwaschen. Darum geben die GIFs
hier nur den Ablauf vor. Die Bilder kommen aus PixelLab (animate_image_pixminimax, Anfang und Ende festgehalten)
zwischen gezeichneten Zielposen, die den Kopf aus dem Stand tragen. Fertige Abläufe: pl23_<name>.png.

Zwei Schritte:
1. --quellen <ordner>: rechnet aus den GIFs (<ordner>/74_….gif …) fertige Streifen quellen/stufe_c/g23_<fid>_<anim>.png
   (Poses aus dem Git-Stand BASIS). Nur nötig, wenn sich Auswahl oder Rechnung ändert.
2. ohne Angabe: setzt die Streifen in die Bögen, verbreitert Zellen und schreibt die Folgen. Wiederholbar, arbeitet auf
   dem Arbeitsstand (nach dem Merge anderer Pakete einfach neu laufen lassen).

Aufruf: python3 tools/nacharbeit/gif23_pixel.py [--quellen ORDNER [figur_animation …]]
Danach: python3 tools/schritt.py, python3 tools/stand_masse.py, python3 tools/alles_pruefen.py --erzeugen
"""
import io
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import opa_socken  # noqa: E402
import stufe_c as sc  # noqa: E402

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
BASIS = "9bd1e1f4"   # PR 150 (neuer Oma-Stand, Opa-Farben): daraus kommen die Spielposen für die Streifen
UMRISS = np.array(sc.UMRISS[:3])
ROT = (255, 0, 68)   # Pixels Halsband
ACHT = np.ones((3, 3), bool)
RAND = {"moderwort": 8, "oma": 20, "opa": 0, "orakel_oma": 16, "pixel": 0}   # Zelle links und rechts breiter (px)
ZELLE = {"moderwort": 230, "oma": 174, "opa": 228, "orakel_oma": 175, "pixel": 164}   # Bildbreite in den g23-Streifen
# Nr: (Figur, Animation, Vergrößerung der Vorlage, Lage des GIF zur Vorlage: Maßstab, dx, dy in GIF-Pixeln)
GIFS = {
    74: ("moderwort", "zaubern", 4, (1.01, 0, 2)),
    81: ("pixel", "fauchen", 6, (1.0, 0, 2)),
    82: ("pixel", "springen", 5, (1.01, 0, 3)),
    83: ("pixel", "gehen_vorn", 7, (1.01, 0, 2)),
}


# ---------------------------------------------------------------- Schritt 1: GIF -> Streifen

def _git(pfad):
    return subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:{pfad}"], capture_output=True, check=True).stdout


def posen(fid, an, nur_figur=True):
    """Gezeichnete Bilder einer Animation aus BASIS in der verbreiterten Zelle."""
    d = json.loads(_git(f"game/daten/figuren/{fid}.json"))
    im = np.asarray(Image.open(io.BytesIO(_git(f"game/grafik/figuren/{fid}.png"))).convert("RGBA"))
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    a, p = d["animationen"][an], RAND[fid]
    aus = []
    for k in range(a["von"], a["von"] + a["bilder"]):
        c = im[k // sp * h:(k // sp + 1) * h, k % sp * w:(k % sp + 1) * w].copy()
        c[c[..., 3] < 128] = 0
        c = np.pad(c, ((0, 0), (p, p), (0, 0)))
        aus.append(groesste(c) if nur_figur else c)
    return aus


def groesste(c):
    lab, n = ndimage.label(c[..., 3] > 0, ACHT)
    if n > 1:
        c = c.copy()
        c[lab != 1 + int(np.argmax(ndimage.sum(c[..., 3] > 0, lab, range(1, n + 1))))] = 0
    return c


def palette(bilder):
    return np.unique(np.concatenate([p[p[..., 3] > 0][:, :3] for p in bilder]), axis=0)


def figur_maske(f):
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    m = ~((np.minimum(r, b) - g > 95) & (r > 150) & (b > 150))   # Magenta
    return m


def raster(f, z, lage, W, H, pal, oben=0):
    """GIF-Bild auf die Zelle: je Spielpixel 16 Proben, etwas dunkler als der Median (Linien bleiben), Palette.
    Gibt (Bild, mittlere GIF-Farbe je Spielpixel) zurück."""
    s, dx, dy = lage
    n, H2 = 4, H + oben
    m = figur_maske(f)
    u = (np.arange(W * n) + .5) / n * z + (1920 - W * z) / 2
    v = (np.arange(H2 * n) + .5) / n * z + 980 - H2 * z
    X = np.clip(((u / 3 - 320) * s + 320 + dx).astype(int), 0, 639)
    Y = np.clip(((v / 3 - 326) * s + 326 + dy).astype(int), 0, 359)
    c = f[Y[:, None], X[None]].reshape(H2, n, W, n, 3).transpose(0, 2, 1, 3, 4).reshape(H2, W, n * n, 3)
    a = m[Y[:, None], X[None]].reshape(H2, n, W, n).transpose(0, 2, 1, 3).reshape(H2, W, n * n)
    zahl = a.sum(-1)
    da, zahl1 = zahl >= n * n // 2, np.maximum(zahl, 1)
    mittel = (c * a[..., None]).sum(2) / zahl1[..., None]
    hell = np.where(a, c.sum(-1), 9999)
    ziel = np.take_along_axis(np.sort(hell, -1), ((zahl1 - 1) * 3 // 8)[..., None], -1)
    i = np.abs(hell - ziel).argmin(-1)
    wahl = np.take_along_axis(c, i[..., None, None].repeat(3, -1), 2)[:, :, 0][da]
    d = (((wahl[:, None] - pal[None].astype(int)) ** 2) * np.array([2, 4, 3])).sum(-1)
    o = np.zeros((H2, W, 4), np.uint8)
    o[da, :3] = pal[d.argmin(1)]
    o[da, 3] = 255
    o = umriss(groesste(o))
    return o, np.where(o[..., 3:] > 0, mittel, -999)


def umriss(o):
    """Am Rand mischt das GIF Magenta in die Linie: Randpixel bekommen die Umrissfarbe, außer hellen Flächen, die
    auch innen so hell sind (weiße Pfoten, Klinge)."""
    a = o[..., 3] > 0
    innen = ndimage.binary_erosion(a, ACHT, border_value=1)
    rand = a & ~ndimage.binary_erosion(a, border_value=1)
    _, (iy, ix) = ndimage.distance_transform_edt(~innen, return_indices=True)
    nb, eig = o[iy, ix, :3].astype(int), o[..., :3].astype(int)
    hell = (np.abs(nb - eig).sum(-1) < 40) & (eig.sum(-1) > 560)
    o[rand & ~hell, :3] = UMRISS
    return o


def ruhig(o):
    """Einzelne Streupixel in Flächen auf die Farbe der Mehrheit ringsum setzen (nur zwischen ähnlichen Tönen)."""
    n = o.copy()
    a = o[..., 3] > 0
    code = np.where(a, (o[..., 0].astype(int) << 16) | (o[..., 1].astype(int) << 8) | o[..., 2], -1)
    H, W = a.shape
    for y, x in zip(*np.nonzero(ndimage.binary_erosion(a, ACHT))):
        um = code[y - 1:y + 2, x - 1:x + 2].ravel()
        if (um == code[y, x]).sum() > 2:
            continue
        w, z = np.unique(um, return_counts=True)
        f = int(w[z.argmax()])
        neu = np.array([f >> 16, f >> 8 & 255, f & 255])
        fremd = np.abs(neu - o[y, x, :3].astype(int)).sum()
        if z.max() >= 5 and fremd < 130 or z.max() >= 7:
            n[y, x, :3] = neu
    return n


def gleich(m, ref, schwelle):
    """Wo das GIF-Bild aussieht wie das Bezugsbild (Rauschen und Zittern bis 12 px Fläche zählen nicht)."""
    d = np.abs(m - ref).max(-1) > schwelle
    d |= ndimage.binary_closing(d)
    lab, n = ndimage.label(d, ACHT)
    if n:
        d &= ~np.isin(lab, 1 + np.nonzero(ndimage.sum(d, lab, range(1, n + 1)) < 12)[0])
    return ~ndimage.binary_dilation(ndimage.binary_opening(d, np.ones((2, 2))))


def misch(bild, bezug=(), schwelle=34):
    """bezug: [(mittlere GIF-Farbe des Bezugsbilds, gezeichnete Pose)]; dort, wo beides gleich aussieht, die Pose."""
    c, m = bild
    o, fest = ruhig(c), np.zeros(c.shape[:2], bool)
    for rm, pose in bezug:
        g = gleich(m, rm, schwelle) & ~fest
        o[g] = pose[g]
        fest |= g
    return luecken(groesste(o))


def luecken(o):
    a = o[..., 3] > 0
    lab, n = ndimage.label(ndimage.binary_fill_holes(a) & ~a)
    _, (iy, ix) = ndimage.distance_transform_edt(~a, return_indices=True)
    for j in range(1, n + 1):
        g = lab == j
        if g.sum() <= 6:
            o[g] = o[iy[g], ix[g]]
    return o


def stueck(name, w=None):
    """Zusatzbild aus quellen/stufe_c; mit w als Streifen in Zellen dieser Breite."""
    c = np.asarray(Image.open(QUELLEN / f"{name}.png").convert("RGBA")).copy()
    return c if w is None else [c[:, i:i + w].copy() for i in range(0, c.shape[1], w)]


def pixellab(name, w, pal, *nr):
    """Übergangsbilder aus PixelLab (Streifen mit 9 Bildern, 0 = Anfang) auf die Palette."""
    aus = []
    for i in nr:
        c = stueck(name, w)[i]
        a = c[..., 3] > 127
        d = ((c[a][:, None, :3].astype(int) - pal[None].astype(int)) ** 2).sum(-1)
        c[a, :3] = pal[d.argmin(1)]
        c[a, 3] = 255
        c[~a] = 0
        aus.append(luecken(groesste(c)))
    return aus


def kopf(c, quelle, unten, dx=0, dy=0):
    """Gezeichneter Kopf (Zeilen bis unten) aus quelle an die Stelle des verschmierten GIF-Kopfs. Die Lage kommt aus
    der Deckung der Silhouetten (±7 px), dx/dy verschieben zusätzlich. Hand oder Stab neben dem Kopf bleiben."""
    a = c[:unten, :, 3] > 0
    k = quelle.copy()
    k[unten:] = 0
    _, x, y = min((int((a ^ (sc.schieben(k, x, y)[:unten, :, 3] > 0)).sum()) + abs(x) + abs(y), x, y)
                  for x in range(-7, 8) for y in range(-7, 8))
    k = sc.schieben(k, x + dx, y + dy)
    da = k[..., 3] > 0
    weg = ndimage.binary_dilation(da, ACHT, iterations=4)
    weg[unten + y + dy:] = False
    n = c.copy()
    n[weg] = 0
    n[da] = k[da]
    return luecken(groesste(n))


def lade(ordner, nr, *pal_aus, oben=0):
    fid, an, z, lage = GIFS[nr]
    pf = next(Path(ordner).glob(f"{nr}_*.gif"))
    alle = [np.asarray(f.convert("RGB")).astype(np.int32) for f in ImageSequence.Iterator(Image.open(pf))]
    H, W = pal_aus[0].shape[:2]
    pal = palette(pal_aus)
    return [raster(f, z, lage, W, H, pal, oben) for f in alle], pal


def _zauberhand(c):
    """Hand ohne rote und violette Punkte (Schatten in Hautfarbe), übrige rote Umrisspunkte dunkel, Stab dunkel."""
    c = c.copy()
    haut = (c[..., :3] == (186, 200, 175)).all(-1)
    lab, _ = ndimage.label(haut, ACHT)
    haut &= np.isin(lab, np.unique(lab[:, 142:]))   # nur die Hand, nicht Gesicht und Brust
    haut[:, :138] = False
    hand = ndimage.binary_closing(np.pad(haut, 4), ACHT, iterations=3)[4:-4, 4:-4]
    if haut.any():
        hand |= ndimage.binary_dilation(hand, ACHT) & (np.arange(c.shape[1])[None] > np.nonzero(haut)[1].min() + 6)
    for farbe in ((115, 62, 57), (118, 66, 122), (158, 98, 162), (150, 148, 165), (190, 188, 202)):
        c[hand & (c[..., :3] == farbe).all(-1), :3] = (150, 159, 145)
    rot = (c[..., :3] == (115, 62, 57)).all(-1)
    rot[:46, :142] = False   # Auge
    c[rot, :3] = (62, 39, 49)
    if haut.any():
        stab = (c[..., :3] == (62, 39, 49)).all(-1)
        stab[:, :int(np.nonzero(haut)[1].max()) - 1] = False
        c[stab, :3] = (24, 20, 37)
    return c


def _funke(c, zeigt):
    """Stern am Stab heller als der Mantel, damit er im dunklen Raum auffällt."""
    c = c.copy()
    neu = (c != zeigt).any(-1) & (c[..., 3] > 0)
    neu[:, :199] = False   # links davon ist der Stab
    for alt, hell in (((158, 98, 162), (236, 234, 228)), ((118, 66, 122), (214, 150, 218)), ((62, 39, 49), (158, 98, 162))):
        c[neu & (c[..., :3] == alt).all(-1), :3] = hell
    return c


def moderwort_zaubern(o):
    stand, _, zeigt, funke = posen("moderwort", "zaubern", nur_figur=False)
    zeigt = groesste(zeigt)
    G, _ = lade(o, 74, stand, zeigt)
    b = [(G[0][1], stand), (G[29][1], zeigt)]
    aus = [misch(G[i], b) for i in (6, 7, 8, 9, 10, 11, 12, 13, 14, 22, 23)]
    # Der Kopf bewegt sich im GIF nicht, nur die Augenringe flackern: gezeichneter Kopf aus dem Stand
    gesicht = groesste(stand)[..., 3] > 0
    gesicht[46:] = False
    for c in aus:
        c[gesicht] = stand[gesicht]
    return [stand] + [_zauberhand(c) for c in aus + [zeigt]] + [_zauberhand(_funke(funke, zeigt))]


def oma_stand():
    """Neuer Stand aus PR 150: naher Arm angewinkelt, Tasche am Riemen in der Armbeuge."""
    return posen("oma", "idle")[0]


def _haar_ruhig(c):
    """Dunkle Strähnen in Omas Haar so zart wie im Stand: Schattenfarbe statt Umrissfarbe."""
    c = c.copy()
    haar = ((c[..., :3] == (149, 155, 174)).all(-1) | (c[..., :3] == (118, 126, 145)).all(-1)) & (c[..., 3] > 0)
    haar[60:] = False
    for farbe in ((40, 61, 63), (16, 6, 13)):
        lab, n = ndimage.label((c[..., :3] == farbe).all(-1) & (c[..., 3] > 0), ACHT)
        for k in range(1, n + 1):
            t = lab == k
            if t[60:].any() or t.sum() > 25:
                continue
            ring = ndimage.binary_dilation(t, ACHT) & ~t
            if haar[ring].mean() > 0.6:
                c[t, :3] = (118, 126, 145)
    return c


def oma_arme_verschraenken(o):
    _, zu = posen("oma", "arme_verschraenken")
    arm = oma_stand()
    pal, w = palette([zu, arm]), arm.shape[1]
    v = pixellab("pl23_oma_verschraenken", w, pal, 1, 2, 3, 4)
    v = [kopf(v[0], arm, 50)] + [kopf(c, zu, 50) for c in v[1:]]   # PixelLab lässt Oma zwischendurch lachen
    return [arm, v[0]] + [_haar_ruhig(_brille(c, d)) for c, d in zip(v[1:] + [zu], ((-3, 0), (-1, 0), (-1, 0), (-1, 0)))]


def _streifen(name, fid, *ans, vor="pl23"):
    """Fertiger Ablauf aus PixelLab samt gezeichneten Zielposen, auf die Palette der Spielposen gebracht."""
    pal = palette([p for an in ans for p in posen(fid, an)])
    w = ZELLE[fid]
    b = pixellab(f"{vor}_{name}", w, pal, *range(stueck(f"{vor}_{name}").shape[1] // w))
    return [b[0]] + [umriss(c) for c in b[1:]]   # PixelLab setzt einzelne bunte Pixel in die Außenlinie


def _brille(c, lage=None):
    """Omas Brille samt Auge genau wie im Stand; ohne lage (dx, dy) wird die Stelle durch Vergleich gesucht."""
    st = oma_stand()
    y0, y1, x0, x1 = 27, 39, 103, 118   # bis unter die Nase
    muster = st[y0:y1, x0:x1]
    if lage is None:
        _, dy, dx = min((int(np.abs(c[y0 + y:y1 + y, x0 + x:x1 + x].astype(int) - muster).sum()), y, x)
                        for y in range(-3, 9) for x in range(-4, 16))
    else:
        dx, dy = lage
    c = c.copy()
    c[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = muster
    c[y0 + dy:y1 + dy, x1 + dx:x1 + dx + 5] = 0   # Reste der alten Nasenspitze
    if lage is not None:   # strenge Pose: Striche der alten Brille über dem Bügel
        alt = c[y0 + dy - 2:y0 + dy + 2, x0 + dx - 8:x0 + dx]
        alt[(alt[..., 3] > 0) & (alt[..., :3].astype(int).sum(-1) < 300), :3] = HANDFARBEN["r"]
    return c


def oma_zeigefinger(_):
    b = _streifen("oma_zeigefinger", "oma", "idle", "zeigefinger")
    return [b[0]] + [_brille(c) for c in b[1:]]


# Flache Hand mit Fingern: r Haut, T Schatten, t Fingerlinie, H Umriss
HAND = """
  HHHHHH
HHrrrrrrHHHH
rrrrrrrrrrrrHHHH
rrrrrrrrrrrrrrrrHH
rrrrrrrttttttrrrrrH
rrrrrrrrrrrrrttttHHHH
rrrrrrrttttrrrrrrrrrrH
TrrrrrrrrrrtttttHHHHH
HTrrrrrrttrrrrrrTH
 HHTrrrrrrHTTTTTH
   HHTTTTH HHHHH
     HHHH
""".strip("\n").split("\n")
HANDFARBEN = {"r": (242, 193, 167), "T": (181, 132, 126), "t": (96, 60, 50), "H": (38, 43, 68)}
# Bild: (x, y) des Handgelenks, ab welcher Zeile die Pixel des Bilds (Messer, vordere Hand) vor der Hand liegen
HAND_LAGE = {4: (130, 91, 102), 5: (131, 92, 95), 6: (133, 92, 97), 7: (132, 92, 102), 8: (132, 92, 103), 9: (130, 91, 103)}


# Fingerlinien in der Hand am Messer: Bild -> [(x, y oben, Länge, Schritt nach rechts je Zeile)]
FINGER = {1: [(107, 95, 3, 0), (110, 94, 4, 0)], 2: [(108, 97, 3, 0), (112, 95, 3, 0)], 3: [(111, 94, 3, 0), (115, 93, 4, 0)],
          4: [(113, 100, 4, 0), (116, 100, 4, 0)], 5: [(117, 98, 4, 0), (120, 97, 4, 0)],
          6: [(120, 99, 4, 0), (123, 99, 4, 0)], 7: [(128, 103, 4, 0), (131, 103, 4, 0)],
          8: [(126, 112, 4, 1), (129, 110, 4, 1)], 9: [(119, 109, 4, 1), (122, 108, 4, 1)]}
KLINGE = {1: (116, 103), 2: (122, 94), 3: (124, 78), 4: (127, 102), 5: (130, 97), 6: (135, 98), 7: (141, 104),
          8: (140, 116), 9: (132, 114)}   # Bild: ab (x, y) liegt nur die Klinge


def _messerhand(c, i):
    """Fingerlinien nachziehen und hautfarbene oder bunte Pixel auf der Klinge entfernen."""
    c = c.copy()
    haut = (c[..., 0] > 170) & (c[..., 0] - c[..., 2].astype(int) > 40)
    for x, y, lang, schritt in FINGER[i]:
        for k in range(lang):
            if haut[y + k, x + k * schritt]:
                c[y + k, x + k * schritt, :3] = HANDFARBEN["t"]
    _klinge(c, *KLINGE[i])
    return c


def _klinge(c, x, y):
    """Hautfarbene und bunte Pixel auf der Klinge ab (x, y) in c in Metallfarben."""
    t = c[y:, x:]
    f = t[..., :3].astype(int)
    a = t[..., 3] > 0
    hell = a & (f.sum(-1) > 560) & (f[..., 0] - f[..., 2] > 40)
    bunt = a & ~hell & (np.ptp(f, axis=-1) > 32)
    t[hell, :3] = (242, 234, 228)
    t[bunt, :3] = (149, 155, 174)


def _hand(c, x0, y0, davor):
    """Omas linke Hand hat aus PixelLab nur einen Umriss: Hand mit einzelnen Fingern an dieselbe Stelle."""
    c = c.copy()
    c[y0:davor, x0 + 2:] = 0
    for y, zeile in enumerate(HAND, y0):
        for x, f in enumerate(zeile, x0):
            if f != " " and (y < davor or not c[y, x, 3]):
                c[y, x] = (*HANDFARBEN[f], 255)
    return c


def _messer_holen():
    """Omas ferne Hand holt das Messer hinter dem Körper hervor und gibt es in die nahe Hand (nach dem Stand)."""
    b = _streifen("oma_messer", "oma", "idle", "kuchen_schneiden")
    stand, holt = b[0], [_brille(c, (0, 0)) for c in b[1:]]
    for c, ab in zip(holt, ((115, 119), (117, 115), (124, 109), (123, 102), (121, 97), (126, 97), (122, 97))):
        _klinge(c, *ab)
    messer = holt[0].copy()   # erstes Bild noch einmal, Messer und Hand halb hinter dem Rock
    messer[:, :int(np.nonzero(stand[110:140, :, 3].any(0))[0].max()) - 2] = 0
    messer[:95] = messer[145:] = 0
    halb = sc.schieben(messer, -5, 1)
    halb[stand[..., 3] > 0] = stand[stand[..., 3] > 0]
    return [halb] + holt


def oma_kuchen_schneiden(_):
    b = _streifen("oma_kuchen", "oma", "idle", "kuchen_schneiden")
    b = [_messerhand(_brille(c), i) if i in FINGER else c for i, c in enumerate(b)]
    b = [_hand(c, *HAND_LAGE[i]) if i in HAND_LAGE else c for i, c in enumerate(b)]
    return [b[0]] + _messer_holen() + b[1:]


def _opa(c):
    """Rote Sprenkel, die PixelLab in Linien und Hände setzt, in Linienfarbe; Fernbedienung und Hausschuhe bleiben."""
    f = c[..., :3].astype(int)
    rot = (f[..., 0] > 80) & (f[..., 1] < 60) & (f[..., 2] < 70) & (c[..., 3] > 0)
    rot[190:] = False
    kern = ndimage.binary_opening(rot, np.ones((3, 3), bool))
    c = c.copy()
    c[rot & ~ndimage.binary_dilation(kern, ACHT, iterations=4), :3] = (24, 20, 37)
    return c


def _brillenglas(c):
    """Dreht Opa den Kopf, zeigt PixelLab hautfarbene Gläser: dunkel wie die Brille im Stand, mit kleinem Glanz."""
    f = c[..., :3].astype(int)
    dunkel = (c[..., 3] > 0) & (f.sum(-1) < 190)
    lab, n = ndimage.label((c[..., 3] > 0) & ~dunkel)
    c = c.copy()
    for j, (sy, sx) in enumerate(ndimage.find_objects(lab), 1):
        t = lab == j
        if sy.start > 15 and sy.stop < 48 and 6 <= t.sum() <= 40 and f[t][:, 0].max() < 240:
            c[t, :3] = (115, 62, 57)
            c[sy.start + 1, sx.start + 1, :3] = (194, 133, 105)
    return c


def opa_fernbedienung_zielen(_):
    b = [_opa(c) for c in _streifen("opa_zielen", "opa", "idle", "fernbedienung_zielen")]
    b = [_brillenglas(c) if 2 <= i <= 8 else c for i, c in enumerate(b)]
    return [opa_socken.fuesse(c) for c in b]


def _tasche(c, stand, ab):
    """Untere Jackentaschen samt Werkzeug aus dem Stand, soweit sie ab Zeile ab unter dem Arm herausschauen."""
    c = c.copy()
    teil = stand[ab:128, 114:135]
    c[ab:128, 114:135][teil[..., 3] > 0] = teil[teil[..., 3] > 0]
    return c


def opa_klein(_):
    b = [_opa(c) for c in _streifen("opa_klein", "opa", "idle", "klein")]
    b = [_tasche(c, b[0], 115 if i == 4 else 114) if i >= 4 else c for i, c in enumerate(b)]
    return [opa_socken.fuesse(c) for c in b]


def _opa_streifen(name):
    aus = []
    for c in _streifen(name, "opa", "idle", "klein", "zuendkapsel_hoch", vor="pl24"):
        f = c[..., :3].astype(int)
        rot = (c[..., 3] > 0) & (f[..., 0] > 80) & (f[..., 1] < 60) & (f[..., 2] < 70)
        rot[190:] = False
        c[rot, :3] = (24, 20, 37)   # auch das Werkzeug in der Tasche, sonst blitzt es in einzelnen Bildern rot
        weiss = (c[..., 3] > 0) & (f.min(-1) > 225)
        warm = (c[..., 3] > 0) & (f[..., 0] > f[..., 2] + 20)
        lab, n = ndimage.label(warm[:40], ACHT)   # braune Punkte im weißen Haar
        for k in range(1, n + 1):
            t = np.zeros(warm.shape, bool)
            t[:40] = lab == k
            ring = ndimage.binary_dilation(t, ACHT) & ~t
            if t.sum() < 6 and (weiss | (c[..., 3] == 0))[ring].mean() > 0.3:
                c[t, :3] = UMRISS
        aus.append(opa_socken.fuesse(c))
    return aus


def opa_kopf_kratzen(_):
    return _opa_streifen("opa_kratzen")


def opa_panik_ein(_):
    """Aufschrecken aus dem Stand; rückwärts (panik_aus) kommt Opa wieder zur Ruhe."""
    return _opa_streifen("opa_panik")[:5]


def opa_panik(_):
    return _opa_streifen("opa_panik")[5:]


def _arm_sauber(c):
    """Graue Flecken auf dem nahen Arm (PixelLab) in Hautfarbe."""
    f = c[..., :3].astype(int)
    haut = (f[..., 0] > 220) & (f[..., 0] - f[..., 2] > 50) & (c[..., 3] > 0)
    grau = (np.ptp(f, axis=-1) < 25) & (f.sum(-1) > 450) & (f.sum(-1) < 690) & (c[..., 3] > 0)
    grau[:90] = False
    lab, n = ndimage.label(grau, ACHT)
    c = c.copy()
    for j in range(1, n + 1):
        t = lab == j
        rand = ndimage.binary_dilation(t, ACHT) & ~t
        if t.sum() < 60 and haut[rand].mean() > .7:
            farben, z = np.unique(c[rand & haut][:, :3], axis=0, return_counts=True)
            c[t, :3] = farben[z.argmax()]
    return c


# Bild -> Mitte des Ohrs, wo beim Bücken das Wangenrot fehlt
KEHREN_OHR = {6: (89, 49), 9: (102, 55), 10: (108, 62), 11: (112, 66), **{i: (114, 70) for i in range(12, 37)},
              37: (109, 63), 38: (104, 56), 39: (102, 53), 40: (100, 52), **{i: (98, 50) for i in range(41, 47)}, 47: (94, 49)}


def _kehren_kopf(c, i):
    """Beim Bücken: Nackenhaar grau statt rosa oder blau, Wangenrot wie im Stand, keine roten Punkte am Umriss."""
    if i not in KEHREN_OHR:
        return c
    c = c.copy()
    ox, oy = KEHREN_OHR[i]
    haar, tief, haut = (198, 197, 196), (147, 140, 149), (249, 200, 172)

    def ist(farbe):
        return (c[..., :3] == farbe).all(-1) & (c[..., 3] > 0)
    neben = ndimage.binary_dilation(ist(tief), ACHT)
    for farbe in ((195, 139, 133), (119, 149, 180), (146, 182, 207)):
        lab, n = ndimage.label(ist(farbe))
        for k in range(1, n + 1):
            t = lab == k
            if (t & neben).sum() >= 4 and np.nonzero(t)[1].max() < ox + 2 and np.nonzero(t)[0].min() < oy + 14:
                c[t, :3] = tief
    kopf = np.zeros(c.shape[:2], bool)
    kopf[:oy + 28, :ox + 48] = True
    f = c[..., :3].astype(int)
    c[kopf & (c[..., 3] > 0) & (f[..., 0] > 100) & (f[..., 1] < 45), :3] = (24, 6, 14)
    c[kopf & ist((196, 65, 67)), :3] = (195, 139, 133)
    for farbe, ersatz, ab, bis in ((haut, haar, 1, 12), (haar, haut, 14, 60)):   # Hautpunkte im Haar, grauer Fleck auf der Stirn
        lab, n = ndimage.label(ist(farbe) & kopf)
        for k in range(1, n + 1):
            t = lab == k
            ring = ndimage.binary_dilation(t, ACHT) & ~t
            if ab <= t.sum() < bis and ist(ersatz)[ring].mean() > 0.6:
                c[t, :3] = ersatz
    yy, xx = np.mgrid[:c.shape[0], :c.shape[1]]
    wange = ((xx - ox - 12.5) / 4.6) ** 2 + ((yy - oy - 13.5) / 4.1) ** 2 <= 1
    c[wange & (ist(haut) | ist((248, 202, 175))), :3] = (243, 168, 156)
    return c


def orakel_oma_kehren(_):
    scherben = posen("orakel_oma", "kehren", nur_figur=False)[1]
    figur = groesste(scherben)[..., 3] > 0
    lab, n = ndimage.label((scherben[..., 3] > 0) & ~figur, ACHT)
    teile = sorted((np.nonzero(lab == j)[1].min(), j) for j in range(1, n + 1) if (lab == j).sum() >= 4)
    teile = [j for _, j in teile]   # von links nach rechts, der Besen holt sie von links

    def mit(c, ab):
        m = np.isin(lab, teile[ab:]) & (c[..., 3] == 0)
        c = c.copy()
        c[m] = scherben[m]
        return c
    b = [_arm_sauber(c) for c in _streifen("orakel_oma_kehren", "orakel_oma", "kehren")]
    drittel = -(-len(teile) // 3)
    zug = b[7:14] + [b[6]]
    # Blech hinter den Rücken, Feger und Schaufel hervor; am Ende umgekehrt, das Blech kommt vom Rücken zurück
    w = [_arm_sauber(c) for c in _streifen("orakel_oma_wechsel", "orakel_oma", "kehren")]
    holen, weglegen = w[1:8], w[8:] + w[3:0:-1]
    aus = ([b[0]] + [mit(c, 0) for c in holen + b[2:7]]
            + [mit(c, drittel * k + (drittel if j > 3 else 0)) for k in range(3) for j, c in enumerate(zug)] + b[14:] + weglegen)
    return [_kehren_kopf(c, i) for i, c in enumerate(aus)]


FELL, STREIFEN, OHR, MARKE = (192, 203, 220), (139, 155, 180), (246, 117, 122), (44, 232, 245)


def _katze_sauber(c, streifen=False):
    """Pixels Kopf wie im Stand: Halsband ein Rot, Auge orange mit dunkler Pupille, Ohr rosa, keine einzelnen roten oder
    weißen Punkte. Mit streifen auch die Rückenstreifen in der Farbe des Stands und die Marke, wo sie fehlt."""
    c = c.copy()
    f = c[..., :3].astype(int)
    a = c[..., 3] > 0
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    warm = a & (r > 150) & (r > b + 60)
    lab, _ = ndimage.label(warm & (g < 130), ACHT)
    band = lab == np.bincount(lab.ravel())[1:].argmax() + 1
    ys, xs = np.nonzero(band)
    hx, hy = round(float(xs.mean())), int(ys.min())
    c[band, :3] = ROT
    oben = int(np.nonzero(a[:, hx + 4:].any(1))[0][0])   # Spitze des hinteren Ohrs
    lw, _ = ndimage.label(a & (f.min(-1) > 225), ACHT)
    zahl = np.bincount(lw.ravel())
    c[(lw > 0) & (zahl[lw] <= 1), :3] = FELL
    lm, n = ndimage.label(a & (r < 90) & (b > 200), ACHT)   # verirrte Pixel der Marke
    for k in range(1, n + 1):
        if np.nonzero(lm == k)[0].max() < hy + 3:
            c[lm == k, :3] = UMRISS
    # Auge: dunkler Fleck rechts der Halsbandmitte in Kopfmitte
    feld = np.zeros(a.shape, bool)
    feld[oben + 8:oben + 19, hx + 2:hx + 19] = True
    innen = ndimage.binary_erosion(a, np.ones((3, 3), bool), iterations=2)
    dunkel = feld & innen & ((f.sum(-1) < 330) | warm) & ~band
    la, n = ndimage.label(dunkel, ACHT)
    auge = la == max(range(1, n + 1), key=lambda k: ((la == k).sum() * (np.nonzero(la == k)[0].min() < oben + 14)))
    ay, ax = np.nonzero(auge)
    y0 = int(ay.min())
    auge &= np.arange(a.shape[0])[:, None] < y0 + 5
    warm_hier = auge & (r > 200) & (g > 100) & (b < 90)
    x0 = int(np.nonzero(warm_hier)[1].min()) if warm_hier.any() else int(ax.min()) + 1
    iris = auge & (warm | (f.sum(-1) < 330))
    c[iris & warm, :3] = UMRISS
    zeilen = np.nonzero(warm_hier.any(1))[0]
    y1 = int(zeilen.min()) if len(zeilen) else y0 + 1
    hoch = 2 if streifen else 3
    c[y1:y1 + hoch, x0:x0 + 2, :3] = (254, 174, 52)
    c[y1 - 1, x0:x0 + 2, :3] = UMRISS
    # übrige rote Punkte: am Ohr rosa, im Maul rot, sonst Fell
    rest = warm & ~band & ~auge
    for y, x in zip(*np.nonzero(rest)):
        if y < oben + 9 and x < hx + 8:
            c[y, x, :3] = OHR if x >= int(xs.min()) + 4 else UMRISS
        elif y > y0 + 13:
            c[y, x, :3] = ROT
        elif not (y > y0 + 5 and x > hx + 8):
            c[y, x, :3] = FELL if innen[y, x] else UMRISS
    if not streifen:
        return c
    # Ohr innen rosa
    spitze = oben + int(np.nonzero(a[oben + 1, hx - 6:hx + 14])[0].size == 0)
    sx = hx - 6 + int(np.nonzero(a[spitze + 1, hx - 6:hx + 14])[0][0])
    for y in range(spitze + 2, spitze + 6):
        for x in range(sx - 1, sx + 3):
            if 90 < f[y, x].sum() < 340 and innen[y, x] and r[y, x] > 50 and x >= sx - (y > spitze + 3):
                c[y, x, :3] = OHR
    # Rückenstreifen: dicke dunkle Stellen nah an der Rückenlinie
    dick = a & (f.sum(-1) < 340)
    tiefe = np.cumsum(a, 0)
    rand = a & ~ndimage.binary_erosion(a, border_value=0)
    kern = ndimage.binary_opening(dick & ~rand, np.ones((2, 2), bool))
    wo = (tiefe < 19) & (np.arange(a.shape[1])[None] < int(xs.min()) - 1)
    ls, n = ndimage.label(dick & ~rand & wo, ACHT)
    for k in range(1, n + 1):
        t = ls == k
        if (t & kern).any() and t.sum() >= 5 and tiefe[t].min() <= 4:
            c[t, :3] = STREIFEN
    # Marke unter dem tiefsten Punkt des Halsbands
    alt = (c[..., 2] > 200) & (c[..., 0] < 90) & a
    if alt.sum() < 7:
        c[alt, :3] = STREIFEN
        my = int(ys.max())
        mx = int(xs[ys == my].max()) - 1
        boden = int(np.nonzero(a.any(1))[0].max())
        for y, z in enumerate(["cc", "ccc", "ccc", " c"], my + 1):
            for x, q in enumerate(z, mx - 1):
                if q == "c" and y < boden:
                    c[y, x] = (*MARKE, 255)
    return c


def pixel_fauchen(o):
    sitzt = posen("pixel", "idle")[0]
    G, _ = lade(o, 81, sitzt, *posen("pixel", "fauchen"))
    b = [(G[0][1], sitzt)]
    return [sitzt] + [_katze_sauber(misch(G[i], b)) for i in (6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 21, 22, 24, 26, 28)]


def _dunkel_weg(c, wo, dicke):
    """Dunkle Flächen (Schwanzspitze, Schwanzringe) im Bereich wo in Fellfarbe; Umriss bleibt."""
    a = c[..., 3] > 0
    dunkel = a & (c[..., :3].astype(int).sum(-1) < 430)
    rand = a & ~ndimage.binary_erosion(a, border_value=0)
    fleck = dunkel & ~rand & wo
    if dicke > 1:
        kern = ndimage.binary_opening(dunkel & wo, np.ones((dicke, dicke), bool))
        fleck &= ndimage.binary_dilation(kern, ACHT)
    hell = a & ~dunkel
    farben, z = np.unique(c[hell][:, :3], axis=0, return_counts=True)
    c = c.copy()
    c[fleck, :3] = farben[z.argmax()]
    return c


def _haupt(c):
    f, z = np.unique(c[c[..., 3] > 0][:, :3], axis=0, return_counts=True)
    hell = f.astype(int).sum(-1) > 430
    return f[hell][z[hell].argmax()]


def _schwanz_glatt(c, wo):
    """Schwanz ohne Ringe: Fellfarbe, unten ein Schattenstreifen wie in den gezeichneten Bildern."""
    a = c[..., 3] > 0
    innen = ndimage.binary_erosion(a, border_value=0) & wo
    farben = c[a][:, :3]
    summe = farben.astype(int).sum(-1)
    haupt = _haupt(c)
    mittel = farben[(summe > 380) & (summe < int(haupt.astype(int).sum()) - 60)]
    f, z = np.unique(mittel, axis=0, return_counts=True)
    c = c.copy()
    c[innen, :3] = haupt
    if len(z):
        unten = innen & ~sc.schieben(np.repeat(a[..., None].astype(np.uint8), 4, 2), 0, -3)[..., 0].astype(bool)
        c[unten, :3] = f[z.argmax()]
    return c


def pixel_springen(o):
    ducken = posen("pixel", "springen")[0]
    G, _ = lade(o, 82, *posen("pixel", "springen"), oben=20)
    H, W = ducken.shape[:2]
    aus = [ducken]
    for i in (3, 4, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 21, 22, 23, 24, 25, 26):
        c = misch(G[i])
        xs = np.nonzero((c[..., 3] > 0).any(0))[0]
        wo = np.zeros(c.shape[:2], bool)
        wo[:, :xs.min() + 16] = True   # Schwanzspitze
        c = _schwanz_glatt(_dunkel_weg(c, wo, 4), wo)
        weiss = (c[..., :3].min(-1) > 225) & (c[..., 3] > 0)   # weiße Striche am Bauch
        lw, n = ndimage.label(weiss, ACHT)
        for f, sl in enumerate(ndimage.find_objects(lw), 1):
            if sl[0].stop - sl[0].start <= 2 and sl[1].start < xs.max() - 28:
                c[lw == f, :3] = _haupt(c)
        rot = (c[..., 0] > 150) & (c[..., 1] < 130) & (c[..., 2] < 130) & (c[..., 3] > 0)   # rote Pixel im Auge
        lr, n = ndimage.label(rot, ACHT)
        gross = max((int((lr == f).sum()), f) for f in range(1, n + 1))[1]
        hals = np.nonzero((lr == gross).any(0))[0].mean()
        for f in range(1, n + 1):
            if f != gross and (lr == f).sum() < 6:
                rechts = np.nonzero(lr == f)[1].min() > hals
                kopf_oben = np.nonzero((c[:, int(hals):, 3] > 0).any(1))[0][0]
                stirn = np.nonzero(lr == f)[0].max() < kopf_oben + 9
                c[lr == f, :3] = _haupt(c) if stirn else (230, 130, 40) if rechts else UMRISS
        oberste = np.nonzero((c[..., 3] > 0).any(1))[0][0]
        tiefer = max(0, 21 - oberste)   # der Bogen im GIF ist höher als die Zelle
        aus.append(sc.schieben(c, 0, tiefer)[20:])
    assert aus[1].shape == (H, W, 4)
    return [_katze_sauber(c, streifen=True) for c in aus]


def _halsband(c):
    """Rotes Halsband in jedem Bild gleich: im dunklen Bogen unter dem Kinn oben Umriss, darunter 1–2 Pixel Rot. Im GIF
    ist das Band fast schwarz, einzelne rote Pixel flackern."""
    f = c[..., :3].astype(int)
    a = c[..., 3] > 0
    marke = a & (f[..., 2] > 200) & (f[..., 0] < 80)
    dunkel = a & ((f.sum(-1) < 190) | ((f[..., 0] > 200) & (f[..., 1] < 40)))
    ys, xs = np.nonzero(marke)
    my, mx = int(ys.min()), round(float(xs.mean()))
    kopf = np.nonzero(a[my - 9])[0]   # Breite des Kopfs über dem Band
    mitte = round((kopf.min() + kopf.max()) / 2)
    c = c.copy()
    for x in range(mitte - 11, mitte + 12):
        oben = [y for y in range(my - 7, my - 1) if dunkel[y, x] and not dunkel[y - 1, x]]
        if not oben:
            continue
        y = oben[-1]
        c[y, x, :3] = UMRISS
        dick = 1
        while dunkel[y + dick, x]:
            dick += 1
        for k in range(1, dick):
            c[y + k, x, :3] = ROT if k <= 2 else UMRISS
    return c


def pixel_gehen_vorn(o):
    vorn = posen("pixel", "gehen_vorn")
    G, _ = lade(o, 83, *vorn)
    aus = []
    for i in range(4, 18):
        c = misch(G[i])
        ohr = np.nonzero((np.abs(c[..., :3].astype(int) - np.array([238, 120, 120])).sum(-1) < 90) & (c[..., 3] > 0))
        wo = np.zeros(c.shape[:2], bool)
        wo[:int(ohr[0].min()) + 1] = True   # über den Ohren ist nur der Schwanz
        c = _schwanz_glatt(c, wo)
        aus.append(c)
    # Augen flackern im GIF: Augenpartie aus dem saubersten Bild an die Kopfstelle jedes Bilds
    muster = aus[4]
    ohr = np.nonzero((np.abs(muster[..., :3].astype(int) - np.array([238, 120, 120])).sum(-1) < 90) & (muster[..., 3] > 0))
    y0, x0, x1 = int(ohr[0].min()) + 7, int(ohr[1].min()) + 1, int(ohr[1].max())
    y1 = y0 + 10
    teil = muster[y0:y1, x0:x1].copy()
    f = teil[..., :3].astype(int)
    teil[(f[..., 0] > 180) & (f[..., 1] < 150) & (f[..., 2] > 70), :3] = (230, 130, 40)   # rosa Pixel im Auge
    for c in aus:
        _, dy, dx = min((int(np.abs(c[y0 + y:y1 + y, x0 + x:x1 + x].astype(int) - teil).sum()), y, x)
                        for y in range(-5, 6) for x in range(-6, 7))
        c[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = teil
    return [_halsband(c) for c in aus]


def quellen(ordner, nur=()):
    for fid, an in ANIM:
        if nur and f"{fid}_{an}" not in nur:
            continue
        s = globals()[f"{fid}_{an}"](ordner)
        Image.fromarray(np.concatenate(s, 1)).save(QUELLEN / f"g23_{fid}_{an}.png", optimize=True)
        print(f"g23_{fid}_{an}: {len(s)} Bilder")


# ---------------------------------------------------------------- Schritt 2: Streifen -> Bogen

def _hin(a, b):
    return list(range(a, b + 1)) if a <= b else list(range(a, b - 1, -1))


# (Figur, Animation): (ms je Bild, Folge im Streifen, Zusatzangaben)
ANIM = {
    ("moderwort", "zaubern"): (80, [0, 0] + _hin(1, 9) + [9, 10, 11, 12] + [13] * 10 + [12, 12, 4, 3, 2, 1, 0, 0], {}),
    ("oma", "zeigefinger"): (80, [0, 0] + _hin(1, 8) + [8] + [9, 9, 8, 10, 11, 11, 10, 8] * 2
                             + _hin(7, 0), {}),
    ("oma", "arme_verschraenken"): (80, [0, 0] + _hin(1, 4) + [5] * 10 + _hin(4, 0), {}),
    ("oma", "kuchen_schneiden"): (85, [0, 0] + _hin(1, 12) + [13, 13, 14, 15, 16, 17, 17, 12] * 3 + _hin(11, 0), {}),
    ("opa", "fernbedienung_zielen"): (85, [0, 0] + _hin(1, 12) + [12] * 9 + [10, 9, 8, 7, 6, 5, 2, 1, 0], {}),
    ("opa", "klein"): (90, [0, 0] + _hin(1, 6) + [6, 6, 7, 8, 8, 7, 6, 6, 6, 7, 8, 8, 7, 6, 6] + _hin(5, 0), {}),
    ("opa", "kopf_kratzen"): (90, [0, 0] + _hin(1, 7) + [7, 8, 9, 10, 7, 8, 9, 10, 7, 8, 9, 10, 7, 7] + _hin(6, 0), {}),
    ("opa", "panik_ein"): (70, _hin(0, 4), {"schleife": False}),
    ("opa", "panik"): (90, None, {}),
    ("orakel_oma", "kehren"): (90, [0, 0] + _hin(1, 42) + [42] * 5 + _hin(43, 50) + [0, 0], {}),
    ("pixel", "fauchen"): (70, _hin(0, 17) + [16, 17, 16, 17, 14, 12, 10, 8, 6, 4, 2, 1, 0], {}),
    ("pixel", "springen"): (60, [0, 0] + _hin(0, 18) + [0, 0], {"flug": [7, 14]}),
    ("pixel", "gehen_vorn"): (40, None, {}),
}


def rumpf_mitte(c):
    """Rumpfmitte gegen die Zellmitte ohne Schwanz und Beine: Bezug für den Sprung in cq_figur.gd, sonst ruckelt der
    Körper, wenn der Schwanz schwingt."""
    kern = ndimage.binary_opening(c[..., 3] > 0, np.ones((13, 13), bool))
    return round(float(np.nonzero(kern)[1].mean()) - c.shape[1] / 2)


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)

    def verbreitern(self, w):
        """Alle Zellen auf w Pixel Breite, Figur bleibt in der Mitte; höchstens 16384 px breit (Texturgrenze)."""
        if w <= self.W:
            return
        n = max(a["von"] + a["bilder"] for a in self.d["animationen"].values())
        p, alt = (w - self.W) // 2, [self.im[k // self.sp * self.H:(k // self.sp + 1) * self.H,
                                             k % self.sp * self.W:(k % self.sp + 1) * self.W] for k in range(n)]
        self.sp = min(self.sp, 16384 // w)
        self.W = w
        self.d["bild"] = [w, self.H]
        self.im = np.zeros((-(-n // self.sp) * self.H, self.sp * w, 4), np.uint8)
        for k, c in enumerate(alt):
            y, x = k // self.sp * self.H, k % self.sp * w + p
            self.im[y:y + self.H, x:x + c.shape[1]] = c
        self.orig = np.zeros_like(self.im)


def einbauen():
    boegen = {}
    for (fid, an), (ms, folge, zusatz) in ANIM.items():
        if fid not in boegen:
            boegen[fid] = Bogen(fid)
            boegen[fid].d["animationen"].pop("panik_aus", None)   # teilt sich die Bilder mit panik_ein
        b = boegen[fid]
        s = stueck(f"g23_{fid}_{an}")
        w0 = ZELLE[fid]
        b.verbreitern(w0)
        p = (b.W - w0) // 2
        bilder = [np.pad(s[:, i:i + w0], ((0, 0), (p, b.W - w0 - p), (0, 0))) for i in range(0, s.shape[1], w0)]
        a = b.d["animationen"].setdefault(an, {"von": 0, "bilder": 0, "ms": ms, "schleife": False})
        for i in range(a["bilder"]):
            b.put(an, i, np.zeros((b.H, b.W, 4), np.uint8))
        a["bilder"] = 0
        sc.anhaengen(b, an, bilder)
        a["ms"] = ms
        a.pop("folge", None)
        if folge is not None:
            assert set(folge) == set(range(len(bilder))), (fid, an, len(bilder), sorted(set(folge)))
            a["folge"] = folge
        a.update(zusatz)
        if "flug" in zusatz:
            a["mitte_x"] = [rumpf_mitte(c) for c in bilder]
        if an == "panik_ein":
            b.d["animationen"]["panik_aus"] = {**a, "folge": folge[::-1]}
        print(f"{fid} {an}: {len(bilder)} Bilder, {len(folge or bilder)} Schritte à {ms} ms")
    for b in boegen.values():
        b.speichern()
    opa_socken.einbauen()   # Stand, Reden und übrige Gesten mit denselben Füßen


if __name__ == "__main__":
    if sys.argv[1:2] == ["--quellen"]:
        quellen(sys.argv[2], sys.argv[3:])
    else:
        einbauen()
