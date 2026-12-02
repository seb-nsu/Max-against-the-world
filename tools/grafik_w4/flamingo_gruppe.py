"""Flamingo-Gruppe: die Posen des Einzel-Flamingos (Bogen W4-T02) beim vorderen, rechten Flamingo der Dreiergruppe
einsetzen. Das Spiel-Sprite zeigt drei Flamingos in einem Bild; Gemini malt im Posenbogen nur einen.

Pose 1 (Hals gebeugt, tuscheln) gespiegelt: Der rechte Flamingo beugt sich zum mittleren. Pose 2 (aufrecht, „oh!“)
nicht gespiegelt. Der alte rechte Flamingo wird vorher gelöscht (alles rechts von x 57, oben erst ab x 66, dort steckt
der Schnabel des mittleren), das Bein der neuen Pose steht auf dem alten Bein (x 72).

Aufruf nach bew_w4.py (posen_quellen.txt, Zeile flamingos t02): python3 tools/grafik_w4/flamingo_gruppe.py <arbeit>
Überschreibt <arbeit>/flamingos/bewegungen/flamingos_t02.png (Zellen R, 1, 2).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

BEIN = 72
pfad = Path(sys.argv[1]) / "flamingos" / "bewegungen" / "flamingos_t02.png"
a = np.asarray(Image.open(pfad).convert("RGBA")).copy()
W, H = a.shape[1] // 3, a.shape[0]
grund = a[:, :W].copy()
grund[20:, 57:, 3] = 0
grund[:20, 66:, 3] = 0
grund[grund[..., 3] == 0] = 0
for k, spiegeln in ((1, True), (2, False)):
    p = a[:, k * W:(k + 1) * W].copy()
    if spiegeln:
        p = p[:, ::-1]
    unten = p[H - 25:H - 8, :, 3] > 0
    bein = int(round(np.mean([x for x in range(W) if unten[:, x].sum() > 12])))
    dx = BEIN - bein
    z = grund.copy()
    for y, x in zip(*np.nonzero(p[..., 3] > 0)):
        if 0 <= x + dx < W:
            z[y, x + dx] = p[y, x]
    a[:, k * W:(k + 1) * W] = z
Image.fromarray(a).save(pfad)
print("Flamingo-Gruppe", pfad)
