# Kapitel 6: KI-Klang

Dieses Kapitel hat zwei Teile. **Teil 1** ist der Nachtrag vom 24.12.: alle Zeilen des Spiels, geprüft nach dem Humanizer der RAG-Pipeline 2.0. Er gilt. **Teil 2** ist die erste Prüfung vom 23.12. für Welt 4 und Finale mit dem bisherigen Humanizer; sie bleibt zum Vergleich stehen, ihre Fundtabelle (R6-TX) gilt weiter. Wo sich beide widersprechen, gilt Teil 1; die berichtigten Textvorschläge stehen dort in Abschnitt G.

# Teil 1: Ganzes Spiel nach dem Humanizer der RAG-Pipeline 2.0 (Nachtrag 24.12.)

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

# Teil 2: Erste Prüfung vom 23.12., Welt 4 und Finale

Grundlage wie Kapitel 5. Neue Fassungen sind Vorschläge; lange Zeilen werden nur mit `//` geteilt, nie gekürzt. **U** = nur Text, keine Aufnahme nötig (Erzählzeilen sind nicht vertont). **N** = Neuaufnahme nötig (Sprache in Klammern). Überholt sind hier das Gesamturteil für Welt 4, die Einstufung einzelner Räume und zehn der neuen Fassungen (Teil 1, Abschnitte G und H).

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
