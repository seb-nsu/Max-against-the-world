#!/usr/bin/env python3
"""Reden mit von Hand gesetzten Mundstufen (AP-02, Review 21.11.: R5-AN-11, Entscheidung Sebastian 2.12.).

Der erste Versuch (tools/reden_mund.py, Mund aus talk_alt) ist zurückgenommen: Im Ruhebild stand der Mund schon
offen, die talk_alt-Köpfe waren neu gezeichnet. Hier werden die Mundstufen Pixel für Pixel festgelegt:

- zu:    geschlossener Mund, gilt auch für alle Ruhebilder (wer nicht redet, hat den Mund zu)
- halb:  kleiner Spalt
- offen: weit offen

`talk` wird aus den Ruhebildern 0 und 1 (leichtes Atmen) mit wechselnden Mundstufen gebaut; das alte Posen-Reden
bleibt als Geste `reden_pose` im Sheet (Einsatz über tools/reden_gesten.py). Feinschliff der Münder später in
Aseprite (Entscheidung Sebastian 2.12.).

Die Muster stehen in Bildkoordinaten von idle[0]; für die anderen Ruhebilder wird der Kopf-Versatz gemessen.

Aufruf:  python3 tools/mund_hand.py [figur …]          (ohne Angabe: alle aus MUENDER)
         python3 tools/mund_hand.py --gif ziel.gif fig  Ruhe und Reden in Spieltempo, vierfach vergrößert
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reden_mund import bilder, laden, speichern, verschiebung  # noqa: E402

DUNKEL = (24, 20, 37, 255)
INNEN = (62, 39, 49, 255)

# Je Figur: Kopf-Feld (x0, y0, x1, y1) zum Messen des Atem-Versatzes, Hautfarbe und die drei Stufen als
# {(x, y): Farbe}. Was nicht genannt ist, bleibt wie im Ruhebild.
def _zeile(y, x0, x1, farbe):
    return {(x, y): farbe for x in range(x0, x1 + 1)}


def _cicero():
    haut = (232, 183, 150, 255)
    grund = {}
    for y in (31, 32, 33):
        grund[(49, y)] = (0, 0, 0, 0)
        grund[(50, y)] = DUNKEL                # Profilkante
        grund.update(_zeile(y, 51, 54, haut))
    grund[(49, 34)] = DUNKEL
    grund.update(_zeile(34, 50, 54, haut))
    zu = dict(grund); zu.update(_zeile(32, 51, 53, DUNKEL))
    halb = dict(grund); halb.update(_zeile(32, 50, 53, DUNKEL)); halb.update(_zeile(33, 51, 52, INNEN))
    halb[(50, 33)] = DUNKEL
    return {"feld": (40, 20, 62, 40), "zu": zu, "halb": halb, "offen": {}}   # offen = gemaltes Ruhebild


def _tiro():
    zu = {}                                    # gemaltes Ruhebild: Strich in Zeile 31 (x 78–81)
    halb = {(79, 32): INNEN, (80, 32): INNEN, (81, 32): DUNKEL}
    offen = {(78, 32): DUNKEL, (79, 32): INNEN, (80, 32): INNEN, (81, 32): DUNKEL,
             (79, 33): DUNKEL, (80, 33): DUNKEL}
    return {"feld": (68, 18, 88, 34), "zu": zu, "halb": halb, "offen": offen}


def _brian():
    zaehne = (255, 255, 255, 255)
    zu = {}                                    # Strich im Bart (Zeile 33) ist der geschlossene Mund
    halb = dict(_zeile(34, 72, 76, INNEN)); halb.update(_zeile(35, 73, 75, DUNKEL))
    offen = dict(_zeile(33, 71, 77, DUNKEL)); offen.update(_zeile(34, 72, 76, zaehne))
    offen.update(_zeile(35, 72, 76, INNEN)); offen.update(_zeile(36, 73, 75, DUNKEL))
    offen.update({(71, 34): DUNKEL, (77, 34): DUNKEL, (71, 35): DUNKEL, (77, 35): DUNKEL})
    return {"feld": (60, 20, 84, 40), "zu": zu, "halb": halb, "offen": offen}


MUENDER = {"cicero": _cicero(), "tiro": _tiro(), "brian": _brian()}

# Reden: (Ruhebild, Stufe) je Zelle, dann die Folge in Bildern zu MS Millisekunden
ZELLEN = [(0, "zu"), (0, "halb"), (0, "offen"), (1, "zu"), (1, "halb"), (1, "offen")]
FOLGE = [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
MS = 110


def mund_setzen(bild, muster, dx, dy):
    b = bild.copy()
    for (x, y), farbe in muster.items():
        b[y + dy, x + dx] = farbe
    return b


def umbauen(fid):
    m = MUENDER[fid]
    d, zellen = laden(fid)
    A = d["animationen"]
    ruhe_von = int(A["idle"]["von"])
    ruhe = bilder(d, zellen, "idle")
    x0, y0, x1, y1 = m["feld"]
    # Versatz je Ruhebild: was in idle[0] bei y liegt, liegt in idle[i] bei y + versatz
    versatz = []
    for b in ruhe:
        _, dx, dy = verschiebung(ruhe[0], b, y0, y1, x0, x1, 3)
        versatz.append((-dx, -dy))
    # Quelle der Ruhebilder: beim ersten Lauf das Sheet, danach die gesicherte Kopie (wiederholbar)
    if "ruhe_gemalt" in A:
        quelle = bilder(d, zellen, "ruhe_gemalt")
    else:
        quelle = [b.copy() for b in ruhe]
        A["ruhe_gemalt"] = {"von": len(zellen), "bilder": len(quelle), "ms": int(A["idle"]["ms"]),
                            "schleife": True}
        zellen += quelle
    for i, b in enumerate(quelle):
        zellen[ruhe_von + i] = mund_setzen(b, m["zu"], *versatz[i])
    neu = [mund_setzen(quelle[r], m[stufe], *versatz[r]) for r, stufe in ZELLEN]
    if "reden_pose" not in A:
        A["reden_pose"] = A["talk"]
        A["talk"] = {"von": len(zellen), "bilder": len(neu), "ms": MS, "schleife": True, "folge": FOLGE}
        zellen += neu
    else:
        von = int(A["talk"]["von"])
        for j, b in enumerate(neu):
            zellen[von + j] = b
        A["talk"].update({"ms": MS, "folge": FOLGE})
    speichern(fid, d, zellen)
    return f"{fid}: Ruhe mit Mund zu, talk {len(neu)} Bilder, Versatz {versatz}"


def gif(ziel, fid, gross=4):
    d, zellen = laden(fid)
    A = d["animationen"]
    hg = (92, 74, 66, 255)
    bilder_, dauer = [], []
    def zelle(b):
        im = Image.new("RGBA", (b.shape[1], b.shape[0]), hg)
        im.alpha_composite(Image.fromarray(b))
        return im.resize((b.shape[1] * gross, b.shape[0] * gross), Image.NEAREST).convert("RGB")
    for _ in range(2):
        for b in bilder(d, zellen, "idle"):
            bilder_.append(zelle(b)); dauer.append(int(A["idle"]["ms"]))
    t = A["talk"]
    folge = t.get("folge", list(range(int(t["bilder"]))))
    for _ in range(2):
        for j in folge:
            bilder_.append(zelle(zellen[int(t["von"]) + j])); dauer.append(int(t["ms"]))
    bilder_[0].save(ziel, save_all=True, append_images=bilder_[1:], duration=dauer, loop=0)


def main():
    if "--gif" in sys.argv:
        i = sys.argv.index("--gif")
        gif(sys.argv[i + 1], sys.argv[i + 2])
        return 0
    for fid in sys.argv[1:] or MUENDER:
        print(umbauen(fid))
    return 0


if __name__ == "__main__":
    sys.exit(main())
