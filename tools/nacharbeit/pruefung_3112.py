#!/usr/bin/env python3
"""Sebastians 105 „passt nicht“ von der Animationsseite (30./31.12.2026): Hände, Käsemaske und Pilzhut von Max, neue
Seitengänge und Treppen, Münder von 16 Figuren, neu gezeichnete Gesten (PixelLab), Dose, Leine, Scherben, Schilder.

Wie pruefung_3012.py: Die geänderten Blätter liegen nicht noch einmal als Quelle im Repo, angaben.json nennt je Datei
die Git-Kennung des alten und des neuen Stands. Steht ein Blatt noch auf dem alten Stand, kommt es ganz neu; hat
inzwischen jemand anderes daran gearbeitet, werden nur die Zellen eingesetzt, die sich in dieser Runde geändert haben.

Reihenfolge: nach pruefung_3012.py. Wiederholbar. Braucht die volle Geschichte (git fetch --unshallow).

Aufruf: python3 tools/nacharbeit/pruefung_3112.py [figur …]
        python3 tools/nacharbeit/pruefung_3112.py --sammeln BASIS   Angaben aus dem Unterschied zu einem Commit neu anlegen
"""

import json
import sys

import pruefung_3012 as runde

runde.ANGABEN = runde.WURZEL / "tools/nacharbeit/quellen/pruefung_3112/angaben.json"
TREPPE = "game/daten/figuren_treppe.json"  # Zellen und Schrittweiten der neuen Treppengänge


def figur(fig: str, alt: list, neu: list) -> None:
    pfade = [runde.BLATT.format(fig), runde.WERTE.format(fig)]
    ist = [runde.git("hash-object", p).strip() for p in pfade]
    if ist == neu:
        print(f"{fig}: ist schon neu")
    elif ist == alt:
        for p, kennung in zip(pfade, neu):
            (runde.WURZEL / p).write_bytes(runde.git("cat-file", "blob", kennung, text=False))
        print(f"{fig}: ersetzt")
    else:
        runde.einbauen(fig, [alt, neu])


def main() -> None:
    if sys.argv[1:2] == ["--sammeln"]:
        runde.GANZ = (*runde.GANZ, TREPPE)
        runde.sammeln(sys.argv[2])
        return
    alles = json.loads(runde.ANGABEN.read_text(encoding="utf-8"))
    for fig, (alt, neu) in alles["figuren"].items():
        if not sys.argv[1:] or fig in sys.argv[1:]:
            figur(fig, alt, neu)
    if not sys.argv[1:]:
        for pfad, (alt, neu) in alles["bilder"].items():
            runde.ganzes_bild(pfad, alt, neu)


if __name__ == "__main__":
    main()
