#!/usr/bin/env python3
"""Prüfer an3 (nur lesen): wie viel ändert sich beim Reden? Je Zelle von talk (oder der genannten Animation)
die Zahl der Bildpunkte, die sich gegen die erste Zelle der Folge ändern, einmal roh und einmal nach
Ausgleich eines senkrechten Versatzes von bis zu 2 px (Atemhub), dazu der Rahmen der Reständerung.

  python3 an3_mund.py BLATT [ANIMATION ...]
"""
import os, sys
from PIL import ImageChops
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import anim_vergleich as av  # noqa: E402

blatt = sys.argv[1]
anims = sys.argv[2:] or ["talk"]
d = av.daten(av.MAIN, blatt); sheet = av.blatt(av.MAIN, blatt)
w, h = d["bild"]; sp = d.get("spalten") or max(1, sheet.width // w)
def zelle(n):
    x, y = (n % sp) * w, (n // sp) * h
    return sheet.crop((x, y, x + w, y + h))
def anders(a, b):
    df = ImageChops.difference(a, b).convert("RGBA")
    px = df.load(); n = 0
    for y in range(df.height):
        for x in range(df.width):
            if px[x, y] != (0, 0, 0, 0):
                n += 1
    return n, df.getbbox()
for an in anims:
    a = d["animationen"][an]
    folge = a.get("folge") or list(range(a["bilder"]))
    erst = zelle(a["von"] + folge[0])
    aus = []
    for i in sorted(set(folge)):
        z = zelle(a["von"] + i)
        roh, _ = anders(z, erst)
        best = (roh, None, 0)
        for dy in (-2, -1, 1, 2):
            # nur die obere Hälfte verschieben reicht nicht: ganzen Versatz probieren
            v = ImageChops.offset(z, 0, dy)
            n, bb = anders(v, erst)
            if n < best[0]:
                best = (n, bb, dy)
        if best[2] == 0:
            _, bb = anders(z, erst); best = (roh, bb, 0)
        aus.append(f"{i}: roh {roh}, Rest {best[0]} bei Versatz {best[2]} in {best[1]}")
    print(f"{blatt}/{an} ({len(folge)} Bilder, erste Zelle {folge[0]}): " + " | ".join(aus))
