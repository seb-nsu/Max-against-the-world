"""Stufe C, Welt 4: Pixelkorrekturen und Bildfolgen der Welt-4-Figuren (offene Funde ab 14.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np
from scipy import ndimage

import gif_einpassen as gif  # noqa: E402
import figur  # noqa: E402  (Pfad über gif_einpassen)
from stufe_c import bogen, farbe, krumen_weg, quelle, anhaengen  # noqa: F401
from stufe_c_welt3 import (fest_aus, kasten, stand_palette, luecken_aus, einsetzen, zeilen_schieben,  # noqa: F401
                           farben_maske, breiter, gemini_bild, _kopf_rein, _verschoben)


def nr_1228():
    """empfangsdame kaugummi: Die Blase platzt und sitzt gleich wieder klein am Mund. Folge kauen (1), kleine Blase
    (0), große Blase (2), Blick auf die Hand (3); das zweite 0 entfällt."""
    bogen("empfangsdame").anim("kaugummi")["folge"] = [1] * 8 + [0] * 6 + [2] * 4 + [3] * 6


def nr_1303():
    """troedel_experte schaetzen: 2,4 s Stillstand, dann klappt der Oberkörper in einem Wechsel nach unten. Zwei Takte
    vor der Beuge zeigen schon die aufrechtere 2 (die Lupe nähert sich dem Prüfstück)."""
    bogen("troedel_experte").anim("schaetzen")["folge"] = ([0] * 6 + [2] * 2 + [1] * 10 + [2] * 6 + [0] * 8)


def nr_1301():
    """super_siegfried idle/ruhe_gemalt: Alle 3,5 s gähnt er groß, auch beim Zuhören. Normale Ruhe kehrt nach Bild 5
    zu 0 zurück; das volle Gähnen hat er weiter als eigene Bewegung gaehnen."""
    b = bogen("super_siegfried")
    b.anim("idle")["folge"] = [1, 2, 3, 4, 5, 0]
    b.anim("ruhe_gemalt")["folge"] = [1, 2, 3, 4, 5, 0]


def nr_1238():
    """geist fliehen 2 blickt nach links, die Fluchtschleife nach rechts. Bild 2 gespiegelt, damit es dieselbe
    Grundrichtung hat wie flucht (das Spiel spiegelt beide gleich)."""
    b = bogen("geist")
    b.put("fliehen", 2, b.get("fliehen", 2)[:, ::-1].copy())


def nr_1234():
    """flamingos tuscheln: Beim Tuscheln dreht sich ein ganzer Vogel samt Standfuß um. Die drei Standbeine bleiben
    wie in Bild 0, nur Hals und Körper drehen."""
    fest_aus(bogen("flamingos"), "tuscheln", (1, 2, 3, 4), 0, 58, 96, 88)



def nr_1295():
    """nashorn schnarchen: Bild 1 und 2 waren eine andere Zeichnung (verrauschte Fläche, Konturen fehlen, Farben
    wechseln bei jedem Atemzug). Jetzt aus Bild 0 gebaut: der Körper über der Bauchlinie wird um 1 bzw. 2 px
    nach oben gedehnt (Luftholen), Beine und Füße bleiben stehen. Konturen und Farben damit wie im Stand."""
    b = bogen("nashorn")
    c0 = b.get("schnarchen", 0)
    a = c0[..., 3] > 0
    reihen = np.nonzero(a.any(1))[0]
    bauch = int(reihen[0] + (reihen[-1] - reihen[0]) * 0.62)
    for i, k in ((1, 1), (2, 2)):
        c = c0.copy()
        for r in range(0, bauch):
            alt = bauch - (bauch - r) * bauch / (bauch + k)
            q = int(round(alt))
            c[r] = c0[q] if 0 <= q < b.H else 0
        b.put("schnarchen", i, c)


def nr_1243():
    """hyaene walk: Rückenflecken und Mähne wechselten je Bild die Form, vor der Nase stand in 0/4/6 eine dunkle
    Schlaufe, die Schwanzspitze schlug in 2 hoch. Kopf, Rücken (Zeilen < 52) und Schwanz (x < 26, Zeilen < 84) in
    allen Bildern aus Bild 7 (saubere Nase), mit dem Auf und Ab des jeweiligen Bilds (0 oder 1 px)."""
    b = bogen("hyaene")
    ref = b.get("walk", 7)

    def oben(c):
        return int(np.nonzero((c[..., 3] > 0)[:, 100])[0][0])

    for i in range(7):
        c = b.get("walk", i)
        dy = oben(c) - oben(ref)
        r = np.roll(ref, dy, axis=0)
        c[:52] = r[:52]
        c[52:84, :26] = r[52:84, :26]
        b.put("walk", i, c)


# ---------------------------------------------------------------- Gemini 19.12. (Aufträge A/B, Rohbilder am PC unter
# assets/max/generiert/gemini/welt-4/stufe-c-2026-12-19, Quellen aus stufe_c_w34_quellen.py)


def nr_1245():
    """Kommissar (A2): reden_finger 1 und seufzen 1/2 waren eine andere Zeichnung als der Stand (Mantel länger, Hosen
    breiter, braune Schuhe). Jetzt Gemini-Posen auf den Stand eingepasst: Finger heben, Seufzen mit hängenden Armen
    (Notizbuch in der fernen Hand); seufzen 2 sinkt Kopf und Schultern um ein weiteres Pixel."""
    b = bogen("kommissar")
    b.put("reden_finger", 1, quelle("1245_reden_finger"))
    s = quelle("1245_seufzen")
    b.put("seufzen", 1, s)
    b.put("seufzen", 2, zeilen_schieben(s, 0, b.W, 0, 60, 1))


def nr_1248():
    """Kommissar taste_geben (A2): Der Arm reicht die Taste (Gemini-Pose, Notizbuch an der Hüfte) und kommt mit offener,
    leerer Hand zurück; vorher sprang die Taste weg."""
    b = bogen("kommissar")
    c = quelle("1248_taste_halten").copy()
    # Sebastian 19.12.: „der Block sieht sehr hautfarben aus“: das Notizbuch an der Hüfte war beim Einpassen auf die
    # hellen Mantelfarben gefallen. Im Kasten des Buchs in die Buchfarben aus Bild 2 (Fingerhaut bleibt).
    buch = kasten(b.H, b.W, 70, 109, 80, 121)
    for alt_f, neu_f in (((195, 171, 157), (62, 39, 49)), ((163, 144, 126), (62, 39, 49)),
                         ((125, 108, 103), (36, 22, 25)), ((141, 124, 113), (62, 39, 49))):
        c[buch & farbe(c, alt_f)] = (*neu_f, 255)
    b.put("taste_geben", 1, c)
    b.put("taste_geben", 2, quelle("1248_taste_leer"))
    b.anim("taste_geben")["folge"] = [0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 0, 0]


def nr_90028():
    """Kommissar notieren (Sebastian 19.12. „kannst du den Block beim Kommissar nicht anders farbig machen?“). Runden
    4–10 (andere Zeichnungen, gefärbter Ärmel, gezeichnetes Buch) überzeugten nicht. Runde 11 (Sebastian 20:36,
    Karte „Gemini-API mit festem Körper“): API-Bilder, jedes aus dem Stand gemalt. Aus jedem Bild nur der Teil, der
    sich gegenüber dem Stand ändert (Arme, Hände und Buch, Zeilen 30–105); Kopf und Beine bleiben pixelgenau der
    Stand."""
    b = bogen("kommissar")
    st = b.get("idle", 0)
    rf = gif.randfarbe(st)
    kasten = np.zeros(st.shape[:2], bool)

    def auf_stand(q, basis):
        # Die Posen ändern die ganze Armhaltung (Hand in der Tasche, Buch an der Hüfte); nur bewegte Pixel ließen
        # Flecken auf dem Mantel und verschluckten das Buch. Deshalb Zeilen 30–105 ganz aus dem API-Bild, Kopf und
        # Beine aus dem Stand.
        d = kasten
        c = basis.copy()
        c[d] = q[d]
        c = gif.kleinteile_weg(c, 8)                      # Krümel vom erhobenen Finger des Stands
        return krumen_weg(gif.saum(c, rf, ndimage.binary_dilation(d)), 3)

    # Runde 12 (Sebastian 22:15 „schreibt nun gar nicht mehr und holt das Buch auch nicht aus der Tasche“, Karte
    # 22:28): sechs API-Bilder aus dem Stand (quellen/stufe_c/r12_kommissar_1–6): Hand in die Manteltasche, Buch
    # heraus auf Hüfthöhe, Buch zu vor der Brust, offen mit Stift, zweimal schreiben. Im Stand hält er kein Buch mehr.
    # Sebastian 23:03: Gesicht unsauber (Zeilen 30–39 mit Schnurrbart und Kinn kamen aus dem API-Bild) → erst ab
    # Zeile 40 (unter dem Kinn); Kopf ganz aus dem Stand.
    kasten[40:106, :] = True
    # Bild 5 weggelassen: dort hält die ferne Hand das Buch und die nahe schreibt, die Hände wechselten beim
    # Schreiben (Sebastian 22:54). Bild 6 hält das Buch tiefer und kleiner, im Wechsel mit 4 sprang das Buch. Deshalb
    # schreibt er mit Bild 4: Das obere Stiftende wackelt um 1 px (Zeilen 50–56), Hand und Buch bleiben ruhig.
    p = [auf_stand(quelle(f"r12_kommissar_{k}"), st) for k in (1, 2, 3, 4)]
    # Sebastian 23:03: „beim Rausholen und Wegstecken bläst sich der Kommissar am Oberkörper auf“: In den API-Bildern
    # 1 und 2 steht die Mantelvorderkante 3–5 px weiter vorn als im Stand. Je Zeile die Vorderseite (ab x 45)
    # zusammenschieben, bis die Kante wie in Bild 3 (Körper wie im Stand) liegt.
    p[0], p[1] = _vorne_schmaler(p[0], p[2]), _vorne_schmaler(p[1], p[2])
    vorn = np.zeros(st.shape[:2], bool)
    vorn[40:106, 45:] = True
    p[0], p[1] = gif.saum(p[0], rf, vorn), gif.saum(p[1], rf, vorn)   # durchgehende Kontur an der neuen Kante
    w = p[3].copy()
    stift = w[50:57, 66:82].copy()
    w[50:57, 66:82] = 0
    w[50:57, 67:83] = np.where(stift[..., 3:4] > 0, stift, w[50:57, 67:83])
    p.append(w)
    a = b.anim("notieren")
    for i in range(min(a["bilder"], len(p))):
        b.put("notieren", i, p[i])
    if a["bilder"] < len(p):
        anhaengen(b, "notieren", p[a["bilder"]:])
    a = b.anim("notieren")
    # Tasche, heraus, Brust, aufklappen, schreiben (Stiftende wackelt), zuklappen, zurück in die Tasche
    a["folge"] = [0, 0, 1, 1, 2, 2, 3, 3, 4, 3, 4, 3, 4, 3, 4, 3, 2, 2, 1, 1, 0, 0]
    a["ms"] = 150
    # notizbuch_zu (W4_VERH_KOM_0390) hatte in Bild 2 und 3 alte Köpfe aus anderen Zeichnungen (Kopf gedreht, andere
    # Augen). Jetzt dieselben Bilder wie notieren rückwärts: offen, zu vor der Brust, Hand in der Tasche.
    for i, k in enumerate((3, 2, 0)):
        b.put("notizbuch_zu", i, p[k])
    z = b.anim("notizbuch_zu")
    z["folge"] = [0, 0, 1, 1, 1, 2, 2]
    z["ms"] = 150
    _kommissar_gesicht(b, st)


def _kommissar_gesicht(b, st):
    """Sebastian 19.12. 23:14 (Markierung Wange bis Schnurrbart): Im Bart lagen Störlinien, die Kante Wange/Bart
    (x 54–55), ein dunkler Fleck am Mundwinkel unter dem Schnurrbart (x 56–59, Zeilen 29–33) und ein Strich quer durch
    den Bart (x 50–53, Zeilen 33–35). Alle werden Bartfarbe. Gilt in jedem Bild, dessen Kopf wie im Stand liegt
    (bis 2 px Versatz); Pixel, die ein Bild selbst ändert (Mundstufen), bleiben."""
    bart = st[29, 52].copy()
    weg = [(26, 54), (27, 55), (29, 56), (30, 58), (31, 57), (31, 58), (32, 57), (32, 58), (32, 59), (33, 57),
           (33, 58), (33, 50), (33, 51), (34, 51), (34, 52), (35, 53)]
    neu = st.copy()
    for y, x in weg:
        neu[y, x] = bart
    # 23:21/23:22 „am Mund stimmt es noch nicht … man erkennt nicht, dass es eine Zigarre ist“: Mundpartie neu. Bart
    # bis x 60, Mundwinkel x 61, Unterlippe x 61–65; aus dem Mund eine deutliche Zigarre (braun,
    # oben hell, unten dunkel), vorn Asche und Glut, ringsum Kontur.
    haut, dunkel, kontur = st[33, 62].copy(), st[31, 60].copy(), st[33, 68].copy()
    for y, x in [(29, 55), (30, 56), (30, 57), (31, 56), (32, 56), (32, 57), (32, 58), (32, 59), (32, 60), (33, 56),
                 (33, 57), (33, 58), (33, 59), (33, 60), (34, 59), (34, 60), (34, 61)]:
        neu[y, x] = bart
    neu[30, 59] = dunkel
    # 23:31 „hängt eher am Kinn“, 23:37 „übermalt den kompletten Mund“, 23:38 „eine Reihe nach oben, etwas
    # dunkler, die Länge ist gut“: Mund sichtbar (dunkle Lippenfuge Zeile 32 x 61–65, Unterlippe Zeile 33). Die
    # Zigarre liegt direkt unter dem Schnurrbart (Zeilen 31–32, x 66–72), vorn Asche und Glut, Kontur außen herum.
    hell, braun = (0x6E, 0x45, 0x29, 255), (0x4A, 0x2E, 0x1A, 255)
    neu[32, 61:66] = dunkel
    neu[33, 61:66] = haut
    neu[33, 66] = dunkel
    neu[34, 62:66] = bart
    neu[31, 66:73] = hell
    neu[32, 66:73] = braun
    neu[31, 73] = (0xB8, 0xB0, 0xA8, 255)
    neu[32, 73] = (0xD8, 0x49, 0x2E, 255)
    neu[30, 71:75] = kontur
    neu[31:33, 74] = kontur
    neu[33, 67:75] = kontur
    geaendert = (neu != st).any(-1)
    ys, xs = np.nonzero(geaendert)
    kopf = st[12:27, 40:72]
    gesehen = set()
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            if (a["von"] + i) in gesehen:
                continue
            gesehen.add(a["von"] + i)
            c = b.get(an, i)
            for dy, dx in [(y, x) for y in (0, -1, 1, -2, 2) for x in (0, -1, 1, -2, 2)]:
                if (c[12 + dy:27 + dy, 40 + dx:72 + dx] == kopf).all(-1).mean() > 0.95:
                    gleich = (c[ys + dy, xs + dx] == st[ys, xs]).all(-1)
                    c[ys[gleich] + dy, xs[gleich] + dx] = neu[ys[gleich], xs[gleich]]
                    b.put(an, i, c)
                    break


def _vorne_schmaler(c, ref, x0=45, y0=40, y1=106):
    """Je Zeile die Pixel ab x0 so zusammenschieben (nächster Nachbar), dass die rechte Kante der von ref entspricht.
    Wo ref Hand oder Buch vor dem Körper hat (Zeilen 52–88), wird die Kante zwischen den Nachbarzeilen ersetzt."""
    def kante(a):
        r = np.full(a.shape[0], -1)
        for y in range(a.shape[0]):
            x = np.nonzero(a[y, :, 3])[0]
            if len(x):
                r[y] = x.max()
        return r
    rc, rr = kante(c), kante(ref).astype(float)
    rr[52:89] = np.interp(np.arange(52, 89), [51, 89], [rr[51], rr[89]])
    neu = c.copy()
    for y in range(y0, y1):
        if rc[y] <= x0 or rr[y] >= rc[y]:
            continue
        ziel = int(round(rr[y]))
        zeile = c[y].copy()
        neu[y, x0:] = 0
        for x in range(x0, ziel + 1):
            neu[y, x] = zeile[x0 + int(round((x - x0) * (rc[y] - x0) / max(1, ziel - x0)))]
    return neu


def nr_1310():
    """Zappmann halb_aufstehen (A3): Im Halbstand standen die Füße woanders als im Sitzen (Sprung der Schuhe). Neu aus
    dem Gemini-Bogen: erst auf die Sofakante vorrutschen, Hände auf den Knien (Füße schon an der Stelle des Sitzbilds),
    dann der Halbstand mit denselben Füßen, zurück über die Sofakante."""
    b = bogen("zappmann")
    b.put("halb_aufstehen", 2, quelle("1310_halb_auf"))
    (kante,) = anhaengen(b, "halb_aufstehen", [quelle("1310_hinsetzen")])
    b.anim("halb_aufstehen")["folge"] = [1, 1, kante, kante, 2, 2, 2, 2, 2, kante, kante, 3, 3]


def nr_1311():
    """Zappmann aufstehen (A3): sprang vom Sitzen direkt in den Stand. Jetzt Sofakante, Halbstand (Fernbedienung an der
    Hüfttasche), Stand; dieselben Zwischenbilder wie halb_aufstehen."""
    b = bogen("zappmann")
    kante, halb = anhaengen(b, "aufstehen", [quelle("1310_hinsetzen"), quelle("1310_halb_auf")])
    b.anim("aufstehen")["folge"] = [1, 1, 1, kante, kante, halb, halb, halb, 2, 2, 2, 0, 0]
    # hinsetzen hatte denselben Halbstand mit anderen Füßen: gleiche Zwischenbilder rückwärts
    b.put("hinsetzen", 2, quelle("1310_halb_auf"))
    (kante,) = anhaengen(b, "hinsetzen", [quelle("1310_hinsetzen")])
    b.anim("hinsetzen")["folge"] = [0, 0, 1, 1, 2, 2, 2, kante, kante, 3, 3, 3, 3]


# ---------------------------------------------------------------- Wonder Wilma Lasso (1305, A4 per Pixel)

_GELB, _PINK, _KONTUR = (251, 236, 171), (243, 128, 185), (38, 43, 68)
_HAAR = ((109, 60, 46), (82, 41, 36), (189, 112, 100), (231, 167, 140))


def _lasso_ellipse(c, ymax=36):
    """Achsenparallele Ellipse durch den gelb-rosa Lassoring (kleinste Quadrate, Ausreißer wie die Speiche raus)."""
    m = farben_maske(c, (_GELB, _PINK))
    m[ymax:] = False
    ys, xs = np.nonzero(m)
    keep = np.ones(len(xs), bool)
    for _ in range(4):
        X = np.stack([xs[keep] ** 2, ys[keep] ** 2, xs[keep], ys[keep]], 1).astype(float)
        (A, B, C, D), *_ = np.linalg.lstsq(X, np.ones(keep.sum()), rcond=None)
        cx, cy = -C / (2 * A), -D / (2 * B)
        k = 1 + A * cx * cx + B * cy * cy
        a, b = np.sqrt(k / A), np.sqrt(k / B)
        res = np.abs(np.sqrt(((xs - cx) / a) ** 2 + ((ys - cy) / b) ** 2) - 1)
        keep = res < np.quantile(res, 0.8)
    return cx, cy, a, b


def _ellipse_r(shape, e):
    cx, cy, a, b = e
    Y, X = np.mgrid[:shape[0], :shape[1]]
    return np.sqrt(((X - cx) / a) ** 2 + ((Y - cy) / b) ** 2)


def nr_1305():
    """Wonder Wilma seil_schwingen: In 3 und 4 lief die Verbindung von der Hand quer durch den Ring zum linken bzw.
    hinteren Rand. Gemini (A4) schnitt die Schlaufe oben ab und malte die Beine anders, deshalb per Pixel: alte
    Speiche weg (Haar darunter aus dem Stand), neue Speiche von der Handspitze zum rechten bzw. rechten hinteren Rand;
    1 (vorn rechts) und 2 (vorn) bleiben, so wandert der Ansatz einmal um die rechte Seite."""
    b = bogen("wonder_wilma")
    stand = b.get("idle", 0)
    for i, winkel in ((3, -10), (4, -32)):
        c = b.get("seil_schwingen", i)
        e = _lasso_ellipse(c)
        r = _ellipse_r(c.shape, e)
        ring = np.abs(r - 1) < 0.04 + 1.6 / e[3]
        f = c[..., :3].astype(int)
        haut = (c[..., 3] > 0) & (f[..., 0] > 200) & (f[..., 1] > 130) & (f[..., 1] < 200) & (f[..., 2] < 170)
        haut[:30] = haut[70:] = False
        haut[:, :int(e[0]) + 15] = False
        ys, xs = np.nonzero(haut)
        hx, hy = xs[np.argmin(ys)], ys.min() - 1
        gelb = farbe(c, _GELB) & (~ring | (r < 0.85))
        gelb[66:] = False
        kon = farbe(c, _KONTUR) & (~ring | (r < 0.85)) & ndimage.binary_dilation(gelb, np.ones((3, 3), bool))
        kon &= ~ndimage.binary_dilation(farben_maske(c, _HAAR), np.ones((3, 3), bool))
        weg = gelb | kon
        c[weg] = 0
        haar = weg & farben_maske(stand, _HAAR + (_KONTUR,))
        c[haar] = stand[haar]
        t = np.radians(winkel)
        px, py = e[0] + e[2] * np.cos(t), e[1] + e[3] * np.sin(t)
        linie = np.zeros(c.shape[:2], bool)
        for s in np.linspace(0, 1, 2 * int(max(abs(px - hx), abs(py - hy)) + 1)):
            linie[int(round(hy + (py - hy) * s)), int(round(hx + (px - hx) * s))] = True
        c[linie] = (*_GELB, 255)
        rand = ndimage.binary_dilation(linie, np.ones((3, 3), bool)) & ~linie & (c[..., 3] == 0)
        c[rand] = (*_KONTUR, 255)
        b.put("seil_schwingen", i, c)


def nr_1306():
    """Wonder Wilma seil_werfen (A4): Nach dem Wurf sprang das Seil zurück auf die Rolle. Neues Bild vor dem Stand
    (Gemini): das Seil hängt locker vor ihr und wird eingeholt, die Rolle schon in der fernen Hand. Die Wurfpose aus
    dem Gemini-Bogen passte nicht in die Zelle (Schlaufe abgeschnitten), dort bleibt Bild 2."""
    b = bogen("wonder_wilma")
    (ein,) = anhaengen(b, "seil_werfen", [quelle("1306_einholen")])
    b.anim("seil_werfen")["folge"] = [0, 0, 1, 1, 1, 2, 2, 2, 2, 2, 2, ein, ein, ein, 0, 0]


def nr_1232():
    """FBI-Agent geraet: 1 = Gerät vor der Brust (Gemini A12), 2 = Arm ausgestreckt, das Gerät samt Hand aus dem
    Stand an die Gemini-Hand gesetzt. Die Zellen werden dafür auf 150 px verbreitert (der Arm reicht weiter)."""
    b = bogen("fbi_agent")
    breiter(b, 150)
    b.put("geraet", 1, quelle("1232_geraet_brust"))
    r = quelle("1232_geraet_reichen").copy()
    r[53:76, 131:150] = 0
    stand = b.get("idle", 0)
    r[:46, :122] = stand[:46, :122]  # Kopf wie im Stand (Gemini-Kopf ist etwas anders gezeichnet)
    box = stand[50:71, 110:130]  # Hand mit Gerät (im 150er-Bogen um 19 px verschoben)
    ziel = r[52:73, 127:147]
    ziel[box[..., 3] > 0] = box[box[..., 3] > 0]
    b.put("geraet", 2, r)
    b.speichern()


def nr_1233():
    """FBI-Agent taste_geben: nach der Übergabe kommt die Hand leer zurück. Runde 6 (Sebastian 19.12. „wenn das
    Gerät die Hand verlässt, sieht diese nicht gut aus“): statt flacher Fläche mit hellbraunen Streifen jetzt die
    Hand aus Bild 1 ohne Gerät, locker geschlossen, mit Daumen- und Fingerfugen in einem Hautschatten. Bild 2:
    Ärmel hellbraun → Mantelgrau wie in 1 und 3 (der Ärmel wechselte die Farbe)."""
    b = bogen("fbi_agent")
    assert b.W == 150, b.W
    haut, schatten, umriss = (235, 197, 179), (205, 160, 145), (38, 43, 68)
    c = b.get("taste_geben", 1).copy()
    sub = c[55:76, 112:134]
    innen = (sub[..., 3] > 0) & ~(sub[..., :3] == umriss).all(-1) & ~(sub[..., :3] == haut).all(-1)
    innen[17:] = False  # darunter beginnt der Ärmel
    sub[innen] = (*haut, 255)
    for x in range(119, 126):
        c[62, x] = (*schatten, 255)  # Daumen
    c[61, 126] = (*schatten, 255)
    for y, xs in ((65, range(125, 130)), (68, range(125, 130)), (71, range(125, 130)), (72, range(116, 123))):
        for x in xs:
            if (c[y, x, :3] == haut).all():
                c[y, x] = (*schatten, 255)
    (leer,) = anhaengen(b, "taste_geben", [c])
    b.anim("taste_geben")["folge"] = [0, 0, 1, 1, 2, 2, 2, 2, 2, leer, leer, 0, 0]
    c2 = b.get("taste_geben", 2).copy()
    sub = c2[60:90, 80:122]
    for alt, neu_ in (((184, 163, 135), (90, 86, 82)), ((131, 113, 93), (73, 64, 65))):
        sub[(sub[..., :3] == alt).all(-1) & (sub[..., 3] > 0)] = (*neu_, 255)
    b.put("taste_geben", 2, c2)
    b.speichern()


def nr_1240():
    """Gepard hinlegen (A8): Einstieg 1 hatte einen anderen Sitz als der Stand (langer Schwanz oben, ohne Brustmarke,
    Pfoten weit vorn), danach stand er erst auf. Neu aus dem Gemini-Bogen: 1 = Sitz wie der Stand mit vorrutschenden
    Vorderpfoten, Schwanz am Boden, Marke am Band; dann Brust senkt sich (statt Aufstehen), dann wie bisher Ducken und
    Liegen."""
    b = bogen("gepard")
    b.put("hinlegen", 1, quelle("1239_hinlegen_1"))
    (senken,) = anhaengen(b, "hinlegen", [quelle("1239_hinlegen_2")])
    b.anim("hinlegen")["folge"] = [1, 1, 1, senken, senken, senken, 3, 3, 3, 4, 4]


def nr_1299():
    """Sitcom-Vater aufspringen (A9): Nach den Luftbildern sprangen die Füße erst nach dem Aufsetzen flach auseinander.
    Neues Landebild (Gemini) zwischen 4 und dem Abfedern: Knie gebeugt, Beine schon offen, Pantoffeln im Landewinkel."""
    b = bogen("sitcom_vater")
    (lande,) = anhaengen(b, "aufspringen", [quelle("1299_landung")])
    b.anim("aufspringen")["folge"] = [0, 1, 1, 2, 2, 3, 4, lande, lande, 1, 1, 0, 0]


def nr_1300():
    """Sitcom-Vater (A9): dose_umklammern und dose_streicheln waren fast dieselbe Silhouette. Jetzt (Gemini, ab dem Kinn
    eingesetzt, Gesicht bleibt) umklammern: Finger unter dem Flügel; streicheln: nahe Hand flach auf dem Rücken."""
    b = bogen("sitcom_vater")
    b.put("dose_umklammern", 1, einsetzen(b.get("dose_umklammern", 1), quelle("1300_umklammern"), 0, 44, b.W, b.H))
    b.put("dose_streicheln", 1, einsetzen(b.get("dose_streicheln", 1), quelle("1300_streicheln"), 0, 44, b.W, b.H))


def nr_1312():
    """Zombie ins_grab/aufstehen (A10): In ins_grab 3 stand er höher und aufrechter als davor, obwohl er einsinkt, und
    die Schuhe lagen auf der Erde. Neu (Gemini v2): Erdhügel vor den Schienbeinen, Füße dahinter; der Körper darüber
    sinkt um 10 Pixel in den Hügel. Dasselbe Bild für aufstehen 4 (Rückweg)."""
    b = bogen("zombie")
    q = quelle("1312_ins_grab_3")
    huegel = q.copy()
    huegel[:152] = 0
    koerper = q.copy()
    koerper[152:] = 0
    koerper = np.roll(koerper, 10, 0)
    neu = koerper
    m = huegel[..., 3] > 0
    neu[m] = huegel[m]
    neu = krumen_weg(neu, 4)
    b.put("ins_grab", 3, neu)
    b.put("aufstehen", 4, neu)


# ---------------------------------------------------------------- Priorität B (Gemini 19.12.)


def nr_1190():
    """Fledermann kopfüber laken_werfen 1: Finger geöffnet, das Tuch löst sich seitlich (verschwand vorher aus
    der Hand)."""
    gemini_bild("fledermann_kopfueber", "laken_werfen", 1, "b1190_laken_1")
    # Runde 6 (Sebastian 19.12. „hier vielleicht noch Zwischenschritte einbauen“): Gemini C6, erst hält er das Laken
    # zusammengeknüllt, dann schleudert er es auf, dann die offene Hand (Bild 1).
    b = bogen("fledermann_kopfueber")
    k1, k2 = anhaengen(b, "laken_werfen", [quelle("c6_laken_1"), quelle("c6_laken_2")])
    b.anim("laken_werfen")["folge"] = [0, 0, k1, k1, k1, k2, k2, 1, 1, 1, 1, 0, 0]


def nr_1226():
    """Dr. Werbepause gestank_flucht 1: Kopf so breit wie in 0 (wuchs beim Griff zur Nase), Fußaufsatz."""
    gemini_bild("dr_werbepause", "gestank_flucht", 1, "b1226_flucht_1")


def nr_1237():
    """Geier eincremen 1 (Runde 6, Sebastian 19.12. „das Gesicht muss genauer definiert werden, und was er da in den
    Flügeln hat“): Gemini C5 Pose 2. Der nahe Flügel reibt den Kopf ein, Auge und Schnabel bleiben frei, die ferne
    Hand hält die Cremetube wie im Stand (vorher wechselte sie zum Spiegel, der weiße Streifen am Flügel war unklar)."""
    b = bogen("geier")
    b.put("eincremen", 1, quelle("c5_geier_2"))
    _geier_spiegel(b)


def _geier_spiegel(b, dx=-4, dy=4):
    """Thread „Restliche Grafik“ (20.12., offen aus Runde 6): Beim Eincremen war der Spiegel weg. Der ferne Flügel
    reibt den Kopf, deshalb hält jetzt die nahe Faust Tube und Spiegel zusammen; der Spiegel (Stand Zeilen 21–35,
    x 59–69) steht schräg vor dem Flügel auf Augenhöhe der Brust, der Griff läuft in die Faust."""
    f0, c = b.get("eincremen", 0), b.get("eincremen", 1)
    for y in range(21, 36):
        for x in range(59, 70):
            if f0[y, x, 3]:
                c[y + dy, x + dx] = f0[y, x]
    for y, x in ((40, 57), (41, 56), (42, 56), (43, 55), (44, 55), (45, 54)):
        c[y, x] = (9, 4, 8, 255)
    for y, x in ((40, 58), (41, 57), (42, 57), (43, 56), (44, 56), (45, 55)):
        c[y, x] = (82, 66, 68, 255) if c[y, x, 3] else (38, 43, 68, 255)
    b.put("eincremen", 1, c)


def nr_1251():
    """Löwe schnauben 1: Körper, Bauch und Ellenbogen wie Bild 0 (vorher sank der Rumpf), nur der Schwanz geht
    hoch (aus dem alten Bild 1, an den Körper von 0 gesetzt) und die Schnaubwolke kommt dazu."""
    b = bogen("loewe")
    f0, f1 = b.get("schnauben", 0), b.get("schnauben", 1)
    g = np.roll(np.roll(f1, 10, 1), -4, 0)  # altes Bild 1 liegt 10 px links und 4 px tiefer
    n = f0.copy()
    n[172:192, :40] = 0  # alter Schwanz links unten
    n[192:, :52] = 0
    links = np.zeros(n.shape[:2], bool)
    links[:, :46] = True
    m = links & (g[..., 3] > 0) & (n[..., 3] == 0)
    n[m] = g[m]
    rechts = np.zeros(n.shape[:2], bool)
    rechts[100:160, 176:] = True
    m = rechts & (g[..., 3] > 0)
    n[m] = g[m]
    b.put("schnauben", 1, krumen_weg(n, 6))


def nr_1304():
    """Wettkandidat buntstift 2: der hochgehaltene Stift ist sichtbar lang statt eines dunklen Splitters."""
    gemini_bild("wettkandidat", "buntstift", 2, "b1304_buntstift_2")


def nr_1241():
    """Gerd Glück winken. Runden 4–10 (Gemini-Bögen, dann gezeichneter Arm) brachten keine sichtbare Verbesserung.
    Runde 11 (Sebastian 19.12. 20:22, Karte „Du machst GIFs im Gemini-Chat“): Bewegung aus Sebastians Gemini-GIF
    (quellen/stufe_c/r11_gerd_winken.png, 30 Bilder, gif_einpassen.py). Aus jedem GIF-Bild nur die Pixel, die sich
    gegenüber GIF-Bild 0 bewegen (ferner Arm, Hand), alles andere ist der Stand. Weggelassen sind die GIF-Bilder,
    in denen die Hand vor dem Gesicht liegt (8–11, 16–19). Der Mund wird rund (_gerd_mund_rund).
    Ablauf: Arm hoch (1–6), Winken hin und her (7, 12–15), Arm runter (21–26), 100 ms wie im GIF."""
    b = bogen("gerd_glueck")
    st = b.get("idle", 0)
    rf = gif.randfarbe(st)
    farben, n = np.unique(st[st[..., 3] > 0][:, :3], axis=0, return_counts=True)
    pal = farben[n >= 3]
    q = gif.streifen("r11_gerd_winken", b.W)
    neu = [st]
    for i in (1, 2, 3, 4, 5, 6, 7, 12, 13, 14, 15, 21, 22, 23, 24, 25, 26):
        d = gif.bewegt(q[i], q[0], unten=150)
        c = st.copy()
        c[d] = q[i][d]
        # nur Farben, die es im Stand gibt (Fingerspitzen bekamen sonst Rot aus dem Magenta-Rand)
        c[d & (c[..., 3] > 0), :3] = figur.auf_palette(c[d & (c[..., 3] > 0), :3][None].astype(np.float32), pal)[0]
        # violette Einzelpixel an den Fingern (Jackenfarbe neben Haut) werden Kontur
        f = c[..., :3].astype(int)
        lila = d & (c[..., 3] > 0) & (f[..., 2] > f[..., 1] + 40) & (f[..., 0] > 70)
        haut = np.all(c[..., :3] == _GERD_HAUT[:3], -1) | np.all(c[..., :3] == _GERD_SCHATTEN[:3], -1)
        c[lila & ndimage.binary_dilation(haut, np.ones((3, 3), bool)), :3] = rf
        # Sebastian 22:15: Grinsen aus dem GIF, Augen aus dem Stand. Auge immer wie im Stand; wo das GIF grinst
        # (Zähne sichtbar), der ganze Mundbereich aus dem GIF.
        c[22:30, 82:93] = st[22:30, 82:93]
        mund = q[i][30:41, 78:94]
        if ((mund[..., 0] > 220) & (mund[..., 1] > 220) & (mund[..., 3] > 0)).sum() >= 3:
            c[30:41, 78:94] = np.where(mund[..., 3:4] > 0, mund, st[30:41, 78:94])
        bleibt = d & (q[i][..., 3] == 0) & (st[..., 3] > 0)
        c[bleibt] = st[bleibt]
        neu.append(gif.saum(c, rf, ndimage.binary_dilation((c != st).any(-1))))
    a = b.anim("winken")
    for i in range(a["bilder"]):
        b.put("winken", i, neu[i])
    anhaengen(b, "winken", neu[a["bilder"]:])
    a = b.anim("winken")
    a["folge"] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 0]
    a["ms"] = 100
    _gerd_faust(b)
    _gerd_mund_rund(b)


def _gerd_mund_rund(b):
    """Sebastian 19.12. 22:41: Gerds Mund im Stand ist ein rechter Winkel (senkrechte Falte x 84, dann waagrecht
    Zeile 37). Jetzt eine Kurve: schmale Falte, die schräg in die Mundlinie läuft und vorn wieder hochbiegt (23:46:
    die dicke alte Falte mit weißem Punkt ist weg). 23:47 „auch am Kinn mit dem Glätter drüber“: Strich unter der
    Unterlippe (Zeile 40) weg, Kinnspitze gerundet (Stufen 1-1-2). Gilt Pixel für Pixel in jedem Bild, dessen Kopf
    wie im Stand liegt (bis 2 px Versatz); Pixel, die ein Bild selbst ändert (Grinsen aus dem GIF, Mundstufen),
    bleiben."""
    st = b.get("idle", 0)
    haut = st[36, 87].copy()
    dunkel = st[37, 87].copy()
    neu = st.copy()
    f = neu[..., :3].astype(int).sum(-1)
    feld = np.zeros(st.shape[:2], bool)
    feld[31:34, 82:90] = True                        # Nasenunterkante ab x 90 bleibt
    feld[34:38, 82:91] = True
    feld[40, 85:91] = True
    neu[feld & (neu[..., 3] > 0) & ((f < 200) | (f > 650))] = haut
    # 23:57 „ein bisschen runder (= flacher) und etwas kürzer“: keine senkrechte Falte mehr, flache Linie mit
    # Stufen 2-4-1, die Enden 1 px über der Mitte
    for y, x in [(36, 84), (36, 85), (37, 86), (37, 87), (37, 88), (37, 89), (36, 90)]:
        neu[y, x] = dunkel
    neu[45, 91] = 0
    neu[46, 90] = 0
    neu[45, 90] = dunkel
    ys, xs = np.nonzero((neu != st).any(-1))
    kopf = st[8:30, 70:95]
    gesehen = set()
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            if (a["von"] + i) in gesehen:
                continue
            gesehen.add(a["von"] + i)
            c = b.get(an, i)
            for dy, dx in [(y, x) for y in (0, -1, 1, -2, 2) for x in (0, -1, 1, -2, 2)]:
                if (c[8 + dy:30 + dy, 70 + dx:95 + dx] == kopf).all(-1).mean() > 0.95:
                    gleich = (c[ys + dy, xs + dx] == st[ys, xs]).all(-1)
                    c[ys[gleich] + dy, xs[gleich] + dx] = neu[ys[gleich], xs[gleich]]
                    b.put(an, i, c)
                    break


def _gerd_faust(b):
    """Runde 10 (Sebastian 19:23 „bei der rechten Hand noch bisschen die Konturen nachziehen“): Die Mikrofonhand war
    eine glatte Hautfläche. Zwei Fingerfugen in Hautschatten, fehlende Außenkontur ergänzt. In jedem Bild, in dem die
    Hand wie im Stand liegt (bis 2 px Versatz)."""
    st = b.get("idle", 0)
    hautf = (0xEC, 0xB4, 0x98)
    muster = np.all(st[60:90, 86:106, :3] == hautf, -1)
    kreuz = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    gesehen = set()
    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            if (a["von"] + i) in gesehen:
                continue
            gesehen.add(a["von"] + i)
            c = b.get(an, i)
            n, dy, dx = max((int((np.all(c[60 + y:90 + y, 86 + x:106 + x, :3] == hautf, -1) & muster).sum()), y, x)
                            for y in range(-2, 3) for x in range(-2, 3))
            if n < 0.9 * muster.sum():
                continue
            reg = c[60 + dy:90 + dy, 86 + dx:106 + dx]
            haut = np.all(reg[..., :3] == hautf, -1)
            reg[(reg[..., 3] == 0) & ndimage.binary_dilation(haut, kreuz)] = _GERD_RAND
            for y in (16, 19):
                for x in range(12, 15):
                    if haut[y, x]:
                        reg[y, x] = _GERD_SCHATTEN
            b.put(an, i, c)


_GERD_RAND = (0x26, 0x2B, 0x44, 255)
_GERD_HAUT = (0xEC, 0xB4, 0x98, 255)
_GERD_SCHATTEN = (0xB6, 0x7F, 0x76, 255)


def nr_1307():
    """Zappmann arme_ausbreiten: vorher die Arme nah am Rumpf (Gemini B15), dann weit auf; im Stand waren sie
    schon offen, so fehlte das Ausbreiten. Kopf aus dem Stand."""
    b = bogen("zappmann")
    nah = _kopf_rein(quelle("b1307_zapp_3"), b.get("idle", 0), 48, 120)
    (n,) = anhaengen(b, "arme_ausbreiten", [nah])
    b.anim("arme_ausbreiten")["folge"] = [n, n, n, 1, 1, 1, 1, 1, 0, 0]


def _ohne_krone(q):
    """Graue Krone vom Kopf nehmen (Gemini hat sie aufgesetzt, der Löwe greift sie erst in Bild 4)."""
    q = q.copy()
    r, g, bl = (q[..., k].astype(int) for k in range(3))
    oben = np.arange(q.shape[0])[:, None] < 60
    grau = (q[..., 3] > 0) & (abs(r - g) < 18) & (abs(g - bl) < 22) & (r > 90) & oben
    grau = ndimage.binary_dilation(grau) & (q[..., 3] > 0) & oben
    q[grau] = 0
    return krumen_weg(q, 6)


def nr_1200():
    """Löwe sprung_krone: Absprung mit angewinkelten Hinterläufen (Gemini B9, Bild 1) statt sofort gestreckt,
    und eine Landung auf den Vorderpfoten vor dem Griff zur Krone (Krone noch nicht auf dem Kopf)."""
    b = bogen("loewe")
    b.put("sprung_krone", 1, _ohne_krone(quelle("b1200_sprung")))
    q = _ohne_krone(quelle("b1200_landung"))
    (landung,) = anhaengen(b, "sprung_krone", [np.roll(q, 53, 0)])  # Pfoten auf den Boden
    b.anim("sprung_krone")["folge"] = [0, 0, 1, 1, 2, 2, 3, landung, landung, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4,
                                       5, 5, 5, 5, 5, 5]


def nr_90020():
    """Sitcom-Vater talk (Sebastian 19.12. „beim Vater den Mund nochmal überprüfen“): die Mundstufen kamen aus dem
    alten Posen-Reden, dort waren Zähne und Zunge ins AUGE gemalt (Zeile 24). Jetzt talk aus den Ruhebildern (Auge
    wie im Stand) mit einem Mund unter der Nase an der Profilkante (Zeilen 35–37, wie bei sitcom_vater_kiste):
    zu = Ruhebild, halb = Spalt, offen = Spalt mit Zunge. Reihenfolge der Bilder wie game/daten/mund/figuren.json
    (Bild 0–2 Atemlage 0 zu/halb/offen, 3–5 Atemlage 1)."""
    b = bogen("sitcom_vater")
    dunkel, innen, rot = (24, 20, 37, 255), (62, 39, 49, 255), (162, 38, 51, 255)
    halb = {(87, 35): dunkel, (92, 35): dunkel, (87, 36): dunkel}
    halb.update({(x, 35): innen for x in range(88, 92)})
    halb.update({(x, 36): dunkel for x in range(88, 91)})
    offen = dict(halb)
    offen.update({(88, 36): innen, (89, 36): rot, (90, 36): rot, (91, 36): innen, (87, 37): dunkel})
    offen.update({(x, 37): dunkel for x in range(88, 91)})
    ref = b.get("idle", 0)
    for atem in (0, 1):
        ruhe = b.get("idle", atem)
        ys, xs = np.where(np.any(ruhe[:60] != ref[:60], axis=2))
        dy = 0
        if len(ys):  # Atemversatz des Kopfes: beste senkrechte Verschiebung im Gesicht
            fehler = {d: int(np.any(np.roll(ref[10:50, 60:100], d, axis=0) != ruhe[10:50, 60:100], axis=2).sum())
                      for d in (-2, -1, 0, 1, 2)}
            dy = min(fehler, key=fehler.get)
        for stufe, muster in enumerate(({}, halb, offen)):
            c = ruhe.copy()
            for (x, y), farbe in muster.items():
                c[y + dy, x] = farbe
            b.put("talk", atem * 3 + stufe, c)


def nr_90023():
    """Opa-Hologramm (Sebastian 19.12. „die Beine sehen aus, als ob sie sich zwischen Knien und Stehen nicht
    entscheiden konnten“): Das Hologramm kniet jetzt eindeutig (Unterschenkel flach am Boden, Füße hinten, Gemini C4
    Pose 2), in allen Bewegungen gleich. Oberkörper ab Zeile 58 aufwärts bleibt; die Figur rückt 6 px tiefer, damit
    die Knie dort aufliegen, wo vorher die Spitze des Lichtkegels war. Zellen 62 px breit (Fuß ragt nach hinten)."""
    b = bogen("opa_hologramm")
    p2 = quelle("c4_flehen_2")
    breiter(b, 62)
    pad = (62 - p2.shape[1]) // 2
    p2 = np.pad(p2, ((0, 0), (pad, 62 - p2.shape[1] - pad), (0, 0)))
    naht, tiefer = 58, 6

    def schieben_(c, dx, dy):
        o = np.zeros_like(c)
        h, w = c.shape[:2]
        o[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = c[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
        return o

    for an, a in b.d["animationen"].items():
        for i in range(a["bilder"]):
            c = b.get(an, i)
            fehler = {dx: int(((schieben_(p2, dx, 0)[40:naht, :, 3] > 0) != (c[40:naht, :, 3] > 0)).sum())
                      for dx in range(-8, 9)}
            beine = schieben_(p2, min(fehler, key=fehler.get), 0)
            o = c.copy()
            o[naht:] = beine[naht:]
            b.put(an, i, schieben_(o, 0, tiefer))


def nr_90026():
    """Dr. Werbepause (Sebastian 19.12. „das Rennen passt nicht“): Das Rig-Rennen bewegte nur die Beine unter dem
    steifen Stand-Oberkörper. Jetzt ein gemalter Rennzyklus (Gemini C13, vier Posen: Aufsetzen, Durchschwingen,
    Flugphase, Aufsetzen des anderen Fußes), Oberkörper vorgebeugt, Megafon und Schild schwingen mit den Armen.
    Jede Pose steht zwei Bilder (8 Bilder wie vorher, 45 ms), Schrittweite in tools/schritt.py (FEST, 120 px).
    gestank_flucht endet mit Aufrichten aus der Hocke und dem ersten Laufschritt (Hand noch an der Nase)."""
    b = bogen("dr_werbepause")
    stand = b.get("idle", 0)

    def lage(c):
        a = c[..., 3] > 0
        ys, xs = np.where(a)
        return int(ys.max()), float(xs[ys < ys.min() + 25].mean())

    def schieben_(c, dx, dy):
        o = np.zeros_like(c)
        h, w = c.shape[:2]
        o[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = c[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
        return o

    s_unten, s_kopf = lage(stand)
    # Runde 7: gemalter Rennzyklus Gemini R1. Runde 8 (Sebastian 19.12. 17:48 „hier fehlt das Megafon, es sollte
    # langsamer sein, die Arme schwingen nicht mit“): neu aus Gemini R8B (vier Posen, Megafon immer vor dem Mund,
    # Schild in der anderen Hand an der Hüfte, schwingt von hinten nach vorn). R8A hielt das Schild hoch und hatte
    # steife Beine, deshalb nur Bogen B. Reihenfolge wie im Bogen: Aufsetzen mit gestrecktem Vorderbein, Standbein unter
    # dem Körper, Knie vorn hoch, Landen. Der Bogen schaut wie der Stand nach links, deshalb ungespiegelt (Runde 8
    # war gespiegelt eingebaut und rannte im Spiel rückwärts). Alle vier im selben Maßstab (0,152, Läufer so groß wie
    # der Stand), Kopf auf der x-Lage des Stands, Sohle auf der Standlinie. 150 ms je Bild statt 110; damit die
    # Beine bei 330 px/s im Takt bleiben, steht schritt in tools/schritt.py auf 200.
    folge = ["b1", "b2", "b3", "b4"]
    bilder = b.anim("rennen")["bilder"]
    for i, n in enumerate(folge):
        p = quelle(f"r8_rennen_{n}")
        u, kx = lage(p)
        c = krumen_weg(schieben_(p, int(round(s_kopf - kx)), s_unten - u), 3)
        if i < bilder:
            b.put("rennen", i, c)
        else:
            anhaengen(b, "rennen", [c])
    b.anim("rennen")["folge"] = list(range(len(folge)))
    b.anim("rennen")["ms"] = 150
    # Flucht (W4_WERB_NAR_0200 „hält sich die Nase, rennt weg“). Runde 8 (Sebastian 17:48 „ich kann mir nicht
    # vorstellen, was das darstellen soll“): vorher kniete er mit zugehaltener Nase. Neu aus Gemini R9: erst
    # zurückweichen und Nase zuhalten, das Megafon hängt vorn in derselben Hand wie im Stand, das Schild bleibt
    # hinten. Füße an der Stelle des Stands, Sohle auf der Standlinie. Danach dreht er sich wie bei jedem Gang um und
    # läuft mit „rennen“ weg (_werbepause_flucht); Megafon vorn, Schild hinten wie im Zurückweichen. Die zweite
    # R9-Pose (schon umgedreht) hatte Megafon und Schild in der anderen Hand und bleibt weg. Runde 10 (Sebastian 19:23
    # „hier scheint er mehrere Hände zu haben“): R9 Pose 1 hatte drei Arme; neu Gemini R10 mit genau zwei Armen
    # (Megafon hängt, Schild unter demselben Arm, die andere Hand hält die Nase), gespiegelt auf den Blick des Stands.
    def fuss_x(c):
        a = c[..., 3] > 0
        u = int(np.nonzero(a.any(1))[0].max())
        return float(np.nonzero(a[u - 6:u + 1].any(0))[0].mean())

    s_fuss = fuss_x(stand)
    p = quelle("r10_flucht")
    u, _ = lage(p)
    (zurueck,) = anhaengen(b, "gestank_flucht", [krumen_weg(schieben_(p, int(round(s_fuss - fuss_x(p))), s_unten - u), 3)])
    b.anim("gestank_flucht")["folge"] = [0, 0] + [zurueck] * 8
