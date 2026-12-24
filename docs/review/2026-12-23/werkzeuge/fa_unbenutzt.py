#!/usr/bin/env python3
"""Prüfer fa: Animationen, die im Blatt stehen, deren Name aber nirgends im Code oder in den
Spieldaten als Zeichenkette vorkommt.

Aufruf:  python3 fa_unbenutzt.py

Gesucht wird "name" (mit Anführungszeichen) in game/skripte, game/game, game/oberflaeche und
game/daten (ohne game/daten/figuren). idle, talk, walk und ihre Varianten ruft die Engine selbst auf
(Vorsatz über animation_prefix), sie zählen nicht. Namen, die aus Teilen zusammengesetzt werden
(etwa "lachen_" + teil), findet die Suche nicht: solche Treffer stehen mit "?" am Ende und sind von
Hand zu prüfen.
"""
import glob
import json
import os
import re

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
ENGINE = re.compile(r"^(idle|talk|walk)(_.*)?$|.*_(idle|talk|walk)$")


def quelltext():
    teile = []
    for muster in (
        "game/skripte/**/*.gd",
        "game/game/**/*.gd",
        "game/game/**/*.tscn",
        "game/game/**/*.tres",
        "game/oberflaeche/**/*.gd",
        "game/daten/*.json",
        "game/daten/raeume/*.json",
        "game/daten/**/*.yaml",
    ):
        for d in glob.glob(os.path.join(WURZEL, muster), recursive=True):
            if "/daten/figuren/" in d or d.endswith("figuren_stand.json"):
                continue
            with open(d, encoding="utf-8", errors="replace") as f:
                teile.append(f.read())
    return "\n".join(teile)


def main():
    text = quelltext()
    gesamt = 0
    unbenutzt = 0
    for d in sorted(glob.glob(os.path.join(WURZEL, "game/daten/figuren/*.json"))):
        figur = os.path.basename(d)[:-5]
        with open(d, encoding="utf-8") as f:
            anim = json.load(f).get("animationen", {})
        fehlt = []
        for name, a in anim.items():
            if ENGINE.match(name):
                continue
            gesamt += 1
            if f'"{name}"' in text or f"'{name}'" in text or f"&\"{name}\"" in text:
                continue
            # zusammengesetzte Namen: Vorsatz bis zum letzten Unterstrich als Zeichenkette mit "_"
            vorsatz = name.rsplit("_", 1)[0] + "_" if "_" in name else ""
            unsicher = bool(vorsatz) and (f'"{vorsatz}"' in text or f'"{vorsatz}%' in text)
            bilder = len(a.get("folge", [])) or a.get("bilder", 0)
            fehlt.append(f"{name} ({bilder} Bilder, {a.get('ms', '?')} ms){'?' if unsicher else ''}")
        if fehlt:
            unbenutzt += len(fehlt)
            print(f"{figur}: " + ", ".join(fehlt))
    print(f"\n{unbenutzt} von {gesamt} Animationen (ohne idle, talk, walk) ohne Aufruf")


if __name__ == "__main__":
    main()


def je_figur():
    """Zweiter Durchgang (Aufruf mit --figur): Namen, die mehrere Blätter teilen. Für jede Figur wird
    geprüft, ob eine Codezeile mit "name" (oder die fünf Zeilen davor) ihr Kürzel, ihre ID oder ihren
    Skriptnamen nennt. Treffer sind Kandidaten und von Hand zu prüfen."""
    kuerzel = {}
    for d in glob.glob(os.path.join(WURZEL, "game/daten/welten/*.json")):
        with open(d, encoding="utf-8") as f:
            for fig in json.load(f).get("figuren", []):
                kuerzel.setdefault(fig["id"], set()).add(fig.get("kuerzel", ""))
    zeilen = []
    for muster in ("game/skripte/**/*.gd", "game/game/**/*.gd", "game/oberflaeche/**/*.gd"):
        for d in glob.glob(os.path.join(WURZEL, muster), recursive=True):
            with open(d, encoding="utf-8") as f:
                z = f.read().split("\n")
            for i, s in enumerate(z):
                zeilen.append((s, "\n".join(z[max(0, i - 5) : i + 1])))
    blaetter = {}
    for d in sorted(glob.glob(os.path.join(WURZEL, "game/daten/figuren/*.json"))):
        with open(d, encoding="utf-8") as f:
            blaetter[os.path.basename(d)[:-5]] = json.load(f).get("animationen", {})
    zahl = {}
    for a in blaetter.values():
        for n in a:
            zahl[n] = zahl.get(n, 0) + 1
    for figur, anim in blaetter.items():
        basis = figur
        while basis not in kuerzel and "_" in basis:
            basis = basis.rsplit("_", 1)[0]
        marken = {f'"{figur}"', f'"{basis}"', "".join(t.capitalize() for t in basis.split("_"))}
        marken |= {f'"{k}"' for k in kuerzel.get(basis, set()) if k}
        fehlt = []
        for name in anim:
            if ENGINE.match(name) or zahl[name] < 2 or name == "ruhe_gemalt":
                continue
            treffer = [u for s, u in zeilen if f'"{name}"' in s]
            if not treffer:
                continue  # steht schon in der ersten Liste
            if not any(m in u for u in treffer for m in marken):
                fehlt.append(name)
        if fehlt:
            print(f"{figur}: " + ", ".join(fehlt))


if __name__ == "__main__" and "--figur" in __import__("sys").argv:
    print("\nGeteilte Namen ohne Zeile, die diese Figur nennt (Kandidaten):")
    je_figur()
