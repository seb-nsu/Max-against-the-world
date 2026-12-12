"""Nachschlagen: aktuelle DE/EN-Zeile aus den Paket-CSVs und Codex-Befund zur selben ID.
Aufruf: py -I nachschlagen.py ID [ID ...]   (auch Präfixe wie W1_TAV_PIX_11 erlaubt)"""
import csv, glob, sys
from pathlib import Path

basis = Path(r"E:\Codex\2026-12-11\pruefpaket-max")
zeilen = []
for f in sorted(glob.glob(str(basis / "pruefpaket" / "4_sprache" / "*.csv"))):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        zeilen.append((r["id"], r.get("sprecher", ""), r.get("de", ""), r.get("en", "")))
codex = (basis / "pruefpaket" / "ergebnisse" / "auftrag_4.md").read_text(encoding="utf-8").splitlines()
sys.stdout.reconfigure(encoding="utf-8")
for frage in sys.argv[1:]:
    treffer = [z for z in zeilen if z[0] == frage] or [z for z in zeilen if z[0].startswith(frage)]
    if not treffer:
        print(f"## {frage}: NICHT IN DEN CSVs")
    for i, sp, de, en in treffer[:12]:
        print(f"## {i} ({sp})\nDE: {de}\nEN: {en}")
        cx = [c for c in codex if f"`{i}`" in c and any(f"| {s} |" in c for s in ("hoch", "mittel", "niedrig"))]
        for c in cx:
            print("CODEX-FUND: " + c.strip()[:700])
        if not cx:
            print("CODEX-FUND: keiner")
    print()
