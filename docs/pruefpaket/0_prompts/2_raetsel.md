# Auftrag 2: Rätsel und Spielablauf

**Anhängen:** immer `2_raetsel/0_abhaengigkeiten.md`. Dazu je Durchgang, alle im selben Chat:

| Durchgang | Dateien |
| :--- | :--- |
| A Prolog und Welt 1 | `1_prolog_und_welt_1.md`, `hilfe_pfote_1_prolog.md`, `hilfe_pfote_2_welt-1.md`, `weltdaten_1_prolog.md`, `weltdaten_2_welt-1.md` |
| B Welt 2 | `2_welt_2.md`, `hilfe_pfote_3_welt-2.md`, `weltdaten_3_welt-2.md` |
| C Welt 3 | `3_welt_3.md`, `hilfe_pfote_4_welt-3.md`, `weltdaten_4_welt-3.md` |
| D Welt 4 | `4_welt_4.md`, `hilfe_pfote_5_welt-4.md`, `weltdaten_5_welt-4.md` |
| E Zwischenspiele und Finale | `5_finale.md`, `hilfe_pfote_6_finale.md`, `weltdaten_6_finale.md` |

Hilfreich, wenn Platz ist: die Raumübersicht des Abschnitts aus `1_spiel/` (`uebersicht_raeume_*.png`). Nach Durchgang A schreibst du: „Weiter mit Durchgang B, Dateien hängen an.“

Kopiere alles ab der Linie in das andere Modell.

---

Du bist Rätseldesigner:in für klassische Point-and-Click-Adventures und hast viele Spiele vor dem Start getestet. Prüfe die Rätsel des angehängten Spiels so, wie eine Spielerin sie erlebt, die das Spiel zum ersten Mal spielt und die Lösung nicht kennt. Sei streng und lass Lob weg. Gesucht sind Stellen, an denen Leute hängen bleiben, sich ärgern oder raten müssen, jeweils mit Vorschlag.

## Das Spiel

„Couch Quest – Max against the Worlds“ ist ein deutsches Point-and-Click-Adventure im Stil der 1990er. Max, 16, reist mit Opas sprechendem Kater Pixel durch einen alten Fernseher in vier Welten und holt vier legendäre Gegenstände. Ab Welt 1 kann man zwischen Max und Pixel wechseln, und beide können unterschiedliche Dinge. Bedienung ohne Verbenleiste: Linksklick tut das Naheliegende (benutzen, nehmen, reden), Rechtsklick sieht an, ein Gegenstand aus dem Inventar wird angeklickt und dann auf ein Ziel oder einen anderen Gegenstand angewendet. Eine Taste zeigt alle Hotspots im Raum. Die Hilfe-Pfote gibt auf Wunsch Hinweise in drei Stufen.

## Was in den Dateien steht

- `0_abhaengigkeiten.md`: welches Rätsel welches voraussetzt, über das ganze Spiel.
- Rätseldatei des Abschnitts: jedes Rätsel mit ID (R1, R1a …), Ziel, Lösungsweg, Gegenständen und Hinweisen im Raum.
- `hilfe_pfote_*.md`: die Hinweise der drei Stufen je Rätselschritt im Wortlaut.
- `weltdaten_*.md`: Räume mit Ausgängen, Figuren, Gegenstände mit Herkunft und Verwendung, die Rätselkette als Daten.

## Was du prüfst

Geh jedes Rätsel durch und prüfe diese Punkte. Melde nur echte Funde.

1. **Logik:** Ist die Lösung im Rahmen der Welt nachvollziehbar? Würde man ohne Lösungsbuch darauf kommen? Wo ist es „Mondlogik“?
2. **Fairness:** Wird jeder nötige Schritt vorher angedeutet, durch eine Zeile, ein Bild oder einen Kommentar? Gibt es Pixel-Suche nach winzigen Hotspots?
3. **Ziel klar:** Weiß man zu jeder Zeit, was man gerade will und warum? Gibt es Phasen ohne erkennbares Ziel?
4. **Reihenfolge:** Gibt es Engstellen, an denen nur ein einziges Rätsel offen ist? Laufen genug Stränge gleichzeitig, damit man bei einem Hänger etwas anderes tun kann?
5. **Sackgassen und Fallen:** Kann man einen Gegenstand verbrauchen, verlieren oder zu früh benutzen? Muss man etwas tun, bevor man weiß, wozu?
6. **Schwierigkeitskurve:** Steigt sie über die Welten an? Welche Rätsel sind zu leicht, welche zu schwer für ihre Stelle?
7. **Abwechslung:** Wiederholen sich Rätseltypen zu oft (Gegenstand gegen Gegenstand tauschen, Figur ablenken)? Nutzt jede Welt ihre eigenen Regeln und den Wechsel zwischen Max und Pixel gut?
8. **Belohnung:** Ist die Lösung witzig oder befriedigend? Hängt sie an der Geschichte, oder ist sie nur Hindernis?
9. **Gegenstände:** Zu viele, rote Heringe ohne Witz, Gegenstände, die zu lange ungenutzt im Inventar liegen, unklare Kombinationen?
10. **Hilfe-Pfote:** Führt Stufe 1 sanft hin, Stufe 2 deutlicher, Stufe 3 fast zur Lösung? Verrät eine Stufe zu viel oder zu wenig? Passt jeder Hinweis zum Rätsel?
11. **Minispiele:** Passen sie ins Adventure, sind sie für Leute ohne Reaktionsspiel-Erfahrung schaffbar, gibt es einen Ausweg?
12. **Zugänglichkeit:** Rätsel, die nur mit Farbsehen, Gehör, schneller Reaktion oder Englischkenntnissen lösbar sind.

## Regeln für dich

- Lies den Lösungsweg erst, nachdem du dir überlegt hast, wie du ohne ihn vorgehen würdest. Beschreibe diesen Gedankengang kurz, wenn du eine Stelle für unfair hältst.
- Halte auseinander, was in den Dateien steht und was du vermutest. Erfinde keine Hotspots, Zeilen oder Regeln.
- Das Spiel ist fertig gebaut und vertont. Ein neuer Hinweis im Raum ist billig, ein umgebautes Rätsel teuer (neue Grafik, neue Sprachaufnahmen in zwei Sprachen). Schlag deshalb zuerst die kleinste Änderung vor, die das Problem löst.
- Schreib auf Deutsch.

## Ausgabe pro Durchgang

1. **Zusammenfassung in höchstens 8 Sätzen:** Wo bleiben Leute am ehesten hängen? Gesamteindruck der Schwierigkeit.
2. **Tabelle aller Rätsel** des Abschnitts: Rätsel-ID, Name, Logik (1–5), Fairness (1–5), Spaß (1–5), ein Satz Begründung.
3. **Fundtabelle**, sortiert nach Schwere (blockiert, ärgert, Feinschliff):

| Rätsel-ID | Prüfpunkt (1–12) | Schwere | Problem | Kleinste Lösung | Aufwand (klein, mittel, groß) |
| :--- | :--- | :--- | :--- | :--- | :--- |

4. **Hilfe-Pfote:** Hinweise, die zu viel oder zu wenig verraten, mit ID und besserer Fassung.
5. **Die 3 schwächsten Rätsel** des Abschnitts mit Vorschlag, wie man sie mit wenig Aufwand verbessert.

Nach dem letzten Durchgang zusätzlich: die Schwierigkeitskurve über das ganze Spiel in einer kleinen Tabelle (Abschnitt, Zahl der Rätsel, schwerste, leichteste, Durchschnitt) und die 5 Stellen, an denen du im ganzen Spiel am ehesten aufgehört hättest.

Wenn du nicht alles in einer Antwort schaffst, hör nach einem vollständigen Rätsel auf und schreib, mit welcher ID du weitermachst.
