#!/usr/bin/env python3
"""Prüfer an3 (nur lesen): sucht in den Raumbildern der fertigen Prüfblätter nach einer 1 px hohen
waagerechten Naht quer durch die Figur (Hintergrund scheint durch). Gemeldet wird eine Zeile, in der über
mindestens MIN nebeneinanderliegende Bildpunkte der Punkt deutlich anders ist als die Punkte darüber und
darunter, die untereinander ähnlich sind, und die in mindestens einem anderen Raumbild desselben Blatts
an derselben Stelle fehlt (sonst wäre es eine Linie im Hintergrund).

  python3 an3_naht.py ORDNER BLATT [BLATT ...]
"""
import os, sys
from PIL import Image
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import anim_vergleich as av  # noqa: E402
import pr_pruefblatt as pp  # noqa: E402
import an3_seite as seite  # noqa: E402

MIN = 18


def d(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def linien(im):
    px = im.convert("RGB").load(); w, h = im.size; aus = set()
    for y in range(1, h - 1):
        lauf = 0
        for x in range(w):
            o, m, u = px[x, y - 1], px[x, y], px[x, y + 1]
            if d(o, u) < 40 and d(m, o) > 90 and d(m, u) > 90:
                lauf += 1
                if lauf == MIN:
                    aus.add((y, (x - MIN + 1) // 8))
            else:
                lauf = 0
    return aus


ordner = sys.argv[1]
for blatt in sys.argv[2:]:
    for f in sorted(os.listdir(ordner)):
        if not (f.startswith(blatt + "__") and f.endswith(".png")):
            continue
        anim = f[len(blatt) + 2:-4]
        bl, _, _ = av.bilder(av.MAIN, blatt, anim)
        z1 = pp.zuschnitt(pp.auswahl(bl, 16))
        hoechst = max(im.height for im in z1)
        sk = 2 if hoechst <= 130 and sum(im.width for im in z1) * 2 < 2400 else 1
        teile, _ = seite.raum_aus_blatt(os.path.join(ordner, f), hoechst * sk)
        if len(teile) < 2:
            print(f"{blatt}/{anim}: {len(teile)} Raumbild(er), kein Vergleich"); continue
        ll = [linien(t) for t in teile]
        funde = []
        for i, l in enumerate(ll):
            for q in l:
                if any(q not in m and (q[0], q[1] - 1) not in m and (q[0], q[1] + 1) not in m for j, m in enumerate(ll) if j != i):
                    funde.append((i, q[0], q[1] * 8))
        if funde:
            je = {}
            for i, y, x in funde:
                je.setdefault(i, set()).add(y)
            print(f"{blatt}/{anim}: Naht in Raumbild " + "; ".join(f"{i} (Zeilen {sorted(v)[:4]})" for i, v in sorted(je.items())) + f" von {len(teile)}")
