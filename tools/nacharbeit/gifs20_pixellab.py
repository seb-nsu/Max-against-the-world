"""Paket P20 (22.12.2026): GIF-Liste Nr. 44–53 mit PixelLab.

Die Bewegung folgt Sebastians Gemini-GIFs vom 22.12., die Pixel zeichnet PixelLab (animate_image_pixminimax) aus den
gezeichneten Posen des Spiels: Anfang und Ende sind festgehalten, der Ablauf aus dem GIF steht im Prompt. Bei Goblin
und Klon (Becher über dem Kopf, Knie hoch mit Tasse) gibt es die Endpose im Spiel nicht; dort ist das auf
Sprite-Größe gebrachte GIF-Bild das Ende, genommen werden nur die Bilder davor in den Farben des Stands.
Kalles Hocke ist die auf 0,88 verkleinerte aus Paket P2 (Sebastian 21.12.: „im ersten Bild sehr groß“). Seine graue
Hose hielt PixelLab für Hintergrund und machte sie durchsichtig; die Läufe entstanden deshalb auf deckendem Magenta
und wurden danach freigestellt. Der Laptop ist in allen Bildern grau wie im Stand (in den alten Posen war er blau).
Leonidas' Ausfallschritt hat die helle Haut des Stands (in der alten Pose war sie dunkelbraun).

Rohbilder: quellen/stufe_c/pl20_<name>.png (Streifen gleich breiter Bilder; Bild 0 = Anfangspose). Die Figur sitzt
darin wie in der Zelle: waagerecht mittig, 4 Zeilen Luft unten. Reicht die Bewegung über die Zelle, wird der Bogen
beidseits gleich weit und oben erweitert; der Fußpunkt bleibt.
Das Skript liest den Arbeitsstand und ist wiederholbar, auch nach dem Merge anderer Änderungen an der Figur.
Aufruf: python3 tools/nacharbeit/gifs20_pixellab.py [fid ...]
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (Bogen, anhaengen, krumen_weg)
from stufe_c_finale import _hoeher  # noqa: E402
from stufe_c_welt3 import breiter  # noqa: E402

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
KONTUR = (24, 20, 37, 255)
UNTEN = 4   # Zeilen Luft unter der Figur in den Rohbildern


def _hin_her(vor, halten, zurueck=None):
    """Hinweg, Halt, Rückweg über dieselben Bilder (ohne zurueck: jedes)."""
    return vor + halten + (vor[::-1] if zurueck is None else zurueck)


# (fid, anim): Bilder als (Streifen, Breite, Bildnummern), Folge über die fortlaufenden Nummern, ms je Schritt
PLAN = {
    # 44: hebt den Becher mit beiden Händen über den Kopf und gähnt; 0 = Stand
    ("goblin_2", "gaehnen"): ([("goblin_2_gaehnen", 176, range(0, 9))],
                              _hin_her([0, 0, 0, 1, 2, 3, 4, 5, 6, 7], [8, 8, 8, 8, 7, 8, 8, 8, 8]), 100),
    # 45: bleibt stehen, schaut in die Tasche (1–6), kramt (8–14), läuft wieder los
    ("hermes", "tasche"): ([("hermes_tasche_hin", 200, [0, 2, 3, 4, 5, 6, 7, 8]),
                            ("hermes_tasche_kramen", 200, range(1, 8))],
                           _hin_her([0, 1, 2, 3, 4, 5, 6, 7], [*range(8, 15), 7, *range(8, 15), 7]), 90),
    # 46: lacht los (1–8), schüttelt sich, kippt um (9–19), kugelt auf dem Rücken (20), kommt wieder hoch
    ("hyaene", "lachen"): ([("hyaene_lachen_hin", 208, range(0, 9)), ("hyaene_lachen_umfallen", 208, range(1, 13))],
                           [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 7, 6, 5, 6, 7, 8, 8, *range(9, 21),
                            20, 19, 19, 20, 20, 19, 19, 20, 20, 19, 19, 20,
                            18, 17, 16, 15, 14, 12, 10, 9, 8, 7, 4, 3, 2, 1, 0], 80),
    # 47: stellt den Laptop ab, dabei rutscht das Blatt aus der Weste und fällt zu Boden (2–5); hebt es auf (11–13),
    # steht auf (14–16), liest (17). Zurück steckt er es in der Hocke wieder in die Weste (6)
    ("kalle", "tabelle"): ([("kalle_ablegen", 256, range(2)), ("kalle_blatt", 256, range(5)),
                            ("kalle_ablegen", 256, range(2, 6)), ("kalle_tabelle", 256, range(7))],
                           _hin_her([0, 0, 1, 2, 3, 4, 5, 5, 11, 12, 12, 13, 14, 15, 16], [17] * 10,
                                    [16, 15, 14, 6, 6, 10, 9, 8, 7, 1, 0]), 90),
    # 48: hebt den freien Arm, streckt ihn aus und zeigt
    ("kalle", "zeigen"): ([("kalle_zeigen", 256, [0, 1, 2, 3, 9, 12])], _hin_her([0, 0, 1, 2, 3, 4], [5] * 8), 90),
    # 49: stellt den Laptop ab, fährt aus der Hocke hoch und reißt die Fäuste hoch
    ("kalle", "jubel"): ([("kalle_ablegen", 256, range(6)), ("kalle_jubel", 256, range(7))],
                         _hin_her([0, *range(0, 10)], [10, 11, 12, 12, 11, 10, 11, 12, 12, 11, 10, 11, 12, 12, 11],
                                  [*range(9, -1, -1)]), 90),
    # 50: hebt das Knie, schaut auf den Hausschuh und wippt mit dem Fuß; die Tasse bleibt in der Hand
    ("klon", "hausschuh"): ([("klon_hausschuh", 208, [0, 2, 3, 4, 5, 6, 7])],
                            _hin_her([0, 0, 1, 2, 3, 4, 5], [6, 6, 5, 4, 5, 6, 6, 5, 4, 5, 6, 6]), 90),
    # 51: dreht sich um, bis der Rücken zum Betrachter zeigt, schaut nach links, dreht sich zurück
    ("kommissar", "umsehen"): ([("kommissar_umsehen", 232, [0, 1, 2, 3, 4, 5, 6, 7, 8, 12])],
                               _hin_her([0, *range(0, 9)], [9] * 10), 100),
    # 52: beugt sich vor, greift weit nach vorn und zieht die Hand heran; endet in der gezeichneten Greifpose.
    # Kopf und Zigarre sind in allen Bildern die des Stands, das Buch behält seinen dunklen Einband
    ("kommissar", "abfuehren"): ([("kommissar_abfuehren", 232, range(0, 15))], [*range(0, 15)], 85),
    # 53: tritt in den Ausfallschritt, stützt die Hände auf das Knie, federt nach und richtet sich auf
    ("leonidas", "dehnen"): ([("leonidas_dehnen", 256, [0, 2, 3, 4, 5, 6, 7, 12])],
                             _hin_her([0, *range(0, 7)], [7, 7, 7, 7, 6, 5, 6, 7, 7, 7, 6, 5, 6, 7, 7, 7]), 100),
    # Leonidas nachgezogen (Prüfbericht 23.12., R6-PR-304): Pfeife aus Paket P11 (PR 158), Kopf, Beine und Schuhe
    # sind die des Stands; beim Halten kippt die Pfeife zwischen den Fingern (9, 10)
    ("leonidas", "pfeife_drehen"): ([("leonidas_pfeife_drehen", 256, range(0, 11))],
                                    _hin_her([0, 0, 1, 2, 3, 4, 5, 6, 7],
                                             [8, 8, 9, 8, 10, 8, 8, 9, 8, 10, 8, 8, 8]), 120),
    # Gang und Rückwärtsgang: Beine im Schnitt des Stands (tools/lauf_rig/leonidas_beine.py, 24.12.)
    ("leonidas", "walk"): ([("leonidas_gang", 256, range(0, 8))], [], 100),
    ("leonidas", "rueckwaerts"): ([("leonidas_gang", 256, range(7, -1, -1))], [], 100),
    # Animationsprüfung 24.12.: Er dreht sich beim Schrei nicht mehr nach links weg. Die Hand löst sich von der
    # Hüfte (1), der Kopf geht in den Nacken (2), Schrei mit bebendem Kopf (3, 4). Dann greift die Hand über die
    # Brust zur Pfeife (5, 8, 7), Pfiff (9), Zeigen (10, 6) und zurück an die Hüfte (11)
    ("leonidas", "bruellen"): ([("leonidas_bruellen", 256, range(0, 12))],
                               [0, 1, 2, 3, 3, 4, 3, 4, 3, 4, 3, 4, 3, 4, 3, 3, 2, 11, 5, 8, 8, 7,
                                *[9] * 11, *[10] * 11, 6, 11, 0, 0], 120),
}


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def streifen(name, w):
    s = np.asarray(Image.open(QUELLEN / f"pl20_{name}.png").convert("RGBA"))
    return [s[:, x:x + w].copy() for x in range(0, s.shape[1], w)]


def farben(bilder):
    px = np.concatenate([c[c[..., 3] > 127][:, :3] for c in bilder])
    return np.unique(px, axis=0).astype(int)


def auf_palette(c, pal):
    """Jeden Pixel auf die nächste Farbe der gezeichneten Posen setzen, Ränder hart."""
    n = np.zeros_like(c)
    a = c[..., 3] > 127
    d = ((c[a][:, None, :3].astype(int) - pal[None]) ** 2).sum(-1)
    n[a, :3] = pal[d.argmin(1)]
    n[a, 3] = 255
    return n


def fussreihe(c):
    """Unterste Zeile der Figur, ohne lose Bodenstriche unter den Schuhen (Goblin, Leonidas im Stand)."""
    lab, n = sc.ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
    groesste = 1 + int(np.argmax(sc.ndimage.sum(lab > 0, lab, range(1, n + 1))))
    return int(np.nonzero((lab == groesste).any(1))[0].max())


def zehen(c):
    """Am hinteren Schuh fehlten die Linien zwischen den Zehen und der Rand der Haut (durchsichtige Pixel)."""
    haut = (c[..., 3] > 0) & (c[..., 0] > 170)
    nachbar = np.zeros_like(haut)
    nachbar[:, 1:] |= haut[:, :-1]
    nachbar[:, :-1] |= haut[:, 1:]
    nachbar[1:] |= haut[:-1]
    nachbar[:-1] |= haut[1:]
    rosa = (c[..., 0] > 150) & (c[..., 1] < 100) & (c[..., 2] > 100)   # Rest des Magenta-Hintergrunds
    c[(nachbar & (c[..., 3] == 0)) | (rosa & (c[..., 3] > 0))] = KONTUR


def sohle(c):
    """Leonidas' vorderem Schuh fehlte die Sohle: nur ihr unterer Strich lag lose zwei Zeilen unter dem Fuß
    (Sebastian 22.12.). Zwischen Fuß und Strich die braune Sohle der anderen Sandale einsetzen."""
    dunkel = (c[..., 3] > 0) & (c[..., :3].astype(int).sum(2) < 130)
    for y in range(c.shape[0] - 12, c.shape[0]):
        # der Strich: 23 dunkle Pixel nebeneinander, nichts darunter
        xs = np.nonzero(dunkel[y])[0]
        for teil in np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1):
            if not 17 <= len(teil) <= 23 or c[y + 1, teil[0]:teil[-1] + 1, 3].any():
                continue
            x1, x0 = teil[-1] + 1, teil[-1] + 1 - 31   # Spitze und Ferse
            if c[y - 2:y, x0:teil[0], 3].any():   # dort steht schon der andere Fuß davor
                x0 = teil[0]
            oben = c[y - 3, x0:x1]
            hell = oben.astype(int)
            grau = (hell[:, 2] > 90) & (hell[:, 0] - hell[:, 2] < 40)   # vom Hintergrund übrig
            oben[(oben[:, 3] == 0) | grau] = KONTUR
            c[y - 2:y, x0:x1] = (115, 62, 57, 255)
            c[y - 2:y, [x0 - 1, x1]] = KONTUR
            c[y, x0:x1] = KONTUR
            zehen(c[y - 8:y + 2, max(0, teil[0] - 60):teil[0] - 32])
            return c
    return c


def goblin_schuh(c):
    """Goblin 2: Unter dem vorderen Schuh lag dessen Sohle als loser Strich, dazwischen fehlten Zeilen (R6-PR-311).
    Im Stand die Lücke füllen; in den PixelLab-Bildern den Schuh um dieselben drei Zeilen verlängern."""
    f = fussreihe(c)
    x0 = (c.shape[1] - 96) // 2
    braun = (115, 62, 57, 255)
    if f + 3 < c.shape[0] and c[f + 3, :, 3].any() and not c[f + 1, :, 3].any():
        c[f:f + 2, x0 + 24:x0 + 46] = braun
        c[f + 1, [x0 + 23, x0 + 46]] = c[f, x0 + 23]
        c[f + 2, x0 + 32:x0 + 45] = braun
    elif f + 3 < c.shape[0] and not c[f + 1:, :, 3].any():
        teil = c[f - 2:f + 1, :x0 + 47].copy()
        c[f - 2:f + 1, :x0 + 47] = c[f - 3, :x0 + 47]
        c[f + 1:f + 4, :x0 + 47] = teil
    return c


def rosa_weg(c):
    """Einzelne rosa Pixel außen an der Kontur: Reste des Magenta-Hintergrunds (Prüfbericht R6-PR-310)."""
    r, g, b = (c[..., i].astype(int) for i in range(3))
    c[(c[..., 3] > 0) & (r > g + 35) & (b > g + 25) & (r > 90)] = 0
    return c


def zeilen_kuerzen(b):
    """Leere Zeilen am Bogenende weg, sonst rechnet cq_figur.gd die Figur zu hoch."""
    zeilen = -(-max(v["von"] + v["bilder"] for v in b.d["animationen"].values()) // b.sp)
    assert not b.im[zeilen * b.H:, ..., 3].any()
    b.im = b.im[:zeilen * b.H].copy()
    b.orig = np.zeros_like(b.im)


def bauen(fid, namen):
    b = Bogen(fid)
    if fid == "leonidas":
        for v in b.d["animationen"].values():
            for i in range(v["von"], v["von"] + v["bilder"]):
                z, sp = divmod(i, b.sp)
                teil = b.im[z * b.H:(z + 1) * b.H, sp * b.W:(sp + 1) * b.W]
                teil[:] = rosa_weg(sohle(teil.copy()))
    if fid == "goblin_2":
        for i in range(max(v["von"] + v["bilder"] for v in b.d["animationen"].values())):
            z, sp = divmod(i, b.sp)
            teil = b.im[z * b.H:(z + 1) * b.H, sp * b.W:(sp + 1) * b.W]
            if teil[..., 3].any():
                teil[:] = goblin_schuh(teil.copy())
    pal = farben([b.get("idle", 0)] + [streifen(n, w)[k] for an in namen for n, w, _ in PLAN[(fid, an)][0]
                                       for k in ([0] if n in ENDE_AUS_GIF else [0, -1])])
    pal = pal[~(pal[:, None] == np.array(OHNE_FARBE.get(fid, [(-1, -1, -1)]))).all(2).any(1)]
    luft = b.H - 1 - fussreihe(b.get("idle", 0))   # Fußhöhe des Stands (Kalle und Klon: 8 Zeilen über dem Rand)
    schuhe = {"leonidas": sohle, "goblin_2": goblin_schuh}.get(fid, lambda c: c)
    fertig = {}
    for an in namen:
        fertig[an] = []
        for name, w, nummern in PLAN[(fid, an)][0]:
            roh = streifen(name, w)
            for k in nummern:
                c = sc.krumen_weg(auf_palette(schuhe(roh[k]), pal), 30)
                runter = 0 if name in OHNE_SCHIEBEN else c.shape[0] - 1 - UNTEN - luft - fussreihe(c)
                fertig[an].append(sc.schieben(c, 0, runter))
    # Zelle so weit vergrößern, dass jede Bewegung hineinpasst
    links = rechts = oben = 0
    for c in (c for l in fertig.values() for c in l):
        ys, xs = np.nonzero(c[..., 3] > 0)
        x0 = (c.shape[1] - b.W) // 2
        links, rechts = max(links, x0 - xs.min()), max(rechts, xs.max() - (x0 + b.W - 1))
        oben = max(oben, c.shape[0] - UNTEN - ys.min() - b.H)
    seite = int(max(links, rechts))
    if seite:   # 2 Spalten Luft, damit nichts den Zellrand berührt
        seite += 2
        breiter(b, b.W + 2 * seite)
    _hoeher(b, int(oben))
    for an in namen:
        zellen = []
        for c in fertig[an]:
            x0, y0 = (c.shape[1] - b.W) // 2, c.shape[0] - UNTEN - b.H
            rand = ((max(0, -y0), 0), (max(0, -x0), max(0, x0 + b.W - c.shape[1])), (0, 0))
            c = np.pad(c[max(0, y0):c.shape[0] - UNTEN, max(0, x0):x0 + b.W], rand)
            assert c.shape[:2] == (b.H, b.W), (fid, an, c.shape, b.H, b.W)
            zellen.append(c)
        a = b.anim(an)
        for i in range(a["von"], a["von"] + a["bilder"]):   # alte Zellen leeren, außer eine andere Animation zeigt darauf
            if any(v["von"] <= i < v["von"] + v["bilder"] for n, v in b.d["animationen"].items() if n != an):
                continue
            z, sp = divmod(i, b.sp)
            b.im[z * b.H:(z + 1) * b.H, sp * b.W:(sp + 1) * b.W] = 0
        a["bilder"] = 0
        sc.anhaengen(b, an, zellen)
        _, folge, a["ms"] = PLAN[(fid, an)]
        if folge:
            a["folge"] = folge
        print(f"{fid} {an}: {len(zellen)} Bilder, {len(a.get('folge', zellen)) * a['ms'] / 1000:.1f} s, Zelle {b.W}×{b.H}")
    zeilen_kuerzen(b)
    for an, v in b.d["animationen"].items():   # keine Animation darf auf leere Zellen zeigen
        assert all(b.get(an, i)[..., 3].any() for i in range(v["bilder"])), (fid, an)
    b.speichern()


OHNE_SCHIEBEN = {"leonidas_gang"}   # steht schon auf der Fußlinie (Standfuß wechselt zwischen nah und fern)
# Farben, die im Bogen vorkommen, aber nicht in die Bewegung gehören: Kalles grelles Orange (Schuh) flackerte in der
# Weste, das Rosa am Rand von Leonidas ist ein Rest des Magenta-Hintergrunds
OHNE_FARBE = {"kalle": [(239, 163, 39)], "leonidas": [(181, 80, 136)]}
ENDE_AUS_GIF = {"goblin_2_gaehnen", "klon_hausschuh"}   # letztes Bild ist ein GIF-Bild: nicht in die Palette


if __name__ == "__main__":
    for f in sys.argv[1:] or dict.fromkeys(k[0] for k in PLAN):
        bauen(f, [an for g, an in PLAN if g == f])
