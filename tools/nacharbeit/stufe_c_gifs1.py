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


def nr_93001():
    """Nr. 1 archimedes kopf_kratzen (17 Stellen): vorher 2 Bilder, die Hand sprang an den Kopf und er drehte sich
    dabei um. Jetzt aus dem GIF: Gemini beginnt aufrecht (Bild 0–7, anders als der gebeugte Stand) und endet gebeugt
    wie der Stand (Bild 29). Deshalb läuft die Folge von 29 rückwärts bis 13 (Hand hoch, kratzen) und wieder vor bis
    29 (weiter kratzen, Hand zurück an den Zirkel): Anfang und Ende passen zum Stand, die aufrechten Bilder fallen weg."""
    b = bogen("archimedes")
    neu = _ersetzen(b, "kopf_kratzen", _zellen("archimedes_kratzen", range(13, 30)))
    a = b.anim("kopf_kratzen")
    a["ms"] = 100
    a["folge"] = neu[::-1] + neu[1:]
    # Haar über dem Kopf und Bart vor der Schulter (die Tunika links unten bleibt weiß)
    _haar_toenen("archimedes", "kopf_kratzen", [(0, 50, 0, b.W), (50, 80, 96, b.W)])


def _kopf_bild(stand, kasten, winkel):
    """Kopf des Stands (kasten = y0, y1, x0, x1) um winkel Grad um seine Mitte gedreht (nächster Nachbar),
    im selben Kasten, 12 px Rand rundum für die Drehung."""
    from PIL import Image
    y0, y1, x0, x1 = kasten
    r = 12
    k = np.zeros((y1 - y0 + 2 * r, x1 - x0 + 2 * r, 4), np.uint8)
    k[r:-r, r:-r] = stand[y0:y1, x0:x1]
    if winkel:
        k = np.array(Image.fromarray(k).rotate(winkel, Image.NEAREST))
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


def _kopf_einsetzen(c, stand, kasten, dy, dx, winkel=0, unten_frei=14, ring_px=4):
    """Kopf des Stands verschoben (und gedreht) einsetzen; GIF-Kopfreste im Ring (ring_px) um den Stand-Kopf weg
    (außer im unteren Teil, wo Hals und Kragen anschließen)."""
    from scipy import ndimage
    kopf, (y0, y1, x0, x1) = _kopf_bild(stand, kasten, winkel)
    km = kopf[..., 3] > 0
    c = c.copy()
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
    # Hals unter dem Kinn: GIF-Gesichtsreste (zweites Kinn, Mund, Schnurrbart, wenn Gemini den Kopf tiefer hält)
    # werden Haut; nur Linien, die ganz von Haut umschlossen sind, die Außenkontur bleibt
    hals = ndimage.binary_dilation(km, iterations=12) & ~km
    hals[:unten] = False
    rgb = t[..., :3].astype(int)
    da = t[..., 3] > 0
    haut = da & (rgb[..., 0] > 180) & (rgb[..., 0] - rgb[..., 2] > 25) & (rgb[..., 1] > 130)
    zu = ndimage.binary_closing(haut, np.ones((5, 5), bool)) & da
    hautfarbe = kopf[km & (kopf[..., 0].astype(int) > 180) & (kopf[..., 0].astype(int) - kopf[..., 2] > 25)]
    if len(hautfarbe):
        farbe = np.median(hautfarbe[:, :3], 0).astype(np.uint8)
        farbe = hautfarbe[np.abs(hautfarbe[:, :3].astype(int) - farbe).sum(1).argmin(), :3]
        t[hals & zu & ~haut, :3] = farbe
    t[km] = kopf[km]
    # lose Teile, die ganz im Ring um den Kopf liegen (Strähnenreste), weg
    lab, n = ndimage.label(t[..., 3] > 0, structure=np.ones((3, 3), bool))
    for k in range(1, n + 1):
        teil = lab == k
        if not (teil & ~weit).any():
            t[teil] = 0
    return gif.kleinteile_weg(c, 12)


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
        innen = ndimage.binary_erosion(sw, np.ones((3, 3), bool))
        mitte = da & (mx >= 16) & (mx <= 70) & (rgb[..., 0].astype(int) <= rgb[..., 2].astype(int) + 6)
        rgb[mitte] = grund
        rgb[innen] = schatten
        b.put(an, i, c)


def _kopf_aus_stand(fid, an, kasten, winkel=range(-30, 31, 5), grenze=160, bilder=None):
    """In jedem Bild der Animation den Kopf des Stands einsetzen, der Kopfbewegung des GIFs folgend (Lage und
    Neigung je Bild gesucht). Bilder mit Fehler über grenze und Bilder außerhalb von bilder behalten den GIF-Kopf
    (etwa wenn er von vorn zu sehen ist)."""
    b = bogen(fid)
    st = b.get("idle", 0)
    n = b.anim(an)["bilder"]
    bilder = range(n) if bilder is None else bilder
    lagen = {i: _kopf_lage(b.get(an, i), st, kasten, winkel=winkel) for i in bilder}
    for i, (f, dy, dx, w) in lagen.items():
        if f > grenze:
            continue
        b.put(an, i, _kopf_einsetzen(b.get(an, i), st, kasten, dy, dx, w))
    return lagen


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


def nr_93002():
    """Nr. 2 archimedes_handtuch heureka_posen: vorher 4 Posen, Jubel -> Losrennen sprang. Jetzt aus dem GIF:
    gebeugt mit Zirkel, Freudensprung mit hochgerissenen Armen, Landung in der Hocke (Bild 0–14). Den Lauf des GIFs
    (ab Bild 19) lassen wir weg: danach spricht er 0130 im Stand und rennt erst dann mit „heureka“ los."""
    _alle("archimedes_heureka", "heureka_posen", nummern=range(15))
    _haar_toenen("archimedes_handtuch", "heureka_posen", kopf=(94, 140, 112, 152))


def nr_93003():
    """Nr. 3 beamter_1 gaehnen (11 Stellen): vorher 2 Posen. Jetzt Hand zum Mund, gähnen, zurück zur Rolle.
    Die Sandalen bleiben braun wie im GIF (blaugrau umgefärbt sahen sie wie Klumpen aus)."""
    _alle("beamter_gaehnen", "gaehnen")
    _fuesse_aus_stand("beamter_1", "gaehnen", (128, 153, 52, 94))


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


def nr_93004():
    """Nr. 4 dr_werbepause sprung (vom Podest): vorher 4 Posen, ruckte. Jetzt in die Knie, Sprung, Landung
    (Bild 0–21); ab Bild 22 senkt das GIF das Megafon, das passt nicht zum Stand danach."""
    _alle("werbepause_sprung", "sprung", nummern=range(22))
    _anzug_blau("dr_werbepause", "sprung")
    _kopf_aus_stand("dr_werbepause", "sprung", WERBEPAUSE_KOPF)


def nr_93005():
    """Nr. 5 dr_werbepause rennen: vorher 4 Posen zu 150 ms, Lauf hakte. Jetzt ein ganzer Doppelschritt aus dem
    GIF (Bild 11–21, Bild 22 gleicht Bild 11 wieder) zu 80 ms."""
    _alle("werbepause_rennen", "rennen", 80, nummern=range(11, 22))
    _anzug_blau("dr_werbepause", "rennen")
    _kopf_aus_stand("dr_werbepause", "rennen", WERBEPAUSE_KOPF)


def nr_93006():
    """Nr. 6 dr_werbepause ausrutschen (Bananenschale): vorher 3 Posen ohne Zwischenbild. Jetzt tritt er auf die
    Schale, rutscht weg, fliegt und landet flach auf dem Rücken. Die Schale fliegt mit, solange sie in der Zelle ist."""
    b = bogen("dr_werbepause")
    # GIF-Bild 13 ist verwischt (Augen nur ein weißer Fleck) und fällt aus der Folge
    neu = _alle("werbepause_ausrutschen", "ausrutschen", folge=[k for k in range(30) if k != 13])
    for i in neu:
        b.put("ausrutschen", i, _schale_am_rand_weg(b.get("ausrutschen", i)))
    _anzug_blau("dr_werbepause", "ausrutschen")
    _kopf_aus_stand("dr_werbepause", "ausrutschen", WERBEPAUSE_KOPF, winkel=range(-45, 46, 5), bilder=range(13))


def nr_93007():
    """Nr. 7 gepard rennen: Galopp vorher 4 Bilder, Beine sprangen. Jetzt ein ganzer Galoppsprung aus dem GIF
    (Bild 5–12, Bild 13 gleicht Bild 5) zu 50 ms."""
    _alle("gepard_rennen", "rennen", 50, nummern=range(5, 13))


def nr_93008():
    """Nr. 8 gepard hinlegen: Sitzen -> Liegen vorher in 4 Posen."""
    _alle("gepard_hinlegen", "hinlegen")


def nr_93009():
    """Nr. 9 goblin_1 pickel (Schleife): Spitzhacke schwingen vorher in 3 Posen. Jetzt ausholen über den Kopf,
    zuschlagen, im Stein ruckeln (Bild 1–17), Hacke wieder hoch (Bild 12 rückwärts bis 2)."""
    _alle("goblin_pickel", "pickel", nummern=range(1, 18), folge=list(range(1, 18)) + list(range(12, 1, -1)))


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
