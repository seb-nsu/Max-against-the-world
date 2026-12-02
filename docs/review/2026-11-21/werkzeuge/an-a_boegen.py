#!/usr/bin/env python3
"""Review 21.11.2026, Prüfer an-a: Kontaktbögen und GIFs für die Sichtprüfung (nur lesend).

  an-a_boegen.py figuren [ZIELORDNER]      je Figur ein Kontaktbogen (bei vielen Animationen mehrere):
                                            Zeile = Animation, Bilder in Bogen-Reihenfolge, rote Linie =
                                            Fußlinie des Stands, links Name, Bilder × ms, Schleife/einmalig
  an-a_boegen.py mund [ZIELORDNER]          Ausschnitt der Stelle, die sich beim Reden ändert, je talk-Bild
                                            3-fach vergrößert, dazu das Stand-Bild an derselben Stelle
  an-a_boegen.py gif FIGUR ANIM [ZIEL.gif] [--skala N]
                                            GIF in Spieltempo (Abspielfolge und ms aus der JSON), Ausschnitt
                                            um die Figur, grauer Grund, mit Fußlinie
  an-a_boegen.py gang FIGUR ANIM TEMPO [ZIEL.gif]
                                            Gang auf einem Bodenraster, das mit TEMPO px/s unter der Figur
                                            durchläuft: bleibt der Standfuß am Raster, passt das Tempo
  an-a_boegen.py folge FIGUR ANIM [ZIEL.png] [--skala N]
                                            Abspielfolge einer Animation als Reihe (jeder Schritt ein Bild,
                                            gehaltene Bilder mit Schrittzahl), vergrößert
Standard-Zielordner: belege/an-a/boegen (Bögen als PNG mit 96 Farben, damit die Belege klein bleiben).
"""
import importlib.util
import sys
from pathlib import Path

from PIL import Image, ImageDraw

_s = importlib.util.spec_from_file_location("ana", Path(__file__).with_name("an-a_gemeinsam.py"))
ana = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ana)

FIG = ana.figuren()
GRUND = (122, 126, 134)
ROT = (220, 40, 40)
ZEILEN_JE_BOGEN = 12
ZIELHOEHE = 104
SPALTEN_MAX = 13


def gesamt_kasten(fig, namen=None):
    """Kasten über alle Bilder der Figur (oder der genannten Animationen)."""
    d = FIG[fig]
    x0 = y0 = 10 ** 6
    x1 = y1 = 0
    for n, a in d["animationen"].items():
        if namen and n not in namen:
            continue
        for i in range(a["bilder"]):
            k = ana.kasten(ana.bild(fig, a["von"] + i))
            if k:
                x0, y0, x1, y1 = min(x0, k[0]), min(y0, k[1]), max(x1, k[2]), max(y1, k[3])
    if x1 == 0:
        return (0, 0) + tuple(d["bild"])
    return x0, y0, x1, y1


def stand_fuss(fig):
    a = FIG[fig]["animationen"].get("idle")
    if not a:
        return None
    k = ana.kasten(ana.bild(fig, a["von"]))
    return k[3] if k else None


def auf_grund(im, skala):
    g = Image.new("RGBA", im.size, GRUND + (255,))
    g.alpha_composite(im)
    g = g.convert("RGB")
    if skala != 1:
        neu = (max(1, round(im.width * skala)), max(1, round(im.height * skala)))
        g = g.resize(neu, Image.NEAREST if skala >= 1 else Image.BOX)
    return g


def figur_boegen(fig, ziel):
    d = FIG[fig]
    k = gesamt_kasten(fig)
    kw, kh = k[2] - k[0], k[3] - k[1]
    skala = 1.0
    if kh > ZIELHOEHE * 1.15:
        skala = ZIELHOEHE / kh
    elif kh * 2 <= ZIELHOEHE * 1.2:
        skala = 2.0
    zw, zh = max(8, round(kw * skala)), max(8, round(kh * skala))
    fuss = stand_fuss(fig)
    rand_links = 150
    zeilen = []      # (name, text, [bilder])
    for name, a in d["animationen"].items():
        f = ana.folge(a)
        text = [name, "%d B, %d S x %d ms" % (a["bilder"], len(f), a["ms"]),
                "%.2f s %s" % (len(f) * a["ms"] / 1000.0, "Schleife" if a.get("schleife", True) else "einmalig")]
        bilder = [auf_grund(ana.bild(fig, a["von"] + i).crop(k), skala) for i in range(a["bilder"])]
        for teil in range(0, len(bilder), SPALTEN_MAX):
            zeilen.append((name, text if teil == 0 else [name + " …"], bilder[teil:teil + SPALTEN_MAX], teil))
    pfade = []
    for nr, start in enumerate(range(0, len(zeilen), ZEILEN_JE_BOGEN)):
        block = zeilen[start:start + ZEILEN_JE_BOGEN]
        spalten = max(len(z[2]) for z in block)
        b = Image.new("RGB", (rand_links + spalten * (zw + 3) + 3, len(block) * (zh + 5) + 16), (40, 42, 50))
        dr = ImageDraw.Draw(b)
        dr.text((4, 2), "%s  (Bild %dx%d, Massstab %.2f)" % (fig, d["bild"][0], d["bild"][1], skala), fill=(255, 255, 255))
        for zi, (name, text, bilder, teil) in enumerate(block):
            y = 16 + zi * (zh + 5)
            for ti, t in enumerate(text):
                dr.text((4, y + 4 + ti * 12), t, fill=(255, 255, 160) if ti == 0 else (210, 210, 210))
            for bi, im in enumerate(bilder):
                x = rand_links + bi * (zw + 3)
                b.paste(im, (x, y))
                dr.text((x + 2, y + 1), str(teil + bi), fill=(30, 30, 30))
            if fuss is not None:
                yl = y + round((fuss - k[1]) * skala)
                dr.line((rand_links, yl, rand_links + len(bilder) * (zw + 3), yl), fill=ROT)
        p = ziel / ("%s%s.png" % (fig, "" if len(zeilen) <= ZEILEN_JE_BOGEN else "_%d" % (nr + 1)))
        b.quantize(96, method=Image.MEDIANCUT, dither=Image.NONE).save(p, optimize=True)
        pfade.append(p)
    return pfade


def mund_boegen(ziel):
    """Je Figur mit talk: Ausschnitt der geänderten Stelle, Stand + alle talk-Bilder, 3-fach."""
    import numpy as np
    zeilen = []
    for fig, d in sorted(FIG.items()):
        for name in ("talk", "talk_hand", "rede_geste"):
            a = d["animationen"].get(name)
            if not a or a["bilder"] < 1:
                continue
            fr = [ana.bild(fig, a["von"] + i) for i in range(a["bilder"])]
            arrs = [np.asarray(x, dtype=np.int16) for x in fr]
            aend = np.zeros(arrs[0].shape[:2], dtype=bool)
            for i in range(len(arrs)):
                for j in range(i + 1, len(arrs)):
                    aend |= (np.abs(arrs[i] - arrs[j]).max(axis=2) > 24)
            ys, xs = np.where(aend)
            if name != "talk" or len(xs) == 0:
                if name == "talk":
                    zeilen.append((fig, name, a, None, None))
                continue
            x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
            # höchstens 70 px hoch: sonst nur der obere Teil (Kopf)
            if y1 - y0 > 70:
                y1 = y0 + 70
            if x1 - x0 > 90:
                cx = (x0 + x1) // 2
                x0, x1 = cx - 45, cx + 45
            x0, y0 = max(0, x0 - 8), max(0, y0 - 8)
            x1, y1 = min(d["bild"][0], x1 + 8), min(d["bild"][1], y1 + 8)
            stand = ana.bild(fig, d["animationen"]["idle"]["von"]) if "idle" in d["animationen"] else fr[0]
            teile = [auf_grund(stand.crop((x0, y0, x1, y1)), 3)] + [auf_grund(x.crop((x0, y0, x1, y1)), 3) for x in fr]
            zeilen.append((fig, name, a, teile, (int(aend.sum()), x0, y0, x1, y1)))
    pfade, block, hoehe = [], [], 0

    def schreiben(block, nr):
        breite = 170 + max(sum(t.width + 4 for t in z[3]) if z[3] else 200 for z in block)
        b = Image.new("RGB", (breite, sum((z[3][0].height if z[3] else 30) + 6 for z in block) + 4), (40, 42, 50))
        dr = ImageDraw.Draw(b)
        y = 4
        for fig, name, a, teile, info in block:
            dr.text((4, y + 2), fig, fill=(255, 255, 160))
            dr.text((4, y + 14), "%s %d x %d ms" % (name, a["bilder"], a["ms"]), fill=(210, 210, 210))
            if not teile:
                dr.text((170, y + 8), "keine Aenderung zwischen den talk-Bildern", fill=(255, 120, 120))
                y += 36
                continue
            dr.text((4, y + 26), "%d px geaendert" % info[0], fill=(210, 210, 210))
            x = 170
            for i, t in enumerate(teile):
                b.paste(t, (x, y))
                dr.text((x + 2, y + 1), "Stand" if i == 0 else str(i - 1), fill=(20, 20, 20))
                x += t.width + 4
            y += teile[0].height + 6
        p = ziel / ("mund_%02d.png" % nr)
        b.quantize(96, method=Image.MEDIANCUT, dither=Image.NONE).save(p, optimize=True)
        pfade.append(p)

    for z in zeilen:
        h = (z[3][0].height if z[3] else 30) + 6
        if hoehe + h > 1400 and block:
            schreiben(block, len(pfade) + 1)
            block, hoehe = [], 0
        block.append(z)
        hoehe += h
    if block:
        schreiben(block, len(pfade) + 1)
    return pfade


def gif(fig, name, ziel, skala=None, mit_stand=True):
    d = FIG[fig]
    a = d["animationen"][name]
    namen = {name, "idle"} if mit_stand and "idle" in d["animationen"] else {name}
    k = gesamt_kasten(fig, namen)
    k = (max(0, k[0] - 3), max(0, k[1] - 3), min(d["bild"][0], k[2] + 3), min(d["bild"][1], k[3] + 3))
    if skala is None:
        skala = 2 if (k[3] - k[1]) <= 130 else 1
    fuss = stand_fuss(fig)
    bilder = []
    for i in ana.folge(a):
        im = auf_grund(ana.bild(fig, a["von"] + i).crop(k), skala)
        if fuss is not None:
            ImageDraw.Draw(im).line((0, (fuss - k[1]) * skala, im.width, (fuss - k[1]) * skala), fill=ROT)
        bilder.append(im)
    if not a.get("schleife", True):
        bilder += [bilder[-1]] * 3       # kurze Pause am Ende einer einmaligen Bewegung
    pal = [b.quantize(48, method=Image.MEDIANCUT, dither=Image.NONE) for b in bilder]
    pal[0].save(ziel, save_all=True, append_images=pal[1:], duration=int(a["ms"]), loop=0, optimize=True)
    return ziel


def gang_gif(fig, name, tempo, ziel, skala=1):
    """Gang auf durchlaufendem Bodenraster (Rasterweite 20 px): zeigt Rutschen bei TEMPO px/s."""
    d = FIG[fig]
    a = d["animationen"][name]
    k = gesamt_kasten(fig, {name})
    k = (max(0, k[0] - 30), max(0, k[1] - 3), min(d["bild"][0], k[2] + 30), min(d["bild"][1], k[3] + 8))
    f = ana.folge(a)
    bilder = []
    fuss = max(ana.kasten(ana.bild(fig, a["von"] + i))[3] for i in range(a["bilder"])) - k[1]
    zyklen = 3
    for z in range(zyklen):
        for si, i in enumerate(f):
            t = (z * len(f) + si) * a["ms"] / 1000.0
            g = Image.new("RGBA", (k[2] - k[0], k[3] - k[1]), GRUND + (255,))
            dr = ImageDraw.Draw(g)
            dr.rectangle((0, fuss, g.width, g.height), fill=(90, 94, 100))
            versatz = (tempo * t) % 20
            x = -versatz
            while x < g.width:
                dr.line((round(x), fuss, round(x), g.height), fill=(230, 230, 120))
                x += 20
            g.alpha_composite(ana.bild(fig, a["von"] + i).crop(k))
            g = g.convert("RGB")
            if skala != 1:
                g = g.resize((g.width * skala, g.height * skala), Image.NEAREST)
            bilder.append(g)
    pal = [b.quantize(40, method=Image.MEDIANCUT, dither=Image.NONE) for b in bilder]
    pal[0].save(ziel, save_all=True, append_images=pal[1:], duration=int(a["ms"]), loop=0, optimize=True)
    return ziel


def folge_bogen(fig, name, ziel, skala=None):
    d = FIG[fig]
    a = d["animationen"][name]
    k = gesamt_kasten(fig, {name, "idle"} if "idle" in d["animationen"] else {name})
    if skala is None:
        skala = 2 if (k[3] - k[1]) <= 130 else 1
    f = ana.folge(a)
    schritte = []      # (bildindex, wie oft gehalten)
    for i in f:
        if schritte and schritte[-1][0] == i:
            schritte[-1][1] += 1
        else:
            schritte.append([i, 1])
    stand = None
    if "idle" in d["animationen"] and name != "idle":
        stand = auf_grund(ana.bild(fig, d["animationen"]["idle"]["von"]).crop(k), skala)
    teile = ([("Stand", stand)] if stand else []) + [
        ("%d x%d" % (i, n) if n > 1 else str(i), auf_grund(ana.bild(fig, a["von"] + i).crop(k), skala)) for i, n in schritte]
    je_zeile = max(1, min(len(teile), 1500 // (teile[0][1].width + 3)))
    zeilen = -(-len(teile) // je_zeile)
    zw, zh = teile[0][1].width, teile[0][1].height
    b = Image.new("RGB", (je_zeile * (zw + 3) + 3, zeilen * (zh + 5) + 16), (40, 42, 50))
    dr = ImageDraw.Draw(b)
    dr.text((4, 2), "%s %s: %d Bilder, %d Schritte x %d ms, %s" % (fig, name, a["bilder"], len(f), a["ms"],
            "Schleife" if a.get("schleife", True) else "einmalig"), fill=(255, 255, 255))
    fuss = stand_fuss(fig)
    for ti, (txt, im) in enumerate(teile):
        x, y = 3 + (ti % je_zeile) * (zw + 3), 16 + (ti // je_zeile) * (zh + 5)
        b.paste(im, (x, y))
        dr.text((x + 2, y + 1), txt, fill=(20, 20, 20))
        if fuss is not None:
            dr.line((x, y + (fuss - k[1]) * skala, x + zw, y + (fuss - k[1]) * skala), fill=ROT)
    b.quantize(128, method=Image.MEDIANCUT, dither=Image.NONE).save(ziel, optimize=True)
    return ziel


def main():
    arg = sys.argv[1:]
    skala = None
    if "--skala" in arg:
        i = arg.index("--skala")
        skala = int(arg[i + 1])
        del arg[i:i + 2]
    if not arg:
        print(__doc__)
        return 1
    if arg[0] in ("figuren", "mund"):
        ziel = Path(arg[1]) if len(arg) > 1 else ana.ZIEL / "boegen"
        ziel.mkdir(parents=True, exist_ok=True)
        if arg[0] == "mund":
            for p in mund_boegen(ziel):
                print(p, Image.open(p).size)
            return 0
        for fig in sorted(FIG):
            for p in figur_boegen(fig, ziel):
                print(p.name, Image.open(p).size, p.stat().st_size // 1024, "KB")
        return 0
    fig, name = arg[1], arg[2]
    if arg[0] == "gif":
        ziel = Path(arg[3]) if len(arg) > 3 else ana.ZIEL / ("%s_%s.gif" % (fig, name))
        print(gif(fig, name, ziel, skala), ziel.stat().st_size // 1024, "KB")
    elif arg[0] == "gang":
        ziel = Path(arg[4]) if len(arg) > 4 else ana.ZIEL / ("gang_%s_%s_%s.gif" % (fig, name, arg[3]))
        print(gang_gif(fig, name, float(arg[3]), ziel, skala or 1), ziel.stat().st_size // 1024, "KB")
    elif arg[0] == "folge":
        ziel = Path(arg[3]) if len(arg) > 3 else ana.ZIEL / ("folge_%s_%s.png" % (fig, name))
        print(folge_bogen(fig, name, ziel, skala), ziel.stat().st_size // 1024, "KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
