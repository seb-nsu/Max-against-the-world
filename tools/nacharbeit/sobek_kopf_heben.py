"""R6-FA-10 (Fable-Review 23.12.): Sobek hebt im Nil-Delta den Kopf (W2_NIL_NAR_0110).

Quelle: quellen/sobek_kopf_heben_pixellab.png, vier Bilder 122×36. Die Endpose hat PixelLab
(edit_image_pro_flash) aus Bild 18 (idle) gezeichnet, Schwanz und Rücken kommen danach aus dem Stand. Die
Zwischenbilder stammen aus animate_image_pixminimax mit gepinntem Anfang und Ende (24.12.2026, 7 Gen. Abo),
ein Streupixel ist entfernt. Die Folge heißt „kopf_heben“ (hin, halten, zurück) und kommt über den
gewohnten Einbau ans Blatt. Wiederholbar.

    python3 tools/nacharbeit/sobek_kopf_heben.py
"""
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

QUELLE = Path(__file__).parent / "quellen/sobek_kopf_heben_pixellab.png"
FOLGE = [0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 0]
MS = 150

q = Image.open(QUELLE).convert("RGBA")
W, H = 122, 36
tmp = Path(tempfile.mkdtemp())
png = tmp / "sobek_kopf_heben.png"
s = Image.new("RGBA", (W * len(FOLGE), H))
for k, i in enumerate(FOLGE):
    s.paste(q.crop((i * W, 0, i * W + W, H)), (k * W, 0))
s.save(png)
png.with_suffix(".json").write_text(
    json.dumps({"bilder": len(FOLGE), "ms": MS, "schleife": False, "bild": [W, H]}), encoding="utf-8"
)
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("sobek")
fe.zusammensetzen(
    "sobek", Wb, Hb, anims, [("kopf_heben", png.with_suffix(".json"))], bericht, fest={"kopf_heben"}
)
print("\n".join(bericht))
