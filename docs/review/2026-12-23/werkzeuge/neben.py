#!/usr/bin/env python3
"""neben.py ZIEL.png BILD [BILD …] [--spalten N]: Bilder zu einem Blatt zusammenstellen (Name darüber)."""
import sys, os
from PIL import Image, ImageDraw
a = sys.argv[1:]
sp = 3
if "--spalten" in a:
    i = a.index("--spalten"); sp = int(a[i + 1]); del a[i:i + 2]
ziel, bilder = a[0], [Image.open(p).convert("RGB") for p in a[1:]]
w = max(b.width for b in bilder); h = max(b.height for b in bilder) + 12
z = (len(bilder) + sp - 1) // sp
aus = Image.new("RGB", (w * min(sp, len(bilder)), h * z), (20, 20, 20))
d = ImageDraw.Draw(aus)
for i, b in enumerate(bilder):
    x, y = (i % sp) * w, (i // sp) * h
    d.text((x + 2, y), os.path.basename(a[1 + i])[:-4], fill=(255, 220, 120))
    aus.paste(b, (x, y + 12))
aus.save(ziel)
print(ziel, aus.size)
