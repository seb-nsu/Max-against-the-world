"""PF-G13 Kochlöffel im Finale: steckt in der Ofentür (Schritt B ohne Modell 08/15) und liegt nach der
Auflösung in einer Teigpfütze vor dem Ofen (FI_AUFL_NAR_0030).

Der Gemini-Bogen zeigt einen fremden Herd und ein Holzbrett. Damit der Löffel derselbe ist wie im Inventar, wird
er aus dem Inventarbild kochloeffel_zauberstab.png verkleinert (Farben auf die Farben des Inventarbilds gerundet),
die Pfütze aus Teigfarben des Kuchenbilds gesetzt.

Aufruf: python3 tools/grafik_finale/loeffel.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
QUELLE = WURZEL / "game" / "grafik" / "gegenstaende" / "kochloeffel_zauberstab.png"
ZIEL = WURZEL / "game" / "grafik" / "ambiente"

SPALT = 19   # Spalte im verkleinerten Löffel, an der die Laffe in der Tür verschwindet
TEIG = [(46, 26, 20), (77, 45, 33), (107, 66, 46), (140, 92, 64)]   # dunkel bis Glanz


def palette(a):
    farben = a[a[..., 3] > 128][:, :3]
    return np.unique(farben, axis=0).astype(float)


def runden(rgba, pal):
    rgb = rgba[..., :3].astype(float)
    d = ((rgb[:, :, None, :] - pal[None, None]) ** 2).sum(-1)
    out = np.zeros(rgba.shape, np.uint8)
    out[..., :3] = pal[d.argmin(-1)]
    out[..., 3] = np.where(rgba[..., 3] > 110, 255, 0)
    return out


def verkleinern(im, faktor, winkel=0.0, hoehe=1.0):
    pal = palette(np.asarray(im))
    gross = im.resize((im.width * 4, im.height * 4), Image.NEAREST)
    if winkel:
        gross = gross.rotate(winkel, Image.BICUBIC, expand=True)
    w = max(1, round(gross.width / 4 * faktor))
    h = max(1, round(gross.height / 4 * faktor * hoehe))
    klein = np.asarray(gross.resize((w, h), Image.LANCZOS))
    out = runden(klein, pal)
    ys, xs = np.nonzero(out[..., 3])
    return out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def umriss(a, farbe=(40, 22, 18)):
    """Ein Pixel dunkler Rand außen, wie bei den gemalten Dingen im Raum."""
    al = a[..., 3] > 0
    p = np.pad(al, 1)
    rand = (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~al
    a = a.copy()
    a[rand] = (*farbe, 255)
    return a


def in_tuer():
    """Gespiegelt (Stiel oben links), die Laffe steckt im Spalt: rechts der Spaltkante abgeschnitten."""
    im = Image.open(QUELLE).transpose(Image.FLIP_LEFT_RIGHT)
    a = verkleinern(im, 0.62)
    a = np.pad(a, ((1, 1), (1, 1), (0, 0)))
    a = umriss(a)
    a[:, SPALT:] = 0      # was rechts vom Spalt liegt, steckt hinter der Tür
    ys = np.nonzero(a[..., 3].any(1))[0]
    return a[ys.min():ys.max() + 1, :SPALT]


def am_boden():
    """Flach auf den Dielen (gestaucht, fast waagrecht), darunter die Teigpfütze."""
    im = Image.open(QUELLE)
    loeffel = umriss(np.pad(verkleinern(im, 0.58, winkel=-42, hoehe=0.6), ((1, 1), (1, 1), (0, 0))))
    lh, lw = loeffel.shape[:2]
    w, h = lw + 6, lh + 5
    bild = np.zeros((h, w, 4), np.uint8)
    yy, xx = np.mgrid[0:h, 0:w]
    # Pfütze: flache Ellipse mit zwei Ausbuchtungen, dunkler Rand, heller Glanz oben links
    cx, cy = 10.5, h - 4.0
    d = ((xx - cx) / 9.5) ** 2 + ((yy - cy) / 3.4) ** 2
    d2 = ((xx - (cx + 9)) / 3.5) ** 2 + ((yy - (cy + 1.4)) / 2.0) ** 2
    d3 = ((xx - (cx - 7)) / 3.0) ** 2 + ((yy - (cy + 0.8)) / 2.2) ** 2
    m = np.minimum(np.minimum(d, d2), d3)
    pf = m <= 1.0
    bild[pf] = (*TEIG[1], 255)
    bild[(m > 0.55) & pf] = (*TEIG[0], 255)
    bild[(m < 0.25) & (yy < cy)] = (*TEIG[2], 255)
    bild[(abs(xx - (cx - 4)) < 2.5) & (yy == int(cy - 2))] = (*TEIG[3], 255)
    # Spritzer
    for sx, sy in ((int(cx) + 15, h - 2), (int(cx) - 11, h - 2)):
        bild[sy, sx] = (*TEIG[0], 255)
    # Löffel darüber, Laffe in der Pfütze
    oy, ox = h - lh - 2, 3
    sicht = loeffel[..., 3] > 0
    bild[oy:oy + lh, ox:ox + lw][sicht] = loeffel[sicht]
    return bild


def main():
    for name, a in (("finale_loeffel_tuer", in_tuer()), ("finale_loeffel_boden", am_boden())):
        Image.fromarray(a, "RGBA").save(ZIEL / f"{name}.png")
        print(name, a.shape[1], "x", a.shape[0])


if __name__ == "__main__":
    main()
