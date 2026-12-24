"""Stufe C, Welt 3: Pixelkorrekturen, Bildfolgen und Varianten der Welt-3-Figuren (offene Funde ab 14.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
Die Hilfen hier (fest_aus, stand_palette, x_wie_stand, neue_bewegung) nutzen auch Welt 4 und das Finale.
"""
import numpy as np

from scipy import ndimage

import gif_einpassen as gif  # noqa: E402
from stufe_c import bogen, farbe, umriss_schliessen, krumen_weg, schieben, anhaengen, quelle  # noqa: F401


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


TEXTURGRENZE = 16384


def breiter(b, neu_w):
    """Zellen des Bogens auf neu_w verbreitern (mittig, der Fußpunkt bleibt, weil Figuren mittig gezeichnet werden)."""
    pad = (neu_w - b.W) // 2
    zellen = b.sp * (b.im.shape[0] // b.H)
    # Texturgrenze: passt die Zeile nicht mehr in 16384 px, weniger Spalten und dafür mehr Zeilen (sonst zeichnet die
    # Grafikkarte die Figur als schwarzen Kasten, Fund Morphäus 23.12.)
    sp = min(b.sp, TEXTURGRENZE // neu_w)
    neu = np.zeros((-(-zellen // sp) * b.H, sp * neu_w, 4), np.uint8)
    for k in range(zellen):
        x, y = (k % b.sp) * b.W, (k // b.sp) * b.H
        nx, ny = (k % sp) * neu_w + pad, (k // sp) * b.H
        neu[ny:ny + b.H, nx:nx + b.W] = b.im[y:y + b.H, x:x + b.W]
    b.im = neu
    b.sp = sp
    b.orig = np.zeros_like(neu)
    b.W = neu_w
    b.d["bild"][0] = neu_w
    if "spalten" in b.d:
        b.d["spalten"] = sp


def gemini_bild(fid, an, i, name):
    """Ein Bild der Animation durch das eingepasste Gemini-Bild ersetzen (tools/nacharbeit/stufe_c_w34_quellen.py)."""
    bogen(fid).put(an, i, quelle(name))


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


def einsetzen(c, q, x0, y0, x1, y1, nur_figur=False):
    """Kasten aus der Gemini-Quelle q (auf die Zelle eingepasst, gemini_einpassen.py) in die Zelle c übernehmen.
    nur_figur: nur deckende Pixel der Quelle setzen (der Rest der Zelle bleibt, etwa ein Arm davor)."""
    n = c.copy()
    m = kasten(c.shape[0], c.shape[1], x0, y0, x1, y1)
    if nur_figur:
        m &= q[..., 3] > 0
    n[m] = q[m]
    return krumen_weg(n, 4)


def farben_maske(c, farben):
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m |= farbe(c, f)
    return m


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


def _deckert_quelle(b, name, kopf=True):
    """Gemini-Bild (107 px breit) auf die verbreiterte Zelle setzen; Kopf (Hut bis Kinn) wie im Stand."""
    q = quelle(name)
    pad = (b.W - q.shape[1]) // 2
    q = np.pad(q, ((0, 0), (pad, b.W - q.shape[1] - pad), (0, 0)))
    if kopf:
        q[:44] = b.get("idle", 0)[:44]
    return q


def nr_1117():
    """seitschritt: Bild 1 neu (Gemini A16): der ausgestellte Schuh steht flach am Boden, der hintere Fuß bleibt
    auf seinem Platz. Der Schritt ist breiter als die Zelle, deshalb alle Zellen auf 150 px."""
    b = bogen("deckert")
    breiter(b, 150)
    q = quelle("1117_schritt")  # schon 150 px breit, hinterer Fuß auf dem Stand-Platz
    stand = b.get("idle", 0)
    # Kopf aus dem Stand, um die Verschiebung des Rumpfs versetzt (Hutkrempe als Maß)
    hut = lambda c: np.nonzero(c[20, :, 3] > 0)[0]  # noqa: E731
    dx = int(round(hut(q).mean() - hut(stand).mean()))
    q[:44] = np.roll(stand[:44], dx, 1)
    b.put("seitschritt", 1, q)


def nr_1141():
    """notieren: dieselbe Handverteilung durchgehend (Block in der fernen Hand, Stift in der nahen): Stand →
    Stift gehoben → zweimal Schreiben am Block (Gemini A16, Stift zwei Pixel weiter) → zurück. Weniger Warten."""
    b = bogen("deckert")
    t, s1, s2 = anhaengen(b, "notieren", [_deckert_quelle(b, "1142_stift_tief"),
                                          _deckert_quelle(b, "1141_schreiben_1", kopf=False),
                                          _deckert_quelle(b, "1141_schreiben_2", kopf=False)])
    b.anim("notieren")["folge"] = [0, 0, t, t, s1, s1, s2, s2, s1, s1, s2, s2, s1, s1, t, t, 0, 0]


def nr_1142():
    """rede_geste: deutlich sichtbare Geste: 1 Stift gehoben, 2 Stift vor dem Gesicht. Der Block bleibt in der
    fernen Hand (aus dem Stand unter die Stifthand gesetzt)."""
    b = bogen("deckert")
    pad = (b.W - 107) // 2
    b.put("rede_geste", 1, _deckert_quelle(b, "1142_stift_tief"))
    h = _deckert_quelle(b, "1142_stift_hoch")
    stand = b.get("idle", 0)
    y0, y1, x0, x1 = 70, 93, 72 + pad, 96 + pad
    box, ziel = stand[y0:y1, x0:x1], h[y0:y1, x0:x1]
    schutz = np.zeros(ziel.shape[:2], bool)
    schutz[:81 - y0, :87 + pad - x0] = ziel[:81 - y0, :87 + pad - x0, 3] > 0  # Stifthand bleibt vorn
    m = (box[..., 3] > 0) & ~schutz
    ziel[m] = box[m]
    b.put("rede_geste", 2, h)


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
    for k in (1, 2, 3, 4):  # Runde 6: Gemini C9, ganzer Posenbogen (Mappe bleibt, genau zwei Arme)
        b.put("brille_ab", k, quelle(f"c9_brille_{k}"))
    _schmidt_runde6(b)


def _schmidt_runde6(b):
    """Sebastian 19.12. 15:12: „drei Arme einmal, der grüne Ordner nur noch zur Hälfte“. Die Schattenfarbe der Hand
    an der Brille war beim Einpassen auf das Rosa der Hausschuhe gefallen und las sich als zweite Hand: oberhalb der
    Schuhe Rosa → Hautschatten. In 4 und 5 hängt der nahe Arm wieder wie im Stand: das Bild ist der Stand ohne Brille
    (Mappe ganz), in 4 hängt die Brille noch an den Fingern."""
    stand = b.get("idle", 0)
    for k in range(1, b.anim("brille_ab")["bilder"]):
        c = b.get("brille_ab", k)
        oben = np.zeros(c.shape[:2], bool)
        oben[:150] = True
        c[oben & farbe(c, (227, 135, 174))] = (189, 127, 138, 255)
        if k >= 5:                       # Arm hängt: Stand ohne Brille (4 ist Gemini C9 mit Brille in der Hand)
            brille = farbe(c, (28, 17, 14)) | farbe(c, (116, 106, 66)) | farbe(c, (8, 1, 1)) | farbe(c, (35, 43, 34))
            brille &= kasten(b.H, b.W, 64, 100, b.W, 152)
            o = bogen("schmidt_ohne_brille").get("idle", 0)
            n = np.zeros_like(c)
            # Fassung ohne Brille ist hier noch schmaler (66 px): auf die Zelle legen, wo Beine und Mappe passen
            h_ = min(o.shape[0], b.H)
            best = None
            for dx in range(0, b.W - o.shape[1] + 1):
                t = np.zeros_like(c)
                t[:h_, dx:dx + o.shape[1]] = o[:h_]
                f = (np.abs(t[100:].astype(int) - stand[100:].astype(int)).sum(-1) > 0).sum()
                if best is None or f < best[0]:
                    best = (f, t)
            n = best[1]
            n[brille] = c[brille]
            c = n
        b.put("brille_ab", k, c)


# ---------------------------------------------------------------- Orakel-Oma


def nr_1140():
    """sparschwein: das Blech wird nicht mehr zum Schwein. Gemini A17: Blech weg, leere Handschuhe (P1), Griff in
    die Schürzentasche (P2), Schwein herausziehen (P3), dann die alten Bilder 1 und 2. Kopf überall aus dem Stand.
    Am Ende wieder leere Handschuhe, dann das Blech (wie im Stand)."""
    b = bogen("orakel_oma")
    stand = b.get("idle", 0)

    def kopf(c):
        c[:54] = stand[:54]
        c[54:72, :86] = stand[54:72, :86]  # Kinn und Hals (rechts davon können Hände und Schwein sein)
        return c

    neu = [kopf(quelle(f"1140_schwein_{k}").copy()) for k in (1, 2, 3)]
    for i in (1, 2):
        b.put("sparschwein", i, kopf(b.get("sparschwein", i)))
    p1, p2, p3 = anhaengen(b, "sparschwein", neu)
    b.anim("sparschwein")["folge"] = [0, 0, p1, p1, p2, p2, p3, p3, 1, 1, 2, 2, 2, 2, 2, 1, 1, p1, p1, 0, 0]
    _oma_tasche(b, p1, p2, (p3, 1, 2))
    _oma_blech_auf_herd(b)


def _oma_blech_auf_herd(b, x0=110, y_vorn=103, breite=28, tiefe=5):
    """Thread „Restliche Grafik“ (20.12., offen aus Runde 6): Das Blech verschwand beim Sparschwein-Griff. Sie
    stellt es auf die vordere Herdplatte rechts neben sich (Hintergrund Küche Orakel, Herdkante y 222 im Raum = 103
    im Bogen bei Figur-Position 78/322) und nimmt es am Ende wieder auf. Flach liegendes Blech in den Farben des
    Stand-Blechs, geschert wie die Herdplatte (hinten nach rechts), nur in durchsichtige Pixel (Hände und Schwein
    davor). In allen Bildern außer 0 (dort hält sie es)."""
    u, d, t, g, h = (38, 43, 68), (31, 24, 27), (13, 11, 19), (147, 140, 149), (180, 173, 190)
    p = {}
    oben = y_vorn - 2 - tiefe
    for y in range(oben, y_vorn - 1):
        xa = x0 + (y_vorn - 2 - y) // 2
        xb = xa + breite
        for x in range(xa - 1, xb + 2):
            p[(y, x)] = u if (y == oben or x in (xa - 1, xb + 1)) else g if (y == oben + 1 or x in (xa, xb)) else d
    for y in (y_vorn - 1, y_vorn):
        for x in range(x0 - 1, x0 + breite + 2):
            p[(y, x)] = t if (y == y_vorn - 1 and x0 <= x <= x0 + breite) else u
    for dy, dx in ((3, 8), (3, 9), (4, 17), (4, 18), (3, 24)):
        p[(oben + dy, x0 + dx)] = h
    a = b.anim("sparschwein")
    for i in range(1, a["bilder"]):
        c = b.get("sparschwein", i)
        for (y, x), f in p.items():
            if x < b.W and c[y, x, 3] == 0:
                c[y, x] = (*f, 255)
        b.put("sparschwein", i, c)


def _oma_tasche(b, vorher, griff, nachher, x0=60, x1=77, y0=120, y1=132):
    """Runde 6 (Sebastian 19.12. „das Sparschwein nimmt sie irgendwoher oder kommt das aus ihrer Tasche?“): eine
    Schürzentasche, die in allen Bildern der Bewegung gleich sitzt. Vor dem Griff wölbt sie sich (Schwein drin),
    beim Griff stecken die Finger in der Tasche (Taschenrand vor den Fingern), danach ist sie flach. Gemalt nur auf
    Schürzenweiß, Hände und Schwein bleiben davor."""
    weiss, hell2, rand = (0xe8, 0xf2, 0xf6), (0xdc, 0xe2, 0xe6), (0xb4, 0xad, 0xbe)

    def schuerze(c):
        return (c[..., :3] == weiss).all(-1) | (c[..., :3] == hell2).all(-1)

    def malen(c, beule=False, hand_rein=False):
        c = c.copy()
        if hand_rein:
            innen = c[y0 + 1:y1, x0 + 1:x1]
            innen[innen[..., 3] > 0] = (*weiss, 255)
        sch = schuerze(c)
        pts = [(y0, x) for x in range(x0, x1 + 1)]
        pts += [(y, x) for y in range(y0, y1 - 1) for x in (x0, x1)]
        pts += [(y1 - 1, x0 + 1), (y1 - 1, x1 - 1), (y1, x0 + 2), (y1, x1 - 2)]
        pts += [(y1 + 1, x) for x in range(x0 + 3, x1 - 2)]
        for y, x in pts:
            if sch[y, x] or (hand_rein and y == y0):
                c[y, x] = (*rand, 255)
        if beule:
            for y in range(y0 + 2, y1):
                for x in range(x0 + 2, x1 - 1):
                    if ((x - (x0 + x1) / 2) / 6.5) ** 2 + ((y - (y0 + y1) / 2 - 1) / 4.5) ** 2 < 1 and sch[y, x]:
                        c[y, x] = (*hell2, 255)
            for x in range(x0 + 4, x1 - 3):
                if sch[y0 + 1, x]:
                    c[y0 + 1, x] = (*hell2, 255)
        return c

    an = "sparschwein"
    (flach,) = anhaengen(b, an, [malen(b.get(an, vorher))])  # nach der Übergabe: leere Handschuhe, Tasche flach
    folge = b.anim(an)["folge"]
    ende = max(i for i, k in enumerate(folge) if k == griff)
    b.anim(an)["folge"] = [flach if (k == vorher and i > ende) else k for i, k in enumerate(folge)]
    b.put(an, vorher, malen(b.get(an, vorher), beule=True))
    b.put(an, griff, malen(b.get(an, griff), hand_rein=True))
    for i in nachher:
        b.put(an, i, malen(b.get(an, i)))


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
    _morphaeus_nicken()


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


def _schmidt_magenta_rand_weg(c):
    """Magenta-Saum des GIF-Hintergrunds am Außenrand schälen (höchstens 3 Lagen). Pantoffel-Rosa bleibt: Saum hat
    kaum Grün (g < 0,55 r), Rosa und Mauve liegen darüber."""
    for _ in range(3):
        r, g, b = (c[..., k].astype(int) for k in range(3))
        m = c[..., 3] > 0
        rand = m & ndimage.binary_dilation(~m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
        weg = rand & (g < 0.55 * r) & (b > 0.55 * r) & (r > 90)
        if not weg.any():
            break
        c[weg] = 0


def _schmidt_entsprenkeln(c, ab):
    """Einzelne Fremdpixel in den Pantoffeln (weniger als zwei gleiche Nachbarn) bekommen die häufigste Farbe ihrer
    Nachbarn, wenn die mindestens dreimal vorkommt."""
    from collections import Counter
    alt = c.copy()
    for y in range(ab, c.shape[0] - 1):
        for x in range(1, c.shape[1] - 1):
            if alt[y, x, 3] == 0:
                continue
            nb = [tuple(alt[y + dy, x + dx]) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx]
            if sum(n == tuple(alt[y, x]) for n in nb) >= 2:
                continue
            farbig = [n for n in nb if n[3] > 0]
            if len(farbig) >= 6:
                best, anz = Counter(farbig).most_common(1)[0]
                if anz >= 3:
                    c[y, x] = best


def _schmidt_pantoffel_rosa(c):
    """Das GIF malt die Pantoffeln mauve; Schmidts Stand hat kräftiges Rosa (Sebastian 20.12. 14:08). Rosa-violette
    Pixel ab Zeile 175 nach Helligkeit auf die drei Pantoffeltöne des Stands."""
    z = c[175:]
    r, g, b = (z[..., k].astype(int) for k in range(3))
    rosa = (z[..., 3] > 0) & (b > g) & (r > g + 20)
    hell = 0.3 * r + 0.59 * g + 0.11 * b
    for unten, farbe in ((135, (227, 135, 174)), (80, (176, 88, 140)), (-1, (28, 7, 19))):
        sel = rosa & (hell >= unten)
        z[sel, :3] = farbe
        rosa &= ~sel
    _schmidt_hautpantoffel(c)


def _schmidt_hautpantoffel(c):
    """In einigen GIF-Bildern ist ein Pantoffel ganz oder halb hautfarben (Sebastian 14:12). Im Stand ist nur die Ferse
    hinten Haut (gut 10 px breit), davor Rosa. Je Fuß mit mindestens 45 Hautpixeln: je Zeile die hinteren 10 Pixel und die zwei Zeilen direkt
    unter dem Hosensaum bleiben Haut, der Rest wird Pantoffel-Rosa (hell bzw. Schatten nach Helligkeit)."""
    kreuz = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    z = c[178:]
    r, g, b = (z[..., k].astype(int) for k in range(3))
    da = z[..., 3] > 0
    haut = da & (r > 200) & (g > 150) & (b < g)
    hose = da & (r > g) & (g > b) & (r < 200) & (r > 60)
    saum = np.zeros_like(hose)
    saum[1:] |= hose[:-1]
    saum[2:] |= hose[:-2]
    hell = 0.3 * r + 0.59 * g + 0.11 * b
    xx = np.arange(z.shape[1])[None, :]
    rosa = da & (b > g) & (r > g + 20)
    fuss = ndimage.binary_closing(haut | rosa, np.ones((3, 3))) & da     # Schattenlinien im Pantoffel überbrücken
    lab, n = ndimage.label(fuss, kreuz)
    for k in range(1, n + 1):
        mm = (lab == k)
        if (mm & haut).sum() < 45:
            continue
        ys, xs = np.nonzero(mm)
        x0 = np.full(z.shape[0], 10 ** 6)
        np.minimum.at(x0, ys, xs)
        sel = mm & haut & (xx >= x0[:, None] + 10) & ~saum
        z[sel & (hell >= 170), :3] = (227, 135, 174)
        z[sel & (hell < 170), :3] = (176, 88, 140)


def _schmidt_loecher_zu(c):
    """Unterhalb des Sakkos: eingeschlossene Löcher bis 3 px mit der häufigsten Nachbarfarbe füllen, Krümel unter 4 px weg."""
    from collections import Counter
    m = c[..., 3] > 0
    loch = ndimage.binary_fill_holes(m) & ~m
    loch[:SCHMIDT_HOSE - 8] = False
    lab, n = ndimage.label(loch)
    for k, gr in enumerate(ndimage.sum(loch, lab, range(1, n + 1)), 1):
        if gr > 3:                                   # größere Lücken (zwischen den Beinen) sind gezeichnet
            loch[lab == k] = False
    for y, x in zip(*np.nonzero(loch)):
        nb = [tuple(c[yy, xx]) for yy in (y - 1, y, y + 1) for xx in (x - 1, x, x + 1)
              if 0 <= yy < c.shape[0] and 0 <= xx < c.shape[1] and c[yy, xx, 3] > 0]
        if nb:
            c[y, x] = Counter(nb).most_common(1)[0][0]
    z = c[SCHMIDT_HOSE:]
    lab, n = ndimage.label(z[..., 3] > 0, np.ones((3, 3)))
    for k, gr in enumerate(ndimage.sum(z[..., 3] > 0, lab, range(1, n + 1)), 1):
        if gr < 4:
            z[lab == k] = 0


def nr_91121():
    """1121 schmidt walk: Schuhe sprangen (Kontaktschuh 3 → 4 um 10 statt 7 px), in 5 deckte der helle Pantoffel
    den dunklen fast ganz. Beine und Pantoffeln aus Sebastians Gemini-Chat-GIF (20.12. 12:40) so, wie das GIF sie
    zeichnet (Sebastian 13:38: „so schöne GIF mit Hose und Pantoffeln“): kein Umfärben auf die Stand-Palette, nur
    Magenta-Saum weg, Sprenkel in den Pantoffeln glätten, Kontur wie der Stand. Oberkörper mit Mappe aus dem Stand
    (im GIF wandert die Mappe zwischen vorn und hinten). Das GIF wiederholt sich nach 17 Bildern. Läuft nach nr_1121."""
    b = bogen("schmidt")
    stand = b.get("idle", 0)
    rf = gif.randfarbe(stand)
    q = gif.streifen("r4_schmidt", b.W)
    neu = []
    for i in range(3, 20):
        g = q[i].copy()
        _schmidt_magenta_rand_weg(g)
        g = gif.kleinteile_weg(g, 4)
        _schmidt_entsprenkeln(g, 178)
        _schmidt_pantoffel_rosa(g)
        g = gif.saum(g, rf, np.ones(g.shape[:2], bool))
        c = stand.copy()
        c[SCHMIDT_HOSE:] = g[SCHMIDT_HOSE:]
        oben = slice(SCHMIDT_HOSE - 8, SCHMIDT_HOSE)   # Beinansatz: wo der Stand leer ist, das GIF-Bein
        r, gg, bl = (g[oben][..., k].astype(int) for k in range(3))
        frei = (c[oben][..., 3] == 0) & (g[oben][..., 3] > 0) & (r > gg) & (gg > bl) & (r < 200)
        unter = g[SCHMIDT_HOSE, :, 3] > 0            # nur, was nach unten am Bein hängt (sonst Sakko-Krümel)
        for zy in range(frei.shape[0] - 1, -1, -1):
            frei[zy] &= unter | np.roll(unter, 1) | np.roll(unter, -1)
            unter = frei[zy] | ((c[SCHMIDT_HOSE - 8 + zy, :, 3] > 0) & unter)
        c[oben][frei] = g[oben][frei]
        _schmidt_loecher_zu(c)
        neu.append(c)
    a = b.anim("walk")
    alt_n = a["bilder"]
    anhaengen(b, "walk", neu)
    leer = np.zeros_like(neu[0])
    for i in range(alt_n + len(neu)):
        b.put("walk", i, neu[i] if i < len(neu) else leer)
    a["bilder"] = len(neu)


SCHMIDT_HOSE = 130   # ab hier Beine aus dem GIF, darüber Sakko, Mappe und Hosenbund aus dem Stand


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
    # Runde 7 (Sebastian 19.12. „Mutti beleidigt: stimmt der Schneebesen noch nicht“): Im gemalten Bild 1 hing der
    # Besen verschmiert vor der Schürze, der Schaft fehlte. Bild 1 neu (Gemini R5 aus dem Stand: Auge zum Schlitz
    # verengt, Kopf leicht weggedreht, Besen samt Schaft wie im Stand).
    b.put("beleidigt", 1, krumen_weg(quelle("r7_mutti"), 3))
    fest_aus(b, "beleidigt", (1,), 58, 0, 135, 58, von=("idle", 0))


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
    _hausmeister_tuer()


def _hausmeister_tuer():
    """Runde 6 (Sebastian 19.12. „das Gesicht wird bei manchen Bildern getrennt“): Der Kopf aus dem Stand saß über
    dem vorgebeugten Rumpf mit Spalt, Augenlicht und Gitter waren angeschnitten. Jetzt alle drei Bilder aus einem
    Gemini-Posenbogen (C11): Kopf auf dem Hals, Mopp lehnt in allen Bildern an der Hüfte, 1 mit Dampf."""
    b = bogen("hausmeister")
    for i in range(3):
        b.put("ofentuer_halten", i, krumen_weg(quelle(f"c11_ofentuer_{i}").copy(), 4))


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


# ---------------------------------------------------------------- Gemini 19.12. (Aufträge A/B, Rohbilder am PC unter
# assets/max/generiert/gemini/welt-3/stufe-c-2026-12-19, Quellen aus stufe_c_w34_quellen.py)


def nr_1144():
    """Morphaeus leere_hand (A5): In 2 war das Schild verschwunden. Jetzt hält die hängende ferne Hand es am Rand
    (Gemini-Nachmalung, ab Brusthöhe eingesetzt, Kopf bleibt)."""
    b = bogen("morphaeus")
    b.put("leere_hand", 2, einsetzen(b.get("leere_hand", 2), quelle("1144_leere_hand_schild"), 0, 105, b.W, b.H))


def _morphaeus_nicken():
    """Morphaeus nicken (A5): Im tiefsten Bild 3 neigt sich der Kopf jetzt nach vorn unten (Kinn und Bart tiefer, Kragen
    unter dem Kinn geschlossen); nur Kopf und Kragen aus der Gemini-Nachmalung."""
    b = bogen("morphaeus")
    b.put("nicken", 3, einsetzen(b.get("nicken", 3), quelle("1143_nicken_3"), 0, 0, b.W, 63))
    # Runde 6 (Sebastian 19.12. „wirkt sehr hart, weicher und nicht so stark“): tiefstes Bild ist jetzt das halbe
    # Nicken (Gemini C3, Kopf und Kragen), das tiefe Bild 3 fällt weg; etwas langsamer und mit kurzem Halt unten.
    (halb,) = anhaengen(b, "nicken", [einsetzen(b.get("nicken", 2), quelle("c3_nicken_halb"), 0, 0, b.W, 63)])
    b.anim("nicken")["folge"] = [0, 1, 2, halb, halb, 2, 1, 0, 0]
    b.anim("nicken")["ms"] = 130


def nr_1139():
    """Orakel-Oma (A6): Bei stirn und zum_regal verschwand das Blech, sobald eine Hand frei wurde. Jetzt hält die ferne
    Hand es an der Hüfte (Gemini-Pose „Stirn wischen, Blech in der fernen Hand“, ab der Hüfte eingesetzt, der
    gehobene Arm bleibt). Beim Ofen schiebt sie es hinein, bei haende_falten bleibt es wie bisher abgestellt."""
    b = bogen("orakel_oma")
    q = quelle("1139_stirn")
    for an in ("stirn", "zum_regal"):
        for i in (1, 2):
            b.put(an, i, einsetzen(b.get(an, i), q, 0, 88, b.W, b.H))


def nr_1136():
    """Kalle lachen (A7): In 2 (Augen zu) fehlte die runde Brille. Kopf aus der Gemini-Nachmalung mit Brille vor den
    geschlossenen Augen."""
    b = bogen("kalle")
    b.put("lachen", 2, einsetzen(b.get("lachen", 2), quelle("1136_lachen_brille"), 0, 0, b.W, 38))



# ---------------------------------------------------------------- Priorität B (Gemini 19.12.)


def nr_1108():
    """Max-Ente watscheln 2: der andere Schuh vorn und tiefer (bisher standen die Schuhe in 1, 3, 4 wie im Stand
    und nur ein Fuß ging nach vorn)."""
    gemini_bild("max_ente", "watscheln", 2, "b1108_watscheln_2")
    _ente_watscheln(bogen("max_ente"))


def _verschoben(c, dx, dy):
    o = np.zeros_like(c)
    h, w = c.shape[:2]
    o[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = c[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
    return o


def _ente_auge(b):
    """Sebastian 19.12. 22:15 „das rechte Auge könnte noch bisschen offener sein“, 22:41 „immer noch halb
    geschlossen“: Lid eine Reihe höher (Zeile 27), Weiß in den Zeilen 28–30, Pupille vorn bei x 36. In jedem Bild, in dem das Auge wie im Stand liegt (bis 2 px Versatz)."""
    st = b.get("idle", 0)
    muster = st[27:32, 31:39].copy()
    weiss = (0xFC, 0xFB, 0xFC, 255)
    lid = (0x03, 0x02, 0x01, 255)
    pupille = (0x0F, 0x12, 0x17, 255)
    gesehen = set()
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            if (a["von"] + i) in gesehen:
                continue
            gesehen.add(a["von"] + i)
            c = b.get(an, i)
            for dy in (0, -1, 1, -2, 2):
                for dx in (0, -1, 1, -2, 2):
                    if np.array_equal(c[27 + dy:32 + dy, 31 + dx:39 + dx], muster):
                        y, x = 27 + dy, 31 + dx
                        c[y, x + 1:x + 7] = lid           # Lid eine Reihe höher (war Zeile 28)
                        c[y + 1, x + 1] = lid
                        c[y + 1, x + 6] = lid
                        c[y + 1, x + 2:x + 6] = weiss     # Zeilen 28–30 weiß: Auge drei Reihen offen
                        c[y + 2, x + 2:x + 5] = weiss
                        c[y + 3, x + 3:x + 5] = weiss
                        c[y + 2:y + 4, x + 5] = pupille   # Pupille vorn (Blick nach rechts)
                        b.put(an, i, c)
                        break
                else:
                    continue
                break


def _ente_watscheln(b):
    """Max-Ente watscheln. Runden 6–10 (Schuhe aus dem Stand an gezeichneten Beinen) passten nicht an den Körper.
    Runde 11 (Sebastian 19.12. 20:22, Karte „Du machst GIFs im Gemini-Chat“): Beine und Schuhe aus Sebastians
    Gemini-GIF (quellen/stufe_c/r11_ente_watscheln.png, gif_einpassen.py). Ab Zeile 93 (unter dem Pulloversaum)
    das GIF, darüber der Stand; Außenkante in der Konturfarbe. Sebastian 21:20/21:47 „es hört mitten im Gang auf“,
    „Versatz“: Das GIF schließt nach 30 Bildern nicht sauber an. Jetzt GIF-Bilder 9–24 (zwei Schritte, Bild 25 gleicht
    Bild 9), 100 ms."""
    an = "watscheln"
    _ente_auge(b)
    st = b.get("idle", 0)
    rf = gif.randfarbe(st)
    zeile = np.arange(b.H)[:, None]
    neu = []
    q = gif.streifen("r11_ente_watscheln", b.W)
    oben0 = q[0][40:92, :, 3] > 0
    for g in q[9:25]:
        # Sebastian 21:47 „mitten im Gang ein Versatz“: Das GIF wippt den Körper um ±1 px, die Beine kamen mit, der
        # Stand-Körper nicht. Jetzt wippt der Stand-Körper mit (Versatz aus dem Vergleich der Pulloverfläche).
        o = g[40:92, :, 3] > 0
        dy = min(((oben0[max(0, -d):52 - max(0, d)] ^ o[max(0, d):52 - max(0, -d)]).sum(), d) for d in range(-3, 4))[1]
        c = _verschoben(st, 0, dy)
        c[93:] = g[93:]
        c = gif.kleinteile_weg(c, 6)
        neu.append(gif.saum(c, rf, zeile >= 93))
    if b.anim(an)["bilder"] < len(neu):
        anhaengen(b, an, [np.zeros_like(st)] * (len(neu) - b.anim(an)["bilder"]))
    for i, c in enumerate(neu):
        b.put(an, i, c)
    b.anim(an)["folge"] = list(range(len(neu)))
    b.anim(an)["ms"] = 100


def nr_1130():
    """Herr Vier schale_hinstellen: die Schale bleibt stehen, die Finger ziehen weg (neues Bild nach 2), dann
    zurück in den Stand statt die Schale wieder mitzunehmen."""
    b = bogen("herr_vier")
    (los,) = anhaengen(b, "schale_hinstellen", [quelle("b1130_schale_2")])
    b.anim("schale_hinstellen")["folge"] = [0, 0, 0, 1, 1, 2, 2, 2, los, los, los, los, 0, 0, 0, 0]


def nr_1132():
    """Herr Vier glueckskeks 2: Hände getrennt, zwei Kekshälften mit ockerfarbener Kante."""
    gemini_bild("herr_vier", "glueckskeks", 2, "b1132_keks_2")


def nr_1135():
    """Kalle kabel 4: Schuhe wie im Stand (Bild 4 war barfuß), das Kabelende bleibt am Boden liegen."""
    gemini_bild("kalle", "kabel", 4, "b1135_kabel_4")


def nr_1150():
    """Opa-Hologramm flehen 1: Hände auf Kinnhöhe (Zwischenstufe zwischen Brust in 0 und Augenhöhe in 2)."""
    gemini_bild("opa_hologramm", "flehen", 1, "b1150_flehen_1")


def nr_1151():
    """Piepsi drucken 3: das Blatt hat sich gelöst und fällt tiefer, statt am Schlitz zu hängen und zu verschwinden."""
    gemini_bild("piepsi", "drucken", 3, "b1151_drucken_3")


def _kopf_rein(koerper, kopf, zeilen, bis_x):
    """Kopf (Zeilen 0..zeilen, links von bis_x) aus dem alten Bild auf ein Gemini-Bild setzen."""
    c = koerper.copy()
    c[:zeilen, :bis_x] = kopf[:zeilen, :bis_x]
    return c


def nr_1161():
    """Schmidt ohne Brille reden_pose: sichtbare Gesten mit dem freien Arm wie Schmidts rede_geste (Gemini B7:
    Hand offen, Zeigefinger), Kopf und Mund aus den alten Bildern. Die dritte Gemini-Pose ragt aus der Zelle."""
    b = bogen("schmidt_ohne_brille")
    alt = [b.get("reden_pose", i) for i in range(4)]
    g1, g2 = quelle("b1161_geste_1"), quelle("b1161_geste_2")
    b.put("reden_pose", 1, _kopf_rein(g1, alt[1], 46, 78))
    b.put("reden_pose", 2, _kopf_rein(g2, alt[2], 46, 78))
    b.put("reden_pose", 3, _kopf_rein(g1, alt[3], 46, 78))
    b.anim("reden_pose")["folge"] = [0, 0, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 0, 0]
    # Sebastian 19.12.: „die pinken Schuhe verfärben sich“: Beine stehen still, Hosensaum und Schuhe aus Bild 0
    fest_aus(b, "reden_pose", (1, 2, 3), 0, 150, b.W, b.H)


def rig_gang(fid, anim, aenderung, nachher=None):
    """Gang neu aus dem Lauf-Rig mit geänderter Konfiguration (Nr 1119, 1358, 1362). Das Rig wird mit der
    Konfiguration im Repo („alt“) und mit „aenderung“ („neu“) gebaut. Je Spielbild wird das alte Rig-Bild über den
    Oberkörper (Kopf und Rumpf ändern sich nicht) auf die Zelle gelegt. Ohne „nachher“ werden nur die Pixel ersetzt,
    in denen sich alt und neu unterscheiden; spätere Pixelkorrekturen am Spielbild bleiben so erhalten. Mit
    „nachher(bild, zelle_alt)“ wird das neue Bild ganz eingesetzt und danach so nachbearbeitet wie damals das alte
    (Oma: angehoben und gestreckt, Nr 1364); die Unterkante des alten Spielbilds dient dann als Bezug."""
    import json
    import subprocess
    import sys
    import tempfile
    from pathlib import Path
    from PIL import Image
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

    def oben(a, n_=60):
        m = a[..., 3] > 0
        y0 = int(np.nonzero(m.any(1))[0].min())
        xs = np.nonzero(m[y0:y0 + n_].any(0))[0]
        return y0, int(xs.min())

    def setzen(q, dy, dx, H, W):
        z = np.zeros((H, W, 4), np.uint8)
        ys, xs = np.nonzero(q[..., 3] > 0)
        ok = (ys + dy >= 0) & (ys + dy < H) & (xs + dx >= 0) & (xs + dx < W)
        z[ys[ok] + dy, xs[ok] + dx] = q[ys[ok], xs[ok]]
        return z

    for i in range(b.anim(anim)["bilder"]):
        c = b.get(anim, i)
        a = alt[i]
        if nachher is None:
            (cy, cx), (ay, ax) = oben(c), oben(a)
            dy, dx = cy - ay, cx - ax
        else:
            unten_c = int(np.nonzero(c[..., 3].any(1))[0].max())
            unten_a = int(np.nonzero(a[..., 3].any(1))[0].max())
            dy = unten_c - unten_a
            mc, ma = c[..., 3] > 0, a[..., 3] > 0
            dx = int(np.nonzero(mc[:unten_c - 60].any(0))[0].min()) - int(np.nonzero(ma[:unten_a - 60].any(0))[0].min())
        A, N = setzen(a, dy, dx, b.H, b.W), setzen(neu[i], dy, dx, b.H, b.W)
        if nachher is None:
            # Kontrolle: das alte Rig-Bild muss fast deckungsgleich auf dem Spielbild liegen
            abw = (np.abs(A.astype(int) - c.astype(int)).sum(-1) > 0).sum()
            assert abw < 200, f"{fid}.{anim} Bild {i}: altes Rig passt nicht ({abw} px)"
            d = (A != N).any(-1)
            n = c.copy()
            n[d] = N[d]
        else:
            n = nachher(N, c)
        b.put(anim, i, n)


def nr_1119():
    """Klon, Gang. Runden 7–10 (Lauf-Rig mit Pantoffeln aus dem Stand, Bügelfalten weg, abrollen) wirkten klobig.
    Runde 11 (Sebastian 19.12. 20:22, Karte „Du machst GIFs im Gemini-Chat“): Beine aus Sebastians Gemini-GIF
    (quellen/stufe_c/r11_klon_gehen.png, GIF-Bilder 1–8 = ein Schritt, gif_einpassen.py). Ab dem Jackensaum
    (Zeile 120) das GIF, darüber der Stand. Abgeschnittene Reste der fernen Hand an der Hüfte und Magenta-Säume
    zwischen den Beinen sind entfernt, die Außenkante hat die Konturfarbe. 100 ms wie im GIF."""
    b = bogen("klon")
    st = b.get("idle", 0)
    rf = gif.randfarbe(st)
    f = st[..., :3].astype(int)
    rosa_st = (st[..., 3] > 0) & (f[..., 0] > 150) & (f[..., 2] > 120) & (f[..., 1] < 140)
    rosa_st[:150] = False
    schuh = int(np.nonzero(rosa_st.any(1))[0][0]) - 3
    zeile = np.arange(b.H)[:, None]
    neu = []
    for q in gif.streifen("r11_klon_gehen", b.W):
        c = st.copy()
        c[120:] = q[120:]
        f = c[..., :3].astype(int)
        da = c[..., 3] > 0
        haut = da & (f[..., 0] > 200) & (f[..., 1] > 140) & (f[..., 2] > 110) & (f[..., 2] < 200) & (f[..., 0] - f[..., 2] > 40)
        haut &= (zeile >= 120) & (zeile < 180)
        # ferne Hand an der Hüfte (ohne Arm darüber): Haut und ihre Kontur weg, das Hosenbein bleibt
        hell = f.sum(-1)
        c[haut | (ndimage.binary_dilation(haut, np.ones((3, 3), bool)) & (hell < 200))] = 0
        # Konturreste der Hand rechts an der Hüfte: dunkle Pixel ohne Hosenstoff daneben
        f = c[..., :3].astype(int)
        stoff = (c[..., 3] > 0) & (f[..., 0] > f[..., 2] + 20) & (f[..., 0] > 70) & (f[..., 0] < 200)
        rest = (c[..., 3] > 0) & ~stoff & ~ndimage.binary_dilation(stoff, gif.KREUZ)
        rest[:120] = False
        rest[150:] = False
        rest[:, :78] = False
        c[rest] = 0
        c[120:128, 80:] = 0                                   # dort ist im Stand nur der Jackensaum
        rosa = da & (f[..., 0] > 150) & (f[..., 2] > 120) & (f[..., 1] < 140) & (f[..., 0] - f[..., 1] > 50)
        c[rosa & (zeile >= 120) & (zeile < schuh), :3] = rf
        c = gif.kleinteile_weg(c, 20)
        neu.append(gif.saum(c, rf, zeile >= 120))
    a = b.anim("walk")
    for i in range(a["bilder"]):
        b.put("walk", i, neu[i])
    if len(neu) > a["bilder"]:
        anhaengen(b, "walk", neu[a["bilder"]:])
    b.anim("walk")["ms"] = 100

def nr_1106():
    """deckert walk: Kopf rückt beim Start um 4 px vor. Gehreihe am Kopf des Stands ausrichten (Schuhstellungen
    selbst sind ein Lauf-Neubau)."""
    x_wie_stand(bogen("deckert"), "walk")


def nr_90019():
    """Schmidt ohne Brille trägt die grüne Mappe weiter (Sebastian 19.12.: „der grüne Ordner ist nur noch zur Hälfte
    da“). Die Fassung ohne Brille hatte gar keine Mappe, nur „akte“ (aus Schmidt übernommen); beim Umschalten nach
    brille_ab verschwand sie. Die Mappe aus Schmidts Stand (grüne Fläche, ihr Umriss) kommt jetzt in alle Bilder der
    Fassung ohne Brille, in denen der nahe Arm hängt, und in brille_ab 5. Lage über die Beine abgeglichen."""
    s, o = bogen("schmidt"), bogen("schmidt_ohne_brille")
    st = s.get("idle", 0)
    gruen = np.zeros(st.shape[:2], bool)
    for f in ((155, 217, 158), (112, 142, 89), (155, 185, 184), (58, 99, 72)):
        gruen |= farbe(st, f)
    gruen &= kasten(s.H, s.W, 10, 84, 90, 140)
    gruen = ndimage.binary_fill_holes(ndimage.binary_closing(gruen, np.ones((3, 3), bool)))
    rand = ndimage.binary_dilation(gruen, np.ones((3, 3), bool)) & ~gruen & farbe(st, (38, 43, 68))
    maske = gruen | rand

    def lage(c):
        best = None
        for dx in range(-12, 13):
            f = (np.abs(np.roll(st, dx, 1)[150:].astype(int) - c[150:].astype(int)).sum(-1) > 0).sum()
            if best is None or f < best[0]:
                best = (f, dx)
        return best[1]

    def mappe(c):
        dx = lage(c)
        m = np.roll(maske, dx, 1)
        n = c.copy()
        n[m] = np.roll(st, dx, 1)[m]
        return n

    for an, a in o.d["animationen"].items():
        if an == "akte":
            continue
        for i in range(a["bilder"]):
            o.put(an, i, mappe(o.get(an, i)))
    for k in (5,):  # 4 ist Gemini C9 mit Mappe
        s.put("brille_ab", k, mappe(s.get("brille_ab", k)))


def nr_90021():
    """Herr Vier (Sebastian 19.12. „hat immer den Kochlöffel in der Hand und dann etwas anderes (Schale, Glückskeks)
    und dann wieder den Kochlöffel“): In allen Bewegungen, in denen die Hand die Kelle loslässt, steckt er sie
    zuerst hinten in das Schürzenband (Gemini C1: Kelle nach hinten, Kelle steckt) und holt sie am Ende so wieder.
    In den Bildern dazwischen steckt die Kelle hinten im Band (Teil aus C1 Pose 2, nur hinter der Figur)."""
    b = bogen("herr_vier")
    stand = b.get("idle", 0)
    p1, p2 = quelle("c1_vier_1").copy(), quelle("c1_vier_2").copy()
    kopf = kasten(b.H, b.W, 0, 0, b.W, 50) & (stand[..., 3] > 0)
    for p in (p1, p2):  # Kopf wie im Stand, auf die Gemini-Kopflage verschoben
        fehler = {}
        for dx in range(-6, 7):
            for dy in range(-3, 4):
                k2 = np.roll(np.roll(kopf, dy, 0), dx, 1)
                fehler[(dx, dy)] = int((p[k2][:, 3] == 0).sum() + ((p[:50, :, 3] > 0) & ~k2[:50]).sum())
        dx, dy = min(fehler, key=fehler.get)
        k2 = np.roll(np.roll(kopf, dy, 0), dx, 1)
        oben = np.zeros(kopf.shape, bool)
        oben[:44 + dy] = True
        p[oben & ~k2] = 0
        p[k2] = np.roll(np.roll(stand, dy, 0), dx, 1)[k2]
    p1, p2 = krumen_weg(p1, 3), krumen_weg(p2, 3)  # einzelne Gemini-Krümel neben dem Kopf
    hinten = kasten(b.H, b.W, 0, 85, 26, 145) & (p2[..., 3] > 0) & (stand[..., 3] == 0)
    kelle_hand = kasten(b.H, b.W, 62, 40, b.W, 100)  # Kelle in der Hand wie im Stand
    hat_kelle = lambda c: int((c[kelle_hand][:, 3] > 0).sum()) > 0.5 * int((stand[kelle_hand][:, 3] > 0).sum())  # noqa: E731
    # kochen_strahlend/_weinend rühren mit der Kelle im Topf: dort bleibt sie in der Hand
    for an in ("haende_zeigen", "karte_reichen", "zettel_lesen", "schale_hinstellen", "glueckskeks"):
        a = b.anim(an)
        ein, aus = anhaengen(b, an, [p1, p2])
        for i in range(a["bilder"] - 2):
            c = b.get(an, i)
            if i == 0 or hat_kelle(c):
                continue
            frei = hinten & (c[..., 3] == 0)
            c[frei] = p2[frei]
            b.put(an, i, c)
        f = a["folge"]
        n0 = next(i for i, k in enumerate(f) if k != 0)
        n1 = len(f) - next(i for i, k in enumerate(reversed(f)) if k != 0)
        a["folge"] = [0, ein, aus] + [aus] * max(0, n0 - 3) + f[n0:n1] + [aus, ein] + [0] * max(1, len(f) - n1 - 2)


def nr_90022():
    """Kalle kabel (Sebastian 19.12. „das Kabel erscheint einfach irgendwann?“): Nach dem Abstellen des Geräts stand
    er plötzlich mit dem Kabel in der Hand. Jetzt greift er in der Hocke das Kabel am Gerät (Gemini C2 Pose 1) und
    richtet sich mit ihm auf (Pose 2); das Kabel läuft dabei sichtbar vom Gerät zur Hand. Gerät aus Bild 2."""
    b = bogen("kalle")
    f2 = b.get("kabel", 2)
    kabel_farbe = (18, 21, 38, 255)
    geraet = kasten(b.H, b.W, 0, 150, 50, b.H) & (f2[..., 3] > 0)

    def hand(q):
        s = (q[..., 0] > 200) & (q[..., 1] > 160) & (q[..., 1] < 215) & (q[..., 3] > 0)
        ys, xs = np.where(s[60:])
        i = int(np.argmax(xs))
        return int(xs[i]), int(ys[i]) + 60

    neu = []
    for k, dx, dy in ((1, 12, 0), (2, 6, -2)):  # Füße neben das Gerät wie in Bild 1 und 2
        q = _verschoben(quelle(f"c2_kabel_{k}"), dx, dy)
        o = np.zeros_like(q)
        o[geraet] = f2[geraet]
        m = q[..., 3] > 0
        o[m] = q[m]
        hx, hy = hand(q)
        p0, p2 = np.array([50.0, 196.0]), np.array([hx, hy + 1.0])
        p1 = np.array([(p0[0] + p2[0]) / 2, 206.0])  # Kabel hängt durch bis zum Boden
        for t in np.linspace(0, 1, 400):
            x, y = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t * t * p2
            x, y = int(round(x)), int(min(round(y), 202))
            if o[y, x, 3] == 0:
                o[y, x] = kabel_farbe
        neu.append(krumen_weg(o, 3))
    g1, g2 = anhaengen(b, "kabel", neu)
    f = b.anim("kabel")["folge"]
    i = f.index(1)
    b.anim("kabel")["folge"] = f[:i] + [g1, g1, g1, g2, g2] + [k for k in f[i:] if k != 1]
