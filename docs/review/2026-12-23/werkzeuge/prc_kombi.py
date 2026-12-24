#!/usr/bin/env python3
"""Prüfer prc: ein Bild je Animation für breite Prüfblätter (nur lesen).

  python3 prc_kombi.py NR FIGUR ANIM ZIEL.png [max_zellen] [skala]

Oben main (1-fach), darunter PR (vergrößert), jeweils nur verschiedene Zellen, auf den Inhalt beschnitten;
darunter die Zeile "Raum" und "Raum ganz" unverändert aus dem fertigen Prüfblatt /home/user/pr-pruef/NR/.
"""
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import anim_vergleich as av

GRUND = (40, 110, 60, 255)


def wahl(bs, grenze):
    gesehen, aus = set(), []
    for i, b in enumerate(bs):
        k = b.tobytes()
        if k not in gesehen:
            gesehen.add(k)
            aus.append((i, b))
    if len(aus) > grenze:
        schritt = (len(aus) - 1) / (grenze - 1)
        aus = [aus[round(n * schritt)] for n in range(grenze)]
    return aus


def reihe(zellen, kasten, skala, breite=1900):
    w, h = (kasten[2] - kasten[0]) * skala, (kasten[3] - kasten[1]) * skala
    je = max(1, breite // (w + 2))
    zeilen = (max(1, len(zellen)) + je - 1) // je
    aus = Image.new("RGB", (min(max(1, len(zellen)), je) * (w + 2), zeilen * (h + 12)), (20, 20, 20))
    z = ImageDraw.Draw(aus)
    for n, (i, b) in enumerate(zellen):
        g = Image.new("RGBA", b.size, GRUND)
        g.alpha_composite(b)
        x, y = (n % je) * (w + 2), (n // je) * (h + 12)
        aus.paste(g.crop(kasten).resize((w, h), Image.NEAREST).convert("RGB"), (x, y + 12))
        z.text((x + 2, y), str(i), fill=(255, 220, 120))
    return aus


def baender(blatt):
    px = blatt.load()
    belegt = []
    for y in range(blatt.height):
        belegt.append(any(max(px[x, y]) > 45 for x in range(70, blatt.width, 3)))
    aus, start = [], None
    for y, b in enumerate(belegt + [False]):
        if b and start is None:
            start = y
        elif not b and start is not None:
            if y - start > 30:
                aus.append((start, y))
            start = None
    return aus


def main(a):
    a = [x for x in a if x != "--ganz"]
    nr, figur, anim, ziel = a[:4]
    grenze = int(a[4]) if len(a) > 4 else 8
    skala = int(a[5]) if len(a) > 5 else 2
    alt = av.bilder(av.MAIN, figur, anim)[0]
    neu, ms, _ = av.bilder(f"pr/{nr}", figur, anim)
    ks = [b.getbbox() for b in neu if b.getbbox()]
    w, h = neu[0].size
    k = (max(0, min(x[0] for x in ks) - 4), max(0, min(x[1] for x in ks) - 4), min(w, max(x[2] for x in ks) + 4), h)
    teile = []
    if alt and alt[0].size == neu[0].size:
        teile.append(reihe(wahl(alt, grenze), k, 1))
    elif alt:
        ka = [b.getbbox() for b in alt if b.getbbox()]
        k2 = (max(0, min(x[0] for x in ka) - 4), max(0, min(x[1] for x in ka) - 4), min(alt[0].width, max(x[2] for x in ka) + 4), alt[0].height)
        teile.append(reihe(wahl(alt, grenze), k2, 1))
    teile.append(reihe(wahl(neu, grenze), k, skala))
    blatt = Image.open(f"/home/user/pr-pruef/{nr}/{figur}__{anim}.png").convert("RGB")
    bd = baender(blatt)
    soll = 2 + (1 if alt else 0)  # (main), PR, [Raum], Raum ganz
    raum = bd[len(bd) - 2] if len(bd) > soll else None
    ganz = bd[-1] if len(bd) >= soll else None
    breite = max(t.width for t in teile)
    if raum:
        r = blatt.crop((60, raum[0], blatt.width, raum[1]))
        r = r.crop((0, 0, min(r.width, 1900), r.height))
        teile.append(r)
    if ganz and (not raum or "--ganz" in sys.argv):
        teile.append(blatt.crop((60, ganz[0], 60 + 660, ganz[1])))
    aus = Image.new("RGB", (max(t.width for t in teile), sum(t.height + 4 for t in teile)), (20, 20, 20))
    y = 0
    for t in teile:
        aus.paste(t, (0, y))
        y += t.height + 4
    aus.save(ziel)
    print(ziel, aus.size, "main", len(alt), "PR", len(neu), "Bilder,", ms, "ms; Bänder", len(bd), "Kasten", k)


if __name__ == "__main__":
    main(sys.argv[1:])
