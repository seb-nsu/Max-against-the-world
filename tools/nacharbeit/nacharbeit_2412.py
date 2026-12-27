#!/usr/bin/env python3
"""Nacharbeit vom 24.12.2026: 30 Punkte aus Sebastians Urteilen auf der Übersichtsseite, dazu die abgenommenen
Max-Gesten aus Runde 7 und die Kapsel-Bewegungen aus PR 160.

Die Bilder stammen aus PixelLab (edit_image_pro_flash für die Schlüsselposen, pixminimax für die Bewegung) und liegen
gesäubert als Streifen in quellen/nacharbeit_2412/<figur>_<bewegung>.png. Das Skript setzt sie ins Blatt der Figur:
alte Zellen der Bewegung fliegen heraus, die neuen kommen ans Ende, Nummern und Mundbilder ziehen mit. Es liest den
Arbeitsstand und ist wiederholbar, auch nach einem Merge von main.

Aufruf: python3 tools/nacharbeit/nacharbeit_2412.py [figur …]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
Q = Path(__file__).parent / "quellen/nacharbeit_2412"
MUND = R / "game/daten/mund/figuren.json"
BREIT = 16384  # größte Texturbreite, die alle Grafikkarten können


def hin_zurueck(n: int, halt: int) -> list:
    """0 bis n, dort halt Bilder stehen, wieder zurück"""
    return [*range(n + 1), *[n] * halt, *range(n - 1, -1, -1)]


# Figur → Bewegung: (Zahl der Zellen, Folge, ms je Bild, Schleife[, schritt_px])
TEILE = {
    "max": {
        "benutzen": (5, hin_zurueck(4, 2), 120, False),
        "mit_energiezelle": (5, [0, 1, 2, 3, 4], 100, False),
        "mit_kornsack": (9, list(range(9)), 110, False),
        # kauen (0 Stand, 1–12), dann wächst die Blase (13–16); danach übernimmt welt_2.gd die fliegende Blase
        "kaugummi": (17, [0, *range(1, 13), *range(5, 13), 13, 14, 15, *[16] * 8], 130, False),
        "melken": (11, list(range(11)), 130, True),
        "gehen_vorn": (12, list(range(12)), 75, True, 58),
        "gehen_hinten": (10, list(range(10)), 90, True, 58),
        "hexenschuss_gehen": (19, list(range(19)), 50, True, 60),
        "wenden": (9, list(range(9)), 90, False),
        "diskus": (17, list(range(17)), 100, False),
        "muenze_werfen": (15, [0, 1, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 11, 12, 13, 14], 90, False),
        "gezogen": (13, list(range(13)), 60, False),
        "aufrappeln": (9, list(range(9)), 110, False),
        "landung": (1, [0], 200, True),
        # Schuh greifen, dreimal ziehen, ab; Sand rieselt zweimal; Schuh wieder an, zurück in die Landung
        "sneaker": (
            21,
            [0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 6, 7, 8, 9, 10, 11, 12, *range(13, 21), *range(13, 21)]
            + [12, 11, 10, 9, 8, 4, 3, 2, 1, 0],
            110,
            False,
        ),
        "teig_gesicht": (19, [*range(19), 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 7], 90, False),
        "barfuss": (12, list(range(12)), 60, True, 124),
        # abgenommen in Runde 7
        "goldene_fernbedienung": (3, [0] * 1 + [1] + [2] * 5 + [1, 0], 120, False),
        "handy": (4, [0, 0, 0, 1, 2, *[3] * 9, 2, 1, 0, 0, 0], 120, False),
        "hinknien_dose": (10, [0, 0, 1, 2, 3, 4, 5, 5, 6, 7, 8, *[9] * 12, 8, 7, 6, 2, 1, 0, 0, 0], 80, False),
        "hinknien_tasse": (10, [0, 0, 1, 2, 3, 4, 5, 5, 6, 7, 8, *[9] * 12, 8, 7, 6, 2, 1, 0, 0, 0], 80, False),
        "kopf_schuetteln": (5, [0, 1, 2, 2, 3, 4, 3, 2, 3, 4, 3, 1, 0], 120, False),
        "mit_drachenei": (3, [0, 1, 2], 80, False),
        "ruecken_halten": (4, [0, 0, 1, 2, 2, 3, 3, 3, 3, 2, 1, 0, 0], 200, False),
        "zeigen": (4, [0, 0, 0, 0, 1, 2, *[3] * 13, 2, 1, 0, 0, 0, 0], 80, False),
        # abgenommen in PR 160
        "kapsel_einsteigen": (6, [0, 0, 1, 2, 3, 4, *[5] * 6], 80, False),
        "kapsel_aussteigen": (6, [5, 5, 5, 5, 5, 4, 3, 2, 1, 0, 0], 80, False),
    },
    "oma": {
        "arme_verschraenken": (4, hin_zurueck(3, 14), 100, False),
        "gabel": (9, [0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 4, 5, 6, 7, 8, 2, 1, 0], 120, False),
        "haende_huefte": (4, hin_zurueck(3, 14), 110, False),
        # Keks zum Mund, abbeißen, mit gesenktem Keks kauen, noch einmal kauen, Hand wieder herunter
        "keks_beissen": (25, [*range(25), *range(14, 25), 1, 0], 130, False),
        "kuchen_schneiden": (13, [0, 1, 2, 3, 4, *range(5, 13), *range(5, 13), *range(5, 13), 4, 3, 2, 1, 0], 85, False),
    },
    "opa": {
        "erklaeren": (12, list(range(12)), 170, True),
        "reden_pose": (12, list(range(12)), 140, True),
        "suchen": (21, [*range(21), *range(9, 21), 8, 7, 6, 5, 4, 3, 2, 1, 0], 90, False),
        "ei_einsetzen": (6, [0, 0, 2, 3, 4, 5, *[1] * 12, 5, 4, 3, 2, 0, 0], 120, False),
    },
    "mutter": {"walk": (10, list(range(10)), 90, True, 108)},
    "archimedes_handtuch": {
        "heureka_posen": (11, [10, 0, 1, 2, 3, 4, 4, 5, 4, 4, 5, 4, 4, 4, 6, 7, 8, 9, 10], 90, False),
    },
    "zombie": {
        "idle": (12, list(range(12)), 85, True),
        "umfallen": (13, [0, *range(4, 13)], 80, False),
    },
}
# Alle übrigen Bilder der Mutter tragen dieselben Turnschuhe wie im Gang (Streifen mutter_rest, Reihenfolge des Blatts)
REST = {"mutter": "mutter_rest"}
# Käsemann (Max mit Maske und Umhang): nur Bewegungen, die er im Spiel macht
KAESEMANN = ("benutzen", "gehen_vorn", "gehen_hinten", "zeigen")


def streifen(fig: str, name: str, n: int) -> list:
    s = np.asarray(Image.open(Q / f"{fig}_{name}.png").convert("RGBA"))
    assert s.shape[1] % n == 0, (fig, name, s.shape, n)
    b = s.shape[1] // n
    return [s[:, i * b : (i + 1) * b] for i in range(n)]


def anpassen(z: np.ndarray, w: int, h: int) -> np.ndarray:
    """Zelle auf w × h bringen, Fußmitte unten in der Mitte"""
    if z.shape[:2] == (h, w):
        return z
    o = np.zeros((h, w, 4), np.uint8)
    x = (w - z.shape[1]) // 2
    y = h - z.shape[0]
    assert x >= 0 and y >= 0, (z.shape, w, h)
    o[y:, x : x + z.shape[1]] = z
    return o


def lesen(fig: str):
    d = json.loads((R / f"game/daten/figuren/{fig}.json").read_text(encoding="utf-8"))
    b = np.asarray(Image.open(R / f"game/grafik/figuren/{fig}.png").convert("RGBA"))
    w, h = d["bild"]
    sp = int(d.get("spalten", 0)) or b.shape[1] // w

    def zelle(n):
        r, c = divmod(n, sp)
        return b[r * h : (r + 1) * h, c * w : (c + 1) * w]

    return d, zelle


def bauen(fig: str, neu: dict, rest: bool = False) -> None:
    """neu: Bewegung → (Zellen, Angaben); rest: übrige Bilder aus dem Streifen REST (nur die erste Nacharbeit)"""
    d, zelle = lesen(fig)
    anims = d["animationen"]
    alt = sorted({a["von"] + i for n, a in anims.items() if n not in neu for i in range(a["bilder"])})
    bilder = [zelle(k) for k in alt]
    if rest and fig in REST:
        s = np.asarray(Image.open(Q / f"{REST[fig]}.png").convert("RGBA"))
        assert s.shape[1] % len(alt) == 0, (fig, s.shape, len(alt))
        b = s.shape[1] // len(alt)
        bilder = [s[:, i * b : (i + 1) * b] for i in range(len(alt))]
    # Neue Zellen kommen an die Stelle der alten Bewegung (Bild 0 bleibt der Stand), ganz neue ans Ende
    stelle = {name: anims[name]["von"] if name in anims else 10**9 for name in neu}
    folge = [(k, 1, ("alt", k, z)) for k, z in zip(alt, bilder)]
    folge += [(v, 0, ("neu", name, None)) for name, v in stelle.items()]
    folge.sort(key=lambda e: e[:2])
    platz, bilder = {}, []
    for _, _, (art, was, z) in folge:
        if art == "alt":
            platz[was] = len(bilder)
            bilder.append(z)
            continue
        zellen, werte = neu[was]
        anims[was] = {"von": len(bilder), "bilder": len(zellen), **werte}
        bilder += zellen
    for n, a in anims.items():
        if n not in neu:
            a["von"] = platz[a["von"]]
    w = max(z.shape[1] for z in bilder)
    h = max(z.shape[0] for z in bilder)
    bilder = [anpassen(z, w, h) for z in bilder]
    n = len(bilder)
    spalten = min(n, BREIT // w)
    zeilen = -(-n // spalten)
    blatt = np.zeros((zeilen * h, spalten * w, 4), np.uint8)
    for i, z in enumerate(bilder):
        r, c = divmod(i, spalten)
        blatt[r * h : (r + 1) * h, c * w : (c + 1) * w] = z
    d["bild"] = [w, h]
    d.pop("spalten", None)
    if zeilen > 1:
        d["spalten"] = spalten
    Image.fromarray(blatt).save(R / f"game/grafik/figuren/{fig}.png")
    (R / f"game/daten/figuren/{fig}.json").write_text(
        json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    # Mundbilder zählen nach Zellen
    m = json.loads(MUND.read_text(encoding="utf-8"))
    if fig in m:
        if "stufen" in m[fig]:
            m[fig]["stufen"] = [[platz[k] for k in stufe] for stufe in m[fig]["stufen"]]
        elif m[fig].get("zu") in platz:
            m[fig]["zu"] = platz[m[fig]["zu"]]
        MUND.write_text(json.dumps(m, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{fig}: {len(neu)} Bewegungen neu, {n} Zellen {w}x{h}, Blatt {blatt.shape[1]}x{blatt.shape[0]}")


def angaben(t: tuple) -> dict:
    _, folge, ms, schleife = t[:4]
    a = {"ms": ms, "schleife": schleife}
    if folge != list(range(t[0])):
        a["folge"] = folge
    if len(t) > 4:
        a["schritt_px"] = t[4]
    return a


def kaesemann() -> None:
    sys.path.insert(0, str(R / "tools" / "grafik_w4"))
    import kaesemann as K  # noqa: E402

    neu = {}
    for name in KAESEMANN:
        t = TEILE["max"][name]
        zellen = []
        for o in streifen("max", name, t[0]):
            b = o.copy()
            if name == "gehen_hinten":
                K.umhang_ruecken(b)
            else:
                K.umhang(b, 0)
            K.maske(b, o, AUGE.get((name, len(zellen))))
            zellen.append(b)
        neu[name] = (zellen, angaben(t))
    bauen("max_kaesemann", neu)


# Auge (y, x) je Käsemann-Bild, wo die Augensuche eine Haarsträhne nimmt
AUGE: dict = {}


def main() -> None:
    for fig in sys.argv[1:] or TEILE:
        bauen(fig, {n: (streifen(fig, n, t[0]), angaben(t)) for n, t in TEILE[fig].items()}, rest=True)
        if fig == "max":
            kaesemann()


if __name__ == "__main__":
    main()
