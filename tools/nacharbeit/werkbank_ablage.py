"""Kleine Sprites der Mitbringsel für die Werkbank im Dachboden (PF-G06, Aseprite-Durchgang 4. Dezember 2026).

Der Gemini-Bogen PF-G06 (Eierkarton, Papiertüte, Zelle auf der Werkbank) ergibt verkleinert nur Farbflecken. Die
Inventarbilder (Drachenei, goldener Sack, glühende Energiezelle, je 42 px hoch) sind schon Pixelkunst; sie werden
auf 14 px Höhe gebracht (Mittelwert je Feld), ins warme Dämmerlicht des Dachbodens gezogen, auf 6 Farben gebracht, mit 1 px Umriss in der
dunkelsten Raumfarbe versehen und bekommen unten eine Zeile Kontaktschatten. room_dachboden.gd legt sie nach
der Übergabe auf die Werkbank und zeigt sie in jedem späteren Zwischenspiel wieder.

Aufruf: python3 tools/nacharbeit/werkbank_ablage.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
G = R / "game/grafik"
HOEHE = 14
DAEMMER = np.array([0.82, 0.76, 0.68])   # warmes, gedämpftes Licht wie auf der Werkbank
QUELLEN = {"drachenei": "drachenei", "goldener_sack": "goldener_sack", "energiezelle": "energiezelle_gluehend"}

bg = np.asarray(Image.open(G / "hintergruende/w0_bg_dachboden_v03.png").convert("RGB")).reshape(-1, 3)
palette = np.unique(bg, axis=0).astype(int)
umriss = palette[palette.sum(1).argmin()]

for ziel, quelle in QUELLEN.items():
    im = Image.open(G / f"gegenstaende/{quelle}.png").convert("RGBA")
    ys, xs = np.nonzero(np.asarray(im)[..., 3] > 0)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    w = max(1, round(im.width * HOEHE / im.height))
    k = np.asarray(im.resize((w, HOEHE), Image.BOX)).astype(int)
    voll = k[..., 3] > 110
    # eigene Farben behalten (Gold, Glühen), aber ins Dämmerlicht des Dachbodens ziehen und auf 6 Farben bringen
    rgb = Image.fromarray(np.clip(k[..., :3] * DAEMMER, 0, 255).astype(np.uint8))
    rgb = np.asarray(rgb.quantize(6, method=Image.Quantize.MEDIANCUT).convert("RGB"))
    o = np.zeros((HOEHE + 3, w + 2, 4), np.uint8)
    o[1:HOEHE + 1, 1:w + 1, :3] = rgb
    o[1:HOEHE + 1, 1:w + 1, 3] = np.where(voll, 255, 0)
    vol = o[..., 3] > 0
    rand = ndimage.binary_dilation(vol) & ~vol
    rand[HOEHE + 1:] = False
    o[rand, :3] = umriss
    o[rand, 3] = 255
    # Kontaktschatten: halbdunkle Zeile unter dem Fuß
    unten = np.nonzero(vol.any(1))[0].max()
    sx = np.nonzero(vol[unten])[0]
    o[unten + 2, sx.min():sx.max() + 2] = (*umriss, 110)
    Image.fromarray(o).save(G / f"props/werkbank_{ziel}.png")
    print(ziel, o.shape[1], o.shape[0])
