#!/usr/bin/env python3
"""Prüfer an2: je Käsemann-Animation die Zellen gegen die gleichnamige Max-Animation, nur lesen.
Zählt Bildpunkte, die sich unterscheiden und im Käsemann-Bild weder Umhang (weiß bis hellblau) noch Maske (gelb bis ocker) sind
(= Unterschied am Körper), und Bildpunkte, die bei Max Figur waren und beim Käsemann durchsichtig sind (= Körper fehlt).
  python3 an2_koerper.py [ANIM ...]
"""
import sys
import an2_blatt as b

def klasse(p):
    r, g, bl, a = p
    if a < 9: return "leer"
    if r > 180 and g > 185 and bl > 200 and abs(r - g) < 30: return "umhang"
    if r > 170 and g > 120 and bl < 120 and r - bl > 90: return "maske"
    return "sonst"

def main(a):
    d = b.av.daten(b.av.MAIN, "max_kaesemann")
    dm = b.av.daten(b.av.MAIN, "max")
    for an in (a or sorted(d["animationen"])):
        if an not in dm["animationen"]:
            print(f"{an:22s} nur beim Käsemann"); continue
        zk, fk, _ = b.zellen("max_kaesemann", an); zm, fm, _ = b.zellen("max", an)
        if fk != fm: print(f"{an:22s} FOLGE VERSCHIEDEN {fk} / {fm}")
        m = dict(zm); aus = []
        for z, im in zk:
            if z not in m: aus.append(f"{z}:?"); continue
            pk, pm = im.convert("RGBA").getdata(), m[z].convert("RGBA").getdata()
            rest = fehlt = 0
            for x, y in zip(pk, pm):
                if x == y: continue
                k = klasse(x)
                if k == "sonst": rest += 1
                elif k == "leer" and y[3] > 8: fehlt += 1
            if rest or fehlt: aus.append(f"{z}:{rest}/{fehlt}")
        print(f"{an:22s} Zellen {len(zk):2d}  Körper anders/fehlt: {' '.join(aus) or 'keine'}")

if __name__ == "__main__":
    main(sys.argv[1:])
