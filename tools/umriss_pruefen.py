#!/usr/bin/env python3
"""Prüft in den Blättern von Max, ob Pulli, Hose, Haar und Haut überall einen dunklen Umriss haben (1.1.2027).

Fehlt der Umriss, sieht ein Kleidungsstück „nur zur Hälfte gemalt“ aus: Der Pulli endet vorn, hinten oder am Ärmel ohne
Linie. Im Blatt fällt das kaum auf, im Spiel vor einem dunklen Raum sofort. Gezählt werden Pixel in den Grundfarben von
Max, die direkt an Durchsichtiges grenzen. Mehr als GRENZE davon in einem Bild ist ein Fehler.

Aufruf: python3 tools/umriss_pruefen.py [figur …]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

WURZEL = Path(__file__).resolve().parents[1]
Image.MAX_IMAGE_PIXELS = None
FIGUREN = ("max", "max_kaesemann", "max_pilz")
# Pulli, Hose, Haar, Haut, Haut im Schatten
FARBEN = ((58, 68, 102), (18, 78, 137), (115, 62, 57), (232, 183, 150), (194, 133, 105))
GRENZE = 6


def offene_pixel(zelle: np.ndarray) -> int:
    frei = np.pad(zelle[..., 3] == 0, 1, constant_values=False)
    kante = ndimage.binary_dilation(frei)[1:-1, 1:-1] & (zelle[..., 3] > 0)
    farbe = np.zeros(kante.shape, bool)
    for f in FARBEN:
        farbe |= np.abs(zelle[..., :3].astype(int) - np.array(f)).max(-1) <= 14
    return int((kante & farbe).sum())


def figur_pruefen(fid: str) -> list[str]:
    d = json.loads((WURZEL / f"game/daten/figuren/{fid}.json").read_text(encoding="utf-8"))
    blatt = np.array(Image.open(WURZEL / f"game/grafik/figuren/{fid}.png").convert("RGBA"))
    b, h = d["bild"]
    spalten = d.get("spalten") or blatt.shape[1] // b
    funde = []
    for name, a in d["animationen"].items():
        for i in range(a["bilder"]):
            z, s = divmod(a["von"] + i, spalten)
            n = offene_pixel(blatt[z * h:(z + 1) * h, s * b:(s + 1) * b])
            if n > GRENZE:
                funde.append(f"{fid}/{name} Bild {i}: {n} Pixel ohne Umriss")
    return funde


def main() -> int:
    funde = [f for fid in (sys.argv[1:] or FIGUREN) for f in figur_pruefen(fid)]
    print("\n".join(funde) if funde else "Umriss: überall geschlossen")
    return 1 if funde else 0


if __name__ == "__main__":
    sys.exit(main())
