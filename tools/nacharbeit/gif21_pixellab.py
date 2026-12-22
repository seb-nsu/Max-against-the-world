"""Paket P21 (22.12.2026): Animationen aus liste.md Nr. 54–63 mit PixelLab.

Nr. 54 Löwe sprung_krone (Weg C, ohne GIF, weil Gemini den Löwen ablehnt): Die sieben Posen sprangen hart, Absprung und
Landung waren kleiner als der Stand, im Absprung fehlte das Auge, in der Landung der Schwanz, und über dem Kopf
schwebten Reste der Krone. Jetzt:
- Absprung und Landung neu aus denselben Gemini-Bildern (B9), Kopf so groß wie im Stand, Krone weg, Schwanz ganz.
- Neue Pose „steht ohne Krone“ (Endpose ohne Krone) zwischen Landung und Griff zur Krone.
- Sechs Übergänge aus PixelLab (animate_image_pixminimax, Anfang und Ende festgehalten, seed 4711, je 1 Generierung).
Weggelassen sind Bilder, die fast der festgehaltenen Pose gleichen, und F1 (Krone am unteren Zellrand abgeschnitten).

Quellen: quellen/stufe_c/pl21_loewe_{absprung,gestreckt,landung,steht}.png (Posen) und pl21_loewe_sprung_krone_<Teil>.png
(Streifen aus 9 Bildern: Bild 0 = Ausgangspose, 1 bis 8 von PixelLab).

Nr. 55 bis 58 und 61, Max (Weg A: Gelenke aus Sebastians Gemini-GIFs, animate_with_skeleton_v3 auf das Spiel-Sprite,
seed 4711). Danach je Bild von Hand geprüft und nachbearbeitet: Farben des Stands, dunkle Außenkontur, fernes Bein und
ferner Arm dunkler, Kopf aus dem Stand.
- barfuss: Beine von PixelLab, Oberkörper aus dem Stand, beide Ärmel als eigenes Teil um die Schulter gependelt
  (PixelLab verschmolz den nahen Ärmel mit dem Rumpf).
- hexenschuss_gehen: Beine von PixelLab, Oberkörper mit der Hand im Kreuz starr aus dem alten Bild.
- aufheben, zeigen, schulterzucken: ganz von PixelLab. Der tiefste Griff liegt in der Mitte der Folge, weil spiel.gd
  das Ding bei der Hälfte der Geste verschwinden lässt.
Quellen: pl21_max_<anim>.png, fertig nachbearbeitete Streifen mit 256 px breiten Bildern (x = 61 der 378er-Zelle).
Der Käsemann bekommt dieselben Bilder mit Umhang und Maske (nur diese Zellen, das übrige Blatt bleibt).
Aufruf: python3 tools/nacharbeit/gif21_pixellab.py
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import stufe_c as sc  # noqa: E402  (Bogen, anhaengen, krumen_weg, quelle)
sys.path.insert(0, str(R / "tools" / "grafik_w4"))
import kaesemann as K  # noqa: E402  (umhang, umhang_gebeugt, maske, AUGE_FEST)

# Teil: benutzte Bilder des Streifens
STREIFEN = {
    "A": range(1, 8),   # liegt -> Absprung
    "B": range(4, 8),   # Absprung -> gestreckt, brüllt (1 bis 3 stehen noch)
    "D": range(1, 7),   # gestreckt -> Landung auf den Vorderpfoten
    "E": range(2, 8),   # Landung -> steht ohne Krone
    "F": range(2, 8),   # hebt die Krone auf den Kopf
    "G": range(1, 7),   # Pfote wieder runter
}
MS = 60
# Pose (Zahl) oder Streifenbild, dazu die Haltedauer in Schritten
ABLAUF = [
    (0, 2), ("A1", 1), ("A2", 1), ("A3", 2), ("A4", 1), ("A5", 1), ("A6", 1), ("A7", 1), (1, 2),
    ("B4", 1), ("B5", 1), ("B6", 2), ("B7", 2), (2, 3),
    ("D1", 1), ("D2", 1), ("D3", 1), ("D4", 1), ("D5", 1), ("D6", 1), (6, 2),
    ("E2", 1), ("E3", 1), ("E4", 1), ("E5", 1), ("E6", 1), ("E7", 1), (3, 3),
    ("F2", 1), ("F3", 2), ("F4", 1), ("F5", 1), ("F6", 1), ("F7", 1), (4, 4),
    ("G1", 1), ("G2", 1), ("G3", 1), ("G4", 1), ("G5", 1), ("G6", 1), (5, 6),
]

# Flughöhe in px nach oben: Die Übergänge sackten nach dem Absprung ab und stiegen dann wieder (zwei Hüpfer);
# so wird es ein einziger Bogen mit dem höchsten Punkt beim Brüllen.
HOEHE = {"B4": 15, "B5": 26, "B6": 28, "B7": 30, 2: 30, "D1": 26, "D2": 19, "D3": 11, "D4": 6, "D5": 1}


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


def loewe():
    b, an = Bogen("loewe"), "sprung_krone"
    a = b.anim(an)
    for i in range(7, a["bilder"]):   # wiederholbar: Zwischenbilder eines früheren Laufs weg
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = 7
    b.put(an, 1, sc.quelle("pl21_loewe_absprung"))
    b.put(an, 2, sc.schieben(sc.quelle("pl21_loewe_gestreckt"), 0, -HOEHE[2]))
    b.put(an, 6, sc.quelle("pl21_loewe_landung"))
    b.put(an, 3, sc.quelle("pl21_loewe_steht"))   # vorher Pose 2, nur 10 px tiefer
    px = np.concatenate([b.get(an, i).reshape(-1, 4) for i in range(7)])
    pal = np.unique(px[px[:, 3] > 0][:, :3], axis=0).astype(int)
    neu, nummer = [], {}
    for teil, bilder in STREIFEN.items():
        s = sc.quelle(f"pl21_loewe_{an}_{teil}")
        for i in bilder:
            nummer[f"{teil}{i}"] = 7 + len(neu)
            c = sc.krumen_weg(auf_palette(s[:, i * b.W:(i + 1) * b.W], pal), 6)
            neu.append(sc.schieben(c, 0, -HOEHE.get(f"{teil}{i}", 0)))
    sc.anhaengen(b, an, neu)
    a["ms"] = MS
    a["folge"] = [nummer.get(p, p) for p, n in ABLAUF for _ in range(n)]
    b.speichern()
    print(f"loewe {an}: {len(neu)} Zwischenbilder, Folge {len(a['folge'])} Schritte à {MS} ms")


MAX_X, MAX_B = 61, 256   # Lage und Breite des PixelLab-Ausschnitts in der Zelle
MAX = {   # Animation: ms je Schritt, Folge (None = der Reihe nach, Schleife)
    "barfuss": (47, None),
    "aufheben": (110, [0, 1, 2, 3, 4, 4, 4, 5, 6, 7, 8, 9, 10]),
    "zeigen": (80, [0, 1, 2, 3, 5] + [4] * 11 + [3, 2, 1, 0]),
    "schulterzucken": (100, [0, 1, 2, 3, 4, 4, 4, 4, 4, 3, 2, 1, 0]),
    "hexenschuss_gehen": (78, None),
}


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
    if an == "aufheben" and i in K.GEBEUGT:
        K.umhang_gebeugt(k)
    else:
        K.umhang(k, 0)
    K.maske(k, c, K.AUGE_FEST.get((an, i)))
    return k


def max_():
    b, kaese = Bogen("max"), Bogen("max_kaesemann")
    for an, (ms, folge) in MAX.items():
        s = sc.quelle(f"pl21_max_{an}")
        neu = []
        for i in range(s.shape[1] // MAX_B):
            c = np.zeros((b.H, b.W, 4), b.im.dtype)
            c[:, MAX_X:MAX_X + MAX_B] = s[:, i * MAX_B:(i + 1) * MAX_B]
            neu.append(c)
        ersetzen(b, an, neu, ms, folge)
        ersetzen(kaese, an, [als_kaesemann(an, i, c) for i, c in enumerate(neu)], ms, folge)
    b.speichern()
    kaese.speichern()


if __name__ == "__main__":
    loewe()
    max_()
