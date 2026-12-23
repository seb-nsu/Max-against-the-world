#!/usr/bin/env python3
"""Prüfer an2 (Review 23.12.2026): kompaktes Sichtblatt je Animation, nur lesen.

  python3 an2_blatt.py blatt ANIM ZIEL.png [FIGUR ...]   je Figur eine Zeile: jede verschiedene Zelle der Folge einmal,
                                                         auf gemeinsamen Inhalt zugeschnitten, vergrößert, auf Grün;
                                                         darunter je Figur vier Bilder der Raumaufnahme aus dem Prüfblatt
  python3 an2_blatt.py zoom FIGUR ANIM ZIEL.png I,J,..   einzelne Bilder der Folge 4-fach
  python3 an2_blatt.py beleg FIGUR ANIM ORDNER           GIF in Spieltempo (3-fach, zugeschnitten) und Prüfblatt verkleinert

Dazu Zahlen je Zelle: Löcher (eingeschlossene durchsichtige Bildpunkte), Breite, Höhe, Fuß; bei max_kaesemann der
Unterschied zur gleichen Zelle von max (Kasten der geänderten Bildpunkte) und die Zahl käsegelber Bildpunkte im Kopf.
Standard-Figuren: max und max_kaesemann.
"""
import os
import sys
import warnings

warnings.simplefilter("ignore")

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_vergleich as av  # noqa: E402

PRUEF = "/home/user/pr-pruef/main-welt-4"
GRUEN = (52, 104, 64, 255)


def zellen(figur, anim):
    """[(index_in_folge_liste, bild)] der verschiedenen Zellen in Reihenfolge des ersten Auftretens, dazu die Folge."""
    d = av.daten(av.MAIN, figur)
    if not d or anim not in d["animationen"]:
        return [], [], None
    a = d["animationen"][anim]
    bs, ms, _ = av.bilder(av.MAIN, figur, anim)
    folge = a.get("folge") or list(range(a["bilder"]))
    gesehen, aus = {}, []
    for i, z in enumerate(folge):
        if z not in gesehen:
            gesehen[z] = i
            aus.append((z, bs[i]))
    return aus, folge, a


def loecher(im):
    """Durchsichtige Bildpunkte, die vom Rand aus nicht erreichbar sind (4er-Nachbarschaft)."""
    w, h = im.size
    a = im.split()[3].load()
    frei = bytearray(w * h)
    stapel = []
    for x in range(w):
        stapel.append((x, 0)); stapel.append((x, h - 1))
    for y in range(h):
        stapel.append((0, y)); stapel.append((w - 1, y))
    while stapel:
        x, y = stapel.pop()
        if x < 0 or y < 0 or x >= w or y >= h or frei[y * w + x] or a[x, y] > 8:
            continue
        frei[y * w + x] = 1
        stapel.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    n = 0
    for y in range(h):
        for x in range(w):
            if a[x, y] <= 8 and not frei[y * w + x]:
                n += 1
    return n


def gelb(im, kasten):
    """Käsegelbe Bildpunkte (Maske) im Kopfbereich."""
    p = im.crop(kasten).convert("RGBA").getdata()
    return sum(1 for r, g, b, a in p if a > 200 and r > 190 and g > 140 and b < 110 and r - b > 110)


def weiss(im):
    """Fast weiße Bildpunkte (Umhang)."""
    return sum(1 for r, g, b, a in im.convert("RGBA").getdata() if a > 200 and r > 225 and g > 225 and b > 225)


def unterschied(x, y):
    """Kasten und Zahl der Bildpunkte, die sich zwischen zwei Zellen unterscheiden."""
    from PIL import ImageChops
    d = ImageChops.difference(x, y).convert("L").point(lambda v: 255 if v else 0)
    da = ImageChops.difference(x.split()[3], y.split()[3]).point(lambda v: 255 if v else 0)
    d = ImageChops.lighter(d, da)
    return d.getbbox(), sum(1 for v in d.getdata() if v)


def raumzeile(figur, anim, n=4):
    """n Bilder der Zeile 'Raum' aus dem fertigen Prüfblatt ausschneiden (None, wenn keine Aufnahme)."""
    pfad = os.path.join(PRUEF, f"{figur}__{anim}.png")
    if not os.path.exists(pfad):
        return None
    im = Image.open(pfad).convert("RGB")
    W, H = im.size
    bs, _, _ = av.bilder(av.MAIN, figur, anim)
    kk = [b.getbbox() for b in bs if b.getbbox()]
    hz = min(bs[0].height, max(k[3] for k in kk) + 3) - max(0, min(k[1] for k in kk) - 3)
    y0 = 16 + hz + 6
    if abs(y0 - 16 - hz * 2 - 6) < 0:
        pass
    # Skala 2 des Prüfblatts erkennen: Zeile 'Raum ganz' ist 360 hoch und steht am Ende
    y_ganz = H - 6 - 360
    for sk in (1, 2):
        y0 = 16 + hz * sk + 6
        if y_ganz - 6 - y0 > 20:
            break
    else:
        return None
    y1 = y_ganz - 6
    if y1 - y0 < 20:
        return None
    px = im.load()
    ym = (y0 + y1) // 2
    # Zellen an den 2 Bildpunkte breiten dunklen Fugen trennen
    grenzen, x, start = [], 66, 66
    def fuge(xx):
        return all(px[xx, yy] == (20, 20, 20) for yy in range(y0, y1, 7))
    while x < W:
        if fuge(x):
            if x - start > 20:
                grenzen.append((start, x))
            start = x + 1
        x += 1
    if not grenzen:
        return None
    wahl = av_auswahl(grenzen, n)
    return [im.crop((a, y0, b, y1)) for a, b in wahl]


def av_auswahl(liste, n):
    if len(liste) <= n:
        return list(liste)
    return [liste[round(i * (len(liste) - 1) / (n - 1))] for i in range(n)]


def blatt(anim, ziel, figuren, maxbreite=1990):
    alle = {f: zellen(f, anim) for f in figuren}
    alle = {f: v for f, v in alle.items() if v[0]}
    if not alle:
        print("nichts gefunden"); return 1
    kk = [im.getbbox() for v in alle.values() for _, im in v[0] if im.getbbox()]
    w0, h0 = next(iter(alle.values()))[0][0][1].size
    k = (max(0, min(a[0] for a in kk) - 3), max(0, min(a[1] for a in kk) - 3),
         min(w0, max(a[2] for a in kk) + 3), min(h0, max(a[3] for a in kk) + 3))
    bw, bh = k[2] - k[0], k[3] - k[1]
    nmax = max(len(v[0]) for v in alle.values())
    sk = int(os.environ.get("AN2_SKALA", "2"))
    je_zeile = max(1, maxbreite // (bw * sk + 2))
    if nmax > je_zeile and sk == 2 and len(alle) * bh * 2 * ((nmax - 1) // je_zeile + 1) > 1500:
        sk = 1 if (bw + 2) * nmax > maxbreite * 2 else 2
        je_zeile = max(1, maxbreite // (bw * sk + 2))
    teile = []
    for f, (zz, folge, a) in alle.items():
        print(f"{f}/{anim}: Folge {folge} zu {a.get('ms')} ms, Schleife {a.get('schleife')}")
        ref = dict(zellen("max", anim)[0]) if f != "max" else {}
        for z, im in zz:
            b = im.getbbox()
            txt = f"  Zelle {z:2d}: Breite {b[2]-b[0]:3d} Höhe {b[3]-b[1]:3d} Fuß {b[3]:3d} links {b[0]:3d} Löcher {loecher(im.crop(k)):3d}"
            if f == "max_kaesemann":
                txt += f" gelb {gelb(im, (b[0], b[1], b[2], b[3])):4d} weiß {weiss(im):4d}"
                if z in ref:
                    ub, un = unterschied(im, ref[z])
                    txt += f" anders als max: {un} px in {ub}"
            print(txt)
        for i in range(0, len(zz), je_zeile):
            st = zz[i:i + je_zeile]
            r = Image.new("RGBA", ((bw * sk + 2) * len(st), bh * sk + 12), (20, 20, 20, 255))
            d = ImageDraw.Draw(r)
            for j, (z, im) in enumerate(st):
                kasten = Image.new("RGBA", (bw, bh), GRUEN)
                kasten.alpha_composite(im.crop(k))
                r.paste(kasten.resize((bw * sk, bh * sk), Image.NEAREST), (j * (bw * sk + 2), 12))
                d.text((j * (bw * sk + 2) + 2, 0), f"{f[4:] or 'max'} {z}", fill=(255, 220, 120, 255))
            teile.append(r)
    raum = []
    for f in alle:
        rz = raumzeile(f, anim)
        if rz:
            raum.extend(rz)
        else:
            print(f"{f}/{anim}: keine Raumzeile im Prüfblatt")
    if raum:
        rw = sum(b.width + 2 for b in raum)
        r = Image.new("RGBA", (rw, max(b.height for b in raum)), (20, 20, 20, 255))
        x = 0
        for b in raum:
            r.paste(b, (x, 0)); x += b.width + 2
        if r.width > maxbreite:
            r = r.resize((maxbreite, r.height * maxbreite // r.width), Image.LANCZOS)
        teile.append(r)
    aus = Image.new("RGBA", (max(t.width for t in teile), sum(t.height + 4 for t in teile)), (20, 20, 20, 255))
    y = 0
    for t in teile:
        aus.paste(t, (0, y)); y += t.height + 4
    os.makedirs(os.path.dirname(ziel) or ".", exist_ok=True)
    aus.convert("RGB").save(ziel)
    print(ziel, aus.size, "Skala", sk)
    return 0


def zoom(figur, anim, ziel, idx, sk=4):
    bs, _, _ = av.bilder(av.MAIN, figur, anim)
    wahl = [bs[i] for i in idx]
    kk = [b.getbbox() for b in wahl if b.getbbox()]
    k = (max(0, min(a[0] for a in kk) - 2), max(0, min(a[1] for a in kk) - 2),
         max(a[2] for a in kk) + 2, max(a[3] for a in kk) + 2)
    bw, bh = k[2] - k[0], k[3] - k[1]
    aus = Image.new("RGBA", ((bw * sk + 2) * len(wahl), bh * sk), (20, 20, 20, 255))
    for j, im in enumerate(wahl):
        kasten = Image.new("RGBA", (bw, bh), GRUEN)
        kasten.alpha_composite(im.crop(k))
        aus.paste(kasten.resize((bw * sk, bh * sk), Image.NEAREST), (j * (bw * sk + 2), 0))
    aus.convert("RGB").save(ziel)
    print(ziel, aus.size)
    return 0


def beleg(figur, anim, ordner, sk=3):
    os.makedirs(ordner, exist_ok=True)
    bs, ms, a = av.bilder(av.MAIN, figur, anim)
    kk = [b.getbbox() for b in bs if b.getbbox()]
    k = (max(0, min(x[0] for x in kk) - 4), max(0, min(x[1] for x in kk) - 4),
         min(bs[0].width, max(x[2] for x in kk) + 4), min(bs[0].height, max(x[3] for x in kk) + 4))
    bw, bh = k[2] - k[0], k[3] - k[1]
    if bw * sk > 420:
        sk = 2
    frames = []
    folge = list(bs) + ([] if a.get("schleife") else [bs[-1]] * max(1, 600 // ms))
    for im in folge:
        kasten = Image.new("RGBA", (bw, bh), (60, 60, 70, 255))
        kasten.alpha_composite(im.crop(k))
        frames.append(kasten.resize((bw * sk, bh * sk), Image.NEAREST).convert("P", palette=Image.ADAPTIVE, colors=48))
    g = os.path.join(ordner, f"{figur}__{anim}_main.gif")
    frames[0].save(g, save_all=True, append_images=frames[1:], duration=ms, loop=0, optimize=True)
    p = os.path.join(PRUEF, f"{figur}__{anim}.png")
    z = os.path.join(ordner, f"{figur}__{anim}_blatt.png")
    if os.path.exists(p):
        im = Image.open(p).convert("RGB")
        if im.width > 1600:
            im = im.resize((1600, im.height * 1600 // im.width), Image.LANCZOS)
        im.quantize(96).save(z, optimize=True)
    print(g, os.path.getsize(g) // 1024, "KB;", z, os.path.getsize(z) // 1024 if os.path.exists(z) else "-", "KB")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "blatt":
        sys.exit(blatt(a[1], a[2], a[3:] or ["max", "max_kaesemann"]))
    if len(a) >= 5 and a[0] == "zoom":
        sys.exit(zoom(a[1], a[2], a[3], [int(v) for v in a[4].split(",")]))
    if len(a) >= 4 and a[0] == "beleg":
        sys.exit(beleg(a[1], a[2], a[3]))
    print(__doc__)
    sys.exit(2)
