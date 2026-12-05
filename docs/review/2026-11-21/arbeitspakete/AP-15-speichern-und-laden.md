[← Übersicht](00-uebersicht.md)

# AP-15 Speichern und Laden stellt den ganzen Zustand wieder her

| | |
| --- | --- |
| **Status** | erledigt bis auf R5-W1-44 (Waldemar nach dem Laden, an den Klicktest übergeben); Neustart mit Startoptionen (R5-P-07 b) am 03.12. |
| **Thread / PR** | PR #52, PR #54 (Stand 03.12.) |
| **Priorität** | Prio 2 (alle weiteren Punkte) |
| **Welle** | 4 (vor allen weiteren Prio-2-Paketen) |
| **Aufwand** | mittel (1 bis 2 Tage mit Tests) |
| **Kosten** | 0 € |
| **Funde** | 10 (4 kritisch, 4 wichtig, 2 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-15 aus `docs/review/2026-11-21/arbeitspakete/AP-15-speichern-und-laden.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Vier der acht kritischen Funde: Gegenstände fehlen nach dem Laden eines älteren Stands, Gespräche hängen nach Beenden und Fortsetzen, Rätsel 9 von Welt 2 ist nach dem Laden nicht lösbar (Kommazahlen aus JSON), Welt 3 endet nie, wenn man in der Schluss-Szene beendet. Das trifft jeden, der an zwei Abenden spielt.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-P-01 | **kritisch** | Wer in derselben Sitzung einen älteren Stand lädt (F9 oder Pause → Laden), verliert alle Gegenstände, die er seit jenem Stand aufgehoben hat. | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-34 | **kritisch** | Nach Beenden und Laden hängt jedes Gespräch, das vor dem Speichern schon einmal geöffnet war. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-RC-01 | **kritisch** | Wer zwischen der Sphinx (R8) und dem letzten Konter einen Stand lädt, kann R9 nicht mehr lösen. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-22 | **kritisch** | Wer das Spiel während des Welt-Endes beendet und fortsetzt, kann Welt 3 nicht mehr abschließen. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-P-19 | wichtig | Gegenstück zu R5-P-01: Nach einem Programm-Neustart und Laden liegen verbrauchte Gegenstände wieder im Raum. Im Zwischenspiel 1 hängt der Drahtkleiderbügel wieder im … | [01-prolog](../bericht/01-prolog.md) |
| R5-W2-06 | wichtig | Wer in derselben Sitzung einen älteren Stand lädt, bekommt schon gewählte Gesprächsoptionen nicht wieder: R9 wird unlösbar. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W1-43 | wichtig | Das zweite Laden in einer Sitzung vereinigt die Inventare. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-44 | wichtig | Nach dem Laden eines älteren Stands steht Waldemar außerhalb der Brücke, R4c ist dann nicht lösbar. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-39 | kosmetisch | Nach dem Laden eines Welt-1-Stands aus Welt 2 heraus spricht Pixel auf dem Dorfplatz sofort zwei zweite Hälften von Welt-2-Zurufen: „Zwei von drei Dingen hier bewegen … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-P-07 | kosmetisch | „Hauptmenü“ im Pausemenü startet das Programm neu (`Spiel.zum_hauptmenue()`, `OS.set_restart_on_exit(true, OS.get_cmdline_args())`). Die Sicherheitsabfrage davor ist gut … | [01-prolog](../bericht/01-prolog.md) |

## Was zu tun ist

1. Sichtbarkeit der Props an gespeicherte Schalter hängen statt an Popochius `ever_collected` (R5-P-01, R5-P-19).
2. Gespräche: `_has_done_init` nicht speichern, `build_options()` vor `_load_dialog_options` erzwingen (R5-W1-34, R5-W2-06).
3. Zahlen aus dem Spielstand als ganze Zahlen zurückholen; alle `in`/`has` auf Zahlenlisten prüfen (R5-RC-01).
4. Schluss-Szene Welt 3 an den Zustand hängen (R5-W3-22). Zweites Laden vereinigt Inventare (R5-W1-43), Waldemar nach dem Laden (R5-W1-44), Pixel-Zeilen nach dem Laden (R5-W1-39), Hauptmenü ohne Neustart (R5-P-07).
5. Tests: speichern, Gegenstand nehmen, **älteren** Stand laden; Prozess neu starten und jedes Gespräch öffnen; nach R8 speichern, laden, R9 lösen.

## Umsetzung Teil 1 (Nacht 02./03.12., PR #52)

- **Gegenstände (R5-P-01, R5-P-19):** `Zustand.genommen` (gespeichert) merkt jeden Gegenstand, der ins Inventar
  kam (`I.item_added` in `Spiel._ready`). `CQRaum._zustand_anwenden()` blendet Props nach
  `Zustand.ist_genommen()` statt nach Popochius `ever_collected`. Alte Spielstände ohne den Eintrag fallen auf
  `ever_collected` zurück.
- **Zweites Laden (R5-W1-43):** `CQSaveLoad.daten_anwenden()` leert vorher die Inventare (Spieler, Max, Pixel und
  alle Figuren aus dem Stand) mit `clean_inventory_bg`.
- **Gespräche (R5-W1-34, R5-W2-06):** eigenes `_gespraeche_laden()`: alle Gespräche erst auf Anfang (Optionen
  sichtbar, nicht gewählt), dann je gespeichertem Gespräch die Werte ohne `_has_done_init`, `build_options()`,
  danach die Optionen.
- **Zahlen (R5-RC-01):** `Zustand._ganzzahl_wenn_moeglich()` wandelt auch in Listen und Tabellen.
- **Welt-3-Ende (R5-W3-22):** `welt_3.gd`: Schluss-Szene in `_abschluss_basis()` und `_abschluss_strasse()`
  geteilt; `nach_laden_widerstandsbasis` und `nach_laden_unterstadt_strasse` setzen sie fort, wenn R11 gelöst ist.
- **Test:** `tests/speichern_laden.gd` (16 Prüfungen, in der CI): älterer Stand, zweites Laden, Gespräch im
  frischen Prozess, Gespräch ohne Eintrag im Stand, Zahlen in Listen.

Damals offen (überholt, gültig ist der Status oben): R5-W1-44 (Waldemar nach dem Laden; `CQRaum.figuren_einrenken()` aus AP-04 stellt Figuren außerhalb des Raums an ihren Layout-Platz zurück, das dürfte es beheben, nicht nachgestellt), R5-W1-39 (Pixel-Zurufe nach dem Laden), R5-P-07 (Hauptmenü ohne
Neustart); das Welt-3-Ende ist nur im Code und als Methodenprüfung getestet, nicht mit einem echten Stand.

## Umsetzung Teil 2 (Nacht 03.12., PR #54, nur Software und Grafik)

- **Zurufe beim Laden (R5-W1-39):** `CQSaveLoad.daten_anwenden()` beendet einen laufenden Zuruf und setzt den
  Ruhe-Zeitgeber zurück (`Spiel.zurufe_zuruecksetzen`); die zweite Hälfte eines alten Zurufs kommt nicht mehr.
- Nicht geändert: R5-P-07 (Hauptmenü ohne Neustart). Der Neustart ist der einzige sichere Weg zu einem ganz
  frischen Popochiu-Zustand; ohne echten Klicklauf wäre ein Umbau riskanter als der kosmetische Fund.
  R5-W1-44 weiter nicht nachgestellt (AP-04 stellt Figuren außerhalb des Raums zurück).

## Umsetzung Teil 3 (03.12., Thread „Text- und Entscheidungspunkte durchgehen“)

Die Textreste aus der Nacht sind umgesetzt (Commits auf `claude/project-thread-rtrufp`): Tastennamen deutsch (R5-P-06), Zeigertext als ganzer Satz `UI_BENUTZEN_MIT` (GD-P-02), Reste in Opas Fundkiste und Vertragsrückgabe (R5-W2-36, R5-W1-26), Telefonbuch benutzen nimmt die Seite (R5-W3-23), Notizbuch-Ziele Welt 2 und 3 (R5-W2-31), Hinweise je Teilstand (R5-P-16, R5-W1-02, R5-W1-03, GD-W1-11, GD-W1-12, GD-W2-11, R5-W3-10, R5-W3-18), Leertexte im Notizbuch (R5-P-05b), Neustart mit Startoptionen (R5-P-07 b). Nicht nachgestellte Fehler (R5-W1-44, R5-W2-18) liegen beim Klick-Durchspieltest.

## Zulieferungen

**Von Sebastian**

- keine

**Aus anderen Paketen**

- Nach [AP-04](AP-04-figurenposition-abgleichen.md) (Position), weil R5-W1-44 dieselbe Ursache haben kann.
- [AP-12](AP-12-regie-welt-3.md) ändert dieselbe Schluss-Szene von Welt 3; nacheinander.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/skripte/cq_save_load.gd`, `spielstand.gd`, `zustand.gd`, `objekte/cq_raum.gd`, `objekte/cq_dialog.gd`, `welt_2.gd` (Konter), `welt_3.gd` (Schluss)

## Fertig, wenn

- Die drei Tests oben grün in der CI.
- Die kritischen Funde mit den Befehlsfolgen aus dem Bericht nachgestellt und behoben.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Popochius Dateien unter `addons/` nicht ändern; Lösung im eigenen Code.

## Belege und Quellen

- [Bericht, alle kritischen Funde](../bericht.md)
- [Weltübergreifend M-02](../bericht/09-weltuebergreifend.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
