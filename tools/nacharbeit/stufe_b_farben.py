"""Stufe B der Animations-Vollprüfung (24.12.2026): Farbfunde ohne neue Bilder, Farben aus dem Stand.

Liste: /mnt/project-files/animationsfunde-2026-12-24/stufe-b/kosten-stufe-b.md (Zeilen „erst kostenlos“).
Ändert nur Pixelfarben in den Zellen der genannten Bewegungen, keine Lage; wiederholbar (Abbilden auf die
Standfarben ist idempotent).

    python3 tools/nacharbeit/stufe_b_farben.py [figur ...]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
G = np.array([0.3, 0.59, 0.11]) ** 0.5


class Blatt:
    def __init__(self, fig):
        self.fig = fig
        self.d = json.loads((R / f"game/daten/figuren/{fig}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.pfad = R / f"game/grafik/figuren/{fig}.png"
        self.im = np.array(Image.open(self.pfad).convert("RGBA"))
        self.sp = int(self.d.get("spalten", self.im.shape[1] // self.W))

    def zelle(self, an, i):
        k = self.d["animationen"][an]["von"] + i
        r, c = divmod(k, self.sp)
        return self.im[r * self.H:(r + 1) * self.H, c * self.W:(c + 1) * self.W]

    def bilder(self, an):
        return range(self.d["animationen"][an]["bilder"])

    def palette(self, von=("idle",), ohne=None):
        p = np.unique(np.concatenate([
            c[c[..., 3] > 128][:, :3] for an in von for c in (self.zelle(an, i) for i in self.bilder(an))
        ]), axis=0)
        if ohne is not None:
            p = p[~ohne(p.astype(int))]
        return p.astype(float)

    def speichern(self):
        Image.fromarray(self.im).save(self.pfad)


def abbilden(c, pal, maske=None, fremd=45.0):
    """Sichtbare Pixel (in der Maske) auf die nächste Palettenfarbe, wenn sie näher als „fremd“ liegt."""
    s = c[..., 3] > 0
    if maske is not None:
        s &= maske
    if not s.any():
        return
    px = c[s][:, :3].astype(float)
    d = np.sqrt((((px[:, None, :] - pal[None]) * G) ** 2).sum(-1))
    k = d.argmin(1)
    c[s, :3] = np.where((d.min(1) < fremd)[:, None], pal[k], px).astype(np.uint8)


def rosa(px):
    return (px[:, 0] > 180) & (px[:, 2] > 120) & (px[:, 1] < 150)


def mutti():
    """B: Blumen auf der Schürze violettgrau statt hellblau, Schneebesen und Umrisse schwärzer (herunterfahren, talk)."""
    b = Blatt("mutti")
    pal = b.palette()
    for an in ("herunterfahren", "talk"):
        for i in b.bilder(an):
            abbilden(b.zelle(an, i), pal)
    b.speichern()


def klon():
    """B: rosa Hautschatten an Kinn, Hals und Händen (Rest vom Magenta-Hintergrund) in werfen; die Pantoffeln
    (unterhalb Zeile 180) bleiben rosa."""
    b = Blatt("klon")
    pal = b.palette(ohne=rosa)
    oben = np.zeros((b.H, b.W), bool)
    oben[:180] = True
    for i in b.bilder("werfen"):
        c = b.zelle("werfen", i)
        px = c[..., :3].reshape(-1, 3).astype(int)
        m = rosa(px).reshape(b.H, b.W) & oben
        abbilden(c, pal, m, fremd=400)
    b.speichern()


def smaugi():
    """B: Teekanne wechselt in jedem Bild die Farbe, Flügelinnenseite springt (kram_hergeben)."""
    b = Blatt("smaugi")
    pal = b.palette()
    for i in b.bilder("kram_hergeben"):
        abbilden(b.zelle("kram_hergeben", i), pal)
    b.speichern()


def pixel():
    """B: orange Striche am Rücken neben dem Halsband und am Ohr (aufwachen, hinlegen). Die Farbe ist die
    Augenfarbe (254, 174, 52); als Auge gilt nur ein Fleck bis 2 Pixel, längere Läufe sind Striche und bekommen
    die häufigste Nachbarfarbe."""
    from scipy import ndimage
    b = Blatt("pixel")
    gelb = np.array([254, 174, 52])
    for an in ("aufwachen", "hinlegen"):
        for i in b.bilder(an):
            c = b.zelle(an, i)
            m = (c[..., 3] > 0) & np.all(c[..., :3] == gelb, -1)
            lab, n = ndimage.label(m)
            for k in range(1, n + 1):
                teil = lab == k
                if teil.sum() <= 2:
                    continue
                for y, x in np.argwhere(teil):
                    nb = c[max(0, y - 1):y + 2, max(0, x - 1):x + 2].reshape(-1, 4)
                    nb = [tuple(p[:3]) for p in nb if p[3] > 0 and not np.all(p[:3] == gelb)
                          and not (p[0] > 200 and p[1] < 40)]
                    if nb:
                        c[y, x, :3] = max(set(nb), key=nb.count)
    b.speichern()


FUNDE = {"mutti": mutti, "klon": klon, "smaugi": smaugi, "pixel": pixel}

if __name__ == "__main__":
    for f in sys.argv[1:] or list(FUNDE):
        FUNDE[f]()
        print("ok", f)
