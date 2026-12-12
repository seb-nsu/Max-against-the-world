# Abgleich: Gemini 4 Neon prüft die Animationsbefunde (Auftrag 8)

Codex hat in Auftrag 6 alle Figurenanimationen geprüft. Die 613 Befunde stehen in `E:\Codex\2026-12-11\pruefpaket-max\alle_funde\ALLE_FUNDE.csv` als Teil H (Nr 797 bis 1409, Bereich „Animation“). Die Empfehlung ist vorläufig aus Codex' Schwere abgeleitet. Gemini 4 Neon hat jede Zeile am Bild gegengeprüft. Deine Aufgabe: Geminis Abweichungen und Lücken selbst am Material nachprüfen und entscheiden, was in die Tabelle übernommen wird.

## Material

- Geminis Antworten: `E:\Codex\2026-12-11\pruefpaket-max\gegenpruefung_animation\antworten\durchgang_<X>.md` (bei C: `durchgang_C.md` ist die vollständige Fassung mit Fortsetzung). Lies jede Datei bis zum Ende: Abweichungstabelle und Lücken, auch Hinweise mitten im Text.
- Die Tabellen, die Gemini bekam: `…\gegenpruefung_animation\durchgang_<X>_<abschnitt>.csv`.
- Der Prüfauftrag: `…\gegenpruefung_animation\8_gegenpruefung_animationen.md`, die Lesehilfe `…\pruefpaket\0_prompts\6_animationen.md`.
- Die Bögen: `…\pruefpaket\6_animationen\boegen\<abschnitt>\*.png`. Öffne sie mit dem Read-Werkzeug und schau dir die genannten Bilder selbst an. Für Pixelmessungen darfst du kleine Python-Skripte mit Pillow schreiben (in deinem Scratchpad, nicht im Paket).
- Zeiten und Abfolgen: `…\pruefpaket\6_animationen\animationen_tabelle.csv`.
- Das Spiel (nur lesen, nichts ändern): `E:\Claude\Spiele-Basis\projekte\max-against-the-world`. Nutze es, wenn Gemini behauptet, eine Animation (zum Beispiel `_alt` oder eine Käsemann-Reihe) werde im Spiel nicht aufgerufen; prüfe das mit Grep in den Skripten und Szenen.

## Regeln

1. Ändere nichts im Repo, im Prüfpaket und in ALLE_FUNDE.csv. Du schreibst nur deine zwei Ausgabedateien.
2. Jede Abweichung Geminis bekommt ein Urteil: **Gemini hat recht**, **teilweise**, **Tabelle bleibt**. Mit Beleg aus deiner eigenen Prüfung (Bild, Bildnummer, was du siehst, Messung oder Code-Stelle). Glaub Gemini nicht ungeprüft; es kann Bilder verwechseln wie Codex.
3. Prioritäten: A = vor Steam-Seite und Demo, nur Prolog und Welt 1. B = vor Release. C = Feinschliff. „nicht umsetzen“ ohne Prio.
4. Lücken (neue Fehler) nur übernehmen, wenn du sie am Bild bestätigst. Gibt es schon eine Zeile zum selben Fehler, ergänze diese Zeile statt eine neue anzulegen.
5. Wenn Gemini zwei Zeilen als doppelt meldet und recht hat: die schwächere auf „nicht umsetzen“ setzen und in `Aenderung` auf die andere Nr verweisen.
6. Das Urteil der übernommenen Zeilen setzt du in der Spalte `Urteil`: berechtigt, teilweise, Geschmack, falsch. Zeilen, denen Gemini zustimmt, bekommen kein Urteil von dir; die setze ich danach pauschal auf „berechtigt“.

## Ausgabe

1. `…\gegenpruefung_animation\abgleich_<KÜRZEL>.md`: Kurzfazit (höchstens 5 Sätze), Zählung (recht / teilweise / Tabelle bleibt / Lücken übernommen / verworfen), dann eine Tabelle je Abweichung: Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle. Zum Schluss die Liste aller Lücken mit ihrem Verbleib.
2. `…\gegenpruefung_animation\aenderungen_<KÜRZEL>.csv`, UTF-8 mit BOM, Semikolon, alle Felder in Anführungszeichen, Spalten `Nr;Spalte;Alt;Neu;Grund`. Eine Zeile je geänderter Zelle. `Alt` ist der aktuelle Wert aus ALLE_FUNDE.csv (genau, Zeichen für Zeichen). Erlaubte Spalten: Urteil, Empfehlung, Prio, Aenderung, Befund, Aufwand, Codex_Schwere, Ort_IDs. Grund beginnt mit „Gemini A8:“. Neue Zeilen: Nr = `NEU`, Spalte und Alt leer, Neu = ein JSON-Objekt mit den Spalten Bereich („Animation“), Auftrag („8“), Abschnitt, Ort_IDs, Quelle („Gemini“), Gemini_Schwere, Befund, Urteil, Empfehlung, Prio, Aenderung, Grafik („Animation nachbessern“), Aufwand, Vertonung_DE/EN und Zeichen_neu jeweils „0“.

Prüf zum Schluss mit einem kleinen Skript, dass jede Alt-Angabe genau dem aktuellen Wert entspricht. Melde mir am Ende in wenigen Zeilen die Zählung und die drei wichtigsten Korrekturen.
