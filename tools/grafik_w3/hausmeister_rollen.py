"""Roll-Streifen des Hausmeisters (W3-B30) aus dem korrigierten Stand (Mopp am Boden, gelbes Auge sichtbar).

Gleiche Bewegung wie bisher in effekte_bild.py (Rumpf wippt um ein Pixel, Räder bleiben stehen), aber aus Bild 0
des Spiel-Blatts game/grafik/figuren/hausmeister.png. So stimmen Mopp und Größe mit der Figur überein (die Szene
skaliert den Streifen mit der Figur; der alte Streifen war aus dem kleineren Erststand und hatte den Mopp oben).
Aufruf: py -3 tools/grafik_w3/hausmeister_rollen.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

W = Path(__file__).resolve().parents[2]
blatt = np.asarray(Image.open(W / "game/grafik/figuren/hausmeister.png").convert("RGBA"))
bw, bh = json.loads((W / "game/daten/figuren/hausmeister.json").read_text(encoding="utf-8"))["bild"]
st = blatt[:bh, :bw]
zeilen = np.nonzero(st[..., 3].any(1))[0]
unten = int(zeilen.max()) + 1
RAD = 14                                   # untere Zeilen (Räder) bleiben stehen
rad_ab = unten - RAD
bilder = []
# Sebastian 03.12.: Beim Wippen stand die Hose über den Rädern ab (Spalt). Der Rumpf bleibt jetzt stehen;
# stattdessen drehen sich die Räder: jedes zweite Bild zeigt den Radblock waagerecht gespiegelt (die
# Speichen-Markierung kippt, das liest sich als Drehen). Radblock: die untersten Zeilen ohne Bodenlinie,
# Spalten der Räder aus der Zeile kurz über dem Boden.
RAD_Y0, RAD_Y1 = unten - 12, unten - 1
zeile = st[unten - 6, :, 3] > 0
links = int(np.argmax(zeile))
rechts = links
while rechts + 1 < bw and zeile[rechts + 1]:
    rechts += 1
for i in range(6):
    f = st.copy()
    if i % 2:
        block = st[RAD_Y0:RAD_Y1, links:rechts + 1]
        f[RAD_Y0:RAD_Y1, links:rechts + 1] = np.where(block[..., 3:4] > 0, block[:, ::-1], 0)
        # Umriss bleibt der des Stands: nur Pixel innerhalb der Radfläche tauschen
        aussen = block[..., 3] == 0
        f[RAD_Y0:RAD_Y1, links:rechts + 1][aussen] = 0
    bilder.append(f)
Image.fromarray(np.concatenate(bilder, 1)).save(W / "game/grafik/ambiente/w3_hausmeister_rollen.png")
print("w3_hausmeister_rollen", len(bilder), "Bilder", bw, "x", bh)
