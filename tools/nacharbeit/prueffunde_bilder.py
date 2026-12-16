"""Bildfunde aus der externen Prüfung (ALLE_FUNDE.csv, Stufe A ff.) an Raumbildern, Gegenständen und Figuren beheben
(ab 12.12.2026).

Wie prueffunde_animation.py: jede Korrektur ist eine Funktion nr_<Fundnummer>, Grundlage ist immer der Stand vor der
Nacharbeit (Git-Stand BASIS), das Skript ist wiederholbar und schreibt nur Bilder, deren Pixel sich ändern.
Nahansichten mit Schrift entstehen in tools/nahansichten_*.py (dort Nr 12/387 Kreide, Nr 13 Satzung, Nr 14 Kalender).

Aufruf: python3 tools/nacharbeit/prueffunde_bilder.py
"""
import io
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
BASIS = "2953638e"   # main vor der Nacharbeit (PR 120)
# Bilder, die nach BASIS von anderen Werkzeugen geändert wurden (Hafen: Tintenfisch als Gegenstand im Netz, 12.12.;
# Stadion-Parade): für sie ist der spätere Stand die Grundlage, sonst kämen deren Änderungen wieder weg.
STAND = {"game/grafik/hintergruende/w2_bg_hafen_syrakus_v02.png": "3de718bd",
         "game/grafik/hintergruende/w2_bg_stadion_parade_v01.png": "3de718bd"}
_bilder = {}


def bild(pfad):
    """Bild aus dem Git-Stand BASIS (RGBA-Feld zum Bearbeiten), einmal je Lauf."""
    if pfad not in _bilder:
        roh = subprocess.run(["git", "-C", str(R), "show", f"{STAND.get(pfad, BASIS)}:{pfad}"], capture_output=True, check=True).stdout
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


def hell(a):
    return a[..., :3].astype(int) @ np.array([299, 587, 114]) // 1000


def nr_387():
    """Kreidekritzelei am Luftschloss (mit Nr 12): die grauen Striche neben dem Torbogen hoben sich kaum von der
    hellen Wand ab. Striche (deutlich dunkler als die Wand ringsum) werden dunkelviolett, Halbtöne violett."""
    a = bild("game/grafik/hintergruende/w1_bg_luftschloss_v01.png")
    x0, y0, x1, y1 = 866, 138, 928, 192
    feld = a[y0:y1, x0:x1]
    h = hell(feld)
    wand = np.median(h)
    stark = h < wand - 45
    mittel = (h < wand - 18) & ~stark
    feld[stark, :3] = (92, 60, 128)
    feld[mittel, :3] = (150, 120, 178)


def _muster(a, x0, y0, zeilen, farben):
    for dy, z in enumerate(zeilen):
        for dx, ch in enumerate(z):
            if ch != ".":
                a[y0 + dy, x0 + dx] = (*farben[ch], 255)


def nr_11():
    """Teetasse mit Thunfisch (Prolog): der zweite Zustand war nur ein glatter rosa Spiegel. Drei kantige
    Fischstücke in den Farben der offenen Dose ragen über die Flüssigkeit; Tasse und Untertasse bleiben."""
    a = bild("game/grafik/gegenstaende/teetasse_gefuellt.png")
    farben = {"k": (232, 183, 150), "h": (246, 117, 122), "e": (184, 111, 80), "g": (115, 62, 57)}
    stueck = [".kk.", "kkke", "khee", "ggg."]
    for x0, y0 in ((11, 3), (18, 2), (25, 4)):
        _muster(a, x0, y0, stueck, farben)


def nr_15():
    """Handy (Prolog): fast einfarbiges schiefes Rechteck. Ein kurzer Lautsprecherschlitz oben und eine schmale
    blaugraue Glasspiegelung quer über die obere Bildschirmhälfte machen es auf einen Blick zum Telefon."""
    a = bild("game/grafik/gegenstaende/handy.png")
    schirm = (25, 60, 62)
    for x in range(18, 22):                                  # Lautsprecherschlitz
        a[5, x] = (90, 105, 136, 255)
    for y in range(6, 12):                                   # Spiegelung oben rechts, schräg wie das Gerät
        x = 26 - (y - 6)
        for dx, farbe in ((0, (90, 105, 136)), (1, (58, 68, 102))):
            if tuple(a[y, x + dx, :3]) == schirm:
                a[y, x + dx] = (*farbe, 255)
    a[7, 25] = (139, 155, 180, 255)                          # Lichtpunkt am Anfang der Spiegelung
    for y in range(9, 13):                                   # zweiter, kurzer Streif
        x = 26 - (y - 6) + 3
        if tuple(a[y, x, :3]) == schirm:
            a[y, x] = (58, 68, 102, 255)
    _kontur_aufhellen(a)


def _kontur_aufhellen(a):
    """Prüffund 64: Die Außenkontur dunkler Gegenstände war fast so dunkel wie die Leiste (24, 20, 37), auf dunklem
    Grund verschwand die Form. Die äußere Pixelreihe wird, wo sie dunkel ist, blaugrau, oben/links heller
    (Licht von oben links)."""
    deckend = a[..., 3] > 0
    rand = np.zeros_like(deckend)
    rand[1:] |= ~deckend[:-1]
    rand[:-1] |= ~deckend[1:]
    rand[:, 1:] |= ~deckend[:, :-1]
    rand[:, :-1] |= ~deckend[:, 1:]
    for y, x in zip(*np.nonzero(deckend & rand & (hell(a) < 60))):
        oben_links = (y == 0 or not deckend[y - 1, x]) or (x == 0 or not deckend[y, x - 1])
        a[y, x] = (90, 105, 136, 255) if oben_links else (58, 68, 102, 255)


def nr_64():
    """Dunkle Gegenstände in der Leiste (Sichtprüfung der Oberfläche): Kontur wie beim Handy."""
    for name in ("fackel_buendel", "flasche_gross", "flasche_klein", "bananenschale_faulig", "schallplatte"):
        _kontur_aufhellen(bild(f"game/grafik/gegenstaende/{name}.png"))


def _klinge_senken(c, dy=3):
    """Klinge im Maul der Schmiede-Ziege (nach rechts blickend) um dy tiefer setzen. Klinge = alle nicht weißen
    Pixel rechts vor dem Kopf (rechts der vordersten weißen Spalte der Schnauze) oberhalb des Barts; dazu die
    Metallpixel auf dem Nasenrücken, die weiß werden. Die gesenkte Klinge liegt hinter dem Kopf: die Lippen
    schließen davor."""
    a = c[..., 3] > 0
    rgb = c[..., :3].astype(int)
    weiss = a & (rgb.min(2) >= 240)
    metall = a & np.isin(rgb @ [65536, 256, 1], [139 * 65536 + 155 * 256 + 180, 192 * 65536 + 203 * 256 + 220])
    ys, xs = np.nonzero(weiss[:50])
    front = xs.max()                                            # Schnauzenspitze
    zeile_front = int(np.median(ys[xs >= front - 1]))
    klinge = np.zeros_like(a)
    klinge[:zeile_front + 3, front + 1:] = a[:zeile_front + 3, front + 1:]
    # Metall auf der Schnauze (die letzten 5 Spalten vor der Spitze, um die Nasenzeile) wird Fell
    fell = np.zeros_like(a)
    fell[zeile_front - 4:zeile_front + 2, front - 5:front + 1] = metall[zeile_front - 4:zeile_front + 2, front - 5:front + 1]
    n = c.copy()
    teil = np.zeros_like(c)
    teil[klinge] = c[klinge]
    n[klinge] = 0
    n[fell] = (255, 255, 255, 255)
    teil = np.roll(teil, dy, 0)
    vor_kopf = np.zeros_like(a)
    vor_kopf[:, front + 2:] = True                              # vor der Schnauze liegt die Klinge vorn (sonst Lücke)
    m = (teil[..., 3] > 0) & ((n[..., 3] == 0) | vor_kopf)
    n[m] = teil[m]
    # Schnauze vorn wieder mit Umriss schließen, wo vorher die Klinge anlag
    leer = n[..., 3] == 0
    for y in range(zeile_front - 5, zeile_front + 3):
        for x in range(front - 5, front + 2):
            if n[y, x, 3] and n[y, x, :3].min() >= 240 and (leer[y, x + 1] or leer[y - 1, x] or leer[y + 1, x]):
                n[y, x] = (38, 43, 68, 255)
    return n


def nr_10():
    """Schmiede-Ziege: das Metallstück im Maul verlängerte genau den Nasenrücken und las sich als Horn auf der
    Schnauze. Die Klinge sitzt jetzt 3 px tiefer und kommt hinter den Lippen hervor (Ruhe, Reden, Laufen und
    das erste Drehbild; die Gehbilder tragen sie schon tiefer)."""
    pfad = "game/grafik/figuren/schmiede_ziege.png"
    a = bild(pfad)
    W, H = 200, 97
    for k in range(21):
        a[:, k * W:(k + 1) * W] = _klinge_senken(a[:, k * W:(k + 1) * W])


def nr_16():
    """Wohnzimmer, Prolog: das saubere Rechteck im Staub auf dem Couchtisch (dort lag Opas Fernbedienung,
    P0_WOHN_MAX_0140) war eine strukturlose Fläche wie übermalt. Es bleibt als Rechteck (der Gag braucht es), zeigt
    aber jetzt die Holzmaserung des Tischs: gebrochene dunkle Faserlinien und einzelne helle Lichter.
    Die Abend- und Geburtstagsfassung zeigen dort die Kreidelinie (FI_WOHN) mit Maserung, sie bleiben.
    Das helle Tapetenrechteck ist der verblasste Platz eines abgehängten Bilds (Nagel oben), es bekommt
    einen weicheren, unregelmäßigen Rand aus Zwischenstufen zwischen Tapete und Rechteck."""
    a = bild("game/grafik/hintergruende/w0_bg_wohnzimmer_v03.png")
    innen = (174, 123, 80)
    dunkel, licht = (162, 110, 70), (186, 134, 88)        # Zwischenstufen: Maserung, keine Schriftzeilen
    x0, x1, y0, y1 = 343, 373, 241, 250
    feld = a[y0:y1, x0:x1]
    ist_innen = (feld[..., :3] == innen).all(2)
    rng = np.random.default_rng(16)
    for y in range(0, y1 - y0):
        if y % 4 == 1:                                   # Faserlinie, gebrochen
            x = int(rng.integers(0, 6))
            while x < x1 - x0:
                lang = int(rng.integers(3, 8))
                for xx in range(x, min(x + lang, x1 - x0)):
                    if ist_innen[y, xx]:
                        feld[y, xx, :3] = dunkel
                x += lang + int(rng.integers(3, 9))
        elif y % 4 == 3:
            for xx in rng.integers(0, x1 - x0, 3):
                if ist_innen[y, xx]:
                    feld[y, xx, :3] = licht
    _tapete_weich(a)


def _tapete_weich(a):
    """Harte Kante des verblassten Tapetenrechtecks (etwa x 340–395, y 80–147) eine Stufe weicher: Randpixel
    außen bekommen zufällig verteilt (fester Startwert) die Mischfarbe aus Rechteck und Tapete, innen eine dunklere Stufe."""
    x0, x1, y0, y1 = 336, 400, 76, 152
    feld = a[y0:y1, x0:x1, :3].astype(int)
    from scipy import ndimage as nd
    hell = (feld == (234, 205, 162)).all(2)                     # Grundfarbe des verblassten Rechtecks
    hell = nd.binary_fill_holes(nd.binary_closing(hell, np.ones((5, 5))))
    rand = nd.binary_dilation(hell, np.ones((3, 3))) & ~hell
    innen_rand = hell & ~nd.binary_erosion(hell, np.ones((3, 3)))
    mittel_hell = feld[hell].mean(0)
    rng = np.random.default_rng(161)
    for y, x in zip(*np.nonzero(rand)):
        if rng.random() < 0.6:
            a[y0 + y, x0 + x, :3] = ((feld[y, x] + mittel_hell) / 2).astype(np.uint8)
    for y, x in zip(*np.nonzero(innen_rand)):
        if rng.random() < 0.4:
            a[y0 + y, x0 + x, :3] = ((feld[y, x] * 2 + feld[~hell].mean(0)) / 3).astype(np.uint8)


GLYPHEN = {
    "1": [".#.", "##.", ".#.", ".#.", "###"],
    "/": ["..#", "..#", ".#.", "#..", "#.."],
    "6": [".##", "#..", "##.", "#.#", ".#."],
    "§": [".##", "#..", ".#.", "#.#", ".#.", "..#", "##."],
}


def _zeichen(a, x, y, text, farbe, schraeg=0.0, s=1):
    """Kleine gemalte Zeichen (3 px breit, mal s) ins Bild; schraeg: Höhenversatz je Pixel nach rechts."""
    x_anf = x
    for ch in text:
        g = GLYPHEN[ch]
        for dy, z in enumerate(g):
            for dx, c in enumerate(z):
                if c == "#":
                    for sy in range(s):
                        for sx in range(s):
                            xx = x + dx * s + sx
                            a[y + dy * s + sy + round((xx - x_anf) * schraeg), xx, :3] = farbe
        x += (len(g[0]) + 1) * s


def _zeilen(a, x0, x1, y0, n, abstand, farbe, schraeg, rng, luecken=True):
    """Angedeutete Schriftzeilen: gebrochene 1-px-Striche entlang der Schildneigung."""
    for i in range(n):
        x = x0
        while x < x1:
            lang = int(rng.integers(3, 8))
            for xx in range(x, min(x + lang, x1)):
                a[y0 + i * abstand + round((xx - x0) * schraeg), xx, :3] = farbe
            x += lang + (int(rng.integers(2, 4)) if luecken else 1)


def nr_18():
    """Leere Schilder in Welt 1 (Gemini G2-19): sprachneutral füllen, keine Wörter ins Hintergrundbild (DE/EN).
    Abstellkammer 1: „1/6“ (den Wortlaut liest Max beim Ansehen); Brückenschild der Trollbrücke: Paragrafenzeichen
    und angedeutete Zeilen (es ist die Märchen-Satzung); Torschild am Wasserschloss: angedeutete Zeilen."""
    rng = np.random.default_rng(18)
    a = bild("game/grafik/hintergruende/w1_bg_abstellkammer_1_v01.png")
    _zeichen(a, 231, 101, "1/6", (40, 26, 24), schraeg=-0.08, s=2)
    a = bild("game/grafik/hintergruende/w1_bg_trollbruecke_v01.png")
    hell = (226, 206, 160)                                   # aufgemalte helle Schrift, hebt sich von der Maserung ab
    _zeichen(a, 97, 122, "§", hell, schraeg=-0.17, s=2)
    _zeilen(a, 108, 158, 124, 3, 9, hell, -0.17, rng)
    a = bild("game/grafik/hintergruende/w1_bg_wasserschloss_v01.png")
    _zeilen(a, 312, 350, 114, 2, 6, (70, 46, 30), -0.1, rng)


def nr_7():
    """Goblin-Bergwerk: im dunklen Vordergrund wechselt die Bodentönung genau auf der Bildmitte (Naht der zwei
    Bildhälften), die Schienen enden fast auf derselben Achse. Die Helligkeit wird zeilenweise über 48 px beiderseits
    der Naht angeglichen (je Seite die halbe Differenz, nach außen auslaufend); die Schienen bekommen einen
    Prellbock aus Holz als klares Ende. Die Streikschilder bleiben leer, die Streiklinie am Boden bleibt."""
    a = bild("game/grafik/hintergruende/w1_bg_bergwerk_v01.png")
    from scipy import ndimage as nd
    f = a[..., :3].astype(float)
    links = f[:, 616:640].mean(1)
    rechts = f[:, 640:664].mean(1)
    links = nd.uniform_filter1d(links, 15, axis=0)
    rechts = nd.uniform_filter1d(rechts, 15, axis=0)
    mitte = (links + rechts) / 2
    B = 48
    for y in range(195, 360):
        for x in range(640 - B, 640 + B):
            if x < 640:
                gew = (x - (640 - B)) / B
                ziel = mitte[y] / np.maximum(links[y], 1)
            else:
                gew = ((640 + B) - x) / B
                ziel = mitte[y] / np.maximum(rechts[y], 1)
            k = 1 + (ziel - 1) * gew
            a[y, x, :3] = np.clip(f[y, x] * k, 0, 255).astype(np.uint8)
    # Prellbock am Schienenende: Querbalken mit Umriss, dahinter zwei kurze Streben
    holz, hell, umriss = (104, 72, 46), (140, 102, 66), (30, 20, 16)
    for y in range(232, 251):
        for x in range(666, 673):
            rand = x in (666, 672) or y in (232, 250)
            a[y, x, :3] = umriss if rand else (hell if x == 667 else holz)
    for i in range(6):
        a[238 + i, 673 + i // 2, :3] = umriss
        a[244 + i, 673 + i // 2, :3] = umriss


def nr_376():
    """Rune an der Rune-Tür (Bergwerk): ein fast einfarbiger lila Fleck ohne Form. Der Fleck wird Tür und darauf
    eine eingeritzte, leuchtende Rune gemalt: Stab und zwei gerade Facetten nach oben, dunkle Kerbe, helle Lichtkante rechts.
    Die offene Tür (Prop rune_tuer_offen) zeigt das Türinnere, dort gehört keine Rune hin."""
    a = bild("game/grafik/hintergruende/w1_bg_bergwerk_v01.png")
    x0, x1, y0, y1 = 1105, 1145, 138, 178
    feld = a[y0:y1, x0:x1]
    lila = (np.abs(feld[..., :3].astype(int) - (114, 76, 142)).sum(2) < 60) | \
           ((feld[..., 2].astype(int) - feld[..., 1].astype(int)) > 25)
    from scipy import ndimage as nd
    lila = nd.binary_dilation(lila, np.ones((3, 3))) & ~((feld[..., :3].astype(int).sum(2)) < 120)
    feld[lila, :3] = (91, 76, 69)                            # Türholz
    kerbe, leuchten, licht = (70, 40, 110), (150, 100, 210), (215, 190, 245)
    def strich(p, q):
        n = max(abs(q[0] - p[0]), abs(q[1] - p[1])) + 1
        for i in range(n):
            x = round(p[0] + (q[0] - p[0]) * i / max(n - 1, 1))
            y = round(p[1] + (q[1] - p[1]) * i / max(n - 1, 1))
            a[y, x, :3] = kerbe
            a[y, x + 1, :3] = leuchten
            a[y, x + 2, :3] = licht
    strich((1120, 146), (1120, 172))                        # Stab
    strich((1119, 157), (1113, 148))                        # zwei Facetten nach oben (wie die Rune Algiz,
    strich((1121, 157), (1127, 148))                        # kein lateinischer Buchstabe)


def nr_8():
    """Smaugis Abstellkammern, aufgeräumt: im ganzen Raum änderten sich 50,6 % der Pixel, die Fackel war weg.
    Jetzt kommen nur die zwei Lagerflächen (Kisten links, Kisten rechts neben der Tür) aus der aufgeräumten
    Fassung, alles andere (Fackel mit Schein, Tür, Gold, Bodenplatten, Balken) aus dem Grundbild."""
    grund = bild("game/grafik/hintergruende/w1_bg_abstellkammern_v01.png").astype(float)
    a = bild("game/grafik/hintergruende/w1_bg_abstellkammern_aufgeraeumt_v01.png")
    auf = a.astype(float)
    gew = np.zeros(a.shape[:2])
    for x0, y0, x1, y1 in ((82, 138, 268, 232), (468, 140, 512, 222)):
        gew[y0:y1, x0:x1] = 1.0
    # harte Kante statt Mischung: die Raumbilder haben eine feste Palette (tools/raumfarben.py)
    a[...] = np.where(gew[..., None] > 0, auf, grund).astype(np.uint8)


def nr_41():
    """Sphinx ohne Nase: beim Nasenbruch änderte sich das halbe Bild (Wolken, Sand, Hellflächen am Körper).
    Jetzt ist der Zustand das Grundbild, nur das beschädigte Profil und die Nase im Sand samt Schatten kommen
    aus der zweiten Fassung (Maske aus dem Pixelvergleich in zwei Kästen, geschlossen, kleine Flecken weg).
    Die Steinkugel bleibt (Nr 65 lassen: sie ist der Gag W2_SPHX_MAX_0070 und hat einen Hotspot)."""
    from scipy import ndimage
    grund = bild("game/grafik/hintergruende/w2_bg_sphinx_v01.png")
    a = bild("game/grafik/hintergruende/w2_bg_sphinx_ohne_nase_v01.png")
    d = np.abs(grund[..., :3].astype(int) - a[..., :3].astype(int)).sum(2)
    kaesten = ((515, 40, 615, 150), (490, 235, 600, 300))
    m = np.zeros(d.shape, bool)
    box = np.zeros(d.shape, bool)
    for x0, y0, x1, y1 in kaesten:
        m[y0:y1, x0:x1] = d[y0:y1, x0:x1] > 45
        box[y0:y1, x0:x1] = True
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=3))
    lab, n = ndimage.label(m)
    groesse = ndimage.sum(m, lab, range(1, n + 1))
    m = ndimage.binary_dilation(np.isin(lab, 1 + np.nonzero(groesse >= 30)[0]), iterations=2) & box
    a[...] = np.where(m[..., None], a, grund)


def nr_43():
    """Stadion zur Parade: das ganze Panorama war neu gemalt (Köpfe, Zelt, Steine weicher, 64 % geändert). Jetzt ist
    das Grundbild die Unterlage; aus der Paradefassung kommen nur Girlanden (grünes Laub samt Blüten), Wimpel,
    Konfetti, der schiefe Glockenturm, der Wurfhebel und die Wimpelleine rechts, jeweils mit ihren dunklen Umrissen.
    Kleine bunte Reste mitten in der Menge (halbe Fahnen) bleiben weg."""
    from scipy import ndimage
    grund = bild("game/grafik/hintergruende/w2_bg_stadion_v01.png")
    a = bild("game/grafik/hintergruende/w2_bg_stadion_parade_v01.png")
    g, p = grund[..., :3].astype(int), a[..., :3].astype(int)
    d = np.abs(g - p).sum(2)
    satt = lambda x: x.max(2) - x.min(2)  # noqa: E731
    sp = satt(p)
    rot, gruen, blau = p[..., 0], p[..., 1], p[..., 2]
    laub = (gruen > rot + 8) & (gruen > blau + 8) & (d > 40)
    bunt = (d > 70) & (sp - satt(g) > 45) & (sp > 70)
    lab, n = ndimage.label(bunt)
    if n:
        groesse = ndimage.sum(bunt, lab, range(1, n + 1))
        ys = ndimage.center_of_mass(bunt, lab, range(1, n + 1))
        weg = [i + 1 for i in range(n) if groesse[i] < 30 and 95 < ys[i][0] < 150]
        bunt &= ~np.isin(lab, weg)
    kern = ndimage.binary_closing(laub | bunt, iterations=1)
    dunkel = p.sum(2) < 330
    m = kern | (ndimage.binary_dilation(kern, iterations=2) & (d > 50) & dunkel)
    leine = ndimage.binary_dilation(bunt, structure=np.ones((3, 9), bool)) & (d > 60) & dunkel
    m |= leine
    boden = np.zeros_like(m)                                 # Konfetti: kleine Flecken auf dem Sand
    boden[185:] = d[185:] > 80
    lab, n = ndimage.label(boden)
    if n:
        groesse = ndimage.sum(boden, lab, range(1, n + 1))
        m |= np.isin(lab, 1 + np.nonzero(groesse <= 12)[0])
    for x0, y0, x1, y1 in ((80, 165, 175, 225), (1185, 0, 1250, 140), (1070, 160, 1280, 235)):
        m[y0:y1, x0:x1] |= d[y0:y1, x0:x1] > 30
    a[..., :3] = np.where(m[..., None], p, g).astype(np.uint8)


def nr_220():
    """Kanal-7-Rückkehr (Hermes winkt, Zweibild-Schleife): in Bild 2 stand zwischen den linken Säulen eine kleine
    braune Figur, die in Bild 1 fehlt, und blinkte deshalb. Die Figur ist weg; an ihrer Stelle steht der
    Hintergrund (Bäume, Boden zwischen den Säulen) aus Bild 1."""
    from scipy import ndimage
    eins = bild("game/grafik/einblendungen/kanal7_rueckkehr_1.png")
    a = bild("game/grafik/einblendungen/kanal7_rueckkehr_2.png")
    d = np.abs(eins.astype(int) - a.astype(int)).sum(2)
    m = np.zeros(d.shape, bool)
    m[64:98, 4:21] = d[64:98, 4:21] > 40
    m = ndimage.binary_dilation(ndimage.binary_closing(m, iterations=2), iterations=1)
    m[:, :4] = False
    a[m] = eins[m]


def nr_212():
    """Fondue-Fabrik (zu und offen): eine 1 px breite dunkle Montagenaht bei x 320 lief über den Boden (y 225 bis
    359). Wo die Spalte deutlich dunkler ist als beide Nachbarn, übernimmt sie den linken Nachbarpixel."""
    for name in ("w4_bg_fondue_fabrik_v01", "w4_bg_fondue_fabrik_offen_v01"):
        a = bild(f"game/grafik/hintergruende/{name}.png")
        h = hell(a)
        naht = (h[:, 320] < h[:, 319] - 25) & (h[:, 320] < h[:, 321] - 25)
        naht[:200] = False
        a[naht, 320] = a[naht, 319]


def nr_49():
    """Geordnetes Testbild: die sortierten Balken trugen in den obersten Zeilen Reste fremder Balkenfarben, in den
    Flächen steckten helle Punkte. Je Balken (Vorderseite und Schattenseite) bilden die zwei häufigsten Farben die
    Fläche; was ganz von ihr umschlossen ist oder in den obersten zwei Zeilen liegt, nimmt die Farbe des nächsten
    Flächenpixels an. Geometrie, Kanten und das Wandrauschen bleiben."""
    from scipy import ndimage
    a = bild("game/grafik/hintergruende/w4_bg_testbild_geordnet_v01.png")
    rgb = a[..., :3].astype(int)
    for x0, x1 in ((109, 162), (171, 224), (233, 284), (295, 345), (357, 407), (416, 469), (478, 531)):
        feld = rgb[:262, x0:x1]
        f, n = np.unique(feld[20:240].reshape(-1, 3), axis=0, return_counts=True)
        haupt = f[np.argsort(-n)[:2]]
        nah = np.min([np.abs(feld - c).sum(2) for c in haupt], axis=0) <= 45
        flaeche = ndimage.binary_opening(nah, iterations=1)
        loch = ndimage.binary_fill_holes(flaeche) & ~nah
        oben = np.zeros_like(nah)
        oben[:2] = ndimage.binary_dilation(flaeche, iterations=3)[:2] & ~nah[:2]
        hellwert = feld @ np.array([299, 587, 114]) // 1000
        grell = (hellwert > (haupt @ np.array([299, 587, 114]) // 1000).max() + 50) \
            & ndimage.binary_dilation(flaeche, iterations=2)
        fehler = loch | oben | ndimage.binary_dilation(grell, iterations=1) & ~flaeche | grell
        quelle = flaeche & ~fehler
        _, (iy, ix) = ndimage.distance_transform_edt(~quelle, return_indices=True)
        teil = a[:262, x0:x1]
        teil[fehler] = teil[iy[fehler], ix[fehler]]


def nr_44():
    """Vereiste Energiezelle im Kern: der Reif war weiß auf weißer Wand und las sich als grauer Stab. In der
    oberen Hälfte des Glases wird der Reif hellcyan (Halbtöne kühler Mittelton), an der Fassung sitzen zwei
    kleine Eiskristalle."""
    a = bild("game/grafik/hintergruende/w3_bg_kern_vereist_v02.png")
    feld = a[166:197, 309:331]
    h = hell(feld)
    feld[h >= 225, :3] = (176, 228, 242)
    feld[(h >= 130) & (h < 225), :3] = (110, 190, 222)
    farben = {"c": (70, 160, 205), "w": (176, 228, 242), "k": (5, 7, 20)}
    _muster(a, 304, 209, ["..k.", ".kwk", "kwck", "kcck", ".kk."], farben)       # Kristall links an der Fassung
    _muster(a, 331, 210, [".k..", "kwk.", "kcwk", "kcck", ".kk."], farben)       # rechts


def nr_42():
    """Finale Dachboden, Bodenluke: zwischen finale und finale2 wanderte die Riegelgruppe nach links, der
    Lukenumriss lag anders. Jetzt hat finale2 den Riegel und die Luke aus finale (gemeinsame Grundplatte),
    abgedunkelt mit dem Helligkeitsverhältnis beider Bilder (in finale2 brennt kein warmes Licht), am Rand
    weich in finale2 übergeleitet und auf dessen Farben gerechnet. Die Lampe bleibt die ausgeschaltete aus
    finale2 (die blinkende Lampe ist ein Effekt im Layout, pos 507/290)."""
    from scipy import ndimage
    an = bild("game/grafik/hintergruende/w0_bg_dachboden_finale_v01.png")[..., :3].astype(float)
    b = bild("game/grafik/hintergruende/w0_bg_dachboden_finale2_v01.png")
    bn = b[..., :3].astype(float)
    weich = lambda x: np.stack([ndimage.gaussian_filter(x[..., c], 10) for c in range(3)], -1) + 1  # noqa: E731
    dunkel = weich(bn) / weich(an)
    kern = np.zeros(an.shape[:2])
    kern[272:336, 418:620] = 1
    w = np.clip(ndimage.gaussian_filter(kern, 5) * 2, 0, 1)
    m = w > 0.02
    neu = w[m, None] * np.clip(an[m] * dunkel[m], 0, 255) + (1 - w[m, None]) * bn[m]
    pal = np.unique(bn.reshape(-1, 3), axis=0)
    idx = np.concatenate([((neu[i:i + 4000, None, :] - pal[None]) ** 2).sum(-1).argmin(1)
                          for i in range(0, len(neu), 4000)])
    lampe = bn[268:298, 496:522].copy()
    b[..., :3][m] = pal[idx].astype(np.uint8)
    b[268:298, 494:520, :3] = lampe.astype(np.uint8)


def nr_68():
    """Finale Dachboden (beide Fassungen): der Ohrensessel war graubeige statt olivgrün wie im Prolog. Im Umriss
    des Sessels (Staubsauger, Umrisslinien und sehr dunkle Pixel ausgenommen) bekommt jeder Pixel den
    Olivton des Prolog-Sessels (Farbton 45°, Sättigung ×1,2), Helligkeit und Schattierung bleiben."""
    from PIL import ImageDraw
    umriss = [(488, 157), (495, 155), (538, 156), (543, 160), (547, 166), (547, 205), (540, 211), (527, 226),
              (521, 240), (518, 256), (505, 253), (475, 253), (463, 256), (461, 248), (458, 225), (454, 214),
              (456, 204), (463, 201), (487, 201), (487, 165)]
    maske = Image.new("L", (640, 360), 0)
    ImageDraw.Draw(maske).polygon(umriss, fill=1)
    m = np.asarray(maske).astype(bool)
    for name in ("w0_bg_dachboden_finale_v01", "w0_bg_dachboden_finale2_v01"):
        a = bild(f"game/grafik/hintergruende/{name}.png")
        hsv = np.asarray(Image.fromarray(a[..., :3]).convert("HSV")).astype(float)
        sel = m & (a[..., 0] >= a[..., 2]) & (hsv[..., 1] < 0.6 * 255) & (hsv[..., 2] > 45)
        hsv[..., 0][sel] = 45 / 360 * 255
        hsv[..., 1][sel] = np.clip(hsv[..., 1][sel] * 1.2, 0, 255)
        a[..., :3][sel] = np.asarray(Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB"))[sel]


def nr_47():
    """Testkammer 2 (beide Fassungen): Kritzelei und Regeltafel bestanden nur aus Wellen und Punkten. Jetzt steht
    links neben der Kritzelei ein eigenes Zeichen (durchgestrichene Torte mit Kerze, wie auf der Nahansicht) und oben auf der
    Regeltafel eine große fette 3 (Regel 3). Wortlaut weiter über die Nahansicht."""
    torte = ["k......k......k",          # Torte mit Kerze, durchgestrichen wie auf der Nahansicht
             ".k.....k.....k.",
             "..k...kkk...k..",
             ".kkkkkkkkkkkkk.",
             ".k..k.....k..k.",
             ".k.k.k.k.k.k.k.",
             ".kk.k.kkk.k.kk.",
             ".k....k.k....k.",
             ".kkkkkkkkkkkkk.",
             ".k.k.......k.k.",
             ".kk.........kk.",
             "kkkkkkkkkkkkkkk"]
    drei = ["kkkkkk", "kkkkkk", "....kk", "..kkkk", "..kkkk", "....kk", "....kk", "kkkkkk", "kkkkkk"]
    for name in ("w3_bg_testkammer_2_v02", "w3_bg_testkammer_2_laser_gestoert_v02"):
        a = bild(f"game/grafik/hintergruende/{name}.png")
        papier = tuple(int(v) for v in a[237, 360, :3])
        a[236:247, 358:375, :3] = papier
        farben = {"k": (19, 21, 35)}
        _muster(a, 360, 237, drei, farben)
        _muster(a, 368, 241, ["kkkkk"], farben)
        _muster(a, 272, 226, torte, farben)


def nr_50():
    """Zappmanns Studio, Applausschild: die Leuchtfläche war leer, „Applaus aus“ änderte nur einen Streifen. Jetzt
    zeigt die rote Fläche zwei klatschende Hände mit Schwunglinien (Gemini, kein Wort, DE und EN gleich); in den
    beiden Applaus-aus-Fassungen ist das ganze Schild samt Händen dunkel (Helligkeit × 0,42)."""
    leuchtend = {}
    for name in ("w4_bg_zappmanns_studio_v01", "w4_bg_zappmanns_studio_quote_rot_v01"):
        a = bild(f"game/grafik/hintergruende/{name}.png")
        _gemini_einbau(a, "50_applaus", (400, 88, 496, 142), (424, 107, 483, 123))
        leuchtend[name] = a
    for aus, an in (("w4_bg_zappmanns_studio_applaus_aus_v01", "w4_bg_zappmanns_studio_v01"),
                    ("w4_bg_zappmanns_studio_applaus_aus_quote_rot_v01", "w4_bg_zappmanns_studio_quote_rot_v01")):
        a = bild(f"game/grafik/hintergruende/{aus}.png")
        schild = leuchtend[an][103:126, 418:489, :3].astype(float)
        a[103:126, 418:489, :3] = (schild * 0.42).astype(np.uint8)


def nr_59():
    """Essigkrug aus der Werkstatt und Traubensaftkrug aus der Palastküche waren pixelgleich. Der Werkstattkrug
    (essigkrug_*, alle drei Zustände) bekommt ein bleibendes weißes Band um den Hals (zwei Zeilen hell, eine
    Schattenzeile darunter, nur auf Tonpixeln, der Umriss bleibt)."""
    for zustand in ("essig", "wein", "traubensaft"):
        a = bild(f"game/grafik/gegenstaende/essigkrug_{zustand}.png")
        for y, farbe in ((8, (244, 240, 226)), (9, (244, 240, 226)), (10, (196, 188, 172))):
            zeile = a[y, 8:17]
            ton = (zeile[:, 3] > 0) & (zeile[:, :3].astype(int).sum(1) > 300)
            zeile[ton, :3] = farbe


def nr_61():
    """Fladen roh: sah aus wie der Fladen mit Datteln. Zwei klar getrennte helle Zwiebelringe (hell lila-weiß, unten
    rechts ein Schattenton) liegen jetzt in den freien Teigflächen rechts. Am Fladen mit Kruste ist die Kerbe im
    linken Rand (Zeilen 14 bis 17) mit dem Krustenrand darunter geschlossen."""
    a = bild("game/grafik/gegenstaende/fladen_roh.png")
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    for cx, cy in ((34.5, 9.5), (34.0, 25.0)):
        r = np.hypot(xx - cx, yy - cy)
        rand = (r > 2.5) & (r <= 3.3) & (a[..., 3] > 0)
        ring = (r >= 1.5) & (r <= 2.5) & (a[..., 3] > 0)
        a[rand, :3] = (138, 92, 146)
        a[ring, :3] = (246, 236, 250)
    k = bild("game/grafik/gegenstaende/fladen_mit_kruste.png")
    k[14:18, 0:8] = k[21, 0:8]


QUELLEN_GEMINI = R / "tools/nacharbeit/quellen/gemini_bilder"


def _gemini_einbau(a, name, kasten, maske_kasten, grund=None, schwelle=60):
    """Gemini-Nachmalung eines Ausschnitts einsetzen (Quelle schon auf Ausschnittgröße verkleinert, siehe
    docs/ki-protokoll.csv, Freigabe grafik-animation-gemini): auf die Farben des Bilds rechnen, nur Pixel, die
    sich deutlich ändern, im Maskenkasten (geschlossen, Löcher gefüllt, kleine Flecken weg) übernehmen.
    grund: Bild, gegen das verglichen wird (sonst a selbst)."""
    from scipy import ndimage
    x0, y0, x1, y1 = kasten
    grund = a if grund is None else grund
    t = grund[y0:y1, x0:x1, :3].astype(float)
    g = np.asarray(Image.open(QUELLEN_GEMINI / f"{name}.png").convert("RGB")).astype(float)
    pal = np.unique(grund[..., :3].reshape(-1, 3), axis=0).astype(float)
    q = g.reshape(-1, 3)
    idx = np.concatenate([((q[i:i + 4000, None, :] - pal[None]) ** 2).sum(-1).argmin(1) for i in range(0, len(q), 4000)])
    gq = pal[idx].reshape(g.shape).astype(np.uint8)
    m = np.abs(gq.astype(int) - t.astype(int)).sum(2) > schwelle
    mb = np.zeros_like(m)
    bx0, by0, bx1, by1 = maske_kasten
    mb[by0 - y0:by1 - y0, bx0 - x0:bx1 - x0] = True
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m & mb, iterations=2))
    lab, n = ndimage.label(m)
    if n:
        groesse = ndimage.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.nonzero(groesse >= 8)[0])
    m = ndimage.binary_dilation(m, iterations=1) & mb
    teil = a[y0:y1, x0:x1]
    if grund is not a:
        teil[..., :3] = grund[y0:y1, x0:x1, :3]
    teil[..., :3][m] = gq[m]


def nr_40():
    """Spukhaus-Halle: der grüne Bodennebel rechts begann an einer senkrechten Kante und endete waagerecht. Gemini
    hat die Kanten durch versetzte Nebelballen ersetzt und den Boden fortgesetzt; übernommen nur im Bodenbereich."""
    a = bild("game/grafik/hintergruende/w4_bg_spukhaus_halle_v01.png")
    _gemini_einbau(a, "40_spukhaus", (320, 160, 640, 340), (320, 205, 640, 340))


def nr_45():
    """Kühlung getaut: die langen Eiszapfen vorn blieben fast gleich. Die drei längsten in der Mitte sind jetzt kürzer,
    darunter ein Tropfen (Gemini, nur der Zapfensaum der Front)."""
    a = bild("game/grafik/hintergruende/w3_bg_kuehlung_taut_v02.png")
    _gemini_einbau(a, "45_kuehlung", (230, 120, 422, 228), (262, 128, 365, 205))


def nr_46():
    """Friedhof, Tor offen: dunkle Streben füllten den Durchlass, die Tanzfläche wich von graeber_offen ab. Jetzt ist
    graeber_offen die Grundplatte; eingesetzt sind nur die nach außen aufgeklappten Torflügel und ein heller
    Steinweg dahinter (Gemini)."""
    grund = bild("game/grafik/hintergruende/w4_bg_friedhof_graeber_offen_v01.png")
    a = bild("game/grafik/hintergruende/w4_bg_friedhof_tor_offen_v01.png")
    a[..., :3] = grund[..., :3]
    _gemini_einbau(a, "46_friedhof", (224, 100, 416, 208), (250, 100, 400, 208), grund=grund.copy())


def nr_48():
    """Kellerarchiv: Bänder, Kabel und Kassetten hatten dieselbe Kontur. Zwei Spulen mit Nabe und eine Kassette mit
    heller Außenkante liegen jetzt vorn, die übrigen Bänder eine Stufe dunkler (Gemini, nur der Behälterinhalt)."""
    a = bild("game/grafik/hintergruende/w4_bg_kellerarchiv_v01.png")
    _gemini_einbau(a, "48_kellerarchiv", (200, 140, 440, 320), (225, 165, 425, 250))


def nr_67():
    """Laboreingang offen: das Türblatt der Tresortür fehlte, nur der Ring blieb. Das aufgeschwungene Türblatt steht
    jetzt rechts neben dem Ring an der Wand, mit Scharnieren am Ring (Gemini); der Serverschrank dahinter bleibt."""
    a = bild("game/grafik/hintergruende/w3_bg_laboreingang_offen_v02.png")
    _gemini_einbau(a, "67_laboreingang", (230, 90, 550, 270), (395, 90, 550, 270))


def nr_57():
    """Abspann-Foto 2 (Zeldina und Oma messen den Dachboden): zwischen den Händen war freie Wand, jede hielt ein
    kurzes loses Stück. Jetzt läuft ein durchgehendes gelbes Maßband von Zeldinas zu Omas innerer Hand (Gemini)."""
    a = bild("game/grafik/einblendungen/abspann_foto_2.png")
    _gemini_einbau(a, "57_abspann2", (180, 130, 460, 260), (180, 130, 460, 260))


def nr_58():
    """Abspann-Foto 4b (beide Fassungen): Grimmzahn hielt ein großes leeres Schild hoch, laut Regie prüft er mit einem
    Schlüsselbund den Ofen. Schild und Stiel sind weg, er hält einen Ring mit drei Schlüsseln (Gemini, in beiden
    Fotos dieselbe Hand; die Fotos sind in diesem Ausschnitt gleich)."""
    for name in ("abspann_foto_4b_0815", "abspann_foto_4b_pixel"):
        a = bild(f"game/grafik/einblendungen/{name}.png")
        _gemini_einbau(a, "58_grimmzahn", (212, 130, 380, 256), (212, 130, 380, 256))


def nr_66():
    """Supermarkt (Finale): das große Schild über dem Eingang war eine leere Fläche. Jetzt leuchtet darauf ein
    Einkaufswagen-Zeichen (Gemini, ohne Wort, DE und EN gleich)."""
    a = bild("game/grafik/hintergruende/w0_bg_supermarkt_v01.png")
    _gemini_einbau(a, "66_supermarkt", (160, 10, 480, 190), (195, 22, 455, 88))


def nr_63():
    """Inventarsymbole aus Papier: die Morse-Tabelle sah aus wie ein Matrixcode, die Programmzeitschrift war ein leeres
    Blatt, das gefundene Rundschreiben eine runde Scheibe, die beiden beschriebenen Fassungen ein anderes Blatt.
    Neu (Gemini, auf Magenta gemalt, auf das Pixelraster zurückgerechnet, Magentasaum entfernt): Morse-Tabelle als
    Blatt mit eingerolltem Kopf und drei großen Punkt-Strich-Zeilen, Programmzeitschrift mit bunter Kopfleiste,
    Rundschreiben in allen drei Zuständen dasselbe Blatt mit rotem Siegel (gefunden, Kugelschreiber, Tinte)."""
    for name in ("morse_tabelle_normal", "programmzeitschrift_normal", "rundschreiben_gefunden",
                 "rundschreiben_mit_kugelschreiber", "rundschreiben_mit_tinte"):
        pfad = f"game/grafik/gegenstaende/{name}.png"
        mode = _bilder[pfad][0] if pfad in _bilder else (bild(pfad), _bilder[pfad][0])[1]
        _bilder[pfad] = (mode, np.asarray(Image.open(QUELLEN_GEMINI / f"63_{name}.png").convert("RGBA")).copy())


def nr_138():
    """Agora (Nr 138): Rechts neben dem Rednerpult hing der Toga-Saum von Cicero frei über dem Podest, weil das Pult
    (Vordergrund) nur 56 px breit war. Die Seitenfläche des Pults wird um 10 px breiter (Spalte 40 wiederholt,
    Kopf- und Fußplatte wachsen mit); das Pult steht damit tiefer und deckt den Saum. Rechteck in
    tools/layout/welt-2.yaml auf 66 px Breite."""
    pfad = "game/grafik/props/rednerpult_vorn.png"
    a = bild(pfad)
    neu = np.concatenate([a[:, :40], np.repeat(a[:, 40:41], 10, 1), a[:, 40:]], 1)
    _bilder[pfad] = (_bilder[pfad][0], neu)


def nr_1421():
    """Pixel-Feld der Inventarleiste (Nr 1421, Bewertung 13.12.): statt des Platzhalters „PIX“ ein Pixel-Kopf aus dem
    Leisten-Porträt (oberflaeche/portraet_pixel.png). Rahmen und Grund fallen weg, der Körper wird unter dem Halsband
    abgeschnitten (Anhänger bleibt), die Schnittkanten bekommen den dunklen Umriss. Neues Bild
    game/grafik/oberflaeche/pixel_feld.png, die Szene des Gegenstands zeigt darauf."""
    from scipy import ndimage
    a = bild("game/grafik/oberflaeche/portraet_pixel.png")[2:46, 2:46].copy()
    grund = (a[..., :3] == (58, 68, 102)).all(-1)
    lab, _ = ndimage.label(grund)
    rand = (set(lab[0]) | set(lab[:, -1]) | set(lab[:, 0])) - {0}
    a[np.isin(lab, list(rand)), 3] = 0
    rot = (a[..., 0] > 200) & (a[..., 1] < 60)
    ry, rx = np.where(rot)
    cyan = (a[..., 0] < 120) & (a[..., 2] > 200) & (a[..., 1] > 180)
    cy, cx = np.where(cyan)
    out = a.copy()
    for x in range(a.shape[1]):
        halsband = np.where(rot[:, x])[0]
        if len(halsband):
            out[halsband.max() + 2:, x, 3] = 0
        elif x < 16:
            out[:, x, 3] = 0
        elif x < rx.min():
            out[ry.min() + 1:, x, 3] = 0
        else:
            out[cy.max() + 2:, x, 3] = 0
    ys, ye, xs, xe = cy.min() - 1, cy.max() + 2, cx.min() - 1, cx.max() + 2
    out[ys:ye, xs:xe] = a[ys:ye, xs:xe]
    o = np.pad(out, ((1, 1), (1, 1), (0, 0)))
    fell = (o[..., 3] > 0) & (o[..., :3].astype(int).sum(-1) >= 200)
    nb = np.zeros_like(fell)
    nb[1:] |= fell[:-1]
    nb[:-1] |= fell[1:]
    nb[:, 1:] |= fell[:, :-1]
    nb[:, :-1] |= fell[:, 1:]
    o[nb & (o[..., 3] == 0)] = (24, 20, 37, 255)
    ys, xs = np.where(o[..., 3] > 0)
    _bilder["game/grafik/oberflaeche/pixel_feld.png"] = ("RGBA", o[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy())


_BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def _ringe_weich(a, cx, cy, r, w=4, innen=0):
    """Harte Farbringe um eine Sonne weich machen: im Kreis (r) jede Himmelsfarbe an der Grenze zur Nachbarfarbe
    w Pixel breit geordnet (Bayer 4×4) mit ihr verzahnen. Himmel = bläulich/grau und nicht zu dunkel, im inneren
    Kreis (innen) auch die hellen Sonnenfarben; Gegenstände und 2 Pixel um sie herum bleiben unberührt."""
    from scipy import ndimage
    h, b = a.shape[:2]
    yy, xx = np.mgrid[:h, :b]
    d2 = (xx - cx) ** 2 + (yy - cy) ** 2
    rgb = a[..., :3].astype(int)
    rot, gruen, blau = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    summe = rgb.sum(-1)
    himmel = ((blau >= rot - 45) & ~((gruen > blau + 5) & (gruen > rot - 30)) & (summe > 250))
    himmel |= (d2 <= innen * innen) & (summe > 500)
    kreis = d2 <= r * r
    m = kreis & himmel & ~ndimage.binary_dilation(kreis & ~himmel, iterations=2)
    key = rot * 65536 + gruen * 256 + blau
    alt = a.copy()
    farben, anzahl = np.unique(key[m], return_counts=True)
    bay = _BAYER[yy % 4, xx % 4]
    for f in farben[anzahl > 40]:
        andere = m & (key != f)
        if not andere.any():
            continue
        d, (iy, ix) = ndimage.distance_transform_edt(~andere, return_indices=True)
        sel = m & (key == f) & (d <= w) & (bay < 0.5 * (1 - d / w))
        a[sel] = alt[iy[sel], ix[sel]]


def nr_157():
    """Startbüro: Im rechten Papierberg kippten die Bögen ohne Auflage ineinander, oben wirkte er wie Fels; der
    hintere Tischstapel bei x≈225 war ebenso weich. Neu (Gemini, 16.12.): Blätter mit geraden Kanten und kurzen
    Falten. Vom Tisch nur der große Stapel, die Rollen daneben bleiben."""
    a = bild("game/grafik/hintergruende/w2_bg_startbuero_v02.png")
    _gemini_einbau(a, "157_papierberg", (440, 20, 640, 280), (452, 22, 640, 280), schwelle=40)
    _gemini_einbau(a, "157_tischstapel", (180, 80, 300, 176), (203, 95, 241, 160), schwelle=40)


def nr_158():
    """Fährsteg Olympia und Hafen Syrakus: um die Sonne liefen große geschlossene Farbringe. Die Ringgrenzen sind jetzt
    im Umkreis von 100 px geordnet verzahnt (je 4 px), der Rand der Sonnenscheibe gleich mit."""
    _ringe_weich(bild("game/grafik/hintergruende/w2_bg_faehrsteg_olympia_v02.png"), 169, 44, 100, 4, innen=34)
    _ringe_weich(bild("game/grafik/hintergruende/w2_bg_hafen_syrakus_v02.png"), 148, 48, 100, 4, innen=34)


def _boot_tafel(a, x0, y0, x1, y1):
    """Leere Holztafel: eingeschnitztes Bootszeichen und drei angedeutete Zeilen (kein Wort, DE und EN gleich), mittig
    auf dem Brett, dunkelste Holzfarbe, darunter eine Kante in hellem Holz."""
    from collections import Counter
    brett = a[y0:y1, x0:x1, :3].reshape(-1, 3)
    farben = [tuple(int(v) for v in c) for c, _ in Counter(map(tuple, brett)).most_common(14)]
    holz = sorted([c for c in farben if c[0] >= c[2]], key=sum)
    dunkel = holz[0]
    hell = [c for c in holz if c[0] > c[2] + 15 and sum(c) < 480][-1]
    boot = [".......1.......", ".......11......", ".......111.....", ".......1111....", ".......11111...",
            ".......1.......", "111111111111111", ".1111111111111.", "..11111111111.."]
    zeichen = np.zeros((9, 39), bool)
    for y, z in enumerate(boot):
        zeichen[y, :15] = [ch == "1" for ch in z]
    for y, laenge in ((1, 18), (4, 14), (7, 16)):
        zeichen[y, 21:21 + laenge] = True
    ox, oy = (x0 + x1 - 39) // 2, (y0 + y1 - 9) // 2
    ys, xs = np.nonzero(zeichen)
    for y, x in zip(ys, xs):
        if not (y + 1 < 9 and zeichen[y + 1, x]):
            a[oy + y + 1, ox + x, :3] = hell
    a[oy + ys, ox + xs, :3] = dunkel


def nr_204():
    """Die leeren Fährtafeln (Nildelta, Fährsteg Olympia, Hafen Syrakus) tragen jetzt einheitlich ein eingeschnitztes
    Boot und drei angedeutete Zeilen. Die Hand im Sand rechts (x 1100–1180, y 200–260, vom Prüfer als Kratzspur
    gelesen) bleibt (Sebastian 16.12.), die Pyramide auf der Spitze auch (Gag)."""
    a = bild("game/grafik/hintergruende/w2_bg_nil_delta_v01.png")
    _boot_tafel(a, 150, 191, 210, 231)
    _boot_tafel(bild("game/grafik/hintergruende/w2_bg_faehrsteg_olympia_v02.png"), 138, 154, 211, 199)
    _boot_tafel(bild("game/grafik/hintergruende/w2_bg_hafen_syrakus_v02.png"), 59, 204, 123, 246)


def nr_205():
    """Stadion (Grundbild und Parade, der Himmel ist in beiden gleich): Um die Sonne lagen drei harte Ringe. Der
    äußere (Graublau) ist jetzt Himmelblau, die übrigen Grenzen sind wie bei Nr 158 verzahnt (5 px)."""
    for name in ("w2_bg_stadion_v01", "w2_bg_stadion_parade_v01"):
        a = bild(f"game/grafik/hintergruende/{name}.png")
        m = np.zeros(a.shape[:2], bool)
        m[0:70, 40:280] = True
        m &= (a[..., :3] == (70, 102, 154)).all(-1)
        a[m, :3] = (39, 106, 184)
        _ringe_weich(a, 157, 33, 95, 5, innen=30)


def nr_184():
    """Kanal 7, Hilferuf 1 und 2: Die Kopfbedeckungen der beiden Fächerwedler stießen auf gleicher Höhe an Ramses'
    Kopftuch, in Bild 2 griff der Fächer in seinen Kopf. Die Wedler-Köpfe rücken 4 px nach außen (nach unten bis
    Zeile 62 auslaufend geschert, Körper hinter Archimedes bleiben), frei werdende Stellen und in Bild 2 der höher
    gehaltene Fächer kommen aus Gemini-Leerbildern ohne Wedler (16.12., auf die Bildfarben gerechnet)."""
    from scipy import ndimage
    for n in (1, 2):
        a = bild(f"game/grafik/einblendungen/kanal7_hilferuf_{n}.png")
        o = a[..., :3].astype(int).copy()
        leer = np.asarray(Image.open(QUELLEN_GEMINI / f"184_hilferuf_{n}_leer.png").convert("RGB")).astype(int)
        pal = np.unique(o.reshape(-1, 3), axis=0)
        lq = pal[((leer.reshape(-1, 1, 3) - pal[None]) ** 2).sum(-1).argmin(1)].reshape(leer.shape)
        d = np.abs(o - leer).sum(-1) > 90
        out = o.copy()
        for x0, x1, s in ((36, 72, -4), (88, 122, 4)):
            box = np.zeros_like(d)
            box[22:88, x0:x1] = True
            m = ndimage.binary_fill_holes(ndimage.binary_closing(d & box, iterations=2))
            lab, k = ndimage.label(m)
            if k:
                m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, k + 1)))
            m = ndimage.binary_dilation(m, iterations=1) & box
            out[m] = lq[m]
            ys, xs = np.nonzero(m)
            yu = 62
            sh = np.round(s * np.clip((yu - ys) / (yu - ys.min()), 0, 1)).astype(int)
            unten = ys >= yu
            out[ys[unten], xs[unten]] = o[ys[unten], xs[unten]]
            ob = ~unten
            out[ys[ob], xs[ob] + sh[ob]] = o[ys[ob], xs[ob]]
        if n == 2:
            box = np.zeros_like(d)
            box[0:32, 74:118] = True
            m = ndimage.binary_closing(d & box, iterations=1) & box
            out[m] = lq[m]
        a[..., :3] = out


def nr_187():
    """Olivenöl angebrochen: sah fast aus wie der volle Krug. Der Korken ist ab, oben liegt die dunkle Öffnung, und
    vom Rand läuft ein goldener Öltropfen über Hals und Schulter."""
    a = bild("game/grafik/gegenstaende/olivenoel_angebrochen.png")
    u, d, h, k = (24, 20, 37, 255), (62, 39, 49, 255), (254, 174, 52, 255), (254, 231, 97, 255)
    a[:7] = 0
    a[6, 9:17] = u
    a[7, 8], a[7, 17] = u, u
    a[7, 9:17] = d
    a[7, 9], a[7, 16] = u, u
    a[8, 10:16] = d
    a[8:21, 11] = h
    a[10, 11], a[14, 11] = k, k
    a[21:23, 10:13] = h
    a[21, 11] = k
    a[23, 11] = h


def nr_192():
    """Sandgrube: die fünf Schrittlinien verloren sich unten im Sand. Ihre letzten 10 px sind jetzt 2 px breit und
    dunkler, am Vordergrund sitzt je ein kurzer dunkler Endstrich; die Lücke der vierten Linie ist geschlossen."""
    a = bild("game/grafik/nahansichten/sandgrube.png")
    dunkel = (62, 46, 40, 255)
    a[313:318, 453] = (95, 79, 55, 255)
    for x, y in ((11, 318), (168, 318), (314, 317), (453, 317), (590, 317)):
        for yy in range(y - 10, y + 1):
            for xx in np.nonzero(a[yy, x - 6:x + 7, :3].astype(int).sum(1) < 300)[0] + x - 6:
                a[yy, xx:xx + 2] = dunkel
        a[y:y + 2, x - 4:x + 6] = dunkel



def nr_206():
    """Thronsaal Ramses: Das helle Sprossenfenster (x 445–525, y 85–225) wirkte wie ein modernes Holzfenster. Neu
    (Gemini, 16.12.): Steinöffnung mit Sturz und vier Steinstreben, warmes Licht dazwischen."""
    a = bild("game/grafik/hintergruende/w2_bg_thronsaal_ramses_v01.png")
    _gemini_einbau(a, "206_thronsaal_fenster", (434, 78, 544, 238), (434, 78, 544, 238), schwelle=45)

KORREKTUREN = {int(k[3:]): f for k, f in dict(globals()).items() if k.startswith("nr_")}

if __name__ == "__main__":
    for nr in sorted(KORREKTUREN):
        KORREKTUREN[nr]()
    speichern()
    print("Korrekturen:", ", ".join(f"Nr {n}" for n in sorted(KORREKTUREN)))
