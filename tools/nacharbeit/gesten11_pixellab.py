"""Paket P11 (21.12.2026): kurze Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 171–183, Weg C).

Wie gesten7–10_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: Löwe schnauben; Maklerin notieren; Max hinknien_tasse (seit 23.12. ganz aus dem Stand, siehe HOCKE unten).
Max' übrige Gesten im Stehen baut seit 23.12. max_gesten11_baukasten.py (Rückmeldung Sebastian 22.12.: die alten
gezeichneten Posen passten nicht zum Stand); die Rohstreifen pl11_max_* der ersten Runde bleiben als Beleg liegen.
Leonidas pfeife_drehen kommt aus PR 168 (Entscheidung Sebastian 24.12., Fassungswahl der Animationsprüfung); die
Rohstreifen pl11_leonidas_* und aufhellen() bleiben hier nur als Beleg, HAUT ist leer.
Ausgelassen bzw. hart gelassen (im Spieltempo geprüft):
- Löwe augen_rollen: nur die Augen wechseln, der Umriss bleibt gleich; PixelLab rollte die Augen über die Endpose
  hinaus nach oben und zurück, das wirkte unruhiger als der harte Wechsel.
- Maklerin notieren 1 → 3: beide Posen schreiben (Umrissabstand 8 px), der Wechsel ist nur der Stift.
Zweite Läufe (seed 4711): Maklerin 2 → 0 (schrieb im ersten Lauf zwischendurch wieder), Max kaugummi 0 → 1 (Gesicht
wurde zum hautfarbenen Klumpen), Löwe schnauben (zwei Schwänze, Maul offen).

Rohbilder: quellen/stufe_c/pl11_<fid>_<anim>_<ab>.png (Streifen aus 9 Bildern: Pose A wie hochgeladen, dann
Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B).
Aufruf: python3 tools/nacharbeit/gesten11_pixellab.py [fid ...], danach max_gesten11_baukasten.py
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
BASIS = "f5429588"   # main vor P11: daraus kommen die alten Folgen
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("loewe", "schnauben"): [(0, 1)],
    ("maklerin", "notieren"): [(0, 1), (3, 2), (2, 0)],
}
WEGLASSEN = {}
HAUT = {}   # gezeichnete Posen mit zu dunkler Haut (Rückmeldung 22.12., Nr. 171)
# Maklerin notieren: Schreibposen 1 und 3 hielten das Klemmbrett kleiner und flacher als Pose 0 (Fable-Review
# R6-PR-409, „Klemmbrett schrumpft“). Pose 1 ist mit PixelLab inpaint_image neu gezeichnet (Hände und Brett, Rest
# pixelgleich), Pose 3 übernimmt sie; die Übergänge 0 → 1 und 3 → 2 sind danach neu erzeugt.
POSE_NEU = {("maklerin", "notieren"): {1: "pl11_maklerin_notieren_pose1_inpaint.png",
                                       3: "pl11_maklerin_notieren_pose1_inpaint.png"}}
HELL, MITTEL, DUNKEL = (228, 166, 114), (184, 111, 80), (115, 62, 57)   # Leonidas' Haut im Stand
ERSATZ = {}
NUR_BILDER = {}
FLECKEN = {}
KRUMEN = {}


def basis_anim(fid, an):
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    return d["animationen"][an]


def alte_folge(fid, an):
    """Folge vor P11 als (Pose, Schritte), aus BASIS gelesen, damit das Skript wiederholbar bleibt."""
    lauf = []
    for p in basis_anim(fid, an)["folge"]:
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


def ist(c, f):
    return (c[..., 3] > 0) & np.all(c[..., :3] == f, -1)


def aufhellen(c):
    """Leonidas' Haut wie im Stand: dunkle Schattierung innerhalb der Haut wird Mittelton, in jeder Zeile wird der
    rechte Teil (45 %) eines Hautlaufs hell (Licht von vorn rechts)."""
    c = c.copy()
    m = ist(c, MITTEL)
    nb = ndimage.convolve(m.astype(int), np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), mode="constant")
    c[ist(c, DUNKEL) & (nb >= 2), :3] = MITTEL
    lab, n = ndimage.label(ist(c, MITTEL), structure=[[0, 0, 0], [1, 1, 1], [0, 0, 0]])
    for i, (ys, xs) in enumerate(ndimage.find_objects(lab), 1):
        breite = xs.stop - xs.start
        if breite < 4:
            continue
        x0 = xs.start + int(breite * 0.55)
        teil = c[ys, x0:xs.stop]
        teil[lab[ys, x0:xs.stop] == i, :3] = HELL
    return c


def basis_zelle(fid, an, i):
    """Zelle i der Animation aus dem Stand BASIS (damit das Aufhellen wiederholbar bleibt)."""
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    png = subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/grafik/figuren/{fid}.png"],
                         capture_output=True, check=True).stdout
    im = np.asarray(Image.open(__import__("io").BytesIO(png)).convert("RGBA"))
    w, h = d["bild"]
    k = d["animationen"][an]["von"] + i
    sp = d.get("spalten", im.shape[1] // w)
    return im[k // sp * h:(k // sp + 1) * h, k % sp * w:(k % sp + 1) * w].copy()


def zwischenbilder(fid, an, v, z, anfang, ende):
    """Rohstreifen: Bild 0 = Pose A wie hochgeladen, dann PixelLab-Bild 1 bis 8 (das letzte ≈ Pose B).
    Bild 0 legt die Lage fest; ist die Zelle inzwischen breiter oder die Figur verschoben (andere PRs),
    wandern die Zwischenbilder mit."""
    s = np.asarray(Image.open(QUELLEN / f"pl11_{fid}_{an}_{v}{z}.png").convert("RGBA"))
    w = s.shape[1] // 9
    rb = [s[:, i * w:(i + 1) * w].copy() for i in range(9)]
    (x0, y0), (x1, y1) = ecke(rb[0]), ecke(anfang)
    H, W = anfang.shape[:2]
    roh = [verschoben(c, x1 - x0, y1 - y0, W, H) for c in rb[1:-1]]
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
        if min(umriss_abstand(c, a), umriss_abstand(c, e)) >= 0.12 * weit:
            aus.append(c)
    if len(aus) > MAX_ZWISCHEN:
        # Nach Fortschritt der Bewegung auswählen, nicht nach Bildnummer: PixelLab macht die Bewegung oft in zwei,
        # drei Bildern und zeichnet danach fast die Endpose; gleichmäßig nach Nummer verlöre das Mittelbild.
        t = [umriss_abstand(c, a) / max(1, umriss_abstand(c, a) + umriss_abstand(c, e)) for c in aus]
        wahl = []
        for ziel in np.linspace(0, 1, MAX_ZWISCHEN + 2)[1:-1]:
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
    for i in HAUT.get((fid, an), []):
        b.put(an, i, aufhellen(basis_zelle(fid, an, i)))
    for i, datei in POSE_NEU.get((fid, an), {}).items():
        b.put(an, i, np.asarray(Image.open(QUELLEN / datei).convert("RGBA")))
    posen = [b.get(an, i) for i in range(anzahl)]
    alt = alte_folge(fid, an)
    neu, idx = [], {}
    for v, z in ROHBILDER[(fid, an)]:
        bilder = zwischenbilder(fid, an, v, z, posen[v], posen[z])
        if (fid, an) in HAUT:
            bilder = [aufhellen(c) for c in bilder]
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


# Hinknien (180), zweite Runde 23.12.: ganz aus dem Stand gezeichnet. PixelLab bekam nur den Stand (106 × 200 ab
# x 153) ohne Endbild und malte 12 Bilder: in die Hocke, Tasse greifen, hochnehmen. Die alten gezeichneten Posen
# (längere Jeans, blaue Sohlen, kleiner) fallen weg. Die Tasse am Boden (Bild 1–3) ist entfernt, Bild 3 (Hand auf
# der Tasse) fällt weg; zurück läuft dieselbe Folge rückwärts.
HOCKE = dict(datei="pl11_max_hinknien_tasse_aus_stand.png", x=153, breite=106, bilder=[1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12],
             halt=8, ms=80)


def hinknien_aus_stand():
    b = Bogen("max")
    an = "hinknien_tasse"
    a = b.anim(an)
    stand = b.get("idle", 0)
    roh = np.asarray(Image.open(QUELLEN / HOCKE["datei"]).convert("RGBA"))
    pal = palette_von(stand)
    boden = unterste(stand)
    neu = [stand]
    for i in HOCKE["bilder"]:
        c = np.zeros((b.H, b.W, 4), np.uint8)
        c[:, HOCKE["x"]:HOCKE["x"] + HOCKE["breite"]] = roh[:, i * HOCKE["breite"]:(i + 1) * HOCKE["breite"]]
        c = auf_palette(c, pal)
        lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
        if n > 1:   # nur Max behalten (Tasse am Boden und Krümel weg)
            groesse = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
            c[(lab != 1 + int(np.argmax(groesse)))] = 0
        neu.append(auf_boden(c, boden))
    for i in range(a["bilder"]):
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = 0
    sc.anhaengen(b, an, neu)
    k = len(neu) - 1
    a["folge"] = [0, 0] + list(range(1, k + 1)) + [k] * HOCKE["halt"] + list(range(k - 1, 0, -1)) + [0, 0]
    a["ms"] = HOCKE["ms"]
    b.speichern()
    print(f"max {an}: {len(neu)} Bilder, Folge {len(a['folge'])} × {a['ms']} ms")


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
    if len(sys.argv) < 2 or "max" in sys.argv[1:]:
        hinknien_aus_stand()
