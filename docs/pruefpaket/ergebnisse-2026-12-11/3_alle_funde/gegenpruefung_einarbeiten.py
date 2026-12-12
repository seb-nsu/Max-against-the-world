"""Arbeitet die geprüften Änderungen aus Geminis Gegenprüfung in ALLE_FUNDE.csv ein.
Sicherung: ALLE_FUNDE_vor_gegenpruefung.csv. Druckt Kennzahlen wie zusammenfuehren.py."""
import csv, json, pathlib, shutil, collections

hier = pathlib.Path(__file__).parent
antw = hier.parent / "gegenpruefung" / "antworten"
haupt = hier / "ALLE_FUNDE.csv"
sicherung = hier / "ALLE_FUNDE_vor_gegenpruefung.csv"
if not sicherung.exists():
    shutil.copy(haupt, sicherung)

with open(sicherung, encoding="utf-8-sig", newline="") as f:
    r = csv.DictReader(f, delimiter=";")
    felder = r.fieldnames
    zeilen = list(r)
nach_nr = {z["Nr"]: z for z in zeilen}
for z in zeilen:
    z["Gegenpruefung"] = ""
felder = felder + ["Gegenpruefung"]

# Doppelte Lücken: D2 meldet Zeldina (= D1) und die Welt-3-Sperre (= Nr 75) erneut
UEBERSPRINGEN = {("D2", "W1_TURM_MAX_0110"), ("D2", "W3_SIM_MAX_0065")}
abweichend, neu = [], []
for kuerzel in ["D1", "D2", "D34"]:
    with open(antw / f"aenderungen_{kuerzel}.csv", encoding="utf-8-sig", newline="") as f:
        for a in csv.DictReader(f, delimiter=";"):
            if a["Nr"] == "NEU":
                j = json.loads(a["Neu"])
                if any(j.get("Ort_IDs", "").startswith(s) for k, s in UEBERSPRINGEN if k == kuerzel):
                    continue
                j["Gegenpruefung"] = f"neu aus {kuerzel}: {a['Grund']}"
                neu.append(j)
                continue
            z = nach_nr[a["Nr"]]
            if z[a["Spalte"]] != a["Alt"]:
                abweichend.append((kuerzel, a["Nr"], a["Spalte"]))
            z[a["Spalte"]] = a["Neu"]
            vermerk = f"{kuerzel}: {a['Spalte']} geändert"
            if vermerk not in z["Gegenpruefung"]:
                z["Gegenpruefung"] = (z["Gegenpruefung"] + "; " if z["Gegenpruefung"] else "") + vermerk

for i, j in enumerate(neu, start=len(zeilen) + 1):
    j["Nr"] = str(i)
    j["Teil"] = "G"
    zeilen.append({k: str(j.get(k, "")) for k in felder})

with open(haupt, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=felder, delimiter=";", quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(zeilen)

def zahl(s):
    try:
        return int(float(s or 0))
    except ValueError:
        return 0

k = collections.defaultdict(collections.Counter)
for z in zeilen:
    g = z["Empfehlung"] + (" " + z["Prio"] if z["Empfehlung"] == "umsetzen" else "")
    for s in (("gesamt", g), (z["Bereich"], g)):
        c = k[s]
        c["zeilen"] += 1
        c["de"] += zahl(z["Vertonung_DE"])
        c["en"] += zahl(z["Vertonung_EN"])
        c["zeichen"] += zahl(z["Zeichen_neu"])
        c["grafik_" + (z["Grafik"] or "-")] += 1
        if z["Code"].strip():
            c["code"] += 1
    k[("urteil", z["Urteil"])]["zeilen"] += 1
print("ALT_ABWEICHEND", abweichend)
print("NEU", len(neu), "ZEILEN", len(zeilen), "GEAENDERT", sum(1 for z in zeilen if z["Gegenpruefung"]))
for s, c in sorted(k.items()):
    print(" | ".join(s), dict(c))
