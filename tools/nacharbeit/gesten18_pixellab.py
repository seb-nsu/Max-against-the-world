"""Paket P18 (21.12.2026): Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 255–264, Weg C).

Wie gesten7–17_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: Smaugi schniefen; Sobek (Land) gähnen; Stabmacher mustern; Steinmetz staub_pusten, stirn_wischen;
Straßenmusiker stimmen; Super-Siegfried gähnen; Tiro tafel_glaetten, umsehen. Ausgelassen: Toadi keuchen
(Atemschleife mit kleinen Wechseln, springt nicht).

Rohbilder: quellen/stufe_c/pl18_<fid>_<anim>_<ab>.png (Streifen aus 9 Bildern: Pose A wie hochgeladen, dann
Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B). Smaugi ist breiter als 256 px (PixelLab-Grenze): hochgeladen
wurde der rechte 256-px-Ausschnitt, die Schwanzspitze links davon kommt im Streifen aus Pose A.
Aufruf: python3 tools/nacharbeit/gesten18_pixellab.py [fid ...]
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (anhaengen, krumen_weg)

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
BASIS = "f5429588"   # main vor P18: daraus kommen die alten Folgen
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("smaugi", "schniefen"): [(0, 1)],   # 0→2 ist nur Mund und Atemwölkchen, bleibt
    ("sobek_land", "gaehnen"): [(0, 1)],   # 1→2 spielt 0→1 rückwärts (Pose 2 ≈ Pose 0), 2→3 nur Kiefer, bleibt
    ("stabmacher", "mustern"): [(0, 1), (0, 2)],
    ("steinmetz", "staub_pusten"): [(0, 1)],
    ("steinmetz", "stirn_wischen"): [(0, 1)],
    ("strassenmusiker", "stimmen"): [(0, 1)],
    ("super_siegfried", "gaehnen"): [(0, 1)],
    ("tiro", "tafel_glaetten"): [(0, 1), (1, 2), (2, 0)],
    ("tiro", "umsehen"): [(0, 1)],
}
ZWISCHEN = {}   # höchstens so viele Zwischenbilder je Wechsel (sonst MAX_ZWISCHEN)
AUSLASSEN = {   # (fid, anim, von, nach): PixelLab-Bilder (1–8), die nicht genommen werden
    ("smaugi", "schniefen", 0, 1): {3, 4, 5},   # Tränen in Fremdfarbe
    ("stabmacher", "mustern", 0, 1): {1},   # Brille schwebt lose in der Hand
    ("steinmetz", "staub_pusten", 0, 1): {4, 5, 6, 7},   # Staubwolke, Krümel
}
UNTERKOERPER = {}
KOPF = {}
NUR_RUMPF = {("steinmetz", "staub_pusten", 0, 1), ("super_siegfried", "gaehnen", 0, 1)}   # lose Punkte weg
WEGLASSEN = {}   # (fid, anim): gezeichnete Posen, die aus der Folge fallen (Zeit geht an die nächste)
ERSATZ = {("sobek_land", "gaehnen", 1, 2): (0, 1)}   # Wechsel ohne eigenen Lauf, spielt den genannten rückwärts
NUR_BILDER = {}
FLECKEN = {}
UMKEHR = {}
STREIFEN = {}
HOSE = {}
KRUMEN = {}
KONTUR = {("steinmetz", "staub_pusten"), ("steinmetz", "stirn_wischen"), ("smaugi", "schniefen")}   # Außenkontur geschlossen (Sebastian 22.12.)
HAUT = {("stabmacher", "mustern"): ((228, 166, 114), (232, 183, 150))}   # Posen 1/2 hatten orangere Haut als Stand
# Pose 2 hatte einen größeren Kopf als Stand (Sebastian 22.12.: „Hautfarbe und Größe verändert sich“): Kopf aus Pose 0
# (Zeilen bis yb, ab Spalte xv) um (dx, dy) versetzt einsetzen; die Zwischenbilder dorthin bekommen ihn anteilig versetzt
KOPFTAUSCH = {("stabmacher", "mustern"): dict(pose=2, yb=44, xv=84, dx=2, dy=3)}
# Pose 1 (Griff an die Brille) war mit großer Brille mit orangem Rand gezeichnet (Koordinator 23.12. nach Sebastians
# Rückmeldung): Brillenfarben im Kasten weg (Haut), dann die Brille aus Pose 0 um (dx, dy) versetzt einsetzen
BRILLE = {("stabmacher", "mustern"): dict(pose=1, kasten=(113, 12, 132, 31), qkasten=(110, 9, 129, 30), dx=2, dy=1,
                                          weg=[(62, 39, 49), (254, 174, 52), (192, 203, 220), (139, 155, 180),
                                               (38, 43, 68), (58, 68, 102)])}
# Stabmacher (Sebastian 23.12.: „leichte blaue Hautstellen am Hals, an den Händen, an den Schuhspitzen“), im ganzen Bogen:
# Graublau am Hals (Bartschatten) wird Hautschatten, die blauen Schuhspitzen werden Schuhbraun; in den Zwischenbildern
# zur Brille hält er keine graue Brille mehr in der Hand (sie sitzt in Pose 1 auf der Nase)
FARBFIX = {"stabmacher": dict(haut=(232, 183, 150), schatten=(228, 166, 114), grau=[(139, 155, 180), (192, 203, 220)],
                              blau=(58, 68, 102), blau_dunkel=(38, 43, 68), schuh=(62, 39, 49), kontur=(24, 20, 37))}
HAND_OHNE_BRILLE = {("stabmacher", "mustern", 0, 1): 128}   # ab dieser Spalte
HAND_OHNE_BRILLE_POSE = {("stabmacher", "mustern", 1): 133}   # Bügel zwischen den Fingern in Pose 1
MINDEST = {}   # (fid, anim): Mindestabstand eines Zwischenbilds zu beiden Posen (Anteil am Posenabstand, sonst 0,12)


def basis_anim(fid, an):
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    return d["animationen"][an]


def alte_folge(fid, an):
    """Folge vor P18 als (Pose, Schritte), aus BASIS gelesen, damit das Skript wiederholbar bleibt."""
    lauf = []
    b = basis_anim(fid, an)
    for p in b.get("folge", list(range(b["bilder"]))):   # ohne „folge“ spielt die Geste die Bilder der Reihe nach
        if lauf and lauf[-1][0] == p:
            lauf[-1][1] += 1
        else:
            lauf.append([p, 1])
    weg = WEGLASSEN.get((fid, an), set())
    aus, rest = [], 0
    for p, n in lauf:
        if p in weg:
            rest += n
        elif aus and aus[-1][0] == p:
            aus[-1][1] += n + rest
            rest = 0
        else:
            aus.append([p, n + rest])
            rest = 0
    return [tuple(x) for x in aus]


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


FARBMASS = set()   # (fid, anim): Bewegung liegt innerhalb des Umrisses, darum zählt hier auch die Farbe
_farbe = False   # wird in bauen() je Geste gesetzt


def umriss_abstand(x, y):
    """Pixel, die nur in einem der beiden Bilder deckend sind; PixelLab zeichnet die Fläche jedes Bild leicht anders,
    der Umriss zeigt die echte Bewegung. Bei FARBMASS zählen auch deutlich andersfarbige Pixel (Summe > 120)."""
    m = (x[..., 3] > 0) != (y[..., 3] > 0)
    if _farbe:
        beide = (x[..., 3] > 0) & (y[..., 3] > 0)
        m |= beide & (np.abs(x[..., :3].astype(int) - y[..., :3].astype(int)).sum(-1) > 120)
    return int(m.sum())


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


def hose_flecken_weg(c, a, e, y0, y1, vorbild):
    """Flecken auf der Hose: In den Zeilen y0–y1 sind die zwei häufigsten Farben beider Posen der Hosenstoff. Alles
    andere außer der Kontur ist Falte oder Fleck; Falten sind 1–2 px schmal, Flecken flächig. Was eine Öffnung mit
    3×3 übersteht (samt Rand), bekommt die Farbe der näheren Pose an derselben Stelle, wenn dort Stoff ist (sonst
    wird die Hose fleckig hell-dunkel), sonst die des nächsten Stoffpixels."""
    beide = np.concatenate([p[y0:y1][p[y0:y1, :, 3] > 0][:, :3] for p in (a, e)])
    farben, zahl = np.unique(beide, axis=0, return_counts=True)
    stoff = farben[np.argsort(zahl)[-2:]]
    kontur = farben[np.argmin(farben.sum(1))]
    t = c[y0:y1]
    deck = t[..., 3] > 0
    ist_stoff = np.zeros(deck.shape, bool)
    for f in stoff:
        ist_stoff |= np.all(t[..., :3] == f, axis=-1)
    m = deck & ~ist_stoff & ~np.all(t[..., :3] == kontur, axis=-1)
    fleck = ndimage.binary_dilation(ndimage.binary_opening(m, np.ones((3, 3), bool)), mask=m, iterations=3)
    if not fleck.any():
        return c
    n = c.copy()
    gut = np.zeros(c.shape[:2], bool)
    gut[y0:y1] = deck & ist_stoff
    _, (iy, ix) = ndimage.distance_transform_edt(~gut, return_indices=True)
    voll = np.zeros(c.shape[:2], bool)
    voll[y0:y1] = fleck
    n[voll] = c[iy[voll], ix[voll]]
    vs = np.zeros(c.shape[:2], bool)
    for f in stoff:
        vs |= (vorbild[..., 3] > 0) & np.all(vorbild[..., :3] == f, axis=-1)
    aus_pose = voll & vs
    n[aus_pose] = vorbild[aus_pose]
    # Direkt unter dem Jackensaum (8 Zeilen über y0) liegt der Saum je Bild anders hoch; dort nur Flecken tilgen,
    # wo die nähere Pose an derselben Stelle Stoff hat
    o0 = max(0, y0 - 8)
    t = n[o0:y0]
    m = (t[..., 3] > 0) & vs[o0:y0] & ~np.all(t[..., :3] == kontur, axis=-1)
    for f in stoff:
        m &= ~np.all(t[..., :3] == f, axis=-1)
    oben = np.zeros(c.shape[:2], bool)
    oben[o0:y0] = ndimage.binary_dilation(ndimage.binary_opening(m, np.ones((2, 3), bool)), mask=m, iterations=2)
    n[oben] = vorbild[oben]
    return n


def ecke(c):
    ys, xs = np.nonzero(c[..., 3] > 0)
    return xs.min(), ys.max()


def verschoben(c, dx, dy, W, H):
    n = np.zeros((H, W, 4), c.dtype)
    h, w = c.shape[:2]
    sx0, sy0 = max(0, -dx), max(0, -dy)
    tx0, ty0 = max(0, dx), max(0, dy)
    bw, bh = min(w - sx0, W - tx0), min(h - sy0, H - ty0)
    n[ty0:ty0 + bh, tx0:tx0 + bw] = c[sy0:sy0 + bh, sx0:sx0 + bw]
    return n


def loecher_fuellen(c, vorbild, beide):
    """PixelLab lässt in Hosen und Ärmeln manchmal durchsichtige Stellen und schmale Schlitze (Kalle: helle Flecken
    am Bein). Eingeschlossene Löcher und schmale Schlitze (bis etwa 6 px) füllen, aber nur dort, wo beide Posen
    deckend sind (sonst schlösse es die Lücke zwischen Arm, Hand und Gesicht), mit der Farbe der näheren Pose an derselben Stelle,
    sonst mit der des nächsten deckenden Nachbarn."""
    voll = c[..., 3] > 0
    zu = ndimage.binary_closing(np.pad(voll, 4), iterations=3)[4:-4, 4:-4]
    loch = (ndimage.binary_fill_holes(voll) | zu) & ~voll & beide
    if not loch.any():
        return c
    n = c.copy()
    _, (iy, ix) = ndimage.distance_transform_edt(~voll, return_indices=True)
    n[loch] = c[iy[loch], ix[loch]]
    aus_pose = loch & (vorbild[..., 3] > 0)
    n[aus_pose] = vorbild[aus_pose]
    return n


def zwischenbilder(fid, an, v, z, anfang, ende):
    """Rohstreifen: Bild 0 = Pose A wie hochgeladen, dann PixelLab-Bild 1 bis 8 (das letzte ≈ Pose B).
    Bild 0 legt die Lage fest; ist die Zelle inzwischen breiter oder die Figur verschoben (andere PRs),
    wandern die Zwischenbilder mit."""
    quelle, rueck = (an, f"{v}{z}"), False
    if (fid, an, v, z) in UMKEHR:
        quelle, rueck = UMKEHR[(fid, an, v, z)], True
    s = np.asarray(Image.open(QUELLEN / f"pl18_{fid}_{quelle[0]}_{quelle[1]}.png").convert("RGBA"))
    n = STREIFEN.get((fid, an, v, z), 9)
    w = s.shape[1] // n
    rb = [s[:, i * w:(i + 1) * w].copy() for i in range(n)]
    weg = AUSLASSEN.get((fid, an, v, z), set())
    (x0, y0), (x1, y1) = ecke(rb[0]), ecke(ende if rueck else anfang)   # rückwärts: Bild 0 ist Pose B
    H, W = anfang.shape[:2]
    kz, kb = KOPF.get((fid, an, v, z), (0, set()))
    roh = []
    for i, c in enumerate(rb[1:-1], 1):
        if i in weg:
            continue
        c = verschoben(c, x1 - x0, y1 - y0, W, H)
        if i in kb:
            xs = np.nonzero((ende[:kz - 14, :, 3] > 0).any(0))[0]   # Kopfbreite über dem Kinn, ohne Schultern
            c[:kz, xs.min():xs.max() + 1] = ende[:kz, xs.min():xs.max() + 1]
        roh.append(c)
    if rueck:
        roh = roh[::-1]
    roh = roh[:NUR_BILDER.get((fid, an, v, z), len(roh))]
    a, e = anfang, ende
    pal = palette_von(a, e)
    beide = (a[..., 3] > 0) & (e[..., 3] > 0)
    weit = umriss_abstand(a, e)
    aus = []
    for c in roh:
        c = auf_palette(c, pal)
        if (fid, an, v, z) in NUR_RUMPF:   # vor dem Löcherfüllen, sonst wachsen lose Striche an den Kopf
            lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
            if n > 1:
                c[lab != 1 + int(np.argmax(ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))))] = 0
        # Boden zwischen den Unterkanten beider Posen nach Fortschritt (Opa steht in mehl_lachen gezeichnet 6 px
        # höher als im Stand; sonst spränge er im letzten Schritt)
        da, de = umriss_abstand(c, a), umriss_abstand(c, e)
        c = auf_boden(c, int(round(unterste(a) + (unterste(e) - unterste(a)) * da / max(1, da + de))))
        c = loecher_fuellen(c, a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e, beide)
        if (fid, an) in HOSE:
            c = hose_flecken_weg(c, a, e, *HOSE[(fid, an)],
                                 vorbild=a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e)
        if (fid, an, v, z) in FLECKEN:
            c = fleck_weg(c, *FLECKEN[(fid, an, v, z)])
        c = sc.krumen_weg(c, KRUMEN.get((fid, an, v, z), 4))
        if (fid, an) in UNTERKOERPER:
            y = UNTERKOERPER[(fid, an)]
            c[y:] = (a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e)[y:]
        if min(umriss_abstand(c, a), umriss_abstand(c, e)) >= MINDEST.get((fid, an), 0.12) * weit:
            aus.append(c)
    zahl = ZWISCHEN.get((fid, an), MAX_ZWISCHEN)
    if len(aus) > zahl:
        # Nach Fortschritt der Bewegung auswählen, nicht nach Bildnummer: PixelLab macht die Bewegung oft in zwei,
        # drei Bildern und zeichnet danach fast die Endpose; gleichmäßig nach Nummer verlöre das Mittelbild.
        t = [umriss_abstand(c, a) / max(1, umriss_abstand(c, a) + umriss_abstand(c, e)) for c in aus]
        wahl = []
        for ziel in np.linspace(0, 1, zahl + 2)[1:-1]:
            frei = [i for i in range(len(aus)) if i not in wahl]
            wahl.append(min(frei, key=lambda i: abs(t[i] - ziel)))
        aus = [aus[i] for i in sorted(wahl)]
    return aus


def kontur_schliessen(c, farbe):
    """Jeder deckende Pixel, der (auch schräg) an Durchsichtiges grenzt, bekommt die Konturfarbe. PixelLab und die
    gezeichneten Posen lassen die Außenlinie an Haut und Schurz stellenweise offen; Sebastian 22.12.: Steinmetz
    „ein ganz klein wenig deutlichere Konturen“."""
    m = c[..., 3] > 0
    rand = m & ~ndimage.binary_erosion(m, np.ones((3, 3), bool))
    n = c.copy()
    n[rand, :3] = farbe
    n[rand, 3] = 255
    return n


def dunkelste(c):
    px = c[c[..., 3] > 0][:, :3].astype(int)
    return px[px.sum(1).argmin()]


def kopf_tauschen(c, quelle, yb, xv, dx, dy):
    n = c.copy()
    n[:yb + dy, xv:] = 0
    blk = np.zeros_like(n)
    blk[dy:yb + dy, xv + dx:] = quelle[:yb, xv:quelle.shape[1] - dx]
    m = blk[..., 3] > 0
    n[m] = blk[m]
    return n


def brille_einsetzen(c, quelle, haut, kasten, weg, dx, dy, **_):
    n = c.copy()
    x0, y0, x1, y1 = kasten
    t = n[y0:y1, x0:x1]
    m = t[..., 3] > 0
    w = np.zeros(m.shape, bool)
    for f in weg:
        w |= m & np.all(t[..., :3] == f, axis=-1)
    t[w, :3] = haut
    for _runde in range(2):   # einzelne Randpixel der alten Brille, die jetzt in der Haut stehen
        hm = (t[..., 3] > 0) & np.all(t[..., :3] == haut, axis=-1)
        nb = ndimage.convolve(hm.astype(int), np.ones((3, 3), int), mode="constant") - hm
        t[(t[..., 3] > 0) & ~hm & (nb >= 5), :3] = haut
    q0x, q0y, q1x, q1y = _["qkasten"]
    q = quelle[q0y:q1y, q0x:q1x]
    nicht_haut = (q[..., 3] > 0) & ~np.all(q[..., :3] == haut, axis=-1)
    ys, xs = np.nonzero(nicht_haut)
    n[ys + q0y + dy, xs + q0x + dx] = q[ys, xs]
    return n


def _ist(c, f):
    return (c[..., 3] > 0) & np.all(c[..., :3] == f, axis=-1)


def hals_hautfarben(c, ff, bis_zeile=60, schwelle=9):
    """Graublaue Pixel mit viel Haut ringsum (mind. 9 im 5×5-Feld) über Zeile 60 werden Hautschatten; das Haar am
    Hinterkopf hat nur auf einer Seite Haut und bleibt."""
    n = c.copy()
    for _ in range(3):
        haut = _ist(n, ff["haut"]) | _ist(n, ff["schatten"])
        k = ndimage.convolve(haut.astype(int), np.ones((5, 5), int), mode="constant")
        grau = np.zeros(haut.shape, bool)
        for f in ff["grau"]:
            grau |= _ist(n, f)
        m = grau & (k >= schwelle)
        m[bis_zeile:] = False
        n[m, :3] = ff["schatten"]
    return n


def schuhspitzen(c, ff, hoehe=16):
    """Blaue Flächen, die ganz in den untersten 16 Zeilen liegen (also nicht zur Hose gehören), werden Schuh: hell zu
    Schuhbraun, dunkel zu Kontur; die Bodenzeile bleibt."""
    n = c.copy()
    m = n[..., 3] > 0
    if not m.any():
        return n
    boden = np.nonzero(m.any(1))[0][-1]
    blau = _ist(n, ff["blau"]) | _ist(n, ff["blau_dunkel"])
    lab, k = ndimage.label(blau)
    for i in range(1, k + 1):
        sel = lab == i
        if np.nonzero(sel)[0].min() > boden - hoehe:
            sel[boden] = False
            hell, dunkel = sel & _ist(n, ff["blau"]), sel & _ist(n, ff["blau_dunkel"])
            n[hell, :3] = ff["schuh"]
            n[dunkel, :3] = ff["kontur"]
    return n


def hand_ohne_brille(c, ff, x_ab):
    """Graues rechts von x_ab und über dem Ärmel weg, dann lose dunkle Reste und abgetrennte Krümel (< 20 px)."""
    n = c.copy()
    weiss = _ist(n, (255, 255, 255))
    weiss[:, :x_ab] = False
    oben = np.nonzero(weiss.any(1))[0].min() if weiss.any() else n.shape[0]
    grau = np.zeros(n.shape[:2], bool)
    for f in ff["grau"]:
        grau |= _ist(n, f)
    grau[:, :x_ab] = False
    grau[oben:] = False
    n[grau] = 0
    for _ in range(2):
        hell = _ist(n, ff["haut"]) | _ist(n, ff["schatten"]) | _ist(n, (255, 255, 255))
        nb = ndimage.binary_dilation(hell, structure=np.ones((3, 3), bool))
        dunkel = (n[..., 3] > 0) & ~hell
        dunkel[:, :x_ab] = False
        dunkel[oben:] = False
        n[dunkel & ~nb] = 0
    lab, k = ndimage.label(n[..., 3] > 0, structure=np.ones((3, 3), bool))
    for i, s in enumerate(ndimage.sum(np.ones(lab.shape), lab, range(1, k + 1)), 1):
        if s < 20:
            n[lab == i] = 0
    return n


def bogen_farbfix(b, ff, ausser):
    """hals_hautfarben und schuhspitzen auf jede Zelle des Bogens außer den Zwischenbildern der Gesten (ausser)."""
    zellen = set()
    for name, v in b.d["animationen"].items():
        if name not in FREMD.get(b.fid, ()):
            zellen.update(range(v["von"], v["von"] + v["bilder"]))
    for k in sorted(zellen - ausser):
        x, y = (k % b.sp) * b.W, (k // b.sp) * b.H
        b.im[y:y + b.H, x:x + b.W] = schuhspitzen(hals_hautfarben(b.im[y:y + b.H, x:x + b.W], ff), ff)


# Meißel des Steinmetz in Metallgrau statt Hautbraun, in allen Bildern aller Animationen, damit die Farbe zwischen den
# Bewegungen nicht springt (Sebastian 23.12.). Kästen von Hand je Bild bestimmt; nur Hauttöne darin werden grau,
# Kontur bleibt. Der Hammer bleibt holzbraun. Wiederholbar: graue Pixel stehen nicht in der Farbtabelle.
MEISSEL_GRAU = {(184, 111, 80): (150, 158, 172), (194, 133, 105): (196, 202, 212), (115, 62, 57): (96, 102, 118),
                (234, 212, 170): (226, 230, 236)}
_M_STAND = ((100, 73, 108, 82), (96, 98, 106, 110))   # Kopf über der Faust, Klinge darunter
_M_STAND1 = tuple((x0, y0 + 1, x1, y1 + 1) for x0, y0, x1, y1 in _M_STAND)
_M_POSE0 = ((101, 73, 108, 82), (96, 98, 106, 110))
_M_HUEFTE = ((10, 128, 32, 137),)
MEISSEL = {"steinmetz": {
    ("idle", 0): _M_STAND, ("idle", 1): _M_STAND1, ("idle", 2): _M_STAND1, ("idle", 3): _M_STAND,
    ("talk_alt", 0): _M_STAND, ("talk_alt", 1): _M_STAND, ("talk_alt", 2): _M_STAND, ("talk_alt", 3): _M_STAND,
    ("talk", 0): _M_STAND, ("talk", 1): _M_STAND, ("talk", 2): _M_STAND,
    ("talk", 3): _M_STAND1, ("talk", 4): _M_STAND1, ("talk", 5): _M_STAND1,
    ("ruhe_gemalt", 0): _M_STAND, ("ruhe_gemalt", 1): _M_STAND1, ("ruhe_gemalt", 2): _M_STAND1,
    ("ruhe_gemalt", 3): _M_STAND,
    ("meisseln", 0): ((126, 58, 135, 68), (127, 85, 136, 99)), ("meisseln", 1): ((133, 62, 143, 76), (131, 91, 141, 105)),
    ("staub_pusten", 0): _M_POSE0, ("staub_pusten", 1): ((97, 46, 107, 59), (112, 72, 119, 84)),
    ("staub_pusten", 2): ((105, 59, 114, 67),), ("staub_pusten", 3): ((103, 50, 113, 59), (112, 78, 119, 88)),
    ("stirn_wischen", 0): _M_POSE0, ("stirn_wischen", 1): _M_HUEFTE, ("stirn_wischen", 4): ((10, 128, 40, 137),),
    ("stirn_wischen", 5): _M_HUEFTE,
}}   # reden_pose: Meißel nicht zu sehen (Faust am Hammer), stirn_wischen 2/3: verdeckt bzw. nur Kontur


def meissel_grau(b, fid):
    if fid not in MEISSEL:
        return
    ox, oy = versatz(b, fid)
    tab = {k: tuple((x0 + ox, y0 + oy, x1 + ox, y1 + oy) for x0, y0, x1, y1 in v) for k, v in MEISSEL[fid].items()}
    if b.d["animationen"].get("meisseln", {}).get("bilder") == len(MEISSEL_P25):
        tab = {k: v for k, v in tab.items() if k[0] != "meisseln"}
        tab.update({("meisseln", i): v for i, v in MEISSEL_P25.items()})
    for (an, i), kaesten in tab.items():
        a = b.d["animationen"].get(an)
        if not a or i >= a["bilder"]:
            continue
        c = b.get(an, i).copy()
        for x0, y0, x1, y1 in kaesten:
            r = c[y0:y1, x0:x1]
            for alt, neu in MEISSEL_GRAU.items():
                r[(r[..., 3] > 0) & np.all(r[..., :3] == alt, axis=-1), :3] = neu
        b.put(an, i, c)


# Fable-Review 23.12. (R6-PR-207): Kopf in einzelnen Bildern in anderem Strich.
# Steinmetz staub_pusten: Pose 1 war frontal mit rundem Gesicht ohne Grinsen gezeichnet; Kopf aus dem Stand (Zeilen bis
# yb, Spalten x0..x1, nur die Fläche, die am Gesicht hängt, ohne Hammer) einsetzen, in Pose 1 um (dx, dy) versetzt, in den
# Zwischenbildern anteilig. Rechts ab xc wird der alte Kopf vorher gelöscht; unter yschutz ab xschutz bleibt das Bild
# (Meißel vor dem Gesicht).
KOPF_AUS_STAND = {("steinmetz", "staub_pusten"): dict(pose=1, yb=51, x0=40, x1=100, dx=7, dy=4, xc=80,
                                                      xschutz=96, yschutz=45, saat=(75, 20))}
# Tiro umsehen: Pose 1 (Blick zurück) hatte verzogene Augen am Rand; Kopf aus dem Stand gespiegelt (er schaut nach
# links), um dx versetzt auf den Hals. Rote Sprenkel im Gesicht der Zwischenbilder werden Hautschatten.
PUSTEMUND = {("steinmetz", "staub_pusten"): dict(kasten=(72, 30, 82, 40), haut=(184, 111, 80), kontur=(24, 20, 37),
                                                 schatten=(115, 62, 57))}
# Animationsprüfung 24.12.: Fassungen aus anderen PRs, die dieses Skript nicht verändern darf (Sebastian: Empfehlung
# des Berichts): Stabmacher-Gang aus PR 153. (Steinmetz meisseln aus PR 167 bekommt nur den grauen Meißel.)
FREMD = {"stabmacher": {"walk"}}
# Stabmacher mustern (Fund 24.12.): Löcher im Augenglas (Bild 3 bis 5), loses Fingerstück (Bild 5), Punkt neben dem
# Haar, Strich quer durch den Spalt unter dem Kinn in den beiden Bildern vor Pose 2 (aus Pose 2 übernehmen)
LOECHER = {("stabmacher", "mustern"): dict(max_px=40, bis_zeile=35, kruemel=25)}
KINN = {("stabmacher", "mustern", 0, 2): dict(letzte=2, kasten=(111, 44, 125, 49))}
# Smaugi schniefen (Fund 24.12.): die gezeichneten Posen 1 und 2 haben innen dunkelblaue statt dunkelrote Linien und
# cremefarbene statt weiße Tupfen im Kopftuch; Pose 1 dazu Flügel ohne Schatten (aus Pose 0, eine Zeile tiefer) und Horn
# ohne Braun (Fläche ab Saatpunkt füllen). Zwischenbilder: Außenkontur durchgehend (KONTUR)
POSEN_FARBE = {("smaugi", "schniefen"): dict(
    linie_alt=(38, 43, 68), linie=(62, 39, 49), tupfen=[(234, 212, 170), (226, 141, 144)], weiss=(255, 255, 255),
    rosa=(232, 183, 150),
    posen={1: dict(tuchkasten=(125, 0, 205, 52), fluegel=((40, 62, 118, 122), 0, 1), horn=((139, 8, 162, 34), (143, 16),
                                                                                       (210, 98, 104), (175, 98, 80))),
           2: dict(tuchkasten=(120, 0, 205, 40))})}
KOPF_GESPIEGELT = {("tiro", "umsehen"): dict(pose=1, yb=39, dx=6, dy=0)}
SPRENKEL = {("tiro", "umsehen"): dict(bis=42, rot=(162, 38, 51), haut=(194, 133, 105))}
# Tiro tafel_glaetten (Fund 24.12.): einzelne rote Punkte in den Zwischenbildern; Rot hat der Stand nur am Gürtel
# (Zeilen 116 bis 125), sonst wird jeder rote Punkt zur häufigsten Farbe seiner Nachbarn
SPRENKEL_NACHBAR = {("tiro", "tafel_glaetten"): dict(rot=(162, 38, 51), ausser_zeilen=(116, 126))}
# Meißeln aus PR 167 (P25, 17 Bilder, Zelle 168 x 222): Meißel per Bildvergleich mit Bild 0 verfolgt (Klinge), Kästen
# in Zellkoordinaten dieses Bogens; gilt nur, wenn meisseln 17 Bilder hat
MEISSEL_P25 = {
    0: ((136, 72, 145, 82), (137, 99, 146, 113)),
    1: ((137, 72, 146, 82), (138, 99, 147, 113)),
    2: ((137, 67, 146, 77), (138, 94, 147, 108)),
    3: ((139, 68, 148, 78), (140, 95, 149, 109)),
    4: ((141, 70, 150, 80), (142, 97, 151, 111)),
    5: ((147, 79, 156, 89), (148, 106, 157, 120)),
    6: ((151, 88, 160, 98), (152, 115, 161, 129)),
    7: ((151, 88, 160, 98), (152, 115, 161, 129)),
    8: ((151, 87, 160, 97), (152, 114, 161, 128)),
    9: ((151, 88, 160, 98), (152, 115, 161, 129)),
    10: ((150, 86, 159, 96), (151, 113, 160, 127)),
    11: ((149, 85, 158, 95), (150, 112, 159, 126)),
    12: ((146, 81, 155, 91), (147, 108, 156, 122)),
    13: ((145, 81, 154, 91), (146, 108, 155, 122)),
    14: ((141, 76, 150, 86), (142, 103, 151, 117)),
    15: ((140, 76, 149, 86), (141, 103, 150, 117)),
    16: ((138, 73, 147, 83), (139, 100, 148, 114)),
}


# Staub und Rauch (Sebastian 24.12. „ja machen“, ohne PixelLab gelöst): Smaugis Niesrauch löst sich in vier Bildern
# auf statt 0,8 s stillzustehen; beim Steinmetz fliegt beim Pusten Steinstaub von der Meißelspitze weg. Die Effektbilder
# sind die gehaltene Pose mit verändertem Rauch/Staub; in der Folge ersetzen sie einen Teil der Haltezeit.
EFFEKTE = {
    ("smaugi", "schniefen"): dict(art="aufloesen", pose=2, kasten=(225, 75, 262, 98), bilder=5, dx=3, dy=-1,
                                  hell=(234, 212, 170), ab=1),
    ("steinmetz", "staub_pusten"): dict(art="staub", pose=1, start=(102, 48), richtung=(1.0, -0.35), bilder=4,
                                        farben=[(234, 212, 170), (194, 133, 105), (226, 230, 236)], ab=2),
}


def effekt_bilder(c, art, bilder, oy=0, ox=0, **kw):
    """Effektbilder zur gehaltenen Pose c (wiederholbar: fester Zufall)."""
    rng = np.random.default_rng(18)
    aus = []
    if art == "aufloesen":
        x0, y0, x1, y1 = kw["kasten"]
        x0, x1, y0, y1 = x0 + ox, x1 + ox, y0 + oy, y1 + oy
        wolke = c[y0:y1, x0:x1].copy()
        m = wolke[..., 3] > 0
        ohne = c.copy()
        ohne[y0:y1, x0:x1] = 0
        grob = rng.random(((m.shape[0] + 2) // 3, (m.shape[1] + 2) // 3))
        zufall = np.kron(grob, np.ones((3, 3)))[:m.shape[0], :m.shape[1]]   # Löcher in Klumpen, nicht Pixelrauschen
        kern = ndimage.binary_erosion(m)
        for k in range(1, bilder + 1):
            n = ohne.copy()
            if k == 1:
                bleibt = m
            else:
                bleibt = ndimage.binary_dilation(kern, iterations=1) & m & (zufall > (k - 1) / bilder)
                lab, j = ndimage.label(bleibt)
                for q in range(1, j + 1):   # einzelne Punkte fallen weg
                    if (lab == q).sum() < 3:
                        bleibt[lab == q] = False
            w = wolke.copy()
            if k > 1:   # Rand löst sich auf: dunkle Kontur wird hell
                w[bleibt & (w[..., :3].astype(int).sum(-1) < 300), :3] = kw["hell"]
            ys, xs = np.nonzero(bleibt)
            ty, tx = ys + y0 + kw["dy"] * k, xs + x0 + kw["dx"] * k
            ok = (tx >= 0) & (tx < c.shape[1]) & (ty >= 0) & (ty < c.shape[0])
            ok &= n[ty.clip(0, c.shape[0] - 1), tx.clip(0, c.shape[1] - 1), 3] == 0
            n[ty[ok], tx[ok]] = w[ys[ok], xs[ok]]
            aus.append(n)
        return aus
    sx, sy = kw["start"][0] + ox, kw["start"][1] + oy
    vx, vy = kw["richtung"]
    teile = [(rng.uniform(1.2, 3.4), rng.uniform(-1.6, 1.6), rng.integers(len(kw["farben"])), rng.random())
             for _ in range(40)]
    for k in range(1, bilder + 1):
        n = c.copy()
        for tempo, quer, f, leben in teile:
            if leben < (k - 1) / bilder:
                continue
            x = int(round(sx + vx * tempo * k * 2 - vy * quer * k))
            y = int(round(sy + vy * tempo * k * 2 + vx * quer * k))
            for xx in ((x, x + 1) if leben > 0.6 else (x,)):   # größere Körner
                if 0 <= xx < c.shape[1] and 0 <= y < c.shape[0] and n[y, xx, 3] == 0:
                    n[y, xx] = (*kw["farben"][f], 255)
        aus.append(n)
    return aus


def versatz(b, fid):
    """Lage der Figur gegenüber BASIS (andere PRs vergrößern Zellen, z. B. PR 167 Steinmetz um 10/14 px)."""
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    if list(d["bild"]) == [b.W, b.H]:
        return 0, 0
    im = np.asarray(Image.open(__import__("io").BytesIO(subprocess.run(
        ["git", "-C", str(R), "show", f"{BASIS}:game/grafik/figuren/{fid}.png"], capture_output=True,
        check=True).stdout)).convert("RGBA"))
    w, h = d["bild"]
    a = d["animationen"]["idle"]["von"]
    sp = d.get("spalten", im.shape[1] // w)
    alt = im[(a // sp) * h:(a // sp + 1) * h, (a % sp) * w:(a % sp + 1) * w, 3] > 0
    neu = b.get("idle", 0)[..., 3] > 0
    best = None
    for oy in range(0, b.H - h + 1):
        for ox in range(0, b.W - w + 1):
            f = int((neu[oy:oy + h, ox:ox + w] != alt).sum())
            if best is None or f < best[0]:
                best = (f, ox, oy)
    return best[1], best[2]


def pustemund(stand, kasten, haut, kontur, schatten, ox=0, oy=0):
    """Grinsen im Stand-Kopf durch gespitzte Lippen ersetzen (Fund 24.12.: er grinst beim Pusten). Punkte in
    Zellkoordinaten vor P18, um (ox, oy) versetzt."""
    s = stand.copy()
    x0, y0, x1, y1 = kasten
    r = s[y0 + oy:y1 + oy, x0 + ox:x1 + ox]
    r[r[..., 3] > 0, :3] = haut
    for farbe, punkte in ((kontur, [(82, 34), (83, 34), (84, 35), (84, 36), (82, 37), (83, 37), (81, 33), (81, 35),
                                    (81, 36)]),
                          (haut, [(82, 35), (83, 35), (82, 36), (83, 36)]), (schatten, [(78, 37), (79, 38)])):
        for x, y in punkte:
            s[y + oy, x + ox] = (*farbe, 255)
    return s


def kopf_aus_stand(c, stand, yb, x0, x1, dx, dy, xc, xschutz, yschutz, saat, **_):
    m = np.zeros(stand.shape[:2], bool)
    m[:yb, x0:x1] = stand[:yb, x0:x1, 3] > 0
    lab, _n = ndimage.label(m, np.ones((3, 3), int))
    m = lab == lab[saat[1], saat[0]]
    n = c.copy()
    n[:yb + dy, xc:x1 + dx + 2] = 0
    ys, xs = np.nonzero(m)
    n[ys + dy, xs + dx] = stand[ys, xs]
    for x in np.unique(xs):   # über dem eingesetzten Kopf bleibt nichts vom alten (Rest auf der Mütze, 24.12.)
        n[:ys[xs == x].min() + dy, x + dx] = 0
    n[yschutz:, xschutz:] = c[yschutz:, xschutz:]
    return n


def kopf_gespiegelt(c, stand, yb, dx, dy, **_):
    q = stand[:, ::-1]
    n = c.copy()
    n[:yb + dy] = 0
    ys, xs = np.nonzero(q[:yb, :, 3] > 0)
    ok = (xs + dx >= 0) & (xs + dx < c.shape[1])
    n[ys[ok] + dy, xs[ok] + dx] = q[ys[ok], xs[ok]]
    return n


def verschoben_kw(kw, ox, oy):
    """Spalten-/Zeilenangaben eines Eintrags um den Versatz der Zelle verschieben."""
    k = dict(kw)
    for x in ("x0", "x1", "xc", "xschutz"):
        if x in k:
            k[x] += ox
    for y in ("yb", "yschutz"):
        if y in k:
            k[y] += oy
    if "saat" in k:
        k["saat"] = (k["saat"][0] + ox, k["saat"][1] + oy)
    return k


def posen_farbe(c, p0, linie_alt, linie, tupfen, weiss, rosa, tuchkasten, fluegel=None, horn=None, **_):
    n = c.copy()
    op = n[..., 3] > 0
    rand = op & ndimage.binary_dilation(~op)
    n[op & ~rand & np.all(n[..., :3] == linie_alt, axis=-1), :3] = linie
    x0, y0, x1, y1 = tuchkasten
    r = n[y0:y1, x0:x1]
    m = (r[..., 3] > 0) & (np.all(r[..., :3] == tupfen[0], axis=-1) | np.all(r[..., :3] == tupfen[1], axis=-1))
    lab, k = ndimage.label(m, np.ones((3, 3), int))
    for j in range(1, k + 1):
        mj = lab == j
        if mj.sum() <= 14:
            r[mj & np.all(r[..., :3] == tupfen[0], axis=-1), :3] = weiss
            r[mj & np.all(r[..., :3] == tupfen[1], axis=-1), :3] = rosa
    if fluegel:
        (fx0, fy0, fx1, fy1), dx, dy = fluegel
        n[fy0:fy1, fx0:fx1] = p0[fy0 - dy:fy1 - dy, fx0 - dx:fx1 - dx]
    if horn:
        (hx0, hy0, hx1, hy1), (sx, sy), alt, neu = horn
        r = n[hy0:hy1, hx0:hx1]
        flaeche = (r[..., 3] > 0) & np.all(r[..., :3] == alt, axis=-1)
        if flaeche[sy - hy0, sx - hx0]:   # wiederholbar: beim zweiten Lauf ist die Fläche schon braun
            lab, _k = ndimage.label(flaeche)
            r[lab == lab[sy - hy0, sx - hx0], :3] = neu
    return n


def loecher_schliessen(c, max_px, bis_zeile, kruemel):
    n = c.copy()
    op = n[..., 3] > 0
    lab, k = ndimage.label(op, np.ones((3, 3), int))
    for j in range(1, k + 1):
        if (lab == j).sum() < kruemel:
            n[lab == j] = 0
    op = n[..., 3] > 0
    loch = ndimage.binary_fill_holes(op) & ~op
    loch[bis_zeile:] = False
    lab, k = ndimage.label(loch)
    for j in range(1, k + 1):
        mj = lab == j
        if mj.sum() > max_px:
            continue
        ring = ndimage.binary_dilation(mj) & ~mj & op
        farben, anz = np.unique(n[ring][:, :3], axis=0, return_counts=True)
        hell = [f for f in farben[np.argsort(-anz)] if int(f.sum()) > 200]
        f = hell[0] if hell else farben[np.argmax(anz)]
        n[mj, :3] = f
        n[mj, 3] = 255
    return n


def sprenkel_nachbar(c, rot, ausser_zeilen, oy=0):
    n = c.copy()
    m = (n[..., 3] > 0) & np.all(n[..., :3] == rot, axis=-1)
    m[ausser_zeilen[0] + oy:ausser_zeilen[1] + oy] = False
    for y, x in zip(*np.nonzero(m)):
        r = n[max(0, y - 1):y + 2, max(0, x - 1):x + 2].reshape(-1, 4)
        r = r[(r[:, 3] > 0) & ~np.all(r[:, :3] == rot, axis=-1)]
        if len(r):
            f, k = np.unique(r[:, :3], axis=0, return_counts=True)
            n[y, x, :3] = f[np.argmax(k)]
    return n


def haut_umfaerben(c, alt, neu):
    n = c.copy()
    n[(n[..., 3] > 0) & np.all(n[..., :3] == alt, axis=-1), :3] = neu
    return n


def bauen(fid, an):
    global _farbe
    _farbe = (fid, an) in FARBMASS
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = basis_anim(fid, an)["bilder"]
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    ff = FARBFIX.get(fid)
    if ff:
        # die Zwischenbilder dieser Geste werden unten neu gebaut; die anderer Gesten (falls es welche gibt) sind fertig
        bogen_farbfix(b, ff, set(range(a["von"] + anzahl, a["von"] + a["bilder"])))
    posen = [b.get(an, i) for i in range(anzahl)]
    if (fid, an) in HAUT:
        posen = [haut_umfaerben(c, *HAUT[(fid, an)]) for c in posen]
    br = BRILLE.get((fid, an))
    if br:
        posen[br["pose"]] = brille_einsetzen(posen[br["pose"]], posen[0], HAUT[(fid, an)][1], **br)
    for (f2, a2, p2), x_ab in HAND_OHNE_BRILLE_POSE.items():
        if (f2, a2) == (fid, an):
            posen[p2] = hand_ohne_brille(posen[p2], ff, x_ab)
    kt = KOPFTAUSCH.get((fid, an))
    if kt:
        posen[kt["pose"]] = kopf_tauschen(posen[kt["pose"]], posen[0], kt["yb"], kt["xv"], kt["dx"], kt["dy"])
    ox, oy = versatz(b, fid)
    pf = POSEN_FARBE.get((fid, an))
    if pf:
        for p, kw in pf["posen"].items():
            posen[p] = posen_farbe(posen[p], posen[0], **{k: v for k, v in pf.items() if k != "posen"}, **kw)
    lo = LOECHER.get((fid, an))
    if lo:
        posen = [loecher_schliessen(c, **lo) for c in posen]
    ks = KOPF_AUS_STAND.get((fid, an))
    kopf_q = posen[0]
    if ks:
        ks = verschoben_kw(ks, ox, oy)
        if (fid, an) in PUSTEMUND:
            kopf_q = pustemund(posen[0], **PUSTEMUND[(fid, an)], ox=ox, oy=oy)
        posen[ks["pose"]] = kopf_aus_stand(posen[ks["pose"]], kopf_q, **ks)
    kg = KOPF_GESPIEGELT.get((fid, an))
    if kg:
        kg = verschoben_kw(kg, ox, oy)
        w0 = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                       capture_output=True, check=True).stdout)["bild"][0]
        kg["dx"] += 2 * ox - (b.W - w0)   # gespiegelt wird um die Zellmitte
        posen[kg["pose"]] = kopf_gespiegelt(posen[kg["pose"]], posen[0], **kg)
    for i in range(anzahl):
        b.put(an, i, posen[i])
    alt = alte_folge(fid, an)
    neu, idx = [], {}
    for v, z in ROHBILDER[(fid, an)]:
        bilder = zwischenbilder(fid, an, v, z, posen[v], posen[z])
        if (fid, an) in HAUT:
            bilder = [haut_umfaerben(c, *HAUT[(fid, an)]) for c in bilder]
        if ff:
            bilder = [schuhspitzen(hals_hautfarben(c, ff), ff) for c in bilder]
        if (fid, an, v, z) in HAND_OHNE_BRILLE:
            bilder = [hand_ohne_brille(c, ff, HAND_OHNE_BRILLE[(fid, an, v, z)]) for c in bilder]
        if kt and kt["pose"] in (v, z) and 0 in (v, z):
            a0, e0 = posen[v], posen[z]
            for k, c in enumerate(bilder):
                t = umriss_abstand(c, a0) / max(1, umriss_abstand(c, a0) + umriss_abstand(c, e0))
                if z == 0:
                    t = 1 - t
                bilder[k] = kopf_tauschen(c, posen[0], kt["yb"], kt["xv"], round(kt["dx"] * t), round(kt["dy"] * t))
        if ks and ks["pose"] in (v, z) and 0 in (v, z):
            a0, e0 = posen[v], posen[z]
            for k, c in enumerate(bilder):
                t = umriss_abstand(c, a0) / max(1, umriss_abstand(c, a0) + umriss_abstand(c, e0))
                if z == 0:
                    t = 1 - t
                bilder[k] = kopf_aus_stand(c, kopf_q, **dict(ks, dx=round(ks["dx"] * t), dy=round(ks["dy"] * t)))
        if lo:
            bilder = [loecher_schliessen(c, **lo) for c in bilder]
        ki = KINN.get((fid, an, v, z))
        if ki:
            x0, y0, x1, y1 = ki["kasten"]
            for c in bilder[-ki["letzte"]:]:
                c[y0:y1, x0:x1] = posen[z][y0:y1, x0:x1]
        sn = SPRENKEL_NACHBAR.get((fid, an))
        if sn:
            bilder = [sprenkel_nachbar(c, **sn, oy=oy) for c in bilder]
        sp_ = SPRENKEL.get((fid, an))
        if sp_:
            for c in bilder:
                r = c[:sp_["bis"] + oy]
                r[(r[..., 3] > 0) & np.all(r[..., :3] == sp_["rot"], axis=-1), :3] = sp_["haut"]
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
    if (fid, an) in KONTUR:
        farbe = dunkelste(posen[0])
        for i in range(anzahl):
            b.put(an, i, kontur_schliessen(posen[i], farbe))
        neu = [kontur_schliessen(c, farbe) for c in neu]
    ef = EFFEKTE.get((fid, an))
    if ef:
        p = ef["pose"]
        eb = effekt_bilder(b.get(an, p), **ef, ox=ox, oy=oy)
        ei = list(range(anzahl + len(neu), anzahl + len(neu) + len(eb)))
        neu = neu + eb
        lauf = [j for j, q in enumerate(folge) if q == p]
        start = lauf[0] + ef["ab"]   # erste Haltestelle der Pose
        for j, e in enumerate(ei):
            for w in range(2 if len(lauf) >= 2 * len(ei) + ef["ab"] + 2 else 1):
                pos = start + 2 * j + w if len(lauf) >= 2 * len(ei) + ef["ab"] + 2 else start + j
                if pos < len(folge) and folge[pos] == p:
                    folge[pos] = e
        if ef["art"] == "aufloesen":   # danach steht die Pose ohne Rauch
            for j in range(start, len(folge)):
                if folge[j] == p:
                    folge[j] = ei[-1]
    sc.anhaengen(b, an, neu)
    a["folge"] = folge
    meissel_grau(b, fid)
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")
    return neu, folge


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
