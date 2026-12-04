"""Gänge für Minka und die XXL-Ziege, bei denen alle vier Beine schreiten (AP-06, 4. Dezember 2026).

Sebastian zu den Fassungen aus Meshy-Schlüsselposen: das rechte Vorderbein und das linke Hinterbein der Ziege
und ein Hinterbein von Minka bewegen sich nicht (Meshy zeichnet die Gegenseite in jeder Pose gleich).
Deshalb jetzt per Code aus einem Standbild mit vier geraden Beinen: jedes Bein wird als eigenes Teil
(größte zusammenhängende Fläche unterhalb des Bauchs in seiner Spalte) um die Hüfte bzw. Schulter gedreht.
Standphase 60 Prozent (Bein schwenkt gleichmäßig von vorn nach hinten), Schwungphase hebt den Huf an und
schwingt vor. Katzengang: hinten nah 0, vorne nah 1/4, hinten fern 1/2, vorne fern 3/4 Umlauf. Der
Körper bleibt, wie er ist; ein kurzer Stumpf jedes Beins bleibt am Körper, damit oben keine Lücke aufgeht.

- XXL-Ziege: Standbild = erstes Ruhebild aus dem Spielblatt (dieselbe Zeichnung wie im Stand)
- Minka: Standbild aus einem Meshy-Bild (quellen/minka_stand_meshy.png, nano-banana-2, 6 Credits), auf 60 px
  Höhe gebracht, 0,8 in der Breite, auf Minkas Palette gerundet

Aufruf: python3 tools/nacharbeit/vierbeiner_gang.py, danach python3 tools/schritt.py
"""
import json, math, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = R / "tools/nacharbeit/quellen"
STAND = 0.6
MINKA_PALETTE = np.array([(255, 255, 255), (192, 203, 220), (139, 155, 180), (90, 105, 136), (38, 43, 68)])


def gang(a, oben, beine, winkel, hub, bilder=8, stumpf=3):
    """beine: [(x0, x1, phase)], ferne zuerst. oben: erste Zeile unter dem Bauch."""
    H0 = a.shape[0]
    a = np.pad(a, ((0, 24), (0, 0), (0, 0)))    # Platz, damit gestreckte Beine unten nicht abgeschnitten werden
    h, w = a.shape[:2]
    koerper = a.copy()
    teile = []
    for x0, x1, phase in beine:
        m = np.zeros((h, w), bool)
        m[oben:, x0:x1] = a[oben:, x0:x1, 3] > 0
        lab, n = ndimage.label(m)
        if n == 0:
            sys.exit(f"kein Bein in den Spalten {x0} bis {x1} unterhalb Zeile {oben}")
        groesse = np.bincount(lab.ravel())
        groesse[0] = 0
        bein = lab == groesse.argmax()
        t = np.zeros_like(a)
        t[bein] = a[bein]
        st = bein.copy()
        st[oben + stumpf:] = False
        koerper[bein & ~st] = 0
        rest = m & ~bein
        rest[:oben + stumpf + 2] = False     # lose Pixel unter dem Bauch (Hufkanten) weg
        koerper[rest] = 0
        ys, xs = np.nonzero(bein)
        top = ys.min()
        teile.append((Image.fromarray(t), phase, (float(xs[ys < top + 3].mean()), float(top))))
    A = math.radians(winkel)
    out = []
    for i in range(bilder):
        o = Image.new("RGBA", (w, h))
        for t, phase, dreh in teile:
            p = (i / bilder + phase) % 1.0
            if p < STAND:
                wk, hb = A * (1 - 2 * p / STAND), 0.0
            else:
                q = (p - STAND) / (1 - STAND)
                wk, hb = -A + 2 * A * (0.5 - 0.5 * math.cos(math.pi * q)), hub * math.sin(math.pi * q)
            # schräg ist das Bein kürzer: in der Standphase so weit strecken, dass der Fuß am Boden bleibt
            f = 1.0 / math.cos(wk) if hb == 0 else 1.0
            y0 = int(dreh[1])
            if f > 1.0:
                unten = t.crop((0, y0, w, h))
                lang = unten.resize((w, round((h - y0) * f)), Image.NEAREST).crop((0, 0, w, h - y0))
                t = Image.new("RGBA", (w, h))
                t.paste(lang, (0, y0))
            r = t.rotate(math.degrees(wk), resample=Image.NEAREST, center=dreh)   # positiv: Fuß nach vorn
            o.alpha_composite(r.crop((0, int(round(hb)), w, h)), (0, 0))
        o.alpha_composite(Image.fromarray(koerper))
        out.append(np.asarray(o)[:H0])
    return out


def minka_stand():
    a = np.asarray(Image.open(Q / "minka_stand_meshy.png").convert("RGB")).astype(int)
    mag = (a[..., 0] > 180) & (a[..., 2] > 180) & (a[..., 1] < 120)
    ys, xs = np.nonzero(~mag)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([a, np.where(mag, 0, 255)]).astype(np.uint8)[y0:y1, x0:x1]
    s = 60 / (y1 - y0)
    b = np.asarray(Image.fromarray(rgba).resize((round((x1 - x0) * s * 0.8), 60), Image.BOX)).astype(int)
    i = np.abs(b[..., :3][..., None, :] - MINKA_PALETTE[None, None]).sum(-1).argmin(-1)
    return np.dstack([MINKA_PALETTE[i], np.where(b[..., 3] > 140, 255, 0)]).astype(np.uint8)


def ruhebild(fig):
    d = json.loads((R / f"game/daten/figuren/{fig}.json").read_text(encoding="utf-8"))
    W, H = d["bild"]
    return np.asarray(Image.open(R / f"game/grafik/figuren/{fig}.png").convert("RGBA").crop((0, 0, W, H)))


def einbauen(fig, anim, bilder, ms, fest=()):
    h, w = bilder[0].shape[:2]
    tmp = Path(tempfile.mkdtemp())
    png = tmp / f"{fig}_{anim}.png"
    s = Image.new("RGBA", (w * len(bilder), h))
    for k, b in enumerate(bilder):
        s.paste(Image.fromarray(b), (k * w, 0))
    s.save(png)
    png.with_suffix(".json").write_text(json.dumps({"bilder": len(bilder), "ms": ms, "schleife": True, "bild": [w, h]}),
                                        encoding="utf-8")
    bericht = []
    Wb, Hb, anims = fe.bestehendes_blatt(fig)
    fe.zusammensetzen(fig, Wb, Hb, anims, [(anim, png.with_suffix(".json"))], bericht, fest=fest)
    print("\n".join(bericht))


# Spalten der Beine (ferne zuerst) und Phase je Bein
einbauen("xxl_ziege", "gehen", gang(ruhebild("xxl_ziege"), 196,
         [(72, 110, .5), (204, 242, .75), (24, 62, 0), (166, 204, .25)], winkel=18, hub=8), 130,
         fest={"gehen"})   # schon in Lage des Stands (aus dem Ruhebild gebaut)
einbauen("minka", "walk", gang(minka_stand(), 42,
         [(30, 44, .5), (48, 56, .75), (18, 29, 0), (56, 66, .25)], winkel=22, hub=2), 110)
