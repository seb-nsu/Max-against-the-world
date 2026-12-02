"""Max' Einzelposen für die Fabrik (Rückspulen-Einzelbilder, R10c) aus dem Posenbogen W4-P03.

Liest den Streifen von bew_w4.py (posen_quellen.txt, Zeile „max q03“), schneidet jede Pose auf ihren Umriss zu und legt
sie als game/grafik/figuren/max_posen/fabrik_<n>.png ab (Fußpunkt unten Mitte, wie die übrigen Max-Posen, die
CQFigur.pose_zeigen zeigt). In Pose 2 hängt Max kopfüber: dort liegt das Haar unten, deshalb färbt das Skript die
dunklen Haarflächen im unteren Viertel wie --haar im oberen.

Aufruf: python3 tools/grafik_w4/max_posen_w4.py <arbeitsordner>
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
ZIEL = WURZEL / "game" / "grafik" / "figuren" / "max_posen"
HAAR_VON, HAAR_NACH = (0x18, 0x14, 0x25), (0x73, 0x3e, 0x39)


def main():
    arbeit = Path(sys.argv[1])
    a = np.asarray(Image.open(arbeit / "max" / "bewegungen" / "max_q03.png").convert("RGBA")).copy()
    w = a.shape[1] // 5
    for n in range(1, 5):
        p = a[:, n * w:(n + 1) * w].copy()
        ys, xs = np.nonzero(p[..., 3] > 0)
        p = p[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        if n == 2:
            h = p.shape[0]
            unten = p[int(h * 0.75):]
            m = (unten[..., :3] == HAAR_VON).all(-1) & (unten[..., 3] > 0)
            # nur Flächen, keine Linien: Pixel mit mindestens drei gleichen Nachbarn
            pm = np.pad(m, 1)
            nachbarn = pm[:-2, 1:-1].astype(int) + pm[2:, 1:-1] + pm[1:-1, :-2] + pm[1:-1, 2:]
            unten[m & (nachbarn >= 3), :3] = HAAR_NACH
        ZIEL.mkdir(parents=True, exist_ok=True)
        Image.fromarray(p).save(ZIEL / f"fabrik_{n}.png")
        print(ZIEL / f"fabrik_{n}.png", p.shape[1], "x", p.shape[0])


if __name__ == "__main__":
    main()
