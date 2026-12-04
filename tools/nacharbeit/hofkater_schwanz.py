"""Hofkater: Schwanzzucken ohne Sprung an der Naht (AP-06, Punkt 4 „Hofkater danach“, 4. Dezember 2026).

Das Review (06-animationen, Schleifennähte) misst bei `schwanz_zucken` einen Nahtsprung vom 2,58-Fachen des
mittleren Schritts: die Folge endete auf dem letzten Bild (Schwanz ganz oben) und sprang zurück auf das erste.
Die vier Bilder bleiben, die Folge läuft jetzt hin und zurück. Gang (`weggehen`) und `putzen` hat das Review als
rund bewertet, sie bleiben.

Quelle: tools/nacharbeit/quellen/hofkater_schwanz_alt.png (die vier Bilder aus dem Spielblatt, beim ersten Lauf
angelegt). Aufruf: python3 tools/nacharbeit/hofkater_schwanz.py, danach python3 tools/schritt.py
"""
import json, sys, tempfile
from pathlib import Path

from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

QUELLE = R / "tools/nacharbeit/quellen/hofkater_schwanz_alt.png"
FOLGE = [0, 0, 0, 0, 1, 2, 2, 2, 3, 3, 2, 1]
d = json.loads((R / "game/daten/figuren/hofkater.json").read_text(encoding="utf-8"))
W, H = d["bild"]
A = d["animationen"]["schwanz_zucken"]
if not QUELLE.exists():
    im = Image.open(R / "game/grafik/figuren/hofkater.png").convert("RGBA")
    sp = im.width // W
    q = Image.new("RGBA", (W * A["bilder"], H))
    for k in range(A["bilder"]):
        i = A["von"] + k
        q.paste(im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H)), (k * W, 0))
    q.save(QUELLE)
q = Image.open(QUELLE).convert("RGBA")
tmp = Path(tempfile.mkdtemp())
png = tmp / "hofkater_schwanz_zucken.png"
s = Image.new("RGBA", (W * len(FOLGE), H))
for k, i in enumerate(FOLGE):
    s.paste(q.crop((i * W, 0, i * W + W, H)), (k * W, 0))
s.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(FOLGE), "ms": A["ms"], "schleife": True, "bild": [W, H]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("hofkater")
fe.zusammensetzen("hofkater", Wb, Hb, anims, [("schwanz_zucken", png.with_suffix(".json"))], bericht,
                  fest={"schwanz_zucken"})
print("\n".join(bericht))
