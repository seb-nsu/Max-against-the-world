#!/usr/bin/env python3
"""Räume, zweite Nacharbeit vom 25.12.2026 (Sebastian zum Spukhaus-Keller: „und das Laken?“).

Das Laken über dem Sessel („Das Laken bleibt am Sessel“, W4_KELL_MAX_0380) sah aus wie die übrigen Staubdecken.
Es bekommt das Weiß des Bettlakens, Falten und Umriss bleiben gemalt. Wiederholbar: ein schon weißes Laken bleibt.

Taverne („nochmal prüfen, wo der Türgriff ist vom Keller“): Die Kellertür geht jetzt auf. Das Türblatt kommt aus dem
Raumbild, dahinter liegt ein dunkler Kellerabgang.

Nudelbude („Schale hinstellen“): Die Schale landete hinter dem Edelstahlkasten auf dem Tresen. Der Kasten ist weg, die
Schale steht als eigenes Ding auf der Platte (Zelle 6 der Geste).

Aufruf: python3 tools/nacharbeit/raeume_2512.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

B = Path(__file__).resolve().parents[2] / "game/grafik/hintergruende"
# Umriss des Lakens im Raumbild
LAKEN = [
    (200, 147.5), (206, 145.6), (215, 147.8), (231, 147.8), (242, 146), (248.8, 146.9), (253, 153.8), (257.5, 167.5),
    (263.8, 182.5), (275, 185.6), (277.5, 195), (281.9, 220), (276, 221.9), (271.9, 222.5), (265, 226.9), (257.5, 233),
    (247.5, 235.6), (237.5, 234.4), (227.5, 231.9), (217.5, 231), (215.6, 234.8), (211.9, 233.8), (208, 226), (200, 222.5),
    (193.8, 216), (195.6, 202.5), (197.5, 177.5), (199.4, 156),
]
HELL = [(60, (88, 88, 122)), (90, (126, 128, 160)), (115, (166, 170, 196)), (140, (204, 209, 226)), (999, (238, 241, 248))]


def laken(pfad: Path) -> None:
    b = np.array(Image.open(pfad).convert("RGB"))
    maske = Image.new("1", (b.shape[1], b.shape[0]))
    ImageDraw.Draw(maske).polygon(LAKEN, fill=1)
    m = np.array(maske)
    grau = b.astype(int).mean(2)
    if grau[m].mean() > 150:
        print(pfad.name, "schon weiß")
        return
    unten = 38  # dunkler sind Umriss und Faltenlinien
    for grenze, farbe in reversed(HELL):
        b[m & (grau >= unten) & (grau < grenze)] = farbe
    Image.fromarray(b).save(pfad)
    print(pfad.name, "Laken weiß")


TUER = (141, 95, 200, 156)  # Türblatt im Raumbild, Scharniere links, Riegel rechts
TOPF = (196, 134)  # ab hier steht der Fonduetopf davor


def kellertuer() -> None:
    b = np.array(Image.open(B / "w1_bg_taverne_v01.png").convert("RGBA"))
    x0, y0, x1, y1 = TUER
    blatt = b[y0:y1, x0:x1].copy()
    abgang = np.zeros_like(blatt)
    abgang[...] = (24, 16, 20, 255)
    for i, y in enumerate(range(y1 - y0 - 7, 20, -9)):  # Stufen, nach hinten dunkler
        abgang[y : y + 2, 5 + 2 * i : x1 - x0 - 5 - 2 * i] = (66 - 9 * i, 44 - 6 * i, 38 - 4 * i, 255)
    for z in (blatt, abgang):
        z[TOPF[1] - y0 :, TOPF[0] - x0 :] = 0
    props = B.parent / "props"
    Image.fromarray(blatt).save(props / "w1_kellertuer_blatt.png")
    Image.fromarray(abgang).save(props / "w1_kellertuer_offen.png")


KASTEN = (210, 195, 277, 219)  # Edelstahlkasten auf dem Tresen, im Raumbild
PLATTE = 213  # Hinterkante der Tresenplatte
TRESEN = (72, 176)  # linke obere Ecke von w3_tresen_nudelbude_v02 im Raum


def nudelbude() -> None:
    pfad = B / "w3_bg_unterstadt_strasse_v02.png"
    b = np.array(Image.open(pfad).convert("RGB"))
    x0, y0, x1, y1 = KASTEN
    vorn = B.parent / "props/w3_tresen_nudelbude_v02.png"
    t = np.array(Image.open(vorn).convert("RGBA"))
    tx, ty = TRESEN
    if not t[y0 - ty : PLATTE - ty, x0 - tx : x1 - tx, 3].any():
        print(vorn.name, "schon ohne Kasten")
        return
    wand = b[y0 - (PLATTE - y0) : y0, x0:x1][::-1].copy()  # Wand darüber nach unten gespiegelt
    b[y0:PLATTE, x0:x1] = wand
    # Platte: die Zeilen zwischen Topf und Kasten weitergeführt, hinten eine Kante
    platte = b[PLATTE:y1, 203:209]
    platte = np.concatenate([platte] * 12, 1)[:, : x1 - x0]
    platte[0] = (16, 10, 28)  # Hinterkante
    platte[1:3] = platte[3]
    b[PLATTE:y1, x0:x1] = platte
    t[y0 - ty : PLATTE - ty, x0 - tx : x1 - tx] = 0
    t[PLATTE - ty : y1 - ty, x0 - tx : x1 - tx, :3] = platte
    t[PLATTE - ty : y1 - ty, x0 - tx : x1 - tx, 3] = 255
    Image.fromarray(b).save(pfad)
    Image.fromarray(t).save(vorn)
    print(vorn.name, "Kasten entfernt")


if __name__ == "__main__":
    nudelbude()
    # kellertuer() entfällt: Türblatt und Abgang schreibt seit 28.12.2026 raeume_2812.py (Tür bis hinter den Tresen)
    for name in ("w4_bg_spukhaus_keller_v01", "w4_bg_spukhaus_keller_sitcomtuer_v01"):
        laken(B / f"{name}.png")
