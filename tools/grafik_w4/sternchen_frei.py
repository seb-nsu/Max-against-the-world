"""Pixel-Sternchen (W4-B15): nur die Sterne aus dem Gemini-Bogen behalten, den Kater auf Magenta setzen.

Gemini hat den Kater im Bogen schlanker, gestreift und mit anderem Kopf gemalt als Pixels Spielblatt. Deshalb
bleibt Pixel im Spiel sein eigenes Sprite, und nur die drei kreisenden Sterne werden ein Effekt-Streifen
(tools/ambiente.yaml, Eintrag W4-B15, Ziel w4_sternchen). Die Sterne sind im Bogen eigene Flächen mit Kontur;
alles, was zu einer großen Fläche gehört (der Kater), wird Magenta.

Aufruf: python3 tools/grafik_w4/sternchen_frei.py <W4-B15_pixel_sternchen.png> <ziel.png>
"""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

GRENZE = 5000   # Quellpixel: ein Stern hat rund 1.800, der Kater über 100.000

a = np.asarray(Image.open(sys.argv[1]).convert("RGB")).copy()
r, g, b = (a[..., i].astype(int) for i in range(3))
fg = ~((r > 150) & (b > 150) & (g < 110))
lab, n = ndimage.label(fg)
groesse = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
gross = np.zeros(n + 1, bool)
gross[1:] = groesse > GRENZE
a[gross[lab] | ~fg] = (255, 0, 255)
Image.fromarray(a).save(sys.argv[2])
print("Sterne:", int(((groesse > 200) & (groesse <= GRENZE)).sum()), "Flächen")
