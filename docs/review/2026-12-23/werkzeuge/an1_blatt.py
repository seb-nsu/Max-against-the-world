#!/usr/bin/env python3
"""Prüfer an1: je Figur ein vergrößertes Blatt aller Animationen (nur lesen, Stand origin/main).

  python3 an1_blatt.py FIGUR ZIELORDNER [anim1,anim2,...]

Schreibt ZIELORDNER/FIGUR_b<N>.png (jede Animation eine Reihe, nur die verschiedenen Zellen in der
Reihenfolge der Folge, auf Grün, vergrößert, Ausschnitt = gemeinsamer Rahmen aller Bilder der Figur)
und ZIELORDNER/FIGUR_raum.png (Raum ganz vom Stand, dazu je Animation ein Bild der Raumzeile aus
/home/user/pr-pruef/main-welt-4). Gibt je Animation Zahlen aus: Zellen der Folge, Unterschied jeder
Zelle zum ersten Standbild (geänderte Bildpunkte und deren Rahmen).
"""
import os
import sys

from PIL import Image, ImageChops, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_vergleich as av  # noqa: E402

REF = "origin/main"
PRUEF = "/home/user/pr-pruef/main-welt-4"
GRUEN = (40, 120, 60, 255)


def zellen(figur, anim):
    d, b = av.daten(REF, figur), av.blatt(REF, figur)
    a = d["animationen"][anim]
    w, h = d["bild"]
    sp = d.get("spalten") or max(1, b.width // w)
    folge = a.get("folge") or list(range(a["bilder"]))
    aus = {}
    for i in folge:
        if i in aus:
            continue
        n = a["von"] + i
        x, y = (n % sp) * w, (n // sp) * h
        aus[i] = b.crop((x, y, x + w, y + h))
    return aus, folge, a


def main():
    figur, ziel = sys.argv[1], sys.argv[2]
    d = av.daten(REF, figur)
    namen = sys.argv[3].split(",") if len(sys.argv) > 3 else list(d["animationen"])
    os.makedirs(ziel, exist_ok=True)
    alle = {n: zellen(figur, n) for n in namen}
    # gemeinsamer Rahmen
    k = None
    for z, _, _ in alle.values():
        for im in z.values():
            bb = im.getbbox()
            if bb:
                k = bb if k is None else (min(k[0], bb[0]), min(k[1], bb[1]), max(k[2], bb[2]), max(k[3], bb[3]))
    k = (max(0, k[0] - 2), max(0, k[1] - 2), k[2] + 2, k[3] + 2)
    bw, bh = k[2] - k[0], k[3] - k[1]
    zoom = 3 if bh <= 120 else 2
    if bw * zoom > 620:
        zoom = max(1, 620 // bw)
    je_reihe = max(1, 1880 // (bw * zoom + 4))
    stand = None
    if "idle" in d["animationen"]:
        stand = zellen(figur, "idle")[0]
        stand = stand[min(stand)]
    gesehen = {}
    reihen = []  # (titel, [bilder])
    for n, (z, folge, a) in alle.items():
        teile, marken = [], []
        for i, im in z.items():
            schl = im.tobytes()
            gleich = gesehen.get(schl)
            if gleich and gleich[0] != n:
                marken.append(f"{i}={gleich[0]}[{gleich[1]}]")
                continue
            gesehen.setdefault(schl, (n, i))
            info = ""
            if stand is not None:
                df = ImageChops.difference(im, stand).convert("L").point(lambda v: 255 if v else 0)
                # auch Alpha
                dfa = ImageChops.difference(im.getchannel("A"), stand.getchannel("A")).point(lambda v: 255 if v else 0)
                df = ImageChops.lighter(df, dfa)
                bb = df.getbbox()
                if bb:
                    anz = sum(1 for v in df.getdata() if v)
                    info = f"{anz}px y{bb[1] - k[1]}-{bb[3] - k[1]} x{bb[0] - k[0]}-{bb[2] - k[0]}"
                else:
                    info = "=Stand"
            teile.append((i, im.crop(k), info))
        ft = ",".join(str(x) for x in folge)
        if len(ft) > 90:
            ft = ft[:90] + "…"
        titel = f"{figur}/{n}: Folge {ft} | {a.get('ms')} ms | Schleife {a.get('schleife')}" + (" | gleich: " + " ".join(marken) if marken else "")
        print(titel)
        for i, _, info in teile:
            print(f"   Zelle {i}: gegen Stand {info}")
        reihen.append((titel, teile))
    # Blätter bauen
    zh = bh * zoom + 14
    seiten, akt, hoehe = [], [], 0
    for titel, teile in reihen:
        if not teile:
            continue
        nz = (len(teile) + je_reihe - 1) // je_reihe
        h = 16 + nz * zh
        if akt and hoehe + h > 1500:
            seiten.append(akt)
            akt, hoehe = [], 0
        akt.append((titel, teile, nz))
        hoehe += h
    if akt:
        seiten.append(akt)
    for s, seite in enumerate(seiten, 1):
        H = sum(16 + nz * zh for _, _, nz in seite)
        W = max(min(len(t), je_reihe) for _, t, _ in seite) * (bw * zoom + 4)
        W = max(W, 900)
        aus = Image.new("RGBA", (W, H), (20, 20, 20, 255))
        dr = ImageDraw.Draw(aus)
        y = 0
        for titel, teile, nz in seite:
            dr.text((2, y + 2), titel[:int(W / 6)], fill=(255, 220, 120, 255))
            y += 16
            for j, (i, im, info) in enumerate(teile):
                x = (j % je_reihe) * (bw * zoom + 4)
                yy = y + (j // je_reihe) * zh
                kast = Image.new("RGBA", im.size, GRUEN)
                kast.alpha_composite(im)
                aus.paste(kast.resize((bw * zoom, bh * zoom), Image.NEAREST), (x, yy))
                dr.text((x + 2, yy + bh * zoom + 1), f"[{i}] {info}"[:int(bw * zoom / 6)], fill=(200, 200, 200, 255))
            y += nz * zh
        p = f"{ziel}/{figur}_b{s}.png"
        aus.convert("RGB").save(p)
        print(p, aus.size, "Zoom", zoom)
    # Raum: Aufbau des Prüfblatts suchen (Zeile main, Zeile Raum, Raum ganz), weil er je Zellgröße anders ist
    kacheln = []
    ganz = None
    for n in namen:
        p = f"{PRUEF}/{figur}__{n}.png"
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGB")
        grund = im.getpixel((2, im.height - 2))
        mk = ImageChops.difference(im, Image.new("RGB", im.size, grund)).convert("L").point(lambda v: 255 if v > 8 else 0)
        mk = mk.crop((66, 0, im.width, im.height))
        zeil = [mk.crop((0, y, mk.width, y + 1)).getbbox() is not None and sum(1 for v in mk.crop((0, y, mk.width, y + 1)).tobytes() if v) > 60 for y in range(mk.height)]
        seg, s0 = [], None
        for y, w in enumerate(zeil + [False]):
            if w and s0 is None:
                s0 = y
            elif not w and s0 is not None:
                if y - s0 > 30:
                    seg.append((s0, y))
                s0 = None
        if len(seg) < 3:
            continue
        # Raum ganz = alles ab dem dritten Abschnitt (kann durch dunkle Zeilen geteilt sein)
        g = im.crop((66, seg[2][0], 706, min(im.height, seg[2][0] + 360)))
        if ganz is None or n == "idle":
            ganz = g
        ry0, ry1 = seg[1]
        reihe = mk.crop((0, ry0, mk.width, ry1))
        spalt = [reihe.crop((x, 0, x + 1, reihe.height)).getbbox() is not None for x in range(reihe.width)]
        teile, s0 = [], None
        for x, w in enumerate(spalt + [False]):
            if w and s0 is None:
                s0 = x
            elif not w and s0 is not None:
                if x - s0 > 20:
                    teile.append((s0, x))
                s0 = None
        if not teile:
            continue
        # Kachelbreite: kleinster Abschnitt (bei dunklen Räumen können Kacheln verschmelzen)
        kb = min(b - a for a, b in teile)
        x0, x1 = teile[0][0], teile[-1][1]
        anz = max(1, round((x1 - x0) / (kb + 2)))
        kb = (x1 - x0) / anz
        for idx in sorted({min(1, anz - 1), anz // 2}):
            xa = int(66 + x0 + idx * kb)
            kk = im.crop((xa, ry0, int(xa + kb), ry1))
            if kk.width > 312:
                kk = kk.crop((0, 0, 312, kk.height))
            if kk.height > 236:
                kk = kk.crop((0, 0, kk.width, 236))
            kacheln.append((f"{n} R{idx}", kk))
    if ganz is not None:
        sp = 6
        nz = (len(kacheln) + sp - 1) // sp
        g2 = ganz.resize((ganz.width * 3 // 2, ganz.height * 3 // 2), Image.NEAREST)
        aus = Image.new("RGB", (1890, g2.height + nz * 252), (20, 20, 20))
        aus.paste(g2, (0, 0))
        dr = ImageDraw.Draw(aus)
        for j, (name, kk) in enumerate(kacheln):
            x, y = (j % sp) * 315, g2.height + (j // sp) * 252
            aus.paste(kk, (x, y + 14))
            dr.text((x + 2, y + 1), name, fill=(255, 220, 120))
        p = f"{ziel}/{figur}_raum.png"
        aus.save(p)
        print(p, aus.size)


if __name__ == "__main__":
    main()
