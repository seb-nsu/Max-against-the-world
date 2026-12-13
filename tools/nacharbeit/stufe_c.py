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


QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"


def quelle(name):
    """Zelle aus quellen/stufe_c (Gemini-Nachmalung, auf Zellgröße, Palette und Fußlinie zurückgerechnet)."""
    return np.asarray(Image.open(QUELLEN / f"{name}.png").convert("RGBA")).copy()


def kopf_behalten(neu, alt, bis=60):
    """Kopf aus dem alten Bild über das nachgemalte legen (Gesicht bleibt pixelgenau wie gezeichnet)."""
    ka, kn = _kopf(alt, bis), _kopf(neu, bis)
    dy, dx = [int(round(v)) for v in np.mean(np.nonzero(kn), axis=1) - np.mean(np.nonzero(ka), axis=1)]
    weg = ndimage.binary_dilation(kn, iterations=2)
    weg[bis:] = False
    neu = neu.copy()
    neu[weg & ~farbe(neu, (58, 68, 102))] = 0
    ys, xs = np.nonzero(ka)
    neu[ys + dy, xs + dx] = alt[ys, xs]
    return umriss_schliessen(krumen_weg(neu))


def bereich(c, x0, y0, x1, y1):
    m = np.zeros(c.shape[:2], bool)
    m[y0:y1, x0:x1] = True
    return m & (c[..., 3] > 0)


# ---------------------------------------------------------------- Max, Pixel und Prolog

def nr_820():
    """Max barfuß: Der ferne Fuß war in Erdbraun gemalt und las sich als Schuh, die Füße waren formlose Keile.
    Sebastian 13.12.: „barfuß ist der Lauf noch etwas komisch und die Füße“. Füße aller 8 Bilder neu (Gemini auf
    dem Bildstreifen des Laufs: Ferse, Gewölbe, Knöchel, Zehen; Aufsetzen mit der Ferse, Abdruck über die Zehen),
    eingepasst auf Palette und Umriss, Jeans und Knöchelansatz bleiben. Die Zeilen 140–199 kommen aus
    quellen/stufe_c/820_barfuss_<i>.png."""
    b = bogen("max")
    for i in range(b.anim("barfuss")["bilder"]):
        c = b.get("barfuss", i)
        c[140:200] = quelle(f"820_barfuss_{i}")
        b.put("barfuss", i, c)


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


def nr_834():
    """Max wackeln: Aus dem ruhigen Stand (1) ging es ohne Vorstufe in die Ein-Bein-Haltung. Bild 1 neu (Gemini aus
    Bild 1 und 2, Freigabe stufe-c-gemini): die hintere Ferse hebt ab, der nahe Arm hebt sich zum Ausgleich; der Kopf
    bleibt aus dem alten Bild."""
    b = bogen("max")
    alt = b.get("wackeln", 1)
    b.put("wackeln", 1, kopf_behalten(quelle("834_wackeln_1"), alt))


def auf_boden(c, boden):
    return schieben(c, 0, boden - fusspunkt(c)[0])


def nr_829():
    """Pixel tragen: Der Schwanz stand in 3 fast senkrecht und lag in 4 sofort wieder waagerecht. In 3 jetzt nur
    leicht angehoben (Gemini, nur der Schwanz übernommen; Körper und Beine bleiben)."""
    b = bogen("pixel")
    c, g = b.get("tragen", 3), quelle("829_tragen_3")
    feld = np.zeros(c.shape[:2], bool)
    feld[:80, :] = True
    c[feld] = 0
    c[feld & (g[..., 3] > 0)] = g[feld & (g[..., 3] > 0)]
    b.put("tragen", 3, krumen_weg(c))


def nr_835():
    """Max speer: Aus geschlossenen Füßen kam in einem Bild der breite Stand mit erhobenem Speer, nach dem Wurf schloss
    sich der Stand ebenso abrupt. Bild 1 neu (Gemini): Speer tief in der Hand, Vorderfuß gesetzt. Neues Bild nach 10
    (Gemini): halber Schritt zurück, Hinterfuß auf der Spitze."""
    b = bogen("max")
    b.put("speer", 1, quelle("835_speer_1"))
    (k,) = anhaengen(b, "speer", [quelle("835_speer_10b")])
    f = b.anim("speer")["folge"]
    i = f.index(11)
    b.anim("speer")["folge"] = f[:i] + [k] + f[i:]


def nr_843():
    """Max lichtroehre_schwingen (auch Käsemann, Nr 1275): Die Röhre sprang von hinter der Schulter direkt in die tiefe
    Diagonale. Neues Zwischenbild (Gemini): Röhre waagerecht vor dem Körper, beide Hände am Griff. Es nimmt zwei Takte
    der langen Tiefpose."""
    b = bogen("max")
    (k,) = anhaengen(b, "lichtroehre_schwingen", [quelle("843_lichtroehre_mitte")])
    b.anim("lichtroehre_schwingen")["folge"] = [0, 0, 1, 1, 1, 1, 1, k, k, 2, 2, 3, 3, 3, 3, 3, 0, 0]


def nr_1274():
    """Max und Käsemann erstarren: Aus dem Stand mit geschlossenen Füßen kam schlagartig ein Schritt mit vorgezogenem
    Fuß, nach knapp 2 s schnappte er zurück. Bild 1 neu (Gemini): dieselbe erschrockene Dreiviertelansicht, aber
    beide Füße bleiben nebeneinander auf der Stelle; Kopf bis zum Hals aus dem alten Bild 1. Der Käsemann folgt über kaesemann_nachziehen()."""
    bogen("max").put("erstarren", 1, quelle("1274_erstarren_1"))


def nr_1294():
    """Käsemann werfen: Zwischen 600 ms Ausholen und 600 ms Nachwurf gab es keine Zwischenlage des Arms. Neues Bild
    (Gemini): Wurfhand mit der Kugel über der Schulter, vorderer Fuß schon wie in 2. Es nimmt zwei Takte des
    Ausholens."""
    b = bogen("max_kaesemann")
    (k,) = anhaengen(b, "werfen", [quelle("1294_werfen_mitte")])
    b.anim("werfen")["folge"] = [0, 0, 1, 1, 1, 1, k, k, 2, 2, 2, 2, 2, 2, 0, 0]


def nr_863():
    """Max kochloeffel: In 9 hing der Löffel noch neben der Hand und verschwand beim Wechsel zum Stand. Neues Schlussbild
    (Gemini, Kopf aus Bild 9): Hand mit dem Löffel an der Bauchtasche, der Löffel geht hinein."""
    b = bogen("max")
    (k,) = anhaengen(b, "kochloeffel", [quelle("863_kochloeffel_ende")])
    b.anim("kochloeffel")["folge"] = [0, 0, 1, 1, 2, 2, 3, 4, 4, 5, 6, 7, 7, 8, 9, k, k]


# --- Welt 1: Takt-Korrekturen (nur folge) ---

def nr_925():
    """Gollo ring_werfen: Nach den Händen vor dem Gesicht (5) lag er unvermittelt in S. Ein Takt 0 als Rücknahme."""
    bogen("gollo").anim("ring_werfen")["folge"] = [0, 0, 1, 2, 3, 4, 5, 5, 5, 0]


def nr_937():
    """Rotkäppchen pakete: Die Fangpose 2 stand 360 ms eingefroren, dann ging es erst zurück in 1 und danach in die
    Beuge 3. Jetzt fängt 2 direkt in 3 ab, erst danach zurück in 1."""
    bogen("rotkaeppchen").anim("pakete")["folge"] = [0, 0, 0, 1, 1, 2, 2, 3, 3, 3, 3, 3, 1, 1]


def nr_947():
    """Toadi auf_max_zeigen: Der ausgestreckte Finger bekam nur 140 ms und sprang dann an die Brust. 5 hält zwei Takte,
    danach 4, 2, 0 als kurze Rücknahme."""
    b = bogen("toadi")
    b.anim("auf_max_zeigen")["folge"] = [0, 1, 2, 3, 4, 5, 5, 4, 2, 0]
    # Sebastian 13.12.: Die Schuhe waren nicht zu Ende gezeichnet: an der Spitze und unten fehlte die Kontur. In allen
    # Bildern mit diesen Schuhen bekommen die braunen Schuhpixel (unterste 14 Zeilen) eine Kontur zu leeren Nachbarn,
    # Schuhpixel in der letzten Zeile werden Sohle.
    dunkel, braun = np.array([45, 31, 37, 255], np.uint8), (109, 77, 58)
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            c = b.get(an, i)
            s = (c[..., :3] == braun).all(-1)
            s[:b.H - 14] = False
            if not s.any():
                continue
            sp = np.pad(s, 1)
            nb = sp[:-2, 1:-1] | sp[2:, 1:-1] | sp[1:-1, :-2] | sp[1:-1, 2:]
            c[(c[..., 3] == 0) & nb] = dunkel
            c[b.H - 1][s[b.H - 1]] = dunkel
            b.put(an, i, c)


def nr_949():
    """Übungsbesen jagen: Die gestauchte Pose 4 stand 960 ms und schnappte dann in S. 4 ist kürzer, danach 2 und 1."""
    b = bogen("uebungsbesen")
    b.anim("jagen")["folge"] = [0, 0, 0, 0, 1, 1, 1, 1, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 2, 1]
    # Sebastian 13.12.: „beim Besen fehlt das Gesicht?“ Laut Figurenblatt hat er „a small wide-eyed face on the
    # binding“; im Bogen stand nur ein weißer Glanzfleck. Der Fleck wird zum Auge (Pupille unten vorn), daneben ein
    # zweites Auge, wo der Körper Platz hat, darunter ein kurzer Mund. Gilt für alle Bewegungen.
    dunkel, weiss = np.array([38, 43, 68, 255], np.uint8), np.array([255, 255, 255, 255], np.uint8)
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            c = b.get(an, i)
            w = (c[..., :3] > 235).all(-1) & (c[..., 3] > 0)
            lab, n = ndimage.label(w)
            if n == 0:
                continue
            k = int(np.argmax(ndimage.sum(w, lab, range(1, n + 1)))) + 1
            ys, xs = np.nonzero(lab == k)
            y1, x1 = ys.max(), xs.max()
            c[y1, x1] = dunkel
            ex = x1 + 2
            if all(c[y, x, 3] > 0 for y in (y1 - 1, y1) for x in (ex, ex + 1, ex + 2)):
                c[y1 - 1:y1 + 1, ex:ex + 2] = weiss
                c[y1, ex + 1] = dunkel
            mund = c[y1 + 3, x1:x1 + 3]
            mund[mund[:, 3] > 0] = dunkel
            b.put(an, i, c)


def nr_959():
    """Zauberbesen max_wegfegen: Max lag in 6 flach und saß in 7 unvermittelt aufrecht. Ein Takt von 7 wird zu 5
    (auf den Ellbogen gestützt) als Zwischenstufe beim Aufrichten."""
    bogen("zauberbesen").anim("max_wegfegen")["folge"] = [0, 0, 0, 0, 1, 1, 2, 3, 4, 5, 5, 6, 6, 6, 5, 7, 7, 7, 7, 7,
                                                            7, 7]


def nr_852():
    """Opa reden_pose: Beim Senken liefen die Hände übereinander, in 3–5 zerfiel die hintere Hand zu einer kleinen
    dunklen Gruppe und verschmolz mit dem Ärmel. Ihre Innenpixel (fast schwarz) werden zum Hautschatten; die Kante zur
    vorderen Hand und zum Hintergrund bleibt dunkel, so liest sie sich wieder als Hand hinter der hellen."""
    b = bogen("opa")
    dunkel, schatten, hell = np.array([24, 20, 37]), np.array([194, 133, 105]), np.array([232, 183, 150])
    for i, (y0, y1, x0, x1) in {3: (119, 128, 108, 121), 4: (120, 128, 108, 121), 5: (121, 130, 108, 118)}.items():
        c = b.get("reden_pose", i)
        ist_d = (c[..., :3] == dunkel).all(-1) & (c[..., 3] > 0)
        nah_hell = ndimage.binary_dilation((c[..., :3] == hell).all(-1), np.ones((3, 3), bool))
        nah_leer = ndimage.binary_dilation(c[..., 3] == 0, np.ones((3, 3), bool))
        feld = np.zeros_like(ist_d)
        feld[y0:y1, x0:x1] = True
        c[feld & ist_d & ~nah_hell & ~nah_leer, :3] = schatten
        b.put("reden_pose", i, c)
    # Sebastian 13.12.: Der rechte Schuh war nicht komplett. An der Spitze hing die obere Kontur (Zeile 203) frei,
    # darunter fehlten in 204/205 die Pixel bis zur Kontur. Gilt für jedes Bild mit dieser Lücke an der Spitze.
    c0 = b.get("reden_pose", 0)
    rot, kontur = c0[206, 110].copy(), c0[203, 118].copy()
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            c = b.get(an, i)
            if not ((c[203, 118] == kontur).all() and (c[204, 115:119, 3] == 0).all() and (c[205, 116] == kontur).all()
                    and (c[206, 118] == kontur).all()):
                continue
            c[204, 114:118] = rot
            c[204, 118] = kontur
            c[205, 116:118] = rot
            c[205, 118] = kontur
            b.put(an, i, c)
    # Außerdem in allen Bildern (auch Gehen): einzelne Löcher im Schuh schließen, Schuhrot an leeren Nachbarn mit
    # Kontur abschließen. walk_alt (alter Gang, im Spiel nicht mehr benutzt) bleibt unverändert.
    for an, a in b.d["animationen"].items():
        if an == "walk_alt":
            continue
        for i in range(a["bilder"]):
            c = b.get(an, i)
            y0 = b.H - 14
            voll = c[..., 3] > 0
            for y in range(y0, b.H - 1):
                for x in range(1, b.W - 1):
                    if not voll[y, x] and voll[y - 1, x] and voll[y + 1, x] and voll[y, x - 1] and voll[y, x + 1]:
                        nb = [tuple(c[y + dy, x + dx]) for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                        c[y, x] = max(set(nb), key=nb.count)
            # Runde 3: im Gehen war der hintere Schuh teils braun (139,95,75) wie halb ausgemalt; nahe am Schuhrot wird
            # das Braun zu Schuhrot
            roh = c[..., :3]
            rot = (roh == (162, 38, 51)).all(-1) | (roh == (116, 27, 36)).all(-1) | (roh == (97, 22, 30)).all(-1)
            nah = ndimage.binary_dilation(rot, np.ones((5, 5), bool))
            nah[:b.H - 18] = False
            c[(roh == (139, 95, 75)).all(-1) & nah, :3] = (162, 38, 51)
            rgb = c[..., :3].astype(int)
            schuh = (c[..., 3] > 0) & (rgb[..., 0] > 85) & (rgb[..., 1] < 60) & (rgb[..., 2] < 70)
            schuh[:y0] = False
            sp = np.pad(schuh, 1)
            c[(c[..., 3] == 0) & (sp[:-2, 1:-1] | sp[2:, 1:-1] | sp[1:-1, :-2] | sp[1:-1, 2:])] = kontur
            b.put(an, i, c)
    # Runde 7 (Sebastian nach Runde 6: Opas Hand ist immer noch nicht behoben, Beine und Oberkörper passen nicht
    # zusammen, durch die Hosenfalten wirkt es doppelt). Ursache: Der Oberkörper war starr, die Hand ein Stempel ohne
    # Arm, die Beine begannen weit vor dem hinteren Jackensaum, und im nahen Bein lag die Stand-Trennlinie der zwei
    # Stand-Beine als zweite Linie neben dem Umriss. Neu aus einem Seiten-Render des 3D-Opa (Casual-Walk, Lage in
    # quellen/stufe_c/render_opa_gang): Hüfte und Gesäß füllen den ganzen Saum, die Beine wechseln sich ab (nahes hell,
    # fernes im Schatten dahinter), je Bein ein Umriss, eine kurze Knie-Falte und die Schattenkante hinten wie im
    # Stand, Stand-Hausschuhe nach der Fußneigung gedreht. Die Hand kommt mit einem Ärmelende aus dem Saum und
    # schwingt gegenläufig zum nahen Bein; der Oberkörper hebt und senkt sich zweimal je Doppelschritt.
    _opa_gang_aus_render(b)

OPA_HOSE, OPA_LINIE, OPA_UMRISS, OPA_SCHATTEN = (232, 183, 150), (24, 20, 37), (38, 43, 68), (194, 133, 105)








OPA_SCHUH_LINKS = {196: 100, 197: 97, 198: 98, 199: 94, 200: 92, 201: 92, 202: 91, 203: 90, 204: 90, 205: 89,
                   206: 89, 207: 89, 208: 90}


def _opa_stand_schuh(idle):
    """Stand-Hausschuh als Stempel (13×31): Zeilen 196–208 ab der Fersenkante, ohne Hosensaum. Die Trennlinie der zwei
    im Stand übereinanderliegenden Schuhe (Spalte 107 unten, Zehenkante Zeile 204) wird Schuhrot, die vom Saum
    verdeckte Fersenkappe (Zeilen 196–202 links) wird ergänzt."""
    S = np.zeros((13, 31, 4), np.uint8)
    for y, xl in OPA_SCHUH_LINKS.items():
        for x in range(xl, 119):
            if idle[y, x, 3] > 0:
                S[y - 196, x - 88] = idle[y, x]
    rot, sohle, umriss = (162, 38, 51, 255), (97, 22, 30, 255), (*OPA_UMRISS, 255)
    for y in range(204, 208):
        S[y - 196, 107 - 88] = rot if y < 207 else sohle
    for x in range(101, 108):
        if tuple(S[8, x - 88, :3]) == OPA_UMRISS:
            S[8, x - 88] = rot
    for y in range(196, 203):
        for x in range(91, OPA_SCHUH_LINKS[y]):
            if S[y - 196, x - 88, 3] == 0:
                S[y - 196, x - 88] = rot
        if S[y - 196, 2, 3] == 0:
            S[y - 196, 2] = umriss
    S[0, 2:OPA_SCHUH_LINKS[196] - 87] = umriss
    return S




GANG_RENDER_OPA = QUELLEN / "render_opa_gang"
OPA_FERN, OPA_FERN_SCHATTEN = (139, 109, 90), (116, 79, 63)
OPA_JACKE, OPA_JACKE_SCHATTEN = (184, 111, 80), (115, 62, 57)


def _opa_hand_mit_aermel(idle):
    """Stand-Hand (Zeilen 143–157 bis Spalte 94, rechts ein Umriss gegen die gleichfarbige Hose) mit vier Zeilen
    Ärmelende darüber (Jacke, Schatten, Saumlinie). Spalte 0 des Stempels = Spalte 74 im Bild."""
    hand = np.zeros((15, 24, 4), np.uint8)
    for y in range(143, 158):
        x0 = next(x for x in range(70, 100) if idle[y, x, 3] > 0)
        hand[y - 143, x0 - 74:21] = idle[y, x0:95]
        hand[y - 143, 21] = (*OPA_UMRISS, 255)
    xs = np.nonzero(hand[0, :, 3] > 0)[0]
    a, e = xs.min() - 1, xs.max() + 1
    aermel = np.zeros((4, 24, 4), np.uint8)
    for r in range(4):
        aermel[r, a:e + 1] = (*(OPA_JACKE if r < 2 else OPA_JACKE_SCHATTEN), 255)
        aermel[r, a] = aermel[r, e] = (*OPA_LINIE, 255)
    aermel[3, a:e + 1] = (*OPA_LINIE, 255)
    return np.concatenate([aermel, hand], 0)


def _opa_beine(c, klassen, schuh, k_nah, k_fern):
    """Beine aus den Render-Klassen: fernes Bein (dunkel) zuerst, dann das nahe. Je Bein Füllung, zwei Pixel
    Schattenkante hinten, Umriss, eine kurze Falte in der Kniemitte, Stand-Hausschuh nach der Neigung gedreht.
    Kleine abgetrennte Stücke des fernen Beins (zwischen den nahen Beinteilen) fallen weg."""
    import render_gang as RG
    k = klassen.copy()
    sicht = (k == 4) | (k == 5)
    lab, n = ndimage.label(sicht)
    if n > 1:
        gr = ndimage.sum(sicht, lab, range(1, n + 1))
        for i, g in enumerate(gr, 1):
            if g < 0.25 * gr.max():
                k[lab == i] = 0
    c = c.copy()
    frei = c[..., 3] == 0
    leer = np.zeros(k.shape + (4,), np.uint8)
    fs = RG.schuh_lage(k == 5, RG.drehen(RG.dunkel(schuh), k_fern)) if (k == 5).sum() >= 25 else leer
    ns = RG.schuh_lage(k == 3, RG.drehen(schuh, k_nah)) if (k == 3).sum() >= 25 else leer
    fs, ns = RG.auf_boden([fs, ns], c.shape[0] - 1)
    fern = None
    for hose_m, s_bild, fuell, schatten in ((RG.glatt(k == 4), fs, OPA_FERN, OPA_FERN_SCHATTEN),
                                            (RG.glatt(k == 2), ns, OPA_HOSE, OPA_SCHATTEN)):
        darf, vorn = (frei, np.zeros_like(frei)) if fern is None else (frei | fern, fern)
        sm = s_bild[..., 3] > 0
        h = RG.bein_anschliessen(hose_m, sm) & darf
        c[h] = (*fuell, 255)
        for y in np.nonzero(h.any(1))[0]:
            x0 = np.nonzero(h[y])[0].min()
            c[y, x0 + 1:x0 + 3] = (*schatten, 255)
        c[RG.rand(h)] = (*OPA_UMRISS, 255)
        ys = np.nonzero(h.any(1))[0]
        if len(ys) > 10:
            yk = int(ys.min() + (ys.max() - ys.min()) * 0.5)
            for dy in (0, 1, 2):
                xs = np.nonzero(h[yk + dy])[0]
                if len(xs) > 8:
                    c[yk + dy, (xs.min() + xs.max()) // 2] = (*OPA_LINIE, 255)
        s2 = sm & ~h & (darf | vorn)
        c[s2] = s_bild[s2]
        fern = h | s2
    return c


def _opa_gang_aus_render(b, saum=131):
    import math
    import sys
    sys.path.insert(0, str(R / "tools" / "nacharbeit"))
    import render_gang as RG
    meta = json.loads((GANG_RENDER_OPA / "gang.json").read_text(encoding="utf-8"))["bilder"]
    w0 = b.get("walk", 0)
    torso = w0.copy()
    torso[saum + 1:] = 0                                  # Oberkörper bis zur Saumlinie aus Gang-Bild 0
    idle = b.get("idle", 0)
    schuh = _opa_stand_schuh(idle)
    hand = _opa_hand_mit_aermel(idle)
    for i, m in enumerate(meta):
        klassen = np.asarray(Image.open(GANG_RENDER_OPA / f"k_{i}.png"))
        dy = m["heben"]
        t = np.zeros_like(torso)
        if dy < 0:
            t[:dy] = torso[-dy:]
        else:
            t[dy:] = torso[:t.shape[0] - dy]
        c = _opa_beine(t, klassen, schuh, m["k_nah"], m["k_fern"])
        a = m["arm_grad"]
        h = RG.rotsprite(hand, a * 0.5) if abs(a * 0.5) > 3 else hand
        x0 = 74 + round(24 * math.sin(math.radians(a))) - (h.shape[1] - hand.shape[1]) // 2
        y0 = saum + dy - 1
        hm = h[..., 3] > 0
        c[y0:y0 + h.shape[0], x0:x0 + h.shape[1]][hm] = h[hm]
        tm = t[..., 3] > 0                                # Ärmelende steckt unter dem Saum
        c[tm] = t[tm]
        b.put("walk", i, c)


def nr_203():
    """Prolog Wohnzimmer (Geburtstag): Die Streupixel auf dem Teppich lasen sich als Krümel. Kleine dunkle Punkte auf
    dem Boden (bis 8 Pixel, mindestens 35 Helligkeitsstufen dunkler als die Umgebung) werden zu jedem dritten Konfetti
    in Rot, Gelb oder Blau aus der Raumpalette, die übrigen verschwinden im Teppich."""
    pfad = "game/grafik/hintergruende/w0_bg_wohnzimmer_geburtstag_v01.png"
    a = np.asarray(Image.open(io.BytesIO(_git(pfad))).convert("RGB")).astype(int)
    h, w = a.shape[:2]
    boden = np.zeros((h, w), bool)
    boden[256:360, 60:560] = True
    boden[:312, :232] = False             # Sofa
    boden[:274, 266:400] = False          # Tischplatte
    boden[:312, 268:290] = False          # Tischbeine
    boden[:312, 370:392] = False
    boden[:290, 430:560] = False          # Fernsehschrank
    hell = a.sum(-1)
    dunkel = boden & (hell < ndimage.median_filter(hell, size=7) - 35)
    lab, n = ndimage.label(dunkel)
    groesse = ndimage.sum(dunkel, lab, range(1, n + 1))
    punkte = [i + 1 for i, x in enumerate(groesse) if x <= 8]
    farben = [(145, 55, 32), (250, 200, 46), (70, 87, 112)]
    umgebung = np.stack([ndimage.median_filter(a[..., j], size=5) for j in range(3)], -1)
    out = a.copy()
    for k, i in enumerate(punkte):
        m = lab == i
        out[m] = farben[(k // 3) % 3] if k % 3 == 0 else umgebung[m]
    pal = np.unique(a.reshape(-1, 3), axis=0)
    neu = (out != a).any(-1)
    out[neu] = pal[((out[neu][:, None, :] - pal[None]) ** 2).sum(-1).argmin(1)]
    Image.fromarray(out.astype(np.uint8)).save(R / pfad)


def nr_869():
    """Pixel minka_umgarnen: Von 3 (aufrecht an Minka geschmiegt) sprang Pixel in 4 waagerecht vor sie, Schwanz und Rücken
    wechselten schlagartig. Neues Zwischenbild (Gemini): Pixel macht einen halben Schritt vor Minka, sie sitzt noch.
    In 4–7 und im neuen Bild enden die Pfoten jetzt mit der Kontur statt an einer flachen Schnittkante."""
    b = bogen("pixel")
    (k,) = anhaengen(b, "minka_umgarnen", [quelle("869_minka_zwischen")])
    b.anim("minka_umgarnen")["folge"] = [0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 3, 3, k, k, 4, 5, 5, 6, 6, 7, 7, 7, 7, 7, 7]
    kontur = np.array([38, 43, 68, 255], np.uint8)
    for i in (4, 5, 6, 7, k):
        c = b.get("minka_umgarnen", i)
        unten = c[b.H - 1]
        unten[unten[:, 3] > 0] = kontur
        b.put("minka_umgarnen", i, c)
    # Sebastian 13.12. (Runde 3/4): beim Anschmiegen hatten weder Pixel noch Minka ein Gesicht. Pixel bekommt das
    # Stand-Auge (idle 0, Zeilen 56–58, Spalten 102–106), jeweils über der weißen Schnauze, damit es mit dem Kopf
    # mitgeht. In 1 schaut er halb nach vorn: zwei Augen links und rechts über der Schnauze, beide im Kopf (Runde 5:
    # das zweite Auge lag außerhalb des Kopfs auf der Schleife, das erste über der Mitte, Pixel wirkte einäugig);
    # in 3 und im Zwischenbild ein Auge im Profil, in 2 ein geschlossenes Auge. Minka in 3 ein dunkles Auge wie in 0.
    vorlage = b.get("idle", 0)[56:59, 102:107]
    # Runde 6 (Sebastian: Positionierung passt immer noch nicht): In 1 ist der Kopf eine Dreiviertelansicht nach
    # rechts, die weiße Schnauze sitzt rechts (Spalten 73–79). Das nahe Auge liegt jetzt links neben der Schnauze
    # (67–71), das ferne schmaler (3 Spalten) rechts darüber am Kopfrand (77–79), beide eine Zeile über der Schnauze.
    for i, (y0, x0), breite in ((1, (51, 67), 5), (1, (51, 77), 3), (3, (56, 82), 5), (k, (61, 88), 5)):
        c = b.get("minka_umgarnen", i)
        t = c[y0:y0 + 3, x0:x0 + breite]
        v = vorlage[:, :breite] if breite == 5 else vorlage[:2, [0, 1, 4]]
        t = t[:v.shape[0]]
        setzen = (v[..., 3] > 0) & (t[..., 3] > 0)
        t[setzen] = v[setzen]
        if i == 3:
            c[45:47, 101:103] = kontur
        b.put("minka_umgarnen", i, c)
    # Runde 4: Minka hatte in 1 und 2 nur einen blaugrauen Fleck statt Auge, Pixel in 2 (Kopf an Minka gedrückt) nur
    # zwei dunkle Pixel. Minka bekommt das dunkle 2×2-Auge wie in 3, Pixel ein geschlossenes, zufriedenes Auge (Bogen).
    weiss = np.array([255, 255, 255, 255], np.uint8)
    for i, (y0, x0) in ((1, (44, 98)), (2, (44, 106))):
        c = b.get("minka_umgarnen", i)
        fleck = c[43:48, x0 - 2:x0 + 3]
        grau = (fleck[..., :3] == (90, 105, 136)).all(-1) | (fleck[..., :3] == (139, 155, 180)).all(-1) \
            | (fleck[..., :3] == (168, 180, 201)).all(-1)
        fleck[grau] = weiss
        c[y0:y0 + 2, x0:x0 + 2] = kontur
        b.put("minka_umgarnen", i, c)
    c = b.get("minka_umgarnen", 2)
    c[51, 89:91] = c[51, 92]                               # alte Striche weg (Fellfarbe daneben)
    for y, x in ((51, 88), (52, 89), (52, 90), (51, 91)):
        c[y, x] = kontur
    b.put("minka_umgarnen", 2, c)



def _umschlag_wie_stand(c, behalten=4):
    rgb = c[..., :3]
    for farben, jeans in ((((90, 105, 136), (58, 68, 102)), (18, 78, 137)), (((54, 63, 81),), (10, 46, 82))):
        m = np.zeros(c.shape[:2], bool)
        for f in farben:
            m |= (rgb == f).all(-1)
        m[:140] = False
        schuh = (rgb == (228, 59, 68)).all(-1) | (rgb == (136, 35, 40)).all(-1) | (rgb == (162, 38, 51)).all(-1)
        m &= ndimage.binary_dilation(schuh, np.ones((31, 11), bool))     # nur der Umschlag über dem Schuh, kein Pulli
        for x in range(c.shape[1]):
            ys = np.nonzero(m[:, x])[0]
            if len(ys) > behalten:
                for y in ys[:-behalten]:
                    c[y, x, :3] = jeans
                c[ys[-behalten] - 1, x, :3] = (38, 43, 68)
    sohle = (rgb == (139, 109, 90)).all(-1)
    sohle[:150] = False
    c[sohle, :3] = (194, 133, 105)
    return c


def nr_862():
    """Max bohne: Der abgestellte Eimer schwebte in 0–3 zwölf Pixel über Max' Sohlenlinie; ab dem Knien (4) stand er
    auf dem Boden. Der Eimer aus Bild 0 rutscht in 0–3 auf die Bodenlinie; verdeckte Teile von Max bleiben vorn. Nach
    12 bleibt es beim Wechsel zu S: der leere Eimer geht ins Inventar (W1_EIMER „leer“)."""
    b = bogen("max")
    c0 = b.get("bohne", 0)
    lab, _ = ndimage.label(c0[..., 3] > 0, np.ones((3, 3)))
    eimer = lab == lab[170, 230]
    for i in range(4):
        c = b.get("bohne", i)
        m = eimer & (c == c0).all(-1)
        alt = c.copy()
        c[m] = 0
        for y, x in zip(*np.nonzero(m)):
            if y + 12 < b.H and (c[y + 12, x, 3] == 0 or m[y + 12, x]):
                c[y + 12, x] = alt[y, x]
        b.put("bohne", i, c)
    # Runde 3 (Sebastian: in Bewegung sehen Schuhe und Hosenlänge anders aus als im Stand; 1288 Beine wirken dick):
    # In Gang, Treppe hoch und Bohne war der Hosenumschlag bis zu 12 Pixel hoch statt 4 wie im Stand, der hintere
    # Schuh hatte eine braune Sohle. Je Spalte bleiben die untersten vier Umschlagpixel, darüber wird es Jeans
    # (vorn hell, hinten dunkel) mit einer Saumlinie; die braune Sohle (139,109,90) wird zum Sohlen-Schattenbeige.
    for an in ("walk", "walk_alt", "treppe_walk", "bohne"):
        for i in range(b.anim(an)["bilder"]):
            b.put(an, i, _umschlag_wie_stand(b.get(an, i)))
    # Sebastian 13.12.: Die Schuhe hatten blaue Stellen. Sohle und Spitze waren in vielen Bildern hellblau-grau
    # (192,203,220 / 139,155,180) statt im Sohlenbeige des Stands; nahe am Schuhrot werden sie Beige bzw. Beigeschatten.
    # Bild 10 (Wasserstrahl am Fuß) bleibt.
    for i in range(b.anim("bohne")["bilder"]):
        if i == 10:
            continue
        c = b.get("bohne", i)
        rgb = c[..., :3]
        rot = (rgb == (228, 59, 68)).all(-1) | (rgb == (162, 38, 51)).all(-1)
        nah = ndimage.binary_dilation(rot, np.ones((5, 5), bool))
        nah[:170] = False
        c[(rgb == (192, 203, 220)).all(-1) & nah, :3] = (232, 183, 150)
        c[(rgb == (139, 155, 180)).all(-1) & nah, :3] = (194, 133, 105)
        b.put("bohne", i, c)
    # Runde 4 (Sebastian: Schuhe sehen in Bewegung immer noch anders aus, Eimerbraun geht in die Schuhe über):
    # Die Schuhe in Gang, Treppe hoch/runter und Bohne sind nach dem Stand neu gemalt (Gemini auf Bildstreifen mit dem
    # Stand-Schuh als Vorlage: roter Hightop, Knöchel über dem Schuh, Schnürband diagonal, kleine beige Kappe, Sohlen-
    # streifen). Eingepasst: Palette des Bogens, nahes Bein hell, fernes dunkel, Rand zur Luft als Kontur. In Bohne
    # 1–3 liegt der ganze Eimer aus Bild 0 mit seinem Umriss vorn, so trennt eine Linie Eimer und Schuh; Eimer,
    # Hand, Pfütze und Wasser bleiben pixelgenau. Zeilen 150–199 aus quellen/stufe_c/862_<animation>_<i>.png.
    for an in ("treppe_walk", "treppe_ab_walk", "bohne"):
        for i in range(b.anim(an)["bilder"]):
            if an == "bohne" and i == 0:
                continue                                   # Bild 0 zeigt schon den Stand-Schuh
            c = b.get(an, i)
            c[150:200] = quelle(f"862_{an}_{i}")
            b.put(an, i, c)
    # Runde 7 (Sebastian nach Runde 6: an den Schuhen wirkt es immer noch wie mehrere Beine, die Hose hat keine Falten
    # mehr). Ursache war der Aufbau selbst: Der Seitengang war ein Teile-Rig aus gedrehten Stand-Beinstücken; Falten
    # drehten mit, Umschläge und Schuhe lagen ohne Tiefe übereinander. Die Beine sind jetzt neu aus einem Seiten-Render
    # des 3D-Modells gemalt (render_gang.py, Lage aus quellen/stufe_c/render_max_gang): je Bein ein Umriss, Umschlag,
    # zwei kurze Falten, der Stand-Schuh nach der Fußneigung gedreht, fernes Bein dunkel dahinter. Pulli, Arme und
    # Kopf bleiben. Käsemann übernimmt das über nr_1288.
    _max_gang_aus_render(b)


JEANS_NAH, JEANS_FERN = (18, 78, 137), (10, 46, 82)


GANG_RENDER = QUELLEN / "render_max_gang"
MAX_HOODIE = (58, 68, 102)
MAX_BEINFARBEN = [(18, 78, 137), (10, 46, 82), (90, 105, 136), (54, 63, 81), (38, 43, 68), (24, 20, 37),
                  (14, 12, 22), (228, 59, 68), (162, 38, 51), (232, 183, 150), (194, 133, 105), (139, 109, 90),
                  (192, 203, 220), (139, 155, 180), (116, 27, 36), (97, 22, 30), (136, 35, 40), (115, 62, 57),
                  (69, 37, 34)]


def _max_rumpf(c, y_ab=130):
    """Max ohne Beine: unterhalb y_ab gehen alle Bein- und Schuhfarben weg, Pulli und sein Umriss bleiben,
    ab Zeile 165 alles."""
    import render_gang as RG
    c = c.copy()
    h = c.shape[0]
    pulli = RG.ist(c, MAX_HOODIE)
    linie = RG.ist(c, (38, 43, 68)) | RG.ist(c, (24, 20, 37)) | RG.ist(c, (14, 12, 22))
    behalten = pulli | (linie & ndimage.binary_dilation(pulli, np.ones((3, 3), bool)))
    behalten[:y_ab] = True
    bein = np.zeros(c.shape[:2], bool)
    for f in MAX_BEINFARBEN:
        bein |= RG.ist(c, f)
    weg = (c[..., 3] > 0) & ~behalten & (bein | (np.arange(h)[:, None] >= 165))
    c[weg] = 0
    return c


def _max_gang_aus_render(b):
    import sys
    sys.path.insert(0, str(R / "tools" / "nacharbeit"))
    import render_gang as RG
    meta = json.loads((GANG_RENDER / "gang.json").read_text(encoding="utf-8"))["bilder"]
    schuh = b.get("idle", 0)[184:200, 180:218]          # Stand-Schuh mit Umschlagkante
    farben = (JEANS_NAH, JEANS_FERN, (90, 105, 136), (54, 63, 81))
    for i, m in enumerate(meta):
        klassen = np.asarray(Image.open(GANG_RENDER / f"k_{i}.png"))
        rumpf = _max_rumpf(b.get("walk", i))
        b.put("walk", i, RG.beine_malen(rumpf, klassen, schuh, m["k_nah"], m["k_fern"], farben))
HOSE_UMRISS = ((38, 43, 68), (24, 20, 37), (14, 12, 22))


def nr_807():
    """Pixel springen: In 0–3 schnitt die Zellkante Pfoten und Bauch flach ab. Die unterste Zeile bekommt die Kontur,
    so endet die Figur geschlossen. Die Höhe von 6 bleibt (springen_zu rechnet sie heraus)."""
    b = bogen("pixel")
    kontur = np.array([38, 43, 68, 255], np.uint8)
    for i in range(4):
        c = b.get("springen", i)
        unten = c[b.H - 1]
        unten[unten[:, 3] > 0] = kontur
        b.put("springen", i, c)
    # Sebastian 13.12.: Halsband nicht ganz durchgezeichnet. In der Landung (6) war nur das Stück am Anhänger da; das
    # Band läuft jetzt zwei Pixel breit am Kinn entlang nach hinten bis unters Ohr, unten mit Schattenrot.
    c = b.get("springen", 6)
    rot, schatten = c[57, 114].copy(), np.array([162, 38, 51, 255], np.uint8)
    for k in range(9):
        y, x = 57 - k, int(round(112 - k * 0.75))
        for xx in (x - 1, x):
            if c[y, xx, 3] and not (c[y, xx, :3] < 60).all():
                c[y, xx] = rot
        if k and c[y + 1, x - 1, 3] and not (c[y + 1, x - 1, :3] < 60).all():
            c[y + 1, x - 1] = schatten
    b.put("springen", 6, c)


def nr_827():
    """Pixel gehen_hinten: Der Schwanz sprang von außen in die Mitte und zur anderen Seite und gab so den Takt vor. In 1
    und 5 liegt die Spitze jetzt zwischen Außenlage und Mitte (Gemini), einen Takt hinter der Hüfte."""
    b = bogen("pixel")
    b.put("gehen_hinten", 1, quelle("827_gehen_hinten_1"))
    b.put("gehen_hinten", 5, quelle("827_gehen_hinten_5"))


def nr_828():
    """Pixel kriechen: Die gestreckte Pfote zog sich über dasselbe Bild 1 zurück, der Schwanz rutschte in den Sitzumriss.
    Das zweite Vorkommen von 1 ist jetzt eine Variante (Gemini) mit der anderen Vorderpfote unter der Brust und
    gestrecktem Schwanz."""
    b = bogen("pixel")
    (k,) = anhaengen(b, "kriechen", [quelle("828_kriechen_3")])
    b.anim("kriechen")["folge"] = [0, 1, 2, k]


def nr_837():
    """Max gezogen: Aus dem Zurücklehnen (1) ging es ohne Übergang in die waagerechte Flugpose. Das letzte Vorkommen von 1
    ist jetzt eine Variante (Gemini): Rumpf schon vorgekippt, hintere Ferse gelöst, nur die vordere Spitze am Boden."""
    b = bogen("max")
    (k,) = anhaengen(b, "gezogen", [quelle("837_gezogen_3")])
    b.anim("gezogen")["folge"] = [1, 1, 1, 1, k, 2, 2, 2, 2]
    # Sebastian 13.12.: Augen prüfen, Schuhe wechseln die Farbe. Im Gemini-Bild waren die Augen rote Streupunkte; das
    # angestrengte Auge aus 1 (Zeilen 40–47, Spalten 161–170) sitzt jetzt um (11, 43) versetzt im Gesicht, rote
    # Streupixel im Kopf nehmen die häufigste Nachbarfarbe an.
    c1, c = b.get("gezogen", 1), b.get("gezogen", k)
    r, g, bl = (c[..., j].astype(int) for j in range(3))
    rot = (c[..., 3] > 0) & (r > 200) & (g < 90) & (bl < 90)
    rot[:, :180] = False
    rot[75:] = False
    for y, x in zip(*np.nonzero(rot)):
        nb = [tuple(c[yy, xx]) for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2) if not rot[yy, xx] and c[yy, xx, 3]]
        c[y, x] = max(set(nb), key=nb.count)
    c[51:59, 204:214] = c1[40:48, 161:171]
    # Runde 3 (Sebastian: „in den Augen fehlt das Weiß“): Augenweiß unter dem Lid, Pupille vorn
    weiss = np.array([255, 255, 255, 255], np.uint8)
    for y, x in ((53, 209), (53, 210), (54, 209), (54, 210)):
        c[y, x] = weiss
    b.put("gezogen", k, c)
    # Flugbild 2: Gesicht von vorn, die runden Augen waren innen hautfarben. Innen weiß, Pupille nach rechts.
    c = b.get("gezogen", 2)
    for y in range(90, 94):
        for x in range(309, 312):
            c[y, x] = weiss
    for y, x in ((91, 311), (92, 311)):
        c[y, x] = c[89, 310]
    for y, x in ((90, 319), (90, 320), (90, 321), (91, 319), (91, 321), (92, 319)):
        c[y, x] = weiss
    b.put("gezogen", 2, c)
    # In 1 (hinterer Schuh) und 2 (beide Schuhe) waren die Schuhe braun statt rot wie im Stand und im neuen Bild.
    braun, schuhrot = np.array([115, 62, 57, 255], np.uint8), np.array([228, 59, 68, 255], np.uint8)
    for i, (y0, y1, x0, x1) in ((1, (176, 200, 130, 160)), (2, (100, 175, 145, 200))):
        c = b.get("gezogen", i)
        t = c[y0:y1, x0:x1]
        t[(t == braun).all(-1)] = schuhrot
        b.put("gezogen", i, c)


def nr_876():
    """Pixel hoodie_ziehen: Während der ganzen Zugphase blieb die Schritthaltung gleich. Zwei mittlere Takte zeigen jetzt
    den Zug (Gemini): Hinterpfoten fest, Hüfte zurück, der Stoff straff."""
    b = bogen("pixel")
    (k,) = anhaengen(b, "hoodie_ziehen", [quelle("876_hoodie_ziehen_2")])
    b.anim("hoodie_ziehen")["folge"] = [0, 0, 1, 1, k, k, 1, 0, 0]


def nr_819():
    """Max gehen_hinten: Der rechte Fuß zeigte in 3 und 4 seine Sohle (groß, dann beim Absenken), der linke nur in 7.
    Bild 0 bekommt die Beine aus 4 gespiegelt: jetzt senkt sich auch der linke Fuß über ein Sohlenbild ab, beide
    Halbschritte haben denselben Akzent. Oberkörper bleibt.
    Sebastian 13.12. (drei Runden: Hose passte nicht, stand links, dann rechts über): Der Hosenbund ist nicht
    symmetrisch (er steht in allen Bildern links drei Pixel über den Pulli). Deshalb kommt der Bund (Zeilen 121–125)
    ungespiegelt aus 4, nur die Beine ab Zeile 126 gespiegelt, mit der Achse x' = 387 - x, die sie mittig unter den
    Saum legt."""
    b = bogen("max")
    c0, c4 = b.get("gehen_hinten", 0), b.get("gehen_hinten", 4)
    neu = c0.copy()
    neu[121:] = 0
    neu[121:126] = c4[121:126]
    gespiegelt = c4[126:, ::-1]
    verschub = 387 - (b.W - 1)
    for y in range(gespiegelt.shape[0]):
        for x in range(b.W):
            xs = x - verschub
            if 0 <= xs < b.W and gespiegelt[y, xs, 3]:
                neu[126 + y, x] = gespiegelt[y, xs]
    b.put("gehen_hinten", 0, neu)
    # Runde 5 (Sebastian: „die Hose steht immer noch über“): In allen acht Bildern war der Jeansbund 3 px links und
    # 1 px rechts breiter als der Pullisaum darüber. Der Bund wird je Bild auf die Breite der untersten Saumzeile
    # beschnitten, die neue Außenkante bekommt die Jeanskontur.
    kontur = np.array([38, 43, 68, 255], np.uint8)
    jeans = [(18, 78, 137), (10, 46, 82)]
    for i in range(b.anim("gehen_hinten")["bilder"]):
        c = b.get("gehen_hinten", i)
        rgb = c[..., :3]
        j = np.zeros(c.shape[:2], bool)
        for f in jeans:
            j |= (rgb == f).all(-1)
        j[:100] = False
        erste = int(np.nonzero(j.any(1))[0].min())
        xs = np.nonzero(c[erste - 1, :, 3] > 0)[0]
        links, rechts = int(xs.min()), int(xs.max())
        for y in range(erste, erste + 7):
            c[y, :links, 3] = 0
            c[y, :links, :3] = 0
            c[y, rechts + 1:] = 0
            for x in (links, rechts):
                if c[y, x, 3]:
                    c[y, x] = kontur
        b.put("gehen_hinten", i, c)


def nr_826():
    """Pixel gehen_vorn: Der Durchschwung der Vorderpfoten war von vorn kaum zu sehen. In 2 und 6 hebt sich die
    entlastete Vorderpfote drei Pixel höher (in 2 einen Pixel weiter unter die Brust)."""
    b = bogen("pixel")
    for i, (x0, x1, dx) in {2: (75, 87, 1), 6: (88, 99, 0)}.items():
        c = b.get("gehen_vorn", i)
        teil = c[90:, x0:x1].copy()
        c[90:, x0:x1] = 0
        for y, x in zip(*np.nonzero(teil[..., 3])):
            c[90 + y - 3, x0 + x + dx] = teil[y, x]
        b.put("gehen_vorn", i, c)


def nr_1288():
    """Käsemann walk: Der Umhang sprang jedes zweite Bild zwischen zwei Weiten (welle 0/2), der weiße Saum änderte
    seine Breite ruckweise. Jetzt schwingt die Kante gleichmäßig und einen Takt hinter den Schritten nach
    (welle 1, 2, 3, 2 je Halbschritt). Beine und Arme bleiben wie bei Max."""
    import sys
    sys.path.insert(0, str(R / "tools" / "grafik_w4"))
    import kaesemann as K
    m, k = bogen("max"), bogen("max_kaesemann")
    for i, welle in enumerate([1, 2, 3, 2, 1, 2, 3, 2]):
        c = m.get("walk", i)
        b = c.copy()
        K.umhang(b, welle)
        # Sebastian 13.12.: Maske besser an die Augen. Im Gehen liegt die Gesichtskante nur drei Pixel vor dem Auge,
        # die Maske saß dadurch hinter dem Auge; ihre Mitte rückt einen Pixel nach vorn, das Auge liegt im Glas.
        ay, ax = K.maske(c.copy(), c, None)
        K.maske(b, c, (ay, ax + 1))
        _maske_lose_teile_weg(K, b, c)
        k.put("walk", i, b)


def nr_838():
    """Pixel gezogen: Aus 550 ms Ducken lag der Kater im nächsten Takt lang gestreckt in der Luft. Neues Bild dazwischen
    (Gemini): Hinterpfoten und Schwanz noch am Boden, Kopf und Vorderkörper schon in Zugrichtung gestreckt."""
    b = bogen("pixel")
    (k,) = anhaengen(b, "gezogen", [auf_boden(quelle("838_gezogen_1b"), 102)])
    b.anim("gezogen")["folge"] = [1, 1, 1, 1, k, 2, 2, 2, 2]


def nr_868():
    """Pixel ohrfeige: Aus der Schlaghaltung in der Luft ging es direkt in den ruhigen Sitz. Neues Landebild (Gemini):
    Vorderkörper tief, die Schlagpfote neben der Standpfote."""
    b = bogen("pixel")
    (k,) = anhaengen(b, "ohrfeige", [auf_boden(quelle("868_ohrfeige_2b"), 102)])
    b.anim("ohrfeige")["folge"] = [0, 1, 2, 2, 2, 1, k, k, 3, 3, 3, 0]


def nr_870():
    """Pixel aufstehen: In 3 stand keine Pfote auf der Bodenlinie (2 px zu hoch), der Schwanz sprang von tief hinten
    steil nach oben. Bild 3 neu (Gemini): Hinterpfote trägt, Schwanz auf halber Höhe."""
    b = bogen("pixel")
    b.put("aufstehen", 3, auf_boden(quelle("870_aufstehen_3"), 102))


def nr_872():
    """Pixel kabel: In 2 hing nur ein Stecker unter dem Kinn, das lange Kabel aus 1 war weg. Bild 2 neu (Gemini):
    der Stecker bleibt an derselben Maulseite, das Kabel läuft über die Brust zum Boden nach links unten."""
    b = bogen("pixel")
    b.put("kabel", 2, auf_boden(quelle("872_kabel_2"), 102))


def nr_875():
    """Pixel haare: Die losen Büschel hingen beim Schütteln fest am Fell, danach lag plötzlich ein Haufen am Boden.
    In 2 bleibt ein Büschel hinter dem Rücken in der Luft, in 3 sinkt es tiefer Richtung Haufen (Stelle aus 4)."""
    b = bogen("pixel")
    vier = b.get("haare", 4)
    # Haufen in 4: kleine Fläche links am Boden, getrennt vom Kater
    lab, n = ndimage.label(vier[..., 3] > 0, structure=np.ones((3, 3), bool))
    groesse = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
    haufen = lab == (int(np.argsort(groesse)[-2]) + 1) if n > 1 else None
    hy, hx = (np.mean(np.nonzero(haufen), axis=1).astype(int) if haufen is not None else (98, 40))
    bueschel = np.array([[0, 1, 1, 0], [1, 2, 2, 1], [0, 1, 1, 1]])
    farben = {1: (38, 43, 68, 255), 2: (192, 203, 220, 255)}
    for i, (y, x) in ((2, (52, hx + 14)), (3, (74, hx + 6))):
        c = b.get("haare", i)
        for dy in range(3):
            for dx in range(4):
                v = bueschel[dy, dx]
                if v and c[y + dy, x + dx, 3] == 0:
                    c[y + dy, x + dx] = farben[v]
        b.put("haare", i, c)


def nr_1272():
    """Max/Käsemann fernbedienung_druecken: Die Fernbedienung war in der waagerechten Hand nur ein Strich. Jetzt ein
    durchgehender dunkler Gerätekörper (3 px hoch) vor den Fingern mit hellem Tastenpunkt; der Käsemann übernimmt es
    über kaesemann_nachziehen()."""
    b = bogen("max")
    c = b.get("fernbedienung_druecken", 1)
    x0, x1, y0, y1 = 250, 264, 69, 74
    c[y0:y1, x0:x1] = (24, 20, 37, 255)
    c[y0 + 1:y1 - 1, x0 + 1:x1 - 1] = (58, 68, 102, 255)
    c[y0 + 2, x1 - 5] = (192, 203, 220, 255)
    b.put("fernbedienung_druecken", 1, c)


def nr_856():
    """Max haende_ansehen: In 1 verdickte sich die dunkle Linie an Auge, Haaransatz und Kapuzensaum unvermittelt. Kopf
    und Kapuze aus 2 (feinere Zeichnung) jetzt auch in 1; Hände und Blickrichtung des Körpers bleiben."""
    b = bogen("max")
    eins, zwei = b.get("haende_ansehen", 1), b.get("haende_ansehen", 2)
    eins[:62] = zwei[:62]   # Kopf und Kapuze oberhalb der Hände sind in beiden Bildern gleich gestellt
    b.put("haende_ansehen", 1, eins)


PULLI = [(58, 68, 102), (38, 43, 68)]
HAAR = (115, 62, 57)
PULLI_HELL = (90, 105, 136)
HAUT = (232, 183, 150)
HAUT_WARM = (228, 166, 114)      # Hautton der Bilder aus vom_boden_aufstehen


def _farbmaske(c, farben):
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m |= (c[..., :3] == f).all(-1) & (c[..., 3] > 0)
    return m


def pulli_flecken(c, farben=((HAAR, 0.3, 60),), bis_unter_kapuze=45):
    """Haarbraune Reste auf Kapuze und Schultern (aus aufgesetzten Köpfen) bekommen die Pullifarbe ihrer Nachbarn.
    Ein Fleck zählt nur, wenn er im oberen Pullibereich liegt (bis 45 Zeilen unter der Kapuzenkante), ringsum
    überwiegend an Pulli grenzt, höchstens zu 30 % an den Hintergrund, mindestens 3 px von Haut entfernt ist (Brauen,
    Schläfen) und kein langer dünner Strich ist."""
    c = c.copy()
    pulli = _farbmaske(c, PULLI)
    if not pulli.any():
        return c, 0
    fuellung = _farbmaske(c, PULLI[:1])          # Pulli-Grundton; der dunkle Ton ist zugleich Umriss in den Haaren
    if not fuellung.any():
        return c, 0
    oben = int(np.nonzero(fuellung.any(1))[0].min())
    haut_nah = ndimage.binary_dilation(_farbmaske(c, [HAUT, HAUT_WARM]), np.ones((7, 7), bool))
    leer = c[..., 3] == 0
    fleck = np.zeros(pulli.shape, bool)
    region = ndimage.binary_fill_holes(ndimage.binary_closing(fuellung, np.ones((7, 7), bool)))
    for farbe, anteil, maxg in farben:
        fm = _farbmaske(c, [farbe])
        dicht = ndimage.uniform_filter(fm.astype(float), 5) > 0.5     # mitten im Haarschopf
        kand = fm & ~haut_nah & ~dicht
        lab, n = ndimage.label(kand, structure=np.ones((3, 3)))
        for i, sl in enumerate(ndimage.find_objects(lab), 1):
            if sl[0].start > oben + bis_unter_kapuze:
                continue
            comp = lab == i
            g = int(comp.sum())
            if g > maxg:
                continue
            h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            if max(h, w) >= 10 and g <= 2.5 * max(h, w):
                continue
            ring = ndimage.binary_dilation(comp, np.ones((3, 3), bool)) & ~comp
            r = int(ring.sum())
            rr = c[ring][:, :3].astype(int)
            if ((rr[:, 0] > 150) & (rr[:, 1] > 110) & (rr[:, 2] < 90)).any():   # Käsemann-Maskenband
                continue
            innen = (region & comp).sum() / g >= 0.5
            if r and (innen or (fuellung & ring).sum() / r >= anteil) and (leer & ring).sum() <= 0.3 * r:
                fleck |= comp
    if not fleck.any():
        return c, 0
    # Farbe: häufigste Pullifarbe in der Nachbarschaft, von außen nach innen auffüllen
    offen = fleck.copy()
    while offen.any():
        rand = offen & ndimage.binary_dilation(~offen & pulli, np.ones((3, 3), bool))
        if not rand.any():
            break
        for y, x in np.argwhere(rand):
            fenster = c[max(0, y - 2):y + 3, max(0, x - 2):x + 3]
            pm = _farbmaske(fenster, PULLI) & ~offen[max(0, y - 2):y + 3, max(0, x - 2):x + 3]
            werte = [tuple(v) for v in fenster[pm][:, :3]]
            c[y, x, :3] = max(set(werte), key=werte.count)
        offen &= ~rand
        pulli = _farbmaske(c, PULLI) & ~offen
    return c, int(fleck.sum())


# Ausnahmen: Haar in der Kapuze (liegend), Speerschaft, Kornsack, Fernbedienung/Handy/Löffel/Bohnen in der Hand,
# Brauen und Brillen dicht am Gesicht (am 13.12. Bild für Bild durchgesehen)
PULLI_OHNE = {"fallen", "katapult", "speer", "mit_kornsack", "fernbedienung_schuetteln", "erstarren", "handy",
              "bohne", "kochloeffel", "melken", ("vom_sofa_aufstehen", 7), ("heisser_sand", 2), ("talk_hand", 1)}

# Bilder mit hellgrauen Sprenkeln mitten im Pulli (Sebastian zu 841/842)
HELLE_SPRENKEL = {("kapsel_aussteigen", 0), ("kapsel_einsteigen", 1)}


def pulli_flecken_alle(fid):
    """Sebastian 13.12.: braune Flecken (860, 866, 840, 855) und helle Flecken (841, 842) auf dem Pulli, in allen
    Max- und Käsemann-Bildern bereinigt (nach kaesemann_nachziehen, damit nachgearbeitete Käsemann-Gesten bleiben)."""
    b = bogen(fid)
    gesamt = 0
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            if an in PULLI_OHNE or (an, i) in PULLI_OHNE:
                continue
            farben = ((HAAR, 0.3, 60),) + (((PULLI_HELL, 0.5, 8),) if (an, i) in HELLE_SPRENKEL else ())
            neu, n = pulli_flecken(b.get(an, i), farben, 45 if len(farben) == 1 else 200)
            if n:
                b.put(an, i, neu)
                gesamt += n
    return gesamt


def augen_angleichen():
    """Sebastian 13.12.: „die Augen innerhalb der Posen bei Max anschauen“. In rund 40 Bewegungen waren die Augen
    anders gezeichnet als im Stand (groß und blau, ohne Lichtpunkt, unter dem Haar). Gemini hat sie auf Kopfbögen im
    Stand-Stil neu gemalt (Lid, kleine dunkle Iris, ein weißer Lichtpunkt); je Bewegung wurde das beste Auge
    gewählt und mit dem Kopfversatz in alle ihre Bilder gestempelt, damit es nicht flackert. Ausdrucksbilder
    (Schreck, Grimasse, Speer vor dem Gesicht, Vorderansicht) bleiben. Quellen: quellen/stufe_c/augen/<bewegung>_<i>.png
    (nur die geänderten Pixel eines 60×50-Kopfausschnitts), Lage in lage.json."""
    b = bogen("max")
    lage = json.loads((QUELLEN / "augen" / "lage.json").read_text(encoding="utf-8"))
    for schluessel, (x0, y0) in lage.items():
        an, i = schluessel.split(":")
        c = b.get(an, int(i))
        ov = np.asarray(Image.open(QUELLEN / "augen" / f"{an}_{i}.png").convert("RGBA"))
        h, w = ov.shape[:2]
        feld = c[y0:y0 + h, x0:x0 + w]
        m = ov[..., 3] > 0
        feld[m] = ov[m]
        b.put(an, int(i), c)


PIXEL_AUGEN = [("springen", i) for i in range(7)] + [("kriechen", i) for i in range(3)] + [
    ("schieben", 1), ("hebel", 1), ("hoodie_ziehen", 1)] + [
    # Sebastian 13.12. zu 869: am Ende von minka_umgarnen war das Auge ein rosa-oranger Fleck; Suchfeld nur um Pixels
    # Kopf, damit Minkas Schleife und Halsband nicht als Auge gelten
    ("minka_umgarnen", i, (60, 76, 98, 114)) for i in (4, 5, 6, 7)]


def _orange(c):
    r, g, b = (c[..., j].astype(int) for j in range(3))
    return (c[..., 3] > 0) & (r > 180) & (g > 70) & (g < 210) & (b < 110) & (r - b > 120)


def pixel_augen():
    """Sebastian 13.12.: Augen in den Posen bei Pixel. In Sprung, Kriechen, Schieben, Hebel und Pulli-Ziehen war das
    Auge ein großer oranger Fleck statt des Stand-Auges (dunkles Lid über einem kurzen orangen Strich). Das Stand-Auge
    aus idle 0 (Zeilen 56–58, Spalten 102–106) wird auf die Mitte des alten Flecks gesetzt; alte Augenfarben im Umfeld
    werden zu Fell. Ausdrucksbilder (Schreck, kerzengerade, gezogen, fauchen) und Dreiviertelansichten bleiben."""
    b = bogen("pixel")
    vorlage = b.get("idle", 0)[56:59, 102:107].copy()
    oy, ox = np.argwhere(_orange(vorlage)).mean(0)
    fell = vorlage[0, 0].copy() if vorlage[0, 0, 0] > 150 else np.array([192, 203, 220, 255], np.uint8)
    th, tw = vorlage.shape[:2]
    for an, i, *feld in PIXEL_AUGEN:
        c = b.get(an, i)
        o = _orange(c)
        if feld:
            y0, y1, x0, x1 = feld[0]
            nur = np.zeros_like(o)
            nur[y0:y1, x0:x1] = True
            o &= nur
        lab, n = ndimage.label(o, np.ones((3, 3)))
        if n == 0:
            continue
        k = int(np.argmax(ndimage.sum(o, lab, range(1, n + 1)))) + 1
        m = lab == k
        cy, cx = np.argwhere(m).mean(0)
        y0, x0 = int(round(cy - oy)), int(round(cx - ox))
        rand = ndimage.binary_dilation(c[..., 3] == 0, np.ones((3, 3), bool))
        r, g, bl = (c[..., j].astype(int) for j in range(3))
        fremd = (ndimage.binary_dilation(m, np.ones((5, 5), bool)) & (c[..., 3] > 0) & ~rand
                 & (((r > 180) & (bl < 130)) | ((r > 240) & (g > 240) & (bl > 240)) | ((r < 60) & (g < 60) & (bl < 80))))
        nah = np.zeros_like(fremd)
        nah[max(0, y0 - 3):y0 + th + 3, max(0, x0 - 2):x0 + tw + 2] = True
        c[fremd & nah] = fell
        if feld:
            fy0, fy1, fx0, fx1 = feld[0]
            t = c[fy0:fy1, fx0:fx1]
            rr, gg, bb = (t[..., j].astype(int) for j in range(3))
            um = ndimage.binary_dilation(m, np.ones((7, 7), bool))[fy0:fy1, fx0:fx1]
            t[um & (t[..., 3] > 0) & (rr > 200) & (gg < 170) & (bb < 180) & (rr - gg > 60)] = fell
        for y in range(th):
            for x in range(tw):
                Y, X = y0 + y, x0 + x
                if 0 <= Y < b.H and 0 <= X < b.W and vorlage[y, x, 3] and c[Y, X, 3] and not rand[Y, X]:
                    c[Y, X] = vorlage[y, x]
        b.put(an, i, c)


KORREKTUREN = {int(n[3:]): f for n, f in dict(globals()).items() if n.startswith("nr_") and callable(f)}

# Augenlage (y, x vorn, x hinten) für neue Bilder in Dreiviertelansicht, in denen die Suche nur ein Auge findet
AUGE_FEST_C = {("erstarren", 1): (40, 214, 203), ("gezogen", 3): (54, 210), ("gezogen", 2): (91, 320, 310)}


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
        if name not in k.d["animationen"] or name == "walk":     # walk baut nr_1288 (Umhang schwingt nach)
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
            K.maske(b, c, AUGE_FEST_C.get((name, i), K.AUGE_FEST.get((name, i))))
            _maske_lose_teile_weg(K, b, c)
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


def _maske_lose_teile_weg(K, b, c):
    """Seit den neuen Augen liegt das Maskenband in einzelnen Bildern mit einem kurzen Stück hinter dem Haar frei
    (aufheben 2, hinknien_dose 2, hinknien_tasse 2). Maskenteile ohne Kontakt zu Haut oder Haar werden wieder zum
    Max-Bild (dieselbe Regel wie tools/kaesemann_pruefen.py)."""
    gelb = np.zeros(b.shape[:2], bool)
    for f in (K.GELB, K.GELB_D, K.GELB_K):
        gelb |= K.farbe(b, f)
    maske = gelb & (b[..., :3] != c[..., :3]).any(-1) & (c[..., 3] > 0)
    k = K.kopf_von_max(c)
    if not maske.any() or k is None:
        return
    nachbar = ndimage.binary_dilation(k[0] | K.haut(c))
    lab, n = ndimage.label(maske, structure=np.ones((3, 3)))
    for i in range(1, n + 1):
        teil = lab == i
        if not (nachbar & teil).any():
            b[teil] = c[teil]


def _zelle(im, b, n):
    return im[(n // b.sp) * b.H:(n // b.sp + 1) * b.H, (n % b.sp) * b.W:(n % b.sp + 1) * b.W]


def kaesemann_flugumhang():
    """Sebastian 13.12. (837): Im Flugbild von gezogen fehlte dem Käsemann der Umhang (der Umhang hängt sonst senkrecht
    hinter dem Rücken und findet bei waagerechtem Körper keinen Platz). Hier liegt er auf dem Rücken und weht vom Nacken
    nach hinten, mit zwei Falten und eingekerbtem Ende; Kopf und Haut bleiben frei."""
    import sys
    from PIL import ImageDraw
    sys.path.insert(0, str(R / "tools" / "grafik_w4"))
    import kaesemann as K
    b = bogen("max_kaesemann")
    c = b.get("gezogen", 2)
    umriss = [(100, 284), (102, 264), (105, 244), (104, 226), (101, 210), (106, 214), (108, 202), (114, 210),
              (119, 226), (124, 244), (123, 262), (115, 278), (106, 288)]
    maske = Image.new("L", (b.W, b.H), 0)
    ImageDraw.Draw(maske).polygon([(x, y) for y, x in umriss], fill=1)
    neu = np.asarray(maske).astype(bool)
    rgb = c[..., :3].astype(int)
    haut = (rgb[..., 0] > 200) & (rgb[..., 1] > 150) & (rgb[..., 2] > 100) & (rgb[..., 2] < 190)
    neu &= ~haut & ~(rgb == (115, 62, 57)).all(-1)
    c[neu] = (*K.WEISS, 255)
    for (y0, x0), (y1, x1) in (((104, 280), (106, 226)), ((112, 276), (116, 224))):
        n = max(abs(y1 - y0), abs(x1 - x0))
        for t in range(n + 1):
            y, x = round(y0 + (y1 - y0) * t / n), round(x0 + (x1 - x0) * t / n)
            if neu[y, x]:
                c[y, x, :3] = K.WEISS_S
    nm = np.pad(neu, 1)
    c[neu & ~(nm[:-2, 1:-1] & nm[2:, 1:-1] & nm[1:-1, :-2] & nm[1:-1, 2:]), :3] = K.KONTUR
    # Runde 4 (Sebastian: „fehlt noch die Halterung der Maske“): Von vorn läuft das Band von beiden Gläsern seitlich
    # über Schläfe und Haar bis an den Kopfumriss.
    def haar_oder_haut(p):
        return p[3] > 0 and ((tuple(p[:3]) == (115, 62, 57)) or (p[0] > 200 and p[1] > 150 and p[2] < 190))
    for start, schritt in ((306, -1), (324, 1)):
        x = start
        while 0 <= x < b.W and haar_oder_haut(c[90, x]):
            c[90, x, :3] = K.GELB_K
            x += schritt
    b.put("gezogen", 2, c)


if __name__ == "__main__":
    for nr in sorted(KORREKTUREN):
        KORREKTUREN[nr]()
    augen_angleichen()
    pixel_augen()
    kaesemann_nachziehen()
    kaesemann_flugumhang()
    print("Pulli-Flecken:", pulli_flecken_alle("max"), pulli_flecken_alle("max_kaesemann"))
    for b in _bogen.values():
        b.speichern()
    print("Korrekturen:", ", ".join(f"Nr {n}" for n in sorted(KORREKTUREN)), "| Bögen:", ", ".join(sorted(_bogen)))
