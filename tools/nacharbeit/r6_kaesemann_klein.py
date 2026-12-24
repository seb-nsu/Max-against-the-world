"""Käsemann-Blatt auf die Bewegungen verkleinern, die im Spiel vorkommen (Review R6, E6; Sebastian 24.12.2026: ja).

Max trägt Maske und Umhang nur im Comic-Kanal (Kapitolis, Fondue-Fabrik, Werbespot-Set) nach R10 bis zum ersten
Umschalten hinaus. Das Blatt war eine Kopie aller Bewegungen von Max. BEHALTEN nennt, was dort laufen kann; alles
andere fällt weg. Fehlt eine Bewegung, überspringt das Spiel sie (CQFigur.hat_animation), die Zeile kommt trotzdem.

Nimmt die Zellen aus dem vorhandenen Blatt (einzeln nachgezogene Gesten bleiben so erhalten) und lässt sich beliebig
oft wiederholen. Gelaufen am 24.12.2026 (PR 177). Nach einem Merge, der das alte große Blatt zurückbringt, neu starten.
Danach python3 tools/mund_kurve.py (Mundstufen hängen an den Zellnummern) und python3 tools/alles_pruefen.py.

Aufruf: python3 tools/nacharbeit/r6_kaesemann_klein.py [--zeigen]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
JP, PP = R / "game/daten/figuren/max_kaesemann.json", R / "game/grafik/figuren/max_kaesemann.png"
BEHALTEN = [
    "idle", "walk", "gehen_vorn", "gehen_hinten", "talk", "talk_hand",
    "aufheben", "benutzen", "zeigen", "schulterzucken",       # Spiel.max_geste, _nehmen, ersatz
    "kopf_kratzen", "gaehnen",                                # Warten (CQGestenEinsatz.WARTEN) und ersatz
    "fernbedienung_druecken", "suchlauf",                     # Umschalten: Maske fällt erst danach (W4_FERN_MAX_0280)
    "lichtroehre_schwingen", "erstarren",                     # W4_KAPI_MAX_0590, W4_WERB_MAX_0040
    "heldenpose", "erklaeren", "werfen", "maske_ab",          # eigene Gesten des Käsemanns
]
SPALTEN = 20


def klein(d, bild):
    """Liefert (Daten, Blatt) nur mit BEHALTEN, dicht gepackt."""
    w, h = d["bild"]
    alt_sp = int(d.get("spalten", 0)) or 10 ** 6
    fehlt = [n for n in BEHALTEN if n not in d["animationen"]]
    if fehlt:
        sys.exit(f"max_kaesemann: es fehlen {', '.join(fehlt)}")
    zellen, anim = [], {}
    for name in BEHALTEN:
        a = d["animationen"][name]
        anim[name] = dict(a, von=len(zellen))
        for i in range(int(a["bilder"])):
            r, c = divmod(int(a["von"]) + i, alt_sp)
            zellen.append(bild[r * h:(r + 1) * h, c * w:(c + 1) * w])
    blatt = np.zeros(((len(zellen) + SPALTEN - 1) // SPALTEN * h, SPALTEN * w, 4), np.uint8)
    for k, z in enumerate(zellen):
        r, c = divmod(k, SPALTEN)
        blatt[r * h:(r + 1) * h, c * w:(c + 1) * w] = z
    return dict(d, spalten=SPALTEN, animationen=anim), blatt


def main():
    d = json.loads(JP.read_text(encoding="utf-8"))
    bild = np.asarray(Image.open(PP).convert("RGBA"))
    weg = [n for n in d["animationen"] if n not in BEHALTEN]
    print(f"{len(d['animationen'])} Bewegungen, {len(weg)} fallen weg: {', '.join(weg)}")
    if "--zeigen" in sys.argv:
        return
    neu, blatt = klein(d, bild)
    Image.fromarray(blatt).save(PP)
    JP.write_text(json.dumps(neu, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{bild.shape[1]}×{bild.shape[0]} → {blatt.shape[1]}×{blatt.shape[0]}")


if __name__ == "__main__":
    main()
