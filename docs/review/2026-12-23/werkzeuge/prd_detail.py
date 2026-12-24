#!/usr/bin/env python3
"""Prüfer prd: Ausschnitte einzelner Bilder stark vergrößert nebeneinander (nur lesen).

  python3 prd_detail.py ZIEL.png SKALA REF:FIGUR:ANIM:BILD:x0,y0,x1,y1 [...]

REF = Nummer des PRs oder "main"; BILD = Nummer in der Folge (ab 0); Kasten in Zellenkoordinaten.
"""
import sys, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_vergleich as av

def main(a):
    ziel, skala = a[0], int(a[1])
    teile = []
    for s in a[2:]:
        ref, figur, anim, bild, kasten = s.split(":")
        k = tuple(int(v) for v in kasten.split(","))
        r = av.MAIN if ref == "main" else f"pr/{ref}"
        b = av.bilder(r, figur, anim)[0][int(bild)]
        g = Image.new("RGBA", b.size, (150, 60, 150, 255) if ref == "main" else (40, 110, 60, 255)); g.alpha_composite(b)
        g = g.crop(k).resize(((k[2] - k[0]) * skala, (k[3] - k[1]) * skala), Image.NEAREST).convert("RGB")
        teile.append((f"{ref} {anim} {bild}" if figur == "max" else f"{ref} {figur} {anim} {bild}", g))
    aus = Image.new("RGB", (sum(g.width + 3 for _, g in teile), max(g.height for _, g in teile) + 13), (20, 20, 20))
    z = ImageDraw.Draw(aus); x = 0
    for t, g in teile:
        aus.paste(g, (x, 12)); z.text((x + 2, 0), t, fill=(255, 220, 120)); x += g.width + 3
    aus.save(ziel); print(ziel, aus.size)

if __name__ == "__main__":
    main(sys.argv[1:])
