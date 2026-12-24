#!/usr/bin/env python3
"""Prüfer an2: dichtes Sichtblatt für mehrere Animationen, nur lesen.
  python3 an2_mini.py ZIEL.png SKALA FIGUR:ANIM [FIGUR:ANIM ...]
Je Animation jede verschiedene Zelle einmal (auf den gemeinsamen Inhalt der Animation zugeschnitten, vergrößert, auf Grün),
am Ende ein Bild der Raumaufnahme aus dem Prüfblatt (Ausschnitt um die Figur). Zeilen werden bis 1950 Bildpunkte Breite gefüllt.
"""
import sys
from PIL import Image, ImageDraw
import an2_blatt as b

def main(a):
    ziel, sk = a[0], int(a[1])
    bloecke = []
    for s in a[2:]:
        f, an = s.split(":")
        zz, folge, d = b.zellen(f, an)
        if not zz:
            print("fehlt", s); continue
        kk = [im.getbbox() for _, im in zz]
        k = (max(0, min(x[0] for x in kk) - 2), max(0, min(x[1] for x in kk) - 2), max(x[2] for x in kk) + 2, max(x[3] for x in kk) + 1)
        w, h = k[2] - k[0], k[3] - k[1]
        for z, im in zz:
            ka = Image.new("RGBA", (w, h), b.GRUEN); ka.alpha_composite(im.crop(k))
            t = Image.new("RGB", (w * sk, h * sk + 11), (20, 20, 20))
            t.paste(ka.resize((w * sk, h * sk), Image.NEAREST), (0, 11))
            ImageDraw.Draw(t).text((1, 0), f"{f[4:] or 'max'} {an} {z}"[: max(6, w * sk // 6)], fill=(255, 220, 120))
            bloecke.append(t)
        rz = None
        try:
            rz = b.raumzeile(f, an, 3)
        except Exception:
            pass
        if rz:
            r = rz[1]; c = r.crop((r.width // 2 - 80, max(0, r.height - 190), r.width // 2 + 80, r.height))
            t = Image.new("RGB", (c.width, c.height + 11), (20, 20, 20)); t.paste(c, (0, 11))
            ImageDraw.Draw(t).text((1, 0), "Raum", fill=(120, 220, 255)); bloecke.append(t)
    zeilen, cur, x = [], [], 0
    for t in bloecke:
        if x + t.width + 2 > 1950 and cur:
            zeilen.append(cur); cur, x = [], 0
        cur.append(t); x += t.width + 2
    if cur: zeilen.append(cur)
    W = max(sum(t.width + 2 for t in z) for z in zeilen); H = sum(max(t.height for t in z) + 3 for z in zeilen)
    aus = Image.new("RGB", (W, H), (20, 20, 20)); y = 0
    for z in zeilen:
        x = 0
        for t in z:
            aus.paste(t, (x, y)); x += t.width + 2
        y += max(t.height for t in z) + 3
    aus.save(ziel); print(ziel, aus.size)

if __name__ == "__main__":
    main(sys.argv[1:])
