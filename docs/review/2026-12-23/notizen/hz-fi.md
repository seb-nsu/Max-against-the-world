# Notiz Prüfer `hz-fi`: KI-Klang im Finale nach dem Humanizer der RAG-Pipeline 2.0

Stand 23. Dezember 2026. Nur gelesen und dokumentiert, keine Datei des Spiels geändert.

Maßstab: `rag-pipeline-2.0/ragpipe/profiles/academic/prompts/de/HUMANIZER_RULE.md` und `en/HUMANIZER_RULE.md` (beide ganz gelesen), dazu der Musterkatalog aus `agents.py` (`STIFF_STARTERS`, `_AI_TELLS`, `_AI_TELLS_EN`, Schwelle 2 je Absatz). Material: alle 416 Blasen mit Schlüssel `FI_` aus `game/lokalisierung/texte.csv`, deutsch und englisch. Skript: `werkzeuge/hz_fi.py` (Katalog wörtlich kopiert, Paket nicht importiert).

Übertragung auf ein Spiel: „Absatz“ ist eine Zeile mit ihren Blasen, im weiteren Sinn die Zeilen derselben Figur am selben Gegenstand. Starke Muster (Regeln 1 bis 4) zählen ab einem Treffer, Stil und Rhythmus (5 bis 10) erst als Cluster. Nicht übertragbar und deshalb nicht gewertet: Belegpflicht und Zitatmarker (Teile der Regeln 6, 7 und 11), das Verbot von Modalpartikeln und Ich-Perspektive, „Erfinde nichts“. Von Regel 6 bleibt die Einheitlichkeit der Begriffe, von Regel 10 die Gleichförmigkeit in beide Richtungen. Figurenstimmen sind kein Befund.

## 1. Kurzfassung

Das Finale klingt auf Deutsch **gering** nach KI, auf Englisch ebenfalls **gering**. Das bisherige Urteil „gering“ bleibt also stehen. Der Musterkatalog der Pipeline findet in beiden Sprachen keinen einzigen Treffer, auch keinen Gedankenstrich und kein falsches Anführungszeichen. Was beim Lesen nach den Regeln übrig bleibt, liegt fast ganz bei Regel 4: Regiewörter im angezeigten Erzähltext (16 Blasen, davon 12 im Abspann) und Rückschau, bei der eine Figur aufzählt, was der Text früher schon angedeutet hat (`FI_AUFL_MAX_0300`, Pixels „Ich habe es gesagt“ in sieben gespielten Blasen). Im Sprechtext tragen 12 von 351 Blasen ein starkes Muster, das sind gut 3 %. Zwei Abschnitte stufe ich höher ein als das bisherige Kapitel: die Auflösung (gering bis mittel) und den Abspann (mittel, wegen der Fototexte und beider Pixel-Zeilen); den Hilferuf stufe ich niedriger ein (gering). Neu gegenüber `tx.md` sind vor allem „nach Welt 2“ im Sprechtext (`FI_AUFL_PIX_0080`), der doppelte Bauplan „… Freiwillig. Mit Genuss.“ / „… Freiwillig. Ohne Passwort.“ und zwei englische Begriffe, die aus der Reihe fallen („capsule“, „wardrobe“). Sechs Textvorschläge des Berichts tragen selbst ein Muster, einer widerspricht dem Bild (Opa trägt Strickjacke, keinen Kittel).

## 2. Befund je Abschnitt

Gelesen mit dem Read-Werkzeug, jede Datei ganz. Zahlen aus `hz_fi.py` (ohne Schalter). „Zeilen“ = Schlüssel ohne Blasen-Suffix. „Starkes Muster“ = Blasen, die ich beim Lesen einer der Regeln 1 bis 4 zuordne; in Klammern Formtreffer, die ich wegen Stimme oder Zitat nicht werte.

| Abschnitt | Blasen gelesen (Zeilen) | davon Erzähler | Katalog de / en | Absätze über Schwelle de / en | Blasen mit starkem Muster | Cluster | Urteil |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Dachboden (`DACH`) | 37 (29) | 11 | 0 / 0 | 0 / 0 | 1 (`NAR_0010_2`) | 0 | kein bis gering: ein Schnittwort, sonst nur Opas Stimme. |
| Riegel (`RIEG`) | 45 (40) | 0 | 0 / 0 | 0 / 0 | 1 (`MAX_0210`); Form: `MAX_0090` | 1 (Regel 10: fünf Ansehen-Zeilen von Max enden auf einen Spielevergleich, zweimal „Fehlt nur …“) | gering: einzeln gute Zeilen, beim Abklicken hört man den Bau. |
| Hilferuf (`RUF`) | 44 (41) | 3 | 0 / 0 | 0 / 0 | 1 (`ZEL_0350`); Form: `PIX_0230_2` | 1 (Regel 10: `ZEL_0040` und `HAU_0170` gleich gebaut) | gering: Zeldinas Aufzählungen verlangt der Inhalt, sie sind kein Muster. |
| Rätsel (`RAET`) | 60 (50) | 9 | 0 / 0 | 0 / 0 | 2 (`NAR_0260`, `PIX_0320_2`) | 1 schwach (Regel 10: Fehlversuch-Zeilen paarweise gleich gebaut) | gering. |
| Hinweise (`HINT`) | 28 (22) | 0 | 0 / 0 | 0 / 0 | 0 | 0 | kein auf Deutsch; Englisch drei Einzelsignale (Begriff, Germanismus, fehlender Anker). |
| Auflösung (`AUFL`) | 79 (61) | 9 | 0 / 0 | 0 / 0 | 4 (`PIX_0080`, `MAX_0250`, `MAX_0300`, `PIX_0540_2`) | 2 (Regel 4: Pixels Rückschau in vier Blasen und die „Deshalb“-Kette; schwach, Regel 10: nachgeschobene Fragmente in acht Blasen, sechs davon Opa und dort Stimme) | gering bis mittel: die stärkste Szene, aber hier wird am meisten rückblickend erklärt. |
| Wohnzimmer (`WOHN`) | 70 (54) | 14 | 0 / 0 | 0 / 0 | 2 (`MAX_0070`, `NAR_0300`) | 1 schwach (Regel 10: Pixel zweimal „der Einzige“, Max zweimal „Opa sagt … Oma sagt …“) | gering. |
| Inventar (`INV`) | 14 (14) | 0 | 0 / 0 | 0 / 0 | 0; Form: `PIX_0015` | 0 | kein. Acht der 14 Zeilen (`0010` bis `0045`) sind laut Skript Reserve und kommen nicht vor. |
| Abspann (`ABSP`) | 29 (16) | 15 | 0 / 0 | 0 / 0 | 15 (12 Erzählblasen mit „Foto N:“ oder „Unterschrift:“, dazu `PIX_0040`, `PIX_0040_2`, `PIX_0200`) | 1 (Regel 4 und 9: Etiketten mit Doppelpunkt in 12 von 15 Erzählblasen) | mittel: der Text, den jeder sieht, liest sich wie das Drehbuch. |
| Supermarkt (`SUPM`) | 10 (7) | 4 | 0 / 0 | 0 / 0 | 3 (`NAR_0050`, `NAR_0090_2`, `MAX_0080`) | 0 | gering bis mittel, weil der Abschnitt nur zehn Blasen hat. |
| **Finale gesamt** | **416 (334)** | **65** | **0 / 0** | **0 / 0** | **29** (17 Erzähler, 12 gesprochen) | **7** (davon 3 schwach) | **gering**, deutsch und englisch. |

Weitere Zählungen (`hz_fi.py --lesemuster --ids`). Das sind Suchhilfen zu den Regeln, nicht der Katalog; sie zählen harmlose Treffer mit.

| Zählung | Deutsch | Englisch | Bemerkung |
| --- | --- | --- | --- |
| Gedankenstriche (Regel 8) | 0 | 0 | nichts zu tun |
| Anführungszeichen (Regel 9) | 20 „ und 20 “, kein gerades | 40 gerade, kein typografisches | je Sprache einheitlich |
| Auslassungszeichen | 19 „…“, kein „...“ | 19, kein „...“ | einheitlich |
| Steife Satzanfänge aus `STIFF_STARTERS` | 0 | 0 | |
| Satzlänge wie `style_metrics` (Sätze ab drei Wörtern) | 734 Sätze, Mittel 6,5, Streuung 3,4 | 753 Sätze, Mittel 6,8, Streuung 3,7 | Das Merkmal der Pipeline (gleichförmig 15 bis 22 Wörter) trifft nicht zu. |
| Sätze unter drei Wörtern | 236 von 970 (24 %) | 218 von 971 (22 %) | Stakkato ist der Hausstil; siehe Befund 23 |
| Fragmentkette (mindestens drei Sätze, davon zwei mit höchstens zwei Wörtern) | 53 von 416 Blasen: Opa 16 von 50, Max 14 von 133, Pixel 11 von 101 | nicht gezählt | bei Opa Stimme |
| Kurzer Schlusssatz (höchstens drei Wörter nach zwei Sätzen), gesprochen | 64: Max 23, Pixel 13, Opa 13, Oma 6, übrige 9 | nicht gezählt | gleiche Gesamtzahl wie `tx.md`; die Mehrheit kommt von Max und Pixel |
| Etikett-Schluss „Das ist / war / zählt / klang …“ ab dem zweiten Satz | 18 Blasen | 18 | nach dem Lesen bleiben zehn echte: `DACH_OPA_0102`, `DACH_MAX_0280`, `RIEG_MAX_0210`, `RIEG_MAX_0240`, `RUF_ZEL_0040`, `RUF_ZEL_0310`, `RAET_PIX_0130`, `AUFL_PIX_0560`, `WOHN_MAX_0070`, `WOHN_MAX_0120` |
| Spielevergleich (Endgegner, Quest, Dungeon …) | 13 Blasen, davon 5 in `RIEG`, 4 in `WOHN` | 13 | `tx.md` zählt 11; neu dabei `RIEG_MAX_0240` (Pause-Taste) und `RAET_MAX_0450` (Endkampf) |
| Regiewort im Erzähltext | 16 | 16 | `DACH` 1, `RAET` 1, `SUPM` 2, `ABSP` 12 |
| Nummerierte Welt im Sprechtext | 1 | 1 | `FI_AUFL_PIX_0080`; im ganzen Spiel die einzige Sprechzeile mit „Welt N“ (sonst nur Menütexte `UI_*`) |
| Pixels Rückschau („Ich habe es gesagt“, „Ich hab's gewusst“, „der Einzige“, „war richtig“) | 8 Blasen | wie deutsch | `DACH_PIX_0160_2`, `AUFL_PIX_0080`, `0240`, `0310`, `0540`, `WOHN_PIX_0060_2`, `0170`, `INV_PIX_0045` (Reserve) |
| Nachgeschobenes Fragment mit Präposition („… Mit Teig.“) | 18 Blasen: Opa 8, Pixel 6, Max 2, Oma 1, Roboter 1 | 17 | 8 davon in `AUFL` |
| Pixel „dein Opa“ / „dein Großvater“ | 3 / 2 | 3 / 2 | Befund 24 |
| Englisch: Granny / Grandma / your grandmother | | 1 / 23 / 4 | Befund 25 |
| Englisch: detonator / capsule | | 9 / 1 | Befund 26 |
| Englisch: cupboard / wardrobe | | 4 / 1 | Befund 27 |
| Englisch: Kurzformen bei Pixel | | 0 | Stimme gehalten |
| Englisch: Füllwörter gegen Deutsch | | actually 3, really 4, honestly 1, of course 3 | deutsche Entsprechungen mindestens gleich häufig; die Übersetzung fügt keine hinzu |

Englisch im Vergleich: Die Übersetzung hat kein Muster hinzugefügt. Sie hat zweimal „und zwar“ entfernt (`FI_WOHN_MAX_0150`, `FI_ABSP_PIX_0200_2`), was den Sätzen guttut. Alle deutschen Befunde der Regeln 1, 3, 4 und 10 stehen im Englischen genauso. Ein Muster liest sich englisch stärker: `FI_SUPM_MAX_0080` „No static, no channel, just a door that opens by itself.“ ist im Englischen eine der bekanntesten Formen.

## 3. Befunde

Gereiht nach Regel. „Neuaufnahme“: `de/en` = beide Sprachen, „keine“ = Erzähltext, nur Text. Wo ich „lassen“ empfehle, steht der Grund.

| Nr. | Schlüssel | Original | Regel | Was genau | Vorschlag deutsch / englisch | Neuaufnahme | Pointe verloren? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `FI_AUFL_MAX_0300` | Deshalb die Reiseposter. Deshalb die Kiste mit den Fernbedienungen. Und deshalb „Vorheizen“. | 4, dazu 1 und 10 | Rückschau: Die Zeile hakt drei frühere Andeutungen ab und erklärt damit, was der Text angelegt hat. Dreimal derselbe Satzanfang, Pixel hängt mit `0310` ein viertes „Deshalb“ an. | Fassung des Berichts übernehmen: „Deshalb also ‚Vorheizen‘. Und ich dachte, du heizt die Welt vor.“ / "So that's why "preheat". And I thought you were preheating the world." | de/en | nein. Poster und Kiste bleiben unerklärt (siehe R6-TX-03), das waren Erklärungen, keine Pointen. |
| 2 | `FI_ABSP_NAR_0100`, `0110`, `0110_2`, `0120`, `0120_2`, `0130`, `0140`, `0140_3`, `0145`, `0145_3`, `0150`, `0150_2` | Foto 1: Alle um den Couchtisch, … Unterschrift: „Der Kuchen war keine Lüge.“ | 4, dazu 9 | Entwurfssprache im angezeigten Text: „Foto N:“ und „Unterschrift:“ sind Etiketten mit Doppelpunkt, die Beschreibung steht neben dem Bild. | Etiketten streichen. Beschreibung nur dort lassen, wo sie einen Witz trägt, den das Bild nicht zeigt (zu prüfen am Bild: „unentschlossen“, „zu spät“, „Pixel beschwert sich zurück“). Sonst nur die Unterschrift, wie im Bericht. | keine | möglich, siehe Abschnitt 6 |
| 3 | `FI_AUFL_PIX_0080` | Bäckerei. Ich habe es gesagt, nach Welt 2, laut und deutlich, mit Niesen. | 4 | „Welt 2“ ist ein Wort aus dem Entwurf. Die Figuren sagen sonst „Kanal 7“ (`FI_RUF_MAX_0110`) oder „Ägypten“ (`FI_INV_PIX_0045`); Pixel selbst sagt in derselben Szene „Seit Kanal 42.“ (`FI_AUFL_PIX_0240`). | Bäckerei. Ich habe es gesagt, nach Kanal 7, laut und deutlich, mit Niesen. / Bakery. I said so, after channel 7, loud and clear, with a sneeze. | de/en | nein |
| 4 | `FI_SUPM_NAR_0050`, `FI_SUPM_NAR_0090_2`, `FI_DACH_NAR_0010_2` | Schnitt. Supermarkt-Eingang am späten Abend. / … Schwarzblende. / … Schnitt auf den Dachboden. | 4 | Schnittanweisungen im angezeigten Text. | Fassungen des Berichts, englisch dazu: „Später Abend. Der Supermarkt hat noch auf.“ / "Late evening. The supermarket is still open." Die beiden anderen: Regiewort streichen. | keine | nein |
| 5 | `FI_RAET_NAR_0260` | Max richtet die Zündkapsel auf den Empfänger. Vier Tasten leuchten. Der Spieler wählt. | 4 | Der Text spricht über den Spieler. | Letzten Satz streichen, englisch ebenso ("… Four buttons light up."). | keine | nein |
| 6 | `FI_WOHN_NAR_0300` | Max sieht den Zettel an. Dann steht er auf. Er nimmt ihn nicht. | 4 | Doppelte Vorschau: Der Erzähler sagt, was Opa in `0340` als Pointe sagt („Du hast es ja gar nicht genommen.“). | Letzten Satz streichen, englisch ebenso ("… Then he stands up."). | keine | nein, Opas Pointe gewinnt |
| 7 | `FI_AUFL_MAX_0250` | Und was er backt, wolltest du mir im Comic-Kanal sagen. Dann kam der Amboss. | 4 | Rückschau zum zweiten Mal im Finale (nach `FI_DACH_PIX_0160_2`); gezeigt wurde es schon in Welt 4. | lassen: Die Zeile ist die Vorlage für Pixels `0260` („Das zählt als Zensur. …“), und die bringt Neues. | keine | |
| 8 | `FI_AUFL_PIX_0080`, `0240`, `0310`, `0540`, `FI_WOHN_PIX_0060_2`, `0170`, `FI_DACH_PIX_0160_2` | Ich habe es gesagt … / Ich hab's gewusst. Seit Kanal 42. / Mein Stapel war richtig. / Ich habe es schon einmal gesagt … / Ich war der Einzige in diesem Haus, der hingesehen hat. / Ich war die ganze Zeit der Einzige mit einem Plan. | 4 und 10 | Bauplan kehrt wieder: Pixel meldet in sieben gespielten Blasen, dass er es vorher wusste. Das ist seine Stimme, aber vier davon fallen in der Auflösung, und im Wohnzimmer steht zweimal derselbe Satzbau („Ich war … der Einzige …“). | Nur das Paar im Wohnzimmer lösen, bei `0170`: Ich hatte die ganze Zeit einen Plan. Schriftlich. Das darfst du gern weitererzählen. / I had a plan the whole time. In writing. Feel free to tell people. Rest lassen. | de/en, nur wenn ohnehin aufgenommen wird | nein, „Schriftlich.“ kommt dazu |
| 9 | `FI_HINT_PIX_0100` → `FI_RAET_HAU_0120` → `FI_RAET_PIX_0130` | Er wird sie grüßen. Lass ihn. / … Servus, Tür. / Er hält eine Ofentür und grüßt sie dabei. … | 4 | Derselbe Gag wird angekündigt, gezeigt und zusammengefasst. Tritt nur auf, wenn der Spieler Hinweisstufe 3 abruft und den Roboter dabeihat. | lassen: selten, und „Lass ihn.“ ist für sich gut. | keine | |
| 10 | `FI_WOHN_MAX_0070` | Der Kuchen. Schief, braun und warm. Das war also der Endgegner, und Oma hat ihn eben besiegt. | 1 | Bilanzsatz mit „also“, der die Szene erklärt; dazu der vierte „Endgegner“. | Der Kuchen. Schief, braun und warm. Oma ist schon beim zweiten Stück, und Opa guckt bei jedem Bissen, als käme gleich die Note. / The cake. Lopsided, brown and warm. Grandma's already on her second slice, and Grandpa watches every bite as if he's about to be marked on it. | de/en | ja, eine: „Oma hat den Endgegner besiegt“. Dafür kommt Opas Blick dazu. |
| 11 | `FI_AUFL_PIX_0540_2` und `FI_ABSP_PIX_0200` | Sie hat es gegessen. Freiwillig. Mit Genuss. / Er hat die Milch geholt. Freiwillig. Ohne Passwort. | 1 und 10 | Zweimal derselbe Bau von derselben Figur, und beide Male sagt er nur, was eben gezeigt wurde (Oma kaut in `NAR_0520`; die Milch ist das Ende des Spiels). | Die erste ändern, die Schlusszeile lassen: Ihre Mutter hat so etwas also mit Absicht gebacken, und zwar für Menschen. / So her mother baked such things on purpose, and for humans at that. | de/en (eine Blase) | nein. Die neue Zeile antwortet auf Omas „Wie von Mutti.“ |
| 12 | `FI_ABSP_PIX_0040`, `0040_2` | Das ist ein Cliffhanger. Ich hasse Cliffhanger, junger Mann. // Ich hasse sie fast so sehr wie Zeitreisen, und das will etwas heißen. | 1 und 2 | Blase 1 benennt den Gag, den Toadi und Max gerade gespielt haben. Blase 2 endet auf eine Floskel, die an jedem Vergleich hängen könnte. | Nur Blase 2: Ich hasse sie fast so sehr wie Zeitreisen. Bei Zeitreisen weiß man wenigstens vorher, wie es ausgeht. / I hate them almost as much as time travel. With time travel one at least knows beforehand how it ends. | de/en (eine Blase) | nein, eine kommt dazu |
| 13 | `FI_RAET_PIX_0320_2` | Das war eine sehr kurze Sendung. Aber eine sehr deutliche. | 1 | Kommentarsatz, der nur sagt, wie man die Schlagzeile davor nehmen soll. | Das mit der Milch nehme ich persönlich. / The part about the milk I take personally. | de/en | nein. Der Wink auf den Geburtstag steht dann unkommentiert in Blase 1 und wirkt von selbst. |
| 14 | `FI_RUF_ZEL_0350` | … Ich liebe ihn. Ich suche trotzdem weiter. Man sucht immer weiter. | 1, dazu 2 | Der letzte Satz wiederholt den vorletzten als Lebensweisheit und könnte in jeder Szene stehen. | … Ich liebe ihn. Ich suche trotzdem weiter. Sieben Stockwerke, Max. Mit Einkäufen. / … I love it. I'm still looking. Seven floors, Max. With the shopping. | de/en, nur wenn ohnehin aufgenommen wird | die Sentenz geht verloren, keine Pointe. Max' Anschluss `0400` („Und was suchst du jetzt?“) und `0410` („Was mit Aufzug.“) passen besser. |
| 15 | `FI_RIEG_MAX_0210` | Zu klein für mich, zu hoch für Pixel, und für Oma sowieso viel zu weit oben. Das ist kein Ausgang. | 1 | Bilanzsatz nach einer Dreierreihe, die es schon gezeigt hat. | Zu klein für mich, zu hoch für Pixel, und für Oma sowieso viel zu weit oben. Da kommt höchstens der Rauch raus. / … The only thing getting out that way is the smoke. | de/en, nur wenn ohnehin aufgenommen wird | nein |
| 16 | `FI_SUPM_MAX_0080`, `0080_2` | Kein Rauschen, kein Kanal, nur eine Tür, die von selbst aufgeht. // Zum ersten Mal heute will niemand was von mir. | 3 (Form) und 1 | „Kein X, kein Y, nur Z“ plus Bilanz mit „Zum ersten Mal“. Zwei Signale in einer Zeile, englisch deutlicher. | lassen empfohlen: Es ist die letzte Zeile vor dem Abspann, und vier Welten haben Rauschen und Kanal tatsächlich gesetzt. Ausweichfassung für Blase 1, falls es ihm selbst auffällt: Die Tür geht von selbst auf. Ich hab nicht mal was gedrückt. / The door opens by itself. I didn't even press anything. | keine; sonst de/en | bei der Ausweichfassung geht der Rückbezug auf das Rauschen verloren |
| 17 | `FI_RIEG_MAX_0090` | Verriegelt. Richtig verriegelt. Das ist kein Bug, das ist ein Feature, und ich hasse es. | 3 (nur Form) | „kein X, das ist Y“, aber als Zitat einer festen Wendung mit eigener Pointe („und ich hasse es“). Nach diesen Regeln kein KI-Klang. | lassen. Der Ersatz des Berichts trägt selbst Regel 3 (Abschnitt 6). | keine | |
| 18 | `FI_RUF_PIX_0230_2` (und `FI_INV_PIX_0015`, Reserve) | Ich sage das nicht als Vorwurf. Ich sage es fürs Protokoll, und das Protokoll vergisst nichts. | 3 (nur Form) | Abwehr eines Einwands, den keiner erhoben hat, im selben Bau wie die Ei-Zeile aus Zwischenspiel 1 (`ZS1_DACH_PIX_0324`). Hier ist die Abwehr der Witz. | lassen (Stimme). Merken: kein drittes Mal. | keine | |
| 19 | `FI_RIEG_MAX_0090`, `0110`, `0115`, `0170`, `0240`; darin `0110` und `0155` | … Fehlt nur die Lebensleiste. / … Fehlt nur noch eine legendäre Gebrauchsanweisung. / … Endgegner haben immer eine zweite Phase … / … war der Rest Tutorial. / … Pause-Taste versteckt hat. | 10 | Fünf Zeilen von Max im selben Raum enden auf einen Spiele- oder Fernsehvergleich, zwei davon mit demselben Schlusssatz „Fehlt nur …“. | `0110` mit der Fassung des Berichts: … und ein kleines rundes Fenster. Wie eine Waschmaschine, die was vorhat. / … and a little round window. Like a washing machine that's up to something. Rest lassen. | de/en | „Lebensleiste“ geht verloren, die Waschmaschine ist die bessere Pointe |
| 20 | `FI_RUF_ZEL_0040` und `FI_RUF_HAU_0170` | Eine verschlossene Tür, ein durchgedrehter Vermieter und ein Dachboden? Ich komme. Das ist meine Kernkompetenz. / … Verriegelt, sagst du? Ordnungsgemäß? Dann komm ich. Ordnung ist mein Fach. | 10 | Zwei Helfer sagen mit demselben Bau zu: Lage als Frage, „Ich komme“, „X ist mein Y“. Mit dem Roboter hört man beide. Vier der sieben Antworten beginnen mit der Lage als Frage (`ZEL_0040`, `ARC_0120`, `HAU_0170`, `GER_0260`); bei Archimedes und Gerd ist das Stimme. | Wenn `HAU_0170` ohnehin neu aufgenommen wird: Servus, Bursche. Verriegelt, sagst du? Ordnungsgemäß? Dann komm ich. So was will ich sehen. / Greetings, lad. Locked, you say? Properly? Then I'm coming. That I want to see. Sonst lassen. | de/en, nur dann | „Ordnung ist mein Fach“ geht verloren. Dafür trägt die neue Zeile bis zu `FI_RAET_HAU_0410` („Ich öffne nichts, was ordnungsgemäß ist.“). |
| 21 | `FI_WOHN_MAX_0085` und `0120` | Opa sagt, das ist Absicht. Oma sagt, das ist Opa. Beide haben recht. / Opa sagt, Fernsehen zum Geburtstag sei Tradition. Oma sagt nichts. Das ist schlimmer. | 10 | Zweimal „Opa sagt … Oma sagt … Urteil in drei Wörtern“ im selben Raum. | lassen: beide Schlusssätze bringen die Pointe, und `0085` ist ein zweites Ansehen. | keine | |
| 22 | `FI_RAET_MAX_0420` und `FI_RAET_PIX_0430`; `FI_RAET_MAX_0390` und `FI_RAET_ZEL_0400` | Der Löffel passt nicht in den Riegel. Er klebt bloß dran, und das hilft keinem. / Die Thunfischdose hält keine Ofentür. Sie hält mich bei Laune, und das ist ihre einzige Aufgabe. | 10 | Fehlversuch-Zeilen paarweise im selben Bau. | lassen: Man hört sie einzeln, und der Kontrast antwortet auf das, was der Spieler gerade versucht hat. | keine | |
| 23 | 18 Blasen, darunter `FI_AUFL_OPA_0280_2`, `FI_WOHN_PIX_0420`, `FI_AUFL_PIX_0540_2`, `FI_WOHN_PIX_0140_2`, `FI_ABSP_PIX_0200`, `FI_WOHN_OMA_0430`, `FI_WOHN_HAU_0390` | Er ist explodiert. Live. Mit Teig. Auf Zappi. / Romantisch. Mit Teig. / … Mit Genuss. / … Mit Zahlen. / … Ohne Passwort. / … Mit einem Kuchen. / … Mit dem Geschirrtuch. | 10 | Fünf Figuren benutzen dasselbe Mittel: Aussage, dann ein nachgeschobenes Fragment mit „Mit …“. Bei Opa ist es die Stimme des Geständnisses, „Romantisch. Mit Teig.“ ist ein gewolltes Echo. Bei Pixel kommt es sechsmal. | Kein Umschreiben nötig. Befund 11 nimmt eine Pixel-Stelle heraus. Bei neuen Zeilen für Pixel darauf achten. | keine | |
| 24 | `FI_RAET_PIX_0060_2`, `FI_HINT_PIX_0120`, `0160` gegen `FI_HINT_PIX_0010`, `0200_2` | Sieh dir deinen Opa an. / … was dein Opa in der Hand hatte. / Dein Opa schreit … gegen Dein Großvater brüllt … | 6 | Zwei Wörter für dieselbe Person aus demselben Mund. Pixels Wort ist „dein Großvater“. | Wie R6-TX-07: bei der nächsten Aufnahme auf „Großvater“ / "grandfather" ziehen. | de/en (drei Blasen), nur dann | nein |
| 25 | `FI_HINT_PIX_0210` (en) | Granny's biscuit bag is in the lost-and-found box. … | 6 | Einmal „Granny“ gegen 23-mal „Grandma“ und viermal „your grandmother“ bei Pixel. | Wie im Bericht: Your grandmother's biscuit bag … | en | nein |
| 26 | `FI_RAET_OPA_0440` (en) | The cell is nothing without the capsule! Nothing! Power without a purpose! | 6 | „Zündkapsel“ heißt im Englischen sonst neunmal „detonator“. „capsule“ hat dort keinen Bezug. | The cell is nothing without the detonator! Nothing! Power without a purpose! | en | nein |
| 27 | `FI_AUFL_PIX_0560_2` gegen `FI_WOHN_NAR_0220_2`, `0225_2`, `0280`, `0320` (en) | … on top of the wardrobe. gegen … a cat on the cupboard. | 6 | Derselbe Schrank heißt gesprochen „wardrobe“, im Erzähltext viermal „cupboard“. | Die vier Erzählblasen auf „wardrobe“ ziehen (nur Text). Oder Pixels Zeile bei Gelegenheit auf „cupboard“. | keine (oder en) | nein |
| 28 | `FI_RIEG_PIX_0230_2`, `FI_HINT_PIX_0140_2`, `FI_ABSP_NAR_0140_3` / `0145_3` (en) | Think about who tends to come in through ways in. / I hate it when I have to list work steps. / Caption: "Caretakers among themselves." | 5 (Germanismen, drei Einzelsignale) | Wörtlich aus dem Deutschen („durch Eingänge“, „Arbeitsschritte“, „unter sich“). Kein Cluster, drei Abschnitte. | Think about who comes in when there is a way in. / I hate it when I have to spell out the steps. / "Caretakers talking shop." | en für die zwei Sprechzeilen, nur wenn ohnehin aufgenommen wird; Bildtext keine | nein |

Grenzfälle, die ich nach den Regeln geprüft habe und lassen würde (Form von Regel 1, aber der Satz bringt Neues oder trägt das Thema):

| Schlüssel | Original | Warum lassen |
| --- | --- | --- |
| `FI_DACH_MAX_0280` | Okay. Das klang jetzt ziemlich nach Endgegner. | Kommentar zu Opas Zeile, aber der Schlussknopf der Szene und der Start des Motivs. |
| `FI_DACH_OPA_0102`, `FI_DACH_PIX_0106` | … Das ist der ganze Trick. / … Mehr Rätsel ist das hier wirklich nicht. | Zwei Drängel-Zeilen mit demselben Schluss; sie sollen genau das sagen. |
| `FI_RAET_PIX_0130` | Er hält eine Ofentür und grüßt sie dabei. Das ist der höflichste Roboter, den ich kenne. | Erklärt „Servus, Tür.“, ist aber die Vorlage für Blase 2 („Zugegeben, ich kenne nur zwei …“). |
| `FI_RAET_MAX_0230` | … Zündkapsel. Mit Tasten. Oh nein, ich klinge schon wie Opa. | Erklärt den Rückgriff auf `FI_DACH_OPA_0140`, trägt aber das Thema (Max wird wie Opa, vgl. `FI_RIEG_MAX_0280`). |
| `FI_RIEG_MAX_0225` | … Ich dreh mich weg. Das hab ich da drüben gelernt. | Nachsatz erklärt, verweist aber auf Welt 4. |
| `FI_AUFL_PIX_0560` | Sie hat nicht ein einziges Mal die Stimme erhoben. Das ist Macht, junger Mann, echte Macht. | Etikett, aber Pixels Blick auf Oma und Vorlage für „Ich werde sie studieren.“ |
| `FI_WOHN_MAX_0350` | … Man macht eine Quest fertig, bevor man die nächste anfängt. | Sentenz als Schluss; laut `tx.md` entschieden. |
| `FI_AUFL_MAX_0200` bis `0200_3` | Ich war in vier Welten. … Für einen Einkaufszettel. | Aufzählung als Rückschau, aber am Ende des Ganzen erlaubt Regel 4 die Zusammenfassung, und die Pointe ist neu. |

## 4. Die zehn schwächsten Zeilen des Finales nach diesen Regeln

„Schwach“ heißt: deutlichstes Muster nach dem Humanizer, nicht schlechtester Witz.

| Rang | Schlüssel | Regel | Grund in einem Satz |
| --- | --- | --- | --- |
| 1 | `FI_AUFL_MAX_0300` | 4, 1, 10 | Drei Fäden werden mit dreimal „Deshalb“ rückblickend abgehakt. |
| 2 | `FI_ABSP_NAR_0100` bis `0150_2` | 4, 9 | „Foto N:“ und „Unterschrift:“ im Text, den jeder Spieler sieht. |
| 3 | `FI_AUFL_PIX_0080` | 4 | „nach Welt 2“: einzige Sprechzeile des Spiels mit einem Wort aus dem Entwurf. |
| 4 | `FI_SUPM_NAR_0050`, `FI_SUPM_NAR_0090_2`, `FI_DACH_NAR_0010_2`, `FI_RAET_NAR_0260` | 4 | „Schnitt.“, „Schwarzblende.“, „Der Spieler wählt.“ |
| 5 | `FI_WOHN_MAX_0070` | 1 | „Das war also der Endgegner …“ erklärt die Szene. |
| 6 | `FI_AUFL_PIX_0540_2` (mit `FI_ABSP_PIX_0200`) | 1, 10 | Derselbe Dreischritt „… Freiwillig. Mit/Ohne …“ zweimal, beide Male Nacherzählung. |
| 7 | `FI_ABSP_PIX_0040_2` (mit `0040`) | 2, 1 | „und das will etwas heißen“ als Schluss, davor wird der Gag benannt. |
| 8 | `FI_WOHN_NAR_0300` | 4 | Der Erzähler nimmt Opas Pointe vorweg. |
| 9 | `FI_RAET_PIX_0320_2` | 1 | Kommentar, wie die Schlagzeile zu nehmen ist. |
| 10 | `FI_RIEG_MAX_0110` und `0155` | 10 | Zweimal „Fehlt nur …“ im selben Raum, mitten in fünf Spielevergleichen. |

Knapp dahinter: `FI_RUF_ZEL_0350`, `FI_RIEG_MAX_0210`, `FI_SUPM_MAX_0080`, `FI_RUF_HAU_0170` mit `FI_RUF_ZEL_0040`, `FI_WOHN_PIX_0170`.

## 5. Abgleich mit `tx.md`

### Die zehn schwächsten Zeilen, Finale (Liste aus `tx.md`)

| Nr. dort | Schlüssel | Ergebnis | Begründung |
| --- | --- | --- | --- |
| 1 | `FI_AUFL_MAX_0295` | nicht bestätigt | Die Zeile trägt kein Muster. Dass Opa nicht antwortet, ist Handlung. Der Fund bleibt richtig, gehört aber nicht zum KI-Klang. |
| 2 | `FI_AUFL_MAX_0300` | bestätigt (Regel 4, dazu 1 und 10) | hier Rang 1 |
| 3 | `FI_RAET_NAR_0260` | bestätigt (Regel 4) | |
| 4 | `FI_ABSP_NAR_0100` bis `0150_2` | bestätigt (Regel 4, dazu 9) | 12 Blasen gezählt, nicht nur die fünf ersten |
| 5 | `FI_SUPM_NAR_0050`, `0090_2`, `FI_DACH_NAR_0010_2` | bestätigt (Regel 4) | |
| 6 | `FI_WOHN_NAR_0300` | bestätigt (Regel 4, doppelte Vorschau) | |
| 7 | `FI_RIEG_MAX_0090` | anders zu bewerten | Form von Regel 3, aber Zitat einer festen Wendung mit eigener Pointe. Dass die Vorlage schon in `W4_RAU_FLI_0050_3` steht, ist eine doppelte Anspielung, also Geschmack. Lassen. Der vorgeschlagene Ersatz trägt selbst Regel 3. |
| 8 | `FI_WOHN_MAX_0070` | bestätigt (Regel 1) | Der Grund „vierter Endgegner“ ist Regel 10; die Zeile fällt schon wegen des Bilanzsatzes. |
| 9 | `FI_HINT_PIX_0080` (en) | nicht bestätigt | Kein Muster. Dem Witz fehlt im Englischen der Anker, das ist Lokalisierung. |
| 10 | `FI_HINT_PIX_0210` (en) | anders zu bewerten | Regel 6 (einheitliche Begriffe). Ursache ist die Übersetzung, nicht der Klang. |
| Grenzfall | `FI_AUFL_MAX_0250` | bestätigt (Regel 4), lassen | wie dort |
| Grenzfall | `FI_SUPM_MAX_0075` | nicht bestätigt | „Jeder Laden ist ein Dungeon …“ bringt eine neue Beobachtung; kein Erklärsatz. |
| Grenzfall | `FI_WOHN_MAX_0350` | Form von Regel 1 (Sentenz), entschieden | nicht neu aufgerollt |

### Funde

| Fund | Ergebnis | Begründung |
| --- | --- | --- |
| R6-TX-01 | nicht bestätigt als KI-Klang | Handlung, siehe oben. Der Textvorschlag dazu hat einen Sachfehler (Abschnitt 6). |
| R6-TX-02 | bestätigt (Regel 4) für die 16 Finale-Blasen | Die sieben Stellen aus Welt 4 habe ich nicht geprüft. |
| R6-TX-03 | bestätigt (Regel 4, 1, 10) | |
| R6-TX-04 | (a) bestätigt (Regel 4). (b) bestätigt (Regel 4), lassen. | Die siebenfache Benennung von Max' Aufstehen kreuzt Befund 11: `FI_ABSP_PIX_0200` wiederholt den Bau von `FI_AUFL_PIX_0540_2`. |
| R6-TX-05 | bestätigt, aber als Regel 10 (Gleichförmigkeit), nicht als Wortwahl | Gezählt 13 Blasen statt 11; dazu neu das doppelte „Fehlt nur …“. |
| R6-TX-07 | anders zu bewerten: Regel 6 und Stimme | Im Finale 3 „dein Opa“ gegen 2 „dein Großvater“. |
| R6-TX-12 | nicht bestätigt | Lokalisierung, kein Muster. Der Ersatz ist frei von Mustern, aber brav (Abschnitt 6). |
| R6-TX-13 | Finale-Teil bestätigt als Regel 6 | Nur `FI_HINT_PIX_0210` geprüft. Dazu zwei neue Fälle derselben Art (Befunde 26 und 27). |
| R6-TX-14 | im Finale nicht vorhanden | „Honestly“ steht einmal (`FI_RUF_MAX_0210`) und hat mit „Ehrlich gesagt“ eine deutsche Vorlage. Die vier Stellen aus Welt 4 habe ich nicht geprüft. |

### Wo diese Notiz vom bisherigen Kapitel abweicht

- Gesamturteil gleich: gering, deutsch und englisch.
- Auflösung: dort gering (4 %), hier gering bis mittel. Die Bauplan-Zählung von `tx_zaehlen.py` sucht Wörter; die Rückschau (Regel 4) findet sie nicht.
- Abspann: dort gering mit Vorbehalt, hier mittel, weil 15 von 29 Blasen ein starkes Muster tragen.
- Hilferuf: dort mittel wegen Zeldinas Aufzählungen, hier gering. Die Aufzählungen sind nach diesen Regeln erlaubt; auffällig ist der gleiche Bau zweier Zusagen.
- Supermarkt und Inventar fehlen in der Raumtabelle dort (351 gesprochene Blasen stimmen, die Abschnitte sind nicht ausgewiesen). Hier: Supermarkt gering bis mittel, Inventar kein.
- „Kurzer Schlusssatz … im Finale Stimme von Oma und Opa“: Von den 64 Treffern kommen 19 von Oma und Opa, 36 von Max und Pixel. Kein Fund, aber die Begründung trägt nur zum Teil.
- Neu: Befunde 3, 8, 9, 11 bis 16, 18, das doppelte „Fehlt nur …“ in 19, 20 bis 23, 26 bis 28.

## 6. Die Textvorschläge des Berichts, geprüft

Geprüft: Spalte „Neue Fassung“ beider Listen in `bericht/06-ki-klang.md`, die Fundtabelle dort und die Fundtabelle in `bericht/05-humor-und-ton.md`. Der Katalog findet in keinem Vorschlag einen Treffer (`hz_fi.py --vorschlaege`); die Urteile unten kommen vom Lesen. Meine besseren Fassungen sind im selben Lauf mitgeprüft.

### Welt 4

| Stelle | Vorschlag des Berichts | Urteil | Pointe verloren? | Bessere Fassung |
| --- | --- | --- | --- | --- |
| W4-1 `W4_VERH_MAX_0275` | „SEITE DREI!“, fett, mit Knall-Effekt. Hier brüllt einen schon das Inhaltsverzeichnis an. | **trägt Muster (Regel 1).** „Hier … schon X“ ist derselbe Bau wie „Sogar X … hier“, nur umgestellt, und erklärt den Knall noch einmal. Außerdem ist eine Seitenzahl kein Inhaltsverzeichnis. | nein | „SEITE DREI!“, fett, mit Knall-Effekt. Auf Seite vier kommt dann vermutlich ein Tusch. / "PAGE THREE!", in bold, with a bang effect. Page four presumably gets a fanfare. |
| W4-2 `W4_SAV_MAX_0265` | … Ba-dum-tss. Danke, Wetter. Ich hatte gar nichts gesagt. | frei von Mustern | nein, die neue ist besser | Englisch fehlt im Bericht: … Ba-dum-tss. Thanks, weather. I hadn't even said anything. |
| W4-3 `W4_SIT_MAX_0210` | … Opa würde zwei Gabeln nehmen. Eine für jede Hand. | **trägt Muster (Regel 1).** Der Nachsatz erklärt, was „zwei Gabeln“ schon sagt: ein braver zweiter Satz. | ja: Opas großes Wort („Ereignis“) | … Opa würde zwei Gabeln nehmen und es Forschung nennen. / … Grandpa would take two forks and call it research. |
| W4-4 `W4_FABR_MAX_0050` | … Die Stadt ruft um Hilfe. Nach einem Käse. So schlimm steht es also. | **trägt Muster (Regel 1).** „So schlimm steht es also.“ sagt nur, wie man den Witz nehmen soll. | nein | … Die Stadt ruft nach jemandem. Nach einem Käse. Ich hoffe, er geht ran. / … The city is calling for someone. For a cheese. I hope it picks up. |
| W4-5 `W4_FRIE_PIX_0145_2` | Ich frage nicht, wie. Das habe ich auf dem Dachboden deines Großvaters gelernt. Dort dreht sich auch einiges ohne Strom. | frei von Mustern | ja: „meine Vorfahren“, ein Pixel-Motiv (achtmal im Spiel). Ob sich auf dem Dachboden etwas ohne Strom dreht, habe ich nur über eine Suche geprüft: belegt ist nur der Propeller (`P0_DACH_MAX_1675`). | Wenn das Motiv bleiben soll: Ich frage nicht, wie. Das haben mir meine Vorfahren beigebracht, und der Dachboden deines Großvaters hat es bestätigt. |
| W4-6 `W4_RAU_NSP_0170` | Eilmeldung: Auf einem Dachboden … | frei (nur die Präposition) | nein | |
| W4-7 `W4_VERH_HYA_0440` | Blasen neu geteilt | frei | nein | |
| W4-8 `W4_GLUE_GER_0045` (en) | … Three syllables, and today the third one's free! | frei, in Gerds Stimme | nein | |
| W4-9 `W4_TEST_FLI_0098` (en) | With buttons-buttons! … | frei | nein | |
| W4-10 `W4_HALL_PIX_0150` | Dein Großvater kennt den Hausherrn persönlich und teilt es dir über eine Lichterkette mit. Ein Brief hätte mehr Stil gehabt. | **trägt Muster (Regel 10, Editing-Schutz).** Der Fund war ein Wort. Der angehängte Satz ist ein braver zweiter Satz, und die Blasen 2 und 3 („Vertrauensbruch“, „wird auch gebissen“) bringen die Pointe ohnehin. | nein | Nur das Wort tauschen: Dein Großvater kennt den Hausherrn persönlich und erzählt es dir über eine Lichterkette. / Your grandfather knows the man in charge personally and tells you via fairy lights. |

### Finale

| Stelle | Vorschlag des Berichts | Urteil | Pointe verloren? | Bessere Fassung |
| --- | --- | --- | --- | --- |
| FI-1 und R6-TX-01, neue Erzählzeile nach `FI_AUFL_MAX_0295` | Opa sagt nichts. Er nimmt die Brille ab und putzt sie am Kittel. Ziemlich lange. | frei von Mustern, aber **Sachfehler**: Opa trägt eine Strickjacke (`FI_WOHN_NAR_0280_2`, `docs/grafik/00-stil-und-werkzeuge.md` Z. 305). „Kittel“ und eine Brille für Opa stehen in keinem Text. „Opa sagt nichts.“ wäre nach `FI_AUFL_NAR_0190` („Niemand sagt etwas.“) das zweite Mal in der Szene. | | Opa nimmt den Schraubenzieher vom Ohr, dreht ihn in der Hand und steckt ihn wieder zurück. Ziemlich langsam. / Grandpa takes the screwdriver from behind his ear, turns it over in his hand and puts it back. Rather slowly. (Der Schraubenzieher ist gesetzt: `FI_RIEG_MAX_0170`.) |
| FI-2 und R6-TX-03 `FI_AUFL_MAX_0300` | Deshalb also „Vorheizen“. Und ich dachte, du heizt die Welt vor. | frei von Mustern | nein | Englisch fehlt im Bericht: So that's why "preheat". And I thought you were preheating the world. |
| FI-3 `FI_RAET_NAR_0260` | … Vier Tasten leuchten. | frei | nein | |
| FI-4 `FI_ABSP_NAR_0100` ff. | nur die Unterschriften zeigen | frei | möglich: Drei Beschreibungen tragen eigenen Witz („Ramses zwischen zwei Kuchenstücken, unentschlossen.“, „Hermes kommt zur Tür herein, zu spät.“, „Er beschwert sich bei Pixel. Pixel beschwert sich zurück.“). Wenn das Bild sie nicht zeigt, gehen sie verloren. | Etiketten streichen, die drei Sätze behalten, den Rest dem Bild überlassen. Beispiel Foto 4c: Grimmzahn beschwert sich bei Pixel. Pixel beschwert sich zurück. // „Hausmeister unter sich.“ |
| FI-5 `FI_SUPM_NAR_0050`, `0090_2`, `FI_DACH_NAR_0010_2` | Später Abend. Der Supermarkt hat noch auf. / Das Licht aus dem Laden fällt auf den Gehweg. / Die Goldene Fernbedienung in Max' Hand blinkt einmal. | frei | nein | Englisch fehlt: Late evening. The supermarket is still open. |
| FI-6 und R6-TX-04 (a) `FI_WOHN_NAR_0300` | Max sieht den Zettel an. Dann steht er auf. | frei | nein | Laut `fi.md` (R6-FI-21) steht Max in der Szene schon; das betrifft das Bild, nicht den Vorschlag. |
| FI-7 `FI_RIEG_MAX_0090` | Verriegelt. Richtig verriegelt. Opa nennt so was bestimmt Sicherheitsfunktion. Ich nenn es eingesperrt. | **trägt Muster (Regel 3).** „Er nennt es X. Ich nenne es Y.“ ist die Kontrastformel in anderem Kleid. Dazu wäre es der fünfte „nennt das“-Schluss im Finale (`FI_RAET_MAX_0140`, `FI_HINT_PIX_0040_2`, `FI_HINT_PIX_0210`, `FI_INV_MAX_0040`), und „bestimmt“ stimmt nicht: Opa hat „Sicherheitsverriegelung!“ gerade gerufen (`FI_DACH_OPA_0250`). | ja: Bug und Feature samt „und ich hasse es“ | Original lassen. Wenn der Spielevergleich raus soll: Verriegelt. Richtig verriegelt. Bei Opa klemmt jede Schublade, aber der Riegel läuft wie geschmiert. / Locked. Properly locked. Every drawer of Grandpa's sticks, but the bolt runs like clockwork. |
| FI-8 `FI_WOHN_MAX_0070` | Der Kuchen. Schief, braun und warm. Dafür vier Welten. Oma ist schon beim zweiten Stück. | **trägt Muster (Regel 1).** „Dafür vier Welten.“ ist wieder ein Bilanzsatz und sagt zum dritten Mal dasselbe wie `FI_AUFL_MAX_0200_3` („Für einen Einkaufszettel.“) und das nächste Ansehen `FI_WOHN_MAX_0075` („Er hat vier Welten … hinter sich.“). Vier Kurzsätze in Folge. | ja: Oma besiegt den Endgegner | siehe Befund 10 |
| FI-9 und R6-TX-12 `FI_HINT_PIX_0080` (en) | … Ask him. Politely. He is the formal sort. | frei von Mustern, aber brav: Der Ersatz erklärt nur „Politely“. | ja: der Österreicher-Witz (im Englischen ohnehin ohne Anker) | … Ask him. Politely. His manners came factory-fitted. |
| FI-10 und R6-TX-13 `FI_HINT_PIX_0210` (en) | Your grandmother's biscuit bag … | frei | nein | |
| R6-TX-05 `FI_RIEG_MAX_0110` | … und ein kleines rundes Fenster. Wie eine Waschmaschine, die was vorhat. | frei von Mustern, guter Witz | „Lebensleiste“ (gewollt) | Englisch fehlt: … Like a washing machine that's up to something. |
| R6-TX-02, Welt 4 | Links die Sitcom-Küche mit ihrer Tür, rechts der Keller. / Ein Arbeiter winkt, zieht den Hebel … Und wieder von vorn. | frei | nein | |
| R6-TX-02, Welt 4 `W4_WERB_NAR_0320` | Der Mini-Comic läuft ab. | **trägt Muster (Regel 4, Rest).** Der Satz kündigt an, was Blase 2 dann zeigt, und „Mini-Comic“ bleibt ein Wort aus der Werkstatt. | nein | Blase 1 ganz streichen und mit Blase 2 anfangen: Der Held springt, bevor die Banane liegt, rutscht selbst aus und landet im Käse. |
| R6-TX-13 `W4_EMPF_MAX_0320` (en) | Once I'd have pushed to the front. | frei | nein | |
| R6-TX-07 | „dein Opa“ auf „dein Großvater“ | frei | nein | |
| R6-TX-04 (b), R6-TX-14, R6-TX-15, R6-TX-16 | kein neuer Wortlaut | nichts zu prüfen | | |

Zusammen: 6 Vorschläge mit eigenem Muster (W4-1, W4-3, W4-4, W4-10, FI-7, FI-8), dazu der Rest in `W4_WERB_NAR_0320`. Ein Vorschlag mit Sachfehler (FI-1). Zwei ohne Muster, die ich trotzdem nicht übernehmen würde, weil sie eine Pointe kosten oder brav sind (W4-5, FI-9).

Meine eigenen Fassungen gegen dieselben Regeln: kein Katalogtreffer. Drei tragen ein nachgeschobenes Fragment („Mit Einkäufen.“, „In writing.“, „Nach einem Käse.“), je einmal in Abschnitten, in denen es sonst keins gibt oder das Original es schon hatte. `W4_SIT_MAX_0210` benutzt einmal „nennen“; im selben Raum steht das sonst nicht.

## 7. Nicht geprüft

- Nichts gespielt und nichts gehört. Reihenfolge und Auftritt der Zeilen kenne ich aus der Regie-Spalte in `docs/skript/zwischenspiele-und-finale.md`, die ich für rund 40 Zeilen nachgeschlagen habe, nicht für alle.
- Die Abspann-Fotos habe ich nicht angesehen. Ob eine Bildbeschreibung im Bild steckt, ist deshalb offen (Befund 2, FI-4).
- Welt 4 habe ich nicht gelesen. Die zehn Welt-4-Vorschläge des Berichts habe ich nur am Original der jeweiligen Zeile und ihrer Nachbarblasen geprüft, nicht am ganzen Raum.
- Prolog, Zwischenspiele und Welt 1 bis 3 nur über einzelne Suchen („Welt N“, „nicht als … Ich sage“, „Kittel“, „Brille“, „Strickjacke“, „Pflichtfach“, „Vorfahren“, Niesen in Zwischenspiel 2).
- Englisch als sorgfältiger Leser, nicht als Muttersprachler. Britische Feinheiten nicht bewertet.
- Die Sprechtexte in `docs/audio/betonung/` habe ich nicht geöffnet. Jeder geänderte Wortlaut braucht dort einen neuen Eintrag.
- Ob die neuen Fassungen zu Mundbewegung, Gesten und Länge der Szenen passen, ist nicht geprüft.
- Die Lesemuster in `hz_fi.py` sind Suchhilfen. Sie übersehen andere Wortstellungen und zählen harmlose Treffer mit; die Urteile beruhen auf dem Lesen.
- Die Regeln 7 (geborgte Autorität) und 11 (Belegstärke) sowie die Belegteile von Regel 6 sind auf Spieldialog nicht anwendbar und nicht gewertet.

## Anhang: Aufrufe

```
python3 docs/review/2026-12-23/werkzeuge/hz_fi.py                    # Blasen je Abschnitt, Katalog de/en
python3 docs/review/2026-12-23/werkzeuge/hz_fi.py --lesemuster --ids # Zählungen zu Abschnitt 2 mit Schlüsseln
python3 docs/review/2026-12-23/werkzeuge/hz_fi.py --vorschlaege      # Katalog über alle Textvorschläge
python3 docs/review/2026-12-23/werkzeuge/hz_fi.py --auszug /tmp/hz-fi # Lesefassung je Abschnitt
```
