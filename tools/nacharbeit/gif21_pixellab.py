"""Paket P21 (22.12.2026): Animationen aus liste.md Nr. 54–63 mit PixelLab.

Nr. 54 Löwe (Weg C, ohne GIF, weil Gemini den Löwen ablehnt). Erst war es ein Bogen „sprung_krone“, in dem er auf der
Stelle hüpfte. Sebastian wollte am 22.12.: aufstehen, Krone aufheben, auf den Felsen springen, Krone aufsetzen. Darum
eigene Bewegungen, die welt_4.gd (_loewe_steht_auf, _loewe_kroent_sich) nacheinander spielt und auf den Felsen bewegt:
- krone_aufstehen: liegt, steht auf (danach krone_steht als Ruhe, solange er dort steht)
- bruellen: brüllt im Stehen, bei W4_VERH_LOE_0370
- krone_drehen, krone_gehen: dreht sich nach links zur Krone und geht einen Doppelschritt hin (gehen gespiegelt)
- krone_nehmen: senkt den Kopf und nimmt die Krone (liegt in diesen Bildern schon vor ihm) ins Maul
- krone_wenden: dreht sich mit der Krone im Maul wieder nach rechts zum Felsen
- krone_sprung: duckt sich, springt, landet. Flugbilder stehen mit den Pfoten auf der Fußlinie, die Flughöhe macht das Spiel.
- krone_aufsetzen: nimmt die Krone mit der Pfote aus dem Maul und setzt sie auf
Die Krone ist golden wie im Text (W4_VERH_NAR_0360): das Silber wird hier umgefärbt, auch in loewe_krone, und bekommt
dieselben Steine wie die gezeichnete Krone (game/grafik/props/krone_loewe.png, rollt von der Hyäne her).

Quellen in quellen/stufe_c: pl21_loewe_posen.png (liegt, setzt auf, steht mit Krone), pl21_loewe_steht.png,
pl21_loewe_sprung_krone_{A,F,G}.png (Streifen aus 9 Zellen) und pl21_loewe_neu_*.png (Streifen aus 256er-Bildern, die
Zelle liegt darin bei 6, 45). Alles animate_image_pixminimax, Anfang und Ende festgehalten, seed 4711.

Nr. 55 und 61, Max: Gänge aus dem Bauplan des Seitengangs, siehe MAX_GAENGE. aufheben, zeigen und schulterzucken (56 bis 58)
sind seit dem Fable-Bericht (R6-PR-306, 24.12.) wieder wie auf main; der Ersatz kommt aus dem Max-Baukasten.
Der Käsemann bekommt dieselben Bilder mit Umhang und Maske (nur diese Zellen, das übrige Blatt bleibt).
Aufruf: python3 tools/nacharbeit/gif21_pixellab.py
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (Bogen, anhaengen, krumen_weg, quelle)
sys.path.insert(0, str(R / "tools" / "grafik_w4"))
import kaesemann as K  # noqa: E402  (umhang, umhang_gebeugt, maske, AUGE_FEST)
sys.path.insert(0, str(R / "tools" / "lauf_rig"))
import seitengang as SG  # noqa: E402  (Gänge aus dem Bauplan)

LOEWE_MS = 60
GOLD, GOLD_DUNKEL, GOLD_HELL = (255, 205, 80), (232, 160, 40), (255, 240, 170)
STEINE = ((228, 59, 68), (44, 130, 210))
# Bewegung: Folge aus (Bild, Haltedauer in Schritten); Bild = Streifen + Nummer
LOEWE = {
    "krone_aufstehen": [
        ("liegt", 2), ("A1", 1), ("A2", 1), ("A3", 2), ("A4", 1), ("A5", 2), ("auf1", 2), ("auf2", 2), ("auf3", 2),
        ("auf4", 2), ("steht", 5)],
    "krone_steht": [("steht", 1)],
    "bruellen": [
        ("steht", 1), ("bruell1", 1), ("bruell2", 2), ("bruell4", 2), ("bruell8", 2), ("bruell4", 2),
        ("bruell8", 2), ("bruell4", 2), ("bruell8", 2), ("bruell4", 2), ("bruell8", 2), ("bruell4", 2), ("bruell11", 2),
        ("bruell2", 1), ("bruell1", 1), ("steht", 3)],
    "krone_drehen": [(f"dreh{i}", 2) for i in range(1, 9)],
    "krone_gehen": [(f"geht{i}", 1) for i in range(1, 17)],
    "krone_wenden": [(f"drehk{i}", 2) for i in range(1, 8)] + [("kopf12", 3)],
    "krone_nehmen": [
        ("kopf0", 3), ("kopf1", 2), ("kopf2", 2), ("kopf3", 2), ("kopf4", 2), ("kopf5", 4), ("kopf6", 4), ("kopf7", 2),
        ("kopf8", 2), ("kopf9", 2), ("kopf10", 2), ("kopf11", 2), ("kopf12", 6)],
    "krone_sprung": [
        ("ab1", 1), ("ab2", 2), ("ab3", 2), ("ab4", 2), ("ab5", 4), ("ab6", 1), ("ab7", 1), ("ab8", 6), ("land1", 2),
        ("land2", 2), ("land3", 2), ("land4", 2), ("land5", 3), ("land6", 3), ("land7", 2), ("kopf12", 6)],
    "krone_aufsetzen": [
        ("nimmt1", 2), ("nimmt2", 2), ("nimmt3", 2), ("nimmt4", 2), ("nimmt5", 2), ("nimmt6", 3), ("nimmt7", 2), ("F5", 3),
        ("F6", 2), ("F7", 2), ("setzt", 6), ("G1", 1), ("G2", 1), ("G3", 1), ("G4", 1), ("G5", 1), ("G6", 1), ("krone", 6)],
}
LOEWE_EIGENE_MS = {"krone_gehen": 80}
MITTIG = ("dreh", "drehk", "geht")   # diese Streifen haben die Füße in der Bildmitte, 22 px weiter rechts als die anderen
IN_DER_LUFT = ("ab8", "land1", "land2", "land3")


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def auf_palette(c, pal):
    n = np.zeros_like(c)
    a = c[..., 3] > 127
    rgb = c[a][:, :3].astype(int)
    farben, idx = np.unique(rgb, axis=0, return_inverse=True)
    naechste = ((farben[:, None] - pal[None]) ** 2).sum(-1).argmin(1)
    n[a, :3] = pal[naechste][idx.reshape(-1)]
    n[a, 3] = 255
    return n


def krone_golden(c, an_kopf=False):
    """Die silberne Krone auf dem Kopf oder in der Pfote golden färben, linke Seite dunkler, zwei Steine. Wiederholbar:
    Ist nichts Silbernes mehr da, bleibt das Bild, wie es ist."""
    r = c[..., :3].astype(int)
    grau = (c[..., 3] > 0) & (np.ptp(r, axis=-1) < 28) & (r.sum(-1) > 330)
    grau[190:] = False   # Krallen
    lab, n = ndimage.label(grau, np.ones((3, 3)))
    groesse = ndimage.sum(grau, lab, range(1, n + 1)) if n else np.zeros(1)
    if groesse.max() < 60:
        return c
    k = lab == 1 + int(np.argmax(groesse))
    rest = ndimage.binary_dilation(k, np.ones((3, 3)), iterations=4) & grau & ~k
    # Schattenseite der Krone in loewe_krone (matter Braunton über der Mähne)
    matt = np.abs(r - (178, 128, 89)).sum(-1) < 60
    matt &= (c[..., 3] > 0) & ndimage.binary_dilation(k, np.ones((3, 3)), iterations=12)
    matt[30:] = False
    c = c.copy()
    c[k, :3], c[rest, :3] = GOLD, GOLD_HELL
    y, x = np.nonzero(k)
    my, mx = y.mean(), x.mean()
    c[y[x < mx - 6], x[x < mx - 6], :3] = GOLD_DUNKEL
    if an_kopf:
        c[matt, :3] = GOLD_DUNKEL
    for dx, stein in zip((-5, 3), STEINE):
        ys, xs = int(round(my)) + 1, int(round(mx)) + dx
        c[ys:ys + 2, xs:xs + 2][k[ys:ys + 2, xs:xs + 2], :3] = stein
    return c


def krone_umriss(c):
    """Dunkler Umriss um die goldene Krone im Maul und am Boden, wie ihn der Löwe hat (sonst geht sie im Sand unter)."""
    gold = (c[..., 3] > 0) & (np.abs(c[..., :3].astype(int) - GOLD).sum(-1) < 40)
    gold = ndimage.binary_opening(gold, np.ones((2, 2)))
    voll = c[..., 3] > 0
    krone = ndimage.binary_dilation(gold, np.ones((3, 3)), iterations=2) & voll
    rand = ndimage.binary_dilation(krone) & ~voll
    c = c.copy()
    c[rand] = (38, 43, 68, 255)
    return c


def punkte_weg(c):
    """Einzelne Fehlpunkte (bis 4 px) auf einfarbiger Fläche mit deren Farbe füllen."""
    farbe = c[..., :3].astype(int) @ (65536, 256, 1) * (c[..., 3] > 0)
    for f in np.unique(farbe[farbe > 0]):
        lab, _ = ndimage.label(farbe == f, np.ones((3, 3)))
        for i, sl in enumerate(ndimage.find_objects(lab)):
            y0, y1, x0, x1 = sl[0].start - 1, sl[0].stop + 1, sl[1].start - 1, sl[1].stop + 1
            if (y1 - y0) * (x1 - x0) > 24 or y0 < 0 or x0 < 0:
                continue
            fleck = lab[y0:y1, x0:x1] == i + 1
            ring = farbe[y0:y1, x0:x1][~fleck]
            if fleck.sum() <= 4 and ring.size and (ring == ring[0]).all() and ring[0] > 0:
                c[y0:y1, x0:x1][fleck] = c[y0:y1, x0:x1][~fleck][0]
    return c


RAND_OBEN = 3   # Luft über der Krone (R6-PR-311: die Spitze berührte den Zellrand)


def rand_oben(b, dazu):
    """Jede Zelle oben um dazu leere Zeilen höher machen (negativ: wieder wegnehmen)."""
    reihen = b.im.shape[0] // b.H
    zeilen = b.im.reshape(reihen, b.H, b.im.shape[1], 4)
    if dazu < 0:
        zeilen = zeilen[:, -dazu:]
    else:
        zeilen = np.concatenate([np.zeros((reihen, dazu, b.im.shape[1], 4), b.im.dtype), zeilen], axis=1)
    b.H += dazu
    b.d["bild"] = [b.W, b.H]
    b.im = zeilen.reshape(reihen * b.H, b.im.shape[1], 4).copy()
    b.orig = np.zeros_like(b.im)   # speichern() vergleicht damit


def blauer_stein(c):
    """Der zweite Stein der Krone wurde beim Drehen zu dunklen Krümeln: 8 px rechts vom roten neu setzen."""
    rot = (np.abs(c[:40, :, :3].astype(int) - STEINE[0]).sum(-1) < 30) & (c[:40, :, 3] > 0)
    if not rot.any():
        return c
    y, x = np.argwhere(rot).min(0)
    c = c.copy()
    feld = c[y - 1:y + 3, x + 4:x + 12]
    dunkel = (feld[..., 3] > 0) & (np.abs(feld[..., :3].astype(int) - GOLD).sum(-1) > 60)
    feld[dunkel, :3] = GOLD
    c[y:y + 2, x + 8:x + 10, :3] = STEINE[1]
    return c


def loewe():
    b = Bogen("loewe")
    if b.H == 203 + RAND_OBEN:
        rand_oben(b, -RAND_OBEN)
    zellen = {"steht": sc.quelle("pl21_loewe_steht")}
    s = sc.quelle("pl21_loewe_posen")
    for i, name in enumerate(("liegt", "setzt", "krone")):
        zellen[name] = s[:, i * b.W:(i + 1) * b.W]
    for teil in "AFG":
        s = sc.quelle(f"pl21_loewe_sprung_krone_{teil}")
        zellen.update({f"{teil}{i}": s[:, i * b.W:(i + 1) * b.W] for i in range(1, 8)})
    zellen = {n: krone_golden(c) if n[0] in "FGsk" and n != "steht" else c for n, c in zellen.items()}
    boden = int(np.nonzero(zellen["steht"][..., 3].any(1))[0].max())
    for teil in ("auf", "bruell", "kopf", "ab", "land", "nimmt", *MITTIG):
        s = sc.quelle(f"pl21_loewe_neu_{teil}")
        for i in range(s.shape[1] // 256):
            c = s[:, i * 256:(i + 1) * 256].copy()
            c[c[..., 3] < 128] = 0
            c = sc.krumen_weg(c, 24)
            if teil in MITTIG:
                c = sc.schieben(c, -22, 0)
            if f"{teil}{i}" in IN_DER_LUFT:
                c = sc.schieben(c, 0, boden + 45 - int(np.nonzero(c[..., 3].any(1))[0].max()))
            zellen[f"{teil}{i}"] = c[45:45 + b.H, 6:6 + b.W]
    fest = [zellen[n] for n in ("steht", "liegt", "setzt", "krone", "A1", "A3", "A5", "bruell4", "kopf0", "kopf12")]
    px = np.concatenate([c.reshape(-1, 4) for c in fest])
    farben, zahl = np.unique(px[px[:, 3] > 0][:, :3], axis=0, return_counts=True)
    pal = farben[zahl >= 8].astype(int)
    b.d["animationen"].pop("sprung_krone", None)
    for an in LOEWE:
        b.d["animationen"].pop(an, None)
    ende = max(a["von"] + a["bilder"] for a in b.d["animationen"].values())
    reihen = -(-ende // b.sp)
    b.im = b.im[:reihen * b.H].copy()
    b.orig = b.orig[:reihen * b.H].copy()
    for k in range(ende, reihen * b.sp):
        x = k % b.sp * b.W
        b.im[(reihen - 1) * b.H:, x:x + b.W] = 0
    for an, ablauf in LOEWE.items():
        namen = list(dict.fromkeys(n for n, _ in ablauf))
        neu = [auf_palette(zellen[n], pal) for n in namen]
        if an == "krone_nehmen":
            neu = [punkte_weg(c) for c in neu]
        if an in ("krone_nehmen", "krone_wenden", "krone_sprung", "krone_aufsetzen"):
            neu = [krone_umriss(c) for c in neu]
        if an == "krone_aufsetzen":
            neu = [blauer_stein(c) if n[0] == "G" or n == "krone" else c for n, c in zip(namen, neu)]
            ende_bild = neu[-1]
        b.d["animationen"][an] = {"von": ende, "bilder": 0, "ms": LOEWE_EIGENE_MS.get(an, LOEWE_MS), "schleife": an == "krone_steht"}
        sc.anhaengen(b, an, neu)
        b.anim(an)["folge"] = [namen.index(n) for n, halt in ablauf for _ in range(halt)]
        ende += len(neu)
        print(f"loewe {an}: {len(neu)} Bilder, {len(b.anim(an)['folge']) * b.anim(an)['ms'] / 1000:.2f} s")
    rand_oben(b, RAND_OBEN)
    b.speichern()
    loewe_krone(b, pal, ende_bild)


def loewe_krone(b, pal, ende_bild):
    """Stand und Reden mit Krone (R6-PR-305): zwei PixelLab-Schleifen ab dem letzten Bild von krone_aufsetzen, in derselben
    Zelle wie loewe. Vorher stand hier ein anders gezeichneter Löwe, der Wechsel fiel auf."""
    def zellen(name):
        s = sc.quelle(f"pl21_loewe_krone_{name}")
        for i in range(s.shape[1] // 256 - 1):   # das letzte Bild ist wieder der Anfang
            c = s[:, i * 256:(i + 1) * 256].copy()
            c[c[..., 3] < 128] = 0
            c = sc.krumen_weg(c, 24)[45:45 + 203, 6:6 + b.W]
            yield blauer_stein(krone_umriss(auf_palette(c, pal)))

    bilder = {"idle": [ende_bild, *zellen("idle")], "talk": [ende_bild, *zellen("talk")]}
    alle = bilder["idle"] + bilder["talk"]
    k = Bogen("loewe_krone")
    k.W, k.H = b.W, b.H
    blatt = np.zeros((b.H, b.W * len(alle), 4), np.uint8)
    for i, c in enumerate(alle):
        blatt[RAND_OBEN:, i * b.W:(i + 1) * b.W] = c
    k.im, k.orig = blatt, np.zeros_like(blatt)
    k.sp = len(alle)
    k.d = {
        "bild": [b.W, b.H],
        "animationen": {
            "idle": {"von": 0, "bilder": 8, "ms": 150, "schleife": True, "folge": [0] * 10 + list(range(1, 8))},
            "talk": {"von": 8, "bilder": 8, "ms": 120, "schleife": True},
        },
        "spalten": k.sp,
        "quelle": "tools/nacharbeit/gif21_pixellab.py (loewe_krone)",
    }
    k.speichern()


# Hyäne „lachen“ (Paket P20, 21 Bilder: 0 bis 8 lacht im Sitzen, 9 bis 20 kippt auf den Rücken) in vier Teile zerlegt,
# damit es zur Stimme von W4_VERH_HYA_0350 passt und sie liegen bleibt, bis die Krone rollt. Je Schritt 80 ms.
HYAENE = {
    "lachen_sitzt": [0, 0, 0, 1, 2, 2, 1, 1, 0, 0, 0, 1, 2, 2, 2, 1, 1, 1, 0, 0, 0,   # „Fon... Fondue?“
                     2, 3, 4, 5, 6, 5, 6, 7, 6, 5, 4, 3, 2, 1, 1, 0, 1, 2, 2, 1, 1,   # „Hihi. Nein.“
                     0, 0, 1, 2, 2, 1, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 0,   # „Ich lache nicht.“
                     2, 3, 4, 5, 6, 5, 6, 5, 4, 3, 2,   # „Hihihi.“
                     1, 1, 2, 2, 1, 1, 2, 2, 1, 0, 1, 2, 2, 1, 1, 2],   # „Das war die Nase.“
    "lachen_umfallen": [3, 4, 6, 8, *range(9, 21)],
    "lachen_auf": [18, 17, 16, 15, 14, 12, 10, 9, 8, 7, 4, 3, 2, 1, 0],
}


def hyaene():
    p = R / "game/daten/figuren/hyaene.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    a = d["animationen"]["lachen"]
    if a["bilder"] != 21:
        sys.exit("hyaene lachen: erst Paket P20 (gifs20_pixellab.py) einbauen")
    for an, folge in HYAENE.items():
        d["animationen"][an] = {"von": a["von"], "bilder": 21, "ms": 80, "schleife": False, "folge": folge}
    # Liegt und lacht: eigene Schleife mit strampelnden Beinen (R6-PR-313, vorher zwei Bilder im Wechsel)
    d["animationen"].setdefault("lachen_liegt", {"von": 0, "bilder": 0, "ms": 80, "schleife": True})
    if "folge" in d["animationen"]["lachen_liegt"]:   # alte Fassung zeigte auf die Bilder von lachen
        d["animationen"]["lachen_liegt"] = {"von": 0, "bilder": 0, "ms": 80, "schleife": True}
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    b = Bogen("hyaene")
    fest = np.concatenate([b.get("lachen", i).reshape(-1, 4) for i in range(21)])
    farben, zahl = np.unique(fest[fest[:, 3] > 0][:, :3], axis=0, return_counts=True)
    pal = farben[zahl >= 8].astype(int)
    s = sc.quelle("pl21_hyaene_liegt")
    neu = []
    for i in range(s.shape[1] // 176):
        c = s[51:51 + b.H, i * 176 + 15:i * 176 + 15 + b.W].copy()
        c[c[..., 3] < 128] = 0
        neu.append(auf_palette(sc.krumen_weg(c, 12), pal))
    ersetzen(b, "lachen_liegt", neu, 80, None)
    b.speichern()


# Gänge seit 23.12. aus dem Bauplan des normalen Seitengangs (tools/lauf_rig/seitengang.py): Hüfte, Hosenbeine und
# Fußbahn wie walk; barfuss mit nacktem Fuß, dessen Zehen beim Abrollen flach bleiben; hexenschuss_gehen mit dem
# Rumpf der Hexenschuss-Pose und kurzen, hinkenden Schritten (acht "bob"-Werte).
MAX_GAENGE = {"barfuss": "seitengang_barfuss.json", "hexenschuss_gehen": "seitengang_hexenschuss.json"}


def ersetzen(b, an, neu, ms, folge):
    """Alle Bilder einer Animation durch neue ersetzen (wiederholbar)."""
    a = b.anim(an)
    for i in range(a["bilder"]):
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = 0
    sc.anhaengen(b, an, neu)
    a["ms"] = ms
    if folge:
        a["folge"] = folge
    print(f"{b.fid} {an}: {len(neu)} Bilder ab Zelle {a['von']}, {ms} ms")


def als_kaesemann(an, i, c):
    """Umhang und Maske wie tools/grafik_w4/kaesemann.py main()."""
    k = c.copy()
    K.umhang(k, 0)
    K.maske(k, c, K.AUGE_FEST.get((an, i)))
    return k


def max_():
    b, kaese = Bogen("max"), Bogen("max_kaesemann")
    for an, konf in MAX_GAENGE.items():
        sg = SG.Seitengang(sc.R / "tools/lauf_rig/figuren/max" / konf)
        neu = [sg.bild(p)[0] for p in SG.posen_aus_bahn(sg)]
        ms = sg.k["bahn"]["ms"]
        ersetzen(b, an, neu, ms, None)
        ersetzen(kaese, an, [als_kaesemann(an, i, c) for i, c in enumerate(neu)], ms, None)
    b.speichern()
    kaese.speichern()


if __name__ == "__main__":
    loewe()
    hyaene()
    max_()
