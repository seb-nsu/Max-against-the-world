# Hinweise für Claude

Couch Quest ist ein Godot-4-Point-and-Click-Adventure (Popochiu, Pixel-Art 640×360). Antworten auf Deutsch, schlicht und praxisnah.

## Vor jeder Arbeit lesen

- `docs/lessons-learned.md`: was funktioniert hat, wo es mehrere Runden gebraucht hat, Kosten, Thread-Aufteilung. Bei Grafik, Animation oder Einbau zuerst dort nachsehen.
- `docs/quellen.md`: externe Quellen (zum Beispiel Slynyrd zu Animation) mit dem, was wir daraus übernommen haben. Neue hilfreiche Links dort eintragen.
- `docs/00-aufbau.md`: welche Datei welche Information besitzt.
- `docs/grafik/00-stil-und-werkzeuge.md`: Stil, Prompt-Bausteine, Werkzeuge.
- `docs/entscheidungen.md` und `docs/offene-punkte.md`.

## Feste Regeln (Kurzfassung)

- Eine Gesamtliste aller Shot-IDs je Abschnitt führen und nach jeder Runde nachführen, statt mehrerer Offen-Listen.
- Läufe von Menschen: Meshy-Clip plus Teile-Rig aus dem gemalten Sprite, 8 Bilder, automatische Prüfung (zwei Beine, keine Löcher). Nie direkt aus Gemini.
- Posenbögen: höchstens vier Posen, eigene Spalten mit Abstand, Konzeptblatt als Vorlage, Magenta-Hintergrund, den Kater „the tomcat“ nennen.
- Varianten im selben Gemini-Chat aus dem Grundbild, beim Einbau nur die geänderte Stelle einsetzen. Breite Räume als ein Panorama.
- Vor dem Zeigen: gegen Stand-Sprite und im Raum mit allen Figuren prüfen, Einzelbilder vergrößert, GIF in Spieltempo.
- Kosten vorher mit realem Stückpreis nennen, bei 70 % der Grenze melden. Freigaben für die PC-Sitzung als wörtlichen Satz erbitten.
- Erzeugte Dateien (`docs/grafik/fertige-prompts/`, `game/daten/`) nie von Hand bearbeiten, sondern neu erzeugen.
- Vor jedem Commit `python3 tools/alles_pruefen.py` (dieselben Prüfungen wie die CI; mit `--erzeugen` werden erzeugte Dateien vorher neu geschrieben). Screenshot-Referenzen nur unter Linux aufnehmen. Vor dem Push pullen. PRs mit großen Quellbögen per Squash mergen.
- Ablage (seit 5. Dezember 2026): Vorschauen im Projektordner nur in einem Unterordner je Aufgabe, nie lose; Git-Bundles nach dem Einspielen löschen. Auf dem PC Hilfsskripte, Logs und Proben nie lose nach `Spiele-Basis\projekte` oder in den Repo-Wurzelordner; Gemini-Ausgaben aus `eingang\gemini` nach `assets\max\generiert\gemini\welt-N` einsortieren. `Spiele-Basis\werkzeuge` und Werkzeugtests sind allgemein, nicht Max: nicht anfassen. Am Ende jedes Threads die eigenen Reste aufräumen.
- Tests: `python3 tools/godot_tests.py` (Godot, wie die CI) und `tools/klick_durchspiel.py`; Übersicht in `docs/entwicklerwerkzeuge.md`.
- Im lokalen Klon `E:\Claude\Spiele-Basis\projekte\max-against-the-world` nichts verwerfen oder zurücksetzen, ohne vorher `git status` anzusehen.

## Ablage auf dem Spiele-PC (seit 4. Dezember 2026)

- Repo: `E:\Claude\Spiele-Basis\projekte\max-against-the-world`. Godot: `E:\Claude\Spiele-Basis\werkzeuge\godot\4.7.2-stable\` (Version in `.godot-version`).
- Grafik-Quellen, KI-Rohbilder, Konzepte: `E:\Claude\Spiele-Basis\assets\max\` mit `quelle\` (Bögen, 3D, Aseprite), `generiert\gemini\welt-N\` (Rohbilder), `referenzen\` (Konzepte, Review-Belege). Skripte finden den Ordner über `tools/pfade.py` (Umgebungsvariable `CQ_ASSETS`). Ins Repo kommt nur, was das Spiel lädt.
- Alte Stände: `E:\Claude\Spiele-Basis\archiv\max\` (Übersicht in `LIESMICH.md` dort; neue Ablagen nur in einen Unterordner: `docs-alt`, `grafik-alt`, `protokolle`, `claude-arbeit`). Struktur von `Spiele-Basis` und `werkzeuge` nicht ändern.
- KI-Protokoll: `docs/ki-protokoll.csv` (`tools/ki_protokoll.py`). Gemini-Bilder über den gemeinsamen MCP-Server `gemini-bild` aus `werkzeuge`.

Neue Erkenntnisse kommen nach `docs/lessons-learned.md`, nicht hierher.
