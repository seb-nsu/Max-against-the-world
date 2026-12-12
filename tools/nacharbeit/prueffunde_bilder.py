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
_bilder = {}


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
        alt = np.asarray(Image.open(ziel).convert("RGBA"))
        if not np.array_equal(alt, a):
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
    m = (teil[..., 3] > 0) & (n[..., 3] == 0)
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


KORREKTUREN = {int(k[3:]): f for k, f in dict(globals()).items() if k.startswith("nr_")}

if __name__ == "__main__":
    for nr in sorted(KORREKTUREN):
        KORREKTUREN[nr]()
    speichern()
    print("Korrekturen:", ", ".join(f"Nr {n}" for n in sorted(KORREKTUREN)))
