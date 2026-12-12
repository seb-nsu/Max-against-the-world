"""Nimmt die Fundtabellen aus Auftrag 6 (Animationen) als Teil H in ALLE_FUNDE.csv auf.
Empfehlung vorläufig nach Codex-Schwere (noch ohne Gegenprüfung):
sofort -> umsetzen A in Prolog und Welt 1 (Demo), sonst B; Hinsehen -> umsetzen C; Feinschliff -> nicht umsetzen;
Befunde zu den 10 Korrekturen mit größter Wirkung (Finale) -> B, soweit sie ohnehin umgesetzt würden."""
import csv, re, pathlib, shutil, collections
hier = pathlib.Path(__file__).parent
erg = hier.parent / "pruefpaket" / "ergebnisse"
haupt = hier / "ALLE_FUNDE.csv"
shutil.copy(haupt, hier / "ALLE_FUNDE_vor_animationen.csv")
Z = list(csv.DictReader(open(haupt, encoding="utf-8-sig", newline=""), delimiter=";"))
felder = list(Z[0].keys())
if any(z["Teil"] == "H" for z in Z):
    raise SystemExit("Teil H ist schon drin")
modell = {"prolog": "6.2", "welt-1": "6.2", "welt-2": "6.2", "welt-3": "6.2", "welt-4": "6.3", "finale": "6.3"}
def sauber(s): return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s).replace("`", "").strip()
top = []
fin = (erg / "auftrag_6_finale.md").read_text(encoding="utf-8")
for m in re.finditer(r"^\| (\d+) \| ([^|]+) \|", fin.split("### Zehn Korrekturen")[1], re.M):
    teile = [t.strip() for t in m.group(2).split("·")]
    top.append((teile[1], [a.strip() for a in teile[2].split(",")]))
st = collections.Counter()
for ab in modell:
    text = (erg / f"auftrag_6_{ab}.md").read_text(encoding="utf-8")
    block = re.split(r"^## 2\..*$", text, flags=re.M)[1]
    block = re.split(r"^## 3\.", block, flags=re.M)[0]
    for zeile in block.splitlines():
        if not zeile.startswith("|") or zeile.startswith("| Datei") or zeile.startswith("| :"):
            continue
        c = [sauber(x) for x in zeile.strip().strip("|").split(" | ")]
        if len(c) < 8: continue
        datei, figur, anim, bilder, punkte, schwere, problem, korr = c[:8]
        s = schwere.lower()
        if "sofort" in s: emp, prio = "umsetzen", ("A" if ab in ("prolog", "welt-1") else "B")
        elif "hinsehen" in s: emp, prio = "umsetzen", "C"
        else: emp, prio = "nicht umsetzen", ""
        if ab == "finale" and emp == "umsetzen" and any(f == figur and anim in a for f, a in top):
            emp, prio = "umsetzen", "B"
        st[(emp, prio)] += 1
        Z.append({k: "" for k in felder} | {
            "Nr": str(len(Z) + 1), "Bereich": "Animation", "Auftrag": "6", "Abschnitt": ab,
            "Ort_IDs": f"{datei} · {figur} · {anim} · Bilder {bilder}", "Quelle": "Codex",
            "Codex_Schwere": schwere, "Befund": problem, "Urteil": "ungeprüft",
            "Empfehlung": emp, "Prio": prio, "Aenderung": korr, "Grafik": "Animation nachbessern",
            "Vertonung_DE": "0", "Vertonung_EN": "0", "Zeichen_neu": "0", "Aufwand": "S", "Teil": "H",
            "Gegenpruefung": f"Auftrag 6, gpt-{modell[ab]}-astra; Prüfpunkte {punkte}; Empfehlung vorläufig nach Schwere"})
with open(haupt, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=felder, delimiter=";", quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(Z)
print(len(Z), dict(st), "TOP", len(top))
