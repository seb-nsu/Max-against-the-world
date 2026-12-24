"""Paket P14 (21.12.2026): Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 210–221, Weg C).

Wie gesten7–13_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: Modell 08/15 lesen, verbeugen (0 → 1 → 2); Moderwort mit Kochlöffel zaubern; Morphäus
brille_hochschieben, haende_falten, schulterzucken (je 0 → 1 → 2); Mutter erschrocken; Nebet abschmecken, probieren
(0 → 1 → 2).
Käsemann tasche (Nr. 210): Die Zwischenbilder entstehen aus Max' Posen (max.png bleibt unverändert, Max' Tasche ist
Nr. 65 und kommt mit dem GIF-Paket) und bekommen Umhang und Maske wie in gesten13_pixellab.py, nur auf den neuen
Käsemann-Zellen. Das Käsemann-Blatt NICHT mit tools/grafik_w4/kaesemann.py neu bauen.
Ausgelassen: Nashorn schnarchen (nur Atmen, kein Sprung), Nebet ruehren (die drei Bilder sind die Rührbewegung
selbst), Modell lesen 1 → 2 (kleiner Wechsel).

Rohbilder: quellen/stufe_c/pl14_<fid>_<anim>_<ab>.png (Streifen aus 9 Bildern: Pose A wie hochgeladen, dann
Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B). Zellen bis 256 px wurden ganz hochgeladen, Max nur als gemeinsamer
Umriss beider Posen mit 4 px Rand; die Lage kommt über Bild 0 zurück.
Aufruf: python3 tools/nacharbeit/gesten14_pixellab.py [fid ...]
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
sys.path.insert(0, str(R / "tools" / "grafik_w4"))
import kaesemann as K  # noqa: E402  (umhang, maske)

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
BASIS = "f5429588"   # main vor P14: daraus kommen die alten Folgen
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("modell_0815", "lesen"): [(0, 1)],
    ("modell_0815", "verbeugen"): [(0, 1), (1, 2)],
    ("moderwort_kochloeffel", "zaubern"): [(0, 1)],
    ("morphaeus", "brille_hochschieben"): [(0, 1), (1, 2)],
    ("morphaeus", "haende_falten"): [(0, 1), (1, 2)],
    ("morphaeus", "schulterzucken"): [(0, 1), (1, 2)],
    ("mutter", "erschrocken"): [(0, 1)],
    ("nebet", "abschmecken"): [(0, 1), (1, 2)],
    ("nebet", "probieren"): [(0, 1), (1, 2)],
    ("max_kaesemann", "tasche"): [(0, 1), (1, 2)],
}
MAX_POSEN = {"tasche"}   # Käsemann-Gesten, deren Zwischenbilder aus Max' Posen kommen (Rohbild pl14_max_<anim>)
ZWISCHEN = {   # höchstens so viele Zwischenbilder je Wechsel
    ("nebet", "abschmecken"): 2,   # Pose 1 ist schon ein Zwischenbild, das Abschmecken bleibt flott
    ("nebet", "probieren"): 2,
}
AUSLASSEN = {   # (fid, anim, von, nach): PixelLab-Bilder (1–8), die nicht genommen werden
    ("nebet", "probieren", 0, 1): {2, 3, 7},   # dunkle Flecken an Hüfte, Mund und Schürze
    ("nebet", "probieren", 1, 2): {1, 2},   # zweite Kelle als brauner Fleck am Hals
}
UNTERKOERPER = {   # (fid, anim): ab dieser Zeile kommt alles aus der näheren gezeichneten Pose (PixelLab kritzelte
    # dunkle Striche und Flecken auf Nebets Schürze; Rock und Beine bewegen sich in der Geste nicht)
    ("nebet", "probieren"): 101,
    ("moderwort_kochloeffel", "zaubern"): (140, 126),   # nur das Gewand links vom Löffel
}
STOFF_WIE_POSE = {   # (fid, anim): (Farben, Zeile ab, Spalte bis): wo Bild und nähere Pose dort Stoff zeigen, gilt die
    # Pose (Moderwort: PixelLab schattierte das Gewand in jedem Bild anders und malte Hautfarbe auf den Rücken)
    ("moderwort_kochloeffel", "zaubern"): ({(118, 66, 122), (158, 98, 162), (62, 39, 49), (24, 20, 37)}, 45, 126),
}
RUECKEN = {("moderwort_kochloeffel", "zaubern"): ({(186, 200, 175), (150, 159, 145), (158, 98, 162)}, (118, 66, 122), 60, 98)}
GLAETTEN = {("moderwort_kochloeffel", "zaubern")}   # einzelne fremdfarbige Pixel im Gewand (Sprenkel nach der Palette)
WEGLASSEN = {}
ERSATZ = {}
NUR_BILDER = {}
FLECKEN = {}
UMKEHR = {}
AUGE = {   # (anim, Bild im Käsemann-Blatt): Auge (y, x) von Hand; die Nasenspitze als Anker lag in diesen
    # PixelLab-Köpfen bis 10 px daneben (Maske am Kinn), der Kopf steht aber fast still wie in Pose 0 bis 2
    ("tasche", 3): (40, 205),
    ("tasche", 4): (42, 206), ("tasche", 5): (42, 206), ("tasche", 6): (42, 206),
    ("tasche", 7): (43, 206), ("tasche", 8): (43, 206), ("tasche", 9): (43, 206), ("tasche", 10): (43, 206),
}
KRUMEN = {}
STIEL = {   # (fid, anim): Spalten x0–x1, Zeilen y0–y1 eines Stiels, der in allen Bildern gerade wie in Pose 0 stehen
    # soll (Modell 08/15: der Moppstiel hatte in den gezeichneten Verbeugeposen zwei Versätze über und unter der Faust)
    ("modell_0815", "verbeugen"): (118, 137, 60, 194),
}
BRILLE = {   # (fid, anim): (Quellbild, Zeilen y0–y1, Spalten x0–x1, Zielbilder): Brille auf der Stirn wie in der Quelle;
    # Morphäus hatte in der gezeichneten Schlusspose von haende_falten keine Brille, PixelLab ließ sie ausblenden
    ("morphaeus", "haende_falten"): (0, 10, 21, 62, 86, [5, 6, 7, 1, 2]),
}
KOPF_AUS_STAND = {   # (fid, anim): Halszeile; Kopf aller Bilder aus dem Stand (Fable-Review R6-PR-207: Morphäus'
    # Kopf hatte beim Schulterzucken in den Posen 1/2 und den Zwischenbildern einen anderen Strich, ohne Brille)
    ("morphaeus", "schulterzucken"): (40, 48),   # (darüber nur Kopf, Halszeile)
}
KLEIDUNG = {(67, 89, 70), (220, 202, 177), (176, 144, 132), (210, 190, 167)}   # Morphäus: Rollkragen und Mantel
KOPF_AUS_POSE = {"tasche": (54, 178)}   # Käsemann-Geste: (Zeile, Spalte), darüber und rechts davon aus der näheren Pose
FUESSE_WIE_STAND = {"tasche": 176}   # Käsemann-Geste: ab dieser Zeile Beine und Schuhe aus dem Stand


def basis_anim(fid, an):
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    return d["animationen"][an]


def alte_folge(fid, an):
    """Folge vor P14 als (Pose, Schritte), aus BASIS gelesen, damit das Skript wiederholbar bleibt."""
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


def sprenkel_weg(c, runden=2):
    """Einzelne deckende Pixel, deren Farbe keiner der vier Nachbarn hat, bekommen die häufigste Nachbarfarbe.
    Umriss und Luft bleiben (nur Pixel mit vier deckenden Nachbarn)."""
    n = c.copy()
    for _ in range(runden):
        h, w = n.shape[:2]
        alt = n.copy()
        for y in range(1, h - 1):
            for x in range(1, w - 1):
                if alt[y, x, 3] == 0:
                    continue
                nb = [alt[y - 1, x], alt[y + 1, x], alt[y, x - 1], alt[y, x + 1]]
                if any(q[3] == 0 for q in nb) or any((q == alt[y, x]).all() for q in nb):
                    continue
                farben = [tuple(q) for q in nb]
                n[y, x] = max(set(farben), key=farben.count)
    return n


def zwischenbilder(fid, an, v, z, anfang, ende):
    """Rohstreifen: Bild 0 = Pose A wie hochgeladen, dann PixelLab-Bild 1 bis 8 (das letzte ≈ Pose B).
    Bild 0 legt die Lage fest; ist die Zelle inzwischen breiter oder die Figur verschoben (andere PRs),
    wandern die Zwischenbilder mit."""
    quelle, rueck = (an, f"{v}{z}"), False
    if (fid, an, v, z) in UMKEHR:
        quelle, rueck = UMKEHR[(fid, an, v, z)], True
    s = np.asarray(Image.open(QUELLEN / f"pl14_{'max' if an in MAX_POSEN else fid}_{quelle[0]}_{quelle[1]}.png").convert("RGBA"))
    w = s.shape[1] // 9
    rb = [s[:, i * w:(i + 1) * w].copy() for i in range(9)]
    weg = AUSLASSEN.get((fid, an, v, z), set())
    (x0, y0), (x1, y1) = ecke(rb[0]), ecke(ende if rueck else anfang)   # rückwärts: Bild 0 ist Pose B
    H, W = anfang.shape[:2]
    roh = [verschoben(c, x1 - x0, y1 - y0, W, H) for i, c in enumerate(rb[1:-1], 1) if i not in weg]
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
        c = auf_boden(c, unterste(a))
        c = loecher_fuellen(c, a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e, beide)
        if (fid, an, v, z) in FLECKEN:
            c = fleck_weg(c, *FLECKEN[(fid, an, v, z)])
        c = sc.krumen_weg(c, KRUMEN.get((fid, an, v, z), 4))
        if (fid, an) in UNTERKOERPER:
            y, x = UNTERKOERPER[(fid, an)] if isinstance(UNTERKOERPER[(fid, an)], tuple) else (UNTERKOERPER[(fid, an)], None)
            c[y:, :x] = (a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e)[y:, :x]
        if (fid, an) in STOFF_WIE_POSE:
            farben, y, x = STOFF_WIE_POSE[(fid, an)]
            p = a if umriss_abstand(c, a) <= umriss_abstand(c, e) else e
            st_c, st_p = np.zeros(c.shape[:2], bool), np.zeros(c.shape[:2], bool)
            for f in farben:
                st_c |= (c[..., 3] > 0) & np.all(c[..., :3] == f, axis=-1)
                st_p |= (p[..., 3] > 0) & np.all(p[..., :3] == f, axis=-1)
            beide = (c[..., 3] > 0) & st_p   # auch Hautfarbe und Glanz, die PixelLab auf den Gewandrand malte
            beide[:y] = False
            beide[:, x:] = False
            c[beide] = p[beide]
            if (fid, an) in RUECKEN:   # Rest am Rücken außerhalb der Pose: Haut- und Glanzfarbe werden Gewand
                fremd, ziel, ry, rx = RUECKEN[(fid, an)]
                r = np.zeros(c.shape[:2], bool)
                for f in fremd:
                    r |= (c[..., 3] > 0) & np.all(c[..., :3] == f, axis=-1)
                r[:ry] = False
                r[:, rx:] = False
                c[r, :3] = ziel
        if (fid, an) in GLAETTEN:
            c = sprenkel_weg(c)
        if min(umriss_abstand(c, a), umriss_abstand(c, e)) >= 0.12 * weit:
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
    aus_max = fid == "max_kaesemann" and an in MAX_POSEN
    posen = [(Bogen("max") if aus_max else b).get(an, i) for i in range(anzahl)]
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
    if aus_max:   # Umhang und Maske setzt kaesemann_dazu()
        return neu, folge
    sc.anhaengen(b, an, neu)
    a["folge"] = folge
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")
    return neu, folge


def stiel_gerade(fid, an):
    """Freistehende Stielstücke (schmale Läufe im Streifen, links Luft) entfernen und den Stiel aus Pose 0 dahinter
    neu setzen, nur wo das Bild durchsichtig ist (hinter Faust und Kopf)."""
    x0, x1, y0, y1 = STIEL[(fid, an)]
    b = Bogen(fid)
    a = b.anim(an)
    vorlage = b.get(an, 0)
    stiel = np.zeros(vorlage.shape[:2], bool)
    for y in range(y0, y1):
        stiel[y] = laeufe(vorlage[y, :, 3] > 0, x0, x1)
    for i in range(1, a["bilder"]):
        c = b.get(an, i)
        for y in range(y0, y1):
            c[y, laeufe(c[y, :, 3] > 0, x0, x1)] = 0
        frei = stiel & (c[..., 3] == 0)
        c[frei] = vorlage[frei]
        b.put(an, i, c)
    b.speichern()
    print(f"{fid} {an}: Stiel gerade wie Pose 0")


def brille_drauf(fid, an):
    q, y0, y1, x0, x1, ziele = BRILLE[(fid, an)]
    b = Bogen(fid)
    quelle = b.get(an, q)

    def vorn(c):   # vorderste Spalte des Kopfes (oberste 30 Zeilen) als Bezug
        return int(np.nonzero((c[:30, :, 3] > 0).any(0))[0].max())
    for i in ziele:
        c = b.get(an, i)
        dx = vorn(c) - vorn(quelle)
        c[y0:y1, x0 + dx:x1 + dx] = quelle[y0:y1, x0:x1]
        b.put(an, i, c)
    b.speichern()
    print(f"{fid} {an}: Brille aus Bild {q} in {ziele}")


def kopf_aus_stand(fid, an):
    nur_kopf, hals = KOPF_AUS_STAND[(fid, an)]
    b = Bogen(fid)
    stand = b.get("idle", 0)

    def kleidung(c):   # Kleiderfarben erst ab nur_kopf (darüber sind es Brillenglas oder Flecken)
        m = np.isin(c[..., 0].astype(int) * 65536 + c[..., 1].astype(int) * 256 + c[..., 2],
                    [r * 65536 + g * 256 + bl for r, g, bl in KLEIDUNG])
        m[:nur_kopf] = False
        return m

    def vorn(c):   # vorderste Spalte des Gesichts (oberste 30 Zeilen) als Bezug
        return int(np.nonzero((c[:30, :, 3] > 0).any(0))[0].max())
    kopf = (stand[..., 3] > 0) & ~kleidung(stand)
    kopf[hals:] = False
    for i in range(1, b.anim(an)["bilder"]):
        c = b.get(an, i)
        dx = vorn(c) - vorn(stand)
        alt = (c[..., 3] > 0) & ~kleidung(c)
        alt[hals:] = False
        alt[:, :max(0, int(np.nonzero(kopf.any(0))[0].min()) + dx - 2)] = False
        c[alt] = 0
        ys, xs = np.nonzero(kopf)
        c[ys, xs + dx] = stand[ys, xs]
        b.put(an, i, c)
    b.speichern()
    print(f"{fid} {an}: Kopf aus dem Stand")


def laeufe(zeile, x0, x1, breite=6):
    """Maske der schmalen, links freistehenden Läufe einer Zeile zwischen x0 und x1."""
    m = np.zeros(len(zeile), bool)
    x = x0
    while x < x1:
        if zeile[x] and not zeile[x - 1]:
            e = x
            while e < len(zeile) and zeile[e]:
                e += 1
            if e - x <= breite:
                m[x:e] = True
            x = e
        else:
            x += 1
    return m


def gesicht_anker(c, box):
    """Nasenspitze: die vorderste Hautstelle unter dem Haaransatz im Kopfbereich. Daran hängt das Auge fester als
    an Haar oder Stirn, deren Umriss PixelLab in jedem Bild anders legt."""
    oben, unten, links, rechts = box
    h = np.zeros(c.shape[:2], bool)
    h[oben + 4:unten + 8, max(0, links - 2):rechts + 8] = True
    h &= K.haut(c)
    if h.sum() < 20:
        return None
    lab, n = ndimage.label(h)
    h = lab == (int(np.argmax(ndimage.sum(h, lab, range(1, n + 1)))) + 1)   # nur das Gesicht, keine Hand davor
    ys, xs = np.nonzero(h)
    x = int(xs.max())
    return int(np.round(ys[xs >= x - 1].mean())), x


def auge_wie_pose(c, posen):
    """Augenstelle für ein Zwischenbild: Die Augensuche in kaesemann.py findet in PixelLab-Gesichtern oft die Braue
    oder das Haar (Maske auf der Stirn). Darum gilt die Lage des Auges zum Gesicht (Stirn oben, Nase vorn) aus der
    nächsten gezeichneten Pose, übertragen auf das Gesicht des Zwischenbilds."""
    k = K.kopf_von_max(c)
    anker = gesicht_anker(c, k[1]) if k else None
    if anker is None:
        return "keine"
    for p in sorted(posen, key=lambda p: umriss_abstand(c, p)):
        kp = K.kopf_von_max(p)
        p_anker = gesicht_anker(p, kp[1]) if kp else None
        auge = K.maske(p.copy(), p) if p_anker else None
        if auge:
            return (auge[0] - p_anker[0] + anker[0], auge[1] - p_anker[1] + anker[1])
    return None


def kaesemann_dazu(an, neu, folge):
    """Dieselben Zwischenbilder für den Käsemann: Umhang und Maske wie tools/grafik_w4/kaesemann.py main()."""
    b = Bogen("max_kaesemann")
    a = b.anim(an)
    anzahl = basis_anim("max_kaesemann", an)["bilder"]
    for i in range(anzahl, a["bilder"]):
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    posen = [Bogen("max").get(an, i) for i in range(anzahl)]
    kposen = [b.get(an, i) for i in range(anzahl)]
    kopf = KOPF_AUS_POSE.get(an)
    zellen = []
    for j, c in enumerate(neu):
        k = c.copy()
        K.umhang(k, 0)
        if kopf:   # Kopf mit Maske aus der näheren gezeichneten Käsemann-Pose, die Maske springt sonst
            y, x = kopf
            p = min(range(anzahl), key=lambda i: umriss_abstand(c, posen[i]))
            k[:y, x:] = kposen[p][:y, x:]
        else:
            K.maske(k, c, AUGE.get((an, anzahl + j)) or auge_wie_pose(c, posen))
        zellen.append(k)
    sc.anhaengen(b, an, zellen)
    if an in FUESSE_WIE_STAND:   # Schuhe aller Gestenbilder wie im Stand (die Posen haben andere Sohlenfarben)
        y = FUESSE_WIE_STAND[an]
        stand = b.get("idle", 0)
        for i in range(a["bilder"]):
            c = b.get(an, i)
            c[y:] = stand[y:]
            b.put(an, i, c)
    a["folge"] = list(folge)
    b.speichern()
    print(f"max_kaesemann {an}: {len(zellen)} Zwischenbilder wie Max")


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            neu, folge = bauen(fid, an)
            if (fid, an) in BRILLE:
                brille_drauf(fid, an)
            if (fid, an) in KOPF_AUS_STAND:
                kopf_aus_stand(fid, an)
            if (fid, an) in STIEL:
                stiel_gerade(fid, an)
            if fid == "max_kaesemann" and an in MAX_POSEN:
                kaesemann_dazu(an, neu, folge)
