"""Stufe C, Raumbilder, Nahansichten, Einblendungen und Gegenstände aus Welt 3, Welt 4, Finale und übergreifend
(offene Funde aus ALLE_FUNDE, Liste offen.json, ab 20.12.2026).

Wie prueffunde_bilder.py: jede Korrektur ist eine Funktion nr_<Fundnummer>, Grundlage ist immer der Git-Stand
BASIS (main nach PR 141), das Skript ist wiederholbar und schreibt nur Bilder, deren Pixel sich ändern. Figuren
gehören nicht hierher (die baut stufe_c.py aus den Bögen, siehe stufe_c_uebergreifend.py).

Aufruf: python3 tools/nacharbeit/stufe_c_bilder.py
"""
import io
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
BASIS = "58940586"   # main nach PR 141 (20.12.)
_bilder = {}

HG = "game/grafik/hintergruende/"


def bild(pfad):
    """Bild aus dem Git-Stand BASIS (RGBA-Feld zum Bearbeiten), einmal je Lauf."""
    if pfad not in _bilder:
        roh = subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:{pfad}"], capture_output=True, check=True).stdout
        im = Image.open(io.BytesIO(roh))
        _bilder[pfad] = (im.mode, np.asarray(im.convert("RGBA")).copy())
    return _bilder[pfad][1]


def speichern():
    for pfad, (mode, a) in _bilder.items():
        ziel = R / pfad
        alt = np.asarray(Image.open(ziel).convert("RGBA")) if ziel.exists() else None
        if alt is None or alt.shape != a.shape or not np.array_equal(alt, a):
            Image.fromarray(a).convert(mode).save(ziel, optimize=True)
            print("geschrieben:", pfad)


def maske(zeilen, s=1):
    """Pixelmuster ('#' gesetzt) als Bool-Feld, jede Zelle s×s."""
    m = np.array([[ch == "#" for ch in z] for z in zeilen], bool)
    return np.kron(m, np.ones((s, s), bool)).astype(bool)


def stempeln(a, m, x0, y0, farbe, kontur=None, nur=None):
    """Maske m bei (x0, y0) in farbe malen, optional mit 1-px-Kontur (auch diagonal); nur: Bool-Feld des Bildes,
    außerhalb dessen nichts gemalt wird."""
    h, w = m.shape
    if kontur is not None:
        k = np.zeros((h + 2, w + 2), bool)
        for dy in range(3):
            for dx in range(3):
                k[dy:dy + h, dx:dx + w] |= m
        _setzen(a, k, x0 - 1, y0 - 1, kontur, nur)
    _setzen(a, m, x0, y0, farbe, nur)


def _setzen(a, m, x0, y0, farbe, nur):
    ys, xs = np.nonzero(m)
    ys, xs = ys + y0, xs + x0
    if nur is not None:
        ok = nur[ys, xs]
        ys, xs = ys[ok], xs[ok]
    a[ys, xs, :3] = farbe[:3]
    a[ys, xs, 3] = 255


# --- Welt 4 -------------------------------------------------------------------------------------------------------

_AUSRUF = ["###", "###", "###", "###", "###", ".#.", "...", "###", "###"]
_FRAGE = [".####.", "##..##", "....##", "...##.", "..##..", "..##..", "......", "..##..", "..##.."]
_BLITZ = ["....###", "...###.", "..###..", ".######", "..####.", "..###..", ".###...", ".##....", "##.....",
          "#......"]


def nr_137():
    """Kapitolis (mit Nr 385): neun leere Sprechblasen im Himmel wirkten wie vergessene Platzhalter. Drei Blasen tragen
    jetzt Comic-Zeichen ohne Wort (Ausrufezeichen rot, Fragezeichen blau, Blitz gelb, je mit schwarzer Kontur), die
    übrigen bleiben als Kulisse leer."""
    a = bild(HG + "w4_bg_kapitolis_v01.png")
    weiss = a[..., :3].min(-1) > 235
    schwarz = (4, 5, 22)
    for muster, s, (x0, x1, y0, y1), farbe in ((_AUSRUF, 3, (118, 179, 33, 76), (222, 57, 63)),
                                               (_FRAGE, 3, (323, 393, 33, 76), (9, 148, 208)),
                                               (_BLITZ, 3, (469, 533, 33, 76), (252, 225, 98))):
        m = maske(muster, s)
        stempeln(a, m, (x0 + x1 - m.shape[1]) // 2, (y0 + y1 - m.shape[0]) // 2 + 1, farbe, schwarz, nur=weiss)


def nr_200():
    """Testbild: Blau und Weiß zeigen rechts eine dunklere Seitenfläche (mittiger Fluchtpunkt), der Magenta-Balken
    links war flach. Er bekommt rechts eine 4 px breite dunklere Seite im Verhältnis wie beim blauen Balken."""
    a = bild(HG + "w4_bg_testbild_v01.png")
    mag = (a[..., :3] == (176, 84, 136)).all(-1)
    for y in range(a.shape[0]):
        xs = np.nonzero(mag[y, :200])[0]
        if len(xs) > 8:
            a[y, xs.max() - 3:xs.max() + 1, :3] = (144, 66, 112)


def _stufen_glatt(a, x0, y0, x1, y1, r=4, mindest=30):
    """Weiche, gerasterte Lichtkanten auf Farbstreifen in harte Stufen umsetzen: jede Zeile hat ihre eigenen
    Streifenfarben (mindestens mindest Pixel im Feld); jedes Pixel einer Streifenfarbe nimmt die häufigste
    Streifenfarbe seiner Zeile im Fenster (2r+1)×(2r+1), Nachbarn aus anderen Streifen zählen nicht. Dunkle Dinge
    davor (Lampe, Stativ) bleiben."""
    feld = a[y0:y1, x0:x1, :3].astype(np.int64)
    key = feld[..., 0] * 65536 + feld[..., 1] * 256 + feld[..., 2]
    h, w = key.shape
    neu = key.copy()
    zeilen = []
    for y in range(h):
        k, n = np.unique(key[y], return_counts=True)
        zeilen.append(set(k[n >= mindest].tolist()))
    for y in range(h):
        pal = zeilen[y]
        if len(pal) < 2:
            continue
        for x in range(w):
            if key[y, x] not in pal:
                continue
            fen = key[max(0, y - r):y + r + 1, max(0, x - r):x + r + 1].ravel()
            fen = fen[np.isin(fen, list(pal))]
            k, n = np.unique(fen, return_counts=True)
            neu[y, x] = k[n.argmax()]
    a[y0:y1, x0:x1, 0] = neu // 65536
    a[y0:y1, x0:x1, 1] = neu // 256 % 256
    a[y0:y1, x0:x1, 2] = neu % 256


def nr_211():
    """Werbespot-Set (mit und ohne Requisiten): Der Deckenspot hat harte Lichtstufen, der Strahler rechts warf einen
    weich gerasterten Kegel auf die Streifenwand. Seine Kanten sind jetzt geglättet, der Kegel steht in zwei harten
    Stufen wie der Spot. Das Raster links bleibt."""
    for name in ("w4_bg_werbespot_set_v01", "w4_bg_werbespot_set_leer_v01"):
        a = bild(HG + name + ".png")
        for _ in range(3):
            _stufen_glatt(a, 770, 44, 1010, 272, r=2)


def nr_213():
    """Kindersendung (Archivband W4-R14): Auf der Uhrscheibe links standen statt Ziffern krakelige Pseudozeichen. Die
    Scheibe ist jetzt glatt und trägt zwölf klare Striche (3, 6, 9 und 12 länger und 2 px breit), der Ständer davor
    bleibt."""
    a = bild(HG + "w4_bg_kindersendung_v01.png")
    cx, cy = 157, 161
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    d = np.hypot(xx - cx, yy - cy)
    staender = (xx >= 152) & (xx <= 160) & (yy >= 162)
    scheibe = (d <= 33.5) & ~staender
    a[scheibe, :3] = (238, 199, 126)
    for i in range(12):
        w = np.radians(i * 30)
        lang = i % 3 == 0
        for r in np.arange(24 if lang else 27, 31.5, 0.25):
            for q in ((0, 1) if lang else (0,)):
                x = int(round(cx + r * np.sin(w) + q * np.cos(w)))
                y = int(round(cy - r * np.cos(w) + q * np.sin(w)))
                if scheibe[y, x]:
                    a[y, x, :3] = (58, 30, 18)


def _bodenraster(a, y_wand=280, farbe=(150, 161, 185)):
    """Fugenraster wie in Testkammer 1 auf einen glatten Testkammerboden: Fluchtlinien x = 320 + m · 0,6424 ·
    (y − Fluchtpunkt) (Kachel 79 px an der Wand), Querfugen 19 und 49 px unter der Wandkante. Gemalt wird nur auf
    hellem, grauem Boden; Gegenstände auf dem Boden (dunkel umrandet, samt Innenfläche) bleiben frei."""
    from scipy import ndimage
    h, w = a.shape[:2]
    rgb = a[..., :3].astype(int)
    boden = np.zeros((h, w), bool)
    boden[y_wand + 1:] = (rgb[y_wand + 1:].sum(-1) > 500) & (rgb[y_wand + 1:].max(-1) - rgb[y_wand + 1:].min(-1) < 45)
    dunkel = np.zeros((h, w), bool)
    dunkel[y_wand + 2:] = rgb[y_wand + 2:].sum(-1) < 420
    ding = ndimage.binary_fill_holes(ndimage.binary_dilation(dunkel, iterations=2))
    frei = boden & ~ndimage.binary_dilation(ding, iterations=1)
    fy = y_wand - 120.6
    linie = np.zeros((h, w), bool)
    for y in range(y_wand + 1, h):
        for m in range(-8, 9):
            x = 320 + m * 0.6424 * (y - fy)
            x0 = int(round(x))
            if 0 <= x0 < w:
                linie[y, x0] = True
                if m and abs(m) * 0.6424 > 1:   # flache Linien ohne Lücken: Strecke bis zur nächsten Zeile
                    x1 = 320 + m * 0.6424 * (y + 1 - fy)
                    for xx in range(int(round(min(x, x1))), int(round(max(x, x1))) + 1):
                        if 0 <= xx < w:
                            linie[y, xx] = True
    for y in (y_wand + 19, y_wand + 49):
        linie[y] = True
    m = linie & frei
    a[m, :3] = farbe


def nr_207():
    """Testkammer 2 und 3 (je beide Zustände): Der Boden war reinweiß ohne Fugen, die Figuren schienen zu schweben.
    Er trägt jetzt dasselbe Fugenraster wie Testkammer 1 (gleicher Fluchtpunkt, gleiche Kachelgröße)."""
    for name in ("w3_bg_testkammer_2_v02", "w3_bg_testkammer_2_laser_gestoert_v02", "w3_bg_testkammer_3_v02",
                 "w3_bg_testkammer_3_offen_v02"):
        _bodenraster(bild(HG + name + ".png"))


def nr_202():
    """Apothekengasse (zu und Fächer offen): Grün beherrschte das Bild, Magenta der Unterstadt kam nur als Hauch an
    einer Kante vor. Die rechte Automatenkante trägt jetzt durchgehend einen magentafarbenen Lichtsaum (2 px), und
    rechts vor dem Automaten spiegeln sich die nassen Pflasterkanten in Magenta. Fenster und Grün bleiben."""
    for name in ("w3_bg_apothekengasse_v02", "w3_bg_apothekengasse_faecher_offen_v02"):
        a = bild(HG + name + ".png")
        rgb = a[..., :3].astype(int)
        for y in range(108, 293):
            xs = [x for x in range(699, 712) if rgb[y, x].sum() < 60]
            if not xs:
                continue
            x = xs[0]
            if rgb[y, x - 1].sum() > 150:
                a[y, x - 1, :3] = (214, 84, 186)
            if rgb[y, x - 2].sum() > 150:
                a[y, x - 2, :3] = (146, 83, 107)
        feld = a[296:336, 700:810]
        f = feld[..., :3].astype(int)
        h = f @ np.array([299, 587, 114]) // 1000
        yy, xx = np.mgrid[296:336, 700:810]
        e = ((xx - 752) / 46.0) ** 2 + ((yy - 314) / 16.0) ** 2
        bay = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])[yy % 4, xx % 4] / 16
        im_fleck = (e < 0.55) | ((e < 1) & (bay > (e - 0.55) / 0.45))
        nass = (f.max(-1) - f.min(-1) < 60) & im_fleck
        feld[(h > 100) & nass, :3] = (214, 84, 186)
        feld[(h > 78) & (h <= 100) & nass, :3] = (150, 72, 140)


_KAMERA = [".###...###...........", "#####.#####..........", "#####.#####..........", ".###...###...........",
           "###############.....#", "###############...###", "###############.#####", "#####################",
           "#####################", "###############.#####", "###############...###", "###############.....#"]
_PUNKT = ["..###..", ".#####.", "#######", "#######", "#######", ".#####.", "..###.."]


def nr_208():
    """Sitcom-Küche (alle vier Zustände): Das helle Schild über dem Herd war leer. Es zeigt jetzt sprachneutral das
    Aufnahmezeichen der Sendung: roten Punkt und Filmkamera."""
    for name in ("w4_bg_sitcom_kueche_v01", "w4_bg_sitcom_kueche_scherben_v01", "w4_bg_sitcom_kueche_tuer_weg_v01",
                 "w4_bg_sitcom_kueche_scherben_tuer_weg_v01"):
        a = bild(HG + name + ".png")
        punkt, kamera = maske(_PUNKT), maske(_KAMERA)
        breite = punkt.shape[1] + 6 + kamera.shape[1]
        x0 = (590 + 691 - breite) // 2
        stempeln(a, punkt, x0, 64 + (22 - 7) // 2, (214, 48, 52))
        stempeln(a, kamera, x0 + punkt.shape[1] + 6, 64 + (22 - 12) // 2, (150, 40, 44))


_TV = ["...#.....#...", "....#...#....", ".....#.#.....", "#############", "#...........#", "#.#########.#",
       "#.#.......#.#", "#.#.......#.#", "#.#.......#.#", "#.#########.#", "#...........#", "#############",
       "..##.....##.."]
_SIEBEN = ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."]
_PFEIL = ["..#..", ".###.", "#####"]


def nr_209():
    """Empfang: Die geschwungene Goldtafel über dem Porträt und die Anzeige über dem Aufzug waren leer. Auf der Tafel
    ist jetzt das Senderzeichen eingraviert (Fernseher mit Antenne, kein Wort), die Anzeige leuchtet bernsteinfarben
    mit Pfeil nach oben und der Etage 7."""
    a = bild(HG + "w4_bg_empfang_v01.png")
    tv = maske(_TV, 2)
    x0, y0 = 637 - tv.shape[1] // 2, 37 - tv.shape[0] // 2
    stempeln(a, np.pad(tv, ((1, 0), (0, 0)))[:-1], x0, y0, (255, 226, 150))    # Glanzkante unter der Gravur
    stempeln(a, tv, x0, y0, (122, 72, 34))
    innen = a[75:95, 823:902]
    innen[...] = (32, 25, 41, 255)
    pfeil, sieben = maske(_PFEIL, 2), maske(_SIEBEN, 2)
    breite = pfeil.shape[1] + 6 + sieben.shape[1]
    xa = (823 + 902 - breite) // 2
    stempeln(a, pfeil, xa, 85 - pfeil.shape[0] // 2, (255, 176, 60))
    stempeln(a, sieben, xa + pfeil.shape[1] + 6, 85 - sieben.shape[0] // 2, (255, 176, 60))


_STERN = ["...#...", "...#...", "#######", ".#####.", "..###..", ".##.##.", "#.....#"]


def _rad(r):
    """Glücksrad als Maske: Ring, Nabe und acht Speichen."""
    n = 2 * r + 1
    yy, xx = np.mgrid[:n, :n] - r
    d = np.hypot(xx, yy)
    m = (np.abs(d - r + 0.5) < 0.75) | (d < 1.6)
    w = np.degrees(np.arctan2(yy, xx)) % 45
    m |= (d < r) & ((w < 5) | (w > 40)) & (d > 2)
    return m


def nr_210():
    """Glücksrad-Show: Das pinke Neonschild war leer. Es trägt jetzt als Leuchtschrift ohne Wort ein Glücksrad
    zwischen zwei Sternen (heller Kern, dunkelpinker Saum)."""
    a = bild(HG + "w4_bg_gluecksrad_v01.png")
    rad, stern = _rad(9), maske(_STERN)
    for m, x, y in ((rad, 320 - 9, 111 - 9), (stern, 290 - 3, 111 - 3), (stern, 350 - 3, 111 - 3)):
        stempeln(a, m, x, y, (255, 244, 214), (176, 30, 96))


_BAYER4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def _auf_palette(feld, pal):
    """RGB-Feld (h, w, 3) auf die nächste Farbe der Palette (n, 3) setzen."""
    f = feld.reshape(-1, 1, 3).astype(int)
    return pal[((f - pal[None]) ** 2).sum(-1).argmin(1)].reshape(feld.shape)


def nr_384():
    """Spukhaus-Keller mit Sitcom-Tür: Der warme Türschein war ein eingesetztes Rechteck. Über der Kiste mit dem Laken
    lag er halbdurchsichtig (Kistenkanten schimmerten wie Geister durch) und endete bei x 160 mitten auf der Kiste mit
    einer senkrechten Kante. Jetzt ist die Kiste im Licht deckend gemalt (Grundbild warm beleuchtet, auf die
    Bildfarben gerechnet), und der Schein fällt nach rechts in zwei Stufen ab (schräg wie der Lichtkegel), auch über
    der Bodenkante."""
    a = bild(HG + "w4_bg_spukhaus_keller_sitcomtuer_v01.png")
    grund = bild(HG + "w4_bg_spukhaus_keller_v01.png")[..., :3].astype(float)
    pal = np.unique(a[..., :3].reshape(-1, 3), axis=0).astype(int)
    voll = _auf_palette(np.clip(grund * (1.9, 1.62, 1.0), 0, 255), pal)
    halb = _auf_palette(np.clip(grund * (1.45, 1.3, 1.0), 0, 255), pal)
    viertel = _auf_palette(np.clip(grund * (1.2, 1.14, 1.0), 0, 255), pal)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    kante = 160 + (yy - 124) * 0.12          # Lichtkante, unten etwas weiter rechts
    feld = (yy >= 124) & (yy < 281)
    kiste = feld & (xx >= 133) & (xx < kante)
    a[kiste & (yy < 238), :3] = voll[kiste & (yy < 238)]
    alt = a[..., :3].astype(int).sum(-1)
    unten = feld & (yy >= 238) & (xx >= 160) & (xx < kante)
    unten |= feld & (yy >= 252) & (xx >= 140) & (xx < 160) & (alt > 120) & (alt < 330)   # Nebelboden, keine Kette
    a[unten, :3] = voll[unten]
    s1 = feld & (xx >= np.maximum(kante, 160)) & (xx < kante + 14)
    s2 = feld & (xx >= kante + 14) & (xx < kante + 28)
    a[s1, :3] = halb[s1]
    a[s2, :3] = viertel[s2]
    # Über dem hellen Bodenstreifen (ab y 281 bis x 275) steigt der Schein in zwei Stufen an
    boden = (xx >= kante + 28) & (xx < 276 - (280 - yy) * 2)
    b1 = boden & (yy >= 275) & (yy < 281)
    b2 = boden & (yy >= 269) & (yy < 275)
    a[b1, :3] = halb[b1]
    a[b2, :3] = viertel[b2]


def nr_185():
    """Kanal 999, Hilferuf 1 und 2: Die hellen Bühnenlampen liefen bis an Flimmers Rauschkontur und fransten sie
    aus. In einem Saum von 6 px um Flimmer sind die Lampenpunkte jetzt auf die dunkle Bühnenfarbe gedimmt (auf
    die Bildfarben gerechnet), Flimmer selbst bleibt."""
    from scipy import ndimage
    for n in (1, 2):
        a = bild(EB + f"kanal999_hilferuf_{n}.png")
        rgb = a[..., :3].astype(int)
        sat = rgb.max(-1) - rgb.min(-1)
        grau = (sat < 30) & (rgb.sum(-1) > 90)
        grau[:50] = False
        grau[:, 100:] = False
        lab, k = ndimage.label(ndimage.binary_closing(grau, iterations=2))
        flimmer = ndimage.binary_fill_holes(lab == 1 + np.argmax(ndimage.sum(grau, lab, range(1, k + 1))))
        flimmer = ndimage.binary_dilation(flimmer, iterations=2)        # samt dunkler Kontur
        saum = ndimage.binary_dilation(flimmer, iterations=6) & ~flimmer
        hell = (rgb[..., 0] > 200) & (rgb[..., 1] > 120) & (rgb[..., 2] < 100)   # gelbe Lampenpunkte, keine Haut
        m = saum & hell
        pal = np.unique(rgb.reshape(-1, 3), axis=0)
        a[m, :3] = _auf_palette((rgb[m] * 0.45)[None], pal)[0]


# --- Welt 3 -------------------------------------------------------------------------------------------------------

def nr_144():
    """Unterstadt: Die dunkle Jacke des Straßenmusikers, sein Ständer und der dunkle Rollladen unter der Pizza-Markise
    bildeten einen Fleck. Über den Rollladen läuft jetzt in Kopf- und Handhöhe ein schmaler, etwas hellerer Streifen
    im rosa Widerschein des Neons (Lamellen heller, Fugen bleiben dunkel)."""
    a = bild(HG + "w3_bg_unterstadt_strasse_v02.png")
    tausch = {(29, 32, 58): (56, 46, 88), (35, 33, 65): (66, 52, 98), (60, 65, 95): (82, 70, 112),
              (49, 56, 89): (74, 64, 106), (33, 38, 66): (60, 50, 92), (18, 19, 42): (36, 30, 62)}
    feld = a[164:204, 752:886]
    for alt, neu in tausch.items():
        feld[(feld[..., :3] == alt).all(-1), :3] = neu


# --- Finale -------------------------------------------------------------------------------------------------------

EB = "game/grafik/einblendungen/"
_KEKS = ["..#####..", ".#.....#.", "#..#....#", "#.....#.#", "#.#.....#", "#....#..#", ".#.....#.", "..#####.."]
_NUDELHOLZ = ["...##########...", "...#........#...", "####........####", "...#........#...", "...##########..."]
_HERZ = [".##...##.", "####.####", "#########", "#########", ".#######.", "..#####..", "...###...", "....#...."]


def nr_475():
    """Abspann-Foto 4a: Die Silbenschilder „KNUD“, „DEL“, „PUDDI“ gab es nur auf Deutsch (englisch heißt sie
    Cuddles-Pudding). Die Schilder tragen jetzt Zeichen ohne Wort: Keks, Nudelholz und Herz (rot), in der Farbe der
    alten Schrift. Die Bildunterschrift setzt das Spiel je Sprache."""
    from scipy import ndimage
    a = bild(EB + "abspann_foto_4a.png")
    schrift, grund = (62, 39, 49), (195, 156, 116)
    for (x0, x1, y0, y1), muster, farbe in (((271, 291, 198, 206), _KEKS, schrift),
                                            ((292, 308, 184, 192), _NUDELHOLZ, schrift),
                                            ((311, 332, 198, 206), _HERZ, (176, 38, 48))):
        feld = a[y0:y1, x0:x1]
        dunkel = feld[..., :3].astype(int).sum(-1) < 450
        lab, n = ndimage.label(dunkel, np.ones((3, 3)))
        for i, sl in enumerate(ndimage.find_objects(lab), 1):   # nur Buchstaben (klein), nicht die Schildkanten
            if sl[0].stop - sl[0].start <= 8 and sl[1].stop - sl[1].start <= 12:
                feld[lab == i, :3] = grund
        m = maske(muster)
        stempeln(a, m, (x0 + x1 - m.shape[1]) // 2, (y0 + y1 - m.shape[0]) // 2, farbe)


_ROSE = ["..####..", ".######.", "###..###", "##.##.##", "##.#..##", "###.###.", ".######.", "..####.."]


def nr_193():
    """Abspann-Foto 5 mit Rosen: Die Rosen waren nur größere rosa Punkte im Grün, der Umriss blieb gleich. Rechts
    bricht jetzt eine große rote Blüte (8 px, mit dunkler Spirale und Kontur) über den Rand des Strauchs."""
    a = bild(EB + "abspann_foto_5_rosen.png")
    rose = maske(_ROSE)
    voll = np.ones((8, 8), bool)
    voll[0, :2] = voll[0, 6:] = voll[-1, :2] = voll[-1, 6:] = False
    voll[1, 0] = voll[1, 7] = voll[6, 0] = voll[6, 7] = False
    stempeln(a, voll, 385, 189, (140, 26, 42), (58, 22, 26))
    stempeln(a, rose, 385, 189, (214, 52, 62))


# --- Nahansichten (Schrift kommt aus tools/nahansichten_welt*_schrift.py; diese Korrekturen gelten für die fertigen
# Bilder DE und EN und müssen nach einem Neulauf jener Skripte wieder laufen) ----------------------------------------

NA = "game/grafik/nahansichten/"


def nr_179():
    """Morse-Tabelle (DE und EN): Die langen Pfoten (Pfote mit Wischspur) unterschieden sich nur knapp von den
    kurzen, und die gestrichelte Unterkante des Fußnotenkastens lief durch die Schrift. Die Wischspur jeder langen
    Pfote ist 2 px länger, die Unterkante des Kastens liegt 2 px tiefer."""
    from scipy import ndimage
    for name in ("morse_tabelle", "morse_tabelle_en"):
        a = bild(NA + name + ".png")
        rgb = a[..., :3].astype(int)
        # lange Pfoten: dunkle Teile im Pfotenfeld, breiter als 12 px
        feld = np.zeros(rgb.shape[:2], bool)
        feld[100:270, 150:330] = True
        tinte = feld & (rgb.sum(-1) < 200)
        lab, _ = ndimage.label(tinte, np.ones((3, 3)))
        for i, sl in enumerate(ndimage.find_objects(lab), 1):
            if sl[1].stop - sl[1].start > 12 and sl[0].stop - sl[0].start < 10:
                ys, xs = np.nonzero(lab[sl] == i)
                x0 = xs.min()
                for y in ys[xs == x0]:
                    yy, xx = y + sl[0].start, x0 + sl[1].start
                    a[yy, xx - 2:xx, :3] = rgb[yy, xx]
        # Fußnotenkasten: die Unterkante ist der einzige rein schwarze Strich; sie rückt 2 px tiefer
        kasten = np.zeros_like(feld)
        kasten[295:340, 224:360] = True
        ys, xs = np.nonzero(kasten & (rgb.sum(-1) == 0))
        a[ys, xs, :3] = rgb[ys - 3, xs]
        a[ys + 2, xs, :3] = 0


def _n3():
    """Schriftwerkzeug der Welt-3-Nahansichten (Glyphen, Perspektive) als Modul."""
    import sys
    sys.path.insert(0, str(R / "tools"))
    import nahansichten_welt3_schrift as n3
    return n3


def nr_180():
    """Schmidts Akte (DE und EN): Die Zeilen lagen so schräg wie die Seiten; die Treppe zwischen den Buchstaben
    zerlegte bei „Testpersonen“ und in der letzten Berichtszeile die dünnen Stege. Die Zeilen laufen jetzt
    waagerecht (nur die Spalten folgen noch der Seitenkante), Seiten, Stempel und Schreiblinien bleiben. Gleiche Texte wie in
    nahansichten_welt3_schrift.py."""
    from scipy import ndimage
    n3 = _n3()
    for sprache, name in (("de", "schmidts_akte"), ("en", "schmidts_akte_en")):
        t = n3.T[sprache]
        a = bild(NA + name + ".png")
        rgb = a[..., :3]
        tinte = (rgb == n3.TINTE).all(-1) | (rgb == n3.GRAU).all(-1)
        tinte = ndimage.binary_dilation(tinte) & ~(rgb == n3.ROT).all(-1) & ~(rgb == (150, 120, 96)).all(-1) & \
            (rgb.astype(int).sum(-1) < 450)
        a[..., :3] = n3.ausbessern(rgb.copy(), tinte)
        im = Image.fromarray(a[..., :3].copy())
        ql = [(88, 110), (275, 110), (318, 340), (131, 340)]
        f = n3.Flaeche(200, 250, (0, 0, 0))
        f.text((16, 6), t["akte_titel"], n3.font(12), "tinte", fett=True)
        f.block(t["akte"], n3.font(12), 16, 26, 184, "tinte", 15)
        im = f.schrift(im, ql, {"tinte": n3.TINTE})
        qr = [(304, 60), (509, 60), (575, 312), (370, 312)]
        f = n3.Flaeche(220, 250, (0, 0, 0))
        f.text((18, 48), t["bericht"], n3.font(12), "grau", fett=True)
        f.block(t["akte2"], n3.font(12), 18, 66, 176, "tinte", 15)
        im = f.schrift(im, qr, {"tinte": n3.TINTE, "grau": n3.GRAU})
        a[..., :3] = np.asarray(im)


def nr_182():
    """Telefonbuchseite (DE und EN): „Konner, Sahra“ steht absichtlich dreizehnmal da, aber dunkle Schrift auf dem
    graublauen Streifen war schwer zu lesen. Die erste Namenszeile und die rote Mengenangabe stehen jetzt auf einem
    helleren Papierstreifen (Papier dort zwei Stufen heller), die Wiederholungen bleiben wie sie sind."""
    n3 = _n3()
    q = [(399, 88), (488, 106), (406, 309), (301, 291)]          # Namensspalte wie in telefonbuch(), flach 94 × 214
    for name in ("telefonbuchseite", "telefonbuchseite_en"):
        a = bild(NA + name + ".png")
        u, v = n3.flach_uv(q, 94, 214, (a.shape[1], a.shape[0]))
        rgb = a[..., :3].astype(int)
        tinte = (rgb == n3.TINTE).all(-1) | (rgb == n3.ROT).all(-1) | (rgb.sum(-1) < 300)
        streifen = (u > 0) & (u < 92) & (((v > 13) & (v < 30)) | ((v > 194) & (v < 212)))
        m = streifen & ~tinte
        a[m, :3] = np.clip(rgb[m] + 34, 0, 255)


_STERN5 = ["..#..", "#####", ".###.", ".#.#.", "#...#"]


def nr_178():
    """Zeugnis (DE und EN): Der Stern bei „Betragen 1*“ las sich wie „1#“, die Widmung in Rot war blass. Beide
    Sterne (Note und Fußnote) sind jetzt freistehende fünfzackige Pixelsterne, die Widmung steht in dunklerem Rot."""
    n3 = _n3()
    for name in ("zeugnis", "zeugnis_en"):
        a = bild(NA + name + ".png")
        rgb = a[..., :3].copy()
        weg = np.zeros(rgb.shape[:2], bool)
        weg[277:282, 512:517] = rgb[277:282, 512:517].astype(int).sum(-1) < 300
        weg[307:310, 122:126] = rgb[307:310, 122:126].astype(int).sum(-1) < 300
        a[..., :3] = n3.ausbessern(rgb, weg)
        stern = maske(_STERN5)
        stempeln(a, stern, 512, 276, (52, 36, 60))
        stempeln(a, stern, 121, 305, (52, 36, 60))
        a[(a[..., :3] == (150, 40, 60)).all(-1), :3] = (118, 22, 44)


def _handschrift(a, x0, y0, zeilen, farbe, groesse=30, seed=3):
    """Filzstift von Hand: jeder Buchstabe einzeln gesetzt, leicht gedreht (±7°), in der Höhe versetzt und in der
    Größe schwankend, 2 px Strich, auf Pixel gerundet (keine Kantenglättung)."""
    import random
    from PIL import ImageDraw
    n3 = _n3()
    rnd = random.Random(seed)
    for i, z in enumerate(zeilen):
        x = x0 + i * 5 + rnd.randint(-2, 2)
        for ch in z:
            if ch == " ":
                x += groesse // 3 + rnd.randint(0, 2)
                continue
            g = groesse + rnd.randint(-3, 2)
            f = n3.ImageFont.truetype(n3.TTF, g)
            box = f.getbbox(ch)
            w, h = box[2] + 6, g + 12
            m = Image.new("L", (w, h), 0)
            d = ImageDraw.Draw(m)
            d.fontmode = "1"
            d.text((3, 3), ch, font=f, fill=255)
            m = m.rotate(rnd.uniform(-7, 7), resample=Image.NEAREST, expand=True)
            mm = np.asarray(m) > 127
            dy = y0 + i * 34 + rnd.randint(-2, 2)
            ys, xs = np.nonzero(mm)
            if len(xs):
                for ox, oy in ((0, 0), (1, 0), (0, 1)):       # Filzstift: fetter
                    a[ys + dy + oy, xs + x + ox, :3] = farbe
                    a[ys + dy + oy, xs + x + ox, 3] = 255
                x += xs.max() - xs.min() + 2 + rnd.randint(0, 2)


def nr_218():
    """Kritzelei in Testkammer 2 (DE und EN): „DER KUCHEN EXISTIERT NICHT.“ stand in sauberem Computer-Blocksatz,
    obwohl es eine Kritzelei sein soll. Die Zeile ist jetzt von Hand mit Filzstift gesetzt: Buchstaben einzeln,
    schief und ungleich groß. Unterstreichung, Kuchen und Regel 3 bleiben."""
    n3 = _n3()
    for sprache, name in (("de", "kritzelei_kammer_2"), ("en", "kritzelei_kammer_2_en")):
        a = bild(NA + name + ".png")
        rgb = a[..., :3]
        weg = np.zeros(rgb.shape[:2], bool)
        weg[150:262, 30:300] = (rgb[150:262, 30:300] == n3.MARKER).all(-1)
        a[..., :3] = n3.ausbessern(rgb.copy(), weg)
        _handschrift(a, 40, 154, n3.T[sprache]["kritz"], n3.MARKER)


# --- Gegenstände übergreifend (188, 189, 190, 222, 381, 382) -----------------------------------------------------

GE = "game/grafik/gegenstaende/"
_TINTE = (30, 27, 44)


def _rechteck(a, x0, y0, x1, y1, farbe, voll=False):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if voll or y in (y0, y1) or x in (x0, x1):
                a[y, x, :3] = farbe
                a[y, x, 3] = 255


def nr_189():
    """Taste Untertitel: In der Sprechblase stand ein seitlich gedrückter dunkler Haken. Jetzt zwei kurze
    waagerechte Textstriche, der runde Tastenkörper bleibt."""
    a = bild(GE + "taste_untertitel_normal.png")
    weiss = np.array([236, 240, 245], np.uint8)
    for y in range(9, 18):
        for x in range(12, 27):
            if a[y, x, :3].astype(int).sum() < 300:
                a[y, x, :3] = weiss
    for y, x0, x1 in ((11, 14, 24), (14, 14, 21)):
        a[y, x0:x1 + 1, :3] = _TINTE


def nr_188():
    """Fernbedienung mit sechs Tasten: Die Farbflecken drängten sich in einer Ecke. Die rote Starttaste bleibt oben,
    die übrigen Tasten stehen in zwei sauberen Reihen mit einem Gehäusepixel Abstand."""
    a = bild(GE + "billig_fernbedienung_sechs_tasten.png")
    koerper = np.array([192, 203, 220], np.uint8)
    for y in range(8, 19):
        for x in range(7, 23):
            if a[y, x, 3] and not (x <= 7 and a[y, x, :3].astype(int).sum() < 200):
                r, g, b = (int(v) for v in a[y, x, :3])
                if max(r, g, b) - min(r, g, b) > 40 or r + g + b < 250:
                    a[y, x, :3] = koerper
    tasten = [((80, 190, 80), (40, 120, 50)), ((40, 140, 220), (20, 80, 150)), ((240, 210, 70), (170, 140, 30)),
              ((240, 120, 40), (170, 70, 20)), ((60, 210, 220), (30, 130, 140)), ((200, 90, 210), (120, 50, 130))]
    lagen = [(9, 10), (13, 10), (17, 10), (9, 14), (13, 14), (17, 14)]
    for (x, y), (hell, dunkel) in zip(lagen, tasten):
        a[y, x:x + 2, :3] = hell
        a[y + 1, x:x + 2, :3] = dunkel


def nr_190():
    """Brians Schild: Die Fläche zeigte nur Brettfugen, die Pointe („Ich bin nicht der Messias“) fehlte. Ohne Wörter
    (DE/EN): ein schief gemalter Heiligenschein, rot durchgestrichen, auf der oberen Bohle."""
    from scipy import ndimage
    a = bild(GE + "brians_schild.png")
    gelb, rot, kontur = (246, 206, 70), (206, 40, 46), (58, 30, 22)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    w = np.deg2rad(-12)
    u = (xx - 20) * np.cos(w) - (yy - 20) * np.sin(w)
    v = (xx - 20) * np.sin(w) + (yy - 20) * np.cos(w)
    d = (u / 9.0) ** 2 + (v / 3.6) ** 2
    ring = (d <= 1.0) & (d >= 0.42)
    schrift = ring.copy()
    for t in np.linspace(0, 1, 60):
        x, y = int(round(9 + 22 * t)), int(round(27 - 15 * t))
        schrift[y:y + 2, x] = True
    rand = ndimage.binary_dilation(schrift) & ~schrift
    a[rand, :3] = kontur
    a[ring, :3] = gelb
    for t in np.linspace(0, 1, 60):
        x, y = int(round(9 + 22 * t)), int(round(27 - 15 * t))
        a[y:y + 2, x, :3] = rot


def nr_222():
    """Gegenstände mit schwer lesbarer Silhouette: Der Drahtbügel als Antenne sah aus wie eine Halskette (jetzt mit
    dem Haken oben, wie eine Zimmerantenne aus einem Bügel), der Kronleuchter zerfiel in Einzelpixel (Krümel
    unter 4 Pixeln weg), bei den Datteln verschwindet der graue Streifenfleck links."""
    from scipy import ndimage
    a = bild(GE + "drahtkleiderbuegel_antenne.png")
    a[:] = a[::-1].copy()
    k = bild(GE + "kronleuchter.png")
    m = k[..., 3] > 0
    lab, n = ndimage.label(m, structure=np.ones((3, 3)))
    if n:
        gr = ndimage.sum(m, lab, range(1, n + 1))
        k[np.isin(lab, 1 + np.nonzero(gr < 4)[0])] = 0
    d = bild(GE + "datteln.png")
    d[8:21, 0:12] = 0                   # Streifenfleck samt braunen Strichresten
    for y in range(21, 27):
        for x in range(0, 14):
            r, g, b = (int(v) for v in d[y, x, :3])
            if d[y, x, 3] and r - b < 20:
                d[y, x] = 0
    m = d[..., 3] > 0
    lab, n = ndimage.label(m, structure=np.ones((3, 3)))
    if n > 1:
        gr = ndimage.sum(m, lab, range(1, n + 1))
        d[np.isin(lab, 1 + np.nonzero(gr < 6)[0])] = 0


def nr_381():
    """Papiere im Gepäck ähnelten sich: Der Paradenplan trägt die Sonne aus der Nahansicht, das leere Formular einen
    leeren Eingabekasten."""
    a = bild(GE + "paraden_plan.png")
    sonne, rand = (250, 206, 52), (196, 110, 30)
    cx, cy = 13, 29
    for dy in range(-4, 5):
        for dx in range(-4, 5):
            r2 = dx * dx + dy * dy
            if r2 <= 3 or (r2 in (9, 16) and (dx == 0 or dy == 0)) or (r2 == 8):
                if a[cy + dy, cx + dx, 3]:
                    a[cy + dy, cx + dx, :3] = sonne if r2 <= 3 else rand
    f = bild(GE + "leeres_formular.png")
    _rechteck(f, 6, 9, 26, 15, (118, 96, 74))
    for y, x1 in ((5, 20), (19, 16)):
        f[y, 6:x1 + 1, :3] = (176, 150, 118)


def nr_382():
    """Portalgerät: Für eine eigene Form sitzt eine AA-Batterieklappe sichtbar an der Gehäuseseite (Rahmen, Rille,
    kleiner Pluspol)."""
    a = bild(GE + "portalgeraet_leer.png")
    _rechteck(a, 11, 11, 20, 16, (150, 156, 172))
    _rechteck(a, 12, 12, 19, 15, (206, 212, 224), voll=True)
    a[13, 13:18, :3] = (170, 176, 190)
    a[14, 18, :3] = (120, 196, 90)


QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
_RASTER = (150, 161, 185)   # Fugenfarbe aus _bodenraster


def _gemini_details(a, quelle, kaesten, farben=12, schwelle=60):
    """Nur die neuen Details aus einem Gemini-Chat-Bild übernehmen (Sebastian, 20.12.): Bild auf 640×360
    gebracht (BOX), in jedem Kasten die Pixel, die sich vom Spielbild deutlich unterscheiden (ohne die Fugen des
    Bodenrasters, die das Gemini-Bild noch nicht hatte), Löcher gefüllt, Krümel weg, Farben des Details auf
    wenige Töne reduziert (harte Pixelkanten statt JPEG-Rauschen)."""
    from scipy import ndimage
    g = np.asarray(Image.open(QUELLEN / quelle).convert("RGB")).astype(int)
    rgb = a[..., :3].astype(int)
    for x0, y0, x1, y1 in kaesten:
        d = np.abs(g[y0:y1, x0:x1] - rgb[y0:y1, x0:x1]).sum(-1) > schwelle
        d &= ~(rgb[y0:y1, x0:x1] == _RASTER).all(-1)
        d = ndimage.binary_closing(d, iterations=1)
        d = ndimage.binary_fill_holes(d)
        lab, n = ndimage.label(d)
        if n:
            gr = ndimage.sum(d, lab, range(1, n + 1))
            d = np.isin(lab, 1 + np.nonzero(gr >= 6)[0])
        if not d.any():
            continue
        teil = g[y0:y1, x0:x1][d].astype(np.uint8)
        q = Image.fromarray(teil[None]).quantize(colors=farben, method=Image.Quantize.MEDIANCUT)
        pal = np.array(q.getpalette()[:3 * farben]).reshape(-1, 3)
        a[y0:y1, x0:x1][d, :3] = pal[np.asarray(q)[0]]


def nr_90001():
    """Prüfbericht 11.C (ChatGPT 19.12.): Testkammer 1 und 3 wirkten leer. Sebastian hat im Gemini-Chat Spuren
    früherer Testpersonen ergänzt (ohne Wörter und Zahlen): Kammer 1 Strichlisten an der Wand, Brandfleck und
    umgekippter Kaffeebecher; Kammer 3 Warnschild mit Piktogramm, Schleifspur mit Dellen, ein verlorener
    Turnschuh. Eingesetzt in beide Zustände, nach dem Bodenraster (nr_207)."""
    for name in ("w3_bg_testkammer_1_v02", "w3_bg_testkammer_1_offen_v02"):
        _gemini_details(bild(HG + name + ".png"), "tk1_gemini_details.png", [(14, 140, 68, 250), (360, 292, 515, 340)])
    for name in ("w3_bg_testkammer_3_v02", "w3_bg_testkammer_3_offen_v02"):
        _gemini_details(bild(HG + name + ".png"), "tk3_gemini_details.png",
                        [(176, 126, 236, 186), (526, 136, 622, 194), (334, 264, 384, 298)])


KORREKTUREN = {int(k[3:]): f for k, f in dict(globals()).items() if k.startswith("nr_")}

if __name__ == "__main__":
    for nr in sorted(KORREKTUREN):
        KORREKTUREN[nr]()
    speichern()
    print("Korrekturen:", ", ".join(f"Nr {n}" for n in sorted(KORREKTUREN)))
