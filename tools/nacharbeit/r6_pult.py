#!/usr/bin/env python3
"""Pult des Glücksrads als Vordergrund (Review 23.12.2026, R6-W4-118): Gerd steht dahinter statt darin.

Schneidet das gemalte Pult mit seiner Kontur aus dem Hintergrund (Umriss von Hand abgesteckt, die Glitzerpunkte
außerhalb der Kontur bleiben im Hintergrund). Layout: gluecksrad, vordergrund: pult.

Aufruf: python3 tools/nacharbeit/r6_pult.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

SPIEL = Path(__file__).resolve().parents[2] / "game"
RECHT = (328, 194, 416, 302)
UMRISS = [
    [(361, 197), (364, 195), (378, 195), (380, 197), (380, 200), (382, 202), (382, 205), (359, 205), (359, 202), (361, 200)],
    [(328, 208), (337, 199), (402, 199), (414, 207), (414, 220), (328, 220)],
    [(335, 219), (406, 219), (403, 301), (340, 301), (337, 270)],
]

bild = Image.open(SPIEL / "grafik/hintergruende/w4_bg_gluecksrad_v01.png").convert("RGBA")
maske = Image.new("L", bild.size, 0)
stift = ImageDraw.Draw(maske)
for teil in UMRISS:
    stift.polygon(teil, fill=255)
bild.putalpha(maske)
bild.crop(RECHT).save(SPIEL / "grafik/hintergruende/ebenen/gluecksrad_pult.png")
print("gluecksrad_pult.png", RECHT)
