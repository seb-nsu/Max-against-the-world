"""Paket P16 (21.12.2026): Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 232–244, Weg C).

Wie gesten7–15_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: Philosoph bart_kratzen, laterne_spaehen; Pixel benommen, entsetzt, heldenpose, kabel, kerzengerade,
morse, tasse. Ausgelassen (kein Sprung im Spieltempo): Piepsi piepen (Blinken gewollt), Pixel auf_schrank und
handtuch_schlafen (nur eine Pose), Pixel schlafen (Atemschleife).

Rohbilder: quellen/stufe_c/pl16_<fid>_<anim>_<ab>.png (Streifen aus 9 Bildern: Pose A wie hochgeladen, dann
Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B). Die Lage kommt über Bild 0 zurück.
Aufruf: python3 tools/nacharbeit/gesten16_pixellab.py [fid ...]
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (anhaengen, krumen_weg)

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
BASIS = "f5429588"   # main vor P16: daraus kommen die alten Folgen
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("philosoph", "bart_kratzen"): [(0, 2)],
    ("pixel", "entsetzt"): [(0, 1)],
}
ZWISCHEN = {}   # höchstens so viele Zwischenbilder je Wechsel (sonst MAX_ZWISCHEN)
AUSLASSEN = {}   # (fid, anim, von, nach): PixelLab-Bilder (1–8), die nicht genommen werden
UNTERKOERPER = {}
KOPF = {}
NUR_RUMPF = set()   # (fid, anim, von, nach): nur die größte zusammenhängende Fläche behalten (lose Teile weg)
WEGLASSEN = {   # (fid, anim): gezeichnete Posen, die aus der Folge fallen (Zeit geht an die nächste)
    ("philosoph", "bart_kratzen"): {1},   # Pose 1 ist kleiner und anders gezeichnet als Stand und Pose 2
}
ERSATZ = {}   # (fid, anim, von, nach): Wechsel ohne eigenen Lauf, spielt den genannten rückwärts
NUR_BILDER = {}
FLECKEN = {}
UMKEHR = {}
STREIFEN = {}
HOSE = {}
KRUMEN = {}
MINDEST = {}   # (fid, anim): Mindestabstand eines Zwischenbilds zu beiden Posen (Anteil am Posenabstand, sonst 0,12)


def basis_anim(fid, an):
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    return d["animationen"][an]


def alte_folge(fid, an):
    """Folge vor P16 als (Pose, Schritte), aus BASIS gelesen, damit das Skript wiederholbar bleibt."""
    lauf = []
    b = basis_anim(fid, an)
    for p in b.get("folge", list(range(b["bilder"]))):   # ohne „folge“ spielt die Geste die Bilder der Reihe nach
        if lauf and lauf[-1][0] == p:
            lauf[-1][1] += 1
        else:
            lauf.append([p, 1])
    weg = WEGLASSEN.get((fid, an), set())
    aus, rest = [], 0
    for p, n in lauf:
        if p in weg:
            rest += n
        elif aus and aus[-1][0] == p:
            aus[-1][1] += n + rest
            rest = 0
        else:
            aus.append([p, n + rest])
            rest = 0
    return [tuple(x) for x in aus]


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


FARBMASS = {   # (fid, anim): Bewegung liegt innerhalb des Umrisses, darum zählt hier auch die Farbe
    ("philosoph", "bart_kratzen"),   # die Hand wandert vor dem Fass zum Kinn, der Umriss ist ab Bild 2 fertig
}
_farbe = False   # wird in bauen() je Geste gesetzt


def umriss_abstand(x, y):
    """Pixel, die nur in einem der beiden Bilder deckend sind; PixelLab zeichnet die Fläche jedes Bild leicht anders,
    der Umriss zeigt die echte Bewegung. Bei FARBMASS zählen auch deutlich andersfarbige Pixel (Summe > 120)."""
    m = (x[..., 3] > 0) != (y[..., 3] > 0)
    if _farbe:
        beide = (x[..., 3] > 0) & (y[..., 3] > 0)
        m |= beide & (np.abs(x[..., :3].astype(int) - y[..., :3].astype(int)).sum(-1) > 120)
    return int(m.sum())


def unterste(c):
    return np.nonzero((c[..., 3] > 0).any(1))[0][-1]


def auf_boden(c, boden):
    dy = boden - unterste(c)
    if dy == 0:
        return c
    n = np.zeros_like(c)
    if dy > 0:
        n[dy:] = c[:-dy]
    else:
        n[:dy] = c[-dy:]
    return n


def palette_von(*posen):
    px = np.concatenate([p[p[..., 3] > 0][:, :3] for p in posen])
    return np.unique(px, axis=0).astype(int)


def auf_palette(c, pal):
    n = c.copy()
    a = n[..., 3] > 127
    rgb = n[a][:, :3].astype(int)
    idx = np.empty(len(rgb), int)
    for s in range(0, len(rgb), 4096):   # stückweise, sonst wird die Abstandsmatrix groß
        d = ((rgb[s:s + 4096, None, :] - pal[None]) ** 2).sum(-1)
        idx[s:s + 4096] = d.argmin(1)
    n[a, :3] = pal[idx]
    n[a, 3] = 255
    n[~a] = 0
    return n


def fleck_weg(c, box, farben):
    """Fremdfarben im Kasten mit der Farbe des nächsten anderen deckenden Nachbarn füllen."""
    x0, y0, x1, y1 = box
    n = c.copy()
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m[y0:y1, x0:x1] |= (c[y0:y1, x0:x1, 3] > 0) & np.all(c[y0:y1, x0:x1, :3] == f, axis=-1)
    gut = (c[..., 3] > 0) & ~m
    _, (iy, ix) = ndimage.distance_transform_edt(~gut, return_indices=True)
    n[m] = c[iy[m], ix[m]]
    return n


def hose_flecken_weg(c, a, e, y0, y1, vorbild):
    """Flecken auf der Hose: In den Zeilen y0–y1 sind die zwei häufigsten Farben beider Posen der Hosenstoff. Alles
    andere außer der Kontur ist Falte oder Fleck; Falten sind 1–2 px schmal, Flecken flächig. Was eine Öffnung mit
    3×3 übersteht (samt Rand), bekommt die Farbe der näheren Pose an derselben Stelle, wenn dort Stoff ist (sonst
    wird die Hose fleckig hell-dunkel), sonst die des nächsten Stoffpixels."""
    beide = np.concatenate([p[y0:y1][p[y0:y1, :, 3] > 0][:, :3] for p in (a, e)])
    farben, zahl = np.unique(beide, axis=0, return_counts=True)
    stoff = farben[np.argsort(zahl)[-2:]]
    kontur = farben[np.argmin(farben.sum(1))]
    t = c[y0:y1]
    deck = t[..., 3] > 0
    ist_stoff = np.zeros(deck.shape, bool)
    for f in stoff:
        ist_stoff |= np.all(t[..., :3] == f, axis=-1)
    m = deck & ~ist_stoff & ~np.all(t[..., :3] == kontur, axis=-1)
    fleck = ndimage.binary_dilation(ndimage.binary_opening(m, np.ones((3, 3), bool)), mask=m, iterations=3)
    if not fleck.any():
        return c
    n = c.copy()
    gut = np.zeros(c.shape[:2], bool)
    gut[y0:y1] = deck & ist_stoff
    _, (iy, ix) = ndimage.distance_transform_edt(~gut, return_indices=True)
    voll = np.zeros(c.shape[:2], bool)
    voll[y0:y1] = fleck
    n[voll] = c[iy[voll], ix[voll]]
    vs = np.zeros(c.shape[:2], bool)
    for f in stoff:
        vs |= (vorbild[..., 3] > 0) & np.all(vorbild[..., :3] == f, axis=-1)
    aus_pose = voll & vs
    n[aus_pose] = vorbild[aus_pose]
    # Direkt unter dem Jackensaum (8 Zeilen über y0) liegt der Saum je Bild anders hoch; dort nur Flecken tilgen,
    # wo die nähere Pose an derselben Stelle Stoff hat
    o0 = max(0, y0 - 8)
    t = n[o0:y0]
    m = (t[..., 3] > 0) & vs[o0:y0] & ~np.all(t[..., :3] == kontur, axis=-1)
    for f in stoff:
        m &= ~np.all(t[..., :3] == f, axis=-1)
    oben = np.zeros(c.shape[:2], bool)
    oben[o0:y0] = ndimage.binary_dilation(ndimage.binary_opening(m, np.ones((2, 3), bool)), mask=m, iterations=2)
    n[oben] = vorbild[oben]
    return n


def ecke(c):
    ys, xs = np.nonzero(c[..., 3] > 0)
    return xs.min(), ys.max()


def verschoben(c, dx, dy, W, H):
    n = np.zeros((H, W, 4), c.dtype)
    h, w = c.shape[:2]
    sx0, sy0 = max(0, -dx), max(0, -dy)
    tx0, ty0 = max(0, dx), max(0, dy)
    bw, bh = min(w - sx0, W - tx0), min(h - sy0, H - ty0)
    n[ty0:ty0 + bh, tx0:tx0 + bw] = c[sy0:sy0 + bh, sx0:sx0 + bw]
    return n


def loecher_fuellen(c, vorbild, beide):
    """PixelLab lässt in Hosen und Ärmeln manchmal durchsichtige Stellen und schmale Schlitze (Kalle: helle Flecken
    am Bein). Eingeschlossene Löcher und schmale Schlitze (bis etwa 6 px) füllen, aber nur dort, wo beide Posen
    deckend sind (sonst schlösse es die Lücke zwischen Arm, Hand und Gesicht), mit der Farbe der näheren Pose an derselben Stelle,
    sonst mit der des nächsten deckenden Nachbarn."""
    voll = c[..., 3] > 0
    zu = ndimage.binary_closing(np.pad(voll, 4), iterations=3)[4:-4, 4:-4]
    loch = (ndimage.binary_fill_holes(voll) | zu) & ~voll & beide
    if not loch.any():
        return c
    n = c.copy()
    _, (iy, ix) = ndimage.distance_transform_edt(~voll, return_indices=True)
    n[loch] = c[iy[loch], ix[loch]]
    aus_pose = loch & (vorbild[..., 3] > 0)
    n[aus_pose] = vorbild[aus_pose]
    return n


def zwischenbilder(fid, an, v, z, anfang, ende):
    """Rohstreifen: Bild 0 = Pose A wie hochgeladen, dann PixelLab-Bild 1 bis 8 (das letzte ≈ Pose B).
    Bild 0 legt die Lage fest; ist die Zelle inzwischen breiter oder die Figur verschoben (andere PRs),
    wandern die Zwischenbilder mit."""
    quelle, rueck = (an, f"{v}{z}"), False
    if (fid, an, v, z) in UMKEHR:
        quelle, rueck = UMKEHR[(fid, an, v, z)], True
    s = np.asarray(Image.open(QUELLEN / f"pl16_{fid}_{quelle[0]}_{quelle[1]}.png").convert("RGBA"))
    n = STREIFEN.get((fid, an, v, z), 9)
    w = s.shape[1] // n
    rb = [s[:, i * w:(i + 1) * w].copy() for i in range(n)]
    weg = AUSLASSEN.get((fid, an, v, z), set())
    (x0, y0), (x1, y1) = ecke(rb[0]), ecke(ende if rueck else anfang)   # rückwärts: Bild 0 ist Pose B
    H, W = anfang.shape[:2]
    kz, kb = KOPF.get((fid, an, v, z), (0, set()))
    roh = []
    for i, c in enumerate(rb[1:-1], 1):
        if i in weg:
            continue
        c = verschoben(c, x1 - x0, y1 - y0, W, H)
        if i in kb:
            xs = np.nonzero((ende[:kz - 14, :, 3] > 0).any(0))[0]   # Kopfbreite über dem Kinn, ohne Schultern
            c[:kz, xs.min():xs.max() + 1] = ende[:kz, xs.min():xs.max() + 1]
        roh.append(c)
    if rueck:
        roh = roh[::-1]
    roh = roh[:NUR_BILDER.get((fid, an, v, z), len(roh))]
    a, e = anfang, ende
    pal = palette_von(a, e)
    beide = (a[..., 3] > 0) & (e[..., 3] > 0)
    weit = umriss_abstand(a, e)
    aus = []
    for c in roh:
        c = auf_palette(c, pal)
        if (fid, an, v, z) in NUR_RUMPF:   # vor dem Löcherfüllen, sonst wachsen lose Striche an den Kopf
            lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
            if n > 1:
                c[lab != 1 + int(np.argmax(ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))))] = 0
        # Boden zwischen den Unterkanten beider Posen nach Fortschritt (Opa steht in mehl_lachen gezeichnet 6 px
        # höher als im Stand; sonst spränge er im letzten Schritt)
        da, de = umriss_abstand(c, a), umriss_abstand(c, e)
        c = auf_boden(c, int(round(unterste(a) + (unterste(e) - unterste(a)) * da / max(1, da + de))))
        c = loecher_fuellen(c, a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e, beide)
        if (fid, an) in HOSE:
            c = hose_flecken_weg(c, a, e, *HOSE[(fid, an)],
                                 vorbild=a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e)
        if (fid, an, v, z) in FLECKEN:
            c = fleck_weg(c, *FLECKEN[(fid, an, v, z)])
        c = sc.krumen_weg(c, KRUMEN.get((fid, an, v, z), 4))
        if (fid, an) in UNTERKOERPER:
            y = UNTERKOERPER[(fid, an)]
            c[y:] = (a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e)[y:]
        if min(umriss_abstand(c, a), umriss_abstand(c, e)) >= MINDEST.get((fid, an), 0.12) * weit:
            aus.append(c)
    zahl = ZWISCHEN.get((fid, an), MAX_ZWISCHEN)
    if len(aus) > zahl:
        # Nach Fortschritt der Bewegung auswählen, nicht nach Bildnummer: PixelLab macht die Bewegung oft in zwei,
        # drei Bildern und zeichnet danach fast die Endpose; gleichmäßig nach Nummer verlöre das Mittelbild.
        t = [umriss_abstand(c, a) / max(1, umriss_abstand(c, a) + umriss_abstand(c, e)) for c in aus]
        wahl = []
        for ziel in np.linspace(0, 1, zahl + 2)[1:-1]:
            frei = [i for i in range(len(aus)) if i not in wahl]
            wahl.append(min(frei, key=lambda i: abs(t[i] - ziel)))
        aus = [aus[i] for i in sorted(wahl)]
    return aus


FASS_FEST = {   # (fid, anim): Fass und Lampenschein aus Pose 0 in allen anderen Bildern (die gezeichneten Posen haben
    # den Fassrand anders gezogen und keinen Lampenschein, das Fass zuckte beim Start und Ende der Geste)
    ("philosoph", "bart_kratzen"),
    ("philosoph", "laterne_spaehen"),
}
FASS_FREI = {   # (fid, anim): Kästen (x0, y0, x1, y1), die nicht aus Pose 0 kommen: die Öllampe wird angehoben, Lampe
    # und Lichtschein am Boden müssen dort verschwinden, oben neben dem Gesicht kommt der Schein dazu
    ("philosoph", "laterne_spaehen"): [(112, 84, 145, 124), (120, 20, 158, 84)],
}
FASS_FARBEN = [(184, 111, 80), (115, 62, 57), (62, 39, 49), (24, 20, 37)]   # Holz, Holz dunkel, Fassinneres, Kontur
FASS_RAND = {   # (fid, anim): rechter Fassrand geschlossen (Animationsprüfung 24.12.): Im Stand verdeckt der Zeigearm den
    # Rand in den Zeilen 45 bis 61; dort fehlte er in allen späteren Bildern, und der Lichtschein der angehobenen Lampe
    # lief über den Rand hinaus. Der Rand wird aus den Nachbarzeilen ergänzt und über Fass und Schein gelegt; Hand,
    # Lampe und Gewand bleiben davor.
    ("philosoph", "bart_kratzen"),
    ("philosoph", "laterne_spaehen"),
}
RAND_ZEILEN = (42, 62)   # letzte freie Zeile (mit Außenkontur) über und erste unter dem Arm
RAND_AB_X = 135          # nur die rechte Seite des Fasses
FLECKEN = {   # (fid, anim): Kästen (x0, y0, x1, y1) mit losen Resten der gezeichneten Pose 2 (Fingerstummel am Fassrand,
    # Gewandlinie neben der Lampe); kleine Figurteile dort kommen aus Pose 0, solange keine Hand in der Nähe ist
    ("philosoph", "bart_kratzen"): [(144, 48, 153, 56), (133, 84, 146, 93)],
}


def fassfarbe(x):
    f = np.zeros(x.shape[:2], bool)
    for col in FASS_FARBEN:
        f |= np.all(x[..., :3] == col, axis=-1)
    return f & (x[..., 3] > 0)


def rand_vorlage(pose0):
    """Pose 0 mit ergänztem rechtem Fassrand: In den verdeckten Zeilen wird das Randprofil (8 px bis zur Außenkante) der
    nächsten freien Zeile an die zwischen beiden freien Zeilen gemittelte Außenkante gesetzt, rechts davon ist leer."""
    r = pose0.copy()
    y0, y1 = RAND_ZEILEN
    kante = {y: int(np.where(pose0[y, :, 3] > 0)[0].max()) for y in (y0, y1)}
    for y in range(y0 + 1, y1):
        q = y0 if y - y0 < y1 - y else y1
        e = round(kante[y0] + (kante[y1] - kante[y0]) * (y - y0) / (y1 - y0))
        r[y, e + 1:] = 0
        r[y, e - 7:e + 1] = pose0[q, kante[q] - 7:kante[q] + 1]
    return r


def flecken_weg(c, ref, kaesten, groesse=12):
    """Kleine Figurteile (nicht Fassfarbe) in den Kästen durch ref ersetzen, wenn kein großes Teil daneben liegt."""
    n = c.copy()
    f = (n[..., 3] > 0) & ~fassfarbe(n)
    lab, anz = ndimage.label(f, np.ones((3, 3), bool))
    gr = np.bincount(lab.ravel(), minlength=anz + 1)
    gross = ndimage.binary_dilation(np.isin(lab, np.where(gr > groesse)[0][1:]), np.ones((5, 5), bool))
    for x0, y0, x1, y1 in kaesten:
        for i in set(np.unique(lab[y0:y1, x0:x1])) - {0}:
            m = lab == i
            if gr[i] <= groesse and not (m & gross).any():
                n[m] = ref[m]
    return n


def fass_rand(c, vorlage):
    """Rechten Fassrand aus der Vorlage über Fassfarben und Leere legen, Fassfarben außerhalb des Fasses entfernen."""
    n = c.copy()
    aussen = vorlage[..., 3] == 0
    band = ndimage.binary_dilation(aussen, np.ones((3, 3), bool), iterations=5) & ~aussen & fassfarbe(vorlage)
    band[:, :RAND_AB_X] = False
    setzen = band & ((n[..., 3] == 0) | fassfarbe(n))
    n[setzen] = vorlage[setzen]
    weg = aussen & fassfarbe(n)
    weg[:, :RAND_AB_X] = False
    n[weg] = 0
    return n


def fass_fest(c, ref, frei=None):
    """Alles, was in keinem der beiden Bilder zur Figur gehört (Figurfarben samt 1 px Kontur), kommt aus ref,
    außer im Kasten frei."""
    def figur(x):
        f = x[..., 3] > 0
        for col in FASS_FARBEN:
            f &= ~np.all(x[..., :3] == col, axis=-1)
        return ndimage.binary_dilation(f, np.ones((3, 3), bool))
    n = c.copy()
    fest = ~figur(c) & ~figur(ref)
    for x0, y0, x1, y1 in frei or []:
        fest[y0:y1, x0:x1] = False
    n[fest] = ref[fest]
    return n


PIXEL_HELL = (192, 203, 220)
PIXEL_MITTEL = (168, 180, 201)
PIXEL_WEISS = (255, 255, 255)
PIXEL_KONTUR = (38, 43, 68)
PIXEL_GELB = (254, 174, 52)
PIXEL_ROT = (255, 0, 68)
PIXEL_CYAN = (44, 232, 245)
PIXEL_GRAU = (139, 155, 180)
PIXEL_DUNKEL = (90, 105, 136)


def pixel_wie_stand(c):
    """Animationsprüfung 24.12. (entsetzt): Die gezeichnete Schreckpose und die Zwischenbilder haben dunkleres Fell, keine
    weiße Brust, eine graue oder gelbe Marke und schwarze Striche am Schwanz. Fell eine Stufe heller wie im Stand (ohne
    weiße Brust: hell wird weiß, mittel wird hell), die Marke am Halsbandende wird cyan, übriges Schwarz wird Kontur."""
    gleich = lambda col: np.all(c[..., :3] == col, axis=-1) & (c[..., 3] > 0)
    n = c.copy()
    if gleich(PIXEL_WEISS).sum() < 30:
        n[gleich(PIXEL_HELL), :3] = PIXEL_WEISS
    n[gleich(PIXEL_MITTEL), :3] = PIXEL_HELL
    # Marke: graue, schwarze oder gelbe Pixel rechts neben und unter dem vorderen Halsbandende werden cyan
    ys, xs = np.where(gleich(PIXEL_ROT))
    x0 = xs.max()
    y0 = ys[xs >= x0 - 1].max()
    yy, xx = np.mgrid[:n.shape[0], :n.shape[1]]
    box = (xx >= x0 - 6) & (xx <= x0 + 10) & (yy >= y0 - 2) & (yy <= y0 + 8) & ((xx > x0) | (yy > y0))
    marke = np.zeros_like(box)
    for col in (PIXEL_GRAU, PIXEL_DUNKEL, (0, 0, 0), PIXEL_GELB):
        marke |= gleich(col)
    marke &= box
    n[marke, :3] = PIXEL_CYAN
    n[np.all(n[..., :3] == 0, axis=-1) & (n[..., 3] > 0), :3] = PIXEL_KONTUR   # schwarze Striche am Schwanz
    return n


NACHFARBEN = {("pixel", "entsetzt"): pixel_wie_stand}   # (fid, anim): Farbkorrektur für alle Bilder außer Pose 0


def kabel_nacharbeit(c):
    """Animationsprüfung 24.12. (kabel): PixelLab malte den Stecker als dunklen Klotz über Maul und Kinn, und das Kabel lief
    rechts hart an den Zellrand. Dicke Konturfläche im Kopfbereich (links von KABEL_MAUL_X) wird Fell, die vorderen
    Spalten weiß wie die Schnauze im Stand, Rand außen Kontur; rechts davon bleibt ein kleiner Stecker im Maul. Das Kabel
    endet KABEL_ENDE px vor dem Zellrand mit abgerundetem Ende."""
    n = c.copy()
    kontur = np.all(n[..., :3] == PIXEL_KONTUR, axis=-1) & (n[..., 3] > 0)
    dick = ndimage.binary_dilation(ndimage.binary_erosion(kontur, np.ones((3, 3), bool)), np.ones((3, 3), bool)) & kontur
    y0, y1, x0 = KABEL_KOPF
    dick[:y0] = False
    dick[y1:] = False
    dick[:, :x0] = False
    dick[:, KABEL_MAUL_X:] = False
    if dick.sum() > KABEL_KLOTZ:
        n[dick, :3] = PIXEL_HELL
        weiss = dick.copy()
        weiss[:, :np.where(dick.any(0))[0].max() - 2] = False
        n[weiss, :3] = PIXEL_WEISS
        rot = np.all(n[..., :3] == PIXEL_ROT, axis=-1)   # Lichtpunkt des Steckers (klein), das Halsband bleibt
        lab, anz = ndimage.label(rot)
        for i in range(1, anz + 1):
            m = lab == i
            ys, xs = np.where(m)
            if m.sum() <= 4 and ys.min() >= y0 and ys.max() < y1 and xs.min() >= x0:
                n[m, :3] = PIXEL_HELL
        aussen = ndimage.binary_dilation(n[..., 3] == 0, np.ones((3, 3), bool))
        n[dick & aussen, :3] = PIXEL_KONTUR
    w = n.shape[1]
    zeilen = np.where(n[:, w - 1, 3] > 0)[0]
    if len(zeilen):   # Kabel am rechten Rand kürzen und abrunden
        ya, yb = zeilen.min(), zeilen.max()
        n[ya:yb + 1, w - KABEL_ENDE:] = 0
        e = w - KABEL_ENDE - 1
        n[ya, e] = 0
        n[yb, e] = 0
    return n


def schwanz_ohne_ringe(c):
    """Animationsprüfung 24.12. (tasse, Stufe C): Beim Aufrichten malte PixelLab den Schwanz geringelt, im Stand ist er
    einfarbig mit weicher Schattierung. Im Schwanz (Spalten links vom Körper, Figur dort höchstens SCHWANZ_DICKE hoch)
    wird das Fell hell, die unterste Reihe über der Kontur mittel (Ringe weg); sitzend bleibt alles."""
    n = c.copy()
    hoehe = (n[..., 3] > 0).sum(0)
    xs = np.where(hoehe > 0)[0]
    if not len(xs):
        return n
    if xs.min() >= SCHWANZ_SITZEND_X:   # sitzend: Schwanz liegt am Körper, wie im Stand
        return n
    x = xs.min()
    while x < n.shape[1] and hoehe[x] <= SCHWANZ_DICKE:
        x += 1
    ringe = np.zeros(n.shape[:2], bool)
    for col in (PIXEL_GRAU, PIXEL_MITTEL):
        ringe |= np.all(n[..., :3] == col, axis=-1)
    ringe[:, x:] = False
    n[ringe & (n[..., 3] > 0), :3] = PIXEL_HELL
    # weiche Schattierung wie im Stand: unterste Fellreihe über der Kontur mittel
    kontur = np.all(n[..., :3] == PIXEL_KONTUR, axis=-1) & (n[..., 3] > 0)
    fell = np.all(n[..., :3] == PIXEL_HELL, axis=-1) & (n[..., 3] > 0)
    unten = fell & np.roll(kontur, -1, axis=0)
    unten[:, x:] = False
    n[unten, :3] = PIXEL_MITTEL
    return n


SCHWANZ_DICKE = 20      # höchste Spalte im Schwanz (Spitze eingerollt), der Körper ist höher
SCHWANZ_SITZEND_X = 48  # beginnt die Figur weiter rechts, sitzt Pixel
KABEL_KOPF = (50, 68, 95)   # Zeilen von/bis und erste Spalte des Kopfbereichs
KABEL_MAUL_X = 107          # ab hier bleibt die Konturfläche als Stecker im Maul
KABEL_ENDE = 5
KABEL_KLOTZ = 40   # kleinere Konturflächen sind der Stecker im Maul (Lauf vom 24.12.) und bleiben
NACHARBEIT_STAND = {("pixel", "kabel"): kabel_nacharbeit, ("pixel", "tasse"): schwanz_ohne_ringe}   # (fid, anim): Nacharbeit je Bild nach bauen_aus_stand


NEU_AUS_STAND = {   # (fid, anim): (Bilder im Rohstreifen, Folge in Rohbildnummern; 0 = gezeichnete Pose 0)
    # Runde 2 (Sebastian 22.12.): Die alten gezeichneten Pixel-Posen hatten einen grauen statt cyanfarbenen Anhänger,
    # ein dunkles Halsband (benommen), verwaschene Augen und ein fleckiges Gesicht (heldenpose). PixelLab hat die
    # ganze Geste aus dem Stand-Sprite gezeichnet (nur Anfangsbild, Bewegung als Text); die alten Posen fallen weg.
    # Rohstreifen: quellen/stufe_c/pl16_pixel_<anim>_stand.png, Bild 0 = Stand.
    ("pixel", "kerzengerade"): (9, [0, 0, 2, 3, 4, 5, 6, 7] + [8] * 6 + [6, 4, 2, 0, 0]),
    ("pixel", "heldenpose"): (9, [0, 0, 1, 2, 3, 4, 5, 6, 7] + [8] * 6 + [7, 6, 5, 4, 2, 0, 0]),
    ("pixel", "kabel"): (17, [0, 0] + list(range(1, 16)) + [16] * 6 + list(range(10, 0, -2)) + [0, 0]),
    ("pixel", "morse"): (17, [0, 0] + list(range(1, 17)) + [0, 0]),
    # Kalles Tasse steht im Raum auf dem Tisch: Pixel stellt sich auf und wischt mit der Pfote nach oben, statt
    # eine zweite Tasse auf dem Boden umzuwerfen
    ("pixel", "tasse"): (17, [0, 0] + list(range(1, 17)) + [16] * 3 + [14, 13, 1, 0, 0]),
    ("pixel", "benommen"): (17, [0, 0] + list(range(1, 17)) + [0, 0]),
}
NEU_AUS_STAND[("philosoph", "laterne_spaehen")] = (9, [0, 0] + list(range(1, 8)) + [8] * 10 + [6, 4, 2, 0, 0])
# Fable-Review R6-PR-206 (23.12.): Die gezeichnete Pose 2 hielt eine Hängelaterne, am Boden stand eine Öllampe.
# PixelLab lässt ihn jetzt die Öllampe aus dem Stand aufheben (Seed 19; Seed 7 machte einen gestreiften Klumpen).
KRUMEN_STAND = {("pixel", "kabel"): 12}   # Stecker liegt anfangs als loses Stück am Boden


def bauen_aus_stand(fid, an):
    n, folge_roh = NEU_AUS_STAND[(fid, an)]
    b = Bogen(fid)
    a = b.anim(an)
    for i in range(1, a["bilder"]):   # alte Posen (und Zwischenbilder früherer Läufe) weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = 1
    pose0 = b.get(an, 0)
    s = np.asarray(Image.open(QUELLEN / f"pl16_{fid}_{an}_stand.png").convert("RGBA"))
    w = s.shape[1] // n
    rb = [s[:, i * w:(i + 1) * w].copy() for i in range(n)]
    (x0, y0), (x1, y1) = ecke(rb[0]), ecke(pose0)
    pal = palette_von(pose0, b.get("idle", 0))
    nummern = sorted({k for k in folge_roh if k})
    neu = []
    for k in nummern:
        c = verschoben(rb[k], x1 - x0, y1 - y0, b.W, b.H)
        c = auf_palette(c, pal)
        c = sc.krumen_weg(c, KRUMEN_STAND.get((fid, an), 4))
        if (fid, an) in FASS_FEST:
            c = fass_fest(c, pose0, FASS_FREI.get((fid, an)))
        if (fid, an) in FASS_RAND:
            c = fass_rand(c, rand_vorlage(pose0))
        if (fid, an) in NACHARBEIT_STAND:
            c = NACHARBEIT_STAND[(fid, an)](c)
        neu.append(c)
    sc.anhaengen(b, an, neu)
    zelle = {k: 1 + i for i, k in enumerate(nummern)}
    zelle[0] = 0
    a["folge"] = [zelle[k] for k in folge_roh]
    b.speichern()
    print(f"{fid} {an}: neu aus dem Stand, {len(neu)} Bilder, Folge {len(a['folge'])} Schritte à {a['ms']} ms")


def bauen(fid, an):
    global _farbe
    _farbe = (fid, an) in FARBMASS
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = basis_anim(fid, an)["bilder"]
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    posen = [b.get(an, i) for i in range(anzahl)]
    if (fid, an) in NACHFARBEN:
        for i in range(1, anzahl):
            posen[i] = NACHFARBEN[(fid, an)](posen[i])
            b.put(an, i, posen[i])
    if (fid, an) in FASS_FEST:
        for i in range(1, anzahl):
            if (fid, an) in FLECKEN:   # vor fass_fest, sonst schützt der Rest die Fasspixel um sich herum
                posen[i] = flecken_weg(posen[i], posen[0], FLECKEN[(fid, an)])
            posen[i] = fass_fest(posen[i], posen[0], FASS_FREI.get((fid, an)))
            if (fid, an) in FASS_RAND:
                posen[i] = fass_rand(posen[i], rand_vorlage(posen[0]))
            b.put(an, i, posen[i])
    alt = alte_folge(fid, an)
    neu, idx = [], {}
    for v, z in ROHBILDER[(fid, an)]:
        bilder = zwischenbilder(fid, an, v, z, posen[v], posen[z])
        if (fid, an) in FASS_FEST:
            bilder = [fass_fest(x, posen[0], FASS_FREI.get((fid, an))) for x in bilder]
        if (fid, an) in FASS_RAND:
            bilder = [fass_rand(x, rand_vorlage(posen[0])) for x in bilder]
        if (fid, an) in NACHFARBEN:
            bilder = [NACHFARBEN[(fid, an)](x) for x in bilder]
        idx[(v, z)] = list(range(anzahl + len(neu), anzahl + len(neu) + len(bilder)))
        neu += bilder
    folge = []
    for j, (p, n) in enumerate(alt):
        q = alt[j - 1][0] if j else (alt[-1][0] if a.get("schleife") else None)
        t = []
        if (q, p) in idx:
            t = idx[(q, p)]
        elif (p, q) in idx:
            t = idx[(p, q)][::-1]
        elif (fid, an, q, p) in ERSATZ:
            t = idx[ERSATZ[(fid, an, q, p)]][::-1]
        folge += t
        halt = n if n <= 2 else max(2, n - len(t))
        folge += [p] * halt
    sc.anhaengen(b, an, neu)
    a["folge"] = folge
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")
    return neu, folge


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
    for fid, an in NEU_AUS_STAND:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen_aus_stand(fid, an)
