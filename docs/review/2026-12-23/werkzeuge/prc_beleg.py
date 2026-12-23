#!/usr/bin/env python3
"""Prüfer prc: Beleg für ein Urteil "schwach": GIF in Spieltempo (main links, PR rechts) und verkleinertes Prüfblatt.

  python3 prc_beleg.py NR BLATT ANIM
"""
import os
import subprocess
import sys

from PIL import Image, ImageSequence

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "..", "belege", "prc")


def main(nr, blatt, anim):
    gif = os.path.join(ZIEL, f"{blatt}__{anim}_pr{nr}.gif")
    subprocess.run([sys.executable, os.path.join(HIER, "anim_vergleich.py"), "gif", f"pr/{nr}", blatt, anim, gif], check=True)
    faktor = 1.0
    while os.path.getsize(gif) > 400_000 and faktor > 0.3:
        faktor *= 0.75
        im = Image.open(gif)
        dauer = im.info.get("duration", 100)
        fr = [f.convert("RGB").resize((max(1, int(im.width * 0.75)), max(1, int(im.height * 0.75))), Image.NEAREST)
              .convert("P", palette=Image.ADAPTIVE, colors=48) for f in ImageSequence.Iterator(im)]
        fr[0].save(gif, save_all=True, append_images=fr[1:], duration=dauer, loop=0, optimize=True)
    quelle = f"/home/user/pr-pruef/{nr}/{blatt}__{anim}.png"
    if os.path.exists(quelle):
        b = Image.open(quelle).convert("RGB")
        if b.width > 1300:
            b = b.resize((1300, b.height * 1300 // b.width), Image.LANCZOS)
        b = b.quantize(96)
        png = os.path.join(ZIEL, f"{blatt}__{anim}_pr{nr}_blatt.png")
        b.save(png, optimize=True)
        print(png, os.path.getsize(png) // 1024, "KB")
    print(gif, os.path.getsize(gif) // 1024, "KB")


if __name__ == "__main__":
    main(*sys.argv[1:4])
