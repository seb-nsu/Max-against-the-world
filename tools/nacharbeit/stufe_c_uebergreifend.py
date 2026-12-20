"""Stufe C, übergreifend: Figurenbögen und Gegenstände aus der Aufstellung (offene Funde ab 14.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np

from stufe_c import bogen, farbe  # noqa: F401
from stufe_c_welt3 import kasten  # noqa: F401


def nr_215():
    """max_ente: Haar fast schwarz statt Max' Dunkelbraun. Haarfläche auf Max' Brauntöne (115,62,57 / 82,44,41 /
    69,37,34), nur im Kopfbereich; Konturen bleiben."""
    b = bogen("max_ente")
    tabelle = {(62, 49, 39): (115, 62, 57), (44, 29, 23): (82, 44, 41), (30, 20, 9): (69, 37, 34),
               (17, 12, 8): (69, 37, 34)}
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            c = b.get(an, i)
            kopf = kasten(b.H, b.W, 0, 0, b.W, 48)
            for alt, neu in tabelle.items():
                c[kopf & farbe(c, alt)] = (*neu, 255)
            b.put(an, i, c)


def _icon(name):
    """Gegenstands-Icon aus BASIS als RGBA-Array (Icons haben keinen Bogen)."""
    import io

    import numpy as np
    from PIL import Image

    from stufe_c import _git
    return np.array(Image.open(io.BytesIO(_git(f"game/grafik/gegenstaende/{name}.png"))).convert("RGBA"))


def _icon_speichern(name, c):
    from PIL import Image

    from stufe_c import R
    Image.fromarray(c).save(R / "game/grafik/gegenstaende" / f"{name}.png")


def nr_186():
    """omas_kekse_ofenwarm schrumpfte gegenüber der kalten Tüte (24 statt 34 px breit). Jetzt dieselbe Tüte wie
    kalt, die hellen Kekse goldbraun und warm, dunkle Fugen warmbraun, zwei kurze Dampfkringel in den freien
    oberen Ecken."""
    import numpy as np
    c = _icon("omas_kekse_kalt")
    rgb = c[..., :3].astype(int)
    oben = np.zeros(c.shape[:2], bool)
    oben[:13] = True
    # Keksfarben: beige mit kleinem Rot-Grün-Abstand (Tütenpapier hat r-g ~45)
    hell = oben & (c[..., 3] > 0) & (rgb[..., 1] > 110) & (rgb[..., 0] - rgb[..., 1] < 35)
    l = rgb[hell].sum(-1)
    warm = np.where(l[:, None] > 500, [236, 170, 74], np.where(l[:, None] > 420, [214, 142, 58], [170, 100, 40]))
    c[hell, :3] = warm
    fuge = oben & (c[..., 3] > 0) & (rgb.sum(-1) < 140) & (np.abs(rgb[..., 0] - 38) + np.abs(rgb[..., 2] - 68) > 12)
    c[fuge, :3] = (92, 44, 26)
    dampf = (232, 232, 240, 255)
    for x, y in [(4, 5), (3, 4), (3, 3), (4, 2), (5, 1), (4, 0), (27, 3), (28, 2), (28, 1), (27, 0)]:
        if c[y, x, 3] == 0:
            c[y, x] = dampf
    _icon_speichern("omas_kekse_ofenwarm", c)



def _zellen(b):
    """Alle Bilder eines Bogens einmal (Animation, Index), auch wenn Animationen sich Bilder teilen."""
    gesehen = set()
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            k = a["von"] + i
            if k not in gesehen:
                gesehen.add(k)
                yield an, i


def nr_167():
    """schmidt_ohne_brille: Ohne Brille blieb ein winziges Auge auf großer heller Gesichtsfläche. Über dem Auge steht
    jetzt eine Braue (5 px, dunkelbraun, zwei Zeilen über dem Augenweiß), und das Auge ist hinten um einen dunklen
    Pixel stärker gefasst. Gefunden wird das Auge in jedem Bild über sein Weiß im Kopfbereich."""
    import numpy as np
    from scipy import ndimage
    b = bogen("schmidt_ohne_brille")
    haut, braue, lid = (245, 190, 166), (91, 50, 40), (55, 25, 20)
    for an, i in _zellen(b):
        c = b.get(an, i)
        weiss = farbe(c, (242, 242, 240))
        weiss[36:] = False   # Kopf; darunter liegt das Hemd
        lab, n = ndimage.label(weiss)
        if not n:
            continue
        k = 1 + int(np.argmax(ndimage.sum(weiss, lab, range(1, n + 1))))
        ys, xs = np.nonzero(lab == k)
        y0, x0, x1 = ys.min(), xs.min(), xs.max()
        for x in range(x0 - 1, x1 + 2):
            if farbe(c, haut)[y0 - 3, x]:
                c[y0 - 3, x] = (*braue, 255)
        for y in (y0, y0 + 1):
            if farbe(c, haut)[y, x1 + 2]:
                c[y, x1 + 2] = (*lid, 255)
        b.put(an, i, c)


# ---------------------------------------------------------------- Feinschliff übergreifend (20.12.)
# Nummer 90000 + Fundnummer: läuft nach allen anderen Korrekturen der Bögen (die erwarten teils die alten Pixel).

def _lage_wie(c, ref, kasten, weite=8):
    """Versatz (dy, dx), unter dem der Kasten aus ref in Bild c am besten wiederkehrt, und der Anteil gleicher
    Pixel (nur deckende Pixel von ref zählen)."""
    x0, y0, x1, y1 = kasten
    r = ref[y0:y1, x0:x1]
    deck = r[..., 3] > 0
    n = max(1, int(deck.sum()))
    best = (0.0, 0, 0)
    for dy in range(-weite, weite + 1):
        for dx in range(-weite, weite + 1):
            ya, xa = y0 + dy, x0 + dx
            if ya < 0 or xa < 0 or ya + (y1 - y0) > c.shape[0] or xa + (x1 - x0) > c.shape[1]:
                continue
            t = c[ya:ya + (y1 - y0), xa:xa + (x1 - x0)]
            gleich = (np.abs(t[..., :3].astype(int) - r[..., :3].astype(int)).sum(-1) < 30) & deck & (t[..., 3] > 0)
            q = gleich.sum() / n
            if q > best[0]:
                best = (q, dy, dx)
    return best


def _wie_stand_setzen(fid, kasten, punkte, mindest=0.75, bezug=("idle", 0), nur_deckend=True):
    """Kleine Pixelkorrektur am Stand (punkte: Liste (x, y, rgb), rgb None = durchsichtig) in jedes Bild des Bogens übernehmen, in dem der
    Kasten um die Stelle (gleiche Farben, bis 8 px verschoben) wiederkehrt. Bilder mit anderer Haltung an der
    Stelle bleiben unverändert. Gibt die Zahl der geänderten Bilder zurück."""
    b = bogen(fid)
    ref = b.get(*bezug)
    n = 0
    for an, i in _zellen(b):
        c = b.get(an, i)
        q, dy, dx = _lage_wie(c, ref, kasten)
        if q < mindest:
            continue
        for x, y, rgb in punkte:
            yy, xx = y + dy, x + dx
            if not (0 <= yy < c.shape[0] and 0 <= xx < c.shape[1]):
                continue
            if rgb is None:                     # Pixel entfernen
                c[yy, xx] = 0
            elif c[yy, xx, 3] > 0 or not nur_deckend:
                c[yy, xx, :3] = rgb
                c[yy, xx, 3] = 255
        b.put(an, i, c)
        n += 1
    return n


def _farbe_ist(c, rgb):
    return (c[..., 3] > 0) & (c[..., :3] == rgb).all(-1)


def _alle_bilder(fid, f):
    """f(c) -> c auf jedes Bild des Bogens anwenden."""
    b = bogen(fid)
    for an, i in _zellen(b):
        b.put(an, i, f(b.get(an, i)))


def nr_90163():
    """opa_hologramm: Brille und Haar gingen in der Projektion verloren. Ein dunkler Cyan-Steg auf der Brille und
    eine weiße Haarzacke (überall, wo der Kopf wie im Stand liegt)."""
    steg = (30, 100, 140)
    _wie_stand_setzen("opa_hologramm", (22, 14, 44, 34),
                      [(34, 21, steg), (35, 21, steg), (36, 21, steg),
                       (26, 17, (255, 255, 255)), (25, 18, (255, 255, 255)), (24, 19, (255, 255, 255))])


def nr_90164():
    """tourist: Wange/Hals und Gewand gingen ineinander über. Die rosa Haut direkt über dem Gewand (2 px, unter dem
    Kinn) wird Halsschatten, eine Stufe dunkler."""
    gewand, gesicht, schatten = (228, 59, 68), (246, 117, 122), (212, 90, 98)

    def f(c):
        g = _farbe_ist(c, gewand)
        unten = np.zeros_like(g)
        for k in (2, 3):            # zwischen Haut und Gewand liegt die Konturzeile
            unten[:-k] |= g[k:]
        m = _farbe_ist(c, gesicht) & unten
        c[m, :3] = schatten
        return c
    _alle_bilder("tourist", f)


def nr_90165():
    """pixel_ziege: Vom Cyan des Halsband-Lautsprechers war im Fell nichts zu sehen. Vorn am roten Band (vorderster,
    unterster Bandpixel) sitzt jetzt ein kleiner cyanfarbener Lichtpunkt."""
    band, cyan = (228, 59, 68), (64, 224, 240)

    def f(c):
        ys, xs = np.nonzero(_farbe_ist(c, band))
        if len(xs) < 8:
            return c
        k = int(np.argmax(xs * 2 + ys))
        y, x = ys[k], xs[k]
        for xx in (x, x - 1):
            if _farbe_ist(c[y:y + 1, xx:xx + 1], band).all():
                c[y, xx, :3] = cyan
        return c
    _alle_bilder("pixel_ziege", f)


def nr_90169():
    """flamingos: Drei gleich gestempelte Standfüße. Beim mittleren Flamingo ist die Ferse angehoben, die Zehen
    stehen schräg auf dem Boden (die Gruppe bleibt synchron)."""
    b = bogen("flamingos")
    st = b.get("idle", 0)
    bein = tuple(int(v) for v in st[80, 46, :3])
    weg = [(46, 82), (46, 83), (46, 84)] + [(x, 83) for x in range(47, 52)] + [(x, 84) for x in range(47, 54)]
    neu = [(47, 82), (48, 83), (49, 84), (50, 84), (51, 84), (52, 84)]
    _wie_stand_setzen("flamingos", (40, 60, 60, 85), [(x, y, None) for x, y in weg] + [(x, y, bein) for x, y in neu],
                      nur_deckend=False, mindest=0.85)


def nr_90170():
    """flimmer: Die Körnung am unteren Rand verschwand im gleich grauen Rauschraum. Der innere Rand der unteren
    Körperhälfte (2 px) wird zu einem zusammenhängenden dunkleren Grau, die Körnung innen bleibt."""
    from scipy import ndimage

    def f(c):
        m = c[..., 3] > 0
        if not m.any():
            return c
        ys = np.nonzero(m.any(1))[0]
        mitte = (ys.min() + ys.max()) // 2
        hell = c[..., :3].astype(int).sum(-1) > 200
        rand = m & ~ndimage.binary_erosion(m, iterations=3) & hell
        rand[:mitte] = False
        g = c[rand, :3].astype(int)
        c[rand, :3] = np.clip(g.mean(1, keepdims=True) * 0.62, 0, 255).astype(np.uint8) + np.array([0, 0, 4], np.uint8)
        return c
    _alle_bilder("flimmer", f)


def nr_90172():
    """sicherheitsmann: Schwarzer Ärmel auf schwarzem Sakko, Hose verschwand im dunklen Empfang. Eine graubraune
    Lichtkante an der Außenseite des vorderen Hosenbeins (Bilder mit Standbeinen wie im Stand)."""
    licht = (84, 76, 72)
    b = bogen("sicherheitsmann")
    st = b.get("idle", 0)
    punkte = []
    for y in range(128, 204):
        xs = np.nonzero(st[y, :, 3] > 0)[0]
        if len(xs) > 3:
            punkte.append((int(xs.max()) - 1, y, licht))
    _wie_stand_setzen("sicherheitsmann", (90, 125, 140, 205), punkte, mindest=0.9)


def nr_90173():
    """hermes: Die hautfarbenen Füße lasen sich auf hellem Sand schwach. Die unterste Hautzeile jedes Fußes (über der
    Kontur) wird Hautschatten, damit die Sohle als dunklere Unterkante lesbar ist."""
    def f(c):
        h = c.shape[0]
        haut = _farbe_ist(c, HERMES_HAUT)
        for y in range(h - 14, h - 1):
            unter = ~haut[y + 1] & (c[y + 1, :, 3] > 0)
            m = haut[y] & unter
            c[y, m, :3] = HERMES_SCHATTEN
        return c
    _alle_bilder("hermes", f)


HERMES_HAUT = (232, 183, 150)
HERMES_SCHATTEN = (196, 140, 112)


def nr_90174():
    """orakel_oma: Das Blech ragte als dunkle Spitze aus den Handschuhen. Vordere Blechkante in einer zweiten
    Metallstufe, ein Keks als heller Fleck."""
    b = bogen("orakel_oma")
    st = b.get("idle", 0)
    metall, keks = (118, 118, 130), (214, 168, 108)
    punkte = []
    for x in range(108, 119):
        ys = [y for y in range(96, 106) if st[y, x, 3] and st[y, x, :3].astype(int).sum() < 150]
        if ys:
            punkte.append((x, min(ys), metall))
    punkte += [(x, y, keks) for x in (100, 101, 102) for y in (101, 102)]
    _wie_stand_setzen("orakel_oma", (86, 94, 122, 110), punkte, mindest=0.8)


def nr_90175():
    """zeldina_finale: Der dünne dunkle Zauberstab verschwand vor dem Dachbodenholz. Rechts neben dem Stab zwischen
    Hand und Spitze eine durchgehende helle Kante."""
    b = bogen("zeldina_finale")
    st = b.get("idle", 0)
    kante = (196, 176, 132)
    punkte = []
    for y in range(27, 52):
        xs = [x for x in range(92, 116) if st[y, x, 3] and st[y, x, :3].astype(int).sum() < 160]
        if xs:
            x = max(xs) + 1
            if not st[y, x, 3]:
                punkte.append((x, y, kante))
    _wie_stand_setzen("zeldina_finale", (92, 24, 118, 56), punkte, mindest=0.8, nur_deckend=False)


def nr_90176():
    """xxl_ziege: Auf der großen Flanke häuften sich gleichartige kurze dunkle Kerben. Kerben aus höchstens 3 Pixeln,
    die nicht an der Außenkante hängen, werden Fell (Farbe der Nachbarn); die längeren bleiben als Büschel."""
    from scipy import ndimage

    def f(c):
        m = c[..., 3] > 0
        innen = ndimage.binary_erosion(m, iterations=4)
        dunkel = m & (c[..., :3].astype(int).sum(-1) < 200)
        lab, n = ndimage.label(dunkel)
        if not n:
            return c
        gr = ndimage.sum(dunkel, lab, range(1, n + 1))
        weg = np.isin(lab, 1 + np.nonzero(gr <= 3)[0]) & innen
        for y, x in zip(*np.nonzero(weg)):
            nb = c[max(0, y - 1):y + 2, max(0, x - 2):x + 3].reshape(-1, 4)
            nb = nb[(nb[:, 3] > 0) & (nb[:, :3].astype(int).sum(1) >= 200)]
            if len(nb):
                c[y, x, :3] = np.median(nb[:, :3], 0).astype(np.uint8)
        return c
    _alle_bilder("xxl_ziege", f)


def nr_90214():
    """leonidas (mit 150): Die Außenkontur war breiter und flächiger als bei den anderen Figuren. Wo sie doppelt
    liegt (Konturpixel am Rand mit Konturpixel direkt dahinter), fällt der äußere Pixel weg: 1 px wie bei Max.
    Blau und Pose bleiben."""
    def f(c):
        m = c[..., 3] > 0
        dunkel = m & (c[..., :3].astype(int).sum(-1) < 110)
        h, w = m.shape
        weg = np.zeros_like(m)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            ys, xs = np.nonzero(dunkel)
            for y, x in zip(ys, xs):
                ya, xa, yi, xi = y - dy, x - dx, y + dy, x + dx
                if 0 <= ya < h and 0 <= xa < w and 0 <= yi < h and 0 <= xi < w:
                    if not m[ya, xa] and dunkel[yi, xi]:
                        yj, xj = yi + dy, xi + dx
                        if 0 <= yj < h and 0 <= xj < w and m[yj, xj]:
                            weg[y, x] = True
        c[weg] = 0
        return c
    _alle_bilder("leonidas", f)


def nr_90216():
    """dr_werbepause: Er hielt eine leere braune Tafel. Darauf jetzt ein großer dunkler Stern (Werbe-Stern, ohne
    Wörter), überall, wo die Tafel wie im Stand liegt."""
    stern = ["...#...", "...#...", "#######", ".#####.", "..###..", ".##.##.", "##...##"]
    farbe_ = (92, 58, 38)
    punkte = [(230 + x, 97 + y, farbe_) for y, z in enumerate(stern) for x, ch in enumerate(z) if ch == "#"]
    _wie_stand_setzen("dr_werbepause", (224, 86, 266, 118), punkte, mindest=0.8)


def nr_90171():
    """opa: Die zwei dunklen Werkzeuggruppen in der Jackentasche waren schwarze Knäuel. Ein heller
    Schraubendrehergriff und eine einzelne Zangenbacke vor dem geschlossenen Taschenschatten."""
    griff, griff_dunkel, backe = (236, 196, 60), (176, 132, 30), (156, 162, 178)
    _wie_stand_setzen("opa", (92, 100, 114, 122),
                      [(102, 105, griff), (103, 105, griff), (102, 106, griff), (103, 106, griff_dunkel),
                       (102, 107, griff_dunkel), (103, 107, griff_dunkel),
                       (104, 110, backe), (104, 111, backe), (105, 112, backe), (105, 113, backe)])


def nr_90177():
    """oma: Der feine obere Brillenbügel hatte zwischen Ohr und Glas eine Lücke und ging im Raum verloren. Zwei
    dunkle Pixel schließen ihn."""
    buegel = (24, 12, 16)
    _wie_stand_setzen("oma", (72, 26, 96, 38), [(78, 30, buegel), (79, 30, buegel)], mindest=0.85)
