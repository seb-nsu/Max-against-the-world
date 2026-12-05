"""Max steht nach der Landung in Welt 1 vom Pflaster auf (Bewegung „vom_boden_aufstehen“, Ende ab dem Hocken).

Thread „Offene Grafik und Animationen“, 5. Dezember 2026. Die letzten beiden Zwischenbilder (Bild 6 und 7) waren
aus einem anderen Bogen: Max von vorn, dünner, mit längeren Beinen und kleinerem Kopf, danach sprang er zurück in
die Seitenansicht. Neu aus einem Gemini-Bogen im Stil des Stands, Seitenansicht: fast aufgerichtet, eine Hand
stützt sich aufs Knie (P1), dann klopft er sich den Staub vom Hoodie (P2), dann der Stand.
Bild 0 bis 5 bleiben (Aufsetzen nutzt Bild 0 bis 2, room_dorfplatz.gd).

Bogen: /mnt/project-files/grafik-reste-0512/quellen/max_aufstehen_zwischen.png (E: assets/max/generiert/gemini/max-figur).
Aufruf: python3 tools/nacharbeit/max_aufstehen.py [bogen], danach python3 tools/schritt.py
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
sys.path.insert(0, str(R / "tools" / "grafik_finale"))
import figuren_einbau as fe  # noqa: E402

BOGEN = Path(sys.argv[1] if len(sys.argv) > 1 else
             "/mnt/project-files/grafik-reste-0512/quellen/max_aufstehen_zwischen.png")
arbeit = Path(tempfile.mkdtemp())
subprocess.run([sys.executable, str(R / "tools/grafik_w4/bew_w4.py"), "max", "aufstehen", str(BOGEN), "--posen", "2",
                "--folge", "R,1,2", "--dick", "0", "--linien", "0.4", "--saett", "1.3", "--probe", "--bodenreste",
                "--ref-pose", "2", "--haar", "181425:733e39:0.3", "--farbtausch", "5a6988:3a4466"],
               env=dict(os.environ, W4_ARBEIT=str(arbeit)), check=True)
import gesten_finale as gf  # noqa: E402

stamm = arbeit / "max" / "bewegungen" / "max_aufstehen"
gf.schuhe_nachziehen(stamm, "max")
gf.hals_ohne_rot(stamm)
m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
w, h = m["bild"]
q = np.asarray(Image.open(str(stamm) + ".png").convert("RGBA"))
r_st, p1, p2 = (q[:, i * w:(i + 1) * w] for i in range(3))

W, H, anims = fe.bestehendes_blatt("max")
alt = next(a for a in anims if a[0] == "vom_boden_aufstehen")
zellen = [b for _, _, b in alt[1]]
idle = next(a for a in anims if a[0] == "idle")[1][0][2]


def bbox(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return xs.min(), ys.min(), xs.max(), ys.max()


# Lage: der Stand im Streifen deckt sich mit dem Idle-Bild im Blatt (rechte Kante = Gesicht, Unterkante = Füße)
ix0, iy0, ix1, iy1 = bbox(idle)
rx0, ry0, rx1, ry1 = bbox(r_st)
dx, dy = ix1 - rx1, iy1 - ry1


def ins_blatt(b):
    z = np.zeros((H, W, 4), np.uint8)
    for y in range(h):
        Y = y + dy
        if 0 <= Y < H:
            xs = slice(max(0, -dx), min(w, W - dx))
            z[Y, xs.start + dx:xs.stop + dx] = b[y, xs]
    return z


neu1, neu2 = ins_blatt(p1), ins_blatt(p2)
# Spielfolge (Wiederholungen = Haltezeit): Bild 0 bis 5 wie bisher, dann P1, P2, Stand
reihe = [zellen[0], zellen[0], zellen[1], zellen[2], zellen[3], zellen[4], zellen[5], neu1, neu1, neu2, neu2, neu2,
         zellen[8]]
png = arbeit / "vom_boden_aufstehen.png"
Image.fromarray(np.concatenate(reihe, axis=1)).save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(reihe), "ms": alt[2], "schleife": False,
                                                "bild": [W, H]}), encoding="utf-8")
bericht = []
fe.zusammensetzen("max", W, H, anims, [("vom_boden_aufstehen", png.with_suffix(".json"))], bericht,
                  fest=("vom_boden_aufstehen",))
print("\n".join(bericht))
