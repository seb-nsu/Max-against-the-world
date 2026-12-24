#!/usr/bin/env python3
"""Prüfer fi: stellt aus einem Kontrollpunkt Varianten-Stände her (hergestellt, nicht erspielt).
Aufruf: fi_stand_herstellen.py QUELLE.json ZIEL.json [robo] [kekse_kiste] [goblin_a]
  robo         Schalter W3_FREUND_0815 = true
  kekse_kiste  OmasKekse aus allen Inventarlisten und aus TASCHE nehmen, in FUNDKISTE legen
  goblin_a     W1_R10_A_GELOEST = true, W1_R10_B_GELOEST = false
Zeigt, was geändert wurde."""
import json, sys

quelle, ziel, *was = sys.argv[1:]
d = json.load(open(quelle, encoding="utf-8"))
aend = []


def gehe(o, pfad=""):
    if isinstance(o, dict):
        for k in list(o.keys()):
            v = o[k]
            p = pfad + "/" + str(k)
            if "robo" in was and k == "W3_FREUND_0815" and isinstance(v, bool):
                o[k] = True
                aend.append(p + " = true")
            if "goblin_a" in was and k in ("W1_R10_A_GELOEST", "W1_R10_B_GELOEST") and isinstance(v, bool):
                o[k] = k == "W1_R10_A_GELOEST"
                aend.append(p + " = " + str(o[k]))
            if "kekse_kiste" in was and k == "FUNDKISTE" and isinstance(v, list) and "OmasKekse" not in v:
                v.append("OmasKekse")
                aend.append(p + " + OmasKekse")
            if "kekse_kiste" in was and k == "TASCHE" and isinstance(v, list) and "OmasKekse" in v:
                v.remove("OmasKekse")
                aend.append(p + " - OmasKekse")
            gehe(o[k], p)
    elif isinstance(o, list):
        if "kekse_kiste" in was:
            for e in list(o):
                if isinstance(e, dict) and e.get("name") == "OmasKekse" and "qty" in e:
                    o.remove(e)
                    aend.append(pfad + " - {OmasKekse}")
        for i, e in enumerate(o):
            gehe(e, pfad + "/" + str(i))


gehe(d)
if "goblin_a" in was:
    # Schalter, die im Stand fehlen (nie gesetzt), dort ergänzen, wo W1_R10_B_GELOEST steht
    def erg(o):
        if isinstance(o, dict):
            if "W1_R10_B_GELOEST" in o and "W1_R10_A_GELOEST" not in o:
                o["W1_R10_A_GELOEST"] = True
                aend.append("W1_R10_A_GELOEST ergänzt")
            for v in o.values():
                erg(v)
        elif isinstance(o, list):
            for v in o:
                erg(v)
    erg(d)
if "robo" in was and not any("W3_FREUND_0815" in a for a in aend):
    def erg2(o):
        if isinstance(o, dict):
            if "W3_HEXENSCHUSS" in o and "W3_FREUND_0815" not in o:
                o["W3_FREUND_0815"] = True
                aend.append("W3_FREUND_0815 ergänzt")
            for v in o.values():
                erg2(v)
        elif isinstance(o, list):
            for v in o:
                erg2(v)
    erg2(d)
json.dump(d, open(ziel, "w", encoding="utf-8"), ensure_ascii=False)
print(ziel)
for a in aend:
    print("  ", a)
