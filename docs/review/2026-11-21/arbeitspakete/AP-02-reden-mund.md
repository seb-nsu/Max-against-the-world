[← Übersicht](00-uebersicht.md)

# AP-02 Reden: Mund statt Posenwechsel, Mund nach der Aufnahme

| | |
| --- | --- |
| **Status** | PR offen (#52): Code-Teil fertig, Mund von Hand für 18 Figuren, Redegesten für 31 Figuren; 13 Münder und Feinschliff im Aseprite-Durchgang |
| **Thread / PR** | Thread „Prio-1-Animationen und Grafik umsetzen“, PR #52 (Zweig `claude/project-thread-3nulp8`) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 1 |
| **Aufwand** | mittel (1 bis 2 Tage) |
| **Kosten** | 0 € |
| **Funde** | 7 (0 kritisch, 4 wichtig, 3 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-02 aus `docs/review/2026-11-21/arbeitspakete/AP-02-reden-mund.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

In Welt 2 reden alle 21 Menschen über den Wechsel ganzer Posen statt über den Mund (dazu 13 Figuren in Welt 1); das liest sich als Umschalten, nicht als Sprechen. Die Mund-Schleife liegt noch als `talk_alt` im Bogen. Dazu zwei Fehler, die vor der Vertonung behoben sein müssen: Der Mund richtet sich nie nach der Länge der Aufnahme und steht bei „Untertitel aus“ still.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-11 | wichtig | In Welt 2 redet kein Mensch mit Mund am Stand. | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-12 | wichtig | Beim Reden wechselt das Fass. | [06-animationen](../bericht/06-animationen.md) |
| R5-EXT-01 | wichtig | Die Mundbewegung richtet sich nie nach der Aufnahme. `_mund_schliessen()` fragt die Länge über Popochius Sprach-Cues ab (`_get_vo_cue(emotion)`, … | [12-externe-quellen](../bericht/12-externe-quellen.md) |
| R5-EXT-02 | wichtig | Bei „Untertitel aus“ und vorhandener Aufnahme bewegt die Figur den Mund gar nicht: `spiel.gd` Z. 245–248 wartet nur die Aufnahme ab (`Klang.stimme_abwarten()`) und … | [12-externe-quellen](../bericht/12-externe-quellen.md) |
| R5-AN-13 | kosmetisch | Tiro: Die Redebilder zeigen ihn von vorn mit Tafel vor der Brust, der Stand von der Seite (ΔRGB 17,0; 107 % der Fläche ändern sich). Zeremonienmeister: beim Reden … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-17 | kosmetisch | Schwarze Katze: Der Stand ist ein einzelnes Bild in Schrittpose, der Gang ist grauer als der Stand (56 % der Farben kommen im Stand nicht vor). Sie ist nur im Lauf zu … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-60 | kosmetisch | Die drei Bilder von `schniefen` (Redebewegung der Zeilen `W1_SMAU_SMA_0380`, `0540`, `0610`) sind deutlich heller und weniger gesättigt als `idle` und `talk`. Bei jedem … | [06-animationen](../bericht/06-animationen.md) |

## Was zu tun ist

1. Welt 2 und Welt 1: `talk_alt` (Mund-Schleife) wieder als `talk` einsetzen, die Posen als `rede_geste` nur an ausgewählte Zeilen hängen (Muster aus Welt 3, W3-09). Liste der Figuren in `belege/an-a/reden.csv`.
2. Philosoph: Fass aus den Redebildern fest lassen, nur die Figur wechselt (R5-AN-12). Tiro und Zeremonienmeister: erledigen sich mit dem Mund-Umbau (R5-AN-13).
3. Schwarze Katze, Piepsi: Mund ergänzen oder bewusst ohne lassen und das notieren (R5-AN-17). Smaugi `schniefen` auf die Palette des Stands umrechnen (R5-AN-60). Gollo `ringschachtel` (ganzer Körper pumpt) nur Kopf und Arme bewegen (Kandidat Durchgang B).
4. R5-EXT-01: Länge der Mundbewegung über `Klang.stimme_zu()` statt über Popochius Sprach-Cues holen (`cq_figur.gd` Z. 16–19, 65–72, `klang.gd` Z. 317–336).
5. R5-EXT-02: Redebewegung auch bei „Untertitel aus“ starten (`spiel.gd` Z. 244–248, 313–317). Test mit `probe_stimmen` in `klang.gd`.
6. Stufe 1 aus Kapitel 3.4 (Mund nach Lautstärke-Kurve je Aufnahme, Feld `mund: {zu, halb, weit}` aus `tools/figur.py`) nur vorbereiten und mit Sebastian entscheiden; sie lohnt erst mit den Aufnahmen.

## Zulieferungen

**Von Sebastian**

- Stichprobe ansehen: drei Welt-2-Figuren vorher/nachher als GIF im Raum.
- Entscheidung, ob Stufe 1 (Mund nach Lautstärke) jetzt oder mit der Vertonung kommt.

**Aus anderen Paketen**

- [AP-01](AP-01-pixel-ein-kater.md) baut Pixels Mund; beide Pakete im selben Thread nacheinander, weil beide `cq_figur.gd` und die Figurendaten ändern.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/daten/figuren/*.json` (erzeugt), `tools/figur.py` bzw. Gesten-Werkzeuge (`tools/gesten_einbau.py`), `game/skripte/gesten_welt_1.gd`, `gesten_welt_2.gd`, `game/skripte/objekte/cq_figur.gd`, `game/skripte/spiel.gd`, `game/skripte/klang.gd`

## Fertig, wenn

- Kein Mensch in Welt 1 und 2 redet mehr über Ganzkörper-Posen; `reden.csv` neu gezählt.
- Test: Zeile mit Aufnahme, Untertitel an und aus, Mund läuft genau so lange wie die Aufnahme.
- `python3 tools/alles_pruefen.py` grün.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Rede-Gesten-Tabellen werden in `tools/` erzeugt; nicht von Hand in `game/daten/` ändern.
- Screenshot-Referenzen betroffener Räume unter Linux neu aufnehmen.

## Umsetzung (2. Dezember 2026)

- **Neuer Weg (Sebastian, 2.12.: Option „Mund von Hand, erst 3 Figuren“, „optimiere es dann im Aseprite-Paket“, „denk auch an die anderen Figuren“):**
  - `tools/mund_hand.py` setzt für Cicero, Tiro und Brian drei Mundstufen (zu, halb, offen) Pixel für Pixel. Alle Ruhebilder haben jetzt den Mund zu (Cicero stand mit offenem Mund da). `talk` sind 6 Bilder aus Ruhebild 0 und 1 (leichtes Atmen) mit wechselnder Mundstufe, 110 ms, unregelmäßige Folge. Das alte Posen-Reden bleibt als `reden_pose`, die gemalten Ruhebilder als `ruhe_gemalt` (Quelle für erneute Läufe).
  - `tools/reden_gesten.py` gibt jetzt 31 Figuren der Welten 1 und 2 eine Geste an grob jeder dritten Zeile (76 in Welt 1, 102 in Welt 2), abwechselnd aus einer Liste je Figur (`REDEGESTEN`, nur Gesten ohne Requisiten-Arbeit). `reden_pose` und Smaugis `schniefen` laufen statt talk, alle anderen mit dem Satz, danach redet die Figur weiter.
  - Sebastian (2.12.): „die Münder passen“. Danach 15 weitere Figuren nach demselben Muster: Hermes, Humbert, Nebet, Schreiber, Zeldina, Touristin, Straßenmusiker von Hand; Ägypter, Beamter 1 und 2, Goblin 1 und 2, Schmied, Tourist, Zeremonienmeister über den gemalten Mundstrich (`STRICHE`). Bei Hermes und Touristin stand der Mund im Ruhebild offen und ist jetzt zu. Diese Figuren bekommen `reden_pose` als erste Redegeste.
  - Ohne Mund bleiben vorerst (Mund im Bart oder im Ruhebild offen, braucht Zeichnen): Alwin, Archimedes, Fächerwedler, Fährmann, Hieron, Leonidas, Maklerin, Moderwort, Philosoph, Ramses, Rotkäppchen, Smaugi, Steinmetz, Waldemar. Sie reden weiter mit ihren Posen, plus Redegesten.
  - Beleg: `/mnt/project-files/prio1/ap02_muender_alle.gif` (18 Köpfe: Ruhe, Reden, Posen-Geste).
  - Beleg: `/mnt/project-files/prio1/ap02_mund_von_hand_agora.gif` (Agora, erst Ruhe, dann reden Cicero, Tiro, Brian nacheinander).
- **Zurückgenommen (Sebastian, 2.12.: „gefallen mir nicht besser, und der Mund passt auch nicht“):** Der Mund-Umbau unten ist wieder raus, Welt 1 und 2 reden wie vorher mit den Posen. Grund: Bei vielen Figuren (Cicero und andere) ist der Mund schon im Standbild offen, und `talk_alt` ist Bild für Bild neu gezeichnet. Der Kopf wackelt dadurch, und einen geschlossenen Mund gibt es nie. Neuer Weg: Münder gezielt zeichnen (von Hand oder als Gemini-Variante, nur die Mundstelle einsetzen). Entscheidung bei Sebastian. `tools/reden_mund.py` und `tools/reden_gesten.py` bleiben für später im Repo; der Redegesten-Block ist leer, solange keine Figur `reden_pose` hat.
- *(zurückgenommen)* R5-AN-11, R5-AN-12, R5-AN-13: `tools/reden_mund.py` baut `talk` für 32 Figuren aus dem Ruhebild plus Mund aus `talk_alt`; altes Reden als `reden_pose`. Bewegte Fläche beim Reden vorher 24 bis 107 %, nachher 0,1 bis 18 % (`belege/an-a/reden_nach_ap02.csv`, gemessen mit `an-a_messen.py`). Philosophs Fass bleibt stehen (0,5 %). Tiro und Zeremonienmeister reden von der Seite.
- *(zurückgenommen)* Redegesten: `tools/reden_gesten.py` wählt 51 Zeilen in Welt 1 und 67 in Welt 2 (`reden_pose`, `statt_talk`), läuft in `alles_pruefen.py` und der CI mit `--pruefen`.
- R5-EXT-01: `CQFigur._mund_schliessen` nimmt die Länge aus `Klang.stimme_zu()`. R5-EXT-02: bei „Untertitel aus“ bewegt die Figur den Mund, solange die Aufnahme läuft (`mund_ohne_text`). Beides in `game/tests/schalter.gd` geprüft.
- R5-AN-60: `tools/figuren/smaugi/schniefen_schatten.py` gibt den flachen Schniefen-Bildern die Schatten des Stands.
- R5-AN-17: Die schwarze Katze spricht im Skript nicht und bekommt bewusst keinen Mund. Piepsi hat keinen Mund; bei seinen Piep-Zeilen 0100 und 0240 läuft `piepen` als Redebewegung (0060 und 0170 hatten schon eine Geste).
- Offen (`offene-punkte.md`, „Reste aus AP-02“): Gollo `ringschachtel`, Smaugis kleiner Mund, Stufe 1.
- Ohne Mund-Umbau: Opa, Toadi, Stabmacher, Hofkater, Sobek (Gründe im Kopf von `tools/reden_mund.py`).

## Belege und Quellen

- [Animationen, Rangliste Rang 2 und 5](../bericht/06-animationen.md)
- [Externe Quellen, Kapitel 3 Lippensynchronisierung](../bericht/12-externe-quellen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
