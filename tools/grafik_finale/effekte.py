"""Finale-Effekte aus den Gemini-Bögen (PF-G05, PF-B16 bis PF-B19) als Bildfolgen für game/grafik/ambiente/.

Die Bögen liegen als eine Reihe gleich breiter Bilder auf Magenta. Je Bild: Magenta weich freistellen (Abstand zur
Hintergrundfarbe, Lichtschlieren behalten ihren Rand als Halbtransparenz), auf die Zielgröße verkleinern, Farben
auf 6 Stufen je Kanal runden. B19 (Zündkapsel glimmt) und B20 (Kerzen) sind im Bogen mit Holzbrett bzw. zu groß
für die Stelle im Raum: das Glimmen wird hier als weicher Lichtfleck gerechnet, die Kerzen setzt
tools/layout/prolog.yaml als finale_kerzen (Flammen von Hand, je ein bis zwei Pixel).

Aufruf: python3 tools/grafik_finale/effekte.py [<ordner mit den PF-Bögen>] (ohne Ordner nur die gerechneten Teile)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
ZIEL = WURZEL / "game" / "grafik" / "ambiente"

# Quelle, Ziel, Bilder im Bogen, Zielgröße je Bild, nur runde Mitte (Ofenfenster)
BOEGEN = [
    ("PF-G05_einsaug_effekt.png", "finale_einsaugen", 8, 96, False),
    ("PF-B16_aus_dem_bildschirm.png", "finale_aus_dem_bildschirm", 6, 96, False),
    ("PF-B17_ofenfenster_zappt.png", "finale_ofenfenster", 3, 26, True),
    ("PF-B18_kuchenduft.png", "finale_kuchenduft", 6, 40, False),
]


def freistellen(a):
    rgb = a.astype(float)
    rand = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(rand, 0)
    d = np.sqrt(((rgb - bg) ** 2).sum(-1))
    alpha = np.clip((d - 40) / 80, 0, 1)
    return rgb, alpha


def bild(stueck, groesse, rund):
    rgb, al = freistellen(stueck)
    h, w = al.shape
    s = min(h, w)
    y0, x0 = (h - s) // 2, (w - s) // 2
    rgb, al = rgb[y0:y0 + s, x0:x0 + s], al[y0:y0 + s, x0:x0 + s]
    if rund:   # Ofenfenster: nur den Kreis im Fenster (Rahmen malt der Raum)
        ys, xs = np.nonzero(al > 0.5)
        cy, cx = (ys.min() + ys.max()) / 2, (xs.min() + xs.max()) / 2
        r = min(ys.max() - ys.min(), xs.max() - xs.min()) / 2 * 0.72
        yy, xx = np.mgrid[0:s, 0:s]
        al = np.where((yy - cy) ** 2 + (xx - cx) ** 2 <= r * r, 1.0, 0.0)
        y0, x0 = int(cy - r), int(cx - r)
        n = int(2 * r)
        rgb, al = rgb[y0:y0 + n, x0:x0 + n], al[y0:y0 + n, x0:x0 + n]
    else:      # runde Wirbel: zum Rand hin weich ausblenden (die Blitzbilder füllen sonst das ganze Quadrat)
        n = al.shape[0]
        yy, xx = np.mgrid[0:n, 0:n]
        r = np.sqrt((yy - (n - 1) / 2) ** 2 + (xx - (n - 1) / 2) ** 2) / (n / 2)
        al = al * np.clip((1.0 - r) / 0.55, 0, 1) ** 1.5
    im = Image.fromarray(np.dstack([rgb, al * 255]).astype(np.uint8), "RGBA")
    im = im.resize((groesse, groesse), Image.LANCZOS)
    a = np.asarray(im).astype(float)
    a[..., :3] = np.round(a[..., :3] / 51) * 51
    a[..., 3] = np.where(a[..., 3] < 24, 0, a[..., 3])
    return a.astype(np.uint8)


def glimmen():
    """B19: weicher oranger Lichtfleck 32×12, pulsiert in 4 Bildern."""
    w, h = 32, 12
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - (w - 1) / 2) / (w / 2)) ** 2 + ((yy - (h - 1) / 2) / (h / 2)) ** 2)
    bilder = []
    for stark in (0.35, 0.55, 0.7, 0.5):
        al = np.clip(1 - d, 0, 1) ** 1.6 * stark * 255
        rgb = np.zeros((h, w, 3)); rgb[...] = (255, 150, 60)
        bilder.append(np.dstack([rgb, al]).astype(np.uint8))
    return np.concatenate(bilder, 1)


def lukenlampe():
    """G11: die rote Lampe am Lukenriegel blinkt, solange der Riegel zu ist. Bild 0 leer (gemalte Lampe leuchtet),
    Bild 1 der Ausschnitt aus dem Finale-Hintergrund, zur Lampe hin abgedunkelt und entsättigt (Lampe aus)."""
    hg = np.asarray(Image.open(WURZEL / "game" / "grafik" / "hintergruende" / "w0_bg_dachboden_finale_v01.png")
                    .convert("RGB")).astype(float)
    x0, y0, w, h = LAMPE
    aus = hg[y0:y0 + h, x0:x0 + w]
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - (LAMPE_MITTE[0] - x0)) / LAMPE_R[0]) ** 2 + ((yy - (LAMPE_MITTE[1] - y0)) / LAMPE_R[1]) ** 2)
    g = np.where((d <= 1.0) & (yy + y0 <= LAMPE_UNTEN), 1.0, 0.0)     # nur das Glas, der Schein am Boden bleibt
    grau = aus.mean(-1, keepdims=True)
    neu = aus * (1 - 0.5 * g[..., None])
    neu = neu + (grau * (1 - 0.5 * g[..., None]) - neu) * (0.6 * g[..., None])
    al = np.where(g > 0, 255, 0)
    leer = np.zeros((h, w, 4), np.uint8)
    return np.concatenate([leer, np.dstack([np.clip(neu, 0, 255), al]).astype(np.uint8)], 1)


LAMPE = (496, 268, 22, 22)        # Ausschnitt um das Lampenglas (x, y, w, h)
LAMPE_MITTE = (507.5, 280.5)
LAMPE_R = (7.0, 8.5)
LAMPE_UNTEN = 287


def dampf():
    """PF-B09: nur die Dampfwolken aus effekt_maschine (die Lämpchen-Reihe unten passt nicht zu den gemalten
    Lampen der Maschine). Steigt aus dem Schlot links neben der Schüssel."""
    a = np.asarray(Image.open(ZIEL / "effekt_maschine.png").convert("RGBA"))[:DAMPF_HOEHE].copy()
    for von, nach in DAMPF_FARBEN.items():   # kaltes Blauweiß auf das warme Grau des gemalten Rauchs
        m = (a[..., :3] == von).all(-1) & (a[..., 3] > 0)
        a[m, :3] = nach
    a[..., 3] = np.where(a[..., 3] > 0, 200, 0)   # etwas durchscheinend, der gemalte Rauch bleibt sichtbar
    return a


DAMPF_HOEHE = 62   # ab Zeile 62 die Lämpchen-Reihen
DAMPF_FARBEN = {(255, 255, 255): (196, 182, 160), (192, 203, 220): (171, 156, 135),
                (139, 155, 180): (140, 122, 108), (90, 105, 136): (111, 92, 88)}


def main():
    Image.fromarray(dampf(), "RGBA").save(ZIEL / "finale_dampf.png")
    print("finale_dampf 4 Bilder")
    Image.fromarray(lukenlampe(), "RGBA").save(ZIEL / "finale_lukenlampe.png")
    print("finale_lukenlampe 2 Bilder", LAMPE[2], "x", LAMPE[3])
    if len(sys.argv) < 2:
        return
    quelle = Path(sys.argv[1])
    for datei, ziel, n, groesse, rund in BOEGEN:
        a = np.asarray(Image.open(quelle / datei).convert("RGB"))
        b = a.shape[1] // n
        streifen = np.concatenate([bild(a[:, i * b:(i + 1) * b], groesse, rund) for i in range(n)], 1)
        Image.fromarray(streifen, "RGBA").save(ZIEL / f"{ziel}.png")
        print(ziel, n, "Bilder", groesse)
    Image.fromarray(glimmen(), "RGBA").save(ZIEL / "finale_glimmen.png")
    print("finale_glimmen 4 Bilder 32x12")


if __name__ == "__main__":
    main()
