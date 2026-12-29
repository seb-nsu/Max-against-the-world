"""Feinheiten nach der zweiten Bild-für-Bild-Prüfung (24.12.2026), ohne neue Bilder, direkt auf den Spielblättern.

Sebastian hatte in den Vergleichen Fehler gefunden (geteilter Kopf bei Waldemar, falscher Krug bei Humbert);
hier stehen die Stellen, die ohne neues Bild zu beheben sind. Nach pixellab_funde.py, stufe_b_farben.py und
stufe_b_teile.py laufen lassen. Wiederholbar: Jede Stelle prüft Farben oder kopiert aus dem Stand.

    python3 tools/nacharbeit/stufe_b_feinheiten.py [figur ...]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as N

R = Path(__file__).resolve().parents[2]
DUNKEL = (36, 43, 67)
RUNDUM = np.ones((3, 3))


class Blatt:
    def __init__(self, fig: str):
        self.fig = fig
        self.png = R / f"game/grafik/figuren/{fig}.png"
        self.d = json.loads((R / f"game/daten/figuren/{fig}.json").read_text(encoding="utf-8"))
        self.im = np.array(Image.open(self.png).convert("RGBA"))
        self.W, self.H = self.d["bild"]
        self.sp = int(self.d.get("spalten", self.im.shape[1] // self.W))
        self.an = self.d["animationen"]

    def z(self, anim: str, i: int) -> np.ndarray:
        """Zelle als Ansicht: Änderungen landen im Blatt."""
        r, c = divmod(self.an[anim]["von"] + i, self.sp)
        return self.im[r * self.H:(r + 1) * self.H, c * self.W:(c + 1) * self.W]

    def alle(self, anim: str) -> list:
        return [self.z(anim, i) for i in range(self.an[anim]["bilder"])]

    def json_speichern(self) -> None:
        p = R / f"game/daten/figuren/{self.fig}.json"
        p.write_text(json.dumps(self.d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    def speichern(self) -> None:
        Image.fromarray(self.im).save(self.png)
        print("ok", self.fig)


def rgb(z: np.ndarray) -> tuple:
    return tuple(z[..., i].astype(int) for i in range(3))


def feld(z: np.ndarray, x0: int, x1: int, y0: int, y1: int) -> np.ndarray:
    m = np.zeros(z.shape[:2], bool)
    m[y0:y1, x0:x1] = True
    return m


def kruemel(z: np.ndarray, hoechstens: int) -> None:
    """Lose Punkte neben der Figur weg."""
    l, n = N.label(z[..., 3] > 0, RUNDUM)
    for i in range(1, n + 1):
        m = l == i
        if m.sum() <= hoechstens:
            z[m] = 0


def aus_nachbarn(z: np.ndarray, weg: np.ndarray, quelle: np.ndarray) -> None:
    """Punkte in weg bekommen die Farbe des nächsten Punkts aus quelle."""
    _, (iy, ix) = N.distance_transform_edt(~quelle, return_indices=True)
    z[weg] = z[iy[weg], ix[weg]]


def verschoben(z: np.ndarray, dx: int, dy: int) -> np.ndarray:
    return np.roll(np.roll(z, dy, 0), dx, 1)


def humbert(b: Blatt) -> None:
    """Krug im Stand: war ein Zylinder mit Tülle; jetzt der Krug aus keller Bild 0 mit der fernen Hand daran."""
    ref = b.z("idle", 0).copy()
    k = b.z("keller", 0)
    krug = np.zeros_like(ref)
    krug[68:112, 149:182] = k[70:114, 149:182]
    alt = feld(ref, 149, 182, 68, 112) & (ref[..., 3] > 0)
    R0, G0, B0 = rgb(ref)
    if not (alt & (abs(R0 - DUNKEL[0]) + abs(G0 - DUNKEL[1]) + abs(B0 - DUNKEL[2]) < 60) & feld(ref, 166, 170, 77, 80)).any():
        return
    for anim in ("idle", "talk", "talk_alt", "ruhe_gemalt", "walk"):
        for z in b.alle(anim):
            # Versatz über den alten Krug bestimmen (Atmen, Schritt)
            best = min(
                ((abs(verschoben(z, -dx, -dy)[72:100, 146:170].astype(int) - ref[72:100, 146:170].astype(int)).mean(), dx, dy)
                 for dy in range(-8, 9) for dx in range(-5, 6)),
            )
            _, dx, dy = best
            z[max(0, 68 + dy):112 + dy, 149 + dx:182 + dx] = krug[68 + min(0, 68 + dy):112, 149:182]


def maklerin(b: Blatt) -> None:
    """Weißer Rest zwischen Ärmel und Rücken: dort sieht man hindurch."""
    for anim in ("idle", "talk", "talk_alt", "ruhe_gemalt", "reden_pose", "notieren", "notieren_reden"):
        for z in b.alle(anim):
            r, g, bl = rgb(z)
            hell = (r > 215) & (g > 215) & (bl > 215) & (z[..., 3] > 0)
            l, n = N.label(hell, RUNDUM)
            for i in range(1, n + 1):
                y, x = np.nonzero(l == i)
                if x.max() < 46 and y.min() > 58 and y.max() < 90:
                    z[l == i] = 0


def gerd_glueck(b: Blatt) -> None:
    """winken: Das Preisschild rutschte ans Revers. Es hängt jetzt wie im Stand am Ärmel."""
    st = b.z("winken", 0)
    schild = feld(st, 88, 98, 82, 106) & (st[..., 3] > 0)
    r, g, bl = rgb(st)
    schild &= ~((r > 200) & (g > 140) & (bl < 170))
    felder = {4: (79, 87, 56, 67), 7: (78, 87, 59, 69), 8: (78, 87, 52, 60)}
    for i in range(1, b.an["winken"]["bilder"]):
        z = b.z("winken", i)
        r, g, bl = rgb(z)
        lila = (bl > r + 25) & (r > g + 25) & (z[..., 3] > 0)
        if i in felder:
            m = feld(z, *felder[i]) & (abs(r - g) < 30) & (r > 90) & (z[..., 3] > 0)
            aus_nachbarn(z, N.binary_dilation(m, RUNDUM) & feld(z, *felder[i]) & ~lila & ((r + g + bl) > 60), lila)
        if i in (2, 10):
            m = (feld(z, 88, 94, 58, 72) | feld(z, 94, 100, 58, 63)) & ~lila & (z[..., 3] > 0) & ((r + g + bl) > 100)
            aus_nachbarn(z, m, lila)
        leer = schild & (z[..., 3] == 0)
        z[leer] = st[leer]


def pixel(b: Blatt) -> None:
    """vom_schrank_fallen: gerade dunkle Linie unter den ergänzten Ohren."""
    for i, ohren in ((4, ((72, 78), (82, 89))), (5, ((69, 76), (81, 88))), (6, ((62, 71), (80, 86)))):
        z = b.z("vom_schrank_fallen", i)
        for x0, x1 in ohren:
            for x in range(x0, x1):
                if z[16, x, :3].astype(int).sum() < 200:
                    z[16, x, :3] = (139, 155, 180)
    z = b.z("vom_schrank_fallen", 6)
    for x in range(71, 80):
        if z[16, x, :3].astype(int).sum() < 200 and z[14, x, 3]:
            z[16, x, :3] = (192, 203, 220)


def fbi_agent(b: Blatt) -> None:
    """brille: Taschenrest vom doppelten Einstecken."""
    z = b.z("brille", b.an["brille"]["bilder"] - 1)
    r, g, bl = rgb(z)
    m = feld(z, 46, 64, 98, 118) & (r > g + 14) & (r > 100) & (z[..., 3] > 0)
    mantel = feld(z, 15, 60, 90, 130) & (abs(r - g) < 12) & (r > 70) & (r < 110)
    aus_nachbarn(z, m, mantel)


def lose(anims: tuple, hoechstens: int):
    def f(b: Blatt) -> None:
        for a, bilder in anims:
            for i in bilder or range(b.an[a]["bilder"]):
                kruemel(b.z(a, i), hoechstens)
    return f


def moderwort(b: Blatt) -> None:
    """niesen: grüner Klumpen vor dem Mund → helle Tröpfchen; nase_putzen: lose Krümel."""
    lose((("nase_putzen", None),), 8)(b)
    sechs = b.z("niesen", 6)
    l, n = N.label(sechs[..., 3] > 0, RUNDUM)
    gr = N.sum(sechs[..., 3] > 0, l, range(1, n + 1))
    tropfen = (l > 0) & (l != 1 + int(np.argmax(gr)))
    r, g, bl = rgb(sechs)
    sechs[tropfen & (r > 120), :3] = (214, 230, 238)
    fuenf = b.z("niesen", 5)
    l, n = N.label(fuenf[..., 3] > 0, RUNDUM)
    gr = N.sum(fuenf[..., 3] > 0, l, range(1, n + 1))
    neben = (l > 0) & (l != 1 + int(np.argmax(gr)))
    kruemel(fuenf, 3)
    if neben.sum() > 150:
        fuenf[neben] = 0
        y, x = np.nonzero(tropfen)
        fuenf[y - 6, x - 12] = sechs[y, x]


def smaugi(b: Blatt) -> None:
    """kram_hergeben: Flügel und Kanne wechselten die Farbe, dunkle Flecken im Wedel."""
    st = b.z("idle", 0)
    for i, z in enumerate(b.alle("kram_hergeben")):
        r, g, bl = rgb(z)
        fl = feld(z, 48, 124, 66, 122)
        rs, gs, bs = rgb(st)
        haut = (rs > 150) & (rs < 195) & (gs > 85) & (gs < 115) & (bs < 90) & fl
        z[haut & (r > 190) & (g < 110)] = st[haut & (r > 190) & (g < 110)]
        wedel = feld(z, 205, 262, 134, 190) & ~feld(z, 205, 226, 134, 151)  # ohne Unterarm
        rot = wedel & (r > 180) & (g < 125)
        dkl = wedel & (r < 110) & (z[..., 3] > 0)
        l, n = N.label(dkl, RUNDUM)
        rand = N.binary_dilation(z[..., 3] == 0, RUNDUM)
        if i in (1, 2, 3, 4):
            for k in range(1, n + 1):
                m = l == k
                if m.sum() < 25 and not (m & rand).any():
                    z[m, :3] = (184, 142, 120)
            z[rot, :3] = (184, 142, 120)
        if i == 2:
            kanne = (feld(z, 214, 240, 95, 126) | feld(z, 214, 262, 85, 113)) & (r > 195) & (g < 115)
            z[kanne, :3] = (172, 124, 104)


def waldemar(b: Blatt) -> None:
    """fussbad: Der Kopf war in mehreren Bildern waagerecht geteilt. Kopf und Schulterfell jetzt aus dem Stand."""
    st = b.z("idle", 0).copy()
    r, g, bl = rgb(st)
    fell = feld(st, 84, 132, 92, 128) & (g > 80) & (g < 105) & (r < 50)
    blau = (160, 200, 240)
    fertig = {}
    for i, z in enumerate(b.alle("fussbad")):
        if i == 0:
            continue
        a = z[62:92, 90:200].astype(int)
        _, dx, dy = min(
            (abs(verschoben(st, dx, dy)[62:92, 90:200].astype(int) - a).mean(), dx, dy)
            for dy in range(-6, 16) for dx in range(-14, 10)
        )
        s = verschoben(st, dx, dy)
        z[:88 + dy] = s[:88 + dy]
        f = verschoben(fell, dx, dy)
        r, g, bl = rgb(z)
        f &= (g > 125) & (r < 80)
        z[f, :3] = (38, 92, 66)
        fertig[i] = (dx, dy)
    print("  Kopfversatz", fertig)
    voll = b.z("fussbad", 7)
    for i in (5, 6, 7):
        z = b.z("fussbad", i)
        r, g, bl = rgb(z)
        z[feld(z, 140, 159, 262, 282) & (r > 185) & (g > 185)] = 0
        r, g, bl = rgb(z)
        fremd = feld(z, 158, 260, 278, 310) & ~((r > g + 15)) & ((r + g + bl) > 150) & (z[..., 3] > 0)
        l, n = N.label(fremd, RUNDUM)
        for k in range(1, n + 1):
            m = l == k
            if m.sum() < 18:
                z[m] = voll[m] if i != 7 else z[m]
    for i in range(9, b.an["fussbad"]["bilder"]):
        z = b.z("fussbad", i)
        r, g, bl = rgb(z)
        gruen = (g > r + 30) & (g > bl + 15) & (z[..., 3] > 0)
        braun = (r > g + 30) & (r < 140) & (z[..., 3] > 0)
        hell = (r > 180) & (bl > 200)
        nah = N.binary_dilation(gruen | braun, RUNDUM, iterations=2)
        spritz = feld(z, 178, 270, 236, 277) & (z[..., 3] > 0) & ~gruen & ~braun & ~hell
        z[spritz & ~nah, :3] = blau


def zappmann(b: Blatt) -> None:
    """aufstehen: graubraune Farbreste an den Händen → Haut. Bild 28 (Hand nur als Fleck) fällt aus der Folge."""
    haut, schatten = (232, 177, 146), (194, 133, 105)
    for i in range(18, 35):
        z = b.z("aufstehen", i)
        r, g, bl = rgb(z)
        da = z[..., 3] > 0
        haende = N.binary_dilation((r > 215) & (g > 150) & (g < 195) & (bl > 120) & (bl < 170), RUNDUM, iterations=9)
        haende &= feld(z, 40, 208, 80, 135)
        grau = da & haende & (abs(r - g) < 26) & (abs(g - bl) < 32) & (r > 105)
        z[grau, :3] = haut
        for _ in range(2):
            r, g, bl = rgb(z)
            ist = (r > 215) & (g > 150) & (g < 195) & (bl > 120) & (bl < 170)
            viele = N.convolve(ist.astype(int), np.ones((3, 3), int)) >= 5
            rest = da & haende & viele & ~ist & (r > 90) & (r > bl + 30)
            z[rest, :3] = schatten if _ else haut
    f = b.an["aufstehen"]["folge"]
    b.an["aufstehen"]["folge"] = [i for i in f if i != 28]
    b.json_speichern()


def schmiede_ziege(b: Blatt) -> None:
    """gehen: Kopf, Messer und rotes Halsband aus dem Stand (im Gang war das Band blau, die Augen offen)."""
    st = b.z("idle", 0).copy()
    r, g, bl = rgb(st)
    rot = (r > 100) & (r > g + 40) & (st[..., 3] > 0) & feld(st, 100, 122, 30, 64)
    y0, x0 = np.nonzero(rot)
    unten = {}
    for y, x in zip(y0, x0):
        unten[x] = max(unten.get(x, 0), y)
    kopf = np.zeros(st.shape[:2], bool)  # alles rechts oberhalb vom Halsband, samt Band und Glocke
    for x in range(100, st.shape[1]):
        kopf[:unten.get(x, 63) + 1, x] = True
    kopf |= feld(st, 112, 126, 50, 63)
    for z in b.alle("gehen"):
        a = z[0:34, 98:170].astype(int)
        _, dx, dy = min(
            (abs(verschoben(st, dx, dy)[0:34, 98:170].astype(int) - a).mean(), dx, dy)
            for dy in range(-8, 9) for dx in range(-6, 7)
        )
        m = verschoben(kopf, dx, dy)
        s = verschoben(st, dx, dy)
        z[m] = s[m]


def goblin_2(b: Blatt) -> None:
    """reden_pose: Schuhsohlen wie im Stand (dort ist die Lücke über der Bodenlinie seit PR 182 geschlossen)."""
    st = b.z("idle", 0)
    for z in b.alle("reden_pose"):
        z[-3:] = st[-3:]


STELLEN = {
    "humbert": humbert, "maklerin": maklerin, "gerd_glueck": gerd_glueck, "pixel": pixel, "fbi_agent": fbi_agent,
    "zombie": lose((("verbeugen", None),), 12), "schmied": lose((("schweiss_abwischen", None),), 8),
    "moderwort": moderwort, "smaugi": smaugi, "waldemar": waldemar,
    "goblin_2": goblin_2, "zappmann": zappmann, "schmiede_ziege": schmiede_ziege,
}

if __name__ == "__main__":
    for fig in sys.argv[1:] or STELLEN:
        blatt = Blatt(fig)
        STELLEN[fig](blatt)
        blatt.speichern()
