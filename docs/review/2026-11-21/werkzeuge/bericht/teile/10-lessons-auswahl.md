## Auswahl: zwölf Regeln, die dieses Review nahelegt

1. **Eine Figur wird nie mit `position =` hingestellt.** Immer über eine Funktion, die Popochius gepufferte Position mit abgleicht. Dazu ein Prüflauf ohne Testmodus, der nach jeder Szene Figuren außerhalb der Raumbreite meldet. (M-01)
2. **Alles, was man im Raum sieht, hängt an gespeicherten Schaltern**, nie an Merkmalen der Engine, die das Laden nicht überleben. (R5-P-01, R5-P-19)
3. **Zwei Lade-Proben je Abschnitt:** speichern, Programm neu starten, laden; und in laufender Sitzung einen älteren Stand laden. Verglichen wird der Raum (sichtbare Objekte, Figurenplätze, Gesprächsoptionen), nicht nur der Zustand. (M-02)
4. **Kein Autospeicher zwischen einem gelösten Rätsel und der Szene, die daraus folgt.** Schluss-Szenen hängen am Zustand und starten nach dem Laden neu. (R5-W3-22)
5. **Ein Durchspieltest muss klicken.** Tests im Testmodus prüfen Regeln, nicht das Spiel. Je Abschnitt ein Lösungsweg mit echten Eingaben, gepflegt wie Code. (WF-02)
6. **Auswahlmenüs für Rätsel mischen** und benutzte Zeilen entfernen; die Lösung darf nie „von oben nach unten“ sein. (M-03)
7. **Jede Enthüllung bekommt einen Schalter.** Optionen, Figurenwechsel und Zurufe, die sie voraussetzen, hängen daran. (R5-P-10, R5-W3-19, ND-D-02)
8. **Szenen in Tempo 1 und Lesetempo messen und ansehen.** Ab 60 s mindestens ein Ortswechsel einer Figur, ab 120 s kürzen oder mit einem Klick teilen. (M-04)
9. **Ein Satz, der eine Bildänderung behauptet, legt sofort eine Shot-ID oder eine Bewegung an.** Regieanweisungen im Erzählertext zählen dazu. (M-05, R5-P-24, R5-W4-14)
10. **Feste Standpunkte.** Je ansprechbarer Figur ein Gehe-Punkt mit Abstand und Blickrichtung; „Gegenstand auf Figur“ läuft denselben Weg wie das Ansprechen. (M-06, M-07)
11. **Ersatzzeilen zählen.** Ein Abtast-Lauf je Raum und Zustand; Rätselobjekte, Figuren und gesperrte Türen dürfen nie in den Ersatzpool fallen. (M-08)
12. **Review in Wellen von höchstens sechs Prüfern, jeder mit eigener Notiz, die nach jedem Abschnitt gesichert wird.** Kontrollpunkte und Lösungswege gehören ins Repo, nicht auf einen Rechner. (WF-01, WF-19)

Zwei Stellen im bestehenden Dokument sind überholt: „Meshy riggt keine Vierbeiner“ (R5-EXT-03) und Blender als „muss auf dem PC laufen“ für das Auslesen der Winkel (Kapitel Externe Quellen, Abschnitt 5).
