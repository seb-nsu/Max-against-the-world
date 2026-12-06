"""Zombie verbeugt sich (offene Punkte, Grafikwünsche aus den Textrunden, 6. Dezember 2026).

Bei W4_FRIE_MAX_0090 („Sie schieben mich zurück. Im Takt. Einer verbeugt sich dabei.“) hatte der Zombie keine
Bewegung. Neue Geste „verbeugen“ aus dem Stand (Bild 0 des Blatts): Beine stehen, der Oberkörper kippt um die
Hüfte nach vorn (zum Blick hin) bis 26 Grad; der erhobene Arm schwingt hinter dem Kopf zurück, damit er im Bild bleibt, hält kurz und richtet sich wieder auf. Lücken an der Naht werden
aus den Nachbarpixeln gefüllt.

Aufruf: python3 tools/nacharbeit/zombie_verbeugen.py (baut verbeugen im Blatt neu; die Quelle liegt nach dem
ersten Lauf als tools/nacharbeit/quellen/zombie_stand.png bei)
"""
import json
import math
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

QUELLE = R / "tools" / "nacharbeit" / "quellen" / "zombie_stand.png"
d = json.loads((R / "game" / "daten" / "figuren" / "zombie.json").read_text(encoding="utf-8"))
W, H = d["bild"]
if not QUELLE.exists():
    QUELLE.parent.mkdir(exist_ok=True)
    Image.open(R / "game" / "grafik" / "figuren" / "zombie.png").convert("RGBA").crop((0, 0, W, H)).save(QUELLE)
a = np.asarray(Image.open(QUELLE).convert("RGBA")).copy()

HUEFTE = (72, 112)            # Drehpunkt am Gürtel (reden_ruhe.py: huefte=0.58 der Figurenhöhe)
WINKEL = [0, 7, 15, 22, 26, 26, 26, 19, 10, 0]   # Grad nach vorn; Bilder zu 100 ms, einmalig

SCHULTER = (98, 54)          # der erhobene Arm dreht um die Schulter zurück, sonst ragt er aus dem Bild
ys, xs = np.mgrid[0:H, 0:W]
arm = (a[..., 3] > 0) & (xs >= 97) & (ys <= 72)
arm_bild = np.zeros_like(a)
arm_bild[arm] = a[arm]
oben = a.copy()
oben[arm] = 0
oben[HUEFTE[1]:] = 0
unten = a.copy()
unten[:HUEFTE[1]] = 0

bilder = []
for w in WINKEL:
    g = Image.fromarray(unten)
    # PIL dreht positiv gegen den Uhrzeigersinn; die Figur schaut nach rechts, also negativ = nach vorn
    # Schulter wandert mit dem Oberkörper; der Arm bleibt dabei etwa senkrecht (dreht 1,6 × w zurück) und liegt hinter Kopf und Oberkörper
    rad = math.radians(w)
    dx, dy = SCHULTER[0] - HUEFTE[0], SCHULTER[1] - HUEFTE[1]
    sx = HUEFTE[0] + dx * math.cos(rad) - dy * math.sin(rad)
    sy = HUEFTE[1] + dx * math.sin(rad) + dy * math.cos(rad)
    armr = Image.fromarray(arm_bild).rotate(1.6 * w, resample=Image.NEAREST, center=SCHULTER,
                                           translate=(round(sx - SCHULTER[0]), round(sy - SCHULTER[1])))
    g.alpha_composite(armr)
    g.alpha_composite(Image.fromarray(oben).rotate(-w, resample=Image.NEAREST, center=HUEFTE))
    z = np.asarray(g).copy()
    al = z[..., 3] > 0
    for y in range(HUEFTE[1] - 14, HUEFTE[1] + 6):
        for x in range(1, W - 1):
            if not al[y, x] and ((al[y, x - 1] and al[y, x + 1]) or (al[y - 1, x] and al[y + 1, x])):
                z[y, x] = z[y, x - 1] if al[y, x - 1] else z[y - 1, x]
    bilder.append(Image.fromarray(z))

tmp = Path(tempfile.mkdtemp())
png = tmp / "zombie_verbeugen.png"
streifen = Image.new("RGBA", (W * len(bilder), H))
for i, b in enumerate(bilder):
    streifen.paste(b, (i * W, 0))
streifen.save(png)
png.with_suffix(".json").write_text(
    json.dumps({"bilder": len(bilder), "ms": 100, "schleife": False, "bild": [W, H]}), encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("zombie")
fe.zusammensetzen("zombie", Wb, Hb, anims, [("verbeugen", png.with_suffix(".json"))], bericht)
print("\n".join(bericht))
