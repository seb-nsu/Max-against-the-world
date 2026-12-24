"""Paket P15 (21.12.2026): Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 222–231, Weg C).

Wie gesten7–14_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: Oma gabel, haende_huefte, keks_beissen (0 → 1 → 2); Opa batterie_einlegen, dirigieren, ei_einsetzen,
mehl_lachen, zettel_reichen, zuendkapsel_hoch; Orakel-Oma haende_falten.
Oma (22.12.): Pose 0 von gabel, haende_huefte und keks_beissen ist Omas neuer Stand aus PR 150 (STAND_ALS_POSE0),
die Übergänge 0 → 1 sind ab diesem Stand neu erzeugt.
Opa: hochgeladen wurden die Posen aus PR 150 (Zelle 228 px, an den Stand angeglichene Farben, Socken). Läuft das
Skript vor dem Merge von PR 150, rechnet es auf die alten Farben um; nach dem Merge main holen und neu laufen lassen.

Rohbilder: quellen/stufe_c/pl15_<fid>_<anim>_<ab>.png (Streifen aus 9 Bildern: Pose A wie hochgeladen, dann
Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B). Die Lage kommt über Bild 0 zurück.
Aufruf: python3 tools/nacharbeit/gesten15_pixellab.py [fid ...]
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
BASIS = "f5429588"   # main vor P15: daraus kommen die alten Folgen
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("oma", "gabel"): [(0, 1)],
    ("oma", "haende_huefte"): [(0, 1)],
    ("oma", "keks_beissen"): [(0, 1), (1, 2)],
    ("opa", "batterie_einlegen"): [(0, 1)],
    ("opa", "dirigieren"): [(0, 1)],
    ("opa", "ei_einsetzen"): [(0, 1)],
    ("opa", "mehl_lachen"): [(0, 1)],
    ("opa", "zettel_reichen"): [(0, 1)],
    ("opa", "zuendkapsel_hoch"): [(0, 1)],
    ("orakel_oma", "haende_falten"): [(0, 1)],
}
ZWISCHEN = {   # höchstens so viele Zwischenbilder je Wechsel (sonst MAX_ZWISCHEN)
    ("opa", "dirigieren"): 6,   # großer Weg: Knie beugen, Arm vor, Löffel hoch
    ("opa", "zettel_reichen"): 5,   # 24.12.: mit Bild 6/7 zieht der Arm den Zettel schrittweise zurück
}
AUSLASSEN = {   # (fid, anim, von, nach): PixelLab-Bilder (1–8), die nicht genommen werden
    ("oma", "gabel", 0, 1): {7},   # Mund schon zu, Pose 1 hat ihn wieder offen: Flackern
    # Prüfung 24.12.: Arm in 3–5 lang ausgestreckt, in der Pose kurz, der Zettel sprang 40 px zurück
    ("opa", "zettel_reichen", 0, 1): {4, 5},
}
UNTERKOERPER = {   # (fid, anim): ab dieser Zeile (Jackensaum) kommt alles aus der näheren gezeichneten Pose
    ("opa", "batterie_einlegen"): 118,   # PixelLab hängt ans Gerät ein Kabel bis zum Boden, die Beine stehen still;
    # 24.12.: ab 118 statt 133, sonst hing das Kabel bis zum Saum und die halbe Hand stand am Saum über (Prüfung)
}
UNTERKOERPER_WAHL = {   # (fid, anim): je PixelLab-Bild 0 = Unterkörper aus Pose A, 1 = aus Pose B (wo der Umriss es nicht
    # entscheidet: Batterie Bild 2 hat das Gerät schon in den Händen, der Abstand zu beiden Posen ist fast gleich)
    ("opa", "batterie_einlegen"): [0, 1, 1],
}
WEG_KASTEN = {   # (fid, anim): (x0, y0, x1, y1) – alles darin wird durchsichtig (Batterie: Rest des erfundenen Kabels
    # unter dem Gerät, Prüfung 24.12. „schwarzer Riemen hängt nur in 3 herunter“)
    ("opa", "batterie_einlegen"): (143, 105, 150, 119),
}
KOPF = {   # (fid, anim, von, nach): (Zeile, PixelLab-Bilder): oberhalb der Zeile (Kinn) kommt der Kopf aus der Endpose,
    # nur in der Breite des Kopfes (21.12. für Omas Drehung gebraucht; der Lauf ab dem neuen Stand am 22.12. war sauber)
}
NUR_RUMPF = {
    ("orakel_oma", "haende_falten", 0, 1),   # das Blech fällt als eigenes Stück nach unten weg
    ("opa", "zettel_reichen", 0, 1),   # der Zettel flog einmal vor der Hand
}   # (fid, anim, von, nach): nur die größte zusammenhängende Fläche behalten (lose Requisiten weg)
WEGLASSEN = {}
ERSATZ = {}
NUR_BILDER = {}
FLECKEN = {}
UMKEHR = {}
STREIFEN = {   # (fid, anim, von, nach): Bilder im Rohstreifen, wenn er aus zwei PixelLab-Läufen besteht (sonst 9)
    # Opa Batterie: Lauf 2 Bild 0 und 3 (Unterarme heben), Lauf 3 (ab Lauf-2-Bild 3) Bild 5, 6, 8 (Gerät in
    # beiden Händen);
    # sonst zog PixelLab das Gerät an einem Kabel vom Boden hoch (Rest des Kabels unter dem Saum: UNTERKOERPER)
    ("opa", "batterie_einlegen", 0, 1): 5,
    # Opa dirigieren: zwei Läufe über ein Mittelbild aus Lauf 1 (Arm mit Löffel vorgestreckt), sonst sprang PixelLab
    # in einem Bild von der Ruhe in die Pose
    ("opa", "dirigieren", 0, 1): 17,
}
HOSE = {   # (fid, anim): (von Zeile, bis Zeile) – PixelLab malte dunkle Flecken auf Opas Hose (Schattenbraun und
    # Dunkelrot der Palette, darum nicht über die Farbe allein zu finden): siehe hose_flecken_weg()
    ("opa", "dirigieren"): (140, 194),
}
KRUMEN = {}
STAND_ALS_POSE0 = {   # (fid, anim): Pose 0 der Geste wird durch dieses Standbild ersetzt (Omas neuer Stand aus PR 150:
    # naher Arm angewinkelt, Tasche am Riemen in der Armbeuge; sonst spränge sie aus idle in den alten Stand)
    ("oma", "gabel"): "pl3_oma_stand.png",
    ("oma", "haende_huefte"): "pl3_oma_stand.png",
    ("oma", "keks_beissen"): "pl3_oma_stand.png",
}
POSE_ERSATZ = {   # (fid, anim, Pose): gezeichnete Gestenpose mit nachgearbeiteter Brille (Sebastian 23.12.: Omas Brille wird
    # in den Animationen durchsichtig, die Gläser fehlen). Profilköpfe (gabel 1, keks 1 und 2): Brillenband Zeilen
    # 26–34 aus dem Stand (Kopf liegt an derselben Stelle, keks 1 eine Zeile höher); haende_huefte 1 (Kopf zur
    # Kamera): eingeschlossene Glasflächen weiß wie im Stand, Pupille 1 × 2 px.
    ("oma", "gabel", 1): "pl15_oma_gabel_pose1_brille.png",
    ("oma", "haende_huefte", 1): "pl15_oma_haende_huefte_pose1_brille.png",
    ("oma", "keks_beissen", 1): "pl15_oma_keks_beissen_pose1_brille.png",
    ("oma", "keks_beissen", 2): "pl15_oma_keks_beissen_pose2_brille.png",
}
HAUT_FLECK = {   # (fid, anim, Pose): Kästen, in denen dunkle Pixel Hautfarbe bekommen (Prüfung 24.12.: haende_huefte 1
    # hatte doppelte Augen, die alten aus der Gemini-Pose über der Brille und die Pupillen in den Gläsern)
    ("oma", "haende_huefte", 1): [(80, 21, 96, 28)],
}
BRILLE_AUS_STAND = {("oma", "gabel"), ("oma", "keks_beissen")}   # Zwischenbilder: Brillenband aus dem Stand


def brille_aus_stand(c, st, y0=26, y1=34, x0=68, x1=99, mind=0.55):
    """Omas Profilkopf: PixelLab malt die Gläser in den Zwischenbildern mal weiß, mal hautfarben (Sebastian 23.12.:
    „sie wird durchsichtig“). Der Kopf des Stands wird im Bild gesucht (Zeilen 14–44, ±8/±10 px); passt er zu mind
    Anteil, kommt das Brillenband (Zeilen 26–33, Spalten 68–98) aus dem Stand an dieselbe Stelle."""
    s = st[14:44, 60:100].astype(int)
    best = (0.0, 0, 0)
    for dy in range(-8, 9):
        for dx in range(-10, 11):
            t = c[14 + dy:44 + dy, 60 + dx:100 + dx].astype(int)
            if t.shape != s.shape:
                continue
            sc = float(((np.abs(s - t).sum(-1)) < 30).mean())
            if sc > best[0]:
                best = (sc, dy, dx)
    sc, dy, dx = best
    if sc < mind:
        return c
    o = c.copy()
    o[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = st[y0:y1, x0:x1]
    return o


MINDEST = {   # (fid, anim): Mindestabstand eines Zwischenbilds zu beiden Posen (Anteil am Posenabstand, sonst 0,12)
    ("opa", "batterie_einlegen"): 0.06,   # die ersten Bilder heben nur die Unterarme, sie machen den Anfang weich
}


def basis_anim(fid, an):
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    return d["animationen"][an]


def alte_folge(fid, an):
    """Folge vor P15 als (Pose, Schritte), aus BASIS gelesen, damit das Skript wiederholbar bleibt."""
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
    s = np.asarray(Image.open(QUELLEN / f"pl15_{fid}_{quelle[0]}_{quelle[1]}.png").convert("RGBA"))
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
    for nr, c in enumerate(roh):
        c = auf_palette(c, pal)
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
        if (fid, an, v, z) in NUR_RUMPF:
            lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
            if n > 1:
                c[lab != 1 + int(np.argmax(ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))))] = 0
        c = sc.krumen_weg(c, KRUMEN.get((fid, an, v, z), 4))
        if (fid, an) in UNTERKOERPER:
            y = UNTERKOERPER[(fid, an)]
            # Unterkörper aus der Pose, der die Arme (40 Zeilen über y) näher sind (24.12.: nach dem ganzen Umriss bekam
            # das Bild mit dem Gerät in den Händen die Beine samt hängender Hand aus dem Stand)
            o = slice(y - 40, y)
            wahl = UNTERKOERPER_WAHL.get((fid, an))
            nah_a = wahl[nr] == 0 if wahl else umriss_abstand(c[o], a[o]) <= umriss_abstand(c[o], e[o])
            c[y:] = (a if nah_a else e)[y:]
        if (fid, an) in WEG_KASTEN:
            x0k, y0k, x1k, y1k = WEG_KASTEN[(fid, an)]
            c[y0k:y1k, x0k:x1k] = 0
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
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = basis_anim(fid, an)["bilder"]
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    if (fid, an) in STAND_ALS_POSE0:
        b.put(an, 0, np.asarray(Image.open(QUELLEN / STAND_ALS_POSE0[(fid, an)]).convert("RGBA")))
    for (f, n, p), datei in POSE_ERSATZ.items():
        if (f, n) == (fid, an):
            b.put(an, p, np.asarray(Image.open(QUELLEN / datei).convert("RGBA")))
    for (f, n, p), kaesten in HAUT_FLECK.items():
        if (f, n) == (fid, an):
            c = b.get(an, p).copy()
            for x0, y0, x1, y1 in kaesten:
                t = c[y0:y1, x0:x1]
                dunkel = (t[..., 3] > 0) & (t[..., :3].astype(int).sum(-1) < 200)
                hell = t[(t[..., 3] > 0) & ~dunkel][:, :3]
                farben, zahl = np.unique(hell, axis=0, return_counts=True)
                t[dunkel, :3] = farben[np.argmax(zahl)]
            b.put(an, p, c)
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
        folge += [i for i in t for _ in range(SCHRITTE_JE_BILD.get((fid, an), 1))]
        # 23.12.: Sebastian fand die Gesten zu kurz. Sie laufen meist „mit“ einer Sprechzeile (2–4 s); die
        # Gestenpose stand nur 0,6 s und war vor dem Satz vorbei. Gestenposen jetzt mindestens HALT_MIN Schritte.
        halt = n if p == 0 else max(n, HALT_MIN)
        folge += [p] * halt
    if (fid, an) in BRILLE_AUS_STAND:
        st = np.asarray(Image.open(QUELLEN / STAND_ALS_POSE0[(fid, an)]).convert("RGBA"))
        neu = [brille_aus_stand(c, st) for c in neu]
    sc.anhaengen(b, an, neu)
    a["folge"] = folge
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")
    return neu, folge


HALT_MIN = 12   # Schritte, die eine gezeichnete Gestenpose (nicht der Stand) mindestens steht (12 × 120 ms ≈ 1,4 s)
SCHRITTE_JE_BILD = {   # (fid, anim): jedes Zwischenbild so viele Schritte zeigen
    ("opa", "batterie_einlegen"): 2,   # nur zwei Zwischenbilder, der Griff zum Gerät war mit 0,24 s ein Ruck
}


OPA_GESTEN = ("batterie_einlegen", "dirigieren", "ei_einsetzen", "mehl_lachen", "zettel_reichen", "zuendkapsel_hoch")
FUESSE_AUS_POSE = {   # (fid, anim): (Pose, ab Zeile): Unterschenkel der Zwischenbilder aus dieser gezeichneten Pose
    # Mehl-Lachen: PixelLab hebt das hintere Bein in den Zwischenbildern an, die Socke hinge darunter in der Luft;
    # die Beine stehen schon im ersten Zwischenbild breit wie in Pose 1
    ("opa", "mehl_lachen"): (1, 178),
}


PR172 = "b77ef4f4"   # Zweig von P23 (PR 172): Opas fernbedienung_zielen (13 Zellen) und klein (9 Zellen) mit PixelLab
AUS_PR172 = ("fernbedienung_zielen", "klein")   # Fable-Review R6-PR-205: hier sprangen sie ohne Zwischenbild
KOPF_AUS_STAND = {"batterie_einlegen": (50, 74, 118, 0.55)}   # R6-PR-207: Pose 1 und ein Zwischenbild hatten den Kopf
# im alten Strich. (y_kopf, y_kragen, x_nacken, mind): Bilder, deren Kopf (Zeilen 10–49) zu weniger als mind dem Stand
# gleicht, bekommen oberhalb y_kopf alles aus dem Stand, bis y_kragen nur ab Spalte x_nacken (Hals und Kragen); Rücken,
# Schultern und Hände bleiben (24.12.: ganze Zeilen bis 74 gaben eine Stufe an der Schulter und schnitten die Hand ab)
WERKBANK_MS = 60   # R6-AN-110: Opa zappelte (fünf Posen in 1,2 s). Schrauben 7 × im Wechsel je 180 ms, dann Kopfkratzen
WERKBANK_FOLGE = [0] * 3 + [1] * 3   # und Blick aufs Gerät je 0,6 s; Pose 4 (Griff an die Brille) fällt weg
WERKBANK_FOLGE = WERKBANK_FOLGE * 7 + [2] * 10 + [3] * 10


def schutzbrille_dunkel(c, hoehe=24):
    """24.12. (Animationsprüfung): In den gezeichneten Gestenposen sind die Gläser der Schutzbrille dunkelrot
    (97, 22, 30), im Stand schwarz (24, 20, 37); beim Wechsel sprang die Brille. Im Band ab der obersten Haarzeile
    (weiß) wird das Dunkelrot schwarz. Darunter (Mund, Hausschuhe) bleibt es."""
    weiss = (c[..., :3] == (255, 255, 255)).all(-1) & (c[..., 3] > 0)
    zeilen = np.nonzero(weiss.sum(1) >= 4)[0]
    if not len(zeilen):
        return c
    y0 = int(zeilen[0])
    band = c[y0:y0 + hoehe]
    rot = (band[..., :3] == (97, 22, 30)).all(-1) & (band[..., 3] > 0)
    band[rot, :3] = (24, 20, 37)
    return c


def opa_aus_pr172(b):
    """Zellen und Folge von fernbedienung_zielen und klein aus PR 172 übernehmen (gleiche Fassung in beiden PRs)."""
    roh = subprocess.run(["git", "-C", str(R), "show", f"{PR172}:game/grafik/figuren/opa.png"],
                         capture_output=True, check=True).stdout
    import io
    im = np.asarray(Image.open(io.BytesIO(roh)).convert("RGBA"))
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{PR172}:game/daten/figuren/opa.json"],
                                  capture_output=True, check=True).stdout)
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    for an in AUS_PR172:
        q = d["animationen"][an]
        zellen = [im[k // sp * h:(k // sp + 1) * h, k % sp * w:(k % sp + 1) * w].copy()
                  for k in range(q["von"], q["von"] + q["bilder"])]
        a = b.anim(an)
        for i in range(a["bilder"]):
            b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
        a["bilder"] = 0
        sc.anhaengen(b, an, zellen)
        for k in ("ms", "schleife", "folge"):
            if k in q:
                a[k] = q[k]


REQUISIT_IN_ZWISCHENBILD = {   # (anim): (Quellbild, Zielbild, Kasten x0, y0, x1, y1, dx, dy) – Requisit aus der Pose
    # ins Zwischenbild kopieren (Prüfung 24.12.: Faust in 4 leer, Kapsel erscheint erst in der Endpose)
    "zuendkapsel_hoch": (1, 4, 155, 0, 196, 37, -2, 10),
}


def requisit_kopieren(b, an):
    q, z, x0, y0, x1, y1, dx, dy = REQUISIT_IN_ZWISCHENBILD[an]
    src, c = b.get(an, q), b.get(an, z)
    teil = src[y0:y1, x0:x1]
    ziel = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
    m = teil[..., 3] > 0
    ziel[m] = teil[m]
    b.put(an, z, c)


BLECH_WEG = {   # (fid, anim): (Quellbild, Kasten x0, y0, x1, y1, [(Zielbild, dx, dy)]) – Prüfung 24.12.: das Backblech
    # verschwand von Bild 2 auf 3. Jetzt schiebt es sich in 3 und 4 hinter die Schürze (nur auf freie Pixel), bevor
    # die Hände in der Endpose ohne Blech gefaltet sind.
    ("orakel_oma", "haende_falten"): (2, 80, 95, 130, 118, [(3, -14, 3), (4, -28, 6)]),
}


def blech_wegschieben(fid, an):
    q, x0, y0, x1, y1, ziele = BLECH_WEG[(fid, an)]
    b = Bogen(fid)
    t = b.get(an, q)[y0:y1, x0:x1]
    rgb = t[..., :3].astype(int)
    m = (t[..., 3] > 0) & (rgb.sum(-1) < 260) & ~((rgb[..., 0] > 120) & (rgb[..., 1] < 80))   # dunkel, kein Handschuh
    for z, dx, dy in ziele:
        c = b.get(an, z).copy()
        ziel = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
        mm = m & (ziel[..., 3] == 0)
        ziel[mm] = t[mm]
        b.put(an, z, c)
    b.speichern()


def hose_nacharbeit(c, hose, umriss, y0=118, y1=186):
    """Prüfung 24.12. (dirigieren 5–7): rechte Hosenkante ohne Umriss, Punkte auf der Hose. Hosenfarbe am freien
    Rand wird Umriss; Inseln aus höchstens 6 Pixeln, ganz von Hosenfarbe umgeben, werden Hose."""
    hose, umriss = np.array(hose), np.array(umriss)
    t = c[y0:y1]
    deck = t[..., 3] > 0
    ist_hose = deck & (t[..., :3] == hose).all(-1)
    frei = ~deck
    rand = np.zeros_like(deck)
    rand[:, 1:] |= frei[:, :-1]
    rand[:, :-1] |= frei[:, 1:]
    t[ist_hose & rand, :3] = umriss
    ist_hose = deck & (t[..., :3] == hose).all(-1)
    hell = ist_hose | (deck & (t[..., :3] == (194, 133, 105)).all(-1))   # Hose oder ihr Schatten
    lab, n = ndimage.label(deck & ~hell)
    for k in range(1, n + 1):
        m = lab == k
        if m.sum() <= 6:
            ring = ndimage.binary_dilation(m, np.ones((3, 3), bool)) & ~m
            if hell[ring].all():
                t[m, :3] = hose
    return c


def mehl_kleiner(c, pose, y0=45, y1=140, rand=1):
    """Prüfung 24.12.: Mehlflecken im Zwischenbild groß, in der Endpose klein. Weiß auf Jacke und Gesicht bleibt nur,
    wo die Endpose (± `rand` Pixel) auch Mehl hat; der Rest bekommt die Farbe des nächsten Nachbarn."""
    t = c[y0:y1]
    weiss = (t[..., 3] > 0) & (t[..., :3] == 255).all(-1)
    p = pose[y0:y1]
    mehl = ndimage.binary_dilation((p[..., 3] > 0) & (p[..., :3] == 255).all(-1), iterations=rand)
    weg = weiss & ~mehl
    gut = (t[..., 3] > 0) & ~weiss
    _, (iy, ix) = ndimage.distance_transform_edt(~gut, return_indices=True)
    t[weg] = t[iy[weg], ix[weg]]
    return c


BEINE_AUS_POSE = {   # anim: Zeile – Zwischenbilder, deren Beine der Gestenpose näher sind als dem Stand, bekommen die Beine
    # ab dieser Zeile aus der Pose (Prüfung 24.12.: dirigieren 5–7 rechte Hosenkante ohne Umriss, Punkte)
    "dirigieren": 134,
}


def opa_fuesse():
    """Sebastian 23.12.: Opas Socken waren unsauber (mal Verlängerung der Hausschuhe, mal fehlend, mal mit Abstand).
    Die Bilder mit Stand-Füßen setzt tools/nacharbeit/opa_socken.py aus dem Thread P23 (gleiche Socken in beiden
    Paketen). Hier: gezeichnete Gestenposen und PixelLab-Zwischenbilder mit opa_socken.fuesse() (je Bein Saum,
    3 px Socke, Hausschuh), weiße Flecken auf der Hose weg."""
    sys.path.insert(0, str(R / "tools" / "nacharbeit"))
    import opa_socken
    b = Bogen("opa")
    opa_aus_pr172(b)
    w = b.anim("werkbank")
    w["ms"], w["folge"] = WERKBANK_MS, WERKBANK_FOLGE
    b.speichern()
    opa_socken.einbauen()
    b = Bogen("opa")
    weiss = np.array(opa_socken.WEISS)
    for an in OPA_GESTEN + AUS_PR172 + ("werkbank",):
        a = b.anim(an)
        anzahl = basis_anim("opa", an)["bilder"] if an in OPA_GESTEN else a["bilder"]
        quelle = FUESSE_AUS_POSE.get(("opa", an))
        for i in [k for k in range(0 if an == "werkbank" else 1, a["bilder"]) if k < anzahl] + list(range(anzahl, a["bilder"])):
            c = b.get(an, i)
            if quelle and i >= anzahl:
                p, y = quelle
                c[y:] = b.get(an, p)[y:]
            elif an in BEINE_AUS_POSE and i >= anzahl and umriss_abstand(c[BEINE_AUS_POSE[an]:], b.get(an, 1)[BEINE_AUS_POSE[an]:]) \
                    < umriss_abstand(c[BEINE_AUS_POSE[an]:], b.get(an, 0)[BEINE_AUS_POSE[an]:]):
                y = BEINE_AUS_POSE[an]
                c[y:] = b.get(an, 1)[y:]
            elif an in KOPF_AUS_STAND:
                yk, yh, xn, mind = KOPF_AUS_STAND[an]
                st = b.get(an, 0)
                sa = st[10:50, :, 3] > 0
                gleich = ((np.abs(c[10:50].astype(int) - st[10:50].astype(int)).sum(-1)) < 30) & sa
                if gleich.sum() < mind * sa.sum():
                    c[:yk] = st[:yk]
                    c[yk:yh, xn:] = st[yk:yh, xn:]
                c = opa_socken.fuesse(c)
            else:
                c = opa_socken.fuesse(c)
            c = schutzbrille_dunkel(c)
            if an in OPA_GESTEN and i >= anzahl:
                c = hose_nacharbeit(c, opa_socken.HOSE, opa_socken.UMRISS)
                if an == "mehl_lachen":
                    c = mehl_kleiner(c, b.get(an, 1))
            fleck = (c[:190, :, :3] == weiss).all(-1) & (c[:190, :, 3] > 0) & (np.arange(190)[:, None] > 140)
            c[:190][fleck] = (*opa_socken.HOSE, 255)
            b.put(an, i, c)
        if an in REQUISIT_IN_ZWISCHENBILD:
            requisit_kopieren(b, an)
    b.speichern()


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
            if (fid, an) in BLECH_WEG:
                blech_wegschieben(fid, an)
    if len(sys.argv) < 2 or "opa" in sys.argv[1:]:
        opa_fuesse()
