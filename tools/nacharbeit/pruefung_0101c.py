#!/usr/bin/env python3
"""Sebastians 71 „passt nicht“ von der Animationsseite (1.1.2027, 14:39 Uhr), der Übergang vom Pulli zur Hose bei allen
Bewegungen von Max und die Funde aus dem Prüfablauf über alles Geänderte.

Wie pruefung_0101.py (Git-Kennungen des alten und neuen Stands je Datei). Reihenfolge: nach pruefung_0101b.py. Wiederholbar.

Aufruf: python3 tools/nacharbeit/pruefung_0101c.py [figur …]
        python3 tools/nacharbeit/pruefung_0101c.py --sammeln BASIS   Angaben aus dem Unterschied zu einem Commit neu anlegen
"""

import pruefung_3112 as vorige

vorige.runde.ANGABEN = vorige.runde.WURZEL / "tools/nacharbeit/quellen/pruefung_0101c/angaben.json"

if __name__ == "__main__":
    vorige.main()
