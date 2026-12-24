#!/usr/bin/env python3
"""Prüfer prd: Wie stark weicht der Pulli (Rückenseite und Saum, x 165..200, y 70..150 der Zelle) je Zelle vom Stand ab?
  python3 prd_pulli.py NR [FIGUR]
Je Animation: Zahl der Zellen, davon mit Abweichung, größte und mittlere Zahl abweichender Bildpunkte, Anteil der Bilder der Folge.
"""
import sys, os
from PIL import ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_vergleich as av
import prd_zoom as pz
nr = sys.argv[1]; figur = sys.argv[2] if len(sys.argv) > 2 else "max"
K = (165, 70, 200, 150)
stand = av.bilder(av.MAIN, figur, "idle")[0][0].crop(K)
for art, anim, _ in av.geaendert_liste(f"pr/{nr}").get(figur, []):
    bs = av.bilder(f"pr/{nr}", figur, anim)[0]
    if not bs: continue
    werte, bilder_ab = [], 0
    for i, b, n in pz.einzeln(bs):
        d = ImageChops.difference(stand, b.crop(K))
        z = sum(1 for p in d.get_flattened_data() if p != (0, 0, 0, 0))
        werte.append(z)
        if z > 40: bilder_ab += n
    ab = [w for w in werte if w > 40]
    print(f"{anim}: {len(werte)} Zellen, {len(ab)} mit anderem Pulli, größte Abweichung {max(werte)} von {35*80} Punkten, Mittel {sum(ab)//max(1,len(ab))}, {bilder_ab} von {len(bs)} Bildern")
