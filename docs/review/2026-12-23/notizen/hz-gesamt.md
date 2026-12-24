# KI-Klang im ganzen Spiel nach dem Humanizer der RAG-Pipeline 2.0

Nachtrag vom 24. Dezember 2026, Hauptprüfer. Auftrag von Sebastian am 23.12.: den Humanizer der RAG-Pipeline 2.0 nehmen, damit noch einmal über den KI-Klang gehen, und zwar über alle Zeilen des Spiels, nicht nur Welt 4 und Finale. Am Spiel ist nichts geändert.

## A. Was geprüft wurde und womit

**Umfang:** alle 8.027 Zeilen in `game/lokalisierung/texte.csv`, deutsch und englisch. Jede Zeile ist gelesen, nicht nur durchsucht. Von den 1.141 Menüzeilen sind 196 ganze Sätze und bewertet, 945 sind Namen von Räumen und Gegenständen und nur gezählt.

**Maßstab:** die Regeldateien `HUMANIZER_RULE.md` (deutsch und englisch) und der Musterkatalog in `agents.py` der RAG-Pipeline 2.0, Stand 23.12. Der Katalog ist in die Prüfskripte kopiert, damit die Zählung nachvollziehbar bleibt.

**Übertragung auf Spieldialog:** Der Humanizer ist für Fließtext mit Belegen gebaut. Für das Spiel gilt: Ein „Absatz“ ist eine Zeile mit ihren Blasen, im weiteren Sinn alle Zeilen einer Figur am selben Gegenstand oder in derselben Szene. Die Regeln 1 bis 4 zählen ab einem Treffer, die Regeln 5 bis 10 erst als Häufung. Nicht übertragbar sind die Belegpflicht (Teile von Regel 6, Regel 7 und 11), das Verbot von Modalpartikeln und Ich-Perspektive und „Erfinde nichts“. Figurenstimmen sind kein Befund. Der Auftrag an die Teilprüfer liegt in `werkzeuge/hz-auftrag.md`.

| Regel | Im Spiel heißt das |
| --- | --- |
| 1 | Schlusssatz, der den Witz davor erklärt oder bewertet |
| 2 | Floskel, Ankündigung, austauschbarer Satz (passt hinter jeden Gegenstand) |
| 3 | „kein X, das ist Y“, ohne dass jemand X behauptet hat |
| 4 | Regie- und Entwurfssprache im angezeigten Text, Rückschau, doppelte Vorschau |
| 5 | KI-Wörter; im Englischen umgekehrt deutsche Wortstellung |
| 6 | ein Begriff für eine Sache |
| 8, 9 | Gedankenstriche, Anführungszeichen |
| 10 | dieselbe Pointe oder derselbe Satzbau mehrfach am selben Ort |

**Stufen:** A = ändern empfohlen. B = nur ändern, wenn die Zeile ohnehin neu aufgenommen wird. C = Muster ist da, die Zeile kann bleiben.

**Wer:** sechs Teilprüfer, je einer für Prolog mit Zwischenspielen und Menütexten, Welt 1, 2, 3, 4 und Finale. Ihre Notizen habe ich Befund für Befund gelesen, alle Zeilen der Stufen A und B mit Vorschlag einzeln. Wo ich anders werte, steht es in Abschnitt F.

| Teil | Notiz | Skript |
| --- | --- | --- |
| Prolog, Zwischenspiele 1 bis 3, System- und Menütexte | `notizen/hz-pz.md` | `werkzeuge/hz_pz.py` |
| Welt 1 | `notizen/hz-w1.md` | `werkzeuge/hz_w1.py` |
| Welt 2 | `notizen/hz-w2.md` | `werkzeuge/hz_w2.py` |
| Welt 3 | `notizen/hz-w3.md` | `werkzeuge/hz_w3.py` |
| Welt 4 | `notizen/hz-w4.md` | `werkzeuge/hz_w4.py` |
| Finale und Abspann | `notizen/hz-fi.md` | `werkzeuge/hz_fi.py` |

In jeder Notiz stehen in Abschnitt 3a die Zeilen mit Vorschlag deutsch und englisch, in 3b die Baupläne mit allen Schlüsseln, in Abschnitt 5 der Abgleich mit dem Review vom 21.11. Die Skripte prüfen jeden genannten Schlüssel und Wortlaut gegen die CSV.

## B. Urteil

**Das ganze Spiel klingt gering nach KI, deutsch und englisch.** Kein Teil liegt höher. Der Musterkatalog der Pipeline findet in 8.027 Zeilen deutsch 5 und englisch 10 Treffer, alle bis auf einen sind Fehlalarme („im Kern“ ist in Welt 3 ein Ort), und keine Zeile erreicht die Schwelle von zwei Treffern. Gedankenstriche als Satzverbinder: 0. KI-Wörter aus den Regeltexten: 0. Anführungszeichen je Sprache einheitlich.

| Teil | Zeilen | Urteil de / en | Bisher | Befunde A / B / C | Vertont A | Vertont B | Dichteste Stellen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Prolog | 349 | gering / gering | gering (21.11.) | zusammen 3 / 7 / 32 | 0 | 5 | Werkbank auf dem Dachboden |
| Zwischenspiele 1 bis 3 | 316 | gering / gering | ZS1 gering bis mittel (21.11.) | siehe Prolog | 0 | 1 | je die erste Erzählzeile |
| System- und Menütexte | 1.247 | kein bis gering | gering (21.11.) | siehe Prolog | 0 | 1 | keine |
| Welt 1 | 1.484 | gering / gering | gering bis mittel (21.11.) | 4 / 9 / 57 | 3 | 9 | Taverne, Bergwerk, Inventar |
| Welt 2 | 1.515 | gering / gering | gering (21.11.) | 6 / 19 / 56 | 4 | 15, dazu 4 nur englisch | Fährsteg Olympia, Agora |
| Welt 3 | 1.335 | gering / gering | gering (21.11.) | 5 / 10 / 33 | 5 | 9 | Küche der Orakel-Oma, Büroturm |
| Welt 4 | 1.365 | gering / gering | gering bis mittel (23.12.) | 19 / 12 / 22 | 11 | 8, dazu 4 nur englisch | Tasten-Zeilen, Savanne |
| Finale und Abspann | 416 | gering / gering | gering (23.12.) | 28 Befunde, nicht gestuft | 7 | 7, dazu 4 nur englisch | Abspann (mittel), Auflösung |

Die Spalten A, B, C und „Vertont“ geben die Zählung der Teilprüfer wieder; im Finale hat der Teilprüfer nicht gestuft, dort habe ich nach seinen Empfehlungen („ändern“, „nur wenn ohnehin aufgenommen wird“, „lassen“) gezählt. Nach meiner Nachprüfung (Abschnitt F) sind es im ganzen Spiel **28 vertonte Zeilen mit Stufe A** und **52 mit Stufe B**, dazu 12 Zeilen, bei denen nur das Englische zu glätten wäre, und 3 Zeilen, die eine Entscheidung brauchen. Das sind 80 von 6.652 gesprochenen Zeilen, also 1,2 %. Unvertont und damit ohne Aufnahme zu ändern sind 31 Erzählblasen mit Regiesprache.

Die Urteile für Welt 1 und Welt 4 liegen eine halbe Stufe unter den bisherigen. Bei Welt 1 liegt es an der Textrunde vom 3. Dezember, die die Funde vom 21.11. abgearbeitet hat. Bei Welt 4 liegt es am Maßstab: Meine erste Zählung hat jedes „offenbar“, „immerhin“, „trotzdem“ und „und zwar“ als Treffer gewertet. Die Regeln der Pipeline werten das als Figurenstimme und zählen nur Häufungen.

## C. Was im ganzen Spiel wiederkehrt

**1. Der zweite Blick hat oft keine zweite Beobachtung.** Fast alle Befunde der Stufen A und B sind Max' Ansehen-Zeilen, und die meisten davon fallen beim zweiten Klick auf denselben Gegenstand. Der erste Blick beschreibt, der zweite hängt ein Urteil über den ersten an („Das erklärt einiges.“, „Sehr hilfreich.“, „Typisch Götter.“, „Die zwei passen gut zusammen.“). In Welt 3 sind zehn der fünfzehn Zeilen mit Vorschlag solche Zweitblick-Zeilen. Die Vorschläge ersetzen das Urteil durch eine neue Einzelheit oder eine Handlung von Max.

**2. Regiesprache im Erzähltext.** 31 angezeigte, unvertonte Blasen tragen Etiketten aus dem Skript: „Werbeblock:“ (dreimal, je die erste Zeile eines Zwischenspiels), „Beamter 1“, „Ein Fahrradhupen-Geräusch.“, „Schnitt.“, „Bild-in-Bild:“, „Falsche Folge:“, „Foto 1: … Unterschrift:“, „Der Spieler wählt.“. Das bestätigt R6-TX-02 und weitet ihn auf Welt 1, Welt 2 und die Zwischenspiele aus. Welt 3 hat keine einzige solche Zeile.

**3. Dieselbe Pointe zweimal am selben Ort (Regel 10).** Beispiele: Sonnenhüte am Rednerpult (`W2_AGOR_MAX_0080` und `0085`), „kerzengerade. Noch.“ am Glockenturm, „wenigstens“ zweimal an derselben Tasse (`W3_TURM_MAX_0300` und `0305`), „Profi“ dreimal in der Savanne, drei „Sogar“ am selben Drehbuch, „Fehlt nur …“ zweimal am Riegel.

**4. „kein X, das ist Y“ ist kein Problem.** 58 Zeilen in der engen Form im ganzen Spiel, fast alle Stufe C: Es sind Figurenstimmen (Herr Vier, der Automat, M.U.T.T.I., Waldemar, die Goblins), Anspielungen oder Rätselauskünfte, höchstens zwei je Raum.

**5. Englisch.** Die Übersetzung trägt die Muster an denselben Stellen wie das Deutsche. Hinzugefügt hat sie nur in Welt 4 etwas (vier Füllwörter, R6-TX-14). An mehreren Stellen ist sie besser, weil sie „Wer …“-Sentenzen auflöst. Deutsche Wortstellung fällt in Welt 2 an 13 Stellen auf, 4 davon wären bei einer englischen Aufnahme zu glätten.

**Baupläne über die Welten** (Zählung je Teil, alles Stufe C, Schlüssel in den Notizen unter 3b; „n. g.“ = dort nicht eigens gezählt):

| Bauplan | Prolog, ZS | W1 | W2 | W3 | W4 | Wertung |
| --- | --- | --- | --- | --- | --- | --- |
| Erklär- oder Urteilssatz am Schluss (nur Stufe C) | 10 | 32 | 25 | 23 | 14 | einzeln harmlos; bei neuen Zeilen meiden |
| Benennung. Dreierreihe. Urteil. (Max stellt eine Figur vor) | n. g. | 6 | 24 | 13 | 17 | Form der Vorstellungszeile, bleibt |
| „Da/Hier hat jemand …“ und unbekannter Urheber | 4 | 9 | 11 | 18 | 9 | in Welt 3 passt es zur Welt; sonst bei neuen Zeilen meiden |
| „Sogar/Selbst X …“ als Schlusssatz | n. g. | 2 | 6 | 10 | 12 | nach den Änderungen der Stufe A höchstens eine je Raum |
| Superlativ-Bilanz („das X-ste, was ich je …“) | 5 | 8 | 16 | 13 | 12 | bleibt; mehrere tragende Zeilen |
| „X ist das/der Einzige …“ | 4 | 9 | 8 | n. g. | 7 | bleibt |
| „kein X, das ist Y“, enge Form | 6 | 18 | 10 | 10 | 11 | bleibt |

**Zwillinge über Welten hinweg.** Wer das ganze Spiel spielt, hört diese Sätze zweimal. Keiner ist ein Fehler; bei einer ohnehin fälligen Aufnahme je einen ändern.

| Satz | Stellen |
| --- | --- |
| „Der Mann ist (ein) Profi.“ | `W1_BRUE_MAX_0155`, `W4_SAV_MAX_0325` |
| „… hat jemand sehr, sehr …“ | `W1_STAB_MAX_0065`, `W4_FRIE_MAX_0170` |
| „Das ist das Traurigste, was ich … gesehen habe“ | `W1_THRO_PIX_0710_2`, `W2_GRAB_PIX_0200_2`, verwandt `W3_KERN_PIX_0330` |
| „Das erklärt einiges.“ | `P0_WOHN_MAX_0365`, `W4_FERN_MAX_0210` |
| „Das ist kein Fehler/Bug, das ist …“ | `W4_RAU_FLI_0050_3`, `FI_RIEG_MAX_0090` |
| „Ich setz mich da nicht rein.“ am selben Sessel | `P0_DACH_MAX_1710`, `ZS1_DACH_MAX_0375` |

## D. Vertonte Zeilen mit Empfehlung „ändern“ (Stufe A)

28 Zeilen. Der Vorschlag ersetzt jeweils nur den Satz mit dem Muster; keine Zeile wird gekürzt, um sie zu kürzen. Englische Fassungen stehen in den Notizen der Teilprüfer unter 3a. Alle Vorschläge sind per Skript gegen den Katalog und gegen 140 Zeichen je Blase geprüft. Neuaufnahme jeweils deutsch und englisch, am besten je Raum in einem Lauf.

### Welt 1

| Schlüssel | Original | Grund | Vorschlag | Pointe verloren? |
| --- | --- | --- | --- | --- |
| `W1_TAV_MAX_0165` | Auf der Schwelle liegt Staub, und darin ist kein einziger Fußabdruck. Da war lange keiner unten. | Der Schluss sagt, was der Staub gezeigt hat, und wiederholt den ersten Blick. | … kein einziger Fußabdruck. Nur eine Spinnenspur, und die kehrt auf halbem Weg um. | nein |
| `W1_HOGG_MAX_0135` | Ich hab reingeguckt. Am Boden klebt eine Nudel. Hier wurde schon mal was anderes gekocht als Zaubertrank. | Erklärt die Nudel. | … Am Boden klebt eine Nudel. Die Grundlage gab's wohl schon mal mit Beilage. | nein; greift „Grundlage“ aus dem ersten Blick auf |
| `W1_BERG_MAX_0040` | Loren auf Schienen, und die Schienen enden direkt im Streikposten. Sehr konsequent, muss man sagen. | Austauschbares Urteil mit Füllfloskel, in einer Erstzeile. | … enden direkt im Streikposten. Die Loren stehen Schlange, und keine drängelt. | nein |

### Welt 2

| Schlüssel | Original | Grund | Vorschlag | Pointe verloren? |
| --- | --- | --- | --- | --- |
| `W2_AGOR_MAX_0130` | Ein Tourist mit Sonnenhut, Sandalen und weißen Socken. Manche Dinge ändern sich in zweitausend Jahren einfach nicht. | Lehrsatz als Schluss; erklärt, was Hut, Sandalen und Socken zeigen. | … und weißen Socken. Den hab ich schon mal gesehen, bloß zweitausend Jahre später. | nein |
| `W2_AGOR_MAX_0085` | Er redet immer noch. Die Sonnenhüte haben sich echt gelohnt. | Wiederholt die Pointe des ersten Blicks und bewertet sie nur. | Er redet immer noch. Unter den Sonnenhüten schläft die Hälfte. | nein; am Bild prüfen, ob die Menge dazu passt |
| `W2_WERK_MAX_0145` | Der Krug guckt sauer, und der Inhalt ist es auch. Die zwei passen gut zusammen. | Der zweite Satz stellt nur fest, dass der Witz passt. | … und der Inhalt ist es auch. Wer von beiden angefangen hat, weiß keiner mehr. | nein |
| `W2_THRO_MAX_0060` | Ein Pharao, der nur Bilder liest, und ein Kater, der Eintritt verlangt. Das wird ein langer Nachmittag. | Redensart, die in jeden Raum passt. | … und ein Kater, der Eintritt verlangt. Und ich hab einen Kuli und einen Kaugummi. | nein; nur wenn Max beides an dieser Stelle noch hat (nicht am Spielstand geprüft) |

### Welt 3

| Schlüssel | Original | Grund | Vorschlag | Pointe verloren? |
| --- | --- | --- | --- | --- |
| `W3_KUCH_MAX_0715` | Auf der Fensterbank steht ein Kaktus mit Häkelmütze. Selbst er hat es hier gemütlich. | Erklärt die Mütze, wiederholt „gemütlich“ aus dem ersten Blick; englisch holprig („Even it is comfortable here.“). | … ein Kaktus mit Häkelmütze. Bei der Anprobe hätte ich gern zugesehen. Aus sicherer Entfernung. | nein |
| `W3_KAM2_MAX_0145` | Unter dem Satz ist noch ein kleiner Kuchen gemalt. Durchgestrichen. Zweimal. Einmal reicht bei Kuchen offenbar nicht. | Erklärt den Nachklapp „Zweimal.“, der die Pointe schon war. | … Durchgestrichen. Zweimal. Jetzt hab ich Hunger. | nein; die Portal-Anspielung steht im ersten Blick |
| `W3_TURM_MAX_0305` | „Kopie“ steht auf der Tasse, in Serifenschrift. Man hat ihr also wenigstens ein bisschen Stil gegönnt. | Zweites „wenigstens“ an derselben Tasse, als Folgerung. | „Kopie“ steht auf der Tasse, in Serifenschrift. Abgeschrieben, aber in schön. So geb ich Hausaufgaben ab. | nein |
| `W3_EING_MAX_0515` | Am Boden ist noch der letzte Kreis vom Wischen zu sehen. Perfekt rund. Er hat sogar im Gehen noch gewischt. | Sagt dasselbe wie der erste Blick („bis zum Schluss ernst gemeint“). | … Perfekt rund. Ich geh außen rum. Frisch ist frisch. | nein; nimmt den ersten Satz des Hausmeisters auf |

### Welt 4

| Schlüssel | Original | Grund | Vorschlag | Pointe verloren? |
| --- | --- | --- | --- | --- |
| `W4_FERN_MAX_0210` | „Glücksrad-Shopping, rund um die Uhr“. Gerd schläft also nie. Das erklärt einiges. | Der Schluss passt hinter jeden Gegenstand. | … Gerd schläft also nie. Mit dem Lächeln kriegt er die Augen wahrscheinlich gar nicht zu. | nein |
| `W4_FABR_MAX_0080` | Ein Laufsteg über den Bottichen, ohne Geländer. Das fehlende Geländer ist hier quasi schon der Unfall. | Deutet die eigene Beobachtung, drei Füllwörter. | … ohne Geländer. Oma würde mich da nur mit Schwimmflügeln drauflassen. Und mit Seil. | nein |
| `W4_SAV_MAX_0265` | Ein Tropfen landet auf der Snare. Ba-dum-tss. Selbst das Wetter macht hier Pointen. | Erklärt den Tusch. | … Ba-dum-tss. Danke, Wetter. Ich hatte gar nichts gesagt. | nein |
| `W4_FRIE_MAX_0125` | Aus einem Grab guckt ein Kopfkissen raus. Selbst Zombies wollen offenbar bequem liegen. | Erklärt das Kissen. | … guckt ein Kopfkissen raus. Frisch aufgeschüttelt. Ewige Ruhe, aber bitte mit Nackenstütze. | nein; „Frisch aufgeschüttelt“ am Bild prüfen |
| `W4_TAST_MAX_0220` | Pause im Testbild? Hier steht sowieso schon alles. Das Testbild ist im Grunde eine einzige Pause. | Der dritte Satz sagt den zweiten noch einmal; fünfte Fassung von „Pause ändert nichts“. | … Hier steht sowieso schon alles. Das Testbild hat die Pause erfunden und nie was dafür gekriegt. | nein |
| `W4_GLUE_MAX_0455_2` | Ich weiß jetzt, was hier öfter gewonnen wird. | Die Blase zieht nur den Schluss aus der Blase davor (Kreuzfahrt ist ein Foto, der Toaster ist echt). | Weit kommt man mit dem allerdings nicht. Höchstens bis zum Frühstück. | nein |
| `W4_VERH_MAX_0275` | Sogar die Seitenzahlen sind hier fett gedruckt. „SEITE DREI!“, mit Knall-Effekt. | Drittes „Sogar“ am selben Drehbuch. | „SEITE DREI!“, fett, mit Knall-Effekt. Ich blätter lieber nicht um. Seite vier hat bestimmt eine Zündschnur. | nein |
| `W4_SAV_MAX_0155` | Das Mikro hängt über dem Löwen wie eine Wolke mit Ohren. Er tut so, als würde er es nicht bemerken. Echter Profi. | Beide Zeilen an der Mikrofonangel enden auf „Profi“, dazu eine dritte im Raum. | … wie eine Wolke mit Ohren. // Er tut so, als würde er es nicht bemerken. Aber er schmollt eindeutig in seine Richtung. | nein |
| `W4_WERB_MAX_0405` | Auf dem Podest ist ein runder Abdruck, da stand der Couch-Magnet. Sogar sein Staub wirkt verkaufsfördernd. | Dieselbe Pointe wie der erste Blick („selbst das Nichts sieht nach Angebot aus“). | … da stand der Couch-Magnet. Drumherum liegt Staub, der auch nie wieder aufgestanden ist. | nein; greift den Werbespruch auf |
| `W4_BONU_MAX_0290` | Rückspulen. Das Rad dreht rückwärts, und Gerd verspricht alles rückwärts. Es klingt genauso glaubwürdig wie vorher. | Gleicher Schluss wie die Zeile davor („genauso … wie vorher“). | … und Gerd verspricht alles rückwärts. Wenn das so weitergeht, schulde ich ihm einen Toaster. | teils: der Seitenhieb „genauso glaubwürdig“ entfällt hier und bleibt sinngemäß in `0280` |

### Finale und Abspann

| Schlüssel | Original | Grund | Vorschlag | Pointe verloren? |
| --- | --- | --- | --- | --- |
| `FI_AUFL_MAX_0300` | Deshalb die Reiseposter. Deshalb die Kiste mit den Fernbedienungen. Und deshalb „Vorheizen“. | Rückschau: hakt drei frühere Andeutungen ab; dreimal derselbe Satzanfang. | Deshalb also „Vorheizen“. Und ich dachte, du heizt die Welt vor. | nein; Poster und Kiste waren Erklärungen |
| `FI_AUFL_PIX_0080` | Bäckerei. Ich habe es gesagt, nach Welt 2, laut und deutlich, mit Niesen. | „Welt 2“ ist ein Wort aus dem Entwurf, die einzige Sprechzeile des Spiels damit. | Bäckerei. Ich habe es gesagt, nach Kanal 7, laut und deutlich, mit Niesen. | nein |
| `FI_WOHN_MAX_0070` | Der Kuchen. Schief, braun und warm. Das war also der Endgegner, und Oma hat ihn eben besiegt. | Bilanzsatz, der die Szene erklärt; vierter „Endgegner“. | Der Kuchen. Schief, braun und warm. Oma ist schon beim zweiten Stück, und Opa guckt bei jedem Bissen, als käme gleich die Note. | ja, eine: „Oma besiegt den Endgegner“. Dafür kommt Opas Blick dazu. |
| `FI_AUFL_PIX_0540_2` | Sie hat es gegessen. Freiwillig. Mit Genuss. | Derselbe Dreischritt wie die Schlusszeile `FI_ABSP_PIX_0200` („Freiwillig. Ohne Passwort.“); beide erzählen nur nach. Die Schlusszeile bleibt. | Ihre Mutter hat so etwas also mit Absicht gebacken, und zwar für Menschen. | nein; antwortet auf Omas „Wie von Mutti.“ |
| `FI_ABSP_PIX_0040_2` | Ich hasse sie fast so sehr wie Zeitreisen, und das will etwas heißen. | Floskel am Schluss, die an jedem Vergleich hängen könnte. | Ich hasse sie fast so sehr wie Zeitreisen. Bei Zeitreisen weiß man wenigstens vorher, wie es ausgeht. | nein, eine kommt dazu |
| `FI_RAET_PIX_0320_2` | Das war eine sehr kurze Sendung. Aber eine sehr deutliche. | Sagt nur, wie die Schlagzeile davor zu nehmen ist. | Das mit der Milch nehme ich persönlich. | nein |
| `FI_RIEG_MAX_0110` | (endet auf) … Fehlt nur die Lebensleiste. | Zweimal „Fehlt nur …“ im selben Raum (`0155`), mitten in fünf Spielevergleichen. | … und ein kleines rundes Fenster. Wie eine Waschmaschine, die was vorhat. | „Lebensleiste“ geht verloren |

## E. Was sonst zu tun wäre

### Unvertonte Erzählzeilen (nur Text, keine Aufnahme)

| Teil | Schlüssel | Was | Vorschlag in |
| --- | --- | --- | --- |
| Zwischenspiele | `ZS1_DACH_NAR_0010`, `ZS2_DACH_NAR_0010`, `ZS3_DACH_NAR_0010` | „Werbeblock:“ mit Stichwortliste, die erste Zeile nach jeder Rückkehr | `hz-pz.md` 3a. Kleinste Lösung: Etikett streichen. |
| Welt 1 | `W1_DORF_NAR_0920` | „Ein Fahrradhupen-Geräusch.“ | „Eine Fahrradhupe hupt.“ Englisch ist schon ein Satz. |
| Welt 2 | `W2_BUER_NAR_0420_2`, `W2_BUER_NAR_0500` | „Beamter 1“, „Beamter 2“ | „der Beamte an Schalter eins / zwei“ |
| Welt 3 | `W3_SOFA_NAR_0480_2` (Stufe B) | „Alles ist ein bisschen zu gemütlich.“ sagt die Stimmung an | `hz-w3.md` 3a |
| Welt 4 | `W4_STUD_NAR_0100`, `0130`, `0230`, `W4_WERB_NAR_0320`, `0360`, `W4_KELL_NAR_0220`, `W4_FABR_NAR_0020`, `W4_EMPF_NAR_0010` | „Schnitt.“, „Albtraum:“, „Bild-in-Bild:“, „Falsche Folge:“, „Schleife:“, „Sendersuchlauf:“, „Die Optionen erscheinen erneut.“ | `hz-w4.md` 3a |
| Finale | `FI_ABSP_NAR_0100` bis `0150_2` (12 Blasen), `FI_SUPM_NAR_0050`, `0090_2`, `FI_DACH_NAR_0010_2`, `FI_RAET_NAR_0260`, `FI_WOHN_NAR_0300` | „Foto N:“, „Unterschrift:“, „Schnitt.“, „Schwarzblende.“, „Der Spieler wählt.“, vorweggenommene Pointe | `hz-fi.md` Befunde 2, 4, 5, 6 |

Bei den Abspann-Fotos nicht einfach alle Beschreibungen streichen: Drei tragen einen Witz, den das Bild vielleicht nicht zeigt („Ramses zwischen zwei Kuchenstücken, unentschlossen.“, „Hermes kommt zur Tür herein, zu spät.“, „Er beschwert sich bei Pixel. Pixel beschwert sich zurück.“). Etiketten streichen, diese drei Sätze behalten, den Rest dem Bild überlassen. Die Fotos habe ich dafür nicht noch einmal angesehen.

### Stufe B: nur wenn der Raum ohnehin neu aufgenommen wird

52 Zeilen, Vorschläge deutsch und englisch in den Notizen unter 3a.

| Teil | Schlüssel |
| --- | --- |
| Prolog, Zwischenspiel 1, System (6) | `P0_INV_MAX_0016`, `P0_DACH_MAX_1720`, `P0_DACH_MAX_0910`, `P0_WOHN_MAX_0335`, `ZS1_DACH_MAX_0375`, `SYS_PLA_MAX_0040` |
| Welt 1 (8) | `W1_TAV_MAX_0205`, `W1_STAB_MAX_0565`, `W1_BERG_MAX_0125`, `W1_INV_MAX_0085`, `W1_INV_MAX_0045`, `W1_TURM_PIX_0105_2`, `W1_THRO_PIX_0710_2`, `W1_BRUE_MAX_0015` |
| Welt 2 (14) | `W2_STOL_MAX_0055_2`, `W2_HIER_MAX_0035`, `W2_SPHX_MAX_0045`, `W2_SPHX_MAX_0560`, `W2_WERK_MAX_0095`, `W2_BUER_MAX_0055`, `W2_BUER_MAX_0075`, `W2_GRAB_MAX_0125`, `W2_INV_MAX_0510`, `W2_KUCH_MAX_0030`, `W2_HINT_PIX_0010_2`, `W2_FAHR_MAX_0230`, `W2_STAD_MAX_0075`, `W2_PARA_MAX_0058` |
| Welt 3 (9) | `W3_BAS_MAX_0585`, `W3_EING_MAX_0377`, `W3_TERM_MAX_0350_2`, `W3_KUCH_MAX_0645`, `W3_APO_MAX_0255`, `W3_BAS_MAX_0555`, `W3_BAS_MAX_0900`, `W3_TURM_MAX_0285`, `W3_KUCH_MAX_0755` |
| Welt 4 (8) | `W4_KAPI_MAX_0505`, `W4_SAV_MAX_0240`, `W4_TAST_MAX_0040`, `W4_SAV_MAX_0185`, `W4_FERN_MAX_0200`, `W4_HINT_PIX_0010`, `W4_KELL_MAX_0410`, `W4_FABR_MAX_0200` |
| Finale (7) | `FI_WOHN_PIX_0170`, `FI_RUF_ZEL_0350`, `FI_RIEG_MAX_0210`, `FI_RUF_HAU_0170`, dazu „dein Opa“ auf „dein Großvater“ in `FI_RAET_PIX_0060_2`, `FI_HINT_PIX_0120`, `FI_HINT_PIX_0160` |

Bei drei Zeilen aus dem Prolog und Zwischenspiel 1 würde statt einer Aufnahme ein Tonschnitt reichen, weil nur der letzte oder erste Satz wegfällt (`P0_INV_MAX_0016`, `P0_DACH_MAX_1720`, `ZS1_DACH_MAX_0375`). Den Schnitt hat niemand gehört.

### Nur Englisch

12 Zeilen. Alle englischen Vorschläge sollte vor einer Aufnahme jemand gegenlesen, der Englisch als Muttersprache spricht.

| Teil | Schlüssel | Was |
| --- | --- | --- |
| Welt 2 | `W2_WERK_MAX_0140`, `W2_SPHX_MAX_0570`, `W2_FAHR_FAE_0280`, `W2_BUER_PIX_0360_2` | deutsche Wortstellung („so like“, „namely“, „Everyone off who likes sport“, „No feathers help against that“) |
| Welt 4 | `W4_TEST_MAX_0265`, `W4_SIT_MAX_0760`, `W4_HALL_MAX_0340`, `W4_PIXM_PIX_0270_2` | von der Übersetzung hinzugefügtes „Honestly“, „to be honest“, „frankly“ (R6-TX-14) |
| Finale | `FI_HINT_PIX_0210`, `FI_RAET_OPA_0440`, `FI_RIEG_PIX_0230_2`, `FI_HINT_PIX_0140_2` | „Granny“ statt „Grandma“, „capsule“ statt „detonator“, zwei Germanismen |

Dazu im englischen Erzähltext des Finales (nur Text): Derselbe Schrank heißt viermal „cupboard“ und gesprochen „wardrobe“. In Welt 1 hat „Tarifvertrag“ vier englische Namen (`hz-w1.md` 3c).

## F. Wo ich anders werte als die Teilprüfer

| Zeile | Teilprüfer | Meine Wertung | Grund |
| --- | --- | --- | --- |
| `W4_SIT_MAX_0210` „Opa würde sagen, das ist kein Essen, das ist ein Ereignis.“ | A | Entscheidung, sonst lassen | Die Formel steht zwei Zeilen später noch einmal (`W4_SIT_MAX_0240`, die Schale). Aber es ist Opas Spruch und eine Pointe; jeder Ersatz kostet sie. Wenn eine der beiden weichen soll, dann mit der Fassung „Opa würde zwei Gabeln nehmen und es Forschung nennen.“ |
| `W3_BAS_MAX_0585` „Hier hat sogar der Regen keine Eile.“ | A | B | Der Satz trägt ein eigenes Bild; der Vorschlag kostet den Gedanken. |
| `W3_SIM_MAX_0320` „Nein. Niemand. Weil hier niemand ist.“ | B | C, lassen | Der Schluss ist der Schauer der Szene, keine Erklärung eines Witzes. |
| `P0_WOHN_MAX_0365` „Das erklärt einiges über den Empfang in diesem Haus.“ | B | C, lassen | Der Satz bindet „NEIN“ an das fehlende WLAN, den Auslöser des Prologs. Das Review vom 21.11. führt die Zeile unter den besten. |
| `W1_BERG_GRI_0440` „Der Streik bleibt. Der Streik bleibt immer.“ | B | Entscheidung | Wortgleicher Bau wie Gollos Abschied (`W1_TAV_GOL_0800`). Wenn das Echo gewollt ist, lassen. |
| `W2_GRAB_PIX_0200_2` „Das ist das Traurigste, was ich je gesehen habe.“ | B | Entscheidung | Der Satz steht allein, seit die Folgeblase „Gleich nach einem leeren Napf.“ fehlt. Ich nehme an, sie fiel bei einer der zwei Streichrunden für Pixel-Nachsätze (PR 126 am 13.12. oder PR 143 am 20.12.); nachgesehen habe ich es nicht. Dann ist die Frage, ob die Blase ganz weg soll oder eine neue Fassung bekommt. |
| `W2_SPHX_MAX_0045`, Vorschlag „Der ist von einem schlechten Tag.“ | frei von Mustern | trägt selbst Regel 1 | Der Ersatz ist wieder ein Urteil über das Zitat. Besser: Ich hab einen glattgestrichen. „Was hat …“ Der Rest ist mit der Kralle durchgestrichen, quer durchs ganze Blatt. / I smoothed one out. "What has …" The rest is crossed out with a claw, right across the sheet. |
| `W1_BRUE_MAX_0015`, Vorschlag mit „Abgewiesen“ und „Durchgelassen“ | B | B, Vorschlag nur nach Blick aufs Bild | Der Vorschlag behauptet zwei lesbare Wörter auf den Steinen. Am Bild der Brücke nicht geprüft. |
| `W2_FAHR_MAX_0230`, Vorschlag „Der Käfer zieht aus.“ | B | B, Vorschlag offen | Die Zeile fällt laut Skript an zwei Altersstufen des Grabsteins; ein Käfer ist nirgends gesetzt. |

Übernommen ohne Änderung: alle übrigen Einstufungen und Vorschläge. Bei `W4_VERH_MAX_0275` gab es zwei Ersatzfassungen (aus `hz-w4.md` und `hz-fi.md`); ich nehme die mit der Zündschnur.

## G. Berichtigte Vorschläge aus der ersten Fassung dieses Berichts

Der neue Maßstab hat auch meine eigenen Ersatzzeilen vom 23.12. geprüft. Sechs tragen selbst ein Muster, einer hat einen Sachfehler. Die alten Fassungen stehen weiter unten in diesem Kapitel und in Kapitel 5; es gelten die Fassungen hier.

| Stelle | Fassung vom 23.12. | Was daran nicht stimmt | Gilt jetzt |
| --- | --- | --- | --- |
| R6-TX-01, neue Erzählzeile nach `FI_AUFL_MAX_0295` | Opa sagt nichts. Er nimmt die Brille ab und putzt sie am Kittel. Ziemlich lange. | Sachfehler: Opa trägt eine Strickjacke (`FI_WOHN_NAR_0280_2`), Kittel und Brille stehen in keinem Text. „Opa sagt nichts.“ wäre nach `FI_AUFL_NAR_0190` das zweite Mal in der Szene. | Opa nimmt den Schraubenzieher vom Ohr, dreht ihn in der Hand und steckt ihn wieder zurück. Ziemlich langsam. / Grandpa takes the screwdriver from behind his ear, turns it over in his hand and puts it back. Rather slowly. (Der Schraubenzieher ist gesetzt: `FI_RIEG_MAX_0170`.) |
| `W4_VERH_MAX_0275` | … Hier brüllt einen schon das Inhaltsverzeichnis an. | Erklärsatz; „schon das X“ ist „Sogar X“ mit anderem Wort; eine Seitenzahl ist kein Inhaltsverzeichnis. | siehe Abschnitt D |
| `W4_SIT_MAX_0210` | … Opa würde zwei Gabeln nehmen. Eine für jede Hand. | Braver zweiter Satz; kostet Opas „Ereignis“. | lassen oder Entscheidung, siehe Abschnitt F |
| `W4_FABR_MAX_0050` | … Die Stadt ruft um Hilfe. Nach einem Käse. So schlimm steht es also. | Bilanzsatz am Schluss. Die Zeile war außerdem kein KI-Klang, nur ein Füllwort zu viel. | Nur ein Wort streichen: „Die Stadt ruft nach jemandem, und zwar nach einem Käse.“ |
| `W4_HALL_PIX_0150` | … Ein Brief hätte mehr Stil gehabt. | Angehängter Urteilssatz; der Fund war ein einziges Wort. | Nur das Wort tauschen: „Dein Großvater kennt den Hausherrn persönlich und erzählt es dir über eine Lichterkette.“ |
| `FI_RIEG_MAX_0090` | … Opa nennt so was bestimmt Sicherheitsfunktion. Ich nenn es eingesperrt. | „Er nennt es X, ich nenne es Y“ ist dieselbe Kontrastformel; kostet „und ich hasse es“. | Original lassen. Feste Wendung mit eigener Pointe. |
| `FI_WOHN_MAX_0070` | … Dafür vier Welten. Oma ist schon beim zweiten Stück. | „Dafür vier Welten.“ ist wieder ein Bilanzsatz und sagt zum dritten Mal dasselbe wie `FI_AUFL_MAX_0200_3`. | siehe Abschnitt D |
| `W4_WERB_NAR_0320` (R6-TX-02) | Der Mini-Comic läuft ab. | „Mini-Comic“ bleibt ein Entwurfswort. | Die Bilder setzen sich in Bewegung. |
| `W4_FRIE_PIX_0145_2` | … Das habe ich auf dem Dachboden deines Großvaters gelernt. … | Ohne Muster, kostet aber „meine Vorfahren“, ein Pixel-Motiv (achtmal im Spiel). | Ich frage nicht, wie. Das haben mir meine Vorfahren beigebracht, und der Dachboden deines Großvaters hat es bestätigt. |
| `FI_HINT_PIX_0080` (en, R6-TX-12) | … Ask him. Politely. He is the formal sort. | Ohne Muster, aber brav: erklärt nur „Politely“. | … Ask him. Politely. His manners came factory-fitted. |

Ohne Änderung gültig bleiben die Fassungen vom 23.12. zu `W4_SAV_MAX_0265`, `W4_RAU_NSP_0170`, `W4_VERH_HYA_0440`, `W4_GLUE_GER_0045`, `W4_TEST_FLI_0098`, `FI_AUFL_MAX_0300`, `FI_RAET_NAR_0260`, `FI_SUPM_NAR_0050`, `FI_WOHN_NAR_0300`, `FI_HINT_PIX_0210` und `FI_RIEG_MAX_0110`.

## H. Was vom ersten Urteil bleibt

- **Die Hauptaussage stimmt weiter:** Es sind wenige Baupläne, vor allem in Max' Ansehen-Zeilen, dazu Regiesprache im Erzähltext.
- **Sieben der zehn „schwächsten Zeilen“ von Welt 4 waren kein KI-Klang.** `W4_FABR_MAX_0050`, `W4_FRIE_PIX_0145_2`, `W4_RAU_NSP_0170`, `W4_VERH_HYA_0440`, `W4_GLUE_GER_0045`, `W4_TEST_FLI_0098` und `W4_HALL_PIX_0150` sind Sprachfehler, ein Blasenbruch, Übersetzungsfehler oder eine Frage der Figurenstimme. Die Funde R6-TX-08 bis 11 bleiben als Textfehler richtig und zu beheben, sie gehören nur nicht unter diese Überschrift. Bestätigt sind `W4_VERH_MAX_0275`, `W4_SAV_MAX_0265` und `W4_SIT_MAX_0210`.
- **Im Finale** sind von den zehn Zeilen sechs bestätigt. `FI_AUFL_MAX_0295` ist ein Fund zur Handlung (R6-TX-01), `FI_HINT_PIX_0080` zur Lokalisierung, `FI_HINT_PIX_0210` zu einheitlichen Begriffen. `FI_RIEG_MAX_0090` kann bleiben.
- **R6-TX-06 mit drei Berichtigungen:** Von den 14 gezählten „Sogar/Selbst“ in Welt 4 ist `W4_WERB_MAX_0425` ein Fehltreffer („Selbst bestickt“ heißt eigenhändig); richtig sind 12 bei Max und einer bei der Hyäne. Das Paar am Set ist `W4_WERB_MAX_0400_2` und `0405`. In der Savanne ist die Doppelung „Profi“ an der Mikrofonangel, nicht „Sogar“.
- **Räume in Welt 4:** Fabrik und Werbespot-Set gering (bisher „hoch“), Programmzeitschrift gering bis mittel, Pixel als Spielfigur ohne Befund. Am dichtesten bleiben Tasten-Zeilen und Savanne (mittel).
- **Abschnitte im Finale:** Auflösung gering bis mittel (bisher gering), weil dort am meisten rückblickend erklärt wird. Abspann mittel, weil 15 von 29 Blasen ein starkes Muster tragen. Hilferuf gering (bisher mittel); Zeldinas Aufzählungen verlangt der Inhalt.
- **Zahl der Funde:** Die 189 Funde des Berichts bleiben. Die Zeilen dieses Nachtrags sind über ihre Schlüssel geführt und nicht als neue `R6`-Funde gezählt.

## I. Welcher Humanizer wofür

Der Humanizer der RAG-Pipeline ist für Spieltexte nicht besser als der bisherige Konto-Skill, aber ein guter zweiter Maßstab. Sein Musterkatalog findet in Dialog nichts Verwertbares (15 Treffer in 8.027 Zeilen, 14 Fehlalarme). Brauchbar sind seine Arbeitsregeln: Häufungen zählen statt Einzelwörter, saubere Zeilen in Ruhe lassen, und jede Ersatzzeile gegen dieselben Regeln prüfen. Das hat das Urteil für Welt 4 gemildert und sechs meiner eigenen Ersatzzeilen aussortiert. Der Konto-Skill deckt Dialog besser ab (Einzeiler, Dreierreihen, Streit mit niemandem) und ist das bessere Werkzeug, um Ersatzzeilen zu schreiben. Empfehlung: beim Schreiben der bisherige, zum Gegenprüfen dieser.

## J. Nicht geprüft

- Nichts gespielt und nichts gehört. Welche Zeilen hintereinander fallen, kommt aus der Regie-Spalte der Skripte in `docs/skript/`, nachgeschlagen für die Zeilen mit Vorschlag.
- Die Vorschläge sind nicht gegen die Bilder geprüft. Ein sichtbares Detail behaupten: `W1_TAV_MAX_0165` (Spinnenspur), `W1_TAV_MAX_0205` (Henkel), `W1_BRUE_MAX_0015` (Schrift), `W2_AGOR_MAX_0085` (schlafende Zuhörer), `W2_FAHR_MAX_0230` (Käfer), `W3_SOFA_NAR_0480_2` (Fernbedienung), `W3_TERM_MAX_0350_2` (Klammer), `W4_SAV_MAX_0185` (Flamingo), `W4_FRIE_MAX_0125` (Kissen), `W4_WERB_MAX_0405` (Staub), `P0_WOHN_MAX_0335` (vergilbter Zettel).
- `W2_THRO_MAX_0060`: ob Max Kugelschreiber und Kaugummi im Thronsaal noch hat.
- Englisch als sorgfältiger Leser, nicht als Muttersprachler.
- 945 Menünamen nur gezählt.
- Kosten und Umfang einer Neuaufnahme nach Gesprächen. Gezählt sind Zeilen, nicht Szenen.
- Die Sprechanweisungen in `docs/audio/betonung/`. Jeder geänderte Wortlaut braucht dort einen neuen Eintrag.
- Die Kennzahlen der Pipeline zur Satzlänge sind für Fließtext gebaut und nur im Finale gerechnet (dort unauffällig).
