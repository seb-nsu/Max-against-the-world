"""Stufe C, Finale: Pixelkorrekturen und Bildfolgen der Finale-Figuren (offene Funde ab 14.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np

from scipy import ndimage

from stufe_c import bogen, farbe, krumen_weg, umriss_schliessen  # noqa: F401
from stufe_c_welt3 import fest_aus, kasten, stand_palette, luecken_aus, x_wie_stand  # noqa: F401

OMA_GESTEN = ("arme_verschraenken", "zeigefinger", "haende_huefte", "kuchen_schneiden", "keks_beissen", "massband",
              "gabel")


def nr_1380():
    """oma: Bei reiner Armbewegung rutscht der Rocksaum 5 px tiefer, die Unterschenkel werden kürzer. Unterer
    Rockstreifen samt Schienbeinen und Schuhen aus dem Stand in allen Gesten."""
    b = bogen("oma")
    for an in OMA_GESTEN:
        n = b.anim(an)["bilder"]
        fest_aus(b, an, range(1, n), 0, OMA_SCHNITT, b.W, b.H, von=("idle", 0))


OMA_SCHNITT = 146


def nr_1382():
    """oma gabel 1: Die grüne Handtasche wird braun mit grünen Resten. Taschenfüllung in der Farbe aus massband."""
    b = bogen("oma")
    c = b.get("gabel", 1)
    m = kasten(b.H, b.W, 44, 96, 84, 130) & farbe(c, (58, 32, 28))
    c[m] = (40, 61, 63, 255)
    b.put("gabel", 1, c)


# ---------------------------------------------------------------- Modell 08/15 (Putzroboter)


def nr_1368():
    """walk: Beide Fahrbilder stehen 2 px rechts vom Stand. Am Stand ausrichten."""
    b = bogen("modell_0815")
    from stufe_c import schieben
    for i in range(b.anim("walk")["bilder"]):
        b.put("walk", i, schieben(b.get("walk", i), -2, 0))


def nr_1373():
    """lesen 1: Hose dunkler und gesprenkelt, in 2 wieder flächig. Unterbau (Hose, Räder, Mopp) aus 2."""
    b = bogen("modell_0815")
    fest_aus(b, "lesen", (1,), 0, 150, b.W, b.H, von=("lesen", 2))


def nr_1374():
    """warten 1: körniges dunkleres Zwischenbild an der Hose. Unterbau aus 2 (Umriss deckungsgleich)."""
    b = bogen("modell_0815")
    fest_aus(b, "warten", (1,), 0, 150, b.W, b.H, von=("warten", 2))


def nr_1392():
    """verbeugen 1: gesprenkeltes Blau auf dem Hosenbein. Bein mit Grundton und Schatten aus 2."""
    b = bogen("modell_0815")
    fest_aus(b, "verbeugen", (1,), 0, 165, b.W, b.H, von=("verbeugen", 2))


def nr_1391():
    """arm_drehen: Die ruhende Körperhälfte flimmert (Taschennaht, Falten). Unterbau unterhalb der Hand aus 0 in den
    Bildern mit erhobenem Arm (2, 3); in 1 hängt der Arm tief, dort bleibt das Bild."""
    b = bogen("modell_0815")
    fest_aus(b, "arm_drehen", (2, 3), 0, 182, 118, b.H, von=("arm_drehen", 0))


# ---------------------------------------------------------------- Zeldina im Finale


def nr_1390():
    """abstauben, decke_ansehen, kuchenteller, massband: Unterrock und Stiefel springen bei jeder Geste auf eine
    fast schwarze, gefleckte Fläche. Ab der Raffung die ruhende Vorlage aus dem Stand (Umriss deckungsgleich)."""
    b = bogen("zeldina_finale")
    for an in ("abstauben", "decke_ansehen", "kuchenteller", "massband"):
        fest_aus(b, an, (1,), 0, 146, b.W, b.H, von=("idle", 0))


# ---------------------------------------------------------------- Mutter


def nr_1375():
    """Die grauweißen Turnschuhe bekommen in allen vier Aktionen schwarze Flächen und Kappen. Beim Atmen und Lesen
    (Füße stehen wie im Stand) die Schuhe aus dem Stand, bei den gespreizten Ständen die dunklen Einsätze in den
    Schuhfarben des Stands (Rand zur Luft bleibt Kontur)."""
    b = bogen("mutter")
    fest_aus(b, "durchatmen", (1,), 0, 186, b.W, b.H, von=("idle", 0))
    fest_aus(b, "liste_lesen", range(1, 5), 0, 186, b.W, b.H, von=("idle", 0))
    for an in ("erschrocken", "zettel_hinhalten"):
        c = b.get(an, 1)
        zone = kasten(b.H, b.W, 0, 184, b.W, b.H)
        a = c[..., 3] > 0
        rand = a & ~ndimage.binary_erosion(a, np.ones((3, 3), bool))
        schwarz = zone & farbe(c, (20, 6, 6))
        c[schwarz & rand] = (38, 43, 68, 255)
        c[schwarz & ~rand] = (193, 193, 196, 255)
        c[zone & farbe(c, (34, 4, 31))] = (178, 178, 190, 255)
        b.put(an, 1, c)


def nr_1369():
    """walk: Radkörper und Nabe wechselten zwischen den Fahrbildern die Seite (liest sich als Kippeln). Radzone ab
    Zeile 209 in beiden Bildern aus Bild 0, in Bild 1 nur die helle Nabe des vorderen Rads um 180° gedreht, damit
    sich das Rad sichtbar weiterdreht."""
    b = bogen("modell_0815")
    c0 = b.get("walk", 0)
    c1 = b.get("walk", 1)
    c1[209:] = c0[209:]
    nabe = c0[210:216, 54:62].copy()  # nach nr_1368 (2 px nach links)
    c1[210:216, 54:62] = nabe[::-1, ::-1]
    b.put("walk", 1, c1)
