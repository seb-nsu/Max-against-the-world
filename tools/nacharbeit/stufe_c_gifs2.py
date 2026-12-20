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


# ---------------------------------------------------------------- Max

# Gezielt angeglichen: Pulli und Jeans hatten im GIF andere Töne als in allen übrigen Max-Bildern (Pulli grauer,
# Jeans dunkler mit Sprenkeln), beim Wechsel Stand → Gang sprang die Farbe. Nur diese Haupttöne bekommen die
# Stand-Farbe, Schatten, Schuhe, Haut und Haare bleiben wie im GIF.
MAX_PULLI = {(64, 75, 97): (58, 68, 102)}
MAX_JEANS = {(12, 56, 98): (18, 78, 137), (10, 46, 82): (18, 78, 137)}
MAX_JEANS_LICHT = (53, 87, 115)      # Sprenkel in der Jeans (nur neben Jeans-Pixeln)
MAX_MINDEST = 30                     # lose Haarsträhnen über dem Kopf (GIF) sind bis 24 px groß


def _max_farben(c):
    c = c.copy()
    rgb = c[..., :3]
    m = c[..., 3] > 0
    jeans = np.zeros(m.shape, bool)
    for alt, neu in {**MAX_PULLI, **MAX_JEANS}.items():
        k = m & (rgb == alt).all(-1)
        if alt in MAX_JEANS:
            jeans |= k
        rgb[k] = neu
    k = m & (rgb == MAX_JEANS_LICHT).all(-1) & ndimage.binary_dilation(jeans, iterations=3)
    rgb[k] = (18, 78, 137)
    return c


def _max(c, rf, mindest=MAX_MINDEST):
    return _sauber(_max_farben(c), rf, mindest)


def nr_95013():
    """13 Max vom_sofa_aufstehen (Prolog-Start): vorher sprang er vom Sitzen in die Hocke. Jetzt stützt er die Hände
    auf die Knie, beugt sich vor, drückt sich hoch und steckt die Hände in die Taschen. GIF-Bilder 6–29 (in 0–5
    hält er ein Handy, das danach verschwindet)."""
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_sofa")
    _ersetzen("max", "vom_sofa_aufstehen", [_max(q[i], rf) for i in range(6, 30)], 100)


def nr_95014():
    """14 Max gehen_vorn: Beine bewegten sich kaum (Schweben). Gang aus dem GIF, eine Periode (GIF 7–19, Bild 20 ≈
    Bild 7). 13 Bilder zu 75 ms ergeben denselben Zyklus wie vorher (8 × 120 ms), schritt_px bleibt 58."""
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_vorn")
    _ersetzen("max", "gehen_vorn", [_max(q[i], rf) for i in range(7, 20)], 75)


def nr_95015():
    """15 Max gehen_hinten: Rückengang aus dem Meshy-Render, Beine undeutlich. Gang aus dem GIF, eine Periode (GIF
    7–21, Bild 22 ≈ Bild 7), 15 Bilder zu 65 ms (Zyklus 0,975 s wie gehen_vorn, schritt_px 58)."""
    b = bogen("max")
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("max", "max_hinten")
    _ersetzen("max", "gehen_hinten", [_max(q[i], rf) for i in range(7, 22)], 65)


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
    bilder = [_max(_licht_schweif(q[i]), rf) for i in range(30) if i not in (4, 5)]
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
    bilder = [_max(_mittig(q[i], b.W, glatt[i]), rf) for i in GEZOGEN_BILDER]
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
    return c


def nr_95022():
    """22 Morphäus kater_halten (W3, fängt Pixel): vorher 4 Posen mit Hechtsprung ohne Zwischenbilder. Jetzt lässt er
    das Schild fallen, macht einen weiten Ausfallschritt, Pixel springt ihm in die Arme, er zieht ihn an die Brust
    und richtet sich auf. Der Ausfallschritt braucht die Zelle 60 px breiter je Seite. Pixel ist grau statt orange.
    welt_3.gd blendet die echte Pixel-Figur aus, wenn der Kater im GIF auftaucht (Bild 10)."""
    b = bogen("morphaeus")
    if b.W < MOR_W:
        breiter(b, MOR_W)
    rf = gif.randfarbe(b.get("idle", 0))
    q = _quelle("morphaeus", "morphaeus", breite=MOR_W)
    _ersetzen("morphaeus", "kater_halten", [_sauber(_kater_grau(q[i]), rf) for i in range(30)], 100)
