# Bewertungspaket „Couch Quest – Max against the Worlds“

Stand: {{DATUM}}, Repo-Stand `main` (Commit {{COMMIT}}). Erzeugt mit `tools/bewertungspaket.py`; die Prompts liegen im Repo unter `docs/bewertungspaket/`.

Ziel: Gemini, ChatGPT und Fable bewerten dasselbe Spiel mit denselben Dateien und demselben Antwortformat, damit sich die drei Urteile Punkt für Punkt vergleichen lassen: Gesamturteil, Spaß in 15 Einzelnoten, 12 weitere Kriterien, Verkaufbarkeit, Preis, Steam-Seite.

## Ablauf je Modell

1. **Neuen Chat ohne Gedächtnis öffnen.** Sonst kennt das Modell das Projekt schon und urteilt nicht unabhängig.
   - Gemini: Chat ohne „Persönlicher Kontext“ bzw. temporärer Chat, nicht in einem Gem mit Projektwissen.
   - ChatGPT: „Temporärer Chat“ (ohne Gedächtnis), nicht in einem Projekt.
   - Fable (claude.ai): Inkognito-Chat oder neuer Chat außerhalb von Projekten, Gedächtnis aus.
   - Bei allen das stärkste Modell mit Nachdenken wählen und die Websuche anlassen (hilft bei Vergleichstiteln und Preisen).
2. **Stufe 1:** die 10 Dateien aus `stufe_1/` in **einer** Nachricht anhängen, dazu den Text aus `prompts/1_bewertung.md` ab der Linie. Gemini nimmt höchstens 10 Dateien je Nachricht, genau so viele sind es.
3. Warten, bis die Antwort ganz da ist (Abschnitt N mit dem CSV-Block). Bricht sie mitten ab, „Weiter ab Abschnitt …“ schreiben.
4. **Stufe 2:** im selben Chat `stufe_2/11_steam_seite_und_markt.txt` anhängen, dazu den Text aus `prompts/2_steam_und_preis.md`.
5. Beide Antworten als Datei sichern (kopieren in eine Textdatei oder als PDF exportieren), Dateiname mit Modell, zum Beispiel `gemini.md`, `chatgpt.md`, `fable.md`.
6. Die drei Dateien mir (Claude im Projekt) geben. Ich lege die CSV-Blöcke nebeneinander und bewerte jeden Fund einzeln: stimmt, teilweise, stimmt nicht (mit Beleg aus dem Spiel), dazu was daraus folgt.

## Warum zwei Stufen

Stufe 1 ist blind: Die Modelle kennen den geplanten Preis, die Vergleichstitel und die Marktzahlen nicht. So bekommst du einen unabhängigen Preis und eine unabhängige Einschätzung der Verkaufbarkeit, statt einer Bestätigung deiner 17,99 €. In Stufe 2 sehen sie den Plan und dürfen ihre Meinung ändern, aber nur in einem eigenen Abschnitt.

## Was im Paket ist

**stufe_1/** ({{DATEIEN_1}} Dateien):

| Datei | Inhalt |
| :--- | :--- |
| `1_spiel_und_raetsel.txt` | Konzept, Spielsysteme und Bedienung, Anspielungsregister, Entscheidungen (ohne die Preiszeile), Rätsel mit Abhängigkeiten ({{GROESSE_1}}) |
| `2_skript.txt` | ganzes deutsches Skript, Prolog bis Finale ({{GROESSE_2}}) |
| `3_raeume_prolog.png` … `8_raeume_finale.png` | alle {{ZAHL_RAEUME}} Räume beim ersten Betreten, je Abschnitt ein Bild |
| `9_oberflaeche_spiel.png` | Steuerungshilfe, Aktionsleiste, Gespräch, Inventar, Notizbuch, Pausemenü ({{FOTOS}}) |
| `10_oberflaeche_menues.png` | Hauptmenü, Optionen Barrierefreiheit, zwei Minispiele |

**stufe_2/**: `11_steam_seite_und_markt.txt` (Steam-Seite mit Markt, Preis, Tags, KI-Offenlegung, Store-Texten).

**prompts/**: die beiden Texte zum Einfügen.

## Bewusst nicht drin

- Frühere Prüfungen, Fundlisten und Claudes Bewertungen: Die Modelle sollen unabhängig urteilen.
- Ton, Stimmen, Musik und Animationen: Chatmodelle können sie nicht verlässlich prüfen. Der Prompt sagt ihnen, diese Teile nicht zu bewerten.
- Die englische Fassung: Sie wurde in der Sprachprüfung vom 11.12. geprüft. Hier geht es um das Spiel selbst.
- Code, Werkzeuge, Produktionsplanung und Kosten.

## Hinweise

- Die Textdateien sind groß (zusammen rund {{TOKENS}} Tokens). Gemini liest sie ganz. ChatGPT und Fable lesen lange Dateien je nach Modell eventuell nur teilweise oder per Suche; deshalb verlangt Abschnitt A, dass jedes Modell sagt, was es wirklich gelesen hat. Steht dort bei einem Modell „teilweise“ für das Skript, zählen seine Noten zu Humor und Dialogen weniger.
- ChatGPT wertet bei PDFs nur den Text aus. Deshalb sind alle Bilder einzelne PNG-Dateien und alle Texte reine Textdateien.
- Die ZIP-Datei ist nur zum Herunterladen gedacht. Lade die Einzeldateien hoch, nicht die ZIP.
