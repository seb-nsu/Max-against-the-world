"""R6-W4-206: Autoplay-Countdown im Werbespot-Set, gezeichnet statt nur als Klickfläche.

Fable-Review 23.12.2026: Texte und Pfote sprechen vom Countdown („Der Countdown-Ring verliert seine Farbe, die Zahl
bleibt bei 2 stehen“, W4_WERB_NAR_0100_2), im Bild gab es keinen. Ein Ring wie bei „Nächste Folge in …“ hängt oben im
schwarzen Streifen über der Regenbogenwand (im Bild, sobald Max in der Mitte des Sets steht). Er zählt 5 bis 1 und
beginnt von vorn; der weiße Bogen wird mit jeder halben Sekunde kürzer. Nach Stumm (R11b) ist er grau, bei 2.
Ziffern ohne Schrift, gelten auch in Englisch.

Ausgabe:
  game/grafik/ambiente/w4_countdown.png      10 Bilder je 32 × 32 (2 je Zahl, im Layout fps 2)
  game/grafik/ambiente/w4_countdown_aus.png  1 Bild 32 × 32 (grau, Zahl 2)
Aufruf: python3 tools/nacharbeit/countdown_ring.py
"""
import math
from pathlib import Path

from PIL import Image

R = Path(__file__).resolve().parents[2]
G = 32
RAND = (24, 20, 37, 255)
GRUND = (38, 43, 68, 255)
SPUR = (58, 68, 102, 255)
HELL = (245, 245, 250, 255)
LEUCHT = (130, 220, 255, 255)
GRAU = (120, 120, 132, 255)
GRAU_DUNKEL = (78, 78, 90, 255)

# Ziffern 5 × 7, doppelt gezeichnet (10 × 14)
ZIFFERN = {
    1: ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    2: [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    3: ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    4: ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    5: ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
}


def ring(anteil, zahl, an=True):
    im = Image.new("RGBA", (G, G), (0, 0, 0, 0))
    px = im.load()
    m = (G - 1) / 2
    for y in range(G):
        for x in range(G):
            r = math.hypot(x - m, y - m)
            if r > 15.5:
                continue
            if r > 14.4:
                px[x, y] = RAND
            elif r > 11.0:
                # Winkel im Uhrzeigersinn ab 12 Uhr; der Bogen schrumpft von hinten
                w = (math.degrees(math.atan2(x - m, -(y - m))) + 360) % 360
                if w <= anteil * 360:
                    px[x, y] = (HELL if r > 12.2 else LEUCHT) if an else GRAU
                else:
                    px[x, y] = SPUR if an else GRAU_DUNKEL
            elif r > 10.0:
                px[x, y] = RAND
            else:
                px[x, y] = GRUND
    farbe = HELL if an else GRAU
    for j, zeile in enumerate(ZIFFERN[zahl]):
        for i, c in enumerate(zeile):
            if c == "#":
                for dy in (0, 1):
                    for dx in (0, 1):
                        px[11 + 2 * i + dx, 9 + 2 * j + dy] = farbe
    return im


def main():
    bilder = []
    for zahl in (5, 4, 3, 2, 1):
        for halb in (0, 1):
            rest = (zahl - 0.5 * halb) / 5.0
            bilder.append(ring(rest, zahl))
    blatt = Image.new("RGBA", (G * len(bilder), G), (0, 0, 0, 0))
    for k, b in enumerate(bilder):
        blatt.paste(b, (k * G, 0))
    ziel = R / "game/grafik/ambiente"
    blatt.save(ziel / "w4_countdown.png")
    ring(2 / 5.0, 2, an=False).save(ziel / "w4_countdown_aus.png")
    print("w4_countdown.png, w4_countdown_aus.png")


if __name__ == "__main__":
    main()
