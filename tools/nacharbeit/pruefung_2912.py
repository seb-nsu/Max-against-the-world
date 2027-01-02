#!/usr/bin/env python3
"""Reparaturen aus der Prüfung aller 1.034 Bewegungen vom 29.12.2026 (Sebastian: „alles was du denkst, dass nicht
auffällt lege mir zur ansicht hin, alles andere verbessere“).

In quellen/pruefung_2912/ liegt je Figur ein Streifen <figur>.png mit den geänderten Zellen und in angaben.json, zu
welcher Bewegung und welchem Bild sie gehören, dazu geänderte Bildfolgen und die Einzelbilder aus game/grafik/props.
Die Zellen werden an Ort und Stelle ersetzt, das Blatt wird nicht neu gepackt: Mundbilder und Bewegungen, die sich
Bilder teilen, bleiben gültig. Zu jeder Zelle steht die Prüfsumme des alten Bilds dabei. Hat inzwischen jemand
anderes die Zelle geändert, bleibt sie, wie sie ist, und das Skript nennt sie.

Reihenfolge: nach nacharbeit_2512.py. Wiederholbar.

Aufruf: python3 tools/nacharbeit/pruefung_2912.py [figur …]
        python3 tools/nacharbeit/pruefung_2912.py --sammeln BASIS   Quellen aus dem Unterschied zu einem Commit neu anlegen
"""

import io
import json
import shutil
import subprocess
import sys
import zlib
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
QUELLE = Path(__file__).parent / "quellen/pruefung_2912"
BLATT = "game/grafik/figuren/{}.png"
WERTE = "game/daten/figuren/{}.json"


def summe(zelle: np.ndarray) -> int:
    z = zelle.copy()
    z[z[..., 3] == 0] = 0  # die Farbe durchsichtiger Pixel zählt nicht
    return zlib.crc32(z.tobytes())


class Blatt:
    def __init__(self, bild: np.ndarray, daten: dict):
        self.bild, self.daten = bild, daten
        self.b, self.h = daten["bild"]
        self.spalten = daten.get("spalten") or bild.shape[1] // self.b

    def zelle(self, name: str, i: int) -> np.ndarray:
        z, s = divmod(self.daten["animationen"][name]["von"] + i, self.spalten)
        return self.bild[z * self.h : (z + 1) * self.h, s * self.b : (s + 1) * self.b]


def laden(fig: str) -> Blatt:
    bild = np.array(Image.open(WURZEL / BLATT.format(fig)).convert("RGBA"))
    return Blatt(bild, json.loads((WURZEL / WERTE.format(fig)).read_text(encoding="utf-8")))


def einbauen(fig: str, angaben: dict) -> None:
    blatt, neu, fremd = laden(fig), 0, []
    if angaben.get("zellen"):
        streifen = np.array(Image.open(QUELLE / f"{fig}.png").convert("RGBA"))
        for k, (name, i, alt) in enumerate(angaben["zellen"]):
            soll = streifen[:, k * blatt.b : (k + 1) * blatt.b]
            ist = blatt.zelle(name, i)
            if ist.shape != soll.shape or summe(ist) not in (alt, summe(soll)):
                fremd.append(f"{name} {i}")
            elif summe(ist) != summe(soll):
                ist[:] = soll
                neu += 1
        if neu:
            Image.fromarray(blatt.bild).save(WURZEL / BLATT.format(fig), optimize=True)
    folgen = angaben.get("folge", {})
    for name, (alt, soll) in folgen.items():
        if blatt.daten["animationen"][name].get("folge") == alt:
            blatt.daten["animationen"][name]["folge"] = soll
        elif blatt.daten["animationen"][name].get("folge") != soll:
            fremd.append(f"{name} Folge")
    if folgen:
        text = json.dumps(blatt.daten, ensure_ascii=False, indent=1) + "\n"
        (WURZEL / WERTE.format(fig)).write_text(text, encoding="utf-8")
    hinweis = f", inzwischen anders und nicht angefasst: {', '.join(fremd)}" if fremd else ""
    print(f"{fig}: {neu} Bilder ersetzt{hinweis}")


def sammeln(basis: str) -> None:
    def alt(pfad: str) -> bytes:
        return subprocess.check_output(["git", "-C", str(WURZEL), "show", f"{basis}:{pfad}"])

    def geaendert(ordner: str) -> list:
        aus = subprocess.check_output(["git", "-C", str(WURZEL), "diff", "--name-only", basis, "--", ordner], text=True)
        return sorted(aus.split())

    shutil.rmtree(QUELLE, ignore_errors=True)
    QUELLE.mkdir(parents=True)
    alles = {"figuren": {}, "props": []}
    figuren = {Path(p).stem for o in ("game/grafik/figuren", "game/daten/figuren") for p in geaendert(o)}
    for fig in sorted(figuren):
        neu = laden(fig)
        vor = np.array(Image.open(io.BytesIO(alt(BLATT.format(fig)))).convert("RGBA"))
        vorher = Blatt(vor, json.loads(alt(WERTE.format(fig))))
        eintrag, stuecke, gesehen = {}, [], set()
        for name, a in neu.daten["animationen"].items():
            if a.get("folge") != vorher.daten["animationen"][name].get("folge"):
                eintrag.setdefault("folge", {})[name] = [vorher.daten["animationen"][name].get("folge"), a["folge"]]
            for i in range(a["bilder"]):
                v, n = summe(vorher.zelle(name, i)), summe(neu.zelle(name, i))
                if v != n and a["von"] + i not in gesehen:
                    gesehen.add(a["von"] + i)
                    eintrag.setdefault("zellen", []).append([name, i, v])
                    stuecke.append(neu.zelle(name, i))
        if stuecke:
            Image.fromarray(np.hstack(stuecke)).save(QUELLE / f"{fig}.png", optimize=True)
        if eintrag:
            alles["figuren"][fig] = eintrag
    for p in geaendert("game/grafik/props"):
        shutil.copy(WURZEL / p, QUELLE / Path(p).name)
        alles["props"].append(Path(p).name)
    zeilen = json.dumps(alles, ensure_ascii=False, separators=(",", ":")).replace('},"', '},\n"')
    (QUELLE / "angaben.json").write_text(zeilen + "\n", encoding="utf-8")


def main() -> None:
    if sys.argv[1:2] == ["--sammeln"]:
        sammeln(sys.argv[2])
        return
    alles = json.loads((QUELLE / "angaben.json").read_text(encoding="utf-8"))
    for fig, angaben in alles["figuren"].items():
        if not sys.argv[1:] or fig in sys.argv[1:]:
            einbauen(fig, angaben)
    if not sys.argv[1:]:
        for name in alles["props"]:
            shutil.copy(QUELLE / name, WURZEL / "game/grafik/props" / name)


if __name__ == "__main__":
    main()
