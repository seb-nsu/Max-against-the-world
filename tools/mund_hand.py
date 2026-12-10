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


# --- Aseprite-Durchgang 4.12.: die 14 Figuren mit Mund im Bart oder offenem Mund im Ruhebild ---
def _ruhe0(fid):
    """Ruhebild 0 so, wie es gemalt war (vor dem ersten Mund-Umbau gesichert als ruhe_gemalt)."""
    d, zellen = laden(fid)
    return bilder(d, zellen, "ruhe_gemalt" if "ruhe_gemalt" in d["animationen"] else "idle")[0]


def _farbe_bei(fid, x, y):
    return tuple(int(v) for v in _ruhe0(fid)[y, x])


def _ersetzen(fid, x0, y0, x1, y1, farben, neu):
    """Alle Pixel im Rechteck (einschließlich x1, y1) mit einer der Farben (RGB) bekommen die Farbe neu."""
    b = _ruhe0(fid)
    return {(x, y): neu for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)
            if b[y, x, 3] and tuple(int(v) for v in b[y, x, :3]) in farben}


def _alwin():
    # Mund zwischen Bart (bis Zeile 49) und Kinn (Haut ab Zeile 50), x 120 bis 126
    zu = _zeile(49, 120, 126, DUNKEL)
    halb = dict(zu); halb.update(_zeile(50, 121, 125, INNEN))
    offen = dict(zu); offen.update(_zeile(50, 121, 125, INNEN)); offen.update(_zeile(51, 121, 125, INNEN))
    offen.update(_zeile(52, 122, 124, DUNKEL)); offen[(120, 50)] = DUNKEL; offen[(126, 50)] = DUNKEL
    return {"feld": _feld(123, 50), "zu": zu, "halb": halb, "offen": offen}


def _archimedes():
    # Ruhebild: weit offener Mund (dunkel, Zeilen 48 bis 50, x 84 bis 95) unter dem Schnurrbart. Der wird
    # geschlossen (Unterlippe in Hautfarbe, Sebastian 8.12.); halb und offen sind kleiner neu gemalt
    haut = (228, 166, 114, 255); lippe = (194, 133, 105, 255)
    b = _ruhe0("archimedes")
    zu = {(x, y): haut for y in (48, 49, 50) for x in range(85, 96) if b[y, x, 3]}
    zu.update(_zeile(48, 85, 94, DUNKEL)); zu.update(_zeile(49, 86, 93, lippe))
    zu.update(_zeile(51, 87, 92, haut)); zu.update(_zeile(52, 89, 91, haut))   # Rest des Schreimunds unten
    zu.update({(93, 51): DUNKEL, (92, 52): DUNKEL})                             # Kinnkante schließen
    # unter der Lippe Bart wie bei Archimedes mit Handtuch (Sebastian 8.12.)
    bart = (192, 203, 220, 255); hautfarben = {(228, 166, 114), (194, 133, 105)}
    for y in range(50, 57):
        for x in range(84, 95):
            if (x, y) in zu and zu[(x, y)][:3] in hautfarben or (x, y) not in zu and b[y, x, 3] and tuple(
                    int(v) for v in b[y, x, :3]) in hautfarben:
                zu[(x, y)] = bart
    halb = dict(zu); halb.update(_zeile(49, 87, 92, INNEN)); halb.update(_zeile(50, 87, 92, lippe))
    offen = dict(zu); offen.update(_zeile(49, 86, 93, INNEN)); offen.update(_zeile(50, 87, 92, ROT))
    offen[(86, 50)] = INNEN; offen[(93, 50)] = INNEN
    return {"feld": _feld(89, 49), "zu": zu, "halb": halb, "offen": offen}


def _leonidas():
    # Ruhebild: brüllt (Zähne Zeile 49, Mundraum 50 bis 52, x 111 bis 115) im schwarzen Bart; zu: Lippen
    bart = (24, 20, 37, 255); lippe = (115, 62, 57, 255)
    zu = {(x, y): bart for y in range(49, 53) for x in range(111, 116)}
    zu.update(_zeile(50, 112, 114, lippe))
    halb = dict(zu); halb.update(_zeile(50, 112, 114, ZAHN)); halb.update(_zeile(51, 112, 114, INNEN))
    return {"feld": _feld(113, 50), "zu": zu, "halb": halb, "offen": {}}


def _maklerin():
    # Ruhebild: Lächeln mit Zähnen (Zeilen 30 bis 33, x 49 bis 55) = offen
    haut = (232, 183, 150, 255); linie = (62, 39, 49, 255)
    zu = dict(_zeile(30, 49, 54, linie)); zu.update(_zeile(31, 50, 55, haut)); zu.update(_zeile(32, 51, 55, haut))
    zu[(54, 33)] = haut
    halb = dict(zu); halb.update(_zeile(31, 51, 54, INNEN))
    return {"feld": _feld(52, 31), "zu": zu, "halb": halb, "offen": {}}


def _moderwort():
    # Gesicht ohne Mund (Sebastians Fassung, keine Nase): kleiner Mund unter dem Nasenschatten (116, 36)
    schatten = (150, 159, 145, 255)
    zu = _zeile(41, 117, 120, schatten)
    halb = dict(_zeile(41, 117, 120, DUNKEL)); halb.update(_zeile(42, 118, 119, INNEN))
    offen = dict(_zeile(41, 117, 120, DUNKEL)); offen.update(_zeile(42, 118, 119, INNEN))
    offen.update({(117, 42): DUNKEL, (120, 42): DUNKEL}); offen.update(_zeile(43, 118, 119, DUNKEL))
    return {"feld": _feld(118, 41), "zu": zu, "halb": halb, "offen": offen}


def _philosoph():
    # Ruhebild: schimpft mit weit offenem Mund im Bart (Zeilen 42 bis 49, x 109 bis 117) = offen
    bart = (192, 203, 220, 255)
    rand = {(24, 20, 37), (62, 39, 49), (255, 255, 255), (115, 62, 57), (184, 111, 80), (228, 166, 114)}
    zu = _ersetzen("philosoph", 109, 42, 117, 49, rand, bart)
    zu.update(_zeile(43, 109, 117, DUNKEL))
    halb = _ersetzen("philosoph", 109, 47, 117, 49, rand, bart)
    return {"feld": _feld(113, 45), "zu": zu, "halb": halb, "offen": {}}


def _rotkaeppchen():
    # Ruhebild: offenes Lächeln (Zeilen 35 bis 38, x 48 bis 55) = offen
    haut = (232, 183, 150, 255); linie = (62, 39, 49, 255)
    zu = {(x, y): haut for y in range(36, 39) for x in range(49, 55)}
    zu.update(_zeile(36, 48, 53, linie))
    halb = dict(zu); halb.update(_zeile(37, 50, 52, INNEN))
    return {"feld": _feld(51, 36), "zu": zu, "halb": halb, "offen": {}}


def _smaugi():
    # Ruhebild: gespitzter offener Mund vorn an der Schnauze (Zeilen 73 bis 80, x 213 bis 223) = offen
    haut = (210, 98, 104, 255); falte = (106, 67, 73, 255)
    innen = {(62, 39, 49), (106, 67, 73), (226, 141, 144), (198, 134, 100), (175, 98, 80)}
    zu = _ersetzen("smaugi", 213, 73, 223, 80, innen, haut)
    zu.update(_zeile(77, 214, 221, falte))
    halb = _ersetzen("smaugi", 213, 73, 223, 80, {(226, 141, 144), (198, 134, 100)}, falte)
    halb.update(_ersetzen("smaugi", 213, 73, 223, 74, innen, haut))
    halb.update(_ersetzen("smaugi", 213, 80, 223, 80, innen, haut))
    return {"feld": _feld(218, 77), "zu": zu, "halb": halb, "offen": {}}


def _steinmetz():
    # Ruhebild: Grinsen mit Zähnen (Zeilen 33 bis 37, x 74 bis 83) = offen
    haut = (184, 111, 80, 255); zahn = {(234, 212, 170)}
    zu = _ersetzen("steinmetz", 74, 33, 83, 37, zahn, haut)
    zu.update(_zeile(35, 76, 83, DUNKEL))
    halb = _ersetzen("steinmetz", 74, 33, 83, 34, zahn, haut)
    halb.update(_ersetzen("steinmetz", 74, 37, 83, 37, zahn, haut))
    return {"feld": _feld(79, 35), "zu": zu, "halb": halb, "offen": {}}


def _opa():
    # Ruhebild: Grinsen mit Zähnen (Zeile 52, x 124 bis 127) = halb; zu: nur der Lippenstrich in Zeile 51
    haut = _farbe_bei("opa", 118, 52); weiss = _farbe_bei("opa", 124, 52)
    zu = _zeile(51, 122, 127, DUNKEL); zu.update(_zeile(52, 123, 127, haut)); zu.update(_zeile(53, 124, 126, haut))
    offen = _zeile(51, 124, 127, weiss); offen.update(_zeile(52, 124, 126, INNEN))
    offen.update({(123, 52): DUNKEL, (127, 52): DUNKEL}); offen.update(_zeile(53, 124, 126, DUNKEL))
    return {"feld": _feld(125, 52), "zu": zu, "halb": {}, "offen": offen}


def _geier():
    # Schnabel: Unterkante Zeile 16 (x 51 bis 57); offen klappt der Unterschnabel auf
    halb = _zeile(17, 52, 56, INNEN)
    offen = dict(_zeile(17, 52, 56, INNEN)); offen.update(_zeile(18, 52, 56, INNEN))
    offen.update(_zeile(19, 53, 55, DUNKEL))
    return {"feld": _feld(54, 17), "zu": {}, "halb": halb, "offen": offen}


def _max():
    # Profil nach rechts, Mundstrich Zeile 49 (x 207 bis 209) an der Kante; halb wie im alten talk gemalt
    rot = (162, 38, 51, 255)
    halb = {(207, 50): DUNKEL, (208, 50): rot, (209, 50): DUNKEL}
    offen = dict(_zeile(49, 206, 209, DUNKEL))
    offen.update({(206, 50): DUNKEL, (207, 50): rot, (208, 50): rot, (209, 50): DUNKEL,
                  (207, 51): DUNKEL, (208, 51): rot, (209, 51): DUNKEL, (208, 52): DUNKEL})
    return {"feld": _feld(207, 50), "zu": {}, "halb": halb, "offen": offen}


# --- 8.12., Nacharbeit nach Sebastians Durchsicht der GIFs: Münder als kleine Karten ---
def _karte(x0, y0, zeilen, farben):
    """Zeilen ab (x0, y0); jedes Zeichen ist ein Schlüssel in farben, '.' lässt das Pixel, wie es ist."""
    return {(x0 + i, y0 + j): farben[z] for j, zeile in enumerate(zeilen) for i, z in enumerate(zeile) if z != "."}


ROT = (162, 38, 51, 255)


def _kalle():
    # Mund mit Zähnen (Zeile 41, x 83/84) unter dem Bartschatten, darunter das Mikrofon
    f = {"d": DUNKEL, "z": ZAHN, "i": INNEN, "r": ROT}
    zu = _karte(80, 41, ["ddddd"], f)
    offen = _karte(80, 41, ["dzzzzd", "irrri", ".iri"], f)
    return {"feld": _feld(83, 42), "zu": zu, "halb": {}, "offen": offen}


def _gerd_glueck():
    # Profil-Grinsen mit Zähnen (x 85 bis 90, Zeilen 34 bis 39) an der Kante x 91; zu: Lippen geschlossen
    haut = (236, 180, 152, 255); f = {"h": haut, "d": DUNKEL, "z": ZAHN, "i": INNEN, "r": ROT}
    zu = _karte(85, 34, ["hhhh", "hhhhhh", "hhhhhh", "dddddd", "hhhhhh", ".hhhhh"], f)
    halb = _karte(85, 34, ["hhhh", "hddddd", "hzzzzz", "hiiiii", "hddddd", ".hhhhh"], f)
    offen = _karte(85, 34, ["hhhh", "hddddd", "hzzzzz", "hiiiii", "hirrri", ".ddddd"], f)
    return {"feld": _feld(88, 37), "zu": zu, "halb": halb, "offen": offen}


def _zappmann():
    # Grinsen mit Zähnen (Zeilen 35 bis 37, x 105 bis 112), Kante x 113
    haut = (230, 176, 146, 255); f = {"h": haut, "d": DUNKEL, "i": INNEN, "r": ROT}
    zu = _karte(105, 35, ["ddddddd", ".hhhhhh", "..hhhhh"], f)
    halb = _karte(105, 35, [".......", "..iiiii", "..ddddd"], f)
    offen = _karte(105, 35, [".......", "..iiiii", "..rrrrr", "..dddd"], f)
    return {"feld": _feld(108, 36), "zu": zu, "halb": halb, "offen": offen}


def _oma():
    # Mundstrich Zeile 42 (x 88 bis 93), Kante x 94; offen wie im alten talk gemalt
    f = {"d": (16, 6, 13, 255), "i": INNEN, "r": ROT}
    halb = _karte(89, 42, ["iiiid", ".ii"], f)
    offen = _karte(89, 42, ["iiiid", "irri", ".ii"], f)
    return {"feld": _feld(91, 43), "zu": {}, "halb": halb, "offen": offen}


def _super_siegfried():
    # Mundstrich Zeile 47 (x 86 bis 92); der Mund öffnet nach oben (Oberlippe), unten bleibt der Strich
    f = {"d": DUNKEL, "i": INNEN, "r": ROT, "l": (62, 39, 49, 255)}
    halb = _karte(86, 46, ["diiiiid"], f)
    offen = _karte(86, 45, [".ddddd.", "diiiiid", "drrrrrd", ".ddddd"], f)
    return {"feld": _feld(89, 46), "zu": {}, "halb": halb, "offen": offen}


def _wonder_wilma():
    # Lippen an der Profilkante (x 118 bis 120, Zeilen 75 bis 77), Mundstrich Zeile 76; links das Lächeln
    lippe = (189, 112, 100, 255); f = {"d": DUNKEL, "i": INNEN, "r": ROT, "l": lippe}
    halb = _karte(117, 76, ["diii", "..ll"], f)
    offen = _karte(116, 76, ["ddiii", ".diri", "..rri", "...ll"], f)
    return {"feld": _feld(119, 77), "zu": {}, "halb": halb, "offen": offen}


def _toadi():
    # dicker Mundstrich Zeilen 45/46 (x 51 bis 55) im weißen Gesicht
    weiss = (252, 246, 236, 255); f = {"w": weiss, "d": (45, 31, 37, 255), "i": INNEN, "r": (176, 70, 82, 255)}
    zu = _karte(52, 45, ["wwww"], f)
    halb = _karte(51, 46, ["drrrd", ".ddd"], f)
    offen = _karte(51, 46, ["diiid", "drrrd", ".ddd"], f)
    return {"feld": _feld(53, 46), "zu": zu, "halb": halb, "offen": offen}


def _archimedes_handtuch():
    # wie Archimedes: gemalter offener Mund (Zeilen 42 und 43, x 140 bis 147) wird geschlossen, Kante x 148
    haut = (228, 166, 114, 255); lippe = (194, 133, 105, 255)
    zu = {(x, y): haut for y in (42, 43) for x in range(140, 148)}
    zu.update(_zeile(42, 141, 147, DUNKEL)); zu.update(_zeile(43, 141, 146, lippe))
    # unter der Lippe Bart statt nacktem Kinn (Sebastian 8.12.): Haut und Reste des Schreimunds werden Bart
    bart = (192, 203, 220, 255)
    zu.update(_zeile(44, 140, 144, bart)); zu.update(_zeile(45, 142, 144, bart)); zu.update(_zeile(46, 143, 144, bart))
    zu.update(_ersetzen("archimedes_handtuch", 140, 44, 146, 49, {(228, 166, 114), (194, 133, 105)}, bart))
    halb = dict(zu); halb.update(_zeile(43, 142, 146, INNEN))
    offen = dict(zu); offen.update(_zeile(43, 141, 147, INNEN)); offen.update(_zeile(44, 142, 144, ROT))
    return {"feld": _feld(144, 42), "zu": zu, "halb": halb, "offen": offen}


MUENDER = {"cicero": _cicero(), "tiro": _tiro(), "brian": _brian(), "hermes": _hermes(), "humbert": _humbert(),
           "nebet": _nebet(), "schreiber": _schreiber(), "zeldina": _zeldina(), "touristin": _touristin(),
           "strassenmusiker": _strassenmusiker(), "goblin_1": _goblin_1(), "zeremonienmeister": _zeremonienmeister()}
MUENDER.update({f: _nach_strich(*v) for f, v in STRICHE.items()})
# Aseprite-Durchgang 4.12.: Mundstrich unter Schnurrbart oder Schnabel (wie STRICHE) und eigene Münder
MUENDER.update({f: _nach_strich(*v) for f, v in {"faecherwedler": (87, 178, 182), "faehrmann": (38, 93, 96),
                                                 "hieron": (39, 81, 86), "ramses": (37, 71, 76),
                                                 "waldemar": (58, 165, 172)}.items()})
MUENDER.update({"alwin": _alwin(), "archimedes": _archimedes(), "leonidas": _leonidas(), "maklerin": _maklerin(),
                "moderwort": _moderwort(), "philosoph": _philosoph(), "rotkaeppchen": _rotkaeppchen(),
                "smaugi": _smaugi(), "steinmetz": _steinmetz()})
MUENDER["opa"] = _opa()   # 8.12.
MUENDER["max"] = _max()
MUENDER.update({"geier": _geier(), "archimedes_handtuch": _archimedes_handtuch(), "kalle": _kalle(),
                "gerd_glueck": _gerd_glueck(), "zappmann": _zappmann(), "oma": _oma(),
                "super_siegfried": _super_siegfried(), "wonder_wilma": _wonder_wilma(), "toadi": _toadi()})
# 8.12.: Mundstrich im Ruhebild (Zeile, x von, x bis); Fächerwedler in Gelb ist der Kopf von faecherwedler
MUENDER.update({f: _nach_strich(*v) for f, v in {"grimmzahn": (71, 67, 73), "stabmacher": (32, 122, 125),
                                                 "gepard": (26, 108, 111), "faecherwedler_gelb": (46, 54, 58),
                                                 "strassenmusiker_w3": (36, 62, 65)}.items()})
MUENDER["faehrmann"]["zu"] = _zeile(38, 93, 96, (62, 39, 49, 255))   # unter dem Schnurrbart kein Strich gemalt


# --- 8.12.: Figuren, deren altes talk schon ein gemaltes Mundbild hat (Ruhebild + Mund, sonst gleich) ---
# Je Figur das Bild aus talk (nach dem Umbau: reden_pose) mit dem Sprechmund. Was es gegenüber dem Ruhebild
# ändert, ist der Mund. Ist er höchstens zwei Zeilen hoch, gilt er als halb und offen bekommt eine Zeile mehr;
# sonst gilt er als offen und halb verliert unten eine Zeile. zu ist das Ruhebild.
AUS_TALK = {"pixel": 1, "schmidt": 2, "gerd_glueck": 2, "kalle": 2, "mutter": 1, "modell_0815": 2,
            "hausmeister": 2, "orakel_oma": 2, "herr_vier": 2, "deckert": 2, "kommissar": 2, "sitcom_vater": 2,
            "morphaeus": 2, "oma": 1, "gollo": 0, "fbi_agent": 2, "zappmann": 2, "erzaehler": 2,
            "sitcom_mutter": 2, "super_siegfried": 2, "fledermann": 2, "sitcom_sohn": 2, "dr_werbepause": 2,
            "klon": 2, "hyaene": 2, "rebellin": 2, "troedel_experte": 2, "sicherheitsmann": 2, "rebell": 2,
            "frau_regenschirm": 2, "zeldina_finale": 1, "opa_hologramm": 1, "schmidt_ohne_brille": 2,
            "kalle_ohne_laptop": 2, "sitcom_vater_kiste": 2, "junger_zappmann": 2,
            "toadi": ("talk_alt", 2, 3), "wonder_wilma": ("talk", 2, 0),
            "empfangsdame": ("talk", 2, 0), "wettkandidat": ("talk", 2, 0)}
# Bildschirm statt Mund: halb ist die Mischung aus dunkel und leuchtend
LEUCHTEN = {"modell_0815", "hausmeister"}


def _dunkel(c):
    return int(c[0]) + int(c[1]) + int(c[2]) < 200


def _aus_talk(fid, k):
    """k: Bildnummer in talk, oder (Animation, Bild, Bezugsbild): dann gilt nur, was sich gegenüber dem
    Bezugsbild derselben Animation ändert, verschoben auf das Ruhebild (Kopf steht dort etwas anders)."""
    d, zellen = laden(fid)
    A = d["animationen"]
    ruhe = bilder(d, zellen, "ruhe_gemalt" if "ruhe_gemalt" in A else "idle")[0]
    if isinstance(k, int):
        t = bilder(d, zellen, "reden_pose" if "reden_pose" in A else "talk")[k]
    else:
        anim, k, ref = k
        anim = "reden_pose" if anim == "talk" and "reden_pose" in A else anim
        alle = bilder(d, zellen, anim)
        ys, xs = np.where(np.any(alle[k] != alle[ref], axis=2))
        _, dx, dy = verschiebung(ruhe, alle[ref], int(ys.min()) - 6, int(ys.max()) + 7, int(xs.min()) - 8,
                                 int(xs.max()) + 9, 3)
        t = ruhe.copy()
        t[ys + dy, xs + dx] = alle[k][ys, xs]
    ys, xs = np.where(np.any(t != ruhe, axis=2))
    farbe = lambda b, x, y: tuple(int(v) for v in b[y, x])   # noqa: E731
    muster = {(int(x), int(y)): farbe(t, x, y) for x, y in zip(xs, ys)}
    spalten = {}
    for x, y in muster:
        spalten.setdefault(x, []).append(y)
    feld = _feld((int(xs.min()) + int(xs.max())) // 2, (int(ys.min()) + int(ys.max())) // 2)
    if fid in LEUCHTEN:
        halb = {p: tuple((int(a) + int(b)) // 2 for a, b in zip(c, farbe(ruhe, *p))) for p, c in muster.items()}
        return {"feld": feld, "zu": {}, "halb": halb, "offen": muster}
    hell = [c for c in muster.values() if not _dunkel(c)]
    innen = max(set(hell), key=hell.count) if hell else INNEN
    dunkelste = min(muster.values(), key=lambda c: sum(c[:3]))
    rand = (min(spalten), max(spalten)) if len(spalten) > 2 else ()
    if int(ys.max()) - int(ys.min()) <= 1:
        offen = dict(muster)
        for x, yy in spalten.items():
            u = max(yy)
            unter = ruhe[u + 1, x]
            if x in rand or unter[3] == 0 or _dunkel(unter):
                continue
            if _dunkel(muster[(x, u)]):
                offen[(x, u)] = innen
            offen[(x, u + 1)] = dunkelste
        if offen == muster:
            # Animationsprüfung 10.12.2026 (Deckert, Herr Vier, Hyäne): unter dem Mund liegt Kontur oder Bart,
            # offen konnte nicht nach unten wachsen und war gleich halb. Dann ist der gemalte Mund „offen“ und
            # halb ist schmaler: die äußeren Spalten bleiben wie im Ruhebild, bei zwei Zeilen auch die untere.
            halb = dict(muster)
            if int(ys.max()) > int(ys.min()):
                for x, yy in spalten.items():
                    if len(yy) >= 2:
                        halb[(x, max(yy))] = farbe(ruhe, x, max(yy))
            elif rand:
                for x in rand:
                    for y in spalten[x]:
                        halb[(x, y)] = farbe(ruhe, x, y)
            return {"feld": feld, "zu": {}, "halb": halb, "offen": muster}
        return {"feld": feld, "zu": {}, "halb": muster, "offen": offen}
    halb = dict(muster)
    for x, yy in spalten.items():
        u = max(yy)
        if len(yy) >= 2:
            halb[(x, u)] = farbe(ruhe, x, u)
            halb[(x, u - 1)] = muster[(x, u)] if _dunkel(muster[(x, u)]) else dunkelste
    return {"feld": feld, "zu": {}, "halb": halb, "offen": muster}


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
    m = MUENDER[fid] if fid in MUENDER else _aus_talk(fid, AUS_TALK[fid])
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
    for fid in sys.argv[1:] or [*MUENDER, *AUS_TALK]:
        print(umbauen(fid))
    return 0


if __name__ == "__main__":
    sys.exit(main())
