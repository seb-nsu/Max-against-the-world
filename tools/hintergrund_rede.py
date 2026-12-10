#!/usr/bin/env python3
"""Ruhe-Schleifen aus vorhandenen Bildern zusammensetzen, ohne neue Bilder ins Sheet zu malen.

Sebastian 10.12.2026 zur Agora: „Cicero soll im Hintergrund immer den Mund bewegen und mit den Armen
gestikulieren, da er ja eine Rede hält.“ Die Schleife reiht die vorhandenen Animationen (Reden mit
Mundstufen, Armgeste, Hand auf der Brust) aneinander und steht als eigene Animation in
game/daten/figuren/<figur>.json. Eingesetzt wird sie über RUHE in game/skripte/gesten_welt_N.gd.

Aufruf: python3 tools/hintergrund_rede.py            schreiben
        python3 tools/hintergrund_rede.py --pruefen  nur prüfen (Rückgabe 1, wenn nicht aktuell)
"""
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
FIGUREN = WURZEL / "game" / "daten" / "figuren"

# Figur: (neue Animation, ms je Schritt, Abfolge der Teile). Jeder Teil nimmt die Bildfolge einer
# vorhandenen Animation einmal durch; „name:k*n“ hält Bild k von name n Schritte (Redegesten aus dem
# NB3-Posenbogen, tools/animation_einbau.py).
SCHLEIFEN = {
    "cicero": ("rede_hintergrund", 115,
               ["talk", "talk", "redegesten:0*16", "talk", "rede", "talk", "redegesten:1*14", "talk",
                "reden_pose", "reden_pose", "talk", "redegesten:2*12", "talk", "talk", "rede", "reden_pose",
                "talk"]),
}


def bilder_von(a: dict) -> list:
    folge = a.get("folge") or list(range(a["bilder"]))
    return [a["von"] + i for i in folge]


def teil_bilder(anims: dict, t: str) -> list:
    """„talk“ = ganze Animation; „redegesten:1*14“ = Bild 1 dieser Animation, 14 Schritte gehalten."""
    if ":" not in t:
        return bilder_von(anims[t])
    name, rest = t.split(":")
    k, n = (rest.split("*") + ["1"])[:2]
    return [anims[name]["von"] + int(k)] * int(n)


def schleife(anims: dict, teile: list, ms: int) -> dict:
    absolut = [b for t in teile for b in teil_bilder(anims, t)]
    von = min(absolut)
    return {"von": von, "bilder": max(absolut) - von + 1, "ms": ms, "schleife": True,
            "folge": [b - von for b in absolut]}


def main() -> int:
    pruefen = "--pruefen" in sys.argv
    falsch = []
    for figur, (name, ms, teile) in SCHLEIFEN.items():
        pfad = FIGUREN / f"{figur}.json"
        d = json.loads(pfad.read_text(encoding="utf-8"))
        neu = schleife(d["animationen"], teile, ms)
        if d["animationen"].get(name) == neu:
            continue
        falsch.append(f"{figur}/{name}")
        if not pruefen:
            d["animationen"][name] = neu
            pfad.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"{figur}: {name} mit {len(neu['folge'])} Schritten ({len(neu['folge']) * ms / 1000:.1f} s)")
    if pruefen and falsch:
        print("Nicht aktuell:", ", ".join(falsch), "(python3 tools/hintergrund_rede.py)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
