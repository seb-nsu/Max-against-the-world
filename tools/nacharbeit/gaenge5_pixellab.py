"""Paket P5 (21.12.2026): zehn Gänge neu aus Meshy-Clips mit PixelLab (liste.md Nr. 104–108, 110–114, Weg B).

Weg B: Die Winkel des Meshy-Clips aus tools/lauf_rig/figuren/<fid>/konfig.json (Zyklus, ohne neue Meshy-Credits)
werden in 12 Skelette (COCO-18) für den gemalten Stand umgerechnet; PixelLab (animate_with_skeleton_v3, Seitenansicht,
Blick nach Osten) zeichnet den Stand in diese Posen. Die zwölf Rohbilder je Figur liegen unverändert in
quellen/stufe_c/pl5_<fid>_walk.png (ein Streifen, Zellgröße wie der Bogen). Wie beim Humbert-Test (Sebastian
21.12.: 8 Bilder „etwas zu schnell“, 12 Bilder „sieht gut aus“) haben alle Gänge 12 Bilder (Alwin 11, siehe WEG).

Das Skript liest die Bögen aus dem Arbeitsstand (nicht aus einem festen Commit), ersetzt nur die Animation „walk“
und ist wiederholbar: Ändert ein anderer Zweig dieselben Bögen, nach dem Merge einfach neu laufen lassen.

Nacharbeit je Bild:
- auf den Boden: unterste Zeile wie im Stand (PixelLab lässt den Standfuß teils 1–3 px schweben)
- lose Krümel (< 4 px) weg, kleine Löcher zu, Lücke zwischen den Beinen mit Kontur (luecken)
- Grimmzahn: Schild pixelgenau aus dem Stand (PixelLab streute rote, grüne und blaue Pixel in Schrift und Rand)
- Goblin 2: helle Sohlenkante (Farbe des Hemds) und grüne Pixel in Fußhöhe werden Umriss, 1-px-Spalt zur Sohle zu
- Fährmann: Stab 3 px angehoben (schliff sonst am Boden mit, weil er fest an der Hand hängt)
- Toadi: Bild 6 hatte grüne Pixel an den Händen, Hände aus Bild 5

Tempo: ms so, dass schritt_px / Zyklusdauer zum walk_speed der Figur passt (tools/schritt.py --pruefen, 15 %).
Danach: python3 tools/schritt.py, python3 tools/alles_pruefen.py --erzeugen
Aufruf: python3 tools/nacharbeit/gaenge5_pixellab.py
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
UMRISS_G2 = (38, 43, 68)

# fid: ms je Bild (12 Bilder). Begründung je Figur: walk_speed (character_*.tscn) bzw. Skripttempo
MS = {
    "kommissar": 62,       # walk_speed 120, schritt_px 90
    "humbert": 60,         # walk_speed 180, schritt_px 132 (laufen_zu 100 im Keller: Beinfaktor 0,6)
    "rotkaeppchen": 55,    # läuft nur per laufen_zu 110 (Dorfplatz), schritt_px 72
    "toadi": 50,           # walk_speed 180, schritt_px 108, rennt (laufen_zu 150 im Thronsaal: Beinfaktor 0,83)
    "zeldina_finale": 78,  # Finale: laufen_zu 90, schritt_px 84
    "alwin": 45,           # walk_speed 180, schritt_px 88 (11 Bilder, siehe WEG)
    "faehrmann": 72,       # walk_speed 120, schritt_px 104
    "goblin_2": 37,        # walk_speed 90, schritt_px 40
    "gollo": 45,           # walk_speed 115, schritt_px 62
    "grimmzahn": 48,       # walk_speed 100, schritt_px 58
}
# Bilder, die wegfallen (0-basiert): Alwin Bild 11 hatte verschmierte Stiefel (zwei Schäfte übereinander)
WEG = {"alwin": [11]}


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def rohbilder(fid, w):
    s = np.asarray(Image.open(QUELLEN / f"pl5_{fid}_walk.png").convert("RGBA"))
    return [s[:, i * w:(i + 1) * w].copy() for i in range(s.shape[1] // w)]


def unterste(c):
    return np.nonzero((c[..., 3] > 0).any(1))[0][-1]


def auf_boden(c, boden):
    dy = boden - unterste(c)
    if dy <= 0:
        return c
    n = np.zeros_like(c)
    n[dy:] = c[:-dy]
    return n


def teil_aus(c, quelle, box, such=(4, 8)):
    """Starres Teil (Schild, Hände) aus quelle übernehmen; Versatz per Vergleich der Masken."""
    x0, y0, x1, y1 = box
    q = quelle[y0:y1, x0:x1]
    qm = q[..., 3] > 0
    best = None
    for dy in range(-such[1], such[1] + 1):
        for dx in range(-such[0], such[0] + 1):
            if y0 + dy < 0 or x0 + dx < 0 or y1 + dy > c.shape[0] or x1 + dx > c.shape[1]:
                continue
            fm = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx, 3] > 0
            wert = (fm & qm).sum() / max(1, (fm | qm).sum())
            if best is None or wert > best[0]:
                best = (wert, dx, dy)
    _, dx, dy = best
    n = c.copy()
    f = n[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
    f[..., 3] = 0
    f[qm] = q[qm]
    return n


def goblin_sohle(c, unten=16):
    n = c.copy()
    y0 = n.shape[0] - unten
    for f in ((90, 105, 136), (139, 155, 180), (62, 137, 72), (38, 92, 66)):
        m = sc.farbe(n, f)
        m[:y0] = False
        n[m, :3] = UMRISS_G2
    a = n[..., 3] > 0
    spalt = np.zeros_like(a)
    spalt[1:-1] |= a[:-2] & a[2:]
    spalt[:, 1:-1] |= a[:, :-2] & a[:, 2:]
    spalt &= ~a
    spalt[:y0] = False
    n[spalt] = (*UMRISS_G2, 255)
    return n


def stab_heben(c, hoch=3):
    """Fährmann: Der Stab hängt fest an der Hand und schliff im Gang am Boden entlang (er stand im Stand auf dem
    Boden). Im Gang wird er getragen: unterste Zeilen des Stabs weg, unten ein dunkler Abschluss. Stab = schmale
    Säule rechts der Füße (x 93–101); berührt dort ein Fuß den Stab, bleibt das Bild wie es ist."""
    n = c.copy()
    unten = unterste(n)
    a = n[..., 3] > 0
    zeilen = a[unten - hoch + 1:unten + 1]
    if not zeilen[:, 96].all():
        return n
    x0, x1 = 96, 97
    while x0 > 0 and zeilen[:, x0 - 1].any():
        x0 -= 1
    while zeilen[:, x1].any():
        x1 += 1
    if x1 - x0 > 7:   # breiter als der Stab: ein Fuß steht daneben
        return n
    n[unten - hoch + 1:unten + 1, x0:x1] = 0
    kante = n[unten - hoch, x0:x1]
    kante[kante[:, 3] > 0] = (24, 20, 37, 255)
    return n


def luecken(c):
    """Eingeschlossene Lücken im Unterkörper (tools/lauf_rig/beine_pruefen.py): bis 6 px sind fehlende Pixel im Stoff
    und werden mit der häufigsten Nachbarfarbe gefüllt; größere sind die Lücke zwischen den Beinen, deren Rand bekommt
    die Konturfarbe (PixelLab ließ die Innenkanten der Beine ohne Kontur)."""
    n = c.copy()
    m = n[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    loch = ndimage.binary_fill_holes(m) & ~m
    loch[:ys[0] + (ys[-1] - ys[0]) // 2] = False
    kreuz = ndimage.generate_binary_structure(2, 1)
    aussen = ndimage.binary_dilation(~ndimage.binary_fill_holes(m), kreuz) & m
    farben, zahl = np.unique(n[aussen][:, :3], axis=0, return_counts=True)
    kontur = (*farben[zahl.argmax()], 255)
    lab, k = ndimage.label(loch, kreuz)
    for j in range(1, k + 1):
        teil = lab == j
        rand = ndimage.binary_dilation(teil, kreuz) & m
        if teil.sum() <= 6:
            px, anz = np.unique(n[rand], axis=0, return_counts=True)
            n[teil] = px[anz.argmax()]
        else:
            n[rand] = kontur
    return n


def gruen_weg(c, ersatz):
    """Toadi: grüne Pixel (nicht in Toadis Farben) durch dieselbe Stelle aus dem Nachbarbild ersetzen."""
    g = c.astype(int)
    m = (g[..., 1] > g[..., 0] + 20) & (g[..., 1] > g[..., 2] + 10) & (c[..., 3] > 0)
    if not m.any():
        return c
    ys, xs = np.nonzero(m)
    box = (max(0, xs.min() - 8), max(0, ys.min() - 6), min(c.shape[1], xs.max() + 9), min(c.shape[0], ys.max() + 7))
    return teil_aus(c, ersatz, box, (3, 4))


def bauen(fid):
    b = Bogen(fid)
    stand = b.get("idle", 0)
    boden = unterste(stand)
    neu = rohbilder(fid, b.W)
    assert neu[0].shape == stand.shape, (fid, neu[0].shape, stand.shape)
    for i, c in enumerate(neu):
        if fid == "grimmzahn":
            c = teil_aus(c, stand, (80, 22, 138, 67))
        if fid == "goblin_2":
            c = goblin_sohle(c)
        c = luecken(auf_boden(c, boden))
        if fid == "faehrmann":
            c = stab_heben(c)
        neu[i] = sc.krumen_weg(c, 4)
    if fid == "toadi":
        neu = [gruen_weg(c, neu[i - 1]) for i, c in enumerate(neu)]
    neu = [c for i, c in enumerate(neu) if i not in WEG.get(fid, [])]
    a = b.anim("walk")
    for i in range(a["bilder"]):
        b.put("walk", i, np.zeros_like(stand))
    a["bilder"] = 0
    sc.anhaengen(b, "walk", neu)
    a["ms"] = MS[fid]
    a["schleife"] = True
    b.speichern()
    print(f"{fid}: walk {len(neu)} Bilder ab {a['von']}, {MS[fid]} ms")


if __name__ == "__main__":
    for fid in sys.argv[1:] or MS:
        bauen(fid)
