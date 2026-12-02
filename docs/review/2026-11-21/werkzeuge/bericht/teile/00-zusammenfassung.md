### Das Wichtigste in zehn Sätzen

1. **Der Prolog und Welt 3 lassen sich mit echten Klicks in einem Zug durchspielen, Welt 1 nur über einen der zwei Wege von Rätsel 10, Welt 2 gar nicht.** In Welt 2 enden drei voneinander unabhängige Fehler jeden Durchlauf nach Wettkampftag 1; mit drei benannten Umgehungen ging es bis in Welt 3, dahinter liegt kein weiterer Blocker.
2. **Speichern und Laden ist die größte Baustelle.** Sieben Fehler, vier davon kritisch: Nach Beenden und Fortsetzen hängen schon geführte Gespräche (R5-W1-34), nach dem Laden eines älteren Stands fehlen Gegenstände (R5-P-01) und Gesprächsoptionen (R5-W2-06), verbrauchte Gegenstände liegen wieder da (R5-P-19), das zweite Laden in einer Sitzung vereinigt die Inventare (R5-W1-43), eine Figur steht danach außerhalb ihres Raums (R5-W1-44), und wer in der Schluss-Szene von Welt 3 beendet, kann die Welt nie abschließen (R5-W3-22). Das trifft keinen Sonderfall, sondern jeden, der das Spiel an zwei Abenden spielt.
3. **Drei der Blocker haben eine gemeinsame Ursache, und eine Stelle im Code behebt sie.** Rotkäppchen, Leonidas und Archimedes stehen nach einer Szene außerhalb ihres Raums, weil Popochiu eine zweite, gepufferte Position führt und `Spiel.figur_hier()` sie nicht abgleicht (Muster M-01, Herleitung im Kapitel Welt 2).
4. **Die Inventarleiste kann nicht blättern.** Ab etwa 16 Gegenständen liegt der neueste unter der Pfote, ab 19 außerhalb des Bildes (R5-W2-17). In Welt 2 kommt man mit dem echten Inventar aus Welt 1 zwangsläufig dorthin.
5. **Die automatischen Tests sind grün, weil kein Test spielt.** Sie rufen die Funktionen hinter dem Klick im Testmodus auf; Zeiger, Überdeckung, Hingehen, Menüs, Wartezeiten und Spielstände laufen in der CI nie. Dort lagen alle kritischen Funde. Die Fernsteuerung und die Lösungswege dieses Reviews sind die Grundlage für einen Klick-Durchspieltest (Kapitel Workflow).
6. **Die Rätsel sind fair, aber mehrere lösen sich von selbst.** An fünf Stellen steht die Lösung im Auswahlmenü in Lösungsreihenfolge (M-03), Testkammer 1 öffnet sich beim Tausch ohne den zweiten Schritt, und die Hilfe-Pfote kennt an vielen Stellen den Stand nicht (M-09).
7. **Die Inszenierung trägt die Texte nicht.** Wendepunkte spielen als Standbild oder außerhalb des Bildes: die Gesangsnummer am Zauberwald, der Finaltag im Stadion, Opas Nachricht in Welt 3, das Déjà-vu (M-05). Dazu kommen Szenen von drei bis fast sieben Minuten ohne Eingabe (M-04).
8. **Die Dialoge klingen nicht nach KI.** Über alle Welten ist der Befund gering bis mittel; auffällig sind nicht einzelne Sätze, sondern Baupläne, die sich wiederholen (Pixels Dreierreihe beim Schnuppern, Max' „Ich X nicht …“, „entweder … oder“, die Superlativ-Bilanz). In Welt 2 und 3 sind je rund 2 % der Zeilen zum Umschreiben benannt. Von gut 90 geprüften Anspielungen und Filmzitaten passen alle bis auf zwei.
9. **Welt 4 ist als Entwurf tragfähig, braucht vor dem Bau aber vier Entscheidungen:** zwei Gespräche ohne Ausstieg (R5-W4-11), der nie ausgesprochene Auftrag (ND-D-01), die Regel der Genre-Kette (R5-W4-05) und eine Bewegungsliste, die um den Faktor vier bis sechs zu kurz ist (R5-W4-14).
10. **Bei den Werkzeugen lohnt sich wenig Neues.** Meshy kann inzwischen Vierbeiner und liefert damit eine Winkelquelle für Pixel und die Ziegen. Synfig, Audio2Face und ozz-animation bringen für dieses Spiel nichts; für den Mund reicht eine vorab berechnete Lautstärke-Kurve, für die Musik lohnt ein kleiner Versuch mit ACE-Step 1.5.

### Durchspielbarkeit je Abschnitt

| Abschnitt | Mit echten Klicks durchspielbar? | Was im Weg steht |
| --- | --- | --- |
| Prolog | ja, deutsch und englisch, in jeder probierten Reihenfolge | nur der Ladefehler R5-P-01 |
| Welt 1 | ja, über Weg B von Rätsel 10 | Weg A ist blockiert (GD-W1-K1, Rotkäppchen steht außerhalb des Zauberwalds) |
| Zwischenspiele 1 bis 3 | ja | Zwischenspiel 2 und 3 beim Prüfer des Prologs nur per Schnellstart; im Spielfluss von den Welt-Prüfern gespielt |
| Welt 2 | **nein** | R5-W2-24 (Leonidas), R5-W2-28 (Archimedes), R5-W2-17 (Inventarleiste); mit drei benannten Umgehungen bis in Welt 3 gespielt, dahinter kein weiterer Blocker |
| Welt 3 | ja, zweimal bis in Welt 4, 17 Sackgassen-Proben ohne Befund | R5-W3-22, wenn man in der Schluss-Szene beendet |
| Welt 4 | nicht gebaut; im Entwurf zwei Gespräche ohne Ausstieg | R5-W4-11, im laufenden Spiel an der Stichprobe bestätigt |

### Empfohlene Reihenfolge für die Behebung

1. Figuren-Position abgleichen (`Spiel.figur_hier()` und die direkten `position =` auf Figuren): behebt GD-W1-K1, R5-W2-24, R5-W2-28 und macht Welt 2 erst wieder prüfbar.
2. Speichern und Laden: Sichtbarkeit der Gegenstände an gespeicherte Schalter hängen (R5-P-01, R5-P-19), Gespräche nach dem Laden neu aufbauen (R5-W1-34, R5-W2-06), Schluss-Szene von Welt 3 an den Zustand hängen (R5-W3-22).
3. Inventarleiste blättern lassen oder verbrauchte Reste früher entfernen (R5-W2-17).
4. Danach Welt 2 ab Wettkampftag 1 ohne Umgehung noch einmal durchspielen. Mit Umgehung ist der Rest der Welt gespielt und ohne weiteren Blocker; der Lösungsweg dafür liegt vor.
5. Klick-Durchspieltest aus den Lösungswegen dieses Reviews bauen, mit Speichern und Laden an jedem Kontrollpunkt, damit diese Fehlerklassen nicht wiederkommen.
6. Erst dann die Oberfläche (Gesprächsmenü, Zeigertext, Notizbuch), die Inszenierung der Schlüsselszenen und die Textrunde.

### Gut gelöst

- Der Prolog ist ein sauberer Einstieg: Jede probierte Reihenfolge führt ans Ziel, fast jeder Fehlversuch hat eine eigene, witzige Zeile, und die gefüllte Tasse auf dem schlafenden Kater zieht zwei Schritte zusammen, statt den Spieler abzuweisen.
- Welt 3 ist nach der Überarbeitung vom 20./21.11. die rundeste Welt: keine Sackgasse im Spielablauf, drei Hinweisstufen an jedem abgefragten Schritt, Nahansichten deutsch und englisch sauber, die meisten Grafikfunde vom 20.11. behoben.
- Die Running Gags sind gebaut und nicht nur wiederholt: „in einem anderen Schloss“ wird in jeder Welt anders bezahlt und in Welt 4 beendet, aus „Meine Nase lügt nie“ wird in Welt 2 eine Spielregel, „Noch mal.“ trägt Max' Entwicklung.
- Die Nebenfiguren sind an ihrer Sprechweise zu erkennen, in Welt 3 fast ohne Ausnahme.
- Die Reisetasche zwischen den Welten ist klar gestaltet, mit Pflichtfach, Wahlfächern, eigenem Kommentar je Gegenstand und automatischem Speichern.
- Überspringen mit Esc führt in allen geprüften Szenen zum selben Zustand wie das Durchspielen.
