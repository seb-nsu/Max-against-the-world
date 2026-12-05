[← Übersicht](00-uebersicht.md)

# AP-17 Klickflächen und Laufbereiche

| | |
| --- | --- |
| **Status** | erledigt (Telefonbuchseite am 03.12.) |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 2 (alle weiteren Punkte) |
| **Welle** | 4 |
| **Aufwand** | mittel |
| **Kosten** | 0 € |
| **Funde** | 9 (0 kritisch, 6 wichtig, 3 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-17 aus `docs/review/2026-11-21/arbeitspakete/AP-17-klickflaechen-und-laufbereiche.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Klickflächen, die zu klein sind, unter der Leiste liegen oder von anderen überdeckt werden, und Laufbereiche, in denen Max im Brunnen steht.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| GD-P-05 | wichtig | Vom Vorgänger gemeldet, bestätigt: Ein Klick auf die Treppe (das größte Objekt im Bild) führt nicht nach oben. Max geht zum Treppenfuß (268,277), sagt „Ich geh ja schon. … | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-08 | wichtig | Die XXL-Ziege ist nur auf einem 29 px breiten Streifen anklickbar (`objekte`: x 433–462), das Bild ist rund 160 px breit. `maus 385 210` und `maus 500 240` mitten auf … | [02-welt-1](../bericht/02-welt-1.md) |
| W1-13 | wichtig | Weiterhin offen (W1-13 vom 17.11.). | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W2-04 | wichtig | Bestätigt: Die Sanduhr am Fährsteg ist nicht anklickbar, der Fährmann liegt ganz darüber. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-01 | wichtig | Der Hotspot „Gehweg“ liegt als 600 px breiter Streifen (Raum-x 300–900, y 330–354) auf dem unteren Teil der Lauffläche. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-23 | wichtig | Die Telefonbuchseite ist ein 18 × 12 px großes Prop mitten im Hotspot „Telefonbuch in der Zelle“, und das Buch selbst gibt beim Benutzen eine Ersatzzeile. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W1-38 | kosmetisch | Der Hotspot „Dachbalken“ (x 0–640, y 0–40) liegt fast ganz unter der Zone, in der die Inventarleiste aufklappt: Von 36 Probestellen trifft die Fernsteuerung ihn an 10, … | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W3-03 | kosmetisch | Bestätigt: Der weinende Mann gewinnt an 19 von 36 Probestellen, an 17 Herr Vier. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-08 | kosmetisch | Nach R9c liegt der harmlose Laser weiter über dem Ausgang zu Kammer 3: Der Ausgang gewinnt an 14 von 36 Probestellen, an 22 der Laser. Wer auf die Tür klickt, bekommt … | [04-welt-3](../bericht/04-welt-3.md) |

## Was zu tun ist

1. Treppe führt nach oben (GD-P-05), XXL-Ziege ganz anklickbar (R5-W1-08), Dachbalken nicht unter der Leiste (R5-W1-38), Brunnen aus dem Laufbereich (W1-13), Sanduhr frei vom Fährmann (GD-W2-04), weinender Mann gegen Herrn Vier (GD-W3-03), Gehweg-Streifen (R5-W3-01), Laser über dem Ausgang (R5-W3-08), Telefonbuchseite (R5-W3-23).
2. Klickflächen-Prüfung aus `pruefen.py` auf alle Welten ausweiten, zusammen mit [AP-24](AP-24-klick-durchspieltest-und-pruefregeln.md) (WF-11).

## Umsetzung Teil 1 (Nacht 02./03.12., PR #52)

- **XXL-Ziege (R5-W1-08):** Klickfläche folgt dem Umriss des Sprites (aus dem Alpha von idle[0], alle 24 px),
  statt 59 px Platzhalterbreite (`character_xxl_ziege.tscn`).
- **Dachbalken (R5-W1-38):** Fläche auf den Balken unter der Leistenzone (x 90–420, y 28–52).
- **Brunnen im Luftschloss (W1-13):** Laufbereich vor dem Becken bis y 272, Max steht nicht mehr im Becken.
- **Sanduhr am Fährsteg (GD-W2-04):** Fährmann steht rechts neben Sanduhr (x 290 statt 235).
- **Weinender Mann (GD-W3-03):** Herr Vier steht am Topf (x 208 statt 246), nicht mehr hinter ihm.
- **Gehweg (R5-W3-01):** `boden: true`, Linksklick läuft hin, Rechtsklick sieht an.
- **Laser nach R9c (R5-W3-08):** `welt_3.gd` `_laser_flaeche`: danach nur noch der linke Pfosten.
- Belege: `prio1/ap17_*.png`.

## Umsetzung Teil 2 (Nacht 02./03.12., PR #52)

- **Treppe im Prolog (GD-P-05):** Linksklick auf die Treppe gibt an den Ausgang „Dachboden“ weiter
  (`hotspot_treppe.gd`): Max steigt hinauf, Sperren und Raumwechsel macht der Ausgang. Der Rechtsklick sagt
  weiter die Ansehen-Zeile. Die beiden Benutzen-Zeilen `P0_TREP_MAX_0060`/`0065` werden damit nicht mehr
  gesagt; sie bleiben im Text (keine Textänderung in der Nacht), Entfernen gehört in die Textrunde AP-21.
- **Prüfung aller Welten:** mit AP-24 Teil 1 (WF-11), für Prolog bis Welt 2 und Welt 4 als Hinweis.

Damals offen (überholt, gültig ist der Status oben): Telefonbuchseite (R5-W3-23, braucht Zeilen); die 24 Flächen, die `pruefen.py --hinweise` unter der
Leiste oben meldet, einzeln ansehen.

## Umsetzung Teil 3 (03.12., Thread „Text- und Entscheidungspunkte durchgehen“)

Die Textreste aus der Nacht sind umgesetzt (Commits auf `claude/project-thread-rtrufp`): Tastennamen deutsch (R5-P-06), Zeigertext als ganzer Satz `UI_BENUTZEN_MIT` (GD-P-02), Reste in Opas Fundkiste und Vertragsrückgabe (R5-W2-36, R5-W1-26), Telefonbuch benutzen nimmt die Seite (R5-W3-23), Notizbuch-Ziele Welt 2 und 3 (R5-W2-31), Hinweise je Teilstand (R5-P-16, R5-W1-02, R5-W1-03, GD-W1-11, GD-W1-12, GD-W2-11, R5-W3-10, R5-W3-18), Leertexte im Notizbuch (R5-P-05b), Neustart mit Startoptionen (R5-P-07 b). Nicht nachgestellte Fehler (R5-W1-44, R5-W2-18) liegen beim Klick-Durchspieltest.

## Zulieferungen

**Von Sebastian**

- keine

**Aus anderen Paketen**

- Mit [AP-05](AP-05-standpunkte-und-hingehen.md) abstimmen (beide ändern `tools/layout/*.yaml`).
- Prüfung mit [AP-24](AP-24-klick-durchspieltest-und-pruefregeln.md).

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`tools/layout/*.yaml`, `objekte/cq_hotspot.gd`, `tools/pruefen.py`

## Fertig, wenn

- Zeigerraster (`werkzeuge/godot/_r5_wf_zeiger.gd`) für die betroffenen Räume ohne Befund.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- keine

## Belege und Quellen

- [Kapitel der Welten, Klickflächen](../bericht/02-welt-1.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
