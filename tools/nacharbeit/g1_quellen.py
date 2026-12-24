"""GIF-Überarbeitung Block 1 (Liste Nr. 1–11, gif-vorlagen-2026-12-20/liste.md): Sebastians Gemini-Chat-GIFs vom
20.12.2026 (Projektordner gif-einbau-1-2026-12-20/gifs/<nr>.gif) auf die Zellgröße der Figur bringen.

Je Auftrag wählbar: Farben des Figurenbogens (wie r4_quellen.py) oder eine eigene Palette aus den GIF-Bildern selbst
(Median-Cut über alle verkleinerten Bilder; beim Schmidt-Gang gab das Umrechnen auf die Stand-Palette Kritzel).
Ohne Öffnen der Maske, damit dünne Teile (Zirkelbeine, Stiele) bleiben; Magenta-Kanten fallen weg.
Maßstab und Lage kommen wie in gif_einpassen.umrechnen aus einem GIF-Bild, das dem Stand gleicht. Bezugszellen
stammen aus dem Git-Stand BASIS (main vor diesem Block), damit ein erneuter Lauf nicht doppelt erweitert.

    python3 tools/nacharbeit/g1_quellen.py [<gif-ordner> [<name> ...]]

Ergebnis: tools/nacharbeit/quellen/stufe_c/g1_<name>.png (alle GIF-Bilder als Streifen).
"""
import io
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import figur  # noqa: E402
import gif_einpassen as gif  # noqa: E402
import gemini_einpassen as ge  # noqa: E402

R = Path(__file__).resolve().parents[2]
BASIS = "f5429588"   # main nach PR 142 (20.12.)

# name: (gif-Nr., figur, Bezugszelle, GIF-Bild wie der Bezug, oben, seitlich je Seite, Farben, spiegeln)
# Farben: "stand" = Palette des Figurenbogens (wenn das GIF die Figur in anderen Tönen zeichnet und der Wechsel
# Stand -> Animation sonst springt, etwa Archimedes' weißes statt blaugraues Haar), Zahl = so viele Farben aus dem
# GIF selbst (Schmidt-Lehre: Hose und Pantoffeln wie im GIF)
AUFTRAEGE = {
    "archimedes_kratzen": (1, "archimedes", ("idle", 0), 0, 6, 22, "stand", False),
    "archimedes_heureka": (2, "archimedes_handtuch", ("idle", 0), 0, 84, 0, "stand", False),
    "beamter_gaehnen": (3, "beamter_1", ("idle", 0), 0, 3, 0, "stand", False),
    "werbepause_sprung": (4, "dr_werbepause", ("idle", 0), 0, 0, 0, "stand", False),
    "werbepause_rennen": (5, "dr_werbepause", ("idle", 0), 0, 0, 0, "stand", False),
    "werbepause_ausrutschen": (6, "dr_werbepause", ("idle", 0), 0, 0, 0, "stand", False),
    "gepard_rennen": (7, "gepard", ("rennen", 0), 4, 0, 0, "stand", False),
    "gepard_hinlegen": (8, "gepard", ("idle", 0), 0, 0, 0, "stand", False),
    "goblin_pickel": (9, "goblin_1", ("pickel", 1), 0, 16, 28, "stand", False),
    "hausmeister_wischen": (10, "hausmeister", ("idle", 0), 0, 0, 64, "stand", False),
    "hofkater_abziehen": (11, "hofkater", ("idle", 0), 0, 10, 16, "stand", False),
}

# Lage an den Füßen statt an der ganzen Figur ausrichten
FUESSE = {"archimedes_kratzen"}
# Fester Maßstab, wo die Bezugszelle eine andere Pose zeigt und die Deckung nicht trägt (Gepard: 0,39 gibt Länge und
# Höhe des alten Laufs, rund 150 × 68 px)
MASSTAB = {"gepard_rennen": 0.39}
# Zusatzfarben, die der Stand nicht hat; Teile in diesen Farben werden mitgenommen (Bananenschale)
# Zusatzfarben: Bananengelb und Augenweiß (die großen Schreck-Augen beim Sturz wurden sonst hautfarben)
ZUSATZ = {"werbepause_ausrutschen": ((246, 214, 72), (222, 178, 40), (168, 124, 30), (92, 70, 30), (250, 250, 246))}


def _show(p):
    return subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:{p}"], capture_output=True, check=True).stdout


def basis_bogen(fid):
    return np.asarray(Image.open(io.BytesIO(_show(f"game/grafik/figuren/{fid}.png"))).convert("RGBA"))


def basis_palette(fid):
    """Farben des ganzen Figurenbogens (wie gemini_einpassen.figur_palette, aber aus BASIS)."""
    im = basis_bogen(fid)
    f, n = np.unique(im[im[..., 3] > 0][:, :3], axis=0, return_counts=True)
    return f[n >= 12]


def basis_zelle(fid, an, i):
    d = json.loads(_show(f"game/daten/figuren/{fid}.json"))
    w, h = d["bild"]
    im = basis_bogen(fid)
    sp = d.get("spalten", im.shape[1] // w)
    k = d["animationen"][an]["von"] + i
    return im[(k // sp) * h:(k // sp + 1) * h, (k % sp) * w:(k % sp + 1) * w].copy()


def erweitert(ref, oben, seite):
    h, w = ref.shape[:2]
    r = np.zeros((h + oben, w + 2 * seite, 4), np.uint8)
    r[oben:, seite:seite + w] = ref
    return r


def maske(rgb, gelb=False):
    """Figur ohne Magenta-Saum (Kanten mit Magenta-Anteil fallen weg), nur das größte
    zusammenhängende Teil (Gegenstände in der Hand hängen an der Figur)."""
    f = rgb.astype(int)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    bg = ((r > 150) & (b > 150) & (g < 120) & (np.abs(r - b) < 90)) | (np.minimum(r, b) - g > 50)
    m = ~bg   # ohne Öffnen: dünne Teile (Zirkelbeine, Stiele) bleiben
    lab, n = ndimage.label(ndimage.binary_dilation(m, iterations=2))
    if n > 1:
        g = ndimage.sum(m, lab, range(1, n + 1))
        behalten = lab == 1 + int(np.argmax(g))
        if gelb:
            # Bananenschale (eigenes Teil neben der Figur) mitnehmen
            gelbe = m & (f[..., 0] > 190) & (f[..., 1] > 150) & (f[..., 2] < 110)
            for k in np.unique(lab[gelbe]):
                if k and (gelbe & (lab == k)).sum() > 0.3 * (m & (lab == k)).sum():
                    behalten |= lab == k
        m &= behalten
    return m


TUSCHE = 25   # Schwelle für Tuschelinien (0 = aus)
SCHAERFE = 90  # Unschärfemaske nur auf der Helligkeit (Prozent, 0 = aus): holt Strähnen und Schraffur aus dem weichen GIF
TUSCHE_LUM = 130  # nur Linien dunkler als das
LINIE = 0  # 0 = Linien in der dunkelsten Farbe, sonst Linie = Untergrund mal LINIE (auf die Palette)
# Eigene Werte (TUSCHE, TUSCHE_LUM, SCHAERFE, LINIE): Archimedes wie im Stand mit braunen/blaugrauen statt
# schwarzer Linien (Sebastian 20.12.: „viel zu viel Schwarz“), Heureka als kleine, weiche Figur mit mehr Schärfe
STRUKTUR = {"archimedes_kratzen": (25, 130, 90, 0.55), "archimedes_heureka": (18, 160, 140, 0.55)}
GLAETTEN = 0  # Runden figur.glaetten (das Glätten nahm Haarsträhnen und Schraffur weg)


def schaerfen(rgb):
    """Helligkeit nachschärfen, Farbton lassen (eine Unschärfemaske auf allen Kanälen gab grüne Säume)."""
    if not SCHAERFE:
        return rgb
    f = rgb.astype(np.float32)
    lum = f.mean(-1)
    scharf = np.asarray(Image.fromarray(np.clip(lum, 0, 255).astype(np.uint8)).filter(
        ImageFilter.UnsharpMask(radius=2, percent=SCHAERFE, threshold=2)), np.float32)
    return np.clip(f + (scharf - lum)[..., None], 0, 255).astype(np.uint8)


def tusche(rgb, m, rahmen, form):
    """Dunkle Zeichenlinien des GIFs (Haarsträhnen, Augen, Mund, Falten) als Maske in Zielgröße: Pixel, die deutlich
    dunkler sind als ihre Umgebung (Black-Hat), werden beim Verkleinern sonst von der Flächenfarbe geschluckt; so
    bekommt die Figur ihre Struktur zurück wie im gezeichneten Stand."""
    x0, y0, x1, y1 = rahmen
    lum = rgb[y0:y1, x0:x1].astype(np.float32).mean(-1)
    bh = ndimage.grey_closing(lum, size=(5, 5)) - lum
    lin = ((bh > TUSCHE) & (lum < TUSCHE_LUM) & m[y0:y1, x0:x1]).astype(np.uint8) * 255
    anteil = np.asarray(Image.fromarray(lin).resize((form[1], form[0]), Image.BOX)) / 255.0
    return anteil >= 0.3


def einpassen(roh, ref, bezug_bild, farben, fuesse=False, masstab=None, gelb=False):
    """Wie gif_einpassen.umrechnen. farben: Zahl = eigene Palette aus den GIF-Bildern (Median-Cut), sonst ein
    Farbfeld (z. B. die Palette des Figurenbogens)."""
    ms = [maske(f, gelb) for f in roh]
    ys, xs = np.nonzero(np.any(ms, 0))
    rahmen = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    ref_a = ref[..., 3] > 0
    ry = np.nonzero(ref_a.any(1))[0]
    y0 = np.nonzero(ms[bezug_bild].any(1))[0]
    s0 = (ry.max() - ry.min() + 1) / (y0.max() - y0.min() + 1)
    best = None
    for s in ([masstab] if masstab else s0 * np.linspace(0.94, 1.06, 13)):
        _, m = ge.verkleinern(roh[bezug_bild], ms[bezug_bild], rahmen, s)
        iou, dy, dx = ge._iou_lage(m, ref_a)
        if best is None or iou > best[0]:
            best = (iou, s, dy, dx)
    iou, s, dy, dx = best
    if fuesse:
        # Lage nur an den Füßen ausrichten (unterstes Fünftel), damit die Figur beim Wechsel aus dem Stand nicht
        # seitlich springt, wenn Gemini den Oberkörper aufrechter zeichnet
        _, m = ge.verkleinern(roh[bezug_bild], ms[bezug_bild], rahmen, s)
        gew = np.zeros(ref_a.shape, bool)
        gew[int(ry.max() - (ry.max() - ry.min()) * 0.2):] = True
        a = m.copy()
        a[:int(m.shape[0] * 0.8)] = False
        _, dy2, dx = ge._iou_lage(a, ref_a, gew)
    klein = [ge.verkleinern(schaerfen(f), m0, rahmen, s) for f, m0 in zip(roh, ms)]
    linien = [tusche(f, m0, rahmen, k[1].shape) for f, m0, k in zip(roh, ms, klein)] if TUSCHE else None
    # Fußlinie: das Bezugsbild steht auf derselben Zeile wie der Stand
    dy = int(ry.max()) - int(np.nonzero(klein[bezug_bild][1].any(1))[0].max())
    if isinstance(farben, int):
        px = np.concatenate([np.clip(f, 0, 255).astype(np.uint8)[m] for f, m in klein])
        q = Image.fromarray(px[None]).quantize(farben, method=Image.Quantize.MEDIANCUT)
        pal = np.asarray(q.getpalette()[:3 * farben], np.uint8).reshape(-1, 3)
    else:
        pal = np.asarray(farben)
    hell = pal.astype(int).sum(1)
    dunkel = pal[int(np.argmin(hell))]
    h, w = ref.shape[:2]
    # Was über die Zelle hinausragt (Hinweis, um oben/seitlich im Auftrag zu erweitern)
    oben = max(0, max(-(dy + int(np.nonzero(m.any(1))[0].min())) for _, m in klein))
    links = max(0, max(-(dx + int(np.nonzero(m.any(0))[0].min())) for _, m in klein))
    rechts = max(0, max(dx + int(np.nonzero(m.any(0))[0].max()) + 1 - w for _, m in klein))
    unten = max(0, max(dy + int(np.nonzero(m.any(1))[0].max()) + 1 - h for _, m in klein))
    if oben or links or rechts or unten:
        print(f"ragt hinaus: oben {oben}, links {links}, rechts {rechts}, unten {unten}", end="; ")
    aus = []
    for farb, m in klein:
        # kein Bild sinkt unter die Fußlinie des Stands (liegende Figur bei Gemini oft tiefer gezeichnet)
        dyb = min(dy, int(ry.max()) - int(np.nonzero(m.any(1))[0].max()))
        k = np.zeros((*m.shape, 4), np.uint8)
        k[..., :3] = figur.auf_palette(np.clip(farb, 0, 255), pal)
        k[..., 3] = m * 255
        if GLAETTEN:
            k = figur.glaetten(k, GLAETTEN)
        if linien is not None:
            # Linien auf hellen, kaum farbigen Flächen (weißes Haar, Tunika) als Strähne/Falte in einem mittleren
            # Ton wie im Stand, sonst in der dunkelsten Farbe (schwarze Linien gaben weißem Haar Krümel statt Struktur)
            lin = linien[len(aus)] & (k[..., 3] > 0)
            rgb = k[..., :3].astype(int)
            hell = lin & (rgb.sum(-1) > 600) & (rgb.max(-1) - rgb.min(-1) < 50)
            if hell.any():
                k[hell, :3] = figur.auf_palette(np.clip(rgb[hell] * 0.68, 0, 255)[None], pal)[0]
            rest = lin & ~hell
            if LINIE and rest.any():
                k[rest, :3] = figur.auf_palette(np.clip(rgb[rest] * LINIE, 0, 255)[None], pal)[0]
            else:
                k[rest, :3] = dunkel
        z = np.zeros_like(ref)
        for yy in range(k.shape[0]):
            y = yy + dyb
            x0, x1 = max(0, dx), min(w, dx + k.shape[1])
            if 0 <= y < h and x0 < x1:
                z[y, x0:x1] = k[yy, x0 - dx:x1 - dx]
        aus.append(z)
    print(f"Maßstab {s:.4f}, IoU {iou:.3f}, Lage {dy},{dx}")
    return aus


def main():
    ordner = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/mnt/project-files/gif-einbau-1-2026-12-20/gifs")
    nur = sys.argv[2:] or list(AUFTRAEGE)
    ge.ZIEL.mkdir(parents=True, exist_ok=True)
    for name in nur:
        nr, fid, bezug, bb, oben, seite, farben, spiegeln = AUFTRAEGE[name]
        roh = [np.ascontiguousarray(f[:, ::-1]) if spiegeln else f for f in gif.bilder(ordner / f"{nr:02d}.gif")]
        ref = erweitert(basis_zelle(fid, *bezug), oben, seite)
        print(name, end=": ")
        global TUSCHE, TUSCHE_LUM, SCHAERFE, LINIE
        TUSCHE, TUSCHE_LUM, SCHAERFE, LINIE = STRUKTUR.get(name, (25, 130, 90, 0))
        pal = basis_palette(fid) if farben == "stand" else farben
        if name in ZUSATZ:
            pal = np.concatenate([pal, np.asarray(ZUSATZ[name], pal.dtype)])
        z = einpassen(roh, ref, bb, pal, name in FUESSE,
                      MASSTAB.get(name), name in ZUSATZ)
        Image.fromarray(np.concatenate(z, 1)).save(ge.ZIEL / f"g1_{name}.png")


if __name__ == "__main__":
    main()
