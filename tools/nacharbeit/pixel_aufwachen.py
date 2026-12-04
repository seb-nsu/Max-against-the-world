"""Pixel wacht langsam auf und legt sich genauso wieder hin (AP-06, R5-AN-02, P0_DACH_NAR_0290, 4. Dezember 2026).

Bisher sprang „aufwachen“ in drei Bildern vom Schlafen in einen kleineren Stand, „hinlegen“ begann mit einer eigenen
Zeichnung neben dem Stand. Neu nach dem Erzählertext („Pixel hebt die Nase. Ein Auge geht auf. Dann das zweite.“):
Schlafen, Nase hoch, ein Auge auf, Brust hoch, Pfote vor, Sitzen mit offenen Augen, Ruhebild, dann die Bilder aus
„aufstehen“ bis zum ersten Bild von „stehen“ (danach spielt der Dachboden „stehen“). „hinlegen“ ist dieselbe Folge
rückwärts, endet im Schlafbild.

Die sieben Posen kommen aus einem Meshy-Bild (image-to-image, nano-banana-2, 6 Credits, Freigabe „AP-06 Komplett mit
180 Credits“; Vorlage Schlaf- und Ruhebild aus dem Spielblatt). Vor bew_w4.py lief tools/grafik_w4/pixel_halsband.py,
danach tools/grafik_w4/pixel_farben_nach.py; bew_w4 mit --dick 1 (sonst frisst die Linie das Halsband):
- quellen/pixel_aufw_unten.png: --ausschnitt 0,384,1376,384 --posen 4 --ref-pose 4 (R, Brust hoch, Pfote vor,
  Sitzen wach, Sitzen)
- quellen/pixel_aufw_oben.png: --ausschnitt 0,0,1376,384 --posen 3 --hoehe 59 (R, Schlafen, Nase hoch, Kopf hoch wach)

Aufruf: python3 tools/nacharbeit/pixel_aufwachen.py
"""
import json, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = R / "tools/nacharbeit/quellen"
d = json.loads((R / "game/daten/figuren/pixel.json").read_text(encoding="utf-8"))
W, H = d["bild"]
im = Image.open(R / "game/grafik/figuren/pixel.png").convert("RGBA")
sp = d.get("spalten") or im.width // W
zelle = lambda i: np.asarray(im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H)))
idle = zelle(d["animationen"]["idle"]["von"])
schlaf = zelle(d["animationen"]["schlafen"]["von"])
auf = np.asarray(Image.open(Q / "pixel_aufstehen.png").convert("RGBA"))
auf = [auf[:, k * W:(k + 1) * W] for k in range(auf.shape[1] // W)]   # Ruhe, Strecken ×3, Stand


def streifen(name):
    w = json.loads((Q / f"{name}.json").read_text(encoding="utf-8"))["bild"][0]
    a = np.asarray(Image.open(Q / f"{name}.png").convert("RGBA"))
    return [a[:, k * w:(k + 1) * w] for k in range(a.shape[1] // w)]


def rahmen(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return xs.min(), xs.max(), ys.max()


def setzen(t, x0, y1):
    """t so in eine Zelle W × H legen, dass seine linke Kante bei x0 und seine Unterkante bei y1 liegt."""
    tx, _, ty = rahmen(t)
    f = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(t[..., 3] > 0)
    f[ys + y1 - ty, xs + x0 - tx] = t[ys, xs]
    return f


oben, unten = streifen("pixel_aufw_oben"), streifen("pixel_aufw_unten")
ix, _, iy = rahmen(idle)
rx, _, ry = rahmen(unten[0])
# sitzende Posen wie im Bogen an R ausgerichtet, R liegt auf dem Ruhebild
U = [setzen(unten[k], ix + rahmen(unten[k])[0] - rx, iy + rahmen(unten[k])[2] - ry) for k in (1, 2, 3)]
# eingerollte Posen: Rücken (linke Kante) und Unterkante wie das Schlafbild
sx, _, sy = rahmen(schlaf)
O = [setzen(oben[k], sx, sy) for k in (2, 3)]

bilder = [schlaf, O[0], O[1], U[0], U[1], U[2], idle, auf[1], auf[2], auf[3], auf[4]]
S, O2, O3, U1, U2, U3, I, A1, A2, A3, ST = range(11)
FOLGEN = {
    "aufwachen": [S] * 4 + [O2] * 5 + [O3] * 5 + [U1] * 2 + [U2] * 3 + [U3] * 3 + [I] * 3 + [A1] * 2 + [A2] * 2
                 + [A3] * 2 + [ST] * 2,
    "hinlegen": [ST] * 2 + [A3] * 2 + [A2] * 2 + [A1] * 2 + [I] * 3 + [U3] * 2 + [U2] * 2 + [U1] * 2 + [O3] * 3
                + [O2] * 3 + [S] * 4,
}
tmp = Path(tempfile.mkdtemp()); neue = []
for name, folge in FOLGEN.items():
    png = tmp / f"{name}.png"
    s = Image.new("RGBA", (W * len(folge), H))
    for k, i in enumerate(folge):
        s.paste(Image.fromarray(bilder[i]), (k * W, 0))
    s.save(png)
    png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": 120, "schleife": False, "bild": [W, H]}),
                                        encoding="utf-8")
    neue.append((name, png.with_suffix(".json")))
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("pixel")
fe.zusammensetzen("pixel", Wb, Hb, anims, neue, bericht, fest={"aufwachen", "hinlegen"})
print("\n".join(bericht))
