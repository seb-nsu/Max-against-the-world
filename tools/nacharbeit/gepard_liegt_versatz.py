"""Gepard liegt dort, wo er sich hingelegt hat (Animationsprüfung 10. Dezember 2026).

Das letzte Bild von `hinlegen` (gepard.png) reicht vom Fußpunkt aus von −95 bis +59 px, das Liegebild
gepard_liegt.png (156 px breit, Fußpunkt in der Mitte) von −78 bis +78. Beim Wechsel auf die Variante sprang
der Gepard darum 18 px nach rechts. Die Zelle wird auf 192 px verbreitert und das Bild so gesetzt, dass es
genau über dem letzten Hinlegebild liegt. Wiederholbar (misst und setzt neu).

Aufruf: python3 tools/nacharbeit/gepard_liegt_versatz.py
"""
import json
from pathlib import Path

from PIL import Image

SPIEL = Path(__file__).resolve().parents[2] / "game"
BREITE = 192


def zelle(fid, i):
    d = json.loads((SPIEL / "daten" / "figuren" / f"{fid}.json").read_text(encoding="utf-8"))
    w, h = d["bild"]
    im = Image.open(SPIEL / "grafik" / "figuren" / f"{fid}.png").convert("RGBA")
    n = d.get("spalten", im.width // w)
    return im.crop(((i % n) * w, (i // n) * h, (i % n) * w + w, (i // n) * h + h)), d


g, dg = zelle("gepard", 0)
a = dg["animationen"]["hinlegen"]
ende, _ = zelle("gepard", a["von"] + a["bilder"] - 1)
ziel_links = ende.getbbox()[0] - ende.width // 2          # linker Rand vom Fußpunkt aus

pfad_d = SPIEL / "daten" / "figuren" / "gepard_liegt.json"
liegt, dl = zelle("gepard_liegt", 0)
teil = liegt.crop(liegt.getbbox())
neu = Image.new("RGBA", (BREITE, liegt.height), (0, 0, 0, 0))
neu.paste(teil, (BREITE // 2 + ziel_links, liegt.getbbox()[1]))
neu.save(SPIEL / "grafik" / "figuren" / "gepard_liegt.png")
dl["bild"] = [BREITE, liegt.height]
pfad_d.write_text(json.dumps(dl, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"gepard_liegt: linker Rand {ziel_links} px vom Fußpunkt, Zelle {BREITE} px")
