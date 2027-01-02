#!/usr/bin/env python3
"""Zweite bis zwölfte Nacharbeit vom 25. bis 29.12.2026: Sebastians neue Urteile auf der Übersichtsseite („Passt nicht“ und „beheben“)
und das Tempo aller Gesten (sie waren oft kürzer als eine Sekunde, der gesprochene Satz dauert 4 bis 15).

In quellen/nacharbeit_2512/ (zweite Runde) und quellen/nacharbeit_2512_3/, _4/ bis _12/ (dritte bis zwölfte Runde;
die siebte und achte sind die Funde aus den beiden Gegenprüfungen, die neunte die Tempo-Prüfung, die zehnte Sebastians Urteile zu Tempo, Welt 2 und 3, die elfte Gesten, die zum Satz passen, die zwölfte die Orakel-Oma beim Kehren) liegen
je geänderter Bewegung ein Streifen <figur>__<bewegung>.png und in angaben.json
die Werte dazu. Einträge ohne „zellen“ behalten ihre Bilder und ändern nur Tempo oder Bildfolge; „wie“ legt eine zweite Fassung mit den Bildern einer anderen Bewegung an. Das Skript liest den
Arbeitsstand und ist wiederholbar, auch nach einem Merge von main.

Aufruf: python3 tools/nacharbeit/nacharbeit_2512.py [figur …]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import nacharbeit_2412 as N  # noqa: E402

RUNDEN = [
    Path(__file__).parent / "quellen" / q
    for q in (
        "nacharbeit_2512",
        "nacharbeit_2512_3",
        "nacharbeit_2512_4",
        "nacharbeit_2512_5",
        "nacharbeit_2512_6",
        "nacharbeit_2512_7",
        "nacharbeit_2512_8",
        "nacharbeit_2512_9",
        "nacharbeit_2512_10",
        "nacharbeit_2512_11",
        "nacharbeit_2512_12",
    )
]


def streifen(quelle: Path, fig: str, name: str, n: int) -> list:
    s = np.asarray(Image.open(quelle / f"{fig}__{name}.png").convert("RGBA"))
    assert s.shape[1] % n == 0, (fig, name, s.shape, n)
    b = s.shape[1] // n
    return [s[:, i * b : (i + 1) * b] for i in range(n)]


def einbauen(quelle: Path, fig: str, tabelle: dict) -> None:
    pfad = N.R / f"game/daten/figuren/{fig}.json"
    d = json.loads(pfad.read_text(encoding="utf-8"))
    neu = {}
    for name, angaben in tabelle.items():
        if "wie" in angaben:  # zweite Fassung mit denselben Bildern, nach allen anderen (die Bilder können umziehen)
            continue
        werte = {k: v for k, v in d["animationen"].get(name, {}).items() if k not in ("von", "bilder")}
        werte.update({k: v for k, v in angaben.items() if k not in ("zellen", "neu")})
        n = angaben.get("zellen", d["animationen"].get(name, {}).get("bilder"))
        if werte.get("folge") == list(range(n)):
            del werte["folge"]
        assert max(werte.get("folge", [0])) < n, (fig, name, werte, n)
        if "zellen" in angaben:
            neu[name] = (streifen(quelle, fig, name, n), werte)
        else:
            alt = d["animationen"][name]
            d["animationen"][name] = {"von": alt["von"], "bilder": n, **werte}
    pfad.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if not neu:
        return
    if "talk" in neu:
        # Die alten Mundbilder gehen mit der alten Redebewegung; mundbilder() trägt die neuen ein
        m = json.loads(N.MUND.read_text(encoding="utf-8"))
        m.pop(fig, None)
        N.MUND.write_text(json.dumps(m, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    N.bauen(fig, neu)


def zweitfassungen(fig: str, tabelle: dict) -> None:
    """„wie“: gleiche Bilder wie eine andere Bewegung, eigene Folge (kurzer Ruf statt langer Geste)"""
    pfad = N.R / f"game/daten/figuren/{fig}.json"
    d = json.loads(pfad.read_text(encoding="utf-8"))
    for name, angaben in tabelle.items():
        if "wie" in angaben:
            werte = {k: v for k, v in angaben.items() if k != "wie"}
            d["animationen"][name] = {**d["animationen"][angaben["wie"]], **werte}
    pfad.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def ohne_zweitfassungen(fig: str, tabelle: dict) -> None:
    pfad = N.R / f"game/daten/figuren/{fig}.json"
    d = json.loads(pfad.read_text(encoding="utf-8"))
    for name in [n for n, a in tabelle.items() if "wie" in a]:
        d["animationen"].pop(name, None)
    pfad.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def mundbilder(figuren: list) -> None:
    sys.path.insert(0, str(N.R / "tools"))
    import mund_kurve as K  # noqa: E402

    m = json.loads(N.MUND.read_text(encoding="utf-8"))
    frisch = K.figuren()
    m.update({f: frisch[f] for f in figuren if f in frisch})
    K.schreiben(N.MUND, m)


def main() -> None:
    geredet = set()
    # Alte Zweitfassungen zuerst heraus, sonst hielten sie alte Bilder im Blatt fest
    for quelle in RUNDEN:
        angaben = json.loads((quelle / "angaben.json").read_text(encoding="utf-8"))
        for fig in sys.argv[1:] or list(angaben):
            if any("wie" in a for a in angaben.get(fig, {}).values()):
                ohne_zweitfassungen(fig, angaben[fig])
    for quelle in RUNDEN:
        angaben = json.loads((quelle / "angaben.json").read_text(encoding="utf-8"))
        for fig in sys.argv[1:] or list(angaben):
            if fig in angaben:
                einbauen(quelle, fig, angaben[fig])
                if any("wie" in a for a in angaben[fig].values()):
                    zweitfassungen(fig, angaben[fig])
                if "talk" in angaben[fig]:
                    geredet.add(fig)
    mundbilder(sorted(geredet))


if __name__ == "__main__":
    main()
