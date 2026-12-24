"""R6-W4-121: Der Applaus-Leuchtkasten in der Sitcom-Küche zeigt „APPLAUS“ (englisch „APPLAUSE“).

Fable-Review 23.12.2026: Max liest „Da steht APPLAUS in Großbuchstaben“ (W4_SIT_MAX_0820), der gemalte Kasten zeigt
nur Aufnahmepunkt und Kamera. Das Bild deckt die weiße Innenfläche des Kastens (x 592–688, y 66–83 im Hintergrund
w4_bg_sitcom_kueche_v01.png) und schreibt die Schrift in Nunito ohne Kantenglättung, im Rot des gemalten
Kamerasymbols, mit dem roten Aufnahmepunkt davor. Die englische Fassung lädt CQRaum über die Endung _en.png.

Ausgabe: game/grafik/ambiente/w4_applaus_kasten.png und w4_applaus_kasten_en.png (97 × 18), Lage im Layout
„vordergrund: applaus_kasten {rect: [592, 66, 97, 18]}“.
Aufruf: python3 tools/nacharbeit/applaus_kasten.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parents[2]
WEISS = (242, 243, 240, 255)
ROT = (150, 40, 44, 255)
ROT_HELL = (214, 48, 52, 255)
B, H = 97, 18


def kasten(text):
    im = Image.new("RGBA", (B, H), WEISS)
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    f = ImageFont.truetype(str(R / "game/schriften/nunito-extrabold.ttf"), 14)
    # Buchstabe für Buchstabe mit 1 px Luft (Nunito ohne Kantenglättung setzt „AU S“ sonst ungleich)
    masse = [d.textbbox((0, 0), c, font=f) for c in text]
    oben = min(m[1] for m in masse)
    unten = max(m[3] for m in masse)
    breite = sum(m[2] - m[0] for m in masse) + len(text) - 1 + 9
    x = (B - breite) // 2
    # Aufnahmepunkt
    d.ellipse([x, 6, x + 5, 11], fill=ROT_HELL)
    x += 9
    for c, m in zip(text, masse):
        d.text((x - m[0], (H - (unten - oben)) // 2 - oben), c, font=f, fill=ROT)
        x += m[2] - m[0] + 1
    return im


def main():
    ziel = R / "game/grafik/ambiente"
    kasten("APPLAUS").save(ziel / "w4_applaus_kasten.png")
    kasten("APPLAUSE").save(ziel / "w4_applaus_kasten_en.png")
    print("w4_applaus_kasten.png, w4_applaus_kasten_en.png")


if __name__ == "__main__":
    main()
