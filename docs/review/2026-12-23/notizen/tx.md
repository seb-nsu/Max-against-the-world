# Notiz Text-Prüfer (tx), Review 23.12.2026

Stand: abgeschlossen. Geprüfter Stand `main` f5429588. Alles in dieser Notiz ist **nur gelesen** (Texte, Skript, Daten); gespielt habe ich nichts, geändert auch nichts. Was im Spiel wie aussieht, steht in den Notizen `fi.md`, `w4a.md`, `w4b.md`.

## Kurzfassung

- Welt 4 und das Finale sind textlich in gutem Zustand. Fast alle Vorschläge vom 21.11. und aus dem Prüfpaket vom 11.12. sind umgesetzt (Abschnitt E). Kein kritischer Fund.
- 16 Funde: 0 kritisch, 2 wichtig, 14 kosmetisch.
- Wichtig: Zappmanns „1977 ist verziehen“ wird im Finale ausgerichtet, aber Opa reagiert nicht (R6-TX-01). Und: Angezeigte Erzählzeilen sind an 15 Stellen Drehbuch-Sprache („Schnitt.“, „Foto 1: … Unterschrift: …“, „Der Spieler wählt.“) (R6-TX-02). Beides lässt sich ohne Neuaufnahme beheben, weil Erzählzeilen nicht vertont sind.
- Ton am Text: 0 veraltete Aufnahmen, 0 fehlende Dateien bei sprechenden Figuren (DE und EN).

## Was geprüft wurde und wie

- Gelesen: `docs/01-konzept.md` ganz, die Szenen-Prosa von `docs/skript/welt-4.md` und des Finale-Teils von `docs/skript/zwischenspiele-und-finale.md`, Schluss von Welt 3 (`W3_KERN_*` ab 0410, `W3_ENDE_*`) und Zwischenspiel 3 (`ZS3_*`, nur Deutsch) als Anschluss.
- Wortlaut: jede Zeile `W4_*` (1365 Blasen) und `FI_*` (416 Blasen) in Deutsch und Englisch aus `game/lokalisierung/texte.csv`, raumweise, mit der Regie-Spalte des Skripts daneben (`werkzeuge/tx_block.py`).
- Skript gegen CSV: `tx_block.py --abweichung` meldet für `W4_`, `FI_`, `ZS3_` keine fehlende Zeile und keine Textabweichung.
- Zählungen: `werkzeuge/tx_zaehlen.py` (Baupläne und Wörter je Abschnitt, mit `--ids` die Zeilen, mit `--raeume` Sprecheranteile).
- Ton: `werkzeuge/tx_ton.py` (Prüfsummen aus `docs/audio/vertont.csv` und `vertont-en.csv` gegen den heutigen Sprechtext, Dateien unter `game/audio/stimmen/de|en`).
- Bekanntes: `docs/pruefpaket/ergebnisse-2026-12-11/3_alle_funde/ALLE_FUNDE.csv` (164 Reihen nennen `W4_`- oder `FI_`-Zeilen; alle gelesen), `docs/entscheidungen.md`, `docs/offene-punkte.md`, `docs/anspielungsregister.md`, die Notizen der Spielprüfer. Was dort als „nicht umsetzen“ entschieden ist, steht hier höchstens als Verweis, nicht als Fund.
- KI-Klang-Katalog: humanizer-de (README und `SKILL.md`, außerhalb des Repos abgelegt), dazu die Baupläne aus dem Review vom 21.11. Maßstab wie dort: Ein einzelnes Signal ist kein Fund, erst die Häufung; Figurenstimmen sind ausgenommen.

## A. Handlung

### Roter Faden Welt 3 → Welt 4 → Finale

Der Faden hält. Der Prolog nennt den vierten Gegenstand beim Namen (`P0_DACH_OPA_0080` „viertens die Goldene Fernbedienung“). Zwischenspiel 3 gibt Kanal, Warnung und einen ersten Riss in Opas Geschichte (`ZS3_DACH_OPA_0620` „Dort hat mal jemand etwas verloren … Es gehört mir. Irgendjemandem.“, `0640` „Mann im Glitzersakko: Nicht hinsetzen!“). Welt 4 löst das Stück für Stück ein, das Finale dreht alles um.

### Auftrag und Motivation in Welt 4

Seit dem 21.11. erledigt. Max erfährt im ersten Raum, was er sucht und bei wem:

| Wann | Zeile | Wer sagt was |
| --- | --- | --- |
| Testbild, Ankunft | `W4_TEST_MAX_0092`, `W4_TEST_FLI_0094`, `0098` | Max: „Wir suchen Kanal 999.“ Flimmer: „Da sendet der Chef. Zappmann. Der hat was Goldenes, das ihm nicht gehört, und einen Sender, der in keinem Programm steht.“ Dazu der Weg: Tasten sammeln. |
| Rauschen | `W4_RAU_FLI_0270` | „Ich hab ihn nie aufstehen sehen.“ Das Sofa-Motiv ist gesetzt. |
| Halle, Lichterkette | `W4_HALL_OPA_0100`, `0130`, `0170` | Opa bestätigt: Kindersendung 1977, „KENNE IHN. LANGE GESCHICHTE.“, „FERNBEDIENUNG HOLEN. DANN WERBEBLOCK. WIE IMMER. UND MAX. NICHT HINSETZEN.“ |
| Studio | `W4_STUD_ZAP_0050` ff. | Zappmann bietet das Sofa an; Max' eigene Schwäche ist der Gegner. |

Die Motivation von Max trägt: Er lehnt das Sofa nicht aus Pflicht ab, sondern weil er sich wiedererkennt (`W4_STUD_MAX_0110` „Ich kann nicht aufstehen. Ich will auch nicht. Das ist das Schlimme.“).

### Aufbau der Enthüllungen

| Enthüllung | Vorbereitet in | Aufgelöst in | Urteil |
| --- | --- | --- | --- |
| Wer Zappmann ist | `RAU_FLI_0270`, `GLUE_GER_0390`, `HALL_OPA_0100/0130`, Porträt `EMPF_MAX_0250` („Intendant seit 1988. Davor: siehe Kellerarchiv.“), Band `ARCH_MAX_0070` | Studio: `STUD_ZAP_0240` („Seit dem Samstag mit dem Teig.“), `0370`, `0390_2` | Gut gestaffelt: erst Gerücht, dann Opa, dann Beweis, dann er selbst. |
| Puppenstube 1977 und Opa | `HALL_OPA_0100`, `ARCH_MAX_0075` (Stern über dem i), `STUD_MAX_0400` „Der Teig?“ / `ZAP_0410` „Lange Geschichte. Frag ihn.“ | `FI_AUFL_OPA_0280` bis `0290_2` (Bastel-Onkel, Ofen explodiert live, „seitdem backe ich nur noch heimlich“) | Der beste neue Inhalt des Finales. Die Rückgabe der Versöhnung verpufft (R6-TX-01). |
| Backofen | Pixels Zählen seit ZS1, `RAU_NSP_0170` (Ofen auf dem Dachboden), `SIT_VAT_0340` (Folge 87), `KAPI_PIX_0040` („dein Großvater backt einen –“, Amboss), `HALL_OPA_0230` VORHEIZEN, `STUD_PIX_0420` | `FI_DACH_PIX_0160`, `FI_AUFL_OPA_0100` ff. | Für den Spieler ist der Ofen spätestens in Kapitolis klar. Das ist gewollt und trägt, weil das Finale nicht „was ist es?“ fragt, sondern „warum?“. Pixels Aufzählung im Studio liegt seit dem Prüfpaket (Nr. 435) nicht mehr in der Siegszene, sondern auf dem zweiten Ansehen der Fernbedienung. Gut. |
| Omas Geburtstag | Kalenderkreis (Prolog, ZS3), `RAU_NSP_0150` („Großväter vergessen weiterhin Geburtstage“), `RAU_PIX_0160_2` | `FI_RAET_PIX_0320`, `FI_AUFL_OPA_0330` bis `0370` | Das eigentliche Warum (Opa traut sich nicht in den Supermarkt: „die Schlange an der Kasse, die Parkplätze, die Leute“) kommt erst hier und ist menschlich statt nur albern. Stark. |
| Milch | `RAU_PIX_0240`, `RAU_FLI_0250`, `KAPI_PIX_0070_2`, `STUD_ZAP_0050_2`, `STUD_PIX_0450` | `FI_WOHN_OMA_0040` bis `PIX_0060`, `FI_WOHN_MUT_0270_2`, Supermarkt | Sechs Stellen in Welt 4, zehn im Finale. Nicht zu viel: In Welt 4 ist es Pixels Wunsch, im Finale wird daraus Max' Entscheidung. |

### Offene Fäden aus allen Welten

| Faden | Fundstelle im Finale | Stand |
| --- | --- | --- |
| Zeldina | `FI_RUF_ZEL_0040` ff., `FI_AUFL_OMA_0430`/`ZEL_0440`/`OMA_0450` („Du bist also die Neue.“ / „Ich suche nur eine Wohnung.“ / „Der Dachboden wäre frei.“), `FI_WOHN_PIX_0140/0145`, Foto 2 | eingelöst, mit eigener Pointe |
| Toadi | `FI_RUF_TOA_0050`, `FI_ABSP_TOA_0020` („deine Milch ist in einem anderen Supermarkt“) | eingelöst |
| Archimedes, Ramses, Hermes | `FI_RUF_ARC_0120`, `RAM_0130`, `HER_0140`, Foto 3 | eingelöst (je eine Zeile, reicht) |
| Kalle | `FI_RUF_KAL_0200` bis `0220`, Foto 1 | eingelöst |
| Modell 08/15 | `W3_ENDE_HAU_0070` → `FI_RUF_HAU_0170`, `FI_RAET_HAU_0120`, `FI_AUFL_HAU_0020/0470`, `FI_WOHN_MAX_0150/0155`, `FI_WOHN_HAU_0390` | eingelöst, nur mit `W3_FREUND_0815` |
| Flimmer | `FI_RUF_FLI_0250`, Foto 1 | eingelöst |
| Gerd | `FI_RUF_GER_0260` | eingelöst (eine Zeile, in der Stimme) |
| Zappmanns Zettel | `FI_RUF_NAR_0280` („Bin aufgestanden. Z.“), `FI_RUF_MAX_0290` („Gut. Gut für ihn.“) | eingelöst, eine der schönsten Stellen |
| „1977 ist verziehen“ | `W4_STUD_ZAP_0390_2` → `FI_AUFL_MAX_0295` | ausgerichtet, **ohne Antwort** (R6-TX-01) |
| Kalenderkreis | `FI_AUFL_OPA_0330` | eingelöst |
| WLAN-Passwort | `FI_WOHN_MAX_0200`, `OPA_0210`, `NAR_0280_3`, `OPA_0290`, `NAR_0300`, `OPA_0340`, `MAX_0350`; `FI_ABSP_PIX_0200` | eingelöst durch Verzicht. Das Passwort selbst bleibt ungenannt („etwas mit vielen Zeichen“); „Kuchen123“ aus ZS3 wird nicht mehr aufgegriffen. Das stört nicht. |
| Einkaufsliste | `FI_WOHN_MAX_0160`, `FI_WOHN_MUT_0260/0270` | eingelöst |
| Pixels Wünsche | `W4_STUD_PIX_0450`, `FI_WOHN_MAX_0160/0165` („Nächstes Jahr: Sofa für zwei.“), `FI_WOHN_PIX_0170` | eingelöst |
| „in einem anderen Schloss“ | `W4_GLUE_GER_0240`, `W4_BONU_GER_0230` (zurückgenommen), `FI_ABSP_TOA_0020`, `FI_ABSP_MAX_0030` („Natürlich ist sie das.“, Echo von `W4_GLUE_MAX_0250`) | eingelöst, sauber gesteigert |
| Milch-Werbeblock | `W3_ENDE_MAX_0120`, `ZS3_DACH_PIX_0020`, `FI_DACH_NAR_0010`/`PIX_0020`, `FI_WOHN_PIX_0060`, `FI_SUPM_MAX_0060/0065` | eingelöst |
| VORHEIZEN | `ZS3` Kochbuch, `W4_HALL_OPA_0230`, `W4_HALL_AGE_0430`, `FI_AUFL_MAX_0300` | eingelöst, aber nur in einer Sammelzeile (R6-TX-03) |
| Reiseposter, Kiste mit 17 Fernbedienungen | `P0_DACH_MAX_0930/1660`, `ZS3_DACH_MAX_0330` → `FI_AUFL_MAX_0300` | nur behauptet („Deshalb …“), an der falschen Stelle (R6-TX-03) |
| Hologramm „Hilf mir, Max“ | `FI_AUFL_PIX_0240_2` | Pixel stellt die Frage, Opas `0230` hat sie kurz davor beantwortet („Ich war schon mal drin.“). Reicht. |
| Omas Kekse / Hundekuchen | `FI_RIEG_MAX_0250` ff., `FI_AUFL_MAX_0510` bis `PIX_0540` | eingelöst |
| Kochlöffel („Bindung“) | `FI_RAET_MAX_0140` | eingelöst |
| „Prospekte“-Stapel | `ZS3_DACH_PIX_0650_2` → `FI_AUFL_PIX_0310` | eingelöst |
| Waldemar | `FI_ABSP_WAL_0160` bis `0190_2` | eingelöst als Lied (laut Skript „Entwurf“, bewusst nicht vertont; laut `fi.md` im Spiel nicht zu sehen) |

Liegen geblieben ist damit nur die Antwort auf „1977 ist verziehen“. Reservezeilen ohne sicheren Auftritt (nur gelesen, nicht nachverfolgt): `FI_HINT_PIX_0200` bis `0220`, `FI_INV_*`.

### Wirkung des Schlusses

- **„Ich hol sie.“ (`FI_WOHN_MAX_0310`) trägt.** Der Satz ist kurz, das Bezugswort (Milch) liegt eine Zeile zurück bei der Mutter (`FI_WOHN_MUT_0270_2`), und Pixels Sturz (`NAR_0320`, `PIX_0330` „Hat das jemand aufgenommen?“) nimmt der Szene das Pathos. Auch das Englische stimmt („I'll get it.“).
- **Am stärksten** ist die Stelle davor: `FI_AUFL_MAX_0372` bis `0376` („Du hättest mich auch einfach fragen können …“ / „Und was hättest du gesagt?“ / „… Nein. Wahrscheinlich nicht.“). Hier wird Max' Entwicklung gezeigt statt erzählt.
- **Supermarkt:** `FI_SUPM_MAX_0080`/`0080_2` („Kein Rauschen, kein Kanal, nur eine Tür, die von selbst aufgeht. // Zum ersten Mal heute will niemand was von mir.“) ist ein ruhiger, richtiger Schlusston.
- **Pixels letzter Satz** (`FI_ABSP_PIX_0200`, `0200_2`) funktioniert als Lacher nach dem Lied („Ich brauche einen Moment. Oder eine Dose.“).
- **Zu oft erklärt:** Dass Max freiwillig aufsteht und das Passwort liegen lässt, wird siebenmal benannt: Erzähler (`NAR_0300` „Er nimmt ihn nicht.“), Opa (`0340` „Du hast es ja gar nicht genommen.“), Max (`0350`, die Quest-Regel), Oma (`0360`), Foto 5 („Er holt sie.“), Waldemar (`0190` „wer heute noch sitzt, der steht morgen auf“), Pixel (`0200` „Freiwillig. Ohne Passwort.“). Einzelne Stellen sind schon entschieden (Prüfpaket Nr. 427 bleibt; Nr. 408 und 598 „prüfen“). Neu und kostenlos zu beheben ist nur die erste: Der Erzähler nimmt Opas Zeile vorweg (R6-TX-04).
- **Verpufft:** „1977 ist verziehen“ (R6-TX-01). Der Amboss-Rückruf kommt im Finale zweimal (`FI_DACH_PIX_0160_2/3` und noch einmal `FI_AUFL_MAX_0250`/`PIX_0260`); beim zweiten Mal ist er nur noch Wiederholung (R6-TX-04).

## B. Dialoge

### Stimmtabelle (Welt 4 und Finale)

Kennzahlen aus `texte.csv` (Deutsch): Blasen, Wörter je Satz, Anteil Ausrufe.

| Figur | Zahlen | Woran man sie erkennt | Wo sie aus der Rolle fällt |
| --- | --- | --- | --- |
| Max (W4) | 618 Blasen, 6,8 Wörter, 0 % Ausrufe | Vergleiche aus Handy und Schule (Gruppenanruf, Follower, Referat, Handyvertrag, Klassenchat). Zeigt Entwicklung in halben Sätzen (`FRIE_MAX_0320`, `EMPF_MAX_0320`). | Sentenzen im Pixel-Ton: `FERN_MAX_0220` („Wer sich nicht ins Programm schreibt, will nicht gefunden werden.“). `STUD_MAX_0350` diktiert sich die Lösung (entschieden, Prüfpaket Nr. 582). |
| Max (Finale) | 133 Blasen, 5,5 Wörter | Kürzer, ruhiger, am Ende fast wortkarg. Das passt zur Figur. | Spiele-Vokabular gehäuft (R6-TX-05). |
| Pixel | W4 397 Blasen, 7,2 Wörter; FI 101, 5,9 | Gewählte Sprache, Vorfahren, Thunfisch, „junger Mann“ (W4 viermal gesprochen, FI dreimal), im Englischen ohne Kurzformen (nachgezählt: keine in W4 und FI). | „dein Opa“ siebenmal neben „dein Großvater“ neunmal; „Endgegner“ (`W4_HALL_PIX_0150`), „Ich spoilere nicht“ (`W4_STUD_PIX_0420_2`) sind Max' Wörter (R6-TX-07). |
| Flimmer | 21 + 1 | Dopplungen („Hallo-hallo-hallo“, „Nie-nie-nie“), „Zschh“, Selbstbild als Störung (`TEST_FLI_0075`). | nirgends |
| Gerd Glück | 50 + 1, 75 % Ausrufe | Verkauft alles, „Nur für kurze Zeit!“ (dreimal in W4, einmal im Finale als „Gerd-Glück-Dietrich“). | nirgends; im Englischen eine Pointe falsch (R6-TX-10) |
| Kommissar | 25, 4,7 Wörter | Kurze Sätze, „Ich hätte da noch eine Frage“ (dreimal von ihm, zweimal von Max zitiert). | nirgends |
| Erzähler der Savanne | 16 | Dritte Person, Flüsterton („Das Männchen …“). | nirgends |
| Sitcom-Familie | Vater 24, Mutter 13, Sohn 11 | Vater: Kekse, Folge 87. Mutter: hat recht. Sohn: Vertrag, „cool“. | nirgends |
| FBI-Agent | 19, 3,8 Wörter | Telegrammstil, alles ist ein Code. | nirgends |
| Siegfried, Fledermann, Wilma | 12, 12, 17 | müde / laut (78 % Ausrufe) / als Einzige vernünftig | nirgends |
| Dr. Werbepause | 10, 60 % Ausrufe | Großbuchstaben, Befehle. Von Gerd unterscheidbar (Gerd wirbt, Werbepause befiehlt). | nirgends |
| Empfangsdame | 11, 0 % Fragen | Fragt ohne Fragezeichen, denkt den Code. | nirgends |
| Zappmann | 18 | Showsprache bis zur Pause, dann ein leiser Satz (`STUD_ZAP_0370` „Null. Niemand. Nicht mal ich.“). | nirgends |
| Opa (Lichterkette) | 6, 2,1 Wörter | Großbuchstaben, Telegramm. | nirgends |
| Opa (Finale) | 50, 3,7 Wörter, 27 % Ausrufe | Weltherrschafts-Doppelsinn („Das Werk“, „dann ist alles anders“), danach kleinlaut. „Ich war effizient.“ | nirgends |
| Oma | 21, 4,3 Wörter | Knapp, trocken, „Konrad.“ (sechsmal). | nirgends |
| Zeldina | 16 | Wohnungsmarkt (sieben ihrer Zeilen). Dicht, aber jede Zeile mit neuer Pointe, und Oma löst es ein. | nirgends |
| Modell 08/15 | 8, 3,4 Wörter | „Servus“, „ordnungsgemäß“, grüßt Türen. | im Englischen fehlt der Österreich-Anker für Pixels Hinweis (R6-TX-12) |
| Mutter | 5 | Zwei Sätze, Einkaufsliste. | nirgends |
| Waldemar | 8 | Regeln als Liedtext. | nirgends |

### Dialoge je Raum

| Raum | Stimmen, Rhythmus | Beste Stelle | Auffällig |
| --- | --- | --- | --- |
| Testbild | Flimmer trägt die Einführung, der Auftrag fällt früh. | `TEST_FLI_0080` („Schöne Gegend, wenig Nachbarn.“) | EN `TEST_FLI_0098` „butt-buttons“ (R6-TX-11). Regie zu `TEST_PIX_0370` noch „springt ins Rauschen“ (R6-TX-15). |
| Rauschen | Regeln als Gespräch, Nachrichtensprecher als Vorahnung. | `RAU_FLI_0250` („Da wird man nur hingeschickt.“) | `RAU_NSP_0170` „In einem Dachboden“ (R6-TX-08). Häufung der Vorzeichen ist bekannt (Prüfpaket Nr. 663). |
| Glücksrad, Bonusrunde | Gerd in kurzen Schlägen. | `BONU_GER_0230` / `BONU_PIX_0240` (der Dauersatz wird zurückgenommen) | EN `GLUE_GER_0045` (R6-TX-10). |
| Programmzeitschrift | Max allein, Ansehen-Zeilen. | `FERN_MAX_0190` | Dichteste Stelle für Sentenz und „offenbar“ (Abschnitt C). |
| Sitcom-Küche | Jede Antwort mit zweiter Pointe, Lacher als Takt. | `SIT_SOH_0560` / `SIT_VAT_0570` (Folge 87) | Zweimal „kein X, das ist Y“ auf drei Zeilen (`SIT_MAX_0210`, `0240`) (R6-TX-06). |
| Savanne, Verhöre | Erzähler und Kommissar sofort erkennbar. | `VERH_ERZ_0405` | Dreimal „Sogar …“ am selben Drehbuch (`VERH_MAX_0255`, `0270`, `0275`) (R6-TX-06). Blase bricht mitten im Satz (`VERH_HYA_0440`) (R6-TX-09). |
| Friedhof | Max gegen die Choreografie, Pixel stichelt. | `FRIE_MAX_0320` | `FRIE_PIX_0145_2` unklarer Bezug (R6-TX-08). Dreimal „offenbar“ ist entschieden (Nr. 338). |
| Keller, Halle | Pixel erklärt das Genre, Opa telegrafiert. | `HALL_MAX_0180` („Nicht hinsetzen. Er kennt mich echt zu gut.“) | `HALL_PIX_0250` weiter drei Blasen (Abschnitt E). |
| Kapitolis, Fabrik | Drei Helden mit je einem Tick. | `KAPI_PIX_0040` mit Amboss | `FABR_MAX_0050` Füllwort-Stapel (R6-TX-08). Fabrik hat die höchste Bauplan-Dichte. |
| Werbespot-Set | Vier klare Schritte. | `WERB_MAX_0480` („Endlich mal eine ehrliche Drohung.“) | zweithöchste Bauplan-Dichte, einzeln aber gute Zeilen |
| Empfang, Archiv | Ton kippt von laut zu still. | `EMPF_EMP_0080`, `ARCH_MAX_0075` (Stern über dem i) | – |
| Studio | Showsprache gegen einen Satz ohne Show. | `STUD_MAX_0110`, `STUD_ZAP_0370` | `STUD_NAR_0130` Regiesatz (schon R6-W4-217), weitere Erzählzeilen in R6-TX-02. |
| Finale Dachboden, Riegel | Opa laut im Doppelsinn, Oma von unten. | `FI_RIEG_OMA_0070` („Ich zähle nicht bis drei. Ich komme einfach.“) | Drei Spiele-Vergleiche im selben Raum (R6-TX-05). |
| Finale Hilferuf | Reihum je eine Zeile pro Welt. | `FI_RUF_NAR_0280` / `MAX_0290` | – |
| Finale Rätsel | kurz, Opa schreit, Pixel rät. | `FI_RAET_HAU_0120` („Servus, Tür.“) | `FI_RAET_NAR_0260` „Der Spieler wählt.“ (R6-TX-02) |
| Finale Auflösung | Ruhig, Frage und Antwort. | `FI_AUFL_MAX_0200_3` / `OPA_0210`, `0340` / `0350`, `0372` bis `0376` | R6-TX-01, R6-TX-03 |
| Wohnzimmer, Supermarkt, Abspann | Alle Figuren je ein Auftritt. | `FI_WOHN_OMA_0360`, `FI_SUPM_MAX_0080` | R6-TX-02 (Fotos), R6-TX-04 |

### Widersprüche

Zeitangaben, Namen und Wissen der Figuren habe ich quer gelesen. Gefunden:

- Keine harten Widersprüche mehr. 1977 (Puppenstube), 1988 (Intendant, Code, Gerds Dienstantritt), 20:15 / „gestern um Viertel nach acht“, Folge 112 und Folge 87 sind überall gleich. Das Baujahr des Roboters stimmt jetzt (2080, `FI_RAET_HAU_0120`).
- Die Goldene Fernbedienung: In Welt 4 hält Max sie für ein Artefakt und wundert sich nur über die Tasten (`W4_STUD_MAX_0430_2`, `W4_FERN_MAX_0125`); im Finale passt dazu `FI_DACH_MAX_0150` und `FI_AUFL_MAX_0170`. Der alte Widerspruch (ND-D-03, Prüfpaket Nr. 90) ist damit weitgehend weg; `W4_STUD_MAX_0020` („Sie haben Opas Fernbedienung, die goldene“) steht noch, liest sich aber als „die, die Opa haben will“.
- „Werbeblock“ meint drei Dinge (Gerds Sendung, die Milch-Zwischenblende, Dr. Werbepauses Spot). Ist als Geschmack entschieden (Prüfpaket Nr. 581), hier nur vermerkt.
- Text gegen Bild (zwei Sicherheitsleute, drei Laken, Countdown) steht bei `w4b.md`.

### Running Gags (gezählt)

| Gag | Welt 4 | Finale | Urteil |
| --- | --- | --- | --- |
| „… in einer anderen Sendung“ | 2, davon einmal zurückgenommen | 1 (Supermarkt) | weitergeführt, bester Dauerwitz |
| Milch | 6 | 10 | weitergeführt, wird zur Handlung |
| Folge 87 | 3 | 0 | richtig dosiert |
| „Lange Geschichte“ | 3 | 2 | trägt (Opa, Zappmann, Max übernimmt es) |
| „junger Mann“ | 4 gesprochen, 1 Erzähler | 3 | im Rahmen der Grenze vom 21.11. |
| Amboss | 13 | 3 | in Welt 4 als Gegenstand in Ordnung; im Finale einmal zu viel (R6-TX-04) |
| Wohnungsmarkt (Zeldina) | 0 | 15 Zeilen, 7 von ihr | an der Grenze, durch Oma eingelöst |
| „Nur für kurze Zeit“ | 3 | 1 | gut |
| „Ich hätte da noch eine Frage“ | 5 | 0 | gut, wird am Ende gebrochen (`VERH_KOM_0390`) |
| „Ich sage nichts“ (Pixel) | 1 (`HALL_PIX_0250_3`) | 2 (`FI_RIEG_PIX_0130_2`, `FI_INV_PIX_0045`) | deutlich weniger als in ZS3, in Ordnung |
| Endgegner und Spiele-Vergleiche | 1 (Pixel) | 11 Zeilen (Max) | im Finale zu dicht (R6-TX-05) |
| „Servus“ (08/15) | 0 | 6 | gut |

### Anspielungen

Das Register (`docs/anspielungsregister.md`) führt 23 Reihen für Welt 4 und 7 für Finale und Abspann. Die Motive habe ich beim Lesen der Zeilen wiedergefunden; die Zeilennummern des Registers habe ich nicht einzeln nachgeschlagen. Die Anspielungen sitzen an Stellen, an denen die Szene auch ohne Vorwissen verständlich bleibt (Columbo-Frage, Lichterkette, Zombietanz, „Sind Sie noch da?“, „Ich komme wieder. Mit dem Geschirrtuch.“). Reines Namedropping habe ich nicht gefunden; am dünnsten ist „sie sind hier“ (`W4_TEST_MAX_0255`, entschieden, Prüfpaket Nr. 665).

Zwei Bemerkungen:

- „Kein Bug, ein Feature“ kommt zweimal: `W4_RAU_FLI_0050_3` („Das ist kein Fehler. Das ist Dramaturgie.“, im Register 4.69) und `FI_RIEG_MAX_0090` („Das ist kein Bug, das ist ein Feature, und ich hasse es.“, nicht im Register). Die erste ist die bessere, weil sie die Vorlage abwandelt.
- „Der Kuchen war keine Lüge“ (Foto 1) und „in einem anderen Supermarkt“ sind gute Schlusssteine, weil sie Vorlagen aus Welt 1 und 3 zu Ende führen.

## C. KI-Klang

### Gesamturteil

Welt 4: **gering bis mittel**. Finale: **gering**. Einzeln gelesen ist fast jede Zeile gut und in der Stimme der Figur. Was nach Maschine klingt, sind wenige Baupläne, die sich über Räume wiederholen, vor allem bei Max' Ansehen-Zeilen: Beobachtung, dann ein Schlusssatz nach fester Form („Sogar X macht hier Y.“, „Nicht mal …“, „… wenigstens …“). Im Finale ist die Form seltener; dort fällt eher auf, dass Dinge zweimal gesagt werden (Abschnitt A).

Englisch: sauber und idiomatisch, die Wortspiele sind ersetzt statt übersetzt („Paw and Order“, „Dr. Adbreak“, „bet's off“, „The bonus round is dead, long live the bonus round!“, „fingers crossed / I don't have fingers“). Deutsche Reste gibt es nur als gewollte Namen („Gerd Glück“, „Flimmer“). Gedankenstriche im Satz: 0 in beiden Sprachen.

### Befund je Raum

Gezählt mit `tx_zaehlen.py`: gesprochene Blasen (ohne Erzähler), die mindestens einen dieser Baupläne tragen: „kein X, das ist Y“, „entweder … oder“, „Sogar/Selbst …“, „Nicht mal …“, Sentenz „Wer …“, Superlativ-Bilanz, „Endlich“, „trotzdem“, „immerhin/wenigstens“, „offenbar“, „und zwar“, Dreierreihe „A, B und C“, „Ich sage nichts“. Die Zahl ist eine Obergrenze: Viele Treffer sind harmlos (ein „wenigstens“ ist kein Fehler). Einstufung: unter 10 % gering, 10 bis 19 % mittel, ab 20 % hoch. „Hoch“ heißt: Beim Abklicken des Raums hört man die Form. Es heißt nicht, dass die Zeilen schlecht sind.

| Raum (Welt 4) | Blasen | mit Bauplan | Anteil | Befund |
| --- | --- | --- | --- | --- |
| Fabrik (`FABR`) | 54 | 15 | 27 % | hoch |
| Programmzeitschrift (`FERN`) | 41 | 11 | 26 % | hoch |
| Werbespot-Set (`WERB`) | 72 | 16 | 22 % | hoch |
| Pixel als Spielfigur (`PIXM`) | 54 | 11 | 20 % | hoch (bei Pixel aber Stimme: „offenbar“, „immerhin“, „und zwar“) |
| Tasten-Zeilen (`TAST`) | 27 | 5 | 18 % | mittel |
| Sitcom-Küche (`SIT`) | 97 | 17 | 17 % | mittel |
| Friedhof (`FRIE`) | 58 | 10 | 17 % | mittel |
| Rauschen (`RAU`) | 55 | 9 | 16 % | mittel |
| Testbild (`TEST`) | 51 | 8 | 15 % | mittel |
| Savanne (`SAV`) | 74 | 11 | 14 % | mittel |
| Empfang (`EMPF`) | 54 | 8 | 14 % | mittel |
| Bonusrunde (`BONU`) | 37 | 5 | 13 % | mittel |
| Kapitolis (`KAPI`) | 95 | 12 | 12 % | mittel |
| Studio (`STUD`) | 80 | 10 | 12 % | mittel |
| Glücksrad (`GLUE`) | 77 | 10 | 12 % | mittel |
| Keller (`KELL`) | 55 | 7 | 12 % | mittel |
| Zurufe (`ZURF`) | 29 | 3 | 10 % | mittel |
| Archiv (`ARCH`) | 24 | 2 | 8 % | gering |
| Verhöre (`VERH`) | 67 | 5 | 7 % | gering (aber drei „Sogar“ am selben Gegenstand) |
| Halle (`HALL`) | 76 | 4 | 5 % | gering |
| Hinweise (`HINT`) | 109 | 6 | 5 % | gering |
| Abschied (`ABS`) | 20 | 0 | 0 % | gering |
| **Welt 4 gesamt** | 1312 | 186 | 14 % | gering bis mittel |

| Raum (Finale) | Blasen | mit Bauplan | Anteil | Befund |
| --- | --- | --- | --- | --- |
| Hilferuf (`RUF`) | 41 | 6 | 14 % | mittel (vor allem Zeldinas Aufzählungen) |
| Abspann (`ABSP`) | 14 | 2 | 14 % | gering (zu wenig Zeilen für ein Urteil) |
| Hinweise (`HINT`) | 28 | 3 | 10 % | gering |
| Riegel (`RIEG`) | 45 | 4 | 8 % | gering |
| Rätsel (`RAET`) | 51 | 4 | 7 % | gering |
| Wohnzimmer (`WOHN`) | 56 | 4 | 7 % | gering |
| Auflösung (`AUFL`) | 70 | 3 | 4 % | gering |
| Dachboden (`DACH`) | 26 | 0 | 0 % | gering |
| **Finale gesamt** | 351 | 28 | 8 % | gering |

Zeilen, die ich wirklich umschreiben würde: 10 in Welt 4, 10 im Finale (Listen unten); das sind unter 1 % in Welt 4 und knapp 3 % im Finale, im Finale zur Hälfte unvertonte Erzählzeilen.

### Wiederkehrende Baupläne (gezählt, Deutsch)

| Bauplan | Welt 4 | Finale | Bemerkung |
| --- | --- | --- | --- |
| „Sogar/Selbst X …“ als Schlusssatz | 14 | 0 | 13 bei Max (fast alles Ansehen-Zeilen), 1 Hyäne; dreimal am selben Gegenstand (`VERH_MAX_0255`, `0270`, `0275`), je zweimal in Savanne (`SAV_MAX_0150`, `0265`), Friedhof (`FRIE_MAX_0010`, `0125`) und Set (`WERB_MAX_0405`, `0425`) (R6-TX-06) |
| „Nicht mal …“ | 18 | 0 | über sechs Figuren verteilt; meist gesprochen wie geredet, kein Fund |
| Sentenz „Wer …, (der) …“ | 17 | 0 | rund die Hälfte sind Regeln oder Hinweise und müssen so klingen; als Lebensweisheit bleiben `FERN_MAX_0220`, `EMPF_PIX_0340`, `RAU_PIX_0035_2`, `WERB_PIX_0310_2` |
| „immerhin / wenigstens“ | 14 | 1 | verteilt, kein Fund |
| Superlativ-Bilanz („zum ersten Mal“, „noch nie“, „die ich je“) | 12 | 3 | am 21.11. waren es 16; `WERB_MAX_0070` und `0072` sind Varianten, nur eine spielt |
| „Endlich …“ | 12 | 2 | bei Pixel Stimme, bei Max dreimal |
| „kein X, das ist Y“ / „nicht X, sondern Y“ | 9 | 1 | zweimal in der Küche auf drei Zeilen (`SIT_MAX_0210`, `0240`) |
| „offenbar“ | 9 | 0 | dreimal am Friedhof (entschieden, Nr. 338) |
| „entweder … oder“ | 7 | 1 | je Raum höchstens einmal, in Ordnung |
| „trotzdem“ | 28 | 4 | 2 % der Blasen, unauffällig |
| „und zwar“ | 11 | 3 | Pixel-Wort; bei Max in `FABR_MAX_0050` gestapelt mit „offenbar“ |
| „Ich sage nichts“ | 1 | 2 | gegenüber ZS3 stark zurückgenommen |
| „junger Mann“ | 4 (+1 Erzähler) | 3 | Grenze eingehalten |
| Kurzer Schlusssatz (höchstens drei Wörter nach mindestens zwei Sätzen) | 145 (11 %) | 64 (18 %) | im Finale Stimme von Oma und Opa („Konrad.“, „Hier.“), kein Fund |
| Spiele-Vergleich (Endgegner, Quest, Dungeon …) | 1 | 11 | R6-TX-05 |

Englisch: „Honestly / frankly / to be honest“ ohne deutsche Entsprechung noch viermal (R6-TX-14); „Even …“ 14 (spiegelt das Deutsche); „either“ 19 gegen 8 deutsche „entweder“ (der Rest steht meist für „auch nicht“, unauffällig); Pixel „your grandpa“ 7 / „your grandfather“ 9 wie im Deutschen.

### Regie- und Entwurfssprache

Erzählzeilen (`_NAR_`) sind nicht vertont, werden aber angezeigt. 15 Stellen lesen sich wie Drehbuch (R6-TX-02). Beim Sprechtext sagt Pixel zweimal „Inventar“ (`W4_SIT_PIX_0230`, `W4_KAPI_PIX_0580`) und einmal „Pflichtfach“ (`FI_HINT_PIX_0090`); das ist der Meta-Ton des Spiels und bleibt. `W4_SIT_MAX_0660` („Beim nächsten Umschalten wandert er von selbst zurück zu seinen Tieren.“) erklärt eine Spielregel aus Max' Mund; als Auskunft nötig, kein Fund.

### Die zehn schwächsten Zeilen, Welt 4

„Schwach“ heißt hier meist Bauplan oder Sprachfehler, nicht schlechter Witz. **U** = nur Untertitel/Text, keine Aufnahme. **N** = Neuaufnahme nötig (Sprache in Klammern).

| Nr. | ID | Original | Grund | Neue Fassung | Kosten |
| --- | --- | --- | --- | --- | --- |
| 1 | `W4_VERH_MAX_0275` | Sogar die Seitenzahlen sind hier fett gedruckt. „SEITE DREI!“, mit Knall-Effekt. | drittes „Sogar …“ am selben Drehbuch (nach `0255`, `0270`) | „SEITE DREI!“, fett, mit Knall-Effekt. Hier brüllt einen schon das Inhaltsverzeichnis an. / EN: "PAGE THREE!", in bold, with a bang effect. In here the contents page shouts at you. | N (DE, EN) |
| 2 | `W4_SAV_MAX_0265` | Ein Tropfen landet auf der Snare. Ba-dum-tss. Selbst das Wetter macht hier Pointen. | erklärt das Ba-dum-tss; Bauplan „Selbst …“ | Ein Tropfen landet auf der Snare. Ba-dum-tss. Danke, Wetter. Ich hatte gar nichts gesagt. | N (DE, EN) |
| 3 | `W4_SIT_MAX_0210` | Ein Topf geschmolzener Käse, der blubbert und nach zu viel Wein riecht. Opa würde sagen, das ist kein Essen, das ist ein Ereignis. | dieselbe Formel wie zwei Zeilen später (`0240` „Das ist keine Schale, das ist ein Stichwort.“, die bessere) | Ein Topf geschmolzener Käse, der blubbert und nach zu viel Wein riecht. Opa würde zwei Gabeln nehmen. Eine für jede Hand. | N (DE, EN) |
| 4 | `W4_FABR_MAX_0050` | Ein Scheinwerfer, der einen Käse an den Himmel wirft. Die Stadt ruft nach jemandem, und zwar offenbar nach einem Käse. | „und zwar offenbar“: zwei Füllwörter bremsen die Pointe | Ein Scheinwerfer, der einen Käse an den Himmel wirft. Die Stadt ruft um Hilfe. Nach einem Käse. So schlimm steht es also. | N (DE, EN) |
| 5 | `W4_FRIE_PIX_0145_2` | Ich frage nicht, wie. Hier fragt man nicht, wie, das habe ich bei meinen Vorfahren auf dem Dachboden gelernt. | Bezug unklar: Welche Vorfahren, wessen Dachboden? | Ich frage nicht, wie. Das habe ich auf dem Dachboden deines Großvaters gelernt. Dort dreht sich auch einiges ohne Strom. | N (DE, EN) |
| 6 | `W4_RAU_NSP_0170` | Eilmeldung: In einem Dachboden wurde ein Ofen gesichtet. Der Ofen wollte sich nicht äußern. | falsche Präposition; ein Nachrichtensprecher sagt „auf“ | Eilmeldung: Auf einem Dachboden wurde ein Ofen gesichtet. Der Ofen wollte sich nicht äußern. | N (DE); EN stimmt |
| 7 | `W4_VERH_HYA_0440`, `_2` | Ob Fondue oder Lasagne, ist doch egal. Solange der Kommissar noch nach Alibis sucht, // bin ich einfach nur ernst. Sehr ernst. Sogar außerordentlich ernst. | Blase endet mitten im Satz auf einem Komma (auch EN) | Ob Fondue oder Lasagne, ist doch egal. // Solange der Kommissar noch nach Alibis sucht, bin ich einfach nur ernst. Sehr ernst. Sogar außerordentlich ernst. | N (DE, EN, je zwei Blasen), weil die Aufnahmen an den Blasen hängen. Sonst lassen. |
| 8 | `W4_GLUE_GER_0045` (EN) | Efficient! Thank you! I'm adding that word to the range right now! Four syllables for the price of three! | „efficient“ hat im Englischen drei Silben; die Rechnung stimmt nur für „ef-fi-zi-ent“ | Efficient! Thank you! I'm adding that word to the range right now! Three syllables, and today the third one's free! | N (EN) |
| 9 | `W4_TEST_FLI_0098` (EN) | With butt-buttons! They're lying around everywhere. Everywhere except where you need them! | Flimmers Dopplung („Tasten-Tasten“) wird zum Stotterer mit „butt“ | With buttons-buttons! They're lying around everywhere. Everywhere except where you need them! | N (EN) |
| 10 | `W4_HALL_PIX_0150` | Dein Großvater kennt den Endgegner persönlich und erzählt es dir über eine Lichterkette. | „Endgegner“ ist Max' Wort, nicht Pixels | Dein Großvater kennt den Hausherrn persönlich und teilt es dir über eine Lichterkette mit. Ein Brief hätte mehr Stil gehabt. | N (DE, EN) |

Schon von anderen gemeldet und deshalb nicht in der Liste: `W4_STUD_NAR_0130` (R6-W4-217).

### Die zehn schwächsten Zeilen, Finale

| Nr. | ID | Original | Grund | Neue Fassung | Kosten |
| --- | --- | --- | --- | --- | --- |
| 1 | `FI_AUFL_MAX_0295` (und die Lücke danach) | Opa. Zappi sagt, 1977 ist verziehen. | bleibt ohne jede Reaktion; die nächste Zeile ist wieder Max (`0300`) | Zeile lassen. Danach eine Erzählzeile einfügen: „Opa sagt nichts. Er nimmt die Brille ab und putzt sie am Kittel. Ziemlich lange.“ | U (neue Erzählzeile, unvertont) |
| 2 | `FI_AUFL_MAX_0300` | Deshalb die Reiseposter. Deshalb die Kiste mit den Fernbedienungen. Und deshalb „Vorheizen“. | Dreierreihe als Sammelerklärung; die Poster gehören zu Opas `0230`, nicht zum Geständnis von 1977, und die Zeile überfährt die Versöhnung | Deshalb also „Vorheizen“. Und ich dachte, du heizt die Welt vor. (Pixels `0310` „Deshalb ‚Prospekte‘.“ schließt weiter an.) | N (DE, EN) |
| 3 | `FI_RAET_NAR_0260` | Max richtet die Zündkapsel auf den Empfänger. Vier Tasten leuchten. Der Spieler wählt. | Regie im angezeigten Text | Max richtet die Zündkapsel auf den Empfänger. Vier Tasten leuchten. | U |
| 4 | `FI_ABSP_NAR_0100` bis `0150_2` | Foto 1: Alle um den Couchtisch, der Kuchen angeschnitten, Oma mit Gabel, Opa mit Mehl im Haar. Im Zapp-O-Mat winken Kalle und Flimmer. Unterschrift: „Der Kuchen war keine Lüge.“ | Bildbeschreibung aus dem Drehbuch neben dem Bild; „Foto 1:“ und „Unterschrift:“ sind Etiketten für den Zeichner | Nur die Unterschrift zeigen: „Der Kuchen war keine Lüge.“ / „Der Dachboden wäre frei.“ / „Heureka. Schon wieder.“ / „Knuddel-Puddi, hau den Teig.“ bzw. „Hausmeister unter sich.“ / „Er holt sie.“ | U |
| 5 | `FI_SUPM_NAR_0050`, `FI_SUPM_NAR_0090_2`, `FI_DACH_NAR_0010_2` | Schnitt. Supermarkt-Eingang am späten Abend. / … Schwarzblende. / … Schnitt auf den Dachboden. | Schnittanweisungen im angezeigten Text | „Später Abend. Der Supermarkt hat noch auf.“ / „Das Licht aus dem Laden fällt auf den Gehweg.“ / „Die Goldene Fernbedienung in Max' Hand blinkt einmal.“ | U |
| 6 | `FI_WOHN_NAR_0300` | Max sieht den Zettel an. Dann steht er auf. Er nimmt ihn nicht. | der dritte Satz nimmt Opas `0340` („Du hast es ja gar nicht genommen.“) vorweg | Max sieht den Zettel an. Dann steht er auf. | U |
| 7 | `FI_RIEG_MAX_0090` | Verriegelt. Richtig verriegelt. Das ist kein Bug, das ist ein Feature, und ich hasse es. | zweites Mal dieselbe Vorlage wie `W4_RAU_FLI_0050_3`, dazu die Kontrast-Formel | Verriegelt. Richtig verriegelt. Opa nennt so was bestimmt Sicherheitsfunktion. Ich nenn es eingesperrt. | N (DE, EN) |
| 8 | `FI_WOHN_MAX_0070` | Der Kuchen. Schief, braun und warm. Das war also der Endgegner, und Oma hat ihn eben besiegt. | vierter „Endgegner“ im Finale (nach Opas Stimme, der Maschine und Opa selbst); erklärt die Szene | Der Kuchen. Schief, braun und warm. Dafür vier Welten. Oma ist schon beim zweiten Stück. | N (DE, EN) |
| 9 | `FI_HINT_PIX_0080` (EN) | There is a robot here who has been holding doors since he was built. Ask him. Politely. He is Austrian. | im Englischen sagt der Roboter „Greetings, lad“; nichts macht ihn dort zum Österreicher | … Ask him. Politely. He is the formal sort. | N (EN) |
| 10 | `FI_HINT_PIX_0210` (EN) | Granny's biscuit bag is in the lost-and-found box. I would not call those biscuits. I have smelled them. | Pixel sagt sonst „your grandmother“ (`FI_RIEG_PIX_0270`); das Finale sagt sonst „Grandma“ (23-mal) | Your grandmother's biscuit bag is in the lost-and-found box. I would not call those biscuits. I have smelled them. | N (EN) |

Grenzfälle, die ich lassen würde: `FI_AUFL_MAX_0250` (Amboss ein zweites Mal), `FI_SUPM_MAX_0075` (Dungeon-Vergleich, erklärt, aber zweites Ansehen), `FI_WOHN_MAX_0350` (entschieden).

## D. Ton am Text

Skript: `werkzeuge/tx_ton.py`. Geprüft für 1893 Blasen (`W4_` 1365, `FI_` 416, `ZS3_` 112), Deutsch und Englisch. Den Klang habe ich nicht beurteilt.

| Prüfung | Deutsch | Englisch |
| --- | --- | --- |
| Aufnahme veraltet (Prüfsumme passt nicht zum heutigen Sprechtext) | 0 | 0 |
| Gesprochene Blase einer sprechenden Figur ohne Datei | 0 | 0 |
| Datei ohne Eintrag in `vertont.csv` / `vertont-en.csv` | 0 | 0 |
| Blasen ohne Datei, so vorgesehen | 137 | 137 |
| davon Erzähler (`NAR`, laut `docs/04-audio.md` Z. 38 stumm) | 125 | 125 |
| davon Laute als Geräusch (Zombie 3, Geist 4, Löwe 4, Nashorn 1; `04-audio.md` Z. 353 bis 359) | 12 | 12 |
| Bewusst stumm (Sprechtext „-“): Waldemars Lied `FI_ABSP_WAL_0160` bis `0190_2` | 8 | 8 |
| Sprechtext weicht vom angezeigten Text ab | 144 | 131 |

Die abweichenden Sprechtexte habe ich alle durchgesehen: Es sind ausgeschriebene Zahlen („Kanal neunhundertneunundneunzig“), Kleinschreibung statt Großbuchstaben für die Stimme, „Doktor“ für „Dr.“ und buchstabierte Wörter an der Lichterkette. **Kein Fall, in dem etwas anderes gesprochen als gezeigt wird.**

Ein Hinweis, nicht gehört: Im englischen Sprechtext von `W4_WERB_MAX_0420` steht „"Doctor A." On the back“ mit großem „On“ (`docs/audio/betonung/W4.csv` Z. 772). Falls die Stimme dort einen Satz beendet, einmal anhören (R6-TX-16).

Folge für die Vorschläge: Alles an Erzählzeilen und am Lied lässt sich ohne Aufnahme ändern.

## E. Abgleich mit dem Review vom 21.11.

| Fund | Stand | Heutiger Wortlaut |
| --- | --- | --- |
| ND-D-01 (Auftrag wird nie ausgesprochen) | **erledigt** | `W4_TEST_MAX_0092` „Wir suchen Kanal 999.“; `W4_TEST_FLI_0094` „Neun-neun-neun! Da sendet der Chef. Zappmann. Der hat was Goldenes, das ihm nicht gehört, und einen Sender, der in keinem Programm steht.“; `W4_HALL_OPA_0170` „FERNBEDIENUNG HOLEN. …“ |
| ND-D-02 (Name Zappmann fällt zu spät) | **erledigt** | Name in `W4_TEST_FLI_0094`, vor `RAU_PIX_0260` und `GLUE_MAX_0380` |
| ND-D-03 (Enthüllung der Fernbedienung ist keine mehr) | **weitgehend erledigt** | Welt 4: `W4_STUD_MAX_0430_2` „Seltsam nur, dass die Tasten exakt so liegen wie bei Opa.“, `W4_FERN_MAX_0125` „… findet sie bestimmt auch Opas Fernbedienung. Die normale.“ Finale: `FI_DACH_MAX_0150` „… hab gedacht, das ist ein Artefakt.“, `FI_AUFL_MAX_0170` „Und die Goldene Fernbedienung ist einfach die vom Wohnzimmertisch.“ / `OPA_0180` „Die ich seit Wochen suche. Ja. Ohne die geht der Ofen nicht an.“ Rest: `W4_STUD_MAX_0020` unverändert („Opas Fernbedienung, die goldene“). |
| ND-D-04 (Zappmanns Hintergrund passt nicht zum Finale) | **erledigt** | `W4_STUD_ZAP_0240` „… Seit dem Samstag mit dem Teig. …“; `FI_AUFL_OPA_0290` „Danach wollte ihn keiner mehr vor einer Kamera sehen. Da hat er sich eben einen eigenen Sender gebaut.“ |
| ND-D-05 (Pixel „kommt drauf“, obwohl er es weiß) | **teilweise** | Kapitolis erledigt (`W4_KAPI_PIX_0030` „Wir sind bei vier, und ich hatte dir etwas versprochen.“). Halle: `W4_HALL_PIX_0250` weiter drei Blasen, die zweite passt jetzt zum Vorwissen („Ich hatte gehofft, ich irre mich. Ich irre mich nie, aber gehofft hatte ich es.“). Studio: Aufzählung `W4_STUD_PIX_0420` nicht mehr in der Siegszene. |
| R5-W4-17 (Pixel im Rauschen) | **teilweise** | Text erledigt (`W4_TEST_PIX_0370` „Geh du vor. Ich bleibe hinter dir …“). In der Regie-Spalte des Skripts steht weiter „springt ins Rauschen“ (`0370`) und „aus dem Schnee“ (`W4_GLUE_PIX_0130`, `0260`) (R6-TX-15). |
| R5-W4-24 (Pause zweimal) | **erledigt** | `W4_STUD_MAX_0580` „Pause. Die Show steht schon, nur er nicht. Zweimal anhalten bringt nichts, ich brauch was anderes.“ |
| R5-W4-25 (Max zählt Leistungen auf) | **erledigt** | `W4_STUD_MAX_0160` „Nein. Ich hab in letzter Zeit Dinge getan. Ich habe eine Hyäne überführt und getanzt.“; `0380` „… ich hab es auch gerade erst gelernt.“ |
| R5-W4-28 (Akte-X-Zitat, Kurzform) | **erledigt** | EN `W4_HALL_AGE_0350` „The truth is out there. Somewhere.“; `W4_HINT_PIX_0450` „while he is still clean“ |
| R5-W4-02 (Mantel und Krawatte) | **erledigt** | `W4_SIT_VAT_0160` „… Richtiger Besuch. Mit Mantel und Krawatte.“ |
| R5-W4-18 (Superlativ-Bilanz, 16 Zeilen) | **teilweise** | heute 12 Treffer in Welt 4; die Vorschläge zu `FRIE_MAX_0090`, `0280`, `KAPI_MAX_0570`, `0620` sind übernommen |
| R5-W4-21 (vier Sentenzen im Empfang) | **weitgehend erledigt** | im Empfang bleibt `EMPF_PIX_0340`, dazu `FERN_MAX_0220` |
| Stimmprofile | **gehalten** | Max 6,8 Wörter je Satz (21.11.: 6,6), Pixel 7,2 (7,1); „junger Mann“ viermal |
| Lokalisierung: Namen | **stimmt** | Gerald, Mouldword, Grimtooth, Zap-O-Matic, M.O.T.H.E.R. durchgehend; neu aufgefallen: Granny/Grandma (R6-TX-13) |
| Lokalisierung: Länge (W3-3) | **überholt** | über 140 Zeichen heute nur noch drei Blasen in Welt 4 (`W4_KELL_NAR_0270`, `W4_STUD_NAR_0100`, `0360`) und zwei im Finale (`FI_ABSP_NAR_0100`, `0130`), alles unvertonte Erzählzeilen |
| Finale: `FI_AUFL_MAX_0170` | **erledigt** | siehe ND-D-03 |
| Finale: `FI_AUFL_OPA_0290` | **erledigt** | siehe ND-D-04 |
| Konzept | **neu veraltet** | `docs/01-konzept.md` Z. 77 zitiert `W4_STUD_MAX_0040` noch als „Verlockend. Genau deshalb nicht.“ (R6-TX-15) |

Aus dem Prüfpaket vom 11.12. habe ich die als „umsetzen“ markierten Sprach- und Skriptfunde zu Welt 4 und Finale am heutigen Wortlaut nachgelesen (Nr. 89, 91, 125 bis 127, 129 bis 131, 260 bis 265, 320, 322 bis 324, 326 bis 337, 344, 348 bis 350, 368, 457): **alle umgesetzt**, mit zwei Resten: Nr. 91 (R6-TX-01) und Nr. 339 (R6-TX-14). Nicht nachgelesen: Nr. 359 (Benennung des Bands) und die Rätsel-, Grafik- und Animationsfunde.

## Funde

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- |
| R6-TX-01 | wichtig | Handlung | Finale, Auflösung; `FI_AUFL_MAX_0295`, `0300`; `W4_STUD_ZAP_0390_2` | **„1977 ist verziehen“ bleibt ohne Antwort.** Zappmann gibt Max den Satz für Opa mit. Max richtet ihn aus (das fehlte im Prüfpaket, Nr. 91, und ist nachgetragen), aber Opa sagt und tut nichts; direkt danach spricht wieder Max („Deshalb die Reiseposter …“). Die einzige Versöhnung der Gegner-Geschichte verpufft. Prüfpaket Nr. 91 damit **weiterhin halb offen**. | `texte.csv`, Zeilen `FI_AUFL_OPA_0290_2`, `MAX_0295`, `MAX_0300` in dieser Folge; Skript-Regie zu `0295`: „nach 0290, leise“, keine Reaktion vermerkt | Eine Erzählzeile nach `0295` (unvertont, keine Aufnahme): „Opa sagt nichts. Er nimmt die Brille ab und putzt sie am Kittel. Ziemlich lange.“ Wenn eine Geste gezeichnet werden kann, noch besser. |
| R6-TX-02 | wichtig | Text (Regiesprache) | 15 Stellen (7 in Welt 4, 3 im Finale, 5 Abspann-Fotos): `W4_KELL_NAR_0220`, `W4_FABR_NAR_0020`, `W4_WERB_NAR_0320`, `0360`, `W4_EMPF_NAR_0010`, `W4_STUD_NAR_0100`, `0230`; `FI_DACH_NAR_0010_2`, `FI_SUPM_NAR_0050`, `0090_2`; `FI_ABSP_NAR_0100` bis `0150_2` (fünf Fotos, mit Varianten); dazu die schon gemeldeten `W4_STUD_NAR_0130` (R6-W4-217) und `FI_RAET_NAR_0260` (`fi.md`) | **Angezeigter Erzähltext ist Drehbuch-Sprache.** Etiketten mit Doppelpunkt („Bild-in-Bild:“, „Schleife:“, „Albtraum:“, „Sendersuchlauf:“, „Falsche Folge:“, „Richtige Folge:“), Schnittanweisungen („Schnitt.“, „Schnitt auf den Dachboden.“, „Schwarzblende.“), „Der Spieler wählt.“ und im Abspann „Foto 1: … Unterschrift: …“. Der Spieler liest damit Anweisungen an Zeichner und Regie. Am deutlichsten im Abspann, den jeder sieht. | Wortlaut in `texte.csv`; Anzeige über `_sag` in `game/skripte/finale.gd` Z. 1212, 1285, 1289 bis 1302; dass die Fototexte im Spiel laufen, steht in `fi.md` | Etiketten und Schnittwörter streichen, bei den Fotos nur die Unterschrift zeigen (Fassungen in der Finale-Liste, Nr. 3 bis 5). Welt 4: „Links die Sitcom-Küche mit ihrer Tür, rechts der Keller.“, „Ein Arbeiter winkt, zieht den Hebel … Und wieder von vorn.“, „Der Mini-Comic läuft ab.“ usw. Alles nur Text, keine Aufnahme. |
| R6-TX-03 | kosmetisch | Handlung, KI-Klang | `FI_AUFL_MAX_0300` | Die Dreierreihe „Deshalb die Reiseposter. Deshalb die Kiste mit den Fernbedienungen. Und deshalb ‚Vorheizen‘.“ erklärt drei Fäden in einem Atemzug, an einer Stelle, zu der nur der dritte passt (Opa hat gerade 1977 gestanden; die Poster gehören zu `0230` „Ich war schon mal drin“). Warum 17 Fernbedienungen in der Kiste liegen, wird nirgends gesagt. | `texte.csv`; `P0_DACH_MAX_0930`, `ZS3_DACH_MAX_0330` | Siehe Finale-Liste Nr. 2. Neuaufnahme DE und EN; sonst lassen. |
| R6-TX-04 | kosmetisch | Handlung | `FI_WOHN_NAR_0300`, `FI_WOHN_OPA_0340`; `FI_DACH_PIX_0160_2/3`, `FI_AUFL_MAX_0250`, `FI_AUFL_PIX_0260` | **Zweimal gesagt.** (a) Der Erzähler sagt „Er nimmt ihn nicht.“, drei Zeilen später sagt Opa dasselbe als Pointe. (b) Der Amboss-Rückruf wird auf dem Dachboden gespielt und in der Auflösung noch einmal erklärt. Insgesamt wird Max' freiwilliges Aufstehen siebenmal benannt (Abschnitt A); die übrigen Stellen sind entschieden oder zur Prüfung vorgemerkt (Prüfpaket Nr. 427, 408, 598). | `texte.csv` | (a) letzten Satz der Erzählzeile streichen, nur Text. (b) lassen. |
| R6-TX-05 | kosmetisch | KI-Klang, Stimme | Finale: `FI_DACH_MAX_0280`, `FI_RIEG_MAX_0090`, `0110`, `0115`, `0170`, `FI_WOHN_MAX_0070`, `0075`, `0350`, `0380`, `FI_SUPM_MAX_0070`, `0075` | **Spiele-Vergleiche häufen sich im Finale.** „Endgegner“ viermal für vier verschiedene Dinge (Opas Ruf, die Maschine, Opa, der Kuchen), dazu zweite Phase, Lebensleiste, Tutorial, Bug/Feature, Endkampf, Quest dreimal, Dungeon. 11 von 133 Max-Blasen; in Welt 4 keine einzige von 618. Drei davon stehen im selben Raum hintereinander (`RIEG_MAX_0110`, `0115`, `0170`). | Zählung `tx_zaehlen.py`, Suche im Abschnitt A | Zwei oder drei herausnehmen, wenn ohnehin aufgenommen wird: `FI_RIEG_MAX_0090` und `FI_WOHN_MAX_0070` (Fassungen in der Finale-Liste), `FI_RIEG_MAX_0110` („… und ein kleines rundes Fenster. Wie eine Waschmaschine, die was vorhat.“). `0115`, `0170` und die Quest-Zeilen bleiben. |
| R6-TX-06 | kosmetisch | KI-Klang | `W4_VERH_MAX_0255`, `0270`, `0275`; `W4_SAV_MAX_0150`, `0265`; `W4_SIT_MAX_0210`, `0240` | **Derselbe Schlusssatz-Bauplan mehrfach am selben Ort.** „Sogar/Selbst X …“ 14-mal in Welt 4, davon dreimal beim Ansehen desselben Drehbuchs; „kein X, das ist Y“ zweimal in der Küche auf drei Zeilen. | Zählung `tx_zaehlen.py --ids` | Welt-4-Liste Nr. 1 bis 3. Je Raum höchstens einmal je Bauplan. |
| R6-TX-07 | kosmetisch | Stimme | `W4_EMPF_PIX_0350_2`, `W4_ARCH_PIX_0020_2`, `W4_HINT_PIX_0300_2`, `0320`, `FI_RAET_PIX_0060_2`, `FI_HINT_PIX_0120`, `0160`; `W4_HALL_PIX_0150`; `W4_STUD_PIX_0420_2` | **Pixel rutscht ins Max-Register.** „dein Opa“ siebenmal gegen „dein Großvater“ neunmal (EN genauso: grandpa/grandfather), „Endgegner“, „Ich spoilere nicht“. | Zählung, Zeilen in `texte.csv` | Bei der nächsten Aufnahme der betroffenen Zeilen auf „Großvater“ ziehen (je sieben Dateien DE und EN). „Ich spoilere nicht“ kann als bewusster Stilbruch bleiben. |
| R6-TX-08 | kosmetisch | Text (Deutsch) | `W4_RAU_NSP_0170`, `W4_FRIE_PIX_0145_2`, `W4_FABR_MAX_0050` | Drei sprachlich schwache Zeilen: „In einem Dachboden“, unklarer Bezug („bei meinen Vorfahren auf dem Dachboden“), „und zwar offenbar“. | `texte.csv` | Welt-4-Liste Nr. 4 bis 6 (Neuaufnahme). |
| R6-TX-09 | kosmetisch | Text (Blasen) | `W4_VERH_HYA_0440`, `0440_2` | Die Blase bricht mitten im Satz auf einem Komma, in beiden Sprachen. | `texte.csv` | Welt-4-Liste Nr. 7; nur mit Neuaufnahme sinnvoll. |
| R6-TX-10 | kosmetisch | Lokalisierung | `W4_GLUE_GER_0045` (EN) | „Four syllables for the price of three“: „efficient“ hat drei Silben. | `texte.csv` | Welt-4-Liste Nr. 8 (Neuaufnahme EN). |
| R6-TX-11 | kosmetisch | Lokalisierung | `W4_TEST_FLI_0098` (EN) | „butt-buttons“: Die Dopplung wird zum Stotterer mit unfreiwilligem Nebensinn. | `texte.csv` | Welt-4-Liste Nr. 9 (Neuaufnahme EN). |
| R6-TX-12 | kosmetisch | Lokalisierung | `FI_HINT_PIX_0080` (EN) | „He is Austrian.“ hat im Englischen keinen Anker; der Roboter sagt dort „Greetings, lad“. | `texte.csv`, `W3_EING_HAU_0010` EN | Finale-Liste Nr. 9 (Neuaufnahme EN). |
| R6-TX-13 | kosmetisch | Lokalisierung | `FI_HINT_PIX_0210`, `UI_OBJ_OMAS_KEKSE`; `W4_KAPI_MAX_0500`, `0650`, `W4_FABR_NAR_0210_2` gegen `W4_TAST_MAX_0190`, `W4_INV_MAX_0010`, `W4_HINT_PIX_0580_2`, `0590`; `W4_EMPF_MAX_0320` | Uneinheitliches im Englischen: „Granny“ (16-mal, Welt 3, Gegenstand und ein Finale-Hinweis) neben „Grandma“ (48-mal); „the Batbloke“ dreimal mit, viermal ohne Artikel; „I used to push to the front for that.“ sagt, Max habe früher gedrängelt (Deutsch: „hätte gedrängelt“). | Zählung im Gesamttext | Gegenstand und Hinweis auf „Grandma“ bzw. „your grandmother“ (Finale-Liste Nr. 10); Artikel vereinheitlichen; „Once I'd have pushed to the front.“ Nur bei ohnehin fälliger Aufnahme. |
| R6-TX-14 | kosmetisch | Lokalisierung, KI-Klang | `W4_TEST_MAX_0265`, `W4_SIT_MAX_0760`, `W4_HALL_MAX_0340`, `W4_PIXM_PIX_0270_2` (EN) | Hinzugefügtes „Honestly“ / „to be honest“ / „frankly“ ohne deutsche Entsprechung. Prüfpaket Nr. 339 **weiterhin offen** an vier neuen Stellen (die drei dort genannten sind bereinigt; `W4_FRIE_PIX_0400_2` ist entschieden, Nr. 759). | `tx_zaehlen.py --ids`, EN-Abschnitt | Füllwort streichen, wenn die Zeile neu aufgenommen wird. |
| R6-TX-15 | kosmetisch | Dokumentation | `docs/01-konzept.md` Z. 77; Regie-Spalte in `docs/skript/welt-4.md` zu `W4_TEST_PIX_0370`, `W4_GLUE_PIX_0130`, `0260`; `docs/anspielungsregister.md` | Konzept zitiert einen alten Wortlaut von `W4_STUD_MAX_0040`. Die Regie lässt Pixel noch „ins Rauschen springen“ und „aus dem Schnee“ sprechen, obwohl er neben Max steht (R5-W4-17, Rest). Im Register fehlt `FI_RIEG_MAX_0090`. | genannte Dateien | Nachführen. |
| R6-TX-16 | kosmetisch | Ton | `docs/audio/betonung/W4.csv` Z. 772 (`W4_WERB_MAX_0420`, Sprechtext EN) | Großes „On“ mitten im Satz („"Doctor A." On the back“). Nicht gehört. | Datei | Aufnahme anhören; falls dort ein Satzende klingt, Sprechtext berichtigen und neu aufnehmen. |

## Gut gelöst

- **Die Auflösung** (`FI_AUFL_MAX_0200` bis `0376`): „Für einen Einkaufszettel.“ / „Für einen Kuchen, Max. Das ist etwas ganz anderes.“, „Du warst zu faul zum Einkaufen.“ / „Ich war effizient.“ (das Wort hat Gerd in Welt 4 verkauft), und „… Nein. Wahrscheinlich nicht.“
- **Zappmann**: Showsprache, dann „Null. Niemand. Nicht mal ich.“ und der Zettel „Bin aufgestanden. Z.“ mit Max' „Gut. Gut für ihn.“
- **Der Dauerwitz** „in einer anderen Sendung“ wird in Welt 4 zurückgenommen und im Abspann als Supermarkt wiedergebracht.
- **Oma** hat in 21 Blasen eine vollständige Figur („Ich zähle nicht bis drei. Ich komme einfach.“, „Du bist also die Neue.“, „Der Junge ist in Ordnung. Du nicht, Konrad. Aber der Junge.“).
- **Max' Entwicklung** wird gezeigt: `W4_FRIE_MAX_0320`, `W4_HALL_MAX_0180`, `W4_STUD_MAX_0110`, `FI_SUPM_MAX_0080_2`.
- **Englisch**: Die Wortspiele sind neu gebaut, Pixel bleibt ohne Kurzformen, Namen stimmen über alle Welten.
- **Pflege**: Skript und CSV sind deckungsgleich, keine Aufnahme ist veraltet, die Vorschläge aus zwei Reviews sind fast vollständig eingearbeitet.

## Nicht geprüft

- Nichts gespielt: Ob eine Zeile im Spiel wirklich fällt, wann und in welcher Reihenfolge, weiß ich nur aus Skript-Regie und den Notizen der Spielprüfer. Das gilt besonders für Varianten (mit und ohne `W3_FREUND_0815`, Goblin-Weg A/B) und für Reservezeilen (`FI_INV_*`, `FI_HINT_PIX_0200` bis `0220`).
- Kein Ton gehört. Abschnitt D vergleicht nur Text, Prüfsummen und Dateien.
- Zwischenspiel 3 nur auf Deutsch und nur als Anschluss gelesen; Welt 1 bis 3 und der Prolog nur über Suchen nach einzelnen Fäden.
- Anspielungsregister: Motive wiedergefunden, die Zeilennummern des Registers nicht einzeln nachgeschlagen; keine rechtliche Bewertung.
- Die Bauplan-Zählung arbeitet mit Suchmustern. Sie übersieht Fälle mit anderer Wortstellung und zählt harmlose Treffer mit; die Listen der schwächsten Zeilen beruhen auf dem Lesen, nicht auf der Zählung.
- Englisch habe ich als sorgfältiger Leser geprüft, nicht als Muttersprachler; die drei britischen Feinheiten aus dem Prüfpaket (Nr. 760, 768, 774) habe ich nicht neu bewertet.
- Alte Wortlaute konnte ich nicht per Git vergleichen (die Arbeitskopie ist hier kein Git-Verzeichnis); „übernommen“ heißt: Der heutige Text entspricht dem damaligen Vorschlag oder behebt den Fund.
- UI-Texte (`UI_*`), Hotspot-Namen und Notizbuch-Einträge nur dort, wo ein Fund sie berührt.
