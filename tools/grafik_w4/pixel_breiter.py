"""Pixel-Posen aus einem schlanken Gemini-Bogen in der Breite an das Spiel-Sprite angleichen (W4-B15b).

Gemini malt Pixel im Benommen-Bogen schmaler als sein Sprite: Kopf und Höhe passen nach --hoehe, der Körper ist
aber ein Viertel zu schmal, und im Wechsel mit dem Ruhebild würde er beim Wackeln dünner. Das Skript streckt jede
Pose (nicht Zelle R) waagerecht um den Faktor um ihre Mitte, nächster Nachbar, Fußlinie bleibt.

Aufruf: python3 tools/grafik_w4/pixel_breiter.py <arbeit> q05c 1.25
"""
import json
import sys
from pathlib import Path

from PIL import Image

arbeit, quelle, faktor = Path(sys.argv[1]), sys.argv[2], float(sys.argv[3])
stamm = arbeit / "pixel" / "bewegungen" / f"pixel_{quelle}"
info = json.loads(stamm.with_suffix(".json").read_text())
w, h = info["bild"]
bild = Image.open(stamm.with_suffix(".png")).convert("RGBA")
for i, f in enumerate(info["folge"]):
    if f == "R":
        continue
    zelle = bild.crop((i * w, 0, (i + 1) * w, h))
    rahmen = zelle.getbbox()
    if not rahmen:
        continue
    teil = zelle.crop(rahmen)
    neu_b = min(w, round(teil.width * faktor))
    teil = teil.resize((neu_b, teil.height), Image.NEAREST)
    mitte = (rahmen[0] + rahmen[2]) // 2
    x = max(0, min(w - neu_b, mitte - neu_b // 2))
    leer = Image.new("RGBA", (w, h))
    leer.alpha_composite(teil, (x, rahmen[1]))
    bild.paste(leer, (i * w, 0))
bild.save(stamm.with_suffix(".png"))
print(stamm.name, "Posen breiter um", faktor)
