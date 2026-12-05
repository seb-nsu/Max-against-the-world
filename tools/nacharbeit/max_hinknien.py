"""Max geht vor Pixel in die Hocke und hält ihm die Dose bzw. die Teetasse hin (AP-07, Bedarf B9, 4. Dezember 2026).

Bisher spielte der Dachboden dafür die allgemeine Geste „benutzen“; Max stand aufrecht über Pixel (Review 21.11.,
Prolog). Neu: zwei Hockposen aus einem Gemini-Bogen (Vorlage Stand und Hocke aus „aufheben“; Freigabe Sebastian
4.12. „Gemini-API bis 1 $“), umgerechnet mit tools/grafik_w4/bew_w4.py --posen 2 --hoehe 128 --zusatzfarben
c0cbdc,8b9bb4,ffffff (quellen/max_zw_hocke.png: R, Hocke mit Dose, Hocke mit Tasse). Hinunter und wieder hoch über
die ersten Bilder von „aufheben“. Neue Gesten hinknien_dose und hinknien_tasse (gesten_einsatz.gd, P0_DACH_MAX_0285
und 0367).

Aufruf: python3 tools/nacharbeit/max_hinknien.py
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
im = Image.open(R / "game/grafik/figuren/max.png").convert("RGBA")
sp = im.width // W
zelle = lambda i: np.asarray(im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H)))
stand = zelle(d["animationen"]["idle"]["von"])
auf = d["animationen"]["aufheben"]["von"]
runter = [zelle(auf + k) for k in (1, 2)]

z = np.asarray(Image.open(Q / "max_zw_hocke.png").convert("RGBA"))
zb = json.loads((Q / "max_zw_hocke.json").read_text(encoding="utf-8"))["bild"][0]
teile = [z[:, k * zb:(k + 1) * zb] for k in range(z.shape[1] // zb)]


def links_unten(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return xs.min(), ys.max()


rx, ry = links_unten(teile[0]); sx, sy = links_unten(stand)
neu = []
for t in teile[1:]:
    f = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(t[..., 3] > 0)
    f[ys + sy - ry, xs + sx - rx] = t[ys, xs]
    neu.append(f)

tmp = Path(tempfile.mkdtemp()); neue = []
for name, pose in (("hinknien_dose", neu[0]), ("hinknien_tasse", neu[1])):
    bilder = [stand] + runter + [pose]
    folge = [0, 1, 2] + [3] * 10 + [2, 1, 0]
    png = tmp / f"{name}.png"
    s = Image.new("RGBA", (W * len(folge), H))
    for k, i in enumerate(folge):
        s.paste(Image.fromarray(bilder[i]), (k * W, 0))
    s.save(png)
    png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": 110, "schleife": False, "bild": [W, H]}),
                                        encoding="utf-8")
    neue.append((name, png.with_suffix(".json")))
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("max")
fe.zusammensetzen("max", Wb, Hb, anims, neue, bericht)
print("\n".join(bericht))
