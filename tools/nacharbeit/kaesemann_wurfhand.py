"""Käsemann wirft (max_kaesemann, Bewegung „werfen“): im letzten Bild endete der ausgestreckte Wurfarm am Ärmel,
die Hand fehlte (Sebastian, 5. Dezember 2026). Die offene Hand aus Bild 2 wird ans Ärmelende von Bild 3 gesetzt.

Einmal nach tools/grafik_w4/kaesemann.py laufen lassen; ein zweiter Lauf tut nichts.
Aufruf: python3 tools/nacharbeit/kaesemann_wurfhand.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

G = Path(__file__).resolve().parents[2] / "game"
d = json.load(open(G / "daten/figuren/max_kaesemann.json", encoding="utf-8"))
W, H = d["bild"]
a = d["animationen"]["werfen"]
sp = d.get("spalten")
im = np.asarray(Image.open(G / "grafik/figuren/max_kaesemann.png").convert("RGBA")).copy()


def zelle(n):
    c = n % sp if sp else n
    r = n // sp if sp else 0
    return r * H, c * W


y1, x1 = zelle(a["von"] + 1)
y2, x2 = zelle(a["von"] + 2)
f1 = im[y1:y1 + H, x1:x1 + W]
f2 = im[y2:y2 + H, x2:x2 + W]
ys, xs = np.nonzero(f2[78:100, :, 3] > 0)
ende = xs.max()
if ende > 256:
    raise SystemExit("Hand ist schon da")
hand = f1[58:80, 257:282].copy()   # offene Hand in Bild 2 (rechts vom Ärmel)
zeilen = ys[xs >= ende - 1] + 78
hy = np.nonzero(hand[..., 3].any(1))[0]
dy = int((zeilen.min() + zeilen.max()) / 2) - (58 + int((hy.min() + hy.max()) / 2))
dx = ende - 1 - 257
for y, x in zip(*np.nonzero(hand[..., 3] > 0)):
    f2[58 + y + dy, 257 + x + dx] = hand[y, x]
im[y2:y2 + H, x2:x2 + W] = f2
Image.fromarray(im).save(G / "grafik/figuren/max_kaesemann.png")
print("Wurfhand gesetzt, Ärmelende", ende)
