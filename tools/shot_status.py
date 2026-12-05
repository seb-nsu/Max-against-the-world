#!/usr/bin/env python3
"""Zusammenfassung von docs/grafik/status-alle-shots.md je Abschnitt aus den Tabellenzeilen (Review 21.11., WF-13).

Die Liste selbst wird weiter von Hand geführt (Spalte „im Spiel“). Dieses Werkzeug zählt sie je Abschnitt
(Prolog/Finale PF, Welt 1 W1, Welt 2 W2, weltenübergreifend WU, Welt 3 W3) und schreibt den Block zwischen
<!-- zusammenfassung --> und <!-- /zusammenfassung --> neu.

  python3 tools/shot_status.py            # neu schreiben
  python3 tools/shot_status.py --pruefen  # Rückgabe 1, wenn der Block veraltet ist
"""
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

DATEI = Path(__file__).resolve().parent.parent / "docs/grafik/status-alle-shots.md"
ABSCHNITTE = OrderedDict([("PF", "Prolog und Finale"), ("W1", "Welt 1"), ("W2", "Welt 2"),
                          ("WU", "weltenübergreifend"), ("W3", "Welt 3"), ("W4", "Welt 4")])


def klasse(status):
    s = status.lower()
    if "nicht eingebaut" in s or s.strip() in ("", "nein"):
        return "offen"
    if "zurückgestellt" in s:
        return "bewusst zurückgestellt"
    if "abgedeckt" in s:
        return "abgedeckt durch andere Grafik"
    if "eingebaut" in s or "in main" in s:
        return "im Spiel"
    if "fertig" in s or "gebaut" in s:
        return "fertig, nicht im Spiel"
    return "offen"


def zaehlen(text):
    z = {k: Counter() for k in ABSCHNITTE}
    for zeile in text.splitlines():
        m = re.match(r"\| ((PF|W1|W2|WU|W3|W4)-[A-Z0-9-]+) \|", zeile)
        if not m:
            continue
        spalten = [s.strip() for s in zeile.strip().strip("|").split("|")]
        if len(spalten) < 6:
            continue
        z[m.group(2)][klasse(spalten[5])] += 1
    return z


def block(z):
    arten = ["im Spiel", "abgedeckt durch andere Grafik", "fertig, nicht im Spiel", "bewusst zurückgestellt", "offen"]
    kopf = "| Abschnitt | " + " | ".join(arten) + " | gesamt |"
    zeilen = [kopf, "| --- |" + " ---: |" * (len(arten) + 1)]
    summe = Counter()
    for k, name in ABSCHNITTE.items():
        if not z[k]:
            continue
        zeilen.append(f"| {name} ({k}) | " + " | ".join(str(z[k][a]) for a in arten) + f" | {sum(z[k].values())} |")
        summe += z[k]
    zeilen.append("| **gesamt** | " + " | ".join(f"**{summe[a]}**" for a in arten) + f" | **{sum(summe.values())}** |")
    return "<!-- zusammenfassung -->\n" + "\n".join(zeilen) + "\n<!-- /zusammenfassung -->"


def main():
    text = DATEI.read_text(encoding="utf-8")
    neu = re.sub(r"<!-- zusammenfassung -->.*?<!-- /zusammenfassung -->", lambda _: block(zaehlen(text)), text,
                 flags=re.S)
    if "--pruefen" in sys.argv:
        if neu != text:
            print("status-alle-shots.md: Zusammenfassung veraltet (python3 tools/shot_status.py)")
            return 1
        return 0
    DATEI.write_text(neu, encoding="utf-8")
    print(block(zaehlen(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
