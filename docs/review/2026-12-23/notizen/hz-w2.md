# Humanizer-Prüfung Welt 2 (Regeln der RAG-Pipeline 2.0)

Stand: 23. Dezember 2026. Geprüft: alle 1515 Zeilen mit Schlüssel `W2_` in `game/lokalisierung/texte.csv`, deutsch und englisch, jede Zeile gelesen (28 Bereiche, davon 58 Zeilen Erzähltext `NAR`, 1457 vertont). Maßstab: `HUMANIZER_RULE.md` (deutsch und englisch) und der Musterkatalog aus `agents.py` der RAG-Pipeline 2.0, kein anderer Katalog. Skript: `docs/review/2026-12-23/werkzeuge/hz_w2.py` (Zählungen, Katalog, Prüfung von Schlüssel und Wortlaut aller Befunde gegen die CSV, Prüfung der eigenen Vorschläge; letzter Lauf ohne Prüffehler). Der kopierte Katalog ist mit `--katalog-pruefen` gegen `agents.py` verglichen: alle fünf Teile gleich. Am Spiel wurde nichts geändert.

Übertragung der Regeln: „Absatz“ ist eine Zeile mit ihren Blasen, im weiteren Sinn die Zeilen einer Figur am selben Gegenstand oder in derselben Szene. Regeln 1 bis 4 zählen ab einem Treffer, Regeln 5 bis 10 erst als Häufung. Nicht übertragbar und deshalb nicht bewertet: Belegpflicht und Zitatmarker (Teile von Regel 6, 7 und 11), das Verbot von Modalpartikeln und Ich-Perspektive, „Erfinde nichts“. Figurenstimmen (Max' Umgangston, Pixels „und zwar“ und „dein Großvater“, Ramses' Zurücknehmen, Ausrufe der Nebenfiguren) sind kein Befund. Ein Befund entsteht erst, wenn ein Bauplan über Figuren oder Räume wiederkehrt oder eine Figur aus ihrer Stimme fällt.

Stufen: **A** = ändern empfohlen, **B** = nur wenn die Zeile ohnehin neu aufgenommen wird, **C** = Muster vorhanden, Zeile kann bleiben.

## 1. Kurzfassung

Welt 2 deutsch: **gering**. Welt 2 englisch: **gering**. Das ist dasselbe Urteil wie am 21.11. („gering“, damals mit dem alten Katalog und 1466 Zeilen). Der Musterkatalog der Pipeline findet in 1515 Zeilen deutsch 0 und englisch 0 Treffer, keine Zeile kommt in die Nähe der Schwelle. Alle 28 Funde vom 21.11. (R5-TX-46 bis R5-TX-73) sind umgesetzt. Unverändert steht nur eine dort mitgenannte Zeile, für die es keinen Ersatzvorschlag gab (`W2_SPHX_MAX_0105`). Drei der heutigen Befunde hängen an der Umsetzung (Abschnitt 5).

Was beim Lesen auffällt, ist wie in Welt 4 fast nur Regel 1: Max' Ansehen-Zeilen enden manchmal auf einen Satz, der den Witz davor erklärt oder bewertet („Das wird ein langer Nachmittag.“, „Die zwei passen gut zusammen.“, „Manche Dinge ändern sich in zweitausend Jahren einfach nicht.“). Solche Sätze stehen in 38 Zeilen (35 von Max, das sind 5,9 % seiner 593 Zeilen). 3 davon würde ich ändern, 10 nur bei einer Neuaufnahme, 25 sind einzeln harmlos. Dazu kommen 2 unvertonte Erzählzeilen mit Regiesprache („Beamter 1“, „Beamter 2“; Regel 4) und ein Entwurfswort in einem Hinweis, 10 Zeilen mit „kein X, das ist Y“ (Regel 3, davon 1 für eine Neuaufnahme) und 9 Zeilen, in denen dieselbe Pointe oder derselbe Bau am selben Gegenstand zweimal steht (Regel 10, davon 1 zu ändern und 3 für eine Neuaufnahme). Eigen an Welt 2 ist diese letzte Sorte: Fähre, Küche und Büro beschreiben ihre Gegenstände im Raum und danach in der Tasche noch einmal mit derselben Beobachtung.

Die englische Fassung trägt dieselben Muster an denselben Stellen. Sie hat keine Füllwörter hinzugefügt (beide „honestly“ und alle neun „actually“ haben ein deutsches Gegenstück). Sie zeigt an 13 Stellen deutsche Wortstellung oder Partikeln, davon würde ich 4 bei einer englischen Neuaufnahme glätten. Gedankenstriche, Anführungszeichen und KI-Wörter sind in beiden Sprachen ohne Befund.

| Regel | A | B | C | gesamt |
| --- | --- | --- | --- | --- |
| 1 (Schlusssatz erklärt oder bewertet) | 3 | 10 | 25 | 38 |
| 3 (kein X, das ist Y) | 0 | 1 | 9 | 10 |
| 4 (Regie- und Entwurfssprache, doppelte Vorschau) | 2 | 1 | 8 | 11 |
| 5 (nur Englisch: deutsche Wortstellung und Partikeln) | 0 | 4 | 9 | 13 |
| 10 (dieselbe Pointe oder derselbe Bau doppelt) | 1 | 3 | 5 | 9 |
| **alle** | **6** | **19** | **56** | **81** |

Gezählt ist jede Zeile unter ihrer Hauptregel. Regel 2 (Redensart, austauschbarer Satz) trifft als zweite Regel 4 dieser Zeilen (`W2_THRO_MAX_0060`, `W2_AGOR_MAX_0130`, `W2_SPHX_MAX_0560`, `W2_KUCH_MAX_0030`). Regeln 6 bis 9 und 11: kein Befund.

Zusammen: Stufe A 6 Zeilen (4 vertont, 2 Erzähltext), Stufe B 19 Zeilen (alle vertont; 15 deutsch und englisch, 4 nur englisch), Stufe C 56 Zeilen. A und B sind 25 von 1515 Zeilen, also 1,7 %. Am dichtesten sind der Fährsteg Olympia (3 Urteilsschlüsse in 13 Zeilen), die Agora (die zwei schwächsten vertonten Zeilen), Werkstatt, Startbüro und Inventar. Ganz ohne Befund sind 6 Bereiche (Training, Sandalen-Lauf, Diskus-Diebstahl, Rede-Ringen, Abschied, Zurufe). In 8 weiteren gibt es nur Vermerke der Stufe C (Nil-Delta, Hafen Syrakus, Götter-Duell, Audienz, Krone, Sandale und Feigen, Hebel-Minispiel, Finaltag).

## 2. Befund je Raum

Katalog = `_AI_TELLS` mit `STIFF_STARTERS` (de) und `_AI_TELLS_EN` mit `STIFF_STARTERS_EN` (en), Schwelle `AI_TELL_THRESHOLD = 2` je Zeile mit Blasen. Keine Zeile erreicht die Schwelle, keine hat auch nur einen Treffer. „Stark“ = Zeilen mit einem Muster nach Regel 1 bis 4 im Deutschen; vor dem Schrägstrich Stufe A und B, dahinter Stufe C. Regel 10 und Regel 5 (nur Englisch) ebenso: vor dem Schrägstrich A und B, dahinter C. Cluster = mehrere Signale am selben Gegenstand oder in derselben Szene (Liste in Abschnitt 3b).

| Raum | Zeilen gelesen | Katalog de / en | Stark A+B / C | Regel 10 A+B / C | Regel 5 en B / C | Cluster | Urteil |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nil-Delta (`NIL`) | 117 | 0 / 0 | 0 / 3 | 0 / 0 | 0 / 2 | 0 | Nichts zu ändern. „und zwar“ fünfmal (Pixel 3, Max 1, Fährmann 1), zwei Schlusssätze und Pixels Hut-Urteil vermerkt. |
| Zeitfähre (`FAHR`) | 39 | 0 / 0 | 0 / 2 | 1 / 0 | 1 / 0 | 1 | Gering: das Zurückspulen wird dreimal erklärt, das dritte Mal kann weg. Englisch eine Zeile mit deutscher Wortstellung. |
| Fährsteg Olympia (`STOL`) | 13 | 0 / 0 | 1 / 2 | 0 / 0 | 0 / 0 | 1 | Gering bis mittel: in 13 Zeilen enden drei Ansehen-Zeilen hintereinander auf ein Urteil. |
| Hafen Syrakus (`HAFS`) | 17 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 | 0 | Kein Befund; ein Schluss mit „sogar“ vermerkt. |
| Thronsaal (`THRO`) | 51 | 0 / 0 | 1 / 4 | 0 / 1 | 0 / 0 | 2 | Gering: ein Redensart-Schluss in der Ankunft; am Teller sagen Max und Pixel nacheinander „Napf“. |
| Hieroglyphen-Botschaft (`HIER`) | 43 | 0 / 0 | 1 / 1 | 0 / 0 | 0 / 0 | 1 | Gering: an der Bildtafel zweimal derselbe Vergleich, das zweite Mal mit Erklärung. |
| Götter-Duell (`DUEL`) | 51 | 0 / 0 | 0 / 2 | 0 / 0 | 0 / 0 | 0 | Nichts zu ändern; zwei „kein X, sondern Y“ vermerkt, beide tragen. |
| Audienz (`AUDI`) | 40 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 0 | Kein Befund. Englisch ein „actually“ aus „eigentlich“. |
| Palastküche (`KUCH`) | 78 | 0 / 0 | 1 / 0 | 0 / 0 | 0 / 0 | 0 | Kein bis gering: nur die Doppelformel an den Öfen. |
| Sphinx (`SPHX`) | 88 | 0 / 0 | 2 / 2 | 0 / 0 | 1 / 0 | 2 | Gering: am Pult dreimal „und dann nichts“, ein Redensart-Schluss, englisch ein „namely“. Die Antworten der Sphinx sind Rätselmechanik. |
| Werkstatt (`WERK`) | 87 | 0 / 0 | 2 / 2 | 0 / 0 | 1 / 2 | 2 | Gering: am Essigkrug und an der Waage je ein Urteilssatz im zweiten Ansehen, viermal „X, also Y“, englisch dreimal „, so“. |
| Krone (`KRON`) | 35 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 | 1 | Nichts zu ändern; die sieben Fehlversuche sind gleich gebaut. |
| Training (`TRAI`) | 20 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | Kein Befund. |
| Startbüro (`BUER`) | 96 | 0 / 0 | 4 / 2 | 0 / 0 | 1 / 0 | 1 | Gering: zwei Erzählzeilen mit „Beamter 1“ und „Beamter 2“, am Formularberg und an den Wachstafeln drei Bilanzschlüsse. |
| Agora (`AGOR`) | 98 | 0 / 0 | 1 / 2 | 1 / 0 | 0 / 1 | 1 | Gering bis mittel: der Lehrsatz am Touristen und die doppelte Sonnenhut-Pointe sind die zwei schwächsten vertonten Zeilen der Welt. |
| Sandale und Feigen (`SAND`) | 59 | 0 / 0 | 0 / 3 | 0 / 0 | 0 / 0 | 0 | Nichts zu ändern. |
| Stadion (`STAD`) | 57 | 0 / 0 | 0 / 4 | 1 / 0 | 0 / 1 | 1 | Gering: am Glockenturm zweimal „kerzengerade. Noch.“, vier Schlusssätze vermerkt. |
| Sandalen-Lauf (`TAG1`) | 23 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | Kein Befund. |
| Hebel-Minispiel (`HEBL`) | 41 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 1 | 0 | Kein Befund; gleiche Satzanfänge bei Archimedes kommen aus der Mechanik (ein Satz je Gegenstand). |
| Diskus-Diebstahl (`DISK`) | 47 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | Kein Befund. |
| Grabhügel (`GRAB`) | 43 | 0 / 0 | 2 / 1 | 0 / 0 | 0 / 0 | 0 | Gering: ein wertender Schluss am Grabstein, Pixels Superlativ ohne die frühere Folgeblase. |
| Finaltag (`FINA`) | 28 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 | 0 | Kein Befund; der Erzähltext (13 Zeilen) kommt ohne Regiewörter aus. |
| Rede-Ringen (`RING`) | 39 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | Kein Befund. |
| Siegesparade (`PARA`) | 57 | 0 / 0 | 0 / 0 | 1 / 0 | 0 / 0 | 1 | Gering: Max sagt Pixels Hermes-Witz ein drittes Mal. |
| Inventar (`INV`) | 92 | 0 / 0 | 1 / 5 | 0 / 4 | 0 / 0 | 3 | Gering: Dinge aus Fähre, Küche und Büro bekommen in der Tasche dieselbe Beobachtung noch einmal; drei Urteilsschlüsse an den Schreiben. |
| Abschied (`ABS`) | 28 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | Kein Befund. Acht Figuren beginnen gleich, das ist die Aufgabe dieser Zeilen. |
| Zurufe (`ZURU`) | 20 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | Kein Befund (Fassung aus AP-22). |
| Hinweise (`HINT`) | 108 | 0 / 0 | 1 / 3 | 0 / 0 | 0 / 1 | 0 | Kein bis gering: „jeder Raum“ in der Auffangzeile, zweimal „Tag 1“ mit Ziffer. |
| **Welt 2 gesamt** | **1515** | **0 / 0** | **17 / 42** | **4 / 5** | **4 / 9** | **17** | **gering** (de und en) |

Katalogtreffer mit Wortlaut: keine.

Zählhilfen aus den Regeltexten (nicht Teil des Katalogs): KI-Wörter nach Regel 5 deutsch 0, englisch 0. Floskeln nach Regel 2 deutsch 0, englisch 1, und der eine ist wörtlich gemeint (`W2_NIL_PIX_0700_2` „That only holds up out of stubbornness“, die Pyramide hält wirklich). Gedankenstriche nach Regel 8: 0 je Sprache. Anführungszeichen nach Regel 9: deutsch 63 Paare „…“, englisch 63 Paare gerader Anführungszeichen, keine Mischung, kein ungerades Paar. Englische Zeilen über 140 Zeichen: 0.

Wörter, gezählt: „und zwar“ 21 (Pixel 10, Max 9, Fährmann 1, Schreiber 1), „trotzdem“ 37 (Pixel 17, Max 11, Sphinx 4, Archimedes 3, Beamter 1 und Tiro je 1; am 21.11. 38), „sogar“ 20 (Max 10), „offenbar“, „eindeutig“, „quasi“, „im Grunde“, „sozusagen“ zusammen 11 Zeilen.

## 3. Befunde

### 3a. Einzelbefunde mit Vorschlag (Stufe A und B)

Alle Vorschläge sind per Skript gegen den Katalog, gegen Gedankenstriche, fremde Anführungszeichen, „kein X, das ist Y“ und „Sogar“ am Satzanfang geprüft und bleiben je Blase unter 140 Zeichen. Kein Vorschlag setzt einen neuen Erklär- oder Bilanzsatz. Wo ein Vorschlag kürzer ist als das Original, ersetzt er einen Schlusssatz durch einen kürzeren; gekürzt wird nichts, was Auskunft trägt. Alle Zeilen dieser Tabelle sind vertont.

| Schlüssel | Stufe | Original | Regel | Was genau | Vorschlag de | Vorschlag en | Neuaufnahme | Pointe verloren? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `W2_THRO_MAX_0060` | A | Ein Pharao, der nur Bilder liest, und ein Kater, der Eintritt verlangt. Das wird ein langer Nachmittag. | 1, 2 | Der Schlusssatz bewertet die Lage mit einer Redensart, die in jeden Raum passt. Die zwei Bilder davor (der Pharao liest nur Bilder, der Kater kassiert) tragen allein. | Ein Pharao, der nur Bilder liest, und ein Kater, der Eintritt verlangt. Und ich hab einen Kuli und einen Kaugummi. | A pharaoh who only reads pictures and a cat who charges admission. And I've got a biro and a piece of gum. | de, en | nein. Der neue Schluss setzt voraus, dass Max hier Kugelschreiber und Kaugummi schon hat (beide kommen am Nil vor, `W2_NIL_MAX_0470`, `W2_NIL_MAX_0510`); am Spielstand nicht geprüft. |
| `W2_WERK_MAX_0145` | A | Der Krug guckt sauer, und der Inhalt ist es auch. Die zwei passen gut zusammen. | 1 | Der erste Satz ist der Witz (Gesicht sauer, Inhalt sauer). Der zweite stellt nur noch fest, dass das passt. Es ist das zweite Ansehen direkt nach `W2_WERK_MAX_0140`, das schon „also nach uraltem Essig“ erklärt. | Der Krug guckt sauer, und der Inhalt ist es auch. Wer von beiden angefangen hat, weiß keiner mehr. | The jug looks sour, and so is what's in it. Nobody remembers which of them started it. | de, en | nein |
| `W2_AGOR_MAX_0130` | A | Ein Tourist mit Sonnenhut, Sandalen und weißen Socken. Manche Dinge ändern sich in zweitausend Jahren einfach nicht. | 1, 2 | Lehrsatz als Schluss. Er erklärt den Anachronismus, den Sonnenhut, Sandalen und Socken schon zeigen. Das zweite Ansehen (`W2_AGOR_MAX_0135`, Opa fühlt sich bestätigt) macht denselben Punkt ohne Lehrsatz. | Ein Tourist mit Sonnenhut, Sandalen und weißen Socken. Den hab ich schon mal gesehen, bloß zweitausend Jahre später. | A tourist with a sun hat, sandals and white socks. I've seen him before, just two thousand years later. | de, en | nein, „zweitausend Jahre“ bleibt |
| `W2_AGOR_MAX_0085` | A | Er redet immer noch. Die Sonnenhüte haben sich echt gelohnt. | 10 | Das zweite Ansehen am Rednerpult wiederholt die Pointe des ersten (`W2_AGOR_MAX_0080`: „Die Leute davor haben Sonnenhüte, die wussten also, was kommt.“) und bewertet sie nur noch. | Er redet immer noch. Unter den Sonnenhüten schläft die Hälfte. | He's still talking. Half of them are asleep under their sun hats. | de, en | nein, die Sonnenhüte bleiben. Ob das zur Menge im Bild passt, habe ich nicht am Raum geprüft. |
| `W2_STOL_MAX_0055_2` | B | Schneller als du.“ Typisch Götter. | 1 | Dritte Ansehen-Zeile hintereinander am Fährsteg, die auf ein Urteil endet (nach `W2_STOL_MAX_0045` und `W2_STOL_MAX_0050`). „Typisch X.“ passt hinter jede Kritzelei. | Schneller als du.“ Darunter, in anderer Schrift: „Seit wann?“ | Faster than you." Underneath, in different handwriting: "Since when?" | de, en | nein. Der neue Schluss zielt darauf, dass Hermes immer zu spät kommt. Das erfährt der Spieler erst im Startbüro; die Zeile trägt auch ohne dieses Wissen. |
| `W2_HIER_MAX_0035` | B | Ich such die Kachel mit dem Daumen hoch. Gibt's nicht. Die Antike hatte offenbar keine Likes. | 1 | Erklärt den Daumen-hoch-Witz, den der Satz davor schon gemacht hat. Direkt davor steht `W2_HIER_MAX_0030` mit „im Grunde ein Emoji-Menü aus Stein“, also zweimal derselbe Vergleich, einmal mit „im Grunde“, einmal mit „offenbar“. | Ich such die Kachel mit dem Daumen hoch. Gibt's nicht. Nur eine Hand, und die will Gold. | I'm looking for the thumbs-up tile. There isn't one. Just a hand, and that one wants gold. | de, en | nein. Die Kachel „Hand“ gibt es (`W2_THRO_MAX_0280`: „Hand für Gold“). |
| `W2_SPHX_MAX_0045` | B | Ich hab einen glattgestrichen. „Was hat …“ Da hat sie aufgegeben, bevor das Rätsel überhaupt angefangen hat. | 1 | Der abgebrochene Satz auf dem Papyrus ist die Pointe. Der Schlusssatz erzählt sie nach. | Ich hab einen glattgestrichen. „Was hat …“ Der ist von einem schlechten Tag. | I smoothed one out. "What has …" That one's from a bad day. | de, en | nein |
| `W2_SPHX_MAX_0560` | B | Ich kann der Sphinx die Lösung nicht einfach unter die Nase halten. Sie muss raten, sonst zählt es nicht. Regeln sind Regeln. | 1, 2 | „Regeln sind Regeln.“ ist eine Redensart ohne Bezug zur Szene und wiederholt den Satz davor. | Ich kann der Sphinx die Lösung nicht einfach unter die Nase halten. Sie muss raten, sonst zählt es nicht. Und zum Vorsagen ist sie zu groß. | I can't just hold the answer under the Sphinx's nose. She has to guess, otherwise it doesn't count. And she's too tall to whisper to. | de, en | nein, „unter die Nase halten“ bleibt |
| `W2_WERK_MAX_0095` | B | Beide Schalen leer, beide gleich hoch. Die Waage ist zufrieden, und das ist ziemlich selten. | 1 | Angehängtes Urteil „…, und das ist ziemlich selten“. Denselben Anhang hat Max siebenmal (Abschnitt 3b). Nebenbei: `W2_WERK_MAX_0090` sagt „In der einen liegt Staub“, diese Zeile sagt „Beide Schalen leer“. | Beide Schalen leer, beide gleich hoch. Die Waage ist zufrieden. Ich atme lieber nicht drauf. | Both pans empty, both at the same height. The scales are content. I'd better not breathe on them. | de, en | nein |
| `W2_BUER_MAX_0055` | B | Ganz unten liegt ein Antrag auf einen Antrag, und daneben einer für ein Formular, das es gar nicht gibt. Erledigt ist hier nichts. | 1 | Bilanzsatz nach zwei guten Einzelheiten. Am selben Berg enden auch `W2_BUER_MAX_0050` und `W2_BUER_MAX_0060` auf eine Bilanz. | Ganz unten liegt ein Antrag auf einen Antrag, und daneben einer für ein Formular, das es gar nicht gibt. Der zweite ist schon gestempelt. | Right at the bottom there's an application for an application, and one for a form that doesn't exist. The second one's already stamped. | de, en | nein |
| `W2_BUER_MAX_0075` | B | Auf einer steht „Rückgängig“, und sonst ist sie leer. Da hat es wohl jemand benutzt. | 1 | Erklärt, warum die Tafel leer ist. Nach „Die Rückgängig-Taste der Antike“ (`W2_BUER_MAX_0070`) hat der Spieler das schon verstanden. | Auf einer steht „Rückgängig“, und sonst ist sie leer. Die mit „Speichern“ such ich noch. | One of them says "Undo", and otherwise it's empty. I'm still looking for the one that says "Save". | de, en | nein |
| `W2_GRAB_MAX_0125` | B | Auf einem steht nur „War nett“. Kürzer kann man ein Leben echt nicht zusammenfassen. | 1 | Bewertet die Inschrift, statt sie stehen zu lassen. „War nett“ ist allein komisch. | Auf einem steht nur „War nett“. Auf dem daneben „Ging so“. | One just says "Was nice". The one next to it, "So-so". | de, en | nein |
| `W2_GRAB_PIX_0200_2` | B | Das ist das Traurigste, was ich je gesehen habe. | 1 | Bloße Superlativ-Bilanz. Am 21.11. folgte noch die Blase „Gleich nach einem leeren Napf.“, die den Satz gebrochen hat; die gibt es heute nicht mehr. Fast derselbe Satz steht in `W1_THRO_PIX_0710_2` („Das ist das Traurigste, was ich heute gesehen habe, und ich habe Toadi gesehen.“). | Ich könnte es ihm verraten. Ich will aber sehen, wie lange er braucht. | I could tell him. But I want to see how long it takes him. | de, en | ja, die Bilanz fällt weg. Wer sie behalten will, setzt die alte Blase wieder ein; dann steht „Superlativ, gleich nach Futter“ dreimal (`W2_KUCH_PIX_0390_2`, `W2_RING_PIX_0200_2`). |
| `W2_INV_MAX_0510` | B | Das Rundschreiben in Tintenfisch-Tinte. Es riecht nach Meer und Amtsstube, und das ist eine gefährliche Mischung. | 1 | Angehängtes Urteil „…, und das ist eine gefährliche Mischung“. Es ist die dritte Urteilszeile zu den Schreiben in der Tasche (`W2_INV_MAX_0505`, `W2_INV_MAX_0530`). | Das Rundschreiben in Tintenfisch-Tinte. Es riecht nach Meer und Amtsstube. Wie ein Fischstäbchen mit Aktenzeichen. | The circular in squid ink. It smells of sea and office. Like a fish finger with a reference number. | de, en | nein |
| `W2_KUCH_MAX_0030` | B | Zwei runde Lehmöfen, innen Feuer, außen heiß. Hier gibt's keinen Timer, hier gibt's nur Erfahrung und Geduld. | 3, 2 | „Hier gibt's keinen X, hier gibt's nur Y“, ohne dass jemand einen Timer erwartet hat, dazu das abstrakte Paar „Erfahrung und Geduld“. Im Englischen ist die Doppelung schon aufgelöst. | Zwei runde Lehmöfen, innen Feuer, außen heiß. Wann das Brot fertig ist, weiß nur die Köchin. Hier piept nichts. | Two round clay ovens, fire inside, hot outside. Only the cook knows when the bread's done. Nothing beeps here. | de, en | nein, der Timer bleibt als „Hier piept nichts.“ |
| `W2_HINT_PIX_0010_2` | B | In diesem Land hat jeder Raum jemanden mit einer Aufgabe. Meistens eine, die er selbst nicht machen will. | 4 | „Raum“ ist das Wort aus dem Entwurf. Pixel meint Nil, Agora, Stadion; draußen ist das kein Raum. | In diesem Land hat jeder Ort jemanden mit einer Aufgabe. Meistens eine, die er selbst nicht machen will. | In this country every place has someone with a job. Usually one they do not want to do themselves. | de, en | nein |
| `W2_FAHR_MAX_0230` | B | Der Grabstein wird wieder glatter, die Risse gehen zu, das Moos verschwindet. Zurückspulen geht auch bei Stein. | 10, 1 | Derselbe Schluss wie `W2_FAHR_MAX_0120` („Zurückspulen funktioniert also auch bei Getränken, gut zu wissen.“), dazu `W2_FAHR_MAX_0060` („Wir spulen gerade zurück“). Beim dritten Mal kennt der Spieler die Regel. | Der Grabstein wird wieder glatter, die Risse gehen zu, das Moos verschwindet. Der Käfer zieht aus. | The gravestone is getting smoother again, the cracks close, the moss disappears. The beetle moves out. | de, en | nein. Die Zeile läuft laut Skript auch beim Schritt von grau zu frisch; dort passt schon heute „das Moos verschwindet“ nicht, und der Käfer auch nicht. Am Bild nicht geprüft. |
| `W2_STAD_MAX_0075` | B | Der Turm steht kerzengerade. Noch. Berühmt wird er später, aus den falschen Gründen. | 10 | Wiederholt das erste Ansehen fast wörtlich (`W2_STAD_MAX_0070`: „… kerzengerade. Noch.“). Die Fassung kommt aus R5-TX-72 und AP-22; die Anspielung auf Pisa ist entschieden und bleibt. | Der Turm steht immer noch gerade. Berühmt wird er später, aus den falschen Gründen. | The tower's still standing straight. It'll be famous later, for all the wrong reasons. | de, en | nein, „berühmt aus den falschen Gründen“ bleibt; „Noch.“ steht weiter in `W2_STAD_MAX_0070` |
| `W2_PARA_MAX_0058` | B | Hermes. Flügel an den Schuhen und trotzdem immer zu spät. | 10 | Max sagt fast wörtlich Pixels Zeile aus dem Startbüro (`W2_BUER_PIX_0360`: „Der Mann hat geflügelte Schuhe und ist trotzdem immer zu spät.“). R5-TX-71 hat den Witz in `W2_INV_PIX_0140` schon einmal entdoppelt. Gleich danach sagt Hermes es selbst (`W2_PARA_HER_0060`: „Zu spät, aber das kann ich!“). | Hermes. Er hat es eilig und weiß noch nicht, wohin. | Hermes. He's in a hurry and doesn't know where to yet. | de, en | ja, der Flügel-Witz fällt an dieser Stelle weg; er steht weiter im Startbüro und im Inventar |

Erzähltext mit Regiesprache (Regel 4, Stufe A, unvertont):

| Schlüssel | Stufe | Original de | Original en | Was genau | Vorschlag de | Vorschlag en | Neuaufnahme |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `W2_BUER_NAR_0420_2` | A | Rollen fliegen, Staub steigt, Beamter 1 wacht kurz auf und schläft wieder ein. | Scrolls fly, dust rises, the first official wakes up briefly and falls asleep again. | „Beamter 1“ mit Ziffer ist die Rollenbezeichnung aus dem Skript. Im Spiel heißen die beiden nach ihrem Schalter (`W2_HINT_PIX_0311`: „Schalter eins will, was Schalter zwei hat“). | Rollen fliegen, Staub steigt, der Beamte an Schalter eins wacht kurz auf und schläft wieder ein. | keine Änderung nötig („the first/second official“ ist kein Entwurfswort) | keine (Erzähltext, unvertont) |
| `W2_BUER_NAR_0500` | A | Beamter 2 stempelt. Tische, Rollen, die Bank, den Mann mit dem Bart. | The second official stamps. Tables, scrolls, the bench, the man with the beard. | Wie oben. Im Erzähltext von Welt 2 sind das die einzigen zwei Zeilen mit Rollenname und Ziffer. | Der Beamte an Schalter zwei stempelt. Tische, Rollen, die Bank, den Mann mit dem Bart. | keine Änderung nötig („the first/second official“ ist kein Entwurfswort) | keine (Erzähltext, unvertont) |

Nur Englisch (Regel 5 umgekehrt, Stufe B). Ich bin kein Muttersprachler; die vier Zeilen sollte vor einer Aufnahme jemand gegenlesen, der es ist.

| Schlüssel | Stufe | Original en | Deutsch dazu | Was genau | Vorschlag en | Neuaufnahme |
| --- | --- | --- | --- | --- | --- | --- |
| `W2_WERK_MAX_0140` | B | A big clay jug with a sour face on it. Smells like a chip shop, so like ancient vinegar. | Ein großer Tonkrug mit saurem Gesicht drauf. Riecht nach Pommesbude, also nach uraltem Essig. | „so like“ steht Wort für Wort für „also nach“. In der Werkstatt übersetzt „, so“ dreimal ein deutsches „, also“ (`W2_WERK_MAX_0110`, `0140`, `0230`). | A big clay jug with a sour face on it. Smells like a chip shop, which means ancient vinegar. | en |
| `W2_SPHX_MAX_0570` | B | Give the ball a push? Nope. I know how that ends, namely with running. | Die Kugel anschubsen? Nee. Ich weiß, wie das endet, nämlich mit Rennen. | „namely“ für „nämlich“. Im gesprochenen Englisch eines Jugendlichen klingt das nach Amtsbrief. | Give the ball a push? Nope. I know how that ends. With running. | en |
| `W2_FAHR_FAE_0280` | B | Olympia. Everyone off who likes sport. I'm staying put. | Olympia. Aussteigen, wer Sport mag. Ich bleib sitzen. | Deutsche Wortstellung („Aussteigen, wer Sport mag“). | Olympia. Off you get if you like sport. I'm staying put. | en |
| `W2_BUER_PIX_0360_2` | B | That is character. No feathers help against that. | Das ist Charakter. Dagegen helfen keine Federn. | „No feathers help against that“ folgt dem deutschen Satzbau („Dagegen helfen keine Federn“). | That is character. Feathers are no help against that. | en |

Ohne Befund, aber beim Lesen eigens geprüft:

- `W2_SPHX_MAX_0100` und `W2_SPHX_MAX_0105` (Nase, zwei Vorausdeutungen): im Prüfpaket vom 11.12. als Nr. 632 gewertet (Geschmack, nicht umsetzen: „Keine Änderung; Vorbereitung des Gags.“). Hier nur Stufe C.
- `W2_THRO_MAX_0320` („Das ist quasi ein Napf für Götter.“): Prüfpaket Nr. 735, nicht ändern. Stufe C.
- `W2_STAD_MAX_0300` („… wäre das kein Finale, sondern bloß dummes Rumstehen in Sandalen.“): die Form stammt aus dem Prüfpaket Nr. 256 und trägt den Stand des Rätsels. Stufe C.
- `W2_HINT_PIX_0232` („Klick ihn dafür in der Tasche zweimal an.“): Prüfpaket Nr. 639, Stufe 3 darf die Bedienung nennen. Stufe C.
- `W2_SAND_MAX_0300` („So steht's auf der Tafel, und jetzt steht's auch in meinem Notizbuch.“): Prüfpaket Nr. 637, trägt die Notizbuch-Auskunft. Kein Befund.
- `W2_PARA_PIX_0290`, `W2_PARA_PIX_0295` (zweimal „Vierhundertfünf“ und Backen): Prüfpaket Nr. 634, keine Änderung. Kein Befund.
- `W2_DISK_MAX_0335` und `W2_FINA_NAR_0165_2` („Klassenfahrt 7b“ zweimal): Entscheidung vom 5.12., die zweite Zeile ist die eigene Wurfzeile. Kein Befund.
- `W2_FAHR_MAX_0270` („Kein Sanduhr-Symbol.“) und `W2_INV_MAX_0390` („mit Sanduhr-Symbol“): Spielregel („Nur Dinge mit Sanduhr-Symbol altern“), entschieden. Stufe C.
- `W2_BUER_MAX_0620` („Sie zappeln im Inventar“) und `W2_SAND_MAX_0295` („Ein ganzer Baum in meinem Inventar.“): Max weiß an mehreren Stellen, dass er in einem Spiel steckt (`W2_STOL_MAX_0010` „… dass ich fast nach dem Mauszeiger suche“). Stufe C. Sonst sagt er „in der Tasche“ (`W2_INV_MAX_0480`).
- `W2_HEBL_PIX_0200` („Ich bin kein Gewicht, ich bin ein Gott.“): Widerrede auf Archimedes (`W2_HEBL_ARC_0190` „Endlich ein Gewicht mit Charakter.“), keine leere Gegenüberstellung.
- Antworten der Sphinx (`W2_SPHX_SPH_0260` bis `W2_SPHX_SPH_0430`, „Ein X klickt nicht, es …“), Archimedes am Hebel (`W2_HEBL_ARC_0020` bis `W2_HEBL_ARC_0190`), Pixel auf Personen (`W2_INV_PIX_0070` bis `W2_INV_PIX_0210`): gleiche Satzanfänge aus der Spielmechanik, je Gegenstand ein Satz. Kein Befund.
- Zeilen mit Doppelpunkt nach einem kurzen Vorsatz: 45, davon keine eine Enthüllung im Sinn des Katalogs. Es sind Aufzählungen, Zitate, Pixels Amtston („Ich stelle hiermit fest:“) und Schlussfolgerungen („Also: weg.“).
- Englisch „Honestly“ zweimal (`W2_NIL_MAX_1005`, `W2_GRAB_MAX_0215`): beide stehen für ein deutsches „ehrlich“, nicht hinzugefügt.

Zwei Nebenbefunde außerhalb der Humanizer-Regeln: `W2_BUER_PIX_0640` hat ein Komma vor „und“ bei gemeinsamem Subjekt („Ich öle mich nie, und bin trotzdem geschmeidig.“), derselbe Fall wie R5-TX-70. Und `W2_WERK_MAX_0090` („In der einen liegt Staub.“) passt nicht zu `W2_WERK_MAX_0095` („Beide Schalen leer“).

### 3b. Baupläne über Räume

Alle Schlüssel jedes Bauplans stehen mit Wortlaut im Anhang (Abschnitt 7), aus der CSV erzeugt; die Tabelle hier nennt Zahl, Verteilung und Bewertung. Von den 593 Max-Zeilen stehen 152 (25,6 %) in mindestens einem Bauplan oder Befund. Das heißt nicht, dass ein Viertel nach KI klingt: Die großen Baupläne (Dreierreihe, Fehlversuch, Ein-Wort-Schluss) sind die Hausform der Zeilensorte. Einen Befund gibt es nur dort, wo in 3a einer steht.

| Bauplan | Regel | Zahl | Verteilung (Figur; Raum) | Was bleiben kann |
| --- | --- | --- | --- | --- |
| …, und das ist [Urteil] (angehängtes Urteil, Max) | 1 | 7 | Max 7; `WERK` 2, `KRON` 1, `AGOR` 1, `INV` 3 | `W2_KRON_MAX_0010` trägt den Rätselhinweis (alles glänzt, Hinsehen hilft nicht) und bleibt. `W2_WERK_MAX_0095` und `W2_INV_MAX_0510` stehen in 3a. Die drei im Inventar hängen an Dingen, die man kurz nacheinander ansieht; dort fällt der Anhang am ehesten auf. |
| …, und das ist/zählt/meine ich … (andere Figuren, nicht gezählt) | 1 | 5 | Sphinx 2, Pixel 1, Fährmann 1, Brian 1; `NIL` 2, `SPHX` 2, `SAND` 1 | Figurenstimme, kein Befund. Zeigt nur, dass der Anhang nicht Max allein gehört. |
| Sogar/Selbst X … als eigener Satz | 1 | 1 | Max 1; `GRAB` 1 | Einmal, bleibt. In Welt 4 ein eigener Bauplan, hier praktisch nicht vorhanden. |
| … sogar X im Satz als Schlusspointe (Max) | 1 | 5 | Max 5; `HAFS` 1, `KUCH` 1, `WERK` 1, `AGOR` 1, `INV` 1 | Alle fünf bringen mit „sogar“ eine neue Beobachtung. Bleiben. |
| kein X, das ist Y / nicht X, sondern Y (enge Form) | 3 | 10 | Max 7, Pixel 3; `NIL` 1, `THRO` 1, `DUEL` 2, `KUCH` 1, `WERK` 1, `SAND` 1, `STAD` 1, `HEBL` 1, `GRAB` 1 | Neun bleiben: drei sind Pixels Urteile (`W2_NIL_PIX_0240_2`, `W2_THRO_PIX_0140_3`, `W2_DUEL_PIX_0320_3`), zwei tragen einen Rätselhinweis (`W2_STAD_MAX_0300`, im Prüfpaket Nr. 256 so gefasst; `W2_SAND_MAX_0390`), vier sind Wortspiel oder Bild (Grabschotter, Umfallen mit Anlauf, Schichten, Zauberstein). Nur `W2_KUCH_MAX_0030` steht in 3a. |
| kein X, das ist Y als Widerrede oder Stimme einer Nebenfigur (nicht gezählt) | 3 | 11 | Pixel 3, Sphinx 2, Schreiber 1, Köchin 1, Beamter 2 1, Cicero 1, Brian 1, Leonidas 1; `STOL` 1, `HIER` 1, `DUEL` 1, `KUCH` 1, `SPHX` 2, `BUER` 1, `HEBL` 1, `RING` 1, `ABS` 2 | Kein Befund. In jeder dieser Zeilen hat jemand X vorher gesagt oder getan, oder es ist die feste Art der Figur (die Sphinx berichtigt, Leonidas brüllt). |
| Benennung. Dreierreihe. Urteil. (Max) | 10 | 24 | Max 24; `FAHR` 1, `STOL` 1, `THRO` 3, `DUEL` 1, `KUCH` 3, `WERK` 3, `BUER` 2, `AGOR` 3, `STAD` 2, `GRAB` 1, `FINA` 1, `PARA` 1, `INV` 2 | Hausform der Ansehen-Zeile, 24 von 593 Max-Zeilen (4,0 %). Bleibt. Auffällig nur, wo zwei aufeinander folgen (`W2_KUCH_MAX_0330`, `W2_KUCH_MAX_0340`) oder der Schluss ein Lehrsatz ist (`W2_AGOR_MAX_0130`, Stufe A). |
| Dreierreihe. Wertung. (Pixel) | 10 | 12 | Pixel 12; `NIL` 1, `FAHR` 1, `THRO` 1, `WERK` 1, `KRON` 1, `BUER` 1, `AGOR` 1, `STAD` 1, `DISK` 2, `INV` 2 | Pixels Art zu riechen und Liegeplätze zu werten. R5-TX-62 hat zwei Zeilen dieser Art umgebaut, die übrigen bleiben. Die Zählung hier ist weiter als am 21.11. (dort sieben), weil „Es riecht nach A, B und C“ mitzählt. |
| A oder B, und bei X ist das dasselbe / beides | 10 | 6 | Max 4, Pixel 1, Beamter 2 1; `NIL` 2, `STOL` 1, `WERK` 1, `BUER` 2 | Am 21.11. sieben, heute sechs. Bleibt. |
| Da/Hier hat jemand … (Schlusssatz mit unbekanntem Urheber) | 1, 10 | 11 | Max 11; `NIL` 1, `THRO` 2, `KUCH` 1, `SPHX` 1, `WERK` 1, `BUER` 2, `STAD` 1, `PARA` 1, `INV` 1 | Elfmal schließt Max mit einem unbekannten Urheber. Einzeln gut (`W2_SPHX_MAX_0035`). `W2_BUER_MAX_0075` steht in 3a; `W2_BUER_MAX_0430` und `W2_INV_MAX_0520` sagen dasselbe in Raum und Tasche. |
| X ist das/der Einzige (hier), das … | 10 | 8 | Max 4, Pixel 2, Fährmann 1, Sphinx 1; `NIL` 1, `THRO` 1, `KUCH` 2, `BUER` 1, `DISK` 1, `INV` 2 | Bleibt. `W2_BUER_MAX_0060` und `W2_INV_MAX_0490` beschreiben dasselbe leere Formular in Raum und Tasche. |
| Superlativ-Bilanz als Schlusssatz (das X-ste, zum ersten Mal, noch nie) | 1 | 16 | Pixel 10, Max 5, Ramses 1; `NIL` 2, `FAHR` 2, `KUCH` 1, `SPHX` 1, `KRON` 1, `BUER` 2, `TAG1` 1, `GRAB` 1, `FINA` 1, `RING` 2, `INV` 1, `PARA` 1 | Weiter gezählt als am 21.11. (dort sieben Zeilen), hier auch „zum ersten Mal“, „noch nie“ und „das erste“. Bei Pixel ist der Superlativ Figurenstimme. Nur `W2_GRAB_PIX_0200_2` steht in 3a, weil der Bruch dahinter fehlt. |
| Superlativ, gleich nach/seit [Futter] (Pixel) | 10 | 2 | Pixel 2; `KUCH` 1, `RING` 1 | Zweimal, bleibt. Ein drittes Mal wäre zu viel (siehe `W2_GRAB_PIX_0200_2` in 3a). |
| …, und zwar [Nachtrag] | 5 | 21 | Pixel 10, Max 9, Fährmann 1, Schreiber 1; `NIL` 5, `HAFS` 1, `THRO` 1, `HIER` 1, `DUEL` 2, `KUCH` 3, `WERK` 1, `BUER` 1, `TRAI` 1, `AGOR` 1, `SAND` 2, `STAD` 1, `INV` 1 | Pixels Wort, aber Max sagt es neunmal. Nach der Vorgabe kein Befund. Wenn Max-Zeilen ohnehin neu aufgenommen werden, kann man es ihm an zwei oder drei Stellen nehmen, zuerst in `W2_STAD_MAX_0120`, wo „Einfach so vor sich hin.“ dasselbe gleich noch einmal sagt. |
| Ein-Wort-Satz als Schluss (Noch. Fast. Leider. Glaub ich. Nass.) | 10 | 27 | Max 14, Ramses 4, Erzähler 4, Pixel 4, Sphinx 1; `NIL` 1, `HIER` 1, `DUEL` 3, `AUDI` 2, `SPHX` 4, `TRAI` 1, `BUER` 1, `AGOR` 2, `SAND` 1, `STAD` 2, `TAG1` 1, `HEBL` 2, `PARA` 1, `INV` 2, `HINT` 3 | Bei Ramses („Vermutlich.“, „Fast.“) ist es die Figur. Bei Max trägt es meistens (`W2_AGOR_MAX_0270` „Nass.“, `W2_SPHX_MAX_0060` „Rückwärts.“). Bleibt; nicht weiter vermehren. |
| Vorausdeutung „Noch.“ / „Noch nicht.“ | 4 | 5 | Max 4, Pixel 1; `DUEL` 1, `SPHX` 1, `STAD` 2, `INV` 1 | Nase und Turm sind vorbereitete Gags (Prüfpaket Nr. 632, AP-22). Nur die Doppelung am Turm steht in 3a. |
| [Handlung]? Dann [Folge]. (Fehlversuch) | 10 | 17 | Max 15, Hieron 1, Hermes 1; `HIER` 1, `DUEL` 1, `AUDI` 1, `KUCH` 1, `KRON` 4, `BUER` 1, `AGOR` 3, `SAND` 2, `GRAB` 1, `WERK` 1, `PARA` 1 | Form der Fehlversuche, 15 von Max. Als Spielmechanik in Ordnung. In der Kron-Szene stehen vier davon in sieben Zeilen, dort fällt es auf. Kein Vorschlag. |
| Aufschrift, und darunter / dann nichts | 10 | 5 | Max 5; `THRO` 1, `SPHX` 2, `BUER` 1, `INV` 1 | Fünfmal derselbe Witz (ein Wort, dann Leere), dreimal an der Sphinx. `W2_THRO_MAX_0175` ist die beste. Bleibt; `W2_SPHX_MAX_0045` und `W2_BUER_MAX_0075` stehen wegen ihres Schlusssatzes in 3a. |
| Endlich ein X, das … | 10 | 6 | Pixel 3, Max 1, Philosoph 1, Archimedes 1; `NIL` 1, `FAHR` 1, `THRO` 1, `HIER` 1, `AGOR` 1, `HEBL` 1 | Vier Figuren, sechs Räume. Bleibt. |
| Das nennt man X / Bei uns nennt man das X | 10 | 10 | Pixel 5, Max 4, Ramses 1; `AUDI` 2, `KUCH` 2, `BUER` 1, `AGOR` 1, `STAD` 1, `DISK` 1, `INV` 1, `ZURU` 1 | Das Wort „nennen“ steht wie am 21.11. in zwölf Zeilen, zehn davon mit diesem Bau. Das Paar Kruste und Kunst (`W2_KUCH_PIX_0320_3`, `W2_INV_MAX_0380`) ist gewollt. Bleibt. |
| Bei uns … (Vergleich mit zu Hause) | 10 | 6 | Max 3, Pixel 2, Ramses 1; `THRO` 1, `AUDI` 2, `KUCH` 1, `BUER` 1, `AGOR` 1 | Bleibt. Deshalb steht in 3a kein Vorschlag mit „Bei uns“. |
| X, also Y (Benennen mit Übersetzung) | 5, 10 | 6 | Max 4, Archimedes 1, Pixel 1; `NIL` 1, `WERK` 4, `HINT` 1 | Im Deutschen unauffällig, in der Werkstatt dicht (vier). Im Englischen wird daraus „, so“ (Abschnitt 3c). |
| Behauptung. Also, [Berichtigung]. (Selbstkorrektur) | 10 | 17 | Archimedes 4, Pixel 3, Max 3, Ramses 2, Schreiber 1, Sphinx 1, Hieron 1, Steinmetz 1, Cicero 1; `HIER` 2, `AUDI` 1, `SPHX` 1, `WERK` 3, `KRON` 1, `TRAI` 1, `SAND` 1, `HEBL` 1, `GRAB` 2, `PARA` 3, `INV` 1 | Nach der Anlage der Figuren gehört der Bau Ramses (kann sich nicht entscheiden) und Archimedes (denkt schneller, als er redet). Heute nehmen neun Figuren so etwas zurück, auch König Hieron, die Sphinx, der Schreiber, der Steinmetz und Cicero. Jede Zeile trägt für sich, deshalb kein Einzelbefund. Wenn eine davon ohnehin neu aufgenommen wird, zuerst bei Hieron (`W2_KRON_HIE_0170`) und beim Steinmetz (`W2_GRAB_STM_0020`) auflösen. Im Englischen steht dafür 17-mal „Well,“ oder „Well:“. |
| Also: / Heißt: als Schlussfolgerung mit Doppelpunkt | 2 | 3 | Max 2, Köchin 1; `KRON` 2, `ABS` 1 | Drei Zeilen, kein Befund. Keine davon ist eine Enthüllung im Sinn des Katalogs. |
| Pixels Ankündigung mit Doppelpunkt (Ich stelle fest: …) | 2 | 4 | Pixel 4; `HAFS` 1, `DUEL` 1, `AGOR` 1, `HINT` 1 | Pixels Amtston, gewollt. Kein Befund. |
| Nehmen: Ich nehm X mit. Falls … | 10 | 2 | Max 2; `THRO` 1, `KUCH` 1 | R5-TX-53 hat die dritte Zeile umgebaut. Zwei bleiben wie entschieden. |
| Ich hätte nicht gedacht / wusste nicht, dass das geht | 1 | 2 | Max 2; `NIL` 1, `AGOR` 1 | Zweimal derselbe Schluss über zwei Räume. Bleibt (Stufe C). |
| Hermes: Flügel und (trotzdem) zu spät | 10 | 3 | Pixel 2, Max 1; `BUER` 1, `PARA` 1, `INV` 1 | Siehe 3a, `W2_PARA_MAX_0058`. |
| Zuruf: X tut etwas, du nicht | 10 | 6 | Pixel 6; `ZURU` 6 | Sechs von zehn Zurufen vergleichen Max mit jemandem im Raum (am 21.11. sieben). Fassung aus AP-22, bleibt. |
| Abschied: Ich habe alles gesagt | 10 | 8 | Steinmetz 1, Hermes 1, Köchin 1, Sphinx 1, Hieron 1, Cicero 1, Beamter 1 1, Leonidas 1; `ABS` 8 | Acht Figuren beginnen so, jede in ihrer Stimme. Das ist die Aufgabe dieser Zeilen. Kein Befund. |

Cluster (mehrere Signale am selben Gegenstand oder in derselben Szene), 17:

| Raum | Cluster | Schlüssel |
| --- | --- | --- |
| `STOL` | Sanduhr und Tafel: drei Ansehen-Zeilen hintereinander enden auf ein Urteil | `W2_STOL_MAX_0045`, `W2_STOL_MAX_0050`, `W2_STOL_MAX_0055_2` |
| `FAHR` | dreimal „Zurückspulen“ als Erklärung | `W2_FAHR_MAX_0060`, `W2_FAHR_MAX_0120`, `W2_FAHR_MAX_0230` |
| `THRO` | Pharaonenteller: Max und Pixel sagen nacheinander „Napf“, beide mit „Das ist …“ | `W2_THRO_MAX_0320`, `W2_THRO_PIX_0325` |
| `THRO` | zwei Zepter, keine Entscheidung: derselbe Witz von Max, von Pixel und noch einmal von Pixel | `W2_THRO_MAX_0010`, `W2_THRO_PIX_0125`, `W2_INV_PIX_0070` |
| `HIER` | Bildtafel: Vergleich mit „im Grunde“, danach Erklärsatz mit „offenbar“ | `W2_HIER_MAX_0030`, `W2_HIER_MAX_0035` |
| `SPHX` | Papyri und Notizblock: dreimal „… und dann nichts“ | `W2_SPHX_MAX_0040`, `W2_SPHX_MAX_0045`, `W2_SPHX_MAX_0050` |
| `SPHX` | Nase: zwei Vorausdeutungen nacheinander | `W2_SPHX_MAX_0100`, `W2_SPHX_MAX_0105` |
| `WERK` | dreimal „X, also Y“ beim Benennen, am Krug gleich danach der Urteilssatz | `W2_WERK_MAX_0110`, `W2_WERK_MAX_0140`, `W2_WERK_MAX_0145`, `W2_WERK_MAX_0230` |
| `WERK` | Waage: zweimal Gleichgewicht, zweites Mal mit angehängtem Urteil | `W2_WERK_MAX_0090`, `W2_WERK_MAX_0095` |
| `KRON` | Fehlversuche: alle sieben mit Frage vorn, vier davon „X? Dann …“ | `W2_KRON_MAX_0180`, `W2_KRON_MAX_0190`, `W2_KRON_MAX_0210`, `W2_KRON_MAX_0230`, `W2_KRON_MAX_0240`, `W2_KRON_MAX_0260`, `W2_KRON_MAX_0270` |
| `BUER` | Formularberg und Wachstafeln: drei Schlusssätze, die bilanzieren oder erklären | `W2_BUER_MAX_0055`, `W2_BUER_MAX_0060`, `W2_BUER_MAX_0075` |
| `AGOR` | Sonnenhut in vier Zeilen, am Rednerpult zweimal dieselbe Pointe | `W2_AGOR_MAX_0080`, `W2_AGOR_MAX_0085`, `W2_AGOR_MAX_0120`, `W2_AGOR_MAX_0130` |
| `STAD` | Glockenturm: zweimal „kerzengerade. Noch.“ | `W2_STAD_MAX_0070`, `W2_STAD_MAX_0075` |
| `PARA` | Hermes-Witz zum dritten Mal, diesmal von Max | `W2_BUER_PIX_0360`, `W2_INV_PIX_0140`, `W2_PARA_MAX_0058` |
| `INV` | Rundschreiben und Empfehlung: drei Urteilsschlüsse | `W2_INV_MAX_0505`, `W2_INV_MAX_0510`, `W2_INV_MAX_0530` |
| `INV` | Grabstein: Foto-Vergleich und Aufzählung der Fährzeilen noch einmal | `W2_FAHR_MAX_0200`, `W2_INV_MAX_0470`, `W2_FAHR_MAX_0210`, `W2_INV_MAX_0480` |
| `INV` | Küche und Tasche: „Fehler“ am Dattelfladen, „dieselbe Idee“ am Rundschreiben | `W2_KUCH_MAX_0360`, `W2_INV_MAX_0360`, `W2_BUER_MAX_0430`, `W2_INV_MAX_0520` |

### 3c. Englisch gegen Deutsch

- Die Muster nach Regel 1 stehen im Englischen an denselben Stellen, weil eng übersetzt ist: „This is going to be a long afternoon.“ (`W2_THRO_MAX_0060`), „The two go well together.“ (`W2_WERK_MAX_0145`), „Some things just don't change in two thousand years.“ (`W2_AGOR_MAX_0130`), „Rules are rules.“ (`W2_SPHX_MAX_0560`). Die Vorschläge in 3a gelten deshalb für beide Sprachen.
- Hinzugefügt hat die Übersetzung nichts. „Honestly“ 2, „actually“ 9, „basically“, „literally“, „simply“ zusammen 7: Jedes hat ein deutsches Gegenstück („ehrlich“, „eigentlich“, „sogar“, „wirklich“, „tatsächlich“, „quasi“, „im Grunde“, „wörtlich“, „einfach“, „eben“). Das ist besser als in Welt 4, wo vier Füllwörter dazugekommen sind.
- Aufgelöst hat sie zwei deutsche Muster: `W2_KUCH_MAX_0030` („There's no timer here, just experience and patience.“ statt „Hier gibt's keinen …, hier gibt's nur …“) und `W2_HINT_PIX_1132_2` („In Egypt it would be juice.“ statt der Sentenz „Wer bis Ägypten fährt, hat Saft.“).
- Deutsche Wortstellung und Partikeln (Regel 5 umgekehrt), 13 Zeilen: fünfmal „X, so Y“ für das benennende „also“ (`W2_NIL_MAX_0670` „so paper before there was paper“, `W2_WERK_MAX_0110` „so a measuring cup“, `W2_WERK_MAX_0140` „so like ancient vinegar“, `W2_WERK_MAX_0230` „so a steam engine“, `W2_HINT_PIX_0420` „so something that does not exist here“); „namely“ (`W2_SPHX_MAX_0570`; in `W2_DUEL_PIX_0320_2` „namely tuna“ passt es zu Pixels Ton und bleibt); „actually“ an der Stelle von „eigentlich“ in Fragen (`W2_AUDI_MAX_0230` „What actually is pharaoh's grain?“, `W2_STAD_MAX_0200` „Where do you actually eat lunch?“, dazu `W2_AGOR_MAX_0210` „and that's actually impossible“); Satzbau (`W2_FAHR_FAE_0280` „Everyone off who likes sport.“, `W2_NIL_MAX_0220` „He holds the hand the way …“, `W2_BUER_PIX_0360_2` „No feathers help against that.“, `W2_HEBL_ARC_0310` „Well: well done.“). Vier davon stehen als Stufe B in 3a, neun sind vermerkt. Das Prüfpaket vom 11.12. hat „actually“ für „eigentlich“ als Geschmack gewertet; ich bleibe dabei.
- Die Selbstkorrektur mit „Also,“ wird durchgehend zu „Well,“ oder „Well:“ (17 Zeilen, dieselben neun Figuren wie im Deutschen). In `W2_TRAI_ARC_0160` („Perfect! Well: good. Well: usable.“) und `W2_HEBL_ARC_0310` („Well: well done.“) steht der Doppelpunkt nach „Well“, wo Englisch ein Komma setzt.
- Pixel spricht im Englischen durchgehend ohne Kurzformen, Max mit Kurzformen. Die einzige Kurzform in einer Pixel-Zeile ist das Schild, das er vorliest (`W2_NIL_PIX_0660_2`: „Please don't feed the crocodile.“).
- Zeichen: 63 Paare gerader Anführungszeichen, keine typografischen, keine Gedankenstriche. Auslassungspunkte stehen in beiden Sprachen als ein Zeichen (je 52 Zeilen), nirgends als drei Punkte.

## 4. Die zehn schwächsten Zeilen

Gemessen an Welt 2. Die Liste beginnt bei Sätzen, die in jeden Raum passen würden, und endet bei Wiederholungen.

| Nr. | Schlüssel | Stufe | Wortlaut | Warum |
| --- | --- | --- | --- | --- |
| 1 | `W2_AGOR_MAX_0130` | A | Ein Tourist mit Sonnenhut, Sandalen und weißen Socken. Manche Dinge ändern sich in zweitausend Jahren einfach nicht. | Lehrsatz, der den Witz erklärt (Regel 1 und 2). |
| 2 | `W2_THRO_MAX_0060` | A | Ein Pharao, der nur Bilder liest, und ein Kater, der Eintritt verlangt. Das wird ein langer Nachmittag. | Redensart als Schluss, passt in jeden Raum (Regel 1 und 2). |
| 3 | `W2_AGOR_MAX_0085` | A | Er redet immer noch. Die Sonnenhüte haben sich echt gelohnt. | Dieselbe Pointe wie die Zeile davor, nur noch bewertet (Regel 10). |
| 4 | `W2_WERK_MAX_0145` | A | Der Krug guckt sauer, und der Inhalt ist es auch. Die zwei passen gut zusammen. | Der zweite Satz stellt fest, was der erste gezeigt hat (Regel 1). |
| 5 | `W2_BUER_NAR_0500` | A | Beamter 2 stempelt. Tische, Rollen, die Bank, den Mann mit dem Bart. | Rollenname mit Ziffer aus dem Skript im angezeigten Text (Regel 4, unvertont). |
| 6 | `W2_BUER_NAR_0420_2` | A | Rollen fliegen, Staub steigt, Beamter 1 wacht kurz auf und schläft wieder ein. | Wie Nr. 5. |
| 7 | `W2_GRAB_PIX_0200_2` | B | Das ist das Traurigste, was ich je gesehen habe. | Bloßer Superlativ, seit die Folgeblase fehlt; derselbe Satz steht in Welt 1 (Regel 1). |
| 8 | `W2_SPHX_MAX_0560` | B | Ich kann der Sphinx die Lösung nicht einfach unter die Nase halten. Sie muss raten, sonst zählt es nicht. Regeln sind Regeln. | Redensart, die den Satz davor wiederholt (Regel 1 und 2). |
| 9 | `W2_PARA_MAX_0058` | B | Hermes. Flügel an den Schuhen und trotzdem immer zu spät. | Max sagt Pixels Zeile aus dem Startbüro, dritter Einsatz desselben Witzes (Regel 10). |
| 10 | `W2_HIER_MAX_0035` | B | Ich such die Kachel mit dem Daumen hoch. Gibt's nicht. Die Antike hatte offenbar keine Likes. | Erklärt den Witz der zwei Sätze davor (Regel 1). |

## 5. Abgleich mit dem Review vom 21.11.

Quelle: `docs/review/2026-11-21/bericht/08-ki-klang.md`, Funde R5-TX-46 bis R5-TX-73. Umgesetzt wurden sie mit den Entscheidungen AP-21 und AP-22 vom 3.12. („jeweils in der Fassung, die Anspielungen und Rückrufe erhält“). Das Repo hat hier keinen Git-Verlauf; „behoben“ heißt: Der am 21.11. gerügte Wortlaut steht heute nicht mehr in der CSV.

| Fund | Zeile(n) | Stand heute | Heutiger Wortlaut oder Anmerkung |
| --- | --- | --- | --- |
| R5-TX-46 | `W2_STOL_MAX_0060` | behoben | „Da oben brüllt jemand. Das wird Sport sein. Oder schon wieder Politik.“ `W2_STOL_MAX_0065` bleibt wie vorgesehen. |
| R5-TX-47 | `W2_NIL_MAX_0510` | behoben | „Es hat keine Hände. Und unterschreiben will es hier sowieso nichts.“ `W2_DUEL_MAX_0030` behält „nur sehr viel Meinung“ einmal. |
| R5-TX-48 | `W2_NIL_MAX_1030` | behoben | „Und wer hat ihn falsch herum hingelegt?“ |
| R5-TX-49 | `W2_FAHR_MAX_0010` | behoben | „Drei Haltestellen, eine Linie, kein Umsteigen. Das krieg sogar ich ohne App hin.“ |
| R5-TX-50 | `W2_KUCH_PIX_0200_2` | behoben | „Dein Großvater denkt in Schrauben. Davon ist noch niemand satt geworden.“ |
| R5-TX-51 | `W2_TRAI_MAX_0170` | behoben | „Das bleibt unter uns. Das mit dem „Noch mal“.“ |
| R5-TX-52 | `W2_HEBL_PIX_0030` | behoben | „Die Dose kommt da sofort wieder heraus.“ `W2_HEBL_PIX_0200` bleibt wie vorgesehen. |
| R5-TX-53 | `W2_WERK_MAX_0150` | behoben | „Essig, eingepackt. Mit Salat rechne ich hier nicht. Eher damit, dass jemand die Zeit zurückdreht.“ Die Schablone steht noch zweimal (`W2_THRO_MAX_0330`, `W2_KUCH_MAX_0110`), wie vorgesehen. |
| R5-TX-54 | `W2_AGOR_TIR_0380`, `W2_SPHX_SPH_0470` | behoben, Baustein entschieden (AP-22) | „Er schreibt und schreibt und bleibt trotzdem nüchtern. Davon kann ich nur träumen.“ / „… es ist blau und trotzdem nüchtern.“ |
| R5-TX-55 | `W2_NIL_PIX_0225_2` | behoben | „Ich lege niemandem etwas unter die Zunge. Dafür hat man Sparschweine erfunden.“ Der Nachbar `W2_NIL_PIX_0240_2` bleibt (hier Stufe C). |
| R5-TX-56 | `W2_NIL_PIX_0700_2` | behoben | „Das hält nur aus Sturheit, und davon verstehe ich etwas.“ |
| R5-TX-57 | `W2_WERK_MAX_0450` | behoben | „Du bist der König?“ |
| R5-TX-58 | `W2_AGOR_GRI_0410` (en) | behoben | Blasen im Englischen wie im Deutschen geteilt. |
| R5-TX-59 | `W2_AUDI_RAM_0100`, `W2_BUER_MAX_0375` (en) | behoben | „entry pass“ in beiden Zeilen, Max mit Kurzformen. |
| R5-TX-60 | `W2_NIL_PIX_0660_2` (en) | behoben | „I read that as a threat. Aimed at me.“ |
| R5-TX-61 | `W2_HIER_SCH_0120` (en) | behoben | „That reads as … one moment.“ |
| R5-TX-62 | Pixels „Hauptwort. Drei Eigenschaften.“ | behoben wie vorgeschlagen | `W2_WERK_PIX_0295` und `W2_AGOR_PIX_0480` sind umgebaut. Der Bauplan bleibt als Pixels Art (heute 12 Zeilen in weiter Zählung, Abschnitt 3b). |
| R5-TX-63 | `W2_RING_MAX_0030` (en) | behoben | Blase 1 trägt nur Konter eins; keine englische Zeile über 140 Zeichen. |
| R5-TX-64 | `W2_GRAB_MAX_0090`, `W2_DISK_MAX_0310` (en) | behoben | Blasen gleich geteilt. |
| R5-TX-65 | `W2_GRAB_PIX_0155_2` (mit `0200_2`) | behoben; an `0200_2` neu offen | `0155_2`: „Ich habe sie genossen. Ich hätte gern noch eine.“ Die Blase „Gleich nach einem leeren Napf.“, wegen der `W2_GRAB_PIX_0200_2` am 21.11. bleiben durfte, gibt es heute nicht mehr. Der Satz steht jetzt allein (3a, Stufe B). |
| R5-TX-66 | `W2_GRAB_CIC_0240` | behoben | „Ein Haufen! Seit Jahren suche ich das Grab eines Genies, und man zeigt mir einen Haufen. Alt ist der nicht. Nur schlecht gemacht.“ |
| R5-TX-67 | Zurufe `W2_ZURU_PIX_0020`, `0060` | behoben, entschieden (AP-22) | `0060` ohne Vergleich. `0020` behält die Verneigung des Krokodils als Rückruf („Vor dir nicht. Es hält dich für Treibgut.“). Sechs von zehn Zurufen vergleichen weiter; kein Befund. |
| R5-TX-68 | zehn englische Zeilen über 140 Zeichen | behoben | Heute 0 Zeilen über 140. |
| R5-TX-69 | Begriffe (en) | behoben | „four fields“, „ask for a hearing“, „tub“, „it looks like it knows it“. |
| R5-TX-70 | `W2_GRAB_PIX_0150_2`, `W2_INV_PIX_0140_2` | behoben | Beide ohne Komma. Derselbe Fall steht heute in `W2_BUER_PIX_0640` (Nebenbefund in 3a). |
| R5-TX-71 | „trotzdem“ als Gelenk; Hermes-Witz doppelt | behoben; Hermes-Witz an anderer Zeile neu offen | `W2_INV_PIX_0130` und `W2_INV_PIX_0140` sind umgebaut, „trotzdem“ 37 statt 38. Den Hermes-Witz sagt jetzt Max in `W2_PARA_MAX_0058` noch einmal; diese Zeile nennt der Bericht vom 21.11. nicht (3a, Stufe B). |
| R5-TX-72 | `W2_SPHX_MAX_0105`, `W2_STAD_MAX_0075`, `W2_TAG1_MAX_0160` | zwei behoben, eine besteht weiter | `TAG1`: „Die seh ich wieder.“ `STAD_MAX_0075` ist umgesetzt und wiederholt dabei `W2_STAD_MAX_0070` („kerzengerade. Noch.“; 3a, Stufe B). `SPHX_MAX_0105` („Ich hab das Gefühl …“) steht unverändert. Der Bericht hatte für sie keinen Ersatz vorgeschlagen, das Prüfpaket vom 11.12. hat die Vorausdeutung als gewollt gewertet (Nr. 632). Hier Stufe C. |
| R5-TX-73 | `W2_THRO_MAX_0350`, `W2_BUER_MAX_0030` | behoben | „Bei uns heißt das Stimmungsbeleuchtung und kostet extra.“ / „Das hab ich in Mathe zwei Jahre lang geübt.“ Die Partner `W2_NIL_MAX_0670` und `W2_THRO_MAX_0130` bleiben je einmal, wie vorgesehen (hier Stufe C). |

Baupläne aus der Mustertabelle vom 21.11.: Dichotomie („entweder … oder“) damals 7, heute 6 nach der Liste in 3b. Superlativ-Bilanz damals 7 (Pixel 6, Max 1); davon sind `W2_FAHR_MAX_0010` und `W2_GRAB_PIX_0155_2` umgebaut, die übrigen fünf stehen noch (`W2_FAHR_PIX_0180`, `W2_KRON_PIX_0030_2`, `W2_GRAB_PIX_0200_2`, `W2_FINA_PIX_0090_2`, `W2_RING_PIX_0200_2`). Die weitere Zählung dieser Notiz kommt auf 16. Zuruf-Vergleich damals 7 von 10, heute 6 von 10. „trotzdem“ damals 38 (Pixel 20, Max 10), heute 37 (Pixel 17, Max 11). „Ich hab (so) das Gefühl“ damals 3, heute 1 (`W2_SPHX_MAX_0105`). „X, bevor es X gab“ und „Das ist echt(es) Y“ damals je 2, heute je 1 (`W2_NIL_MAX_0670`, `W2_THRO_MAX_0130`). Nehmen-Schablone damals 3, heute 2.

Die zehn schwächsten Zeilen vom 21.11. (`W2_AGOR_TIR_0380`, `W2_RING_MAX_0030`, `W2_KUCH_PIX_0200_2`, `W2_TRAI_MAX_0170`, `W2_FAHR_MAX_0010`, `W2_GRAB_CIC_0240`, `W2_STOL_MAX_0060`, `W2_GRAB_PIX_0155_2`, `W2_WERK_MAX_0150`, `W2_INV_PIX_0140`) sind alle behoben. Keine davon steht in der heutigen Liste.

Am 21.11. gerügt und heute unverändert ist nur `W2_SPHX_MAX_0105` (R5-TX-72, ohne Ersatzvorschlag). Ich melde sie als weiterhin bestehend und stufe sie C ein, nicht als neuen Befund. Neu sind alle 25 Zeilen der Stufen A und B; drei davon berühren alte Funde (`W2_GRAB_PIX_0200_2`, `W2_STAD_MAX_0075`, `W2_PARA_MAX_0058`). Dass der neue Durchgang trotzdem 25 Zeilen findet, liegt am anderen Maßstab: Der Katalog vom 21.11. hat Baupläne gezählt, die Regeln der Pipeline fragen bei jeder Zeile, ob der letzte Satz etwas Neues sagt.

## 6. Nicht geprüft

- Nichts gespielt, nichts gehört. Ob eine Zeile im Ton trägt, ist nicht beurteilt.
- Bilder und Animationen nicht angesehen. Vorschläge mit etwas Sichtbarem (`W2_FAHR_MAX_0230` Käfer, `W2_AGOR_MAX_0085` Zuhörer unter Sonnenhüten, `W2_HIER_MAX_0035` Kachel „Hand“) sind nur gegen den Text und das Skript geprüft, nicht gegen die Grafik.
- Spielstand an der Stelle nicht geprüft: `W2_THRO_MAX_0060` setzt Kugelschreiber und Kaugummi in der Tasche voraus.
- Reihenfolge und Auslöser nur für die Befundzeilen im Skript nachgeschlagen (`docs/skript/welt-2.md`, Spalte Regie), nicht für alle 1515 Zeilen.
- Englisch nicht als Muttersprachler gelesen. Die vier englischen Vorschläge und alle englischen Fassungen der deutschen Vorschläge brauchen vor einer Aufnahme ein Gegenlesen.
- `style_metrics` der Pipeline (Satzlängen, Streuung) nicht gerechnet; Regel 10 ist nur gelesen und an Bauplänen gezählt.
- Anspielungen nicht Zeile für Zeile gegen ein Register geprüft. Bei den Vorschlägen habe ich nur darauf geachtet, dass erkennbare Anspielungen bleiben (Pisa, Brian, Passierschein).
- Andere Welten, Prolog, Zwischenspiele und Oberflächentexte sind nicht Teil dieser Notiz. Nur ein Querverweis ist nachgeschlagen (`W1_THRO_PIX_0710_2`).
- Kosten der Neuaufnahmen nicht berechnet. Betroffen wären bei Stufe A 4 vertonte Zeilen (de und en), bei Stufe B weitere 15 (de und en) und 4 nur englisch; die 2 Regiezeilen sind unvertont.
- Kein Git-Verlauf vorhanden. Wann eine Zeile zuletzt geändert wurde und ob eine Zeile seit dem 21.11. neu ist, lässt sich hier nicht sagen.

## 7. Anhang: Wortlaut (aus der CSV erzeugt mit `hz_w2.py --anhang`)

### Stufe C: vermerkt, bleibt (Wortlaut der ganzen Zeile)

| Schlüssel | Regel | Sprache | Wortlaut |
| --- | --- | --- | --- |
| `W2_NIL_MAX_0470` | 1 | de | Ich hab ihm den Kaugummi als Fahrgeld angeboten. Er sagt, der Fluss nimmt keine Kaugummis. Der Fluss ist ziemlich wählerisch. |
| `W2_NIL_MAX_1005` | 1 | de | Opas Handschrift ist auf Papyrus noch schlechter als auf Papier. Ich hätte ehrlich nicht gedacht, dass das geht. |
| `W2_STOL_MAX_0045` | 1 | de | Der Sand läuft hier gemütlicher. Griechischer Sand hat offenbar keine Termine. |
| `W2_STOL_MAX_0050` | 1 | de | Dieselbe Tafel wie in Ägypten, mit denselben drei Zeilen. Der Fluss wiederholt sich gern. |
| `W2_HAFS_MAX_0075` | 1 | de | Das Zahnrad über der Tür dreht sich im Wind. Hier erfindet sogar das Türschild was. |
| `W2_FAHR_MAX_0120` | 1 | de | Der Essig wird wieder Wein. Zurückspulen funktioniert also auch bei Getränken, gut zu wissen. |
| `W2_THRO_MAX_0130` | 1 | de | Eine sandfarbene Katze mit Ohrring. Sie guckt auf mich herab, obwohl sie unter mir sitzt. Das ist echtes Talent. |
| `W2_THRO_MAX_0320` | 1 | de | Ein goldener Teller neben dem Thron, leer. Das ist quasi ein Napf für Götter. |
| `W2_THRO_MAX_0355` | 1 | de | Die Fackeln qualmen, die Sonne nicht. Hier ist die Sonne das modernere Licht. |
| `W2_HIER_MAX_0030` | 1 | de | Eine Tafel mit Kacheln: Auge, Vogel, Krokodil, Brot, Katze, Sonne und so weiter. Das ist im Grunde ein Emoji-Menü aus Stein. |
| `W2_SPHX_PIX_0440` | 1 | de | Sie hat recht. Das ist das Schlimmste daran. |
| `W2_WERK_MAX_0050` | 1 | de | Eine Marmorbadewanne voll Wasser, direkt neben der Werkbank. Hier wird in der Wanne nachgedacht, und das kann ich verstehen. |
| `W2_KRON_MAX_0010` | 1 | de | Eine goldene Krone. Sie glänzt, aber hier glänzt alles, und genau das ist ja das Problem. |
| `W2_BUER_MAX_0525` | 1 | de | Mein Name steht drauf, falsch geschrieben, aber mit Siegel. Jetzt ist der falsche Name amtlich. |
| `W2_AGOR_MAX_0210` | 1 | de | Ein dünner Schreiber mit Wachstafel. Er schreibt schneller, als Cicero redet, und das ist eigentlich unmöglich. |
| `W2_AGOR_MAX_0520` | 1 | de | Ein Kater kommt aus einer Tonne und ist noch arroganter als vorher. Ich wusste nicht, dass das überhaupt geht. |
| `W2_SAND_MAX_0240` | 1 | de | Ein Holzschild: „Ich bin nicht der Messias.“ Und auf der Rückseite steht: „Doch.“ Brian hatte mal Humor. Irgendwann. |
| `W2_STAD_MAX_0120` | 1 | de | Ein Mann mit Helm, Trainingsanzug und Trillerpfeife. Er brüllt, und zwar ohne erkennbaren Grund. Einfach so vor sich hin. |
| `W2_STAD_MAX_0265` | 1 | de | Er klatscht für beide Seiten gleichzeitig. Das ist sozusagen sein politisches Programm. |
| `W2_STAD_MAX_0280` | 1 | de | Ohne Startpass lassen die mich nicht mal an die Linie. In Olympia ist das Amt stärker als jeder Athlet. |
| `W2_FINA_PIX_0090_2` | 1 | de | Das ist die mutigste Tat deines bisherigen Lebens, und sie war ein Versehen. Ich finde, das passt zu dir. |
| `W2_INV_MAX_0040` | 1 | de | Am Ende klebt er unter irgendeinem Tisch. Das ist sein Schicksal, auch hier. |
| `W2_INV_MAX_0435` | 1 | de | Das Gesicht auf dem Krug guckt jetzt weniger sauer, fast schon versöhnlich. Wein macht offenbar milde. |
| `W2_INV_MAX_0505` | 1 | de | Passierschein Vier-Strich-Ypsilon. Den gibt es nicht, aber ich hab ihn trotzdem vorgeschrieben. So funktioniert Verwaltung. |
| `W2_INV_MAX_0530` | 1 | de | Ein Empfehlungsschreiben der Sphinx, in Rätselform. Ich versteh es nicht, und genau das ist vermutlich der Sinn. |
| `W2_NIL_PIX_0240_2` | 3 | de | Dieser Hut ist kein Kleidungsstück. Dieser Hut ist ein Hilfeschrei. |
| `W2_THRO_PIX_0140_3` | 3 | de | Das hier wird kein Gespräch. Das wird ein Krieg. |
| `W2_DUEL_PIX_0320_3` | 3 | de | Das ist kein Widerspruch. Das ist Theologie. |
| `W2_DUEL_MAX_0340` | 3 | de | Ein Handy ist hier kein Wunder, sondern ein Zauberstein mit drei Prozent. Das zählt noch nicht mal als Taschenlampe. Noch nicht. |
| `W2_WERK_MAX_0135` | 3 | de | Unter den Skizzen liegen noch mehr Skizzen. Er hat keinen Papierkorb, er hat Schichten. |
| `W2_SAND_MAX_0390` | 3 | de | Den Setzling hier einpflanzen? Dann steht hier in hundert Jahren ein Baum. Ich hab keine hundert Jahre, ich hab eine Fähre. |
| `W2_STAD_MAX_0300` | 3 | de | Diskus, Konter, Gegner. Fehlt eins davon, wäre das kein Finale, sondern bloß dummes Rumstehen in Sandalen. |
| `W2_HEBL_MAX_0220` | 3 | de | Ich lieg in der Sandgrube, direkt vor dem Hebel. Das war kein Sprung, das war Umfallen mit Anlauf. |
| `W2_GRAB_MAX_0050` | 3 | de | Ein Haufen Steine in einem Beutel. Das ist kein Grabstein, das ist Grabschotter. |
| `W2_HINT_PIX_1230` | 4 | de | Geh ins Stadion und benutz die Startlinie. Dann beginnt Wettkampftag 1. Öl auf den Sandalen ist freiwillig, macht dich aber schneller. |
| `W2_HINT_PIX_1320` | 4 | de | Der Finaltag beginnt dort, wo Tag 1 begonnen hat. |
| `W2_HINT_PIX_0232` | 4 | de | Zeig die Dose, hol Sobek vom Steg, und dann kau den Kaugummi. Klick ihn dafür in der Tasche zweimal an. |
| `W2_SPHX_MAX_0105` | 4 | de | Eine Nase, so groß wie ein Bus. Ich hab das Gefühl, die hält nicht mehr lange, weil irgendwer immer mit was Schwerem vorbeikommt. |
| `W2_BUER_MAX_0620` | 4 | de | Geflügelte Sandalen. Sie zappeln im Inventar und brummen dabei leise, als hätte jemand den Vibrationsalarm angelassen. |
| `W2_SAND_MAX_0295` | 4 | de | Ein ganzer Baum in meinem Inventar. Pixel hat schon geguckt, ob man draufklettern kann. |
| `W2_FAHR_MAX_0270` | 4 | de | Das Öl bleibt Öl. Kein Sanduhr-Symbol. Der Zeit ist es egal. |
| `W2_INV_MAX_0390` | 4 | de | Ein Krug Traubensaft mit Sanduhr-Symbol. Er tickt. Saft sollte nicht ticken. |
| `W2_NIL_MAX_0670` | 5 | en | Reeds. They make papyrus out of them here, so paper before there was paper. Grandpa would have tears in his eyes. |
| `W2_WERK_MAX_0110` | 5 | en | A clay cup with lines on it, so a measuring cup. Grandpa has one like that and measures coffee and screws with it. |
| `W2_WERK_MAX_0230` | 5 | en | A blueprint for a machine with a boiler and pistons, so a steam engine. He's two thousand years too early. |
| `W2_HINT_PIX_0420` | 5 | en | She cooks fusion, so something that does not exist here. And you have things that do not exist here. |
| `W2_NIL_MAX_0220` | 5 | en | An old man with a pole and an open hand. He holds the hand the way other people hold out a card reader. |
| `W2_AUDI_MAX_0230` | 5 | en | What actually is pharaoh's grain? |
| `W2_STAD_MAX_0200` | 5 | en | Where do you actually eat lunch? |
| `W2_AGOR_MAX_0210` | 5 | en | A thin scribe with a wax tablet. He writes faster than Cicero talks, and that's actually impossible. |
| `W2_HEBL_ARC_0310` | 5 | en | EUREKA! Well: well done. I usually only say that to myself. |
| `W2_THRO_PIX_0325` | 10 | de | Ein goldener Napf, und er ist leer. Das ist eine Einladung. |
| `W2_INV_MAX_0360` | 10 | de | Ein Fladen mit Datteln drauf. Halb Pizza, halb Kuchen und ganz eindeutig ein Fehler. |
| `W2_INV_MAX_0470` | 10 | de | Der Grabstein ist grau geworden, so grau wie ein Foto am Kühlschrank, das keiner mehr anguckt. |
| `W2_INV_MAX_0480` | 10 | de | Risse, Moos und ein Käfer. Ich trage hundert Jahre Geschichte in der Tasche, und die sind ziemlich schwer. |
| `W2_INV_MAX_0520` | 10 | de | Ein Rundschreiben aus dem Formularberg. Jemand hatte dieselbe Idee wie ich und hat es dann nur nie abgegeben. |

### Baupläne: alle Schlüssel mit Wortlaut

**…, und das ist [Urteil] (angehängtes Urteil, Max)** (7)

- `W2_WERK_MAX_0050`: Eine Marmorbadewanne voll Wasser, direkt neben der Werkbank. Hier wird in der Wanne nachgedacht, und das kann ich verstehen.
- `W2_WERK_MAX_0095`: Beide Schalen leer, beide gleich hoch. Die Waage ist zufrieden, und das ist ziemlich selten.
- `W2_KRON_MAX_0010`: Eine goldene Krone. Sie glänzt, aber hier glänzt alles, und genau das ist ja das Problem.
- `W2_AGOR_MAX_0210`: Ein dünner Schreiber mit Wachstafel. Er schreibt schneller, als Cicero redet, und das ist eigentlich unmöglich.
- `W2_INV_MAX_0480`: Risse, Moos und ein Käfer. Ich trage hundert Jahre Geschichte in der Tasche, und die sind ziemlich schwer.
- `W2_INV_MAX_0510`: Das Rundschreiben in Tintenfisch-Tinte. Es riecht nach Meer und Amtsstube, und das ist eine gefährliche Mischung.
- `W2_INV_MAX_0530`: Ein Empfehlungsschreiben der Sphinx, in Rätselform. Ich versteh es nicht, und genau das ist vermutlich der Sinn.

**…, und das ist/zählt/meine ich … (andere Figuren, nicht gezählt)** (5)

- `W2_NIL_PIX_0060`: Meine Vorfahren waren hier, und das zählt. Bei Katzen erbt man den Ruhm gleich mit.
- `W2_NIL_FAE_0300`: Flussabwärts nach Olympia und dann bis Syrakus, flussaufwärts wieder zurück. Dazwischen liegen Jahre, und das meine ich wörtlich.
- `W2_SPHX_SPH_0330`: Ein Kugelschreiber leuchtet nicht. Außer du hältst ihn in die Sonne, und das zählt nicht.
- `W2_SPHX_SPH_0400`: Aus einem Handy macht man keine Sonne. Man macht die Sonne damit heller, und das ist etwas anderes.
- `W2_SAND_BRI_0230`: Endlich. Hier, das Schild. Es gehört jetzt dir. Ich fahr ans Meer. Ruf nicht an. Es gibt kein Telefon, und das ist auch gut so.

**Sogar/Selbst X … als eigener Satz** (1)

- `W2_GRAB_MAX_0260`: Pixel auf den Sockel? Der würde sich hinlegen und als Statue durchgehen. Sogar als ziemlich gute.

**… sogar X im Satz als Schlusspointe (Max)** (5)

- `W2_HAFS_MAX_0075`: Das Zahnrad über der Tür dreht sich im Wind. Hier erfindet sogar das Türschild was.
- `W2_KUCH_MAX_0085`: Die leeren Amphoren stehen ordentlich in einer Reihe. Hier hat jemand nach der Party sogar aufgeräumt.
- `W2_WERK_MAX_0010`: Zahnräder, Hebel, Spiegel und eine Badewanne. Wenn Opa hier wohnen würde, käme er nie wieder raus. Er hätte sogar Meerblick.
- `W2_AGOR_MAX_0215`: Er schreibt, während Cicero Luft holt. Er schreibt sogar das Luftholen mit.
- `W2_INV_MAX_0460`: Archimedes' Entwurf: Kugel im Zylinder, zwei Drittel. Er hat sogar die Schatten schraffiert. Für einen Grabstein.

**kein X, das ist Y / nicht X, sondern Y (enge Form)** (10)

- `W2_NIL_PIX_0240_2`: Dieser Hut ist kein Kleidungsstück. Dieser Hut ist ein Hilfeschrei.
- `W2_THRO_PIX_0140_3`: Das hier wird kein Gespräch. Das wird ein Krieg.
- `W2_DUEL_PIX_0320_3`: Das ist kein Widerspruch. Das ist Theologie.
- `W2_DUEL_MAX_0340`: Ein Handy ist hier kein Wunder, sondern ein Zauberstein mit drei Prozent. Das zählt noch nicht mal als Taschenlampe. Noch nicht.
- `W2_KUCH_MAX_0030`: Zwei runde Lehmöfen, innen Feuer, außen heiß. Hier gibt's keinen Timer, hier gibt's nur Erfahrung und Geduld.
- `W2_WERK_MAX_0135`: Unter den Skizzen liegen noch mehr Skizzen. Er hat keinen Papierkorb, er hat Schichten.
- `W2_SAND_MAX_0390`: Den Setzling hier einpflanzen? Dann steht hier in hundert Jahren ein Baum. Ich hab keine hundert Jahre, ich hab eine Fähre.
- `W2_STAD_MAX_0300`: Diskus, Konter, Gegner. Fehlt eins davon, wäre das kein Finale, sondern bloß dummes Rumstehen in Sandalen.
- `W2_HEBL_MAX_0220`: Ich lieg in der Sandgrube, direkt vor dem Hebel. Das war kein Sprung, das war Umfallen mit Anlauf.
- `W2_GRAB_MAX_0050`: Ein Haufen Steine in einem Beutel. Das ist kein Grabstein, das ist Grabschotter.

**kein X, das ist Y als Widerrede oder Stimme einer Nebenfigur (nicht gezählt)** (11)

- `W2_STOL_PIX_0015_2`: Das ist kein Idyll. Das ist eine Ausstellung von Dingen, die mir verwehrt bleiben.
- `W2_HIER_SCH_0200`: „Vogel, Diener des Krokodils.“ Der Vogel ist nicht sein Diener. Der Vogel ist sein Mittagessen.
- `W2_DUEL_PIX_0300_3`: Ich bin ein Gott. Götter liegen nicht durch. Sie liegen ein.
- `W2_KUCH_NEB_0070`: Finger weg vom Öl! Das Öl ist für Köche, und du bist kein Koch. Du bist ein Junge mit Sand im Haar.
- `W2_SPHX_SPH_0410`: Ein Handy schreibt nicht ohne Tintenfass, es schreibt ohne Hand. Das ist schlimmer.
- `W2_SPHX_SPH_0420`: Ein Handy klickt nicht, es summt. Deins sogar nur noch ganz leise.
- `W2_BUER_BE2_0730`: Jemand mit Siegel. Oder jemand, der eins gefunden hat. Wir prüfen keine Siegel, wir verneigen uns vor ihnen.
- `W2_HEBL_PIX_0200`: Ich bin kein Gewicht, ich bin ein Gott.
- `W2_RING_CIC_0010`: In die Grube, Junge. Hier ringt man nicht mit den Armen, hier ringt man mit dem Wort. Und das Wort gehört mir.
- `W2_ABS_BRI_0220`: Geh weg. Bitte. Das ist keine Botschaft, das ist nur eine Bitte. Schreib's nicht auf.
- `W2_ABS_LEO_0280`: DU WILLST NOCH WAS? DAS IST KEIN GESPRÄCH! DAS IST AUFWÄRMEN! LAUF!

**Benennung. Dreierreihe. Urteil. (Max)** (24)

- `W2_FAHR_MAX_0210`: Risse, Moos und ein kleiner Käfer. In zwei Minuten sind auf dem Stein hundert Jahre Geschichte passiert.
- `W2_STOL_MAX_0010`: Olivenbäume, ein Fischerboot und Vogelgezwitscher. Das sieht so friedlich aus, dass ich fast nach dem Mauszeiger suche.
- `W2_THRO_MAX_0010`: Ein Thron, drei Stufen und ein Mann mit zwei Zeptern. Der kann sich nicht mal entscheiden, welche Hand er benutzt.
- `W2_THRO_MAX_0110`: Ein Thron mit Stufen, Gold und Schnitzereien. Er sieht aus wie ein Gaming-Stuhl für jemanden, der nie zum Spielen kommt.
- `W2_THRO_MAX_0170`: Ein Pult, eine Tontafel und ein paar Binsenstifte. Das ist hier wohl das Sekretariat.
- `W2_DUEL_MAX_0100`: Opfergabe, Gefolge, Wunder. Drei Sachen. Opa würde sagen, das ist eine Einkaufsliste.
- `W2_KUCH_MAX_0040`: Brot, Zwiebeln und eine Schale Datteln. Das ist seit dreitausend Jahren das Menü.
- `W2_KUCH_MAX_0330`: Ein Fladen. Flach, rund, warm. Pixel hat schon zweimal draufgeguckt.
- `W2_KUCH_MAX_0340`: Datteln, klebrig, süß und voller Kerne. Die Natur hat Süßigkeiten erfunden und vergessen, die Kerne rauszunehmen.
- `W2_WERK_MAX_0010`: Zahnräder, Hebel, Spiegel und eine Badewanne. Wenn Opa hier wohnen würde, käme er nie wieder raus. Er hätte sogar Meerblick.
- `W2_WERK_MAX_0130`: Eine Werkbank voller Skizzen, Zahnräder und Krüge. Hier erfindet jemand schneller, als er aufräumt.
- `W2_WERK_MAX_0180`: Bronzeröhren, ein Wasserkessel und Tasten. Ein Synthesizer mit Wasserkocher. Archimedes wär in den Achtzigern ein Star gewesen.
- `W2_BUER_MAX_0010`: Zwei Schalter, ein Berg Formulare und eine Bank voller Leute, die aussehen, als wären sie hier geboren. Eindeutig ein Amt.
- `W2_BUER_MAX_0040`: Brille, Schnurrbart, Stempel. Der Stempel ist größer als sein Kopf und vermutlich auch wichtiger.
- `W2_AGOR_MAX_0020`: Eine Säulenhalle, weiß, kühl und schattig. Hier hängen die Leute ab, die zu klug für Sport sind.
- `W2_AGOR_MAX_0090`: Obst, Töpfe und noch mehr Töpfe. Jeder Stand verkauft dasselbe und behauptet, seins sei besser.
- `W2_AGOR_MAX_0130`: Ein Tourist mit Sonnenhut, Sandalen und weißen Socken. Manche Dinge ändern sich in zweitausend Jahren einfach nicht.
- `W2_STAD_MAX_0120`: Ein Mann mit Helm, Trainingsanzug und Trillerpfeife. Er brüllt, und zwar ohne erkennbaren Grund. Einfach so vor sich hin.
- `W2_STAD_MAX_0300`: Diskus, Konter, Gegner. Fehlt eins davon, wäre das kein Finale, sondern bloß dummes Rumstehen in Sandalen.
- `W2_GRAB_MAX_0100`: Ein überwucherter Hügel mit Dornen, Brombeeren und alten Steinen. Hier liegen Leute, die keiner mehr sucht. Außer Cicero.
- `W2_FINA_MAX_0020`: Ein Speer, lang, spitz und schwer. Ich hab noch nie was geworfen, das länger war als ich.
- `W2_PARA_MAX_0050`: Vier Felder, vier Leute und eine Sonne über dem zweiten. Ein Stundenplan für eine Party.
- `W2_INV_MAX_0340`: Datteln, klebrig, süß und runzlig. Wie Rosinen, die es im Leben zu was gebracht haben.
- `W2_INV_MAX_0480`: Risse, Moos und ein Käfer. Ich trage hundert Jahre Geschichte in der Tasche, und die sind ziemlich schwer.

**Dreierreihe. Wertung. (Pixel)** (12)

- `W2_NIL_PIX_0040`: Heiß, trocken, und weit und breit keine Dose. Und trotzdem kommt mir das alles seltsam vertraut vor.
- `W2_FAHR_PIX_0220`: Moos. Weich, kühl und ein klein wenig feucht.
- `W2_THRO_PIX_0310`: Zwiebeln, Brot, Datteln und Fett. Ich will dir nicht vorschreiben, wohin du gehst.
- `W2_WERK_PIX_0020`: Es riecht nach Tinte, Schweiß und Genie.
- `W2_KRON_PIX_0220`: Wasser, Wanne und ich. Das sind drei Dinge, die niemals zusammenkommen.
- `W2_BUER_PIX_0020`: Staub, Langeweile und Sonnenstrahlen. Das ist, mit Verlaub, ein vollkommener Schlafplatz.
- `W2_AGOR_PIX_0050`: Heu. Warm, trocken, und es raschelt angenehm. Acht von zehn Punkten als Schlafplatz.
- `W2_STAD_PIX_0060`: Steinstufen in der Sonne. Warm, breit und leider hart. Sieben Punkte.
- `W2_DISK_PIX_0110`: Er riecht nach Wind, nach Post und nach Eile.
- `W2_DISK_PIX_0200`: Sie riecht nach Sand, nach Stein und nach dreihundert Jahren Nachdenken.
- `W2_INV_PIX_0190`: Palmwedel, Schweiß und Feigenhunger. Zwei Männer, die den ganzen Tag für andere Leute Wind machen.
- `W2_INV_PIX_0325`: Golden, rund und leer. Wenn man mir den hinstellt, bin ich offiziell eine Gottheit.

**A oder B, und bei X ist das dasselbe / beides** (6)

- `W2_NIL_MAX_0640`: Eine Tafel mit drei Zeilen. Entweder der Fahrplan oder die Hausordnung, was hier vermutlich dasselbe ist.
- `W2_NIL_PIX_0960_2`: Oder auf Frühjahrsputz, was für Katzen ungefähr auf dasselbe hinausläuft.
- `W2_STOL_MAX_0065`: Der Hügel ist steil. Wer da hochrennt, kommt oben entweder als Held an oder als Pfütze, und ich tippe bei mir auf Pfütze.
- `W2_WERK_MAX_0040`: Ein König ohne Krone, mit verschränkten Armen. Das ist entweder Würde oder ziemlich schlechte Laune.
- `W2_BUER_MAX_0050`: Formulare bis zur Decke. Das ist entweder das Archiv oder der Müll, und bei Ämtern weiß man das nie so genau.
- `W2_BUER_BE2_0710`: Raus kommt man nicht. Entweder man wird erledigt, oder man wird alt. Beides ist eine Art Stempel.

**Da/Hier hat jemand … (Schlusssatz mit unbekanntem Urheber)** (11)

- `W2_NIL_MAX_0610`: Jemand ist hier mit der Hand durchs Korn gelaufen, und zwar sehr bedeutungsvoll.
- `W2_THRO_MAX_0270`: Eine Inschrift mit vier Feldern und darunter eine kleine Tabelle. Hier hat jemand die Spielregeln an die Wand gemeißelt.
- `W2_THRO_MAX_0275`: Vier Felder, eine Tabelle. Wer das gemeißelt hat, hatte Angst, es zu vergessen.
- `W2_KUCH_MAX_0085`: Die leeren Amphoren stehen ordentlich in einer Reihe. Hier hat jemand nach der Party sogar aufgeräumt.
- `W2_SPHX_MAX_0035`: Ein Pult für einen Menschen, vor einer Sphinx. Hier hat jemand sehr viel nicht geschrieben.
- `W2_WERK_MAX_0130`: Eine Werkbank voller Skizzen, Zahnräder und Krüge. Hier erfindet jemand schneller, als er aufräumt.
- `W2_BUER_MAX_0075`: Auf einer steht „Rückgängig“, und sonst ist sie leer. Da hat es wohl jemand benutzt.
- `W2_BUER_MAX_0430`: „Rundschreiben: Startpass nur gegen Passierschein Vier-Strich-Ypsilon.“ Jemand hatte vor mir dieselbe Idee und dann wohl keinen Mut mehr.
- `W2_STAD_MAX_0115`: Die Linie ist schnurgerade gezogen. Wer das war, hatte mehr Ehrgeiz als die meisten Läufer hier.
- `W2_PARA_MAX_0055`: Die Sonne über Feld zwei ist mit Goldfarbe gemalt. Da hat jemand klare Prioritäten.
- `W2_INV_MAX_0520`: Ein Rundschreiben aus dem Formularberg. Jemand hatte dieselbe Idee wie ich und hat es dann nur nie abgegeben.

**X ist das/der Einzige (hier), das …** (8)

- `W2_NIL_FAE_1040`: Das ist ja der Streit. Die Pyramide steht derweil da und hält still. Sie ist hier die Einzige mit Geduld.
- `W2_THRO_MAX_0240`: Der mit dem Lautsprecher tanzt als Einziger vorwärts.
- `W2_KUCH_PIX_0095_2`: Er ist der einzige Grund, warum ich nicht auf der Stelle hier einziehe.
- `W2_KUCH_MAX_0350`: Eine Zwiebel. Die einzige Zutat, die sich wehrt.
- `W2_BUER_MAX_0060`: Ein leeres Formular, ganz unten im Stapel. Das ist das einzige, das noch keiner ausgefüllt hat.
- `W2_DISK_SPH_0260`: Dann hätte ich zweimal gelogen. Ich lüge nur einmal, wie alle hier. Das ist das einzige Rätsel, das ich noch kann.
- `W2_INV_PIX_0080_2`: Zugegeben, es ist auch das einzige. Aber es setzt einen sehr hohen Maßstab.
- `W2_INV_MAX_0490`: Ein leeres Formular, das einzige im ganzen Amt. Es ist so leer, dass es schon fast wieder Möglichkeiten hat.

**Superlativ-Bilanz als Schlusssatz (das X-ste, zum ersten Mal, noch nie)** (16)

- `W2_NIL_PIX_0620`: Korn. Daraus macht man Dinge mit Kruste, und Dinge mit Kruste sind das Beste, was Menschen je erfunden haben.
- `W2_NIL_MAX_0680`: Ein Blatt Papyrus. Leer. Das erste leere Blatt seit viertausend Jahren, und ich hab's.
- `W2_FAHR_MAX_0150`: Der Setzling wächst. Ich kann zugucken. Das ist die erste Pflanze, die bei mir überlebt.
- `W2_FAHR_PIX_0180`: Ein Feigenkern. Das ist der kleinste Garten, den ich je gesehen habe.
- `W2_KUCH_PIX_0390_2`: Es ist das schönste Geräusch der Welt, gleich nach dem Geräusch eines Dosenöffners.
- `W2_SPHX_PIX_0440`: Sie hat recht. Das ist das Schlimmste daran.
- `W2_KRON_PIX_0030_2`: Es ist das nutzloseste Material der Welt. Ich will es trotzdem haben. Das ist Gold.
- `W2_BUER_MAX_0125`: Der Staub tanzt im Licht. Er hat hier mit Abstand das spannendste Leben von allen.
- `W2_BUER_MAX_0520`: Ein Startpass, eine Wachstafel mit Siegel. Ich bin jetzt offiziell Grieche und Sportler, beides zum ersten Mal.
- `W2_TAG1_MAX_0050`: Die Sandalen ziehen nach vorn. Zum ersten Mal in meinem Leben will irgendwas an mir nach vorn.
- `W2_GRAB_PIX_0200_2`: Das ist das Traurigste, was ich je gesehen habe.
- `W2_FINA_PIX_0090_2`: Das ist die mutigste Tat deines bisherigen Lebens, und sie war ein Versehen. Ich finde, das passt zu dir.
- `W2_RING_PIX_0200_2`: Es war der schönste Traum seit dem mit dem Lachs, und der war wirklich außergewöhnlich.
- `W2_RING_PIX_0290_2`: Ich habe nichts hinzuzufügen. Das ist mir noch nie passiert.
- `W2_INV_PIX_0080`: Ein Krokodil, das sich vor mir verneigt. Das ist das erste vernünftige Reptil, das ich kenne.
- `W2_PARA_RAM_0270_2`: Ich habe mich entschieden. Zum ersten Mal. Es fühlt sich … gut an. Glaube ich.

**Superlativ, gleich nach/seit [Futter] (Pixel)** (2)

- `W2_KUCH_PIX_0390_2`: Es ist das schönste Geräusch der Welt, gleich nach dem Geräusch eines Dosenöffners.
- `W2_RING_PIX_0200_2`: Es war der schönste Traum seit dem mit dem Lachs, und der war wirklich außergewöhnlich.

**…, und zwar [Nachtrag]** (21)

- `W2_NIL_PIX_0020`: Ich bin auf dem Kopf gelandet, und zwar auf deinem. Ich danke dir, er war weicher, als ich befürchtet hatte.
- `W2_NIL_PIX_0225`: Früher hat man den Leuten für den Fährmann eine Münze unter die Zunge gelegt, und zwar meistens, wenn sie tot waren.
- `W2_NIL_FAE_0280`: Der Fluss nimmt keine Kaugummis. Der Fluss nimmt Münzen, seit viertausend Jahren, und zwar ohne Preiserhöhung.
- `W2_NIL_MAX_0610`: Jemand ist hier mit der Hand durchs Korn gelaufen, und zwar sehr bedeutungsvoll.
- `W2_NIL_PIX_1070`: Ich sitze seit zwei Welten Modell, und zwar ohne jede Gage.
- `W2_HAFS_MAX_0030`: Fischernetze. Da drin zappelt etwas mit Armen, und zwar mit eindeutig zu vielen Armen.
- `W2_THRO_PIX_0125_2`: Ich hätte beide vom Tisch geschoben. Problem gelöst, und zwar mit Eleganz.
- `W2_HIER_SCH_0110`: Überleg schnell. Der Pharao überlegt nämlich auch, und zwar seit elf Jahren.
- `W2_DUEL_PIX_0320_2`: Mit einer Ausnahme, und zwar Thunfisch. Thunfisch ist immer eine Ausnahme.
- `W2_DUEL_MAX_0360`: Pixel auf den Hofkater werfen? Dann gibt's Fell, und zwar überall. Lieber erst reden lassen.
- `W2_KUCH_PIX_0050_2`: Merk dir das fürs Notizbuch. Und sobald es drinsteht, schreibst du es gleich noch einmal hin, und zwar größer.
- `W2_KUCH_PIX_0095`: Knoblauch. Den rieche ich drei Räume weit, und zwar gegen den Wind.
- `W2_KUCH_MAX_0470`: Den rohen Fladen abgeben? Damit würde sie mich bewerfen, und zwar zu Recht.
- `W2_WERK_MAX_0115`: Die Striche am Becher sind ungleich. Archimedes hat ihn wohl im Kopf geeicht, und zwar beim Baden.
- `W2_BUER_MAX_0410`: Die Socke. Sie sortiert alles, und zwar sofort.
- `W2_TRAI_PIX_0180`: Ich erzähle es allen. Und zwar zuerst dem Krokodil, weil es so schön zuhört.
- `W2_AGOR_MAX_0150`: Eine Touristin mit riesiger Sonnenbrille und Souvenir-Amphore. Sie guckt, als hätte sie das alles schon gesehen, und zwar zweimal.
- `W2_SAND_PIX_0220`: Du kannst nicht gewinnen. Ich kenne das gut, und zwar von mir.
- `W2_SAND_MAX_0360`: Ein Feigenkern. Ich bin zu weit gefahren, und zwar in die falsche Richtung. Der Baum ist jetzt bloß noch ein Gedanke.
- `W2_STAD_MAX_0120`: Ein Mann mit Helm, Trainingsanzug und Trillerpfeife. Er brüllt, und zwar ohne erkennbaren Grund. Einfach so vor sich hin.
- `W2_INV_PIX_0110_2`: Ich verdränge stattdessen ihn, und zwar jetzt sofort. Aus meiner Nähe.

**Ein-Wort-Satz als Schluss (Noch. Fast. Leider. Glaub ich. Nass.)** (27)

- `W2_NIL_MAX_0010`: Sand. Im Schuh, im Hoodie und, wie ich gerade merke, auch im Ladeanschluss. Super.
- `W2_HIER_MAX_0250`: Mann, Katze, Pharao, Ohr: „Diener der Katze bittet den Pharao um Gehör.“ Das stimmt sogar. Leider.
- `W2_DUEL_RAM_0270`: Ein Wunder! Oder ein Unfall! Oder … nein. Ein Wunder. Ich habe mich entschieden. Fast.
- `W2_DUEL_NAR_0280_2`: Der Hofkater zählt nach. Dreimal.
- `W2_DUEL_MAX_0340`: Ein Handy ist hier kein Wunder, sondern ein Zauberstein mit drei Prozent. Das zählt noch nicht mal als Taschenlampe. Noch nicht.
- `W2_AUDI_RAM_0070`: Du gewinnst für Ägypten, mein Volk jubelt, und ich gebe dir den Sack. Vielleicht. Nein. Ganz sicher. Vermutlich.
- `W2_AUDI_RAM_0330`: Geh. Oder bleib. Geh. Ich meine es ernst. Vermutlich.
- `W2_SPHX_MAX_0060`: Fußspuren im Sand. Jemand ist hergekommen, hat sich das Gesicht angeguckt und ist gegangen. Rückwärts.
- `W2_SPHX_MAX_0100`: Die Nase ist noch dran. Noch.
- `W2_SPHX_MAX_0620`: Danke. Glaub ich.
- `W2_SPHX_SPH_0360`: Ein Kugelschreiber klebt nicht unter dem Tisch. Er liegt darunter. Immer.
- `W2_TRAI_NAR_0090`: Der Hebel schnellt hoch. Max fliegt in einem sauberen Bogen und landet auf den Füßen. Fast.
- `W2_BUER_NAR_0500_2`: Dann Max' Formular. Dreimal.
- `W2_AGOR_MAX_0160`: Ein Straßenmusiker mit Lyra und Hut. Im Hut liegt eine Olive. Angebissen.
- `W2_AGOR_MAX_0270`: Archimedes lebt aber. Er steht in Syrakus in seiner Werkstatt. Nass.
- `W2_SAND_MAX_0240`: Ein Holzschild: „Ich bin nicht der Messias.“ Und auf der Rückseite steht: „Doch.“ Brian hatte mal Humor. Irgendwann.
- `W2_STAD_MAX_0070`: Ein weißer Glockenturm, weit hinten, kerzengerade. Noch.
- `W2_STAD_MAX_0275`: Der Hebel wirft einen Schatten bis zur Tribüne, und Archimedes steht daneben und guckt stolz. Zu Recht.
- `W2_TAG1_MAX_0130`: Letzter, hinter der Schildkröte. Aber ich bin im Ziel, und das zählt. Sagt Ramses. Hoffentlich.
- `W2_HEBL_MAX_0240`: Ich bin im Fluss gelandet und komplett nass. Der Fährmann hat gewinkt. Glaub ich.
- `W2_HEBL_NAR_0300_3`: Auf den Füßen. Fast.
- `W2_PARA_RAM_0270_2`: Ich habe mich entschieden. Zum ersten Mal. Es fühlt sich … gut an. Glaube ich.
- `W2_INV_MAX_0425`: Riecht wie eine Pommesbude um Mitternacht. Unverwechselbar. Leider.
- `W2_INV_PIX_0485`: Der Käfer wohnt jetzt bei dir. Ich habe ihn nicht gefressen. Noch nicht.
- `W2_HINT_PIX_0332`: Gib das Rundschreiben oder das Empfehlungsschreiben der Sphinx am Schalter ab. Dann gibt es den Startpass. Und Hermes. Leider.
- `W2_HINT_PIX_0530_2`: Was mehr Wasser verdrängt, ist kein reines Gold. Erzähl das ruhig Archimedes, auf die Gefahr hin, dass er sofort wieder losrennt. Nackt.
- `W2_HINT_PIX_0632_2`: Gepflücktes altert nicht mehr. Gib die Feigen den Wedlern im Thronsaal. Nicht mir. Leider.

**Vorausdeutung „Noch.“ / „Noch nicht.“** (5)

- `W2_DUEL_MAX_0340`: Ein Handy ist hier kein Wunder, sondern ein Zauberstein mit drei Prozent. Das zählt noch nicht mal als Taschenlampe. Noch nicht.
- `W2_SPHX_MAX_0100`: Die Nase ist noch dran. Noch.
- `W2_STAD_MAX_0070`: Ein weißer Glockenturm, weit hinten, kerzengerade. Noch.
- `W2_STAD_MAX_0075`: Der Turm steht kerzengerade. Noch. Berühmt wird er später, aus den falschen Gründen.
- `W2_INV_PIX_0485`: Der Käfer wohnt jetzt bei dir. Ich habe ihn nicht gefressen. Noch nicht.

**[Handlung]? Dann [Folge]. (Fehlversuch)** (17)

- `W2_HIER_MAX_0300`: Pixel auf die Tafel legen? Dann lautet die Botschaft einfach nur „Katze“. Vielleicht würde das sogar reichen.
- `W2_DUEL_MAX_0360`: Pixel auf den Hofkater werfen? Dann gibt's Fell, und zwar überall. Lieber erst reden lassen.
- `W2_AUDI_MAX_0340`: Ramses den Kugelschreiber zeigen? Dann muss er sich zwischen Kuli und Binse entscheiden, und das überlebt er nicht.
- `W2_KUCH_MAX_0460`: Den Traubensaft in den Ofen stellen? Dann hab ich heißen Traubensaft, und Opa nennt das Punsch.
- `W2_KRON_MAX_0190`: Die Krone auf Pixel? Dann nimmt er sie nie wieder ab.
- `W2_KRON_MAX_0210`: Pixel in die Badewanne? Dann weiß ich, wie viel Wasser ein Kater verdrängt, und wie viel Blut ich verliere.
- `W2_KRON_MAX_0260`: Nur den Barren auf die Waage? Dann wiegt er einen Barren, genau einen. Bringt nichts.
- `W2_KRON_MAX_0270`: Den Spiegel ins Wasser? Dann hab ich einen nassen Spiegel. Und Archimedes eine neue Idee.
- `W2_BUER_MAX_0570`: Ein leeres Formular abgeben? Dann bin ich der Erste, der das Amt mit gar nichts überfordert. Nein, der Zweite. Der Bart war schneller.
- `W2_AGOR_MAX_0540`: Die Dose in die Tonne werfen? Dann hab ich eine Tonne mit Dose und einen Philosophen mit Beule.
- `W2_AGOR_MAX_0580`: Cicero einen Kaugummi geben? Dann redet er mit vollem Mund. Das wär tatsächlich leiser, aber nein.
- `W2_AGOR_MAX_0590`: Dem Musiker die Dose hinstellen? Dann singt er da rein, und am Ende ist die Dose weich.
- `W2_SAND_MAX_0380`: Den ganzen Baum abgeben? Dann wedeln die damit. Das wär auch Wind, aber nicht der richtige.
- `W2_SAND_MAX_0390`: Den Setzling hier einpflanzen? Dann steht hier in hundert Jahren ein Baum. Ich hab keine hundert Jahre, ich hab eine Fähre.
- `W2_GRAB_MAX_0250`: Den Entwurf auf den Sockel legen? Dann hat Cicero ein Grab aus Papier, und er würde es finden und vorlesen.
- `W2_WERK_HIE_0500`: Eine falsche Krone tragen? Dann bin ich ein falscher König.
- `W2_PARA_HER_0070`: Die Einladungen nach den Gästen? Dann lade ich Leute ein, die schon da sind. Das ist sogar für mich zu spät.

**Aufschrift, und darunter / dann nichts** (5)

- `W2_THRO_MAX_0175`: Auf der Tontafel steht „Wichtig“, und darunter steht nichts.
- `W2_SPHX_MAX_0040`: Zerknüllte Papyri. Auf allen steht „Was hat vier Beine und …“, und dann kommt nichts mehr.
- `W2_SPHX_MAX_0050`: Ein Notizblock mit einem einzigen Wort: „Rätsel“. Darunter ein Strich und darunter nichts.
- `W2_BUER_MAX_0075`: Auf einer steht „Rückgängig“, und sonst ist sie leer. Da hat es wohl jemand benutzt.
- `W2_INV_MAX_0495`: Oben steht „Antrag auf“, und dann nichts. Ich könnte alles beantragen. In Gedanken beantrage ich einen Mittagsschlaf.

**Endlich ein X, das …** (6)

- `W2_NIL_PIX_0215`: Ein Boot mit eingebautem Krokodil. Endlich ein Verkehrsmittel, das versteht, dass man Respekt auch mit Zähnen ausdrücken kann.
- `W2_FAHR_MAX_0190`: Die gepflückten Feigen bleiben einfach Feigen, der Fluss ignoriert sie. Endlich mal was, das nicht abläuft.
- `W2_THRO_PIX_0290_2`: Endlich eine Sprache, die verstanden hat, worauf es im Leben ankommt.
- `W2_HIER_PIX_0160`: Endlich eine korrekte Botschaft. Lass sie bitte genau so, sie ist vollkommen.
- `W2_AGOR_PHI_0490`: Eine Katze! Endlich jemand, der nichts will und nichts tut! Komm rein. Ich zeig dir, wie man Menschen beleidigt. Lektion eins: Augenkontakt.
- `W2_HEBL_ARC_0190`: Der Kater! Endlich ein Gewicht mit Charakter. So schwer wie ein voller Umzugskarton. Genau richtig.

**Das nennt man X / Bei uns nennt man das X** (10)

- `W2_AUDI_PIX_0400`: Großzügig werten. Bei uns zu Hause nennt man so etwas Bestechung. Mit Krone klingt es bloß vornehmer.
- `W2_AUDI_RAM_0410`: Bei uns nennt man das Gnade. Bestechung wäre es nur, wenn ich etwas davon hätte. Habe ich etwas davon? Ich überlege noch.
- `W2_KUCH_PIX_0320_3`: Dann in den Ofen damit, bis es knackt. Das nennt man Kruste, und Kruste nennt man Kunst.
- `W2_KUCH_MAX_0460`: Den Traubensaft in den Ofen stellen? Dann hab ich heißen Traubensaft, und Opa nennt das Punsch.
- `W2_BUER_PIX_0640_2`: Das nennt man Veranlagung. Man hat sie, oder man hat Olivenöl.
- `W2_AGOR_MAX_0010`: Ein ganzer Platz voller Leute, die gleichzeitig reden und nicht zuhören. Bei uns in der Schule nennt man das Gruppenarbeit.
- `W2_STAD_MAX_0010`: Ein Stadion. Hier schwitzen Leute mit Absicht. Und nennen das Freizeit.
- `W2_DISK_PIX_0290_2`: Das nennt man Instinkt. Falschen Instinkt, zugegeben, aber Instinkt.
- `W2_INV_MAX_0380`: Dattel-Zwiebel-Fladen mit Kruste. Er knackt, wenn ich ihn anfasse. Pixel nennt das Kunst, ich nenn es Mittagessen.
- `W2_ZURU_PIX_0080_2`: Ich nenne das einen Gleichstand.

**Bei uns … (Vergleich mit zu Hause)** (6)

- `W2_THRO_MAX_0350`: Fackeln und Sonnenstrahlen gleichzeitig. Bei uns heißt das Stimmungsbeleuchtung und kostet extra.
- `W2_AUDI_PIX_0400`: Großzügig werten. Bei uns zu Hause nennt man so etwas Bestechung. Mit Krone klingt es bloß vornehmer.
- `W2_AUDI_RAM_0410`: Bei uns nennt man das Gnade. Bestechung wäre es nur, wenn ich etwas davon hätte. Habe ich etwas davon? Ich überlege noch.
- `W2_KUCH_MAX_0490`: Bei uns gibt es Pizza Hawaii. Da trifft Italien auf Ananas, und seitdem streiten sich alle darüber.
- `W2_BUER_PIX_0680`: Bei uns zu Hause ist oben meistens der Kühlschrank. Ich sitze dort gern und erlasse Bestimmungen.
- `W2_AGOR_MAX_0010`: Ein ganzer Platz voller Leute, die gleichzeitig reden und nicht zuhören. Bei uns in der Schule nennt man das Gruppenarbeit.

**X, also Y (Benennen mit Übersetzung)** (6)

- `W2_NIL_MAX_0670`: Schilf. Daraus machen sie hier Papyrus, also Papier, bevor es Papier gab. Opa hätte Tränen in den Augen.
- `W2_WERK_MAX_0110`: Ein Tonbecher mit Strichen, also ein Messbecher. Opa hat auch so einen und misst damit Kaffee und Schrauben.
- `W2_WERK_MAX_0140`: Ein großer Tonkrug mit saurem Gesicht drauf. Riecht nach Pommesbude, also nach uraltem Essig.
- `W2_WERK_ARC_0190`: Die Orgel? Die spielt den Olympischen Boten, also die Nachrichten. Hör zu.
- `W2_WERK_MAX_0230`: Ein Bauplan für eine Maschine mit Kessel und Kolben, also eine Dampfmaschine. Er ist zweitausend Jahre zu früh dran.
- `W2_HINT_PIX_0420`: Sie kocht Fusionsküche, also etwas, das es hier nicht gibt. Und du hast Dinge, die es hier nicht gibt.

**Behauptung. Also, [Berichtigung]. (Selbstkorrektur)** (17)

- `W2_HIER_PIX_0270_2`: In Gold, auf dem Rücken, damit es jeder lesen kann, der hinter dir hergeht. Also ich.
- `W2_HIER_SCH_0280`: Der Pharao hat gelesen. Also, ich hab gelesen, und er hat genickt. Er empfängt euch, sobald der Kater euch durchlässt. Viel Glück.
- `W2_AUDI_PIX_0250_2`: Also in deinem. Also in meinem, das du für mich führst.
- `W2_SPHX_SPH_0310`: Ein Kaugummi ist rosa. Du hast rosa gesagt. Also, du hast nicht rosa gesagt, aber ich weiß es trotzdem.
- `W2_WERK_MAX_0240`: Hätte er das patentiert, wär er heute reich. Also tot, aber reich.
- `W2_WERK_ARC_0420_3`: Lass ihn ordentlich meißeln. Ich schaue dann zu. Von oben. Also, von hier.
- `W2_WERK_ARC_0440`: Stör meine Kreise nicht! Also, ich hab gerade keine Kreise. Aber trotzdem.
- `W2_KRON_HIE_0170`: Gefälscht. Gut. Also, nicht gut. Aber gut zu wissen. Der Goldschmied bekommt Besuch.
- `W2_TRAI_ARC_0160`: Perfekt! Also: gut. Also: brauchbar. Der Hebel kommt mit nach Olympia, und du bist mein Schüler.
- `W2_SAND_MAX_0010`: Da oben hängt eine Sandale. Meine. Also, die von Hermes. Auf dem Adler. Und der Adler sieht nicht glücklich aus.
- `W2_HEBL_ARC_0310`: HEUREKA! Also: Gut gemacht. Das sage ich sonst nur zu mir selbst.
- `W2_GRAB_STM_0020`: Kugel im Zylinder. Schön, sauber, zwei Drittel steht hier. Das hauen wir. Komm in einer Stunde wieder. Also: jetzt. Wir sind schnell.
- `W2_GRAB_MAX_0130`: Ein leerer Steinsockel auf einer Lichtung. Da fehlt eindeutig jemand drauf. Also, sein Stein.
- `W2_PARA_CIC_0100`: Eine Rede vor vollen Rängen. Kurz. Ich verspreche es: kurz. Also, kürzer.
- `W2_PARA_RAM_0180`: Wein! Echter Wein! Also … er riecht ein bisschen nach Werkstatt. Egal. Wein!
- `W2_PARA_RAM_0270`: Mein Volk jubelt. Mir! Also dem Kater. Also dir. Egal. Hier ist der Goldene Sack Pharaonenkorn.
- `W2_INV_PIX_0150_2`: Also, nach Tinte. Nur nach Tinte. Ganz sicher. Meine Nase irrt sich nie bei solchen Dingen.

**Also: / Heißt: als Schlussfolgerung mit Doppelpunkt** (3)

- `W2_KRON_MAX_0110_2`: Heißt: gefälscht.
- `W2_KRON_MAX_0160`: Also: gefälscht, das steht fest. Kann ich jetzt endlich trainieren?
- `W2_ABS_NEB_0120`: Wenn du nicht kochst, stehst du im Weg. Und du kochst nicht. Also: weg.

**Pixels Ankündigung mit Doppelpunkt (Ich stelle fest: …)** (4)

- `W2_HAFS_PIX_0065_2`: Ich sage nur: Möglichkeiten. Ich sage nicht, dass ich sie schon alle ausprobiert habe.
- `W2_DUEL_PIX_0320`: Ich möchte etwas festhalten: Ab heute kein Dosenfutter mehr. Götter essen frisch.
- `W2_AGOR_PIX_0125_2`: Ich stelle hiermit fest: Kultur wird maßlos überschätzt.
- `W2_HINT_PIX_0720_2`: Und ganz unter uns: Meine Nase lügt bei Fisch. Einer riecht nach Fisch.

**Nehmen: Ich nehm X mit. Falls …** (2)

- `W2_THRO_MAX_0330`: Ich nehm den Teller mit. Falls irgendwer Gold in Scheibenform braucht.
- `W2_KUCH_MAX_0110`: Ich nehm den Saft mit. Falls jemand Durst hat. Oder in ein paar Jahrhunderten Wein braucht.

**Ich hätte nicht gedacht / wusste nicht, dass das geht** (2)

- `W2_NIL_MAX_1005`: Opas Handschrift ist auf Papyrus noch schlechter als auf Papier. Ich hätte ehrlich nicht gedacht, dass das geht.
- `W2_AGOR_MAX_0520`: Ein Kater kommt aus einer Tonne und ist noch arroganter als vorher. Ich wusste nicht, dass das überhaupt geht.

**Hermes: Flügel und (trotzdem) zu spät** (3)

- `W2_BUER_PIX_0360`: Der Mann hat geflügelte Schuhe und ist trotzdem immer zu spät.
- `W2_PARA_MAX_0058`: Hermes. Flügel an den Schuhen und trotzdem immer zu spät.
- `W2_INV_PIX_0140`: Flügel an den Füßen, und der Brief kommt am Donnerstag.

**Zuruf: X tut etwas, du nicht** (6)

- `W2_ZURU_PIX_0010`: Der Fluss fließt, der Sand rieselt, und du stehst.
- `W2_ZURU_PIX_0020`: Das Krokodil hat sich eben vor mir verneigt. Vor dir nicht. Es hält dich für Treibgut.
- `W2_ZURU_PIX_0030`: Der Pharao hat sich in der Zeit, in der du hier herumstehst, für gar nichts entschieden.
- `W2_ZURU_PIX_0050`: Die Sphinx denkt nach, und du denkst nach. Einer von euch beiden ist aus Stein.
- `W2_ZURU_PIX_0080`: Cicero hat seit deiner Ankunft nicht aufgehört zu reden. Du hast seit deiner Ankunft nicht angefangen.
- `W2_ZURU_PIX_0090`: Die Schildkröte ist gerade einmal ums ganze Stadion gelaufen.

**Abschied: Ich habe alles gesagt** (8)

- `W2_ABS_STM_0030`: Ich hab alles gesagt. Jetzt red ich nur noch mit dem Stein, der widerspricht wenigstens nicht.
- `W2_ABS_HER_0050`: Keine Zeit, keine Zeit! Ich hab dir alles gesagt! Glaub ich! Wo war ich? Egal! Weiter!
- `W2_ABS_NEB_0110`: Ich hab dir alles erzählt, was in einen Topf passt. Jetzt raus aus meiner Küche, bevor du anbrennst.
- `W2_ABS_SPH_0140`: Ich habe dir alles gesagt. In Rätselform wäre es länger. Sei froh.
- `W2_ABS_HIE_0170`: Ich habe alles gesagt, was ein König sagen muss. Jetzt warte ich. Das kann ich königlich gut.
- `W2_ABS_CIC_0200`: Ich habe alles gesagt, und das dreimal. Für heute ist die Rede beendet. Geh.
- `W2_ABS_BE1_0230`: Nummer ziehen, warten, wiederkommen. Das war alles, was ich sagen darf, und ich hab's gesagt.
- `W2_ABS_LEO_0270`: ICH HAB ALLES GESAGT! JETZT WIRD TRAINIERT! NICHT GEREDET!

### Cluster: alle Schlüssel mit Wortlaut

**STOL: Sanduhr und Tafel: drei Ansehen-Zeilen hintereinander enden auf ein Urteil** (3)

- `W2_STOL_MAX_0045`: Der Sand läuft hier gemütlicher. Griechischer Sand hat offenbar keine Termine.
- `W2_STOL_MAX_0050`: Dieselbe Tafel wie in Ägypten, mit denselben drei Zeilen. Der Fluss wiederholt sich gern.
- `W2_STOL_MAX_0055_2`: Schneller als du.“ Typisch Götter.

**FAHR: dreimal „Zurückspulen“ als Erklärung** (3)

- `W2_FAHR_MAX_0060`: Die Sanduhr läuft rückwärts. Wir spulen gerade zurück, und außer dem Sand merkt das keiner.
- `W2_FAHR_MAX_0120`: Der Essig wird wieder Wein. Zurückspulen funktioniert also auch bei Getränken, gut zu wissen.
- `W2_FAHR_MAX_0230`: Der Grabstein wird wieder glatter, die Risse gehen zu, das Moos verschwindet. Zurückspulen geht auch bei Stein.

**THRO: Pharaonenteller: Max und Pixel sagen nacheinander „Napf“, beide mit „Das ist …“** (2)

- `W2_THRO_MAX_0320`: Ein goldener Teller neben dem Thron, leer. Das ist quasi ein Napf für Götter.
- `W2_THRO_PIX_0325`: Ein goldener Napf, und er ist leer. Das ist eine Einladung.

**THRO: zwei Zepter, keine Entscheidung: derselbe Witz von Max, von Pixel und noch einmal von Pixel** (3)

- `W2_THRO_MAX_0010`: Ein Thron, drei Stufen und ein Mann mit zwei Zeptern. Der kann sich nicht mal entscheiden, welche Hand er benutzt.
- `W2_THRO_PIX_0125`: Er hat zwei Zepter und weiß nicht, welches er halten soll.
- `W2_INV_PIX_0070`: Ein Pharao mit zwei Zeptern, der sich nicht entscheiden kann. Ich habe vier Pfoten und entscheide trotzdem schneller.

**HIER: Bildtafel: Vergleich mit „im Grunde“, danach Erklärsatz mit „offenbar“** (2)

- `W2_HIER_MAX_0030`: Eine Tafel mit Kacheln: Auge, Vogel, Krokodil, Brot, Katze, Sonne und so weiter. Das ist im Grunde ein Emoji-Menü aus Stein.
- `W2_HIER_MAX_0035`: Ich such die Kachel mit dem Daumen hoch. Gibt's nicht. Die Antike hatte offenbar keine Likes.

**SPHX: Papyri und Notizblock: dreimal „… und dann nichts“** (3)

- `W2_SPHX_MAX_0040`: Zerknüllte Papyri. Auf allen steht „Was hat vier Beine und …“, und dann kommt nichts mehr.
- `W2_SPHX_MAX_0045`: Ich hab einen glattgestrichen. „Was hat …“ Da hat sie aufgegeben, bevor das Rätsel überhaupt angefangen hat.
- `W2_SPHX_MAX_0050`: Ein Notizblock mit einem einzigen Wort: „Rätsel“. Darunter ein Strich und darunter nichts.

**SPHX: Nase: zwei Vorausdeutungen nacheinander** (2)

- `W2_SPHX_MAX_0100`: Die Nase ist noch dran. Noch.
- `W2_SPHX_MAX_0105`: Eine Nase, so groß wie ein Bus. Ich hab das Gefühl, die hält nicht mehr lange, weil irgendwer immer mit was Schwerem vorbeikommt.

**WERK: dreimal „X, also Y“ beim Benennen, am Krug gleich danach der Urteilssatz** (4)

- `W2_WERK_MAX_0110`: Ein Tonbecher mit Strichen, also ein Messbecher. Opa hat auch so einen und misst damit Kaffee und Schrauben.
- `W2_WERK_MAX_0140`: Ein großer Tonkrug mit saurem Gesicht drauf. Riecht nach Pommesbude, also nach uraltem Essig.
- `W2_WERK_MAX_0145`: Der Krug guckt sauer, und der Inhalt ist es auch. Die zwei passen gut zusammen.
- `W2_WERK_MAX_0230`: Ein Bauplan für eine Maschine mit Kessel und Kolben, also eine Dampfmaschine. Er ist zweitausend Jahre zu früh dran.

**WERK: Waage: zweimal Gleichgewicht, zweites Mal mit angehängtem Urteil** (2)

- `W2_WERK_MAX_0090`: Eine Waage mit zwei Schalen. In der einen liegt Staub. Sie ist trotzdem im Gleichgewicht.
- `W2_WERK_MAX_0095`: Beide Schalen leer, beide gleich hoch. Die Waage ist zufrieden, und das ist ziemlich selten.

**KRON: Fehlversuche: alle sieben mit Frage vorn, vier davon „X? Dann …“** (7)

- `W2_KRON_MAX_0180`: Die Krone aufsetzen? Hieron würde mich köpfen lassen. Mit der Krone.
- `W2_KRON_MAX_0190`: Die Krone auf Pixel? Dann nimmt er sie nie wieder ab.
- `W2_KRON_MAX_0210`: Pixel in die Badewanne? Dann weiß ich, wie viel Wasser ein Kater verdrängt, und wie viel Blut ich verliere.
- `W2_KRON_MAX_0230`: Die Dose in die Wanne? Sie schwimmt, weil sie leer ist. Das wusste ich auch ohne Wanne.
- `W2_KRON_MAX_0240`: Die Waage dem König geben? Er weiß doch, was die Waage sagt. Genau deshalb steht er ja so da.
- `W2_KRON_MAX_0260`: Nur den Barren auf die Waage? Dann wiegt er einen Barren, genau einen. Bringt nichts.
- `W2_KRON_MAX_0270`: Den Spiegel ins Wasser? Dann hab ich einen nassen Spiegel. Und Archimedes eine neue Idee.

**BUER: Formularberg und Wachstafeln: drei Schlusssätze, die bilanzieren oder erklären** (3)

- `W2_BUER_MAX_0055`: Ganz unten liegt ein Antrag auf einen Antrag, und daneben einer für ein Formular, das es gar nicht gibt. Erledigt ist hier nichts.
- `W2_BUER_MAX_0060`: Ein leeres Formular, ganz unten im Stapel. Das ist das einzige, das noch keiner ausgefüllt hat.
- `W2_BUER_MAX_0075`: Auf einer steht „Rückgängig“, und sonst ist sie leer. Da hat es wohl jemand benutzt.

**AGOR: Sonnenhut in vier Zeilen, am Rednerpult zweimal dieselbe Pointe** (4)

- `W2_AGOR_MAX_0080`: Ein Rednerpult. Da steht einer drauf und redet seit Stunden. Die Leute davor haben Sonnenhüte, die wussten also, was kommt.
- `W2_AGOR_MAX_0085`: Er redet immer noch. Die Sonnenhüte haben sich echt gelohnt.
- `W2_AGOR_MAX_0120`: Griechen und Touristen in roten Togen mit Sonnenhüten. Die Touristen zeigen auf alles, die Griechen zeigen auf die Touristen.
- `W2_AGOR_MAX_0130`: Ein Tourist mit Sonnenhut, Sandalen und weißen Socken. Manche Dinge ändern sich in zweitausend Jahren einfach nicht.

**STAD: Glockenturm: zweimal „kerzengerade. Noch.“** (2)

- `W2_STAD_MAX_0070`: Ein weißer Glockenturm, weit hinten, kerzengerade. Noch.
- `W2_STAD_MAX_0075`: Der Turm steht kerzengerade. Noch. Berühmt wird er später, aus den falschen Gründen.

**PARA: Hermes-Witz zum dritten Mal, diesmal von Max** (3)

- `W2_BUER_PIX_0360`: Der Mann hat geflügelte Schuhe und ist trotzdem immer zu spät.
- `W2_INV_PIX_0140`: Flügel an den Füßen, und der Brief kommt am Donnerstag.
- `W2_PARA_MAX_0058`: Hermes. Flügel an den Schuhen und trotzdem immer zu spät.

**INV: Rundschreiben und Empfehlung: drei Urteilsschlüsse** (3)

- `W2_INV_MAX_0505`: Passierschein Vier-Strich-Ypsilon. Den gibt es nicht, aber ich hab ihn trotzdem vorgeschrieben. So funktioniert Verwaltung.
- `W2_INV_MAX_0510`: Das Rundschreiben in Tintenfisch-Tinte. Es riecht nach Meer und Amtsstube, und das ist eine gefährliche Mischung.
- `W2_INV_MAX_0530`: Ein Empfehlungsschreiben der Sphinx, in Rätselform. Ich versteh es nicht, und genau das ist vermutlich der Sinn.

**INV: Grabstein: Foto-Vergleich und Aufzählung der Fährzeilen noch einmal** (4)

- `W2_FAHR_MAX_0200`: Der Grabstein wird grau, ungefähr so wie ein Foto, das zu lange im Fenster gelegen hat.
- `W2_INV_MAX_0470`: Der Grabstein ist grau geworden, so grau wie ein Foto am Kühlschrank, das keiner mehr anguckt.
- `W2_FAHR_MAX_0210`: Risse, Moos und ein kleiner Käfer. In zwei Minuten sind auf dem Stein hundert Jahre Geschichte passiert.
- `W2_INV_MAX_0480`: Risse, Moos und ein Käfer. Ich trage hundert Jahre Geschichte in der Tasche, und die sind ziemlich schwer.

**INV: Küche und Tasche: „Fehler“ am Dattelfladen, „dieselbe Idee“ am Rundschreiben** (4)

- `W2_KUCH_MAX_0360`: Brot mit Datteln. Das sieht aus wie ein Fehler, den jemand mit voller Absicht gemacht hat.
- `W2_INV_MAX_0360`: Ein Fladen mit Datteln drauf. Halb Pizza, halb Kuchen und ganz eindeutig ein Fehler.
- `W2_BUER_MAX_0430`: „Rundschreiben: Startpass nur gegen Passierschein Vier-Strich-Ypsilon.“ Jemand hatte vor mir dieselbe Idee und dann wohl keinen Mut mehr.
- `W2_INV_MAX_0520`: Ein Rundschreiben aus dem Formularberg. Jemand hatte dieselbe Idee wie ich und hat es dann nur nie abgegeben.
