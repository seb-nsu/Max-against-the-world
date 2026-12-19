"""Stufe C, Welt 1: Pixelkorrekturen und Zwischenbilder der Welt-1-Figuren (offene Funde ab 13.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np

from scipy import ndimage

from stufe_c import bogen, umriss_schliessen, krumen_weg, schieben, quelle, farbe  # noqa: F401

# Grundfarben, die in den Welt-1-Bögen gemeinsam vorkommen
FARBEN = {"A": (38, 43, 68)}


def malen(c, x, y, zeilen, pal):
    """Pixelmuster einsetzen: zeilen ist eine Liste von Zeichenketten ab (x, y). Ein Zeichen aus pal setzt diese Farbe,
    '.' macht den Pixel durchsichtig, ' ' lässt ihn wie er ist."""
    for dy, z in enumerate(zeilen):
        for dx, ch in enumerate(z):
            if ch == " ":
                continue
            if ch == ".":
                c[y + dy, x + dx] = 0
            else:
                c[y + dy, x + dx] = (*pal[ch][:3], 255)
    return c


def randfarbe(c):
    """Häufigste Farbe am Außenrand der Figur (ihre Umrissfarbe)."""
    a = c[..., 3] > 0
    rand = a & ndimage.binary_dilation(~a, np.ones((3, 3), bool))
    farben, anzahl = np.unique(c[rand][:, :3], axis=0, return_counts=True)
    return (*[int(v) for v in farben[anzahl.argmax()]], 255)


def umriss_eigen(c, ref=None):
    """Umriss schließen in der Umrissfarbe der Figur (ref oder c), statt fest im Standard-Blau; sonst bekäme eine
    Figur mit anderer Randfarbe einen zweiten Rand rundum."""
    return umriss_schliessen(c, randfarbe(c if ref is None else ref))


def einsetzen(c, q, m):
    """Ausschnitt m aus der Nachmalung q einsetzen; Umriss nur an den Nahtstellen schließen (in der häufigsten
    dunklen Randfarbe der Figur), der Rest der Figur bleibt pixelgleich."""
    umriss = randfarbe(c)
    n = c.copy()
    n[m] = q[m]
    naht = ndimage.binary_dilation(m, np.ones((3, 3), bool), iterations=3)
    zu = umriss_schliessen(n, umriss)
    n[naht] = zu[naht]
    return krumen_weg(n, 4)


# ---------------------------------------------------------------- Huhn

HUHN = {"A": (38, 43, 68), "R": (115, 62, 57), "O": (190, 74, 47), "D": (215, 118, 67), "E": (228, 166, 114)}


def nr_901():
    """Huhn springen: Auch im Flug (3, 4) standen die Füße auf der untersten Bildzeile wie am Boden. Jetzt sind die
    Zehen nach hinten angewinkelt und enden einen Pixel über der Bodenlinie (das Sprite selbst steigt nicht, springen_zu
    rechnet die Höhe heraus)."""
    b = bogen("huhn")
    # Sprungbilder 1–5 hatten keine Innenzeichnung (Auge, Schnabel, Flügelkontur fehlten, nur helles Rauschen;
    # Sebastian 13.12.): neu gemalt im Stil des Stands (Gemini, Umriss und Haltung wie vorher)
    for i, name in ((1, "huhn_spr1"), (2, "huhn_spr1"), (5, "huhn_spr1"), (3, "huhn_spr3"), (4, "huhn_spr4")):
        b.put("springen", i, krumen_weg(umriss_eigen(quelle(name), b.get("springen", 0)), 3))
    for i, dx in ((3, 0), (4, 1)):
        c = b.get("springen", i)
        c[44:48, 13:30] = 0
        malen(c, 16 + dx, 44, ["  ADEA ADDA",
                               "ADDEAADDDA",
                               ".AAA..AAA"], HUHN)
        b.put("springen", i, umriss_schliessen(c))


# ---------------------------------------------------------------- Übungsbesen

def nr_958():
    """Übungsbesen jagen: In 3 lag rechts unten ein braun umrandetes Stück allein am Boden (in keiner anderen Pose, kein
    Gegenstand der Szene), und die Zweigarme endeten als gerade Striche. Das Stück ist weg, beide Arme enden wie in 2 in
    einer gegabelten Zweighand."""
    b = bogen("uebungsbesen")
    c = b.get("jagen", 3)
    c[72:77, 55:66] = 0
    A = {"A": FARBEN["A"]}
    malen(c, 63, 50, ["  A",
                      " A ",
                      "A  ",
                      " A "], A)
    malen(c, 61, 53, ["A ",
                      "A ",
                      " A",
                      "A "], A)
    b.put("jagen", 3, c)


# ---------------------------------------------------------------- Schwan

def innenlinien(c, neu, farbe_umriss=(38, 43, 68), maske=None):
    """Umrissfarbene Pixel, die ringsum (4er-Nachbarschaft) von deckenden Pixeln umgeben sind, bekommen die Farbe neu."""
    a = np.pad(c[..., 3] > 0, 1)
    innen = a[:-2, 1:-1] & a[2:, 1:-1] & a[1:-1, :-2] & a[1:-1, 2:]
    m = innen & (c[..., 3] > 0) & np.all(c[..., :3] == farbe_umriss, axis=-1)
    if maske is not None:
        m &= maske
    c[m] = (*neu, 255)
    return c


def nr_956():
    """Schwan fauchen: In 1 und 2 waren die Federn mit kräftigen dunklen Innenlinien gezeichnet, im Ruhebild mit
    hellblauen Schattenstrichen. Die Innenlinien (außer am Kopf) bekommen jetzt das Schattenblau aus 0, der Schnabel das Orange aus 0."""
    b = bogen("schwan")
    for i, (x0, y0, x1, y1) in ((1, (90, 0, 125, 30)), (2, (128, 28, 164, 62))):
        kopf = np.zeros((b.H, b.W), bool)
        kopf[y0:y1, x0:x1] = True          # Augenfleck und Schnabelspalt bleiben dunkel
        c = innenlinien(b.get("fauchen", i), (192, 203, 220), maske=~kopf)
        o = np.all(c[..., :3] == (247, 118, 34), axis=-1) & (c[..., 3] > 0)
        c[o] = (228, 166, 114, 255)
        b.put("fauchen", i, c)
    # Beim Zurück auf 1 klappte der hohe Flügel in einem Takt zusammen: neues Zwischenbild mit halb gesenkten Flügeln
    # (Gemini aus Bild 2), es ersetzt die letzten beiden Takte von 2
    from stufe_c import anhaengen
    (n,) = anhaengen(b, "fauchen", [krumen_weg(umriss_eigen(quelle("956_schwan_halb"), b.get("fauchen", 2)), 4)])
    f = b.anim("fauchen")["folge"]
    letzte = max(k for k, v in enumerate(f) if v == 2)
    f[letzte - 1:letzte + 1] = [n, n]


def nr_921():
    """Goblin 1 pickel: Beim Schlag (2) rückten beide Stiefel zur Mitte und der vordere verlor seine breite Abstützung.
    Beine und Stiefel in 2 neu (Gemini): vorderer Stiefel bleibt breit vorn stehen, das Knie darüber gebeugt; Oberkörper
    und Pickel in der tiefen Endstellung bleiben."""
    b = bogen("goblin_1")
    c = b.get("pickel", 2)
    q = quelle("921_goblin_2")
    m = np.zeros(c.shape[:2], bool)
    m[85:, :78] = True
    b.put("pickel", 2, einsetzen(c, q, m))


def nr_923():
    """Goblin 2 reden_pose: Der Becher sprang in einem Wechsel vom Bauch an den Mund und ebenso zurück. Neues
    Zwischenbild mit halb gehobenem Becher vor der Brust (Gemini), beim Heben und beim Senken."""
    from stufe_c import anhaengen
    b = bogen("goblin_2")
    (n,) = anhaengen(b, "reden_pose", [krumen_weg(umriss_eigen(quelle("923_goblin2_zwischen"), b.get("reden_pose", 1)), 4)])
    b.anim("reden_pose")["folge"] = [0, 0, 0, 1, 1, n, 2, 2, 2, 2, n, 3, 3]


TOADI_HAND = {"A": (45, 31, 37), "D": (243, 230, 216), "E": (226, 214, 200), "B": (176, 163, 167)}


def nr_961():
    """Toadi haende_ringen: Die Fäuste lagen fast deckungsgleich vor dem Kittel. Jetzt sind es zwei getrennte Fäuste:
    in 2 steht die obere schräg über der unteren, in 4 ist die vordere Hand tiefer gedreht (von Hand gesetzt; die
    Gemini-Hände waren doppelt so groß wie Toadis Hände)."""
    b = bogen("toadi")
    muster = {2: (55, [" AA   ",
                       "ADDA  ",
                       "ADDDA ",
                       "AEDDA ",
                       "AAAAAA",
                       "ADEEEA",
                       "AEEEDA",
                       "AAEEA ",
                       " AAA  "]),
              4: (57, [" AAA  ",
                       "ADDDA ",
                       "ADDEA ",
                       "AAAAA ",
                       " AEEEA",
                       " AEDEA",
                       " AEEDA",
                       " AAAA "])}
    for i, (y0, zeilen) in muster.items():
        c = b.get("haende_ringen", i)
        feld = np.zeros(c.shape[:2], bool)
        feld[55:65, 47:60] = True
        hell = feld & (farbe(c, TOADI_HAND["D"]) | farbe(c, TOADI_HAND["E"]))
        aussen = np.zeros_like(feld)
        aussen[55:65, 51:60] = True
        c[hell & ~aussen] = (225, 203, 164, 255)          # alte Handreste vor dem Kittel: Kittelstoff
        c[aussen & (hell | farbe(c, TOADI_HAND["A"]))] = 0
        malen(c, 50, y0, zeilen, TOADI_HAND)
        b.put("haende_ringen", i, c)



# ---------------------------------------------------------------- Minka

def nr_955():
    """Minka putzen: In 1–4 lag der Schwanz in einem kleineren Bogen um die Füße als im Sitzbild 0; beim Wechsel 4 → 0
    wuchs er an beiden Seiten, obwohl die Katze auf demselben Fleck sitzt. Der Schwanzbogen kommt jetzt in allen
    Putzbildern aus 0 (unterhalb der Pfoten ganz, darüber links bis an den Körper und rechts die Schwanzspitze), Körper
    und Beine bleiben aus dem jeweiligen Bild."""
    b = bogen("minka")
    s = b.get("putzen", 0)
    for i in range(1, 5):
        c = b.get("putzen", i)
        c[53:] = s[53:]
        a = c[..., 3] > 0
        for y in range(46, 53):
            xs = np.nonzero(a[y])[0]
            if not len(xs):
                continue
            aussen = np.zeros(c.shape[1], bool)
            aussen[:xs.min() + 1] = True
            aussen[xs.max():] = True
            m = aussen & (s[y, :, 3] > 0)
            c[y, m] = s[y, m]
        b.put("putzen", i, umriss_schliessen(c))


# ---------------------------------------------------------------- Smaugi

def polygon_maske(form, h, w):
    from PIL import Image, ImageDraw
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon(form, fill=1)
    return np.asarray(m).astype(bool)



# ---------------------------------------------------------------- Alwin

KESSEL = ((58, 68, 102), (24, 20, 37), (38, 43, 68), (62, 39, 49), (184, 111, 80), (192, 203, 220))


def _kessel(c, x0=112):
    """Maske des Kessels: zusammenhängende Kesselfarben rechts von x0, die an die große blaue Fläche grenzen."""
    from scipy import ndimage
    rgb = c[..., :3]
    m = np.zeros(c.shape[:2], bool)
    for f in KESSEL:
        m |= np.all(rgb == f, axis=-1)
    m &= c[..., 3] > 0
    m[:, :x0] = False
    blau = m & np.all(rgb == KESSEL[0], axis=-1)
    lab, n = ndimage.label(blau)
    groesste = lab == (np.argmax(ndimage.sum(blau, lab, range(1, n + 1))) + 1)
    ys = np.nonzero(groesste.any(1))[0]
    m[:ys.min() - 3] = False
    lab, n = ndimage.label(m, structure=np.ones((3, 3), bool))
    k = set(np.unique(lab[groesste])) - {0}
    return np.isin(lab, list(k)), int(ys.min())


def nr_918():
    """Alwin ruehren: Der Kessel wanderte mit jedem Rühren um 1–3 px mit der Hand (Rand und Glanzfleck). Jetzt steht in
    allen acht Bildern der Kessel aus 0 an derselben Stelle; Löffel und Hand bleiben aus dem jeweiligen Bild, unterhalb
    des Rands liegt der Löffel im Kessel."""
    b = bogen("alwin")
    k0 = b.get("ruehren", 0)
    m0, rand0 = _kessel(k0)
    for i in range(1, 8):
        c = b.get("ruehren", i)
        mi, _ = _kessel(c)
        c[mi] = 0
        setzen = m0 & ((np.arange(b.H)[:, None] >= rand0 + 3) | (c[..., 3] == 0))
        c[setzen] = k0[setzen]
        b.put("ruehren", i, krumen_weg(c, 4))
    # Bild 2: Der Löffel sah aus, als wechsle er in die untere Hand (Sebastian 13.12.). Arme und Löffel neu
    # (Gemini): Löffel bleibt in der oberen Hand wie in 1 und 3, die andere Hand liegt offen über dem Rand.
    c = b.get("ruehren", 2)
    q = quelle("918_alwin_r2")
    m = np.zeros(c.shape[:2], bool)
    m[60:136, 92:180] = True
    holz = (q[..., 3] > 0) & ~farbe(q, (58, 68, 102)) & ~farbe(q, (62, 39, 49))
    m[136:150, 135:165] = holz[136:150, 135:165]
    c[m] = q[m]
    b.put("ruehren", 2, krumen_weg(umriss_eigen(c, b.get("ruehren", 1)), 4))


def nr_917():
    """Alwin kochbuch: Der Löffel hing in 2 und 4 in der freien Hand neben dem Rock und war in 3 und 5, wenn beide Hände
    am Buch sind, verschwunden. Dort steckt er jetzt an derselben Stelle in der Schürze: Stiel und Laffe aus 2, soweit
    sie neben dem Schürzenrand liegen; der Stiel läuft am Schürzenrand hoch und hakt im Bund ein (Sebastian 13.12.:
    vorher schwebte die Kelle)."""
    b = bogen("alwin")
    q = b.get("kochbuch", 2)
    m = np.zeros((b.H, b.W), bool)
    m[139:166, 108:140] = True
    rgb = q[..., :3].astype(int)
    loeffel = m & (q[..., 3] > 0) & ((rgb == (38, 43, 68)).all(-1) | (np.abs(rgb - (170, 180, 200)).max(-1) < 40))
    for i in (3, 5):
        c = b.get("kochbuch", i)
        setzen = loeffel & (c[..., 3] == 0)
        c[setzen] = q[setzen]
        # Stiel bis hinauf in den Schürzenbund führen und dort einhaken (sonst schwebt die Kelle, wenn beide Hände
        # am Buch sind): von der Stielspitze schräg nach oben bis zur Bundzeile, oben ein kleiner Haken nach links
        ys, xs = np.nonzero(setzen)
        y0 = ys.min()
        x0 = xs[ys == y0].min()
        bund = 110
        for y in range(y0 - 1, bund - 1, -1):
            x = int(round(x0 - (x0 - (x0 - 2)) * (y0 - y) / (y0 - bund)))
            c[y, x:x + 2] = (38, 43, 68, 255)
        c[bund - 1, x - 2:x + 1] = (38, 43, 68, 255)
        c[bund, x - 2] = (38, 43, 68, 255)
        b.put("kochbuch", i, c)

ALWIN_HUT = (184, 111, 80)
ALWIN_SCHATTEN = (115, 62, 57)
ALWIN_STERN = (139, 155, 180)
ALWIN_ROCK = (254, 174, 52)
ALWIN_LINIE = (24, 20, 37)


def _alwin_farben(c, figur):
    """Farben einer Alwin-Geste an den Stand angleichen (Sebastian 13.12.: Mütze, Flicken und Rocksaum wechselten die
    Farbe). Die Gesten wurden einzeln gemalt und nutzen für dieselben Stellen andere Töne: Sterne dunkelblau statt
    grau, Flicken und Mützenfalten blau oder violett statt dunkelbraun. Nur innerhalb der Figurmaske (Kessel bleibt)."""
    a = c[..., 3] > 0
    k = np.ones((3, 3), bool)
    rand = a & ndimage.binary_dilation(~a, k)            # Pixel am Umriss
    rock = farbe(c, ALWIN_ROCK)
    hut = farbe(c, ALWIN_HUT) | farbe(c, ALWIN_SCHATTEN)
    n = c.copy()
    for f in ((58, 68, 102), (62, 39, 49), (38, 43, 68)):
        m = farbe(c, f) & figur
        if f != (58, 68, 102):
            m &= ~rand
        lab, z = ndimage.label(m, k)
        for i in range(1, z + 1):
            t = lab == i
            um = ndimage.binary_dilation(t, k) & ~t & a
            if not um.any():
                continue
            anteil_rock = (um & rock).sum() / um.sum()
            anteil_hut = (um & hut).sum() / um.sum()
            if anteil_rock > 0.3 and anteil_hut < 0.4 and t.sum() <= 30:
                n[t] = (*ALWIN_STERN, 255)                  # Stern im Rock
            elif f != (38, 43, 68) and anteil_hut > anteil_rock and anteil_hut > 0.3:
                ys, xs = np.nonzero(t)
                flaechig = t.sum() > 10 and t.sum() / ((np.ptp(ys) + 1) * (np.ptp(xs) + 1)) > 0.45
                # Mützenfalte: dunkle Linie wie im Stand; flächige Stellen als Mützenschatten
                n[t] = (*ALWIN_SCHATTEN, 255) if flaechig else (24, 20, 37, 255)
            elif f != (38, 43, 68) and (anteil_rock + anteil_hut) > 0.3:
                n[t] = (*ALWIN_SCHATTEN, 255)               # Flicken
    # braun gemalte Sterne (kompakte Flecken mitten im Rock) wie im Stand grau
    for f in (ALWIN_SCHATTEN, ALWIN_HUT, (62, 39, 49)):
        lab, z = ndimage.label(farbe(n, f) & figur & ~rand, k)
        for i in range(1, z + 1):
            t = lab == i
            ys, xs = np.nonzero(t)
            hb, bb = np.ptp(ys) + 1, np.ptp(xs) + 1
            um = ndimage.binary_dilation(t, k) & ~t & a
            if 5 <= t.sum() <= 30 and max(hb, bb) <= 7 and t.sum() / (hb * bb) > 0.4 \
                    and (um & farbe(n, ALWIN_ROCK)).sum() / um.sum() > 0.75:
                n[t] = (*ALWIN_STERN, 255)
    # violette Umrisslinie der Figur wie im Stand
    n[farbe(c, (62, 39, 49)) & figur & rand] = (*ALWIN_LINIE, 255)
    return n


def nr_919():
    """Alwin reden_pose 3: Die Kelle lag mit der Laffe rechts unten, obwohl sie in 2 nach links oben über der Faust
    stand. Bild 3 hat jetzt Arm und Kelle aus einer Gemini-Nachmalung (Laffe oben, Griff in derselben Faust).
    Außerdem: Mütze, Flicken und Sterne aller Gesten in den Farben des Stands (Sebastian 13.12.)."""
    b = bogen("alwin")
    c = b.get("reden_pose", 3)
    q = quelle("919_alwin_3")
    m = np.zeros(c.shape[:2], bool)
    m[0:100, 120:] = True
    c[m] = q[m]
    b.put("reden_pose", 3, krumen_weg(umriss_eigen(c, b.get("reden_pose", 2)), 4))
    for an in ("kochbuch", "ruehren", "reden_pose"):
        for i in range(b.anim(an)["bilder"]):
            c = b.get(an, i)
            figur = np.ones(c.shape[:2], bool)
            if an == "ruehren":
                figur[136:, 108:] = False
            if an == "ruehren":
                c = _alwin_haar_hinten(c)
            c = _alwin_farben(c, figur)
            if an == "ruehren":
                c = _alwin_loeffel(c)
            b.put(an, i, c)


def _alwin_loeffel(c):
    """Alwin ruehren: In den ersten Bildern war der Rührstiel braun wie Holz, in den späteren grau. Im Stand hält er
    eine Metallkelle (Sebastian 13.12.: „Rührer stimmt nicht mit dem überein, den er davor in der Hand hat“). Der
    sichtbare Stiel über dem Kesselrand ist jetzt überall Kellengrau mit dunklem Umriss wie im Stand."""
    c = c.copy()
    rand = 133
    for y in range(60, rand + 1):
        a = c[y, :, 3] > 0
        x = 125
        while x < c.shape[1]:
            if not a[x]:
                x += 1
                continue
            x1 = x
            while x1 < c.shape[1] and a[x1]:
                x1 += 1
            lauf = c[y, x:x1, :3]
            haut = np.any(np.all(lauf == (232, 183, 150), -1))
            if x1 - x <= 5 and not haut:
                if x1 - x >= 3:
                    c[y, x, :3] = c[y, x1 - 1, :3] = (38, 43, 68)
                    c[y, x + 1:x1 - 1, :3] = (192, 203, 220)
                    if x1 - x >= 4:
                        c[y, x1 - 2, :3] = (139, 155, 180)
                else:
                    c[y, x:x1, :3] = (192, 203, 220)
            x = x1
    # Holzblatt am Kesselrand: braune Fläche, die an den Stiel grenzt, wird zur grauen Kelle
    braun = farbe(c, (184, 111, 80)) | farbe(c, (115, 62, 57))
    zone = np.zeros(braun.shape, bool)
    zone[120:150, 128:] = True
    lab, z = ndimage.label(braun & zone, np.ones((3, 3), bool))
    stiel = ndimage.binary_dilation(farbe(c, (192, 203, 220)) & zone, np.ones((3, 3), bool), iterations=3)
    for i in range(1, z + 1):
        t = lab == i
        if (t & stiel).any() and t.sum() <= 120:
            c[t & farbe(c, (184, 111, 80)), :3] = (192, 203, 220)
            c[t & ~farbe(c, (192, 203, 220)), :3] = (139, 155, 180)
    return c


def _alwin_haar_hinten(c):
    """Alwin ruehren: Das Haar am Hinterkopf unter der Mütze war dunkelblau gemalt (im Stand grau) und las sich wie
    eine blau werdende Mütze (Sebastian 13.12.). Dunkelblaue Flächen oben am Kopf werden zum Haargrau des Stands; der
    dunkelblaue Kessel unten bleibt."""
    c = c.copy()
    lab, n = ndimage.label(farbe(c, (58, 68, 102)), np.ones((3, 3), bool))
    for k in range(1, n + 1):
        t = lab == k
        ys, _ = np.nonzero(t)
        um = ndimage.binary_dilation(t, np.ones((3, 3), bool)) & ~t & (c[..., 3] > 0)
        hut = (um & (farbe(c, ALWIN_HUT) | farbe(c, ALWIN_SCHATTEN))).sum()
        if ys.min() < 60 and ys.max() < 80:
            # unter der Krempe Haar (grau), an der Mützenwand Mützenschatten (dunkelbraun wie im Stand)
            c[t, :3] = (139, 155, 180) if hut < 0.2 * max(1, um.sum()) else ALWIN_SCHATTEN
    return c


def _maklerin_kinn(b):
    """Maklerin: Unter dem Kinn hing in Stand, Sprechen, Gehen und am Anfang von notieren ein weißer Fleck wie ein
    Bart (Sebastian 13.12.: „weißer Hintergrund am Gesicht“). Der Fleck saß zwischen
    Halslinie und einer zweiten Kinnlinie: beide weg, das Kinn hat eine geschlossene Umrisslinie.
    Der Fleck sitzt je Bild etwas anders (Atmen, Gehen): Versatz über den Abgleich der Gesichtspartie mit dem Stand."""
    ref = b.get("idle", 0)
    kopf = ref[5:31, 25:65]
    ka = kopf[..., 3] > 0
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            c = b.get(an, i)
            best = None
            for dy in range(-4, 5):
                for dx in range(-6, 7):
                    t = c[5 + dy:31 + dy, 25 + dx:65 + dx]
                    if t.shape != kopf.shape:
                        continue
                    q = np.mean(np.any(t != kopf, -1) & (ka | (t[..., 3] > 0)))
                    if best is None or q < best[0]:
                        best = (q, dy, dx)
            if best[0] > 0.25:
                continue                       # anderer Kopf (notieren, reden_pose): kein Fleck
            _, dy, dx = best
            m = np.zeros(c.shape[:2], bool)
            m[31 + dy:44 + dy, 43 + dx:58 + dx] = True
            m &= farbe(c, (255, 255, 255))
            # nur der Fleck, der bis unter das Kinn reicht; Zähne im offenen Mund bleiben
            lab, z = ndimage.label(m, np.ones((3, 3), bool))
            m = np.isin(lab, [j for j in range(1, z + 1) if np.nonzero(lab == j)[0].max() >= 37 + dy])
            m[:33 + dy, :55 + dx] = False
            if not m.any():
                continue
            # Fleck weg; die äußere Kinnlinie, die ihn umrandete, steht danach frei und geht mit weg (nur Linienpixel
            # ohne Füllnachbarn); das Kinn darüber bekommt eine Umrisslinie
            c[m] = 0
            box = np.zeros(c.shape[:2], bool)
            box[29 + dy:46 + dy, 40 + dx:62 + dx] = True
            linie = farbe(c, (24, 20, 37)) | farbe(c, (38, 43, 68))
            k3 = np.ones((3, 3), bool)
            for _ in range(3):
                fuell = (c[..., 3] > 0) & ~linie
                frei = box & linie & ~ndimage.binary_dilation(fuell, k3)
                c[frei] = 0
                linie &= ~frei
            fuell = (c[..., 3] > 0) & ~linie
            neu = box & ~(c[..., 3] > 0) & ndimage.binary_dilation(fuell & farbe(c, (232, 183, 150)), k3)
            neu &= ndimage.binary_dilation(m, k3)
            c[neu] = (24, 20, 37, 255)
            b.put(an, i, c)



# ---------------------------------------------------------------- Goblin, Toadi

def nr_922():
    """Goblin 1 reden_pose: Beide Redebilder standen 2 px höher als der Stand (Sohle breiter, Hose glatter), der Goblin
    hob sich beim ersten Wort. Jetzt stehen sie auf der Sohlenlinie von S, Schuhe und Hosensaum kommen aus S."""
    b = bogen("goblin_1")
    s = b.get("idle", 0)
    for i in range(2):
        c = schieben(b.get("reden_pose", i), 0, 2)
        c[106:, 36:86] = s[106:, 36:86]
        b.put("reden_pose", i, c)


def nr_948():
    """Toadi keuchen: Alle vier Keuchbilder standen 2 px höher und 4 px weiter links als der Stand, das Keuchen begann
    mit einem Ruck der ganzen Figur. Jetzt stehen sie auf dem Schuhpaar von S, und die rechts senkrecht abgeschnittene
    Hutkrempe läuft wie im Stand spitz aus."""
    b = bogen("toadi")
    T = {"A": (36, 33, 61), "D": (60, 79, 127)}
    for i in range(4):
        c = schieben(b.get("keuchen", i), 4, 2)
        # Die Krempe war rechts senkrecht abgeschnitten: Spitze wie im Stand bis zum Rand auslaufen lassen.
        zeilen = [y for y in range(10, 45) if c[y, 77, 3] > 0 and tuple(c[y, 77, :3]) != T["A"]]
        for y in zeilen:
            c[y, 78] = (*T["A"], 255)
        for y in zeilen[1:len(zeilen) // 2 + 1]:
            c[y, 78] = c[y, 77]
            c[y, 79] = (*T["A"], 255)
        b.put("keuchen", i, c)


# ---------------------------------------------------------------- Moderwort, Humbert

def nr_935():
    """Moderwort niesen: Nach dem Nieser (7) sprang die Figur in 8 um 9 px zur Seite, und der Stab lag am Boden, obwohl
    ihn die Szene im selben Moment zu Zeldina fliegen lässt (_stab_fliegt im Thronsaal). 8 steht jetzt am Standbein von
    7, der Stab am Boden ist weg (er ist nach 7 aus dem Bild geflogen)."""
    from scipy import ndimage
    b = bogen("moderwort")
    c = b.get("niesen", 8)
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
    for k in range(1, n + 1):
        ys, xs = np.nonzero(lab == k)
        if xs.min() > 135 and ys.min() > 190:
            c[lab == k] = 0
    b.put("niesen", 8, schieben(c, 9, 0))


def nr_930():
    """Humbert reden_pose: In 3 hielt der ausgestreckte Arm den Krug, in 4 zeigte die Hand mit dem Finger und der Krug
    saß schon an der anderen Hand vor dem Bauch. Dazwischen steht jetzt zwei Takte lang die beidhändige Haltung aus 0."""
    b = bogen("humbert")
    f = b.anim("reden_pose")["folge"]
    k = f.index(4)
    if f[k - 1] == 3:
        b.anim("reden_pose")["folge"] = f[:k] + [0, 0] + f[k:]


# ---------------------------------------------------------------- Rotkäppchen

def nr_938():
    """Rotkäppchen reden_pose: Zwischen 3 und 4 änderten sich Kopf und Hände kaum, aber der hintere Zopf schlug in 4
    waagerecht nach hinten aus und war im nächsten Bild wieder unten. In 4 liegt der hintere Zopf jetzt wie in 3 an der
    Schulter; der vordere schwingt weiter nach."""
    b = bogen("rotkaeppchen")
    c, q = b.get("reden_pose", 4), b.get("reden_pose", 3)
    c[28:50, 0:30] = q[28:50, 0:30]
    # Der hängende Zopf aus 3 (gelbe Haarpixel mit ihrem Umriss) über Hals und Kapuze legen
    rgb = q[..., :3].astype(int)
    gelb = (q[..., 3] > 0) & (rgb[..., 0] > 230) & (rgb[..., 1] > 190) & (rgb[..., 2] < 130)
    gelb[:, :20] = False
    gelb[:, 50:] = False
    gelb[:40] = False
    gelb[64:] = False
    zopf = gelb | (ndimage.binary_dilation(gelb, np.ones((3, 3), bool)) & np.all(q[..., :3] == (38, 43, 68), -1))
    c[zopf] = q[zopf]
    b.put("reden_pose", 4, c)


# ---------------------------------------------------------------- Maklerin

_MAKLERIN_OFFEN = {}


def _maklerin_notieren_reden(b):
    """Maklerin: Ihre Redegeste „notieren“ läuft mit dem Satz, der Mund stand dabei still (Sebastian 13.12.: „sie soll
    auch den Mund bewegen beim Reden“). notieren_reden sind dieselben Bilder, je einmal mit geschlossenem und einmal
    mit offenem Mund; die Folge wechselt den Mund mit jedem Takt. notieren selbst bleibt mit geschlossenem Mund für die
    stillen Warte-Gesten."""
    from stufe_c import anhaengen
    zu = [b.get("notieren", i) for i in range(b.anim("notieren")["bilder"])]
    lippe, innen = (62, 39, 49, 255), (24, 20, 37, 255)
    offen = [_MAKLERIN_OFFEN[0]]
    for i in range(1, len(zu)):
        c = zu[i].copy()
        if i in (1, 3, 4):   # Blick nach unten, Mundlinie Zeile 36 am Profil
            c[37, 57:59] = innen
            c[38, 57] = lippe
        elif i == 2:         # Hand an der Brille, Mundlinie Zeile 31
            c[32, 51:54] = innen
            c[33, 51:53] = lippe
        offen.append(c)
    b.d["animationen"]["notieren_reden"] = {"von": 0, "bilder": 0, "ms": 140, "schleife": True}
    anhaengen(b, "notieren_reden", zu + offen)
    n = len(zu)
    folge = b.anim("notieren")["folge"]
    b.anim("notieren_reden")["folge"] = [f + n if k % 2 else f for k, f in enumerate(folge)]


def _maklerin_mund_offen(kopf):
    """Sprechmund aus dem Kopf mit geschlossenem Mund: Der Gemini-Mund mit Zahnreihe und hochgezogenem Winkel wirkte wie
    Lachen (Sebastian 13.12.). Jetzt ein kleiner offener Mund am Profil, Mundwinkel gerade."""
    k = kopf.copy()
    haut, lippe, innen = (232, 183, 150, 255), (62, 39, 49, 255), (24, 20, 37, 255)
    k[30, 41] = haut
    k[30, 42:45] = lippe
    k[31, 42] = lippe
    k[31, 43:45] = innen
    k[32, 43:45] = lippe
    return k


def _maklerin_kopf(b):
    """Maklerin: Gesicht im Stand, Sprechen und Gehen neu gezeichnet (Sebastian 13.12.: „genauer zeichnen, bei notieren
    passt es“). Zwei Köpfe aus einer Gemini-Nachmalung nach dem Stand (Mund zu, Mund offen mit Zähnen): glatte
    Kinnlinie, Auge hinter runder Brille wie in notieren. Je Bild wird der Kopf über den Abgleich mit dem Stand
    versetzt (Atmen, Gehen) und der Kopf gewählt, dessen Mund dem bisherigen am nächsten ist."""
    kopf_alt = {"zu": b.get("idle", 0)[0:50, 10:80].copy(), "offen": b.get("talk_alt", 0)[0:50, 10:80].copy()}
    kopf_neu = {"zu": quelle("931_mk_kopf_zu"), "offen": _maklerin_mund_offen(quelle("931_mk_kopf_zu"))}
    ref = kopf_alt["zu"][5:31, 15:55]
    ra = ref[..., 3] > 0
    hoehe = 37
    for an, a in b.d["animationen"].items():
        if an == "reden_pose":
            continue
        for i in range(a["bilder"]):
            if an == "notieren" and i > 0:
                continue
            c = b.get(an, i)
            best = None
            for dy in range(-4, 5):
                for dx in range(-6, 7):
                    t = c[5 + dy:31 + dy, 25 + dx:65 + dx]
                    if t.shape != ref.shape:
                        continue
                    q = np.mean(np.any(t != ref, -1) & (ra | (t[..., 3] > 0)))
                    if best is None or q < best[0]:
                        best = (q, dy, dx)
            if best[0] > 0.25:
                continue
            _, dy, dx = best
            y0, x0 = max(0, dy), 10 + dx
            stueck = c[y0:hoehe + dy, x0:x0 + 70]
            mund = stueck[27 - (y0 - dy):35 - (y0 - dy), 30:50]

            def abstand(k):
                m = kopf_alt[k][27:35, 30:50]
                return np.mean(np.any(m != mund, -1))
            k = min(kopf_neu, key=abstand)
            if an == "talk":
                k = "offen" if i in (1, 2, 5) else "zu"   # Folge wechselt so etwa alle zwei Takte
            if an == "notieren":
                # Warte-Geste: Mund zu; die offene Fassung braucht notieren_reden (_maklerin_notieren_reden)
                o = c.copy()
                o[y0:hoehe + dy, x0:x0 + 70] = kopf_neu["offen"][y0 - dy:hoehe, :stueck.shape[1]]
                o[hoehe + dy:44 + dy, x0 + 33:x0 + 62] = kopf_neu["offen"][hoehe:44, 33:62]
                _MAKLERIN_OFFEN[0] = o
                k = "zu"
            c[y0:hoehe + dy, x0:x0 + 70] = kopf_neu[k][y0 - dy:hoehe, :stueck.shape[1]]
            # Kinnunterseite und Hals bis zum Kragen (rechts vom Kragen) ebenfalls aus dem neuen Kopf
            c[hoehe + dy:44 + dy, x0 + 33:x0 + 62] = kopf_neu[k][hoehe:44, 33:62]
            b.put(an, i, c)
    # Reden: eigener, grob gezeichneter Kopf mit verzerrtem Kiefer; Versatz über die Haarfläche, Mund offen
    haar = lambda x: (farbe(x, (139, 155, 180)) | farbe(x, (90, 105, 136)))[0:30]
    h0 = haar(np.pad(kopf_neu["offen"], ((0, 0), (10, 0), (0, 0)))[:, :80])
    for i in range(b.anim("reden_pose")["bilder"]):
        k = "offen" if i % 2 == 0 else "zu"       # Mund geht beim Reden auf und zu (Sebastian 13.12.)
        c = b.get("reden_pose", i)
        hc = haar(c)[:, :80]
        best = max(((np.roll(np.roll(h0, dy, 0), dx, 1) & hc).sum() / max(1, (np.roll(np.roll(h0, dy, 0), dx, 1) | hc).sum()),
                    dy, dx) for dy in range(-4, 5) for dx in range(-8, 9))
        _, dy, dx = best
        y0, x0 = max(0, dy), 10 + dx
        n = c.copy()
        n[y0:hoehe + dy, x0:x0 + 70] = kopf_neu[k][y0 - dy:hoehe, :70]
        n[hoehe + dy:41 + dy, x0 + 33:x0 + 62] = kopf_neu[k][hoehe:41, 33:62]
        # Hand oder Stift, die im alten Bild vor dem Kopfbereich lagen, bleiben vorn
        vorn = np.zeros(c.shape[:2], bool)
        vorn[:, x0 + 58:] = True
        vorn &= c[..., 3] > 0
        n[vorn] = c[vorn]
        b.put("reden_pose", i, n)


def _brett_eine_hand(s):
    """Stand der Maklerin: Den Block halten zwei Hände, die nahe von unten, die Finger der fernen liegen am rechten
    Blockrand. Hebt sie den fernen Arm (Brille, Stift), blieben diese Finger als dritte Hand am Block (Sebastian
    13.12.). Hier sind sie entfernt: Die rechte Blockkante läuft wie darüber schräg weiter bis zur Ecke auf der nahen
    Hand, die Fläche dahinter ist weißes Papier."""
    s = s.copy()
    weiss, dunkel, kante, umr = (255, 255, 255, 255), (24, 20, 37, 255), (194, 133, 105, 255), (38, 43, 68, 255)
    for y in range(69, 80):
        x0 = 148 - y          # Kante D E D B rückt je Zeile 1 px nach links (wie in Zeile 66–68)
        if y <= 77:
            for x in range(60, x0):
                p = tuple(int(v) for v in s[y, x, :3])
                if p in ((232, 183, 150), (194, 133, 105), (62, 39, 49)) or (p == (24, 20, 37) and x >= 66 and y <= 75):
                    s[y, x] = weiss
        s[y, x0], s[y, x0 + 1], s[y, x0 + 2], s[y, x0 + 3] = dunkel, kante, dunkel, umr
        s[y, x0 + 4:] = 0
    return s


def _maklerin_brett(b, an="reden_pose", i=0):
    """Maklerin Reden, Bild 0 (Sebastian 13.12.: „wirkt, als ob sie 3 Hände hätte“): Die Finger am rechten Brettrand
    waren von der Handfläche unten durch die Brettkante getrennt und lasen sich als zweite Hand. Klemmbrett und haltende
    Hand kommen jetzt aus dem Stand, am Brett ausgerichtet; der erhobene Arm mit Stift bleibt dahinter."""
    s, r = _brett_eine_hand(b.get("idle", 0)), b.get(an, i)
    weiss = lambda c: farbe(c, (255, 255, 255))
    haut = lambda c: farbe(c, (232, 183, 150)) | farbe(c, (194, 133, 105))
    umr = lambda c: farbe(c, (24, 20, 37)) | farbe(c, (38, 43, 68))
    ws, wr = weiss(s), weiss(r)
    ws[:52] = False
    wr[:52] = False
    best = None
    for dy in range(-8, 9):
        for dx in range(-12, 13):
            v = np.roll(np.roll(ws, dy, 0), dx, 1)
            q = (v & wr).sum() / (v | wr).sum()
            if best is None or q > best[0]:
                best = (q, dx, dy)
    _, dx, dy = best
    ss = schieben(s, dx, dy)
    feld = np.zeros(s.shape[:2], bool)
    feld[54:93, 55:96] = True
    kern = feld & (haut(s) | weiss(s) | farbe(s, (139, 155, 180)))
    kern[:, :54] = False
    lab, k = ndimage.label(kern, np.ones((3, 3), bool))
    gr = np.bincount(lab.ravel())
    kern = np.isin(lab, [i for i in range(1, k + 1) if gr[i] >= 12])
    teile = kern | (ndimage.binary_dilation(kern, np.ones((3, 3), bool)) & umr(s) & feld)
    ms = schieben(teile[..., None].astype(np.uint8), dx, dy)[..., 0] > 0
    n = r.copy()
    alt = haut(r) | weiss(r) | farbe(r, (139, 155, 180))
    alt[:56] = False
    alt[:, :62] = False
    n[alt | (ndimage.binary_dilation(alt, np.ones((3, 3), bool)) & umr(r))] = 0
    n[ms] = ss[ms]
    huelle = np.zeros_like(ms)
    for y in range(ms.shape[0]):
        xs = np.nonzero(ms[y])[0]
        if len(xs):
            huelle[y, xs.min():xs.max() + 1] = True
    al = n[..., 3] > 0
    loch = (ndimage.binary_fill_holes(al) | huelle) & ~al & (ss[..., 3] > 0)
    n[loch] = ss[loch]
    b.put(an, i, krumen_weg(n, 20))   # abgerissene Stiftreste unter der Hand


def nr_931():
    """Maklerin notieren: Die Stiftspitze stand 840 ms reglos auf dem Block, danach sprang die Hand für 140 ms in 0
    zurück und dann erst zur Brille. Die zweite Hälfte der Schreibpose ist jetzt ein neues Bild, in dem das Stiftende
    über der Hand nach rechts kippt (die Spitze bleibt am Block, der Stift bewegt sich beim Schreiben), und der Rücksprung über 0 vor 2 ist gestrichen."""
    from stufe_c import anhaengen
    b = bogen("maklerin")
    _maklerin_kinn(b)
    _maklerin_kopf(b)
    _maklerin_brett(b)
    # Gehen: 50 ms je Bild wirkte hektisch (Sebastian 13.12.: „runder/langsamer laufen“)
    b.anim("walk")["ms"] = 80
    # Gesicht in 1 und 2 war von graublauen Haarstrichen durchzogen (Sebastian 13.12.): Kopf neu (Gemini, nach dem
    # Stand), Körper bleibt. Bild 1 vor dem Anhängen, damit die neue Schreibpose denselben Kopf hat.
    for i, name in ((1, "931_maklerin_n1"), (2, "931_maklerin_n2")):
        c = b.get("notieren", i)
        q = quelle(name)
        c[:40] = q[:40]
        b.put("notieren", i, krumen_weg(umriss_eigen(c, b.get("notieren", 0)), 4))
    c = b.get("notieren", 1)
    # Stiftende über der Hand (frei vor dem Hintergrund) kippt um 2 px nach rechts, die Spitze bleibt in der Hand
    stift = np.zeros(c.shape[:2], bool)
    stift[55:60, 63:73] = True
    stift &= np.all(c[..., :3] == (38, 43, 68), axis=-1) & (c[..., 3] > 0)
    n = c.copy()
    n[stift] = 0
    ys, xs = np.nonzero(stift)
    n[ys, xs + 2 - (ys - 55) // 2] = c[ys, xs]
    neu = anhaengen(b, "notieren", [n])[0]
    a = b.anim("notieren")
    f = a["folge"]
    k = f.index(2)
    ein = [i for i, v in enumerate(f) if v == 1]
    for i in ein[len(ein) // 2:]:
        f[i] = neu
    if f[k - 1] == 0:
        del f[k - 1]
    a["folge"] = f
    # Notieren 2 (Brille richten): Der Block schwebte über der Hand, die unten den Stift hielt (Sebastian 13.12.).
    # Block und haltende Hand wie im Stand.
    _maklerin_brett(b, "notieren", 2)
    _maklerin_notieren_reden(b)


# ---------------------------------------------------------------- Grimmzahn

KINN_960 = 66


def nr_960():
    """Grimmzahn protest: Beim Heben des Schilds (1, 2) wurden Knie und Stiefel fast einfarbig dunkel (andere Hosenfarbe,
    keine Faltenzeichnung). Beine und Stiefel kommen jetzt in 1 und 2 aus 0; der Hosenbund darüber bekommt die
    Hosenfarbe aus 0. Gesicht und Hemd waren in 1 und 2 von dunkelblauen Flecken durchzogen und wechselten die Farbe
    (Sebastian 13.12.): Kopf und Hemd neu nach dem Stand (Gemini); in 1 bleiben erhobener Arm und Schild wie gezeichnet,
    in 2 kommt der ganze Oberkörper samt Hand am Kinn aus der Nachmalung."""
    b = bogen("grimmzahn")
    s = b.get("protest", 0)
    for i, ab in ((1, 119), (2, 124)):
        c = b.get("protest", i)
        q = quelle(f"960_grimmzahn_{i}")
        if i == 1:
            c[:ab, :80] = q[:ab, :80]
            # Oberkörper links vom erhobenen Arm (Schulter, Hemdflecken, Weste, Hüfthand) pixelgleich aus 0, 2 px
            # höher wie der Kopf (Sebastian 13.12.: Farben an Ohr, Schulter und Weste wichen ab)
            c[40:117, :80] = s[42:119, :80]
            # Kopf pixelgenau aus dem Stand (gleiche Kopfhaltung, im Bild 2 px höher)
            kopf = np.zeros(c.shape[:2], bool)
            kopf[44:81, 47:80] = True
            kopf[60:68, 40:47] = True
            kopf[70:81, :55] = False
            kopf &= (s[..., 3] > 0) & ~farbe(s, (139, 155, 180))
            ys, xs = np.nonzero(kopf)
            c[ys - 2, xs] = s[ys, xs]
            # Hand und Stiel pixelgleich aus 0 (Stiel gestreift, Fingerlinien dunkel), um 5 px nach rechts und 6 px
            # nach oben an den gestreckten Arm gesetzt (Sebastian 13.12.: Halter und Hand wechselten die Farbe)
            alt = np.zeros(c.shape[:2], bool)
            alt[55:, 99:] = True
            alt &= (c[..., 3] > 0) & ~farbe(c, (214, 198, 160)) & ~farbe(c, (234, 212, 170))
            alt[:66] &= ~ndimage.binary_dilation(farbe(c, (214, 198, 160)), np.ones((3, 3), bool))[:66]
            c[alt] = 0
            block = np.zeros(c.shape[:2], bool)
            block[63:112, 93:117] = True
            block &= s[..., 3] > 0
            ys, xs = np.nonzero(block)
            c[ys - 6, xs + 5] = s[ys, xs]
            # Schildtafel in der Farbe des Stands (war heller)
            c[farbe(c, (234, 212, 170)) & (np.arange(b.H)[:, None] < 70)] = (214, 198, 160, 255)
        else:
            c[:ab] = q[:ab]
            # Gesicht oberhalb der Hand pixelgenau aus dem Stand (Helm sitzt 2 px tiefer)
            kopf = np.zeros(c.shape[:2], bool)
            kopf[44:KINN_960, 47:80] = True
            kopf[60:68, 40:47] = True
            kopf &= (s[..., 3] > 0) & ~farbe(s, (139, 155, 180))
            ys, xs = np.nonzero(kopf)
            c[ys + 2, xs] = s[ys, xs]
        c[ab:, 34:94] = s[ab:, 34:94]
        bund = np.zeros(c.shape[:2], bool)
        bund[105:ab, 34:94] = True
        bund &= np.all(c[..., :3] == (74, 52, 48), axis=-1)
        c[bund] = (115, 62, 57, 255)
        b.put("protest", i, krumen_weg(umriss_eigen(c, s), 4))


# ---------------------------------------------------------------- Moderwort-Stab (Phase 3, Sebastian 14.12.)


def _variante_schreiben(fid, w, h, animationen):
    """Neuen Figurenbogen (Bild-Variante für CQFigur.grafik_laden) aus Einzelbildern schreiben.
    animationen: {name: (bilder, {"ms": …, "schleife": …, "folge": …})}, alle Bilder in einer Zeile."""
    import json
    from PIL import Image
    from stufe_c import R
    alle, daten = [], {}
    for name, (bilder, opt) in animationen.items():
        daten[name] = {"von": len(alle), "bilder": len(bilder), **opt}
        alle.extend(bilder)
    im = np.concatenate(alle, axis=1)
    assert im.shape == (h, w * len(alle), 4)
    Image.fromarray(im).save(R / "game/grafik/figuren" / f"{fid}.png", optimize=True)
    (R / "game/daten/figuren" / f"{fid}.json").write_text(
        json.dumps({"bild": [w, h], "animationen": daten}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def _kopf_auf(koerper, bild, zeilen, bis_x=None):
    """Kopf (Zeilen 0..zeilen, optional nur links von bis_x) aus bild auf den Körper setzen."""
    c = koerper.copy()
    x1 = bis_x if bis_x is not None else c.shape[1]
    c[:zeilen, :x1] = bild[:zeilen, :x1]
    return c


def _loeffel_kelle(c):
    """Sebastian 19.12.: „der Kochlöffel fehlt die Hälfte“. Beim Ausschneiden der Gemini-Pose ging die Kelle verloren,
    nur der Stiel blieb. Kelle am Stielende ergänzen: Ellipse in Stielrichtung (Holz hell, Mulde dunkler, Umriss wie
    der Stiel), so groß wie im Zauberbild."""
    c = c.copy()
    holz = (np.abs(c[..., :3].astype(int) - (195, 135, 90)).sum(-1) < 8) & (c[..., 3] > 0)
    holz[:, :125] = False
    holz[:105] = False
    holz[145:] = False
    ys, xs = np.nonzero(holz)
    ende = int(np.argmax(xs))
    ex, ey = float(xs[ende]), float(ys[ende])
    # Richtung aus dem Stiel: Mittel der Holzpixel zum Ende
    vx, vy = ex - xs.mean(), ey - ys.mean()
    n = max(1e-6, (vx * vx + vy * vy) ** 0.5)
    vx, vy = vx / n, vy / n
    cx, cy = ex + vx * 5.5, ey + vy * 5.5
    yy, xx = np.mgrid[0:c.shape[0], 0:c.shape[1]]
    u = (xx - cx) * vx + (yy - cy) * vy
    w = -(xx - cx) * vy + (yy - cy) * vx
    innen = (u / 6.0) ** 2 + (w / 3.6) ** 2 <= 1.0
    mulde = ((u - 0.8) / 3.6) ** 2 + ((w + 0.4) / 1.8) ** 2 <= 1.0
    rand = ndimage.binary_dilation(innen, np.ones((3, 3), bool)) & ~innen & (c[..., 3] == 0)
    c[innen] = (195, 135, 90, 255)
    c[mulde] = (150, 100, 70, 255)
    c[rand] = (24, 20, 37, 255)
    return c


def nr_90018():
    """Moderwort verliert beim Niesen den Stab an Zeldina. Bisher sprang der Stab im Stand zurück zu ihm.
    Drei Bild-Varianten (Gemini A18, Körper aus dem Bogen, Kopf und Mund aus den alten Ruhe- und Redebildern):
    moderwort_ohne_stab (bis zum Kochlöffel), moderwort_kochloeffel (ab W1_THRO_MAX_0280, zaubern mit Löffel),
    zeldina_stab (Zeldina hält den Stab im Thronsaal). Umschalten in room_thronsaal.gd und welt_1.gd."""
    m = bogen("moderwort")
    ohne, loeffel, zaubern = quelle("a18_mod_ohne"), _loeffel_kelle(quelle("a18_mod_loeffel")), quelle("a18_mod_zaubern")
    ruhe = ("idle", "talk", "talk_alt", "ruhe_gemalt")

    def mod_variante(koerper):
        anims = {}
        for an in ruhe:
            a = m.anim(an)
            opt = {k: v for k, v in a.items() if k not in ("von", "bilder")}
            anims[an] = ([_kopf_auf(koerper, m.get(an, i), 48) for i in range(a["bilder"])], opt)
        return anims

    _variante_schreiben("moderwort_ohne_stab", m.W, m.H, mod_variante(ohne))
    v = mod_variante(loeffel)
    kopf = m.get("idle", 0)
    v["zaubern"] = ([_kopf_auf(loeffel, kopf, 48), _kopf_auf(zaubern, kopf, 48)],
                    {"ms": 120, "schleife": False, "folge": [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0]})
    _variante_schreiben("moderwort_kochloeffel", m.W, m.H, v)

    z = bogen("zeldina")
    stab = quelle("a18_zel_stab")
    anims = {}
    for an in ruhe:
        a = z.anim(an)
        opt = {k: v for k, v in a.items() if k not in ("von", "bilder")}
        anims[an] = ([_kopf_auf(stab, z.get(an, i), 56, bis_x=122) for i in range(a["bilder"])], opt)
    _variante_schreiben("zeldina_stab", z.W, z.H, anims)
    # stab_fangen endet mit dem Stab vor der Brust (danach übernimmt zeldina_stab), nicht mit leerer Hand
    z.anim("stab_fangen")["folge"] = [0, 1, 1, 1, 1, 1] + [2] * 10
