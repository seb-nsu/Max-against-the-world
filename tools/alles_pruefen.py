#!/usr/bin/env python3
"""Führt lokal genau die Dokument-Prüfungen aus, die GitHub Actions im Job „dokumente“ fährt
(.github/workflows/pruefen.yml). Vor jedem Commit statt nur tools/pruefen.py.

Aufruf aus dem Repo-Wurzelverzeichnis:
  python3 tools/alles_pruefen.py            # nur prüfen, Rückgabe 1 bei einem Fehler
  python3 tools/alles_pruefen.py --erzeugen # erzeugte Dateien vorher neu schreiben

Hintergrund (Review 17.11., WF-08): Dreimal war die CI rot, nur weil erzeugte Dateien (Prompts,
Bauplan) veraltet waren; lokal lief bis dahin nur pruefen.py.
"""
import os
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
PY = sys.executable

# (Werkzeug, erzeugt Dateien und kennt --pruefen)
SCHRITTE = [
    ("pruefen.py", False),
    ("diagramme.py", True),
    ("skript_export.py", True),
    ("spieldaten.py", True),
    ("godot_raeume.py", True),
    ("audio_liste.py", True),
    ("abdeckung.py", True),
    ("prompts_zusammensetzen.py", True),
    ("reden_gesten.py", True),
    ("hintergrund_rede.py", True),      # 10.12.: Cicero redet auf der Agora im Hintergrund weiter
    ("schritt.py", True),               # Review 21.11., AP-03: Schrittweite je Gang          # Review 21.11., AP-02: Redegesten Welt 1 und 2
    ("stand_masse.py", True),           # 9.12.: Atmen und Kontaktschatten (game/daten/figuren_stand.json)
    ("gesten_pruefen.py", False),
    ("grafik_fundstellen.py", False),   # Review 20.11., AP-05: Welt-3-Grafik ohne Aufruf
    ("vertonung.py", False),            # Stimmen-Zuordnung, Sprechanweisungen, veraltete Aufnahmen
    ("kaesemann_pruefen.py", False),    # 04.12.: Käsemaske sitzt auf Max' Gesicht
    ("umriss_pruefen.py", False),       # 1.1.2027: Pulli, Hose, Haar und Haut von Max überall mit Umriss
    ("raumfarben.py", True),            # Codex-Tiefenreview 05.12. (E6): Zustandsbilder in den Farben des Grundbilds
    ("shot_status.py", True),           # Review 21.11., WF-13: Zusammenfassung der Shot-Liste
    ("ki_protokoll.py", True),           # Review 21.11., WF-12 (AP-25): Freigaben-Datei und Selbsttest
    ("lizenzen_beilegen.py", True),     # CX-4: Lizenztexte für den Reiter „Lizenzen“ (game/daten/lizenzen.json)
    ("mund_kurve.py", True),            # Lippensync Stufe 1: Kurve je Aufnahme (game/daten/mund), braucht ffmpeg
    ("gd_pruefen.py", False),            # GDScript-Stil (gdtoolkit) mit --streng: neue Funde und Umformatierungen brechen ab
]

# Schritte, die mit --streng laufen (gdtoolkit-Prüfung gegen die Grundlinie und gdformat).
STRENG = {"gd_pruefen.py"}
HINWEISE: list[str] = []


def main() -> int:
    erzeugen = "--erzeugen" in sys.argv
    umgebung = dict(os.environ, PYTHONIOENCODING="utf-8")
    fehler = []
    for werkzeug, erzeugt in SCHRITTE:
        if erzeugen and erzeugt:
            subprocess.run([PY, f"tools/{werkzeug}"], cwd=WURZEL, env=umgebung,
                           stdout=subprocess.DEVNULL)
        befehl = [PY, f"tools/{werkzeug}"] + (["--pruefen"] if erzeugt else []) + (["--streng"] if werkzeug in STRENG else [])
        r = subprocess.run(befehl, cwd=WURZEL, env=umgebung, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        status = "ok" if r.returncode == 0 else "FEHLER"
        print(f"{status:7} {werkzeug}")
        if r.returncode != 0:
            fehler.append(werkzeug)
            print("\n".join((r.stdout + r.stderr).strip().splitlines()[-15:]))
    for werkzeug in HINWEISE:
        r = subprocess.run([PY, f"tools/{werkzeug}"], cwd=WURZEL, env=umgebung, capture_output=True,
                           text=True, encoding="utf-8", errors="replace")
        print(f"Hinweis {werkzeug}")
        print("\n".join("        " + z for z in (r.stdout + r.stderr).strip().splitlines()[-12:]))
    if erzeugen:
        print("Hinweis: godot_raeume.py schreibt unter Windows alle Platzhalter neu; nur die "
              "betroffenen behalten (git checkout -- game/grafik/platzhalter).")
    print(f"\n{len(fehler)} von {len(SCHRITTE)} Prüfungen fehlgeschlagen" if fehler else "\nAlle Prüfungen bestanden")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
