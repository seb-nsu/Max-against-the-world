"""Käsemann-Gesten nacharbeiten (Prüffunde 1291, 1292): die Umhang-Schleife vor der Brust gab es nur in den
Aktionsbildern, nicht im Stand und beim Reden. Sie ist in heldenpose 1, erklaeren 1 und 2, werfen 1 und
maske_ab 1 weg (Kragenenden treffen sich am Hals, darunter Hoodie mit Kordeln). In maske_ab 1 hält die vordere
Hand die hochgeschobene Maske. maske_ab 2 behält den Knoten, dort greifen beide Hände zum Lösen.

Gemini (nano-banana-2.1, Freigabe grafik-animation-gemini) hat die Bilder nachgemalt; übernommen ist nur der
geänderte Ausschnitt in den Farben des Blatts. Die fertigen Zellen liegen in quellen/kaesemann_gesten/<geste>_<bild>.png.

kaesemann.py übernimmt die eigenen Gesten aus dem alten Blatt, die Zellen bleiben also bei einem Neubau stehen.
Nach gesten_w4.py max_kaesemann dieses Skript erneut laufen lassen.

Aufruf: python3 tools/nacharbeit/kaesemann_gesten.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
QUELLE = R / "tools/nacharbeit/quellen/kaesemann_gesten"


def main():
    jp, pp = R / "game/daten/figuren/max_kaesemann.json", R / "game/grafik/figuren/max_kaesemann.png"
    d = json.loads(jp.read_text(encoding="utf-8"))
    w, h = d["bild"]
    sp = int(d.get("spalten", 0)) or 10 ** 6
    im = np.asarray(Image.open(pp).convert("RGBA")).copy()
    alt = im.copy()
    for datei in sorted(QUELLE.glob("*.png")):
        an, i = datei.stem.rsplit("_", 1)
        r, c = divmod(int(d["animationen"][an]["von"]) + int(i), sp)
        im[r * h:(r + 1) * h, c * w:(c + 1) * w] = np.asarray(Image.open(datei).convert("RGBA"))
    if not np.array_equal(im, alt):
        Image.fromarray(im).save(pp, optimize=True)
    print("kaesemann_gesten", len(list(QUELLE.glob("*.png"))), "Zellen")


if __name__ == "__main__":
    main()
