#!/usr/bin/env python3
"""KI-Protokoll mit Status, Kosten und Freigabe (Review 21.11., WF-12; AP-25, Entscheidung 188).

Jede KI-Erzeugung kommt ins Protokoll, auch Chat-Bilder, Meshy-Aufgaben und leere Antworten. Der Gemini-MCP
(gemeinsamer MCP-Server `gemini-bild` in Spiele-Basis/werkzeuge) schreibt seine Zeilen selbst; alles andere wird hier von Hand eingetragen.
Seit dem Umzug nach Spiele-Basis (04.12.2026) liegt das Protokoll im Repo (`docs/ki-protokoll.csv`, änderbar über
`KI_PROTOKOLL`), die Freigaben daneben in `docs/ki-freigaben.csv`. Das MCP gemini-bild schreibt seine Zeilen
nach Spiele-Basis/eingang/gemini; Bilder, die ins Spiel kommen, gehören mit ins Protokoll hier.

Spalten: Datum;Werkzeug und Modell;Prompt;Referenzen;Datei;Status;Kosten;Freigabe;Nacharbeit;Ähnlichkeitsprüfung
- Status: ok, leer (keine oder unbrauchbare Antwort), verworfen (Bild da, nicht genommen)
- Kosten: Zahl in der Einheit der Freigabe ($ oder Credits), auch für leere und verworfene Läufe
- Freigabe: Kennung aus docs/ki-freigaben.csv, leer für Kostenloses (Sebastians Gemini-Chat)
- Nacharbeit, Ähnlichkeitsprüfung: wie in docs/03-produktion.md (System 2); „ok“ ist Pflicht bei Parodiefiguren
Ältere Zeilen mit fünf Spalten bleiben gültig (Status, Kosten, Freigabe leer).

Aufrufe:
  python3 tools/ki_protokoll.py eintragen --werkzeug "Meshy Rig" --prompt "Gepard" --kosten 20 \\
          --freigabe meshy-welt4-finale [--status ok] [--datei pfad] [--referenzen a.png,b.png]
  python3 tools/ki_protokoll.py summe          # Verbrauch je Freigabe, Meldung ab 70 %
  python3 tools/ki_protokoll.py --pruefen      # Freigaben-Datei und Selbsttest (alles_pruefen.py)
"""
import argparse
import csv
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
FREIGABEN = WURZEL / "docs" / "ki-freigaben.csv"
PROTOKOLL = Path(os.environ.get("KI_PROTOKOLL", WURZEL / "docs" / "ki-protokoll.csv"))
KOPF = ["Datum", "Werkzeug und Modell", "Prompt", "Referenzen", "Datei", "Status", "Kosten", "Freigabe",
        "Nacharbeit", "Ähnlichkeitsprüfung"]
STATUS = ("ok", "leer", "verworfen")
MELDEGRENZE = 0.7


def _sauber(text) -> str:
    return str(text).replace(";", ",").replace("\n", " ").strip()


def freigaben(pfad: Path = FREIGABEN) -> dict:
    with pfad.open(encoding="utf-8", newline="") as f:
        return {z["Freigabe"]: z for z in csv.DictReader(f, delimiter=";")}


def eintragen(werkzeug: str, prompt: str, *, datei="", referenzen=(), status="ok", kosten=0.0,
              freigabe="", nacharbeit="", aehnlich="", protokoll: Path = PROTOKOLL) -> list[str]:
    """Schreibt eine Zeile und gibt Meldungen zurück (unbekannte Freigabe, 70 % erreicht, Grenze überschritten)."""
    if status not in STATUS:
        raise ValueError(f"Status {status!r}, erlaubt: {', '.join(STATUS)}")
    meldungen = []
    bekannt = freigaben()
    if freigabe and freigabe not in bekannt:
        meldungen.append(f"Freigabe {freigabe!r} steht nicht in docs/ki-freigaben.csv: vor dem nächsten Lauf klären")
    vorher = verbrauch(protokoll).get(freigabe, 0.0)
    protokoll.parent.mkdir(parents=True, exist_ok=True)
    neu = not protokoll.exists()
    with protokoll.open("a", encoding="utf-8", newline="\n") as f:
        if neu:
            f.write(";".join(KOPF) + "\n")
        f.write(";".join([f"{datetime.now():%Y-%m-%d %H:%M}", _sauber(werkzeug), _sauber(prompt),
                          _sauber(", ".join(referenzen)), _sauber(datei), status,
                          f"{float(kosten):g}", _sauber(freigabe), _sauber(nacharbeit), _sauber(aehnlich)]) + "\n")
    if freigabe in bekannt:
        grenze = float(bekannt[freigabe]["Grenze"])
        nachher = vorher + float(kosten)
        einheit = bekannt[freigabe]["Einheit"]
        if nachher > grenze:
            meldungen.append(f"{freigabe}: {nachher:g} von {grenze:g} {einheit}, Grenze überschritten. Stopp und melden")
        elif vorher < MELDEGRENZE * grenze <= nachher:
            meldungen.append(f"{freigabe}: {nachher:g} von {grenze:g} {einheit} ({nachher / grenze:.0%}), "
                             "70 % erreicht. Sebastian melden")
    return meldungen


def verbrauch(protokoll: Path = PROTOKOLL) -> dict:
    summe: dict = {}
    if not protokoll.exists():
        return summe
    with protokoll.open(encoding="utf-8", newline="") as f:
        for z in csv.reader(f, delimiter=";"):
            if not z or z[0] == "Datum" or len(z) < 8:
                continue
            try:
                summe[z[7]] = summe.get(z[7], 0.0) + float(z[6] or 0)
            except ValueError:
                continue
    return summe


def summe_zeigen(protokoll: Path = PROTOKOLL) -> int:
    bekannt = freigaben()
    v = verbrauch(protokoll)
    print(f"Protokoll: {protokoll}{'' if protokoll.exists() else ' (noch keins)'}")
    for name, f in bekannt.items():
        grenze = float(f["Grenze"])
        anteil = v.get(name, 0.0) / grenze if grenze else 0
        marke = "  ÜBER DER GRENZE" if anteil > 1 else ("  ab 70 %: melden" if anteil >= MELDEGRENZE else "")
        print(f"  {name:22} {v.get(name, 0.0):8g} von {grenze:g} {f['Einheit']:8} {anteil:5.0%}{marke}")
    for name in sorted(set(v) - set(bekannt) - {""}):
        print(f"  {name:22} {v[name]:8g}  ohne Eintrag in docs/ki-freigaben.csv")
    return 0


def pruefen() -> int:
    fehler = []
    try:
        bekannt = freigaben()
    except (OSError, KeyError) as e:
        print(f"FEHLER docs/ki-freigaben.csv nicht lesbar: {e}")
        return 1
    for name, f in bekannt.items():
        try:
            float(f["Grenze"])
        except (TypeError, ValueError):
            fehler.append(f"{name}: Grenze {f['Grenze']!r} ist keine Zahl")
        if f["Einheit"] not in ("$", "Credits"):
            fehler.append(f"{name}: Einheit {f['Einheit']!r}, erlaubt sind $ und Credits")
        if not (f.get("Wortlaut") or "").strip():
            fehler.append(f"{name}: wörtliche Freigabe fehlt")
    # Selbsttest auf einer Probedatei: 70-%-Meldung genau einmal, Überschreitung, alte Zeilen mit 5 Spalten
    name, f = next(iter(bekannt.items()))
    grenze = float(f["Grenze"])
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "ki_protokoll.csv"
        p.write_text("Datum;Werkzeug und Modell;Prompt;Referenzen;Datei\n2026-11-20 10:00;Gemini;alt;;x.png\n",
                     encoding="utf-8")
        m1 = eintragen("Test", "a", kosten=grenze * 0.5, freigabe=name, protokoll=p)
        m2 = eintragen("Test", "b", kosten=grenze * 0.25, freigabe=name, protokoll=p, status="leer")
        m3 = eintragen("Test", "c", kosten=grenze * 0.1, freigabe=name, protokoll=p)
        m4 = eintragen("Test", "d", kosten=grenze * 0.2, freigabe=name, protokoll=p, status="verworfen")
        if m1 or len(m2) != 1 or "70 %" not in m2[0] or m3 or len(m4) != 1 or "überschritten" not in m4[0]:
            fehler.append(f"Selbsttest Meldungen falsch: {m1} {m2} {m3} {m4}")
        if abs(verbrauch(p).get(name, 0) - grenze * 1.05) > 1e-6:
            fehler.append(f"Selbsttest Summe falsch: {verbrauch(p)}")
    for z in fehler:
        print("FEHLER", z)
    print(f"{len(bekannt)} Freigaben, Selbsttest {'ok' if not fehler else 'fehlgeschlagen'}")
    return 1 if fehler else 0


def main() -> int:
    if "--pruefen" in sys.argv:
        return pruefen()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    unter = ap.add_subparsers(dest="befehl")
    e = unter.add_parser("eintragen")
    e.add_argument("--werkzeug", required=True)
    e.add_argument("--prompt", required=True)
    e.add_argument("--kosten", type=float, default=0.0)
    e.add_argument("--freigabe", default="")
    e.add_argument("--status", default="ok", choices=STATUS)
    e.add_argument("--datei", default="")
    e.add_argument("--referenzen", default="")
    e.add_argument("--nacharbeit", default="")
    e.add_argument("--aehnlich", default="", help="Ähnlichkeitsprüfung, z. B. ok")
    unter.add_parser("summe")
    a = ap.parse_args()
    if a.befehl == "eintragen":
        refs = [r for r in a.referenzen.split(",") if r]
        for m in eintragen(a.werkzeug, a.prompt, datei=a.datei, referenzen=refs, status=a.status,
                           kosten=a.kosten, freigabe=a.freigabe,
                           nacharbeit=a.nacharbeit, aehnlich=a.aehnlich):
            print("MELDUNG", m)
        return 0
    return summe_zeigen()


if __name__ == "__main__":
    sys.exit(main())
