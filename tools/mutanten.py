#!/usr/bin/env python3
"""Taugen die Tests etwas? Absichtlich falschen Code einschalten und sehen, ob ein Test anschlägt.

Jeder Mutant ersetzt eine Stelle einer wichtigen Regel durch eine kaputte Fassung (zum Beispiel fehlt die Grenze
„nie hinter Linie eins“). Danach läuft der Test, der diese Regel schützen soll. Schlägt er an, ist der Mutant
„gefangen“, sonst „übersehen“: Der Test beweist dann nichts über diese Stelle. Die Datei wird danach immer
zurückgeschrieben, auch bei Abbruch.

Gedanke aus cranebeaker/coop-anything, `tools/mutants` (Commit 0d47b39, MIT): eine Tabelle Mutant → Test,
erst ein Lauf ohne Mutant, dann jeder Mutant einzeln. Dort sitzt der Mutant hinter einem Schalter im Code; hier
wird die Stelle nur für die Dauer des Tests ersetzt, damit im ausgelieferten Spiel nichts davon steht. Neu
geschrieben, kein Code übernommen.

Aufruf:  python3 tools/mutanten.py            alle Mutanten (je Lauf einige Sekunden, braucht Godot)
         python3 tools/mutanten.py --liste    nur die Tabelle zeigen
         python3 tools/mutanten.py --nur M2   einzelne Mutanten
Rückgabe 0, wenn der Lauf ohne Mutant grün ist und jeder Mutant gefangen wird.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent

# Name -> (Regel, Datei, alte Stelle, kaputte Fassung, Godot-Test aus tools/godot_tests.py)
MUTANTEN: dict[str, tuple[str, str, str, str, str]] = {
    "M1": (
        "Spielstand aus neuerer Version wird nicht geladen",
        "game/skripte/cq_save_load.gd",
        '\t# Spielstand aus einer neueren Spielversion: nicht anwenden, sonst gehen Daten verloren\n'
        '\tif int(d.get("version", 0)) > VERSION:',
        '\t# Spielstand aus einer neueren Spielversion: nicht anwenden, sonst gehen Daten verloren\n'
        '\tif false and int(d.get("version", 0)) > VERSION:',
        "einheit",
    ),
    "M2": (
        "Rede-Ringen: nie hinter Linie eins",
        "game/skripte/minispiele/rede_ringen.gd",
        "\tlinie = maxi(1, linie - 1)",
        "\tlinie = linie - 1",
        "einheit",
    ),
    "M3": (
        "Beinfaktor bleibt zwischen BEINE_MIN und BEINE_MAX (Füße rutschen nicht, Gang verzerrt nicht)",
        "game/skripte/objekte/cq_figur.gd",
        "\t\ttempo / natuerlich,\n\t\tBEINE_MIN,",
        "\t\ttempo / natuerlich,\n\t\t0.0,",
        "einheit",
    ),
}


def test_laufen(name: str) -> bool:
    r = subprocess.run(
        [sys.executable, str(WURZEL / "tools" / "godot_tests.py"), "--nur", name],
        cwd=WURZEL, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return r.returncode == 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--liste", action="store_true")
    ap.add_argument("--nur", nargs="*")
    arg = ap.parse_args()
    wahl = arg.nur or list(MUTANTEN)
    if arg.liste:
        for k in wahl:
            print(f"{k}  {MUTANTEN[k][0]}  ({MUTANTEN[k][1]}, Test {MUTANTEN[k][4]})")
        return 0
    tests = sorted({MUTANTEN[k][4] for k in wahl})
    for t in tests:
        if not test_laufen(t):
            print(f"Lauf ohne Mutant schlägt schon fehl: {t}. Erst das beheben.")
            return 2
    print("Lauf ohne Mutant: grün")
    uebersehen = []
    for k in wahl:
        regel, datei, alt, neu, test = MUTANTEN[k]
        pfad = WURZEL / datei
        original = pfad.read_bytes()
        text = original.decode("utf-8")
        if "\r\n" in text:  # Windows-Klon mit autocrlf
            alt, neu = alt.replace("\n", "\r\n"), neu.replace("\n", "\r\n")
        if text.count(alt) != 1:
            print(f"{k}: Stelle nicht genau einmal gefunden in {datei}, Tabelle anpassen")
            uebersehen.append(k)
            continue
        try:
            pfad.write_bytes(text.replace(alt, neu).encode("utf-8"))
            gefangen = not test_laufen(test)
        finally:
            pfad.write_bytes(original)
        print(f"{k}: {'gefangen ' if gefangen else 'ÜBERSEHEN'}  {regel}")
        if not gefangen:
            uebersehen.append(k)
    if uebersehen:
        print(f"Übersehen: {', '.join(uebersehen)}. Für diese Regeln fehlt ein Test.")
    return 1 if uebersehen else 0


if __name__ == "__main__":
    sys.exit(main())
