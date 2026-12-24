"""Glücksrad (Raum gluecksrad): Scheibe und Zeiger aus dem Hintergrund schneiden, damit sich das Rad drehen kann.

Sebastian 24.12.2026 („sollte sich das rad dann nicht drehen?“): Gerd reißt das Rad an (rad_drehen), welt_4.gd
(_gerd_ans_rad) dreht dann die Scheibe. Die Scheibe ist der innere Kreis (Radius 57 um die Nabe 172,5/196) mit den
Feldern ohne die Nabe; Goldrand und Schattenring bleiben im Hintergrund stehen. Die Zeigerspitze ragt in den Kreis: Ihre Pixel
werden in der Scheibe mit dem Feldgelb gefüllt und liegen als eigenes Bild (Zeiger) obenauf.
Ausgabe: game/grafik/props/w4_gluecksrad_scheibe.png (115 × 115, Mitte = Nabe) und w4_gluecksrad_zeiger.png (gleich
groß, nur die Spitze). Aufruf: python3 tools/nacharbeit/gluecksrad_scheibe.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
HINTERGRUND = R / "game/grafik/hintergruende/w4_bg_gluecksrad_v01.png"
ZIEL = R / "game/grafik/props"
MITTE = (172.5, 196.0)
RADIUS = 57.0
NABE = 9.5   # die Nabe bleibt im Hintergrund stehen (ihr Glanzlicht soll nicht mitlaufen)
GROESSE = 115
FELD_GELB = (245, 183, 78)
ZEIGER = (slice(139, 144), slice(169, 177))   # Zeilen, Spalten der Spitze im Hintergrund


def main():
    bg = np.asarray(Image.open(HINTERGRUND).convert("RGBA"))
    x0 = int(MITTE[0] - GROESSE / 2 + 0.5)
    y0 = int(MITTE[1] - GROESSE / 2 + 0.5)
    teil = bg[y0:y0 + GROESSE, x0:x0 + GROESSE].copy()
    yy, xx = np.mgrid[0:GROESSE, 0:GROESSE]
    mx, my = MITTE[0] - x0 - 0.5, MITTE[1] - y0 - 0.5
    abstand = np.hypot(xx - mx, yy - my)
    kreis = (abstand <= RADIUS) & (abstand > NABE)
    zeiger = np.zeros(kreis.shape, bool)
    zy, zx = ZEIGER
    feld = (teil[..., :3] == FELD_GELB).all(-1)
    zeiger[zy.start - y0:zy.stop - y0, zx.start - x0:zx.stop - x0] = True
    zeiger &= ~feld & kreis
    scheibe = teil.copy()
    scheibe[~kreis] = 0
    scheibe[zeiger] = (*FELD_GELB, 255)
    spitze = np.zeros_like(teil)
    spitze[zeiger] = teil[zeiger]
    ZIEL.mkdir(parents=True, exist_ok=True)
    Image.fromarray(scheibe).save(ZIEL / "w4_gluecksrad_scheibe.png")
    Image.fromarray(spitze).save(ZIEL / "w4_gluecksrad_zeiger.png")
    print("Scheibe", (x0, y0), "Zeigerpixel", int(zeiger.sum()))


if __name__ == "__main__":
    main()
