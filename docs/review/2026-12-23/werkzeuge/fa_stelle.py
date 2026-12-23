#!/usr/bin/env python3
"""Prüfer fa: Codestelle mit dem deutschen Wortlaut der dort genannten Textzeilen.

Aufruf:  python3 fa_stelle.py DATEI:ZEILE[:VOR[:NACH]] ...
Zeigt die Zeilen um die Stelle; hinter jeder Text-ID steht der deutsche Text (gekürzt) und, falls
vorhanden, der Eintrag aus den Gesten-Tabellen.
"""
import csv
import glob
import os
import re
import sys

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
with open(os.path.join(WURZEL, "game/lokalisierung/texte.csv"), encoding="utf-8") as f:
    TEXT = {r[0]: r[1] for r in csv.reader(f) if r}
GESTE = {}
for d in glob.glob(os.path.join(WURZEL, "game/skripte/gesten_*.gd")):
    with open(d, encoding="utf-8") as f:
        for m in re.finditer(r"^\s*\"([A-Z0-9_]+)\":\s*\[\"([A-Z0-9]+)\", \"([a-z_0-9]+)\"", f.read(), re.M):
            GESTE[m.group(1)] = f"{m.group(2)}:{m.group(3)}"
for a in sys.argv[1:]:
    t = a.split(":")
    datei, zeile = t[0], int(t[1])
    vor = int(t[2]) if len(t) > 2 else 6
    nach = int(t[3]) if len(t) > 3 else vor
    with open(os.path.join(WURZEL, datei), encoding="utf-8") as f:
        z = f.read().split("\n")
    print(f"--- {datei}:{zeile}")
    for i in range(max(0, zeile - 1 - vor), min(len(z), zeile + nach)):
        s = z[i].strip()
        if s in ("", "[", "]", ")", "(", "await (", "Spiel", ". szene("):
            continue
        ids = re.findall(r"\"([A-Z0-9]+_[A-Z0-9]+_[A-Z0-9]+_\d{4}(?:_\d)?)\"", s)
        zusatz = ""
        for k in ids:
            if k in TEXT:
                zusatz += f"  «{TEXT[k][:70]}»"
            if k in GESTE:
                zusatz += f"  [Geste {GESTE[k]}]"
        if ids and not zusatz:
            zusatz = "  (kein Text)"
        if ids:
            s = " ".join(ids)
        print(f"{i + 1:5d} {s[:90]}{zusatz}")
