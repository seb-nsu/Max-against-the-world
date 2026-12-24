"""GIF-Überarbeitung Block 1 (Liste Nr. 1–11 aus gif-vorlagen-2026-12-20/liste.md): Animationen aus Sebastians
Gemini-Chat-GIFs vom 20.12.2026, eingepasst mit g1_quellen.py (Farben wie im GIF, nur Magenta-Saum und Krümel weg,
Außenkontur in der Konturfarbe des Stands).

Wird von stufe_c.py geladen; Nummern 93001–93011 = Listennummer + 93000, damit sie nach allen anderen laufen.
"""
import numpy as np

import gif_einpassen as gif  # noqa: E402
from g1_quellen import AUFTRAEGE  # noqa: E402
from stufe_c import bogen, anhaengen  # noqa: F401
from stufe_c_finale import _breiter_bis, _hoeher  # noqa: E402


def _ersetzen(b, an, neue):
    """Alle Bilder der Animation durch neue ersetzen (alte Zellen werden frei); Folge = neue Bilder der Reihe nach."""
    a = b.anim(an)
    leer = np.zeros((b.H, b.W, 4), np.uint8)
    for i in range(a["bilder"]):
        b.put(an, i, leer)
    a["bilder"] = 0
    idx = anhaengen(b, an, neue)
    a["folge"] = list(idx)
    return idx


def _zellen(name, nummern, mindest=8, fid=None):
    """GIF-Zellen aus g1_<name>: Bogen wie im Auftrag erweitern, Krümel weg, Außenkontur wie der Stand."""
    _, fid0, bezug, _, oben, seite, _, _ = AUFTRAEGE[name]
    fid = fid or fid0
    b = bogen(fid)
    _hoeher(b, oben - (b.H - _basis_h(fid)))
    _breiter_bis(b, _basis_w(fid) + 2 * seite)
    rf = gif.randfarbe(b.get(*bezug))
    q = gif.streifen(f"g1_{name}", _basis_w(fid) + 2 * seite)
    aus = []
    for i in nummern:
        c = gif.kleinteile_weg(q[i].copy(), mindest)
        c = gif.saum(c, rf, np.ones(c.shape[:2], bool))
        z = np.zeros((b.H, b.W, 4), np.uint8)
        y0, x0 = b.H - c.shape[0], (b.W - c.shape[1]) // 2
        z[y0:, x0:x0 + c.shape[1]] = c
        aus.append(z)
    return aus


_BASIS_MASSE = {}


def _basis(fid):
    if fid not in _BASIS_MASSE:
        from g1_quellen import basis_zelle
        _BASIS_MASSE[fid] = basis_zelle(fid, "idle", 0).shape[:2]
    return _BASIS_MASSE[fid]


def _basis_h(fid):
    return _basis(fid)[0]


def _basis_w(fid):
    return _basis(fid)[1]


# Kopf (Haar bis Bart) im Stand von archimedes (Bogen schon um 6 px nach oben und 22 px je Seite erweitert)
ARCHIMEDES_KOPF = (23, 73, 86, 122)


# Archimedes 1 und 2 aus PixelLab (gezeichneter Stand-Sprite mit Skeletten bewegt, 21.12.) statt aus dem GIF mit
# eingesetztem Stand-Kopf (PR 144): Gesicht, Haar und Körper bleiben wie gezeichnet, kein Sprung beim Wechsel
ARCHIMEDES_PIXELLAB = True


def _erweitern(name):
    """Bogen wie im Auftrag erweitern (wie _zellen), ohne GIF-Zellen zu laden."""
    _, fid, _, _, oben, seite, _, _ = AUFTRAEGE[name]
    b = bogen(fid)
    _hoeher(b, oben - (b.H - _basis_h(fid)))
    _breiter_bis(b, _basis_w(fid) + 2 * seite)
    return b


def _unten_mittig(b, zellen):
    aus = []
    for c in zellen:
        z = np.zeros((b.H, b.W, 4), np.uint8)
        y0, x0 = b.H - c.shape[0], (b.W - c.shape[1]) // 2
        z[y0:, x0:x0 + c.shape[1]] = c
        aus.append(z)
    return aus


def _archimedes_pixellab():
    """Kopfkratzen: Hand vom Rücken über den Kopf, kratzt, zurück (Hand-Skelette, Körper = Stand; ein erster Versuch
    mit der Hand vor dem Gesicht ist verworfen). Bild 0–3 hoch, 4–10 kratzen (4 Bilder doppelt), 11–13 zurück."""
    b = _erweitern("archimedes_kratzen")
    neu = _ersetzen(b, "kopf_kratzen", _unten_mittig(b, _pixellab("archimedes_kratzen", b.W)))
    a = b.anim("kopf_kratzen")
    a["ms"] = 100
    a["folge"] = [neu[k] for k in [0, 1, 2, 3, 4, 5, 6, 7, 8, 5, 6, 7, 8, 9, 10, 11, 12, 13]]
    # Fable-Review 23.12. (R6-PR-108): die Hand über dem Kopf war eine geschlossene Faust aus Knöchel-Punkten
    for i in neu:
        b.put("kopf_kratzen", i, _hand_mit_fingern(b.get("kopf_kratzen", i)))
    # Heureka: Hocke, Sprung mit hochgerissenen Armen (Zirkel in der Hand), Landung, Stand; Seitenansicht wie der Stand
    b = _erweitern("archimedes_heureka")
    neu = _ersetzen(b, "heureka_posen", _unten_mittig(b, _pixellab("archimedes_heureka", b.W)))
    a = b.anim("heureka_posen")
    a["ms"] = 90
    # Fable-Review 23.12. (R6-PR-107): Stand-Bild an Anfang und Ende (Bild 0 weicht 1734 Pixel vom Stand ab), dazu
    # die hochgerissenen Arme einmal länger (vorher 1,08 s)
    s = anhaengen(b, "heureka_posen", [b.get("idle", 0).copy()])[0]
    a["folge"] = [s] + [neu[k] for k in [0, 1, 2, 3, 4, 5, 4, 5, 4, 5, 6, 7, 8, 9]] + [s]


# Archimedes' Hand beim Kopfkratzen: Konturbraun, Hautschatten, Haut, Hautlicht
HAND_KONTUR, HAND_SCHATTEN, HAND_HAUT, HAND_LICHT = (62, 39, 49), (184, 111, 80), (194, 133, 105), (228, 166, 114)


def _hand_mit_fingern(c, unter_y=36):
    """PixelLab zeichnete die Hand über dem Kopf als Faust aus Kontur- und Schattenpunkten im Schachbrett. Diese Fläche
    (beide Farben dicht beieinander, über unter_y) wird eine Hand: Haut mit Licht oben und Schatten unten, Kontur
    außen, zwei Fingerfugen in der unteren Hälfte und drei Fingerkuppen, die 2 px ins Haar greifen (nur wo Haar ist)."""
    from scipy import ndimage
    ist = lambda f: (c[..., :3] == f).all(-1) & (c[..., 3] > 0)  # noqa: E731
    k = np.ones((3, 3))
    m = (ndimage.convolve(ist(HAND_KONTUR).astype(int), k) >= 3) & (ndimage.convolve(ist(HAND_SCHATTEN).astype(int), k) >= 3)
    m[unter_y:] = False
    lab, n = ndimage.label(ndimage.binary_closing(m))
    if not n:
        return c
    g = ndimage.sum(m, lab, range(1, n + 1))
    m = lab == 1 + int(np.argmax(g))
    if m.sum() < 40:
        return c
    m = ndimage.binary_fill_holes(ndimage.binary_dilation(m) & (ist(HAND_KONTUR) | ist(HAND_SCHATTEN) | ist(HAND_HAUT)
                                                               | ist((24, 20, 37))))
    nn = c.copy()
    ys, xs = np.nonzero(m)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    nn[m, :3] = HAND_HAUT
    nn[m & (np.arange(c.shape[0])[:, None] <= y0 + 2), :3] = HAND_LICHT
    nn[m & (np.arange(c.shape[0])[:, None] >= y1 - 3), :3] = HAND_SCHATTEN
    nn[m & ~ndimage.binary_erosion(m), :3] = HAND_KONTUR
    w = x1 - x0
    for f in (1, 2):
        fx = x0 + round(f * w / 3)
        for y in range(y0 + (y1 - y0) // 2, y1 + 1):
            if m[y, fx]:
                nn[y, fx, :3] = HAND_KONTUR
    for f in range(3):
        a, e = x0 + round(f * w / 3) + 1, x0 + round((f + 1) * w / 3) - 1
        for x in range(a, e + 1):
            for dy, farbe in ((1, HAND_HAUT), (2, HAND_KONTUR)):
                if c[y1 + dy, x, 3] > 0:
                    nn[y1 + dy, x, :3] = farbe
        for x in (a - 1, e + 1):
            if x0 <= x <= x1 and c[y1 + 1, x, 3] > 0:
                nn[y1 + 1, x, :3] = HAND_KONTUR
    return nn


def nr_93001():
    """Nr. 1 archimedes kopf_kratzen (17 Stellen): vorher 2 Bilder, die Hand sprang an den Kopf und er drehte sich
    dabei um. Jetzt aus dem GIF: Gemini beginnt aufrecht (Bild 0–7, anders als der gebeugte Stand) und endet gebeugt
    wie der Stand (Bild 29). Deshalb läuft die Folge von 29 rückwärts bis 13 (Hand hoch, kratzen) und wieder vor bis
    29 (weiter kratzen, Hand zurück an den Zirkel): Anfang und Ende passen zum Stand, die aufrechten Bilder fallen weg."""
    if ARCHIMEDES_PIXELLAB:
        _archimedes_pixellab()
        return
    b = bogen("archimedes")
    neu = _ersetzen(b, "kopf_kratzen", _zellen("archimedes_kratzen", range(13, 30)))
    a = b.anim("kopf_kratzen")
    a["ms"] = 100
    a["folge"] = neu[::-1] + neu[1:]
    # Kopf aus dem Stand (Haar, Gesicht und Konturen wie gezeichnet, Sebastian 21.12.), der Arm, der im Haar kratzt,
    # bleibt aus dem GIF davor; Vergleichsbild mit gesenktem Arm ist das letzte (GIF-Bild 29)
    _kopf_aus_stand("archimedes", "kopf_kratzen", ARCHIMEDES_KOPF, winkel=range(-20, 21, 5), unten_frei=26,
                    arm_vor_kopf=len(neu) - 1)


def _kopf_bild(stand, kasten, winkel, mit_hals=False):
    """Kopf des Stands (kasten = y0, y1, x0, x1) um winkel Grad um seine Mitte gedreht (nächster Nachbar),
    im selben Kasten, 12 px Rand rundum für die Drehung. mit_hals: zusätzlich die Maske des Halses, unten aus dem
    Kasten um 16 px verlängert und mitgedreht (wo der Hals unter dem eingesetzten Kopf verlaufen darf)."""
    from PIL import Image
    y0, y1, x0, x1 = kasten
    r = 12
    k = np.zeros((y1 - y0 + 2 * r, x1 - x0 + 2 * r, 4), np.uint8)
    k[r:-r, r:-r] = stand[y0:y1, x0:x1]
    hals = None
    if mit_hals:
        h = np.zeros(k.shape[:2], np.uint8)
        unten = k[-r - 3:-r, ..., 3] > 0
        spalten = unten.any(0)
        h[-r - 6:, spalten] = 255
        hals = h
    if winkel:
        k = np.array(Image.fromarray(k).rotate(winkel, Image.NEAREST))
        if hals is not None:
            hals = np.array(Image.fromarray(hals).rotate(winkel, Image.NEAREST))
    if mit_hals:
        return k, (y0 - r, y1 + r, x0 - r, x1 + r), hals > 0
    return k, (y0 - r, y1 + r, x0 - r, x1 + r)


def _haar_toenen(fid, an, bereich=None, kopf=None, weiss=(255, 255, 255), haar=(192, 203, 220)):
    """Weißes Haar wie im Stand blaugrau: weiße Pixel, die nicht an Haut grenzen (Augenweiß bleibt weiß), entweder
    in bereich (Liste von Kästen y0, y1, x0, x1) oder um den Kopf: kopf = Kasten des Kopfs im Stand, dessen Lage und
    Neigung je Bild gesucht wird (6 px Rand)."""
    from scipy import ndimage
    b = bogen(fid)
    st = b.get("idle", 0)
    for i in range(b.anim(an)["bilder"]):
        c = b.get(an, i).copy()
        rgb = c[..., :3].astype(int)
        w = (c[..., :3] == weiss).all(-1) & (c[..., 3] > 0)
        haut = (c[..., 3] > 0) & (rgb[..., 0] > 150) & (rgb[..., 0] - rgb[..., 2] > 60)
        nah = ndimage.binary_dilation(haut, iterations=2)
        im = np.zeros(w.shape, bool)
        for y0, y1, x0, x1 in bereich or []:
            im[y0:y1, x0:x1] = True
        if kopf is not None:
            _, dy, dx, wi = _kopf_lage(c, st, kopf, winkel=range(-60, 61, 5))
            k, (y0, y1, x0, x1) = _kopf_bild(st, kopf, wi)
            km = np.zeros(w.shape, bool)
            km[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = k[..., 3] > 0
            im |= ndimage.binary_dilation(km, iterations=6)
        c[w & im & ~nah, :3] = haar
        b.put(an, i, c)


def _kopf_lage(c, stand, kasten, suche=50, winkel=(0,)):
    """Wie _kopf_lage_fest, aber bei vielen Winkeln erst in 15°-Schritten, dann ±5° um den besten."""
    winkel = list(winkel)
    if len(winkel) <= 13:
        return _kopf_lage_fest(c, stand, kasten, suche, winkel)
    grob = _kopf_lage_fest(c, stand, kasten, suche, winkel[::3])
    return _kopf_lage_fest(c, stand, kasten, suche, [w for w in winkel if abs(w - grob[3]) <= 10])


def _kopf_lage_fest(c, stand, kasten, suche=50, winkel=(0,)):
    """Wo und wie gedreht der Kopf des Stands im GIF-Bild c am besten liegt: (Fehler, dy, dx, winkel).
    Fehler = mittlerer Farbabstand je Kopfpixel, fehlende Pixel zählen 300."""
    best = None
    for w in winkel:
        kopf, (y0, y1, x0, x1) = _kopf_bild(stand, kasten, w)
        km = kopf[..., 3] > 0
        kf = kopf[..., :3].astype(int)

        def fehler(dy, dx):
            t = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
            ta = t[..., 3] > 0
            d = np.minimum(np.abs(t[..., :3].astype(int) - kf).sum(-1), 300)
            return (d[km & ta].sum() + 300 * (km & ~ta).sum()) / km.sum()

        def passt(dy, dx):
            return y0 + dy >= 0 and x0 + dx >= 0 and y1 + dy <= c.shape[0] and x1 + dx <= c.shape[1]

        # grob in 3er-Schritten, dann fein um den besten Punkt
        g = min((fehler(dy, dx), dy, dx) for dy in range(-suche, suche + 1, 3)
                for dx in range(-suche, suche + 1, 3) if passt(dy, dx))
        f = min((fehler(dy, dx), dy, dx) for dy in range(g[1] - 3, g[1] + 4) for dx in range(g[2] - 3, g[2] + 4)
                if passt(dy, dx))
        if best is None or f[0] < best[0]:
            best = (*f, w)
    return best


def _kopf_einsetzen(c, stand, kasten, dy, dx, winkel=0, unten_frei=14, ring_px=4, glieder=False):
    """Kopf des Stands verschoben (und gedreht) einsetzen; GIF-Kopfreste im Ring (ring_px) um den Stand-Kopf weg
    (außer im unteren Teil, wo Hals und Kragen anschließen)."""
    from scipy import ndimage
    kopf, (y0, y1, x0, x1), halsmaske = _kopf_bild(stand, kasten, winkel, mit_hals=True)
    km = kopf[..., 3] > 0
    c = c.copy()
    alt = c.copy()
    t = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
    ring = ndimage.binary_dilation(km, iterations=ring_px) & ~km
    unten = np.nonzero(km.any(1))[0].max() - unten_frei
    ring[unten:] = False
    t[ring] = 0
    # abstehende GIF-Haarsträhnen weiter außen: schwarze Pixel im 10-px-Ring weg
    weit = ndimage.binary_dilation(km, iterations=10) & ~km
    weit[unten:] = False
    t[weit & (t[..., :3].max(-1) < 40)] = 0
    # dünne Striche (Umriss abstehender Strähnen) im Ring weg: was ein 3×3-Öffnen nicht übersteht
    m = t[..., 3] > 0
    t[weit & m & ~ndimage.binary_opening(m, np.ones((3, 3), bool))] = 0
    # Hals unter dem Kinn: GIF-Gesichtsreste (zweites Kinn, Mund, Schnurrbart, wenn Gemini den Kopf tiefer hält).
    # Haut außerhalb des verlängerten Stand-Halses fällt weg samt ihrer Umrisslinie; Linien, die im Hals ganz von
    # Haut umschlossen sind, werden Haut; der Hals bekommt an den Seiten wieder eine Kontur.
    hals = ndimage.binary_dilation(km, iterations=12) & ~km
    hals[:unten] = False
    rgb = t[..., :3].astype(int)
    da = t[..., 3] > 0
    haut = da & (rgb[..., 0] > 180) & (rgb[..., 0] - rgb[..., 2] > 25) & (rgb[..., 1] > 130)
    dunkel = da & (rgb.max(-1) < 70)
    erlaubt = ndimage.binary_dilation(halsmaske, iterations=1)
    weg = hals & haut & ~erlaubt
    weg |= hals & dunkel & ndimage.binary_dilation(weg, iterations=1) & ~ndimage.binary_dilation(haut & ~weg)
    t[weg] = 0
    haut &= ~weg
    zu = ndimage.binary_closing(haut, np.ones((5, 5), bool)) & (t[..., 3] > 0)
    hautfarbe = kopf[km & (kopf[..., 0].astype(int) > 180) & (kopf[..., 0].astype(int) - kopf[..., 2] > 25)]
    if len(hautfarbe):
        farbe = np.median(hautfarbe[:, :3], 0).astype(np.uint8)
        farbe = hautfarbe[np.abs(hautfarbe[:, :3].astype(int) - farbe).sum(1).argmin(), :3]
        t[hals & zu & ~haut, :3] = farbe
    rand = km & ~ndimage.binary_erosion(km)
    if rand.any():
        werte, anzahl = np.unique(kopf[rand][:, :3], axis=0, return_counts=True)
        kontur = werte[anzahl.argmax()]
        da = t[..., 3] > 0
        offen = hals & haut & ndimage.binary_dilation(~da, iterations=1)
        t[offen, :3] = kontur
    t[km] = kopf[km]
    if glieder:
        # Arme und Hände, die am Kopf vorbeigehen, bleiben aus dem GIF: Hautflächen (ohne Linien), die weit über
        # den Ring hinausreichen; das GIF-Gesicht endet an Bart und Haar und bleibt weg
        ta = alt[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
        h = _haut(ta)
        lab, n = ndimage.label(h)
        aussen = ~ndimage.binary_dilation(km, iterations=10)
        for k in range(1, n + 1):
            teil = lab == k
            if (teil & aussen).sum() >= 15:
                zurueck = ndimage.binary_dilation(teil, iterations=1) & (ta[..., 3] > 0) & ~km
                t[zurueck] = ta[zurueck]
    # lose Teile, die ganz im Ring um den Kopf liegen (Strähnenreste), weg
    lab, n = ndimage.label(t[..., 3] > 0, structure=np.ones((3, 3), bool))
    for k in range(1, n + 1):
        teil = lab == k
        if not (teil & ~weit).any():
            t[teil] = 0
    # lose Haarsträhnen etwas weiter weg (fliegendes Haar aus dem GIF), die weder Kopf noch Körper berühren
    nah = np.zeros(c.shape[:2], bool)
    nah[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = ndimage.binary_dilation(km, iterations=12)
    nah = ndimage.binary_dilation(nah, iterations=12)
    if glieder:
        # fliegende helle GIF-Haarstraehne hinter dem Kopf (über der Kinnhöhe), Tuch und Haut bleiben
        rgb = c[..., :3].astype(int)
        hell = (c[..., 3] > 0) & (rgb.min(-1) > 150) & (rgb.max(-1) - rgb.min(-1) < 45)
        oben = np.zeros(c.shape[:2], bool)
        oben[:y0 + dy + unten] = True
        kopfbereich = np.zeros(c.shape[:2], bool)
        kopfbereich[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = km
        straehne = hell & oben & nah & ~kopfbereich
        c[straehne] = 0
        # Umrissreste der Strähne: dünne Striche dort weg
        m = c[..., 3] > 0
        c[ndimage.binary_dilation(straehne, iterations=2) & m & ~ndimage.binary_opening(m, np.ones((3, 3), bool))
          & ~kopfbereich] = 0
        lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
        for k in range(1, n + 1):
            teil = lab == k
            if teil.sum() < 200 and not (teil & ~nah).any():
                c[teil] = 0
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
    for k in range(1, n + 1):
        teil = lab == k
        if teil.sum() < 200 and not (teil & ~nah).any():
            c[teil] = 0
    return gif.kleinteile_weg(c, 12)


def _augen_mitte(c):
    """Mitte der weißen Augen (weiße Flecken, die vor allem an Haut grenzen; der weiße Kragen grenzt an den Anzug)
    oder None."""
    from scipy import ndimage
    rgb = c[..., :3].astype(int)
    da = c[..., 3] > 0
    weiss = da & (rgb.min(-1) > 235)
    haut = da & (rgb[..., 0] > 180) & (rgb[..., 0] - rgb[..., 2] > 25) & (rgb[..., 1] > 130)
    lab, n = ndimage.label(weiss)
    best = []
    for k in range(1, n + 1):
        teil = lab == k
        if teil.sum() < 3:
            continue
        rand = ndimage.binary_dilation(teil, iterations=2) & ~teil
        anteil = (haut & rand).sum() / max(1, rand.sum())
        best.append((anteil, k))
    best = [k for a, k in sorted(best, reverse=True)[:2] if a > 0.25]
    if not best:
        return None
    ys, xs = np.nonzero(np.isin(lab, best))
    return ys.mean(), xs.mean()


def _anzug_blau(fid, an, grund=(72, 77, 107), schatten=(38, 43, 68)):
    """Anzug wie im Stand dunkelblau statt schwarz: GIF-Schwarz (alle Kanäle unter 16) im Innern von Flächen
    (nicht dünne Linien und Kontur) wird zum Schattenblau des Stands, die dunklen Zwischentöne (Kanäle bis 70, nicht
    rötlich) zum Grundblau."""
    from scipy import ndimage
    b = bogen(fid)
    for i in range(b.anim(an)["bilder"]):
        c = b.get(an, i).copy()
        rgb = c[..., :3]
        da = c[..., 3] > 0
        mx = rgb.max(-1)
        sw = da & (mx < 16)
        # Haar um den Kopf (von vorn, mit weißen Augen) bleibt schwarz wie im Stand
        mitte_augen = _augen_mitte(c)
        if mitte_augen is not None:
            yy, xx = np.mgrid[:c.shape[0], :c.shape[1]]
            nah = (yy - mitte_augen[0]) ** 2 + (xx - mitte_augen[1]) ** 2 < 24 ** 2
            da = da & ~nah
            sw &= ~nah
        innen = ndimage.binary_erosion(sw, np.ones((3, 3), bool))
        mitte = da & (mx >= 16) & (mx <= 70) & (rgb[..., 0].astype(int) <= rgb[..., 2].astype(int) + 6)
        rgb[mitte] = grund
        rgb[innen] = schatten
        b.put(an, i, c)


def _kopf_aus_stand(fid, an, kasten, winkel=range(-30, 31, 5), grenze=160, bilder=None, unten_frei=14,
                    arm_vor_kopf=None, glieder=False):
    """In jedem Bild der Animation den Kopf des Stands einsetzen, der Kopfbewegung des GIFs folgend (Lage und
    Neigung je Bild gesucht). Bilder mit Fehler über grenze und Bilder außerhalb von bilder behalten den GIF-Kopf
    (etwa wenn er von vorn zu sehen ist). arm_vor_kopf = Nummer des GIF-Bilds mit gesenktem Arm: ein Arm, der vor
    dem Kopf liegt, bleibt aus dem GIF (siehe _arm_maske)."""
    b = bogen(fid)
    st = b.get("idle", 0)
    n = b.anim(an)["bilder"]
    bilder = range(n) if bilder is None else bilder
    lagen = {i: _kopf_lage(b.get(an, i), st, kasten, winkel=winkel) for i in range(n)}
    for i in bilder:
        f, dy, dx, w = lagen[i]
        if f > grenze:
            continue
        c = b.get(an, i)
        neu = _kopf_einsetzen(c, st, kasten, dy, dx, w, unten_frei=unten_frei, glieder=glieder)
        if arm_vor_kopf is not None:
            _, ry, rx, _ = lagen[arm_vor_kopf]
            arm = _arm_maske(c, np.roll(np.roll(b.get(an, arm_vor_kopf), dy - ry, 0), dx - rx, 1), kasten[0] + dy,
                             kasten[2] + dx)
            neu[arm] = c[arm]
        b.put(an, i, neu)
    return lagen


def _haut(c):
    rgb = c[..., :3].astype(int)
    return (c[..., 3] > 0) & (rgb[..., 0] > 150) & (rgb[..., 0] - rgb[..., 2] > 50)


def _arm_maske(c, ref, oben, links):
    """Arm vor dem Kopf: Haut im Bild c, die im Vergleichsbild ref (gleicher Kopf, Arm unten, auf die Kopflage
    verschoben) keine Haut ist, rechts von links und bis 25 px unter dem Kopfkasten; dazu alle Haut über dem
    Scheitel (Hand im Haar). Lücken bis 5 px geschlossen, samt 1-px-Umriss."""
    from scipy import ndimage
    box = np.zeros(c.shape[:2], bool)
    box[:oben + 75, links - 25:] = True
    a = _haut(c) & ~ndimage.binary_dilation(_haut(ref), iterations=2) & box
    a = ndimage.binary_opening(a, np.ones((2, 2), bool))
    a |= _haut(c) & (np.arange(c.shape[0])[:, None] < oben + 2) & box
    a = ndimage.binary_closing(a, np.ones((5, 5), bool))
    return ndimage.binary_dilation(a, iterations=1) & (c[..., 3] > 0)


def _alle(name, an, ms=100, nummern=range(30), folge=None, fid=None):
    """Animation aus den GIF-Bildern nummern; folge in GIF-Nummern (Standard: nummern der Reihe nach)."""
    fid = fid or AUFTRAEGE[name][1]
    b = bogen(fid)
    nummern = list(nummern)
    neu = _ersetzen(b, an, _zellen(name, nummern, fid=fid))
    a = b.anim(an)
    a["ms"] = ms
    a["folge"] = [neu[nummern.index(k)] for k in (folge or nummern)]
    return neu


def _schale_am_rand_weg(c):
    """Nur die Figur und eine ganze Bananenschale behalten: die Schale fällt weg, sobald sie den Zellrand berührt
    (fliegt aus dem Bild), ebenso Umriss-Reste und Schwindel-Sternchen."""
    from scipy import ndimage
    m = c[..., 3] > 0
    lab, n = ndimage.label(m, structure=np.ones((3, 3), bool))
    if n < 2:
        return c
    g = ndimage.sum(m, lab, range(1, n + 1))
    figur_k = 1 + int(np.argmax(g))
    r, gg, bl = (c[..., k].astype(int) for k in range(3))
    gelb = m & (r > 150) & (gg > 110) & (bl < 90) & (r - bl > 100)
    rand = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    for k in range(1, n + 1):
        teil = lab == k
        schale = (gelb & teil).sum() > 0.3 * teil.sum() and teil.sum() >= 60 and k not in rand
        if k != figur_k and not schale:
            c[teil] = 0
    return c


HANDTUCH_KOPF = (94, 140, 112, 152)


def nr_93002():
    """Nr. 2 archimedes_handtuch heureka_posen: vorher 4 Posen, Jubel -> Losrennen sprang. Jetzt aus dem GIF:
    gebeugt mit Zirkel, Freudensprung mit hochgerissenen Armen, Landung in der Hocke (Bild 0–14). Den Lauf des GIFs
    (ab Bild 19) lassen wir weg: danach spricht er 0130 im Stand und rennt erst dann mit „heureka“ los."""
    if ARCHIMEDES_PIXELLAB:
        return  # schon in nr_93001
    _alle("archimedes_heureka", "heureka_posen", nummern=range(15))
    _haar_toenen("archimedes_handtuch", "heureka_posen", kopf=HANDTUCH_KOPF)
    lagen = _kopf_aus_stand("archimedes_handtuch", "heureka_posen", HANDTUCH_KOPF, winkel=range(-60, 61, 5),
                            unten_frei=20, grenze=999, glieder=True)


def nr_93003():
    """Nr. 3 beamter_1 gaehnen (11 Stellen): vorher 2 Posen. Jetzt Hand zum Mund, gähnen, zurück zur Rolle.
    Die Sandalen bleiben braun wie im GIF (blaugrau umgefärbt sahen sie wie Klumpen aus)."""
    _alle("beamter_gaehnen", "gaehnen")
    _fuesse_aus_stand("beamter_1", "gaehnen", (128, 153, 52, 94))
    _creme_zu_haut("beamter_1", "gaehnen")


def _creme_zu_haut(fid, an, creme=(234, 212, 170), haut=(232, 183, 150), rolle_ab_x=55, mindest=15):
    """Gemini streute Pergament-Creme als Lichtpunkte in Gesicht, Arme und Beine, die Haut wirkte beim Gähnen heller
    als im Stand (Sebastian 22.12.). Creme bleibt nur in Flächen der Schriftrolle (ab rolle_ab_x und mindestens
    mindest Pixel groß), alles andere wird Hautton."""
    from scipy import ndimage
    b = bogen(fid)
    for i in range(b.anim(an)["bilder"]):
        c = b.get(an, i).copy()
        m = (c[..., :3] == creme).all(-1) & (c[..., 3] > 0)
        lab, n = ndimage.label(m, np.ones((3, 3), bool))
        for k, sl in enumerate(ndimage.find_objects(lab), 1):
            teil = lab == k
            if teil.sum() < mindest or sl[1].start < rolle_ab_x:
                c[teil, :3] = haut
        b.put(an, i, c)


def _creme(c):
    rgb = c[..., :3].astype(int)
    return (c[..., 3] > 0) & (rgb[..., 0] > 200) & (rgb[..., 1] > 175) & (rgb[..., 2] > 110) & (rgb[..., 2] < 205)


def _fuesse_aus_stand(fid, an, kasten):
    """Füße samt Schuhen aus dem Stand (die Füße bewegen sich im GIF nicht, Gemini färbte aber die Sandalen um);
    die Schriftrolle des GIFs bleibt darüber."""
    y0, y1, x0, x1 = kasten
    b = bogen(fid)
    st = b.get("idle", 0)[y0:y1, x0:x1]
    sm = (st[..., 3] > 0) & ~_creme(st)
    from scipy import ndimage
    sr = ndimage.binary_dilation(_creme(st), iterations=2)
    sm &= ~(sr & (st[..., :3].max(-1) < 60))  # Umriss der Stand-Rolle gehört nicht zum Fuß
    naechst = ndimage.distance_transform_edt(~sm, return_distances=False, return_indices=True)
    for i in range(b.anim(an)["bilder"]):
        c = b.get(an, i).copy()
        t = c[y0:y1, x0:x1]
        rolle = _creme(t)
        alt = t.copy()
        t[~rolle] = 0
        t[sm & ~rolle] = st[sm & ~rolle]
        # wo im Stand die Rolle vor dem Fuß lag, im GIF aber Fuß ist: mit der nächsten Stand-Fußfarbe füllen
        loch = sr & (alt[..., 3] > 0) & ~rolle & ~sm
        if loch.any():
            t[loch] = st[tuple(i[loch] for i in naechst)]
        # Rollenumriss: dunkle GIF-Pixel direkt an der Rolle bleiben
        rand = ndimage.binary_dilation(rolle) & ~rolle & (alt[..., 3] > 0) & (alt[..., :3].max(-1) < 110)
        t[rand] = alt[rand]
        b.put(an, i, c)


# Kopf (Haar bis Kinn) im Stand von dr_werbepause: y0, y1, x0, x1
WERBEPAUSE_KOPF = (61, 110, 177, 215)


MEGAFON_GRAU = (130, 131, 134)  # Rohr und Trichterrand im Stand
MEGAFON_ROSA = (229, 193, 177)  # Trichter (auch Hautton; der linke Fleck ist das Megafon)


def _megafon_fuellen(c, r=3):
    """PixelLab ließ das Grau des Megafons (Rohr, Trichterrand) durchsichtig, nur die Umrisse blieben (Animations-
    prüfung 24.12.: Hintergrund scheint durch und flackert). Um den Trichter (linker rosa Fleck) die Lücken innerhalb
    der Umrisse schließen (Schließen mit Radius r, Löcher füllen) und mit dem Grau aus dem Stand füllen."""
    from scipy.ndimage import binary_closing, binary_fill_holes, label
    c = c.copy()
    al = c[..., 3] > 0
    rosa = al & (np.abs(c[..., :3].astype(int) - MEGAFON_ROSA).sum(-1) < 30)
    lb, n = label(rosa, np.ones((3, 3)))
    flecken = [k for k in range(1, n + 1) if (lb == k).sum() >= 20]
    if not flecken:
        return c
    k = min(flecken, key=lambda k: np.where(lb == k)[1].min())
    ys, xs = np.where(lb == k)
    y0, y1 = max(0, ys.min() - 6), min(c.shape[0], ys.max() + 14)
    x0, x1 = max(0, xs.min() - 6), min(c.shape[1], xs.max() + 16)  # Rohr rechts unter dem Trichter
    sub = al[y0:y1, x0:x1]
    yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
    zu = np.pad(sub, r + 1)
    zu = binary_fill_holes(binary_closing(zu, yy * yy + xx * xx <= r * r))[r + 1:-r - 1, r + 1:-r - 1]
    neu = zu & ~sub
    feld = c[y0:y1, x0:x1]
    feld[neu, :3] = MEGAFON_GRAU
    feld[neu, 3] = 255
    return c


def nr_93004():
    """Nr. 4 dr_werbepause sprung (vom Podest): vorher 4 Posen, ruckte. PR 144 nahm das GIF (in die Knie, Sprung,
    Landung); im Fable-Review (23.12., R6-PR-106) fehlten dort der Stern auf dem Karton und im Flug das Punktmuster
    der Unterschenkel, und die Folge endete in der Landehocke. Jetzt PixelLab: der gezeichnete Stand mit Skeletten aus
    den GIF-Bildern 1–14 (Hocke, Absprung, Flug), dann Fall und Landung (Flugskelette nach unten versetzt) und zurück
    über die Hockbilder in den Stand. Die PixelLab-Bilder sind 256×256 aus der Zelle bei (64, 7)."""
    b = bogen("dr_werbepause")
    q = _pixellab("werbepause_sprung", 256)
    zellen = []
    for c in q:
        z = np.zeros((b.H, b.W, 4), np.uint8)
        z[7:263, 64:320] = c
        zellen.append(_megafon_fuellen(z))
    zellen[-1] = b.get("idle", 0).copy()
    _ersetzen(b, "sprung", zellen)
    b.anim("sprung")["ms"] = 100


def nr_93005():
    """Nr. 5 dr_werbepause rennen: dieselben 12 Bilder wie im Paket P4/P6 (PR 151 und 153: PixelLab-Gang mit Stern
    auf dem Karton und Punktmuster auf beiden Beinen); die GIF-Fassung aus PR 144 verlor beides (R6-PR-106).
    Bildgleich übernommen, damit beide PRs dasselbe zeigen."""
    b = bogen("dr_werbepause")
    _ersetzen(b, "rennen", _pixellab("werbepause_rennen", b.W))
    a = b.anim("rennen")
    a["ms"] = 76
    a.pop("folge", None)
    a["schritt_px"] = 300


# Stern auf dem Karton (Stand: 25 Pixel in 92,58,38 mitten auf der Kartonfläche 175,135,109). Das GIF malte den
# Karton ohne Stern; er wird je Bild an der Kartonmitte in der Lage wie im Stand eingesetzt.
KARTON = (175, 135, 109)
STERN = (92, 58, 38)


def _karton(c):
    from scipy import ndimage
    m = (c[..., :3] == KARTON).all(-1) & (c[..., 3] > 0)
    lab, n = ndimage.label(m)
    if not n:
        return None
    g = ndimage.sum(m, lab, range(1, n + 1))
    return ndimage.binary_fill_holes(lab == 1 + int(np.argmax(g)))


def _stern_auf_karton(fid, an):
    from scipy import ndimage
    b = bogen(fid)
    st = b.get("idle", 0)
    t = (st[..., :3] == STERN).all(-1) & (st[..., 3] > 0)
    kb = ndimage.binary_fill_holes(_karton(st) | t)
    cy, cx = ndimage.center_of_mass(kb)
    muster = [(y - cy, x - cx) for y, x in zip(*np.nonzero(t))]
    for i in range(b.anim(an)["bilder"]):
        c = b.get(an, i).copy()
        k = _karton(c)
        if k is None or k.sum() < 0.5 * kb.sum():
            continue
        ky, kx = ndimage.center_of_mass(k)
        for dy, dx in muster:
            y, x = int(round(ky + dy)), int(round(kx + dx))
            if 0 <= y < c.shape[0] and 0 <= x < c.shape[1] and k[y, x]:
                c[y, x, :3] = STERN
        b.put(an, i, c)


def _beine_kuerzen(c, kuerzer, ab_y=150, schnitt=86):
    """Liegend waren die Beine rund 35 px länger als im Stand (R6-PR-106): im Beinband (ab Zeile ab_y) die Spalten
    schnitt bis schnitt+kuerzer herausnehmen, Unterschenkel und Füße rücken nach rechts an. Die Stelle 86 liegt in
    allen Liegebildern mitten im geraden Unterschenkel (glattester Saum)."""
    n = c.copy()
    n[ab_y:, kuerzer:schnitt + kuerzer] = c[ab_y:, :schnitt]
    n[ab_y:, :kuerzer] = 0
    return n


def _beine_stauchen(c, kuerzer, ab_y=150, drehpunkt=175):
    """Wie _beine_kuerzen, für die schräg fallenden Beine: links vom Drehpunkt waagerecht stauchen (kein Knick)."""
    n = c.copy()
    src = (np.arange(drehpunkt - kuerzer) * drehpunkt / (drehpunkt - kuerzer)).astype(int)
    band = c[ab_y:, :drehpunkt].copy()
    n[ab_y:, :drehpunkt] = 0
    n[ab_y:, kuerzer:drehpunkt] = band[:, src]
    return n


def nr_93006():
    """Nr. 6 dr_werbepause ausrutschen (Bananenschale): vorher 3 Posen ohne Zwischenbild. Jetzt tritt er auf die
    Schale, rutscht weg, fliegt und landet flach auf dem Rücken. Die Schale fliegt mit, solange sie in der Zelle ist."""
    b = bogen("dr_werbepause")
    # GIF-Bild 13 ist verwischt (Augen nur ein weißer Fleck) und fällt aus der Folge
    neu = _alle("werbepause_ausrutschen", "ausrutschen", folge=[k for k in range(30) if k != 13])
    for i in neu:
        c = _schale_am_rand_weg(b.get("ausrutschen", i))
        # Staubwolke beim Aufprall weg: große weiße Flächen (Augen und Kragen sind klein) samt ihrem Umriss
        from scipy import ndimage
        weiss = (c[..., :3].min(-1) > 200) & (c[..., 3] > 0)
        lab, n = ndimage.label(weiss)
        if n:
            g = ndimage.sum(weiss, lab, range(1, n + 1))
            wolke = np.isin(lab, 1 + np.nonzero(g > 60)[0])
            if wolke.any():
                c[wolke] = 0
                m = c[..., 3] > 0
                umriss = ndimage.binary_dilation(wolke, iterations=2) & m & ~ndimage.binary_opening(m, np.ones((3, 3), bool))
                c[umriss] = 0
        b.put("ausrutschen", i, gif.kleinteile_weg(c, 25))
    _anzug_blau("dr_werbepause", "ausrutschen")
    # Stand-Kopf nur, solange er im Profil steht (Bild 0–5); ab dem Wegrutschen schaut er im GIF erschrocken nach
    # vorn, ein eingesetzter Profilkopf ließ dort Reste eines zweiten Gesichts am Hals (Sebastian 21.12.)
    _kopf_aus_stand("dr_werbepause", "ausrutschen", WERBEPAUSE_KOPF, bilder=range(6))
    # Megafon am Boden (Bild 18–29): im Griff blieben Reste der Hand (Haut, Ärmel, Konturstriche; Sebastian 22.12.).
    # Im Griffkasten wird alles außer Umriss- und Grifffarben grau, schwarze Striche nur am Außenrand bleiben.
    for i in range(18, b.anim("ausrutschen")["bilder"]):
        b.put("ausrutschen", i, _griff_sauber(b.get("ausrutschen", i)))
    # Fable-Review 23.12. (R6-PR-106): Stern auf dem Karton, liegend 20 % zu lang (Bild 17 im Fall gestaucht, ab
    # Bild 18 liegt er: 35 px aus dem Unterschenkel)
    _stern_auf_karton("dr_werbepause", "ausrutschen")
    b.put("ausrutschen", 17, _beine_stauchen(b.get("ausrutschen", 17), 26))
    for i in range(18, b.anim("ausrutschen")["bilder"]):
        b.put("ausrutschen", i, _beine_kuerzen(b.get("ausrutschen", i), 35))
    # Animationsprüfung 24.12.: Augen in Bild 15–17 nur ein Hautring (Augenweiß und Pupille einsetzen), weißer
    # Kragen nur in Bild 0–5 (Stand hat dunklen Kragen), Bild 0–6 standen 7 px über der Fußlinie (Schale bleibt liegen)
    for i, mitte in WERBEPAUSE_AUGEN.items():
        b.put("ausrutschen", i, _auge_einsetzen(b.get("ausrutschen", i), mitte))
    for i in range(6):
        b.put("ausrutschen", i, _kragen_dunkel(b.get("ausrutschen", i)))
    for i in range(7):
        b.put("ausrutschen", i, _ohne_schale_runter(b.get("ausrutschen", i), 7))


# Augenmitte (y, x) im Liegen, wo PixelLab/GIF nur den Augenring zeichnete; Auge 7×5 wie in Bild 18
WERBEPAUSE_AUGEN = {15: (177, 263), 16: (182, 272), 17: (177, 269)}
_AUGE = (".WWWWW.", "WWWWWWW", "WWWPPWW", "WWWPPWW", ".WWWWW.")


def _auge_einsetzen(c, mitte, weiss=(250, 250, 246), pupille=(3, 2, 5)):
    c = c.copy()
    cy, cx = mitte
    for r, zeile in enumerate(_AUGE):
        for q, z in enumerate(zeile):
            y, x = cy - 2 + r, cx - 3 + q
            if z != "." and c[y, x, 3] > 0:
                c[y, x, :3] = weiss if z == "W" else pupille
    return c


def _kragen_dunkel(c, kasten=(95, 120, 168, 216), farbe=(38, 43, 68)):
    """Weiß unter dem Kinn (GIF-Hemdkragen) in Anzugblau wie der Kragen im Stand."""
    c = c.copy()
    y0, y1, x0, x1 = kasten
    t = c[y0:y1, x0:x1]
    t[(t[..., :3].min(-1) > 200) & (t[..., 3] > 0), :3] = farbe
    return c


def _ohne_schale_runter(c, d):
    """Figur d px nach unten, die Bananenschale am Boden (gelb unterhalb y 215 samt dunklem Umriss) bleibt liegen."""
    from scipy import ndimage
    rgb = c[..., :3].astype(int)
    al = c[..., 3] > 0
    gelb = al & (rgb[..., 0] > 150) & (rgb[..., 1] > 100) & (rgb[..., 0] - rgb[..., 2] > 70)
    gelb[:215] = False
    schale = gelb | (ndimage.binary_dilation(gelb, iterations=2) & al & (rgb.max(-1) < 120))
    figur = c.copy()
    figur[schale] = 0
    n = np.zeros_like(c)
    n[d:] = figur[:-d]
    n[schale] = c[schale]
    return gif.kleinteile_weg(n, 6)  # Krümel, wo Umriss von Schale und Schuh sich teilten


def _griff_sauber(c, kasten=(232, 257, 224, 244), grau=(130, 131, 134)):
    from scipy import ndimage
    y0, y1, x0, x1 = kasten
    n = c.copy()
    t = n[y0:y1, x0:x1]
    aussen = ndimage.binary_dilation(n[..., 3] == 0, np.ones((3, 3), bool))[y0:y1, x0:x1]
    behalten = aussen.copy()
    for f in ((72, 77, 107), (38, 43, 68), (28, 28, 46), grau, (37, 77, 127)):
        behalten |= (t[..., :3] == f).all(-1)
    t[(t[..., 3] > 0) & ~behalten, :3] = grau
    return n


def nr_93007():
    """Nr. 7 gepard rennen: Galopp vorher 4 Bilder, Beine sprangen. Jetzt ein ganzer Galoppsprung aus dem GIF
    (Bild 5–12, Bild 13 gleicht Bild 5) zu 50 ms."""
    _alle("gepard_rennen", "rennen", 50, nummern=range(5, 13))
    # Animationsprüfung 24.12.: lief 12 px über der Fußlinie (tiefster Fuß y 96, Stand 108) und in Bild 5 blieb rotes
    # Stirnband an der Vorderpfote (unterhalb y 60 in Beinfarbe)
    b = bogen("gepard")
    for i in range(b.anim("rennen")["bilder"]):
        c = b.get("rennen", i)
        n = np.zeros_like(c)
        n[12:] = c[:-12]
        rgb = n[..., :3].astype(int)
        rot = (n[..., 3] > 0) & (rgb[..., 0] > 150) & (rgb[..., 1] < 90) & (rgb[..., 2] < 90)
        rot[:60] = False
        n[rot, :3] = (182, 114, 83)
        b.put("rennen", i, n)


def _pixellab(name, w):
    """Zellen aus pl1_<name> (PixelLab, 21.12.2026: Skelett-Animation des Spiel-Sprites bzw. Übergang mit
    festgehaltenem Anfangs- und Endbild, Erzeugung im Thread „GIFs einbauen 1 mit PixelLab“)."""
    return gif.streifen(f"pl1_{name}", w)


# Gepard-Kopf im Stand (y0, y1, x0, x1) und das Auge darin mit Tränenstreifen. PixelLab zeichnete das Auge als
# dunklen Klecks (Sebastian 21.12. „bis auf die Augen“): Stand-Auge je Hinlegebild an der Lage des Kopfs einsetzen.
# Lagen (Drehung in Grad, dy, dx) einmal über die Deckung des gedrehten Stand-Kopfs gesucht, Bild für Bild von der
# vorigen Lage aus (±9°, ±10 px); ab Bild 14 wird das Liegebild kleiner, dort bleibt das gezeichnete Auge.
GEPARD_KOPF = (6, 30, 92, 120)
GEPARD_AUGE = (15, 22, 104, 113)
GEPARD_AUGE_LAGEN = [(6, 3, 6), (6, 6, 13), (0, 15, 19), (-3, 18, 22), (-6, 21, 21), (-9, 24, 21), (-12, 27, 21), (-9, 32, 21), (-3, 42, 23), (0, 51, 27), (0, 54, 29), (0, 57, 32), (0, 58, 32), (0, 64, 30)]


def _auge_aus_stand(st, c, winkel, dy, dx):
    from PIL import Image
    y0, y1, x0, x1 = GEPARD_KOPF
    a0, a1, b0, b1 = GEPARD_AUGE
    r = 8
    k = np.zeros((y1 - y0 + 2 * r, x1 - x0 + 2 * r, 4), np.uint8)
    k[r:-r, r:-r] = st[y0:y1, x0:x1]
    m = np.zeros(k.shape[:2], np.uint8)
    m[a0 - y0 + r:a1 - y0 + r, b0 - x0 + r:b1 - x0 + r] = 255
    if winkel:
        k = np.array(Image.fromarray(k).rotate(winkel, Image.NEAREST))
        m = np.array(Image.fromarray(m).rotate(winkel, Image.NEAREST))
    m = (m > 0) & (k[..., 3] > 0)
    n = c.copy()
    yy, xx = y0 - r + dy, x0 - r + dx
    n[yy:yy + k.shape[0], xx:xx + k.shape[1]][m] = k[m]
    return n


def nr_93008():
    """Nr. 8 gepard hinlegen: Sitzen -> Liegen vorher in 4 Posen. Die GIF-Fassung (PR 144) wechselte zu Gemini-
    Flecken und lag am Ende größer da als im Sitzen. Jetzt PixelLab: der gezeichnete Stand-Gepard duckt sich und
    legt sich hin (Skelette aus dem GIF, Flecken dunkel wie im Stand), danach Übergang ins Liegebild. Das Liegebild
    gepard_liegt war rund 20 % größer als der sitzende Gepard (Stirnband 23 statt 19 px, Sebastian 21.12.): jetzt
    auf 83 % verkleinert, Flecken dunkler, und es ist zugleich das letzte Hinlegebild (kein Sprung beim Wechsel)."""
    b = bogen("gepard")
    st = b.get("idle", 0)
    zellen = [_auge_aus_stand(st, c, *lage) if i < len(GEPARD_AUGE_LAGEN) else c
              for i, (c, lage) in enumerate(zip(_pixellab("gepard_hinlegen", b.W), GEPARD_AUGE_LAGEN + [None] * 9))]
    # Übergang ins kleinere Liegebild: Lage von Hand am vergrößerten Bild gesetzt (Sebastian 22.12.: Augen im
    # Abschlussbild passten nicht)
    zellen[14] = _auge_aus_stand(st, zellen[14], 3, 67, 35)
    zellen[15] = _auge_aus_stand(st, zellen[15], 0, 65, 34)
    liegt = _pixellab("gepard_liegt", 129)[0]
    ende = np.zeros((b.H, b.W, 4), np.uint8)
    ende[b.H - liegt.shape[0]:, 154 - liegt.shape[1]:154] = liegt
    ende = _auge_aus_stand(st, ende, 0, 65, 34)
    liegt = ende[b.H - liegt.shape[0]:, 154 - liegt.shape[1]:154]
    neu = _ersetzen(b, "hinlegen", zellen + [ende])
    b.anim("hinlegen")["ms"] = 80
    # Liegebild genau über dem letzten Hinlegebild: Fußpunkt in der Zellmitte, rechter Rand wie im Hinlegen
    bl = bogen("gepard_liegt")
    z = np.zeros((bl.H, bl.W, 4), np.uint8)
    x0 = bl.W // 2 + (154 - liegt.shape[1]) - b.W // 2
    z[bl.H - liegt.shape[0]:, x0:x0 + liegt.shape[1]] = liegt
    bl.put("idle", 0, z)
    return neu


def nr_93009():
    """Nr. 9 goblin_1 pickel (Schleife): Spitzhacke schwingen vorher in 3 Posen. Seit 23.12. PixelLab-Skelett-
    Animation des Stand-Sprites (Skelette aus den GIF-Bildern, Fable-Review R6-PR-110: im GIF schrumpfte der Kopf
    beim Ausholen auf drei Viertel). Bild 0–7 ausholen über den Kopf, 8 zuschlagen, 9–10 Hacke im Stein, dann die
    Hacke über den Schlag wieder hoch (rückwärts bis 0). Drei verschmierte PixelLab-Bilder sind aussortiert."""
    b = bogen("goblin_1")
    _, fid, _, _, oben, seite, _, _ = AUFTRAEGE["goblin_pickel"]
    _hoeher(b, oben - (b.H - _basis_h(fid)))  # Zelle wie beim GIF-Einbau (170×137), darin liegt das Stand-Bild
    _breiter_bis(b, _basis_w(fid) + 2 * seite)
    neu = _ersetzen(b, "pickel", _pixellab("goblin_pickel", b.W))
    a = b.anim("pickel")
    a["ms"] = 100
    a["folge"] = [neu[k] for k in list(range(11)) + [10] + list(range(9, -1, -1))]
    # Übergang Stand (Hacke auf der Schulter) <-> erstes Ausholbild (PixelLab pixminimax, beide Enden fest,
    # 23.12. neu, weil das erste Bild jetzt größer ist; Bilder mit Wischbögen aussortiert)
    _uebergang("goblin_1", "pickel", "goblin_uebergang")


def _uebergang(fid, an, name):
    """PixelLab-Übergangsbilder vor die Folge und rückwärts hinter ihr erstes Bild hängen."""
    b = bogen(fid)
    a = b.anim(an)
    folge = list(a["folge"])
    tr = anhaengen(b, an, _pixellab(name, b.W))
    a = b.anim(an)
    # endet die Folge nicht auf ihrem ersten Bild, kommt es vor dem Rückweg noch einmal (an dieses schließt der
    # Übergang an); die Indizes bleiben gültig, auch wenn anhaengen die Animation umziehen lässt
    zurueck = [] if folge[-1] == folge[0] else [folge[0]]
    a["folge"] = list(tr) + folge + zurueck + list(tr)[::-1]


def nr_93010():
    """Nr. 10 hausmeister und modell_0815 wischen (Schleife, gleiche Grafik): vorher 3 Bilder. Jetzt aus dem GIF:
    Mopp aus dem Stand nach vorn schieben und wischen (Bild 6–21), dann zurück zum aufrechten Mopp (12 bis 7)."""
    for fid in ("hausmeister", "modell_0815"):
        _alle("hausmeister_wischen", "wischen", nummern=range(6, 22), folge=list(range(6, 22)) + list(range(12, 6, -1)),
              fid=fid)


def nr_93011():
    """Nr. 11 hofkater abziehen (vor 0290): vorher 4 Posen. Jetzt aus dem GIF: Schwanz holt aus, er steht auf,
    Schwanz hoch (Bild 0–12), bleibt kurz stehen und setzt sich wieder (rückwärts). Das Weggehen danach ist
    „weggehen“."""
    _alle("hofkater_abziehen", "abziehen", nummern=range(13), folge=list(range(13)) + [12] * 8 + list(range(11, -1, -1)))
    # Übergang Stand <-> erstes GIF-Bild (PixelLab, 21.12.): Kopf und Haltung sprangen beim Wechsel
    _uebergang("hofkater", "abziehen", "hofkater_uebergang")
