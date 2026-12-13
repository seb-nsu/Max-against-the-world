"""Max: Abfolgen und kleine Ausrichtungen aus den Prüffunden (12.12.2026), am aktuellen Bogen (nach max_vorngang.py).

Wiederholbar: Abfolgen werden fest gesetzt, Ausrichtungen nur verschoben, solange ein Versatz gemessen wird.
  Nr 805 tippen: statt 20 Takten in Bild 2 kurze Anschläge 2/1 im Wechsel, letzter Anschlag kurz, dann zu 0.
  Nr 809 katapult: nach dem Scheitel (12) Schluss, kein Auf und Ab der gleichen Zeichnung mehr.
  Nr 810 sneaker: Sitzpunkt von Bild 4 auf Bild 3 ausgerichtet; vor 5 einmal Bild 2 (Hände am Schuh am Fuß).
  Nr 803 hexenschuss_gehen: in Bild 4 bis 7 tauschen nahes und fernes Bein die Farben (Jeans, Schuh, Sohle, Umriss),
    damit im zweiten weiten Schritt (Bild 5) das andere Bein führt; nur solange in Bild 5 der vordere Schuh hell ist.
  Nr 804 heisser_sand: Bild 5 und 6 (in der Folge immer nach 3/4) zeigen die Beine gespiegelt (Achse x 191,5,
    ab Zeile 100), damit im Wechsel das andere Knie hochgeht; nur solange der gehobene Fuß noch rechts steht.
  Nr 811 fernbedienung_schuetteln: die Hand mit dem Gerät kippt im Halten zweimal hin und her (Bild 2: 12 Grad zum
    Kopf, Bild 3: 10 Grad weg, Drehpunkt Handgelenk); die Animation zieht dafür an das Blattende (freie Zellen).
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
    if beine_tauschen(im, d, zelle):
        Image.fromarray(im).save(pp, optimize=True)
        print("hexenschuss_gehen Bild 4-7: Beine getauscht")
    if fernbedienung(im, d, zelle):
        Image.fromarray(im).save(pp, optimize=True)
        print("fernbedienung_schuetteln: zwei Kippbilder am Blattende")
    if sand_beine(im, d, zelle):
        Image.fromarray(im).save(pp, optimize=True)
        print("heisser_sand Bild 5-6: Beine gespiegelt")
    pj.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


NAH = [(18, 78, 137), (228, 59, 68), (90, 105, 136), (38, 43, 68)]
FERN = [(10, 46, 82), (136, 35, 40), (54, 63, 81), (22, 25, 40)]


def _gleich(z, col):
    return np.all(z[..., :3] == col, -1)


def beine_tauschen(im, d, zelle):
    from scipy import ndimage
    w, h = d["bild"]
    y5, x5 = zelle("hexenschuss_gehen", 5)
    c5 = im[y5:y5 + h, x5:x5 + w]
    rot_nah, rot_fern = np.nonzero(_gleich(c5, NAH[1]))[1], np.nonzero(_gleich(c5, FERN[1]))[1]
    if not len(rot_nah) or not len(rot_fern) or rot_nah.max() < rot_fern.max():
        return False                                # schon getauscht
    for i in range(4, 8):
        y, x = zelle("hexenschuss_gehen", i)
        c = im[y:y + h, x:x + w]
        zeilen = np.nonzero(_gleich(c, (58, 68, 102)).sum(1) > 10)[0]
        saum = int(zeilen.max()) + 1 if len(zeilen) else 130
        z = c[saum:]
        m_nah = np.zeros(z.shape[:2], bool)
        m_fern = np.zeros(z.shape[:2], bool)
        for a_, b_ in zip(NAH[:3], FERN[:3]):
            m_nah |= _gleich(z, a_)
            m_fern |= _gleich(z, b_)
        um_nah = _gleich(z, NAH[3]) & ndimage.binary_dilation(m_nah, np.ones((3, 3)))
        um_fern = _gleich(z, FERN[3]) & ndimage.binary_dilation(m_fern, np.ones((3, 3)))
        neu = z.copy()
        for a_, b_ in zip(NAH[:3], FERN[:3]):
            neu[_gleich(z, a_), :3] = b_
            neu[_gleich(z, b_), :3] = a_
        neu[um_nah, :3] = FERN[3]
        neu[um_fern, :3] = NAH[3]
        c[saum:] = neu
    return True


def fernbedienung(im, d, zelle):
    a = d["animationen"]["fernbedienung_schuetteln"]
    if a["bilder"] != 2:
        return False
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    frei = max(v["von"] + v["bilder"] for v in d["animationen"].values())
    if frei + 4 > sp * (im.shape[0] // h):
        raise SystemExit("fernbedienung_schuetteln: kein Platz am Blattende")
    alt = [im[y:y + h, x:x + w].copy() for y, x in (zelle("fernbedienung_schuetteln", i) for i in range(2))]

    def drehe(c, grad, box=(226, 30, 246, 56), piv=(232, 55), z=8):
        x0, y0, x1, y1 = box
        reg = np.zeros_like(c)
        reg[y0:y1, x0:x1] = c[y0:y1, x0:x1]
        n = c.copy()
        n[y0:y1, x0:x1] = 0
        g = Image.fromarray(reg).resize((w * z, h * z), Image.NEAREST).rotate(
            grad, resample=Image.NEAREST, center=(piv[0] * z + z // 2, piv[1] * z + z // 2))
        r = np.asarray(g)[z // 2::z, z // 2::z]
        m = r[..., 3] > 0
        n[m] = r[m]
        return n

    a["von"], a["bilder"] = frei, 4
    a["folge"] = [0, 0, 1, 2, 1, 3, 1, 0, 0]      # Haltezeit wie vorher 5 Takte (550 ms), darin zweimal gekippt
    for i, c in enumerate([alt[0], alt[1], drehe(alt[1], 12), drehe(alt[1], -10)]):
        y, x = zelle("fernbedienung_schuetteln", i)
        im[y:y + h, x:x + w] = c
    return True


def sand_beine(im, d, zelle, achse=191.5, ab=100):
    w, h = d["bild"]
    geaendert = False
    for i in (5, 6):
        y, x = zelle("heisser_sand", i)
        c = im[y:y + h, x:x + w]
        if not c[140:152, 210:, 3].any():
            continue                                    # schon gespiegelt
        reg = c[ab:].copy()
        c[ab:] = 0
        for xx in range(w):
            x2 = int(round(2 * achse - xx))
            if 0 <= x2 < w:
                c[ab:, x2] = reg[:, xx]
        geaendert = True
    return geaendert


if __name__ == "__main__":
    main()
