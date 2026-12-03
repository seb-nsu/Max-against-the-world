[← Übersicht](00-uebersicht.md)

# AP-04 Figuren-Position abgleichen (Voraussetzung für alle Regie-Pakete)

| | |
| --- | --- |
| **Status** | PR offen |
| **Thread / PR** | Thread „Prio-1-Animationen und Grafik umsetzen“, PR #52 (Zweig `claude/project-thread-3nulp8`) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 1 (klein, vor AP-09 bis AP-12) |
| **Aufwand** | klein bis mittel (4 bis 6 h mit Test) |
| **Kosten** | 0 € |
| **Funde** | 9 (2 kritisch, 6 wichtig, 1 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-04 aus `docs/review/2026-11-21/arbeitspakete/AP-04-figurenposition-abgleichen.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Gehört inhaltlich zu den Fehlern, steht aber hier vorn, weil jede Regie-Arbeit Figuren laufen lässt und neu hinstellt. Popochius gepufferte Position wird bei `position =` und in `Spiel.figur_hier()` nicht abgeglichen; die Figur springt nach dem nächsten Animationsbild zurück. Das sperrt Welt 2 (Leonidas, Archimedes) und Weg A in Welt 1 (Rotkäppchen). Ohne diese Hilfsfunktion würde jede neue Szene der Regie-Pakete denselben Fehler wieder einbauen.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-W2-24 | **kritisch** | Nach Wettkampftag 1 ist Leonidas weg, und ohne ihn ist der Diskus-Fall (R7) nicht lösbar. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-28 | **kritisch** | Nach dem Heureka steht Archimedes für immer außerhalb der Werkstatt; der Entwurf für Ciceros Grabstein (R10a) ist nicht zu bekommen. | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W1-K1 | wichtig | Bestätigt mit echtem Stand ab Prolog-Ende. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-39 | wichtig | Hermes steht nach dem Finaltag bei (865, 305) statt an seinem Marker (420, 292). | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-40 | wichtig | Der Fährmann rückt bei jeder Abfahrt 50 px weiter nach links und bleibt dort. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W1-11 | wichtig | Beim zweiten Betreten des Zauberstab-Ladens stand Pixel bei (769, 267), der Raum ist 640 px breit: Der Kater ist nicht zu sehen und bleibt dort. Erst nach Wechsel zu … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-32 | wichtig | Im Sphinx-Raum steht Pixel außerhalb des Bildes. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-08 | wichtig | Nach dem Götter-Duell liegt Sobek im Sand unter dem Fährmann. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W1-41 | kosmetisch | Nach R7 ist Waldemar aus der Welt verschwunden. | [02-welt-1](../bericht/02-welt-1.md) |

## Was zu tun ist

1. Eine Hilfsfunktion, die Position und Puffer zusammen setzt und einen laufenden Gang vorher anhält (Herleitung im Kapitel Welt 2, Abschnitt „Ursache der Blocker“).
2. Alle Stellen aus der Liste in diesem Abschnitt umstellen (`welt_1.gd`, `welt_2.gd`, Raum-Skripte, `Spiel.figur_hier()`).
3. Beim Betreten eines Raums Figuren mit festem Platz immer auf ihren Platz setzen (Leonidas, Archimedes, Hermes, Fährmann, Pixel im Sphinx-Raum, Sobek).
4. Waldemar nach R7 auf die Brücke zurück statt aus der Welt nehmen (R5-W1-41, `room_zauberwald.gd` Z. 63).
5. Prüfung: nach jeder Szene im Anspieltest melden, wenn eine Figur außerhalb von 0 bis Raumbreite steht.

## Zulieferungen

**Von Sebastian**

- Keine.

**Aus anderen Paketen**

- Liefert an [AP-05](AP-05-standpunkte-und-hingehen.md) und [AP-09](AP-09-regie-prolog-und-zwischenspiele.md) bis [AP-12](AP-12-regie-welt-3.md) die Hilfsfunktion; diese Pakete benutzen nur noch sie statt `position =`.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/skripte/spiel.gd`, `welt_1.gd`, `welt_2.gd`, Raum-Skripte unter `game/game/rooms/`, Anspieltests

## Fertig, wenn

- Mit echten Klicks (Fernsteuerung aus `werkzeuge/`): Leonidas nach Tag 1 und Archimedes nach dem Heureka stehen im Raum, Rotkäppchen im Zauberwald; Kontrollpunkte aus `kontrollpunkte/welt-2/liste.md`.
- Neue Prüfung schlägt bei einer absichtlich falsch gestellten Figur an.
- `alles_pruefen.py` grün.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- `_rennen_der_anderen()` in `welt_2.gd` ist zugleich die Stelle von R5-AN-63 ([AP-11](AP-11-regie-welt-2.md)); hier nur die Position reparieren, das Timing macht [AP-11](AP-11-regie-welt-2.md).

## Umsetzung (2. Dezember 2026)

- **Hilfsfunktion:** `CQFigur.hinstellen(pos)` beendet ein laufendes `laufen_zu` (wer darauf wartet, läuft weiter), hält einen Popochiu-Weg an, setzt Position und Puffer. `Spiel.hinstellen(figur, pos)` nimmt jede Figur. `laufen_zu` im Testmodus nutzt sie auch, damit die Tests den Puffer wie das echte Spiel sehen.
- **`Spiel.figur_hier()`:** löscht den Puffer beim Herausnehmen und vor `add_character()`, stellt mit `hinstellen` hin und versetzt mit Platz auch eine Figur, die schon im Raum ist.
- **Umgestellt** (26 Stellen): `welt_1.gd`, `welt_2.gd` (Leonidas nach Tag 1, R5-W2-24; `_figur_laeuft`, Sobek), `welt_3.gd` (Katze, Abgleich nach dem Lauf), `spiel.gd`, `cq_raum.gd` (Spieler beim Betreten, Begleiter), Dorfplatz (Landung mit Abgleich nach dem Fall), Wohnzimmer, Turmkeller, Taverne, Dachbalken, Troll-Brücke, Dachboden.
- **Feste Plätze:** `CQRaum.layout_platz(sn)` liest den Platz aus dem Raumplan. `CQRaum.figuren_einrenken()` stellt nach jedem `_zustand_anwenden` jede Figur außerhalb des Raums an ihren Platz, Max oder Pixel neben die Spielfigur (repariert auch alte Spielstände). Der Fährmann steht an jedem Steg auf seinem Platz (R5-W2-40), Sobek nach dem Duell auf seinem Marker (R5-W2-08). R5-W2-28 (Archimedes), R5-W2-39 (Hermes), R5-W1-11 und R5-W2-32 (Pixel) und GD-W1-K1 (Rotkäppchen) entstehen aus dem Puffer in `figur_hier` und dem Raumwechsel und sind damit behoben.
- **Waldemar** (R5-W1-41): nach R7 wieder auf der Troll-Brücke an seinem Platz.
- **Prüfung:** `Spiel.figuren_ausserhalb()` meldet Figuren außerhalb von 0 bis Raumbreite; die Anspiel-Tests (Prolog, Welt 2 bis 4, Finale) prüfen das bei jedem Raum. `tests/schalter.gd` prüft den Ablauf von R5-W2-28 nachgestellt (Puffer draußen, heraus, mit Platz herein, nächstes Bild) und dass die Prüfung bei einer falsch gestellten Figur anschlägt.

- **Nachweis mit echten Klicks** (Fernsteuerung ohne Testmodus, Linux, 2.12.):
  - Von `w2b_05_vor_tag1` aus Wettkampftag 1 gespielt (Startlinie, Hebel mit Pixel, Abspringen): R12 gelöst, Leonidas danach und 5 s später bei (960, 300), Puffer gleich, Hermes an seinem Marker (420, 292). Vorher stand Leonidas hier bei x −80.
  - Alte Stände repariert: `w2b_07_nach_tag1_leonidas_weg` lädt mit Leonidas bei (960, 300), `w2b_10_werkstatt_archimedes_weg` mit Archimedes bei (300, 300).
  - Der Heureka-Weg selbst ließ sich mit echten Klicks nicht spielen: In `w2_26_vor_R5_21_teile` liegen Krone und Goldbarren außerhalb der Leiste (R5-W2-17, AP-16). Der Ablauf ist in `tests/schalter.gd` nachgestellt. Rotkäppchen im Zauberwald ist nicht nachgespielt.

## Belege und Quellen

- [Welt 2, Ursache der Blocker](../bericht/03-welt-2.md)
- [Weltübergreifend, Muster M-01](../bericht/09-weltuebergreifend.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
