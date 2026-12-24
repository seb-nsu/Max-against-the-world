"""GIF-Paket 3 (Liste Nr. 23–33 und 109 aus gif-vorlagen-2026-12-20/liste.md): Bewegungen aus Sebastians
Gemini-Chat-GIFs vom 20.12.2026, mit gif3_quellen.py eingepasst (Quellen g3_<name>.png).

Wird von stufe_c.py geladen. Farben wie im GIF (Palette des ganzen Bogens, kein Umfärben auf den Stand, Lehre aus
Schmidts Gang); hier nur Magenta-Saum schälen, Krümel weg und den Außenrand in der Konturfarbe des Stands.
Nummern nr_93<Listennummer>.
"""
import numpy as np
from pathlib import Path

import gif_einpassen as gif  # noqa: E402
import gemini_einpassen as ge  # noqa: E402
from PIL import Image
from stufe_c import bogen, anhaengen, schieben  # noqa: F401
from stufe_c_welt3 import breiter, x_wie_stand, kopf_x, _schmidt_magenta_rand_weg  # noqa: F401
from gif3_quellen import BREITE


def _bilder(fid, name, nummern, mindest=6, bezug=("idle", 0)):
    b = bogen(fid)
    if name in BREITE and b.W < BREITE[name]:
        breiter(b, BREITE[name])
        _umbrechen(b)
    rf = gif.randfarbe(b.get(*bezug))
    qw = np.asarray(Image.open(ge.ZIEL / f"g3_{name}.png")).shape[1] // 30
    if b.W < qw:
        breiter(b, qw)
        _umbrechen(b)
    q = gif.streifen(f"g3_{name}", qw)
    aus = []
    for i in nummern:
        c = np.zeros((b.H, b.W, 4), np.uint8)            # Quelle schmaler als der (verbreiterte) Bogen: mittig
        pad = (b.W - q[i].shape[1]) // 2
        c[:, pad:pad + q[i].shape[1]] = q[i]
        _schmidt_magenta_rand_weg(c)
        c = gif.kleinteile_weg(c, mindest)
        aus.append(gif.saum(c, rf, np.ones(c.shape[:2], bool)))
    return aus


TEXTUR_MAX = 16384


def _umbrechen(b):
    """Breiter Bogen über der Texturgrenze (16384 px): weniger Spalten, mehr Zeilen; die Bildnummern bleiben."""
    sp = TEXTUR_MAX // b.W
    if b.sp <= sp:
        return
    n = b.sp * (b.im.shape[0] // b.H)
    zellen = [b.im[(k // b.sp) * b.H:(k // b.sp + 1) * b.H, (k % b.sp) * b.W:(k % b.sp + 1) * b.W] for k in range(n)]
    n = min(n, max(v["von"] + v["bilder"] for v in b.d["animationen"].values()))
    neu = np.zeros((-(-n // sp) * b.H, sp * b.W, 4), np.uint8)
    for k in range(n):
        neu[(k // sp) * b.H:(k // sp + 1) * b.H, (k % sp) * b.W:(k % sp + 1) * b.W] = zellen[k]
    b.im, b.orig, b.sp = neu, np.zeros_like(neu), sp
    b.d["spalten"] = sp


def _ersetzen(b, an, neu):
    """Bewegung besteht danach genau aus den neuen Bildern (alte Zellen leer)."""
    a = b.anim(an)
    alt_n = a["bilder"]
    anhaengen(b, an, neu)
    leer = np.zeros_like(neu[0])
    for i in range(alt_n + len(neu)):
        b.put(an, i, neu[i] if i < len(neu) else leer)
    a["bilder"] = len(neu)
    a.pop("folge", None)


# ---------------------------------------------------------------- PixelLab (21.12.2026)

# Paket 3 mit PixelLab (Thread „GIFs einbauen 3 mit PixelLab“): Die GIF-Fassungen sahen nicht nach den gezeichneten
# Figuren aus (Köpfe eingesetzt, Farben umgesetzt, Linien nachgezogen). PixelLab zeichnet jede Bewegung aus dem
# gezeichneten Standbild neu:
# - Weg A (Skelett aus den GIF-Bildern, Pixel aus dem Standbild): 23 Oma, 109 Opa-Gang, 30 Wilma, 25 Ohrfeige
#   (zwei Hälften mit derselben Rig), 26 Hebel (GIF-Bilder 0–14: aufrichten und greifen; oben halten, zurück;
#   davor drei Bilder Weg C aus dem Sitz, sonst sprang der eingerollte Schwanz),
#   33 Ägypter (Beine fest wie im Stand, Arme aus dem GIF; zurück in den Stand rückwärts), 24 Opa-Suchen (in die Knie)
# - Weg C (Anfang und Ende festgehalten): 32 Zappmann vom Stand bis genau ins Bild „sitzen“ (vorher sprang er am
#   Ende ein Stück), 24 Opa tastet auf allen vieren den Boden ab (Schleife aus dem letzten Knie-Bild)
# GIF-Fassung bleibt: 27 Kriechen (PixelLab-Katze kleiner als der Stand, Sebastian 21.12.: so groß wie im Stand),
# 28 Drehbuch, 29 Hoodie (Drehbuch und Hoodie gibt es im Standbild nicht), 31 Ziege (330 px breit, PixelLab
# zeichnet höchstens 256 px).
# Quellen: quellen/stufe_c/pl3_<name>.png, Zellen so groß wie der Bogen, Figur an derselben Stelle wie im Stand.
PIXELLAB = {"oma_walk", "opa_walk", "opa_suchen", "wilma_joggen", "pixel_ohrfeige", "pixel_hebel", "pixel_kriechen",
            "pixel_stibitzen", "pixel_hoodie",
            "zappmann_hinsetzen", "aegypter_zucken"}
# Zellbreite, in der PixelLab gezeichnet hat (Bogenbreite vor dem Paket)
PL_ZELLE = {"oma": 134, "opa": 228, "wonder_wilma": 196, "pixel": 164, "zappmann": 208, "aegypter": 130}


def _pixellab(fid, an, name, ms, folge=None):
    b = bogen(fid)
    w = PL_ZELLE[fid]
    if b.W < w:                                           # Zelle wie im Spielbogen (z. B. Opa 228 für die Hocke)
        breiter(b, w)
        _umbrechen(b)
    aus = []
    for c in gif.streifen(f"pl3_{name}", w):
        z = np.zeros((b.H, b.W, 4), np.uint8)
        pad = (b.W - w) // 2                              # Bogen vorher verbreitert (breiter): mittig wie dort
        z[:, pad:pad + w] = c
        aus.append(z)
    _ersetzen(b, an, aus)
    a = b.anim(an)
    a["ms"] = ms
    if folge is not None:
        a["folge"] = folge


# Linienfarbe des Stands je Figur: Kleidung und Fell sollen ihre Strukturen behalten (Sebastian 20.12. 19:23, gilt
# für alle Pakete: „im alten hat der Pulli klare Strukturen, im neuen Einheitsbrei“)
LINIE = {"oma": (16, 6, 13), "aegypter": (24, 20, 37), "xxl_ziege": (24, 20, 37)}


def _gang(fid, an, name, von, n, ms, tabelle=None):
    b = bogen(fid)
    bilder = _bilder(fid, name, range(von, von + n))
    if tabelle:
        bilder = _farben(bilder, tabelle)
    if fid in LINIE:
        # Oma: nur Jacke und Kleid (dunkle Stoffe), Haut bleibt ohne Striche (sonst Flecken auf den Händen)
        bilder = _linien(bilder, LINIE[fid], mindest=4, hell_max=120 if fid == "oma" else 170)
    _ersetzen(b, an, _kopf_einsetzen(fid, bilder) if fid in KOPF else bilder)
    b.anim(an)["ms"] = ms
    x_wie_stand(b, an)


OMA_TASCHE = (40, 61, 63)
OMA_LINIE = (16, 6, 13)


# Gurt nach Sebastians Skizze (20.12. 19:24): ein Bogen über die Schulter, hinten kurz, vorn senkrecht hinunter zur
# Tasche an der Hüfte. Punkte relativ zur Kopf-Oberkante und zur vordersten Gesichtsspalte (y, x).
OMA_GURT_BOGEN = ((62, -45), (56, -44), (51, -41), (48, -38), (47, -35), (48, -32), (51, -30), (56, -29),
                  (62, -28), (68, -28))


def _linie_punkte(punkte):
    aus = []
    for (y0, x0), (y1, x1) in zip(punkte, punkte[1:]):
        n = max(abs(y1 - y0), abs(x1 - x0), 1)
        for i in range(n + 1):
            aus.append((round(y0 + (y1 - y0) * i / n), round(x0 + (x1 - x0) * i / n)))
    return aus


def _oma_gurt(bilder):
    """Taschengurt über der Strickjacke (Sebastian 20.12. 17:54 und Skizze 19:24): Bogen über die Schulter, vorn
    senkrecht bis zur Oberkante der Tasche unter dem Jackensaum. Gurt in Taschengrün, 1 px Linie rundherum, nur
    über Jacke, Kleid und Hintergrund, nie über Haut oder Haare."""
    from scipy import ndimage
    aus = []
    for i, c in enumerate(bilder):
        c = c.copy()
        top, vorn = _kopf_lage(c, 20)
        f = c[..., :3].astype(int)
        a = c[..., 3] > 0
        stoff = a & (((f[..., 0] > f[..., 1] + 15) & (f[..., 2] > f[..., 1] + 10) & (f[..., 0] < 150))
                     | ((f[..., 1] > f[..., 0] + 15) & (f[..., 1] < 120)))
        jacke = stoff & (f[..., 0] > f[..., 1] + 15)
        pkt = [(top + dy, vorn + dx) for dy, dx in OMA_GURT_BOGEN]
        y, x = pkt[-1]
        # Vorn hinunter zur Tasche und mit dem Schritt leicht pendelnd (Sebastian 21.12.: nicht steif). Die Tasche im
        # GIF ist zu unruhig erkannt (Rockschatten in derselben Farbe), darum eine gleichmäßige Pendelbewegung:
        # ein Hin und Her je Doppelschritt, ±4 px, das untere Ende 36 px unter dem Bogenende.
        pend = round(4 * np.sin(2 * np.pi * i / len(bilder)))
        pkt.append((y + 18, x - 2 + pend // 2))
        pkt.append((y + 36, x - 5 + pend))
        gurt = np.zeros(a.shape, bool)
        for yy, xx in _linie_punkte(pkt):
            if 0 <= yy < c.shape[0] and 0 <= xx < c.shape[1]:
                gurt[yy, xx] = True
        gurt |= np.roll(gurt, 1, axis=1)                 # 2 px breit
        rand = ndimage.binary_dilation(gurt) & ~gurt
        frei = stoff | ~a                                # über Stoff und über dem Hintergrund (Bogen über der Schulter)
        c[rand & frei, :3] = OMA_LINIE
        c[rand & ~a, 3] = 255
        c[gurt & frei, :3] = OMA_TASCHE
        c[gurt & ~a, 3] = 255
        aus.append(c)
    return aus


OMA_STAND_ANIM = ("idle", "reden_pose", "talk", "ruhe_gemalt")


def _oma_stand_mit_tasche():
    """Stand mit derselben Tasche wie der neue Gang (sonst sprang der Arm Stand→Gang; Koordinator 22.12., bis zum
    Merge zurücknehmbar). Grundbild = Ausgangsbild des Gangs (pl3_oma_stand.png). Die alten Standbilder bestehen aus
    Grundbild, Atmen (Oberkörper bis Zeile 108 einen Pixel tiefer) und Mundbildern: beides wird übertragen."""
    b = bogen("oma")
    neu = np.asarray(Image.open(Path(__file__).parent / "quellen/stufe_c/pl3_oma_stand.png").convert("RGBA"))
    basis = b.get("idle", 0).astype(int)
    for an in OMA_STAND_ANIM:
        for i in range(b.anim(an)["bilder"]):
            alt = b.get(an, i)
            fehler = {}
            for dy in (0, 1):
                v = np.roll(basis, dy, 0)
                fehler[dy] = int((np.abs(v[:108] - alt[:108].astype(int)).sum(2) > 0).sum())
            dy = min(fehler, key=fehler.get)
            c = neu.copy()
            if dy:
                # ohne Umlauf: np.roll schob die unterste Schuhzeile als Strich über den Kopf (Prüfung 24.12.)
                c[dy:108] = neu[:108 - dy]
                c[:dy] = 0
            v = np.roll(basis, dy, 0)
            mund = np.zeros(alt.shape[:2], bool)
            mund[36:50, 82:100] = np.abs(v[36:50, 82:100] - alt[36:50, 82:100].astype(int)).sum(2) > 0
            c[mund] = alt[mund]
            b.put(an, i, c)


def nr_93023():
    """23 oma walk: Rock steif, Füße kaum zu sehen (8 Bilder). Erstes GIF zeigte Oma mit Gabel und Handtasche
    (Sebastian 20.12. 17:27); neues GIF aus der Vorlage mit leeren Händen kam 20.12. 17:40. Bilder 0–3 stehen still,
    die Beinumrisse wiederholen sich nach 14 Bildern (8–21, Abweichung 3 %). Kopf aus dem Stand."""
    if "oma_walk" in PIXELLAB:
        # Sebastian 22.12.: Tasche an der Hüfte passte nicht. Neues GIF nach Vorlage stufe-1/023_oma_walk (naher Arm
        # angewinkelt, Tasche am Riemen in der Armbeuge, immer ganz sichtbar); Ausgangsbild für PixelLab ist die
        # Vorlage ÷4, nicht der Stand. 15 Bilder Weg A, Bild 10 (Beine verwaschen) per Weg C zwischen 9 und 11.
        _pixellab("oma", "walk", "oma_walk", 75)
        _oma_stand_mit_tasche()
        return
    _gang("oma", "walk", "oma_walk", 8, 14, 80)
    b = bogen("oma")
    a = b.anim("walk")
    for i, c in enumerate(_oma_gurt([b.get("walk", i) for i in range(a["bilder"])])):
        b.put("walk", i, c)


def nr_93109():
    """109 opa walk: Oberkörper und Arm starr, Hand unter der Jacke. GIF-Schleife 19 Bilder (3–21), Arme pendeln.
    Farben wie der Stand, Kopf aus dem Stand."""
    if "opa_walk" in PIXELLAB:  # 15 Bilder; ms so, dass ein Doppelschritt so lange dauert wie vorher (19 × 56)
        return _pixellab("opa", "walk", "opa_walk", 71)
    b = bogen("opa")
    # ruhiger (Sebastian 21.12.): nur kräftige, längere Striche; Konturen von Tasche und Ärmeln bleiben
    bilder = _linien(_farben(_bilder("opa", "opa_walk", range(3, 22)), OPA_FARBEN), OPA_LINIE, schwelle=40, mindest=6)
    _ersetzen(b, "walk", _kopf_einsetzen("opa", bilder))
    b.anim("walk")["ms"] = 56
    x_wie_stand(b, "walk")


def nr_93031():
    """31 xxl_ziege gehen: Beine bewegten sich kaum, die Ziege glitt. Im GIF wiederholen sich die Beinumrisse nach
    10–11 Bildern (ein Schritt), der ganze Doppelschritt nach 22 (Bilder 4–25); mit nur einem Schritt lief immer
    dasselbe Bein vorn (Sebastian 20.12. 17:22: „der Gang stimmt nicht“). Kopf aus dem Stand, Fell im Standton."""
    _ziege_beine()


# Sebastian 22.12.: Hinterbeine sprangen um, Vorderbeine stockten (GIF), weißer Fleck in der Hornschleife. Die Ziege ist
# 330 px breit (PixelLab zeichnet höchstens 256 px), daher Teile-Rig aus dem Stand: Körper fest (1 px Wippen), die vier
# Unterbeine drehen um einen Punkt 10 px über ZIEGE_KNIE (unter dem Fell), Folge wie beim Schrittgang
# (hinten nah, vorn nah, hinten fern, vorn fern), im Vorschwung bis 4 px angehoben.
ZIEGE_KNIE = 196
ZIEGE_BEINE = {"hinten_nah": (26, 68, 0.0), "hinten_fern": (74, 124, 0.5), "vorn_nah": (176, 212, 0.25),
               "vorn_fern": (212, 250, 0.75)}
ZIEGE_WINKEL, ZIEGE_HUB, ZIEGE_BILDER = 18, 4, 16


def _ziege_fleck_weg(c, box=(235, 15, 280, 70)):
    """Weiße Fläche in der Hornschleife (Freistell-Rest) in der umgebenden Farbe füllen."""
    from collections import Counter
    from scipy import ndimage
    c = c.copy()
    x0, y0, x1, y1 = box
    z = c[y0:y1, x0:x1]
    hell = (z[..., 3] > 0) & (z[..., :3].min(-1) > 170)
    lab, n = ndimage.label(hell)
    for i in range(1, n + 1):
        m = lab == i
        if m.sum() < 4:
            continue
        ring = ndimage.binary_dilation(m, iterations=2) & ~m & (z[..., 3] > 0) & ~hell
        if ring.any():
            z[m, :3] = Counter(tuple(int(v) for v in q) for q in z[ring][:, :3]).most_common(1)[0][0]
    return c


def _ziege_beinmasken(st):
    """Masken der vier Unterbeine. Vorn reicht das ferne Bein in die Spalten des nahen (Animationsprüfung 24.12.:
    feste Spaltengrenzen schnitten es der Länge nach, ein Splitter drehte mit dem nahen Bein). Darum ab ZIEGE_KNIE je
    Beinpaar die beiden größten Flächen ohne Umrissfarben suchen (links = nah, rechts = fern) und jeden Bildpunkt dem
    näheren Bein geben; darüber (unter dem Fell) nur die Spalten des Beins aus den obersten Beinzeilen, damit kein
    Fell mit senkrechten Schnittkanten mitdreht."""
    from scipy import ndimage
    h, w = st.shape[:2]
    da = st[..., 3] > 0
    umriss = np.zeros((h, w), bool)
    for f in ((24, 20, 37), (38, 43, 68)):
        umriss |= (st[..., :3] == f).all(-1)
    # Bein = Punkt, unter dem die Spalte ohne Lücke bis mindestens Zeile 214 deckt (Fellspitzen enden früher)
    bein = np.zeros((h, w), bool)
    for x in range(w):
        y = h - 1
        while y >= 214:  # jeder deckende Lauf, der unter Zeile 214 endet (auch der Umriss des fernen Beins neben dem Huf)
            while y >= 0 and not da[y, x]:
                y -= 1
            unten_y = y
            while y >= 0 and da[y, x]:
                y -= 1
            if unten_y >= 214:
                bein[y + 1:unten_y + 1, x] = True
    bein = ndimage.binary_closing(bein, structure=np.ones((1, 5), bool)) & da  # einzelne Spalten mit Lücke schließen
    out = {}
    for nah, fern in (("hinten_nah", "hinten_fern"), ("vorn_nah", "vorn_fern")):
        x0, x1 = ZIEGE_BEINE[nah][0], ZIEGE_BEINE[fern][1]
        bereich = np.zeros((h, w), bool)
        bereich[ZIEGE_KNIE:, x0:x1] = True
        lab, n = ndimage.label(bein & ~umriss & bereich & (np.arange(h)[:, None] >= 206))
        groesse = ndimage.sum(np.ones((h, w)), lab, range(1, n + 1))
        zwei = sorted(np.argsort(groesse)[-2:] + 1, key=lambda i: np.nonzero(lab == i)[1].mean())
        abst = [ndimage.distance_transform_edt(lab != i) for i in zwei]
        unten = bein & bereich
        for k, i in ((nah, 0), (fern, 1)):
            m = unten & (abst[i] <= abst[1 - i])
            oben = m[206:210].any(0)
            xs = np.nonzero(oben)[0]
            m[ZIEGE_KNIE - 25:ZIEGE_KNIE, max(0, xs.min() - 1):xs.max() + 2] = da[ZIEGE_KNIE - 25:ZIEGE_KNIE,
                                                                               max(0, xs.min() - 1):xs.max() + 2]
            out[k] = m
    # oben nicht doppelt: die Spalten des fernen Beins ohne die des nahen
    for nah, fern in (("hinten_nah", "hinten_fern"), ("vorn_nah", "vorn_fern")):
        out[fern][:ZIEGE_KNIE] &= ~out[nah][:ZIEGE_KNIE]
    return out


def _ziege_beine():
    import math
    from scipy import ndimage
    b = bogen("xxl_ziege")
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            b.put(an, i, _ziege_fleck_weg(b.get(an, i)))
    st = b.get("idle", 0)
    koerper = st.copy()
    unterlage = np.zeros_like(st)  # Beinansatz fest hinter allem: füllt, was das gedrehte Bein unter dem Fell freigibt
    zeilen = np.arange(st.shape[0])[:, None]
    teile = {}
    for k, maske in _ziege_beinmasken(st).items():
        seg = np.zeros_like(st)
        seg[maske] = st[maske]
        # ab 10 px über dem Knie (Bein dreht dort höchstens 3 px weg), sonst bleibt eine waagerechte Kante stehen
        koerper[maske & (zeilen >= ZIEGE_KNIE - 10)] = 0
        ansatz = maske & (zeilen >= ZIEGE_KNIE - 10) & (zeilen < ZIEGE_KNIE)
        unterlage[ansatz] = st[ansatz]
        xs = np.nonzero(maske[ZIEGE_KNIE:].any(0))[0]
        # Drehpunkt auf Höhe des Ansatzes: dort bleibt das Bein fast stehen, keine Kerben im Fell
        teile[k] = (Image.fromarray(seg), ((xs.min() + xs.max()) / 2, ZIEGE_KNIE - 10), ZIEGE_BEINE[k][2])
    aus = []
    for t in range(ZIEGE_BILDER):
        c = Image.new("RGBA", (b.W, b.H), (0, 0, 0, 0))
        c.alpha_composite(Image.fromarray(unterlage), (0, 1 if (t % 8) in (2, 3, 4, 5) else 0))
        wipp = 1 if (t % 8) in (2, 3, 4, 5) else 0
        lagen = {}
        for k, (seg, mitte, phase) in teile.items():
            w = 2 * math.pi * (t / ZIEGE_BILDER + phase)
            hub = int(round(ZIEGE_HUB * max(0.0, math.cos(w))))
            lagen[k] = (seg.rotate(ZIEGE_WINKEL * math.sin(w), resample=Image.NEAREST, center=mitte), hub)
        for k in ("hinten_fern", "vorn_fern"):
            c.alpha_composite(lagen[k][0], (0, wipp - lagen[k][1]))
        c.alpha_composite(Image.fromarray(koerper), (0, wipp))
        for k in ("hinten_nah", "vorn_nah"):
            c.alpha_composite(lagen[k][0], (0, wipp - lagen[k][1]))
        bild = np.asarray(c).copy()
        lab, n = ndimage.label(bild[..., 3] > 0)  # lose Umrisspunkte, die keinem Bein mehr anhängen
        if n > 1:
            groesse = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
            for i in np.nonzero(groesse < 8)[0]:
                bild[lab == i + 1] = 0
        aus.append(bild)
    _ersetzen(b, "gehen", aus)
    b.anim("gehen")["ms"] = 60


def nr_93027():
    """27 pixel kriechen: nur 4 Bilder zu 140 ms. Das GIF braucht 22 Bilder für den ganzen Zyklus (0–21); mit 8 Bildern
    blieb die rechte Seite immer vorn (Sebastian 20.12. 17:22). Kopf aus dem GIF: Der aufrechte Stand-Kopf passt nicht
    auf den flachen Schleichkopf und schnitt Halsband und Brust weg (Sebastian 20.12. 17:54). Nur das Auge wie im Stand."""
    if "pixel_kriechen" in PIXELLAB:
        # Sebastian 22.12.: das hintere linke Bein kam nie nach vorn. Weg C als Schleife aus Bild 0 der GIF-Fassung
        # (Größe wie der Stand bleibt), alle vier Beine schreiten.
        return _pixellab("pixel", "kriechen", "pixel_kriechen", 90)
    b = bogen("pixel")
    bilder = _bilder("pixel", "pixel_kriechen", range(0, 22), mindest=4, bezug=("kriechen", 0))
    _ersetzen(b, "kriechen", _pixel_auge(bilder))
    b.anim("kriechen")["ms"] = 70


WILMA_HAUT = ((231, 167, 140), (189, 112, 100))
WILMA_LASSO = ((109, 60, 46), (82, 41, 36), (251, 236, 171))


def _wilma_lasso_weg(c, ab=128, bis=None):
    """Das goldene Lasso hängt im GIF an der Hüfte und liegt als Flecken über dem hinteren Bein (Sebastian 20.12.
    17:27: vom Bein entfernen). Im Beinbereich (ab Zeile ab bis über die Stulpen) werden Lassofarben zu Haut, dann
    glättet ein 7×7-Mehrheitsfilter die beiden Hauttöne, damit keine Flecken bleiben. Die Kontur bleibt."""
    from collections import Counter
    from scipy import ndimage
    z = c[ab:bis]
    da = z[..., 3] > 0
    rand = da & ndimage.binary_dilation(~da)
    haut = np.zeros(da.shape, bool)
    for f in WILMA_HAUT:
        haut |= (z[..., :3] == f).all(-1)
    lasso = np.zeros(da.shape, bool)
    for f in WILMA_LASSO:
        lasso |= (z[..., :3] == f).all(-1)
    lasso &= da & ~rand & ndimage.binary_dilation(haut, iterations=2)
    bereich = (haut | lasso) & ~rand
    alt = z.copy()
    for y, x in zip(*np.nonzero(bereich)):
        nb = [tuple(alt[yy, xx, :3]) for yy in range(max(0, y - 3), y + 4) for xx in range(max(0, x - 3), x + 4)
              if yy < z.shape[0] and xx < z.shape[1] and tuple(alt[yy, xx, :3]) in WILMA_HAUT]
        if nb:
            z[y, x, :3] = Counter(nb).most_common(1)[0][0]
    return c


def nr_93030():
    """30 wonder_wilma joggen (Geste und zugleich ihr Gang): nur 2 Bilder. Erstes GIF vor Magenta verlor das
    Trikot-Unterteil; zweites GIF vor Grün mit dem Lasso in der Hand (Sebastian 20.12. 18:02). Schleife 10 Bilder
    (11–20, Abweichung 6 %), als Geste zwei Runden. Kopf aus dem Stand."""
    if "wilma_joggen" in PIXELLAB:
        return _pixellab("wonder_wilma", "joggen", "wilma_joggen", 80, list(range(10)) * 2)
    b = bogen("wonder_wilma")
    bilder = _linien(_bilder("wonder_wilma", "wilma_joggen", range(11, 21)), (21, 7, 12), (38, 43, 68))
    bilder = _kopf_einsetzen("wonder_wilma", bilder)
    _ersetzen(b, "joggen", bilder)
    a = b.anim("joggen")
    a["ms"] = 80
    a["folge"] = list(range(10)) * 2
    x_wie_stand(b, "joggen")


# Opa im GIF: Jacke dunkelbraun, Hose beige, Pantoffeln kariert; der Stand hat eine orangebraune Jacke, eine
# hautfarbene Hose und rote Pantoffeln. Die GIF-Töne gehen auf die Töne des Stands (hell bleibt hell, dunkel dunkel,
# die Falten bleiben als eigener Zwischenton), Sebastian 20.12.: Farben und Strukturen wie die Figur.
OPA_FARBEN = {
    (139, 95, 75): (184, 111, 80), (116, 79, 63): (150, 86, 66), (83, 57, 45): (115, 62, 57),     # Jacke
    (204, 156, 126): (232, 183, 150), (167, 131, 108): (194, 133, 105), (139, 109, 90): (168, 112, 88),  # Hose
    (104, 24, 34): (162, 38, 51), (116, 27, 36): (162, 38, 51),                                     # Pantoffeln
    (76, 18, 25): (97, 22, 30), (58, 13, 18): (97, 22, 30), (69, 16, 21): (97, 22, 30),
}


# XXL-Ziege: Das GIF-Fell ist heller und rosiger als der Stand (115,62,57); mit dem Kopf aus dem Stand stand sonst
# eine Farbkante am Hals. Drei Felltöne des GIFs auf den Standton und zwei dunklere Stufen davon.
ZIEGE_FARBEN = {(134, 79, 69): (115, 62, 57), (124, 70, 63): (100, 54, 52), (115, 62, 57): (88, 48, 50),
                (25, 60, 62): (62, 39, 49)}


PIXEL_MARKE = (44, 232, 245)
PIXEL_ARM = {(90, 105, 136): (168, 180, 201), (58, 68, 102): (139, 155, 180)}
PIXEL_UMRISS = (38, 43, 68)
PIXEL_AUGE = (254, 174, 52)


def _pixel_arm_hell(bilder):
    """Ausgestreckte Pfote: im GIF dunkel schattiert, im Stand-Ton wirkte sie wie ein fehlender, dunkler Stumpf
    (Sebastian 20.12. 17:54). Rechts vor der Halsband-Marke und unterhalb davon in die hellen Körpertöne."""
    aus = []
    for c in bilder:
        c = c.copy()
        m = (c[..., :3] == PIXEL_MARKE).all(-1) & (c[..., 3] > 0)
        if m.any():
            ys, xs = np.where(m)
            zone = np.zeros(m.shape, bool)
            zone[max(0, ys.min() - 6):, xs.min() - 1:] = True
            alt = c[..., :3].copy()
            for von, nach in PIXEL_ARM.items():
                c[zone & (alt == von).all(-1) & (c[..., 3] > 0), :3] = nach
        aus.append(c)
    return aus


def _pixel_auge(bilder):
    """GIF-Kopf behalten, aber das Auge wie im Stand: im dunklen Augenstrich unten zwei Pixel Bernstein."""
    from scipy import ndimage
    aus = []
    for c in bilder:
        c = c.copy()
        a = c[..., 3] > 0
        ys, xs = np.where(a)
        if not len(xs):
            aus.append(c)
            continue
        # Kopf: vorderes Viertel der Figur oberhalb der Marke
        x0 = xs.max() - (xs.max() - xs.min()) // 4
        dunkel = (c[..., :3] == PIXEL_UMRISS).all(-1) & a
        inneres = ndimage.binary_erosion(a, iterations=2)
        kand = dunkel & inneres
        kand[:, :x0] = False
        lab, n = ndimage.label(kand)
        if n:
            groesse = ndimage.sum(kand, lab, range(1, n + 1))
            k = int(np.argmax(groesse)) + 1
            ky, kx = np.where(lab == k)
            if 3 <= len(kx) <= 20:
                unten = ky.max()
                mitte = (kx.min() + kx.max()) // 2
                for x in (mitte, mitte + 1):
                    if lab[unten, x] == k:
                        c[unten, x, :3] = PIXEL_AUGE
        aus.append(c)
    return aus


def _linien(bilder, linie, umriss=None, schwelle=25, mindest=3, hell_max=170):
    """Linien nachziehen (Sebastian 20.12. 17:54: Strukturen zu blass, schwarz nachmalen): dünne dunkle Striche im
    GIF-Bild (Black-Top-Hat 3×3 über der Helligkeit, ab schwelle) bekommen die Linienfarbe des Stands; Splitter unter
    mindest Pixeln bleiben. Mit umriss auch die Außenkante in der Umrissfarbe des Stands."""
    from scipy import ndimage
    aus = []
    for c in bilder:
        c = c.copy()
        a = c[..., 3] > 0
        hell = (c[..., :3].astype(float) * [0.299, 0.587, 0.114]).sum(-1)
        hb = np.where(a, hell, 255.0)
        tief = ndimage.grey_closing(hb, size=(3, 3)) - hb
        d = ndimage.binary_erosion(a) & (tief > schwelle) & (hell < hell_max)
        lab, n = ndimage.label(d, structure=np.ones((3, 3)))
        if n:
            groesse = ndimage.sum(d, lab, range(1, n + 1))
            d = np.isin(lab, 1 + np.nonzero(groesse >= mindest)[0])
        c[d, :3] = linie
        if umriss is not None:
            c[a & ~ndimage.binary_erosion(a), :3] = umriss
        aus.append(c)
    return aus


OPA_LINIE = (24, 20, 37)
ZAPPMANN_LINIE = (15, 7, 4)
ZAPPMANN_UMRISS = (38, 43, 68)
# Rote und hautfarbene Flecken an Zappmanns goldenen Schuhen (Sebastian 20.12. 17:54): in Schuh-Töne des Stands
ZAPPMANN_SCHUHE = {(162, 38, 51): (160, 119, 53), (230, 176, 146): (208, 162, 75), (118, 62, 38): (160, 119, 53)}


def _schuhe(bilder, tabelle, ab_zeile):
    aus = []
    for c in bilder:
        c = c.copy()
        alt = c[..., :3].copy()
        zone = np.zeros(c.shape[:2], bool)
        zone[ab_zeile:] = True
        for von, nach in tabelle.items():
            c[zone & (alt == von).all(-1) & (c[..., 3] > 0), :3] = nach
        aus.append(c)
    return aus


def _farben(bilder, tabelle):
    aus = []
    for c in bilder:
        c = c.copy()
        alt = c[..., :3].copy()
        for von, nach in tabelle.items():
            c[(alt == von).all(-1) & (c[..., 3] > 0), :3] = nach
        aus.append(c)
    return aus


def nr_93024():
    """24 opa suchen (FI_RAET_OPA_0080): Stehen, Bücken, Vierfüßler in 3 Posen. Jetzt geht er im GIF in die Knie, sucht
    auf allen vieren und steht auf demselben Weg wieder auf. Die Hocke ragt nach links: Zelle 228 breit."""
    if "opa_suchen" in PIXELLAB:  # 0–13 in die Knie, 14–25 Boden abtasten, dann auf demselben Weg hoch
        return _pixellab("opa", "suchen", "opa_suchen", 80, list(range(26)) + list(range(13, -1, -1)))
    b = bogen("opa")
    _ersetzen(b, "suchen", _linien(_farben(_bilder("opa", "opa_suchen", range(30)), OPA_FARBEN), OPA_LINIE))
    a = b.anim("suchen")
    a["ms"] = 80
    a["folge"] = list(range(30)) + list(range(11, -1, -1))


def nr_93025():
    """25 pixel ohrfeige (W3_SOFA, vor der Zeile): Ducken, Sprung mit ausgestreckter Pfote, Landen, zurück in den Sitz
    (GIF-Bild 29 gleicht Bild 0)."""
    if "pixel_ohrfeige" in PIXELLAB:
        # Sebastian 22.12.: als Ohrfeige nicht zu erkennen, Gesicht beim Landen verzogen. Neu Weg C aus dem Sitz
        # (Anfang = Ende): auf die Hinterbeine, Prankenhieb (Bild 8 doppelt), zurück in den Sitz.
        # Fable-Review 23.12. (R6-PR-107/110): 0–3 Weg C vom Stand, das Wischbild mit dem langen Arm entfällt
        # (Treffer hält dafür drei Bilder), 17–20 Weg C zurück in den Stand.
        return _pixellab("pixel", "ohrfeige", "pixel_ohrfeige", 90, list(range(9)) + [9, 9] + list(range(9, 21)))
    b = bogen("pixel")
    bilder = _pixel_arm_hell(_bilder("pixel", "pixel_ohrfeige", range(3, 30), mindest=4))
    _ersetzen(b, "ohrfeige", _kopf_einsetzen("pixel", bilder, min_deckung=0.85))
    b.anim("ohrfeige")["ms"] = 75


def nr_93026():
    """26 pixel hebel: Aus dem Sitz aufrichten und mit beiden Pfoten nach oben greifen, dann wieder hinsetzen."""
    if "pixel_hebel" in PIXELLAB:
        # 0–2 Weg C vom Sitz (Schwanz eingerollt) zum ersten Skelett-Bild, 3–17 hoch und greifen; oben halten und
        # auf demselben Weg zurück in den Sitz (Länge wie vorher)
        return _pixellab("pixel", "hebel", "pixel_hebel", 70, list(range(18)) + [17] * 16 + list(range(16, -1, -1)))
    b = bogen("pixel")
    _ersetzen(b, "hebel", _kopf_einsetzen("pixel", _bilder("pixel", "pixel_hebel", range(30), mindest=4), min_deckung=0.85))
    a = b.anim("hebel")
    a["ms"] = 70
    a["folge"] = list(range(30)) + [29] * 4 + list(range(28, -1, -2))


def nr_93028():
    """28 pixel drehbuch_stibitzen (W4_VERH_PIX_0200): Zum Drehbuch beugen, ins Maul nehmen, mit dem Buch davontrotten."""
    if "pixel_stibitzen" in PIXELLAB:
        # Sebastian 22.12.: eingesetzter Stand-Kopf wirkte wie zwei Köpfe, Rücken mit Lücke. Weg A: Skelett aus den
        # GIF-Bildern 0, 2, …, 28, Katze aus dem Sitzbild neu; das Drehbuch aus dem GIF vor dem Maul eingesetzt.
        # Fable-Review 23.12. (R6-PR-107): 0–7 Weg C vom Stand ins Vorbeugen, 20–27 Weg C zurück in den Sitz mit dem
        # Drehbuch im Maul (Endbild = Stand mit Drehbuch).
        return _pixellab("pixel", "drehbuch_stibitzen", "pixel_stibitzen", 140)
    b = bogen("pixel")
    _ersetzen(b, "drehbuch_stibitzen", _kopf_einsetzen("pixel", _bilder("pixel", "pixel_stibitzen", range(30), mindest=4), min_deckung=0.6))
    b.anim("drehbuch_stibitzen")["ms"] = 90


def nr_93029():
    """29 pixel hoodie_ziehen (W4_STUD_PIX_0120): Vorbeugen, in den Hoodie beißen, sich nach hinten stemmen und ziehen;
    danach loslassen und zurück in den Sitz. Der Hoodie endet als Zipfel vor dem Maul."""
    if "pixel_hoodie" in PIXELLAB:
        # wie 28: Weg A aus GIF-Bildern 0, 2, …, 28, Hoodie aus dem GIF; zurück in den Sitz rückwärts ab Bild 7
        # Fable-Review 23.12. (R6-PR-110): 0–7 Weg C vom Stand, Stoff endet als Zipfel statt als Streifen bis zum
        # Zellrand (Abstand zu Max wechselt), Grauflecken unter den Pfoten weg.
        return _pixellab("pixel", "hoodie_ziehen", "pixel_hoodie", 140, list(range(20)) + list(range(12, -1, -1)))
    b = bogen("pixel")
    _ersetzen(b, "hoodie_ziehen", _kopf_einsetzen("pixel", _bilder("pixel", "pixel_hoodie", range(30), mindest=4), min_deckung=0.6))
    a = b.anim("hoodie_ziehen")
    a["ms"] = 90
    a["folge"] = list(range(30)) + list(range(14, -1, -2))


def nr_93032():
    """32 zappmann hinsetzen (aufs Sofa, danach Ruhe „sitzen“): Arme sinken, er geht in die Knie und setzt sich.
    Nur waagerecht verschoben (senkrecht schoben sich die Schuhe unter die Zellkante, Sebastian 20.12. 17:22)."""
    if "zappmann_hinsetzen" in PIXELLAB:  # letztes Bild = „sitzen“
        return _pixellab("zappmann", "hinsetzen", "zappmann_hinsetzen", 110)
    b = bogen("zappmann")
    bilder = _schuhe(_bilder("zappmann", "zappmann_hinsetzen", range(30)), ZAPPMANN_SCHUHE, 192)
    # Rot kommt im Stand nicht vor; darüber (Hosenbeine, Saum vom Magenta-Rand) wird es Hosenschwarz
    bilder = _schuhe(bilder, {(162, 38, 51): (30, 30, 29)}, 0)
    neu = _kopf_einsetzen("zappmann", _linien(bilder, ZAPPMANN_LINIE, ZAPPMANN_UMRISS))
    # Füße bleiben stehen: Im GIF rutschen die Füße beim Absitzen (Bilder 16–23) rund 40 px nach vorn. Jedes Bild
    # wird so verschoben, dass die hintere Fußkante wie im Stand liegt; so setzt er sich nach hinten aufs Sofa.
    # Vorher wuchs eine waagerechte Verschiebung gleichmäßig über alle Bilder, das wirkte wie eine fahrende Kamera
    # (Sebastian 21.12.).
    fx = int(np.nonzero((b.get("idle", 0)[-6:, :, 3] > 0).any(0))[0].min())
    aus = []
    for c in neu:
        x = int(np.nonzero((c[-6:, :, 3] > 0).any(0))[0].min())
        aus.append(schieben(c, fx - x, 0))
    _ersetzen(b, "hinsetzen", aus)
    b.anim("hinsetzen")["ms"] = 80


def nr_93033():
    """33 aegypter schulterzucken: 2 Posen. Jetzt Arme lösen, Schultern hoch, Hände öffnen, wieder verschränken."""
    if "aegypter_zucken" in PIXELLAB:  # Arme auf, oben halten, zurück verschränken
        return _pixellab("aegypter", "schulterzucken", "aegypter_zucken", 70,
                         list(range(15)) + [14] * 10 + list(range(13, -1, -1)))
    b = bogen("aegypter")
    bilder = _linien(_bilder("aegypter", "aegypter_zucken", range(30)), LINIE["aegypter"], mindest=4)
    _ersetzen(b, "schulterzucken", _kopf_einsetzen("aegypter", bilder))
    b.anim("schulterzucken")["ms"] = 70


# ---------------------------------------------------------------- Kopf aus dem Stand (Sebastian 20.12. 17:17)
# Rückmeldung zu Paket 1: Bewegungen sehr gut, aber Gesicht und Haare verlieren im GIF an Struktur. Wo der Kopf im GIF
# wie im Stand im Profil steht, wird je Bild der gezeichnete Kopf des Stands an die Stelle gesetzt, an der er sich am
# besten mit dem GIF-Kopf deckt; der GIF-Kopf darunter fällt weg.
# Figur: (Kinnzeile, Halszeile, Hals ab Spalte) im Standbild; Kopf = Standpixel bis zur Kinnzeile, ab der Halszeile
# nur rechts der Spalte (dort beginnt sonst schon Kragen oder Schulter). Spalten im verbreiterten Bogen (Opa 228).
KOPF = {"opa": (61, 53, 125), "oma": (47, 47, 0), "wonder_wilma": (85, 85, 0),
        "aegypter": (36, 33, 0), "zappmann": (40, 40, 0), "xxl_ziege": (140, 0, 221),
        "pixel": (63, 52, 88)}
# So viele Pixel um den neuen Kopf fällt der GIF-Kopf weg (Pixel: Gemini-Ohren und Gesicht von vorn ragen weiter)
RAND = {"pixel": 7}
# Nacken: Zeilen unter „hals“ hinter dem Hals füllt der Stand dort, wo das GIF leer ist (Opas Jackenkragen lag im GIF
# tiefer, zwischen Haaren und Kragen blieb eine Lücke; Sebastian 20.12. 17:54 „Hals zumachen“).
NACKEN = {"opa": 12}


def _kopf_lage(c, zeilen):
    """Oberkante und vorderste Spalte (Nase/Gesicht) der obersten Zeilen der Figur. Nur das zusammenhängende Stück
    am höchsten Punkt zählt: Beim Ägypter liegen die ausgebreiteten Hände auf Kopfhöhe, sonst landete der Kopf auf
    der Hand (Sebastian 21.12.: „ein weiterer Kopf“)."""
    from scipy import ndimage
    m = c[..., 3] > 0
    top = int(np.nonzero(m.any(1))[0].min())
    band = m[top:top + zeilen]
    lab, _ = ndimage.label(band, structure=np.ones((3, 3)))
    k = lab[0][np.nonzero(band[0])[0][0]]
    return top, int(np.nonzero((lab == k).any(0))[0].max())


def _kopf_einsetzen(fid, bilder, stand=None, min_deckung=0.0):
    """Kopf des Stands je Bild an die GIF-Kopflage setzen (Oberkante und Gesichtsvorderkante wie im GIF). Mit
    min_deckung nur, wenn so viel vom Standkopf auf Figurpixeln des GIFs landet (sonst liegt der Kopf im GIF anders,
    etwa wenn Pfoten über dem Kopf sind, und das Bild bleibt wie es ist)."""
    from scipy import ndimage
    b = bogen(fid)
    st = stand if stand is not None else b.get("idle", 0)
    kinn, hals, hx = KOPF[fid]
    m = st[..., 3] > 0
    m[kinn + 1:] = False
    m[hals:, :hx] = False
    ys, xs = np.nonzero(m)
    hoehe = kinn - ys.min()
    top_s, vorn_s = _kopf_lage(st, hoehe)
    aus = []
    for c in bilder:
        top, vorn = _kopf_lage(c, hoehe * 3 // 4)
        dy, dx = top - top_s, vorn - vorn_s
        c = c.copy()
        yy, xx = ys + dy, xs + dx
        ok = (yy >= 0) & (yy < b.H) & (xx >= 0) & (xx < b.W)
        if min_deckung and (c[yy[ok], xx[ok], 3] > 0).sum() < min_deckung * len(ys):
            aus.append(c)
            continue
        ziel = np.zeros(c.shape[:2], bool)
        ziel[yy[ok], xx[ok]] = True
        weg = ndimage.binary_dilation(ziel, iterations=RAND.get(fid, 4)) & ~ziel
        weg[max(0, kinn + dy):] = False
        if hals == 0:                                    # senkrechter Schnitt (Ziege): am Körper nichts wegnehmen
            weg[:, :xs.min() + dx + 5] = False
        alt_kopf = np.zeros_like(weg)
        alt_kopf[:max(0, hals + dy)] = c[:max(0, hals + dy), :, 3] > 0
        c[weg | (alt_kopf & ~ziel & _ueber_hals(c, hals + dy, xs.min() + dx, xs.max() + dx))] = 0
        c[yy[ok], xx[ok]] = st[ys[ok], xs[ok]]
        if fid in NACKEN:
            sy, sx = np.nonzero(st[..., 3] > 0)
            sel = (sy >= hals) & (sy < kinn + NACKEN[fid]) & (sx < hx)
            ny, nx = sy[sel] + dy, sx[sel] + dx
            ok2 = (ny >= 0) & (ny < b.H) & (nx >= 0) & (nx < b.W)
            ny, nx, qy, qx = ny[ok2], nx[ok2], sy[sel][ok2], sx[sel][ok2]
            leer = c[ny, nx, 3] == 0
            c[ny[leer], nx[leer]] = st[qy[leer], qx[leer]]
        aus.append(gif.kleinteile_weg(c, 6))
    return aus


def _ueber_hals(c, kinn, x0, x1):
    """Alles in den Kopfzeilen zwischen x0 und x1 (alter GIF-Kopf, Haare), das nicht der neue Kopf ist."""
    m = np.zeros(c.shape[:2], bool)
    m[:kinn, max(0, x0 - 4):x1 + 5] = True
    return m


OPA_SOCKE = (255, 255, 255)
OPA_SOCKE_SCHATTEN = (139, 155, 180)
OPA_HOSE = ((232, 183, 150), (194, 133, 105))


def _opa_socke_muster():
    """Socke am vorderen Bein im Stand (idle 0), Spalten 19–23 rechts vom linken Rand der Beine (Zeilen 179–208) =
    Hosenbein über dem Pantoffel: Zeile 193 wird Hosensaum, 194–196 weiße Socke, linke Kante im Schatten. Nur
    Hosenpixel werden geändert."""
    st = bogen("opa").get("idle", 0)
    x0 = int(np.nonzero(st[179:209, :, 3].any(0))[0].min())
    muster = {}
    for y in (193, 194, 195, 196):
        for x in range(x0 + 19, x0 + 24):
            if tuple(int(v) for v in st[y, x, :3]) not in OPA_HOSE or st[y, x, 3] == 0:
                continue
            if y == 193:
                muster[(y, x)] = OPA_LINIE
            else:
                muster[(y, x)] = OPA_SOCKE_SCHATTEN if x == x0 + 19 else OPA_SOCKE
    return st, muster


OPA_ROT = ((162, 38, 51), (97, 22, 30))


def _socken_spalten(c, unten=22):
    """Socken für Bilder mit anderer Fußstellung: Dort ist zwischen Hosensaum und Pantoffel schon ein schmaler
    graublauer Streifen gezeichnet. Er wird weiß, dazu das Hosenpixel direkt darüber (Socke 2 px hoch), das nächste
    darüber Hosensaum; die linke Kante jedes Sockenstücks bleibt im Schatten."""
    h = c.shape[0]
    rgb = c[..., :3]
    a = c[..., 3] > 0
    hose = np.zeros(a.shape, bool)
    for f in OPA_HOSE:
        hose |= (rgb == f).all(-1) & a
    streifen = (rgb == OPA_SOCKE_SCHATTEN).all(-1) & a
    streifen[: h - unten] = False
    socke = streifen.copy()
    saum = np.zeros(a.shape, bool)
    for y, x in zip(*np.nonzero(streifen)):
        if y >= 1 and hose[y - 1, x]:
            socke[y - 1, x] = True
            if y >= 2 and hose[y - 2, x]:
                saum[y - 2, x] = True
    saum &= ~socke
    c[saum, :3] = OPA_LINIE
    c[socke, :3] = OPA_SOCKE
    c[socke & ~np.roll(socke, 1, axis=1), :3] = OPA_SOCKE_SCHATTEN
    return int(socke.sum())


def nr_93110():
    """Opa: weiße Socken wie in den GIF-Gängen auch im Stand und in den übrigen Bildern mit denselben Füßen
    (Sebastian 20.12. 17:55 „Socken auch ins Standbild“). Je Bild wird das Fenster ums Fußgelenk am Stand ausgerichtet
    (±30 px waagerecht, ±4 px senkrecht, mindestens 70 % gleiche Pixel); geändert wird nur, wo das Bild dort genau wie
    der Stand aussieht. Gang und Suchen bringen ihre
    Socken aus dem GIF mit."""
    b = bogen("opa")
    st, muster = _opa_socke_muster()
    fertig = set()
    for an in ("walk", "suchen"):
        a = b.anim(an)
        fertig |= set(range(a["von"], a["von"] + a["bilder"]))
    alle = set()
    for a in b.d["animationen"].values():
        alle |= set(range(a["von"], a["von"] + a["bilder"]))
    # Vergleichsfenster um das Fußgelenk (Hosenbein, Pantoffel, Linien) im Stand
    sx = min(x for _, x in muster)
    fy, fx = np.mgrid[186:202, sx - 5:sx + 12]
    fy, fx = fy.ravel(), fx.ravel()
    sel = st[fy, fx, 3] > 0
    fy, fx = fy[sel], fx[sel]
    for k in sorted(alle - fertig):
        x0, y0 = (k % b.sp) * b.W, (k // b.sp) * b.H
        c = b.im[y0:y0 + b.H, x0:x0 + b.W]
        best = (0, 0, 0)
        for dy in range(-4, 5):
            for dx in range(-30, 31):
                ys, xs = fy + dy, fx + dx
                ok = (xs >= 0) & (xs < b.W) & (ys >= 0) & (ys < b.H)
                n = int((c[ys[ok], xs[ok]] == st[fy[ok], fx[ok]]).all(-1).sum())
                if n > best[0]:
                    best = (n, dy, dx)
        n, dy, dx = best
        if n >= 0.7 * len(fy):
            for (y, x), f in muster.items():
                if 0 <= x + dx < b.W and 0 <= y + dy < b.H and (c[y + dy, x + dx] == st[y, x]).all():
                    c[y + dy, x + dx, :3] = f
        else:
            _socken_spalten(c)
