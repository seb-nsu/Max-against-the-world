#!/usr/bin/env python3
"""Text-Prüfer (tx), Review 23.12.2026: Zeilen eines Raums lesen.

Zeigt je Schlüssel aus game/lokalisierung/texte.csv den deutschen und den
englischen Wortlaut, dazu Sprecher und Regie aus dem Skript (docs/skript/*.md).
Nur lesen, schreibt nichts.

Aufruf:
  python3 tx_block.py W4_TEST [W4_RAU ...]      # Zeilen mit diesen Vorsätzen
  python3 tx_block.py --prosa welt-4            # nur Szenen-Prosa des Skripts (ohne Tabellen)
  python3 tx_block.py --abweichung              # Skript-Text gegen CSV (de) für W4_/FI_/ZS3_
"""
import csv, re, sys, pathlib

WURZEL = pathlib.Path(__file__).resolve().parents[4]
CSV = WURZEL / "game/lokalisierung/texte.csv"
SKRIPTE = {"W4_": WURZEL / "docs/skript/welt-4.md",
           "FI_": WURZEL / "docs/skript/zwischenspiele-und-finale.md",
           "ZS3_": WURZEL / "docs/skript/zwischenspiele-und-finale.md"}


def texte():
    with open(CSV, encoding="utf-8", newline="") as f:
        return [(r[0], r[1], r[2]) for r in csv.reader(f) if len(r) >= 3]


def skript_zeilen(pfad):
    """ID -> (Sprecher, Text, Regie) aus den Tabellen des Skripts."""
    aus = {}
    for z in pfad.read_text(encoding="utf-8").splitlines():
        if not z.startswith("| "):
            continue
        sp = [s.strip() for s in re.split(r"(?<!\\)\|", z.strip().strip("|"))]
        if len(sp) < 3:
            continue
        kid = sp[0].replace("\\_", "_").strip("`")
        if not re.match(r"^(W4|FI|ZS3)_", kid):
            continue
        aus[kid] = (sp[1], sp[2].replace("\\_", "_"), sp[3] if len(sp) > 3 else "")
    return aus


def main():
    arg = sys.argv[1:]
    if not arg:
        print(__doc__); return
    if arg[0] == "--prosa":
        name = arg[1]
        pfad = WURZEL / f"docs/skript/{name}.md"
        von = int(arg[2]) if len(arg) > 2 else 1
        for nr, z in enumerate(pfad.read_text(encoding="utf-8").splitlines(), 1):
            if nr < von or z.startswith("|") or not z.strip():
                continue
            print(f"{nr}: {z}")
        return
    sk = {}
    for p in set(SKRIPTE.values()):
        sk.update(skript_zeilen(p))
    if arg[0] == "--abweichung":
        t = {k: d for k, d, e in texte()}
        fehlt, anders = [], []
        for kid, (spr, txt, reg) in sk.items():
            blasen = [b.strip() for b in txt.split("//")]
            for i, b in enumerate(blasen):
                k = kid if i == 0 else f"{kid}_{i+1}"
                if k not in t:
                    fehlt.append(k)
                elif t[k].strip() != b:
                    anders.append((k, b, t[k]))
        nur_csv = [k for k in t if re.match(r"^(W4|FI|ZS3)_", k)
                   and re.sub(r"_\d$", "", k) not in sk and k not in sk]
        print("im Skript, nicht in CSV:", len(fehlt), fehlt[:40])
        print("nur in CSV:", len(nur_csv), nur_csv[:60])
        print("Text weicht ab:", len(anders))
        for k, a, b in anders:
            print(f"  {k}\n    Skript: {a}\n    CSV:    {b}")
        return
    for k, de, en in texte():
        if not any(k.startswith(v) for v in arg):
            continue
        basis = re.sub(r"_\d$", "", k) if re.search(r"_\d{4}_\d$", k) else k
        reg = sk.get(basis, ("", "", ""))[2]
        kurz = k
        print(f"{kurz} | {de}\n    EN: {en}" + (f"\n    [{reg}]" if reg and basis == k else ""))


if __name__ == "__main__":
    main()
