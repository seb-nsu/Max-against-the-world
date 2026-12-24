"""Paket P13, Runde 2 (23.12.2026): Sebastians Rückmeldung vom 22.12. zu den Gesten Nr. 197–209.

„hose überprüfen (länge und farbe). ebenso pulli und schuh farben / die maske sitzt bei allen animationen gar nicht
gut / der umhang bei 208 verschwindet einfach“

Ursache: Schon die gezeichneten Gestenposen hatten einen kürzeren Pulli, längere Jeans ohne Aufschlag und andere
Sohlen als der Stand; die PixelLab-Zwischenbilder übernahmen das.

1. Gesten im Stehen in Seitenansicht (tippen, fernbedienung_druecken, goldene_fernbedienung, handy, portalgeraet)
   neu mit dem Max-Baukasten (max_puppe.py): Rumpf, Beine, Schuhe und Kopf sind Pixel aus idle 0, nur Arme, Mimik
   und Kopfneigung entstehen hier. Hand und Gegenstand (Fernbedienung, Handy, Portalgerät, Finger beim Tippen)
   kommen als Ausschnitt aus der gezeichneten Pose (BASIS) und hängen am Handgelenk.
2. fernbedienung_schuetteln (Vorderansicht) und hinknien_dose bleiben beim bisherigen Weg; jedes Bild bekommt Aufschlag, rote Schuhe mit heller Sohle und Umrisslinien wie im Stand (kleidung()).
3. Käsemann: Dieselben Bilder mit Maske und Umhang. Der Umhang hat feste Länge ab dem Nacken (umhang_fest()),
   statt wie in kaesemann.umhang() mit der Figurenhöhe zu schrumpfen; dadurch verschwand er in der Hocke.

Fable-Review 23.12.: kapsel_ein-/aussteigen aus der Hocke von Baukasten Runde 4 (kapsel()), Käsemann-heldenpose
wie auf main (VON_MAIN).

Reihenfolge: python3 tools/nacharbeit/gesten13_pixellab.py, dann dieses Skript, dann
python3 tools/alles_pruefen.py --erzeugen
"""
import json
import subprocess
import sys
from collections import Counter
from math import atan2, cos, degrees, radians, sin
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
import max_puppe as P  # noqa: E402
import stufe_c as sc  # noqa: E402
sys.path.insert(0, str(R / "tools" / "grafik_w4"))
import kaesemann as K  # noqa: E402
import gesten13_pixellab as G13  # noqa: E402  (Auge der PixelLab-Zwischenbilder)

BASIS = "f5429588"   # main vor P13: daraus kommen die gezeichneten Posen
MS = 80
H, W = P.H, P.W


# --- gezeichnete Posen aus BASIS ------------------------------------------------------------------------------
def _git(pfad):
    return subprocess.run(["git", "-C", str(R), "show", f"{BASIS}:{pfad}"], capture_output=True, check=True).stdout


_BASIS = {}


def pose(an, i, fid="max"):
    if fid not in _BASIS:
        import io
        _BASIS[fid] = (json.loads(_git(f"game/daten/figuren/{fid}.json")),
                       Image.open(io.BytesIO(_git(f"game/grafik/figuren/{fid}.png"))).convert("RGBA"))
    j, im = _BASIS[fid]
    return np.array(P.bilder(j, im, an)[i])


def drehen(s, anker, grad):
    """Sprite um anker (x, y) drehen, Mehrheitswahl über 5x5 Unterabtastung: {(dy, dx): rgba} relativ zum Anker."""
    ys, xs = np.nonzero(s[..., 3])
    if not len(ys):
        return {}
    if abs(grad) < 3:
        return {(int(y - anker[1]), int(x - anker[0])): s[y, x] for y, x in zip(ys, xs)}
    r = int(np.hypot(ys - anker[1], xs - anker[0]).max()) + 2
    c, si = cos(radians(grad)), sin(radians(grad))
    q, st = 5, {}
    for i in range(q):
        for k in range(q):
            yy, xx = np.mgrid[-r:r + 1, -r:r + 1].astype(float)
            yy += (i + .5) / q - .5
            xx += (k + .5) / q - .5
            u = np.round(c * xx + si * yy + anker[0]).astype(int)
            v = np.round(-si * xx + c * yy + anker[1]).astype(int)
            ok = (u >= 0) & (u < W) & (v >= 0) & (v < H)
            ok[ok] &= s[v[ok], u[ok], 3] > 0
            rr, cc = np.nonzero(ok)
            for a, b, uu, vv in zip(rr - r, cc - r, u[ok], v[ok]):
                st.setdefault((int(a), int(b)), []).append(tuple(s[vv, uu]))
    return {k: np.array(Counter(v).most_common(1)[0][0], np.uint8) for k, v in st.items() if len(v) > q * q / 2}


def setzen(c, d, x, y):
    for (dy, dx), v in d.items():
        yy, xx = round(y) + dy, round(x) + dx
        if 0 <= yy < H and 0 <= xx < W:
            c[yy, xx] = v
    return c


class Teil:
    """Hand mit Gegenstand aus einer gezeichneten Pose: Pixel in box (x0, y0, x1, y1), Ärmelfarben links vom Anker
    weg, nur das größte zusammenhängende Stück. anker: Handgelenk (x, y); grad: Unterarmwinkel in der Pose;
    folgen: wie stark das Teil dem Unterarmwinkel folgt (0 = bleibt wie gezeichnet)."""

    def __init__(self, an, i, box, anker, grad=0, folgen=1.0, fid="max"):
        c = pose(an, i, fid)
        x0, y0, x1, y1 = box
        s = np.zeros_like(c)
        s[y0:y1, x0:x1] = c[y0:y1, x0:x1]
        for f in ("b", "o"):
            m = (s[..., :3] == P.F[f]).all(-1)
            m[:, anker[0] + 1:] = False
            s[m] = 0
        lab, n = ndimage.label(s[..., 3] > 0, structure=np.ones((3, 3)))
        if n > 1:
            gr = np.bincount(lab.ravel())[1:]
            s[(lab > 0) & (lab != gr.argmax() + 1)] = 0
        self.sp, self.anker, self.grad, self.folgen, self.cache = s, anker, grad, folgen, {}

    def bei(self, grad):
        k = round(grad)
        if k not in self.cache:
            self.cache[k] = drehen(self.sp, self.anker, (k - self.grad) * self.folgen)
        return self.cache[k]


# --- Arme -----------------------------------------------------------------------------------------------------
SCHULTER = {"nah": (188, 76), "fern": (196, 76)}


def ik(ziel, l1=25, l2=27, s=(188, 76)):
    """Winkel a1, a2 für das Handgelenk am ziel, Ellbogen nach unten/hinten."""
    dx, dy = ziel[0] - s[0], ziel[1] - s[1]
    d = min(max(np.hypot(dx, dy), abs(l1 - l2) + 0.01), l1 + l2 - 0.01)
    g = degrees(atan2(dy, dx))
    a1 = g + degrees(np.arccos((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))
    e = (s[0] + l1 * cos(radians(a1)), s[1] + l1 * sin(radians(a1)))
    return dict(a1=a1, l1=l1, a2=degrees(atan2(ziel[1] - e[1], ziel[0] - e[0])), l2=l2)


def arm(ziel, seite="nah", **kw):
    d = ik(ziel, kw.get("l1", 25), kw.get("l2", 27), SCHULTER[seite])
    d.update(kw)
    return d


def handpunkt(p, seite):
    sx, sy = p.get("s", SCHULTER[seite])
    e = (sx + p["l1"] * cos(radians(p["a1"])), sy + p["l1"] * sin(radians(p["a1"])))
    return e[0] + p["l2"] * cos(radians(p["a2"])), e[1] + p["l2"] * sin(radians(p["a2"]))


def geste(p):
    q = dict(p)
    for g in ("nah", "fern"):
        if g in q:
            a = dict(q[g])
            a.setdefault("hw", 0)
            a.setdefault("hz", 1)
            if abs(a["a1"] - 91) > 4 or abs(a["a2"] - 88) > 6:
                a["hz"] = 1   # gehobene Hand sichtbar, nicht in der Tasche
            a["hand"] = "" if a.get("teil") else a.get("hand", "locker")
            q[g] = a
    c = P.bild({k: v for k, v in q.items() if k in ("nah", "fern", "auge", "mund", "neig", "kdy", "adam")})
    for g in ("fern", "nah"):
        a = q.get(g)
        if a and a.get("teil"):
            x, y = handpunkt(a, g)
            setzen(c, a["teil"].bei(a["a2"]), x + a.get("tdx", 0), y + a.get("tdy", 0))
    return c


RUHE = dict(a1=91, l1=37, a2=88, l2=37, hand="locker", hw=0, hz=0)
FERN_RUHE = dict(a1=88, l1=22, a2=60, l2=12, hand="schale", hw=0, hz=0)


def spiel(keys):
    """keys: [(Pose, Schritte bis dahin, Haltedauer)] -> Posen je MS ms (wie anim.py der Probe)."""
    aus, v = [], None
    for p, n, h in keys:
        if v is not None:
            a, b = dict(v), dict(p)
            for g, ruhe in (("nah", RUHE), ("fern", FERN_RUHE)):
                if g in a and g not in b:
                    b[g] = ruhe
                if g in b and g not in a:
                    a[g] = ruhe
            for i in range(1, n):
                t = i / n
                aus.append(P.misch(a, b, t * t * (3 - 2 * t)))
        aus += [p] * h
        v = p
    return aus


FB = Teil("fernbedienung_druecken", 1, (233, 64, 270, 84), (236, 75))
GOLD = Teil("goldene_fernbedienung", 1, (211, 94, 240, 112), (213, 101), grad=35, folgen=0.3)
HANDY1 = Teil("handy", 1, (213, 68, 233, 92), (215, 86), grad=-40)
HANDY2 = Teil("handy", 2, (212, 60, 240, 92), (216, 86), grad=-55)
T1O = Teil("tippen", 1, (217, 82, 237, 91), (218, 87), folgen=0.2)
T1U = Teil("tippen", 1, (217, 91, 237, 103), (218, 96), folgen=0.2)
T2O = Teil("tippen", 2, (215, 64, 234, 79), (217, 74), folgen=0.2)
T2U = Teil("tippen", 2, (215, 79, 237, 92), (217, 86), folgen=0.2)
OFFEN = Teil("erklaeren", 1, (229, 55, 255, 80), (232, 74), grad=-40, folgen=0.5, fid="max_kaesemann")
FINGER = Teil("erklaeren", 2, (219, 50, 236, 75), (225, 72), grad=-60, folgen=0.5, fid="max_kaesemann")
PORTAL = Teil("portalgeraet", 1, (219, 36, 254, 70), (221, 63), grad=-8, folgen=0.3)


def _gesten():
    g = {}
    p = dict(nah=dict(a1=-4, l1=27, a2=-2, l2=26, teil=FB), auge="halb")
    g["fernbedienung_druecken"] = [(dict(), 0, 1), (p, 4, 3), (dict(p, nah=dict(p["nah"], tdy=1)), 1, 2), (p, 1, 2),
                                   (dict(), 4, 1)]
    p = dict(nah=arm((212, 101), teil=GOLD), auge="unten", neig=2)
    g["goldene_fernbedienung"] = [(dict(), 0, 1), (p, 4, 6), (dict(), 4, 1)]

    def tp(o, u, oz, uz):
        return dict(fern=arm(oz, "fern", teil=o), nah=arm(uz, teil=u), auge="unten", neig=2)
    a = tp(T1O, T1U, (214, 87), (214, 96))
    b = tp(T2O, T2U, (213, 75), (213, 87))
    g["tippen"] = ([(dict(), 0, 2), (a, 5, 2)] + [(b, 2, 2), (a, 2, 2), (b, 2, 3), (a, 2, 2), (b, 2, 2), (a, 2, 3),
                                                  (b, 2, 2), (a, 2, 2)] + [(dict(), 5, 2)])
    h1 = dict(nah=arm((213, 87), teil=HANDY1), auge="unten", neig=3)
    h2 = dict(nah=arm((214, 84), teil=HANDY2), auge="unten", neig=2)
    g["handy"] = [(dict(), 0, 1), (h1, 5, 4), (h2, 3, 6), (h1, 3, 2), (dict(), 5, 2)]
    po = dict(nah=arm((236, 64), teil=PORTAL), auge="halb")
    g["portalgeraet"] = [(dict(), 0, 2), (po, 5, 5), (dict(po, mund="o"), 1, 6), (po, 1, 4), (dict(), 5, 2)]
    # nur Käsemann (eigene Gesten): erklären mit offener Hand, dann Zeigefinger; Heldenpose Hände in die Hüften
    e1 = dict(nah=arm((226, 82), teil=OFFEN), mund="o")
    e2 = dict(nah=arm((222, 74), teil=FINGER), auge="halb")
    g["erklaeren"] = [(dict(), 0, 2), (e1, 4, 5), (e2, 3, 6), (dict(), 4, 1)]
    return g


GESTEN = _gesten()
NUR_KAESEMANN = ["erklaeren"]
VON_MAIN = ["heldenpose"]   # Fable-Review 23.12. (R6-PR-408): die Fassung auf main liest sich besser


# --- Kleidung wie im Stand (Gesten außerhalb des Baukastens) ----------------------------------------------------
UMRISS, DUNKEL, JEANS, AUFSCHLAG = (24, 20, 37), (38, 43, 68), (18, 78, 137), (90, 105, 136)
HAUT, ROT, PULLI = (232, 183, 150), (228, 59, 68), (58, 68, 102)
NORMAL = ["fernbedienung_schuetteln", "hinknien_dose"]


def _farbe(c, f):
    return (c[..., 3] > 0) & (c[..., :3] == f).all(-1)


def _schuhe(c):
    """Schuhe: Rot in den untersten 30 Zeilen mit allem, was direkt daran hängt (Sohle, Schnürung)."""
    m = c[..., 3] > 0
    if not m.any():
        return []
    rot = _farbe(c, ROT)
    rot[:np.nonzero(m.any(1))[0].max() - 30] = False
    lab, n = ndimage.label(ndimage.binary_dilation(rot, iterations=2) & m, structure=np.ones((3, 3)))
    return [lab == k for k in range(1, n + 1) if ((lab == k) & rot).sum() >= 12]


def kleidung(c):
    """Sohle hell mit Umrisslinien wie im Stand, Aufschlag (Umriss, Hellblau, Umriss) über jedem Schuh."""
    c = c.copy()
    m = c[..., 3] > 0
    for z in _schuhe(c):
        ys, xs = np.nonzero(z)
        box = np.zeros(m.shape, bool)
        box[ys.min():ys.max() + 3, xs.min() - 3:xs.max() + 4] = True
        sch = box & m
        for alt, neu in ((AUFSCHLAG, HAUT), ((255, 255, 255), HAUT), ((200, 200, 210), HAUT), (DUNKEL, UMRISS),
                         (PULLI, UMRISS)):
            c[sch & _farbe(c, alt)] = (*neu, 255)
        rot = z & _farbe(c, ROT)
        oben = np.nonzero(rot.any(1))[0].min()
        xr = np.nonzero(rot.any(0))[0]
        for dy in range(1, 6):
            y = oben - dy
            if y < 0 or (_farbe(c, JEANS)[y] | _farbe(c, AUFSCHLAG)[y])[max(0, xr.min() - 4):xr.max() + 1].any():
                break
        unten = oben - dy
        sp = np.zeros(m.shape[1], bool)
        sp[max(0, xr.min() - 6):xr.max() + 1] = True
        band = slice(max(0, unten - 6), unten + 1)
        reg = np.zeros(m.shape, bool)
        reg[band] = True
        reg &= sp[None, :]
        jeans = reg & (_farbe(c, JEANS) | _farbe(c, (13, 58, 106)) | _farbe(c, (46, 104, 160)))
        if _farbe(c, AUFSCHLAG)[band][:, sp].sum() >= 12 or jeans.sum() < 8:
            continue
        zeilen = np.nonzero(jeans.any(1))[0]
        for y in zeilen:
            x = np.nonzero(jeans[y])[0]
            c[y, x.min():x.max() + 1] = (*(UMRISS if y in (zeilen.min(), zeilen.max()) else AUFSCHLAG), 255)
    return c


# --- Käsemann -------------------------------------------------------------------------------------------------
STAND_HOEHE, NACKEN, LAENGE = 185, 42, 94   # Max steht 185 px hoch, Umhang ab Kopf oben + 42 px, 94 px lang


def umhang_fest(b, welle=0, kopf_oben=None):
    """Wie kaesemann.umhang(), aber Ansatz und Länge in festen Pixeln (Stand) statt in Anteilen der Figurenhöhe;
    endet über dem Boden."""
    m = b[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    if len(ys) == 0:
        return
    oben, unten = ys.min(), ys.max()
    if kopf_oben is not None:
        oben = kopf_oben   # Pixel sitzt auf dem Kopf: Ansatz ab Max' Haar, nicht ab dem Kater
    y0 = oben + NACKEN
    y1 = min(y0 + LAENGE, unten - 6)
    neu = np.zeros(m.shape, bool)
    ueber = np.zeros(m.shape, bool)
    z0 = np.nonzero(m[y0])[0]
    if len(z0) == 0:
        return
    xn = z0.min()
    for y in range(y0, y1 + 1):
        zeile = np.nonzero(m[y])[0]
        if len(zeile) == 0:
            continue
        t = (y - y0) / max(1, y1 - y0)
        linie = int(round(xn - 2 - (12 + welle) * t))
        rueck = zeile.min()
        for x in range(max(0, min(linie, rueck - 2)), rueck + 8):
            if not m[y, x]:
                neu[y, x] = True
        if rueck < xn - 4 and y > y0 + 2:   # gebeugt: Rücken ragt hinter den Nacken, Umhang liegt darauf
            neu[y, rueck:rueck + 4] = True
            ueber[y, rueck:rueck + 4] = True
    if not neu.any():
        return
    b[neu] = (*K.WEISS, 255)
    for y, x in zip(*np.nonzero(neu)):
        if x + 1 < m.shape[1] and m[y, x + 1] and not neu[y, x + 1] and y > y0 + 2:
            b[y, x, :3] = K.WEISS_S
        if ueber[y, x] and x + 1 < m.shape[1] and not ueber[y, x + 1]:
            b[y, x, :3] = K.KONTUR   # Kante zum Pulli
    for y in range(y0 + 3, y1 + 1):
        t = (y - y0) / max(1, y1 - y0)
        x = int(round(xn - 2 - (12 + welle) * t * 0.5)) - 1
        if 0 <= x < m.shape[1] and neu[y, x]:
            b[y, x, :3] = K.WEISS_S
            if t > 0.45 and x - 1 >= 0 and neu[y, x - 1]:
                b[y, x - 1, :3] = K.WEISS_S
    ecke = np.zeros(m.shape, bool)
    z = np.nonzero(neu[y1])[0]
    for k in range(1, 6):
        y = y1 + k
        if y >= m.shape[0] or len(z) == 0:
            break
        xa = int(z.min())
        breite = int(round((z.max() - xa + 1) * (1 - k / 6.0) * 0.7))
        for x in range(xa + (k + 1) // 2, xa + (k + 1) // 2 + breite):
            if 0 <= x < m.shape[1] and not m[y, x]:
                ecke[y, x] = True
    b[ecke] = (*K.WEISS, 255)
    K._umhang_kontur(b, neu | ecke)


AUGE_STAND = (40, 205)   # K.maske() auf idle 0
AUGE = {   # (anim, Bild im Max-Blatt): Auge (y, x) bzw. (y, x vorn, x hinten) von Hand, am Raster abgelesen (23.12.)
    ("hinknien_dose", 1): (57, 223),
    ("hinknien_dose", 2): (62, 227),
    ("hinknien_dose", 3): (94, 218),
    ("hinknien_dose", 4): (44, 213),
    ("hinknien_dose", 5): (56, 227),
    ("kapsel_einsteigen", 1): (83, 227),
    ("fernbedienung_schuetteln", 1): (43, 204, 190),
    ("fernbedienung_schuetteln", 2): (43, 204, 190),
    ("fernbedienung_schuetteln", 3): (43, 204, 190),
    ("fernbedienung_schuetteln", 4): (44, 203, 190),
    ("aufrappeln_pr149", 0): (95, 168),   # Bild im Quellstreifen pl13_max_aufrappeln_pr149.png
    ("aufrappeln_pr149", 1): (100, 182),
    ("aufrappeln_pr149", 2): (112, 198),
    ("aufrappeln_pr149", 3): (96, 222),
    ("aufrappeln_pr149", 4): (86, 236),
    ("aufrappeln_pr149", 5): (84, 240),
    ("aufrappeln_pr149", 6): (84, 240),
    ("aufrappeln_pr149", 7): (84, 240),
    ("aufrappeln_pr149", 8): (84, 240),
}


def auge_puppe(p):
    """Auge der Puppe: wie im Stand, verschoben um Kopfneigung und kdy (max_puppe.bild())."""
    y, x = AUGE_STAND
    return (y + round(p.get("kdy", 0)), x + round(p.get("neig", 0) * (58 - y) / 40))


def kaesemann(c, fest=None, stand_umhang=False, kopf_oben=None):
    if np.array_equal(c, P.S):
        return KS_STAND.copy()   # Bild gleich dem Stand: genau der Käsemann-Stand
    k = c.copy()
    if stand_umhang:   # Baukasten: Rumpf wie im Stand, also Umhang Pixel für Pixel aus dem Käsemann-Stand
        frei = k[..., 3] == 0
        k[UMHANG_STAND & frei] = KS_STAND[UMHANG_STAND & frei]
        umhang_luecke(k)
    else:
        umhang_fest(k, kopf_oben=kopf_oben)
    K.maske(k, c, fest)
    return k


def umhang_luecke(k):
    """Wo im Stand der Arm hing (zwischen Umhang und Hose), ist bei gehobenem Arm ein Loch: mit Umhang füllen
    (Animationsprüfung 24.12.), Schatten am Körper, Kontur unten."""
    loch = (k[..., 3] == 0) & (P.S[..., 3] > 0)
    loch[:56] = False
    umhang = UMHANG_STAND & (k[..., 3] > 0)
    neu = np.zeros_like(loch)
    for y in np.nonzero(loch.any(1))[0]:
        xs = np.nonzero(umhang[y])[0]
        if not len(xs):
            continue
        koerper = np.nonzero((k[y, :, 3] > 0) & ~umhang[y])[0]
        koerper = koerper[koerper > xs.max()]
        if not len(koerper):
            continue
        neu[y, xs.max() + 1:koerper.min()] = loch[y, xs.max() + 1:koerper.min()]
    if not neu.any():
        return
    k[neu] = (*K.WEISS, 255)
    alt_kante = umhang & (k[..., :3] == K.KONTUR).all(-1) & ndimage.binary_dilation(neu, structure=np.ones((3, 3)))
    alt_kante &= ~ndimage.binary_dilation(k[..., 3] == 0, structure=np.ones((3, 3)))   # Außenkante bleibt
    k[alt_kante, :3] = K.WEISS
    for y, x in zip(*np.nonzero(neu)):
        if x + 1 < W and k[y, x + 1, 3] > 0 and not neu[y, x + 1] and not umhang[y, x + 1]:
            k[y, x, :3] = K.WEISS_S
        if y + 1 < H and k[y + 1, x, 3] == 0:
            k[y, x, :3] = K.KONTUR


KS_STAND = np.array(P.bilder(*P.lade("max_kaesemann"), "idle")[0])
UMHANG_STAND = (KS_STAND[..., 3] > 0) & (P.S[..., 3] == 0)
UMHANG_STAND[:56] = False   # darüber nur das Maskenband am Hinterkopf


AUFRAPPELN = R / "tools/nacharbeit/quellen/stufe_c/pl13_max_aufrappeln_pr149.png"   # aufrappeln aus PR 149
AUFRAPPELN_K = R / "tools/nacharbeit/quellen/stufe_c/pl13_kaesemann_aufrappeln_pr149.png"
# (Stand 03a2d424, Animationsprüfung 24.12.: die Fassung aus 149 gilt), Max und Käsemann unverändert übernommen


def aufrappeln_kaesemann():
    st = np.asarray(Image.open(AUFRAPPELN).convert("RGBA"))
    zellen = []
    for i in range(st.shape[1] // W):
        c = st[:, i * W:(i + 1) * W].copy()
        haar = np.nonzero(((c[..., :3] == P.F["h"]).all(-1) & (c[..., 3] > 0)).any(1))[0]
        zellen.append(kaesemann(c, AUGE.get(("aufrappeln_pr149", i)), kopf_oben=int(haar.min())))
    return zellen


HOCKE = R / "tools/nacharbeit/quellen/stufe_c/pl13_max_hocke_runde4.png"
HOCKE_TAKTE = [2, 1, 1, 1, 1, 2]   # je 80 ms
# Fable-Review 23.12. (R6-PR-406, 402): kapsel_ein-/aussteigen waren im alten Strich (Frontansicht, großer Kopf) mit
# Krallenhänden. Neu: die ersten sechs Bilder von hinknien_dose aus Max-Baukasten Runde 4 (Stand → Hocke, aus dem
# Stand aufgebaut, Hände von PixelLab gezeichnet; /mnt/project-files/max-baukasten-probe-2026-12-23/runde-4).
# Einsteigen: Stand → Hocke, die Hocke bleibt stehen (GESTE_HALTEN), dann übernimmt das Kapselbild.
# Aussteigen: dieselben Bilder rückwärts, Hocke → Stand.


def auge_weiss(c):
    """Auge = weiße Pixel im Gesicht (obere 50 Zeilen der Figur); None, wenn keines zu sehen ist."""
    m = c[..., 3] > 0
    oben = np.nonzero(m.any(1))[0].min()
    w = m & (c[..., :3] == 255).all(-1)
    w[:oben] = False
    w[oben + 50:] = False
    p = np.argwhere(w)
    if not len(p):
        return None
    return tuple(int(round(v)) for v in p.mean(0))


def dose_weg(c):
    """Blaue Punkte an den Fingern (Rest der Dose aus hinknien_dose, Animationsprüfung 24.12.): Jeansblau rechts der
    Knie, wo nur die Hände liegen, wird Haut (zwischen Hautpixeln) oder Umriss."""
    jeans = (c[..., :3] == JEANS).all(-1) & (c[..., 3] > 0)
    jeans[:, :238] = False
    jeans[:170] = False
    haut = (c[..., :3] == HAUT).all(-1)
    for y, x in zip(*np.nonzero(jeans)):
        n = sum(haut[y + dy, x + dx] for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)))
        c[y, x, :3] = HAUT if n >= 2 else UMRISS
    return c


def kapsel():
    st = np.asarray(Image.open(HOCKE).convert("RGBA"))
    bilder = [dose_weg(st[:, i * W:(i + 1) * W].copy()) for i in range(st.shape[1] // W)]
    ein = [i for i, n in enumerate(HOCKE_TAKTE) for _ in range(n)] + [len(bilder) - 1] * 4
    aus = [len(bilder) - 1] * 3 + [i for i, n in reversed(list(enumerate(HOCKE_TAKTE))) for _ in range(n)]
    return bilder, ein, aus


def von_main(b, an):
    """Geste genau wie in BASIS (main vor P13)."""
    import io
    d = json.loads(_git(f"game/daten/figuren/{b.fid}.json"))
    im = Image.open(io.BytesIO(_git(f"game/grafik/figuren/{b.fid}.png"))).convert("RGBA")
    a = d["animationen"][an]
    zellen = [np.array(c) for c in P.bilder(d, im, an)]
    ersetzen(b, an, zellen, a.get("folge", range(a["bilder"])), a["ms"])
    if "folge" not in a:
        b.anim(an).pop("folge")


# --- Bögen schreiben ------------------------------------------------------------------------------------------
class Bogen(sc.Bogen):
    def __init__(self, fid):
        self.fid = fid
        self.d = json.loads((R / "game/daten/figuren" / f"{fid}.json").read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.im = np.asarray(Image.open(R / "game/grafik/figuren" / f"{fid}.png").convert("RGBA")).copy()
        self.orig = self.im.copy()
        self.sp = self.d.get("spalten", self.im.shape[1] // self.W)


def ersetzen(b, an, zellen, folge, ms):
    a = b.anim(an)
    for i in range(a["bilder"]):
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = 0
    sc.anhaengen(b, an, zellen)
    a["folge"] = list(folge)
    a["ms"] = ms


def baukasten(an):
    posen = spiel(GESTEN[an])
    zellen, folge, auge = [], [], []
    for p in posen:
        c = geste(p)
        if not zellen or not np.array_equal(zellen[-1], c):
            zellen.append(c)
            auge.append(auge_puppe(p))
        folge.append(len(zellen) - 1)
    return zellen, folge, auge


def main(nur=None):
    mx, ks = Bogen("max"), Bogen("max_kaesemann")
    for an in GESTEN:
        if nur and an not in nur:
            continue
        zellen, folge, auge = baukasten(an)
        assert all(np.array_equal(c[165:], P.S[165:]) for c in zellen), an   # Unterschenkel und Schuhe wie im Stand (darüber darf die Hand am Bein liegen)
        if an not in NUR_KAESEMANN:
            ersetzen(mx, an, zellen, folge, MS)
        ersetzen(ks, an, [kaesemann(c, AUGE.get((an, i)) or auge[i], True) for i, c in enumerate(zellen)], folge, MS)
        print(f"{an}: {len(zellen)} Bilder, {len(folge) * MS} ms")
    for an in NORMAL:
        if nur and an not in nur:
            continue
        a = mx.anim(an)
        zellen = [kleidung(mx.get(an, i)) for i in range(a["bilder"])]
        for i, c in enumerate(zellen):
            mx.put(an, i, c)
        ka = ks.anim(an)
        assert ka["bilder"] == a["bilder"], an
        anzahl = G13.basis_anim("max", an)["bilder"]
        posen = zellen[:anzahl]
        for i, c in enumerate(zellen):
            fest = AUGE.get((an, i)) or K.AUGE_FEST.get((an, i)) or G13.AUGE.get((an, i))
            if fest is None and i >= anzahl:
                fest = G13.auge_wie_pose(c, posen)
            ks.put(an, i, kaesemann(c, fest))
        ka["folge"] = list(a.get("folge", range(a["bilder"])))
        print(f"{an}: Kleidung in {len(zellen)} Bildern")
    for an in VON_MAIN:
        if not nur or an in nur:
            von_main(ks, an)
            print(f"max_kaesemann {an}: wie auf main")
    if not nur or "kapsel_einsteigen" in nur or "kapsel_aussteigen" in nur:
        bilder, ein, aus = kapsel()
        ks_bilder = [kaesemann(c, auge_weiss(c)) for c in bilder]
        for an, folge in (("kapsel_einsteigen", ein), ("kapsel_aussteigen", aus)):
            ersetzen(mx, an, bilder, folge, MS)
            ersetzen(ks, an, ks_bilder, folge, MS)
            print(f"{an}: {len(bilder)} Bilder aus der Hocke (Runde 4), {len(folge) * MS} ms")
    if not nur or "aufrappeln" in nur:
        st = np.asarray(Image.open(AUFRAPPELN).convert("RGBA"))
        ersetzen(mx, "aufrappeln", [st[:, i * W:(i + 1) * W] for i in range(st.shape[1] // W)], range(st.shape[1] // W),
                 110)   # wie in PR 149, damit Max und Käsemann gleich sind (kaesemann_pruefen vergleicht Bild für Bild)
        sk = np.asarray(Image.open(AUFRAPPELN_K).convert("RGBA"))
        zellen = [sk[:, i * W:(i + 1) * W] for i in range(sk.shape[1] // W)]
        ersetzen(ks, "aufrappeln", zellen, range(len(zellen)), 110)
        for b in (mx, ks):
            b.anim("aufrappeln").pop("folge")   # JSON-Eintrag wie in PR 149 (ohne folge)
        print(f"aufrappeln: {len(zellen)} Bilder aus PR 149 (Max und Käsemann)")
    mx.speichern()
    ks.speichern()


if __name__ == "__main__":
    main(sys.argv[1:] or None)
