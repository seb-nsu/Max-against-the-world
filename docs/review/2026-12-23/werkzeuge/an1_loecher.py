#!/usr/bin/env python3
"""Prüfer an1: zählt je Zelle eingeschlossene durchsichtige Bildpunkte (Löcher in der Figur).
  python3 an1_loecher.py FIGUR anim1,anim2   (Stand origin/main, nur lesen)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import an1_blatt as ab
from PIL import Image, ImageDraw
fig = sys.argv[1]
for an in sys.argv[2].split(','):
    z, f, a = ab.zellen(fig, an)
    for i, im in z.items():
        al = im.getchannel('A').point(lambda v: 255 if v > 0 else 0)
        g = Image.new('L', (al.width + 2, al.height + 2), 0); g.paste(al, (1, 1))
        ImageDraw.floodfill(g, (0, 0), 128)
        n = sum(1 for v in g.tobytes() if v == 0)
        print(fig, an, 'Zelle', i, 'eingeschlossene Löcher:', n, 'px')
