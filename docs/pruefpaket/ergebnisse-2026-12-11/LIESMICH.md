# Prüfergebnisse zum Prüfpaket, 11. und 12.12.2026

Externe KI-Prüfung von Couch Quest mit den sechs Prüfaufträgen aus `docs/pruefpaket/0_prompts`, danach zwei Gegenprüfungen. Hier steht nur das Ergebnis. Im Spiel ist nichts geändert.

**Einstieg:** `3_alle_funde/ALLE_FUNDE.csv` (1.443 Funde, jeder mit Urteil, Empfehlung, Prio und konkreter Änderung) und `3_alle_funde/UEBERSICHT_FOLGEN_UND_KOSTEN.md` (Folgen und Kosten: Neuvertonung, Grafik, Animation, Aufwand).

| Ordner | Inhalt |
| :--- | :--- |
| `1_codex/` | Codex-Berichte zu Auftrag 1 bis 5 und Auftrag 6 (Animationen) je Abschnitt. Prolog bis Welt 3 mit gpt-6.2-astra, Welt 4 und Finale mit gpt-6.3-astra, jeweils high |
| `2_gemini/` | Geminis Berichte zu Auftrag 1 bis 5 (als Text), Claudes Urteile dazu (Sprache, Muster-Liste, Grafik) und der Gesamtbericht |
| `3_alle_funde/` | Die zusammengeführte Fundtabelle, die Teiltabellen und die Skripte, mit denen sie gebaut und fortgeschrieben wurde |
| `4_gegenpruefung/` | Auftrag 7: Gemini prüft Tabelle und Empfehlungen zu Auftrag 1 bis 5. Antworten, Abgleich je Durchgang mit Belegen und die übernommenen Änderungen |
| `3_alle_funde/teil_I.csv` | Auftrag 9: lösbare Funde aus der Bewertung durch Codex und Gemini (Bewertungspaket 13.12.), 30 Zeilen, eingetragen mit `bewertung_aufnehmen.py` |
| `5_gegenpruefung_animation/` | Auftrag 8: Gemini 4 Neon prüft die Animationsbefunde per API (7,22 $). Antworten, Schlussurteil, Abgleich am Bogen und im Code |

## Spalten von ALLE_FUNDE.csv

UTF-8 mit BOM, Semikolon. Wichtig: `Empfehlung` (umsetzen, prüfen, nicht umsetzen), `Prio` (A vor Steam-Seite und Demo, B vor Release, C Feinschliff), `Aenderung` (bei Text mit neuem Wortlaut, bei „nicht umsetzen“ mit Grund), `Neuaufnahme_DE_Dateien` und `Neuaufnahme_EN_Dateien` (ganze Zeilen samt Folgeblasen), `Grafik`, `Code`, `Aufwand`, `Teil` (H = Animationen, I = Bewertungspaket vom 13.12.2026, Auftrag 9), `Gegenpruefung` (was die Gegenprüfung geändert hat).

## Hinweise

- Die Skripte stammen aus dem Arbeitsordner `E:\Codex\2026-12-11\pruefpaket-max` und verweisen auf dessen Pfade. Sie dienen der Nachvollziehbarkeit, nicht zum erneuten Lauf aus dem Repo.
- Die Bögen und Bilder, die geprüft wurden, erzeugt `tools/` neu aus dem Spiel; sie liegen nicht hier.
- Der Abschnitt einer Animationszeile ist der erste Auftritt der Figur, nicht der Ort, an dem die Animation läuft. Prio A ist danach am Code geprüft.
