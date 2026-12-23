#!/usr/bin/env python3
"""Review 23.12.2026, Prüfer tx: Baupläne und Wörter in W4_/FI_-Zeilen zählen (nur lesen).

Aufruf:
  python3 docs/review/2026-12-23/werkzeuge/tx_zaehlen.py            Zählung DE und EN, je Abschnitt
  python3 docs/review/2026-12-23/werkzeuge/tx_zaehlen.py --ids      dazu die Zeilen-IDs je Muster
  python3 docs/review/2026-12-23/werkzeuge/tx_zaehlen.py --raeume   Zeilen und Sprecheranteile je Raum
"""
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

DE = {
    "kein X, das ist Y / nicht X, sondern Y": r"(\b[Kk]eine?[nmrs]? [^.!?]{2,60}[,.] ?(?:[Dd]as ist|[Dd]as sind|[Ss]ondern)\b|\b[Nn]icht [^.!?]{2,60}, sondern\b|[Dd]as ist kein[^.!?]{2,60}[.!,] [Dd]as ist)",
    "entweder … oder": r"\b[Ee]ntweder\b",
    "Sogar/Selbst … (Satzanfang)": r"(?:^|[.!?…] |“ |// )(?:Sogar|Selbst) (?!wenn)",
    "Nicht mal / Nicht einmal": r"\b[Nn]icht (?:mal|einmal)\b",
    "Sentenz „Wer …, (der) …“": r"(?:^|[.!?…] )Wer [^?]{8,90}[.!]",
    "Superlativ-Bilanz (je/noch nie/zum ersten Mal)": r"(\bdie ich je\b|\bden ich je\b|\bdas ich je\b|\b[Nn]och nie\b|[Zz]um ersten Mal|\bje gesehen\b|\bjemals\b|\b[Nn]iemand hat je\b)",
    "Endlich": r"\b[Ee]ndlich\b",
    "trotzdem": r"\b[Tt]rotzdem\b",
    "Immerhin / Wenigstens": r"\b(?:[Ii]mmerhin|[Ww]enigstens)\b",
    "offenbar": r"\b[Oo]ffenbar\b",
    "natürlich": r"\b[Nn]atürlich\b",
    "wahrscheinlich": r"\b[Ww]ahrscheinlich\b",
    "irgendwie / irgendwo / irgendwann": r"\b[Ii]rgend(?:wie|wo|wann)\b",
    "und zwar": r"\bund zwar\b",
    "Ich sage nichts / sage es nicht": r"\b[Ii]ch sage (?:nichts|es nicht|nur)\b",
    "junger Mann": r"\bjunger Mann\b",
    "dein Opa (nur PIX)": r"\bdein(?:en|em|es)? Opas?\b",
    "dein Großvater (nur PIX)": r"\bdein(?:en|em|es)? Großvaters?\b",
    "Lange Geschichte": r"\b[Ll]ange Geschichte\b",
    "Dreierreihe „A, B und C“": r"\b\w+(?: \w+){0,2}, \w+(?: \w+){0,2} und \w+",
    "Quest": r"\bQuest\b",
    "in einer anderen Sendung / Schloss": r"in einer anderen Sendung|in einem anderen Schloss",
    "Folge 87": r"Folge 87",
    "Milch": r"\bMilch\b",
    "Werbeblock": r"Werbeblock",
    "Nicht hinsetzen / nicht setzen": r"[Nn]icht hinsetzen|NICHT HINSETZEN|setz(?:e|en)? (?:dich|Sie sich) nicht",
    "Gedankenstrich im Satz ( – )": r" – ",
}
EN = {
    "Honestly / frankly / to be honest": r"\b(?:[Hh]onestly|[Ff]rankly|[Tt]o be honest)\b",
    "apparently": r"\b[Aa]pparently\b",
    "of course": r"\b[Oo]f course\b",
    "at least": r"\b[Aa]t least\b",
    "actually": r"\b[Aa]ctually\b",
    "Even … (Satzanfang)": r"(?:^|[.!?…] )Even (?!if|though)",
    "either … or": r"\b[Ee]ither\b",
    "not X, it's Y / isn't X, it's Y": r"(\b[Nn]ot an? [^.!?]{2,50}[,.] (?:[Ii]t's|[Tt]hat's|[Tt]his is)\b|\bisn't an? [^.!?]{2,50}[,.] (?:[Ii]t's|[Tt]hat's)\b)",
    "young man": r"\byoung man\b",
    "your grandpa (PIX)": r"\byour grandpa\b",
    "your grandfather (PIX)": r"\byour grandfather\b",
    "Batbloke mit Artikel": r"\b[Tt]he Batbloke\b",
    "Batbloke ohne Artikel": r"(?<![Tt]he )\bBatbloke\b",
    "Granny / Grandma": r"\b(?:Granny|Grandma|Gran)\b",
    "finally": r"\b[Ff]inally\b",
    "ad break": r"\b[Aa]d break|AD BREAK\b",
    "em dash ( – / — )": r" [–—] |—",
    "Umlaut oder ß im EN": r"[äöüÄÖÜß]",
}


def lies():
    with (ROOT / "game/lokalisierung/texte.csv").open(encoding="utf-8") as f:
        return [z for z in csv.DictReader(f) if z["keys"].startswith(("W4_", "FI_"))]


def raeume(zeilen):
    je = defaultdict(Counter)
    for z in zeilen:
        t = z["keys"].split("_")
        je[t[0] + "_" + t[1]][t[2]] += 1
    for raum, c in sorted(je.items(), key=lambda x: -sum(x[1].values())):
        n = sum(c.values())
        teile = ", ".join(f"{k} {v}" for k, v in c.most_common())
        print(f"{raum:10} {n:4}  {teile}")


def main():
    zeilen = lies()
    if "--raeume" in sys.argv:
        raeume(zeilen)
        return
    ids = "--ids" in sys.argv
    for sprache, muster in (("de", DE), ("en", EN)):
        print(f"\n===== {sprache.upper()} =====  (W4: {sum(z['keys'].startswith('W4_') for z in zeilen)} "
              f"Blasen, FI: {sum(z['keys'].startswith('FI_') for z in zeilen)} Blasen)")
        for name, m in muster.items():
            r = re.compile(m)
            treffer = {"W4": [], "FI": []}
            for z in zeilen:
                k = z["keys"]
                if "nur PIX" in name or "(PIX)" in name:
                    if "_PIX_" not in k:
                        continue
                if r.search(z[sprache]):
                    treffer[k[:2]].append(k)
            print(f"{name:52} W4 {len(treffer['W4']):3}   FI {len(treffer['FI']):3}")
            if ids:
                for ab in ("W4", "FI"):
                    if treffer[ab]:
                        print("     " + ab + ": " + " ".join(i[3:] for i in treffer[ab]))


if __name__ == "__main__":
    main()
