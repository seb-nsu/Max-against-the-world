## Einordnung

Sebastians Nachträge zum Auftrag: Animationen gegen externe Quellen prüfen (Aseprite-Community, itch.io kostenlos und kostenpflichtig, OpenGameArt, Meshy-Bibliothek), Synfig Studio und ozz-animation als Werkzeuge bewerten, für die Lippensynchronisierung klären, ob Audio2Face nötig ist, und ACE-Step 1.5 für die Musik einschätzen. Gekauft und installiert wurde nichts; alle Angaben stammen von den verlinkten Seiten, abgerufen am 25.11. und 2.12.2026.

| Frage | Antwort | Kosten | Wo |
| --- | --- | --- | --- |
| Bessere Animationen aus fertigen Paketen? | Nein. Fertige Sprites sind 20 bis 64 px hoch, die gemalten Figuren 100 bis 290 px; sie passen weder in Größe noch im Stil. Nützlich sind zwei, drei Effekt-Pakete und Lernquellen. | 0 € bis etwa 12 € | Abschnitt 1 |
| Meshy-Bibliothek? | **Ja, der wichtigste Fund.** 779 Clips, darunter 127 für Vierbeiner. Damit geht der bewährte Weg „Clip als Winkelquelle plus Teile-Rig“ auch für Pixel und die Ziegen. Die Lessons Learned sagen noch „Meshy riggt keine Vierbeiner“ (R5-EXT-03). | Credits für einen Versuch | Abschnitt 1.1 |
| Lizenzen bei itch.io? | Fast alle Kaufpakete verbieten die Weitergabe; das Repo ist öffentlich. Vor dem ersten Kauf braucht es eine Regel, wo solche Dateien liegen (R5-EXT-07). | – | Abschnitt 1.6 |
| Synfig Studio? | Nein für Sprites. Das eigene Teile-Rig in Python macht dasselbe pixelgenau und wiederholbar. | – | Abschnitt 2 |
| Audio2Face für die Lippen? | Nein. Es ist für 3D-Gesichter gebaut und läuft auf der vorhandenen Grafikkarte nicht. Der Mund der Figuren ist 2 × 2 Pixel groß; dafür reicht eine vorab berechnete Lautstärke-Kurve je Aufnahme. Vorher zwei Fehler beheben: Der Mund richtet sich nie nach der Länge der Aufnahme (R5-EXT-01) und steht bei „Untertitel aus“ still (R5-EXT-02). | 0 €, 6 bis 10 Stunden | Abschnitt 3 |
| ACE-Step 1.5 für Musik? | Einen kleinen Versuch wert, mit zwei Stücken. Es gibt keine Schleifen-Funktion, und der Leitmotiv-Plan über Referenz-Audio geht so nicht auf (R5-EXT-05). Lizenz ist MIT, der Audio-Plan nennt Apache-2.0 (R5-EXT-04). | 0 € | Abschnitt 4 |
| ozz-animation? | Nein. Laufzeit-Bibliothek für 3D-Skelette in C++, ohne Editor; eine Godot-Anbindung wurde nicht gefunden (nicht abschließend geprüft). Mitgenommen: Schrittweite aus dem Clip lesen und das Lauftempo daraus ableiten; die freie Quaternius-Bibliothek als zweite Winkelquelle für Menschen. | 0 € | Abschnitt 5 |
