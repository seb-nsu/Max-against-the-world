"""Stufe C, Welt 2: Pixelkorrekturen und Zwischenbilder der Welt-2-Figuren (offene Funde ab 13.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np

from scipy import ndimage

from stufe_c import bogen, farbe, umriss_schliessen, krumen_weg, schieben  # noqa: F401

RUHE = ("idle", "ruhe_gemalt", "talk")


def _atem_oben(c, schnitt, maske=None):
    """Atembild aus dem ruhenden Bild c: nur oberhalb der Zeile schnitt sinkt die Figur um einen Pixel, alles darunter
    (Sitz, Füße, Boden) bleibt stehen. Mit maske sinken nur deren Pixel (Hintergrundteile oben bleiben fest)."""
    n = c.copy()
    if maske is None:
        n[1:schnitt + 1] = c[0:schnitt]
        n[0] = 0
        return n
    m = maske.copy()
    m[schnitt:] = False
    # frei werdende Pixel mit dem nächsten Nicht-Figur-Pixel füllen
    _, (iy, ix) = ndimage.distance_transform_edt(m, return_indices=True)
    n[m] = c[iy[m], ix[m]]
    ys, xs = np.nonzero(m)
    n[ys + 1, xs] = c[ys, xs]
    return n


def _atem_fest(fid, schnitt, maske_fn=None, anims=RUHE):
    """In den Ruhe- und Sprechbildern ist jedes 'eingesunkene' Bild eine Verschiebung des ganzen Bilds um einen Pixel
    nach unten. Diese Bilder werden aus ihrem Ausgangsbild neu gebaut, nur der Oberkörper sinkt."""
    b = bogen(fid)
    for an in anims:
        if an not in b.d["animationen"]:
            continue
        n = b.anim(an)["bilder"]
        bs = [b.get(an, i) for i in range(n)]
        for j in range(n):
            for i in range(n):
                if i != j and np.array_equal(schieben(bs[i], 0, 1), bs[j]) and bs[i][..., 3].any():
                    m = maske_fn(bs[i]) if maske_fn else None
                    b.put(an, j, _atem_oben(bs[i], schnitt, m))
                    break


def nr_1054():
    """Beamter 1 (Stand, Ruhebild, Sprechen): Beim Atmen sanken Hocker und Sandalen mit. Jetzt sinkt nur der Oberkörper
    bis zum Schoß, Hocker und Füße stehen."""
    _atem_fest("beamter_1", 86)


def _philosoph_figur(c):
    """Philosoph ohne Fass: helle Figurfarben (Robe, Haut, Haar/Bart) samt ihrer Umrisspixel. Ein dunkler Umrisspixel
    zählt nur dann zur Figur, wenn er nicht an Fassholz grenzt (Öffnungsrand bleibt fest) oder an Haut (Zeigehand
    vor dem Fassrand)."""
    a = c[..., 3] > 0
    rgb = c[..., :3].astype(int)
    r, g, bl = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    hell = r + g + bl > 240
    blau = (bl > r + 10) & hell
    haut = (r > 200) & (g > 140) & (bl < 160)
    grau = (abs(r - g) < 25) & (abs(g - bl) < 25) & (r > 120)
    figur = (blau | haut | grau) & a
    holz = a & (r > g + 25) & (g > bl) & hell & ~haut
    dunkel = a & ~hell
    k = np.ones((3, 3), bool)
    an_figur = ndimage.binary_dilation(figur, k)
    an_holz = ndimage.binary_dilation(holz, k)
    an_haut = ndimage.binary_dilation(haut & a, k)
    m = figur | (dunkel & an_figur & (~an_holz | an_haut))
    m[:, :70] = False
    return m


def nr_1055():
    """Philosoph (Stand, Ruhebild, Sprechen): Das Fass samt langer Bodenlinie rückte beim Atmen einen Pixel nach unten.
    Jetzt bleibt das Fass stehen, nur der Philosoph darin atmet."""
    _atem_fest("philosoph", 95, _philosoph_figur)


def nr_1061():
    """Sobek an Land (Stand): Rücken, Schnauze und Klauen sanken gemeinsam. Jetzt sinkt nur die Rückenlinie mit Hut,
    Beine, Bauch und Schnauze liegen fest auf."""
    _atem_fest("sobek_land", 28)


def nr_1062():
    """Schreiber (Stand, Ruhebild, Sprechen): Sitzfläche, Fuß und Schurz hoben und senkten sich mit. Jetzt sinkt nur der
    Oberkörper, ab dem Oberschenkel bleibt alles stehen."""
    _atem_fest("schreiber", 108)


def nr_1063():
    """Hofkater (Stand): Unterkante und Schwanzring wanderten beim Atmen. Jetzt atmen nur Kopf und Brust."""
    _atem_fest("hofkater", 45)


def nr_1057():
    """Archimedes im Handtuch (Stand, Ruhebild, Reden, Sprechen): Auf der untersten Zeile lagen kurze dunkle Striche vor,
    zwischen und hinter den Füßen, ohne Verbindung zum Fußumriss. Sie sind weg."""
    b = bogen("archimedes_handtuch")
    for an in ("idle", "ruhe_gemalt", "reden_pose", "talk"):
        if an not in b.d["animationen"]:
            continue
        for i in range(b.anim(an)["bilder"]):
            c = b.get(an, i)
            lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
            for k in range(1, n + 1):
                ys, xs = np.nonzero(lab == k)
                if len(ys) < 12 and ys.min() >= b.H - 2:
                    c[lab == k] = 0
            b.put(an, i, c)
