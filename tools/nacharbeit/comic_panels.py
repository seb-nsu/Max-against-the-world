"""Vier Comic-Panels für den Sortier-Bildschirm im Werbespot-Set (W4-G05, Rätsel 11d, 4. Dezember 2026).

Quelle: Gemini-Bogen vom 27.11. (quellen/W4-G05_comic_panels.png, 1×4 auf Magenta). Zwischen Panel 1 und 2 hat
Gemini eine verwischte Brücke gemalt; die Panels werden deshalb an festen Rahmen ausgeschnitten, Magenta-Reste
im Panel mit der nächsten Panelfarbe gefüllt, auf 100 × 96 verkleinert, auf 48 Farben gebracht und mit einem
2 px Rahmen (Umrissfarbe) versehen. Ergebnis: game/grafik/ambiente/w4_comic_panels.png, vier Bilder
nebeneinander in der richtigen Reihenfolge (Schurke lacht, Held springt, Explosion, Schurke im Käse).

Aufruf: python3 tools/nacharbeit/comic_panels.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
Q = R / "tools/nacharbeit/quellen/W4-G05_comic_panels.png"
ZIEL = R / "game/grafik/ambiente/w4_comic_panels.png"
RAHMEN = [(55, 41, 1031, 985), (1067, 41, 2043, 985), (2084, 41, 3058, 985), (3099, 41, 4075, 985)]
B, H = 100, 96
UMRISS = (38, 43, 68)

a = np.asarray(Image.open(Q).convert("RGB")).astype(int)
streifen = Image.new("RGBA", (B * 4, H))
for k, (x0, y0, x1, y1) in enumerate(RAHMEN):
    t = a[y0:y1, x0:x1].copy()
    mag = (np.minimum(t[..., 0], t[..., 2]) - t[..., 1]) > 60
    if mag.any():   # Magenta-Reste mit der nächsten Panelfarbe füllen
        _, (iy, ix) = ndimage.distance_transform_edt(mag, return_indices=True)
        t = t[iy, ix]
    b = Image.fromarray(t.astype(np.uint8)).resize((B, H), Image.BOX)
    b = b.quantize(48, method=Image.Quantize.MEDIANCUT).convert("RGB")
    o = np.asarray(b).copy()
    o[:2], o[-2:], o[:, :2], o[:, -2:] = UMRISS, UMRISS, UMRISS, UMRISS
    streifen.paste(Image.fromarray(o).convert("RGBA"), (k * B, 0))
streifen.save(ZIEL)
print(ZIEL, B, H)
