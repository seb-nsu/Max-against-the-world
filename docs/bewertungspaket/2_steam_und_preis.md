# Stufe 2: Abgleich mit Plan, Preis und Steam-Seite

**Erst schicken, wenn die Antwort auf Stufe 1 vollständig ist** (bis Abschnitt N mit dem CSV-Block). Im selben Chat. **Anhängen:** `stufe_2/11_steam_seite_und_markt.txt`. Kopiere alles ab der Linie in das Modell.

---

Danke. Jetzt bekommst du den Plan des Entwicklers: Steam-Seite mit Markt, Vergleichstiteln, geplantem Preis, Tags, Barrierefreiheits-Angaben, Errungenschaften, KI-Offenlegung und Store-Texten (Datei `11_steam_seite_und_markt.txt`).

Ändere deine Antwort auf Stufe 1 nicht nachträglich. Wenn du nach dem Lesen etwas anders siehst, sag es hier unter „Was ich jetzt anders sehe“. Für die Noten gilt dieselbe Skala wie in Stufe 1.

## Antwortformat (verbindlich)

### P. Preis im Vergleich

1. Geplant sind 17,99 € bzw. 17,99 $ zum Start, 10 bis 15 Prozent Startrabatt und eine kostenlose Demo. Dein blinder Preis aus Stufe 1: wie weit liegt er daneben, und warum?
2. Bleibst du bei deinem Preis? Nenne den Preis, den du jetzt empfiehlst, und den Grund in höchstens 4 Sätzen.
3. Stimmen die Marktzahlen und Vergleichstitel in der Datei? Markiere, was du für falsch, veraltet oder zu optimistisch hältst. Wenn du keine aktuellen Daten hast, sag das, statt Zahlen zu raten.

### Q. Steam-Seite

Tabelle mit Kennung, Kriterium, Note, Sicherheit, Begründung, Verbesserung:

| Kennung | Kriterium | Leitfrage |
| :--- | :--- | :--- |
| Q01 | Store-Kurztext | Versteht man in 300 Zeichen, was das Spiel ist und warum man es will? |
| Q02 | Tags | Stimmen die Tags mit dem Spiel überein? Welche fehlen, welche schaden? |
| Q03 | Zielgruppe und Positionierung | Passt die beschriebene Zielgruppe zu dem, was du in Stufe 1 gelesen hast? |
| Q04 | KI-Offenlegung | Ist der Text ehrlich, verständlich und klug formuliert? Wie wird die Zielgruppe reagieren? |
| Q05 | Barrierefreiheit und Funktionen | Sind die Angaben vollständig und glaubwürdig? |
| Q06 | Errungenschaften | Machen sie Lust, oder sind es nur Pflichtpunkte? |
| Q07 | Zeitplan | Ist der Plan (Steam Next Fest Juni 2027, Demo) sinnvoll? |

### R. Was ich jetzt anders sehe

Liste der Punkte aus Stufe 1, die du nach dem Plan anders bewertest, mit Kennung (zum Beispiel S12, K04, V03), alter Note, neuer Note und Grund. Wenn sich nichts ändert, schreib „nichts“.

### S. Drei wichtigste Schritte bis zum Start

Die drei Dinge, die der Entwickler vor dem Steam-Start am dringendsten tun sollte, sortiert, je mit Grund und Aufwand.

### T. Zusammenfassung zum Vergleichen

Ein Codeblock im CSV-Format mit Kopfzeile `kennung;note;sicherheit;kurzbegruendung` und den Zeilen Q01 bis Q07, `PREIS_NEU;<Betrag>;;<Grund>` und `ABWEICHUNG_PLAN;<Betrag minus 17,99>;;`. Semikolon als Trenner, keine Semikolons im Text.
