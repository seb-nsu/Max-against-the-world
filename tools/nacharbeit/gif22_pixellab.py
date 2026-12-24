"""Paket P22 (22.12.2026): Max tasche (Nr. 65), sneaker (70), wenden (71) und Käsemann werfen (73).

Sebastians vier GIFs geben Ablauf und Takt vor. Die Bilder kommen von PixelLab (animate_image_pixminimax, Weg C,
1 Generierung je Übergang) zwischen gezeichneten Posen. Ein erster Lauf über das Skelett der GIFs (Weg A) blähte den
Pulli auf und ließ die Falten weg, darum stehen hier die gezeichneten Posen an den festen Stellen:
- tasche: Hände in die Bauchtasche (alte Pose 2 mit Schuhen und Farben des Standbilds), wühlen, leere Hand ansehen.
- sneaker: Posen aus PR 149 (richtiger Pixel auf dem Kopf), Jeans blau wie im Stand, beide Schuhe rot. „landung“ zeigt
  dasselbe Sitzbild, sonst springt die Hosenfarbe beim Übergang. Er zieht den hinteren Schuh aus und denselben an.
  „landung“ und „aufrappeln“ gehören PR 149; Pose 0 ist dessen Sitzbild, nach dem Merge gilt das im Bogen.
- wenden: Stand, Vorderansicht, gespiegelter Stand, mit echten Schritten dazwischen. Die Vorderansicht hat hängende
  Arme (von Hand gezeichnet), die Hände gehen beim Drehen nicht mehr in die Tasche.
- werfen: die grüne Bananenschale (Bild aus dem Inventar) statt der gelben Kugel; sie fliegt nach dem Loslassen weg.
Köpfe, Käsemaske und Schuhe von tasche und werfen kommen aus dem Standbild (gif22_kopf_schuhe.py).

Die vier Animationen werden vollständig ersetzt, das Skript ist wiederholbar und hängt nicht am alten Inhalt.
Nach einem Merge anderer Max-PRs: deren max.png/max_kaesemann.png übernehmen, dieses Skript neu laufen lassen.
Rohbilder: quellen/stufe_c/pl22_<fid>_<anim>_<teil>.png (Streifen gleich breiter Ausschnitte der Zelle, siehe FENSTER).
Aufruf: python3 tools/nacharbeit/gif22_pixellab.py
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
from gif22_kopf_schuhe import nachbessern  # noqa: E402

QUELLEN = R / "tools/nacharbeit/quellen/stufe_c"
SCHALE = R / "game/grafik/gegenstaende/bananenschale_stinkbombe.png"
UMRISS = (24, 20, 37)
HAAR = (115, 62, 57)
HAUT = (232, 183, 150)
PULLI = (58, 68, 102)
AUFSCHLAG = (90, 105, 136)
ROT = (228, 59, 68)
JEANS = (18, 78, 137)
RAND = (38, 43, 68)
# (fid, anim): linke Kante des Ausschnitts in der Zelle, Rand oben und unten
FENSTER = {
    ("max", "tasche"): (114, 12),
    ("max", "sneaker"): (94, 12),
    ("max", "wenden"): (125, 12),
    ("max_kaesemann", "werfen"): (80, 20),
}
# Bilder je Streifen: Breite des Ausschnitts
BREITE = {"tasche": 160, "sneaker": 196, "wenden": 128, "werfen": 256}
ABLAUF = {   # (Teil, Bild ab 0, Schritte); „posen“ sind gezeichnet, der Rest kommt von PixelLab
    ("max", "tasche"): (100, [
        ("posen", 0, 1), ("01", 0, 1), ("01", 1, 1), ("01", 2, 1), ("01", 3, 1), ("01", 4, 1), ("01", 5, 1),
        ("posen", 1, 2), ("01", 5, 1), ("01", 4, 1), ("01", 5, 1), ("posen", 1, 2),   # wühlen
        ("hand", 0, 1), ("hand", 1, 1), ("hand", 2, 1), ("hand", 3, 6),   # leere Hand
        ("hand", 1, 1), ("01", 2, 1), ("01", 1, 1), ("01", 0, 1), ("posen", 0, 1),
    ]),
    ("max", "sneaker"): (110, [
        ("posen", 0, 1), ("14", 0, 1), ("14", 1, 1), ("14", 2, 1), ("14", 3, 1),
        ("23", 1, 1), ("23", 2, 1), ("23", 1, 1), ("23", 2, 1), ("23", 3, 1),   # ziehen
        ("23", 5, 1), ("23", 6, 1), ("67", 0, 1), ("67", 1, 1), ("23", 7, 1), ("posen", 2, 2),
        ("33", 0, 1), ("33", 1, 1), ("33", 2, 1), ("33", 3, 1), ("33", 4, 1), ("33", 5, 1), ("33", 6, 2),   # Sand
        ("67", 2, 1), ("67", 1, 1), ("67", 0, 1), ("23", 6, 1), ("23", 5, 1),   # denselben wieder an, ohne Sand
        ("23", 3, 1), ("23", 2, 1), ("23", 3, 1),
        ("36", 0, 1), ("36", 1, 1), ("36", 2, 1), ("36", 3, 1), ("25", 1, 1), ("25", 2, 1), ("25", 3, 1), ("25", 4, 1), ("25", 5, 1), ("25", 6, 1),
        ("posen", 4, 1),
        ("51", 0, 1), ("51", 1, 1), ("51", 2, 1), ("51", 3, 1), ("51", 4, 1), ("posen", 0, 1),
    ]),
    ("max", "wenden"): (80, [
        ("posen", 0, 1), ("02", 0, 1), ("02", 1, 1), ("02", 2, 1), ("02", 3, 1), ("posen", 1, 1),
        ("24", 0, 1), ("24", 1, 1), ("24", 2, 1), ("24", 3, 1), ("posen", 2, 1),
    ]),
    ("max_kaesemann", "werfen"): (90, [
        ("posen", 0, 1), ("01", 1, 1), ("01", 2, 1), ("01", 3, 1), ("01", 4, 1), ("01", 5, 1),
        ("01", 6, 1), ("posen", 1, 2), ("12", 2, 1), ("12", 3, 1), ("12", 4, 1), ("12", 5, 1), ("12", 6, 1),
        ("posen", 2, 4), ("20", 0, 1), ("20", 1, 1), ("20", 2, 1), ("20", 3, 1), ("20", 4, 1), ("posen", 0, 1),
    ]),
}
# Flug der Schale: Bild im Teil „12“: (Mitte x, Mitte y in der Zelle, Drehung in Grad)
FLUG = {4: (302, 46, -30), 5: (334, 40, -110), 6: (362, 46, -190)}
GROESSE_SCHALE = 0.58
# Aufstehen nach dem Wurf (Teil „20“): ab Zeile y links von x gehört alles Pullifarbene zur Jeans
HOSE = {0: [(150, 256)], 1: [(150, 256)], 2: [(150, 133)], 3: [(152, 118), (166, 256)]}

# Pulliflecken auf der Jeans und umgekehrt in der Drehung: Zeilen, Spalten, falsche und richtige Farbe
DREHUNG = {
    ("02", 0): [(143, 160, 59, 68, JEANS, PULLI)], ("02", 1): [(143, 158, 55, 65, JEANS, PULLI)],
    ("24", 0): [(141, 168, 54, 74, PULLI, JEANS)], ("24", 1): [(141, 165, 56, 72, PULLI, JEANS)],
    ("24", 2): [(141, 168, 48, 64, PULLI, JEANS)],
}


def streifen(fid, an, teil):
    s = np.asarray(Image.open(QUELLEN / f"pl22_{fid}_{an}_{teil}.png").convert("RGBA"))
    w = BREITE[an]
    return [s[:, i * w:(i + 1) * w].copy() for i in range(s.shape[1] // w)]


def farben(c):
    return c[c[..., 3] > 127][:, :3]


def auf_palette(c, pal):
    n = np.zeros_like(c)
    a = c[..., 3] > 127
    rgb = c[a][:, :3].astype(int)
    n[a, :3] = pal[((rgb[:, None, :] - pal[None]) ** 2).sum(-1).argmin(1)]
    n[a, 3] = 255
    return n


def loecher_zu(c, hoechstens=6):
    """Eingeschlossene durchsichtige Pünktchen mit der Farbe des nächsten Nachbarn füllen."""
    voll = c[..., 3] > 0
    lab, n = ndimage.label(~voll)
    if not n:
        return c
    zahl = ndimage.sum(~voll, lab, range(1, n + 1))
    loch = np.isin(lab, np.nonzero(zahl <= hoechstens)[0] + 1)
    _, (iy, ix) = ndimage.distance_transform_edt(~voll, return_indices=True)
    c[loch] = c[iy[loch], ix[loch]]
    return c


def ohne_schale(c, i):
    """Schale und Bewegungsbogen entfernen, nur Max behalten (die fliegende Schale wird eigens gesetzt)."""
    r, g, b = (c[..., i].astype(int) for i in range(3))
    c[(c[..., 3] > 0) & (g > r + 15) & (g > b + 15)] = 0
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
    zahl = ndimage.sum(c[..., 3] > 0, lab, range(1, n + 1))
    c[lab != 1 + int(np.argmax(zahl))] = 0
    if i == 4:   # olivfarbener Rest des Bogens an der offenen Hand
        c[:55, 183:196] = 0
        c[55, 186:188] = RAND + (255,)
        hand = c[56:80, 180:204]
        rest = (hand[..., 3] > 0) & ~np.all(hand[..., :3] == HAUT, axis=-1) & (hand[..., 1] > 100)
        hand[rest] = RAND + (255,)
    return c


def sneaker_putzen(c, teil, i, sitz):
    """Beim Ausschütten bleibt der Unterkörper der von Pose 3 (PixelLab streute Ringe und Punkte um die Füße), der
    dunkle Schweif über dem rieselnden Sand wird Sand. Krümel beim Händeabklopfen: nur sandfarbene behalten."""
    if teil == "33":
        for y0, y1, x0, x1 in ((185, 224, 134, 196), (188, 201, 97, 111)):
            c[y0:y1, x0:x1] = sitz[y0:y1, x0:x1]
        for y0, y1 in {4: [(147, 173)], 5: [(166, 187)]}.get(i, []):
            spalte = c[y0:y1, 119:122]
            spalte[(spalte[..., 3] > 0) & (spalte[..., :3].sum(-1) < 200)] = HAUT + (255,)
    lab, n = ndimage.label(c[..., 3] > 0, structure=np.ones((3, 3), bool))
    if teil in ("14", "36"):   # lose Striche um den Kater
        c[lab != np.bincount(lab[lab > 0]).argmax()] = 0
        n = 0
    for k in range(1, n + 1):
        m = lab == k
        if m.sum() < 14:
            hell = c[m][:, 0].astype(int) > 200
            c[m] = HAUT + (255,) if hell.any() else 0
    return c


def drehung_putzen(c, teil, i):
    """Aufschläge der Jeans hell wie im Stand, Schnürsenkel nicht unter die Sohle hängen lassen."""
    if teil == "24" or (teil, i) == ("posen", 1):
        c[208 if teil == "posen" else 210:] = 0
    m = np.zeros(c.shape[:2], bool)
    m[180:197] = True
    c[m & np.all(c[..., :3] == PULLI, axis=-1) & (c[..., 3] > 0), :3] = AUFSCHLAG
    oben = c[:180]
    oben[np.all(oben[..., :3] == ROT, axis=-1) & (oben[..., 3] > 0)] = HAUT + (255,)
    for y0, y1, x0, x1, alt, neu in DREHUNG.get((teil, i), []):
        feld = c[y0:y1, x0:x1]
        feld[np.all(feld[..., :3] == alt, axis=-1) & (feld[..., 3] > 0), :3] = neu
    return c


def umhang_ohne_gruen(c):
    """Grüne Punkte auf dem Umhang (Bild vor der Wurfpose) mit der Farbe daneben füllen."""
    r, g, b = (c[..., k].astype(int) for k in range(3))
    m = (c[..., 3] > 0) & (g > r + 15) & (g > b + 15)
    m[:95] = False
    _, (iy, ix) = ndimage.distance_transform_edt(m | (c[..., 3] == 0), return_indices=True)
    c[m] = c[iy[m], ix[m]]
    return c


def schale_setzen(c, x, y, grad):
    bild = Image.open(SCHALE).convert("RGBA")
    quelle = np.asarray(bild)
    bild = bild.rotate(grad, Image.BICUBIC, expand=True)
    klein = bild.convert("RGBa").resize(
        (round(bild.width * GROESSE_SCHALE), round(bild.height * GROESSE_SCHALE)), Image.BOX).convert("RGBA")
    s = auf_palette(np.asarray(klein), np.unique(farben(quelle), axis=0).astype(int))
    h, w = s.shape[:2]
    x0, y0 = x - w // 2, y - h // 2
    s = s[:, :c.shape[1] - x0]
    ziel = c[y0:y0 + h, x0:x0 + s.shape[1]]
    ziel[s[..., 3] > 0] = s[s[..., 3] > 0]
    return c


def in_zelle(c, fid, an, W, H):
    x0, rand = FENSTER[(fid, an)]
    n = np.zeros((H, W, 4), np.uint8)
    n[:, x0:x0 + c.shape[1]] = c[rand:rand + H]
    return n


def bilder(fid, an, W, H):
    teile = {t: streifen(fid, an, t) for t, _, _ in ABLAUF[(fid, an)][1]}
    pal = np.unique(np.concatenate([farben(c) for c in teile["posen"]]), axis=0).astype(int)
    x0, rand = FENSTER[(fid, an)]
    boden = int(np.nonzero((teile["posen"][0][..., 3] > 0).any(1))[0][-1])
    aus, idx, folge = [], {}, []
    for teil, i, n in ABLAUF[(fid, an)][1]:
        if (teil, i) not in idx:
            c = auf_palette(teile[teil][i], pal)
            if an == "wenden":
                c = drehung_putzen(c, teil, i)
            if teil != "posen":
                if an == "sneaker":
                    c = sneaker_putzen(c, teil, i, auf_palette(teile["posen"][2], pal))
                if an == "tasche":   # rote Einzelpixel an Ohr, Mund und Faust
                    oben = c[:180]
                    oben[np.all(oben[..., :3] == ROT, axis=-1)] = HAUT + (255,)
                if an == "werfen" and teil == "12" and i in FLUG:
                    c = ohne_schale(c, i)
                if an == "werfen" and (teil, i) == ("01", 6):
                    c = umhang_ohne_gruen(c)
                if an == "werfen" and teil == "20":
                    for y0, x1 in HOSE.get(i, []):   # Pulliflecken auf der Jeans
                        hose = c[y0:195, :x1]
                        hose[(hose[..., 3] > 0) & np.all(hose[..., :3] == PULLI, axis=-1)] = JEANS + (255,)
                c = loecher_zu(sc.krumen_weg(c, {"sneaker": 3, "werfen": 24}.get(an, 10)))
            c[boden + 1:] = 0   # Schnürsenkel und Sohlen, die unter die Fußlinie hingen
            z = in_zelle(c, fid, an, W, H)
            if an == "werfen" and teil == "12" and i in FLUG:
                z = schale_setzen(z, *FLUG[i])
            idx[(teil, i)] = len(aus)
            aus.append(z)
        folge += [idx[(teil, i)]] * n
    return nachbessern(an, aus), folge


class Bogen(sc.Bogen):
    """Wie stufe_c.Bogen, aber aus dem Arbeitsstand gelesen."""

    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def ersetzen(b, an, neu, folge, ms):
    a = b.anim(an)
    leer = np.zeros((b.H, b.W, 4), b.im.dtype)
    for i in range(a["bilder"]):
        b.put(an, i, leer)
    a["bilder"] = 1
    sc.anhaengen(b, an, neu[1:])   # sucht den Platz für alle Bilder; Bild 0 kommt danach
    b.put(an, 0, neu[0])
    a["folge"], a["ms"] = folge, ms
    print(f"{b.fid} {an}: {len(neu)} Bilder, {len(folge)} Schritte à {ms} ms = {len(folge) * ms / 1000:.1f} s")


if __name__ == "__main__":
    boegen = {fid: Bogen(fid) for fid in ("max", "max_kaesemann")}
    for (fid, an), (ms, _) in ABLAUF.items():
        b = boegen[fid]
        neu, folge = bilder(fid, an, b.W, b.H)
        ersetzen(b, an, neu, folge, ms)
        if an == "sneaker":
            sitz = b.get("landung", 1)
            if np.all(sitz[..., :3] == JEANS, axis=-1).any():   # PR 149 ist drin: dessen Sitzbild gilt
                b.put("sneaker", 0, sitz)
            else:
                b.put("landung", 1, neu[0])
    for b in boegen.values():
        b.speichern()
