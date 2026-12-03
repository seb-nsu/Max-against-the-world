#!/usr/bin/env python3
"""Sonnenbrillen-Icon auf dunkelblauem Grund lesbar machen (AP-13, R5-W3-21): heller Rand um das Gestell,
kurzes Glanzlicht schräg oben links in jedem Glas. Einmal auf das alte Icon anwenden (Stand vor dem 03.12.).

Aufruf:  python3 tools/grafik_w3/sonnenbrille_rand.py <altes_icon.png> <ziel.png>
"""
import sys

import numpy as np
import scipy.ndimage as nd
from PIL import Image

RAND = (150, 165, 200, 255)
GLANZ = (200, 215, 240, 255)
GLAS = (38, 43, 68)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    a = np.array(Image.open(sys.argv[1]).convert("RGBA"))
    op = a[..., 3] > 0
    pad = np.pad(op, 1)
    innen = pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:]
    a[op & ~innen] = RAND
    lab, n = nd.label(np.all(a[..., :3] == GLAS, axis=-1))
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if len(ys) < 12:
            continue
        y0, x0 = ys.min() + 1, xs.min() + 2
        for k in range(3):
            if lab[y0 + k, x0 + 2 - k] == i:
                a[y0 + k, x0 + 2 - k] = GLANZ
    Image.fromarray(a).save(sys.argv[2])


if __name__ == "__main__":
    main()
