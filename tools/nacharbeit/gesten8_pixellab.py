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

Rohbilder: quellen/stufe_c/pl8_<fid>_<anim>_<ab>.png (Streifen, Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B).
Aufruf: python3 tools/nacharbeit/gesten8_pixellab.py [fid ...]
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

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
    ("faehrmann", "muenze"): [(1, 2)],
}
# Rückweg über einen anderen Wechsel: Fährmann 2 → 0 über 1 → 2 rückwärts (Pose 1 ≈ Pose 0). Der eigene Lauf 2 → 0
# krümmte ihn erst tiefer und richtete ihn erst im letzten Bild auf.
ERSATZ = {("faehrmann", "muenze", 2, 0): (1, 2)}
# Ausschnitt (x0, y0, x1, y1) in der Zelle, wo die Zelle größer als 256 px ist
AUSSCHNITT = {
    ("dr_werbepause", "aufkleber_polieren", 0, 1): (124, 45, 257, 263),
    ("dr_werbepause", "megafon", 1, 2): (124, 28, 271, 263),
    ("faecherwedler", "bauch", 0, 1): (119, 39, 205, 233),
    ("faecherwedler", "arm_ausschuetteln", 0, 1): (121, 40, 203, 233),
    ("faecherwedler", "arm_ausschuetteln", 1, 3): (119, 40, 203, 233),
}
NUR_BILDER = {("faehrmann", "bart_kratzen", 0, 1): 5}   # danach Funken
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
    ("faehrmann", "muenze"): [(0, 3), (1, 10), (2, 1), (3, 15), (2, 1), (0, 3)],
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
    s = np.asarray(Image.open(QUELLEN / f"pl8_{fid}_{an}_{v}{z}.png").convert("RGBA"))
    w = x1 - x0
    roh = [s[:, i * w:(i + 1) * w].copy() for i in range(s.shape[1] // w)]
    roh = roh[:NUR_BILDER.get((fid, an, v, z), len(roh) - 1)]   # das letzte Bild ist die Endpose
    pal = palette_von(a, e)
    weit = umriss_abstand(a, e)
    aus = []
    for c in roh:
        c = auf_palette(c, pal)
        c = auf_boden(c, unterste(a))
        c = sc.krumen_weg(c, 4)
        if min(umriss_abstand(c, a), umriss_abstand(c, e)) >= 0.12 * weit:
            aus.append(c)
    if len(aus) > MAX_ZWISCHEN:
        aus = [aus[int(round(i))] for i in np.linspace(0, len(aus) - 1, MAX_ZWISCHEN)]
    voll = []
    for c in aus:
        n = np.zeros_like(anfang)
        n[y0:y1, x0:x1] = c
        voll.append(n)
    return voll


def bauen(fid, an):
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = 1 + max(p for p, _ in ALTE_FOLGE[(fid, an)])
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    posen = [b.get(an, i) for i in range(anzahl)]
    alt = ALTE_FOLGE[(fid, an)]
    neu, idx = [], {}
    for v, z in ROHBILDER[(fid, an)]:
        bilder = zwischenbilder(fid, an, v, z, posen[v], posen[z])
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


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
