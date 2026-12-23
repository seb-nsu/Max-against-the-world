#!/usr/bin/env python3
"""Prüfer an2: Ausschnitte einzelner Zellen stark vergrößert nebeneinander, nur lesen.
  python3 an2_kopf.py ZIEL.png SKALA FIGUR:ANIM:ZELLE:x0,y0,x1,y1 ...   (Zelle = Zellennummer wie im Blatt; Kasten in Zellkoordinaten,
                                                                          'kopf' = obere 70 Bildpunkte des Inhalts)
"""
import sys
from PIL import Image
import an2_blatt as b

def main(a):
    ziel, sk = a[0], int(a[1])
    teile = []
    for s in a[2:]:
        f, an, z, k = s.split(":")
        zz, folge, _ = b.zellen(f, an)
        im = dict(zz)[int(z)]
        bb = im.getbbox()
        if k == "kopf":
            # Kopf: oberste 70 Zeilen, waagerecht um den Schwerpunkt der obersten 30 Zeilen
            ob = im.crop((0, bb[1], im.width, bb[1] + 30)).getbbox()
            mx = (ob[0] + ob[2]) // 2
            kk = (max(0, mx - 45), max(0, bb[1] - 2), min(im.width, mx + 45), bb[1] + 70)
        else:
            kk = tuple(int(v) for v in k.split(","))
        ka = Image.new("RGBA", (kk[2] - kk[0], kk[3] - kk[1]), b.GRUEN)
        ka.alpha_composite(im.crop(kk))
        teile.append(ka.resize((ka.width * sk, ka.height * sk), Image.NEAREST))
    aus = Image.new("RGB", (sum(t.width + 2 for t in teile), max(t.height for t in teile)), (20, 20, 20))
    x = 0
    for t in teile:
        aus.paste(t, (x, 0)); x += t.width + 2
    aus.save(ziel); print(ziel, aus.size)

if __name__ == "__main__":
    main(sys.argv[1:])
