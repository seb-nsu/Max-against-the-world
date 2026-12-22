"""GIF-Liste Nr. 12–22 (Thread „GIFs einbauen 2“, 20.12.2026): Sebastians Gemini-Chat-GIFs in die Figurenbögen.

Quellen: gif2_quellen.py (Projektordner gif-einbau-2-2026-12-20/gifs/<Nr>.gif → quellen/stufe_c/g2_<name>.png).
Bewegung, Kleidung und Farben bleiben wie im GIF (nur auf die Palette des ganzen Bogens gerundet); hier fallen nur
Magenta-Reste, lose Pixel und der Außenrand in Fremdfarbe weg. Funktionen nr_950<Listennummer>; sie laufen nach
allen Fundkorrekturen und ersetzen die alte Bildfolge der Bewegung ganz. Nicht eingebaut: 12 Kalle entsetzt (GIF
hebt den Koffer auf und sprüht Funken, der Stand danach hat den Koffer am Boden), 16 Max kapsel_aufstehen (wird im
Spiel nicht mehr abgespielt, welt_3.gd nutzt w3_kapsel_max_v02.png), 19 Max aufrappeln (GIF beginnt im Stehen ohne
Pixel auf dem Kopf, die Szene beginnt im Sitzen mit Pixel auf dem Kopf).
"""
import numpy as np
from scipy import ndimage

import gif_einpassen as gif  # noqa: E402
from stufe_c import bogen, anhaengen  # noqa: F401
from stufe_c_welt3 import breiter
from stufe_c_finale import _hoeher

MAGENTA_REST = 190, 150, 150   # r über, b über, g unter: Hintergrundreste wie in _d5_bilder


def _sauber(c, rf, mindest=6):
    c = c.copy()
    r, g, bl = (c[..., k].astype(int) for k in range(3))
    c[(r > MAGENTA_REST[0]) & (bl > MAGENTA_REST[1]) & (g < MAGENTA_REST[2])] = 0
    c = gif.kleinteile_weg(c, mindest)
    return gif.saum(c, rf, np.ones(c.shape[:2], bool))


def _quelle(fid, name, breite=None, oben=0):
    """GIF-Zellen der Quelle; breite: Zellbreite der Quelle (sonst die des Bogens), oben: so viele Zeilen der Quelle
    liegen über der Zelle und werden abgeschnitten."""
    b = bogen(fid)
    q = gif.streifen(f"g2_{name}", breite or b.W)
    return [c[oben:] for c in q]


def _ersetzen(fid, an, bilder, ms, folge=None, **extra):
    """Alte Bilder der Bewegung leeren und durch die neuen ersetzen (wie nr_91243)."""
    b = bogen(fid)
    a = b.anim(an)
    alt_n = a["bilder"]
    anhaengen(b, an, bilder)
    leer = np.zeros_like(bilder[0])
    for i in range(alt_n + len(bilder)):
        b.put(an, i, bilder[i] if i < len(bilder) else leer)
    a["bilder"] = len(bilder)
    a["ms"] = ms
    a.pop("folge", None)
    if folge is not None:
        a["folge"] = folge
    a.update(extra)


def _mittig(c, w, mitte_x):
    """Zelle der Breite w aus einer breiteren Quelle so ausschneiden, dass mitte_x in der Mitte liegt."""
    x0 = int(round(mitte_x - w / 2))
    aus = np.zeros((c.shape[0], w, 4), np.uint8)
    s0, s1 = max(0, x0), min(c.shape[1], x0 + w)
    aus[:, s0 - x0:s1 - x0] = c[:, s0:s1]
    return aus


# ---------------------------------------------------------------- PixelLab (21.12.2026)

# Sebastian 21.12. zu PR 145: Max und Pixel sahen nicht nach den Sprites aus (Proportionen aus dem GIF), Kalles Arme
# waren durchsichtig und das Ringelshirt wechselte die Farbe. Im Thread „GIFs einbauen 2 mit PixelLab“ wurde jede
# Nummer mit PixelLab neu erzeugt und gegen die GIF-Fassung verglichen. Die bessere steht hier:
# - Weg A (Skelett aus dem GIF, Pixel aus dem gezeichneten Bild): 14 gehen_vorn, 15 gehen_hinten
# - Weg C (Übergang zwischen zwei gezeichneten Posen, Anfang und Ende festgehalten): 12 Kalle, 19 aufrappeln,
#   20 Modell 08/15 (Schleife Stand -> Stand)
# GIF-Fassung bleibt: 13 Sofa (PixelLab malte einen Sessel hinein bzw. blähte den Pulli auf), 17 Lichtröhre und
# 18 gezogen (Schwung und Flug sind breiter als die 256 px, die PixelLab höchstens zeichnet), 22 Morphäus.
# Quellen: quellen/stufe_c/pl2_<name>.png, Zellen in der Breite des Spielbogens, Figur an derselben Stelle wie im
# gezeichneten Bild (Fußlinie und Zellmitte).
PIXELLAB = {"kalle", "max_vorn", "max_hinten", "max_aufrappeln", "modell_walk", "morphaeus_kater"}


def _pixellab(name, w):
    bilder = gif.streifen(f"pl2_{name}", w)
    if name in ("max_vorn", "max_hinten"):
        return [_max_naht(_max_kontur(c)) for c in bilder]
    return [_max_kontur(c) for c in bilder] if name.startswith("max_") else bilder


# Sebastian 21.12. 10:52: bei Max „passen Pulli und Hose noch nicht ganz, nicht genug Struktur“. Im Stand sind Jeans
# und Pulli ringsum mit dem dunklen Pulli-Ton (38, 43, 68) umrandet und der Pulli-Saum ist ein Umrisston-Band;
# PixelLab lässt die Kontur stellenweise offen oder setzt den Pulli-Grundton an den Jeansrand, dann laufen Beine,
# Ärmel und Hintergrund ineinander. Hier wird die Kontur wie im Stand geschlossen.
_JEANS = ((18, 78, 137), (46, 104, 160), (13, 58, 106))
_PULLI, _PULLI_DUNKEL = (58, 68, 102), (38, 43, 68)


def _max_kontur(c):
    c = c.copy()
    leer = c[..., 3] == 0
    farbe = c[..., :3]
    jeans = np.any([(farbe == t).all(-1) for t in _JEANS], 0)
    pulli = (farbe == _PULLI).all(-1) & ~leer
    am_rand = ndimage.binary_dilation(leer, structure=ndimage.generate_binary_structure(2, 1)) & ~leer
    zeilen = np.nonzero(jeans.sum(1) >= 4)[0]
    unten = np.zeros_like(leer)
    if len(zeilen):
        unten[zeilen.min() + 2:] = True
    # Beine und Aufschläge: Rand dunkel, ebenso einzelne Pulli-Grundton-Pixel zwischen Jeans und Rand
    duenn = pulli & unten & ndimage.binary_dilation(jeans) & ~ndimage.binary_opening(pulli, np.ones((2, 2)))
    c[((jeans | pulli) & am_rand & unten) | duenn, :3] = _PULLI_DUNKEL
    # Pulli: Außenkontur geschlossen
    c[pulli & am_rand & ~unten, :3] = _PULLI_DUNKEL
    return c


# Sebastian 21.12. 11:08: „die Hose hat bei den Läufen noch etwas wenig Struktur“. Der Seitengang (walk) hat je Bein eine
# dunkle Naht nahe der Außenkante und das hintere Bein im dunklen Jeanston; PixelLab malt die Beine vorn/hinten einfarbig.
# Hier je Zeile und Bein: Naht 3 px innerhalb der Außenkante, 2 px dunkler Jeanston an der Innenkante, zwei Zeilen
# Schatten unter dem Pulli-Saum. Wo beide Beine in einer Zeile zusammenlaufen (Hüfte), Naht an beiden Seiten.
_JEANS_DUNKEL = (13, 58, 106)


def _max_naht(c, abstand=3, schatten=2):
    c = c.copy()
    jeans = np.any([(c[..., :3] == t).all(-1) for t in _JEANS], 0) & (c[..., 3] > 0)
    zeilen = np.nonzero(jeans.sum(1) >= 4)[0]
    if not len(zeilen):
        return c
    y0 = zeilen.min()
    xs = np.nonzero(jeans[y0:y0 + 4].any(0))[0]
    mitte = (xs.min() + xs.max()) / 2
    for y in range(y0 + 2, c.shape[0]):
        lab, n = ndimage.label(jeans[y])
        for k in range(1, n + 1):
            x = np.nonzero(lab == k)[0]
            links, rechts = x.min(), x.max()
            breite = rechts - links + 1
            if breite < 6:
                continue
            bein_links = (links + rechts) / 2 < mitte
            for seite_links in (True, False):
                if breite > 22 or seite_links == bein_links:
                    c[y, links + abstand if seite_links else rechts - abstand, :3] = _PULLI_DUNKEL
                elif breite > 8:
                    band = slice(links, links + schatten) if seite_links else slice(rechts - schatten + 1, rechts + 1)
                    c[y, band, :3] = _JEANS_DUNKEL
    for y in (y0, y0 + 1):
        zeile = jeans[y] & ~(c[y, :, :3] == _PULLI_DUNKEL).all(-1)
        c[y, zeile, :3] = _JEANS_DUNKEL
    return c


# Sebastian 21.12. 11:08: „Pixel sieht auf Max' Kopf noch nicht passend aus“. Die Katze auf dem Kopf (Landung, Sneaker,
# Aufrappeln) stammt aus einem alten gezeichneten Bild: blass, ohne Streifen, braunes Halsband, größer als Pixel. Sie
# wird hier entfernt und durch Pixels eigenes Sitzbild (pixel idle, Bild 0) ersetzt: rechte Kante wie die alte Katze,
# Pfoten 3 px im Haar, die Haare bleiben davor.
_HAAR = (115, 62, 57)
_KATZE_BLASS = ((192, 203, 220), (139, 155, 180), (244, 244, 248), (255, 255, 255), (168, 180, 201))
_KONTUR = ((24, 20, 37), (38, 43, 68))


def _farbe(c, toene):
    return np.any([(c[..., :3] == t).all(-1) for t in toene], 0) & (c[..., 3] > 0)


def _katze_weg(c, oben=22):
    """Katze über dem Haar entfernen. Gibt (Bild, Katzenmaske, Haarmaske) zurück; ohne Katze Maske leer."""
    c = c.copy()
    braun = _farbe(c, [_HAAR])
    lab, n = ndimage.label(braun)
    if not n:
        return c, np.zeros(braun.shape, bool), braun
    haar = lab == 1 + int(np.argmax(ndimage.sum(braun, lab, range(1, n + 1))))
    blass = _farbe(c, _KATZE_BLASS)
    blass[np.nonzero(haar.any(1))[0].min() + oben:] = False      # Sneaker in der Hand ist auch weiß
    lab, n = ndimage.label(blass)
    if n:
        blass = np.isin(lab, 1 + np.nonzero(ndimage.sum(blass, lab, range(1, n + 1)) >= 30)[0])
    deckend = c[..., 3] > 0
    katze = (ndimage.binary_closing(blass, iterations=3) | ndimage.binary_dilation(blass, iterations=2)) & deckend & ~haar
    katze |= braun & ~haar & ndimage.binary_dilation(blass, iterations=3)       # Halsband
    katze &= ~(_farbe(c, _KONTUR) & ndimage.binary_dilation(haar, structure=ndimage.generate_binary_structure(2, 1)))
    if not blass.any():
        return c, np.zeros(braun.shape, bool), haar
    c[katze] = 0
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3)))
    if n > 1:                                                   # lose Ohrspitzen
        rest = np.isin(lab, 1 + np.nonzero(ndimage.sum(c[..., 3] > 0, lab, range(1, n + 1)) < 40)[0])
        c[rest] = 0
        katze |= rest
    return c, katze, haar


def _pixel_auf_kopf(c, pixel):
    c, katze, haar = _katze_weg(c)
    if not katze.any():
        return c
    x_rechts = np.nonzero(katze.any(0))[0].max()
    oben = [np.nonzero(haar[:, x])[0].min() for x in range(x_rechts - 22, x_rechts - 6) if haar[:, x].any()]
    y_unten = int(np.median(oben)) + 3
    sp, ze = np.nonzero(pixel[..., 3].any(0))[0], np.nonzero(pixel[..., 3].any(1))[0]
    k = pixel[ze[0]:ze[-1] + 1, sp[0]:sp[-1] + 1]
    h, w = k.shape[:2]
    y0, x0 = y_unten - h + 1, x_rechts - w + 1
    for y, x in zip(*np.nonzero(k[..., 3])):
        yy, xx = y0 + y, x0 + x
        if not (0 <= yy < c.shape[0] and 0 <= xx < c.shape[1]) or haar[yy, xx]:
            continue
        if c[yy, xx, 3] and yy > y_unten - 3:                   # Haarspitzen und Kontur vor den Pfoten
            continue
        c[yy, xx] = k[y, x]
    return c


def _pixel_auf_max_kopf():
    m = bogen("max")
    pixel = bogen("pixel").get("idle", 0)
    for an in ("landung", "sneaker", "aufrappeln"):
        for i in range(m.anim(an)["bilder"]):
            m.put(an, i, _pixel_auf_kopf(m.get(an, i), pixel))


# ---------------------------------------------------------------- Kopf aus den gezeichneten Bildern

# Sebastian 20.12. (Paket 1): Bewegungen sehr gut, aber Gesicht, Haare und Schuhe verlieren Struktur und wirken
# verschwommen. Gemini malt Haare weich und mehrfarbig, das Gesicht ohne klare Linien. Darum kommt der Kopf aus den
# gezeichneten Bildern der Figur (Stand und alte Bilder derselben Bewegung): je GIF-Bild der Kopf, der nach Drehung
# (bis 20 Grad) am besten auf den GIF-Kopf passt, an dessen Stelle. Passt keiner (IoU unter KOPF_MIN), bleibt der
# GIF-Kopf; Haare und Haut bekommen dann wenigstens die flachen Stand-Farben.

KOPF_MIN = 0.62
IOU = []
WINKEL = range(-20, 21, 4)


def _haut(rgb):
    r, g, b = (rgb[..., k].astype(int) for k in range(3))
    return (r > 185) & (g > 135) & (g < 220) & (b > 105) & (b < 190) & (r - b > 40)


def _haar_max(rgb):
    r, g, b = (rgb[..., k].astype(int) for k in range(3))
    return (r >= 40) & (r <= 140) & (r - b >= 8) & (r - g >= 5) & (r - b <= 75)


def _kopfmaske(c, haar, zeilen):
    """Haare (größte Haarfläche im oberen Teil, zeilen ab dem obersten Pixel) und die Haut im Kasten darum (Gesicht,
    Ohr, Hals; nicht die Hände daneben) samt anliegendem dunklem Umriss."""
    m = c[..., 3] > 0
    if not m.any():
        return m
    t = int(np.nonzero(m.any(1))[0].min())
    oben = np.zeros(m.shape, bool)
    oben[t:t + zeilen] = True
    hr = m & haar(c[..., :3]) & oben
    lab, n = ndimage.label(ndimage.binary_closing(hr, iterations=1) & m)
    if n == 0:
        return hr
    # die Haarfläche, die am weitesten oben beginnt (nicht die größte: Morphäus' Kater ist ebenso orange)
    gr = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
    oben_y = ndimage.minimum(np.arange(lab.shape[0])[:, None] * np.ones(lab.shape), lab, range(1, n + 1))
    kand = [i for i in range(n) if gr[i] >= 0.25 * gr.max()]
    k = (lab == 1 + min(kand, key=lambda i: oben_y[i])) & hr
    ys, xs = np.nonzero(k)
    kasten = np.zeros(m.shape, bool)
    kasten[ys.min():ys.max() + KOPF_UNTER, max(0, xs.min() - 4):xs.max() + KOPF_VOR] = True
    haut = m & _haut(c[..., :3]) & kasten
    lab, n = ndimage.label(haut)
    if n:
        nah = ndimage.binary_dilation(k, iterations=3)
        haut &= np.isin(lab, np.unique(lab[nah & haut]))
    k = ndimage.binary_fill_holes(k | haut) & m
    rand = ndimage.binary_dilation(k, iterations=1) & m & ~k
    dunkel = c[..., :3].astype(int).sum(-1) < 150
    return k | (rand & dunkel)


KOPF_UNTER, KOPF_VOR = 16, 12      # Gesicht reicht so weit unter/vor die Haare


def _kopf_quelle(c, haar, zeilen):
    k = _kopfmaske(c, haar, zeilen)
    ys, xs = np.nonzero(k)
    if len(ys) == 0:
        return None
    q = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy()
    q[~k[ys.min():ys.max() + 1, xs.min():xs.max() + 1]] = 0
    return q


def _drehen(q, w):
    from PIL import Image
    if w == 0:
        return q
    return np.asarray(Image.fromarray(q).rotate(w, resample=Image.NEAREST, expand=True))


def _kopf_tauschen(c, quellen, haar, zeilen, rf, winkel=WINKEL, mindest=None, saum=2, flaeche_min=0.0):
    """Kopf des GIF-Bilds durch den bestpassenden gezeichneten Kopf ersetzen. Gibt (Bild, getauscht) zurück.
    flaeche_min: Kopf im GIF mindestens so groß (Anteil der mittleren Quellkopf-Fläche), sonst ist er halb verdeckt
    (Arme über dem Kopf) und ein ganzer Kopf säße daneben ohne Hals (Sebastian 21.12.)."""
    import gemini_einpassen as ge
    ziel = _kopfmaske(c, haar, zeilen)
    if ziel.sum() < 30:
        return c, False
    if flaeche_min and ziel.sum() < flaeche_min * np.median([(q[..., 3] > 0).sum() for q in quellen]):
        return c, False
    ys, xs = np.nonzero(ziel)
    y0, x0 = max(0, ys.min() - 8), max(0, xs.min() - 8)
    feld = ziel[y0:ys.max() + 9, x0:xs.max() + 9]
    best = None
    for q in quellen:
        for w in winkel:
            d = _drehen(q, w)
            iou, dy, dx = ge._iou_lage(d[..., 3] > 0, feld)
            if best is None or iou > best[0]:
                best = (iou, d, dy + y0, dx + x0)
    iou, d, dy, dx = best
    IOU.append(round(float(iou), 2))
    if iou < (KOPF_MIN if mindest is None else mindest):
        return c, False
    c = c.copy()
    # alles Kopfnahe außer Pulli-Stoff weg (sonst bleiben GIF-Augen und Haarspitzen neben dem neuen Kopf stehen)
    rgb = c[..., :3].astype(int)
    stoff = (rgb[..., 2] > rgb[..., 0] + 15) & (rgb.sum(-1) > 120)
    weg = ziel | (ndimage.binary_dilation(ziel, iterations=saum) & ~stoff) if saum else ziel
    c[weg] = 0
    h, w = c.shape[:2]
    m = d[..., 3] > 0
    for yy, xx in zip(*np.nonzero(m)):
        y, x = yy + dy, xx + dx
        if 0 <= y < h and 0 <= x < w:
            c[y, x] = d[yy, xx]
    # Lücken zwischen neuem Kopf und Kapuze schließen (nächste Farbe), lose GIF-Haarreste fallen bei _sauber weg
    # Nur Löcher am Kopf: echte Lücken der Figur (Arm vor dem Bauch, zwischen den Beinen) bleiben durchsichtig
    a = c[..., 3] > 0
    kopf = np.zeros_like(a)
    kopf[np.clip(np.nonzero(m)[0] + dy, 0, h - 1), np.clip(np.nonzero(m)[1] + dx, 0, w - 1)] = True
    kopf = ndimage.binary_dilation(kopf | weg, iterations=2)
    lab, n = ndimage.label(ndimage.binary_fill_holes(a) & ~a)
    loch = np.isin(lab, np.unique(lab[kopf & (lab > 0)])) & (lab > 0)
    if loch.any():
        _, (iy, ix) = ndimage.distance_transform_edt(~a, return_indices=True)
        c[loch] = c[iy[loch], ix[loch]]
    return c, True


def _flach(c, haar, haar_farbe, haut_farbe, umriss):
    """Ohne Kopftausch: GIF-Haare und -Haut auf die flachen Stand-Farben, sehr dunkle Haartöne als Strähnenlinien."""
    c = c.copy()
    rgb = c[..., :3]
    m = c[..., 3] > 0
    hr = m & haar(rgb)
    dunkel = hr & (rgb.astype(int).sum(-1) < 150)
    rgb[hr & ~dunkel] = haar_farbe
    rgb[dunkel] = umriss
    rgb[m & _haut(rgb)] = haut_farbe
    return c


def _koepfe(b, an, n, extra=()):
    """Gezeichnete Köpfe als Quellen: alte Bilder der Bewegung (vor dem Ersetzen) und weitere Zellen."""
    return [b.get(an, i) for i in range(n)] + [b.get(*e) for e in extra]


# ---------------------------------------------------------------- Max

# Pulli, Jeans und Schuhe bekommen schon in gif2_quellen.max_klassen die Stand-Stufen (in voller GIF-Größe, mit
# Linien und Falten). Hier nur noch: Außenkontur an Stoffkanten, wo das GIF keine Linie hat (Gang vorn/hinten), und
# rosa Hände.
MAX_STOFF = np.array([(38, 43, 68), (58, 68, 102), (90, 105, 136), (13, 58, 106), (18, 78, 137), (46, 104, 160)])
MAX_LOSE = 60                        # lose Teile unter 60 px fallen weg (Röhre, Hände hängen an der Figur)
MAX_MINDEST = 30                     # lose Haarsträhnen über dem Kopf (GIF) sind bis 24 px groß


def _max_farben(c):
    c = c.copy()
    rgb = c[..., :3]
    m = c[..., 3] > 0
    f = rgb.astype(int)
    r, g, bl = f[..., 0], f[..., 1], f[..., 2]
    # Hände: Gemini tönt sie rosa bis rot (Magenta-Licht); über den Schuhen auf Hautfarbe
    unten = np.nonzero(m.any(1))[0].max() - 28 if m.any() else 0
    # Schuhrot (Blau ≈ Grün) ist kein Rosa: sonst wird der obere Schuh beim Fliegen hautfarben (Sebastian 20.12.)
    rosa = m & (r > 150) & (r - g > 45) & (bl > g + 12) & (bl < 200)
    rosa[unten:] = False
    rgb[rosa] = MAX_HAUT
    import figur
    c = figur.glaetten(c, 1)
    stoff = (c[..., :3][:, :, None, :] == MAX_STOFF[None, None]).all(-1).any(-1) & (c[..., 3] > 0)
    rand = stoff & ndimage.binary_dilation(c[..., 3] == 0, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
    c[rand, :3] = MAX_UMRISS
    return _lose_weg(c)


def _lose_weg(c):
    """Lose Haarsträhnen und Flecken neben der Figur (das GIF hat abgerissene Strähnen bis 40 px)."""
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3)))
    if n > 1:
        gr = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
        c[np.isin(lab, 1 + np.nonzero(gr < MAX_LOSE)[0])] = 0
    return c


MAX_KOPF = 55             # Haarspitze bis Kinn
MAX_HAAR, MAX_HAUT, MAX_UMRISS = (115, 62, 57), (232, 183, 150), (24, 20, 37)
_max_koepfe = {}
GETAUSCHT = {}


def _max(c, rf, mindest=MAX_MINDEST, an=None, winkel=WINKEL, kopf_von=None, kopf_min=None, flaeche_min=0.0):
    """kopf_von: Bewegung, deren alte Bilder die Köpfe liefern (Standard: an selbst)."""
    c = _max_farben(c)
    if an is not None:
        if an not in _max_koepfe:
            b = bogen("max")
            von = kopf_von or an
            q = [_kopf_quelle(z, _haar_max, MAX_KOPF) for z in _koepfe(b, von, b.anim(von)["bilder"], [("idle", 0)])]
            _max_koepfe[an] = [k for k in q if k is not None and (k[..., 3] > 0).sum() > 200]
        c, ok = _kopf_tauschen(c, _max_koepfe[an], _haar_max, MAX_KOPF, rf, winkel, mindest=kopf_min,
                               flaeche_min=flaeche_min)
        GETAUSCHT.setdefault(an, []).append(ok)
        if not ok:
            c = _flach(c, _haar_max, MAX_HAAR, MAX_HAUT, MAX_UMRISS)
    return _lose_weg(_sauber(c, rf, mindest))


def nr_95013():
    """13 Max vom_sofa_aufstehen (Prolog-Start): vorher sprang er vom Sitzen in die Hocke. Jetzt stützt er die Hände
    auf die Knie, beugt sich vor, drückt sich hoch und steckt die Hände in die Taschen. GIF-Bilder 6–29 (in 0–5
    hält er ein Handy, das danach verschwindet)."""
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_sofa")
    _ersetzen("max", "vom_sofa_aufstehen", [_max(q[i], rf, an="vom_sofa_aufstehen") for i in range(6, 30)], 100)


def nr_95014():
    """14 Max gehen_vorn: Beine bewegten sich kaum (Schweben). Gang aus dem GIF, eine Periode (GIF 7–19, Bild 20 ≈
    Bild 7). 13 Bilder zu 75 ms ergeben denselben Zyklus wie vorher (8 × 120 ms), schritt_px bleibt 58."""
    if "max_vorn" in PIXELLAB:
        # PixelLab: gezeichnetes Vorderbild (Hände in den Taschen) mit den Skeletten von GIF 7–19 bewegt
        _ersetzen("max", "gehen_vorn", _pixellab("max_vorn", bogen("max").W), 75)
        return
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_vorn")
    _ersetzen("max", "gehen_vorn", [_max(q[i], rf, an="gehen_vorn", winkel=(0,)) for i in range(7, 20)], 75)


def nr_95015():
    """15 Max gehen_hinten: Rückengang aus dem Meshy-Render, Beine undeutlich. Gang aus dem GIF, eine Periode (GIF
    7–21, Bild 22 ≈ Bild 7), 15 Bilder zu 65 ms (Zyklus 0,975 s wie gehen_vorn, schritt_px 58)."""
    if "max_hinten" in PIXELLAB:
        # PixelLab: gezeichnetes Rückenbild mit den Skeletten von GIF 7–21 bewegt
        _ersetzen("max", "gehen_hinten", _pixellab("max_hinten", bogen("max").W), 65)
        return
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_hinten")
    # Hinterkopf aus dem GIF: die alten Rückenbilder (Meshy) haben flaches Haar ohne Strähnen
    _ersetzen("max", "gehen_hinten", [_max(q[i], rf) for i in range(7, 22)], 65)


# GIF 4, 5: Röhre 9 px über der Zelle; 12, 13: Kopf tief im Schweif, kein Kopf passt (Hinterkopf-Balken im GIF)
LICHT_OHNE = (4, 5, 12, 13)
LICHT_OBEN = 40          # gif2_quellen erweitert die Zelle für diesen Auftrag oben um 40 Zeilen


def _licht_schweif(c):
    """Der Leuchtschweif ist im GIF halbdurchsichtig über Magenta und kommt lila an. Lila Pixel (Blau und Rot über
    Grün, hell) bekommen das Hellblau der Röhre nach Helligkeit."""
    c = c.copy()
    f = c[..., :3].astype(int)
    r, g, bl = f[..., 0], f[..., 1], f[..., 2]
    lila = (c[..., 3] > 0) & (bl - g > 12) & (r - g > 8) & (r + g + bl > 330)
    hell = (r + g + bl)[lila]
    blau = np.array([(140, 205, 240), (180, 230, 250), (225, 248, 255)])
    stufe = np.digitize(hell, (480, 620))
    c[lila, :3] = blau[stufe]
    # Der helle Kern des Schweifs landet auf dem Kapuzen-Türkis (44, 232, 245) und leuchtet als Fleck auf den Beinen;
    # größere türkise Flächen (das Abzeichen hat unter 15 px) bekommen das helle Röhrenblau
    tuerkis = (c[..., 3] > 0) & (c[..., :3] == (44, 232, 245)).all(-1)
    lab, n = ndimage.label(tuerkis, structure=np.ones((3, 3)))
    if n:
        gr = ndimage.sum(tuerkis, lab, range(1, n + 1))
        c[np.isin(lab, 1 + np.nonzero(gr >= 15)[0]), :3] = blau[1]
    return c


def nr_95017():
    """17 Max lichtroehre_schwingen (W4, WRRUMM im Comic-Kanal): vorher 5 Posen mit großen Sprüngen. Jetzt aus dem
    Ausfallschritt ausholen, über den Kopf führen, in weitem Bogen mit Leuchtschweif durchziehen und senkrecht in
    die Hut-Stellung. GIF 4 und 5 fehlen: dort ragt die Röhre 9 px über die Zelle (Max' Zelle bleibt 200 hoch,
    sonst müsste der ganze Bogen samt Käsemann wachsen); der Schweif in 11 wird oben gekappt."""
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_licht", oben=LICHT_OBEN)
    # Köpfe aus den Redebildern (offener Mund, er brüllt WRRUMM): die alten Lichtröhren-Köpfe hatten ernste Augen
    # und keinen Mund, der GIF-Kopf hat dunkle Wimpernbalken und einen winzigen Mund (Sebastian 20.12.)
    bilder = [_max(_licht_schweif(q[i]), rf, an="lichtroehre_schwingen", kopf_von="talk", kopf_min=0.15,
                   flaeche_min=0.5)
              for i in range(30) if i not in LICHT_OHNE]
    _ersetzen("max", "lichtroehre_schwingen", bilder, 90)


GEZOGEN_QUELLE_W = 378 + 2 * 150


def nr_95018():
    """18 Max gezogen (Finale, Sog in den Bildschirm): vorher 3 Posen mit einem Sprung in die Luft. Jetzt stemmt er
    sich, wird nach vorn gerissen und fliegt mit ausgestreckten Armen. Das GIF wandert nach rechts aus dem Bild; der
    Sog bewegt die Figur im Spiel selbst, deshalb steht jedes Bild mittig (Schwerpunkt der Figur). GIF 0–22, danach
    ist die Figur im GIF abgeschnitten. Der Sog (spiel.gd _abreise) zieht die Figur nach 0,55 s in 0,35 s weg, daher
    jedes zweite Bild im Stemmen und jedes im Abheben, 15 Bilder zu 60 ms; das Spiel hält das letzte Bild."""
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_gezogen", breite=GEZOGEN_QUELLE_W)
    mitten = []
    for i in range(23):
        ys, xs = np.nonzero(q[i][..., 3] > 0)
        mitten.append(xs.mean())
    # Schwerpunkt geglättet, damit die Beine beim Strecken nicht hin und her rucken
    glatt = ndimage.uniform_filter1d(np.array(mitten), 5, mode="nearest")
    bilder = []
    for i in GEZOGEN_BILDER:
        xs = np.nonzero((q[i][..., 3] > 0).any(0))[0]
        mitte = min(max(glatt[i], xs.max() + 2 - b.W / 2), xs.min() - 2 + b.W / 2)   # ganze Figur in der Zelle
        # Kopf aus dem GIF: der eingesetzte gezeichnete Kopf verlor im Flug den Anschluss an Hals und Kapuze
        # (Sebastian 20.12.); mit Linien und Stand-Stufen aus max_klassen ist der GIF-Kopf scharf genug
        bilder.append(_max(_mittig(q[i], b.W, mitte), rf))
    _ersetzen("max", "gezogen", bilder, 60)


GEZOGEN_BILDER = (0, 2, 4, 6, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 22)


# ---------------------------------------------------------------- Modell 08/15

def _modell_breiter():
    b = bogen("modell_0815")
    if b.W < MODELL_W:
        breiter(b, MODELL_W)


MODELL_SEITE = 40
MODELL_W = 166 + 2 * MODELL_SEITE


def nr_95020():
    """20 Modell 08/15 walk (Finale, rollt zur Ofentür): vorher 2 Bilder. Jetzt wippt der Körper auf den Rädern und
    der Mopp schwingt mit (GIF 6–28, Bild 29 ≈ Bild 6)."""
    if "modell_walk" in PIXELLAB:
        # PixelLab Weg C: Stand -> Stand als Schleife, der Körper wippt auf den Rädern, der Mopp pendelt; zweimal je
        # Zyklus, damit die Schleife so lang bleibt wie die GIF-Fassung (1,84 s, schritt_px unverändert)
        _modell_breiter()
        _ersetzen("modell_0815", "walk", _pixellab("modell_walk", MODELL_W), 115, list(range(8)) * 2)
        return
    _modell_breiter()
    b = bogen("modell_0815")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("modell_0815", "modell_walk", breite=MODELL_W)
    _ersetzen("modell_0815", "walk", [_sauber(q[i], rf) for i in range(6, 29)], 80)


def nr_95021():
    """21 Modell 08/15 wischen: vorher 3 Bilder. Jetzt senkt er den Mopp, beugt sich vor, wischt in langen Zügen
    und richtet sich wieder auf (ganzes GIF als Schleife, Bild 29 ≈ Bild 0)."""
    _modell_breiter()
    b = bogen("modell_0815")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("modell_0815", "modell_wischen", breite=MODELL_W)
    _ersetzen("modell_0815", "wischen", [_sauber(q[i], rf) for i in range(29)], 100)


# ---------------------------------------------------------------- Morphäus

MOR_SEITE = 60
MOR_W = 153 + 2 * MOR_SEITE
KATER_ORANGE = ((214, 117, 58),)
PIXEL_GRAU = np.array([(90, 105, 136), (139, 155, 180), (168, 180, 201), (192, 203, 220), (255, 255, 255)])
KATER_SCHATTEN = {(196, 161, 127): (168, 180, 201), (128, 93, 66): (139, 155, 180), (112, 75, 54): (90, 105, 136),
                  (75, 39, 28): (38, 43, 68)}
MOR_KOPF_MIN = 0.3   # Gesicht im Profil passt schlechter als Max' Schopf; alle Bilder tauschen, sonst springt der Stil
MOR_KOPF = 40     # Haar und Bart reichen so weit unter den obersten Haarpixel


def _kater_grau(c):
    """Gemini malt den Kater orange in Morphäus' Haarfarbe; im Spiel ist es Pixel (grau getigert). Orange außerhalb
    des Kopffelds (MOR_KOPF Zeilen ab dem obersten Haarpixel, so breit wie das Haar plus 8 px; Bart eingeschlossen)
    bekommt Pixels Grau nach Helligkeit."""
    c = c.copy()
    m = c[..., 3] > 0
    f = c[..., :3].astype(int)
    r, g, bl = f[..., 0], f[..., 1], f[..., 2]
    orange = m & (r - bl > 90) & (r - g > 60)
    if not orange.any():
        return c
    ys = np.nonzero(orange.any(1))[0]
    top = ys.min()
    xs = np.nonzero(orange[top:top + 10].any(0))[0]
    kopf = np.zeros(orange.shape, bool)
    kopf[top:top + MOR_KOPF + 1, max(0, xs.min() - 8):xs.max() + 9] = True
    kater = orange & ~kopf
    hell = (r * 3 + g * 6 + bl)[kater] / 10
    stufe = np.clip(np.digitize(hell, (70, 105, 135, 175)), 0, 4)
    c[kater, :3] = PIXEL_GRAU[stufe]
    # Schatten, Streifen und Umriss des Katers rundet die Palette auf Morphäus' Strickjacken- und Hosenbraun; nur
    # dicht am Kater (2 px) und über der Hüfte (darunter hängt der Schwanz vor der Hose)
    nah = ndimage.binary_dilation(kater, iterations=2) & ~kopf
    ys_fig = np.nonzero(m.any(1))[0]
    nah[ys_fig.min() + int(0.6 * (ys_fig.max() - ys_fig.min())):] = False
    for alt, neu in KATER_SCHATTEN.items():
        k = nah & (c[..., :3] == alt).all(-1)
        c[k, :3] = neu
        kater |= k
    return _wie_pixel(c, kater, hell_alt=(r * 3 + g * 6 + bl) / 10)


PIXEL_TOENE = ((139, 155, 180), (192, 203, 220), (255, 255, 255))   # Streifen, Fell, Brust (pixel.png idle)
PIXEL_UMRISS = (38, 43, 68)


def _wie_pixel(c, kater, hell_alt):
    """Kater wie Pixels Sprite (Sebastian 21.12.: „sieht weniger nach Pixel aus“): Fell überwiegend im hellen
    Blaugrau, das dunkelste Viertel als Streifen, die hellsten Stellen weiß, und ein dunkler Umriss rundum, wo der
    Kater an Durchsichtiges oder an Morphäus grenzt. Helligkeit aus dem GIF (vor dem Umfärben)."""
    if kater.sum() < 20:
        return c
    w = hell_alt[kater]
    stufe = np.digitize(w, (np.percentile(w, 25), np.percentile(w, 93)))
    c[kater, :3] = np.array(PIXEL_TOENE)[stufe]
    vier = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])
    rand = kater & ndimage.binary_dilation(~kater, structure=vier)
    c[rand, :3] = PIXEL_UMRISS
    return c


def nr_95022():
    """22 Morphäus kater_halten (W3, fängt Pixel): vorher 4 Posen mit Hechtsprung ohne Zwischenbilder. Jetzt lässt er
    das Schild fallen, macht einen weiten Ausfallschritt, Pixel springt ihm in die Arme, er zieht ihn an die Brust
    und richtet sich auf. Der Ausfallschritt braucht die Zelle 60 px breiter je Seite. Pixel ist grau statt orange.
    welt_3.gd blendet die echte Pixel-Figur aus, wenn der Kater im GIF auftaucht (Bild 10)."""
    if "morphaeus_kater" in PIXELLAB:
        # Sebastian 21.12./22.12.: der GIF-Kater sah nicht nach Pixel aus (schlank, braune Pfoten, kein Gesicht).
        # Bild 0–4 aus dem GIF (Schild fallen lassen), dazu Pixel am Boden (pixel springen 0, gespiegelt) 110 px vor
        # Morphäus (welt_3.gd stellt ihn so hin und blendet die echte Figur sofort aus). Endpose „Pixel im Arm“ mit
        # PixelLab inpaint_image auf dem GIF-Stehbild (10 Gen.). Bild 5–25 ein pixminimax-Übergang von Bild 5 zur
        # Endpose: Morphäus schaut zu Pixel hinunter, beugt sich, Pixel springt in seine Hände, er zieht ihn an die
        # Brust und richtet sich auf (Sebastian 22.12.: Sprungbild und Halten passten nicht zusammen, Morphäus schaute
        # beim Ausfallschritt zum Himmel, während Pixel von unten sprang).
        # Zelle 330 breit (Pixel am Boden ragt über 273 hinaus), Farben auf Morphäus- und Pixel-Bogen gerundet.
        b = bogen("morphaeus")
        breiter(b, 330)
        _ersetzen("morphaeus", "kater_halten", gif.streifen("pl2_morphaeus_kater", 330), 100)
        return
    b = bogen("morphaeus")
    if b.W < MOR_W:
        breiter(b, MOR_W)
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("morphaeus", "morphaeus", breite=MOR_W)
    koepfe = [_kopf_quelle(z, _haar_mor, MOR_KOPF + 10) for z in _koepfe(b, "kater_halten", 4, [("idle", 0)])]
    koepfe = [k for k in koepfe if k is not None and (k[..., 3] > 0).sum() > 200]
    bilder = []
    for i in range(30):
        c, ok = _kopf_tauschen(q[i], koepfe, _haar_mor, MOR_KOPF + 10, rf, mindest=MOR_KOPF_MIN)
        GETAUSCHT.setdefault("kater_halten", []).append(ok)
        bilder.append(_sauber(_kater_grau(c), rf))
    _ersetzen("morphaeus", "kater_halten", bilder, 100)


def _haar_mor(rgb):
    r, g, b = (rgb[..., k].astype(int) for k in range(3))
    return (r - b > 90) & (r - g > 60)


def _haar_kalle(rgb):
    r, g, b = (rgb[..., k].astype(int) for k in range(3))
    return (r + g + b < 170) & (np.abs(r - b) < 45)


KALLE_KOPF = 50


def _kalle_kopf(c, quellen, rf):
    """Gesicht aus Kalles gezeichneten Bildern (Brille, Schnurrbart, Mund); das GIF-Gesicht war verwaschen."""
    # saum=0: um den Kopf nur das Kopffeld löschen (Kalles Ringelärmel gelten sonst als „nicht Stoff“ und rissen
    # Löcher in die Arme an den Händen)
    c2, ok = _kopf_tauschen(c, quellen, _haar_kalle, KALLE_KOPF, rf, mindest=0.3, saum=0)
    GETAUSCHT.setdefault("kalle", []).append(ok)
    return c2


KALLE_STREIFEN = ((54, 72, 107), (38, 43, 68))     # Ringelshirt im Stand: Marine und Schatten (nicht Schwarz)


def _kalle_shirt(c):
    """Ringelshirt: Gemini malt die dunklen Streifen schwarz, im Stand sind sie marineblau (Sebastian 21.12.: Pulli
    wechselt zwischen blau und schwarz). Dunkle Pixel zwischen weißen Streifen (7×7-Umgebung, nicht an Haut, Haar
    und Brille) bekommen Marine, die tiefsten den Schattenton; die Außenkante bleibt Umriss. Kleine Löcher in den
    Ärmeln (bis 20 px) werden mit der Nachbarfarbe geschlossen."""
    c = c.copy()
    m = c[..., 3] > 0
    f = c[..., :3].astype(int)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    hell = (3 * r + 6 * g + b) / 10
    weiss = m & (hell > 185) & (np.abs(r - b) < 40)
    haut = m & (r > 180) & (g > 120) & (r - b > 40)
    nahe = ndimage.uniform_filter(weiss.astype(float), 7) > 0.18
    dunkel = m & (hell < 70) & (np.abs(r - b) < 35) & nahe & ~ndimage.binary_dilation(haut, iterations=3)
    rand = m & ndimage.binary_dilation(~m, iterations=1)
    c[dunkel & ~rand, :3] = KALLE_STREIFEN[0]
    a = c[..., 3] > 0
    lab, n = ndimage.label(ndimage.binary_fill_holes(a) & ~a)
    if n:
        gr = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
        loch = np.isin(lab, 1 + np.nonzero(gr <= 20)[0])
        _, (iy, ix) = ndimage.distance_transform_edt(~a, return_indices=True)
        c[loch] = c[iy[loch], ix[loch]]
    return c


KALLE_BILDER = [i for i in range(6, 30) if i not in (16, 18)]   # GIF 16, 18: Arm verwischt (weißer Schleier)


def nr_95012():
    """12 Kalle entsetzt (W3, starrt auf die Pfütze): vorher 3 Posen (Hocke, Stehen, Hände am Kopf). Jetzt fährt er
    aus der Hocke neben dem Koffer hoch, springt vor Schreck und greift sich an den Kopf; der Koffer bleibt stehen.
    GIF 6–29 ohne 16 und 18, 70 ms, die letzte Pose wird gehalten. Die Zelle wird 219 breit und oben 12 Zeilen höher
    (der Sprung ragte 4 px über die alte Zelle). Linien aus dem GIF bleiben erhalten (gif2_quellen.nur_linien)."""
    if "kalle" in PIXELLAB:
        # PixelLab Weg C aus den drei gezeichneten Posen: Hocke -> Hochfahren -> Stehen (Bild 0–9), Stehen -> Hände an
        # den Kopf (Bild 10–17); der Koffer bleibt stehen. Zelle 219 breit, Höhe wie gezeichnet. Die Hocke ist auf
        # 0,88 verkleinert (Sebastian 21.12.: „im ersten Bild sehr groß gegenüber dem Stehen“), Bild 1 ist ein neuer
        # Zwischenschritt Hocke (klein) -> Hocke vor dem Sprung, ab Bild 2 der bisherige Sprung.
        b = bogen("kalle")
        breiter(b, 219)
        bilder = _pixellab("kalle", 219)
        n = len(bilder)
        _ersetzen("kalle", "entsetzt", bilder, 80, [0, 0, 0] + list(range(1, n)) + [n - 1] * 8)
        return
    import gif2_quellen as q2
    b = bogen("kalle")
    rf = gif.randfarbe(b.get("idle", 0))
    breiter(b, 219)
    _hoeher(b, q2.KALLE_OBEN)
    q = _quelle("kalle", "kalle")
    koepfe = [_kopf_quelle(z, _haar_kalle, KALLE_KOPF) for z in _koepfe(b, "entsetzt", 3, [("idle", 0)])]
    koepfe = [k for k in koepfe if k is not None and (k[..., 3] > 0).sum() > 200]
    bilder = [_kalle_shirt(_sauber(_kalle_kopf(q[i], koepfe, rf), rf, 12)) for i in KALLE_BILDER]
    n = len(bilder)
    _ersetzen("kalle", "entsetzt", bilder, 70, list(range(n)) + [n - 1] * 8)


def _haarspitze(c):
    """Oberster Punkt von Max' Haar (größte Haarfläche): (y, x-Mitte der obersten 6 Haarzeilen)."""
    h = (c[..., 3] > 0) & _haar_max(c[..., :3])
    lab, n = ndimage.label(h)
    if n == 0:
        return None
    gr = ndimage.sum(h, lab, range(1, n + 1))
    h = lab == 1 + int(np.argmax(gr))
    ys, xs = np.nonzero(h)
    y = ys.min()
    return y, float(xs[ys < y + 6].mean())


def _kater_maske(c, y):
    """Katze auf dem Kopf: alles über der Haarspitze und helle graublaue Teile, die daran hängen (Schwanz)."""
    m = c[..., 3] > 0
    f = c[..., :3].astype(int)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    oben = np.zeros(m.shape, bool)
    oben[:y] = True
    grau = m & ((3 * r + 6 * g + b) / 10 > 110) & (b >= r) & (b - r < 60) | (m & oben)
    lab, n = ndimage.label(grau, structure=np.ones((3, 3)))
    k = np.isin(lab, np.unique(lab[oben & grau])) & (lab > 0)
    return ndimage.binary_dilation(k, iterations=1) & m & ~(_haar_max(c[..., :3]) & ~oben) | (m & oben)


def _schwanz_weg(c, y, x, band=30, rest=40):
    """Reste des GIF-Katzenschwanzes neben dem Kopf: helle graublaue Teile im Kopfband, die an den Rand der Figur
    links vom Kopf an den Rand der Figur stoßen (Augenweiß liegt innen, Blick nach rechts), dazu ihre dunkle Kontur und kleine abgetrennte Inseln."""
    m = c[..., 3] > 0
    f = c[..., :3].astype(int)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    band_m = np.zeros(m.shape, bool)
    band_m[: y + band] = True
    grau = m & band_m & ((3 * r + 6 * g + b) / 10 > 110) & (b >= r) & (b - r < 60)
    aussen = ndimage.binary_dilation(~m, iterations=3)
    links = np.zeros(m.shape, bool)
    links[:, : max(0, int(x) - 12)] = True
    lab, n = ndimage.label(grau, structure=np.ones((3, 3)))
    weg = np.isin(lab, np.unique(lab[grau & aussen & links])) & (lab > 0) & links
    weg = ndimage.binary_dilation(weg, iterations=1) & m & ~_haar_max(c[..., :3]) & band_m
    c[weg] = 0
    # dünne dunkle Schwanzkontur (1–2 px breit), die am Haar hängen bleibt
    m = c[..., 3] > 0
    duenn = m & ~ndimage.binary_opening(m, structure=np.ones((3, 3))) & band_m & links
    lab, n = ndimage.label(duenn, structure=np.ones((3, 3)))
    haar = _haar_max(c[..., :3])
    for k in range(1, n + 1):
        t = lab == k
        if t.sum() >= 3 and not (t & haar).any():
            c[t] = 0
    m = c[..., 3] > 0
    lab, n = ndimage.label(m, structure=np.ones((3, 3)))
    if n > 1:
        groesse = ndimage.sum(m, lab, range(1, n + 1))
        haupt = 1 + int(np.argmax(groesse))
        klein = (lab > 0) & (lab != haupt) & (groesse[lab - 1] < rest)
        c[klein] = 0
    return c


def _pixel_aufsetzen(c, pixel, versatz):
    """Gezeichnete Pixel (aus dem alten Aufrappel-Bild) statt der GIF-Katze auf den Kopf setzen."""
    spitze = _haarspitze(c)
    if spitze is None:
        return c
    y, x = spitze
    c = c.copy()
    c[_kater_maske(c, y)] = 0
    c = _schwanz_weg(c, y, x)
    dy, dx = versatz
    h, w = c.shape[:2]
    for yy, xx in zip(*np.nonzero(pixel[..., 3] > 0)):
        ty, tx = int(round(yy + y + dy)), int(round(xx + x + dx))
        if 0 <= ty < h and 0 <= tx < w:
            c[ty, tx] = pixel[yy, xx]
    return c


def nr_95019():
    """19 Max aufrappeln (W2, Pixel landet auf Max' Kopf): vorher zwei Posen (Sitzen, Knien). Jetzt zieht er die
    Beine an, rollt aufs Knie und drückt sich hoch, Pixel bleibt auf dem Kopf sitzen. GIF 4–29, 60 ms. Kopf und
    Pixel aus dem GIF (ein eingesetzter Kopf würde Pixel abschneiden); Stoffe wie die übrigen Max-GIFs."""
    if "max_aufrappeln" in PIXELLAB:
        # PixelLab Weg C: gezeichnetes Sitzbild -> gezeichnetes Kniebild, Pixel bleibt auf dem Kopf (kleine Löcher im
        # Pulli beim Erzeugen gefüllt). Die Jeans der beiden gezeichneten Posen waren im Pulli-Marine; vor dem Erzeugen
        # auf die Jeanstöne des Stands gesetzt (Sebastian 21.12.: „Hose hat die falsche Farbe“).
        _ersetzen("max", "aufrappeln", _pixellab("max_aufrappeln", bogen("max").W), 110)
        _pixel_auf_max_kopf()
        return
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_aufrappeln")
    # Pixel aus dem alten gezeichneten Bild (sitzt auf dem Kopf); die GIF-Katze sah nicht nach Pixel aus
    # (Sebastian 21.12.). Versatz zur Haarspitze wie im alten Bild.
    alt = b.get("aufrappeln", 2)
    ay, ax = _haarspitze(alt)
    km = _kater_maske(alt, ay)
    ys, xs = np.nonzero(km)
    pixel = np.zeros((ys.max() - ys.min() + 1, xs.max() - xs.min() + 1, 4), np.uint8)
    pixel[ys - ys.min(), xs - xs.min()] = alt[ys, xs]
    versatz = (ys.min() - ay, xs.min() - ax)
    bilder = [_pixel_aufsetzen(_max(q[i], rf), pixel, versatz) for i in range(4, 30)]
    _ersetzen("max", "aufrappeln", bilder, 60)
