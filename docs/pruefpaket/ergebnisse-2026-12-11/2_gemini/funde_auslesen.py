"""Gemini-Sprachfunde (Auftrag 4) aus dem PDF-Rohtext auslesen und mit CSV und Codex-Bericht zusammenführen."""
import csv, glob, json, re, sys
from pathlib import Path

basis = Path(r"E:\Codex\2026-12-11\pruefpaket-max")
roh = (basis / "gemini" / "g4_raw.txt").read_text(encoding="utf-8").splitlines()

texte = {}
for f in glob.glob(str(basis / "pruefpaket" / "4_sprache" / "*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        texte[r["id"]] = (r.get("sprecher", ""), r.get("de", ""), r.get("en", ""), Path(f).name)

codex = (basis / "pruefpaket" / "ergebnisse" / "auftrag_4.md").read_text(encoding="utf-8").splitlines()

kopf = re.compile(r"^([A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+)\s+(DE/EN|DE|EN|DE \+ EN|beide)\s*$")
schwere = re.compile(r"^([0-9][0-9, –-]*)\s+(hoch|mittel|niedrig)\b(.*)$")
abschnitt = ""
funde = []
akt = None
durchgang = 0
for z in roh:
    s = z.strip()
    if s.startswith("Response:"):
        durchgang += 1
    if re.match(r"^\d\. (Fundtabelle|Muster-Liste|Wortspiele|Begriffsliste)", s):
        abschnitt = s.split(" ", 1)[1].split()[0]
        akt = None
        continue
    if s.startswith("Firefox about:blank") or re.match(r"^\d+ von \d+ \d", s) or s.startswith("ID Sprache") or s in ("Prüfpunkt", "(1–8)", "Schwere Problem Vorschlag"):
        continue
    m = kopf.match(s)
    if m and abschnitt == "Fundtabelle":
        akt = {"durchgang": durchgang, "id": m.group(1), "sprache": m.group(2), "zeilen": []}
        funde.append(akt)
        continue
    if akt is not None and abschnitt == "Fundtabelle":
        mm = schwere.match(s)
        if mm and "schwere" not in akt:
            akt["pruefpunkt"] = mm.group(1).strip()
            akt["schwere"] = mm.group(2)
            if mm.group(3).strip():
                akt["zeilen"].append("§" + mm.group(3).strip())
            else:
                akt["zeilen"].append("§")
            continue
        akt["zeilen"].append(s)

aus = []
for f in funde:
    text = " ".join(f["zeilen"])
    zitat, _, rest = text.partition("§")
    t = texte.get(f["id"])
    cx = [c.strip()[:600] for c in codex if f"`{f['id']}`" in c and ("| hoch |" in c or "| mittel |" in c or "| niedrig |" in c)]
    aus.append({
        "nr": len(aus) + 1, "durchgang": f["durchgang"], "id": f["id"], "sprache": f["sprache"],
        "schwere": f.get("schwere", "?"), "pruefpunkt": f.get("pruefpunkt", "?"),
        "gemini_zitat": zitat.strip(), "gemini_problem_vorschlag": rest.strip(),
        "csv": None if t is None else {"sprecher": t[0], "de": t[1], "en": t[2], "datei": t[3]},
        "codex": cx,
    })
(basis / "gemini" / "gemini_sprachfunde.json").write_text(json.dumps(aus, ensure_ascii=False, indent=1), encoding="utf-8")
from collections import Counter
print(len(aus), Counter(a["schwere"] for a in aus), Counter(a["durchgang"] for a in aus))
print("ohne CSV-Treffer:", [a["id"] for a in aus if a["csv"] is None])
print("auch bei Codex:", sum(1 for a in aus if a["codex"]))
