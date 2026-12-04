"""Pixel schnuppert im Sitzen (AP-06, R5-AN-02, 4. Dezember 2026).

Bisher begann „schnuppern“ mit einer eigenen Sitzzeichnung (6 px neben dem Ruhebild), streckte sich dann im Stehen
nach vorn und endete in einer dritten Zeichnung. Neu: Ruhebild, vorbeugen, Nase zum Boden, Schnurrhaare zucken,
noch einmal, wieder aufrichten und die Nase lecken, Ruhebild. Hinterteil und Schwanz bleiben am Ort.

Posen aus einem Meshy-Bild (image-to-image, nano-banana-2, 6 Credits, Freigabe „AP-06 Komplett mit 180 Credits“;
Vorlage das Ruhebild), Ablauf wie bei pixel_aufwachen.py: pixel_halsband.py, bew_w4.py --posen 4 --ref-pose 1
--dick 1, pixel_farben_nach.py (quellen/pixel_schnupp.png: R und die vier Posen, an R ausgerichtet).

Aufruf: python3 tools/nacharbeit/pixel_schnuppern.py
"""
import json, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = R / "tools/nacharbeit/quellen"
d = json.loads((R / "game/daten/figuren/pixel.json").read_text(encoding="utf-8"))
W, H = d["bild"]
im = Image.open(R / "game/grafik/figuren/pixel.png").convert("RGBA")
idle = np.asarray(im.crop((0, 0, W, H)))
w = json.loads((Q / "pixel_schnupp.json").read_text(encoding="utf-8"))["bild"][0]
a = np.asarray(Image.open(Q / "pixel_schnupp.png").convert("RGBA"))
teile = [a[:, k * w:(k + 1) * w] for k in range(a.shape[1] // w)]


def rahmen(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return xs.min(), ys.max()


def ohne_reste(b):
    lab, n = ndimage.label(b[..., 3] > 0, structure=np.ones((3, 3)))
    g = np.bincount(lab.ravel())
    b = b.copy()
    b[(lab > 0) & (g[lab] < 12)] = 0
    # Halsband, das beim Farbabgleich rosa wurde (Ohren-Rosa f6757a), wieder rot: rosa Flächen ab 8 Pixeln, die
    # tiefer als die Ohren liegen oder lang gestreckt sind (Ohren sind klein und rund)
    rosa = (b[..., 3] > 0) & np.all(b[..., :3] == (246, 117, 122), axis=-1)
    oben = np.nonzero(b[..., 3] > 0)[0].min()
    lab, n = ndimage.label(rosa, structure=np.ones((3, 3)))
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        lang = max(np.ptp(ys), np.ptp(xs)) >= 6
        if len(ys) >= 8 and (ys.min() > oben + 8 or lang):
            b[ys, xs, :3] = (255, 0, 68)
    return b


ix, iy = rahmen(idle); rx, ry = rahmen(teile[0])
bilder = [idle]
for t in teile[1:]:
    t = ohne_reste(t)
    f = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(t[..., 3] > 0)
    f[ys + iy - ry, xs + ix - rx] = t[ys, xs]
    bilder.append(f)
I, P1, P2, P3, P4 = range(5)
folge = [I, I, P1, P1, P2, P2, P2, P3, P3, P2, P2, P3, P3, P1, P4, P4, P4, I, I]
tmp = Path(tempfile.mkdtemp()); png = tmp / "schnuppern.png"
s = Image.new("RGBA", (W * len(folge), H))
for k, i in enumerate(folge):
    s.paste(Image.fromarray(bilder[i]), (k * W, 0))
s.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": 130, "schleife": False, "bild": [W, H]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("pixel")
fe.zusammensetzen("pixel", Wb, Hb, anims, [("schnuppern", png.with_suffix(".json"))], bericht)
print("\n".join(bericht))
