#!/usr/bin/env python3
"""Prüfer prc: verschiedene Zellen einer Animation vergrößert auf Grün (nur lesen).

  python3 prc_zoom.py REF FIGUR ANIM ZIEL.png [skala] [y0 y1] [x0 x1] [--main] [--breite N] [--jede N]

Zeigt jede verschiedene Zelle der Folge einmal (Beschriftung = erstes Bild der Folge, in dem sie vorkommt),
y0/y1 und x0/x1 als Anteil der Zelle (0..1) schneiden einen Streifen aus. --main nimmt den Stand auf main.
"""
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import anim_vergleich as av


def main(a):
    main_ref = "--main" in a
    a = [x for x in a if x != "--main"]
    breite = 1560
    if "--breite" in a:
        i = a.index("--breite")
        breite = int(a[i + 1])
        del a[i:i + 2]
    grund = (40, 110, 60, 255)
    if "--lila" in a:
        a.remove("--lila")
        grund = (150, 60, 150, 255)
    jede = 1
    if "--jede" in a:
        i = a.index("--jede")
        jede = int(a[i + 1])
        del a[i:i + 2]
    ref, figur, anim, ziel = a[:4]
    skala = int(a[4]) if len(a) > 4 else 3
    y0, y1 = (float(a[5]), float(a[6])) if len(a) > 6 else (0.0, 1.0)
    x0, x1 = (float(a[7]), float(a[8])) if len(a) > 8 else (0.0, 1.0)
    bs, ms, an = av.bilder(av.MAIN if main_ref else ref, figur, anim)
    if not bs:
        print("nichts gefunden")
        return 1
    gesehen, wahl = set(), []
    for i, b in enumerate(bs):
        k = b.tobytes()
        if k in gesehen:
            continue
        gesehen.add(k)
        wahl.append((i, b))
    wahl = wahl[::jede]
    w, h = bs[0].size
    kasten = (int(w * x0), int(h * y0), int(w * x1), int(h * y1))
    zw, zh = (kasten[2] - kasten[0]) * skala, (kasten[3] - kasten[1]) * skala
    je = max(1, breite // (zw + 2))
    reihen = (len(wahl) + je - 1) // je
    aus = Image.new("RGB", (min(len(wahl), je) * (zw + 2), reihen * (zh + 12)), (20, 20, 20))
    z = ImageDraw.Draw(aus)
    for n, (i, b) in enumerate(wahl):
        g = Image.new("RGBA", b.size, grund)
        g.alpha_composite(b)
        g = g.crop(kasten).resize((zw, zh), Image.NEAREST).convert("RGB")
        x, y = (n % je) * (zw + 2), (n // je) * (zh + 12)
        aus.paste(g, (x, y + 12))
        z.text((x + 2, y), str(i), fill=(255, 220, 120))
    aus.save(ziel)
    print(ziel, aus.size, len(wahl), "verschiedene Zellen von", len(bs), "Bildern,", ms, "ms; Folge-Index:", [i for i, _ in wahl])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)
