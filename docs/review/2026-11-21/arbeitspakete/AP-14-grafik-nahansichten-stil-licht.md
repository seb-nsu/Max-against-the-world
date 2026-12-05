[← Übersicht](00-uebersicht.md)

# AP-14 Grafik: Nahansichten-Schrift, Stil-Einheit, Licht und Größen

| | |
| --- | --- |
| **Status** | Teil erledigt (Punkte 4 und 5, Code-Sicht-Namen; Malstil Welt 2 in PR #55); erledigt: Nahansichten-Schrift auf Nunito ExtraBold, alle Nahansichten DE und EN neu, englisches Zeugnis „Mouldword“ (4.12., PR #55) |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 2 |
| **Aufwand** | mittel |
| **Kosten** | wie AP-13 |
| **Funde** | 8 (0 kritisch, 2 wichtig, 6 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-14 aus `docs/review/2026-11-21/arbeitspakete/AP-14-grafik-nahansichten-stil-licht.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Schrift in Nahansichten ist bei B, Z und 5 nicht lesbar; englische Fassungen haben Fehler; Welt 2 hat zwei Malstile; die Figuren machen die Abendstimmung im Dachboden nicht mit; zwei Nebenfiguren sind größer als Max.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-W1-06 | wichtig | Die Schrift der Nahansichten ist bei B, Z und 5 nicht lesbar: „Zeugnis“ liest sich „2eugnis“, „Besenflug“ „6esenflug“, „Bosheit“ „6osheit“, die Note 5 wie „S“. Auf dem … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-12 | wichtig | Zwei Malstile in einer Welt. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W1-45 | kosmetisch | Im englischen Zeugnis-Bild steht „Report · Moderwort, Year 1“, und `W1_SMAU_ZEL_0825` sagt „Moderwort is up there“; überall sonst heißt der Lord englisch „Mouldword“. … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-38 | kosmetisch | Nahansichten DE und EN geprüft: Fährtafel, Aushang (beide übersetzt, Text passt in die Felder), Hieroglyphen-Grammatik (sprachfrei). Schrift wie R5-W1-06: „B“ sieht aus … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-06 | kosmetisch | In der Code-Sicht des Büros hängen die Wörter von Klon, Schmidt und Klonen als drei Zeilen ohne Namen am linken Bildrand („Kopie“, „Original Hausschuhe“, „gleich“), weil … | [04-welt-3](../bericht/04-welt-3.md) |
| R5-P-25 | kosmetisch | Die Figuren machen die Lichtstimmung nicht mit: Im frühen Abend und im Abendrot ist der Raum deutlich dunkler und wärmer, Max, Opa und Pixel stehen in vollen Tagesfarben … | [01-prolog](../bericht/01-prolog.md) |
| R5-W2-15 | kosmetisch | Beamter 2 steht hinter dem Schalter und ist größer als Max im Vordergrund (Klickfläche y 57–214 gegen Max 90–250 an der Tür); die Wartenden auf der Bank sind halb so … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-23 | kosmetisch | Hieron (Klickfläche y 139–345, rund 206 px) ist deutlich größer als Max (rund 160 px) und steht mit verschränkten Armen vor der Badewanne: Die Wanne gewinnt nur an 23 … | [03-welt-2](../bericht/03-welt-2.md) |

## Was zu tun ist

1. Schrift der Nahansichten (`tools/nahansichten_welt*_schrift.py`) so ändern, dass B, Z und 5 lesbar sind; alle Nahansichten DE und EN neu erzeugen (R5-W1-06). Englisches Zeugnis berichtigen (R5-W1-45). Welt-2-Nahansichten nachziehen (R5-W2-38).
2. Code-Sicht im Büro: Wörter mit Namen und Platz (R5-W3-06).
3. Zwei Malstile in Welt 2 (R5-W2-12): mit Sebastian entscheiden, welcher gilt, dann die abweichenden Räume über `tools/angleichen.py` oder neu im selben Chat.
4. Figuren-Tönung je Lichtstimmung im Dachboden (R5-P-25), per Shader oder Modulate je Zwischenspiel.
5. Beamter 2 und Hieron in der Größe an Max anpassen oder Tiefe richtig staffeln (R5-W2-15, R5-W2-23).

## Umsetzung Teil 1 (Nacht 02./03.12., PR #52)

- **Punkt 4, Dachboden-Tönung (R5-P-25):** `room_dachboden.gd` tönt das Sprite von Max, Opa und Pixel je
  Zwischenspiel (`FIGUREN_TOENUNG`: Verhältnis Boden Stimmung/Grundbild, hoch 0,6). Auf dem Sprite statt auf
  der Figur, damit Ein- und Ausblenden unberührt bleibt; beim Verlassen zurück auf Weiß.
  Beleg: `prio1/ap14_dachboden_toenung_zs3.png` (links vorher, rechts nachher).
- **Punkt 5, Größen (R5-W2-15, R5-W2-23):** `figur_skala` im Layout: Beamte 1 und 2 im Büro 0,68, Hieron in
  der Werkstatt 0,8. Beleg: `prio1/ap14_beamte_hieron_groesse.png`. Der Gesprächsplatz vor dem Schalter
  (y um 270) ist nicht verlegt.

Damals offen (überholt, gültig ist der Status oben): Punkte 1 bis 3 (Schrift der Nahansichten neu erzeugen ändert Texte im Bild, Stilfrage Welt 2 braucht
Sebastian).

## Umsetzung Teil 2 (3.12. Tag, PR folgt)

- **Punkt 2, Code-Sicht im Büro (R5-W3-06):** Rückt eine Wortreihe an den Bildrand, weil ihr Objekt außerhalb
  des Bildausschnitts steht, steht ihr Name davor („Schmidt: Original Hausschuhe“). Beleg:
  `prio1/ap14_codesicht_namen_am_rand.png`.
- Damals offen (überholt, gültig ist der Status oben): Punkt 1 (Schrift der Nahansichten; B, Z und 5 brauchen eine andere Schrift oder Größe, das ändert
  alle Nahansicht-Bilder und gehört zu Sebastians Stilfrage), Punkt 3 (Stilentscheidung Welt 2).

## Zulieferungen

**Von Sebastian**

- Entscheidung zum Malstil in Welt 2.
- Neue Raumbilder, falls ein Raum neu gemalt wird.

**Aus anderen Paketen**

- Mit [AP-21](AP-21-texte-prolog-und-welt-1.md)/[AP-22](AP-22-texte-welt-2-und-3.md) (Texte) abstimmen, wenn Nahansichten Text tragen.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`tools/nahansichten_*.py`, `tools/schrifttest.py`, `game/grafik/nahansichten/`, `tools/angleichen.py`, Raumgrafiken Welt 2, Figurenskala in `tools/layout/*.yaml`

## Fertig, wenn

- Schrifttest zeigt alle Zeichen lesbar.
- Nahansichten DE/EN im Spiel angesehen.
- Raumaufnahmen mit allen Figuren.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Erzeugte Nahansichten nur über die Werkzeuge ändern.

## Belege und Quellen

- [Welt 1 bis 3, Grafikfunde](../bericht/02-welt-1.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
