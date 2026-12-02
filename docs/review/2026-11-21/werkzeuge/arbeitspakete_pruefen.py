#!/usr/bin/env python3
"""Prüft, dass jeder Fund des Reviews genau einem Arbeitspaket zugeordnet ist.

Liest alle Funde so, wie der Bericht sie zählt (werkzeuge/bericht/), und die Fundtabellen
der Pakete (arbeitspakete/AP-*.md, Abschnitt „## Funde“, erste Spalte).
Aufruf: python3 docs/review/2026-11-21/werkzeuge/arbeitspakete_pruefen.py [--liste]
--liste gibt zusätzlich je Fund das Paket aus.
Ausgang 1, wenn ein Fund fehlt, doppelt ist oder ein Paket eine unbekannte Kennung nennt.
"""
import pathlib, re, sys

HIER = pathlib.Path(__file__).resolve().parent
WURZEL = HIER.parent
sys.path.insert(0, str(HIER / "bericht"))
import bauen as B  # noqa: E402
import plan  # noqa: E402


def funde_des_berichts():
    """Alle gezählten Funde (dieselben Listen wie die Tabelle „Zahlen“ im Bericht)."""
    listen = []
    orig = B.zaehlen

    def merken(liste):
        listen.append(liste)
        return orig(liste)

    B.zaehlen = merken
    try:
        plan.bauen(B)
    finally:
        B.zaehlen = orig
    kapitel = listen[-10:]  # die zehn Kapitelzeilen der Zahlentabelle
    return {f["id"]: f["prio"] for liste in kapitel for f in liste}


def funde_der_pakete():
    erg = {}
    for datei in sorted((WURZEL / "arbeitspakete").glob("AP-*.md")):
        paket = datei.name.split("-")[0] + "-" + datei.name.split("-")[1]
        im_abschnitt = False
        for zeile in datei.read_text(encoding="utf-8").splitlines():
            if zeile.startswith("## "):
                im_abschnitt = zeile.strip() == "## Funde"
                continue
            if im_abschnitt and zeile.startswith("| "):
                m = re.match(r"\| \[?`?([A-Z0-9]+(?:-[A-Z0-9]+)+)`?\]?", zeile)
                if m and m.group(1) != "ID":
                    erg.setdefault(m.group(1), []).append(paket)
    return erg


def main():
    bericht = funde_des_berichts()
    pakete = funde_der_pakete()
    fehler = 0
    fehlt = sorted(set(bericht) - set(pakete))
    unbekannt = sorted(set(pakete) - set(bericht))
    doppelt = sorted(i for i, p in pakete.items() if len(p) > 1)
    for i in fehlt:
        print(f"FEHLT: {i} ({bericht[i]}) ist keinem Paket zugeordnet")
    for i in unbekannt:
        print(f"UNBEKANNT: {i} in {', '.join(pakete[i])} steht nicht im Bericht")
    for i in doppelt:
        print(f"DOPPELT: {i} in {', '.join(pakete[i])}")
    fehler = len(fehlt) + len(unbekannt) + len(doppelt)
    if "--liste" in sys.argv:
        for i in sorted(pakete):
            print(f"{i}\t{', '.join(pakete[i])}")
    print(f"{len(bericht)} Funde im Bericht, {len(pakete)} in Paketen, {fehler} Probleme")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
