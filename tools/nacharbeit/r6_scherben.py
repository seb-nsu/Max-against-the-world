"""Review 23.12., R6-W4-117: Die Scherben der Keksdose lagen am Kühlschrank, der Vater steht aber 265 Pixel weiter
rechts an der Theke. Der gemalte Haufen wird aus den Scherben-Bildern der Sitcom-Küche herausgelöst (Unterschied
zum Bild ohne Scherben) und beim Vater wieder eingesetzt, etwas weiter vorn, damit er vor der Theke auf dem Boden
liegt. Wiederholbar: Liegt er schon dort, ändert sich nichts.

Aufruf:  python3 tools/nacharbeit/r6_scherben.py"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ORDNER = Path(__file__).resolve().parents[2] / "game" / "grafik" / "hintergruende"
PAARE = [("w4_bg_sitcom_kueche_v01.png", "w4_bg_sitcom_kueche_scherben_v01.png"),
         ("w4_bg_sitcom_kueche_tuer_weg_v01.png", "w4_bg_sitcom_kueche_scherben_tuer_weg_v01.png")]
VERSATZ_X = 265
VERSATZ_Y = 8
BODEN_OBEN, BODEN_UNTEN = 298, 322   # Boden vor der Theke
# Unterschiede, die keine Scherben sind: Kühlschranksockel, Rollbrett, Theke, Reste der Fußleiste (x0, y0, x1, y1)
KEINE_SCHERBEN = [(392, 262, 468, 288), (488, 240, 530, 300), (524, 290, 575, 299),
                 (318, 270, 325, 277), (366, 270, 390, 277), (480, 270, 490, 277)]
ALTER_RAND = 500   # links davon beginnt der Haufen nur in der alten Fassung


def boden_farbe(bild):
    """Häufigste Farbe des Bodens links neben dem Haufen."""
    farben, n = np.unique(bild[300:320, 180:255].reshape(-1, 3), axis=0, return_counts=True)
    return farben[n.argmax()].astype(int)


def main():
    for ohne, mit in PAARE:
        grund = np.asarray(Image.open(ORDNER / ohne).convert("RGB"))
        bild = np.asarray(Image.open(ORDNER / mit).convert("RGB"))
        ys, xs = np.nonzero((grund != bild).any(2))
        if xs.min() >= ALTER_RAND:
            print("schon versetzt:", mit)
            continue
        neu = grund.copy()
        maske = (grund != bild).any(2)
        for x0, y0, x1, y1 in KEINE_SCHERBEN:
            maske[y0:y1, x0:x1] = False
        # Bodenschatten außen an den Scherben, damit sie nicht auf die Theke mitkommen; was in einer Scherbe
        # liegt (Umriss ringsum), bleibt
        hell = (np.abs(bild.astype(int) - boden_farbe(bild)).max(2) < 48) | ~maske
        frei, _ = ndimage.label(hell)
        schatten = frei == frei[250, 250]
        maske = ndimage.binary_fill_holes(maske)
        teile, _ = ndimage.label(maske, np.ones((3, 3)))
        for nr, (sy, _sx) in enumerate(ndimage.find_objects(teile), 1):
            teil = teile == nr
            if teil.sum() < 4:
                continue
            dy = min(VERSATZ_Y, BODEN_UNTEN - sy.stop + 1)
            ys, xs = np.nonzero(teil)
            gut = ~(schatten[ys, xs] & (ys + dy < BODEN_OBEN))
            neu[ys[gut] + dy, xs[gut] + VERSATZ_X] = bild[ys[gut], xs[gut]]
        Image.fromarray(neu).save(ORDNER / mit)
        print("geschrieben:", mit)


if __name__ == "__main__":
    main()
