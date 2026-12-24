"""Käsemann (max_kaesemann) für die neuen Max-Bewegungen aus PR 149 (GIF-Liste Nr. 13, 14, 17, 18, 19).

Fable-Bericht 23.12.2026 (R6-PR-101, R6-PR-102): Der Käsemann behielt bei diesen Bewegungen die alten Bilder, weil der
Umhang aus tools/grafik_w4/kaesemann.py nur für aufrechte Posen passt (er hängt an einer festen Linie ab der obersten
Bildzeile und springt, sobald Röhre, Katze oder Arme höher liegen als der Kopf). Hier folgt der Umhang dem Rücken:
- umhang_ruecken_entlang(): vom Nacken über die Rückenkante bis zur Hüfte, dann frei hängend; nur auf leeren Pixeln
- umhang_flug(): gezogen, Abheben und Flug, der Umhang weht vom Nacken nach hinten
- umhang_vorn() und maske_vorn(): Gang von vorn, der Umhang schaut an beiden Seiten und zwischen den Beinen hervor,
  die Maske ist eine Augenmaske über beide Augen statt zweier Brillengläser
Die Seitenmaske kommt weiter aus kaesemann.maske(). Aufgerufen von stufe_c.kaesemann_nachziehen().
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grafik_w4"))
import kaesemann as K  # noqa: E402

NAMEN = {"vom_sofa_aufstehen", "gehen_vorn", "lichtroehre_schwingen", "gezogen", "aufrappeln"}
KOERPER = [(58, 68, 102), (38, 43, 68), (24, 20, 37), (18, 78, 137), (13, 58, 106), (90, 105, 136)]
LAENGE = 92        # vom Nacken bis zum Saum, wie im Stand
FUSS = 197

# Auge (y, x) oder (y, x vorn, x hinten), wo die Augensuche in kaesemann.maske() nicht trifft
AUGE = {
    ("vom_sofa_aufstehen", 7): (71, 218), ("vom_sofa_aufstehen", 8): (64, 216), ("vom_sofa_aufstehen", 9): (52, 214),
    ("vom_sofa_aufstehen", 10): (43, 213), ("vom_sofa_aufstehen", 11): (42, 209),
    ("gezogen", 6): (54, 270),
    ("lichtroehre_schwingen", 1): (41, 209), ("lichtroehre_schwingen", 2): (44, 208),
    ("lichtroehre_schwingen", 3): (42, 207), ("lichtroehre_schwingen", 8): (50, 227),
    ("lichtroehre_schwingen", 9): (47, 225), ("lichtroehre_schwingen", 10): (51, 211),
    ("lichtroehre_schwingen", 11): (52, 212),
    # Arme vor dem Gesicht
    ("lichtroehre_schwingen", 12): "keine", ("lichtroehre_schwingen", 13): "keine",
    ("lichtroehre_schwingen", 14): "keine",
    ("lichtroehre_schwingen", 15): (58, 248), ("lichtroehre_schwingen", 16): (76, 260),
    ("lichtroehre_schwingen", 17): (75, 258),
}


def _koerper(c):
    """Rumpf und Beine ohne Arme, Röhre, Schweif und Katze (dünne Teile fallen beim Öffnen weg)."""
    m = np.zeros(c.shape[:2], bool)
    for f in KOERPER:
        m |= K.farbe(c, f)
    return ndimage.binary_opening(m, np.ones((13, 13), bool))


def _malen(b, neu, falten=()):
    """Weiße Fläche mit Falten (Linien [(x, y), ...]) und Kontur."""
    b[neu] = (*K.WEISS, 255)
    linien = Image.new("L", (b.shape[1], b.shape[0]), 0)
    for f in falten:
        ImageDraw.Draw(linien).line(f, fill=1, width=2)
    b[neu & (np.asarray(linien) > 0), :3] = K.WEISS_S
    K._umhang_kontur(b, neu)


def _groesste(neu, mindest=25):
    """Nur zusammenhängende Teile ab mindest Pixeln (keine Splitter in Achsel oder Kniekehle)."""
    lab, n = ndimage.label(neu)
    if n == 0:
        return neu
    g = ndimage.sum(neu, lab, range(1, n + 1))
    return np.isin(lab, 1 + np.nonzero(g >= mindest)[0])


def nacken(c):
    """(y, x) am hinteren Rand der Kapuze, direkt unter dem Haar."""
    k = K.kopf_von_max(c)
    if k is None:                  # Arme verdecken das Haar (Lichtröhre über dem Kopf)
        koerper = _koerper(c)
        y = int(np.nonzero(koerper.any(1))[0].min()) + 14
        return y, int(np.nonzero(koerper[y])[0].min())
    kopf, (_, _, links, rechts) = k
    # untere Haarkante am Hinterkopf (hinteres Drittel)
    hinten = kopf[:, links:links + (rechts - links) // 3 + 1]
    y = int(np.nonzero(hinten.any(1))[0].max()) + 9
    koerper = _koerper(c)
    zeile = np.nonzero(koerper[y, max(0, links - 30):rechts])[0]
    if len(zeile) == 0:
        return y, links
    return y, max(0, links - 30) + int(zeile.min())


def umhang_ruecken_entlang(b, c):
    y0, x0 = nacken(c)
    koerper = _koerper(c)
    y1 = min(FUSS, y0 + LAENGE)
    neu = np.zeros(koerper.shape, bool)
    aussen = float(x0)
    kante = []
    for y in range(y0, y1 + 1):
        t = (y - y0) / LAENGE
        zeile = np.nonzero(koerper[y])[0]
        # bis zur Hüfte dem Rücken folgen, darunter hängt der Stoff frei
        if len(zeile) and t < 0.62:
            aussen = min(aussen, zeile.min())
        links = int(round(min(aussen - 2, x0 - 2) - 11 * t))
        kante.append((links, y))
        links = max(0, links)
        if t > 0.5 and c[y, links, 3]:
            break                      # Ausfallschritt: ab hier verdeckt das hintere Bein den Stoff
        # bis an die Figur; ist dort keine, endet der Stoff nach 30 Pixeln
        figur = np.nonzero(c[y, links:links + 85, 3])[0]
        neu[y, links:links + (int(figur.min()) if len(figur) else 30)] = True
    # Saum: außen etwas tiefer als innen
    for k in range(1, 5):
        if y1 + k > FUSS or kante[-1][1] < y1:
            break
        neu[y1 + k, max(0, kante[-1][0] + k // 2):max(0, kante[-1][0] + 14 - 3 * k)] = True
    neu &= c[..., 3] == 0
    neu = _groesste(neu)
    falte = [(x + 4 + int(5 * (y - y0) / LAENGE), y) for x, y in kante[6:]]
    _malen(b, neu, [falte] if len(falte) > 1 else [])


def umhang_flug(b, umriss, falten, vor_figur):
    """Wehender Umhang als Vieleck; vor_figur: liegt auf dem Rücken (Kopf, Haar und Haut bleiben frei)."""
    bild = Image.new("L", (b.shape[1], b.shape[0]), 0)
    ImageDraw.Draw(bild).polygon(umriss, fill=1)
    neu = np.asarray(bild) > 0
    if vor_figur:
        neu &= ~K.haut(b) & ~K.farbe(b, K.HAAR)
    else:
        neu &= b[..., 3] == 0
        neu = _groesste(neu)
    _malen(b, neu, falten)


def umhang_vorn(b, c):
    m = c[..., 3] > 0
    oben = int(np.nonzero(m.any(1))[0].min())
    y0, y1 = oben + 90, oben + 142
    mitte = int(round(np.nonzero(m[oben + 60:oben + 90].any(0))[0].mean()))
    neu = np.zeros(m.shape, bool)
    for y in range(y0, y1 + 1):
        t = (y - y0) / (y1 - y0)
        w = 27 + 8 * t
        neu[y, int(mitte - w):int(mitte + w) + 1] = True
    for k in range(1, 4):
        neu[y1 + k, int(mitte - 35 + k):int(mitte - 14 - 3 * k)] = True
        neu[y1 + k, int(mitte + 14 + 3 * k):int(mitte + 36 - k)] = True
    neu &= ~m
    neu = _groesste(neu, 12)
    falten = [[(mitte + s * 24, y0), (mitte + s * 29, y1)] for s in (-1, 1)]
    _malen(b, neu, falten)


def maske_vorn(b, c, nase=0):
    """Augenmaske über beide Augen (statt der zwei Brillengläser aus kaesemann.maske()), Aussparung für die Nase, Band
    an beiden Seiten durchs Haar bis zum Kopfumriss. Haare, Brauen und Augen bleiben frei."""
    box = K.kopf_von_max(c)[1]
    y, x_vorn, x_hinten = K.augen_suchen(c, box)[:3]
    haut = K.haut(c)
    mitte = (x_vorn + x_hinten) / 2
    feld = np.zeros(haut.shape, bool)
    for yy in range(y - 4, y + 5):
        for xx in range(box[2], box[3] + 1):
            dx = abs(xx - mitte)
            unten = y + 4 if abs(xx - mitte - nase) > 3 else y + 1
            if yy <= unten and dx <= 13 - max(0, yy - y - 2):
                feld[yy, xx] = haut[yy, xx]
    unterkante = feld & ~np.pad(feld, 1)[2:, 1:-1]
    b[feld, :3] = K.GELB
    b[feld & np.pad(unterkante, 1)[2:, 1:-1], :3] = K.GELB_D
    b[unterkante, :3] = K.GELB_K
    xs = np.nonzero(feld[y])[0]
    for start, schritt in ((int(xs.min()) - 1, -1), (int(xs.max()) + 1, 1)):
        x = start
        while c[y, x, 3] > 0 and abs(x - start) < 40 and not K.farbe(c[y:y + 1, x:x + 1], (58, 68, 102))[0, 0]:
            b[y, x, :3] = K.GELB_K
            x += schritt


# gezogen: Umriss des wehenden Umhangs je Bild (x, y), Falten, vor der Figur?
def _flug(versatz, hoch, welle):
    """Abheben: vom Nacken schräg nach hinten; hoch: so weit hebt der Wind das Ende."""
    p = [(218, 72), (186, 78 - hoch // 2), (150, 100 - hoch), (138, 122 - hoch + welle), (156, 121 - hoch), (200, 112)]
    f = [(212, 82), (180, 96 - hoch // 2), (148, 114 - hoch)]
    return [(x + versatz, y) for x, y in p], [[(x + versatz, y) for x, y in f]], False


def _waagerecht(w):
    """Flug: der Umhang liegt auf dem Rücken und flattert über die Beine nach hinten (w: Welle)."""
    p = [(236, 99), (222, 92), (196, 85 - w), (166, 86 + w), (138, 93 - w), (146, 100), (139, 108 + w), (170, 111 + w),
         (204, 115), (228, 112)]
    return p, [[(226, 99), (196, 95 - w), (152, 97)], [(222, 107), (194, 107), (156, 105 + w)]], True


FLUG = {("gezogen", 6): _flug(0, 0, 0), ("gezogen", 7): _flug(-27, 12, 2), ("gezogen", 8): _flug(-50, 20, -2),
        ("gezogen", 9): _waagerecht(0), ("gezogen", 10): _waagerecht(2), ("gezogen", 11): _waagerecht(0),
        ("gezogen", 12): _waagerecht(-2), ("gezogen", 13): _waagerecht(0)}


def anziehen(name, i, c):
    """Käsemann-Bild aus dem Max-Bild c (Bild i der Bewegung name)."""
    b = c.copy()
    if name == "gehen_vorn":
        umhang_vorn(b, c)
        maske_vorn(b, c)
        return b
    if (name, i) in FLUG:
        umhang_flug(b, *FLUG[(name, i)])
        if i >= 9:                 # Gesicht halb von vorn, beide Augen offen
            maske_vorn(b, c, nase=3)
            return b
    else:
        umhang_ruecken_entlang(b, c)
    K.maske(b, c, AUGE.get((name, i)))
    return b
