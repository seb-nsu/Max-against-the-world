[← Übersicht](00-uebersicht.md)

# AP-02 Reden: Mund statt Posenwechsel, Mund nach der Aufnahme

| | |
| --- | --- |
| **Status** | offen |
| **Thread / PR** | – |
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

## Belege und Quellen

- [Animationen, Rangliste Rang 2 und 5](../bericht/06-animationen.md)
- [Externe Quellen, Kapitel 3 Lippensynchronisierung](../bericht/12-externe-quellen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
