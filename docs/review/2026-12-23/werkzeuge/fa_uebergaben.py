#!/usr/bin/env python3
"""Prüfer fa: Übergaben (Spiel.geben, Spiel.abgeben und die Kurzformen _geben, _abgeben) ohne
Bewegung in der Nähe.

Aufruf:  python3 fa_uebergaben.py [--alle]

Eine Übergabe gilt als "still", wenn in den FENSTER Zeilen davor und danach weder ein Aufruf einer
Bewegung steht (geste, pose, laufen_zu, hingehen, springen_zu, fliegen_zu, eigene Schritt-Funktion
mit Unterstrich in einer Szenenliste) noch eine der dort genannten Textzeilen in einer Gesten-Tabelle
(gesten_einsatz.gd, gesten_welt_N.gd, gesten_finale.gd) eingetragen ist. Die Liste ist ein
Kandidatenfilter; ob die Stelle eine sichtbare Übergabe braucht, wird von Hand entschieden.
"""
import glob
import os
import re
import sys

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
FENSTER = 5
AUFRUF = re.compile(r"(Spiel\.|\b_)(geben|abgeben)(\.bind)?\(\s*\"?([A-Za-z_0-9\.\"]*)")
BEWEGUNG = re.compile(
    r"\.geste|geste_halten|pose_zeigen|_max_pose|laufen_zu|hingehen|walk_to|springen_zu|fliegen_zu|"
    r"^\s*_[a-z_0-9]+(\.bind\(.*\))?,\s*(#.*)?$"
)
TEXT_ID = re.compile(r"\"([A-Z0-9]+_[A-Z0-9]+_[A-Z0-9]+_\d{4})\"")


def main():
    tabellen = ""
    for d in glob.glob(os.path.join(WURZEL, "game/skripte/gesten_*.gd")):
        with open(d, encoding="utf-8") as f:
            tabellen += f.read()
    mit_geste = set(re.findall(r"^\s*\"([A-Z0-9_]+)\":\s*\[", tabellen, re.M))
    dateien = glob.glob(os.path.join(WURZEL, "game/skripte/*.gd"))
    dateien += glob.glob(os.path.join(WURZEL, "game/game/rooms/**/*.gd"), recursive=True)
    summe = {}
    for d in sorted(dateien):
        rel = os.path.relpath(d, WURZEL)
        if "gesten_" in rel or rel.endswith("spiel.gd"):
            continue
        with open(d, encoding="utf-8") as f:
            z = f.read().split("\n")
        for i, s in enumerate(z):
            m = AUFRUF.search(s)
            if not m or s.strip().startswith(("#", "func ")):
                continue
            um = z[max(0, i - FENSTER) : i] + z[i + 1 : i + FENSTER + 1]
            bewegt = any(BEWEGUNG.search(u) for u in um)
            ids = [t for u in um + [s] for t in TEXT_ID.findall(u)]
            tabelle = [t for t in ids if t in mit_geste]
            schluessel = rel.split("/")[-1]
            summe.setdefault(schluessel, [0, 0])
            summe[schluessel][0] += 1
            if bewegt or tabelle:
                if "--alle" in sys.argv:
                    print(f"bewegt  {rel}:{i + 1}  {m.group(2)} {m.group(4)}")
                continue
            summe[schluessel][1] += 1
            print(f"still   {rel}:{i + 1}  {m.group(2)} {m.group(4)}  Zeilen: {' '.join(ids[:4])}")
    print()
    for k, (alle, still) in sorted(summe.items()):
        if alle:
            print(f"{k}: {still} von {alle} Übergaben ohne Bewegung in der Nähe")


if __name__ == "__main__":
    main()
