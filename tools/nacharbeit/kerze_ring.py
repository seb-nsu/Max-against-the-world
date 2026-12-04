"""Kleine Requisiten Welt 1 von Hand gesetzt (W1-G09 ohne Gemini, 4. Dezember 2026).

- ambiente/w1_kerze_halter.png: weiße Wachskerze im Messinghalter mit Wachstropfen, Docht oben; darauf brennt
  die Flamme W1-B88 (ambiente/w1_kerzenflamme.png, tools/ambiente.yaml) auf dem Tresen der Taverne.
- props/w1_ring.png: der goldene Ring, den Gollo in den Fondue-Topf wirft (vorher ein gelbes Vieleck).
Der Zauberstab kommt aus Zeldinas Posenbogen W1-P02 (props/w1_zauberstab.png, gesten_finale.py).

Aufruf: python3 tools/nacharbeit/kerze_ring.py
"""
from pathlib import Path

from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]


def farbe(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def malen(zeilen, tafel):
    h, w = len(zeilen), max(len(z) for z in zeilen)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, z in enumerate(zeilen):
        for x, c in enumerate(z):
            if c in tafel:
                im.putpixel((x, y), farbe(tafel[c]))
    return im


KERZE = [
    "....d....",
    "...oWo...",
    "...oWso..",
    "...oWWo..",
    "..ooWso..",
    "..oWWso..",
    "...oWso..",
    "...oWso..",
    "...oWso..",
    "...oWso..",
    "..ooooooo",
    ".oMMMMMMo",
    "ooMMHHMbo",
    ".obbbbbo.",
    "..ooooo..",
]
KERZE_TAFEL = {"d": "181425", "o": "3e2731", "W": "f4f0e4", "s": "cfc4a8", "M": "e2b83a", "H": "fee761",
               "b": "a5702e"}

RING = [
    ".oooo.",
    "oGHHGo",
    "oG..Go",
    "obGGbo",
    ".oooo.",
]
RING_TAFEL = {"o": "3e2731", "G": "feae34", "H": "fee761", "b": "b8862a"}


def main():
    malen(KERZE, KERZE_TAFEL).save(WURZEL / "game/grafik/ambiente/w1_kerze_halter.png")
    malen(RING, RING_TAFEL).save(WURZEL / "game/grafik/props/w1_ring.png")
    print("Kerze und Ring geschrieben")


if __name__ == "__main__":
    main()
