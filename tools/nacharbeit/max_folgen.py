"""Max: Abfolgen und kleine Ausrichtungen aus den Prüffunden (12.12.2026), am aktuellen Bogen (nach max_vorngang.py).

Wiederholbar: Abfolgen werden fest gesetzt, Ausrichtungen nur verschoben, solange ein Versatz gemessen wird.
  Nr 805 tippen: statt 20 Takten in Bild 2 kurze Anschläge 2/1 im Wechsel, letzter Anschlag kurz, dann zu 0.
  Nr 809 katapult: nach dem Scheitel (12) Schluss, kein Auf und Ab der gleichen Zeichnung mehr.
  Nr 810 sneaker: Sitzpunkt von Bild 4 auf Bild 3 ausgerichtet; vor 5 einmal Bild 2 (Hände am Schuh am Fuß).
Aufruf: python3 tools/nacharbeit/max_folgen.py, danach python3 tools/schritt.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
FOLGEN = {
    "tippen": [0, 0, 0, 1, 1, 2, 2, 1, 2, 2, 1, 1, 2, 2, 1, 2, 2, 2, 1, 1, 2, 2, 1, 2, 1, 1, 0, 0, 0],
    "katapult": [0, 0, 0, 1, 1, 2, 3, 4, 5, 6, 6, 7, 8, 9, 10, 11, 12],
    # Nr 806: endet kniend mit Pixel auf dem Kopf; Max' Ruhebild und Pixels Absprung (welt_2.gd) kommen im selben Bild
    "aufrappeln": [1, 1, 2, 2, 2, 2, 2, 2],
    "sneaker": [1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 3, 3, 3, 4, 4, 3, 3, 2, 2, 5, 5, 5, 5, 5, 1, 1],
}


def main():
    pj = R / "game/daten/figuren/max.json"
    pp = R / "game/grafik/figuren/max.png"
    d = json.loads(pj.read_text(encoding="utf-8"))
    for an, folge in FOLGEN.items():
        d["animationen"][an]["folge"] = folge
    im = np.asarray(Image.open(pp).convert("RGBA")).copy()
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)

    def zelle(an, i):
        k = d["animationen"][an]["von"] + i
        return (k // sp) * h, (k % sp) * w

    # Sitzpunkt: unterste 24 Zeilen der Figur (Gesäß, Beine am Boden), waagerecht per Überlappung ausrichten
    y3, x3 = zelle("sneaker", 3)
    y4, x4 = zelle("sneaker", 4)
    a3 = im[y3:y3 + h, x3:x3 + w, 3] > 0
    a4 = im[y4:y4 + h, x4:x4 + w, 3] > 0
    unten = np.nonzero(a3.any(1))[0].max()
    z3, z4 = a3[unten - 24:unten + 1], a4[unten - 24:unten + 1]
    best = max(range(-12, 13), key=lambda dx: (np.roll(z4, dx, 1) & z3).sum())
    if best:
        c = im[y4:y4 + h, x4:x4 + w].copy()
        im[y4:y4 + h, x4:x4 + w] = np.roll(c, best, 1)
        Image.fromarray(im).save(pp, optimize=True)
        print("sneaker Bild 4 um", best, "px verschoben")
    pj.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
