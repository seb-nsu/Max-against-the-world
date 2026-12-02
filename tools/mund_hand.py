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


ZAHN = (240, 236, 226, 255)


def _feld(x, y):
    return (x - 14, y - 12, x + 14, y + 12)


def _nach_strich(y, a, b, zaehne=False):
    """Halb und offen unter einem geschlossenen Mundstrich (Zeile y, x a bis b) aus dem Ruhebild."""
    halb, offen = {}, {}
    for x in range(a, b + 1):
        ende = x in (a, b) and b - a >= 3
        halb[(x, y + 1)] = DUNKEL if ende else INNEN
        offen[(x, y + 1)] = DUNKEL if ende else (ZAHN if zaehne else INNEN)
        offen[(x, y + 2)] = DUNKEL if ende else INNEN
    for x in range(a + 1, b):
        offen[(x, y + 3)] = DUNKEL
    return {"feld": _feld((a + b) // 2, y), "zu": {}, "halb": halb, "offen": offen}


# Figuren mit geschlossenem Mundstrich im Ruhebild: (Zeile, x von, x bis), gefunden mit dunkler Linie nahe
# einer Augenschätzung, Vorschau geprüft (2.12.)
STRICHE = {"aegypter": (26, 54, 57), "beamter_1": (28, 54, 57),
           "beamter_2": (32, 87, 91), "goblin_2": (51, 52, 57),
           "schmied": (61, 143, 148), "tourist": (40, 60, 63)}


def _hermes():
    haut = (232, 183, 150, 255)
    # Ruhebild: offenes Grinsen mit Zähnen (Zeilen 38–41) = offen
    zu = {(x, 38): haut for x in range(88, 93)}
    zu.update(_zeile(39, 87, 92, DUNKEL)); zu.update({(x, 40): haut for x in range(88, 92)})
    halb = dict(zu); halb.update({(89, 40): INNEN, (90, 40): INNEN, (91, 40): INNEN, (88, 40): DUNKEL})
    return {"feld": _feld(88, 40), "zu": zu, "halb": halb, "offen": {}}


def _humbert():
    # Mund unter der Schnurrbartspitze, Profil nach rechts (Kante x 130)
    halb = _zeile(38, 123, 128, DUNKEL)
    offen = dict(_zeile(38, 122, 129, DUNKEL)); offen.update(_zeile(39, 123, 128, INNEN))
    offen.update(_zeile(40, 124, 127, DUNKEL))
    return {"feld": _feld(124, 38), "zu": {}, "halb": halb, "offen": offen}


def _nebet():
    halb = dict(_zeile(36, 79, 81, DUNKEL)); halb.update(_zeile(37, 80, 81, INNEN))
    offen = dict(_zeile(36, 79, 81, DUNKEL)); offen[(79, 37)] = DUNKEL; offen.update(_zeile(37, 80, 81, INNEN))
    offen.update(_zeile(38, 80, 81, DUNKEL))
    return {"feld": _feld(80, 37), "zu": {}, "halb": halb, "offen": offen}


def _schreiber():
    # Mundstrich Zeile 58 (x 81–84) bis zur Profilkante x 85; darüber (Zeile 53/54) ist die Nase (Sebastian 2.12.)
    halb = _zeile(59, 82, 84, INNEN)
    offen = dict(_zeile(58, 81, 84, DUNKEL)); offen.update(_zeile(59, 81, 84, INNEN))
    offen.update(_zeile(60, 82, 83, DUNKEL))
    return {"feld": _feld(82, 58), "zu": {}, "halb": halb, "offen": offen}


def _zeldina():
    # Ruhebild ohne Mund: kurzer Strich unter der Lippe (109, 42), Profilkante x 108
    zu = _zeile(43, 106, 107, DUNKEL)
    halb = dict(_zeile(43, 105, 107, DUNKEL)); halb.update(_zeile(44, 106, 107, INNEN))
    offen = dict(_zeile(43, 104, 107, DUNKEL)); offen.update(_zeile(44, 105, 107, INNEN))
    offen.update(_zeile(45, 105, 107, INNEN)); offen.update(_zeile(46, 106, 107, DUNKEL))
    return {"feld": _feld(105, 44), "zu": zu, "halb": halb, "offen": offen}


def _touristin():
    # Ruhebild: Mund zwei Zeilen offen (29/30, x 80–82); zu = Hautfarbe darüber, nur der Strich bleibt
    haut = (232, 183, 150, 255)
    zu = _zeile(29, 80, 82, haut)
    halb = {}
    offen = dict(_zeile(29, 80, 82, DUNKEL)); offen.update(_zeile(30, 80, 82, INNEN))
    offen.update(_zeile(31, 80, 82, DUNKEL))
    return {"feld": _feld(81, 30), "zu": zu, "halb": halb, "offen": offen}


def _strassenmusiker():
    # Mundwinkel an der Profilkante (53, 32); offen klappt das Kinn eine Zeile nach unten
    halb = dict(_zeile(32, 50, 53, DUNKEL)); halb.update(_zeile(33, 51, 52, INNEN))
    offen = dict(_zeile(32, 49, 53, DUNKEL)); offen.update(_zeile(33, 50, 53, INNEN))
    offen.update(_zeile(34, 50, 52, INNEN)); offen[(53, 34)] = DUNKEL
    return {"feld": _feld(51, 32), "zu": {}, "halb": halb, "offen": offen}


def _goblin_1():
    # Mund unter der langen Nase: Strich Zeile 36 (x 70–72), Winkel (67–68, 37); Kante x 73
    halb = _zeile(37, 70, 72, INNEN)
    offen = dict(_zeile(37, 69, 72, INNEN)); offen.update(_zeile(38, 69, 70, INNEN))
    offen.update(_zeile(39, 69, 71, DUNKEL))
    return {"feld": _feld(70, 37), "zu": {}, "halb": halb, "offen": offen}


def _zeremonienmeister():
    # Lippen stehen an der Profilkante vor (Zeilen 53–55, x 69–71); Mundstrich geht in Zeile 54 ins Gesicht
    halb = _zeile(54, 67, 70, DUNKEL)
    offen = dict(_zeile(54, 66, 70, DUNKEL)); offen.update(_zeile(55, 67, 70, INNEN))
    offen.update(_zeile(56, 68, 70, DUNKEL))
    return {"feld": _feld(68, 54), "zu": {}, "halb": halb, "offen": offen}


MUENDER = {"cicero": _cicero(), "tiro": _tiro(), "brian": _brian(), "hermes": _hermes(), "humbert": _humbert(),
           "nebet": _nebet(), "schreiber": _schreiber(), "zeldina": _zeldina(), "touristin": _touristin(),
           "strassenmusiker": _strassenmusiker(), "goblin_1": _goblin_1(), "zeremonienmeister": _zeremonienmeister()}
MUENDER.update({f: _nach_strich(*v) for f, v in STRICHE.items()})
# Noch ohne Mund (Mund im Bart oder Ruhebild mit offenem Mund, braucht Zeichnen in Aseprite): alwin, archimedes,
# faecherwedler, faehrmann, hieron, leonidas, maklerin, moderwort, philosoph, ramses, rotkaeppchen, smaugi,
# steinmetz, waldemar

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
