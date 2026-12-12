### Schlussurteil

Die Animationsbefunde erkennen grobe Bildfehler mehrheitlich zuverlässig, da 415 der 613 geprüften Zeilen sachlich zutreffen und nur 21 Befunde am Bild selbst falsch liegen. Die abgeleiteten Prioritäten und Korrekturen fallen deutlich schwächer aus, weil die Tabelle 198 Abweichungen enthält und beinahe pauschal den unrealistischen Aufwand S vergibt. Systematisch versagt die Vorprüfung bei der Engine-Logik und beim 1990er-Stil, sodass veraltete `_alt`-Dateien und gewollte 2-Bild-Gesten unnötig als Arbeitsaufträge landen. Zugleich rutschten gravierende Fehler wie Pixels hektischer Gang (825) und aktive Bildrisse in Gesprächsschleifen in zu niedrige Prioritäten, während 18 sofort auffallende Kontinuitätsfehler ganz fehlten. Mehrere Korrekturvorschläge hätten überdies neue Brüche erzeugt, weil sie feste Animationsketten oder den Anschluss an das Standbild ignorierten. Vor jeder Umsetzung sollte zudem im Projekt geprüft werden, welche der geerbten `max_kaesemann`-Reihen und ungenutzten Platzhalter im Spiel überhaupt aufgerufen werden. Werden die bereinigten Prio-A-Korrekturen samt den vier neuen Prio-A-Lücken aus Welt 1 umgesetzt, trägt die Animation die Steam-Demo sauber im Stil der 1990er. Für den vollständigen Steam-Start reicht die Qualität ebenfalls aus, sobald auch die bereinigten Prio-B-Fehler und die übrigen sofort auffallenden Lücken behoben sind, wobei der reale Zeitbedarf wegen zahlreicher M-Posten deutlich über den Angaben der Tabelle liegt.

### Zehn Korrekturen vor der Demo (Prolog und Welt 1)

1. **Nr. 825 (`pixel · walk`):** Bilddauer von 30 ms auf 50 bis 60 ms anheben und Laufgeschwindigkeit anpassen, damit der Hauptbegleiter ab dem Prolog nicht hektisch trippelt.
2. **Nr. 871 (`pixel · ruhe_gemalt`):** Längere Abfolge mit gehaltenen Bildern aus `pixel · idle` übernehmen, weil Pixel in Gesprächen sonst alle 0,64 s blinzelt.
3. **Nr. 815 (mit 801 und 845 bis 850, `opa_2.png`):** Abgelöste rote Schuhsohlen auf allen acht betroffenen Bildern von Opa in einem Durchgang schließen und den Störstrich in `fernbedienung_zielen` löschen.
4. **Nr. 813 und 814 (`pixel · aufwachen` und `hinlegen`):** Die gespiegelt genutzten fleckigen Übergangsbilder einmal sauber neu pixeln und in beiden Reihen einsetzen.
5. **Nr. 800 und 851 (`opa · suchen`):** Fehlendes Zwischenbild zwischen Stand und Haltung auf allen Vieren ergänzen sowie lose Pixelreste am unteren Rand von Bild 1 entfernen.
6. **Nr. 944 (`smaugi · kram_hergeben`):** Bilder 1 bis 5 um rund 20 px nach links auf S und Bild 0 ausrichten, damit der große Drache beim Abgeben nicht seitlich springt.
7. **Nr. 943 (`schmiede_ziege · gehen`):** Extrem überhöhte Schrittweite (`schritt_px = 160`) auf den realen Hufweg senken und die doppelte Streckung an der Schleifennaht bereinigen.
8. **Nr. 929 (`humbert · keller`):** Bild 4 mit der widersprüchlichen Rückenansicht und dem erneuten Griff zum abgestellten Krug aus der Abfolge streichen.
9. **Nr. 942 (`schmied · schweiss_abwischen`):** Gesamte Bilder 1 bis 6 um 3 bis 4 px nach unten auf die Standlinie von S und Bild 0 verschieben, statt nur Beine anzustückeln.
10. **Nr. 940 (`schmied · abschrecken`):** Den erst in Bild 1 aufploppenden Holzeimer gegen den Szenenhintergrund abgleichen und entweder in Bild 0 ergänzen oder aus 1 bis 5 entfernen.

### Zehn Korrekturen vor dem Release (Welt 2 bis Finale)

1. **Nr. 1258 (`max_kaesemann · gehen_hinten`, Welt 4):** Das fehlende weiße Cape in allen acht Bildern dieses Spieler-Gehzyklus mittig auf dem Rücken ergänzen.
2. **Nr. 1291 (mit 1292, `max_kaesemann`, Welt 4):** Schulterkragen und Schleife am Cape zwischen Standbild und Welt-4-Aktionsposen vereinheitlichen sowie in `maske_ab` Bild 1 eine Hand an die schwebende Stirnmaske zeichnen.
3. **Nr. 1199 (`kommissar · walk`, Welt 4):** Doppelte Schuhspitzen über alle acht Gehbilder freistellen, damit je Bein wieder genau ein Schuh sichtbar ist.
4. **Nr. 1196 (mit 1194, `gerd_glueck · praesentieren` u. a., Welt 4):** Das großflächig grau durchlöcherte Paillettenjackett in allen betroffenen Bildern violett hinterlegen.
5. **Nr. 1217 (mit 1298, `sitcom_vater · walk`, Welt 4):** Harte Querkante unter der Weste und doppelte Pantoffelreste in allen acht Gehbildern bereinigen.
6. **Nr. 1236 (`fledermann_kopfueber · reden_finger` und `laken_werfen`, Welt 4):** Geschrumpfte Körperhöhe und veränderte Gesichtsfarbe samt falscher Kopfrichtung in beiden Bild-1-Posen an Bild 0 angleichen.
7. **Nr. 1020 (mit 1005, `sobek_land · kriechen`, Welt 2):** Den 49-Pixel-Schwanzsprung an der Startnaht beheben und die fast gleichen Beinpaare in Bild 2 und 3 versetzen.
8. **Nr. 1060 (`faecherwedler_gelb · reden_pose`, Welt 2):** Den waagerechten grauen Gesichtsschnitt schließen, indem die fertigen Gestenbilder von `faecherwedler` übernommen und gelb umgefärbt werden.
9. **Nr. 1153 (analog 1154, `weinender_mann · talk`, Welt 3):** Den 29 Pixel langen Transparenzschnitt in der Jackenschulter schließen (ebenso den baugleichen 29-Pixel-Schulterriss bei `hausmeister_2` in Nr. 1154).
10. **Nr. 1348 (mit 1349, `modell_0815 · wischen`, Finale):** Den 25-Pixel-Positionssprung von Bild 0 samt zu engem Moppausschnitt korrigieren und die offene Klaue an den Stiel anlegen.