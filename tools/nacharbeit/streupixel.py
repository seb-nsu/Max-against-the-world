"""Lose Einzelpixel in einer Bewegung entfernen (Animationsprüfung 10. Dezember 2026: Pixel und Minka `walk`).

Entfernt in jedem Bild der Bewegung Pixelinseln aus höchstens GROESSE Pixeln, die nirgends (auch nicht schräg)
an die Figur stoßen. Absichtliche kleine Teile (Niesen, Dampf) liegen in anderen Bewegungen; darum nur für
genannte Bewegungen. Wiederholbar.

Aufruf: python3 tools/nacharbeit/streupixel.py FIGUR BEWEGUNG [FIGUR BEWEGUNG …]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

SPIEL = Path(__file__).resolve().parents[2] / "game"
GROESSE = 4


def saeubern(fid, anim):
    d = json.loads((SPIEL / "daten" / "figuren" / f"{fid}.json").read_text(encoding="utf-8"))
    w, h = d["bild"]
    pfad = SPIEL / "grafik" / "figuren" / f"{fid}.png"
    im = np.array(Image.open(pfad).convert("RGBA"))
    spalten = d.get("spalten", im.shape[1] // w)
    a = d["animationen"][anim]
    weg = 0
    for i in range(a["von"], a["von"] + a["bilder"]):
        ys, xs = slice((i // spalten) * h, (i // spalten) * h + h), slice((i % spalten) * w, (i % spalten) * w + w)
        c = im[ys, xs]
        lab, k = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3)))
        if k < 2:
            continue
        groesse = ndimage.sum(np.ones_like(lab), lab, range(1, k + 1))
        for nr, g in enumerate(groesse, start=1):
            if g <= GROESSE:
                c[lab == nr] = 0
                weg += int(g)
        im[ys, xs] = c
    Image.fromarray(im).save(pfad)
    return f"{fid} {anim}: {weg} lose Pixel entfernt"


def main():
    args = sys.argv[1:]
    if not args or len(args) % 2:
        print(__doc__)
        return 1
    for fid, anim in zip(args[::2], args[1::2]):
        print(saeubern(fid, anim))
    return 0


if __name__ == "__main__":
    sys.exit(main())
