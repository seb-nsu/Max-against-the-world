"""Animationsfunde aus der externen Prüfung (ALLE_FUNDE.csv, Teil H) an den Figurenbögen beheben (ab 12.12.2026).

Jede Korrektur ist eine Funktion mit der Fundnummer. Das Skript liest die Bögen und Figurendaten aus dem Stand vor
der Nacharbeit (Git-Stand BASIS) und wendet alle Korrekturen der Reihe nach an; es ist damit wiederholbar und
überschreibt nur die Figuren, die es selbst bearbeitet. Neue Gänge aus dem 3D-Modell stehen in eigenen Skripten
(max_vorngang.py), Gänge aus dem Teile-Rig in tools/lauf_rig/.

Aufruf: python3 tools/nacharbeit/prueffunde_animation.py   (wendet immer alle Korrekturen an)
Danach: python3 tools/schritt.py (Schrittweiten), python3 tools/alles_pruefen.py --erzeugen
"""
import io
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
BASIS = "2953638e"   # main vor der Nacharbeit (PR 120)
_bogen = {}


def _git(pfad):
    return subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:{pfad}"], capture_output=True, check=True).stdout


class Bogen:
    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads(_git(f"game/daten/figuren/{fid}.json"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(io.BytesIO(_git(f"game/grafik/figuren/{fid}.png"))).convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)

    def _xy(self, an, i):
        k = self.d["animationen"][an]["von"] + i
        return (k % self.sp) * self.W, (k // self.sp) * self.H

    def get(self, an, i):
        x, y = self._xy(an, i)
        return self.im[y:y + self.H, x:x + self.W].copy()

    def put(self, an, i, c):
        x, y = self._xy(an, i)
        self.im[y:y + self.H, x:x + self.W] = c

    def anim(self, an):
        return self.d["animationen"][an]

    def speichern(self):
        if not np.array_equal(self.im, self.orig):
            Image.fromarray(self.im).save(R / "game/grafik/figuren" / f"{self.fid}.png", optimize=True)
        (R / "game/daten/figuren" / f"{self.fid}.json").write_text(
            json.dumps(self.d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def bogen(fid):
    if fid not in _bogen:
        _bogen[fid] = Bogen(fid)
    return _bogen[fid]


def unten(c):
    return int(np.nonzero(c[..., 3].any(1))[0].max())


def strecken(c, cut, d):
    """Zeilen ab cut um d nach unten schieben, die Lücke mit Zeile cut füllen (Beine länger, Fuß auf den Boden)."""
    if d <= 0:
        return c
    n = c.copy()
    n[cut + d:] = c[cut:c.shape[0] - d]
    n[cut:cut + d] = c[cut]
    return n


def gruen(c):
    c = c.astype(int)
    return (c[..., 3] > 0) & (c[..., 1] > c[..., 0] + 30)


# ---------------------------------------------------------------- Stufe A (Demo: Prolog und Welt 1)

def nr_906():
    """Waldemar Fußbad: Einstieg 0–1 nur einmal, danach nur die Badeposen, am Ende über 1 heraus; Zuber in 1 an den
    Zuber von 2 (21 px nach links)."""
    b = bogen("waldemar")
    c = b.get("fussbad", 1).astype(int)
    H, W = c.shape[:2]
    a = c[..., 3] > 0
    g = gruen(c)
    nah = ndimage.binary_dilation(g, iterations=2)
    yy, xx = np.mgrid[0:H, 0:W]
    zuber = a & (xx >= 176) & (yy >= 261) & ~g & ~(nah & (yy < 269))
    lab, n = ndimage.label(zuber)
    zuber = lab == 1 + int(np.argmax(ndimage.sum(zuber, lab, range(1, n + 1))))
    dx = -21
    neu = c.copy()
    neu[zuber] = 0
    versetzt, m = np.zeros_like(c), np.zeros_like(zuber)
    versetzt[:, :W + dx], m[:, :W + dx] = c[:, -dx:], zuber[:, -dx:]
    setzen = m & ~g & (neu[..., 3] == 0)
    neu[setzen] = versetzt[setzen]
    b.put("fussbad", 1, neu.astype(np.uint8))
    a = b.anim("fussbad")
    a["folge"] = [0, 1, 1, 2, 3, 3, 2, 4, 4, 2, 5, 5, 5, 2, 3, 3, 2, 4, 2, 1]   # 3,2 s wie die Geste
    a["schleife"] = False


def nr_929():
    """Humbert Keller: Bild 4 (Rücken) aus der Folge."""
    bogen("humbert").anim("keller")["folge"] = [0, 0, 1, 2, 3, 5, 5, 6, 7, 8, 9, 9]


def nr_942():
    """Schmied Schweiß abwischen: in 1–6 standen die Stiefel 3 bis 4 px höher als in 0; Beine bis zum Boden."""
    b = bogen("schmied")
    b0 = unten(b.get("schweiss_abwischen", 0))
    for i in range(1, 7):
        c = b.get("schweiss_abwischen", i)
        b.put("schweiss_abwischen", i, strecken(c, 196, b0 - unten(c)))


def nr_902():
    """Huhn plustern: Auge und dunkle Federgruppen aus 0 in 1 und 2 übernehmen (Kopf in 1 eine Spalte links und
    drei Zeilen höher), nur auf Pixel innerhalb der Silhouette."""
    b = bogen("huhn")
    c0 = b.get("plustern", 0).astype(int)
    dunkel = (c0[..., 3] > 0) & (np.abs(c0[..., :3] - (62, 39, 49)).sum(2) == 0)
    innen = {(190, 74, 47), (115, 62, 57)}
    for i, (kdx, kdy) in ((1, (-1, -3)), (2, (0, 0))):
        c = b.get("plustern", i)
        for y, x in zip(*np.nonzero(dunkel)):
            dx, dy = (kdx, kdy) if (17 <= y <= 22 and 31 <= x <= 40) else (0, 0)
            ty, tx = y + dy, x + dx
            if not (17 <= y <= 22 and 31 <= x <= 40) and not (33 <= y <= 46 and 8 <= x <= 32):
                continue
            if 0 <= ty < c.shape[0] and 0 <= tx < c.shape[1] and tuple(c[ty, tx, :3]) in innen and c[ty, tx, 3]:
                c[ty, tx] = (62, 39, 49, 255)
        b.put("plustern", i, c)


def nr_812():
    """Opa kopf_kratzen: In 4–7 stand der Arm gestreckt in der Luft. Neu: Kontaktpose 3 halten, die Finger kratzen im
    Haar (Handblock 1–2 px auf und ab, Handgelenk wächst mit), Rückweg über 3 vor 2."""
    b = bogen("opa")
    c3 = b.get("kopf_kratzen", 3)
    x0, x1, y0, y1 = 99, 108, 24, 42      # nur Hand und Finger, das Brillenband (ab x 108) bleibt liegen
    for i, dy in zip((4, 5, 6, 7), (1, 2, 1, 2)):
        n = c3.copy()
        blk = c3[y0:y1, x0:x1]
        n[y0 - dy:y1 - dy, x0:x1] = np.where(blk[..., 3:4] > 0, blk, n[y0 - dy:y1 - dy, x0:x1])
        for y in range(y1 - dy, y1):
            n[y, x0:x1] = np.where(c3[y1 - 1, x0:x1, 3:4] > 0, c3[y1 - 1, x0:x1], n[y, x0:x1])
        b.put("kopf_kratzen", i, n)
    b.anim("kopf_kratzen")["folge"] = [0, 1, 2, 3, 4, 5, 6, 7, 4, 5, 6, 3, 2, 1, 0]


def nr_813():
    """Pixel aufwachen/hinlegen (auch Nr 814): Bild 3 sackte nach dem halben Aufrichten wieder ab. Es entfällt in
    beiden Richtungen; die Zeit geht an das Bild mit der vorgestellten Pfote."""
    b = bogen("pixel")
    for an, weg, mehr in (("aufwachen", 3, 4), ("hinlegen", 7, 6)):
        f = b.anim(an)["folge"]
        n = f.count(weg)
        f = [k for k in f if k != weg]
        i = f.index(mehr)
        b.anim(an)["folge"] = f[:i] + [mehr] * n + f[i:]


def nr_898():
    """Zauberbesen max_wegfegen: Zwischen 3 (Besen liegt links unter Max' Schuh) und 4 (Besen steht rechts aufrecht)
    fehlte der Weg. Bild 4 bekommt den Besen auf halber Strecke, noch geneigt (der aufrechte Besen aus 4, um 35 Grad
    gekippt); aufrecht steht er erst in 5."""
    b = bogen("zauberbesen")
    c = b.get("max_wegfegen", 4)
    lab, _ = ndimage.label(c[..., 3] > 0)
    besen = lab == lab[175, 150]
    ys, xs = np.nonzero(besen)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    stueck = np.where(besen[y0:y1, x0:x1, None], c[y0:y1, x0:x1], 0).astype(np.uint8)
    rest = c.copy()
    rest[besen] = 0
    # Drehpunkt unten Mitte; im Bild nach rechts kippen (Stiel zeigt nach rechts oben wie in 3)
    gross = Image.fromarray(stueck)
    pad = Image.new("RGBA", (gross.width * 4, gross.height * 2), (0, 0, 0, 0))
    px, py = pad.width // 2 - gross.width // 2, pad.height // 2 - gross.height
    pad.paste(gross, (px, py))
    gedreht = np.asarray(pad.rotate(-35, resample=Image.NEAREST, center=(pad.width // 2, pad.height // 2)))
    gy, gx = np.nonzero(gedreht[..., 3] > 0)
    # tiefster Punkt auf den Boden, Besenkopf auf halber Strecke zwischen 3 (≈60) und 5 (≈150)
    unten_y = gy.max()
    kopf_x = int(gx[gy >= unten_y - 20].mean())
    neu = rest.copy()
    dx, dy = 104 - kopf_x, (y1 - 1) - unten_y
    for yy, xx in zip(gy, gx):
        ty, tx = yy + dy, xx + dx
        if 0 <= ty < c.shape[0] and 0 <= tx < c.shape[1] and neu[ty, tx, 3] == 0:
            neu[ty, tx] = gedreht[yy, xx]
    b.put("max_wegfegen", 4, neu)


def nr_911():
    """Zeldina kiste_schwert: Absetzen, Loslassen und Hochführen fielen auf eine Bildgrenze (2 → 3), und die ganze
    Folge stand 10 px links vom Ruhebild. Neu: Hinweg 2 → 7 → 6 → 3 (Kontaktpose mit Schwert an der Kiste, rückwärts);
    alle Bilder 10 px nach rechts auf Saum und Stiefel des Ruhebilds, Bild 7 nur 6 px (dort stand die Kiste 4 px
    weiter rechts als in 3–6). In 7 ragte die Klinge dann über den Zellrand; sie wird um 6 px gekürzt (Spitze bleibt, ein Stück Klinge vor der Spitze fällt weg)."""
    b = bogen("zeldina")
    for i in range(b.anim("kiste_schwert")["bilder"]):
        c = b.get("kiste_schwert", i)
        dx = 6 if i == 7 else 10   # in 7 stand die Kiste 4 px weiter rechts als in 3–6
        n = np.zeros_like(c)
        n[:, dx:] = c[:, :-dx]
        if i == 7:
            n[:163, 170:] = c[:163, 170:]
            n[:163, 170:][c[:163, 170:, 3] == 0] = 0
        assert c[..., 3][:, -dx:].sum() == 0 or i == 7, f"Bild {i} ragt über den Rand"
        b.put("kiste_schwert", i, n)
    b.anim("kiste_schwert")["folge"] = [0, 1, 2, 7, 6, 3, 4, 4, 5, 6, 7, 8, 9, 9]


def nr_912():
    """Toadi walk: Im Spiel ist „walk“ nur sein Rennen (Dorfplatz, Regie „Rennen-Animation von rechts“, Tempo ×2),
    die Flugphase bleibt also. In den Kontaktbildern 2 und 6 schwebte aber auch der tiefste Schuh 3 bzw. 4 px über
    der Bodenlinie des Ruhebilds; dort sitzt die Figur jetzt auf (ganzes Bild tiefer, Körper federt beim Aufsetzen)."""
    b = bogen("toadi")
    boden = unten(b.get("idle", 0))
    for i in (2, 6):
        c = b.get("walk", i)
        d = boden - unten(c)
        n = np.zeros_like(c)
        n[d:] = c[:c.shape[0] - d]
        b.put("walk", i, n)


def nr_1410():
    """Pixel im Ziegenfell, gehen (mit Nr 936): Im Ruhebild trägt Pixel einen langen Schwanz, in den Gehbildern nur
    einen Stummel; dazu violette Linien am Kopf und ein eckiger Fellblock in Bild 4. Sebastian 12.12.: die Beine
    bewegten sich nur auf der Stelle. Neu: alle acht Gehbilder aus dem Ruhebild S (Schwanz, Kopf und Fell wie S),
    die vier kurzen Beine einzeln als Gang im Passgang-Takt (hinten nah, vorn nah, hinten fern, vorn fern, je zwei
    Bilder versetzt): fünf Bilder Stand, der Fuß wandert dabei 12 px nach hinten, drei Bilder Schwung mit
    Anheben 2–3 px nach vorn. Der Körper federt 1 px. Gemalte Meshy-Versuche (12.12., 81 Credits) hielten die
    Beine nicht ein, deshalb dieser Weg."""
    b = bogen("pixel_ziege")
    S = b.get("idle", 0)
    a = S[..., 3] > 0
    UMRISS = (38, 43, 68, 255)
    # Beinzonen im Ruhebild: x von, x bis, erste Beinzeile (darüber Körper), Phase im Zyklus (Bilder), nahe Seite
    # (12.12. abends: vorn nah ist das Bein bei x 64–75, es reicht bis zur untersten Zeile; vorher vertauscht)
    beine = {"hinten_nah": (28, 41, 53, 0, True), "vorn_nah": (64, 77, 54, 2, True),
             "hinten_fern": (41, 52, 54, 4, False), "vorn_fern": (77, 87, 54, 6, False)}
    stuecke, ansatz = {}, {}
    koerper = S.copy()
    for name, (x0, x1, oben, _, _) in beine.items():
        m = np.zeros(a.shape, bool)
        m[oben:, x0:x1] = a[oben:, x0:x1]
        lab, _ = ndimage.label(m)
        m = np.isin(lab, [l for l in np.unique(lab[57:]) if l])   # nur Stücke, die bis zum Boden reichen
        st = np.zeros_like(S)
        st[m] = S[m]
        stuecke[name] = st
        an = np.zeros_like(S)
        an[oben - 4:oben, x0:x1] = S[oben - 4:oben, x0:x1]       # Ansatz unter dem Fell, liegt hinter dem Körper
        ansatz[name] = an
        koerper[m] = 0
        # Körper unten schließen, wo ein nahes Bein abging (ferne Beine liegen dahinter und schließen selbst)
        for x in (range(x0, x1) if beine[name][4] else ()):
            if a[oben - 1, x] and m[oben, x]:
                koerper[oben, x] = UMRISS
    # Sebastian 12.12. 16:12: die Beine müssen fest am Körper ansitzen, und der Gang war zu schnell. Deshalb
    # werden die Beine nicht mehr verschoben, sondern um die Hüfte geschert: die oberste Zeile bleibt am Körper
    # (und federt mit ihm), nach unten wächst der Versatz bis zum Fuß; im Schwung wird das Bein von unten gestaucht.
    stand, schwung, weg = 5, 3, 10
    hub = [2, 3, 2]
    federn = [0, -1, -1, 0, 0, -1, -1, 0]
    BODEN = int(np.nonzero(a.any(1))[0].max())

    def lage(name, f):
        ph = (f - beine[name][3]) % 8
        if ph < stand:
            return weg / 2 - weg * ph / (stand - 1), 0
        k = ph - stand + 1
        return -weg / 2 + weg * k / (schwung + 1), hub[k - 1]

    def bein(name, f):
        x0, x1, oben, _, _ = beine[name]
        hufte = oben - 4
        st = stuecke[name].copy()
        st[hufte:oben] = ansatz[name][hufte:oben]
        dx, hoch = lage(name, f)
        aus = np.zeros_like(S)
        # Zielzeile -> Quellzeile (umgekehrt abgebildet, damit beim Stauchen keine Zeile leer bleibt)
        quellen = np.arange(hufte, BODEN + 1)
        tt = (quellen - hufte) / (BODEN - hufte)
        ziele = quellen + federn[f] * (1 - tt) - hoch * tt
        for yy in range(hufte - 1, BODEN + 1):
            if yy < ziele[0] - 0.5 or yy > ziele[-1] + 0.5:
                continue
            i = int(np.argmin(np.abs(ziele - yy)))
            neu_z = np.roll(st[quellen[i]], round(dx * tt[i]), 0)
            m = neu_z[..., 3] > 0
            aus[yy][m] = neu_z[m]
        return aus

    def legen(n, st, vorne):
        m = st[..., 3] > 0
        if not vorne:
            m &= n[..., 3] == 0
        n[m] = st[m]

    for f in range(8):
        n = np.zeros_like(S)
        legen(n, np.roll(koerper, federn[f], 0), True)
        for name in beine:                                   # ferne Beine hinter den Körper
            if not beine[name][4]:
                legen(n, bein(name, f), False)
        for name in ("hinten_nah", "vorn_nah"):              # nahe Beine vor den Körper
            legen(n, bein(name, f), True)
        b.put("gehen", f, n)
    b.anim("gehen")["ms"] = 80       # Sebastian 12.12.: 30 ms zu schnell, die langsame Fassung passte


def _verschieben(c, dx):
    n = np.zeros_like(c)
    if dx >= 0:
        n[:, dx:] = c[:, :c.shape[1] - dx]
    else:
        n[:, :dx] = c[:, -dx:]
    return n


def _entsprenkeln(c, palette):
    """Einzelne dunkle Sprenkel im Inneren (Reste der Verkleinerung) durch die Nachbarfarbe ersetzen und alle Farben
    auf die nächste Farbe der Ruhebild-Palette setzen, damit die Bilder farblich zum Ruhebild passen."""
    n = c.copy()
    a = c[..., 3] > 0
    rgb = c[..., :3].astype(int)
    dunkel = a & (rgb.sum(2) < 200)
    innen = ndimage.binary_erosion(a, np.ones((3, 3)))
    nachbarn = ndimage.convolve(dunkel.astype(int), np.ones((3, 3), int), mode="constant") - dunkel
    sprenkel = dunkel & innen & (nachbarn <= 1)
    for y, x in zip(*np.nonzero(sprenkel)):
        feld = rgb[y - 1:y + 2, x - 1:x + 2].reshape(-1, 3)
        hell = feld[feld.sum(1) >= 200]
        if len(hell):
            n[y, x, :3] = np.median(hell, 0).astype(np.uint8)
    # Innere Linien (Sebastian 12.12. 16:27: dunkle Ränder an Armen, Beinen, Gesicht, Kännchen, Wedel und
    # Stacheln störten): fast schwarze Pixel im Inneren werden eine dunklere Stufe der Nachbarfarbe, wie im
    # gemalten Ruhebild; nur der Außenumriss bleibt dunkel.
    rgb = n[..., :3].astype(int)
    dunkel = a & (rgb.sum(2) < 200)
    aussen = a & ~ndimage.binary_erosion(a, np.ones((3, 3)))
    for y, x in zip(*np.nonzero(dunkel & ~aussen)):
        feld = rgb[max(0, y - 2):y + 3, max(0, x - 2):x + 3].reshape(-1, 3)
        hell = feld[feld.sum(1) >= 200]
        if len(hell):
            n[y, x, :3] = (np.median(hell, 0) * 0.62).astype(np.uint8)
    pal = palette.astype(int)
    farben = n[..., :3].reshape(-1, 3).astype(int)
    idx = np.argmin(((farben[:, None, :] - pal[None, :, :]) ** 2).sum(2), 1)
    n[..., :3] = np.where(a[..., None], pal[idx].reshape(n.shape[0], n.shape[1], 3), n[..., :3]).astype(np.uint8)
    return n


def nr_944():
    """Smaugi kram_hergeben. Sebastian 12.12.: das Kännchen sprang, die Bilder wirkten mit schwarzen Stellen und
    verschwimmenden Übergängen anders als das Ruhebild. Die sechs Bilder sind mit Gemini im Stil des Ruhebilds neu
    gemalt (Vorlagen: Ruhebild, alter Bogen je Bild; Bild 1 als Zwischenbild aus 0 und 2), freigestellt, auf
    Spielgröße gebracht und an Schwanz und Boden des Ruhebilds ausgerichtet (Quellen: quellen/smaugi_kram/,
    Rohbilder unter assets/max/generiert/gemini/welt-1/smaugi_kram). Hier nur Farben: je Bild 40 Farben, Farben
    nahe am Ruhebild werden zu dessen Farbe. Bild 3 (Wedel ohne Griff) ist Bild 4, die Folge bleibt wie gehabt."""
    b = bogen("smaugi")
    S = b.get("idle", 0)
    farben, anzahl = np.unique(S[S[..., 3] > 0][:, :3], axis=0, return_counts=True)
    ruhe = farben[anzahl >= 8].astype(int)
    q = Path(__file__).resolve().parent / "quellen" / "smaugi_kram"
    for i, datei in enumerate(("kram_0", "kram_1", "kram_2", "kram_4", "kram_4", "kram_5")):
        c = np.asarray(Image.open(q / f"{datei}.png").convert("RGBA")).copy()
        if datei in ("kram_1", "kram_2"):
            # Gemini malte Schwanz und Sitzfläche dieser zwei Bilder grob gerastert: Unterkörper aus Bild 4
            # (gleiche Sitzhaltung), Bild selbst wie die anderen ohne Seitenversatz
            c = _verschieben(c, 5)
            unten = np.asarray(Image.open(q / "kram_4.png").convert("RGBA"))
            c[178:, :150] = unten[178:, :150]
        a = c[..., 3] > 0
        rgb = Image.fromarray(c[..., :3]).quantize(40, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        rgb = np.asarray(rgb.convert("RGB")).astype(int)
        flach = rgb.reshape(-1, 3)
        dist = ((flach[:, None, :] - ruhe[None]) ** 2).sum(2)
        nah = dist.min(1) < 30 ** 2
        flach[nah] = ruhe[dist.argmin(1)[nah]]
        c[..., :3] = np.where(a[..., None], flach.reshape(rgb.shape), 0).astype(np.uint8)
        b.put("kram_hergeben", i, c)
    a = b.anim("kram_hergeben")
    a["folge"] = [4 if i == 3 else i for i in a["folge"]]


def _zopf_stelle(c, tm):
    """Ort des Haarbüschels (Form von Bild 0) im Bild suchen; Rückgabe (Trefferquote, dx, dy)."""
    a = c[..., 3] > 0
    best = (0.0, 0, 0)
    for dy in range(-12, 30):
        for dx in range(-25, 25):
            y0, x0 = 15 + dy, 84 + dx
            if y0 < 0 or x0 < 0:
                continue
            w = a[y0:y0 + 14, x0:x0 + 13]
            if w.shape != tm.shape:
                continue
            q = (w == tm).mean()
            if q > best[0]:
                best = (q, dx, dy)
    return best


TUCH_QUELLE = R / "tools/nacharbeit/quellen/moderwort_hand/hand_tuch_gemini.png"
TUCH_KASTEN = (118, 192, 80, 122)   # y0, y1, x0, x1 im Ruhebild
G_HAUT, F_HAUT = np.array([186, 200, 175]), np.array([150, 159, 145])


def _haut_fleck(c):
    """Lage des hellen Flecks (Hand und Tuch) unten am linken Ärmel: (x, y) der linken oberen Ecke oder None."""
    rgb, al = c[..., :3], c[..., 3] > 0
    m = al & ((rgb == G_HAUT).all(-1) | (rgb == F_HAUT).all(-1))
    m[:130] = False
    m[:, 145:] = False
    lab, n = ndimage.label(m, np.ones((3, 3)))
    teile = []
    for j in range(1, n + 1):
        ys, xs = np.nonzero(lab == j)
        if len(ys) < 25 or (ys.min() < 138 and xs.min() >= 128 and len(ys) < 60):   # Hand am Stab
            continue
        teile.append((xs.min(), ys.min()))
    if any(x < 118 for x, _ in teile):
        teile = [t for t in teile if t[0] < 118]
    if not teile:
        return None
    return min(x for x, _ in teile), min(y for _, y in teile)


def _tuch_flicken(ruhe):
    """Hand mit Taschentuch, von Gemini im Ruhebild neu gemalt (Sebastian 12.12.: Hand und Tuch lasen sich als
    eine Masse). Vorlage war das Ruhebild 4-fach auf 256er Magenta-Fläche (Versatz 21, 24); Gemini liefert 768 px,
    also drei Bildpunkte je Spielpixel. Je Spielpixel der Median, dann auf die Figurenpalette plus Tuchweiß.
    Ergebnis: Flicken (RGBA) und Maske der geänderten Pixel im TUCH_KASTEN."""
    g = np.asarray(Image.open(TUCH_QUELLE).convert("RGB")).astype(int)
    y0, y1, x0, x1 = TUCH_KASTEN
    pal = sorted(set(map(tuple, ruhe[ruhe[..., 3] > 0][:, :3].tolist())))
    pal = np.array(pal + [(236, 234, 228), (190, 188, 202), (150, 148, 165)])
    flick = ruhe[y0:y1, x0:x1].copy()
    for y in range(y0, y1):
        for x in range(x0, x1):
            blk = g[(y + 24) * 3:(y + 24) * 3 + 3, (x + 21) * 3:(x + 21) * 3 + 3].reshape(-1, 3)
            px = np.median(blk, 0)
            if np.abs(px - [255, 0, 255]).sum() < 150:
                flick[y - y0, x - x0] = 0
            else:
                flick[y - y0, x - x0, :3] = pal[((pal - px) ** 2).sum(1).argmin()]
                flick[y - y0, x - x0, 3] = 255
    geaendert = (flick != ruhe[y0:y1, x0:x1]).any(-1)
    return flick, geaendert


def _taschentuch(c, flick, geaendert, ref):
    """Setzt den Flicken an die Stelle, an der der Hautfleck in diesem Bild liegt (bezogen auf das Ruhebild)."""
    lage = _haut_fleck(c)
    if lage is None:
        return c
    dx, dy = lage[0] - ref[0], lage[1] - ref[1]
    y0, y1, x0, x1 = TUCH_KASTEN
    # Dazu alle Reste des alten Flecks in diesem Bild (Haut und dunkle Tupfen darin, einen Pixel erweitert),
    # sonst bleiben in abweichenden Bildern helle Krümel neben der neuen Hand stehen
    rgb = c[..., :3]
    alt = (c[..., 3] > 0) & ((rgb == G_HAUT).all(-1) | (rgb == F_HAUT).all(-1))
    alt[:118] = False
    alt[:, 120 + max(dx, 0):] = False
    alt = ndimage.binary_closing(alt, np.ones((3, 3)), iterations=2)
    alt = ndimage.binary_dilation(alt, np.ones((3, 3)))
    geaendert = geaendert.copy()
    for y, x in zip(*np.nonzero(alt)):
        yy, xx = y - y0 - dy, x - x0 - dx
        if 0 <= yy < geaendert.shape[0] and 0 <= xx < geaendert.shape[1]:
            geaendert[yy, xx] = True
    ys, xs = np.nonzero(geaendert)
    for y, x in zip(ys, xs):
        yy, xx = y0 + y + dy, x0 + x + dx
        if 0 <= yy < c.shape[0] and 0 <= xx < c.shape[1]:
            c[yy, xx] = flick[y, x]
    return c


def _gemini_figur(pfad, pal, h, w):
    """Gemini-Bild (Vorlage: Figurenbild 4-fach auf 256er Magenta-Fläche, Versatz 21, 24; Antwort 768 px) zurück
    auf Spielpixel: Median je 3x3, Magenta wird durchsichtig, Farben auf die Palette."""
    g = np.asarray(Image.open(pfad).convert("RGB")).astype(int)
    k = np.zeros((h, w, 4), np.uint8)
    for y in range(h):
        for x in range(w):
            px = np.median(g[(y + 24) * 3:(y + 24) * 3 + 3, (x + 21) * 3:(x + 21) * 3 + 3].reshape(-1, 3), 0)
            if np.abs(px - [255, 0, 255]).sum() < 150:
                continue
            k[y, x, :3] = pal[((pal - px) ** 2).sum(1).argmin()]
            k[y, x, 3] = 255
    return k


def nr_379():
    """Moderwort eigenständiger: Büschel nach oben abgewinkelt mit violettem Band, helle Rückenkante an der Robe."""
    b = bogen("moderwort")
    robe = np.array([104, 56, 108])
    hell = np.array([158, 98, 162])
    neu_robe = np.array([118, 66, 122])   # Robe eine Stufe heller (Nr 1: Abstand zum dunklen Thron)
    tm = b.get("idle", 0)[15:29, 84:97, 3] > 0
    for k in range(b.im.shape[1] // b.W):
        x = k * b.W
        c = b.im[:, x:x + b.W].copy()
        a = c[..., 3] > 0
        q, dx, dy = _zopf_stelle(c, tm)
        if q >= 0.8:
            x0, x1, y0, y1 = 84 + dx, 97 + dx, 15 + dy, 29 + dy
            alt = c[y0:y1, x0:x1].copy()
            c[y0:y1, x0:x1] = 0
            for yy in range(y0, y1):   # an der Ansatzzeile spiegeln: hängt nicht mehr, steht schräg nach oben
                m = alt[yy - y0, :, 3] > 0
                c[36 + 2 * dy - yy, x0:x1][m] = alt[yy - y0][m]
            for yy in range(16 + dy, 20 + dy):
                c[yy, 95 + dx, :3] = hell
                c[yy, 96 + dx, :3] = robe   # wird unten mit der Robe aufgehellt
                c[yy, 95 + dx:97 + dx, 3] = 255
        # Rückenkante: Robenpixel hinter der Kontur, davor leer -> zwei Pixel heller
        ist_robe = (c[..., :3] == robe).all(-1)
        kontur = a & (c[..., :3].astype(int).sum(-1) < 160)
        links_kontur = np.zeros_like(a)
        links_kontur[:, 1:] = kontur[:, :-1]
        links_leer = np.ones_like(a)
        links_leer[:, 2:] = ~a[:, :-2]
        rand = ist_robe & links_kontur & links_leer
        rand2 = np.zeros_like(rand)
        rand2[:, 1:] = rand[:, :-1]
        c[ist_robe, :3] = neu_robe
        c[(rand | (rand2 & ist_robe)), :3] = hell
        b.im[:, x:x + b.W] = c
    ruhe = b.get("idle", 0)
    flick, geaendert = _tuch_flicken(ruhe)
    ref = _haut_fleck(ruhe)
    for k in range(b.im.shape[1] // b.W):
        x = k * b.W
        b.im[:, x:x + b.W] = _taschentuch(b.im[:, x:x + b.W].copy(), flick, geaendert, ref)
    # zaubern 2 und 3 (Sebastian 12.12.): der Stab wechselte nach dem Hochheben in die andere Hand und das Tuch
    # nach vorn. Von Gemini neu gemalt: Stab in derselben Hand wie beim Hochheben, Tuch hinten wie im Stand.
    # Bild 3 = Bild 2 plus Funken; von Bild 3 nur Stabspitze und Funken übernehmen (Rest wie Bild 2).
    alt3 = b.get("zaubern", 3)
    pal = np.array(sorted(set(map(tuple, ruhe[ruhe[..., 3] > 0][:, :3].tolist()))
                          | set(map(tuple, alt3[alt3[..., 3] > 0][:, :3].tolist()))
                          | {(236, 234, 228), (190, 188, 202), (150, 148, 165)}))
    q = R / "tools/nacharbeit/quellen/moderwort_hand"
    z2 = _gemini_figur(q / "zaubern_2_gemini.png", pal, b.H, b.W)
    z3 = z2.copy()
    neu3 = _gemini_figur(q / "zaubern_3_gemini.png", pal, b.H, b.W)
    z3[:85, 165:] = neu3[:85, 165:]
    b.put("zaubern", 2, z2)
    b.put("zaubern", 3, z3)
    # Sebastian 12.12. 18:22: in Bild 1 bis 3 kam der Stabarm über die Brust von der vorderen Schulter, während
    # dieselbe (vordere) Hand unten das Tuch hält: zwei gleiche Hände. Der Stab gehört in die hintere Hand.
    # Darum Körper ab dem Hals aus Bild 0 (Stabhand und Stab dort ausgespart) über das Bild legen: der Arm
    # kommt dann hinter der Brust hervor, die vordere Hand hängt weiter mit dem Tuch.
    z0 = b.get("zaubern", 0)
    koerper = z0[..., 3] > 0
    koerper[:52] = False
    koerper[95:170, 127:] = False
    # Kopf ebenfalls aus Bild 0 (Sebastian 18:30: violett verschmierte Augen passten nicht zum Stand),
    # nur der Stab bleibt davor stehen
    kopf = z0[..., 3] > 0
    kopf[52:] = False
    for i in (1, 2, 3):
        f = b.get("zaubern", i)
        f[koerper] = z0[koerper]
        k = kopf & ~(f[..., :3] == [62, 39, 49]).all(-1)
        f[k] = z0[k]
        b.put("zaubern", i, f)


def nr_815():
    """Opa, Bild 1 von fernbedienung_zielen, ei_einsetzen, batterie_einlegen, klein, zettel_reichen (Nr 815, 845,
    846, 848, 849): Die Sohle hing eine leere Zeile unter dem Schuh, dazwischen weiße Reste. Lücke schließen (die
    Figur rückt dafür nach unten, der Boden bleibt), Weiß unten wird Sohlenrot, der überstehende Sohlenstrich weg."""
    from collections import Counter
    b = bogen("opa")
    for an in ("fernbedienung_zielen", "ei_einsetzen", "batterie_einlegen", "klein", "zettel_reichen"):
        f0, f = b.get(an, 0), b.get(an, 1)
        H = f.shape[0]
        al = f[..., 3] > 0
        unten = [y for y in range(H - 14, H) if al[y].any()]
        luecke = [y for y in range(H - 14, H) if not al[y].any() and min(unten) < y < max(unten)]
        if luecke:
            n = np.zeros_like(f)
            n[len(luecke):] = f[[y for y in range(H) if y not in luecke]]
            f = n
        a0 = f0[H - 12:]
        farben = Counter(map(tuple, a0[a0[..., 3] > 0][:, :3]))
        sohle = min((c for c in farben if c[0] > 100 and c[1] < 80), key=sum)
        zone = f[H - 22:]
        weiss = (zone[..., 3] > 0) & (zone[..., :3].min(-1) > 200)
        zone[weiss, :3] = sohle
        al = f[..., 3] > 0
        schuh = al[H - 8:H - 2].any(0)          # Spalten mit Schuh über dem Sohlenstrich
        for y in (H - 2, H - 1):
            f[y, ~schuh] = 0
        b.put(an, 1, f)


def nr_800():
    """Opa suchen (Nr 800): vom Stand ging es ohne Zwischenbild auf alle viere und zurück. Neu: tiefes Bücken mit
    hängender Hand (Gemini, Quelle quellen/opa_beuge/beuge.png, Füße per Bodenabgleich auf den Stand) als Bild 2,
    hin und zurück. Die Animation zieht auf freie Zellen ab 104; Bild 1 bleibt das Knien (Nr 851 räumt es auf)."""
    b = bogen("opa")
    z0, z1 = b.get("suchen", 0), _lose_teile_weg(b.get("suchen", 1))
    q = np.asarray(Image.open(R / "tools/nacharbeit/quellen/opa_beuge/beuge.png").convert("RGBA"))
    c = np.zeros_like(z0)
    c[b.H - q.shape[0]:, 26:26 + q.shape[1]] = q
    rechts = int(np.nonzero(c[..., 3].any(0))[0].max())
    c = _verschieben(c, min(_boden_dx(z0, c), b.W - 3 - rechts))     # Kopf bleibt im Bild
    a = b.anim("suchen")
    a["von"], a["bilder"] = 104, 3
    for i, z in enumerate((z0, z1, c)):
        b.put("suchen", i, z)
    a["folge"] = [0, 0, 2, 2, 1, 1, 1, 1, 2, 2, 0, 0]


def nr_801():
    """Opa zuendkapsel_hoch (Nr 801): Bild 1 blickte nach links, Bild 0 nach rechts; der Wechsel drehte ihn um.
    Bild 1 spiegeln und die Mitte der Füße auf die von Bild 0 stellen."""
    b = bogen("opa")
    f0, f1 = b.get("zuendkapsel_hoch", 0), b.get("zuendkapsel_hoch", 1)[:, ::-1].copy()

    def fussmitte(c):
        xs = np.nonzero(c[-6:, :, 3].any(0))[0]
        return (xs.min() + xs.max()) / 2.0

    dx = int(round(fussmitte(f0) - fussmitte(f1)))
    b.put("zuendkapsel_hoch", 1, _verschieben(f1, dx))


def nr_802():
    """Pixel entsetzt, Bild 1 (Nr 802): zwei Schwänze (eingerollt vor den Pfoten und ein aufrechter Stummel links)
    und ein loses graues Reststück rechts. Der Stummel und das Reststück fallen weg; der eingerollte Schwanz bleibt
    wie in Bild 0, oben bekommt er seine Kontur."""
    b = bogen("pixel")
    f = b.get("entsetzt", 1)
    al = f[..., 3] > 0
    lab, n = ndimage.label(al)
    groesse = ndimage.sum(al, lab, range(1, n + 1))
    for i, g in enumerate(groesse, start=1):
        if g < 60:
            f[lab == i] = 0
    f[55:85, 48:67] = 0                                     # aufrechter Stummel
    rgb = f[..., :3].astype(int)
    kontur = tuple(f[al][np.argmin(rgb[al].sum(1))][:3])
    f[85:88, 48:62] = 0                                     # Ansatz des Stummels, Schwanzoberkante gerundet
    f[88, 48:54] = 0
    for x in range(48, 67):                                 # oberste Reihe des Schwanzes wird Kontur
        ys = np.nonzero(f[85:, x, 3] > 0)[0]
        if len(ys):
            f[85 + ys[0], x, :3] = kontur
    b.put("entsetzt", 1, f)


def _lose_teile_weg(f, bis=150):
    """Entfernt kleine Teile, die mit dem Körper nirgends (auch nicht schräg) verbunden sind."""
    al = f[..., 3] > 0
    lab, n = ndimage.label(al, structure=np.ones((3, 3)))
    groesse = ndimage.sum(al, lab, range(1, n + 1))
    for i, g in enumerate(groesse, start=1):
        if g < bis:
            f[lab == i] = 0
    return f


def nr_850():
    """Opa mehl_lachen, Bild 1 (Nr 850): unter den Schuhen hing ein loser Sohlenstreifen (98 Pixel, eine leere
    Zeile tiefer). Er fällt weg, die Schuhe darüber sind geschlossen."""
    b = bogen("opa")
    b.put("mehl_lachen", 1, _lose_teile_weg(b.get("mehl_lachen", 1)))


def nr_851():
    """Opa suchen, Bild 1 (Nr 851): unter den Händen lag ein abgetrenntes dunkles Stück dicht über dem Boden."""
    b = bogen("opa")
    b.put("suchen", 1, _lose_teile_weg(b.get("suchen", 1)))


def _risse_fuellen(f, x0, x1, y0, y1, breite=2):
    """Schließt schmale durchsichtige Risse im Körper: ein leeres Pixel, das links und rechts (bis `breite`
    Pixel weit) Farbe hat, bekommt die Farbe seines linken Nachbarn."""
    for y in range(y0, y1):
        for x in range(x0, x1):
            if f[y, x, 3]:
                continue
            links = next((x - k for k in range(1, breite + 1) if f[y, x - k, 3]), None)
            rechts = next((x + k for k in range(1, breite + 1) if f[y, x + k, 3]), None)
            if links is not None and rechts is not None:
                f[y, x] = f[y, links]
    return f


def nr_1002():
    """Sobek an Land, talk Bild 3 (Nr 1002): ein durchsichtiger Schnitt vom Rückenkamm zum Vorderbein blinkte
    mitten in der grünen Fläche. Der Schnitt wird mit der Farbe daneben geschlossen."""
    b = bogen("sobek_land")
    b.put("talk", 3, _risse_fuellen(b.get("talk", 3), 100, 126, 6, 40))


def nr_1013():
    """Fährmann muenze, Bild 2 (Nr 1013): unter dem gehobenen Unterarm hing noch der Rest der offenen Hand aus
    Bild 1 (Stummel mit Handansatz). Der Rest fällt weg, die Unterkante des Arms wird durchgehende Kontur."""
    b = bogen("faehrmann")
    f = b.get("muenze", 2)
    f[88:98, 77:101] = 0
    kontur = f[f[..., 3] > 0][np.argmin(f[f[..., 3] > 0][:, :3].astype(int).sum(1))]
    for x in range(77, 101):
        if f[87, x, 3]:
            f[87, x] = kontur
    b.put("muenze", 2, f)


def nr_1016():
    """Steinmetz meisseln (Nr 1016): im Schlagbild blieb zwischen Schlägel (Unterkante Zeile 63) und Meißelkopf
    (Zeile 67) ein Spalt. Der Meißel ragt jetzt 3 Pixel weiter aus der Faust und wird getroffen; oben steht der
    Schlägel kürzer (4 statt 5 Takte)."""
    b = bogen("steinmetz")
    f = b.get("meisseln", 1)
    block = f[67:74, 134:146].copy()
    f[64:71, 134:146] = block
    f[71:74, 134:146] = block[4:7]
    b.put("meisseln", 1, f)
    b.anim("meisseln")["folge"] = [0, 0, 0, 0, 1, 1]


def nr_1007():
    """Archimedes im Handtuch, heureka_posen (Nr 1007): die Schlusspose (Sprung, beide Füße in der Luft) stand
    0,96 s und sprang dann in den Stand. Jetzt zwei Takte Sprung, Landung auf Bild 2 (Fuß am Boden), dann Stand."""
    a = bogen("archimedes_handtuch").anim("heureka_posen")
    a["folge"] = [0, 0, 0] + [1] * 13 + [2] * 6 + [3, 3, 2, 2, 0, 0]


def nr_1014():
    """Gelber Fächerwedler im Thronsaal (Nr 1014): stand nur mit dem Fächer hinter dem Kopf. Er bekommt die acht
    faecheln-Bilder des blauen Wedlers (gleicher Maßstab, Fußpunkt in der Bildmitte), Kopftuch blau → gelb.
    Eigener Streifen für den Raumeffekt, weil der ausgestreckte Fächer nicht ins 78 px breite Figurenbild passt."""
    b = bogen("faecherwedler")
    blau, gelb = (0, 153, 219), (254, 231, 97)
    mitte = b.W // 2
    x0, x1, y0 = mitte - 121, mitte + 121, b.H - 192
    bilder = []
    for i in range(b.anim("faecheln")["bilder"]):
        f = b.get("faecheln", i)[y0:, x0:x1].copy()
        m = (f[..., 3] > 0) & np.all(f[..., :3] == blau, -1)
        f[m, :3] = gelb
        bilder.append(f)
    Image.fromarray(np.concatenate(bilder, 1)).save(
        R / "game/grafik/ambiente/faecherwedler_gelb_faecheln.png", optimize=True)


def _boden_dx(ref, c, zeilen=24, bereich=40):
    """Waagerechter Versatz, der die untersten Zeilen von c (Füße, Sockel, Sitz) am besten auf ref legt."""
    a, b = ref[..., 3] > 0, c[..., 3] > 0
    u = int(np.nonzero(a.any(1))[0].max())
    za, zb = a[u - zeilen:u + 1], b[u - zeilen:u + 1]
    return max(range(-bereich, bereich + 1), key=lambda dx: ((np.roll(zb, dx, 1) & za).sum(), -abs(dx)))


def _gespiegelt_auf(ref, c):
    """c waagerecht spiegeln und mit den untersten Zeilen auf ref legen."""
    m = c[:, ::-1].copy()
    return _verschieben(m, _boden_dx(ref, m))


def nr_1357():
    """Zeldina (Finale) zauberstab_einsetzen: der Stern (Bild 2) stand fünf Takte, jetzt zwei."""
    bogen("zeldina_finale").anim("zauberstab_einsetzen")["folge"] = [0, 1, 1, 1, 1, 1, 1, 2, 2, 3, 3, 3, 3, 3, 3, 3, 0, 0]


def nr_1377():
    """Mutter liste_lesen: die tiefe Handstellung (3) führt in die Aktion und wieder heraus."""
    bogen("mutter").anim("liste_lesen")["folge"] = [0, 3, 1, 1, 1, 1, 2, 2, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 3, 3, 0]


def nr_1127():
    """Hausmeister wischen: 0-2-1-2 statt 0-1-2-1, der Mopp schwingt durch."""
    bogen("hausmeister").anim("wischen")["folge"] = [0, 2, 1, 2]


def nr_1123():
    """Schwarze Katze: Ruhebild = Gangbild 3 (Größe, Beine und Augen passen zum Gang)."""
    b = bogen("schwarze_katze")
    b.put("idle", 0, b.get("walk", 3))


def nr_1105():
    """Klon walk (Nr 1105, Sebastian 12.12.: Hausschuhe nicht zu erkennen, wirkt wie mehr Beine): Gang neu aus dem
    Teile-Rig (tools/lauf_rig/figuren/klon, Clip max_gang), Hose und Hausschuhe aus dem Standbild, zwei klar
    getrennte Beine. Der Rig-Streifen hat 16 px Rand je Seite."""
    b = bogen("klon")
    rig = np.asarray(Image.open(R / "tools/lauf_rig/figuren/klon/gehen.png").convert("RGBA"))
    w = rig.shape[1] // 8
    for i in range(8):
        b.put("walk", i, rig[16:16 + b.H, i * w + 16:i * w + 16 + b.W].copy())


def nr_1222():
    """Zappmann: die gebückte Pose (gesicht_haende 2, fernbedienung 1) auf den Sitzpunkt von gesicht_haende 1."""
    b = bogen("zappmann")
    ref = b.get("gesicht_haende", 1)
    for an, i in (("gesicht_haende", 2), ("fernbedienung", 1), ("fernbedienung", 2)):
        c = b.get(an, i)
        b.put(an, i, _verschieben(c, _boden_dx(ref, c)))


def nr_1372():
    """Modell 08/15 warten: Unterbau in 1 und 2 auf den von 0."""
    b = bogen("modell_0815")
    ref = b.get("warten", 0)
    for i in (1, 2):
        c = b.get("warten", i)
        b.put("warten", i, _verschieben(c, _boden_dx(ref, c)))


def nr_1186():
    """Dr. Werbepause sprung: 2 und 3 blickten in die Gegenrichtung; gespiegelt, Hocke auf derselben Bodenachse."""
    b = bogen("dr_werbepause")
    ref = b.get("sprung", 1)
    for i in (2, 3):
        b.put("sprung", i, _gespiegelt_auf(ref, b.get("sprung", i)))
    # Sebastian 12.12. „wirkt, als ob er schwebt“: im Stand lag unter den Schuhen ein gezeichneter Bodenstrich
    # (unterste Zeile, 109 statt 32 Pixel breit). Nur was direkt unter dem Schuh liegt, bleibt (Sohle).
    for z in range(b.im.shape[0] // b.H):   # alle Zeilen des Bogens (talk liegt in der zweiten)
        for k in range(b.im.shape[1] // b.W):
            c = b.im[z * b.H:(z + 1) * b.H, k * b.W:(k + 1) * b.W]
            unten, drueber = c[b.H - 1, :, 3] > 0, c[b.H - 2, :, 3] > 0
            c[b.H - 1, unten & ~drueber] = 0


def nr_1223():
    """Dr. Werbepause handy_nehmen: Bild 2 gespiegelt, Blickrichtung und Requisitenseite wie 0 und 1."""
    b = bogen("dr_werbepause")
    b.put("handy_nehmen", 2, _gespiegelt_auf(b.get("handy_nehmen", 1), b.get("handy_nehmen", 2)))

def nr_1102():
    """Herr Vier kochen_strahlend: unter dem Topf wuchs in Bild 2 ein drittes Bein. Unterhalb der Topfkante Bild 1
    übernehmen (Bild 2 steht 10 px weiter links)."""
    b = bogen("herr_vier")
    c1, c2 = b.get("kochen_strahlend", 1), b.get("kochen_strahlend", 2)
    ab = 147
    c2[ab:] = 0
    c2[ab:, :b.W - 10] = c1[ab:, 10:]
    b.put("kochen_strahlend", 2, c2)


def nr_1110():
    """Herr Vier kochen_weinend: dunkle Herdplatte unter dem getragenen Topf in Bild 2 entfernen."""
    b = bogen("herr_vier")
    c = b.get("kochen_weinend", 2)
    c[130:133, 96:] = 0
    schuerze = 60
    for y in range(133, 142):
        c[y, 56:schuerze + 1] = c[143, 56:schuerze + 1]
        c[y, schuerze + 1:] = 0
    topf = [x for x in range(schuerze + 2, b.W) if c[128, x, 3] > 0]
    c[133, topf[1:-1]] = (18, 13, 22, 255)   # Bodenkante des Topfs, Ecken rund
    c[129:134, topf[-1]:] = 0
    b.put("kochen_weinend", 2, c)



_PH = {"robe": (90, 105, 136), "haar": (192, 203, 220), "weiss": (255, 255, 255), "gelb": (254, 231, 97),
       "haut": (228, 166, 114), "innen": (62, 39, 49), "holz": (115, 62, 57), "hell": (184, 111, 80)}


def _gleich(c, farbe):
    return (c[..., :3] == farbe).all(-1) & (c[..., 3] > 0)


def _ring_ellipse(c):
    """Achsparallele Ellipse durch den hellen Innenring des Fasses (größte Hautfarben-Fläche nach Höhe)."""
    lab, n = ndimage.label(_gleich(c, _PH["haut"]))
    hoehe = [sl[0].stop - sl[0].start for sl in ndimage.find_objects(lab)]
    ys, xs = np.nonzero(lab == int(np.argmax(hoehe)) + 1)
    p, q, r, t = np.linalg.lstsq(np.c_[xs ** 2, ys ** 2, xs, ys], np.ones(len(xs)), rcond=None)[0]
    cx, cy = -r / (2 * p), -t / (2 * q)
    k = 1 + p * cx * cx + q * cy * cy
    return cx, cy, np.sqrt(k / p), np.sqrt(k / q)


def _fass_figur(c, ell):
    """Maske des Philosophen in einem Fassbild: Figurfarben samt Umriss, innerhalb der Öffnung auch
    Schattentöne der Haut; der Fassring selbst bleibt draußen."""
    cx, cy, a, bb = ell
    yy, xx = np.mgrid[0:c.shape[0], 0:c.shape[1]]
    rr = np.sqrt(((xx - cx) / a) ** 2 + ((yy - cy) / bb) ** 2)
    innen = rr < 1 - 3.0 / min(a, bb)
    rand = np.abs(rr - 1) <= 4.0 / min(a, bb)
    kern = np.zeros(c.shape[:2], bool)
    for f in ("robe", "haar", "weiss", "gelb", "haut"):
        kern |= _gleich(c, _PH[f])
    kern &= ~rand
    m = ndimage.binary_dilation(kern, iterations=1) & (c[..., 3] > 0) & ~rand
    hinten = _gleich(c, _PH["innen"]) | _gleich(c, _PH["holz"]) | _gleich(c, _PH["hell"])
    m |= innen & (c[..., 3] > 0) & ndimage.binary_dilation(kern, iterations=2) & ~hinten
    loch = ndimage.binary_fill_holes(m) & ~m
    ll, nn = ndimage.label(loch)
    for k in range(1, nn + 1):
        if (ll == k).sum() <= 40:
            m[ll == k] = True
    lab, n = ndimage.label(m)
    behalten = np.zeros_like(m)
    for k in range(1, n + 1):
        t = lab == k
        if (t & _gleich(c, _PH["robe"])).sum() > 20 or (t & _gleich(c, _PH["haar"])).sum() > 20 or (t & innen).sum() > 15:
            behalten |= t
    return behalten


def nr_1018():
    """Philosoph: Das Fass wechselte in jeder Geste Form und Helligkeit (auch Nr 1003, 1055). Jetzt steht in allen
    Gestenbildern das Fass aus dem Ruhebild; nur die Figur kommt aus dem jeweiligen Bild (an Füßen und Robenmitte
    ausgerichtet). In laterne_putzen 2 und 3 hält er den Laternenkasten aus Bild 1 zwischen den Fingern."""
    b = bogen("philosoph")
    S = b.get("idle", 0)
    yy, xx = np.mgrid[0:b.H, 0:b.W]
    oeffnung = ((xx - 114) / 33.0) ** 2 + ((yy - 68) / 58.0) ** 2 <= 1
    fass = ((xx - 114) / 42.0) ** 2 + ((yy - 68) / 67.0) ** 2 <= 1
    ruhe_ell = (114, 68, 36, 61)
    fS = _fass_figur(S, ruhe_ell)
    # leeres Fass: Öffnung dunkel, Zeigehand und Füße über dem Rand durch das Holz darüber/darunter ersetzen
    leer = S.copy()
    leer[oeffnung] = (*_PH["innen"], 255)
    weg = fS.copy()
    weg[40:63, 138:] |= S[40:63, 138:, 3] > 0
    for f in ("robe", "haar", "haut", "weiss", "gelb"):
        weg |= _gleich(S, _PH[f]) & fass
    weg &= ~oeffnung
    for y, x in zip(*np.nonzero(weg)):
        if not fass[y, x]:
            leer[y, x] = 0
            continue
        for d in range(1, 12):
            q = [y2 for y2 in (y - d, y + d) if 0 <= y2 < b.H and not weg[y2, x] and not oeffnung[y2, x]]
            if q:
                leer[y, x] = S[q[0], x]
                break
    robe_x = np.nonzero(_gleich(S, _PH["robe"]) & fS)[1].mean()
    fuss_y = np.nonzero(fS)[0].max()
    sonder = {("laterne_putzen", 4): ruhe_ell, ("reden_pose", 1): (111.5, 70, 38.5, 65)}
    neu = {}
    for an, bilder in (("laterne_putzen", (1, 2, 3, 4)), ("bart_kratzen", (1, 2)), ("laterne_spaehen", (1, 2)),
                       ("reden_pose", (0, 1, 2))):
        for i in bilder:
            c = b.get(an, i)
            f = _fass_figur(c, sonder.get((an, i)) or _ring_ellipse(c))
            dy = fuss_y - np.nonzero(f)[0].max()
            dx = int(round(robe_x - np.nonzero(_gleich(c, _PH["robe"]) & f)[1].mean()))
            f2 = np.roll(np.roll(f, dy, 0), dx, 1)
            c2 = np.roll(np.roll(c, dy, 0), dx, 1)
            o = leer.copy()
            o[f2] = c2[f2]
            neu[(an, i)] = o
    kasten = neu[("laterne_putzen", 1)][66:85, 130:144].copy()
    for i, (x0, y0) in ((2, (125, 33)), (3, (128, 30))):
        o = neu[("laterne_putzen", i)]
        ziel = o[y0:y0 + kasten.shape[0], x0:x0 + kasten.shape[1]]
        setzen = (kasten[..., 3] > 0) & ~_gleich(ziel, _PH["haut"])
        ziel[setzen] = kasten[setzen]
    for (an, i), o in neu.items():
        b.put(an, i, o)


def nr_1153():
    """Weinender Mann talk 1: durchsichtige Schnittzeile quer durch die Schulter mit der Zeile darüber füllen."""
    b = bogen("weinender_mann")
    c = b.get("talk", 1)
    for y in range(1, b.H - 1):
        loch = (c[y, :, 3] == 0) & (c[y - 1, :, 3] > 0) & (c[y + 1, :, 3] > 0)
        if loch.sum() >= 8:
            c[y, loch] = c[y - 1, loch]
    b.put("talk", 1, c)


def nr_1197():
    """Hyäne lachen 4: frei schwebende Pfote neben der Schnauze entfernen (nur der Körper bleibt)."""
    b = bogen("hyaene")
    c = b.get("lachen", 4)
    lab, n = ndimage.label(c[..., 3] > 0)
    groesse = ndimage.sum(c[..., 3] > 0, lab, range(1, n + 1))
    c[(lab != int(np.argmax(groesse)) + 1) & (lab > 0)] = 0
    b.put("lachen", 4, c)


def nr_1185():
    """Dr. Werbepause ausrutschen 2: zweites Megafon über der Schulter und das lose graue Stück entfernen, Schulter-
    kontur schließen. Dazu Nr 1411: Bild 2 gespiegelt, damit er in Fallrichtung (Kopf rechts) liegt."""
    b = bogen("dr_werbepause")
    c = b.get("ausrutschen", 2)
    c[:194, 100:170] = 0
    c[194:196, 126:142] = np.where((c[194:196, 126:142, :3].astype(int).sum(-1) > 300)[..., None], 0,
                                   c[194:196, 126:142])
    c[140:160, 190:215] = 0
    dunkel = np.array([24, 26, 40, 255], np.uint8)
    for x in range(120, 175):
        ys = np.nonzero(c[:, x, 3])[0]
        if len(ys) and c[ys[0], x, :3].astype(int).sum() > 150:
            c[ys[0], x] = dunkel
    b.put("ausrutschen", 2, c[:, ::-1].copy())


def nr_1111():
    """Hausmeister rede_geste 1: Die ganze Kopffront war ausgetauscht (beiger Fleck). Jetzt Bild 0 mit leuchtendem
    Lautsprechergitter im Mundfeld; der Redeakzent entsteht nur dort."""
    for fid in ("hausmeister", "modell_0815"):   # Hausmeister ist eine Kopie von Modell 08/15 (auch Nr 1371)
        b = bogen(fid)
        c = b.get("rede_geste", 0)
        feld = c[61:70, 96:105]
        feld[(feld[..., :3] == (114, 110, 128)).all(-1)] = (240, 170, 80, 255)
        feld[(feld[..., :3] == (112, 89, 96)).all(-1)] = (254, 231, 97, 255)
        b.put("rede_geste", 1, c)


def _schieben(c, dx):
    n = np.zeros_like(c)
    if dx >= 0:
        n[:, dx:] = c[:, :c.shape[1] - dx]
    else:
        n[:, :dx] = c[:, -dx:]
    return n


def nr_1348():
    """Modell 08/15 (und Hausmeister) wischen: Der Roboter sprang mit dem Mopp bis 26 px hin und her. Sockel und
    Räder an den Stand angleichen (0: +25 px, 2: +9 px), der Wischweg bleibt in Armen und Mopp. Dazu Nr 1355:
    lesen 1/2 um 5 px zurück und den angeschnittenen Moppkopf aus lesen 0 unter den gekippten Stiel setzen."""
    for fid in ("hausmeister", "modell_0815"):
        b = bogen(fid)
        for i, dx in ((0, 25), (2, 9)):
            b.put("wischen", i, _schieben(b.get("wischen", i), dx))
        kopf = b.get("lesen", 0)[199:222, 95:141].copy()
        for i in (1, 2):
            c = _schieben(b.get("lesen", i), -5)
            c[201:222, 100:] = 0
            ziel = c[199:222, 104:150]
            setzen = kopf[..., 3] > 0
            ziel[setzen] = kopf[setzen]
            b.put("lesen", i, c)


def nr_1194():
    """Gerd Glück: Jackett in den Gestenbildern 1 und 2 durchlöchert (auch Abgleich A8). Eingeschlossene und
    schmale offene Löcher (nach Schließen mit 2 px) mit der Jackettfarbe des nächsten Nachbarn füllen."""
    b = bogen("gerd_glueck")
    for an in ("winken", "laecheln_einfrieren", "eigenwerbung", "preisschild", "praesentieren"):
        for i in (1, 2):
            c = b.get(an, i)
            a = c[..., 3] > 0
            zu = ndimage.binary_fill_holes(ndimage.binary_closing(a, np.ones((3, 3)), iterations=2)) & ~a
            r, g, bl = (c[..., k].astype(int) for k in range(3))
            violett = a & (bl > g + 40) & (r > g + 20)
            _, (iy, ix) = ndimage.distance_transform_edt(~violett, return_indices=True)
            nah = ndimage.distance_transform_edt(~violett) <= 4
            loch = zu & nah
            c[loch] = c[iy[loch], ix[loch]]
            b.put(an, i, c)


def nr_1191():
    """Geier eincremen 1: Ast und Krallen wechselten mit dem Flügel. Unterteil (Beine, Krallen, Ast, Schwanz) aus
    Bild 0 übernehmen, darüber die Pose aus Bild 1."""
    b = bogen("geier")
    c0, c1 = b.get("eincremen", 0), b.get("eincremen", 1)
    n = c0.copy()
    n[:80] = c1[:80]
    oben = c1[78:80, :, 3] > 0
    n[80:82][oben & (n[80:82, :, 3] == 0)] = c1[78:80][oben & (n[80:82, :, 3] == 0)]
    b.put("eincremen", 1, n)


def nr_1189():
    """FBI-Agent lesen 2: hautfarbener Fleck statt Revers und heller Keil an der Tasche. Unterhalb des Halses Bild 1
    übernehmen, nur der Kopf (Blick ins Notizbuch) bleibt aus Bild 2."""
    b = bogen("fbi_agent")
    c = b.get("lesen", 2)
    c1 = b.get("lesen", 1)
    c[48:] = c1[48:]
    c[34:48, :54] = c1[34:48, :54]
    b.put("lesen", 2, c)


def nr_1413():
    """Wonder Wilma seil_schwingen 1–4: Sie hielt zusätzlich zur geschwungenen Schlaufe noch das ganze aufgerollte
    Seil. Die Rolle aus der hängenden Hand nehmen, die Faust unten mit Kontur schließen."""
    b = bogen("wonder_wilma")
    seil = [(38, 43, 68), (243, 128, 185), (251, 236, 171)]
    for i in range(1, 5):
        c = b.get("seil_schwingen", i)
        feld = c[128:172, 50:82]
        weg = np.zeros(feld.shape[:2], bool)
        for f in seil:
            weg |= (feld[..., :3] == f).all(-1)
        feld[weg] = 0
        lab, n = ndimage.label(feld[..., 3] > 0)
        for k in range(1, n + 1):
            if (lab == k).sum() < 6:
                feld[lab == k] = 0
        haut = feld[..., 3] > 0
        rand = ndimage.binary_dilation(haut) & ~haut
        rand[:8] = False
        feld[rand] = (52, 14, 54, 255)
        b.put("seil_schwingen", i, c)


def nr_1376():
    """Mutter liste_lesen 2: Mundstrich unter der Nase fehlte (aus Bild 3 übernommen, an die Gesichtskante gesetzt)."""
    b = bogen("mutter")
    c = b.get("liste_lesen", 2)
    c[35, 69:72] = (63, 35, 28, 255)
    c[35, 72] = (204, 148, 135, 255)
    b.put("liste_lesen", 2, c)


def nr_1389():
    """Zeldina (Finale) zauberstab_einsetzen 3: Nachpose stand 4 px höher als der Stand und sackte danach ab. Kopf
    und Hals 4 px senken (vier Zeilen an der Schulter entfallen), Lächeln bleibt."""
    b = bogen("zeldina_finale")
    c = b.get("zauberstab_einsetzen", 3)
    n = c.copy()
    n[:4] = 0
    n[4:56] = c[0:52]
    b.put("zauberstab_einsetzen", 3, n)


def nr_1219():
    """Trödel-Experte schaetzen 1/2: Die violette Linse der Lupe fehlte (Glas zeigte den Hintergrund). Das runde
    Loch im Lupenring mit der Linsenfarbe des Stands füllen."""
    b = bogen("troedel_experte")
    for i in (1, 2):
        c = b.get("schaetzen", i)
        a = c[..., 3] > 0
        lab, n = ndimage.label(ndimage.binary_fill_holes(a) & ~a)
        for k, sl in enumerate(ndimage.find_objects(lab), 1):
            h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            if 40 <= (lab == k).sum() <= 150 and 0.7 <= h / w <= 1.5:
                c[lab == k] = (170, 141, 248, 255)
        b.put("schaetzen", i, c)


def nr_1351():
    """Mutter walk: Vom Jackensaum hing vorn ein dünner dunkler Strich ins Freie (zweite, leere Beinkontur).
    Unterhalb des Saums schmale freie Läufe (≤ 2 px) rechts vom Körper entfernen."""
    b = bogen("mutter")
    for i in range(b.anim("walk")["bilder"]):
        c = b.get("walk", i)
        for y in range(103, 140):
            a = c[y, :, 3] > 0
            lab, n = ndimage.label(a)
            if n < 2:
                continue
            laenge = ndimage.sum(a, lab, range(1, n + 1))
            haupt = int(np.argmax(laenge)) + 1
            rechts = np.nonzero(lab == haupt)[0].max()
            for k in range(1, n + 1):
                xs = np.nonzero(lab == k)[0]
                if k != haupt and xs.min() > rechts and len(xs) <= 2:
                    c[y, xs] = 0
        b.put("walk", i, c)


def nr_1109():
    """Orakel-Oma kehren: Die Schuhe rutschten beim Fegen mit (hintere Ferse x 37/31/35 statt 44 wie im Stand).
    Bilder 1–3 so setzen, dass die Ferse stehen bleibt. Im Dutt Schattentöne aus Bild 2 statt Rosa (3) und Blau (4)."""
    b = bogen("orakel_oma")
    for i, dx in ((1, 7), (2, 13), (3, 9)):
        b.put("kehren", i, _schieben(b.get("kehren", i), dx))
    grau, schatten, haut = (198, 197, 196), (147, 140, 149), (249, 200, 172)
    tausch = {3: {(195, 139, 133): schatten, (243, 168, 156): grau},
              4: {(119, 149, 180): schatten, (164, 209, 233): grau, (159, 201, 224): grau}}
    for i, karte in tausch.items():
        c = b.get("kehren", i)
        n_haut = ndimage.convolve(_gleich(c, haut).astype(int), np.ones((3, 3)), mode="constant")
        for falsch, richtig in karte.items():
            dutt = _gleich(c, falsch) & (n_haut == 0)
            dutt[56:] = False
            c[dutt] = (*richtig, 255)
        b.put("kehren", i, c)


GEMINI_R1 = R / "tools/nacharbeit/quellen/gemini_runde1"


def _gemini_bild(fid, an, i, quelle=None):
    """Bild aus quellen/gemini_runde1 einsetzen. Die Quellen sind Gemini-Nachmalungen (nano-banana-2.1), auf die
    Palette von Ruhebild + Originalbild gebracht; nur der geänderte Ausschnitt weicht vom Original ab."""
    b = bogen(fid)
    c = np.asarray(Image.open(GEMINI_R1 / f"{quelle or fid}_{an}_{i}.png").convert("RGBA")).copy()
    b.put(an, i, c)


def nr_1101():
    """Herr Vier vier_finger 1/2: Der vordere Arm hing zusätzlich an der Schürze (drei Hände). Neu: Zählhand am
    vorderen Arm angeschlossen, Kellenhand bleibt, herabhängender Arm weg."""
    for i in (1, 2):
        _gemini_bild("herr_vier", "vier_finger", i)


def nr_1008():
    """Ägypter klatschen 1: Arme waren noch verschränkt. Neu: Unterarme vor der Brust, Hände eine Handbreit offen."""
    _gemini_bild("aegypter", "klatschen", 1)


def nr_1114():
    """Rebell essen 1: Bild 1 war eine abweichende Zeichnung, die Stäbchen erreichten nie den Mund. Neu aus Bild 0:
    Stäbchen mit Bissen an den Lippen, Karton tiefer."""
    _gemini_bild("rebell", "essen", 1)


def nr_1115():
    """Kalle zeigen 2: Der vordere Ärmel zeigte, der Laptop hing ohne Hand. Neu: Laptoparm wie in 1, der hintere Arm
    zeigt auf Schulterhöhe."""
    _gemini_bild("kalle", "zeigen", 2)


def nr_1349():
    """Modell 08/15 + Hausmeister wischen 0: Hintere Klaue hing offen neben dem Stiel. Neu: Stiel steiler durch beide
    Greifer (nach Nr 1348, Sockel bleibt verschoben)."""
    for fid in ("hausmeister", "modell_0815"):
        _gemini_bild(fid, "wischen", 0, "modell_0815")


def nr_1350():
    """Modell 08/15 + Hausmeister arm_drehen 3: Arm endete als Zylinder am Stiel. Neu: Unterarm gekürzt, Greifer
    wie in 4 am Stiel, beide Hände getrennt."""
    for fid in ("hausmeister", "modell_0815"):
        _gemini_bild(fid, "arm_drehen", 3, "modell_0815")


def nr_1354():
    """Modell 08/15 + Hausmeister verbeugen 2: Front war violett mit dunklem Oval, Unterkante gekerbt. Neu: helle Front
    mit gelbem Auge, perspektivisch schmaler, Kante vor dem Stiel geschlossen."""
    for fid in ("hausmeister", "modell_0815"):
        _gemini_bild(fid, "verbeugen", 2, "modell_0815")


def _kriechgang(S, beine, bilder, stand, weg, hub, federn, umriss=(38, 43, 68, 255)):
    """Gang aus einem Ruhebild: Beinzonen (x von, x bis, erste Beinzeile, Phase, nahe Seite) werden um die Hüfte
    geschert wie bei Nr 1410. Liefert die Liste der Bilder."""
    a = S[..., 3] > 0
    BODEN = int(np.nonzero(a.any(1))[0].max())
    stuecke, ansatz, koerper = {}, {}, S.copy()
    for name, (x0, x1, oben, _, nah) in beine.items():
        m = np.zeros(a.shape, bool)
        m[oben:, x0:x1] = a[oben:, x0:x1]
        lab, _ = ndimage.label(m)
        m = np.isin(lab, [l for l in np.unique(lab[BODEN - 4:]) if l])
        st = np.zeros_like(S)
        st[m] = S[m]
        stuecke[name] = st
        an = np.zeros_like(S)
        an[oben - 4:oben, x0:x1] = S[oben - 4:oben, x0:x1]
        ansatz[name] = an
        koerper[m] = 0
        if nah:
            for x in range(x0, x1):
                if a[oben - 1, x] and m[oben, x]:
                    koerper[oben, x] = umriss
    schwung = bilder - stand

    def lage(name, f):
        ph = (f - beine[name][3]) % bilder
        if ph < stand:
            return weg / 2 - weg * ph / max(1, stand - 1), 0
        k = ph - stand + 1
        return -weg / 2 + weg * k / (schwung + 1), hub[k - 1]

    def bein(name, f):
        x0, x1, oben, _, _ = beine[name]
        hufte = oben - 4
        st = stuecke[name].copy()
        st[hufte:oben] = ansatz[name][hufte:oben]
        dx, hoch = lage(name, f)
        aus = np.zeros_like(S)
        quellen = np.arange(hufte, BODEN + 1)
        tt = (quellen - hufte) / (BODEN - hufte)
        ziele = quellen + federn[f] * (1 - tt) - hoch * tt
        for yy in range(hufte - 1, BODEN + 1):
            if yy < ziele[0] - 0.5 or yy > ziele[-1] + 0.5:
                continue
            i = int(np.argmin(np.abs(ziele - yy)))
            neu_z = np.roll(st[quellen[i]], round(dx * tt[i]), 0)
            m = neu_z[..., 3] > 0
            aus[yy][m] = neu_z[m]
        return aus

    def legen(n, st, vorne):
        m = st[..., 3] > 0
        if not vorne:
            m &= n[..., 3] == 0
        n[m] = st[m]

    aus = []
    for f in range(bilder):
        n = np.zeros_like(S)
        legen(n, np.roll(koerper, federn[f], 0), True)
        for name in beine:
            if not beine[name][4]:
                legen(n, bein(name, f), False)
        for name in beine:
            if beine[name][4]:
                legen(n, bein(name, f), True)
        # Lücken zwischen Körper und geschertem Bein (eingeschlossen oder bis 1 px breit) mit der Farbe darüber füllen
        a = n[..., 3] > 0
        zu = ndimage.binary_closing(a, np.ones((1, 3))) | ndimage.binary_fill_holes(a)
        for y, x in zip(*np.nonzero(zu & ~a)):
            if y > 0 and n[y - 1, x, 3]:
                n[y, x] = n[y - 1, x]
        aus.append(n)
    return aus


def nr_1020():
    """Sobek an Land kriechen (mit Nr 1005): Die Kriechbilder waren eine kleinere Zeichnung mit eingerolltem Schwanz,
    beim Los- und Anhalten sprangen Größe und Schwanz um bis zu 49 px. Neu: vier Bilder aus dem Ruhebild S, die vier
    Beine diagonal paarweise um die Hüfte geschert (vorn nah + hinten fern, dann hinten nah + vorn fern), Fuß im
    Stand 6 px je Bild nach hinten wie der Vorschub (schritt_px 24), im Schwung 2 px angehoben, Körper federt 1 px."""
    b = bogen("sobek_land")
    S = b.get("idle", 0)
    beine = {"hinten_nah": (62, 90, 52, 2, True), "vorn_nah": (108, 138, 52, 0, True),
             "hinten_fern": (90, 108, 54, 0, False), "vorn_fern": (138, 154, 54, 2, False)}
    for f, n in enumerate(_kriechgang(S, beine, 4, 2, 6, [2, 2], [0, -1, 0, -1])):
        b.put("kriechen", f, n)


def _sobek_quelle(name):
    return np.asarray(Image.open(GEMINI_R1 / f"sobek_land_{name}.png").convert("RGBA")).copy()


def nr_1005():
    """Sobek an Land gaehnen: Bilder 0–3 waren eine kleinere Zeichnung mit eingerolltem Schwanz, beim Ein- und
    Ausstieg sprang die hintere Körperhälfte um 42 px. Neu aus dem Ruhebild S: nur der Kopf wird mit Gemini
    nachgemalt (halb offen, weit offen), Körper und Schwanz bleiben S. Folge: halb, weit, halb, S."""
    b = bogen("sobek_land")
    S = b.get("idle", 0)
    for i, c in enumerate((_sobek_quelle("gaehnen_halb"), _sobek_quelle("gaehnen_weit"), _sobek_quelle("gaehnen_halb"), S)):
        b.put("gaehnen", i, c)


def nr_1004():
    """Sobek an Land verbeugen: Vorderpfote stand 18 px neben S, Schluss auf 2 mit anderem Schwanz und Hut. Neu:
    alle Bilder auf S, nur Kopf und Hut gesenkt (Gemini, halb und tief), Schluss zurück auf S."""
    b = bogen("sobek_land")
    S = b.get("idle", 0)
    halb, tief = _sobek_quelle("verbeugen_halb"), _sobek_quelle("verbeugen_tief")
    for i, c in enumerate((S, halb, tief, halb, S)):
        b.put("verbeugen", i, c)
    b.anim("verbeugen")["folge"] = [0, 0, 0, 1, 1] + [2] * 10 + [3, 3, 4, 4]


def nr_1006():
    """Sobek an Land hut_zurechtruecken: In 3 schwebte eine Pfote ohne Arm über dem Hut, der Hut war heller als in
    S. Neu: S, dann das nahe Vorderbein vom Hals bis an die Krempe, Hut gekippt, Blick nach oben (Gemini, aus S),
    zurück auf S. Zwischenstufen von Gemini setzten die Pfote an die ferne Seite und wurden verworfen."""
    b = bogen("sobek_land")
    S = b.get("idle", 0)
    hoch = _sobek_quelle("hut_hoch")
    for i, c in enumerate((S, hoch, hoch, hoch, hoch, S, S)):
        b.put("hut_zurechtruecken", i, c)


def nr_1199():
    """Kommissar walk: An jedem Bein hingen zwei Schuhe, weil der Rig-Ausschnitt im Stand beide überlappenden Schuhe
    griff. Neu: Gang aus dem Teile-Rig mit einem einzelnen Schuh als Muster (konfig.json schuh_muster, Farben aus
    dem Stand)."""
    b = bogen("kommissar")
    rig = np.asarray(Image.open(R / "tools/lauf_rig/figuren/kommissar/gehen.png").convert("RGBA"))
    w = rig.shape[1] // 8
    for i in range(8):
        b.put("walk", i, rig[16:16 + b.H, i * w + 16:i * w + 16 + b.W].copy())


def nr_1192():
    """Geist schweben: Die Stoffbahnen endeten unten an einer geraden Schnittkante (größere Zeichnung als das
    Bildfeld). Neu aus den Ruhebildern: gleicher Saum und gleiche Größe wie im Stand, beim Schweben nach vorn
    geneigt (Saum bleibt bis 4 px zurück) und 0–2 px auf und ab."""
    b = bogen("geist")
    for i, (q, hub) in enumerate(zip((0, 1, 2, 3), (0, 1, 2, 1))):
        c = b.get("idle", q)
        ys = np.nonzero((c[..., 3] > 0).any(1))[0]
        oben, unten = int(ys.min()), int(ys.max())
        n = np.zeros_like(c)
        for y in range(oben, unten + 1):
            dx = -round(4 * (y - oben) / (unten - oben))
            zy = y + hub
            if 0 <= zy < b.H:
                n[zy] = np.roll(c[y], dx, 0)
        b.put("schweben", i, n)


def _schuerze(c, farben, zeilen):
    """Größte zusammenhängende Fläche in Schürzenfarben innerhalb der Zeilen (Maske)."""
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m |= (np.abs(c[..., :3].astype(int) - np.array(f)).sum(2) < 6) & (c[..., 3] > 0)
    m[:zeilen[0]] = False
    m[zeilen[1]:] = False
    lab, n = ndimage.label(m)
    if not n:
        return m
    gr = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    return lab == (int(np.argmax(gr)) + 1)


def nr_1216():
    """Sitcom-Mutter augen_verdrehen, lachen, reden_huefte: In 1 war die Schürze einfarbig, in 2 großfleckig, im
    Stand fein gepunktet. Neu: das Punktmuster des Stands wird ab dem Bund (oben links der Schürze) auf die Schürze
    jedes Gestenbilds gelegt."""
    b = bogen("sitcom_mutter")
    farben = [(249, 189, 159), (236, 167, 140), (241, 184, 155)]
    S = b.get("idle", 0)
    ms = _schuerze(S, farben, (90, 160))
    ys, xs = np.nonzero(ms)
    y0, x0 = ys.min(), xs.min()
    hs, ws = ys.max() - y0 + 1, xs.max() - x0 + 1
    for an, bilder in (("augen_verdrehen", (1, 2)), ("lachen", (1, 2)), ("reden_huefte", (1,))):
        for i in bilder:
            c = b.get(an, i)
            m = _schuerze(c, farben, (90, 160))
            ty, tx = np.nonzero(m)
            oy, ox = ty.min(), tx.min()
            for y, x in zip(ty, tx):
                qy, qx = y0 + (y - oy) % hs, x0 + (x - ox) % ws
                c[y, x] = S[qy, qx] if ms[qy, qx] else (249, 189, 159, 255)
            lab, n = ndimage.label(c[..., 3] > 0, np.ones((3, 3)))   # lose Pixel (am Dutt, Nr 1340) weg
            for l, gr in enumerate(ndimage.sum(np.ones_like(lab), lab, range(1, n + 1)), 1):
                if gr < 4:
                    c[lab == l] = 0
            b.put(an, i, c)


def nr_1195():
    """Gerd Glück rad_drehen: In 2 hielt er ein kleines eingebranntes Rad, das in keinem anderen Bild vorkam und
    nicht zum großen Glücksrad im Raum passt. Neu (Gemini aus Bild 2): Rad entfernt, Gerd stößt mit weit
    ausgestrecktem Arm zum Andrehen nach vorn, Mikrofon bleibt in der hinteren Hand."""
    _gemini_bild("gerd_glueck", "rad_drehen", 2)


def _schilder(c):
    """Weiße Preisschilder (kleine, hohe weiße Flächen unterhalb der Schultern) als (x0, y0, x1, y1)."""
    weiss = (c[..., 3] > 0) & (c[..., :3].astype(int).min(2) > 225)
    lab, n = ndimage.label(weiss)
    aus = []
    for sl in ndimage.find_objects(lab):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if 5 <= h <= 14 and 2 <= w <= 7 and h > w and sl[0].start > 50:
            aus.append((sl[1].start, sl[0].start, sl[1].stop - 1, sl[0].stop - 1))
    return aus


def nr_52():
    """Gerd Glück (mit Nr 1242): Das Preisschild schwebte mit Lücke unter Hand und Ärmel, in praesentieren hing ein
    zweites Schild unter der offenen Hand. Neu: in jedem Bild ein dunkelvioletter Faden von der oberen Schildkante
    senkrecht bis zum Ärmel bzw. zur Hand darüber (Lücke bis 14 px); das zweite Schild in praesentieren fällt weg."""
    b = bogen("gerd_glueck")
    FADEN = (100, 42, 144, 255)
    for an, d in b.d["animationen"].items():
        for i in range(d["bilder"]):
            c = b.get(an, i)
            for x0, y0, x1, y1 in _schilder(c):
                if an == "praesentieren" and x0 > 110:
                    blk = c[y0 - 2:y1 + 3, x0 - 2:x1 + 3]
                    blk[...] = 0
                    continue
                x = (x0 + x1) // 2
                y = y0 - 1
                while y > 0 and c[y, x, 3] > 0 and y >= y0 - 2:   # Umriss des Schilds überspringen
                    y -= 1
                luecke = 0
                while y - luecke > 0 and c[y - luecke, x, 3] == 0:
                    luecke += 1
                if 1 <= luecke <= 14:
                    c[y - luecke + 1:y + 1, x] = FADEN
            b.put(an, i, c)


def nr_1104():
    """Kalle entsetzt, jubel, kabel, tabelle: Der Laptop unter dem Arm verschwand mit dem ersten Gestenbild und war
    am Ende wieder da. Neu: Bild 0 jeder Abfolge ist eine Ablegepose (Gemini aus dem Stand: tiefe Hocke, Laptop
    hinter den Fersen auf den Boden gestellt, Hand noch darauf); in allen weiteren Bildern steht der Laptop dort
    (hinter der Figur). Die Folgen beginnen und enden ohnehin auf 0, also Ablegen am Anfang und Aufheben am Ende."""
    b = bogen("kalle")
    ablegen = np.asarray(Image.open(GEMINI_R1 / "kalle_ablegen.png").convert("RGBA")).copy()
    laptop = np.asarray(Image.open(GEMINI_R1 / "kalle_laptop_boden.png").convert("RGBA"))
    lm = laptop[..., 3] > 0
    for an in ("entsetzt", "jubel", "kabel", "tabelle"):
        b.put(an, 0, ablegen)
        for i in range(1, b.anim(an)["bilder"]):
            c = b.get(an, i)
            frei = lm & (c[..., 3] == 0)
            c[frei] = laptop[frei]
            b.put(an, i, c)


def _oberkoerper_groesser(fr, hoehe, cx, sitz, schulter, hals, s_rumpf, s_kopf):
    """Verzieht ein Einzelbild so, dass ab der Sitzfläche nach oben alles wächst: unter `sitz` Maß 1, bis
    `schulter` linear auf s_rumpf, bis `hals` auf s_kopf, darüber s_kopf. Wachstum um die Spalte cx, nach oben
    (Füße und Kiste bleiben stehen). Nächster Nachbar, also keine neuen Farben."""
    H, W = fr.shape[:2]

    def mass(y):
        if y >= sitz:
            return 1.0
        if y >= schulter:
            return 1 + (s_rumpf - 1) * (sitz - y) / (sitz - schulter)
        if y >= hals:
            return s_rumpf + (s_kopf - s_rumpf) * (schulter - y) / (schulter - hals)
        return s_kopf
    out = np.zeros((hoehe, W, 4), np.uint8)
    ys = H - 1.0 + 0.5
    for oy in range(hoehe - 1, -1, -1):
        sy = int(np.floor(ys))
        if sy < 0:
            break
        m = mass(sy)
        xs = np.round(cx + (np.arange(W) + 0.5 - cx) / m - 0.5).astype(int)
        ok = (xs >= 0) & (xs < W)
        out[oy, ok] = fr[sy, xs[ok]]
        ys -= 1.0 / m
    return out


def nr_217():
    """Sitcom-Vater auf der Kiste: Kopf und Oberkörper waren kleiner als im Stand (Kopfbreite 29 statt 36 px), die
    Sitzhöhe samt Kiste stimmt aber. Darum wachsen nur Rumpf (bis 1,12) und Kopf (1,22) nach oben; Kiste, Beine
    und Hände auf den Knien bleiben. Der Bogen wird dafür 14 px höher."""
    b = bogen("sitcom_vater_kiste")
    nh = b.H + 14
    n = b.im.shape[1] // b.W
    neu = np.zeros((nh, b.im.shape[1], 4), np.uint8)
    for i in range(n):
        fr = b.im[:, i * b.W:(i + 1) * b.W]
        neu[:, i * b.W:(i + 1) * b.W] = _oberkoerper_groesser(fr, nh, 70, 88, 56, 36, 1.12, 1.22)
    b.im, b.H = neu, nh
    b.d["bild"] = [b.W, nh]

def _minka_kopf_halsband(b):
    """Sebastian 12.12.: Im Gang war Minkas Halsband mit Schleife dunkel statt rosa, sitzend endete das Gesicht
    rechts an einer geraden Kante (abgeschnitten). Gang: dicke dunkle Stellen in Halsband und Schleife (mindestens
    drei dunkle Nachbarn, also nicht die Kontur) werden rosa wie sitzend. Sitzend: die längste gerade rechte Kante
    am Kopf wölbt sich bis 2 px nach außen (Wange und Schnauze), mit Kontur."""
    W = b.W
    k_ = (38, 43, 68)

    def ohr(f):
        return int(np.nonzero(f[..., 3].any(1))[0].min())
    ref = ohr(b.im[:, 13 * W:14 * W])
    for k in range(13, 25):
        f = b.im[:, k * W:(k + 1) * W]
        dy = ohr(f) - ref
        m = f[..., 3] > 0
        dunkel = (f[..., 0] < 100) & m
        reg = np.zeros(m.shape, bool)
        reg[21 + dy:28 + dy, 57:72] = True
        reg[16 + dy:25 + dy, 56:62] = True
        nb = np.pad(dunkel, 1)
        zahl = nb[:-2, 1:-1].astype(int) + nb[2:, 1:-1] + nb[1:-1, :-2] + nb[1:-1, 2:]
        f[reg & dunkel & ndimage.binary_erosion(m) & (zahl >= 3), :3] = (246, 117, 122)
    # Sitzend: Gesicht rechts nachgezeichnet (Wange, rosa Nase, Mundstrich) statt gerader Kante. Bild 0-8 haben
    # denselben Kopf (Ohrspitze y 2). Putzen 9-12 bleibt wie gezeichnet, nur Bild 9 bekommt die Nase.
    w_, r_ = (255, 255, 255, 255), (246, 117, 122, 255)
    kk = (*k_, 255)
    sitz = {  # Zeile: (x ab, Pixel)  W weiß, R rosa, K Kontur, E Auge (Kontur), . leer
        8: (63, "WWWWWWWK.."), 9: (63, "WWWWWWWWK."), 10: (63, "WWEEEWWWK."), 11: (63, "WWEEEWWWK."),
        12: (63, "WWWWWWWWK."), 13: (63, "WWWWWWWRRK"), 14: (63, "WWWWWWWKWK"), 15: (63, "WWWWWWWWK."),
        16: (63, "WWWWWWK..."),
    }
    farbe = {"W": w_, "R": r_, "K": kk, "E": kk, ".": (0, 0, 0, 0)}
    for k in range(0, 9):
        f = b.im[:, k * W:(k + 1) * W]
        dy = ohr(f) - 2
        for y, (x0, zeile) in sitz.items():
            for i, ch in enumerate(zeile):
                f[y + dy, x0 + i] = farbe[ch]
    f = b.im[:, 9 * W:10 * W]
    for x in (63, 64):
        if tuple(f[15, x, :3]) == (255, 255, 255):
            f[15, x] = r_


def nr_53():
    """Minka war fast nur Weiß mit dünnem Innenstrich und wirkte neben Pixel unfertig. Neu: eine kühle Schattenform
    (das Hellblau ihrer Schwanzunterseite) auf allem Weiß, das weit vom Licht oben links liegt (mindestens 10 px
    schräg nach oben links bis zum Umriss), zwischen Brust (42 Prozent der Höhe) und Schwanz (80 Prozent).
    Sitzend reicht sie von der Brust über die Vorderbeine zur Hinterpfote, im Gang liegt sie unter dem Bauch;
    Oberseite, Kopf und Schleife bleiben weiß. In allen Bildern gleich gerechnet, damit nichts flackert."""
    b = bogen("minka")
    _minka_kopf_halsband(b)
    n = b.im.shape[1] // b.W
    for k in range(n):
        x0 = k * b.W
        fr = b.im[:, x0:x0 + b.W]
        m = fr[..., 3] > 0
        ys = np.nonzero(m.any(1))[0]
        if len(ys) == 0:
            continue
        top, bot = ys.min(), ys.max()
        weiss = (fr[..., :3] == 255).all(-1) & m
        dist = np.zeros(m.shape, int)
        for y in range(1, b.H):
            dist[y, 1:] = np.where(m[y, 1:] & m[y - 1, :-1], np.minimum(dist[y - 1, :-1] + 1, 20), 0)
        schatten = weiss & (dist >= 10)
        h = bot - top
        schatten[:top + int(h * 0.42)] = False
        schatten[top + int(h * 0.80):] = False
        schatten = ndimage.binary_opening(schatten, np.ones((2, 2))) & weiss
        fr[schatten, :3] = (192, 203, 220)


def nr_51():
    """Straßenmusiker W3: Der durchsichtige Regenmantel bestand nur aus unterbrochenen hellen Linien, die um die
    Oberschenkel liefen. Neu: die Fläche zwischen Mantelkontur und Körper (links vom Körper, Kapuze bis Saum) bekommt
    einen einheitlichen Durchsichtston (hellblau, Deckkraft 90/255), der äußere Umriss wird durchgezogen."""
    b = bogen("strassenmusiker_w3")
    n = b.im.shape[1] // b.W
    for k in range(n):
        x0 = k * b.W
        fr = b.im[:, x0:x0 + b.W]
        m = fr[..., 3] > 0
        zu = ndimage.binary_closing(np.pad(m, 6), np.ones((7, 7)))[6:-6, 6:-6]
        mantel = ndimage.binary_fill_holes(zu) & ~m
        mantel[:, 58:] = False
        mantel[150:] = False
        mantel[:35] = False
        lab, anz = ndimage.label(mantel)
        if anz:
            gr = ndimage.sum(mantel, lab, range(1, anz + 1))
            mantel = np.isin(lab, [i + 1 for i, g in enumerate(gr) if g >= 30])
        fr[mantel] = (205, 218, 232, 90)
        ges = m | mantel
        fr[ges & ~ndimage.binary_erosion(ges) & mantel] = (38, 43, 68, 255)


def nr_1364():
    """Oma walk: Im Gang begann der Dutt bei y 6 bis 7 statt 2 wie im Stand, die Figur wurde beim Losgehen kürzer.
    Jedes Gangbild wird so weit angehoben, dass der Scheitel wieder auf Standhöhe liegt, und die Unterschenkel werden
    um denselben Betrag verlängert (Schnitt in Schienbeinhöhe), damit die Sohlen auf dem Boden bleiben."""
    b = bogen("oma")
    stand_oben = int(np.nonzero(b.get("idle", 0)[..., 3].any(1))[0].min())
    for i in range(b.anim("walk")["bilder"]):
        c = b.get("walk", i)
        d = int(np.nonzero(c[..., 3].any(1))[0].min()) - stand_oben
        if d <= 0:
            continue
        hoch = np.zeros_like(c)
        hoch[:-d] = c[d:]
        b.put("walk", i, strecken(hoch, 165 - d, d))


def _drehen(c, maske, px, py, grad):
    """Pixel der Maske um (px, py) drehen (grad > 0: im Uhrzeigersinn auf dem Bildschirm), inverse Abbildung mit
    nächstem Nachbarn, damit keine Löcher entstehen."""
    out = c.copy()
    out[maske] = 0
    t = np.radians(grad)
    ct, st = np.cos(t), np.sin(t)
    ys, xs = np.nonzero(maske)
    H, W = maske.shape
    zx = px + (xs - px) * ct - (ys - py) * st
    zy = py + (xs - px) * st + (ys - py) * ct
    x0, x1 = int(min(zx.min(), xs.min())) - 1, int(max(zx.max(), xs.max())) + 2
    y0, y1 = int(min(zy.min(), ys.min())) - 1, int(max(zy.max(), ys.max())) + 2
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            ix = int(round(px + (x - px) * ct + (y - py) * st))
            iy = int(round(py - (x - px) * st + (y - py) * ct))
            if 0 <= ix < W and 0 <= iy < H and maske[iy, ix]:
                out[y, x] = c[iy, ix]
    return out


def _haut_maske(c, box):
    x0, y0, x1, y1 = box
    m = np.zeros(c.shape[:2], bool)
    m[y0:y1, x0:x1] = c[y0:y1, x0:x1, 3] > 0
    r, g, bl = (c[..., i].astype(int) for i in range(3))
    m &= ((r > 180) & (g > 120) & (bl > 80) & (bl < 190) & (r - bl > 40)) | ((r < 60) & (g < 60) & (bl < 70))
    lab, n = ndimage.label(m)
    if not n:
        return m
    return lab == int(np.argmax(ndimage.sum(m, lab, range(1, n + 1)))) + 1


def _flicken(c, box, umriss):
    """Nach dem Drehen: 1-px-Spalten im Umriss schließen, Splitter unter 6 px entfernen."""
    x0, y0, x1, y1 = box
    a = c[..., 3] > 0
    zu = ndimage.binary_closing(a, np.ones((3, 3))) & ~a
    zu[:y0] = False
    zu[y1:] = False
    zu[:, :x0] = False
    zu[:, x1:] = False
    c[zu] = (*umriss, 255)
    a = c[..., 3] > 0
    lab, n = ndimage.label(a)
    for i, g in enumerate(ndimage.sum(a, lab, range(1, n + 1))):
        if g < 6:
            c[lab == i + 1] = 0


def nr_1011():
    """Hermes joggen: Fäuste und Tasche standen in allen Bildern still, nur die Beine liefen. Jetzt pendeln beide Arme
    gegenläufig zu den Beinen: der vordere Unterarm mit Faust um den Ellbogen (±10 Grad), der hintere Arm um die
    Schulter (±8 Grad), je Bild mit dem Wippen des Körpers mitgeführt. Die Füße bleiben wie gezeichnet (ein
    flacher Fuß aus dem Muster sah neben dem gemalten Fuß schlechter aus)."""
    b = bogen("hermes")
    oben = lambda c: int(np.nonzero(c[..., 3].any(1))[0].min())  # noqa: E731
    t0 = oben(b.get("joggen", 0))
    for i in range(b.anim("joggen")["bilder"]):
        c = b.get("joggen", i)
        dy = oben(c) - t0
        ph = np.cos(2 * np.pi * i / 8)
        c = _drehen(c, _haut_maske(c, (93, 58 + dy, 125, 94 + dy)), 91, 88 + dy, 10 * ph)
        _flicken(c, (86, 55 + dy, 128, 96 + dy), (24, 20, 37))
        c = _drehen(c, _haut_maske(c, (22, 68 + dy, 48, 108 + dy)), 49, 66 + dy, -8 * ph)
        _flicken(c, (18, 62 + dy, 52, 112 + dy), (24, 20, 37))
        b.put("joggen", i, c)


def _vier_beine_gang(S, beine, n=8, stand=5, weg=20, hub=(2, 4, 2), federn=(0, -1, -1, 0, 0, -1, -1, 0),
                     umriss=(38, 43, 68, 255), grenzen=None):
    """Gang aus einem Standbild mit vier senkrechten Beinen (wie nr_1410): jedes Bein ist das Stück unterhalb seiner
    Ansatzzeile in seiner Spalte, das bis zum Boden reicht. Standphase: um die Hüfte geschert, der Fuß wandert
    gleichmäßig um `weg` nach hinten; Schwungphase: von unten gestaucht (Anheben) und nach vorn. beine:
    name -> (x0, x1, oben, phase, nah)."""
    a = S[..., 3] > 0
    grenzen = grenzen or {}
    BODEN = int(np.nonzero(a.any(1))[0].max())
    schwung = n - stand
    stuecke, ansatz = {}, {}
    koerper = S.copy()
    for name, (x0, x1, oben, _, nah) in beine.items():
        m = np.zeros(a.shape, bool)
        m[oben:, x0:x1] = a[oben:, x0:x1]
        for y_ab, xa, xb in grenzen.get(name, ()):          # Pfoten, die unten in die Nachbarspalte reichen
            m[y_ab:] = False
            m[y_ab:, xa:xb] = a[y_ab:, xa:xb]
        for y_ab, xa, xb in grenzen.get(name, ()):          # Pfoten, die unten in die Nachbarspalte reichen
            m[y_ab:] = False
            m[y_ab:, xa:xb] = a[y_ab:, xa:xb]
        lab, _ = ndimage.label(m)
        m = np.isin(lab, [l for l in np.unique(lab[BODEN - 3:]) if l])
        st = np.zeros_like(S)
        st[m] = S[m]
        stuecke[name] = st
        an = np.zeros_like(S)
        an[oben - 4:oben, x0:x1] = S[oben - 4:oben, x0:x1]
        ansatz[name] = an
        koerper[m] = 0
        if nah:
            for x in range(x0, x1):
                if a[oben - 1, x] and m[oben, x]:
                    koerper[oben, x] = umriss

    def lage(name, f):
        ph = (f - beine[name][3]) % n
        if ph < stand:
            return weg / 2 - weg * ph / (stand - 1), 0
        k = ph - stand + 1
        return -weg / 2 + weg * k / (schwung + 1), hub[k - 1]

    def bein(name, f):
        x0, x1, oben, _, _ = beine[name]
        hufte = oben - 4
        st = stuecke[name].copy()
        st[hufte:oben] = ansatz[name][hufte:oben]
        dx, hoch = lage(name, f)
        aus = np.zeros_like(S)
        quellen = np.arange(hufte, BODEN + 1)
        tt = (quellen - hufte) / (BODEN - hufte)
        ziele = quellen + federn[f] * (1 - tt) - hoch * tt
        for yy in range(hufte - 1, BODEN + 1):
            if yy < ziele[0] - 0.5 or yy > ziele[-1] + 0.5:
                continue
            i = int(np.argmin(np.abs(ziele - yy)))
            z = np.roll(st[quellen[i]], round(dx * tt[i]), 0)
            mm = z[..., 3] > 0
            aus[yy][mm] = z[mm]
        return aus

    bilder = []
    for f in range(n):
        out = np.zeros_like(S)
        k = np.roll(koerper, federn[f], 0)
        out[k[..., 3] > 0] = k[k[..., 3] > 0]
        for name in beine:
            if not beine[name][4]:
                bb = bein(name, f)
                mm = (bb[..., 3] > 0) & (out[..., 3] == 0)
                out[mm] = bb[mm]
        for name in beine:
            if beine[name][4]:
                bb = bein(name, f)
                mm = bb[..., 3] > 0
                out[mm] = bb[mm]
        bilder.append(out)
    return bilder


def nr_1198():
    """Hyäne walk: Die gemalten Gangbilder hielten die vordere Pfote drei Bilder still und ließen sie dann um 23 px
    springen, Rumpf und Größe schwankten. Neu: ein Standbild mit vier senkrechten Beinen (Gemini aus Gangbild 1,
    quellen/hyaene/stand_gemini.png, auf die Palette der Gangbilder gerundet) und daraus der Gang wie bei der
    Ziege: Standphase 5 Bilder, die Pfote wandert gleichmäßig 5 px je Bild nach hinten, 3 Bilder Schwung."""
    b = bogen("hyaene")
    q = np.asarray(Image.open(R / "tools/nacharbeit/quellen/hyaene/stand_gemini.png").convert("RGBA"))
    S = np.zeros((b.H, b.W, 4), np.uint8)
    unten_alt = unten(b.get("walk", 0))
    y0 = unten_alt - (q.shape[0] - 1)
    x0 = (b.W - q.shape[1]) // 2
    S[max(0, y0):y0 + q.shape[0], x0:x0 + q.shape[1]] = q[max(0, -y0):]
    beine = {"hinten_nah": (41 + x0, 59 + x0, 69 + y0, 0, True), "vorn_nah": (87 + x0, 107 + x0, 65 + y0, 2, True),
             "hinten_fern": (15 + x0, 41 + x0, 69 + y0, 4, False), "vorn_fern": (72 + x0, 87 + x0, 65 + y0, 6, False)}
    grenzen = {"vorn_fern": [(93 + y0, 72 + x0, 91 + x0)], "vorn_nah": [(93 + y0, 91 + x0, 107 + x0)],
               "hinten_fern": [(93 + y0, 15 + x0, 37 + x0)], "hinten_nah": [(93 + y0, 37 + x0, 59 + x0)]}
    for i, c in enumerate(_vier_beine_gang(S, beine, umriss=(36, 24, 20, 255), grenzen=grenzen)):
        b.put("walk", i, c)


def nr_1193():
    """Gepard rennen: Die gemalten Galoppbilder hatten keine durchgehende Beinfolge (Pfoten sprangen, Vorder- und
    Hinterbeine tauschten ohne Übergang). Neu: vier Galopp-Phasen aus einem Gemini-Posenbogen (quellen/gepard/
    galopp_1..4.png, auf die Palette des Bogens gerundet) in der Reihenfolge gestreckte Flugphase, Vorderpfote setzt
    auf, gesammelt, Hinterpfoten stoßen ab. Stirnband an derselben Stelle, Flugphase 8 px über dem Boden."""
    b = bogen("gepard")
    folge = [(2, 96), (3, 104), (4, 104), (1, 104)]
    for i, (n, boden) in enumerate(folge):
        q = np.asarray(Image.open(R / f"tools/nacharbeit/quellen/gepard/galopp_{n}.png").convert("RGBA"))
        rot = (q[..., 0] > 180) & (q[..., 1] < 90) & (q[..., 2] < 120) & (q[..., 3] > 0)
        x0 = 169 - int(np.nonzero(rot)[1].max())
        y0 = boden - (q.shape[0] - 1)
        c = np.zeros((b.H, b.W, 4), np.uint8)
        xa, xb = max(0, x0), min(b.W, x0 + q.shape[1])
        c[y0:y0 + q.shape[0], xa:xb] = q[:, xa - x0:xb - x0]
        b.put("rennen", i, c)
    for i in range(4, 8):
        b.put("rennen", i, np.zeros((b.H, b.W, 4), np.uint8))
    b.anim("rennen").update(bilder=4, ms=80)


def nr_1012():
    """Archimedes heureka (Nr 1012): Über den laufenden Beinen blieb der gebeugte Zeichner-Oberkörper wie im Stand.
    Neu aus dem Lauf-Rig mit vorgeneigtem Oberkörper (tools/nacharbeit/archimedes_vorneigen.py -> stand_lauf.png,
    6 Grad um die Handtuchkante), Zirkel bleibt in der Hand. Platz im Bild wie der alte Rig-Streifen (41, -8)."""
    b = bogen("archimedes_handtuch")
    s = np.asarray(Image.open(R / "tools/lauf_rig/figuren/archimedes_handtuch/heureka3.png").convert("RGBA"))
    w = s.shape[1] // 8
    for i in range(8):
        c = np.zeros((b.H, b.W, 4), np.uint8)
        f = s[8:8 + b.H, i * w:(i + 1) * w]
        c[:f.shape[0], 41:41 + w] = f
        lab, n = ndimage.label(c[..., 3] > 0)       # abgelöste Pixel der Drehung (Haarspitzen, Kniekante)
        for j, g in enumerate(ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1)), 1):
            if g <= 3:
                c[lab == j] = 0
        b.put("heureka", i, c)


def _rig_zellen(fid, an):
    """Fertig eingesetzte Rig-Bilder (Streifen aus Zellen in Bildgröße) zurück ins Blatt; die Streifen entstehen
    aus dem Lauf-Rig plus tools/animation_einbau.py und liegen unter quellen/rig_zellen/."""
    b = bogen(fid)
    s = np.asarray(Image.open(R / f"tools/nacharbeit/quellen/rig_zellen/{fid}_{an}.png").convert("RGBA"))
    for i in range(s.shape[1] // b.W):
        b.put(an, i, s[:, i * b.W:(i + 1) * b.W])


def nr_1187():
    """Dr. Werbepause rennen (Nr 1187): Lauf-Rig mit knie_strecken/bein_vor, Fuß setzt vor der Hüfte auf."""
    _rig_zellen("dr_werbepause", "rennen")


def nr_1352():
    """Zeldina Finale walk (Nr 1352): Lauf-Rig mit abrollen/knie_schwung, Standfuß flach, freier Fuß hebt ab."""
    _rig_zellen("zeldina_finale", "walk")


def nr_825():
    """Pixel walk (Nr 825): Bei 30 ms je Bild lasen sich die Beine als Trippeln, weil Rücken und Schwanz fast still
    standen. Im Spieltempo (Beinfaktor 1,1) ist der Takt für eine kleine Katze richtig, daher bleibt er. Neu: der
    Körper hebt sich zwischen den Kontaktbildern um 1 px mehr (Beine darunter gestreckt), und der Schwanz pendelt
    einmal je Zyklus um bis zu 2 px an der Spitze."""
    b = bogen("pixel")
    cut, hub = 90, [0, 1, 1, 1, 0, 1, 1, 1]
    for i in range(8):
        c = b.get("walk", i)
        d = hub[i]
        if d:
            n = c.copy()
            n[:cut - d] = c[d:cut]
            n[cut - d:cut] = c[cut]
            c = n
        sw = 2.0 * math.sin(2 * math.pi * i / 8)
        oben, basis, x0, x1 = 34, 74, 46, 74
        t = c[oben:basis, x0:x1].copy()
        c[oben:basis, x0:x1] = 0
        for y in range(oben, basis):
            dx = int(round(sw * (basis - y) / (basis - oben)))
            zeile = t[y - oben]
            for x in range(x0, x1):
                if zeile[x - x0, 3] and 0 <= x + dx < b.W and not c[y, x + dx, 3]:
                    c[y, x + dx] = zeile[x - x0]
        b.put("walk", i, c)


def _anhaengen(b, an, zellen):
    """Animation an das Blattende verlegen (neue Zellen rechts, nur bei einzeiligen Blättern ohne "spalten")."""
    assert "spalten" not in b.d and b.im.shape[0] == b.H
    von = b.im.shape[1] // b.W
    b.im = np.concatenate([b.im] + [z for z in zellen], 1)
    b.sp = b.im.shape[1] // b.W
    a = b.anim(an)
    a["von"], a["bilder"] = von, len(zellen)


def nr_1221():
    """Zappmann hinsetzen (Nr 1221): von fast gestreckten Beinen sprang er direkt in den Sitz. Neu dazwischen die
    gebeugte Pose aus halb_aufstehen 2, mit den Füßen auf den Stand von Bild 1 gelegt; die Animation zieht dafür
    ans Blattende (vier Zellen)."""
    b = bogen("zappmann")
    z = [b.get("hinsetzen", i) for i in range(3)]
    hocke = b.get("halb_aufstehen", 2)
    hocke = _verschieben(hocke, _boden_dx(z[1], hocke))
    _anhaengen(b, "hinsetzen", [z[0], z[1], hocke, z[2]])
    b.anim("hinsetzen")["folge"] = [0, 0, 1, 1, 2, 3, 3, 3, 3]


def nr_1188():
    """Erzähler fluestern, drehbuch_suchen, drehbuch_zurueck (Nr 1188): die tiefe Hocke (Bild 1) war rund ein Viertel
    größer gezeichnet als der Stand, Hut und Kopf blieben fast auf Stehhöhe. Bild 1 auf 0,76 verkleinert (nächster
    Nachbar), unten angesetzt, Schuhe per Bodenabgleich auf Bild 0; Kopf und Schultern sinken so mit."""
    b = bogen("erzaehler")
    for an in ("fluestern", "drehbuch_suchen", "drehbuch_zurueck"):
        c = b.get(an, 1)
        nw, nh = int(b.W * 0.76), int(b.H * 0.76)
        r = np.asarray(Image.fromarray(c).resize((nw, nh), Image.NEAREST))
        n = np.zeros_like(c)
        x0 = (b.W - nw) // 2
        n[b.H - nh:, x0:x0 + nw] = r
        b.put(an, 1, _verschieben(n, _boden_dx(b.get(an, 0), n)))


def nr_1236():
    """Fledermann kopfüber, reden_finger und laken_werfen (Nr 1236): in Bild 1 war die Figur 16 px kürzer, der
    Kopf rückte hoch, wurde rötlich und verlor Monokel und hellen Augenrand. Bild 1 wird von den Schuhen aus auf die
    Länge von Bild 0 gestreckt (Mantel, Flügel), dann sitzt der Kopf aus Bild 0 an seiner Stelle."""
    b = bogen("fledermann_kopfueber")
    for an in ("reden_finger", "laken_werfen"):
        c0, c1 = b.get(an, 0), b.get(an, 1)
        u0 = int(np.nonzero((c0[..., 3] > 0).any(1))[0].max())
        u1 = int(np.nonzero((c1[..., 3] > 0).any(1))[0].max())
        if an == "laken_werfen":                 # das Laken hängt bis zum Bildrand; Länge am Kopf messen
            u0, u1 = 170, 155
        oben = 2
        n = np.zeros_like(c1)
        f = (u1 - oben) / (u0 - oben)
        for y in range(oben, b.H):
            q = oben + int(round((y - oben) * f))
            if q < b.H:
                n[y] = c1[q]
        n[:oben] = c1[:oben]
        k = c0[136:177, 70:105]
        n[136:177, 70:105][k[..., 3] > 0] = k[k[..., 3] > 0]
        b.put(an, 1, n)


def nr_1107():
    """Morphäus kater_halten (Nr 1107): nach dem Hochgreifen (2) kamen die Hände in 3 leer zurück, erst 4 hielt den
    Kater. Bild 3 entfällt in der Folge: vom Griff nach oben direkt zum Kater im Arm. welt_3.gd blendet Pixel nach
    7 Takten (0,84 s) aus, genau mit Bild 4."""
    bogen("morphaeus").anim("kater_halten")["folge"] = [0, 0, 1, 1, 2, 2, 2] + [4] * 20


def nr_1218():
    """Sitcom-Vater ohne Keksdose (Nr 1218): bei W4_SIT_VAT_0570 zerspringt die Hühner-Keksdose, danach hielt er sie
    im Stand, beim Reden und im Gang wieder im Arm. Neu am Blattende: idle_leer, talk_leer, walk_leer. Grundbild
    ist der Stand mit den Händen auf dem Bauch (Gemini, nur der Ausschnitt um Arme und Dose übernommen,
    tools/lauf_rig/figuren/sitcom_vater_leer/stand.png). Atmen und Mundbilder kommen aus den alten Bildern
    (Oberkörper eine Zeile tiefer bzw. die geänderten Mundpixel), der Gang aus tools/lauf_rig/scher_gang.py mit
    diesem Stand (Hose und Hausschuh pixelgenau aus dem Stand, wie walk). welt_4.gd schaltet nach dem Zerspringen um. In arme_hoch 2 fliegt ein Flügel
    der Dose rechts oben aus dem Bild."""
    b = bogen("sitcom_vater")
    # Scher-Gang (tools/lauf_rig/scher_gang.py), Nr 1217: 12 Bilder je Schritt (Sebastian „runder“), gleiche Dauer
    s = np.asarray(Image.open(R / "tools/nacharbeit/quellen/rig_zellen/sitcom_vater_walk.png").convert("RGBA"))
    alt = b.anim("walk")
    b.im[:, alt["von"] * b.W:(alt["von"] + alt["bilder"]) * b.W] = 0    # alte Zellen leeren
    _anhaengen(b, "walk", [s[:, i * b.W:(i + 1) * b.W] for i in range(s.shape[1] // b.W)])
    b.anim("walk").update(ms=73, schritt_px=48)
    leer = np.asarray(Image.open(R / "tools/lauf_rig/figuren/sitcom_vater_leer/stand.png").convert("RGBA"))
    alt0 = b.get("idle", 0)

    def atmen(c):
        n = c.copy()
        n[1:117] = c[:116]
        n[0] = 0
        return n

    def umbauen(c):
        if (c != alt0).any(-1).sum() > (c != atmen(alt0)).any(-1).sum():
            grund, neu = atmen(alt0), atmen(leer)
        else:
            grund, neu = alt0, leer.copy()
        anders = (c != grund).any(-1)
        anders[46:] = False                  # nur Kopf und Mund, Reste der Dose bleiben weg
        lab, n = ndimage.label(anders)
        for k in range(1, n + 1):
            if (lab == k).sum() < 4:
                anders[lab == k] = False
        neu[anders] = c[anders]
        return neu

    zellen, anims = [], {}
    for an in ("idle", "talk"):
        a = b.anim(an)
        anims[an + "_leer"] = dict(a, von=b.sp + len(zellen))
        zellen += [umbauen(b.get(an, i)) for i in range(a["bilder"])]
    g = np.asarray(Image.open(R / "tools/lauf_rig/figuren/sitcom_vater_leer/gehen_scher.png").convert("RGBA"))
    a = b.anim("walk")
    anims["walk_leer"] = dict(a, von=b.sp + len(zellen))
    zellen += [g[:, i * b.W:(i + 1) * b.W] for i in range(a["bilder"])]
    b.im = np.concatenate([b.im] + zellen, 1)
    b.sp = b.im.shape[1] // b.W
    b.d["animationen"].update(anims)

    # Flügel: linke untere Hälfte der Dose aus arme_hoch 1, gedreht, rechts oben angeschnitten
    c1, c2 = b.get("arme_hoch", 1), b.get("arme_hoch", 2)
    teil = c1[20:39, 113:131].copy()
    haut = np.all(teil[..., :3] == (234, 184, 159), -1) | np.all(teil[..., :3] == (220, 177, 156), -1)
    teil[haut] = 0
    teil = np.asarray(Image.fromarray(teil).rotate(-35, Image.NEAREST, expand=True))
    h, w = teil.shape[:2]
    x0, y0 = b.W - w + 6, 0
    ziel = c2[y0:y0 + h, x0:b.W]
    stueck = teil[:, :b.W - x0]
    m = (stueck[..., 3] > 0) & (ziel[..., 3] == 0)
    ziel[m] = stueck[m]
    b.put("arme_hoch", 2, c2)


KORREKTUREN = {int(k[3:]): f for k, f in dict(globals()).items() if k.startswith("nr_")}

if __name__ == "__main__":
    for nr in sorted(KORREKTUREN):
        KORREKTUREN[nr]()
    for b in _bogen.values():
        b.speichern()
    print("Korrekturen:", ", ".join(f"Nr {n}" for n in sorted(KORREKTUREN)), "| Bögen:", ", ".join(sorted(_bogen)))
