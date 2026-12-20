"""Stufe C, übergreifend: Figurenbögen und Gegenstände aus der Aufstellung (offene Funde ab 14.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
from stufe_c import bogen, farbe  # noqa: F401
from stufe_c_welt3 import kasten  # noqa: F401


def nr_215():
    """max_ente: Haar fast schwarz statt Max' Dunkelbraun. Haarfläche auf Max' Brauntöne (115,62,57 / 82,44,41 /
    69,37,34), nur im Kopfbereich; Konturen bleiben."""
    b = bogen("max_ente")
    tabelle = {(62, 49, 39): (115, 62, 57), (44, 29, 23): (82, 44, 41), (30, 20, 9): (69, 37, 34),
               (17, 12, 8): (69, 37, 34)}
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            c = b.get(an, i)
            kopf = kasten(b.H, b.W, 0, 0, b.W, 48)
            for alt, neu in tabelle.items():
                c[kopf & farbe(c, alt)] = (*neu, 255)
            b.put(an, i, c)


def _icon(name):
    """Gegenstands-Icon aus BASIS als RGBA-Array (Icons haben keinen Bogen)."""
    import io

    import numpy as np
    from PIL import Image

    from stufe_c import _git
    return np.array(Image.open(io.BytesIO(_git(f"game/grafik/gegenstaende/{name}.png"))).convert("RGBA"))


def _icon_speichern(name, c):
    from PIL import Image

    from stufe_c import R
    Image.fromarray(c).save(R / "game/grafik/gegenstaende" / f"{name}.png")


def nr_186():
    """omas_kekse_ofenwarm schrumpfte gegenüber der kalten Tüte (24 statt 34 px breit). Jetzt dieselbe Tüte wie
    kalt, die hellen Kekse goldbraun und warm, dunkle Fugen warmbraun, zwei kurze Dampfkringel in den freien
    oberen Ecken."""
    import numpy as np
    c = _icon("omas_kekse_kalt")
    rgb = c[..., :3].astype(int)
    oben = np.zeros(c.shape[:2], bool)
    oben[:13] = True
    # Keksfarben: beige mit kleinem Rot-Grün-Abstand (Tütenpapier hat r-g ~45)
    hell = oben & (c[..., 3] > 0) & (rgb[..., 1] > 110) & (rgb[..., 0] - rgb[..., 1] < 35)
    l = rgb[hell].sum(-1)
    warm = np.where(l[:, None] > 500, [236, 170, 74], np.where(l[:, None] > 420, [214, 142, 58], [170, 100, 40]))
    c[hell, :3] = warm
    fuge = oben & (c[..., 3] > 0) & (rgb.sum(-1) < 140) & (np.abs(rgb[..., 0] - 38) + np.abs(rgb[..., 2] - 68) > 12)
    c[fuge, :3] = (92, 44, 26)
    dampf = (232, 232, 240, 255)
    for x, y in [(4, 5), (3, 4), (3, 3), (4, 2), (5, 1), (4, 0), (27, 3), (28, 2), (28, 1), (27, 0)]:
        if c[y, x, 3] == 0:
            c[y, x] = dampf
    _icon_speichern("omas_kekse_ofenwarm", c)



def _zellen(b):
    """Alle Bilder eines Bogens einmal (Animation, Index), auch wenn Animationen sich Bilder teilen."""
    gesehen = set()
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            k = a["von"] + i
            if k not in gesehen:
                gesehen.add(k)
                yield an, i


def nr_167():
    """schmidt_ohne_brille: Ohne Brille blieb ein winziges Auge auf großer heller Gesichtsfläche. Über dem Auge steht
    jetzt eine Braue (5 px, dunkelbraun, zwei Zeilen über dem Augenweiß), und das Auge ist hinten um einen dunklen
    Pixel stärker gefasst. Gefunden wird das Auge in jedem Bild über sein Weiß im Kopfbereich."""
    import numpy as np
    from scipy import ndimage
    b = bogen("schmidt_ohne_brille")
    haut, braue, lid = (245, 190, 166), (91, 50, 40), (55, 25, 20)
    for an, i in _zellen(b):
        c = b.get(an, i)
        weiss = farbe(c, (242, 242, 240))
        weiss[36:] = False   # Kopf; darunter liegt das Hemd
        lab, n = ndimage.label(weiss)
        if not n:
            continue
        k = 1 + int(np.argmax(ndimage.sum(weiss, lab, range(1, n + 1))))
        ys, xs = np.nonzero(lab == k)
        y0, x0, x1 = ys.min(), xs.min(), xs.max()
        for x in range(x0 - 1, x1 + 2):
            if farbe(c, haut)[y0 - 3, x]:
                c[y0 - 3, x] = (*braue, 255)
        for y in (y0, y0 + 1):
            if farbe(c, haut)[y, x1 + 2]:
                c[y, x1 + 2] = (*lid, 255)
        b.put(an, i, c)
