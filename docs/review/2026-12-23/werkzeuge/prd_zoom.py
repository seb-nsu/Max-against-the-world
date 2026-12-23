#!/usr/bin/env python3
"""Prüfer prd: eine Ansicht je Animation (nur lesen).

  python3 prd_zoom.py NR FIGUR ANIM ZIEL.png [--ganz] [--skala N] [--oben A] [--ohne-raum] [--nur i,j,k] [--main]

Block 1: Stand (idle auf main, lila) und alle verschiedenen Zellen der PR-Folge auf Grün, Oberkörper (Anteil --oben
         der Figurhöhe, Vorgabe 0.66) in --skala (Vorgabe 3). --ganz zeigt die ganze Figur.
Block 2: ganze Figur 1-fach, alle verschiedenen Zellen (für Beine, Füße, Silhouette), entfällt bei --ganz.
Block 3: Zeilen "Raum" und "Raum ganz" aus dem Prüfblatt /home/user/pr-pruef/NR, auf die Breite verkleinert.
Beschriftung = erstes Bild der Folge mit dieser Zelle, dahinter wie oft die Zelle in der Folge vorkommt.
Dazu Zahlen: Unterschied der Beine (unteres Drittel) zum Stand je Zelle, Farben außerhalb der Stand-Palette.
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_vergleich as av

BREITE = 1960
GRUEN = (40, 110, 60, 255)
LILA = (150, 60, 150, 255)


def opt(a, name, vorgabe=None, typ=str):
    if name in a:
        i = a.index(name)
        w = typ(a[i + 1])
        del a[i:i + 2]
        return w
    return vorgabe


def einzeln(bs):
    gesehen, wahl = {}, []
    for i, b in enumerate(bs):
        k = b.tobytes()
        if k in gesehen:
            gesehen[k][2] += 1
            continue
        e = [i, b, 1]
        gesehen[k] = e
        wahl.append(e)
    return wahl


def raumteil(nr, figur, anim, breite):
    p = f"/home/user/pr-pruef/{nr}/{figur}__{anim}.png"
    if not os.path.exists(p):
        return None
    im = Image.open(p).convert("RGB")
    # Zeilen finden: Spalte 66..400 ist außerhalb der Zeilen dunkel (Blattgrund)
    px = im.load()
    belegt = []
    for y in range(14, im.height):
        belegt.append(any(sum(px[x, y]) > 110 for x in range(70, min(400, im.width), 6)))
    seg, start = [], None
    for i, b in enumerate(belegt):
        if b and start is None:
            start = i
        if not b and start is not None:
            if i - start > 30:
                seg.append((start + 14, i + 14))
            start = None
    if start is not None:
        seg.append((start + 14, im.height))
    if len(seg) < 2:
        return None
    # die letzten zwei Zeilen sind Raum und Raum ganz, wenn es eine Aufnahme gibt (ganz = 360 hoch)
    letzte = seg[-1]
    if letzte[1] - letzte[0] < 300:
        return None
    r = seg[-2]
    raum = im.crop((66, r[0], im.width, r[1]))
    bb = raum.point(lambda v: 255 if v > 40 else 0).getbbox()
    if bb:
        raum = raum.crop((0, 0, bb[2], raum.height))
    ganz = im.crop((66, letzte[0], 66 + 640, letzte[1]))
    ganz = ganz.resize((int(ganz.width * 0.75), int(ganz.height * 0.75)), Image.LANCZOS)
    f = min(1.0, ganz.height / raum.height)
    raum = raum.resize((int(raum.width * f), int(raum.height * f)), Image.LANCZOS)
    platz = breite - ganz.width - 8
    if raum.width > platz:
        x0 = (raum.width - platz) // 2
        raum = raum.crop((x0, 0, x0 + platz, raum.height))
    aus = Image.new("RGB", (breite, max(raum.height, ganz.height)), (20, 20, 20))
    aus.paste(raum, (0, 0))
    aus.paste(ganz, (raum.width + 8, 0))
    return aus


def main(a):
    ganz = "--ganz" in a
    ohne_raum = "--ohne-raum" in a
    main_ref = "--main" in a
    a = [x for x in a if x not in ("--ganz", "--ohne-raum", "--main")]
    skala = opt(a, "--skala", 3, int)
    oben = opt(a, "--oben", 0.66, float)
    nur = opt(a, "--nur")
    nr, figur, anim, ziel = a[:4]
    ref = av.MAIN if main_ref else f"pr/{nr}"
    bs, ms, an = av.bilder(ref, figur, anim)
    if not bs:
        print("nichts gefunden")
        return 1
    stand = av.bilder(av.MAIN, figur, "idle")[0][0]
    wahl = einzeln(bs)
    if nur:
        idx = {int(x) for x in nur.split(",")}
        wahl = [e for e in wahl if e[0] in idx]
    # gemeinsamer Kasten
    k = list(stand.getbbox())
    for _, b, _ in wahl:
        bb = b.getbbox()
        if bb:
            k = [min(k[0], bb[0]), min(k[1], bb[1]), max(k[2], bb[2]), max(k[3], bb[3])]
    k = [max(0, k[0] - 2), max(0, k[1] - 2), min(stand.width, k[2] + 2), min(stand.height, k[3])]
    sk = stand.getbbox()
    y_unten = k[3] if ganz else min(k[3], sk[1] + int((sk[3] - sk[1]) * oben))
    kasten = (k[0], k[1], k[2], y_unten)
    zw, zh = (kasten[2] - kasten[0]) * skala, (kasten[3] - kasten[1]) * skala
    zellen = [(-1, stand, 0)] + [tuple(e) for e in wahl]
    je = max(1, BREITE // (zw + 3))
    reihen = (len(zellen) + je - 1) // je
    teile = []
    b1 = Image.new("RGB", (BREITE, reihen * (zh + 13)), (20, 20, 20))
    z = ImageDraw.Draw(b1)
    for n, (i, b, anz) in enumerate(zellen):
        g = Image.new("RGBA", b.size, LILA if i < 0 else GRUEN)
        g.alpha_composite(b)
        g = g.crop(kasten).resize((zw, zh), Image.NEAREST).convert("RGB")
        x, y = (n % je) * (zw + 3), (n // je) * (zh + 13)
        b1.paste(g, (x, y + 12))
        z.text((x + 2, y), "Stand" if i < 0 else f"{i} (x{anz})", fill=(255, 220, 120))
    teile.append(b1)
    if not ganz:
        kw, kh = k[2] - k[0], k[3] - k[1]
        je2 = max(1, BREITE // (kw + 2))
        r2 = (len(zellen) + je2 - 1) // je2
        alt = [] if main_ref else [(-2, e[1], 0) for e in einzeln(av.bilder(av.MAIN, figur, anim)[0])]
        z2 = zellen + alt
        r2 = (len(z2) + je2 - 1) // je2
        b2 = Image.new("RGB", (BREITE, r2 * (kh + 2)), (20, 20, 20))
        for n, (i, b, anz) in enumerate(z2):
            g = Image.new("RGBA", b.size, LILA if i == -1 else (40, 70, 130, 255) if i == -2 else GRUEN)
            g.alpha_composite(b)
            b2.paste(g.crop(tuple(k)).convert("RGB"), ((n % je2) * (kw + 2), (n // je2) * (kh + 2)))
        teile.append(b2)
    if not ohne_raum:
        r = raumteil(nr, figur, anim, BREITE)
        if r:
            teile.append(r)
        else:
            print("KEINE Raumzeile im Prüfblatt")
    aus = Image.new("RGB", (BREITE, sum(t.height + 6 for t in teile)), (20, 20, 20))
    y = 0
    for t in teile:
        aus.paste(t, (0, y))
        y += t.height + 6
    aus.save(ziel)
    # Zahlen
    pal = set(stand.convert("RGBA").get_flattened_data())
    bein_y = sk[1] + int((sk[3] - sk[1]) * 0.72)
    su = stand.crop((0, bein_y, stand.width, stand.height)).tobytes()
    bein, neu = [], set()
    for i, b, anz in wahl:
        if b.crop((0, bein_y, b.width, b.height)).tobytes() != su:
            bein.append(i)
        neu |= {p for p in set(b.get_flattened_data()) if p[3] == 255 and p not in pal}
    print(ziel, aus.size, f"{len(wahl)} verschiedene Zellen von {len(bs)} Bildern, {ms} ms")
    print("Folge (erstes Vorkommen x Anzahl):", " ".join(f"{i}x{n}" for i, _, n in wahl))
    erst = {}
    for i, b in enumerate(bs):
        erst.setdefault(b.tobytes(), i)
    print("Ablauf:", " ".join(str(erst[b.tobytes()]) for b in bs), "| erstes Bild gleich Stand:", bs[0].tobytes() == stand.tobytes(), "| letztes gleich Stand:", bs[-1].tobytes() == stand.tobytes())
    print("Beine/Füße anders als Stand in Zellen:", bein or "keine")
    kopf = lambda im: im.crop((0, sk[1], im.width, sk[1] + 45)).getbbox()
    ks = kopf(stand)
    print("Kopf (x links, x rechts, y oben) gegen Stand:", " ".join(
        f"{i}:{kopf(b)[0]-ks[0]:+d}/{kopf(b)[2]-ks[2]:+d}/{b.getbbox()[1]-sk[1]:+d}" for i, b, _ in wahl if kopf(b)))
    print("Farben außerhalb Stand:", len(neu), sorted(neu)[:8])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)
