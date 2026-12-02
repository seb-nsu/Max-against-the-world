#!/usr/bin/env python3
"""Baut den Review-Bericht aus den Prüfer-Notizen und den handgeschriebenen Teilen.

Aufruf (aus beliebigem Verzeichnis):
    python3 docs/review/2026-11-21/werkzeuge/bericht/bauen.py

Eingaben:
    notizen/*.md                       Notizen der Prüfer (Fundtabellen, Abschnitte)
    werkzeuge/bericht/teile/*.md       handgeschriebene Teile (Zusammenfassung, Einordnung, Top-10)
    werkzeuge/bericht/plan.py          welche Abschnitte in welches Kapitel kommen
Ausgaben:
    bericht.md                         Einstieg: Zusammenfassung, kritische Funde, Inhalt
    bericht/NN-*.md                    Kapitel

Die Ausgaben nicht von Hand ändern, sondern Teile oder Plan ändern und neu bauen.
"""
import pathlib
import re
import sys

HIER = pathlib.Path(__file__).resolve().parent
WURZEL = HIER.parents[1]
sys.path.insert(0, str(HIER))
import funde as F  # noqa: E402

PRIO_RANG = {"kritisch": 0, "wichtig": 1, "kosmetisch": 2}
SPALTEN = ["ID", "Raum", "Priorität", "Kategorie", "Beschreibung", "Beleg", "Vorschlag"]

_notiz_cache = {}
MELDUNGEN = []


def notiz(kuerzel):
    if kuerzel not in _notiz_cache:
        p = WURZEL / "notizen" / f"{kuerzel}.md"
        _notiz_cache[kuerzel] = p.read_text(encoding="utf-8").splitlines() if p.exists() else []
    return _notiz_cache[kuerzel]


def teil(name):
    p = HIER / "teile" / name
    if not p.exists():
        MELDUNGEN.append(f"Teil fehlt: {name}")
        return f"> *Dieser Teil steht noch aus (`{name}`).*\n"
    return p.read_text(encoding="utf-8").rstrip() + "\n"


def _ebene(zeile):
    m = re.match(r"(#+) ", zeile)
    return len(m.group(1)) if m else 0


def abschnitt(kuerzel, titel, ebene=2, neu=None, ohne_funde=False, ohne_kopf=False, fehlt_ok=False, genau=False):
    """Abschnitt einer Notiz (Überschrift beginnt mit `titel`) mit verschobenen Überschriften."""
    zeilen = notiz(kuerzel)
    start = None
    for i, z in enumerate(zeilen):
        e = _ebene(z)
        if e and (z[e + 1:].strip() == titel if genau else z[e + 1:].strip().startswith(titel)):
            start, basis = i, e
            break
    if start is None:
        if not fehlt_ok:
            MELDUNGEN.append(f"Abschnitt fehlt: {kuerzel} / {titel}")
        return ""
    ende = len(zeilen)
    for j in range(start + 1, len(zeilen)):
        e = _ebene(zeilen[j])
        if e and e <= basis:
            ende = j
            break
    out = []
    block = zeilen[start:ende]
    if block and block[-1].strip() == "FERTIG":
        block = block[:-1]
    i = 0
    while i < len(block):
        z = block[i]
        e = _ebene(z)
        if e:
            if i == 0:
                if not ohne_kopf:
                    out.append("#" * ebene + " " + (neu or z[e + 1:].strip()))
            else:
                out.append("#" * min(6, e - basis + ebene) + " " + z[e + 1:].strip())
            i += 1
            continue
        if ohne_funde and z.lstrip().startswith("|") and F.zellen(z)[:1] == ["ID"]:
            # ganze Tabelle überspringen
            while i < len(block) and (block[i].lstrip().startswith("|") or not block[i].strip()):
                # Leerzeile gefolgt von weiterer Tabellenzeile ohne Kopf gehört noch dazu
                if not block[i].strip():
                    k = i + 1
                    if not (k < len(block) and block[k].lstrip().startswith("|")
                            and not (k + 1 < len(block) and set(block[k + 1].strip()) <= set("|-: ") and block[k + 1].strip())):
                        break
                i += 1
            continue
        out.append(z)
        i += 1
    text = "\n".join(out).strip() + "\n"
    return verlinken(text)


_beleg_re = re.compile(r"`((?:belege|kontrollpunkte|werkzeuge)/[^`\s]+?\.(?:png|gif|txt|json|md|py|sh))`")


def verlinken(text):
    """Belegpfade, die es gibt, anklickbar machen (Kapitel liegen in bericht/)."""
    def ers(m):
        pfad = m.group(1)
        if (WURZEL / pfad).exists():
            return f"[`{pfad}`](../{pfad})"
        return m.group(0)
    return _beleg_re.sub(ers, text)


def _zelle(text):
    return text.replace("\n", " ").strip()


def _spalte(d, *anfaenge):
    """Wert der ersten Spalte, deren Name mit einem der Anfänge beginnt (Tabellen der Prüfer heißen leicht verschieden)."""
    for a in anfaenge:
        for k, v in d.items():
            if k.startswith(a):
                return v
    return ""


def fundzeile(f, kurzverweis=None):
    d = dict(f["spalten"])
    d.setdefault("Raum", _spalte(d, "Raum", "Kette", "Figur"))
    d.setdefault("Beleg", _spalte(d, "Beleg"))
    d.setdefault("Beschreibung", _spalte(d, "Beschreibung", "Befund"))
    beschr = d.get("Beschreibung") or d.get("Befund") or ""
    vorschlag = d.get("Vorschlag", "")
    for extra in f.get("nachtraege", []):
        beschr += " **Nachtrag (zweiter Durchgang):** " + (extra["spalten"].get("Beschreibung") or extra["spalten"].get("Befund") or "")
        b2 = extra["spalten"].get("Beleg", "")
        if b2 and b2 not in d.get("Beleg", ""):
            d = dict(d, Beleg=d.get("Beleg", "") + "; " + b2)
        v2 = extra["spalten"].get("Vorschlag", "")
        if v2 and v2 not in vorschlag:
            vorschlag += " " + v2
    if kurzverweis:
        beschr += f" → Gehört zum Sammelfund **{kurzverweis}** (Kapitel „Weltübergreifend“)."
    prio = f["prio"]
    prio_text = f"**{prio}**" if prio == "kritisch" else prio
    if "Vorbehalt" in d.get("Priorität", ""):
        prio_text += ", unter Vorbehalt"
    m = re.search(r"\((im Reality-Check[^)]*)\)", d.get("Priorität", ""))
    if m:
        prio_text += f" ({m.group(1)})"
    ident = f"**{f['id']}**" if prio == "kritisch" else f["id"]
    zellen = [ident, d.get("Raum", d.get("Raum/Kette", "")), prio_text, d.get("Kategorie", ""),
              beschr, d.get("Beleg", d.get("Beleg (Datei)", "")), vorschlag]
    return "| " + " | ".join(_zelle(z) for z in zellen) + " |"


def fundtabelle(liste, sammel=None):
    if not liste:
        return "*Keine Funde.*\n"
    sammel = sammel or {}
    liste = sorted(liste, key=lambda f: (PRIO_RANG.get(f["prio"], 3), f["reihen"]))
    out = ["| " + " | ".join(SPALTEN) + " |", "|" + " --- |" * len(SPALTEN)]
    for f in liste:
        out.append(fundzeile(f, sammel.get(f["id"])))
    return verlinken("\n".join(out) + "\n")


def funde_einer_notiz(kuerzel):
    """Funde einer Notiz, gleiche ID zusammengeführt (spätere Zeile = Nachtrag)."""
    erg, nach_id = [], {}
    for n, f in enumerate(F.lesen(kuerzel)):
        f["reihen"] = n
        if f["id"] in nach_id:
            nach_id[f["id"]].setdefault("nachtraege", []).append(f)
            # die höhere Priorität gewinnt
            if PRIO_RANG.get(f["prio"], 3) < PRIO_RANG.get(nach_id[f["id"]]["prio"], 3):
                nach_id[f["id"]]["prio"] = f["prio"]
            continue
        nach_id[f["id"]] = f
        erg.append(f)
    return erg


def raum_zuordnen(f, regeln, fest):
    """Erster passender Raum nach der Stelle im Feld „Raum“; `fest` hat Vorrang."""
    if f["id"] in fest:
        return fest[f["id"]]
    raum = (f["spalten"].get("Raum") or "").lower()
    bester, pos = None, 10 ** 6
    for titel, woerter in regeln:
        for w in woerter:
            p = raum.find(w)
            if p != -1 and p < pos:
                bester, pos = titel, p
    return bester or regeln[0][0]


def zaehlen(liste):
    k = sum(1 for f in liste if f["prio"] == "kritisch")
    w = sum(1 for f in liste if f["prio"] == "wichtig")
    c = sum(1 for f in liste if f["prio"] == "kosmetisch")
    return len(liste), k, w, c


def zahlensatz(liste):
    n, k, w, c = zaehlen(liste)
    return f"{n} Funde: {k} kritisch, {w} wichtig, {c} kosmetisch"


def schreiben(pfad, text):
    pfad.parent.mkdir(parents=True, exist_ok=True)
    text = re.sub(r"\n{3,}", "\n\n", text).rstrip() + "\n"
    pfad.write_text(text, encoding="utf-8")
    return len(text.encode("utf-8"))


def main():
    import plan
    gesamt = plan.bauen(sys.modules[__name__])
    for name, text in gesamt.items():
        ziel = WURZEL / name
        groesse = schreiben(ziel, text)
        print(f"{name}: {groesse // 1024} KB")
    for m in MELDUNGEN:
        print("ACHTUNG:", m)


if __name__ == "__main__":
    main()
