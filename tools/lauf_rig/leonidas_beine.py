"""Leonidas, Gang und Rückwärtsgang: Beine im Schnitt des Stands (Animationsprüfung 24.12.2026).

Das Lauf-Rig (bein_rig.py) zeichnete weite Hosen mit schwarzen Kanten, ein dunkelgrünes hinteres Bein und kleine
Schuhe. Hier kommen nur noch die Gelenkwinkel von dort. Gezeichnet wird wie im Stand: Trainingshose, die sich zum
Bündchen verjüngt, Streifen am nahen Bein, Schatten hinten, die Sandale des Stands in voller Größe. Das ferne Bein
ist dunkelblau wie beim Losrennen. Körper und Kopf sind die des Stands.

Ausgabe: Streifen mit 8 Bildern (vorwärts) nach tools/nacharbeit/quellen/stufe_c/pl20_leonidas_gang.png.
Einbau: tools/nacharbeit/gifs20_pixellab.py leonidas (rueckwaerts = dieselben Bilder rückwärts).
Aufruf: python3 tools/lauf_rig/leonidas_beine.py
"""
import contextlib
import io
import json
import math
import runpy
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
from gifs20_pixellab import QUELLEN, UNTEN, Bogen, rosa_weg, sohle  # noqa: E402

RIG = R / "tools/lauf_rig/figuren/leonidas"
KONTUR, WEISS = (24, 20, 37), (255, 255, 255)
BLAU, SCHATTEN = (0, 153, 219), (18, 78, 137)
HAUT, HAUT2, LEDER = (228, 166, 114), (184, 111, 80), (115, 62, 57)
OBER, UNTER = 35, 31                         # Längen Hüfte–Knie, Knie–Bündchen
RADIUS = ((0, 13.5), (0.45, 11.0), (0.8, 9.0), (1, 6.5))  # halbe Beinbreite von der Hüfte bis zum Bündchen
HUEFTE = {"nah": (98, 137), "fern": (112, 137)}
BODEN = {"nah": 222, "fern": 219}            # unterste Schuhzeile; das ferne Bein steht etwas weiter hinten
SCHUH = (slice(203, 220), slice(112, 149))   # Sandale im Stand
KNOECHEL = (121 - 112, 0)
SOHLE = 15                                   # Zeilen vom Knöchel bis unter die Sohle
BREITE = 256


def winkel():
    """Gelenkwinkel je Bild aus dem Lauf-Rig (wie Nr 1010: Schwungfuß hebt über den Standfuß)."""
    k = json.loads((RIG / "konfig.json").read_text(encoding="utf-8"))
    for s in ("stand", "bein_bild", "winkel"):
        k[s] = str((RIG / k[s]).resolve())
    k["knie_schwung"] = 0.3
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "konfig.json"
        p.write_text(json.dumps(k), encoding="utf-8")
        alt, sys.argv = sys.argv, ["bein_rig.py", str(p), "gang"]
        with contextlib.redirect_stdout(io.StringIO()):
            g = runpy.run_path(str(R / "tools/lauf_rig/bein_rig.py"))
        sys.argv = alt
    return [lage[4] for lage in g["lagen"]]


def gelenke(w, huefte):
    o, u, _ = w
    knie = (huefte[0] + math.sin(o) * OBER, huefte[1] + math.cos(o) * OBER)
    return knie, (knie[0] + math.sin(u) * UNTER, knie[1] + math.cos(u) * UNTER)


def schuh_drehen(schuh, phi):
    """Sandale um den Knöchel drehen; gibt (Bild, Knöchel im Bild) zurück."""
    g = np.zeros((90, 90, 4), np.uint8)
    h, b = schuh.shape[:2]
    g[45:45 + h, 45 - KNOECHEL[0]:45 - KNOECHEL[0] + b] = schuh
    return np.asarray(Image.fromarray(g).rotate(math.degrees(phi), resample=Image.NEAREST, center=(45, 45)))


def bein(form, w, huefte, schuh, nah):
    """Ein Bein als eigene Ebene mit geschlossener Kontur."""
    h, b = form
    yy, xx = np.mgrid[0:h, 0:b].astype(float)
    knie, saum = gelenke(w, huefte)
    # weiche Mittellinie: Knie ausgerundet
    p = np.array([huefte, knie, saum], float)
    t = np.linspace(0, 1, 60)[:, None]
    m = (p[0] + p[2]) / 2
    kontroll = p[1] + (p[1] - m) * 0.55
    linie = (1 - t) ** 2 * p[0] + 2 * t * (1 - t) * kontroll + t ** 2 * p[2]
    d = np.hypot(xx[..., None] - linie[:, 0], yy[..., None] - linie[:, 1])
    r = np.interp(t[:, 0], *zip(*RADIUS))
    i = (d - r).argmin(-1)
    innen = np.take_along_axis(d, i[..., None], -1)[..., 0] <= r[i]
    richtung = np.gradient(linie, axis=0)
    richtung /= np.hypot(*richtung.T)[:, None]
    # vorn positiv
    s = (xx - linie[i, 0]) * richtung[i, 1] - (yy - linie[i, 1]) * richtung[i, 0]
    laengs = (xx - linie[-1, 0]) * richtung[-1, 0] + (yy - linie[-1, 1]) * richtung[-1, 1]
    innen &= laengs <= 0
    c = np.zeros((h, b, 4), np.uint8)
    c[innen] = (*(BLAU if nah else SCHATTEN), 255)
    if nah:
        c[innen & (s < -r[i] + 2.2), :3] = SCHATTEN
        c[innen & (s >= -r[i] + 2.2) & (s < -r[i] + 3.2), :3] = KONTUR
        c[innen & (s >= -r[i] + 3.2) & (s < -r[i] + 5.2), :3] = WEISS
        c[innen & (s >= -r[i] + 5.2) & (s < -r[i] + 6.2) & (i > 25), :3] = SCHATTEN
    # Bündchen
    ri = richtung[-1]
    q = (xx - linie[-1, 0]) * ri[1] - (yy - linie[-1, 1]) * ri[0]
    bund = (laengs > 0) & (laengs <= 5) & (np.abs(q) <= 6.3)
    c[bund] = (*(BLAU if nah else SCHATTEN), 255)
    c[bund & (q < -2.5), :3] = SCHATTEN
    c[bund & (laengs <= 1), :3] = KONTUR
    a = c[..., 3] > 0
    ring = ndimage.binary_dilation(a, ndimage.generate_binary_structure(2, 1)) & ~a
    c[ring] = (*KONTUR, 255)
    # Schuh darunter, Knöchel am Bündchen
    fx, fy = linie[-1] + ri * 5
    e = np.zeros_like(c)
    x0, y0 = int(round(fx)) - 45, int(round(fy)) - 45
    e[y0:y0 + 90, x0:x0 + 90] = schuh[:h - y0]
    frei = c[..., 3] == 0
    c[frei] = e[frei]
    return c


def main():
    b = Bogen("leonidas")
    st = rosa_weg(sohle(b.get("idle", 0).copy()))
    hoch = 20
    h = b.H + UNTEN + hoch
    x0 = (BREITE - b.W) // 2
    schuh = st[SCHUH].copy()
    schuh[:, :1] = 0
    blau = (schuh[..., 2] > schuh[..., 0].astype(int) + 60)
    schuh[blau] = 0
    schuh_fern = schuh.copy()
    for alt, neu in ((LEDER, (76, 42, 45)), (HAUT2, (140, 82, 62)), (HAUT, HAUT2)):
        schuh_fern[(schuh[..., :3] == alt).all(-1), :3] = neu
    # Rumpf bis unter den Jackensaum; darunter die Hose nur zwischen den Hüften
    rumpf = np.zeros((h, BREITE, 4), np.uint8)
    rumpf[hoch:hoch + 138, x0:x0 + b.W] = st[:138]
    bilder = []
    for w in winkel():
        saum = {s: gelenke(w[s], HUEFTE[s])[1][1] + 5 for s in ("fern", "nah")}
        dy = int(math.floor(min(BODEN[s] - saum[s] - SOHLE for s in saum)))   # Standfuß flach auf den Boden
        ebenen = {}
        for s, bild in (("fern", schuh_fern), ("nah", schuh)):
            for q in np.linspace(1, 0, 21):       # Fuß nur so weit kippen, dass er nicht unter den Boden dreht
                ebenen[s] = schuh_drehen(bild, w[s][2] * q)
                unten = np.nonzero(ebenen[s][..., 3].any(1))[0].max() - 45
                if saum[s] + dy + unten <= BODEN[s]:
                    break
        c = np.zeros((h, BREITE, 4), np.uint8)
        for s in ("fern", "nah"):
            hx, hy = HUEFTE[s]
            e = bein((h, BREITE), w[s], (hx + x0, hy + hoch + dy), ebenen[s], s == "nah")
            c[e[..., 3] > 0] = e[e[..., 3] > 0]
        r = np.roll(rumpf, dy, axis=0)
        c[r[..., 3] > 0] = r[r[..., 3] > 0]
        bilder.append(c)
        print(dy, end=" ")
    Image.fromarray(np.concatenate(bilder, 1)).save(QUELLEN / "pl20_leonidas_gang.png")
    print("->", QUELLEN / "pl20_leonidas_gang.png")


if __name__ == "__main__":
    main()
