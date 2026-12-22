"""Paket P25 (22.12.2026): GIF-Liste Nr. 94–103 mit PixelLab.

Nr. 95 Sitcom-Vater aufspringen: Gemini lehnt das GIF ab, darum Weg C (animate_image_pixminimax, Anfang und Ende
festgehalten, 1 Generierung je Wechsel) zwischen den gezeichneten Posen Stand, Hocke und Luft. Die alten Luftbilder
3 und 4 (dieselbe Pose, nur tiefer) und das Landebild mit abgeschnittenen Pantoffeln fallen weg. Damit er wirklich
abhebt, wird der Bogen oben um 14 Zeilen höher (der Fußpunkt bleibt unten) und die Luftbilder werden angehoben.

Rohbilder: quellen/stufe_c/pl25_<fid>_<anim>_<teil>.png (Streifen aus 9 Bildern: Anfangspose, dann Bild 1 bis 8).
Das Skript liest den Arbeitsstand und ist wiederholbar, auch nach einem Merge anderer Änderungen an der Figur.
Aufruf: python3 tools/nacharbeit/gifs25_pixellab.py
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
import stufe_c as sc  # noqa: E402  (Bogen, anhaengen, krumen_weg)
from stufe_c_finale import _hoeher  # noqa: E402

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


if __name__ == "__main__":
    nr_95()
