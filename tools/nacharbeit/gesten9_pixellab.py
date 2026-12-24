"""Paket P9 (21.12.2026): kurze Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 147–159, Weg C).

Wie gesten7/8_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: FBI-Agent geraet, lesen, taste_geben; Geier eincremen; Gerd eigenwerbung, preisschild;
Hausmeister lesen, ofentuer_halten (Schleife), verbeugen.
Ausgelassen (im Spieltempo geprüft):
- Flimmer flackern: Augen zu/auf ist ein Blinzeln, der harte Wechsel gehört dazu.
- Geist erschrecken: der Schreck soll schlagartig kommen; PixelLab blieb 4 Bilder beim Stand und zeichnete dann ein
  fremdes, mürrisches Gesicht.
- Geist flucht: Lauf-Schleife aus zwei fast gleichen Bildern, kein Posenwechsel.
- Hausmeister spuelen: die vier Bilder unterscheiden sich nur wenig (Schaumblasen), kein Sprung.
Zweiter Lauf: FBI-Agent geraet (der erste schmierte hellbraune Flecken auf den Mantel und sprang im dritten Bild;
der zweite mit initial_pose und seed 4711 streckt den Arm gleichmäßig) und Geier eincremen (der erste ließ den
Flügel in einem Bild hochschnellen und färbte das Gesicht grau; der zweite hebt ihn gleichmäßig).
Nachbesserung nach Sebastians Rückmeldung (22.12.): FBI-Agent mit Kopf (Nase, Augen) aus den Posen (KOPF), Geier mit
Hand und Creme aus den Posen (REQUISIT) und Spiegel aus Pose B (SPIEGEL), Hausmeister verbeugen 1 → 2 neu erzeugt
(der erste Lauf setzte den Kopf ohne dunklen Hals auf hellen Rücken).
Nachbesserung nach dem Fable-Review (23.12., R6-PR-206/207): FBI-Agent lesen und taste_geben bekommen in allen Bildern
den Kopf aus dem Stand (STAND_KOPF), lesen dazu Krawatte statt grauem Fleck vor der Brust; taste_geben hält in allen
Bildern das Gerät aus dem Stand statt der dunklen Taste (GERAET) und geht von Pose 3 über 0 → 1 rückwärts zurück
(ERSATZ; der PixelLab-Rückweg 3 → 0 führte die Hand zum Bauch und sprang dann). Keine neue Generierung.
Animationsprüfung 24.12.: FBI lesen, taste_geben und Geier eincremen neu aus dem Stand (NEU, je 1 Generierung, die
alten Posen und Rohbilder pl9_*_01.png fallen weg), Taste auf der Hand (TASTE), Einstieg ofentuer_start (EINSTIEG,
1 Generierung); ohne neue Bilder: Gerd Hemd und Sakko (HEMD, STOFF), FBI geraet Kopf und Ärmel, Hausmeister Krümel
(ALLE_KRUMEN), Moppstiel (STIEL), Umriss (UMRISS_DUENN). Die Konfigurationen KOPF-Paare, GERAET, REQUISIT und
SPIEGEL sind dadurch leer; die Helfer bleiben für spätere Pakete.

Rohbilder: quellen/stufe_c/pl9_<fid>_<anim>_<ab>.png (Streifen, Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B).
Aufruf: python3 tools/nacharbeit/gesten9_pixellab.py [fid ...]  (immer auf den Bögen von main; ein zweiter Lauf auf
schon bearbeiteten Bögen glättet und setzt noch einmal ein: vorher git checkout origin/main -- game/daten/figuren
game/grafik/figuren)
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (anhaengen, krumen_weg)

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("fbi_agent", "geraet"): [(1, 2)],
    ("gerd_glueck", "eigenwerbung"): [(0, 1)],
    ("gerd_glueck", "preisschild"): [(0, 1)],
    ("hausmeister", "lesen"): [(0, 1)],
    ("hausmeister", "ofentuer_halten"): [(0, 1), (0, 2)],
    ("hausmeister", "verbeugen"): [(0, 1), (1, 2)],
}
# Rückweg über einen anderen Wechsel rückwärts: (fid, anim, von, nach) -> vorhandener Wechsel
# FBI-Agent taste_geben 3 → 0: PixelLab führte die Hand zum Bauch und dort tauchte das Gerät auf, dann sprang sie in den
# Stand zurück (Fable-Review R6-PR-206). Pose 3 hält den Arm wie Pose 1, also zurück über 0 → 1 rückwärts.
ERSATZ = {}
AUSSCHNITT = {}
NUR_BILDER = {}
# Flecken, die PixelLab in die Zwischenbilder gemalt hat: (x0, y0, x1, y1) in der Zelle und die Fremdfarben dort.
# FBI-Agent geraet: hellbrauner Fleck am Ellbogen (Westenfarben auf dem Mantelärmel); in Pose B ist der Bereich frei.
# Animationsprüfung 24.12. (Stufe C): dazu braune Schlieren am Unterarm (zweiter Kasten, ohne Hautfarbe, weil die Hand
# mit dem Gerät knapp darüber liegt).
FLECKEN = {("fbi_agent", "geraet", 1, 2): [((92, 66, 106, 98), [(131, 113, 93), (184, 163, 135), (235, 197, 179)]),
                                          ((88, 72, 118, 98), [(110, 89, 76), (131, 113, 93), (63, 50, 43),
                                                               (16, 10, 10), (62, 39, 49)])]}
# Kopf aus den gezeichneten Posen (Sebastian 22.12.: Nase verschwindet, Augen passen nicht): Kopfbereich als
# Liste von Rechtecken (x0, y0, x1, y1) in der Zelle. Die erste Hälfte der Zwischenbilder bekommt den Kopf von
# Pose A, die zweite den von Pose B, jeweils an der Stelle, wo PixelLab den Kopf hingesetzt hat.
FBI_KOPF = [(55, 0, 105, 34), (68, 34, 105, 41), (74, 41, 105, 46)]
KOPF = {("fbi_agent", "geraet"): FBI_KOPF}
# Kopf aus dem Stand (Bild 0) in ALLE übrigen Bilder, auch die gezeichneten Posen (Fable-Review R6-PR-207: dort ist
# das Gesicht weicher gezeichnet, orange Brauen, keine dunklen Augenringe). Dazu optional ein Brustkasten, der mit
# derselben Verschiebung aus dem Stand kommt (lesen: grauer runder Fleck vor der Brust statt Krawatte), ohne Haut.
STAND_KOPF = {("fbi_agent", "geraet"): (FBI_KOPF, None)}
# Gerät aus dem Stand in die Hand (Fable-Review R6-PR-206: PixelLab und die gezeichneten Posen hielten eine dunkle runde
# Taste, die ohne Übergang auftauchte): (Gerätkasten im Stand, Suchkasten für die Hand). Die Taste (Nicht-Haut in der
# Hand) wird mit Haut gefüllt, das Gerät sitzt über ihrer Mitte; bei offener Hand auf der Handfläche.
# Animationsprüfung 24.12. (Stufe B): Gerd eigenwerbung zeigt in den gezeichneten Posen nackte Brust statt Hemd und
# ein flackerndes Sakkomuster. HEMD: (Bilder, erste Hemdzeile, Brustkasten, Ausschlusskästen für Hände); Haut im
# Kasten ab der Zeile wird weißes Hemd wie in den preisschild-Posen (mit „Restliche Animationsfunde beheben“
# abgestimmt). STOFF: Bilder, in denen das dunkelblaue Wellenmuster im Sakko geglättet wird.
HEMD = {("gerd_glueck", "eigenwerbung"): ((1, 2), 50, (60, 40, 95, 75), [(0, 64, 79, 203)])}
HEMD_WEISS, HEMD_SCHATTEN = (243, 245, 250, 255), (187, 188, 212, 255)
STOFF = {("gerd_glueck", "eigenwerbung"): (1, 2), ("gerd_glueck", "preisschild"): (1, 2)}
STOFF_LILA = [(125, 57, 171), (100, 42, 144), (171, 95, 216), (223, 149, 247)]
STOFF_MUSTER = [(38, 43, 68)]
# Lose Pixel in allen Bildern außer dem Stand entfernen, auch in den gezeichneten Posen (Animationsprüfung 24.12.,
# Stufe C: Hausmeister lesen mit losen blauen Strichen neben dem Mopp in 1, 4, 5, 6).
ALLE_KRUMEN = {("hausmeister", "lesen"): 12}
# Moppstiel über der Hand gerade auf die Linie unter der Hand setzen (Animationsprüfung 24.12., Stufe C: Hausmeister
# verbeugen, Stiel in 4, 5 und 2 versetzt und gebrochen): (Spalten x0, x1, Zeile unter der Hand, Stielfarben).
STIEL = {("hausmeister", "verbeugen"): (118, 136, 170, [(38, 43, 68), (158, 137, 122), (131, 127, 155), (112, 89, 96),
                                                       (67, 69, 68), (44, 40, 49)])}
# Doppelten Umriss auf einen Pixel verdünnen wie im Stand (Animationsprüfung 24.12., Stufe C: Hausmeister
# ofentuer_halten, alle Bilder einschließlich der gezeichneten): Umrissfarbe.
UMRISS_DUENN = {("hausmeister", "ofentuer_halten"): (38, 43, 68)}
GERAET = {}
# Requisit in der Hand aus den gezeichneten Posen (Sebastian 22.12.: „die Creme schwebt und verschwindet vom
# Flügel“): (Kasten in Pose A, Kasten in Pose B, Löschkasten im Zwischenbild, Requisitfarben). Die Requisitfarben im
# Löschkasten werden mit Gefieder gefüllt, dann kommt Hand mit Tiegel aus A (erste Hälfte) bzw. Hand mit Tube aus B
# (zweite Hälfte) hinein, schrittweise von der Stelle in A zur Stelle in B verschoben.
REQUISIT = {}
# Spiegel: Im letzten Zwischenbild ließ PixelLab den Handspiegel weg; dort kommt er aus Pose B (nur wenn im Suchkasten
# höchstens 5 Pixel Spiegelweiß sind, sonst gäbe es zwei Spiegel).
SPIEGEL = {}
KRUMEN = {("fbi_agent", "geraet", 1, 2): 12}   # loser Punkt unter dem Ellbogen
# Animationsprüfung 24.12. (Stufe B): neue PixelLab-Läufe nur mit dem Stand als erstem Bild (Sebastian 24.12.: „Ja,
# bis 8 Generierungen“), weil die gezeichneten Posen die Geste nicht lesbar machten (FBI lesen: kleines Gerät wird zur
# großen Tafel; taste_geben: keine Übergabe; Geier: Topf nie am Kopf, Spiegel ohne Hand). Die gezeichneten Posen
# fallen weg; die Folge spielt Stand, Bilder, letztes gehalten, rückwärts, Stand. (Bilder aus dem Streifen, Halt)
NEU = {("fbi_agent", "lesen"): (range(8), 14), ("fbi_agent", "taste_geben"): (range(8), 8),
       ("geier", "eincremen"): (range(6), 4)}
# Taste auf die offene Hand (taste_geben „gibt die Taste Untertitel“): PixelLab malte nur einen Umrissring auf die
# Handfläche. Kleine graue Taste in den Farben des Inventarbilds (taste_*_normal.png) oben auf die Handfläche:
# (Bilder der Animation, Suchkasten der Hand).
TASTE = {("fbi_agent", "taste_geben"): ((6, 7, 8), (118, 65, 150, 95))}
TASTE_BILD = ["..ooo..",
              ".oggwo.",
              "oggwwgo",
              "ooggggo",
              ".ooooo."]
TASTE_FARBEN = {"o": (38, 43, 68, 255), "g": (132, 139, 147, 255), "w": (236, 240, 245, 255)}
# Einstieg aus dem Stand in eine gehaltene Schleife als eigene Geste (finale.gd spielt sie vor der Schleife):
# (Schleife, Name der Einstiegsgeste, Bilder aus dem Streifen, Ruhe-Animation als Anfang)
EINSTIEG = {("hausmeister", "ofentuer_halten"): ("ofentuer_start", range(7), "idle")}
# Folgen vor P9 als (Pose, Schritte), damit das Skript wiederholbar bleibt
ALTE_FOLGE = {
    ("fbi_agent", "geraet"): [(0, 2), (1, 2), (2, 5), (1, 2), (0, 2)],
    ("fbi_agent", "lesen"): [(0, 2), (1, 2), (2, 12), (1, 2), (0, 2)],
    ("fbi_agent", "taste_geben"): [(0, 2), (1, 2), (2, 5), (3, 2), (0, 2)],
    ("geier", "eincremen"): [(0, 2), (1, 4), (0, 2)],
    ("gerd_glueck", "eigenwerbung"): [(0, 2), (1, 2), (2, 5), (1, 2), (0, 2)],
    ("gerd_glueck", "preisschild"): [(0, 2), (1, 2), (2, 5), (1, 2), (0, 2)],
    ("hausmeister", "lesen"): [(0, 3), (1, 2), (2, 5), (1, 2), (0, 3)],
    ("hausmeister", "ofentuer_halten"): [(0, 4), (1, 4), (0, 4), (2, 4)],
    ("hausmeister", "verbeugen"): [(0, 3), (1, 2), (2, 5), (1, 2), (0, 3)],
}


def _streifen(fid, an, auswahl, stand, pal):
    s = np.asarray(Image.open(QUELLEN / f"pl9_{fid}_{an}_neu.png").convert("RGBA"))
    w = stand.shape[1]
    return [sc.krumen_weg(auf_boden(auf_palette(s[:, i * w:(i + 1) * w].copy(), pal), unterste(stand)), 4)
            for i in auswahl]


def taste_einsetzen(c, kasten):
    """Kleine Taste mitten auf die offene Hand: die Hand ist das vorderste deckende Stück im Kasten (16 px hinter den
    Fingerspitzen), die Taste sitzt 9 px hinter den Fingerspitzen, 5 px unter der Oberkante der Hand."""
    deck = (c[..., 3] > 0) & _maske(c.shape, [kasten])
    if not deck.any():
        return c
    spitze = np.nonzero(deck.any(0))[0].max()
    hand = deck & (np.arange(c.shape[1]) >= spitze - 16)[None, :]
    cx, cy = spitze - 9, np.nonzero(hand.any(1))[0].min() + 5
    n = c.copy()
    y0, x0 = cy - len(TASTE_BILD) // 2, cx - len(TASTE_BILD[0]) // 2
    for dy, zeile in enumerate(TASTE_BILD):
        for dx, z in enumerate(zeile):
            if z != ".":
                n[y0 + dy, x0 + dx] = TASTE_FARBEN[z]
    return n


def neu_bauen(fid, an):
    b = Bogen(fid)
    a = b.anim(an)
    stand = b.get(an, 0)
    for i in range(1, a["bilder"]):
        b.put(an, i, np.zeros_like(stand))
    a["bilder"] = 1
    auswahl, halt = NEU[(fid, an)]
    idx = sc.anhaengen(b, an, _streifen(fid, an, auswahl, stand, palette_von(stand)))
    a["folge"] = [0, 0] + idx[:-1] + [idx[-1]] * halt + idx[-2::-1] + [0, 0]
    if (fid, an) in TASTE:
        bilder, kasten = TASTE[(fid, an)]
        for i in bilder:
            b.put(an, i, taste_einsetzen(b.get(an, i), kasten))
    b.speichern()
    print(f"{fid} {an}: neu aus dem Stand, {len(idx)} Bilder, Folge {len(a['folge'])} Schritte")


def einstieg_bauen(fid, an):
    b = Bogen(fid)
    name, auswahl, ruhe = EINSTIEG[(fid, an)]
    schleife = b.anim(an)
    start = b.get(ruhe, 0)
    pal = palette_von(start, b.get(an, 0))
    belegt = set()
    for k, v in b.d["animationen"].items():
        if k != name:
            belegt.update(range(v["von"], v["von"] + v["bilder"]))
    frei = next(k for k in range(b.sp * (b.im.shape[0] // b.H)) if k not in belegt)
    alt = b.d["animationen"].get(name)
    if alt:   # wiederholbar: alte Einstiegsbilder leeren
        for i in range(alt["bilder"]):
            b.put(name, i, np.zeros_like(start))
    b.d["animationen"][name] = {"von": frei, "bilder": 1, "ms": schleife["ms"], "schleife": False}
    b.put(name, 0, start)
    idx = sc.anhaengen(b, name, _streifen(fid, an, auswahl, start, pal) + [b.get(an, 0)])
    b.d["animationen"][name]["folge"] = [0] + idx
    f = schleife["folge"]   # Schleife bei Pose 0 beginnen lassen, damit sie an den Einstieg anschließt
    schleife["folge"] = f[f.index(0):] + f[:f.index(0)]
    b.speichern()
    print(f"{fid} {name}: Einstieg {len(idx)} Bilder")


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def umriss_abstand(x, y):
    """Pixel, die nur in einem der beiden Bilder deckend sind; PixelLab zeichnet die Fläche jedes Bild leicht anders,
    der Umriss zeigt die echte Bewegung."""
    return int(((x[..., 3] > 0) != (y[..., 3] > 0)).sum())


def unterste(c):
    return np.nonzero((c[..., 3] > 0).any(1))[0][-1]


def auf_boden(c, boden):
    dy = boden - unterste(c)
    if dy == 0:
        return c
    n = np.zeros_like(c)
    if dy > 0:
        n[dy:] = c[:-dy]
    else:
        n[:dy] = c[-dy:]
    return n


def palette_von(*posen):
    px = np.concatenate([p[p[..., 3] > 0][:, :3] for p in posen])
    return np.unique(px, axis=0).astype(int)


def auf_palette(c, pal):
    n = c.copy()
    a = n[..., 3] > 127
    rgb = n[a][:, :3].astype(int)
    idx = np.empty(len(rgb), int)
    for s in range(0, len(rgb), 4096):   # stückweise, sonst wird die Abstandsmatrix groß
        d = ((rgb[s:s + 4096, None, :] - pal[None]) ** 2).sum(-1)
        idx[s:s + 4096] = d.argmin(1)
    n[a, :3] = pal[idx]
    n[a, 3] = 255
    n[~a] = 0
    return n


def fleck_weg(c, box, farben):
    """Fremdfarben im Kasten mit der Farbe des nächsten anderen deckenden Nachbarn füllen."""
    x0, y0, x1, y1 = box
    n = c.copy()
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m[y0:y1, x0:x1] |= (c[y0:y1, x0:x1, 3] > 0) & np.all(c[y0:y1, x0:x1, :3] == f, axis=-1)
    gut = (c[..., 3] > 0) & ~m
    _, (iy, ix) = ndimage.distance_transform_edt(~gut, return_indices=True)
    n[m] = c[iy[m], ix[m]]
    return n


def _maske(shape, rechtecke):
    m = np.zeros(shape[:2], bool)
    for x0, y0, x1, y1 in rechtecke:
        m[y0:y1, x0:x1] = True
    return m


def beste_schiebung(c, pose, rechtecke, weit=5):
    """Verschiebung (dx, dy) des Kopfbereichs der Pose, bei der die Umrisse im Bild c am besten decken."""
    m = _maske(c.shape, rechtecke)
    ziel = (c[..., 3] > 0) & m
    best = None
    for dy in range(-weit, weit + 1):
        for dx in range(-weit, weit + 1):
            q = sc.schieben(pose, dx, dy)
            d = int((((q[..., 3] > 0) & sc.schieben(m[..., None].astype(np.uint8), dx, dy)[..., 0].astype(bool)) != ziel).sum())
            if best is None or d < best[0]:
                best = (d, dx, dy)
    return best[1], best[2]


def kopf_einsetzen(c, pose, rechtecke, weit=5, schiebung=None):
    """Kopf der gezeichneten Pose in das Zwischenbild setzen, verschoben auf die beste Deckung der Umrisse."""
    m = _maske(c.shape, rechtecke)
    dx, dy = schiebung or beste_schiebung(c, pose, rechtecke, weit)
    q = sc.schieben(pose, dx, dy)
    mq = sc.schieben(m[..., None].astype(np.uint8), dx, dy)[..., 0].astype(bool)
    n = c.copy()
    n[m | mq] = 0
    n[mq & (q[..., 3] > 0)] = q[mq & (q[..., 3] > 0)]
    # was unter dem Kopfbereich aus dem Zwischenbild bleibt, aber außerhalb des verschobenen Bereichs liegt
    rest = m & ~mq & (c[..., 3] > 0)
    unten = rest & (np.arange(c.shape[0])[:, None] >= max(y1 for _, _, _, y1 in rechtecke) + dy)
    n[unten] = c[unten]
    # Fugen zwischen eingesetztem Kopf und Körper (durchsichtige Spalten) mit dem Nachbarpixel füllen
    deck = n[..., 3] > 0
    zu = ndimage.binary_closing(deck, structure=np.ones((3, 3), bool), iterations=1)
    loch = zu & ~deck & ndimage.binary_dilation(m | mq, iterations=2)
    if loch.any():
        _, (iy, ix) = ndimage.distance_transform_edt(~deck, return_indices=True)
        n[loch] = n[iy[loch], ix[loch]]
    return sc.krumen_weg(n, 4)


def _haut(c):
    return (c[..., 3] > 0) & (c[..., 0] > 200) & (c[..., 1] > 150)


def _groesste(m):
    lab, n = ndimage.label(m)
    if n == 0:
        return m
    return lab == 1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1))))


def brust_einsetzen(c, stand, kasten, dx, dy):
    """Kleidung im Kasten aus dem Stand übernehmen (verschoben wie der Kopf), Haut und Requisiten bleiben."""
    m = _maske(c.shape, [kasten]) & (c[..., 3] > 0) & ~_haut(c)
    q = sc.schieben(stand, dx, dy)
    ok = m & (q[..., 3] > 0) & ~_haut(q)
    n = c.copy()
    n[ok] = q[ok]
    return n


def hemd_anziehen(c, ab, kasten, ohne):
    """Haut in der Brustöffnung durch weißes Hemd ersetzen, linke Randspalte im Schatten."""
    m = _haut(c) & (c[..., 0].astype(int) > c[..., 1].astype(int) + 30)   # nicht Zähne oder Preisschild
    m &= _maske(c.shape, [kasten]) & ~_maske(c.shape, ohne)
    m[:ab] = False
    n = c.copy()
    n[m] = HEMD_WEISS
    rand = m.copy()
    rand[:, 1:] = m[:, 1:] & ~m[:, :-1]
    n[rand] = HEMD_SCHATTEN
    return n


def _farben(c, farben):
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m |= (c[..., 3] > 0) & np.all(c[..., :3] == f, axis=-1)
    return m


def stoff_glaetten(c):
    """Musterpixel im Stoff (Innenpixel, Umgebung überwiegend lila) mit der nächsten Lilafarbe füllen."""
    lila = _farben(c, STOFF_LILA)
    m = _farben(c, STOFF_MUSTER) & ndimage.binary_erosion(c[..., 3] > 0, iterations=2)
    m &= ndimage.uniform_filter(lila.astype(float), 5) > 0.35
    _, (iy, ix) = ndimage.distance_transform_edt(~lila, return_indices=True)
    n = c.copy()
    n[m] = c[iy[m], ix[m]]
    return n


def stiel_gerade(c, x0, x1, unten, farben):
    """Stielstück über der Hand neu als gerader Stiel zeichnen, an der Stelle des Stiels unter der Hand: Umriss, zwei
    Füllpixel, Umriss. Erfasst werden die Zeilen direkt über der Hand, in denen zwischen x0 und x1 nur Stiel ist;
    endet das Stück frei (nicht am Kopf), ist die oberste Zeile ganz Umriss wie im Stand."""
    stiel = _farben(c, farben)
    umriss = np.array(farben[0] + (255,), np.uint8)
    fuell = [x for x in range(x0, x1) if c[unten, x, 3] > 0 and tuple(c[unten, x, :3]) != farben[0]]
    if not fuell:
        return c
    fx = fuell[0]

    def art(y):
        deck = c[y, x0:x1, 3] > 0
        if not deck.any():
            return "leer"
        return "stiel" if (~stiel[y, x0:x1] & deck).sum() <= 2 else "anders"   # einzelne Krümel zählen nicht
    y = unten
    while y > 0 and art(y) == "stiel":
        y -= 1
    while y > 0 and art(y) == "anders":   # die Hand
        y -= 1
    zeilen = []
    while y >= 0 and art(y) == "stiel":
        zeilen.append(y)
        y -= 1
    n = c.copy()
    for z in zeilen:
        n[z, x0:x1] = 0
        n[z, fx - 1] = n[z, fx + 2] = umriss
        n[z, fx:fx + 2] = c[unten, fx:fx + 2]
    if zeilen and (y < 0 or art(y) == "leer"):
        n[zeilen[-1], fx - 1:fx + 3] = umriss
    return n


def umriss_duennen(c, farbe):
    """Umrissfarbe in der zweiten Pixelreihe von außen durch die nächste Innenfarbe ersetzen."""
    a = c[..., 3] > 0
    rand = a & ~ndimage.binary_erosion(a)
    zweite = a & ~rand & ~ndimage.binary_erosion(a, iterations=2) & _farben(c, [farbe])
    innen = a & ~rand & ~_farben(c, [farbe])
    if not zweite.any() or not innen.any():
        return c
    _, (iy, ix) = ndimage.distance_transform_edt(~innen, return_indices=True)
    n = c.copy()
    n[zweite] = c[iy[zweite], ix[zweite]]
    return n


def geraet_einsetzen(c, stand, kasten, such):
    """Taste in der Hand durch das Gerät aus dem Stand ersetzen."""
    geraet = _groesste(_maske(c.shape, [kasten]) & (stand[..., 3] > 0) & ~_haut(stand))
    gy, gx = np.nonzero(geraet)
    gmx, gmy = (gx.min() + gx.max()) / 2, gy.max() - 1
    hand = _groesste(_haut(c) & _maske(c.shape, [such]))
    if not hand.any():
        return c
    hy, hx = np.nonzero(hand)
    n = c.copy()
    taste = _maske(c.shape, [(hx.min() - 1, hy.min() - 1, hx.max() + 2, hy.max() + 2)]) & (c[..., 3] > 0) & ~_haut(c)
    taste &= ndimage.binary_erosion(c[..., 3] > 0, iterations=2) & (np.arange(c.shape[1]) >= hx.min() + 4)[None, :]
    taste = _groesste(taste)
    if taste.sum() > 8:
        cy, cx = np.array(np.nonzero(taste)).mean(1)
        _, (iy, ix) = ndimage.distance_transform_edt(~hand, return_indices=True)
        n[taste] = n[iy[taste], ix[taste]]
    else:   # offene Hand: Gerät auf die Handfläche
        cx, cy = hx.mean(), hy.min() + 5
    dx, dy = int(round(cx - gmx)), int(round(cy - gmy))
    n[gy + dy, gx + dx] = stand[gy, gx]
    return n


def _requisit(pose, kasten, farben):
    x0, y0, x1, y1 = kasten
    hell = np.zeros(pose.shape[:2], bool)
    for f in farben:
        hell |= (pose[..., 3] > 0) & np.all(pose[..., :3] == f, axis=-1)
    hell &= _maske(pose.shape, [kasten])
    m = ndimage.binary_dilation(hell, structure=np.ones((3, 3), bool)) & (pose[..., 3] > 0) & _maske(pose.shape, [kasten])
    return m, np.array(np.nonzero(hell)).mean(1)


def requisit_einsetzen(c, a, e, t, kasten_a, kasten_e, loesch, farben):
    ma, sa = _requisit(a, kasten_a, farben)
    me, se = _requisit(e, kasten_e, farben)
    n = fleck_weg(c, loesch, farben)
    quelle, m, s0 = (a, ma, sa) if t < 0.5 else (e, me, se)
    ziel = sa + t * (se - sa)
    dy, dx = [int(round(v)) for v in ziel - s0]
    ys, xs = np.nonzero(m)
    ok = (ys + dy >= 0) & (ys + dy < c.shape[0]) & (xs + dx >= 0) & (xs + dx < c.shape[1])
    n[ys[ok] + dy, xs[ok] + dx] = quelle[ys[ok], xs[ok]]
    return n


def zwischenbilder(fid, an, v, z, anfang, ende):
    x0, y0, x1, y1 = AUSSCHNITT.get((fid, an, v, z), (0, 0, anfang.shape[1], anfang.shape[0]))
    a, e = anfang[y0:y1, x0:x1], ende[y0:y1, x0:x1]
    s = np.asarray(Image.open(QUELLEN / f"pl9_{fid}_{an}_{v}{z}.png").convert("RGBA"))
    w = x1 - x0
    roh = [s[:, i * w:(i + 1) * w].copy() for i in range(s.shape[1] // w)]
    roh = roh[:NUR_BILDER.get((fid, an, v, z), len(roh) - 1)]   # das letzte Bild ist die Endpose
    pal = palette_von(a, e)
    weit = umriss_abstand(a, e)
    aus = []
    for c in roh:
        c = auf_palette(c, pal)
        c = auf_boden(c, unterste(a))
        if (fid, an, v, z) in FLECKEN:
            for kasten, farben in FLECKEN[(fid, an, v, z)]:
                c = fleck_weg(c, kasten, farben)
        c = sc.krumen_weg(c, KRUMEN.get((fid, an, v, z), 4))
        if min(umriss_abstand(c, a), umriss_abstand(c, e)) >= 0.12 * weit:
            aus.append(c)
    if len(aus) > MAX_ZWISCHEN:
        aus = [aus[int(round(i))] for i in np.linspace(0, len(aus) - 1, MAX_ZWISCHEN)]
    if (fid, an, v, z) in REQUISIT:
        aus = [requisit_einsetzen(c, a, e, (k + 1) / (len(aus) + 1), *REQUISIT[(fid, an, v, z)])
               for k, c in enumerate(aus)]
    if (fid, an, v, z) in SPIEGEL:
        kasten, such, weiss = SPIEGEL[(fid, an, v, z)]
        m = _maske(e.shape, [such])
        aus = [kopf_einsetzen(c, e, [kasten], weit=2)
               if 2 * k >= len(aus) and (m & np.all(c[..., :3] == weiss, axis=-1) & (c[..., 3] > 0)).sum() <= 5 else c
               for k, c in enumerate(aus)]
    if (fid, an) in KOPF:
        aus = [kopf_einsetzen(c, a if 2 * k < len(aus) else e, KOPF[(fid, an)]) for k, c in enumerate(aus)]
    voll = []
    for c in aus:
        n = np.zeros_like(anfang)
        n[y0:y1, x0:x1] = c
        voll.append(n)
    return voll


def bauen(fid, an):
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = 1 + max(p for p, _ in ALTE_FOLGE[(fid, an)])
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    posen = [b.get(an, i) for i in range(anzahl)]
    alt = ALTE_FOLGE[(fid, an)]
    neu, idx = [], {}
    for v, z in ROHBILDER[(fid, an)]:
        bilder = zwischenbilder(fid, an, v, z, posen[v], posen[z])
        idx[(v, z)] = list(range(anzahl + len(neu), anzahl + len(neu) + len(bilder)))
        neu += bilder
    folge = []
    for j, (p, n) in enumerate(alt):
        q = alt[j - 1][0] if j else (alt[-1][0] if a.get("schleife") else None)
        t = []
        if (q, p) in idx:
            t = idx[(q, p)]
        elif (p, q) in idx:
            t = idx[(p, q)][::-1]
        elif (fid, an, q, p) in ERSATZ:
            t = idx[ERSATZ[(fid, an, q, p)]][::-1]
        folge += t
        halt = n if n <= 2 else max(2, n - len(t))
        folge += [p] * halt
    sc.anhaengen(b, an, neu)
    if (fid, an) in STAND_KOPF or (fid, an) in GERAET:
        stand = b.get(an, 0)
        for i in range(1, a["bilder"]):
            c = b.get(an, i)
            if (fid, an) in STAND_KOPF:
                rechtecke, brust = STAND_KOPF[(fid, an)]
                dx, dy = beste_schiebung(c, stand, rechtecke, weit=8)
                c = kopf_einsetzen(c, stand, rechtecke, schiebung=(dx, dy))
                if brust:
                    c = brust_einsetzen(c, stand, brust, dx, dy)
            if (fid, an) in GERAET:
                c = geraet_einsetzen(c, stand, *GERAET[(fid, an)])
            b.put(an, i, c)
    for i in HEMD.get((fid, an), ((),))[0]:
        b.put(an, i, hemd_anziehen(b.get(an, i), *HEMD[(fid, an)][1:]))
    if (fid, an) in UMRISS_DUENN:
        for i in range(a["bilder"]):
            b.put(an, i, umriss_duennen(b.get(an, i), UMRISS_DUENN[(fid, an)]))
    if (fid, an) in STIEL:
        for i in range(1, a["bilder"]):
            b.put(an, i, stiel_gerade(b.get(an, i), *STIEL[(fid, an)]))
    if (fid, an) in ALLE_KRUMEN:
        for i in range(1, a["bilder"]):
            b.put(an, i, sc.krumen_weg(b.get(an, i), ALLE_KRUMEN[(fid, an)]))
    for i in STOFF.get((fid, an), ()):
        b.put(an, i, stoff_glaetten(b.get(an, i)))
    a["folge"] = folge
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
    for fid, an in NEU:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            neu_bauen(fid, an)
    for fid, an in EINSTIEG:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            einstieg_bauen(fid, an)
