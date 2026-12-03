[← Übersicht](00-uebersicht.md)

# AP-24 Klick-Durchspieltest und Prüfregeln für alle Welten

| | |
| --- | --- |
| **Status** | Teil erledigt (Teil 1 PR #52 gemergt, Teil 2 PR #54 offen); Rest offen: Klick-Durchspieltest, Anfangsstände, Gespräche in Tests |
| **Thread / PR** | PR #52, PR #54 (Stand 03.12.) |
| **Priorität** | Prio 2 (alle weiteren Punkte) |
| **Welle** | 4 bis 5 |
| **Aufwand** | groß (2 bis 4 Tage) |
| **Kosten** | 0 €; CI-Minuten |
| **Funde** | 9 (0 kritisch, 7 wichtig, 2 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-24 aus `docs/review/2026-11-21/arbeitspakete/AP-24-klick-durchspieltest-und-pruefregeln.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Die Tests sind grün, weil kein Test spielt: Zeiger, Hingehen, Menüs, Wartezeiten und Spielstände laufen in der CI nie, und dort lagen alle kritischen Funde. Die Fernsteuerung und die Lösungswege des Reviews sind die Grundlage für einen Klick-Durchspieltest.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| WF-02 | wichtig | Kein automatischer Test schickt einen Klick auf ein Objekt im Raum. | [11-workflow](../bericht/11-workflow.md) |
| WF-03 | wichtig | weiterhin offen (WF-05 vom 17.11., L-S01 vom 20.11., W3-13): | [11-workflow](../bericht/11-workflow.md) |
| WF-04 | wichtig | Der Welt-1-Test umgeht die Gespräche. | [11-workflow](../bericht/11-workflow.md) |
| WF-08 | wichtig | Das Zeigerraster hängt in Welt 3 an seinen eigenen Zeit-Einstellungen | [11-workflow](../bericht/11-workflow.md) |
| WF-10 | wichtig | Das Spiel fragt die Zeigerposition an drei Stellen beim Betriebssystem ab statt aus dem Mausereignis | [11-workflow](../bericht/11-workflow.md) |
| WF-11 | wichtig | Die Klickflächen-Prüfung in `pruefen.py` gilt nur für Welt 3 | [11-workflow](../bericht/11-workflow.md) |
| WF-19 | wichtig | Es gibt keinen festen Anfangsstand je Abschnitt. | [11-workflow](../bericht/11-workflow.md) |
| WF-05 | kosmetisch | Die Hilfe `_objekt()` im Welt-3-Test gibt ein unsichtbares Objekt zurück, wenn kein sichtbares mit der ID da ist (`treffer = o`). Ein Klick auf ein ausgeblendetes Prop … | [11-workflow](../bericht/11-workflow.md) |
| WF-18 | kosmetisch | Zwei Lessons widersprechen sich, und das Werkzeug folgt der schwächeren. | [11-workflow](../bericht/11-workflow.md) |

## Umsetzung Teil 1 (Nacht 02./03.12., PR #52)

- **WF-05 erledigt:** `_objekt()` im Welt-3-Test liefert nur noch sichtbare Objekte. Das deckte eine falsche Prüfung auf: Der Test erwartete nach R4 das Sparschwein, das seit W3-R03-01 ausgeblendet ist (Scherben liegen dort). Die Prüfung erwartet jetzt Scherben und Eieruhr und kein Sparschwein. Welt 3: 201 Prüfungen, 0 Fehler.
- **WF-11 erledigt:** Die Klickflächen-Prüfung in `tools/pruefen.py` gilt für alle Abschnitte: in Welt 3 als Warnung, sonst als Hinweis (`python3 tools/pruefen.py --hinweise`), weil `alles_pruefen` Warnungen als Fehler zählt. Sie meldet 24 Flächen in Prolog, Welt 1 und Welt 2, die oben unter der Leiste beginnen (y < 24), darunter `ausgang_dachboden` im Treppenhaus (GD-P-05). Ob diese Flächen verkleinert werden, gehört zu AP-17 (Teil 2).
- Offen: Klick-Durchspieltest mit der Fernsteuerung (WF-02), fester Anfangsstand je Abschnitt (WF-19), Gespräche in den Welt-1/2-Tests (WF-03/04), Zeigerposition aus dem Ereignis (WF-10), Zeigerraster (WF-08), Lessons-Widerspruch (WF-18).

## Was zu tun ist

1. Fernsteuerung (`werkzeuge/godot/_r5_fernsteuerung.gd`) und Lösungswege als Test übernehmen, mit Speichern und Laden an jedem Kontrollpunkt.
2. Fester Anfangsstand je Abschnitt (WF-19).
3. Welt-1- und Welt-2-Test führen Gespräche (WF-03, WF-04); `_objekt()` ohne unsichtbare Treffer (WF-05).
4. Zeigerposition aus dem Ereignis statt vom Betriebssystem (WF-10), Zeigerraster unabhängig von eigener Zeit (WF-08).
5. Prüfregeln (Längen, Klickflächen) für alle gebauten Abschnitte, Lessons-Widerspruch auflösen (WF-11, WF-18).

## Umsetzung Teil 2 (Nacht 03.12., PR #54, nur Software und Grafik)

- **WF-10, Teil:** Die Inventarleiste liest die Zeigerlage aus dem Ereignis; `bildschirmfoto.gd` bewegt den echten
  Mauszeiger nicht mehr. Die Stellen in Popochius Raum und im Boden-Hotspot bleiben (Addon nicht ändern).
- **WF-09 (eigentlich AP-25):** `CQ_FENSTER=aus` hält das Fenster außerhalb des Bildschirms (`Einstellungen`).

## Zulieferungen

**Von Sebastian**

- keine

**Aus anderen Paketen**

- Läuft am besten nach [AP-04](AP-04-figurenposition-abgleichen.md) und [AP-15](AP-15-speichern-und-laden.md), sonst schlägt der Test sofort fehl (dann als bekannte Fehler markieren).

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/tests/`, `.github/workflows/`, `tools/pruefen.py`, `game/skripte/spiel.gd` (Zeiger)

## Fertig, wenn

- CI spielt Prolog bis Welt 3 mit echten Klicks und lädt an jedem Kontrollpunkt.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Lange Läufe: nach der Regel für lange Läufe fragen (Projekt-Erinnerung).

## Belege und Quellen

- [Workflow](../bericht/11-workflow.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
