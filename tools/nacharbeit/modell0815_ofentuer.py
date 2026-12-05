"""Modell 08/15 hält im Finale die Ofentür (PF-B07, 4. Dezember 2026).

Der alte Streifen auf E: (runde2/bewegungen/hausmeister_ofentuer_halten) zeigt einen Roboter mit Beinen; Modell 08/15
rollt aber auf Rädern (Hausmeister-Blatt aus Welt 3). Neu: Gemini-Posenbogen aus dem Stand (drei Posen: drückt mit
beiden Händen, lehnt sich mit Dampf über dem Kopf hinein, winkt mit einer Hand und hält mit der anderen),
über tools/grafik_w4/bew_w4.py auf den Stand gebracht (quellen/modell0815_ofentuer.png, Bild 0 = Stand).

Eingebaut ins Blatt hausmeister: Modell 08/15 lädt dieses Blatt (character_modell_0815.gd), modell_0815.png wird
im Spiel nicht benutzt. Als Schleife: drücken, Dampf, drücken, winken. finale.gd stellt sie als Ruhe ein, solange er die Tür hält.
Aufruf: python3 tools/nacharbeit/modell0815_ofentuer.py, danach python3 tools/schritt.py
"""
import json, sys, tempfile
from pathlib import Path

from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = R / "tools/nacharbeit/quellen"
FOLGE = [1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 3, 3, 3, 3]
j = json.loads((Q / "modell0815_ofentuer.json").read_text(encoding="utf-8"))
w, h = j["bild"]
q = Image.open(Q / "modell0815_ofentuer.png").convert("RGBA")
tmp = Path(tempfile.mkdtemp())
png = tmp / "modell_0815_ofentuer_halten.png"
s = Image.new("RGBA", (w * len(FOLGE), h))
for k, i in enumerate(FOLGE):
    s.paste(q.crop((i * w, 0, i * w + w, h)), (k * w, 0))
s.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(FOLGE), "ms": 160, "schleife": True, "bild": [w, h]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("hausmeister")
fe.zusammensetzen("hausmeister", Wb, Hb, anims, [("ofentuer_halten", png.with_suffix(".json"))], bericht)
print("\n".join(bericht))
