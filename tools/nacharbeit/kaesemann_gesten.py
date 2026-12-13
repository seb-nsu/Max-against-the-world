"""Käsemann-Gesten nacharbeiten (Prüffunde 1291, 1292): die Umhang-Schleife vor der Brust gab es nur in den
Aktionsbildern, nicht im Stand und beim Reden. Sie ist in heldenpose 1, erklaeren 1 und 2, werfen 1 und
maske_ab 1 weg (Kragenenden treffen sich am Hals, darunter Hoodie mit Kordeln). In maske_ab 1 hält die vordere
Hand die hochgeschobene Maske. maske_ab 2 behält den Knoten, dort greifen beide Hände zum Lösen.

Gemini (nano-banana-2.1, Freigabe grafik-animation-gemini) hat die Bilder nachgemalt; übernommen ist nur der
geänderte Ausschnitt in den Farben des Blatts. Die fertigen Zellen liegen in quellen/kaesemann_gesten/<geste>_<bild>.png.

kaesemann.py übernimmt die eigenen Gesten aus dem alten Blatt, die Zellen bleiben also bei einem Neubau stehen.
Nach gesten_w4.py max_kaesemann dieses Skript erneut laufen lassen.

Sebastian 13.12.: maske_ab bekommt Zwischenbilder (Gemini aus maske_ab 1): 1a Hand an der Maske, die noch auf
den Augen sitzt, 1b Maske in der gesenkten Hand vor der Brust. Reihenfolge der Zellen in ORDNUNG; die Geste
zieht dafür ans Blattende (fünf statt drei Zellen).

Aufruf: python3 tools/nacharbeit/kaesemann_gesten.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
QUELLE = R / "tools/nacharbeit/quellen/kaesemann_gesten"
# Zellen einer Geste in Abspielreihenfolge: Ziffer = altes Bild im Blatt bzw. gleichnamige Quelle, sonst nur Quelle
ORDNUNG = {"maske_ab": ["0", "1a", "1", "1b", "2"]}
FOLGE = {"maske_ab": [0, 0, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3] + [4] * 10}


def main():
    jp, pp = R / "game/daten/figuren/max_kaesemann.json", R / "game/grafik/figuren/max_kaesemann.png"
    d = json.loads(jp.read_text(encoding="utf-8"))
    w, h = d["bild"]
    sp = int(d.get("spalten", 0)) or 10 ** 6
    im = np.asarray(Image.open(pp).convert("RGBA")).copy()
    alt = im.copy()
    alt_d = json.dumps(d)

    def zelle(k):
        r, c = divmod(k, sp)
        return im[r * h:(r + 1) * h, c * w:(c + 1) * w]

    for an, namen in ORDNUNG.items():
        a = d["animationen"][an]
        if a["bilder"] == len(namen):
            continue
        frei = max(int(v["von"]) + int(v["bilder"]) for v in d["animationen"].values())
        zeilen = (frei + len(namen) + sp - 1) // sp
        if zeilen * h > im.shape[0]:
            im = np.concatenate([im, np.zeros((zeilen * h - im.shape[0], im.shape[1], 4), np.uint8)])
        for j, n in enumerate(namen):
            if n.isdigit():
                zelle(frei + j)[:] = zelle(int(a["von"]) + int(n))
        a["von"], a["bilder"], a["folge"] = frei, len(namen), FOLGE[an]
    for datei in sorted(QUELLE.glob("*.png")):
        an, i = datei.stem.rsplit("_", 1)
        j = ORDNUNG[an].index(i) if an in ORDNUNG else int(i)
        zelle(int(d["animationen"][an]["von"]) + j)[:] = np.asarray(Image.open(datei).convert("RGBA"))
    if im.shape != alt.shape or not np.array_equal(im, alt):
        Image.fromarray(im).save(pp, optimize=True)
    if json.dumps(d) != alt_d:
        jp.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("kaesemann_gesten", len(list(QUELLE.glob("*.png"))), "Zellen")


if __name__ == "__main__":
    main()
