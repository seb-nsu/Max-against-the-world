#!/usr/bin/env python3
"""Prüfer prd: Beleg für ein Urteil "schwach": GIF in Spieltempo (main links, PR rechts, auf die Figur beschnitten,
3-fach) und verkleinertes Prüfblatt (96 Farben).

  python3 prd_beleg.py NR BLATT ANIM

Die Zeiten stimmen je Seite (eigene ms je Fassung); nach dem Ende steht jede Seite auf ihrem letzten Bild,
am Schluss 600 ms Pause. Schleifen laufen bis zum Ende der längeren Seite weiter.
"""
import os
import sys

from PIL import Image, ImageDraw

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import anim_vergleich as av

ZIEL = os.path.join(HIER, "..", "belege", "prd")
GRUND = (60, 60, 70, 255)


def main(nr, blatt, anim):
    alt, ms_a, _ = av.bilder(av.MAIN, blatt, anim)
    neu, ms_n, a = av.bilder(f"pr/{nr}", blatt, anim)
    k = None
    for b in alt + neu:
        bb = b.getbbox()
        if bb:
            k = bb if k is None else (min(k[0], bb[0]), min(k[1], bb[1]), max(k[2], bb[2]), max(k[3], bb[3]))
    k = (max(0, k[0] - 4), max(0, k[1] - 4), min(neu[0].width, k[2] + 4), neu[0].height)
    w, h = k[2] - k[0], k[3] - k[1]
    skala = 3 if w * 2 * 3 <= 1000 else 2
    dauer_a, dauer_n = len(alt) * ms_a, len(neu) * ms_n
    ende = max(dauer_a, dauer_n)
    zeiten = sorted({t for t in list(range(0, dauer_a, ms_a or 1)) + list(range(0, dauer_n, ms_n)) if t < ende} | {0})
    frames, dauern = [], []
    for n, t in enumerate(zeiten):
        bild = Image.new("RGBA", ((2 * w + 6) * skala, h * skala + 12), GRUND)
        for seite, (bs, ms) in enumerate(((alt, ms_a), (neu, ms_n))):
            if not bs:
                continue
            i = (t // ms) % len(bs) if a.get("schleife") else min(len(bs) - 1, t // ms)
            z = Image.new("RGBA", bs[i].size, GRUND)
            z.alpha_composite(bs[i])
            bild.paste(z.crop(k).resize((w * skala, h * skala), Image.NEAREST), (seite * (w + 6) * skala, 12))
        d = ImageDraw.Draw(bild)
        d.text((2, 0), "main", fill=(255, 220, 120))
        d.text(((w + 6) * skala + 2, 0), f"PR {nr}", fill=(255, 220, 120))
        frames.append(bild.convert("RGB"))
        dauern.append((zeiten[n + 1] if n + 1 < len(zeiten) else ende) - t)
    dauern[-1] += 600
    # gemeinsame Palette, damit nichts flackert
    probe = Image.new("RGB", (frames[0].width, frames[0].height * min(4, len(frames))))
    for n, f in enumerate(frames[:: max(1, len(frames) // 4)][:4]):
        probe.paste(f, (0, n * f.height))
    pal = probe.quantize(64)
    fr = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    gif = os.path.join(ZIEL, f"{blatt}__{anim}_pr{nr}.gif")
    fr[0].save(gif, save_all=True, append_images=fr[1:], duration=dauern, loop=0, optimize=False, disposal=1)
    print(gif, os.path.getsize(gif) // 1024, "KB", fr[0].size, len(fr), "Bilder", sum(dauern), "ms; main", dauer_a, "ms, PR", dauer_n, "ms")
    quelle = f"/home/user/pr-pruef/{nr}/{blatt}__{anim}.png"
    if os.path.exists(quelle):
        b = Image.open(quelle).convert("RGB")
        if b.width > 1100:
            b = b.resize((1100, b.height * 1100 // b.width), Image.LANCZOS)
        png = os.path.join(ZIEL, f"{blatt}__{anim}_pr{nr}_blatt.png")
        b.quantize(96).save(png, optimize=True)
        print(png, os.path.getsize(png) // 1024, "KB")


if __name__ == "__main__":
    main(*sys.argv[1:4])
