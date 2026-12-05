#!/usr/bin/env python3
"""GDScript-Prüfung mit gdtoolkit (gdlint, gdformat), Regeln in gdlintrc im Repo-Wurzelverzeichnis.

Aufruf aus dem Repo-Wurzelverzeichnis:
  python3 tools/gd_pruefen.py            # berichten: neue gdlint-Funde gegenüber der Grundlinie
  python3 tools/gd_pruefen.py --streng   # wie oben, aber Rückgabe 1 bei neuen Funden
  python3 tools/gd_pruefen.py --basis    # Grundlinie tools/gd_pruefen_basis.json neu schreiben
  python3 tools/gd_pruefen.py --liste    # alle Funde ausgeben, nicht nur neue

Hintergrund (04.12.2026): Der Code hatte beim Einbau rund 400 gdlint-Funde (meist lange Zeilen und
Leerzeichen am Zeilenende). Die stehen in der Grundlinie; gemeldet wird nur, was neu dazukommt.
gdformat wird nur geprüft (--check), nie angewendet, damit offene Zweige nicht kollidieren.
Ohne installiertes gdtoolkit (pip install -r tools/anforderungen-entwicklung.txt) meldet das
Skript nur einen Hinweis und gibt 0 zurück.
"""
import json
import re
import importlib.util
import subprocess
import sys
from collections import Counter
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
BASIS = WURZEL / "tools" / "gd_pruefen_basis.json"
# Fremde Addons prüfen wir nicht (eigener Stil, Updates ersetzen sie ganz)
FREMDE_ADDONS = {"popochiu", "gdUnit4", "AsepriteWizard", "godot_ai"}
FUND = re.compile(r"^(?:\./)?(?P<datei>.+?\.gd):(?P<zeile>\d+): Error: (?P<text>.*) \((?P<regel>[a-z-]+)\)$")


def gd_dateien() -> list[str]:
    dateien = []
    for p in sorted(SPIEL.rglob("*.gd")):
        teile = p.relative_to(SPIEL).parts
        if ".godot" in teile or teile[:1] == ("addons",) and teile[1] in FREMDE_ADDONS:
            continue
        if teile[:1] == ("tests",) and len(teile) == 2 and teile[1].startswith("_"):
            continue   # persönliche Arbeitskopien, nicht eingecheckt (.gitignore game/tests/_*)
        dateien.append(p.relative_to(SPIEL).as_posix())
    return dateien


def gdlint_laufen(dateien: list[str]) -> tuple[list[dict], list[str]]:
    """Gibt (Funde, nicht lesbare Dateien) zurück. Läuft dateiweise in Paketen, damit eine nicht
    lesbare Datei die übrigen nicht verdeckt."""
    funde, unlesbar = [], []
    for i in range(0, len(dateien), 200):
        paket = dateien[i:i + 200]
        r = subprocess.run([sys.executable, "-m", "gdtoolkit.linter", *paket], cwd=SPIEL, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        for zeile in (r.stdout + r.stderr).splitlines():
            m = FUND.match(zeile.strip())
            if m:
                funde.append(m.groupdict())
            elif zeile.endswith(".gd:") and not zeile.startswith(" "):
                unlesbar.append(zeile[:-1].removeprefix("./"))
    return funde, sorted(set(unlesbar))


def zaehlen(funde: list[dict]) -> Counter:
    return Counter(f"{f['datei']}|{f['regel']}" for f in funde)


def main() -> int:
    if importlib.util.find_spec("gdtoolkit") is None:
        print("Hinweis: gdtoolkit fehlt, GDScript-Prüfung übersprungen "
              "(pip install -r tools/anforderungen-entwicklung.txt)")
        return 0
    dateien = gd_dateien()
    funde, unlesbar = gdlint_laufen(dateien)
    jetzt = zaehlen(funde)

    if "--basis" in sys.argv:
        BASIS.write_text(json.dumps({"funde": dict(sorted(jetzt.items())), "unlesbar": unlesbar},
                                    ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"Grundlinie geschrieben: {sum(jetzt.values())} Funde, {len(unlesbar)} nicht lesbar")
        return 0

    basis = json.loads(BASIS.read_text(encoding="utf-8")) if BASIS.exists() else {"funde": {}, "unlesbar": []}
    alt = Counter(basis["funde"])
    neu_schluessel = {k for k in jetzt if jetzt[k] > alt.get(k, 0)}
    neue = [f for f in funde if f"{f['datei']}|{f['regel']}" in neu_schluessel]
    neu_unlesbar = [d for d in unlesbar if d not in basis["unlesbar"]]

    zeigen = funde if "--liste" in sys.argv else neue
    for f in zeigen:
        print(f"game/{f['datei']}:{f['zeile']}: {f['text']} ({f['regel']})")
    for d in neu_unlesbar:
        print(f"game/{d}: gdlint kann die Datei nicht lesen")

    umformat = 0
    for i in range(0, len(dateien), 200):   # in Paketen: Windows begrenzt die Kommandozeile (WinError 206)
        fmt = subprocess.run([sys.executable, "-m", "gdtoolkit.formatter", "--check", *dateien[i:i + 200]], cwd=SPIEL,
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        umformat += sum(1 for z in (fmt.stdout + fmt.stderr).splitlines() if z.startswith("would reformat"))
    regeln = Counter(f["regel"] for f in funde)
    print(f"gdlint: {len(dateien)} Dateien, {len(funde)} Funde ({', '.join(f'{r} {n}' for r, n in regeln.most_common())}), "
          f"davon neu gegenüber der Grundlinie: {sum(jetzt[k] - alt.get(k, 0) for k in neu_schluessel)}; "
          f"nicht lesbar: {len(unlesbar)}")
    print(f"gdformat --check: {umformat} Dateien würden umformatiert (nur Bericht, nichts geändert)")
    if "--streng" in sys.argv and (neue or neu_unlesbar or umformat):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
