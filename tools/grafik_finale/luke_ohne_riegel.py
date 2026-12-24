#!/usr/bin/env python3
"""Bodenluke ohne Riegel für die Finale-Hintergründe (Review 23.12.2026, R6-FI-21).

In beiden Finale-Bildern des Dachbodens ist der eiserne Riegel fest gemalt. Er soll aber erst mit der Erzählzeile
FI_DACH_NAR_0240 zufahren und mit FI_AUFL_NAR_0010 zurückfahren. Darum gibt es je Bild ein Deckbild: der Lukendeckel
aus dem Dachboden-Grundbild (v03), farblich an das Finale-Licht angepasst (lineare Anpassung an den Stellen rund um
den Riegel, danach auf die Farben des Zielbilds gerundet). Eingebaut als Effekt in tools/layout/prolog.yaml.

Aufruf: python3 tools/grafik_finale/luke_ohne_riegel.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SPIEL = Path(__file__).resolve().parents[2] / "game/grafik"
GRUND = SPIEL / "hintergruende/w0_bg_dachboden_v03.png"
FASSUNGEN = {"w0_bg_dachboden_finale_v01.png": "finale_luke_frei.png", "w0_bg_dachboden_finale2_v01.png": "finale_luke_frei_2.png"}
KASTEN = (430, 268, 560, 335)
# Umriss von Riegel und Lampe, vierfach vergrößert ab (425, 265) abgelesen
UMRISS = [(63, 130), (100, 82), (75, 68), (165, 52), (200, 52), (225, 72), (285, 95), (278, 25), (330, 24), (362, 45),
          (365, 95), (475, 95), (532, 135), (528, 165), (325, 170), (375, 225), (372, 265), (312, 262), (285, 225),
          (250, 175), (170, 175), (168, 215), (100, 212), (63, 145)]


def merkmale(bild, maske, xx, yy):
    farbe = bild[maske]
    x = xx[maske]
    return np.c_[farbe, np.ones(len(farbe)), x, yy[maske], farbe * x[:, None] / 640]


def main():
    grund = np.asarray(Image.open(GRUND).convert("RGB")).astype(float)
    maske = Image.new("L", (640, 360))
    ImageDraw.Draw(maske).polygon([(425 + x / 4, 265 + y / 4) for x, y in UMRISS], fill=255)
    weg = np.asarray(maske.filter(ImageFilter.MaxFilter(3))) > 0
    yy, xx = np.mgrid[0:360, 0:640]
    umfeld = (xx >= KASTEN[0]) & (xx < KASTEN[2]) & (yy >= KASTEN[1]) & (yy < KASTEN[3])
    for quelle, ziel in FASSUNGEN.items():
        bild = np.asarray(Image.open(SPIEL / "hintergruende" / quelle).convert("RGB")).astype(float)
        rand = umfeld & ~weg
        faktor, *_ = np.linalg.lstsq(merkmale(grund, rand, xx, yy), bild[rand], rcond=None)
        neu = merkmale(grund, weg, xx, yy) @ faktor
        palette = np.unique(bild[umfeld].astype(int), axis=0)
        neu = palette[((neu[:, None, :] - palette[None]) ** 2).sum(2).argmin(1)]
        aus = np.zeros((360, 640, 4), np.uint8)
        aus[weg, :3] = neu
        aus[weg, 3] = 255
        Image.fromarray(aus).crop(KASTEN).save(SPIEL / "ambiente" / ziel)


if __name__ == "__main__":
    main()
