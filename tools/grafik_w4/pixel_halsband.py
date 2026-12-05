"""Pixels Halsband und Augen im Welt-4-Posenbogen (W4-P05a/b) vor bew_w4.py auf das Rot des Grundblatts (ff0044) setzen.

Gemini malt das Halsband dunkelrot (Farbton unter 8 oder über 330 Grad, Sättigung ab 0,45), die Ohren und Ballen
blasser rosa (Sättigung um 0,3). Ohne diesen Schritt landen Halsband und Augen beim Farbabgleich auf dem Ohren-Rosa f6757a; die Augen
(Farbton 18 bis 45 Grad) werden deshalb rein auf feae34 gesetzt, Ohren und Ballen rein auf f6757a.
Aufruf: python3 tools/grafik_w4/pixel_halsband.py <freigestellter Bogen> <ziel>
"""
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
rot = ((hue < 8) | (hue > 330)) & (sat >= 0.45) & (mx > 0.25) & (a[..., 3] > 0)
a[rot, :3] = (255, 0, 68)
ohr = ((hue < 8) | (hue > 330)) & (sat >= 0.2) & (sat < 0.45) & (mx > 0.55) & (a[..., 3] > 0)
a[ohr, :3] = (246, 117, 122)
auge = (hue > 18) & (hue < 45) & (sat >= 0.4) & (mx > 0.4) & (a[..., 3] > 0)
a[auge, :3] = (254, 174, 52)
Image.fromarray(a).save(sys.argv[2])
print("Halsband rot:", int(rot.sum()), "Augen orange:", int(auge.sum()), "Ohren rosa:", int(ohr.sum()), "Pixel")
