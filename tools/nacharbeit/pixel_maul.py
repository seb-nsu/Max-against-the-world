"""Pixel drehbuch_stibitzen und hoodie_ziehen: Maul, Augen und Halsband sauber (Animationsprüfung, 24.12.2026).

Beim Übertragen aus dem GIF blieb neben Pixels Schnauze ein Rest einer zweiten Schnauze stehen, das Drehbuch schwebte
davor, Auge und Maul hatten Löcher, und das Halsband wechselte die Farbe. Je Bild steht in den Tabellen die linke obere
Ecke des Auges; daran hängen Schnauze, Unterkiefer und Gegenstand. Quelle sind immer die Streifen pl24_pixel_*.png
(Stand aus PR 150, 49cdd719), daher wiederholbar.

Aufruf: python3 tools/nacharbeit/pixel_maul.py, danach python3 tools/alles_pruefen.py --erzeugen
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
UMRISS, FELL, SCHATTEN, WEISS = (38, 43, 68), (192, 203, 220), (139, 155, 180), (255, 255, 255)
ROT, MARKE, ORANGE = (255, 0, 68), (44, 232, 245), (254, 174, 52)
FARBEN = {"H": UMRISS, "f": FELL, "s": SCHATTEN, "w": WEISS, "o": ORANGE}
AUGE = ["HHHHH", "HooHH", " sHHs"]
# ab Spalte Auge + 4, Zeile Auge + 2
SCHNAUZE = ["fffffHH", "fwwwwHHH", "wwwwwwHH", "wwwwwwH ", "HHHHHH  "]
STIBITZEN = {6: (112, 63), 7: (114, 64), 8: (114, 64), 9: (121, 75), 10: (122, 79), 11: (122, 75), 12: (120, 65),
             13: (118, 63), 14: (118, 65), 15: (119, 61), 16: (119, 62), 17: (118, 61), 18: (117, 62), 19: (120, 61), 20: (120, 61), 21: (120, 61), 22: (120, 61), 23: (120, 61), 24: (116, 60), 25: (106, 57)}
HOODIE = {9: (117, 76), 10: (117, 76), 11: (119, 69), 12: (119, 63), 13: (115, 62), 14: (113, 64), 15: (110, 66),
          16: (108, 66), 17: (107, 66), 18: (106, 65), 19: (106, 65)}


def _malen(c, muster, x0, y0):
    for y, zeile in enumerate(muster, y0):
        for x, f in enumerate(zeile, x0):
            if f != " ":
                c[y, x] = (*FARBEN[f], 255)


def _farben(c, auge):
    """Halsband und Marke wie im Stand, graubraune Umrisspixel dunkel, einzelne weiße Punkte im Fell weg."""
    f = c[..., :3].astype(int)
    a = c[..., 3] > 0
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    ohr = np.zeros(a.shape, bool)
    if auge:
        ohr[:auge[1], auge[0] - 12:] = True
    c[a & (r > 110) & (g < 75) & (b < 90) & ~ohr, :3] = ROT
    c[a & (r < 75) & (g > 140) & (b > 150) & (b - r > 100), :3] = MARKE
    c[a & (np.ptp(f, axis=-1) < 28) & (f.sum(-1) < 330), :3] = UMRISS
    lab, n = ndimage.label(a & (f.min(-1) > 235))
    for j, s in enumerate(ndimage.find_objects(lab), 1):
        if (lab == j).sum() == 1 and (c[s[0].start - 1:s[0].stop + 1, s[1].start - 1:s[1].stop + 1, 3] > 0).all():
            c[lab == j, :3] = FELL


def _kiefer(c, ax, ay):
    """Löcher und Reste im offenen Maul mit Fell füllen."""
    t = c[ay + 5:ay + 10, ax + 2:ax + 9]
    f = t[..., :3].astype(int)
    fell = (t[..., 3] > 0) & (f[..., 2] > 150) & (f[..., 2] >= f[..., 0])
    t[~fell] = (*FELL, 255)


def stibitzen(b):
    blatt = b[19][66:80, 129:144].copy()   # Drehbuch ohne die dunklen Striche darüber
    b = [c.copy() for c in b]
    for i, (ax, ay) in STIBITZEN.items():
        c = b[i]
        if i == 10:   # Maul zu, nur ein roter Strich über dem Blatt am Boden
            t = c[ay + 5:ay + 10, ax + 2:]
            t[(t[..., 0] > 75) & (t[..., 0].astype(int) - t[..., 2] > 25)] = 0
        if i >= 11:
            c[ay - 4:ay + 24, ax + 11:] = 0
            c[ay - 1:ay + 24, ax + 9:] = 0
            _kiefer(c, ax, ay)
            c[ay + 6:ay + 10, ax + 9] = (*UMRISS, 255)
            ziel = c[ay + 6:ay + 20, ax + 6:ax + 21]
            m = blatt[..., 3] > 0
            ziel[m] = blatt[m]
            _malen(c, SCHNAUZE, ax + 4, ay + 2)
        _malen(c, AUGE, ax, ay)
    q, n = b[15], b[14]   # Halsband und Marke fehlen in 14: aus 15 an dieselbe Stelle am Kopf
    dx, dy = (STIBITZEN[14][k] - STIBITZEN[15][k] for k in (0, 1))
    f = q[..., :3].astype(int)
    m = (q[..., 3] > 0) & (((f[..., 0] > 110) & (f[..., 1] < 75)) | ((f[..., 0] < 75) & (f[..., 1] > 110)))
    m[:STIBITZEN[15][1] + 2] = False
    g = n[..., :3].astype(int)
    n[(n[..., 3] > 0) & (g[..., 0] < 75) & (g[..., 1] > 110), :3] = FELL   # alte Marke
    braun = (n[..., 3] > 0) & (g[..., 0] > g[..., 2] + 8)   # Rest des alten Halsbands
    braun[:STIBITZEN[14][1] + 8] = False
    n[braun, :3] = FELL
    ys, xs = np.nonzero(m)
    n[ys + dy, xs + dx] = q[ys, xs]
    return b


def hoodie(b):
    b = [c.copy() for c in b]
    for i, (ax, ay) in HOODIE.items():
        c = b[i]
        tief = 1 if i <= 10 else 0   # Kopf gesenkt: Schnauze eine Zeile tiefer
        c[ay - 4:ay + 7 + tief, ax + 9:] = 0
        t = c[ay + 6:ay + 13, ax + 7:ax + 18]   # helle Reste der zweiten Schnauze zwischen Maul und Stoff
        t[(t[..., 1] > 125) | (i == 9)] = 0
        if i == 9:
            c[ay + 10:ay + 13, ax + 4:ax + 18] = 0
        for y in range(ay - 6, ay + 13):   # einzelne Spitzen über dem Stoff
            voll = c[y, :, 3] > 0
            allein = voll & ~np.roll(voll, 1) & ~np.roll(voll, -1)
            allein[:ax + 9] = False
            c[y][allein] = 0
        for y in range(ay - 9, ay + 2) if i >= 13 else ():   # helle Punkte außen vor der Stirn
            for x in range(ax + 13, ax + 4, -1):
                if c[y, x, 3] and c[y, x, 1] > 90 and not c[y, x + 1, 3]:
                    c[y, x] = 0
        if i == 9:
            t = c[ay + 8:ay + 14, ax:ax + 9]
            t[t[..., :3].min(-1) > 225] = (*SCHATTEN, 255)
        _malen(c, SCHNAUZE, ax + 4, ay + 2 + tief)
        if tief:
            _malen(c, ["ffffff", "HHHHH"], ax + 2, ay + 8)
        _malen(c, AUGE, ax, ay)
    return b


ARBEIT = {"drehbuch_stibitzen": ("pl24_pixel_stibitzen.png", stibitzen), "hoodie_ziehen": ("pl24_pixel_hoodie.png", hoodie)}


def bilder(an):
    datei, machen = ARBEIT[an]
    s = np.asarray(Image.open(QUELLEN / datei).convert("RGBA"))
    b = machen([s[:, i:i + 164] for i in range(0, s.shape[1], 164)])
    lage = STIBITZEN if an == "drehbuch_stibitzen" else HOODIE
    for i, c in enumerate(b):
        _farben(c, lage.get(i))
    return b


def _nachbessern(c, marke):
    """kriechen, ohrfeige, hebel (PR 150): ein Rot fürs Halsband, Auge ohne rote Pixel, kein oranger Ring über der
    Marke, blasse Umrisspixel dunkel. Wiederholbar, arbeitet direkt im Bogen."""
    f = c[..., :3].astype(int)
    a = c[..., 3] > 0
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    warm = a & (r > 90) & (r > b + 45) & (r > g + 30)
    rot = warm & (g < 60)
    hx = round(float(np.nonzero(rot)[1].mean()))
    oben = int(np.nonzero(a[:, hx + 4:hx + 16].any(1))[0][0])
    rot[:oben + 7] = False   # Ohr
    lab, _ = ndimage.label(ndimage.binary_dilation(rot, np.ones((5, 5))))
    lab[~rot] = 0
    band = lab == np.bincount(lab.ravel())[1:].argmax() + 1
    ys, xs = np.nonzero(band)
    c[band, :3] = ROT
    hx = round(float(xs.mean()))
    oben = int(np.nonzero(a[:, hx + 4:hx + 16].any(1))[0][0])
    yy, xx = np.mgrid[:c.shape[0], :c.shape[1]]
    rechts = int(np.nonzero(a[oben + 5:oben + 16, :hx + 34].any(0))[0].max())   # Nase, das Auge sitzt dicht davor
    im_auge = warm & ~band & (xx > rechts - 15) & (yy > oben + 4) & (yy < oben + 17)
    c[im_auge, :3] = ORANGE
    ring = warm & ~band & ~im_auge & (xx > hx) & (xx < rechts + 3) & (yy >= oben + 17) & (yy <= ys.max() + 4)
    c[ring, :3] = ROT
    rand = a & ~ndimage.binary_erosion(a, np.ones((3, 3), bool), border_value=0)
    c[rand & ~(f == SCHATTEN).all(-1) & (np.ptp(f, axis=-1) < 50) & (f.sum(-1) < 440) & (r < 135), :3] = UMRISS
    if marke:
        x, y = int(xs[ys == ys.max()].max()), int(ys.max()) + 1
        c[y:y + 3, x - 1:x + 2] = (*MARKE, 255)


NACH = {"kriechen": (7, 8), "ohrfeige": (), "hebel": ()}   # Animation -> Bilder, in denen die Marke fehlt


def einbauen():
    pfad = R / "game/grafik/figuren/pixel.png"
    d = json.loads((R / "game/daten/figuren/pixel.json").read_text(encoding="utf-8"))
    im = np.asarray(Image.open(pfad).convert("RGBA")).copy()
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    for an in ARBEIT:
        a, b = d["animationen"][an], bilder(an)
        if a["bilder"] != len(b):
            raise SystemExit(f"pixel {an}: {a['bilder']} statt {len(b)} Bilder, Streifen und Tabelle neu vermessen.")
        for k, c in enumerate(b, a["von"]):
            im[k // sp * h:(k // sp + 1) * h, k % sp * w:(k % sp + 1) * w] = c
    for an, ohne in NACH.items():
        a = d["animationen"][an]
        for i in range(a["bilder"]):
            k = a["von"] + i
            z = im[k // sp * h:(k // sp + 1) * h, k % sp * w:(k % sp + 1) * w]
            blau = (z[..., 3] > 0) & (z[..., 0] < 90) & (z[..., 2] > 200)
            _nachbessern(z, i in ohne and blau.sum() < 5)
    Image.fromarray(im).save(pfad, optimize=True)


if __name__ == "__main__":
    einbauen()
