"""Rechnet den Vertonungsumfang je Fund neu: ganze Zeile statt nur geändertes Wort.

Für jede Zeile mit Vertonung_DE > 0 oder Vertonung_EN > 0 werden die Zeilen-IDs aus Text_IDs
genommen und auf alle Sprechblasen derselben Zeile erweitert (Grund-ID und _2, _3 ...), soweit sie
vertont sind. Gezählt werden Dateien und Zeichen des vollen Texts in DE und EN.
Schreibt die Spalten Neuaufnahme_DE_Dateien, Neuaufnahme_EN_Dateien, Zeichen_DE_voll, Zeichen_EN_voll
in ALLE_FUNDE.csv und druckt die Summen je Empfehlung und Prio."""
import csv, re, glob, pathlib, collections

hier = pathlib.Path(__file__).parent
paket = hier.parent / "pruefpaket" / "4_sprache"
repo = pathlib.Path(r"E:\Claude\Spiele-Basis\projekte\max-against-the-world\docs\audio")

text = {}
for p in glob.glob(str(paket / "*_de_en.csv")):
    with open(p, encoding="utf-8-sig", newline="") as f:
        for z in csv.DictReader(f):
            text[z["id"]] = (z.get("de", ""), z.get("en", ""))

def vertont(datei):
    with open(repo / datei, encoding="utf-8-sig", newline="") as f:
        return {z["ID"] for z in csv.DictReader(f)}
v_de, v_en = vertont("vertont.csv"), vertont("vertont-en.csv")

def grund(i):
    return re.sub(r"(_\d{3,4}[a-z]?)_\d{1,2}$", r"\1", i)
blasen = collections.defaultdict(set)
for i in set(text) | v_de | v_en:
    blasen[grund(i)].add(i)

ID = re.compile(r"\b[A-Z][A-Z0-9]{1,4}_[A-Z0-9]+(?:_[A-Z0-9]+)*\b")

def zahl(s):
    try:
        return int(float(s or 0))
    except ValueError:
        return 0

with open(hier / "ALLE_FUNDE.csv", encoding="utf-8-sig", newline="") as f:
    r = csv.DictReader(f, delimiter=";")
    felder = list(r.fieldnames)
    zeilen = list(r)
neu = ["Neuaufnahme_DE_Dateien", "Neuaufnahme_EN_Dateien", "Zeichen_DE_voll", "Zeichen_EN_voll"]
felder += [n for n in neu if n not in felder]

summe = collections.defaultdict(collections.Counter)
for z in zeilen:
    de_n = en_n = de_z = en_z = 0
    if zahl(z["Vertonung_DE"]) or zahl(z["Vertonung_EN"]):
        ids = set(ID.findall(z["Text_IDs"])) or set(ID.findall(z["Ort_IDs"]))
        voll = set()
        for i in ids:
            voll |= blasen.get(grund(i), {i})
        if zahl(z["Vertonung_DE"]):
            d = [i for i in voll if i in v_de]
            de_n, de_z = len(d), sum(len(text.get(i, ("", ""))[0]) for i in d)
            if de_n < zahl(z["Vertonung_DE"]):  # neue Zeilen, noch nicht vertont
                de_n = zahl(z["Vertonung_DE"])
        if zahl(z["Vertonung_EN"]):
            e = [i for i in voll if i in v_en]
            en_n, en_z = len(e), sum(len(text.get(i, ("", ""))[1]) for i in e)
            if en_n < zahl(z["Vertonung_EN"]):
                en_n = zahl(z["Vertonung_EN"])
        de_z = max(de_z, 0)
        en_z = max(en_z, 0)
    z.update({"Neuaufnahme_DE_Dateien": str(de_n), "Neuaufnahme_EN_Dateien": str(en_n),
              "Zeichen_DE_voll": str(de_z), "Zeichen_EN_voll": str(en_z)})
    g = z["Empfehlung"] + (" " + z["Prio"] if z["Empfehlung"] == "umsetzen" else "")
    c = summe[g]
    c["alt_de"] += zahl(z["Vertonung_DE"]); c["alt_en"] += zahl(z["Vertonung_EN"]); c["alt_zeichen"] += zahl(z["Zeichen_neu"])
    c["de"] += de_n; c["en"] += en_n; c["zeichen_de"] += de_z; c["zeichen_en"] += en_z

with open(hier / "ALLE_FUNDE.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=felder, delimiter=";", quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(zeilen)
for g, c in sorted(summe.items()):
    print(g, dict(c))
