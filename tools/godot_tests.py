#!/usr/bin/env python3
"""Alle Godot-Tests an einer Stelle: dieselbe Liste für den PC, die Cloud und GitHub Actions.

Vorher stand die Liste dreimal da (pruefen.yml, testbuild.yml, Doku) und lief in der CI 19 Minuten
am Stück. Jetzt gibt es drei Gruppen, die die CI nebeneinander startet (Job „godot“ wartet auf alle):

  schnell  Regeln kompilieren, GdUnit4-Einheitstests, Prolog-Durchlauf im Testmodus, Telemetrie  (~5 min)
  welten   Welt 2–4, Finale, Hilfe-Pfote, Ansehen, Menüs, Minispiele, Ton, Schalter, Speichern  (~6 min)
  echt     Prolog-Durchlauf mit echten Sprechblasen und Wegen (ohne Testmodus)                  (~9 min)

Aufruf aus dem Repo-Wurzelverzeichnis:
  python3 tools/godot_tests.py                    # alle Gruppen nacheinander (~20 min)
  python3 tools/godot_tests.py schnell welten     # nur diese Gruppen
  python3 tools/godot_tests.py --nur welt_3_anspiel ton   # einzelne Tests (Name ohne .gd)
  python3 tools/godot_tests.py --liste            # Gruppen und Tests anzeigen

Godot: GODOT_BIN, sonst Suchpfad (tools/pfade.py). Ein frischer Klon wird vorher importiert.
Der Klick-Durchspieltest (echte Klicks, Prolog bis Welt 3) läuft getrennt: tools/klick_durchspiel.py.
Rückgabe 0 = alle bestanden.
"""
from __future__ import annotations

import argparse
import glob
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pfade import godot_finden  # noqa: E402

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"

# Name -> (Gruppe, Höchstdauer in s, Zusatzargumente nach "--", Beschreibung)
TESTS: dict[str, tuple[str, int, list[str], str]] = {
    "regeln_laden": ("schnell", 200, [], "Regeln aller Welten kompilieren"),
    "einheit": ("schnell", 300, [], "GdUnit4-Einheitstests (game/tests/einheit)"),
    "prolog_durchlauf": ("schnell", 600, [], "Prolog und Welt 1 im Testmodus"),
    "telemetrie": ("schnell", 60, [], "Telemetrie-Protokoll aus dem Prolog-Durchlauf auswerten"),
    "welt_2_anspiel": ("welten", 300, [], "Welt 2 anspielen (Testmodus)"),
    "welt_3_anspiel": ("welten", 400, [], "Welt 3 anspielen (Testmodus)"),
    "welt_4_anspiel": ("welten", 300, [], "Welt 4 anspielen (Testmodus)"),
    "finale_anspiel": ("welten", 300, [], "Finale anspielen (Testmodus)"),
    "hinweise_welten": ("welten", 300, [], "Hilfe-Pfote über zwei Welten"),
    "ansehen_zustand": ("welten", 300, [], "Ansehen-Zeilen mit Zustand (Rechtsklick)"),
    "menues": ("welten", 300, [], "Menüs, Optionen und Audio-Gerüst"),
    "minispiele": ("welten", 300, [], "Minispiele mit echten Knöpfen"),
    "ton": ("welten", 300, [], "Geräusche, Atmosphäre und Stücke an ihren Einsatzstellen"),
    "schalter": ("welten", 300, [], "Untertitel, Wackeln aus, Farbenblind-Hilfe, Symbolschrift"),
    "speichern_laden": ("welten", 300, [], "Speichern und Laden"),
    "prolog_echt": ("echt", 1200, ["--echt"], "Prolog-Durchlauf mit echten Sprechblasen und Wegen"),
}
GRUPPEN = ["schnell", "welten", "echt"]


def telemetrie_ordner() -> list[str]:
    """Ablage von user:// je System (Godot: app_userdata/<Projektname>)."""
    if sys.platform == "win32":
        basis = Path(os.environ.get("APPDATA", "")) / "Godot" / "app_userdata"
    else:
        basis = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share")) / "godot" / "app_userdata"
    return glob.glob(str(basis / "*" / "test_telemetrie"))


def befehl(godot: str, name: str) -> tuple[list[str], dict]:
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    if name == "einheit":
        return [sys.executable, str(WURZEL / "tools" / "einheitstests.py")], dict(env, GODOT_BIN=godot)
    if name == "telemetrie":
        return [sys.executable, str(WURZEL / "tools" / "telemetrie_auswertung.py"), *telemetrie_ordner(),
                "--mit-tests"], env
    skript = "prolog_durchlauf" if name == "prolog_echt" else name
    if name == "prolog_durchlauf":
        env["CQ_TELEMETRIE_BEHALTEN"] = "1"   # Protokoll für den Schritt „telemetrie“
    zusatz = TESTS[name][2]
    return [godot, "--headless", "--path", str(SPIEL), "-s", f"res://tests/{skript}.gd",
            *(["--", *zusatz] if zusatz else [])], env


def importieren(godot: str) -> None:
    if (SPIEL / ".godot" / "global_script_class_cache.cfg").exists():
        return
    print("Erster Import (meldet Fehler, bis der Klassen-Cache steht) …", flush=True)
    for _ in range(2):
        subprocess.run([godot, "--headless", "--path", str(SPIEL), "--import"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("gruppen", nargs="*", help="schnell, welten, echt (Vorgabe: alle)")
    p.add_argument("--nur", nargs="+", metavar="TEST", choices=list(TESTS), help="nur diese Tests")
    p.add_argument("--liste", action="store_true", help="Gruppen und Tests anzeigen")
    p.add_argument("--weiter", action="store_true", help="nach einem Fehler die übrigen Tests trotzdem laufen lassen")
    args = p.parse_args()
    if args.liste:
        for g in GRUPPEN:
            print(g)
            for n, (gr, zeit, _z, text) in TESTS.items():
                if gr == g:
                    print(f"  {n:18} {text} (höchstens {zeit} s)")
        return 0
    if unbekannt := [g for g in args.gruppen if g not in GRUPPEN]:
        p.error("unbekannte Gruppe: " + ", ".join(unbekannt))
    gruppen = args.gruppen or GRUPPEN
    namen = args.nur or [n for n, t in TESTS.items() if t[0] in gruppen]
    if "telemetrie" in namen and "prolog_durchlauf" not in namen:
        namen.remove("telemetrie")   # braucht das Protokoll aus dem Prolog-Durchlauf
    godot = godot_finden()
    if not godot:
        print("Godot nicht gefunden: GODOT_BIN setzen oder godot in den Suchpfad legen (docs/entwicklerwerkzeuge.md)")
        return 2
    importieren(godot)
    in_ci = os.environ.get("GITHUB_ACTIONS") == "true"
    logs = Path(tempfile.gettempdir()) / "cq-godot-tests"
    logs.mkdir(exist_ok=True)
    ergebnisse: list[tuple[str, bool, float]] = []
    for name in namen:
        cmd, env = befehl(godot, name)
        log = logs / f"{name}.log"
        print(f"== {name}: {TESTS[name][3]}", flush=True)
        t0 = time.time()
        with open(log, "w", encoding="utf-8", errors="replace") as f:
            try:
                ok = subprocess.run(cmd, cwd=WURZEL, env=env, timeout=TESTS[name][1], stdout=f,
                                    stderr=subprocess.STDOUT).returncode == 0
            except subprocess.TimeoutExpired:
                f.write(f"\nZeitüberschreitung nach {TESTS[name][1]} s\n")
                ok = False
        dauer = time.time() - t0
        zeilen = log.read_text(encoding="utf-8", errors="replace").splitlines()
        if in_ci:   # ganze Ausgabe zum Aufklappen, Fehler zusätzlich darunter
            print(f"::group::Ausgabe {name}")
            print("\n".join(zeilen))
            print("::endgroup::")
        print(f"{'ok' if ok else 'FEHLER':7} {name} ({dauer:.0f} s)", flush=True)
        if not ok:
            print("\n".join("        " + z for z in zeilen[-40:]))
            print(f"        ganze Ausgabe: {log}")
        ergebnisse.append((name, ok, dauer))
        if not ok and not args.weiter:
            break
    fehler = [n for n, ok, _d in ergebnisse if not ok]
    gesamt = sum(d for _n, _ok, d in ergebnisse)
    print(f"\n{len(ergebnisse) - len(fehler)} von {len(namen)} Godot-Tests bestanden ({gesamt / 60:.1f} min)")
    if fehler:
        print("Fehlgeschlagen: " + ", ".join(fehler) + "  (erneut: python3 tools/godot_tests.py --nur "
              + " ".join(fehler) + ")")
    return 1 if fehler or len(ergebnisse) < len(namen) else 0


if __name__ == "__main__":
    sys.exit(main())
