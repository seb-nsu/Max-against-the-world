# Aufbau der Dokumente: wer besitzt welche Information

Angelegt am 9. November 2026, zuletzt geprüft am 6. Dezember 2026. Seit 9. November ist dieses Repo die Hauptfassung. Das Online-Dokument ist eingefroren und dient nur noch zum Lesen; Änderungen passieren hier und laufen durch die Prüfung (`tools/alles_pruefen.py`, darin `tools/pruefen.py`).

Jede Information hat genau einen Besitzer. Andere Dateien dürfen sie nennen, aber nur so, wie der Besitzer sie festlegt; bei einem Widerspruch gilt der Besitzer, und der Fehler wird in der anderen Datei korrigiert.

| Information | Besitzer | Andere Dateien |
| --- | --- | --- |
| Geschichte, Ton, Figurencharakter, Welt-Idee, Running Gags, Finale-Ablauf als Erzählung, Rechtscheck der Namen | `01-konzept.md` | verweisen nur |
| Fundstellen der Anspielungen im Skript, Zugänglichkeit, Prüfbedarf je Stelle | `anspielungsregister.md` | Konzept verweist darauf; Entscheidungen zu Namen bleiben im Konzept |
| Räume, Wege und Ausgänge, Raumgröße | `welten/<welt>.yaml` | Rätsel beschreibt, Grafik zeichnet, Skript nutzt den Raum-Code |
| Gegenstände: Name, Fundort, Zustände, Herkunft, Verwendung, Mitnahme in andere Welten | `welten/<welt>.yaml` | Rätsel erklärt, Grafik zeichnet jeden Zustand, Skript kommentiert |
| Figuren: Name, Sprecherkürzel, Raum, Größe in Pixeln | `welten/<welt>.yaml` | Grafik beschreibt das Aussehen, Skript nutzt das Kürzel, Audio die Stimme |
| Rätsel: Nummer, Raum, benötigt, ergibt, Schalter | `welten/<welt>.yaml` | Rätsel-Datei beschreibt Ablauf, Lösung und Hinweise |
| Rätsel-Ablauf, Lösungen, Fehlversuche, Hinweisstufen | `raetsel/<welt>.md` (Prolog in `prolog-und-welt-1.md`, Zwischenspiele und Finale in `finale.md`) | Skript enthält den Wortlaut |
| Wortlaut aller Zeilen, Zeilen-IDs, Regie | `skript/<welt>.md` | – |
| Englischer Wortlaut je Schlüssel; Menü- und Systemtexte (de, en) | `uebersetzung/en.csv`, `uebersetzung/ui.csv` | – |
| Spieldaten für Godot (`game/daten/`, `game/lokalisierung/texte.csv`) | werden erzeugt (`tools/spieldaten.py`, `tools/skript_export.py`), nie von Hand bearbeitet | – |
| Aussehen, Prompts, Zustandsbilder, Animationen | `grafik/*.md` | – |
| Musik, Geräusche, Stimmen (Prompts, Varianten) | `04-audio.md` | – |
| Gewählte Stimmen, Sprechanweisungen je Zeile, Stand der Aufnahmen | `audio/stimmen.yaml`, `audio/betonung/*.csv`, `audio/vertont.csv` (entsteht mit der ersten Aufnahme) | `tools/vertonung.py` liest und schreibt sie |
| Dialogsystem, Schrift, UI, Hinweissystem, Speichern, ID-Schemata | `05-spielsysteme.md` | – |
| Technik, Werkzeuge, Kosten, Meilensteine, Recht | `03-produktion.md` | – |
| Steam-Seite: KI-Offenlegung, Markt und Preis, Tags, Barrierefreiheits-Felder, Errungenschaften in Steamworks, Termine der Steam-Feste | `steam-seite.md` | Bedingungen der Errungenschaften in `05-spielsysteme.md` |
| Entwicklerwerkzeuge (gdtoolkit, GdUnit4, Aseprite Wizard, MCP am PC): was wo läuft, Einrichtung | `entwicklerwerkzeuge.md` | Einrichtung über `tools/einrichten.sh` und `tools/einrichten.ps1` |
| KI-Protokoll (jede Erzeugung mit Prompt, Kosten, Freigabe) und Kostenfreigaben | `ki-protokoll.csv` (seit 4. Dezember 2026 im Repo), geschrieben über `tools/ki_protokoll.py` und den MCP-Server `gemini-bild`; Freigaben im Wortlaut in `ki-freigaben.csv` | Regeln und Spalten in `03-produktion.md` |
| Stand jeder Shot-ID (Posen, Bewegungen, Effekte, lebendige Hintergründe) | `grafik/status-alle-shots.md` (die Zusammenfassung schreibt `tools/shot_status.py`, die CI prüft sie) | `offene-punkte.md` verweist nur |
| Erfahrungen aus der Arbeit (was funktioniert hat, Kosten, Thread-Aufteilung) | `lessons-learned.md` | `CLAUDE.md` nennt nur die festen Regeln |
| Externe Quellen und was daraus übernommen wurde | `quellen.md` | – |
| Prüfaufträge für externe KI-Modelle (Spiel, Rätsel, Skript, Sprache, Grafik, Animation) | `pruefpaket/` (Prompts und LIESMICH; das Paket mit Dateien und Bildern baut `tools/pruefpaket.py`); einzelne ältere Aufträge `lektorat-prompt.md`, `gesamtpruefung-prompt.md` | Ergebnisse bewertet Claude im Projekt, Umsetzung über `offene-punkte.md` |
| Gesamtbewertung durch externe KI-Modelle (Spaß, Verkaufbarkeit, Preis, Steam-Seite) | `bewertungspaket/` (zwei Prompts und LIESMICH; das Paket baut `tools/bewertungspaket.py`) | Antworten bewertet Claude im Projekt Fund für Fund |
| Reviews (Bericht, Arbeitspakete, Kontrollpunkte, Fernsteuerung) | `review/` (nur das Review vom 21. November 2026; ältere im Archiv, siehe `review/LIESMICH.md`) | Restpunkte stehen in `offene-punkte.md` |
| Entscheidungen mit Begründung (Kurzfassung) | `entscheidungen.md` | – |
| Was noch offen ist | `offene-punkte.md` | – |
| Ablauf eines Playtests, Beobachtungsbogen je Tester | `test/beobachtungsbogen.md` | Zielwerte aus `03-produktion.md`; Telemetrie-Format in `game/skripte/telemetrie.gd`, Auswertung `tools/telemetrie_auswertung.py` |

## Regeln für Änderungen

1. Erst den Besitzer ändern, dann die abhängigen Dateien.
2. Neue Räume, Gegenstände, Figuren oder Rätsel zuerst in die Welt-Tabelle (`welten/*.yaml`) eintragen.
3. Vor jedem Commit `python3 tools/alles_pruefen.py` laufen lassen (alle Prüfungen der CI, darunter `pruefen.py`). Fehler werden behoben, Warnungen geprüft.
4. Erledigtes wird nicht als Protokoll gesammelt; die Historie steht in Git. Offenes steht nur in `offene-punkte.md`.
