"""Paket P25 (22.12.2026): GIF-Liste Nr. 94–103 mit PixelLab.

Nr. 95 Sitcom-Vater aufspringen: Gemini lehnt das GIF ab, darum Weg C (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) zwischen den gezeichneten Posen Stand, Hocke und Luft. Die alten Luftbilder
3 und 4 (dieselbe Pose, nur tiefer) und das Landebild mit abgeschnittenen Pantoffeln fallen weg. Damit er wirklich
abhebt, wird der Bogen oben um 14 Zeilen höher (der Fußpunkt bleibt unten) und die Luftbilder werden angehoben.

Nr. 94 und 96–103: Sebastians GIFs aus dem Gemini-Chat. Gemini hat sie aus den Spiel-Sprites gemacht, deshalb müssen
sie nicht neu gezeichnet werden: gif_umzeichnen.py rechnet sie auf die Zelle, die Farben und die Linien des Sprites
um. PixelLab füllt nur bei Nr. 96 die verwischten Bilder (2 Generierungen). Die Dose fliegt dort als eigenes Bild
(props/w4_huehnerdose.png, welt_4.gd), weil sie aus Keramik ist und nicht flattert.

Quellen in quellen/stufe_c: pl25_<fid>_<anim>_<teil>.png (PixelLab, Streifen aus 9 Bildern: Anfangspose, dann Bild 1
bis 8) und gif25_<fid>.png (umgerechnete GIF-Bilder, so breit wie die neue Zelle).
Das Skript liest den Arbeitsstand und ist wiederholbar, auch nach einem Merge anderer Änderungen an der Figur.
Aufruf: python3 tools/nacharbeit/gifs25_pixellab.py [--gifs <Ordner> [Figur …]]   (--gifs rechnet die gif25-Streifen neu)
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import ConvexHull

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (Bogen, anhaengen, krumen_weg)
from stufe_c_finale import _hoeher  # noqa: E402
from stufe_c_welt3 import breiter  # noqa: E402
import gif_umzeichnen as gu  # noqa: E402

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def streifen(name):
    s = np.asarray(Image.open(QUELLEN / f"pl25_{name}.png").convert("RGBA"))
    w = s.shape[1] // 9
    return [s[:, i * w:(i + 1) * w].copy() for i in range(9)]


def auf_palette(c, pal):
    """Jeden Pixel auf die nächste Farbe der gezeichneten Posen setzen, halb durchsichtige Ränder weg oder deckend."""
    n = np.zeros_like(c)
    a = c[..., 3] > 127
    d = ((c[a][:, None, :3].astype(int) - pal[None]) ** 2).sum(-1)
    n[a, :3] = pal[d.argmin(1)]
    n[a, 3] = 255
    return n


def umriss_dunkel(c):
    """PixelLab lässt im Umriss einzelne helle Pixel stehen; Randpixel bekommen die Umrissfarbe (Rot des Kamms bleibt)."""
    a = c[..., 3] > 0
    rand = a & ~ndimage.binary_erosion(np.pad(a, 1), structure=np.ones((3, 3), bool))[1:-1, 1:-1]
    rand &= ndimage.binary_dilation(np.pad(~a, 1, constant_values=True))[1:-1, 1:-1]
    rand[-1] = False
    rgb = c[..., :3].astype(int)
    rot = (rgb[..., 0] > 150) & (rgb[..., 1] < 90)
    rot[c.shape[0] // 2:] = False   # der Kamm sitzt oben, Rot an den Pantoffeln ist ein Fremdpixel
    c[rand & (rgb.sum(-1) > 200) & ~rot] = sc.UMRISS
    return c


def gefieder_sauber(c):
    """Braune Einzelpixel auf dem Huhn (45 bis 78 Zeilen unter dem Scheitel) in die Farbe des Gefieders setzen."""
    oben = np.nonzero((c[..., 3] > 0).any(1))[0][0]
    rgb = c[..., :3].astype(int)
    hell = (c[..., 3] > 0) & (rgb.min(-1) > 200)
    dunkel = rgb.sum(-1) < 200
    rot = (rgb[..., 0] > 150) & (rgb[..., 1] < 90)
    m = (c[..., 3] > 0) & ~hell & ~dunkel & ~rot
    kasten = np.zeros(m.shape, bool)
    kasten[oben + 45:oben + 78, 74:112] = True
    lab, n = ndimage.label(m, structure=np.ones((3, 3), bool))
    _, (iy, ix) = ndimage.distance_transform_edt(~hell, return_indices=True)
    for k in range(1, n + 1):
        f = lab == k
        if f.sum() <= 8 and (f & kasten).sum() == f.sum():
            c[f] = c[iy[f], ix[f]]
    return c


def in_zelle(c, H, heben):
    """Bild unten bündig in die Zelle der Höhe H setzen und um heben Zeilen nach oben rücken."""
    n = np.zeros((H, c.shape[1], 4), np.uint8)
    y = H - c.shape[0] - heben
    n[y:y + c.shape[0]] = c
    return n


def nr_95():
    b = Bogen("sitcom_vater")
    _hoeher(b, 213 - b.H)
    teile = {t: streifen(f"sitcom_vater_aufspringen_{t}") for t in ("hocke", "hoch", "landung")}
    stand, hocke, luft = teile["hocke"][0], teile["hoch"][0], teile["landung"][0]   # die gezeichneten Posen
    px = np.concatenate([p[p[..., 3] > 0][:, :3] for p in (stand, hocke, luft)])
    pal = np.unique(px, axis=0).astype(int)
    # (Streifen, Bild, Zeilen angehoben)
    plan = ([("hocke", i, 0) for i in range(6)] + [("hoch", 0, 0)]
            + [("hoch", 1, 0), ("hoch", 2, 0), ("hoch", 3, 0), ("hoch", 4, 4), ("hoch", 5, 10), ("hoch", 6, 13)]
            + [("landung", 0, 14), ("landung", 1, 13), ("landung", 2, 8), ("landung", 3, 0), ("landung", 4, 0),
               ("landung", 5, 0)])
    bilder = []
    for t, i, heben in plan:
        c = teile[t][i]
        if i:
            c = gefieder_sauber(umriss_dunkel(sc.krumen_weg(auf_palette(c, pal), 4)))
        bilder.append(in_zelle(c, b.H, heben))
    a = b.anim("aufspringen")
    for i in range(a["bilder"]):   # alte Bilder weg
        b.put("aufspringen", i, np.zeros((b.H, b.W, 4), np.uint8))
    a["bilder"] = 0
    sc.anhaengen(b, "aufspringen", bilder)
    a["ms"] = 50
    a["folge"] = ([0, 1, 3, 5, 6, 6] + [7, 8, 9, 10, 11, 12, 13, 13, 14, 15, 16, 17, 18] + [6, 6, 6]
                  + [5, 4, 3, 2, 1, 0, 0])
    b.speichern()
    print(f"sitcom_vater aufspringen: {len(bilder)} Bilder, Folge {len(a['folge'])} Schritte à {a['ms']} ms")


# ---------------------------------------------------------------------------------------------- Nr. 94, 96–103: GIFs

NACHT, TINTE = (38, 43, 68), (24, 20, 37)
# fid: (GIF, Animation, Bezugspose, neue Zellbreite, Zeilen mehr, GIF-Bilder, Einstellungen für gif_umzeichnen)
GIFS = {
    "schwan": ("094_schwan", "fauchen", 0, 192, 28, range(1, 28), dict(umriss=NACHT, innen=None)),
    "sitcom_vater": ("096_sitcom_vater", "arme_hoch", 0, 148, 18, (3, 4, 9, 10, 11, 12),
                     dict(umriss=NACHT, innen=(16, 7, 6))),
    "sobek_land": ("097_sobek", "kriechen", 0, 240, 0, range(8, 26), dict(umriss=TINTE, innen=TINTE)),
    "steinmetz": ("098_steinmetz", "meisseln", 0, 168, 14,
                  (2, 4, 6, 7, 9, 11, 12, 13, 15, 16, 17, 18, 19, 21, 22, 23),
                  dict(umriss=TINTE, innen=TINTE, umfaerben=[((98, 66, 40), 40, (194, 133, 105))])),
    "troedel_experte": ("099_troedel_experte", "schaetzen", 0, 174, 0, (*range(1, 9), *range(10, 29)),
                        dict(umriss=NACHT, innen=(9, 3, 5))),
    "wonder_wilma": ("100_wonder_wilma", "seil_werfen", 0, 380, 0, [*range(0, 7), *range(8, 22), 24, 25, 28],
                     dict(umriss=TINTE, innen=TINTE, gruen=True)),
    "zappmann": ("101_zappmann", "halb_aufstehen", 1, 208, 0, range(2, 27), dict(umriss=NACHT, innen=(15, 7, 4))),
    "zappmann_haende": ("102_zappmann", "gesicht_haende", 1, 208, 0, (1, 2, 3, 4, 5, *range(11, 21)),
                        dict(umriss=NACHT, innen=(15, 7, 4))),
    "zeldina": ("103_zeldina", "stab_fangen", 0, 188, 14, (*range(1, 11), *range(15, 23)),
                dict(umriss=NACHT, innen=TINTE,
                     # Gemini zeichnet sie zum Schluss kleiner; auf die Höhe des Stands zurück
                     dehnen={16: 1.01, 17: 1.03, 18: 1.05, 19: 1.06, 20: 1.075, 21: 1.075, 22: 1.075})),
}


def gifs_umrechnen(ordner, nur=()):
    """GIFs -> gif25-Streifen. Gerechnet wird auf einer größeren Leinwand, damit Verschieben nichts abschneidet."""
    for name, (datei, an, bezug, breite, mehr, nummern, einst) in GIFS.items():
        if nur and name not in nur:
            continue
        fid = name.removesuffix("_haende")
        b = Bogen(fid)
        if b.anim(an)["bilder"] > 8:
            print(f"{name}: schon eingebaut, zum Umrechnen den alten Bogen auschecken")
            continue
        print(name)
        posen = [b.get(an, i) for i in range(b.anim(an)["bilder"])]
        pal = gu.farben_aus(posen + [b.get("idle", 0)], 3)
        pw, pt = 200, 60
        bilder = gu.umzeichnen(gu.gif(Path(ordner) / f"{datei}.gif"), posen[bezug], pal, pt=pt, pw=pw,
                               nummern=nummern, **einst)
        aus = []
        for n, c in bilder.items():
            c = NACHARBEIT.get(name, lambda c, n: c)(c, n)
            rand = (c.shape[1] - breite) // 2
            z = c[pt - mehr:, rand:rand + breite]
            weg = int((c[..., 3] > 0).sum() - (z[..., 3] > 0).sum())
            if weg:
                print(f"  Bild {n}: {weg} Pixel außerhalb der Zelle")
            aus.append(z)
        Image.fromarray(np.concatenate(aus, 1)).save(QUELLEN / f"gif25_{name}.png")


def _nur_groesste(c):
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
    if n > 1:
        c[lab != 1 + int(np.argmax(ndimage.sum(lab > 0, lab, range(1, n + 1))))] = 0
    return c


def _schieben(c, dx):
    return np.roll(c, dx, 1)


def _finger(c, haut, falsch, breite=17):
    """In den verwischten Händen liegen braune und gelbe Schatten zwischen den Fingern: Hautfarbe."""
    x1 = np.nonzero((c[..., 3] > 0).any(0))[0][-1]
    m = np.isin((c[..., :3].astype(int) * (65536, 256, 1)).sum(-1), [r * 65536 + g * 256 + b for r, g, b in falsch])
    m[:, :x1 - breite] = False
    m[int(c.shape[0] * .75):] = False   # Schuhe
    c[m & (c[..., 3] > 0), :3] = haut
    return c


def _schwan(c, n):
    """Im GIF rückt der Schwan nach links: den Bauch auf der Wasserlinie an seinem Platz halten."""
    x = np.nonzero((c[-3:, :, 3] > 0).any(0))[0]
    return _schieben(c, round(SCHWAN_BAUCH + c.shape[1] / 2 - (x[0] + x[-1]) / 2))


SCHWAN_BAUCH = -18   # Mitte der Wasserlinie im Stand, gemessen von der Zellmitte


def _lupe(c, n):
    """Das Glas der Lupe durchgehend violett mit dunklem Rand, auch wo es im GIF spiegelt oder durchsichtig ist."""
    rgb = c[..., :3].astype(int)
    da = c[..., 3] > 0
    haut = da & (rgb[..., 0] > 200) & (rgb[..., 2] < 200)
    violett = da & (rgb[..., 2] > rgb[..., 0] + 40) & (rgb[..., 2] > 200)
    y, x = np.nonzero(violett)
    nah = np.hypot(y - np.median(y), x - np.median(x)) < 12
    p = np.stack([x[nah], y[nah]], 1)
    ecken = [tuple(int(v) for v in p[i]) for i in ConvexHull(p).vertices]
    im = Image.new("L", (c.shape[1], c.shape[0]))
    ImageDraw.Draw(im).polygon(ecken, fill=1, outline=1)
    glas = np.asarray(im) > 0
    rand = ndimage.binary_dilation(glas) & ~glas & ~haut
    c[rand] = (*NACHT, 255)
    c[glas] = (170, 141, 248, 255)
    return c


def _seil(c, punkte, farbe):
    """Seil als Linienzug nachziehen (1 Pixel hell, darum Umriss)."""
    kern = np.zeros(c.shape[:2], bool)
    for (x0, y0), (x1, y1) in zip(punkte, punkte[1:]):
        k = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(k + 1):
            kern[round(y0 + (y1 - y0) * i / k), round(x0 + (x1 - x0) * i / k)] = True
    rand = ndimage.binary_dilation(kern) & ~kern & (c[..., 3] == 0)
    c[rand] = (*TINTE, 255)
    c[kern] = (*farbe, 255)
    return c


SEIL = (251, 236, 171)


def _wilma(c, n):
    """Schuhe an ihrem Platz halten, das Seil in einer Farbe, zu lange Würfe kürzen (Zelle 380 breit)."""
    x = np.nonzero((c[-9:-2, :, 3] > 0).any(0))[0]
    c = _schieben(c, 296 - x[0])
    da = c[..., 3] > 0
    # Seil = dünne Teile abseits des Körpers
    koerper = ndimage.binary_dilation(ndimage.binary_opening(da, np.ones((6, 6), bool)), iterations=3)
    duenn = da & ~koerper
    hell = c[..., :3].astype(int).sum(-1) > 200
    c[duenn & hell, :3] = SEIL
    luecke = ndimage.binary_closing(duenn, np.ones((3, 3), bool), iterations=2) & ~da
    c[luecke] = (*SEIL, 255)
    if n == 8:   # Lücken oben in der Schlinge
        _seil(c, [(305, 72), (315, 69), (328, 69), (343, 71)], SEIL)
    if n == 13:   # Reste des durchhängenden Seils
        lab, k = ndimage.label(da, structure=np.ones((3, 3), bool))
        for i in range(1, k + 1):
            if (lab == i).sum() < 60:
                c[lab == i] = 0
    if n == 15:   # Seil zur Schlinge und zur Hüfte ist im GIF verwischt
        _seil(c, [(381, 136), (402, 134), (425, 129)], SEIL)
        _seil(c, [(364, 151), (357, 162), (345, 172), (329, 174)], SEIL)
    if 16 <= n <= 21:
        rechts = np.nonzero((c[..., 3] > 0).any(0))[0][-1]
        c = _seil_kuerzen(c, rechts - 485)
    return c


def _seil_kuerzen(c, k):
    """k Spalten des gestreckten Seils gleich hinter der Hand herausnehmen, den Rest auf gleicher Höhe ansetzen."""
    x = 392
    mitte = [np.nonzero(c[110:160, s, 3])[0].mean() for s in (x, x + k)]
    rest = np.roll(c[:, x + k:], round(mitte[0] - mitte[1]), 0)
    n = c.copy()
    n[:, x:] = 0
    n[:, x:x + rest.shape[1]] = rest
    return n


def _krumen(c, n):
    return sc.krumen_weg(c, 60)


NACHARBEIT = {"steinmetz": _krumen, "schwan": _schwan, "troedel_experte": _lupe, "wonder_wilma": _wilma,
              "sitcom_vater": lambda c, n: _nur_groesste(c),
              "zappmann": lambda c, n: _finger(c, (230, 176, 146), [(118, 62, 38), (160, 119, 53), (208, 162, 75)] if n < 10 else []),
              "zeldina": lambda c, n: _finger(_nur_groesste(c) if n < 15 else c, (232, 183, 150),
                                              [(115, 62, 57), (62, 39, 49), (194, 133, 105)] if n < 11 else [])}


def gif_streifen(name, breite):
    s = np.asarray(Image.open(QUELLEN / f"gif25_{name}.png").convert("RGBA"))
    nummern = list(GIFS[name][5])
    return {n: s[:, i * breite:(i + 1) * breite].copy() for i, n in enumerate(nummern)}


def einbauen(name, posen, plan, ms, schritt=None, extra=None):
    """Animation neu setzen. posen: gezeichnete Bilder, die bleiben (alte Nummer -> Name). plan: Folge aus diesen Namen
    und GIF-Bildnummern. Zweiter Lauf: die behaltenen Posen stehen dann vorn und werden wiederverwendet."""
    fid = name.removesuffix("_haende")
    _, an, _, breite, mehr, _, _ = GIFS[name]
    b = Bogen(fid)
    a = b.anim(an)
    neu = a["bilder"] > 8
    quer = [b.get(an, i if neu else alt) for i, alt in enumerate(posen)]
    if not neu:
        H = b.H + mehr
        if b.W < breite:
            breiter(b, breite)
        _hoeher(b, H - b.H)
        quer = [b.get(an, alt) for alt in posen]
    bild = dict(zip(posen.values(), quer))
    bild.update(gif_streifen(name, breite))
    bild.update(extra(bild) if extra else {})
    liste = list(posen.values())
    for p in plan:
        if p not in liste:
            liste.append(p)
    for i in range(a["bilder"]):
        b.put(an, i, np.zeros((b.H, b.W, 4), np.uint8))
    a["bilder"] = 0
    # Zellen gleich groß: GIF-Streifen sind so hoch wie der neue Bogen, ein später höherer Bogen bekommt oben Luft
    sc.anhaengen(b, an, [in_zelle(bild[p][-b.H:], b.H, 0) for p in liste])
    a["ms"] = ms
    a["folge"] = [liste.index(p) for p in plan]
    if schritt:
        a["schritt_px"] = schritt
    b.speichern()
    print(f"{fid} {an}: {len(liste)} Bilder, {len(plan)} Schritte à {ms} ms, Zelle {b.W}×{b.H}")


def huhn_schneiden(c):
    """Die Hühnerdose aus der gezeichneten Wurfpose (Pose 1) lösen: (Figur ohne Dose, Dose)."""
    y0 = c.shape[0] - 213
    rgb = c[..., :3].astype(int)
    haut = (np.abs(rgb - (234, 184, 159)).sum(-1) < 60) | (np.abs(rgb - (220, 177, 156)).sum(-1) < 40)
    m = np.zeros(c.shape[:2], bool)
    m[y0 + 16:y0 + 56, 112:148] = True
    m &= (c[..., 3] > 0) & ~haut
    lab, _ = ndimage.label(m)
    m = lab == np.bincount(lab[m]).argmax()
    m = ndimage.binary_closing(np.pad(m, 3), iterations=2)[3:-3, 3:-3] & (c[..., 3] > 0)
    ohne, dose = c.copy(), np.zeros_like(c)
    dose[m] = c[m]
    ohne[m] = 0
    return ohne, dose


def _dose_im_arm(c, stand, dy):
    """Im GIF ist die Dose schon weich: die gezeichnete aus dem Stand einsetzen, dy Zeilen tiefer."""
    y0 = c.shape[0] - 213
    c = c.copy()
    m = np.zeros(c.shape[:2], bool)
    m[y0 + 57:y0 + 94, 75:114] = True
    m[y0 + 57:y0 + 62, 75:96] = False
    m &= stand[..., 3] > 0
    leer = np.zeros(m.shape, bool)
    leer[dy:] = stand[:-dy, :, 3] == 0
    r = np.zeros(m.shape, bool)
    r[y0 + 60 + dy:y0 + 84 + dy, 86:116] = True
    c[r & leer] = 0
    c[y0 + 57 + dy:y0 + 94 + dy, 96:116] = 0
    y, x = np.nonzero(m)
    c[y + dy, x] = stand[y, x]
    return c


def nr_96():
    def extra(bild):
        pal = gu.farben_aus([bild["stand"], bild["wurf"], bild["ende"]], 3)
        ohne, dose = huhn_schneiden(bild["wurf"])
        ys, xs = np.nonzero(dose[..., 3])
        Image.fromarray(dose[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).save(
            R / "game/grafik/props/w4_huehnerdose.png")
        H, W = bild["wurf"].shape[:2]
        print(f"  Dose: Mitte {(xs.min() + xs.max() + 1) / 2 - W / 2:+.1f}, {(ys.min() + ys.max() + 1) / 2 - H:+.1f} "
              "vom Fußpunkt")
        pl = {}
        for teil, i in (("wurf", 7), ("hoch", 1)):
            c = streifen(f"sitcom_vater_arme_hoch_{teil}")[i]
            pl[teil] = in_zelle(umriss_dunkel(sc.krumen_weg(auf_palette(c, pal.astype(int)), 12))[-H:, 26:-26], H, 0)
        return {3: _dose_im_arm(bild[3], bild["stand"], 5), 4: _dose_im_arm(bild[4], bild["stand"], 6),
                "streckt": pl["wurf"], "leer": pl["hoch"], "ohne": ohne}
    einbauen("sitcom_vater", {0: "stand", 1: "wurf", 3: "ende"},
             ["stand", 3, 4, 4, "streckt", "wurf", "leer", 9, 9, 10, 10, 11, 12] + ["ende"] * 9, 80, extra=extra)


def alle_gifs():
    einbauen("schwan", {0: "stand"}, ["stand", *range(1, 14), 14, 14, *range(15, 28), "stand"], 80)
    nr_96()
    einbauen("sobek_land", {}, list(range(8, 26)), 60, schritt=50)
    einbauen("steinmetz", {0: "stand"}, ["stand", "stand", 2, 4, 6, 7, 9, 11, 12, 12, 13, 15, 16, 17, 18, 19, 21, 22, 23],
             80)
    einbauen("troedel_experte", {0: "stand"},
             ["stand", *range(1, 9), 10, 11, *([12, 12, 13, 13, 14, 14, 15, 15, 16, 16]), *range(17, 28), "stand"], 100)
    einbauen("wonder_wilma", {0: "stand"},
             ["stand", 0, 2, 3, 4, 5, 6, *range(8, 13), 8, 9, 10, 11, 12, *range(13, 22), 24, 25, 28, "stand"], 80)
    einbauen("zappmann", {1: "erschrickt", 3: "sitzt"},
             ["erschrickt", *range(2, 13), 14, 18, 19, 20, 21, 22, 22, 23, 24, 25, 26, 11, 10, 9, 8, 7, 6, 5, 4, 3,
              "sitzt", "sitzt"], 70)
    einbauen("zappmann_haende", {1: "sitzt", 2: "ende"},
             ["sitzt", 1, 2, 3, 4, 5, *range(11, 20)] + ["ende"] * 10, 90)
    einbauen("zeldina", {0: "stand"}, ["stand", *range(1, 11), *range(15, 22), *[22] * 11], 70)


if __name__ == "__main__":
    if "--gifs" in sys.argv:
        k = sys.argv.index("--gifs") + 1
        gifs_umrechnen(sys.argv[k], sys.argv[k + 1:])
    else:
        nr_95()
        alle_gifs()
