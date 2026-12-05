[← Bericht](../bericht.md)

# Arbeitspakete aus dem Review vom 21. November 2026

Grundlage ist der [Bericht](../bericht.md) (gemergt mit PR #50, Commit `c741a512`): 384 Funde, davon 8 kritisch, 163 wichtig und 213 kosmetisch. Jeder Fund ist genau einem Paket zugeordnet. Das prüft `python3 docs/review/2026-11-21/werkzeuge/arbeitspakete_pruefen.py`.

**Aufbau:** Je Paket gibt es eine Datei. Jede Datei ist ein vollständiger Auftrag für einen eigenen Thread. Oben steht der Status, dann ein Satz zum Einfügen, das Ziel, die Funde mit Link ins Kapitel und was zu tun ist. Die Zulieferungen sind getrennt nach Sebastian, anderen Paketen und Quellen von außen. Danach folgen die Dateien, die das Paket ändert, „Fertig, wenn“ und „Achtung“. Die Gliederung folgt der Übergabe-Vorlage zwischen Threads aus `docs/lessons-learned.md` (Abschnitt 9).

**Priorität (Sebastian, 2.12.):** Animationen und Grafik zuerst (über Meshy, Gemini, externe Quellen), danach alle weiteren Punkte.

## So übernimmt ein Thread ein Paket

1. Den Satz unter „Auftrag zum Einfügen“ aus der Paket-Datei in einen neuen Thread geben.
2. Der Thread prüft die Zulieferungen und meldet, was fehlt (Bilder, Entscheidungen, Kostenfreigabe als wörtlicher Satz).
3. Der Thread trägt den Status in der Paket-Datei und in der Tabelle unten nach (`offen` → `in Arbeit` → `PR offen` → `erledigt`).
4. Neue Erkenntnisse kommen nach `docs/lessons-learned.md`. Was ein Paket nicht schafft, steht danach in `docs/offene-punkte.md` mit Verweis auf die Fund-ID.

## Reihenfolge

**Stand 5.12.:** Der Klick-Durchspieltest (AP-24, Teil 3) steht: Prolog bis Welt 3 mit echten Klicks und Ladeproben an jedem Kontrollpunkt, 44 Minuten; er fand und behob neun Spielfehler (vier beim Durchspielen, fünf beim Laden). Die drei übergebenen Funde sind nicht mehr nachzustellen.

**Stand 4.12.:** PR #55 (Prio-1-Zweig) ist offen und noch nicht gemergt. Aus dem Review bleiben offen: die PC-Reste von AP-02 und AP-06 bis AP-14 (`pc-arbeitsliste.md`), der Klick-Durchspieltest (AP-24, eigener Thread nach dem Merge; den Anstoß gibt der Posenbögen-Thread als letzten Schritt, Übergabe-Notizen in `docs/offene-punkte.md`) mit den drei übergebenen Funden R5-W1-44, R5-W2-18 und R5-W2-33 (d), und bei Sebastian AP-00 (Sicherung), AP-25 (Zweige löschen) und W3-14 (Kontostand AI Studio). Die Aussage vom 3.12. nachmittags („Aus dem Review bleibt sonst nichts offen“) galt nur für Code und Texte.

**Stand 3.12. nachmittags:** PR #54 und PR #57 (AP-15 bis AP-25 mit allen Entscheidungen 1 bis 191) sind gemergt, PR #58 (Reste der Welt-3-Liste vom 20.11., Entscheidungen 192 bis 194: lange Zeilen geteilt, Licht je Raum) folgt. Offene Grafik-, Posen- und Meshy-Arbeiten liegen im Prio-1-Thread, alles, was sich nur beim Durchspielen prüfen lässt, im Klick-Durchspieltest. Aus dem Review bleibt sonst nichts offen.

**Stand 3.12. früh:** PR #52 (Prio 1 und erste Teile von Prio 2) und PR #48 (Welt 4) sind gemergt, PR #54 (restliche Software- und Grafikteile aus AP-15 bis AP-25, ohne Texte) ist offen. Was noch fehlt, hängt fast überall an Texten, Bildern, Meshy-Läufen am PC oder einer Entscheidung von Sebastian; der Status je Paket nennt es.

**Stand 3.12.:** Die PC-gebundenen Reste von AP-00 bis AP-14 stehen in [pc-arbeitsliste.md](pc-arbeitsliste.md) und werden beim nächsten PC-Lauf zuerst abgearbeitet.

**Stand 2.12.:** Sebastian hat entschieden, dass ein Thread („Prio-1-Animationen und Grafik umsetzen“) alle Prio-1-Pakete AP-00 bis AP-14 nacheinander umsetzt. Welt-4-Bilder und der Vierbeiner-Weg über den Gepard bleiben im Welt-4-Thread (PR #48). Die Stränge unten geben weiter die Reihenfolge vor.

Laut `docs/lessons-learned.md` (Abschnitt 3) laufen höchstens drei Threads gleichzeitig, weil Sebastian die Bilder liefert und abnimmt. Deshalb sind die Prio-1-Pakete in drei Stränge geordnet. Ein Strang ist ein Thread, der seine Pakete nacheinander abarbeitet. Pakete, die dieselben Dateien ändern, liegen im selben Strang.

| Welle | Strang A: Animation im Code | Strang B: Bilder über Meshy und Gemini | Strang C: Positionen und Grafik |
| --- | --- | --- | --- |
| 1 | AP-01 Pixel → AP-02 Reden → AP-03 Gang-Tempo | AP-00 Werkzeuge vom PC → Versuch aus AP-06 (Pixel-Gang) | AP-04 Figuren-Position → AP-13 Platzhalter |
| 2 | AP-05 Standpunkte | AP-06 Vierbeiner → AP-07 Gesten → AP-08 Effekte | AP-14 Nahansichten, Stil |
| 3 | AP-09 Regie Prolog → AP-10 Regie Welt 1 | (liefert Bilder an die Regie-Pakete) | AP-11 Regie Welt 2 → AP-12 Regie Welt 3 |

**Abhängigkeiten, die die Reihenfolge bestimmen:**

- **AP-04 vor allen Regie-Paketen (AP-05, AP-09 bis AP-12).** Figuren springen heute nach `position =` zurück. Ohne die Hilfsfunktion baut jede neue Szene den Fehler wieder ein. AP-04 behebt nebenbei zwei kritische Funde (Leonidas, Archimedes) und steht deshalb trotz „Fehler“ in Prio 1.
- **AP-00 vor AP-06 und AP-07.** Das Lauf-Rig und die Prüfung „zwei Beine, keine Löcher“ liegen nur auf dem PC.
- **AP-01 vor AP-06.** Pixels neuer Gang soll zur neuen Ruhe passen.
- **AP-03 liefert die Flugkurve und das Strecken an AP-06 und AP-08.**
- **AP-11 (Welt 2) lässt sich im Spiel erst nach AP-04 und AP-16 (Inventarleiste) ohne Umgehung prüfen.** Bis dahin gelten die Umgehungen aus dem Kapitel Welt 2.
- Was der Thread „Welt-4-Grafik-Prompts fertigstellen“ (PR #48) schon übernommen hat, steht dort: neun Bauregeln, eigenes Ruhe-Tempo je Figur, Gepard über Meshy. Ebenso R5-W4-12 bis -17. Die Pakete hier verweisen nur darauf. Beim Vierbeiner-Versuch (AP-06) und beim Gang-Tempo (AP-03) tauschen beide Threads Werkzeug und Ergebnis aus, statt dasselbe zweimal zu bauen.

**Prio 2 danach:** AP-15 Speichern und Laden zuerst (vier kritische Funde), dann AP-16 Inventarleiste (kritisch, sperrt Welt 2). AP-23 Welt 4 kommt früh in Prio 2, weil R5-W4-11 beim Welt-4-Bau gleich richtig gebaut werden sollte. Danach AP-20 Rätsel (Entscheidung Sebastian) vor AP-18 Pfote und AP-19 Zeilen. Die Textrunden AP-21 und AP-22 laufen nach AP-19. AP-24 Klick-Durchspieltest lohnt sich nach AP-04 und AP-15. AP-25 läuft nebenher.

**Wichtig zur Priorität:** Sechs der acht kritischen Funde liegen in Prio 2 (AP-15, AP-16, AP-23). Bis AP-16 erledigt ist, lässt sich Welt 2 mit echten Klicks nicht beenden.

## Prio 1: Animationen und Grafik

| Paket | Inhalt | Welle | Funde | kritisch | Kosten | Status |
| --- | --- | --- | ---: | ---: | --- | --- |
| [AP-00](AP-00-werkzeuge-vom-pc.md) | Animations-Werkzeuge vom PC ins Repo, Originale sichern | 1 | 3 | 0 | 0 € | erledigt (PR #52 gemergt); Sicherung als geplante Aufgabe richtet Sebastian ein |
| [AP-01](AP-01-pixel-ein-kater.md) | Pixel: ein Kater statt zwei (Reden, Ruhe, Gesten aus einer Zeichnung) | 1 | 3 | 0 | 0 € | erledigt (PR #52 gemergt) |
| [AP-02](AP-02-reden-mund.md) | Reden: Mund statt Posenwechsel, Mund nach der Aufnahme | 1 | 7 | 0 | 0 € | Teil erledigt (PR #52 gemergt); Rest wartet auf den Aseprite-Durchgang: 14 Münder, Feinschliff, Gollo, Stufe 1 mit der Vertonung |
| [AP-03](AP-03-gangtempo-und-bewegung-im-code.md) | Gang-Tempo aus der Schrittweite, Ruhe nicht im Gleichtakt, Bewegungshelfer im Code | 1 | 3 | 0 | 0 € | erledigt (PR #52 gemergt) |
| [AP-04](AP-04-figurenposition-abgleichen.md) | Figuren-Position abgleichen (Voraussetzung für alle Regie-Pakete) | 1 (klein, vor AP-09 bis AP-12) | 9 | **2** | 0 € | erledigt (PR #52 gemergt) |
| [AP-05](AP-05-standpunkte-und-hingehen.md) | Standpunkte, Blickrichtung und Hingehen beim Reden und Übergeben | 2 | 22 | 0 | 0 € | Erledigt (PR #52; Teil 4 und 5 in PR #55: XXL-Ziege an festen Randplätzen, Kern, Verhör und Anklage mit Hingehen, Gesprächsplätze als Layout-Feld `gespraech`) |
| [AP-06](AP-06-vierbeiner-ueber-meshy.md) | Vierbeiner über Meshy-Clips: Pixel, Minka, Ziegen, Hofkater | 2 (Versuch in Welle 1 möglich) | 3 | 0 | Meshy-Credits (Versuch 10–25) | erledigt (PR #55, 4.12.): Pixel aufstehen, hinlegen, aufwachen, schnuppern; Minka-Gang mit allen vier Beinen und Putzen; XXL-Ziege mit gebogenen gezeichneten Beinen; Hofkater Schwanzzucken; Doku R5-EXT-03. Offen bleibt nur der Kandidat Pixel `fressen` (keine Szene verlangt ihn) |
| [AP-07](AP-07-menschen-gesten-meshy-rig.md) | Gesten und Bewegungen der Menschen nacharbeiten (Meshy-Clip plus Teile-Rig) | 2 | 6 | 0 | Meshy-Credits (60–150) | erledigt (PR #52, PR #55, 4.12.): hinsetzen, diskus, Halbposen, Katapult, Fächerwedler (alte drei Posen nach Sebastian), Waldemar, Hinknien, Goblin-Pickel, Gänge für Kommissar, Sitcom-Vater, Dr. Werbepause, Oma, Mutter, Modell 08/15. Leonidas tritt rückwärts aus der Wurfbahn (pc-arbeitsliste Zeile 24), Haltungsvorlagen für die Welt-4-Posenbögen unter `docs/grafik/skizzen/welt-4/haltungen/` (Zeile 21; die Reserve aus Zeile 22 war nicht nötig) |
| [AP-08](AP-08-effekte-und-fehlende-bewegungen.md) | Effekte und fehlende Bewegungen (Malen, Code, freie Effekt-Quellen) | 2 | 3 | 0 | Credits oder API, Kauf ≤ 12 € | Teil erledigt (PR #55: Landung mit Pixel auf dem Kopf, Kaugummiblase, Dampfseufzer, Smaugis Rauchringe, Schwan, Fußbad, Gollos Ring); Rest am PC (pc-arbeitsliste.md, Zeilen 11 bis 13) |
| [AP-09](AP-09-regie-prolog-und-zwischenspiele.md) | Szenen-Regie Prolog und Zwischenspiele | 3 | 8 | 0 | 0 € | Teil erledigt (Teil 1 und 2 in PR #52; Werbeblock und Pixel niest in PR #55); Rest: Hinknien und Fressen über AP-06/07 (PC) |
| [AP-10](AP-10-regie-welt-1.md) | Szenen-Regie Welt 1 | 3 | 16 | 0 | 0 € | Teil erledigt (Teil 1 bis 3, Toadi im Luftschloss; Zeldinas Stab fliegt zu ihr in PR #55); Rest am PC: Gänge für Auftritte (R5-AN-10), Minka (AP-06) |
| [AP-11](AP-11-regie-welt-2.md) | Szenen-Regie Welt 2 | 3 | 11 | 0 | 0 € | Teil erledigt (Teil 1 und 2: Abschied, Training, gelber Wedler, Hermes, Schreiber; Sobek kriecht als Gefolge, 3.12.); Rest am PC: Pixels Kletterpartie (W2-P63 ohne Säule neu) |
| [AP-12](AP-12-regie-welt-3.md) | Szenen-Regie Welt 3 | 3 | 6 | 0 | 0 € | erledigt im Code (Teil 1 und 2: R13-Positionen, Welt-Ende geteilt, gesehene Szenen überspringen); Bilder M.U.T.T.I. und Hausmeister über AP-07/08 (PC) |
| [AP-13](AP-13-grafik-platzhalter-und-fehlende-bilder.md) | Grafik: Platzhalter ersetzen, fehlende Bilder malen | 1 bis 2 (Sebastian liefert Bilder) | 12 | 0 | Bilder (Chat kostenlos) | Teil erledigt (PR #52; Dorfplatz-Schilder, Kerze und Ring in PR #55); Rest am PC: pc-arbeitsliste.md, Zeilen 17 und 18 |
| [AP-14](AP-14-grafik-nahansichten-stil-licht.md) | Grafik: Nahansichten-Schrift, Stil-Einheit, Licht und Größen | 2 | 8 | 0 | Bilder (Chat kostenlos) | Teil erledigt (Punkte 4 und 5, Code-Sicht-Namen; Malstil Welt 2 in PR #55); erledigt: Nahansichten-Schrift auf Nunito ExtraBold, alle Nahansichten DE und EN neu, englisches Zeugnis „Mouldword“ (4.12., PR #55) |

## Prio 2: alle weiteren Punkte

| Paket | Inhalt | Welle | Funde | kritisch | Kosten | Status |
| --- | --- | --- | ---: | ---: | --- | --- |
| [AP-15](AP-15-speichern-und-laden.md) | Speichern und Laden stellt den ganzen Zustand wieder her | 4 (vor allen weiteren Prio-2-Paketen) | 10 | **4** | 0 € | erledigt bis auf R5-W1-44 (Waldemar nach dem Laden, an den Klicktest übergeben); Neustart mit Startoptionen (R5-P-07 b) am 03.12. |
| [AP-16](AP-16-inventar-und-oberflaeche.md) | Inventarleiste blättern, Menüs und Oberfläche | 4 | 19 | **1** | 0 € | erledigt bis auf R5-W2-18 (Hand verliert Gegenstand, an den Klicktest übergeben); Textreste am 03.12. |
| [AP-17](AP-17-klickflaechen-und-laufbereiche.md) | Klickflächen und Laufbereiche | 4 | 9 | 0 | 0 € | erledigt (Telefonbuchseite am 03.12.) |
| [AP-18](AP-18-hilfe-pfote-und-notizbuch.md) | Hilfe-Pfote und Notizbuch kennen den Stand | 5 | 17 | 0 | 0 € | erledigt (Ziele und Hinweise am 03.12.) |
| [AP-19](AP-19-zeilen-passend-zum-zustand.md) | Zeilen passend zum Zustand, Ersatzpool, Zurufe | 5 | 47 | 0 | 0 € | erledigt (PR #54 und Branch claude/project-thread-rtrufp, 03.12.) |
| [AP-20](AP-20-raetsel-fairness.md) | Rätsel: Lösung nicht im Menü, nichts löst sich von selbst | 5 (Entscheidung Sebastian) | 14 | 0 | 0 € | erledigt bis auf R5-W2-33 (d), Hand beim Raumwechsel (an den Klicktest übergeben) |
| [AP-21](AP-21-texte-prolog-und-welt-1.md) | Textrunde Prolog bis Welt 1 (KI-Klang, Englisch) | 6 | 49 | 0 | 0 € | erledigt (03.12.) |
| [AP-22](AP-22-texte-welt-2-und-3.md) | Textrunde Welt 2 und 3 (KI-Klang, Englisch) | 6 | 45 | 0 | 0 € | erledigt (03.12.) |
| [AP-23](AP-23-welt-4-skript-und-raetsel.md) | Welt 4: Rätsel, Handlung und Texte vor dem Bau | 4 (Entscheidungen früh, weil der Welt-4-Bau läuft) | 34 | **1** | 0 € | erledigt (03.12.) |
| [AP-24](AP-24-klick-durchspieltest-und-pruefregeln.md) | Klick-Durchspieltest und Prüfregeln für alle Welten | 4 bis 5 | 9 | 0 | 0 € | Klick-Durchspieltest steht (Teil 3, 05.12.); offen: WF-03/04, WF-08, WF-18, CI |
| [AP-25](AP-25-workflow-doku-und-lessons.md) | Workflow, Doku, Lessons Learned, Audio-Doku | laufend | 11 | 0 | 0 € | erledigt (03.12.); offen nur Zweige löschen und Auto-Löschen einschalten (Sebastian) |

## Kosten

Bezahlt wird nur in AP-06, AP-07, AP-08, AP-13 und AP-14. Die übrigen Pakete sind Code-, Daten- und Textarbeit. Preise laut Projekt (`docs/quellen.md`, `docs/lessons-learned.md`): Meshy-Clip 3 Credits, Rig etwa 20, Bewegung nach Text 13, Bild 4 Credits. Ein Bild über die Gemini-API kostet real etwa 0,07 $, Sebastians Gemini-Chat nichts je Bild. Grob gerechnet:

- Vierbeiner-Versuch: 10 bis 25 Credits.
- Menschen-Gesten: 60 bis 150 Credits.
- Effekte und Grafik: hängt davon ab, wie viel Sebastian im Chat malt.
- Kann-Kauf für Effekte: höchstens etwa 12 €.

Tatsächlich verbraucht bis 4.12. nachmittags (Prio 1): Meshy für AP-06 am 4.12. etwa 78 Credits (Kontostand danach etwa 1.031), Gemini-API AP-07 etwa 0,63 $ von 1 $, AP-08 bis AP-14 etwa 2,17 $ von 9 $, Finale etwa 5,11 $ von 10 $, Welt 4 und Reste etwa 2,52 $ von 7 $. Einzelheiten in `pc-arbeitsliste.md`.

Jeder Thread nennt vor dem ersten Aufruf Stückpreis und Kontostand, holt die Freigabe als wörtlichen Satz und meldet sich bei 70 % der Grenze.

## Zuordnung prüfen

```
python3 docs/review/2026-11-21/werkzeuge/arbeitspakete_pruefen.py          # Fehler, wenn ein Fund fehlt oder doppelt ist
python3 docs/review/2026-11-21/werkzeuge/arbeitspakete_pruefen.py --liste  # je Fund das Paket
```

Kommt ein Nachtrag zum Bericht, meldet die Prüfung die neuen Kennungen. Sie werden dann in die Fundtabelle eines Pakets eingetragen.
