"""Smaugi: `schniefen` an Stand und Reden angleichen (AP-02, Review 21.11.: R5-AN-60).

Die Bilder 2 und 3 von `schniefen` sind flach gemalt: Schatten, Flügelfarbe und dunkle Kontur fehlen, darum wirkt
Smaugi bei jedem Schniefen heller. Das Skript überträgt die Schattenfarben des Ruhebilds (`idle` Bild 1) dorthin,
wo beide Bilder deckend sind und das Schniefen-Bild an der Stelle nur die flache Ersatzfarbe hat:
- Bild 3 (Schnauben) hat fast dieselbe Pose wie der Stand: überall.
- Bild 2 (Hände vor dem Gesicht): nur unterhalb des Kopfs (ab Zeile KOPF_BIS) und am Flügel (links von FLUEGEL_X);
  am Kopf weicht die Pose ab, dort entstünden Geisterbilder (Augen, Nüstern des Stands).
Wiederholbar: ändert nur Pixel, die noch die flache Farbe tragen.

Aufruf: python3 tools/figuren/smaugi/schniefen_schatten.py
"""
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import reden_mund as rm  # noqa: E402  (laden/speichern der Sheets)

# (Farbe im Stand, flache Farbe im Schniefen)
TAUSCH = [((149, 67, 76), (210, 98, 104)), ((175, 98, 80), (210, 98, 104)), ((62, 39, 49), (38, 43, 68)),
          ((232, 183, 150), (226, 141, 144)), ((106, 67, 73), (210, 98, 104)), ((62, 39, 49), (210, 98, 104))]
FLUEGEL = (175, 98, 80)
KOPF_BIS, FLUEGEL_X = 135, 130


def angleichen(ruhe, b, ganz):
    n = b.copy()
    beide = ndimage.binary_erosion((b[..., 3] > 0) & (ruhe[..., 3] > 0))
    erlaubt = beide.copy()
    if not ganz:
        erlaubt[:KOPF_BIS] = False
    fluegel = beide.copy()
    fluegel[:, FLUEGEL_X:] = False
    for ci, cb in TAUSCH:
        m = (ruhe[..., :3] == ci).all(2) & (b[..., :3] == cb).all(2)
        m &= (erlaubt | fluegel) if ci == FLUEGEL else erlaubt
        n[m, :3] = ci
    return n


def main():
    d, zellen = rm.laden("smaugi")
    ruhe = rm.bilder(d, zellen, "idle")[0]
    von = int(d["animationen"]["schniefen"]["von"])
    for j, ganz in ((1, False), (2, True)):
        alt = zellen[von + j]
        zellen[von + j] = angleichen(ruhe, alt, ganz)
        print(f"schniefen Bild {j + 1}: {int((zellen[von + j] != alt).any(2).sum())} Pixel angeglichen")
    rm.speichern("smaugi", d, zellen)


if __name__ == "__main__":
    main()
