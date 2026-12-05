[← Übersicht](00-uebersicht.md)

# AP-24 Klick-Durchspieltest und Prüfregeln für alle Welten

| | |
| --- | --- |
| **Status** | erledigt (5.12.): Klick-Durchspieltest steht und läuft nachts in GitHub Actions (PR #73); WF-03/04 deckt der Klickweg ab, WF-08 (Zeigerraster Welt 3) lief am 5.12. ohne Befund, WF-18 ist mit den strengen Längen in allen Abschnitten aufgelöst |
| **Thread / PR** | PR #52, PR #54, Teil 3 im Thread „Klick-Durchspieltest aufbauen“ (Zweig `claude/project-thread-b11r87`) |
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

## Umsetzung Teil 3 (04./05.12., Thread „Klick-Durchspieltest aufbauen“)

- **WF-02 erledigt:** `tools/klick_durchspiel.py` spielt Prolog bis Welt 3 ohne Testmodus mit echten Maus- und
  Tastenereignissen (Stufe 3), je Abschnitt in einem eigenen Godot-Prozess, der mit dem Laden des vorigen Endstands
  beginnt (Probe 1). Mit `--proben` wird an jedem Kontrollpunkt der vorige Stand in laufender Sitzung geladen, mit
  seinem Abbild verglichen und der Weg wiederholt (Probe 2). Engine: `game/tests/werkzeuge/fernsteuerung.gd`
  (Stapelbetrieb, `erwarte`, Steuerungshilfe, Blättern der Leiste), Wege und Anleitung in `game/tests/klickwege/`.
  Läuft ohne Bildschirm; Laufzeiten bei Tempo 4: Prolog gut 1, Welt 1 etwa 7, Welt 2 etwa 9, Welt 3 etwa 5 Minuten;
  die ganze Kette mit Ladeproben bestand am 05.12. in 44 Minuten (Cloud).
- **WF-19 erledigt:** feste Anfangsstände `game/tests/klickwege/anfang/*.json`, auf dem Klickweg erzeugt
  (`--anfang-sichern`).
- **W3-13 erledigt:** Welt 1 und Welt 2 laufen über den echten Klick- und Gesprächsweg.
- **Spielfehler, die der Klickweg fand (behoben):** Opa schwebte beim ersten Dachboden-Besuch an der Wand (Platz
  der Stimme aus dem Off, `spiel.gd`); ein Speichern mitten in `abgeben()` ließ Max in Welt 3 festsitzen; die
  Inventarleiste blätterte nie und schob Gegenstände unter die Hilfe-Pfote (`simple_click_bar_custom.gd`, sperrte
  Welt 2); der Hotspot „Mond“ der Stadtstraße fehlte (Bau nach AP-07 nicht gelaufen).
- **Ladefehler, die die Ladeprobe in laufender Sitzung fand (behoben):** Pixel stand nach dem Laden neben Max'
  alter Lage statt an seinem Platz (`cq_raum.gd`); ein Begleiter, der beim Laden lief, lief im geladenen Raum
  weiter (`spielstand.gd`, `Spielstand.laedt`); Hermes stand nach R7 im Stadion, bis Max den Raum verließ, und
  fehlte erst nach dem Laden (`welt_2.gd`, er joggt jetzt gleich hinaus); das Aussteigen aus der Kapsel in der
  Widerstandsbasis war keine Szene, ein Speichern dabei ließ Max nach dem Laden in der Kapsel stehen (`welt_3.gd`);
  auf dem Dachboden im Zwischenspiel stellte das Betreten durch Laden Max vor den Fernseher statt an seinen Platz.
- **Bekannt, kein Abbruch:** Welt-1-Begleiter, die beim Speichern noch nicht bei Max standen (Zeldina direkt nach
  R9), springen nach dem Laden an ihren Platz neben Max. Die Ladeprobe meldet das als Hinweis.
- **Übergebene Funde:** R5-W1-44 (Waldemar nach dem Laden) und R5-W2-18 / R5-W2-33 (d) (Gegenstand in der Hand)
  sind nicht mehr nachzustellen; die Nachstellungen bleiben als Tests (`funde/r5-w1-44.txt`, `funde/hand.txt`).
  W3-5 (Pixel in der Kühlung) geprüft, in Ordnung. W3-6: Die Sonne ist bei Kamera ganz rechts nur an 5 von 36
  Stellen anklickbar, sonst liegt Max' Porträt darüber (gehört zu AP-17). W3-4: Das Zeigerraster kommt jetzt über
  das Wohnzimmer hinaus, der volle Welt-3-Lauf ist in der Cloud aber zu langsam (Lauf auf dem PC).
- **Neue Funde (offen, Umweg im Klickweg):** Code-Sicht Büro 50: der Wortknopf „Kopie“ nimmt Klicks in seiner
  Mitte nicht an (`welt-3.txt`, Zeile 194). Der zweite gemeldete Fund (erster Klick auf den Ausgang der Basis
  nach R11 verschluckt) ging auf das Speichern beim Aussteigen aus der Kapsel zurück und ist mit ihm behoben.
- Offen: Lauf in der CI (keine Actions-Minuten; der Test läuft lokal oder auf dem PC), Gespräche in den Regeltests
  Welt 1/2 (WF-03, WF-04; der Klickweg deckt sie jetzt ab), WF-08, WF-18.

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
