"""Paket P13 (21.12.2026): Max- und Käsemann-Gesten mit Zwischenbildern aus PixelLab (liste.md Nr. 197–209, Weg C).

Wie gesten7–12_pixellab.py: Für jeden harten Posenwechsel hat PixelLab (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) 8 Bilder gezeichnet. Die gezeichneten Posen bleiben unverändert im Bogen,
die Zwischenbilder kommen dahinter; die Folge spielt Pose A, Zwischenbilder, Pose B gehalten, zurück.

Max (gilt auch für den Käsemann): tippen, fernbedienung_druecken, fernbedienung_schuetteln, goldene_fernbedienung,
handy, hinknien_dose (0 → 1, 2 → 3), kapsel_einsteigen (0 → 2 → 3 → 1), kapsel_aussteigen (dieselben Bilder
rückwärts: die Posen sind bis auf wenige Pixel die von kapsel_einsteigen), portalgeraet.
Der Käsemann bekommt dieselben Zwischenbilder mit Maske und Umhang aus tools/grafik_w4/kaesemann.py (nur die neuen
Zellen; das übrige Käsemann-Blatt bleibt, wie es ist) und dieselbe Folge.
Nur Käsemann (eigene Posen): erklaeren (0 → 1 → 2 → 0), heldenpose, aufrappeln (sitzend → kniend, Kater auf dem Kopf).
Ausgelassen: Käsemann gezogen (PR 149 ersetzt die Geste), kleine Wechsel (tippen 1 ↔ 2, schütteln 1/2/3,
handy 1 → 2, portalgeraet 1 → 2) bleiben hart, sie sind die eigentliche Bewegung.
Hinweis: aufrappeln heißt bei Max genauso; ein neuer Lauf von kaesemann.py übernimmt Max' Fassung (nach PR 149 die
neue mit 9 Bildern) und ersetzt diese.

Rohbilder: quellen/stufe_c/pl13_<fid>_<anim>_<ab>.png (Streifen aus 9 Bildern: Pose A wie hochgeladen, dann
Bild 1 bis 8 von PixelLab, das letzte ≈ Pose B). Hochgeladen wurde nur der gemeinsame Umriss beider Posen mit
4 px Rand (Max-Zelle 378 px > 256); die Lage kommt über Bild 0 zurück.
Aufruf: python3 tools/nacharbeit/gesten13_pixellab.py [fid ...]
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
BASIS = "f5429588"   # main vor P13: daraus kommen die alten Folgen
MAX_ZWISCHEN = 4
ROHBILDER = {   # (fid, anim): vorhandene Wechsel (von, nach)
    ("max", "tippen"): [(0, 1)],
    ("max", "fernbedienung_druecken"): [(0, 1)],
    ("max", "fernbedienung_schuetteln"): [(0, 1)],
    ("max", "goldene_fernbedienung"): [(0, 1)],
    ("max", "handy"): [(0, 1)],
    ("max", "hinknien_dose"): [(0, 1), (2, 3)],
    ("max", "kapsel_einsteigen"): [(0, 2), (2, 3), (3, 1)],
    ("max", "kapsel_aussteigen"): [(0, 2), (2, 3), (3, 1)],
    ("max", "portalgeraet"): [(0, 1)],
    ("max_kaesemann", "erklaeren"): [(0, 1), (1, 2), (2, 0)],
    ("max_kaesemann", "heldenpose"): [(0, 1)],
    ("max_kaesemann", "aufrappeln"): [(1, 2)],
}
KAESEMANN = [an for fid, an in ROHBILDER if fid == "max"]   # bekommen die Max-Zwischenbilder mit Maske und Umhang
UMKEHR = {   # (fid, anim, von, nach): Streifen (anim, ab), rückwärts gelesen
    ("max", "kapsel_aussteigen", 0, 2): ("kapsel_einsteigen", "31"),
    ("max", "kapsel_aussteigen", 2, 3): ("kapsel_einsteigen", "23"),
    ("max", "kapsel_aussteigen", 3, 1): ("kapsel_einsteigen", "02"),
}
ZWISCHEN = {   # kurze Folgen, die Bild für Bild weiterlaufen: höchstens so viele Zwischenbilder je Wechsel
    ("max", "hinknien_dose"): 2,
    ("max", "kapsel_einsteigen"): 2,
    ("max", "kapsel_aussteigen"): 2,
}
WEGLASSEN = {}
ERSATZ = {}
NUR_BILDER = {}
FLECKEN = {}
AUGE = {   # (anim, Bild im Max-Blatt): Auge (y, x) von Hand, wo die Übertragung aus der Pose danebenlag
    ("handy", 6): (41, 204),
    ("fernbedienung_schuetteln", 4): (40, 203),
    ("hinknien_dose", 5): (55, 223),
    ("hinknien_dose", 7): (93, 224),
}
KRUMEN = {   # PixelLab streute Funkeln neben das Bein bzw. Staubkrümel auf den Boden
    ("max", "goldene_fernbedienung", 0, 1): 24,
    ("max_kaesemann", "erklaeren", 0, 1): 10,
    ("max_kaesemann", "erklaeren", 1, 2): 10,
    ("max_kaesemann", "erklaeren", 2, 0): 10,
}


def basis_anim(fid, an):
    d = json.loads(subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    return d["animationen"][an]


def alte_folge(fid, an):
    """Folge vor P13 als (Pose, Schritte), aus BASIS gelesen, damit das Skript wiederholbar bleibt."""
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


def zwischenbilder(fid, an, v, z, anfang, ende):
    """Rohstreifen: Bild 0 = Pose A wie hochgeladen, dann PixelLab-Bild 1 bis 8 (das letzte ≈ Pose B).
    Bild 0 legt die Lage fest; ist die Zelle inzwischen breiter oder die Figur verschoben (andere PRs),
    wandern die Zwischenbilder mit."""
    quelle, rueck = (an, f"{v}{z}"), False
    if (fid, an, v, z) in UMKEHR:
        quelle, rueck = UMKEHR[(fid, an, v, z)], True
    s = np.asarray(Image.open(QUELLEN / f"pl13_{fid}_{quelle[0]}_{quelle[1]}.png").convert("RGBA"))
    w = s.shape[1] // 9
    rb = [s[:, i * w:(i + 1) * w].copy() for i in range(9)]
    (x0, y0), (x1, y1) = ecke(rb[0]), ecke(ende if rueck else anfang)   # rückwärts: Bild 0 ist Pose B
    H, W = anfang.shape[:2]
    roh = [verschoben(c, x1 - x0, y1 - y0, W, H) for c in rb[1:-1]]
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
    zellen = []
    for j, c in enumerate(neu):
        k = c.copy()
        K.umhang(k, 0)
        K.maske(k, c, AUGE.get((an, anzahl + j)) or auge_wie_pose(c, posen))
        zellen.append(k)
    sc.anhaengen(b, an, zellen)
    a["folge"] = list(folge)
    b.speichern()
    print(f"max_kaesemann {an}: {len(zellen)} Zwischenbilder wie Max")


if __name__ == "__main__":
    for fid, an in ROHBILDER:
        if len(sys.argv) < 2 or fid in sys.argv[1:]:
            neu, folge = bauen(fid, an)
            if an in KAESEMANN and fid == "max":
                kaesemann_dazu(an, neu, folge)
