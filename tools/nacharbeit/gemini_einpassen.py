"""Gemini-Nachmalungen (Posenbögen oder einzelne Zwischenbilder auf Magenta) auf eine Zelle eines Figurenbogens
zurückrechnen. Ergebnis landet als Quelle in tools/nacharbeit/quellen/stufe_c/<name>.png und wird dort von
stufe_c_<welt>.py mit quelle(<name>) eingesetzt (meist nur die geänderte Stelle).

Ablauf je Pose: Magenta freistellen, Posen von links nach rechts trennen, Maßstab und Lage per Deckungsgleichheit
(IoU) mit einer Bezugszelle suchen (optional nur in einem Zeilenband, etwa die Beine, wenn sich oben etwas ändert),
mit 4×4-k-Centroid verkleinern (wie tools/figur.py), auf die Farben des Figurenbogens rechnen, Einzelpixel glätten.

    python3 tools/nacharbeit/gemini_einpassen.py <roh.png> <figur> <bewegung> <bild> <name>
        [--pose N] [--band Y0,Y1] [--masstab S] [--zusatz rrggbb,...] [--spiegeln]

Die Gemini-Rohbilder liegen am PC unter assets/max/generiert/gemini/<welt>/stufe-c-2026-12-19/.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.signal import fftconvolve

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools"))
import figur  # noqa: E402

ZIEL = R / "tools/nacharbeit/quellen/stufe_c"


def zelle(fid, an, i):
    d = json.loads((R / f"game/daten/figuren/{fid}.json").read_text(encoding="utf-8"))
    w, h = d["bild"]
    im = np.asarray(Image.open(R / f"game/grafik/figuren/{fid}.png").convert("RGBA"))
    sp = d.get("spalten", im.shape[1] // w)
    k = d["animationen"][an]["von"] + i
    x, y = (k % sp) * w, (k // sp) * h
    return im[y:y + h, x:x + w].copy()


def figur_palette(fid):
    im = np.asarray(Image.open(R / f"game/grafik/figuren/{fid}.png").convert("RGBA"))
    px = im[im[..., 3] > 0][:, :3]
    farben, n = np.unique(px, axis=0, return_counts=True)
    return farben[n >= 12]


def freistellen(rgb, streng=False):
    """Maske der Figur: alles, was nicht Magenta ist (Kantenpixel mit Magenta-Anteil fallen weg)."""
    f = rgb.astype(np.int32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    if streng:
        bg = (r > 200) & (b > 200) & (g < 70)
    else:
        bg = ((r > 150) & (b > 150) & (g < 120) & (np.abs(r - b) < 90)) | (np.minimum(r, b) - g > 70)
    vorn = ~bg
    vorn = ndimage.binary_opening(vorn, iterations=1)
    return vorn


def posen(vorn):
    return figur.alle_figuren(vorn)


def _iou_lage(a, b, gew=None):
    """Beste Verschiebung von a (klein) in b (Zelle) nach IoU. a, b bool; gew optional Zeilenmaske für b."""
    bb = b.astype(np.float32) if gew is None else (b & gew).astype(np.float32)
    aa = a.astype(np.float32)
    inter = fftconvolve(bb, aa[::-1, ::-1], mode="full")
    na = aa.sum()
    nb = bb.sum()
    iou = inter / np.maximum(na + nb - inter, 1)
    y, x = np.unravel_index(np.argmax(iou), iou.shape)
    return iou[y, x], y - a.shape[0] + 1, x - a.shape[1] + 1


def verkleinern(rgb, vorn, rahmen, s):
    x0, y0, x1, y1 = rahmen
    H = max(1, round((y1 - y0) * s))
    W = max(1, round((x1 - x0) * s))
    teil = rgb[y0:y1, x0:x1]
    # Hintergrund mit der Farbe des nächsten Figurpixels füllen, damit Magenta beim Verkleinern nicht in dünne
    # Teile (Seil, Stift) blutet
    _, (iy, ix) = ndimage.distance_transform_edt(~vorn[y0:y1, x0:x1], return_indices=True)
    teil = teil[iy, ix]
    m = vorn[y0:y1, x0:x1].astype(np.uint8) * 255
    a = np.asarray(Image.fromarray(teil).resize((W * figur.F, H * figur.F), Image.LANCZOS), dtype=np.float32)
    mk = np.asarray(Image.fromarray(m).resize((W * figur.F, H * figur.F), Image.BOX)) / 255.0
    return figur.k_centroid(a, H, W), mk.reshape(H, figur.F, W, figur.F).mean((1, 3)) >= 0.5


def nach_kernen(vorn, kerne, pose):
    """Posen, die sich berühren und nicht in gerade Spalten passen: jede Pose wächst von ihrem Kern (x-Lage des
    Kopfs) entlang der Figur, bis sie an die Nachbarpose stößt. Gibt die Maske der gewählten Pose zurück."""
    k = 4
    klein = vorn[::k, ::k]
    lab = np.zeros(klein.shape, np.int32)
    for n, x in enumerate(kerne, 1):
        xs = slice(max(x // k - 6, 0), x // k + 6)
        oben = np.nonzero(klein[:, xs].any(1))[0].min()
        lab[oben:oben + 40, xs][klein[oben:oben + 40, xs]] = n
    while True:
        neu = ndimage.grey_dilation(lab, size=(3, 3))
        neu[~klein] = 0
        neu[lab > 0] = lab[lab > 0]
        if np.array_equal(neu, lab):
            break
        lab = neu
    gross = np.repeat(np.repeat(lab, k, 0), k, 1)[:vorn.shape[0], :vorn.shape[1]]
    return vorn & (gross == pose)


def einpassen(roh, ref, pal, pose=1, band=None, masstab=None, spiegeln=False, streng=False, suche=0.12, linien=(),
              teile=None, kerne=None):
    """roh: Pfad oder Array (RGB). ref: Bezugszelle RGBA. Gibt (Zelle RGBA, Maßstab, IoU) zurück.
    linien: [(roh_rgb, toleranz, ziel_rgb)] dünne Teile (Seil, Stift), deren Kontur beim Verkleinern sonst die Farbe
    gewinnt: jeder Zielpixel, in dem genug Rohpixel dieser Farbe liegen, bekommt ziel_rgb."""
    rgb = np.asarray(Image.open(roh).convert("RGB")) if isinstance(roh, (str, Path)) else roh
    if spiegeln:
        rgb = rgb[:, ::-1].copy()
    vorn = freistellen(rgb, streng)
    if kerne:
        vorn = nach_kernen(vorn, kerne, pose)
        lab, n = ndimage.label(ndimage.binary_dilation(vorn, iterations=3))
        if n > 1:
            groesse = ndimage.sum(vorn, lab, range(1, n + 1))
            vorn &= lab == 1 + int(np.argmax(groesse))
        ys, xs = np.nonzero(vorn)
        rahmen = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    elif teile:
        # Posen berühren sich (Möbel, Seil): Bogen in gleich breite Spalten teilen
        w = vorn.shape[1] / teile
        spalte = vorn.sum(0)
        grenzen = [0]
        for k in range(1, teile):
            lo, hi = int((k - 0.2) * w), int((k + 0.2) * w)
            grenzen.append(lo + int(np.argmin(spalte[lo:hi])))
        grenzen.append(vorn.shape[1])
        sp = np.zeros_like(vorn)
        sp[:, grenzen[pose - 1]:grenzen[pose]] = vorn[:, grenzen[pose - 1]:grenzen[pose]]
        # Reste der Nachbarposen (kleine Teile am Rand) weg: nur die größte Fläche und was an ihr hängt
        lab, n = ndimage.label(ndimage.binary_dilation(sp, iterations=3))
        if n > 1:
            groesse = ndimage.sum(sp, lab, range(1, n + 1))
            sp &= lab == 1 + int(np.argmax(groesse))
        vorn = sp
        ys, xs = np.nonzero(vorn)
        rahmen = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    else:
        rahmen = posen(vorn)[pose - 1]
    ref_a = ref[..., 3] > 0
    gew = None
    if band:
        gew = np.zeros(ref_a.shape, bool)
        gew[band[0]:band[1]] = True
    ys = np.nonzero(ref_a.any(1))[0]
    s0 = masstab or (ys.max() - ys.min() + 1) / (rahmen[3] - rahmen[1])
    kandidaten = [masstab] if masstab else s0 * np.linspace(1 - suche, 1 + suche, 25)
    best = None
    for s in kandidaten:
        _, m = verkleinern(rgb, vorn, rahmen, s)
        if gew is not None:
            # nur das Band vergleichen: die kleine Figur wird an derselben Stelle wie das Band beschnitten,
            # deshalb IoU auf der ganzen Maske, aber Zellmaske nur im Band
            pass
        iou, dy, dx = _iou_lage(m, ref_a, gew)
        if best is None or iou > best[0]:
            best = (iou, s, dy, dx)
    iou, s, dy, dx = best
    farben, m = verkleinern(rgb, vorn, rahmen, s)
    farben = figur.auf_palette(farben, pal)
    klein = np.zeros((*m.shape, 4), np.uint8)
    klein[..., :3] = farben
    klein[..., 3] = m * 255
    klein = figur.glaetten(klein)
    x0, y0, x1, y1 = rahmen
    for roh_rgb, tol, ziel in linien:
        nah = np.sqrt(((rgb[y0:y1, x0:x1].astype(np.float32) - roh_rgb) ** 2).sum(-1)) <= tol
        anteil = np.asarray(Image.fromarray(nah.astype(np.uint8) * 255).resize(m.shape[::-1], Image.BOX)) / 255.0
        t = (anteil > 0.12) & m
        klein[t, :3] = ziel
    z = np.zeros_like(ref)
    h, w = ref.shape[:2]
    for yy in range(klein.shape[0]):
        y = yy + dy
        if not 0 <= y < h:
            continue
        x0, x1 = max(0, dx), min(w, dx + klein.shape[1])
        if x0 >= x1:
            continue
        z[y, x0:x1] = klein[yy, x0 - dx:x1 - dx]
    return z, s, iou


def vorschau(zellen, pfad, z=4):
    """Zellen nebeneinander auf Grau, z-fach vergrößert."""
    h = max(c.shape[0] for c in zellen)
    w = sum(c.shape[1] for c in zellen) + 4 * (len(zellen) - 1)
    bild = Image.new("RGBA", (w, h), (90, 90, 110, 255))
    x = 0
    for c in zellen:
        bild.alpha_composite(Image.fromarray(c), (x, 0))
        x += c.shape[1] + 4
    bild.resize((w * z, h * z), Image.NEAREST).save(pfad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roh")
    ap.add_argument("figur")
    ap.add_argument("bewegung")
    ap.add_argument("bild", type=int)
    ap.add_argument("name")
    ap.add_argument("--pose", type=int, default=1)
    ap.add_argument("--band")
    ap.add_argument("--masstab", type=float)
    ap.add_argument("--zusatz", default="")
    ap.add_argument("--spiegeln", action="store_true")
    ap.add_argument("--streng", action="store_true")
    a = ap.parse_args()
    ref = zelle(a.figur, a.bewegung, a.bild)
    pal = figur_palette(a.figur)
    if a.zusatz:
        pal = np.concatenate([pal, [[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in a.zusatz.split(",")]])
    band = tuple(int(v) for v in a.band.split(",")) if a.band else None
    z, s, iou = einpassen(a.roh, ref, pal.astype(np.uint8), a.pose, band, a.masstab, a.spiegeln, a.streng)
    ZIEL.mkdir(parents=True, exist_ok=True)
    Image.fromarray(z).save(ZIEL / f"{a.name}.png")
    print(f"{a.name}: Maßstab {s:.4f}, IoU {iou:.3f}")


if __name__ == "__main__":
    main()
