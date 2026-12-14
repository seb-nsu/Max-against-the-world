"""Stufe C, Welt 3: Pixelkorrekturen, Bildfolgen und Varianten der Welt-3-Figuren (offene Funde ab 14.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
Die Hilfen hier (fest_aus, stand_palette, x_wie_stand, neue_bewegung) nutzen auch Welt 4 und das Finale.
"""
import numpy as np

from scipy import ndimage

from stufe_c import bogen, farbe, umriss_schliessen, krumen_weg, schieben, anhaengen  # noqa: F401


# ---------------------------------------------------------------- Hilfen


def kasten(h, w, x0, y0, x1, y1):
    m = np.zeros((h, w), bool)
    m[max(0, y0):y1, max(0, x0):x1] = True
    return m


def fest_aus(b, an, bilder, x0, y0, x1, y1, von=None, nur_leer=False):
    """Feststehenden Teil (Kasten) in den Bildern aus einer Vorlage übernehmen (Standard: Bild 0 derselben
    Bewegung). nur_leer: nur dort einsetzen, wo das Zielbild durchsichtig ist (Teil liegt hinter der Figur)."""
    q = b.get(*(von or (an, 0)))
    for i in bilder:
        c = b.get(an, i)
        m = kasten(b.H, b.W, x0, y0, x1, y1)
        if nur_leer:
            m &= c[..., 3] == 0
        c[m] = q[m]
        b.put(an, i, c)


def stand_palette(b, anims, bilder=None, fremd=45, von=("idle",)):
    """Jedes sichtbare Pixel der Bewegung auf die nächste Farbe der Ruhebilder bringen (wie palette_angleichen.py);
    Akzentfarben, die im Stand fehlen, bleiben."""
    ruhe = [b.get(an, i) for an in von for i in range(b.anim(an)["bilder"])]
    pal = np.unique(np.concatenate([r[r[..., 3] > 128][:, :3] for r in ruhe]), axis=0).astype(float)
    g = np.array([0.3, 0.59, 0.11]) ** 0.5
    for an in anims:
        for i in (bilder if bilder is not None else range(b.anim(an)["bilder"])):
            c = b.get(an, i)
            s = c[..., 3] > 0
            px = c[s][:, :3].astype(float)
            d = np.sqrt((((px[:, None, :] - pal[None]) * g) ** 2).sum(-1))
            k = d.argmin(1)
            neu = np.where((d.min(1) < fremd)[:, None], pal[k], px).astype(np.uint8)
            c[s, :3] = neu
            b.put(an, i, c)


def kopf_x(c, zeilen=25):
    """Mittleres x der obersten Zeilen (Kopf/Hut) einer Figur."""
    a = c[..., 3] > 0
    ys = np.nonzero(a.any(1))[0]
    xs = np.nonzero(a[ys[0]:ys[0] + zeilen])[1]
    return float(xs.mean())


def x_wie_stand(b, an, ref=("idle", 0), zeilen=25, bilder=None):
    """Alle Bilder einer Bewegung um denselben ganzen Pixelwert waagerecht verschieben, so dass der Kopf im Mittel der
    Bewegung über dem des Standbilds steht (Anfahrts- und Stoppsprung weg, die Bewegung selbst bleibt)."""
    n = b.anim(an)["bilder"]
    bs = [b.get(an, i) for i in range(n)]
    dx = int(round(kopf_x(b.get(*ref), zeilen) - np.mean([kopf_x(c, zeilen) for c in bs])))
    for i in (bilder if bilder is not None else range(n)):
        b.put(an, i, schieben(bs[i], dx, 0))
    return dx


def neue_bewegung(b, name, zellen, ms, folge=None, schleife=False):
    """Neue Bewegung mit eigenen Zellen anlegen (über anhaengen in freie Zellen)."""
    b.d["animationen"][name] = {"von": b.anim("idle")["von"], "bilder": 0, "ms": ms, "schleife": schleife}
    anhaengen(b, name, zellen)
    if folge is not None:
        b.d["animationen"][name]["folge"] = folge


def breiter(b, neu_w):
    """Zellen des Bogens auf neu_w verbreitern (mittig, der Fußpunkt bleibt, weil Figuren mittig gezeichnet werden)."""
    pad = (neu_w - b.W) // 2
    zeilen = b.im.shape[0] // b.H
    sp = b.sp
    neu = np.zeros((b.im.shape[0], sp * neu_w, 4), np.uint8)
    for k in range(sp * zeilen):
        x, y = (k % sp) * b.W, (k // sp) * b.H
        neu[y:y + b.H, (k % sp) * neu_w + pad:(k % sp) * neu_w + pad + b.W] = b.im[y:y + b.H, x:x + b.W]
    b.im = neu
    b.orig = np.zeros_like(neu)
    b.W = neu_w
    b.d["bild"][0] = neu_w
    if "spalten" in b.d:
        b.d["spalten"] = sp


def zeilen_schieben(c, x0, x1, y0, y1, dy, fuellen_mit=None):
    """Pixel im Kasten (x0..x1, y0..y1) um dy nach unten schieben; die frei werdenden Zeilen oben bekommen die Zeile
    fuellen_mit (z. B. einen Griff, der dadurch länger wird) oder werden durchsichtig."""
    n = c.copy()
    teil = c[y0:y1, x0:x1].copy()
    n[y0:y1, x0:x1] = 0
    n[y0 + dy:y1 + dy, x0:x1] = np.where(teil[..., 3:] > 0, teil, n[y0 + dy:y1 + dy, x0:x1])
    if fuellen_mit is not None:
        for y in range(y0, y0 + dy):
            n[y, x0:x1] = c[fuellen_mit, x0:x1]
    return n


# ---------------------------------------------------------------- Herr Vier


def nr_1129():
    """kopf_schuetteln: Die Kelle wackelt mit dem Kopf und hat eine graue Trennfuge. Kelle aus Bild 0."""
    b = bogen("herr_vier")
    fest_aus(b, "kopf_schuetteln", (1, 2, 3), 66, 40, 103, 72)
    # Hemdkragen bewegt sich mit dem Kopf: Kragen und Schultern (unter dem Kinn) aus Bild 0
    fest_aus(b, "kopf_schuetteln", (1, 2, 3), 10, 58, 60, 80)


def nr_1156():
    """reden_pose: dieselbe Trennfuge in Bild 3 (Bewegung läuft im Spiel nicht, trotzdem mit angeglichen)."""
    fest_aus(bogen("herr_vier"), "reden_pose", (1, 2, 3), 66, 40, 103, 72)


# ---------------------------------------------------------------- Deckert


def nr_1112():
    """stempeln: Der Stempel schwebt in Bild 2 über dem Blatt. Stempel zwei Pixel tiefer (Griff wird länger),
    zwei der fünf Halteschritte gehen an die Erholung."""
    b = bogen("deckert")
    c = b.get("stempeln", 2)
    b.put("stempeln", 2, zeilen_schieben(c, 78, 98, 102, 112, 2, fuellen_mit=102))
    b.anim("stempeln")["folge"] = [0, 0, 0, 1, 1, 2, 2, 2, 1, 1, 1, 1, 0, 0, 0, 0]


def nr_1141():
    """notieren: zu langes Warten vor und nach dem einzigen Schreibkontakt. Je zwei Halteschritte von 2 und 6 weg."""
    bogen("deckert").anim("notieren")["folge"] = [0, 0, 1, 1, 2, 2, 2, 3, 3, 4, 4, 4, 4, 4, 5, 5, 6, 6, 6, 5, 5,
                                                   0, 0, 0]


# ---------------------------------------------------------------- Schmidt


def nr_1103():
    """akte läuft bei W3_TURM_SCH_0450, wenn Schmidt schon ohne Brille ist: die Variante bekommt die Bewegung.
    Die Variante wird dafür auf die Zellbreite der Hauptfigur verbreitert (mittig, Fußpunkt bleibt)."""
    s, o = bogen("schmidt"), bogen("schmidt_ohne_brille")
    if o.W != s.W:
        breiter(o, s.W)
    a = s.anim("akte")
    neue_bewegung(o, "akte", [s.get("akte", i) for i in range(a["bilder"])], a["ms"], list(a["folge"]))
    _schmidt_mund(o)


def _schmidt_mund(o):
    """Ohne Brille fehlt in allen Bildern mit geschlossenem Mund die Mundlinie (mit Brille: Zeile 36, x 68-71,
    drei Pixel unter der Nase). Linie in der eigenen Mundfarbe nachziehen, nur auf Haut. Akte 1: Kopf gesenkt
    (Nase 3 tiefer, 4 weiter links)."""
    mund = (62, 39, 49, 255)
    stellen = [("idle", 0), ("idle", 1), ("talk", 0), ("talk", 3), ("ruhe_gemalt", 0), ("ruhe_gemalt", 1),
               ("reden_pose", 0), ("akte", 0)]
    for an, i in stellen:
        c = o.get(an, i)
        for x in range(68, 72):
            if c[36, x, 3] and int(c[36, x, :3].sum()) > 500:
                c[36, x] = mund
        o.put(an, i, c)
    c = o.get("akte", 1)
    for x in range(64, 68):
        if c[39, x, 3] and int(c[39, x, :3].sum()) > 500:
            c[39, x] = mund
    o.put("akte", 1, c)


def nr_1137():
    """brille_ab: Bild 4 hält die Brille noch, danach folgt die Variante mit leerer Hand. Die Brille verschwindet
    am Ende von 4 hinter der Jacke (Bild 4 ohne Brille als eigenes Endbild)."""
    b = bogen("schmidt")
    c = b.get("brille_ab", 4)
    # Brille (dunkle Gläser mit grünem Glanz, Bügel) rechts neben dem Hosenbein
    feld = kasten(b.H, b.W, 64, 110, b.W, 152)
    glas = feld & (farbe(c, (28, 17, 14)) | farbe(c, (116, 106, 66)) | farbe(c, (8, 1, 1)))
    c[glas] = 0
    linie = feld & (farbe(c, (38, 43, 68)) | farbe(c, (28, 7, 19)))
    stoff = (c[..., 3] > 0) & ~linie
    bei_stoff = ndimage.binary_dilation(stoff, np.ones((3, 3), bool))
    c[linie & ~bei_stoff] = 0
    zu = umriss_schliessen(c, (28, 7, 19, 255))
    c[feld] = zu[feld]
    neu = krumen_weg(c, 3)
    a = b.anim("brille_ab")
    anhaengen(b, "brille_ab", [neu])
    a["folge"] = [0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5]


# ---------------------------------------------------------------- Orakel-Oma


def nr_1140():
    """sparschwein: nach dem Anheben (2) erst wieder 1 (Schwein unten), dann das Blech."""
    bogen("orakel_oma").anim("sparschwein")["folge"] = [0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 1, 1, 0, 0]


def luecken_aus(b, an, bilder, x0, y0, x1, y1, von=None):
    """Durchsichtige oder hellgraue Fugenpixel im Kasten aus der Vorlage füllen (dort, wo die Vorlage Figur ist)."""
    q = b.get(*(von or (an, 0)))
    for i in bilder:
        c = b.get(an, i)
        rgb = c[..., :3].astype(int)
        grau = (rgb.min(-1) > 150) & (rgb.max(-1) - rgb.min(-1) < 30)
        m = kasten(b.H, b.W, x0, y0, x1, y1) & ((c[..., 3] == 0) | grau) & (q[..., 3] > 0)
        c[m] = q[m]
        b.put(an, i, c)


# ---------------------------------------------------------------- Morphaeus


def nr_1143():
    """nicken: Am Halsansatz öffnet sich in 2 und 3 eine helle Fuge durch den Kragen. Kragenpixel aus Bild 0."""
    luecken_aus(bogen("morphaeus"), "nicken", (1, 2, 3), 50, 38, 72, 47)


# ---------------------------------------------------------------- Hausmeister


def nr_1118():
    """walk: Fahrbilder stehen 2 px rechts vom Stand (Sprung beim Anfahren), der Mopp gleitet mit voller Breite über den
    Boden. Fahrbilder am Stand ausrichten, Moppkopf beim Fahren einen Pixel vom Boden lösen (Bodenstrich bleibt)."""
    b = bogen("hausmeister")
    x_wie_stand(b, "walk")
    for i in range(b.anim("walk")["bilder"]):
        c = b.get("walk", i)
        n = c.copy()
        teil = c[196:221, 90:]
        n[196:221, 90:] = 0
        n[195:220, 90:] = np.where(teil[..., 3:] > 0, teil, n[195:220, 90:])
        n[220, 90:] = 0
        n[221, 90:] = c[221, 90:]
        b.put("walk", i, n)


def nr_1121():
    """schmidt walk: Kopf und Mappe rücken beim Start um 5 px vor. Gehreihe am Kopf des Stands ausrichten
    (Schuhstellungen selbst sind ein Lauf-Neubau am PC)."""
    x_wie_stand(bogen("schmidt"), "walk")


def nr_1122():
    """morphaeus walk: Kopf rückt beim Start um 5 px vor. Gehreihe am Kopf des Stands ausrichten."""
    x_wie_stand(bogen("morphaeus"), "walk")


# ---------------------------------------------------------------- Mutti (Küchenmaschine)


def nr_1148():
    """talk, beleidigt, herunterfahren: Mit der bewegten Pose färben sich Deckenaufnahme und Konturen dunkelviolett.
    Bewegte Bilder auf die Standpalette, die feste Deckenaufnahme aus dem Stand."""
    b = bogen("mutti")
    for an, bilder in (("talk", (1,)), ("beleidigt", (1,)), ("herunterfahren", (1, 2))):
        stand_palette(b, [an], bilder)
        fest_aus(b, an, bilder, 58, 0, 135, 58, von=("idle", 0))
        # Der Rührbesen bleibt aus dem jeweiligen Bild (bewegt sich mit dem Kopf, Runde 3 auf Sebastians
        # Rückmeldung); nur sein violettes Dunkel bekommt das Dunkelbraun des Stands.
        for i in bilder:
            c = b.get(an, i)
            m = kasten(b.H, b.W, 100, 230, b.W, b.H) & farbe(c, (41, 8, 34))
            c[m] = (31, 13, 24, 255)
            b.put(an, i, c)


def nr_1149():
    """mutti_aus idle: In Bild 1 läuft eine helle Hintergrundzeile durch das obere Gelenk. Gelenk aus Bild 0, die
    Atembewegung beginnt erst unterhalb der Aufhängung."""
    fest_aus(bogen("mutti_aus"), "idle", (1,), 85, 55, 125, 93)


# ---------------------------------------------------------------- Straßenmusiker (Welt 3)


def nr_1152():
    """spielen: Ständer wandert, Farben flackern zwischen den Bildern. Ständer unter dem Keyboard aus Bild 0, alle
    Bilder auf die Standpalette (das Keyboard selbst bleibt, weil die Hände darauf liegen)."""
    b = bogen("strassenmusiker_w3")
    stand_palette(b, ["spielen"], range(1, 7))
    fest_aus(b, "spielen", range(1, 7), 62, 124, 109, 212)


def nr_1155():
    """reden_pose 1: graue Naht durch die Jackenschulter auf Kragenhöhe (Bewegung läuft im Spiel nicht)."""
    luecken_aus(bogen("strassenmusiker_w3"), "reden_pose", (1, 2), 15, 30, 75, 60)



# ---------------------------------------------------------------- Piepsi


def nr_1124():
    """fahren 1 und 2: Zwischen Gehäuse und Fahrwerk öffnet sich eine durchsichtige Fuge. Unterste Gehäusezeile mit
    der festen Radaufhängung verbinden (Pixel aus Bild 0); das Kippen am Hut bleibt."""
    b = bogen("piepsi")
    for i in (1, 2):
        c, q = b.get("fahren", i), b.get("fahren", 0)
        for y in range(52, 58):
            leer = (c[y, :, 3] == 0) & (q[y, :, 3] > 0)
            leer[:8] = False
            leer[46:] = False
            c[y, leer] = q[y, leer]
        b.put("fahren", i, c)


def nr_1128():
    """ofentuer_halten: Die Haltepose ist dunkler und gekörnt gezeichnet als der Stand. Alle drei Bilder auf die
    Standpalette (Augenlicht und Mopp brauchen eine Neuzeichnung)."""
    stand_palette(bogen("hausmeister"), ["ofentuer_halten"], fremd=60)


def nr_1113():
    """kalle tippen: Im langen Halt von Bild 2 (2,88 s) schlug Kalle keine Taste an. Neues Bild 3 = Bild 2 mit der
    tippenden Hand 1 px tiefer; im Halt wechseln 2 und 3 unregelmäßig (Anschläge), Kopf und Laptop bleiben."""
    b = bogen("kalle")
    c = b.get("tippen", 2)
    neu = c.copy()
    x0, x1, y0, y1 = 78, 96, 85, 98
    neu[y0 + 1:y1 + 1, x0:x1] = c[y0:y1, x0:x1]
    (k,) = anhaengen(b, "tippen", [neu])
    halt = [2, 2, k, 2, 2, 2, k, 2, k, 2, 2, 2, 2, k, 2, 2, k, 2, 2, 2, k, 2, 2, 2]
    b.anim("tippen")["folge"] = [0, 0, 0, 1, 1] + halt + [1, 1, 0, 0, 0]


def nr_1116():
    """bernd davonschweben: Bild 3 war eine größere, andere Zeichnung (Größenstoß). Die Drehung schließt jetzt mit
    Bild 0 (gleiche Kantenlängen), und Bernd steigt dabei stufenweise: 1 um 1 px, 2 um 2 px, 3 um 4 px."""
    b = bogen("bernd")
    c0 = b.get("davonschweben", 0)
    for i, dy in ((1, 1), (2, 2)):
        b.put("davonschweben", i, schieben(b.get("davonschweben", i), 0, -dy))
    b.put("davonschweben", 3, schieben(c0, 0, -4))
