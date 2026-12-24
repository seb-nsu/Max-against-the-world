# Kapitel 5: Humor und Ton (Handlung, Dialoge, Stimmen)

**Nachtrag 24.12.:** Der Textvorschlag zu R6-TX-01 („putzt sie am Kittel“) hat einen Sachfehler, Opa trägt eine Strickjacke. Die berichtigte Fassung und alle weiteren geänderten Ersatzzeilen stehen in Kapitel 6, Teil 1, Abschnitt G. Die Humanizer-Prüfung aller Zeilen des Spiels steht ebenfalls dort.

Geprüft am Text: alle 1893 Blasen von Welt 4, Finale und Zwischenspiel 3 in `game/lokalisierung/texte.csv`, Deutsch und Englisch, dazu die Skripte in `docs/skript/`. Zählungen mit `werkzeuge/tx_zaehlen.py`, Abgleich der Aufnahmen mit `werkzeuge/tx_ton.py`. Alles ist vertont; gemeldet ist deshalb nur, was falsch ist oder beim Hören auffällt, und zu jeder Zeile steht, ob eine Neuaufnahme nötig wäre. Gehört wurde nichts (Läufe ohne Tonausgabe). Volle Notiz: `notizen/tx.md`.

## Handlung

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

## Dialoge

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

## Ton am Text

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

## Funde zu Handlung, Stimme, Doku und Ton

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-TX-01 | wichtig | Handlung | Finale, Auflösung; `FI_AUFL_MAX_0295`, `0300`; `W4_STUD_ZAP_0390_2` | **„1977 ist verziehen“ bleibt ohne Antwort.** Zappmann gibt Max den Satz für Opa mit. Max richtet ihn aus (das fehlte im Prüfpaket, Nr. 91, und ist nachgetragen), aber Opa sagt und tut nichts; direkt danach spricht wieder Max („Deshalb die Reiseposter …“). Die einzige Versöhnung der Gegner-Geschichte verpufft. Prüfpaket Nr. 91 damit **weiterhin halb offen**. | `texte.csv`, Zeilen `FI_AUFL_OPA_0290_2`, `MAX_0295`, `MAX_0300` in dieser Folge; Skript-Regie zu `0295`: „nach 0290, leise“, keine Reaktion vermerkt | Eine Erzählzeile nach `0295` (unvertont, keine Aufnahme): „Opa sagt nichts. Er nimmt die Brille ab und putzt sie am Kittel. Ziemlich lange.“ Wenn eine Geste gezeichnet werden kann, noch besser. | bestätigt (am Text) |
| R6-TX-03 | kosmetisch | Handlung, KI-Klang | `FI_AUFL_MAX_0300` | Die Dreierreihe „Deshalb die Reiseposter. Deshalb die Kiste mit den Fernbedienungen. Und deshalb ‚Vorheizen‘.“ erklärt drei Fäden in einem Atemzug, an einer Stelle, zu der nur der dritte passt (Opa hat gerade 1977 gestanden; die Poster gehören zu `0230` „Ich war schon mal drin“). Warum 17 Fernbedienungen in der Kiste liegen, wird nirgends gesagt. | `texte.csv`; `P0_DACH_MAX_0930`, `ZS3_DACH_MAX_0330` | Siehe Finale-Liste Nr. 2. Neuaufnahme DE und EN; sonst lassen. | nein (Beleg des Teilprüfers) |
| R6-TX-04 | kosmetisch | Handlung | `FI_WOHN_NAR_0300`, `FI_WOHN_OPA_0340`; `FI_DACH_PIX_0160_2/3`, `FI_AUFL_MAX_0250`, `FI_AUFL_PIX_0260` | **Zweimal gesagt.** (a) Der Erzähler sagt „Er nimmt ihn nicht.“, drei Zeilen später sagt Opa dasselbe als Pointe. (b) Der Amboss-Rückruf wird auf dem Dachboden gespielt und in der Auflösung noch einmal erklärt. Insgesamt wird Max' freiwilliges Aufstehen siebenmal benannt (Abschnitt A); die übrigen Stellen sind entschieden oder zur Prüfung vorgemerkt (Prüfpaket Nr. 427, 408, 598). | `texte.csv` | (a) letzten Satz der Erzählzeile streichen, nur Text. (b) lassen. | nein (Beleg des Teilprüfers) |
| R6-TX-07 | kosmetisch | Stimme | `W4_EMPF_PIX_0350_2`, `W4_ARCH_PIX_0020_2`, `W4_HINT_PIX_0300_2`, `0320`, `FI_RAET_PIX_0060_2`, `FI_HINT_PIX_0120`, `0160`; `W4_HALL_PIX_0150`; `W4_STUD_PIX_0420_2` | **Pixel rutscht ins Max-Register.** „dein Opa“ siebenmal gegen „dein Großvater“ neunmal (EN genauso: grandpa/grandfather), „Endgegner“, „Ich spoilere nicht“. | Zählung, Zeilen in `texte.csv` | Bei der nächsten Aufnahme der betroffenen Zeilen auf „Großvater“ ziehen (je sieben Dateien DE und EN). „Ich spoilere nicht“ kann als bewusster Stilbruch bleiben. | nein (Beleg des Teilprüfers) |
| R6-TX-15 | kosmetisch | Dokumentation | `docs/01-konzept.md` Z. 77; Regie-Spalte in `docs/skript/welt-4.md` zu `W4_TEST_PIX_0370`, `W4_GLUE_PIX_0130`, `0260`; `docs/anspielungsregister.md` | Konzept zitiert einen alten Wortlaut von `W4_STUD_MAX_0040`. Die Regie lässt Pixel noch „ins Rauschen springen“ und „aus dem Schnee“ sprechen, obwohl er neben Max steht (R5-W4-17, Rest). Im Register fehlt `FI_RIEG_MAX_0090`. | genannte Dateien | Nachführen. | nein (Beleg des Teilprüfers) |
| R6-TX-16 | kosmetisch | Ton | `docs/audio/betonung/W4.csv` Z. 772 (`W4_WERB_MAX_0420`, Sprechtext EN) | Großes „On“ mitten im Satz („"Doctor A." On the back“). Nicht gehört. | Datei | Aufnahme anhören; falls dort ein Satzende klingt, Sprechtext berichtigen und neu aufnehmen. | nein (Beleg des Teilprüfers) |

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
