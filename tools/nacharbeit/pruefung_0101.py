#!/usr/bin/env python3
"""Sebastians 59 „passt nicht“ von der Animationsseite (1.1.2027): überall dasselbe Gesicht bei Max, Käsemaske, die mit
dem Kopf geht, neue Gesten (PixelLab), Hände, Münder, Farben, drei reihum redende Flamingos und der Drehbuch-Diebstahl.

Wie pruefung_3112.py (Git-Kennungen des alten und neuen Stands je Datei). Reihenfolge: danach. Wiederholbar.

Aufruf: python3 tools/nacharbeit/pruefung_0101.py [figur …]
        python3 tools/nacharbeit/pruefung_0101.py --sammeln BASIS   Angaben aus dem Unterschied zu einem Commit neu anlegen
"""

import pruefung_3112 as vorige

vorige.runde.ANGABEN = vorige.runde.WURZEL / "tools/nacharbeit/quellen/pruefung_0101/angaben.json"

if __name__ == "__main__":
    vorige.main()
