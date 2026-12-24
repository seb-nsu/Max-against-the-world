"""Paket P6 (21.12.2026): zehn Gänge neu aus Meshy-Clips mit PixelLab (liste.md Nr. 115–124, Weg B).

Weg B wie Paket 5 (gaenge5_pixellab.py): Die Winkel des Meshy-Clips aus tools/lauf_rig/figuren/<fid>/konfig.json
(Zyklus, ohne neue Meshy-Credits) werden in 12 Skelette (COCO-18) für den gemalten Stand umgerechnet; PixelLab
(animate_with_skeleton_v3, Seitenansicht) zeichnet den Stand in diese Posen. Die zwölf Rohbilder je Gang liegen
unverändert in quellen/stufe_c/pl6_<fid>_<gang>.png (ein Streifen).

Umrechnung (für spätere Pakete): Ober- und Unterschenkellänge aus dem geschätzten Skelett, so gestreckt, dass
Hüfte bis Boden ≈ 0,97 × Beinlänge (sonst wippt der Körper stark); Knöchel im Mittel dort, wo sie im Stand stehen;
Ausschlag in 0,05-Schritten verkleinert, bis der vordere Fuß 3 px und die hintere Ferse 10 px vom Zellrand bleiben;
je Bild die Hüfte so hoch, dass der tiefere Knöchel auf dem Boden steht.

Zellen über 256 px (PixelLab-Grenze): Waldemar (270×310) ging als Ausschnitt (7, 54)–(263, 310) hin, die
Kopfspitze darüber kommt je Bild aus dem Stand (mit dem Wippen verschoben). Dr. Werbepause (394×263) als
Ausschnitt (64, 7)–(320, 263), Blick nach Westen (das Blatt schaut nach links).

Maklerin (98 px breit) lief zweimal: im ersten Lauf (Ausschlag 0,5) endete in Bild 12 das hintere Bein spitz ohne Schuh;
der zweite Lauf (Ausschlag 0,45, „pumps on both feet“ in der Beschreibung) ist im Streifen.

Nacharbeit je Bild:
- auf den Boden: unterste Zeile wie im Stand (PixelLab lässt den Standfuß teils 1–3 px schweben)
- lose Krümel (< 4 px) weg, kleine Löcher zu, Lücke zwischen den Beinen mit Kontur (luecken)
- Stabmacher: Der Stand hat eine Bodenlinie (60 px) unter den Schuhen, PixelLab zog sie im Gang als Strich zwischen
  den Füßen mit; Pixel der untersten Zeile ohne Pixel darüber fallen weg
- Dr. Werbepause: PixelLab malte die Schuhe in Anzugblau (38,43,68 / 72,77,107) statt Schwarz wie im Stand (Sebastian
  22.12.: „Farben der Schuhe passen nicht“). Um jeden Knöchel (Skelett unten in WERBE_BEINE) werden die Pixel unterhalb
  des Schienbeins ohne Musterpunkte in der Nähe schwarz (28,28,46), der Rand Sohlenschwarz (5,4,9)
- Moderwort: PixelLab färbte die hintere Robenfalte unten flächig dunkelrot (Farben 62,39,49 und 115,62,57, im Stand
  nur als 1-px-Faltenlinie); dicke Flächen werden Robenviolett, die Randlinie bleibt als Falte

Tempo: ms so, dass schritt_px / Zyklusdauer zum Tempo der Figur passt (walk_speed in character_*.tscn; Hermes
joggt per Skript mit 125 px/s, Dr. Werbepause rennt mit 330 px/s). schritt_px steht mit Begründung in
tools/schritt.py (FEST), nachgemessen am Standfuß.
Danach: python3 tools/schritt.py, python3 tools/alles_pruefen.py --erzeugen
Aufruf: python3 tools/nacharbeit/gaenge6_pixellab.py [fid ...]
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

# (fid, gang): ms je Bild (12 Bilder). Begründung: Tempo im Spiel / schritt_px (FEST in tools/schritt.py)
MS = {
    ("maklerin", "walk"): 51,         # walk_speed 112, schritt_px 68
    ("moderwort", "walk"): 78,        # walk_speed 120, schritt_px 112
    ("mutter", "walk"): 75,           # walk_speed 120, schritt_px 108
    ("stabmacher", "walk"): 39,       # walk_speed 180, schritt_px 84
    ("waldemar", "walk"): 67,         # walk_speed 180, schritt_px 144
    ("zeldina", "walk"): 61,          # walk_speed 180, schritt_px 132
    ("sitcom_vater", "walk"): 69,     # walk_speed 120, schritt_px 100
    ("sitcom_vater", "walk_leer"): 69,
    ("hermes", "joggen"): 88,         # joggt per Skript mit 125 px/s, schritt_px 132
    ("dr_werbepause", "rennen"): 76,  # _werbepause_flucht 330 px/s, schritt_px 300
}
# Ausschnitt (x, y) der PixelLab-Bilder in der Zelle, wo die Zelle größer als 256 px ist
VERSATZ = {"waldemar": (7, 54), "dr_werbepause": (64, 7)}


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def rohbilder(fid, gang, zelle):
    s = np.asarray(Image.open(QUELLEN / f"pl6_{fid}_{gang}.png").convert("RGBA"))
    w = s.shape[1] // 12
    x, y = VERSATZ.get(fid, (0, 0))
    aus = []
    for i in range(12):
        c = np.zeros_like(zelle)
        c[y:y + s.shape[0], x:x + w] = s[:, i * w:(i + 1) * w]
        aus.append(c)
    return aus


def unterste(c):
    return np.nonzero((c[..., 3] > 0).any(1))[0][-1]


def auf_boden(c, boden):
    dy = boden - unterste(c)
    if dy <= 0:
        return c
    n = np.zeros_like(c)
    n[dy:] = c[:-dy]
    return n


def kopf_oben(c, stand, grenze, such=14):
    """Waldemar: Zeilen über dem Ausschnitt (grenze) aus dem Stand ergänzen. Den Versatz liefert der Kopf direkt
    unter der Grenze (24 Zeilen), verglichen mit dem Stand; die Stand-Zeilen darüber kommen verschoben dazu."""
    band = slice(grenze, grenze + 24)
    sm = stand[band, :, 3] > 0
    best = None
    for dy in range(-such, such + 1):
        for dx in range(-6, 7):
            y0 = grenze + dy
            if y0 < 0:
                continue
            fm = c[y0:y0 + 24, :, 3] > 0
            fm = np.roll(fm, -dx, 1)
            wert = (fm & sm).sum() / max(1, (fm | sm).sum())
            if best is None or wert > best[0]:
                best = (wert, dx, dy)
    _, dx, dy = best
    n = c.copy()
    oben = np.roll(stand[:grenze + 12], dx, 1)   # 12 Zeilen Überlapp, damit die Naht im Haar verschwindet
    for y in range(oben.shape[0]):
        ziel = y + dy
        if not 0 <= ziel < n.shape[0]:
            continue
        m = oben[y, :, 3] > 0
        if y >= grenze:
            m &= n[ziel, :, 3] == 0   # im Überlapp nur fehlende Pixel ergänzen
        n[ziel, m] = oben[y, m]
    return n


def luecken(c):
    """Eingeschlossene Lücken im Unterkörper: bis 6 px fehlende Pixel im Stoff (häufigste Nachbarfarbe), größere
    sind die Lücke zwischen den Beinen, deren Rand bekommt die Konturfarbe (wie gaenge5_pixellab.py)."""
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


def robe_flecken_weg(c, ab=110):
    """Moderwort: flächiges Dunkelrot in der unteren Robe wird Robenviolett, 1-px-Ränder bleiben als Faltenlinie."""
    n = c.copy()
    dunkel = sc.farbe(n, (62, 39, 49))
    braun = sc.farbe(n, (115, 62, 57))
    braun[:ab] = False
    kern = ndimage.binary_erosion(dunkel | braun, np.ones((3, 3), bool))
    kern[:ab] = False
    n[kern | braun, :3] = (118, 66, 122)
    return n


def bodenlinie_weg(c):
    """Stabmacher: Pixel der untersten Zeile, über denen nichts ist (Bodenlinie aus dem Stand), entfernen."""
    n = c.copy()
    a = n[..., 3] > 0
    y = unterste(n)
    n[y, a[y] & ~a[y - 1]] = 0
    return n


# Dr. Werbepause: (Knie, Knöchel) rechts und links je Bild, in Zellkoordinaten (Skelett an PixelLab, Ausschnitt-Versatz
# schon eingerechnet)
WERBE_BEINE = [
    [[166.1, 196.7], [211.6, 205.5], [181.6, 211.1], [202.6, 252.3]], [[163.4, 193.4], [201.6, 219.6], [187.8, 212.2], [211.0, 252.3]],
    [[162.0, 201.3], [167.7, 247.3], [195.2, 222.2], [230.3, 252.3]], [[165.2, 210.1], [146.2, 252.3], [192.4, 226.3], [238.2, 233.4]],
    [[167.4, 207.9], [154.3, 252.3], [183.4, 221.0], [227.0, 205.6]], [[173.6, 206.4], [179.6, 252.3], [165.2, 206.1], [209.0, 191.3]],
    [[188.7, 211.1], [209.7, 252.3], [153.9, 190.6], [198.4, 203.1]], [[204.2, 217.9], [235.2, 252.3], [152.2, 193.2], [178.3, 231.4]],
    [[206.2, 226.3], [250.1, 240.9], [154.2, 206.2], [149.9, 252.3]], [[203.3, 230.4], [248.2, 219.1], [158.5, 216.2], [129.6, 252.3]],
    [[197.6, 221.5], [233.5, 192.3], [160.8, 209.4], [143.5, 252.3]], [[183.4, 212.6], [221.1, 185.8], [165.0, 206.8], [173.5, 252.3]],
]
SCHUH_FARBEN = [(72, 77, 107), (38, 43, 68), (28, 28, 46), (13, 14, 14), (92, 58, 38), (5, 4, 9)]


def schuhe_schwarz(c, i):
    """Dr. Werbepause: Schuhe wie im Stand schwarz färben (vor auf_boden, Koordinaten wie das Skelett)."""
    n = c.copy()
    h, w = n.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    a = n[..., 3] > 0
    farb = np.zeros((h, w), bool)
    for f in SCHUH_FARBEN:
        farb |= sc.farbe(n, f)
    punkt = ndimage.binary_dilation(a & ~farb, np.ones((5, 5), bool))   # Musterpunkte gehören zur Hose
    farb &= ~punkt
    b = WERBE_BEINE[i]
    for (kx, ky), (ax, ay) in ((b[0], b[1]), (b[2], b[3])):
        u = np.array([ax - kx, ay - ky])
        u /= np.hypot(*u)
        m = farb & (((xx - ax) * u[0] + (yy - ay) * u[1]) >= -2) & (np.hypot(xx - ax, yy - ay) <= 22)
        rand = m & ~ndimage.binary_erosion(a, np.ones((3, 3), bool))
        n[m, :3] = (28, 28, 46)
        n[rand, :3] = (5, 4, 9)
    return n


MEGAFON_BOX = (128, 75, 176, 129)   # Megafon samt Griff im Stand (Zellkoordinaten)


def megafon_aus_stand(c, stand):
    """Dr. Werbepause: Megafon aus dem Stand einsetzen (PixelLab ließ Griff und Trichterrand durchsichtig).

    Sucht die Lage mit der größten Deckung und setzt die Standpixel darüber; so bleibt das Megafon
    in allen Bildern gleich und ohne Löcher.
    """
    x0, y0, x1, y1 = MEGAFON_BOX
    q = stand[y0:y1, x0:x1]
    qm = q[..., 3] > 0
    best = None
    for dy in range(-4, 27):
        for dx in range(-18, 5):
            fm = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx, 3] > 0
            if fm.shape != qm.shape:
                continue
            w = (fm & qm).sum() / max(1, (fm | qm).sum())
            if best is None or w > best[0]:
                best = (w, dx, dy)
    _, dx, dy = best
    n = c.copy()
    n[y0 + dy:y1 + dy, x0 + dx:x1 + dx][qm] = q[qm]
    return n


def bauen(fid, gang):
    b = Bogen(fid)
    stand = b.get("idle", 0)
    boden = unterste(stand)
    neu = rohbilder(fid, gang, stand)
    for i, c in enumerate(neu):
        if fid == "waldemar":
            c = kopf_oben(c, stand, VERSATZ[fid][1])
        if fid == "moderwort":
            c = robe_flecken_weg(c)
        if fid == "dr_werbepause":
            c = schuhe_schwarz(c, i)
        c = luecken(auf_boden(c, boden))
        if fid == "stabmacher":
            c = bodenlinie_weg(c)
        c = sc.krumen_weg(c, 4)
        if fid == "dr_werbepause":
            c = megafon_aus_stand(c, stand)
        neu[i] = c
    a = b.anim(gang)
    for i in range(a["bilder"]):
        b.put(gang, i, np.zeros_like(stand))
    a["bilder"] = 0
    a.pop("folge", None)   # Dr. Werbepause: alte Folge [0, 1, 2, 3] galt dem 4-Bilder-Zyklus
    sc.anhaengen(b, gang, neu)
    a["ms"] = MS[(fid, gang)]
    a["schleife"] = True
    b.speichern()
    print(f"{fid}: {gang} {len(neu)} Bilder ab {a['von']}, {a['ms']} ms")


if __name__ == "__main__":
    for fid, gang in MS:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            bauen(fid, gang)
