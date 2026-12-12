# Abgleich von Geminis Gegenprüfung, Durchgänge 1 bis 4

Jede Abweichung und jede Lücke aus gemini_re1 bis re3 ist am Material und, wo nötig, im Code geprüft. Eingearbeitet in ../../alle_funde/ALLE_FUNDE.csv (Spalte Gegenpruefung; Sicherung ALLE_FUNDE_vor_gegenpruefung.csv).

---

# Abgleich D1: Geminis Gegenprüfung, Durchgang 1 (Spiel und Rätsel)

Grundlage: `gemini_re1.txt` mit allen drei Antworten (Hauptteil, Nachtrag Welt 2 bis Finale, Abschlussnachtrag Finale). Bei Zeilen, die Gemini im Nachtrag korrigiert hat (230, 234, 391), gilt die letzte Fassung. Geprüft an ALLE_FUNDE.csv, am Prüfpaket (1_spiel, 2_raetsel, 4_sprache) und am Live-Code (zustand.gd, hinweise.gd, welt_1.gd, welt_2.gd, welt_4.gd, finale.gd, Raumskripte, game/daten/hinweise/*.json), Vertonungsstand aus vertont.csv und vertont-en.csv.

Wichtige Vorbemerkung zur Pfote: `Zustand.status()` meldet einen Schritt nur dann als offen, wenn sein Raum schon betreten wurde (`war_in(r.raum)`). Fehlende Raum-Voraussetzungen unter „benoetigt“ können deshalb keine Hinweise auf unerreichbare Räume freischalten. Das entscheidet drei der fünf Lücken.

## Abweichungen

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 69 | Prio A statt B: falsche Pfotenbehauptung „Du hast einen Steckbrief in der Tasche“ liegt in der Demo. | W1_HINT_PIX_0920 lautet wörtlich so; steckbrief hat herkunft dorfplatz, offen heißt erreichbar. Welt 1 ist Demo, Prio A heißt laut Tabelle „vor Steam-Seite und Demo“. | Gemini hat recht | Prio B → A |
| 70 | Prio A statt B: stumme graue Pfote vor P1 im Prolog, null Aufnahmen. | hinweise.gd `pfote_geklickt`: vor P1 nur Geräusch, dann `return`. Prolog ist Demo, Aufwand S, keine Aufnahme. | Gemini hat recht | Prio B → A |
| 437 | Trailer-Einstieg und Store-Kurztext umsetzen A statt prüfen; Teaser getrennt. | Beide Modelle „Risiko hoch“; 5_steam_seite.md: Store-Seite einreichen März 2027. Trailer und Kurztext entstehen für die Seite ohnehin, null Aufnahmen. | Gemini hat recht | Empfehlung umsetzen, Prio A; Teaser ausdrücklich getrennt prüfen |
| 407 | Vorschlag „legendärer Schneebesen“ verrät den Ofen; Max darf in FI_RIEG noch nichts ahnen. Statt prüfen umsetzen B. | FI_RIEG_MAX_0150 („Legendäre Artefakte. Ganz sicher. Was denn sonst.“) liegt vor Opas Geständnis; 1_konzept.md: „Max bleibt ahnungslos“, „die Pointe lebt davon, wie Max es erfährt“. Der Schneebesen nimmt das vorweg. Die Prio-Frage bleibt dagegen Sache der Anwaltsstunde (Nr 21 führt die Zeile schon im Deckblatt). | teilweise | Aenderung: „… Fehlt nur noch eine legendäre Gebrauchsanweisung.“ / „… a legendary instruction manual.“, Hinweis auf Deckblatt Nr 21; Zeichen_neu 184; Empfehlung bleibt prüfen |
| 391 | Berechtigt, umsetzen B: Formzusatz an den Buchsen umgeht den Farbcode; Folgen fehlen (3_welt_3.md, Steam-Seite). | 3_welt_3.md, Rätsel 7: „Jede Buchse trägt neben ihrer Farbe auch ihr Symbol, damit das Rätsel bei Farbenblindheit funktioniert“; W3_HINT_PIX_0740 sagt es offen. Das ist bewusstes Design, der Witz liegt laut Doku im Miau-Morse (R7a bleibt Pflicht). prüfen ist richtig. Die fehlenden Folgen stimmen. | teilweise | Aenderung um Folgen ergänzt (3_welt_3.md Rätsel 7, 5_steam_seite.md Color Alternatives); Urteil und Empfehlung bleiben |
| 234 | Endfassung: nicht umsetzen; 0760 nennt Form und Farbe, bleibt also; Begründung widerspricht Nr 391; für 0750 gilt der Maßstab von Nr 527. | W3_HINT_PIX_0760: „Kabel mit Kreis in die rote Buchse, Dreieck in die grüne, Quadrat in die gelbe.“ 0750 ist zu deutlich, blockiert aber niemanden; Nr 527, 528, 588 lassen dieselbe Schwäche ohne Neuaufnahme stehen. | Gemini hat recht | Befund-Begründung zu 0760 korrigiert; nicht umsetzen, Prio leer, Vertonung 0/0, Zeichen 0 |
| 72 | Vorschlag für 0302 („Für zwei von Ciceros Reden …“) ist wieder zustandsabhängig falsch. | welt_2.gd: 0302 kommt bei jedem ungelösten R9 (nach R7), also auch ohne Sphinx (null Konter) oder mit Griechen-Kontern ohne Schriftrolle. „Für zwei“ stimmt nur in einem Fall. | Gemini hat recht | Aenderung: DE „Für Ciceros Reden fehlen mir noch passende Antworten. Ich brauch mehr Konter.“ EN nach Gemini; Zeichen_neu 156 |
| 92 | Doppelzählung zu Nr 74, Aufwand M doppelt. | Nr 92 verweist selbst auf Nr 74 und setzt Vertonung 0, trägt aber Code und Aufwand M noch einmal. Zusammenlegen über die Auftragsgrenze ist nicht nötig, die Doppelung von Aufwand und Code schon zu bereinigen. | teilweise | Code „siehe Nr 74 (dort gezählt)“, Aufwand leer |
| 440 | Doppelzählung zu Nr 389. | Nr 440 nennt selbst „Gleicher Kern wie Codex Auftrag 2“; Aufwand S und Code stehen doppelt. | teilweise | Code „siehe Nr 389 (dort gezählt)“, Aufwand leer |
| 683 | „nicht umsetzen“ widerspricht „nach Fremdtest entscheiden“; ElevenLabs war am Material richtig. | 5_steam_seite.md nennt ElevenLabs in Formular-Tabelle und Store-Text; vertont.csv und vertont-en.csv: alle Aufnahmen „fish“. Gemini hat also aus dem Material zitiert, der Store-Text ist veraltet. | teilweise | Befund-Satz zu ElevenLabs korrigiert, Empfehlung prüfen; Store-Text als neue Zeile (Lücke 3) |
| 387 | Kritzelei-Kontrast umsetzen A, sonst fehlt der Passwort-Teil. | Nahansicht `grafik/nahansichten/luftschloss_kritzelei.png` angesehen: „Bärchen war hier.“ ist weiß mit dunkler Kante gut lesbar, nur das Herz ist blass. Pixel warnt beim Verlassen (0485) und nennt an der Geheimtür den Fundort (0724, welt_1.gd `passwort_fehlt`). | Tabelle bleibt | keine |
| 435 | Pixels „Backofen, Vorheizen“ zerstört Stufe 1, umsetzen B. | 1_konzept.md (Dramatische Ironie) sieht genau diesen Zähl-Moment vor („als Pixel in Welt 4 laut zählt … fällt ihm ein Amboss auf den Kopf“); 4_entscheidungen.md: „Unverändert bleiben: Einkaufslisten-Pointe mit allen Hinweisen“. Abweichen ist Sebastians Entscheidung. | Tabelle bleibt | keine |
| 226 | Prio B statt C: stiller Rückfall beim Diskus-Verhör. | Nr 226 Befund (welt_2.gd `_verdaechtiger`) unbestritten; Pflichträtsel, nur UI-Zeile ohne Ton, Aufwand S. Kein Feinschliff. | Gemini hat recht | Prio C → B |
| 230 | Prio B; auch Stufe 3 schickt vor Ciceros Forderung zu Archimedes; Codelösung statt Folgeblase. | hilfe_pfote_3_welt-2.md: R10a offen wenn R5, R12, entwurf; W2_HINT_PIX_1031 „Hol den Entwurf in der Werkstatt …“. Eine Folgeblase an Stufe 1 heilt Stufe 3 nicht. Geminis Codewege tragen aber nicht ganz: ohne Ciceros Forderung fehlt Archimedes das Motiv, und ein Wegweiser braucht trotzdem eine Zeile. | teilweise | Prio B; neue Wegweiser-Zeile W2_HINT_PIX_1005 über Regel `hinweis_vorher` (wie welt_1.gd bei R11a), solange W2_CICERO_FORDERUNG fehlt; Aufwand M; Vertonung bleibt 1/1 |
| 393 | Umsetzen B, weil die Store-Seite Color Alternatives bewirbt. | Das Balken-Minispiel sortiert Grauwerte (Helligkeit), Farbenblindheit ist dafür nicht der Engpass; die Steam-Angabe beschreibt Namen vor Blasen und Formsymbole. Kein Widerspruch zur Store-Seite. | Tabelle bleibt | keine |
| 395 | Textvorschlag (169 Zeichen) sprengt die Blase; nur Code-Knopf, umsetzen B. | 3_spielsysteme_bedienung.md: „Längerer Text wird an Satzgrenzen automatisch auf Folgeblasen derselben ID verteilt.“ Die Blasenbehauptung ist falsch. Der Code-Knopf ist schon Hauptvorschlag, der Text optional; Ausweg über Option und Flimmers Angebot besteht. | Tabelle bleibt | keine |
| 462 | Empfehlung widerspricht der Änderung; Register-Nachtrag ist Prio A. | Nr 462: „nicht umsetzen“, Aenderung aber „Opa und Thron … ins Anspielungsregister nachtragen, damit die Anwaltsstunde sie mit sieht“. Anwaltsstunde ist Prio A (Nr 21). | Gemini hat recht | Empfehlung umsetzen, Prio A |
| 388 | Nicht umsetzen: Max' Zeile nennt die Blickrichtung schon, Stufe 2 klärt es. | W1_HOGG_MAX_0630 sagt nur „Hoffentlich von mir aus gesehen“; gespiegelt gelesen landet man bei Flasche 4, wo Pixels Nase lügt (doppelte Irreführung). prüfen mit Sebastians Entscheidung ist angemessen. | Tabelle bleibt | keine |
| 224 | Nicht umsetzen: Stufe 3 nennt mit Weg B über Zeldina eine vollständige Lösung. | Die R10-Zeilen laufen über R10a und R10b (`hinweise_von`). Ist R9 noch nicht gelöst, ist Weg B nicht spielbar (R10b benötigt R9), und Stufe 3 lässt dann die Ketchup-Quelle offen. Geminis Prämisse gilt nicht in jedem Zustand. | Tabelle bleibt | keine |
| 229 | Geschmack, nicht umsetzen: Tafel und Sanduhr erklären die Regel. | W2_HINT_PIX_0622 „Flussabwärts wird alles älter“ widerspricht der Tafel („Was du selbst pflückst, bleibt“). Ein sachlich falscher Hinweis ist mehr als zu deutlich; umsetzen C trägt. | Tabelle bleibt | keine |
| 233 | Nicht umsetzen: Stufe 3 nennt zwei vollständige Wege; Socke ist freiwillige Abkürzung. | 2_welt_2.md Rätsel 3: Wege A und B vollständig, Weg D optional. Eine bedingte neue Zeile samt Code für eine Bonus-Abkürzung lohnt nicht. | Gemini hat recht | nicht umsetzen, Vertonung 0/0, Text_IDs und Code leer |
| 232 | Nicht umsetzen; ungleicher Maßstab zu Nr 527. | Nr 527, 528, 588: zu deutliche Stufen in Welt 1 und 4 „nicht umsetzen“; Nr 232 (freiwilliges R6a) neu vertonen. Eine Linie fehlt; Regel 4 des Prompts („Was funktioniert, bleibt“) spricht für Verzicht. | Gemini hat recht | nicht umsetzen, Vertonung 0/0 |
| 241 | Nicht umsetzen; derselbe Doppelstandard. | Wie Nr 232; W4_HINT_PIX_0390 blockiert niemanden. | Gemini hat recht | nicht umsetzen, Vertonung 0/0 |
| 527 | Urteil berechtigt statt Geschmack; Empfehlung bleibt. | W1_HINT_PIX_1220 nennt in Stufe 2 alle Zuordnungen, 1310 im Stups Socke und Pollen. Derselbe Fund heißt in Nr 232, 241 berechtigt. | Gemini hat recht | Urteil berechtigt |
| 546 | Urteil teilweise statt falsch; Doku-Lage wie Nr 225 und 242. | Nr 546 selbst: „Nur die Doku im Paket ist veraltet“, Aenderung „2_welt_2.md … an den Code angleichen“. Nr 225 und 242 stufen dieselbe Lage teilweise, umsetzen C. | Gemini hat recht | Urteil teilweise, umsetzen C, Code „Nur Doku“ |
| 390 | Zählfehler: Änderung nennt 2 Zeilen DE und EN, Spalten 0. | Andere prüfen-Zeilen mit Textvorschlag (388, 395, 399 …) zählen ihre Aufnahmen. | Gemini hat recht | Vertonung_DE 2, Vertonung_EN 2 |
| 598 | „Nach Hörtest entscheiden“ ist prüfen, nicht „nicht umsetzen“. | Nr 598 Aenderung wörtlich so; Nr 389 und 439 führen solche Fälle als prüfen. | Gemini hat recht | Empfehlung prüfen |
| 238 | Prio B: sachlich falscher Hinweis auf Pflichtschritt. | weltdaten_4_welt-3.md: zugangskarte herkunft R12, R9a benötigt zugangskarte; W3_HINT_PIX_0920 erklärt trotzdem den Erwerb („Die hast du. Als Keks.“). Gleiche Lage wie Nr 69 (Prio B). | Gemini hat recht | Prio C → B |
| 227 | Geschmack, nicht umsetzen: Welt 3 nutzt dieselbe Formulierung, Widerspruch zu Nr 566. | W2_HINT_PIX_0232 „Klick ihn dafür in der Tasche zweimal an“, W3_HINT_PIX_0360 „Zweimal in der Tasche anklicken“; beides wirkt im Code (welt_2.gd GD-W2-08). Geminis Prämisse „stimmt nicht“ ist zu stark: 3_spielsysteme_bedienung.md sagt tatsächlich, kein Rätsel hänge vom Anwenden auf sich selbst ab. Die Empfehlung (einheitlich lassen) trifft. | teilweise | nicht umsetzen, Vertonung 0/0; Urteil bleibt teilweise |
| 566 | Urteil teilweise statt falsch; Zitat steht wörtlich in der Pfote. | W3_HINT_PIX_0360 bestätigt; gleiche Lage wie Nr 227. | Gemini hat recht | Urteil teilweise, Befund angepasst |
| 398 | Umsetzen B: Archivband-Alias kostet unter 15 Minuten. | welt_4.gd `_kampf`: kein Zweig für archivband, es kommt die Ersatzzeile. 4_welt_4.md Rätsel 13: „Max legt das Archivband … ein“; W4_HINT_PIX_0510 „Adapter mit Band“. Befund damit bestätigt, nicht nur vermutet. | Gemini hat recht | Urteil berechtigt, Befund präzisiert, umsetzen B |
| 400 | Vorschlag setzt R7 weiter voraus. | weltdaten_5_welt-4.md: R8 benoetigt_eins_von [R7, sonnenbrille]. „Wer hat dir zuletzt von drüben geantwortet?“ passt auf dem Sonnenbrillen-Weg nicht. Geminis Fassung passt auf beide Wege; 0320_2 nennt die Sonnenbrille schon. | Gemini hat recht | Aenderung: „… Oder jemanden, der aussieht wie ein Kollege.“; Zeichen_neu 194 |
| 399 | Nicht umsetzen; zu deutlicher Stups wie Nr 527, 588. | W4_HINT_PIX_0130 nennt die zwanzig Sekunden; blockiert niemanden. | Gemini hat recht | nicht umsetzen, Vertonung 0/0 |
| 401 | Nicht umsetzen; derselbe Doppelstandard. | W4_HINT_PIX_0480 wie zitiert; Stufe 2 zu deutlich, kein Hänger. | Gemini hat recht | nicht umsetzen, Vertonung 0/0 |
| 402 | Nicht umsetzen: kein Scheitern im Kampf, falsche Tasten erklären; Vorschlag deckt nur 2 von 5 Schritten. | welt_4.gd `_kampf`: jede falsche Taste hat eine eigene Zeile (0520 bis 0580); 4_welt_4.md „Scheitern gibt es nicht“. | Gemini hat recht | nicht umsetzen, Vertonung 0/0, Code und Aufwand leer |
| 246 | Vorschlag zieht den Geburtstagsspoiler aus 0220 auf Stufe 2 vor. | FI_HINT_PIX_0220: „Den Rest erledigt der Geburtstag.“ Bei „0220 wird Stufe 2 und 3“ bleibt der Spoiler. | Gemini hat recht | Aenderung: F2 nur mit FI_HINT_PIX_0210 betreiben, 0200 und 0220 entfallen |
| 243 | Prio B; Vorschlag übersieht FI_ROBOTER_DA, 0080 spräche vor dem Hilferuf von einem anwesenden Roboter. | finale.gd: Modell 08/15 kommt erst im `_hilferuf` (setzt FI_ROBOTER_DA); `gegenstand_ofentuer` prüft nur W3_FREUND_0815; finale.json gibt 0080/0100 ebenfalls nur „nur W3_FREUND_0815“. Der Vorschlagsfehler stimmt. Prio B nicht: optionale Fehlzeile im Finale, kein Hänger. | teilweise | Aenderung: 0160 nur mit FI_ROBOTER_DA, vorher Ersatzzeile; Bedingungen F1b in finale.json prüfen; Prio bleibt C |

## Lücken

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| Lücke 1 (Welt 1, R10/R10b) | bergwerk erst ab R4, R10b verlangt nur R9; Pfote R10 sperrt sich selbst. Umsetzen A. | zustand.gd `status()`: offen nur nach `war_in(r.raum)`, das Bergwerk betritt man erst nach R4. R10 selbst hat keine Zeilen-Freigabe nötig: die Zeilen laufen über R10a und R10b (`hinweise_von: R10`, hinweise.gd `zeilen_schritt`). Kein Fehler. | Tabelle bleibt | keine |
| Lücke 2 (Welt 1, abstellkammern/R12) | Über Weg A vor R9 betritt Max Smaugis Kammer ohne Zeldina; Szene und Kronleuchter passen nicht. Umsetzen A. | Weg A braucht R9 nicht (weltdaten R10a; 1_prolog_und_welt_1.md „alternativ über Zeldina“). welt_1.gd `heimat`: Zeldina bleibt bis R9 im Luftschloss; room_abstellkammern.gd `_nach_uebergang` spielt W1_SMAU_ZEL_0050 „Ich. Vorsichtshalber.“ ohne Bedingung. Unlösbar ist nichts: R12 wartet auf R9, die Pfote führt dorthin. | teilweise | neue Zeile: Ankunftsszene ohne W1_ZELDINA_FOLGT kürzen, 0040/0050 nach R9 nachholen; umsetzen A, S, keine Aufnahme |
| Lücke 3 (Store, KI-Offenlegung) | Store-Entwürfe nennen ElevenLabs und eine erfolgte Muttersprachler-Prüfung. Umsetzen A. | 5_steam_seite.md Zeilen 40, 47, 48, 57, 61 wie zitiert; vertont.csv und vertont-en.csv: alle 6.610 und 6.359 Aufnahmen „fish“; Muttersprachler-Prüfung laut Nr 439 noch geplant. Die Datei hat selbst eine Prüfnotiz (Zeile 53), aber keine Tabellenzeile führt die Aufgabe. | Gemini hat recht | neue Zeile: Offenlegung an den Stand angleichen; umsetzen A, S |
| Lücke 4 (Welt 4, R13 ohne R12) | Pfote kann den Endkampf vor R12 verraten. Umsetzen B. | R13 raum zappmanns_studio, erreichbar_ab R12; `status()` verlangt `war_in(zappmanns_studio)`. Vor R12 bleibt R13 gesperrt. | Tabelle bleibt | keine |
| Lücke 5 (Welt 2, R9 ohne R1) | Sphinx vor Fähre schaltet R9-Hinweise zur unerreichbaren Agora frei. Umsetzen B. | R9 raum agora, erreichbar_ab R1; `status()` verlangt `war_in(agora)`. Kein Hinweis vor R1. | Tabelle bleibt | keine |

## Zählung

- Abweichungen geprüft: 37 Zeilen.
  - Gemini hat recht: 22 (69, 70, 72, 226, 232, 233, 234, 238, 241, 246, 390, 398, 399, 400, 401, 402, 437, 462, 527, 546, 566, 598)
  - teilweise: 8 (92, 227, 230, 243, 391, 407, 440, 683)
  - Tabelle bleibt: 7 (224, 229, 387, 388, 393, 395, 435)
- Lücken: 5 geprüft, 2 übernommen (Lücke 2 teilweise, Lücke 3 recht), 3 abgelehnt.
- Folgen für die Tabelle: Prio A +6 (69, 70, 437, 462 und zwei neue Zeilen), Prio B +2 netto (226, 230, 238, 398 hinzu; 69, 70 heraus), Prio C −7 netto, prüfen −3, nicht umsetzen +4; Zeilenzahl 786 → 788.
- Neuvertonung: −7 DE und −7 EN (umsetzen −5 je Sprache: 227, 232, 233, 234, 241; prüfen −2 je Sprache: 399, 401, 402 zusammen −4, 390 +2).

## Fazit

Geminis stärkster Beitrag ist der Abgleich: Die Tabelle wertete zu deutliche Pfotenstufen und das Anklicken in der Tasche je nach Welt verschieden, und mehrere Textvorschläge (72, 400, 407, 246, 243) hätten neue Fehler eingebaut. Schwach ist Gemini dort, wo der Code entscheidet: Drei der fünf Lücken scheitern daran, dass die Pfote nur Schritte in schon betretenen Räumen öffnet, und Design-Entscheidungen wie die Formsymbole an den Buchsen oder Pixels Zähl-Moment in Welt 4 behandelt es als Fehler. Unterm Strich wird die Tabelle demo-strenger (sechs Punkte mehr in Prio A) und billiger (sieben Aufnahmen je Sprache weniger).

---

# Abgleich D2: Geminis Gegenprüfung, Durchgang 2 (Skript)

Quelle: `gemini_re2.txt` (ein Response-Block, 25 Abweichungen, 4 Lücken). Geprüft gegen `ALLE_FUNDE.csv`, die Skripte in `pruefpaket\3_skript`, die Sprach-CSVs, `vertont.csv`/`vertont-en.csv` und den Live-Code (`welt_1.gd` bis `welt_3.gd`, `finale.gd`, `hinweise.gd`, Raumskripte). Blasenlimit: Das Skript nennt „etwa 120 Zeichen“, die Prüfung im Repo erlaubt 140 (`tools/pruefen.py`, `MAX_BLASE = 140`); 532 vorhandene DE-Zeilen liegen über 120. Maßstab für Teilungen ist deshalb 140.

## Abweichungen

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| --- | --- | --- | --- | --- |
| 655 | Apothekengasse liegt in der Realität, nicht in der Simulation; Kekse dort und Hundekuchen später in derselben Realität ist ein Logikfehler. Übergabe in Omas Küche verlegen, Prio B. | Stimmt: `4_welt_3.md` Abschnitt 4 „Ebene: Realität“, `3_welt_3.md`: „Der Pastillenautomat steht in der Apothekengasse der echten Unterstadt“. Die Begründung der Tabelle ist sachlich falsch. Im Code abgefedert: `welt_3.gd` Z. 539 f. (GD-W3-05) zeigt Hundekuchen erst nach `W3_ERSTES_AUFWACHEN`. Geminis Verlagerung bricht die Regel aus `3_welt_3.md` Rätsel 3/11, dass Max die Kekse vor dem ersten Aufwachen ohne Rätsel 4 hat. | teilweise | Urteil falsch zu teilweise, Empfehlung zu prüfen, Aenderung mit korrigierter Begründung, Geminis Lösung verworfen. |
| 266 | Code-Vorschlag macht den Bonus-Hinweis unerreichbar; 0220 spoilert den Geburtstag; Text von 0200/0220 ändern, Prio B. | Stimmt im Kern: Nach FI_AUFL_OPA_0330 läuft die Auflösung ohne freie Phase bis FI_AUFL_OMA_0550/0555 (`finale.gd` `_aufloesung`), die Fundkiste ist dann nicht mehr erreichbar. F2 ist `optional: true` und kommt nur, wenn kein Pflichtschritt offen ist (`hinweise.gd` Z. 56 ff.). Prio B für einen Spoiler, den nur hört, wer Hilfe ruft, ist zu hoch; er gehört zur Spoiler-Frage (414 ff.). | teilweise | Empfehlung zu prüfen, Prio leer, Code entfällt, Geminis Texte als Variante (3 DE / 3 EN, 0200 bekommt `//`). |
| 19 | 0340 Blase 2 fragt „Lake oder Öl?“, 0367 übergeht die Frage; nur Blase 1 spielen. | Stimmt: P0_DACH_PIX_0340 „// Aber genug von mir. Ist das Thunfisch in Lake oder in Öl?“, dann P0_DACH_MAX_0367 „Bitte sehr: Thunfisch an kaltem Tee …“. 0340_2 ist eine eigene Aufnahme (vertont.csv Z. 529, vertont-en.csv Z. 520), Auslassen kostet nichts. Geminis Zweitvorschlag (Umfüllen sperren) nicht nötig. | Gemini hat recht | Aenderung: von 0340 nur Blase 1. |
| 87 | Tabellenvorschlag widerspricht sich („Was hat Rom dir je gegeben? Nichts!“ und dann Lob Roms); Cicero soll über Alltagskram spotten. | Teilweise: Der Tabellensatz meint „nichts, das du würdigen könntest“, klingt gesprochen aber wie Selbstwiderspruch. Geminis Fassung verliert die Brian-Frage („What have the Romans ever done for us“), an der 0110/0120 hängen. | teilweise | Mischfassung: „Was hat Rom euch je gegeben? Geist, Recht und große Worte! Mit profanem Alltagskram geben wir Römer uns nicht ab!“ (113 Zeichen). |
| 86 | Prio A (Demo); 1320 allein ist verblose Antwort auf 1310. | P0_DACH_OPA_1320 „Ein Fernseher, der dich dahin schickt …“ ist Antwort auf P0_DACH_MAX_1310, allein hängt sie in der Luft: stimmt. Prio A: Max verweist auf einen nicht gehörten Satz, mild; B reicht. | teilweise | Aenderung: 1310 und 1320 zusammen abspielen (vorhandene Aufnahmen). Prio bleibt B. |
| 85 | Prio A statt B, Kontinuitätsfehler im Demo-Tutorial. | P0_INV_MAX_0020 kommt nur beim Ansehen der leeren Dose, ein optionaler Blick; der Widerspruch (Pixel fraß aus der Tasse) ist leise. B passt zu den übrigen Inventarfunden. | Tabelle bleibt | keine |
| 255 | Prio A: falsche Ziegenzahl und Lösung verraten in der Demo. | `room_trollbruecke.gd` Z. 168 f.: 0470 läuft, solange R3 ungelöst ist, also auch mit einer Ziege („Ich hab zwei Ziegen“ ist dann falsch). Pflichträtsel in Welt 1, häufiger Klick, 1/1 Aufnahme. | Gemini hat recht | Prio C zu A. |
| 254 | „herausragend höflich“ bricht Bubble 2; Nahansicht prüfen; besser „furchteinflößend“. | Stimmt doppelt: Bubble 2 („Das hätte er sich einrahmen können …“) braucht ein Lob, das ein Dunkler Lord mag. Die Nahansicht `grafik/nahansichten/zeugnis.png` zeigt bei Betragen „1*“ und die Fußnote „* herausragend böse“; „keine Grafikfolgen“ ist falsch. | Gemini hat recht | Aenderung mit „herausragend furchteinflößend“, Grafik nachbessern (zeugnis.png, zeugnis_en.png), Aufwand M. |
| 248 | Mit Kochlöffel trotz Freund spielt die Auflösung trotzdem FI_AUFL_HAU_0020. | Stimmt: `finale.gd` `_aufloesung` wählt 0020/0030 nur nach `W3_FREUND_0815`. Wer mit Freund den Löffel nimmt, hört 08/15 eine Tür loslassen, die er nie hielt. „Entwertet das Ölen“ trägt nicht. | teilweise | Aenderung und Code: Auflösung nach dem Löser von Schritt B wählen. |
| 90 | Neuer Text 169 Zeichen ohne `//`; Inhalt umstellen auf „Kein Wunder, dass Opa die unbedingt zurückwollte“. | Länge stimmt (169 > 140). Inhalt: „Tasten wie bei Opa“ ist die beabsichtigte leise Vorbereitung auf FI_AUFL_MAX_0170; Geminis Ersatz verliert sie. | teilweise | Teilung vor „Komisch nur“, Vertonung 2/2. |
| 415 | 0970 kommt nicht immer zuerst; beide Reihenfolgen absichern, umsetzen Prio C. | Stimmt: Nil-Szene erst „nach der ersten Fährfahrt“ (`welt_2.gd` Z. 652), Büro-Szene beim ersten Beamtengespräch (`_hermes_im_buero`), ohne gegenseitige Bedingung. Wer erst ins Startbüro geht, hört 0330 und danach am Nil 0970. | Gemini hat recht | Urteil berechtigt, umsetzen, Prio C, beide Richtungen im Code. |
| 427 | Nach 0310 keine freie Phase; „0340/0350 nur bei erneutem Ansehen“ geht nicht. Nicht umsetzen. | Stimmt: FI_WOHN_NAR_0280 bis FI_WOHN_PIX_0410 sind eine durchlaufende Szene, der Zettel ist dort nicht klickbar. | Gemini hat recht | Empfehlung nicht umsetzen, Code und Aufwand leer. |
| 406 | Suche nach der schon gefundenen Zündkapsel ist ein Ablaufbruch; per Code überspringen, Aufwand S, umsetzen C. | Stimmt: `finale.gd` `ansehen_ohrensessel` braucht nur `FI_HILFERUF`, Schritt C geht vor A. Die Riegel-Szene (F1a) spielt 0060 bis 0080 fest. Ein Filter der Liste reicht. | Gemini hat recht | umsetzen, Prio C, Aufwand S, Aenderung konkret. |
| 645 | Gehört zum Spoiler-Block (prüfen), ist deutlicher als 434. | Stimmt: W3_KUCH_PIX_0250 „Vergessene Geburtstage … Ein roter Kreis vielleicht? Ein Kalender?“; 414, 420, 426, 433, 434 stehen alle auf prüfen. | Gemini hat recht | Empfehlung prüfen, Variante 2 DE / 2 EN. |
| 663 | Ebenfalls in den Spoiler-Block; 0170 allgemeiner, 0150 auf Milchpreise kürzen. | Abgleich stimmt. Vorschlag zu 0150 bricht FI_RAET_PIX_0320, das 0150 wörtlich zitiert („Großväter vergessen weiterhin Geburtstage“). | teilweise | Empfehlung prüfen, nur 0170 als Variante (1/1). |
| 432 | FI_RAET_MAX_0175 „Es blinkt immer noch“ muss mit. | Stimmt: `finale.gd` Z. 801 spielt 0175 ab dem zweiten Ansehen. | Gemini hat recht | 0175 in Text_IDs, Text, Vertonung 2/2. |
| 83 | Stufe-3-Hinweis W2_HINT_PIX_0232_2 nennt weiter „wenn der Kaugummi weg ist“. | Stimmt (Skript Welt 2, Abschnitt 29; 0232_2 eigene Aufnahme). Ohne Anpassung lenkt die Hilfe vom Bonus „alle drei Wunderdinge“ weg. | Gemini hat recht | 0232_2 in Text_IDs, Text, 1/1. |
| 260 | „2077“ ist Cyberpunk-Anspielung, nicht umsetzen. | Keine Anspielung im Anspielungsregister; „Türen halten seit Baujahr 2077“ gegen neunzehn Jahre (sechs Stellen) bleibt ein Zahlenfehler. Prio C passt. | Tabelle bleibt | keine |
| 251 | Änderung schwächt die Übertreibung, nicht umsetzen. | P0_WOHN_MAX_0205 ist ein optionaler Zweitklick, „Tatort ruiniert“ ist erkennbar Übertreibung; FI_WOHN_MAX_0130 widerspricht nur schwach. Kein klarer Fehler, eher Entscheidung. | teilweise | Empfehlung prüfen, Prio leer. |
| 428 | Geschmack richtig; Textvorschlag 159 Zeichen ohne `//`. | Länge stimmt (159 > 140). Ob geändert wird, bleibt Geschmack (Tabelle steht schon auf prüfen). | teilweise | Vorschlag mit `//` vor „Bei der Fernbedienung“, Vertonung 2/2. |
| 409 | Tee-Satz passt nicht zu den Inventarzeilen, Paket aus fünf Zeilen. | Pixel frisst Fisch aus Tee und lässt den Tee stehen: das widerspricht P0_INV_MAX_0090/0095 nicht. Tabelle steht ohnehin auf prüfen. | Tabelle bleibt | keine |
| 250 | 140 Zeichen ohne `//` sprengt das Limit. | 140 ist das Repo-Limit (`MAX_BLASE = 140`), Zeile ist zulässig. | Tabelle bleibt | keine |
| 257 | 140 Zeichen ohne `//`. | wie 250. | Tabelle bleibt | keine |
| 264 | 145 Zeichen ohne `//`. | 145 > 140, Teilung nötig. | Gemini hat recht | Teilung vor „Ich benutze ihn“, Vertonung 2/2. |
| 422 | W3_INV_MAX_0135 gibt es nicht, Sprecher ist Pixel. | Stimmt: Sprach-CSV hat nur W3_INV_PIX_0135 (und _2). | Gemini hat recht | Ort_IDs korrigiert. |

## Lücken

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| --- | --- | --- | --- | --- |
| Lücke 1 | Zeldina-Bruch bei Goblin-Weg A vor R9: Turm und Abstellkammern ohne Zeldina erreichbar, sie spricht trotzdem. Prio A. | Stimmt: R11b hängt nur an R10 (`0_abhaengigkeiten.md`), `abstellkammern` erreichbar ab R11b. Vor R9 steht Zeldina nur im Luftschloss (`welt_1.gd` `heimat`), die Ankunftsszene spielt W1_SMAU_ZEL_0050 ohne Bedingung (`room_abstellkammern.gd` Z. 62). W1_TURM_MAX_0110 nennt sie ebenfalls. R11a und R12 brauchen R9, ein Riegel an der Treppe kostet keinen Weg. Demo-Inhalt. | Gemini hat recht | NEU, Prio A: Treppe zu den Abstellkammern erst nach R9, zwei neue Zeilen (2 DE / 2 EN), Code M. |
| Lücke 2 | Softlock an der Sphinx: Baustein „stirbt bei drei Prozent“ nur im Fährmann-Einstieg, den man überspringen kann. | Nicht belegt: `einstieg_faehrmann()` setzt den Baustein bei jedem Gesprächseinstieg, der Fährmann fährt mit und bleibt in allen drei Häfen ansprechbar (`weltdaten_3_welt-2.md`). Wer ihn übersprungen hat, holt den Baustein später nach. | Tabelle bleibt | keine |
| Lücke 3 | FI_KEKSE_DABEI wird schon in Welt 3 gesetzt; im Finale Hundekuchen aus leerer Tasche, Fundkisten-Bonus umgangen. | Im Spiel nicht so: `finale.gd` `_aufloesung` prüft `_hat("omas_kekse")` und setzt den Schalter erst dort. Der Widerspruch steht nur zwischen Skript-Regie (W3_APO_MOR_0420) und Finale-Kopf, ist also Doku. | Tabelle bleibt | keine |
| Lücke 4 | Büroturm vor dem ersten Aufwachen: Wechsel zu Pixel gesperrt, R7 und Budget-Reset unmöglich; 0380 nennt Kalle zu früh. | Nachvollzogen: `buero_50` erreichbar ab R5, kein weiterer Riegel; `wechsel_moeglich` ist bis `W3_ERSTES_AUFWACHEN` falsch, Schütteln im Turm gesperrt (`benutzen_max_kapsel`), Ausgang nur über R7. Der Wecker zwingt nicht zum Aufwachen. Im Spiel noch nicht nachgestellt. | Gemini hat recht | NEU, Prio B: Glaseingang erst nach dem ersten Aufwachen, eine neue Zeile (1/1), Code S. |

## Zählung

- Abweichungen: 25. Gemini hat recht: 11 (19, 255, 254, 415, 427, 406, 645, 432, 83, 264, 422). Teilweise: 9 (655, 266, 87, 86, 248, 90, 663, 251, 428). Tabelle bleibt: 5 (85, 260, 409, 250, 257).
- Lücken: 4 gemeldet, 2 übernommen (Zeldina Welt 1, Büroturm Welt 3), 2 verworfen (Sphinx, FI_KEKSE_DABEI).
- Geänderte Zellen: 69 in bestehenden Zeilen, dazu 2 neue Zeilen (`aenderungen_D2.csv`).
- Empfehlung: 655, 645, 663 von nicht umsetzen zu prüfen; 266, 251 von umsetzen zu prüfen; 415, 406 von prüfen zu umsetzen; 427 von prüfen zu nicht umsetzen. Prio: 255 C zu A, 415 und 406 neu C, 266 und 251 ohne Prio; neu je eine Zeile A und B.
- Vertonung: je Sprache 14 Aufnahmen mehr, davon 6 in Zeilen mit „umsetzen“ (90, 83, 264, zwei neue Zeilen) und 8 nur bei Annahme einer prüfen-Variante (266, 645, 663, 432, 428).

## Fazit

Gemini liegt in Durchgang 2 bei Ablauf- und Codefragen meist richtig und hat drei Tabellenvorschläge gefunden, die im Spiel nicht funktionieren (266, 427, 248), dazu zwei echte Ablaufprobleme, die keine Zeile nannte. Schwächer ist Gemini bei Zeichenlimits und Prioritäten: Es rechnet mit 120 statt den erlaubten 140 Zeichen und will mehrere leise Demo-Funde nach A schieben. Zwei der vier Lücken halten dem Live-Code nicht stand, und bei 655 stimmt zwar die Kritik an der Begründung, die vorgeschlagene Lösung würde aber ein Rätsel zur Pflicht machen.

---

# Abgleich D34: Geminis Gegenprüfung, Durchgang 3 (Sprache P0, W1, W2) und Durchgang 4 (Sprache W3, W4, ZS, FI, SYS, UI)

Quelle: `gemini_re3.txt` (zwei Antwortblöcke mit Inhalt, dazwischen eine Rückfrage ohne Funde). Geprüft an `ALLE_FUNDE.csv`, den Paket-CSVs in `4_sprache`, `2_raetsel`, `3_skript`, dem Glossar in `1_spiel/3_spielsysteme_bedienung.md`, `vertont.csv` / `vertont-en.csv` und dem Live-Code (nur gelesen). Änderungen stehen zellengenau in `aenderungen_D34.csv` (144 Zeilen).

Grundsatz für die Prio, den ich durchgehend angewandt habe: Die Demo besteht laut `5_steam_seite.md` und `4_entscheidungen.md` aus Prolog **und Welt 1**, und die Tabelle setzt Welt-1-Grafik schon auf A. Für Sprache hat sie Welt 1 dagegen nie auf A gesetzt. Echte Sprachfehler (ungrammatisch, Sinnfehler, Glossar- oder Namensbruch) in Prolog und Welt 1 gehören deshalb auf A. Kostenlose UI-Texte: in der Demo und irreführend oder Glossarbruch A, in der Demo kosmetisch B, außerhalb der Demo sachlich falsch B, sonst C.

## Durchgang 3: Abweichungen

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 103 | „Charming distracting.“ ist kaputtes Englisch in der Demo, A statt B | W1_HINT_PIX_0111_2 EN „Charming distracting. I name no names, …“ bestätigt; Welt 1 ist Demo | Gemini hat recht | Prio B → A |
| 104 | Socke heißt bei Max „it“, bei Pixel „she“; Demo, A | W1_STAB_MAX_0565 „It just sorted itself …“, W1_STAB_PIX_0570 „She has just sorted me …“, 0570_2 „I like her.“ bestätigt | Gemini hat recht | Prio B → A |
| 102 | 0415 ungrammatisch, 0414 „paragraph“ statt „Clause“; Demo, A | W1_HINT_PIX_0415 EN „Which ones is on the sign“, 0414 „You've read paragraph 1“ bestätigt; alle acht Zeilen Welt 1 | Gemini hat recht | Prio B → A |
| 95 | „hiss“ kann man nicht stundenlang ansehen; Prolog, A | P0_DACH_PIX_0420_2 EN „Then came the hiss … I watched it instead. For hours.“ bestätigt | Gemini hat recht | Prio B → A |
| 105 | deutsche Satzbauweise im Brunnenwunsch, A | W1_DORF_MAX_0790 DE „Dass Pixel mal still ist.“ / EN „That Pixel shuts up for once.“ bestätigt | Gemini hat recht | Prio B → A |
| 101 | „castle in the clouds“ bricht UI-Raumnamen und Alwins Pointe, A | W1_ANK_TOA_0200 „castle in the clouds“ gegen UI_RAUM_LUFTSCHLOSS „Castle in the air“ und W1_HOGG_ALW_0960 „In a castle in the air. So, nowhere.“ | Gemini hat recht | Prio B → A |
| 107 | „charter“ statt „Fairy Tale Statutes“, Glossarbruch, A | W1_BRUE_WAL_1230 „as the charter says“ gegen UI_OBJ_MAERCHEN_SATZUNG „Fairy tale statutes“ bestätigt. Im Glossar steht der Begriff aber nicht; es ist ein Namensbruch zum sichtbaren Objekt | teilweise | Prio B → A (Begründung Demo und Objektname, nicht Glossar) |
| 277 | EN noch unvertont, vor die Demo-Erstvertonung, A | W1_BRUE_WAL_0222 fehlt in `vertont-en.csv`, DE vertont | Gemini hat recht | Prio C → A |
| 281 | wie 277, „fetch my breath“ | W1_DORF_TOA_0880 fehlt in `vertont-en.csv` | Gemini hat recht | Prio C → A |
| 284 | wie 277, „With a stomach ache“ | W1_BRUE_WAL_0460_2 fehlt in `vertont-en.csv` | Gemini hat recht | Prio C → A |
| 292 | unvertont und Folgezeile von Nr 93 (B) | W1_BRUE_WAL_0260 fehlt in `vertont-en.csv`; Nr 93 führt sie als Folge („Cheesy“) | Gemini hat recht | Prio C → A |
| 109 | 0197 sagt schon „wand“, achoo/atchoo klingt gleich, also V_EN 2; Wortlaut für 1320 fehlt; 0270 unvertont, A | 0197 EN „Give me back my wand! … achoo …“, 0210 „real staff“, 0270 „My staff!“ (nicht in `vertont-en.csv`), 1320 „the staff flies“ | Gemini hat recht | Prio A, V_EN 3 → 2, Zeichen 251 → 179, Wortlaut für 0210, 0270, 1320; 0197 nur Untertitel |
| 113 | Tabellenfassung („man sich … unter die Zunge“) lässt 0225_2 in der Luft hängen | W2_NIL_PIX_0225_2 DE „Ich lege niemandem etwas unter die Zunge.“ schließt an beide Fassungen an; Geminis Fassung „den Leuten … wenn sie tot waren“ ist aber historisch richtig, behält „meistens“ und führt glatter hinein | teilweise | Aenderung auf Geminis DE/EN-Wortlaut, Zeichen 202 → 216 |
| 300 | „Nichts. Fahr.“ ist auch im Deutschen falsch, beide Sprachen ändern, B | Pixel schwebt auf dem Kissen, Max geht (W2_PARA_NAR_0220). „Fahr.“ ist der Herrschaftsbefehl an den Chauffeur („Fahr, James“) und passt zu Pixels Adelston; DE ist kein Fehler | Tabelle bleibt | keine |
| 717 | „expressed itself“ zerreißt den Rückbezug auf „commented“, berechtigt, B | W1_STAB_STA_0222 EN „The spoon hasn't commented yet.“, W1_STAB_MAX_0224 „And how will I know when it's expressed itself?“; DE greift „geäußert/äußert“ auf. Echter Verlust, aber Stil, kein Grammatikfehler | teilweise | Urteil teilweise, umsetzen C, Geminis Wortlaut, V_EN 1 |
| 718 | „Because of an egg / the flat“ sind Interferenz, B, V_EN 2 | W1_THRO_MAX_0020 nach „Who dares … enter“ bestätigt. W1_THRO_ZEL_0040 ist auf „why are you here?“ grammatisch, „About the flat.“ glatter; 0040 fehlt in `vertont-en.csv` | teilweise | Urteil teilweise, umsetzen B, V_EN 1 statt 2 (0040 kostenlos) |
| 441 | „plug out“ gibt es nicht, umsetzen B | P0_DACH_MAX_1840 „I'm not plugging anything in or out.“ ist ein verbreitetes Zeugma, sofort verständlich; die Tabelle hat das als „prüfen“ richtig eingeordnet | Tabelle bleibt | keine |
| 295 | Nr 110 (B) nimmt SPH_0300 schon neu auf, ohne „squelches“ | Nr 110 Text_IDs enthält W2_SPHX_SPH_0300, Aenderung erwähnt „squelches“ nicht | Gemini hat recht | 295 Prio C → B; Nr 110 Aenderung um „It squelches.“ ergänzt |
| 442 | „bag“ in 0225 widerspricht Nr 96 („pocket“ in 0235), beide zusammen, B | Ablauf `2_raetsel/1_prolog_und_welt_1.md`: P2 (Kleiderbügel, Schritt 3) vor der Reisetasche (Schritt 5); „bag“ ist sachlich falsch | Gemini hat recht | Urteil berechtigt, umsetzen B, Verweis auf Nr 96 |
| 308 | Prio muss zu Nr 100 (B, „closedown“) passen | W2_HAFS_PIX_0020 „This is where the broadcast ends, and you do not even know what that is.“; Nr 100 führt sie als Folge | Gemini hat recht | Prio C → B |
| 282 | Vorschlag macht die Regel zur Tautologie und reiht vier -ear-Reime | Regel 2 laut Rätsel „Flasche 2 und 5 haben denselben Inhalt“; das trägt im Vorschlag schon „twins“, „as full as they appear“ ist nur Reimfüller | Tabelle bleibt | keine |
| 305 | „written a whole lot of nothing“ heißt leeres Zeug geschrieben, gemeint ist Schreibblockade | W2_SPHX_MAX_0035 DE „sehr viel nicht geschrieben“, W2_SPHX_PIX_0534 „Schreibblockade“ | Gemini hat recht | Aenderung „Someone's done a whole lot of not writing here.“, Zeichen 88 → 89 |
| 24 | überpriorisiert, B statt A | P0_DACH_OPA_0010 ist die erste Zeile des Spiels, 1 Take; mit den Welt-1-Fehlern auf A gibt es keinen Grund, sie herabzustufen | Tabelle bleibt | keine |
| 708 | Tabelle nennt die betroffene Stelle nicht; DE P0_DACH_OPA_0080 schreibt „ewige“ klein | P0_DACH_OPA_0080 DE „eine ewige Energiezelle“ gegen W3_ANK_MAX_0060 „Ewige Energiezelle“ und UI „Ewige Energiezelle“; UI_OBJ_ENERGIEZELLE EN „Eternal energy cell“ | teilweise | Aenderung verweist auf Nr 361; DE-Untertitel dort mitgenommen (0 Aufnahmen) |
| 273 | keine Zeile beginnt mit „Bei Opa“, EN ohnehin verschieden | P0_TREP_MAX_0115/0120: „Bei Opa“ jeweils im zweiten Satz; EN „With Grandpa“ / „At Grandpa's“ | teilweise | Befund berichtigt, nur DE ändern, V_EN 1 → 0, Zeichen 176 → 92 |
| 271 | „moving box“ verständlich, 6 Takes widersprechen Nr 704, 741 | Unterschied zu 704/741: Zeldina sagt in derselben Geschichte „Removal firms“, W2_HEBL_ARC_0190 spielt auf P0 an; C ist ohnehin Feinschliff | Tabelle bleibt | keine |
| 94 | reiner Geschmack, „got comfy“ funktioniert | P0_WOHN_MAX_0040 EN „Can't science come down? I've only just got comfy.“ klingt für 16 jugendlich und knapp | Gemini hat recht | Geschmack, nicht umsetzen, V_EN 0 |
| 272 | 4 Takes für ein Muster nicht wert; Passiv schwächt 1665 | Muster „Ich hab …“ siebenmal auf dem Dachboden ist nachgezählt; „Das ist … mein größter Beitrag“ trägt auch nach dem Passiv. C ist Feinschliff | Tabelle bleibt | keine |
| 309 | Geschmack; Wortlaut fehlt in der Zelle | Wortlaut steht nur in `gemini/urteil_muster.md` Z. 51, nicht in der Tabelle | teilweise | Aenderung mit konkretem DE/EN-Wortlaut; Empfehlung C bleibt |
| 279 | EN „sucking up“ zu salopp, DE sitzt, nur EN | W1_SCHM_PIX_0300_2 DE „Das ist keine Treue, das ist Anbiederung.“ trägt; die DE-Umformulierung glättet | Gemini hat recht | nur EN „toadying“, V_DE 1 → 0, Zeichen 179 → 66 |
| 293 | Vorschlag schwächt die Pointe und unterstellt frühere Mode | W1_WALD_PIX_0135_2; Vorschlag „hat nichts mehr mit Mode zu tun“ | Gemini hat recht | Geschmack, nicht umsetzen, 0 Takes |
| 294 | „definitely“-Tausch reiner Geschmack | zehn „definitely“ in W1 sind ein echter Übersetzer-Tic; C ist Feinschliff | Tabelle bleibt | keine |
| 287 | widerspricht der Linie zu 704 und 740 | Nr 704 („sunscreen“), 740 („grosses you out“), 741 („guy“) als Geschmack abgelehnt; „rooster“ ist gleich harmlos | Gemini hat recht | Geschmack, nicht umsetzen, V_EN 0 |
| 288 | „to go“ auch britisch geläufig | W1_TAV_MAX_1290; dieselbe Linie wie 704/740/741 | Gemini hat recht | Geschmack, nicht umsetzen, V_EN 0 |

## Durchgang 4: Abweichungen

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 345 | Widerspruch zu Nr 728: Küchen-Rückruf „I call that a bond“ würde zerrissen | FI_RAET_MAX_0140 und W1_STAB_MAX_0550 sagen beide „I call that a bond.“; Nr 728 behält das bewusst, Nr 345 ändert nur die Finalzeile | Gemini hat recht | nicht umsetzen (nur beide zusammen), V_EN 0 |
| 132 | Ersatzpool läuft in der Demo; gleiche Lesart wie Nr 26 (A) | `game/daten/raeume/prolog.json` und `welt-1.json` enthalten SYS_ERS_PIX_0180 im Pool PIX (25 Zeilen) | Gemini hat recht | Prio B → A |
| 133 | „I do not feel addressed“ im Demo-Kernpool | SYS_ERS_PIX_0280 im selben Pool in Prolog und Welt 1 | Gemini hat recht | Prio B → A |
| 461 | Untertitel nicht ohne Prio lassen | UI_SPIELUNTERTITEL steht auf Steam-Seite und Titelbild; „prüfen“ hat in der Tabelle nie eine Prio | teilweise | Aenderung: „vor der Steam-Seite entscheiden“ |
| 134 | Taschen-Überlagerung ist Teil der Demo, A | `spiel.gd` Z. 1567: Reisetasche packen nur in den Zwischenspielen; Wahlfächer öffnen erst nach Welt 1 (Rätseldatei Schritt 5). In der Demo nicht zu sehen | Tabelle bleibt | keine |
| 135 | „Click again“ sehen Controller-Spieler in der Demo | UI_MENUE_HAUPTMENUE_SICHER EN „Click again: …“ in `pausemenue.gd`; Nachbarabfrage sagt „Select“ | Gemini hat recht | Prio B → A |
| 357 | „Help paw“ ist Glossarbruch in der Demo-Oberfläche | Glossar Z. 61: „Pfote (Hilfe) = Paw“; UI_PFOTE „Help paw“, UI_STEUERHILFE_PFOTE „Paw at the top right“ | Gemini hat recht | Prio C → A |
| 354 | „Licenses“ im Demo-Menü, A | bestätigt, aber reine Schreibung | teilweise | Prio C → B |
| 356 | Barrierefreiheits-Option falsch beschrieben, A | UI_OPT_FARBENBLIND_HILFE „Speaker names in speech bubbles“ gegen DE „vor jeder Sprechblase“: ungenau, nicht irreführend | teilweise | Prio C → B |
| 360 | „CapsLock“, „PageUp“ in der Demo, A | bestätigt, kosmetisch | teilweise | Prio C → B |
| 332 | „Wheel of Fortune“ ist geschützter Titel, Glossar schließt ihn aus, B | Glossar Z. 69 ausdrücklich; W4_GLUE_MAX_0420 „The wheel of fortune.“ gesprochen nicht von Großschreibung zu unterscheiden | Gemini hat recht | Prio C → B |
| 457 | DE „das Drehbuch beim Erzähler“ ist klar, nur EN irreführend, B | W4_HINT_PIX_0180 DE nennt den Ort; EN „use the script on the narrator“ klingt nach Inventar-Kombination. Hilfe-Pfote muss eindeutig sein | Gemini hat recht | berechtigt, umsetzen B, nur EN, V_DE 0 |
| 329 | „I was not the biscuit tin“ ist Sinnfehler, B | W4_PIXM_PIX_0050_2 EN bestätigt | Gemini hat recht | Urteil berechtigt, Prio B |
| 330 | Hinweis „from the front“ leitet räumlich fehl, B | W4_HINT_PIX_0910 EN „from the front. Meaning from before. You need a button …“: der zweite und dritte Satz stellen die Richtung klar, Wortspiel geht verloren, Hinweis bleibt brauchbar | Tabelle bleibt | keine |
| 370 | Dachbalken in Welt 1 auf A, Rest B; „Noticeboard“ weicht von UI_OBJ_DORFBRETT ab | UI_OBJ_DORFBRETT EN „Notice board“, Vorschlag für Pinnwand „Noticeboard“; „Lectern“ gegen W2_AGOR_MAX_0080 „speaker's platform“ bestätigt | teilweise | Prio C → B (nicht A), DORFBRETT auf „Noticeboard“ angleichen |
| 362 | „Glasses“ benennt Vorratsgläser falsch, B | UI_OBJ_GLAESER_AUF_DEM_REGAL „Glasses on the shelf“ gegen W3_KUCH_MAX_0700 „Jars with labels“ | Gemini hat recht | Prio C → B |
| 363 | „Rival contestant“ erfindet einen Gegner, B | UI_OBJ_WETTKANDIDAT bestätigt | Gemini hat recht | Prio C → B |
| 364 | Duplikat zu Nr 114 (B) | Nr 114 Text_IDs: „W2_NIL_HER_0975; UI_ZIEL_W2_R3B“, gleiche Änderung | Gemini hat recht | Prio C → B, Aenderung „Duplikat, mit Nr 114 erledigt“ |
| 785 | widerspricht Nr 271 | Nr 785 sagt „nur zusammen mit den Sprechzeilen, sonst keine Änderung“; genau das tut Nr 271. Kein Widerspruch, keine doppelten Kosten (785 hat 0 Takes) | Tabelle bleibt | keine |
| 784 | Doppelzählung mit Nr 451 | 784 lehnt Geminis „Rewire“ ab, 451 behandelt Codex' „switch“; zwei Vorschläge zur selben ID, keine doppelten Kosten | Tabelle bleibt | keine |
| 758 | Begründung „Pixel sagt auch sonst TV“ falsch | Alle Pixel-EN-Zeilen durchsucht: „TV“ außer in Eigennamen (TV guide, Midnight TV) nur P0_HINT_PIX_0235 und W1_THRO_PIX_0590, die Nr 96 und Nr 286 ändern | Gemini hat recht | Urteil falsch → Geschmack, Begründung berichtigt; nicht umsetzen bleibt |
| 361 | mit DE-Großschreibung in P0_DACH_OPA_0080 zusammen, B | siehe Nr 708 | Gemini hat recht | Prio C → B, P0_DACH_OPA_0080 (DE, nur Untertitel) ergänzt |
| 317 | Zielsatz in W3_HINT_PIX_1410_2 wortgleich vertont, Audio wiederverwenden | 1410_2 EN „… He just needs a reason to wake up.“ ist Pixel, vertont; 1415_2 nach Änderung identisch | teilweise | V_EN 1 → 0 (Audio und Mundkurve kopieren); Prio C bleibt, Geminis B ist für „it/he“ zu hoch |
| 333 | Vorschlag bleibt holprig und übernimmt den Zeitfehler | W4_STUD_MAX_0270 EN „nobody hears it, probably for years now“: mit „for years now“ verlangt Englisch Perfekt | Gemini hat recht | Aenderung auf Geminis Fassung, Zeichen 105 → 113 |
| 321 | „L-A-T-E-R“ ist Geschmack | W4_HALL_MAX_0220 EN „L-A-T-E-R.“; „Later.“ ist ein natürlicher Abschied; 0120 „H-O-W D-O Y-O-U K-N-O-W.“ lässt ebenfalls „that“ weg. 1 Take plus Animationsprüfung | Gemini hat recht | Geschmack, nicht umsetzen |
| 338 | W4_FERN_MAX_0200 gehört nicht zum Friedhof; 4 Takes für „offenbar“ | FERN_0200 steht in der Fernsehzeitschrift; im Friedhof sind es zwei „offenbar“ (FRIE_0180, 0190), nicht drei hintereinander | Gemini hat recht | Geschmack, nicht umsetzen, 0 Takes |
| 339 | „Honestly“ Geschmack, inkonsequent zu Nr 759 | Max hat in W4 viermal ein frei eingefügtes „Honestly“ (FERN_0210, SAV_0140, FRIE_0200_2, HALL_0340); Nr 759 ist eine einzelne Pixel-Zeile. Echter Tic, C | Tabelle bleibt | keine |
| 340 | Befund überzeichnet, Geschmack | ZS2_DACH_PIX_0570, 0580, 0596, 0670 sagen alle „vermutlich“ über die Zukunft im selben Pack-Bildschirm; dass 0580 „dort“ statt „In der Zukunft“ sagt, ändert das Muster nicht | Tabelle bleibt | keine |
| 347 | Vorschlag glättet Pixels Zeile | FI_RUF_PIX_0230_2 „Ich sage es fürs Protokoll, und das Protokoll vergisst nichts.“; ZS1_DACH_PIX_0324 liegt weit weg, der Rahmen ist Pixels Stimme | Gemini hat recht | Geschmack, nicht umsetzen, 0 Takes |
| 452 | drei „glaub ich“ normal; Vorschlag „Ich wette“ dupliziert 0745 | Die Tabelle warnt in der Aenderung schon vor „wetten?“ in W3_KUCH_MAX_0745; „prüfen“ lässt die Entscheidung beim Entwickler | Tabelle bleibt | keine |
| 453 | konsistente Figurenstimme | W4_FABR_PIX_0250_2 und W4_HINT_PIX_0140_2 nutzen beide „ungern so deutlich“; Geschmack, bereits „prüfen“ | Tabelle bleibt | keine |
| 459 | Pointe funktioniert | SYS_ERS_PIX_0210_2; Geschmack, bereits „prüfen“ | Tabelle bleibt | keine |
| 460 | Original besser als Vorschlag | SYS_WDH_MAX_0120 und 0160 (Ungeduld/Geduld); Geschmack, bereits „prüfen“ | Tabelle bleibt | keine |
| 325 | 1 Take für ein „of“ lohnt nicht | W4_STUD_PIX_0440_2; „admitting of it“ hieße obendrein „zulassen“ (admit of), der Vorschlag ist selbst schief | Gemini hat recht | Geschmack, nicht umsetzen, 0 Takes |

## Lücken

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| NEU (D3) | W1_LUFT_MAX_0160 „Kidnapped looks different.“ ist Lehnübersetzung, Demo | EN „… moving box under her arm. Kidnapped looks different.“ / DE „Entführt sieht anders aus.“ Verständlich, deutsche Bauweise, kein schwerer Fehler. Die Zeile steckt schon in Nr 271 | teilweise | neue Zeile: umsetzen C, nur zusammen mit Nr 271 (0 zusätzliche Takes) |
| keine (D3) | „four fields“ im Paradeplan weckt Spielfeld-Assoziation | W2_PARA_ZER_0040_2 „Here is the plan, four fields. Fill them.“: „fields“ ist der übliche Begriff für Formularfelder, „Fill them“ macht das eindeutig | Tabelle bleibt | keine |
| keine (D3) | „I saw you seeing it.“ ungrammatisch | W2_PARA_PIX_0210_2 DE „Ich habe gesehen, wie du sie gesehen hast.“: Wahrnehmungsverb mit -ing ist korrekt, die Doppelung ist die Pointe; Geminis „notice“ zerstört sie | Tabelle bleibt | keine |
| NEU (D4) | ZS2_DACH_OPA_0620 „who knows everything better“ ist Lehnenglisch | EN „There's a … lady there who knows everything better.“ bestätigt; keine Tabellenzeile nennt die ID; vertont (1 Take) | Gemini hat recht | neue Zeile: berechtigt, umsetzen B, EN „… who thinks she knows best …“, V_EN 1 |
| keine (D4) | W4_HALL_AGE_0470 „Don't report to me.“ falscher Freund | FBI-Agent: „Don't report to me. I'm not here.“ liest sich im Agenten-Klamauk als „ich bin nicht Ihr Vorgesetzter, ich bin gar nicht da“; trägt | Tabelle bleibt | keine |

## Zählung

Durchgang 3, 34 Abweichungen: Gemini hat recht 20, teilweise 7, Tabelle bleibt 7.
Durchgang 4, 34 Abweichungen: Gemini hat recht 18, teilweise 6, Tabelle bleibt 10.
Zusammen 68: Gemini hat recht 38, teilweise 13, Tabelle bleibt 17.
Lücken: 5 genannt, 2 übernommen (1 berechtigt, 1 teilweise), 3 abgelehnt.

Wirkung auf die Tabelle (umsetzen, vorher → nachher): Prio A 28 → 44 Zeilen, Aufnahmen A DE 1 → 2, EN 3 → 23, Zeichen 377 → 2.041. A und B: 135 → 155 Zeilen, DE 18 → 18, EN 98 → 103. Alles „umsetzen“: 370 → 367 Zeilen (zwei neue), DE 66 → 61, EN 215 → 206, Zeichen 23.440 → 22.059. „prüfen“ 91 → 89, „nicht umsetzen“ 325 → 332.

## Fazit

Geminis stärkster Punkt hält: Die Tabelle behandelt bei Sprache nur den Prolog als Demo, obwohl Welt 1 dazugehört und sie bei Grafik selbst so rechnet; dazu kommen vier noch unvertonte Welt-1-Zeilen, die vor der Erstvertonung kostenlos zu korrigieren sind. Ebenso richtig sind die Abgleichfehler (Küchen-Rückruf Nr 345 gegen Nr 728, Duplikat Nr 364, Nr 295 neben Nr 110, „bag“ in Nr 442 neben Nr 96) und ein Teil der überflüssigen Takes für Geschmacksfunde. Daneben liegt Gemini dort, wo es Demo-Bezug oder Fehler behauptet, die das Material nicht trägt (Taschenhilfe nur in Zwischenspielen, „Fahr.“, „fields“, „seeing“, „report to“), und bei Prio-Forderungen für reine Kosmetik in der Oberfläche.
