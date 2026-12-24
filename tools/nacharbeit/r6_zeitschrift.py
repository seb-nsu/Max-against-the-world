"""Review 23.12., R6-W4-119: Schrift der Programmzeitschrift ohne die Gemini-Quelle neu setzen (Cloud).

Die alte Schrift wird aus den fertigen Bildern genau herausgerechnet (gleiche Schriftart, gleiche Stellen) und mit
dem Papier links und rechts davon gefüllt; danach setzt tools/nahansichten_welt4_schrift.py die neue Schrift. Am PC
ergibt der volle Lauf jenes Werkzeugs dasselbe aus der Quelle. Läuft nur auf der alten Fassung, sonst bricht es ab.

Aufruf:  python3 tools/nacharbeit/r6_zeitschrift.py"""
import copy
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import nahansichten_welt4_schrift as schrift  # noqa: E402

LEER = (255, 0, 255)


def alte_texte(sprache):
    t = copy.deepcopy(schrift.T[sprache])
    if sprache == "de":
        t["zellen"][1][3] = t["zellen"][4][3] = "Werbung"
    if sprache == "en":
        t["sender"][3] = "SPOOKY"
        t["zeiten"] = [z.replace("pm", " pm") for z in t["zeiten"]]
        t["zellen"][4][0] = "Capi-|tolis"
        titel, kurz, _ = t["kaesten"][1]
        t["kaesten"][1] = (titel, kurz, "With Gerd Lucky and|the junk expert.")
    return t


def main():
    for sprache, name in (("de", "programmzeitschrift.png"), ("en", "programmzeitschrift_en.png")):
        pfad = schrift.Z / name
        a = np.asarray(Image.open(pfad).convert("RGB")).copy()
        im, d = schrift.neu(np.full_like(a, LEER))
        schrift.zeitschrift_schrift(d, alte_texte(sprache), schrift.schreiben, [43] * 5)
        alt = np.asarray(im)
        maske = (alt != LEER).any(2)
        gleich = (alt[maske] == a[maske]).all(1).mean()
        if gleich < 0.99:
            sys.exit(f"{name}: alte Schrift nicht gefunden ({gleich:.0%} gleich), schon umgesetzt?")
        for y in range(a.shape[0]):
            frei = np.nonzero(~maske[y])[0]
            for x in np.nonzero(maske[y])[0]:
                a[y, x] = a[y, frei[np.abs(frei - x).argmin()]]
        im, d = schrift.neu(a)
        schrift.zeitschrift_schrift(d, schrift.T[sprache])
        im.save(pfad)
        print("geschrieben:", name)


if __name__ == "__main__":
    main()
