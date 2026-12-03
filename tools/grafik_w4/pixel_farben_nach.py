"""Pixels Welt-4-Posen (Streifen q05a, q05b) nach bew_w4.py: Rosa und Rot nach Lage zuordnen.

Der Farbabgleich verteilt Ohren-Rosa (f6757a) und Halsband-Rot (ff0044) je Bogen unterschiedlich. Hier wird jede
zusammenhängende Fläche dieser beiden Farben neu gesetzt: liegt sie im oberen Viertel der Figur (Ohren) oder ist sie
kleiner als 8 Pixel (Ballen, Nase), wird sie Rosa, sonst Rot (Halsband). Zelle R (Bild aus dem Spiel-Sprite) bleibt.
Aufruf: python3 tools/grafik_w4/pixel_farben_nach.py <arbeit> q05a q05b
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROSA = (246, 117, 122)
ROT = (255, 0, 68)

for q in sys.argv[2:]:
    stamm = Path(sys.argv[1]) / "pixel" / "bewegungen" / f"pixel_{q}"
    info = json.loads(stamm.with_suffix(".json").read_text())
    w, h = info["bild"]
    a = np.asarray(Image.open(stamm.with_suffix(".png")).convert("RGBA")).copy()
    n = 0
    for i, f in enumerate(info["folge"]):
        if f == "R":
            continue
        z = a[:, i * w:(i + 1) * w]
        ys = np.nonzero(z[..., 3].any(1))[0]
        oben = ys.min() + (ys.max() - ys.min()) * 0.25
        rgb = z[..., :3]
        maske = (z[..., 3] > 0) & (np.all(rgb == ROSA, -1) | np.all(rgb == ROT, -1))
        lab, k = ndimage.label(maske)
        for j in range(1, k + 1):
            m = lab == j
            yy = np.nonzero(m)[0]
            z[m, :3] = ROSA if yy.min() < oben or m.sum() < 8 else ROT
            n += 1
    Image.fromarray(a).save(stamm.with_suffix(".png"))
    print("pixel", q, "Flächen neu:", n)
