"""Neue Gänge für Minka und die XXL-Ziege mit sichtbaren Schritten (AP-06, 4. Dezember 2026).

Sebastian zu den ersten Fassungen: bei beiden bewegen sich die Beine kaum. Neu je Tier ein Meshy-Bild
(nano-banana-2, image-to-image, 6 Credits) mit vier Schlüsselposen und langen Schritten: Kontakt (Beine weit
auseinander), Durchschwung (ein Vorderbein hoch angewinkelt), dasselbe gespiegelt. Bei Minka zeigte die untere
Reihe nach links und wurde vor tools/grafik_w4/bew_w4.py gespiegelt (dabei tauschen die beiden Posen ihre
Spalte). bew_w4 hat die Posen auf das Ruhebild ausgerichtet (Quellen in quellen/minka_geh_o|u, xxl_ziege_geh_o|u,
je Bild 0 = Ruhebild, 1 und 2 = Posen).

Folge: Kontakt A, Durchschwung A, Kontakt B, Durchschwung B, jede Pose zwei Bilder lang.
Bei der Ziege werden die vielen dunkelblauen Fellstriche von Meshy im Inneren zu Braun (wie im Stand).
Ersetzt Minkas `walk` (aus minka_saeubern.py) und den `gehen` der XXL-Ziege (ersetzt xxl_ziege_gang.py).

Aufruf: python3 tools/nacharbeit/vierbeiner_gang.py, danach python3 tools/schritt.py
"""
import json, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = R / "tools/nacharbeit/quellen"
NAVY, BRAUN, DUNKEL = (38, 43, 68), (115, 62, 57), (62, 39, 49)
HORN_MESHY, HORN = (184, 111, 80), (194, 133, 105)


def farbe(a, c):
    return (a[..., 3] > 0) & (np.abs(a[..., :3].astype(int) - c).sum(-1) < 6)


def ziege_angleichen(a):
    a = a.copy()
    innen = ndimage.binary_erosion(a[..., 3] > 0, iterations=2)
    nv = farbe(a, NAVY) & innen
    nb = ndimage.convolve(farbe(a, BRAUN).astype(int), np.ones((3, 3)), mode="constant")
    hell = nv & (nb >= 2)
    a[hell, :3] = BRAUN
    a[nv & ~hell, :3] = DUNKEL
    a[farbe(a, HORN_MESHY), :3] = HORN
    return a


def posen(name):
    """Die vier Posen aus den zwei Reihen, Zellen auf eine gemeinsame Breite (mittig) gebracht."""
    teile = []
    for r in "ou":
        j = json.loads((Q / f"{name}_{r}.json").read_text(encoding="utf-8"))
        w, h = j["bild"]
        im = np.asarray(Image.open(Q / f"{name}_{r}.png").convert("RGBA"))
        teile.append([im[:, k * w:(k + 1) * w] for k in (1, 2)])
    breite = max(t.shape[1] for z in teile for t in z)
    def auf(t):
        b = np.zeros((t.shape[0], breite, 4), np.uint8)
        b[:, :t.shape[1]] = t   # bew_w4 richtet am linken Zellrand auf das Ruhebild aus
        return b
    return [auf(t) for z in teile for t in z], breite, teile[0][0].shape[0]


def einbauen(fig, anim, name, reihenfolge, ms, umfaerben=None):
    p, w, h = posen(name)
    if umfaerben:
        p = [umfaerben(x) for x in p]
    folge = [i for i in reihenfolge for _ in (0, 1)]
    tmp = Path(tempfile.mkdtemp())
    png = tmp / f"{fig}_{anim}.png"
    s = Image.new("RGBA", (w * len(folge), h))
    for k, i in enumerate(folge):
        s.paste(Image.fromarray(p[i]), (k * w, 0))
    s.save(png)
    png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": ms, "schleife": True, "bild": [w, h]}),
                                        encoding="utf-8")
    bericht = []
    Wb, Hb, anims = fe.bestehendes_blatt(fig)
    fe.zusammensetzen(fig, Wb, Hb, anims, [(anim, png.with_suffix(".json"))], bericht)
    print("\n".join(bericht))


# Minka: Reihe o = Kontakt A, Durchschwung A; Reihe u (gespiegelt) = Durchschwung B, Kontakt B
einbauen("minka", "walk", "minka_geh", [0, 1, 3, 2], 110)
einbauen("xxl_ziege", "gehen", "xxl_ziege_geh", [0, 1, 2, 3], 120, ziege_angleichen)
