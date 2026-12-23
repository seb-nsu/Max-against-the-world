"""Opas weiße Socken: beide Beine gleich, in allen Bildern mit den Füßen des Stands (Sebastian, 23.12.2026).

Im Stand saß der vordere Hausschuh ein Stück vor dem Hosenbein. Eine Socke darüber hing deshalb am Hosensaum in der
Luft. Jetzt steht der Schuh unter dem Bein, und je Bein gilt derselbe Aufbau von oben nach unten: Hosensaum als
Linie, 3 px weiße Socke mit Schattenspalte links, Oberkante des Hausschuhs.

Ohne Angabe setzt das Skript die Füße in alle Bilder von opa.png mit Stand-Füßen (Ruhe, Reden, Gesten). Wiederholbar.
gif23_pixel.py nutzt fuesse() für die eigenen Bilder. Gang und Werkbank haben eigene Füße.

Aufruf: python3 tools/nacharbeit/opa_socken.py, danach python3 tools/alles_pruefen.py --erzeugen
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
SCHUHE = R / "tools/nacharbeit/quellen/stufe_c/opa_schuhe.png"   # links vorderer, rechts hinterer Schuh, Zeilen ab OBEN
ALT = R / "tools/nacharbeit/quellen/stufe_c/opa_stand_fuesse_alt.png"   # alte Stand-Füße, Zeilen 186–208, ab x 95
EIGENE_FUESSE = ("walk", "walk_alt", "werkbank")
SUCHEN = 8   # so viele Bilder am Anfang von „suchen“ stehen noch auf den Stand-Füßen
SCHUH_OBEN = 195   # Zeile der Zelle, in der opa_schuhe.png beginnt
WEISS, SCHATTEN, SAUM, UMRISS = (255, 255, 255), (139, 155, 180), (24, 20, 37), (38, 43, 68)
HOSE, FALTE = (232, 183, 150), (194, 133, 105)
VORN, HINTEN = (196, 193), (195, 191)   # Zeile des Hosensaums links und rechts am Bein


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
    Image.fromarray(im).save(pfad, optimize=True)
    print("Opa, neue Stand-Füße:", zahl)


if __name__ == "__main__":
    einbauen()
