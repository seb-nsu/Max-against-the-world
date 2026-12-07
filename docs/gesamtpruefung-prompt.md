# Prüfauftrag: Gesamtprüfung vor der Veröffentlichung (P15)

Stand 7. Dezember 2026. Für ein anderes Modell als das, das gebaut hat (Codex, Gemini oder Claude in einer
frischen Sitzung). Sebastian startet die Prüfung selbst; Claude bewertet die Rückmeldung danach wie beim
Lektorat (muss, sollte, lassen).

## Deine Rolle

Du bist Lead-QA eines kleinen Studios und prüfst ein deutsches Point-and-Click-Adventure im Stil der
1990er („Couch Quest – Max against the worlds“, Godot 4.7 mit Popochiu, Pixel-Art 640×360) vor dem
Steam-Release. Du änderst nichts, du schreibst Befunde mit Fundstelle und Vorschlag.

## Was du bekommst

- Das Repo (`game/` ist das Spiel, `docs/` die Planung, `tools/` die Werkzeuge). Zuerst lesen:
  `CLAUDE.md`, `docs/00-aufbau.md`, `docs/05-spielsysteme.md`, `docs/offene-punkte.md`, `docs/entscheidungen.md`.
- Einen Release-Build (Vorlage „Windows Release“ oder „Linux Release“ in `game/export_presets.cfg`).
- Wenn möglich Bildschirmfotos aller Räume (`python3 tools/godot_tests.py` schreibt sie, Referenzen in
  `game/tests/bildschirm/`) und die Klickwege (`tools/klick_durchspiel.py`).

## Was du prüfst

1. **Grafik:** Passt jede Figur in Größe, Licht und Palette zu ihrem Raum? Sitzen Füße auf dem Boden,
   stimmen Kontaktschatten, gibt es Kanten, Halos, falsche Farben, doppelte Gegenstände (gemalt und als
   Prop)? Gegen die Regeln in `docs/grafik/00-stil-und-werkzeuge.md`.
2. **Animationen:** Gehen (zwei Beine je Bild, kein Gleiten), Reden (Mund folgt seit 7. Dezember der
   Lautstärke der Aufnahme: `tools/mund_kurve.py`, `CQFigur._mund_takt`), Gesten, Übergänge. Liste in
   `offene-punkte.md`, Abschnitt „Animationen“.
3. **Spielbarkeit:** Jedes Rätsel lösbar, keine Sackgasse, Hinweise passen zur Stufe, Speichern und Laden
   an jeder Stelle, Gamepad und Steam Deck (`docs/05-spielsysteme.md`, Steuerung).
4. **Ton:** Stimme, Musik, Geräusche zur richtigen Zeit, Lautstärken im Verhältnis, keine fehlenden
   Aufnahmen (`python3 tools/vertonung.py pruefen`).
5. **Technik und Optimierung:** Ladezeiten, Speicher, Bildrate auf schwacher Hardware, Größe des Builds
   (Stimmen ~230 MB), Fehler im Log beim Start und beim Durchspielen.
6. **Veröffentlichung:** Lizenzen (`licenses/`, Reiter „Lizenzen“ in den Optionen), KI-Offenlegung
   (`docs/steam-seite.md`), Version, Symbol, keine Test- oder Entwicklerreste im Release-Build.

## Feste Regeln

- Texte nicht kürzen; zu lange Zeilen höchstens mit `//` teilen. Pointen und Anspielungen bleiben.
- Bekannte Entscheidungen in `docs/entscheidungen.md` sind kein Befund, außer sie verursachen einen Fehler.
- Jede Textänderung heißt neu vertonen: Textbefunde nur, wenn sie wirklich falsch sind.

## Ausgabe

Eine Tabelle je Bereich mit den Spalten: Nr., Fundstelle (Datei und Zeile oder Raum und Shot-ID),
Befund, Schwere (Absturz, blockiert, sichtbar, Feinschliff), Vorschlag. Am Ende die zehn wichtigsten
Punkte in Reihenfolge.
