"""Käsemann (Welt 4, nach R10 im Comic-Kanal): Max' ganzes Spielblatt mit gelber Käsemaske und weißem Umhang.

Statt eines eigenen Blatts (das Konzeptblatt F30 zeigt Max von vorn, dafür gibt es keinen Gang) bekommt jedes Bild
von game/grafik/figuren/max.png eine Auflage. So hat der Käsemann alle Bewegungen von Max (Gang, Reden, Gesten):
- Maske: Augenmaske nur über dem Gesicht mit Kontur und Käseloch, ein dünnes Band nach hinten zum Knoten am
  Hinterkopf; Augenweiß und Pupille bleiben frei (Augenlöcher). Einzelheiten in maske(). Das Auge wird nur auf
  Max' Kopf gesucht, Ausnahmen in AUGE_FEST; tools/kaesemann_pruefen.py prüft den Sitz in allen Bildern.
- Umhang: hinter dem Rücken vom Nacken bis kurz über die Knie, nach unten breiter, nur auf leeren Pixeln (hinter
  der Figur), mit Kontur. Die Figuren schauen im Blatt nach rechts, der Rücken ist links.
Seit 31.12.2026 sind Maske und Umhang im Spiel nicht mehr aus diesem Skript: Sebastian („die maske sitzt nicht
richtig“). Die Maske ist eine gemalte Vorlage, die am Kopf ausgerichtet wird, der Umhang endet an der Figur. Der Stand
kommt mit tools/nacharbeit/pruefung_3112.py. Ein Lauf dieses Skripts setzt die alte Maske zurück, also nicht mehr
aufrufen; maske() und umhang() bleiben für die älteren Nacharbeits-Skripte.
Schreibt game/grafik/figuren/max_kaesemann.png und game/daten/figuren/max_kaesemann.json (Animationen wie max).

Aufruf: python3 tools/grafik_w4/kaesemann.py [vorschau.png]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

WURZEL = Path(__file__).resolve().parents[2]
FIG = WURZEL / "game" / "grafik" / "figuren"
DATEN = WURZEL / "game" / "daten" / "figuren"
GELB, GELB_D, GELB_K = (0xf6, 0xdc, 0x6a), (0xe2, 0xb8, 0x3a), (0xb8, 0x86, 0x2a)
WEISS, WEISS_S, KONTUR = (0xf4, 0xf4, 0xf8), (0xc6, 0xd6, 0xe7), (0x26, 0x2b, 0x44)
HAUT, HAAR = (0xe8, 0xb7, 0x96), (0x73, 0x3e, 0x39)
# Ausnahmen, wo die Augensuche nicht eindeutig ist, je (Bewegung, Bild) in max.json: (y, x) des Auges im Bild,
# (y, x vorn, x hinten) für zwei Augen oder "keine" (Gesicht nicht zu sehen). Geprüft am Raster aller Bilder (4.12.).
# Seit 5.12. nach Bewegung statt Bildnummer: Neue oder ersetzte Bewegungen in max.png verschieben die Nummern.
AUGE_FEST = {
    ("melken", 2): (86, 163),
    ("melken", 4): (84, 166),
    ("handy", 1): (37, 203),
    ("hochhalten", 2): (34, 195),
    ("zeitlupe", 2): (45, 193),
    ("zeitlupe", 5): (42, 191),
    ("lichtroehre_schwingen", 3): (38, 218, 205),
    ("katapult", 3): (62, 191, 179),
    ("diskus", 4): (45, 214),
    ("diskus", 5): (47, 214),
    ("diskus", 6): (49, 214),
    ("teig_gesicht", 1): (44, 208),
    ("landung", 1): (95, 170),
    ("aufrappeln", 1): (95, 170),
    ("bohne", 1): (39, 213, 203),
    ("bohne", 3): (82, 231),
    ("bohne", 7): (52, 219),
    ("bohne", 8): (65, 215),
    ("bohne", 9): (45, 205),
    ("bohne", 10): (52, 183),
    ("bohne", 11): (49, 205),
    ("kochloeffel", 4): (38, 204),
}
# Hoodie, Jeans und Leuchtstreifen bekommen nie Maskenfarbe (Arm oder Kapuze vor dem Gesicht)
STOFF = [(0x3a, 0x44, 0x66), (0x5a, 0x69, 0x88), (0x12, 0x4e, 0x89), (0x0c, 0x38, 0x62), (0x0a, 0x2e, 0x52),
         (0x2c, 0xe8, 0xf5)]


def farbe(b, c):
    return (b[..., :3] == c).all(-1) & (b[..., 3] > 0)


def haut(b):
    """Max' Haut: Grundton, der wärmere Ton aus den späteren Bögen (vom_boden_aufstehen, bohne) und ihr Schatten."""
    return farbe(b, HAUT) | farbe(b, (0xe4, 0xa6, 0x72)) | farbe(b, (0xc2, 0x85, 0x69))


def kopf_von_max(b):
    """Max' Kopf als größte zusammenhängende Haarfläche (733e39). Kater, Ziege, Kapsel und Hände haben kein Haar,
    Haarsträhnen hängen über eine Pixel-Dilatation zusammen. Ohne genug Haar (Kapsel-Bilder mit anderer Palette)
    gibt es keinen Kopf und damit keine Maske."""
    haar = farbe(b, HAAR)
    lab, n = ndimage.label(ndimage.binary_dilation(haar))
    if n == 0:
        return None
    groesse = ndimage.sum(haar, lab, range(1, n + 1))
    if groesse.max() < 150:
        return None
    # die oberste der großen Haarflächen (in bohne steht ein brauner Topf unter dem Kopf, gleiche Farbe)
    gross = [i + 1 for i in range(n) if groesse[i] >= max(150, 0.4 * groesse.max())]
    oben_von = {i: int(np.nonzero((lab == i).any(1))[0].min()) for i in gross}
    kopf = (lab == min(gross, key=oben_von.get)) & haar
    ys, xs = np.nonzero(kopf)
    return kopf, (int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max()))


def augen_suchen(b, box):
    """Augenweiß (ffffff) im Kopfbereich, das an Haut grenzt. Kleine Flächen (Auge 1 bis 5 Pixel); größere sind
    Zähne, Ziege oder Kater. Liefert (y, x vorn, x hinten, frontal) oder None."""
    oben, unten, links, rechts = box
    weiss = farbe(b, (255, 255, 255))
    nah_haut = ndimage.binary_dilation(haut(b), iterations=2)
    fenster = np.zeros(weiss.shape, bool)
    fenster[oben:unten + 12, max(0, links - 2):rechts + 8] = True
    lab, n = ndimage.label(weiss & nah_haut & fenster, structure=np.ones((3, 3)))
    flecken = []
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if len(ys) <= 8 and xs.max() - xs.min() <= 4:
            flecken.append((int(np.median(ys)), int(xs.max()), int(xs.min())))
    if not flecken:
        return None
    flecken.sort()
    y, x, x_l = flecken[0]
    for y2, x2, x2_l in flecken[1:]:   # zweites Auge in gleicher Höhe: Vorderansicht
        if abs(y2 - y) <= 2 and 4 <= abs(x2 - x) <= 16:
            return y, max(x, x2), min(x_l, x2_l), True
    return y, x, x_l, False


def gesicht_sichtbar(b, ay, ax):
    """An der Augenstelle muss Haut sein (sonst Rücken, Kapuze oder nur Haar zu sehen)."""
    return haut(b)[max(0, ay - 2):ay + 3, max(0, ax - 3):ax + 2].sum() >= 4


def auge_dunkel(b, box):
    """Geschlossenes oder dunkel gezeichnetes Auge: kleine dunkle Fläche (Kontur 181425/262b44) mitten in der Haut
    der oberen Gesichtshälfte, möglichst weit vorn; bei gleicher Höhe vorn die untere (Auge unter der Braue).
    Liefert (y, x vorn, x hinten) oder None."""
    oben, unten, links, rechts = box
    m = b[..., 3] > 0
    haut_m = haut(b)
    fenster = np.zeros(m.shape, bool)
    fenster[oben:unten + 12, max(0, links - 2):rechts + 8] = True
    gesicht = haut_m & fenster
    if gesicht.sum() < 20:
        return None
    gy = np.nonzero(gesicht)[0]
    g_oben, g_unten = int(gy.min()), int(gy.max())
    dunkel = (farbe(b, (0x18, 0x14, 0x25)) | farbe(b, KONTUR)) & fenster
    nah = ndimage.convolve(haut_m.astype(int), np.ones((3, 3), int), mode="constant") >= 3
    kand = dunkel & nah & ndimage.binary_erosion(m, iterations=2)
    kand[g_unten - int((g_unten - g_oben) * 0.5):] = False
    kand[:g_oben + 1] = False
    lab, n = ndimage.label(kand, structure=np.ones((3, 3)))
    bestes = None
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if not 2 <= len(ys) <= 14:
            continue
        k = (int(xs.max()), int(np.round(ys.mean())), int(xs.min()))
        if bestes is None or k[0] > bestes[0] + 2 or (abs(k[0] - bestes[0]) <= 2 and k[1] > bestes[1]):
            bestes = k
    return None if bestes is None else (bestes[1], bestes[0], bestes[2])


def maske(b, orig, fest=None):
    """Käsemaske über den Augen (Überarbeitung 4.12. abends, Sebastian: der durchgehende gelbe Balken gefiel nicht).

    Seitenansicht (ein Auge, Blick nach rechts): eine runde Augenmaske (Ellipse ums Auge, vorn an der Gesichtskontur
    abgeschnitten) mit Kontur rundum, Schatten unten und einem Käseloch; das Auge bleibt als Loch frei. Nach hinten
    läuft nur ein dünnes dunkles Band durchs Haar bis zum Knoten am Hinterkopf.
    Vorderansicht (zwei Augen): zwei runde Gläser mit Steg, Löcher an den Augen.
    Lage (Durchsicht 4.12.: die Maske saß in manchen Posen auf Kater, Hand, Mund oder Hoodie): das Auge wird nur
    auf Max' Kopf gesucht (kopf_von_max, augen_suchen). Ohne eindeutiges Augenweiß (Augen zu, gebückt, Zähne
    sichtbar) gilt die kleine dunkle Fläche in der oberen Gesichtshälfte (auge_dunkel). fest:
    Ausnahme aus AUGE_FEST: (y, x) des Auges, (y, x vorn, x hinten) für zwei Augen oder "keine". Ohne Haut an der
    Augenstelle keine Maske.
    orig: dasselbe Bild ohne Auflagen. Gibt (y, x) des Auges zurück oder None (keine Maske).
    """
    m = b[..., 3] > 0
    stoff = np.zeros(m.shape, bool)
    for c in STOFF:
        stoff |= farbe(orig, c)
    k = kopf_von_max(orig)
    if k is None or fest == "keine":
        return None
    kopf, box = k
    oben, unten, links, rechts = box
    if fest:
        ay, ax = fest[:2]
        ax_l, frontal = (fest[2], True) if len(fest) == 3 else (ax, False)
    else:
        hell = augen_suchen(orig, box)
        dunkel = auge_dunkel(orig, box)
        if hell and dunkel and abs(hell[0] - dunkel[0]) + abs(hell[1] - dunkel[1]) > 6 and dunkel[0] < hell[0]:
            hell = None        # Weiß unter dem Auge: Zähne
        if hell:
            ay, ax, ax_l, frontal = hell
        elif dunkel:
            ay, ax, ax_l = dunkel
            frontal = False
        else:
            return None
        if not gesicht_sichtbar(orig, ay, (ax + ax_l) // 2 if frontal else ax):
            return None
    stand = (ay, ax)
    # Gesichtskante: erstes freies Pixel rechts vom Auge (nicht der Zeilenrand, davor können Hand oder Arm sein)
    def vorn_in(y):
        x = ax
        while x + 1 < b.shape[1] and m[y, x + 1] and x < ax + 5:
            x += 1
        return x
    loch = np.zeros(m.shape, bool)
    feld = np.zeros(m.shape, bool)

    def ist_auge(y, x):
        px = tuple(b[y, x, :3])
        return px == (255, 255, 255) or (px == (0x18, 0x14, 0x25) and (ax_l - 1 <= x <= ax + 1) and abs(y - ay) <= 1)

    # Runde Maske (Sebastian, 4.12. abends: „wirkt eher wie eine Linie als eine runde Maske“): je Auge eine
    # Ellipse, Seitenansicht etwas hinter das Auge versetzt und vorn an der Gesichtskontur abgeschnitten,
    # Vorderansicht zwei Ellipsen mit Steg über der Nase.
    if frontal:
        mitte_x = (ax + ax_l) / 2.0
        ellipsen = [(ax_l + 0.5, ay, 4.2, 4.0), (ax - 0.5, ay, 4.2, 4.0), (mitte_x, ay - 0.5, 3.0, 1.6)]
    else:
        ellipsen = [(ax - 2.5, ay - 0.3, 6.6, 4.6), (ax + 0.5, ay - 0.3, 5.5, 4.0)]   # vorn bis an die Gesichtskontur (Sebastian 12.12.)
    for y in range(max(0, ay - 6), min(b.shape[0], ay + 7)):
        vorn = vorn_in(y) if m[y, ax] else ax + 4
        for x in range(max(links - 1, (ax_l if frontal else ax) - 10), min(b.shape[1], vorn + 1)):
            if not m[y, x] or stoff[y, x] or (not frontal and x >= vorn):   # Seitenansicht: Gesichtskontur bleibt
                continue
            if not any(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0 for cx, cy, rx, ry in ellipsen):
                continue
            if ist_auge(y, x):
                loch[y, x] = True
            else:
                feld[y, x] = True
    if not feld.any():
        return stand
    if not frontal:                      # nur das zusammenhängende Maskenfeld (keine abgelösten Ecken vor dem Auge)
        lab, n = ndimage.label(feld)
        if n > 1:
            groesse = ndimage.sum(feld, lab, range(1, n + 1))
            feld = lab == (int(np.argmax(groesse)) + 1)
    # Füllung mit Licht oben und Schatten unten, Kontur rundum und um die Augenlöcher
    fy, fx = np.nonzero(feld)
    for y, x in zip(fy, fx):
        b[y, x, :3] = GELB_D if y >= ay + 2 else GELB
    fp = np.pad(feld | loch, 1)
    rand = feld & ~(fp[:-2, 1:-1] & fp[2:, 1:-1] & fp[1:-1, :-2] & fp[1:-1, 2:])
    lp = np.pad(loch, 1)
    um_loch = feld & (lp[:-2, 1:-1] | lp[2:, 1:-1] | lp[1:-1, :-2] | lp[1:-1, 2:])
    b[rand | um_loch, :3] = GELB_K
    # ein Käseloch hinter dem Auge (Seitenansicht), dunkel wie die Kontur, damit es als Loch lesbar ist (Prüffund 54)
    if not frontal:
        for y, x in ((ay - 2, ax - 5), (ay + 1, ax - 6), (ay - 1, ax - 6)):
            if 0 <= y < b.shape[0] and 0 <= x < b.shape[1] and feld[y, x] and not (rand | um_loch)[y, x]:
                b[y, x, :3] = GELB_K
                if y + 1 < b.shape[0] and feld[y + 1, x] and not (rand | um_loch)[y + 1, x]:
                    b[y + 1, x, :3] = GELB_D
                break
        # dünnes Band durchs Haar nach hinten, Knoten am Hinterkopf
        hinten = np.nonzero(kopf[max(0, ay - 2):ay + 2].any(0))[0]
        if len(hinten):
            hx = int(hinten.min())
            for x in range(hx + 1, ax - 8):
                if m[ay - 1, x] and not feld[ay - 1, x]:
                    b[ay - 1, x, :3] = GELB_K
            for dy, dx, c in ((0, 0, GELB_D), (-1, 0, GELB_K), (1, 0, GELB_K), (0, -1, GELB), (1, -1, GELB_D),
                              (1, -2, GELB_K), (-1, -1, GELB_K)):
                y, x = ay + dy, hx + dx
                if 0 <= y < b.shape[0] and 0 <= x < b.shape[1]:
                    b[y, x] = (*c, 255)
    return stand


def umhang(b, welle):
    m = b[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    if len(ys) == 0:
        return
    oben, unten = ys.min(), ys.max()
    hoehe = unten - oben + 1
    y0, y1 = oben + int(hoehe * 0.23), oben + int(hoehe * 0.74)
    neu = np.zeros(m.shape, bool)
    # Außenkante als gerade Linie vom Nacken schräg nach hinten unten (fällt glatt, folgt nicht dem Rücken)
    z0 = np.nonzero(m[y0])[0]
    if len(z0) == 0:
        return
    xn = z0.min()
    for y in range(y0, y1 + 1):
        zeile = np.nonzero(m[y])[0]
        if len(zeile) == 0:
            continue
        t = (y - y0) / max(1, y1 - y0)
        linie = int(round(xn - 2 - (12 + welle) * t))
        rueck = zeile.min()
        for x in range(max(0, min(linie, rueck - 2)), rueck + 8):
            if not m[y, x]:
                neu[y, x] = True
    if not neu.any():
        return
    b[neu] = (*WEISS, 255)
    # Schatten innen (nah am Körper), Kontur außen und unten
    nm = np.pad(neu, 1)
    rand = neu & ~(nm[:-2, 1:-1] & nm[2:, 1:-1] & nm[1:-1, :-2] & nm[1:-1, 2:])
    ny, nx = np.nonzero(neu)
    for y, x in zip(ny, nx):
        if x + 1 < m.shape[1] and m[y, x + 1] and not neu[y, x + 1] and y > y0 + 2:
            b[y, x, :3] = WEISS_S
    # Prüffund 54: eine durchgehende Falte vom Nacken bis zum Saum (statt zwei kurzen Strichen ab halber Höhe)
    for y in range(y0 + 3, y1 + 1):
        t = (y - y0) / max(1, y1 - y0)
        x = int(round(xn - 2 - (12 + welle) * t * 0.5)) - 1
        if 0 <= x < m.shape[1] and neu[y, x]:
            b[y, x, :3] = WEISS_S
            if t > 0.45 and x - 1 >= 0 and neu[y, x - 1]:
                b[y, x - 1, :3] = WEISS_S
    # versetzte Saumecke: außen hängt der Saum tiefer als am Körper (keine waagerechte Unterkante)
    ecke = np.zeros(m.shape, bool)
    for k in range(1, 6):
        y = y1 + k
        if y >= m.shape[0]:
            break
        z = np.nonzero(neu[y1])[0]
        if len(z) == 0:
            break
        xa = int(z.min())
        breite = int(round((z.max() - xa + 1) * (1 - k / 6.0) * 0.7))
        for x in range(xa + (k + 1) // 2, xa + (k + 1) // 2 + breite):
            if 0 <= x < m.shape[1] and not m[y, x]:
                ecke[y, x] = True
    if ecke.any():
        b[ecke] = (*WEISS, 255)
        neu = neu | ecke
        nm = np.pad(neu, 1)
        rand = neu & ~(nm[:-2, 1:-1] & nm[2:, 1:-1] & nm[1:-1, :-2] & nm[1:-1, 2:])
    b[rand, :3] = KONTUR


def _umhang_kontur(b, neu):
    nm = np.pad(neu, 1)
    rand = neu & ~(nm[:-2, 1:-1] & nm[2:, 1:-1] & nm[1:-1, :-2] & nm[1:-1, 2:])
    b[rand, :3] = KONTUR


def umhang_ruecken(b):
    """Gang von hinten (Prüffund 1258): Der Umhang hängt mittig unter der Kapuze über dem Rücken (vor der Figur),
    von den Schultern bis über die Knie, nach unten etwas breiter, mit zwei Falten."""
    m = b[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    if len(ys) == 0:
        return
    oben, unten = ys.min(), ys.max()
    hoehe = unten - oben + 1
    y0, y1 = oben + int(hoehe * 0.21), oben + int(hoehe * 0.72)
    z0 = np.nonzero(m[oben + int(hoehe * 0.26)])[0]
    if len(z0) == 0:
        return
    xl, xr = z0.min(), z0.max()
    cx, hw0 = (xl + xr) / 2.0, (xr - xl) / 2.0 - 2
    neu = np.zeros(m.shape, bool)
    for y in range(y0, y1 + 1):
        t = (y - y0) / max(1, y1 - y0)
        hw = hw0 * min(1.0, 0.55 + 3.0 * t) + 4 * t
        neu[y, max(0, int(round(cx - hw))):int(round(cx + hw)) + 1] = True
    b[neu] = (*WEISS, 255)
    for f in (-0.35, 0.35):
        for y in range(y0 + (y1 - y0) // 3, y1):
            t = (y - y0) / max(1, y1 - y0)
            x = int(round(cx + f * (hw0 + 4 * t)))
            if neu[y, x]:
                b[y, x, :3] = WEISS_S
    _umhang_kontur(b, neu)


def umhang_gebeugt(b):
    """Tiefe Hocke (Prüffund 1412): Umhang als geraffte Falte über dem gebeugten Rücken statt eines Rests unter dem
    Gesäß. Auf jeder Zeile vom Nacken bis zur Hüfte ein Streifen über der Rückenkante (links, der Rücken)."""
    m = b[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    if len(ys) == 0:
        return
    oben, unten = ys.min(), ys.max()
    hoehe = unten - oben + 1
    y0, y1 = oben + int(hoehe * 0.30), oben + int(hoehe * 0.72)
    neu = np.zeros(m.shape, bool)
    for y in range(y0, y1 + 1):
        z = np.nonzero(m[y])[0]
        if len(z) == 0:
            continue
        xl = z.min()
        t = (y - y0) / max(1, y1 - y0)
        neu[y, max(0, xl - 1 - int(3 * t)):xl + 5] = True
    b[neu] = (*WEISS, 255)
    ny, nx = np.nonzero(neu)
    for y, x in zip(ny, nx):
        if x + 1 < m.shape[1] and not neu[y, x + 1]:
            b[y, x, :3] = WEISS_S
    _umhang_kontur(b, neu)


def eigene_gesten_behalten(sp, d, gesamt, w, h, spalten):
    """Die eigenen Gesten des Käsemanns (heldenpose, werfen … aus tools/grafik_w4/gesten_w4.py) stehen im alten
    Blatt hinter Max' Bildern. Sie werden übernommen und wieder hinten angehängt, damit ein neuer Lauf nach einer
    Änderung an max.png sie nicht löscht (5.12.)."""
    jp, pp = DATEN / "max_kaesemann.json", FIG / "max_kaesemann.png"
    if not jp.exists() or not pp.exists():
        return sp
    alt = json.loads(jp.read_text(encoding="utf-8"))
    if alt.get("bild") != [w, h]:
        return sp
    altbild = np.asarray(Image.open(pp).convert("RGBA"))
    sp_alt = int(alt.get("spalten", 0)) or 10 ** 6
    eigene = [(n, a) for n, a in alt["animationen"].items() if n not in d["animationen"]]
    zellen = []
    for name, a in sorted(eigene, key=lambda e: int(e[1]["von"])):
        neu = dict(a, von=gesamt + len(zellen))
        for i in range(int(a["bilder"])):
            r, c = divmod(int(a["von"]) + i, sp_alt)
            zellen.append(altbild[r * h:(r + 1) * h, c * w:(c + 1) * w])
        d["animationen"][name] = neu
    if not zellen:
        return sp
    n = gesamt + len(zellen)
    zeilen = (n + spalten - 1) // spalten if spalten < 10 ** 6 else 1
    breite = (min(n, spalten) if spalten < 10 ** 6 else n) * w
    gross = np.zeros((zeilen * h, breite, 4), np.uint8)
    gross[:min(sp.shape[0], gross.shape[0]), :min(sp.shape[1], breite)] = sp[:gross.shape[0], :breite]
    for k, z in enumerate(zellen):
        r, c = divmod(gesamt + k, spalten)
        gross[r * h:(r + 1) * h, c * w:(c + 1) * w] = z
    return gross


def main():
    d = json.loads((DATEN / "max.json").read_text(encoding="utf-8"))
    w, h = d["bild"]
    spalten = int(d.get("spalten", 0)) or 10 ** 6
    sp = np.asarray(Image.open(FIG / "max.png").convert("RGBA")).copy()
    gesamt = max(int(a["von"]) + int(a["bilder"]) for a in d["animationen"].values())
    nach_bild = {}
    for name, a in d["animationen"].items():
        for i in range(int(a["bilder"])):
            nach_bild[int(a["von"]) + i] = (name, i)
    original = sp.copy()
    for n in range(gesamt):
        r, c = divmod(n, spalten)
        b = sp[r * h:(r + 1) * h, c * w:(c + 1) * w]
        name, i = nach_bild.get(n, ("", 0))
        welle = 2 if name.startswith("walk") and i % 2 else 0
        if name == "gehen_hinten":
            umhang_ruecken(b)
        elif (name, i) == ("aufheben", 3):
            umhang_gebeugt(b)
        else:
            umhang(b, welle)
        o = original[r * h:(r + 1) * h, c * w:(c + 1) * w]
        maske(b, o, AUGE_FEST.get((name, i)))
    sp = eigene_gesten_behalten(sp, d, gesamt, w, h, spalten)
    Image.fromarray(sp).save(FIG / "max_kaesemann.png")
    d["quelle"] = "tools/grafik_w4/kaesemann.py (Max' Blatt mit Käsemaske und Umhang)"
    (DATEN / "max_kaesemann.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if len(sys.argv) > 1:
        bilder = [0, 8, 10, 12, 14]
        o = Image.new("RGBA", (w * len(bilder), h), (120, 90, 60, 255))
        for k, n in enumerate(bilder):
            r, c = divmod(n, spalten)
            o.alpha_composite(Image.fromarray(sp[r * h:(r + 1) * h, c * w:(c + 1) * w]), (k * w, 0))
        o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(sys.argv[1])
    print("max_kaesemann", gesamt, "Bilder")


if __name__ == "__main__":
    main()
