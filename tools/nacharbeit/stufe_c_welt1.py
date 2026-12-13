"""Stufe C, Welt 1: Pixelkorrekturen und Zwischenbilder der Welt-1-Figuren (offene Funde ab 13.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np

from scipy import ndimage

from stufe_c import bogen, umriss_schliessen, krumen_weg, schieben  # noqa: F401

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


# ---------------------------------------------------------------- Huhn

HUHN = {"A": (38, 43, 68), "R": (115, 62, 57), "O": (190, 74, 47), "D": (215, 118, 67), "E": (228, 166, 114)}


def nr_901():
    """Huhn springen: Auch im Flug (3, 4) standen die Füße auf der untersten Bildzeile wie am Boden. Jetzt sind die
    Zehen nach hinten angewinkelt und enden einen Pixel über der Bodenlinie (das Sprite selbst steigt nicht, springen_zu
    rechnet die Höhe heraus)."""
    b = bogen("huhn")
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


def nr_917():
    """Alwin kochbuch: Der Löffel hing in 2 und 4 in der freien Hand neben dem Rock und war in 3 und 5, wenn beide Hände
    am Buch sind, verschwunden. Dort steckt er jetzt an derselben Stelle in der Schürze: Stiel und Laffe aus 2, soweit
    sie neben dem Schürzenrand liegen, der Stiel reicht bis an den Schürzenrand."""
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
        # Stiel nach links oben bis in den Schürzenrand verlängern (steckt dort im Bund)
        ys, xs = np.nonzero(setzen)
        y, x = ys.min(), xs[ys == ys.min()].min()
        while c[y - 1, x - 1, 3] == 0 and c[y - 1, x, 3] == 0:
            y, x = y - 1, x - 1
            c[y, x:x + 2] = (38, 43, 68, 255)
        b.put("kochbuch", i, c)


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

def nr_931():
    """Maklerin notieren: Die Stiftspitze stand 840 ms reglos auf dem Block, danach sprang die Hand für 140 ms in 0
    zurück und dann erst zur Brille. Die zweite Hälfte der Schreibpose ist jetzt ein neues Bild, in dem das Stiftende
    über der Hand nach rechts kippt (die Spitze bleibt am Block, der Stift bewegt sich beim Schreiben), und der Rücksprung über 0 vor 2 ist gestrichen."""
    from stufe_c import anhaengen
    b = bogen("maklerin")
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


# ---------------------------------------------------------------- Grimmzahn

def nr_960():
    """Grimmzahn protest: Beim Heben des Schilds (1, 2) wurden Knie und Stiefel fast einfarbig dunkel (andere Hosenfarbe,
    keine Faltenzeichnung). Beine und Stiefel kommen jetzt in 1 und 2 aus 0; in 2 sitzt die Weste 5 px tiefer, dort
    bekommt der Hosenbund darüber die Hosenfarbe aus 0. In 2 trennt ein dunkler Rand die erhobene Faust vom Gesicht."""
    b = bogen("grimmzahn")
    s = b.get("protest", 0)
    for i, ab in ((1, 119), (2, 124)):
        c = b.get("protest", i)
        c[ab:, 34:94] = s[ab:, 34:94]
        bund = np.zeros(c.shape[:2], bool)
        bund[105:ab, 34:94] = True
        bund &= np.all(c[..., :3] == (74, 52, 48), axis=-1)
        c[bund] = (115, 62, 57, 255)
        if i == 2:
            # Die erhobene Faust vor dem Gesicht bekommt rechts einen dunklen Rand (Knöchel gegen Wange)
            gruen = np.all(c[70:83, 66, :3] == (62, 137, 72), axis=-1)
            c[70:83, 66][gruen] = (38, 43, 68, 255)
        b.put("protest", i, c)
