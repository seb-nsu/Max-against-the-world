"""XXL-Ziege: neuer Gang ohne Schwanken (AP-06, R5-AN-06 „XXL-Ziege schwankt 9 %“, 4. Dezember 2026).

Der alte Gang (`gehen`, 8 Bilder) war in jedem Bild neu gezeichnet; die Höhe schwankte zwischen 222 und 243 px.
Neu: vier Schrittposen aus einem Meshy-Bild (nano-banana-2, image-to-image mit dem Stand als Vorlage, 6 Credits),
über tools/grafik_w4/bew_w4.py auf Standhöhe gebracht (--hoehe 236 --xstreck 0.87) und an Rumpfmitte und
Fußlinie des Stands ausgerichtet. Meshy zeichnet das Fell mit vielen dunkelblauen Strichen; im Inneren (nicht am
Umriss) werden sie hier zu Fellbraun oder Dunkelbraun, die Hornfarbe wird an den Stand angeglichen.

Quelle: tools/nacharbeit/quellen/xxl_ziege_gehen_neu.png (vier Posen, schon ausgerichtet, Farben noch roh).
Aufruf: python3 tools/nacharbeit/xxl_ziege_gang.py, danach python3 tools/schritt.py
"""
import json, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

QUELLE = R / "tools/nacharbeit/quellen/xxl_ziege_gehen_neu.png"
NAVY, BRAUN, DUNKEL = (38, 43, 68), (115, 62, 57), (62, 39, 49)
HORN_MESHY, HORN = (184, 111, 80), (194, 133, 105)
FOLGE = [0, 0, 1, 1, 2, 2, 3, 3]


def farbe(a, c):
    return (a[..., 3] > 0) & (np.abs(a[..., :3].astype(int) - c).sum(-1) < 6)


def angleichen(a):
    a = a.copy()
    op = a[..., 3] > 0
    innen = ndimage.binary_erosion(op, iterations=2)
    nv = farbe(a, NAVY) & innen
    nb = ndimage.convolve(farbe(a, BRAUN).astype(int), np.ones((3, 3)), mode="constant")
    hell = nv & (nb >= 2)
    a[hell, :3] = BRAUN
    a[nv & ~hell, :3] = DUNKEL
    a[farbe(a, HORN_MESHY), :3] = HORN
    return a


d = json.loads((R / "game/daten/figuren/xxl_ziege.json").read_text(encoding="utf-8"))
W, H = d["bild"]
G = d["animationen"]["gehen"]
q = np.asarray(Image.open(QUELLE).convert("RGBA"))
posen = [angleichen(q[:, k * W:(k + 1) * W]) for k in range(q.shape[1] // W)]
tmp = Path(tempfile.mkdtemp())
png = tmp / "xxl_ziege_gehen.png"
streifen = Image.new("RGBA", (W * len(FOLGE), H))
for k, i in enumerate(FOLGE):
    streifen.paste(Image.fromarray(posen[i]), (k * W, 0))
streifen.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(FOLGE), "ms": G["ms"], "schleife": True, "bild": [W, H]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("xxl_ziege")
fe.zusammensetzen("xxl_ziege", Wb, Hb, anims, [("gehen", png.with_suffix(".json"))], bericht, fest={"gehen"})
print("\n".join(bericht))
