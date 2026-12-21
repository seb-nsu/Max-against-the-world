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
from stufe_c import bogen, anhaengen, umfaerben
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


def _pixellab(name, an, folge, ms, mindest=8, duenne_weg=False, klein=0, strichfarbe=None):
    fid = AUFTRAEGE[name][1]
    bilder = _bilder(name, None, mindest, pixellab=True)
    if strichfarbe:
        bilder = [_striche_weg(c, strichfarbe) for c in bilder]
    if duenne_weg:
        bilder = [_duenne_weg(c, klein) for c in bilder]
    _ersetzen(bogen(fid), an, bilder, folge, ms)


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


def nr_94034():
    """34 archimedes zirkel: vorher 4 Posen, das Bücken ruckte. GIF: bückt sich (0–9), setzt den Zirkel auf und zieht
    den Kreis (10–29); danach richtet er sich über dieselben Bilder rückwärts wieder auf."""
    if "archimedes_zirkel" in PIXELLAB:   # jedes 2. GIF-Bild, aufrichten über 6–0 rückwärts
        return _pixellab("archimedes_zirkel", "zirkel", list(range(14)) + list(range(6, -1, -1)), 140,
                         duenne_weg=True, strichfarbe=(90, 105, 136))
    _einbauen("archimedes_zirkel", "zirkel", range(30), list(range(30)) + list(range(12, -1, -1)))


def nr_94035():
    """35 beamter_2 stempeln: vorher 5 Posen mit großem Armweg. GIF: Stempel hoch, kräftig auf das Blatt, hochheben,
    draufpusten. Der Tisch aus dem GIF und die Pustewolke sind entfernt (gif4_quellen.py). Ab Bild 15 ist der Stempel
    wieder oben; der Abdruck auf dem (entfernten) Blatt bliebe sonst frei in der Luft stehen."""
    if "beamter_stempeln" in PIXELLAB:
        return _pixellab("beamter_stempeln", "stempeln", None, 140, duenne_weg=True, klein=80)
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


def nr_94037():
    """37 dr_werbepause handy_nehmen: vorher 3 Posen. GIF (gespiegelt): Schild unter den Arm, Handy aus der Tasche,
    draufschauen, überrascht zurück. Bilder 13–17 sind im GIF verwischt (zwei Posen übereinander) und fehlen. Am Ende
    hält er das Handy kurz und nimmt über die ersten Bilder rückwärts das Schild wieder hoch (gibt das Handy zurück)."""
    if "werbepause_handy" in PIXELLAB:   # Schild unter den Arm, Handy hoch; zurück über dieselben Bilder
        vor = list(range(8))
        return _pixellab("werbepause_handy", "handy_nehmen", vor + [7] * 5 + list(range(6, -1, -1)), 110)
    nummern = list(range(13)) + list(range(18, 30))
    vor = list(range(len(nummern)))
    _einbauen("werbepause_handy", "handy_nehmen", nummern, vor + [vor[-1]] * 5 + list(range(12, -1, -1)),
              klaeren=True)


def nr_94038():
    """38 dr_werbepause gestank_flucht: vorher 2 Posen. GIF (gespiegelt): hält sich die Nase, dreht sich weg und
    rennt los (Bilder 0–21); danach läuft er mit dem Renn-Gang nach rechts aus dem Bild (welt_4.gd)."""
    if "werbepause_gestank" in PIXELLAB:   # schnuppert, Kopf zurück, Schild an die Hüfte, läuft los (Beine gerade)
        return _pixellab("werbepause_gestank", "gestank_flucht", [0, 1, 2, 3, 3, 4, 4, 5, 6], 110)
    _einbauen("werbepause_gestank", "gestank_flucht", range(22), klaeren=True)


def nr_94039():
    """39 erzaehler drehbuch_zurueck: vorher 3 Posen Hocke->Stand. GIF: blättert in der Hocke im Drehbuch, klappt es zu,
    klemmt es unter den Arm und richtet sich auf (Bilder 2–29)."""
    if "erzaehler_drehbuch" in PIXELLAB:   # hebt das Drehbuch vom Boden auf (Ende von drehbuch_suchen), endet im Stand
        return _pixellab("erzaehler_drehbuch", "drehbuch_zurueck", None, 130)
    _einbauen("erzaehler_drehbuch", "drehbuch_zurueck", range(2, 30))


def nr_94040():
    """40 faehrmann staken: vorher 3 Posen, großer Weg. GIF: setzt die Stange schräg an, stemmt sich dagegen und
    richtet sich wieder auf (alle 30 Bilder). Der Kittel kam im GIF in der Bogenpalette braun statt orange heraus (der
    Stand hat nur sechs Farben): je eine Stufe heller wie im Stand, sonst sprang die Farbe am Anfang und Ende."""
    if "faehrmann_staken" in PIXELLAB:
        return _pixellab("faehrmann_staken", "staken", None, 140)
    _einbauen("faehrmann_staken", "staken", range(30), farben=FAEHRMANN_FARBEN)


FAEHRMANN_FARBEN = {(184, 111, 80): (215, 118, 67), (116, 79, 63): (184, 111, 80), (110, 66, 48): (62, 39, 49)}


def nr_94041():
    """41 geist fliehen: vorher 3 Posen, der Wechsel in den Flug sprang. GIF: reißt die Arme hoch, dreht sich und fliegt
    mit langem Laken davon (Bilder 0–24; danach steht er im GIF wieder ruhig)."""
    if "geist_fliehen" in PIXELLAB:   # aus dem Stand: Arme hoch, zittert, dreht in den Flug (Ende = flucht 0)
        return _pixellab("geist_fliehen", "fliehen", None, 90)
    _einbauen("geist_fliehen", "fliehen", range(25))


def nr_94042():
    """42 gerd_glueck rad_drehen: vorher 3 Posen, großer Armweg. GIF: greift das Rad über Kopf, reißt es mit einem
    Ausfallschritt herunter und stellt sich wieder hin (alle 30 Bilder)."""
    if "gerd_rad" in PIXELLAB:   # Füße bleiben stehen, Gesicht und Sakko wie im Stand
        return _pixellab("gerd_rad", "rad_drehen", None, 130)
    _einbauen("gerd_rad", "rad_drehen", range(30), magenta=False, klaeren=True)   # Gerds Sakko ist lila


def nr_94043():
    """43 gerd_glueck praesentieren: vorher 3 Posen. GIF: Schritt vor, offene Hand, Verbeugung, zurück (alle 30)."""
    if "gerd_praesentieren" in PIXELLAB:   # offene Hand und kleine Verbeugung, Füße fest
        return _pixellab("gerd_praesentieren", "praesentieren", [0, 1, 2, 3, 4, 5, 5, 5, 6, 7, 8, 9], 130)
    _einbauen("gerd_praesentieren", "praesentieren", range(30), magenta=False, klaeren=True)
