"""Führt teil_*.csv zu ALLE_FUNDE.csv zusammen und druckt Kennzahlen als JSON."""
import csv, json, pathlib, collections

hier = pathlib.Path(__file__).parent
teile = ["teil_A.csv", "teil_B.csv", "teil_C1.csv", "teil_C2.csv", "teil_D.csv"]
zeilen, kopf = [], None
for t in teile:
    with open(hier / t, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f, delimiter=";")
        kopf = kopf or r.fieldnames
        for z in r:
            z["Teil"] = t[5:-4]
            zeilen.append(z)

ordnung = {"umsetzen": 0, "prüfen": 1, "nicht umsetzen": 2}
prio = {"A": 0, "B": 1, "C": 2, "": 3}
zeilen.sort(key=lambda z: (ordnung.get(z["Empfehlung"], 9), prio.get(z["Prio"], 3), z["Bereich"]))
for i, z in enumerate(zeilen, 1):
    z["Nr"] = str(i)

def zahl(s):
    try:
        return int(float(s or 0))
    except ValueError:
        return 0

felder = ["Nr"] + kopf + ["Teil"]
with open(hier / "ALLE_FUNDE.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=felder, delimiter=";", quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(zeilen)

k = collections.defaultdict(lambda: collections.Counter())
for z in zeilen:
    gruppe = z["Empfehlung"] + (" " + z["Prio"] if z["Empfehlung"] == "umsetzen" else "")
    for schluessel in (("gesamt", gruppe), (z["Bereich"], gruppe)):
        c = k[schluessel]
        c["zeilen"] += 1
        c["de"] += zahl(z["Vertonung_DE"])
        c["en"] += zahl(z["Vertonung_EN"])
        c["zeichen"] += zahl(z["Zeichen_neu"])
        c["grafik_" + (z["Grafik"] or "-")] += 1
        c["aufwand_" + (z["Aufwand"] or "-")] += 1
        if z["Code"].strip():
            c["code"] += 1
    k[("quelle", z["Quelle"])]["zeilen"] += 1
    k[("urteil", z["Urteil"])]["zeilen"] += 1
    k[("bereich", z["Bereich"])]["zeilen"] += 1
print(json.dumps({" | ".join(a): dict(b) for a, b in sorted(k.items())}, ensure_ascii=False, indent=1))
print("ZEILEN", len(zeilen))
