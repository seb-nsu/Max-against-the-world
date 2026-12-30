#!/usr/bin/env python3
"""Klick-Durchspieltest (AP-24): spielt Prolog bis Finale mit echten Klicks, ohne Testmodus.

Jeder Abschnitt läuft in einem eigenen Godot-Prozess und beginnt mit dem Endstand des vorigen
(`stand holen …` im Hauptmenü, also Laden in einem frischen Prozess). Die Befehle stehen in
game/tests/klickwege/<abschnitt>.txt (Befehlssprache: docs/review/2026-11-21/werkzeuge/liesmich.md,
dazu `erwarte AUSDRUCK`). Mit --proben wird an jedem Kontrollpunkt zusätzlich der vorige Stand in
laufender Sitzung geladen und der Weg bis hierher wiederholt.

Aufruf (aus dem Repo):
  python3 tools/klick_durchspiel.py                    # alle Abschnitte, Tempo 4
  python3 tools/klick_durchspiel.py --proben           # mit Ladeproben (etwa doppelte Laufzeit)
  python3 tools/klick_durchspiel.py --leerlauf         # dazu stumme Strecken in Szenen auflisten
  python3 tools/klick_durchspiel.py welt-2             # nur ein Abschnitt (Anfangsstand aus game/tests/klickwege/anfang/)
  python3 tools/klick_durchspiel.py --anfang-sichern   # Endstände als feste Anfangsstände ablegen (WF-19)
  python3 tools/klick_durchspiel.py --liste            # Abschnitte als JSON (GitHub Actions: durchspielen.yml)

In GitHub Actions läuft jeder Abschnitt als eigener Job nebeneinander (Anfang aus game/tests/klickwege/anfang/):
nachts, von Hand und bei PRs, die die Klickwege oder die Fernsteuerung ändern. Ein neuer Abschnitt in
ABSCHNITTE (mit Anfangsstand in anfang/) kommt dort von selbst dazu.

Godot: Umgebungsvariable GODOT_BIN oder `godot` im PATH. Unter Windows startet das Fenster außerhalb
des Bildschirms (CQ_FENSTER=aus), unter Linux ohne Bildschirm (--headless).
Ergebnis: Ordner (Vorgabe: <temp>/cq-klicktest/) mit verlauf.txt je Abschnitt; Rückgabe 0 = bestanden.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pfade import godot_finden  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
SPIEL = REPO / "game"
WEGE = SPIEL / "tests" / "klickwege"
ANFANG = WEGE / "anfang"

# Abschnitt -> (Kontrollpunkt am Anfang oder None für „Neues Spiel“, Kontrollpunkt am Ende)
ABSCHNITTE = {
    "prolog": (None, "prolog_ende"),
    "welt-1": ("prolog_ende", "welt1_ende"),
    "welt-2": ("welt1_ende", "welt2_ende"),
    "welt-3": ("welt2_ende", "welt3_ende"),
    "welt-4": ("welt3_ende", "welt4_ende"),
    # Das Finale endet im Abspann und Hauptmenü, ohne eigenen Endstand (finale.txt legt nur Zwischenstände an)
    "finale": ("welt4_ende", "finale_ende"),
}


def godot_bin() -> str:
    g = godot_finden()
    if not g:
        sys.exit("Godot nicht gefunden: GODOT_BIN setzen oder godot in den PATH legen")
    return g


def lauf(abschnitt: str, ordner: Path, args) -> bool:
    if ordner.exists():
        shutil.rmtree(ordner)
    ordner.parent.mkdir(parents=True, exist_ok=True)
    (ordner / "staende").mkdir(parents=True)
    start, _ende = ABSCHNITTE.get(abschnitt, (None, None))
    # Alle bekannten Stände bereitlegen (Funde holen Kontrollpunkte aus früheren Läufen)
    for quelle in list(ANFANG.glob("*.json")) + list((args.ziel / "staende").glob("*.json")):
        shutil.copy(quelle, ordner / "staende" / quelle.name)
    if start:
        quelle = args.ziel / "staende" / f"{start}.json"
        if not quelle.exists():
            quelle = ANFANG / f"{start}.json"
        if not quelle.exists():
            print(f"FEHLER {abschnitt}: Anfangsstand {start} fehlt (erst den vorigen Abschnitt spielen)")
            return False
        shutil.copy(quelle, ordner / "staende" / f"{start}.json")
    cmd = [godot_bin(), "--path", str(SPIEL), "--audio-driver", "Dummy"]
    env = dict(os.environ)
    if sys.platform.startswith("linux") and not args.bild:
        cmd.insert(1, "--headless")
    else:
        env["CQ_FENSTER"] = "aus"
        cmd += ["--position", "6000,3000"]
    cmd += ["-s", "res://tests/werkzeuge/fernsteuerung.gd", "--", str(ordner),
            f"datei={abschnitt}.txt", f"tempo={args.tempo}", "frisch", f"lauf=klicktest-{abschnitt.replace('/', '-')}"]
    if args.proben:
        cmd.append("proben")
    if args.leerlauf:
        cmd.append("leerlauf")
    t0 = time.time()
    with open(ordner / "godot.log", "w", encoding="utf-8") as log:
        try:
            r = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, env=env, timeout=args.zeit)
            code = r.returncode
        except subprocess.TimeoutExpired:
            code = -1
    dauer = time.time() - t0
    verlauf = ordner / "verlauf.txt"
    zeilen = verlauf.read_text(encoding="utf-8").splitlines() if verlauf.exists() else []
    ergebnis = [z for z in zeilen if z.startswith("== ERGEBNIS") or z.startswith("   ")]
    print(f"{abschnitt}: {'bestanden' if code == 0 else 'FEHLER'} ({dauer:.0f} s, Protokoll {verlauf})")
    for z in ergebnis[1:] if code != 0 else []:
        print("  " + z.strip())
    if code == -1:
        print(f"  Zeitüberschreitung nach {args.zeit} s")
    if args.leerlauf:
        log = (ordner / "godot.log").read_text(encoding="utf-8", errors="replace").splitlines()
        strecken = [z.split("\t")[1:] for z in log if z.startswith("LEERLAUF\t")]
        for s in sorted(strecken, key=lambda s: -float(s[0])):
            print(f"  {s[0]:>5} s stumm, davon {s[1]} s ohne Bewegung: {s[2]}, {s[3]} bis {s[4]} {s[5]}")
    # Kontrollpunkte für den nächsten Abschnitt und die Proben einsammeln
    (args.ziel / "staende").mkdir(parents=True, exist_ok=True)
    for f in (ordner / "staende").glob("*.json"):
        shutil.copy(f, args.ziel / "staende" / f.name)
    return code == 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("abschnitte", nargs="*", default=list(ABSCHNITTE),
                   help="prolog welt-1 welt-2 welt-3 welt-4 finale, oder ein Fund wie funde/r5-w1-44 (Datei unter game/tests/klickwege/)")
    p.add_argument("--proben", action="store_true", help="an jedem Kontrollpunkt älteren Stand laden und Weg wiederholen")
    p.add_argument("--leerlauf", action="store_true", help="stumme Strecken in Szenen auflisten (ab 2,5 s)")
    p.add_argument("--tempo", type=float, default=4.0)
    p.add_argument("--zeit", type=int, default=3600, help="Höchstdauer je Abschnitt in Sekunden")
    p.add_argument("--ziel", type=Path, default=Path(tempfile.gettempdir()) / "cq-klicktest")
    p.add_argument("--bild", action="store_true", help="unter Linux mit Bildschirm (für Fotos, xvfb-run)")
    p.add_argument("--weiter", action="store_true", help="nach einem Fehler mit dem nächsten Abschnitt weitermachen")
    p.add_argument("--liste", action="store_true", help="Abschnitte als JSON-Liste ausgeben (Matrix in durchspielen.yml)")
    p.add_argument("--anfang-sichern", action="store_true",
                   help="Endstände nach game/tests/klickwege/anfang/ kopieren (feste Anfangsstände, WF-19)")
    args = p.parse_args()
    if args.liste:
        import json
        print(json.dumps(list(ABSCHNITTE)))
        return 0
    unbekannt = [a for a in args.abschnitte if a not in ABSCHNITTE and not (WEGE / f"{a}.txt").exists()]
    if unbekannt:
        p.error("unbekannter Abschnitt: " + ", ".join(unbekannt))
    args.ziel.mkdir(parents=True, exist_ok=True)
    alles_gut = True
    for a in args.abschnitte:
        ok = lauf(a, args.ziel / a, args)
        alles_gut &= ok
        if ok and args.anfang_sichern and a in ABSCHNITTE:
            ende = args.ziel / "staende" / f"{ABSCHNITTE[a][1]}.json"
            if ende.exists():
                ANFANG.mkdir(parents=True, exist_ok=True)
                shutil.copy(ende, ANFANG / ende.name)
        if not ok and not args.weiter:
            break
    print("Klick-Durchspieltest:", "bestanden" if alles_gut else "nicht bestanden")
    return 0 if alles_gut else 1


if __name__ == "__main__":
    sys.exit(main())
