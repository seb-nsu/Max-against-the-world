"""Locher des Klons im Büroturm von Hand gesetzt (W3-G06 ohne den Bogen auf E:, 4. Dezember 2026).

- props/w3_locher.png: grauer Bürolocher von der Seite (Bodenplatte, Hebel oben, Anschlag vorn), 18 × 11.
Das Konfetti dahinter zeichnet welt_3.gd (_locher_fliegt) als kleine bunte Punkte, die langsam fallen.

Aufruf: python3 tools/nacharbeit/locher.py
"""
from pathlib import Path

from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]

LOCHER = [
    "..oooooooooooo....",
    ".oKKKKKKKKKKKKoo..",
    ".oKkkkkkkkkkkkKo..",
    "..ooooooooooooKo..",
    "....oHGGGo...oo...",
    "....oGGGGo........",
    "..ooGGGGGooooooo..",
    ".oHHHHHHHHHHHHHHo.",
    "oGGGGGGGGGGGGGGGGo",
    "oDDDDDDDDDDDDDDDDo",
    ".oooooooooooooooo.",
]
TAFEL = {"o": "181425", "K": "3a4466", "k": "262b44", "H": "c0cbdc", "G": "8b9bb4", "D": "5a6988"}


def malen(zeilen, tafel):
    im = Image.new("RGBA", (max(len(z) for z in zeilen), len(zeilen)), (0, 0, 0, 0))
    for y, z in enumerate(zeilen):
        for x, c in enumerate(z):
            if c in tafel:
                h = tafel[c]
                im.putpixel((x, y), tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,))
    return im


if __name__ == "__main__":
    ziel = WURZEL / "game/grafik/props/w3_locher.png"
    malen(LOCHER, TAFEL).save(ziel)
    print("geschrieben:", ziel.relative_to(WURZEL))
