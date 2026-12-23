"""Paket P7 (21.12.2026): elf kurze Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 125–135, Weg C).

Vorher sprang jede dieser Gesten hart zwischen dem Stand und einer ganz anders gezeichneten Pose (Cicero dreht sich
von der Seite nach vorn, Archimedes richtet sich in einem Bild auf, Bernd dreht sich als Würfel ohne Zwischenbild).
PixelLab (animate_image_pixminimax) hat für jeden Wechsel Pose A → Pose B 4 oder 8 Zwischenbilder gezeichnet, Anfang
und Ende festgehalten (1 Generierung je Wechsel). Die gezeichneten Posen bleiben unverändert im Bogen; die
Zwischenbilder kommen dahinter, die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Rohbilder: quellen/stufe_c/pl7_<fid>_<anim>_<ab>.png (ein Streifen, Bild 1 bis n von PixelLab, das letzte ≈ Pose B).
Fehlt ein Wechsel B → A, laufen die Bilder von A → B rückwärts.

Zweite Läufe (Anfang zu schnell, gleich am Ende): Cicero toga_zupfen 0→1 (erster Lauf sprang in Bild 1 auf die
Endpose) und Bernd 0→1 (Würfel blieb drei Bilder stehen und drehte im letzten).

Nacharbeit je Zwischenbild:
- Farben auf die Farben der beiden Posen (nächster Ton), Alpha hart
- Zwischenbilder, deren Umriss sich kaum von Anfang oder Ende unterscheidet (unter 12 % des Umrissabstands der
  beiden Posen), fallen weg; PixelLab erreicht das Ende oft nach 3 bis 5 Bildern und hält es dann
- auf den Boden: unterste Zeile wie in der Pose (nicht bei Bernd, der schwebt)
- lose Krümel (< 4 px) weg

Länge: Die gehaltene Pose wird um die Zahl der neuen Bilder kürzer, die Geste dauert etwa so lang wie vorher.
Aufruf: python3 tools/nacharbeit/gesten7_pixellab.py [fid ...]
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
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("archimedes", "gruebeln"): [(0, 1)],
    ("beamter_1", "eindoesen"): [(0, 1), (1, 2), (2, 0)],
    ("beamter_2", "brille_putzen"): [(0, 1)],
    ("beamter_2", "haare_richten"): [(0, 1)],
    ("bernd", "davonschweben"): [(0, 1), (1, 2), (2, 3)],
    ("brian", "abwehren"): [(0, 1), (1, 2), (2, 3), (3, 0)],
    ("brian", "schild_richten"): [(0, 2)],
    ("brian", "seufzen"): [(0, 1)],
    ("cicero", "armreif"): [(0, 1)],
    ("cicero", "raeuspern"): [(0, 1)],
    ("cicero", "toga_zupfen"): [(0, 1), (1, 2), (2, 0)],
}
# Wechsel, die rückwärts über einen anderen laufen: Brian schild_richten 2 und 1 unterscheiden sich nur in 289 px
ERSATZ = {("brian", "schild_richten", 1, 0): (0, 2)}
# Bernd: vorher 160 ms je Schritt, Folge 0 1 1 2 3 3; jetzt mit Zwischenbildern schneller, Halt je Pose fest
FEST = {("bernd", "davonschweben"): (100, {0: 2, 1: 2, 2: 2, 3: 3})}
SCHWEBT = {"bernd"}
# Folgen vor P7 als (Pose, Schritte), damit das Skript wiederholbar bleibt
ALTE_FOLGE = {
    ("archimedes", "gruebeln"): [(0, 3), (1, 20), (0, 4)],
    ("beamter_1", "eindoesen"): [(0, 4), (1, 22), (2, 8), (0, 6)],
    ("beamter_2", "brille_putzen"): [(0, 3), (1, 18), (0, 4)],
    ("beamter_2", "haare_richten"): [(0, 3), (1, 14), (0, 4)],
    ("bernd", "davonschweben"): [(0, 1), (1, 2), (2, 1), (3, 2)],
    ("brian", "abwehren"): [(0, 3), (1, 10), (2, 12), (3, 14), (0, 4)],
    ("brian", "schild_richten"): [(0, 3), (2, 4), (1, 13), (0, 4)],
    ("brian", "seufzen"): [(0, 3), (1, 18), (0, 4)],
    ("cicero", "armreif"): [(0, 3), (1, 20), (0, 4)],
    ("cicero", "raeuspern"): [(0, 3), (1, 12), (0, 4)],
    ("cicero", "toga_zupfen"): [(0, 3), (1, 12), (2, 14), (0, 4)],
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
    s = np.asarray(Image.open(QUELLEN / f"pl7_{fid}_{an}_{v}{z}.png").convert("RGBA"))
    w = anfang.shape[1]
    roh = [s[:, i * w:(i + 1) * w].copy() for i in range(s.shape[1] // w)]
    pal = palette_von(anfang, ende)
    weit = umriss_abstand(anfang, ende)
    aus = []
    for c in roh[:-1]:   # das letzte Bild ist die Endpose, die gezeichnete steht schon im Bogen
        c = auf_palette(c, pal)
        if fid not in SCHWEBT:
            c = auf_boden(c, unterste(anfang))
        c = sc.krumen_weg(c, 4)
        if min(umriss_abstand(c, anfang), umriss_abstand(c, ende)) >= 0.12 * weit:
            aus.append(c)
    return aus


def leere_zeilen_weg(b):
    """Leere Zeilen unten abschneiden. cq_figur.gd rechnet die Bildhöhe aus der höchsten Bildnummer (vframes); eine
    leere Zeile darunter (Rest eines früheren Laufs mit mehr Zwischenbildern) streckt die Figur doppelt hoch
    (Agora-Aufnahme 21.12.: Cicero doppelt)."""
    gesamt = max(int(v["von"]) + int(v["bilder"]) for v in b.d["animationen"].values())
    zeilen = -(-gesamt // b.sp)
    rest = b.im[zeilen * b.H:]
    assert not rest[..., 3].any(), f"{b.fid}: Bilder unter der letzten Animationszeile"
    b.im = b.im[:zeilen * b.H]
    if zeilen == 1:
        b.d.pop("spalten", None)


# Beamter 2, haare_richten (Sebastian 22.12.: „die Brille geht beim Haare richten verloren“): Die gezeichnete Pose
# hatte keine Brille, PixelLab ließ sie im Übergang von der Nase rutschen. Die Brille aus dem Stand (Bügel ab dem Ohr,
# Rahmen, Glanz) kommt in die Pose, versetzt wie Ohr und Auge (−2, +1), und in die Zwischenbilder, dort zusätzlich um
# die Kopfbewegung gegenüber der Pose verschoben. Im Zwischenbild mit der rutschenden Brille kommt der Kopf aus dem
# nächsten Bild.
BRILLE = {21: range(83, 95), 22: range(72, 95), 23: range(84, 92), 24: range(87, 91)}   # im Stand (Zeile: Spalten)
BRILLE_VERSATZ = (-2, 1)
GLAS = (192, 203, 220)


def brille_auf(c, stand, pose, dx=0, dy=0):
    n = c.copy()
    vx, vy = BRILLE_VERSATZ[0] + dx, BRILLE_VERSATZ[1] + dy
    for y, xs in BRILLE.items():
        for x in xs:
            p = stand[y, x]
            if tuple(p[:3]) == (232, 183, 150) or p[3] == 0:   # Haut zwischen den Gläsern bleibt die Haut der Pose
                continue
            if n[y + vy, x + vx, 3]:
                n[y + vy, x + vx] = p
    return n


def kopfversatz(c, pose, oben=0, unten=45, x0=55, x1=100):
    """Verschiebung des Kopfs (Umriss in Zeilen oben bis unten) gegenüber der Pose."""
    m = pose[oben:unten, x0:x1, 3] > 0
    best = None
    for dy in range(-5, 6):
        for dx in range(-6, 7):
            f = c[oben + dy:unten + dy, x0 + dx:x1 + dx, 3] > 0 if oben + dy >= 0 else None
            if f is None or f.shape != m.shape:
                continue
            w = (f & m).sum() / max(1, (f | m).sum())
            if best is None or w > best[0]:
                best = (w, dx, dy)
    return best[1], best[2]


def brille_zwischenbilder(bilder, stand, pose):
    """Bilder mit Brille an der alten Stelle bleiben; im Bild, in dem sie über den Schnurrbart rutscht, kommt der
    Kopf (Zeilen bis 34, ohne Arm) aus dem nächsten Bild, verschoben um die Kopfbewegung; dann Brille wie in der Pose."""
    sitzt = []
    for c in bilder:
        glas = sc.farbe(c, GLAS)
        glas[:, :60] = False
        glas[:15] = False
        glas[33:] = False   # nur der Kopf; Stempel und Hand bekommen beim Farbangleich teils den Glaston
        ys, xs = np.nonzero(glas)
        sitzt.append(None if len(ys) < 3 else bool(xs.max() <= 92 and ys.max() <= 25))
    aus = []
    for i, c in enumerate(bilder):
        if sitzt[i]:
            aus.append(c)
            continue
        if sitzt[i] is False and i + 1 < len(bilder):
            spender = bilder[i + 1]
            dx, dy = kopfversatz(c, spender)
            c = c.copy()
            for y in range(0, 35):
                for x in range(55, 98):
                    if 0 <= y + dy < c.shape[0]:
                        c[y, x] = spender[y + dy, x + dx]
            c[15:35, 98:102] = 0   # Rest der gerutschten Brille vor der Nase (die Hand ist in diesem Bild unten)
        aus.append(brille_auf(c, stand, pose, *kopfversatz(c, pose)))
    return aus


def bauen(fid, an):
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = 1 + max(max(k) for k in ROHBILDER[(fid, an)] + [(0, 0)])
    if (fid, an) == ("brian", "schild_richten"):
        anzahl = 3
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    posen = [b.get(an, i) for i in range(anzahl)]
    alt = ALTE_FOLGE[(fid, an)]
    wechsel = {}
    for v, z in ROHBILDER[(fid, an)]:
        wechsel[(v, z)] = zwischenbilder(fid, an, v, z, posen[v], posen[z])
    if (fid, an) == ("beamter_2", "haare_richten"):
        posen[1] = brille_auf(posen[1], b.get("idle", 0), posen[1])
        b.put(an, 1, posen[1])
        wechsel[(0, 1)] = brille_zwischenbilder(wechsel[(0, 1)], b.get("idle", 0), posen[1])
    neu, idx = [], {}
    for k, bilder in wechsel.items():
        idx[k] = list(range(a["bilder"] + len(neu), a["bilder"] + len(neu) + len(bilder)))
        neu += bilder
    fest = FEST.get((fid, an))
    folge = []
    for j, (p, n) in enumerate(alt):
        t = []
        if j:
            q = alt[j - 1][0]
            if (q, p) in idx:
                t = idx[(q, p)]
            elif (p, q) in idx:
                t = idx[(p, q)][::-1]
            elif (fid, an, q, p) in ERSATZ:
                t = idx[ERSATZ[(fid, an, q, p)]][::-1]
        folge += t
        if fest:
            halt = fest[1][p]
        else:
            halt = n if j == 0 else max(2, n - len(t))
        folge += [p] * halt
    sc.anhaengen(b, an, neu)
    leere_zeilen_weg(b)
    a["folge"] = folge
    if fest:
        a["ms"] = fest[0]
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
