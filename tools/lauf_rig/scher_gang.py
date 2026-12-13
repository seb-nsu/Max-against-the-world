"""Scher-Gang für Figuren mit weiter Hose (Sitcom-Vater, Prüffunde 1217/1218, Sebastian 13.12.2026): Das Teile-Rig
malt die Hosenbeine aus einem schmalen Streifen nach und sah dadurch anders aus als der Stand. Hier bleiben Hose
und Hausschuh pixelgenau aus dem Stand: das Hosenbein (Zeilen huefte..saum) wird je Bild um die Hüfte geschert,
der Schuh fährt mit dem Saum mit, das Schwungbein hebt sich etwas (ganzes Bein nach oben, oben verdeckt die Weste).
Das ferne Bein ist dasselbe Bein, abgedunkelt und leicht nach hinten versetzt. Im Schwung knickt das Knie ein (der
Unterschenkel hängt zurück), der Oberkörper sinkt bei gespreizten Beinen weich ab.

Eingabe <ordner>/konfig.json, Abschnitt "scher": {"huefte": Zeile, "saum": letzte Hosenzeile, "schuh": [x0, y0, x1, y1]
des nahen Schuhs im Stand, "schuh_frei": [[x, y bis], …] Spalten ab x bis Zeile y gehören nicht zum Schuh,
"bein_frei": [[x, y ab], …] dasselbe für das Hosenbein, "trennlinie": [[y, x], …] Kontur zwischen nahem und
fernem Bein im Stand (rechts davon fällt weg; das ferne Bein ist das abgedunkelte nahe),
"ausschlag": px am Saum, "heben": px, "knie": Zeile, "knick": px (Unterschenkel im Schwung zurück),
"federn": px (Oberkörper bei gespreizten Beinen tiefer), "fern_dx": px, "fern_dunkel": Faktor, "bilder": n}.
Schreibt <ordner>/gehen_scher.png (n Zellen in Standgröße nebeneinander).

Aufruf: python3 tools/lauf_rig/scher_gang.py <ordner>/konfig.json
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image


def main():
    kp = Path(sys.argv[1])
    k = json.loads(kp.read_text(encoding="utf-8"))
    s = k["scher"]
    st = np.asarray(Image.open(kp.parent / k["stand"]).convert("RGBA"))
    H, W = st.shape[:2]
    hy, sy = s["huefte"], s["saum"]
    rumpf = st.copy()
    rumpf[hy:] = 0
    bein = np.zeros_like(st)
    bein[hy:sy + 1] = st[hy:sy + 1]
    if "trennlinie" in s:                   # der Stand zeigt beide Beine übereinander: nur das nahe Bein bis zur Linie
        ys_, xs_ = zip(*s["trennlinie"])
        umriss = np.array(s.get("umriss", [38, 43, 68]), np.uint8)
        for y in range(ys_[0], sy + 1):
            x = int(round(np.interp(y, ys_, xs_)))
            bein[y, x + 1:] = 0
            if bein[y, x, 3] and int(bein[y, x, :3].astype(int).sum()) > 200:   # Schnittkante bekommt Kontur
                bein[y, x, :3] = umriss
    for fx, fy in s.get("bein_frei", []):    # ab Spalte fx, ab Zeile fy: ferner Schuh des Stands, nicht Hose
        bein[fy:sy + 1, fx:] = 0
    x0, y0, x1, y1 = s["schuh"]
    schuh = np.zeros_like(st)
    schuh[y0:y1, x0:x1] = st[y0:y1, x0:x1]
    for fx, fy in s.get("schuh_frei", []):
        schuh[y0:fy + 1, fx:x1] = 0
    n = s.get("bilder", 8)
    zellen = []
    for i in range(n):
        p = 2 * math.pi * i / n
        bild = np.zeros_like(st)
        lagen = []
        for seite, phase in (("fern", math.pi), ("nah", 0.0)):
            off = s["ausschlag"] * math.sin(p + phase)                  # Saum vor (+) oder zurück (−)
            schwung = max(0.0, math.cos(p + phase))                     # Schwungbein: Fuß wandert nach vorn
            heben = int(round(s["heben"] * schwung))
            knick = s.get("knick", 0) * schwung                           # Unterschenkel hängt im Schwung zurück
            lagen.append((seite, off, heben, knick))
        kn = s.get("knie", sy)
        for seite, off, heben, knick in lagen:
            schicht = np.zeros_like(st)
            for y in range(hy, sy + 1):
                dx = int(round(off * (y - hy) / (sy - hy) - (knick * (y - kn) / (sy - kn) if y > kn else 0)))
                zeile = np.roll(bein[y], dx, axis=0)
                ziel = y - heben
                m = zeile[:, 3] > 0
                schicht[ziel][m] = zeile[m]
            dxs = int(round(off - knick))
            sch = np.roll(np.roll(schuh, dxs, axis=1), -heben, axis=0)
            m = sch[..., 3] > 0
            schicht[m] = sch[m]
            if seite == "fern":                # nach unten zunehmend nach hinten, oben deckungsgleich mit dem nahen Bein
                for y in range(hy - heben, H):
                    schicht[y] = np.roll(schicht[y], int(round(s["fern_dx"] * min(1.0, (y - hy) / (sy - hy)))), axis=0)
                schicht[..., :3] = (schicht[..., :3] * s["fern_dunkel"]).astype(np.uint8)
            m = schicht[..., 3] > 0
            bild[m] = schicht[m]
        federn = int(round(s.get("federn", 1) * math.sin(p) ** 2))   # Beine gespreizt: Oberkörper tiefer, weich
        r = np.roll(rumpf, federn, axis=0)
        m = r[..., 3] > 0
        bild[m] = r[m]
        zellen.append(bild)
    Image.fromarray(np.concatenate(zellen, 1)).save(kp.parent / "gehen_scher.png", optimize=True)
    print("gehen_scher", n, "Bilder", W, "x", H)


if __name__ == "__main__":
    main()
