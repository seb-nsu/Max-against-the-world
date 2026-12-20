"""Bewegungs-GIFs aus Sebastians Gemini-Chat (Runde 11, 19.12.2026) auf Zellgröße eines Figurenbogens bringen.

Gemini zeichnet die Figur im GIF neu; Maßstab und Lage stimmen von Bild zu Bild, aber nicht pixelgenau mit dem
Stand. Deshalb wird hier nur umgerechnet (alle Bilder mit demselben Maßstab und derselben Lage aus Bild 0, 4×4-
k-Centroid wie gemini_einpassen, Farben des Figurenbogens), und stufe_c_<welt>.py nimmt aus jedem Bild nur den
Teil, der sich bewegt (Gerds Winkarm, die Beine von Klon und Ente); der Rest bleibt der Stand.

    python3 tools/nacharbeit/gif_einpassen.py <gif> <figur> <name> [--bilder 1-8] [--bezug idle]

Ergebnis: tools/nacharbeit/quellen/stufe_c/<name>.png, die gewählten Bilder als Streifen nebeneinander.
Die GIFs liegen am PC unter assets/max/generiert/gemini/welt-N/gemini-chat-2026-12-19/.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import figur  # noqa: E402
import gemini_einpassen as ge  # noqa: E402

KREUZ = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)


def bilder(pfad):
    return [np.asarray(f.convert("RGB")) for f in ImageSequence.Iterator(Image.open(pfad))]


def _maske(rgb, bg):
    m = np.abs(rgb.astype(int) - bg).sum(-1) > 90
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(ndimage.binary_dilation(m, iterations=2))
    if n > 1:
        g = ndimage.sum(m, lab, range(1, n + 1))
        m &= lab == 1 + int(np.argmax(g))
    return m


def linien_maske(f, m0, abstand=35, hell=110):
    """Innenlinien und Falten im GIF (volle Größe): Pixel deutlich dunkler als ihre 7×7-Umgebung, innerhalb der
    Figur. Beim Verkleinern gehen sie sonst im Mittel der Fläche unter (Pulli als Einheitsfläche, Sebastian 20.12.)."""
    lum = f[..., :3].astype(np.float32) @ np.array([0.3, 0.59, 0.11], np.float32)
    return m0 & (lum < ndimage.uniform_filter(lum, 7) - abstand) & (lum < hell)


def umrechnen(roh, ref, pal, bezug_bild=0, suche=True, linien=None):
    """roh: Liste RGB-Bilder (GIF). ref: Bezugszelle RGBA (Stand). bezug_bild: das GIF-Bild, das dem Stand am
    ehesten gleicht (Maßstab und Lage werden daran bestimmt). suche=False: Maßstab nur aus der Höhe, nur die Lage
    nach IoU. linien: Farbe, in der die Innenlinien des GIFs nach dem Verkleinern nachgezogen werden (Anteil der
    Linienpixel je Zielpixel ab 0,3). Gibt Liste RGBA-Zellen zurück."""
    bg = np.median(np.concatenate([roh[0][:5].reshape(-1, 3), roh[0][-5:].reshape(-1, 3)]), 0)
    ms = [_maske(f, bg) for f in roh]
    ys, xs = np.nonzero(np.any(ms, 0))
    rahmen = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    ref_a = ref[..., 3] > 0
    r0, m0b = roh[bezug_bild], ms[bezug_bild]
    y0 = np.nonzero(m0b.any(1))[0]
    ry = np.nonzero(ref_a.any(1))[0]
    s0 = (ry.max() - ry.min() + 1) / (y0.max() - y0.min() + 1)
    best = None
    for s in s0 * (np.linspace(0.94, 1.06, 13) if suche else np.array([1.0])):
        _, m = ge.verkleinern(r0, m0b, rahmen, s)
        iou, dy, dx = ge._iou_lage(m, ref_a)
        if best is None or iou > best[0]:
            best = (iou, s, dy, dx)
    iou, s, dy, dx = best
    h, w = ref.shape[:2]
    aus = []
    for f, m0 in zip(roh, ms):
        farben, m = ge.verkleinern(f, m0, rahmen, s)
        k = np.zeros((*m.shape, 4), np.uint8)
        k[..., :3] = figur.auf_palette(farben, pal)
        k[..., 3] = m * 255
        if linien is not None:
            x0r, y0r, x1r, y1r = rahmen
            lm = linien_maske(f, m0)[y0r:y1r, x0r:x1r].astype(np.uint8) * 255
            anteil = np.asarray(Image.fromarray(lm).resize((m.shape[1], m.shape[0]), Image.BOX)) / 255.0
            k[(anteil >= 0.3) & m, :3] = linien
        k = figur.glaetten(k)
        z = np.zeros_like(ref)
        for yy in range(k.shape[0]):
            y = yy + dy
            x0, x1 = max(0, dx), min(w, dx + k.shape[1])
            if 0 <= y < h and x0 < x1:
                z[y, x0:x1] = k[yy, x0 - dx:x1 - dx]
        aus.append(z)
    print(f"Maßstab {s:.4f}, IoU {iou:.3f}, Lage {dy},{dx}")
    return aus


def streifen(name, w):
    """Quelle <name> wieder in Zellen der Breite w zerlegen."""
    q = np.asarray(Image.open(ge.ZIEL / f"{name}.png").convert("RGBA"))
    return [q[:, i * w:(i + 1) * w].copy() for i in range(q.shape[1] // w)]


def randfarbe(st):
    """Häufigste Farbe am Außenrand der Figur (Kontur)."""
    m = st[..., 3] > 0
    r = m & ndimage.binary_dilation(~m)
    f, n = np.unique(st[r][:, :3], axis=0, return_counts=True)
    return f[np.argmax(n)]


def saum(c, farbe, nur):
    """Außenrand der Figur innerhalb der Maske nur in der Konturfarbe (Magenta-Saum aus dem GIF weg)."""
    m = c[..., 3] > 0
    r = m & ndimage.binary_dilation(~m, structure=KREUZ) & nur
    c[r, :3] = farbe
    return c


def kleinteile_weg(c, mindest):
    m = c[..., 3] > 0
    lab, n = ndimage.label(m)
    if n:
        g = ndimage.sum(m, lab, range(1, n + 1))
        c[np.isin(lab, 1 + np.nonzero(g < mindest)[0])] = 0
    return c


def bewegt(bild, bild0, unten=None):
    """Maske der Pixel, die sich gegenüber Bild 0 desselben GIFs bewegen (größere Flächen, 2 px aufgeweitet)."""
    da = (bild[..., 3] > 0) != (bild0[..., 3] > 0)
    dc = np.abs(bild[..., :3].astype(int) - bild0[..., :3].astype(int)).sum(-1) > 120
    d = ndimage.binary_opening(da | (dc & (bild[..., 3] > 0)), iterations=1)
    lab, n = ndimage.label(d)
    if n:
        g = ndimage.sum(d, lab, range(1, n + 1))
        d = np.isin(lab, 1 + np.nonzero(g >= 12)[0])
    d = ndimage.binary_dilation(d, iterations=2)
    if unten is not None:
        d[unten:] = False
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gif")
    ap.add_argument("figur")
    ap.add_argument("name")
    ap.add_argument("--bilder", default=None, help="z. B. 1-8 (Bildnummern im GIF, ab 0)")
    ap.add_argument("--bezug", default="idle")
    ap.add_argument("--bezug-bild", type=int, default=0, help="GIF-Bild, das dem Stand gleicht (Maßstab/Lage)")
    a = ap.parse_args()
    ref = ge.zelle(a.figur, a.bezug, 0)
    zellen = umrechnen(bilder(a.gif), ref, ge.figur_palette(a.figur), a.bezug_bild)
    if a.bilder:
        von, bis = (int(v) for v in a.bilder.split("-"))
        zellen = zellen[von:bis + 1]
    ge.ZIEL.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.concatenate(zellen, 1)).save(ge.ZIEL / f"{a.name}.png")
    print(f"{len(zellen)} Bilder -> {ge.ZIEL / a.name}.png")


if __name__ == "__main__":
    main()
