"""Gang der XXL-Ziege mit nachgemalten Beinen (AP-06, 4. Dezember 2026).

Sebastian fand die gedrehten Beine aus vierbeiner_gang.py „addiert und nicht organisch“ und wählte „Beine von
Meshy nachmalen lassen“. Meshy (nano-banana-2, 4 × 6 Credits) hat aus dem Standbild vier Schrittbilder gemalt
(quellen/xxl_ziege_beine_meshy_{0,3,6,9}.png). Davon kommen nur die Beine ins Spiel, Körper, Fell und Kopf bleiben
die Zeichnung aus dem Stand:

- Meshy-Bild auf die Größe des Stands bringen, Farben nach Helligkeit auf die drei Beinfarben des Stands legen
- jedes Bein (Fläche ab Zeile 206) waagrecht so verschieben, dass es oben genau unter der Hüfte bzw. Schulter des
  Stands ansetzt (Sebastian: „die Beine nochmal genauer platzieren“); zusammengewachsene Beine eines Paars werden
  als Paar auf die Mitte beider Ansätze gelegt
- die Beine des Stands entfernen, die Fellfransen bleiben, die neuen Beine liegen hinter dem Fell, Umriss dazu

Folge: vier Schrittbilder, je zweimal gezeigt, 130 ms. Aufruf: python3 tools/nacharbeit/xxl_ziege_beine.py,
danach python3 tools/schritt.py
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
UMRISS = np.array([38, 43, 68])
BEINFARBEN = (np.array([115, 62, 57]), np.array([62, 39, 49]), np.array([24, 20, 37]))
STAND_BEINE = ((24, 62), (72, 110), (166, 204), (204, 242))   # Spalten der Standbeine: hinten nah, fern, vorn ...
ANSATZ = 206          # ab dieser Zeile sind die Beine unter den Fransen frei
FUSS = 243

d = json.loads((R / "game/daten/figuren/xxl_ziege.json").read_text(encoding="utf-8"))
W, H = d["bild"]
stand = np.asarray(Image.open(R / "game/grafik/figuren/xxl_ziege.png").convert("RGBA").crop((0, 0, W, H)))
op = stand[..., 3] > 0
ys, xs = np.nonzero(op)
sy0, sy1, sx0, sx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1


def mitte(maske, y0=ANSATZ, y1=ANSATZ + 8):
    return float(np.nonzero(maske[y0:y1])[1].mean())


# Ansätze der Standbeine (Mitte der Beinpixel in den ersten Zeilen unter den Fransen)
ANSAETZE = []
for x0, x1 in STAND_BEINE:
    m = np.zeros_like(op)
    m[ANSATZ:, x0:x1] = op[ANSATZ:, x0:x1]
    ANSAETZE.append(mitte(m))


def lade(k):
    a = np.asarray(Image.open(Q / f"xxl_ziege_beine_meshy_{k}.png").convert("RGB")).astype(int)
    mag = (a[..., 0] > 170) & (a[..., 2] > 170) & (a[..., 1] < 110)
    m = ndimage.binary_opening(~mag, iterations=2)
    ys, xs = np.nonzero(m)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([a, np.where(m, 255, 0)]).astype(np.uint8)[y0:y1, x0:x1]
    b = np.asarray(Image.fromarray(rgba).resize((sx1 - sx0, sy1 - sy0), Image.BOX)).astype(int)
    o = np.zeros_like(stand)
    L = b[..., :3].mean(-1)[..., None]
    o[sy0:sy1, sx0:sx1, :3] = np.where(L > 85, BEINFARBEN[0], np.where(L > 38, BEINFARBEN[1], BEINFARBEN[2]))
    o[sy0:sy1, sx0:sx1, 3] = np.where(b[..., 3] > 128, 255, 0)
    return o


def beine_ausrichten(neu, ab=186):
    """Jedes Meshy-Bein so verschieben, dass es unter dem passenden Ansatz des Stands sitzt."""
    vol = neu[..., 3] > 0
    frei = vol.copy()
    frei[:ANSATZ] = False
    lab, n = ndimage.label(frei)
    teile = []
    for j in range(1, n + 1):
        t = lab == j
        if t.sum() < 40 or not t[ANSATZ:ANSATZ + 8].any():
            continue
        cols = np.nonzero(t.any(0))[0]
        teile.append((mitte(t), cols.min(), cols.max(), t))
    out = np.zeros_like(neu)
    trenn = (ANSAETZE[1] + ANSAETZE[2]) / 2
    for paar in ((0, 1), (2, 3)):
        ziele = [ANSAETZE[i] for i in paar]
        grp = sorted([t for t in teile if (t[0] < trenn) == (paar[0] == 0)], key=lambda t: t[0])
        if len(grp) >= 2:
            grp = [grp[0], grp[-1]] + grp[1:-1]
            schub = [ziele[0] - grp[0][0], ziele[1] - grp[1][0]] + [0] * (len(grp) - 2)
        elif len(grp) == 1:
            schub = [sum(ziele) / 2 - grp[0][0]]
        else:
            continue
        # fern zuerst malen (die hinteren Ansätze 1 und 3 sind die fernen Beine)
        for (c, x0, x1, t), dx in sorted(zip(grp, schub), key=lambda z: -abs(z[0][0] - ziele[1])):
            band = np.zeros_like(vol)
            band[ab:ANSATZ, max(x0 - 2, 0):x1 + 3] = vol[ab:ANSATZ, max(x0 - 2, 0):x1 + 3]
            band |= t
            dx = int(round(dx))
            st = np.roll(band, dx, 1)
            px = np.roll(neu, dx, 1)
            out[st] = px[st]
    return out


def zusammen(neu, ab=186):
    b = stand.copy()
    beine = beine_ausrichten(neu, ab)
    beine[:ab] = 0
    # oberhalb Zeile 204 nur Spalten, in denen darunter ein Bein steht
    spalten = ndimage.binary_dilation((beine[204:220, :, 3] > 0).any(0), iterations=3)
    beine[:204, ~spalten] = 0
    for x0, x1 in STAND_BEINE:   # nur die Standbeine entfernen, Fellfransen bleiben
        m = np.zeros(op.shape, bool)
        m[196:, x0:x1] = op[196:, x0:x1]
        lab, n = ndimage.label(m)
        if n:
            g = np.bincount(lab.ravel())
            g[0] = 0
            b[lab == g.argmax()] = 0
    # Fellspitzen unter Zeile 208 bleiben (eine harte Kante wäre sichtbar), lose Reste der Standhufe nicht
    lab, n = ndimage.label(b[..., 3] > 0, structure=np.ones((3, 3)))
    oben = np.unique(lab[:208][lab[:208] > 0])
    b[(lab > 0) & ~np.isin(lab, oben)] = 0
    s = (beine[..., 3] > 0) & (b[..., 3] == 0)
    b[s] = beine[s]
    koerper = (b[..., 3] > 0) & ~s
    lab, n = ndimage.label(s)
    nah = ndimage.binary_dilation(koerper, iterations=4)
    for j in range(1, n + 1):
        if not (nah & (lab == j)).any() or (lab == j).sum() < 15:
            b[lab == j] = 0
            s[lab == j] = False
    vol = b[..., 3] > 0
    rand = ndimage.binary_dilation(vol) & ~vol & ndimage.binary_dilation(s)
    b[rand, :3] = UMRISS
    b[rand, 3] = 255
    return b


bilder = [zusammen(lade(k)) for k in (0, 3, 6, 9)]
folge = [0, 0, 1, 1, 2, 2, 3, 3]
tmp = Path(tempfile.mkdtemp())
png = tmp / "xxl_ziege_gehen.png"
s = Image.new("RGBA", (W * len(folge), H))
for k, i in enumerate(folge):
    s.paste(Image.fromarray(bilder[i]), (k * W, 0))
s.save(png)
if "--probe" in sys.argv:
    s.save(sys.argv[-1])
    sys.exit()
png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": 130, "schleife": True, "bild": [W, H]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("xxl_ziege")
fe.zusammensetzen("xxl_ziege", Wb, Hb, anims, [("gehen", png.with_suffix(".json"))], bericht, fest={"gehen"})
print("\n".join(bericht))
