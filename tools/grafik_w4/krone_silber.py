"""Krone im Löwen-Sprungbogen (W4-T07) silbern färben wie im Konzeptblatt; Gemini malt sie golden.

Nur Gold-Töne (Farbton 36 bis 62 Grad, gesättigt) im oberen Teil der Posen 3 und 4 (rechts von x 950, über y 300 im
freigestellten Bogen), Helligkeit bleibt. Fell liegt bei 30 bis 35 Grad und bleibt.
Aufruf: python3 tools/grafik_w4/krone_silber.py <freigestellter Bogen> <ziel> [x0 y0 x1 y1]
(Bereich, Standard 950 0 Bildbreite 300; die Hyäne verliert die Krone in Pose 4 von W4-T06.)
"""
import colorsys
import sys

import numpy as np
from PIL import Image

a = np.asarray(Image.open(sys.argv[1]).convert("RGBA")).copy()
x = a[..., :3].astype(np.float32) / 255.0
mx, mn = x.max(-1), x.min(-1)
dd = mx - mn + 1e-6
r, g, b = x[..., 0], x[..., 1], x[..., 2]
hue = np.where(mx == r, ((g - b) / dd) % 6, np.where(mx == g, (b - r) / dd + 2, (r - g) / dd + 4)) * 60
sat = dd / (mx + 1e-6)
ort = np.zeros(mx.shape, bool)
x0, y0, x1, y1 = (int(v) for v in sys.argv[3:7]) if len(sys.argv) > 6 else (950, 0, a.shape[1], 300)
ort[y0:y1, x0:x1] = True
gold = ort & (hue > 36) & (hue < 62) & (sat > 0.35) & (a[..., 3] > 0)
a[gold, :3] = np.clip(mx[gold, None] * np.array([182, 176, 188]), 0, 255).astype(np.uint8)
Image.fromarray(a).save(sys.argv[2])
print("Krone silbern:", int(gold.sum()), "Pixel")
