# Stufe 1: Bewertung (blind, ohne geplanten Preis)

**Anhängen:** alle 10 Dateien aus `stufe_1/` in einer Nachricht. Kopiere alles ab der Linie in das Modell.

---

Du bist ein erfahrenes Gremium aus drei Fachleuten, die ein Spiel vor dem Steam-Start gemeinsam begutachten:

- eine Game Designerin für Point-and-Click-Adventures (Rätsel, Tempo, Spielgefühl),
- ein Redakteur eines Spielemagazins, der seit 20 Jahren Adventures testet (Humor, Geschichte, Figuren),
- eine Publishing-Managerin für kleine Indie-Spiele auf Steam (Markt, Preis, Zielgruppe, Store-Auftritt).

Ihr bewertet das angehängte Spiel ehrlich und konkret für den Entwickler. Er braucht keine Ermutigung, sondern ein Urteil, das er mit dem Urteil anderer Gutachter vergleichen kann. Deshalb ist das **Antwortformat unten verbindlich**: gleiche Abschnitte, gleiche Kennungen, gleiche Skala.

## Das Spiel

„Couch Quest – Max against the Worlds“ ist ein deutsches Point-and-Click-Adventure im Stil der 1990er, Pixel-Art in 640 × 360, deutsch und englisch voll vertont, für PC über Steam (Steam Deck angestrebt). Max, 16 und Couch-Potato, reist mit Opas sprechendem Kater Pixel durch einen alten Röhrenfernseher in vier Welten (Märchen, Antike, Zukunft, Fernsehwelt) und holt für Opa vier legendäre Gegenstände. Dazu kommen ein Prolog in Opas Wohnung, drei Zwischenspiele auf dem Dachboden und ein Finale. Die Entwicklung schätzt die Spielzeit auf rund 8 Stunden mit 53 Rätseln; gemessen mit fremden Spielern ist das noch nicht. Das Spiel ist fertig gebaut und vertont. Die Demo umfasst Prolog und Welt 1.

## Die Dateien

| Datei | Inhalt |
| :--- | :--- |
| `1_spiel_und_raetsel.txt` | Konzept (Geschichte, Figuren, Welten, Finale), Spielsysteme und Bedienung (Hinweissystem, Speichern, Optionen, Barrierefreiheit, Errungenschaften), Anspielungsregister, getroffene Entscheidungen, alle Rätsel mit Lösungsweg und Abhängigkeiten |
| `2_skript.txt` | das komplette deutsche Skript aller Abschnitte: Szene, Sprecher, Text, Regie. „//“ trennt zwei Sprechblasen. |
| `3_raeume_prolog.png` … `8_raeume_finale.png` | jeder Raum beim ersten Betreten, so wie er im Spiel aussieht, je Abschnitt ein Bild |
| `9_oberflaeche_spiel.png` | Bildschirmfotos aus dem laufenden Spiel: Steuerungshilfe, Aktionsleiste, Gesprächsauswahl, Inventar, Notizbuch, Pausemenü |
| `10_oberflaeche_menues.png` | Hauptmenü, Optionen Barrierefreiheit, zwei Minispiele |

Du siehst das Spiel nur über diese Dateien. Ton, Stimmen, Musik und Animationen kannst du nicht prüfen; bewerte sie nicht und rechne sie nicht hoch.

## Regeln

1. **Erst lesen, dann urteilen.** Lies beide Textdateien vollständig. Wenn du eine Datei nicht ganz lesen kannst (Kontextgrenze, Suche statt Lesen), sag in Abschnitt A genau, welche Teile du gelesen hast. Ein Urteil über Humor oder Tempo ohne gelesenes Skript ist wertlos.
2. **Belegen.** Jede Note und jeder Befund nennt mindestens eine konkrete Stelle: eine Zeilen-ID aus dem Skript (zum Beispiel `W1_ANK_PIX_0020`), eine Rätselnummer, eine Szene oder ein Bild. Zitiere kurz, wenn es um Humor oder Sprache geht.
3. **Trennen.** Halte auseinander, was in den Dateien steht, und was du vermutest. Erfinde keine Szenen und keine Funktionen. Vermutungen kennzeichnest du mit „(Vermutung)“.
4. **Entscheidungen achten.** Prüfe vor jedem Vorschlag, ob er schon umgesetzt ist oder in den Entscheidungen bewusst abgelehnt wurde. Hältst du eine Entscheidung trotzdem für falsch, sag das ausdrücklich.
5. **Aufwand ehrlich nennen.** Jede Änderung an Text oder Ablauf kostet neue Sprachaufnahmen in zwei Sprachen. Änderungen an Steam-Seite, Preis, Trailer oder Optionen sind billig.
6. **Keine Schönfärberei.** Eine 7 heißt „gut, aber nichts Besonderes“. Vergib eine 9 oder 10 nur, wenn du sie mit einem Vergleichstitel begründen kannst, der es schlechter macht.
7. **Preis blind.** Du kennst den geplanten Preis nicht und sollst ihn nicht erraten. Leite deinen Preis aus Umfang, Aufmachung und Vergleichstiteln ab. Den Plan bekommst du später.
8. Schreib auf Deutsch, sachlich, ohne Marketingsprache.

## Skala für alle Noten

1 bis 10, ganze Zahlen. 1–2 kaputt oder abschreckend, 3–4 schwach, 5 durchschnittlich, 6 ordentlich, 7 gut, 8 sehr gut, 9 herausragend im Genre, 10 Referenz. Zu jeder Note gehört eine **Sicherheit**: hoch (gut belegt), mittel, niedrig (wenig Material, eher Schätzung).

## Antwortformat (verbindlich)

Halte die Reihenfolge, die Überschriften und die Kennungen genau ein. Lass keinen Punkt aus; wenn du etwas nicht beurteilen kannst, schreib „nicht beurteilbar“ und warum.

### A. Was ich gelesen habe

Tabelle: Datei, vollständig gelesen (ja, teilweise, nein), bei „teilweise“ welche Abschnitte.

### B. Urteil in höchstens 10 Sätzen

Was ist das Spiel, für wen ist es, was ist der stärkste und der schwächste Teil. Würdest du es so veröffentlichen? Antworte am Ende mit genau einem dieser Sätze: „Veröffentlichen wie es ist.“, „Veröffentlichen nach kleinen Änderungen.“, „Veröffentlichen erst nach größeren Änderungen.“ oder „So nicht veröffentlichen.“

### C. Gesamtnote

Eine Note von 1 bis 10 mit Sicherheit, dazu die Note, die du als Testredakteur in einem Magazin in Prozent geben würdest (0 bis 100 %), und der vermutete Steam-Nutzerwert (zum Beispiel „sehr positiv, 85–90 %“).

### D. Spaß, einzeln bewertet

Tabelle mit den Spalten: Kennung, Kriterium, Note, Sicherheit, Begründung (2 bis 4 Sätze), Belegstellen.

| Kennung | Kriterium | Leitfrage |
| :--- | :--- | :--- |
| S01 | Einstieg | Packt der Prolog in den ersten 15 Minuten? Versteht man Ziel und Bedienung? |
| S02 | Erkunden | Macht es Lust, Räume abzusuchen und alles anzuklicken? Lohnt sich das Anklicken mit guten Texten? |
| S03 | Aha-Momente | Wie oft gibt es das Gefühl „ich habe es selbst gelöst“? Welche drei Rätsel sind die besten? |
| S04 | Fairness | Sind die Lösungen logisch und angedeutet? Welche Rätsel drohen „Alles mit allem kombinieren“ auszulösen? |
| S05 | Frust und Hilfe | Fängt das Hinweissystem Hänger ab, ohne den Spaß zu verderben? Gibt es Sackgassen oder Leerlauf? |
| S06 | Humor | Wie oft sitzt ein Witz? Nenne drei Zeilen, die zünden, und drei, die nicht zünden, mit ID. |
| S07 | Dialoge | Liest man die Gespräche gern, oder klickt man sie weg? Sind sie zu lang? |
| S08 | Figuren | Bleiben Max, Pixel, Opa und die Nebenfiguren hängen? Wer ist die stärkste, wer die schwächste Figur? |
| S09 | Abwechslung | Hat jede Welt eigene Ideen, Regeln und Rätselsorten? Stärkste und schwächste Welt mit Grund. |
| S10 | Minispiele | Lockern sie auf oder stören sie? |
| S11 | Tempo | Wo zieht es sich, wo geht es zu schnell? Nenne Abschnitte. |
| S12 | Geschichte und Finale | Trägt der rote Faden über vier Welten? Lohnt sich das Finale? Ist Max' Entwicklung spürbar? |
| S13 | Belohnung | Gibt es genug Fortschrittsgefühl (neue Räume, Gegenstände, Pointen, Errungenschaften)? |
| S14 | Atmosphäre und Optik | Nur nach den Bildern: Wirkt es wie aus einem Guss, einladend, lesbar? |
| S15 | Wiederspielwert | Gibt es Gründe, es nochmal zu spielen oder weiterzuempfehlen? |

Danach eine Zeile **Spaß gesamt** (Note, Sicherheit, ein Satz), die nicht der Durchschnitt sein muss.

### E. Weitere Kriterien

Gleiche Tabelle wie in D.

| Kennung | Kriterium | Leitfrage |
| :--- | :--- | :--- |
| K01 | Hook | Versteht man das Spiel in einem Satz? Hebt es sich auf Steam von anderen Retro-Adventures ab? Formuliere den Hook in einem Satz so, wie du ihn verkaufen würdest. |
| K02 | Zielgruppe | Für wen ist es wirklich? Passt es zu Adventure-Fans zwischen 25 und 45 und zu Jugendlichen ab 12 zugleich? Wer wird enttäuscht sein? |
| K03 | Altersfreigabe | Ist USK 6 / PEGI 7 realistisch? Nenne Stellen, die das gefährden könnten. |
| K04 | Umfang | Passt der Umfang zum Genre? Wie lang wird ein durchschnittlicher Spieler wirklich brauchen (Schätzung in Stunden)? |
| K05 | Rätseldesign | Schwierigkeitskurve, Vielfalt, Verknüpfung mit der Geschichte. |
| K06 | Bedienung und Oberfläche | Nach Bildern und Beschreibung: zeitgemäß, verständlich, Steam-Deck-tauglich? |
| K07 | Barrierefreiheit | Reichen die Optionen? Was fehlt, das Kritiker oder Spieler erwarten? |
| K08 | Anspielungen und Rechte | Funktioniert der Witz auch ohne Kenntnis der Vorlagen? Siehst du Namen, Figuren oder Bilder, die zu nah an geschützten Vorlagen liegen? |
| K09 | Internationaler Markt | Funktioniert der Humor auch für Englischsprachige, oder ist er sehr deutsch? (Die englische Fassung liegt nicht bei; urteile nach Inhalt, nicht nach Übersetzung.) |
| K10 | Streamer- und Videotauglichkeit | Gibt es Momente, die man zeigen, schneiden, teilen will? |
| K11 | Demo | Taugt Prolog plus Welt 1 als Demo? Endet sie an einer Stelle, die Lust auf mehr macht? |
| K12 | KI-Einsatz | Grafik, Stimmen und Teile der Produktion sind KI-gestützt und werden auf Steam offengelegt. Sieht man das auf den Bildern? Wie groß ist das Risiko negativer Reaktionen in dieser Zielgruppe? |

### F. Verkaufbarkeit

1. **Einschätzung** in höchstens 6 Sätzen: Kann das Spiel sich auf Steam verkaufen, und warum (nicht)?
2. **Vergleichstitel:** 5 bis 8 Spiele, die Käufer daneben sehen würden, als Tabelle: Titel, Jahr, Preis zum Start (wenn bekannt), was ähnlich ist, worin Couch Quest besser oder schlechter ist. Nenne nur Spiele, die es wirklich gibt; wenn du dir bei einer Zahl nicht sicher bist, schreib „unsicher“.
3. **Absatzschätzung** für die ersten 12 Monate als Spanne in drei Fällen (schwach, mittel, stark), mit der Annahme, auf der jede Zahl beruht (zum Beispiel Wunschlisten zum Start, Umrechnung Wunschliste zu Kauf, Rezensionen mal Faktor). Kennzeichne das als Schätzung.
4. **Note Verkaufbarkeit** von 1 bis 10 mit Sicherheit.

### G. Angemessener Preis

1. **Preisempfehlung zum Start** in Euro als ein Betrag mit Steam-üblicher Endung (zum Beispiel 14,99 €), dazu die Spanne, die du noch vertretbar findest.
2. **Startrabatt** in Prozent und **Demo** (ja oder nein) mit je einem Satz.
3. **Begründung** in 3 bis 6 Sätzen: Umfang, Aufmachung, Vergleichstitel, Zielgruppe.
4. **Preis nach 12 Monaten** (regulär und im ersten großen Sale).

### H. Stärken und Schwächen

- **Stärken** St1 bis St5, je ein Satz und eine Belegstelle.
- **Schwächen** Sw1 bis Sw8, sortiert nach Schaden für den Erfolg, je mit Belegstelle.

### I. Risiken

Die 5 größten Risiken für den Erfolg als Tabelle: Kennung R1 bis R5, Risiko, Wahrscheinlichkeit (hoch, mittel, niedrig), Folge, Gegenmaßnahme.

### J. Änderungsvorschläge

Höchstens 12, sortiert nach Wirkung, als Tabelle: Kennung V01 bis V12, Vorschlag, betroffene Stelle (ID, Rätsel, Raum oder „Steam-Seite“), Wirkung (hoch, mittel, niedrig), Aufwand (klein, mittel, groß), braucht neue Sprachaufnahmen (ja, nein).

### K. Was weg kann

Szenen, Figuren, Gags oder Rätsel, die du streichen oder kürzen würdest, mit ID und Grund. „Nichts“ ist eine erlaubte Antwort.

### L. Drei Steam-Rezensionen

Schreib drei kurze, glaubwürdige Steam-Rezensionen (je 60 bis 100 Wörter, mit Daumen hoch oder runter und Spielzeit) aus der Sicht von:

1. einer Adventure-Veteranin, 38, die Monkey Island und Deponia gespielt hat,
2. einem 14-Jährigen, der das Spiel geschenkt bekommen hat,
3. einem englischsprachigen Spieler, der es im Sale gekauft hat.

### M. Fragen für einen Fremdtest

8 bis 10 Fragen, die nur ein Test mit echten Spielern klären kann.

### N. Zusammenfassung zum Vergleichen

Zum Schluss genau ein Codeblock im CSV-Format mit Kopfzeile `kennung;note;sicherheit;kurzbegruendung`, eine Zeile für GESAMT, S01 bis S15, SPASS, K01 bis K12 und VERKAUF, dazu die Zeilen `PREIS;<Betrag>;;<Spanne>`, `RABATT;<Prozent>;;`, `URTEIL;;;<der Satz aus B>` und `MAGAZIN;<Prozent>;;`. Semikolon als Trenner, keine Semikolons im Text.
