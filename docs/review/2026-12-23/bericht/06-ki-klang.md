# Kapitel 6: KI-Klang

Grundlage wie Kapitel 5. Neue Fassungen sind Vorschläge; lange Zeilen werden nur mit `//` geteilt, nie gekürzt. **U** = nur Text, keine Aufnahme nötig (Erzählzeilen sind nicht vertont). **N** = Neuaufnahme nötig (Sprache in Klammern).

## Urteil, Zählungen und die schwächsten Zeilen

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

## Funde zu KI-Klang, Regiesprache und Lokalisierung

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-TX-02 | wichtig | Text (Regiesprache) | 15 Stellen (7 in Welt 4, 3 im Finale, 5 Abspann-Fotos): `W4_KELL_NAR_0220`, `W4_FABR_NAR_0020`, `W4_WERB_NAR_0320`, `0360`, `W4_EMPF_NAR_0010`, `W4_STUD_NAR_0100`, `0230`; `FI_DACH_NAR_0010_2`, `FI_SUPM_NAR_0050`, `0090_2`; `FI_ABSP_NAR_0100` bis `0150_2` (fünf Fotos, mit Varianten); dazu die schon gemeldeten `W4_STUD_NAR_0130` (R6-W4-217) und `FI_RAET_NAR_0260` (`fi.md`) | **Angezeigter Erzähltext ist Drehbuch-Sprache.** Etiketten mit Doppelpunkt („Bild-in-Bild:“, „Schleife:“, „Albtraum:“, „Sendersuchlauf:“, „Falsche Folge:“, „Richtige Folge:“), Schnittanweisungen („Schnitt.“, „Schnitt auf den Dachboden.“, „Schwarzblende.“), „Der Spieler wählt.“ und im Abspann „Foto 1: … Unterschrift: …“. Der Spieler liest damit Anweisungen an Zeichner und Regie. Am deutlichsten im Abspann, den jeder sieht. | Wortlaut in `texte.csv`; Anzeige über `_sag` in `game/skripte/finale.gd` Z. 1212, 1285, 1289 bis 1302; dass die Fototexte im Spiel laufen, steht in `fi.md` | Etiketten und Schnittwörter streichen, bei den Fotos nur die Unterschrift zeigen (Fassungen in der Finale-Liste, Nr. 3 bis 5). Welt 4: „Links die Sitcom-Küche mit ihrer Tür, rechts der Keller.“, „Ein Arbeiter winkt, zieht den Hebel … Und wieder von vorn.“, „Der Mini-Comic läuft ab.“ usw. Alles nur Text, keine Aufnahme. | bestätigt |
| R6-TX-05 | kosmetisch | KI-Klang, Stimme | Finale: `FI_DACH_MAX_0280`, `FI_RIEG_MAX_0090`, `0110`, `0115`, `0170`, `FI_WOHN_MAX_0070`, `0075`, `0350`, `0380`, `FI_SUPM_MAX_0070`, `0075` | **Spiele-Vergleiche häufen sich im Finale.** „Endgegner“ viermal für vier verschiedene Dinge (Opas Ruf, die Maschine, Opa, der Kuchen), dazu zweite Phase, Lebensleiste, Tutorial, Bug/Feature, Endkampf, Quest dreimal, Dungeon. 11 von 133 Max-Blasen; in Welt 4 keine einzige von 618. Drei davon stehen im selben Raum hintereinander (`RIEG_MAX_0110`, `0115`, `0170`). | Zählung `tx_zaehlen.py`, Suche im Abschnitt A | Zwei oder drei herausnehmen, wenn ohnehin aufgenommen wird: `FI_RIEG_MAX_0090` und `FI_WOHN_MAX_0070` (Fassungen in der Finale-Liste), `FI_RIEG_MAX_0110` („… und ein kleines rundes Fenster. Wie eine Waschmaschine, die was vorhat.“). `0115`, `0170` und die Quest-Zeilen bleiben. | nein (Beleg des Teilprüfers) |
| R6-TX-06 | kosmetisch | KI-Klang | `W4_VERH_MAX_0255`, `0270`, `0275`; `W4_SAV_MAX_0150`, `0265`; `W4_SIT_MAX_0210`, `0240` | **Derselbe Schlusssatz-Bauplan mehrfach am selben Ort.** „Sogar/Selbst X …“ 14-mal in Welt 4, davon dreimal beim Ansehen desselben Drehbuchs; „kein X, das ist Y“ zweimal in der Küche auf drei Zeilen. | Zählung `tx_zaehlen.py --ids` | Welt-4-Liste Nr. 1 bis 3. Je Raum höchstens einmal je Bauplan. | nein (Beleg des Teilprüfers) |
| R6-TX-08 | kosmetisch | Text (Deutsch) | `W4_RAU_NSP_0170`, `W4_FRIE_PIX_0145_2`, `W4_FABR_MAX_0050` | Drei sprachlich schwache Zeilen: „In einem Dachboden“, unklarer Bezug („bei meinen Vorfahren auf dem Dachboden“), „und zwar offenbar“. | `texte.csv` | Welt-4-Liste Nr. 4 bis 6 (Neuaufnahme). | nein (Beleg des Teilprüfers) |
| R6-TX-09 | kosmetisch | Text (Blasen) | `W4_VERH_HYA_0440`, `0440_2` | Die Blase bricht mitten im Satz auf einem Komma, in beiden Sprachen. | `texte.csv` | Welt-4-Liste Nr. 7; nur mit Neuaufnahme sinnvoll. | nein (Beleg des Teilprüfers) |
| R6-TX-10 | kosmetisch | Lokalisierung | `W4_GLUE_GER_0045` (EN) | „Four syllables for the price of three“: „efficient“ hat drei Silben. | `texte.csv` | Welt-4-Liste Nr. 8 (Neuaufnahme EN). | nein (Beleg des Teilprüfers) |
| R6-TX-11 | kosmetisch | Lokalisierung | `W4_TEST_FLI_0098` (EN) | „butt-buttons“: Die Dopplung wird zum Stotterer mit unfreiwilligem Nebensinn. | `texte.csv` | Welt-4-Liste Nr. 9 (Neuaufnahme EN). | nein (Beleg des Teilprüfers) |
| R6-TX-12 | kosmetisch | Lokalisierung | `FI_HINT_PIX_0080` (EN) | „He is Austrian.“ hat im Englischen keinen Anker; der Roboter sagt dort „Greetings, lad“. | `texte.csv`, `W3_EING_HAU_0010` EN | Finale-Liste Nr. 9 (Neuaufnahme EN). | nein (Beleg des Teilprüfers) |
| R6-TX-13 | kosmetisch | Lokalisierung | `FI_HINT_PIX_0210`, `UI_OBJ_OMAS_KEKSE`; `W4_KAPI_MAX_0500`, `0650`, `W4_FABR_NAR_0210_2` gegen `W4_TAST_MAX_0190`, `W4_INV_MAX_0010`, `W4_HINT_PIX_0580_2`, `0590`; `W4_EMPF_MAX_0320` | Uneinheitliches im Englischen: „Granny“ (16-mal, Welt 3, Gegenstand und ein Finale-Hinweis) neben „Grandma“ (48-mal); „the Batbloke“ dreimal mit, viermal ohne Artikel; „I used to push to the front for that.“ sagt, Max habe früher gedrängelt (Deutsch: „hätte gedrängelt“). | Zählung im Gesamttext | Gegenstand und Hinweis auf „Grandma“ bzw. „your grandmother“ (Finale-Liste Nr. 10); Artikel vereinheitlichen; „Once I'd have pushed to the front.“ Nur bei ohnehin fälliger Aufnahme. | nein (Beleg des Teilprüfers) |
| R6-TX-14 | kosmetisch | Lokalisierung, KI-Klang | `W4_TEST_MAX_0265`, `W4_SIT_MAX_0760`, `W4_HALL_MAX_0340`, `W4_PIXM_PIX_0270_2` (EN) | Hinzugefügtes „Honestly“ / „to be honest“ / „frankly“ ohne deutsche Entsprechung. Prüfpaket Nr. 339 **weiterhin offen** an vier neuen Stellen (die drei dort genannten sind bereinigt; `W4_FRIE_PIX_0400_2` ist entschieden, Nr. 759). | `tx_zaehlen.py --ids`, EN-Abschnitt | Füllwort streichen, wenn die Zeile neu aufgenommen wird. | nein (Beleg des Teilprüfers) |
