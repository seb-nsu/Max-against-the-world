[← Übersicht](00-uebersicht.md)

# AP-09 Szenen-Regie Prolog und Zwischenspiele

| | |
| --- | --- |
| **Status** | Teil erledigt (Teil 1 und 2 in PR #52; Werbeblock und Pixel niest in PR #55); Rest: Hinknien und Fressen über AP-06/07 (PC) |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 3 |
| **Aufwand** | mittel (1 bis 2 Tage) |
| **Kosten** | 0 € (vorhandene Animationen und Lieferungen aus AP-06 bis AP-08) |
| **Funde** | 8 (0 kritisch, 6 wichtig, 2 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-09 aus `docs/review/2026-11-21/arbeitspakete/AP-09-regie-prolog-und-zwischenspiele.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Die Szenen im Prolog und in den Zwischenspielen sind lange Standbilder: „Opas Auftrag“ 137 s, die Ankunft im Zwischenspiel 1 über 5 Minuten, im Zwischenspiel 2 3:15 ohne Bewegung (M-04, M-05). Opa hat `walk`, `werkbank`, `panik`, `kopf_kratzen` und benutzt sie nicht.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-69 | wichtig | Die Belohnungsszene „Opa stellt den Sack neben den Eierkarton. Glitzer, Plopp“ hat zwei gemalte Effekte, die niemand sieht: Sie laufen bei (120, 152) auf der Werkbank am … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-78 | wichtig | Am Ende jeder Welt ruft `Spiel.zwischenspiel_beginnen()` `T.play_transition("tunnel", 1.5, T.PLAY_MODE.IN)` (`spiel.gd` Z. 1228). Im Spiel: harter Schnitt auf Schwarz, … | [06-animationen](../bericht/06-animationen.md) |
| R5-P-11 | wichtig | Opa geht vor P1 zwischen Werkbank und Raummitte umher. Beginnt eine Szene, hält ihn `C.Opa.stop_walking()` mitten im Weg an (gesehen bei (247,312)); in der Weck-Szene … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-27 | wichtig | Die Auftrag-Szene dauert 137,8 s (Tempo 1, Lesetempo) und ist ein Standbild: Opa und Max stehen die ganze Zeit am rechten Rand neben der Bodenluke und reden. Opa geht … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-30 | wichtig | weiterhin offen (P-03, 17.11.) | [01-prolog](../bericht/01-prolog.md) |
| R5-W2-34 | wichtig | Die Ankunftsszene ist 3 Minuten 15 Sekunden Standbild. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-AN-54 | kosmetisch | Die Greif-Geste läuft vor dem Text; der Gegenstand verschwindet erst nach dem Text (`INVENTAR +` kommt nach der letzten Zeile). Im Lesetempo liegt die Dose noch rund 8 s … | [06-animationen](../bericht/06-animationen.md) |
| R5-W1-37 | kosmetisch | Der Werbeblock, der Max und Pixel zurückholt, ist nicht zu sehen. Nach der Kreisblende steht man schon auf dem Dachboden, und ein Erzählsatz beschreibt ihn nachträglich … | [02-welt-1](../bericht/02-welt-1.md) |

## Was zu tun ist

1. „Opas Auftrag“: Opa geht zur Werkbank, zeigt, kratzt sich; vorhandene Animationen an die passenden Zeilen (Kandidaten Prolog). Szenen über 60 s ohne Eingabe brauchen mindestens einen Ortswechsel einer Figur.
2. Opa vor P1 nicht mitten im Weg anhalten (R5-P-11).
3. Greifen: Prop auf dem Bild der Geste ausblenden, in dem die Hand am Gegenstand ist (R5-AN-54).
4. Belohnungsszene Zwischenspiel 2 (Glitzer, Plopp) dort spielen, wo man sie sieht (R5-AN-69); Ankunft Zwischenspiel 2 (R5-W2-34) und Zwischenspiel 1 (R5-P-30) kürzen oder mit Bewegung füllen, mit Sebastian abstimmen.
5. Abreise durch den Zapp-O-Mat und der Werbeblock (R5-W1-37) mit dem Einsaug-Effekt aus [AP-08](AP-08-effekte-und-fehlende-bewegungen.md). Welt-Ende-Übergang in `Spiel.zwischenspiel_beginnen()` (`spiel.gd` Z. 1228): kein harter Schnitt auf Schwarz mit Aufblende auf die alte Szene (R5-AN-78).
6. Max hinknien zur Katze, Pixel fressen: Bilder aus [AP-06](AP-06-vierbeiner-ueber-meshy.md)/[AP-07](AP-07-menschen-gesten-meshy-rig.md) an die Zeilen hängen.

## Zulieferungen

**Von Sebastian**

- Entscheidung, welche Zeilen der langen Szenen gekürzt werden dürfen (Text gehört Sebastian).
- Abnahme: GIF der Szenen in Spieltempo.

**Aus anderen Paketen**

- [AP-04](AP-04-figurenposition-abgleichen.md) (Position), [AP-05](AP-05-standpunkte-und-hingehen.md) (Standpunkte im Prolog), [AP-01](AP-01-pixel-ein-kater.md) (Pixel), Bilder aus [AP-06](AP-06-vierbeiner-ueber-meshy.md) bis [AP-08](AP-08-effekte-und-fehlende-bewegungen.md) (was fehlt, als Platzhalter-Aufruf vorbereiten).

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/game/rooms/` (Wohnzimmer, Treppenhaus, Dachboden), Zwischenspiel-Skripte, `game/skripte/gesten_einsatz.gd`, Gesten-Tabellen über `tools/gesten_einbau.py`

## Fertig, wenn

- Keine Szene über 60 s ohne Bewegung einer Figur; Liste der Szenenlängen vorher/nachher.
- Prolog mit echten Klicks durchgespielt (Lösungsweg aus `belege/`), deutsch und englisch.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Texte nur ändern, wenn Sebastian zustimmt; Zeilen-IDs bleiben.
- Gesten-Tabellen sind erzeugt.

## Belege und Quellen

- [Prolog, Kandidaten und Funde](../bericht/01-prolog.md)
- [Weltübergreifend M-04, M-05](../bericht/09-weltuebergreifend.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`

## Umsetzung Teil 1 (2. Dezember 2026)

- **Greifen** (R5-AN-54): Das Prop verschwindet zur Hälfte der Greif-Geste, auch wenn die Zeile selbst `aufheben` oder `benutzen` mitbringt. Eine reine Redegeste (`talk_hand`) ersetzt das Greifen nicht mehr.
- **Opa vor P1** (R5-P-11): Beginnt eine Szene, während Opa umhergeht, läuft er bis zum nächsten festen Platz weiter, statt mitten im Weg anzuhalten.
- **Welt-Ende** (R5-AN-78): Die Kreisblende schließt sich (`PLAY_MODE.OUT`, vorher `IN` = öffnen), danach wechselt der Raum ohne zweite Blende. Kein Aufblitzen der alten Szene mehr. Gilt auch für das Prolog-Ende und das Finale.
- **Zwischenspiel 2 und 3** (R5-AN-69, Teil von R5-W2-34): Opa geht mit dem Mitbringsel zur Werkbank, es steht danach auf der Platte; Glitzer und Staubwolke doppelt so groß direkt daran, danach wirkt der Sack heller und kleiner. Max geht nach dem Herauspurzeln neben Opa (AP-05).
- **Noch offen:** Werbeblock als Bild (R5-W1-37), Pixel niest (Bild fehlt), Hinknien und Fressen (wartet auf AP-06/AP-07).

## Umsetzung Teil 2 (2. Dezember 2026): lange Szenen geteilt

Sebastian hat entschieden: teilen mit freiem Klick dazwischen, kein Satz fällt weg (Karten vom 2.12.).

- **Opas Auftrag** (R5-P-27, R5-P-30): Teil 1 beim Hochkommen (0010–0060, dann 0160 „Erst mal muss der Kater vom Kabel“). Teil 2 nach P1 (0070–0130): Opa geht zur Werkbank, werkelt kurz, dreht sich zu Max und zählt die vier Dinge auf. Teil 3, wenn Max Opa danach anspricht (0140–0155, Opa kratzt sich am Kopf). Code: `AUFTRAG`, `_auftrag_teil2()`, `figur_benutzt()` in `room_dachboden.gd`.
- **Zwischenspiele 1 bis 3** (R5-P-30, R5-W2-34): Ankunft bis Opa das Mitbringsel will (ZS1 0010–0074, ZS2 0010–0060, ZS3 0010–0050). Dann gibt Max es ihm selbst (Gegenstand auf Opa): Opa trägt es zur Werkbank, Glitzer, Plopp (ZS1 0080–0142, ZS2 0070–0130, ZS3 0060–0150). Der Rest mit der Einkaufsliste kommt, wenn Max Opa wieder anspricht oder am Drehknopf dreht (ZS1 0150–0240, ZS2 0140–0250, ZS3 0160–0230). Vor der Übergabe mahnt Opa mit seinem Satz aus Teil 1. Tabelle `ZS_TEILE`; ältere Spielstände (Ankunft am Stück) bleiben gültig.
