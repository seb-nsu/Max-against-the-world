"""Max' Einzelposen für die Fabrik (Rückspulen-Einzelbilder, R10c) aus dem Posenbogen W4-P03.

Liest den Streifen von bew_w4.py (posen_quellen.txt, Zeile „max q03“), schneidet jede Pose auf ihren Umriss zu und legt
sie als game/grafik/figuren/max_posen/fabrik_<n>.png ab (Fußpunkt unten Mitte, wie die übrigen Max-Posen, die
CQFigur.pose_zeigen zeigt). In Pose 2 hängt Max kopfüber: dort liegt das Haar unten, deshalb färbt das Skript die
dunklen Haarflächen im unteren Viertel wie --haar im oberen.
Die Schuhe malt Gemini braun (wie das Haar), im Stand sind sie rot: Haarbraun unterhalb von 35 % der Höhe
(Pose 2: oberhalb) wird Schuhrot. Pose 4 (Käse) kommt aus dem Streifen q03g mit 64 Farben, sonst fehlt das Gelb. Pose 4 hat den Rand des Käsebottichs als dünne gerade Linie: lange, einen Pixel breite Linien weg.

Aufruf: python3 tools/grafik_w4/max_posen_w4.py <arbeitsordner>
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
ZIEL = WURZEL / "game" / "grafik" / "figuren" / "max_posen"
HAAR_VON, HAAR_NACH = (0x18, 0x14, 0x25), (0x73, 0x3e, 0x39)
SCHUH = (0xe4, 0x3b, 0x44)


def duenne_linien(p, laenge=12):
    """Gerade, einen Pixel breite Linien (senkrecht und waagrecht, ohne Nachbarn quer dazu) ab laenge Pixeln löschen."""
    m = p[..., 3] > 0
    pm = np.pad(m, 1)
    for senkrecht in (True, False):
        quer = ~pm[1:-1, :-2] & ~pm[1:-1, 2:] if senkrecht else ~pm[:-2, 1:-1] & ~pm[2:, 1:-1]
        kandidat = m & quer
        k = kandidat if senkrecht else kandidat.T
        for x in range(k.shape[1]):
            y = 0
            while y < k.shape[0]:
                if k[y, x]:
                    e = y
                    while e < k.shape[0] and k[e, x]:
                        e += 1
                    if e - y >= laenge:
                        if senkrecht:
                            p[y:e, x] = 0
                        else:
                            p[x, y:e] = 0
                    y = e
                else:
                    y += 1


def main():
    arbeit = Path(sys.argv[1])
    a = np.asarray(Image.open(arbeit / "max" / "bewegungen" / "max_q03.png").convert("RGBA")).copy()
    g = np.asarray(Image.open(arbeit / "max" / "bewegungen" / "max_q03g.png").convert("RGBA")).copy()
    w = a.shape[1] // 5
    for n in range(1, 5):
        p = (g if n == 4 else a)[:, n * w:(n + 1) * w].copy()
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
        h = p.shape[0]
        fuss = p[:int(h * 0.35)] if n == 2 else p[int(h * 0.35):]
        braun = (fuss[..., :3] == HAAR_NACH).all(-1) & (fuss[..., 3] > 0)
        fuss[braun, :3] = SCHUH
        if n == 4:
            duenne_linien(p)
            ys, xs = np.nonzero(p[..., 3] > 0)
            p = p[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        ZIEL.mkdir(parents=True, exist_ok=True)
        Image.fromarray(p).save(ZIEL / f"fabrik_{n}.png")
        print(ZIEL / f"fabrik_{n}.png", p.shape[1], "x", p.shape[0])


if __name__ == "__main__":
    main()
