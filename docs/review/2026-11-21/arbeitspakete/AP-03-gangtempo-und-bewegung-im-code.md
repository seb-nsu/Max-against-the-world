[← Übersicht](00-uebersicht.md)

# AP-03 Gang-Tempo aus der Schrittweite, Ruhe nicht im Gleichtakt, Bewegungshelfer im Code

| | |
| --- | --- |
| **Status** | PR offen |
| **Thread / PR** | Thread „Prio-1-Animationen und Grafik umsetzen“, PR #52 (Zweig `claude/project-thread-3nulp8`) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 1 |
| **Aufwand** | mittel (1 Tag) |
| **Kosten** | 0 € |
| **Funde** | 3 (0 kritisch, 2 wichtig, 1 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-03 aus `docs/review/2026-11-21/arbeitspakete/AP-03-gangtempo-und-bewegung-im-code.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Füße rutschen, wo Tempo und Schrittfolge nicht zusammenpassen (sechs Verdachtsfälle, im Spiel bestätigt beim Fährmann), und alle Nebenfiguren atmen im selben Takt. Beides ist reine Zahlen- und Code-Arbeit. Dazu kommen zwei Hilfsfunktionen, die die Regie-Pakete brauchen.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-09 | wichtig | Die Schrittfolge passt rechnerisch nicht zum Lauftempo im Code. | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-62 | wichtig | Vor der Abfahrt geht der Fährmann 50 px nach links (`welt_2.gd`, `fahren()`). Steht Max dort, wo man die Fähre anklickt, endet der Fährmann deckungsgleich in Max; das … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-57 | kosmetisch | Alle Nebenfiguren mit der Standard-Stand-Schleife beginnen sie beim Betreten des Raums gleichzeitig und bleiben im Gleichtakt: Minka und Berta wechseln ihre Bilder in … | [06-animationen](../bericht/06-animationen.md) |

## Was zu tun ist

1. Aus der Quellen-Notiz Kapitel 5 (ozz-animation wird **nicht** eingeführt): Das Rig-Werkzeug schreibt je Gang die Strecke pro Zyklus in die Figuren-JSON; `laufen_zu` leitet das Tempo daraus ab, oder `pruefen.py` meldet, wenn eingestelltes Tempo und Schrittweite um mehr als 15 % auseinanderliegen. Für vorhandene Gänge die Schrittweite aus dem Sheet messen (Verfahren `belege/an-a/gang/`, Standfuß am 20-px-Raster).
2. Danach die sechs Fälle abstimmen: Humbert, Waldemar, Rotkäppchen, XXL-Ziege, Fährmann zu schnelle Beine, Minka zu langsam; Fährmann `walk` Bilddauer 95 → etwa 160 ms; Max `hexenschuss_gehen` Tempo auf etwa 55 px/s oder Schritt weiter.
3. Ruhe-Schleifen: beim Start jeder Figur ein zufälliger Versatz (0 bis 1,28 s) oder Dauer je Figur gestreut (300 bis 360 ms) (R5-AN-57). Für Welt 4 ist dasselbe in PR #48 (`reden_ruhe.py`) gelöst; Ansatz übernehmen.
4. Hilfsfunktionen in `cq_figur.gd` für die Regie-Pakete: Flugkurve (Sprung, Wurf, Katapult) und Strecken/Stauchen per Tween (Einsaugen in den Zapp-O-Mat). Empfehlung Kapitel 1.7.
5. Quaternius Universal Animation Library (CC0, 45 freie Clips) eine Stunde sichten und in `docs/quellen.md` eintragen: als zweite freie Winkelquelle für Menschen neben Meshy. Nur sichten, nichts einbauen.
6. `docs/quellen.md`: Zeile „ozz-animation, geprüft 2.12., nicht passend (3D-Laufzeit, C++); Idee Root Motion → Schrittweite übernommen“.

## Zulieferungen

**Von Sebastian**

- Keine, außer Abnahme der GIFs der sechs Gänge in Spieltempo.

**Aus anderen Paketen**

- [AP-00](AP-00-werkzeuge-vom-pc.md) liefert das Rig-Werkzeug, in das die Schrittweite geschrieben wird. Ohne [AP-00](AP-00-werkzeuge-vom-pc.md) die Schrittweite vorerst aus dem Sheet messen.
- Liefert an [AP-09](AP-09-regie-prolog-und-zwischenspiele.md) bis [AP-12](AP-12-regie-welt-3.md) die Hilfsfunktionen Flugkurve und Strecken.

**Von außen (Werkzeuge, Quellen, Kosten)**

- Quaternius-Seite (itch.io/OpenGameArt), kostenlos.

## Dateien, die dieses Paket ändert

`game/skripte/objekte/cq_figur.gd`, `tools/figur.py` (Schrittweite), `tools/pruefen.py`, `game/daten/figuren/*.json` (erzeugt), `docs/quellen.md`

## Fertig, wenn

- `pruefen.py` meldet jeden Gang, dessen Tempo mehr als 15 % von der Schrittweite abweicht; heute keiner mehr.
- Gang-GIFs auf laufendem Raster für die sechs Figuren: Standfuß bleibt am Strich.
- In der Taverne wechseln Minka und Berta nicht mehr gleichzeitig.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Fährmann: Dass er in Max hineinläuft (R5-AN-62) und bei jeder Abfahrt weiterwandert (R5-W2-40), behebt [AP-04](AP-04-figurenposition-abgleichen.md); hier nur das Rutschen.
- Mit dem Welt-4-Thread abstimmen: Regel 4 „Lauftempo aus der Schrittweite“ dort ist dieselbe Regel.

## Umsetzung (2. Dezember 2026)

- **Schrittweite:** `tools/schritt.py` misst 37 Gänge und schreibt `schritt_px` in `game/daten/figuren/*.json`. Es läuft in `alles_pruefen.py` und in der CI (`--pruefen`) und meldet jedes `walk_speed`, das mehr als 15 % vom Schritt abweicht. Diese Hinweise sind Information: Die Beine gleichen es im Spiel aus.
- **Im Code:** `CQFigur._bein_faktor` lässt die Beine bei `laufen_zu` und beim Gehen über Popochiu im Takt des Wegs laufen (0,6- bis 1,6-fach). `gang_tempo_natuerlich(gang)` liefert das passende Tempo für Regie-Code.
- **Die sechs Fälle (R5-AN-09):** Fährmann 45 → 70 px/s, Beine auf 0,6, das sind etwa 160 ms je Bild wie vorgeschlagen. Humbert 60 → 100 px/s. Max mit Hexenschuss 90 → 75 px/s, Beine 1,27-fach. Waldemar (Brücke, Größe 0,4) und Rotkäppchen passen laut Messung schon. Die XXL-Ziege `gehen` lässt sich nicht messen und bleibt, wie sie ist. **Minka bleibt offen:** Ihr gemalter Gang läuft auf der Stelle und braucht einen neuen Gang (AP-06).
- **R5-AN-57:** Die Ruhe beginnt an einer Stelle, die aus dem Namen der Figur folgt (`_ruhe_versetzen`).
- **Helfer für die Regie-Pakete:** `CQFigur.flugbahn(knoten, ziel, hoehe, dauer, drehung)` (statisch, auch für Requisiten), `fliegen_zu()`, `strecken()` (Squash and Stretch) und `einsaugen()` (Zapp-O-Mat, Portal).
- **Quellen:** Quaternius und ozz-animation in `docs/quellen.md`.
- **Tests:** in `game/tests/schalter.gd` (Schritt von Max, Beinfaktor, Startpunkt der Ruhe, Scheitel der Flugbahn).
- **R5-AN-62** (Fährmann läuft in Max): gehört zu AP-04.

## Belege und Quellen

- [Externe Quellen 5.3 und 1.7](../bericht/12-externe-quellen.md)
- [Animationen, Rangliste Rang 6](../bericht/06-animationen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
