#!/usr/bin/env python3
"""Omas Kuchenmesser auf dem Couchtisch (Animationsseite 31.12.2026).

Es liegt vor dem Kuchen, bis Oma es nimmt, und nach dem Anschneiden wieder dort (Schalter FI_MESSER_HAND).
Vorher tauchte es in ihrer Hand auf. Farben der Klinge aus oma.png (kuchen_schneiden), im Abendlicht des Raums.

Aufruf: python3 tools/grafik_finale/messer_tisch.py
"""

from pathlib import Path

from PIL import Image

ZIEL = Path(__file__).resolve().parents[2] / "game/grafik/ambiente/finale_messer_tisch.png"
LICHT = (0.74, 0.69, 0.71)  # licht_nach FI_HEIMKEHR in tools/layout/prolog.yaml
FARBEN = {
    ".": (0, 0, 0, 0),
    "k": (16, 6, 13, 255),
    "g": (46, 38, 44, 255),
    "l": (83, 72, 78, 255),
    "m": (149, 155, 174, 255),
    "w": (242, 234, 228, 255),
}
BILD = [
    "............kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk",
    ".kkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmwk",
    "kggllllllllgkmmmmmmmmmmmmmmmmmmmmmmmmmmmmwwkk.",
    "kgggggggggggkmmmmmmmmmmmmmmmmmmmmmmmmmwwkkk...",
    ".kkkkkkkkkkkkwwwwwwwwwwwwwwwwwwwwwwwwkkk......",
    "............kkkkkkkkkkkkkkkkkkkkkkkkk.........",
]
breite = max(map(len, BILD))
im = Image.new("RGBA", (breite, len(BILD)))
punkte = [FARBEN[z] for reihe in BILD for z in reihe.ljust(breite, ".")]
im.putdata([(*(round(v * s) for v, s in zip(p[:3], LICHT, strict=True)), p[3]) for p in punkte])
im.save(ZIEL)
print(ZIEL.name, im.size)
