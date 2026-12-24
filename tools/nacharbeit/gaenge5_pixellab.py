"""Paket P5 (21.12.2026): zehn Gänge neu aus Meshy-Clips mit PixelLab (liste.md Nr. 104–108, 110–114, Weg B).

Weg B: Die Winkel des Meshy-Clips aus tools/lauf_rig/figuren/<fid>/konfig.json (Zyklus, ohne neue Meshy-Credits)
werden in 12 Skelette (COCO-18) für den gemalten Stand umgerechnet; PixelLab (animate_with_skeleton_v3, Seitenansicht,
Blick nach Osten) zeichnet den Stand in diese Posen. Die zwölf Rohbilder je Figur liegen unverändert in
quellen/stufe_c/pl5_<fid>_walk.png (ein Streifen, Zellgröße wie der Bogen). Wie beim Humbert-Test (Sebastian
21.12.: 8 Bilder „etwas zu schnell“, 12 Bilder „sieht gut aus“) haben alle Gänge 12 Bilder.

Nachbesserung 23.12. (Sebastian 22.12.: Goblin/Alwin Schrittfolge unklar, Grimmzahn rutscht und zieht den linken Fuß
nach; der Wirt ist Humbert): Grimmzahn, Humbert, Goblin 2 und Alwin kommen nicht mehr aus den Meshy-Winkeln, sondern aus einem gleichmäßigen
Skelett (tools/nacharbeit/gang_skelett.py): Standfuß wandert gleichmäßig nach hinten, beide Beine gleich, um einen
halben Zyklus versetzt. Alwin Bild 10–11 aus einem zweiten Lauf (Seed 7), im ersten war der Rocksaum braun.

Fable-Review 23.12. (docs/review/2026-12-23, Kap. 4.4): R6-PR-110 Alwin, Goblin 2, Grimmzahn und Humbert waren im
Gang 2–6 px kleiner als im Stand → auf Standhöhe gestreckt (strecken). R6-PR-108 Kommissar: Kopf und Hände in
mehreren Bildern ohne Umriss → aus dem Stand. R6-PR-105 Fährmann: Gang im anderen Strich als der Stand → neu aus dem
gleichmäßigen Skelett (S=44, Vorlage Stand mit Nase aus PR 155), alles bis zum Kittelsaum aus dem Stand
(faehrmann_stand).

Das Skript liest die Bögen aus dem Arbeitsstand (nicht aus einem festen Commit), ersetzt nur die Animation „walk“
und ist wiederholbar: Ändert ein anderer Zweig dieselben Bögen, nach dem Merge einfach neu laufen lassen.

Nacharbeit je Bild:
- auf den Boden: unterste Zeile wie im Stand (PixelLab lässt den Standfuß teils 1–3 px schweben)
- lose Krümel (< 4 px) weg, kleine Löcher zu, Lücke zwischen den Beinen mit Kontur (luecken)
- Grimmzahn: Schild pixelgenau aus dem Stand (PixelLab streute rote, grüne und blaue Pixel in Schrift und Rand),
  helle Schildfarbe an den Stiefeln weg (hell_weg)
- Goblin 2: helle Sohlenkante (Farbe des Hemds) und grüne Pixel in den untersten 30 Zeilen werden Umriss, 1-px-Spalt zu
- Fährmann: Hut, Kopf, Bart, Rumpf, Arme, Stab oben und Kittel bis zum Saum aus dem Stand mit Nase aus PR 155,
  Gangbeine mit Standkontur, gehobenes Knie sauber (faehrmann_stand); Stab 3 px angehoben (stab_heben)
- Kommissar: Kopf, Zigarre und Hände aus dem Stand
- Alwin, Goblin 2, Grimmzahn, Humbert: Oberschenkel gestreckt, höchstes Gangbild so hoch wie der Stand
- Toadi: Bild 6 hatte grüne Pixel an den Händen, Hände aus Bild 5

Tempo: ms so, dass schritt_px / Zyklusdauer zum walk_speed der Figur passt (tools/schritt.py --pruefen, 15 %).
Danach: python3 tools/schritt.py, python3 tools/alles_pruefen.py --erzeugen
Aufruf: python3 tools/nacharbeit/gaenge5_pixellab.py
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
UMRISS_G2 = (38, 43, 68)

# fid: ms je Bild (12 Bilder). Begründung je Figur: walk_speed (character_*.tscn) bzw. Skripttempo
MS = {
    "kommissar": 62,       # walk_speed 120, schritt_px 90
    "humbert": 44,         # walk_speed 180, schritt_px 96 (laufen_zu 100 im Keller: Beinfaktor 0,6)
    "rotkaeppchen": 55,    # läuft nur per laufen_zu 110 (Dorfplatz), schritt_px 72
    "toadi": 60,           # walk_speed 180, schritt_px 108, rennt (laufen_zu 150 im Thronsaal: Beinfaktor 0,83)
    "zeldina_finale": 78,  # Finale: laufen_zu 90, schritt_px 84
    "alwin": 33,           # walk_speed 180, schritt_px 72
    "faehrmann": 50,       # walk_speed 120, schritt_px 104
    "goblin_2": 44,        # walk_speed 90, schritt_px 48
    "gollo": 45,           # walk_speed 115, schritt_px 62
    "grimmzahn": 50,       # walk_speed 100, schritt_px 60
}
# Bilder, die wegfallen (0-basiert). Alwin hatte bis 23.12. 11 Bilder (Bild 11 verschmiert); der neue Gang hat 12.
WEG = {}


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def rohbilder(fid, w):
    s = np.asarray(Image.open(QUELLEN / f"pl5_{fid}_walk.png").convert("RGBA"))
    return [s[:, i * w:(i + 1) * w].copy() for i in range(s.shape[1] // w)]


def unterste(c):
    return np.nonzero((c[..., 3] > 0).any(1))[0][-1]


def auf_boden(c, boden):
    dy = boden - unterste(c)
    if dy <= 0:
        return c
    n = np.zeros_like(c)
    n[dy:] = c[:-dy]
    return n


def teil_aus(c, quelle, box, such=(4, 8)):
    """Starres Teil (Schild, Hände) aus quelle übernehmen; Versatz per Vergleich der Masken."""
    x0, y0, x1, y1 = box
    q = quelle[y0:y1, x0:x1]
    qm = q[..., 3] > 0
    best = None
    for dy in range(-such[1], such[1] + 1):
        for dx in range(-such[0], such[0] + 1):
            if y0 + dy < 0 or x0 + dx < 0 or y1 + dy > c.shape[0] or x1 + dx > c.shape[1]:
                continue
            fm = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx, 3] > 0
            wert = (fm & qm).sum() / max(1, (fm | qm).sum())
            if best is None or wert > best[0]:
                best = (wert, dx, dy)
    _, dx, dy = best
    n = c.copy()
    f = n[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
    f[..., 3] = 0
    f[qm] = q[qm]
    return n


def goblin_sohle(c, unten=30):
    n = c.copy()
    y0 = n.shape[0] - unten
    for f in ((90, 105, 136), (139, 155, 180), (62, 137, 72), (38, 92, 66)):
        m = sc.farbe(n, f)
        m[:y0] = False
        n[m, :3] = UMRISS_G2
    a = n[..., 3] > 0
    spalt = np.zeros_like(a)
    spalt[1:-1] |= a[:-2] & a[2:]
    spalt[:, 1:-1] |= a[:, :-2] & a[:, 2:]
    spalt &= ~a
    spalt[:y0] = False
    n[spalt] = (*UMRISS_G2, 255)
    return n


def stab_heben(c, hoch=3):
    """Fährmann: Der Stab hängt fest an der Hand und schliff im Gang am Boden entlang (er stand im Stand auf dem
    Boden). Im Gang wird er getragen: unterste Zeilen des Stabs weg, unten ein dunkler Abschluss. Stab = schmale
    Säule rechts der Füße (x 93–101); berührt dort ein Fuß den Stab, bleibt das Bild wie es ist."""
    n = c.copy()
    unten = unterste(n)
    a = n[..., 3] > 0
    zeilen = a[unten - hoch + 1:unten + 1]
    if not zeilen[:, 96].all():
        return n
    x0, x1 = 96, 97
    while x0 > 0 and zeilen[:, x0 - 1].any():
        x0 -= 1
    while zeilen[:, x1].any():
        x1 += 1
    if x1 - x0 > 7:   # breiter als der Stab: ein Fuß steht daneben
        return n
    n[unten - hoch + 1:unten + 1, x0:x1] = 0
    kante = n[unten - hoch, x0:x1]
    kante[kante[:, 3] > 0] = (24, 20, 37, 255)
    return n


def luecken(c):
    """Eingeschlossene Lücken im Unterkörper (tools/lauf_rig/beine_pruefen.py): bis 6 px sind fehlende Pixel im Stoff
    und werden mit der häufigsten Nachbarfarbe gefüllt; größere sind die Lücke zwischen den Beinen, deren Rand bekommt
    die Konturfarbe (PixelLab ließ die Innenkanten der Beine ohne Kontur)."""
    n = c.copy()
    m = n[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    loch = ndimage.binary_fill_holes(m) & ~m
    loch[:ys[0] + (ys[-1] - ys[0]) // 2] = False
    kreuz = ndimage.generate_binary_structure(2, 1)
    aussen = ndimage.binary_dilation(~ndimage.binary_fill_holes(m), kreuz) & m
    farben, zahl = np.unique(n[aussen][:, :3], axis=0, return_counts=True)
    kontur = (*farben[zahl.argmax()], 255)
    lab, k = ndimage.label(loch, kreuz)
    for j in range(1, k + 1):
        teil = lab == j
        rand = ndimage.binary_dilation(teil, kreuz) & m
        if teil.sum() <= 6:
            px, anz = np.unique(n[rand], axis=0, return_counts=True)
            n[teil] = px[anz.argmax()]
        else:
            n[rand] = kontur
    return n


def hell_weg(c, ab=120):
    """Grimmzahn: PixelLab setzte Schildfarbe (hell, z. B. 214,198,160) als Flecken an die Stiefel. Unterhalb der Zeile
    ab wird jedes helle Pixel zur häufigsten dunkleren Nachbarfarbe; ohne solche Nachbarn wird es durchsichtig."""
    n = c.copy()
    for _ in range(4):
        g = n.astype(int)
        hell = (g[..., :3].sum(-1) > 480) & (n[..., 3] > 0)
        hell[:ab] = False
        if not hell.any():
            break
        for y, x in zip(*np.nonzero(hell)):
            nb = [tuple(n[yy, xx]) for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2)
                  if 0 <= yy < n.shape[0] and 0 <= xx < n.shape[1] and n[yy, xx, 3] > 0
                  and int(n[yy, xx, :3].astype(int).sum()) <= 480]
            if nb:
                n[y, x] = max(set(nb), key=nb.count)
            elif not any(n[yy, xx, 3] > 0 for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2)
                         if (yy, xx) != (y, x) and 0 <= yy < n.shape[0] and 0 <= xx < n.shape[1]):
                n[y, x] = 0
    return n


def gruen_weg(c, ersatz):
    """Toadi: grüne Pixel (nicht in Toadis Farben) durch dieselbe Stelle aus dem Nachbarbild ersetzen."""
    g = c.astype(int)
    m = (g[..., 1] > g[..., 0] + 20) & (g[..., 1] > g[..., 2] + 10) & (c[..., 3] > 0)
    if not m.any():
        return c
    ys, xs = np.nonzero(m)
    box = (max(0, xs.min() - 8), max(0, ys.min() - 6), min(c.shape[1], xs.max() + 9), min(c.shape[0], ys.max() + 7))
    return teil_aus(c, ersatz, box, (3, 4))


def blau_weg(c, ab=55):
    """Toadi (Animationsprüfung 24.12.): blaue Einzelpunkte (Hutfarben) in Jacke und Hose. Blaue Flecken bis 3 px
    unterhalb Zeile ab bekommen die häufigste nicht blaue Nachbarfarbe."""
    n = c.copy()
    g = n.astype(int)
    blau = (g[..., 2] > g[..., 0] + 30) & (n[..., 3] > 0)
    blau[:ab] = False
    lab, k = ndimage.label(blau, ndimage.generate_binary_structure(2, 2))
    for i in range(1, k + 1):
        ys, xs = np.nonzero(lab == i)
        if len(ys) > 3:
            continue
        for y, x in zip(ys, xs):
            nb = [tuple(n[yy, xx]) for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2)
                  if 0 <= yy < n.shape[0] and 0 <= xx < n.shape[1] and n[yy, xx, 3] > 0 and not blau[yy, xx]]
            if nb:
                n[y, x] = max(set(nb), key=nb.count)
    return n


def rand_links_zu(c, umriss=(36, 33, 61)):
    """Toadi: Hutspitze stößt an den linken Zellrand und endet dort gerade abgeschnitten. Spalte 0 weg, die
    Hutpixel in Spalte 1 werden Kontur, damit die Spitze geschlossen endet."""
    if not (c[:, 0, 3] > 0).any():
        return c
    n = c.copy()
    n[:, 0] = 0
    m = n[:, 1, 3] > 0
    n[m, 1, :3] = umriss
    return n


def faehrmann_stand(c, ref, saum=146):
    """Fable-Review 23.12., R6-PR-105: PixelLab zeichnete den Fährmann mit brauner Kontur, kürzerem Kittel, kürzerem
    Bart, flacherem Hut und geraderem Rücken. Alles bis zum Kittelsaum (Zeile 146, mit Fransen) kommt daher aus dem
    Stand (ref = Stand mit Nase aus PR 155), am Rumpf ausgerichtet (Kopf und Arme stehen im Skelett still); darunter
    bleiben die Gangbeine, deren braune Außenkontur (62,39,49) die Standkontur (24,20,37) bekommt."""
    n = c.copy()
    a = n[..., 3] > 0
    rand = a & ~ndimage.binary_erosion(a)
    n[rand & (n[..., :3] == (62, 39, 49)).all(-1), :3] = (24, 20, 37)
    q = ref[:100, :, 3] > 0
    best = None
    for dy in range(-8, 9):
        for dx in range(-4, 5):
            f = np.zeros_like(q)
            src = n[max(0, dy):100 + dy, max(0, dx):n.shape[1] + min(0, dx), 3] > 0
            f[max(0, -dy):max(0, -dy) + src.shape[0], max(0, -dx):max(0, -dx) + src.shape[1]] = src
            wert = (f & q).sum() / max(1, (f | q).sum())
            if best is None or wert > best[0]:
                best = (wert, dx, dy)
    _, dx, dy = best
    r = np.roll(np.roll(ref, dy, 0), dx, 1)
    if dy > 0:
        r[:dy] = 0
    grenze = saum + dy
    m = r[..., 3] > 0
    # Das gehobene Knie ragt vorn aus dem Kittel: Beinpixel knapp über dem Saum außerhalb des Standkittels bleiben,
    # wenn sie mit dem Bein darunter zusammenhängen (nur Hautfarben, die Fransen des Gangs über dem Knie nicht).
    a = n[..., 3] > 0
    haut = (n[..., :3] == (194, 133, 105)).all(-1) | (n[..., :3] == (184, 111, 80)).all(-1)
    band = a & ~m & haut
    band[:grenze - 16] = False
    band[grenze:] = a[grenze:]
    lab, _ = ndimage.label(band, ndimage.generate_binary_structure(2, 2))
    bein = np.isin(lab, np.unique(lab[grenze:][band[grenze:]]))
    bein[grenze:] = False
    n[:grenze][~bein[:grenze]] = 0
    m[grenze:] = False
    n[m] = r[m]
    # Knie über dem Saum: kleine Reste weg, Außenkante in Standkontur
    knie = bein & ~m
    lab, k = ndimage.label(knie)
    for i in range(1, k + 1):
        if (lab == i).sum() < 6:
            n[lab == i] = 0
            knie[lab == i] = False
    # Kerben, die die Gangfransen im Knie hinterlassen, schließen (nur über dem Saum, außerhalb des Kittels)
    voll = ndimage.binary_fill_holes(ndimage.binary_closing(knie | (n[..., 3] > 0) & ~m, np.ones((3, 3)), 2))
    neu = voll & ~(n[..., 3] > 0) & ~m
    neu[grenze:] = False
    neu[:grenze - 16] = False
    n[neu] = (194, 133, 105, 255)
    knie |= neu
    # Animationsprüfung 24.12.: das gehobene Knie hing frei neben dem Kittel (Oberschenkel fehlte). Oberschenkel
    # ergänzen: je Zeile über dem Saum die Lücke zwischen Kittelvorderkante und Knie mit Haut füllen.
    for y in range(max(0, grenze - 16), grenze):
        xs = np.nonzero(knie[y])[0]
        km = np.nonzero(m[y, :xs.min()])[0] if len(xs) else []   # nur links vom Knie (rechts steht der Stab)
        if len(xs) and len(km) and xs.min() > km.max() + 1:
            n[y, km.max() + 1:xs.min()] = (184, 111, 80, 255)
            knie[y, km.max() + 1:xs.min()] = True
    a = n[..., 3] > 0
    kante = knie & a & ~ndimage.binary_erosion(a)
    n[kante, :3] = (24, 20, 37)
    return n


def nase(c):
    """Fährmann: Nase/Profil wie im Stand aus PR 155 (Paket 8, Rückmeldung 22.12.). Der Kopf jedes Gangbilds wird am
    Bezugskopf (pl5_faehrmann_kopf.png = Stand, Zeilen 10–38, Spalten 70–101) ausgerichtet, ohne die Nasenpixel;
    dann kommt pl8_faehrmann_nase.png an dieselbe Stelle wie im Stand (Zeile 26, Spalte 88), um den Versatz verschoben."""
    ref = np.asarray(Image.open(QUELLEN / "pl5_faehrmann_kopf.png").convert("RGBA")).astype(int)
    p = np.asarray(Image.open(QUELLEN / "pl8_faehrmann_nase.png").convert("RGBA"))
    y0, x0, py, px = 10, 70, 26, 88
    h, w = ref.shape[:2]
    frei = np.ones((h, w), bool)
    frei[py - y0:py - y0 + p.shape[0], px - x0:px - x0 + p.shape[1]] = False
    g = c.astype(int)
    best = None
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            r = g[y0 + dy:y0 + dy + h, x0 + dx:x0 + dx + w]
            wert = (np.abs(r[..., :3] - ref[..., :3]).sum(-1) * frei).sum()
            wert += 300 * (((r[..., 3] > 0) != (ref[..., 3] > 0)) & frei).sum()
            if best is None or wert < best[0]:
                best = (wert, dy, dx)
    _, dy, dx = best
    n = c.copy()
    m = p[..., 3] > 0
    n[py + dy:py + dy + p.shape[0], px + dx:px + dx + p.shape[1]][m] = p[m]
    return n


# Neue Reihenfolge aus den Rohbildern (Animationsprüfung 24.12.). Toadi: Beide Beine sehen gleich aus, deshalb ist
# die zweite Zyklushälfte (Bild 6–11) von der ersten nicht zu unterscheiden. In 0, 5, 10 und 11 lösten sich die
# Unterschenkel auf; genommen wird die saubere Hälfte 6, 7, 8, 9 mit 4 statt 10, zweimal; das Kreuzungsbild (5/11)
# fällt weg. 10 statt 12 Bilder, ms 60 statt 50, damit der Zyklus gleich lang bleibt.
FOLGE = {"toadi": [6, 7, 8, 9, 4, 6, 7, 8, 9, 4]}


# Figuren, deren Gang auf Standhöhe gestreckt wird (Fable-Review 23.12., R6-PR-110: 2 bis 6 px kleiner als der Stand,
# Größensprung beim Anhalten). Das gleichmäßige Skelett senkt die Hüfte, damit der Standfuß den Boden erreicht.
STRECKEN = ("alwin", "goblin_2", "grimmzahn", "humbert")


def oberkante(c):
    return np.nonzero((c[..., 3] > 0).any(1))[0][0]


def strecken(c, d, von=0.55, bis=0.75):
    """d Zeilen im Oberschenkel (zwischen von und bis der Figurenhöhe, gleichmäßig verteilt) doppeln; alles darüber
    rückt d px nach oben, die Füße bleiben auf der Bodenzeile."""
    if d <= 0:
        return c
    o, u = oberkante(c), unterste(c)
    zeilen = sorted(int(round(o + (u - o) * (von + (bis - von) * (k + 0.5) / d))) for k in range(d))
    folge = []
    for y in range(c.shape[0]):
        folge.append(y)
        if y in zeilen:
            folge.append(y)
    return c[folge[d:]].copy()


def bauen(fid):
    b = Bogen(fid)
    stand = b.get("idle", 0)
    boden = unterste(stand)
    neu = rohbilder(fid, b.W)
    assert neu[0].shape == stand.shape, (fid, neu[0].shape, stand.shape)
    for i, c in enumerate(neu):
        if fid == "grimmzahn":
            c = hell_weg(teil_aus(c, stand, (80, 22, 138, 67)))
        if fid == "goblin_2":
            c = goblin_sohle(c)
        if fid == "kommissar":
            # Fable-Review R6-PR-108: Kopf und Hände in mehreren Bildern ohne Umriss (verschmiert), starr aus dem Stand
            c = teil_aus(c, stand, (30, 0, 104, 90))
        c = luecken(auf_boden(c, boden))
        if fid == "faehrmann":
            c = stab_heben(faehrmann_stand(c, nase(stand)))
        neu[i] = sc.krumen_weg(c, 4)
    if fid == "toadi":
        neu = [gruen_weg(c, neu[i - 1]) for i, c in enumerate(neu)]
        neu = [rand_links_zu(blau_weg(c)) for c in neu]
    if fid in FOLGE:
        neu = [neu[i] for i in FOLGE[fid]]
    neu = [c for i, c in enumerate(neu) if i not in WEG.get(fid, [])]
    if fid in STRECKEN:
        # höchstes Gangbild so hoch wie der Stand, das Auf und Ab des Gangs bleibt
        d = min(oberkante(c) for c in neu) - oberkante(stand)
        neu = [strecken(c, d) for c in neu]
    a = b.anim("walk")
    for i in range(a["bilder"]):
        b.put("walk", i, np.zeros_like(stand))
    a["bilder"] = 0
    sc.anhaengen(b, "walk", neu)
    a["ms"] = MS[fid]
    a["schleife"] = True
    b.speichern()
    print(f"{fid}: walk {len(neu)} Bilder ab {a['von']}, {MS[fid]} ms")


if __name__ == "__main__":
    for fid in sys.argv[1:] or MS:
        bauen(fid)
