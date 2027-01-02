#!/usr/bin/env python3
"""Maße des Standbilds je Figur für Atmen und Kontaktschatten (Prüfung der Werkzeuge, 9.12.2026).

Die Prüfung vom 9.12. (docs/pruefung-2026-12-09.md) fand starre Ruhe-Schleifen (2 Bilder mit 0,1,1,0 bei 14
Figuren, 1 Bild bei drei Lebewesen, sonst 4 Bilder zu 320 ms) und keinen Kontaktschatten unter den Figuren.
Beides löst `CQFigur` ohne neue Bilder: Beim Atmen hebt sich der Oberkörper alle paar Sekunden um einen
Pixel (eine Kopie des oberen Bildteils liegt einen Pixel höher über dem Bild), der Schatten ist eine flache
Pixel-Ellipse unter den Füßen. Dafür braucht das Spiel je Figur drei Maße aus dem ersten Ruhebild, die hier
gemessen und nach game/daten/figuren_stand.json geschrieben werden:

  brust   Schnittlinie in Pixeln ab der Oberkante des Bilds: darüber hebt sich der Körper beim Atmen
          (42 % der sichtbaren Höhe unter dem Scheitel, etwa Brusthöhe; dort fällt die doppelte Zeile nicht auf)
  fuss    [Mitte, halbe Breite] des unteren Fünftels der Figur (Beine, Pfoten, Rocksaum) in Pixeln, Mitte
          relativ zur Bildmitte; so liegt der Schatten bei Vierbeinern unter dem ganzen Körper
  boden   Leerraum unter den Füßen in Pixeln (der Schatten liegt dort, wo die Füße wirklich enden)
  atmen   true, wenn sich in der Ruhe-Schleife nichts bewegt (ein einziges Bild) und die Figur ein
          Lebewesen ist (DINGE atmen nicht). Hebt sich der Körper schon in den Ruhebildern, atmete die
          Figur sonst doppelt und wippte hastig (Tempo-Prüfung 28.12.2026)
  schatten  false für Figuren, die schweben, hängen oder im Wasser stehen (SCHWEBEN)
          (Figuren mit Leerraum unter den Füßen, etwa die Zwei-Bild-Figuren aus Welt 3, bekommen den
          Schatten an der Unterkante der Füße, siehe boden)

Aufruf:  python3 tools/stand_masse.py            game/daten/figuren_stand.json schreiben
         python3 tools/stand_masse.py --pruefen  nur prüfen, ob die Datei aktuell ist
         python3 tools/stand_masse.py --liste    Tabelle (schreibt nichts)
"""
import json
import sys
from pathlib import Path

from PIL import Image

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
ZIEL = SPIEL / "daten" / "figuren_stand.json"

# Keine Lebewesen oder ohne Körper zum Atmen
DINGE = {
    "tuer", "radio", "pastillenautomat", "portalgeraet_stimme", "sphinx_figur", "mutti", "mutti_aus",
    "max_testbild", "flimmer", "opa_hologramm", "uebungsbesen", "zauberbesen",
}
# Ohne Bodenschatten: schweben, hängen kopfüber, stehen im Wasser oder sind kein Körper
SCHWEBEN = DINGE | {
    "geist", "bernd", "fledermann_kopfueber", "schwan", "flamingos", "sobek", "sobek_land", "piepsi",
}
ANTEIL_BRUST = 0.42
FUSS_ZEILEN = 4
ANTEIL_FUSS = 0.2
ALPHA = 16


def messen(fid: str, daten: dict) -> dict | None:
    idle = daten["animationen"].get("idle")
    bild = SPIEL / "grafik" / "figuren" / f"{fid}.png"
    if not idle or not bild.exists():
        return None
    w, h = daten["bild"]
    gesamt = max(int(a["von"]) + int(a["bilder"]) for a in daten["animationen"].values())
    spalten = int(daten.get("spalten", gesamt))
    nr = int(idle["von"])
    x0, y0 = (nr % spalten) * w, (nr // spalten) * h
    alpha = Image.open(bild).convert("RGBA").crop((x0, y0, x0 + w, y0 + h)).getchannel("A")
    rahmen = alpha.point(lambda a: 255 if a > ALPHA else 0).getbbox()
    if not rahmen:
        return None
    links, oben, rechts, unten = rahmen
    brust = oben + round((unten - oben) * ANTEIL_BRUST)
    px = alpha.load()
    band = max(FUSS_ZEILEN, round((unten - oben) * ANTEIL_FUSS))
    spalten_fuss = [x for x in range(w) for y in range(unten - band, unten) if px[x, y] > ALPHA]
    fl, fr = min(spalten_fuss), max(spalten_fuss) + 1
    folge = idle.get("folge", list(range(int(idle["bilder"]))))
    return {
        "brust": brust,
        "fuss": [round((fl + fr) / 2 - w / 2, 1), round((fr - fl) / 2, 1)],
        "boden": h - unten,
        "atmen": fid not in DINGE and int(idle["bilder"]) == 1 and len(folge) <= 6,
        "schatten": fid not in SCHWEBEN,
    }


def alle() -> dict:
    out = {}
    for f in sorted((SPIEL / "daten" / "figuren").glob("*.json")):
        m = messen(f.stem, json.loads(f.read_text(encoding="utf-8")))
        if m:
            out[f.stem] = m
    return out


def text(werte: dict) -> str:
    zeilen = [f'  "{k}": {json.dumps(v, ensure_ascii=False)}' for k, v in werte.items()]
    return "{\n" + ",\n".join(zeilen) + "\n}\n"


def main() -> int:
    werte = alle()
    if "--liste" in sys.argv:
        for k, v in werte.items():
            print(f"{k:24} brust {v['brust']:4}  fuss {v['fuss']}  boden {v['boden']:3}  "
                  f"atmen {'ja' if v['atmen'] else '-':3} schatten {'ja' if v['schatten'] else '-'}")
        return 0
    neu = text(werte)
    if "--pruefen" in sys.argv:
        alt = ZIEL.read_text(encoding="utf-8") if ZIEL.exists() else ""
        if alt != neu:
            print(f"{ZIEL.relative_to(WURZEL)} ist veraltet: python3 tools/stand_masse.py")
            return 1
        print(f"Standmaße aktuell ({len(werte)} Figuren)")
        return 0
    ZIEL.write_text(neu, encoding="utf-8")
    print(f"{ZIEL.relative_to(WURZEL)}: {len(werte)} Figuren, "
          f"{sum(v['atmen'] for v in werte.values())} atmen, {sum(v['schatten'] for v in werte.values())} mit Schatten")
    return 0


if __name__ == "__main__":
    sys.exit(main())
