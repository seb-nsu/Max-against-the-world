"""Pixel steht auf, ohne zu schrumpfen (AP-06, R5-AN-02, 4. Dezember 2026).

Die alte Folge ging vom Sitzen über ein kleines Stehbild (Kopfhöhe 40 statt 54 px wie im Stand) und endete in einem
zweiten, ebenfalls kleineren Stehbild (46 px). Neu: Sitzen, Strecken, Gähnen, breiter Stand, dann genau das Bild
aus „stehen“, mit dem es weitergeht. Das kleine Stehbild fällt weg; neu gemalt wird nichts.
Sebastian (4.12.): Pixels Gang bleibt, Vorrang hat Sitzen und Stehen ohne Größensprung.

Aufruf: python3 tools/nacharbeit/pixel_aufstehen.py (liest die Bilder aus tools/nacharbeit/quellen/pixel_aufstehen.png;
beim ersten Lauf wird diese Quelle aus dem Spielblatt angelegt)
"""
import json, sys, tempfile
from pathlib import Path
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

QUELLE = R / "tools/nacharbeit/quellen/pixel_aufstehen.png"
d = json.loads((R / "game/daten/figuren/pixel.json").read_text(encoding="utf-8"))
W, H = d["bild"]
if not QUELLE.exists():
    sp = d["spalten"]; im = Image.open(R / "game/grafik/figuren/pixel.png").convert("RGBA")
    zelle = lambda i: im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H))
    v = d["animationen"]["aufstehen"]["von"]; s = d["animationen"]["stehen"]["von"]; i0 = d["animationen"]["idle"]["von"]
    # Anfang genau das Ruhebild (Sitzen), Ende genau das erste Bild aus „stehen“; dazwischen Strecken (Vorderbeine
    # vor, Hinterteil hoch), Gähnen im Strecken, breiter Stand. Das flache Liegebild fällt weg (Sprung zum Stand). Die alten Zwischenbilder lagen 7 px links vom Ruhebild: halb ausgeglichen (+3 px), damit
    # der Weg vom Sitzen (x 52) zum Stand (x 48) ohne Sprung bleibt.
    teile = [(zelle(i0), 0), (zelle(v + 3), 3), (zelle(v + 4), 3), (zelle(v + 2), 3), (zelle(s), 0)]
    q = Image.new("RGBA", (W * len(teile), H))
    for k, (t, dx) in enumerate(teile):
        q.paste(t, (k * W + dx, 0))
    q.save(QUELLE)
quelle = Image.open(QUELLE).convert("RGBA")
FOLGE = [0, 0, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 4]
tmp = Path(tempfile.mkdtemp()); png = tmp / "pixel_aufstehen.png"
streifen = Image.new("RGBA", (W * len(FOLGE), H))
for k, i in enumerate(FOLGE):
    streifen.paste(quelle.crop((i * W, 0, i * W + W, H)), (k * W, 0))
streifen.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(FOLGE), "ms": 110, "schleife": False, "bild": [W, H]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("pixel")
fe.zusammensetzen("pixel", Wb, Hb, anims, [("aufstehen", png.with_suffix(".json"))], bericht)
print("\n".join(bericht))
