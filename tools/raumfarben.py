"""Zustandsbilder auf die Farben ihres Grundbilds rechnen (Codex-Tiefenreview 05.12.2026, E6).

Ein Raum hat 32 eigene Farben, Räume mit kleinen kräftigen Farben 40 (lessons-learned, Hintergründe); von Hand
nachgemalte Grundbilder haben teils etwas mehr, etwa für einen weichen Lichtschein, und bleiben so. Zustandsbilder
mit eingesetzten Stellen (aufgeräumt, Tür zu, Schnee, Kaffee) brachten dagegen mit dem eingesetzten Teil eigene,
oft weich ausgeblendete Töne mit, bis 1.163 Farben. Die Taverne hatte durch Umrisse in Raumfarbe 649.

Ablauf:
- Zustandsbild (GRUND): alle Farben des Grundbilds bleiben, für die übrigen Pixel sucht k-Means in OKLab (wie
  tools/pixelieren.py) höchstens NEU weitere Farben; jedes dieser Pixel nimmt die nächste Farbe.
- Bild ohne Grundbild (EIGEN): die häufigsten 32 Farben bleiben, der Rest wird auf höchstens 40 Farben gerechnet.
Grundbilder bleiben unverändert. Ein zweiter Lauf ändert nichts.

Aufruf:  python3 tools/raumfarben.py            umrechnen
         python3 tools/raumfarben.py --pruefen  nur melden, welche Bilder noch zu viele Farben haben
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pixelieren import GEWICHT, oklab, palette_finden  # noqa: E402

R = Path(__file__).resolve().parents[1]
ORDNER = R / "game/grafik/hintergruende"
GRENZE = 40
FEST_EIGEN = 32
NEU = 8
EIGEN = {"w1_bg_taverne_v01.png"}
# Zustandsbild → Grundbild, dessen Farben es übernimmt
GRUND = {
    "w1_bg_abstellkammern_aufgeraeumt_v01.png": "w1_bg_abstellkammern_v01.png",
    "w1_bg_turmkeller_zu_v01.png": "w1_bg_turmkeller_v01.png",
    "w3_bg_widerstandsbasis_kaffee_v02.png": "w3_bg_widerstandsbasis_v02.png",
    "w3_bg_widerstandsbasis_schnee_v02.png": "w3_bg_widerstandsbasis_v02.png",
    "w3_bg_widerstandsbasis_schnee_kaffee_v02.png": "w3_bg_widerstandsbasis_v02.png",
}


def farben(a):
    px = a[a[..., 3] > 0][:, :3]
    f, n = np.unique(px, axis=0, return_counts=True)
    return f[np.argsort(-n)]


def grenze(name):
    """Höchstzahl der Farben für dieses Bild, oder None, wenn das Bild nicht dazugehört."""
    if name in GRUND:
        return len(farben(np.asarray(Image.open(ORDNER / GRUND[name]).convert("RGBA")))) + NEU
    return GRENZE if name in EIGEN else None


def umrechnen(pfad):
    a = np.asarray(Image.open(pfad).convert("RGBA")).copy()
    alle = farben(a)
    g = grenze(pfad.name)
    if g is None or len(alle) <= g:
        return None
    if pfad.name in GRUND:
        fest = farben(np.asarray(Image.open(ORDNER / GRUND[pfad.name]).convert("RGBA")))
    else:
        fest = alle[:FEST_EIGEN]
    sicht = a[..., 3] > 0
    rgb = a[..., :3]
    code = lambda c: (c[..., 0].astype(np.int64) << 16) | (c[..., 1].astype(np.int64) << 8) | c[..., 2]  # noqa: E731
    frei = sicht & ~np.isin(code(rgb), code(fest))
    rest = rgb[frei].astype(np.float32)
    n_neu = min(g - len(fest), len(np.unique(rest, axis=0)))
    neu = palette_finden(rest, n_neu)[0] if n_neu > 0 else np.zeros((0, 3), np.uint8)
    pal = np.concatenate([fest, neu]).astype(np.uint8)
    ziel = oklab(pal.astype(np.float32)) * GEWICHT
    lab = oklab(rest) * GEWICHT
    z = np.concatenate([((lab[i:i + 50000, None, :] - ziel[None]) ** 2).sum(-1).argmin(1)
                        for i in range(0, len(lab), 50000)])
    rgb[frei] = pal[z]
    Image.fromarray(a).save(pfad)
    return len(alle), len(farben(a))


def main():
    bilder = [ORDNER / n for n in sorted(set(GRUND) | EIGEN) if (ORDNER / n).exists()]
    if "--pruefen" in sys.argv:
        zu_viel = [(p.name, len(farben(np.asarray(Image.open(p).convert("RGBA")))), grenze(p.name)) for p in bilder]
        zu_viel = [(n, k, g) for n, k, g in zu_viel if k > g]
        for n, k, g in zu_viel:
            print(f"{n}: {k} Farben (höchstens {g}; python3 tools/raumfarben.py)")
        sys.exit(1 if zu_viel else 0)
    for p in bilder:
        r = umrechnen(p)
        if r:
            print(f"{p.name}: {r[0]} → {r[1]} Farben")


if __name__ == "__main__":
    main()
