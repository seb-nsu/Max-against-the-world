#!/usr/bin/env python3
"""Räume und Effekte, Nacharbeit vom 27.12.2026 (306 Funde der zweiten Gegenprüfung, dazu Sebastians drei „passt nicht“).

Amboss (Welt 4): Die sieben Zellen waren 40 Pixel breit, die Ambosse standen aber 45 Pixel auseinander, darum war er
in zwei Teile geschnitten. Jetzt sitzt jeder mittig in einer breiteren Zelle, das letzte Bild zeigt ihn ohne Staub.
Kellerlampe: ebenso neu geteilt, jede Birne hängt an derselben Stelle.
Käsebottiche: Rand und Fass stehen still, nur auf der Käsefläche steigen Blasen auf.
Offener Bottich: Das Raumbild kommt aus demselben Blatt wie der Sturz (w4_bottich.png, Zelle 5).

Ladentür (Finale): zwei geschlossene Flügel zum Aufschieben. Mikrofonangel (Savanne) neben statt über dem Thron.
Scherben des Sparschweins (Küche des Orakels) dort, wo es fällt.

Wiederholbar: Die alten Blätter liegen in tools/nacharbeit/quellen/raeume_2712.
Aufruf: python3 tools/nacharbeit/raeume_2712.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

REPO = Path(__file__).resolve().parents[2]
Q = REPO / "tools/nacharbeit/quellen/raeume_2712"
AMB = REPO / "game/grafik/ambiente"
BG = REPO / "game/grafik/hintergruende"


def lade(name: str) -> np.ndarray:
    return np.array(Image.open(Q / name).convert("RGBA"))


def sichern(z: np.ndarray, ziel: Path) -> None:
    Image.fromarray(z).save(ziel)
    print(ziel.name, z.shape[1], z.shape[0])


AMBOSS_ZELLE = 76
AMBOSS = [(4, 45, 24), (48, 89, 68), (90, 130, 110), (129, 175, 154), (174, 236, 202), (235, 280, 253)]  # von, bis, Mitte


def amboss() -> None:
    q = lade("w4_amboss.png")
    s = q[..., :3].astype(int)
    lila = (q[..., 3] > 0) & (s[..., 0] > s[..., 1] + 25) & (s[..., 2] > s[..., 1] + 25)
    q[lila] = 0  # Reste des Freistellens
    b = AMBOSS_ZELLE
    z = np.zeros((q.shape[0], b * 7, 4), np.uint8)
    for i, (x0, x1, mitte) in enumerate(AMBOSS):
        stueck = q[:, x0:x1].copy()
        if i in (0, 1, 2):
            stueck[:, :][np.arange(q.shape[0])[:, None].repeat(x1 - x0, 1) > 119] = 0
        x = i * b + b // 2 - (mitte - x0)
        z[:, x : x + x1 - x0] = np.where(stueck[..., 3:] > 0, stueck, z[:, x : x + x1 - x0])
    # letztes Bild: nur der Amboss mit den Rissen im Boden, der Staub ist verflogen
    letzt = z[:, 5 * b : 6 * b].copy()
    hell = letzt[..., :3].astype(int).min(-1) > 120
    letzt[hell] = 0
    letzt[:118] = 0
    yy, xx = np.mgrid[: letzt.shape[0], :b]
    letzt[(xx > b // 2 + 19) & (yy < 136)] = 0
    letzt[(xx < b // 2 - 19) & (yy < 136)] = 0
    z[:, 6 * b :] = letzt
    sichern(z, AMB / "w4_amboss.png")


LAMPE_X = [18, 42, 66, 90]  # Mitte der Fassung im alten Blatt


def lampe() -> None:
    q = lade("w4_lampenflackern.png")
    b = 30
    z = np.zeros((q.shape[0], b * 4, 4), np.uint8)
    grenzen = [(0, 32), (33, 51), (56, 74), (75, 108)]
    for i, (x0, x1) in enumerate(grenzen):
        x = i * b + b // 2 - (LAMPE_X[i] - x0)
        teil = q[:, x0:x1]
        links, rechts = max(0, i * b - x), max(0, x + x1 - x0 - (i + 1) * b)
        ende = x1 - x0 - rechts
        z[:, x + links : x + ende] = teil[:, links:ende]
    s = z[..., :3].astype(int)
    z[(z[..., 3] > 0) & (s[..., 0] > s[..., 1] + 40) & (s[..., 2] > s[..., 1] + 40) & (s[..., 0] < 140)] = (24, 18, 32, 255)
    sichern(z, AMB / "w4_lampenflackern.png")


HELL, KAESE, SCHATTEN, KANTE = (255, 244, 186), (255, 220, 88), (232, 184, 60), (12, 12, 20)
# Blasen auf der Käsefläche: x, Grundlinie, größter Radius, Bild, in dem sie platzt
BLASEN = [(9, 17, 4, 3), (22, 15, 5, 6), (34, 18, 4, 1), (28, 19, 3, 4)]


def kaese() -> None:
    b, h, n = 46, 22, 8
    z = np.zeros((h, b * n, 4), np.uint8)
    for i in range(n):
        for bx, by, r0, platzt in BLASEN:
            alter = (i - platzt - 1) % n  # 0 direkt nach dem Platzen
            if alter == n - 1:  # platzt: zwei Tropfen
                for dx, dy in ((-r0, -r0 - 1), (r0 - 1, -r0 - 2), (0, -r0 - 4)):
                    z[max(by + dy, 0), i * b + bx + dx] = (*KAESE, 255)
                continue
            r = r0 * min(alter, 5) / 5
            if r < 1.2:
                continue
            for y in range(-r0 - 2, 1):
                for x in range(-r0 - 2, r0 + 3):
                    d = (x * x + (y * 1.1) ** 2) ** 0.5
                    if d > r + 0.9:
                        continue
                    farbe = KANTE if d > r and y < 0 else KAESE
                    if farbe == KAESE and x > r * 0.45 and y > -r * 0.5:
                        farbe = SCHATTEN
                    if farbe == KAESE and -r * 0.6 <= x <= -r * 0.2 and -r * 0.8 <= y <= -r * 0.45:
                        farbe = HELL
                    z[by + y, i * b + bx + x] = (*farbe, 255)
    sichern(z, AMB / "w4_kaese_blubbert.png")


BOTTICH = (208, 30)  # BOTTICH_ORT in cq_w4_szenen.gd
TIEFER = 13  # so viel höher als im Raumbild war das Fass im Blatt


def fassfarbe(z: np.ndarray) -> np.ndarray:
    s = z[..., :3].astype(int)
    blau = (s[..., 2] > s[..., 0] + 50) & (s[..., 2] > 110)
    rot = (s[..., 0] > s[..., 1] + 70) & (s[..., 0] > s[..., 2] + 50)
    return blau | rot


def bottich() -> None:
    """Fass so hoch wie im Raum, mit der Farbe des Raumbilds; Rand, Deckel und Käse bleiben."""
    q = lade("w4_bottich.png")
    zu = np.array(Image.open(BG / "w4_bg_fondue_fabrik_v01.png").convert("RGBA"))
    z = np.zeros_like(q)
    z[209:] = q[209:]
    z[TIEFER:209] = q[: 209 - TIEFER]
    b = q.shape[1] // 7
    x0, y0 = BOTTICH
    raum = zu[y0 : y0 + q.shape[0], x0 : x0 + b]
    yy = np.arange(q.shape[0])[:, None]
    for i in range(7):
        c = z[:, i * b : (i + 1) * b]
        dunkel = c[..., :3].astype(int).sum(-1) < 150
        m = (c[..., 3] > 0) & (yy > 176) & (fassfarbe(c) | (dunkel & (yy > 192))) & (fassfarbe(raum) | (yy > 192))
        c[m] = raum[m]
    sichern(z, AMB / "w4_bottich.png")


def offener_bottich() -> None:
    zu = np.array(Image.open(BG / "w4_bg_fondue_fabrik_v01.png").convert("RGB"))
    neu = np.array(Image.open(Q / "w4_bg_fondue_fabrik_offen_v01.png").convert("RGB"))
    blatt = np.array(Image.open(AMB / "w4_bottich.png").convert("RGBA"))
    x0, y0 = BOTTICH
    b = blatt.shape[1] // 7
    neu[100:280, 208:345] = zu[100:280, 208:345]
    neu[155:169, 242:259] = zu[140:154, 242:259]  # Griff des geschlossenen Deckels, dahinter ist Wand
    zelle = blatt[:, 5 * b : 6 * b]
    m = zelle[..., 3] > 0
    neu[y0 : y0 + zelle.shape[0], x0 : x0 + b][m] = zelle[..., :3][m]
    sichern(neu, BG / "w4_bg_fondue_fabrik_offen_v01.png")


# Lose Formulare aus dem Berg: vier Flugbilder und eins am Boden, Farben aus dem Raumbild
PAPIER, PAPIER_DUNKEL, RAND = (243, 226, 192), (214, 192, 156), (126, 90, 60)
BLAETTER = [
    [(4, 5), (22, 2), (27, 17), (8, 21)],
    [(3, 12), (20, 5), (27, 9), (11, 18)],
    [(9, 3), (24, 7), (21, 21), (5, 16)],
    [(2, 9), (24, 11), (28, 15), (5, 14)],
    [(7, 9), (28, 9), (22, 20), (1, 20)],
]
LINIEN = [[(9, 9, 20, 7), (10, 13, 22, 11)], [(12, 12, 19, 9)], [(11, 9, 20, 11), (10, 13, 19, 15)], [], [(10, 13, 22, 13), (8, 16, 19, 16)]]


def formulare() -> None:
    b, h = 31, 24
    im = Image.new("RGBA", (b * (len(BLAETTER) + 1), h))
    d = ImageDraw.Draw(im)
    for i, ecken in enumerate(BLAETTER):
        e = [(x + i * b, y) for x, y in ecken]
        d.polygon(e, fill=(*PAPIER, 255), outline=(*RAND, 255))
        d.line([(e[3][0] + 2, e[3][1] - 1), (e[2][0] - 2, e[2][1] - 1)], fill=(*PAPIER_DUNKEL, 255))
        for x0, y0, x1, y1 in LINIEN[i]:
            d.line([(x0 + i * b, y0), (x1 + i * b, y1)], fill=(*PAPIER_DUNKEL, 255))
    x = b * len(BLAETTER)  # zuletzt eine Rolle, der Text sagt „Rollen fliegen“
    d.rounded_rectangle((x + 4, 8, x + 26, 16), 3, fill=(*PAPIER, 255), outline=(*RAND, 255))
    d.line([(x + 6, 14), (x + 21, 14)], fill=(*PAPIER_DUNKEL, 255))
    d.ellipse((x + 21, 8, x + 26, 16), fill=(*PAPIER_DUNKEL, 255), outline=(*RAND, 255))
    d.line([(x + 13, 9), (x + 13, 15)], fill=(*RAND, 255))
    sichern(np.array(im), REPO / "game/grafik/props/w2_formulare_lose.png")


def ei_und_sack() -> None:
    """Drachenei und Mehlsack für die Fassungen der Maschine (Finale), aus den Inventarbildern verkleinert"""
    for quelle, ziel, kasten, mass in (
        ("drachenei", "f_drachenei_klein", (0, 0, 33, 41), (20, 26)),
        ("mehlsack", "f_mehlsack_klein", (0, 0, 28, 42), (17, 26)),
    ):
        im = Image.open(REPO / f"game/grafik/gegenstaende/{quelle}.png").convert("RGBA").crop(kasten)
        im = im.convert("RGBa").resize(mass, Image.BOX).convert("RGBA")
        im.putalpha(im.getchannel("A").point(lambda v: 255 if v >= 128 else 0))
        sichern(np.array(im), REPO / f"game/grafik/props/{ziel}.png")


def ladentuer() -> None:
    """Zwei geschlossene Schiebeflügel für den Supermarkt: der Blick in den Laden hinter Milchglas, im Rahmen wie nebenan"""
    bg = np.array(Image.open(BG / "w0_bg_supermarkt_v01.png").convert("RGB"))
    x0, y0, b, h = 279, 131, 84, 126
    innen = bg[y0 : y0 + h, x0 : x0 + b].astype(float)
    innen = innen * 0.35 + np.array([244, 221, 162]) * 0.65
    innen = (np.round(innen / 8) * 8).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(innen).convert("RGBA")
    d = ImageDraw.Draw(im)
    dunkel, rahmen, licht = (32, 18, 20, 255), (128, 106, 104, 255), (164, 140, 124, 255)
    for x in (0, 42):
        d.rectangle((x, 0, x + 41, h - 1), outline=dunkel)
        d.rectangle((x + 1, 1, x + 40, h - 2), outline=rahmen, width=4)
        d.line((x + 1, 1, x + 1, h - 2), fill=licht)
        d.rectangle((x + 5, 5, x + 36, h - 9), outline=dunkel)
        d.rectangle((x + 5, h - 8, x + 36, h - 3), fill=rahmen)
        d.line((x + 12, 16, x + 7, 30), fill=(253, 240, 204, 255))
        d.line((x + 18, 14, x + 9, 40), fill=(253, 240, 204, 255))
    sichern(np.array(im), REPO / "game/grafik/props/w0_supermarkt_tuer.png")


def mikrofonangel() -> None:
    """Die Mikrofonangel hing genau über dem Kopf des Löwen: um 78 Bildpunkte nach rechts neben den Thron"""
    im = np.array(Image.open(Q / "w4_bg_savanne_v01.png").convert("RGB"))
    b = 78
    feld = im[0:84, 530:664].astype(int)
    himmel = (feld[..., 0] - feld[..., 1] > 78) & (feld[..., 0] > 170) & (feld[..., 2] < 60)
    maske = ndi.binary_dilation(ndi.binary_closing(~himmel, np.ones((3, 3))), np.ones((3, 3)))
    nr, _ = ndi.label(maske, np.ones((3, 3)))
    groessen = np.bincount(nr.ravel())
    groessen[0] = 0
    maske = nr == groessen.argmax()
    neu = im.copy()
    for y, x in np.argwhere(maske):
        # Der Himmel wird Zeile für Zeile aus der freien Nachbarschaft rechts und links ergänzt
        zeile = np.where(~maske[y])[0]
        links, rechts = zeile[zeile < x], zeile[zeile > x]
        nah = [k for k in (links[-1:], rechts[:1]) if len(k)]
        q = min(nah, key=lambda k: abs(int(k[0]) - x) + ((x * 7 + y * 13) % 9))[0]
        schritt = (x * 5 + y * 3) % 5
        k = q - schritt if q < x else q + schritt
        k = k if 0 <= k < maske.shape[1] and not maske[y, k] else q
        neu[y, 530 + x] = im[y, 530 + k]
    ziel = neu[0:84, 530 + b : 664 + b]
    ziel[maske] = im[0:84, 530:664][maske]
    sichern(neu, BG / "w4_bg_savanne_v01.png")


def scherben() -> None:
    """Die Scherben des Sparschweins liegen dort, wo es Max aus den Händen fällt (vorher rechts hinten an der Wand)"""
    heil = np.array(Image.open(BG / "w3_bg_kueche_orakel_v02.png").convert("RGB"))
    im = np.array(Image.open(Q / "w3_bg_kueche_orakel_scherben_v02.png").convert("RGB"))
    anders = np.abs(im.astype(int) - heil.astype(int)).sum(-1) > 0
    anders[:230] = False  # oben fehlt nur das Schwein auf dem Regal
    s = im.astype(int)
    blau = anders & (s[..., 2] > s[..., 0] + 25)
    nr, _ = ndi.label(anders, np.ones((3, 3)))
    teile = np.isin(nr, np.unique(nr[blau])) & (np.arange(len(im))[:, None] >= 282)  # ohne die alte Fußleiste
    ys, xs = np.where(teile)
    neu = im.copy()
    neu[anders] = heil[anders]
    neu[ys + 46, xs - 40] = im[ys, xs]
    sichern(neu, BG / "w3_bg_kueche_orakel_scherben_v02.png")


if __name__ == "__main__":
    amboss()
    lampe()
    kaese()
    bottich()
    offener_bottich()
    formulare()
    ei_und_sack()
    ladentuer()
    mikrofonangel()
    scherben()
