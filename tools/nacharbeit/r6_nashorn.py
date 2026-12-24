#!/usr/bin/env python3
"""Nashorn anderthalbfach (Review 23.12.2026, R6-W4-112 und R6-GR-05).

Mit 201 px Länge und 115 px Höhe reichte das Nashorn Max nur bis zur Hüfte. Das Blatt nashorn.png wird
kantenerhaltend auf das 1,5-Fache gebracht: erst dreifach mit Scale3x (Kanten bleiben Treppen aus einer
Farbe, nichts wird weich), dann je 2 × 2 Bildpunkte auf die häufigste Farbe zusammengefasst. Die Palette
bleibt gleich. Dazu die Zellgröße in game/daten/figuren/nashorn.json. Läuft nur auf dem alten Blatt
(Zellhöhe 117) und ist sonst ohne Wirkung.

Aufruf: python3 tools/nacharbeit/r6_nashorn.py, danach python3 tools/stand_masse.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

SPIEL = Path(__file__).resolve().parents[2] / "game"
BILD = SPIEL / "grafik" / "figuren" / "nashorn.png"
DATEN = SPIEL / "daten" / "figuren" / "nashorn.json"
ALT = [206, 117]


def scale3x(e):
    """AdvMAME3x auf einem Feld aus Farbnummern."""
    p = np.pad(e, 1, mode="edge")
    a, b, c = p[:-2, :-2], p[:-2, 1:-1], p[:-2, 2:]
    d, f = p[1:-1, :-2], p[1:-1, 2:]
    g, h, i = p[2:, :-2], p[2:, 1:-1], p[2:, 2:]
    db, bf = (d == b) & (b != f) & (d != h), (b == f) & (b != d) & (f != h)
    dh, hf = (d == h) & (d != b) & (h != f), (h == f) & (d != h) & (b != f)
    o = np.repeat(np.repeat(e, 3, 0), 3, 1)
    o[0::3, 0::3] = np.where(db, d, e)
    o[0::3, 1::3] = np.where((db & (e != c)) | (bf & (e != a)), b, e)
    o[0::3, 2::3] = np.where(bf, f, e)
    o[1::3, 0::3] = np.where((db & (e != g)) | (dh & (e != a)), d, e)
    o[1::3, 2::3] = np.where((bf & (e != i)) | (hf & (e != c)), f, e)
    o[2::3, 0::3] = np.where(dh, d, e)
    o[2::3, 1::3] = np.where((dh & (e != i)) | (hf & (e != g)), h, e)
    o[2::3, 2::3] = np.where(hf, f, e)
    return o


def halbieren(o, dunkel):
    """Je 2 × 2 die häufigste Farbe; bei Gleichstand die dunklere, damit die Kontur geschlossen bleibt."""
    v = np.stack([o[0::2, 0::2], o[0::2, 1::2], o[1::2, 0::2], o[1::2, 1::2]])
    zahl = (v[:, None] == v[None]).sum(1) * 1000 - dunkel[v]
    return np.take_along_axis(v, zahl.argmax(0)[None], 0)[0]


def main():
    daten = json.loads(DATEN.read_text(encoding="utf-8"))
    if daten["bild"] != ALT:
        print("nashorn: schon vergrößert, nichts zu tun")
        return
    im = Image.open(BILD).convert("RGBA")
    w, h = ALT
    zellen = im.width // w
    farben, nummern = np.unique(np.asarray(im).reshape(-1, 4), axis=0, return_inverse=True)
    feld = nummern.reshape(im.height, im.width)
    hell = farben[:, :3].astype(int).sum(1) + np.where(farben[:, 3] == 0, 200, 0)
    # Zelle auf gerade dreifache Höhe: eine leere Zeile oben, die Füße bleiben unten
    leer = int(np.flatnonzero(farben[:, 3] == 0)[0])
    nw, nh = w * 3 // 2, (h + 1) * 3 // 2
    neu = np.full((nh, nw * zellen), leer)
    for k in range(zellen):
        z = np.vstack([np.full((1, w), leer), feld[:, k * w : (k + 1) * w]])
        neu[:, k * nw : (k + 1) * nw] = halbieren(scale3x(z), hell)
    Image.fromarray(farben[neu].astype("uint8"), "RGBA").save(BILD)
    daten["bild"] = [nw, nh]
    daten["quelle"] += "; anderthalbfach: tools/nacharbeit/r6_nashorn.py"
    DATEN.write_text(json.dumps(daten, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"nashorn: Zelle {w} × {h} → {nw} × {nh}")


if __name__ == "__main__":
    main()
