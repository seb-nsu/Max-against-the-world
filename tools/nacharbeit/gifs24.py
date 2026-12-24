"""Paket P24 (22.12.2026): GIF-Liste Nr. 84–93, Bewegung und Pixel direkt aus Sebastians Gemini-GIFs.

Die Vorlagen für Gemini waren vergrößerte Spiel-Sprites (oder das Bild, aus dem der Sprite entstand). Maßstab und Lage
sind darum bekannt, und jedes GIF-Bild lässt sich genau auf das Raster der Zelle abtasten: je Spielpixel 4×4 Proben,
die mittlere Farbe (Medoid) gewinnt, danach Farbabgleich über Bild 0 (= Stand) und die Farben des Figurenbogens.
PixelLab war dafür nicht nötig.

    python3 tools/nacharbeit/gifs24.py quellen <ordner mit 84.gif … 93.gif>   GIFs abtasten -> quellen/stufe_c/g24_*.png
    python3 tools/nacharbeit/gifs24.py [84 87 …]                              Quellen säubern und einbauen

Das Einbauen liest den Arbeitsstand und ist wiederholbar, auch nach dem Merge anderer Pakete (pixel, schreiber).
Danach: python3 tools/schritt.py, python3 tools/stand_masse.py, python3 tools/alles_pruefen.py --erzeugen
Die GIFs liegen im Projektordner unter gifs-einbauen-p24-2026-12-22/gemini-gifs/.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402
from stufe_c_finale import _breiter_bis, _hoeher  # noqa: E402

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
ACHT = np.ones((3, 3), bool)
KREUZ = ndimage.generate_binary_structure(2, 1)

# Nr: Figur, Animation, Bezug (Bild 0 des GIFs), Zelle (w, h), Maßstab GIF-Pixel je Spielpixel, Lage der Zellecke im
# GIF, benutzte GIF-Bilder
AUFTRAG = {
    84: ("pixel", "gehen_hinten", ("gehen_hinten", 0), (164, 103), 3.0778, (39.92, -13.83), range(7, 22)),
    85: ("pixel", "gezogen", ("idle", 0), (164, 103), 2.3903, (122.30, 56.80),
         [6, 10, 11, 12, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24]),
    86: ("pixel", "niesen", ("idle", 0), (164, 103), 2.3903, (122.30, 56.59),
         [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]),
    87: ("pixel", "aufstehen", ("idle", 0), (164, 103), 2.3853, (122.72, 57.11),
         [1, 2, 3, 4, 5, 6, 8, 10, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 28]),
    88: ("pixel_ziege", "gehen", ("idle", 0), (138, 63), 3.6230, (106.25, 76.75), range(6, 20)),
    89: ("rebellin", "essen", ("idle", 0), (164, 212), 1.2387, (218.34, 52.31),
         [0, 2, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 16, 18, 19, 20, 21, 22, 24, 26, 28]),
    90: ("schmidt", "hausschuh", ("idle", 0), (170, 217), 1.3650, (203.98, 17.63), range(3, 24)),
    91: ("schmidt", "kopierer", ("idle", 0), (170, 217), 1.3800, (202.74, 16.50), [0, *range(3, 23)]),
    92: ("schmiede_ziege", "drehen", ("drehen", 0), (200, 97), 2.6173, (34.59, 50.99),
         [1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28]),
    93: ("schreiber", "strecken_gaehnen", ("idle", 0), (140, 161), 1.9918, (152.69, -13.69),
         [3, 4, 5, 6, 7, 8, 9, 10, 11, 16, 17]),
}


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def in_zelle(c, w, h):
    """Zelle mittig verbreitern oder schmaler schneiden, oben anfügen oder kürzen (Fußpunkt bleibt unten mittig)."""
    n = np.zeros((h, w, 4), np.uint8)
    H, W = c.shape[:2]
    bw, bh = min(w, W), min(h, H)
    x0, x1 = (W - bw) // 2, (w - bw) // 2
    n[h - bh:, x1:x1 + bw] = c[H - bh:, x0:x0 + bw]
    return n


# --- GIF abtasten -----------------------------------------------------------------------------------------------------

def lab(c):
    c = np.asarray(c, float) / 255
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    x = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / [.9505, 1, 1.089]
    x = np.where(x > .008856, np.cbrt(np.maximum(x, 0)), 7.787 * x + 16 / 116)
    return np.stack([116 * x[..., 1] - 16, 500 * (x[..., 0] - x[..., 1]), 200 * (x[..., 1] - x[..., 2])], -1)


def abtasten(f, s, ecke, w, h, umriss):
    """Ein GIF-Bild auf w×h Spielpixel bringen. Kantenpixel mit Magenta-Anteil zählen als Umriss."""
    bg = np.median(f[2:8].reshape(-1, 3), 0).astype(int)
    fi = f.astype(int)
    mag = np.minimum(fi[..., 0], fi[..., 2]) - fi[..., 1]
    voll = ~((mag > (min(bg[0], bg[2]) - bg[1]) * .45) & (np.abs(fi - bg).sum(-1) < 330))
    rgb = f.copy()
    rgb[voll & ndimage.binary_dilation(~voll, iterations=2) & (mag > 22)] = umriss
    o = (np.arange(4) + .5) / 4 * .7 + .15
    y = np.floor(ecke[1] + (np.arange(h)[:, None] + o) * s).astype(int)
    x = np.floor(ecke[0] + (np.arange(w)[:, None] + o) * s).astype(int)
    ya = np.broadcast_to(y[:, None, :, None], (h, w, 4, 4)).reshape(h, w, 16)
    xa = np.broadcast_to(x[None, :, None, :], (h, w, 4, 4)).reshape(h, w, 16)
    drin = (ya >= 0) & (ya < f.shape[0]) & (xa >= 0) & (xa < f.shape[1])
    ya, xa = np.clip(ya, 0, f.shape[0] - 1), np.clip(xa, 0, f.shape[1] - 1)
    an = voll[ya, xa] & drin
    farben, l = rgb[ya, xa], lab(rgb)[ya, xa].astype(np.float32)
    d = np.where(an[:, :, None, :], np.abs(l[:, :, :, None] - l[:, :, None]).sum(-1), 0).sum(-1)
    d[~an] = 1e9
    wahl = d.argmin(-1)
    if s < 1.6:   # Linien sind hier nur ein, zwei GIF-Pixel breit: ab einem Viertel Anteil gewinnt die dunkle Linie
        hell = np.where(an, l[..., 0], 1e3)
        mitte = np.take_along_axis(hell, wahl[..., None], 2)
        linie = (hell < mitte - 18).sum(-1) >= 4
        wahl = np.where(linie, hell.argmin(-1), wahl)
    aus = np.zeros((h, w, 4), np.uint8)
    aus[..., :3] = np.take_along_axis(farben, wahl[..., None, None], 2)[:, :, 0]
    aus[..., 3] = 255
    aus[an.mean(-1) < .5] = 0
    return aus


def randfarbe(c):
    m = c[..., 3] > 0
    f, n = np.unique(c[m & ndimage.binary_dilation(~m)][:, :3], axis=0, return_counts=True)
    return f[n.argmax()]


def farbabgleich(bild0, ref):
    """Lineare Farbkorrektur GIF -> Sprite aus Bild 0 (gleiche Pose), zur Einheit hin gedämpft."""
    m = ndimage.binary_erosion((bild0[..., 3] > 0) & (ref[..., 3] > 0), ACHT)
    a = np.c_[bild0[m][:, :3] / 255., np.ones(m.sum())]
    b = ref[m][:, :3] / 255.
    gut = np.abs(a[:, :3] - b).sum(1) < .35   # verrutschte Linien nicht mitrechnen
    a, b = a[gut], b[gut]
    e = np.eye(4)[:, :3]
    k = len(a) * .02
    return e + np.linalg.solve(a.T @ a + k * np.eye(4), a.T @ (b - a @ e))


def quellen(ordner):
    for nr, (fid, an, (ba, bi), (w, h), s, ecke, nummern) in AUFTRAG.items():
        ref = in_zelle(Bogen(fid).get(ba, bi), w, h)
        gif = [np.asarray(f.convert("RGB")) for f in ImageSequence.Iterator(Image.open(Path(ordner) / f"{nr}.gif"))]
        um = randfarbe(ref)
        t = farbabgleich(abtasten(gif[0], s, ecke, w, h, um), ref)
        zellen = []
        for i in nummern:
            c = abtasten(gif[i], s, ecke, w, h, um)
            c[..., :3] = np.clip((np.concatenate([c[..., :3] / 255., np.ones((h, w, 1))], -1) @ t) * 255, 0, 255)
            c[c[..., 3] == 0] = 0
            zellen.append(c)
        Image.fromarray(np.concatenate(zellen, 1)).save(QUELLEN / f"g24_{fid}_{an}.png", optimize=True)
        print(nr, fid, an, len(zellen), "Bilder")


# --- Säubern und Einbauen ---------------------------------------------------------------------------------------------

def laden(nr):
    """{GIF-Nummer: Zelle} aus dem Streifen."""
    fid, an, _, (w, _), _, _, nummern = AUFTRAG[nr]
    q = np.asarray(Image.open(QUELLEN / f"g24_{fid}_{an}.png").convert("RGBA"))
    return {n: q[:, i * w:(i + 1) * w].copy() for i, n in enumerate(nummern)}


def palette(*zellen, mindest=3):
    px = np.concatenate([z[z[..., 3] > 0][:, :3] for z in zellen])
    f, n = np.unique(px, axis=0, return_counts=True)
    return f[n >= mindest]


def auf_palette(c, pal):
    a = c[..., 3] > 0
    n = np.zeros_like(c)
    d = ((lab(c[a][:, :3])[:, None] - lab(pal)[None]) ** 2).sum(-1)
    n[a, :3] = pal[d.argmin(1)]
    n[a, 3] = 255
    return n


def groesste(c):
    """Nur die größte zusammenhängende Fläche behalten."""
    l, n = ndimage.label(c[..., 3] > 0, structure=ACHT)
    if n > 1:
        c[l != 1 + int(np.argmax(ndimage.sum(l > 0, l, range(1, n + 1))))] = 0
    return c


def umriss(c, farbe, nur=None):
    """Außenrand durchgehend in der Umrissfarbe; am unteren Zellrand bleibt die Farbe."""
    m = c[..., 3] > 0
    r = m & ~ndimage.binary_erosion(m, KREUZ, border_value=1)
    if nur is not None:
        r &= nur
    c[r, :3] = farbe
    return c


def ist(c, *farben):
    return (c[..., 3] > 0) & np.any([np.all(c[..., :3] == f, -1) for f in farben], 0)


def ersetzen(c, m, gut):
    """Pixel der Maske m bekommen die Farbe des nächsten Pixels aus gut."""
    if m.any() and gut.any():
        _, (iy, ix) = ndimage.distance_transform_edt(~gut, return_indices=True)
        c[m] = c[iy[m], ix[m]]
    return c


def einzelpixel(c):
    """Rauschen: Pixel, deren Farbe in der 8er-Nachbarschaft nicht vorkommt, bekommen die häufigste Nachbarfarbe."""
    n = c.copy()
    a = c[..., 3] > 0
    k = c[..., 0].astype(int) << 16 | c[..., 1].astype(int) << 8 | c[..., 2]
    for y, x in zip(*np.nonzero(ndimage.binary_erosion(a, KREUZ))):
        nb = k[max(0, y - 1):y + 2, max(0, x - 1):x + 2].ravel()
        if (nb == k[y, x]).sum() == 1:
            f, z = np.unique(nb[nb != k[y, x]], return_counts=True)
            if z.max() >= 5:
                v = f[z.argmax()]
                n[y, x, :3] = v >> 16, v >> 8 & 255, v & 255
    return n


def einbauen(b, an, bilder, folge, ms):
    a = b.anim(an)
    for i in range(a["bilder"]):
        b.put(an, i, np.zeros((b.H, b.W, 4), np.uint8))
    a["bilder"] = 0
    sc.anhaengen(b, an, bilder)
    a["ms"] = ms
    a.pop("folge", None)
    if folge is not None:
        a["folge"] = folge
    b.speichern()
    print(f"{b.fid} {an}: {len(bilder)} Bilder, {len(folge or bilder)} Schritte à {ms} ms")


def nr_84():
    b = Bogen("pixel")
    z = laden(84)
    pal = palette(*[b.get("idle", i) for i in range(2)], b.get("gehen_vorn", 0))
    um = randfarbe(b.get("idle", 0))
    hell, bein = (192, 203, 220), (139, 155, 180)
    aus = []
    for c in z.values():
        c = umriss(groesste(auf_palette(c, pal)), um)
        c[ist(c, *ROSA), :3] = ROT   # Halsband durchgehend rot
        c = einzelpixel(c)
        # Sohle blitzt beim Heben weiß und rosa auf: im Beinbereich nur Beinfarbe, der Schweif (große Fläche) bleibt
        l, n = ndimage.label((c[..., 3] > 0) & ~ist(c, um, bein), structure=KREUZ)
        l[:86] = 0
        for k in range(1, n + 1):
            if 0 < (l == k).sum() <= 14:
                c[l == k, :3] = bein
        aus.append(c)
    einbauen(b, "gehen_hinten", aus, None, 37)


ROT = (255, 0, 68)
ROSA = ((246, 117, 122), (255, 119, 119))
DUNKELROT = (162, 38, 51)
TUERKIS = (44, 232, 245)
HELLGRAU = (192, 203, 220)


def kater_pal(b):
    return palette(b.get("idle", 0), *[b.get("fauchen", i) for i in range(b.anim("fauchen")["bilder"])])


def kater(b, c, pal, um):
    """Gemeinsame Pflege der Katerbilder aus dem GIF."""
    c = groesste(auf_palette(c, pal))
    # Schnurrhaare (Pixel hat im Spiel keine): waagrechte, ein Pixel hohe Fortsätze vor dem Gesicht
    m = c[..., 3] > 0
    duenn = m & ~ndimage.binary_opening(m, np.ones((2, 2), bool))
    duenn[:, :108] = False
    duenn[84:] = False
    c[duenn] = 0
    c = einzelpixel(umriss(groesste(c), um))
    fremd = ist(c, TUERKIS)
    fremd[56:, 90:] = False   # der Anhänger bleibt
    return ersetzen(c, fremd, (c[..., 3] > 0) & ~ist(c, TUERKIS))


def pupille(c, um):
    """Aufgerissene Augen ohne Pupille (beim Abtasten verloren) bekommen sie zurück."""
    l, n = ndimage.label(ndimage.binary_fill_holes(ist(c, (254, 174, 52), (247, 118, 34))))
    for k in range(1, n + 1):
        f = l == k
        if f.sum() >= 16 and ist(c, um)[f].sum() < 3:
            ys, xs = np.nonzero(f)
            y, x = int(round(ys.mean())), int(round(xs.mean()))
            c[y - 1:y + 2, x:x + 2, :3] = um
    return c


def nr_85():
    b = Bogen("pixel")
    z = laden(85)
    pal, um = kater_pal(b), randfarbe(b.get("idle", 0))
    z = {n: pupille(kater(b, c, pal, um), um) for n, c in z.items()}
    for n in (21, 22, 23, 24):   # im Flug weht nur der Schweif, Kopf und Rumpf bleiben Bild 20
        z[n][:, 62:] = z[20][:, 62:]
    # Der Anhänger fehlt im GIF beim Absprung, das ferne Auge verwischt in Bild 10
    zahl = list(z)
    for i, (y, x) in {5: (78, 111), 7: (72, 117), 8: (70, 120)}.items():
        z[zahl[i]][y:y + 3, x:x + 2] = (*TUERKIS, 255)
    c = z[10]
    c[58:62, 111:114] = ((254, 174, 52, 255))
    c[59:61, 112] = (*um, 255)
    # Nach 0,55 s zieht _abreise() ihn weg, dann muss er schon fliegen
    folge = [6, 6, 6, 10, 11, 12, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 20, 21, 22, 23, 24, 20]
    einbauen(b, "gezogen", list(z.values()), [zahl.index(n) for n in folge], 50)


def nr_86():
    b = Bogen("pixel")
    z = laden(86)
    st = b.get("idle", 0)
    pal, um = kater_pal(b), randfarbe(st)
    hell, grau, weiss = (192, 203, 220), (139, 155, 180), (255, 255, 255)
    aus = [st]
    for n, c in z.items():
        c = kater(b, c, pal, um)
        # Schnurrhaare quer über die Wange: weiße Striche weg, die Schnauze (Fläche) bleibt
        w = ist(c, weiss)
        w[62:] = False
        w[:, :85] = False
        ersetzen(c, w & ~ndimage.binary_opening(w, np.ones((3, 2), bool)), ist(c, hell))
        # über dem Halsband bleibt nur die Schnauze weiß (vorderste 11 Spalten), keine Flecken auf der Wange
        for x in range(85, 130):
            band = np.flatnonzero(ist(c, ROT, DUNKELROT)[62:, x])
            sp = c[:62 + band[0] if len(band) else 66, x]
            if len(sp) and x < np.flatnonzero((c[50:64, :, 3] > 0).any(0)).max() - 11:
                sp[ist(sp, weiss)] = (*hell, 255)
        c[80:83, 76:88] = st[80:83, 76:88]   # Strich am Schenkel flackert sonst
        d = ist(c, DUNKELROT)
        d[:58] = False
        c[d, :3] = ROT
        if n == 10:
            c[84:92, 55:62] = (*hell, 255)   # Strichrest im Schweif
        c[-1, :75][c[-1, :75, 3] > 0] = (*um, 255)
        l, zahl = ndimage.label(ist(c, ROT)[:60], structure=ACHT)
        for k in range(1, zahl + 1):   # rote Nase ist im Spiel rosa, Maul und Halsband (größere Flächen) bleiben
            if (l == k).sum() <= 6:
                c[:60][l == k, :3] = ROSA[0]
        if n >= 10:   # Pixels Schweif hat keine Ringel: hell mit Schatten an der Unterkante
            m = c[..., 3] > 0
            t = m & ~ist(c, um, weiss)
            t[:, 67:] = False
            unten = np.zeros(m.shape, bool)
            rand = ist(c, um) | ~m
            for k in (1, 2, 3):
                unten[:-k] |= rand[k:]
            c[t, :3] = hell
            c[t & unten, :3] = grau
        aus.append(c)
    # 0 = Stand; Luft holen, niesen, Schweif zurück
    i = {n: k + 1 for k, n in enumerate(z)}
    folge = ([0, i[4], i[5], i[6], i[7], i[8], i[9], i[8], i[9], i[10], i[11], i[11]]
             + [i[n] for n in range(12, 23)] + [0, 0])
    einbauen(b, "niesen", aus, folge, 75)


# Auge beim Aufstehen (Bild: Zeile, Spalte oben links); im GIF wechselt es zwischen Orange, Rot und Schwarz
AUGE_AUFSTEHEN = {1: (57, 104), 2: (59, 105), 3: (62, 107), 16: (67, 107), 17: (63, 107), 18: (61, 107), 19: (60, 106),
                  20: (59, 106), 21: (59, 106), 22: (59, 106)}


def nr_87():
    b = Bogen("pixel")
    z = laden(87)
    pal = palette(b.get("idle", 0), b.get("niesen", 0), b.get("walk", 0), b.get("fauchen", 1),
                  *[c for c in alt_bilder("pixel", "aufstehen")])
    um = randfarbe(b.get("idle", 0))
    aus = [b.get("idle", 0)] + [kater(b, c, pal, um) for c in z.values()]
    zahl = len(aus)
    auge = aus[0][56:59, 102:107].copy()
    for i, (y, x) in AUGE_AUFSTEHEN.items():
        feld = aus[i][y - 1:y + 4, x - 1:x + 6]
        feld[ist(feld, um) | (feld[..., 0].astype(int) > feld[..., 2] + 20)] = (*HELLGRAU, 255)
        aus[i][y:y + 3, x:x + 5] = auge
    einbauen(b, "aufstehen", aus, [*range(8), 8, 8, 9, *range(10, zahl), zahl - 1], 65)


BASIS = "f5429588"   # main vor P24: daraus kommen Farben alter Posen, damit das Skript wiederholbar bleibt


def alt_bilder(fid, an):
    import io
    import subprocess

    def lies(p):
        return subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:{p}"], capture_output=True, check=True).stdout
    d = json.loads(lies(f"game/daten/figuren/{fid}.json"))
    im = np.asarray(Image.open(io.BytesIO(lies(f"game/grafik/figuren/{fid}.png"))).convert("RGBA"))
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    a = d["animationen"][an]
    return [im[k // sp * h:(k // sp + 1) * h, k % sp * w:(k % sp + 1) * w] for k in range(a["von"], a["von"] + a["bilder"])]


def nr_88():
    b = Bogen("pixel_ziege")
    _breiter_bis(b, 138)
    z = laden(88)
    st = b.get("idle", 0)
    pal, um = palette(st), randfarbe(st)
    zz = [einzelpixel(umriss(groesste(auf_palette(c, pal)), um)) for c in z.values()]
    # Der Kopf flackert beim Abtasten: ein Kopf (Bild 1) für alle, im Wippen des jeweiligen Bildes mitgeführt
    def kopfmaske(c, dx=0, dy=0):
        m = np.zeros(c.shape[:2], bool)
        m[:36 + dy, 80 + dx:] = True
        return m & (c[..., 3] > 0) & ~(ist(c, (255, 255, 255)) & (np.arange(c.shape[1]) < 98 + dx))
    kopf = zz[1]
    km = kopfmaske(kopf)
    aus = []
    for c in zz:
        best = None
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                k, m = np.roll(kopf, (dy, dx), (0, 1)), np.roll(km, (dy, dx), (0, 1))
                e = np.abs(k[m].astype(int) - c[m].astype(int)).sum()
                if best is None or e < best[0]:
                    best = (e, dy, dx)
        _, dy, dx = best
        k, m = np.roll(kopf, (dy, dx), (0, 1)), np.roll(km, (dy, dx), (0, 1))
        n = c.copy()
        n[kopfmaske(c, dx, dy)] = 0
        n[m] = k[m]
        # Spalt zwischen altem und neuem Kopfrand schließen
        loch = (c[..., 3] > 0) & (n[..., 3] == 0) & ndimage.binary_fill_holes(n[..., 3] > 0)
        n[loch] = c[loch]
        aus.append(groesste(n))
    einbauen(b, "gehen", aus, None, 46)


KARTON = (13, 3, 2)   # Linienfarbe des Nudelkartons im Stand


def karton_lage(c):
    """Lage der Kartonwand: erste Zeile unter dem Rand, erste und letzte Spalte."""
    holz = ist(c, (197, 159, 118), (169, 122, 103))
    holz[:56] = holz[73:] = False
    holz[:, :87] = holz[:, 108:] = False
    wand = ndimage.binary_opening(ndimage.binary_closing(holz, np.ones((1, 3), bool)), np.ones((4, 10), bool))
    ys, xs = np.nonzero(wand)
    hell = [y for y in range(ys.min(), ys.max()) if ist(c, (197, 159, 118))[y, 90:103].sum() >= 9]
    y0 = next(y for y in hell if {y + 1, y + 2} <= set(hell))
    zeilen = range(y0 + 1, y0 + 4)
    return y0, int(np.median([xs[ys == y].min() for y in zeilen])), int(np.median([xs[ys == y].max() for y in zeilen]))


def schablone(st, *felder):
    """Ausschnitt des Standbilds aus Rechtecken (Zeile von, bis, Spalte von, bis), alles andere leer."""
    n = np.zeros_like(st)
    for y0, y1, x0, x1 in felder:
        n[y0:y1, x0:x1] = st[y0:y1, x0:x1]
    return n


def drauf(c, *lagen):
    for o in lagen:
        m = o[..., 3] > 0
        c[m] = o[m]
    return c


def verdoppeln(c):
    """Scale2x: doppelt so groß ohne Zwischenfarben, Schrägen bleiben glatt."""
    k = np.pad(c, ((1, 1), (1, 1), (0, 0)), "edge")
    o, u, li, re, m = k[:-2, 1:-1], k[2:, 1:-1], k[1:-1, :-2], k[1:-1, 2:], c
    g = lambda p, q: np.all(p == q, -1)  # noqa: E731
    n = np.repeat(np.repeat(c, 2, 0), 2, 1)
    for (y, x), p, q, r, s in (((0, 0), o, li, re, u), ((0, 1), o, re, li, u), ((1, 0), u, li, re, o), ((1, 1), u, re, li, o)):
        w = g(p, q) & ~g(p, r) & ~g(q, s)
        n[y::2, x::2] = np.where(w[..., None], p, m)
    return n


def gedreht(c, grad, dreh):
    """Pixelgrafik um dreh = (Zeile, Spalte) im Uhrzeigersinn drehen, ohne neue Farben."""
    if not grad:
        return c.copy()
    g = verdoppeln(verdoppeln(verdoppeln(c)))
    w = np.deg2rad(grad)
    y, x = np.indices(c.shape[:2])
    dy, dx = y - dreh[0], x - dreh[1]
    qy = np.floor((dreh[0] + dy * np.cos(w) - dx * np.sin(w) + .5) * 8).astype(int)
    qx = np.floor((dreh[1] + dy * np.sin(w) + dx * np.cos(w) + .5) * 8).astype(int)
    drin = (qy >= 0) & (qy < g.shape[0]) & (qx >= 0) & (qx < g.shape[1])
    return np.where(drin[..., None], g[np.clip(qy, 0, g.shape[0] - 1), np.clip(qx, 0, g.shape[1] - 1)], 0)


HALS = (47, 73)   # Drehpunkt des Kopfes der Rebellin im Stand (Zeile, Spalte)


# Kopf je GIF-Bild: Grad, Versatz nach unten, Versatz nach vorn (am GIF eingemessen und geglättet)
KOPF_LAGEN = [(0, 0, 0), (0, 0, 0), (0, 0, 1), (0, 0, 1), (0, 0, 2), (0, 0, 3), (0, 1, 4), (0, 1, 5), (2, 1, 6), (4, 2, 7),
              (6, 2, 7), (8, 2, 6), (8, 2, 6), (8, 1, 5), (6, 1, 5), (4, 1, 4), (2, 1, 3), (0, 0, 3), (0, 0, 1), (0, 0, 0),
              (0, 0, 0)]
# Bilder, in denen Hand und Nudeln im GIF verschmelzen: ferne Hand aus dem Stand, Versatz (nach unten, nach vorn)
HAND_LAGEN = {0: (0, 0), 1: (-2, 1), 16: (-1, 7), 17: (0, 5), 18: (0, 2), 19: (0, 1), 20: (0, 0)}
# Stäbchen je Bild: Spitze (x, y), Ende (x, y); im GIF sind sie nur gestrichelt zu erkennen
STAEBCHEN = {2: (94, 43, 113, 38), 3: (94, 43, 116, 39), 4: (94, 41, 117, 37), 5: (93, 41, 118, 37), 6: (92, 41, 118, 38),
             7: (93, 41, 118, 38), 8: (95, 42, 118, 38), 9: (95, 42, 118, 38), 10: (95, 42, 118, 38), 11: (96, 42, 119, 39),
             12: (95, 44, 125, 41), 13: (94, 46, 125, 40), 14: (95, 49, 124, 40), 15: (100, 50, 121, 40)}
HELL, NUDEL, NUDELSCHATTEN = (241, 186, 157), (197, 159, 118), (169, 122, 103)


def geneigt(rumpf, c):
    """Oberkörper aus dem Stand, je Zeile der Neigung des Rückens im GIF nachgeführt; ab der Hüfte steht er still."""
    n = rumpf.copy()
    zl = np.arange(48, 102)
    links = np.array([np.nonzero(c[y, :, 3])[0][0] - np.nonzero(rumpf[y, :, 3])[0][0] for y in zl])
    neigung = np.polyfit(zl, np.clip(links, -3, 8), 2)
    for y in range(39, 102):
        n[y] = np.roll(rumpf[y], int(round(np.polyval(neigung, max(y, 48)))), 0)
    return n


def ferner_aermel(c, um):
    """Ärmel des fernen Arms aus dem GIF, hinter Rumpf und Karton."""
    y, x = np.indices(c.shape[:2])
    r = c[..., :3].astype(int)
    m = (c[..., 3] > 0) & ~((r[..., 0] > 100) & (r[..., 0] > r[..., 2] + 25)) & (x >= 90) & (y >= 50) & (y < 86)
    m = ndimage.binary_opening(m, np.ones((3, 3), bool))
    n = np.zeros_like(c)
    n[m] = (57, 54, 51, 255)
    n[m & (r.sum(-1) < 125)] = (26, 15, 15, 255)
    return umriss(einzelpixel(n), um)


def essen_vorn(c, rand, um, hand=None, staebchen=None):
    """Nudeln, ferne Hand und Stäbchen aus dem GIF in den Farben des Standbilds. hand: Hand aus dem Stand statt der im GIF."""
    y, x = np.indices(c.shape[:2])
    r = c[..., :3].astype(int)
    an = c[..., 3] > 0
    haut = ist(c, HELL)
    m = an & (r[..., 0] > 100) & (r[..., 0] > r[..., 2] + 25) & (y < rand)
    m &= (x >= 97) | (x >= 87) & (y >= 41) & ~haut | (x >= 87) & (y >= rand - 4)
    m = ndimage.binary_opening(m & (y >= 36), np.ones((2, 2), bool))
    m |= ndimage.binary_closing(m, np.ones((3, 3), bool)) & an & ~ist(c, um)
    n = np.zeros_like(c)
    if hand is None:
        faust = ndimage.binary_opening(m & (y < rand - 4) & (x >= 98), np.ones((3, 3), bool))
    else:
        faust = np.zeros(m.shape, bool)
    nudeln = m & ~faust
    n[nudeln] = (*NUDEL, 255)
    n[nudeln & (x % 3 == 1) & (y < rand - 2)] = (*NUDELSCHATTEN, 255)   # einzelne Nudeln
    if staebchen:
        xa, ya, xb, yb = staebchen
        for q in range(xa, xb + 1):
            f = (q - xa) / (xb - xa)
            for y_ in (ya + f * (yb - ya), ya + 1 + f * (yb + 2 - ya)):
                n[int(round(y_)), q] = (*um, 255)
    n[faust] = (*HELL, 255)
    n[nudeln & ndimage.binary_dilation(faust, KREUZ)] = (*KARTON, 255)
    aussen = ndimage.binary_dilation(m, KREUZ) & ~m & (n[..., 3] == 0) & (y < rand)
    n[aussen] = (*um, 255)
    if faust.any():   # Finger wie im Stand: drei kurze Linien
        ys, xs = np.nonzero(faust)
        for k in (2, 4, 6):
            zeile = xs[ys == ys.min() + k]
            if len(zeile):
                n[ys.min() + k, zeile.min():zeile.min() + 4] = (*KARTON, 255)
    if hand is not None:
        drauf(n, hand)
    return n


def nr_89():
    b = Bogen("rebellin")
    z = laden(89)
    st = b.get("idle", 0)
    pal, um = palette(st), randfarbe(st)
    kopf = schablone(st, (0, 39, 40, 110), (39, 44, 62, 88), (44, 48, 67, 86))
    griff = schablone(st, (61, 68, 89, 110), (68, 74, 86, 110), (74, 86, 87, 105))   # Karton und nahe Hand
    griff[63, 90:104] = (*KARTON, 255)   # Rand des Kartons durchgehend schwarz
    essen = schablone(st, (40, 61, 88, 115), (61, 63, 100, 110))   # ferne Hand mit Stäbchen, Nudeln, Klappen
    faust = schablone(st, (40, 49, 95, 115), (49, 57, 97, 115))
    rumpf = st.copy()
    for teil in (kopf, griff, essen):
        rumpf[teil[..., 3] > 0] = 0
    roh = {n: groesste(auf_palette(c, pal)) for n, c in z.items()}
    y0 = ndimage.median_filter(np.array([karton_lage(c)[0] for c in roh.values()]), size=3, mode="nearest")
    aus = []
    for i, (c, (grad, dy, dx), rand) in enumerate(zip(roh.values(), KOPF_LAGEN, y0)):
        n = drauf(np.zeros_like(st), ferner_aermel(c, um), geneigt(rumpf, c))
        drauf(n, np.roll(gedreht(kopf, grad, HALS), (dy, dx), (0, 1)))
        loch = ndimage.binary_closing(np.pad(n[..., 3] > 0, 4), np.ones((1, 7), bool))[4:-4, 4:-4] & (n[..., 3] == 0)
        loch[:40] = loch[50:] = loch[:, 80:] = False
        n[loch] = (*KARTON, 255)   # Spalt zwischen Nacken und Kragen
        if i in (0, 20):   # Anfang und Ende wie im Stand
            drauf(n, essen)
        elif i in HAND_LAGEN:
            drauf(n, essen_vorn(c, rand, um, np.roll(faust, HAND_LAGEN[i], (0, 1))))
        else:
            drauf(n, essen_vorn(c, rand, um, staebchen=STAEBCHEN[i]))
        drauf(n, np.roll(griff, 0 if i in (0, 20) else rand - 63, 0))
        aus.append(groesste(n))
    einbauen(b, "essen", aus, None, 105)


def schmidt_pflege(c, pal, um):
    c = groesste(auf_palette(c, pal))
    rosa = pal[np.argmin(np.abs(pal.astype(int) - (232, 138, 180)).sum(1))]
    r = c[..., :3].astype(int)
    m = (c[..., 3] > 0) & (r[..., 0] > 150) & (r[..., 0] - r[..., 1] > 55) & (r[..., 2] - r[..., 1] > 5)
    m[:140] = False   # nur Hausschuhe
    c[m, :3] = rosa
    return einzelpixel(umriss(c, um))


def nr_90():
    b = Bogen("schmidt")
    _breiter_bis(b, 170)
    z = laden(90)
    st = b.get("idle", 0)
    pal, um = palette(st), randfarbe(st)
    aus = [st] + [schmidt_pflege(c, pal, um) for c in z.values()]
    n = len(aus)
    einbauen(b, "hausschuh", aus, [0, *range(1, n), 0], 75)


HAUT, HAUTSCHATTEN, LINIE, WEISS = (243, 192, 165), (189, 127, 138), (28, 17, 14), (239, 240, 237)


def arm_farben(c, um):
    """Schmidts Arm: Ärmel nur braun, Manschette weiß, Hand nur Haut, Schatten und Linie (keine Haar- oder Mappenfarben)."""
    r = c[..., :3].astype(int)
    a = (c[..., 3] > 0) & ~ist(c, um)
    hell = r @ (.3, .59, .11)
    braun = a & (r[..., 0] < 145) & (r[..., 0] - r[..., 2] > 40) & (np.abs(r[..., 1] - r[..., 0] * .67) < 14)
    kern = ndimage.binary_opening(braun | a & (hell < 45), np.ones((5, 5), bool))
    weiss = ist(c, WEISS, (155, 185, 184))
    aermel = ndimage.binary_dilation(kern, ACHT) & a & ~weiss
    hand = groesste(np.where((a & ~aermel)[..., None], c, 0))[..., 3] > 0   # der Rest sind Ärmelecken an der Schulter
    aermel = a & ~hand
    ersetzen(c, aermel & ~braun & (hell >= 45), aermel & braun)
    c[aermel & (hell < 45), :3] = LINIE
    c[hand, :3] = HAUTSCHATTEN
    c[hand & ((hell > 175) | (r[..., 0] > 200) & (r[..., 1] > 180)), :3] = HAUT
    c[hand & (hell < 45), :3] = LINIE
    if kern.any():
        c[hand & (ndimage.distance_transform_edt(~aermel) <= 2), :3] = WEISS   # Manschette
    return einzelpixel(c)


def nr_91():
    b = Bogen("schmidt")
    _breiter_bis(b, 170)
    z = laden(91)
    st = b.get("idle", 0)
    pal, um = palette(st), randfarbe(st)
    aus = [st]
    vorn = np.nonzero(st[60:105, :, 3].any(0))[0].max()   # Vorderkante des Jacketts
    for n, c in z.items():
        if n == 0:
            continue
        c = schmidt_pflege(c, pal, um)
        # Nur der ferne Arm bewegt sich, alles andere bleibt der Stand
        m = np.zeros(c.shape[:2], bool)
        m[55:135, vorn:] = True
        k = st.copy()
        a = m & (c[..., 3] > 0)
        # Zeilen, in denen nur die Jackenkante um ein, zwei Pixel wackelt, bleiben Stand (sonst lose Punkte)
        weit = a[:, vorn + 3:].any(1)
        weit |= np.roll(weit, -1) | np.roll(weit, -2)
        a &= weit[:, None]
        voll = a[:, vorn:vorn + 4].all(1)
        if a[:, vorn + 25:].any():   # unter der Achsel ebenso, wenn der Arm schräg nach unten zeigt
            unten = np.arange(len(voll)) > np.nonzero(voll)[0].max()
            a[unten, vorn:vorn + 4] = False
        a = groesste(np.where((ndimage.binary_opening(a, np.ones((2, 2), bool)))[..., None], c, 0))
        c = arm_farben(umriss(a, um), um)
        neu = (c[..., 3] > 0) & ((st[..., 3] == 0) | ist(st, um))
        k[neu] = c[neu]
        aus.append(groesste(k))
    i = {n: j for j, n in enumerate(z)}
    folge = [0, *[i[n] for n in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 14, 13, 16, 17, 18, 19, 20, 21, 22)], 0]
    einbauen(b, "kopierer", aus, folge, 75)


def klinge(c, y0, y1, x0, faktor, seite):
    """Klinge ab x0 (Parierstange) auf faktor ihrer Länge kürzen; seite 1 = nach rechts, -1 = nach links."""
    n = c.copy()
    ende = c.shape[1] if seite > 0 else -1
    xs = np.arange(x0, ende, seite)
    n[y0:y1, xs] = 0
    for k, x in enumerate(xs):
        q = int(round(k / faktor))
        if q < len(xs):
            n[y0:y1, x] = c[y0:y1, xs[q]]
    return n


# Bild: (Zeilen der Klinge, erste Klingenspalte, Länge, Richtung). Im GIF bleibt die Klinge von vorn gleich lang und springt
# dann auf die andere Seite; hier verkürzt sie sich, bis sie auf den Betrachter zeigt, und wächst links wieder.
KLINGEN = {7: (31, 39, 140, .92, 1), 8: (33, 40, 135, .82, 1), 9: (33, 39, 129, .7, 1), 10: (33, 39, 126, .58, 1),
           11: (33, 39, 123, .46, 1), 12: (33, 39, 121, .35, 1), 13: (33, 39, 119, .24, 1), 14: (33, 39, 115, .13, 1),
           15: (33, 38, 112, .22, 1), 16: (28, 38, 79, .5, -1), 17: (28, 38, 74, .75, -1), 18: (28, 38, 70, .9, -1)}
# Augen, die beim Abtasten fast weiß wurden: Bild -> (Zeile, Spalte) oben links
AUGEN = {13: (24, 102), 14: (24, 110), 16: (24, 97), 20: (24, 82), 21: (24, 78), 22: (25, 75), 23: (24, 75), 24: (24, 76),
         25: (22, 76)}


def nr_92():
    b = Bogen("schmiede_ziege")
    z = laden(92)
    st = b.get("idle", 0)
    pal, um = palette(st, b.get("idle", 1)), randfarbe(st)
    aus = []
    for c in z.values():
        c = groesste(auf_palette(c, pal))
        r = c[..., :3].astype(int)
        rot = (c[..., 3] > 0) & (r[..., 0] > r[..., 2] + 12) & (r.sum(-1) < 230)
        rot[:80] = False
        c[rot, :3] = um   # Hufe
        c = einzelpixel(umriss(c, um))
        # Krümel im weißen Fell
        weiss = ist(c, (255, 255, 255))
        l, n = ndimage.label((c[..., 3] > 0) & ~weiss, structure=ACHT)
        l[:38] = 0
        for k in range(1, n + 1):
            if 0 < (l == k).sum() <= 5:
                c[l == k, :3] = 255
        i = len(aus)
        if i in KLINGEN:
            y0, y1, x0, faktor, seite = KLINGEN[i]
            c = klinge(c, y0, y1, x0, faktor, seite)
        if i == 15:   # Kopf dreht schon nach links: Schwert um die Maulmitte gespiegelt
            c[33:38, 82:123] = c[33:38, 82:123][:, ::-1]
        if i in AUGEN:
            y, x = AUGEN[i]
            c[y:y + 2, x:x + 2, :3] = um
        aus.append(c)
    n = len(aus)
    einbauen(b, "drehen", aus, [*range(n), *[n - 1] * 6, *range(n - 2, -1, -1)], 60)


def stirnband(st, um):
    """Maske des schwarzen Bandes im Stand (Zelle 140×161)."""
    y, x = np.indices(st.shape[:2])
    ab = np.abs((86 - 64) * (y - 64) - (51 - 64) * (x - 64)) / np.hypot(22, 13)
    return ist(st, um) & (ab < 2.6) & (x >= 63) & (x <= 86) & (y >= 49) & (y <= 65)


# Im GIF verliert er das Stirnband ab Bild 4. Aufrechter Kopf: Band aus dem Stand um (dx, dy) versetzt; Kopf im Nacken:
# Linie von der Schläfe zum Hinterkopf
SCHATTENHAUT = (196, 132, 104)
BAND_VERSATZ = {4: (-2, -2), 5: (-2, -1), 6: (-4, -2), 7: (-6, -2), 8: (-9, -2), 9: (-12, -2)}
BAND_LINIE = {10: (65, 50, 54, 62), 11: (66, 44, 60, 51), 16: (62, 44, 51, 57), 17: (63, 44, 51, 57)}


# Ziel-GIF-Bild, Quelle, Hand in der Quelle (x0, x1, bis Zeile), Versatz
HAENDE = [(11, 10, (67, 87, 26), (-20, -7)), (16, 17, (31, 50, 32), (-2, -6))]


def hautrein(c):
    """Schreiber: braune Sprenkel (bis 8 Pixel, ohne Kontakt zur Kontur) in der Haut an die Umgebung angleichen."""
    for f in ((184, 111, 80), (194, 133, 105), (228, 166, 114)):
        l, n = ndimage.label(ist(c, f), structure=KREUZ)
        for k in range(1, n + 1):
            m = l == k
            if m.sum() > 8:
                continue
            nb = c[ndimage.binary_dilation(m, KREUZ) & ~m]
            haut = nb[(nb[:, 3] > 0) & (nb[:, :3].astype(int).sum(1) > 300) & (nb[:, :3].astype(int).sum(1) < 560)]
            if len(haut) >= len(nb) * .7:
                w, z = np.unique(haut[:, :3], axis=0, return_counts=True)
                c[m, :3] = w[z.argmax()]
    return c


def nr_93():
    b = Bogen("schreiber")
    _breiter_bis(b, 140)
    _hoeher(b, 161 - b.H)
    z = laden(93)
    st = b.get("idle", 0)
    pal, um = palette(st), randfarbe(st)
    aus = [st]
    nur = np.ones(st.shape[:2], bool)
    nur[-2:] = False
    band = stirnband(st, um)
    for nr, c in z.items():
        c = hautrein(einzelpixel(umriss(groesste(auf_palette(c, pal)), um, nur)))
        if nr == 8:   # winziger Spalt zwischen Kinn und Arm
            c[73:82, 74:85] = (*SCHATTENHAUT, 255)
        if nr in BAND_VERSATZ:
            dx, dy = BAND_VERSATZ[nr]
            c[np.roll(band, (dy, dx), (0, 1))] = (*um, 255)
        if nr in BAND_LINIE:
            xa, ya, xb, yb = BAND_LINIE[nr]
            for x in range(xb, xa + 1):
                y = round(ya + (xa - x) * (yb - ya) / (xa - xb))
                for q in range(y, y + (1 if x > xa - 2 else 2)):
                    if c[q, x, 3]:
                        c[q, x, :3] = um
        aus.append(c)
    i = {n: k + 1 for k, n in enumerate(z)}
    # Beim vollen Strecken schneidet der GIF-Rand die nahe Hand ab: ganze Hand aus dem Nachbarbild ans Handgelenk setzen
    for ziel, quelle, (x0, x1, y1), (dx, dy) in HAENDE:
        hand = aus[i[quelle]][:y1, x0:x1].copy()
        aus[i[ziel]][:y1 + dy, x0 + dx - 6:x1 + dx + 4] = 0
        aus[i[ziel]][:y1 + dy, x0 + dx:x1 + dx] = hand[-dy:]
    hin = [0, 0, *[i[n] for n in (3, 4, 5, 6, 7, 8, 9, 10, 11)]]
    halt = [i[16]] * 6 + [i[17]] * 2 + [i[16]] * 6
    einbauen(b, "strecken_gaehnen", aus, hin + halt + hin[::-1], 100)


if __name__ == "__main__":
    if sys.argv[1:2] == ["quellen"]:
        quellen(sys.argv[2])
    else:
        for nr in map(int, sys.argv[1:] or AUFTRAG):
            globals()[f"nr_{nr}"]()
