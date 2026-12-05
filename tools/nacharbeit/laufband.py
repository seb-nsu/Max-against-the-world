"""Das Laufband in der Fondue-Fabrik läuft (W4-B31, Aseprite-Durchgang 4. Dezember 2026).

Gemini hat ein gerades Band gemalt, das gemalte im Raum hat zwei Ebenen mit Knick; ein Bild darüber passte nicht.
Deshalb bleibt das gemalte Band, und nur seine Vorderkante läuft: Aus dem Raumbild wird der Streifen der
Vorderkante (x 343 bis 496, y 230 bis 242) ausgeschnitten. In acht Bildern wandern helle Glieder 1 px je Bild nach
rechts über das dunkle Band, und in den fünf Rollen dreht sich ein Schlitz (waagrecht, schräg, senkrecht, schräg).
Der Käse liegt still auf dem Band, das läuft nur, wenn die Maschine läuft: der Raum zeigt den Streifen als
Effekt (tools/layout/welt-4.yaml, fondue_fabrik).

Aufruf: python3 tools/nacharbeit/laufband.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
BG = R / "game/grafik/hintergruende/w4_bg_fondue_fabrik_v01.png"
ZIEL = R / "game/grafik/ambiente/w4_laufband.png"
X0, Y0, X1, Y1 = 343, 230, 497, 243
ROLLEN = [350, 391, 421, 453, 489]     # Mitte der Rollen, Zeile 236
BILDER = 8
GLIED = (75, 96, 111, 255)
SCHLITZ = (24, 23, 42, 255)
GRAU = (130, 152, 162, 255)

a = np.asarray(Image.open(BG).convert("RGBA"))[Y0:Y1, X0:X1].copy()
h, w = a.shape[:2]
schwarz = a[..., :3].sum(-1) < 40               # dunkles Band und Umrisse
band = np.zeros((h, w), bool)
band[7, :] = True                                # Zeile 237: Mitte des Bandes
band &= schwarz
for x in ROLLEN:
    band[:, max(0, x - X0 - 4):x - X0 + 5] = False
schlitze = [[(-1, 0), (0, 0), (1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1), (0, 0), (0, 1)], [(-1, -1), (0, 0), (1, 1)]]
streifen = Image.new("RGBA", (w * BILDER, h))
for i in range(BILDER):
    b = a.copy()
    for x in range(w):
        if (x - i) % 8 in (0, 1):
            for y in range(h):
                if band[y, x]:
                    b[y, x] = GLIED
    for x in ROLLEN:
        cx, cy = x - X0, 236 - Y0
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if b[cy + dy, cx + dx, :3].sum() < 40:
                    b[cy + dy, cx + dx] = GRAU
        for dx, dy in schlitze[i % 4]:
            b[cy + dy, cx + dx] = SCHLITZ
    streifen.paste(Image.fromarray(b), (i * w, 0))
streifen.save(ZIEL)
print(ZIEL, w, h, "Mitte", X0 + w / 2, Y0 + h / 2)
