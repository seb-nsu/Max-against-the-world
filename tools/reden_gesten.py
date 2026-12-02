#!/usr/bin/env python3
"""Redegesten für Welt 1 und 2 auswählen (AP-02, Review 21.11.: R5-AN-11).

Seit tools/reden_mund.py reden die Menschen der Welten 1 und 2 mit dem Mund; das alte Ganzkörper-Reden liegt als
`reden_pose` im Sheet. Wie bei Max (gesten-regie.md, Regel vom 17.11.) und in Welt 3 (W3-09) kommt die Geste nur
gezielt: grob jede fünfte Zeile einer Figur, bevorzugt Ausrufe („!“), dann die längsten Sätze, nie zwei Zeilen
derselben Figur direkt hintereinander, nie eine Zeile, die schon eine Geste hat.

Das Werkzeug schreibt den Block zwischen `# <reden_pose>` und `# </reden_pose>` in der Tabelle ZEILE von
game/skripte/gesten_welt_1.gd und gesten_welt_2.gd neu; der Rest der Tabellen bleibt Handarbeit.

Aufruf:  python3 tools/reden_gesten.py            Blöcke schreiben
         python3 tools/reden_gesten.py --pruefen  nur prüfen, ob sie aktuell sind (Rückgabe 1 sonst)
"""
import csv
import json
import math
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
ANTEIL = 5          # jede fünfte Zeile
ANFANG, ENDE = "\t# <reden_pose>", "\t# </reden_pose>"
WELTEN = {"welt-1": ("W1_", "gesten_welt_1.gd"), "welt-2": ("W2_", "gesten_welt_2.gd")}


def texte():
    with open(SPIEL / "lokalisierung/texte.csv", encoding="utf-8") as f:
        return {r["keys"]: r["de"] for r in csv.DictReader(f)}


def belegte_zeilen():
    ids = set()
    for p in (SPIEL / "skripte").glob("gesten_*.gd"):
        t = p.read_text(encoding="utf-8")
        t = re.sub(re.escape(ANFANG) + r".*?" + re.escape(ENDE), "", t, flags=re.S)
        ids |= set(re.findall(r'^\s*"([A-Z0-9_]+)":\s*\[', t, re.M))
    return ids


def auswahl(ab, praefix, tx, belegt):
    raum = json.loads((SPIEL / f"daten/raeume/{ab}.json").read_text(encoding="utf-8"))
    figuren = {f["kuerzel"]: f["id"] for f in raum.get("figuren", []) if f.get("kuerzel")}
    je_figur = {}
    for key in tx:
        m = re.fullmatch(praefix + r"([A-Z0-9]+)_([A-Z0-9]+)_(\d{4})", key)
        if not m or m.group(2) not in figuren:
            continue
        fid = figuren[m.group(2)]
        pfad = SPIEL / f"daten/figuren/{fid}.json"
        if not pfad.exists() or "reden_pose" not in json.loads(pfad.read_text())["animationen"]:
            continue
        je_figur.setdefault(m.group(2), []).append(key)
    gewaehlt = []
    for kz, keys in sorted(je_figur.items()):
        keys.sort()
        ziel = max(1, math.ceil(len(keys) / ANTEIL))
        frei = [k for k in keys if k not in belegt]
        # Ausrufe zuerst, dann lange Sätze; Text samt Folgeblasen (_2, _3 …)
        def text(k):
            return " ".join(v for kk, v in tx.items() if kk == k or kk.startswith(k + "_"))
        rang = sorted(frei, key=lambda k: (-text(k).count("!"), -len(text(k)), k))
        wahl = []
        for k in rang:
            i = keys.index(k)
            if any(abs(keys.index(w) - i) <= 1 for w in wahl):
                continue
            wahl.append(k)
            if len(wahl) >= ziel:
                break
        gewaehlt += [(k, kz, text(k)) for k in sorted(wahl)]
    return gewaehlt


def block(gewaehlt):
    zeilen = [ANFANG + " Redegesten aus tools/reden_gesten.py (AP-02), nicht von Hand ändern"]
    for k, kz, t in gewaehlt:
        kurz = t if len(t) <= 40 else t[:39] + "…"
        zeilen.append(f'\t"{k}": ["{kz}", "reden_pose", "statt_talk"],  # {kurz}')
    zeilen.append(ENDE)
    return "\n".join(zeilen)


def main():
    pruefen = "--pruefen" in sys.argv
    tx, belegt, fehler = texte(), belegte_zeilen(), 0
    for ab, (praefix, datei) in WELTEN.items():
        p = SPIEL / "skripte" / datei
        alt = p.read_text(encoding="utf-8")
        neu_block = block(auswahl(ab, praefix, tx, belegt))
        if ANFANG in alt:
            neu = re.sub(re.escape(ANFANG) + r".*?" + re.escape(ENDE), lambda _: neu_block, alt, flags=re.S)
        else:
            i = alt.index("\n}\n", alt.index("const ZEILE"))
            neu = alt[:i] + "\n" + neu_block + alt[i:]
        if neu != alt:
            if pruefen:
                print(f"{datei}: Redegesten nicht aktuell (python3 tools/reden_gesten.py)")
                fehler += 1
            else:
                p.write_text(neu, encoding="utf-8")
        print(f"{datei}: {neu_block.count('reden_pose')} Redegesten")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
