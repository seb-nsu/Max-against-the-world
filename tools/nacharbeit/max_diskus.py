"""Max wirft den Diskus mit zwei Zwischenbildern vor dem Ausholen (AP-07, R5-AN-05, 4. Dezember 2026).

Vorher sprang Max vom Stand direkt in die weite Ausholpose (Schritt 5,9-mal so groß wie der mittlere). Die zwei
Halbposen stammen aus einem Gemini-Bogen (Vorlage: Stand und Ausholpose aus dem Spielblatt, Freigabe Sebastian
4.12. „Gemini-API bis 1 $“), umgerechnet mit tools/grafik_w4/bew_w4.py (Bogen max_diskus_halb_v02.png, --posen 2 --hoehe 183; v01 blieb in der Seitenansicht):
quellen/max_diskus_zw.png enthält R (Stand) und die Halbposen 1 und 2, ausgerichtet an R. Die übrigen Bilder
kommen unverändert aus quellen/max_diskus.png (beim ersten Lauf aus dem Spielblatt angelegt).

Aufruf: python3 tools/nacharbeit/max_diskus.py
"""
import json, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = R / "tools/nacharbeit/quellen"
d = json.loads((R / "game/daten/figuren/max.json").read_text(encoding="utf-8"))
W, H = d["bild"]
A = d["animationen"]["diskus"]
ALT = Q / "max_diskus.png"
if not ALT.exists():
    im = Image.open(R / "game/grafik/figuren/max.png").convert("RGBA")
    sp = im.width // W
    q = Image.new("RGBA", (W * A["bilder"], H))
    for k in range(A["bilder"]):
        i = A["von"] + k
        q.paste(im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H)), (k * W, 0))
    q.save(ALT)
    (Q / "max_diskus.json").write_text(json.dumps({"folge": A["folge"], "ms": A["ms"]}), encoding="utf-8")
alt_info = json.loads((Q / "max_diskus.json").read_text(encoding="utf-8"))
alt = np.asarray(Image.open(ALT).convert("RGBA"))
alte = [alt[:, k * W:(k + 1) * W] for k in range(alt.shape[1] // W)]

zw = np.asarray(Image.open(Q / "max_diskus_zw.png").convert("RGBA"))
zb, zh = json.loads((Q / "max_diskus_zw.json").read_text(encoding="utf-8"))["bild"]
zws = [zw[:, k * zb:(k + 1) * zb] for k in range(3)]


def bbox(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return xs.min(), ys.max()


# R im Halbposen-Streifen auf das erste alte Bild (Stand) legen: linke Kante und Fußlinie
rx, ry = bbox(zws[0])
sx, sy = bbox(alte[0])
dx, dy = sx - rx, sy - ry
neu = []
for z in zws[1:]:
    f = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(z[..., 3] > 0)
    f[ys + dy, xs + dx] = z[ys, xs]
    neu.append(f)

bilder = alte + neu                  # Halbposen bekommen die Nummern n und n+1
n = len(alte)
folge = []
for k, i in enumerate(alt_info["folge"]):
    folge.append(i)
    if i == 1 and alt_info["folge"][k + 1] == 2:   # zwischen Stand und Ausholen
        folge += [n, n + 1]
tmp = Path(tempfile.mkdtemp()); png = tmp / "max_diskus.png"
streifen = Image.new("RGBA", (W * len(folge), H))
for k, i in enumerate(folge):
    streifen.paste(Image.fromarray(bilder[i]), (k * W, 0))
streifen.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": alt_info["ms"], "schleife": False,
                                                "bild": [W, H]}), encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("max")
fe.zusammensetzen("max", Wb, Hb, anims, [("diskus", png.with_suffix(".json"))], bericht)
print("\n".join(bericht))
