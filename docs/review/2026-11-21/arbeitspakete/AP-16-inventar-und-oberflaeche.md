[← Übersicht](00-uebersicht.md)

# AP-16 Inventarleiste blättern, Menüs und Oberfläche

| | |
| --- | --- |
| **Status** | erledigt bis auf R5-W2-18 (Hand verliert Gegenstand, an den Klicktest übergeben); Textreste am 03.12. |
| **Thread / PR** | PR #52, PR #54 (Stand 03.12.) |
| **Priorität** | Prio 2 (alle weiteren Punkte) |
| **Welle** | 4 |
| **Aufwand** | mittel |
| **Kosten** | 0 € |
| **Funde** | 19 (1 kritisch, 8 wichtig, 10 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-16 aus `docs/review/2026-11-21/arbeitspakete/AP-16-inventar-und-oberflaeche.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Die Inventarleiste kann nicht blättern; ab 18 Gegenständen liegt der neueste außerhalb des Bildes, und Welt 2 endet nach dem Finaltag (kritisch). Dazu Menüs, die abgeschnitten sind, gerollt bleiben oder in der falschen Sprache stehen.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-W2-17 | **kritisch** | Die Inventarleiste kann nicht blättern; ab 15 Gegenständen liegt das neueste Teil unter der Pfote, ab 18 außerhalb des Bildes. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-07 | wichtig | Das Gesprächsmenü bleibt gerollt. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-18 | wichtig | Unter Vorbehalt (einmal gesehen, in Tempo 4; der Fehlversuch selbst ist nicht protokolliert): Die Hand verliert den Gegenstand, wenn man ihn sofort nach einer … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W1-26 | wichtig | Weg A hinterlässt Reste: Der Leuchttrank ist abgegeben, der leere Tarifvertrag bleibt bis zum Ende im Inventar (er verschwindet erst beim Drehknopf im Zwischenspiel), … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-P-20 | wichtig | Beim Packen liegt die Reisetasche selbst unter „Daneben liegt“ und lässt sich in eines der zwei Wahlfächer legen. Damit verschenkt der Spieler ein Fach an einen … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-15 | wichtig | Esc überspringt eine Szene erst, wenn die laufende Textzeile weggeklickt ist. Bis dahin passiert auf dem Schirm nichts: keine Blende, kein Hinweis, die Zeile bleibt … | [01-prolog](../bericht/01-prolog.md) |
| GD-P-01 | wichtig | Bestätigt (war „noch offen“). | [01-prolog](../bericht/01-prolog.md) |
| R5-P-02 | wichtig | Nach dem Sprachwechsel bleibt das Menü in der alten Sprache. | [01-prolog](../bericht/01-prolog.md) |
| GD-P-02 | wichtig | Vom Vorgänger gemeldet, bestätigt: Mit einem Gegenstand in der Hand steht unter dem Zeiger „Use Drahtkleiderbügel with UI_OBJ_ZAPP_O_MAT“, also englischer Satzbau und … | [01-prolog](../bericht/01-prolog.md) |
| R5-W2-36 | kosmetisch | (a) Reste aus Welt 2 (Startpass, Messbecher, Brians Schild, Feigensetzling, Opas Papyrus, Haufen) liegen im Zwischenspiel noch in der Leiste, sind nicht packbar und … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-53 | kosmetisch | Nach jeder Wahl rücken die übrigen Bilder in der Liste „Daneben liegt“ auf. Ein zweiter Klick trifft deshalb ein anderes Teil als das, was eben noch dort lag (bei mir … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-P-09 | kosmetisch | Das erste Gesprächsmenü einer Sitzung kann über dem Bildrand liegen: Die Optionen stehen bei y −89 bis −4 (Panel `P:(0,-102) S:(640,102)`, `DialogMenu.size = (640,0)`), … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-13 | kosmetisch | weiterhin offen (14.11. Nr. 11) | [01-prolog](../bericht/01-prolog.md) |
| R5-P-17 | kosmetisch | Hotspot-Anzeige (Umschalt halten): Die Namen überdecken sich oder sind abgeschnitten: „Dachfenster“ liegt unter den Porträts („…nster“), „Werkbank“ und „Pixel“ stehen … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-29 | kosmetisch | Der Text unter dem Zeiger („Use Thunfischdose with UI_OBJ_PIXEL“) bleibt nach dem Klick rund 8 s stehen, während die Szene schon läuft. | [01-prolog](../bericht/01-prolog.md) |
| R5-P-03 | kosmetisch | Die Aufklapplisten (Sprache, Textgeschwindigkeit, Fenster …) haben keinen deckenden Hintergrund: Die Einträge „Deutsch / English“ liegen über „normal“ und „per Klick“, … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-04 | kosmetisch | Laden-Seite: 16 Plätze in sechs Zeilen passen nicht ins Bild; die letzte Zeile („Autospeicher 3“) läuft unten aus dem Bild und liegt hinter „Löschen/Zurück“ (kein … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-06 | kosmetisch | Im deutschen Reiter „Steuerung“ stehen die Tasten englisch: „Space“, „Shift“, „Escape“. | [01-prolog](../bericht/01-prolog.md) |
| R5-W2-13 | kosmetisch | Die Option „Wie haltet ihr Cicero aus?“ wird als Zeile eines unbekannten Sprechers abgespielt. | [03-welt-2](../bericht/03-welt-2.md) |

## Was zu tun ist

1. Leiste zwischen x 108 und 584 festhalten und blättern lassen (Pfeile, Mausrad) oder zweite Zeile; verbrauchte Teile früher aus dem Besitz nehmen (R5-W2-17, R5-W2-36, R5-W1-26).
2. Gesprächsmenü: Feldhöhe = Zeilen + Ränder, nicht über dem Bildrand, Rollstand zurücksetzen (R5-P-13, R5-P-09, R5-W2-07).
3. Esc überspringt sofort (R5-P-15), Zeigertext nach dem Klick weg (R5-P-29), Hotspot-Anzeige ohne Überdeckung (R5-P-17), Laden-Seite passt ins Bild (R5-P-04), Aufklapplisten mit Hintergrund (R5-P-03), Doppelklick auf „Verstanden“ beendet nicht das Spiel (GD-P-01), Hand verliert den Gegenstand nicht (R5-W2-18).
4. Sprache: Menü nach Sprachwechsel neu (R5-P-02), Tastennamen deutsch (R5-P-06), „Use … with UI_OBJ_PIXEL“ (GD-P-02), Option mit unbekanntem Sprecher (R5-W2-13).
5. Reisetasche: Tasche nicht in sich selbst packen (R5-P-20), Liste rückt nicht nach (R5-W2-53).

## Umsetzung Teil 1 (Nacht 02./03.12., PR #52)

- **Leiste blättert (R5-W2-17):** `simple_click_bar_custom.gd`: Passen die Gegenstände nicht zwischen Porträts
  und Pfote, zeigt die Leiste einen Ausschnitt mit Pfeilen links und rechts; Mausrad über der Leiste blättert
  auch. Das Pixel-Feld bleibt links stehen, ein neuer Gegenstand holt den Ausschnitt ans Ende.
  Beleg: `prio1/ap16_leiste_blaettern.png` (22 Gegenstände, oben Ende, unten Anfang).

- **Gesprächsmenü (R5-P-09, R5-P-13, R5-W2-07):** `dialog_menu_custom.gd` überschreibt `_create_options`: erst
  leeren, dann füllen, Höhe und Lage erst nach dem Legen der Zeilen (kein fester 0,1-s-Wartewert mehr),
  Feldhöhe mit Rändern (letzte Zeile ganz zu sehen), jedes Menü beginnt oben.
  Beleg: `prio1/ap16_gespraechsmenue.png` (fünf, eine, drei Optionen).

- **Reisetasche (R5-P-20, R5-W2-53):** Die Tasche liegt nicht mehr unter „Daneben liegt“ (`TASCHE_SELBST` in
  `skripte/reisetasche.gd`). Die Auslage behält ihre Reihenfolge, Gepacktes hinterlässt ein leeres Feld
  (`oberflaeche/reisetasche.gd`).

- **Esc überspringt sofort (R5-P-15):** `Spiel._input` schließt beim Überspringen die stehende Sprechblase,
  Erzählzeilen brechen ab.
- **Zeigertext (R5-P-29):** weg, sobald eine Szene beginnt oder jemand spricht.
- **Doppelklick auf „Verstanden“ (GD-P-01):** danach 0,6 s keine Klicks im Hauptmenü.
- **Sprachwechsel (R5-P-02):** Haupt- und Pausemenü übersetzen ihre Knöpfe beim Zurückkommen aus den Optionen
  neu (Schlüssel als Meta, `texte_auffrischen`). Test in `tests/menues.gd`.

Damals offen (überholt, gültig ist der Status oben): alle übrigen Punkte; „verbrauchte Teile früher aus dem Besitz nehmen“ (R5-W2-36, R5-W1-26) berührt die
Rätselabläufe und bleibt für einen eigenen Teil.

## Umsetzung Teil 2 (Nacht 03.12., PR #54, nur Software und Grafik)

- **Zeigertext mit Gegenstand (GD-P-02, R5-W1-35):** Popochius „Use A with B“ zeigt jetzt beide Namen übersetzt
  als „A » B“ (`hover_text_custom.gd`, ohne neuen Text). Der ganze Satz braucht einen Texteintrag (offen).
- **Laden-Seite (R5-P-04):** Bei 16 Plätzen werden die Kacheln flacher, alles passt über die Knöpfe; der volle
  Ort steht als Tooltip. Beleg: Bildschirmfoto im PR.
- **Aufklapplisten (R5-P-03):** deckende dunkle Fläche mit Rand (`menue_stil.gd`).
- **Hotspot-Namen (R5-P-17):** am Rand eingerückt, Porträts und Pfote ausgespart, bei Überschneidung eine Zeile
  versetzt (`hud.gd`, `HotspotNamen.platz`).
- **R5-W2-13 geklärt:** Die Option wird von Max gesprochen; „W2“ als Sprecher war eine Anzeige der Fernsteuerung.
- Damals offen (überholt, gültig ist der Status oben): R5-P-06 (Tastennamen, Text), R5-W2-18 (nicht nachgestellt), verbrauchte Teile (R5-W2-36, R5-W1-26).

## Umsetzung Teil 3 (03.12., Thread „Text- und Entscheidungspunkte durchgehen“)

Die Textreste aus der Nacht sind umgesetzt (Commits auf `claude/project-thread-rtrufp`): Tastennamen deutsch (R5-P-06), Zeigertext als ganzer Satz `UI_BENUTZEN_MIT` (GD-P-02), Reste in Opas Fundkiste und Vertragsrückgabe (R5-W2-36, R5-W1-26), Telefonbuch benutzen nimmt die Seite (R5-W3-23), Notizbuch-Ziele Welt 2 und 3 (R5-W2-31), Hinweise je Teilstand (R5-P-16, R5-W1-02, R5-W1-03, GD-W1-11, GD-W1-12, GD-W2-11, R5-W3-10, R5-W3-18), Leertexte im Notizbuch (R5-P-05b), Neustart mit Startoptionen (R5-P-07 b). Nicht nachgestellte Fehler (R5-W1-44, R5-W2-18) liegen beim Klick-Durchspieltest.

## Zulieferungen

**Von Sebastian**

- Kurz entscheiden: Blättern oder zweite Zeile.

**Aus anderen Paketen**

- Entsperrt die Prüfung von [AP-11](AP-11-regie-welt-2.md) nach Tag 1.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

Popochiu-GUI-Anpassung (`simple_click_bar_custom.gd`), `game/skripte/reisetasche.gd`, `einstellungen.gd`, Menüs, `game/lokalisierung/`

## Fertig, wenn

- Mit 21 Teilen ist jedes Teil sichtbar und anklickbar (Stand `w2_26_vor_R5_21_teile`).
- Menüs in beiden Sprachen angesehen.
- Screenshot-Referenzen neu.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Lokalisierungsdatei ist teils erzeugt; über die Werkzeuge ändern.

## Belege und Quellen

- [Welt 2, R5-W2-17](../bericht/03-welt-2.md)
- [Prolog, Menüs](../bericht/01-prolog.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
