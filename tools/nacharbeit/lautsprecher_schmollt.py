"""Schmollender Lautsprecher in Testkammer 3 auf dem v02-Hintergrund (W3-B36, 4. Dezember 2026).

Grundlage ist das erste Bild des Sprech-Effekts (ambiente/w3_lautsprecher_kammer3_v02.png, 119 × 119,
dieselbe Lage im Raum). In den Löchern des Gitters leuchten nacheinander zwei schräge Brauen und ein
nach unten gezogener Mund auf, im dritten Bild stößt der Lautsprecher ein kleines „Hmpf“-Wölkchen aus.
Das Spiel zeigt die Folge einmal zur Zeile W3_KAM3_MUT_0130 (Effekte.BILDER).

- ambiente/w3_lautsprecher_schmollt.png: 4 Bilder zu 120 × 120 (oben und rechts eine leere Zeile,
  damit die mittig gesetzte Folge bei (344, 166) pixelgenau auf dem Sprech-Effekt liegt)

Aufruf: python3 tools/nacharbeit/lautsprecher_schmollt.py
"""
import math
from pathlib import Path

from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
QUELLE = WURZEL / "game/grafik/ambiente/w3_lautsprecher_kammer3_v02.png"
ZIEL = WURZEL / "game/grafik/ambiente/w3_lautsprecher_schmollt.png"
G = 119
MITTE = (60, 60)
LICHT = (228, 59, 68, 255)       # Rot aus der Palette, wie eine Anzeige
LICHT_HELL = (247, 118, 34, 255)
WOLKE = (192, 203, 220)


def loch(px):
    return px[3] > 0 and sum(px[:3]) < 110


def linie(a, b, schritte=60):
    return [(a[0] + (b[0] - a[0]) * i / schritte, a[1] + (b[1] - a[1]) * i / schritte) for i in range(schritte + 1)]


def bogen(mx, my, rx, tiefe, schritte=80):
    """Nach unten offener Bogen: Mitte oben, Enden hängen herab."""
    return [(mx + rx * t, my + tiefe * t * t) for t in [-1 + 2 * i / schritte for i in range(schritte + 1)]]


def leuchten(bild, punkte, farbe, breite=2.2):
    """Ein breiter Strich: in den Löchern hell, auf dem Blech dazwischen gedämpft (Glühen durchs Gitter)."""
    gedaempft = tuple(int(c * 0.62) for c in farbe[:3]) + (255,)
    for x in range(G):
        for y in range(G):
            px = bild.getpixel((x, y))
            if px[3] == 0:
                continue
            d = min(math.hypot(x - a, y - b) for a, b in punkte)
            if d <= breite:
                bild.putpixel((x, y), farbe if (loch(px) or d <= 0.8) else gedaempft)


def woelkchen(bild, x0, y0, r, alpha):
    for x in range(int(x0 - r - 1), int(x0 + r + 2)):
        for y in range(int(y0 - r - 1), int(y0 + r + 2)):
            if 0 <= x < G and 0 <= y < G and math.hypot(x - x0, y - y0) <= r:
                bild.putpixel((x, y), WOLKE + (alpha,))
    # dunkler Umriss, damit es auf der hellen Wand steht
    for w in range(0, 360, 4):
        x = round(x0 + (r + 1) * math.cos(math.radians(w)))
        y = round(y0 + (r + 1) * math.sin(math.radians(w)))
        if 0 <= x < G and 0 <= y < G and bild.getpixel((x, y))[3] == 0:
            bild.putpixel((x, y), (58, 68, 102, alpha))


def bauen():
    grund = Image.open(QUELLE).convert("RGBA").crop((0, 0, G, G))
    # Gitter ohne die Schallstriche rundherum (die gehören zum Sprechen)
    for x in range(G):
        for y in range(G):
            if math.hypot(x - MITTE[0], y - MITTE[1]) > 44:
                grund.putpixel((x, y), (0, 0, 0, 0))
    brauen = linie((34, 38), (52, 46)) + linie((86, 38), (68, 46))
    mund = bogen(60, 70, 18, 10)
    mund_tief = bogen(60, 68, 20, 14)

    b1 = grund.copy()
    leuchten(b1, brauen, LICHT)
    b2 = b1.copy()
    leuchten(b2, mund, LICHT)
    b3 = grund.copy()
    leuchten(b3, brauen, LICHT_HELL)
    leuchten(b3, mund_tief, LICHT_HELL)
    woelkchen(b3, 103, 32, 6, 255)
    woelkchen(b3, 111, 20, 4, 255)
    b4 = grund.copy()
    leuchten(b4, brauen, LICHT)
    leuchten(b4, mund_tief, LICHT)
    woelkchen(b4, 107, 24, 8, 140)

    streifen = Image.new("RGBA", ((G + 1) * 4, G + 1), (0, 0, 0, 0))
    for i, b in enumerate([b1, b2, b3, b4]):
        streifen.paste(b, (i * (G + 1), 1))
    return streifen


if __name__ == "__main__":
    bauen().save(ZIEL)
    print("geschrieben:", ZIEL.relative_to(WURZEL))
