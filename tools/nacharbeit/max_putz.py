"""Nachputz für Max-Bilder aus GIF und PixelLab (Animationsprüfung vom 24.12.2026, PR 149).

lichtroehre(i, c)   Schatten, Hände, Schuhe und Abzeichen wie im Stand; der Leuchtschweif endet oben mit Kontur
gehen_hinten(c)     angeschnittene Sohle bekommt eine runde Unterkante, Rest des alten Schuhs weg
gezogen(i, c)       kein brauner Fleck über dem Mund
"""

import numpy as np
from scipy import ndimage

PULLI = (58, 68, 102)
RAND = (38, 43, 68)
SCHWARZ = (24, 20, 37)
HAUT = (232, 183, 150)
HAAR = (115, 62, 57)
JEANS = ((18, 78, 137), (13, 58, 106))
ROT = (228, 59, 68)
ZEICHEN = (44, 232, 245)
VOLL = np.ones((3, 3), bool)


def ist(c, *farben):
    f = c[..., :3].astype(int)
    return (c[..., 3] > 0) & np.any([np.abs(f - x).sum(-1) < 12 for x in farben], axis=0)


def _linie(m):
    """Maske auf eine ein Pixel breite Linie verdünnen (Zhang-Suen)."""
    m = np.pad(m, 1).astype(np.uint8)
    geaendert = True
    while geaendert:
        geaendert = False
        for schritt in (0, 1):
            p = [np.roll(m, v, (0, 1)) for v in ((1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1))]
            nachbarn = sum(p)
            wechsel = sum((p[k] == 0) & (p[(k + 1) % 8] == 1) for k in range(8))
            if schritt == 0:
                offen = (p[0] * p[2] * p[4] == 0) & (p[2] * p[4] * p[6] == 0)
            else:
                offen = (p[0] * p[2] * p[6] == 0) & (p[0] * p[4] * p[6] == 0)
            weg = (m == 1) & (nachbarn >= 2) & (nachbarn <= 6) & (wechsel == 1) & offen
            if weg.any():
                m[weg] = 0
                geaendert = True
    return m[1:-1, 1:-1].astype(bool)


def _kleine(m, grenze):
    lab, n = ndimage.label(m, VOLL)
    if not n:
        return m
    groesse = ndimage.sum(m, lab, range(1, n + 1))
    return np.isin(lab, 1 + np.nonzero(groesse < grenze)[0])


def pulli(c):
    """Breite dunkle Schatten im Pulli werden Pullifarbe, dicke schwarze Falten eine Linie: der Stand hat nur Linien."""
    c = c.copy()
    nah = ndimage.binary_dilation(ist(c, PULLI), iterations=5)
    fern = ndimage.binary_dilation(ist(c, HAAR, *JEANS, HAUT, ROT), VOLL)
    frei = nah & ~fern & ndimage.binary_erosion(c[..., 3] > 0, VOLL)
    rand = ist(c, RAND)
    c[ndimage.binary_dilation(ndimage.binary_opening(rand, VOLL), VOLL) & rand & frei, :3] = PULLI
    schwarz = ist(c, SCHWARZ)
    c[schwarz & ndimage.binary_opening(schwarz, np.ones((2, 2))) & ~_linie(schwarz) & frei, :3] = PULLI
    dunkel = ist(c, SCHWARZ, RAND)
    c[_kleine(dunkel, 6) & frei, :3] = PULLI
    return c


# Hände über dem Kopf: x0, x1, y0, y1 je Bild der Folge
HAENDE = {10: [(174, 192, 34, 52)], 12: [(166, 193, 28, 44)], 13: [(172, 199, 25, 45)], 14: [(193, 220, 24, 43)]}


def lichtroehre(i, c):
    c = pulli(c)
    f = c[..., :3].astype(int)
    summe = f.sum(-1)
    for x0, x1, y0, y1 in HAENDE.get(i, ()):
        k, s = c[y0:y1, x0:x1], summe[y0:y1, x0:x1]
        blau = f[y0:y1, x0:x1, 2] - f[y0:y1, x0:x1, 0] > 25
        k[(k[..., 3] > 0) & (s > 290) & ~blau, :3] = HAUT
        k[(k[..., 3] > 0) & (s <= 290) & (s > 150) & (f[y0:y1, x0:x1, 0] > 85), :3] = SCHWARZ
    # Schuhe: Brauntöne rot, helle Kappen hautfarben wie im Stand
    k, r, g, b = c[160:], f[160:, :, 0], f[160:, :, 1], f[160:, :, 2]
    voll = k[..., 3] > 0
    k[voll & (r > 95) & (r - g > 45) & (r - b > 45) & (g < 120), :3] = ROT
    schweif = ndimage.binary_dilation(ist(c, (180, 230, 250), (140, 175, 215)), iterations=2)[160:]
    k[voll & (r + g + b > 420) & (b - r < 40) & ~schweif, :3] = HAUT
    # Abzeichen: hellblau aus dem GIF -> Türkis wie im Stand
    hell = (c[..., 3] > 0) & (f[..., 2] - f[..., 0] > 30) & (summe > 380)
    lab, n = ndimage.label(hell, VOLL)
    stoff = ist(c, PULLI, RAND, SCHWARZ)
    for j in range(1, n + 1):
        m = lab == j
        if 4 < m.sum() < 45 and stoff[ndimage.binary_dilation(m, VOLL, iterations=2) & ~m].mean() > 0.8:
            c[m, :3] = ZEICHEN
    if i == 12:                                      # hier hat das Abzeichen einen blauen Rand
        x = c[70:90, 190:220]
        x[(x[..., 3] > 0) & (x[..., 2].astype(int) - x[..., 0] > 60) & (x[..., 2] > 150), :3] = ZEICHEN
    # Türkise Punkte im Schweif bekommen das Hellblau daneben
    punkt = ist(c, ZEICHEN)
    schweif = (c[..., 2] > 200) & (c[..., 3] > 0) & ~punkt
    lab, n = ndimage.label(punkt, VOLL)
    for j in range(1, n + 1):
        m = lab == j
        ring = ndimage.binary_dilation(m, VOLL) & ~m
        if schweif[ring].mean() > 0.6:
            c[m, :3] = np.median(c[ring & schweif][:, :3], axis=0)
    # Schweif, der oben aus der Zelle ragt: Ecken abrunden, Kontur schließen
    xs = np.nonzero(c[0, :, 3])[0]
    if len(xs) > 3:
        for zeile, einzug in enumerate((3, 1)):
            for a, b2 in ((xs[0], xs[0] + einzug), (xs[-1] - einzug + 1, xs[-1] + 1)):
                c[zeile, a:b2] = 0
        c[0, xs[0] + 3:xs[-1] - 2, :3] = RAND
        for x in (xs[0] + 1, xs[0] + 2, xs[-1] - 1, xs[-1] - 2):
            c[1, x] = (*RAND, 255)
    return c


def gehen_hinten(c):
    c = c.copy()
    h = c.shape[0]
    lab, n = ndimage.label(ist(c, (192, 203, 220), (139, 155, 180)))
    for j in np.unique(lab[h - 1][lab[h - 1] > 0]):
        m = lab == j
        if m[h - 1].sum() < 3:
            continue
        # neben der Sohle: Rest des alten Schuhs weg, nur ein Pixel Kontur bleibt
        for y in range(max(h - 9, np.nonzero(m.any(1))[0][0] + 3), h):
            xs = np.nonzero(m[y])[0]
            c[y, xs[0] - 14:xs[0] - 1] = 0
            c[y, xs[-1] + 2:xs[-1] + 9] = 0
        # runde Unterkante auf der Fußlinie statt des geraden Schnitts
        a, b = np.nonzero(m[h - 1])[0][[0, -1]]
        c[h - 1, a - 1:b + 2] = 0
        c[h - 1, a + 1:b] = (*RAND, 255)
        c[h - 2, a - 1:b + 2][[0, -1]] = 0
        c[h - 2, [a, b]] = (*RAND, 255)
    return c


def gezogen(i, c):
    c = c.copy()
    haar = ist(c, HAAR)
    lab, n = ndimage.label(haar)
    haut = ist(c, HAUT, SCHWARZ, RAND)
    for j in range(1, n + 1):
        m = lab == j
        if not 3 < m.sum() < 60:
            continue
        ring = ndimage.binary_dilation(m, VOLL) & ~m
        ys, xs = np.nonzero(m)
        gesicht = ist(c, HAUT)[max(0, ys.min() - 6):ys.min(), xs.min():xs.max() + 1]
        if haut[ring].mean() > 0.8 and gesicht.size and gesicht.mean() > {6: -1, 7: 0.2}.get(i, 0.5):
            c[m, :3] = SCHWARZ if i >= 6 else HAUT   # im Schrei ist es die Mundhöhle
            if i < 6:                                # einzelner Punkt am Rand des Flecks
                punkte = (c[..., 3] > 0) & ~ist(c, HAUT, HAAR)
                c[_kleine(punkte, 2) & ndimage.binary_dilation(m, VOLL, iterations=4), :3] = HAUT
    return c
