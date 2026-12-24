"""Bewegungs-GIFs, die Gemini aus einem Spiel-Sprite gemacht hat, wieder in Spielbilder verwandeln (22.12.2026).

Vorgänger gif_einpassen.py rechnet nur um; dabei bleiben Umriss und Innenlinien braun und weich. Hier kommen dazu:
nur die Farben der gezeichneten Posen dieser Animation, der Umriss in der Umrissfarbe des Sprites und die dünnen
Innenlinien in seiner Linienfarbe. Damit sitzen die Bilder neben dem Stand, ohne dass sie neu gezeichnet werden.
Die Leinwand ist größer als die Zelle (pt Zeilen oben, pw Spalten je Seite), damit Flügel oder Seil ganz bleiben.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import figur  # noqa: E402
import gemini_einpassen as ge  # noqa: E402
from gif_einpassen import kleinteile_weg  # noqa: E402

LICHT = np.array([.3, .59, .11])


def maske(f, bg, gruen):
    """Figur ohne Hintergrund und ohne den Saum, in den die Hintergrundfarbe hineinblutet."""
    r, g, b = (f[..., i].astype(int) for i in range(3))
    saum = g - np.maximum(r, b) > 60 if gruen else np.minimum(r, b) - g > 70
    return ndimage.binary_opening((np.abs(f.astype(int) - bg).sum(-1) > 110) & ~saum)


def linien(c, umriss, innen, tiefe=22, dunkel=120):
    """Außenrand in die Umrissfarbe, dünne dunkle Striche im Inneren in die Linienfarbe des Sprites."""
    c = c.copy()
    a = c[..., 3] > 0
    if not a.any():
        return c
    _, (iy, ix) = ndimage.distance_transform_edt(~a, return_indices=True)
    hell = (c[..., :3].astype(float) @ LICHT)[iy, ix]
    if innen is not None:
        strich = ndimage.grey_closing(hell, size=(3, 3)) - hell > tiefe
        c[a & strich & (hell < dunkel), :3] = innen
    p = np.pad(a, 1)
    p[-1] = p[-2]   # unten steht die Figur auf, dort kein zusätzlicher Rand
    c[a & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]), :3] = umriss
    return c


def umzeichnen(roh, ref, pal, umriss, innen, pt=0, pw=0, bezug=0, nummern=None, umfaerben=(), massstab=None,
               gruen=False, dehnen=None, mindest=12):
    """roh: GIF-Bilder (RGB). ref: Spielzelle RGBA, der GIF-Bild `bezug` gleicht (Maßstab und Lage).
    umfaerben: [(rgb_im_gif, toleranz, rgb_im_spiel)] vor der Palette. dehnen: {Bildnummer: Faktor} auf den Maßstab,
    der Fußpunkt bleibt. Gibt {Bildnummer: Leinwand RGBA} zurück."""
    bg = np.median(roh[0][:5].reshape(-1, 3), 0)
    ms = [maske(f, bg, gruen) for f in roh]
    ys, xs = np.nonzero(np.any(ms, 0))
    ra = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    h, w = ref.shape[0] + pt, ref.shape[1] + 2 * pw
    ziel = np.zeros((h, w), bool)
    ziel[pt:, pw:w - pw] = ref[..., 3] > 0
    s0 = (np.ptp(np.nonzero(ziel.any(1))[0]) + 1) / (np.ptp(np.nonzero(ms[bezug].any(1))[0]) + 1)
    beste = None
    for s in [massstab] if massstab else s0 * np.linspace(.95, 1.05, 21):
        iou, dy, dx = ge._iou_lage(ge.verkleinern(roh[bezug], ms[bezug], ra, s)[1], ziel)
        if beste is None or iou > beste[0]:
            beste = (iou, s, dy, dx)
    iou, s, dy0, dx0 = beste
    print(f"  Maßstab {s:.4f}, Deckung mit dem Sprite {iou:.3f}")
    fuss_y = (ra[3] - ra[1]) * s
    aus = {}
    for n in range(len(roh)) if nummern is None else nummern:
        f = roh[n].copy()
        for von, tol, nach in umfaerben:
            nah = ndimage.binary_opening(np.sqrt(((f.astype(float) - von) ** 2).sum(-1)) < tol)
            f[ndimage.binary_closing(nah) & ms[n]] = nach
        t = s * (dehnen or {}).get(n, 1)
        farben, m = ge.verkleinern(f, ms[n], ra, t)
        k = np.zeros((*m.shape, 4), np.uint8)
        k[..., :3] = figur.auf_palette(farben, pal)
        k[..., 3] = m * 255
        k = kleinteile_weg(figur.glaetten(k), mindest)
        dy = dy0 + round(fuss_y - (ra[3] - ra[1]) * t)
        dx = dx0
        if t != s:   # waagerecht um die Zellmitte dehnen
            dx = round(w / 2 - (w / 2 - dx0) * t / s)
        z = np.zeros((h, w, 4), np.uint8)
        a0, a1, c0, c1 = max(0, dy), min(h, dy + k.shape[0]), max(0, dx), min(w, dx + k.shape[1])
        z[a0:a1, c0:c1] = k[a0 - dy:a1 - dy, c0 - dx:c1 - dx]
        z[z[..., 3] == 0] = 0
        aus[n] = linien(z, umriss, innen)
    return aus


def farben_aus(zellen, mindest=6):
    """Farben der gezeichneten Posen."""
    px = np.concatenate([z[z[..., 3] > 0][:, :3] for z in zellen])
    f, n = np.unique(px, axis=0, return_counts=True)
    return f[n >= mindest * len(zellen)]


def gif(pfad):
    im = Image.open(pfad)
    aus = []
    for i in range(im.n_frames):
        im.seek(i)
        aus.append(np.asarray(im.convert("RGB")))
    return aus
