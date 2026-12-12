# Auftrag: Gemini-Sprachfunde einzeln prüfen

Gemini hat das Sprachlektorat (DE und britisches EN) des Adventures „Couch Quest – Max against the Worlds“ gemacht. Sebastian (Autor) findet, dass Gemini viele falsche oder überzogene Funde meldet. Du prüfst jeden Gemini-Fund in deinem Bereich einzeln und urteilst, ob er stimmt.

## Quellen (nur lesen, nichts ändern)

- Gemini-Bericht als Rohtext: `E:\Codex\2026-12-11\pruefpaket-max\gemini\g4_raw.txt`. Die PDF-Tabellen sind zeilenweise zerbrochen: Ein Fund beginnt mit einer Zeile „ID Sprache“, dann folgt das Zitat, dann eine Zeile „Prüfpunkt Schwere“ (z. B. „4 hoch“), dann Problem und Vorschlag. Seitenköpfe („Firefox about:blank“, „ID Sprache Zitat“, „n von 28 …“) ignorieren. Manche Funde nennen mehrere IDs oder kürzen sie ab („W1_STAB_PIX_0570 / 0570_2“).
- Aktueller Text jeder ID und ob Codex dieselbe Zeile gemeldet hat: `py -I E:\Codex\2026-12-11\pruefpaket-max\gemini\nachschlagen.py ID [ID …]` (Bash). Präfixe gehen auch. Prüfe IMMER gegen diesen Text, nicht gegen Geminis Zitat.
- Glossar und Sprachregeln: `E:\Codex\2026-12-11\pruefpaket-max\pruefpaket\1_spiel\3_spielsysteme_bedienung.md` (Abschnitt Übersetzungsglossar; englische Namen dort sind gesetzt und kein Fehler; Pixel spricht auch im Englischen ohne Kurzformen).
- Der Prompt, den Gemini bekam, steht am Anfang von `g4_raw.txt` (Regeln: nie kürzen, Pointen erhalten, britisches Englisch, Gedankenstriche verboten, „Wechsel“ statt „Wechsle“ ist bekannt und kein Fund). Umgangssprache wie „hab“, „nix“, „drin“ ist gewollt.

## Was du für jeden Fund prüfst

1. Stimmt das Zitat mit dem aktuellen Text überein? (Wenn nicht: „Zitat falsch“.)
2. Stimmt die Behauptung sachlich? Sprachlich belegbar (Grammatik, Idiomatik, britisch vs. amerikanisch, Bezug, Glossar)? Prüfe Behauptungen wie „X existiert im Englischen nicht“ oder „Redewendung gibt es im Deutschen nicht“ kritisch mit eigenem Sprachwissen; sag, wenn du unsicher bist.
3. Ist die Schwere angemessen? Jede Änderung heißt neu vertonen in zwei Sprachen. „hoch“ nur für echte Fehler, die Spieler merken (falsche Bedeutung, ungewollte Zweideutigkeit, Glossarbruch, klarer Germanismus, verlorene Pointe).
4. Ist Geminis Vorschlag besser, ohne Pointe oder Witz zu verlieren und ohne zu kürzen?
5. Hat Codex dieselbe Zeile gemeldet (Ausgabe „CODEX-FUND“)?

## Urteilsstufen

- **berechtigt** – Fehler ist echt, Änderung lohnt.
- **teilweise** – Kern stimmt, aber Schwere zu hoch, Begründung falsch oder Vorschlag schlechter; sag, was du stattdessen tun würdest.
- **Geschmack** – vertretbare Meinung, aber kein Fehler; nicht neu vertonen.
- **falsch** – Behauptung stimmt nicht oder Zitat passt nicht zum Text.

## Ausgabe

Schreib deine Ergebnisse als Markdown in die Datei, die dir genannt wird, und nur dorthin. Aufbau:

```
## Durchgang N · Bereich
| Nr | ID | Spr. | Gemini-Schwere | Urteil | Begründung (1–3 Sätze, konkret) | Empfehlung (ändern: Text / nicht ändern) | Codex |
```

Jeden Fund deines Bereichs aufnehmen, auch die aus dem Abschnitt „Wortspiele im Englischen“ (Schwere dort „–“). Mehrere IDs in einem Fund: eine Zeile, alle IDs nennen. Danach je Durchgang drei Sätze Fazit: Anteil berechtigt/teilweise/Geschmack/falsch (nachgezählt), typische Fehlerarten von Gemini. Keine Gedankenstriche als Satzzeichen in deinen eigenen Texten. Deutsch.

Ändere keine Datei außer deiner Ausgabedatei. Starte keine anderen Programme außer `py -I nachschlagen.py`, `sed`, `grep`.
