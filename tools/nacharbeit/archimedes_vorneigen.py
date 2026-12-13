"""Archimedes im Handtuch, heureka-Lauf (Prüffund 1012): Stand für das Lauf-Rig mit vorgeneigtem Oberkörper.

Der heureka-Lauf nahm den gebeugten Zeichner-Stand; darüber blieb der Oberkörper wie beim Hantieren im Stand.
Hier wird alles oberhalb der Handtuchkante (Zeile 131, wie rumpf_bis im Rig) um die Kante gedreht (6 Grad nach
vorn), auf die Farben des Stands gerundet; die Beine bleiben. Das Bild wird rechts 16 px breiter, damit der Zirkel
nicht abgeschnitten wird.

Aufruf: python3 tools/nacharbeit/archimedes_vorneigen.py  ->  tools/lauf_rig/figuren/archimedes_handtuch/stand_lauf.png
"""
from pathlib import Path

import numpy as np
from scipy import ndimage
from PIL import Image

ORDNER = Path(__file__).resolve().parents[1] / "lauf_rig" / "figuren" / "archimedes_handtuch"
KANTE, DREHPUNKT_X, GRAD, RECHTS = 131, 61, -6, 16


def main():
    a = np.asarray(Image.open(ORDNER / "stand.png").convert("RGBA"))
    h, w = a.shape[:2]
    a = np.concatenate([a, np.zeros((h, RECHTS, 4), np.uint8)], 1)
    pal = np.unique(a[..., :3][a[..., 3] > 0].reshape(-1, 3), axis=0).astype(int)
    oben = a.copy()
    oben[KANTE + 1:] = 0
    z = 8
    gross = Image.fromarray(oben).resize((oben.shape[1] * z, h * z), Image.NEAREST)
    gross = np.asarray(gross.rotate(GRAD, resample=Image.NEAREST, center=(DREHPUNKT_X * z, KANTE * z)))
    r = gross[z // 2::z, z // 2::z].copy()
    m = r[..., 3] > 127
    c = r[..., :3][m].astype(int)
    r[..., :3][m] = pal[((c[:, None, :] - pal[None]) ** 2).sum(-1).argmin(1)]
    r[..., 3] = np.where(m, 255, 0)
    unten = a.copy()
    unten[:KANTE + 1] = 0
    out = Image.fromarray(unten)
    out.alpha_composite(Image.fromarray(r))
    o = np.asarray(out).copy()                      # einzelne Streupixel der Drehung weg
    lab, n = ndimage.label(o[..., 3] > 0, np.ones((3, 3), bool))
    for i, g in enumerate(ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1)), 1):
        if g < 6:
            o[lab == i] = 0
    out = Image.fromarray(o)
    out.save(ORDNER / "stand_lauf.png", optimize=True)
    print(ORDNER / "stand_lauf.png", out.size)


if __name__ == "__main__":
    main()
