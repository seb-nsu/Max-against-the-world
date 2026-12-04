[← Übersicht](00-uebersicht.md)

# AP-19 Zeilen passend zum Zustand, Ersatzpool, Zurufe

| | |
| --- | --- |
| **Status** | erledigt (03.12.): Teil 1 in PR #54, Texte und Rest auf Branch claude/project-thread-rtrufp, Zeilen mit Sebastian abgestimmt |
| **Thread / PR** | PR #54 (Stand 03.12.) |
| **Priorität** | Prio 2 (alle weiteren Punkte) |
| **Welle** | 5 |
| **Aufwand** | mittel bis groß (viele kleine Stellen) |
| **Kosten** | 0 € |
| **Funde** | 47 (0 kritisch, 12 wichtig, 35 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-19 aus `docs/review/2026-11-21/arbeitspakete/AP-19-zeilen-passend-zum-zustand.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Zeilen, die nicht zum Stand passen (M-10), und Ablehnungszeilen aus dem Ersatzpool an Rätselobjekten und Pflichtstellen (M-08). Dazu Zurufe, die sich stapeln oder den nächsten Klick schlucken.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-P-08 | wichtig | Ein Zuruf (nach 45 s ohne Klick) kann den nächsten Klick schlucken: Läuft gerade Pixels oder Max' Zuruf, schaltet der Klick auf ein Objekt nur den Text weiter, die … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-10 | wichtig | Pixel redet, bevor er geweckt ist: Hat man vor P1 den Kalender angesehen, bietet Opa schon die Frage nach dem roten Kreis an (Option 1362). Darin spricht der schlafende … | [01-prolog](../bericht/01-prolog.md) |
| GD-P-07 | wichtig | Vom Vorgänger gemeldet, bestätigt: Vor P1 bringt Ansehen bei fünf Objekten nur eine Ablehnungszeile aus dem Ersatzpool (Kiste mit Fernbedienungen `SYS_ERS_MAX_0250`, … | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-23 | wichtig | Am Ende der R9-Szene sagt Pixel seinen Hinweis auf die Kritzelei zweimal hintereinander (`W1_LUFT_PIX_0485` und `_0485_2` bei 7258 und noch einmal bei 7261). | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-31 | wichtig | Ein Klick auf Moderwort, den Endgegner, gibt vor und nach dem Niesen nur Ersatzzeilen („Ich könnte. Aber warum sollte ich?“, „Nicht mal mit Cheatcode.“). Erst nach Socke … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-19 | wichtig | Die Hermes-Szene mit Opas Papyrus passt nicht mehr, wenn Max den Startpass schon hat. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-45 | wichtig | Archimedes redet nach R5 und Tag 1, als wäre die Krone ungelöst und das Training nie gewesen. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-47 | wichtig | Der Zeremonienmeister hat keinen eigenen Text. | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W3-05 | wichtig | Bestätigt: Ansehen von Omas Keksen direkt nach dem Erhalt in der Gasse: „Hundekuchen. Knochenförmig. Drüben waren das Kekse. Ich hab die Verwandlung gesehen …“ … | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-15 | wichtig | Die Zeilen zum Tausch „schwer“ ↔ „leicht“ hängen am Wortpaar, nicht an dem, was geschieht. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-16 | wichtig | Die gesperrten Türen der Rätsel antworten mit Zufallszeilen aus dem Ersatzpool. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-19 | wichtig | Ein Klick auf Pixels Porträt in der Simulation zeigt die Widerstandsbasis, bevor Max je aufgewacht ist. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-P-14 | kosmetisch | Klick auf den schlafenden Pixel: Die Zeile `P0_DACH_MAX_0220` kommt beim zweiten und dritten Versuch unverändert wieder (Zähler `P0_PIXEL_WECKVERSUCHE` läuft bis 3, die … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-18 | kosmetisch | Offene Thunfischdose auf Opa: „Für mich nicht, danke. Ich hatte schon Tee.“ (`P0_DACH_OPA_1160`). Die Antwort passt zur Tasse, nicht zur Dose. Die Tasse auf Opa bringt … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-21 | kosmetisch | Zustandsfremde Zeilen im Zwischenspiel 1: Ansehen von Pixel sagt „Pixel sitzt auf der Werkbank und verdaut“ (`P0_DACH_MAX_0212`), er sitzt aber vor dem Fernseher. Der … | [01-prolog](../bericht/01-prolog.md) |
| R5-P-26 | kosmetisch | Ansehen der Fundkiste hat nur im Zwischenspiel 1 eine Zeile; in 2 und 3 kommt eine Ersatzzeile (`SYS_ERS_MAX_0220`, `0110`). Benutzen der Lampe im Zwischenspiel 3: … | [01-prolog](../bericht/01-prolog.md) |
| GD-P-03 | kosmetisch | weiterhin offen (X-08, 17.11.) | [01-prolog](../bericht/01-prolog.md) |
| GD-P-04 | kosmetisch | Vom Vorgänger gemeldet, bestätigt: Benutzen der Stehlampe („Ich lass sie an. Auf dem Zettel steht nicht, was sonst passiert …“, `P0_WOHN_MAX_0340`) nennt einen Zettel, … | [01-prolog](../bericht/01-prolog.md) |
| GD-P-06 | kosmetisch | Vom Vorgänger gemeldet, bestätigt: Nehmen der Thunfischdose spielt dieselben zwei Ansehen-Zeilen (`P0_TREP_MAX_0190`, `0190_2`) noch einmal. Das zweite Ansehen fällt … | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-07 | kosmetisch | Naheliegende Klicks ohne eigene Zeile (Ersatzzeile): Toadi ansehen; Pixel anklicken oder ansehen (X-08 weiterhin offen); Ring-Laden benutzen (W1-02 weiterhin offen); … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-10 | kosmetisch | Die Bestellung der XXL-Ziege geht, bevor Max je an der Brücke war; Max sagt trotzdem „Der Troll will aber drei“ (`W1_DORF_MAX_1010`). Die Nehmen-Zeile des Eimers ist … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-12 | kosmetisch | Zeldina „folgt“ nach R9 als feste Figur je Raum. Auf dem Dorfplatz: Ansehen → Ersatzzeile; Ansprechen → „Wir haben alles besprochen. Ich muss packen.“ … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-13 | kosmetisch | Ansehen des Eis, solange Berta noch im Korb sitzt: „Berta zetert vom Dachbalken. Ich hab's verdient.“ (`W1_TAV_MAX_1430`) und Pixel „… nicht mit Kesseln“ (`_1450`). Die … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-14 | kosmetisch | Waldemar sagt „Ich lese es dir nicht vor“ (`W1_BRUE_WAL_1230`) und sagt dann, sobald die Nahansicht zu ist, die Paragrafen selbst auf (`W1_BRUE_WAL_0040`–`0060`). | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-15 | kosmetisch | Leuchtpilz ansehen oder nehmen, bevor Max bei Alwin war: „Alwin hat ‚ein Leuchtpilz‘ gesagt“ (`W1_WALD_MAX_0030`). | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-02 | kosmetisch | (b) bestätigt und erweitert: Nach R1 bietet Humbert weiter die Schicksalsberg-Option 0570 an und wiederholt 0580–0582, obwohl er eben gesagt hat, den Wein habe es nie … | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-07 | kosmetisch | Bestätigt: leerer oder voller Eimer auf den Erdfleck vor der Bohne → Ersatzzeile. | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-08 | kosmetisch | Bestätigt: Linksklick mit Max auf XXL-Ziege oder Schwan → „Miau? Miau.“ (`W1_WECH_MAX_0100`). | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-09 | kosmetisch | Bestätigt: Fondue-Topf nach R1a und R1b → Ersatzzeile „Nein.“ (`SYS_ERS_MAX_0010`). | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-13 | kosmetisch | Bestätigt: `W1_BRUE_MAX_0190` zu Beginn jedes Gesprächs mit Waldemar und bei „leerer Eimer auf Waldemar“. Zusatz: Die Zeile sagt „Da sitzt ein Troll“, Waldemar steht. | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-14 | kosmetisch | Bestätigt: nach R4 bleiben 0210/0230/0270; 0210 → `W1_BRUE_WAL_0220`. | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W1-15 | kosmetisch | Verändert, Kern weiterhin offen: Fell in die Hand und Klick auf das Pixel-Feld der Leiste (Dorfplatz, vor der Brücke) gibt jetzt keine Ersatzzeile mehr, sondern wechselt … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-04 | kosmetisch | W2-12 nur halb behoben. Der Platzhalter „[Satz]“ ist weg. Der Schreiber kündigt aber weiter an „Na gut. Ich les es vor.“ und liest dann nichts vor: Bei „Vogel, Sonne, … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-05 | kosmetisch | Nach R2a (Botschaft ist abgegeben) antwortet ein Klick auf Ramses weiter mit der Schreiber-Zeile vom Anfang: „Der Pharao empfängt nur schriftlich, in Hieroglyphen …“; … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-14 | kosmetisch | Konter aus der Tonne: Pixel auf den Philosophen gibt eine Ersatzzeile („Ich bin ein Kater, kein Schraubenzieher.“), nur der Klick auf die Tonne zählt; die Tonne gewinnt … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-20 | kosmetisch | Bei der Direktfahrt Ägypten → Syrakus nennt der Fährmann nur „Fünfundzwanzig Jahre bis Syrakus“. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-21 | kosmetisch | Zurufe stapeln sich. Nach längerem Stillstand (mehrere `@id`-Klicks in Folge, also einige Minuten ohne Reaktion) spricht Pixel dieselben zwei Zuruf-Hälften bis zu … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-44 | kosmetisch | Ramses' Nachsicht im Rede-Ringen benutzt die Antwort vom Hebel. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-46 | kosmetisch | Nach R10b steht der bemooste Grabstein sichtbar auf dem Sockel (gut), „Ansehen“ sagt weiter: „Ein leerer Steinsockel auf einer Lichtung. Da fehlt eindeutig jemand drauf.“ | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-52 | kosmetisch | Archimedes antwortet in der Werkstatt, obwohl er nach R13 im Stadion steht: beim Nehmen des Brennspiegels „Nimm ihn, nimm ihn! Aber richte ihn nicht auf Schiffe.“, beim … | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W2-09 | kosmetisch | Bestätigt: Erstes Ansehen der Inschrift: Pixels Pointe kommt vor der Nahansicht und nach dem Schließen noch einmal. | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W2-12 | kosmetisch | Bestätigt: (a) Rechtsklick auf den Traubensaft sagt die Nehmen-Zeile mit Nebets Erlaubnis, nimmt aber nichts. (b) Fladen „mit Datteln“ im Ofen: „Ab in den Ofen. Und … | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W3-02 | kosmetisch | Bestätigt: Morphäus' Abschiedsoption heißt nach bestandenem Mensch-Test weiter „Ich geh mal zum Detektiv.“, er rät dann, wie man Deckert antworten soll … | [04-welt-3](../bericht/04-welt-3.md) |
| GD-W3-06 | kosmetisch | Bestätigt: Der Zuruf „Wenn du noch länger auf die Pastillen starrst, wählt der Automat für dich. Er würde Beige nehmen.“ (`W3_APO_PIX_0920`) kommt bei offenem R3a, bevor … | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-02 | kosmetisch | Pixels Zuruf in der Simulation kommt, bevor Pixel „auf der Leitung“ ist und bevor Max Kalle kennt: „Kalle sagt, die Katze läuft schon wieder vorbei …“ … | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-09 | kosmetisch | Pixels Zuruf „Er wischt im Kreis. Du stehst im Kreis. …“ (`W3_EING_PIX_0910`) kommt, nachdem der Hausmeister längst fort ist (`W3_HAUSMEISTER_WEG`, R9a gelöst). | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-11 | kosmetisch | Pixel an „Max' Kapsel“, während Max wach neben ihm in der Basis steht: „Er liegt da, lächelt und sabbert ein wenig. Ich habe ihn fotografiert.“ (`W3_BAS_PIX_0530`). Die … | [04-welt-3](../bericht/04-welt-3.md) |

## Was zu tun ist

1. Je Stelle die Bedingung (`Z.besitzt`, `Z.geloest`) setzen oder eine eigene Zeile schreiben; neue Zeilen über das Skript in `docs/skript/` und die Werkzeuge, nie direkt in erzeugte Daten.
2. Zurufe: nicht stapeln, keinen Klick schlucken (R5-P-08, R5-W2-21).
3. Prüfung in `pruefen.py`: Rätselobjekte ohne eigene Ansehen-/Benutzen-Zeile melden (alle Welten, nicht nur Welt 3, WF-18).

## Umsetzung Teil 1 (Nacht 03.12., PR #54, nur Software und Grafik)

- **Zurufe (R5-P-08, R5-W2-21):** Solange ein Zuruf läuft, zählt die Ruhe nicht weiter (keine Stapel). Ein Klick
  während eines Zurufs beendet ihn und geht an den Raum weiter (`dialog_overhead_custom.gd`); die zweite Hälfte
  entfällt. Im Dachboden mit echtem Rechtsklick geprüft.
- **Zeilen an den Zustand gebunden, nur im Code:** Opas Option 1362 erst, wenn Pixel wach ist (R5-P-10); Pixels
  Kritzelei-Hinweis nur einmal (R5-W1-23); Humberts 0570 nach R1b aus (GD-W1-02); Archimedes 0330/0350 nach R5 aus
  (R5-W2-45); Archimedes' Folgezeilen in der Werkstatt nur, wenn er dort steht (R5-W2-52, Regel `folge_ok`);
  Pixel auf den Philosophen wie auf die Tonne (R5-W2-14); Welt-3-Zurufe: „Er wischt im Kreis“ nur mit Hausmeister
  (R5-W3-09), Pastillen-Zuruf erst mit Pastillen (GD-W3-06), Pixel in der Simulation erst auf der Leitung
  (R5-W3-02), Regel `zuruf_ok`.
- Damals offen (überholt, gültig ist der Status oben): alle Stellen, die eine eigene Zeile brauchen (Liste in `docs/offene-punkte.md`).

## Zulieferungen

**Von Sebastian**

- Neue Zeilen freigeben (Humor und Ton).

**Aus anderen Paketen**

- Nach [AP-20](AP-20-raetsel-fairness.md) (Rätsel), mit [AP-21](AP-21-texte-prolog-und-welt-1.md)/[AP-22](AP-22-texte-welt-2-und-3.md) (Texte) im selben Thread oder nacheinander, weil alle `docs/skript/` ändern.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`docs/skript/*.md`, `game/lokalisierung/texte.csv` (über Werkzeuge), `welt_1.gd` bis `welt_3.gd`, `spiel.gd` (Zurufe)

## Fertig, wenn

- Alle genannten Stellen im Spiel angesehen.
- Neue Prüfung grün.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Englische Zeilen gleich mitziehen.

## Belege und Quellen

- [Weltübergreifend M-08, M-10](../bericht/09-weltuebergreifend.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
