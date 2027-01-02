"""Prüft, ob die Käsemaske in game/grafik/figuren/max_kaesemann.png auf Max' Gesicht sitzt (Durchsicht 4.12.).

Je Bild einer Bewegung aus max.png und dasselbe Bild derselben Bewegung im Käsemann-Blatt (eigene Gesten aus
gesten_w4.py bleiben außen vor) wird die Maske gesucht: Pixel,
die gegenüber max.png die Maskenfarben aus tools/grafik_w4/kaesemann.py tragen. Fehler, wenn
- ein Maskenteil nicht an Haut oder Haar von Max grenzt (Maske auf Kater, Hoodie, Gegenstand),
- die Maskenmitte außerhalb von Max' Kopf liegt (Haarrahmen aus kaesemann.kopf_von_max, nach unten bis
  zum Kinn erweitert) oder unter der Kopfmitte,
- das Maskenfeld überwiegend (über 65 %) auf Haar liegt (Maske auf dem Schopf statt auf den Augen),
- ein Bild mit Haar, aber ohne Maske, nicht in AUGE_FEST als "keine" steht und keine Haut im Kopf zeigt, ist kein
  Fehler (Rücken, Kapsel); umgekehrt ist eine Maske ohne Max' Kopf ein Fehler.

Aufruf: python3 tools/kaesemann_pruefen.py [blatt.png]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL / "tools" / "grafik_w4"))
import kaesemann as K  # noqa: E402

# Neue Max-Bilder seit P22 (22.12.2026). Der Käsemann behält seine alten Bilder, gespielt werden sie nur in Welt 1 bis 3
# mit dem normalen Max; ein Vergleich Bild für Bild passt darum nicht mehr.
# diskus und hinsetzen (24.12.2026, PR 181) macht der Käsemann im Spiel nie; Sebastian: nur nachziehen, was vorkommt.
# lichtroehre_schwingen (26.12.2026): der Käsemann hat seit der siebten Nacharbeit eigene Bilder (18 statt der von Max),
# Maske in jedem Bild vergrößert angesehen.
# werfen (01.01.2027): Max wirft seit heute eine Schale aus der Hand, der Käsemann holt seine Banane aus der Tasche.
NUR_MAX = ("tasche", "sneaker", "wenden", "diskus", "hinsetzen", "lichtroehre_schwingen", "werfen")
# Ab dieser Bildnummer hat der Käsemann eigene Zwischenbilder (30.12.2026, PixelLab), der Vergleich mit Max passt dort
# nicht. Alle neun Bilder vergrößert angesehen.
EIGENE_AB = {"aufheben": 8}
# Von hinten liegt das Band der Maske mit seinem Knoten im Haar (25.12.2026)
RUECKEN = ("gehen_hinten",)
# Hier verdeckt sein Arm den Kopf oder das Maskenfeld; vergrößert angesehen (31.12.2026)
VERDECKT = ("kopf_kratzen", "gaehnen")
# Seit 31.12.2026 (Sebastian: „maske passt nicht“) ist die Maske an jedem Kopf neu gesetzt, mit eigenen Farben:
# Käse hell und schattiert. Rand und Band haben die Farbe der Kontur und zählen hier nicht.
KAESE = [(253, 200, 52), (227, 147, 42)]
MASKE = [K.GELB, K.GELB_D, K.GELB_K, *KAESE]


def pruefen(blatt):
    d = json.loads((K.DATEN / "max.json").read_text(encoding="utf-8"))
    dk = json.loads((K.DATEN / "max_kaesemann.json").read_text(encoding="utf-8"))
    w, h = d["bild"]
    sp, spk = int(d.get("spalten", 0)) or 10 ** 6, int(dk.get("spalten", 0)) or 10 ** 6
    mx = np.asarray(Image.open(K.FIG / "max.png").convert("RGBA"))
    km = np.asarray(Image.open(blatt).convert("RGBA"))
    # Bildpaare je Animation: Max-Bild i und Käsemann-Bild i derselben Bewegung (die Zellen müssen nicht gleich
    # liegen, seit Max-Bewegungen Zwischenbilder bekommen und dafür umziehen, Stufe C 13.12.)
    paare, ruecken = set(), set()
    for name, ak in dk["animationen"].items():
        am = d["animationen"].get(name)
        if am is None or name in NUR_MAX or name in VERDECKT:
            continue
        for i in range(min(int(am["bilder"]), int(ak["bilder"]), EIGENE_AB.get(name, 10 ** 6))):
            paare.add((int(am["von"]) + i, int(ak["von"]) + i))
            if name in RUECKEN:
                ruecken.add(int(ak["von"]) + i)
    gesamt = len(paare)
    fehler, mit = [], 0
    for nm, n in sorted(paare, key=lambda p: p[1]):
        r, c = divmod(nm, sp)
        rk, ck = divmod(n, spk)
        a = mx[r * h:(r + 1) * h, c * w:(c + 1) * w]
        b = km[rk * h:(rk + 1) * h, ck * w:(ck + 1) * w]
        neu = (b[..., :3] != a[..., :3]).any(-1) & (a[..., 3] > 0)
        gelb = np.zeros(neu.shape, bool)
        for f in MASKE:
            gelb |= K.farbe(b, f)
        maske = neu & gelb
        if not maske.any():
            continue
        mit += 1
        k = K.kopf_von_max(a)
        if k is None:
            fehler.append(f"Bild {n}: Maske, aber kein Kopf von Max")
            continue
        kopf, (oben, unten, links, rechts) = k
        grund = kopf | K.haut(a)
        nachbar = ndimage.binary_dilation(grund)
        lab, teile = ndimage.label(maske, structure=np.ones((3, 3)))
        for i in range(1, teile + 1):
            teil = lab == i  # die losen Enden des Knotens wehen neben dem Kopf, aber dicht am übrigen Band
            if teil.sum() < 0.25 * maske.sum() and (ndimage.binary_dilation(teil, iterations=8) & maske & ~teil).any():
                continue
            if not (nachbar & teil).any():
                ys, xs = np.nonzero(teil)
                fehler.append(f"Bild {n}: Maskenteil bei y{int(ys.mean())} x{int(xs.mean())} grenzt nicht an Haut oder Haar")
        feld = neu & np.logical_or.reduce([K.farbe(b, f) for f in (K.GELB, K.GELB_D, *KAESE)])
        if not feld.any():
            fehler.append(f"Bild {n}: nur Band, kein Maskenfeld")
            continue
        fy, fx = np.nonzero(feld)
        my, mxx = float(fy.mean()), float(fx.mean())
        kinn = unten + 12
        if not (oben <= my <= oben + (kinn - oben) * 0.75 and links - 4 <= mxx <= rechts + 8):
            fehler.append(f"Bild {n}: Maskenmitte y{my:.0f} x{mxx:.0f} nicht in der oberen Kopfhälfte "
                          f"(Kopf y{oben}-{kinn} x{links}-{rechts})")
        haar = int(kopf[feld].sum())
        if n not in ruecken and haar > 0.65 * feld.sum():
            fehler.append(f"Bild {n}: Maskenfeld liegt im Haar ({haar}/{int(feld.sum())})")
    return fehler, mit, gesamt


def main():
    blatt = Path(sys.argv[1]) if len(sys.argv) > 1 else K.FIG / "max_kaesemann.png"
    fehler, mit, gesamt = pruefen(blatt)
    for f in fehler:
        print("FEHLER", f)
    print(f"Käsemaske: {mit} von {gesamt} Bildern mit Maske, {len(fehler)} Fehler")
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
