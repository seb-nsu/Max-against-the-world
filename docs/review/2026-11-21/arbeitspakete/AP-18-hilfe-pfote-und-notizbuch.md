[← Übersicht](00-uebersicht.md)

# AP-18 Hilfe-Pfote und Notizbuch kennen den Stand

| | |
| --- | --- |
| **Status** | erledigt (Ziele und Hinweise am 03.12.) |
| **Thread / PR** | PR #52, PR #54 (Stand 03.12.) |
| **Priorität** | Prio 2 (alle weiteren Punkte) |
| **Welle** | 5 |
| **Aufwand** | mittel |
| **Kosten** | 0 € |
| **Funde** | 17 (0 kritisch, 11 wichtig, 6 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-18 aus `docs/review/2026-11-21/arbeitspakete/AP-18-hilfe-pfote-und-notizbuch.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Die Pfote kennt Inventar und Teilstand nicht, bleibt auf erledigten Rätseln stehen und sagt „nichts offen“, wo etwas offen ist; das Notizbuch führt in Welt 2 keine Ziele und zeigt Textschlüssel (M-09).

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| GD-P-08 | wichtig | Vom Vorgänger als offen gemeldet, hier geklärt: Die Kalender-Nahansicht öffnet nur beim ersten Ansehen, danach kommen Wiederholungszeilen (`SYS_WDH_MAX_0150`, `0180`, … | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-01 | wichtig | Die Pfote bleibt nach R10 auf R10 stehen. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-02 | wichtig | Die Pfote sagt „Gerade ist nichts offen. Geh irgendwohin, wo du noch nicht warst …“ (`W1_HINT_PIX_0010`), wenn kein Rätsel eines besuchten Raums offen ist: direkt bei … | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-06 | wichtig | Bestätigt (Stand `w31`, Luftschloss): Seite „Regeln und Passwort-Teile“ führt nur drei Überschriften („- Märchen-Satzung“, „- Alwins Hinweiszettel“, „- Moderworts … | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-11 | wichtig | Bestätigt: Pfote R3 Stufe 1 „… und wir haben null“ mit zwei Ziegen im Raum. | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-12 | wichtig | Bestätigt: Pixel auf eine Ziege vor dem Vorlesen → `W1_WECH_PIX_0110` („Ich rede nicht mit Menschen …“); Pfote danach `W1_HINT_PIX_0412`, nach dem Vorlesen weiter Stufe … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-42 | wichtig | Der Lösungshinweis zu R9 funktioniert wörtlich nicht. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-01 | wichtig | Das Notizbuch führt in Welt 2 keine Ziele und keine Regeln. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-31 | wichtig | Die Ziele-Seite des Notizbuchs zeigt Textschlüssel. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-48 | wichtig | Nachtrag zu R5-W2-31 mit allen acht Aussagen: Die Zeilen sind rechts abgeschnitten, bei Hermes gerade der entscheidende Teil („Ich war da gerade irgendwo zu spät!“ … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-10 | wichtig | Wer nach R5 gleich in den Turm geht (der naheliegende Weg: die Tür ist gerade aufgegangen), bekommt von der Pfote einen Hinweis, dem er nicht folgen kann. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-P-05 | kosmetisch | (a) Rechtsklick (Ansehen) auf das Notizbuch bringt eine Ablehnungszeile aus dem Ersatzpool („Dafür bin ich nicht ausgeschlafen genug.“); erst der Linksklick öffnet es. … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-16 | kosmetisch | Die Pfote kennt das Inventar nicht: Bei P2 nennen Stufe 2 und 3 den Fundort („Im Schrank … hängt allerlei gebogener Draht“, „Nimm den Kleiderbügel aus dem Schrank …“), … | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-03 | kosmetisch | Hinweise kennen den Teilstand nicht (gleiches Muster wie GD-W1-11): R4a Stufe 1 „Lies das Brückenschild. Ganz.“ kommt, nachdem es gelesen ist; R6a Stufe 1 nennt Ei, … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-37 | kosmetisch | Die 17 Schritte von Welt 2 haben je drei Stufen (aus `game/daten/hinweise/welt-2.json` gelesen; im Spiel abgerufen: R3a Stufe 1, R4 Stufen 1 bis 3, R5 Stufe 2, R7 Stufen … | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W2-11 | kosmetisch | Bestätigt: Vor den Sandalen sagt die Pfote „Die Sandalen wollen weg, und Öl hält Riemen“, und Max eröffnet bei Nebet mit „Ich bräuchte etwas Öl“. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-18 | kosmetisch | Zwischen den Kammern hat die Pfote nichts: Nach R9b (Tür zu Kammer 2 offen) sagt sie „Mir fällt gerade nichts ein, was du tun müsstest. Genieß es.“ (`W3_HINT_PIX_0010`), … | [04-welt-3](../bericht/04-welt-3.md) |

## Umsetzung Teil 1 (Nacht 02./03.12., PR #52, nur Software)

- **Kalender (GD-P-08):** Jedes Ansehen öffnet die Nahansicht, nicht nur das erste (`hotspot_kalender.gd`).
- **Notizbuch Rechtsklick (R5-P-05a):** öffnet das Notizbuch statt einer Ersatzzeile.
- **Notizbuch Blättern (R5-P-05b, Teil):** „Zurück“ auf der ersten und „Weiter“ auf der letzten Seite sind
  gesperrt.
- **Aussagen abgeschnitten (R5-W2-48):** Einträge brechen auf der Seitenbreite um; die Schreibfläche rollt,
  statt über die Knöpfe zu wachsen (`oberflaeche/notizbuch.gd`). Beleg: `prio1/ap18_notizbuch_umbruch.png`.
- **Pfote nach R10 (R5-W1-01):** Ist ein Rätsel über einen seiner Wege („benoetigt_eins_von“) gelöst,
  gilt der andere Weg nicht mehr als offen (`Zustand.status`). Nach Weg B zeigt die Pfote auf den Turm statt
  auf R10a. Neue Prüfung in `tests/hinweise_welten.gd`.
- Damals offen (überholt, gültig ist der Status oben), weil Texte nötig sind: Ziele-Texte `UI_ZIEL_W2_*` (R5-W2-31), Hinweise je Teilstand und Inventar,
  Pfote zwischen den Kammern.

## Was zu tun ist

1. Hinweise an Inventar und Teilschritte knüpfen (`hinweise.gd`, `game/daten/hinweise/*.json` über den Generator).
2. Notizbuch Welt 2 mit Zielen und Regeln, ohne Textschlüssel, Zeilen nicht abgeschnitten.
3. Zwischen den Testkammern und nach R5 in Welt 3 einen Hinweis.
4. Prüfung: für jeden Kontrollpunkt Stufe 1 bis 3 abfragen (Fernsteuerung, [AP-24](AP-24-klick-durchspieltest-und-pruefregeln.md)).

## Umsetzung Teil 3 (03.12., Thread „Text- und Entscheidungspunkte durchgehen“)

Die Textreste aus der Nacht sind umgesetzt (Commits auf `claude/project-thread-rtrufp`): Tastennamen deutsch (R5-P-06), Zeigertext als ganzer Satz `UI_BENUTZEN_MIT` (GD-P-02), Reste in Opas Fundkiste und Vertragsrückgabe (R5-W2-36, R5-W1-26), Telefonbuch benutzen nimmt die Seite (R5-W3-23), Notizbuch-Ziele Welt 2 und 3 (R5-W2-31), Hinweise je Teilstand (R5-P-16, R5-W1-02, R5-W1-03, GD-W1-11, GD-W1-12, GD-W2-11, R5-W3-10, R5-W3-18), Leertexte im Notizbuch (R5-P-05b), Neustart mit Startoptionen (R5-P-07 b). Nicht nachgestellte Fehler (R5-W1-44, R5-W2-18) liegen beim Klick-Durchspieltest.

## Zulieferungen

**Von Sebastian**

- Texte der neuen Hinweise freigeben.

**Aus anderen Paketen**

- Nach [AP-20](AP-20-raetsel-fairness.md) (Rätsel), falls Rätsel sich ändern.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/skripte/hinweise.gd`, Hinweis-Daten (erzeugt), `docs/raetsel/`, Notizbuch

## Fertig, wenn

- An jedem Kontrollpunkt passt die Pfote zum Stand.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Hinweisdaten sind erzeugt.

## Belege und Quellen

- [Weltübergreifend M-09](../bericht/09-weltuebergreifend.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
