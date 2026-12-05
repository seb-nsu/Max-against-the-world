"""Max dreht sich auf der Stelle um (Bewegung „wenden“, Ankunft Welt 1 und überall, wo er sich zu jemandem umdreht).

Thread „Offene Grafik und Animationen“, 5. Dezember 2026. Die alte Folge mischte Bilder aus verschiedenen Zeichnungen:
Seitenansicht mit hochgekrempelten Jeans, dann zwei Schrägansichten mitten im Schritt, eine mit geschlossenen Augen,
länger und schmaler gezeichnet. Neu: ein Gemini-Bogen mit drei Standposen in einem Stil (schräg nach rechts, von
vorn, schräg nach links, beide Füße nebeneinander, Hände in der Bauchtasche), über tools/grafik_w4/bew_w4.py auf
den Stand gerechnet. Folge: Seite rechts (Stand), schräg, vorn, vorn, schräg, Seite links (gespiegelter Stand,
genau das Bild, das nach dem Umdrehen als Ruhe kommt).

Bogen: /mnt/project-files/grafik-reste-0512/quellen/max_wenden_bogen.png (E: assets/max/generiert/gemini/max-figur).
Aufruf: python3 tools/nacharbeit/max_wenden.py [bogen], danach python3 tools/schritt.py
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
sys.path.insert(0, str(R / "tools" / "grafik_finale"))
import figuren_einbau as fe  # noqa: E402

BOGEN = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/grafik-reste-0512/quellen/max_wenden_bogen.png")
arbeit = Path(tempfile.mkdtemp())
env = dict(os.environ, W4_ARBEIT=str(arbeit))
subprocess.run([sys.executable, str(R / "tools/grafik_w4/bew_w4.py"), "max", "wenden", str(BOGEN), "--posen", "3",
                "--folge", "R,1,2,3", "--dick", "0", "--linien", "0.4", "--saett", "1.3", "--probe",
                "--haar", "181425:733e39:0.3", "--farbtausch", "5a6988:3a4466"], env=env, check=True)
import gesten_finale as gf  # noqa: E402

stamm = arbeit / "max" / "bewegungen" / "max_wenden"
gf.schuhe_nachziehen(stamm, "max")
gf.hals_ohne_rot(stamm)
m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
w, h = m["bild"]
q = Image.open(str(stamm) + ".png").convert("RGBA")
# Bilder: 0 Stand, 1 schräg rechts, 2 vorn, 3 schräg links, 4 Stand gespiegelt (unten noch genau auf die Zellmitte gesetzt)
reihe = [0, 1, 2, 3, 0]
s = Image.new("RGBA", (w * len(reihe), h))
for k, i in enumerate(reihe):
    b = q.crop((i * w, 0, i * w + w, h))
    s.paste(b.transpose(Image.FLIP_LEFT_RIGHT) if k == len(reihe) - 1 else b, (k * w, 0))
png = arbeit / "max_wenden_neu.png"
s.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(reihe), "ms": 110, "schleife": False, "bild": [w, h]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("max")
fe.zusammensetzen("max", Wb, Hb, anims, [("wenden", png.with_suffix(".json"))], bericht)
print("\n".join(bericht))

# Letztes Bild = Stand gespiegelt um die Zellmitte (so spiegelt das Spiel die Figur), Folge mit Halt vorn
dp = R / "game/daten/figuren/max.json"
d = json.loads(dp.read_text(encoding="utf-8"))
W, H = d["bild"]
sp = d.get("spalten")
blatt = np.asarray(Image.open(R / "game/grafik/figuren/max.png").convert("RGBA")).copy()


def zelle(n):
    c = n % sp if sp else n
    r = n // sp if sp else 0
    return r * H, c * W


a = d["animationen"]["wenden"]
y, x = zelle(a["idle_von"] if "idle_von" in a else d["animationen"]["idle"]["von"])
stand = blatt[y:y + H, x:x + W]
folge = a.get("folge", list(range(a["bilder"])))
letztes = a["von"] + max(folge)
y2, x2 = zelle(letztes)
if max(folge) < 4:
    raise SystemExit("wenden: erwartet fünf eigene Bilder, bitte Folge prüfen: %s" % folge)
blatt[y2:y2 + H, x2:x2 + W] = stand[:, ::-1]


def fuss_mitte(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    unten = xs[ys > ys.max() - 25]
    return (unten.min() + unten.max()) / 2.0


# Das Spiel spiegelt um die Zellmitte, der Stand steht aber nicht genau dort: Seite rechts und Seite links liegen
# 22 px auseinander. Die drei Bilder dazwischen rücken gleichmäßig nach, statt am Ende zu springen.
zellen = [zelle(a["von"] + i) for i in range(5)]
mitten = [fuss_mitte(blatt[y:y + H, x:x + W]) for y, x in zellen]
for i in (1, 2, 3):
    soll = mitten[0] + (mitten[4] - mitten[0]) * i / 4.0
    dx = int(round(soll - mitten[i]))
    y, x = zellen[i]
    c = blatt[y:y + H, x:x + W].copy()
    neu = np.zeros_like(c)
    if dx < 0:
        neu[:, :W + dx] = c[:, -dx:]
    elif dx > 0:
        neu[:, dx:] = c[:, :W - dx]
    else:
        neu = c
    blatt[y:y + H, x:x + W] = neu
a["folge"] = [0, 1, 2, 2, 3, 4]
a["ms"] = 110
Image.fromarray(blatt).save(R / "game/grafik/figuren/max.png")
dp.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wenden:", a)
