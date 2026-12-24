#!/usr/bin/env python3
"""Prüfer prb: Beleg für eine schwache Animation: GIF (main links, PR rechts) und verkleinertes Prüfblatt.
  python3 prb_beleg.py NR FIGUR ANIM"""
import sys, os, subprocess
from PIL import Image
nr, fig, anim = sys.argv[1:4]
hier = os.path.dirname(os.path.abspath(__file__))
ziel = os.path.join(hier, "..", "belege", "prb"); os.makedirs(ziel, exist_ok=True)
g = os.path.join(ziel, f"{fig}__{anim}_pr{nr}.gif")
subprocess.run([sys.executable, os.path.join(hier, "anim_vergleich.py"), "gif", f"pr/{nr}", fig, anim, g], check=True, capture_output=True)
if os.path.getsize(g) > 400_000:
    im = Image.open(g); bilder = []; dauer = []
    try:
        while True:
            b = im.convert("RGB"); bilder.append(b.resize((b.width * 2 // 3, b.height * 2 // 3), Image.NEAREST).quantize(48)); dauer.append(im.info.get("duration", 100)); im.seek(im.tell() + 1)
    except EOFError:
        pass
    bilder[0].save(g, save_all=True, append_images=bilder[1:], duration=dauer, loop=0, optimize=True)
b = Image.open(f"/home/user/pr-pruef/{nr}/{fig}__{anim}.png").convert("RGB")
f = min(1.0, 1300 / b.width)
b = b.resize((int(b.width * f), int(b.height * f)), Image.LANCZOS).quantize(96)
p = os.path.join(ziel, f"{fig}__{anim}_pr{nr}_blatt.png"); b.save(p, optimize=True)
print(os.path.getsize(g) // 1024, "kB GIF,", os.path.getsize(p) // 1024, "kB Blatt")
