"""Werbespot-Set (Sebastian, 22.12.2026): Die Stühle waren neben den Figuren zu groß, die Klappe stand lose im Raum.

- Regiestuhl auf 75 % verkleinert, Füße bleiben auf derselben Bodenlinie.
- Filmklappe auf 75 % verkleinert, schräg an das vordere Stuhlbein gelehnt.
- Sessel mit Magnet auf dem Podest auf 80 % verkleinert (Fassung ohne Sessel als Untergrund).
Beide Fassungen des Raums (mit und ohne Sessel) bleiben sonst gleich. Das Skript läuft nur einmal: Steht der große
Stuhl nicht mehr im Bild, bricht es ab.
Aufruf: python3 tools/nacharbeit/werbe_set.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

HG = Path(__file__).resolve().parents[2] / "game/grafik/hintergruende"
MIT, OHNE = HG / "w4_bg_werbespot_set_v01.png", HG / "w4_bg_werbespot_set_leer_v01.png"
ACHT = np.ones((3, 3), bool)
STUHL = (348, 160, 474, 325)   # x0, y0, x1, y1 im alten Bild
KLAPPE = (460, 276, 518, 338)
BODEN_AB = 275
BODEN = [(200, 173, 138), (207, 180, 143)]


def ohne_requisiten(a):
    """Wand aus den Streifen daneben, Boden aus den Tönen ringsum; dazu die Schatten unter Stuhl und Klappe weg."""
    n = a.copy()
    x0, y0, x1, _ = STUHL
    for x in range(x0, x1 + 2):
        links = x < (x0 + x1) // 2
        lage = (x - x0) % 28
        lage = min(lage, 27 - lage)
        q = 330 + lage if links else 478 + lage
        n[y0:BODEN_AB, x] = a[y0:BODEN_AB, q]
    box = np.zeros(a.shape[:2], bool)
    box[BODEN_AB:340, 326:520] = True
    d = np.min([np.abs(a.astype(int) - t).sum(-1) for t in BODEN], axis=0)
    hell = (a.astype(int).sum(-1) > 560) & (np.arange(a.shape[1]) > 505)
    weg = box & ~((d < 24) | hell)
    weg = box & ndimage.binary_dilation(weg, ACHT, 2)
    kx0, ky0, kx1, ky1 = KLAPPE
    weg[ky0:ky1, kx0:kx1] = True
    _, (iy, ix) = ndimage.distance_transform_edt(weg | (np.arange(a.shape[0])[:, None] < BODEN_AB), return_indices=True)
    n[weg] = a[iy[weg], ix[weg]]
    # glatte Grenze zwischen den beiden Bodentönen, dann der Lichtkreis (links von der Klappe verdeckt)
    zweiter = (np.abs(n.astype(int) - BODEN[1]).sum(-1) <= np.abs(n.astype(int) - BODEN[0]).sum(-1)).astype(float)
    n[weg] = np.array(BODEN, np.uint8)[(ndimage.gaussian_filter(zweiter, 6) > 0.5).astype(int)][weg]
    for ton, spitze, mitte, hoch in (((213, 201, 155), 491, 300, 16), ((253, 249, 204), 497, 303, 8.5)):
        for x in range(spitze, 523):
            h = hoch * ((x - spitze) / (522 - spitze)) ** 0.5
            n[round(mitte - h):round(mitte + h) + 1, x] = ton
    return n


def ausschnitt(a, leer, box, schwelle=30, voll=False):
    x0, y0, x1, y1 = box
    m = np.abs(a.astype(int) - leer).sum(-1)[y0:y1, x0:x1] > schwelle
    lab, n = ndimage.label(m, ACHT)
    m = lab == 1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1))))
    m = ndimage.binary_opening(m, ACHT[:2, :2]) | (m & ndimage.binary_dilation(ndimage.binary_opening(m, ACHT), ACHT))
    lab, n = ndimage.label(m, ACHT)
    m = lab == 1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1))))
    if voll:   # Flächen in der Farbe der Wand dahinter gehören dazu
        m = ndimage.binary_fill_holes(ndimage.binary_closing(np.pad(m, 6), ACHT, 4))[6:-6, 6:-6]
    return np.dstack([a[y0:y1, x0:x1], m * np.uint8(255)])


def kleiner(s, faktor, grad=0, ohne_wand=False):
    """Verkleinern (und drehen) mit Flächenmittel, danach zurück auf die Farben des Ausschnitts."""
    im = Image.fromarray(s, "RGBA")
    if grad:
        g = im.resize((im.width * 4, im.height * 4), Image.NEAREST).convert("RGBa")
        im = g.rotate(grad, Image.BICUBIC, expand=True)
        faktor /= 4
    im = im.convert("RGBa").resize((round(im.width * faktor), round(im.height * faktor)), Image.BOX).convert("RGBA")
    k = np.asarray(im).copy()
    pal, zahl = np.unique(s[s[..., 3] > 0][:, :3], axis=0, return_counts=True)
    pal = pal[np.argsort(-zahl)[:48]].astype(int)
    if ohne_wand:   # Reste der Wandstreifen am Umriss
        r, g, b = pal.T
        pal = pal[~(((r > 150) & (g < 90)) | ((b > 110) & (b > r)) | ((r > 220) & (b < 60)))]
    m = k[..., 3] > 110
    k[m, :3] = pal[((k[m][:, None, :3].astype(int) - pal[None]) ** 2).sum(-1).argmin(1)]
    k[..., 3] = m * 255
    ys, xs = np.nonzero(m)
    return k[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def setzen(n, k, mitte_x, unten):
    h, w = k.shape[:2]
    x0, y0 = round(mitte_x - w / 2), unten - h + 1
    ziel = n[y0:y0 + h, x0:x0 + w]
    ziel[k[..., 3] > 0] = k[k[..., 3] > 0][:, :3]
    print(f"  Rechteck [{x0}, {y0}, {w}, {h}]")


def schatten(n, mx, my, rx, ry):
    for y in range(my - ry, my + ry + 1):
        for x in range(mx - rx, mx + rx + 1):
            r = ((x - mx) / rx) ** 2 + ((y - my) / ry) ** 2
            if r < 1 and y % 2 == 0 and (x + y // 2 * 2) % (2 if r < 0.5 else 4) == y // 2 % 2:
                n[y, x] = (74, 50, 56)


if __name__ == "__main__":
    mit, ohne = (np.asarray(Image.open(p).convert("RGB")) for p in (MIT, OHNE))
    if mit[180, 390].tolist()[2] < 100 or mit[180, 390].tolist()[0] > 230:
        raise SystemExit("Der große Regiestuhl steht nicht mehr im Bild: Skript ist schon gelaufen.")
    leer = ohne_requisiten(ohne)
    stuhl = ausschnitt(ohne, leer, STUHL)
    stuhl[:, 460 - STUHL[0]:][276 - STUHL[1]:, :, 3] = np.where(
        np.arange(stuhl.shape[1] - (460 - STUHL[0]))[None] > 1, 0, stuhl[276 - STUHL[1]:, 460 - STUHL[0]:, 3])
    klappe = ausschnitt(ohne, leer, (461, 276, 517, 337))
    schatten(leer, 408, 312, 50, 8)
    schatten(leer, 456, 320, 26, 4)
    setzen(leer, kleiner(stuhl, 0.75, ohne_wand=True), 412, 319)
    setzen(leer, kleiner(klappe, 0.75, 14), 458, 322)
    sessel = ausschnitt(mit, ohne, (555, 85, 725, 276), 40, voll=True)
    sessel[255 - 85:, :582 - 555, 3] = sessel[255 - 85:, 706 - 555:, 3] = 0   # Rand des Podests
    voll = leer.copy()
    setzen(voll, kleiner(sessel, 0.8), 641, 272)
    Image.fromarray(leer).save(OHNE, optimize=True)
    Image.fromarray(voll).save(MIT, optimize=True)
