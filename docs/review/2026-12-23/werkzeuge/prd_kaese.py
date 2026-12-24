#!/usr/bin/env python3
"""Prüfer prd: Käsemann-Fassung gegen Max je Animation (nur lesen).

  python3 prd_kaese.py NR ZIEL.png ANIM [ANIM ...] [--je N] [--skala N]

Je Animation eine Zeile: bis zu N gleichmäßig gewählte verschiedene Zellen von max_kaesemann, ganze Figur.
Zahlen: Zellen, in denen max_kaesemann und max gleich sind (Brille und Umhang fehlen), Kasten der Unterschiede,
Bildpunkte, in denen Käsemann außerhalb von Brille (gelb) und Umhang (weiß/hellgrau) von Max abweicht.
"""
import sys, os
from PIL import Image, ImageChops, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_vergleich as av
import prd_zoom as pz

def main(a):
    je = pz.opt(a, "--je", 9, int); skala = pz.opt(a, "--skala", 2, int)
    nr, ziel, anims = a[0], a[1], a[2:]
    ref = f"pr/{nr}"
    reihen = []
    for anim in anims:
        kb, ms, _ = av.bilder(ref, "max_kaesemann", anim)
        mb, ms2, _ = av.bilder(ref, "max", anim)
        wahl = pz.einzeln(kb)
        gleich, fremd, kasten = [], 0, None
        if len(kb) != len(mb) or ms != ms2:
            print(anim, "FOLGE VERSCHIEDEN: käsemann", len(kb), ms, "max", len(mb), ms2)
        else:
            for i, b, n in wahl:
                m = mb[i]
                d = ImageChops.difference(b, m).getbbox()
                if d is None:
                    gleich.append(i); continue
                kasten = d if kasten is None else (min(kasten[0], d[0]), min(kasten[1], d[1]), max(kasten[2], d[2]), max(kasten[3], d[3]))
                pb, pm = b.load(), m.load()
                for y in range(d[1], d[3]):
                    for x in range(d[0], d[2]):
                        p = pb[x, y]
                        if p != pm[x, y]:
                            r, g, bl, al = p
                            gelb = r > 180 and g > 140 and bl < 140
                            hell = r > 170 and g > 170 and bl > 180
                            dunkel = al == 255 and r < 60 and g < 60 and bl < 80  # Kontur
                            if not (gelb or hell or dunkel):
                                fremd += 1
        print(f"{anim}: {len(wahl)} Zellen, gleich wie Max (ohne Brille/Umhang): {gleich or 'keine'}, Kasten der Unterschiede {kasten}, sonstige abweichende Punkte {fremd}")
        k = None
        for _, b, _ in wahl:
            bb = b.getbbox()
            k = bb if k is None else (min(k[0], bb[0]), min(k[1], bb[1]), max(k[2], bb[2]), max(k[3], bb[3]))
        schritt = max(1, -(-len(wahl) // je))
        zeig = wahl[::schritt]
        w, h = (k[2] - k[0]) * skala, (k[3] - k[1]) * skala
        r = Image.new("RGB", (pz.BREITE, h + 13), (20, 20, 20))
        z = ImageDraw.Draw(r)
        z.text((2, 0), f"{anim}: " + " ".join(str(i) for i, _, _ in zeig), fill=(255, 220, 120))
        for n, (i, b, _) in enumerate(zeig):
            g = Image.new("RGBA", b.size, pz.GRUEN); g.alpha_composite(b)
            r.paste(g.crop(k).resize((w, h), Image.NEAREST).convert("RGB"), (n * (w + 3), 12))
        reihen.append(r)
    aus = Image.new("RGB", (pz.BREITE, sum(r.height + 4 for r in reihen)), (20, 20, 20))
    y = 0
    for r in reihen:
        aus.paste(r, (0, y)); y += r.height + 4
    aus.save(ziel); print(ziel, aus.size)

if __name__ == "__main__":
    main(sys.argv[1:])
