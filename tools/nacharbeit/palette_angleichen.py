"""Bewegung auf die Farben des Ruhebilds bringen (Animationsprüfung 10. Dezember 2026).

Schwarze Katze `walk` (370 Farben statt 11 im Stand, Gemini-Rohfarben) und Goblin `pickel` (24 Farben, dunkler als
der Stand) wichen in den Farben vom Stand ab; beim Wechsel zwischen Stand und Bewegung flackerte die Figur. Jedes
sichtbare Pixel bekommt die nächste Farbe aus der Palette der Ruhebilder (Abstand im RGB-Raum, nach Helligkeit
gewichtet); Akzentfarben, die im Stand fehlen (Augenleuchten), bleiben. Halbtransparente Kanten werden voll deckend oder leer (Schwelle 128), wie im übrigen Sheet.
Wiederholbar: ein zweiter Lauf ändert nichts.

Aufruf: python3 tools/nacharbeit/palette_angleichen.py FIGUR BEWEGUNG [FIGUR BEWEGUNG …]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

SPIEL = Path(__file__).resolve().parents[2] / "game"
FREMD = 45  # gewichteter Abstand, ab dem eine Farbe als eigener Akzent gilt und bleibt


def angleichen(fid, anim):
    d = json.loads((SPIEL / "daten" / "figuren" / f"{fid}.json").read_text(encoding="utf-8"))
    w, h = d["bild"]
    pfad = SPIEL / "grafik" / "figuren" / f"{fid}.png"
    im = np.array(Image.open(pfad).convert("RGBA"))
    spalten = d.get("spalten", im.shape[1] // w)

    def zelle(i):
        return (slice((i // spalten) * h, (i // spalten) * h + h), slice((i % spalten) * w, (i % spalten) * w + w))

    A = d["animationen"]
    ruhe = [im[zelle(i)] for i in range(A["idle"]["von"], A["idle"]["von"] + A["idle"]["bilder"])]
    palette = np.unique(np.concatenate([r[r[..., 3] > 128][:, :3] for r in ruhe]), axis=0).astype(float)
    gewicht = np.array([0.3, 0.59, 0.11]) ** 0.5
    geaendert = 0
    a = A[anim]
    for i in range(a["von"], a["von"] + a["bilder"]):
        c = im[zelle(i)].copy()
        sicht = c[..., 3] > 128
        px = c[sicht][:, :3].astype(float)
        abstand = (((px[:, None, :] - palette[None, :, :]) * gewicht) ** 2).sum(2)
        neu = palette[abstand.argmin(1)].astype(np.uint8)
        # Farben, die im Stand gar nicht vorkommen (Augenleuchten der Katze), bleiben
        fremd = abstand.min(1) > FREMD ** 2
        neu[fremd] = px[fremd].astype(np.uint8)
        vorher = c.copy()
        c[sicht, :3] = neu
        c[sicht, 3] = 255
        c[~sicht] = 0
        geaendert += int((c != vorher).any(2).sum())
        im[zelle(i)] = c
    Image.fromarray(im).save(pfad)
    return f"{fid} {anim}: {len(palette)} Farben aus dem Stand, {geaendert} Pixel geändert"


def main():
    args = sys.argv[1:]
    if not args or len(args) % 2:
        print(__doc__)
        return 1
    for fid, anim in zip(args[::2], args[1::2]):
        print(angleichen(fid, anim))
    return 0


if __name__ == "__main__":
    sys.exit(main())
