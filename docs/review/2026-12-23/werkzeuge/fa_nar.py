#!/usr/bin/env python3
"""Prüfer fa: Erzählerzeilen (NAR) und der Code um ihre Aufrufstelle.

Aufruf:  python3 fa_nar.py [VORSATZ ...] [--alles] [--fenster N]
  VORSATZ   z. B. W2_ oder W4_FABR (Standard: alle)
  --alles   alle Codezeilen im Fenster zeigen (sonst ohne reine Redezeilen Spiel.z("XXX", "ID"))
  --fenster Zeilen vor und nach der Fundstelle (Standard 9)

Je NAR-Zeile: deutscher Text, ob ein Handlungsverb vorkommt (V), Einträge in den Gesten- und
Klangtabellen, und die Codezeilen der Umgebung. Bewertet wird von Hand.
"""
import csv
import glob
import os
import re
import sys

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
VERBEN = re.compile(
    r"spring|wirf|wirft|f[äa]llt|fliegt|flieg|reicht|zieht|[öo]ffnet|rennt|rollt|klettert|"
    r"schie[ßs]t|hebt|senkt|landet|rutscht|stempelt|l[äa]uft|geht|kommt|steigt|kippt|"
    r"verneig|tr[äa]gt|legt|stellt|nimmt|gibt|dr[üu]ckt|schwebt|dreht|sch[üu]ttelt|kracht|"
    r"klappt|rammt|schneidet|bei[ßs]t|setzt|steht auf|winkt|tanz|zuckt|biegt|segelt|niest|"
    r"h[äa]lt|tritt|wühlt|taucht|schraubt|flattert|rast|schl[äa]gt|friert|gleitet|schwingt|"
    r"zerspringt|kullert|plumpst|sinkt|wandert|kaut|sackt|überholt|rei[ßs]en|verschluckt"
)
BEWEGUNG = re.compile(
    r"geste|laufen_zu|springen_zu|fliegen_zu|pose_zeigen|grafik_laden|tween|blend|"
    r"visible|sichtbar|zustand|Effekte|effekt|wackel|blitz|\.play|anim|position|kamera|"
    r"teleport|bild|prop|zeigen|verstecken|face_|walk|schauen|drehen|warten|timer|"
    r"_[A-Z]{2,4}_\d{4}|func "
)


def texte():
    with open(os.path.join(WURZEL, "game/lokalisierung/texte.csv"), encoding="utf-8") as f:
        return {r[0]: r[1] for r in csv.reader(f) if r}


def quellen():
    dateien = []
    for muster in ("game/skripte/**/*.gd", "game/game/rooms/**/*.gd", "game/oberflaeche/*.gd"):
        dateien += glob.glob(os.path.join(WURZEL, muster), recursive=True)
    out = {}
    for d in sorted(set(dateien)):
        with open(d, encoding="utf-8") as f:
            out[os.path.relpath(d, WURZEL)] = f.read().split("\n")
    return out


def main():
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    alles = "--alles" in sys.argv
    fenster = 9
    if "--fenster" in sys.argv:
        fenster = int(sys.argv[sys.argv.index("--fenster") + 1])
        arg = [a for a in arg if a != str(fenster)]
    t = texte()
    q = quellen()
    tabellen = [d for d in q if "gesten_" in d or "klang_einsatz" in d]
    basis = [k for k in t if "_NAR_" in k and not re.search(r"_\d$", k)]
    if arg:
        basis = [k for k in basis if any(k.startswith(a) for a in arg)]
    for k in basis:
        teile = [k] + sorted(x for x in t if x.startswith(k + "_"))
        satz = " // ".join(t[x] for x in teile)
        verb = "V" if VERBEN.search(satz.lower()) else "-"
        print(f"\n=== {k} [{verb}] {satz}")
        for d in tabellen:
            for i, z in enumerate(q[d]):
                if f'"{k}"' in z and ":" in z:
                    print(f"   TABELLE {d}:{i + 1}: {z.strip()[:150]}")
        gefunden = False
        for d, zeilen in q.items():
            if d in tabellen:
                continue
            for i, z in enumerate(zeilen):
                if f'"{k}"' not in z:
                    continue
                gefunden = True
                print(f"   --- {d}:{i + 1}")
                for j in range(max(0, i - fenster), min(len(zeilen), i + fenster + 1)):
                    zz = zeilen[j]
                    if not zz.strip():
                        continue
                    rede = re.match(r"\s*(await )?Spiel\.(z|z_erste|sagen)\(\"[A-Z0-9]+\", \"[A-Z0-9_]+\"\),?\s*(#.*)?$", zz)
                    geruest = zz.strip() in ("await (", "Spiel", ". szene(", "[", "]", ")", "(", "+ [", "),", "],", "return")
                    if alles or j == i or not (rede or geruest):
                        marke = ">" if j == i else " "
                        print(f"   {marke}{j + 1:5d} {zz.strip()[:170]}")
        if not gefunden:
            daten = []
            for d in glob.glob(os.path.join(WURZEL, "game/daten/**/*.json"), recursive=True):
                with open(d, encoding="utf-8") as f:
                    for i, z in enumerate(f):
                        if f'"{k}"' in z and '"zeile"' in z:
                            daten.append(f"{os.path.relpath(d, WURZEL)}:{i + 1}")
            print("   NUR DATEN: " + (", ".join(daten) if daten else "keine Fundstelle"))


if __name__ == "__main__":
    main()
