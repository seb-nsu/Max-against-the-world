"""Flamingo-Gruppe: Das Spiel-Sprite zeigt drei gleiche Flamingos (figuren_stand.py, flamingos(): Abstand 0,75 der
Breite, der mittlere etwas höher, der rechte vorn). Gemini malt im Posenbogen W4-T02 nur einen Flamingo. Dieses
Skript setzt die Gruppe Bild für Bild aus Ebenen neu zusammen, damit alle drei sich bewegen können:
  1  rechter tuschelt zum mittleren (Pose 1 gespiegelt)
  2  mittlerer: „oh!“ (Pose 2)
  3  mittlerer tuschelt zum linken (Pose 1 gespiegelt)
  4  linker: „oh!“ (Pose 2)
Die übrigen stehen wie im Stand. Jede Pose steht mit ihrem Bein auf dem Bein des Stand-Flamingos.

Aufruf nach bew_w4.py (posen_quellen.txt, Zeile flamingos t02, --hoehe 81 wie der einzelne Flamingo):
  python3 tools/grafik_w4/flamingo_gruppe.py <arbeit> <einzelner Flamingo aus figuren_stand.py (stand/flamingo.png)>
Überschreibt <arbeit>/flamingos/bewegungen/flamingos_t02.png und .json (Zellen R, 1 bis 4).
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

stamm = Path(sys.argv[1]) / "flamingos" / "bewegungen" / "flamingos_t02"
einzel = np.asarray(Image.open(sys.argv[2]).convert("RGBA"))
a = np.asarray(Image.open(str(stamm) + ".png").convert("RGBA"))
W, H = a.shape[1] // 3, a.shape[0]
R, P1, P2 = (a[:, k * W:(k + 1) * W] for k in range(3))
h, w = einzel.shape[:2]
ABSTAND = round(w * 0.75)
DY = (3, 0, 2)


def bein(b):
    unten = b[b.shape[0] - 25:b.shape[0] - 8, :, 3] > 0
    return float(np.mean([x for x in range(b.shape[1]) if unten[:, x].sum() > 12]))


def unterkante(b):
    return int(np.nonzero((b[..., 3] > 0).any(1))[0].max())


# Lage der Gruppe in der Zelle: Stand-Gruppe zusammensetzen und an R ausrichten
probe = np.zeros((h + 3, w + 2 * ABSTAND, 4), np.uint8)
for i, dy in enumerate(DY):
    m = einzel[..., 3] > 0
    probe[dy:dy + h, i * ABSTAND:i * ABSTAND + w][m] = einzel[m]
yp, xp = np.nonzero(probe[..., 3] > 0)
yr, xr = np.nonzero(R[..., 3] > 0)
ox, oy = int(xr.min() - xp.min()), int(yr.min() - yp.min())
fuss_einzel = bein(einzel)


def setzen(z, b, slot):
    """Bild b so in Zelle z, dass Bein und Fußlinie auf dem Stand-Flamingo des Platzes slot liegen."""
    dx = round(ox + slot * ABSTAND + fuss_einzel - bein(b))
    dy = oy + DY[slot] + unterkante(einzel) - unterkante(b)
    for y, x in zip(*np.nonzero(b[..., 3] > 0)):
        if 0 <= y + dy < H and 0 <= x + dx < W:
            z[y + dy, x + dx] = b[y, x]


def gruppe(posen):
    z = np.zeros((H, W, 4), np.uint8)
    for slot in range(3):
        setzen(z, posen.get(slot, einzel), slot)
    return z


p1m = P1[:, ::-1]
bilder = [R, gruppe({2: p1m}), gruppe({1: P2}), gruppe({1: p1m}), gruppe({0: P2})]
Image.fromarray(np.concatenate(bilder, 1)).save(str(stamm) + ".png")
js = Path(str(stamm) + ".json")
m = json.loads(js.read_text(encoding="utf-8"))
m["bilder"], m["folge"] = 5, ["R", "1", "2", "3", "4"]
js.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
print("Flamingo-Gruppe", stamm, "Versatz", ox, oy)
