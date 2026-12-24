"""Glücksrad-Studio: die Kiste vor dem Rad nach hinten an die Wand schieben (Sebastian 24.12.2026: „solange die kiste
in keinen gesprächen erwähnt wird, kannst du sie nach hinten schieben“). Sie stand mitten im Weg zwischen Pult und
Rad (Boden x 211–286, y 279–314); Gerd geht jetzt vor rad_drehen ans Rad (welt_4.gd, _gerd_ans_rad). Kein Text
und keine Klickfläche nennt sie.

Ablauf: aus dem alten Stand (quellen/stufe_c/w4_bg_gluecksrad_v01_vor_kiste.png) die Kiste samt Schlagschatten
herausnehmen und den Boden in seinen Farben schließen (hinteres Band b4706e bis Zeile 282, Kante wie daneben,
darunter Bühnenboden eecec1; die Publikumsköpfe bleiben). Die Kiste kommt auf 0,95 verkleinert (weiter hinten)
mit der Unterkante auf Zeile 292 (Sebastian: „etwas weiter nach vorne“) nach hinten, rechts unter dem Rad, ohne Rad und Radfuß zu berühren.
Aufruf: python3 tools/nacharbeit/gluecksrad_kiste.py   (danach gluecksrad_scheibe.py)
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
QUELLE = R / "tools/nacharbeit/quellen/stufe_c/w4_bg_gluecksrad_v01_vor_kiste.png"
ZIEL = R / "game/grafik/hintergruende/w4_bg_gluecksrad_v01.png"
KISTE = (210, 277, 288, 315)           # x0, y0, x1, y1 (exklusiv) um die Kiste
SCHATTEN = (182, 284, 215, 318)        # Schlagschatten links unten
PUBLIKUM = [(11, 4, 13), (11, 5, 13), (16, 3, 17)]
BODEN, BAND = (238, 206, 193), (180, 112, 110)
SKALA = 0.95
SCHATTEN_FARBE = (165, 103, 137)
NEU_UNTEN, NEU_LINKS = 292, 219


def _dunkel(px):
    """Publikumsköpfe: große, fast schwarze Flächen (dünne dunkle Striche gehören zur Kiste)."""
    m = np.zeros(px.shape[:2], bool)
    for f in PUBLIKUM:
        m |= (px == f).all(-1)
    lab, n = ndimage.label(m)
    gross = [i for i in range(1, n + 1) if (lab == i).sum() >= 40]
    return np.isin(lab, gross)


def _lichtkante(x):
    """Unterkante des Scheinwerferkegels auf dem Boden (darunter Farbe BAND), unter der Kiste zwischen den
    gemessenen Stellen x 206 (Zeile 312) und x 290 (Zeile 321) gerade verbunden."""
    if x <= 206:
        return 311
    return round(312 + (min(x, 290) - 206) * (321 - 312) / (290 - 206))


def _boden(y, x, kante):
    if y <= 282:
        return BAND
    if y == 283:
        return tuple(kante[:3])
    return BODEN if y < _lichtkante(x) else BAND


def main():
    a = np.asarray(Image.open(QUELLE).convert("RGBA")).copy()
    x0, y0, x1, y1 = KISTE
    teil = a[y0:y1, x0:x1].copy()
    rgb = teil[..., :3]
    boden = (rgb == BODEN).all(-1)
    maske = ~boden & ~_dunkel(a[..., :3])[y0:y1, x0:x1]
    maske[y1 - y0 - 1:, :] &= ~(rgb[y1 - y0 - 1:] == BAND).all(-1)
    # die Ecke oben links (Boden-Band hinter der Kiste) gehört nicht dazu
    maske[:4, :12] &= ~(rgb[:4, :12] == BAND).all(-1)
    kante = a[283, 292].copy()
    weg = maske.copy()   # diese Pixel werden zu Boden; die Ergänzung unten gilt nur für die verschobene Kiste
    # Ein Publikumskopf verdeckte die Unterkante der Kiste (x ~237–267 ab Zeile 306): dort die Spalten der
    # Vorderseite aus einer freien Spalte (x 225) ergänzen, damit die Kiste an der Wand ganz ist.
    vorlage = teil[:, 225 - x0].copy()
    for x in range(228, 283):
        for y in range(306, 314):
            if not maske[y - y0, x - x0]:
                teil[y - y0, x - x0] = vorlage[y - y0]
                maske[y - y0, x - x0] = vorlage[y - y0, 3] > 0
    for y in range(y0, y1):
        for x in range(x0, x1):
            if weg[y - y0, x - x0]:
                a[y, x, :3] = _boden(y, x, kante)
    sx0, sy0, sx1, sy1 = SCHATTEN
    s = a[sy0:sy1, sx0:sx1]
    sm = ~(s[..., :3] == BODEN).all(-1) & ~_dunkel(a[..., :3])[sy0:sy1, sx0:sx1]
    sm[:6] = False   # oben liegt noch der Radfuß
    for y, x in zip(*np.nonzero(sm)):
        s[y, x, :3] = _boden(sy0 + y, sx0 + x, kante)
    # Kiste verkleinert an die Wand
    k = Image.fromarray(np.where(maske[..., None], teil, 0).astype(np.uint8))
    k = np.asarray(k.resize((round(k.width * SKALA), round(k.height * SKALA)), Image.NEAREST))
    ys = np.nonzero(k[..., 3].any(1))[0]
    oben = NEU_UNTEN - int(ys[-1])
    for y in range(k.shape[0]):
        for x in range(k.shape[1]):
            if k[y, x, 3]:
                a[oben + y, NEU_LINKS + x] = k[y, x]
    # Schlagschatten links neben der Kiste wie vorher (Licht von rechts): nur auf hellem Bühnenboden
    unten = oben + int(ys[-1])
    for y in range(unten - 12, unten + 1):
        for x in range(NEU_LINKS - 4 - (unten - y) // 2, NEU_LINKS + 1):
            if (a[y, x, :3] == BODEN).all():
                a[y, x, :3] = SCHATTEN_FARBE
    Image.fromarray(a).save(ZIEL)
    print("Kiste neu bei", NEU_LINKS, oben, k.shape[1], k.shape[0])


if __name__ == "__main__":
    main()
