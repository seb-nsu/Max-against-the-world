#!/usr/bin/env python3
"""Goblin 1: neue Pickel-Animation aus dem Gemini-Posenbogen (AP-07, Review 21.11.: „2 Bilder, beide andere
Zeichnung als der Stand (ohne grüne Jacke), Höhe springt 11,5 %“).

Quelle: E:/Claude/Spiele-Basis/assets/max/quelle/bewegungen/goblin_1_pickel_posen_v01.png (vier Posen auf Magenta, im
Gemini-Chat aus Stand-Bild und alter Pickel-Pose). Verwendet werden drei davon:
  A Pickel auf der Schulter (wie der Stand), B Ausholen nach vorn, C Schlag in die Hocke.
Pose 1 des Bogens (über dem Kopf) ist verzeichnet (Arme hinter dem Kopf) und bleibt draußen.

- Maßstab: Pose A so hoch wie der Stand (115 px), alle Posen mit demselben Faktor.
- Lage: Unterkante der Stiefel auf die des Stands, waagrecht nach der Mitte der Stiefel; B und C von Hand
  nachgerückt, damit der Pickel in der 114 px breiten Zelle bleibt (Zelle nicht verbreitert, sonst stimmen die
  Mund-Koordinaten in tools/mund_hand.py nicht mehr).
- Die zwei alten Pickel-Bilder fliegen aus dem Sheet, die drei neuen kommen hinten dran.

Aufruf:  python3 tools/grafik_w1/goblin_1_pickel.py <posenbogen.png>
"""
import json
import sys
from pathlib import Path

import numpy as np
import scipy.ndimage as nd
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from reden_mund import SPIEL, laden, speichern  # noqa: E402

FIG = "goblin_1"
HOEHE = 115
NACHRUECKEN = {1: -8, 2: -7}          # Pose im Bogen (von links, 0-basiert) -> Zusatzversatz in px
NUTZEN = [3, 1, 2]                    # A, B, C
FOLGE = [0, 0, 0, 0, 1, 2, 2, 2, 2, 1]
MS = 120


def braun(a):
    r, g, b = (a[..., k].astype(int) for k in range(3))
    return (r > g + 15) & (g > b - 5) & (r > 70) & (r < 200)


def fuesse(a, alpha):
    ys, xs = np.nonzero(braun(a) & alpha)
    unten = ys.max()
    sel = ys > unten - 0.10 * a.shape[0]
    return unten, xs[sel].mean()


def posen(pfad, W, H, su, sm):
    a = np.array(Image.open(pfad).convert("RGB")).astype(int)
    mag = (a[..., 0] > 170) & (a[..., 2] > 170) & (a[..., 1] < 130)
    lab, n = nd.label(~mag)
    groesse = nd.sum(np.ones_like(lab), lab, range(1, n + 1))
    teile = sorted((s[1].start, i + 1, s) for i, (s, z) in enumerate(zip(nd.find_objects(lab), groesse)) if z > 300)
    if len(teile) != 4:
        sys.exit(f"Erwartet vier Posen, gefunden {len(teile)}")
    f = HOEHE / (teile[3][2][0].stop - teile[3][2][0].start)
    out = []
    for k, (_, i, s) in enumerate(teile):
        m = lab[s] == i
        img = Image.fromarray(np.dstack([a[s].astype(np.uint8), (m * 255).astype(np.uint8)]), "RGBA")
        q = np.array(img.resize((round(img.width * f), round(img.height * f)), Image.BOX))
        q[..., 3] = np.where(q[..., 3] > 140, 255, 0)
        r, g, b = (q[..., c].astype(int) for c in range(3))
        q[(b > g + 40) & (r > g + 40) & (b > r - 60), 3] = 0          # Magenta-Saum
        fu, fm = fuesse(q[..., :3], q[..., 3] > 0)
        dx, dy = round(sm - fm) + NACHRUECKEN.get(k, 0), su - fu
        gross = Image.new("RGBA", (W + 400, H + 400))
        gross.alpha_composite(Image.fromarray(q), (200 + dx, 200 + dy))
        out.append(gross.crop((200, 200, 200 + W, 200 + H)))
    return out


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    d, zellen = laden(FIG)
    W, H = d["bild"]
    alt = d["animationen"]["pickel"]
    if alt["bilder"] == len(NUTZEN) and alt["von"] + alt["bilder"] == len(zellen):
        sys.exit("Pickel ist schon neu eingebaut.")
    st = zellen[d["animationen"]["idle"]["von"]]
    su, sm = fuesse(st[..., :3], st[..., 3] > 0)
    bilder = posen(sys.argv[1], W, H, su, sm)
    # gemeinsame Palette für die drei neuen Bilder
    reihe = Image.new("RGBA", (W * len(NUTZEN), H))
    for j, k in enumerate(NUTZEN):
        reihe.alpha_composite(bilder[k], (j * W, 0))
    g = np.array(reihe)
    q = np.array(Image.fromarray(g[..., :3]).quantize(24, method=Image.Quantize.MEDIANCUT).convert("RGB"))
    reihe = np.dstack([q, g[..., 3]]).astype(np.uint8)
    reihe[reihe[..., 3] == 0] = 0
    # alte Bilder raus, nachfolgende Animationen rücken auf
    von, n = alt["von"], alt["bilder"]
    zellen = zellen[:von] + zellen[von + n:]
    for a in d["animationen"].values():
        if a["von"] > von:
            a["von"] -= n
    neu_von = len(zellen)
    zellen += [reihe[:, j * W:(j + 1) * W].copy() for j in range(len(NUTZEN))]
    d["animationen"]["pickel"] = {"von": neu_von, "bilder": len(NUTZEN), "ms": MS, "schleife": True, "folge": FOLGE}
    speichern(FIG, d, zellen)
    print(f"{FIG}: pickel neu ab Bild {neu_von}, {len(zellen)} Bilder im Sheet")


if __name__ == "__main__":
    main()
