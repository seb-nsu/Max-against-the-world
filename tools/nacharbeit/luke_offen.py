"""Offene Bodenluke im Finale-Dachboden (PF-G12, 4. Dezember 2026).

Gemini hat den Finale-Dachboden nach dem letzten Rätsel (w0_bg_dachboden_finale2_v01) mit offener Luke neu gemalt
(Quelle: quellen/PF-G12_luke_offen_gemini.png, 1376 × 768). Eingesetzt wird nur die geänderte Stelle: das Rechteck
um Luke und Deckel, auf 640 × 360 verkleinert und auf die Farben des Grundbilds an dieser Stelle gerundet.

- ambiente/finale_luke_offen.png: Luke offen mit Deckel und Treppe, liegt ab Oma-Auftritt über dem Hintergrund
- ambiente/finale_luke_vorderkante.png: nur der Boden vor der Öffnung; liegt kurz über Oma, während sie die
  Treppe hochsteigt, damit sie aus dem Loch auftaucht

Lage im Raum: linke obere Ecken in finale.gd (LUKE_OFFEN_ECKE, LUKE_KANTE_ECKE). Aufruf: python3 tools/nacharbeit/luke_offen.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
QUELLE = R / "tools/nacharbeit/quellen/PF-G12_luke_offen_gemini.png"
GRUND = R / "game/grafik/hintergruende/w0_bg_dachboden_finale2_v01.png"
X0, Y0, X1, Y1 = 404, 196, 632, 336          # Rechteck der Änderung im Raum
KANTE = 329                                   # Vorderkante der Öffnung (erste Bodenzeile davor)
OEFFNUNG = (468, 600)                         # x-Bereich der Öffnung


def runden(bild, palette):
    a = bild.reshape(-1, 3)[:, None, :]
    i = np.abs(a - palette[None]).sum(-1).argmin(1)
    return palette[i].reshape(bild.shape)


neu = np.asarray(Image.open(QUELLE).convert("RGB").resize((640, 360), Image.BOX)).astype(int)
alt = np.asarray(Image.open(GRUND).convert("RGB")).astype(int)
pal = np.unique(alt[150:360, 300:640].reshape(-1, 3), axis=0)
stueck = runden(neu[Y0:Y1, X0:X1], pal)
# Ränder weich anschließen: wo das neue Bild am Rand kaum abweicht, das alte Pixel behalten
d = np.abs(stueck - alt[Y0:Y1, X0:X1]).sum(-1)
rand = np.zeros_like(d, bool)
rand[:4], rand[-4:], rand[:, :4], rand[:, -4:] = True, True, True, True
stueck[rand & (d < 60)] = alt[Y0:Y1, X0:X1][rand & (d < 60)]
rgba = np.dstack([stueck, np.full(d.shape, 255)]).astype(np.uint8)
Image.fromarray(rgba).save(R / "game/grafik/ambiente/finale_luke_offen.png")
ganz = alt.copy()
ganz[Y0:Y1, X0:X1] = stueck
vx0, vx1 = 490, 558   # Boden vor der Öffnung bis zum Bildrand, nur so breit wie Oma (Opa steht links daneben)
vorn = ganz[KANTE:360, vx0:vx1]
Image.fromarray(np.dstack([vorn, np.full(vorn.shape[:2], 255)]).astype(np.uint8)).save(
    R / "game/grafik/ambiente/finale_luke_vorderkante.png")
print("Vorderkante ab", (vx0, KANTE))
print("Luke", X1 - X0, "x", Y1 - Y0, "Mitte", ((X0 + X1) / 2, (Y0 + Y1) / 2))
