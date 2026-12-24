"""Nachbesserung zu gif22_pixellab.py (Sebastian, 22.12.2026): Köpfe und Schuhe aus dem Standbild.

PixelLab änderte in tasche (65) das Gesicht und in werfen (73) die Käsemaske, und die Schuhe wurden beim Wurf zu roten
Flächen. Hier kommt der Kopf des Standbilds geneigt auf die Bilder (für tasche mit Blick nach unten), die Schuhe werden
durch die des Standbilds und durch zwei gut gezeichnete Bilder derselben Bewegung ersetzt.
Alle Angaben je Bildnummer der fertigen Animation, in Pixeln der Zelle.
"""
import numpy as np
from scipy import ndimage

UMRISS, RAND = (24, 20, 37), (38, 43, 68)
HAAR, HAUT, WEISS, ROT = (115, 62, 57), (232, 183, 150), (255, 255, 255), (228, 59, 68)
PULLI, AUFSCHLAG, JEANS = (58, 68, 102), (90, 105, 136), (18, 78, 137)
TUERKIS = (44, 232, 245)
OHR, AUGE = (246, 117, 122), (254, 174, 52)   # Pixel
UMHANG = [(198, 214, 231), (244, 244, 248)]
GOLD = [(184, 134, 42), (246, 220, 106), (226, 184, 58)]   # Rand, Licht, Fläche der Käsemaske
ACHT = np.ones((3, 3), bool)
HALS = (194, 56)   # Drehpunkt des Kopfs im Standbild
# Bild: (Neigung in Grad, dx, dy)
KOPF = {
    "tasche": {3: (6, 2, 2), 4: (13, 4, 5), 5: (14, 4, 5), 6: (14, 4, 5), 7: (13, 4, 5), 8: (12, 4, 5), 9: (9, 4, 5),
               10: (7, 4, 5), 11: (7, 4, 5)},
    "werfen": {1: (0, 2, 2), 6: (-2, 11, 12), 7: (-2, 12, 8), 8: (-2, 11, 8), 9: (0, 4, 5), 10: (5, 22, 9),
               11: (10, 32, 24), 12: (9, 31, 24), 13: (7, 30, 23), 14: (6, 25, 19), 15: (4, 20, 14), 16: (2, 15, 9),
               17: (1, 6, 3), 18: (0, 3, 1)},
}
SYMBOL_SICHTBAR = (1, 33, 34, 35, 36, 37)   # sneaker
# sneaker: PixelLab ließ Nase und Mund weg. Bild: Versatz des Kopfs gegen Bild 13, von dort kommt das Gesicht
GESICHT = {24: (3, 15), 25: (1, 14), 26: (1, 14), 27: (6, -3), 28: (6, -3), 29: (6, -3), 30: (6, -3), 31: (6, -3),
           32: (6, -3), 33: (3, -2), 34: (-2, 15), 35: (-8, 16), 36: (-15, 15)}
# sneaker, lose Striche an Katzennase und Schwanz. Bild: Zeilen, Spalten
STRICHE = {22: (30, 46, 212, 222), 23: (30, 39, 211, 222), 24: (30, 39, 211, 222),
           26: (80, 90, 146, 154), **dict.fromkeys(range(27, 33), (62, 74, 146, 158)), 33: (66, 75, 146, 156),
           34: (82, 92, 142, 152), 35: (82, 92, 136, 146), 36: (82, 95, 126, 136)}
MASKE_VON_VORN = (2, 3, 4, 5)
# Bild: (hinterer Fuß, vorderer Fuß). „vorn“ = Schuh im Stand, „hinten“ = Abrollfuß aus Bild 15, „frontal“ = Bild 4
SCHUHE = {
    5: (None, (7, 31, -6)),
    6: (("frontal", 4, 0.4), (0, 30, -5)), 7: (("frontal", 8, 0.34), (7, 30, -7)),
    8: (("frontal", 9, 0.39), (7, 30, -7)), 9: (("frontal", 10, 0.3), (7, 30, -7)),
    10: (("hinten", 8, 11, -1), (14, 12, -4)), 11: (("hinten", 8, -8, 1), (0, 26, 0)),
    12: (("hinten", 8, -7, 1), (0, 26, 0)), 13: (("hinten", 8, -7, 1), (0, 26, 0)),
    14: (("hinten", 0, -7, 0), (0, 26, 0)),
}


def ist(a, *farben):
    m = np.zeros(a.shape[:2], bool)
    for f in farben:
        m |= np.all(a[..., :3] == f, axis=-1)
    return m & (a[..., 3] > 0)


def gross_genug(m, zahl):
    lab, _ = ndimage.label(m, ACHT)
    z = np.bincount(lab.ravel())
    z[0] = 0
    return z[lab] >= zahl


def verdoppeln(a):
    """Scale2x: Kanten bleiben beim Drehen scharf und einfarbig (RotSprite)."""
    p = np.pad(a, ((1, 1), (1, 1), (0, 0)), "edge")
    o, u, li, re = p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]

    def gleich(x, y):
        return np.all(x == y, axis=-1)[..., None]

    ecke = ~gleich(o, u) & ~gleich(li, re)
    n = np.zeros((a.shape[0] * 2, a.shape[1] * 2, 4), a.dtype)
    n[::2, ::2] = np.where(ecke & gleich(li, o), li, a)
    n[::2, 1::2] = np.where(ecke & gleich(o, re), re, a)
    n[1::2, ::2] = np.where(ecke & gleich(li, u), li, a)
    n[1::2, 1::2] = np.where(ecke & gleich(u, re), re, a)
    return n


def gedreht(a, grad, punkt, dx, dy):
    if grad:
        g = verdoppeln(verdoppeln(verdoppeln(a)))
        h, w = a.shape[:2]
        t = np.radians(grad)
        yy, xx = np.mgrid[:h, :w]
        qx, qy = xx - punkt[0], yy - punkt[1]
        sx = np.round((punkt[0] + np.cos(t) * qx + np.sin(t) * qy + .5) * 8 - .5).astype(int)
        sy = np.round((punkt[1] - np.sin(t) * qx + np.cos(t) * qy + .5) * 8 - .5).astype(int)
        ok = (sx >= 0) & (sy >= 0) & (sx < w * 8) & (sy < h * 8)
        a = np.zeros_like(a)
        a[ok] = g[sy[ok], sx[ok]]
    return np.roll(a, (dy, dx), (0, 1))


def kopf_aus_stand(stand):
    """Kopf des Standbilds mit einem Stück Hals, das unter die Kapuze reicht."""
    k = stand.copy()
    k[55:] = 0
    k[55:66, 190:201] = HAUT + (255,)
    k[55:66, 190] = UMRISS + (255,)
    k[55:57, 201] = k[57:66, 200] = RAND + (255,)
    return k


def blick_nach_unten(k):
    k = k.copy()
    auge = k[39:42, 200:209]
    auge[(auge[..., 3] > 0) & ~np.all(auge[..., :3] == RAND, axis=-1)] = HAUT + (255,)
    k[40, 201:208] = k[41, 203:207] = k[42, 204:206] = UMRISS + (255,)
    k[41, 202] = WEISS + (255,)
    return k


def ohne_kopf(c, unten, links, rechts):
    """Im Fenster des Kopfs bleibt nur, was an Pulli oder Umhang hängt."""
    c = c.copy()
    stoff = ist(c, PULLI, AUFSCHLAG, *UMHANG)
    stoff &= gross_genug(stoff, 61)
    weg = np.zeros(c.shape[:2], bool)
    weg[:unten, links:rechts] = True
    weg &= ~(ndimage.binary_dilation(stoff, ACHT) & (ist(c, UMRISS, RAND) | stoff))
    weg &= ~ndimage.binary_fill_holes((c[..., 3] > 0) & ~weg)   # dunkles Kapuzenfutter bleibt
    c[weg] = 0
    krume = ~gross_genug(c[..., 3] > 0, 12)
    krume[unten:] = False
    c[krume] = 0
    return c


def kopf_setzen(c, kopf, lage, fenster):
    n = gedreht(kopf, lage[0], HALS, lage[1], lage[2])
    koerper = ohne_kopf(c, *fenster)
    m = koerper[..., 3] > 0
    n[m] = koerper[m]
    return n


def maske_schattieren(c):
    """Käsemaske von vorn: heller Streifen oben, dunkle Unterkante und dunkles Band wie im Stand."""
    gold = ist(c, *GOLD)
    flaeche = gold & ndimage.binary_dilation(ndimage.binary_opening(gold, np.ones((2, 2), bool)), ACHT)
    offen = ~(gold | ist(c, WEISS, UMRISS))
    c[gold, :3] = GOLD[0]
    c[flaeche, :3] = GOLD[2]
    c[flaeche & np.roll(offen, -1, 0), :3] = GOLD[0]
    oben = flaeche & ~np.roll(flaeche, 1, 0)
    c[np.roll(oben, 1, 0) & flaeche & ~np.roll(offen, -1, 0), :3] = GOLD[1]
    return c


def symbol_tuerkis(c):
    """Das Leuchtsymbol auf dem Pulli war beim Sitzen hautfarben: kleine helle Flecken im dunklen Schild umfärben."""
    x0, x1, y0, y1 = 154, 178, 120, 154
    hell = ist(c, HAUT, HAAR, WEISS, ROT)
    lab, n = ndimage.label(hell, ACHT)
    for k in range(1, n + 1):
        m = lab == k
        ys, xs = np.nonzero(m)
        if len(ys) > 40 or ys.min() < y0 or ys.max() > y1 or xs.min() < x0 or xs.max() > x1:
            continue
        rand = ndimage.binary_dilation(m, ACHT) & ~m
        if ist(c, UMRISS, RAND)[rand].mean() > 0.4:
            c[m, :3] = TUERKIS
    return c


def ohne_rosa(c):
    """Einzelne rosa Pünktchen an Gesicht, Händen und Symbol bekommen die Farbe daneben (Halsband und Ohren bleiben)."""
    r, g, bl = (c[..., k].astype(int) for k in range(3))
    rosa = (c[..., 3] > 0) & (r > 200) & (g < 140) & (bl < 160)
    lab, n = ndimage.label(rosa, ACHT)
    for k in range(1, n + 1):
        m = lab == k
        if m.sum() > 8:
            continue
        rand = ndimage.binary_dilation(m, ACHT) & ~m
        for farbe in (TUERKIS, HAUT, HAAR):
            if ist(c, farbe)[rand].any():
                c[m, :3] = farbe
                break
    return c


def gesicht_setzen(c, vorlage, dx, dy):
    """Gesicht mit Haaren über der Stirn aus der Vorlage; die Naht liegt in einfarbigem Haar und an der Schläfe."""
    c = c.copy()
    for y0, y1, x0, x1 in ((68, 96, 170, 202), (96, 101, 170, 195), (101, 105, 177, 195)):
        c[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = vorlage[y0:y1, x0:x1]
    return c


def striche_weg(c, y0, y1, x0, x1):
    feld = c[y0:y1, x0:x1]
    feld[~ist(feld, HAAR)] = 0
    return c


def katze_faerben(c):
    """Ohr der Katze rosa, Auge gelb: Die Zwischenbilder mischen beides mit dem Hautton."""
    oben = int(np.nonzero((c[..., 3] > 0).any(1))[0][0])
    kopf = c[oben:oben + 22]
    kopf[:11][ist(kopf[:11], HAUT), :3] = OHR
    kopf[11:][ist(kopf[11:], HAUT, OHR), :3] = AUGE
    return c


def bein(c):
    s = ist(c, AUFSCHLAG, JEANS)
    s &= gross_genug(s, 26)
    return s | (ndimage.binary_dilation(s, ACHT) & ist(c, UMRISS, RAND))


def fuss(c, links, rechts, oben):
    f = np.zeros_like(c)
    m = (c[..., 3] > 0) & ~bein(c)
    f[oben:, links:rechts][m[oben:, links:rechts]] = c[oben:, links:rechts][m[oben:, links:rechts]]
    f[~gross_genug(f[..., 3] > 0, 20)] = 0
    return f


def frontal_schraeg(f, dx, neigung):
    """Der Schuh von vorn, Zeile für Zeile zur Hose hin versetzt, darüber der Knöchel."""
    n = np.zeros_like(f)
    for y in range(174, 200):
        v = dx + round((199 - y) * neigung)
        if y >= 184:
            n[y] = np.roll(f[y], v, 0)
        else:
            n[y, 152 + v:160 + v] = HAUT + (255,)
            n[y, 152 + v] = n[y, 160 + v] = RAND + (255,)
    return n


def schuhe_setzen(c, hinten, vorn, formen):
    x0 = 140 if hinten else 205
    c = c.copy()
    halt = bein(c)
    feld = np.zeros(c.shape[:2], bool)
    feld[174:, x0:250] = True
    c[feld & ~halt] = 0
    schichten = []
    if hinten and hinten[0] == "frontal":
        schichten.append(frontal_schraeg(formen["frontal"], *hinten[1:]))
    elif hinten:
        schichten.append(gedreht(formen["hinten"], hinten[1], (176, 178), *hinten[2:]))
    schichten.append(gedreht(formen["vorn"], vorn[0], (191, 184), *vorn[1:]))
    f = np.zeros_like(c)
    for s in schichten:
        f[s[..., 3] > 0] = s[s[..., 3] > 0]
    saum = np.roll(ist(c, AUFSCHLAG), 1, 0) & ~halt & feld
    f[saum] = RAND + (255,)
    m = (f[..., 3] > 0) & (c[..., 3] == 0)
    c[m] = f[m]
    return c


def nachbessern(an, zellen):
    """zellen: fertige Bilder in Zellengröße, Bild 0 ist der Stand."""
    if an == "sneaker":
        aus = [zellen[0]]   # Sitzbild aus PR 149, bleibt wie es ist
        for i, c in enumerate(zellen[1:], 1):
            if i in GESICHT:
                c = gesicht_setzen(c, zellen[13], *GESICHT[i])
            if i in STRICHE:
                c = striche_weg(c, *STRICHE[i])
            aus.append(katze_faerben(ohne_rosa(symbol_tuerkis(c) if i in SYMBOL_SICHTBAR else c)))
        return aus
    if an not in KOPF:
        return zellen
    stand = zellen[0]
    kopf = kopf_aus_stand(stand)
    if an == "tasche":
        kopf = blick_nach_unten(kopf)
    else:
        formen = {"vorn": fuss(stand, 180, 222, 181), "hinten": fuss(zellen[15], 160, 190, 172),
                  "frontal": fuss(zellen[4], 145, 168, 181)}
    aus = []
    for i, c in enumerate(zellen):
        if i in KOPF[an]:
            _, dx, dy = lage = KOPF[an][i]
            fenster = (66, 150, 240) if an == "tasche" else (66 + dy, 173 + dx, 226 + dx)
            c = kopf_setzen(c, kopf, lage, fenster)
        if an == "werfen":
            if i in MASKE_VON_VORN:
                c = maske_schattieren(c)
            if i in SCHUHE:
                c = schuhe_setzen(c, *SCHUHE[i], formen)
        aus.append(c)
    return aus
