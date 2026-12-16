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


def nr_1024():
    """Ägypter, Fußtippen: In 2 war der freie Fuß schon wieder ganz zurückgezogen, das Tippen zielte auf nichts.
    Gedrehte Pixelfüße (14.12., vier Runden) blieben klobig. Bild 2 ist jetzt am PC neu gezeichnet (Gemini, 16.12.):
    vorderer Fuß auf dem Ballen, Ferse oben; ab Zeile 90 aus der Zeichnung, darüber pixelgleich der Stand.
    Bild 1 hat einen anders gezeichneten Kopf, darum tippt er zwischen Stand (0) und Spitze (2)."""
    b = bogen("aegypter")
    b.put("fuss_tippen", 2, quelle("1024_fuss_spitze"))
    b.anim("fuss_tippen")["folge"] = [0, 0, 0, 2, 2, 2, 0, 0, 2, 2, 2, 0, 0, 2, 2, 2, 0, 0, 0, 0]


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
    # Stift kauen: dort führt die nahe Hand den Stift zum Mund. Eigenes Zwischenbild (Gemini, 16.12.): dieselbe Hand
    # holt den Stift hinterm Ohr hervor. Oberkörper auf die Kopfhöhe des Stands gestaucht, ab Zeile 118 der Stand.
    # Sebastian 16.12. mittags: Am Mund hielt dann doch die andere Hand den Stift. Bild 1 neu (Gemini): dieselbe nahe
    # Hand hält das Stiftende zwischen den Lippen; dazu ein Zwischenbild mit dem Stift vor der Wange. Weg hin und
    # zurück: Ohr → Wange → Mund. Oberkörper beider Bilder auf die Kopfhöhe des Stands, ab Zeile 118 der Stand.
    b.put("stift_kauen", 1, quelle("1047_stift_kauen_nah"))
    z, w = anhaengen(b, "stift_kauen", [quelle("1047_schreiber_ohr_kauen"), quelle("1047_stift_wange")])
    b.anim("stift_kauen")["folge"] = [0, 0, 0, z, z, w, w] + [1] * 12 + [w, w, z, z, 0, 0, 0]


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
    _tiro_tafel(b)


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
    # Die Übergangsbilder aus nr_1040 (5, 6) bekommen Löffel und Flecken genauso.
    for k in range(1, b.anim("teig_kneten")["bilder"]):
        z = b.get("teig_kneten", k).copy()
        if k != 1 and k != 4:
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
    # Übergang zum Teig kneten (Gemini, 16.12.): Löffel in den Schürzengurt, ferne Hand greift vor (Z1); beide Hände
    # am Teig (Z2). Dann wie gezeichnet weiter.
    # Sebastian 16.12. mittags: Der Teig verschwand am Ende einfach, der Löffel sprang in die Hand. Neues Bild
    # (Gemini): beide Hände tief vor den Hüften, der Teig sinkt in den Kochtopf vor ihr (im Raum hinter dem Topfrand).
    # Hin: Löffel in den Gurt → Teig aus dem Topf → heben; zurück: Teig in den Topf → Löffel aus dem Gurt.
    z1, z2, t = anhaengen(b, "teig_kneten", [quelle("1040_loeffel_gurt"), quelle("1040_teig_greifen"),
                                             quelle("1040_teig_senken")])
    f = b.anim("teig_kneten")["folge"]
    k = f.index(1)
    while f and f[-1] == 0:
        f = f[:-1]
    b.anim("teig_kneten")["folge"] = f[:k] + [z1, z1, t, t, z2, z2] + f[k:] + [z2, t, t, t, z1, z1, 0, 0]


def nr_1053():
    """Zeremonienmeister, Ankündigen: In 2 sprang der Stab auf die andere Körperseite bis zum Boden, und die
    Rolle war schon offen. Bild 2 ist jetzt die Haltung aus reden_pose 2 (Stab bleibt rechts erhoben, Rolle
    offen), am Gewand auf den Stand ausgerichtet (+2 px). So schließen 1 und 3 ohne Seitenwechsel an."""
    b = bogen("zeremonienmeister")
    b.put("ankuendigen", 2, schieben(b.get("reden_pose", 2), 2, 0))
    # Sebastian 14.12.: Zwischenschritte. Neues Bild (Gemini, 16.12.): Stab wieder unten an seinem Platz, Rolle noch
    # zu an der Hüfte; Stab auf die Goldfarbe des Stands umgefärbt. Hin: erhoben → Stab unten → Rolle offen, zurück ebenso.
    (z,) = anhaengen(b, "ankuendigen", [quelle("1053_stab_runter")])
    b.anim("ankuendigen")["folge"] = [0, 0, 0] + [1] * 10 + [z, z] + [2] * 8 + [3] * 14 + [2, 2, z, z, 0, 0, 0, 0]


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
    """Fächerwedler, Arm ausschütteln: Mal ein, mal zwei Arme rechts, dazu eine dritte Hand; Flicken half nicht
    (Sebastian 14.12.). Neu als Posenbogen am PC (Gemini, 16.12.): die ferne Hand hält die Stange an der Hüfte,
    der nahe Arm hängt (1), schwingt nach hinten aus (2), Schulter rollt (3). Pose 2 des Bogens hatte wieder drei
    Hände und fehlt; geschüttelt wird zwischen 1 und 2. Bild 0 bleibt der Stand."""
    b = bogen("faecherwedler")
    an = b.anim("arm_ausschuetteln")
    for i, name in enumerate(("1032_arm_haengt", "1032_arm_zurueck", "1032_schulter"), 1):
        b.put("arm_ausschuetteln", i, quelle(name))
    b.put("arm_ausschuetteln", 4, np.zeros_like(b.get("arm_ausschuetteln", 0)))
    an["bilder"] = 4
    an["folge"] = [0, 0, 1, 1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1, 1, 3, 3, 3, 3, 3, 3, 3, 3, 1, 1, 0, 0, 0]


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
    # Teil 2 (Gemini, 16.12.): Zwischen 2 und 3 verschwanden Kopf und Beine auf einmal. Neues Bild halb eingezogen
    # (Kopf halb im Panzer, Beinstummel), Panzer wie oben aus laufen 0.
    z = quelle("1045_halb_eingezogen")
    mz = panzer(z)
    _, dx, dy = max((((mz & np.roll(np.roll(ml, dy, 0), dx, 1)).sum()
                      / (mz | np.roll(np.roll(ml, dy, 0), dx, 1)).sum()), dx, dy)
                    for dx in range(-4, 5) for dy in range(-4, 5))
    ls, ms = np.roll(np.roll(lauf, dy, 0), dx, 1), np.roll(np.roll(ml, dy, 0), dx, 1)
    z[mz & ~ms] = 0
    z[ms] = ls[ms]
    (h,) = anhaengen(b, "kopf_einziehen", [z])
    f = b.anim("kopf_einziehen")["folge"]
    k = f.index(3)
    b.anim("kopf_einziehen")["folge"] = f[:k] + [h] + f[k:]


def nr_1009():
    """Hieron, Finger trommeln: Unterarme verschränkt, keine Fingerspitze zu sehen. Neu (Gemini, 16.12.): die obere
    Hand liegt auf dem blauen Ärmel, Finger abwechselnd gehoben (1) und flach (2). Die Pose mit V-Fingern fehlt."""
    b = bogen("hieron")
    b.put("finger_trommeln", 1, quelle("1009_finger_hoch"))
    b.put("finger_trommeln", 2, quelle("1009_finger_flach"))
    b.anim("finger_trommeln")["folge"] = [0, 0, 2, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 2, 1, 2, 1, 2, 2, 0, 0, 0]


def nr_1029():
    """Beamter 2, Stempel anhauchen: In 2 hielt er den Stempel wie ein Fernrohr, der freie Arm verschwand. Neu
    (Gemini aus Bild 1, 16.12.): Gummiseite zum Gesicht, Griff nach vorn, freier Unterarm vor dem Bauch wie in 1."""
    bogen("beamter_2").put("stempel_anhauchen", 2, quelle("1029_stempel_gesicht"))


def nr_1034():
    """Fährmann, Gähnen mit Stange: In 1 und 2 kippte die Stange und ihr Fuß sprang 18 px. Neu (Gemini, 16.12.,
    Hautton auf den Stand gesetzt): Stange steht in allen Bildern wie im Stand; 1 Hände gestapelt, 2 Gähnen mit
    dem Hut im Nacken, 3 Auge reiben."""
    b = bogen("faehrmann")
    b.put("gaehnen_stab", 1, quelle("1034_gaehnen_1"))
    b.put("gaehnen_stab", 2, quelle("1034_gaehnen_2"))
    (r,) = anhaengen(b, "gaehnen_stab", [quelle("1034_gaehnen_3")])
    b.anim("gaehnen_stab")["folge"] = [0, 0, 0] + [1] * 14 + [2] * 12 + [r] * 6 + [1] * 4 + [0, 0, 0, 0]


def _tiro_tafel(b):
    """Fund 1050, Tiro, Schreiben (läuft am Ende von nr_1051, das den Halt vor Bild 2 neu schreibt): Die Tafel sprang vom Bauch an die Hüfte und zurück. Zwei Zwischenbilder (Gemini, 16.12.):
    Tafel halb gesenkt, Blick schon zurück (vor 2), und Tafel kommt wieder hoch (nach 2). Unterschenkel und Füße
    ab Zeile 135 aus Bild 1, roter Saum der Zeichnung in Tunikabraun."""
    runter, hoch = anhaengen(b, "schreiben", [quelle("1050_tiro_tafel_1"), quelle("1050_tiro_tafel_2")])
    f = b.anim("schreiben")["folge"]
    k = f.index(2)
    e = len(f) - 1 - f[::-1].index(2)
    b.anim("schreiben")["folge"] = f[:k] + [runter, runter] + f[k:e + 1] + [hoch, hoch] + f[e + 1:]


def nr_1052():
    """Zeremonienmeister, Federkrone: In 1 stand der Stab frei und die Rolle war weg. Neu (Gemini, 16.12.): Stab
    lehnt an der Schulter, Rolle unter den Arm geklemmt, beide Hände an der Krone."""
    b = bogen("zeremonienmeister")
    b.put("federkrone", 1, _rolle_in_scharpe(quelle("1052_krone_stab_schulter")))


def _rolle_in_scharpe(k):
    """Sebastian 16.12.: Mit beiden Armen oben schwebte die Rolle unter der Achsel. Die Rolle (Zeilen 75–85, x 19–32)
    steckt jetzt hinten in der Schärpe (24 tiefer, 20 weiter rechts); wo ihr vorderes Ende vor der Brust lag
    (Zeilen 80–92, x 28–46), wird Gewand daraus: Weiß, Grau am Rand, Umriss außen, Stab und sein Umriss bleiben."""
    gold_f, dunkel, weiss, grau = (254, 174, 52), (62, 39, 49), (255, 255, 255), (192, 203, 220)
    k = k.copy()
    rolle = np.zeros(k.shape[:2], bool)
    rolle[75:86, 19:33] = True
    rolle &= k[..., 3] > 0
    teil = k.copy()
    k[rolle] = 0
    gold = (k[..., :3] == gold_f).all(-1)
    nahe = ndimage.binary_dilation(gold, np.ones((3, 3), bool))
    for y in range(80, 93):
        for x in range(28, 47):
            if not k[y, x, 3] or gold[y, x]:
                continue
            c = tuple(int(v) for v in k[y, x, :3])
            if c == dunkel and nahe[y, x]:
                continue
            if x < 33 and y < 87 and c in ((44, 232, 245), dunkel, grau):
                k[y, x] = 0
                continue
            k[y, x, :3] = weiss
    a = k[..., 3] > 0
    rand2 = ~ndimage.binary_erosion(a, np.ones((5, 5), bool))
    rand1 = ~ndimage.binary_erosion(a, np.ones((3, 3), bool))
    for y in range(80, 93):
        for x in range(28, 47):
            if a[y, x] and rand2[y, x] and tuple(int(v) for v in k[y, x, :3]) == weiss:
                k[y, x, :3] = grau
            if a[y, x] and rand1[y, x] and not gold[y, x]:
                k[y, x, :3] = dunkel
    for y in range(76, 94):
        xs = np.nonzero(a[y, 14:60])[0]
        if len(xs):
            k[y, 14 + xs[0], :3] = dunkel
    for y, x in zip(*np.nonzero(rolle)):
        k[y + 24, x + 20] = teil[y, x]
    return k


def nr_1065():
    """Nebet, Mehl wischen: In 1 lagen Hand und Löffel übereinander. Neu (Gemini aus Bild 0 und 2, 16.12.): ferne
    Hand hält den Löffel aufrecht, nahe Hand steigt zur Wange."""
    b = bogen("nebet")
    b.put("mehl_wischen", 1, quelle("1065_mehl_wischen_1"))
    # Sebastian 16.12.: Der Löffel in der Hand war gelb wie die Schürze, der im Gurt beim Teig kneten ist aus
    # braunem Holz. Stiel (Schürzengelb rechts der Schürze, x ab 96) in 1 und 2 auf das Holzbraun.
    for k in (1, 2):
        c = b.get("mehl_wischen", k).copy()
        m = np.zeros(c.shape[:2], bool)
        m[38:100, 96:140] = True
        m &= (c[..., :3] == (254, 174, 52)).all(-1)
        c[m, :3] = (215, 118, 67)
        b.put("mehl_wischen", k, c)


def _rig_neu(fid, anim, aenderung):
    """Gang neu aus dem Lauf-Rig (tools/lauf_rig/bein_rig.py) mit geänderter Konfiguration. Das Rig wird zweimal
    gebaut, mit der Konfiguration im Repo und mit „aenderung“; die alte Fassung steht pixelgleich im Bogen und liefert
    so je Bild die Lage in der Zelle; die neue wird mit demselben Versatz eingesetzt."""
    import json
    import subprocess
    import sys
    import tempfile
    from pathlib import Path
    from stufe_c import R
    ordner = R / "tools/lauf_rig/figuren" / fid
    k = json.loads((ordner / "konfig.json").read_text(encoding="utf-8"))
    for s in ("stand", "bein_bild", "rumpf_bild", "winkel"):
        if s in k:
            k[s] = str((ordner / k[s]).resolve())
    tmp = Path(tempfile.mkdtemp())

    def bauen(name, k2):
        (tmp / f"{name}.json").write_text(json.dumps(k2), encoding="utf-8")
        subprocess.run([sys.executable, str(R / "tools/lauf_rig/bein_rig.py"), str(tmp / f"{name}.json"), name],
                       capture_output=True, check=True)
        s = np.asarray(Image.open(tmp / f"{name}.png").convert("RGBA"))
        w = s.shape[1] // k2.get("bilder", 8)
        return [s[:, i * w:(i + 1) * w] for i in range(k2.get("bilder", 8))]

    alt, neu = bauen("alt", k), bauen("neu", {**k, **aenderung})
    b = bogen(fid)

    def kasten(a):
        ys, xs = np.nonzero(a[..., 3] > 0)
        return ys.min(), xs.min(), ys.max() + 1, xs.max() + 1

    bilder = []
    for i in range(b.anim(anim)["bilder"]):
        c = b.get(anim, i)
        y0, x0, y1, x1 = kasten(c)
        treffer = [j for j, r in enumerate(alt) if np.array_equal(
            r[kasten(r)[0]:kasten(r)[2], kasten(r)[1]:kasten(r)[3]], c[y0:y1, x0:x1])]
        assert treffer, f"{fid}.{anim} Bild {i}: alte Rig-Fassung steht nicht im Bogen"
        j = treffer[0]
        n = neu[j]
        # Rumpf und Kopf stehen in beiden Rig-Fassungen gleich: Versatz der alten Fassung übernehmen
        dy, dx = y0 - kasten(alt[j])[0], x0 - kasten(alt[j])[1]
        z = np.zeros_like(c)
        ys, xs = np.nonzero(n[..., 3] > 0)
        z[ys + dy, xs + dx] = n[ys, xs]
        bilder.append(z)
    return bilder


def nr_1010():
    """Leonidas, Gang und Rückwärtsgang: In den Kreuzungsbildern lagen beide Sandalen übereinander, die zweite
    Fußspitze war vom Saum verdeckt. Neu aus dem Lauf-Rig mit „knie_schwung“ 0,3:
    der Schwungfuß hebt über den Standfuß, beide Spitzen bleiben frei. rueckwaerts = dieselben Bilder rückwärts."""
    neu = _rig_neu("leonidas", "walk", {"knie_schwung": 0.3})
    b = bogen("leonidas")
    for i, c in enumerate(neu):
        b.put("walk", i, c)
        b.put("rueckwaerts", len(neu) - 1 - i, c)


def nr_1022():
    """Leonidas, losrennen (Nr 1022/1023; Sebastian 16.12.: „das rechte Bein ist immer vorne und links immer hinten“,
    „die arme gehen auch nicht mit“): Die vier gemalten Bilder hatten immer denselben Arm und dasselbe Bein vorn.
    Lauf-Rig- und Seitengang-Beine unter dem gemalten Rumpf hat Sebastian verworfen. Neu: ein ganzer Laufzyklus aus
    Sebastians Gemini-GIF (Chat, 16.12.), ein Durchgang mit 10 Bildern, auf Spielgröße (0,64) und die Farben der alten
    Laufbilder gebracht (quellen/stufe_c/1022_losrennen.png). Hier: Fußlinie auf Zeile 222 (alle Bilder 3 px tiefer,
    das Wippen bleibt) und Außenkante in der Umrissfarbe wie bei den gemalten Bildern. 100 ms, 260 px/s."""
    q = quelle("1022_losrennen")
    b = bogen("leonidas")
    H, W = b.H, b.W
    bilder = []
    for i in range(q.shape[1] // W):
        c = np.zeros((H, W, 4), np.uint8)
        c[3:] = q[:H - 3, i * W:(i + 1) * W]
        m = c[..., 3] > 0
        rand = m & ndimage.binary_dilation(~m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
        c[rand, :3] = (24, 20, 37)
        bilder.append(c)
    a = b.anim("losrennen")
    for i in range(a["bilder"]):
        b.put("losrennen", i, bilder[i])
    anhaengen(b, "losrennen", bilder[a["bilder"]:])
    b.anim("losrennen")["ms"] = 100


def nr_1035():
    """Hermes, Übergang zu reden_pose: Im Ruhebild steht er im Laufschritt auf den Fußspitzen, in reden_pose steht er
    plötzlich mit der Rolle in der Hand da. Neu „reden_pose_ein“: die Bilder aus „tasche“ (anhalten, in die Tasche
    greifen, Rolle heraus) laufen einmal vor reden_pose (cq_figur.gd _play_talk spielt „<name>_ein“ beim Wechsel)."""
    b = bogen("hermes")
    t = b.anim("tasche")
    b.d["animationen"]["reden_pose_ein"] = {"von": t["von"], "bilder": t["bilder"], "ms": 120, "schleife": False,
                                            "folge": [0, 0, 1, 1, 1, 2]}


def _stab_linie(c, holz):
    """Mittellinie des Fährmann-Stabs x = a*y + b aus den Zeilen unter der Hand (100–188, rechter Holzlauf)."""
    ys, xs = [], []
    for y in range(100, 189):
        x = np.nonzero(holz[y, 85:])[0]
        if len(x):
            r = x.max()
            l = r
            while l - 1 in set(x):
                l -= 1
            ys.append(y)
            xs.append(85 + (l + r) / 2)
    return np.polyfit(ys, xs, 1)


def nr_1021():
    """Fährmann, Gang: Die Stange stand die ganze Zeit mit der Spitze am Boden und schleifte mit. Jetzt trägt er sie:
    sie gleitet 6–8 px durch die Hand nach oben (unten fehlen die Zeilen, oben wächst das Ende nach), die Spitze bleibt
    über dem Boden und wippt mit dem Schritt. Frei gewordene Pixel vor Bein oder Fuß kommen aus den Nachbarn."""
    import math
    b = bogen("faehrmann")
    hub = [6, 7, 8, 7, 6, 7, 8, 7]
    umriss = (24, 20, 37)
    for i in range(b.anim("walk")["bilder"]):
        c = b.get("walk", i)
        f = c[..., :3].astype(int)
        sicht = c[..., 3] > 0
        holz = sicht & ((f == (184, 111, 80)).all(-1) | (f == (62, 39, 49)).all(-1) | (f == umriss).all(-1))
        a, bb = _stab_linie(c, holz)
        ys, xs = np.mgrid[0:c.shape[0], 0:c.shape[1]]
        m = holz & (np.abs(xs - (a * ys + bb)) / math.hypot(1, a) <= 2.6)
        unten = np.nonzero(m.any(1))[0].max()
        lab, _ = ndimage.label(m & (ys < 60), structure=np.ones((3, 3)))
        x40 = np.nonzero(lab[40])[0]
        k = lab == lab[40, x40[len(x40) // 2]]
        oben = np.nonzero(k.any(1))[0].min()
        n = c.copy()
        weg = m & (ys > unten - hub[i])
        n[weg] = 0
        rest = m & ~weg
        ende = np.nonzero(rest.any(1))[0].max()
        n[ende][rest[ende] & (n[ende, :, 3] > 0)] = (*umriss, 255)
        for y in range(oben, oben + hub[i] + 3):
            for x in np.nonzero(k[y])[0]:
                ty, tx = y - hub[i], int(round(x - a * hub[i]))
                if ty >= 0 and n[ty, tx, 3] == 0:
                    n[ty, tx] = c[y, x]
        loch = weg & (n[..., 3] == 0)
        fig = (n[..., 3] > 0).astype(np.uint8)
        # nur Pixel mit Figur links UND rechts (Fuß oder Bein unter der alten Spitze), sonst bleibt es Luft
        loch &= (ndimage.maximum_filter1d(fig, 7, axis=1, origin=3) > 0) & \
                (ndimage.maximum_filter1d(fig, 7, axis=1, origin=-3) > 0)
        if loch.any():
            _, (iy, ix) = ndimage.distance_transform_edt(~((n[..., 3] > 0) & ~m), return_indices=True)
            n[loch] = n[iy[loch], ix[loch]]
        b.put("walk", i, n)


def nr_1019():
    """Hofkater, weggehen: In den Mittelstellungen (1→2, 5→6) standen die Vorderpfoten fast am selben Ort, die helle
    Pfote rückte nur einen Pixel zurück (Soll 5,5 px je Takt). In 2 und 6 ist das Standbein jetzt ab Zeile 55 nach
    hinten geschert (Pfote 4 px zurück), das dunkle Schwungbein nach vorn (Pfote 5 px vor). Die Beine werden nach Farbe
    getrennt, die Kontur gehört zum nächsten Bein. Gemini-Posenbogen vom 16.12. nur als Bewegungsvorlage.
    Sebastian 16.12. „noch nicht richtig“: Die Vorderbeine liefen im Halbtakt, in 4–7 stand wie in 0–3 immer das
    helle Bein und schwang immer das dunkle, das helle rutschte von 3 nach 4 von hinten nach vorn. In 4–7 tragen die
    Vorderbeine jetzt die Formen aus 0–3 mit getauschten Rollen: das dunkle (ferne) Bein in der Form des hellen,
    das helle (nahe) in der Form des dunklen und davor. Ab Zeile 56; darüber setzt sich das helle Bein bis zum
    Rumpf fort, das dunkle bekommt an der Schnittzeile die Rumpfkontur."""
    b = bogen("hofkater")
    dunkel = (115, 62, 57)
    y0 = 55
    for k in (2, 6):
        c = b.get("weggehen", k)
        m = c[..., 3] > 0
        m[:y0], m[:, :34] = False, False
        f = c[..., :3].astype(int)
        ist_d = (f == dunkel).all(-1) & m
        ist_l = m & ~ist_d & ~(f == (24, 20, 37)).all(-1)
        m_d = m & (ndimage.distance_transform_edt(~ist_d) < ndimage.distance_transform_edt(~ist_l))
        n = c.copy()
        n[m] = 0
        for teil, d in ((m & ~m_d, -4), (m_d, 5)):
            ys, xs = np.nonzero(teil)
            n[ys, xs + np.round(d * (ys - y0) / (71 - y0)).astype(int)] = c[ys, xs]
        b.put("weggehen", k, n)
    umr, hell = (24, 20, 37), (254, 174, 52)
    y0 = 56

    def teile(c):
        m = c[..., 3] > 0
        m[:y0], m[:, :34] = False, False
        f = c[..., :3].astype(int)
        ist_d = (f == dunkel).all(-1) & m
        ist_l = m & ~ist_d & ~(f == umr).all(-1)
        m_d = m & (ndimage.distance_transform_edt(~ist_d) < ndimage.distance_transform_edt(~ist_l))
        return m, m & ~m_d, m_d

    alt = [b.get("weggehen", i) for i in range(8)]
    for i in range(4, 8):
        q = alt[i - 4]
        _, m_l, m_d = teile(q)
        um = (q[..., :3] == umr).all(-1)
        n = alt[i].copy()
        n[teile(n)[0]] = 0
        a = q.copy()
        a[m_l & ~um, :3] = dunkel
        n[m_l] = a[m_l]
        a = q.copy()
        a[m_d & ~um, :3] = hell
        n[m_d] = a[m_d]
        for x in range(34, n.shape[1]):
            if not n[y0, x, 3]:
                continue
            unten = tuple(int(v) for v in n[y0, x, :3])
            if unten == hell:
                for y in range(y0 - 1, y0 - 8, -1):
                    if n[y, x, 3] and tuple(int(v) for v in n[y, x, :3]) == dunkel:
                        n[y, x, :3] = hell
                    else:
                        break
            elif unten == dunkel and n[y0 - 1, x, 3] and tuple(int(v) for v in n[y0 - 1, x, :3]) == hell:
                n[y0 - 1, x, :3] = umr
        b.put("weggehen", i, n)



def _faecher_zu(c, x0, y0, cx, laenge=22):
    """Geschlossener Fächer, der am Band hängt: alte Fächerpixel (alles außer Lila rechts von x0 ab Zeile y0) weg,
    neu als schmaler, langer Stab ab dem Drehpunkt (cx, y0). Körper im dunklen Fächerbraun, Lichtkante links,
    dunkle Rippe, gerippte Unterkante. Das helle Hautbraun kommt nicht vor, damit er sich von den Händen absetzt."""
    umr, lila, koerper, hell, rippe = (24, 20, 37), (104, 56, 108), (184, 111, 80), (194, 133, 105), (62, 39, 49)
    n = c.copy()
    box = np.zeros(c.shape[:2], bool)
    box[y0:, x0:] = True
    n[box & (n[..., 3] > 0) & ~farbe(n, lila)] = 0
    breiten = [1] * 2 + [2] * 5 + [3] * 6 + [4] * (laenge - 13)
    innen = np.zeros(c.shape[:2], bool)
    for k, w in enumerate(breiten):
        for j in range(w):
            x, y = cx - (w - 1) // 2 + j, y0 + k
            innen[y, x] = True
            if k < 2:
                f = rippe
            elif j == 0:
                f = hell
            elif w >= 3 and j == w - 2 and k >= 4:
                f = rippe
            elif k == len(breiten) - 1 and j % 2:
                f = rippe
            else:
                f = koerper
            n[y, x] = (*f, 255)
    rand = ndimage.binary_dilation(innen, np.ones((3, 3), bool)) & ~innen & (n[..., 3] == 0)
    n[rand] = (*umr, 255)
    return n



def _offener_faecher(c):
    """Maske des offenen Fächers über der Hand im Stand der Touristin (ohne Robe, Kragen, Hand)."""
    h, w = c.shape[:2]
    yy, xx = np.mgrid[:h, :w]
    a = c[..., 3] > 0
    m = a & (yy >= 43) & (yy <= 62) & (xx >= 84) & (xx <= 116) & ~farbe(c, (104, 56, 108)) & ~farbe(c, (255, 255, 255))
    return m | (a & (yy >= 57) & (yy <= 63) & (xx >= 100) & (xx <= 116))


TOURISTIN_DREH = (93, 63)    # Drehpunkt des Fächers in der Hand (Stand)


def _faecher_halb(c, anteil=0.45):
    """Fächer halb zugeklappt: nur die Rippen im mittleren Winkelbereich bleiben."""
    px, py = TOURISTIN_DREH
    h, w = c.shape[:2]
    yy, xx = np.mgrid[:h, :w]
    m = _offener_faecher(c)
    ang = np.degrees(np.arctan2(py - yy, xx - px))
    mitte, halbe = (ang[m].min() + ang[m].max()) / 2, (ang[m].max() - ang[m].min()) / 2 * anteil
    weg = m & (np.abs(ang - mitte) > halbe) & (np.hypot(xx - px, yy - py) > 4)
    n = c.copy()
    n[weg] = 0
    innen = (n[..., 3] > 0) & ~farbe(n, (24, 20, 37))
    n[ndimage.binary_dilation(innen, np.ones((3, 3), bool)) & (n[..., 3] == 0) & weg] = (24, 20, 37, 255)
    return n, mitte


def _faecher_in_hand_zu(c, laenge=21):
    """Fächer in der Hand ganz zugeklappt: schmaler Stab vom Drehpunkt in Richtung der Fächermitte."""
    _, winkel = _faecher_halb(c)
    px, py = TOURISTIN_DREH
    h, w = c.shape[:2]
    yy, xx = np.mgrid[:h, :w]
    n = c.copy()
    n[_offener_faecher(c) & (np.hypot(xx - px, yy - py) > 4)] = 0
    th = np.radians(winkel)
    ux, uy = np.cos(th), -np.sin(th)
    t = (xx - px) * ux + (yy - py) * uy
    s = (xx - px) * -uy + (yy - py) * ux
    breite = np.where(t < 7, 1.2, np.where(t < 13, 1.7, 2.2))
    innen = (t >= 3) & (t <= laenge) & (np.abs(s) <= breite) & (n[..., 3] == 0)
    n[innen] = (184, 111, 80, 255)
    n[innen & (s < -breite + 1)] = (194, 133, 105, 255)
    n[innen & (np.abs(s) < 0.5) & (t > 6)] = (62, 39, 49, 255)
    n[ndimage.binary_dilation(innen, np.ones((3, 3), bool)) & ~innen & (n[..., 3] == 0)] = (24, 20, 37, 255)
    return n


def _griff_putzen(c, faecher=None):
    """Gemini-Pose der Touristin: Petrol (Brillenfarbe) unterhalb des Kopfs ist Schatten aus der Palettenwahl und
    bekommt die Farbe des nächsten anderen Pixels. Mit faecher=(x0, y0, x1, y1) wird der hängende Fächer in diesem
    Kasten wie in den anderen Bildern gefärbt (Lichtkante, Fächerbraun, Rippe, Kontur außen)."""
    n = c.copy()
    m = farbe(n, (25, 60, 62))
    m[:60] = False
    if m.any():
        _, (iy, ix) = ndimage.distance_transform_edt(m, return_indices=True)
        n[m] = n[iy[m], ix[m]]
    if faecher:
        x0, y0, x1, y1 = faecher
        for y in range(y0, y1):
            xs = np.nonzero(n[y, x0:x1, 3] > 0)[0]
            if len(xs) < 4:
                continue
            l, r = x0 + xs[0], x0 + xs[-1]
            n[y, l] = n[y, r] = (24, 20, 37, 255)
            n[y, l + 1:r] = (184, 111, 80, 255)
            n[y, l + 1] = (194, 133, 105, 255)
            if r - l >= 4:
                n[y, r - 1] = (62, 39, 49, 255)
        n[y1 - 1, x0:x1][n[y1 - 1, x0:x1, 3] > 0] = (24, 20, 37, 255)
    return n


def _beine_wie_stand(c, stand, ab=152):
    """Unter dem Saum (ab Zeile ab) Beine und Sandalen pixelgleich aus dem Stand, damit die Füße nicht springen.
    Rechts ab x 96 bleibt der hängende Fächer (Fächerbraun und seine Kontur) stehen."""
    n = c.copy()
    braun = farbe(c, (184, 111, 80)) | farbe(c, (194, 133, 105)) | farbe(c, (62, 39, 49))
    faecher = ndimage.binary_dilation(braun, np.ones((3, 3), bool)) & (c[..., 3] > 0)
    faecher[:, :96] = False
    unten = np.zeros(c.shape[:2], bool)
    unten[ab:] = True
    n[unten & ~faecher] = 0
    s = unten & (stand[..., 3] > 0)
    n[s] = stand[s]
    return n


def nr_1001():
    """Touristin, brille_putzen: In Bild 1 und 2 hing der zugeklappte Fächer als kurzer, breiter Klumpen in Haut-
    tönen am Band und las sich als dritte Hand. Jetzt ein schmaler, langer geschlossener Fächer (_faecher_zu).
    Sebastian 16.12.: „Der Fächer verschwindet einfach?“ und „auch eine Armbewegung, dass sie zur Brille greift“.
    Neu davor: Fächer klappt in der Hand zu (zwei Bilder aus dem Stand gepixelt), dann drei Gemini-Posen
    (quellen 1001_uebergabe: beide Hände nehmen den Fächer an der Hüfte am Band; 1001_griff_1..3: Fächer hängt an
    der Schnur, Hände gehen zum Gesicht, beide Hände an den Bügeln).
    Auf dem Rückweg dieselben Bilder rückwärts (Brille wieder auf, Fächer wieder auf)."""
    b = bogen("touristin")
    a = "brille_putzen"
    b.put(a, 1, _faecher_zu(b.get(a, 1), 100, 101, 105))
    b.put(a, 2, _faecher_zu(b.get(a, 2), 101, 103, 107))
    stand = b.get(a, 0)
    griff = [_griff_putzen(quelle("1001_uebergabe")), _griff_putzen(quelle("1001_griff_1"), (97, 131, 106, 154)),
             _griff_putzen(quelle("1001_griff_2")), _griff_putzen(quelle("1001_griff_3"))]
    griff = [_beine_wie_stand(g, stand) for g in griff]
    anhaengen(b, a, [_faecher_halb(stand)[0], _faecher_in_hand_zu(stand)] + griff)
    hin = [0] * 3 + [3] * 2 + [4] * 2 + [5] * 2 + [6] * 2 + [7] * 2 + [8] * 3
    zurueck = [8] * 2 + [7] * 2 + [6] * 2 + [5] * 2 + [4] * 2 + [3] * 2 + [0] * 4
    b.anim(a)["folge"] = hin + [1] * 10 + [2] * 14 + [1] * 3 + zurueck
