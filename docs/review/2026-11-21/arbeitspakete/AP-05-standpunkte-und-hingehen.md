[← Übersicht](00-uebersicht.md)

# AP-05 Standpunkte, Blickrichtung und Hingehen beim Reden und Übergeben

| | |
| --- | --- |
| **Status** | Erledigt (PR #52; Teil 4 vom 3.12. und Teil 5 vom 4.12. in PR #55: XXL-Ziege an festen Randplätzen, Kern, Verhör und Anklage mit Hingehen, Gesprächsplätze als Layout-Feld `gespraech`) |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 2 |
| **Aufwand** | mittel (1 bis 2 Tage) |
| **Kosten** | 0 € |
| **Funde** | 22 (0 kritisch, 12 wichtig, 10 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-05 aus `docs/review/2026-11-21/arbeitspakete/AP-05-standpunkte-und-hingehen.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Figuren stehen beim Reden ineinander oder mit dem Rücken zueinander (M-06), Übergaben laufen aus 200 px Entfernung (M-07). Die Animationen selbst sind oft gut, sie spielen nur am falschen Ort. Eine allgemeine Regel im Code plus je Figur ein Gehe-Punkt mit Abstand und Blickrichtung löst die meisten Stellen auf einmal.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-51 | wichtig | Max kommt von der Bodenluke und bleibt die ganze Szene (130 s, Tempo 1) nach rechts gewandt stehen, mit dem Rücken zu Opa. Opa steht 67 px links hinter ihm und redet in … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-53 | wichtig | Toadi bleibt nach drei Schritten am rechten Bildrand stehen (Raum-x 720, Bild-x 610 bei Kamera 110) und führt von dort die ganze Ankunftsszene (rund 100 s). „Hilfe! Ein … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-55 | wichtig | Nach dem Umgarnen sitzt Pixel bei (185, 292) deckungsgleich vor Minka (sie ist kleiner und liegt eine Ebene dahinter). Während seiner Zeilen `W1_TAV_PIX_0950` bis … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-68 | wichtig | Die beiden einzigen Bewegungen des Finaltags laufen in Leonidas hinein: Max steht an der Startlinie 90 px vor ihm und wirft nach links, Speer und Arm überdecken die … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-70 | wichtig | An den beiden ersten Pflicht-Stationen der Welt läuft Max an einen Platz hinter einer Vordergrundfigur. Nudelbude (R2): Er steht bei (246, 302) hinter dem weinenden Mann … | [06-animationen](../bericht/06-animationen.md) |
| R5-P-12 | wichtig | Max stellt sich zum Reden unmittelbar vor Opa (Max (250,300), Opa (200,300): 50 px Abstand bei 60 px breiten Figuren). Nach P1 (Max (271,332), Opa (310,332)) überlappen … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-28 | wichtig | In der Weck-Szene und beim Servieren steht Max mit den Füßen genau hinter Pixel (Max (262,262), Pixel (262,272)): Pixel sitzt auf Max' Schuhen, die Dose „unter die Nase … | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-04 | wichtig | Max stellt sich beim Ansprechen in oder hinter die Figuren. Luftschloss, Gespräch mit der Maklerin: Max steht bei (1006, 262) genau hinter Zeldina (1010, 268), von der … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-30 | wichtig | Humbert, Grimmzahn und Zeldina stehen in einer Reihe vor Smaugi und den Haufen. Smaugi ist zur Hälfte verdeckt, „Schwert im Stein“, Okarina und Goldhaufen liegen hinter … | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-10 | wichtig | Bestätigt: Die XXL-Ziege steht auf dem Dorfplatz vor dem Schmiede-Eingang; an der Brücke verdeckt sie bei der Ankunft das Schild ganz (Schild gewinnt 22 von 36 … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-10 | wichtig | Max steht zum Reden auf der Sphinx, und die Rätsel-Option ist die abgeschnittene. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-03 | wichtig | Die Übergabe in R12 läuft aus 200 px Entfernung. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-P-22 | kosmetisch | Wer vom Dachboden herunterkommt (Prolog vor P1, Zwischenspiel), bleibt am oberen Bildrand stehen: Von Max sind nur die Beine zu sehen (Fußpunkt (565,60), Kopf bei y … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-23 | kosmetisch | Nach der Ankunft steht Max bei (365,256) mitten vor dem Zapp-O-Mat und verdeckt Bildschirm und Antenne; im Gespräch stehen Max (466,332) und Opa (459,322) fast … | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-16 | kosmetisch | Beim Betreten von links steht Pixel bei (292, 220) mit Skala 0,50, weit weg von Max (20, 268) und oberhalb des Wegs. | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W2-05 | kosmetisch | Bestätigt: Max stellt sich zum Reden Nase an Nase in den Fährmann (Max x 285, Fährmann x 235 bei rund 45 px breiten Figuren). | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W2-10 | kosmetisch | Bestätigt: Pixel stellt sich in den Hofkater (beide auf dem Kissen), Max steht vor Ramses; Sobek liegt als Gefolge quer vor dem Schreiber und verdeckt ihn. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-16 | kosmetisch | Übergaben ohne Hingehen: Mit einem Gegenstand in der Hand geht Max nicht zur Figur. Der Fladen wird Nebet vom Ofen aus gegeben (Max (170,260), Nebet (408,262)), das … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-27 | kosmetisch | (a) Beim Verhör geht Max nicht zu Hermes: Er fragt aus 220 px Entfernung (Max (640,280), Hermes (420,292)). (b) Hermes joggt nach Tag 1 auf der Stelle neben dem … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-49 | kosmetisch | Bei Verhör und Anklage bleibt Max stehen, wo er gerade ist: Tiro klagt er vom rechten Rand der Agora aus an (Max x 1215, Tiro x 840), die Sphinx vom Eingang (x 50). Bei … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-12 | kosmetisch | Pixel kippt den Eimer aus 300 px Entfernung: Er bleibt am Schacht stehen (150, 320), der Eimer steht bei x 456–502 und liegt danach um. Ein zweiter Klick auf den … | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-17 | kosmetisch | Im Kern spielt alles vom Eingang aus: Max bleibt bei (120, 316) stehen, während er M.U.T.T.I. (455, 300) die drei Regeln vorhält, die Zelle „fast berührt“ … | [04-welt-3](../bericht/04-welt-3.md) |

## Umsetzung Teil 4 (3.12. Tag, PR folgt)

- **XXL-Ziege (GD-W1-10, Entscheidung Sebastian 3.12.: feste Randplätze, eine Ebene hinter Max):** eigener
  Platz (Marker `xxl`) an der Hinterkante des Laufbereichs am Bildrand: Brücke rechts hinter dem Weg (592/207),
  Dorfplatz links (45/298). Max steht davor; Schild, Brücke, Fußbad und der Schmiede-Eingang bleiben frei
  (`welt_1.gd` `_platz`). Beleg: `prio1/ap05_xxl_ziege_randplaetze.png`.
- **Kammer 3 (R5-W3-17):** Bernd bekommt einen Gesprächsplatz links vor ihm (`walk_to_point`); Max stellt sich
  daneben statt hinein. Beleg: `prio1/ap05_kammer3_max_neben_bernd.png`.
- **Kern, Verhör, Anklage, Übergaben (R5-W3-17, R5-W2-27a, R5-W2-49, R5-W3-03):** seit Teil 1 geht Max vor jeder
  Regel und jedem Gegenstand auf eine Figur hin; im Kern nachgemessen (Max geht zu M.U.T.T.I. und zur Zelle).
- **Thronsaal (GD-W2-10):** Sobek sucht als Gefolge einen Platz, an dem er vor keiner Figur liegt; der Partner
  (Pixel oder Max) stellt sich nicht mehr in eine andere Figur, auch nicht in Tiere (`CQRaum.partner_platz`).
  Beleg: `prio1/ap05_thronsaal_sobek_frei.png`.
- **Pixel im Zauberwald (R5-W1-16):** nicht nachgestellt; beim Betreten stellt `partner_aufstellen` Pixel
  neben Max.
- **Gesprächsplätze im Layout (Teil 5, 4.12.):** neues Feld je Raum `gespraech: {figur: [x, y]}` in `tools/layout/*.yaml`.
  `godot_raeume.py` schreibt es als `gehe` in den Raumplan und prüft: Figur steht im Raum, Platz mindestens 24 px
  neben ihr und nicht auf einer anderen Figur. `Spiel.hinpunkt` nimmt den Platz, solange die Figur auf ihrem
  Layout-Platz steht (`CQRaum.gespraechsplatz`), sonst wie bisher einen Platz neben ihr. Bernd (Kammer 3) und die
  Sphinx sind aus der Raumszene (`walk_to_point`) ins Layout gezogen, an dieselben Punkte (405/314 und 424/282,
  im Spiel nachgemessen). Die Blickrichtung der Figur bleibt beim Feld `blick:`; Max dreht sich nach dem
  Hingehen von selbst zur Figur.

## Was zu tun ist

1. Je ansprechbarer Figur ein Gehe-Punkt mit Abstand (mindestens eine Figurbreite) und Blickrichtung im Layout (`tools/layout/*.yaml`), Regel 7 aus PR #48 übernehmen.
2. Allgemein im Code: Mit einem Gegenstand in der Hand geht Max zur Figur oder zum Objekt, bevor die Übergabe läuft; Verhör und Anklage ebenso (M-07).
3. Prolog: Max schaut in „Opas Auftrag“ zu Opa (R5-AN-51), steht nicht in Opa oder auf Pixel (R5-P-12, R5-P-28), nicht vor dem Zapp-O-Mat (R5-P-23), kommt im Treppenhaus ganz ins Bild (R5-P-22).
4. Welt 1: Toadi läuft bei der Ankunft bis 60 bis 80 px vor Max (R5-AN-53), Pixel setzt sich neben Minka (R5-AN-55), Reihe in den Abstellkammern staffeln (R5-W1-30), XXL-Ziege nicht vor Schmiede-Eingang und Waldemar (GD-W1-10).
5. Welt 2 und 3: Finaltag-Würfe nicht in Leonidas (R5-AN-68), Nudelbude und Straße nicht hinter Vordergrundfiguren (R5-AN-70), Kern nicht vom Eingang aus (R5-W3-17), Sphinx und Fährmann (R5-W2-10, GD-W2-05).
6. Prüfung (in `pruefen.py` oder als Godot-Test): kein Gehe-Punkt näher als eine Figurbreite an einer anderen Figur, keine zwei Figuren am selben Platz.

## Zulieferungen

**Von Sebastian**

- Abnahme über Raumaufnahmen mit allen Figuren und Max am Gehe-Punkt (`werkzeuge/godot/_r5_raumaufnahme.gd`).

**Aus anderen Paketen**

- [AP-04](AP-04-figurenposition-abgleichen.md) (Hilfsfunktion für Positionen) zuerst.
- Mit [AP-17](AP-17-klickflaechen-und-laufbereiche.md) (Klickflächen) abstimmen: beide ändern `tools/layout/*.yaml`; nacheinander oder klar nach Räumen getrennt.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`tools/layout/*.yaml`, erzeugte Raumdaten, `game/skripte/spiel.gd`, `welt_1.gd` bis `welt_3.gd`, `tools/pruefen.py`

## Fertig, wenn

- Raumaufnahmen aller betroffenen Räume ohne Überlappung beim Reden.
- Neue Prüfung grün.
- Screenshot-Referenzen unter Linux neu.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Szenen-Timing (wann eine Bewegung läuft) gehört zu den Regie-Paketen [AP-09](AP-09-regie-prolog-und-zwischenspiele.md) bis [AP-12](AP-12-regie-welt-3.md), hier nur der Ort.

## Belege und Quellen

- [Weltübergreifend, Muster M-06 und M-07](../bericht/09-weltuebergreifend.md)
- [Animationen, Durchgang B](../bericht/06-animationen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`

## Umsetzung Teil 1 (2. Dezember 2026)

- **Hingehen zu Figuren** (`Spiel.hinpunkt`): Abstand aus den Breiten beider Figuren, mindestens 90 Pixel (skaliert). Geht es auf der eigenen Seite nicht, dann auf der anderen (R5-P-28: links von Pixel endet der Boden, Max stand mitten auf ihm). Plätze in einer dritten Figur fallen weg; Partner und Tiere zählen nicht, sie laufen mit. Steht hinter einem Tresen niemand frei, weicht Max seitlich aus (R5-AN-70, Nudelbude: nicht mehr im weinenden Mann).
- **Prüfung in allen Anspieltests** (`Spiel.standplatz_probleme`): in jedem Raum keine zwei Figuren am selben Platz, und von links und rechts kommend steht der Spieler in keiner anderen Figur. Läuft in Prolog bis Welt 1, Welt 2, 3, 4 und Finale.
- **Prolog:** Max schaut Opa beim Auftrag an, Opa zurück (R5-AN-51); Dose und Tasse hält Max mit der Geste `benutzen` vor Pixel (R5-P-28).
- **Cicero** (Sebastian, 2.12.): hinter dem Pult, kleiner (Layout `figur_skala`), das Pult verdeckt ihn bis zur Hüfte. Im Pult-Ausschnitt `rednerpult_vorn.png` steckten Himmel, Bäume und Menge; freigestellt.
- **Teil 2:** Toadi rennt bis auf rund 85 Pixel an Max heran (R5-AN-53). Pixel setzt sich nach dem Umgarnen neben Minka (R5-AN-55). Vor den Würfen am Finaltag tritt Leonidas auf 150 Pixel zurück, Max wirft von ihm weg (R5-AN-68; fliegender Speer und Diskus-Übergang bleiben für AP-07/AP-08). Aus der Luke kommend geht Max im Treppenhaus ein paar Stufen herunter (R5-P-22). Im Zwischenspiel geht Max vom Zapp-O-Mat weg rechts neben Opa (R5-P-23). Die Abnehmer in den Abstellkammern stehen verteilt statt in einer Reihe vor Smaugi (R5-W1-30).
- **Sphinx** (R5-W2-10): Gesprächsplatz im Sand vor den Pfoten (`walk_to_point` der Figur).
- **Damals noch offen (überholt, gültig ist der Status oben):** GD-W1-10 (XXL-Ziege), R5-W3-17 (Kern vom Eingang), R5-W1-16, GD-W2-10, R5-W2-27/49 (Verhör und Anklage aus der Ferne), R5-W3-03, Gehe-Punkte mit Blickrichtung im Layout.
