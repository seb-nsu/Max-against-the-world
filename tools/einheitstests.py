#!/usr/bin/env python3
"""GdUnit4-Einheitstests unter game/tests/einheit/ kopflos ausführen (Cloud und Windows-PC gleich).

Aufruf aus dem Repo-Wurzelverzeichnis:
  python3 tools/einheitstests.py                       # alle Tests in res://tests/einheit
  python3 tools/einheitstests.py res://tests/einheit/hebel_test.gd

Godot wird über die Umgebungsvariable GODOT_BIN gefunden, sonst über „godot“ im Suchpfad
(Windows: auch godot.exe / Godot_v4.7.2-stable_win64_console.exe). Berichte landen in game/reports/
(nicht eingecheckt). Einrichtung: docs/entwicklerwerkzeuge.md.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
NAMEN = ["godot", "godot4", "Godot_v4.7.2-stable_win64_console.exe", "Godot_v4.7.2-stable_win64.exe"]


def godot_finden() -> str | None:
    if os.environ.get("GODOT_BIN") and Path(os.environ["GODOT_BIN"]).exists():
        return str(Path(os.environ["GODOT_BIN"]).resolve())   # relativ zum Aufrufort
    for name in NAMEN:
        if pfad := shutil.which(name):
            return pfad
    lokal = Path.home() / ".local" / "bin" / "godot"   # Ablage von tools/einrichten.sh
    return str(lokal) if lokal.exists() else None


def main() -> int:
    godot = godot_finden()
    if not godot:
        print("Godot nicht gefunden: GODOT_BIN setzen oder godot in den Suchpfad legen "
              "(docs/entwicklerwerkzeuge.md)")
        return 2
    ziele = [a for a in sys.argv[1:] if a.startswith("res://")] or ["res://tests/einheit"]
    if not (SPIEL / ".godot").exists():
        # Frischer Checkout: erst importieren, sonst kennt Godot die Klassen (class_name) nicht
        for _ in range(2):
            subprocess.run([godot, "--headless", "--path", str(SPIEL), "--import"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Wie addons/gdUnit4/runtest.sh; --remote-debug auf einen freien Port verhindert, dass Godot
    # bei einem Skriptfehler in seinem interaktiven Debugger („debug>“) hängen bleibt.
    befehl = [godot, "--headless", "--path", str(SPIEL), "-s", "-d",
              "--remote-debug", "tcp://127.0.0.1:0", "res://addons/gdUnit4/bin/GdUnitCmdTool.gd",
              "--ignoreHeadlessMode", "-c"]
    for ziel in ziele:
        befehl += ["-a", ziel]
    r = subprocess.run(befehl, cwd=SPIEL)
    # GdUnitCmdTool: 0 bestanden, 100 Fehler, 101 nur Warnungen, 103 Abbruch
    if r.returncode not in (0, 101):
        return 1
    # Wie runtest.sh: Berichtsdateien zusammenführen
    subprocess.run([godot, "--headless", "--path", str(SPIEL), "--quiet", "-s",
                    "res://addons/gdUnit4/bin/GdUnitCopyLog.gd", "-c"], cwd=SPIEL,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
