"""GIF-Paket 3 (Liste Nr. 23–33 und 109 aus gif-vorlagen-2026-12-20/liste.md): Bewegungen aus Sebastians
Gemini-Chat-GIFs vom 20.12.2026, mit gif3_quellen.py eingepasst (Quellen g3_<name>.png).

Wird von stufe_c.py geladen. Farben wie im GIF (Palette des ganzen Bogens, kein Umfärben auf den Stand, Lehre aus
Schmidts Gang); hier nur Magenta-Saum schälen, Krümel weg und den Außenrand in der Konturfarbe des Stands.
Nummern nr_93<Listennummer>.
"""
import numpy as np

import gif_einpassen as gif  # noqa: E402
import gemini_einpassen as ge  # noqa: E402
from PIL import Image
from stufe_c import bogen, anhaengen, schieben  # noqa: F401
from stufe_c_welt3 import breiter, x_wie_stand, kopf_x, _schmidt_magenta_rand_weg  # noqa: F401
from gif3_quellen import BREITE


def _bilder(fid, name, nummern, mindest=6, bezug=("idle", 0)):
    b = bogen(fid)
    if name in BREITE and b.W < BREITE[name]:
        breiter(b, BREITE[name])
        _umbrechen(b)
    rf = gif.randfarbe(b.get(*bezug))
    qw = np.asarray(Image.open(ge.ZIEL / f"g3_{name}.png")).shape[1] // 30
    if b.W < qw:
        breiter(b, qw)
        _umbrechen(b)
    q = gif.streifen(f"g3_{name}", qw)
    aus = []
    for i in nummern:
        c = np.zeros((b.H, b.W, 4), np.uint8)            # Quelle schmaler als der (verbreiterte) Bogen: mittig
        pad = (b.W - q[i].shape[1]) // 2
        c[:, pad:pad + q[i].shape[1]] = q[i]
        _schmidt_magenta_rand_weg(c)
        c = gif.kleinteile_weg(c, mindest)
        aus.append(gif.saum(c, rf, np.ones(c.shape[:2], bool)))
    return aus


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


def _ersetzen(b, an, neu):
    """Bewegung besteht danach genau aus den neuen Bildern (alte Zellen leer)."""
    a = b.anim(an)
    alt_n = a["bilder"]
    anhaengen(b, an, neu)
    leer = np.zeros_like(neu[0])
    for i in range(alt_n + len(neu)):
        b.put(an, i, neu[i] if i < len(neu) else leer)
    a["bilder"] = len(neu)
    a.pop("folge", None)


def _gang(fid, an, name, von, n, ms, tabelle=None):
    b = bogen(fid)
    bilder = _bilder(fid, name, range(von, von + n))
    if tabelle:
        bilder = _farben(bilder, tabelle)
    _ersetzen(b, an, _kopf_einsetzen(fid, bilder) if fid in KOPF else bilder)
    b.anim(an)["ms"] = ms
    x_wie_stand(b, an)


def _oma_walk_wartet():
    """Sebastian 20.12. 17:27: Das GIF zeigt Oma mit Gabel und Handtasche (aus der Vorlage „Oma mit Gabel“); neues GIF
    mit anderer Vorlage folgt, bis dahin bleibt der alte Gang (Funktion nicht als nr_ eingehängt).
    23 oma walk: Rock steif, Füße kaum zu sehen (8 Bilder). GIF wiederholt sich nach 15 Bildern (14–28)."""
    _gang("oma", "walk", "oma_walk", 14, 15, 80)


def nr_93109():
    """109 opa walk: Oberkörper und Arm starr, Hand unter der Jacke. GIF-Schleife 19 Bilder (3–21), Arme pendeln.
    Farben wie der Stand, Kopf aus dem Stand."""
    b = bogen("opa")
    _ersetzen(b, "walk", _kopf_einsetzen("opa", _farben(_bilder("opa", "opa_walk", range(3, 22)), OPA_FARBEN)))
    b.anim("walk")["ms"] = 56
    x_wie_stand(b, "walk")


def nr_93031():
    """31 xxl_ziege gehen: Beine bewegten sich kaum, die Ziege glitt. Im GIF wiederholen sich die Beinumrisse nach
    10–11 Bildern (ein Schritt), der ganze Doppelschritt nach 22 (Bilder 4–25); mit nur einem Schritt lief immer
    dasselbe Bein vorn (Sebastian 20.12. 17:22: „der Gang stimmt nicht“). Kopf aus dem Stand, Fell im Standton."""
    _gang("xxl_ziege", "gehen", "ziege_gehen", 4, 22, 55, ZIEGE_FARBEN)


def nr_93027():
    """27 pixel kriechen: nur 4 Bilder zu 140 ms. Das GIF braucht 22 Bilder für den ganzen Zyklus (0–21); mit 8 Bildern
    blieb die rechte Seite immer vorn (Sebastian 20.12. 17:22). Kopf aus dem Stand."""
    b = bogen("pixel")
    bilder = _bilder("pixel", "pixel_kriechen", range(0, 22), mindest=4, bezug=("kriechen", 0))
    _ersetzen(b, "kriechen", _kopf_einsetzen("pixel", bilder, min_deckung=0.85))
    b.anim("kriechen")["ms"] = 70


WILMA_HAUT = ((231, 167, 140), (189, 112, 100))
WILMA_LASSO = ((109, 60, 46), (82, 41, 36), (251, 236, 171))


def _wilma_lasso_weg(c, ab=128, bis=None):
    """Das goldene Lasso hängt im GIF an der Hüfte und liegt als Flecken über dem hinteren Bein (Sebastian 20.12.
    17:27: vom Bein entfernen). Im Beinbereich (ab Zeile ab bis über die Stulpen) werden Lassofarben zu Haut, dann
    glättet ein 7×7-Mehrheitsfilter die beiden Hauttöne, damit keine Flecken bleiben. Die Kontur bleibt."""
    from collections import Counter
    from scipy import ndimage
    z = c[ab:bis]
    da = z[..., 3] > 0
    rand = da & ndimage.binary_dilation(~da)
    haut = np.zeros(da.shape, bool)
    for f in WILMA_HAUT:
        haut |= (z[..., :3] == f).all(-1)
    lasso = np.zeros(da.shape, bool)
    for f in WILMA_LASSO:
        lasso |= (z[..., :3] == f).all(-1)
    lasso &= da & ~rand & ndimage.binary_dilation(haut, iterations=2)
    bereich = (haut | lasso) & ~rand
    alt = z.copy()
    for y, x in zip(*np.nonzero(bereich)):
        nb = [tuple(alt[yy, xx, :3]) for yy in range(max(0, y - 3), y + 4) for xx in range(max(0, x - 3), x + 4)
              if yy < z.shape[0] and xx < z.shape[1] and tuple(alt[yy, xx, :3]) in WILMA_HAUT]
        if nb:
            z[y, x, :3] = Counter(nb).most_common(1)[0][0]
    return c


def _wilma_joggen_wartet():
    """30 wonder_wilma joggen (Geste und zugleich ihr Gang): nur 2 Bilder. GIF-Schleife 8 Bilder (14–21), als Geste
    zwei Runden. AUSGESETZT (20.12.): Trikot-Unterteil im GIF so pink wie der Hintergrund und geht beim
    Freistellen verloren; wartet auf ein GIF vor grünem Hintergrund."""
    b = bogen("wonder_wilma")
    bilder = _kopf_einsetzen("wonder_wilma", _bilder("wonder_wilma", "wilma_joggen", range(14, 22)))
    _ersetzen(b, "joggen", [_wilma_lasso_weg(c) for c in bilder])
    a = b.anim("joggen")
    a["ms"] = 80
    a["folge"] = list(range(8)) * 2
    x_wie_stand(b, "joggen")


# Opa im GIF: Jacke dunkelbraun, Hose beige, Pantoffeln kariert; der Stand hat eine orangebraune Jacke, eine
# hautfarbene Hose und rote Pantoffeln. Die GIF-Töne gehen auf die Töne des Stands (hell bleibt hell, dunkel dunkel,
# die Falten bleiben als eigener Zwischenton), Sebastian 20.12.: Farben und Strukturen wie die Figur.
OPA_FARBEN = {
    (139, 95, 75): (184, 111, 80), (116, 79, 63): (150, 86, 66), (83, 57, 45): (115, 62, 57),     # Jacke
    (204, 156, 126): (232, 183, 150), (167, 131, 108): (194, 133, 105), (139, 109, 90): (168, 112, 88),  # Hose
    (104, 24, 34): (162, 38, 51), (116, 27, 36): (162, 38, 51),                                     # Pantoffeln
    (76, 18, 25): (97, 22, 30), (58, 13, 18): (97, 22, 30), (69, 16, 21): (97, 22, 30),
}


# XXL-Ziege: Das GIF-Fell ist heller und rosiger als der Stand (115,62,57); mit dem Kopf aus dem Stand stand sonst
# eine Farbkante am Hals. Drei Felltöne des GIFs auf den Standton und zwei dunklere Stufen davon.
ZIEGE_FARBEN = {(134, 79, 69): (115, 62, 57), (124, 70, 63): (100, 54, 52), (115, 62, 57): (88, 48, 50),
                (25, 60, 62): (62, 39, 49)}


def _farben(bilder, tabelle):
    aus = []
    for c in bilder:
        c = c.copy()
        alt = c[..., :3].copy()
        for von, nach in tabelle.items():
            c[(alt == von).all(-1) & (c[..., 3] > 0), :3] = nach
        aus.append(c)
    return aus


def nr_93024():
    """24 opa suchen (FI_RAET_OPA_0080): Stehen, Bücken, Vierfüßler in 3 Posen. Jetzt geht er im GIF in die Knie, sucht
    auf allen vieren und steht auf demselben Weg wieder auf. Die Hocke ragt nach links: Zelle 228 breit."""
    b = bogen("opa")
    _ersetzen(b, "suchen", _farben(_bilder("opa", "opa_suchen", range(30)), OPA_FARBEN))
    a = b.anim("suchen")
    a["ms"] = 80
    a["folge"] = list(range(30)) + list(range(11, -1, -1))


def nr_93025():
    """25 pixel ohrfeige (W3_SOFA, vor der Zeile): Ducken, Sprung mit ausgestreckter Pfote, Landen, zurück in den Sitz
    (GIF-Bild 29 gleicht Bild 0)."""
    b = bogen("pixel")
    _ersetzen(b, "ohrfeige", _kopf_einsetzen("pixel", _bilder("pixel", "pixel_ohrfeige", range(3, 30), mindest=4), min_deckung=0.85))
    b.anim("ohrfeige")["ms"] = 75


def nr_93026():
    """26 pixel hebel: Aus dem Sitz aufrichten und mit beiden Pfoten nach oben greifen, dann wieder hinsetzen."""
    b = bogen("pixel")
    _ersetzen(b, "hebel", _kopf_einsetzen("pixel", _bilder("pixel", "pixel_hebel", range(30), mindest=4), min_deckung=0.85))
    a = b.anim("hebel")
    a["ms"] = 70
    a["folge"] = list(range(30)) + [29] * 4 + list(range(28, -1, -2))


def nr_93028():
    """28 pixel drehbuch_stibitzen (W4_VERH_PIX_0200): Zum Drehbuch beugen, ins Maul nehmen, mit dem Buch davontrotten."""
    b = bogen("pixel")
    _ersetzen(b, "drehbuch_stibitzen", _kopf_einsetzen("pixel", _bilder("pixel", "pixel_stibitzen", range(30), mindest=4), min_deckung=0.6))
    b.anim("drehbuch_stibitzen")["ms"] = 90


def nr_93029():
    """29 pixel hoodie_ziehen (W4_STUD_PIX_0120): Vorbeugen, in den Hoodie beißen, sich nach hinten stemmen und ziehen;
    danach loslassen und zurück in den Sitz. Der Hoodie läuft zum Zellrand (dort sitzt Max)."""
    b = bogen("pixel")
    _ersetzen(b, "hoodie_ziehen", _kopf_einsetzen("pixel", _bilder("pixel", "pixel_hoodie", range(30), mindest=4), min_deckung=0.6))
    a = b.anim("hoodie_ziehen")
    a["ms"] = 90
    a["folge"] = list(range(30)) + list(range(14, -1, -2))


def nr_93032():
    """32 zappmann hinsetzen (aufs Sofa, danach Ruhe „sitzen“): Arme sinken, er geht in die Knie und setzt sich.
    Das erste GIF-Bild steht wie der Stand; das letzte wird so verschoben, dass sich seine Figur am besten mit „sitzen“
    deckt (Sitzfläche auf dem Sofa), nur waagerecht: senkrecht schoben sich die Schuhe unter die Zellkante (Sebastian
    20.12. 17:22). Dazwischen wächst die Verschiebung gleichmäßig (kein Sprung am Anfang/Ende)."""
    b = bogen("zappmann")
    neu = _kopf_einsetzen("zappmann", _bilder("zappmann", "zappmann_hinsetzen", range(30)))
    ziel = b.get("sitzen", 1)[..., 3] > 0
    best = (-1, 0, 0)
    for dy in range(-20, 21):
        for dx in range(-40, 41, 2):
            m = schieben(neu[-1], dx, dy)[..., 3] > 0
            iou = (m & ziel).sum() / max(1, (m | ziel).sum())
            if iou > best[0]:
                best = (iou, dx, dy)
    _, dx, dy = best
    n = len(neu) - 1
    _ersetzen(b, "hinsetzen", [schieben(c, round(dx * i / n), 0) for i, c in enumerate(neu)])
    b.anim("hinsetzen")["ms"] = 80


def nr_93033():
    """33 aegypter schulterzucken: 2 Posen. Jetzt Arme lösen, Schultern hoch, Hände öffnen, wieder verschränken."""
    b = bogen("aegypter")
    _ersetzen(b, "schulterzucken", _kopf_einsetzen("aegypter", _bilder("aegypter", "aegypter_zucken", range(30))))
    b.anim("schulterzucken")["ms"] = 70


# ---------------------------------------------------------------- Kopf aus dem Stand (Sebastian 20.12. 17:17)
# Rückmeldung zu Paket 1: Bewegungen sehr gut, aber Gesicht und Haare verlieren im GIF an Struktur. Wo der Kopf im GIF
# wie im Stand im Profil steht, wird je Bild der gezeichnete Kopf des Stands an die Stelle gesetzt, an der er sich am
# besten mit dem GIF-Kopf deckt; der GIF-Kopf darunter fällt weg.
# Figur: (Kinnzeile, Halszeile, Hals ab Spalte) im Standbild; Kopf = Standpixel bis zur Kinnzeile, ab der Halszeile
# nur rechts der Spalte (dort beginnt sonst schon Kragen oder Schulter). Spalten im verbreiterten Bogen (Opa 228).
KOPF = {"opa": (61, 53, 125), "oma": (47, 47, 0), "wonder_wilma": (85, 85, 0),
        "aegypter": (31, 31, 0), "zappmann": (40, 40, 0), "xxl_ziege": (140, 0, 221),
        "pixel": (63, 52, 88)}
# So viele Pixel um den neuen Kopf fällt der GIF-Kopf weg (Pixel: Gemini-Ohren und Gesicht von vorn ragen weiter)
RAND = {"pixel": 7}


def _kopf_lage(c, zeilen):
    """Oberkante und vorderste Spalte (Nase/Gesicht) der obersten Zeilen der Figur."""
    m = c[..., 3] > 0
    top = int(np.nonzero(m.any(1))[0].min())
    return top, int(np.nonzero(m[top:top + zeilen].any(0))[0].max())


def _kopf_einsetzen(fid, bilder, stand=None, min_deckung=0.0):
    """Kopf des Stands je Bild an die GIF-Kopflage setzen (Oberkante und Gesichtsvorderkante wie im GIF). Mit
    min_deckung nur, wenn so viel vom Standkopf auf Figurpixeln des GIFs landet (sonst liegt der Kopf im GIF anders,
    etwa wenn Pfoten über dem Kopf sind, und das Bild bleibt wie es ist)."""
    from scipy import ndimage
    b = bogen(fid)
    st = stand if stand is not None else b.get("idle", 0)
    kinn, hals, hx = KOPF[fid]
    m = st[..., 3] > 0
    m[kinn + 1:] = False
    m[hals:, :hx] = False
    ys, xs = np.nonzero(m)
    hoehe = kinn - ys.min()
    top_s, vorn_s = _kopf_lage(st, hoehe)
    aus = []
    for c in bilder:
        top, vorn = _kopf_lage(c, hoehe * 3 // 4)
        dy, dx = top - top_s, vorn - vorn_s
        c = c.copy()
        yy, xx = ys + dy, xs + dx
        ok = (yy >= 0) & (yy < b.H) & (xx >= 0) & (xx < b.W)
        if min_deckung and (c[yy[ok], xx[ok], 3] > 0).sum() < min_deckung * len(ys):
            aus.append(c)
            continue
        ziel = np.zeros(c.shape[:2], bool)
        ziel[yy[ok], xx[ok]] = True
        weg = ndimage.binary_dilation(ziel, iterations=RAND.get(fid, 4)) & ~ziel
        weg[max(0, kinn + dy):] = False
        if hals == 0:                                    # senkrechter Schnitt (Ziege): am Körper nichts wegnehmen
            weg[:, :xs.min() + dx + 5] = False
        alt_kopf = np.zeros_like(weg)
        alt_kopf[:max(0, hals + dy)] = c[:max(0, hals + dy), :, 3] > 0
        c[weg | (alt_kopf & ~ziel & _ueber_hals(c, hals + dy, xs.min() + dx, xs.max() + dx))] = 0
        c[yy[ok], xx[ok]] = st[ys[ok], xs[ok]]
        aus.append(gif.kleinteile_weg(c, 6))
    return aus


def _ueber_hals(c, kinn, x0, x1):
    """Alles in den Kopfzeilen zwischen x0 und x1 (alter GIF-Kopf, Haare), das nicht der neue Kopf ist."""
    m = np.zeros(c.shape[:2], bool)
    m[:kinn, max(0, x0 - 4):x1 + 5] = True
    return m
