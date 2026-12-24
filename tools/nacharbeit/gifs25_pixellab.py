"""Paket P25 (22.12.2026): GIF-Liste Nr. 94–103 mit PixelLab.

Nr. 95 Sitcom-Vater aufspringen: Gemini lehnt das GIF ab, darum Weg C (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) zwischen den gezeichneten Posen Stand, Hocke und Luft. Die alten Luftbilder
3 und 4 (dieselbe Pose, nur tiefer) und das Landebild mit abgeschnittenen Pantoffeln fallen weg. Damit er wirklich
abhebt, wird der Bogen oben um 14 Zeilen höher (der Fußpunkt bleibt unten) und die Luftbilder werden angehoben.

Nr. 94 und 96–103: Sebastians GIFs aus dem Gemini-Chat. Gemini hat sie aus den Spiel-Sprites gemacht, deshalb müssen
sie nicht neu gezeichnet werden: gif_umzeichnen.py rechnet sie auf die Zelle, die Farben und die Linien des Sprites
um. PixelLab füllt nur bei Nr. 96 die verwischten Bilder (2 Generierungen, Nachbesserung 3). Die Dose fliegt dort als eigenes Bild
(props/w4_huehnerdose.png, welt_4.gd), weil sie aus Keramik ist und nicht flattert.

Nachbesserung 23.12.2026 (Fable-Review R6-PR-309, 310, 312): beim Vater statt der GIF-Bilder mit überlangen Armen zwei
neue Zwischenbilder (pl25_sitcom_vater_arme_hoch_neu.png), bei Zappmann, Zeldina und Wilma Bildpunkte, Hände, Seil und
Seilrolle in nachbessern_*.

Nachbesserung 24.12.2026 (Animationsprüfung): der Vater hat in allen Bildern Pupillen, holt zum Wurf mit den Bildern aus
aufspringen aus, bekommt ein Zwischenbild (_hebt), und die Dose liegt beim Wurf auf den Händen. Dazu Jacke und Hemd
des Trödel-Experten, Zappmanns Brille und Zeldinas Stabspitze.

Quellen in quellen/stufe_c: pl25_<fid>_<anim>_<teil>.png (PixelLab, Streifen aus 9 Bildern: Anfangspose, dann Bild 1
bis 8; _wurfpose ist die gezeichnete Wurfpose allein) und gif25_<fid>.png (umgerechnete GIF-Bilder,
so breit wie die neue Zelle).
Das Skript liest den Arbeitsstand und ist wiederholbar, auch nach einem Merge anderer Änderungen an der Figur.
Aufruf: python3 tools/nacharbeit/gifs25_pixellab.py [--gifs <Ordner> [Figur …]]   (--gifs rechnet die gif25-Streifen neu)
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from collections import Counter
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


def pupille(c):
    """Dem vorderen Auge des Vaters (größte helle Insel im Gesicht) eine Pupille am rechten Rand geben."""
    c = c.copy()
    oben = np.nonzero((c[..., 3] > 0).any(1))[0][0]
    hell = (c[..., 3] > 0) & (c[..., :3].min(-1) > 185)
    kasten = np.zeros(hell.shape, bool)
    kasten[oben + 14:oben + 30, 70:93] = True
    lab, _ = ndimage.label(hell & kasten)
    k = np.bincount(lab[lab > 0]).argmax()
    ys, xs = np.nonzero(lab == k)
    y, x = (ys.min() + ys.max()) // 2, xs.max()
    c[ys.min() + 1:ys.max(), xs.min() + 1:x + 1] = c[ys[0], xs[0]]   # alte Einzelpunkte im Auge weg
    c[y:y + 2, x - 1:x + 1] = (9, 3, 5, 255)
    return c


def vater_bilder(H, gehoben=True):
    """Die Bilder von aufspringen; ohne Anheben auch die Ausholbewegung von arme_hoch (nr_96)."""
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
        if len(bilder) > 7:   # davor haben die Augen schon Pupillen
            c = pupille(c)
        bilder.append(in_zelle(c, H, heben if gehoben else 0))
    return bilder


def nr_95():
    b = Bogen("sitcom_vater")
    _hoeher(b, 213 - b.H)
    bilder = vater_bilder(b.H)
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

# ------------------------------------------------------------------------------- Nachbesserung nach dem Fable-Review

HAUT_ZAPP = (230, 176, 146)


def _farbig(c):
    """Gold- und Brauntöne der Jacke (nicht Haut, nicht Linien, nicht Haar)."""
    r, g, b = (c[..., i].astype(int) for i in range(3))
    return (c[..., 3] > 0) & (r > 90) & (r - b > 55) & ~((np.abs(c[..., :3].astype(int) - HAUT_ZAPP)).sum(-1) < 25)


def _haut(c, kaesten):
    """In diesen Kästen (x0, y0, x1, y1) liegen nur Hände oder Ohren: Jackenfarben werden Haut, Linien bleiben."""
    m = np.zeros(c.shape[:2], bool)
    for x0, y0, x1, y1 in kaesten:
        m[y0:y1, x0:x1] = True
    c[m & _farbig(c), :3] = HAUT_ZAPP


def _vordere_hand(c):
    """Die ausgestreckte Hand (rechts vom schwarzen Bündchen) ganz in Hautfarbe."""
    m = np.zeros(c.shape[:2], bool)
    m[86:152] = True
    m &= (c[..., 3] > 0) & (c[..., :3].astype(int).sum(-1) > 160)
    x1 = np.nonzero(m[90:150].any(0))[0][-1]
    m[:, :x1 - 24] = False
    lab, _ = ndimage.label(m)
    aermel = set(np.unique(lab[:, x1 - 24:x1 - 17])) - {0}
    c[m & ~np.isin(lab, list(aermel)) & _farbig(c), :3] = HAUT_ZAPP


def _helle_krumen(c, x1):
    """Weiße Bildpunkte am Halfter und die Kreuze im Brillenglas auf die Farbe der Umgebung setzen."""
    rgb = c[..., :3].astype(int)
    weiss = (c[..., 3] > 0) & (rgb.min(-1) > 150)
    weiss[:108] = False
    weiss[158:] = False
    weiss[:, x1:] = False
    gut = _farbig(c)
    _, (iy, ix) = ndimage.distance_transform_edt(~gut, return_indices=True)
    c[weiss] = c[iy[weiss], ix[weiss]]
    dunkel = (c[..., 3] > 0) & (rgb.sum(-1) < 160)
    dunkel[80:] = False
    lab, n = ndimage.label(dunkel, structure=np.ones((3, 3), bool))
    for i in range(1, n + 1):
        f = lab == i
        ring = ndimage.binary_dilation(f, np.ones((3, 3), bool)) & ~f
        if f.sum() <= 6 and gut[ring].all():
            c[f] = c[iy[f], ix[f]]


def nachbessern_troedel(bild):
    """Wie im Stand und beim Reden: kein weißes Hemd, gemusterte Jacke. Das Ende ist so hoch wie der Stand."""
    aus = {}
    stand = bild["stand"]
    jacke = np.array([(115, 83, 68), (121, 89, 73)])
    muster = stand[88:100, 78:92, :3]
    muster = np.where((muster == jacke[1]).all(-1)[..., None], jacke[1], jacke[0]).astype(np.uint8)
    for n in range(1, 28):
        if n not in bild:
            continue
        c = bild[n].copy()
        ys, xs = np.nonzero(c[..., 3])
        oben, kopf = ys.min(), xs[ys < ys.min() + 6].mean()
        lab, zahl = ndimage.label((c[..., 3] > 0) & (c[..., :3].min(-1) > 225), np.ones((3, 3), bool))
        for k in range(1, zahl + 1):
            y, x = np.nonzero(lab == k)
            if not (x.min() >= int(kopf) and y.min() < oben + 22):   # das Auge bleibt weiß
                c[lab == k, :3] = (240, 190, 166)
        y, x = np.nonzero((c[..., 3] > 0) & (c[..., :3][:, :, None] == jacke).all(-1).any(-1))
        c[y, x, :3] = muster[(y - oben) % muster.shape[0], (x - int(kopf)) % muster.shape[1]]
        zuviel = np.nonzero((stand[..., 3] > 0).any(1))[0][0] - oben
        if zuviel > 0:
            c[zuviel:140] = c[:140 - zuviel].copy()
            c[:zuviel] = 0
        aus[n] = c
    return aus


def _augen_hinter_brille(c):
    """Die Augen über dem Brillenrand (gezeichnete Pose "erschrickt") weg, wie in allen anderen Bildern."""
    c = c.copy()
    y0 = c.shape[0] - 211
    c[y0 + 62:y0 + 65, 34:46, :3] = HAUT_ZAPP
    return c


def nachbessern_halb(bild):
    aus = {"erschrickt": _augen_hinter_brille(bild["erschrickt"])}
    for n in range(2, 27):
        c = bild[n].copy()
        _vordere_hand(c)
        _helle_krumen(c, 95)
        aus[n] = c
    return aus


# GIF-Bild: Kästen mit Händen und Ohren
HAENDE_102 = {
    11: [(85, 116, 103, 128), (111, 127, 125, 143)],
    12: [(92, 113, 112, 125), (116, 122, 134, 138)],
    13: [(101, 106, 123, 119), (123, 113, 143, 126), (89, 68, 95, 78)],
    14: [(105, 101, 128, 118), (127, 104, 144, 121), (97, 72, 101, 78)],
    15: [(107, 100, 128, 115), (126, 100, 142, 117), (99, 75, 104, 82)],
    16: [(121, 94, 130, 114), (107, 101, 130, 114), (128, 94, 138, 113), (104, 78, 108, 86)],
    17: [(108, 97, 136, 112), (131, 93, 136, 98), (105, 79, 111, 88)],
    18: [(108, 95, 135, 111), (107, 81, 113, 91)],
}


def nachbessern_haende(bild):
    aus = {}
    for n, kaesten in HAENDE_102.items():
        if n in bild:
            c = bild[n].copy()
            _haut(c, kaesten)
            aus[n] = c
    return aus


def nachbessern_zeldina(bild):
    """GIF-Bild 1 (Handrest an der Hüfte) fällt weg, in Bild 2 bekommt die Kiste ihre Seite und ihren Schwertgriff."""
    c, stand = bild[2].copy(), bild["stand"]
    for y0, y1, x0, x1 in ((95, 133, 112, 121), (95, 107, 112, 132)):
        c[y0:y1, x0:x1] = stand[-c.shape[0]:][y0:y1, x0:x1]
    stab = in_zelle(bild[15], bild[15].shape[0] + 4, 0)   # die Stabspitze war am Zellrand abgeschnitten
    for y, x0 in ((3, 146), (2, 145), (1, 145)):
        stab[y, x0:x0 + 2] = stab[4, 146]
    return {2: c, 15: stab}


def _duenn(m):
    """Linien auf einen Bildpunkt ausdünnen (Zhang-Suen)."""
    m = np.pad(m, 1).astype(np.uint8)
    while True:
        weg = 0
        for schritt in (0, 1):
            p = [np.roll(m, v, (0, 1)) for v in ((1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1))]
            nb = sum(p)
            wechsel = sum((p[i] == 0) & (p[(i + 1) % 8] == 1) for i in range(8))
            a, b = ((p[0] * p[2] * p[4], p[2] * p[4] * p[6]) if schritt == 0
                    else (p[0] * p[2] * p[6], p[0] * p[4] * p[6]))
            f = (m == 1) & (nb >= 2) & (nb <= 6) & (wechsel == 1) & (a == 0) & (b == 0)
            m[f] = 0
            weg += int(f.sum())
        if not weg:
            return m[1:-1, 1:-1] > 0


# Oberer Rand der Faust mit der Rolle (Mitte x, y) je GIF-Bild, von der Zelle aus gemessen
FAUST = {0: (167, 96), 2: (167, 96), 3: (167, 97), 4: (168, 98), 5: (168, 100), 6: (165, 101), 8: (165, 102),
         9: (166, 102), 10: (166, 102), 11: (167, 100), 12: (169, 98), 13: (170, 93), 14: (172, 91), 15: (172, 91),
         16: (172, 91), 17: (172, 91), 18: (173, 91), 19: (172, 91), 20: (172, 91), 21: (172, 91), 24: (169, 93),
         25: (168, 94), 28: (168, 96)}


def _ellipse(form, mx, my, rx, ry):
    m = np.zeros(form, bool)
    for t in np.linspace(0, 2 * np.pi, 400):
        m[round(my + ry * np.sin(t)), round(mx + rx * np.cos(t))] = True
    return _duenn(m)


# Stellen, an denen das Seil im GIF unterbrochen oder verwischt ist (GIF-Bild: Linienzüge)
SEIL_LUECKEN = {
    6: [[(249, 113), (254, 119)], [(217, 121), (212, 120)]],
    8: [[(187, 32), (189, 23)]],
    10: [[(209, 62), (210, 80), (208, 93)]],
    11: [[(188, 36), (197, 37)], [(172, 45), (184, 43), (196, 39)], [(210, 62), (211, 80), (208, 93)]],
    12: [[(217, 44), (221, 54), (220, 66), (214, 82), (210, 92)]],
    13: [[(181, 45), (190, 47), (205, 47), (222, 46)]],
    15: [[(223, 114), (214, 113)]],
}


def nachbessern_wilma(bild):
    """Seil: überall ein heller Strich mit dunklem Rand, ohne Lücken. Rolle an der Hüfte: in den Farben des Stands
    und dünner, solange das Seil draußen ist (drei Schlingen im Stand, erst zwei, beim Schwingen und Werfen eine)."""
    aus = {}
    for n in FAUST:
        c = bild[n].copy()
        da = c[..., 3] > 0
        fx, fy = FAUST[n]
        rolle = np.zeros(da.shape, bool)
        rolle[fy + 7:fy + 40, fx - 12:fx + 13] = True
        # Seil abseits des Körpers
        koerper = ndimage.binary_dilation(ndimage.binary_opening(da, np.ones((6, 6), bool)), iterations=2)
        seil = da & ~koerper & ~rolle
        lab, k = ndimage.label(seil, structure=np.ones((3, 3), bool))
        for i in range(1, k + 1):
            f = lab == i
            if f.sum() < 12 or not (c[f][:, :3].astype(int) == SEIL).all(1).any():
                seil[f] = False
        voll = ndimage.binary_closing(np.pad(seil, 4), np.ones((3, 3), bool), iterations=2)[4:-4, 4:-4] & ~koerper
        kern = _duenn(voll & (seil | ~da))
        c[seil] = 0
        # helles Seil vor Haar und Gesicht
        rgb = c[..., :3].astype(int)
        blass = (c[..., 3] > 0) & (rgb.min(-1) > 165) & ~rolle
        blass[110:] = False
        lab, k = ndimage.label(blass, structure=np.ones((3, 3), bool))
        for i in range(1, k + 1 if n >= 8 else 0):   # vorher ist nur das Auge so hell
            if (lab == i).sum() >= 6:
                c[lab == i, :3] = SEIL
        rand = ndimage.binary_dilation(kern) & ~kern & (c[..., 3] == 0)
        c[rand] = (*TINTE, 255)
        c[kern] = (*SEIL, 255)
        _rolle(c, n, fx, fy)
        for zug in SEIL_LUECKEN.get(n, []):
            _seil(c, zug, SEIL)
        if n == 5:   # Schatten des Seils auf dem Oberschenkel
            bein = c[140:172, 184:206]
            farben, zahl = np.unique(bein[bein[..., 3] > 0][:, :3], axis=0, return_counts=True)
            f = (bein[..., 3] > 0) & (np.abs(bein[..., :3].astype(int) - farben[zahl.argmax()]).sum(-1) < 160)
            bein[f, :3] = farben[zahl.argmax()]
        aus[n] = sc.krumen_weg(c, 6)
    return aus


def _rolle(c, n, fx, fy):
    rgb = c[..., :3].astype(int)
    y, x = np.mgrid[:c.shape[0], :c.shape[1]]
    arm = np.abs(rgb - (191, 111, 98)).sum(-1) < 40
    arm = ndimage.binary_dilation(ndimage.binary_opening(arm, np.ones((3, 3), bool)), np.ones((3, 3), bool))
    alt = (np.abs(x - fx) <= 14) & (y >= fy + 8) & (y <= fy + 40) & ~arm
    alt[:fy + 11] &= np.abs(x[:fy + 11] - fx) > 4
    c[alt] = 0
    schlingen = [(0, 21, 8, 13)]
    if n in (0, 2, 3, 4, 28):
        schlingen.append((2, 20, 5, 11))
    kern = np.zeros(c.shape[:2], bool)
    for dx, dy, rx, ry in schlingen:
        kern |= _ellipse(kern.shape, fx + dx, fy + dy, rx, ry)
    kern[:fy + 9] = False
    if n in (0, 2, 3, 4, 28):   # das lose Seil hängt an der Rolle
        ende = (c[..., 3] > 0) & (rgb == SEIL).all(-1) & (np.abs(x - fx) < 22) & (y > fy + 34)
        ey, ex = min(zip(*np.nonzero(ende)))
        kx = fx + (3 if ex > fx else -3)
        for t in np.linspace(0, 1, 60):
            kern[round(fy + 32 + (ey - fy - 32) * t), round(kx + (ex - kx) * t ** .5)] = True
        kern = _duenn(kern)
    rand = ndimage.binary_dilation(kern) & ~kern & ((c[..., 3] == 0) | alt)
    c[rand] = (*TINTE, 255)
    c[kern] = (*SEIL, 255)


def gif_streifen(name, breite):
    s = np.asarray(Image.open(QUELLEN / f"gif25_{name}.png").convert("RGBA"))
    nummern = list(GIFS[name][5])
    return {n: s[:, i * breite:(i + 1) * breite].copy() for i, n in enumerate(nummern)}


def einbauen(name, posen, plan, ms, schritt=None, extra=None, hoehe=0):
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
    if hoehe > b.H:
        _hoeher(b, hoehe - b.H)
        quer = [in_zelle(q, b.H, 0) for q in quer]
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


def _ohne_dose(c):
    """Rest der Dose über der hinteren Hand (dünner Strich) weg."""
    y = c.shape[0] - 231
    c[y + 70:y + 76, 127:] = 0
    c[y + 70:y + 74, 124:] = 0
    return c


def _streckt(c, dose, ohne):
    """Arme zehn Bildpunkte kürzer; statt der verformten Dose und der hinteren Hand die gezeichneten einsetzen."""
    c = c.copy()
    rgb = c[..., :3].astype(int)
    haut = (c[..., 3] > 0) & (np.abs(rgb - (234, 184, 159)).sum(-1) < 90)
    nah = haut | (ndimage.binary_dilation(haut, np.ones((3, 3), bool)) & (rgb.sum(-1) < 200))
    m = np.zeros(haut.shape, bool)
    m[40:75, 129:] = True
    m[40:84, 147:] = True
    haende = np.zeros(haut.shape, bool)
    haende[62:90, 144:] = True
    c[m & ~(nah & haende)] = 0
    c[62:88, 161:] = 0
    k = 10
    n = c.copy()
    n[:110, 132:-k] = c[:110, 132 + k:]
    n[:110, -k:] = 0
    y0, x0 = 80 - dose.shape[0], 158 - k - dose.shape[1] // 2
    unter = np.zeros_like(n)
    unter[y0:y0 + dose.shape[0], x0:x0 + dose.shape[1]] = dose
    frei = n[..., 3] == 0
    n[frei] = unter[frei]
    hand = np.zeros_like(n)   # hintere Hand aus dem Wurfbild
    o = ohne[-229:, 119:138]
    hand[-229:, 150:169] = o
    hand = np.roll(hand, -5, 0)
    oy = n.shape[0] - 229 - 5
    maske = np.zeros(frei.shape, bool)
    maske[oy + 72:oy + 86] = True
    rgb = hand[..., :3].astype(int)
    haut = (hand[..., 3] > 0) & (np.abs(rgb - (234, 184, 159)).sum(-1) < 60) & maske
    haut_rand = ndimage.binary_dilation(haut, np.ones((3, 3), bool)) & (hand[..., 3] > 0) & (rgb.sum(-1) < 200)
    m = haut | haut_rand
    n[m] = hand[m]
    return n


ARM = [(56, 79), (62, 74), (81, 73), (108, 70), (108, 62), (147, 58), (147, 84), (126, 92), (110, 102), (102, 101),
       (101, 96), (75, 107), (57, 101)]   # Ärmel und Hände im Bild "streckt", Zelle 148×231


def _hebt(leer, ohne, dose):
    """Zwischenbild vor "streckt": derselbe Körper, Ärmel kürzer und spaltenweise gesenkt, Hände und Dose starr."""
    kurz, tief, schulter, hand = 8, 16, 70, 104
    m = Image.new("L", (leer.shape[1], leer.shape[0]))
    ImageDraw.Draw(m).polygon(ARM, fill=255)
    m = (np.asarray(m) > 0) & (leer[..., 3] > 0)
    arm, rumpf = np.zeros_like(leer), leer.copy()
    arm[m] = leer[m]
    weste = np.array(Counter(map(tuple, leer[108:116, 60:95].reshape(-1, 4).tolist())).most_common(1)[0][0], np.uint8)
    rumpf[m] = 0
    m[:, 101:] = False
    m[:75, 90:] = False
    rumpf[m] = weste
    m[62:75, 90:104] = True
    m[:62] = m[84:] = False   # Kinn und Kragen aus dem Wurfbild
    m[:, :72] = m[75:, 97:] = False
    rumpf[m] = np.roll(ohne, 7, 1)[m]   # im Wurfbild steht der Kopf sieben Spalten weiter links
    arm[:, 86:-kurz] = arm[:, 86 + kurz:].copy()
    arm[:, -kurz:] = 0
    for x in range(schulter, arm.shape[1]):
        arm[:, x] = np.roll(arm[:, x], round(tief * min(1, (x - schulter) / (hand - schulter))), 0)
    y, x = 80 + tief - dose.shape[0], 122 - kurz - dose.shape[1] // 2
    keks = np.zeros_like(leer)
    keks[y:y + dose.shape[0], x:x + dose.shape[1]] = dose
    for bild in (keks, arm):
        rumpf[bild[..., 3] > 0] = bild[bild[..., 3] > 0]
    lab, _ = ndimage.label((rumpf[..., 3] > 0) & (rumpf[..., :3].min(-1) > 170))
    klein = (np.bincount(lab.ravel()) <= 4)[lab] & (lab > 0)
    klein[:75] = klein[:, :98] = False
    rumpf[klein, :3] = NACHT   # die Dose blitzt zwischen den Fingern durch
    return umriss_dunkel(rumpf)


DOSE_RUECKEN = (6, -7)   # Zeilen tiefer, Spalten nach rechts: im Wurfbild liegt die Dose auf den Händen auf


def nr_96():
    def extra(bild):
        # die gezeichnete Wurfpose aus der Quelle, im Bogen liegt die Dose schon auf den Händen
        wurf = np.asarray(Image.open(QUELLEN / "pl25_sitcom_vater_arme_hoch_wurfpose.png").convert("RGBA"))
        bild["wurf"] = in_zelle(wurf, bild["stand"].shape[0], 0)
        pal = gu.farben_aus([bild["stand"], bild["wurf"], bild["ende"]], 3)
        ohne, dose = huhn_schneiden(bild["wurf"])
        ys, xs = np.nonzero(dose[..., 3])
        Image.fromarray(dose[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).save(
            R / "game/grafik/props/w4_huehnerdose.png")
        H, W = bild["wurf"].shape[:2]
        dy, dx = DOSE_RUECKEN
        print(f"  Dose: Mitte {(xs.min() + xs.max() + 1) / 2 - W / 2 + dx:+.1f}, "
              f"{(ys.min() + ys.max() + 1) / 2 - H + dy:+.1f} "
              "vom Fußpunkt")
        neu = np.asarray(Image.open(QUELLEN / "pl25_sitcom_vater_arme_hoch_neu.png").convert("RGBA"))
        zw = {}
        for i, name in enumerate(("oeffnet", "reisst")):
            z = umriss_dunkel(sc.krumen_weg(auf_palette(neu[:, i * 200:(i + 1) * 200], pal.astype(int)), 12))
            zw[name] = in_zelle(z[1:, 26:-26], H, 0)
        ohne = _ohne_dose(ohne)
        keks = dose[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        gestreckt = []
        for d in (keks, np.zeros_like(keks)):
            z = _streckt(streifen("sitcom_vater_arme_hoch_wurf")[7], d, ohne)
            z = umriss_dunkel(sc.krumen_weg(auf_palette(z, pal.astype(int)), 12))
            gestreckt.append(in_zelle(z[-H:, 26:-26], H, 0))
        wurf = np.roll(dose, DOSE_RUECKEN, (0, 1))
        wurf[ohne[..., 3] > 0] = ohne[ohne[..., 3] > 0]
        duckt = vater_bilder(H, gehoben=False)
        neu = {"streckt": gestreckt[0], "hebt": _hebt(gestreckt[1], ohne, keks), "wurf": wurf, "ohne": ohne, **zw}
        return {"duckt_1": duckt[2], "duckt_2": duckt[4], "kommt": duckt[9], **{n: pupille(z) for n, z in neu.items()}}
    # Die Dose fliegt ab "ohne" als eigenes Bild weiter (welt_4.gd _dose_fliegt, DOSE_LOS)
    einbauen("sitcom_vater", {0: "stand", 1: "wurf", 3: "ende"},
             ["stand", "duckt_1", "duckt_2", "kommt", "hebt", "streckt", "wurf", "ohne", "oeffnet", "reisst"]
             + ["ende"] * 13, 80, extra=extra)


def alle_gifs():
    einbauen("schwan", {0: "stand"}, ["stand", *range(1, 14), 14, 14, *range(15, 28), "stand"], 80)
    nr_96()
    einbauen("sobek_land", {}, list(range(8, 26)), 60, schritt=50)
    einbauen("steinmetz", {0: "stand"}, ["stand", "stand", 2, 4, 6, 7, 9, 11, 12, 12, 13, 15, 16, 17, 18, 19, 21, 22, 23],
             80)
    einbauen("troedel_experte", {0: "stand"},
             ["stand", *range(1, 9), 10, 11, *([12, 12, 13, 13, 14, 14, 15, 15, 16, 16]), *range(17, 28), "stand"], 100,
             extra=nachbessern_troedel)
    einbauen("wonder_wilma", {0: "stand"},
             ["stand", 0, 2, 3, 4, 5, 6, *range(8, 13), 8, 9, 10, 11, 12, *range(13, 22), 24, 25, 28, "stand"], 80,
             extra=nachbessern_wilma)
    einbauen("zappmann", {1: "erschrickt", 3: "sitzt"},
             ["erschrickt", *range(2, 13), 14, 18, 19, 20, 21, 22, 22, 23, 24, 25, 26, 11, 10, 9, 8, 7, 6, 5, 4, 3,
              "sitzt", "sitzt"], 70, extra=nachbessern_halb)
    einbauen("zappmann_haende", {1: "sitzt", 2: "ende"},
             ["sitzt", 1, 2, 3, 4, 5, *range(11, 20)] + ["ende"] * 10, 90, extra=nachbessern_haende)
    einbauen("zeldina", {0: "stand"}, ["stand", "stand", *range(2, 11), *range(15, 22), *[22] * 11], 70,
             extra=nachbessern_zeldina, hoehe=225)


if __name__ == "__main__":
    if "--gifs" in sys.argv:
        k = sys.argv.index("--gifs") + 1
        gifs_umrechnen(sys.argv[k], sys.argv[k + 1:])
    else:
        nr_95()
        alle_gifs()
