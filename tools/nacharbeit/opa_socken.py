"""Opas weiße Socken: beide Beine gleich, in allen Bildern mit den Füßen des Stands (Sebastian, 23.12.2026).

Im Stand saß der vordere Hausschuh ein Stück vor dem Hosenbein. Eine Socke darüber hing deshalb am Hosensaum in der
Luft. Jetzt steht der Schuh unter dem Bein, und je Bein gilt derselbe Aufbau von oben nach unten: Hosensaum als
Linie, 3 px weiße Socke mit Schattenspalte links, Oberkante des Hausschuhs.

Ohne Angabe setzt das Skript die Füße in alle Bilder von opa.png mit Stand-Füßen (Ruhe, Reden, Gesten). Wiederholbar.
gif23_pixel.py nutzt fuesse() für die eigenen Bilder. Im Gang (gang()) bekommt jedes Bein denselben Aufbau, der
Höhe und Neigung des Hosensaums im jeweiligen Bild nach geschert. Die Werkbank hat eigene Füße.

Aufruf: python3 tools/nacharbeit/opa_socken.py, danach python3 tools/alles_pruefen.py --erzeugen
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
SCHUHE = R / "tools/nacharbeit/quellen/stufe_c/opa_schuhe.png"   # links vorderer, rechts hinterer Schuh, Zeilen ab OBEN
ALT = R / "tools/nacharbeit/quellen/stufe_c/opa_stand_fuesse_alt.png"   # alte Stand-Füße, Zeilen 186–208, ab x 95
EIGENE_FUESSE = ("walk", "walk_alt", "werkbank")
SUCHEN = 8   # so viele Bilder am Anfang von „suchen“ stehen noch auf den Stand-Füßen
SCHUH_OBEN = 195   # Zeile der Zelle, in der opa_schuhe.png beginnt
WEISS, SCHATTEN, SAUM, UMRISS = (255, 255, 255), (139, 155, 180), (24, 20, 37), (38, 43, 68)
HOSE, FALTE = (232, 183, 150), (194, 133, 105)
VORN, HINTEN = (196, 193), (195, 191)   # Zeile des Hosensaums links und rechts am Bein

GANG_ALT = R / "tools/nacharbeit/quellen/stufe_c/opa_gang_beine_alt.png"   # Beine im Gang vor der Änderung
GANG_OBEN = 160   # Zeile der Zelle, in der opa_gang_beine_alt.png beginnt
# Gang je Bild: erste neu gezeichnete Zeile, dann vorderes und hinteres Bein mit
# (x links, x rechts am Saum, Saumzeile links, rechts, x links, x rechts in Zeile 177)
GANG = (
    (182, (92, 110, 196, 193, 96, 113), (107, 123, 187, 184, 111, 126)),
    (181, (89, 107, 196, 193, 93, 110), (109, 126, 187, 183, 110, 126)),
    (183, (85, 103, 196, 193, 91, 107), (112, 130, 189, 186, 113, 130)),
    (184, (80, 99, 196, 193, 88, 105), (117, 134, 192, 188, 117, 133)),
    (184, (76, 95, 194, 192, 84, 103), (118, 135, 195, 191, 118, 134)),
    (187, (79, 99, 189, 188, 83, 106), (114, 132, 195, 191, 114, 131)),
    (183, (85, 104, 184, 183, 90, 109), (106, 123, 195, 191, 107, 125)),
    (183, (91, 110, 184, 184, 96, 114), (102, 119, 195, 191, 104, 122)),
    (186, (99, 118, 188, 186, 101, 119), (100, 117, 195, 191, 101, 118)),
    (186, (112, 131, 194, 191, 112, 130), (91, 109, 195, 191, 95, 111)),
    (186, (114, 132, 196, 193, 113, 130), (87, 105, 193, 191, 91, 110)),
    (187, (114, 131, 196, 193, 113, 130), (83, 101, 191, 190, 88, 107)),
    (179, (106, 125, 196, 193, 108, 125), (86, 104, 183, 186, 88, 107)),
    (174, (102, 119, 196, 193, 105, 121), (91, 109, 177, 181, 91, 109)),
    (177, (97, 115, 196, 193, 101, 117), (94, 111, 180, 180, 97, 113)),
)


def beine(c):
    """(x0, x1) des vorderen und hinteren Hosenbeins am Saum, Umrissspalten; aus den Außenkanten in Zeile 192."""
    xs = np.nonzero(c[192, :, 3] > 0)[0]
    links, rechts = int(xs.min()) - 1, int(xs.max())
    return (links, links + 18), (rechts - 16, rechts)


def _bein(n, c, x0, x1, saum, schuh):
    """Ein Bein: Hose aus c bis zum Saum, Socke, Schuh darunter."""
    y0, y1 = saum
    for x in range(x0, x1 + 1):
        s = round(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
        rand = x in (x0, x1)
        for y in range(186, s):
            f = tuple(int(v) for v in c[y, x, :3])
            if rand and y > 192:
                n[y, x] = (*UMRISS, 255)
            elif y > 188 and c[y, x, 3] and (y > 191 or f not in (HOSE, FALTE, SAUM, UMRISS)):
                n[y, x] = (*(FALTE if x < x0 + 3 or y > s - 2 else HOSE), 255)
            elif c[y, x, 3]:
                n[y, x] = c[y, x]
        n[s, x] = (*(UMRISS if rand else SAUM), 255)
        if x >= x0 + 2:   # Socke hinten 2 px schmaler als das Hosenbein
            n[s + 1:s + 4, x] = (*(UMRISS if x in (x0 + 2, x1) else SCHATTEN if x == x0 + 3 else WEISS), 255)
        n[s + 4, x] = (*(UMRISS if rand else SAUM), 255)
        for y in range(s + 5, SCHUH_OBEN + schuh.shape[0]):   # Schuh beginnt unter der Socke
            p = schuh[y - SCHUH_OBEN, x - x0]
            if p[3]:
                n[y, x] = p if y > s + 6 or rand or p[:3].sum() > 150 else (162, 38, 51, 255)
    for y, x in zip(*np.nonzero(schuh[..., 3])):
        if x > x1 - x0 and y + SCHUH_OBEN > y1 + 3:
            n[y + SCHUH_OBEN, x + x0] = schuh[y, x]


def fuesse(c):
    """Füße einer Zelle mit Stand-Füßen neu setzen."""
    schuhe = np.asarray(Image.open(SCHUHE).convert("RGBA"))
    b = schuhe.shape[1] // 2
    vorn, hinten = beine(c)
    n = c.copy()
    n[193:] = 0
    _bein(n, c, *hinten, HINTEN, schuhe[:, b:])
    _bein(n, c, *vorn, VORN, schuhe[:, :b])
    return n


def _dunkel(p):
    return p[3] > 0 and int(p[:3].astype(int).sum()) < 190


def _gangbein(n, c, ab, bein, saum, schuh, hinten):
    """Ein Bein im Gang: Hose ab Zeile ab gerade bis zum Saum, Socke, Schuh mit der Neigung des Saums."""
    x0, x1, yl, yr, l177, r177 = bein
    yo = ab - 1   # letzte unveränderte Zeile

    def zeile(x):
        x = min(max(x, x0), x1)
        return round(yl + (yr - yl) * (x - x0) / (x1 - x0))

    def kante(oben, unten):
        e = oben + (unten - oben) * min(1, max(0, (yo - 177) / max(1, min(yl, yr) - 179)))
        k = [x for x in range(round(e) - 4, round(e) + 5) if _dunkel(c[yo, x])]
        return min(k, key=lambda x: abs(x - e)) if k else round(e)

    links, rechts = kante(l177, x0), kante(r177, x1)
    falte = [x - links for x in range(links + 1, rechts)
             if tuple(int(v) for v in c[yo, x, :3]) == FALTE and x - links < (rechts - links) * 0.75]
    f0 = max(falte, default=3)   # Breite der Falte oben und am Saum
    f1 = f0 if min(yl, yr) - 2 - yo < 6 else 10 if hinten else 3
    for y in range(ab, max(yl, yr) + 1):
        tl, tr, tf = (min(1, (y - yo) / max(1, e - 2 - yo)) for e in (yl, yr, min(yl, yr)))
        li, re, fa = round(links + (x0 - links) * tl), round(rechts + (x1 - rechts) * tr), round(f0 + (f1 - f0) * tf)
        for x in range(li, re + 1):
            s = zeile(x)
            if y < s:
                f = UMRISS if x in (li, re) else FALTE if x - li <= fa or y >= s - 1 else HOSE
                n[y, x] = (*f, 255)
    for sy, sx in zip(*np.nonzero(schuh[..., 3])):
        x = x0 + sx
        s = yl + (yr - yl) * sx / (x1 - x0)
        y = sy + SCHUH_OBEN + round(s - saum[0] - (saum[1] - saum[0]) * sx / (16 if hinten else 18))
        if y >= n.shape[0] or x >= n.shape[1] or (x <= x1 and y <= round(s) + 4):
            continue
        p = schuh[sy, sx]
        innen = x0 < x < x1 and y <= round(s) + 6 and p[:3].sum() <= 150
        n[y, x] = (162, 38, 51, 255) if innen else p
    for x in range(x0, x1 + 1):
        s, rand = zeile(x), x in (x0, x1)
        n[s, x] = n[s + 4, x] = (*(UMRISS if rand else SAUM), 255)
        if x >= x0 + 2:
            n[s + 1:s + 4, x] = (*(UMRISS if x in (x0 + 2, x1) else SCHATTEN if x == x0 + 3 else WEISS), 255)


def _kontur(c, pal):
    """Mischfarben im Gang auf die Farben des ersten Bilds bringen, graue Umrisspixel dunkel wie dort."""
    a = c[..., 3] > 0
    f = c[..., :3].astype(int)
    rand = a & ~ndimage.binary_erosion(a, np.ones((3, 3), bool), border_value=0)
    fremd = a & (f[:, :, None] != pal).any(-1).all(-1)
    grau = fremd & rand & (np.ptp(f, axis=-1) < 55) & (f.sum(-1) < 520)
    nah = pal[np.abs(f[fremd][:, None] - pal).sum(-1).argmin(1)]
    c[fremd, :3] = nah
    neutral = np.array([UMRISS, SCHATTEN, WEISS])
    blass = fremd & (np.ptp(f, axis=-1) < 30)   # Grau im weißen Haar nicht auf Braun ziehen
    c[blass, :3] = neutral[np.abs(f[blass][:, None] - neutral).sum(-1).argmin(1)]
    c[grau, :3] = UMRISS


def gang(im, d):
    """Beine des Gangs im Bogen im neu zeichnen, immer aus GANG_ALT, daher wiederholbar."""
    schuhe = np.asarray(Image.open(SCHUHE).convert("RGBA"))
    alt = np.asarray(Image.open(GANG_ALT).convert("RGBA"))
    b, (w, h), a = schuhe.shape[1] // 2, d["bild"], d["animationen"]["walk"]
    sp = d.get("spalten", im.shape[1] // w)
    if a["bilder"] != len(GANG) or w * len(GANG) != alt.shape[1]:
        raise SystemExit("Opas Gang passt nicht mehr zu GANG_ALT, Tabelle GANG neu vermessen.")
    for i, (ab, vorn, hinten) in enumerate(GANG):
        k = a["von"] + i
        z = im[k // sp * h:(k // sp + 1) * h, k % sp * w:(k % sp + 1) * w]
        c = z.copy()
        c[GANG_OBEN:] = alt[:h - GANG_OBEN, i * w:(i + 1) * w]
        r, bl = c[GANG_OBEN:, :, 0].astype(int), c[GANG_OBEN:, :, 2].astype(int)
        c[GANG_OBEN:][(c[GANG_OBEN:, :, 3] > 0) & (bl > r + 25) & (bl > 120)] = (*UMRISS, 255)   # blaue Sprenkel
        n = c.copy()
        n[ab:] = 0
        _gangbein(n, c, ab, hinten, HINTEN, schuhe[:, b:], True)
        _gangbein(n, c, ab, vorn, VORN, schuhe[:, :b], False)
        for y in range(h - 1, 200, -1):   # einzelne Pixel, die beim Scheren unter der Sohle stehen bleiben
            voll = np.pad(n[y, :, 3] > 0, 1)
            unten = n[y + 1, :, 3] > 0 if y + 1 < h else np.zeros(w, bool)
            n[y][voll[1:-1] & ~voll[:-2] & ~voll[2:] & ~unten] = 0
        if i == 0:
            pal = np.unique(n[n[..., 3] > 0][:, :3], axis=0).astype(int)
        _kontur(n, pal)
        z[:] = n


def _lage(c, alt):
    """(Anteil gleicher Pixel, dy, dx) der alten Stand-Füße in der Zelle c."""
    fy, fx = np.nonzero(alt[..., 3])
    best = (0.0, 0, 0)
    for dy in range(-4, 1):
        for dx in range(-30, 31):
            ys, xs = fy + 186 + dy, fx + 95 + dx
            ok = (xs >= 0) & (xs < c.shape[1])
            gleich = (c[ys[ok], xs[ok]] == alt[fy[ok], fx[ok]]).all(-1).sum() / len(fy)
            best = max(best, (float(gleich), dy, dx))
    return best


def einbauen():
    pfad = R / "game/grafik/figuren/opa.png"
    d = json.loads((R / "game/daten/figuren/opa.json").read_text(encoding="utf-8"))
    im = np.asarray(Image.open(pfad).convert("RGBA")).copy()
    alt = np.asarray(Image.open(ALT).convert("RGBA"))
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    zahl = {}
    for an, a in d["animationen"].items():
        if an in EIGENE_FUESSE:
            continue
        for k in range(a["von"], a["von"] + a["bilder"]):
            z = im[k // sp * h:(k // sp + 1) * h, k % sp * w:(k % sp + 1) * w]
            if an == "suchen":
                if k - a["von"] < SUCHEN:
                    z[:] = fuesse(z)
                    zahl[an] = zahl.get(an, 0) + 1
                continue
            anteil, dy, dx = _lage(z, alt)
            if anteil < 0.85:
                continue
            c = np.zeros_like(z)   # Füße an die Stelle des Stands schieben, zeichnen, zurückschieben
            c[-dy:] = z[:h + dy]
            c = fuesse(np.roll(c, -dx, 1))
            z[:h + dy] = np.roll(c, dx, 1)[-dy:]
            zahl[an] = zahl.get(an, 0) + 1
    gang(im, d)
    Image.fromarray(im).save(pfad, optimize=True)
    print("Opa, neue Stand-Füße:", zahl)


if __name__ == "__main__":
    einbauen()
