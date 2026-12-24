"""Max-Funde aus dem Fable-Review vom 23.12.2026 (Kapitel 4, R6-AN-205 bis 208) am Blatt max.png beheben.

Arbeitet auf dem aktuellen Blatt und ist wiederholbar (ein zweiter Lauf ändert nichts). max.png ändern auch die
offenen Max-PRs (149, 158–160, 170, 171). Nach deren Merge das Skript einfach erneut laufen lassen.

- R6-AN-205 melken: Gesicht flackerte (Grinsen, Zähne, Profil, Schnurrbart-Fleck). Das Gesicht aus Zelle 0 sitzt
  jetzt in den Zellen 4–7 (Hocke, Hände am Euter), die Schleife läuft nur noch über diese vier Zellen.
- R6-AN-206 teig_gesicht: In den Haltezellen 6–22 ist der Kopf wieder der Stand-Kopf (Auge, Profil), darüber eine
  Teigschicht in eigenen Teigtönen (aus effekt_teig, heller als die Haare). Die Schicht hat PixelLab
  (inpaint_image_pro_flash) gezeichnet; sie steht als Raster in TEIG_RASTER, damit der Lauf ohne Netz geht.
  Folge auf 10 Bilder gekürzt.
- R6-AN-207 diskus: In den Zellen 4–6 war der Diskus ein halb so langes Oval. Jetzt so lang wie in Zelle 3.
- R6-AN-208 benutzen, gaehnen, kochloeffel, suchlauf, hinsetzen: Beine, Hosenaufschlag und Schuhe aus dem Stand
  (Zeilen ab 151 aus idle 0, darüber das Hosenbein des Stands bis zum Pulli-Saum). Hand und Gegenstand vor den
  Beinen bleiben.

Aufruf: python3 tools/nacharbeit/r6_max.py
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
FARBE = {
    "j": (18, 78, 137), "r": (228, 59, 68), "s": (232, 183, 150), "g": (90, 105, 136), "#": (24, 20, 37),
    "o": (38, 43, 68), "m": (58, 68, 102), "W": (255, 255, 255),
}


class Blatt:
    def __init__(self, fid):
        self.pj = R / f"game/daten/figuren/{fid}.json"
        self.pp = R / f"game/grafik/figuren/{fid}.png"
        self.d = json.loads(self.pj.read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.a = np.asarray(Image.open(self.pp).convert("RGBA")).copy()
        self.sp = self.d.get("spalten") or self.a.shape[1] // self.W
        self.png_neu = False
        self.json_neu = False

    def anim(self, name):
        return self.d["animationen"][name]

    def zelle(self, i):
        y, x = (i // self.sp) * self.H, (i % self.sp) * self.W
        return self.a[y:y + self.H, x:x + self.W]

    def setzen(self, i, neu):
        z = self.zelle(i)
        if not np.array_equal(z, neu):
            z[...] = neu
            self.png_neu = True

    def folge(self, name, folge):
        an = self.anim(name)
        if an.get("folge") != folge:
            an["folge"] = folge
            self.json_neu = True

    def speichern(self):
        if self.png_neu:
            Image.fromarray(self.a).save(self.pp)
        if self.json_neu:
            self.pj.write_text(json.dumps(self.d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return self.png_neu or self.json_neu


def ist(c, *namen):
    m = np.zeros(c.shape[:2], bool)
    for n in namen:
        m |= (c[..., 3] > 0) & (np.abs(c[..., :3].astype(int) - FARBE[n]).sum(2) < 4)
    return m


def _verschieben(x, dy, dx):
    return np.roll(np.roll(x, dy, 0), dx, 1)


# ------------------------------------------------------------------------------------------------ Köpfe
def _haar(c):
    r, g, b = (c[..., k].astype(int) for k in range(3))
    return (c[..., 3] > 0) & (r > 90) & (r < 170) & (g > 40) & (g < 110) & (b < 90) & (r > g + 25)


def _haut(c):
    r, g, b = (c[..., k].astype(int) for k in range(3))
    return (c[..., 3] > 0) & (r > 190) & (g > 130) & (b > 90) & (b < 190)


def _kapuze(c):
    r, b = c[..., 0].astype(int), c[..., 2].astype(int)
    return (c[..., 3] > 0) & (b > r + 30) & (b > 85)


def _kopfmaske(c, y_bis):
    m = _haar(c) | _haut(c)
    m[y_bis:] = False
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, np.ones((5, 5))))
    lab, n = ndimage.label(m)
    if n > 1:
        m = lab == (np.argmax(ndimage.sum(m, lab, range(1, n + 1))) + 1)
    return ndimage.binary_dilation(m, np.ones((3, 3))) & (c[..., 3] > 0) & ~_kapuze(c)


def _ausrichten(ref, c, weite=30):
    hr, h = _haar(ref), _haar(c)
    best = (-1, 0, 0)
    for dy in range(-weite, weite + 1):
        for dx in range(-weite, weite + 1):
            s = (_verschieben(hr, dy, dx) & h).sum()
            if s > best[0]:
                best = (s, dy, dx)
    return best[1], best[2]


def _oben(c):
    return int(np.nonzero((c[..., 3] > 0).any(1))[0][0])


# --------------------------------------------------------------------------------------------- R6-AN-205
def melken(b):
    an = b.anim("melken")
    ref = b.zelle(an["von"]).copy()
    y_bis = _oben(ref) + 40
    rm = _kopfmaske(ref, y_bis)
    for k in (4, 5, 6, 7):
        c = b.zelle(an["von"] + k).copy()
        dy, dx = _ausrichten(ref, c)
        rm_s, ref_s = _verschieben(rm, dy, dx), _verschieben(ref, dy, dx)
        if np.array_equal(c[rm_s], ref_s[rm_s]):
            continue
        km = _kopfmaske(c, y_bis + max(0, dy) + 5)
        unten = np.nonzero(rm_s.any(1))[0].max() - 10  # Hals: alte Pixel dort stehen lassen
        weg = km & ~ndimage.binary_dilation(rm_s, np.ones((3, 3)))
        weg[unten:] = False
        c[weg] = 0
        c[rm_s] = ref_s[rm_s]
        lab, n = ndimage.label(c[..., 3] > 0, np.ones((3, 3)))
        for i in range(1, n + 1):
            if (lab == i).sum() < 25:
                c[lab == i] = 0
        dunkel = (c[..., 3] > 0) & (c[..., :3].astype(int).sum(2) < 160) & ~rm_s
        dunkel[unten:] = False
        dick = ndimage.binary_opening(dunkel | rm_s, np.ones((3, 3)))
        c[dunkel & ~dick & ~ndimage.binary_dilation(rm_s, np.ones((3, 3)))] = 0
        b.setzen(an["von"] + k, c)
    b.folge("melken", [4, 5, 6, 7])


# --------------------------------------------------------------------------------------------- R6-AN-206
TEIG_FARBEN = [(62, 39, 49), (115, 62, 57), (150, 86, 66), (184, 111, 80), (214, 150, 104)]
TEIG_OBEN, TEIG_LINKS = 42, 188  # Lage in der Zelle teig_gesicht 0 (Stand-Kopf)
TEIG_RASTER = """
......................210..
.......................310.
...........0....03311222.10
...........00..01111111100.
..............12110110000..
.............0011112110....
..............011122..2....
..............0112200000...
...........12.012112.10....
...........1.002111100.....
...........00.22111110.....
.......10..021111111320....
.......00..000001001100....
............0..0000000.....
...............010..1......
.00.............10..1......
03200......................
0....0.....................
.000000....................
......022..................
......0....................
......0....................
......0....................
................3..........
................3..........
................0..........
"""
TEIG_HALTEN = range(4, 23)
TEIG_FOLGE = [0, 2, 3, 4, 5, 6, 9, 12, 16, 22]


def _teig_ebene():
    zeilen = TEIG_RASTER.strip("\n").split("\n")
    h, w = len(zeilen), max(len(z) for z in zeilen)
    farbe = np.zeros((h, w, 4), np.uint8)
    for y, z in enumerate(zeilen):
        for x, ch in enumerate(z):
            if ch != ".":
                farbe[y, x] = TEIG_FARBEN[int(ch)] + (255,)
    return farbe


def teig_gesicht(b):
    an = b.anim("teig_gesicht")
    ref = b.zelle(an["von"]).copy()
    rm = _kopfmaske(ref, _oben(ref) + 48)
    kinn = int(np.nonzero(rm.any(1))[0][-1])
    ebene = _teig_ebene()
    for k in TEIG_HALTEN:
        c = b.zelle(an["von"] + k).copy()
        dy, dx = _ausrichten(ref, c)
        rm_s, ref_s = _verschieben(rm, dy, dx), _verschieben(ref, dy, dx)
        alt = c[..., 3] > 0
        alt[kinn + dy - 2:] = False
        c[alt & ~_kapuze(c)] = 0
        c[rm_s] = ref_s[rm_s]
        y0, x0 = TEIG_OBEN + dy, TEIG_LINKS + dx
        h, w = ebene.shape[:2]
        teil = c[y0:y0 + h, x0:x0 + w]
        m = ebene[..., 3] > 0
        teil[m] = ebene[m]
        b.setzen(an["von"] + k, c)
    b.folge("teig_gesicht", TEIG_FOLGE)


# --------------------------------------------------------------------------------------------- R6-AN-207
DISKUS_LAENGE = 24  # Durchmesser in Zelle 3


def diskus(b):
    an = b.anim("diskus")
    for k in (4, 5, 6):
        c = b.zelle(an["von"] + k).copy()
        al = c[..., 3] > 0
        links = int(np.nonzero(al.any(0))[0][0])
        ys = np.nonzero(al[:, links])[0]
        yc = int(ys.mean())
        haut = ist(c, "s")[yc - 10:yc + 10]
        hand_x = int(np.nonzero(haut.any(0))[0][0])
        bereich = np.zeros_like(al)
        bereich[yc - 10:yc + 10, :hand_x] = True
        lab, _ = ndimage.label(bereich & al, np.ones((3, 3)))
        oval = lab == lab[ys[0], links]
        ox = np.nonzero(oval.any(0))[0]
        x0, x1 = int(ox[0]), int(ox[-1]) + 1
        if x1 - x0 >= DISKUS_LAENGE:
            continue
        f = DISKUS_LAENGE / (x1 - x0)
        neu = c.copy()
        neu[oval] = 0
        for tx in range(x1 - DISKUS_LAENGE, x1):
            sx = x1 - 1 - int((x1 - 1 - tx) / f)
            m = oval[:, sx] & (neu[:, tx, 3] == 0)
            neu[m, tx] = c[m, sx]
        b.setzen(an["von"] + k, neu)


# --------------------------------------------------------------------------------------------- R6-AN-208
NAHT = 151  # ab dieser Zeile gilt der Stand (wie im Max-Baukasten)
BEINE = {"benutzen": range(1, 7), "gaehnen": range(1, 7), "kochloeffel": range(1, 11), "suchlauf": [1],
         "hinsetzen": [1]}


def _saum(c):
    """Unterste Pulli-Zeile über den Beinen: die Zeile vor der ersten mit mindestens 8 Jeans-Pixeln."""
    return int(np.nonzero(ist(c, "j")[:NAHT].sum(1) >= 8)[0][0]) - 1


def _beine(c, stand):
    if np.array_equal(c[NAHT:], stand[NAHT:]):
        return c
    yh = _saum(c)
    jx = np.nonzero(ist(c, "j")[yh + 3])[0]
    sx = np.nonzero(ist(stand, "j")[NAHT])[0]
    dx = int(round((jx.min() + jx.max()) / 2 - (sx.min() + sx.max()) / 2))
    yy, xx = np.mgrid[0:c.shape[0], 0:c.shape[1]]
    vorn = (ist(c, "s") | ((c[..., 3] > 0) & ~ist(c, *FARBE))) & (yy < 180)  # Hand, Löffel, Tropfen
    vorn = ndimage.binary_dilation(vorn, np.ones((3, 3))) & (c[..., 3] > 0) & ~ist(c, "j")
    bein = (yy > yh) & ((yy >= NAHT) | ist(c, "j", "#", "o")) & (xx >= 150) & (xx < 240) & ~vorn
    neu = c.copy()
    neu[bein] = 0
    st = _verschieben(stand, 0, dx)
    m = (yy >= NAHT) & (st[..., 3] > 0) & ~vorn
    neu[m] = st[m]
    reihe = st[NAHT]
    for y in range(yh + 1, NAHT):
        m = (reihe[..., 3] > 0) & ~vorn[y] & (neu[y, :, 3] == 0)
        neu[y][m] = reihe[m]
    return neu


def beine(b):
    stand = b.zelle(b.anim("idle")["von"]).copy()
    for name, zellen in BEINE.items():
        an = b.anim(name)
        for k in zellen:
            i = an["von"] + k
            b.setzen(i, _beine(b.zelle(i).copy(), stand))


def main():
    b = Blatt("max")
    melken(b)
    teig_gesicht(b)
    diskus(b)
    beine(b)
    print("max:", "geändert" if b.speichern() else "unverändert")


if __name__ == "__main__":
    main()
