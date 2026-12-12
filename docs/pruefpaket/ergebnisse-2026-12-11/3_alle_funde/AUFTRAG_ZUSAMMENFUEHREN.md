# Auftrag: alle Funde abgleichen, eintragen, empfehlen

Spiel: „Couch Quest – Max against the Worlds“ (Point-and-Click, Deutsch und Englisch, voll vertont mit Fish Drama 3).
Zwei externe Modelle haben das Spiel geprüft: Codex (GPT) und Gemini. Sebastian will **eine** Tabelle aller Funde aus den Aufträgen 1 bis 5, mit Abgleich (wer hat was gefunden), Urteil, Empfehlung und Folgen (vor allem Neuvertonung). Du bearbeitest einen Teil davon, siehe deinen Auftrag.

## Quellen (nur lesen, nichts ändern außer deiner eigenen Ausgabedatei)

- Codex-Ergebnisse: `E:\Codex\2026-12-11\pruefpaket-max\pruefpaket\ergebnisse\auftrag_1.md` bis `auftrag_5.md` (auftrag_4.md ist 800 KB groß: nur gezielt mit grep/sed lesen, die Fundtabellen stehen unter „### 2. Fundtabelle“ o. ä. je Durchgang; die Begriffslisten nicht lesen).
- Gemini-Ergebnisse als Text: `E:\Codex\2026-12-11\pruefpaket-max\gemini\gemini_auftrag_1.txt`, `_2.txt`, `_3.txt` (Layout-Auszug aus PDF), `g4_raw.txt` (Sprache), `g5_raw.txt` (Grafik). Seitenköpfe („Firefox about:blank“, „n von m“) ignorieren; Tabellen sind zeilenweise zerbrochen.
- Bereits fertige Einzelurteile zu Gemini (übernehmen, nicht neu prüfen): `gemini\urteil_teil_1.md` (Sprache Prolog, Welt 1), `urteil_teil_2.md` (Welt 2, 3), `urteil_teil_3.md` (Welt 4, ZS, FI, SYS, UI), `urteil_muster.md` (KI-Klang-Muster, 18 lohnende Zeilen), `urteil_grafik.md` (137 Grafikfunde).
- Spiel und Paket: `E:\Codex\2026-12-11\pruefpaket-max\pruefpaket\` (1_spiel, 2_raetsel, 3_skript, 4_sprache mit CSVs id/sprecher/de/en, 5_grafik). Live-Repo nur lesen: `E:\Claude\Spiele-Basis\projekte\max-against-the-world` (Stand main 8791c426).
- Vertonungsstand: `…\max-against-the-world\docs\audio\vertont.csv` (DE, 6.610 Dateien) und `vertont-en.csv` (EN, 6.359). Eine Zeilen-ID, die dort steht, ist schon aufgenommen. Eine ID kann mehrere Audiodateien haben (Suffixe _2 usw.).
- Hilfe: `py -I E:\Codex\2026-12-11\pruefpaket-max\gemini\nachschlagen.py ID …` zeigt DE/EN-Text und eventuellen Codex-Fund. Python heißt hier `py`, nicht `python`.

## Abgleich

Funde beider Modelle, die dieselbe Stelle und dasselbe Problem betreffen, werden **eine** Zeile mit Quelle „beide“. Gleiche Stelle, anderes Problem: zwei Zeilen. Funde, die Codex oder Gemini allein haben: Quelle „Codex“ bzw. „Gemini“. Codex-Funde prüfst du selbst kurz am Text oder Bild (stimmt das Zitat, ist das Problem real?), Gemini-Funde mit fertigem Urteil übernimmst du mit diesem Urteil. Gemini-Funde ohne fertiges Urteil (Aufträge 1 bis 3) prüfst du selbst.

Urteil: `berechtigt`, `teilweise`, `Geschmack`, `falsch`.
Empfehlung: `umsetzen` (klarer Fehler, lohnt), `prüfen` (Sebastian entscheidet, z. B. Geschmack mit Gewicht oder Aufwand groß), `nicht umsetzen`.
Priorität bei `umsetzen`: `A` vor Steam-Seite/Demo, `B` vor Release, `C` Feinschliff.

## Folgen je Fund (Pflicht, möglichst genau)

- **Text**: welche Zeilen-IDs ändern sich in DE und/oder EN? Nenne alle betroffenen IDs (auch Folge-IDs wie gleichlautende UI-Ziele).
- **Neuvertonung**: Zahl der Audiodateien DE und EN, die neu aufgenommen werden müssen (nur wenn die ID in vertont*.csv steht). Zeichenzahl des neuen Texts grob.
- **Grafik**: Bild neu malen / nachbessern / nur Layout-Wert (Position, Größe in einer Layout-Datei).
- **Code/Rätsel**: Logik, Hinweis-Stufen, Layout.
- **Aufwand**: S (unter 15 Min), M (bis 2 Std), L (mehr). 

## Ausgabe

Nur deine Datei `E:\Codex\2026-12-11\pruefpaket-max\alle_funde\teil_<KÜRZEL>.csv`, UTF-8, Trennzeichen Semikolon, jedes Feld in doppelten Anführungszeichen, Kopfzeile exakt:

```
Bereich;Auftrag;Abschnitt;Ort_IDs;Quelle;Codex_Schwere;Gemini_Schwere;Befund;Urteil;Empfehlung;Prio;Aenderung;Text_IDs;Vertonung_DE;Vertonung_EN;Zeichen_neu;Grafik;Code;Aufwand
```

- Bereich: Spiel, Rätsel, Skript, Sprache, Grafik.
- Befund: ein bis zwei Sätze, was falsch ist.
- Aenderung: konkreter Vorschlag (bei Text: neuer Wortlaut DE/EN; bei Gemini mit fertigem Urteil die Empfehlung aus der Urteilsdatei).
- Vertonung_DE/EN: ganze Zahlen (0 wenn keine). Zeichen_neu: Summe der Zeichen der neu zu vertonenden Texte.
- Grafik: leer, „Layout“, „nachbessern“ oder „neu“.
- Keine Gedankenstriche als Satzzeichen in eigenen Texten, Deutsch.

Am Ende antworte kurz: Zahl der Zeilen je Empfehlung und Prio, Summe Vertonung DE/EN, die fünf wichtigsten Punkte deines Teils.
