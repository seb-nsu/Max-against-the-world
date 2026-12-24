"""Paket P12, zweiter Durchgang (23.12.2026): Max-Gesten im Stehen aus dem Max-Baukasten (max_puppe.py).

Sebastian 22.12. zu den PixelLab-Zwischenbildern: Sohlen ändern sich, Arme und Haare bekommen einen blauen Rand,
Max wird kleiner, bei regen_wischen werden Hand und Gesicht blau, bei lichtroehre_heben geht die Röhre durch den
Körper. Ursache: die alten gezeichneten Gestenposen sind anders gezeichnet als der Stand. Hier werden die Gesten
deshalb aus dem Stand gebaut: Rumpf, Beine, Schuhe und Kopf sind Stand-Pixel, nur Arme, Hände, Mimik und
Gegenstände sind neu. Gegenstände (Drachenei, Energiezelle, Lichtröhre) sind aus den alten Posen ausgeschnitten;
der Kornsack ist das Inventarbild goldener_sack.png (Fable-Review R6-PR-404, 24.12.), die Hände daran und die
Zwischenbilder hat PixelLab gemalt (Animationsprüfung 24.12., siehe kornsack_bilder).

Bilder laufen mit 80 ms; jedes Bild steht einmal im Bogen, Wiederholungen über „folge“. Die Gesamtdauer liegt nahe
an der alten (Ton, „mit“/„vor“).
Aufruf (nach gesten12_pixellab.py): python3 tools/nacharbeit/gesten12_baukasten.py,
danach python3 tools/nacharbeit/gesten12_kaesemann.py (Käsemann-Blatt)
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from math import cos, sin, radians

sys.path.insert(0, str(Path(__file__).resolve().parent))
import max_puppe as mp  # noqa: E402
import gesten12_pixellab as g12  # noqa: E402  (Bogen aus dem Arbeitsstand)
import stufe_c as sc  # noqa: E402

MS = 80
RUHE = dict(a1=91, l1=37, a2=88, l2=37, hand="locker", hw=0, hz=0)
FERNR = dict(a1=88, l1=22, a2=60, l2=12, hand="schale", hw=0, hz=0)


def ease(t):
    return t * t * (3 - 2 * t)


def spiel(keys):
    """keys: [(pose, Schritte bis dahin, Haltedauer)] -> Posenliste je 80 ms (wie anim.py der Probe)."""
    aus, v = [], None
    for p, n, h in keys:
        if v is not None:
            a, b = dict(v), dict(p)
            for g in ("nah", "fern"):
                if g in a and g not in b:
                    b[g] = RUHE if g == "nah" else FERNR
                if g in b and g not in a:
                    a[g] = RUHE if g == "nah" else FERNR
            for i in range(1, n):
                aus.append(mp.misch(a, b, ease(i / n)))
        aus += [p] * h
        v = p
    return aus


def handgelenk(p, fern=False):
    sx, sy = p.get("s", (196, 76) if fern else (188, 76))
    e = (sx + p["l1"] * cos(radians(p["a1"])), sy + p["l1"] * sin(radians(p["a1"])))
    return (e[0] + p["l2"] * cos(radians(p["a2"])), e[1] + p["l2"] * sin(radians(p["a2"])))


# ---------- Gegenstände ----------
def ding_aus(an, i, farben):
    """Gegenstand aus einer alten Pose (Stand BASIS, damit das Skript wiederholbar bleibt): Pixel in den Farben plus
    angrenzende Umrisspixel; gibt (Bild, x0, y0)."""
    import io
    import json
    import subprocess
    from PIL import Image
    from scipy import ndimage

    def zeige(pfad):
        return subprocess.run(["git", "-C", mp.R, "show", f"{g12.BASIS}:{pfad}"], capture_output=True, check=True).stdout
    j = json.loads(zeige("game/daten/figuren/max.json"))
    im = Image.open(io.BytesIO(zeige("game/grafik/figuren/max.png"))).convert("RGBA")
    c = np.array(mp.bilder(j, im, an)[i])
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m |= (c[..., 3] > 0) & np.all(c[..., :3] == f, axis=-1)
    rand = ndimage.binary_dilation(m) & ~m & (c[..., 3] > 0)
    dunkel = np.isin(c[..., :3].astype(int) @ [1, 256, 65536],
                     [mp.F[k][0] + 256 * mp.F[k][1] + 65536 * mp.F[k][2] for k in "#o"])
    m |= rand & dunkel
    lab, n = ndimage.label(m, structure=np.ones((3, 3), bool))   # nur die größten Teile (keine Haar-/Hautreste)
    gr = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
    m = np.isin(lab, [k + 1 for k in range(n) if gr[k] >= 0.25 * gr.max()])
    ys, xs = np.nonzero(m)
    d = np.zeros_like(c)
    d[m] = c[m]
    d = d[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return d, int(xs.min()), int(ys.min())


def kleben(c, d, x0, y0):
    x0, y0 = round(x0), round(y0)
    q = d[..., 3] > 0
    ys, xs = np.nonzero(q)
    for y, x in zip(ys, xs):
        Y, X = y + y0, x + x0
        if 0 <= Y < mp.H and 0 <= X < mp.W:
            c[Y, X] = d[y, x]


ORANGE = [(254, 174, 52), (247, 118, 34)]
DINGE = {n: ding_aus(n, 1, ORANGE) for n in ("mit_drachenei", "mit_energiezelle")}
# Kornsack (Fable-Review R6-PR-404: in der alten Pose nicht zu erkennen): das Inventarbild als festes Stück
DINGE["mit_kornsack"] = (np.array(Image.open(mp.R + "/game/grafik/gegenstaende/goldener_sack.png").convert("RGBA")),
                         0, 0)
HELL = np.array((180, 228, 246, 255), np.uint8)


def roehre(c, w, winkel, laenge=58, hinter=7):
    """Lichtröhre als 3 px breiter Stab durch das Handgelenk w, Winkel wie bei den Armen (90 = nach unten)."""
    u = (cos(radians(winkel)), sin(radians(winkel)))
    a = (w[0] - u[0] * hinter, w[1] - u[1] * hinter)
    b = (a[0] + u[0] * laenge, a[1] + u[1] * laenge)
    yy, xx = np.mgrid[0:mp.H, 0:mp.W]
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((xx - a[0]) * dx + (yy - a[1]) * dy) / (dx * dx + dy * dy), 0, 1)
    d = np.hypot(xx - a[0] - t * dx, yy - a[1] - t * dy)
    innen = d <= 1.3
    rand = (d <= 2.3) & ~innen
    c[rand] = mp.f("#")
    c[innen] = HELL


def pille(c, x, y):
    for dx, dy, k in ((0, 0, "r"), (1, 0, "r"), (2, 0, "w"), (0, 1, "r"), (1, 1, "r"), (2, 1, "r"),
                      (-1, 0, "#"), (-1, 1, "#"), (3, 0, "#"), (3, 1, "#"), (0, -1, "#"), (1, -1, "#"), (2, -1, "#"),
                      (0, 2, "#"), (1, 2, "#"), (2, 2, "#")):
        c[round(y + dy), round(x + dx)] = mp.f(k)


def bild(p):
    """Wie max_puppe.bild, aber mit Gegenstand (p['ding'] = (Bild, dx, dy) relativ zum nahen Handgelenk) zwischen
    Körper und nahem Arm und Zusatz (p['zusatz'](c, p)) ganz oben."""
    arme = p.get("nah")
    c = np.zeros_like(mp.S)
    if p.get("fern"):
        mp.arm(c, p["fern"], True)
    if arme is None:
        B = mp.S.copy()
        B[mp.KM & (np.arange(mp.H)[:, None] < 50)] = 0
    else:
        B = mp.BASIS
    m = B[..., 3] > 0
    c[m] = B[m]
    k = mp.gesicht(mp.KOPF, p.get("auge", ""), p.get("mund", ""))
    t = p.get("neig", 0)
    dy = round(p.get("kdy", 0))
    n = np.zeros_like(k)
    for y in range(56):
        d = round(t * (58 - y) / 40)
        Y = y + dy
        if 0 <= Y < mp.H and k[y, :, 3].any():
            r = np.roll(k[y], d, 0)
            q = r[:, 3] > 0
            n[Y][q] = r[q]
    q = n[..., 3] > 0
    c[q] = n[q]
    if p.get("adam"):   # Kehlkopf: 2 px Höcker vor der Halslinie (x 198), nach dem Kopf gezeichnet
        y = p["adam"]
        for (x, yy, kk) in ((199, y - 1, "o"), (200, y - 1, "o"), (199, y, "s"), (200, y, "s"), (201, y, "o"),
                            (199, y + 1, "s"), (200, y + 1, "s"), (201, y + 1, "o"), (199, y + 2, "o"),
                            (200, y + 2, "o")):
            c[yy, x] = mp.f(kk)
    vorn = p.get("ding") in VOR_DER_HAND
    if p.get("ding") and arme and not vorn:
        ding(c, p, arme)
    if p.get("roehre") is not None and arme:   # Röhre vor dem Körper, hinter der nahen Hand
        roehre(c, handgelenk(arme), p["roehre"])
    if arme:
        mp.arm(c, arme)
    if p.get("ding") and arme and vorn:
        ding(c, p, arme)
    if p.get("zusatz"):
        p["zusatz"](c, p)
    return c


def ding(c, p, arme):
    """Gegenstand an der nahen Hand: AUF_HAND = Mitte um (ox, oy) neben dem Handgelenk, sonst Lage relativ zur
    Hand wie in der gezeichneten Pose (HALT)."""
    if True:
        d, x0, y0 = DINGE[p["ding"]]
        w = handgelenk(arme)
        if p["ding"] in AUF_HAND:   # Mitte des Gegenstands um (ox, oy) neben dem Handgelenk
            ox, oy = AUF_HAND[p["ding"]]
            kleben(c, d, round(w[0] + ox - d.shape[1] / 2), round(w[1] + oy - d.shape[0] / 2))
        else:   # Lage relativ zur Hand wie in der gezeichneten Pose
            w0 = handgelenk(HALT[p["ding"]])
            kleben(c, d, x0 + w[0] - w0[0], y0 + w[1] - w0[1])


# ---------- Gesten ----------
G = {}
# 196, 194, 195: Posen aus der Probe (anim.py, 23.12.)
STEMPEL = dict(nah=dict(a1=48, l1=28, a2=-68, l2=30, hand="stempel", hw=-15, hz=1), auge="unten", neig=2)
S2 = dict(STEMPEL, neig=4, nah=dict(STEMPEL["nah"], a2=-72, a1=46))
G["stempel_ansehen"] = [(dict(), 0, 1), (STEMPEL, 5, 3), (S2, 3, 3), (dict(S2, auge="zu"), 1, 2), (S2, 1, 3),
                        (dict(), 5, 2)]
RU = dict(a1=127, l1=34, a2=30, l2=20, hand="ruecken", hw=60, hz=1)
P = dict(nah=RU, mund="schief", auge="zu", neig=-3)
P2 = dict(nah=dict(RU, a1=131, a2=27), mund="schief", auge="zu", neig=-5, kdy=0)
G["ruecken_halten"] = [(dict(), 0, 1), (P, 5, 2), (P2, 3, 3), (P, 3, 1), (P2, 3, 3), (dict(P, auge=""), 3, 3),
                       (dict(), 5, 2)]
q = dict(auge="gross", mund="press")
# Kehlkopf deutlicher als in der Probe (Hinweis Nachbar-Thread 23.12.): größerer Hub
G["schlucken"] = ([(dict(), 0, 1), (q, 1, 2), (dict(q, neig=2, kdy=1), 2, 1)]
                  + [(dict(q, neig=2, kdy=1, adam=y), 1, 1) for y in (58, 57, 56, 56, 57, 58)]
                  + [(q, 2, 2), (dict(auge="zu"), 1, 1), (dict(), 1, 2)])
# 193: Ärmel über das Gesicht, Hand bleibt im Ärmel
B1 = dict(a1=55, l1=32, a2=-55, l2=24, hand="locker", hw=0, hz=0)
W1 = dict(a1=-38, l1=34, a2=-147, l2=21, hand="locker", hw=0, hz=0)
W2 = dict(W1, a2=-160, a1=-34, l2=23)
G["regen_wischen"] = [(dict(), 0, 1), (dict(nah=B1), 3, 1), (dict(nah=W1, auge="zu", neig=-2), 3, 2),
                      (dict(nah=W2, auge="zu", neig=-1), 3, 2), (dict(nah=W1, auge="zu", neig=-2), 3, 2),
                      (dict(nah=W2, auge="zu", neig=-1), 3, 2), (dict(nah=B1), 3, 1), (dict(), 3, 1)]


# 190: Pastille in der offenen Hand, dann nah ans Gesicht
def _pille_hand(c, p):
    w = handgelenk(p["nah"])
    pille(c, w[0] + p.get("px", 6), w[1] + p.get("py", -4))


PA1 = dict(nah=dict(a1=72, l1=30, a2=-8, l2=26, hand="schale", hw=0, hz=1), auge="unten", neig=3,
           zusatz=_pille_hand, px=7, py=-4)
PA2 = dict(nah=dict(a1=52, l1=28, a2=-78, l2=26, hand="flach", hw=-10, hz=1), auge="unten", neig=2,
           zusatz=_pille_hand, px=3, py=-12)
G["pastille"] = [(dict(), 0, 1), (PA1, 5, 3), (PA2, 4, 4), (PA1, 4, 1), (dict(), 5, 1)]

# 186: Drachenei aus der alten Pose, kommt mit beiden Händen von unten vor die Brust
EI_N = dict(a1=86, l1=26, a2=-5, l2=22, hand="schale", hw=0, hz=1)
EI_F = dict(a1=80, l1=22, a2=-34, l2=29, hand="schale", hw=0, hz=1)
EI = dict(nah=EI_N, fern=EI_F, ding="mit_drachenei")
EI0 = dict(nah=dict(EI_N, a1=92, a2=55, l2=24), fern=dict(EI_F, a1=90, a2=50), ding="mit_drachenei")
G["mit_drachenei"] = [(dict(), 0, 1), (EI0, 1, 1), (EI, 4, 1)]
# 187: Energiezelle in der nahen Hand vor der Brust
ZE_N = dict(a1=85, l1=24, a2=-23, l2=26, hand="schale", hw=0, hz=1)
ZE = dict(nah=ZE_N, ding="mit_energiezelle")
ZE0 = dict(nah=dict(ZE_N, a1=95, a2=5), ding="mit_energiezelle")
G["mit_energiezelle"] = [(dict(), 0, 1), (ZE0, 1, 1), (ZE, 4, 1)]
HALT = {"mit_drachenei": EI_N}
# 188: Kornsack mit beiden Armen vor dem Bauch getragen, der Sack liegt vor den Händen (Arme kommen seitlich heraus)
KS_N = dict(a1=78, l1=26, a2=8, l2=22, hand="schale", hw=0, hz=1)
KS_F = dict(a1=76, l1=22, a2=0, l2=26, hand="schale", hw=0, hz=1)
KS = dict(nah=KS_N, fern=KS_F, ding="mit_kornsack")
KS0 = dict(nah=dict(KS_N, a1=92, a2=40, l2=24), fern=dict(KS_F, a1=90, a2=40), ding="mit_kornsack")
# Animationsprüfung 24.12. (Stufe B): mit dem Sack vor den Händen „hält er den Sack nicht“. Sebastian gab PixelLab
# frei (bis 15 Gen.): bild(KS) war die Vorlage, PixelLab (inpaint_image_pro_flash, 2. Versuch, seed 815) malte darauf
# beide Hände am Sack -> quellen/stufe_c/pl12_max_mit_kornsack_ende.png (ganze Zelle). Die Zwischenbilder vom Stand
# dorthin kommen aus animate_image_pixminimax (seed 4711, Streifen pl12_max_mit_kornsack_01.png, 9 Bilder, Lage
# KS_BOX); Bild 1 und 2 sind verworfen (Hoodie wird breiter), genommen werden 3 bis 6.
KS_BOX = (165, 8)
KS_NEHMEN = [3, 4, 5, 6]


def kornsack_bilder():
    q = g12.QUELLEN
    ende = np.array(Image.open(q / "pl12_max_mit_kornsack_ende.png").convert("RGBA"))
    streifen = np.array(Image.open(q / "pl12_max_mit_kornsack_01.png").convert("RGBA"))
    w = streifen.shape[1] // 9
    pal = g12.palette_von(mp.S, ende)
    bilder = [mp.S.copy()]
    for i in KS_NEHMEN:
        c = np.zeros_like(mp.S)
        z = streifen[:, i * w:(i + 1) * w]
        x0, y0 = KS_BOX
        c[y0:y0 + z.shape[0], x0:x0 + w] = z
        c = g12.auf_palette(c, pal)
        c[151:] = mp.S[151:]   # Beine und Schuhe wie im Stand
        c[:58] = mp.S[:58]     # Kopf wie im Stand (PixelLab verschob Ohr und Auge um einen Punkt)
        bilder.append(c)
    bilder.append(ende)
    return bilder
AUF_HAND = {"mit_energiezelle": (7, -8), "mit_kornsack": (6, -15)}
VOR_DER_HAND = {"mit_kornsack"}
# 185: Lichtröhre, immer hinter dem Körper (sie schwingt nie durch Kopf oder Rumpf)
LR0 = dict(nah=dict(a1=80, l1=30, a2=20, l2=24, hand="locker", hw=0, hz=1), roehre=100)
LR1 = dict(nah=dict(a1=25, l1=26, a2=-25, l2=24, hand="locker", hw=0, hz=1),
           fern=dict(a1=35, l1=22, a2=-30, l2=24, hand="locker", hw=0, hz=1), roehre=-35)
G["lichtroehre_heben"] = [(dict(), 0, 1), (LR0, 2, 1), (LR1, 3, 3), (LR0, 3, 1), (dict(), 2, 1)]

REIHENFOLGE = ["mit_drachenei", "mit_kornsack", "mit_energiezelle", "lichtroehre_heben", "stempel_ansehen", "ruecken_halten", "schlucken", "regen_wischen", "pastille"]


def bauen(b, an):
    fertig = kornsack_bilder() if an == "mit_kornsack" else None
    posen = fertig if fertig else spiel(G[an])
    bilder, folge, schl = [], [], {}
    for p in posen:
        c = p if fertig else bild(p)
        key = c.tobytes()
        if key not in schl:
            schl[key] = len(bilder)
            bilder.append(c)
        folge.append(schl[key])
    a = b.anim(an)
    for i in range(a["bilder"]):
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = 0
    sc.anhaengen(b, an, bilder)
    alt = sum(1 for _ in g12.basis_anim("max", an).get("folge", range(g12.basis_anim("max", an)["bilder"])))
    alt_ms = g12.basis_anim("max", an)["ms"]
    a["folge"], a["ms"] = folge, MS
    print(f"max {an}: {len(bilder)} Bilder, {len(folge) * MS} ms (vorher {alt * alt_ms} ms)")


if __name__ == "__main__":
    b = g12.Bogen("max")
    for an in REIHENFOLGE:
        bauen(b, an)
    b.speichern()
