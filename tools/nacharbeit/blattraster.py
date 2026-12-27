"""Prüft alle Figurenblätter: Läuft eine Zeichnung über die Zellgrenze in die Nachbarzelle?

Fund A1 vom 27.12.2026: Bei der Mutter passte die Zellbreite nicht zum Blatt, jede Bewegung zeigte
Stücke vom Nachbarbild. Aufruf: python3 tools/nacharbeit/blattraster.py (Ende 1 bei einem Fund)
"""

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

SPIEL = Path(__file__).resolve().parents[2] / "game"
HOECHSTENS = 2  # so viele Bildpunkte dürfen sich an der Grenze berühren


def funde(daten: Path) -> list[str]:
    breite, hoehe = json.loads(daten.read_text(encoding="utf-8"))["bild"]
    bild = Image.open(SPIEL / "grafik" / "figuren" / f"{daten.stem}.png").convert("RGBA")
    voll = np.asarray(bild)[..., 3] > 0
    if voll.shape[1] % breite or voll.shape[0] % hoehe:
        return [f"{daten.stem}: Blatt {bild.size} passt nicht zur Zelle {breite}x{hoehe}"]
    liste = []
    for y in range(0, voll.shape[0], hoehe):
        for x in range(breite, voll.shape[1], breite):
            if (voll[y : y + hoehe, x - 1] & voll[y : y + hoehe, x]).sum() > HOECHSTENS:
                zelle = y // hoehe * (voll.shape[1] // breite) + x // breite
                liste.append(f"{daten.stem}: Zeichnung läuft von Zelle {zelle - 1} in Zelle {zelle}")
    return liste


if __name__ == "__main__":
    blaetter = sorted((SPIEL / "daten" / "figuren").glob("*.json"))
    alle = [f for b in blaetter for f in funde(b)]
    print("\n".join(alle) or f"{len(blaetter)} Blätter, kein Fund")
    sys.exit(bool(alle))
