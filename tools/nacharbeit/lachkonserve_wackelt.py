"""Lachkonserven-Maschine wackelt, wenn das Publikum lacht (W4-B19, 4. Dezember 2026).

Die Maschine ist im Hintergrund der Sitcom-Küche nicht gemalt; sie steht seit dem 4.12. als Prop aus dem Deko-Bogen
W4-G10 im Raum (tools/ambiente.yaml, W4-G10-lachkonserve). Hier entstehen aus diesem Prop sechs Bilder: der rote
Knopf geht herunter, die Maschine ruckelt hin und her, dann steht sie wieder. Das Spiel zeigt sie einmal bei
W4_SIT_MAX_0030 (CQEffekte.BILDER) über dem Prop.

Aufruf: python3 tools/nacharbeit/lachkonserve_wackelt.py (nach tools/ambiente.py W4-G10-lachkonserve)
"""
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
a = np.asarray(Image.open(R / "game/grafik/ambiente/w4_lachkonserve.png").convert("RGBA"))
h, w = a.shape[:2]
rot = (a[..., 0] > 150) & (a[..., 1] < 90) & (a[..., 3] > 0)   # der rote Knopf
ys, _ = np.nonzero(rot)
knopf_unten = ys.max() + 1 if len(ys) else 0


def bild(dx, dy, gedrueckt):
    b = a.copy()
    if gedrueckt and len(ys):
        k = b[:knopf_unten].copy()
        b[:knopf_unten] = 0
        b[1:knopf_unten + 1][k[:knopf_unten][..., 3] > 0] = k[k[..., 3] > 0]
    o = np.zeros((h + 6, w + 4, 4), np.uint8)   # gerade Höhe, damit die Mitte auf ganzen Pixeln liegt
    o[2 + dy:2 + dy + h, 2 + dx:2 + dx + w] = b
    return o


folge = [(0, 0, True), (-1, 0, True), (1, 0, True), (-1, 0, True), (1, 0, False), (0, 0, False)]
streifen = Image.new("RGBA", ((w + 4) * len(folge), h + 6))
for i, (dx, dy, g) in enumerate(folge):
    streifen.paste(Image.fromarray(bild(dx, dy, g)), (i * (w + 4), 0))
streifen.save(R / "game/grafik/ambiente/w4_lachkonserve_wackelt.png")
print(w + 4, h + 6)
