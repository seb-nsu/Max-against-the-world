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
from scipy import ndimage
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
    if s.shape[0] < anfang.shape[0]:   # Rohbild in der alten Zellhöhe: oben auffüllen wie die Zellen
        s = np.concatenate([np.zeros((anfang.shape[0] - s.shape[0],) + s.shape[1:], s.dtype), s])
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


# Beamter 2, haare_richten: Die alte gezeichnete Pose hatte keine Brille (Sebastian 22.12.) und einen dunkelbraunen
# Arm mit braunem Ärmel und eine Klauenhand (Review 23.12., R6-PR-202). Die Pose kommt jetzt aus einer eigenen Quelle:
# Brille aus dem Stand, Ärmel, Arm und Hand mit PixelLab inpaint_image_pro_flash neu gemalt (Seed 11) und auf die
# Farben von Stand und Pose gesetzt. Der Übergang 0→1 ist danach neu mit pixminimax erzeugt (Seed 5), beide Enden
# mit Brille, daher braucht es keine Nacharbeit an den Zwischenbildern mehr.
# Pose 0 war der Stand mit offenem Mund; der Mund sprang am Anfang und Ende (Animationsprüfung 24.12., Stufe C).
STAND_ALS_POSE0 = {("cicero", "armreif"), ("cicero", "raeuspern"), ("cicero", "toga_zupfen"), ("archimedes", "gruebeln")}
POSE_QUELLE = {("beamter_2", "haare_richten", 1): "pl7_beamter_2_haare_richten_pose1.png"}

# Beamter 1, eindoesen (Animationsprüfung 24.12.): Im letzten Bild des Rückwegs stößt der Kopf oben an die Zelle
# (PixelLab hat in 150 px Höhe gerechnet, die Kuppe fehlt), und die Papierrolle endet in Pose 2 und im Bild danach
# flach an der rechten Zellkante. Die Zelle wird wie in PR 148 oben um 3 px höher (153), die fehlende Kuppe kommt
# aus dem Stand (auf den Kopf ausgerichtet), die Rolle bekommt am rechten Rand ein rundes Ende.
ZELLHOEHE = {"beamter_1": 153}
UMRISS = (24, 20, 37, 255)


def zelle_erhoehen(b, h):
    """Jede Zelle oben um h − H leere Zeilen erhöhen (Füße bleiben an der Unterkante)."""
    zu = h - b.H
    if zu <= 0:
        return
    zeilen = -(-b.im.shape[0] // b.H)
    neu = np.zeros((zeilen * h, b.im.shape[1], 4), b.im.dtype)
    for r in range(zeilen):
        neu[r * h + zu:(r + 1) * h] = b.im[r * b.H:(r + 1) * b.H]
    b.im = neu
    b.H = h
    b.d["bild"] = [b.W, h]


def kuppe_aus_stand(c, stand, zu):
    """Ist der Kopf in der alten obersten Zeile (zu) angeschnitten, die Zeilen darüber aus dem Stand füllen,
    verschoben so, dass sich die Kopfumrisse darunter decken."""
    if not c[zu, :, 3].any() or c[zu - 1, :, 3].any():
        return c
    m = c[zu:zu + 24, :, 3] > 0
    best = None
    for dy in range(-8, 9):
        for dx in range(-14, 15):
            y0 = zu + dy
            if y0 < 0 or y0 + 24 > stand.shape[0]:
                continue
            f = np.roll(stand[y0:y0 + 24, :, 3] > 0, -dx, axis=1)
            w = (f & m).sum() / max(1, (f | m).sum())
            if best is None or w > best[0]:
                best = (w, dx, dy)
    _, dx, dy = best
    n = c.copy()
    for y in range(zu):
        if 0 <= y + dy < stand.shape[0]:
            q = np.roll(stand[y + dy], -dx, axis=0)
            n[y][q[:, 3] > 0] = q[q[:, 3] > 0]
    return n


# Brian (Animationsprüfung 24.12.): Das Schild um den Hals ist im Stand heller als der Kittel; die gezeichneten Posen
# und die Zwischenbilder haben es kittelfarben. Innerhalb des Schildrahmens (Kasten, Startpunkt; nach dem Umriss
# begrenzt) wird Kittel zu Schildhell und Kittelschatten zu Kittel, wie im Stand. Bild 12 von abwehren (Rückweg, der
# ferne Arm fehlt) fällt weg; die Nummern unten gelten danach.
SCHILD = {
    ("brian", "abwehren"): {2: ((57, 67, 78, 86), (70, 78)), 3: ((61, 72, 83, 91), (70, 80)),
                            8: ((59, 69, 79, 87), (70, 78)), 9: ((60, 72, 81, 88), (70, 80)),
                            10: ((59, 71, 80, 87), (70, 80)), 11: ((56, 67, 76, 85), (66, 76)),
                            12: ((55, 67, 75, 82), (65, 75))},
    ("brian", "schild_richten"): {1: ((60, 66, 80, 84), (70, 76)), 2: ((60, 66, 80, 84), (70, 76)),
                                  6: ((60, 67, 80, 84), (70, 76))},
    ("brian", "seufzen"): {1: ((56, 71, 77, 88), (66, 80)), 2: ((58, 71, 79, 89), (68, 80)),
                           3: ((57, 74, 81, 89), (68, 80))},
}
WEG = {("brian", "abwehren", (3, 0)): [2]}
KITTEL, SCHILDHELL, KITTELSCHATTEN = (184, 111, 80), (194, 133, 105), (115, 62, 57)


def schild_hell(c, kasten, start):
    x0, y0, x1, y1 = kasten
    t = c[y0:y1 + 1, x0:x1 + 1]
    grenze = np.all(t[..., :3] == UMRISS[:3], -1) | np.all(t[..., :3] == (62, 39, 49), -1)
    lab, _ = ndimage.label((t[..., 3] > 0) & ~grenze)
    feld = lab == lab[start[1] - y0, start[0] - x0]
    hell = (feld & np.all(t[..., :3] == SCHILDHELL, -1)).sum()
    if hell > (feld & np.all(t[..., :3] == KITTEL, -1)).sum():   # schon umgefärbt (gezeichnete Pose, zweiter Lauf)
        return c
    n = c.copy()
    u = n[y0:y1 + 1, x0:x1 + 1]
    k = feld & np.all(t[..., :3] == KITTEL, -1)
    s = feld & np.all(t[..., :3] == KITTELSCHATTEN, -1)
    u[k, :3] = SCHILDHELL
    u[s, :3] = KITTEL
    return n


# Cicero (Animationsprüfung 24.12.): Die gezeichneten Gestenposen haben das Haar im hellen Glanzton, der Stand im
# Graublau; das Haar springt. Im Haarbereich (Zeilen bis 30, ab Spalte 58; der erhobene Arm liegt links davon)
# wird der Glanzton zum Graublau des Stands.
HAAR = {"cicero": ((0, 31, 58, 100), (192, 203, 220), (139, 155, 180))}


def haar_wie_stand(c, fid):
    (y0, y1, x0, x1), alt, neu = HAAR[fid]
    n = c.copy()
    t = n[y0:y1, x0:x1]
    m = np.all(t[..., :3] == alt, -1) & (t[..., 3] > 0)
    t[m, :3] = neu
    return n


def rand_rund(c):
    """Was an der rechten Zellkante endet, eine Spalte nach innen mit Umriss und abgerundeten Ecken schließen."""
    ys = np.nonzero(c[:, -1, 3])[0]
    if not len(ys):
        return c
    n = c.copy()
    n[ys, -1] = 0
    n[ys, -2] = UMRISS
    for y in (ys.min(), ys.max()):
        n[y, -2] = 0
        n[y, -3] = UMRISS
    return n


def bauen(fid, an):
    b = Bogen(fid)
    zelle_erhoehen(b, ZELLHOEHE.get(fid, b.H))
    a = b.anim(an)
    anzahl = 1 + max(max(k) for k in ROHBILDER[(fid, an)] + [(0, 0)])
    if (fid, an) == ("brian", "schild_richten"):
        anzahl = 3
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    if (fid, an) in STAND_ALS_POSE0:
        b.put(an, 0, b.get("idle", 0))
    for (f, n, i), datei in POSE_QUELLE.items():
        if (f, n) == (fid, an):
            b.put(an, i, np.asarray(Image.open(QUELLEN / datei).convert("RGBA")).astype(b.im.dtype))
    posen = [b.get(an, i) for i in range(anzahl)]
    alt = ALTE_FOLGE[(fid, an)]
    wechsel = {}
    for v, z in ROHBILDER[(fid, an)]:
        wechsel[(v, z)] = zwischenbilder(fid, an, v, z, posen[v], posen[z])
    for (f, n, k), weg in WEG.items():
        if (f, n) == (fid, an):
            wechsel[k] = [c for j, c in enumerate(wechsel[k]) if j not in weg]
    if fid in ZELLHOEHE:
        zu = 3
        stand = b.get("idle", 0)
        for k in wechsel:
            wechsel[k] = [rand_rund(kuppe_aus_stand(c, stand, zu)) for c in wechsel[k]]
        for i in range(anzahl):
            posen[i] = rand_rund(posen[i])
            b.put(an, i, posen[i])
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
    if fid in HAAR:
        for i in range(a["bilder"]):
            b.put(an, i, haar_wie_stand(b.get(an, i), fid))
    for i, (kasten, start) in SCHILD.get((fid, an), {}).items():
        b.put(an, i, schild_hell(b.get(an, i), kasten, start))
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
