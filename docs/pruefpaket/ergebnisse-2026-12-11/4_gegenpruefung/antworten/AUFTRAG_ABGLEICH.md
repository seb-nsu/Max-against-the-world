# Auftrag: Geminis Gegenprüfung abgleichen

Gemini hat die Fundtabelle (`E:\Codex\2026-12-11\pruefpaket-max\alle_funde\ALLE_FUNDE.csv`, Spalte Nr) mit dem Prompt `..\7_gegenpruefung_funde.md` gegengeprüft. Seine Antworten liegen als Text in diesem Ordner (`gemini_re1.txt` = Durchgang 1 Spiel und Rätsel, `gemini_re2.txt` = Durchgang 2 Skript, `gemini_re3.txt` = Durchgänge 3 und 4 Sprache). PDF-Layout: Tabellen sind zeilenweise zerbrochen, Seitenköpfe ignorieren. Oben in jeder Datei steht noch einmal der Prompt; die Antwort beginnt bei „Response:“. Gemini hat teils Nachträge geschrieben (mehrere „Response:“-Blöcke): alle lesen.

Für **jede Abweichung** und **jede Lücke**, die Gemini nennt:
1. Zeile Nr in ALLE_FUNDE.csv nachlesen (`py -I` mit csv, UTF-8-SIG, Semikolon). Python heißt `py`.
2. Am Material prüfen, wer recht hat: Prüfpaket `E:\Codex\2026-12-11\pruefpaket-max\pruefpaket\` (2_raetsel, 3_skript, 4_sprache CSVs, 1_spiel mit Glossar in 3_spielsysteme_bedienung.md). Bei Rätsel- und Ablauffragen auch den Live-Code lesen (nur lesen): `E:\Claude\Spiele-Basis\projekte\max-against-the-world\game\skripte\` (welt_*.gd, spiel.gd, zustand.gd). Vertonungsstand: `…\docs\audio\vertont.csv`, `vertont-en.csv`. Hilfe: `py -I E:\Codex\2026-12-11\pruefpaket-max\gemini\nachschlagen.py ID`.
3. Stimmt Geminis Zitat? Gemini hat früher oft falsch zitiert oder Glossarbegriffe als Fehler gemeldet; das Glossar gilt. Folgeblasen `_2` laufen im Spiel mit; „offen wenn“ heißt erreichbar, nicht besessen.
4. Urteil: `Gemini hat recht`, `teilweise`, `Tabelle bleibt`.

Ausgabe:
- `abgleich_<KÜRZEL>.md`: Tabelle `| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |`, danach die Lücken mit demselben Schema, am Ende Zählung und drei Sätze Fazit. Keine Gedankenstriche als Satzzeichen, Deutsch.
- `aenderungen_<KÜRZEL>.csv` (UTF-8, Semikolon, alle Felder in Anführungszeichen), Kopf: `Nr;Spalte;Alt;Neu;Grund`. Eine Zeile je geänderter Zelle in ALLE_FUNDE.csv, nur wo Gemini ganz oder teilweise recht hat. Spaltennamen exakt wie in ALLE_FUNDE.csv (Urteil, Empfehlung, Prio, Aenderung, Text_IDs, Vertonung_DE, Vertonung_EN, Zeichen_neu, Grafik, Code, Aufwand, Befund). Für eine berechtigte Lücke: Nr = `NEU`, Spalte = `ZEILE`, Neu = die ganze neue Zeile als JSON-Objekt mit den Spalten von ALLE_FUNDE.csv (ohne Nr und Teil; Quelle „Gemini Gegenprüfung“).
- ALLE_FUNDE.csv selbst **nicht** ändern, auch sonst nichts außer deinen beiden Dateien.

Antworte am Ende kurz: Zahl der Abweichungen je Urteil, Zahl der übernommenen Lücken, wie sich Empfehlung/Prio und Vertonungszahlen dadurch ändern, die drei wichtigsten Korrekturen.
