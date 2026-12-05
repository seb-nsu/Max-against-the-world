"""Fledermann kopfüber: Reste des Freistellens weg, Stiefel wieder an den Beinen (Codex-Tiefenreview 05.12.2026, E4).

- Unter dem Kopf stand in allen zwölf Bildern ein loses Rechteck in Hautfarbe (im Bogen der Hemdkragen, beim
  Umrechnen vom Kopf getrennt; etwa 20 × 17 Pixel). Lose Teile unterhalb von 150 Pixeln, die kleiner als 600 Pixel
  sind und nichts berühren, werden durchsichtig.
- In reden_finger und laken_werfen (W4-Posenbogen) hingen die Stiefelspitzen oben ohne Verbindung über den Beinen
  (Lücke von vier Zeilen). Die Lücke wird mit der untersten Stiefelzeile aufgefüllt, die Stiefel bleiben, wo sie sind.

Läuft auf dem fertigen Blatt und ist wiederholbar (ein zweiter Lauf ändert nichts). Nach reden_ruhe.py oder
gesten_w4.py für fledermann_kopfueber erneut ausführen.

Aufruf: python3 tools/nacharbeit/fledermann_kopfueber.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
BLATT = R / "game/grafik/figuren/fledermann_kopfueber.png"
d = json.loads((R / "game/daten/figuren/fledermann_kopfueber.json").read_text(encoding="utf-8"))
W, H = d["bild"]
a = np.asarray(Image.open(BLATT).convert("RGBA")).copy()
geaendert = 0
for i in range(a.shape[1] // W):
    z = a[:, i * W:(i + 1) * W]
    lab, n = ndimage.label(z[..., 3] > 0, np.ones((3, 3)))
    if n < 2:
        continue
    groesse = ndimage.sum(z[..., 3] > 0, lab, range(1, n + 1))
    haupt = int(np.argmax(groesse)) + 1
    for k, sl in enumerate(ndimage.find_objects(lab), 1):
        if k == haupt:
            continue
        if sl[0].start >= 150 and groesse[k - 1] < 600:   # Kragenrest unter dem Kopf
            z[lab == k] = 0
            geaendert += 1
        elif sl[0].start < 6 and sl[0].stop < 20:   # Stiefel oben, getrennt von den Beinen
            unten = sl[0].stop - 1
            ys = np.nonzero((lab[:, sl[1]] == haupt).any(1))[0]
            beine = ys.min()
            zeile = z[unten].copy()
            zeile[lab[unten] != k] = 0
            for y in range(unten + 1, beine):
                maske = zeile[..., 3] > 0
                z[y][maske] = zeile[maske]
            geaendert += 1
Image.fromarray(a).save(BLATT)
print(f"fledermann_kopfueber: {geaendert} Stellen geändert")
