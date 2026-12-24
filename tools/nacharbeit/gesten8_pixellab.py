"""Paket P8 (21.12.2026): kurze Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 136–146, Weg C).

Wie gesten7_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Neu gegenüber P7:
- Zellen über 256 px (Werbepause 394×263, Fächerwedler 326×233) wurden als Ausschnitt um beide Posen an PixelLab
  gegeben; AUSSCHNITT legt fest, wo der Ausschnitt in der Zelle sitzt.
- Höchstens MAX_ZWISCHEN Zwischenbilder je Wechsel (gleichmäßig ausgewählt), sonst werden die kurzen Gesten träge.
- Posen, die schon als einzelnes gezeichnetes Zwischenbild nur einen Schritt stehen (Fährmann, Fächerwedler bauch),
  behalten ihren einen Schritt.
- Schleifen (Empfangsdame kaugummi): der Wechsel vom letzten zum ersten Lauf steht vorn in der Folge.

Ausgelassen: Werbepause „amboss“ (Nr. 137) bleibt ein harter Schnitt, der Amboss trifft in einem Bild (Gag).
Zweite Läufe: Empfangsdame kaugummi 2→3 und 3→1 (erster Lauf blies eine große Blase auf, die es in den Posen nicht
gibt), Werbepause aufkleber_polieren (erster Lauf schwang das Megafon in zwei Bildern bis zum Boden).
Fährmann bart_kratzen: nur Bilder 1–5, in 6–8 zeichnete PixelLab Funken neben das Gewand.

Fable-Review 23.12.: Fährmann gaehnen_stab mit Zwischenbildern (Hut), Münze mit neuer Pose 3 (POSE_QUELLE, Kopf im
Profil) und gemalter Goldmünze (MUENZE_IN), Werbepause Megafon mit dem Karton aus Pose 1 in allen Bildern (KARTON).

Rohbilder: quellen/stufe_c/pl8_<fid>_<anim>_<ab>.png (Streifen, Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B).
Aufruf: python3 tools/nacharbeit/gesten8_pixellab.py [fid ...]
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (anhaengen, krumen_weg)

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("deckert", "stempeln"): [(0, 1), (1, 2)],
    ("dr_werbepause", "aufkleber_polieren"): [(0, 1)],
    ("dr_werbepause", "megafon"): [(1, 2)],
    ("empfangsdame", "kaugummi"): [(2, 3), (3, 1)],
    ("erzaehler", "fluestern"): [(0, 1)],
    ("faecherwedler", "arm_ausschuetteln"): [(0, 1), (1, 3)],
    ("faecherwedler", "bauch"): [(0, 1)],
    ("faehrmann", "bart_kratzen"): [(0, 1)],
    ("faehrmann", "gaehnen"): [(0, 1), (1, 2)],
    ("faehrmann", "gaehnen_stab"): [(0, 1), (1, 2), (2, 3), (1, 3)],   # Fable-Review 23.12. (R6-PR-205)
    ("faehrmann", "muenze"): [(1, 3)],
}
# Rückweg über einen anderen Wechsel: Fährmann Münze 3 → 0 über 1 → 3 rückwärts (Pose 1 ≈ Pose 0)
ERSATZ = {("faehrmann", "muenze", 3, 0): (1, 3)}
# Mehr Zwischenbilder, wo die Hand einen weiten Weg hat (Münze von der Hand zum Mund)
MAX_JE = {("faehrmann", "muenze", 1, 3): 6}
# Schleifen in einer Pose (Rückmeldung Sebastian 22.12.): Quelle pl8_<fid>_<anim>_s<pose>.png, Bilder nach der Pose
# eingefügt, die Pose selbst läuft als erstes Bild mit. Fährmann: drei Bilder aus zwei Läufen, in denen die Hand an der
# Bartspitze bleibt (in den anderen schob sie sich über Kinn und Mund).
SCHLEIFE = {
    ("dr_werbepause", "aufkleber_polieren"): {"pose": 1, "ausschnitt": (124, 45, 257, 263), "folge": [0, 1, 2, 3, 4, 5, 6, 7]},
    ("faehrmann", "bart_kratzen"): {"pose": 1, "ausschnitt": None, "folge": [0, 1, 2, 3, 2, 1]},
}
# Ausschnitt (x0, y0, x1, y1) in der Zelle, wo die Zelle größer als 256 px ist
AUSSCHNITT = {
    ("dr_werbepause", "aufkleber_polieren", 0, 1): (124, 45, 257, 263),
    ("dr_werbepause", "megafon", 1, 2): (124, 28, 271, 263),
    ("faecherwedler", "bauch", 0, 1): (119, 39, 205, 233),
    ("faecherwedler", "arm_ausschuetteln", 0, 1): (121, 40, 203, 233),
    ("faecherwedler", "arm_ausschuetteln", 1, 3): (119, 40, 203, 233),
}
NUR_BILDER = {("faehrmann", "bart_kratzen", 0, 1): 5,   # danach Funken
              ("faehrmann", "muenze", 1, 3): 6}         # Bild 7 färbte den Bart gelb
# Feste Auswahl aus den Rohbildern als (Quelle, Index ab 0); Quelle "" = pl8_..._<ab>.png, "b" = pl8_..._<ab>b.png.
# Aufkleber 24.12.: Megafon senken aus dem zweiten Lauf (jetzt ..._01b), Schild Schritt für Schritt senken aus dem
# dritten Lauf (..._01). Im dritten Lauf war das Megafon in Bild 0 zerrissen und in Bild 3, 4 doppelt.
WAHL = {("dr_werbepause", "aufkleber_polieren", 0, 1): [("b", 0), ("b", 1), ("", 1), ("", 2), ("", 5), ("", 6)]}
# Folgen vor P8 als (Pose, Schritte), damit das Skript wiederholbar bleibt
ALTE_FOLGE = {
    ("deckert", "stempeln"): [(0, 3), (1, 2), (2, 3), (1, 4), (0, 4)],
    ("dr_werbepause", "aufkleber_polieren"): [(0, 2), (1, 4), (0, 2)],
    ("dr_werbepause", "megafon"): [(0, 2), (1, 2), (2, 5), (1, 2), (0, 2)],
    ("empfangsdame", "kaugummi"): [(1, 8), (0, 6), (2, 4), (3, 6)],
    ("erzaehler", "fluestern"): [(0, 2), (1, 5), (0, 2)],
    ("faecherwedler", "arm_ausschuetteln"): [(0, 2), (1, 2), (2, 2), (1, 2), (2, 2), (1, 2), (2, 2), (1, 2), (3, 8),
                                            (1, 2), (0, 3)],
    ("faecherwedler", "bauch"): [(0, 2), (1, 1), (2, 16), (1, 1), (0, 3)],
    ("faehrmann", "bart_kratzen"): [(0, 3), (1, 1), (2, 15), (1, 1), (0, 3)],
    ("faehrmann", "gaehnen"): [(0, 3), (1, 1), (2, 15), (1, 1), (0, 3)],
    ("faehrmann", "gaehnen_stab"): [(0, 3), (1, 14), (2, 12), (3, 6), (1, 4), (0, 4)],
    ("faehrmann", "muenze"): [(0, 3), (1, 10), (2, 1), (3, 15), (2, 1), (0, 3)],
}
# Neue Folgen nach der Rückmeldung vom 22.12. ("S", n) = Schleife n-mal. Münze ohne Pose 2: die gezeichnete Münze dort
# ist ein bartfarbener Klumpen und sah in der Hand wie ein Bartbüschel aus; jetzt geht die Hand direkt zum Mund.
# Bart kratzen ohne Pose 2 (dort verdeckt die Hand den Mund).
NEUE_FOLGE = {
    ("dr_werbepause", "aufkleber_polieren"): [(0, 2), (1, 1), ("S", 2), (1, 1), (0, 2)],
    ("faehrmann", "bart_kratzen"): [(0, 3), (1, 1), ("S", 3), (1, 1), (0, 3)],
    ("faehrmann", "muenze"): [(0, 3), (1, 10), (3, 15), (0, 3)],
}
# Fable-Review 23.12. (R6-PR-206): gezeichnete Posen, die vor den Zwischenbildern ersetzt oder ergänzt werden.
# Fährmann Münze: Pose 3 drehte den Kopf beim Beißen nach vorn und die Münze war ein dunkler Klumpen. Neue Pose 3 =
# Kopf aus Pose 1 (Profil), Hand aus der alten Pose 3, Mund mit Goldmünze von PixelLab nachgemalt (inpaint_image).
# In Pose 0 und 1 liegt eine kleine Goldmünze (MUENZE) in der offenen Hand.
POSE_QUELLE = {("faehrmann", "muenze", 3): "pl8_faehrmann_muenze_p3"}
O_, G_, H_, B_ = (24, 20, 37, 255), (214, 168, 64, 255), (250, 220, 128, 255), (150, 104, 40, 255)
ZAHN = (248, 233, 165, 255)   # Zähne in Pose 3
MUENZE = ["..OOOO..", ".OGHHGO.", "OGHGGGBO", ".OBBBBO.", "..OOOO.."]
MUENZE_IN = {("faehrmann", "muenze"): {0: (113, 87), 1: (114, 86)}}
# Werbepause Megafon: in Pose 2 war der Karton größer und ohne Stern. Der Karton aus Pose 1 wird in Pose 2 und alle
# Zwischenbilder gesetzt, am Daumen ausgerichtet, die Hand bleibt davor.
KARTON = {("dr_werbepause", "megafon"): {"quelle": 1, "ab": 2, "farbe": (175, 135, 109), "haut": (229, 193, 177)}}
# Animationsprüfung 24.12. (Stufe B), ohne neue Bilder:
# Werbepause aufkleber_polieren: die gezeichnete Polierpose ist 214 px hoch (Stand 200). Zeilen aus Rumpf und Beinen
# (y von..bis) gleichmäßig herausnehmen, bis der Scheitel wieder auf Höhe des Stands liegt.
HOEHE = {("dr_werbepause", "aufkleber_polieren"): {"oben": 62, "von": 105, "bis": 252}}
# Dünner Bodenstrich neben den Schuhen (Rest aus der Vorlage): einzeilige Läufe in den untersten Zeilen ohne etwas darüber.
BODENSTRICH = {("dr_werbepause", "aufkleber_polieren"), ("dr_werbepause", "megafon")}
# Werbepause megafon: graue Anzugpunkte (die Megafonfarbe) in Pose 1 und den Zwischenbildern wieder hellblau wie in Pose 0.
GRAU_PUNKTE = {("dr_werbepause", "megafon"): {"grau": (130, 131, 134), "neu": (124, 185, 231), "haut": (229, 193, 177),
                                             "ab_y": 100}}
# Empfangsdame kaugummi: Blase mit Umriss zur Wange hin (Bilder 2, 4, 5), Finger am Mund hell statt schwarz verklumpt
# (5, 9, 10, Kasten x0, y0, x1, y1), Hand in 7 zur Mitte gestaucht (lag 5 px am Zellrand), Schleife beginnt mit dem Stand.
KAUGUMMI = {"blase": (242, 151, 204), "umriss": (38, 43, 68), "haut": (240, 189, 170), "blase_in": [2, 4, 5],
            "hand_hell": {5: (76, 36, 87, 53), 9: (73, 35, 86, 53), 10: (75, 33, 88, 52)}, "stauchen": {7: (80, 6)}, "start": 0}
# Nase und Profil im Stand (Rückmeldung 22.12.: Nase im ersten Bild bzw. in den normalen Bildern nicht zu erkennen).
# Gilt für jede Zelle der Figur mit demselben Kopf (Stand, Reden, Gestenanfänge), auch verschoben um ein paar Pixel.
# Fächerwedler: Profil geschlossen, kleiner Nasenhöcker mit Nasenloch (von Hand). Fährmann: Augen-/Nasenpartie aus
# PixelLabs erstem Zwischenbild von bart_kratzen (pl8_faehrmann_nase.png), dort ist die Nase klar gezeichnet.
D, S_ = (62, 39, 49, 255), (228, 166, 114, 255)
NASE = {
    "faecherwedler": {"kopf": (66, 95, 165, 190), "pixel": {
        (185, 78): D, (185, 79): S_, (185, 80): S_, (186, 79): D, (186, 80): D, (185, 81): D, (184, 81): D,
        (183, 81): D, (185, 83): D, (184, 87): D, (183, 90): D, (183, 91): D}, "von": ("arm_ausschuetteln", 0)},
    "faehrmann": {"kopf": (18, 39, 78, 102), "bild": ("pl8_faehrmann_nase", 26, 88), "von": ("bart_kratzen", 0),
                  "ohne": ("walk",)},   # walk kommt neu aus PR 152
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


def umriss_abstand(x, y):
    """Pixel, die nur in einem der beiden Bilder deckend sind; PixelLab zeichnet die Fläche jedes Bild leicht anders,
    der Umriss zeigt die echte Bewegung."""
    return int(((x[..., 3] > 0) != (y[..., 3] > 0)).sum())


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


def zwischenbilder(fid, an, v, z, anfang, ende):
    x0, y0, x1, y1 = AUSSCHNITT.get((fid, an, v, z), (0, 0, anfang.shape[1], anfang.shape[0]))
    a, e = anfang[y0:y1, x0:x1], ende[y0:y1, x0:x1]
    w = x1 - x0

    def streifen(zusatz=""):
        s = np.asarray(Image.open(QUELLEN / f"pl8_{fid}_{an}_{v}{z}{zusatz}.png").convert("RGBA"))
        return [s[:, i * w:(i + 1) * w].copy() for i in range(s.shape[1] // w)]

    if (fid, an, v, z) in WAHL:
        roh = [streifen(q)[i] for q, i in WAHL[(fid, an, v, z)]]
    else:
        roh = streifen()
        roh = roh[:NUR_BILDER.get((fid, an, v, z), len(roh) - 1)]   # das letzte Bild ist die Endpose
    pal = palette_von(a, e)
    weit = umriss_abstand(a, e)
    aus = []
    for c in roh:
        c = auf_palette(c, pal)
        c = auf_boden(c, unterste(a))
        c = sc.krumen_weg(c, 4)
        if (fid, an) in MUENZE_IN:
            c = gold_streu_weg(c, pal)
        if (fid, an, v, z) in WAHL or min(umriss_abstand(c, a), umriss_abstand(c, e)) >= 0.12 * weit:
            aus.append(c)
    m = MAX_JE.get((fid, an, v, z), len(aus) if (fid, an, v, z) in WAHL else MAX_ZWISCHEN)
    if len(aus) > m:
        aus = [aus[int(round(i))] for i in np.linspace(0, len(aus) - 1, m)]
    voll = []
    for c in aus:
        n = np.zeros_like(anfang)
        n[y0:y1, x0:x1] = c
        voll.append(n)
    return voll


def muenze_malen(c, x0, y0):
    c = c.copy()
    farbe = {"O": O_, "G": G_, "H": H_, "B": B_}
    for j, zeile in enumerate(MUENZE):
        for i, ch in enumerate(zeile):
            if ch in farbe:
                c[y0 + j, x0 + i] = farbe[ch]
    return c


def gold_streu_weg(c, pal):
    """Münzfarben außerhalb der Münze (kleine Streupunkte auf Arm und Kittel) auf die nächste andere Farbe setzen."""
    gold, hell = np.zeros(c.shape[:2], bool), np.zeros(c.shape[:2], bool)
    for f in (G_, H_, B_, ZAHN):
        gold |= (c == np.array(f, c.dtype)).all(-1)
    for f in (G_, H_):
        hell |= (c == np.array(f, c.dtype)).all(-1)
    lab, n = nd.label(gold, structure=np.ones((3, 3), bool))
    rest = np.array([f for f in pal if tuple(int(v) for v in f) + (255,) not in (G_, H_, B_, ZAHN)], int)
    for k in range(1, n + 1):
        m = lab == k
        if (m & hell).sum() >= 3:   # die Münze selbst
            continue
        for y, x in zip(*np.nonzero(m)):
            c[y, x, :3] = rest[((rest - c[y, x, :3].astype(int)) ** 2).sum(-1).argmin()]
    return c


def _farbmaske(c, f):
    return (np.abs(c[..., :3].astype(int) - f).sum(-1) <= 12) & (c[..., 3] > 0)


def _karton(c, k):
    m = _farbmaske(c, k["farbe"])
    lab, n = nd.label(m)
    groesse = nd.sum(m, lab, range(1, n + 1))
    karton = nd.binary_fill_holes(lab == (int(np.argmax(groesse)) + 1))
    hand = nd.binary_dilation(_farbmaske(c, k["haut"]) & nd.binary_dilation(karton, iterations=6), iterations=1)
    daumen = _farbmaske(c, k["haut"]) & nd.binary_dilation(karton, iterations=3)
    ys, xs = np.nonzero(daumen)
    i = int(np.argmin(ys))
    return karton, hand, (ys[i], xs[i])


def karton_tauschen(c, quelle, k):
    kq, hq, (yq, xq) = _karton(quelle, k)
    schicht = nd.binary_dilation(kq, iterations=1) & ~hq   # Karton mit Stern und Kontur, ohne Hand
    kz, hz, (yz, xz) = _karton(c, k)
    n = c.copy()
    n[nd.binary_dilation(kz, iterations=3) & ~hz] = 0
    dy, dx = yz - yq, xz - xq
    for a, b in zip(*np.nonzero(schicht)):
        if 0 <= a + dy < n.shape[0] and 0 <= b + dx < n.shape[1] and n[a + dy, b + dx, 3] == 0:
            n[a + dy, b + dx] = quelle[a, b]
    return sc.krumen_weg(n, 4)


def zeilen_raus(c, oben, von, bis):
    """Zeilen zwischen von und bis gleichmäßig entfernen, bis die oberste Zeile bei oben liegt (Fuß bleibt stehen)."""
    ys = np.nonzero((c[..., 3] > 0).any(1))[0]
    k = oben - int(ys.min())
    if k <= 0:
        return c
    weg = set(int(round(v)) for v in np.linspace(von, bis, k + 2)[1:-1])
    behalten = [y for y in range(c.shape[0]) if y not in weg]
    n = np.zeros_like(c)
    n[k:] = c[behalten]
    return n


def bodenstrich_weg(c, zeilen=4):
    a = c[..., 3] > 0
    h = c.shape[0]
    for y in range(h - zeilen, h):
        frei = ~a[y - 1] & ~a[y - 2]
        lauf = a[y] & frei
        x = 0
        while x < c.shape[1]:
            if lauf[x]:
                e = x
                while e < c.shape[1] and lauf[e]:
                    e += 1
                if e - x >= 3:
                    c[y, x:e] = 0
                    a[y, x:e] = False
                x = e
            else:
                x += 1
    return c


def grau_punkte(c, g):
    c = c.copy()
    m = (c[..., :3] == g["grau"]).all(-1) & (c[..., 3] > 0)
    lab, n = nd.label(m, structure=np.ones((3, 3), bool))
    groesse = nd.sum(m, lab, range(1, n + 1))
    gross = np.isin(lab, [k + 1 for k in range(n) if groesse[k] >= 50])   # das Megafon selbst
    sperre = nd.binary_dilation(gross, iterations=3) | nd.binary_dilation((c[..., :3] == g["haut"]).all(-1), iterations=2)
    for k in range(1, n + 1):
        q = lab == k
        if groesse[k - 1] < 50 and np.nonzero(q)[0].mean() >= g["ab_y"] and not (q & sperre).any():
            c[q, :3] = g["neu"]
    return c


def blase_umriss(c, k):
    c = c.copy()
    blase = (c[..., :3] == k["blase"]).all(-1) & (c[..., 3] > 0)
    haut = (c[..., :3] == k["haut"]).all(-1) & (c[..., 3] > 0)
    rand = blase & nd.binary_dilation(haut, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
    c[rand] = k["umriss"] + (255,)
    return c


def hand_hell(c, kasten, haut):
    c = c.copy()
    x0, y0, x1, y1 = kasten
    r = c[y0:y1, x0:x1]
    a = c[..., 3] > 0
    dunkel = (r[..., :3].astype(int).sum(-1) < 90) & (r[..., 3] > 0)
    neu = r.copy()
    for y, x in zip(*np.nonzero(dunkel)):
        Y, X = y + y0, x + x0
        if not a[Y - 1:Y + 2, X - 1:X + 2].all():
            continue   # Umriss zum Hintergrund bleibt
        um = c[Y - 1:Y + 2, X - 1:X + 2, :3].reshape(-1, 3)
        if sum((p == haut).all() for p in um) >= 2:
            neu[y, x, :3] = haut
    c[y0:y1, x0:x1] = neu
    return c


def stauchen(c, x0, um):
    """Spalten ab x0 bis zum Rand gleichmäßig auf (Breite - um) zusammenschieben."""
    w = c.shape[1]
    n = c.copy()
    n[:, x0:] = 0
    ziel = w - um
    for x in range(x0, w):
        z = x0 + int(round((x - x0) * (ziel - 1 - x0) / (w - 1 - x0)))
        sp = c[:, x]
        m = sp[:, 3] > 0
        n[m, z] = sp[m]
    return n


def nacharbeit_b(b, fid, an, a):
    if (fid, an) in HOEHE:
        h = HOEHE[(fid, an)]
        for i in range(a["bilder"]):
            b.put(an, i, zeilen_raus(b.get(an, i), h["oben"], h["von"], h["bis"]))
    if (fid, an) in BODENSTRICH:
        for i in range(a["bilder"]):
            b.put(an, i, bodenstrich_weg(b.get(an, i).copy()))
    if (fid, an) in GRAU_PUNKTE:
        for i in range(1, a["bilder"]):
            b.put(an, i, grau_punkte(b.get(an, i), GRAU_PUNKTE[(fid, an)]))
    if (fid, an) == ("empfangsdame", "kaugummi"):
        k = KAUGUMMI
        for i in k["blase_in"]:
            b.put(an, i, blase_umriss(b.get(an, i), k))
        for i, kasten in k["hand_hell"].items():
            b.put(an, i, hand_hell(b.get(an, i), kasten, np.array(k["haut"])))
        for i, (x0, um) in k["stauchen"].items():
            b.put(an, i, stauchen(b.get(an, i), x0, um))
        f = a["folge"]
        j = f.index(k["start"])
        a["folge"] = f[j:] + f[:j]


def bauen(fid, an):
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = 1 + max(p for p, _ in ALTE_FOLGE[(fid, an)])
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    for i in range(anzahl):
        if (fid, an, i) in POSE_QUELLE:
            b.put(an, i, np.asarray(Image.open(QUELLEN / f"{POSE_QUELLE[(fid, an, i)]}.png").convert("RGBA")))
        if i in MUENZE_IN.get((fid, an), {}):
            b.put(an, i, muenze_malen(b.get(an, i), *MUENZE_IN[(fid, an)][i]))
    posen = [b.get(an, i) for i in range(anzahl)]
    alt = ALTE_FOLGE[(fid, an)]
    neu, idx = [], {}
    sl = SCHLEIFE.get((fid, an))
    if sl:
        pose = posen[sl["pose"]]
        x0, y0, x1, y1 = sl["ausschnitt"] or (0, 0, b.W, b.H)
        st = np.asarray(Image.open(QUELLEN / f"pl8_{fid}_{an}_s{sl['pose']}.png").convert("RGBA"))
        w = x1 - x0
        pal = palette_von(pose[y0:y1, x0:x1])
        for i in range(st.shape[1] // w):
            c = auf_boden(auf_palette(st[:, i * w:(i + 1) * w], pal), unterste(pose[y0:y1, x0:x1]))
            n = np.zeros_like(pose)
            n[y0:y1, x0:x1] = sc.krumen_weg(c, 4)
            neu.append(n)
        bilder_s = [sl["pose"]] + [anzahl + i for i in range(len(neu))]
        schleife = [bilder_s[k] for k in sl["folge"]]
    for v, z in ROHBILDER[(fid, an)]:
        bilder = zwischenbilder(fid, an, v, z, posen[v], posen[z])
        idx[(v, z)] = list(range(anzahl + len(neu), anzahl + len(neu) + len(bilder)))
        neu += bilder
    plan = NEUE_FOLGE.get((fid, an), alt)
    folge = []
    for j, (p, n) in enumerate(plan):
        if p == "S":
            folge += schleife * n
            continue
        q = plan[j - 1][0] if j else (plan[-1][0] if a.get("schleife") else None)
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
    nacharbeit_b(b, fid, an, a)
    if (fid, an) in KARTON:
        k = KARTON[(fid, an)]
        quelle = b.get(an, k["quelle"])
        for i in range(k["ab"], a["bilder"]):
            b.put(an, i, karton_tauschen(b.get(an, i), quelle, k))
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")


def nase(fid):
    """Nase/Profil in alle Zellen mit demselben Kopf wie die Bezugszelle setzen (wiederholbar: verglichen wird ohne
    die Pixel, die die Korrektur selbst setzt)."""
    k = NASE[fid]
    b = Bogen(fid)
    ref = b.get(*k["von"])
    y0, y1, x0, x1 = k["kopf"]
    if "pixel" in k:
        setz = {(yy, xx): np.array(f, b.im.dtype) for (xx, yy), f in k["pixel"].items()}
    else:
        name, py, px = k["bild"]
        q = np.asarray(Image.open(QUELLEN / f"{name}.png").convert("RGBA"))
        setz = {(py + yy, px + xx): q[yy, xx] for yy in range(q.shape[0]) for xx in range(q.shape[1])}
    frei = np.ones((y1 - y0, x1 - x0), bool)
    for (yy, xx) in setz:
        if y0 <= yy < y1 and x0 <= xx < x1:
            frei[yy - y0, xx - x0] = False
    zahl = 0
    for an, v in b.d["animationen"].items():
        if an in k.get("ohne", ()):
            continue
        for i in range(v["bilder"]):
            c = b.get(an, i)
            for dy in range(-4, 5):
                for dx in range(-4, 5):
                    if y0 + dy < 0 or x0 + dx < 0:
                        continue
                    r = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
                    if r.shape[:2] != frei.shape or ((r != ref[y0:y1, x0:x1]).any(-1) & frei).sum() > 4:
                        continue
                    for (yy, xx), f in setz.items():
                        c[yy + dy, xx + dx] = f
                    b.put(an, i, c)
                    zahl += 1
                    break
                else:
                    continue
                break
    b.speichern()
    print(f"{fid}: Nase in {zahl} Zellen")


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
    for fid in NASE:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            nase(fid)
