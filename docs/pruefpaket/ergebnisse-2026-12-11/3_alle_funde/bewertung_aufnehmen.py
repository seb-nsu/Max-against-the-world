"""Nimmt die lösbaren Funde aus der Bewertung vom 13.12.2026 (Codex und Gemini, Bewertungspaket)
als Teil I in ALLE_FUNDE.csv auf. Quelle: teil_I.csv. Läuft mehrfach: alte Teil-I-Zeilen werden
vorher entfernt. Nummern laufen hinter dem bisherigen Bestand weiter.
Auswertung Fund für Fund: Projektordner bewertung-auswertung-2026-12-13/auswertung.md."""
import csv, collections, pathlib

hier = pathlib.Path(__file__).parent
haupt = hier / "ALLE_FUNDE.csv"
with open(haupt, encoding="utf-8-sig", newline="") as f:
    r = csv.DictReader(f, delimiter=";")
    felder = list(r.fieldnames)
    zeilen = [z for z in r if z["Teil"] != "I"]
nr = max(int(z["Nr"]) for z in zeilen)
with open(hier / "teil_I.csv", encoding="utf-8-sig", newline="") as f:
    for z in csv.DictReader(f, delimiter=";"):
        nr += 1
        zeilen.append({**{k: "" for k in felder}, **z, "Nr": str(nr), "Teil": "I"})
with open(haupt, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=felder, delimiter=";", quoting=csv.QUOTE_ALL, lineterminator="\n")
    w.writeheader()
    w.writerows(zeilen)
teil_i = [z for z in zeilen if z["Teil"] == "I"]
print(len(zeilen), "Zeilen, Teil I:", len(teil_i), dict(collections.Counter((z["Empfehlung"], z["Prio"]) for z in teil_i)))
