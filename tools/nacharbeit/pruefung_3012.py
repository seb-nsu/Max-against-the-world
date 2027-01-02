#!/usr/bin/env python3
"""Zweite Runde über alle Animationen vom 30.12.2026 (Sebastian: „die gesamten animationen nochmals … und korrigiere
was dir auffällt und möglich ist, also auch die Kleinigkeiten“): 106 Kleinigkeiten, Farbflackern, Kanten, rutschende
Füße, Zwischenbilder aus PixelLab an ruckartigen Stellen, neue Zeichnungen für Max' alte Gesten.

Rund 130 Blätter sind betroffen. Ihre geänderten Zellen liegen NICHT noch einmal als Quelle im Repo: angaben.json
nennt je Datei die Git-Kennung des alten und des neuen Stands, beide stehen in der Geschichte des Repos. Das Skript
holt sie dort und setzt nur die Zellen ein, die sich in dieser Runde geändert haben. Hat inzwischen jemand anderes
eine Zelle oder eine Bewegung geändert, bleibt sie, wie sie ist, und das Skript nennt sie.

Reihenfolge: nach pruefung_2912.py. Wiederholbar. Braucht die volle Geschichte (git fetch --unshallow).

Aufruf: python3 tools/nacharbeit/pruefung_3012.py [figur …]
        python3 tools/nacharbeit/pruefung_3012.py --sammeln BASIS   Angaben aus dem Unterschied zu einem Commit neu anlegen
"""

import io
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
ANGABEN = Path(__file__).parent / "quellen/pruefung_3012/angaben.json"
BLATT = "game/grafik/figuren/{}.png"
WERTE = "game/daten/figuren/{}.json"
GANZ = ("game/grafik/props", "game/grafik/hintergruende", "game/grafik/ambiente")  # ganze Bilder, keine Blätter


def git(*befehl: str, text: bool = True):
    return subprocess.check_output(["git", "-C", str(WURZEL), *befehl], text=text)


def bild(daten: bytes) -> np.ndarray:
    b = np.array(Image.open(io.BytesIO(daten)).convert("RGBA"))
    b[b[..., 3] == 0] = 0  # die Farbe durchsichtiger Pixel zählt nicht
    return b


class Blatt:
    def __init__(self, png: bytes, werte: bytes):
        self.bild, self.daten = bild(png), json.loads(werte)
        self.b, self.h = self.daten["bild"]
        self.spalten = self.daten.get("spalten") or self.bild.shape[1] // self.b

    def zahl(self) -> int:
        return self.spalten * (self.bild.shape[0] // self.h)

    def zelle(self, k: int) -> np.ndarray:
        z, s = divmod(k, self.spalten)
        return self.bild[z * self.h : (z + 1) * self.h, s * self.b : (s + 1) * self.b]

    def umpacken(self, b: int, h: int, spalten: int) -> None:
        """Größere Zellen: alter Inhalt unten in der Mitte, denn dort steht die Figur."""
        zellen = [self.zelle(k) for k in range(self.zahl())]
        neu = np.zeros((-(-len(zellen) // spalten) * h, spalten * b, 4), np.uint8)
        for k, z in enumerate(zellen):
            y, x = k // spalten * h + h - self.h, k % spalten * b + (b - self.b) // 2
            neu[y : y + self.h, x : x + self.b] = z
        self.bild, self.b, self.h, self.spalten = neu, b, h, spalten
        self.daten["bild"] = [b, h]


def einbauen(fig: str, kennung: list) -> None:
    alt, neu = (Blatt(*(git("cat-file", "blob", k, text=False) for k in paar)) for paar in kennung)
    pfade = [WURZEL / BLATT.format(fig), WURZEL / WERTE.format(fig)]
    ist = Blatt(*(p.read_bytes() for p in pfade))
    masse = (neu.b, neu.h, neu.spalten)
    if (alt.b, alt.h, alt.spalten) != masse and neu.b >= alt.b and neu.h >= alt.h:
        if (ist.b, ist.h, ist.spalten) == (alt.b, alt.h, alt.spalten):
            ist.umpacken(*masse)
        alt.umpacken(*masse)
    if (ist.b, ist.h, ist.spalten) != masse:
        print(f"{fig}: Blatt inzwischen neu gepackt, nichts angefasst")
        return
    if ist.zahl() < neu.zahl():
        zeilen = neu.bild.shape[0] - ist.bild.shape[0]
        ist.bild = np.concatenate([ist.bild, np.zeros((zeilen, ist.bild.shape[1], 4), np.uint8)])
    ersetzt, fremd = 0, []
    for k in range(neu.zahl()):
        soll = neu.zelle(k)
        vorher = alt.zelle(k) if k < alt.zahl() else np.zeros_like(soll)
        if (soll == vorher).all() or (ist.zelle(k) == soll).all():
            continue
        if (ist.zelle(k) == vorher).all():
            ist.zelle(k)[:] = soll
            ersetzt += 1
        else:
            fremd.append(f"Zelle {k}")
    bewegungen = ist.daten["animationen"]
    for name, soll in neu.daten["animationen"].items():
        if soll != alt.daten["animationen"].get(name) and bewegungen.get(name) != soll:
            if bewegungen.get(name) == alt.daten["animationen"].get(name):
                bewegungen[name] = soll
                ersetzt += 1
            else:
                fremd.append(name)
    if "spalten" in neu.daten and "spalten" not in ist.daten:
        ist.daten = {"bild": ist.daten["bild"], "spalten": neu.daten["spalten"], **ist.daten}
    if ersetzt:
        Image.fromarray(ist.bild).save(pfade[0], optimize=True)
        text = json.dumps(ist.daten, ensure_ascii=False, indent=1) + "\n"
        pfade[1].write_text(text, encoding="utf-8")
    hinweis = f", inzwischen anders und nicht angefasst: {', '.join(fremd)}" if fremd else ""
    print(f"{fig}: {ersetzt} Zellen und Bewegungen ersetzt{hinweis}")


def ganzes_bild(pfad: str, alt: str, neu: str) -> None:
    ist = git("hash-object", pfad).strip()
    if ist == alt:
        (WURZEL / pfad).write_bytes(git("cat-file", "blob", neu, text=False))
    print(f"{pfad}: " + ("ersetzt" if ist == alt else "ist schon neu" if ist == neu else "inzwischen anders"))


def sammeln(basis: str) -> None:
    def kennung(pfad: str) -> list:
        return [git("rev-parse", f"{basis}:{pfad}").strip(), git("hash-object", pfad).strip()]

    # --diff-filter=M: ganz neue Dateien (maklerin_schirm) liegen im Repo und brauchen keinen Nachbau
    orte = ("game/grafik/figuren", "game/daten/figuren")
    geaendert = git("diff", "--name-only", "--diff-filter=M", basis, "--", *orte).split()
    figuren = {}
    for fig in sorted({Path(p).stem for p in geaendert if p.endswith((".png", ".json"))}):
        paare = [kennung(BLATT.format(fig)), kennung(WERTE.format(fig))]
        figuren[fig] = [list(stand) for stand in zip(*paare)]  # [[png alt, json alt], [png neu, json neu]]
    ganze = git("diff", "--name-only", "--diff-filter=M", basis, "--", *GANZ).split()  # neue Bilder brauchen keinen Nachbau
    bilder = {p: kennung(p) for p in ganze if p.endswith((".png", ".json"))}
    ANGABEN.parent.mkdir(parents=True, exist_ok=True)
    zeilen = [f' "{f}": {json.dumps(v)}' for f, v in figuren.items()]
    ganz = [f' "{p}": {json.dumps(v)}' for p, v in bilder.items()]
    text = '{"figuren": {\n' + ",\n".join(zeilen) + '\n},\n"bilder": {\n' + ",\n".join(ganz) + "\n}}\n"
    ANGABEN.write_text(text, encoding="utf-8")
    print(f"{len(figuren)} Figuren, {len(bilder)} Bilder")


def main() -> None:
    if sys.argv[1:2] == ["--sammeln"]:
        sammeln(sys.argv[2])
        return
    alles = json.loads(ANGABEN.read_text(encoding="utf-8"))
    for fig, kennung in alles["figuren"].items():
        if not sys.argv[1:] or fig in sys.argv[1:]:
            einbauen(fig, kennung)
    if not sys.argv[1:]:
        for pfad, (alt, neu) in alles["bilder"].items():
            ganzes_bild(pfad, alt, neu)


if __name__ == "__main__":
    main()
