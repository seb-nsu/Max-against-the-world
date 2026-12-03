[← Übersicht](00-uebersicht.md)

# AP-01 Pixel: ein Kater statt zwei (Reden, Ruhe, Gesten aus einer Zeichnung)

| | |
| --- | --- |
| **Status** | PR offen (#52), Abnahme Sebastian ausstehend |
| **Thread / PR** | Thread „Prio-1-Animationen und Grafik umsetzen“, PR #52 |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 1 |
| **Aufwand** | klein bis mittel (3 bis 5 h) |
| **Kosten** | 0 € (Umbau aus vorhandenen Bildern) |
| **Funde** | 3 (0 kritisch, 2 wichtig, 1 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-01 aus `docs/review/2026-11-21/arbeitspakete/AP-01-pixel-ein-kater.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Pixel ist die häufigste Figur im Spiel und wechselt bei jedem Satz die Zeichnung: Der Stand zeigt ihn schräg von hinten und stehend, das Reden seitlich und sitzend (91,6 % der Fläche ändern sich). In der Weck-Szene springt er siebenmal in 90 Sekunden. Rang 1 der Animations-Rangliste.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-01 | wichtig | Pixel ist beim Reden ein anderer Kater als im Sitzen. | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-52 | wichtig | Nach dem Aufwachen ist Pixels Ruhebild das Stehen auf vier Beinen mit erhobenem Schwanz, sein Redebild das Sitzen. Bei jedem Zeilenwechsel einer Kaskade und bei jeder … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-03 | kosmetisch | Der Stand ist ein Standbild: fünf der sechs Bilder sind pixelgleich, das sechste weicht in 2 Pixeln ab (6 × 450 ms). Leben kommt nur über die Warte-Gesten. | [06-animationen](../bericht/06-animationen.md) |

## Was zu tun ist

1. Eine Zeichnung festlegen: das Sitzbild im neuen Stil (Bild 0 von `talk`), weil alle neueren Gesten (`putzen`, `schwanz_zucken`, `fauchen`, `kabel`, `morse`, `tasse`) daraus kommen. Mit Sebastian kurz bestätigen (Vorher-nachher-Bild).
2. Daraus per Code bauen: Ruhe sitzend (Atmen, Ohrzucken, 4 bis 6 Bilder, kein Standbild mehr wie heute 5 von 6 Bildern gleich) und Reden (Mund-Schleife, 4 Bilder, nur Kopf). Werkzeug: `tools/figur.py` bzw. das Teile-Rig-Muster aus `tools/grafik_w3/` (Mund am Stand wie in Welt 3, W3-09).
3. Die Rede-Ruhe-Logik prüfen: Nach dem Aufwachen ist heute `stehen` die Ruhe und `talk` sitzend. Ruhe und Reden müssen in derselben Haltung sein; Stehen nur, wenn er geht oder es die Szene verlangt.
4. Gesten, die mit einem anderen ersten Bild beginnen, an die neue Ruhe anschließen (erstes und letztes Bild = Ruhebild).
5. Vergleichen mit dem Weg aus PR #48 für Welt 4 (`tools/grafik_w4/reden_ruhe.py`, „Reden und Ruhe aus demselben Bild“), nicht doppelt bauen: Was dort für Welt 4 entsteht, hier wiederverwenden oder umgekehrt.

## Zulieferungen

**Von Sebastian**

- Abnahme: GIF in Spieltempo der Weck-Szene vorher/nachher und Kontaktbogen der neuen Bilder vergrößert.

**Aus anderen Paketen**

- [AP-00](AP-00-werkzeuge-vom-pc.md) nicht zwingend (Umbau aus vorhandenen Bildern).

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/grafik/figuren/pixel*.png`, `game/daten/figuren/pixel*.json` (erzeugt, nur über das Werkzeug ändern), `tools/figur.py` oder ein neues Skript unter `tools/`, ggf. Rede-Ruhe-Zuordnung in `game/skripte/objekte/cq_figur.gd`

## Fertig, wenn

- In der Weck-Szene (Film `wecken`, Lauf `an-b-pa`) kein Umriss- oder Höhensprung zwischen Reden und Ruhe.
- Fläche Stand gegen erstes Redebild unter 15 % (Messverfahren aus `werkzeuge/` von Durchgang A).
- Alle Gesten im neuen Stil beginnen und enden auf dem Ruhebild.
- Sebastian hat das GIF abgenommen.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- `R5-AN-02` (Sitzen ↔ Stehen) gehört zu [AP-06](AP-06-vierbeiner-ueber-meshy.md); dieses Paket baut nur die eine Haltung für Ruhe, Reden und Gesten.
- Screenshot-Referenzen der Räume mit Pixel ändern sich; nur unter Linux neu aufnehmen.

## Belege und Quellen

- [Animationen, Rangliste Rang 1](../bericht/06-animationen.md)
- [Durchgang B, R5-AN-52](../bericht/06-animationen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
