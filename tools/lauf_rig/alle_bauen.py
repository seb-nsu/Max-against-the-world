"""Alle Gänge aus tools/lauf_rig/figuren/ neu bauen, prüfen und mit dem Sheet im Spiel vergleichen (AP-00).
Ersetzt E:/Claude/Spiele-Basis/assets/max/quelle/3d/skripte/alle_v2.sh.

Aufruf:  python3 tools/lauf_rig/alle_bauen.py [figur …]
Je Figur: Zeile aus pruefung.txt, Zahl der Bilder mit zwei Beinen, und ob die 8 Bilder pixelgleich (nach
Zuschnitt auf den Umriss) im Spiel-Sheet stehen. „anders“ heißt: im Spiel steckt eine spätere Fassung (Opa mit
12 Bildern, Zeldina, Maklerin, Moderwort, Waldemar), die Konfiguration hier ist der Stand vom 15.11.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import beine_pruefen as bp  # noqa: E402

# Figur im Rig-Ordner: (Ausgabe-Stamm, Figur im Spiel, Animation im Spiel)
FIGUREN = {
    "max": ("gehen2", "max", "walk"), "max_barfuss": ("barfuss2", "max", "barfuss"),
    "opa": ("gehen2", "opa", "walk"), "humbert": ("gehen2", "humbert", "walk"),
    "rotkaeppchen": ("gehen2", "rotkaeppchen", "walk"), "zeldina": ("gehen2", "zeldina", "walk"),
    "alwin": ("gehen2", "alwin", "walk"), "schmied": ("gehen2", "schmied", "walk"),
    "stabmacher": ("gehen2", "stabmacher", "walk"), "maklerin": ("gehen2", "maklerin", "walk"),
    "goblin_1": ("gehen2", "goblin_1", "walk"), "grimmzahn": ("gehen2", "grimmzahn", "walk"),
    "goblin_2": ("gehen2", "goblin_2", "walk"), "gollo": ("gehen2", "gollo", "walk"),
    "moderwort": ("gehen2", "moderwort", "walk"), "waldemar": ("gehen2", "waldemar", "walk"),
    "faehrmann": ("gehen2", "faehrmann", "walk"), "hermes": ("joggen2", "hermes", "joggen"),
    "archimedes_handtuch": ("heureka2", "archimedes_handtuch", "heureka"),
    "toadi": ("rennen2", "toadi", "walk"),
}


def umriss(a):
    m = a[..., 3] > 0
    ys, xs = np.nonzero(m)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1].tobytes() if len(ys) else b""


def main():
    nur = sys.argv[1:] or list(FIGUREN)
    for fid in nur:
        stamm, figur, anim = FIGUREN[fid]
        ordner = HIER / "figuren" / fid
        r = subprocess.run([sys.executable, str(HIER / "bein_rig.py"), str(ordner / "konfig.json"), stamm],
                           capture_output=True, text=True)
        if r.returncode:
            print(f"{fid}: FEHLER {r.stderr.strip().splitlines()[-1]}")
            continue
        pr = (ordner / "pruefung.txt").read_text(encoding="utf-8").splitlines()
        zwei = sum("sichtbare Beine 2" in z for z in pr)
        s = np.asarray(Image.open(ordner / f"{stamm}.png").convert("RGBA"))
        n = json.loads((ordner / "konfig.json").read_text(encoding="utf-8")).get("bilder", 8)
        w = s.shape[1] // n
        rig = {umriss(s[:, i * w:(i + 1) * w]) for i in range(n)}
        d, im = bp.sheet(figur)
        spiel = bp.bilder(d, im, anim)
        gleich = sum(umriss(b) in rig for b in spiel)
        status = "pixelgleich" if gleich == len(spiel) == n else f"anders ({gleich} von {len(spiel)} Bildern gleich)"
        print(f"{fid:20} {zwei}/{n} mit 2 Beinen | Spiel {figur}.{anim}: {status} | {pr[1] if len(pr) > 1 else ''}")


if __name__ == "__main__":
    main()
