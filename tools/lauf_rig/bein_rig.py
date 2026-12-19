"""Lauf-Rig (Bein-Rig Fassung 2) aus dem gemalten Sprite: Beine als Kapseln nach den Winkeln eines 3D-Clips.

Zusammengeführt am 2.12.2026 (AP-00, Review 21.11., WF-15) aus E:/Claude/Spiele-Basis/assets/max/quelle/3d/skripte/bein_rig2.py
und den Figuren-Kopien bein_rig2_<id>.py (Gollo, Goblin 2, Moderwort, Waldemar, Fährmann, Hermes, Archimedes).
Alle Erweiterungen der Kopien sind hier Schalter in der Konfiguration; ohne Schalter rechnet das Skript wie
bein_rig2.py. Vorgeführt: Max, Humbert, Rotkäppchen und Fährmann ergeben das Sheet im Spiel pixelgleich.

Unterschied zu Fassung 1: Die Beine werden nicht als ausgeschnittene Rechtecke gedreht (die enthielten oft Reste
des anderen Beins oder des Saums, daher "vier Beine"), sondern jedes Bein wird als eigene Kapsel gezeichnet:
- Ober- und Unterschenkel tasten nur Beinfarben aus dem Sprite ab (bein_farben), entlang der Beinachse;
- der Schuh behält nur Schuhfarben (schuh_farben);
- jedes Bein bekommt eine geschlossene Kontur in der Umrissfarbe, das ferne Bein ist dunkler und liegt dahinter;
- am Rumpf werden die Schnittkanten (wo Beine entfernt wurden) mit der Umrissfarbe geschlossen,
  eingeschlossene Löcher im Rumpf werden gefüllt.
Prüfung je Bild in pruefung.txt: Beinreste, Löcher, Beinzahl, Fußwechsel, Schnittkante, Bildrand. Die Prüfung auf
einem fertigen Sheet (ohne Konfiguration) macht tools/lauf_rig/beine_pruefen.py.

Aufruf:  python3 tools/lauf_rig/bein_rig.py <ordner>/konfig.json [ausgabe_praefix]
Ausgabe neben der Konfiguration: <praefix>.png (Streifen), .gif, _bogen.png (Kontaktbogen), pruefung.txt.

Konfiguration (Pfade relativ zur Konfiguration), Beispiele unter tools/lauf_rig/figuren/<id>/konfig.json:
  "stand", "winkel" (Winkeldatei aus winkel_arme.py), "zyklus": [a0, a1], "bilder": 8, "ms",
  "huefte": [x, y], "huefte_fern_dx", "ober"/"unter": {"zeilen", "spalten", "laenge"} oder
  {"achse": [[x0,y0],[x1,y1]], "breite"} für schräge Teile, "schuh": {"zeilen", "spalten", "gelenk"},
  "rumpf_bis", "loeschen", "beinfarbe"/"beinzone", "behalten", "behalten_ohne_bein", "gesaess",
  "hinter_beinen", "kante_schliessen", "bein_farben", "schuh_farben", "ober_farben", "unter_farben",
  "umriss", "dicke_ober", "dicke_unter", "dicke_saum", "schuh_vorn", "fern_dunkel", "rand", "fuss_faktor", "zentrieren",
  "ausschlag", "symmetrisch", "schwingen",
  aus den Figuren-Kopien: "rumpf_bild" (vorbereitetes Körperbild), "bein_bild" (Textur für Schenkel und Schuh),
  "farbe_loeschen" {"zone", "farben"}, "bein_loeschen" {"zone", "farben", "umriss", "kleid"},
  "bob": "huefte" (Körper wippt mit der Hüfthöhe aus dem Clip, "bob_faktor"),
  "alte_loecher_fuellen": true (auch Lücken füllen, die schon das Stand-Sprite hat; Verhalten der älteren Kopien).
  Seit 13.12. (Nr 1352): "abrollen": true setzt den Standfuß flach auf den Boden (Knöchelhöhe statt tiefstem
    Pixel) und dreht einen Schuh nur so weit, dass Spitze oder Ferse nicht unter den Boden geraten.
  "bein_vor": Bogenmaß, dreht Ober- und Unterschenkel im ganzen Zyklus nach vorn.
  "knie_strecken": 0..1, streckt das Knie des vorderen Beins (Fuß setzt vor der Hüfte auf).
  "knie_schwung": Bogenmaß, zusätzliche Kniebeuge des Schwungbeins (freier Fuß hebt ab).
  Seit 03.12. (Oma und Mutter wirkten steif, Schuhe passten nicht):
  "schuh_muster": {"zeilen": ["..MMD..", …], "farben": {"M": [r, g, b], …}, "gelenk": [x, y]} zeichnet den Schuh
    als Seitenansicht aus einem Muster (Spitze nach rechts) statt ihn aus dem Stand zu schneiden, wenn der Stand die
    Füße schräg oder übereinander zeigt;
  "arm": {"zone": [y0, y1, x0, x1], "farben": […] oder weglassen (alles in der Zone), "fuellen": […],
    "fuellen_bis": y (optional), "faktor": f} lässt Unterarm und Hand mit dem Armwinkel des Clips ("nah_arm") pendeln: die Zone wird ab ihrer
    Oberkante geschert (unten am weitesten), frei werdende Pixel bekommen die nächste "fuellen"-Farbe.
Schrittweite: schritt_px in der Ausgabe von pruefung.txt (Strecke des Standfußes je Zyklus) für AP-03.
"""
import json, math, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

k = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
basis = Path(sys.argv[1]).parent
praefix = sys.argv[2] if len(sys.argv) > 2 else Path(k["ziel"]).stem
st = np.array(Image.open(basis / k["stand"]).convert("RGBA"))
bb = np.array(Image.open(basis / k["bein_bild"]).convert("RGBA")) if "bein_bild" in k else st
H, W = st.shape[:2]
daten = json.load(open(basis / k["winkel"]))
a0, a1 = k["zyklus"]; n = k.get("bilder", 8)
UM = tuple(k["umriss"])
KREUZ = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)

ff = k.get("fuss_faktor", 1.0)
gesamt = np.mean([e[x][0] for e in daten[a0:a1] for x in ("nah", "fern")])
versatz = {s_: (np.mean([e[s_][0] for e in daten[a0:a1]]) - (0.0 if k.get("zentrieren") == "voll" else gesamt))
           if k.get("zentrieren") else 0.0 for s_ in ("nah", "fern")}
for s_ in ("nah", "fern"):
    ref = max(e[s_][2] for e in daten[a0:a1 + 1])
    mo = versatz[s_]
    for e in daten:
        e[s_] = [e[s_][0] - mo, e[s_][1] - mo, min(0.0, e[s_][2] - ref) * ff]
_vor = k.get("bein_vor", 0.0)              # ganzes Bein um diesen Winkel nach vorn drehen (Bogenmaß, Nr 1187)
if _vor:
    for e in daten:
        for s_ in ("nah", "fern"):
            e[s_] = [e[s_][0] + _vor, e[s_][1] + _vor, e[s_][2]]


def wert(t):
    i = int(math.floor(t)); f = t - i
    e0, e1 = daten[i], daten[min(i + 1, len(daten) - 1)]
    amp = k.get("ausschlag", 1.0)
    out = {s: [(e0[s][j] * (1 - f) + e1[s][j] * f) * amp for j in range(3)] for s in ("nah", "fern")}
    if k.get("symmetrisch") and not getattr(wert, "_innen", False):
        # fernes Bein = nahes Bein eine halbe Periode später (beide Füße wechseln sicher vorne und hinten)
        t2 = t + (a1 - a0) / 2
        if t2 >= a1:
            t2 -= (a1 - a0)
        wert._innen = True
        out["fern"] = wert(t2)["nah"]
        wert._innen = False
    return out


def fuss_x(t):
    w_ = wert(t)
    return {s_: math.sin(w_[s_][0]) * k["ober"]["laenge"] + math.sin(w_[s_][1]) * k["unter"]["laenge"] for s_ in ("nah", "fern")}


def knie_beugen(t, w_):
    """"knie_schwung" (Bogenmaß): das Schwungbein (Fuß wandert nach vorn) beugt das Knie zusätzlich, je schneller
    der Fuß nach vorn wandert, desto mehr; so hebt der freie Fuß sichtbar ab (Nr 1352)."""
    st_ = k.get("knie_strecken")         # Bein vorn (Oberschenkel nach vorn): Unterschenkel zum Oberschenkel hin
    if st_:                              # strecken, damit der Fuß vor der Hüfte aufsetzt (Nr 1187)
        om = getattr(knie_beugen, "_om", None)
        if om is None:
            om = knie_beugen._om = max(max(wert(tt)[s_][0] for s_ in ("nah", "fern")) for tt in np.linspace(a0, a1, 64))
        for s_ in ("nah", "fern"):
            o_, u_, f_ = w_[s_]
            q = st_ * max(0.0, o_) / om if om > 0 else 0.0
            if u_ < o_:
                w_[s_] = [o_, u_ + q * (o_ - u_), f_]
    ks = k.get("knie_schwung")
    if not ks:
        return w_
    d_ = 0.5
    v = {s_: fuss_x(min(t + d_, a1))[s_] - fuss_x(max(t - d_, a0))[s_] for s_ in ("nah", "fern")}
    vmax = getattr(knie_beugen, "_vmax", None)
    if vmax is None:
        vmax = max(max(fuss_x(min(tt + d_, a1))[s_] - fuss_x(max(tt - d_, a0))[s_] for s_ in ("nah", "fern"))
                   for tt in np.linspace(a0, a1, 64))
        knie_beugen._vmax = vmax
    for s_ in ("nah", "fern"):
        q = max(0.0, v[s_] / vmax) if vmax > 0 else 0.0
        o_, u_, f_ = w_[s_]
        w_[s_] = [o_, u_ - ks * q, f_]
    return w_


def farbmaske(img, farben, tol=10):
    m = np.zeros(img.shape[:2], bool)
    for fb in farben:
        m |= (np.abs(img[..., :3].astype(int) - np.array(fb)).sum(-1) <= tol)
    return m & (img[..., 3] > 0)


BF = k["bein_farben"]; SF = k["schuh_farben"]


class Streifen:
    """Textur eines Beinteils: je Zeile die Beinfarben-Pixel und ihre Mitte; Abtasten entlang der Achse."""
    def __init__(self, teil, farben):
        if "achse" in teil:                    # schräges Stück: entlang der Achse senkrecht stellen
            (ax, ay), (bx, by) = teil["achse"]; breite = teil["breite"]
            L = int(round(math.hypot(bx - ax, by - ay))); ux, uy = (bx - ax) / L, (by - ay) / L
            px_, py_ = uy, -ux
            t = np.zeros((L + 1, breite, 4), np.uint8)
            for r_ in range(L + 1):
                for c_ in range(breite):
                    o_ = c_ - (breite - 1) / 2
                    x_ = int(round(ax + ux * r_ - px_ * o_)); y_ = int(round(ay + uy * r_ - py_ * o_))
                    if 0 <= x_ < W and 0 <= y_ < H:
                        t[r_, c_] = bb[y_, x_]
        else:
            y0, y1 = teil["zeilen"]; x0, x1 = teil["spalten"]
            t = bb[y0:y1, x0:x1]
        m = farbmaske(t, farben)
        self.zeilen = []
        haeufig = {}
        for y in range(t.shape[0]):
            xs = np.nonzero(m[y])[0]
            if len(xs) == 0:
                continue
            self.zeilen.append((t[y], m[y], xs.mean()))
            for x in xs:
                c = tuple(t[y, x, :3]); haeufig[c] = haeufig.get(c, 0) + 1
        self.grund = max(haeufig, key=haeufig.get)

    def farbe(self, u, s):
        row, m, mitte = self.zeilen[min(len(self.zeilen) - 1, max(0, int(round(u * (len(self.zeilen) - 1)))))]
        x = int(round(mitte + s))
        # zur Mitte hin die nächste gültige Beinfarbe suchen
        schritt = -1 if s > 0 else 1
        for _ in range(len(m)):
            if 0 <= x < len(m) and m[x]:
                return row[x, :3]
            x += schritt
            if not (0 <= x < len(m)):
                break
        return np.array(self.grund)


OB = k["ober"]; UN = k["unter"]; SC = k["schuh"]
T_OBER = Streifen(OB, k.get("ober_farben", BF))
T_UNTER = Streifen(UN, k.get("unter_farben", BF))
if "schuh_muster" in k:
    _mu = k["schuh_muster"]
    schuh_roh = np.zeros((len(_mu["zeilen"]), max(len(z) for z in _mu["zeilen"]), 4), np.uint8)
    for _y, _z in enumerate(_mu["zeilen"]):
        for _x, _c in enumerate(_z):
            if _c in _mu["farben"]:
                schuh_roh[_y, _x] = (*_mu["farben"][_c], 255)
    SG = tuple(_mu["gelenk"])
else:
    schuh_roh = bb[SC["zeilen"][0]:SC["zeilen"][1], SC["spalten"][0]:SC["spalten"][1]].copy()
    _sm = farbmaske(schuh_roh, SF)
    _sm = ndimage.binary_fill_holes(_sm)          # Muster im Schuh (andere Farben, ganz umschlossen) bleibt
    schuh_roh[~_sm] = 0
    SG = (SC["gelenk"][0] - SC["spalten"][0], SC["gelenk"][1] - SC["zeilen"][0])

# ---------- Rumpf ----------
rumpf = np.array(Image.open(basis / k["rumpf_bild"]).convert("RGBA")) if "rumpf_bild" in k else st.copy()
rumpf[k["rumpf_bis"]:] = 0
if "farbe_loeschen" in k:
    _y0, _y1, _x0, _x1 = k["farbe_loeschen"]["zone"]
    _m = np.zeros((H, W), bool)
    _m[_y0:_y1, _x0:_x1] = farbmaske(rumpf[_y0:_y1, _x0:_x1], k["farbe_loeschen"]["farben"], 8)
    rumpf[_m] = 0
for y0, y1, x0, x1 in k.get("loeschen", []):
    rumpf[y0:y1, x0:x1] = 0
if "beinfarbe" in k:
    fb = np.array(k["beinfarbe"]); y0, y1 = k["beinzone"]
    for y in range(y0, y1):
        xs = np.nonzero((np.abs(rumpf[y, :, :3].astype(int) - fb).sum(1) < 8) & (rumpf[y, :, 3] > 0))[0]
        if len(xs):
            rumpf[y, xs.min():] = 0
# "bein_loeschen": in einer Zone alle Pixel in Beinfarben löschen, dazu Umrisspixel ohne Kleid-Nachbarn
if "bein_loeschen" in k:
    bl = k["bein_loeschen"]; y0, y1, x0, x1 = bl["zone"]
    def nah_an(px, farben):
        return any((np.abs(px[..., :3].astype(int) - np.array(f)).sum(-1) < 8).any() for f in farben)
    m = np.zeros(rumpf.shape[:2], bool)
    for f in bl["farben"]:
        m[y0:y1, x0:x1] |= (np.abs(rumpf[y0:y1, x0:x1, :3].astype(int) - np.array(f)).sum(2) < 8) & (rumpf[y0:y1, x0:x1, 3] > 0)
    um = np.zeros_like(m)
    for y in range(y0, y1):
        for x in range(x0, x1):
            if rumpf[y, x, 3] and (np.abs(rumpf[y, x, :3].astype(int) - np.array(bl["umriss"])).sum() < 8):
                fenster = rumpf[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
                if not nah_an(fenster[fenster[..., 3] > 0], bl["kleid"]):
                    um[y, x] = True
    rumpf[m | um] = 0
for y0, y1, x0, x1 in k.get("behalten", []):
    rumpf[y0:y1, x0:x1] = st[y0:y1, x0:x1]
for y0, y1, x0, x1 in k.get("behalten_ohne_bein", []):   # wie behalten, aber Beinfarben weglassen
    blk = st[y0:y1, x0:x1].copy(); blk[farbmaske(blk, BF)] = 0
    rumpf[y0:y1, x0:x1] = np.where(blk[..., 3:4] > 0, blk, rumpf[y0:y1, x0:x1])
if "gesaess" in k:     # rundes Gesäß: in der Zone nur Pixel innerhalb der Ellipse behalten
    gs = k["gesaess"]; y0, y1, x0, x1 = gs["zone"]; (mx, my), (rx, ry) = gs["mitte"], gs["radien"]
    yy, xx = np.mgrid[y0:y1, x0:x1]
    aussen = ((xx - mx) / rx) ** 2 + ((yy - my) / ry) ** 2 > 1
    blk = rumpf[y0:y1, x0:x1]; blk[aussen] = 0
entfernt = (st[..., 3] > 0) & (rumpf[..., 3] == 0)
hinten = np.zeros_like(rumpf)
if "hinter_beinen" in k:
    y0, y1, x0, x1 = k["hinter_beinen"]["zone"]
    m = np.zeros((H, W), bool)
    m[y0:y1, x0:x1] = farbmaske(rumpf[y0:y1, x0:x1], k["hinter_beinen"]["farben"], 8)
    hinten[m] = rumpf[m]; rumpf[m] = 0
# Schnittkanten schließen: Rumpfpixel, die an entfernte Pixel grenzen, bekommen die Umrissfarbe
rm = rumpf[..., 3] > 0
kante = rm & ndimage.binary_dilation(entfernt, KREUZ)
for y0, y1, x0, x1 in k.get("behalten", []) + k.get("behalten_ohne_bein", []):
    kante[max(0, y0 - 1):y1 + 1, max(0, x0 - 1):x1 + 1] = False   # keine Kastenkontur um behaltene Stücke
if k.get("kante_schliessen", True):
    rumpf[kante, :3] = UM
# Löcher im Rumpf füllen (eingeschlossene transparente Pixel) mit der Farbe des nächsten Nachbarn
rm = rumpf[..., 3] > 0
sa = st[..., 3] > 0
alt_loecher = ndimage.binary_fill_holes(sa) & ~sa          # Lücken, die schon das Sprite hat (Arm/Stab), bleiben
loecher = ndimage.binary_fill_holes(rm) & ~rm & ~(hinten[..., 3] > 0)
if not k.get("alte_loecher_fuellen"):
    loecher &= ~alt_loecher
n_loch = int(loecher.sum())
if n_loch:
    _, (iy, ix) = ndimage.distance_transform_edt(~rm, return_indices=True)
    rumpf[loecher] = rumpf[iy[loecher], ix[loecher]]
reste = int((farbmaske(rumpf, BF) & (np.arange(H)[:, None] >= k.get("pruef_ab", k["huefte"][1]))).sum())

# Armschwung: Maske der pendelnden Teile und Füllfarbe für frei werdende Pixel
if "arm" in k:
    AR = k["arm"]; _y0, _y1, _x0, _x1 = AR["zone"]
    ARM_M = np.zeros((H, W), bool)
    _z = rumpf[_y0:_y1, _x0:_x1]
    if AR.get("farben"):
        _m = ndimage.binary_dilation(farbmaske(_z, AR["farben"]), np.ones((3, 3), bool)) & (_z[..., 3] > 0)
    else:
        _m = _z[..., 3] > 0
    ARM_M[_y0:_y1, _x0:_x1] = _m
    ARM_FUELL = None
    if AR.get("fuellen"):
        _q = farbmaske(rumpf, AR["fuellen"]) & ~ARM_M
        _, (_iy, _ix) = ndimage.distance_transform_edt(~_q, return_indices=True)
        ARM_FUELL = rumpf[_iy, _ix]
    _aw = [e["nah_arm"][0] for e in daten[a0:a1]]
    ARM_MITTE = float(np.mean(_aw))


def arm_schwingen(rumpf_bild, t_):
    """Unterarm und Hand scheren (rumpf_bild ohne Rand, H x W)."""
    ii = int(math.floor(t_)); f_ = t_ - ii
    e0, e1 = daten[ii]["nah_arm"][0], daten[min(ii + 1, len(daten) - 1)]["nah_arm"][0]
    phi = (e0 * (1 - f_) + e1 * f_ - ARM_MITTE) * AR.get("faktor", 0.3)
    out = rumpf_bild.copy()
    if ARM_FUELL is not None:
        out[ARM_M] = ARM_FUELL[ARM_M]
        if "fuellen_bis" in AR:              # darunter liegt nichts (Beine eigene Ebene): durchsichtig
            out[AR["fuellen_bis"]:][ARM_M[AR["fuellen_bis"]:]] = 0
    else:
        out[ARM_M] = 0
    ys, xs = np.nonzero(ARM_M)
    y0 = AR["zone"][0]
    for y, x in zip(ys, xs):
        nx = x + int(round(math.tan(phi) * (y - y0)))
        if 0 <= nx < W:
            out[y, nx] = rumpf_bild[y, x]
    return out


R = k.get("rand", 16)
CW, CH = W + 2 * R, H + 2 * R
YY, XX = np.mgrid[0:CH, 0:CW]


def kapsel(rgba, A, winkel, L, r0, r1, tex, dunkel):
    d = np.array([math.sin(winkel), math.cos(winkel)]); nr = np.array([math.cos(winkel), -math.sin(winkel)])
    vx, vy = XX - A[0], YY - A[1]
    t = vx * d[0] + vy * d[1]; s = vx * nr[0] + vy * nr[1]
    tc = np.clip(t, 0, L)
    r = r0 + (r1 - r0) * tc / max(L, 1)
    innen = np.hypot(t - tc, s) <= r
    ys, xs = np.nonzero(innen)
    for y, x in zip(ys, xs):
        c = tex.farbe(tc[y, x] / max(L, 1), s[y, x])
        rgba[y, x, :3] = (c * dunkel).astype(np.uint8); rgba[y, x, 3] = 255
    return A[0] + d[0] * L, A[1] + d[1] * L


def schuh(rgba, winkel, ziel, dunkel, grund=None):
    if grund is not None:              # "abrollen": Spitze/Ferse nicht unter den Boden drehen, Drehung verkleinern
        for _q in (1.0, 0.8, 0.6, 0.4, 0.2, 0.0):
            if schuh_unten(winkel * _q, ziel) <= grund:
                break
        winkel = winkel * _q
    h, w = schuh_roh.shape[:2]
    gr = int(math.hypot(h, w)) * 2 + 4
    gross = np.zeros((gr, gr, 4), np.uint8)
    ox, oy = gr // 2 - int(SG[0]), gr // 2 - int(SG[1])
    gross[oy:oy + h, ox:ox + w] = schuh_roh
    img = np.array(Image.fromarray(gross).rotate(math.degrees(winkel), resample=Image.NEAREST, center=(gr // 2, gr // 2)))
    x0, y0 = int(round(ziel[0])) - gr // 2, int(round(ziel[1])) - gr // 2
    for yy in range(gr):
        for xx in range(gr):
            if img[yy, xx, 3] and 0 <= y0 + yy < CH and 0 <= x0 + xx < CW:
                rgba[y0 + yy, x0 + xx, :3] = (img[yy, xx, :3] * dunkel).astype(np.uint8)
                rgba[y0 + yy, x0 + xx, 3] = 255


def schuh_unten(winkel, ziel):
    """Unterste Zeile des gedrehten Schuhs (Leinwand), ohne zu zeichnen."""
    ys, xs = np.nonzero(schuh_roh[..., 3] > 0)
    dx, dy = xs - SG[0], ys - SG[1]
    c, s_ = math.cos(winkel), math.sin(winkel)
    return ziel[1] + float((-dx * s_ + dy * c).max())


def knoechel(winkel, hx, hy):
    o, u, f = winkel
    kx, ky = hx + math.sin(o) * OB["laenge"], hy + math.cos(o) * OB["laenge"]
    return kx + math.sin(u) * UN["laenge"], ky + math.cos(u) * UN["laenge"]


def bein(winkel, hx, hy, dunkel, grund=None):
    o, u, f = winkel
    rgba = np.zeros((CH, CW, 4), np.uint8)
    ro = k["dicke_ober"] / 2; ru = k["dicke_unter"] / 2; rs = k.get("dicke_saum", k["dicke_unter"]) / 2
    kx, ky = kapsel(rgba, (hx, hy), o, OB["laenge"], ro, (ro + ru) / 2, T_OBER, dunkel)
    fx = kx + math.sin(u) * UN["laenge"]; fy = ky + math.cos(u) * UN["laenge"]
    if not k.get("schuh_vorn"):
        schuh(rgba, f, (fx, fy), dunkel, grund)
    kapsel(rgba, (kx, ky), u, UN["laenge"], (ro + ru) / 2, rs, T_UNTER, dunkel)
    if k.get("schuh_vorn"):            # Schuh über dem Hosensaum (weite Hose, deren Saumrundung sonst den Schuh deckt)
        schuh(rgba, f, (fx, fy), dunkel, grund)
    m = rgba[..., 3] > 0
    ring = ndimage.binary_dilation(m, KREUZ) & ~m
    rgba[ring] = (*UM, 255)
    return rgba


hx0, hy0 = k["huefte"][0] + R, k["huefte"][1] + R
boden = R + np.nonzero(st[..., 3].any(1))[0].max()
bilder, bericht, fuss_dx, standfuss = [], [], [], []
lagen = []


def zeiten_gleich():
    """"zeit_gleich": true (Nr 1119, 1121, 1122, 1358, 1362): Bildzeitpunkte so wählen, dass der Standfuß (der tiefere
    Fuß, der nach hinten wandert) von Bild zu Bild gleich weit nach hinten kommt. Der Clip verteilt den Rücklauf ungleich (mal 1 px vor,
    mal 10 px zurück); bei gleichmäßiger Fahrt im Spiel rutscht der Fuß dann. Gleiche Bilder, nur andere Zeitpunkte."""
    m = 720
    ts = np.linspace(a0, a1, m + 1)
    fx = {"nah": hx0, "fern": hx0 + k.get("huefte_fern_dx", -3)}
    pos = []
    for t in ts:
        w_ = knie_beugen(t, wert(t))
        pos.append({s_: knoechel(w_[s_], fx[s_], hy0) for s_ in ("nah", "fern")})
    weg = [0.0]
    for j in range(1, len(ts)):
        a, b = pos[j - 1], pos[j]
        st_ = max(("nah", "fern"), key=lambda s_: b[s_][1])
        zu = {s_: a[s_][0] - b[s_][0] for s_ in ("nah", "fern")}
        if abs(b["nah"][1] - b["fern"][1]) < 1.5:    # beide Füße am Boden: der langsamere trägt
            weg.append(weg[-1] + max(0.0, min(zu.values())))
        else:
            weg.append(weg[-1] + max(0.0, zu[st_]))
    weg = np.array(weg)
    return [float(np.interp(weg[-1] * i / n, weg, ts)) for i in range(n)]


T_ = zeiten_gleich() if k.get("zeit_gleich") else [a0 + (a1 - a0) * i / n for i in range(n)]
for i in range(n):
    t_ = T_[i]
    w = knie_beugen(t_, wert(t_))
    grund = None
    if k.get("abrollen"):              # Standfuß flach auf den Boden, Spitze des abrollenden Fußes nicht darunter
        sohle = schuh_unten(0.0, (0.0, 0.0))
        grund = max(knoechel(w[s_], hx0 + (k.get("huefte_fern_dx", -3) if s_ == "fern" else 0), hy0)[1]
                    for s_ in ("nah", "fern")) + sohle
    fern = bein(w["fern"], hx0 + k.get("huefte_fern_dx", -3), hy0, k.get("fern_dunkel", 0.6), grund)
    nah = bein(w["nah"], hx0, hy0, 1.0, grund)
    tief = max(np.nonzero(fern[..., 3].any(1))[0].max(), np.nonzero(nah[..., 3].any(1))[0].max())
    if grund is not None:
        tief = int(round(grund))
    hoehe = 0.0
    if k.get("bob") == "huefte":       # Hüfthöhe aus dem Clip (Feld "hoehe" der Winkeldatei)
        ii = int(math.floor(t_)); f_ = t_ - ii
        hoehe = daten[ii]["hoehe"] * (1 - f_) + daten[min(ii + 1, len(daten) - 1)]["hoehe"] * f_
    lagen.append((fern, nah, tief, hoehe, w))
if k.get("bob") == "huefte":
    hs = [l[3] for l in lagen]
    s_px = (OB["laenge"] + UN["laenge"] + (boden - R - SC["gelenk"][1])) / max(hs) * k.get("bob_faktor", 1.0)
    roh = [-(h_ - max(hs)) * s_px for h_ in hs]
    C_ = min(boden - l[2] - r_ for l, r_ in zip(lagen, roh))
    dys = [int(round(C_ + r_)) for r_ in roh]
else:
    dys = [boden - l[2] for l in lagen]
for i in range(n):
    fern, nah, tief, _, w = lagen[i]
    dy = dys[i]
    hb = np.zeros((CH, CW, 4), np.uint8); hb[R:R + H, R:R + W] = hinten
    r = np.zeros((CH, CW, 4), np.uint8)
    r[R:R + H, R:R + W] = arm_schwingen(rumpf, T_[i]) if "arm" in k else rumpf
    if "schwingen" in k:
        sw = k["schwingen"]; ph = math.sin(2 * math.pi * sw.get("je_zyklus", 2) * i / n + sw.get("phase", 0.0))
        for y in range(R + sw["ab"], R + H):
            off = int(round(ph * sw["px"] * (y - R - sw["ab"]) / max(1, H - sw["ab"])))
            if off:
                r[y] = np.roll(r[y], off, axis=0); hb[y] = np.roll(hb[y], off, axis=0)
    bild = Image.new("RGBA", (CW, CH))
    for ebene in (hb, fern, nah, r):
        bild.alpha_composite(Image.fromarray(ebene), (0, dy))
    if k.get("abrollen"):              # der Rumpf sinkt mit gespreizten Beinen: Saum am Boden abschneiden
        _b = np.array(bild); _b[boden + 2:] = 0; bild = Image.fromarray(_b)
    # Prüfung: sichtbare Beinflächen unterhalb des Rumpfs (zusammenhängende Teile aus nah/fern, die nicht verdeckt sind)
    a = np.array(bild)
    sichtbar = 0
    for ebene in (fern, nah):
        m = np.zeros((CH, CW), bool); m[max(dy, 0):, :] = ebene[:CH - max(dy, 0), :, 3] > 0
        lab, nl = ndimage.label(m & ~(np.roll(r[..., 3] > 0, dy, 0)))
        sichtbar += int(nl > 0)
    bericht.append(f"Bild {i + 1}: sichtbare Beine {sichtbar}")
    _fx = {}
    for _s in ("nah", "fern"):
        _o, _u, _f = w[_s]; _fx[_s] = math.sin(_o) * OB["laenge"] + math.sin(_u) * UN["laenge"]
    fuss_dx.append(_fx["nah"] - _fx["fern"])
    _kn = {_s: knoechel(w[_s], hx0 + (k.get("huefte_fern_dx", -3) if _s == "fern" else 0), hy0) for _s in ("nah", "fern")}
    _st = max(("nah", "fern"), key=lambda _s: _kn[_s][1])
    standfuss.append(f"{_st} {_kn[_st][0] - R:.1f}")
    _a = np.array(bild)[..., 3] > 0
    if _a[0].any() or _a[-1].any() or _a[:, 0].any() or _a[:, -1].any():
        bericht.append(f"Bild {i + 1}: FIGUR AM BILDRAND ABGESCHNITTEN")
    bilder.append(bild)

streifen = Image.new("RGBA", (CW * n, CH))
for i, b in enumerate(bilder):
    streifen.paste(b, (i * CW, 0))
streifen.save(basis / f"{praefix}.png")
g = []
for b in bilder:
    bb = Image.new("RGB", b.size, (120, 90, 60)); bb.paste(b, (0, 0), b)
    g.append(bb.resize((CW * 3, CH * 3), Image.NEAREST))
g[0].save(basis / f"{praefix}.gif", save_all=True, append_images=g[1:], duration=k.get("ms", 90), loop=0)
# Kontaktbogen
z = 3; lu = 12
bogen = Image.new("RGB", ((CW * z + lu) * n + lu, CH * z + 40), (60, 48, 36))
dr = ImageDraw.Draw(bogen)
for i, b in enumerate(g):
    x = lu + i * (CW * z + lu)
    bogen.paste(b, (x, 30)); dr.text((x + 4, 8), str(i + 1), fill=(255, 255, 255))
bogen.save(basis / f"{praefix}_bogen.png")
_mx, _mn = max(fuss_dx), min(fuss_dx)
_sym = _mx > 3 and _mn < -3 and 0.5 <= -_mn / _mx <= 2.0
_kl = 0
for _x in range(kante.shape[1]):
    _run = 0
    for _y in range(kante.shape[0]):
        _run = _run + 1 if kante[_y, _x] else 0
        _kl = max(_kl, _run)
bericht.insert(0, f"Fußwechsel: nah minus fern {_mn:.0f} bis {_mx:.0f} px -> {'symmetrisch' if _sym else 'NICHT SYMMETRISCH'}; "
                  f"längste senkrechte Schnittkante {_kl} px{' -> ZU LANG' if _kl > 10 else ''}")
Path(basis / "pruefung.txt").write_text(
    f"Rumpf: Löcher gefüllt {n_loch}, Beinfarben-Reste unter der Hüfte {reste}, Schnittkante {int(kante.sum())} px\n"
    + "\n".join(bericht) + "\nStandfuß (Knöchel x je Bild): " + " | ".join(standfuss) + "\n", encoding="utf-8")
print(praefix, n, "Bilder", CW, "x", CH, "| Löcher", n_loch, "| Reste", reste)
