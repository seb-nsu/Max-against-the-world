# Prüfpaket „Couch Quest – Max against the Worlds“ für externe KI-Modelle

Stand: {{DATUM}}, Repo-Stand `main` (Commit {{COMMIT}}). Geprüft wird das Spiel selbst; Code und Werkzeuge liegen nicht bei. Das Paket ist mit `tools/pruefpaket.py` erzeugt; die Prompts stehen im Repo unter `docs/pruefpaket/`.

## So benutzt du es

1. Öffne einen neuen Chat im externen Modell (Gemini, ChatGPT, Codex, Claude in einer frischen Sitzung).
2. Öffne den passenden Prompt in `0_prompts/`. Oben steht, welche Dateien du anhängst und in welchen Durchgängen.
3. Kopiere den Prompt ab der Linie, hänge die Dateien an und schick ihn ab.
4. Nimm für jeden Auftrag einen eigenen Chat, damit sich die Bewertungen nicht gegenseitig beeinflussen.

| Auftrag | Prompt | Dateien |
| :--- | :--- | :--- |
| 1 Spielbewertung: Idee, Geschichte, Figuren, Humor, Markt | `0_prompts/1_spielbewertung.md` | `1_spiel/` (5 Texte, 6 Raumübersichten) |
| 2 Rätsel und Spielablauf | `0_prompts/2_raetsel.md` | `2_raetsel/`, in 5 Durchgängen |
| 3 Skript und Dialoge: Dramaturgie, Figuren, Pointen | `0_prompts/3_skript_dialoge.md` | `3_skript/`, in 6 Durchgängen |
| 4 Sprache Deutsch und Englisch, inkl. KI-Klang | `0_prompts/4_sprache.md` | `4_sprache/`, in 9 Durchgängen |
| 5 Grafik: Räume, Hintergründe, Figuren, Gegenstände | `0_prompts/5_grafik.md` | `5_grafik/`, in 4 Durchgängen |
| 6 Animationen | `0_prompts/6_animationen.md` | `6_animationen/`, je Abschnitt ein Durchgang |

## Inhalt

**1_spiel/**: Konzept (Geschichte, Figuren, Welten, Finale), Anspielungsregister, Spielsysteme und Bedienung (Hinweise, Speichern, Übersetzungsglossar), getroffene Entscheidungen, Steam-Seite (Markt, Preis, Tags), dazu je Abschnitt eine Übersicht aller Räume als Bild.

**2_raetsel/**: Rätselbeschreibungen je Welt mit Lösungsweg, Abhängigkeiten über das ganze Spiel, die Hinweise der Hilfe-Pfote je Rätselschritt und die Weltdaten (Räume, Gegenstände, Rätselkette).

**3_skript/**: das ganze Skript je Abschnitt, mit Szene, Sprecher, Text, Regie und Auslöser (wann eine Zeile kommt). „//“ trennt Sprechblasen.

**4_sprache/**: alle {{ZAHL_BLASEN}} Sprechblasen als CSV je Abschnitt mit `id, sprecher, de, en`, dazu {{ZAHL_UI}} Menü- und Oberflächentexte.

**5_grafik/**:

- `uebersicht_raeume_*.png`: alle {{ZAHL_RAEUME}} Räume beim ersten Betreten, mit Figuren, je Abschnitt ein Bild. Einzeln und doppelt groß in `raeume/`.
- `hintergruende_*.png`: alle Hintergründe mit ihren Zuständen (Tag, Nacht, nach einem Rätsel), halbe Größe. Volle Größe in `hintergruende_einzeln/`.
- `figuren_aufstellung_*.png`: alle {{ZAHL_FIGUREN}} Figuren im Standbild auf einer Grundlinie, in Originalgröße.
- `gegenstaende_*.png`, `nahansichten_*.png`, `einblendungen_*.png`: Inventar, Zettel und Schilder, Fernsehbilder und Abspann.
- `oberflaeche/`: {{OBERFLAECHE}}.
- `stilregeln.md`: Stil, Palette, Regeln für Figuren und Räume.

**6_animationen/**: alle {{ZAHL_ANIM}} Animationen als Bildbögen, eine Datei je Figur, sortiert nach dem Abschnitt, in dem die Figur zuerst auftritt (`boegen/LISTE.md`). Dazu `animationen_tabelle.csv` mit Bildzahl und Tempo und ein paar GIFs in Spieltempo (`spieltempo/`).

## Bewusst nicht drin

- Frühere Prüfungen und Claudes Bewertungen: Das externe Modell soll unabhängig urteilen.
- Code, Werkzeuge, Grafik-Prompts je Welt und die Produktionsplanung.
- Ton und Stimmen. Chatmodelle können Audio nur begrenzt prüfen; dafür gibt es die Hörseiten auf dem PC.

## Tipps

- Viele Chats nehmen höchstens 10 Dateien je Nachricht. Dann zuerst die Dateien schicken mit „Nur lesen, antworte mit OK“ und danach den Prompt.
- GIFs zeigen ChatGPT und Gemini oft nur als Standbild. Deshalb gibt es die Animationen als Bildbögen mit Tempoangabe; die GIFs sind für dich zum Ansehen.
- Wenn ein Modell bei einer Datei abbricht: den Durchgang teilen („nur Abschnitt 1 bis 8 des Skripts“), statt Dateien zu kürzen.
- Wenn die Antwort mitten in einer Tabelle endet: „Weiter ab ID …“ schreiben.
- Ergebnisse als Datei speichern und mir (Claude im Projekt) geben. Eindeutige Fehler setze ich nach deiner Freigabe um, Geschmacksfragen kommen als Übersicht mit Empfehlung zu dir. Jede Textänderung heißt neu vertonen, deshalb prüfe ich Textbefunde besonders streng.
