#!/usr/bin/env python3
"""Sebastians 35 „passt nicht“ von der Animationsseite (1.1.2027, 18:11 Uhr) und alle dort offenen Karten von Max:
die Grundhand aus „werfen“ überall eingesetzt, Umrisse, Saum und Symbol in jedem Bild geschlossen, Käsemann und Pilzhut daraus
neu abgeleitet, dazu sieben Nebenfiguren.

Wie pruefung_0101.py (Git-Kennungen des alten und neuen Stands je Datei). Reihenfolge: nach pruefung_0101c.py. Wiederholbar.

Aufruf: python3 tools/nacharbeit/pruefung_0101d.py [figur …]
        python3 tools/nacharbeit/pruefung_0101d.py --sammeln BASIS   Angaben aus dem Unterschied zu einem Commit neu anlegen
"""

import pruefung_3112 as vorige

vorige.runde.ANGABEN = vorige.runde.WURZEL / "tools/nacharbeit/quellen/pruefung_0101d/angaben.json"

if __name__ == "__main__":
    vorige.main()
