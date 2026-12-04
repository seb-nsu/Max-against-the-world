"""Pixel klettert die Säule hoch, hängt am Adler, angelt die Sandale und fällt ins Heu (W2-P63, 4. Dezember 2026).

Quelle: Gemini-Posenbogen ohne Säule (quellen/W2-P63_pixel_kletterpartie_v3.png, Freigabe Gemini AP-08 bis AP-14):
(1) klettert senkrecht, (2) hängt an beiden Pfoten, (3) hängt an einer Pfote und angelt mit der anderen,
(4) fällt rücklings. Gemini hat über die Pfoten von 2 und 3 eine dünne Kante gemalt; sie wird entfernt (Teile der
Maske, die dünner als 5 px sind und als lange waagrechte Linie laufen).

Die Posen werden auf Pixels Maßstab gebracht (Kopfbreite wie im Spielblatt, etwa 14 px), auf seine Palette
gerundet und mit 1 px Umriss versehen. Ergebnis ist ein Streifen für die Szene in welt_2.gd (`_kletterpartie`),
kein Teil von Pixels Figurenblatt: die Szene versteckt Pixel und spielt die Posen an der Säule ab.

Aufruf: python3 tools/nacharbeit/pixel_kletterpartie.py  (schreibt game/grafik/ambiente/w2_pixel_kletterpartie.png,
vier Bilder nebeneinander; gibt Bildgröße und Haltepunkte aus, die welt_2.gd als Konstanten führt)
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
Q = R / "tools/nacharbeit/quellen/W2-P63_pixel_kletterpartie_v3.png"
ZIEL = R / "game/grafik/ambiente/w2_pixel_kletterpartie.png"
PALETTE = np.array([(0xc0, 0xcb, 0xdc), (0x26, 0x2b, 0x44), (0x8b, 0x9b, 0xb4), (0xff, 0xff, 0xff), (0xff, 0x00, 0x44),
                    (0xa8, 0xb4, 0xc9), (0x2c, 0xe8, 0xf5), (0xf6, 0x75, 0x7a), (0x5a, 0x69, 0x88), (0xfe, 0xae, 0x34)])
UMRISS = np.array([0x26, 0x2b, 0x44])
MASS = 0.105         # Bogen → Spiel: Kopf im Bogen etwa 150 px breit, im Spiel etwa 15 px

a = np.asarray(Image.open(Q).convert("RGB")).astype(int)
mag = (a[..., 0] > 170) & (a[..., 2] > 170) & (a[..., 1] < 110)
m = ndimage.binary_opening(~mag, iterations=1)
# dünne waagrechte Kante über den Pfoten weg
dick = ndimage.binary_opening(m, structure=np.ones((7, 1)))
duenn = m & ~dick
lab, n = ndimage.label(duenn)
for j in range(1, n + 1):
    ys, xs = np.nonzero(lab == j)
    if np.ptp(xs) > 60 and np.ptp(ys) < 8:
        m[lab == j] = False
m = ndimage.binary_opening(m, iterations=1)

# Halsband, Ohren, Augen vor dem Runden auf die reinen Farben setzen (wie tools/grafik_w4/pixel_halsband.py)
x = a / 255.0
mx, mn = x.max(-1), x.min(-1)
dd = mx - mn + 1e-6
r, g, b = x[..., 0], x[..., 1], x[..., 2]
hue = np.where(mx == r, ((g - b) / dd) % 6, np.where(mx == g, (b - r) / dd + 2, (r - g) / dd + 4)) * 60
sat = dd / (mx + 1e-6)
a = a.copy()
a[((hue < 8) | (hue > 330)) & (sat >= 0.45) & (mx > 0.25)] = (255, 0, 68)
a[((hue < 8) | (hue > 330)) & (sat >= 0.2) & (sat < 0.45) & (mx > 0.55)] = (246, 117, 122)
a[(hue > 18) & (hue < 45) & (sat >= 0.4) & (mx > 0.4)] = (254, 174, 52)

lab, n = ndimage.label(m)
groesse = np.bincount(lab.ravel())
posen = sorted([j for j in range(1, n + 1) if groesse[j] > 5000], key=lambda j: np.nonzero(lab == j)[1].mean())
assert len(posen) == 4, f"{len(posen)} Posen gefunden"

bilder = []
for j in posen:
    t = lab == j
    ys, xs = np.nonzero(t)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([a, np.where(t, 255, 0)]).astype(np.uint8)[y0:y1, x0:x1]
    w, h = round((x1 - x0) * MASS), round((y1 - y0) * MASS)
    k = np.asarray(Image.fromarray(rgba).resize((w, h), Image.BOX)).astype(int)
    al = k[..., 3] > 150
    i = np.abs(k[..., :3][..., None, :] - PALETTE[None, None]).sum(-1).argmin(-1)
    o = np.zeros((h + 2, w + 2, 4), np.uint8)
    o[1:-1, 1:-1, :3] = PALETTE[i]
    o[1:-1, 1:-1, 3] = np.where(al, 255, 0)
    vol = o[..., 3] > 0
    innen = vol & ~ndimage.binary_erosion(vol)
    o[innen, :3] = UMRISS   # 1 px Umriss wie im Spielblatt
    bilder.append(o)

BW = max(b.shape[1] for b in bilder)
BH = max(b.shape[0] for b in bilder)
streifen = Image.new("RGBA", (BW * 4, BH))
punkte = []
for k, b in enumerate(bilder):
    h, w = b.shape[:2]
    ox, oy = (BW - w) // 2, 0 if k in (1, 2) else BH - h   # hängende Posen oben bündig, die anderen unten
    streifen.paste(Image.fromarray(b), (k * BW + ox, oy))
    vol = b[..., 3] > 0
    if k in (1, 2):    # Haltepunkt: Mitte der obersten Pfote(n)
        ys, xs = np.nonzero(vol[:3])
        punkte.append([ox + float(xs.mean()), float(oy)])
    else:              # Bezugspunkt: unten Mitte
        punkte.append([BW / 2, float(BH)])
streifen.save(ZIEL)
print(ZIEL, BW, BH, punkte)
