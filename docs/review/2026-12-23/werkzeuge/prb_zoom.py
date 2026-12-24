#!/usr/bin/env python3
"""Prüfer prb: ausgewählte Bilder einer Animation vergrößert nebeneinander (nur lesen).
  python3 prb_zoom.py REF FIGUR ANIM ZIEL.png SKALA [i,j,k | alle | nN] [x0,y0,x1,y1]
  Ausschnitt in Zellkoordinaten (optional). nN = N gleichmäßig verteilte Bilder."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import anim_vergleich as av
from PIL import Image, ImageDraw
ref, fig, anim, ziel, sk = sys.argv[1:6]
sk = int(sk)
wahl = sys.argv[6] if len(sys.argv) > 6 else "alle"
boxarg = sys.argv[7] if len(sys.argv) > 7 else None
bl, ms, a = av.bilder(ref, fig, anim)
box = None
if boxarg and boxarg.startswith("auto"):
    # Hülle aller Bilder, optional auto:OBEN_ANTEIL (nur der obere Teil der Hülle)
    ks = [b.getbbox() for b in bl if b.getbbox()]
    box = [min(k[0] for k in ks), min(k[1] for k in ks), max(k[2] for k in ks), max(k[3] for k in ks)]
    if ":" in boxarg:
        box[3] = box[1] + int((box[3] - box[1]) * float(boxarg.split(":")[1]))
elif boxarg:
    box = [int(v) for v in boxarg.split(",")]
n = len(bl)
if wahl == "versch":
    idx = []; seh = set()
    for i, im in enumerate(bl):
        k = im.tobytes()
        if k not in seh:
            seh.add(k); idx.append(i)
elif wahl == "alle":
    idx = list(range(n))
elif wahl.startswith("n"):
    k = int(wahl[1:]); idx = sorted(set(round(i * (n - 1) / max(1, k - 1)) for i in range(k)))
else:
    idx = [int(v) for v in wahl.split(",")]
# gleiche Zellen nur einmal
aus = []
for i in idx:
    im = bl[i]
    if box: im = im.crop(box)
    g = Image.new("RGBA", im.size, (52, 110, 70, 255)); g.alpha_composite(im)
    aus.append((i, g.resize((g.width * sk, g.height * sk), Image.NEAREST)))
MAXB = 1540
zeilen = [[]]; x = 0
for i, b in aus:
    if x + b.width + 4 > MAXB and zeilen[-1]:
        zeilen.append([]); x = 0
    zeilen[-1].append((i, b)); x += b.width + 4
zh = aus[0][1].height + 12
w = max(sum(b.width + 4 for _, b in z) for z in zeilen)
bild = Image.new("RGB", (w, zh * len(zeilen)), (20, 20, 20)); d = ImageDraw.Draw(bild)
for r, z in enumerate(zeilen):
    x = 0
    for i, b in z:
        bild.paste(b, (x, r * zh + 12)); d.text((x + 2, r * zh), str(i), fill=(255, 220, 90)); x += b.width + 4
bild.save(ziel); print(n, "Bilder,", ms, "ms; gezeigt", idx, bild.size)
