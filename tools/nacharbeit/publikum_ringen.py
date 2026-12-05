"""W2-P17: Publikum schläft ein, im Rede-Ringen (Zeitraffer bei einem Fehlversuch, minispiel_ringen.gd).

Thread „Offene Grafik und Animationen“, 5. Dezember 2026. Quelle ist der fertige Bewegungsstreifen
assets/max/quelle/runde2/bewegungen/publikum_einschlafen.png (36 Bilder 181 × 162, drei Zuschauer auf einer Bank,
die über Ciceros Rede einnicken). Jedes dritte Bild, auf halbe Größe (Kasten-Mittel, harte Alpha-Kante, Farben auf
die Quellpalette), als Streifen nach game/grafik/ambiente/w2_publikum_einschlafen.png.

Aufruf: python3 tools/nacharbeit/publikum_ringen.py [streifen]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools"))
from pfade import QUELLE as Q  # noqa: E402

QUELLE = Q / "runde2/bewegungen/publikum_einschlafen.png"
W, H, SCHRITT, FAKTOR = 181, 162, 3, 0.5


def main():
    q = Path(sys.argv[1]) if len(sys.argv) > 1 else QUELLE
    im = Image.open(q).convert("RGBA")
    n = im.width // W
    pal = np.unique(np.asarray(im).reshape(-1, 4)[np.asarray(im).reshape(-1, 4)[:, 3] > 200][:, :3], axis=0)
    w, h = round(W * FAKTOR), round(H * FAKTOR)
    bilder = []
    for k in list(range(0, n, SCHRITT)):
        b = np.asarray(im.crop((k * W, 0, k * W + W, H)).resize((w, h), Image.BOX)).astype(int)
        a = b[..., 3] > 110
        rgb = b[..., :3]
        d = ((rgb[:, :, None, :] - pal[None, None, :, :]) ** 2).sum(-1)
        out = np.zeros((h, w, 4), np.uint8)
        out[..., :3] = pal[d.argmin(-1)]
        out[..., 3] = np.where(a, 255, 0)
        bilder.append(out)
    ziel = R / "game/grafik/ambiente/w2_publikum_einschlafen.png"
    Image.fromarray(np.concatenate(bilder, axis=1)).save(ziel)
    print("%s: %d Bilder zu %d × %d" % (ziel.name, len(bilder), w, h))


if __name__ == "__main__":
    main()
