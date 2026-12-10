# Couch Quest – Max against the worlds

**[Im Browser spielen](https://seb-nsu.github.io/Max-against-the-world/)**: ohne Installation, aktueller Stand von `main`.

2D-Point-and-Click-Adventure mit **Max**, einem 16-jährigen Couch-Potato, und **Pixel**, dem sprechenden Kater seines Opas. Über Opas Röhrenfernseher „Zapp-O-Mat 3000“ reisen die beiden durch vier Welten – Fantasy, Antike, Zukunft und eine Fernsehwelt –, um vier legendäre Gegenstände zu holen. Am Ende stellt sich heraus, wofür Opa sie wirklich braucht.

**Technik:** Godot 4 mit Popochiu, Pixel-Art in 640×360; Hintergründe mit Gemini und `tools/pixelieren.py`, Figuren, Posen und Gegenstände mit Gemini (auch über Meshy), Gänge von Menschen aus Meshy-Bewegungen mit dem Teile-Rig (`tools/lauf_rig/`), Nacharbeit in Aseprite; Stimmen aller Figuren mit Fish Audio (Drama 3), Musik, Lieder und Geräusche mit ACE-Step 1.5. Welches KI-Werkzeug wofür eingesetzt wurde, steht in [licenses/ki-werkzeuge.txt](licenses/ki-werkzeuge.txt). Spielversion 0.9.0.

## Spielen

Im Browser unter https://seb-nsu.github.io/Max-against-the-world/ oder in Godot (Anleitung in [game/README.md](game/README.md)). Bei einem neuen Spiel zeigt eine Tafel nach dem Einstieg die Steuerung noch einmal.

| Maus und Tastatur | Wirkung |
| --- | --- |
| Linksklick | Gehen, benutzen, nehmen, reden; Text weiter |
| Rechtsklick | Ansehen |
| Doppelklick auf einen Ausgang | Sofort in den nächsten Raum |
| Gegenstand oben anklicken, dann das Ziel | Benutzen mit oder kombinieren; Rechtsklick legt ihn zurück |
| Pixel-Feld links in der Inventarleiste (ab Welt 1) | Wie einen Gegenstand auf ein Ziel ziehen: Pixel schnuppert oder redet dort |
| Tab oder Klick aufs Porträt | Zwischen Max und Pixel wechseln (ab der Taverne in Welt 1) |
| Shift halten | Alle Hotspots zeigen |
| Pfote oben rechts | Hilfe, wenn man nicht weiterkommt |
| Leertaste, Eingabetaste | Text weiter |
| Esc | Pausemenü, Zwischensequenz überspringen |
| F6 / F9 | Schnellspeichern / Schnellladen |

| Gamepad, Steam Deck | Wirkung |
| --- | --- |
| Linker Stick | Zeiger bewegen, rastet auf Hotspots ein |
| Steuerkreuz | Zum nächsten Hotspot springen |
| A / B | Benutzen / Ansehen, Gegenstand zurücklegen |
| X | Hotspots zeigen |
| Y | Hilfe-Pfote |
| LB / RB | Figur wechseln / in die Inventarleiste und zurück |
| Start | Pausemenü, Zwischensequenz überspringen |

Tasten lassen sich in den Optionen (Reiter Steuerung) umlegen.

## Inhalt

Jede Information hat genau einen Besitzer; welche Datei was besitzt, steht in [docs/00-aufbau.md](docs/00-aufbau.md). Dieses Repo ist die Hauptfassung, das Online-Dokument ist seit 9. November 2026 eingefroren.

| Ordner / Datei | Inhalt |
| --- | --- |
| [docs/00-aufbau.md](docs/00-aufbau.md) | Wer besitzt welche Information, Regeln für Änderungen |
| [docs/01-konzept.md](docs/01-konzept.md) | Geschichte, Ton, Figuren, Welt-Ideen, Finale als Erzählung, Rechtscheck |
| [docs/welten/](docs/welten/) | Welt-Tabellen (YAML): Räume, Wege, Gegenstände, Figuren, Rätsel-Abhängigkeiten |
| [docs/raetsel/](docs/raetsel/) | Rätsel-Abläufe, Lösungen, Fehlversuche, Hinweise; [Abhängigkeitsdiagramme](docs/raetsel/abhaengigkeiten.md) |
| [docs/skript/](docs/skript/) | Dialog-Skripte für Prolog, Welt 1 bis 4, Zwischenspiele und Finale |
| [docs/grafik/](docs/grafik/) | Stil, Steckbriefe Max und Pixel, Szenen-, Figuren- und Gegenstands-Prompts je Welt |
| [docs/grafik/status-alle-shots.md](docs/grafik/status-alle-shots.md) | Gesamtliste aller Shot-IDs mit Stand (im Spiel, offen, zurückgestellt) |
| [docs/anspielungsregister.md](docs/anspielungsregister.md) | Fundstellen der Anspielungen im Skript mit Prüfbedarf |
| [docs/04-audio.md](docs/04-audio.md) | Musik, Geräusche, Stimmen mit Prompts; Stimmen, Betonung und Vertonungsliste in [docs/audio/](docs/audio/) |
| [docs/05-spielsysteme.md](docs/05-spielsysteme.md) | Dialogsystem, Schrift, UI, Hinweissystem, Speichern, ID-Schemata |
| [docs/03-produktion.md](docs/03-produktion.md) | Technik, Werkzeuge, Kosten, Meilensteine, Recht und Markt |
| [docs/steam-seite.md](docs/steam-seite.md) | Alles für Steam-Seite und Steamworks: KI-Offenlegung, Markt, Tags, Errungenschaften, Termine |
| [docs/entscheidungen.md](docs/entscheidungen.md) | Alle geltenden Entscheidungen mit Begründung |
| [docs/offene-punkte.md](docs/offene-punkte.md) | Alles, was noch offen ist |
| [docs/entwicklerwerkzeuge.md](docs/entwicklerwerkzeuge.md) | Entwicklerwerkzeuge, Tests (was läuft wo), MCP-Server am PC |
| [docs/lessons-learned.md](docs/lessons-learned.md) | Was funktioniert hat, wo es mehrere Runden brauchte, Kosten; vor Grafik, Animation und Einbau lesen |
| [docs/quellen.md](docs/quellen.md) | Externe Quellen und was daraus übernommen wurde |
| [docs/uebersetzung/](docs/uebersetzung/) | Englischer Wortlaut je Schlüssel, Menü- und Systemtexte |
| [docs/test/](docs/test/) | [Anleitung für den Test mit Fremden](docs/test/tester-anleitung.md), [Ablauf eines Playtests und Beobachtungsbogen](docs/test/beobachtungsbogen.md) |
| [docs/review/](docs/review/) | Review vom 21.11.2026 mit Bericht, Arbeitspaketen und Kontrollpunkten; ältere Reviews im Archiv ([LIESMICH](docs/review/LIESMICH.md)); Belege auf dem Spiele-PC ([LIESMICH](docs/review/LIESMICH.md)) |
| [licenses/](licenses/) | Lizenzen der Engine, Addons und Schriften, Hinweise zu KI-Werkzeugen; liegen auch neben dem Build |
| [game/](game/README.md) | Godot-Projekt (Popochiu): Räume, Figuren, Grafik, erzeugte Spieldaten |
| [tests/bildschirm/](tests/bildschirm/) | Screenshot-Referenzen für die Bildschirmtests (nur unter Linux aufnehmen) |
| [docs/grafik/konzepte/](docs/grafik/konzepte/) | Freigegebene Konzeptbilder (Vorlage für Prompts) |
| [grafik-werkzeuge.json](grafik-werkzeuge.json) | Projektdaten für die gemeinsamen Grafik-Werkzeuge in `Spiele-Basis\werkzeuge\grafik` (Vierbeiner, feste Schrittweiten, Lauf-Rig-Figuren) |

## Werkzeuge

- `python3 tools/alles_pruefen.py` vor jedem Commit: dieselben Prüfungen wie die CI, darunter `tools/pruefen.py` (Welt-Tabellen, Lösbarkeit, Skript-IDs, Sprecher, Stimmen, Musik). Mit `--erzeugen` werden erzeugte Dateien vorher neu geschrieben. Fehler werden behoben, Warnungen geprüft.
- `python3 tools/diagramme.py` erzeugt die Abhängigkeitsdiagramme aus den Welt-Tabellen neu.
- `python3 tools/skript_export.py` erzeugt die Godot-Übersetzungsdatei `game/lokalisierung/texte.csv` sowie `export/skript-voll.csv` und `export/audio-zeilen.csv`.
- `python3 tools/spieldaten.py` erzeugt `game/daten/` (Welt-Tabellen als JSON, Hinweis-Dateien der Hilfe-Pfote).
- Frischer Checkout: Der allererste Godot-Import (`godot --headless --path game --import`) meldet „Failed to create an autoload … not compiling“ und fehlende Übersetzungsdateien. Das ist harmlos; ab dem zweiten Start ist die Ausgabe sauber.
- `python3 tools/godot_tests.py` führt alle Godot-Tests der CI aus (Gruppen `schnell`, `welten`, `echt`; einzelne Tests mit `--nur`). Übersicht aller Testarten: [docs/entwicklerwerkzeuge.md](docs/entwicklerwerkzeuge.md#tests-was-läuft-wo).
- `python3 tools/klick_durchspiel.py` spielt mit echten Klicks durch (nachts auch in GitHub Actions).
- `python3 tools/ki_protokoll.py summe` zeigt die KI-Kosten je Freigabe und meldet ab 70 % der Grenze.
- GitHub Actions: `pruefen.yml` bei jedem PR und Push auf main (Pflicht-Checks `dokumente`, `godot`, `bildschirm`), `durchspielen.yml` nachts, `web.yml` nach grünem main, `testbuild.yml` von Hand.
- Gemini-Bilder entstehen über den gemeinsamen MCP-Server `gemini-bild` in `E:\Claude\Spiele-Basis\werkzeuge`; er protokolliert jeden Aufruf.
- `python3 tools/export.py [Ordner]` fasst alles in sieben Dateien zusammen (Konzept, Grafik, Rätsel, Skript, Audio, Produktion, offene Punkte), Standardordner `export/`.

Gutachten und Umsetzungsberichte bis Commit 7fea2a1 stehen nur in der Git-Historie; das Review vom 21.11. liegt unter `docs/review/`, ältere Reviews (13. bis 20.11.) seit 4.12. in der Git-Historie und auf dem Spiele-PC unter `E:\Claude\Spiele-Basis\archiv\max\docs-alt`.
