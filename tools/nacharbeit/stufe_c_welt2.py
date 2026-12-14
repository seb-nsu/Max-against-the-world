"""Stufe C, Welt 2: Pixelkorrekturen und Zwischenbilder der Welt-2-Figuren (offene Funde ab 13.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np
from PIL import Image

from scipy import ndimage

from stufe_c import bogen, farbe, umriss_schliessen, krumen_weg, schieben, anhaengen, quelle  # noqa: F401

RUHE = ("idle", "ruhe_gemalt", "talk")


def _atem_oben(c, schnitt, maske=None):
    """Atembild aus dem ruhenden Bild c: nur oberhalb der Zeile schnitt sinkt die Figur um einen Pixel, alles darunter
    (Sitz, Füße, Boden) bleibt stehen. Mit maske sinken nur deren Pixel (Hintergrundteile oben bleiben fest)."""
    n = c.copy()
    if maske is None:
        n[1:schnitt + 1] = c[0:schnitt]
        n[0] = 0
        return n
    m = maske.copy()
    m[schnitt:] = False
    # frei werdende Pixel mit dem nächsten Nicht-Figur-Pixel füllen
    _, (iy, ix) = ndimage.distance_transform_edt(m, return_indices=True)
    n[m] = c[iy[m], ix[m]]
    ys, xs = np.nonzero(m)
    n[ys + 1, xs] = c[ys, xs]
    return n


def _atem_fest(fid, schnitt, maske_fn=None, anims=RUHE):
    """In den Ruhe- und Sprechbildern ist jedes 'eingesunkene' Bild eine Verschiebung des ganzen Bilds um einen Pixel
    nach unten. Diese Bilder werden aus ihrem Ausgangsbild neu gebaut, nur der Oberkörper sinkt."""
    b = bogen(fid)
    for an in anims:
        if an not in b.d["animationen"]:
            continue
        n = b.anim(an)["bilder"]
        bs = [b.get(an, i) for i in range(n)]
        for j in range(n):
            for i in range(n):
                if i != j and np.array_equal(schieben(bs[i], 0, 1), bs[j]) and bs[i][..., 3].any():
                    m = maske_fn(bs[i]) if maske_fn else None
                    b.put(an, j, _atem_oben(bs[i], schnitt, m))
                    break


def nr_1054():
    """Beamter 1 (Stand, Ruhebild, Sprechen): Beim Atmen sanken Hocker und Sandalen mit. Jetzt sinkt nur der Oberkörper
    bis zum Schoß, Hocker und Füße stehen."""
    _atem_fest("beamter_1", 86)


def _philosoph_figur(c):
    """Philosoph ohne Fass: helle Figurfarben (Robe, Haut, Haar/Bart) samt ihrer Umrisspixel. Ein dunkler Umrisspixel
    zählt nur dann zur Figur, wenn er nicht an Fassholz grenzt (Öffnungsrand bleibt fest) oder an Haut (Zeigehand
    vor dem Fassrand)."""
    a = c[..., 3] > 0
    rgb = c[..., :3].astype(int)
    r, g, bl = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    hell = r + g + bl > 240
    blau = (bl > r + 10) & hell
    haut = (r > 200) & (g > 140) & (bl < 160)
    grau = (abs(r - g) < 25) & (abs(g - bl) < 25) & (r > 120)
    figur = (blau | haut | grau) & a
    holz = a & (r > g + 25) & (g > bl) & hell & ~haut
    dunkel = a & ~hell
    k = np.ones((3, 3), bool)
    an_figur = ndimage.binary_dilation(figur, k)
    an_holz = ndimage.binary_dilation(holz, k)
    an_haut = ndimage.binary_dilation(haut & a, k)
    m = figur | (dunkel & an_figur & (~an_holz | an_haut))
    m[:, :70] = False
    return m


def nr_1055():
    """Philosoph (Stand, Ruhebild, Sprechen): Das Fass samt langer Bodenlinie rückte beim Atmen einen Pixel nach unten.
    Jetzt bleibt das Fass stehen, nur der Philosoph darin atmet."""
    _atem_fest("philosoph", 95, _philosoph_figur)


def nr_1061():
    """Sobek an Land (Stand): Rücken, Schnauze und Klauen sanken gemeinsam. Jetzt sinkt nur die Rückenlinie mit Hut,
    Beine, Bauch und Schnauze liegen fest auf."""
    _atem_fest("sobek_land", 28)


def nr_1062():
    """Schreiber (Stand, Ruhebild, Sprechen): Sitzfläche, Fuß und Schurz hoben und senkten sich mit. Jetzt sinkt nur der
    Oberkörper, ab dem Oberschenkel bleibt alles stehen."""
    _atem_fest("schreiber", 108)


def nr_1063():
    """Hofkater (Stand): Unterkante und Schwanzring wanderten beim Atmen. Jetzt atmen nur Kopf und Brust."""
    _atem_fest("hofkater", 45)


def nr_1057():
    """Archimedes im Handtuch (Stand, Ruhebild, Reden, Sprechen): Auf der untersten Zeile lagen kurze dunkle Striche vor,
    zwischen und hinter den Füßen, ohne Verbindung zum Fußumriss. Sie sind weg."""
    b = bogen("archimedes_handtuch")
    for an in ("idle", "ruhe_gemalt", "reden_pose", "talk"):
        if an not in b.d["animationen"]:
            continue
        for i in range(b.anim(an)["bilder"]):
            c = b.get(an, i)
            lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
            for k in range(1, n + 1):
                ys, xs = np.nonzero(lab == k)
                if len(ys) < 12 and ys.min() >= b.H - 2:
                    c[lab == k] = 0
            b.put(an, i, c)


K8 = np.ones((3, 3), bool)


def _ist(c, f):
    return (c[..., :3] == f).all(-1) & (c[..., 3] > 0)


def _haut_wie_stand(c, mitte, licht, schatten, schatten_alt, umriss=(24, 20, 37), papier=None):
    """Gestenbilder mit dunklerer Hautpalette an den Stand angleichen: der mittlere Hautton wird zum Lichtton des Stands,
    braune Flächen, die überwiegend an Haut grenzen, werden zum Hautschatten des Stands (Holz bleibt braun). Mit papier
    werden Lichtton-Flecken, die überwiegend an Papier grenzen, zu Papier (sonst läge nach dem Angleichen ein
    Hautstreifen auf dem Blatt)."""
    c = c.copy()
    if papier is not None:
        for _ in range(2):
            frei = _ist(c, licht) & ~ndimage.binary_dilation(_ist(c, mitte))
            lab, n = ndimage.label(frei)
            for k in range(1, n + 1):
                m = lab == k
                rand = ndimage.binary_dilation(m, K8) & ~m
                pr = (_ist(c, papier) & rand).sum()
                if pr >= 3 and pr > 2 * (_ist(c, mitte) & rand).sum():
                    c[m, :3] = papier
    haut = _ist(c, mitte) | _ist(c, licht)
    lab, n = ndimage.label(_ist(c, schatten_alt), K8)
    for k in range(1, n + 1):
        m = lab == k
        rand = ndimage.binary_dilation(m, K8) & ~m
        h = (haut & rand).sum()
        if h >= max(1, 0.3 * rand.sum()) or h > 0.5 * (_ist(c, umriss) & rand).sum():
            c[m, :3] = schatten
    c[_ist(c, mitte), :3] = licht
    return c


BEAMTER_HAUT = dict(mitte=(228, 166, 114), licht=(232, 183, 150), schatten=(194, 133, 105), schatten_alt=(184, 111, 80),
                    papier=(234, 212, 170))


def nr_1028():
    """Beamter 1, Gähnen: Hocker und Füße rückten drei Pixel nach links und waren anders gezeichnet, die Haut war in allen
    Gestenbildern dunkler als im Stand. Jetzt steht das Gähnbild drei Pixel weiter rechts, Hocker und belasteter Fuß
    kommen pixelgleich aus Bild 0, die Haut hat in Gähnen, Eindösen und Reden die Farben des Stands."""
    b = bogen("beamter_1")
    for an in ("gaehnen", "eindoesen", "reden_pose"):
        for i in range(b.anim(an)["bilder"]):
            c = b.get(an, i)
            if _ist(c, BEAMTER_HAUT["mitte"]).sum() > 500:
                b.put(an, i, _haut_wie_stand(c, **BEAMTER_HAUT))
    a = b.get("gaehnen", 0)
    s = schieben(b.get("gaehnen", 1), 3, 0)
    braun = (184, 111, 80), (115, 62, 57)
    umriss = (24, 20, 37)

    def stuhl(c):
        br = _ist(c, braun[0]) | _ist(c, braun[1])
        anderes = (c[..., 3] > 0) & ~br & ~_ist(c, umriss)
        return br | (_ist(c, umriss) & ndimage.binary_dilation(br, K8) & ~ndimage.binary_dilation(anderes, K8))

    ys, ya = 95, 132
    st0, st1 = stuhl(a), stuhl(s)
    vorn1 = (s[..., 3] > 0) & ~st1
    unten = np.zeros(a.shape[:2], bool)
    unten[ys:] = True
    n = s.copy()
    m = unten & st0 & ~vorn1
    n[m] = a[m]
    m = unten & st1 & (a[..., 3] == 0) & ~st0
    n[m] = 0
    papier = _ist(s, (234, 212, 170))
    papier = papier | (ndimage.binary_dilation(papier, K8) & _ist(s, umriss))
    fuss = np.zeros_like(unten)
    fuss[ya:, 45:85] = True
    m = fuss & ~papier
    n[m] = a[m]
    b.put("gaehnen", 1, n)
    _beamter_reden(b)


def _versatz(c, ref, ys, xs, weite=6):
    """Verschiebung (dx, dy), bei der die Deckmaske von c im Kasten ys/xs am besten auf ref passt."""
    best = None
    t = ref[ys, xs, 3] > 0
    for dy in range(-3, 4):
        for dx in range(-weite, weite + 1):
            a = schieben(c, -dx, -dy)[ys, xs, 3] > 0
            q = (a ^ t).mean()
            if best is None or q < best[0]:
                best = (q, dx, dy)
    return best[1], best[2]


def _beamter_reden(b):
    """Beamter 1, Reden (Sebastian 13.12.): Das Auge war je Bild anders (dunkler Fleck ohne Lid, blaue Pupille), an
    Sandale und Riemen lagen braune Flecken, und in Bild 2 sprang die ganze Figur samt Hocker vier Pixel nach rechts.
    Jetzt steht Bild 2 wieder auf dem Hocker der anderen, Auge mit Lid und Sandalen kommen pixelgleich aus dem Stand."""
    s = b.get("idle", 0)
    papier = (234, 212, 170)
    for i in range(b.anim("reden_pose")["bilder"]):
        c = b.get("reden_pose", i)
        dx, _ = _versatz(c, s, slice(134, 149), slice(52, 86))
        if dx:
            c = schieben(c, -dx, 0)
        # Auge mit Lid und Schatten aus dem Stand, am Kopf ausgerichtet
        kx, ky = _versatz(c, s, slice(5, 30), slice(25, 72))
        for y in range(15, 23):
            for x in range(46, 55):
                if c[y + ky, x + kx, 3] and s[y, x, 3]:
                    c[y + ky, x + kx] = s[y, x]
        # Sandalen und Knöchel aus dem Stand, das Blatt in der Hand bleibt vorn
        blatt = ndimage.binary_dilation(_ist(c, papier) | _ist(s, papier), K8, iterations=1)
        kasten = np.zeros(c.shape[:2], bool)
        kasten[131:150, 53:70] = True
        kasten[137:150, 70:88] = True
        m = kasten & ~blatt
        c[m] = s[m]
        b.put("reden_pose", i, c)


def nr_1039():
    """Leonidas, Brüllen: Zwischen Kopf-Zurückwerfen und Handheben blitzte für 120 ms die Hüftstütze 0 auf. Die einzelne 0
    zwischen 1 und 3 ist aus der Folge genommen, der Stand am Schluss bleibt."""
    a = bogen("leonidas").anim("bruellen")
    f = a["folge"]
    for k in range(1, len(f) - 1):
        if f[k - 1] == 1 and f[k] == 0 and f[k + 1] == 3:
            a["folge"] = f[:k] + f[k + 1:]
            break
    _leonidas_pfeife()


def _leonidas_pfeife():
    """Leonidas, Brüllen (Sebastian 13.12.): Die Trillerpfeife sprang von der Kette direkt in den Mund. Zwei Zwischenbilder
    (Gemini, nur der rechte Arm): die Hand greift die Pfeife an der Brust, dann führt sie sie an die Lippen. Bild A hat
    Kopf und Körper aus Bild 4 (Mund zu, Pfeife an der Kette), Bild B Kopf und Körper aus Bild 3 (Pfeife im Mund).
    Statt der zweiten Brüllpose vor dem Handheben läuft jetzt 2 → A → A → B → 3."""
    b = bogen("leonidas")
    umriss = (24, 20, 37)

    def bau(basis, gem, kasten, weg):
        c = basis.copy()
        for y0, y1, x0, x1 in weg:
            c[y0:y1, x0:x1] = 0
        y0, y1, x0, x1 = kasten
        c[y0:y1, x0:x1] = gem[y0:y1, x0:x1]
        neu = np.zeros(c.shape[:2], bool)
        neu[y0:y1, x0:x1] = True
        al = c[..., 3] > 0
        rand = al & ~ndimage.binary_erosion(al) & neu
        c[rand, :3] = umriss
        return krumen_weg(c)

    a = bau(b.get("bruellen", 4), quelle("1039_leo_a"), (56, 118, 95, 170), [(20, 56, 136, 198), (56, 118, 95, 198)])
    p = bau(b.get("bruellen", 3), quelle("1039_leo_b"), (38, 118, 118, 170), [(0, 38, 132, 198), (38, 118, 118, 198)])
    ia, ib = anhaengen(b, "bruellen", [a, p])
    an = b.anim("bruellen")
    f = an["folge"]
    for k in range(1, len(f)):
        if f[k - 1] == 1 and f[k] == 3:
            an["folge"] = f[:k - 1] + [ia, ia, ib] + f[k:]
            break


def _beine_nach(c, ziel, y0, yf, teilung):
    """Beine in c unterhalb y0 so scheren, dass sie bei yf genau über den Füßen von ziel stehen; ab yf kommen die Füße
    pixelgleich aus ziel. teilung trennt hinteres (links) und vorderes Bein (rechts)."""
    n = c.copy()
    n[y0:] = 0

    def mitte(b, y, links):
        xs = np.nonzero(b[y, :, 3] > 0)[0]
        xs = xs[xs < teilung] if links else xs[xs >= teilung]
        return (xs.min() + xs.max()) / 2

    for links in (True, False):
        dx_ziel = mitte(ziel, yf, links) - mitte(c, yf, links)
        for y in range(y0, yf):
            t = (y - y0) / (yf - y0)
            dx = int(round(dx_ziel * (3 * t * t - 2 * t ** 3)))
            zeile = c[y].copy()
            if links:
                zeile[teilung:] = 0
            else:
                zeile[:teilung] = 0
            zeile = np.roll(zeile, dx, axis=0)
            m = zeile[:, 3] > 0
            n[y, m] = zeile[m]
    n[yf:] = ziel[yf:]
    return n


def _beine_scheren(c, ziel, y0, yf, teilung):
    """Beine in c unterhalb y0 seitlich scheren, ab yf (Knöchel) parallel verschieben, sodass die eigenen Füße von c
    dort stehen, wo die Füße in ziel stehen: hinterer Fuß an der Ferse (linke Kante), vorderer an der Spitze
    (rechte Kante), gemessen auf der untersten Zeile. Die Fußform bleibt die von c."""
    n = c.copy()
    n[y0:] = 0
    unten = max(np.nonzero(c[..., 3].any(1))[0])

    def kante(b, links):
        xs = np.nonzero(b[unten, :, 3] > 0)[0]
        xs = xs[xs < teilung] if links else xs[xs >= teilung]
        return xs.min() if links else xs.max()

    for links in (True, False):
        dx_ziel = kante(ziel, links) - kante(c, links)
        for y in range(y0, c.shape[0]):
            t = min(1.0, (y - y0) / (yf - y0))
            dx = int(round(dx_ziel * (3 * t * t - 2 * t ** 3)))
            zeile = c[y].copy()
            if links:
                zeile[teilung:] = 0
            else:
                zeile[:teilung] = 0
            zeile = np.roll(zeile, dx, axis=0)
            m = zeile[:, 3] > 0
            n[y, m] = zeile[m]
    return n


def nr_1026():
    """Archimedes, Grübeln und Kopfkratzen: In Bild 1 rückten die Füße zusammen (vorderer Fuß neun Pixel weiter links).
    Jetzt stehen die Füße an den Stellen aus Bild 0, die Beine darüber sind vom Saum bis zum Knöchel nachgeführt."""
    b = bogen("archimedes")
    for an in ("gruebeln", "kopf_kratzen"):
        # Sebastian 13.12.: Der Fuß aus 0 passte nicht an das gerade Bein (Ferse stand ab). Jetzt bleiben die
        # flachen Füße aus 1 und stehen an den Stellen der Füße aus 0 (Ferse hinten, Spitze vorn).
        b.put(an, 1, _beine_scheren(b.get(an, 1), b.get(an, 0), 148, 186, 58))


def _linie(c, p0, p1, f, breite=1):
    (y0, x0), (y1, x1) = p0, p1
    k = max(abs(y1 - y0), abs(x1 - x0))
    for i in range(k + 1):
        y = round(y0 + (y1 - y0) * i / k)
        x = round(x0 + (x1 - x0) * i / k)
        c[y, x:x + breite] = (*f, 255)


def nr_1025():
    """Archimedes, Kopfkratzen: In Bild 1 war der Zirkel verschwunden und kam beim Rückweg unvermittelt wieder. Jetzt hält
    die Hand hinter der Hüfte den Zirkel weiter: Gelenkkopf über der Faust, zwei dunkle Spitzen schräg nach unten."""
    b = bogen("archimedes")
    c = b.get("kopf_kratzen", 1)
    d = (24, 20, 37)
    holz = (115, 62, 57)
    # Gelenkkopf links an der Faust
    c[104:107, 19:22] = (*d, 255)
    c[105, 20] = (*holz, 255)
    # zwei Schenkel nach unten, leicht gespreizt
    n = c.copy()
    _linie(n, (107, 20), (122, 15), d)
    _linie(n, (107, 21), (123, 21), d)
    frei = c[..., 3] == 0
    c[frei] = n[frei]
    b.put("kopf_kratzen", 1, c)


def _kleinteile(c, y_ab, x_ab, groesse=40):
    lab, n = ndimage.label(c[..., 3] > 0, K8)
    m = np.zeros(c.shape[:2], bool)
    for k in range(1, n + 1):
        ys, xs = np.nonzero(lab == k)
        if len(ys) < groesse and ys.min() >= y_ab and xs.min() >= x_ab:
            m |= lab == k
    return m


def nr_1027():
    """Archimedes, Zirkel: Die mit dem Zirkel gezogene Bodenlinie aus Bild 2 zerfiel in Bild 3 zu abgerissenen Stücken
    rechts vom Fuß. Jetzt liegt in Bild 3 dieselbe Linie an derselben Stelle wie in Bild 2."""
    b = bogen("archimedes")
    zwei, drei = b.get("zirkel", 2), b.get("zirkel", 3)
    drei[_kleinteile(drei, 185, 85)] = 0
    m = _kleinteile(zwei, 185, 100) & (drei[..., 3] == 0)
    drei[m] = zwei[m]
    b.put("zirkel", 3, drei)
    _archimedes_zirkelhand(b)


def _archimedes_zirkelhand(b):
    """Archimedes, Zirkel (Sebastian 13.12.): Im Stand und in Bild 2 und 3 hält der vordere Arm den Zirkel, in Bild 1 hielt
    ihn plötzlich der hintere, der vordere lag am Rücken. Bild 1 ist oberhalb der Füße per Gemini neu gemalt: der vordere
    Arm hängt zum Zirkel, der hintere liegt hinter dem Rücken, nur die Hand schaut an der Hüfte hervor. Füße und Boden
    bleiben pixelgleich."""
    alt = b.get("zirkel", 1)
    c = quelle("1027_zirkel_1")
    c[170:] = alt[170:]
    al = c[..., 3] > 0
    rand = al & ~ndimage.binary_erosion(al)
    rand[170:] = False
    c[rand, :3] = (24, 20, 37)
    b.put("zirkel", 1, krumen_weg(c))


def nr_1033():
    """Fächerwedler, Bauch: In Bild 1 war der Federbusch ein kompaktes, fleckiges Oval, in 0 und 2 hat er einzelne
    Federn. Der Busch aus 2 sitzt jetzt, an der Deckung ausgerichtet, auch in 1."""
    b = bogen("faecherwedler")
    c1, c2 = b.get("bauch", 1), b.get("bauch", 2)
    feld = np.zeros(c1.shape[:2], bool)
    feld[30:95, 60:157] = True
    m1, m2 = (c1[..., 3] > 0) & feld, (c2[..., 3] > 0) & feld
    _, dx, dy = max(((np.roll(np.roll(m2, dy, 0), dx, 1) & m1).sum() / (np.roll(np.roll(m2, dy, 0), dx, 1) | m1).sum(), dx, dy)
                    for dy in range(-10, 11) for dx in range(-12, 13))
    s2, ms = schieben(c2, dx, dy), schieben(m2[..., None].astype(np.uint8), dx, dy)[..., 0] > 0
    n = c1.copy()
    n[m1] = 0
    n[ms] = s2[ms]
    b.put("bauch", 1, n)


def nr_1064():
    """Nebet, Abschmecken und Probieren: In Bild 1 stand außen am erhobenen Unterarm ein eckiger Hautrest der alten
    Hand über. Die Außenkante des Unterarms läuft jetzt von Zeile 51 bis 64 gerade durch, was rechts davon lag, ist weg."""
    b = bogen("nebet")
    umriss = (24, 20, 37, 255)
    for an in ("abschmecken", "probieren"):
        c = b.get(an, 1)
        rand = lambda y: max(x for x in range(90, 115) if c[y, x, 3] and tuple(c[y, x, :3]) == umriss[:3])
        x0, x1 = rand(51), rand(64)
        for y in range(52, 64):
            x = round(x0 + (x1 - x0) * (y - 51) / 13)
            c[y, x + 1:115] = 0
            c[y, x] = umriss
        b.put(an, 1, c)
    _nebet_rock(b)


def _nebet_rock(b, ab=89):
    """Sebastian 13.12.: Beim Abschmecken und Probieren war der Übergang unsauber. Ab dem Gürtel (Zeile 89) waren
    Rock und Schürze in 1 und 2 eine andere Zeichnung als im Stand (breiter, ohne Flecken). Ab Zeile 89 kommt jetzt
    alles aus Bild 0; beim Probieren bleibt die Hand an der Hüfte (Haut links der Schürze samt Umriss)."""
    for an in ("abschmecken", "probieren"):
        s = b.get(an, 0)
        for i in (1, 2):
            c = b.get(an, i)
            m = np.zeros(c.shape[:2], bool)
            m[ab:] = True
            if an == "probieren":
                r, g, bl = (c[..., k].astype(int) for k in range(3))
                haut = (r > 150) & (bl < 130) & (g < 160) & (g > 90)
                haut[:ab - 15] = False
                haut[:, 60:] = False
                m &= ~(ndimage.binary_dilation(haut, np.ones((3, 3), bool)) & (c[..., 3] > 0))
            c[m] = s[m]
            b.put(an, i, c)
    _nebet_kopf(b)


def _nebet_kopf(b, bis=40, rechts=90):
    """Sebastian 14.12.: In Bild 1 von Abschmecken und Probieren war das Gesicht eine Mischung (Auge halb zu,
    Trennlinie quer über den Kopf). Kopf bis zum Kinn (Zeile 40, links von x 90, also ohne Löffel) kommt jetzt
    pixelgleich aus Bild 0, am Kopftuch ausgerichtet; Bild 2 behält den Kopf mit geschlossenen Augen."""
    for an in ("abschmecken", "probieren"):
        s, c = b.get(an, 0), b.get(an, 1)
        _, dx, dy = max(((np.roll(np.roll(s[:bis, :rechts], dy, 0), dx, 1)[..., :3] == c[:bis, :rechts, :3]).all(-1).mean(),
                         dx, dy) for dy in range(-4, 5) for dx in range(-4, 5))
        ss = np.roll(np.roll(s, dy, 0), dx, 1)
        c[:bis, :rechts] = ss[:bis, :rechts]
        b.put(an, 1, c)


def nr_1044():
    """Ramses, Zepter tauschen: In 1–4 waren Gesichtsschatten, Augen und die Streifen des Kopftuchs dunkler und
    dicker als in 0 und im Stand. Kopf (bis Zeile 44) und Halskragen kommen jetzt pixelgleich aus Bild 0, an der
    Kopfdeckung ausgerichtet; Hände, Haken und Stab bleiben wie gezeichnet."""
    b = bogen("ramses")
    s = b.get("zepter_tauschen", 0)
    y = 44
    for i in range(1, 5):
        c = b.get("zepter_tauschen", i)
        m0, m1 = s[:y, :, 3] > 0, c[:y, :, 3] > 0
        _, dx, dy = max(((np.roll(np.roll(m0, dy, 0), dx, 1) & m1).sum() / (np.roll(np.roll(m0, dy, 0), dx, 1) | m1).sum(),
                         dx, dy) for dy in range(-6, 7) for dx in range(-8, 9))
        ss = schieben(s, dx, dy)
        n = c.copy()
        kopf = np.zeros(c.shape[:2], bool)
        kopf[:y + dy, :92] = True
        n[kopf] = 0
        m = kopf & (ss[..., 3] > 0)
        n[m] = ss[m]
        m = kopf & (c[..., 3] > 0) & (ss[..., 3] == 0)
        n[m] = c[m]
        kragen = np.zeros_like(kopf)
        kragen[y + dy:62 + dy, 30:79] = True
        m = kragen & (ss[..., 3] > 0) & (c[..., 3] > 0)
        n[m] = ss[m]
        b.put("zepter_tauschen", i, n)


def _drehen(teil, winkel, px, py, s=8):
    """Pixelgrafik um (px, py) drehen: 8-fach vergrößert drehen, je Zelle die Mitte abtasten (keine Mischfarben)."""
    h, w = teil.shape[:2]
    gross = Image.fromarray(teil).resize((w * s, h * s), Image.NEAREST)
    gross = np.asarray(gross.rotate(-winkel, resample=Image.NEAREST, center=(px * s + s // 2, py * s + s // 2)))
    mitte = gross[s // 2::s, s // 2::s]
    return mitte[:h, :w].copy()


def nr_1024():
    """Ägypter, Fußtippen: In 2 war der freie Fuß schon wieder ganz zurückgezogen, das Tippen zielte auf nichts.
    Bild 2 ist jetzt Bild 1 mit gestrecktem Fuß: der gezeichnete Fuß aus 1 (ab Zeile 165) um 45° ums Sprunggelenk
    gedreht, Ferse oben, Zehen auf dem Boden. Innenlinien der Drehung durch Hautfarbe ersetzt, Umriss neu darum."""
    b = bogen("aegypter")
    c1 = b.get("fuss_tippen", 1)
    oben, umriss, haut = 165, (24, 20, 37, 255), (215, 118, 67, 255)
    fuss = np.zeros(c1.shape[:2], bool)
    fuss[oben:, 54:] = c1[oben:, 54:, 3] > 0
    teil = c1.copy()
    teil[~fuss] = 0
    r = _drehen(teil, 45, 59, 167)
    n = c1.copy()
    n[fuss] = 0
    m = (r[..., 3] > 0) & (n[..., 3] == 0)
    n[m] = r[m]
    bereich = np.zeros(fuss.shape, bool)
    bereich[oben - 2:191, 53:] = True
    a = n[..., 3] > 0
    dunkel = a & (n[..., :3].astype(int).sum(-1) < 150)
    _, idx = ndimage.distance_transform_edt(~(a & ~dunkel), return_indices=True)
    x = bereich & dunkel
    n[x] = n[idx[0][x], idx[1][x]]
    a = n[..., 3] > 0
    zu = ndimage.binary_closing(a & bereich, np.ones((2, 2), bool)) & bereich & ~a
    n[zu] = haut
    a = n[..., 3] > 0
    rand = ndimage.binary_dilation(a & bereich, np.ones((3, 3), bool)) & ~a & bereich
    n[rand] = umriss
    # Sprunggelenk (Zeilen 158–179) glätten: Kerbe hinten und Absatz vorn, wo Wade und gedrehter Fuß aneinanderstoßen.
    band = np.zeros(fuss.shape, bool)
    band[158:180, 50:] = True
    a = n[..., 3] > 0
    form = ndimage.binary_opening(ndimage.binary_closing(a, np.ones((5, 5), bool)) | a, np.ones((3, 3), bool))
    dunkel = a & (n[..., :3].astype(int).sum(-1) < 150)
    _, idx = ndimage.distance_transform_edt(~(a & ~dunkel), return_indices=True)
    dazu, weg = band & form & ~a, band & a & ~form
    n[weg] = 0
    x = band & dunkel
    n[x] = n[idx[0][x], idx[1][x]]
    n[dazu] = n[idx[0][dazu], idx[1][dazu]]
    n[dazu, 3] = 255
    a = n[..., 3] > 0
    n[band & a & ndimage.binary_dilation(~a, np.ones((3, 3), bool))] = umriss
    # Sebastian 14.12.: Zehenspitze runder. Die senkrechte Kante (x 74, Zeilen 184–187) verliert ihre Ecken,
    # die Unterkante läuft schräg aus; zwei hellbraune Pixel an der Ferse werden Hautschatten.
    for y, x in ((184, 74), (187, 74), (188, 73), (189, 72)):
        n[y, x] = 0
    for y, x in ((187, 73), (188, 72)):
        n[y, x] = umriss
    hell = (n[..., :3] == (184, 111, 80)).all(-1)
    hell[:165] = False
    n[hell, :3] = (190, 74, 47)
    b.put("fuss_tippen", 2, n)
    # Sebastian 14.12. 9:22: Der gedrehte Fuß sieht weiter nicht wie sein Fuß aus (zu klobig, Spitze abgehackt).
    # Bis das Zwischenbild neu gezeichnet ist (Gemini, Fuß aus dem Stand als Vorlage), tippt er mit dem ganzen
    # Fuß: gehoben (1) und flach aufgesetzt wie im Stand (0), nur gezeichnete Bilder. Bild 2 bleibt im Bogen.
    b.anim("fuss_tippen")["folge"] = [0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0]


def nr_1047():
    """Schreiber, Schreiben: Bild 1 stand 2,40 s still, ohne Strich. Neues Bild 2 = Bild 1 mit dem Schreibrohr um
    2 px nach rechts und 1 px nach unten (es läuft hinter die Fingerknöchel). Im langen Halt wechseln 1 und 2 alle
    zwei bis drei Takte, das liest sich als kurze Striche. Sebastian 13.12.: Der Stift sprang vom Ohr in die Hand.
    Neues Zwischenbild 3 (Gemini, Hand holt den Stift hinter dem Ohr hervor) vor und nach dem Schreiben."""
    b = bogen("schreiber")
    c = b.get("schreiben", 1)
    n = c.copy()
    stift = np.zeros(c.shape[:2], bool)
    for y in range(97, 107):
        for x in range(74, 90):
            if c[y, x, 3] and int(c[y, x, :3].astype(int).sum()) < 200:
                stift[y, x] = True
    n[stift] = 0
    for y, x in zip(*np.nonzero(stift)):
        if n[y + 1, x + 2, 3] == 0:
            n[y + 1, x + 2] = c[y, x]
    ohr = quelle("1047_schreiber_ohr")
    i, o = anhaengen(b, "schreiben", [n, ohr])
    an = b.anim("schreiben")
    halt = [1, 1, 1, i, i, 1, 1, i, i, i, 1, 1, i, i, 1, 1, 1, i]
    an["folge"] = [0, 0, o, o] + halt + [o, o, 0, 0]
    # Stift kauen bekommt dieses Zwischenbild nicht: dort führt die andere Hand den Stift zum Mund
    # (Sebastian 14.12.). Dafür braucht es ein eigenes Zwischenbild mit dieser Hand.


def nr_1042():
    """Philosoph, Schimpfen: Die Zwischenbilder 1 und 3 waren verwaschen (Haar, Bart, untere Hand in groben
    Flecken). Kopf (Zeilen 8–63) und untere Hand (Zeilen 64–99) kommen jetzt aus dem Nachbar-Schlüsselbild
    (1 aus 2, 3 aus 4, beide liegen deckungsgleich); die Zeigearme bleiben wie gezeichnet (x ab 124).
    Der ausgestreckte Zeigearm in 3 steht einen Takt länger, 4 dafür einen kürzer."""
    b = bogen("philosoph")
    for z, q in ((1, 2), (3, 4)):
        c, s = b.get("schimpfen", z), b.get("schimpfen", q)
        c[8:64, 82:124] = s[8:64, 82:124]
        c[64:100, 60:124] = s[64:100, 60:124]
        b.put("schimpfen", z, c)
    an = b.anim("schimpfen")
    f = an["folge"]
    k = f.index(3)
    if f[k + 1] == 4:
        an["folge"] = f[:k] + [3] + f[k:k + 1] + f[k + 1:]
        an["folge"].remove(4)


def nr_1017():
    """Tourist, Hut fächeln: Der Hut stand 2,16 s still vor dem Gesicht, das las sich als Hutabnehmen. Zwei neue
    Bilder kippen Hut und Unterarm um das Handgelenk (Zeile 68) nach außen und innen: geschert, oben ±3 px, unten 0,
    damit keine Drehkanten entstehen. Im langen Halt wechseln Mitte, außen, Mitte, innen. Sebastian 13.12.: Das
    Buch sprang von der hinteren in die vordere Hand. Neues Zwischenbild (Gemini, ab Zeile 30 eingesetzt): beide
    Hände halten das Buch vor dem Bauch, der Hut sitzt noch; auch vor und nach dem Stirnwischen."""
    b = bogen("tourist")
    c = b.get("hut_faecheln", 1)
    unten = 68
    hut = np.zeros(c.shape[:2], bool)
    for y in range(unten):
        luecke = False
        for x in range(56, c.shape[1]):
            if not c[y, x, 3]:
                luecke = True
            elif luecke and x >= 68:
                hut[y, x] = True
    neu = []
    for weite in (3, -3):
        n = c.copy()
        n[hut] = 0
        for y, x in zip(*np.nonzero(hut)):
            dx = int(round(weite * (unten - y) / unten))
            if n[y, x + dx, 3] == 0:
                n[y, x + dx] = c[y, x]
        neu.append(n)
    wechsel = quelle("1017_tourist_wechsel")
    a, i, w = anhaengen(b, "hut_faecheln", neu + [wechsel])
    an = b.anim("hut_faecheln")
    halt = [1, 1, a, a, 1, 1, i, i, 1, 1, a, a, 1, 1, i, i, 1, 1]
    an["folge"] = [0, w, w] + halt + [w, w, 0, 0]
    # Stirn wischen: gleiche Übergabe des Buchs in die vordere Hand.
    (w,) = anhaengen(b, "stirn_wischen", [wechsel])
    an = b.anim("stirn_wischen")
    f = an["folge"]
    k, e = f.index(1), len(f) - 1 - f[::-1].index(1)
    an["folge"] = f[:k - 2] + [w, w] + f[k:e + 1] + [w] + f[e + 2:]


def nr_1037():
    """Hofkater, Abziehen: Die Geste endete auf dem gehenden Bild 3, danach saß der Kater ohne Übergang wieder
    (im Spiel folgt erst nach der nächsten Zeile der Gang). Am Ende jetzt über 2 und 1 zurück zum Sitzen (0)."""
    b = bogen("hofkater")
    an = b.anim("abziehen")
    f = an["folge"]
    while f and f[-1] == 3:
        f.pop()
    an["folge"] = f + [3, 3, 3, 2, 2, 1, 1, 0, 0]


def nr_1038():
    """Hofkater, Reden: Beim Heben der Schnauze sprang der um die Pfoten gelegte Schwanz in einem Takt zu einem
    großen Haken hinter dem Rücken und zurück. In 2 und 3 liegt der Schwanz jetzt wie in 0 und 1 um die Pfoten:
    Haken links vom Körper entfernt, Pfoten und Schwanzring ab Zeile 62 aus Bild 1 (an den Pfoten ausgerichtet)."""
    b = bogen("hofkater")
    f1 = b.get("talk", 1)
    unten = 62
    for i in (2, 3):
        c = b.get("talk", i)
        a = c[..., 3] > 0
        koerper = ndimage.binary_opening(a, np.ones((4, 4), bool))
        lab, n = ndimage.label(koerper)
        k = int(np.argmax(ndimage.sum(koerper, lab, range(1, n + 1)))) + 1
        koerper = ndimage.binary_dilation(lab == k, np.ones((3, 3), bool)) & a
        haken = a & ~koerper
        haken[:30] = False
        c[haken] = 0
        m1 = f1[unten:, :, 3] > 0
        mc = c[unten:, :, 3] > 0
        _, dx = max(((np.roll(m1, dx, 1) & mc).sum() / (np.roll(m1, dx, 1) | mc).sum(), dx) for dx in range(-6, 10))
        s = np.roll(f1, dx, 1)
        c[unten:] = np.where(s[unten:, :, 3:] > 0, s[unten:], 0)
        b.put("talk", i, c)


def nr_1030():
    """Brian, Schild richten: Das Schild hing in 1 schon gerade, Richten und Festhalten sahen gleich aus. Neues
    Bild vor 1: Schild mit beiden Händen schief (linke Seite 3 px höher), Spalten senkrecht geschert, der linke
    Unterarm biegt sich mit; frei gewordene dunkle Kanten unter dem Schild werden Hemdfarbe."""
    b = bogen("brian")
    c = b.get("schild_richten", 1)
    o = c.copy()
    hemd = c[92, 60].copy()
    y0, y1 = 63, 92
    for x in range(44, 85):
        k = int(round(-3 * (84 - x) / 28)) if x >= 56 else int(round(-3 * (x - 44) / 12))
        if k == 0:
            continue
        o[y0:y1 + k, x] = c[y0 - k:y1, x]
        for y in range(y1 + k, y1):
            if o[y, x, 3] and int(o[y, x, :3].sum()) < 400:
                o[y, x] = hemd
    (s,) = anhaengen(b, "schild_richten", [o])
    an = b.anim("schild_richten")
    an["folge"] = [0, 0, 0, s, s, s, s, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0]


def nr_1043():
    """Ramses, Zepter wiegen: Haken und Geißel standen 2,16 s gleich hoch, das Wiegen war nicht zu sehen. Neues
    Bild: der Haken (von der verdeckten hinteren Hand gehalten) sinkt 3 px, die Geißel in der vorderen Hand bleibt.
    Im Halt wechseln oben und unten, so geht das Gewicht hin und her."""
    b = bogen("ramses")
    c = b.get("zepter_wiegen", 1)
    m = np.zeros(c.shape[:2], bool)
    m[46:66, 79:96] = True
    m[66:75, 79:87] = True
    m &= c[..., 3] > 0
    lab, _ = ndimage.label(m, np.ones((3, 3)))
    haken = lab == lab[49, 86]
    o = c.copy()
    o[haken] = 0
    for y, x in zip(*np.nonzero(haken)):
        if o[y + 3, x, 3] == 0:
            o[y + 3, x] = c[y, x]
    (u,) = anhaengen(b, "zepter_wiegen", [o])
    an = b.anim("zepter_wiegen")
    an["folge"] = [0, 0, 0, 1, 1, 1, 1, u, u, u, u, 1, 1, 1, 1, u, u, u, u, 1, 1, 0, 0, 0, 0]


def _griffel_kippen(c, y0, y1, x0, x1, ende, hand):
    """Tiro: Griffel (dunkle Linie über dem Hemd, Zeilen y0..y1) neu ziehen, vom Handpunkt bis zum neuen oberen
    Ende, je Zeile 3 px breit wie gezeichnet. Frei gewordene Pixel werden Hemdfarbe."""
    hemd = np.array([234, 212, 170, 255], c.dtype)
    n = c.copy()
    for y in range(y0, y1):
        for x in range(x0, x1):
            if c[y, x, 3] and int(c[y, x, :3].astype(int).sum()) < 120:
                n[y, x] = hemd
    (ex, ey), (hx, hy) = ende, hand
    for y in range(ey, hy):
        xm = int(round(ex + (hx - ex) * (y - ey) / (hy - ey)))
        n[y, xm - 1:xm + 2] = c[y1 - 1, x0:x1][c[y1 - 1, x0:x1, :3].astype(int).sum(1) < 120][0]
    return n


def nr_1051():
    """Tiro, Kritzeln: Bild 1 stand 1,92 s still, ohne Strich. Neues Bild mit gekipptem Griffel (oberes Ende 2 px
    weiter rechts und 1 px höher, an der Hand fest), im Halt im Wechsel mit 1: das liest sich als Kritzeln. Dieselbe Variante
    bekommt Schreiben in seinem langen Halt von Bild 1."""
    b = bogen("tiro")
    k = _griffel_kippen(b.get("kritzeln", 1), 54, 60, 68, 79, (72, 54), (75, 60))
    (v,) = anhaengen(b, "kritzeln", [k])
    an = b.anim("kritzeln")
    an["folge"] = [0, 0, 0, 1, 1, v, v, 1, 1, v, 1, 1, v, v, 1, 1, v, 1, 1, 0, 0, 0, 0]
    s = _griffel_kippen(b.get("schreiben", 1), 51, 56, 70, 80, (74, 51), (77, 56))
    (v,) = anhaengen(b, "schreiben", [s])
    an = b.anim("schreiben")
    f = an["folge"]
    k = f.index(1)
    e = f.index(2)
    an["folge"] = f[:k] + [1, 1, v, v, 1, 1, v, 1, 1, v, v, 1][: e - k] + f[e:]


_NEBET_SCHUERZE = (254, 174, 52)
_NEBET_FLECK = (215, 118, 67)


def _schuerze_zeile(z, y):
    """Nebet: linke und rechte Kante der Schürze in Zeile y (längster Lauf aus Schürzen- und Fleckfarbe)."""
    m = (z[y, :, :3] == _NEBET_SCHUERZE).all(-1) | (z[y, :, :3] == _NEBET_FLECK).all(-1)
    best, x = (0, 0), 55
    while x < 100:
        if m[x]:
            e = x
            while e < 100 and m[e]:
                e += 1
            if e - x > best[1] - best[0]:
                best = (x, e)
            x = e
        else:
            x += 1
    return best[0], best[1] - 1


def _schuerze_hoehe(z):
    m = (z[..., :3] == _NEBET_SCHUERZE).all(-1) | (z[..., :3] == _NEBET_FLECK).all(-1)
    ys = np.nonzero(m[:, 60:100].any(1))[0]
    ys = ys[ys >= 100]
    return ys.min(), ys.max()


def nr_1041():
    """Nebet, Teig kneten: Der am Gürtel hängende Löffel war nur in 1 und 4 zu sehen, in 2 und 3 fehlte er. Er
    kommt aus 1 in 2 und 3 (Schürzenkante liegt in allen Bildern auf derselben Spalte). Die Schürzenflecken aus
    dem Stand fehlten ab dem ersten Knetbild: sie werden zeilenweise auf die Schürze von 1 bis 4 übertragen
    (Kanten je Zeile, nur auf die glatte Schürzenfarbe, Falten bleiben)."""
    b = bogen("nebet")
    s = b.get("teig_kneten", 0)
    eins = b.get("teig_kneten", 1)
    weiss = np.array([255, 255, 255])
    fleck = (s[..., :3] == _NEBET_FLECK).all(-1)
    fleck[:100] = False
    a0, a1 = _schuerze_hoehe(s)
    for k in (1, 2, 3, 4):
        z = b.get("teig_kneten", k).copy()
        if k in (2, 3):
            for y in range(88, 125):
                links = _schuerze_zeile(eins, y)[0] - 1
                for x in range(58, links):
                    p = eins[y, x]
                    if p[3] and not (p[:3] == weiss).all():
                        z[y, x] = p
        c0, c1 = _schuerze_hoehe(z)
        for y, x in zip(*np.nonzero(fleck)):
            l, r = _schuerze_zeile(s, y)
            yy = int(round(c0 + (y - a0) * (c1 - c0) / (a1 - a0)))
            ll, rr = _schuerze_zeile(z, yy)
            xx = int(round(ll + (x - l) * (rr - ll) / max(1, r - l)))
            if (z[yy, xx, :3] == _NEBET_SCHUERZE).all():
                z[yy, xx, :3] = _NEBET_FLECK
        b.put("teig_kneten", k, z)


def nr_1040():
    """Nebet, Rühren: Der Löffel ging nur zwischen zwei Stellungen hin und her. Neue dritte Stellung am hinteren
    Rand des Topfs: der Löffel aus 0 unter der Hand (ab Zeile 86) auf drei Viertel verkürzt, er zeigt vom
    Betrachter weg. Folge läuft im Kreis 0 → 1 → hinten → 0."""
    b = bogen("nebet")
    c = b.get("ruehren", 0)
    n = c.copy()
    y0, y1, x0, x1 = 86, 108, 115, 140
    n[y0:y1, x0:x1] = 0
    for y in range(y0, y1):
        q = y0 + int(round((y - y0) / 0.75))
        if q < y1:
            n[y, x0:x1] = c[q, x0:x1]
    (h,) = anhaengen(b, "ruehren", [n])
    b.anim("ruehren")["folge"] = [0, 0, 0, 1, 1, 1, h, h]


def nr_1053():
    """Zeremonienmeister, Ankündigen: In 2 sprang der Stab auf die andere Körperseite bis zum Boden, und die
    Rolle war schon offen. Bild 2 ist jetzt die Haltung aus reden_pose 2 (Stab bleibt rechts erhoben, Rolle
    offen), am Gewand auf den Stand ausgerichtet (+2 px). So schließen 1 und 3 ohne Seitenwechsel an."""
    b = bogen("zeremonienmeister")
    b.put("ankuendigen", 2, schieben(b.get("reden_pose", 2), 2, 0))


def nr_1049():
    """Straßenmusiker, Lyra: In der Spielhaltung lag die Hand 1,7 s still vor den Saiten. Neues Bild: die Faust
    (Hautfläche über Zeile 63 samt Umriss, ohne Lyra-Holz) 2 px weiter über die Saiten gezogen. Im Halt von 1
    kurz eingeschoben, das liest sich als Zupfen. Sebastian 14.12.: In 1 und 2 fehlten die Augen. 1 bekommt das
    geschlossene Auge aus dem Stand (Zeilen 21–22, 1 px weiter rechts wie Braue und Nase), in 2 (Kopf im
    Nacken) wird der 2-px-Rest zu einem geschlossenen Lid von 4 px verlängert."""
    b = bogen("strassenmusiker")
    dunkel, umriss = (62, 39, 49, 255), (24, 20, 37, 255)
    c = b.get("lyra", 1).copy()
    c[21, 51] = dunkel
    c[22, 49:52] = umriss
    b.put("lyra", 1, c)
    zwei = b.get("lyra", 2).copy()
    zwei[19, 37:41] = umriss
    zwei[18, 36] = dunkel
    b.put("lyra", 2, zwei)
    haut = np.array([232, 183, 150])
    holz = np.array([184, 111, 80])
    box = np.zeros(c.shape[:2], bool)
    box[53:63, 58:72] = True
    lab, _ = ndimage.label((c[..., :3] == haut).all(-1) & box)
    faust = lab == lab[60, 64]
    m = ndimage.binary_dilation(faust, np.ones((3, 3))) & box & (c[..., 3] > 0) & ~(c[..., :3] == holz).all(-1)
    n = c.copy()
    n[m] = 0
    for y, x in zip(*np.nonzero(m)):
        n[y, x + 2] = c[y, x]
    (z,) = anhaengen(b, "lyra", [n])
    an = b.anim("lyra")
    f = an["folge"]
    k = f.index(1)
    e = len(f) - 1 - f[::-1].index(1)
    an["folge"] = f[:k] + [1, 1, 1, z, z, 1, 1, 1, z, 1, 1, z, z, 1][: e - k + 1] + f[e + 1:]


_FEDER = [(228, 166, 114), (62, 39, 49), (184, 111, 80), (194, 133, 105), (115, 62, 57), (104, 56, 108), (24, 20, 37)]


def _federbusch(z):
    """Fächerwedler: Federbusch-Maske (Federfarben links vom blauen Kopftuch, Zeilen 35–84)."""
    m = np.zeros(z.shape[:2], bool)
    for y in range(35, 85):
        row = z[y]
        blau = [x for x in range(110, 190) if row[x, 3] and row[x, 2] > 150 and row[x, 0] < 120]
        r = min(blau) if blau else 190
        for x in range(105, r):
            if row[x, 3] and tuple(int(v) for v in row[x, :3]) in _FEDER:
                m[y, x] = True
    return m


def nr_1032():
    """Fächerwedler, Arm ausschütteln: Der Federbusch war in 1 und 4 ein verschmierter Klumpen. Innerhalb des
    Umrisses von 1 und 4 kommen die Federn jetzt aus dem Nachbarbild mit klaren Federn (1 aus 0, um −2/+1 px
    versetzt; 4 aus 3, um 0/−1 px, per Flächendeckung gesucht). Übrige Schmierfarbe wird Federdunkel."""
    b = bogen("faecherwedler")
    for k, q, dx, dy in ((1, 0, -2, 1), (4, 3, 0, -1)):
        z = b.get("arm_ausschuetteln", k).copy()
        mq = np.roll(np.roll(_federbusch(b.get("arm_ausschuetteln", q)), dy, 0), dx, 1)
        qz = np.roll(np.roll(b.get("arm_ausschuetteln", q), dy, 0), dx, 1)
        mk = _federbusch(z)
        beide = mk & mq
        z[beide] = qz[beide]
        rest = mk & ~mq & (z[..., :3] == (115, 62, 57)).all(-1)
        z[rest, :3] = (62, 39, 49)
        b.put("arm_ausschuetteln", k, z)
    # Sebastian 14.12.: „3 Hände in Bild 4“. Neben der Hand am Stab hing unter dem Kinn noch ein Hautstreifen
    # vor dem Stab (Rest der Hand an der Schulter aus 3), und oben am Schurz lagen braune Flecken einer Hand.
    # Streifen weg (Zeilen 107–121 rechts der Brustkante, Kopftuch bleibt), Stab dort neu durchgezogen,
    # Halsunterkante bekommt Umriss, Schurz Zeilen 139–164 aus Bild 0.
    z = b.get("arm_ausschuetteln", 4).copy()
    s0 = b.get("arm_ausschuetteln", 0)
    o = z.copy()
    for y in range(107, 122):
        for x in range(166, 175):
            if z[y, x, 3] and not (z[y, x, 2] > 150 and z[y, x, 0] < 120):
                o[y, x] = 0
    for y in range(107, 124):
        xc = 172 - 0.45 * (124 - y)
        for x in range(int(xc) - 1, int(xc) + 2):
            if not o[y, x, 3] or x >= 166:
                o[y, x] = z[124, 172] if abs(x - xc) < 0.8 else z[124, 171]
    for x in range(166, 176):
        for y in range(100, 110):
            if o[y, x, 3] and not o[y + 1, x, 3] and not (o[y, x, 2] > 150 and o[y, x, 0] < 120):
                o[y, x, :3] = (62, 39, 49)
    for y in range(139, 165):
        for x in range(146, 169):
            if o[y, x, 3] and s0[y, x, 3]:
                o[y, x] = s0[y, x]
    b.put("arm_ausschuetteln", 4, o)
    # Sebastian 14.12. 9:22: Bild 2 hatte drei Arme: hängender Arm, vorderer Arm mit Hand am Stab in Hüfthöhe und
    # dazu noch die Faust aus dem Stand an der Brust (Zeilen 119–128, x 164–176). Die Faust ist weg: Brust bis
    # zur Vorderkante x 172 Haut, Umriss dort, Stab (Schräge 0,58 px je Zeile) neu durchgezogen.
    z = b.get("arm_ausschuetteln", 2)
    o = z.copy()
    haut, dunkel, stab = (228, 166, 114, 255), (62, 39, 49, 255), (184, 111, 80, 255)
    for y in range(119, 129):
        for x in range(164, 181):
            o[y, x] = haut if x < 172 else (dunkel if x == 172 else (0, 0, 0, 0))
        xc = int(round(167 + 0.58 * (y - 119)))
        o[y, xc - 1], o[y, xc], o[y, xc + 1] = dunkel, stab, dunkel
    b.put("arm_ausschuetteln", 2, o)


def nr_1045():
    """Schildkröte (Funde 1045/1046): Der Stand hatte einen fein gekritzelten Panzer, alle Gesten und der Gang
    einen glatten; beim Wechsel sprang die Zeichnung. Der glatte Panzer aus laufen 0 (Zeilen 0–26, links von
    Spalte 40, Hals und Beine bleiben) sitzt jetzt auch auf idle 0–3, talk 0–3 und kopf_einziehen 0
    (Deckung je Bild gesucht, alle 0/0)."""
    b = bogen("schildkroete")
    lauf = b.get("laufen", 0)

    def panzer(z):
        a = z[..., 3] > 0
        r = np.zeros_like(a)
        r[:27, :40] = a[:27, :40]
        return r

    ml = panzer(lauf)
    ziele = [("idle", i) for i in range(4)] + [("talk", i) for i in range(4)] + [("kopf_einziehen", 0)]
    for an, i in ziele:
        z = b.get(an, i).copy()
        mz = panzer(z)
        _, dx, dy = max((((mz & np.roll(np.roll(ml, dy, 0), dx, 1)).sum()
                          / (mz | np.roll(np.roll(ml, dy, 0), dx, 1)).sum()), dx, dy)
                        for dx in range(-4, 5) for dy in range(-4, 5))
        ls, ms = np.roll(np.roll(lauf, dy, 0), dx, 1), np.roll(np.roll(ml, dy, 0), dx, 1)
        z[mz & ~ms] = 0
        z[ms] = ls[ms]
        b.put(an, i, z)
