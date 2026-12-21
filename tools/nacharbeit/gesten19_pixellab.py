"""Paket P19 (21.12.2026): Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 265–275, Weg C).

Wie gesten7–18_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: Tourist stirn_wischen; Touristin amphore, faecheln_mustern; Weinender Mann weinen; Wonder Wilma zeigen;
Zappmann arme_ausbreiten, monitorwand, publikum; Zauberbesen fegen, haarspur. Ausgelassen: Zappmann sitzen
(spielt nur das Sitzbild, springt nicht).

Rohbilder: quellen/stufe_c/pl19_<fid>_<anim>_<ab>.png (Streifen aus 9 Bildern: Pose A wie hochgeladen, dann
Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B).
Aufruf: python3 tools/nacharbeit/gesten19_pixellab.py [fid ...]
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
BASIS = "f5429588"   # main vor P19: daraus kommen die alten Folgen
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("tourist", "stirn_wischen"): [(0, 2), (2, 1)],
    ("touristin", "amphore"): [(0, 1)],
    ("touristin", "faecheln_mustern"): [(0, 1), (1, 2), (2, 3), (3, 0)],
    ("weinender_mann", "weinen"): [(1, 2), (2, 3), (2, 0)],   # 0↔1 nur Schluchzen, bleibt
    ("wonder_wilma", "zeigen"): [(0, 1)],
    ("zappmann", "arme_ausbreiten"): [(2, 1)],   # 1→0 nur Mund, bleibt
    ("zappmann", "monitorwand"): [(0, 1)],
    ("zappmann", "publikum"): [(0, 1)],
    ("zauberbesen", "fegen"): [(0, 1), (1, 2)],
    ("zauberbesen", "haarspur"): [(0, 1)],   # 1→2 klein, bleibt
}
ZWISCHEN = {   # höchstens so viele Zwischenbilder je Wechsel (sonst MAX_ZWISCHEN); Schleifen sonst zu träge
    ("weinender_mann", "weinen"): 3,
    ("zauberbesen", "fegen"): 2,
    ("zauberbesen", "haarspur"): 2,
}
AUSLASSEN = {   # (fid, anim, von, nach): PixelLab-Bilder (1–8), die nicht genommen werden
    ("tourist", "stirn_wischen", 2, 1): {2},   # Sprenkel in Hut- und Hautfarbe neben Kopf und Bauch
    ("weinender_mann", "weinen", 2, 3): {6, 7, 8},   # grauer Latz am Hals, den Pose 3 nicht hat
    ("wonder_wilma", "zeigen", 0, 1): {1, 2},   # Lasso fliegt weit ab
    ("zauberbesen", "haarspur", 0, 1): {3, 4, 5},   # erfundene Beinchen unter den Borsten
}
UNTERKOERPER = {("wonder_wilma", "zeigen"): 135}   # Lasso rollt sich bei PixelLab zum Seil auf: Hüfte abwärts aus Pose
DUENN = {("zauberbesen", "haarspur", 0, 1): 150}   # ab Zeile: dünne Striche weg (PixelLab erfindet Beinchen)
KOPF = {}
HELL_WEG = {("tourist", "stirn_wischen")}   # weiße Sprenkel (Schweißtropfen) um Kopf und Bauch
NUR_RUMPF = set()
WEGLASSEN = {}   # (fid, anim): gezeichnete Posen, die aus der Folge fallen (Zeit geht an die nächste)
ERSATZ = {}   # Wechsel ohne eigenen Lauf, spielt den genannten rückwärts
NUR_BILDER = {}
FLECKEN = {}
UMKEHR = {}
STREIFEN = {}
HOSE = {}
KRUMEN = {}
MINDEST = {}   # (fid, anim): Mindestabstand eines Zwischenbilds zu beiden Posen (Anteil am Posenabstand, sonst 0,12)


def basis_anim(fid, an):
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    return d["animationen"][an]


def alte_folge(fid, an):
    """Folge vor P19 als (Pose, Schritte), aus BASIS gelesen, damit das Skript wiederholbar bleibt."""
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
    s = np.asarray(Image.open(QUELLEN / f"pl19_{fid}_{quelle[0]}_{quelle[1]}.png").convert("RGBA"))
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
        if (fid, an, v, z) in DUENN:   # dunkle Striche unten weg: Umrisspixel ohne hellen Nachbarn (4er) sind kein Rand
            y = DUENN[(fid, an, v, z)]
            deck = c[..., 3] > 0
            dunkel = deck & (c[..., :3].astype(int).sum(-1) < 200)
            hell = deck & ~dunkel
            kreuz = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
            for _ in range(3):   # zwei Pixel breite Striche: von außen her abtragen
                weg = dunkel & ~ndimage.binary_dilation(hell, kreuz)
                weg[:y] = False
                c[weg] = 0
                dunkel &= ~weg
        if (fid, an) in HELL_WEG:   # kleine fast weiße Gruppen (< 8 px): am Rand weg, innen mit Nachbarfarbe füllen
            m = (c[..., 3] > 0) & (c[..., :3].min(-1) > 215)
            lab, n = ndimage.label(m, structure=np.ones((3, 3), bool))
            for j in range(1, n + 1):
                g = lab == j
                if g.sum() >= 8:
                    continue
                rand = ndimage.binary_dilation(g, np.ones((3, 3), bool)) & ~g
                if (c[rand, 3] == 0).any() or (rand & (c[..., 3] > 0)).sum() < 6:
                    c[g] = 0
                else:
                    gut = (c[..., 3] > 0) & ~g
                    _, (iy, ix) = ndimage.distance_transform_edt(~gut, return_indices=True)
                    c[g] = c[iy[g], ix[g]]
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


def bauen(fid, an):
    global _farbe
    _farbe = (fid, an) in FARBMASS
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = basis_anim(fid, an)["bilder"]
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    posen = [b.get(an, i) for i in range(anzahl)]
    alt = alte_folge(fid, an)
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
    a["folge"] = folge
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")
    return neu, folge


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
