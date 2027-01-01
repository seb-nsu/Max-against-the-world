#!/usr/bin/env python3
"""Sebastians 100 „passt nicht“ von der Animationsseite (1.1.2027, 10 Uhr) samt vier GIFs (Smaugis Ei, Blitz im
Thronsaal, Schreiber und Fächerwedler verneigen sich) und die Funde aus dem Prüfablauf über 351 Bewegungen.

Wie pruefung_0101.py (Git-Kennungen des alten und neuen Stands je Datei). Reihenfolge: danach. Wiederholbar.

Aufruf: python3 tools/nacharbeit/pruefung_0101b.py [figur …]
        python3 tools/nacharbeit/pruefung_0101b.py --sammeln BASIS   Angaben aus dem Unterschied zu einem Commit neu anlegen
"""

import pruefung_3112 as vorige

vorige.runde.ANGABEN = vorige.runde.WURZEL / "tools/nacharbeit/quellen/pruefung_0101b/angaben.json"

if __name__ == "__main__":
    vorige.main()
