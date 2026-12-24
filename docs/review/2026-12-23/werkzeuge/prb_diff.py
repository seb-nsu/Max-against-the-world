#!/usr/bin/env python3
"""Prüfer prb: je Animation Bildzahl und Unterschied zwischen zwei Ständen (nur lesen).
  python3 prb_diff.py FIGUR REF_A REF_B [ANIM …]   (ohne ANIM: alle aus REF_B)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import anim_vergleich as av
from PIL import ImageChops
fig, ra, rb = sys.argv[1:4]
anims = sys.argv[4:] or sorted(av.daten(rb, fig)["animationen"])
for an in anims:
    a, msa, _ = av.bilder(ra, fig, an); b, msb, _ = av.bilder(rb, fig, an)
    if not a or not b:
        print(f"{an}: {ra} {len(a)} Bilder, {rb} {len(b)} Bilder"); continue
    za = len(set(x.tobytes() for x in a)); zb = len(set(x.tobytes() for x in b))
    txt = f"{an}: {ra} {len(a)} B/{za} Z {msa} ms | {rb} {len(b)} B/{zb} Z {msb} ms"
    if a[0].size == b[0].size:
        n = min(len(a), len(b)); ds = []; hull = None
        for i in range(n):
            d = ImageChops.difference(a[i], b[i]).convert("L").point(lambda v: 255 if v else 0)
            # auch Alpha-Unterschied
            da = ImageChops.difference(a[i].getchannel("A"), b[i].getchannel("A")).point(lambda v: 255 if v else 0)
            d = ImageChops.lighter(d, da); k = d.getbbox(); ds.append(sum(1 for v in d.getdata() if v))
            if k: hull = k if not hull else (min(hull[0], k[0]), min(hull[1], k[1]), max(hull[2], k[2]), max(hull[3], k[3]))
        txt += f" | Unterschied px je Bild (erste {n}): min {min(ds)}, max {max(ds)}, Hülle {hull}"
    else:
        txt += f" | Zelle {a[0].size} gegen {b[0].size}"
    print(txt)
