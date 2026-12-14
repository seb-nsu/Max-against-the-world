"""Stufe C, Welt 4: Pixelkorrekturen und Bildfolgen der Welt-4-Figuren (offene Funde ab 14.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np

from stufe_c import bogen, farbe, krumen_weg  # noqa: F401
from stufe_c_welt3 import fest_aus, kasten, stand_palette, luecken_aus  # noqa: F401


def nr_1228():
    """empfangsdame kaugummi: Die Blase platzt und sitzt gleich wieder klein am Mund. Folge kauen (1), kleine Blase
    (0), große Blase (2), Blick auf die Hand (3); das zweite 0 entfällt."""
    bogen("empfangsdame").anim("kaugummi")["folge"] = [1] * 8 + [0] * 6 + [2] * 4 + [3] * 6


def nr_1303():
    """troedel_experte schaetzen: 2,4 s Stillstand, dann klappt der Oberkörper in einem Wechsel nach unten. Zwei Takte
    vor der Beuge zeigen schon die aufrechtere 2 (die Lupe nähert sich dem Prüfstück)."""
    bogen("troedel_experte").anim("schaetzen")["folge"] = ([0] * 6 + [2] * 2 + [1] * 10 + [2] * 6 + [0] * 8)


def nr_1301():
    """super_siegfried idle/ruhe_gemalt: Alle 3,5 s gähnt er groß, auch beim Zuhören. Normale Ruhe kehrt nach Bild 5
    zu 0 zurück; das volle Gähnen hat er weiter als eigene Bewegung gaehnen."""
    b = bogen("super_siegfried")
    b.anim("idle")["folge"] = [1, 2, 3, 4, 5, 0]
    b.anim("ruhe_gemalt")["folge"] = [1, 2, 3, 4, 5, 0]


def nr_1238():
    """geist fliehen 2 blickt nach links, die Fluchtschleife nach rechts. Bild 2 gespiegelt, damit es dieselbe
    Grundrichtung hat wie flucht (das Spiel spiegelt beide gleich)."""
    b = bogen("geist")
    b.put("fliehen", 2, b.get("fliehen", 2)[:, ::-1].copy())


def nr_1234():
    """flamingos tuscheln: Beim Tuscheln dreht sich ein ganzer Vogel samt Standfuß um. Die drei Standbeine bleiben
    wie in Bild 0, nur Hals und Körper drehen."""
    fest_aus(bogen("flamingos"), "tuscheln", (1, 2, 3, 4), 0, 58, 96, 88)



def nr_1295():
    """nashorn schnarchen: Bild 1 und 2 waren eine andere Zeichnung (verrauschte Fläche, Konturen fehlen, Farben
    wechseln bei jedem Atemzug). Jetzt aus Bild 0 gebaut: der Körper über der Bauchlinie wird um 1 bzw. 2 px
    nach oben gedehnt (Luftholen), Beine und Füße bleiben stehen. Konturen und Farben damit wie im Stand."""
    b = bogen("nashorn")
    c0 = b.get("schnarchen", 0)
    a = c0[..., 3] > 0
    reihen = np.nonzero(a.any(1))[0]
    bauch = int(reihen[0] + (reihen[-1] - reihen[0]) * 0.62)
    for i, k in ((1, 1), (2, 2)):
        c = c0.copy()
        for r in range(0, bauch):
            alt = bauch - (bauch - r) * bauch / (bauch + k)
            q = int(round(alt))
            c[r] = c0[q] if 0 <= q < b.H else 0
        b.put("schnarchen", i, c)


def nr_1243():
    """hyaene walk: Rückenflecken und Mähne wechselten je Bild die Form, vor der Nase stand in 0/4/6 eine dunkle
    Schlaufe, die Schwanzspitze schlug in 2 hoch. Kopf, Rücken (Zeilen < 52) und Schwanz (x < 26, Zeilen < 84) in
    allen Bildern aus Bild 7 (saubere Nase), mit dem Auf und Ab des jeweiligen Bilds (0 oder 1 px)."""
    b = bogen("hyaene")
    ref = b.get("walk", 7)

    def oben(c):
        return int(np.nonzero((c[..., 3] > 0)[:, 100])[0][0])

    for i in range(7):
        c = b.get("walk", i)
        dy = oben(c) - oben(ref)
        r = np.roll(ref, dy, axis=0)
        c[:52] = r[:52]
        c[52:84, :26] = r[52:84, :26]
        b.put("walk", i, c)
