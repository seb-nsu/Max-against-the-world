"""Paket P10 (21.12.2026): kurze Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 160–170, Weg C).

Wie gesten7/8/9_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Umgesetzt: Hieron bart_streichen; Huhn plustern; Kalle fluestern, lachen, tippen; Klon umsehen;
Kommissar seufzen, taste_geben.
Ausgelassen (im Spieltempo geprüft):
- Herr Vier kopf_schuetteln: Kopfschütteln lebt vom schnellen harten Wechsel (100 ms, Umrissabstand 75–455 px).
- Hieron finger_trommeln: Trommeln zwischen Bild 1 und 2 soll hart sein; 0 → 2 ist nur andere Schattierung
  bei gleicher Armhaltung, Zwischenbilder würden nur flimmern.
- Hofkater schwanz_zucken: Zucken soll ruckartig sein (49–132 px); den Sprung Stand → Sitzen löst PR 148.
- Kalle lachen 1 → 2: der Lachausbruch bleibt hart. Erster Lauf beugte ihn weit vor und sprang im letzten Bild
  hoch, der zweite (aufrecht, seed 4711) verzerrte das Gesicht und schob den Laptop; beide verworfen.

Nachtrag 22.12. (Sebastian): Kommissar taste_geben Pose 1 neu zusammengesetzt (Buch bleibt in der vorderen Hand),
Übergänge 0 → 1 und 1 → 2 dazu neu erzeugt; Zigarrenbraun nur noch an der Zigarre, damit das Notizbuch in allen
Zwischenbildern von seufzen und taste_geben dunkel bleibt.

Nachtrag 23.12. (Fable-Review R6-PR-203): Kommissar seufzen und taste_geben bekommen in jeder Zelle den Kopf des
Stands (Zigarre, grauer Schnurrbart). Der „Stift“ aus dem Befund ist der erhobene Zeigefinger des Stands (hautfarben,
1 px breit); er steht in allen Posen mit erhobener Hand, ein Stift existiert nicht.

Rohbilder: quellen/stufe_c/pl10_<fid>_<anim>_<ab>.png (Streifen aus 9 Bildern: Pose A wie hochgeladen, dann
Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B).
Aufruf: python3 tools/nacharbeit/gesten10_pixellab.py [fid ...]
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import io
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
BASIS = "f5429588"   # main vor P10: daraus kommen die alten Folgen
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("hieron", "bart_streichen"): [(0, 2)],
    ("huhn", "plustern"): [(0, 1), (1, 2)],
    ("kalle", "fluestern"): [(0, 1), (1, 2)],
    ("kalle", "lachen"): [(0, 1)],
    ("kalle", "tippen"): [(0, 1), (1, 2)],
    ("klon", "umsehen"): [(0, 1)],
    ("kommissar", "seufzen"): [(0, 1)],
    ("kommissar", "taste_geben"): [(0, 1), (1, 2), (2, 0)],
}
# Posen, die aus der Folge fallen (ihre Schritte gehen an die nächste Pose): Hieron Bild 1 ist dieselbe
# Armhaltung wie Bild 0, nur anders schattiert; der Übergang 0 → 2 ersetzt beide Wechsel.
WEGLASSEN = {("hieron", "bart_streichen"): {1}}
ERSATZ = {}
NUR_BILDER = {}
# Farben, die in den Zwischenbildern nur in einem Kasten vorkommen dürfen: Kommissar-Zigarre. PixelLab malte das
# Notizbuch in Zigarrenbraun, das wirkte heller als das gezeichnete Buch (Sebastian 22.12.). Außerhalb des Kastens
# wird auf die übrige Palette abgebildet, das Braun landet dann beim dunklen Buchton.
NUR_IM_KASTEN = {"kommissar": ([(74, 46, 26), (110, 69, 41), (216, 73, 46)], (56, 24, 82, 40))}
FLECKEN = {}
KRUMEN = {("kommissar", "taste_geben", 0, 1): 10}   # Aschefleck am Kinn, wenn die Zigarre verschwindet


def basis_anim(fid, an):
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    return d["animationen"][an]


def alte_folge(fid, an):
    """Folge vor P10 als (Pose, Schritte), aus BASIS gelesen, damit das Skript wiederholbar bleibt."""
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


def _naechste(rgb, pal):
    idx = np.empty(len(rgb), int)
    for s in range(0, len(rgb), 4096):   # stückweise, sonst wird die Abstandsmatrix groß
        d = ((rgb[s:s + 4096, None, :] - pal[None]) ** 2).sum(-1)
        idx[s:s + 4096] = d.argmin(1)
    return pal[idx]


def auf_palette(c, pal, kasten=None):
    """kasten = (Farben, (x0, y0, x1, y1)): diese Farben gibt es nur im Kasten, außerhalb die übrige Palette."""
    n = c.copy()
    a = n[..., 3] > 127
    n[a, :3] = _naechste(n[a][:, :3].astype(int), pal)
    if kasten:
        farben, (x0, y0, x1, y1) = kasten
        aus = a.copy()
        aus[y0:y1, x0:x1] = False
        rest = np.array([f for f in pal.tolist() if tuple(f) not in farben])
        n[aus, :3] = _naechste(c[aus][:, :3].astype(int), rest)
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


def zwischenbilder(fid, an, v, z, anfang, ende):
    """Rohstreifen: Bild 0 = Pose A wie hochgeladen, dann PixelLab-Bild 1 bis 8 (das letzte ≈ Pose B).
    Bild 0 legt die Lage fest; ist die Zelle inzwischen breiter oder die Figur verschoben (andere PRs),
    wandern die Zwischenbilder mit."""
    s = np.asarray(Image.open(QUELLEN / f"pl10_{fid}_{an}_{v}{z}.png").convert("RGBA"))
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
        c = auf_palette(c, pal, NUR_IM_KASTEN.get(fid))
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


def basis_pose(fid, an, i):
    """Gezeichnete Pose aus BASIS (für Korrekturen, damit das Skript wiederholbar bleibt)."""
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    png = subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/grafik/figuren/{fid}.png"],
                         capture_output=True, check=True).stdout
    im = np.asarray(Image.open(io.BytesIO(png)).convert("RGBA"))
    W, H = d["bild"]
    sp = d.get("spalten", im.shape[1] // W)
    k = d["animationen"][an]["von"] + i
    return im[(k // sp) * H:(k // sp + 1) * H, (k % sp) * W:(k % sp + 1) * W].copy()


def kommissar_taste_pose1():
    """Sebastian 22.12.: In Pose 1 hielt die hintere Hand das Notizbuch (hell gezeichnet) und die vordere die Taste,
    in Pose 0 und 2 ist es umgekehrt. Neu: Pose 2 als Grundlage (vordere Hand mit dunklem Buch an der Hüfte), ihr
    ausgestreckter hinterer Arm weg, dafür der erhobene Unterarm mit Taste aus Pose 1 hinter dem Mantel."""
    p1, p2 = basis_pose("kommissar", "taste_geben", 1), basis_pose("kommissar", "taste_geben", 2)
    n = p2.copy()
    n[64:88, 69:] = 0
    arm = np.zeros(n.shape[:2], bool)
    arm[38:80, 58:] = True
    arm &= (p1[..., 3] > 0) & (n[..., 3] == 0)
    n[arm] = p1[arm]
    return n


POSE_NEU = {("kommissar", "taste_geben", 1): kommissar_taste_pose1}

# Fable-Review 23.12. (R6-PR-203): In seufzen und taste_geben fehlte die Zigarre und der Schnurrbart war dunkelbraun.
# Der Kopf des Stands (mit Zigarre und grauem Schnurrbart) kommt in jede Zelle, ausgerichtet an Schädeldach und
# Hinterkopf; alte Kopfreste, Zigarrenstücke und Kragenzacken vor dem Hals fallen weg.
KOPF_AUS_STAND = {("kommissar", "seufzen"), ("kommissar", "taste_geben")}
ZIGARRE = [(74, 46, 26), (110, 69, 41), (216, 73, 46)]


def _oben(c):
    return np.nonzero((c[..., 3] > 0).any(1))[0][0]


def _hinten(c, y):
    return np.nonzero(c[y:y + 4, :, 3].any(0))[0].min()


def kopf_aus_stand(c, st):
    H, W = st.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    ty = _oben(st)
    tx = _hinten(st, ty + 12)
    maske = (st[..., 3] > 0) & ((yy < 30) | ((yy < 40) & (xx >= 47))) & (xx >= 36)
    kante = {y: np.nonzero(st[y, :66, 3])[0].max() for y in range(ty + 22, ty + 47)}
    y = _oben(c)
    x = _hinten(c, y + 12)
    dx, dy = x - tx, y - ty
    ys, xs = np.nonzero(maske)
    ys2, xs2 = ys + dy, xs + dx
    ok = (ys2 >= 0) & (ys2 < H) & (xs2 >= 0) & (xs2 < W)
    m = np.zeros((H, W), bool)
    m[ys2[ok], xs2[ok]] = True
    n = c.copy()
    n[(c[..., 3] > 0) & (yy < y + 28) & (xx >= x - 2) & (xx <= x + 40) & ~m] = 0
    n[ys2[ok], xs2[ok]] = st[ys[ok], xs[ok]]
    zig = np.zeros((H, W), bool)
    for z in ZIGARRE:
        zig |= (n[..., :3] == z).all(-1)
    n[zig & ~m] = 0
    for y0, k in kante.items():
        r = y0 + dy
        if 0 <= r < H:
            sel = np.zeros(W, bool)
            sel[k + dx + 2:k + dx + 2 + (9 if y0 < ty + 40 else 6)] = True
            n[r, sel & ~m[r]] = 0
    lab, anz = ndimage.label(n[..., 3] > 0)
    for i in range(1, anz + 1):
        s = lab == i
        if s.sum() < 12:
            n[s] = 0
    return n


def bauen(fid, an):
    b = Bogen(fid)
    a = b.anim(an)
    anzahl = basis_anim(fid, an)["bilder"]
    for i in range(anzahl, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = anzahl
    for (f, n, i), neu_pose in POSE_NEU.items():
        if (f, n) == (fid, an):
            b.put(an, i, neu_pose())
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
    if (fid, an) in KOPF_AUS_STAND:
        st = b.get("idle", 0)
        for i in range(anzahl):
            b.put(an, i, kopf_aus_stand(b.get(an, i), st))
        neu = [kopf_aus_stand(c, st) for c in neu]
    sc.anhaengen(b, an, neu)
    a["folge"] = folge
    b.speichern()
    print(f"{fid} {an}: {len(neu)} Zwischenbilder, Folge {len(folge)} Schritte à {a['ms']} ms (vorher "
          f"{sum(n for _, n in alt)})")


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, an)
