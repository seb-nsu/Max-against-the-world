"""Paket P9 (21.12.2026): kurze Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 147–159, Weg C).

Wie gesten7/8_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: FBI-Agent geraet, lesen, taste_geben; Geier eincremen; Gerd eigenwerbung, preisschild;
Hausmeister lesen, ofentuer_halten (Schleife), verbeugen.
Ausgelassen (im Spieltempo geprüft):
- Flimmer flackern: Augen zu/auf ist ein Blinzeln, der harte Wechsel gehört dazu.
- Geist erschrecken: der Schreck soll schlagartig kommen; PixelLab blieb 4 Bilder beim Stand und zeichnete dann ein
  fremdes, mürrisches Gesicht.
- Geist flucht: Lauf-Schleife aus zwei fast gleichen Bildern, kein Posenwechsel.
- Hausmeister spuelen: die vier Bilder unterscheiden sich nur wenig (Schaumblasen), kein Sprung.
Zweiter Lauf: FBI-Agent geraet (der erste schmierte hellbraune Flecken auf den Mantel und sprang im dritten Bild;
der zweite mit initial_pose und seed 4711 streckt den Arm gleichmäßig) und Geier eincremen (der erste ließ den
Flügel in einem Bild hochschnellen und färbte das Gesicht grau; der zweite hebt ihn gleichmäßig).

Rohbilder: quellen/stufe_c/pl9_<fid>_<anim>_<ab>.png (Streifen, Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B).
Aufruf: python3 tools/nacharbeit/gesten9_pixellab.py [fid ...]
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (anhaengen, krumen_weg)

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("fbi_agent", "geraet"): [(1, 2)],
    ("fbi_agent", "lesen"): [(0, 1)],
    ("fbi_agent", "taste_geben"): [(0, 1), (3, 0)],
    ("geier", "eincremen"): [(0, 1)],
    ("gerd_glueck", "eigenwerbung"): [(0, 1)],
    ("gerd_glueck", "preisschild"): [(0, 1)],
    ("hausmeister", "lesen"): [(0, 1)],
    ("hausmeister", "ofentuer_halten"): [(0, 1), (0, 2)],
    ("hausmeister", "verbeugen"): [(0, 1), (1, 2)],
}
ERSATZ = {}
AUSSCHNITT = {}
NUR_BILDER = {("geier", "eincremen", 0, 1): 6}   # im 7. Bild scheint der Spiegel durch den Kopf
# Flecken, die PixelLab in die Zwischenbilder gemalt hat: (x0, y0, x1, y1) in der Zelle und die Fremdfarben dort.
# FBI-Agent geraet: hellbrauner Fleck am Ellbogen (Westenfarben auf dem Mantelärmel); in Pose B ist der Bereich frei.
FLECKEN = {("fbi_agent", "geraet", 1, 2): ((92, 66, 106, 98), [(131, 113, 93), (184, 163, 135), (235, 197, 179)])}
KRUMEN = {("fbi_agent", "geraet", 1, 2): 12}   # loser Punkt unter dem Ellbogen
# Folgen vor P9 als (Pose, Schritte), damit das Skript wiederholbar bleibt
ALTE_FOLGE = {
    ("fbi_agent", "geraet"): [(0, 2), (1, 2), (2, 5), (1, 2), (0, 2)],
    ("fbi_agent", "lesen"): [(0, 2), (1, 2), (2, 12), (1, 2), (0, 2)],
    ("fbi_agent", "taste_geben"): [(0, 2), (1, 2), (2, 5), (3, 2), (0, 2)],
    ("geier", "eincremen"): [(0, 2), (1, 4), (0, 2)],
    ("gerd_glueck", "eigenwerbung"): [(0, 2), (1, 2), (2, 5), (1, 2), (0, 2)],
    ("gerd_glueck", "preisschild"): [(0, 2), (1, 2), (2, 5), (1, 2), (0, 2)],
    ("hausmeister", "lesen"): [(0, 3), (1, 2), (2, 5), (1, 2), (0, 3)],
    ("hausmeister", "ofentuer_halten"): [(0, 4), (1, 4), (0, 4), (2, 4)],
    ("hausmeister", "verbeugen"): [(0, 3), (1, 2), (2, 5), (1, 2), (0, 3)],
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


def zwischenbilder(fid, an, v, z, anfang, ende):
    x0, y0, x1, y1 = AUSSCHNITT.get((fid, an, v, z), (0, 0, anfang.shape[1], anfang.shape[0]))
    a, e = anfang[y0:y1, x0:x1], ende[y0:y1, x0:x1]
    s = np.asarray(Image.open(QUELLEN / f"pl9_{fid}_{an}_{v}{z}.png").convert("RGBA"))
    w = x1 - x0
    roh = [s[:, i * w:(i + 1) * w].copy() for i in range(s.shape[1] // w)]
    roh = roh[:NUR_BILDER.get((fid, an, v, z), len(roh) - 1)]   # das letzte Bild ist die Endpose
    pal = palette_von(a, e)
    weit = umriss_abstand(a, e)
    aus = []
    for c in roh:
        c = auf_palette(c, pal)
        c = auf_boden(c, unterste(a))
        if (fid, an, v, z) in FLECKEN:
            c = fleck_weg(c, *FLECKEN[(fid, an, v, z)])
        c = sc.krumen_weg(c, KRUMEN.get((fid, an, v, z), 4))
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
