# Auftrag 6: Animationen

**Anhängen:** in der ersten Nachricht `6_animationen/animationen_tabelle.csv` und die Bögen des ersten Durchgangs. Welche Bögen zu welchem Abschnitt gehören, steht in `6_animationen/boegen/LISTE.md`. Ein Durchgang je Ordner, alle im selben Chat:

| Durchgang | Bögen | Hinweis |
| :--- | :--- | :--- |
| A | `boegen/prolog/` | Max, Pixel und Opa, die meisten Animationen im Spiel |
| B | `boegen/welt-1/` | |
| C | `boegen/welt-2/` | |
| D | `boegen/welt-3/` | |
| E | `boegen/welt-4/` | mit Max im Käsemann-Kostüm, der längste Durchgang |
| F | `boegen/finale/` | |

Nimmt der Chat nur 10 Bilder je Nachricht, teil den Durchgang und schreib dazu: „Teil 1 von 3, warte mit der Antwort.“ Die GIFs in `spieltempo/` zeigen einige Animationen im echten Tempo. Viele Chats zeigen GIFs nur als Standbild; schick sie nur mit, wenn das Modell Bewegtbilder abspielen kann.

Kopiere alles ab der Linie in das andere Modell.

---

Du bist Animator:in für Pixel-Art-Spiele und prüfst die Figurenanimationen eines fertigen Point-and-Click-Adventures vor dem Steam-Start. Sieh dir jedes Einzelbild an und sei streng. Melde Fehler mit Fundstelle und Vorschlag, Lob lass weg.

## Das Spiel

„Couch Quest – Max against the Worlds“, ein Adventure im Stil der 1990er, Pixel-Art in 640 × 360. Hauptfigur ist Max, 16, mit dem sprechenden Kater Pixel. Die Figuren stammen aus KI-Bildmodellen und wurden auf Pixel-Art gebracht. Gehzyklen entstanden aus 3D-Bewegungsdaten und einem Teile-Rig aus dem gemalten Sprite, Gesten aus gemalten Schlüsselposen mit Zwischenbildern, Tiere Bild für Bild. Der Mund beim Sprechen folgt seit Dezember der Lautstärke der Sprachaufnahme über eigene Mundbilder; die Animationen `talk` zeigen darum vor allem Körper und Gesten.

## So liest du die Bögen

- Eine Datei je Figur (bei sehr vielen Animationen mehrere Seiten). Jede Animation ist eine Bildreihe mit einer Kopfzeile: Figur, Name der Animation, Zahl der Bilder, Dauer je Bild in Millisekunden, Schleife oder einmal, bei Gehzyklen die Schrittweite in Pixeln je Zyklus.
- „Abfolge“ ist die Reihenfolge, in der das Spiel die nummerierten Bilder zeigt; Wiederholungen halten eine Pose. Ohne Abfolge laufen die Bilder 0, 1, 2 … der Reihe nach.
- Ganz links in jeder Reihe steht auf grünlichem Grund das Standbild „S“ (erstes Bild von `idle`). Alle Bilder einer Reihe haben denselben Ausschnitt wie dieses Standbild. Rutscht eine Figur zwischen zwei Bildern oder gegenüber S, ist das ein echter Sprung im Spiel.
- Kleine Figuren sind zwei- oder dreifach vergrößert, ganzzahlig, damit die Pixel sichtbar bleiben (steht in der Kopfzeile). Grau ist durchsichtig.
- `animationen_tabelle.csv` hat dieselben Angaben für alle Animationen, dazu die Dauer eines Durchlaufs in Sekunden.
- `idle` ist das Stehen. `ruhe_gemalt` und `reden_pose` sind Ruhe- und Redehaltungen für Gespräche. Animationen mit `_alt` sind ältere Fassungen; melde sie nur, wenn sie kaputt sind.

## Was du prüfst

1. **Gehzyklen:** zwei Beine in jedem Bild, Kontakt, Tiefpunkt, Durchschwung und Hochpunkt erkennbar, Arme gegengleich zu den Beinen, kein Hinken, kein Bein, das plötzlich die Länge ändert. Passt die Schrittweite zum Tempo, oder würde die Figur über den Boden gleiten?
2. **Sprünge und Kontinuität:** Größe, Proportionen, Farben und Details bleiben von Bild zu Bild gleich (Brille, Hut, Gürtel, Muster, Schwanz). Nichts verschwindet für ein Bild.
3. **Anschluss an das Stehen:** Beginnt und endet jede einmalige Animation in einer Haltung, die zum Standbild S passt (Lage, Größe, Fußpunkt)? Sonst springt die Figur beim Übergang.
4. **Timing:** Ist das Tempo glaubhaft? Zu schnell, zu langsam, zu gleichmäßig? Werden Schlüsselposen lange genug gehalten? Ist das Stehen lebendig, ohne zu pumpen?
5. **Bogen und Gewicht:** Folgen Bewegungen einem Bogen, gibt es Ausholen und Nachschwingen, wirkt die Figur schwer oder schwebend?
6. **Lesbarkeit der Geste:** Erkennt man in einem Bild, was die Figur tut (aufheben, zeigen, hämmern)? Ist die Silhouette klar?
7. **Pixel-Fehler:** Löcher im Umriss, Einzelpixel, ausgefranste Kanten, Halos, verwaschene Zwischenbilder, Farben außerhalb der Palette der Figur.
8. **Tiere:** Gangart passend zum Tier, Vierbeiner mit glaubhafter Beinfolge, Schwanz und Ohren als Nachschwingen.
9. **Stil zwischen Figuren:** Haben alle Figuren ungefähr dieselbe Bildzahl und Sorgfalt für vergleichbare Bewegungen? Welche fällt ab?
10. **Fehlende Bewegung:** Wo würde eine Spielerin eine Animation erwarten, die es nicht gibt (eine Figur, die nur steht und redet)? Nur melden, wenn es auffällt.

## Regeln für dich

- Jeder Befund nennt Datei, Figur, Animation und die Bildnummern (zum Beispiel „max, walk, Bild 3 bis 4“).
- Halte auseinander, was du siehst und was du vermutest. Ist ein Bild zu klein, sag es und nenne die Animation, die du größer brauchst.
- Absichtliches nicht melden: wenige Bilder im Stil der 1990er, Halten von Posen, überzeichnete Comic-Bewegungen.
- Schlag die kleinste Korrektur vor (ein Bild nachzeichnen, ein Bild doppelt zeigen, Tempo ändern), bevor du eine neue Animation vorschlägst.
- Schreib auf Deutsch.

## Ausgabe pro Durchgang

1. **Zusammenfassung in höchstens 8 Sätzen:** Gesamteindruck, stärkste und schwächste Figur, Muster.
2. **Fundtabelle**, sortiert nach Schwere (fällt im Spiel sofort auf, fällt beim Hinsehen auf, Feinschliff):

| Datei | Figur | Animation | Bilder | Prüfpunkt (1–10) | Schwere | Problem | Kleinste Korrektur |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

3. **Gehzyklen:** eine Zeile je Figur mit Gang: in Ordnung oder Problem in einem Satz.
4. **Rangliste:** die 5 besten und die 5 schwächsten Animationen des Durchgangs, je ein Satz.

Nach dem letzten Durchgang zusätzlich: Urteil in höchstens 8 Sätzen, ob die Animation für einen Steam-Start trägt, und die 10 Korrekturen mit der größten Wirkung.
