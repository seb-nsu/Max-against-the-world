"""R5-W1-09: Bierkrug aufs Tavernenschild und Ring auf den Aufsteller des Ringladens im Dorfplatz.

Gemini hat das Bild mit anderem Ausschnitt zurückgegeben; deshalb nur die beiden Bildzeichen aus dem Original
(w1_dorfplatz_schilder.png) ausschneiden (helle und gelbe Flächen samt ihrer Kontur), auf die Schildgröße im Spiel
verkleinern, auf die Farben des Hintergrunds bringen und in die leeren Schilder von w1_bg_dorfplatz_v03.png setzen.

Aufruf: python3 tools/nacharbeit/dorfplatz_schilder.py <w1_dorfplatz_schilder.png> [ziel.png]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

WURZEL = Path(__file__).resolve().parents[2]
HG = WURZEL / "game/grafik/hintergruende/w1_bg_dorfplatz_v03.png"
# Zeichen: Ausschnitt im Original (x0, y0, x1, y1) → Mitte und Höhe im Spielbild
ZEICHEN = {
    "bierkrug": ((680, 160, 820, 330), (305, 63), 30, True),    # mit Holz drumherum (Henkel)
    "ring": ((1030, 780, 1130, 910), (435, 232), 22, False),
}


def maske(a):
    r, g, b = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int)
    gelb = (r > 170) & (g > 120) & (b < 120) & (r - b > 80)
    hell = (r > 200) & (g > 190) & (b > 160)
    m = ndimage.binary_fill_holes(ndimage.binary_closing(gelb | hell, iterations=3))
    m = ndimage.binary_opening(m, iterations=2)
    lab, n = ndimage.label(m)
    if n > 1:   # größtes Stück (Krug mit Schaum, Ring)
        groesse = ndimage.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(groesse)))
    m = ndimage.binary_fill_holes(m)
    return ndimage.binary_dilation(m, iterations=6)   # dunkle Kontur mitnehmen


def main():
    quelle = np.asarray(Image.open(sys.argv[1]).convert("RGB"))
    ziel = Path(sys.argv[2]) if len(sys.argv) > 2 else HG
    hg = np.asarray(Image.open(HG).convert("RGB")).copy()
    pal = np.unique(hg.reshape(-1, 3), axis=0).astype(int)
    for name, ((x0, y0, x1, y1), (mx, my), h, rechteck) in ZEICHEN.items():
        a = quelle[y0:y1, x0:x1]
        m = maske(a)
        ys, xs = np.nonzero(m)
        if rechteck:   # Henkel und Glas sind holzfarben: Rechteck um das Zeichen, etwas breiter für den Henkel
            xs = np.array([max(0, xs.min() - 6), min(a.shape[1] - 1, xs.max() + 30)])
            m = np.ones_like(m)
        a, m = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        w = max(1, round(a.shape[1] * h / a.shape[0]))
        klein = np.asarray(Image.fromarray(a).resize((w, h), Image.LANCZOS)).astype(int)
        mk = np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize((w, h), Image.BOX)) > 140
        eigen = Image.fromarray(klein.astype(np.uint8)).quantize(6).convert("RGB").getcolors(64)
        p2 = np.concatenate([pal, np.array([c for _, c in eigen]).astype(int)])   # Gelb und Weiß hat der Platz kaum
        nah = p2[((klein[..., None, :] - p2[None, None]) ** 2).sum(-1).argmin(-1)]
        ox, oy = mx - w // 2, my - h // 2
        bereich = hg[oy:oy + h, ox:ox + w]
        bereich[mk] = nah[mk]
        print(name, "eingesetzt", w, "x", h, "bei", ox, oy)
    Image.fromarray(hg).save(ziel)


if __name__ == "__main__":
    main()
