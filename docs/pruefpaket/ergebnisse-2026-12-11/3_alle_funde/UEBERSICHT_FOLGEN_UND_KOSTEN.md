# Alle Funde aus Auftrag 1 bis 5: Abgleich, Empfehlung, Folgen und Kosten

Stand 11.12.2026, Spielstand b1183a9a (Paket), Repo main 8791c426. Tabelle: `ALLE_FUNDE.csv` (786 Zeilen, Excel: Semikolon, UTF-8). Sortiert nach Empfehlung und Priorität. Am Spiel ist nichts geändert.

Grundlage: Codex (GPT, Aufträge 1 bis 5) und Gemini (Aufträge 1 bis 5). Funde, die beide an derselben Stelle zum selben Problem haben, stehen als eine Zeile mit Quelle „beide“. Jeder Fund ist am Text, Bild oder Code geprüft. Auftrag 6 (Animationen) fehlt noch: Welt 3, Welt 4 und Finale laufen nach dem Codex-Limit.

## 0. Aktueller Stand nach Geminis Gegenprüfung (alle Durchgänge, 11.12.2026, 23 Uhr)

Gemini hat die Tabelle mit Auftrag 7 vollständig gegengeprüft (Durchgänge 1 bis 5b und ein Nachtrag zu den Minispielen). Jede Abweichung und jeder neue Punkt ist am Material, am Bild oder im Code nachgeprüft. Wo Gemini zu einem schon erfassten Fund neue Informationen hatte (weitere IDs oder Räume, Maße, besserer Vorschlag), ist die bestehende Zeile ergänzt. Eigenständige neue Funde stehen als neue Zeilen. Belege: `..\gegenpruefung\antworten\ABGLEICH_GEMINI_D1_bis_D4.md`, `abgleich_nachlese_D1_D4.md`, `abgleich_D5.md`.

| Durchgang | Abweichungen | Gemini hat recht | teilweise | Tabelle bleibt | neue Punkte übernommen |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 Spiel und Rätsel | 37 | 22 | 8 | 7 | 2 |
| 2 Skript | 25 | 11 | 9 | 5 | (doppelt mit 1 und Nr 75) |
| 3 und 4 Sprache | 68 | 38 | 13 | 17 | 2 |
| Nachlese 1 bis 4 (neue Punkte mitten in den Antworten) | 13 | 10 | | 3 | 1 neue Zeile, 9 ergänzt |
| 5a und 5b Grafik, Minispiele | 73 Einträge (108 Zeilen) | 58 | 13 | 2 | 5 neue Zeilen, 8 ergänzt |

225 Zeilen sind geändert (Spalte `Gegenpruefung`), 10 sind neu. Die Tabelle hat 796 Zeilen. Sicherungen der Zwischenstände liegen als `ALLE_FUNDE_vor_*.csv` daneben.

| Bereich | Funde | umsetzen A | umsetzen B | umsetzen C | prüfen | nicht umsetzen |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Spiel | 14 | 4 | 1 | 1 | 6 | 2 |
| Rätsel | 137 | 5 | 18 | 20 | 15 | 79 |
| Skript | 142 | 2 | 7 | 17 | 31 | 85 |
| Sprache | 276 | 22 | 47 | 80 | 19 | 108 |
| Grafik | 227 | 22 | 46 | 82 | 12 | 65 |
| **Gesamt** | **796** | **55** | **119** | **200** | **83** | **334** |

### Neuvertonung, ganze Zeilen

Gezählt ist je Fund die ganze Zeile mit allen ihren Sprechblasen (Grund-ID und `_2`, `_3` …), soweit vertont, mit vollem Text in DE und EN (`vertonung_nachrechnen.py`, Spalten `Neuaufnahme_DE_Dateien`, `Neuaufnahme_EN_Dateien`, `Zeichen_DE_voll`, `Zeichen_EN_voll`). Jede Sprechblase ist eine eigene Datei mit eigener Mundkurve; Nachbarzeilen einer Szene müssen technisch nicht mit.

| Umfang | Dateien DE | Dateien EN | Zeichen voll | Fish Drama 3, 3 Versuche: regulär / bis 14.12. |
| :--- | ---: | ---: | ---: | :--- |
| nur A | 11 | 40 | 4.100 | 0,65 $ / 0,15 $ |
| A und B | 34 | 153 | 14.600 | 2,25 $ / 0,45 $ |
| alles „umsetzen“ | 79 | 272 | 28.100 | 4,35 $ / 0,90 $ |
| plus alles „prüfen“ | 136 | 369 | 40.400 | 6,25 $ / 1,25 $ |

Sollen Szenen mit Wechselrede am Stück neu, damit Ton und Tempo zusammenpassen: etwa drei- bis fünfmal so viel, höchstens rund 30 $. Deine Hörzeit: A und B etwa 1,5 Stunden, alles etwa 3 bis 4 Stunden.

### Grafik

| Umfang | Layout | nachbessern | neu | Geld |
| :--- | ---: | ---: | ---: | :--- |
| nur A | 8 | 11 | 0 | 1 bis 2 $ Gemini oder 70 bis 110 Meshy-Credits |
| A und B | 20 | 41 | 2 | 2,50 bis 7 $ oder 200 bis 400 Credits |
| alles „umsetzen“ | 33 | 108 | 2 | 5 bis 19 $ oder 370 bis 1.100 Credits |
| plus „prüfen“ | 33 | 119 | 3 | bis 3 $ oder 160 Credits mehr |

Etwa zwei Drittel der Bilder sind Handarbeit in Aseprite ohne Kosten. Meshy: 3.000 Credits je Monat (Neustart am 14.), der Höchstfall passt auch mit doppeltem Puffer hinein. Grafik kostet also praktisch kein Geld, nur Zeit.

### Was die Gegenprüfung an der Grafik geändert hat

- **Blickrichtung beim Betreten (Nr 6):** Max schaut nicht nur im Zauberstab-Laden zur Tür, sondern auch in Taverne, Schmiede, Agora, Stadion, Werkstatt und Orakel-Küche, weil `cq_raum.gd` beim Betreten nur die Position setzt. Statt sieben Einzelwerten eine allgemeine Drehregel.
- **Trollbrücke (Nr 3):** 150 px für Max gehen nicht, er wäre größer als der Troll. Neu: Max 110 bis 120 px, Waldemar 145 bis 155 px, Start bei x etwa 60.
- **Prolog-Einstieg (Nr 373):** Die Liegepose gibt es schon (`_liegen_an`, `max_liegend.png`). Offen ist nur, dass der Fernseher im Prolog läuft, obwohl Regie und P0_WOHN_MAX_0170 „aus“ sagen. Jetzt umsetzen A, Aufwand S.
- **Layoutvorschläge widerlegt:** Bei Nr 2, 32, 35, 36 und 154 hätte die Verschiebung Max genau auf das nächste Objekt gestellt.
- **Schilder:** Wortvorschläge in Hintergrundbildern sind unbrauchbar, weil es keine EN-Fassung der Bilder gibt. Nr 7, 18, 50, 66, 147 und 208 bis 210 bekommen Symbole statt Wörter.
- **Neu:** Max verdeckt in der Orakel-Küche das Kochbuch (B); die Fähre in Syrakus schwebt auf Horizonthöhe (B); in den Minispielen stehen noch graue Platzhalterkästen (B, groß), Sprechtext liegt über den Knöpfen und läuft über den Rand (B), Raumsymbole und Zeiger scheinen durch (C).
- **Offen:** Nr 64, die normale Oberfläche (Raum mit Dialog, Leiste, Menüs, EN), hat Gemini nicht gesehen. Aufnahmen dazu liegen im Paket unter `5_grafik\oberflaeche`.

Die Abschnitte 1 bis 6 unten zeigen den Stand vor der Gegenprüfung.

## 0a. Animationen (Auftrag 6, gegengeprüft mit Auftrag 8, Stand 12.12.2026)

Codex hat alle Animationsbögen geprüft (Prolog bis Welt 3 mit gpt-6.2-astra, Welt 4 und Finale mit gpt-6.3-astra). Gemini 4 Neon hat alle Befunde per API am Bild gegengeprüft (7,22 $). Jede Abweichung Geminis ist danach am Bogen nachgemessen und im Spielcode nachgesehen worden (`..\gegenpruefung_animation\abgleich_AB.md`, `abgleich_CD.md`, `abgleich_EF.md`). Die Befunde stehen als Teil H (Bereich „Animation“) in ALLE_FUNDE.csv, 613 von Codex und 4 neue.

| Abschnitt (erster Auftritt der Figur) | Befunde | A | B | C | nicht umsetzen |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Prolog | 100 | 3 | 19 | 44 | 34 |
| Welt 1 | 105 | 10 | 0 | 44 | 51 |
| Welt 2 | 100 | 0 | 14 | 45 | 41 |
| Welt 3 | 84 | 0 | 13 | 39 | 32 |
| Welt 4 | 166 | 0 | 27 | 42 | 97 |
| Finale | 62 | 0 | 15 | 27 | 20 |
| **Gesamt** | **617** | **13** | **88** | **241** | **275** |

Urteile: 490 berechtigt, 89 teilweise, 21 Geschmack, 17 falsch.

Was der Abgleich geändert hat:

- **Prio A nur, was in der Demo läuft.** Der Abschnitt einer Zeile ist der erste Auftritt der Figur, nicht der Ort, an dem die Animation läuft. Viele Prolog-Zeilen (Opas Gesten, Max' Sneaker und Katapult) laufen erst in Welt 2 bis Finale und sind jetzt B oder C. A haben nur 13 Befunde, die in Prolog oder Welt 1 wirklich zu sehen sind, zum Beispiel Smaugis Sprung beim Hergeben, Humberts Hin- und Herdrehen im Keller, Pixels Schwanz im Ziegenfell.
- **Was nie abgespielt wird, fliegt raus.** Im Code nachgesehen: `ruhe_gemalt` (nur Quellbild), die meisten `_alt`-Fassungen, 44 der 73 Käsemann-Reihen (das Kostüm ist nur im Comic-Kanal aktiv), Wilmas `joggen`, `kalle_ohne_laptop`, mehrere `reden_pose`. Zusammen gut 100 Zeilen auf „nicht umsetzen“. `talk_alt` nicht löschen, `tools/reden_mund.py` braucht sie als Quelle.
- **Falsch gelesen:** Codex hat unter anderem Nudeln für Tränen, Essstäbchen für Finger und einen Fächer an der Schnur für eine dritte Hand gehalten. Gemini lag bei Messungen mehrfach daneben (Smaugi, Schmied, Eimer); dort gilt die Nachmessung.
- **Aufwand:** 37 Befunde sind M statt S. Pixels zu schneller Gang (Nr 825) lässt sich nicht über die Bilddauer lösen, weil der Code die Beinfrequenz ans Lauftempo koppelt; jetzt B, M.

Kosten: kein Geld, keine Neuvertonung, nur Handarbeit in Aseprite. Zeit mit 15 Minuten je S und 1 Stunde je M:

| Umfang | Befunde | davon M | Zeit |
| :--- | ---: | ---: | :--- |
| nur A | 13 | 2 | ca. 5 Stunden |
| A und B | 101 | 22 | ca. 5 Arbeitstage |
| alles „umsetzen“ | 342 | 37 | ca. 14 Arbeitstage |

## 1. Was gefunden wurde

| Bereich | Funde | umsetzen A | umsetzen B | umsetzen C | prüfen | nicht umsetzen |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Spiel (Auftrag 1) | 13 | 2 | 1 | 1 | 6 | 3 |
| Rätsel (Auftrag 2) | 136 | 1 | 16 | 26 | 20 | 73 |
| Skript (Auftrag 3) | 141 | 1 | 7 | 18 | 28 | 87 |
| Sprache (Auftrag 4) | 274 | 6 | 43 | 103 | 21 | 101 |
| Grafik (Auftrag 5) | 222 | 18 | 40 | 87 | 16 | 61 |
| **Gesamt** | **786** | **28** | **107** | **235** | **91** | **325** |

Prio A = vor Steam-Seite und Demo, B = vor Release, C = Feinschliff. „prüfen“ = du entscheidest (Geschmack mit Gewicht oder großer Aufwand).

Urteile: 243 berechtigt, 221 teilweise (Kern stimmt, Schwere oder Vorschlag daneben), 228 Geschmack, 94 falsch. Quelle: 151 beide, 261 nur Codex, 374 nur Gemini. Gemini liefert mehr Funde, aber auch die meisten falschen.

## 2. Was das Umsetzen bedeuten würde

### Neuvertonung

| Umfang | Audiodateien DE | Audiodateien EN | Zeichen neu |
| :--- | ---: | ---: | ---: |
| nur Prio A | 1 | 3 | 377 |
| A und B | 18 | 98 | 9.647 |
| A, B und C (alles „umsetzen“) | 66 | 215 | 23.440 |
| zusätzlich alles „prüfen“ | +43 | +77 | +8.689 |
| **Höchstfall** | **109** | **292** | **32.129** |

Zum Vergleich: vertont sind 6.610 DE- und 6.359 EN-Dateien. Selbst im Höchstfall werden rund 3 % neu aufgenommen. Die meisten Aufnahmen sind EN, weil vor allem Germanismen, Glossarbrüche (Servus, Zapp-O-Mat, aerial) und Pixels Kurzformen im Englischen betroffen sind.

**Kosten Fish Drama 3** (50 $ je Mio. UTF-8-Bytes, bis 14.12.2026 Aktionspreis 10 $), gerechnet mit drei Versuchen je Zeile:

| Umfang | Bytes mit 3 Versuchen | regulär | bis 14.12. |
| :--- | ---: | ---: | ---: |
| A und B | ca. 30.000 | 1,50 $ | 0,30 $ |
| alles „umsetzen“ | ca. 72.000 | 3,60 $ | 0,70 $ |
| Höchstfall | ca. 99.000 | 5,00 $ | 1,00 $ |

Geld spielt also keine Rolle. Was zählt, ist Zeit:
- Texte in Skript und CSV ändern, Sprechanweisung in `docs/audio/betonung/` nachtragen: macht Claude.
- Erzeugen mit `tools/vertonung.py --zeilen …` (DE und `--sprache en`), danach `tools/mund_kurve.py` für die neuen Dateien: macht Claude, etwa 1 Stunde.
- Anhören und Fassung wählen auf der Hörseite: du. Bei allen 281 Dateien rund 2,5 bis 3 Stunden, nur A und B (116) etwa 1 Stunde.
- Untertitel ändern sich automatisch mit dem Text. Einige Funde (z. B. „Topp“, „VRRROOM“, „zu Hause“) ändern nur den Untertitel, ohne Aufnahme.
- UI-Texte sind nicht vertont: Änderungen dort kosten keine Aufnahme.

Tipp: Wenn du Sprachfunde umsetzen willst, lohnt sich ein Lauf vor dem 14.12., solange Drama 3 nur ein Fünftel kostet. Nötig ist das aber nicht, es geht um ein paar Dollar.

### Grafik

| Art | A | B | C | prüfen | Was es heißt |
| :--- | ---: | ---: | ---: | ---: | :--- |
| Layout | 7 | 10 | 15 | 1 | Startpunkt, Skala oder `tiefe` von Max in `tools/layout/<welt>.yaml`, Raum neu bauen (`--cq-bauen --cq-layout=<raum>`). Je Raum wenige Minuten, alle 33 zusammen etwa 3 Stunden mit Bildkontrolle. Kostet nichts. |
| nachbessern | 11 | 27 | 70 | 14 | Bild in Aseprite korrigieren (Naht, fehlende Fackel, Schild füllen, Kontrast, Icon lesbar machen). Je Bild 15 Minuten bis 1 Stunde, für A und B etwa 15 bis 25 Stunden, alles etwa 60 Stunden. Wo Gemini hilft: etwa 0,07 $ je Bild. |
| neu | 0 | 1 | 0 | 2 | Bild neu erzeugen (z. B. Liegepose von Max im Prolog, falls die Regie bleibt). |

Die größte Wirkung bei kleinstem Aufwand haben die Layout-Werte: In rund 20 Räumen verdeckt Max beim Betreten Figuren oder Rätselobjekte, in den Außenräumen von Welt 1 ist er zu klein (Trollbrücke etwa 85 statt 189 Pixel).

### Code und Rätsel

110 Funde mit „umsetzen“ brauchen eine Codeänderung (17 A, 47 B, 46 C), meist kleine Bedingungen, Hinweistexte oder Layout. Größere Punkte stehen unten. Nach den Änderungen: Kopflostests und der Klick-Durchspieltest des betroffenen Abschnitts.

### Zeit grob

| Umfang | Arbeit Claude | Deine Zeit |
| :--- | :--- | :--- |
| nur A (28) | etwa 1 Arbeitstag | Durchsicht, Hörprobe von 4 Dateien, Bildabnahme 18 Bilder: unter 1 Stunde |
| A und B (135) | etwa 5 bis 6 Arbeitstage, die Hälfte davon Grafik | 91 Prüf-Entscheidungen, 116 Aufnahmen anhören, Bildabnahme: etwa 4 Stunden |
| alles „umsetzen“ (370) | etwa 12 bis 15 Arbeitstage | etwa 8 Stunden |

## 3. Prio A, vor Steam-Seite und Demo (28)

**Spiel und Recht**
- Titelabgleich mit „Kid on Couch Quest“ auf Steam (Codex: EU-Markenanmeldung 019443667, nicht selbst nachgeprüft): gehört in die Registersuche S10 und die Anwaltsstunde P1.
- US-Recht und DMCA für Steam (Gemini): Frage für die Anwaltsstunde.

**Prolog: Ablauffehler (nur Code)**
- Gefüllte Tasse beim schlafenden Pixel abstellen überspringt die ganze Weckszene; Pixel spricht danach ohne eingeschaltetes Halsband.
- Kalenderfrage: Pixel antwortet (P0_DACH_PIX_1366), obwohl er noch schläft.

**Sprache**
- P0_DACH_MAX_0692 „Zapp-O-Mat“ statt „Zap-O-Matic“, P0_DACH_MAX_0418 „Antenna“ statt „aerial“, P0_DACH_OPA_0010 „stands at the abyss“: je 1 EN-Aufnahme.
- P0_DACH_PIX_1420 „Ich habe sie alle beschlafen“: ungewollt anzüglich, 1 DE-Aufnahme.
- UI_EPILEPSIE verspricht „Flackern abschalten“, die Option reduziert nur. UI_TELEMETRIE_FRAGE verweist auf „Einstellungen“ statt „Optionen“ und verspricht „nichts über dich“. Beide nicht vertont.

**Grafik (Demo und Screenshots kommen aus Prolog und Welt 1)**
- Layout: Thronsaal, Dachboden, Trollbrücke, Dorfplatz, Wasserschloss, Zauberstab-Laden, Bergwerk.
- Nachbessern: Naht im Bergwerk, Abstellkammern (50,6 % des Bildes ändert sich, Fackel fehlt), Luftschloss-Kritzelei, Märchen-Satzung, Kalender, Schmiede-Ziege (Werkzeug liest sich als Horn), Teetasse ohne sichtbaren Thunfisch (erstes Inventarrätsel), Handy-Icon, Wohnzimmer, leere Schilder in Welt 1.

## 4. Wichtige Punkte aus B

- **Neue Sackgasse in Welt 3** (Gemini, im Code belegt): Wer nach der roten Pastille in den Büroturm geht, bevor Max einmal in der Basis aufgewacht ist, kommt nicht weiter, weil `wechsel_moeglich` in `welt_3.gd` den Figurenwechsel bis W3_ERSTES_AUFWACHEN sperrt. Lösung: Ausnahme für buero_50. Noch nicht nachgespielt.
- **Brennspiegel in Welt 2**: Die Folgezeile W2_DUEL_MAX_0265 und der Bonus „alle drei Wunderdinge behalten“ sind nie erreichbar, weil der Auslöser verlangt, dass der Kaugummi schon weg ist.
- **Pixel in der Welt-3-Simulation**: Er steht sichtbar im Raum, obwohl er dort nur Stimme ist; in der Kühlung steht Max statt Pixel. Begleiter-Logik in `spiel.gd`.
- **Goldene Fernbedienung**: Max erkennt sie in Welt 4 schon als Opas Fernbedienung (W4_STUD_MAX_0430), die Überraschung im Finale ist weg.
- **Handy in Welt 3**, obwohl man es in Welt 2 verlieren kann.
- **Hänger mit neuer Pfoten-Zeile**: Maklerin W1 R9, Sphinx W2 R8, Sandalen W2 R12, Keller W4, Hyäne W4 R4.
- **Englisch**: „Servus“ statt „Greetings“ (11 Aufnahmen), Pixels Kurzformen (rund 20), „a chewing gum“ (6), „creaming his bald head“, „recognition dish“, ungrammatische Zeilen.
- **„Fleischfarben“** (W4_STUD_WET_0650, „flesh tone“): beide Modelle, Vorschlag „Lachsrosa“.
- **Zustandsbilder**, die die ganze Umgebung mitverändern: Sphinx, Stadion-Parade, Dachboden-Luke und Sessel. Montagespuren: Nebelmaske Spukhaus, Kugel auf der Sphinx, Naht Fondue-Fabrik.
- **Rätselinformation**: Graustufen-Testbild (linker Balken wie die Wand), leeres Applaus-Schild, Friedhofstor sieht nicht offen aus, Essig- und Traubensaftkrug gleich.

## 5. Deine Entscheidungen (Auswahl aus „prüfen“)

- Kuchen- und Geburtstags-Twist: Wie offen darf er vorher angedeutet werden? Fünf Stellen hängen daran.
- Prolog-Einstieg: Regie sagt „Max liegt auf dem Sofa, Fernseher aus“, im Spiel steht Max und der Fernseher läuft. Regie anpassen (nicht vertont) oder Liegepose neu zeichnen.
- Zelda-Zitat FI_RIEG_MAX_0155 „It's dangerous to go alone“: Ersatztext liegt vor.
- „biscuit jar“ statt „biscuit tin“ (16 EN-Aufnahmen) und „Batbloke“ statt „Fledermann“ (6).
- W4_STUD_PIX_0420 „Backofen, Vorheizen“ aus der Pflichtsequenz in ein freiwilliges Ansehen verschieben.
- Wartezeiten der Pfote (30 und 60 Sekunden): hängt am Fremdtest F1.

## 6. Was nicht umgesetzt werden sollte (325)

Vor allem Gemini-Funde, die am Material nicht halten:
- abgeschnittene Pfoten-Hinweise: Die Folgeblasen laufen im Spiel mit, nur das Paket zeigt die erste Blase;
- „Hinweis erst bei Besitz“: `zustand.gd` verlangt nur Erreichbarkeit;
- im Glossar festgelegte Begriffe („mandatory pocket“, „model coat hanger“);
- überstrenge britische Regeln;
- KI-Klang-Muster, die Genre-Stil sind;
- Grafikdetails, die da sind (Fledermanns Zylinder, Pixels Halsband);
- bewusst flache Simulation und Sitcom.

## Dateien

- `ALLE_FUNDE.csv`: die Tabelle (Spalten Nr, Bereich, Auftrag, Abschnitt, Ort_IDs, Quelle, Schwere je Modell, Befund, Urteil, Empfehlung, Prio, Änderung, Text_IDs, Vertonung DE/EN, Zeichen, Grafik, Code, Aufwand, Teil).
- `teil_A.csv` bis `teil_D.csv`: Einzelteile, `zusammenfuehren.py` baut daraus die Tabelle neu.
- Einzelurteile zu Gemini: `..\gemini\GESAMTBERICHT_gemini_pruefung.md`.
