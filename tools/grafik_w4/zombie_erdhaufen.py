"""Zombie steigt aus dem Grab (Bogen W4-T08): Gemini malt den Erdhaufen nur in Pose 1 bis 3, in Pose 4 steht der Zombie
ohne ihn. Dieses Skript legt den Haufen aus Pose 3 (Erdfarben, Lücken vom Bein mit Erde gefüllt) hinter Pose 4 und hängt zwei
Bilder an, in denen er hinter dem Stand flacher wird (50 und 20 % Höhe): die Erde sackt zusammen, statt zu verschwinden.
Lage: dieselbe Stelle wie in Pose 3, an der Unterkante.

Aufruf nach bew_w4.py (posen_quellen.txt, Zeile zombie t08): python3 tools/grafik_w4/zombie_erdhaufen.py <arbeit>
Überschreibt <arbeit>/zombie/bewegungen/zombie_t08.png und .json (Zellen R, 1 bis 6).
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

stamm = Path(sys.argv[1]) / "zombie" / "bewegungen" / "zombie_t08"
a = np.asarray(Image.open(str(stamm) + ".png").convert("RGBA"))
m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
W, H = m["bild"]
zellen = [a[:, k * W:(k + 1) * W].copy() for k in range(a.shape[1] // W)][:5]
R, P1, P2, P3, P4 = zellen


def unten(b):
    return int(np.nonzero((b[..., 3] > 0).any(1))[0].max())


# Haufen aus Pose 3 (dort kniet der Zombie nur noch darauf): Spalten des Haufens an seiner Unterkante, Zeilen bis
# zur Spitze; Anzug, Haut und Schuh des Zombies werden durch Erde ersetzt
from scipy import ndimage
u3 = unten(P3)
erde = {(0x1d, 0x1c, 0x1b), (0x74, 0x5d, 0x49), (0x0f, 0x0b, 0x05), (0x26, 0x2b, 0x44)}
ist_erde = np.array([[tuple(px[:3]) in erde and px[3] > 0 for px in zeile] for zeile in P3])
xs3 = np.nonzero(ist_erde[u3 - 3:u3 + 1].any(0))[0]
lab, _ = ndimage.label(ist_erde[:, xs3.min():xs3.max() + 1], np.ones((3, 3)))
haupt = lab == np.bincount(lab[u3 - 3:u3 + 1].ravel()[lab[u3 - 3:u3 + 1].ravel() > 0]).argmax()
haupt[:u3 - 26] = False   # nur der Haufen (in Pose 3 rund 27 Zeilen hoch), nicht die Konturen des Beins
ys = np.nonzero(haupt.any(1))[0]
haufen = np.zeros((u3 + 1 - ys.min(), xs3.max() + 1 - xs3.min(), 4), np.uint8)
voll = ndimage.binary_fill_holes(ndimage.binary_closing(haupt[ys.min():u3 + 1], np.ones((5, 5))))
teil = P3[ys.min():u3 + 1, xs3.min():xs3.max() + 1]
haufen[voll] = (0x1d, 0x1c, 0x1b, 255)
echt = haupt[ys.min():u3 + 1]
haufen[echt] = teil[echt]
mitte = (xs3.min() + xs3.max()) / 2


def dahinter(b, hoehe):
    hh = max(2, round(haufen.shape[0] * hoehe))
    k = np.asarray(Image.fromarray(haufen).resize((haufen.shape[1], hh), Image.NEAREST))
    z = np.zeros_like(b)
    x0 = int(round(mitte - k.shape[1] / 2))
    y0 = unten(b) + 1 - hh
    for y, x in zip(*np.nonzero(k[..., 3] > 0)):
        if 0 <= y + y0 < H and 0 <= x + x0 < W:
            z[y + y0, x + x0] = k[y, x]
    vorn = b[..., 3] > 0
    z[vorn] = b[vorn]
    return z


neu = [R, P1, P2, P3, dahinter(P4, 1.0), dahinter(R, 0.5), dahinter(R, 0.2)]
Image.fromarray(np.concatenate(neu, 1)).save(str(stamm) + ".png")
m["bilder"], m["folge"] = len(neu), ["R"] + [str(i) for i in range(1, len(neu))]
Path(str(stamm) + ".json").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
print("Zombie-Erdhaufen", stamm)
