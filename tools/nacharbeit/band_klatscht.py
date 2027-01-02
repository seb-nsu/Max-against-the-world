"""W4-B38: In Zappmanns Studio klatscht die Band mit, solange der Applaus an ist.

Thread „Offene Grafik und Animationen“, 5. Dezember 2026. Der Gemini-Bogen (W4-B38_band_klatscht.png) passte nicht:
die gemalte Band steht als dunkle Silhouette hinter Applausschild und Quotensäule, ein Bild darüber hätte beides
verdeckt. Darum nur zwei hochgereckte Arme in der Silhouettenfarbe über dem Kopf des Musikers links der Säule
(Kopf bei x 495–510, y 163–178): Bild 1 Hände auseinander, Bild 2 Hände zusammen über dem Kopf.
Ausgabe: game/grafik/ambiente/w4_band_klatscht.png (2 Bilder 40 × 40), linke obere Ecke bei (482, 140).
Im Layout steht die Mitte der Unterkante: pos [502, 180] (bis 1.1.2027 stand dort die Ecke, die Arme hingen 40 px zu
hoch in der Luft und sahen aus wie fliegende Schlagzeugstöcke).

Aufruf: python3 tools/nacharbeit/band_klatscht.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

R = Path(__file__).resolve().parents[2]
SIL = (20, 13, 26, 255)
X0, Y0, G = 482, 140, 40


def bild(haende):
    im = Image.new("RGBA", (G, G), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    schultern = [(496, 182), (509, 182)]
    for (sx, sy), (hx, hy) in zip(schultern, haende):
        d.line([(sx - X0, sy - Y0), (hx - X0, hy - Y0)], fill=SIL, width=3)
        d.ellipse([hx - X0 - 2, hy - Y0 - 2, hx - X0 + 2, hy - Y0 + 2], fill=SIL)
    return im


def main():
    a = bild([(490, 161), (513, 161)])
    b = bild([(500, 158), (505, 158)])
    s = Image.new("RGBA", (G * 2, G))
    s.paste(a, (0, 0))
    s.paste(b, (G, 0))
    ziel = R / "game/grafik/ambiente/w4_band_klatscht.png"
    s.save(ziel)
    print(ziel.name)


if __name__ == "__main__":
    main()
