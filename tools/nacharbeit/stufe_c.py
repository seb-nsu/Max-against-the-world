"""Stufe C der Grafik- und Animationsfunde (ALLE_FUNDE.csv, Pixelkorrekturen ab 13.12.2026).

Wie prueffunde_animation.py: jede Korrektur ist eine Funktion nr_<Fundnummer>. Das Skript liest die Bögen und
Figurendaten aus dem Git-Stand BASIS (main nach Phase 1) und wendet alle Korrekturen der Reihe nach an; wiederholbar,
überschreibt nur die Figuren, die es selbst bearbeitet.

Aufruf: python3 tools/nacharbeit/stufe_c.py
Danach: python3 tools/schritt.py, python3 tools/stand_masse.py, python3 tools/alles_pruefen.py --erzeugen
"""
import io
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
BASIS = "f7090905"   # main nach Phase 1 der offenen Funde (PR 127)
UMRISS = (38, 43, 68, 255)
_bogen = {}


def _git(pfad):
    return subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:{pfad}"], capture_output=True, check=True).stdout


class Bogen:
    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads(_git(f"game/daten/figuren/{fid}.json"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(io.BytesIO(_git(f"game/grafik/figuren/{fid}.png"))).convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)

    def _xy(self, an, i):
        k = self.d["animationen"][an]["von"] + i
        return (k % self.sp) * self.W, (k // self.sp) * self.H

    def get(self, an, i):
        x, y = self._xy(an, i)
        return self.im[y:y + self.H, x:x + self.W].copy()

    def put(self, an, i, c):
        x, y = self._xy(an, i)
        self.im[y:y + self.H, x:x + self.W] = c

    def anim(self, an):
        return self.d["animationen"][an]

    def speichern(self):
        if not np.array_equal(self.im, self.orig):
            Image.fromarray(self.im).save(R / "game/grafik/figuren" / f"{self.fid}.png", optimize=True)
        (R / "game/daten/figuren" / f"{self.fid}.json").write_text(
            json.dumps(self.d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def bogen(fid):
    if fid not in _bogen:
        _bogen[fid] = Bogen(fid)
    return _bogen[fid]


def farbe(c, f):
    """Maske der Pixel mit genau dieser Farbe (RGB)."""
    return (c[..., 3] > 0) & np.all(c[..., :3] == np.array(f[:3]), axis=-1)


def umfaerben(c, tabelle, maske=None):
    """Farben nach Tabelle {alt: neu} ersetzen, optional nur innerhalb der Maske."""
    n = c.copy()
    for alt, neu in tabelle.items():
        m = farbe(c, alt)
        if maske is not None:
            m &= maske
        n[m] = (*neu[:3], 255)
    return n


def umriss_schliessen(c, farbe_umriss=UMRISS):
    """Transparente Pixel, die an Füllfarbe (nicht Umriss) grenzen, bekommen die Umrissfarbe."""
    a = c[..., 3] > 0
    innen = a & ~farbe(c, farbe_umriss)
    rand = ndimage.binary_dilation(innen, structure=np.ones((3, 3), bool)) & ~a
    n = c.copy()
    n[rand] = farbe_umriss
    return n


def verschieben(c, maske, dx, dy):
    """Pixel der Maske um (dx, dy) verschieben; frei gewordene Stellen werden durchsichtig."""
    n = c.copy()
    n[maske] = 0
    ys, xs = np.nonzero(maske)
    n[ys + dy, xs + dx] = c[ys, xs]
    return n


def anhaengen(b, an, neue):
    """Neue Bilder hinten an eine Animation hängen. Ist die Zelle dahinter belegt, zieht die Animation in die erste
    freie Lücke passender Länge um; gibt es keine, wächst der Bogen um eine Zeile. Gibt die neuen Indizes zurück."""
    a = b.anim(an)
    alt = [b.get(an, i) for i in range(a["bilder"])]
    belegt = set()
    for name, v in b.d["animationen"].items():
        if name != an:
            belegt.update(range(v["von"], v["von"] + v["bilder"]))
    n = len(alt) + len(neue)
    zellen = b.sp * (b.im.shape[0] // b.H)
    start = None
    for k in [a["von"]] + list(range(zellen)):
        if k + n <= zellen and not belegt.intersection(range(k, k + n)):
            start = k
            break
    if start is None:
        b.im = np.concatenate([b.im, np.zeros((b.H, b.im.shape[1], 4), b.im.dtype)])
        b.orig = np.concatenate([b.orig, np.zeros((b.H, b.orig.shape[1], 4), b.orig.dtype)])
        return anhaengen(b, an, neue)
    for i in range(a["bilder"]):
        b.put(an, i, np.zeros_like(alt[0]))
    a["von"], a["bilder"] = start, n
    for i, c in enumerate(alt + list(neue)):
        b.put(an, i, c)
    return list(range(len(alt), n))


def krumen_weg(c, kleiner=8):
    """Lose Pixelgruppen (weniger als kleiner Pixel, 8er-Nachbarschaft) entfernen."""
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
    if n:
        groesse = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
        for k in np.nonzero(groesse < kleiner)[0]:
            c[lab == k + 1] = 0
    return c


def fusspunkt(c, zeilen=6):
    """(unterste Zeile, mittleres x der untersten Zeilen) einer Figur."""
    a = c[..., 3] > 0
    ys = np.nonzero(a.any(1))[0]
    u = int(ys.max())
    xs = np.nonzero(a[u - zeilen + 1:u + 1].any(0))[0]
    return u, int(round((xs.min() + xs.max()) / 2))


def schieben(c, dx, dy):
    n = np.zeros_like(c)
    h, w = c.shape[:2]
    ys0, ys1 = max(0, dy), min(h, h + dy)
    xs0, xs1 = max(0, dx), min(w, w + dx)
    n[ys0:ys1, xs0:xs1] = c[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    return n


def auf_fuss(c, ref):
    """c so verschieben, dass sein Fußpunkt auf dem von ref steht."""
    (u1, x1), (u2, x2) = fusspunkt(c), fusspunkt(ref)
    return schieben(c, x2 - x1, u2 - u1)


def bereich(c, x0, y0, x1, y1):
    m = np.zeros(c.shape[:2], bool)
    m[y0:y1, x0:x1] = True
    return m & (c[..., 3] > 0)


# ---------------------------------------------------------------- Max, Pixel und Prolog

def nr_820():
    """Max barfuß: Der ferne Fuß war in Erdbraun gemalt und las sich als Schuh. Seine Haut eine Palettenstufe
    heller (Schattenton der nahen Haut). In 1 und 5 beugt die Zehenspitze des abhebenden Fußes leicht nach vorn."""
    b = bogen("max")
    for i in range(b.anim("barfuss")["bilder"]):
        c = b.get("barfuss", i)
        unten_m = np.zeros(c.shape[:2], bool)
        unten_m[150:] = True
        c = umfaerben(c, {(139, 109, 90): (194, 133, 105), (116, 79, 63): (184, 111, 80)}, unten_m)
        b.put("barfuss", i, c)
    for i in (1, 5):
        c = b.get("barfuss", i)
        _zehen_vor(c)
        b.put("barfuss", i, c)


def _zehen_vor(c):
    """Die beiden untersten Zeilen der tiefsten Spitze (abhebender Fuß, nicht der Standfuß) einen Pixel nach vorn."""
    haut = np.zeros(c.shape[:2], bool)
    for f in ((232, 183, 150), (194, 133, 105), (184, 111, 80)):
        haut |= farbe(c, f)
    lab, n = ndimage.label(ndimage.binary_dilation(haut, iterations=1) & (c[..., 3] > 0))
    best = None
    for k in range(1, n + 1):
        ys, xs = np.nonzero(lab == k)
        if len(ys) < 20:
            continue
        # der abhebende Fuß steht schräg: seine Höhe ist größer als beim flachen Standfuß
        h = ys.max() - ys.min()
        if best is None or h > best[0]:
            best = (h, k)
    if best is None:
        return
    m = lab == best[1]
    ys, xs = np.nonzero(m)
    tief = ys.max()
    spitze = m & (np.arange(c.shape[0])[:, None] >= tief - 2)
    c[:] = umriss_schliessen(verschieben(c, spitze, 1, -1))


def nr_830():
    """Max aufheben: Zwischen der Hocke (3) und dem halben Aufrichten (4) fehlte eine tiefe Stufe. Neues Bild:
    Bild 2 (gebeugt, Hände an den Knien) mit der geschlossenen Faust aus 4 an der Stelle der offenen Hand; erst
    danach richtet 4 und 5 auf."""
    b = bogen("max")
    zwei, vier = b.get("aufheben", 2), b.get("aufheben", 4)
    neu = zwei.copy()
    jeans = (18, 78, 137, 255)
    # offene Hand über dem Knie (Haut, Haar-Ton als Fingerschatten, Fingerlinien) durch Hosenstoff ersetzen
    feld = np.zeros(neu.shape[:2], bool)
    feld[134:153, 202:217] = True
    hand = feld & (farbe(neu, (232, 183, 150)) | farbe(neu, (115, 62, 57)) | farbe(neu, (24, 20, 37)))
    neu[hand] = jeans
    # Faust aus Bild 4 (Zeilen 103–118, Spalten 210–225) über die Kniestelle setzen
    faust = vier[103:118, 210:226]
    deckend = faust[..., 3] > 0
    ziel = neu[135:150, 202:218]
    ziel[deckend] = faust[deckend]
    neu = umriss_schliessen(neu)
    (k,) = anhaengen(b, "aufheben", [neu])
    b.anim("aufheben")["folge"] = [0, 1, 2, 3, 3, 3, k, k, 4, 5, 6, 6, 0]


def nr_831():
    """Max fallen: In Bild 5 (liegend, Kapuze halb über) war die Kapuzenöffnung bis auf einen Wangenrest leer. Eine
    schmale Haarkante (zwei Pixel) an der Innenseite der Öffnung, über der Wange, verbindet Bild 4 mit 5."""
    b = bogen("max")
    c = b.get("fallen", 5)
    innen = farbe(c, (38, 43, 68))
    feld = np.zeros(innen.shape, bool)
    feld[143:162, 141:148] = True
    links = farbe(c, (24, 20, 37))
    nah = np.zeros(innen.shape, bool)
    nah[:, 1:] |= links[:, :-1]
    nah[:, 2:] |= links[:, :-2]
    c[innen & feld & nah] = (115, 62, 57, 255)
    b.put("fallen", 5, c)


def nr_832():
    """Max melken: In 0 und 4 schnellten beide Hände bis vors Gesicht hoch und fielen im nächsten Bild wieder an die
    Ziege. Neu: Körper, Arme und Ziege aus dem Griffbild 1 (bzw. 5), die Hände samt Unterarm nur zwei Pixel
    angehoben; Kopf und Grimasse bleiben aus 0 bzw. 4."""
    b = bogen("max")
    for ziel, griff in ((0, 1), (4, 5)):
        alt, neu = b.get("melken", ziel), b.get("melken", griff).copy()
        ka, kn = _kopf(alt), _kopf(neu)
        dy, dx = [int(round(v)) for v in np.mean(np.nonzero(kn), axis=1) - np.mean(np.nonzero(ka), axis=1)]
        weg = ndimage.binary_dilation(kn, iterations=2)
        weg[97:] = False
        neu[weg & ~farbe(neu, (58, 68, 102))] = 0
        ys, xs = np.nonzero(ka)
        neu[ys + dy, xs + dx] = alt[ys, xs]
        # Unterarm und Hände (Block über der Ziegenhüfte) zwei Zeilen nach oben, unten mit der Nachbarzeile füllen
        x0, x1, y0, y1 = 160, 193, 97, 113
        block = neu[y0:y1, x0:x1].copy()
        neu[y0 - 2:y1 - 2, x0:x1] = np.where(block[..., 3:] > 0, block, neu[y0 - 2:y1 - 2, x0:x1])
        neu[y1 - 2:y1, x0:x1] = neu[y1:y1 + 1, x0:x1]
        b.put("melken", ziel, umriss_schliessen(krumen_weg(neu)))


def _kopf(c, bis=97):
    """Kopf einer Figur: Haare und Haut oberhalb der Zeile bis, als größte zusammenhängende Fläche mit Umriss."""
    m = (c[..., 3] > 0) & ~farbe(c, (58, 68, 102)) & ~farbe(c, (38, 43, 68))
    m[bis:] = False
    lab, n = ndimage.label(m)
    if n == 0:
        return m
    groesse = ndimage.sum(m, lab, range(1, n + 1))
    k = lab == (int(np.argmax(groesse)) + 1)
    nah = ndimage.binary_dilation(k, iterations=3)
    k |= np.isin(lab, np.unique(lab[nah & m]))
    k &= lab > 0
    k = ndimage.binary_closing(k, iterations=2) & (c[..., 3] > 0)
    k |= ndimage.binary_dilation(k, structure=np.ones((3, 3), bool)) & farbe(c, (38, 43, 68))
    # Haarspitzen: Umrisslinien im oberen Kopfteil, die am Kopf hängen
    oben = int(np.nonzero(k.any(1))[0].min()) + 22
    spitz = farbe(c, (38, 43, 68)) | farbe(c, (24, 20, 37))
    spitz[oben:] = False
    lab2, _ = ndimage.label(spitz, structure=np.ones((3, 3), bool))
    k |= np.isin(lab2, np.unique(lab2[ndimage.binary_dilation(k, structure=np.ones((3, 3), bool)) & spitz])) & (lab2 > 0)
    k[bis:] = False
    return k


def nr_833():
    """Max vom Sofa aufstehen: Von 6 (Stand, Arme unten) sprang der Arm ohne Zwischenstufe hinter den Kopf (7) und
    zurück. Die Armhebung aus gaehnen, Bild 2 (Faust vor der Brust), steht als neues Bild auf dem Fußpunkt von 6
    je einen Takt vor und nach 7."""
    b = bogen("max")
    zw = auf_fuss(b.get("gaehnen", 2), b.get("vom_sofa_aufstehen", 6))
    (k,) = anhaengen(b, "vom_sofa_aufstehen", [zw])
    b.anim("vom_sofa_aufstehen")["folge"] = [0, 0, 0, 1, 2, 3, 4, 5, 6, k, 7, 7, 7, 7, k, 6, 8]


def nur_hauptteil(c):
    """Alles außer der größten zusammenhängenden Fläche (8er-Nachbarschaft) entfernen."""
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
    if n > 1:
        groesse = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
        c[(lab > 0) & (lab != int(np.argmax(groesse)) + 1)] = 0
    return c


def nr_840():
    """Max vom Boden aufstehen: In 6 und 7 schwebten beide Schuhe 5 px über der Standlinie von 5 und 8."""
    b = bogen("max")
    for i in (6, 7):
        c = b.get("vom_boden_aufstehen", i)
        b.put("vom_boden_aufstehen", i, schieben(c, 0, 199 - fusspunkt(c)[0]))


def nr_860():
    """Max kaugummi: Die große Blase (3) verschwand beim Wechsel zum Stand mit einem Schlag. Bilder 2 und 1 laufen
    jetzt kurz rückwärts, die Blase schrumpft zurück."""
    a = bogen("max").anim("kaugummi")
    a["folge"] = a["folge"] + [2, 2, 1, 1]


def nr_866():
    """Max mit Energiezelle: In 1 standen sechs lose dunkle Pixelgruppen neben Haar, Schulter und Hand."""
    b = bogen("max")
    b.put("mit_energiezelle", 1, nur_hauptteil(b.get("mit_energiezelle", 1)))


def nr_895():
    """Max mit Kornsack: Hinter dem Schuh lagen ein dunkler Strich und zwei kleine Gruppen frei auf dem Boden."""
    b = bogen("max")
    b.put("mit_kornsack", 1, nur_hauptteil(b.get("mit_kornsack", 1)))


def nr_877():
    """Pixel niesen: Die gestauchte Niespose (2) hing vier Takte am Anschlag, jetzt zwei. In 3 stand links hinter
    der Schulter ein loser dunkler Fleck."""
    b = bogen("pixel")
    b.anim("niesen")["folge"] = [0, 1, 1, 1, 1, 1, 2, 2, 3, 3, 3, 3, 3, 0, 0]
    b.put("niesen", 3, nur_hauptteil(b.get("niesen", 3)))


def nr_841():
    """Max kapsel_aussteigen: Aus der tiefen Hocke stand Max in einem Takt aufrecht (Scheitel +45 px). Dazwischen
    jetzt zwei halb aufgerichtete Haltungen aus vom_sofa_aufstehen (Bild 1 und 4) auf demselben Sohlenpunkt."""
    b = bogen("max")
    ref = b.get("kapsel_aussteigen", 1)
    neu = [auf_fuss(bogen("max").get("vom_sofa_aufstehen", i), ref) for i in (1, 4)]
    k1, k2 = anhaengen(b, "kapsel_aussteigen", neu)
    b.anim("kapsel_aussteigen")["folge"] = [0, 0, 0, 0, k1, k1, k2, 1, 1, 1]


def nr_842():
    """Max kapsel_einsteigen: der Gegenweg, dieselben Zwischenhaltungen rückwärts; die spätere Sitzseite trägt."""
    b = bogen("max")
    ref = b.get("kapsel_einsteigen", 0)
    neu = [auf_fuss(b.get("vom_sofa_aufstehen", i), ref) for i in (4, 1)]
    k1, k2 = anhaengen(b, "kapsel_einsteigen", neu)
    b.anim("kapsel_einsteigen")["folge"] = [0, 0, k1, k2, k2, 1, 1, 1, 1]


def nr_873():
    """Pixel tasse: Die Tasse stand in 1 an der Pfote und war in 2 spurlos weg. Neues Bild nach 1: der Stoß aus 2 mit
    der Tasse aus 1, um 35 Grad nach vorn gekippt, rechts unter der Pfote (hinter ihr); danach 2 ohne Tasse (sie ist gefallen)."""
    b = bogen("pixel")
    eins, zwei = b.get("tasse", 1), b.get("tasse", 2)
    tasse = Image.fromarray(eins[89:102, 100:114])
    kipp = np.asarray(tasse.rotate(-35, resample=Image.NEAREST, expand=True))
    neu = zwei.copy()
    h, w = kipp.shape[:2]
    y0, x0 = 102 - h, 114
    feld = neu[y0:y0 + h, x0:x0 + w]
    deck = (kipp[..., 3] > 0) & (feld[..., 3] == 0)   # hinter der Pfote
    feld[deck] = kipp[deck]
    (k,) = anhaengen(b, "tasse", [neu])
    b.anim("tasse")["folge"] = [0, 0, 1, 1, 1, 1, 1, k, k, 2, 2, 2, 0, 0]


def nah_fuellen(c, maske):
    """Pixel der Maske mit der Farbe des nächsten deckenden Pixels außerhalb der Maske füllen."""
    quelle = (c[..., 3] > 0) & ~maske
    _, (iy, ix) = ndimage.distance_transform_edt(~quelle, return_indices=True)
    c[maske] = c[iy[maske], ix[maske]]
    return c


def nr_874():
    """Pixel morse: Der kleine Halsanhänger aus 1 wurde in 2 zu einem großen türkisen Fleck bis auf die Brust. Jetzt
    leuchtet nur der Anhänger selbst (5 × 5 Pixel unter dem Halsband), der Rest des Flecks ist wieder Fell."""
    b = bogen("pixel")
    c = b.get("morse", 2)
    tuerkis = (c[..., 3] > 0) & (c[..., 2] > 200) & (c[..., 1] > 200) & (c[..., 0] < 120)
    ys, xs = np.nonzero(tuerkis)
    if len(ys):
        cy, cx = int(ys.min()) + 3, int(np.median(xs))
        bleibt = np.zeros(tuerkis.shape, bool)
        bleibt[cy - 2:cy + 3, cx - 2:cx + 3] = True
        for dy, dx in ((-2, -2), (-2, 2), (2, -2), (2, 2)):
            bleibt[cy + dy, cx + dx] = False
        c = nah_fuellen(c, tuerkis & ~bleibt)
        rand = ndimage.binary_dilation(tuerkis & bleibt) & ~(tuerkis & bleibt) & (c[..., 3] > 0)
        c[rand & ~farbe(c, UMRISS)] = (90, 105, 136, 255)   # Fassung des Anhängers
    b.put("morse", 2, c)


def vorderpfote_x(c, zeilen=5):
    a = c[..., 3] > 0
    u = int(np.nonzero(a.any(1))[0].max())
    return int(np.nonzero(a[u - zeilen + 1:u + 1].any(0))[0].max())


def nr_867():
    """Pixel fauchen: Die Sitzposen 2 und 3 standen gegen das Schlussbild 4 versetzt (3 um 8 px weiter rechts), der
    Schwanz rutschte beim Wechsel 3 → 4 weit nach links. 2 und 3 jetzt mit der Standpfote auf der von 4."""
    b = bogen("pixel")
    ziel = vorderpfote_x(b.get("fauchen", 4))
    for i in (2, 3):
        c = b.get("fauchen", i)
        b.put("fauchen", i, schieben(c, ziel - vorderpfote_x(c), 0))


def nr_839():
    """Max hinsetzen: Ab dem Sitzkontakt (4) wanderte die ganze Figur noch um bis zu 6 px nach links (Gesäß und
    Schienbeine). 5 bis 8 stehen jetzt mit der Gesäßkante (Zeilen 130–150) auf der von 4."""
    b = bogen("max")

    def kante(c):
        a = c[..., 3] > 0
        return float(np.median([np.nonzero(a[y])[0].min() for y in range(130, 151) if a[y].any()]))

    ziel = kante(b.get("hinsetzen", 4))
    for i in range(5, 9):
        c = b.get("hinsetzen", i)
        b.put("hinsetzen", i, schieben(c, int(round(ziel - kante(c))), 0))


def nr_844():
    """Max portalgeraet: Beim Auslösen (2) sprang die ganze Figur 7 px zurück und der vordere Fuß glitt weg. Neues
    Bild 2: Stand und Beine aus 1, Kopf mit erschrockenem Gesicht und Mündungsblitz aus 2; Unterarme, Hände und
    Gerät zucken 2 px zurück (Rückstoß nur in Ellbogen und Schulter)."""
    b = bogen("max")
    eins, zwei = b.get("portalgeraet", 1), b.get("portalgeraet", 2)
    neu = eins.copy()
    ka, kn = _kopf(zwei, bis=60), _kopf(eins, bis=60)
    dy, dx = [int(round(v)) for v in np.mean(np.nonzero(kn), axis=1) - np.mean(np.nonzero(ka), axis=1)]
    weg = ndimage.binary_dilation(kn, iterations=2)
    weg[60:] = False
    neu[weg & ~farbe(neu, (58, 68, 102))] = 0
    ys, xs = np.nonzero(ka)
    neu[ys + dy, xs + dx] = zwei[ys, xs]
    # Rückstoß: Unterarme, Hände und Gerät (rechts der Schulter) 2 px zurück
    x0, y0, y1 = 185, 20, 75
    block = neu[y0:y1, x0:].copy()
    neu[y0:y1, x0:] = 0
    ziel = neu[y0:y1, x0 - 2:-2]
    deck = block[..., 3] > 0
    ziel[deck] = block[deck]
    # Mündungsblitz aus 2 (rechts der Gerätespitze) mitnehmen, auf die neue Spitze gesetzt
    spitze1 = int(np.nonzero((block[..., 3] > 0).any(0))[0].max()) + x0 - 2
    a2 = zwei[30:60] [..., 3] > 0
    spalten = np.nonzero(a2.any(0))[0]
    blitz_x0 = 228
    blitz = zwei[30:60, blitz_x0:]
    hell = (blitz[..., 3] > 0) & ((blitz[..., 0] > 200) | ~farbe(blitz, UMRISS))
    rechts = int(spalten.max())
    versatz = spitze1 - (rechts - 8)
    ziel = neu[30:60, blitz_x0 + versatz:blitz_x0 + versatz + blitz.shape[1]]
    m = hell[:, :ziel.shape[1]] & (ziel[..., 3] == 0)
    ziel[m] = blitz[:, :ziel.shape[1]][m]
    b.put("portalgeraet", 2, umriss_schliessen(krumen_weg(neu)))


def nr_855():
    """Max kopf_schuetteln: Der Kopf in 2 war anders gezeichnet (dünner Umriss, ungegliedertes Braun) und wirkte wie
    ein Zeichnungswechsel. Kopf aus 1 an der Kopfstelle von 2; die Hand zum Stoppzeichen bleibt."""
    b = bogen("max")
    eins, zwei = b.get("kopf_schuetteln", 1), b.get("kopf_schuetteln", 2)
    k1, k2 = _kopf(eins, bis=56), _kopf(zwei, bis=56)
    # Lage: Hinterkopf (linke Haarkante) und Scheitel von 2
    (y1, x1), (y2, x2) = [(int(np.nonzero(k.any(1))[0].min()), int(np.nonzero(k.any(0))[0].min())) for k in (k1, k2)]
    neu = zwei.copy()
    weg = ndimage.binary_dilation(k2, iterations=2)
    weg[56:] = False
    neu[weg & ~farbe(neu, (58, 68, 102))] = 0
    ys, xs = np.nonzero(k1)
    neu[ys + y2 - y1, xs + x2 - x1] = eins[ys, xs]
    b.put("kopf_schuetteln", 2, umriss_schliessen(krumen_weg(neu)))


def nr_857():
    """Max schlucken: In 2 schlossen sich nur die Augen, es las sich wie Blinzeln. Das Kinn ist einen Pixel
    eingezogen, unter ihm sitzt ein kurzer heller Kehlakzent."""
    b = bogen("max")
    c = b.get("schlucken", 2)
    haut = (232, 183, 150, 255)
    for y in range(49, 53):
        xs = np.nonzero(farbe(c[y:y + 1], haut)[0])[0]
        if len(xs):
            x = int(xs.max())
            c[y, x + 1:x + 3] = 0
            c[y, x] = UMRISS
    c[54:56, 197] = (240, 192, 156, 255)
    b.put("schlucken", 2, c)


def nr_859():
    """Max suchlauf: Hand und Fernbedienung über der Stirn waren eine einzige schmale Silhouette. Das Gerät ragt jetzt
    als eigener dunkler Körper mit rotem Knopf zwei Pixel über die Fingerspitzen hinaus."""
    b = bogen("max")
    c = b.get("suchlauf", 1)
    x0, x1, y0, y1 = 218, 223, 6, 12
    c[y0:y1, x0:x1] = (24, 20, 37, 255)
    c[y0 + 1:y1, x0 + 1:x1 - 1] = (58, 68, 102, 255)
    c[y0 + 2, x0 + 2] = (255, 0, 68, 255)
    b.put("suchlauf", 1, c)


KORREKTUREN = {int(n[3:]): f for n, f in dict(globals()).items() if n.startswith("nr_") and callable(f)}

def kaesemann_nachziehen():
    """Der Käsemann (max_kaesemann) ist Max' Blatt mit Maske und Umhang (tools/grafik_w4/kaesemann.py). Für jede hier
    geänderte Max-Bewegung werden nur ihre Käsemann-Bilder neu aus den neuen Max-Bildern gebaut (gleiche Auflage wie
    kaesemann.py); alle anderen Käsemann-Zellen, auch die nachgearbeiteten Gesten, bleiben unangetastet."""
    if "max" not in _bogen:
        return
    import sys
    sys.path.insert(0, str(R / "tools" / "grafik_w4"))
    import kaesemann as K
    m, k = _bogen["max"], bogen("max_kaesemann")
    alt = json.loads(_git("game/daten/figuren/max.json"))["animationen"]
    for name, a in m.d["animationen"].items():
        aa = alt.get(name)
        neu = [m.get(name, i) for i in range(a["bilder"])]
        if aa is not None and aa == a:
            gleich = all(np.array_equal(neu[i], _zelle(m.orig, m, aa["von"] + i)) for i in range(a["bilder"]))
            if gleich:
                continue
        if name not in k.d["animationen"]:
            continue
        bilder = []
        for i, c in enumerate(neu):
            b = c.copy()
            if name == "gehen_hinten":
                K.umhang_ruecken(b)
            elif (name, i) == ("aufheben", 3):
                K.umhang_gebeugt(b)
            else:
                K.umhang(b, 2 if name.startswith("walk") and i % 2 else 0)
            K.maske(b, c, K.AUGE_FEST.get((name, i)))
            bilder.append(b)
        ka = k.d["animationen"][name]
        alt_n = ka["bilder"]
        for i in range(min(alt_n, len(bilder))):
            k.put(name, i, bilder[i])
        if len(bilder) > alt_n:
            anhaengen(k, name, bilder[alt_n:])
        for schluessel in ("folge", "ms", "schleife"):
            if schluessel in a:
                ka[schluessel] = a[schluessel]


def _zelle(im, b, n):
    return im[(n // b.sp) * b.H:(n // b.sp + 1) * b.H, (n % b.sp) * b.W:(n % b.sp + 1) * b.W]


if __name__ == "__main__":
    for nr in sorted(KORREKTUREN):
        KORREKTUREN[nr]()
    kaesemann_nachziehen()
    for b in _bogen.values():
        b.speichern()
    print("Korrekturen:", ", ".join(f"Nr {n}" for n in sorted(KORREKTUREN)), "| Bögen:", ", ".join(sorted(_bogen)))
