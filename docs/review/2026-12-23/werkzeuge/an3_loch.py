#!/usr/bin/env python3
"""Prüfer an3 (nur lesen): zählt je Zelle einer Animation die 1 px hohen durchsichtigen Schlitze im Körper
(durchsichtiger Bildpunkt mit deckendem Nachbarn oben und unten) und meldet Zellen, die deutlich mehr
haben als die Standzelle. Dazu Fußlinie und Umriss je Zelle.

  python3 an3_loch.py BLATT [BLATT ...]
"""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import anim_vergleich as av  # noqa: E402


def schlitze(im):
    bb = im.getbbox()
    if not bb:
        return 0, None, []
    px = im.load(); n = 0; pkt = []
    for y in range(bb[1] + 1, bb[3] - 1):
        for x in range(bb[0] + 1, bb[2] - 1):
            if px[x, y][3] == 0 and px[x, y - 1][3] > 0 and px[x, y + 1][3] > 0:
                n += 1; pkt.append((x, y))
    return n, bb, pkt


for blatt in sys.argv[1:]:
    d = av.daten(av.MAIN, blatt)
    sheet = av.blatt(av.MAIN, blatt)
    w, h = d["bild"]; sp = d.get("spalten") or max(1, sheet.width // w)
    def zelle(n):
        x, y = (n % sp) * w, (n // sp) * h
        return sheet.crop((x, y, x + w, y + h))
    a0 = d["animationen"]["idle"]
    n0, bb0, p0 = schlitze(zelle(a0["von"]))
    s0 = set(p0)
    print(f"{blatt}: Stand Schlitze {n0}, Umriss {bb0}")
    for name, a in d["animationen"].items():
        folge = a.get("folge") or list(range(a["bilder"]))
        aus = []
        for i in sorted(set(folge)):
            n, bb, p = schlitze(zelle(a["von"] + i))
            if bb is None:
                aus.append(f"{i}:LEER"); continue
            if n - n0 > 10:
                neu = [q for q in p if q not in s0]
                # längster waagerechter Lauf
                best = (0, None); lauf = {}
                for x, y in sorted(neu, key=lambda q: (q[1], q[0])):
                    lauf[(x, y)] = lauf.get((x - 1, y), 0) + 1
                    if lauf[(x, y)] > best[0]:
                        best = (lauf[(x, y)], (x, y))
                aus.append(f"{i}:+{n - n0} (längster {best[0]} px bei {best[1]})")
        if aus:
            print(f"  {name}: " + "; ".join(aus))
