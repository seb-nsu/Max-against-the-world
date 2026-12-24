#!/usr/bin/env python3
"""Prüfer an3 (nur lesen): die verschiedenen Zellen einer Animation nebeneinander, frei wählbare Skala und
Hintergrundfarbe (für grüne Figuren), optional mit Standzelle vorn und Ausschnitt.

  python3 an3_zellen.py BLATT ANIMATION ZIEL.png [SKALA] [R,G,B] [x0,y0,x1,y1] [Zellen z. B. 0,2,3]
"""
import os, sys
from PIL import Image, ImageDraw
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import anim_vergleich as av  # noqa: E402

blatt, anim, ziel = sys.argv[1:4]
sk = int(sys.argv[4]) if len(sys.argv) > 4 else 2
farbe = tuple(int(v) for v in sys.argv[5].split(",")) + (255,) if len(sys.argv) > 5 else (52, 104, 64, 255)
aus = [int(v) for v in sys.argv[6].split(",")] if len(sys.argv) > 6 and sys.argv[6] != "-" else None
nur = [int(v) for v in sys.argv[7].split(",")] if len(sys.argv) > 7 else None
d = av.daten(av.MAIN, blatt); sheet = av.blatt(av.MAIN, blatt)
w, h = d["bild"]; sp = d.get("spalten") or max(1, sheet.width // w)
def zelle(n):
    x, y = (n % sp) * w, (n // sp) * h
    return sheet.crop((x, y, x + w, y + h))
a = d["animationen"][anim]
folge = a.get("folge") or list(range(a["bilder"]))
einzel = []
for i in folge:
    if i not in einzel:
        einzel.append(i)
if nur:
    einzel = [i for i in einzel if i in nur]
zz = [("S", zelle(d["animationen"]["idle"]["von"]))] + [(str(i), zelle(a["von"] + i)) for i in einzel]
if aus is None:
    kk = [z.getbbox() for _, z in zz if z.getbbox()]
    aus = [max(0, min(k[0] for k in kk) - 2), max(0, min(k[1] for k in kk) - 2), min(w, max(k[2] for k in kk) + 2), min(h, max(k[3] for k in kk) + 2)]
bw, bh = aus[2] - aus[0], aus[3] - aus[1]
bild = Image.new("RGBA", (len(zz) * (bw * sk + 4), bh * sk + 12), (20, 20, 20, 255))
dr = ImageDraw.Draw(bild)
for k, (name, z) in enumerate(zz):
    g = Image.new("RGBA", (bw, bh), farbe); g.alpha_composite(z.crop(aus))
    bild.paste(g.resize((bw * sk, bh * sk), Image.NEAREST), (k * (bw * sk + 4), 12))
    dr.text((k * (bw * sk + 4) + 2, 0), name, fill=(255, 220, 120, 255))
bild.convert("RGB").save(ziel)
print(ziel, bild.size, "Folge", " ".join(str(i) for i in folge))
