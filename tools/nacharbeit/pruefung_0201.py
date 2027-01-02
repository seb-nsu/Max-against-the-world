#!/usr/bin/env python3
"""Sebastians 19 „passt nicht“ von der Animationsseite (2.1.2027, 9:49 Uhr): bei Max keine eingesetzten Hände mehr, sondern
Posen, in denen Hand, Ärmel und Arm am Stück gezeichnet sind (abgenommene frühere Fassungen, neue Zeichnungen), Käsemann daraus
abgeleitet, dazu Kelle bei Herrn Vier, Gang mit Pilzhut, Mund bei Orakel-Oma und Pixel.

Wie pruefung_0101.py (Git-Kennungen des alten und neuen Stands je Datei). Reihenfolge: nach pruefung_0101d.py. Wiederholbar.

Aufruf: python3 tools/nacharbeit/pruefung_0201.py [figur …]
        python3 tools/nacharbeit/pruefung_0201.py --sammeln BASIS   Angaben aus dem Unterschied zu einem Commit neu anlegen
"""

import pruefung_3112 as vorige

vorige.runde.ANGABEN = vorige.runde.WURZEL / "tools/nacharbeit/quellen/pruefung_0201/angaben.json"

if __name__ == "__main__":
    vorige.main()
