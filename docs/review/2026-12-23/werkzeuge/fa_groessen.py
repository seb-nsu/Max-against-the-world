#!/usr/bin/env python3
"""Prüfer fa: Höhe jeder Figur an ihrem Platz im Raum, verglichen mit Max an derselben Tiefe.

Aufruf:  python3 fa_groessen.py [--md] [WELT ...]      (WELT = prolog, welt-1 … welt-4, finale)

Quellen: tools/layout/<welt>.yaml (Plätze, laufbereich, tiefe, skala, tiefe_oben_y, figur_skala,
ausgaenge), game/daten/figuren/<figur>.json (Zelle, erstes Ruhebild), game/grafik/figuren/<figur>.png
(sichtbare Höhe und Breite des ersten Ruhebilds, Alpha > 16), docs/welten/<welt>.yaml (groesse_px).

Skala wie in game/skripte/objekte/cq_raum.gd, tiefe_anwenden(): unten im Laufbereich „skala“
(Standard 1), oben „skala × tiefe“, dazwischen linear nach y; über und unter dem Laufbereich
begrenzt. „figur_skala“ ersetzt die Tiefe für eine Figur. Räume ohne „tiefe“: Skala 1.

Ausgabe je Raum: Figur, Platz, Skala, sichtbare Höhe × Breite im Blatt, Höhe im Bild, Max an
derselben Stelle, Verhältnis. Dazu je Ausgang die Höhe des Klickrechtecks gegen Max am Gehe-Punkt
(nur ein Anhalt: das Rechteck ist die Klickfläche, nicht zwingend die gemalte Tür).
Figuren, die erst der Code hinstellt, fehlen.
"""
import json
import os
import sys

import yaml
from PIL import Image

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
_masse = {}


def stand(figur):
    """(Höhe, Breite) des sichtbaren Teils im ersten Ruhebild, oder None."""
    if figur in _masse:
        return _masse[figur]
    pj = os.path.join(WURZEL, "game/daten/figuren", figur + ".json")
    pb = os.path.join(WURZEL, "game/grafik/figuren", figur + ".png")
    if not (os.path.exists(pj) and os.path.exists(pb)):
        _masse[figur] = None
        return None
    with open(pj, encoding="utf-8") as f:
        d = json.load(f)
    w, h = d["bild"]
    im = Image.open(pb)
    spalten = d.get("spalten") or max(1, im.size[0] // w)
    idle = d["animationen"].get("idle") or next(iter(d["animationen"].values()))
    n = idle.get("von", 0) + (idle.get("folge") or [0])[0]
    x, y = (n % spalten) * w, (n // spalten) * h
    zelle = im.crop((x, y, x + w, y + h)).convert("RGBA")
    kasten = zelle.split()[3].point(lambda a: 255 if a > 16 else 0).getbbox()
    _masse[figur] = (kasten[3] - kasten[1], kasten[2] - kasten[0]) if kasten else None
    return _masse[figur]


def skala(raum, y, figur=""):
    eigen = (raum.get("figur_skala") or {}).get(figur)
    if eigen:
        return float(eigen)
    if "tiefe" not in raum or not raum.get("laufbereich"):
        return 1.0
    ys = [p[1] for p in raum["laufbereich"]]
    vorn = float(raum.get("skala", 1.0))
    oben = float(raum["tiefe"]) * vorn
    y_oben = float(raum.get("tiefe_oben_y", min(ys)))
    y_unten = float(max(ys))
    if y_unten <= y_oben:
        return vorn
    t = min(1.0, max(0.0, (y - y_oben) / (y_unten - y_oben)))
    return oben + (vorn - oben) * t


def main():
    md = "--md" in sys.argv
    welten = [a for a in sys.argv[1:] if not a.startswith("--")] or [
        "prolog", "welt-1", "welt-2", "welt-3", "welt-4", "finale"
    ]
    max_h = stand("max")[0]
    for welt in welten:
        with open(os.path.join(WURZEL, "tools/layout", welt + ".yaml"), encoding="utf-8") as f:
            lay = yaml.safe_load(f)
        soll = {}
        pw = os.path.join(WURZEL, "docs/welten", welt + ".yaml")
        if os.path.exists(pw):
            with open(pw, encoding="utf-8") as f:
                for fig in yaml.safe_load(f).get("figuren", []):
                    soll[fig["id"]] = fig.get("groesse_px")
        alias = lay.get("_figur_alias") or {}
        print(f"\n## {welt}")
        for name, raum in lay.items():
            if name.startswith("_") or not isinstance(raum, dict):
                continue
            kopf = f"tiefe {raum.get('tiefe', '–')}, skala {raum.get('skala', '–')}"
            ys = [p[1] for p in raum.get("laufbereich") or []]
            if ys:
                kopf += f", Laufbereich y {min(ys)}–{max(ys)}"
                kopf += f", Max dort {max_h * skala(raum, min(ys)):.0f}–{max_h * skala(raum, max(ys)):.0f} px"
            print(f"\n### {name} ({kopf})")
            if md:
                print("| Figur | Platz | Skala | Blatt h×b | im Bild | Max daneben | Verhältnis | groesse_px |")
                print("| --- | --- | --- | --- | --- | --- | --- | --- |")
            for fid, pos in (raum.get("figuren") or {}).items():
                if isinstance(pos, dict):
                    pos = pos.get("pos") or pos.get("platz")
                if not pos:
                    continue
                blatt = alias.get(fid, fid)
                m = stand(blatt)
                if not m:
                    print(f"{'| ' if md else ''}{fid}: kein Blatt {blatt}")
                    continue
                s = skala(raum, pos[1], fid)
                h = m[0] * s
                mx = max_h * skala(raum, pos[1])
                zeile = [fid, f"{pos[0]},{pos[1]}", f"{s:.2f}", f"{m[0]}×{m[1]}", f"{h:.0f}", f"{mx:.0f}",
                         f"{h / mx:.2f}", str(soll.get(fid, "–"))]
                print("| " + " | ".join(zeile) + " |" if md else "  " + "  ".join(zeile))
            for aid, a in (raum.get("ausgaenge") or {}).items():
                if not isinstance(a, dict) or "rect" not in a:
                    continue
                gehe = a.get("gehe") or [a["rect"][0], a["rect"][1] + a["rect"][3]]
                mx = max_h * skala(raum, gehe[1])
                print(f"  Ausgang {aid}: Rechteck {a['rect'][2]}×{a['rect'][3]} (y {a['rect'][1]}–{a['rect'][1] + a['rect'][3]}), "
                      f"Max am Gehe-Punkt {mx:.0f} px, Rechteck/Max {a['rect'][3] / mx:.2f}")


if __name__ == "__main__":
    main()
