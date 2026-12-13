"""Seitengang aus einem 3D-Render malen (Stufe C Runde 7, 13.12.).

Der alte Max-Seitengang war ein Teile-Rig: gedrehte Stand-Beinstücke, deren Falten mitgedreht wurden und deren
Umschläge und Schuhe sich ohne Tiefe überlagerten. Das las sich als „mehrere Beine“. Hier gibt ein Seiten-Render des
3D-Modells (tools/lauf_rig/seite_rendern.py) je Bild nur die Lage der Beine: welche Pixel nahe Hose, naher Schuh,
ferne Hose und ferner Schuh sind, dazu die Fußneigung aus den Knochen. Gemalt wird in den Farben des Stands:
Hosenbein als Fläche mit einem Umriss, Umschlag vier bis fünf Pixel über dem Schuh, zwei kurze Faltenstriche,
der Schuh pixelgenau aus dem Stand (RotSprite-gedreht nach der Fußneigung). Das ferne Bein ist dunkler und liegt
hinten, das nahe vorn.
"""
import math

import numpy as np
from PIL import Image
from scipy import ndimage

UMRISS = (38, 43, 68)
LINIE = (24, 20, 37)


def ist(c, f):
    return (c[..., 3] > 0) & (c[..., :3] == f).all(-1)


def scale2x(a):
    """EPX/Scale2x: verdoppelt Pixelkunst, ohne neue Farben zu erfinden."""
    h, w = a.shape[:2]
    p = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode="edge")
    e, b, hh, d, f = p[1:-1, 1:-1], p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]

    def gleich(x, y):
        return (x == y).all(-1)

    k = ~gleich(b, hh) & ~gleich(d, f)
    o = np.zeros((h * 2, w * 2, a.shape[2]), a.dtype)
    o[0::2, 0::2] = np.where((k & gleich(d, b))[..., None], d, e)
    o[0::2, 1::2] = np.where((k & gleich(b, f))[..., None], f, e)
    o[1::2, 0::2] = np.where((k & gleich(d, hh))[..., None], d, e)
    o[1::2, 1::2] = np.where((k & gleich(hh, f))[..., None], f, e)
    return o


def rotsprite(s, winkel):
    """Pixelkunst drehen (RotSprite-Art): 8fach per Scale2x, nächster Nachbar drehen, Blockmitte abtasten."""
    a = np.pad(s, ((4, 4), (4, 4), (0, 0)))
    for _ in range(3):
        a = scale2x(a)
    r = np.array(Image.fromarray(a).rotate(winkel, resample=Image.NEAREST, expand=True))
    h, w = r.shape[0] // 8, r.shape[1] // 8
    out = r[4::8, 4::8][:h, :w].copy()
    ys, xs = np.nonzero(out[..., 3] > 0)
    return out[ys.min():ys.max() + 1, xs.min():xs.max() + 1] if len(ys) else out


def drehen(s, k):
    """Stempel nach Neigung k (dy/dx, positiv: Spitze tiefer) drehen."""
    return s if abs(k) < 0.08 else rotsprite(s, -math.degrees(math.atan(k)))


def dunkel(s, f=0.62, linien=(UMRISS, LINIE, (14, 12, 22))):
    d = s.copy()
    m = d[..., 3] > 0
    d[m, :3] = (d[m, :3].astype(float) * f).astype(np.uint8)
    for u in linien:
        mm = ist(s, u)
        d[mm] = s[mm]
    return d


def glatt(m):
    m = ndimage.binary_closing(m, np.ones((2, 2)))
    m = ndimage.binary_opening(m, np.ones((2, 2))) | (m & ndimage.binary_erosion(m, np.ones((1, 3))))
    return ndimage.binary_fill_holes(m)


def rand(m):
    p = np.pad(m, 1)
    return m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])


def falten(c, hose, linie=LINIE, anteile=((0.35, 0.4), (0.68, 0.45))):
    """Zwei kurze Faltenstriche (3 Pixel entlang der Beinachse) wie im Stand."""
    ys = np.nonzero(hose.any(1))[0]
    if len(ys) < 8:
        return
    y0, y1 = ys.min(), ys.max()
    for a, b in anteile:
        y = int(y0 + (y1 - y0) * a)
        for dy in (-1, 0, 1):
            r = np.nonzero(hose[y + dy])[0]
            if len(r) < 6:
                continue
            xx = int(r.min() + (r.max() - r.min()) * b)
            if hose[y + dy, xx]:
                c[y + dy, xx] = (*linie, 255)


def bein_anschliessen(hose, schuh, max_luecke=6):
    """Hose je Spalte bis an die Schuhoberkante verlängern; Hose unterhalb davon weg."""
    hose = hose.copy()
    for x in range(hose.shape[1]):
        sy, hy = np.nonzero(schuh[:, x])[0], np.nonzero(hose[:, x])[0]
        if len(sy) and len(hy) and hy.max() < sy.min() and sy.min() - hy.max() <= max_luecke:
            hose[hy.max():sy.min(), x] = True
    return hose & ~schuh


def schuh_lage(ziel, t):
    """Lage des (gedrehten) Stempels t, die die Schuhmaske ziel am besten deckt."""
    m = t[..., 3] > 0
    h, w = m.shape
    hh, ww = ziel.shape
    ys, xs = np.nonzero(ziel)
    best = None
    for y0 in range(max(ys.min() - h, 0), min(ys.max() + 2, hh - h + 1)):
        for x0 in range(max(xs.min() - w, 0), min(xs.max() + 2, ww - w + 1)):
            z = ziel[y0:y0 + h, x0:x0 + w]
            wert = (m & z).sum() - 1.5 * (m & ~z).sum()
            if best is None or wert > best[0]:
                best = (wert, y0, x0)
    full = np.zeros((hh, ww, 4), np.uint8)
    _, y0, x0 = best
    full[y0:y0 + h, x0:x0 + w] = t
    return full


def auf_boden(schuhe, boden, hoechstens=2):
    """Beide Schuhbilder gemeinsam bis zu `hoechstens` Pixel absenken, damit der tiefere auf der Bodenzeile steht
    (sonst hebt die ganze Figur in einzelnen Bildern um einen Pixel ab)."""
    unten = max((np.nonzero(s[..., 3].any(1))[0].max() for s in schuhe if s[..., 3].any()), default=boden)
    d = boden - unten
    if not 0 < d <= hoechstens:
        return schuhe
    out = []
    for s in schuhe:
        t = np.zeros_like(s)
        t[d:] = s[:-d]
        out.append(t)
    return out


def ein_bein(c, hose, schuh, farbe, ums_farbe, darf, vorn_ueber):
    schuh_m = schuh[..., 3] > 0
    hose = bein_anschliessen(hose, schuh_m) & darf
    dist = ndimage.distance_transform_edt(~schuh_m)
    ums = hose & (dist <= 5.5)
    ums |= ndimage.binary_dilation(ums, np.ones((1, 3))) & darf & ~schuh_m & (dist <= 5.5)
    hose |= ums
    c[hose] = (*farbe, 255)
    c[ums] = (*ums_farbe, 255)
    falten(c, hose & ~ums)
    r = rand(hose)
    c[r] = (*UMRISS, 255)
    p = np.pad(ums, 1)
    c[ums & ~p[:-2, 1:-1] & ~r] = (*LINIE, 255)
    sm = schuh_m & ~hose & (darf | vorn_ueber)
    c[sm] = schuh[sm]
    return c, hose | sm


def beine_malen(rumpf, klassen, schuh_stand, k_nah, k_fern, farben, boden=199):
    """rumpf: Zelle ohne Beine; klassen: 0 Luft, 1 Körper, 2/3 nahe Hose/Schuh, 4/5 ferne Hose/Schuh.
    farben: (hose_nah, hose_fern, umschlag_nah, umschlag_fern)."""
    c = rumpf.copy()
    frei = c[..., 3] == 0
    fern_schuh = schuh_lage(klassen == 5, drehen(dunkel(schuh_stand), k_fern))
    nah_schuh = schuh_lage(klassen == 3, drehen(schuh_stand, k_nah))
    fern_schuh, nah_schuh = auf_boden([fern_schuh, nah_schuh], boden)
    c, fern = ein_bein(c, glatt(klassen == 4), fern_schuh, farben[1], farben[3], frei, np.zeros_like(frei))
    c, _ = ein_bein(c, glatt(klassen == 2), nah_schuh, farben[0], farben[2], frei | fern, fern)
    neu = (c[..., 3] > 0) & frei
    lab, n = ndimage.label(neu, np.ones((3, 3)))
    for i in range(1, n + 1):
        if (lab == i).sum() < 6:
            c[lab == i] = 0
    c[boden + 1:] = 0
    return c
