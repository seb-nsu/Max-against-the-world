[← Übersicht](00-uebersicht.md)

# AP-10 Szenen-Regie Welt 1

| | |
| --- | --- |
| **Status** | Teil erledigt (Teil 1 bis 3, Toadi im Luftschloss; Zeldinas Stab fliegt zu ihr in PR #55); Rest am PC: Gänge für Auftritte (R5-AN-10), Minka (AP-06) |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 3 |
| **Aufwand** | mittel bis groß (2 bis 3 Tage) |
| **Kosten** | 0 € (vorhandene Animationen; neue Bilder aus AP-06 bis AP-08) |
| **Funde** | 16 (0 kritisch, 12 wichtig, 4 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-10 aus `docs/review/2026-11-21/arbeitspakete/AP-10-regie-welt-1.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

In Welt 1 stehen die Schlüsselszenen nur im Text: die Gesangsnummer findet außerhalb des Bildes statt, die Besen laufen nie in die Kammer, das Finale ist ein Standbild, die Ziegen stehen schlagartig auf der Brücke, die Ranke steht sofort. Vieles davon braucht kein neues Bild: Die Gänge `gehen` der Ziegen und zehn Gänge der Welt-1-Figuren sind fertig und werden nie gerufen.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-56 | wichtig | (a) Der Ringwurf, die Pointe von R1c, spielt hinter Max: Max' Gehe-Punkt (247, 264) liegt 35 px vor Gollo (282, 264) und genau zwischen Kamera und Topf. Ein Ring als … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-58 | wichtig | Das Rätsel „in der richtigen Reihenfolge über die Brücke“ zeigt kein Gehen. Pixel bleibt bei (222, 296) sitzen; die Schmiede-Ziege erscheint zwischen zwei Filmbildern … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-59 | wichtig | Die Ranke wächst nicht: Sie ist 0,3 s nach Max' „oder –“ vollständig da (Filmbild 135), wackelt 1,5 s und steht. Der Erzählersatz, der das Wachsen beschreibt, erscheint … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-73 | wichtig | Nach der Geste `keller` (Humbert sinkt hinter der Theke weg, letztes Bild leer) schaltet die Figur zurück auf die Ruhepose und wird erst dann ausgeblendet … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-74 | wichtig | (a) Minka läuft hinter Pixel hervor, der auf ihrem Platz sitzt (R5-AN-55). (b) Der zweite Wegabschnitt zur Tür (`_minka_geht_hinaus`, Z. 135) führt hinter dem … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-75 | wichtig | Ergänzt R5-W1-40 um den Ablauf. (a) Die Ziege läuft herein (Gang vorhanden, 2,4 s), aber 48 px hinter und eine Ebene vor Rotkäppchen: die 150 px breite Ziege deckt sie … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-76 | wichtig | (a) Die Geste enthält eine gemalte Ziege, die Schmiede-Ziege im Raum wird nicht ausgeblendet: Während der Geste stehen zwei Ziegen 12 px versetzt übereinander, mit zwei … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-77 | wichtig | Ergänzt R5-W1-27. (a) Pixel legt die Haarspur nicht an der Kreuzung: `_pixel_benutzt()` der Kreuzungen ruft `kreuzung_pixel` ohne Hingehen (`hotspot_kreuzung_1.gd` Z. 13 … | [06-animationen](../bericht/06-animationen.md) |
| R5-W1-17 | wichtig | R7, die Gesangsnummer, findet außerhalb des Bildes statt (in Tempo 1 gefilmt). | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-27 | wichtig | R11b: Die Besen laufen nie in die Kammer (in Tempo 1 gefilmt). | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-36 | wichtig | Finale in Tempo 1 gefilmt: Die Schlussszene ist ein Standbild. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-40 | wichtig | Lieferszene (R3) in Tempo 1 gefilmt: | [02-welt-1](../bericht/02-welt-1.md) |
| R5-AN-79 | kosmetisch | `_waldemar_geht()` (`dialog_waldemar.gd`) schickt ihn nach `Vector2(700, w.position.y)`: gleiche Höhe wie auf der Brücke. Rechts der Brücke liegt der Weg tiefer (Ausgang … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-10 | kosmetisch | 17 Gänge sind gebaut, aber die Figur läuft im Code nie: Alwin, Goblin 1, Goblin 2, Gollo, Grimmzahn, Maklerin, Moderwort, Schmied, Stabmacher, Zeldina (je 8 Bilder, rund … | [06-animationen](../bericht/06-animationen.md) |
| R5-W1-05 | kosmetisch | Figuren sprechen von außerhalb des Bildes oder ohne im Raum zu sein. Bergwerk: Grimmzahns „STREIK!“ beim Betreten (er steht bei x 960, Kamera 0). Luftschloss: … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-22 | kosmetisch | Nach der richtigen Flasche stehen Leuchttrank und Zeugnis schon im Inventar, bevor Alwin sagt, dass er das Zeugnis holt (`INVENTAR + zeugnis` vor `W1_HOGG_ALW_0820`). … | [02-welt-1](../bericht/02-welt-1.md) |

## Was zu tun ist

1. Drei Ziegen über die Brücke mit vorhandenem `gehen`, je 3 s, Pixel im Fell als Dritter (R5-AN-58).
2. Bohnenranke von unten aufdecken (Maske über 0,8 bis 1,5 s), Erzählzeile gleichzeitig, Max nicht im Rankenfuß (R5-AN-59).
3. Ringwurf: Max links neben den Topf, Ring als Prop im Bogen; Humberts Rückkehr über `keller` rückwärts (R5-AN-56).
4. Gesangsnummer im Bild (R5-W1-17), Besen in die Kammer (R5-W1-27), Finale (R5-W1-36), Lieferszene mit Karren und Ziege im Gang (R5-W1-40), Figuren nicht von außerhalb des Bildes sprechen lassen (R5-W1-05), Inventar erst nach Alwins Satz (R5-W1-22).
5. Aus dem zweiten Teil von Durchgang B: Humbert nach `keller` ausblenden, bevor er auf die Ruhepose zurückschaltet (R5-AN-73); Minka nicht hinter Pixel und dem Fell-Vorleger hervor (R5-AN-74); Lieferszene mit Ziege neben statt vor Rotkäppchen und Erzählzeile mit der Bewegung (R5-AN-75, ergänzt R5-W1-40); beim Melken die Raum-Ziege ausblenden wie bei `minka_umgarnen` (R5-AN-76); Pixel geht zur Kreuzung und lässt ein Haarbüschel liegen (R5-AN-77, ergänzt R5-W1-27); Waldemar geht auf dem Weg statt in der Luft (R5-AN-79).
6. Die zehn fertigen Gänge für Auftritte und Abgänge nutzen (R5-AN-10).
7. Waldemar `musical` und `fussbad` aus [AP-07](AP-07-menschen-gesten-meshy-rig.md), Besen und Huhn aus [AP-08](AP-08-effekte-und-fehlende-bewegungen.md) einhängen, sobald da.

## Zulieferungen

**Von Sebastian**

- Abnahme: GIF der Szenen in Spieltempo.

**Aus anderen Paketen**

- [AP-04](AP-04-figurenposition-abgleichen.md) (Position; sonst stehen Figuren nach dem Gang wieder falsch), [AP-05](AP-05-standpunkte-und-hingehen.md) (Standpunkte Welt 1), [AP-03](AP-03-gangtempo-und-bewegung-im-code.md) (Tempo der Welt-1-Gänge), Bilder aus [AP-07](AP-07-menschen-gesten-meshy-rig.md) und [AP-08](AP-08-effekte-und-fehlende-bewegungen.md).

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/skripte/welt_1.gd`, Raum-Skripte Welt 1, `gesten_welt_1.gd`, `tools/layout/welt-1.yaml` (nur Szenenpunkte)

## Fertig, wenn

- Welt 1 mit echten Klicks über beide Wege von Rätsel 10 durchgespielt, Kontrollpunkte `kontrollpunkte/welt-1/`.
- GIFs der fünf Schlüsselszenen abgenommen.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- `welt_1.gd` ändern auch [AP-04](AP-04-figurenposition-abgleichen.md) und [AP-19](AP-19-zeilen-passend-zum-zustand.md); Reihenfolge [AP-04](AP-04-figurenposition-abgleichen.md) → [AP-10](AP-10-regie-welt-1.md), [AP-19](AP-19-zeilen-passend-zum-zustand.md) danach oder nach Funktionen getrennt.

## Belege und Quellen

- [Welt 1, Animationen und Kandidaten](../bericht/02-welt-1.md)
- [Animationen, Durchgang B](../bericht/06-animationen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`

## Umsetzung Teil 1 (2. Dezember 2026)

- **Humbert** (R5-AN-73, R5-AN-56b): verschwindet mit dem letzten Bild von `keller` (`CQFigur.geste_und_weg`), ohne Geisterbild; nach R1c kommt er mit `keller` rückwärts wieder hoch.
- **Ringwurf** (R5-AN-56a): Max stellt sich rechts neben Gollo, der Ring fliegt frei in den Topf.
- **Bohnenranke** (R5-AN-59): Max tritt vom Rankenfuß zurück, die Ranke wächst während des Erzählsatzes. Sie war sofort da, weil das Lösen von R8 den Raumzustand neu anwendet und die versteckte Ranke wieder einschaltete; jetzt über die Deckkraft versteckt.
- **Waldemar** (R5-AN-79): geht über drei Wegpunkte den Weg hinunter zum Waldweg statt durch die Luft.
- **Zeugnis** (R5-W1-22): erst nach Alwins Satz im Inventar.
- **Kreuzungen** (R5-AN-77a): Pixel geht zur Kreuzung, bevor er sich schüttelt.
- **Ziegen über die Brücke** (R5-AN-58): jede geht mit ihrem Gang auf die Brücke, die Plätze liegen nebeneinander, die XXL-Ziege bleibt am linken Brückenkopf.
- **Damals noch offen (überholt, gültig ist der Status oben):** siehe Teil 2.

## Umsetzung Teil 2 (2./3. Dezember 2026)

- **Melken** (R5-AN-76): Die Schmiede-Ziege ist während der Geste unsichtbar, weil die Geste sie selbst zeigt. Max melkt als Schleife über 0440 bis nach dem „MÄÄÄH“ (vorher eine Sekunde). Der Eintrag „vor“ in `gesten_einsatz.gd` entfällt.
- **Lieferszene** (R5-W1-40, R5-AN-75): Rotkäppchen und die XXL-Ziege laufen mit der Erzählzeile 0920 herein, nicht danach. Die Ziege bleibt 125 px rechts und eine Ebene hinter Rotkäppchen stehen. Max geht ihnen entgegen, die Kamera folgt. Rotkäppchen geht vor der Ziege ab. Die Ziege geht danach zu ihrem Platz, statt zu springen.
- **Besen** (R5-W1-27, R5-AN-77c): Nach jedem Haarbüschel folgt der Besen der Route sichtbar der Spur zur Kammertür und verschwindet darin. Wer schon drin ist, bleibt beim Wiederkommen weg. Nach „Tür zu“ gehen die Begleiter zu Max, statt zu springen (`Welt1.begleiter_hinlaufen`).
- **Thronsaal-Finale** (R5-W1-36 a, b): Max stellt sich links vor Moderwort (x 290). Toadi stürmt vor 0540 durch den Eingang herein und keucht.
- **Gesangsnummer** (R5-W1-17): Max geht vom Eingang zu den Niesrosen, die Kamera folgt. Waldemar steht neben dem Kürbisturm, Toadi steht als Zuschauer neben Rotkäppchen.
- **Sprecher außerhalb des Bildes** (R5-W1-05): `Spiel.sagen` schwenkt die Kamera zum Sprecher, wenn er mehr als 290 px von der Bildmitte entfernt steht. Spricht Max oder geht er los, schwenkt sie zurück, spätestens am Ende der Szene. Das betrifft etwa Grimmzahns „STREIK!“, die Maklerin und Zeldinas „Ich.“.
- **Damals noch offen (überholt, gültig ist der Status oben):** Zeldinas Zauberstab als Prop (Bild fehlt, R5-W1-36 c), Gänge für Auftritte (R5-AN-10), Minka hinter dem Vorleger (R5-AN-74b), Routen-Hotspots für Bodenklicks durchlässig machen (R5-W1-27, gehört zu AP-17).

## Umsetzung Teil 3 (3. Dezember 2026, Tag)

- **Toadi im Luftschloss nach R9:** Vor `W1_LUFT_TOA_0600` („stürmt keuchend von der Ranke“) rennt Toadi vom
  Rankenende links ins Bild, keucht und bleibt links neben Max stehen; nach dem Gespräch läuft er zurück zur
  Ranke und blendet aus (`dialog_maklerin.gd`, `_toadi_kommt`, `_toadi_geht`). Beleg:
  `prio1/ap10_toadi_luftschloss.gif`.
- Weiter offen (PC): Zeldinas Zauberstab als Prop, Gänge für Auftritte (R5-AN-10), siehe `pc-arbeitsliste.md`.
