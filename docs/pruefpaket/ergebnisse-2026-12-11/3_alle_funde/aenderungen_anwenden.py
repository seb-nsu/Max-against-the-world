"""Wendet Änderungsdateien (Nr;Spalte;Alt;Neu;Grund) auf die aktuelle ALLE_FUNDE.csv an.
Aufruf: py -I aenderungen_anwenden.py KUERZEL=pfad.csv [...]  Sicherung: ALLE_FUNDE_vor_<KUERZEL...>.csv"""
import csv, json, sys, shutil, pathlib, collections

hier = pathlib.Path(__file__).parent
haupt = hier / "ALLE_FUNDE.csv"
auftraege = [a.split("=", 1) for a in sys.argv[1:]]
shutil.copy(haupt, hier / f"ALLE_FUNDE_vor_{'_'.join(k for k, _ in auftraege)}.csv")

with open(haupt, encoding="utf-8-sig", newline="") as f:
    r = csv.DictReader(f, delimiter=";")
    felder = list(r.fieldnames)
    zeilen = list(r)
nach_nr = {z["Nr"]: z for z in zeilen}
wer = collections.defaultdict(list)
abweichend, neu = [], 0
for kuerzel, pfad in auftraege:
    with open(pfad, encoding="utf-8-sig", newline="") as f:
        for a in csv.DictReader(f, delimiter=";"):
            if a["Nr"] == "NEU":
                j = json.loads(a["Neu"])
                j["Nr"] = str(len(zeilen) + 1)
                j["Teil"] = "H" if j.get("Bereich") == "Animation" else "G"
                j["Gegenpruefung"] = f"neu aus {kuerzel}: {a['Grund']}"
                zeilen.append({k: str(j.get(k, "")) for k in felder})
                neu += 1
                continue
            z = nach_nr[a["Nr"]]
            wer[(a["Nr"], a["Spalte"])].append(kuerzel)
            if z[a["Spalte"]] != a["Alt"]:
                abweichend.append((kuerzel, a["Nr"], a["Spalte"]))
            z[a["Spalte"]] = a["Neu"]
            v = f"{kuerzel}: {a['Spalte']} geändert"
            if v not in z.get("Gegenpruefung", ""):
                z["Gegenpruefung"] = (z["Gegenpruefung"] + "; " if z.get("Gegenpruefung") else "") + v

with open(haupt, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=felder, delimiter=";", quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(zeilen)
print("ALT_ABWEICHEND", abweichend)
print("KONFLIKTE", {k: v for k, v in wer.items() if len(v) > 1})
print("NEU", neu, "ZEILEN", len(zeilen))
