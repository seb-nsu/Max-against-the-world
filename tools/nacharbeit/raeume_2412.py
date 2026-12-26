#!/usr/bin/env python3
"""Raumbilder zur Nacharbeit vom 24.12.2026 (Sebastians Urteile auf der Übersichtsseite):

- Friedhof: Zombie-Haufen aus den umgefallenen Zombies des neuen Blatts (vorher ein eigenes, anders gemaltes Bild).
- Startbüro: Vordergrund der beiden Schalter samt Papierstapel, Rollen, Wachstafeln und Stempel, damit die Beamten
  hinter dem Tisch stehen und nicht mitten darin; der Hocker, der rechts hinter dem linken Schalter herausschaute,
  ist aus dem Hintergrund (v03) entfernt.

Aufruf: python3 tools/nacharbeit/raeume_2412.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
G = R / "game/grafik"
Q = Path(__file__).parent / "quellen/nacharbeit_2412"
MASS = 0.68  # Zombies an ihrem Platz im Friedhof (Skala 0,85 × Tiefe 0,8)

# Liegende Zombies von unten nach oben: (Mitte x, Unterkante über dem Boden, gespiegelt, Bild aus „umfallen“)
HAUFEN = [(-32, 0, False, 12), (33, 0, True, 12), (-16, 12, True, 11), (20, 13, False, 12), (0, 25, False, 11), (6, 37, True, 10)]


def zombie_haufen() -> None:
    s = Image.open(Q / "zombie_umfallen.png").convert("RGBA")
    b = s.width // 13
    w, h = 200, 110
    o = Image.new("RGBA", (w, h))
    for x, y, spiegeln, k in HAUFEN:
        z = s.crop((k * b, 0, (k + 1) * b, s.height))
        z = z.crop(z.getchannel("A").getbbox())
        z = z.resize((round(z.width * MASS), round(z.height * MASS)), Image.NEAREST)
        if spiegeln:
            z = z.transpose(Image.FLIP_LEFT_RIGHT)
        o.alpha_composite(z, (w // 2 + x - z.width // 2, h - 1 - y - z.height))
    k = o.getchannel("A").getbbox()
    o = o.crop((0, k[1] - 1, w, h))  # Mitte und Unterkante bleiben der Fußpunkt
    o.save(G / "ambiente/w4_zombie_haufen.png")
    print("w4_zombie_haufen", o.size)


def startbuero() -> None:
    a = np.asarray(Image.open(Q / "w2_bg_startbuero_v02.png").convert("RGB")).copy()
    f = a.astype(int)
    warm = f[..., 0] - f[..., 2]  # Papier, Holz und Wachs sind warm, die Wand ist blau bis neutral
    # Schalter: gemalter Vordergrund bis zur Tischplatte (y 156), darüber die Gegenstände auf dem Tisch
    for name, x0, x1, y0, tisch, boxen in (
        ("links", 200, 308, 100, [(205, 155, 305, 168), (206, 167, 303, 216)], [(205, 100, 262, 160, 24), (262, 146, 305, 160, 26)]),
        ("rechts", 340, 442, 126, [(340, 155, 437, 168), (343, 167, 434, 216)], [(344, 144, 400, 160, 30), (397, 127, 426, 160, 30)]),
    ):
        o = np.zeros((218 - y0, x1 - x0, 4), np.uint8)
        for bx0, by0, bx1, by1 in tisch:
            o[by0 - y0 : by1 - y0, bx0 - x0 : bx1 - x0, :3] = a[by0:by1, bx0:bx1]
            o[by0 - y0 : by1 - y0, bx0 - x0 : bx1 - x0, 3] = 255
        for bx0, by0, bx1, by1, grenze in boxen:
            m = warm[by0:by1, bx0:bx1] > grenze
            m = ndimage.binary_closing(np.pad(m, 3), np.ones((3, 3)))[3:-3, 3:-3]
            l, n = ndimage.label(m)
            gross = ndimage.sum(m, l, range(1, n + 1))
            m = ndimage.binary_fill_holes(np.isin(l, [i + 1 for i in range(n) if gross[i] > 25]))
            t = o[by0 - y0 : by1 - y0, bx0 - x0 : bx1 - x0]
            t[m] = np.dstack([a[by0:by1, bx0:bx1], np.full(m.shape, 255, np.uint8)])[m]
        Image.fromarray(o).save(G / f"props/schalter_{name}_tisch.png")
        print(f"schalter_{name}_tisch", o.shape[1::-1])
    # Hocker und sein Schatten weg: Wand und Boden laufen aus den Rändern weich in die Lücke (Laplace), danach zurück
    # auf die gemalten Farben des Umfelds. Der Tisch links zählt nicht als Rand.
    farben = np.unique(a[165:215, 318:345].reshape(-1, 3), axis=0).astype(float)
    farben = farben[farben[:, 0] - farben[:, 2] < 25]
    glatt = ndimage.median_filter(a, (3, 3, 1)).astype(float)
    x0 = 303
    # (oben, unten, rechter Rand der Lücke je Zeile, Zeilen mit bekanntem Rand oben/unten)
    for y0, y1, x1, oben, unten in ((167, 198, 321, True, False), (200, 214, 336, False, False)):
        t = np.repeat(glatt[y0:y1, x1 : x1 + 1], x1 - x0, 1)
        for _ in range(1500):
            r = np.pad(t, ((1, 1), (1, 1), (0, 0)), "edge")
            r[1:-1, -1] = glatt[y0:y1, x1]
            if oben:
                r[0, 1:-1] = glatt[y0 - 1, x0:x1]
            t = (r[:-2, 1:-1] + r[2:, 1:-1] + r[1:-1, :-2] + r[1:-1, 2:]) / 4
        t *= np.linspace(0.93, 1.0, x1 - x0)[None, :, None]  # Tischschatten wie bisher neben dem Schalter
        t += np.random.default_rng(1).normal(0, 1.2, t.shape[:2])[..., None]
        d = ((t[:, :, None] - farben[None, None]) ** 2).sum(-1)
        a[y0:y1, x0:x1] = farben[d.argmin(-1)].astype(np.uint8)
    a[198:200, x0:321] = a[198:200, 322:323]  # Fußleiste läuft durch
    Image.fromarray(a).save(G / "hintergruende/w2_bg_startbuero_v03.png")


if __name__ == "__main__":
    zombie_haufen()
    startbuero()
