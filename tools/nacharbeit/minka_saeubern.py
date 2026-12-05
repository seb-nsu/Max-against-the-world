"""Minka blickt im Stand in dieselbe Richtung wie im Gang, der Gang ohne rosa Randpixel (AP-06, R5-AN-07, 4.12.2026).

- idle, talk und das erste Bild von putzen (eine Kopie des Stands) schauten nach links, Gang und Putzen nach rechts:
  diese Bilder werden gespiegelt, um die Mitte der Figur (sie bleibt am Ort).
- Im Gang lag außen um den Umriss ein Saum aus Ohren-Rosa (f6757a, Rest des Freistellens). Rosa Pixel, die an
  Durchsichtiges grenzen, werden durchsichtig (zwei Durchgänge); Rosa im Inneren bleibt.

- putzen neu mit sechs Bildern (Stand, Pfote heben, Pfote lecken, über Ohr und Gesicht wischen, zufrieden): Posen aus
  einem Meshy-Bild (image-to-image, nano-banana-2, 6 Credits, Freigabe „AP-06 Komplett mit 180 Credits“; Vorlage der
  gespiegelte Stand), umgerechnet mit tools/grafik_w4/bew_w4.py --posen 4 --ref-pose 4 --dick 1 --streng
  (quellen/minka_putzen_neu.png, an R ausgerichtet).

Quelle ist der Stand vor dieser Bearbeitung, quellen/minka_alt.png und .json: Jeder Lauf beginnt mit diesem Blatt,
spiegelt und säubert darauf, schreibt es zurück und baut dann putzen mit figuren_einbau neu ein.

Aufruf: python3 tools/nacharbeit/minka_saeubern.py
"""
import json, shutil, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

BLATT = R / "game/grafik/figuren/minka.png"
DATEN = R / "game/daten/figuren/minka.json"
Q = R / "tools/nacharbeit/quellen"
ALT = Q / "minka_alt.png"
if not ALT.exists():
    shutil.copy(BLATT, ALT)
    shutil.copy(DATEN, Q / "minka_alt.json")
shutil.copy(Q / "minka_alt.json", DATEN)
d = json.loads(DATEN.read_text(encoding="utf-8"))
W, H = d["bild"]
a = np.asarray(Image.open(ALT).convert("RGBA")).copy()
sp = d.get("spalten") or a.shape[1] // W
A = d["animationen"]
ROSA = np.array([246, 117, 122])


def zelle(i):
    return (slice((i // sp) * H, (i // sp) * H + H), slice((i % sp) * W, (i % sp) * W + W))


def spiegeln(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    mitte = xs.min() + xs.max()
    f = np.zeros_like(b)
    for x in range(W):
        q = mitte - x
        if 0 <= q < W:
            f[:, x] = b[:, q]
    return f


for name in ("idle", "talk"):
    for k in range(A[name]["bilder"]):
        z = zelle(A[name]["von"] + k)
        a[z] = spiegeln(a[z].copy())
z = zelle(A["putzen"]["von"])
a[z] = spiegeln(a[z].copy())

weg = 0
for k in range(A["walk"]["bilder"]):
    z = zelle(A["walk"]["von"] + k)
    b = a[z].copy()
    for _ in range(2):
        op = b[..., 3] > 0
        rosa = op & (np.abs(b[..., :3].astype(int) - ROSA).sum(-1) < 8)
        p = np.pad(~op, 1)
        rand = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
        m = rosa & rand
        b[m] = 0
        weg += int(m.sum())
    a[z] = b
Image.fromarray(a).save(BLATT)
print("gespiegelt: idle, talk, putzen 1; Rosa-Saum entfernt:", weg, "Pixel")

# putzen neu
stand = a[zelle(A["idle"]["von"])].copy()
w = json.loads((Q / "minka_putzen_neu.json").read_text(encoding="utf-8"))["bild"][0]
p = np.asarray(Image.open(Q / "minka_putzen_neu.png").convert("RGBA"))
teile = [p[:, k * w:(k + 1) * w] for k in range(p.shape[1] // w)]


def links_unten(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return xs.min(), ys.max()


ix, iy = links_unten(stand); rx, ry = links_unten(teile[0])
bilder = [stand]
for t in teile[1:]:
    f = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(t[..., 3] > 0)
    f[ys + iy - ry, xs + ix - rx] = t[ys, xs]
    bilder.append(f)
I, P1, P2, P3, P4 = range(5)
folge = [I, I, I, P1, P1, P2, P2, P1, P2, P2, P3, P3, P3, P2, P3, P3, P4, P4, P4, I, I]
tmp = Path(tempfile.mkdtemp()); png = tmp / "putzen.png"
s = Image.new("RGBA", (W * len(folge), H))
for k, i in enumerate(folge):
    s.paste(Image.fromarray(bilder[i]), (k * W, 0))
s.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": 140, "schleife": True, "bild": [W, H]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("minka")
fe.zusammensetzen("minka", Wb, Hb, anims, [("putzen", png.with_suffix(".json"))], bericht)
print("\n".join(bericht))
