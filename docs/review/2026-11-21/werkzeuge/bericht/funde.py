#!/usr/bin/env python3
"""Liest alle Fundtabellen aus den Prüfer-Notizen (notizen/*.md).

Ein Fund ist eine Tabellenzeile, deren Tabelle mit der Spalte "ID" beginnt.
Ausgabe: Liste von Datensätzen mit Notiz, Abschnitt, Spalten.
Aufruf: python3 funde.py [index|zaehlen]
"""
import re, sys, pathlib, json

WURZEL = pathlib.Path(__file__).resolve().parents[2]
NOTIZEN = ["pr-p", "pr-w1", "pr-w2", "pr-w3", "tx-a", "tx-b", "w4", "wf", "ext", "an-a", "an-b"]
ID_RE = re.compile(r"\*{0,2}((?:R5|GD|ND|TA|WF|AN|AP|X|P|W\d)[A-Z0-9]*-[A-Z0-9]+(?:-[A-Z0-9]+)*)\*{0,2}")


def zellen(zeile):
    z = zeile.strip()
    if z.startswith("|"):
        z = z[1:]
    if z.endswith("|"):
        z = z[:-1]
    teile = re.split(r"(?<!\\)\|", z)
    return [t.strip() for t in teile]


def lesen(kuerzel):
    pfad = WURZEL / "notizen" / f"{kuerzel}.md"
    if not pfad.exists():
        return []
    funde = []
    h2 = h3 = ""
    kopf = None
    zeilen = pfad.read_text(encoding="utf-8").splitlines()
    for nr, zeile in enumerate(zeilen, 1):
        if zeile.startswith("## "):
            h2, h3, kopf = zeile[3:].strip(), "", None
            continue
        if zeile.startswith("### "):
            h3, kopf = zeile[4:].strip(), None
            continue
        if not zeile.lstrip().startswith("|"):
            continue
        z = zellen(zeile)
        danach = zeilen[nr] if nr < len(zeilen) else ""
        if danach.lstrip().startswith("|") and set(danach.strip()) <= set("|-: "):
            kopf = z if z and z[0] == "ID" else None
            continue
        if kopf is None or set("".join(z)) <= set("-: "):
            continue
        m = ID_RE.fullmatch(z[0]) or ID_RE.match(z[0])
        if not m:
            continue
        d = dict(zip(kopf, z))
        prio_roh = d.get("Priorität", "")
        # das zuerst genannte Wort gilt ("wichtig (mit X zusammen kritisch)" ist wichtig)
        treffer = sorted((prio_roh.find(w), w) for w in ("kritisch", "wichtig", "kosmetisch") if w in prio_roh)
        prio = treffer[0][1] if treffer else prio_roh
        funde.append({
            "id": m.group(1), "notiz": kuerzel, "zeile": nr, "h2": h2, "h3": h3,
            "kopf": kopf, "zellen": z, "prio": prio, "spalten": d,
        })
    return funde


def alle():
    out = []
    for k in NOTIZEN:
        out += lesen(k)
    return out


def kurz(f, n=230):
    d = f["spalten"]
    text = d.get("Beschreibung") or d.get("Befund") or d.get("Grund") or ""
    m = re.match(r"\*\*(.+?)\*\*", text)
    if m and len(m.group(1)) > 25:
        text = m.group(1)
    text = re.sub(r"\s+", " ", text)
    return text[:n]


if __name__ == "__main__":
    modus = sys.argv[1] if len(sys.argv) > 1 else "zaehlen"
    fs = alle()
    if modus == "zaehlen":
        from collections import Counter
        for k in NOTIZEN:
            c = Counter(f["prio"] for f in fs if f["notiz"] == k)
            ids = [f["id"] for f in fs if f["notiz"] == k]
            print(k, len(ids), "eindeutig", len(set(ids)), dict(c))
        c = Counter(f["id"] for f in fs)
        print("mehrfach:", {k: v for k, v in c.items() if v > 1})
    elif modus == "index":
        nur = sys.argv[2:] or NOTIZEN
        for f in fs:
            if f["notiz"] in nur:
                d = f["spalten"]
                raum = d.get("Raum") or d.get("Zeilen-ID") or d.get("Raum/Kette") or ""
                print(f'{f["id"]} | {f["prio"][:4]} | {f["notiz"]} | {f["h3"] or f["h2"]} | {raum[:40]} | {d.get("Kategorie", d.get("Muster",""))[:30]} | {kurz(f)}')
