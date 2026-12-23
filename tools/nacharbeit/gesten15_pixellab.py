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
}
AUSLASSEN = {}   # (fid, anim, von, nach): PixelLab-Bilder (1–8), die nicht genommen werden
UNTERKOERPER = {   # (fid, anim): ab dieser Zeile (Jackensaum) kommt alles aus der näheren gezeichneten Pose
    ("opa", "batterie_einlegen"): 133,   # PixelLab hängt ans Gerät ein Kabel bis zum Boden, die Beine stehen still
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
    for c in roh:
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
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = basis_anim(fid, an)["bilder"]
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    if (fid, an) in STAND_ALS_POSE0:
        b.put(an, 0, np.asarray(Image.open(QUELLEN / STAND_ALS_POSE0[(fid, an)]).convert("RGBA")))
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
OPA_STAND_BASIS = "9bd1e1f4"   # PR 150 mit Opas Stand-Socke (nur hinteres Bein); daraus rechnet opa_socken_stand()
OPA_HOSE = ((232, 183, 150), (194, 133, 105))
OPA_SOCKE, OPA_SOCKE_SCHATTEN, OPA_LINIE = (255, 255, 255), (139, 155, 180), (24, 20, 37)


def opa_socken_stand():
    """Sebastian 23.12.: Im ersten Bild (Stand) hat Opa keine weißen Socken, in den gezeichneten Gestenposen und den
    PixelLab-Bildern schon. Im Stand war nur am hinteren Bein ein 3 × 4 px großer Fleck. Am vorderen Bein werden die
    untersten drei Hosenzeilen über dem Pantoffel (Spalten 100–116) weiß, darüber Hosensaum, linke Kante im Schatten.
    Übertragen auf alle Opa-Bilder, deren Füße an derselben Stelle wie im Stand aussehen (wie nr_93110 in
    stufe_c_gifs3.py); Gang und Suchen haben eigene Socken."""
    roh = subprocess.run(["git", "-C", str(R), "show", f"{OPA_STAND_BASIS}:game/grafik/figuren/opa.png"],
                         capture_output=True, check=True).stdout
    import io
    alt = np.asarray(Image.open(io.BytesIO(roh)).convert("RGBA"))
    b = Bogen("opa")
    k0 = b.anim("idle")["von"]
    st = alt[(k0 // b.sp) * b.H:(k0 // b.sp + 1) * b.H, (k0 % b.sp) * b.W:(k0 % b.sp + 1) * b.W]
    neu = st.copy()

    def hose(p):
        return p[3] > 0 and any((p[:3] == h).all() for h in OPA_HOSE)
    for x in range(100, 117):
        col = [y for y in range(185, 203) if hose(st[y, x])]
        if not col or max(col) < 194:
            continue
        u = max(col)
        for y in range(u - 2, u + 1):
            if hose(st[y, x]):
                neu[y, x, :3] = OPA_SOCKE
        if hose(st[u - 3, x]):
            neu[u - 3, x, :3] = OPA_LINIE
    w = (neu[..., :3] == OPA_SOCKE).all(-1) & ~(st[..., :3] == OPA_SOCKE).all(-1)
    neu[w & ~np.roll(w, 1, axis=1), :3] = OPA_SOCKE_SCHATTEN
    muster = {(int(y), int(x)): neu[y, x, :3].copy() for y, x in zip(*np.nonzero((neu != st).any(-1)))}
    fertig = set()
    for an in ("walk", "suchen", "walk_alt"):   # walk_alt: alter Gang, eigene Füße
        a = b.anim(an)
        fertig |= set(range(a["von"], a["von"] + a["bilder"]))
    alle = set()
    for a in b.d["animationen"].values():
        alle |= set(range(a["von"], a["von"] + a["bilder"]))
    fy, fx = np.mgrid[186:202, 95:125]
    fy, fx = fy.ravel(), fx.ravel()
    sel = st[fy, fx, 3] > 0
    fy, fx = fy[sel], fx[sel]
    zahl = 0
    for k in sorted(alle - fertig):
        x0, y0 = (k % b.sp) * b.W, (k // b.sp) * b.H
        c = b.im[y0:y0 + b.H, x0:x0 + b.W]
        ca = c   # wiederholbar: schon gesetzte Sockenpixel gleichen dem Stand nicht mehr und bleiben
        best = (0, 0, 0)
        for dy in range(-4, 5):
            for dx in range(-30, 31):
                ys, xs = fy + dy, fx + dx
                ok = (xs >= 0) & (xs < b.W) & (ys >= 0) & (ys < b.H)
                n = int((ca[ys[ok], xs[ok]] == st[fy[ok], fx[ok]]).all(-1).sum())
                if n > best[0]:
                    best = (n, dy, dx)
        n, dy, dx = best
        if n < 0.85 * len(fy):
            continue
        for (y, x), f in muster.items():
            yy, xx = y + dy, x + dx
            if 0 <= xx < b.W and 0 <= yy < b.H and (c[yy, xx] == st[y, x]).all():
                c[yy, xx, :3] = f
        zahl += 1
    b.speichern()
    print(f"opa: Socke am vorderen Bein in {zahl} Bildern mit Stand-Füßen")


if __name__ == "__main__":
    if len(sys.argv) < 2 or "opa" in sys.argv[1:]:
        opa_socken_stand()
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
