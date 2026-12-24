# Humanizer-Prüfung Welt 1 (Regeln der RAG-Pipeline 2.0)

Stand: 23. Dezember 2026. Geprüft: alle 1484 Zeilen mit Schlüssel `W1_` in `game/lokalisierung/texte.csv`, deutsch und englisch, jede Zeile gelesen. Maßstab: `HUMANIZER_RULE.md` (deutsch und englisch) und der Musterkatalog aus `agents.py` der RAG-Pipeline 2.0, kein anderer Katalog. Skript: `docs/review/2026-12-23/werkzeuge/hz_w1.py` (Zählungen, Katalog, Prüfung von Schlüssel und Wortlaut aller Befunde gegen die CSV, Prüfung der Vorschläge auf Länge und Muster). Am Spiel wurde nichts geändert.

Übertragung der Regeln wie in `hz-w4.md`: „Absatz“ ist eine Zeile mit ihren Blasen, im weiteren Sinn die Zeilen einer Figur am selben Gegenstand oder in derselben Szene. Regeln 1 bis 4 zählen ab einem Treffer, Regeln 5 bis 10 erst als Häufung. Nicht übertragbar und deshalb nicht bewertet: Belegpflicht und Zitatmarker (Teile von Regel 6, 7 und 11), das Verbot von Modalpartikeln und Ich-Perspektive, „Erfinde nichts“. Figurenstimmen („und zwar“, „offenbar“, Pixels Amtston, Waldemars Paragrafen, die Parolen der Goblins) sind kein Befund.

Stufen: **A** = ändern empfohlen, **B** = nur wenn die Zeile ohnehin neu aufgenommen wird, **C** = Muster vorhanden, Zeile kann bleiben.

## 1. Kurzfassung

Welt 1 deutsch: **gering**. Welt 1 englisch: **gering**. Am 21. November stand Welt 1 auf „gering bis mittel“. Der Abstand hat zwei Gründe: Die Textrunde vom 3. Dezember (AP-21) hat die 27 Funde von damals (R5-TX-15 bis 41) abgearbeitet, eine Zeile bleibt nach Entscheidung und eine Reservezeile ist noch offen. Außerdem zählen die Regeln der Pipeline Häufungen und werten Figurenwörter nicht als Signal.

Der Musterkatalog der Pipeline findet in 1484 Zeilen deutsch 1 und englisch 4 Treffer. Alle fünf sind Fehlalarme, keine Zeile erreicht die Schwelle von zwei Treffern. Gedankenstriche: 0. KI-Wörter aus Regel 5: 0. Die Übersetzung hat kein Füllwort hinzugefügt.

Was beim Lesen bleibt, ist wie in Welt 4 fast nur Regel 1: Max' Ansehen-Zeilen enden manchmal auf einen Satz, der den Witz davor erklärt oder bewertet („Da war lange keiner unten.“, „Sehr konsequent, muss man sagen.“). Solche Sätze stehen in 40 Zeilen. 3 davon würde ich ändern, 5 bei Gelegenheit, 32 sind einzeln harmlos. Dazu kommen eine unvertonte Erzählzeile mit Regie-Etikett (Regel 4), 18 Zeilen mit „kein X, das ist Y“ ohne Gegenbehauptung (Regel 3, alle Stufe C) und 4 Zeilen, in denen ein Bau oder eine Pointe hörbar ein zweites Mal kommt (Regel 10, Stufe B).

Zahlen: 70 Zeilen mit Befund, davon A 4, B 9, C 57. Vertont sind davon 3 mit Stufe A und 9 mit Stufe B; die vierte A-Zeile ist Erzähltext ohne Aufnahme.

Der dichteste Raum ist die Taverne (sieben Zweitzeilen mit Zettel oder Ritzung, zwei erklärende Schlüsse). Bergwerk und Inventar folgen. Ohne Befund der Stufen A und B: Ankunft, Schmiede, Wasserschloss, Zauberwald, Luftschloss, Smaugis Kammern, Figurenwechsel, Abschiede und Hinweise.

## 2. Befund je Raum

Katalog = `_AI_TELLS` mit `STIFF_STARTERS` (de) und `_AI_TELLS_EN` mit `STIFF_STARTERS_EN` (en), Schwelle `AI_TELL_THRESHOLD = 2` je Zeile mit Blasen. Keine Zeile erreicht die Schwelle. „Stark“ = Zeilen mit einem Muster nach Regel 1 bis 4; vor dem Schrägstrich Stufe A und B, dahinter Stufe C. Cluster = mehrere Signale am selben Gegenstand oder in derselben Szene (Liste in Abschnitt 3b). Alle Zahlen aus dem Skript.

| Raum | Zeilen gelesen | Katalog de / en | Stark A+B / C | Regel 10 | Cluster | Urteil |
| --- | --- | --- | --- | --- | --- | --- |
| Ankunft (`ANK`) | 34 | 1 / 0 | 0 / 1 | 0 | 0 | Kein Befund. Der Katalogtreffer ist ein Fehlalarm. |
| Dorfplatz (`DORF`) | 148 | 0 / 0 | 1 / 6 | 0 | 0 | Gering: eine Erzählzeile mit Regie-Etikett, sonst nur einzelne Vermerke. |
| Taverne (`TAV`) | 177 | 0 / 0 | 2 / 8 | 0 | 4 | Gering bis mittel: sieben Zweitzeilen mit Zettel oder Ritzung, an Kellertür und Pokal erklärt der Schluss den Witz, Pixel beteuert dreimal seine Nase oder sein Ohr. |
| Schmiede (`SCHM`) | 65 | 0 / 0 | 0 / 4 | 0 | 0 | Kein Befund, vier Vermerke. |
| Zauberstab-Laden (`STAB`) | 82 | 0 / 0 | 1 / 3 | 0 | 0 | Gering: ein Urteilssatz an der Socke. |
| Hoggelwarz (`HOGG`) | 121 | 0 / 1 | 1 / 4 | 0 | 0 | Gering: am Kessel erklärt der Schluss die Nudel. Der englische Katalogtreffer ist ein Fehlalarm. |
| Troll-Brücke (`BRUE`) | 135 | 0 / 0 | 0 / 3 | 1 | 0 | Gering: die Striche an der Brücke sind derselbe Gag wie die Striche am Tavernenbalken. Waldemars Kontraste und Paragrafen sind Figur. |
| Wasserschloss (`WASS`) | 30 | 0 / 0 | 0 / 3 | 0 | 0 | Kein Befund. |
| Zauberwald (`WALD`) | 93 | 0 / 0 | 0 / 6 | 1 | 1 | Gering: die Rosen-Pointe kommt zweimal, sonst Vermerke. |
| Luftschloss (`LUFT`) | 99 | 0 / 0 | 0 / 1 | 0 | 0 | Kein Befund. Weiter der stärkste Raum der Welt. |
| Goblin-Bergwerk (`BERG`) | 88 | 0 / 0 | 2 / 2 | 3 | 1 | Gering bis mittel: zwei Schlusssätze (Loren, schlafender Goblin), zweimal „streikt auch“, Grimmzahns Abschied ist baugleich mit Gollos. |
| Dunkler Turm (`TURM`) | 61 | 0 / 0 | 0 / 1 | 1 | 1 | Gering: dreimal „von beiden“, zwei davon am selben Besen. |
| Smaugis Kammern (`SMAU`) | 105 | 0 / 2 | 0 / 1 | 1 | 0 | Kein Befund. Beide englischen Katalogtreffer sind Fehlalarme. |
| Thronsaal (`THRO`) | 72 | 0 / 1 | 0 / 2 | 1 | 1 | Gering: Pixels Zuruf wiederholt einen Bau aus dem Luftschloss, vier Max-Zeilen hintereinander enden auf ein Urteil über den Lord. |
| Figurenwechsel (`WECH`) | 17 | 0 / 0 | 0 / 1 | 1 | 0 | Kein Befund, ein Zwilling („sagt er nicht“). |
| Inventar (`INV`) | 41 | 0 / 0 | 2 / 2 | 0 | 2 | Gering bis mittel für 41 Zeilen: zwei Schlusssätze (Bestellzettel, Krug), der Echo-Gag dreimal. |
| Abschiede (`ABS`) | 28 | 0 / 0 | 0 / 2 | 0 | 0 | Kein Befund. |
| Hinweise (`HINT`) | 88 | 0 / 0 | 0 / 2 | 0 | 0 | Kein Befund. Die Auskunft steht vorn, Stufe 3 nennt den Handgriff. |
| **Welt 1 gesamt** | **1484** | **1 / 4** | **9 / 52** | **9** | **10** | **gering** (de und en) |

Von den 1484 Zeilen sind 11 Erzähltext (`NAR`) ohne Aufnahme: Dorfplatz 3, Taverne 3, Hoggelwarz 2, Zauberwald 1, Luftschloss 1, Turm 1.

Katalogtreffer mit Wortlaut, alle fünf kein Befund:

- `W1_ANK_PIX_0240` (de) „… ist nicht meine Schuld, sondern die der Kneipe.“ trifft „nicht X, sondern Y“. Pixel antwortet auf Max' Vorwurf in `W1_ANK_MAX_0230` („Und warum gehst du dann als Erstes in die Kneipe?“). Jemand hat X behauptet.
- `W1_HOGG_ALW_0360` (en) „Hence the mood.“ trifft den steifen Satzanfang. Es ist die Übersetzung von „Daher die Laune.“ und Alwins Ton.
- `W1_SMAU_MAX_0150` (en) „It's not raining, but Smaugi looked up for a second.“, `W1_SMAU_MAX_0170` (en) „So I'm not a king, but I've known that since primary school.“, `W1_THRO_PIX_0145_2` (en) „It is not much, but for a Dark Lord it counts as diligence.“ treffen „not X, but Y“. Alle drei sind ein gewöhnliches „zwar nicht, aber“ wie im Deutschen.

Zeichen nach Regel 8 und 9 (gezählt): Gedankenstriche 0 je Sprache. Deutsch 123 Paare „…“, englisch 123 Paare gerader Anführungszeichen, keine Mischung. KI-Wörter aus Regel 5 (beide Regeldateien): 0; die Zählhilfe trifft einmal „beleuchtet das ganze Klassenzimmer“ (`W1_HOGG_NAR_0790`), das ist wörtlich gemeint. Zeilen über 140 Zeichen: 0 je Sprache.

## 3. Befunde

### 3a. Einzelbefunde mit Vorschlag (Stufe A und B)

Alle Vorschläge sind gegen die Regeln geprüft, auch per Skript (`VORSCHLAEGE`: Katalog 0, Zählhilfen 0, keine Blase über 140 Zeichen): kein neuer Erklär- oder Bilanzsatz, kein „kein X, sondern Y“, kein „Sogar“. Keine Zeile wird kürzer gemacht, um sie zu kürzen; wo ein Vorschlag kürzer ausfällt, fällt nur der Satz mit dem Muster weg. Englische Fassungen für Pixel ohne Kurzformen.

| Schlüssel | Stufe | Original | Regel | Was genau | Vorschlag de | Vorschlag en | Neuaufnahme | Pointe verloren? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `W1_TAV_MAX_0165` | A | Auf der Schwelle liegt Staub, und darin ist kein einziger Fußabdruck. Da war lange keiner unten. | 1 | Der Schluss sagt, was der Staub schon gezeigt hat, und wiederholt die erste Zeile an der Tür (`W1_TAV_MAX_0160` „Humbert geht nur runter, wenn es wirklich sein muss“). | Auf der Schwelle liegt Staub, und darin ist kein einziger Fußabdruck. Nur eine Spinnenspur, und die kehrt auf halbem Weg um. | There's dust on the threshold, and not a single footprint in it. Just a spider's trail, and it turns back halfway. | de, en | nein |
| `W1_HOGG_MAX_0135` | A | Ich hab reingeguckt. Am Boden klebt eine Nudel. Hier wurde schon mal was anderes gekocht als Zaubertrank. | 1 | Erklärt die Nudel. Dazu der Bau „Hier hat/wurde …“ (3b). | Ich hab reingeguckt. Am Boden klebt eine Nudel. Die Grundlage gab's wohl schon mal mit Beilage. | I had a look inside. There's a noodle stuck to the bottom. Looks like the base used to come with a side. | de, en | nein. Greift „Grundlage“ aus der ersten Zeile am Kessel auf (`W1_HOGG_MAX_0130`). |
| `W1_BERG_MAX_0040` | A | Loren auf Schienen, und die Schienen enden direkt im Streikposten. Sehr konsequent, muss man sagen. | 1, 2 | Der Schluss bewertet nur und besteht den Austauschbarkeitstest nicht: Er passt an jeden Gegenstand. „muss man sagen“ ist Füllfloskel. | Loren auf Schienen, und die Schienen enden direkt im Streikposten. Die Loren stehen Schlange, und keine drängelt. | Mine carts on rails, and the rails end right at the picket line. The carts are queueing, and not one is pushing in. | de, en | nein |
| `W1_DORF_NAR_0920` | A | Ein Fahrradhupen-Geräusch. | 4 | Regie-Etikett aus dem Skript („Geräusch“) im angezeigten Text. Das Englische ist schon ein Satz („A bicycle horn honks.“). | Eine Fahrradhupe hupt. | keine Änderung | keine (nur Text) | nein |
| `W1_TAV_MAX_0205` | B | Auf dem Sims steht ein Pokal: „Zweiter Platz, Armdrücken gegen Troll.“ Mehr als zwei Teilnehmer hatte das Turnier wohl nicht. | 1 | Der Schluss rechnet den Witz der Inschrift vor. | Auf dem Sims steht ein Pokal: „Zweiter Platz, Armdrücken gegen Troll.“ Ein Henkel ist verbogen. Der Arm vermutlich auch. | There's a trophy on the mantelpiece: "Second place, arm wrestling against a troll." One handle is bent. So was the arm, probably. | de, en | nein. Der Vorschlag behauptet ein sichtbares Detail (Henkel). |
| `W1_STAB_MAX_0565` | B | Sie hat sich gerade selbst nach Farbe sortiert, rot zu rot und weiß zu weiß. Für eine Socke ist sie erstaunlich ordentlich. | 1 | Urteil über das, was der Satz davor gezeigt hat. | Sie hat sich gerade selbst nach Farbe sortiert, rot zu rot und weiß zu weiß. Das schafft meine Sockenschublade seit Jahren nicht. | It just sorted itself by colour, red to red and white to white. My sock drawer hasn't managed that in years. | de, en | nein |
| `W1_BERG_MAX_0125` | B | Er hat im Schlaf „mehr Urlaub“ gemurmelt. Manche Träume muss man einfach laut sagen. | 1 | Sentenz als Schluss; sie passt hinter jedes Zitat. | Er hat im Schlaf „mehr Urlaub“ gemurmelt. Und dann, ganz leise: „Antrag angenommen.“ | He mumbled "more holidays" in his sleep. And then, very quietly: "Motion carried." | de, en | nein |
| `W1_INV_MAX_0085` | B | Ich hab „Hallo“ reingesagt, und er hat „Hallo“ zurückgesagt. Das ist immerhin ein Anfang. | 1, 10 | Austauschbarer Schluss. Außerdem die dritte Zeile, in der Max in ein leeres Gefäß spricht (`W1_SCHM_MAX_0085`, `W1_INV_MAX_0060`). | Ich hab „Hallo“ reingesagt, und er hat „Hallo“ zurückgesagt. Viel weiter komm ich bei Gesprächen sonst auch nicht. | I said "hello" into it, and it said "hello" back. That's about as far as my conversations usually get. | de, en | nein |
| `W1_INV_MAX_0045` | B | Kleingedruckt steht da: „Lieferung nur bis zum Waldrand, danach auf eigene Gefahr.“ Ehrlich, aber ganz schön unheimlich. | 1, 10 | Urteil nach dem Zitat, und zwar dasselbe wie in `W1_WALD_MAX_0095` („Sehr praktisch. Und ziemlich beunruhigend.“) und `W1_WASS_MAX_0060` („So viel Ehrlichkeit bin ich von Anzeigen gar nicht gewohnt.“). | Kleingedruckt steht da: „Lieferung nur bis zum Waldrand, danach auf eigene Gefahr.“ Und noch kleiner: „Gilt auch für die Oma.“ | The small print says: "Delivery only to the edge of the forest, beyond that at your own risk." And even smaller: "Also applies to Grandma." | de, en | nein. Die Zeile endet jetzt auf einem Zitat wie die besten Zettel-Zeilen (`W1_WASS_MAX_0065`). |
| `W1_TURM_PIX_0105_2` | B | Und sehr wütend. Ich weiß nicht, welches von beiden ihm mehr Sorgen machen sollte. | 10 | Dritter „von beiden“-Schluss im Raum (`W1_TURM_PIX_0100_2` „keins von beidem steht mir“, `W1_TURM_PIX_0150_2` „genau eines von beiden“), zwei davon am selben Besen. `0150_2` ist die beste Fassung und sollte den Bau allein haben. | Und sehr wütend. Das Fell wächst nach. Der Besen nicht. | And very angry. The fur grows back. The broom will not. | de, en | nein. Die Drohung bleibt, sie steht jetzt im letzten Satz. |
| `W1_THRO_PIX_0710_2` | B | Das ist das Traurigste, was ich heute gesehen habe, und ich habe Toadi gesehen. | 10 | Baugleich mit `W1_LUFT_PIX_0300_2` („… das Langweiligste, was ich kenne, und ich kenne Regen.“), verwandt mit `W1_WASS_PIX_0085_2`. Außerhalb von Welt 1 noch einmal: `W3_KERN_PIX_0330` („Das ist trauriger als …, und den habe ich mit eigenen Augen gesehen.“). | Ich habe heute schon Toadi gesehen. Das hier ist trauriger. | I have already seen Toadi today. This is sadder. | de, en | nein. Der Seitenhieb auf Toadi bleibt, nur der Bau wechselt. |
| `W1_BERG_GRI_0440` | B | Geh. Der Streik bleibt. Der Streik bleibt immer. Außer, jemand bringt Licht. | 10 | Wortgleicher Bau wie Gollos Abschied `W1_TAV_GOL_0800` („Der Ring bleibt. Der Ring bleibt immer.“). Vier Abschiedszeilen beginnen mit „Geh“ oder „Geh nur“ (3b). | Geh. Wir streiken weiter. Auch nach Feierabend. Außer, jemand bringt Licht. | Go on. We'll keep striking. After hours too. Unless someone brings light. | de, en | ja, falls das Echo auf Gollo gewollt ist. Dann lassen. Der Hinweis „Licht“ bleibt in jedem Fall. |
| `W1_BRUE_MAX_0015` | B | In den Steinen sind lauter kleine Striche eingeritzt. Da hat wohl jemand die Leute gezählt, die nicht vorbeigekommen sind. | 10, 1 | Derselbe Gag wie `W1_TAV_MAX_0265` („In einen Balken hat jemand Striche geritzt, einen pro Schlägerei.“), hier zusätzlich mit einem Satz, der die Striche deutet. | In den Steinen sind lauter Striche eingeritzt, darüber steht „Abgewiesen“. Unter „Durchgelassen“ ist der Stein noch wie neu. | There are loads of tally marks scratched into the stones, under the word "Refused". Under "Let through" the stone is as good as new. | de, en | nein. Der Vorschlag behauptet sichtbare Schrift auf den Steinen. |

Zu den Schauplätzen der Vorschläge habe ich die Regie-Spalte in `docs/skript/welt-1.md` nachgeschlagen: `TAV_MAX_0165` „Kellertür, zweites Mal“, `TAV_MAX_0205` „Kamin, zweites Mal“, `HOGG_MAX_0135` „Kessel, zweites Mal; vor dem Brauen“, `STAB_MAX_0565` „Sortierende Socke, zweites Mal“, `BERG_MAX_0040` „Ansehen: Loren“, `BERG_MAX_0125` „Goblin-Arbeiter 2, zweites Mal“, `INV_MAX_0045` „Bestellzettel, zweites Mal“, `INV_MAX_0085` „Krug, leer, zweites Mal“, `BRUE_MAX_0015` „Brücke, zweites Mal“, `TURM_PIX_0105` „Besen, Pixel, zweites Mal“, `THRO_PIX_0710` „Zuruf“, `DORF_NAR_0920` „Szene ohne Text“. Bis auf die Loren, den Zuruf, Grimmzahns Abschied und die Erzählzeile sind es Zweitzeilen: Der Spieler hört sie nur, wenn er denselben Gegenstand noch einmal anklickt.

### 3b. Sammelbefunde: Baupläne über Räume hinweg

Die Schlüssellisten stehen im Skript (`BAUPLAENE`, `CLUSTER`) und werden dort gegen die CSV geprüft. Von 611 Max-Zeilen stehen 89 (14,6 %) in mindestens einem Bauplan oder Befund (Welt 4: 16,8 %). Schlecht sind die Zeilen deshalb nicht; es ist die Form, die man beim Abklicken hört.

| Bauplan | Regel | Zahl | Schlüssel mit Wortlaut | Was bleiben kann |
| --- | --- | --- | --- | --- |
| Erklär- oder Urteilssatz am Schluss, Stufe C | 1 | 32 | Max 25: `W1_DORF_MAX_0265` „Die hatten hier schon Ärger.“; `W1_TAV_MAX_0170` „Da ist jemand ziemlich optimistisch, was Drachen angeht.“; `W1_TAV_MAX_0210` „Humbert hat eindeutig Lieblinge.“; `W1_TAV_MAX_0225` „Er plant voraus.“; `W1_TAV_MAX_0245` „Das Publikum hier zahlt mit dem, was es übrig hat.“; `W1_SCHM_MAX_0080` „Da war der Schmied wohl noch nicht so weit.“; `W1_SCHM_MAX_0085` „Der Krug wartet noch auf seine Aufgabe.“; `W1_STAB_MAX_0045` „Der Zahnstocher hat einen Lebenslauf.“; `W1_HOGG_MAX_0115` „Der Schulleiter saß hier selbst mal.“; `W1_BRUE_MAX_0025` „Kluges Tier.“; `W1_BRUE_MAX_0095` „… die wurde offensichtlich sehr geliebt.“; `W1_BRUE_MAX_0155` „Der Mann ist ein Profi.“; `W1_WASS_MAX_0060`; `W1_WASS_MAX_0090` „Das sind zwei Gründe, und schon der erste reicht.“; `W1_WASS_MAX_0110` „Die Frau denkt mit.“; `W1_WALD_MAX_0085` „Dieses Märchen hat ein ernsthaftes Retourenproblem.“; `W1_WALD_MAX_0095`; `W1_WALD_MAX_0155` „Da ist eine Bewegung entstanden.“; `W1_WALD_MAX_0605` „Diese Socke hat Macht.“; `W1_LUFT_MAX_0165` „So packt nur jemand, der schon oft umgezogen ist.“; `W1_TURM_MAX_0315` „Der macht hier Karriere.“; `W1_SMAU_MAX_0235` „Die Besen haben echt übertrieben.“; `W1_THRO_MAX_0115` „Für seinen Mo, also für sich selbst.“; `W1_INV_MAX_0160` „Die Goblins haben Prioritäten.“; `W1_INV_MAX_0165` „Da wollten sie wohl eine Pause machen.“ Pixel 7: `W1_DORF_PIX_0230_2` „Daran siehst du, wie ernst es mir ist.“; `W1_DORF_PIX_0345_2` „Auch das ist eine Kunst.“; `W1_TAV_PIX_0340_2` „Das ist ein feiner Unterschied …“; `W1_TAV_PIX_0930_2` „Ein Kater weiß, wann er warten muss.“; `W1_SCHM_PIX_0130` „Eine Tragödie in Blech.“; `W1_BERG_PIX_0135_2` „Das ist wahre Größe.“; `W1_HINT_PIX_0310` „Das ist, wenn ich das anmerken darf, ein schlechter Start.“ | Alle. Einzeln trägt jeder dieser Sätze noch etwas Eigenes bei (eine Vermutung über eine Figur, ein neues Bild). Bei Pixel ist das Selbsturteil Figur. Wenn die Taverne neu aufgenommen wird, zuerst `TAV_MAX_0225` und `0245` ansehen. „Der Mann ist ein Profi.“ steht fast wortgleich in Welt 4 (`W4_SAV_MAX_0325`). |
| Zettel-Zweitzeile: Max findet beim zweiten Ansehen etwas Geschriebenes | 10 | Taverne 7; in der Welt 39 Max-Zeilen mit Zitat und Fundort-Wort, davon 11 mit dem Zitat als Schluss und 28 mit einem Satz dahinter | Taverne: `W1_TAV_MAX_0115` „Unter dem Tresen klebt ein Zettel: …“; `0125` „Am Topfrand ist etwas eingeritzt: …“; `0175` „Darunter steht kleiner: …“; `0205` (Pokal); `0225` „Auf der Rückseite … steht mit Bleistift: …“; `0275` „… hat jemand mit Bleistift geschrieben: …“; `0295` „Auf der Rückseite steht: …“ | Alle. Das ist das Spielprinzip der Zweitzeilen. Am besten sind die Zeilen, die auf dem Zitat enden (`W1_TAV_MAX_0125`, `W1_WASS_MAX_0065`, `W1_BERG_MAX_0055`). Neue Zweitzeilen in der Taverne sollten etwas anderes tun als lesen. |
| „X hat [Geschichte, Stil, Macht, Prioritäten]“ als Schlussurteil | 1, 10 | 14 (Max 8, Pixel 6) | `W1_TAV_MAX_0110` „Jeder Fleck hat eine Geschichte.“; `W1_STAB_PIX_0075_2` „Dieser Löffel hat eine Geschichte.“; `W1_HOGG_PIX_0220` „Diese Schule hat Geschichte.“; `W1_TAV_MAX_0210`; `W1_STAB_MAX_0045`; `W1_WALD_MAX_0085`; `W1_WALD_MAX_0605`; `W1_WALD_PIX_0710` „Der ganze Wald hat Stimmung.“; `W1_LUFT_PIX_0170` „Diese Frau hat einen Plan …“; `W1_BERG_PIX_0130` „Dieser Goblin hat sein Leben im Griff.“; `W1_TURM_PIX_0325_2` „Er hat Stil …“; `W1_THRO_MAX_0125`; `W1_THRO_MAX_0310` „Der Löffel hat eben Geschmack.“; `W1_INV_MAX_0160` | Alle. Auffällig ist nur „hat (eine) Geschichte“ dreimal in drei Räumen. Bei einer Neuaufnahme `STAB_PIX_0075_2` oder `HOGG_PIX_0220` anders schließen. |
| „kein X, das ist Y“ und „X, nicht Y“, enge Form ohne Gegenbehauptung | 3 | 18, alle Stufe C | `W1_ANK_PIX_0020_2` „Ich urteile nicht, ich stelle nur fest.“; `W1_DORF_PIX_0340` „Ich klettere nicht. Ich werde getragen.“; `W1_DORF_PIX_1120` „Sie wartet auf Wasser, nicht auf Applaus.“; `W1_DORF_MAX_1130` „Die soll wachsen, nicht schwimmen.“; `W1_TAV_PIX_1620_2` „Das ist eine Taverne, kein Wachsfigurenkabinett.“; `W1_SCHM_PIX_0300_2` „Das ist keine Treue, das ist Anbiederung.“; `W1_STAB_MAX_0410` „Er wählt mich nicht, er pikst mich nur.“ (Anspielung); `W1_STAB_MAX_0480` „Thunfisch klebt nicht, Thunfisch stinkt.“ (Rätselauskunft); `W1_HOGG_PIX_0020`; `W1_HOGG_MAX_0185` „Motten waren das nicht, das war ein Zauber, der danebenging.“; `W1_HOGG_MAX_0940` (Reserve); `W1_WALD_PIX_0135_2` „Das ist keine Mode, das ist ein Röntgenbild …“; `W1_WALD_PIX_0540_2` „Das war nicht ich. Das war die Natur. Durch mich.“; `W1_BERG_MAX_0670` „Das ist kein Passwort mehr. Das ist eine ganze Kindheit.“; `W1_WECH_PIX_0110`; `W1_ABS_ZEL_0010`; `W1_ABS_GRI_0200` „Das ist nicht unhöflich. Das ist Gewerkschaft.“; `W1_HINT_PIX_0230` „Ich bin ein Kater, kein Lösungsbuch.“ | Alle. Höchstens zwei je Raum, kein Paar am selben Gegenstand. Nicht gezählt, weil jemand X behauptet hat: `W1_DORF_MAX_0950`, `W1_LUFT_PIX_0460`, `W1_TAV_GOL_1130`, `W1_BRUE_WAL_0620`, `0770`, `0810`, `W1_STAB_PIX_0490`, `W1_DORF_MAX_0590`, `W1_ANK_PIX_0240`, `W1_ANK_MAX_0121`, `W1_SMAU_SMA_0380`, `W1_LUFT_ZEL_0220`. Nicht gezählt als Parole der Gruppe (8): `W1_BERG_MAX_0025` „Wir sind Goblins, keine Maschinen“, `W1_BERG_GO1_0200`, `W1_BERG_GRI_0360`, `0380`, `0600`, `W1_SMAU_GRI_0650`, `W1_BRUE_WAL_0280`, `0940`. |
| Etikett-Schluss „Das ist [Abstraktum].“ | 1, 10 | 11, sechs Figuren | `W1_SCHM_SCH_0220` „Das ist Marktwirtschaft.“; `W1_STAB_STA_0240_2` „Das nenne ich Berufung.“; `W1_LUFT_TOA_0640` „Das ist Finden mit Anlauf.“; `W1_BERG_PIX_0135_2`; `W1_THRO_PIX_0185_2` „Das ist Angst. Lords nennen es Höflichkeit.“; `W1_INV_PIX_0075` „Das ist eine Waffe.“; `W1_ABS_SCH_0150` „So ist die Arbeitsteilung.“; `W1_ABS_GRI_0200`; `W1_ABS_ALW_0070` „Das ist pädagogisch.“; `W1_TURM_PIX_0320` „Vollbeschäftigung.“; `W1_WASS_PIX_0080_2` „Das ist Grausamkeit mit Klebeband …“ | Alle. In den Abschieden ist das Etikett der Witz (jede Figur schließt in ihrem Fach). Drei von 28 Abschiedszeilen, das fällt nicht auf. |
| „Da/Hier hat jemand …“ | 10 | 9 (Max 6, Pixel 3) | `W1_DORF_MAX_0310` „Hier hat noch nie jemand eine Wasserwaage besessen.“; `W1_TAV_MAX_0170`; `W1_STAB_MAX_0065` „Da hat jemand mal sehr, sehr wütend umgerührt.“; `W1_HOGG_MAX_0135` (3a); `W1_BRUE_MAX_0015` (3a); `W1_BRUE_PIX_0080` „Jemand hat jeden Paragrafen einzeln poliert.“; `W1_WALD_PIX_0130` „Da hatte es jemand um Mitternacht sehr eilig.“; `W1_LUFT_PIX_0080` „Jemand hat beim Schreiben geweint.“; `W1_THRO_MAX_0120` „Hier hat jemand Heuschnupfen und dazu noch Gefühle.“ | Alle außer den zwei aus 3a. `STAB_MAX_0065` ist fast baugleich mit `W4_FRIE_MAX_0170` („Hier hat jemand sehr, sehr lange geduscht.“); wer beide Welten spielt, hört das „sehr, sehr“ zweimal. |
| „X ist das/der Einzige …“ | 10 | 9 (Max 4, Pixel 3, Smaugi 2) | `W1_STAB_MAX_0055`; `W1_STAB_MAX_0085` „Sie ist der einzige Kunde, den ich hier bisher gesehen hab.“; `W1_TAV_MAX_0350`; `W1_HOGG_PIX_0740_2`; `W1_WALD_PIX_0060_2`; `W1_TURM_PIX_0250_2`; `W1_SMAU_SMA_0340`; `W1_SMAU_SMA_0620` „Das ist das Einzige, was ich kann.“; `W1_THRO_MAX_0165` | Alle. Die zwei im Stab-Laden liegen an verschiedenen Gegenständen. Smaugis Paar ist gewollt (erst Geiz, dann Abschied). |
| Entweder-oder-Schluss, „beides / von beiden“, „ist das dasselbe“ | 3 (Schablonen-Abwägung), 10 | 6 „entweder“; 12 Zeilen mit „beides / von beiden / dasselbe“ | Entweder: `W1_DORF_PIX_0200_2`; `W1_TAV_MAX_0220`; `W1_HOGG_MAX_0140` „Das ist entweder Magie oder Marketing.“; `W1_WALD_PIX_0590_2`; `W1_BERG_PIX_0820_2`; `W1_THRO_MAX_0130`. Beides: `W1_DORF_PIX_0200_2`; `W1_DORF_TOA_0620`; `W1_HOGG_ALW_0580`; `W1_HOGG_PIX_0680`; `W1_TURM_PIX_0100_2`, `0105_2`, `0150_2`; `W1_WECH_PIX_0070_2`; `W1_ABS_STA_0120`; `W1_HINT_PIX_0010_2`. Dasselbe: `W1_STAB_STA_0710` „Bei mir ist das oft dasselbe.“; `W1_SMAU_GRI_0570` „Für einen Goblin ist das dasselbe.“ | Alle außer `TURM_PIX_0105_2` (3a). Am 21.11. waren es 10 „entweder“; jetzt 6, je eins je Raum. „Bei X ist das dasselbe“ ist der Bauplan aus Welt 4 (dort 8); hier nur zweimal und bei Nebenfiguren. |
| „Oder …“ als Nachklapp | 10 | 10 bei Max und Pixel | `W1_ANK_PIX_0090_2`; `W1_DORF_MAX_0395` „Oder in Pixel.“; `W1_TAV_MAX_1230`; `W1_STAB_MAX_0035`; `W1_BRUE_MAX_0470`; `W1_WALD_MAX_0010`; `W1_WALD_MAX_0110`; `W1_TURM_MAX_0120` „Oder Besen.“; `W1_SMAU_PIX_0160_2` „Oder er bekommt Rücken.“; `W1_WECH_MAX_0100` | Alle. Im Zauberwald sind es noch 2 statt 4. |
| Benennung. Dreierreihe. Urteil. (Max stellt eine Figur vor) | 10 | 6, alle Max | `W1_SCHM_MAX_0030` „Ein Amboss. Schwer, schwarz und schweigsam. …“; `W1_SCHM_MAX_0070` „Der Schmied. Roter Bart, Ruß im Gesicht und der Blick von einem Mann, …“; `W1_HOGG_MAX_0170` „Der Schulleiter. Sternenrobe, Kochschürze, Kelle. …“; `W1_LUFT_MAX_0150` „Die Maklerin. Dutt, Klemmbrett und ein Lächeln, …“; `W1_BERG_MAX_0100` „Der Gewerkschaftsboss. Gelber Helm, Trillerpfeife, Unterbiss. …“; `W1_WALD_MAX_0160` „Rotkäppchen. Rote Jacke, rote Kappe, Sneaker. …“ | Alle. Sechs in 18 Räumen (Welt 4: 17). Es ist die Form der Vorstellung einer Figur; je Raum höchstens zwei. |
| Pixels Dreierreihe am Zeilenanfang | 10 | 10, alle Pixel | `W1_DORF_PIX_0410` „Pergament, Pilzgeruch und Panikschweiß.“; `W1_STAB_PIX_0120` „Staub, Samt und Hoffnung.“; `W1_HOGG_PIX_0220`; `W1_BRUE_PIX_0160`; `W1_SMAU_PIX_0190`; `W1_THRO_PIX_0720`; `W1_WASS_PIX_0170`; `W1_BERG_PIX_0810`; `W1_WECH_PIX_0020`; `W1_TURM_PIX_0290` | Alle. Das sind die fünf Schnupper-Zeilen, die am 21.11. bleiben sollten, drei Zurufe und zwei Einzelstücke. |
| Wer-Sentenz | 1 | 9 (Pixel 6, Max 3) | `W1_DORF_MAX_0225`; `W1_TAV_PIX_0280_2`; `W1_HOGG_PIX_0190_2` „Wer so viel ertragen hat, verdient ein Kissen.“; `W1_HOGG_PIX_0650`; `W1_BRUE_PIX_1120_2`; `W1_WALD_MAX_0730` „Wer im Wald einfach was nimmt, kriegt am Ende eine Moral.“; `W1_WALD_MAX_0600`; `W1_SMAU_PIX_0160` „Wer das herauszieht, wird König.“ (Zitat); `W1_HINT_PIX_0113_2` | Alle. Bei Pixel Spruchton als Figur, `SMAU_PIX_0160` ist die Sage selbst. |
| Superlativ-Bilanz | 1, 10 | 8 gelesen (Zählhilfe 12, darunter gewöhnliches „noch nie“) | `W1_DORF_MAX_0275` „Das ist der langsamste Song, den ich je gehört hab …“; `W1_LUFT_PIX_0270`; `W1_LUFT_PIX_0300_2`; `W1_THRO_PIX_0710_2` (3a); `W1_WASS_PIX_0085_2`; `W1_INV_PIX_0035` „Das ist die beste Form von Ziege, die es gibt.“; `W1_TAV_HUM_1270`; `W1_LUFT_MAK_0500` | Alle außer `THRO_PIX_0710_2`. |
| Pixel beteuert, dass er es riecht oder hört | 10 | 6, davon 3 in der Taverne | `W1_TAV_PIX_0380_2` „Ich rieche so etwas.“; `W1_TAV_PIX_0390` „… das rieche ich deutlich.“; `W1_TAV_PIX_1610` „… ich höre so etwas.“; `W1_WASS_PIX_0050_2` „Ich höre so etwas.“; `W1_LUFT_PIX_0170` „… das rieche ich bis hierher.“; `W1_THRO_PIX_0180` „… und das riecht man.“ | Alle. Zum Teil sind es die Ersatzfassungen vom 3. Dezember für die Schnupper-Dreier. Vier davon mit fast gleichem Wortlaut („Ich rieche/höre so etwas“); bei einer Neuaufnahme der Taverne eine der drei dort anders schließen. |
| Abschied mit „Geh (nur).“ | 10 | 4, vier Figuren in vier Räumen | `W1_TAV_GOL_0800`; `W1_HOGG_ALW_0440` „Geh nur. Der Kessel läuft nicht weg. …“; `W1_SMAU_SMA_0400` „Geh nur. Aber nimm nichts mit. …“; `W1_BERG_GRI_0440` (3a) | Der Anfang kann bleiben. Baugleich sind nur Gollo und Grimmzahn. |
| Zwillinge über Räume hinweg | 10 | 5 Paare | „…, sagt er nicht.“ `W1_HOGG_MAX_0130` und `W1_WECH_MAX_0108`; „mit Haltung“ `W1_WASS_PIX_0170` und `W1_BERG_PIX_0810_2`; „Nur so ein Gedanke.“ `W1_SMAU_PIX_0826` und `W1_LUFT_ZEL_0760`; Striche `W1_TAV_MAX_0265` und `W1_BRUE_MAX_0015` (3a); „Er hüpft/pfeift, wenn er …, und das oft“ `W1_DORF_MAX_0257` und `W1_BERG_MAX_0105` | Alle außer den Strichen. Die ersten zwei Paare sind Nebenwirkungen der Textrunde vom 3. Dezember (Abschnitt 5). „Nur so ein Gedanke.“ sagen zwei Figuren, die beide einen Hinweis verpacken; das kann Absicht sein. |
| Kleinere Formeln | 10 | „Endlich (mal) ein/jemand“ 6; „nennen“ 5; „Ohne X ist es nur Y“ 4 | Endlich: `W1_DORF_PIX_0140`, `W1_DORF_MAX_0290` (entschieden, bleibt), `W1_TAV_PIX_0080`, `W1_HOGG_ALW_0070`, `W1_LUFT_MAX_0110`, `W1_LUFT_PIX_0130`. Nennen: `W1_DORF_PIX_0400`, `W1_STAB_STA_0240_2`, `W1_STAB_MAX_0550`, `W1_THRO_PIX_0185_2`, `W1_SCHM_SCH_0760`. Ohne X: `W1_STAB_STA_0260` „Ohne Schachteln ist es ein Flur.“, `W1_HOGG_ALW_0342`, `W1_BRUE_WAL_1250`, `W1_THRO_MOD_0197` | Alle. Vier Figuren, vier Räume. |

Cluster (zehn, im Skript unter `CLUSTER`): Taverne vier (sieben Zettel-Zweitzeilen; Kellertür `TAV_MAX_0160` und `0165`; Schwerter und Schilder `TAV_MAX_0210`, `0220`, `0225` mit drei Urteilen über Humbert; drei Riech-Beteuerungen), Turm eins (dreimal „von beiden“), Bergwerk eins (`BERG_MAX_0045` „Die streikt auch.“ und `0050` „Sogar die Kaffeemaschine streikt.“), Inventar zwei (Eimer und Krug `INV_MAX_0060` und `0085`; Tarifvertrag `INV_MAX_0160` und `0165`), Zauberwald eins (`WALD_MAX_0050` „Wie ein Chat, in dem keiner zuerst schreibt.“ und `WALD_MAX_0410` „Keiner will hier den ersten Schritt machen.“), Thronsaal eins (`THRO_MAX_0115`, `0120`, `0125`, `0130`).

Ohne Befund, aber beim Lesen geprüft:

- **Regel 2, Doppelpunkt.** 59 Zeilen haben einen Doppelpunkt ohne Zitat dahinter (Pixel 19, Max 17, Waldemar 12, Alwin 4). Das sind Waldemars Paragrafen („Paragraf neunzehn: …“), Pixels Amtston (`W1_DORF_PIX_0345` „… bin zu folgendem Ergebnis gekommen:“) und Aufzählungen. Keine Enthüllung nach dem Muster der Regel. Einzige Floskel: `W1_THRO_MAX_0230` „… aber das ist eine andere Geschichte.“ (Stufe C, einmal in der Welt).
- **Regel 4, Bedienwörter.** „Klick mich an“, „Wechsle zu mir“, „Inventar“, „Notizbuch“ und die Handgriffe in Hinweisstufe 3 sind gewollter Meta-Ton wie in Welt 4. `W1_TAV_NAR_0040` („Sein Porträt oben links beginnt zu blinken.“) beschreibt die Bedienoberfläche im Erzähltext, ist aber die Einführung des Figurenwechsels. Stufe C. Die übrigen neun Erzählzeilen sind Sätze ohne Regiewort.
- **Regel 5 bis 9.** Kein KI-Wort, kein Anglizismus, der aus der Figur fällt, kein Gedankenstrich, Anführungszeichen einheitlich.
- **Figurenwörter, nur gezählt.** „und zwar“ 20 (Pixel 12, Max 8), „offenbar“ 3, „immerhin“ 5, „Sogar/Selbst“ 12 Zeilen, davon nur zwei am Satzanfang (`W1_BERG_MAX_0050`, `W1_WALD_PIX_0710`). Anders als in Welt 4 ist „Sogar …“ hier kein Bauplan. Pixel kommentiert in 15 Zeilen die eigene Aussage („Ich meine das als Kompliment.“ `W1_WALD_PIX_0430`, „… und das meine ich als Kompliment.“ `W1_STAB_PIX_0740_2`, „… und das meine ich nicht als Kritik.“ `W1_LUFT_PIX_0170_2`). Das ist seine Stimme; „als Kompliment“ zweimal fällt nicht auf.
- **Stakkato (Regel 10).** Gollo, die Goblins, Smaugi und Toadi reden in Kurzsätzen und Ausrufen. Das ist ihre Stimme.
- **Text ist Daten.** Im Spieltext steht nichts, das wie eine Anweisung an den Prüfer wirkt.

### 3c. Englisch gegen Deutsch

- Die Regel-1-Lage ist an allen 8 Stellen der Stufen A und B dieselbe wie im Deutschen (Wortlaut im Skript unter `EN_WORTLAUT` geprüft): „Nobody's been down there for a long time.“, „Something other than potions has been cooked in here.“, „Very consistent, you have to admit.“, „I doubt the tournament had more than two entrants.“, „For a sock, it's surprisingly tidy.“, „Some dreams you just have to say out loud.“, „That's a start, at least.“, „Honest, but pretty creepy.“ Die vier Regel-10-Stellen sind ebenfalls gespiegelt.
- Hinzugefügt: nichts. Die zwei Treffer der Zählhilfe für „honestly/frankly“ haben eine deutsche Entsprechung (`W1_TAV_MAX_0565` „ehrlich gesagt“, `W1_TAV_PIX_0390_2` „offen gesagt“). Das ist besser als in Welt 4, wo die Übersetzung vier Füllwörter ergänzt hat.
- Entfernt: `W1_DORF_NAR_0920` ist im Englischen ein Satz ohne Regiewort („A bicycle horn honks.“). Zwei Wer-Sentenzen sind aufgelöst und klingen weniger nach Spruch: `W1_TAV_PIX_0280_2` („Order it, and you send the landlord on a long journey.“), `W1_WALD_MAX_0730` („If you just take stuff in the forest, you get a moral at the end.“).
- Pixel spricht im Englischen in keiner seiner 482 Zeilen mit Kurzform (Skript: 0). Der Lord heißt überall „Mouldword“.
- Germanismen (Regel 5, umgekehrt): kein Befund. Grenzfall `W1_DORF_PIX_0120` „Water. It rushes.“ für „Es rauscht.“; als Pixels Telegrammstil lesbar. Lassen.
- Nebenbei, kein Muster nach diesen Regeln, aber Regel 6 (ein Begriff, eine Sache) streift es: „Tarifvertrag“ heißt „pay agreement“ (`W1_BERG_GRI_0340`), „agreement“ (`W1_BERG_GRI_0550`), „pay deal“ (`W1_BERG_GRI_0425`) und „collective agreement“ (`W1_BERG_MAX_0710`, `W1_INV_MAX_0160`). „Paragraf“ ist bei Waldemar „clause“, im Vertrag „Section one“ (`W1_INV_MAX_0165`). Bei Grimmzahn kann der Wechsel Redeweise sein; der Gegenstand selbst sollte überall gleich heißen. Stufe C.

## 4. Die zehn schwächsten Zeilen von Welt 1 nach diesen Regeln

| Rang | Schlüssel | Wortlaut | Regel | Grund |
| --- | --- | --- | --- | --- |
| 1 | `W1_TAV_MAX_0165` | Auf der Schwelle liegt Staub, und darin ist kein einziger Fußabdruck. Da war lange keiner unten. | 1 | Sagt die eigene Beobachtung und die Zeile davor noch einmal. |
| 2 | `W1_HOGG_MAX_0135` | Ich hab reingeguckt. Am Boden klebt eine Nudel. Hier wurde schon mal was anderes gekocht als Zaubertrank. | 1 | Erklärt die Nudel. |
| 3 | `W1_BERG_MAX_0040` | Loren auf Schienen, und die Schienen enden direkt im Streikposten. Sehr konsequent, muss man sagen. | 1, 2 | Austauschbares Urteil mit Füllfloskel, und das in einer Erstzeile. |
| 4 | `W1_DORF_NAR_0920` | Ein Fahrradhupen-Geräusch. | 4 | Regie-Etikett im angezeigten Text. Nur Text, keine Aufnahme. |
| 5 | `W1_INV_MAX_0085` | Ich hab „Hallo“ reingesagt, und er hat „Hallo“ zurückgesagt. Das ist immerhin ein Anfang. | 1, 10 | Austauschbarer Schluss; dritte Echo-Zeile. |
| 6 | `W1_BERG_MAX_0125` | Er hat im Schlaf „mehr Urlaub“ gemurmelt. Manche Träume muss man einfach laut sagen. | 1 | Sentenz nach dem Zitat. |
| 7 | `W1_BRUE_MAX_0015` | In den Steinen sind lauter kleine Striche eingeritzt. Da hat wohl jemand die Leute gezählt, die nicht vorbeigekommen sind. | 10, 1 | Gag der Taverne noch einmal, mit Deutung. |
| 8 | `W1_TAV_MAX_0205` | Auf dem Sims steht ein Pokal: „Zweiter Platz, Armdrücken gegen Troll.“ Mehr als zwei Teilnehmer hatte das Turnier wohl nicht. | 1 | Rechnet die Inschrift vor. |
| 9 | `W1_INV_MAX_0045` | Kleingedruckt steht da: „Lieferung nur bis zum Waldrand, danach auf eigene Gefahr.“ Ehrlich, aber ganz schön unheimlich. | 1, 10 | Dasselbe Urteil wie an zwei anderen Zetteln. |
| 10 | `W1_TURM_PIX_0105_2` | Und sehr wütend. Ich weiß nicht, welches von beiden ihm mehr Sorgen machen sollte. | 10 | Dritter „von beiden“-Schluss im Raum, zweiter am selben Besen. |

Direkt dahinter: `W1_BERG_GRI_0440`, `W1_THRO_PIX_0710_2`, `W1_STAB_MAX_0565`. Keine dieser Zeilen ist ein Fehler. Verglichen mit den zehn schwächsten vom 21.11. ist das Niveau der Liste deutlich höher.

## 5. Abgleich mit dem Review vom 21. November (`docs/review/2026-11-21/bericht/08-ki-klang.md`)

Grundlage der Änderungen: `docs/entscheidungen.md`, Eintrag vom 3. Dezember 2026 („Textrunde AP-21 … Vorschläge 42 bis 89 übernommen. Ausnahme: `W1_DORF_MAX_0290` … bleibt. Pixel spricht im Englischen weiter ohne Kurzformen“). Jede Zeile unten habe ich im heutigen Stand der CSV nachgelesen.

| Fund | Schlüssel | Stand | Heutiger Wortlaut oder Bemerkung |
| --- | --- | --- | --- |
| R5-TX-15 | `W1_ANK_PIX_0090_2`, `W1_DORF_PIX_1320`, `_2` | behoben | „Oder Hunger. Bei mir sieht das genauso aus …“; „Ich hoffe auf faul.“ `W1_DORF_PIX_0200_2` („tippe ich auf beides“) steht wie empfohlen. |
| R5-TX-16 | `W1_DORF_TOA_0430` | behoben | „Sie guckt, als wüsste sie alles besser!“ |
| R5-TX-17 | `W1_DORF_MAX_1140` | behoben | „… oder …“; Gedankenstriche in Welt 1: 0. |
| R5-TX-18 | `W1_DORF_MAX_0840`, `W1_DORF_BRU_0850`, `W1_DORF_PIX_0870`, `W1_HINT_PIX_0530` | behoben | en „aims high“ an allen vier Stellen. |
| R5-TX-19 | `W1_DORF_MAX_0160` | behoben | en „Everything Grandma can't carry any more.“ |
| R5-TX-20 | `W1_TAV_PIX_1610_2` | behoben | „Er wird langsam ungeduldig. Ich übrigens auch, und ich blubbere nicht mal.“ |
| R5-TX-21 | `W1_TAV_MAX_0120` | behoben | „Gollo sagt Vulkan dazu. Für mich sieht das nach Abendessen aus, mit Brandblase als Vorspeise.“ |
| R5-TX-22 | `W1_STAB_MAX_0430`, `0460` | behoben | „Ich fühl mich bloß vermessen.“; „Damit verzaubere ich höchstens ein Buffet.“ `0410` und `0480` stehen wie empfohlen (hier Stufe C). |
| R5-TX-23 | `W1_STAB_MAX_0555` | behoben | „Ein Kochlöffel mit Käse dran. Haltbar ist davon nur der Löffel.“ |
| R5-TX-24 | `W1_STAB_STA_0220` | behoben | en ohne „young man“. |
| R5-TX-25 | `W1_HOGG_MAX_0130` | behoben | „Alwin sagt, das ist die Grundlage. Wofür, sagt er nicht.“ |
| R5-TX-26 | `W1_HOGG_MAX_0120` | behoben | „Alwin hat den Stoff vergessen, und die Tafel petzt nicht.“ |
| R5-TX-27 | `W1_BRUE_WAL_1230`, `0490`, `W1_BRUE_PIX_1130_2` | behoben | „Für ein Wartezimmer fehlen nur noch die Zeitschriften.“ |
| R5-TX-28 | `W1_WALD_MAX_0015`, `0450` | behoben | „Im Spiel jedenfalls. Hier krieg ich wahrscheinlich nur Bauchschmerzen.“ |
| R5-TX-29 | `W1_LUFT_MAX_0090` | behoben | „… noch nie einen Prüfer gesehen.“ |
| R5-TX-30 | `W1_LUFT_MAX_0165` | behoben | „So packt nur jemand, der schon oft umgezogen ist.“ Die Kontrast-Formel ist weg; es bleibt ein Schlussurteil, hier Stufe C. |
| R5-TX-31 | `W1_BERG_PIX_0060`, `W1_BERG_PIX_0810_2` | behoben | „So riecht Resignation, und zwar mit Filter.“; „Ein Keller mit Haltung.“ |
| R5-TX-32 | `W1_TURM_MAX_0095` | behoben | „… Kommt aber keiner.“ |
| R5-TX-33 | `W1_SMAU_PIX_0722`, `W1_SMAU_ZEL_0825` und fünf weitere | behoben | „Mouldword“ überall, Pixel ohne Kurzformen (Skript: 0 Ausreißer). |
| R5-TX-34 | `W1_THRO_MAX_0120` | behoben | „Hier hat jemand Heuschnupfen und dazu noch Gefühle.“ |
| R5-TX-35 | `W1_ABS_ALW_0080` | behoben | „Du kannst nicht vorbei!“ |
| R5-TX-36 | `W1_HINT_PIX_1320` | behoben | „… einen Löffel, an dem noch Käse klebt.“ |
| R5-TX-37 | `W1_HINT_PIX_0330`, `_2` | behoben | en wie de geteilt („Fetch the smithy goat.“). |
| R5-TX-38 | sechs englische Zeilen über 140 Zeichen | behoben | Zeilen über 140 Zeichen: 0 je Sprache. |
| R5-TX-39 | neun von vierzehn Schnupper-Dreiern | behoben | Alle neun umgeschrieben (`W1_TAV_PIX_0380`, `0390`, `W1_HOGG_PIX_0660`, `W1_BRUE_PIX_0080`, `W1_WALD_PIX_0105`, `0180`, `W1_LUFT_PIX_0170`, `W1_BERG_PIX_0130`, `W1_THRO_PIX_0180`). Die fünf übrigen stehen wie empfohlen. |
| R5-TX-40 | `W1_HOGG_PIX_0910`, `W1_BRUE_PIX_1130`, `W1_WALD_PIX_0710` | behoben | „Alwin summt ein Rezept, und der Kessel blubbert im Takt.“; „Jetzt warten sogar die Ziegen.“; „Der ganze Wald hat Stimmung. Sogar die Rosen, und die schmollen.“ |
| R5-TX-41 | `W1_DORF_MAX_0290` | **entschieden, bleibt** | „Endlich mal eine Schule mit realistischen Zielen.“ Kein Befund. |
| R5-TX-41 | `W1_STAB_PIX_0570_2`, `W1_TURM_PIX_0200_2`, `W1_WALD_MAX_0095`, `W1_SCHM_PIX_0065_2` | behoben | „Endlich jemand“, „gleichzeitig“ und „aus Prinzip“ sind an diesen Stellen weg. |
| ohne Nummer | `W1_HOGG_MAX_0940` | **weiterhin offen** | „… kommt bestimmt kein Trank raus, sondern Chaos.“ Reservezeile, kommt laut Regie nicht vor. Stufe C; vor einem Einbau glätten. |

Die zehn schwächsten Zeilen vom 21.11. sind alle geändert; keine steht in der Liste aus Abschnitt 4.

Nebenwirkungen der Textrunde, alle Stufe C:

- `W1_HOGG_MAX_0130` („Wofür, sagt er nicht.“) hat jetzt einen Zwilling in `W1_WECH_MAX_0108` („Was genau, sagt er nicht.“).
- `W1_BERG_PIX_0810_2` („Ein Keller mit Haltung.“) trifft auf `W1_WASS_PIX_0170` („ein Schwan mit Haltung“). Beides sind Zurufe.
- Statt der Schnupper-Dreier beteuert Pixel jetzt sechsmal, dass er etwas riecht oder hört, dreimal davon in der Taverne (3b).
- `W1_THRO_MAX_0120` gehört jetzt zum Bau „Hier hat jemand …“ (9 Zeilen).

Zählungen im Vergleich:

| Muster | 21.11. | heute |
| --- | --- | --- |
| Entweder-oder-Schluss | 10 | 6 |
| „Oder …“-Nachklapp im Zauberwald | 4 | 2 |
| „nennen“ als Pointenwort | 6 | 5 |
| „Endlich (mal) ein/jemand“ | 7 | 6 |
| Gedankenstrich | 1 | 0 |
| „und zwar“ | 19 (Pixel 12) | 20 (Pixel 12, Max 8) |
| Kontrast „kein X, das ist Y“ | rund 40 | 18 in der engen Form ohne Gegenbehauptung, dazu 8 Parolen und 12 Antworten auf eine Behauptung |
| englische Zeilen über 140 Zeichen | 6 | 0 |

Abweichung im Urteil: Am 21.11. lag der Maschinenklang „fast ganz bei Pixel“. Nach der Textrunde und nach diesen Regeln liegt der Rest bei Max' Zweitzeilen (Regel 1). Pixels Baupläne sind auf das zurückgegangen, was man als Stimme hört.

## 6. Nicht geprüft

- Nichts gespielt. Ob zwei Zeilen wirklich hintereinander fallen, weiß ich nur aus der Regie-Spalte in `docs/skript/welt-1.md`, und nur für die Zeilen mit Vorschlag und einige Vermerke habe ich sie nachgeschlagen.
- Kein Ton gehört. Die Sprechtexte in `docs/audio/betonung/` habe ich nicht verglichen.
- Die Vorschläge sind nicht gegen die Bilder geprüft. Drei behaupten ein kleines Detail, das der Text nennt und das Bild nicht zeigen muss, aber nicht widerlegen darf: „Ein Henkel ist verbogen“ (`TAV_MAX_0205`), „darüber steht ‚Abgewiesen‘ … ‚Durchgelassen‘“ (`BRUE_MAX_0015`), „Nur eine Spinnenspur“ (`TAV_MAX_0165`). Vor einer Aufnahme am Bild gegenlesen.
- Ob das Echo zwischen Gollos und Grimmzahns Abschied gewollt ist, steht nirgends. Ich habe es als Zufall gewertet.
- Englisch habe ich als sorgfältiger Leser geprüft, nicht als Muttersprachler. Das gilt auch für die englischen Vorschläge.
- Die Kennzahlen der Pipeline zur Satzlänge (`style_metrics`) habe ich nicht gerechnet; sie sind für Fließtext gebaut.
- Das Anspielungsregister habe ich nicht Zeile für Zeile aufgelöst. Von den Zeilen mit Vorschlag trägt nach meinem Lesen keine eine Anspielung; `W1_STAB_MAX_0410` und `W1_SMAU_PIX_0160` (Stufe C) sind Anspielungen und bleiben.
- Kosten einer Neuaufnahme habe ich nicht berechnet.
- Vorspann, Zwischenspiele, Welt 2 bis 4, Finale und UI-Texte (auch die Objektnamen aus R5-TX-42) waren nicht Teil dieses Auftrags. Die zwei Verweise auf Welt 3 und Welt 4 in 3a und 3b sind Zufallsfunde aus der Suche, keine Prüfung dieser Welten.
