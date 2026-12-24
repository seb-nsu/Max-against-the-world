"""Bestand-Animationen aus dem Fable-Review vom 23.12.2026 (Kapitel 4.1) an den Figurenblättern beheben.

Arbeitet auf dem aktuellen Blatt in game/grafik/figuren/ und ist wiederholbar: Jede Korrektur prüft zuerst, ob sie
schon angewendet ist, ein zweiter Lauf ändert nichts. Viele dieser Blätter ändern auch die offenen Animations-PRs
148–172. Nach deren Merge das Skript einfach erneut laufen lassen.

- R6-AN-105 fledermann_kopfueber laken_werfen: Laken am Zellenrand gerade abgeschnitten → welliger Saum mit Kontur
  innerhalb der Zelle; Stiefel der Posenzellen (abgeschnitten, blaues Band, 2 px zu hoch) aus dem Stand.
- R6-AN-302 kalle kabel: erste Zelle (Hocke an der Kiste) etwa 1,2-mal so groß wie die übrigen → auf deren Höhe
  verkleinert (Fußpunkt bleibt, Farben auf die Palette der Zelle).
- R6-AN-305 zappmann: neue Folge sitzen_reden aus dem Sitzbild mit den sechs Mundstufen von talk (Gesicht hat im
  Sitzen dieselbe Größe und Ansicht, Versatz gemessen). welt_4.gd setzt sie als talk_animation auf dem Sofa.
- R6-AN-102 empfangsdame talk: Kaugummiblase in den Redezellen weg; Kinn und Lippen aus der Kaugummi-Zelle ohne Blase.
- R6-AN-106, R6-AN-303: durchsichtige Löcher und 1-px-Schlitze gefüllt (gerd_glueck blister, laecheln_einfrieren,
  reden_arme; modell_0815 reden_pose; waldemar fussbad; zeldina kiste_schwert; zombie ins_grab, aufstehen).
- Animationsprüfung 24.12. (Stufe B) gerd_glueck laecheln_einfrieren: nackte Brust in den gezeichneten Posen wird
  weißes Hemd, das Wellenmuster im Sakko wird geglättet (Werte wie Paket 9 in tools/nacharbeit/gesten9_pixellab.py,
  damit eigenwerbung, preisschild, blister und laecheln_einfrieren gleich aussehen).
- R6-AN-108 kommissar notieren, notizbuch_zu: Folge beginnt und endet mit dem Buch in der Hand wie im Stand.

Aufruf: python3 tools/nacharbeit/r6_bestand.py
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
N4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])


class Blatt:
    def __init__(self, fid):
        self.fid = fid
        self.pj = R / f"game/daten/figuren/{fid}.json"
        self.pp = R / f"game/grafik/figuren/{fid}.png"
        self.d = json.loads(self.pj.read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.a = np.asarray(Image.open(self.pp).convert("RGBA")).copy()
        self.sp = self.d.get("spalten") or self.a.shape[1] // self.W
        self.png_neu = False
        self.json_neu = False

    def anim(self, name):
        return self.d["animationen"][name]

    def zelle(self, i):
        y, x = (i // self.sp) * self.H, (i % self.sp) * self.W
        return self.a[y:y + self.H, x:x + self.W]

    def zellen_gesamt(self):
        return self.sp * (self.a.shape[0] // self.H)

    def speichern(self):
        if self.png_neu:
            Image.fromarray(self.a).save(self.pp)
        if self.json_neu:
            self.pj.write_text(json.dumps(self.d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return self.png_neu or self.json_neu


def _oben(z):
    return int(np.nonzero((z[..., 3] > 0).any(1))[0][0])


def _hoehe(z):
    ys = np.nonzero((z[..., 3] > 0).any(1))[0]
    return int(ys[-1] - ys[0] + 1)


# ---------------------------------------------------------------------------------------------- R6-AN-105
def fledermann_laken():
    b = Blatt("fledermann_kopfueber")
    an = b.anim("laken_werfen")
    W, H = b.W, b.H
    ys, xs = np.mgrid[0:H, 0:W]
    for j in range(an["bilder"]):
        i = an["von"] + j
        z = b.zelle(i)
        al = z[..., 3] > 0
        bereich = np.zeros_like(al)
        bereich[120:, :100] = True   # Laken fliegt unten links, sonst ist dort nichts von der Figur
        if not (al[:, 0] & bereich[:, 0]).any() and not (al[-1] & bereich[-1]).any():
            continue
        lum = z[..., :3].astype(int).sum(2)
        hell = al & (lum > 330) & bereich
        laken = ndimage.binary_dilation(hell, N4, iterations=2) & al & bereich
        rand = laken & ~ndimage.binary_erosion(al, N4) & (lum < 330)
        saum = np.median(z[rand][:, :3], axis=0).astype(np.uint8) if rand.sum() > 5 else np.array([38, 43, 68])
        tl = 4.0 + 2.0 * np.sin(ys / 4.3 + i)
        tb = 4.0 + 2.0 * np.sin(xs / 4.7 + 1.3 * i)
        weg = al & bereich & (((xs < tl) & (ys >= 162)) | ((xs < 2) & (ys < 162)) | (ys > H - 1 - tb))
        weg |= al & bereich & ((xs + (H - 1 - ys)) < 14)   # Ecke unten links rund
        z[weg] = 0
        neu_rand = bereich & ~weg & ndimage.binary_dilation(weg, N4) & (z[..., 3] > 0)
        z[neu_rand, :3] = saum
        z[neu_rand, 3] = 255
        lab, n = ndimage.label(z[..., 3] > 0, np.ones((3, 3)))
        for k in range(1, n + 1):
            if (lab == k).sum() < 12:
                z[lab == k] = 0
        b.png_neu = True
    # Stiefel: Posenzellen beginnen in Zeile 0 (Stand in Zeile 2)
    stand = b.zelle(an["von"]).copy()
    soll = _oben(stand)
    for j in range(1, an["bilder"]):
        z = b.zelle(an["von"] + j)
        if _oben(z) >= soll:
            continue
        blau = ((z[:20, 60:115, 2].astype(int) > z[:20, 60:115, 0].astype(int) + 12) & (z[:20, 60:115, 3] > 0)).sum()
        if blau > 20:   # eigene Stiefel mit blauem Band und abgeschnitten: aus dem Stand übernehmen
            z[:20, 60:115] = stand[:20, 60:115]
        else:   # Stand-Stiefel, nur zu hoch: Zelle nach unten schieben
            d = soll - _oben(z)
            z[d:] = z[:-d].copy()
            z[:d] = 0
        b.png_neu = True
    return b.speichern()


# ---------------------------------------------------------------------------------------------- R6-AN-302
def _verkleinern(c, s):
    al = c[..., 3] > 0
    ys, xs = np.nonzero(al)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    teil = c[y0:y1, x0:x1].astype(np.float32)
    pm = teil.copy()
    pm[..., :3] *= pm[..., 3:4] / 255
    nh, nw = round((y1 - y0) * s), round((x1 - x0) * s)
    kl = np.stack([np.asarray(Image.fromarray(pm[..., k], "F").resize((nw, nh), Image.LANCZOS)) for k in range(4)], -1)
    a = kl[..., 3]
    rgb = np.where(a[..., None] > 1, kl[..., :3] * 255 / np.maximum(a[..., None], 1), 0)
    pal = np.unique(c[al][:, :3], axis=0).astype(np.float32)
    idx = np.argmin(((rgb.reshape(-1, 1, 3) - pal[None]) ** 2).sum(2), 1)
    neu = np.zeros((nh, nw, 4), np.uint8)
    neu[..., :3] = pal[idx].reshape(nh, nw, 3)
    neu[..., 3] = np.where(a > 110, 255, 0)
    out = np.zeros_like(c)
    nx0 = int(round((x0 + x1) / 2 - nw / 2))
    out[y1 - nh:y1, nx0:nx0 + nw] = neu
    return out


def kalle_kabel():
    b = Blatt("kalle")
    an = b.anim("kabel")
    hoehen = [_hoehe(b.zelle(an["von"] + j)) for j in range(an["bilder"])]
    hocke = sorted(h for h in hoehen if h < 160)   # Hocke an der Kiste: 146 bis 147 px
    if not hocke or hoehen[0] <= hocke[-1] + 6:
        return False
    z = b.zelle(an["von"])
    z[:] = _verkleinern(z.copy(), float(np.median(hocke)) / hoehen[0])
    b.png_neu = True
    return b.speichern()


# ---------------------------------------------------------------------------------------------- R6-AN-305
ZAPP_MUND = (31, 42, 103, 126)   # Zeilen und Spalten von Mund und Kinn im Stand (talk)
ZAPP_VERSATZ = (34, -76)          # vom Stand-Gesicht zum Sitz-Gesicht (Brille und Mund gemessen)


def zappmann_sitzen_reden():
    b = Blatt("zappmann")
    if "sitzen_reden" in b.d["animationen"]:
        return False
    si = b.anim("sitzen")
    sitz = b.zelle(si["von"] + si.get("folge", [0])[0]).copy()
    talk = b.anim("talk")
    frei = max(v["von"] + v["bilder"] for v in b.d["animationen"].values())
    if frei + talk["bilder"] > b.zellen_gesamt():
        raise SystemExit("zappmann: kein Platz im Blatt für sitzen_reden")
    y0, y1, x0, x1 = ZAPP_MUND
    dy, dx = ZAPP_VERSATZ
    for j in range(talk["bilder"]):
        t = b.zelle(talk["von"] + j)
        n = sitz.copy()
        teil = t[y0:y1, x0:x1]
        ziel = n[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
        m = (teil[..., 3] > 0) & (ziel[..., 3] > 0)
        ziel[m] = teil[m]
        b.zelle(frei + j)[:] = n
    b.d["animationen"]["sitzen_reden"] = {
        "von": frei, "bilder": talk["bilder"], "ms": talk["ms"], "schleife": True, "folge": list(talk["folge"]),
    }
    b.png_neu = b.json_neu = True
    return b.speichern()


# ---------------------------------------------------------------------------------------------- R6-AN-102
def _rosa(c):
    r, g, bl = (c[..., k].astype(int) for k in range(3))
    m = (c[..., 3] > 0) & (r > 200) & (bl > 150) & (g < 170)
    m[:, :70] = False
    m[:20] = False
    m[45:] = False
    return m


def empfangsdame_talk():
    b = Blatt("empfangsdame")
    ka = b.anim("kaugummi")
    kandidaten = [b.zelle(ka["von"] + j) for j in range(ka["bilder"])]
    ohne = min(kandidaten, key=lambda z: _rosa(z).sum())
    if _rosa(ohne).sum() > 5:
        raise SystemExit("empfangsdame: keine Kaugummi-Zelle ohne Blase gefunden")
    an = b.anim("talk")
    for j in range(an["bilder"]):
        z = b.zelle(an["von"] + j)
        blase = _rosa(z)
        if not blase.any():
            continue
        m = (ndimage.binary_dilation(blase, np.ones((3, 3))) & (z[..., 3] > 0)
             & ~(z[..., :3].astype(int).sum(2) > 500)) | blase
        z[m] = ohne[m]
        b.png_neu = True
    return b.speichern()


# ---------------------------------------------------------------------------------------- R6-AN-106, 303
def loecher_fuellen(c, max_flaeche=12, duenn=True, hell=False):
    """Durchsichtige Löcher (eingeschlossen, klein oder 1 px dünn) und 1-px-Schlitze mit Nachbarfarben füllen.
    Wiederholt, bis nichts mehr zu füllen ist (eine Füllung kann einen neuen 1-px-Schlitz schließen)."""
    summe = 0
    for _ in range(6):
        n = _loecher_einmal(c, max_flaeche, duenn, hell)
        summe += n
        if not n:
            break
    return summe


def _loecher_einmal(c, max_flaeche, duenn, hell):
    al = c[..., 3] > 0
    gef = ndimage.binary_fill_holes(al) & ~al
    lab, _ = ndimage.label(gef)
    weg = np.zeros_like(al)
    for k, sl in enumerate(ndimage.find_objects(lab), 1):
        teil = lab[sl] == k
        if teil.sum() <= max_flaeche or (duenn and not ndimage.binary_opening(teil, np.ones((2, 2))).any()):
            weg[sl] |= teil
    o = np.pad(al, 1)
    senk = o[:-2, 1:-1] & o[2:, 1:-1]
    waag = o[1:-1, :-2] & o[1:-1, 2:]
    innen = ndimage.binary_erosion(ndimage.binary_closing(al, np.ones((5, 5))), np.ones((3, 3)))
    weg |= ~al & (senk | waag) & innen
    rest = weg.copy()
    if hell:   # Pailletten: Lichter gingen beim Freistellen verloren, mit dem hellsten Nachbarn füllen
        lum = c[..., :3].astype(int).sum(2)
        for y, x in zip(*np.nonzero(rest)):
            best = None
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < c.shape[0] and 0 <= xx < c.shape[1] and c[yy, xx, 3] > 0 and not rest[yy, xx]:
                        if best is None or lum[yy, xx] > lum[best]:
                            best = (yy, xx)
            if best:
                c[y, x] = c[best]
                rest[y, x] = False
    for _ in range(20):
        if not rest.any():
            break
        for dy, dx in [(-1, 0), (0, -1), (0, 1), (1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)]:
            al = c[..., 3] > 0
            nb = np.roll(np.roll(al, dy, 0), dx, 1)
            ziel = rest & nb
            if ziel.any():
                quelle = np.roll(np.roll(c, dy, 0), dx, 1)
                c[ziel] = quelle[ziel]
                c[ziel, 3] = 255
                rest &= ~ziel
    return int(weg.sum())


LOECHER = [
    ("gerd_glueck", "blister", None, {"hell": True}),
    ("gerd_glueck", "laecheln_einfrieren", None, {"hell": True}),
    ("gerd_glueck", "reden_arme", None, {"hell": True}),
    ("modell_0815", "reden_pose", None, {"max_flaeche": 0, "duenn": False}),
    ("waldemar", "fussbad", [2, 4], {}),
    ("zeldina", "kiste_schwert", [7], {}),
    ("zombie", "ins_grab", None, {"max_flaeche": 0, "duenn": False}),
    ("zombie", "aufstehen", None, {"max_flaeche": 0, "duenn": False}),
]


def loecher():
    geaendert = []
    blaetter = {}
    for fid, name, nur, kw in LOECHER:
        b = blaetter.setdefault(fid, Blatt(fid))
        an = b.anim(name)
        for j in (nur if nur is not None else range(an["bilder"])):
            if loecher_fuellen(b.zelle(an["von"] + j), **kw):
                b.png_neu = True
    for fid, b in blaetter.items():
        if b.speichern():
            geaendert.append(fid)
    return geaendert


# ---------------------------------------------------------------------------------------------- R6-AN-108
KOMMISSAR_FOLGEN = {
    # Bild 2 = Buch geschlossen in der Hand (wie der Stand), 3 und 4 = schreiben; 0 und 1 (Hände in den Taschen) fallen weg
    "notieren": [2, 2, 3, 3, 4, 3, 4, 3, 4, 3, 4, 3, 2, 2],
    # Bild 1 = Buch zugeklappt in der Hand; endet dort statt mit den Händen in den Taschen
    "notizbuch_zu": [0, 0, 1, 1, 1, 1],
}


def kommissar_folgen():
    b = Blatt("kommissar")
    for name, folge in KOMMISSAR_FOLGEN.items():
        if b.anim(name).get("folge") != folge:
            b.anim(name)["folge"] = folge
            b.json_neu = True
    return b.speichern()


# ------------------------------------------------------------------------- Gerd: Hemd und Sakko (Stufe B)
# Wie Paket 9: Haut ab der Hemdzeile im Brustkasten wird Hemd, linke Randspalte Schatten; Hände per Kasten ausgenommen.
# (Bilder, erste Hemdzeile, Brustkasten x0, y0, x1, y1, Ausschlusskästen)
GERD_HEMD = {"laecheln_einfrieren": ((1, 2), 50, (66, 46, 90, 78), [(85, 74, 120, 95)])}
HEMD_WEISS, HEMD_SCHATTEN = (243, 245, 250, 255), (187, 188, 212, 255)
STOFF_LILA = [(125, 57, 171), (100, 42, 144), (171, 95, 216), (223, 149, 247)]
STOFF_MUSTER = [(38, 43, 68)]


def _farben(c, farben):
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m |= (c[..., 3] > 0) & np.all(c[..., :3] == f, axis=-1)
    return m


def _kasten(shape, x0, y0, x1, y1):
    m = np.zeros(shape[:2], bool)
    m[y0:y1, x0:x1] = True
    return m


def gerd_hemd():
    b = Blatt("gerd_glueck")
    for name, (bilder, ab, kasten, ohne) in GERD_HEMD.items():
        an = b.anim(name)
        for j in bilder:
            c = b.zelle(an["von"] + j)
            alt = c.copy()
            haut = (c[..., 3] > 0) & (c[..., 0] > 200) & (c[..., 1] > 150)
            m = haut & (c[..., 0].astype(int) > c[..., 1].astype(int) + 30) & _kasten(c.shape, *kasten)
            for k in ohne:
                m &= ~_kasten(c.shape, *k)
            m[:ab] = False
            c[m] = HEMD_WEISS
            rand = m.copy()
            rand[:, 1:] = m[:, 1:] & ~m[:, :-1]
            c[rand] = HEMD_SCHATTEN
            # Sakko: dunkelblaue Musterpixel mit überwiegend lila Umgebung bekommen die nächste Lilafarbe
            # (wiederholt, bis nichts mehr kippt, damit ein zweiter Lauf nichts ändert)
            for _ in range(20):
                lila = _farben(c, STOFF_LILA)
                muster = _farben(c, STOFF_MUSTER) & ndimage.binary_erosion(c[..., 3] > 0, iterations=2)
                muster &= ndimage.uniform_filter(lila.astype(float), 5) > 0.35
                if not muster.any():
                    break
                _, (iy, ix) = ndimage.distance_transform_edt(~lila, return_indices=True)
                c[muster] = c[iy[muster], ix[muster]]
            if not np.array_equal(alt, c):
                b.png_neu = True
    return b.speichern()


if __name__ == "__main__":
    for f in (fledermann_laken, kalle_kabel, zappmann_sitzen_reden, empfangsdame_talk, loecher, kommissar_folgen,
              gerd_hemd):
        print(f"{f.__name__}: {f() or 'unverändert'}")
