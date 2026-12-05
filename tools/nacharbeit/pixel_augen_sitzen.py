"""Pixels Augen im Sitzen wie im Stehen (Sebastian, 4. Dezember 2026: „die Augen beim Sitzen passen nicht“).

Im Sitzen hatte Pixel ein großes, rundes, dunkles Auge mit Glanzpunkt und zwei orangen Pixeln darunter; im Stand und
im Gang schaut er mit halb geschlossenem Lid und oranger Iris. Das Werkzeug sucht das Sitz-Auge (4 × 5 Pixel) in
allen Bildern des Blatts und setzt das Stand-Auge ein: Lidstrich oben, darunter orange Iris mit dunkler Pupille.
Die zwei orangen Pixel unter dem alten Auge werden Fell.

Aufruf: python3 tools/nacharbeit/pixel_augen_sitzen.py (findet nach dem ersten Lauf nichts mehr)
"""
from pathlib import Path
import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
PNG = R / "game/grafik/figuren/pixel.png"
F = {"A": (192, 203, 220), "B": (168, 180, 201), "C": (38, 43, 68), "D": (139, 155, 180), "O": (254, 174, 52)}
ALT = ["BCCCA",
       "DBCCA",
       "BBCCA",
       "CCCCA"]
NEU = ["AAAAA",
       "CCCCA",
       "OOCCA",
       "ACCAA"]


def feld(zeilen):
    return np.array([[F[c] for c in z] for z in zeilen], np.int16)


a = np.asarray(Image.open(PNG).convert("RGBA")).copy()
rgb = a[..., :3].astype(np.int16)
alt, neu = feld(ALT), feld(NEU)
h, w = alt.shape[:2]
treffer = 0
# Kandidaten über das linke obere Pixel, dann den ganzen Block vergleichen
ys, xs = np.nonzero((rgb[..., 0] == alt[0, 0, 0]) & (rgb[..., 1] == alt[0, 0, 1]) & (rgb[..., 2] == alt[0, 0, 2]) & (a[..., 3] > 0))
for y, x in zip(ys, xs):
    if y + h + 1 >= a.shape[0] or x + w >= a.shape[1]:
        continue
    if (rgb[y:y + h, x:x + w] == alt).all() and (a[y:y + h, x:x + w, 3] > 0).all():
        a[y:y + h, x:x + w, :3] = neu
        for dx in range(w):   # orange Reste unter dem alten Auge
            if tuple(rgb[y + h, x + dx]) == F["O"]:
                a[y + h, x + dx, :3] = F["A"]
        treffer += 1
Image.fromarray(a).save(PNG)
print("Sitz-Augen ersetzt:", treffer)
