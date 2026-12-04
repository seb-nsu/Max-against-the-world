"""PF-G07 Kalenderkreis: der rote Kreis im Dachboden-Kalender wird mit jedem Zwischenspiel dringlicher
(raetsel/finale.md: Prolog einfach, nach Welt 2 doppelt umrandet, nach Welt 3 mit Ausrufezeichen).

Der Gemini-Bogen zeigt einen ganzen fremden Kalender. Stattdessen wird hier direkt in die Lichtfassungen des
Dachbodens gemalt, in der Farbe, die der gemalte Kreis in der jeweiligen Fassung hat (so passt das Licht).
Das Skript ist wiederholbar: es setzt immer dieselben Pixel.

Aufruf: python3 tools/grafik_finale/kalender.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
HG = WURZEL / "game" / "grafik" / "hintergruende"
GRUND = HG / "w0_bg_dachboden_v03.png"

# Fassung, doppelt, Ausrufezeichen
FASSUNGEN = [
    ("w0_bg_dachboden_rueckkehr2_v03.png", True, False),
    ("w0_bg_dachboden_rueckkehr3_v03.png", True, True),
    ("w0_bg_dachboden_finale_v01.png", True, True),
    ("w0_bg_dachboden_finale2_v01.png", True, True),
]
X0, Y0, W, H = 482, 112, 18, 20          # Ausschnitt um den Kreis
MITTE = (490.0, 121.5)                     # zweiter Ring etwas größer und versetzt, wie schnell nachgezogen
RX, RY = 6.6, 6.2
AUSRUF = [(497, y) for y in range(115, 123)] + [(498, y) for y in range(115, 121)] + [(497, 124), (498, 124)]


def kreis_maske():
    g = np.asarray(Image.open(GRUND).convert("RGB")).astype(int)[Y0:Y0 + H, X0:X0 + W]
    return (g[..., 0] - g[..., 1]) >= 50


def main():
    maske = kreis_maske()
    yy, xx = np.mgrid[Y0:Y0 + H, X0:X0 + W]
    d = np.sqrt(((xx - MITTE[0]) / RX) ** 2 + ((yy - MITTE[1]) / RY) ** 2)
    ring = (np.abs(d - 1.0) < 0.09) & ~maske
    for datei, doppelt, ausruf in FASSUNGEN:
        pfad = HG / datei
        im = Image.open(pfad)
        a = np.asarray(im.convert("RGBA")).copy()
        aus = a[Y0:Y0 + H, X0:X0 + W]
        farbe = np.median(aus[..., :3][maske], 0).astype(np.uint8)
        if doppelt:
            aus[..., :3][ring] = farbe
        if ausruf:
            for x, y in AUSRUF:
                a[y, x, :3] = farbe
        Image.fromarray(a, "RGBA").convert(im.mode).save(pfad)
        print(datei, "Farbe", tuple(int(v) for v in farbe), "doppelt" if doppelt else "", "!" if ausruf else "")


if __name__ == "__main__":
    main()
