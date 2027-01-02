#!/usr/bin/env python3
"""Räume, Runde 9 vom 28.12.2026 (Sebastian).

Taverne: „an den Tresen ist noch ein Querbalken, durch den Humbert einfach durchgeht“. Das Wandbord lief unter der
Kellertür durch bis zum Tresen. Es endet jetzt links an der Ecke, die Tür reicht bis hinter den Tresen hinunter
(Raumbild, vorderer Tresen, Türblatt und Abgang). „Pokal muss ins Bild“ (W1_TAV_MAX_0205, „Zweiter Platz, Armdrücken
gegen Troll“): ein kleiner silberner Pokal auf dem Kaminsims, von Hand gesetzt.

Orakelküche: Unter den Scherben lief ein 59 Punkte langer Strich als Rest über den Boden, er ist weg. Das „gerollte
Zettelchen“ aus dem Satz ist ein eigenes Bild (props/w3_zettelchen.png), welt_3.gd legt es dazu, bis Max es aufhebt.
Werkstatt: Der Wurfhebel ist in Gestell und Balken geteilt, damit der Balken beim Wurf hochschnellt (welt_2.gd).

Wiederholbar: Das Skript erkennt am Raumbild, ob die Tür schon bis unten reicht.
Aufruf: python3 tools/nacharbeit/raeume_2812.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from PIL.PngImagePlugin import PngInfo

G = Path(__file__).resolve().parents[2] / "game/grafik"
RAUM = G / "hintergruende/w1_bg_taverne_v01.png"
VORN = G / "props/tresen_vorn.png"
VORN_Y = 160  # obere Kante des vorderen Tresens im Raum
# Hinterkante der Tresenplatte im Raumbild (x, y)
KANTE = [(100, 195), (107, 192.6), (131, 185), (158, 177), (177, 170.6), (198, 163)]
TUER_X, TUER_Y, TUER_B, TUER_H = 141, 95, 59, 93  # neues Türblatt bis hinter den Tresen
TOPF = (196, 134)  # ab hier steht der Fonduetopf davor
KERBE = (116, 198)  # so weit läuft das Bord unter der Tür
DUNKEL = (24, 16, 20, 255)

POKAL = (449, 87)  # linke obere Ecke
FARBEN = {
    "K": (22, 14, 18),
    "W": (232, 224, 208),
    "S": (164, 164, 166),
    "G": (116, 116, 126),
    "D": (76, 74, 86),
    "B": (92, 54, 36),
    "b": (62, 36, 28),
    "M": (206, 164, 84),
}
POKAL_BILD = """
...KKKKKKKKK...
..KGSWWSSSGDK..
KKKSSWWSSSGDKKK
KSKSSWWSSSGDKGK
KSKSSWWSSSGDKGK
KSKSSWWSSSGDKGK
.KKSSWWSSSGDKK.
..KKSSWSSGDKK..
....KSWSGDK....
.....KSSGK.....
......KGK......
......KGK......
.....KSGDK.....
....KSSSGDK....
...KKKKKKKKK...
...KBBBBBBbK...
...KBMMMMBbK...
...KBBBBBBbK...
...KKKKKKKKK...
"""


def kante(x: int) -> int:
    return int(round(np.interp(x, [k[0] for k in KANTE], [k[1] for k in KANTE])))


def tuer_bis_unten(b: np.ndarray) -> np.ndarray:
    """Spalten 109 bis 197: was unter 156 zu sehen wäre, wenn kein Bord davor hinge"""
    h = 196
    neu = np.zeros((h - 156, KERBE[1] - KERBE[0], 4), np.uint8)
    for x in range(*KERBE):
        for y in range(156, h):
            if x < 130:  # Wand neben der Tür, nach unten im Schatten
                f = 0.94 - 0.016 * (y - 156)
                c = b[145 + (y % 7), min(x, 128) if x > 117 else 118, :3] * f
                if x == KERBE[0]:
                    c = np.array(DUNKEL[:3])  # Stirnseite des Bords
            elif x < 183:  # Pfosten und Bretter zwischen den Bändern
                c = b[116 + (y - 156) % 20, x, :3] * (0.96 - 0.008 * (y - 156))
            elif x < 195:
                c = b[142 + (y - 156) % 13, x, :3] * 0.9
            else:
                c = np.array([58, 34, 30])
            neu[y - 156, x - KERBE[0]] = (*np.clip(c, 0, 255).astype(np.uint8), 255)
    return neu


def taverne() -> None:
    b = np.array(Image.open(RAUM).convert("RGBA"))
    v = np.array(Image.open(VORN).convert("RGBA"))
    if "tuer" in Image.open(RAUM).info:
        print("Kellertür reicht schon bis unten")
    else:
        neu = tuer_bis_unten(b)
        b[153:156, 117:129] = b[150:153, 117:129]  # Fußlinie der Wand auf dem alten Bord
        for x in range(*KERBE):
            for y in range(156, kante(x)):
                r, g, bl = b[y, x, :3].astype(int)
                if x < 132 and y >= 172 and r > 78:  # Dampf der Suppe bleibt
                    continue
                if x >= 195 and r - bl < 14 and y > 158:  # Beine des Topfs
                    continue
                b[y, x] = neu[y - 156, x - KERBE[0]]
            v[: max(0, kante(x) - VORN_Y), x] = 0  # über der Tresenkante liegt nichts mehr davor
        blatt = np.zeros((TUER_H, TUER_B, 4), np.uint8)
        blatt[:61] = b[TUER_Y : TUER_Y + 61, TUER_X : TUER_X + TUER_B]
        breite = min(TUER_B, KERBE[1] - TUER_X)
        blatt[61:, :breite] = neu[:, TUER_X - KERBE[0] : TUER_X - KERBE[0] + breite][: TUER_H - 61]
        abgang = np.zeros_like(blatt)
        abgang[...] = DUNKEL
        for i, y in enumerate(range(TUER_H - 9, 34, -10)):  # Stufen, nach hinten dunkler
            f = 0.86**i
            abgang[y : y + 2, 4 + 2 * i : TUER_B - 5 - 2 * i] = (int(66 * f), int(44 * f), int(38 * f), 255)
        for z in (blatt, abgang):
            z[TOPF[1] - TUER_Y :, TOPF[0] - TUER_X :] = 0
        Image.fromarray(blatt).save(G / "props/w1_kellertuer_blatt.png")
        Image.fromarray(abgang).save(G / "props/w1_kellertuer_offen.png")
        Image.fromarray(v).save(VORN)
        print("Kellertür bis hinter den Tresen, Wandbord endet an der Ecke")
    x0, y0 = POKAL
    for j, zeile in enumerate(POKAL_BILD.split()):
        for i, z in enumerate(zeile):
            if z != ".":
                b[y0 + j, x0 + i, :3] = FARBEN[z]
    merker = PngInfo()
    merker.add_text("tuer", "bis unten")
    Image.fromarray(b).convert(Image.open(RAUM).mode).save(RAUM, pnginfo=merker)
    print("Pokal auf dem Kaminsims")


BODEN = (130, 149, 99)
ZETTEL = """
..kkkkkkk..
.kwwwwwwwk.
kwgkwwwwwgk
kwkgwwwwwgk
.kgggggggk.
..kkkkkkk..
"""
ZETTEL_FARBEN = {"k": (43, 33, 21, 255), "w": (244, 234, 205, 255), "g": (203, 184, 146, 255)}


def kueche() -> None:
    pfad = G / "hintergruende/w3_bg_kueche_orakel_scherben_v02.png"
    bild = Image.open(pfad)
    b = np.array(bild.convert("RGB"))
    b[327:332, 424:447] = BODEN
    b[327:332, 384:392] = BODEN
    b[331, 392:400] = BODEN
    strich = {(135, 118, 74), (17, 9, 4), (109, 87, 64), (126, 145, 97)}
    # neben der großen Scherbe (x 407 bis 423) nur der Strich, dort reicht sie bis in seine Zeilen hinauf
    for y in range(328, 334):
        for x in list(range(384, 407)) + list(range(424, 447)):
            if y > 331 and x > 387:
                continue
            if tuple(int(v) for v in b[y, x]) in strich:
                b[y, x] = BODEN
    Image.fromarray(b).convert(bild.mode).save(pfad)
    zeilen = ZETTEL.split()
    z = np.zeros((len(zeilen), len(zeilen[0]), 4), np.uint8)
    for j, zeile in enumerate(zeilen):
        for i, c in enumerate(zeile):
            if c != ".":
                z[j, i] = ZETTEL_FARBEN[c]
    Image.fromarray(z).save(G / "props/w3_zettelchen.png")
    print("Orakelküche: Strich weg, Zettelchen gezeichnet")


def hebel() -> None:
    a = np.array(Image.open(G / "props/wurfhebel.png").convert("RGBA"))
    balken = np.zeros_like(a)
    balken[:, :34] = a[:, :34]  # Gegengewicht und linkes Ende
    balken[61:, 24:34] = 0  # Grundplatte
    balken[:, 50:] = a[:, 50:]
    balken[41:, 50:100] = 0  # Strebe und Grundplatte
    gestell = a.copy()
    gestell[balken[..., 3] > 0] = 0
    for x in range(34, 50):  # hinter dem Pfosten durchgehend
        m = round(35.5 + (42 - x) * 0.17)
        balken[m - 3 : m + 4, x] = (178, 105, 68, 255)
        balken[[m - 4, m + 4], x] = (38, 40, 68, 255)
    Image.fromarray(balken).save(G / "props/wurfhebel_balken.png")
    Image.fromarray(gestell).save(G / "props/wurfhebel_gestell.png")
    print("Wurfhebel in Gestell und Balken geteilt")


if __name__ == "__main__":
    taverne()
    kueche()
    hebel()
