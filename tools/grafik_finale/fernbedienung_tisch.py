#!/usr/bin/env python3
"""Goldene Fernbedienung auf dem Couchtisch (Review 23.12.2026, R6-FI-20).

Nach der Auflösung (F1d) liegt sie wieder im Staubrand auf dem Tisch. Kleines Tischbild im Abendlicht: Farben
des Inventarbilds goldene_fernbedienung.png, eine Stufe dunkler, in der Tischperspektive leicht schräg.

Aufruf: python3 tools/grafik_finale/fernbedienung_tisch.py
"""
from pathlib import Path

from PIL import Image

ZIEL = Path(__file__).resolve().parents[2] / "game/grafik/ambiente/finale_fernbedienung_tisch.png"
FARBEN = {
    ".": (0, 0, 0, 0), "k": (42, 20, 24, 255), "h": (216, 172, 78, 255), "g": (182, 126, 48, 255),
    "d": (150, 92, 40, 255), "s": (58, 28, 26, 150), "r": (176, 52, 40, 255), "b": (70, 96, 140, 255),
    "u": (92, 58, 34, 255), "w": (240, 212, 142, 255),
}
BILD = [
    "...kkkkkkkkkkkkkkkkkkkkkkkk..",
    "..kwhhhhhhhhhhhhhhhhhhhhhhgk.",
    ".khrrhuuhbbhuuhuuhuuhhhhhggks",
    ".khrrhhhhhhhhhhhhhhhhuuuhggks",
    "khhhhuuhbbhuuhuuhuuhhhhhggkss",
    "kgggggggggggggggggggggggggkss",
    "kdddddddddddddddddddddddddks.",
    ".kkkkkkkkkkkkkkkkkkkkkkkkkss.",
    "..ssssssssssssssssssssssss...",
]
breite = max(map(len, BILD))
im = Image.new("RGBA", (breite, len(BILD)))
im.putdata([FARBEN[z] for reihe in BILD for z in reihe.ljust(breite, ".")])
im.save(ZIEL)
print(ZIEL.name, im.size)
