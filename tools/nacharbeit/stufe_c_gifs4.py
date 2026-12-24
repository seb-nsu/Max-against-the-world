"""GIF-Paket 4 (Liste Nr. 34–44 aus gif-vorlagen-2026-12-20/liste.md): Bewegungen aus Sebastians Gemini-Chat-GIFs
vom 20.12.2026, mit gif4_quellen.py eingepasst (Quellen g4_<name>.png, Zellen oben und seitlich erweitert).

Wird von stufe_c.py geladen. Farben wie im GIF (Palette des ganzen Bogens, kein Umfärben auf den Stand); hier nur
Magenta-Saum schälen, Krümel weg und den Außenrand in der Konturfarbe des Stands. Ragt die Bewegung über die alte Zelle
(Zirkel, Stake, fliegender Geist, Gerds Ausfallschritt), wird der Bogen oben bzw. beidseits gleich weit erweitert.
Nummern nr_94<Listennummer>; die Bilder laufen im GIF-Takt (100 ms), Rückwege über „folge“ ohne neue Zellen.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

import gif_einpassen as gif  # noqa: E402
import gemini_einpassen as ge  # noqa: E402
from gif4_quellen import AUFTRAEGE, OBEN, SEITE
from stufe_c import bogen, anhaengen, umfaerben, krumen_weg
from stufe_c_finale import _hoeher
from stufe_c_welt3 import breiter, _schmidt_magenta_rand_weg

TEXTUR_MAX = 16384


def _umbrechen(b):
    """Breiter Bogen über der Texturgrenze (16384 px): weniger Spalten, mehr Zeilen; die Bildnummern bleiben."""
    sp = TEXTUR_MAX // b.W
    if b.sp <= sp:
        return
    n = b.sp * (b.im.shape[0] // b.H)
    zellen = [b.im[(k // b.sp) * b.H:(k // b.sp + 1) * b.H, (k % b.sp) * b.W:(k % b.sp + 1) * b.W] for k in range(n)]
    n = min(n, max(v["von"] + v["bilder"] for v in b.d["animationen"].values()))
    neu = np.zeros((-(-n // sp) * b.H, sp * b.W, 4), np.uint8)
    for k in range(n):
        neu[(k // sp) * b.H:(k // sp + 1) * b.H, (k % sp) * b.W:(k % sp + 1) * b.W] = zellen[k]
    b.im, b.orig, b.sp = neu, np.zeros_like(neu), sp
    b.d["spalten"] = sp


_ALT = {}   # Zellgröße des Bogens vor der ersten Erweiterung durch dieses Paket (Bezug der Quellen)


def _quelle(name, vorsilbe="g4"):
    datei, fid, bezug, bb, vor = AUFTRAEGE[name]
    b = bogen(fid)
    _ALT.setdefault(fid, (b.W, b.H))
    w0, h0 = _ALT[fid]
    q = np.asarray(Image.open(ge.ZIEL / f"{vorsilbe}_{name}.png"))
    qw = w0 + 2 * SEITE
    return [q[:, i * qw:(i + 1) * qw] for i in range(q.shape[1] // qw)], w0, h0


def _bilder(name, nummern, mindest=6, magenta=True, klaeren=False, pixellab=False):
    """GIF-Bilder bereinigen; der Bogen wächst, falls die gewählten Bilder über die Zelle ragen. PixelLab-Bilder
    (pl4_*.png) sind aus dem Standbild gezeichnet: dort nur Krümel weg, Farben und Kontur bleiben."""
    fid = AUFTRAEGE[name][1]
    b = bogen(fid)
    q, w0, h0 = _quelle(name, "pl4" if pixellab else "g4")
    if nummern is None:
        nummern = range(len(q))
    sel = [q[i] for i in nummern]
    a = np.any([c[..., 3] > 0 for c in sel], 0)
    ys, xs = np.nonzero(a)
    oben = max(0, OBEN - int(ys.min()))
    seite = max(0, SEITE - int(xs.min()), int(xs.max()) - (SEITE + w0 - 1))
    if b.H < h0 + oben:
        _hoeher(b, h0 + oben - b.H)
    if b.W < w0 + 2 * seite:
        breiter(b, w0 + 2 * seite + (w0 + 2 * seite - b.W) % 2)
        _umbrechen(b)
    links = SEITE - (b.W - w0) // 2
    rf = gif.randfarbe(b.get("idle", 0))
    aus = []
    for c in sel:
        c = c[OBEN - (b.H - h0):, links:links + b.W].copy()
        if pixellab:
            aus.append(gif.kleinteile_weg(c, mindest))
            continue
        _schmidt_magenta_rand_weg(c)
        c = gif.kleinteile_weg(c, mindest)
        c = _fremd_weg(c, magenta)
        if klaeren:
            c = _klaeren(c)
        aus.append(gif.saum(c, rf, np.ones(c.shape[:2], bool)))
    return aus


def _klaeren(c, runden=2):
    """Klarer Rand und keine Sprenkel (Sebastian 21.12.: Werbepause und Beamter „unruhig, krusselig“). Der GIF-Saum
    hinterlässt direkt innen an der Kontur Mischfarben (Braun, Orange zwischen dunkler Kontur und hellem Stoff): Ein
    Pixel der 2. Randreihe, das deutlich dunkler ist als die häufigste Farbe der tieferen Pixel (ab Reihe 3) im
    5×5-Umfeld, bekommt diese Farbe. Im Innern bekommt ein Pixel ohne gleichfarbigen Nachbarn die häufigste
    Nachbarfarbe, ebenso gleichfarbige Splitter unter vier Pixeln (Bruchstücke der Anzugpunkte, die von Bild zu Bild
    flackern). Dunkle Pixel (Linien, Augen, Brille) bleiben."""
    for _ in range(runden):
        c = _splitter_weg(c)
        a = c[..., 3] > 0
        tiefe = ndimage.distance_transform_cdt(a, metric="chessboard")
        h, w = a.shape
        lum = c[..., :3].astype(int) @ np.array([299, 587, 114]) // 1000
        k = (c[..., 0].astype(np.int64) << 16) | (c[..., 1].astype(np.int64) << 8) | c[..., 2]
        neu = c.copy()
        for y, x in zip(*np.nonzero(a & (tiefe >= 2) & (lum >= 70))):
            y0, y1, x0, x1 = max(0, y - 2), min(h, y + 3), max(0, x - 2), min(w, x + 3)
            if tiefe[y, x] == 2:
                tief = tiefe[y0:y1, x0:x1] >= 3
                kk, ll = k[y0:y1, x0:x1][tief], lum[y0:y1, x0:x1][tief]
                if kk.size < 2:
                    continue
                werte, n = np.unique(kk, return_counts=True)
                m = int(werte[n.argmax()])
                if lum[y, x] < ll[kk == m][0] - 30:
                    neu[y, x, :3] = (m >> 16, (m >> 8) & 255, m & 255)
            else:
                sy, sx = slice(max(0, y - 1), y + 2), slice(max(0, x - 1), x + 2)
                kk = k[sy, sx][a[sy, sx]]
                if (kk == k[y, x]).sum() == 1:
                    werte, n = np.unique(kk[kk != k[y, x]], return_counts=True)
                    m = int(werte[n.argmax()])
                    neu[y, x, :3] = (m >> 16, (m >> 8) & 255, m & 255)
        c = neu
    return c


def _splitter_weg(c, krume=4):
    a = c[..., 3] > 0
    lum = c[..., :3].astype(int) @ np.array([299, 587, 114]) // 1000
    k = (c[..., 0].astype(np.int64) << 16) | (c[..., 1].astype(np.int64) << 8) | c[..., 2]
    k = np.where(a, k, -1)
    weg = np.zeros(a.shape, bool)
    for f in np.unique(k[a & (lum >= 70)]):
        lab, n = ndimage.label(k == f)
        if n:
            g = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
            weg |= np.isin(lab, 1 + np.nonzero(g < krume)[0])
    h, w = a.shape
    neu = c.copy()
    for y, x in zip(*np.nonzero(weg)):
        sy, sx = slice(max(0, y - 1), y + 2), slice(max(0, x - 1), x + 2)
        kk = k[sy, sx][a[sy, sx] & ~weg[sy, sx]]
        if kk.size:
            werte, n = np.unique(kk, return_counts=True)
            m = int(werte[n.argmax()])
            neu[y, x, :3] = (m >> 16, (m >> 8) & 255, m & 255)
    return neu


ROT_SAUM = (162, 38, 51)   # Magenta-Mischpixel landen in der Bogenpalette als dieses Rot (Schienbein, Finger)


def _fremd_weg(c, magenta=True, runden=6):
    """Fremdpixel aus dem GIF-Hintergrund: das Saum-Rot und (wo die Figur kein Lila trägt) rosa-lila Pixel bekommen die
    häufigste Farbe ihrer übrigen Nachbarn."""
    a = c[..., 3] > 0
    r, g, b = (c[..., k].astype(int) for k in range(3))
    weg = a & (c[..., :3] == ROT_SAUM).all(-1)
    if magenta:
        weg |= a & (r > 1.5 * g) & (b > 1.2 * g) & (r > 80)
    for _ in range(runden):
        if not weg.any():
            break
        for y, x in zip(*np.nonzero(weg)):
            nb = [tuple(c[yy, xx, :3]) for yy in range(max(0, y - 1), min(c.shape[0], y + 2))
                  for xx in range(max(0, x - 1), min(c.shape[1], x + 2)) if c[yy, xx, 3] > 0 and not weg[yy, xx]]
            if nb:
                c[y, x, :3] = max(set(nb), key=nb.count)
                weg[y, x] = False
    return c


def _ersetzen(b, an, neu, folge=None, ms=100):
    """Bewegung besteht danach genau aus den neuen Bildern (alte Zellen leer)."""
    a = b.anim(an)
    alt_n = a["bilder"]
    anhaengen(b, an, neu)
    leer = np.zeros_like(neu[0])
    for i in range(alt_n + len(neu)):
        b.put(an, i, neu[i] if i < len(neu) else leer)
    a["bilder"] = len(neu)
    a["ms"] = ms
    a.pop("folge", None)
    if folge is not None:
        a["folge"] = list(folge)
    _zeilen_kuerzen(b)


def _zeilen_kuerzen(b):
    """Leere Zeilen am Bogenende weg: cq_figur.gd rechnet die Zeilenzahl aus der höchsten Bildnummer; eine
    überzählige Zeile (anhaengen() lässt beim Umzug der Bewegung eine stehen) verzerrt die Bildhöhe (Beamter im
    Startbüro doppelt hoch, Bildschirmtest 20.12.)."""
    gesamt = max(v["von"] + v["bilder"] for v in b.d["animationen"].values())
    zeilen = -(-gesamt // b.sp)
    if b.im.shape[0] > zeilen * b.H:
        assert not b.im[zeilen * b.H:, ..., 3].any()
        b.im = b.im[:zeilen * b.H].copy()
        b.orig = b.orig[:zeilen * b.H].copy()


# PixelLab-Fassung (21.12.2026, Paket P4): Skelett aus Sebastians GIF bzw. Anfang und Ende festgehalten, die Pixel
# zeichnet PixelLab aus dem Standbild (Rückmeldungen 21.12.: unruhige Ränder, Archimedes wächst, Deckert-Nacken,
# Werbepause sinkt ein, Gerd macht einen Schritt und Gesicht passt nicht). Quellen pl4_<name>.png im Format der
# g4-Quellen (Zelle oben +50, seitlich +80, Figur wie im Stand). Ohne Eintrag gilt die GIF-Fassung von oben.
PIXELLAB = {"archimedes_zirkel", "beamter_stempeln", "deckert_seitschritt", "werbepause_handy", "werbepause_gestank",
            "erzaehler_drehbuch", "faehrmann_staken", "geist_fliehen", "gerd_rad", "gerd_praesentieren"}


def _pixellab(name, an, folge, ms, mindest=8, duenne_weg=False, klein=0, strichfarbe=None, nach=None):
    fid = AUFTRAEGE[name][1]
    bilder = _bilder(name, None, mindest, pixellab=True)
    if nach:
        bilder = [nach(c, bilder[0]) for c in bilder]   # Bild 0 (Arme unten) dient als Bezug
    if strichfarbe:
        bilder = [_striche_weg(c, strichfarbe) for c in bilder]
    if duenne_weg:
        bilder = [_duenne_weg(c, klein) for c in bilder]
    _ersetzen(bogen(fid), an, bilder, folge, ms)


STAB_UMRISS, STAB_HOLZ = (24, 20, 37), (184, 111, 80)
STAB_RAND = 20   # Fährmann staken: so viel breiter wird die Zelle je Seite
DEBUG = False
STAB_FARBEN = [(62, 39, 49), (24, 20, 37), (184, 111, 80), (133, 87, 73), (100, 67, 63), (67, 64, 73), (97, 96, 100),
               (121, 74, 62)]


def _an_stelle(maske, x, y):
    """Nur die Teile der Maske, die (8er-Nachbarschaft) an den Punkt (x, y) ±3 px reichen."""
    lab, _ = ndimage.label(maske, np.ones((3, 3)))
    ids = set(lab[max(0, y - 3):y + 4, max(0, x - 3):x + 4].ravel()) - {0}
    return np.isin(lab, list(ids))


def _stab_gerade(c, _erstes=None):
    """Fährmann-Stake gerade ziehen (Sebastian 22.12.: „der Stab verbiegt, wirkt wie aus Gummi“). Stake = Pixel in
    Stakenfarben, die ein 6×6-Öffnen nicht überstehen (die Stake ist 5 px breit), rechts vom Körper. Eine robust
    angepasste Gerade (RANSAC, fester Zufall) ersetzt sie: alte Stakenpixel nahe der Geraden weg (auch das Stück über
    der oberen Hand, das oft schräg wegknickt), neue Stake 5 px breit (Umriss, 3× Holz, Umriss) wie im Stand, nur auf
    freie Pixel, also hinter Händen und Körper."""
    a = c[..., 3] > 0
    koerper = ndimage.binary_opening(a, np.ones((6, 6)))
    farbe = np.zeros(a.shape, bool)
    for f in STAB_FARBEN:
        farbe |= (c[..., :3] == f).all(-1)
    stab = farbe & ~koerper
    stab[:, :int(np.nonzero(koerper)[1].mean()) + 10] = False   # die Stake steht vor ihm (Blick nach rechts)
    ys, xs = np.nonzero(stab)
    if len(ys) < 40:
        return c
    rng = np.random.default_rng(0)
    best, bn = None, 0
    for _ in range(600):
        i, j = rng.choice(len(ys), 2, replace=False)
        if abs(ys[i] - ys[j]) < 40:
            continue
        m = (xs[j] - xs[i]) / (ys[j] - ys[i])
        if abs(m) > 0.7:
            continue
        n = int((np.abs(xs - (xs[i] + m * (ys - ys[i]))) < 3).sum())
        if n > bn:
            best, bn = (m, xs[i] - m * ys[i]), n
    if best is None or bn < 60:
        return c
    m, b0 = best
    nah = np.abs(xs - (m * ys + b0)) < 4
    m, b0 = np.polyfit(ys[nah], xs[nah], 1)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    band = stab & (np.abs(xx - (m * yy + b0)) < 22)
    ys2 = np.nonzero(band & (np.abs(xx - (m * yy + b0)) < 4))[0]
    y0, y1 = int(ys2.min()), int(ys2.max())
    weg = _an_stelle(band, int(round(m * y0 + b0)), y0) | _an_stelle(band, int(round(m * y1 + b0)), y1)
    weg |= band & (np.abs(xx - (m * yy + b0)) < 4)
    hand = koerper & (np.abs(xx - (m * yy + b0)) < 3)            # obere Hand an der Stake
    if hand.any():                                               # alte, schräge Spitze über der Hand (steil, schmal)
        lab, _ = ndimage.label(band & ~weg, np.ones((3, 3)))
        for k, sl in enumerate(ndimage.find_objects(lab), 1):
            hoch, breit = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            if sl[0].start < np.nonzero(hand)[0].min() and hoch >= 2 * breit:
                weg |= lab == k
    wy, wx = np.nonzero(weg)                                     # neue Stake = Sehne von alter Spitze zu altem Fuß
    y0, y1 = int(wy.min()), int(wy.max())
    x0, x1 = wx[wy <= y0 + 1].mean(), wx[wy >= y1 - 1].mean()
    m = (x1 - x0) / (y1 - y0)
    b0 = x0 - m * y0
    if DEBUG:
        print("stab", round(m, 3), round(b0, 1), y0, y1, int(weg.sum()))
    c = c.copy()
    c[weg] = 0
    lab, n = ndimage.label(c[..., 3] > 0, np.ones((3, 3)))   # abgerissene Reste der alten Spitze
    for k, sl in enumerate(ndimage.find_objects(lab), 1):
        teil = lab[sl] == k
        if teil.sum() < 80 and (np.abs(xx[sl] - (m * yy[sl] + b0))[teil] < 22).all():
            c[sl][teil] = 0
    frei = c[..., 3] == 0
    h, w = frei.shape
    for y in range(y0, y1 + 1):
        xm = int(round(m * y + b0))
        for dx, f in zip(range(-2, 3), (STAB_UMRISS, STAB_HOLZ, STAB_HOLZ, STAB_HOLZ, STAB_UMRISS)):
            x = xm + dx
            if 0 <= x < w and frei[y, x]:
                c[y, x, :3], c[y, x, 3] = f, 255
    for y in (y0, y1):                                   # Enden in Umrissfarbe
        xm = int(round(m * y + b0))
        for x in range(max(0, xm - 2), min(w, xm + 3)):
            if c[y, x, 3] and (c[y, x, :3] == STAB_HOLZ).all():
                c[y, x, :3] = STAB_UMRISS
    return c


GERD_UMRISS = (38, 43, 68)
GERD_LILA = [(100, 42, 144), (125, 57, 171), (171, 95, 216), (223, 149, 247)]   # Schatten, Mitte, Licht, Glanz


def _gerd_arm(c, erstes):
    """Gerds Dreharm sauber (Sebastian 22.12.: „unsauber von Farbausfüllung und Farbe“). PixelLab malt den
    erhobenen Arm als glatte lila Fläche ohne Umriss und ohne Pailletten. Arm = lila Pixel außerhalb des Sakkos aus
    Bild 0 (Arme unten, 2 px aufgeweitet), nur Teile ab 40 px, die ein Öffnen mit r = 2 überstehen (keine Säume, wenn
    er sich vorbeugt). Er bekommt den Umriss des Sakkos (auch zum Rumpf hin), oben/vorn eine Lichtkante, unten/hinten
    Schatten, in der Mitte das Sakko-Lila mit eingestreuten Pailletten (fester Raster)."""
    def lila_von(x):
        r, g, b = (x[..., k].astype(int) for k in range(3))
        return (x[..., 3] > 0) & (b > g + 30) & (r > g + 15)
    lila = lila_von(c)
    rumpf = ndimage.binary_dilation(lila_von(erstes), iterations=2)
    arm = ndimage.binary_opening(lila & ~rumpf, _scheibe(2))
    lab, n = ndimage.label(arm)
    if not n:
        return c
    groesse = ndimage.sum(arm, lab, range(1, n + 1))
    arm = np.isin(lab, [k + 1 for k, gr in enumerate(groesse) if gr >= 40])
    arm = ndimage.binary_dilation(arm, iterations=2) & lila & ~ndimage.binary_erosion(rumpf, iterations=3)
    if not arm.any():
        return c
    c = c.copy()
    voll = ndimage.binary_fill_holes(arm)
    aussen = ~ndimage.binary_erosion(voll, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
    rand = arm & aussen
    # Lichtseite: Normale nach oben oder vorn (rechts) zeigt aus dem Arm heraus
    weich = ndimage.gaussian_filter(voll.astype(float), 1.5)
    gy, gx = np.gradient(weich)
    licht = (-gy + gx * 0.5) < 0          # Gradient zeigt nach innen; außen liegt oben/rechts
    innen = arm & ~rand
    tief = ndimage.distance_transform_edt(voll)
    yy, xx = np.nonzero(arm)
    for y, x in zip(yy, xx):
        if rand[y, x]:
            f = GERD_UMRISS
        elif tief[y, x] < 2.5:
            f = GERD_LILA[2] if licht[y, x] else GERD_LILA[0]
        else:
            f = GERD_LILA[1]
            if (x * 7 + y * 13) % 23 == 0:
                f = GERD_LILA[3]
            elif (x * 5 + y * 11) % 17 == 0:
                f = GERD_LILA[2]
        c[y, x, :3] = f
    return c


def _scheibe(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r + r


def _striche_weg(c, farbe):
    """1-px-Striche dieser Farbe abschälen (Archimedes: Kreisbogen am Zirkel hängt an der Spitze): ein Pixel mit
    höchstens zwei deckenden Nachbarn (4er) fällt weg, bis nichts mehr fällt. Flächen dieser Farbe im Gewand haben
    rundum Nachbarn und bleiben."""
    for _ in range(80):
        a = c[..., 3] > 0
        n = ndimage.convolve(a.astype(int), np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), mode="constant")
        weg = a & (c[..., :3] == farbe).all(-1) & (n <= 2)
        if not weg.any():
            break
        c[weg] = 0
    return c


def _duenne_weg(c, klein=0):
    """Freistehende 1-px-Striche, die PixelLab neben die Figur zeichnet (Archimedes: Kreisbogen und Klammer am Boden),
    und freie Teile unter klein Pixeln (Beamter: Blattkante unter dem Stempel) weg; die Figur (größte Fläche) bleibt."""
    a = c[..., 3] > 0
    lab, n = ndimage.label(a, np.ones((3, 3)))
    if n < 2:
        return c
    g = ndimage.sum(a, lab, range(1, n + 1))
    kern = ndimage.binary_erosion(a, np.ones((2, 2)))
    for k in range(1, n + 1):
        if k - 1 != int(g.argmax()) and (g[k - 1] < klein or not (kern & (lab == k)).any()):
            c[lab == k] = 0
    return c


def _einbauen(name, an, nummern, folge=None, ms=100, magenta=True, farben=None, klaeren=False):
    fid = AUFTRAEGE[name][1]
    bilder = _bilder(name, nummern, magenta=magenta, klaeren=klaeren)
    if farben:
        bilder = [umfaerben(c, farben) for c in bilder]
    _ersetzen(bogen(fid), an, bilder, folge, ms)


def _zirkel_reste_weg(c):
    """Animationsprüfung 24.12. (Archimedes zirkel 12–16): Sobald der Zirkel vom Boden abhebt, hingen unter dem
    Schenkel abgerissene Strichstücke bis zum Boden und rechts neben den Füßen schwebten Reste der Bodenlinie. Dünne
    Stücke (nicht im 3×3-geöffneten Körper) rechts von x 90 zählen ab 25 px als Zirkelschenkel; was ganz unterhalb
    des tiefsten Schenkels liegt, fällt weg."""
    a = c[..., 3] > 0
    k = ndimage.binary_opening(a, np.ones((3, 3)))
    lab, n = ndimage.label(k)
    koerper = lab == 1 + int(np.argmax(ndimage.sum(k, lab, range(1, n + 1))))
    duenn = a & ~ndimage.binary_dilation(koerper)
    lab, n = ndimage.label(duenn, np.ones((3, 3)))
    teile = [(sl, int((lab[sl] == j).sum()), j) for j, sl in enumerate(ndimage.find_objects(lab), 1)]
    schenkel = [sl[0].stop for sl, gr, _ in teile if gr >= 25 and sl[1].start >= 90 and sl[0].stop < c.shape[0] - 20]
    if not schenkel:
        return c
    unten = max(schenkel)
    c = c.copy()
    for sl, gr, j in teile:
        if sl[0].start >= unten and sl[1].start >= 90:
            c[sl][lab[sl] == j] = 0
    return c


def nr_94034():
    """34 archimedes zirkel: vorher 4 Posen, das Bücken ruckte. GIF: bückt sich (0–9), setzt den Zirkel auf und zieht
    den Kreis (10–29); danach richtet er sich über dieselben Bilder rückwärts wieder auf."""
    if "archimedes_zirkel" in PIXELLAB:
        # Sebastian 22.12. „prüfe, ob das korrekt ist“: wie in den alten Posen bückt er sich, setzt den Zirkel auf den
        # Boden, zieht einen Kreis (der Strich bleibt stehen), richtet sich mit erhobenem Finger auf (gehalten) und
        # geht zurück in den Stand. Vier Abschnitte Weg C zwischen den alten Posen, Kreisstrich darf nicht weg.
        # Animationsprüfung 24.12. (Sebastian: neu mit PixelLab): Zielposen vorher mit dem blaugrauen Haar des Stands
        # (Haar und Bart waren in 1–17 weiß), Aufrichten mit erhobenem Finger in sechs statt zwei Bildern (Sprung
        # 13 → 14). Abschnitte: bücken (0–5), Kreis ziehen (6–13), aufrichten (14–19, gehalten), zurück (20–23).
        # Sobald der Zirkel in der Luft ist (ab 15), fallen schwebende Reste der Bodenlinie weg.
        roh = _bilder("archimedes_zirkel", None, 3, pixellab=True)
        bilder = [_zirkel_reste_weg(c) if i >= 15 else c for i, c in enumerate(roh)]
        folge = list(range(20)) + [19, 19, 19] + list(range(20, 24))
        return _ersetzen(bogen("archimedes"), "zirkel", bilder, folge, 140)
    _einbauen("archimedes_zirkel", "zirkel", range(30), list(range(30)) + list(range(12, -1, -1)))


def nr_94035():
    """35 beamter_2 stempeln: vorher 5 Posen mit großem Armweg. GIF: Stempel hoch, kräftig auf das Blatt, hochheben,
    draufpusten. Der Tisch aus dem GIF und die Pustewolke sind entfernt (gif4_quellen.py). Ab Bild 15 ist der Stempel
    wieder oben; der Abdruck auf dem (entfernten) Blatt bliebe sonst frei in der Luft stehen."""
    if "beamter_stempeln" in PIXELLAB:
        # Fable-Review 23.12. (R6-PR-104): Der Stempel muss auf den Tisch wie auf main (ausholen, aufdrücken,
        # anhauchen). Weg C in drei Abschnitten zwischen Stand und den main-Posen „hoch“ (Zelle 18) und „Druck“
        # (Zelle 20): Bilder 0–8 ausholen, 9–14 runter (die zwei Bilder mit Wischspur und Krümeln fehlen), 15–22
        # anhauchen. Etwa 2,2 s; der Stempel bleibt in derselben Hand (Sebastian 22.12.).
        folge = [0, 0] + list(range(1, 9)) + [8] + list(range(9, 15)) + [14] * 4 + list(range(15, 22)) + [21] * 3 + [22]
        return _pixellab("beamter_stempeln", "stempeln", folge, 70, duenne_weg=True, klein=80)
    b = bogen("beamter_2")
    bilder = _bilder("beamter_stempeln", range(30), klaeren=True)
    bilder = bilder[:15] + [gif.kleinteile_weg(c, 400) for c in bilder[15:]]
    _ersetzen(b, "stempeln", bilder)


def _kopf_tausch(bilder, st, zeilen, leeren=None):
    """Kopf (oberste zeilen Zeilen samt Hut) aus dem Stand auf die GIF-Bilder setzen, ausgerichtet an Oberkante und
    Gesichtsvorderkante. Gemini zeichnet das Gesicht jünger und ohne Bart (Deckert). Geleert wird der GIF-Kopf nur in
    den obersten leeren Zeilen: darunter liegt der Nacken, der beim Stand-Kopf weiter hinten sitzt (Sebastian 21.12.:
    Deckert verlor beim Seitschritt einen Teil vom Nacken)."""
    leeren = zeilen if leeren is None else leeren
    def lage(c):
        a = c[..., 3] > 0
        top = int(np.nonzero(a.any(1))[0][0])
        return top, int(np.nonzero(a[top:top + zeilen].any(0))[0].max())
    top_s, vorn_s = lage(st)
    kopf = st[top_s:top_s + zeilen]
    xs = np.nonzero((kopf[..., 3] > 0).any(0))[0]
    links_s = int(xs.min())
    aus = []
    for c in bilder:
        c = c.copy()
        top, vorn = lage(c)
        dx = vorn - vorn_s
        x0, x1 = max(0, links_s + dx), min(c.shape[1], vorn + 1)
        c[top:top + leeren, x0:x1] = 0
        for yy in range(zeilen):
            for x in xs:
                if kopf[yy, x, 3] and 0 <= x + dx < c.shape[1]:
                    c[top + yy, x + dx] = kopf[yy, x]
        aus.append(c)
    return aus


def nr_94036():
    """36 deckert seitschritt: vorher 2 Posen, das Bein sprang. GIF: Schritt nach vorn und zurück (Bilder 4–25).
    Kopf mit Hut aus dem Stand (im GIF ohne Bartstoppeln, jünger)."""
    if "deckert_seitschritt" in PIXELLAB:   # Kopf und Nacken aus dem Stand gezeichnet, kein Kopftausch nötig
        return _pixellab("deckert_seitschritt", "seitschritt", None, 140)
    b = bogen("deckert")
    bilder = _kopf_tausch(_bilder("deckert_seitschritt", range(4, 26)), b.get("idle", 0), 46, 34)
    _ersetzen(b, "seitschritt", bilder)


WP_GRAU, WP_UMRISS = (130, 131, 134), [(13, 14, 14), (5, 4, 9)]
WP_SCHILD, WP_STERN = (175, 135, 109), (92, 58, 38)


def _wp_megafon(st):
    """Megafon im Stand: größtes Stück aus Grau und Megafon-Umriss links vom Gesicht (x < 182, Zeilen 50–129)."""
    g = (st[..., :3] == WP_GRAU).all(-1)
    m = g.copy()
    for f in WP_UMRISS:
        m |= (st[..., :3] == f).all(-1)
    m[:, 182:] = False
    m[:50] = False
    m[130:] = False
    lab, _ = ndimage.label(m, np.ones((3, 3)))
    ids = set(lab[g & m].ravel()) - {0}
    return lab == max(ids, key=lambda i: (lab == i).sum()), g


def _megafon_flicken(c, st):
    """Animationsprüfung 24.12. (A): PixelLab ließ die grauen Teile des Megafons (Trichterrand, Griffstück)
    durchsichtig, die Löcher wechselten von Bild zu Bild. Das Megafon des Stands wird am Megafon-Umriss ausgerichtet
    (Verschiebung bis ±12 px mit den meisten Treffern) und füllt nur leere Pixel; danach schließen eingeschlossene
    Löcher im Megafon-Kasten, die überwiegend an Grau oder Megafon-Umriss grenzen, mit dem Grau des Stands."""
    tm, tg = _wp_megafon(st)
    um = np.zeros(c.shape[:2], bool)
    for f in WP_UMRISS:
        um |= (c[..., :3] == f).all(-1)
    um[:, 182:] = False
    ys, xs = np.nonzero(tm & ~tg)
    h, w = um.shape
    best, dx, dy = -1, 0, 0
    for yy in range(-12, 13):
        for xx in range(-12, 13):
            y2, x2 = ys + yy, xs + xx
            ok = (y2 >= 0) & (y2 < h) & (x2 >= 0) & (x2 < w)
            n = int(um[y2[ok], x2[ok]].sum())
            if n > best:
                best, dx, dy = n, xx, yy
    c = c.copy()
    ys, xs = np.nonzero(tm)
    for y, x in zip(ys, xs):
        if 0 <= y + dy < h and 0 <= x + dx < w and c[y + dy, x + dx, 3] == 0:
            c[y + dy, x + dx] = st[y, x]
    a = c[..., 3] > 0
    g = (c[..., :3] == WP_GRAU).all(-1) & a
    gy, gx = np.nonzero(g)
    x0, x1, y0, y1 = gx.min() - 4, gx.max() + 4, gy.min() - 4, gy.max() + 4
    zu = ndimage.binary_closing(np.pad(a, 4), np.ones((3, 3)))[4:-4, 4:-4]
    lab, n = ndimage.label(ndimage.binary_fill_holes(zu) & ~a)
    rand = g | (um & a)
    for k in range(1, n + 1):
        t = lab == k
        ty, tx = np.nonzero(t)
        if tx.min() < x0 or tx.max() > x1 or ty.min() < y0 or ty.max() > y1:
            continue
        r = ndimage.binary_dilation(t) & a & ~t
        if (r & rand).sum() >= 2 and (r & rand).sum() >= 0.4 * r.sum():
            c[t, :3], c[t, 3] = WP_GRAU, 255
    return c


def _lose_weg(c, groesse=40):
    """Kleine Stücke ohne Verbindung zur Figur weg (loser Bogen neben der Nase, Animationsprüfung 24.12.)."""
    lab, n = ndimage.label(c[..., 3] > 0, np.ones((3, 3)))
    if n < 2:
        return c
    c = c.copy()
    groessen = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    for k, gr in enumerate(groessen, 1):
        if gr < groesse:
            c[lab == k] = 0
    return c


def _stern_aus_stand(c, st):
    """Stern im Schild wie im Stand: alter (zerlaufener) Stern wird Schildfarbe, der Stern des Stands sitzt an
    derselben Stelle relativ zur Mitte der Schildfläche."""
    def schild(x):
        m = (x[..., :3] == WP_SCHILD).all(-1) & (x[..., 3] > 0)
        m[:, :190] = False
        lab, n = ndimage.label(m)
        if not n:
            return None
        return lab == 1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1))))
    ss, sc = schild(st), schild(c)
    if ss is None or sc is None:
        return c
    zu_s = ndimage.binary_fill_holes(ss)
    stern = zu_s & (st[..., :3] == WP_STERN).all(-1)
    ms = np.array(ndimage.center_of_mass(zu_s))
    zu_c = ndimage.binary_fill_holes(sc)
    mc = np.array(ndimage.center_of_mass(zu_c))
    d = np.round(mc - ms).astype(int)
    c = c.copy()
    innen = zu_c & ~sc & ((c[..., :3] == WP_STERN).all(-1) | (c[..., :3] == (72, 77, 107)).all(-1))
    c[innen, :3] = WP_SCHILD
    for y, x in zip(*np.nonzero(stern)):
        y2, x2 = y + d[0], x + d[1]
        if 0 <= y2 < c.shape[0] and 0 <= x2 < c.shape[1] and zu_c[y2, x2]:
            c[y2, x2] = st[y, x]
    return c


def nr_94037():
    """37 dr_werbepause handy_nehmen: vorher 3 Posen. GIF (gespiegelt): Schild unter den Arm, Handy aus der Tasche,
    draufschauen, überrascht zurück. Bilder 13–17 sind im GIF verwischt (zwei Posen übereinander) und fehlen. Am Ende
    hält er das Handy kurz und nimmt über die ersten Bilder rückwärts das Schild wieder hoch (gibt das Handy zurück)."""
    if "werbepause_handy" in PIXELLAB:   # Schild unter den Arm, Handy hoch; zurück über dieselben Bilder
        # Bild 0 ist der Stand (Fable-Review R6-PR-107: vorher fehlte er an Anfang und Ende)
        vor = list(range(9))
        roh = _bilder("werbepause_handy", None, 8, pixellab=True)
        b = bogen("dr_werbepause")
        st = b.get("idle", 0)
        bilder = [_megafon_flicken(c, st) for c in roh]
        return _ersetzen(b, "handy_nehmen", bilder, vor + [8] * 5 + list(range(7, -1, -1)), 110)
    nummern = list(range(13)) + list(range(18, 30))
    vor = list(range(len(nummern)))
    _einbauen("werbepause_handy", "handy_nehmen", nummern, vor + [vor[-1]] * 5 + list(range(12, -1, -1)),
              klaeren=True)


def nr_94038():
    """38 dr_werbepause gestank_flucht: vorher 2 Posen. GIF (gespiegelt): hält sich die Nase, dreht sich weg und
    rennt los (Bilder 0–21); danach läuft er mit dem Renn-Gang nach rechts aus dem Bild (welt_4.gd)."""
    if "werbepause_gestank" in PIXELLAB:
        # Weg C vom Stand bis zum neuen Rennen-Bild 0 (Gänge P6, PR 153; Sebastian 22.12.: alter Renngang stockte,
        # Schuhe abgeschnitten): schnuppert, ekelt sich, Kopf zurück, läuft los; Megafon und Schild bleiben.
        # Animationsprüfung 24.12.: Megafon-Löcher zu, loser Bogen neben der Nase (Bild 0) weg, in den gedrehten
        # Schildbildern 2–4 Stern wie im Stand.
        roh = _bilder("werbepause_gestank", None, 8, pixellab=True)
        b = bogen("dr_werbepause")
        st = b.get("idle", 0)
        bilder = [_lose_weg(_megafon_flicken(c, st)) for c in roh]
        bilder = [_stern_aus_stand(c, st) if i in (2, 3, 4) else c for i, c in enumerate(bilder)]
        return _ersetzen(b, "gestank_flucht", bilder, [0, 1, 1, 2, 3, 3, 4, 5, 6], 110)
    _einbauen("werbepause_gestank", "gestank_flucht", range(22), klaeren=True)


def nr_94039():
    """39 erzaehler drehbuch_zurueck: vorher 3 Posen Hocke->Stand. GIF: blättert in der Hocke im Drehbuch, klappt es zu,
    klemmt es unter den Arm und richtet sich auf (Bilder 2–29)."""
    if "erzaehler_drehbuch" in PIXELLAB:   # hebt das Drehbuch vom Boden auf (Ende von drehbuch_suchen), endet im Stand
        return _pixellab("erzaehler_drehbuch", "drehbuch_zurueck", None, 130)
    _einbauen("erzaehler_drehbuch", "drehbuch_zurueck", range(2, 30))


def _stabmaske(c):
    """Stakenpixel rechts vom Körper (Stakenfarben, die ein 6×6-Öffnen nicht überstehen)."""
    a = c[..., 3] > 0
    koerper = ndimage.binary_opening(a, np.ones((6, 6)))
    farbe = np.zeros(a.shape, bool)
    for f in STAB_FARBEN:
        farbe |= (c[..., :3] == f).all(-1)
    s = farbe & ~koerper
    s[:, :int(np.nonzero(koerper)[1].mean()) + 10] = False
    return s


def _stab_laenge(c):
    s = _stabmaske(c)
    ys, xs = np.nonzero(s)
    m = np.polyfit(ys, xs, 1)[0]
    return (ys.max() - ys.min()) * np.sqrt(1 + m * m)


def _stab_spitze(c, laenge, rand):
    """Animationsprüfung 24.12. (Fährmann staken 5–8): PixelLab schnitt die Stakenspitze an seinem rechten Rand
    (Spalte rand - 1) ab, darunter war die Stake dunkel, verbreitert und lückig. Die Stake ist gerade: oberhalb der
    oberen Hand wird sie entlang der Geraden durch alle Stakenpixel neu gezeichnet, mit festem Querschnitt wie in
    den ungeschnittenen Bildern (Umriss, zweimal Holz, Umriss) und bis zur Länge der Stake in den ungeschnittenen
    Bildern, oben zwei Pixel Umriss als Spitze. Vorher fällt die alte Stake dort weg (3 px links, 10 px rechts der Geraden;
    die alte Spitze lief nach rechts weg),
    danach lose Krümel bis 8 px neben der Geraden."""
    s = _stabmaske(c)
    if not s[:, rand - 1].any():
        return c
    ys, xs = np.nonzero(s)
    m, b0 = np.polyfit(ys, xs, 1)
    unten = int(ys.max())
    oben = int(round(unten - laenge / np.sqrt(1 + m * m)))
    a = c[..., 3] > 0
    koerper = ndimage.binary_opening(a, np.ones((6, 6)))
    h, w = s.shape
    hand = h
    for y in range(h):
        xm = int(round(m * y + b0))
        if koerper[y, max(0, xm - 2):xm + 3].any():
            hand = y
            break
    c = c.copy()
    for y in range(0, hand):
        xm = int(np.floor(m * y + b0))
        c[y, max(0, xm - 3):min(w, xm + 11)] = 0
    for y in range(max(0, oben), hand):
        xm = int(np.floor(m * y + b0))
        teil = zip((-1, 0, 1, 2), (STAB_UMRISS, STAB_HOLZ, STAB_HOLZ, STAB_UMRISS))
        if y <= oben + 1:
            teil = ((0, STAB_UMRISS), (1, STAB_UMRISS))
        for dx, f in teil:
            if 0 <= xm + dx < w:
                c[y, xm + dx, :3], c[y, xm + dx, 3] = f, 255
    lab, _ = ndimage.label(c[..., 3] > 0, np.ones((3, 3)))
    yy, xx = np.mgrid[:h, :w]
    for k, sl in enumerate(ndimage.find_objects(lab), 1):
        teil = lab[sl] == k
        if teil.sum() < 8 and (np.abs(xx[sl] - (m * yy[sl] + b0))[teil] < 8).all() and sl[0].stop <= hand:
            c[sl][teil] = 0
    return c

def nr_94040():
    """40 faehrmann staken: vorher 3 Posen, großer Weg. GIF: setzt die Stange schräg an, stemmt sich dagegen und
    richtet sich wieder auf (alle 30 Bilder). Der Kittel kam im GIF in der Bogenpalette braun statt orange heraus (der
    Stand hat nur sechs Farben): je eine Stufe heller wie im Stand, sonst sprang die Farbe am Anfang und Ende."""
    if "faehrmann_staken" in PIXELLAB:
        # Fable-Review 23.12. (R6-PR-105): der Skelett-Lauf hatte ab Bild 3 einen anderen Strich (braune Kontur,
        # kurzer Bart, flacher Hut). Neu per Weg C vom Stand zur main-Pose „stemmen“ (Zelle 34) und zurück; beide
        # Enden sind gemalte Bilder, der Strich bleibt wie im Stand, die Stange gerade.
        # Animationsprüfung 24.12. (B, Sebastian: Fassung aus 151 bleibt): Spitze in 5–8 rechts abgeschnitten.
        # Zelle 40 px breiter, Spitze bis zur Stakenlänge der ungeschnittenen Bilder 4 und 9 weitergezeichnet.
        roh = _bilder("faehrmann_staken", None, 8, pixellab=True)
        b = bogen("faehrmann")
        breiter(b, b.W + 2 * STAB_RAND)
        _umbrechen(b)
        roh = [np.pad(c, ((0, 0), (STAB_RAND, STAB_RAND), (0, 0))) for c in roh]
        rand = STAB_RAND + roh[0].shape[1] - 2 * STAB_RAND
        laenge = (_stab_laenge(roh[4]) + _stab_laenge(roh[9])) / 2
        bilder = [_stab_spitze(c, laenge, rand) for c in roh]
        return _ersetzen(b, "staken", bilder, list(range(9)) + [8] * 6 + list(range(9, 17)), 120)
    _einbauen("faehrmann_staken", "staken", range(30), farben=FAEHRMANN_FARBEN)


FAEHRMANN_FARBEN = {(184, 111, 80): (215, 118, 67), (116, 79, 63): (184, 111, 80), (110, 66, 48): (62, 39, 49)}


def nr_94041():
    """41 geist fliehen: vorher 3 Posen, der Wechsel in den Flug sprang. GIF: reißt die Arme hoch, dreht sich und fliegt
    mit langem Laken davon (Bilder 0–24; danach steht er im GIF wieder ruhig)."""
    if "geist_fliehen" in PIXELLAB:   # aus dem Stand: Arme hoch, zittert, dreht in den Flug (Ende = flucht 0)
        return _pixellab("geist_fliehen", "fliehen", None, 90)
    _einbauen("geist_fliehen", "fliehen", range(25))


def _gerd_lila(c):
    m = np.zeros(c.shape[:2], bool)
    for f in GERD_LILA:
        m |= (c[..., :3] == f).all(-1)
    return m & (c[..., 3] > 0)


def _gerd_ruecken(c, pal, xmax=80):
    """Animationsprüfung 24.12. (Gerd rad_drehen 3, 4): Farbreste am Rücken. Randpixel links der Mitte in Farben,
    die der Stand nicht hat, und abstehende Pixel fallen weg (bis zu sechs Schichten)."""
    c = c.copy()
    for _ in range(6):
        a = c[..., 3] > 0
        rand = a & ndimage.binary_dilation(~a)
        rgb = c[..., :3].astype(np.int32)
        code = (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]
        nachbarn = ndimage.convolve(a.astype(np.uint8), np.ones((3, 3), np.uint8), mode="constant") - a
        weg = rand & (~np.isin(code, pal) | (nachbarn <= 2))   # fremde Farbe oder abstehende Pixel
        weg[:, xmax:] = False
        if not weg.any():
            break
        c[weg] = 0
    return c


def _gerd_aermel_ende(c, y1=50, x0=100):
    m = _gerd_lila(c)
    m[y1:] = False
    m[:, :x0] = False
    ys, xs = np.nonzero(m)
    k = int(np.argmax(xs - 0.3 * ys))
    return int(ys[k]), int(xs[k])


def _gerd_hand_tausch(c, q, y1=50, x0=100):
    """Animationsprüfung 24.12. (Gerd rad_drehen 2): die Hand zerfiel zu einem dünnen Haken. Die Faust aus dem
    nächsten Bild sitzt am Ärmelende (vorderstes Lila oben rechts) des Bildes."""
    (y2, x2), (y3, x3) = _gerd_aermel_ende(c, y1, x0), _gerd_aermel_ende(q, y1, x0)
    c = c.copy()
    h, w = c.shape[:2]
    zone = np.zeros((h, w), bool)
    zone[:y1, x0:] = True
    alt = zone & (c[..., 3] > 0) & ~_gerd_lila(c)
    alt[:, :x2 - 1] = False
    alt[y2 + 3:] = False
    c[alt] = 0
    faust = zone & (q[..., 3] > 0) & ~_gerd_lila(q)
    faust[:, :x3 - 1] = False
    faust[y3 + 3:] = False
    for y, x in zip(*np.nonzero(faust)):
        yy, xx = y + y2 - y3, x + x2 - x3
        if 0 <= yy < h and 0 <= xx < w and c[yy, xx, 3] == 0:
            c[yy, xx] = q[y, x]
    return c


def nr_94042():
    """42 gerd_glueck rad_drehen: vorher 3 Posen, großer Armweg. GIF: greift das Rad über Kopf, reißt es mit einem
    Ausfallschritt herunter und stellt sich wieder hin (alle 30 Bilder)."""
    if "gerd_rad" in PIXELLAB:
        # Fable-Review 23.12. (R6-PR-109): las sich als Winken. Neu per Weg C (Stand → Stand): Faust packt den Griff
        # und reißt ihn herunter. PixelLab malte das Rad mit; die Quelle nimmt es heraus (Radfarben und deren
        # Umriss, Reste ohne Verbindung zur Figur) und hängt das Preisschild aus dem Stand an die Mikrofonhand.
        # Animationsprüfung 24.12. (B): Faust in Bild 2 aus Bild 3, Farbreste am Rücken weg.
        roh = _bilder("gerd_rad", None, 8, pixellab=True)
        b = bogen("gerd_glueck")
        st = b.get("idle", 0).astype(np.int32)
        a = st[..., 3] > 0
        pal = np.unique((st[..., 0][a] << 16) | (st[..., 1][a] << 8) | st[..., 2][a])
        roh[2] = _gerd_hand_tausch(roh[2], roh[3])
        bilder = [_gerd_ruecken(c, pal) for c in roh]
        return _ersetzen(b, "rad_drehen", bilder, [0, 1, 2, 3, 3, 4, 5, 6, 7, 8], 120)
    _einbauen("gerd_rad", "rad_drehen", range(30), magenta=False, klaeren=True)   # Gerds Sakko ist lila


def nr_94043():
    """43 gerd_glueck praesentieren: vorher 3 Posen. GIF: Schritt vor, offene Hand, Verbeugung, zurück (alle 30)."""
    if "gerd_praesentieren" in PIXELLAB:
        # Fable-Review 23.12. (R6-PR-109): breites Grinsen wie auf main fehlte. Weg C (Stand → Stand): offene Hand,
        # kleine Verbeugung, Zähne zeigen, Füße fest.
        return _pixellab("gerd_praesentieren", "praesentieren", [0, 1, 2, 3, 4, 4, 4, 5, 6, 7, 8], 130)
    _einbauen("gerd_praesentieren", "praesentieren", range(30), magenta=False, klaeren=True)


def nr_94142():
    """Zu 42 (24.12.2026, Sebastian: „ja lasse ihn ans rad gehen“): Gerd hatte keinen Gang; er geht jetzt vor
    rad_drehen ans Glücksrad und danach zurück ans Pult (welt_4.gd, _gerd_ans_rad). Weg B wie Paket P6: Winkel aus
    tools/lauf_rig/clips/casual_walk.json (Zyklus 19–52, Ausschlag 0,9) als 12 Skelette für den Stand, PixelLab
    animate_with_skeleton_v3 (Seitenansicht) zeichnet Gerd mit Mikrofon und Preisschild darin. Quelle
    pl4_gerd_walk.png: die zwölf Rohbilder (218 × 203, Stand mit 30 px Rand links und rechts) unverändert.
    Hier: Rand weg, Oberkörper auf den Stand ausgerichtet, Füße auf die Bodenzeile des Stands, Krümel weg."""
    b = bogen("gerd_glueck")
    stand = b.get("idle", 0)
    q = np.asarray(Image.open(ge.ZIEL / "pl4_gerd_walk.png").convert("RGBA"))
    w = q.shape[1] // 12
    sa = stand[..., 3] > 0
    zs = np.nonzero(sa.any(1))[0]
    boden = int(zs[-1])

    def mitte(m):   # waagrechte Mitte von Kopf und Sakko (90 Zeilen ab dem Scheitel)
        y0 = np.nonzero(m.any(1))[0][0]
        return np.nonzero(m[y0:y0 + 90].any(0))[0].mean()

    bilder = []
    for i in range(12):
        f = q[:, i * w:(i + 1) * w]
        fa = f[..., 3] > 0
        dy = boden - int(np.nonzero(fa.any(1))[0][-1])
        x0 = int(round(mitte(fa) - mitte(sa)))
        c = np.zeros_like(stand)
        teil = f[:, x0:x0 + b.W]
        for y in range(teil.shape[0]):
            if 0 <= y + dy < c.shape[0]:
                c[y + dy, :teil.shape[1]] = teil[y]
        bilder.append(krumen_weg(c, 4))
    if "walk" not in b.d["animationen"]:
        b.d["animationen"]["walk"] = {"von": 0, "bilder": 0, "ms": 70, "schleife": True}
    _ersetzen(b, "walk", bilder, ms=GERD_GANG_MS)
    b.anim("walk")["schleife"] = True


GERD_GANG_MS = 70   # 12 Bilder × 70 ms = 0,84 s je Doppelschritt; walk_speed in character_gerd_glueck.tscn passt dazu
