# Couch Quest · Sprachlektorat Deutsch und britisches Englisch

**Aufnahme- und UI-Bericht | Durchgänge A bis I | 7.979 zweisprachige Einträge**

Die Fundtabellen sind Arbeitslisten für Buch, Aufnahme und Oberfläche. Die ID bezeichnet genau eine Blase oder einen UI-Schlüssel. Zu jeder Änderung stehen beide Originalfelder im Wortlaut. Bei einer einsprachigen Änderung gilt der Vorschlag nur für die bezeichnete Sprache. Mehrere betroffene Takes erhalten eigene Zeilen. Eine Teilung mit `//` bezeichnet einen Blasenwechsel. Einen bereits vorhandenen Wechsel erkennt man an den IDs der Folgeblasen.

**So sind die Zahlen zu lesen.** Die Prozentwerte sind redaktionelle Schätzbereiche für hörbar schablonenhafte Zeilen, bezogen auf alle Sprechblasen des jeweiligen Durchgangs ohne Erzähltext, bei I auf alle UI-Einträge. Mehrfachsignale in einer Blase erhöhen den Anteil nicht mehrfach. Die Musterlisten daneben sind nachgezählt. Sie zeigen auch, wo die gleiche Bauform eine Spielregel erklärt, als Wiederaufnahme funktioniert oder nur in einer Alternativfassung vorkommt. Die Änderungsentscheidung steht jeweils in der Fundtabelle. Bei den Inventaren wiederkehrender Anfänge werden die ersten vier Wörter ohne Rücksicht auf Großschreibung und Satzzeichen verglichen.

**Länge und Begriffe.** Der Längenvergleich zählt sichtbare Zeichen einschließlich Leerzeichen und Interpunktion, mit DE als Bezugsgröße. Jeder Wert strikt über +⅓ oder unter −⅓ steht im jeweiligen Längenregister, auch bei Einwortantworten. Zeichen sind ein Anhaltspunkt für Blasen, Knöpfe und Einsätze. Das Paket enthält für diesen Auftrag keine abspielbaren Sprachaufnahmen. Die angegebenen Längen sind daher keine Sprechzeiten. Das Eigennamen-Glossar und seine festen Begriffe haben Vorrang. Die Begriffstabellen unterscheiden feste Namen, normal flektierte Formen und neue redaktionelle Vorschläge. Der UI-Index enthält die Namen an ihren tatsächlichen Schlüsseln.

**Unterlagen.** Die neun CSVs aus `4_sprache/` bilden die Textgrundlage. Herangezogen wurden außerdem das Glossar und die Bedienregeln in `1_spiel/3_spielsysteme_bedienung.md`, Szenen, Rätselkontext und die PNGs in der Bildübersicht. Für Pixels Stimme gilt auch im Englischen die Vorgabe aus den Bedienregeln: ausgeschriebene Verbformen, außer bei wörtlichen Zitaten.


| Durchgang | Bereich | Geprüfte IDs | IDs mit Änderungsvorschlag | Hoch | Mittel | Niedrig |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| A | Prolog | 349 | 11 | 0 | 7 | 4 |
| B | Welt 1 · Schwurbelstein | 1488 | 21 | 0 | 18 | 3 |
| C | Welt 2 · Antikodonien | 1517 | 18 | 0 | 17 | 1 |
| D | Welt 3 · Neo-Neustadt 2099 | 1341 | 22 | 1 | 20 | 1 |
| E | Welt 4 · Kanal 999 | 1368 | 21 | 0 | 19 | 2 |
| F | Zwischenspiele 1 bis 3 | 318 | 14 | 0 | 8 | 6 |
| G | Finale und Abspann | 416 | 20 | 1 | 14 | 5 |
| H | Systemtexte · Ersatzsätze, Wiederholungen und Gesprächsende | 108 | 10 | 1 | 8 | 1 |
| I | Oberfläche · Menüs, Eingaben, Orte und Gegenstände | 1074 | 28 | 2 | 18 | 8 |
| **Gesamt** | | **7.979** | **165** | **5** | **129** | **31** |

## Durchgang A · Prolog

`4_sprache/1_P0_de_en.csv` · 349 Blasen, davon 1 Erzähltext.

### 1. Zusammenfassung

Die englische Aufnahme wechselt am Drehknopf zum deutschen Gerätenamen und beim Kleiderbügel zum amerikanischen „antenna“. Auf dem Sofa verliert Max die mühsam gefundene Liegeposition, beim Plattenspieler fehlt dem Titel die hörbar peinliche Musikrichtung. Auf Deutsch fallen vor allem nachgeschobene Erläuterungen beim Ansehen auf. Geschätzter Anteil mit hörbar schablonenhaftem Ton auf Deutsch 2–4 %, auf Englisch 3–5 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `P0_DACH_MAX_0418` | EN | DE „Antenne drauf, Bild da. Ein Fortschritt. Leider läuft gerade nichts, wofür sich das Aufstehen gelohnt hätte.“<br>EN “Antenna on, picture's there. Progress. Sadly, nothing on is worth having got up for.” | 4, 7 | mittel | Beim montierten Kleiderbügel wechselt Max zu „Antenna“. Der englische Gegenstandsname ist „aerial“. „worth having got up for“ bremst den Nachsatz. | Aerial’s on. We’ve got a picture. Getting somewhere. Pity there’s nothing on I’d get off the sofa for. |
| `P0_DACH_MAX_0960` | EN | DE „Eine Platte: „Schlager für Erfinder, Folge 3“. Das heißt, irgendwo gibt es noch zwei, die schlimmer sind.“<br>EN “A record: "Hits for Inventors, Volume 3". Which means there are two more somewhere that are even worse.” | 4, 5, 7 | mittel | „Hits“ verspricht Erfolge. Was Max am Plattentitel schon vor dem Auflegen graust, ist die Art von Musik. Derselbe Titel kommt beim Benutzen wieder. | A record called “Cheesy Listening for Inventors, Volume 3”. Somewhere out there are two even worse ones. |
| `P0_DACH_MAX_1700` | EN | DE „„Schlager für Erfinder“. Der Titel ist Warnung genug, die Platte bleibt in der Hülle.“<br>EN “"Hits for Inventors". The title's warning enough. The record stays in its sleeve.” | 5, 7 | mittel | Beim zweiten Kontakt muss derselbe Plattentitel Max vor dem Auflegen warnen. „Cheesy Listening“ spielt hörbar mit „easy listening“ und bereitet „cheesy“ in 1705 vor. Der deutsche Genrebegriff geht in der englischen Ersatzpointe auf. | “Cheesy Listening for Inventors”. That title’s warning enough. The record stays in its sleeve. |
| `P0_WOHN_MAX_0040` | EN | DE „Kann die Wissenschaft nicht runterkommen? Ich hab gerade die perfekte Liegeposition gefunden.“<br>EN “Can't science come down? I've only just got comfy.” | 5, 6 | mittel | „got comfy“ verliert die mühsam gefundene perfekte Liegeposition. Erst Max’ Größenvergleich zwischen seiner Position auf dem Sofa und dem Dienst an der Wissenschaft macht die Ausrede frech. | Can’t science come downstairs? I’ve only just found the perfect position on this sofa. |
| `P0_DACH_OPA_0010` | EN | DE „Max! Da bist du ja endlich! Die Menschheit steht am Abgrund, und du kommst in Socken!“<br>EN “Max! There you are at last! Humanity stands at the abyss, and you turn up in socks!” | 4 | mittel | „stands at the abyss“ übersetzt das deutsche Bild Wort für Wort. Opa braucht den englischen Weltuntergangston, damit der Blick auf Max’ Füße die Fallhöhe hat. | Max! There you are at last! Humanity’s on the brink of disaster and you turn up in socks! |
| `P0_DACH_MAX_0692` | EN | DE „Ein großer Drehknopf am Zapp-O-Mat. Solange der Kasten nichts zeigt, ist er nur Deko mit Rillen.“<br>EN “A big dial on the Zapp-O-Mat. As long as the box shows nothing, it's just decoration with grooves.” | 7 | mittel | Der deutsche Gerätename ist in die englische Aufnahme gerutscht. Auf dem Hotspot und bei der Vorstellung durch Opa steht „Zap-O-Matic“. | A big dial on the Zap-O-Matic. As long as the box shows nothing, it's just decoration with grooves. |
| `P0_WOHN_MAX_0350` | DE | DE „Opas Zeitung. Er löst das Kreuzworträtsel immer mit Kugelschreiber, auch die Kästchen, bei denen er falschliegt.“<br>EN “Grandpa's newspaper. He always does the crossword in pen, even the squares he gets wrong.” | 1 | mittel | Max löst auch „die Kästchen“. Der Nachtrag soll treffen, dass Opa selbst seine falschen Antworten mit unauslöschlicher Tinte einträgt. | Opas Zeitung. Das Kreuzworträtsel füllt er immer mit Kuli aus. Auch die Antworten, bei denen er völlig danebenliegt. |
| `P0_DACH_MAX_0620` | EN | DE „Ein Kalender, und ein Tag ist dick rot eingekreist. Entweder ein Geburtstag oder ein Zahnarzttermin. Bei beiden würde Opa so gucken.“<br>EN “A calendar, and one day is circled in thick red. Either a birthday or a dentist appointment. Grandpa would look like that for both.” | 4 | niedrig | „circled in thick red“ lässt das Farbwort ohne Träger stehen. Den dicken roten Kreis braucht man später am Drehknopf. | A calendar. One date’s got a whopping red circle round it. Birthday or a trip to the dentist. Grandpa pulls that face for both. |
| `P0_TREP_MAX_0135` | EN | DE „In jeder Manteltasche steckt ein Schraubenzieher. Opa verlässt das Haus grundsätzlich nicht unbewaffnet.“<br>EN “Every coat pocket has a screwdriver in it. Grandpa never leaves the house unarmed. On principle.” | 2, 3 | niedrig | „On principle“ wird als dritter Takt hinter die eigentliche Pointe gestellt. Dadurch hört man die Erläuterung zuletzt, obwohl „unarmed“ die Überraschung ist. | There’s a screwdriver in every coat pocket. It’s a matter of principle with Grandpa. He never leaves the house unarmed. |
| `P0_DACH_PIX_0360` | DE | DE „In Lake. Natürlich. Man serviert einem Kater meines Ranges Fisch in Salzwasser, als wäre er ein gewöhnlicher Hafenkater.“<br>EN “In brine. Of course. One serves a cat of my standing fish in salt water, as if he were some common harbour cat.” | 1, 2 | niedrig | Zwischen „einem Kater“ und „als wäre er“ steht der ebenfalls männliche Fisch. Gerade beim Vorlesen ist kurz der Fisch der Hafenkater. Pixel darf seine eigene Kränkung persönlich nehmen. | In Lake. Natürlich. Mir, einem Kater meines Ranges, serviert man Fisch in Salzwasser. Sehe ich vielleicht aus wie ein gewöhnlicher Hafenkater? |
| `P0_WOHN_MAX_0355` | DE + EN | DE „„Gerät mit Bildschirm, sieben Buchstaben“: Opa hat „ZAPPOMAT“ eingetragen und für den achten einfach ein Kästchen dazugemalt.“<br>EN “"Device with a screen, eight letters": Grandpa wrote "ZAPOMATIC" and simply drew an extra box for the ninth.” | 6 | niedrig | Die deutsche Einzelperiode hat 125 Zeichen. Die Systemspezifikation setzt für einen Einzelsatz 120 an. Dieselbe Zäsur in beiden Sprachen trennt das vorgelesene Rätsel von Opas Antwort. Acht und neun Buchstaben im Englischen sind absichtlich richtig. | DE „„Gerät mit Bildschirm, sieben Buchstaben“: // Opa hat „ZAPPOMAT“ eingetragen und für den achten einfach ein Kästchen dazugemalt.“ EN “"Device with a screen, eight letters": // Grandpa wrote "ZAPOMATIC" and simply drew an extra box for the ninth.” |

### 3. Muster-Liste KI-Klang

Die identischen Pfoten-Ausreden in `P0_HINT_PIX_0230_2` und `P0_HINT_PIX_0235_2` gehören zu den Fassungen des Antennenhinweises. Den trockenen Schluss auf „Ruf“ in beiden erhalten. Beim Mantel hat „On principle“ dagegen denselben Erklärton ohne neue Pointe.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Korrektur als zweiter Satz („kein X. Das ist …“) | 2 | `P0_DACH_MAX_1690`, `P0_DACH_MAX_1820` |
| Benennen als Pointe | 4 | `P0_TREP_MAX_0030`, `P0_DACH_PIX_0420`, `P0_DACH_MAX_1755`, `P0_HINT_PIX_0220_2` |
| Objektansage „Ein/e … . Das/Der/Die/Es …“ | 3 | `P0_TREP_MAX_0110`, `P0_TREP_MAX_0150`, `P0_DACH_MAX_0980` |
| Gefilterte Einschätzung als Schluss („ich glaube, …“) nach einem Satz | 6 | `P0_WOHN_MAX_0175`, `P0_WOHN_MAX_0315`, `P0_TREP_MAX_0025`, `P0_DACH_MAX_0222`, `P0_DACH_MAX_0870`, `P0_INV_MAX_0060` |
| Satzinternes Etikett mit Doppelpunkt | 21 | `P0_WOHN_OPA_0050`, `P0_WOHN_MAX_0335`, `P0_WOHN_MAX_0365`, `P0_TREP_MAX_0065`, `P0_TREP_MAX_0115`, `P0_DACH_OPA_0040`, `P0_DACH_MAX_0120`, `P0_DACH_MAX_0240`, `P0_DACH_MAX_0245`, `P0_DACH_MAX_0367`, `P0_DACH_MAX_0630`, `P0_DACH_MAX_0842`, `P0_DACH_MAX_0935`, `P0_DACH_PIX_0945_2`, `P0_DACH_PIX_0955_2`, `P0_DACH_MAX_0960`, `P0_DACH_MAX_0965`, `P0_DACH_MAX_1635`, `P0_DACH_MAX_1835`, `P0_INV_MAX_0012`, `P0_INV_MAX_0065` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 3 | `P0_DACH_OPA_1364`, `P0_DACH_PIX_0310`, `P0_DACH_OPA_0690` |
| „Und zwar“ als nachgeschobene Präzisierung | 3 | `P0_DACH_PIX_1400`, `P0_DACH_PIX_1170`, `P0_HINT_PIX_0320` |
| Zweite Sprechhälfte mit „das ist ein/e …“ nach Punkt | 2 | `P0_DACH_MAX_0050`, `P0_DACH_OPA_1460` |
| Beobachtung mit „als hätte / als würde …“ | 6 | `P0_WOHN_MAX_0110`, `P0_WOHN_MAX_0125`, `P0_DACH_MAX_0410`, `P0_DACH_MAX_0846`, `P0_DACH_MAX_0943`, `P0_DACH_MAX_1640` |
| Wiederkehrender Auftakt „da komm ich nicht …“ | 2 | `P0_TREP_MAX_0160`, `P0_DACH_MAX_1730` |
| Wiederkehrender Auftakt „ich würde es selbst …“ (gleicher Wortlaut) | 2 | `P0_HINT_PIX_0230_2`, `P0_HINT_PIX_0235_2` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Benennen als Pointe | 6 | `P0_TREP_MAX_0030`, `P0_DACH_PIX_0420`, `P0_DACH_MAX_1755`, `P0_HINT_PIX_0220`, `P0_HINT_PIX_0220_2`, `P0_INV_MAX_0030` |
| Relativierender Zusatz | 2 | `P0_DACH_OPA_0155`, `P0_DACH_MAX_1830` |
| Objektansage „A/An … . It/This/That …“ | 5 | `P0_WOHN_MAX_0140`, `P0_WOHN_MAX_0330`, `P0_TREP_MAX_0110`, `P0_DACH_MAX_0460`, `P0_DACH_MAX_0980` |
| Gefilterte Einschätzung als Schluss nach einem Satz | 6 | `P0_WOHN_MAX_0175`, `P0_WOHN_MAX_0315`, `P0_TREP_MAX_0025`, `P0_DACH_MAX_1470`, `P0_DACH_MAX_0222`, `P0_INV_MAX_0060` |
| Satzinternes Etikett mit Doppelpunkt | 21 | `P0_WOHN_OPA_0050`, `P0_WOHN_MAX_0335`, `P0_WOHN_MAX_0365`, `P0_TREP_MAX_0065`, `P0_TREP_MAX_0115`, `P0_DACH_OPA_0040`, `P0_DACH_MAX_0120`, `P0_DACH_MAX_0240`, `P0_DACH_MAX_0245`, `P0_DACH_MAX_0367`, `P0_DACH_MAX_0630`, `P0_DACH_MAX_0842`, `P0_DACH_MAX_0935`, `P0_DACH_PIX_0945_2`, `P0_DACH_PIX_0955_2`, `P0_DACH_MAX_0960`, `P0_DACH_MAX_0965`, `P0_DACH_MAX_1635`, `P0_DACH_MAX_1835`, `P0_INV_MAX_0012`, `P0_INV_MAX_0065` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 3 | `P0_DACH_OPA_1364`, `P0_DACH_PIX_0310`, `P0_DACH_OPA_0690` |
| „That is all / that’s all“ als Abschluss | 3 | `P0_DACH_MAX_0470`, `P0_INV_MAX_0035`, `P0_INV_MAX_0055` |
| Kommentierte Nebenbemerkung „by the way / incidentally“ | 2 | `P0_DACH_OPA_0140`, `P0_INV_MAX_0025` |
| Zweite Sprechhälfte mit „that is / that’s a/the …“ | 3 | `P0_TREP_MAX_0130`, `P0_DACH_MAX_0050`, `P0_DACH_MAX_1690` |
| Abgesetzter Einwand „At least / Anyway …“ | 2 | `P0_DACH_OPA_0369_2`, `P0_DACH_MAX_1635` |
| Beobachtung mit „as if / as though …“ | 4 | `P0_WOHN_MAX_0110`, `P0_DACH_PIX_0360`, `P0_DACH_MAX_0846`, `P0_DACH_MAX_1640` |
| Wiederkehrender Auftakt „i can't reach it …“ | 2 | `P0_TREP_MAX_0160`, `P0_DACH_MAX_1730` |
| Wiederkehrender Auftakt „i would do it …“ (gleicher Wortlaut) | 2 | `P0_HINT_PIX_0230_2`, `P0_HINT_PIX_0235_2` |
| Wiederkehrender Auftakt „there's a note stuck …“ | 2 | `P0_WOHN_MAX_0335`, `P0_INV_MAX_0065` |

### 4. Wortspiele und Pointen im Englischen

- `P0_DACH_MAX_0960`. „Hits“ verspricht Erfolge. Was Max am Plattentitel schon vor dem Auflegen graust, ist die Art von Musik. Derselbe Titel kommt beim Benutzen wieder. Sprechfassung bzw. UI-Text: A record called “Cheesy Listening for Inventors, Volume 3”. Somewhere out there are two even worse ones.

- `P0_DACH_MAX_1700`. Beim zweiten Kontakt muss derselbe Plattentitel Max vor dem Auflegen warnen. „Cheesy Listening“ spielt hörbar mit „easy listening“ und bereitet „cheesy“ in 1705 vor. Der deutsche Genrebegriff geht in der englischen Ersatzpointe auf. Sprechfassung bzw. UI-Text: “Cheesy Listening for Inventors”. That title’s warning enough. The record stays in its sleeve.

- `P0_WOHN_MAX_0040`. „got comfy“ verliert die mühsam gefundene perfekte Liegeposition. Erst Max’ Größenvergleich zwischen seiner Position auf dem Sofa und dem Dienst an der Wissenschaft macht die Ausrede frech. Sprechfassung bzw. UI-Text: Can’t science come downstairs? I’ve only just found the perfect position on this sofa.

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Zapp-O-Mat / Zap-O-Matic | ZAPPOMAT · Zapp-O-Mat 3000 · Zapp-O-Mat | ZAPOMATIC · Zap-O-Matic 3000 · Zap-O-Matic · Zapp-O-Mat | Im Dialog die Glossarform, bei der Vorstellung mit 3000. Im Kreuzworträtsel entfallen Bindestriche und zählen die Buchstaben. |
| Schwurbelstein / Waffleton | Schwurbelstein | Waffleton | Glossarform. |
| Werbepause / ad break | Werbeblock | ad break | Für die Unterbrechung ad break. Figurenname gesondert geführt. |
| Dosenöffner / tin opener | Dosenöffner | tin opener | Für die Handkurbel tin opener, elektrische Variante mit electric. |
| Dose und Thunfischdose | Dose · Thunfischdose | tin of tuna · tin · tuna tin | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Antenne / aerial | Antenne · Kleiderbügel | aerial · coat hanger · Antenna · wire coat hanger | TV-Antenne aerial, Kleiderbügel coat hanger, die Fühler der Maschine antennae. |
| Keller / cellar | Keller | cellar | Für den Ort cellar, für das Archiv cellar archive. |
| Reisetasche und Fächer | Reisetasche · Pflichtfach | travel bag · mandatory pocket | Pflichtfach im Menü Always packed, Wahlfächer Two free pockets. |
| Bauchtasche | Bauchtasche | hoodie pocket | Empfehlung hoodie pocket für Max’ im Prolog eingeführte Tasche. |
| Schlagerplatte | Schlager für Erfinder, Folge 3 · Schlager für Erfinder | Hits for Inventors, Volume 3 · Hits for Inventors | Cheesy Listening for Inventors, beim ersten Ansehen mit Volume 3. |
| Goldene Fernbedienung | Goldene Fernbedienung | Golden Remote | Als benanntes Artefakt Golden Remote. Ohne Titel im beiläufigen Gespräch normale Kleinschreibung. |
| Ewige Energiezelle | ewige Energiezelle | Eternal Energy Cell | Als benanntes Artefakt Eternal Energy Cell. |
| Drachenei | Drachenei | dragon egg | Drachenei / dragon egg. Ein gewöhnliches Ei darf in der Auflösung egg heißen. |
| Oma und Orakel | Oma | Grandma's · Grandma | Familie Grandma, Orakel Granny. Verwandtschaftsbezeichnung grandmother ist im Satz möglich. |
| Opa und Großvater | Opa · Opas · Großvaters · Großvater | Grandpa's · Grandpa · grandfather's · grandfather | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Pixel | Pixel | Pixel · Pixel's | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max | Max | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Wohnzimmer | Living room | `UI_RAUM_WOHNZIMMER` | UI-Form beibehalten. |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Fernseher | Television | `UI_OBJ_FERNSEHER` | UI-Form beibehalten. |
| Teetasse | Teacup | `UI_OBJ_TEETASSE` | UI-Form beibehalten. |
| Sofa | Sofa | `UI_OBJ_SOFA` | UI-Form beibehalten. |
| Fenster | Window | `UI_OBJ_FENSTER` | UI-Form beibehalten. |
| Treppe | Stairs | `UI_OBJ_TREPPE` | UI-Form beibehalten. |
| Zapp-O-Mat 3000 | Zap-O-Matic 3000 | `UI_OBJ_ZAPP_O_MAT` | UI-Form beibehalten. |
| Werkzeugkiste | Toolbox | `UI_OBJ_WERKZEUGKISTE` | UI-Form beibehalten. |
| Werkbank | Workbench | `UI_OBJ_WERKBANK` | UI-Form beibehalten. |
| Kleiderschrank | Wardrobe | `UI_OBJ_KLEIDERSCHRANK` | UI-Form beibehalten. |
| Kalender | Calendar | `UI_OBJ_KALENDER` | UI-Form beibehalten. |
| Ohrensessel | Wingback chair | `UI_OBJ_OHRENSESSEL` | UI-Form beibehalten. |
| Dachfenster | Skylight | `UI_OBJ_DACHFENSTER` | UI-Form beibehalten. |
| Ausgestopfter Fisch | Stuffed fish | `UI_OBJ_AUSGESTOPFTER_FISCH` | UI-Form beibehalten. |
| Kochbuch | Cookbook | `UI_OBJ_KOCHBUCH` | UI-Form beibehalten. |
| Toaster | Toaster | `UI_OBJ_TOASTER` | UI-Form beibehalten. |
| Opas Staubsauger-Prototyp | Grandpa's vacuum prototype | `UI_OBJ_OPAS_STAUBSAUGER_PROTOTYP` | UI-Form beibehalten. |
| Bodenluke | Floor hatch | `UI_OBJ_BODENLUKE` | UI-Form beibehalten. |
| Dosenöffner | Tin opener | `UI_OBJ_DOSENOEFFNER` | UI-Form beibehalten. |
| Antenne | Aerial | `UI_OBJ_ANTENNE` | UI-Form beibehalten. |
| Opas Reisetasche | Grandpa's travel bag | `UI_OBJ_REISETASCHE` | UI-Form beibehalten. |
| Notizbuch | Notebook | `UI_OBJ_NOTIZBUCH` | UI-Form beibehalten. |
| Ei | Egg | `UI_OBJ_EI` | UI-Form beibehalten. |
| Schrank | Cupboard | `UI_OBJ_BESEN_IM_SCHRANK`, `UI_OBJ_SCHRANK` | UI-Form beibehalten. |
| Schild | Sign | `UI_OBJ_SCHILD`, `UI_OBJ_SCHILD_AM_TOR` | UI-Form beibehalten. |
| Keller | Cellar | `UI_OBJ_AUSGANG_TURMKELLER` | UI-Form beibehalten. |
| Drachenei | Dragon egg | `UI_OBJ_DRACHENEI`, `UI_OBJ_DRACHENEI_NEST` | UI-Form beibehalten. |
| Bauplan | Blueprint | `UI_OBJ_BAUPLAN` | UI-Form beibehalten. |
| Brot | Bread | `UI_OBJ_BROT` | UI-Form beibehalten. |
| Nase | Nose | `UI_OBJ_NASE`, `UI_OBJ_NASE_IM_SAND` | UI-Form beibehalten. |
| Staub | Dust | `UI_OBJ_STAUB` | UI-Form beibehalten. |
| Modell | Model | `UI_OBJ_MODELL_SCHIEFER_TURM` | UI-Form beibehalten. |
| Handy | Phone | `UI_OBJ_HANDY` | UI-Form beibehalten. |
| Deckenlampe | Ceiling lamp | `UI_OBJ_DECKENLAMPE` | UI-Form beibehalten. |
| Ewige Energiezelle | Eternal energy cell | `UI_OBJ_ENERGIEZELLE` | Eternal Energy Cell |
| Himmel | Sky | `UI_OBJ_HIMMEL` | UI-Form beibehalten. |
| Kisten | Crates | `UI_OBJ_KISTEN` | UI-Form beibehalten. |
| Lautsprecher | Speaker | `UI_OBJ_LAUTSPRECHER` | UI-Form beibehalten. |
| Radio | Radio | `UI_OBJ_RADIO` | UI-Form beibehalten. |
| Sonne | Sun | `UI_OBJ_SONNE` | UI-Form beibehalten. |
| Streifen | Stripes | `UI_OBJ_STREIFEN` | UI-Form beibehalten. |
| Tapete | Wallpaper | `UI_OBJ_TAPETE` | UI-Form beibehalten. |
| Empfang | Reception | `UI_RAUM_EMPFANG` | UI-Form beibehalten. |
| Balken | Bars | `UI_OBJ_BALKEN` | UI-Form beibehalten. |
| Goldene Fernbedienung | Golden remote | `UI_OBJ_GOLDENE_FERNBEDIENUNG` | Golden Remote |
| Hebel | Lever | `UI_OBJ_HEBEL` | UI-Form beibehalten. |
| Oma | Grandma | `UI_OBJ_OMA` | UI-Form beibehalten. |
| Lampe | Lamp | `UI_OBJ_LAMPE` | UI-Form beibehalten. |
| Schwurbelstein | Waffleton | `UI_WELTNAME_WELT_1` | UI-Form beibehalten. |
| Stehlampe | Floor lamp | `UI_OBJ_STEHLAMPE` | UI-Form beibehalten. |
| Zeitung | Newspaper | `UI_OBJ_ZEITUNG` | UI-Form beibehalten. |
| Regenschirm | Umbrella | `UI_OBJ_REGENSCHIRM` | UI-Form beibehalten. |
| Mäntel | Coats | `UI_OBJ_MAENTEL` | UI-Form beibehalten. |
| Steckdose | Socket | `UI_OBJ_STECKDOSE` | UI-Form beibehalten. |
| Band | Band | `UI_OBJ_BAND` | UI-Form beibehalten. |

#### Längenregister

5 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `P0_WOHN_MAX_0040` | DE „Kann die Wissenschaft nicht runterkommen? Ich hab gerade die perfekte Liegeposition gefunden.“<br>EN “Can't science come down? I've only just got comfy.” | 93 / 50 | -46,2 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `P0_DACH_MAX_1470` | DE „Danke. Glaube ich zumindest.“<br>EN “Thanks. I think.” | 28 / 16 | -42,9 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `P0_DACH_MAX_1390` | DE „Kommst du mit?“<br>EN “Are you coming along?” | 14 / 21 | +50 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `P0_DACH_PIX_0310` | DE „Wer. Hat. Mich. Geweckt.“<br>EN “Who. Woke. Me.” | 24 / 14 | -41,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `P0_DACH_MAX_0350` | DE „In Lake. Steht drauf.“<br>EN “In brine. It says so on the tin.” | 21 / 32 | +52,4 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `P0_WOHN_OPA_0050` | Opa | Apropos Balken: Das neue WLAN-Passwort liegt hier oben. Auf einem Zettel. Direkt neben mir. | Speaking of bars: the new Wi-Fi password is up here. On a note. Right next to me. |
| `P0_WOHN_MAX_0110` | Max | Opas Fernseher. Der hat tatsächlich einen eigenen Knopf für „Farbe“, als hätte man sich das früher aussuchen müssen. | Grandpa's TV. It actually has its own knob for "Colour", as if you used to have to choose. |
| `P0_WOHN_MAX_0125` | Max | Auf allen anderen Fotos guckt Oma, als hätte jemand was vergessen. Ich hab da so einen Verdacht, wer das sein könnte. | In every other photo Grandma looks like someone forgot something. I have a pretty good idea who that might be. |
| `P0_WOHN_MAX_0140` | Max | Ein sauberes Rechteck im Staub. Da lag Opas Fernbedienung. Ziemlich lange, so wie das aussieht. | A clean rectangle in the dust. That's where Grandpa's remote was. For quite a while, by the looks of it. |
| `P0_WOHN_MAX_0175` | Max | Noch mal „An“. Diesmal brummt er lauter. Ich glaube, er will mir etwas sagen, und ich glaube, es ist „Nein“. | "On" again. This time it hums louder. I think it's trying to tell me something, and I think it's "No". |
| `P0_WOHN_MAX_0315` | Max | Der Schlüssel steckt. Opa schließt nie ab, weil Diebe angeblich keinen Geschmack haben. Ich glaube, er hat recht. | The key's in the lock. Grandpa never locks it, because burglars supposedly have no taste. I think he's right. |
| `P0_WOHN_MAX_0330` | Max | Eine Stehlampe mit Fransen. Sie macht genau so viel Licht, dass man den Staub sieht, aber nicht genug zum Lesen. | A floor lamp with fringes. It gives exactly enough light to see the dust, but not enough to read by. |
| `P0_WOHN_MAX_0335` | Max | Am Fuß klebt ein Zettel: „Nicht ausschalten. Wackelkontakt.“ Seit wann, steht da leider nicht. | There's a note stuck to the base: "Don't switch off. Loose connection." Since when, it sadly doesn't say. |
| `P0_WOHN_MAX_0365` | Max | Senkrecht drei: „Funknetz, vier Buchstaben“. Opa hat „NEIN“ eingetragen. Das erklärt einiges über den Empfang in diesem Haus. | Three down: "Wireless network, four letters". Grandpa wrote "NOPE". That explains a lot about the reception in this house. |
| `P0_TREP_MAX_0025` | Max | Auf der Fensterbank stand mal ein Kaktus. Opa hat ihn jeden Tag gegossen. Ich glaube, daran ist er gestorben. | There used to be a cactus on the windowsill. Grandpa watered it every day. I think that's what killed it. |
| `P0_TREP_MAX_0030` | Max | Jede Stufe knarrt in einer anderen Tonart. Opa nennt das seine Alarmanlage, und sie funktioniert. | Every step creaks in a different key. Grandpa calls it his alarm system, and it works. |
| `P0_TREP_MAX_0065` | Max | Zweite Stufe. Opa ruft von oben: „Das war die dritte!“ Es war die zweite. | Second step. Grandpa shouts from upstairs: "That was the third!" It was the second. |
| `P0_TREP_MAX_0110` | Max | Ein Regenschirm. Der lehnt hier schon immer, und draußen war er, glaub ich, noch nie. | An umbrella. It's always been leaning here, and I don't think it's ever been outside. |
| `P0_TREP_MAX_0115` | Max | Am Griff hängt ein Schild: „Prototyp 2. Nicht öffnen.“ Bei Opa heißt das: Lauf. | There's a tag on the handle: "Prototype 2. Do not open." With Grandpa, that means: run. |
| `P0_TREP_MAX_0130` | Max | Opas Mäntel. Einer für Regen, einer für Sonne und einer für „man weiß ja nie“. Den trägt er am häufigsten. | Grandpa's coats. One for rain, one for sun and one for "you never know". That's the one he wears most. |
| `P0_TREP_MAX_0150` | Max | Eine Deckenlampe mit drei toten Fliegen drin. Die liegen da so ordentlich, als wäre das eine Ausstellung. | A ceiling lamp with three dead flies inside. They're lying there so neatly, it's like an exhibition. |
| `P0_TREP_MAX_0160` | Max | Da komm ich nicht ran. Und ich will die Fliegen auch nicht stören. | I can't reach it. And I don't want to disturb the flies. |
| `P0_DACH_OPA_0040` | Opa | Darf ich vorstellen: der Zapp-O-Mat 3000! Jeder Kanal ist eine eigene Welt. Einmal drehen, und du bist drüben. | May I present: the Zap-O-Matic 3000! Every channel is a world of its own. One turn of the dial and you're over there. |
| `P0_DACH_MAX_0050` | Max | Opa. Das ist ein Fernseher. | Grandpa. That's a TV. |
| `P0_DACH_MAX_0120` | Max | Gegenvorschlag: Für jedes Ding krieg ich ein Viertel vom Passwort. Dann hab ich zwischendurch wenigstens was davon. | Counter-offer: for every thing, I get a quarter of the password. Then at least I get something out of it along the way. |
| `P0_DACH_OPA_0140` | Opa | Ach, übrigens, hast du irgendwo meine Fernbedienung gesehen? Die normale, nicht die goldene. | Oh, by the way, have you seen my remote anywhere? The normal one, not the golden one. |
| `P0_DACH_OPA_0155` | Opa | Seit heute Morgen. Oder seit Dienstag. Wenn man erfindet, vergeht die Zeit hier oben irgendwie anders. | Since this morning. Or since Tuesday. When you're inventing, time passes differently up here somehow. |
| `P0_DACH_OPA_1460` | Opa | Werbung kommt immer, Max. Das ist das Einzige im Fernsehen, auf das man sich seit fünfzig Jahren verlassen kann. | Adverts always come, Max. It's the only thing on TV you've been able to rely on for fifty years. |
| `P0_DACH_MAX_1470` | Max | Danke. Glaube ich zumindest. | Thanks. I think. |
| `P0_DACH_OPA_1364` | Opa | Der Kreis? Ach, der. Das ist … ein Kreis. Kreise sind wichtig. Sie sind rund. Ja. Genau. | The circle? Oh, that. That's … a circle. Circles are important. They're round. Yes. Exactly. |
| `P0_DACH_PIX_1400` | Pixel | Ich komme nirgendwo mit. Ich werde mitgenommen, und zwar, wenn möglich, getragen. | I do not come along. I am taken along, and, where possible, carried. |
| `P0_DACH_MAX_0222` | Max | Ich zieh noch mal. Er wird dabei schwerer. Ich glaube, das macht er absichtlich. | I pull again. He gets heavier while I do it. I think he does that on purpose. |
| `P0_DACH_MAX_0240` | Max | Opas Werkzeugkiste: Schraubenzieher, Draht und eine Rolle Pfefferminz. Opa hat ein ganz eigenes System. | Grandpa's toolbox: screwdrivers, wire and a roll of peppermints. Grandpa has a system all of his own. |
| `P0_DACH_MAX_0245` | Max | Unter dem Draht liegt ein Zettel: „Werkzeug für Notfälle. Und für Pixel.“ Ich glaube, das meint dasselbe. | Under the wire there's a note: "Tools for emergencies. And for Pixel." I think that means the same thing. |
| `P0_DACH_PIX_0310` | Pixel | Wer. Hat. Mich. Geweckt. | Who. Woke. Me. |
| `P0_DACH_PIX_0360` | Pixel | In Lake. Natürlich. Man serviert einem Kater meines Ranges Fisch in Salzwasser, als wäre er ein gewöhnlicher Hafenkater. | In brine. Of course. One serves a cat of my standing fish in salt water, as if he were some common harbour cat. |
| `P0_DACH_MAX_0367` | Max | Bitte sehr: Thunfisch an kaltem Tee, serviert in Opas Teetasse. | Here you go: tuna in a cold tea broth, served in Grandpa's teacup. |
| `P0_DACH_OPA_0369_2` | Opa | Die spül ich dreimal. Mindestens. | I'll wash it three times. At least. |
| `P0_DACH_MAX_0410` | Max | Er ist an, aber er zeigt nichts. Es sieht aus, als hätte ein Ladebildschirm irgendwann einfach aufgegeben. | It's on, but it isn't showing anything. Looks like a loading screen that simply gave up at some point. |
| `P0_DACH_PIX_0420` | Pixel | Das nennt man Schnee, junger Mann. Früher, als das Fernsehen noch Anstand hatte, war nachts irgendwann Sendeschluss. | That is called snow, young man. In the old days, when television still had manners, the programmes ended at some point in the night. |
| `P0_DACH_MAX_0460` | Max | Ein Kleiderbügel aus Draht, ganz ohne Hemd. Er sieht ein bisschen traurig aus. | A wire coat hanger, without any shirt at all. It looks a bit sad. |
| `P0_DACH_MAX_0470` | Max | Wenn ich den hier knicke und da biege … Jetzt sieht er aus wie ein Hase, der Empfang hat. Mehr muss eine Antenne ja nicht können. | If I bend this here and twist that there … Now it looks like a bunny with reception. That's all an aerial needs to do, really. |
| `P0_DACH_MAX_0630` | Max | Und daneben, ganz klein mit Bleistift: „K3 – Schwurbelstein“. | And next to it, very small, in pencil: "Ch3 – Waffleton". |
| `P0_DACH_OPA_0690` | Opa | Halt! Halt, halt! Erst die Tasche! | Stop! Stop, stop! The bag first! |
| `P0_DACH_MAX_0842` | Max | Ich halte ihn gegen das Licht. Opa ruft: „Ich seh das!“ Er sieht es nicht. | I hold it up to the light. Grandpa shouts: "I can see that!" He can't. |
| `P0_DACH_MAX_0846` | Max | Opa. Er strahlt, als hätte er gerade das Rad erfunden. Daneben liegt schon der Bauplan für ein eckiges. | Grandpa. He's beaming as if he'd just invented the wheel. Next to him lies the blueprint for a square one. |
| `P0_DACH_MAX_0870` | Max | Moment, hab ich jetzt eigentlich zugestimmt? Ich glaub nicht, dass ich zugestimmt hab … | Wait, did I actually agree to this? I don't think I agreed to this … |
| `P0_DACH_MAX_0935` | Max | Am Rand hat Opa notiert: „Sonnencreme. Thunfisch. Max?“ Ich stehe also auf einer Packliste. Mit Fragezeichen. | Grandpa's written in the margin: "Sunscreen. Tuna. Max?" So I'm on a packing list. With a question mark. |
| `P0_DACH_MAX_0943` | Max | Opas Staubsauger-Prototyp. Er sieht aus, als würde er lieber Möbel einsaugen als Staub. | Grandpa's vacuum prototype. It looks like it would rather suck up furniture than dust. |
| `P0_DACH_PIX_0945_2` | Pixel | Seitdem gilt zwischen uns eine klare Abmachung: Er bleibt aus, und ich bleibe weg. | Since then there has been a clear agreement between us: it stays off, and I stay away. |
| `P0_DACH_PIX_0955_2` | Pixel | Und darunter, sehr klein und sehr zittrig: „Nicht wieder vergessen.“ Ich finde das rührend. Und verdächtig. | And underneath, very small and very shaky: "Don't forget again." I find that touching. And suspicious. |
| `P0_DACH_MAX_0960` | Max | Eine Platte: „Schlager für Erfinder, Folge 3“. Das heißt, irgendwo gibt es noch zwei, die schlimmer sind. | A record: "Hits for Inventors, Volume 3". Which means there are two more somewhere that are even worse. |
| `P0_DACH_MAX_0965` | Max | Opa hat auf der Hülle ein Lied angekreuzt: „Mein Herz ist ein Lötkolben“. Ich hab jetzt schon Angst vor der Melodie. | Grandpa's ticked a song on the sleeve: "My Heart Is a Soldering Iron". I'm already scared of the tune. |
| `P0_DACH_MAX_0980` | Max | Eine Werkbank voller halb fertiger Erfindungen. Das kommt mir aus meinem Hausaufgaben-Ordner bekannt vor. | A workbench full of half-finished inventions. That looks familiar from my homework folder. |
| `P0_DACH_MAX_1635` | Max | Okay, ich hab doch geblättert. Im Dezember steht bloß „Pixel: Lachs“. Immerhin plant hier jemand voraus. | Okay, I did flip ahead. December just says "Pixel: salmon". At least someone here plans ahead. |
| `P0_DACH_MAX_1640` | Max | Der guckt so vorwurfsvoll, als hätte ich ihn ausgestopft. Den lass ich lieber in Ruhe. | It looks at me so reproachfully, as if I'd stuffed it. I'm leaving it alone. |
| `P0_DACH_MAX_1690` | Max | Ich koche nicht, ich bestelle. Das ist auch eine Kunst, sie wird bloß nicht anerkannt. | I don't cook, I order. That's an art too, it just isn't recognised. |
| `P0_DACH_MAX_1730` | Max | Da komm ich nicht ran. Und draußen ist sowieso nur Wetter. | I can't reach it. And outside there's only weather anyway. |
| `P0_DACH_MAX_1755` | Max | Noch mal geklopft. Opa nennt das Fernsehtechnik von früher. Pixel nennt es Gewalt. | Knocked again. Grandpa calls it old-school TV repair. Pixel calls it violence. |
| `P0_DACH_MAX_1820` | Max | Aufräumen? Ich bin zu Besuch, und Besuch räumt nicht auf. Das ist praktisch ein Gesetz. | Tidy up? I'm a guest, and guests don't tidy. That's practically the law. |
| `P0_DACH_MAX_1830` | Max | Eine Steckdose. Da hängt der ganze Zapp-O-Mat dran, also im Grunde auch die Rettung der Welt. | A socket. The whole Zap-O-Matic is plugged into it, so basically the saving of the world is too. |
| `P0_DACH_MAX_1835` | Max | Daneben hat Opa geschrieben: „230 Volt. Nicht lecken.“ Ich will nicht wissen, für wen das gedacht war. | Grandpa's written next to it: "230 volts. Do not lick." I don't want to know who that was meant for. |
| `P0_DACH_PIX_1170` | Pixel | Ich schlafe, und zwar genau so lange, bis angerichtet ist. In Porzellan. | I am asleep, and I shall stay asleep exactly until dinner is served. In china. |
| `P0_HINT_PIX_0220` | Pixel | Im Schrank deines Großvaters hängt allerlei gebogener Draht. Er nennt das Garderobe. | There is all manner of bent wire hanging in your grandfather's cupboard. He calls it his wardrobe. |
| `P0_HINT_PIX_0220_2` | Pixel | Ich nenne es Material. | I call it supplies. |
| `P0_HINT_PIX_0230_2` | Pixel | Ich würde es selbst tun, aber ich habe Pfoten und einen Ruf. | I would do it myself, but I have paws and a reputation. |
| `P0_HINT_PIX_0235_2` | Pixel | Ich würde es selbst tun, aber ich habe Pfoten und einen Ruf. | I would do it myself, but I have paws and a reputation. |
| `P0_HINT_PIX_0320` | Pixel | Sieh dir den Kalender genauer an, und zwar nicht nur den roten Kreis. | Take a closer look at the calendar, and not just the red circle. |
| `P0_INV_MAX_0012` | Max | Hinten steht: „Nach dem Öffnen rasch verbrauchen.“ Bei Pixel mach ich mir da keine Sorgen. | The back says: "Once opened, consume quickly." With Pixel, I'm not worried about that. |
| `P0_INV_MAX_0025` | Max | Ich hab reingeschaut und sehe mich im Boden spiegeln. Ich sehe hungrig aus. Pixel übrigens auch. | I looked inside and I can see myself reflected in the bottom. I look hungry. So does Pixel, by the way. |
| `P0_INV_MAX_0030` | Max | Ein Dosenöffner. Opa nennt ihn Notfallwerkzeug, Pixel betet ihn vermutlich an. | A tin opener. Grandpa calls it an emergency tool. Pixel probably worships it. |
| `P0_INV_MAX_0035` | Max | Eine Kurbel und ein Zahn. Opa sagt, mehr braucht man nicht im Leben. Opa hat außerdem einen Akkuschrauber. | A crank and a tooth. Grandpa says that's all you need in life. Grandpa also owns a cordless drill. |
| `P0_INV_MAX_0055` | Max | Wenn ich ihn hochhalte, empfange ich vielleicht Radio, Außerirdische oder Opas Lieblingssender. Bei Opa ist das alles dasselbe. | If I hold it up, maybe I'll pick up radio, aliens or Grandpa's favourite station. With Grandpa, that's all the same thing. |
| `P0_INV_MAX_0060` | Max | Opas Reisetasche. Sie riecht nach altem Leder und ganz leicht nach Thunfisch. Ich glaube, Pixel hat schon mal drin geschlafen. | Grandpa's travel bag. It smells of old leather and very faintly of tuna. I think Pixel has slept in it before. |
| `P0_INV_MAX_0065` | Max | Innen klebt ein Zettel: „Max. Nicht verlieren.“ Ich weiß nicht genau, ob die Tasche gemeint ist oder ich. | There's a note stuck inside: "Max. Don't lose." I'm not quite sure whether it means the bag or me. |

**Durchgang A abgeschlossen.**

## Durchgang B · Welt 1 · Schwurbelstein

`4_sprache/2_W1_de_en.csv` · 1.488 Blasen, davon 11 Erzähltext.

### 1. Zusammenfassung

Am Luftschloss hängt ein Wortspiel, das nur mit dem Raumnamen auch in Alwins Antwort funktioniert. Beim Kochlöffel braucht der spätere Rückruf im Finale schon hier seine englische Form. Mehrere englische Hinweise lassen Pixel in Kurzformen fallen. Auf Deutsch tritt er besonders dann als Textkommentator hervor, wenn er seine eigene Spitze relativiert. Geschätzter Anteil mit hörbar schablonenhaftem Ton auf Deutsch 3–5 %, auf Englisch 4–6 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `W1_ANK_TOA_0200` | EN | DE „Vielleicht ist sie auch da oben im Luftschloss. Aber da kommt man nur mit einer Bohnenranke hin. Und wer hat schon eine Bohnenranke.“<br>EN “Maybe she's up there in the castle in the clouds. But you can only get there with a beanstalk. And who has a beanstalk.” | 5, 7 | mittel | Toadi nennt den Raum „castle in the clouds“. Am Raum und in Alwins Antwort heißt er „castle in the air“. Gerade Alwins „So, nowhere“ braucht die Redensart für ein Hirngespinst. | Maybe she’s up there in the castle in the air. You’d need a beanstalk to get up there, though. Who’s got one of those lying about? |
| `W1_HOGG_ALW_0050` | EN | DE „Ah, ein neuer Durchgefallener! Willkommen in Hoggelwarz! Zeig mir deinen Stab, Junge.“<br>EN “Ah, a new dropout! Welcome to Hogglewarz! Show me your wand, boy.” | 4, 6 | mittel | Ein „dropout“ hat die Schule verlassen. Alwin begrüßt den Neuen ausdrücklich als jemanden, der durchgefallen ist. Das ist die verkehrte Aufnahmequalifikation. | Ah, another one who’s failed! Welcome to Hogglewarz! Let’s see your wand, lad. |
| `W1_DORF_MAX_0305` | DE + EN | DE „Auf einem Stein am Weg ist ein Smiley eingeritzt, mit Hauern. Ich nehm das jetzt einfach mal als freundliches Willkommen.“<br>EN “Someone's carved a smiley into a stone by the path, with tusks. I'm just going to take that as a friendly welcome.” | 1, 4 | mittel | „mit Hauern“ hängt am Einritzen. EN kann sogar bedeuten, jemand habe seine Hauer als Werkzeug benutzt. Die Hauer gehören zum Smiley. | DE „Auf einem Stein am Weg grinst mich ein eingeritzter Smiley an. Mit Hauern. Ich nehm das jetzt einfach mal als freundliches Willkommen.“ EN “Someone’s carved a smiley face with tusks into a stone by the path. I’m just going to take that as a friendly welcome.” |
| `W1_HOGG_PIX_0020_2` | EN | DE „Dieser Besen hat offensichtlich keine Kinderstube, und ich werde mich bei seinem Hersteller beschweren.“<br>EN “This broom clearly has no upbringing, and I shall complain to its manufacturer.” | 4, 5 | mittel | „has no upbringing“ klingt übersetzt. Pixel unterstellt dem Besen fehlende Manieren und verwechselt dabei absichtlich Erziehung und Herstellung. | Did nobody ever teach this broom any manners? Its manufacturer shall be hearing from me. |
| `W1_HOGG_MAX_0830` | EN | DE „„Kräuterkunde: ungenügend. Zaubertränke: ungenügend. Bosheit: befriedigend.“ Und eine Notiz: „Für meinen Mo-Knuddel, stolz!““<br>EN “"Herbology: fail. Potions: fail. Malice: satisfactory." And a note: "For my Mo-Cuddles, proud!"” | 4, 7 | mittel | „For my Mo-Cuddles, proud!“ klingt wie eine Vokabel in der falschen Spalte. Die persönliche Widmung muss auch im Englischen den Kosenamen als Passwortteil absetzen. | “Herbology: fail. Potions: fail. Malice: satisfactory.” And someone’s written underneath, “For my Mo-Cuddles. So proud of you!” |
| `W1_HOGG_MAX_0570` | EN | DE „Den Löffel zum Rühren nehmen? Nein, der ist jetzt ein Zauberstab, da kleben Erwartungen dran. Und Käse.“<br>EN “Use the spoon for stirring? No, it's a magic wand now, there are expectations stuck to it. And cheese.” | 4, 5 | mittel | „expectations stuck to it“ ist vor dem Käse keine vertraute Wendung. „weighing it down“ lässt Erwartungen und Käse im selben Bild landen. | Stir it with the spoon? It’s a magic wand now. It’s got the weight of all those expectations on it. And the cheese. |
| `W1_ANK_PIX_0240` | DE + EN | DE „Ich gehe dorthin, wo es nach Käse riecht. Dass das zufällig die Kneipe ist, ist nicht meine Schuld, sondern die der Kneipe.“<br>EN “I go where it smells of cheese. That it happens to be the pub is not my fault, it is the pub's.” | 2, 3, 4 | mittel | Ein vorangestellter Dass-Satz, die Schuldumkehr und das wiederholte Lokal machen Pixels Rechtfertigung schwer sprechbar. EN zieht sogar „That it happens to be“ mit. | DE „Ich folge dem Duft von Käse. Wenn wir dabei zufällig in der Kneipe landen, beschwer dich bitte beim Wirt.“ EN “I follow my nose wherever there is cheese. Should that happen to land us in the pub, kindly take it up with the landlord.” |
| `W1_BERG_PIX_0135_2` | EN | DE „Das ist wahre Größe. Wenn er jetzt noch anfängt zu schnurren, trete ich zurück.“<br>EN “That is true greatness. If he starts purring now, I'm stepping down.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | That is true greatness. If he starts purring now, I am stepping down. |
| `W1_HINT_PIX_0315` | EN | DE „Der Troll will drei Ziegen, und wir haben nicht mehr null. Ich bin fast stolz.“<br>EN “The troll wants three goats, and we no longer have zero. I'm almost proud.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | The troll wants three goats, and we no longer have zero. I am almost proud. |
| `W1_HINT_PIX_0414` | EN | DE „Der Troll ist ein Paragrafenreiter. Paragraf 1 hast du gelesen, er kennt ihn auswendig. Halt dich dran.“<br>EN “The troll is a stickler for rules. You've read paragraph 1, he knows it by heart. Stick to it.” | 2, 4, 7 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. Die Satzung im Notizbuch verwendet außerdem „Clause 1“. | The troll is a stickler for rules. You have read clause one. He knows it by heart. Do as it says. |
| `W1_HINT_PIX_0415` | EN | DE „Die Ziegen müssen ihren Text sagen. Welchen, steht auf dem Schild, und Ziegen lesen nicht.“<br>EN “The goats have to say their lines. Which ones is on the sign, and goats don't read.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. „Which ones is on the sign“ lässt zudem einen Singular auf den Plural folgen. | The goats have to say their lines. The sign tells you which ones, and goats do not read. |
| `W1_HINT_PIX_0020` | EN | DE „Wir sind hier fremd. Fremde fragen im Märchen immer zuerst in der Taverne.“<br>EN “We're strangers here. In fairy tales, strangers always ask at the tavern first.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | We are strangers here. In fairy tales, strangers always ask at the tavern first. |
| `W1_HINT_PIX_0030` | EN | DE „Die Brücke ist frei. Dahinter fängt der Zauberwald an. Ich gehe da nicht gern rein, aber du hast ja mich.“<br>EN “The bridge is clear. The enchanted forest starts beyond it. I don't like going in there, but you've got me.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | The bridge is clear. The enchanted forest starts on the far side. I dislike going in there, but at least you have me. |
| `W1_HINT_PIX_0040` | EN | DE „Die Ranke reicht bis in die Wolken. Oben steht ein Schloss, und in Schlössern wohnen Prinzessinnen. Kletter.“<br>EN “The beanstalk reaches the clouds. There's a castle up there, and princesses live in castles. Climb.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | The beanstalk reaches the clouds. There is a castle up there, and princesses live in castles. Climb. |
| `W1_WECH_MAX_0106` | EN | DE „Pixel. Seit wir im Fernseher sind, tut er, als wär das hier sein Revier. Zu Hause macht er das allerdings auch.“<br>EN “Pixel. Ever since we got into the TV, he acts like this is his territory. To be fair, he does that at home too.” | 4 | mittel | Seit dem Eintritt in den Fernseher dauert Pixels Verhalten an. Das einfache Präsens nach „Ever since“ folgt dem Deutschen. Max’ Nachtrag über zu Hause ist die Pointe. | Pixel. He’s been acting like he owns the place ever since we got into the telly. Mind you, he does that at home too. |
| `W1_STAB_MAX_0550` | EN | DE „Klebt. Ich nenne das eine Bindung.“<br>EN “Sticky. I call that a bond.” | 5, 7 | mittel | Dies ist die erste Hälfte des Löffel-Rückrufs im Finale. Max darf den Küchenbegriff hier prägen, damit man ihn bei der Ofentür wiedererkennt. | Sticky. That’s what I call a binding agent. |
| `W1_BRUE_WAL_1230` | EN | DE „Dann bist du vorsorglich angehalten. Das Schild dort erklärt alles. Geh hin, ich lese mit. Laut und mit Betonung, so will es die Satzung.“<br>EN “Then you're stopped as a precaution. The sign there explains it all. Go on, I'll read along. Out loud and with feeling, as the charter says.” | 4, 7 | mittel | Das am Schild benannte Regelwerk heißt „Fairy Tale Statutes“. Bei der Aufforderung zum Vorlesen wechselt Waldemar zu „charter“. Sein Amtsdeutsch braucht gerade den Namen der Vorschrift, deren Vortrag er überwacht. | DE „Dann bist du vorsorglich angehalten. Das Schild dort erklärt alles. Geh hin, ich lese mit. // Laut und mit Betonung, so will es die Satzung.“ EN “In that case I’m stopping you as a precaution. That sign explains everything. Go on, I’ll read along. // Aloud and with feeling, as the statutes require.” |
| `W1_BRUE_WAL_0260` | EN | DE „Nichts! Schlager! Marschmusik! Trollmusik!“<br>EN “Nothing! Folk songs! Marching music! Troll music!” | 4, 5 | mittel | Schlager werden zu Volksliedern. Damit ändert sich Waldemars demonstrativ vorgetragener Musikgeschmack vor dem peinlichen Eingeständnis zu Musicals. „Cheesy pop“ nimmt auch den Ton der Erfinderplatte aus dem Prolog auf. | Nothing! Cheesy pop! Marching music! Troll music! |
| `W1_INV_PIX_0035_2` | DE + EN | DE „Ich lege mich gleich darauf, sobald du nicht hinsiehst. Aus Rache, sozusagen.“<br>EN “I shall lie on it as soon as you are not looking. Out of revenge, so to speak.” | 2, 3 | niedrig | Nach der Rachedrohung nimmt dasselbe Absicherungswort wie in anderen Pixel-Blasen der Stimme die Gewissheit. Hier hat er mit dem Vorleger eine persönliche Rechnung offen. | DE „Sobald du wegsiehst, lege ich mich darauf. Diesem Fell bin ich noch etwas schuldig.“ EN “The moment you look away, I shall lie on it. I owe that rug a little something.” |
| `W1_HOGG_MAX_0940` | DE + EN | DE „Eine Flasche pro Versuch. Wenn ich zwei auf einmal reinkippe, kommt bestimmt kein Trank raus, sondern Chaos.“<br>EN “One bottle per go. If I tip two in at once, I bet I won't get a potion, just chaos.” | 1, 3 | niedrig | Das Gegenwort „Chaos“ bleibt abstrakt, wo Max gerade über einem Kessel mit zwei Flaschen steht. In EN hängt der gleiche Gegensatz am Satzende. | DE „Eine Flasche pro Versuch. Wenn ich zwei auf einmal reinkippe, können wir unseren Trank gleich von der Decke kratzen.“ EN “One bottle per go. Tip two in together and we’ll be scraping our potion off the ceiling.” |
| `W1_TAV_PIX_0280` | DE + EN | DE „„Auf Anfrage“ heißt in jeder Taverne der Welt: ganz hinten im Keller, hinter den Rüben, unter den Spinnweben.“<br>EN “"On request" means the same in every tavern in the world: right at the back of the cellar, behind the turnips, under the cobwebs.” | 6 | niedrig | Die englische Einzelperiode hat 129 Zeichen. Die Systemspezifikation setzt für einen Einzelsatz 120 an. Dieselbe Zäsur in beiden Sprachen trennt Pixels Übersetzung des Speisekartenjargons von der Wegbeschreibung zu den Spinnweben. | DE „„Auf Anfrage“ heißt in jeder Taverne der Welt: // ganz hinten im Keller, hinter den Rüben, unter den Spinnweben.“ EN “"On request" means the same in every tavern in the world: // right at the back of the cellar, behind the turnips, under the cobwebs.” |

### 3. Muster-Liste KI-Klang

Bei der Ziegensprache ist Wiederholung ein Hinweis auf Pixels Fähigkeit. Im Vorleger-Monolog schwächt „so to speak“ seinen Anspruch auf Rache. Die Relativierungen im Monolog, in der Dorfzeile und im Minka-Hinweis stehen mit ihrem genauen Wortlaut im Register.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Gegensatz mit „sondern“ oder „weder … noch“ | 3 | `W1_ANK_PIX_0240`, `W1_TAV_PIX_1450_2`, `W1_HOGG_MAX_0940` |
| Korrektur als zweiter Satz („kein X. Das ist …“) | 14 | `W1_DORF_MAX_0950`, `W1_SCHM_SCH_0730`, `W1_STAB_STA_0280`, `W1_STAB_MAX_0480`, `W1_BRUE_WAL_0620`, `W1_WASS_MAX_0090`, `W1_WALD_PIX_0040`, `W1_WALD_PIX_0540_2`, `W1_LUFT_PIX_0460`, `W1_BERG_MAX_0670`, `W1_WECH_PIX_0020`, `W1_ABS_GRI_0200`, `W1_HINT_PIX_0315`, `W1_HINT_PIX_0530` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 12 | `W1_DORF_PIX_0230_2`, `W1_DORF_PIX_0420_2`, `W1_DORF_TOA_1200`, `W1_TAV_PIX_0280_2`, `W1_STAB_PIX_0120_2`, `W1_BRUE_PIX_0660_2`, `W1_WALD_PIX_0040`, `W1_WALD_PIX_0430`, `W1_THRO_PIX_0590_2`, `W1_INV_PIX_0105`, `W1_INV_PIX_0145_2`, `W1_HINT_PIX_0530` |
| Benennen als Pointe | 2 | `W1_STAB_STA_0240_2`, `W1_STAB_MAX_0550` |
| Zugabe „aus Prinzip / grundsätzlich“ | 3 | `W1_ANK_PIX_0040`, `W1_TAV_PIX_0130_2`, `W1_TAV_HUM_0540` |
| Relativierender Zusatz | 6 | `W1_DORF_PIX_0420_2`, `W1_HOGG_MAX_0720`, `W1_SMAU_MAX_0145`, `W1_WECH_MAX_0060`, `W1_INV_PIX_0035_2`, `W1_HINT_PIX_0121` |
| Objektansage „Ein/e … . Das/Der/Die/Es …“ | 31 | `W1_ANK_PIX_0160`, `W1_DORF_MAX_0150`, `W1_DORF_MAX_0155`, `W1_DORF_MAX_0320`, `W1_DORF_MAX_0348`, `W1_TAV_MAX_0180`, `W1_TAV_MAX_0240`, `W1_TAV_MAX_0770`, `W1_TAV_MAX_1422`, `W1_SCHM_MAX_0010`, `W1_STAB_MAX_0015`, `W1_STAB_MAX_0030`, `W1_STAB_MAX_0060`, `W1_STAB_MAX_0080`, `W1_STAB_STA_0280`, `W1_HOGG_MAX_0860`, `W1_BRUE_MAX_0030`, `W1_BRUE_MAX_0090`, `W1_WASS_MAX_0110`, `W1_WALD_MAX_0150`, `W1_LUFT_MAX_0090`, `W1_BERG_MAX_0080`, `W1_BERG_MAX_0110`, `W1_TURM_MAX_0110`, `W1_TURM_MAX_0335`, `W1_SMAU_MAX_0020`, `W1_SMAU_MAX_0235`, `W1_INV_MAX_0020`, `W1_INV_PIX_0035`, `W1_INV_MAX_0100`, `W1_INV_MAX_0130` |
| Gefilterte Einschätzung als Schluss („ich glaube, …“) nach einem Satz | 5 | `W1_DORF_PIX_1310`, `W1_HOGG_ALW_0850`, `W1_WALD_MAX_0087`, `W1_WECH_MAX_0100`, `W1_INV_MAX_0025` |
| Satzinternes Etikett mit Doppelpunkt | 90 | `W1_ANK_PIX_0051_2`, `W1_ANK_PIX_0220_2`, `W1_DORF_MAX_0110`, `W1_DORF_MAX_0150`, `W1_DORF_MAX_0165`, `W1_DORF_MAX_0180`, `W1_DORF_MAX_0180_2`, `W1_DORF_MAX_0245`, `W1_DORF_MAX_0265`, `W1_DORF_MAX_0290`, `W1_DORF_PIX_0340_2`, `W1_DORF_PIX_0345`, `W1_DORF_PIX_0810`, `W1_DORF_PIX_0810_2`, `W1_DORF_MAX_0910`, `W1_TAV_MAX_0115`, `W1_TAV_MAX_0125`, `W1_TAV_MAX_0170`, `W1_TAV_MAX_0175`, `W1_TAV_MAX_0205`, `W1_TAV_MAX_0210`, `W1_TAV_MAX_0225`, `W1_TAV_MAX_0270`, `W1_TAV_MAX_0275`, `W1_TAV_PIX_0280`, `W1_TAV_MAX_0295`, `W1_TAV_MAX_0785`, `W1_TAV_MAX_1120`, `W1_TAV_PIX_1470_2`, `W1_STAB_MAX_0045`, `W1_STAB_PIX_0740`, `W1_HOGG_MAX_0115`, `W1_HOGG_MAX_0125`, `W1_HOGG_MAX_0205`, `W1_HOGG_ALW_0320`, `W1_HOGG_ALW_0580`, `W1_HOGG_ALW_0610`, `W1_HOGG_MAX_0830`, `W1_HOGG_MAX_0890`, `W1_BRUE_MAX_0035`, `W1_BRUE_WAL_0050`, `W1_BRUE_WAL_0050_2`, `W1_BRUE_WAL_0060`, `W1_BRUE_MAX_0105`, `W1_BRUE_GRA_0110`, `W1_BRUE_WAL_0220`, `W1_BRUE_WAL_0266`, `W1_BRUE_WAL_0700`, `W1_BRUE_WAL_0770`, `W1_BRUE_WAL_1000`, `W1_BRUE_WAL_1070`, `W1_WASS_MAX_0065`, `W1_WASS_PIX_0155_2`, `W1_WALD_MAX_0080`, `W1_WALD_MAX_0095`, `W1_WALD_MAX_0155`, `W1_WALD_MAX_0165`, `W1_WALD_WAL_0500`, `W1_WALD_MAX_0530`, `W1_WALD_WAL_0550`, `W1_LUFT_PIX_0020_2`, `W1_LUFT_MAX_0060`, `W1_LUFT_SPI_0120`, `W1_LUFT_MAK_0490`, `W1_BERG_MAX_0025`, `W1_BERG_MAX_0035`, `W1_BERG_MAX_0055`, `W1_BERG_MAX_0150`, `W1_BERG_GRI_0610`, `W1_TURM_PIX_0150_2`, `W1_TURM_PIX_0220_2`, `W1_TURM_MAX_0300`, `W1_SMAU_MAX_0125`, `W1_SMAU_MAX_0135`, `W1_THRO_MAX_0110`, `W1_THRO_MAX_0125`, `W1_THRO_MAX_0135`, `W1_THRO_MAX_0580`, `W1_THRO_ZEL_0620`, `W1_INV_MAX_0045`, `W1_INV_MAX_0055`, `W1_INV_MAX_0110`, `W1_INV_MAX_0165`, `W1_INV_PIX_0175_2`, `W1_ABS_ZEL_0020`, `W1_ABS_WAL_0030`, `W1_ABS_ALW_0080`, `W1_ABS_ROT_0170`, `W1_HINT_PIX_1020`, `W1_HINT_PIX_9995` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 58 | `W1_ANK_TOA_0100`, `W1_DORF_BRU_0710`, `W1_DORF_BRU_0780`, `W1_DORF_BRU_0830`, `W1_DORF_TOA_0880`, `W1_TAV_HUM_0600`, `W1_TAV_GOL_0720`, `W1_TAV_GOL_0740`, `W1_TAV_GOL_0760`, `W1_TAV_GOL_0800`, `W1_TAV_PIX_0970_2`, `W1_TAV_GOL_1110`, `W1_TAV_GOL_1210_2`, `W1_TAV_PIX_1450`, `W1_SCHM_PIX_0020`, `W1_SCHM_SCH_0140`, `W1_SCHM_SCH_0280`, `W1_STAB_STA_0110`, `W1_STAB_MAX_0580`, `W1_STAB_MAX_0590`, `W1_HOGG_ALW_0820`, `W1_BRUE_WAL_0260`, `W1_BRUE_WAL_0300`, `W1_BRUE_WAL_0460_2`, `W1_BRUE_WAL_0480`, `W1_BRUE_PIX_0500`, `W1_BRUE_WAL_0510`, `W1_BRUE_WAL_0520`, `W1_BRUE_WAL_0670`, `W1_WALD_ROT_0260`, `W1_WALD_ROT_0280`, `W1_WALD_WAL_0460`, `W1_WALD_ROT_0740`, `W1_LUFT_SPI_0100`, `W1_LUFT_MAK_0180`, `W1_LUFT_ZEL_0190`, `W1_LUFT_MAX_0830`, `W1_LUFT_MAK_0450`, `W1_LUFT_ZEL_0580`, `W1_LUFT_ZEL_0740`, `W1_BERG_GRI_0180`, `W1_BERG_GRI_0340`, `W1_BERG_GRI_0400`, `W1_BERG_GRI_0420`, `W1_BERG_GRI_0605`, `W1_SMAU_GRI_0070`, `W1_SMAU_PIX_0090_2`, `W1_SMAU_SMA_0320`, `W1_SMAU_SMA_0380`, `W1_SMAU_SMA_0400`, `W1_SMAU_HUM_0530`, `W1_SMAU_TUE_0720`, `W1_SMAU_TUE_0730`, `W1_THRO_MOD_0190`, `W1_THRO_MOD_0220`, `W1_THRO_MAX_0370`, `W1_ABS_ROT_0180`, `W1_HINT_PIX_0830` |
| „Und zwar“ als nachgeschobene Präzisierung | 23 | `W1_DORF_PIX_0230`, `W1_DORF_PIX_1310`, `W1_TAV_PIX_0130_2`, `W1_TAV_PIX_0190_2`, `W1_TAV_MAX_0310`, `W1_TAV_MAX_1520`, `W1_STAB_PIX_0570`, `W1_STAB_MAX_0580`, `W1_HOGG_MAX_0137`, `W1_HOGG_MAX_0210`, `W1_HOGG_PIX_0220_2`, `W1_HOGG_PIX_0990`, `W1_HOGG_PIX_0650`, `W1_BRUE_PIX_0160_2`, `W1_BRUE_PIX_0500_2`, `W1_WALD_PIX_0040`, `W1_LUFT_MAX_0010`, `W1_LUFT_MAX_0055`, `W1_LUFT_PIX_0590_2`, `W1_BERG_PIX_0060`, `W1_TURM_MAX_0337`, `W1_THRO_PIX_0570`, `W1_INV_PIX_0175` |
| „ich bin …, kein …“ als Positionsbestimmung | 3 | `W1_BRUE_WAL_0280`, `W1_BERG_GRI_0380`, `W1_HINT_PIX_0230` |
| Zweite Sprechhälfte mit „das ist ein/e …“ nach Punkt | 14 | `W1_DORF_MAX_0130`, `W1_DORF_MAX_0275`, `W1_DORF_PIX_0340`, `W1_DORF_MAX_0950`, `W1_TAV_HUM_1270`, `W1_STAB_MAX_0030`, `W1_STAB_STA_0280`, `W1_BRUE_WAL_0620`, `W1_BRUE_WAL_0770`, `W1_BERG_MAX_0090`, `W1_BERG_MAX_0670`, `W1_SMAU_SMA_0620`, `W1_INV_PIX_0035`, `W1_INV_PIX_0075` |
| Beobachtung mit „als hätte / als würde …“ | 10 | `W1_DORF_MAX_0320`, `W1_TAV_MAX_0180`, `W1_TAV_MAX_0250`, `W1_TAV_MAX_1422`, `W1_STAB_MAX_0095`, `W1_BRUE_MAX_0150`, `W1_WALD_MAX_0170`, `W1_BERG_MAX_0095`, `W1_THRO_MAX_0170`, `W1_INV_MAX_0120` |
| Gegensatz in zwei parallel eröffneten Sätzen („Das ist … Das ist …“) | 10 | `W1_DORF_MAX_0950`, `W1_TAV_GOL_1130`, `W1_BRUE_WAL_0620`, `W1_BRUE_WAL_0770`, `W1_WALD_PIX_0540_2`, `W1_LUFT_PIX_0460`, `W1_BERG_MAX_0670`, `W1_THRO_MOD_0270`, `W1_THRO_MOD_0340`, `W1_ABS_GRI_0200` |
| Einzelwort bzw. Wendung „irgendwie“ | 3 | `W1_HOGG_MAX_0720`, `W1_SMAU_MAX_0145`, `W1_WECH_MAX_0060` |
| Einzelwort bzw. Wendung „sozusagen“ | 2 | `W1_INV_PIX_0035_2`, `W1_HINT_PIX_0121` |
| Wiederkehrender Auftakt „was ist mit der …“ | 4 | `W1_TAV_MAX_0620`, `W1_STAB_MAX_0270`, `W1_LUFT_MAX_0280`, `W1_SMAU_MAX_0350` |
| Wiederkehrender Auftakt „danke max aber die …“ | 3 | `W1_WASS_TOA_0020`, `W1_LUFT_TOA_0600`, `W1_THRO_TOA_0540` |
| Wiederkehrender Auftakt „macht dich das glücklich …“ (gleicher Wortlaut) | 3 | `W1_SMAU_SMA_0510`, `W1_SMAU_SMA_0560`, `W1_SMAU_SMA_0590` |
| Wiederkehrender Auftakt „mo knuddel puddi bärchen …“ | 3 | `W1_SMAU_MAX_0760`, `W1_THRO_MAX_0350`, `W1_HINT_PIX_1131` |
| Wiederkehrender Auftakt „wechsel zu mir und …“ | 3 | `W1_HINT_PIX_0131`, `W1_HINT_PIX_1122`, `W1_HINT_PIX_1132` |
| Wiederkehrender Auftakt „auf der rückseite steht …“ | 2 | `W1_TAV_MAX_0295`, `W1_WALD_MAX_0095` |
| Wiederkehrender Auftakt „auf der rückseite von …“ | 2 | `W1_TAV_MAX_0225`, `W1_BERG_MAX_0035` |
| Wiederkehrender Auftakt „den nehm ich mit …“ | 2 | `W1_DORF_MAX_0210`, `W1_TAV_MAX_1410` |
| Wiederkehrender Auftakt „der herr vom turm …“ | 2 | `W1_BERG_GRI_0322`, `W1_BERG_GRI_0650` |
| Wiederkehrender Auftakt „der troll ist ein …“ | 2 | `W1_HINT_PIX_0411`, `W1_HINT_PIX_0414` |
| Wiederkehrender Auftakt „der troll will drei …“ | 2 | `W1_HINT_PIX_0310`, `W1_HINT_PIX_0315` |
| Wiederkehrender Auftakt „die besen fegen smaugis …“ | 2 | `W1_TURM_MAX_0310`, `W1_SMAU_PIX_0810` |
| Wiederkehrender Auftakt „die brücke ist frei …“ | 2 | `W1_BRUE_WAL_1000`, `W1_HINT_PIX_0030` |
| Wiederkehrender Auftakt „die rosen öffnen sich …“ | 2 | `W1_WALD_NAR_0510`, `W1_HINT_PIX_0710` |
| Wiederkehrender Auftakt „die ziegen müssen ihren …“ | 2 | `W1_HINT_PIX_0412`, `W1_HINT_PIX_0415` |
| Wiederkehrender Auftakt „ein drache mit kopftuch …“ | 2 | `W1_SMAU_MAX_0020`, `W1_SMAU_MAX_0210` |
| Wiederkehrender Auftakt „ein kochlöffel aus holz …“ | 2 | `W1_STAB_MAX_0060`, `W1_INV_MAX_0020` |
| Wiederkehrender Auftakt „er sitzt auf einem …“ | 2 | `W1_TAV_MAX_0060`, `W1_THRO_PIX_0710` |
| Wiederkehrender Auftakt „etwas das hoch hinaus …“ | 2 | `W1_DORF_MAX_0840`, `W1_DORF_BRU_0850` |
| Wiederkehrender Auftakt „flasche drei nicht am …“ | 2 | `W1_HOGG_MAX_0770`, `W1_HOGG_MAX_0772` |
| Wiederkehrender Auftakt „friss mich doch wenn …“ | 2 | `W1_BRUE_MAX_0650_2`, `W1_BRUE_WAL_0810` |
| Wiederkehrender Auftakt „friss mich nicht mein …“ | 2 | `W1_BRUE_MAX_0650`, `W1_BRUE_WAL_0740` |
| Wiederkehrender Auftakt „ich fühle mich gleichzeitig …“ | 2 | `W1_HOGG_PIX_0920_2`, `W1_TURM_PIX_0100_2` |
| Wiederkehrender Auftakt „ich hab das ei …“ | 2 | `W1_SMAU_MAX_0645`, `W1_THRO_MAX_0580` |
| Wiederkehrender Auftakt „ich hab dir alles …“ | 2 | `W1_ABS_TOA_0100`, `W1_ABS_SCH_0150` |
| Wiederkehrender Auftakt „ich habe dir alles …“ | 2 | `W1_ABS_ALW_0070`, `W1_ABS_SMA_0130` |
| Wiederkehrender Auftakt „ich habe noch einmal …“ | 2 | `W1_DORF_PIX_0125`, `W1_WALD_PIX_0105` |
| Wiederkehrender Auftakt „ich lege mich gleich …“ | 2 | `W1_BRUE_PIX_1110_2`, `W1_INV_PIX_0035_2` |
| Wiederkehrender Auftakt „ich spreche fließend ziegisch …“ | 2 | `W1_BRUE_PIX_0640`, `W1_BRUE_PIX_0670` |
| Wiederkehrender Auftakt „ich wollte nur dass …“ | 2 | `W1_WASS_PIX_0155_2`, `W1_THRO_MOD_0380` |
| Wiederkehrender Auftakt „und das sage ich …“ | 2 | `W1_DORF_PIX_0230_2`, `W1_DORF_PIX_0420_2` |
| Wiederkehrender Auftakt „unter der brücke läuft …“ | 2 | `W1_BRUE_PIX_1120`, `W1_HINT_PIX_0720` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Negative Gegenüberstellung mit „not … but“, „neither … nor“ oder „not X, [it is] Y“ | 19 | `W1_ANK_PIX_0020_2`, `W1_ANK_PIX_0240`, `W1_DORF_PIX_0120_2`, `W1_TAV_PIX_1450_2`, `W1_SCHM_PIX_0300_2`, `W1_STAB_MAX_0410`, `W1_STAB_PIX_0490_2`, `W1_BRUE_MAX_0190`, `W1_BRUE_WAL_0260_2`, `W1_BRUE_WAL_0810`, `W1_WALD_PIX_0040_2`, `W1_WALD_PIX_0135_2`, `W1_TURM_PIX_0180_2`, `W1_SMAU_MAX_0125`, `W1_SMAU_MAX_0150`, `W1_SMAU_MAX_0170`, `W1_THRO_PIX_0145_2`, `W1_INV_PIX_0095`, `W1_HINT_PIX_0622` |
| Korrektur als zweiter Satz | 10 | `W1_DORF_PIX_0340`, `W1_DORF_PIX_1320`, `W1_HOGG_PIX_0990`, `W1_WALD_PIX_0040`, `W1_WALD_ROT_0190`, `W1_WALD_PIX_0540_2`, `W1_WALD_PIX_0720_2`, `W1_LUFT_PIX_0460`, `W1_WECH_PIX_0020`, `W1_HINT_PIX_0530` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 9 | `W1_DORF_PIX_0230_2`, `W1_DORF_PIX_0420_2`, `W1_TAV_PIX_0280_2`, `W1_STAB_PIX_0740_2`, `W1_BRUE_PIX_0660_2`, `W1_WALD_PIX_0040`, `W1_WALD_PIX_0430`, `W1_THRO_PIX_0590_2`, `W1_HINT_PIX_0530` |
| Benennen als Pointe | 4 | `W1_DORF_PIX_0400`, `W1_TAV_MAX_0565`, `W1_STAB_STA_0240_2`, `W1_STAB_MAX_0550` |
| Zugabe „on principle / as a matter of principle“ | 2 | `W1_TAV_PIX_0130_2`, `W1_TAV_HUM_0540` |
| Relativierender Zusatz | 16 | `W1_ANK_MAX_0050`, `W1_DORF_MAX_0150`, `W1_DORF_PIX_0420_2`, `W1_TAV_PIX_0380_2`, `W1_TAV_HUM_0560`, `W1_TAV_PIX_1610`, `W1_SCHM_MAX_0440`, `W1_HOGG_MAX_0720`, `W1_WASS_PIX_0050_2`, `W1_BERG_MAX_0830`, `W1_SMAU_MAX_0145`, `W1_WECH_MAX_0060`, `W1_INV_PIX_0015_2`, `W1_INV_PIX_0035_2`, `W1_HINT_PIX_0121`, `W1_HINT_PIX_0920` |
| Werbliche oder pathetische Vokabel | 3 | `W1_TAV_PIX_0280_2`, `W1_WALD_PIX_0440_2`, `W1_LUFT_PIX_0130_2` |
| Objektansage „A/An … . It/This/That …“ | 22 | `W1_DORF_MAX_0150`, `W1_DORF_MAX_0320`, `W1_DORF_MAX_0348`, `W1_DORF_MAX_0390`, `W1_TAV_MAX_0180`, `W1_TAV_MAX_0770`, `W1_SCHM_MAX_0010`, `W1_SCHM_PIX_0300`, `W1_STAB_MAX_0030`, `W1_STAB_MAX_0085`, `W1_STAB_MAX_0410`, `W1_STAB_MAX_0440`, `W1_STAB_MAX_0560`, `W1_HOGG_MAX_0860`, `W1_WASS_MAX_0120`, `W1_LUFT_MAX_0090`, `W1_BERG_MAX_0080`, `W1_TURM_MAX_0090`, `W1_INV_MAX_0030`, `W1_INV_PIX_0035`, `W1_INV_MAX_0130`, `W1_HINT_PIX_0810` |
| Gefilterte Einschätzung als Schluss nach einem Satz | 10 | `W1_DORF_TOA_0542`, `W1_DORF_MAX_0760`, `W1_SCHM_MAX_0080`, `W1_HOGG_ALW_0402`, `W1_HOGG_MAX_0560`, `W1_HOGG_ALW_0850`, `W1_TURM_MAX_0310`, `W1_WECH_MAX_0100`, `W1_INV_MAX_0025`, `W1_INV_MAX_0165` |
| Satzinternes Etikett mit Doppelpunkt | 91 | `W1_ANK_PIX_0051_2`, `W1_ANK_PIX_0220_2`, `W1_DORF_MAX_0110`, `W1_DORF_MAX_0150`, `W1_DORF_MAX_0165`, `W1_DORF_MAX_0180`, `W1_DORF_MAX_0180_2`, `W1_DORF_MAX_0245`, `W1_DORF_MAX_0265`, `W1_DORF_MAX_0290`, `W1_DORF_PIX_0340_2`, `W1_DORF_PIX_0345`, `W1_DORF_PIX_0810`, `W1_DORF_PIX_0810_2`, `W1_DORF_MAX_0910`, `W1_TAV_MAX_0115`, `W1_TAV_MAX_0125`, `W1_TAV_MAX_0170`, `W1_TAV_MAX_0175`, `W1_TAV_MAX_0205`, `W1_TAV_MAX_0210`, `W1_TAV_MAX_0225`, `W1_TAV_MAX_0270`, `W1_TAV_MAX_0275`, `W1_TAV_PIX_0280`, `W1_TAV_MAX_0295`, `W1_TAV_MAX_0785`, `W1_TAV_MAX_1120`, `W1_TAV_PIX_1470_2`, `W1_SCHM_SCH_0220`, `W1_STAB_MAX_0045`, `W1_STAB_PIX_0740`, `W1_HOGG_MAX_0115`, `W1_HOGG_MAX_0125`, `W1_HOGG_MAX_0205`, `W1_HOGG_ALW_0320`, `W1_HOGG_ALW_0580`, `W1_HOGG_ALW_0610`, `W1_HOGG_MAX_0830`, `W1_HOGG_MAX_0890`, `W1_BRUE_MAX_0035`, `W1_BRUE_WAL_0050`, `W1_BRUE_WAL_0050_2`, `W1_BRUE_WAL_0060`, `W1_BRUE_MAX_0105`, `W1_BRUE_GRA_0110`, `W1_BRUE_WAL_0220`, `W1_BRUE_WAL_0266`, `W1_BRUE_WAL_0700`, `W1_BRUE_WAL_0770`, `W1_BRUE_WAL_1000`, `W1_BRUE_WAL_1070`, `W1_WASS_MAX_0065`, `W1_WASS_PIX_0155_2`, `W1_WALD_MAX_0080`, `W1_WALD_MAX_0095`, `W1_WALD_MAX_0155`, `W1_WALD_MAX_0165`, `W1_WALD_WAL_0500`, `W1_WALD_MAX_0530`, `W1_LUFT_PIX_0020_2`, `W1_LUFT_MAX_0060`, `W1_LUFT_SPI_0120`, `W1_LUFT_MAK_0490`, `W1_BERG_MAX_0025`, `W1_BERG_MAX_0035`, `W1_BERG_MAX_0055`, `W1_BERG_MAX_0150`, `W1_BERG_GRI_0610`, `W1_TURM_PIX_0150_2`, `W1_TURM_PIX_0220_2`, `W1_TURM_MAX_0300`, `W1_SMAU_MAX_0125`, `W1_SMAU_MAX_0135`, `W1_THRO_MAX_0110`, `W1_THRO_MAX_0125`, `W1_THRO_MAX_0135`, `W1_THRO_MAX_0155`, `W1_THRO_MAX_0580`, `W1_THRO_ZEL_0620`, `W1_INV_MAX_0045`, `W1_INV_MAX_0055`, `W1_INV_MAX_0110`, `W1_INV_MAX_0165`, `W1_INV_PIX_0175_2`, `W1_ABS_ZEL_0020`, `W1_ABS_WAL_0030`, `W1_ABS_ROT_0170`, `W1_HINT_PIX_0621`, `W1_HINT_PIX_1020`, `W1_HINT_PIX_9995` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 50 | `W1_ANK_TOA_0100`, `W1_DORF_BRU_0710`, `W1_DORF_BRU_0830`, `W1_DORF_TOA_0880`, `W1_DORF_TOA_1180`, `W1_TAV_HUM_0600`, `W1_TAV_GOL_0720`, `W1_TAV_GOL_0740`, `W1_TAV_GOL_0760`, `W1_TAV_GOL_0800`, `W1_TAV_PIX_0970_2`, `W1_TAV_GOL_1110`, `W1_TAV_GOL_1210_2`, `W1_TAV_PIX_1450`, `W1_SCHM_PIX_0020`, `W1_STAB_STA_0110`, `W1_STAB_MAX_0580`, `W1_STAB_MAX_0590`, `W1_HOGG_ALW_0820`, `W1_BRUE_WAL_0260`, `W1_BRUE_PIX_0500`, `W1_BRUE_WAL_0510`, `W1_BRUE_WAL_0520`, `W1_BRUE_WAL_0670`, `W1_WALD_ROT_0260`, `W1_WALD_ROT_0280`, `W1_WALD_WAL_0460`, `W1_WALD_ROT_0740`, `W1_LUFT_SPI_0100`, `W1_LUFT_MAK_0180`, `W1_LUFT_ZEL_0190`, `W1_LUFT_MAK_0450`, `W1_LUFT_ZEL_0580`, `W1_LUFT_TOA_0620`, `W1_LUFT_ZEL_0740`, `W1_BERG_GRI_0180`, `W1_BERG_GRI_0340`, `W1_BERG_GRI_0420`, `W1_BERG_GRI_0605`, `W1_SMAU_GRI_0070`, `W1_SMAU_PIX_0090_2`, `W1_SMAU_SMA_0320`, `W1_SMAU_SMA_0380`, `W1_SMAU_HUM_0530`, `W1_SMAU_TUE_0720`, `W1_SMAU_TUE_0730`, `W1_THRO_MOD_0190`, `W1_THRO_MOD_0220`, `W1_THRO_MAX_0370`, `W1_ABS_GRI_0200` |
| „to be precise / to be exact / namely“ | 3 | `W1_DORF_PIX_0340_2`, `W1_SMAU_PIX_0165_2`, `W1_THRO_PIX_0570` |
| „That is all / that’s all“ als Abschluss | 7 | `W1_TAV_PIX_1300`, `W1_STAB_STA_0226`, `W1_HOGG_MAX_0210`, `W1_HOGG_ALW_0620_2`, `W1_SMAU_SMA_0010`, `W1_ABS_HUM_0050`, `W1_ABS_SCH_0160` |
| Kommentierte Nebenbemerkung „by the way / incidentally“ | 2 | `W1_HINT_PIX_0412`, `W1_HINT_PIX_0415_2` |
| „I am …, not …“ als Positionsbestimmung | 9 | `W1_DORF_MAX_0590`, `W1_HOGG_PIX_0020`, `W1_BRUE_WAL_0280`, `W1_BRUE_MAX_0467`, `W1_BRUE_MAX_0930`, `W1_LUFT_ZEL_0220`, `W1_BERG_GRI_0380`, `W1_SMAU_MAX_0690`, `W1_HINT_PIX_0230` |
| Zweite Sprechhälfte mit „that is / that’s a/the …“ | 19 | `W1_DORF_MAX_0130`, `W1_DORF_MAX_0275`, `W1_DORF_MAX_0950`, `W1_TAV_HUM_1270`, `W1_SCHM_SCH_0220`, `W1_SCHM_PIX_0610`, `W1_STAB_MAX_0030`, `W1_STAB_STA_0280`, `W1_BRUE_WAL_0620`, `W1_BRUE_WAL_0770`, `W1_BERG_MAX_0090`, `W1_BERG_MAX_0670`, `W1_TURM_MAX_0050`, `W1_SMAU_SMA_0620`, `W1_INV_PIX_0035`, `W1_INV_PIX_0075`, `W1_INV_MAX_0085`, `W1_ABS_SCH_0150`, `W1_ABS_GRI_0200` |
| Sprecher sichert sich mit „if you ask me / just saying“ ab | 2 | `W1_DORF_MAX_0325`, `W1_INV_PIX_0105` |
| Abgesetzter Einwand „At least / Anyway …“ | 4 | `W1_TAV_MAX_0115`, `W1_HOGG_PIX_0150_2`, `W1_HOGG_PIX_0910_2`, `W1_WALD_PIX_0430_2` |
| Beobachtung mit „as if / as though …“ | 3 | `W1_HOGG_MAX_0165`, `W1_SMAU_PIX_0090`, `W1_HINT_PIX_0210_2` |
| Gegensatz in zwei parallel eröffneten Sätzen | 13 | `W1_DORF_MAX_0950`, `W1_DORF_TOA_1200`, `W1_TAV_GOL_1130`, `W1_HOGG_PIX_0990`, `W1_BRUE_WAL_0620`, `W1_BRUE_WAL_0770`, `W1_WALD_PIX_0540_2`, `W1_LUFT_PIX_0460`, `W1_BERG_MAX_0670`, `W1_SMAU_MAX_0085`, `W1_THRO_MOD_0340`, `W1_INV_PIX_0015_2`, `W1_ABS_GRI_0200` |
| Einzelwort bzw. Wendung „basically“ | 2 | `W1_ANK_MAX_0050`, `W1_DORF_MAX_0150` |
| Einzelwort bzw. Wendung „so to speak“ | 3 | `W1_DORF_PIX_0420_2`, `W1_INV_PIX_0035_2`, `W1_HINT_PIX_0121` |
| Einzelwort bzw. Wendung „kind of“ | 5 | `W1_TAV_HUM_0560`, `W1_HOGG_MAX_0720`, `W1_BERG_MAX_0830`, `W1_WECH_MAX_0060`, `W1_INV_PIX_0015_2` |
| Einzelwort bzw. Wendung „sort of“ | 5 | `W1_TAV_PIX_0380_2`, `W1_TAV_PIX_1610`, `W1_SCHM_MAX_0440`, `W1_WASS_PIX_0050_2`, `W1_HINT_PIX_0920` |
| Wiederkehrender Auftakt „i've told you everything …“ | 4 | `W1_ABS_ALW_0070`, `W1_ABS_TOA_0100`, `W1_ABS_SMA_0130`, `W1_ABS_SCH_0150` |
| Wiederkehrender Auftakt „does that make you …“ (gleicher Wortlaut) | 3 | `W1_SMAU_SMA_0510`, `W1_SMAU_SMA_0560`, `W1_SMAU_SMA_0590` |
| Wiederkehrender Auftakt „mo cuddles pudding teddy …“ | 3 | `W1_SMAU_MAX_0760`, `W1_THRO_MAX_0350`, `W1_HINT_PIX_1131` |
| Wiederkehrender Auftakt „seven floors tower location …“ | 3 | `W1_LUFT_MAK_0490`, `W1_LUFT_ZEL_0580`, `W1_THRO_ZEL_0510` |
| Wiederkehrender Auftakt „switch to me and …“ | 3 | `W1_HINT_PIX_0131`, `W1_HINT_PIX_1122`, `W1_HINT_PIX_1132` |
| Wiederkehrender Auftakt „thank you max but …“ | 3 | `W1_WASS_TOA_0020`, `W1_LUFT_TOA_0600`, `W1_THRO_TOA_0540` |
| Wiederkehrender Auftakt „a bucket full of …“ | 2 | `W1_TAV_MAX_1500`, `W1_INV_MAX_0070` |
| Wiederkehrender Auftakt „a lute with a …“ | 2 | `W1_TAV_MAX_0230`, `W1_TAV_MAX_0240` |
| Wiederkehrender Auftakt „a sock full of …“ | 2 | `W1_HOGG_MAX_0180`, `W1_WALD_MAX_0600` |
| Wiederkehrender Auftakt „a wooden spoon i …“ | 2 | `W1_STAB_MAX_0060`, `W1_THRO_MOD_0210` |
| Wiederkehrender Auftakt „and i say that …“ | 2 | `W1_DORF_PIX_0230_2`, `W1_DORF_PIX_0420_2` |
| Wiederkehrender Auftakt „at last someone with …“ | 2 | `W1_TAV_PIX_0080`, `W1_LUFT_PIX_0130` |
| Wiederkehrender Auftakt „bottle three not at …“ | 2 | `W1_HOGG_MAX_0770`, `W1_HOGG_MAX_0772` |
| Wiederkehrender Auftakt „can i have a …“ | 2 | `W1_TAV_MAX_0521`, `W1_WALD_MAX_0230` |
| Wiederkehrender Auftakt „don't eat me my …“ | 2 | `W1_BRUE_MAX_0650`, `W1_BRUE_WAL_0740` |
| Wiederkehrender Auftakt „eat me then if …“ | 2 | `W1_BRUE_MAX_0650_2`, `W1_BRUE_WAL_0810` |
| Wiederkehrender Auftakt „i have thought about …“ | 2 | `W1_DORF_PIX_0345`, `W1_SMAU_PIX_0095` |
| Wiederkehrender Auftakt „i speak fluent goatish …“ | 2 | `W1_BRUE_PIX_0640`, `W1_BRUE_PIX_0670` |
| Wiederkehrender Auftakt „i've got the egg …“ | 2 | `W1_SMAU_MAX_0645`, `W1_THRO_MAX_0580` |
| Wiederkehrender Auftakt „on the back it …“ | 2 | `W1_TAV_MAX_0295`, `W1_WALD_MAX_0095` |
| Wiederkehrender Auftakt „on the back of …“ | 2 | `W1_TAV_MAX_0225`, `W1_BERG_MAX_0035` |
| Wiederkehrender Auftakt „something that aims high …“ | 2 | `W1_DORF_MAX_0840`, `W1_DORF_BRU_0850` |
| Wiederkehrender Auftakt „that's what they all …“ | 2 | `W1_STAB_STA_0730`, `W1_HOGG_ALW_1000` |
| Wiederkehrender Auftakt „the bridge is clear …“ | 2 | `W1_BRUE_WAL_1000`, `W1_HINT_PIX_0030` |
| Wiederkehrender Auftakt „the brooms are sweeping …“ | 2 | `W1_TURM_MAX_0310`, `W1_SMAU_PIX_0810` |
| Wiederkehrender Auftakt „the goats have to …“ | 2 | `W1_HINT_PIX_0412`, `W1_HINT_PIX_0415` |
| Wiederkehrender Auftakt „the lord of the …“ | 2 | `W1_BERG_GRI_0322`, `W1_BERG_GRI_0650` |
| Wiederkehrender Auftakt „the one with the …“ | 2 | `W1_BRUE_WAL_0240`, `W1_TURM_PIX_0325_2` |
| Wiederkehrender Auftakt „the troll is a …“ | 2 | `W1_HINT_PIX_0411`, `W1_HINT_PIX_0414` |
| Wiederkehrender Auftakt „the troll wants three …“ | 2 | `W1_HINT_PIX_0310`, `W1_HINT_PIX_0315` |
| Wiederkehrender Auftakt „then why are you …“ | 2 | `W1_ANK_MAX_0230`, `W1_THRO_MOD_0030` |
| Wiederkehrender Auftakt „there's a note stuck …“ | 2 | `W1_TAV_MAX_0115`, `W1_BERG_MAX_0055` |
| Wiederkehrender Auftakt „we are missing a …“ | 2 | `W1_SMAU_PIX_0722`, `W1_SMAU_PIX_0723` |
| Wiederkehrender Auftakt „we are missing the …“ | 2 | `W1_SMAU_PIX_0721`, `W1_SMAU_PIX_0724` |

### 4. Wortspiele und Pointen im Englischen

- `W1_ANK_TOA_0200`. Toadi nennt den Raum „castle in the clouds“. Am Raum und in Alwins Antwort heißt er „castle in the air“. Gerade Alwins „So, nowhere“ braucht die Redensart für ein Hirngespinst. Sprechfassung bzw. UI-Text: Maybe she’s up there in the castle in the air. You’d need a beanstalk to get up there, though. Who’s got one of those lying about?

- `W1_HOGG_PIX_0020_2`. „has no upbringing“ klingt übersetzt. Pixel unterstellt dem Besen fehlende Manieren und verwechselt dabei absichtlich Erziehung und Herstellung. Sprechfassung bzw. UI-Text: Did nobody ever teach this broom any manners? Its manufacturer shall be hearing from me.

- `W1_HOGG_MAX_0570`. „expectations stuck to it“ ist vor dem Käse keine vertraute Wendung. „weighing it down“ lässt Erwartungen und Käse im selben Bild landen. Sprechfassung bzw. UI-Text: Stir it with the spoon? It’s a magic wand now. It’s got the weight of all those expectations on it. And the cheese.

- `W1_STAB_MAX_0550`. Dies ist die erste Hälfte des Löffel-Rückrufs im Finale. Max darf den Küchenbegriff hier prägen, damit man ihn bei der Ofentür wiedererkennt. Sprechfassung bzw. UI-Text: Sticky. That’s what I call a binding agent.

- `W1_BRUE_WAL_0260`. Schlager werden zu Volksliedern. Damit ändert sich Waldemars demonstrativ vorgetragener Musikgeschmack vor dem peinlichen Eingeständnis zu Musicals. „Cheesy pop“ nimmt auch den Ton der Erfinderplatte aus dem Prolog auf. Sprechfassung bzw. UI-Text: Nothing! Cheesy pop! Marching music! Troll music!

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Schwurbelstein / Waffleton | Schwurbelstein | Waffleton | Glossarform. |
| Hoggelwarz / Hogglewarz | Hoggelwarz | Hogglewarz | Die absichtlich verschiedenen Namensformen erhalten. |
| Werbepause / ad break | Werbeblock | ad break | Für die Unterbrechung ad break. Figurenname gesondert geführt. |
| Moderwort / Lord Mouldword | Lord Moderwort · Moderwort · Moderworts | Lord Mouldword · Mouldword · Mouldword's | Titel bei voller Nennung, bloßer Name und Genitiv im Dialog möglich. |
| Grimmzahn / Grimtooth | Grimmzahn | Grimtooth | Glossarform. |
| Rotkäppchen / Little Red | Rotkäppchens · Rotkäppchen | Little Red's · Little Red | Glossarform für den Lieferdienst. |
| Burgen der Prinzessinnensuche | Burg Brösel · Schloss Steinbeiß | Castle Crumble · Stonebite Palace | Feste Zuordnung in der genannten Reihenfolge. |
| Schicksalsberg / Mount Doomsday | Schicksalsberg | Mount Doomsday | Jahrgang wie in der Weinkarte. |
| Vielsaft-Limo / Manyjuice Lemonade | Vielsaft-Limo | Manyjuice Lemonade | Getränk nach Glossar. |
| Bohn-O-Mat / Bean-O-Matic | Bohn-O-Mat | Bean-O-Matic | Analogie zum Gerätenamen beibehalten. |
| Niesrosen / Sneezeroses | Niesrosen | Sneezeroses | Singular und Plural sind reguläre Formen. |
| Passwort und hörbare Teilstücke | Mo-Knuddel · …-Bärchen · Bärchen · Knuddel-Puddi · Puddi-Bärchen · Mo-Knuddel-Puddi-Bärchen | Mo-Cuddles · …-Teddy · Teddy · Cuddles-Pudding · Pudding-Teddy · Mo-Cuddles-Pudding-Teddy | Teilstücke, Reihenfolge und Bindestriche sind Rätseldaten. |
| Humberts benannte Schwerter | Gerhard · Birgit · Klaus-Dieter · Ingrid | Gerald · Brenda · Nigel · Ingrid | Gerhard/Gerald, Birgit/Brenda, Klaus-Dieter/Nigel. Übrige gleich. |
| Dose und Thunfischdose | Dose · Thunfischdose | tin of tuna · tin | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Zeugnis / school report | Zeugnis | school report | Schuldokument nach Glossar. |
| Keller / cellar | Kellertür · Keller | cellar door · cellar · cellars | Für den Ort cellar, für das Archiv cellar archive. |
| Luftschloss | Luftschloss | castle in the clouds · castle in the air | castle in the air, im UI mit großem Anfangsbuchstaben. |
| Drachenei | Drachenei | dragon egg | Drachenei / dragon egg. Ein gewöhnliches Ei darf in der Auflösung egg heißen. |
| Zaubersprache der Ziegen | Ziegisch · Hochziegisch · Schmiedeziegisch · Lieferziegisch | Goatish · High Goatish · Smithy Goatish · Delivery Goatish | Gemeinsamen Wortstamm und besondere Dialekte beibehalten. |
| Oma und Orakel | Oma · Großmutter · Omas | Grandma · grandmother · Grandma's · grandma's | Familie Grandma, Orakel Granny. Verwandtschaftsbezeichnung grandmother ist im Satz möglich. |
| Opa und Großvater | Großvater · Opa · Großvaters · Opas | grandfather · Grandpa's · grandfather's · Grandpa | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Märchen-Satzung und ihre Paragrafen | Märchen-Satzung · Paragraf 1 · Paragraf 2 · Paragraf 3 · Paragraf 14b · Paragraf 9 · Satzung · Paragraf 7 · Paragraf eins · Paragraf zwei · Paragraf drei | Fairy Tale Statutes · Clause 1 · Clause 2 · Clause 3 · Clause 14b · Clause 9 · statutes · statute · Clause 7 · Clause one · Clause two · clause three · Clause three · clause 14b · charter · paragraph 1 | Fairy Tale Statutes als Titel, sonst the statutes. Einzelvorschrift clause. |
| Zeldina | Zeldina | Zeldina · Zeldina's | Eigennamen in beiden Sprachen beibehalten. |
| Toadi | Toadi | Toadi · Toadi's | Eigennamen in beiden Sprachen beibehalten. |
| Smaugi | Smaugi · Smaugis | Smaugi · Smaugi's | Eigennamen in beiden Sprachen beibehalten. |
| Gollo | Gollo · Gollos | Gollo · Gollo's | Eigennamen in beiden Sprachen beibehalten. |
| Alwin | Alwin · Alwins | Alwin · Alwin's | Eigennamen in beiden Sprachen beibehalten. |
| Humbert | Humbert · Humberts | Humbert · Humbert's | Eigennamen in beiden Sprachen beibehalten. |
| Waldemar | Waldemar | Waldemar | Eigennamen in beiden Sprachen beibehalten. |
| Minka | Minka | Minka · Minka's | Eigennamen in beiden Sprachen beibehalten. |
| Pixel | Pixel · Pixels | Pixel · Pixel's | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max | Max | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Fernseher | Television | `UI_OBJ_FERNSEHER` | UI-Form beibehalten. |
| Sofa | Sofa | `UI_OBJ_SOFA` | UI-Form beibehalten. |
| Fenster | Window | `UI_OBJ_FENSTER` | UI-Form beibehalten. |
| Treppe | Stairs | `UI_OBJ_TREPPE` | UI-Form beibehalten. |
| Thunfischdose | Tin of tuna | `UI_OBJ_THUNFISCHDOSE` | UI-Form beibehalten. |
| Notizbuch | Notebook | `UI_OBJ_NOTIZBUCH` | UI-Form beibehalten. |
| Opas Zettel | Grandpa's note | `UI_OBJ_OPAS_ZETTEL` | UI-Form beibehalten. |
| Taverne | Tavern | `UI_RAUM_TAVERNE`, `UI_OBJ_TAVERNE_VON_AUSSEN` | UI-Form beibehalten. |
| Schmiede | Smithy | `UI_RAUM_SCHMIEDE`, `UI_OBJ_SCHMIEDE_VON_AUSSEN` | UI-Form beibehalten. |
| Hoggelwarz | Hogglewarz | `UI_RAUM_KLASSENZIMMER` | UI-Form beibehalten. |
| Zauberwald | Enchanted forest | `UI_RAUM_ZAUBERWALD` | UI-Form beibehalten. |
| Luftschloss | Castle in the air | `UI_RAUM_LUFTSCHLOSS`, `UI_OBJ_LUFTSCHLOSS` | UI-Form beibehalten. |
| Dunkler Turm | Dark Tower | `UI_RAUM_TURMKELLER` | UI-Form beibehalten. |
| Toadi | Toadi | `UI_OBJ_TOADI` | UI-Form beibehalten. |
| Alwin | Alwin | `UI_OBJ_ALWIN` | UI-Form beibehalten. |
| Gollo | Gollo | `UI_OBJ_GOLLO` | UI-Form beibehalten. |
| Humbert | Humbert | `UI_OBJ_HUMBERT` | UI-Form beibehalten. |
| Schmied | Blacksmith | `UI_OBJ_SCHMIED` | UI-Form beibehalten. |
| Waldemar | Waldemar | `UI_OBJ_WALDEMAR` | UI-Form beibehalten. |
| Stabmacher | Wandmaker | `UI_OBJ_STABMACHER` | UI-Form beibehalten. |
| Rotkäppchen | Little Red | `UI_OBJ_ROTKAEPPCHEN` | UI-Form beibehalten. |
| Grimmzahn | Grimtooth | `UI_OBJ_GRIMMZAHN` | UI-Form beibehalten. |
| Goblin | Goblin | `UI_OBJ_GOBLIN_1`, `UI_OBJ_GOBLIN_2` | UI-Form beibehalten. |
| Minka | Minka | `UI_OBJ_MINKA` | UI-Form beibehalten. |
| Huhn | Chicken | `UI_OBJ_HUHN` | UI-Form beibehalten. |
| Schmiede-Ziege | Smithy goat | `UI_OBJ_SCHMIEDE_ZIEGE` | UI-Form beibehalten. |
| XXL-Ziege | XXL goat | `UI_OBJ_XXL_ZIEGE` | UI-Form beibehalten. |
| Schwan | Swan | `UI_OBJ_SCHWAN` | UI-Form beibehalten. |
| Goldmünze | Gold coin | `UI_OBJ_GOLDMUENZE` | UI-Form beibehalten. |
| Käsefondue | Cheese fondue | `UI_OBJ_KAESEFONDUE` | UI-Form beibehalten. |
| Kochlöffel | Wooden spoon | `UI_OBJ_KOCHLOEFFEL` | UI-Form beibehalten. |
| Ziegenfell-Vorleger | Goatskin rug | `UI_OBJ_ZIEGENFELL_VORLEGER` | UI-Form beibehalten. |
| Bestellzettel | Order form | `UI_OBJ_BESTELLZETTEL` | UI-Form beibehalten. |
| Moderworts Steckbrief | Mouldword's wanted poster | `UI_OBJ_STECKBRIEF` | UI-Form beibehalten. |
| Eimer | Bucket | `UI_OBJ_EIMER` | UI-Form beibehalten. |
| Krug | Jug | `UI_OBJ_KRUG` | UI-Form beibehalten. |
| Ei | Egg | `UI_OBJ_EI` | UI-Form beibehalten. |
| Bohnenranke | Beanstalk | `UI_OBJ_BOHNENRANKE` | UI-Form beibehalten. |
| Häuser | Houses | `UI_OBJ_HAEUSER` | UI-Form beibehalten. |
| Stall | Stable | `UI_OBJ_STALL` | UI-Form beibehalten. |
| Brunnen | Well | `UI_OBJ_BRUNNEN` | UI-Form beibehalten. |
| Statue | Statue | `UI_OBJ_STATUE` | UI-Form beibehalten. |
| Tresen | Bar | `UI_OBJ_TRESEN` | UI-Form beibehalten. |
| Fischsuppe | Fish soup | `UI_OBJ_FISCHSUPPE` | UI-Form beibehalten. |
| Vielsaft-Limo | Manyjuice Lemonade | `UI_OBJ_FLASCHE_VIELSAFT_LIMO` | UI-Form beibehalten. |
| Weinkarte | Wine list | `UI_OBJ_WEINKARTE_AM_TRESEN` | UI-Form beibehalten. |
| Kellertür | Cellar door | `UI_OBJ_KELLERTUER` | UI-Form beibehalten. |
| Laute | Lute | `UI_OBJ_LAUTE_MIT_MUENZBECHER` | UI-Form beibehalten. |
| Kamin | Fireplace | `UI_OBJ_KAMIN` | UI-Form beibehalten. |
| Schwerter | Swords | `UI_OBJ_SCHWERTER_SAMMLUNG` | UI-Form beibehalten. |
| Esse | Forge | `UI_OBJ_ESSE` | UI-Form beibehalten. |
| Amboss | Anvil | `UI_OBJ_AMBOSS` | UI-Form beibehalten. |
| Zahnstocher | Toothpick | `UI_OBJ_ZAHNSTOCHER` | UI-Form beibehalten. |
| Zollstock | Folding ruler | `UI_OBJ_ZOLLSTOCK` | UI-Form beibehalten. |
| Regale | Shelves | `UI_OBJ_REGALE` | UI-Form beibehalten. |
| Schulbänke | Desks | `UI_OBJ_SCHULBANK` | UI-Form beibehalten. |
| Socke | Sock | `UI_OBJ_DURCHGELOECHERTE_ZWEITE_SOCKE` | UI-Form beibehalten. |
| Tafel | Blackboard | `UI_OBJ_TAFEL` | UI-Form beibehalten. |
| Kessel | Cauldron | `UI_OBJ_KESSEL` | UI-Form beibehalten. |
| Schrank | Cupboard | `UI_OBJ_BESEN_IM_SCHRANK`, `UI_OBJ_SCHRANK` | UI-Form beibehalten. |
| Schild | Sign | `UI_OBJ_SCHILD`, `UI_OBJ_SCHILD_AM_TOR` | UI-Form beibehalten. |
| Brücke | Bridge | `UI_OBJ_BRUECKE` | UI-Form beibehalten. |
| Bach | Stream | `UI_OBJ_BACH` | UI-Form beibehalten. |
| Grammophon | Gramophone | `UI_OBJ_GRAMMOPHON` | UI-Form beibehalten. |
| Notenblätter | Sheet music | `UI_OBJ_NOTENBLAETTER` | UI-Form beibehalten. |
| Wildblumen | Wildflowers | `UI_OBJ_WILDBLUMEN` | UI-Form beibehalten. |
| Schilf | Reeds | `UI_OBJ_SCHILF` | UI-Form beibehalten. |
| Ruderboot | Rowing boat | `UI_OBJ_RUDERBOOT` | UI-Form beibehalten. |
| Umzugskartons | Moving boxes | `UI_OBJ_UMZUGSKARTONS` | UI-Form beibehalten. |
| Teppich | Rug | `UI_OBJ_TEPPICH` | UI-Form beibehalten. |
| Stolleneingang | Mine entrance | `UI_OBJ_STOLLENEINGANG` | UI-Form beibehalten. |
| Riesenpilze | Giant mushrooms | `UI_OBJ_RIESENPILZE` | UI-Form beibehalten. |
| Leuchtpilze | Glow mushrooms | `UI_OBJ_LEUCHTPILZE` | UI-Form beibehalten. |
| Niesrosen | Sneezeroses | `UI_OBJ_NIESROSEN` | UI-Form beibehalten. |
| Glühwürmchen | Fireflies | `UI_OBJ_GLUEHWUERMCHEN` | UI-Form beibehalten. |
| Lieferkarren | Delivery cart | `UI_OBJ_LIEFERKARREN` | UI-Form beibehalten. |
| Ketchup | Ketchup | `UI_OBJ_KETCHUP_AM_KARREN`, `UI_OBJ_KETCHUP` | UI-Form beibehalten. |
| Bäume | Trees | `UI_OBJ_BAEUME` | UI-Form beibehalten. |
| Runentür | Rune door | `UI_OBJ_RUNE_TUER_OFFEN`, `UI_OBJ_RUNE_TUER` | UI-Form beibehalten. |
| Loren | Mine carts | `UI_OBJ_LOREN` | UI-Form beibehalten. |
| Streikschilder | Picket signs | `UI_OBJ_STREIKSCHILDER` | UI-Form beibehalten. |
| Streikposten | Picket line | `UI_OBJ_STREIKPOSTEN` | UI-Form beibehalten. |
| Kaffeemaschine | Coffee machine | `UI_OBJ_KAFFEEMASCHINE` | UI-Form beibehalten. |
| Fackeln | Torches | `UI_OBJ_FACKELN` | UI-Form beibehalten. |
| Märchen-Satzung | Fairy tale statutes | `UI_OBJ_MAERCHEN_SATZUNG` | UI-Form beibehalten. |
| Abstellkammer 1 | Storeroom 1 | `UI_RAUM_ABSTELLKAMMER_1` | UI-Form beibehalten. |
| Thronsaal | Throne room | `UI_RAUM_THRONSAAL`, `UI_RAUM_THRONSAAL_RAMSES`, `UI_OBJ_AUSGANG_THRONSAAL` | UI-Form beibehalten. |
| Keller | Cellar | `UI_OBJ_AUSGANG_TURMKELLER` | UI-Form beibehalten. |
| Balkon | Balcony | `UI_OBJ_BALKON` | UI-Form beibehalten. |
| Besen | Brooms | `UI_OBJ_BESEN` | UI-Form beibehalten. |
| Blumen | Flowers | `UI_OBJ_BLUMENVASEN` | UI-Form beibehalten. |
| Kram | Junk | `UI_OBJ_DEKO_KRAM`, `UI_OBJ_KRAM` | UI-Form beibehalten. |
| Drachenei | Dragon egg | `UI_OBJ_DRACHENEI`, `UI_OBJ_DRACHENEI_NEST` | UI-Form beibehalten. |
| Fläschchen | Vial | `UI_OBJ_FLASCHE` | UI-Form beibehalten. |
| Geheimtür | Secret door | `UI_OBJ_GEHEIMTUER` | UI-Form beibehalten. |
| Kreuzung | Crossing | `UI_OBJ_KREUZUNG_1`, `UI_OBJ_KREUZUNG_2`, `UI_OBJ_KREUZUNG_3` | UI-Form beibehalten. |
| Kronleuchter | Chandelier | `UI_OBJ_KRONLEUCHTER` | UI-Form beibehalten. |
| Lerntagebuch | Study diary | `UI_OBJ_LERNTAGEBUCH` | UI-Form beibehalten. |
| Leuchtpilz | Glow mushroom | `UI_OBJ_LEUCHTPILZ` | UI-Form beibehalten. |
| Leuchttrank | Glow potion | `UI_OBJ_LEUCHTTRANK` | UI-Form beibehalten. |
| Maklerin | Estate agent | `UI_OBJ_MAKLERIN` | UI-Form beibehalten. |
| Moderwort | Mouldword | `UI_OBJ_MODERWORT` | UI-Form beibehalten. |
| Smaugi | Smaugi | `UI_OBJ_SMAUGI` | UI-Form beibehalten. |
| Spiegel | Mirror | `UI_OBJ_SPIEGEL` | UI-Form beibehalten. |
| Tarifvertrag | Collective agreement | `UI_OBJ_TARIFVERTRAG` | UI-Form beibehalten. |
| Taschentücher | Tissues | `UI_OBJ_TASCHENTUCHSTAPEL` | UI-Form beibehalten. |
| Thron | Throne | `UI_OBJ_THRON` | UI-Form beibehalten. |
| Torbogen | Archway | `UI_OBJ_TORBOGEN` | UI-Form beibehalten. |
| Wendeltreppe | Spiral staircase | `UI_OBJ_TREPPE_NACH_OBEN`, `UI_OBJ_WENDELTREPPE` | UI-Form beibehalten. |
| Wolken | Clouds | `UI_OBJ_WOLKEN` | UI-Form beibehalten. |
| Zauberbohne | Magic bean | `UI_OBJ_ZAUBERBOHNE` | UI-Form beibehalten. |
| Zeldina | Zeldina | `UI_OBJ_ZELDINA` | UI-Form beibehalten. |
| Moderworts Zeugnis | Mouldword's school report | `UI_OBJ_ZEUGNIS` | UI-Form beibehalten. |
| Brot | Bread | `UI_OBJ_BROT` | UI-Form beibehalten. |
| Nase | Nose | `UI_OBJ_NASE`, `UI_OBJ_NASE_IM_SAND` | UI-Form beibehalten. |
| Staub | Dust | `UI_OBJ_STAUB` | UI-Form beibehalten. |
| Meer | Sea | `UI_OBJ_MEER` | UI-Form beibehalten. |
| Handy | Phone | `UI_OBJ_HANDY` | UI-Form beibehalten. |
| Krone | Crown | `UI_OBJ_KRONE` | UI-Form beibehalten. |
| Kisten | Crates | `UI_OBJ_KISTEN` | UI-Form beibehalten. |
| Sonne | Sun | `UI_OBJ_SONNE` | UI-Form beibehalten. |
| Die Tür | The Door | `UI_OBJ_TUER` | UI-Form beibehalten. |
| Türen | Doors | `UI_OBJ_TUEREN` | UI-Form beibehalten. |
| Mond | Moon | `UI_OBJ_MOND` | UI-Form beibehalten. |
| Porträt | Portrait | `UI_OBJ_PORTRAET` | UI-Form beibehalten. |
| Publikum | Audience | `UI_OBJ_PUBLIKUM` | UI-Form beibehalten. |
| Scheinwerfer | Spotlight | `UI_OBJ_SCHEINWERFER` | UI-Form beibehalten. |
| Oma | Grandma | `UI_OBJ_OMA` | UI-Form beibehalten. |
| Kuchen | Cake | `UI_OBJ_KUCHEN` | UI-Form beibehalten. |
| Schwurbelstein | Waffleton | `UI_WELTNAME_WELT_1` | UI-Form beibehalten. |

#### Längenregister

33 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `W1_ANK_PIX_0020` | DE „Ich bin, wie es sich für einen Kater gehört, auf allen vier Pfoten gelandet. Du bist auf dem Gesicht gelandet.“<br>EN “I landed on all four paws, as befits a cat. You landed on your face.” | 110 / 68 | -38,2 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_TAV_PIX_0130_2` | DE „Ich kann es nicht, und zwar aus Prinzip. Meine Vorfahren haben das Wasser schon immer den Fischen überlassen.“<br>EN “I cannot, on principle. My ancestors have always left water to the fish.” | 109 / 72 | -33,9 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_TAV_PIX_0150_2` | DE „Ich bin verloren, junger Mann, vollkommen verloren. Und wenn du das irgendjemandem erzählst, bist du es auch.“<br>EN “I am lost, young man, utterly lost. And if you tell anyone, so are you.” | 109 / 71 | -34,9 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_TAV_MAX_0510` | DE „Was blubbert da?“<br>EN “What's bubbling there?” | 16 / 22 | +37,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_TAV_MAX_0710` | DE „Was hast du da?“<br>EN “What have you got there?” | 15 / 24 | +60 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_TAV_MAX_1150` | DE „Nein.“<br>EN “No.” | 5 / 3 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_TAV_MAX_1170` | DE „Auch nicht.“<br>EN “Nope, not that either.” | 11 / 22 | +100 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_STAB_MAX_0060` | DE „Ein Kochlöffel aus Holz. Der hat bestimmt schon mehr Eintöpfe gesehen als Zaubersprüche.“<br>EN “A wooden spoon. I bet it's seen more stews than spells.” | 88 / 55 | -37,5 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_STAB_MAX_0520` | DE „Er hängt nur, weil Käse dran ist.“<br>EN “It's only stuck because there's cheese on it.” | 33 / 45 | +36,4 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_HOGG_MAX_0350` | DE „Wo gibt es hier Milch?“<br>EN “Where can I get milk around here?” | 22 / 33 | +50 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_HOGG_MAX_0590` | DE „Erst Ei, Milch und Pilz. Alwin ist da streng, also beim Rezept. Beim Rest eher nicht.“<br>EN “Egg, milk and mushroom first. Alwin's strict about that, about the recipe, anyway. Not so much about anything else.” | 85 / 115 | +35,3 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_BRUE_PIX_0160_2` | DE „Und zwar nach einer, von der er seiner Mutter noch nichts erzählt hat.“<br>EN “And one he has not told his mother about yet.” | 70 / 45 | -35,7 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_BRUE_MAX_0250` | DE „Was läuft da unten?“<br>EN “What's playing down there?” | 19 / 26 | +36,8 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_BRUE_MAX_0270` | DE „Du kannst wirklich nicht schwimmen?“<br>EN “You really can't swim?” | 35 / 22 | -37,1 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_BRUE_MAX_1280` | DE „Also im Wald schon?“<br>EN “So in the forest you would?” | 19 / 27 | +42,1 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_BRUE_PIX_0410` | DE „Nein.“<br>EN “No.” | 5 / 3 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_BRUE_PIX_0410_2` | DE „Nein.“<br>EN “No.” | 5 / 3 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_BRUE_WAL_0440` | DE „Das ist eine Katze in einem Teppich.“<br>EN “That's a cat in a rug.” | 36 / 22 | -38,9 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_BRUE_PIX_1030` | DE „Ich hasse Fortsetzungen.“<br>EN “I hate sequels.” | 24 / 15 | -37,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_WASS_PIX_0155` | DE „Im Schilf raschelt es. Das war ich.“<br>EN “Something is rustling in the reeds. That was me.” | 35 / 48 | +37,1 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_WALD_MAX_0221` | DE „Omas? Mehrere?“<br>EN “Grandmas? More than one?” | 14 / 24 | +71,4 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_LUFT_MAX_0230` | DE „Toadi sucht dich überall.“<br>EN “Toadi is looking for you everywhere.” | 25 / 36 | +44 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_LUFT_PIX_0590_2` | DE „Ich brauche Thunfisch, und zwar sofort. Ausschließlich zur Stabilisierung meines Kreislaufs.“<br>EN “I need tuna, immediately. Purely to stabilise my circulation.” | 92 / 61 | -33,7 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_LUFT_ZEL_0610` | DE „Toadi. Ich stehe hier.“<br>EN “Toadi. I'm standing right here.” | 22 / 31 | +40,9 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_BERG_GO1_0530` | DE „Hell!“<br>EN “Bright!” | 5 / 7 | +40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_BERG_GO2_0540` | DE „Zu hell.“<br>EN “Too bright.” | 8 / 11 | +37,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_SMAU_MAX_0390` | DE „Bis gleich.“<br>EN “See you in a bit.” | 11 / 17 | +54,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_SMAU_PIX_0780_2` | DE „Ich brauche einen Moment. Vielleicht auch zwei.“<br>EN “I need a moment. Possibly two.” | 47 / 30 | -36,2 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_THRO_MAX_0280` | DE „Hier. Ersatz.“<br>EN “Here. A replacement.” | 13 / 20 | +53,8 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_THRO_MOD_0300` | DE „Käse?“<br>EN “Cheese?” | 5 / 7 | +40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_THRO_MOD_0410` | DE „Damit kann ich nur Käse.“<br>EN “All I can do with this is cheese.” | 24 / 33 | +37,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W1_THRO_PIX_0570` | DE „Du hast es geschafft. Mit Hilfe, und zwar mit meiner Hilfe.“<br>EN “You did it. With help, namely my help.” | 59 / 38 | -35,6 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W1_WECH_MAX_0060` | DE „Ich hab mich ohne mich irgendwie komisch gefühlt.“<br>EN “I felt kind of weird without me.” | 49 / 32 | -34,7 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `W1_ANK_PIX_0020_2` | Pixel | Jeder, wie er kann, junger Mann. Ich urteile nicht, ich stelle nur fest. | Everyone does what they can, young man. I am not judging, I am merely observing. |
| `W1_ANK_PIX_0040` | Pixel | Auf Kanal 3, wenn ich den Drehknopf richtig gelesen habe, und ich lese Drehknöpfe grundsätzlich richtig. | Channel 3, if I read the dial correctly, and I always read dials correctly. |
| `W1_ANK_MAX_0050` | Max | Fantasy also. Die Staffel hab ich übersprungen, weil die erste Folge fast nur aus Landkarten bestand. | Fantasy, then. I skipped that season, because the first episode was basically just maps. |
| `W1_ANK_PIX_0051_2` | Pixel | Er sagte ausdrücklich: erst, wenn ihr drüben seid. Ich sehe mich um und stelle fest: Wir sind drüben. | He said quite clearly: only once you are over there. I look around and observe: we are over there. |
| `W1_ANK_TOA_0100` | Toadi | Hilfe! Hilfe! Ein Held! Da ist ein Held! | Help! Help! A hero! There's a hero! |
| `W1_ANK_PIX_0160` | Pixel | Ein Turm, der sich selbst Dunkler Turm nennt. Das ist ungefähr so unauffällig wie mein Napf, auf dem groß „Napf“ steht. | A tower that calls itself the Dark Tower. About as subtle as my bowl, which says "Bowl" on it in big letters. |
| `W1_ANK_PIX_0220_2` | Pixel | Und die Reihenfolge ist ganz einfach: erst das Ei, dann das Sofa. Alles andere ist Beiwerk. | And the order is very simple: first the egg, then the sofa. Everything else is decoration. |
| `W1_ANK_MAX_0230` | Max | Und warum gehst du dann als Erstes in die Kneipe? | Then why are you heading for the pub first? |
| `W1_ANK_PIX_0240` | Pixel | Ich gehe dorthin, wo es nach Käse riecht. Dass das zufällig die Kneipe ist, ist nicht meine Schuld, sondern die der Kneipe. | I go where it smells of cheese. That it happens to be the pub is not my fault, it is the pub's. |
| `W1_DORF_MAX_0110` | Max | Ein Wunschbrunnen. Auf dem Schild steht: „Wünsche nur gegen Gold.“ Immerhin sagt er das vorher, das machen die meisten Apps nicht. | A wishing well. The sign says: "Wishes for gold only." At least it tells you up front, most apps don't. |
| `W1_DORF_PIX_0120_2` | Pixel | Der Brunnen hat nicht geantwortet, was ich als Unhöflichkeit werte, aber auch als Bestätigung. | The well did not answer, which I consider rude, but also confirmation. |
| `W1_DORF_PIX_0125` | Pixel | Ich habe noch einmal hineingesehen, nur zur Sicherheit. Immer noch keine Fische. | I looked in once more, just to be sure. Still no fish. |
| `W1_DORF_MAX_0130` | Max | Esel, Hund, Katze und Hahn, übereinandergestapelt. Das ist eine Boyband, die sich nie auf einen Sänger einigen konnte. | Donkey, dog, cat and rooster, stacked on top of each other. That's a boy band that never agreed on a lead singer. |
| `W1_DORF_MAX_0150` | Max | Ein Dorfbrett. Das ist hier wohl das Internet: Alle pinnen was dran, und keiner liest es. | A village noticeboard. That's basically the internet around here: everybody pins stuff on it and nobody reads it. |
| `W1_DORF_MAX_0155` | Max | Ein Zettel sucht einen Helden, ein anderer sucht einen Hund. Der Hund hat deutlich mehr Rückmeldungen. | One note is looking for a hero, another one is looking for a dog. The dog has way more replies. |
| `W1_DORF_MAX_0165` | Max | Unten klein: „Achtung, Wolf im Lieferbereich. Nicht füttern, nicht reden, nicht Oma nennen.“ | Small print at the bottom: "Warning, wolf in delivery area. Don't feed, don't talk to, don't call him Grandma." |
| `W1_DORF_MAX_0180` | Max | „Gesucht wegen Weltherrschaft. Wohnhaft: Dunkler Turm, sieben Stockwerke, steht größtenteils leer. | "Wanted for world domination. Residence: Dark Tower, seven floors, mostly vacant. |
| `W1_DORF_MAX_0180_2` | Max | Besondere Kennzeichen: reagiert empfindlich auf Kosenamen.“ | Distinguishing features: sensitive to pet names." |
| `W1_DORF_MAX_0210` | Max | Den nehm ich mit. Als Lesezeichen, oder falls ich mal jemandem drohen muss. | I'll take that with me. As a bookmark, or in case I ever need to threaten somebody. |
| `W1_DORF_PIX_0230` | Pixel | Hoch oben, sonnenwarm und garantiert hundefrei. Ich möchte dort wohnen, und zwar sofort. | High up, sun-warmed and guaranteed dog-free. I wish to live there, immediately. |
| `W1_DORF_PIX_0230_2` | Pixel | Und das sage ich, obwohl ich Wolken hasse. Daran siehst du, wie ernst es mir ist. | And I say that although I hate clouds. That is how serious I am. |
| `W1_DORF_MAX_0245` | Max | Im Schaufenster liegt ein Zettel: „Ringe bitte nicht ins Feuer werfen. Rückgabe ausgeschlossen.“ | There's a note in the shop window: "Please don't throw rings into fire. No refunds." |
| `W1_DORF_MAX_0265` | Max | Ein Schild im Fenster: „Kein Zutritt für Ringträger mit Begleitung.“ Die hatten hier schon Ärger. | A sign in the window: "No entry for ring-bearers with companions." They've had trouble here before. |
| `W1_DORF_MAX_0275` | Max | Hammer, meckern, Hammer, meckern. Das ist der langsamste Song, den ich je gehört hab, und er hat nicht mal einen Refrain. | Hammer, bleat, hammer, bleat. That's the slowest song I've ever heard, and it doesn't even have a chorus. |
| `W1_DORF_MAX_0290` | Max | Ein Wegweiser: „Hoggelwarz für Durchgefallene“. Endlich mal eine Schule mit realistischen Zielen. | A signpost: "Hogglewarz for Dropouts". Finally, a school with realistic goals. |
| `W1_DORF_MAX_0320` | Max | Ein Fleck Erde zwischen den Pflastersteinen. Der sieht aus, als würde er auf irgendwas warten. | A patch of earth between the cobblestones. It looks like it's waiting for something. |
| `W1_DORF_MAX_0325` | Max | Der Erdfleck ist genau bohnengroß. Ich sag ja nur. | The patch of earth is exactly bean-sized. Just saying. |
| `W1_DORF_PIX_0340` | Pixel | Ich klettere nicht. Ich werde getragen. Das ist eine alte Tradition meiner Vorfahren, und ich halte sie hoch. | I do not climb. I am carried. It is an old tradition of my ancestors, and I uphold it. |
| `W1_DORF_PIX_0340_2` | Pixel | Genauer gesagt: Ich lasse sie hochhalten. Von dir. | To be precise: I have it upheld. By you. |
| `W1_DORF_PIX_0345` | Pixel | Ich habe gründlich nachgedacht und bin zu folgendem Ergebnis gekommen: Ich klettere immer noch nicht. | I have thought about it thoroughly and reached the following conclusion: I still do not climb. |
| `W1_DORF_MAX_0348` | Max | Ein Holzeimer am Brunnenrand. Der hat schon eine Menge Wünsche hochgezogen. | A wooden bucket on the edge of the well. It's hauled up a lot of wishes. |
| `W1_DORF_MAX_0390` | Max | Eine Zauberbohne. Sie glitzert, und Pixel wollte sie fressen, bevor ich sie überhaupt richtig angeguckt hab. | A magic bean. It sparkles, and Pixel wanted to eat it before I even got a proper look. |
| `W1_DORF_PIX_0400` | Pixel | Ich wollte sie lediglich probieren. Unter Fachleuten nennt man das Qualitätskontrolle. | I merely wished to taste it. Among professionals, that is called quality control. |
| `W1_DORF_PIX_0420_2` | Pixel | und das sage ich dir als jemand, der sich mit Lügen auskennt. Beruflich, gewissermaßen. | and I say that as someone who knows about lies. Professionally, so to speak. |
| `W1_DORF_TOA_0542` | Toadi | Bei ihr ist das schwer auseinanderzuhalten. Sie hinterlässt immer Kartons. Ich halte das für ein Zeichen. | With her it's hard to tell the difference. She always leaves boxes behind. I think it's a sign. |
| `W1_DORF_MAX_0590` | Max | Ich such aber ein Ei, keine Prinzessin. | But I'm looking for an egg, not a princess. |
| `W1_DORF_BRU_0710` | Brunnen | Wünsche nur gegen Gold. Keine Karten. Keine Pilze. Kein Vertrauen. | Wishes for gold only. No cards. No mushrooms. No credit. |
| `W1_DORF_MAX_0760` | Max | Eine Scheibe, und kalt ist sie auch. Unendlich heißt hier wohl, dass man unendlich oft reklamieren darf. | One slice, and it's cold too. I guess unlimited means you can complain an unlimited number of times. |
| `W1_DORF_BRU_0780` | Brunnen | Reklamation anerkannt. Münze zurück. Bitte nicht weitersagen. | Complaint accepted. Coin returned. Please don't tell anyone. |
| `W1_DORF_PIX_0810` | Pixel | … und deshalb ist Thunfisch in Lake eine Beleidigung, das war Punkt eins von vierzig, Punkt zwei: Heizungen. | … and that is why tuna in brine is an insult, that was point one of forty, point two: radiators. |
| `W1_DORF_PIX_0810_2` | Pixel | Punkt drei: Wer ist dieser Toadi überhaupt, und warum hat er einen Hut, der aussieht wie ein Frühstück? | Point three: who is this Toadi anyway, and why does he have a hat that looks like breakfast? |
| `W1_DORF_BRU_0830` | Brunnen | Bekannte Nebenwirkung. Reklamation anerkannt. Münze zurück. | Known side effect. Complaint accepted. Coin returned. |
| `W1_DORF_MAX_0840` | Max | Etwas, das hoch hinaus will. | Something that aims high. |
| `W1_DORF_BRU_0850` | Brunnen | Etwas, das hoch hinaus will. Gewährt. Nicht zurückgeben, nicht umtauschen. | Something that aims high. Granted. No returns, no exchanges. |
| `W1_DORF_TOA_0880` | Toadi | Eine Bohne! Eine echte! Einpflanzen! Gießen! Ich hole … ich habe nichts zum Holen. Ich hole Luft. | A bean! A real one! Plant it! Water it! I'll fetch … I have nothing to fetch. I'll fetch my breath. |
| `W1_DORF_MAX_0910` | Max | „Eine Ziege, Größe: mittel.“ Abschicken. | "One goat, size: medium." Send. |
| `W1_DORF_MAX_0950` | Max | Das ist keine Ziege. Das ist ein Sofa mit Hörnern. | That's not a goat. That's a sofa with horns. |
| `W1_DORF_TOA_1180` | Toadi | Eine Bohnenranke! Sie ist da oben! Ganz bestimmt da oben! | A beanstalk! She's up there! Definitely up there! |
| `W1_DORF_TOA_1200` | Toadi | Dann ist sie in einem anderen Schloss. Das sage ich dann. Das sage ich immer. | Then she's in another castle. That's what I'll say then. That's what I always say. |
| `W1_DORF_PIX_1310` | Pixel | Der Brunnen gurgelt. Ich glaube, er hat Hunger, denn ich kenne dieses Geräusch sehr gut, und zwar von innen. | The well is gurgling. I believe it is hungry, because I know that sound very well, from the inside. |
| `W1_DORF_PIX_1320` | Pixel | Das Schloss da oben bewegt sich nicht. Es ist gut festgemacht oder sehr faul. | The castle up there is not moving. It is either well moored or very lazy. |
| `W1_TAV_MAX_0060` | Max | Er sitzt auf einem Balken und gibt von da oben Anweisungen. Genau so hat er sich sein Leben immer vorgestellt. | He's sitting on a beam, giving orders from up there. This is exactly how he always pictured his life. |
| `W1_TAV_PIX_0080` | Pixel | Endlich sitzt jemand mit Übersicht am Steuer. Von hier oben sieht man einfach alles. | At last, someone with an overview at the helm. From up here you can see everything. |
| `W1_TAV_MAX_0115` | Max | Unter dem Tresen klebt ein Zettel: „Anschreiben nur für Zwerge. Die zahlen wenigstens in Gold.“ | There's a note stuck under the bar: "Tabs for dwarves only. At least they pay in gold." |
| `W1_TAV_MAX_0125` | Max | Am Topfrand ist etwas eingeritzt: „Nichts hineinwerfen, was flüstert.“ | Something's scratched into the rim of the pot: "Do not throw in anything that whispers." |
| `W1_TAV_PIX_0130_2` | Pixel | Ich kann es nicht, und zwar aus Prinzip. Meine Vorfahren haben das Wasser schon immer den Fischen überlassen. | I cannot, on principle. My ancestors have always left water to the fish. |
| `W1_TAV_MAX_0170` | Max | „Gesucht: Drache. Belohnung: fünf Goldmünzen.“ Da ist jemand ziemlich optimistisch, was Drachen angeht. | "Wanted: dragon. Reward: five gold coins." Somebody's pretty optimistic about dragons. |
| `W1_TAV_MAX_0175` | Max | Darunter steht kleiner: „Bitte nicht lebend bringen. Der letzte hat die Theke angezündet.“ | Underneath, in smaller letters: "Please do not bring it in alive. The last one set the bar on fire." |
| `W1_TAV_MAX_0180` | Max | Ein Huhn im Korb. Es guckt mich an, als würde ich ihm noch Geld schulden. | A chicken in a basket. It's looking at me like I still owe it money. |
| `W1_TAV_PIX_0190_2` | Pixel | Ich unterdrücke ihn, und zwar einzig und allein für den Thunfisch. Merk dir das, falls ich je Dankbarkeit verlange. | I am suppressing it, solely for the sake of the tuna. Remember that, should I ever demand gratitude. |
| `W1_TAV_MAX_0205` | Max | Auf dem Sims steht ein Pokal: „Zweiter Platz, Armdrücken gegen Troll.“ Mehr als zwei Teilnehmer hatte das Turnier wohl nicht. | There's a trophy on the mantelpiece: "Second place, arm wrestling against a troll." I doubt the tournament had more than two entrants. |
| `W1_TAV_MAX_0210` | Max | Rostige Schwerter mit Namensschildern: Gerhard, Birgit, Gerhard der Zweite. Humbert hat eindeutig Lieblinge. | Rusty swords with name tags: Gerald, Brenda, Gerald the Second. Humbert definitely has favourites. |
| `W1_TAV_MAX_0225` | Max | Auf der Rückseite von einem Schild steht mit Bleistift: „Gerhard der Dritte?“ Er plant voraus. | On the back of one tag, in pencil: "Gerald the Third?" He plans ahead. |
| `W1_TAV_MAX_0230` | Max | Eine Laute mit einem Becher davor. Soll ich dem Barden eine Münze reinwerfen? Ich hab genau eine, und die brauch ich noch. | A lute with a cup in front of it. Should I toss the bard a coin? I've got exactly one, and I still need it. |
| `W1_TAV_MAX_0240` | Max | Eine Laute mit Becher, aber kein Barde weit und breit. Die Laute wirkt erleichtert. | A lute with a cup, but no bard anywhere. The lute looks relieved. |
| `W1_TAV_MAX_0250` | Max | Ein Ziegenfell-Vorleger, sehr flauschig. Pixel guckt ihn an, als hätte das Fell ihm persönlich was getan. | A goatskin rug, very fluffy. Pixel's looking at it like the fur did something to him personally. |
| `W1_TAV_MAX_0270` | Max | Die Weinkarte: Hauswein, Hauswein rot, Hauswein noch röter. Und ganz unten: „Jahrgang Schicksalsberg, auf Anfrage.“ | The wine list: house wine, house red, house even redder. And right at the bottom: "Mount Doomsday vintage, on request." |
| `W1_TAV_MAX_0275` | Max | Hinter „auf Anfrage“ hat jemand mit Bleistift geschrieben: „Hat noch nie jemand angefragt.“ | After "on request" somebody has pencilled in: "Nobody has ever requested it." |
| `W1_TAV_PIX_0280` | Pixel | „Auf Anfrage“ heißt in jeder Taverne der Welt: ganz hinten im Keller, hinter den Rüben, unter den Spinnweben. | "On request" means the same in every tavern in the world: right at the back of the cellar, behind the turnips, under the cobwebs. |
| `W1_TAV_PIX_0280_2` | Pixel | Wer das bestellt, schickt den Wirt auf eine lange Reise. Ich erwähne das nur, falls jemand einen Wirt loswerden möchte. | Order it, and you send the landlord on a long journey. I only mention it in case anyone wants to get rid of a landlord. |
| `W1_TAV_MAX_0295` | Max | Auf der Rückseite steht: „Wirkung hält eine Stunde. Der Nachgeschmack länger.“ | On the back it says: "Effect lasts one hour. The aftertaste lasts longer." |
| `W1_TAV_MAX_0310` | Max | Humberts Fischsuppe. Die riecht nach Hafen, und zwar nach dem Teil vom Hafen, wo keiner freiwillig hingeht. | Humbert's fish soup. It smells like the harbour, specifically the part of the harbour nobody goes to voluntarily. |
| `W1_TAV_PIX_0380_2` | Pixel | Ich rieche so etwas. Fehlende Dinge haben einen ganz eigenen, enttäuschten Geruch. | I can smell that sort of thing. Missing things have their own particular, disappointed smell. |
| `W1_TAV_MAX_0521` | Max | Darf ich mal probieren? Nur ganz kurz? | Can I have a taste? Just a quick one? |
| `W1_TAV_HUM_0540` | Humbert | Das ist Gerhard, mein Liebling. Daneben Birgit, Gerhard der Zweite und Klaus-Dieter. Klaus-Dieter rostet aus Prinzip. | That's Gerald, my favourite. Next to him Brenda, Gerald the Second and Nigel. Nigel rusts on principle. |
| `W1_TAV_HUM_0560` | Humbert | Und du nennst dein Handy nicht beim Vornamen? Was bist du denn für ein Mensch? | And you don't call your phone by its first name? What kind of person are you? |
| `W1_TAV_MAX_0565` | Max | Es heißt Handy. Mehr hat es sich bei dem Akku ehrlich gesagt noch nicht verdient. | It's called Phone. With that battery, honestly, it hasn't earned anything more. |
| `W1_TAV_HUM_0600` | Humbert | Den Schicksalsberg. Wirklich? Jetzt? … Gut. Das dauert. Fass nichts an. Vor allem nicht Gerhard. | The Mount Doomsday. Really? Now? … Fine. It'll take a while. Don't touch anything. Especially not Gerald. |
| `W1_TAV_MAX_0620` | Max | Was ist mit der Katze? | What's with the cat? |
| `W1_TAV_GOL_0720` | Gollo | Nichtsss. Ein Kästchen. Ein Ring darin. Mein Ssschätzchen. Mein Ausverkaufsartikel. Niemand will ihn. Nicht mal im Sonderangebot. | Nothingsss. A little box. A ring in it. My preciousss. My clearance item. Nobody wants it. Not even on special offer. |
| `W1_TAV_GOL_0740` | Gollo | Der Vulkan! Ja! Nein! Der Wirt guckt. Die Katze guckt. Und wenn keiner guckt, gucke ich. Ich traue mich nicht. | The volcano! Yes! No! The landlord's watching. The cat's watching. And when nobody's watching, I'm watching. I don't dare. |
| `W1_TAV_GOL_0760` | Gollo | Rätsel! Ja! Ich gewinne immer! Was hat einen Hals und keinen Kopf, einen Bauch und keinen Hunger? | Riddles! Yes! I always win! What has a neck and no head, a belly and no hunger? |
| `W1_TAV_MAX_0770` | Max | Eine Flasche. Das steht in jedem Rätselbuch auf der ersten Seite. | A bottle. That's on page one of every riddle book. |
| `W1_TAV_MAX_0785` | Max | Ich hab ein Rätsel für dich: Was hab ich in meiner Tasche? | I've got a riddle for you: what have I got in my pocket? |
| `W1_TAV_GOL_0800` | Gollo | Geh nur. Alle gehen. Der Ring bleibt. Der Ring bleibt immer. | Go on. Everyone goes. The ring stays. The ring always stays. |
| `W1_TAV_PIX_0970_2` | Pixel | Darf ich vorausgehen? Nein. Darf ich hinterhergehen? Unbedingt. | May I lead the way? No. May I follow? Absolutely. |
| `W1_TAV_GOL_1110` | Gollo | Nicht jetzt! Der Wirt! Die Katze! Alle gucken! Frag mich, wenn keiner guckt. | Not now! The landlord! The cat! Everyone's watching! Ask me when nobody's watching. |
| `W1_TAV_MAX_1120` | Max | Gollo. Ich hab ein Rätsel für dich: Was hab ich in meiner Tasche? | Gollo. I've got a riddle for you: what have I got in my pocket? |
| `W1_TAV_GOL_1130` | Gollo | Das ist doch kein Rätsel! Das ist … gemein. Ich rate. Dreimal. Das sind die Regeln. | That's not a riddle! That's … mean. I'll guess. Three times. Those are the rules. |
| `W1_TAV_GOL_1210_2` | Gollo | Ich liebe es. Ich habe verloren. Endlich. | I love it. I've lost. Finally. |
| `W1_TAV_HUM_1270` | Humbert | … Das schmeckt nach Macht. Und nach Gruyère. Das ist der beste Käse meines Lebens. | … That tastes of power. And of Gruyère. That's the best cheese of my life. |
| `W1_TAV_PIX_1300` | Pixel | Gib. Her. Ein Pfötchen voll, mehr verlange ich nicht. | Give. It. A pawful, that is all I ask. |
| `W1_TAV_MAX_1410` | Max | Den nehm ich mit. Humbert sieht's nicht, der poliert. | I'll take that. Humbert won't notice, he's polishing. |
| `W1_TAV_MAX_1422` | Max | Ein Ei, und obendrauf ein Huhn. Es guckt mich an, als hätte ich schon zugegriffen. | An egg, with a hen on top. She's glaring at me like I've already grabbed it. |
| `W1_TAV_PIX_1450` | Pixel | Ein Ei. Weich gekocht. Zum Frühstück. Das kommt auf meine Liste. | An egg. Soft-boiled. For breakfast. That is going on my list. |
| `W1_TAV_PIX_1450_2` | Pixel | Nicht dieses hier, wohlgemerkt, sondern ein eigenes. Ich teile meine Eier nicht mit Kesseln. | Not this one, mind you, but one of my own. I do not share my eggs with cauldrons. |
| `W1_TAV_PIX_1470_2` | Pixel | Sie steht nur für eins auf: schlechte Musik. Beim letzten Barden ist sie bis auf den Dachbalken geflohen. | She only gets up for one thing: bad music. When the last bard played, she fled all the way up to the rafter. |
| `W1_TAV_MAX_1500` | Max | Ein Eimer voll Käse wäre schon verlockend. Aber Humbert hat eine Schwertersammlung, und ich will keins davon näher kennenlernen. | A bucket full of cheese would be tempting. But Humbert has a sword collection, and I don't want to get to know any of them better. |
| `W1_TAV_MAX_1520` | Max | Gerhard bleibt, wo er ist. Ich mag meine Hände, und zwar beide. | Gerald stays where he is. I like my hands, both of them. |
| `W1_TAV_PIX_1610` | Pixel | Der Käse blubbert seit zehn Minuten vor sich hin. Er will gegessen werden, ich höre so etwas. | The cheese has been bubbling away for ten minutes. It wants to be eaten, I can hear that sort of thing. |
| `W1_SCHM_MAX_0010` | Max | Eine Esse. Die ist ungefähr so heiß wie mein Handy, wenn ich drei Stunden am Stück Videos gucke. | A forge. It's about as hot as my phone after three hours of videos in a row. |
| `W1_SCHM_PIX_0020` | Pixel | Warm. Sehr warm. Zu warm. | Warm. Very warm. Too warm. |
| `W1_SCHM_MAX_0080` | Max | Ein leerer Krug, und auf seinem Namensschild steht auch nichts. Da war der Schmied wohl noch nicht so weit. | An empty jug, and there's nothing on its name tag either. I guess the blacksmith wasn't ready yet. |
| `W1_SCHM_SCH_0140` | Schmied | Eine Katze. Frisst sie Eisen? Nein? Dann darf sie bleiben. Sie darf sogar wohnen. | A cat. Does it eat iron? No? Then it can stay. It can even move in. |
| `W1_SCHM_SCH_0220` | Schmied | Seit die Ziege hier wohnt, frisst sie jede Klinge. Pfannen frisst sie nicht. Also Pfannen. Das ist Marktwirtschaft. | Ever since the goat moved in, she eats every blade. She doesn't eat pans. So: pans. That's the market economy. |
| `W1_SCHM_SCH_0280` | Schmied | Du willst sie? Nimm sie! Nimm sie mit! Ich schmiede dir ein Denkmal! Aus Blech, aber ein Denkmal! | You want her? Take her! Take her with you! I'll forge you a monument! Out of tin, but a monument! |
| `W1_SCHM_PIX_0300` | Pixel | Eine Ziege, und sie folgt uns. Ich habe ein ganzes Jahr gebraucht, um deinem Großvater freiwillig zu folgen. | A goat, and she is following us. It took me a whole year to follow your grandfather voluntarily. |
| `W1_SCHM_PIX_0300_2` | Pixel | Sie schafft das in einer Sekunde. Das ist keine Treue, das ist Anbiederung. | She manages it in a second. That is not loyalty, that is sucking up. |
| `W1_SCHM_MAX_0440` | Max | Okay. Milch. Von einer Ziege, mit meinen eigenen Händen. Ich hab immer gedacht, so was passiert nur anderen Leuten. | Okay. Milk. From a goat, with my own hands. I always thought this sort of thing only happened to other people. |
| `W1_SCHM_SCH_0730` | Schmied | Im Bauch. Frag nicht weiter, sonst werd ich traurig. Ich bin eh schon kurz davor. | In her stomach. Don't ask any more, or I'll get sad. I'm close enough already. |
| `W1_SCHM_PIX_0610` | Pixel | Die Ziege kaut, der Schmied seufzt. Das ist hier das ganze Programm, | The goat chews, the blacksmith sighs. That is the entire programme here, |
| `W1_STAB_MAX_0015` | Max | Eine Schachtel ist offen und leer. Der Stab hat sich wohl schon seinen Zauberer ausgesucht. Hoffentlich nicht mich. | One box is open and empty. That wand's probably already chosen its wizard. Hopefully not me. |
| `W1_STAB_MAX_0030` | Max | Ein lila Samtkissen mit drei Dingen drauf. Das ist das Sortiment. Das ganze Sortiment. | A purple velvet cushion with three things on it. That's the range. The entire range. |
| `W1_STAB_MAX_0045` | Max | Er hat einen kleinen Zettel: „Für Zahnfeen und Präzisionszauber.“ Der Zahnstocher hat einen Lebenslauf. | It has a little label: "For tooth fairies and precision spells." The toothpick has a CV. |
| `W1_STAB_MAX_0060` | Max | Ein Kochlöffel aus Holz. Der hat bestimmt schon mehr Eintöpfe gesehen als Zaubersprüche. | A wooden spoon. I bet it's seen more stews than spells. |
| `W1_STAB_MAX_0080` | Max | Ein rundes Fenster, und im Licht tanzt der Staub. Das Licht macht hier mehr Show als die ganze Ware. | A round window, and the dust is dancing in the light. The light puts on more of a show than the whole stock. |
| `W1_STAB_MAX_0085` | Max | Eine Fliege tanzt im Licht. Sie ist der einzige Kunde, den ich hier bisher gesehen hab. | A fly is dancing in the light. It's the only customer I've seen in here so far. |
| `W1_STAB_MAX_0095` | Max | Er nickt, als hätte er mich schon erwartet. Hoffentlich hat er nicht auch meinen Stab erwartet, ich hab nämlich keinen. | He's nodding like he's been expecting me. Hopefully he wasn't expecting my wand as well, because I don't have one. |
| `W1_STAB_STA_0110` | Stabmacher | Oho, ein Kater. Schnurrhaare in Stabqualität. Darf ich eins? Nur eins? Nein? Schade. | Oho, a tomcat. Wand-quality whiskers. May I have one? Just one? No? Pity. |
| `W1_STAB_PIX_0120_2` | Pixel | Die Hoffnung riecht schon ein wenig abgestanden, aber das sage ich ihm lieber nicht. | The hope smells a little stale already, but I would rather not tell him. |
| `W1_STAB_STA_0226` | Stabmacher | Er bleibt bei dir. Ein Löffel ist treu, wenn man ihm einen Grund dazu gibt. Mehr verlangt er nicht. | It'll stay with you. A spoon is loyal if you give it a reason to be. That's all it asks. |
| `W1_STAB_STA_0240_2` | Stabmacher | Das nenne ich Berufung. | That's what I call a calling. |
| `W1_STAB_MAX_0270` | Max | Was ist mit der Socke da? | What about that sock? |
| `W1_STAB_STA_0280` | Stabmacher | Ein Probestück. Der Sortierhut von Hoggelwarz ist in Rente, die Schule hat kein Geld, ich habe Socken. Das ist der Prototyp. | A sample. Hogglewarz's Sorting Hat has retired, the school has no money, I have socks. That's the prototype. |
| `W1_STAB_MAX_0410` | Max | Ein Zahnstocher. Er wählt mich nicht, er pikst mich nur. | A toothpick. It's not choosing me, it's just poking me. |
| `W1_STAB_MAX_0440` | Max | Ein Kochlöffel. Er liegt in meiner Hand, und dann fällt er raus. Nicht gewählt, würde ich sagen. | A wooden spoon. It lies in my hand, and then it falls out. Not chosen, I'd say. |
| `W1_STAB_MAX_0480` | Max | Thunfisch klebt nicht, Thunfisch stinkt. Das ist laut Pixel ein wichtiger Unterschied. | Tuna doesn't stick, tuna stinks. According to Pixel, that's an important difference. |
| `W1_STAB_PIX_0490_2` | Pixel | Noch so eine Beleidigung, und ich wechsle die Seite. Ich weiß noch nicht, auf welche, aber es wird nicht deine sein. | One more insult like that and I am switching sides. I do not know yet which side, but it will not be yours. |
| `W1_STAB_MAX_0550` | Max | Klebt. Ich nenne das eine Bindung. | Sticky. I call that a bond. |
| `W1_STAB_MAX_0560` | Max | Eine rot-weiß gestreifte Socke. Sie sortiert, aber wonach, weiß keiner so genau. | A red-and-white striped sock. It sorts, but nobody really knows by what. |
| `W1_STAB_PIX_0570` | Pixel | Sie hat mich soeben einsortiert, und zwar unter „Edel“. | She has just sorted me, under "Noble". |
| `W1_STAB_MAX_0580` | Max | Hm. Hm. Hmm. Sie denkt nach, und zwar über mich. Das macht sonst eigentlich keiner. | Hm. Hm. Hmm. It's thinking, and it's thinking about me. Nobody else ever does that. |
| `W1_STAB_MAX_0590` | Max | Schwing. Nichts. Noch nichts. Aber es hat sich schon ziemlich dramatisch angefühlt. | Swish. Nothing. Not yet. But it did feel pretty dramatic. |
| `W1_STAB_STA_0730` | Stabmacher | Das sagen alle. Dann wählt sie ein Stab, und sie kommen nie wieder los. | That's what they all say. Then a wand chooses them and they can never get away. |
| `W1_STAB_PIX_0740` | Pixel | Er redet über Zauberstäbe genau so, wie dein Großvater über Fernbedienungen redet: mit Andacht und ohne Ende. | He talks about wands exactly the way your grandfather talks about remotes: with reverence and without end. |
| `W1_STAB_PIX_0740_2` | Pixel | Ich schlafe bei beiden zuverlässig ein, und das meine ich als Kompliment. | I reliably fall asleep at both, and I mean that as a compliment. |
| `W1_HOGG_PIX_0020` | Pixel | Ich verliere Haare, das ist Fellpflege und keine Einladung! | I am shedding, that is grooming, not an invitation! |
| `W1_HOGG_MAX_0115` | Max | In eine Bank ist ein Herz geritzt: „A. + Kelle“. Der Schulleiter saß hier selbst mal. | There's a heart carved into one desk: "A. + ladle". The headmaster used to sit here himself. |
| `W1_HOGG_MAX_0125` | Max | Ganz unten in der Ecke steht doch was: „Nicht wegwischen!“ Drumherum ist alles weggewischt. | Right down in the corner there is something after all: "Do not wipe!" Everything around it has been wiped. |
| `W1_HOGG_MAX_0137` | Max | Nur rühren bringt nichts. Ein Zaubertrank braucht Zutaten, und zwar mehr als Hoffnung. | Just stirring won't do it. A potion needs ingredients, and more than hope. |
| `W1_HOGG_PIX_0150_2` | Pixel | Aber ich lasse mich bitten. Mindestens zweimal, und beim zweiten Mal bitte mit mehr Gefühl. | But I like to be asked. At least twice, and the second time with more feeling, please. |
| `W1_HOGG_MAX_0165` | Max | Draußen fliegt ein Schüler vorbei, rückwärts. Er winkt, als wäre das so geplant. | A pupil flies past outside, backwards. He waves as if that were the plan. |
| `W1_HOGG_MAX_0180` | Max | Eine Socke mit Löchern, die auf einem Hocker liegt wie ein Ehrengast. | A sock full of holes, lying on a stool like a guest of honour. |
| `W1_HOGG_MAX_0205` | Max | Am Stiel hängt ein Schild: „Übungsbesen. Fliegt nicht. Fegt nur, und das ungern.“ | There's a tag on the handle: "Practice broom. Does not fly. Only sweeps, and not gladly." |
| `W1_HOGG_MAX_0210` | Max | Toadi steht in der Tür und drückt die Daumen, und zwar beide. Mehr hat er auch nicht. | Toadi's standing in the doorway with his fingers crossed, both hands. That's all the fingers he's got. |
| `W1_HOGG_PIX_0220_2` | Pixel | Und zwar frittierte. Ich rieche mindestens dreihundert Jahre Bratfett, und ich bin beeindruckt. | Deep-fried history. I can smell at least three hundred years of frying fat, and I am impressed. |
| `W1_HOGG_ALW_0320` | Alwin | Den Trank des Leuchtens brauen. Das Rezept: ein Ei, ein Krug Milch, ein Leuchtpilz. Zum Schluss die geheime Zutat aus dem Regal. | Brew the Potion of Glowing. The recipe: one egg, one jug of milk, one glow mushroom. And finally the secret ingredient from the shelf. |
| `W1_HOGG_ALW_0402` | Alwin | Ich habe auch gelacht. Er hat sehr laut geniest. Ich denke oft an ihn, meistens, wenn es blüht. | I laughed too. He sneezed very loudly. I think of him often, mostly when things are in bloom. |
| `W1_HOGG_PIX_0990` | Pixel | Ich bewege mich nicht. Ich bin Dekoration, und zwar die hochwertigste in diesem Raum. | I am not moving. I am decoration, and the finest in this room. |
| `W1_HOGG_ALW_1000` | Alwin | Das sagen sie alle. Der Besen glaubt es keinem. | That's what they all say. The broom doesn't believe anyone. |
| `W1_HOGG_MAX_0560` | Max | Käse rein, und es wird ein Auflauf. Alwin hat bestimmt Regeln dagegen. Glaube ich zumindest. | Cheese in, and it turns into a bake. I bet Alwin has rules against that. I think. |
| `W1_HOGG_ALW_0580` | Alwin | Drei Zutaten. Jetzt die letzte: eine der sechs Flaschen. Wähle weise. Oder schnell. Beides ergibt eine Geschichte. | Three ingredients. Now the last one: one of the six bottles. Choose wisely. Or quickly. Either way you get a story. |
| `W1_HOGG_ALW_0610` | Alwin | Sechs Flaschen im Regal, so lautet die Zahl: ein Trank, ein Öl, zweimal Gift, zweimal Saft. Mehr hat mein Regal nie geschafft. | Six bottles on my shelf, count them and see: one potion, one oil, two poisons, two juices there be. My shelf held no more, take it from me. |
| `W1_HOGG_ALW_0620_2` | Alwin | Und am Rand des Regals steht nie, was du suchst. Mehr reimt sich nicht, auch wenn du fluchst. | And the ends of the shelf never hold what you're after, I fear. That's all of my rhymes, so don't shed a tear. |
| `W1_HOGG_PIX_0650` | Pixel | Pilz, und zwar bitter. Wer das trinkt, wird selbst einer. | Mushroom, and bitter. Whoever drinks this will become one. |
| `W1_HOGG_MAX_0720` | Max | Ich bin ein Pilz. Ich fühl mich irgendwie … bodenständig. | I'm a mushroom. I feel kind of … grounded. |
| `W1_HOGG_MAX_0770` | Max | Flasche drei. Nicht am Rand, nicht groß, und das Fischöl steht rechts daneben. Pixel, du hast gelogen. | Bottle three. Not at the edge, not big, and the fish oil's right next to it on the right. Pixel, you lied. |
| `W1_HOGG_MAX_0772` | Max | Flasche drei. Nicht am Rand, nicht groß, und das Fischöl steht rechts daneben. | Bottle three. Not at the edge, not big, and the fish oil's right next to it on the right. |
| `W1_HOGG_ALW_0820` | Alwin | Und weil du bestanden hast, zeige ich dir, wie es nicht geht. Moderworts Zeugnis. Aus dem Archiv. Als Abschreckung. | And because you passed, I'll show you how not to do it. Mouldword's school report. From the archive. As a deterrent. |
| `W1_HOGG_MAX_0830` | Max | „Kräuterkunde: ungenügend. Zaubertränke: ungenügend. Bosheit: befriedigend.“ Und eine Notiz: „Für meinen Mo-Knuddel, stolz!“ | "Herbology: fail. Potions: fail. Malice: satisfactory." And a note: "For my Mo-Cuddles, proud!" |
| `W1_HOGG_ALW_0850` | Alwin | Seine Mutti hat es unterschrieben. Er hat es nie abgeholt. Ich glaube, genau deswegen. | His mummy signed it. He never collected it. I think that's exactly why. |
| `W1_HOGG_MAX_0860` | Max | Ein Zeugnis mit Kosenamen drauf. Das ist schlimmer als jedes Klassenfoto, auf dem man blinzelt. | A school report with a pet name on it. That's worse than any class photo where you blinked. |
| `W1_HOGG_MAX_0890` | Max | Bei Betragen steht eine Eins mit Sternchen, und unten drunter: „herausragend böse“. | Conduct: top marks with a star, and underneath: "outstandingly evil". |
| `W1_HOGG_MAX_0940` | Max | Eine Flasche pro Versuch. Wenn ich zwei auf einmal reinkippe, kommt bestimmt kein Trank raus, sondern Chaos. | One bottle per go. If I tip two in at once, I bet I won't get a potion, just chaos. |
| `W1_HOGG_PIX_0910_2` | Pixel | Du könntest ruhig mitmachen. Wenigstens beim Summen. | You could join in. At least with the humming. |
| `W1_HOGG_PIX_0920_2` | Pixel | Ich fühle mich gleichzeitig geschmeichelt und bedroht, und das ist bei mir ein seltener Zustand. | I feel flattered and threatened at the same time, and that is a rare state for me. |
| `W1_BRUE_MAX_0030` | Max | Ein Schild mit mehr Paragrafen als mein Handyvertrag. Die Märchen-Satzung. | A sign with more clauses than my phone contract. The Fairy Tale Statutes. |
| `W1_BRUE_MAX_0035` | Max | Paragraf zwölf: „Trolle dürfen nicht nass werden, ohne vorher Bescheid zu sagen.“ Okay. Merk ich mir. | Clause twelve: "Trolls may not get wet without giving prior notice." Okay. Noted. |
| `W1_BRUE_WAL_0050` | Waldemar | Paragraf 2: Jeder Bock spricht seinen Satz. Der Kleine: „Friss mich nicht, mein Bruder ist fetter.“ | Clause 2: Each goat says its line. The little one: "Don't eat me, my brother is fatter." |
| `W1_BRUE_WAL_0050_2` | Waldemar | Der Mittlere: „Friss mich nicht, mein Bruder ist noch fetter.“ Der Große: „Friss mich doch, wenn du dich traust.“ | The middle one: "Don't eat me, my brother is even fatter." The big one: "Eat me, then, if you dare." |
| `W1_BRUE_WAL_0060` | Waldemar | Paragraf 3: Der Troll geht ins Wasser. Paragraf 14b: Leihgaben sind zurückzugeben. | Clause 3: The troll goes into the water. Clause 14b: Borrowed items are to be returned. |
| `W1_BRUE_MAX_0090` | Max | Ein Grammophon unter der Brücke. Der Troll hört heimlich Musicals, und ich werde das keinem erzählen. | A gramophone under the bridge. The troll secretly listens to musicals, and I'm not telling anyone. |
| `W1_BRUE_MAX_0105` | Max | Am Rand steht mit Bleistift: „Hier lauter singen. Mehr Gefühl. Weniger Brücke.“ | In the margin, in pencil: "Sing louder here. More feeling. Less bridge." |
| `W1_BRUE_GRA_0110` | Grammophon | … und zwischen zwei Liedern: Milch im Angebot. Nur heute. Nur für Vergessliche. | … and between two songs: milk on special offer. Today only. For the forgetful only. |
| `W1_BRUE_MAX_0150` | Max | Der Troll. Er steht so gerade, als hätte er ein Lineal verschluckt, und dazu trägt er eine Fliege. | The troll. He's standing so straight it's like he swallowed a ruler, and he's wearing a bow tie. |
| `W1_BRUE_PIX_0160_2` | Pixel | Und zwar nach einer, von der er seiner Mutter noch nichts erzählt hat. | And one he has not told his mother about yet. |
| `W1_BRUE_MAX_0190` | Max | Da steht ein Troll mit Regelbuch. Da geh ich nicht einfach drüber, das endet bestimmt mit einem Paragrafen. | There's a troll standing there with a rulebook. I'm not just walking across, that's definitely going to end with a clause. |
| `W1_BRUE_WAL_0220` | Waldemar | Regel eins: Niemand überquert die Brücke, bevor das Märchen abgelaufen ist. Regel zwei: siehe Regel eins. Regel drei: Lies das Schild. | Rule one: Nobody crosses the bridge before the fairy tale has run its course. Rule two: see rule one. Rule three: read the sign. |
| `W1_BRUE_WAL_0240` | Waldemar | Das mit den drei Ziegenböcken. Klein, mittel, groß, jeder sagt seinen Satz, und am Ende gehe ich ins Wasser. | The one with the three billy goats. Little, middle, big, each says its line, and at the end I go into the water. |
| `W1_BRUE_WAL_0260` | Waldemar | Nichts! Schlager! Marschmusik! Trollmusik! | Nothing! Folk songs! Marching music! Troll music! |
| `W1_BRUE_WAL_0260_2` | Waldemar | … Musicals. Sag es niemandem. Trolle hören keine Musicals. Es steht in keiner Satzung, aber in jedem Blick. | … Musicals. Don't tell anyone. Trolls don't listen to musicals. It's not in any statute, but it's in every look. |
| `W1_BRUE_WAL_0266` | Waldemar | Paragraf acht: Gefühle sind vorher anzumelden. Ich melde sie jedes Mal an, und jedes Mal lehne ich sie ab. | Clause eight: feelings must be registered in advance. I register them every time, and every time I reject them. |
| `W1_BRUE_WAL_0280` | Waldemar | Ich sinke wie ein Paragraf. Aber die Satzung sagt Wasser, also Wasser. Ich bin Troll, kein Anwalt. Leider. | I sink like a clause. But the statutes say water, so water. I'm a troll, not a lawyer. Sadly. |
| `W1_BRUE_WAL_0300` | Waldemar | Hier? Vor der Brücke? Niemals. Die Akustik. Im Wald, zwischen den Pilzen, da trägt der Ton. | Here? In front of the bridge? Never. The acoustics. In the forest, between the mushrooms, that's where the sound carries. |
| `W1_BRUE_WAL_0460_2` | Waldemar | Nein. Steht nirgends. Zugelassen. Mit Bauchschmerzen. | No. Doesn't say so anywhere. Admitted. With a stomach ache. |
| `W1_BRUE_MAX_0467` | Max | Die braucht kein Kostüm. Mir fehlt die kleine Ziege, nicht noch eine große. | She doesn't need a costume. I'm missing the small goat, not another big one. |
| `W1_BRUE_WAL_0480` | Waldemar | HALT! Paragraf eins! Der Kleine zuerst! Alle zurück auf Anfang! | STOP! Clause one! The little one first! Everyone back to the start! |
| `W1_BRUE_PIX_0500` | Pixel | Ich gehe. Auf allen vieren. In einem Teppich. | I am going. On all fours. In a rug. |
| `W1_BRUE_PIX_0500_2` | Pixel | Wenn das irgendjemand filmt, wechsle ich den Haushalt, und zwar noch heute. | If anyone films this, I am moving to a different household, today. |
| `W1_BRUE_WAL_0510` | Waldemar | Der Kleine. Korrekt. Und der Satz? | The little one. Correct. And the line? |
| `W1_BRUE_WAL_0520` | Waldemar | Der Mittlere. Korrekt. Und der Satz? | The middle one. Correct. And the line? |
| `W1_BRUE_WAL_0620` | Waldemar | Das ist kein Satz. Das ist ein Laut. Paragraf zwei verlangt den Satz. Auf Ziegisch meinetwegen, aber den Satz. | That's not a line. That's a noise. Clause two demands the line. In Goatish if you must, but the line. |
| `W1_BRUE_PIX_0640` | Pixel | Ich spreche fließend Ziegisch. Das hat mir meine Großmutter beigebracht, eine Stallkatze von hohem Rang. | I speak fluent Goatish. My grandmother taught me, a stable cat of high rank. |
| `W1_BRUE_MAX_0650` | Max | „Friss mich nicht, mein Bruder ist fetter.“ „Friss mich nicht, mein Bruder ist noch fetter.“ | "Don't eat me, my brother is fatter." "Don't eat me, my brother is even fatter." |
| `W1_BRUE_MAX_0650_2` | Max | „Friss mich doch, wenn du dich traust.“ Vorgelesen. Zufrieden? | "Eat me, then, if you dare." Read out. Happy? |
| `W1_BRUE_PIX_0660_2` | Pixel | Ich sage das als Katze, und es war trotzdem zutiefst demütigend. Ich habe nicht einmal einen Bruder. | I say this as a cat, and it was still deeply humiliating. I do not even have a brother. |
| `W1_BRUE_PIX_0670` | Pixel | Ich spreche fließend Ziegisch. Aber was soll ich ihr sagen? Erst muss jemand ihren Text vorlesen. | I speak fluent Goatish. But what am I supposed to tell her? Someone has to read out her lines first. |
| `W1_BRUE_WAL_0670` | Waldemar | Akzeptiert. Mit Vorbehalt. Weiter. | Accepted. With reservations. Next. |
| `W1_BRUE_WAL_0700` | Waldemar | Sie sagte: „Friss das Buch, der Troll ist fetter!“ Das ist nicht der Text! Und das ist mein Buch! | She said: "Eat the book, the troll is fatter!" That's not the text! And that's my book! |
| `W1_BRUE_WAL_0740` | Waldemar | „Friss mich nicht, mein Bruder ist noch fetter.“ Korrekt. Wortlaut eingehalten. | "Don't eat me, my brother is even fatter." Correct. Wording observed. |
| `W1_BRUE_WAL_0770` | Waldemar | Sie sagte: „Friss mich doch, ich mach ein Nickerchen.“ Das ist keine Drohung! Das ist eine Mittagspause! | She said: "Eat me, then, I'm having a nap." That's not a threat! That's a lunch break! |
| `W1_BRUE_WAL_0810` | Waldemar | „Friss mich doch, wenn du dich traust.“ Korrekt. Und ich traue mich nicht. Das steht nicht im Text, das ist privat. | "Eat me, then, if you dare." Correct. And I don't dare. That's not in the text, that's private. |
| `W1_BRUE_MAX_0930` | Max | Ich schubs keinen Troll in einen Bach, nicht mal für ein Ei. Da muss es noch eine andere Lösung geben. | I'm not shoving a troll into a stream, not even for an egg. There has to be some other way. |
| `W1_BRUE_WAL_1000` | Waldemar | Die Brücke ist frei. Und: Paragraf 14b. Leihgaben sind zurückzugeben. | The bridge is clear. And: clause 14b. Borrowed items are to be returned. |
| `W1_BRUE_WAL_1070` | Waldemar | Finger weg von meinem Bach. Paragraf elf: Wasser bleibt, wo es wohnt. Hol dir eigenes. | Hands off my stream. Clause eleven: water stays where it lives. Get your own. |
| `W1_BRUE_PIX_1110_2` | Pixel | Ich lege mich gleich hin, um das auszugleichen. Aus medizinischen Gründen. | I shall lie down shortly to compensate. For medical reasons. |
| `W1_BRUE_PIX_1120` | Pixel | Unter der Brücke läuft Musik. Sehr leise, sehr heimlich und sehr schlecht versteckt. | There is music playing under the bridge. Very quietly, very secretly and very badly hidden. |
| `W1_WASS_TOA_0020` | Toadi | Danke, Max! Aber die Prinzessin ist in einem anderen Schloss! | Thank you, Max! But the princess is in another castle! |
| `W1_WASS_PIX_0050_2` | Pixel | Ich höre so etwas. Ein Satz klingt anders, wenn man ihn zum hundertsten Mal sagt. | I can hear that sort of thing. A sentence sounds different the hundredth time you say it. |
| `W1_WASS_MAX_0065` | Max | Darunter, kleiner: „Haustiere erlaubt. Außer Fische. Fische sind Vormieter.“ | Underneath, smaller: "Pets allowed. Except fish. The fish are previous tenants." |
| `W1_WASS_MAX_0090` | Max | Zugeklebt, und außerdem nicht meins. Das sind zwei Gründe, und schon der erste reicht. | Taped shut, and not mine anyway. That's two reasons, and the first one's enough. |
| `W1_WASS_MAX_0110` | Max | Ein Ruderboot ohne Ruder. Die Ruder hat sie eingepackt. Die Frau denkt mit. | A rowing boat without oars. She's packed the oars. The woman thinks ahead. |
| `W1_WASS_MAX_0120` | Max | Ein Schwan. Er guckt, als wäre ich an irgendetwas schuld. | A swan. It's looking at me like I'm to blame for something. |
| `W1_WASS_PIX_0155_2` | Pixel | Ich wollte nur, dass du dich erschreckst, und ich sage mit einer gewissen Befriedigung: Es hat geklappt. | I only wanted to give you a fright, and I say with a certain satisfaction: it worked. |
| `W1_WALD_PIX_0040` | Pixel | Nicht essen. Ich sage das zu mir selbst, und zwar laut. | Do not eat. I am saying that to myself, out loud. |
| `W1_WALD_PIX_0040_2` | Pixel | Es hilft ein bisschen. Nicht viel, aber ein bisschen. | It helps a little. Not much, but a little. |
| `W1_WALD_MAX_0080` | Max | Ein Lieferkarren voller Kisten: „Zerbrechlich“, „Oma“ und „Ziege, Ersatz“. | A delivery cart full of crates: "Fragile", "Grandma" and "Goat, spare". |
| `W1_WALD_MAX_0087` | Max | Lauter Kisten mit „Oma“ drauf. Ich glaub, da verwechsel ich lieber nichts. | Nothing but boxes marked "Grandma". I'd better not mix anything up. |
| `W1_WALD_MAX_0095` | Max | Auf der Rückseite steht: „Bei Wolfsbiss zweimal auftragen.“ Sehr praktisch. Und ziemlich beunruhigend. | On the back it says: "For wolf bites, apply twice." Very practical. And fairly worrying. |
| `W1_WALD_PIX_0105` | Pixel | Ich habe noch einmal geschnuppert. Tomate mit sehr viel Zucker, und sie tut trotzdem so, als wäre sie Blut. | I had another sniff. Tomato with a great deal of sugar, and it still pretends to be blood. |
| `W1_WALD_PIX_0135_2` | Pixel | Das ist keine Mode, das ist ein Röntgenbild, und ich wollte niemandes Zehen so genau kennen. | That is not fashion, it is an X-ray, and I never wished to know anyone's toes that well. |
| `W1_WALD_MAX_0150` | Max | Ein Stolleneingang mit Plakaten davor. Die Goblins streiken. | A mine entrance with posters in front. The goblins are on strike. |
| `W1_WALD_MAX_0155` | Max | Auf einem Plakat steht: „Kein Gold ohne Pausen!“ Auf einem anderen: „Mehr Pausen!“ Da ist eine Bewegung entstanden. | One poster says: "No gold without breaks!" Another one: "More breaks!" A movement has formed. |
| `W1_WALD_MAX_0165` | Max | Sie hakt eine Liste ab: ein Haken bei „Oma“, ein Fragezeichen bei „Wolf“ und ein Smiley bei „Trinkgeld“. | She's ticking off a list: a tick next to "Grandma", a question mark next to "Wolf" and a smiley next to "Tip". |
| `W1_WALD_MAX_0170` | Max | Verdrehte Bäume. Als hätte jemand den Wald beim Wachsen gestört. | Twisted trees. Like someone disturbed the forest while it was growing. |
| `W1_WALD_ROT_0190` | Rotkäppchen | Eine Katze! Hallo! Ich hab Katzenfutter dabei. Nein, hab ich nicht. Das war ein Lieferdienst-Reflex. | A cat! Hi! I've got cat food with me. No, I don't. That was a delivery reflex. |
| `W1_WALD_MAX_0230` | Max | Kann ich eine Flasche Ketchup haben? | Can I have a bottle of ketchup? |
| `W1_WALD_ROT_0260` | Rotkäppchen | Welcher Wolf? Ach, der. Der ist Kunde. Bestellt immer Nachthemden in Oma-Größe. Ich frag nicht. Trinkgeld stimmt. | What wolf? Oh, him. He's a customer. Always orders nighties in Grandma size. I don't ask. The tips are good. |
| `W1_WALD_ROT_0280` | Rotkäppchen | Niesrosen. Gehen nur auf, wenn einer singt. Richtig singt. Ich hab's probiert. Sie sind zugegangen. Fester. | Sneezeroses. They only open when someone sings. Really sings. I tried. They closed. Tighter. |
| `W1_WALD_PIX_0430` | Pixel | Du singst wie ein Modem. Ich meine das als Kompliment. | You sing like a modem. I mean that as a compliment. |
| `W1_WALD_PIX_0430_2` | Pixel | An das Modem. Die Dinger hatten wenigstens Rhythmus. | To the modem. At least those things had rhythm. |
| `W1_WALD_PIX_0440_2` | Pixel | Im Hinterhof war ich legendär. Die Nachbarn haben jede Nacht Schuhe nach mir geworfen, aus reiner Begeisterung. | In the back yard I was legendary. The neighbours threw shoes at me every night, out of sheer enthusiasm. |
| `W1_WALD_WAL_0460` | Waldemar | Hier. Zwischen den Pilzen. Sieht jemand zu? | Here. Between the mushrooms. Is anyone watching? |
| `W1_WALD_WAL_0500` | Waldemar | … doch heute Nacht, da sag ich: WAAASSEEER! | … but tonight, tonight I sing: WAAATEEER! |
| `W1_WALD_NAR_0510` | Erzähltext | Die Rosen öffnen sich eine nach der anderen. Eine rosa Wolke steigt auf. | The roses open one after another. A pink cloud rises. |
| `W1_WALD_MAX_0530` | Max | Die Socke sortiert schon: „Pollen, Kategorie: Niesen.“ Danke, Socke. | The sock is already sorting: "Pollen, category: sneezing." Thanks, sock. |
| `W1_WALD_PIX_0540_2` | Pixel | Das war nicht ich. Das war die Natur. Durch mich. | That was not me. That was nature. Through me. |
| `W1_WALD_WAL_0550` | Waldemar | War es … gut? Sei ehrlich. Paragraf dreizehn: Kritik muss konstruktiv sein. | Was it … good? Be honest. Clause 13: criticism must be constructive. |
| `W1_WALD_MAX_0600` | Max | Eine Socke voller Pollen. Wer das anfasst, niest sich die Nase weg. Wer eine hat. | A sock full of pollen. Anyone who touches it will sneeze their nose off. If they have one. |
| `W1_WALD_ROT_0740` | Rotkäppchen | Lieferung? Nein? Schade. Ich steh hier, bis die Goblins ihren Ketchup abholen. Das kann dauern, die streiken. | Delivery? No? Shame. I'm standing here until the goblins pick up their ketchup. Could take a while, they're on strike. |
| `W1_WALD_PIX_0720_2` | Pixel | Ich bin es nicht, falls du fragst. Ich beobachte dich von hier aus, und das ist etwas völlig anderes. | It is not me, in case you are wondering. I am watching you from over here, and that is something entirely different. |
| `W1_LUFT_MAX_0010` | Max | Ich bin oben und steh auf einer Wolke. Mein Physiklehrer würde jetzt weinen, und zwar zu Recht. | I'm up top, standing on a cloud. My physics teacher would be crying right now, and rightly so. |
| `W1_LUFT_PIX_0020_2` | Pixel | Und damit das klar ist: Mit jemand meine ich dich. | And just so we are clear: by someone, I mean you. |
| `W1_LUFT_MAX_0055` | Max | In den Bogen sind Wolken geschnitzt, und zwar aus Wolke. | There are clouds carved into the arch, made of cloud. |
| `W1_LUFT_MAX_0060` | Max | Kinderschrift mit Kreide: „…-Bärchen war hier.“ Der Anfang ist weggewischt. | Child's handwriting in chalk: "…-Teddy was here." The beginning has been wiped off. |
| `W1_LUFT_MAX_0090` | Max | Ein Balkon mit Aussicht auf alles. Das Geländer hat bestimmt noch nie einen Prüfer gesehen. | A balcony with a view of everything. That railing has definitely never met a safety inspector. |
| `W1_LUFT_SPI_0100` | Spiegel | Spiegel, Spiegel … ach, du bist's. Sehr schöne Haare. Sehr lebendig. Sehr mutig. | Mirror, mirror … oh, it's you. Very nice hair. Very lively. Very brave. |
| `W1_LUFT_SPI_0120` | Spiegel | Ein prachtvoller Kater! Die Statur eines Löwen! Das Ohr: ein Charakterzug! | A magnificent tomcat! The build of a lion! The ear: a mark of character! |
| `W1_LUFT_PIX_0130` | Pixel | Endlich jemand mit Augen im Kopf. Wir nehmen ihn mit. | At last, someone with eyes in his head. We are taking him with us. |
| `W1_LUFT_PIX_0130_2` | Pixel | Nein? Dann komme ich eben jeden Tag hierher. Ich habe nichts gegen lange Wege, solange man mich trägt. | No? Then I shall simply come here every day. I do not mind long journeys, as long as I am carried. |
| `W1_LUFT_MAK_0180` | Maklerin | Ein Haustier. Zuschlag. Pro Haar. | A pet. Surcharge. Per hair. |
| `W1_LUFT_ZEL_0190` | Zeldina | Ein Kater! Komm her. Nein? Gut. Katzen, die nicht kommen, sind die ehrlichen. | A cat! Come here. No? Fine. Cats that don't come are the honest ones. |
| `W1_LUFT_ZEL_0220` | Zeldina | Zeldina. Ohne Prinzessin, bitte. Ich suche eine Wohnung, keinen Retter. | Zeldina. Skip the princess, please. I'm looking for a flat, not a rescuer. |
| `W1_LUFT_MAX_0830` | Max | Und der Drache? Der Turm? Das ganze Entführungsding? | And the dragon? The tower? The whole kidnapping thing? |
| `W1_LUFT_MAX_0280` | Max | Was ist mit der Maklerin? | What about the estate agent? |
| `W1_LUFT_MAK_0450` | Maklerin | Haustier? Katzenzuschlag. Plus Haarzuschlag. Plus Zuschlag für den Blick, den er mir gerade zuwirft. | A pet? Cat surcharge. Plus hair surcharge. Plus a surcharge for the look he's giving me right now. |
| `W1_LUFT_PIX_0460` | Pixel | Das ist kein Blick. Das ist mein Gesicht. | That is not a look. That is my face. |
| `W1_LUFT_MAK_0490` | Maklerin | Sieben Stockwerke … Turmlage … „Gesucht“. Das heißt: motivierter Verkäufer. | Seven floors … tower location … "Wanted". That means: motivated seller. |
| `W1_LUFT_ZEL_0580` | Zeldina | Sieben Stockwerke. Turmlage. Ich hab's gehört. | Seven floors. Tower location. I heard. |
| `W1_LUFT_PIX_0590_2` | Pixel | Ich brauche Thunfisch, und zwar sofort. Ausschließlich zur Stabilisierung meines Kreislaufs. | I need tuna, immediately. Purely to stabilise my circulation. |
| `W1_LUFT_TOA_0600` | Toadi | Danke, Max! Aber die Prinzessin ist in einem anderen … | Thank you, Max! But the princess is in another … |
| `W1_LUFT_TOA_0620` | Toadi | … Schloss. Hoheit! Gefunden! Ich habe dich gefunden! | … castle. Your Highness! Found you! I found you! |
| `W1_LUFT_ZEL_0740` | Zeldina | Wohnen. Einziehen. Nie wieder umziehen. Vielleicht einen Kronleuchter. Ich träume groß, aber mit Festpreis. | Live there. Move in. Never move again. Maybe a chandelier. I dream big, but at a fixed price. |
| `W1_BERG_MAX_0025` | Max | Einer hat ein Schild „Wir sind Goblins, keine Maschinen“. Darunter: „Okay, Maschinen auch nicht.“ | One of them has a sign: "We are goblins, not machines." Underneath: "Okay, not machines either." |
| `W1_BERG_MAX_0035` | Max | Auf der Rückseite von einem Schild steht eine Einkaufsliste: Pilze, Kaffee, Würde. | On the back of one sign there's a shopping list: mushrooms, coffee, dignity. |
| `W1_BERG_MAX_0055` | Max | Ein Zettel klebt dran: „Kaffee nur für Gewerkschaftsmitglieder.“ Darunter: „Und auch nicht.“ | There's a note stuck to it: "Coffee for union members only." Underneath: "Not them either." |
| `W1_BERG_PIX_0060` | Pixel | Kaffee von vorgestern. So riecht Resignation, und zwar mit Filter. | Coffee from the day before yesterday. That is what resignation smells like. Filtered. |
| `W1_BERG_MAX_0080` | Max | Eine Steinwand mit einer Rune drauf. Das sieht nach einer Tür aus, aber auch sehr nach „noch nicht“. | A stone wall with a rune on it. That looks like a door, but also very much like "not yet". |
| `W1_BERG_MAX_0090` | Max | Die Rune leuchtet. Das ist der Kellereingang zum Turm, also geht's nach oben erst mal nach unten. | The rune is glowing. That's the cellar entrance to the tower, so the way up starts by going down. |
| `W1_BERG_MAX_0095` | Max | Die Rune pulsiert, als hätte sie Herzklopfen. | The rune's pulsing like it has a racing heart. |
| `W1_BERG_MAX_0110` | Max | Ein dünner Goblin mit Spitzhacke und Stirnlampe. Die Lampe ist aus, und das ist der ganze Streik. | A skinny goblin with a pickaxe and a head torch. The torch is off, and that's the whole strike. |
| `W1_BERG_MAX_0150` | Max | Sie zischt mich an. Verstanden: kein Kaffee. | It's hissing at me. Understood: no coffee. |
| `W1_BERG_GRI_0180` | Grimmzahn | Eine Katze. Gewerkschaft der Katzen? Gibt's nicht? Und das lasst ihr euch gefallen? | A cat. A cats' union? There isn't one? And you put up with that? |
| `W1_BERG_GRI_0322` | Grimmzahn | Der Herr vom Turm liefert keine. Er sagt, Dunkelheit gehört zum Konzept. Er selbst wohnt ganz oben, wo die Sonne scheint. | The lord of the tower won't supply any. He says darkness is part of the concept. He lives right at the top himself, where the sun shines. |
| `W1_BERG_GRI_0340` | Grimmzahn | Licht. Und einen Tarifvertrag. Schriftlich. Unterschrieben mit Blut. Wir sind traditionell. | Light. And a pay agreement. In writing. Signed in blood. We're traditional. |
| `W1_BERG_GRI_0380` | Grimmzahn | Gar nicht. Oder du gibst uns Licht und unterschreibst. Oder du machst mir ein besseres Angebot. Ich bin Gewerkschafter, keine Mauer. | You don't. Or you give us light and sign. Or you make me a better offer. I'm a trade unionist, not a wall. |
| `W1_BERG_MAX_0830` | Max | Was für ein Angebot? | What kind of offer? |
| `W1_BERG_GRI_0400` | Grimmzahn | Hausmeister? Mit Schlüsselbund? Eigenem Keller? … Wer bürgt? | Caretaker? With a bunch of keys? My own cellar? … Who vouches for you? |
| `W1_BERG_GRI_0420` | Grimmzahn | Angenommen! Streik ausgesetzt! Für mich. Die anderen streiken weiter, aber leiser. | Deal! Strike suspended! For me. The others keep striking, just more quietly. |
| `W1_BERG_GRI_0605` | Grimmzahn | Ein Zauberstab! Zauberer! Noch so einer! Weg damit, ich hab schlechte Erfahrungen! | A magic wand! A wizard! Another one! Put it away, I've had bad experiences! |
| `W1_BERG_GRI_0610` | Grimmzahn | Zur Feier des Tages: das Arbeitslied! Schilder hoch! | To celebrate the day: the work song! Signs up! |
| `W1_BERG_GRI_0650` | Grimmzahn | Der Herr vom Turm. Hat als Schüler mal das Bergwerk besucht, und seine Mutti hat ihn so gerufen. Vor allen. | The lord of the tower. Visited the mine on a school trip once, and his mummy called him that. In front of everyone. |
| `W1_BERG_MAX_0670` | Max | Das ist kein Passwort mehr. Das ist eine ganze Kindheit. | That's not a password any more. That's a whole childhood. |
| `W1_TURM_MAX_0050` | Max | Eine gerade Linie aus roten Fliesen, und ein Besen fegt sie rauf und runter, immer gleich. Der hat den sichersten Job im Turm. | A straight line of red tiles, and one broom sweeps it up and down, always the same. That's the safest job in the tower. |
| `W1_TURM_MAX_0090` | Max | Ein Besen mit wütendem Gesicht. Er fegt alles, was sich bewegt, also beweg ich mich lieber nicht. | A broom with an angry face. It sweeps anything that moves, so I'd rather not move. |
| `W1_TURM_PIX_0100_2` | Pixel | Ich fühle mich gleichzeitig wie Beute und wie Werkzeug, und keins von beidem steht mir. | I feel like prey and a tool at the same time, and neither suits me. |
| `W1_TURM_MAX_0110` | Max | Eine Wendeltreppe nach oben. Die Besen lassen keinen durch, nicht mal Zeldina mit ihrem Karton. | A spiral staircase going up. The brooms won't let anyone through, not even Zeldina with her box. |
| `W1_TURM_PIX_0150_2` | Pixel | und für diese Aufgabe opfere ich genau eines von beiden. Rate, welches. Kleiner Hinweis: Es ist nicht die Würde. | and for this task I shall sacrifice exactly one of the two. Guess which. Small hint: it is not the dignity. |
| `W1_TURM_PIX_0180_2` | Pixel | Das ist ein Titel. Kein schöner, aber immerhin einer. | That is a title. Not a nice one, but a title nonetheless. |
| `W1_TURM_PIX_0220_2` | Pixel | dann sagst du ihm: Weltrettung. Und dass er mir dafür einen Lachs schuldet. | tell him: saving the world. And that he owes me a salmon for it. |
| `W1_TURM_MAX_0300` | Max | Abstellkammer 1. Auf dem Schild steht: „Eigentum Smaugi, Kammer 1 von 6.“ Sechs Kammern, nur für Kram. Respekt. | Storeroom 1. The sign says: "Property of Smaugi, room 1 of 6." Six rooms, just for stuff. Respect. |
| `W1_TURM_MAX_0310` | Max | Die Besen fegen Smaugis Kram zu Stapeln und ignorieren mich komplett. Ich bin also kein Kram. Glaub ich. | The brooms are sweeping Smaugi's stuff into piles and totally ignoring me. So I'm not stuff. I think. |
| `W1_TURM_PIX_0325_2` | Pixel | Den mit dem Schal. Er hat Stil, und ich kratze nur an Dingen mit Stil. | The one with the scarf. It has style, and I only scratch things with style. |
| `W1_TURM_MAX_0335` | Max | Eine Fahne hat ein Drachenwappen, das ziemlich schief gestickt ist. Das hat Smaugi selbst gemacht, man sieht die Mühe. | One flag has a dragon crest on it, embroidered pretty crookedly. Smaugi did that himself, you can see the effort. |
| `W1_TURM_MAX_0337` | Max | Ich fass nichts an. Drachen zählen ihren Kram jeden Abend, und zwar zweimal. | I'm not touching anything. Dragons count their stuff every evening. Twice. |
| `W1_SMAU_SMA_0010` | Smaugi | Nicht anfassen! Das … das ist alles noch gut. | Don't touch! That … that's all still good. |
| `W1_SMAU_MAX_0020` | Max | Ein Drache mit Kopftuch, der vor einem Haufen Gerümpel sitzt. Das hab ich mir anders vorgestellt. | A dragon in a headscarf, sitting in front of a pile of junk. I pictured this differently. |
| `W1_SMAU_GRI_0070` | Grimmzahn | Keiner hat mich gefragt! Ich beschwere mich trotzdem. Formal. Schriftlich. Mit Ketchup. | Nobody asked me! I'm complaining anyway. Formally. In writing. In ketchup. |
| `W1_SMAU_MAX_0085` | Max | Das Ei hat ein leises Schuppenmuster, und wenn ich die Hand drüberhalte, ist es warm. Es ist wichtig, ich weiß nur noch nicht, wofür. | The egg has a faint scale pattern, and when I hold my hand over it, it's warm. It's important, I just don't know what for yet. |
| `W1_SMAU_PIX_0090` | Pixel | Ein Drache bewacht ein Ei, als wäre es aus Bio-Freilandhaltung. Wozu? Es ist ein Ei, und es gehört in einen Topf. | A dragon guarding an egg as if it were organic free-range. What for? It is an egg, and it belongs in a pan. |
| `W1_SMAU_PIX_0090_2` | Pixel | Drei Minuten. Weich. Zum Frühstück. Ich habe eine Liste, und sie lügt nicht. | Three minutes. Soft. For breakfast. I have a list, and it does not lie. |
| `W1_SMAU_PIX_0095` | Pixel | Ich habe darüber nachgedacht. Drei Minuten sind zu lang, zweieinhalb sind richtig. | I have thought about it. Three minutes is too long, two and a half is right. |
| `W1_SMAU_MAX_0125` | Max | An einem Schwert hängt noch ein Preisschild: „Wie neu.“ Es ist nicht wie neu, es ist wie alt. | One sword still has a price tag on it: "As new." It's not as new, it's as old. |
| `W1_SMAU_MAX_0135` | Max | Ich hab an einer gerochen: Rauch und Ruß. Grimmzahn hat auch gerochen. Er hat Tränen in den Augen. | I sniffed one: smoke and soot. Grimtooth had a sniff too. He's got tears in his eyes. |
| `W1_SMAU_MAX_0145` | Max | Sie hat sieben Löcher. Ich weiß nicht, welche Melodie man darauf spielt, aber irgendwie kenn ich sie trotzdem. | It has seven holes. I don't know what tune you play on it, but somehow I know it anyway. |
| `W1_SMAU_MAX_0150` | Max | Töööt. Es regnet nicht, aber Smaugi hat kurz hochgeguckt. Das reicht mir als Erfolg. | Toooot. It's not raining, but Smaugi looked up for a second. I'll count that as a success. |
| `W1_SMAU_PIX_0165_2` | Pixel | Ich bin etwas Besseres, nämlich eine Katze. Das wusste ich schon, aber es ist schön, es bestätigt zu bekommen. | I am something better, namely a cat. I knew that already, but it is nice to have it confirmed. |
| `W1_SMAU_MAX_0170` | Max | Steckt fest. Ich bin also kein König, aber das weiß ich schon seit der Grundschule. | Stuck. So I'm not a king, but I've known that since primary school. |
| `W1_SMAU_MAX_0210` | Max | Ein Drache mit Kopftuch und Staubwedel. Er sieht aus, als bräuchte er Urlaub und einen Container. | A dragon with a headscarf and a feather duster. He looks like he needs a holiday and a skip. |
| `W1_SMAU_MAX_0235` | Max | Ein Stapel ist so gerade, dass er schon fast schief aussieht. Die Besen haben echt übertrieben. | One pile is so straight it almost looks crooked. The brooms really overdid it. |
| `W1_SMAU_SMA_0320` | Smaugi | Mir. Alles. Jeder Löffel. Ich könnte es brauchen. Irgendwann. Man weiß nie, wann man dreihundert Teekannen braucht. | Me. All of it. Every spoon. I might need it. Someday. You never know when you'll need three hundred teapots. |
| `W1_SMAU_MAX_0350` | Max | Was ist mit der Tür da oben? | What about the door up there? |
| `W1_SMAU_SMA_0380` | Smaugi | Ich sammle nicht. Ich bewahre. Für den Fall. Welchen Fall? Den Fall! Irgendeinen Fall! | I don't collect. I keep. Just in case. In case of what? In case! Any case! |
| `W1_SMAU_SMA_0400` | Smaugi | Geh nur. Aber nimm nichts mit. Doch, nimm. Nein. Ach. | Off you go. But don't take anything. No, do take something. No. Oh. |
| `W1_SMAU_SMA_0510` | Smaugi | Macht dich das glücklich? | Does that make you happy? |
| `W1_SMAU_HUM_0530` | Humbert | Schwerter! Ohne Namen! Ihr armen Dinger. Du heißt Ingrid. Du Ingrid die Zweite. Und du … Gerhard der Dritte. | Swords! Without names! You poor things. You're Ingrid. You're Ingrid the Second. And you … Gerald the Third. |
| `W1_SMAU_SMA_0560` | Smaugi | Macht dich das glücklich? | Does that make you happy? |
| `W1_SMAU_SMA_0590` | Smaugi | Macht dich das glücklich? | Does that make you happy? |
| `W1_SMAU_SMA_0620` | Smaugi | Nimm das Ei. Es war nie meins. Es hat nur hier gelegen, und ich hab es gewärmt. Das ist das Einzige, was ich kann. | Take the egg. It was never mine. It was just lying here, and I kept it warm. That's the only thing I'm good at. |
| `W1_SMAU_MAX_0645` | Max | Ich hab das Ei. Ich könnte jetzt gehen. | I've got the egg. I could leave now. |
| `W1_SMAU_MAX_0690` | Max | Das Gold bleibt da. Ich will nicht der sein, der einen Drachen beklaut, in keiner einzigen Staffel. | The gold stays put. I'm not going to be the guy who robs a dragon, not in a single season. |
| `W1_SMAU_TUE_0720` | Geheimtür | Unvollständig. Kicher. Such weiter. | Incomplete. Giggle. Keep looking. |
| `W1_SMAU_PIX_0721` | Pixel | Uns fehlt der Anfang. Den Kosenamen, mit dem alles anfängt, kennt nur Zeldina. | We are missing the beginning. Only Zeldina knows the pet name it all starts with. |
| `W1_SMAU_PIX_0722` | Pixel | Uns fehlt ein Stück aus der Mitte. Moderworts altes Zeugnis müsste es verraten. | We are missing a piece from the middle. Mouldword's old school report should give it away. |
| `W1_SMAU_PIX_0723` | Pixel | Uns fehlt ein Kosename. Die Goblins singen ihn, wenn man sie lässt. | We are missing a pet name. The goblins sing it, if you let them. |
| `W1_SMAU_PIX_0724` | Pixel | Uns fehlt das Ende. Ich tippe auf die Kreidekritzelei an der Wand im Luftschloss. | We are missing the end. My guess is the chalk scribble on the wall at the castle in the air. |
| `W1_SMAU_TUE_0730` | Geheimtür | Kicher! Nein! Kicherkicher! | Giggle! No! Giggle-giggle! |
| `W1_SMAU_MAX_0760` | Max | Mo-Knuddel-Puddi-Bärchen. | Mo-Cuddles-Pudding-Teddy. |
| `W1_SMAU_PIX_0810` | Pixel | Die Besen fegen Smaugis Haufen zu Stapeln. Ordnung durch Terror. | The brooms are sweeping Smaugi's heap into piles. Order through terror. |
| `W1_THRO_MOD_0030` | Moderwort | Dann … warum bist du hier? | Then … why are you here? |
| `W1_THRO_MAX_0110` | Max | Ein riesiger schwarzer Thron mit einem winzigen Kissen. Gestickt: „Für meinen Mo“. | A huge black throne with a tiny cushion. Embroidered: "For my Mo". |
| `W1_THRO_MAX_0125` | Max | Auf einem Taschentuch sind Initialen: „L. M.“ Lord Moderwort hat Monogramme, extra für seine Tränen. | One tissue has initials on it: "L. M." Lord Mouldword has monograms, specially for his tears. |
| `W1_THRO_MAX_0135` | Max | An einem Strauß hängt eine Karte: „Gute Besserung. Deine Maklerin.“ Die macht also auch Hausbesuche. | One bouquet has a card: "Get well soon. Your estate agent." So she does house calls too. |
| `W1_THRO_PIX_0145_2` | Pixel | Er hat also wenigstens gezeichnet. Das ist nicht viel, aber für einen Dunklen Lord ist es Fleiß. | So at least he drew something. It is not much, but for a Dark Lord it counts as diligence. |
| `W1_THRO_MAX_0155` | Max | Auf der letzten Seite steht ganz klein „Morgen.“ Und auf der davor auch. Das Gefühl kenne ich. | On the last page it says, really small: "Tomorrow." And on the page before as well. I know that feeling. |
| `W1_THRO_MAX_0170` | Max | Lord Moderwort. Keine Nase, aber zwei rote Löcher, die aussehen, als hätten sie gerade geweint. | Lord Mouldword. No nose, just two red holes that look like they've just been crying. |
| `W1_THRO_MOD_0190` | Moderwort | Eine Katze! Katzenhaare! Hatschi! Weg mit … hatschi … dem Vieh! | A cat! Cat hair! Atchoo! Get that … atchoo … beast away! |
| `W1_THRO_MOD_0210` | Moderwort | Ein Kochlöffel? Ich habe einen echten Stab! Zittere! Hat… hatschi. | A wooden spoon? I have a real staff! Tremble! Atch… atchoo. |
| `W1_THRO_MOD_0220` | Moderwort | Fisch? Ich bin allergisch. Gegen alles. Hatschi. | Fish? I'm allergic. To everything. Atchoo. |
| `W1_THRO_MOD_0270` | Moderwort | Mein Stab! Gib ihn … hatschi … zurück! Ich bin wehrlos! Ich bin ein Dunkler Lord und ich bin WEHRLOS! | My staff! Give it … atchoo … back! I'm defenceless! I'm a Dark Lord and I'm DEFENCELESS! |
| `W1_THRO_MOD_0340` | Moderwort | Ich höre nicht auf! Ich bin der Schrecken von Schwurbelstein! Ich bin … hatschi … | I won't stop! I am the terror of Waffleton! I am … atchoo … |
| `W1_THRO_MAX_0350` | Max | Mo-Knuddel-Puddi-Bärchen. | Mo-Cuddles-Pudding-Teddy. |
| `W1_THRO_MAX_0370` | Max | Deine Mutti. Die Goblins. Eine Wand. Und eine Tür, die „Mama“ sagt. | Your mummy. The goblins. A wall. And a door that says "Mummy". |
| `W1_THRO_MOD_0380` | Moderwort | Ich wollte nur, dass mich einer ernst nimmt. Einmal. Ohne zu niesen. | I just wanted someone to take me seriously. Once. Without sneezing. |
| `W1_THRO_ZEL_0510` | Zeldina | Sieben Stockwerke, Turmlage, Eigentümer verhandlungsbereit. Ich nehme ihn. Ohne Maklerin. | Seven floors, tower location, owner open to offers. I'll take it. No estate agent. |
| `W1_THRO_TOA_0540` | Toadi | Danke, Max! Aber die Prinzessin ist in … da ist sie. Sie ist hier. Hoheit, du bist in diesem Schloss! | Thank you, Max! But the princess is in … there she is. She's here. Your Highness, you're in this castle! |
| `W1_THRO_PIX_0570` | Pixel | Du hast es geschafft. Mit Hilfe, und zwar mit meiner Hilfe. | You did it. With help, namely my help. |
| `W1_THRO_MAX_0580` | Max | Ich hab das Ei, und auf dem Zettel steht: „Alles hängt davon ab.“ Also nichts wie zurück. | I've got the egg, and the note says: "Everything depends on it." So let's get back. |
| `W1_THRO_PIX_0590_2` | Pixel | Ich habe es gesagt, ich sage es wieder, und ich werde es immer sagen, auch wenn keiner zuhört. Gerade dann. | I have said it, I am saying it again, and I shall always say it, even when nobody is listening. Especially then. |
| `W1_THRO_ZEL_0620` | Zeldina | Wenn ihr oben Hilfe braucht: Ich hab jetzt einen Zauberstab und keinen Umzug mehr. Ruft an. | If you need help up there: I've got a magic wand now and no more moving. Give me a call. |
| `W1_THRO_PIX_0710` | Pixel | Er sitzt auf einem Thron für drei und benutzt ein Kissen für einen. | He sits on a throne for three and uses a cushion for one. |
| `W1_WECH_PIX_0020` | Pixel | Vier Pfoten, ein Gehirn und kein Inventar. Ich bin bereit. Schon immer. | Four paws, one brain and no inventory. I am ready. Always have been. |
| `W1_WECH_MAX_0060` | Max | Ich hab mich ohne mich irgendwie komisch gefühlt. | I felt kind of weird without me. |
| `W1_WECH_MAX_0100` | Max | Miau? Miau. Ich glaube, es hat Nein gesagt. Oder es hat Hunger. | Meow? Meow. I think it said no. Or it's hungry. |
| `W1_INV_PIX_0015_2` | Pixel | Ich halte Abstand. Für diese Art von Beziehung bin ich noch nicht bereit. | I am keeping my distance. I am not ready for that kind of relationship yet. |
| `W1_INV_MAX_0020` | Max | Ein Kochlöffel aus Holz. Der Stabmacher sagt, der Stab wählt den Zauberer. Dieser hier hat Eintopf gewählt. | A wooden cooking spoon. The wandmaker says the wand chooses the wizard. This one chose stew. |
| `W1_INV_MAX_0025` | Max | Ich hab damit in der Luft rumgefuchtelt, aber da kam kein einziger Funke. Ich glaube, er braucht was, das ihn zusammenhält. | I waved it around in the air, but not a single spark came out. I think it needs something to hold it together. |
| `W1_INV_MAX_0030` | Max | Ein Ziegenfell-Vorleger. Er riecht nach Taverne, Bier und Ziege, genau in dieser Reihenfolge. | A goatskin rug. It smells of tavern, beer and goat, in exactly that order. |
| `W1_INV_PIX_0035` | Pixel | Ein Fell ohne Ziege. Das ist die beste Form von Ziege, die es gibt. | A fur without a goat. That is the best form of goat there is. |
| `W1_INV_PIX_0035_2` | Pixel | Ich lege mich gleich darauf, sobald du nicht hinsiehst. Aus Rache, sozusagen. | I shall lie on it as soon as you are not looking. Out of revenge, so to speak. |
| `W1_INV_MAX_0045` | Max | Kleingedruckt steht da: „Lieferung nur bis zum Waldrand, danach auf eigene Gefahr.“ Ehrlich, aber ganz schön unheimlich. | The small print says: "Delivery only to the edge of the forest, beyond that at your own risk." Honest, but pretty creepy. |
| `W1_INV_MAX_0055` | Max | „Belohnung: ein warmes Wort.“ Unterschrieben hat keiner. | "Reward: a kind word." Nobody signed it. |
| `W1_INV_MAX_0070` | Max | Ein Eimer voll Wasser, der bei jedem Schritt schwappt. Ich lauf rum wie ein Kellner auf Glatteis. | A bucket full of water that sloshes with every step. I'm walking around like a waiter on black ice. |
| `W1_INV_PIX_0075` | Pixel | Wasser in einem Eimer. Das ist eine Waffe. | Water in a bucket. That is a weapon. |
| `W1_INV_MAX_0085` | Max | Ich hab „Hallo“ reingesagt, und er hat „Hallo“ zurückgesagt. Das ist immerhin ein Anfang. | I said "hello" into it, and it said "hello" back. That's a start, at least. |
| `W1_INV_PIX_0095` | Pixel | Milch. Ich bin nicht stolz darauf, aber für diesen Krug würde ich Dinge tun. | Milk. I am not proud of it, but for this jug I would do things. |
| `W1_INV_MAX_0100` | Max | Ein Ei vom Huhn, noch warm. Das Huhn hat mich sehr lange angeguckt. Ich schulde ihm was. | A chicken egg, still warm. The chicken stared at me for a really long time. I owe it one. |
| `W1_INV_PIX_0105` | Pixel | Ein Ei. Drei Minuten. Ich sage es nur, | An egg. Three minutes. I am just saying, |
| `W1_INV_MAX_0110` | Max | Ein Leuchtpilz. Ich halt ihn wie eine Taschenlampe, und das Beste ist: Er muss nie geladen werden. | A glow mushroom. I hold it like a torch, and the best part is: it never needs charging. |
| `W1_INV_MAX_0120` | Max | Alwins Hinweiszettel. Seine Handschrift wandert schräg nach oben, als würde der Zettel gleich abheben. | Alwin's hint note. His handwriting slopes upwards, like the note's about to take off. |
| `W1_INV_MAX_0130` | Max | Ein winziges Fläschchen. Es passt kaum ein Tropfen rein. Probiergröße. | A tiny vial. It barely holds a drop. Sample size. |
| `W1_INV_PIX_0145_2` | Pixel | aber mich fragt ja keiner. Ich sage es nur als Anregung für den Hersteller. | but nobody asks me. I merely offer it as a suggestion to the manufacturer. |
| `W1_INV_MAX_0165` | Max | Paragraf eins: „Pausen.“ Paragraf zwei: „Mehr Pausen.“ Paragraf drei fehlt. Da wollten sie wohl eine Pause machen. | Section one: "Breaks." Section two: "More breaks." Section three is missing. I guess they took a break. |
| `W1_INV_PIX_0175` | Pixel | Ich habe es noch einmal angesehen. Es ist ein Ei, und zwar ein großes. | I have looked at it again. It is an egg, a big one. |
| `W1_INV_PIX_0175_2` | Pixel | Ich bleibe bei meiner Meinung zur Zubereitung: zweieinhalb Minuten, und keine Sekunde länger. | I stand by my opinion on how to cook it: two and a half minutes, and not a second longer. |
| `W1_ABS_ZEL_0020` | Zeldina | Wenn du mich retten willst: Trag einen Karton. Sonst: später. | If you want to rescue me: carry a box. Otherwise: later. |
| `W1_ABS_WAL_0030` | Waldemar | Paragraf neunzehn: Ein Gespräch endet, wenn alles gesagt ist. Es ist alles gesagt. Bitte weitergehen. | Clause nineteen: A conversation ends when everything has been said. Everything has been said. Please move along. |
| `W1_ABS_HUM_0050` | Humbert | Mehr weiß ich nicht, Junge. Und was ich weiß, hat schon einen Namen. Wie meine Schwerter. | That's all I know, lad. And what I know already has a name. Like my swords. |
| `W1_ABS_ALW_0070` | Alwin | Ich habe dir alles gesagt, was ein Zauberer sagen darf. Den Rest musst du selbst herausfinden. Das ist pädagogisch. | I've told you everything a wizard is allowed to say. You have to work out the rest yourself. It's educational. |
| `W1_ABS_ALW_0080` | Alwin | Du kannst nicht vorbei! An mir. Ich meine: an weiteren Antworten. | You shall not pass. Me, I mean. With more answers. |
| `W1_ABS_TOA_0100` | Toadi | Ich hab dir alles erzählt! Zweimal! Einmal davon mit Hut! | I've told you everything! Twice! Once with a hat! |
| `W1_ABS_SMA_0130` | Smaugi | Ich habe dir alles erzählt. Jetzt muss ich abstauben. Gold staubt so schnell ein. | I've told you everything. Now I have to dust. Gold gets dusty so fast. |
| `W1_ABS_SCH_0150` | Schmied | Ich hab dir alles erzählt. Jetzt schmiede ich. Die Ziege meckert. So ist die Arbeitsteilung. | I've told you everything. Now I forge. The goat bleats. That's the division of labour. |
| `W1_ABS_SCH_0160` | Schmied | Mehr hab ich nicht. Nur noch Blech. | That's all I've got. Just more tin. |
| `W1_ABS_ROT_0170` | Rotkäppchen | Alles gesagt, alles geliefert. Wenn du noch was willst: Bestellzettel. Zehn Minuten oder gratis. | All said, all delivered. If you want anything else: order form. Ten minutes or it's free. |
| `W1_ABS_ROT_0180` | Rotkäppchen | Ich muss weiter. Oma wartet. Der Wolf auch. Beide nicht gern. | I have to get going. Grandma's waiting. So is the wolf. Neither of them likes it. |
| `W1_ABS_GRI_0200` | Grimmzahn | Kein Kommentar. Das ist nicht unhöflich. Das ist Gewerkschaft. | No comment. That's not rude. That's the union. |
| `W1_HINT_PIX_0121` | Pixel | Ich könnte mit Minka reden, unter Katzen sozusagen. Wechsel zu mir, falls du dich traust. | I could talk to Minka, cat to cat, so to speak. Switch to me, if you dare. |
| `W1_HINT_PIX_0131` | Pixel | Wechsel zu mir und sprich mit Minka. Ich locke sie raus. Mein Charme ist eine Naturgewalt. | Switch to me and talk to Minka. I shall lure her out. My charm is a force of nature. |
| `W1_HINT_PIX_0210_2` | Pixel | Klingt für mich, als bräuchte der Stab einen guten Grund, an dir hängen zu bleiben. Einen klebrigen Grund. | Sounds to me as though the wand needs a good reason to stick to you. A sticky reason. |
| `W1_HINT_PIX_0230` | Pixel | Schmier Käse auf den Löffel. Ich bin ein Kater, kein Lösungsbuch. | Smear cheese on the spoon. I am a tomcat, not a walkthrough. |
| `W1_HINT_PIX_0310` | Pixel | Der Troll will drei Ziegen, und wir haben null. Das ist, wenn ich das anmerken darf, ein schlechter Start. | The troll wants three goats, and we have none. That is, if I may say so, a poor start. |
| `W1_HINT_PIX_0315` | Pixel | Der Troll will drei Ziegen, und wir haben nicht mehr null. Ich bin fast stolz. | The troll wants three goats, and we no longer have zero. I'm almost proud. |
| `W1_HINT_PIX_0411` | Pixel | Der Troll ist ein Paragrafenreiter. Lies das Brückenschild. Ganz. | The troll is a stickler for rules. Read the bridge sign. All of it. |
| `W1_HINT_PIX_0414` | Pixel | Der Troll ist ein Paragrafenreiter. Paragraf 1 hast du gelesen, er kennt ihn auswendig. Halt dich dran. | The troll is a stickler for rules. You've read paragraph 1, he knows it by heart. Stick to it. |
| `W1_HINT_PIX_0412` | Pixel | Die Ziegen müssen ihren Text sagen. Sie sprechen nur Ziegisch. Ich übrigens fließend. | The goats have to say their lines. They only speak Goatish. I am fluent, by the way. |
| `W1_HINT_PIX_0415` | Pixel | Die Ziegen müssen ihren Text sagen. Welchen, steht auf dem Schild, und Ziegen lesen nicht. | The goats have to say their lines. Which ones is on the sign, and goats don't read. |
| `W1_HINT_PIX_0415_2` | Pixel | Lies ihn vor. Ich spreche übrigens fließend Ziegisch. | Read it out. I speak fluent Goatish, by the way. |
| `W1_HINT_PIX_0530` | Pixel | Münze rein, „etwas, das hoch hinaus will“ wünschen. Nicht Pizza. Ich sage das unter Schmerzen. | Coin in, wish for "something that aims high". Not pizza. I say that in pain. |
| `W1_HINT_PIX_0621` | Pixel | Das Ei hat Berta in der Taverne, und die gibt es nicht her. Frag mich, was sie sagt. Pilz im Zauberwald, Milch bei Tieren mit Glöckchen. | Berta in the tavern has the egg and will not give it up. Ask me what she says. Mushroom: enchanted forest. Milk: animals with bells. |
| `W1_HINT_PIX_0622` | Pixel | Nicht am Rand. Nicht die Großen, die sind Zwillinge. Und das Fischöl steht rechts neben dem Trank. Rechts von dir aus. | Not at the ends. Not the big ones, they are twins. And the fish oil stands to the right of the potion. Right as you see it. |
| `W1_HINT_PIX_0710` | Pixel | Die Rosen öffnen sich nur bei Gesang. Du singst nicht, und ich singe nicht öffentlich. | The roses only open for singing. You do not sing, and I do not sing in public. |
| `W1_HINT_PIX_0720` | Pixel | Unter der Brücke läuft Musik. Der Troll hört sie nicht nur. Frag ihn. Und hab die Socke dabei. | There is music under the bridge. The troll does not just listen to it. Ask him. And have the sock on you. |
| `W1_HINT_PIX_0810` | Pixel | Eine Bohne wächst nicht in der Tasche. Sie braucht Erde. Da ist ein Fleck Erde neben dem Brunnen. Zufall? Nein. | A bean will not grow in your pocket. It needs soil. There is a patch of soil next to the well. Coincidence? No. |
| `W1_HINT_PIX_0830` | Pixel | Bohne in den Erdfleck, Eimer am Brunnen füllen, Wasser auf die Bohne. Dann klettern. Du. Ich werde getragen. | Bean in the soil patch, fill the bucket at the well, water on the bean. Then climb. You. I am being carried. |
| `W1_HINT_PIX_0920` | Pixel | Du hast einen Steckbrief in der Tasche. Eine Maklerin liest so etwas als Exposé. | You have got a wanted poster in your pocket. An estate agent reads that sort of thing as a brochure. |
| `W1_HINT_PIX_1020` | Pixel | Weg eins: Der Leuchttrank aus Hoggelwarz ist eine Fackel, und Ketchup sieht aus wie Blut. Weg zwei: Zeldina braucht einen Hausmeister. | Option one: the glow potion from Hogglewarz is a torch, and ketchup looks like blood. Option two: Zeldina needs a caretaker. |
| `W1_HINT_PIX_1131` | Pixel | Mo-Knuddel-Puddi-Bärchen. Sag es der Tür. Sag es nie mir. | Mo-Cuddles-Pudding-Teddy. Say it to the door. Never say it to me. |
| `W1_HINT_PIX_1122` | Pixel | Wechsel zu mir und such die Stellen, wo sich die Fliesenwege kreuzen. Eine pro Route. Dort schüttle ich mich. Unter Protest. | Switch to me and find the spots where the tile paths cross. One per route. That is where I shake myself. Under protest. |
| `W1_HINT_PIX_1132` | Pixel | Wechsel zu mir und klick die drei Kreuzungen an. Die Besen rennen in die Kammer, du machst die Tür zu. Und du kaufst mir eine Bürste. | Switch to me and click the three crossings. The brooms run into the storeroom, you shut the door. And you buy me a brush. |
| `W1_HINT_PIX_0030` | Pixel | Die Brücke ist frei. Dahinter fängt der Zauberwald an. Ich gehe da nicht gern rein, aber du hast ja mich. | The bridge is clear. The enchanted forest starts beyond it. I don't like going in there, but you've got me. |
| `W1_HINT_PIX_9995` | Pixel | Ich überlege noch. Hier hat sogar das Nachdenken eine Satzung. Paragraf eins: nicht drängeln. | I am still thinking. Here even thinking has statutes. Clause one: no pushing. |

**Durchgang B abgeschlossen.**

## Durchgang C · Welt 2 · Antikodonien

`4_sprache/3_W2_de_en.csv` · 1.517 Blasen, davon 58 Erzähltext.

### 1. Zusammenfassung

Der Kaugummi wird in mehreren englischen Aufnahmen wie ein zählbares Substantiv behandelt. Für die Bauchtasche stehen in Prolog und Antike zwei verschiedene englische Gegenstände. Die stärksten Rhythmusprobleme liegen in kommentierten Vergleichen und übergenauen Nachsätzen. Die festen Formeln der Sphinx und die knappen Register der Beamten gehören zum Rätsel. Geschätzter Anteil mit hörbar schablonenhaftem Ton auf Deutsch 3–5 %, auf Englisch 4–6 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `W2_NIL_MAX_0270` | EN | DE „Ich hab einen Kaugummi und ein Handy. Das stirbt bei drei Prozent. Es hat drei Prozent.“<br>EN “I've got a chewing gum and a phone. It dies at three percent. It's got three percent.” | 4 | mittel | „Chewing gum“ ist hier ein Stoffname. Den zählbaren deutschen Kaugummi braucht man im Englischen als „piece of gum“. Den dreifachen Handy-Takt braucht die Pointe. | I’ve got a piece of chewing gum and a phone. It dies at three percent. It’s on three percent. |
| `W2_DUEL_MAX_0210` | EN | DE „Ein Wunder? Ich hab einen Kaugummi. Erdbeere.“<br>EN “A miracle? I've got a chewing gum. Strawberry.” | 4 | mittel | Der falsche unbestimmte Artikel fällt gerade vor diesem kurzen Nachsatz auf. Die Geschmacksrichtung ist Max’ ganzer Wundernachweis. | A miracle? I’ve got a piece of chewing gum. Strawberry. |
| `W2_SPHX_SPH_0290` | EN | DE „Ein Kaugummi schreibt nicht. Er hätte auch nichts zu sagen.“<br>EN “A chewing gum doesn't write. It wouldn't have anything to say anyway.” | 4 | mittel | Auch im Rätsel ist „a chewing gum“ keine natürliche zählbare Einheit. Die Personifizierung im zweiten Satz trägt die Pointe. | A piece of gum can’t write. What would it have to say for itself anyway? |
| `W2_SPHX_SPH_0300` | EN | DE „Ein Kaugummi klickt nicht. Er schmatzt.“<br>EN “A chewing gum doesn't click. It smacks.” | 4, 5 | mittel | „It smacks“ kann im Englischen nach einem Schlag klingen. Das deutsche Gegenstück zum Klicken ist ein Mundgeräusch. | A piece of gum doesn’t click. It goes squelch when you chew it. |
| `W2_SPHX_SPH_0310` | EN | DE „Ein Kaugummi ist rosa. Du hast rosa gesagt. Also, du hast nicht rosa gesagt, aber ich weiß es trotzdem.“<br>EN “A chewing gum is pink. You said pink. Well, you didn't say pink, but I know it anyway.” | 4 | mittel | Noch ein zählbares „a chewing gum“. Die ertappte Selbstkorrektur der Sphinx muss ganz stehen bleiben. | A piece of gum is pink. You said pink. Well, you didn’t say pink, but I know it anyway. |
| `W2_AGOR_MAX_0580` | EN | DE „Cicero einen Kaugummi geben? Dann redet er mit vollem Mund. Das wär tatsächlich leiser, aber nein.“<br>EN “Give Cicero a chewing gum? Then he'd talk with his mouth full. That would actually be quieter, but no.” | 4 | mittel | Für das Überreichen eines einzelnen Stücks fehlt wieder die Einheit. Der Mundvoll-Gag funktioniert auch mit „some gum“. | Give Cicero some chewing gum? Then he’d talk with his mouth full. Come to think of it, that would be quieter. Still, no. |
| `W2_DISK_HER_0240` | EN | DE „Wenn ich es war, hat Leonidas zweimal die Wahrheit gesagt. Das schafft der nicht mal mit Anlauf.“<br>EN “If it was me, Leonidas told the truth twice. He can't manage that even with a run-up.” | 4, 5 | mittel | „with a run-up“ ergibt beim Lügen erst ein Bild, wenn Hermes Leonidas’ Anstrengung an die Sportart bindet. Die feste deutsche Wendung wird für sich allein kaum verstanden. | If it was me, Leonidas told the truth twice. He’d have to train for years to pull that off. |
| `W2_NIL_FAE_0280` | EN | DE „Der Fluss nimmt keine Kaugummis. Der Fluss nimmt Münzen, seit viertausend Jahren, und zwar ohne Preiserhöhung.“<br>EN “The river doesn't take chewing gum. The river takes coins, for four thousand years now, and without a price rise.” | 4 | mittel | „takes coins, for four thousand years now“ übernimmt das deutsche Präsens mit „seit“. Der Fährmann verkauft die lange Tradition als günstigen Tarif. | The river doesn’t take chewing gum. It’s been taking coins for four thousand years. Never once put its prices up. |
| `W2_AUDI_MAX_0280` | DE + EN | DE „Kannst du mich wenigstens irgendwie unterstützen?“<br>EN “Can you at least support me somehow?” | 2, 3, 4 | mittel | Das abstrakte „unterstützen“ mit doppelter Absicherung bleibt im Englischen fast wortgleich hängen. Hier bittet ein Jugendlicher den Pharao um einen Gefallen. | DE „Kannst du mir dann wenigstens unter die Arme greifen? Irgendwas muss doch drin sein.“ EN “Could you at least give me a hand, then? There must be something you can do.” |
| `W2_SPHX_MAX_0075` | EN | DE „Ich hab eine Bauchtasche, aber weder Hut noch Peitsche. Wenn die Kugel rollt, renn ich trotzdem, bloß deutlich uncooler.“<br>EN “I've got a bum bag, but no hat and no whip. If the ball rolls, I'll run anyway, just a lot less cool.” | 6, 7 | mittel | Derselbe deutsche Ausdruck bezeichnet im Prolog Max’ Hoodie-Tasche. Beim Indiana-Jones-Vergleich taucht plötzlich eine separate Gürteltasche auf. Redaktionelle Setzung für beide Welt-2-Stellen ist die im Prolog eingeführte Tasche. | I’ve got a pocket in my hoodie, but no hat and no whip. If that boulder starts rolling, I’ll still run. I’ll just look a lot less cool doing it. |
| `W2_DISK_MAX_0330` | EN | DE „Eine Wurfscheibe, bunt und aus Plastik. Die ist seit dem Schulausflug in meiner Bauchtasche. Sie fliegt besser als ich.“<br>EN “A flying disc, colourful and plastic. It's been in my bum bag since the school trip. It flies better than I do.” | 6, 7 | mittel | Auch die Wurfscheibe steckt jetzt in einer „bum bag“. Die Tasche aus dem Prolog beibehalten, ebenso den Schulausflug und Max’ Vergleich mit seinen eigenen Flugkünsten. | A flying disc, bright plastic. It’s been in my hoodie pocket since the school trip. Flies better than I do. |
| `W2_TAG1_PIX_0070_2` | EN | DE „Bei Max braucht die Schildkröte nicht einmal einen Vorsprung.“<br>EN “With Max, the tortoise doesn't even need a head start.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | With Max, the tortoise does not even need a head start. |
| `W2_HINT_PIX_0415` | EN | DE „Nebet hat einen ganzen Krug Olivenöl. Wofür du den brauchst, weiß ich noch nicht, aber Öl hat noch keinem Thunfisch geschadet.“<br>EN “Nebet has a whole jug of olive oil. I don't know yet what you need it for, but oil never hurt a tuna.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | Nebet has a whole jug of olive oil. I do not know yet what you need it for, but oil never hurt a tuna. |
| `W2_TRAI_MAX_0020` | EN | DE „Ich … fliege.“<br>EN “I … fly.” | 2, 4, 6 | mittel | Archimedes kündigt den Flug erst an. „I … fly“ hört sich nach einer allgemeinen Fähigkeit an. Max begreift gerade, wer auf diesem Hebel das Geschoss sein soll. | I’m the one who’s going to … fly? |
| `W2_HAFS_PIX_0050` | EN | DE „Ein Tintenfisch. Frittiert ist er ein Gedicht, roh ist er eine Beleidigung.“<br>EN “A squid. Fried it is a poem, raw it is an insult.” | 2, 4, 5 | mittel | „ein Gedicht“ ist beim Essen ein Kompliment. „Fried it is a poem“ liefert dem englischen Ohr vor allem ein Stück Text. Pixels pathetischen Ton und die Empörung über den rohen Fisch stehen lassen. | A squid. Fry it and you have poetry on a plate. Serve it raw and I shall take it as a personal insult. |
| `W2_DISK_MAX_0310` | EN | DE „Eine Schallplatte: „Schlager für Erfinder, Folge 3“.“<br>EN “A record: "Hits for Inventors, Volume 3".” | 5, 7 | mittel | Als Ersatzdiskus taucht dieselbe Platte aus dem Prolog wieder auf. Den neuen Titel und die Bandnummer auch hier vollständig sprechen, damit der Spieler seinen Fund wiedererkennt. | A record called “Cheesy Listening for Inventors, Volume 3”. |
| `W2_FINA_NAR_0180` | EN | DE „Die Schallplatte fliegt. Eiert. Landet. Spielt beim Aufprall kurz einen Schlager.“<br>EN “The record flies. Wobbles. Lands. Plays a bit of a pop song on impact.” | 5, 7 | mittel | Beim Aufprall erklingt ausgerechnet Opas Schlagermusik. Das neutrale „a pop song“ löst den musikalischen Rückruf zur Platte und ihrem kitschigen Genre nur halb ein. | The record flies. Wobbles. Lands. Plays a snatch of cheesy pop as it hits. |
| `W2_THRO_MAX_0320` | DE + EN | DE „Ein goldener Teller neben dem Thron, leer. Das ist quasi ein Napf für Götter.“<br>EN “A golden plate next to the throne, empty. Basically a bowl for gods.” | 2, 3 | niedrig | „quasi“ und „basically“ erklären den Vergleich, bevor der goldene Napf wirken kann. Der leere Teller lässt sich aus Max’ Blick auf Pixel spielen. | DE „Ein leerer Goldteller neben dem Thron. Wenn Pixel je ein Gott wird, weiß ich schon, was er als Napf haben will.“ EN “An empty gold plate by the throne. If Pixel ever makes it as a god, I know what bowl he’ll want.” |

### 3. Muster-Liste KI-Klang

Die drei Antworten zur Schreibblockade der Sphinx quittieren verschiedene Lösungen. Kugelschreiber, Telefon und Kaugummi müssen jeweils richtig genannt werden. Der identische Nachsatz passt zu allen drei Wegen. Das „quasi“ vor Max’ Götternapf dagegen dämpft eine Pointe, die der leere Goldteller bereits vorbereitet. Für Max’ „hoodie pocket“ sprechen neben dem Prolog die Regieanweisungen, etwa „Hände in die Bauchtasche“ in `W2_NIL_MAX_0090`.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Gegensatz mit „sondern“ oder „weder … noch“ | 3 | `W2_DUEL_MAX_0340`, `W2_SPHX_MAX_0075`, `W2_INV_PIX_0345` |
| Korrektur als zweiter Satz („kein X. Das ist …“) | 12 | `W2_STOL_PIX_0015_2`, `W2_DUEL_PIX_0300_2`, `W2_DUEL_PIX_0320_3`, `W2_KUCH_NEB_0070`, `W2_KUCH_PIX_0540`, `W2_SPHX_PIX_0610`, `W2_SPHX_SPH_0410`, `W2_WERK_ARC_0400`, `W2_BUER_BE2_0560`, `W2_AGOR_MAX_0010`, `W2_AGOR_MAX_0070`, `W2_AGOR_MAX_0550` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 11 | `W2_NIL_MAX_0105`, `W2_FAHR_PIX_0160_2`, `W2_HAFS_MAX_0085`, `W2_AUDI_RAM_0330`, `W2_KUCH_PIX_0320`, `W2_SAND_BRI_0060`, `W2_HEBL_ARC_0310`, `W2_PARA_PIX_0260_3`, `W2_ZURU_PIX_0090_2`, `W2_HINT_PIX_0120_2`, `W2_HINT_PIX_0611_2` |
| Benennen als Pointe | 6 | `W2_KUCH_PIX_0320_3`, `W2_KUCH_MAX_0460`, `W2_BUER_PIX_0640_2`, `W2_DISK_PIX_0290_2`, `W2_INV_MAX_0380`, `W2_ZURU_PIX_0080_2` |
| Satzschluss als Rangfolge | 2 | `W2_FINA_RAM_0010`, `W2_HINT_PIX_1131` |
| Zugabe „aus Prinzip / grundsätzlich“ | 4 | `W2_FAHR_PIX_0070_2`, `W2_SAND_PIX_0150`, `W2_DISK_LEO_0220`, `W2_INV_PIX_0180_2` |
| Relativierender Zusatz | 5 | `W2_THRO_MAX_0320`, `W2_AUDI_MAX_0280`, `W2_AGOR_MAX_0010`, `W2_STAD_MAX_0265`, `W2_FINA_RAM_0100` |
| Objektansage „Ein/e … . Das/Der/Die/Es …“ | 29 | `W2_NIL_MAX_0210`, `W2_NIL_MAX_0220`, `W2_NIL_FAE_0490`, `W2_NIL_MAX_0630`, `W2_FAHR_PIX_0180`, `W2_STOL_MAX_0020`, `W2_THRO_MAX_0010`, `W2_THRO_MAX_0170`, `W2_THRO_MAX_0320`, `W2_THRO_PIX_0325`, `W2_DUEL_MAX_0110`, `W2_DUEL_MAX_0120`, `W2_KUCH_MAX_0350`, `W2_SPHX_MAX_0055`, `W2_SPHX_PIX_0610`, `W2_SPHX_SPH_0390`, `W2_SPHX_SPH_0410`, `W2_WERK_MAX_0040`, `W2_BUER_MAX_0060`, `W2_AGOR_MAX_0110`, `W2_HEBL_ARC_0020`, `W2_DISK_MAX_0330`, `W2_GRAB_MAX_0050`, `W2_GRAB_MAX_0080`, `W2_GRAB_MAX_0135`, `W2_PARA_MAX_0280`, `W2_INV_PIX_0080`, `W2_INV_MAX_0330`, `W2_INV_MAX_0490` |
| Gefilterte Einschätzung als Schluss („ich glaube, …“) nach einem Satz | 3 | `W2_AGOR_PIX_0290_2`, `W2_AGOR_MAX_0470`, `W2_DISK_PIX_0320_2` |
| Satzinternes Etikett mit Doppelpunkt | 70 | `W2_NIL_PIX_0660_2`, `W2_NIL_STM_0810`, `W2_NIL_HER_0970`, `W2_STOL_MAX_0055`, `W2_HAFS_PIX_0065_2`, `W2_THRO_MAX_0280`, `W2_HIER_MAX_0030`, `W2_HIER_SCH_0180`, `W2_HIER_MAX_0250`, `W2_DUEL_PIX_0320`, `W2_AUDI_RAM_0220`, `W2_AUDI_RAM_0290`, `W2_KUCH_PIX_0050`, `W2_KUCH_NEB_0170`, `W2_SPHX_MAX_0050`, `W2_SPHX_SPH_0380`, `W2_WERK_ARC_0200`, `W2_WERK_MAX_0270`, `W2_WERK_ARC_0420_2`, `W2_KRON_MAX_0050`, `W2_KRON_MAX_0110_2`, `W2_KRON_MAX_0160`, `W2_TRAI_ARC_0160`, `W2_BUER_HER_0330`, `W2_BUER_MAX_0430`, `W2_AGOR_PIX_0125_2`, `W2_AGOR_CIC_0240`, `W2_AGOR_CIC_0260`, `W2_AGOR_GRI_0420_2`, `W2_AGOR_PHI_0490`, `W2_AGOR_PIX_0510_2`, `W2_AGOR_PIX_0510_3`, `W2_AGOR_PHI_0530`, `W2_AGOR_MAX_0550`, `W2_SAND_MAX_0240`, `W2_SAND_NAR_0250`, `W2_SAND_FAW_0340`, `W2_HEBL_CIC_0260`, `W2_HEBL_ARC_0310`, `W2_DISK_PIX_0030_2`, `W2_DISK_MAX_0270`, `W2_DISK_MAX_0310`, `W2_DISK_MAX_0340`, `W2_GRAB_STM_0020`, `W2_GRAB_CIC_0190_2`, `W2_FINA_NAR_0120`, `W2_FINA_NAR_0120_2`, `W2_FINA_NAR_0120_4`, `W2_RING_MAX_0030`, `W2_RING_MAX_0030_2`, `W2_PARA_MAX_0057`, `W2_PARA_CIC_0100`, `W2_PARA_RAM_0190`, `W2_PARA_MAX_0240`, `W2_INV_PIX_0070_2`, `W2_INV_MAX_0375`, `W2_INV_MAX_0460`, `W2_INV_MAX_0465`, `W2_ABS_HER_0060`, `W2_ABS_RAM_0070`, `W2_ABS_SCH_0100`, `W2_ABS_NEB_0120`, `W2_HINT_PIX_0221`, `W2_HINT_PIX_0212`, `W2_HINT_PIX_0530_2`, `W2_HINT_PIX_0720`, `W2_HINT_PIX_0720_2`, `W2_HINT_PIX_0830`, `W2_HINT_PIX_0830_2`, `W2_HINT_PIX_1320_2` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 61 | `W2_THRO_RAM_0020`, `W2_THRO_RAM_0055`, `W2_THRO_RAM_0340`, `W2_DUEL_PIX_0115`, `W2_DUEL_HOF_0240`, `W2_AUDI_RAM_0010`, `W2_AUDI_RAM_0070`, `W2_AUDI_RAM_0370`, `W2_AUDI_RAM_0310`, `W2_AUDI_RAM_0430`, `W2_AUDI_RAM_0330`, `W2_AUDI_RAM_0350`, `W2_KUCH_PIX_0010`, `W2_KUCH_NEB_0310`, `W2_KUCH_PIX_0320_2`, `W2_SPHX_SPH_0200`, `W2_SPHX_SPH_0450`, `W2_SPHX_SPH_0460`, `W2_WERK_ARC_0320`, `W2_KRON_ARC_0120`, `W2_KRON_HIE_0170`, `W2_TRAI_ARC_0010`, `W2_TRAI_ARC_0070`, `W2_TRAI_NAR_0150`, `W2_BUER_BE2_0460`, `W2_BUER_BE1_0490`, `W2_AGOR_GRI_0410`, `W2_SAND_TOU_0020`, `W2_STAD_LEO_0150`, `W2_STAD_LEO_0190`, `W2_TAG1_NAR_0060_2`, `W2_TAG1_MAX_0110`, `W2_TAG1_RAM_0140`, `W2_HEBL_ARC_0050`, `W2_HEBL_ARC_0100`, `W2_HEBL_ARC_0130`, `W2_HEBL_RAM_0320`, `W2_DISK_LEO_0010`, `W2_DISK_HER_0100`, `W2_GRAB_STM_0040`, `W2_GRAB_STM_0070`, `W2_GRAB_CIC_0170`, `W2_FINA_RAM_0010`, `W2_FINA_RAM_0100`, `W2_FINA_NAR_0160`, `W2_FINA_NAR_0165`, `W2_FINA_NAR_0170`, `W2_FINA_NAR_0180`, `W2_FINA_RAM_0190`, `W2_RING_CIC_0120`, `W2_RING_CIC_0240`, `W2_RING_RAM_0270`, `W2_PARA_RAM_0030`, `W2_PARA_HER_0060`, `W2_PARA_VOL_0230`, `W2_PARA_RAM_0270`, `W2_INV_MAX_0060`, `W2_INV_PIX_0150_2`, `W2_ABS_HER_0050`, `W2_ABS_RAM_0070`, `W2_HINT_PIX_1032_2` |
| Dreierliste mit drei artikulierten Gliedern | 4 | `W2_THRO_MAX_0170`, `W2_DUEL_HOF_0070`, `W2_WERK_HIE_0460`, `W2_RING_MAX_0110` |
| „Und zwar“ als nachgeschobene Präzisierung | 21 | `W2_NIL_PIX_0020`, `W2_NIL_PIX_0225`, `W2_NIL_FAE_0280`, `W2_NIL_MAX_0610`, `W2_NIL_PIX_1070`, `W2_HAFS_MAX_0030`, `W2_THRO_PIX_0125_2`, `W2_HIER_SCH_0110`, `W2_DUEL_PIX_0320_2`, `W2_DUEL_MAX_0360`, `W2_KUCH_PIX_0050_2`, `W2_KUCH_PIX_0095`, `W2_KUCH_MAX_0470`, `W2_WERK_MAX_0115`, `W2_TRAI_PIX_0180`, `W2_BUER_MAX_0410`, `W2_AGOR_MAX_0150`, `W2_SAND_PIX_0220`, `W2_SAND_MAX_0360`, `W2_STAD_MAX_0120`, `W2_INV_PIX_0110_2` |
| Zweite Sprechhälfte mit „das ist ein/e …“ nach Punkt | 12 | `W2_FAHR_MAX_0150`, `W2_FAHR_PIX_0180`, `W2_STOL_PIX_0015_2`, `W2_THRO_MAX_0300`, `W2_THRO_PIX_0325`, `W2_DUEL_PIX_0160`, `W2_KUCH_PIX_0540`, `W2_SPHX_PIX_0440`, `W2_BUER_MAX_0060`, `W2_DISK_SPH_0260`, `W2_PARA_ZER_0150`, `W2_INV_PIX_0080` |
| Beobachtung mit „als hätte / als würde …“ | 8 | `W2_HAFS_PIX_0090`, `W2_THRO_MAX_0120`, `W2_THRO_MAX_0180`, `W2_WERK_MAX_0030`, `W2_BUER_MAX_0620`, `W2_AGOR_MAX_0065`, `W2_AGOR_MAX_0150`, `W2_AGOR_MAX_0225` |
| Gegensatz in zwei parallel eröffneten Sätzen („Das ist … Das ist …“) | 8 | `W2_STOL_PIX_0015_2`, `W2_HAFS_PIX_0065_2`, `W2_DUEL_HOF_0180`, `W2_DUEL_PIX_0320_3`, `W2_KUCH_NEB_0310`, `W2_SPHX_SPH_0520`, `W2_BUER_BE2_0560`, `W2_ABS_LEO_0280` |
| Einzelwort bzw. Wendung „irgendwie“ | 2 | `W2_AUDI_MAX_0280`, `W2_FINA_RAM_0100` |
| Einzelwort bzw. Wendung „quasi“ | 2 | `W2_THRO_MAX_0320`, `W2_AGOR_MAX_0010` |
| Wiederkehrender Auftakt „der hebel schnellt hoch …“ | 4 | `W2_TRAI_NAR_0050`, `W2_TRAI_NAR_0090`, `W2_HEBL_NAR_0230`, `W2_HEBL_NAR_0300` |
| Wiederkehrender Auftakt „ich geh dann mal …“ | 3 | `W2_NIL_MAX_0820`, `W2_AUDI_MAX_0320`, `W2_AGOR_MAX_0340` |
| Wiederkehrender Auftakt „ohne erkennbaren verstand wohlgemerkt …“ (gleicher Wortlaut) | 3 | `W2_SPHX_PIX_0530_2`, `W2_SPHX_PIX_0532_2`, `W2_SPHX_PIX_0534_2` |
| Wiederkehrender Auftakt „sie hat eine schreibblockade …“ | 3 | `W2_SPHX_PIX_0530`, `W2_SPHX_PIX_0532`, `W2_SPHX_PIX_0534` |
| Wiederkehrender Auftakt „das krokodil hat sich …“ | 2 | `W2_NIL_PIX_0390`, `W2_ZURU_PIX_0020` |
| Wiederkehrender Auftakt „das wird noch probleme …“ | 2 | `W2_WERK_MAX_0260`, `W2_FINA_MAX_0130` |
| Wiederkehrender Auftakt „datteln klebrig süß und …“ | 2 | `W2_KUCH_MAX_0340`, `W2_INV_MAX_0340` |
| Wiederkehrender Auftakt „den gibt es nicht …“ | 2 | `W2_BUER_BE1_0470`, `W2_BUER_BE2_0480` |
| Wiederkehrender Auftakt „die dose in die …“ | 2 | `W2_KRON_MAX_0230`, `W2_AGOR_MAX_0540` |
| Wiederkehrender Auftakt „die köchin will dafür …“ (gleicher Wortlaut) | 2 | `W2_HINT_PIX_0410_2`, `W2_HINT_PIX_0415_2` |
| Wiederkehrender Auftakt „ein alter mann mit …“ | 2 | `W2_NIL_MAX_0220`, `W2_WERK_MAX_0030` |
| Wiederkehrender Auftakt „eine leere dose die …“ | 2 | `W2_NIL_FAE_0490`, `W2_HEBL_ARC_0020` |
| Wiederkehrender Auftakt „einen grabstein für archimedes …“ | 2 | `W2_GRAB_MAX_0010`, `W2_GRAB_MAX_0030` |
| Wiederkehrender Auftakt „er brüllt und ich …“ | 2 | `W2_STAD_PIX_0240`, `W2_INV_PIX_0130` |
| Wiederkehrender Auftakt „er hat noch nie …“ | 2 | `W2_AUDI_PIX_0090`, `W2_TRAI_PIX_0140_3` |
| Wiederkehrender Auftakt „gib ihr den kaugummi …“ | 2 | `W2_HINT_PIX_0430`, `W2_HINT_PIX_0435` |
| Wiederkehrender Auftakt „hundertzwölf jahre bis olympia …“ | 2 | `W2_FAHR_FAE_0040`, `W2_FAHR_FAE_0045` |
| Wiederkehrender Auftakt „ich bin ein gott …“ | 2 | `W2_DUEL_PIX_0060`, `W2_DUEL_PIX_0300_3` |
| Wiederkehrender Auftakt „ich bin nicht der …“ | 2 | `W2_SAND_BRI_0060`, `W2_SAND_MAX_0180` |
| Wiederkehrender Auftakt „ich hab alles gesagt …“ | 2 | `W2_ABS_STM_0030`, `W2_ABS_LEO_0270` |
| Wiederkehrender Auftakt „ich habe alles gesagt …“ | 2 | `W2_ABS_HIE_0170`, `W2_ABS_CIC_0200` |
| Wiederkehrender Auftakt „ich muss weiter termine …“ | 2 | `W2_NIL_HER_0970`, `W2_NIL_HER_0975` |
| Wiederkehrender Auftakt „ich überleg mir was …“ (gleicher Wortlaut) | 2 | `W2_SPHX_MAX_0230`, `W2_BUER_MAX_0310` |
| Wiederkehrender Auftakt „ich war es nicht …“ | 2 | `W2_DISK_LEO_0060`, `W2_DISK_SPH_0180` |
| Wiederkehrender Auftakt „in diesem land hat …“ | 2 | `W2_NIL_PIX_0390_2`, `W2_HINT_PIX_0010_2` |
| Wiederkehrender Auftakt „jetzt ist es wein …“ | 2 | `W2_FAHR_PIX_0100`, `W2_INV_MAX_0400` |
| Wiederkehrender Auftakt „mann katze pharao ohr …“ | 2 | `W2_HIER_MAX_0250`, `W2_HINT_PIX_0231` |
| Wiederkehrender Auftakt „max fliegt über die …“ | 2 | `W2_HEBL_NAR_0230_2`, `W2_HEBL_NAR_0250` |
| Wiederkehrender Auftakt „noch mal der winkel …“ (gleicher Wortlaut) | 2 | `W2_TRAI_MAX_0130`, `W2_HEBL_MAX_0290` |
| Wiederkehrender Auftakt „risse moos und ein …“ | 2 | `W2_FAHR_MAX_0210`, `W2_INV_MAX_0480` |
| Wiederkehrender Auftakt „wer dies liest und …“ | 2 | `W2_BUER_BE2_0540`, `W2_INV_MAX_0535` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Negative Gegenüberstellung mit „not … but“, „neither … nor“ oder „not X, [it is] Y“ | 6 | `W2_SAND_PIX_0350_2`, `W2_HEBL_PIX_0200`, `W2_GRAB_MAX_0050`, `W2_INV_PIX_0190_2`, `W2_INV_PIX_0345`, `W2_ABS_BRI_0220` |
| Korrektur als zweiter Satz | 8 | `W2_FAHR_PIX_0260`, `W2_STOL_PIX_0015_2`, `W2_DUEL_PIX_0300_2`, `W2_DUEL_PIX_0320_3`, `W2_KUCH_PIX_0540`, `W2_SPHX_PIX_0610`, `W2_AGOR_MAX_0070`, `W2_HINT_PIX_0710_2` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 6 | `W2_NIL_FAE_0300`, `W2_FAHR_PIX_0160_2`, `W2_AUDI_RAM_0330`, `W2_PARA_PIX_0260_3`, `W2_ZURU_PIX_0090_2`, `W2_HINT_PIX_0611_2` |
| Benennen als Pointe | 8 | `W2_THRO_MAX_0350`, `W2_KUCH_PIX_0320_3`, `W2_KUCH_MAX_0460`, `W2_BUER_PIX_0640_2`, `W2_DISK_PIX_0290_2`, `W2_INV_MAX_0050`, `W2_INV_MAX_0380`, `W2_ZURU_PIX_0080_2` |
| Satzschluss als Rangfolge | 2 | `W2_FINA_RAM_0010`, `W2_HINT_PIX_1131` |
| Zugabe „on principle / as a matter of principle“ | 3 | `W2_SAND_PIX_0150`, `W2_DISK_LEO_0220`, `W2_INV_PIX_0180_2` |
| Relativierender Zusatz | 6 | `W2_THRO_MAX_0320`, `W2_HIER_MAX_0030`, `W2_AUDI_MAX_0280`, `W2_BUER_BE2_0710`, `W2_AGOR_MAX_0010`, `W2_FINA_RAM_0100` |
| Objektansage „A/An … . It/This/That …“ | 43 | `W2_NIL_FAE_0490`, `W2_FAHR_PIX_0180`, `W2_HAFS_MAX_0010`, `W2_HAFS_MAX_0040`, `W2_THRO_MAX_0060`, `W2_THRO_MAX_0110`, `W2_THRO_MAX_0130`, `W2_THRO_MAX_0170`, `W2_THRO_PIX_0325`, `W2_DUEL_MAX_0110`, `W2_DUEL_MAX_0120`, `W2_DUEL_MAX_0340`, `W2_SPHX_PIX_0610`, `W2_SPHX_SPH_0290`, `W2_SPHX_SPH_0300`, `W2_SPHX_SPH_0340`, `W2_SPHX_SPH_0360`, `W2_SPHX_SPH_0390`, `W2_SPHX_SPH_0410`, `W2_WERK_MAX_0040`, `W2_WERK_MAX_0060`, `W2_KRON_MAX_0010`, `W2_BUER_MAX_0060`, `W2_BUER_BE2_0560`, `W2_AGOR_MAX_0020`, `W2_STAD_MAX_0020`, `W2_STAD_MAX_0030`, `W2_STAD_MAX_0250`, `W2_HEBL_ARC_0020`, `W2_HEBL_ARC_0070`, `W2_HEBL_ARC_0180`, `W2_DISK_MAX_0330`, `W2_GRAB_MAX_0050`, `W2_GRAB_MAX_0080`, `W2_GRAB_MAX_0135`, `W2_INV_PIX_0080`, `W2_INV_MAX_0330`, `W2_INV_MAX_0350`, `W2_INV_MAX_0390`, `W2_INV_MAX_0450`, `W2_INV_MAX_0490`, `W2_INV_MAX_0540`, `W2_INV_PIX_0545` |
| Satzanfang „Well, / Well.“ | 3 | `W2_HIER_SCH_0126`, `W2_AUDI_PIX_0250_2`, `W2_INV_PIX_0150_2` |
| Gefilterte Einschätzung als Schluss nach einem Satz | 8 | `W2_FAHR_PIX_0070_3`, `W2_AUDI_RAM_0100`, `W2_SPHX_MAX_0620`, `W2_AGOR_MAX_0470`, `W2_HEBL_MAX_0240`, `W2_DISK_PIX_0320_2`, `W2_PARA_RAM_0270_2`, `W2_ABS_HER_0050` |
| Satzinternes Etikett mit Doppelpunkt | 70 | `W2_NIL_PIX_0660_2`, `W2_NIL_STM_0810`, `W2_NIL_HER_0970`, `W2_STOL_MAX_0055`, `W2_HAFS_PIX_0065_2`, `W2_THRO_MAX_0280`, `W2_HIER_MAX_0030`, `W2_HIER_SCH_0180`, `W2_HIER_MAX_0250`, `W2_DUEL_PIX_0320`, `W2_AUDI_RAM_0220`, `W2_AUDI_RAM_0290`, `W2_KUCH_PIX_0050`, `W2_KUCH_NEB_0170`, `W2_SPHX_MAX_0050`, `W2_SPHX_SPH_0380`, `W2_WERK_ARC_0200`, `W2_WERK_MAX_0270`, `W2_WERK_ARC_0420_2`, `W2_KRON_MAX_0050`, `W2_KRON_MAX_0110_2`, `W2_KRON_MAX_0160`, `W2_TRAI_ARC_0160`, `W2_BUER_HER_0330`, `W2_BUER_MAX_0430`, `W2_AGOR_PIX_0125_2`, `W2_AGOR_CIC_0240`, `W2_AGOR_CIC_0260`, `W2_AGOR_GRI_0420_2`, `W2_AGOR_PHI_0490`, `W2_AGOR_PIX_0510_2`, `W2_AGOR_PIX_0510_3`, `W2_AGOR_PHI_0530`, `W2_AGOR_MAX_0550`, `W2_SAND_MAX_0240`, `W2_SAND_NAR_0250`, `W2_SAND_FAW_0340`, `W2_HEBL_CIC_0260`, `W2_HEBL_ARC_0310`, `W2_DISK_PIX_0030_2`, `W2_DISK_MAX_0270`, `W2_DISK_MAX_0310`, `W2_DISK_MAX_0340`, `W2_GRAB_STM_0020`, `W2_GRAB_CIC_0190_2`, `W2_FINA_NAR_0120`, `W2_FINA_NAR_0120_2`, `W2_FINA_NAR_0120_4`, `W2_RING_MAX_0030`, `W2_RING_MAX_0030_2`, `W2_PARA_MAX_0057`, `W2_PARA_CIC_0100`, `W2_PARA_RAM_0190`, `W2_PARA_MAX_0240`, `W2_INV_PIX_0070_2`, `W2_INV_MAX_0375`, `W2_INV_MAX_0460`, `W2_INV_MAX_0465`, `W2_ABS_HER_0060`, `W2_ABS_RAM_0070`, `W2_ABS_SCH_0100`, `W2_ABS_NEB_0120`, `W2_HINT_PIX_0221`, `W2_HINT_PIX_0212`, `W2_HINT_PIX_0530_2`, `W2_HINT_PIX_0720`, `W2_HINT_PIX_0720_2`, `W2_HINT_PIX_0830`, `W2_HINT_PIX_0830_2`, `W2_HINT_PIX_1320_2` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 54 | `W2_THRO_RAM_0020`, `W2_THRO_RAM_0340`, `W2_DUEL_PIX_0115`, `W2_DUEL_HOF_0240`, `W2_DUEL_RAM_0270`, `W2_AUDI_RAM_0010`, `W2_AUDI_RAM_0070`, `W2_AUDI_RAM_0100`, `W2_AUDI_RAM_0370`, `W2_AUDI_RAM_0270`, `W2_AUDI_RAM_0310`, `W2_AUDI_RAM_0330`, `W2_AUDI_RAM_0350`, `W2_KUCH_PIX_0010`, `W2_KUCH_NEB_0310`, `W2_KUCH_PIX_0320_2`, `W2_SPHX_SPH_0200`, `W2_SPHX_SPH_0450`, `W2_SPHX_SPH_0460`, `W2_WERK_ARC_0320`, `W2_WERK_ARC_0420_3`, `W2_KRON_ARC_0120`, `W2_KRON_HIE_0170`, `W2_TRAI_ARC_0010`, `W2_TRAI_ARC_0070`, `W2_TRAI_NAR_0150`, `W2_BUER_BE2_0460`, `W2_SAND_MAX_0010`, `W2_SAND_TOU_0020`, `W2_SAND_GRI_0030`, `W2_SAND_BRI_0230`, `W2_STAD_LEO_0150`, `W2_STAD_LEO_0190`, `W2_TAG1_MAX_0110`, `W2_TAG1_RAM_0140`, `W2_HEBL_ARC_0050`, `W2_HEBL_ARC_0100`, `W2_HEBL_ARC_0130`, `W2_DISK_LEO_0010`, `W2_GRAB_CIC_0170`, `W2_FINA_RAM_0010`, `W2_FINA_NAR_0160`, `W2_FINA_NAR_0170`, `W2_FINA_NAR_0180`, `W2_FINA_RAM_0190`, `W2_RING_CIC_0240`, `W2_RING_RAM_0270`, `W2_PARA_RAM_0030`, `W2_PARA_VOL_0230`, `W2_INV_MAX_0060`, `W2_INV_PIX_0150_2`, `W2_ABS_HER_0050`, `W2_ABS_RAM_0070`, `W2_ABS_LEO_0270` |
| Dreierliste mit drei artikulierten Gliedern | 3 | `W2_DUEL_HOF_0070`, `W2_WERK_HIE_0460`, `W2_STAD_MAX_0120` |
| „to be precise / to be exact / namely“ | 3 | `W2_STOL_PIX_0030_2`, `W2_DUEL_PIX_0320_2`, `W2_SPHX_MAX_0570` |
| „That is all / that’s all“ als Abschluss | 3 | `W2_ABS_FAE_0010`, `W2_ABS_ARC_0150`, `W2_ABS_BE1_0230` |
| Kommentierte Nebenbemerkung „by the way / incidentally“ | 3 | `W2_NIL_PIX_0060_2`, `W2_INV_PIX_0485_2`, `W2_HINT_PIX_0120_2` |
| „I am …, not …“ als Positionsbestimmung | 2 | `W2_NIL_FAE_0490`, `W2_PARA_ARC_0085` |
| Zweite Sprechhälfte mit „that is / that’s a/the …“ | 12 | `W2_FAHR_MAX_0150`, `W2_FAHR_PIX_0180`, `W2_THRO_MAX_0300`, `W2_THRO_PIX_0325`, `W2_DUEL_PIX_0160`, `W2_KUCH_PIX_0540`, `W2_KUCH_NEB_0310`, `W2_SPHX_PIX_0440`, `W2_STAD_PIX_0060_2`, `W2_PARA_ZER_0150`, `W2_PARA_HER_0340`, `W2_INV_PIX_0080` |
| Sprecher sichert sich mit „if you ask me / just saying“ ab | 2 | `W2_HAFS_PIX_0065_2`, `W2_SPHX_PIX_0020_2` |
| Beobachtung mit „as if / as though …“ | 9 | `W2_HAFS_MAX_0040`, `W2_HAFS_PIX_0090`, `W2_THRO_MAX_0120`, `W2_WERK_MAX_0060`, `W2_WERK_PIX_0295`, `W2_KRON_PIX_0200`, `W2_BUER_MAX_0620`, `W2_AGOR_MAX_0065`, `W2_AGOR_MAX_0200` |
| Gegensatz in zwei parallel eröffneten Sätzen | 8 | `W2_HAFS_PIX_0065_2`, `W2_DUEL_HOF_0180`, `W2_DUEL_PIX_0300_2`, `W2_DUEL_PIX_0320_3`, `W2_KUCH_NEB_0290`, `W2_KUCH_NEB_0310`, `W2_SPHX_SPH_0520`, `W2_BUER_BE2_0560` |
| Einzelwort bzw. Wendung „somehow“ | 2 | `W2_AUDI_MAX_0280`, `W2_FINA_RAM_0100` |
| Einzelwort bzw. Wendung „basically“ | 3 | `W2_THRO_MAX_0320`, `W2_HIER_MAX_0030`, `W2_AGOR_MAX_0010` |
| Wiederkehrender Auftakt „a ballpoint pen doesn't …“ | 4 | `W2_SPHX_SPH_0320`, `W2_SPHX_SPH_0330`, `W2_SPHX_SPH_0340`, `W2_SPHX_SPH_0360` |
| Wiederkehrender Auftakt „she has writer's block …“ | 3 | `W2_SPHX_PIX_0530`, `W2_SPHX_PIX_0532`, `W2_SPHX_PIX_0534` |
| Wiederkehrender Auftakt „the lever shoots up …“ | 3 | `W2_TRAI_NAR_0090`, `W2_HEBL_NAR_0230`, `W2_HEBL_NAR_0300` |
| Wiederkehrender Auftakt „without any discernible intelligence …“ (gleicher Wortlaut) | 3 | `W2_SPHX_PIX_0530_2`, `W2_SPHX_PIX_0532_2`, `W2_SPHX_PIX_0534_2` |
| Wiederkehrender Auftakt „a chewing gum doesn't …“ | 2 | `W2_SPHX_SPH_0290`, `W2_SPHX_SPH_0300` |
| Wiederkehrender Auftakt „a gravestone for archimedes …“ | 2 | `W2_GRAB_MAX_0010`, `W2_GRAB_MAX_0030` |
| Wiederkehrender Auftakt „a hundred and twelve …“ | 2 | `W2_FAHR_FAE_0040`, `W2_FAHR_FAE_0045` |
| Wiederkehrender Auftakt „a jug of grape …“ | 2 | `W2_KUCH_MAX_0100`, `W2_INV_MAX_0390` |
| Wiederkehrender Auftakt „a man with a …“ | 2 | `W2_THRO_MAX_0150`, `W2_STAD_MAX_0120` |
| Wiederkehrender Auftakt „again the angle was …“ (gleicher Wortlaut) | 2 | `W2_TRAI_MAX_0130`, `W2_HEBL_MAX_0290` |
| Wiederkehrender Auftakt „an empty tin it …“ | 2 | `W2_NIL_FAE_0490`, `W2_HEBL_ARC_0020` |
| Wiederkehrender Auftakt „an old man with …“ | 2 | `W2_NIL_MAX_0220`, `W2_WERK_MAX_0030` |
| Wiederkehrender Auftakt „cracks moss and a …“ | 2 | `W2_FAHR_MAX_0210`, `W2_INV_MAX_0480` |
| Wiederkehrender Auftakt „dates sticky sweet and …“ | 2 | `W2_KUCH_MAX_0340`, `W2_INV_MAX_0340` |
| Wiederkehrender Auftakt „give her the chewing …“ | 2 | `W2_HINT_PIX_0430`, `W2_HINT_PIX_0435` |
| Wiederkehrender Auftakt „he yells and i …“ | 2 | `W2_STAD_PIX_0240`, `W2_INV_PIX_0130` |
| Wiederkehrender Auftakt „here you go a …“ | 2 | `W2_DUEL_MAX_0130`, `W2_KUCH_MAX_0400` |
| Wiederkehrender Auftakt „i am a god …“ | 2 | `W2_DUEL_PIX_0060`, `W2_DUEL_PIX_0300_3` |
| Wiederkehrender Auftakt „i am doing it …“ | 2 | `W2_THRO_PIX_0220_3`, `W2_AGOR_PIX_0480_3` |
| Wiederkehrender Auftakt „i hate time travel …“ | 2 | `W2_FAHR_PIX_0070`, `W2_FAHR_PIX_0070_2` |
| Wiederkehrender Auftakt „i have said everything …“ | 2 | `W2_ABS_HIE_0170`, `W2_ABS_CIC_0200` |
| Wiederkehrender Auftakt „i have to go …“ | 2 | `W2_NIL_HER_0970`, `W2_ABS_HER_0060` |
| Wiederkehrender Auftakt „i'll be off then …“ (gleicher Wortlaut) | 2 | `W2_NIL_MAX_0820`, `W2_AGOR_MAX_0340` |
| Wiederkehrender Auftakt „i'll think of something …“ (gleicher Wortlaut) | 2 | `W2_SPHX_MAX_0230`, `W2_BUER_MAX_0310` |
| Wiederkehrender Auftakt „i'm not the messiah …“ | 2 | `W2_SAND_BRI_0060`, `W2_SAND_MAX_0180` |
| Wiederkehrender Auftakt „i've said everything now …“ | 2 | `W2_ABS_STM_0030`, `W2_ABS_LEO_0270` |
| Wiederkehrender Auftakt „i've told you everything …“ | 2 | `W2_ABS_NEB_0110`, `W2_ABS_SPH_0140` |
| Wiederkehrender Auftakt „in the old days …“ | 2 | `W2_NIL_PIX_0225`, `W2_HAFS_PIX_0020_2` |
| Wiederkehrender Auftakt „it is the most …“ | 2 | `W2_KUCH_PIX_0390_2`, `W2_KRON_PIX_0030_2` |
| Wiederkehrender Auftakt „man cat pharaoh ear …“ | 2 | `W2_HIER_MAX_0250`, `W2_HINT_PIX_0231` |
| Wiederkehrender Auftakt „man servant of the …“ | 2 | `W2_HIER_SCH_0140`, `W2_HIER_SCH_0150` |
| Wiederkehrender Auftakt „max flies over the …“ | 2 | `W2_HEBL_NAR_0230_2`, `W2_HEBL_NAR_0250` |
| Wiederkehrender Auftakt „one hundred and thirty …“ | 2 | `W2_GRAB_MAX_0090`, `W2_HINT_PIX_1012` |
| Wiederkehrender Auftakt „sphere in a cylinder …“ | 2 | `W2_WERK_MAX_0275`, `W2_GRAB_STM_0020` |
| Wiederkehrender Auftakt „that's all i know …“ | 2 | `W2_ABS_FAE_0010`, `W2_ABS_ARC_0150` |
| Wiederkehrender Auftakt „that's going to cause …“ | 2 | `W2_WERK_MAX_0260`, `W2_FINA_MAX_0130` |
| Wiederkehrender Auftakt „the cook wants something …“ (gleicher Wortlaut) | 2 | `W2_HINT_PIX_0410_2`, `W2_HINT_PIX_0415_2` |
| Wiederkehrender Auftakt „the master of ceremonies …“ | 2 | `W2_PARA_MAX_0057`, `W2_HINT_PIX_1111` |
| Wiederkehrender Auftakt „the phone as a …“ | 2 | `W2_NIL_MAX_0480`, `W2_KUCH_MAX_0450` |
| Wiederkehrender Auftakt „whoever reads this and …“ | 2 | `W2_BUER_BE2_0540`, `W2_INV_MAX_0535` |
| Wiederkehrender Auftakt „you can't make a …“ | 2 | `W2_SPHX_SPH_0370`, `W2_SPHX_SPH_0400` |

### 4. Wortspiele und Pointen im Englischen

- `W2_SPHX_SPH_0300`. „It smacks“ kann im Englischen nach einem Schlag klingen. Das deutsche Gegenstück zum Klicken ist ein Mundgeräusch. Sprechfassung bzw. UI-Text: A piece of gum doesn’t click. It goes squelch when you chew it.

- `W2_DISK_HER_0240`. „with a run-up“ ergibt beim Lügen erst ein Bild, wenn Hermes Leonidas’ Anstrengung an die Sportart bindet. Die feste deutsche Wendung wird für sich allein kaum verstanden. Sprechfassung bzw. UI-Text: If it was me, Leonidas told the truth twice. He’d have to train for years to pull that off.

- `W2_HAFS_PIX_0050`. „ein Gedicht“ ist beim Essen ein Kompliment. „Fried it is a poem“ liefert dem englischen Ohr vor allem ein Stück Text. Pixels pathetischen Ton und die Empörung über den rohen Fisch stehen lassen. Sprechfassung bzw. UI-Text: A squid. Fry it and you have poetry on a plate. Serve it raw and I shall take it as a personal insult.

- `W2_DISK_MAX_0310`. Als Ersatzdiskus taucht dieselbe Platte aus dem Prolog wieder auf. Den neuen Titel und die Bandnummer auch hier vollständig sprechen, damit der Spieler seinen Fund wiedererkennt. Sprechfassung bzw. UI-Text: A record called “Cheesy Listening for Inventors, Volume 3”.

- `W2_FINA_NAR_0180`. Beim Aufprall erklingt ausgerechnet Opas Schlagermusik. Das neutrale „a pop song“ löst den musikalischen Rückruf zur Platte und ihrem kitschigen Genre nur halb ein. Sprechfassung bzw. UI-Text: The record flies. Wobbles. Lands. Plays a snatch of cheesy pop as it hits.

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Schwurbelstein / Waffleton | Schwurbelstein | Waffleton | Glossarform. |
| Werbepause / ad break | Werbeblock | ad break | Für die Unterbrechung ad break. Figurenname gesondert geführt. |
| Dosenöffner / tin opener | Dosenöffners · Dosenöffner | tin opener · tin openers | Für die Handkurbel tin opener, elektrische Variante mit electric. |
| Dose und Thunfischdose | Dose | tin | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Fächerwedler / fanners | Fächerwedler · Fächerwedlern | fanners | Im Plural fanners. |
| Feigensetzling / fig sapling | Feigensetzling | fig sapling | Für den Setzling fig sapling. |
| Rede-Ringen / Word Wrestling | Rede-Ringen | word wrestling | Im Minispieltitel Word Wrestling, als Sport im Satz word wrestling. |
| Bauchtasche | Bauchtasche | bum bag | Empfehlung hoodie pocket für Max’ im Prolog eingeführte Tasche. |
| Schlagerplatte | Schlager für Erfinder, Folge 3 | Hits for Inventors, Volume 3 | Cheesy Listening for Inventors, beim ersten Ansehen mit Volume 3. |
| Oma und Orakel | Großmutter · Omas | grandmother · Grandma's | Familie Grandma, Orakel Granny. Verwandtschaftsbezeichnung grandmother ist im Satz möglich. |
| Opa und Großvater | Opa · Opas · Großvater · Großvaters | Grandpa · Grandpa's · grandfather · grandfather's | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Konrad | Konrad | Konrad | Eigennamen in beiden Sprachen beibehalten. |
| Pixel | Pixel · Pixels | Pixel · Pixel's | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max | Max · Max's | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Dachboden | Attic | `UI_RAUM_DACHBODEN` | UI-Form beibehalten. |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Sofa | Sofa | `UI_OBJ_SOFA` | UI-Form beibehalten. |
| Fenster | Window | `UI_OBJ_FENSTER` | UI-Form beibehalten. |
| Werkbank | Workbench | `UI_OBJ_WERKBANK` | UI-Form beibehalten. |
| Kalender | Calendar | `UI_OBJ_KALENDER` | UI-Form beibehalten. |
| Notizbuch | Notebook | `UI_OBJ_NOTIZBUCH` | UI-Form beibehalten. |
| Kochlöffel | Wooden spoon | `UI_OBJ_KOCHLOEFFEL` | UI-Form beibehalten. |
| Krug | Jug | `UI_OBJ_KRUG` | UI-Form beibehalten. |
| Häuser | Houses | `UI_OBJ_HAEUSER` | UI-Form beibehalten. |
| Statue | Statue | `UI_OBJ_STATUE` | UI-Form beibehalten. |
| Leiter | Ladder | `UI_OBJ_LEITER` | UI-Form beibehalten. |
| Socke | Sock | `UI_OBJ_DURCHGELOECHERTE_ZWEITE_SOCKE` | UI-Form beibehalten. |
| Schild | Sign | `UI_OBJ_SCHILD`, `UI_OBJ_SCHILD_AM_TOR` | UI-Form beibehalten. |
| Schilf | Reeds | `UI_OBJ_SCHILF` | UI-Form beibehalten. |
| Bäume | Trees | `UI_OBJ_BAEUME` | UI-Form beibehalten. |
| Fackeln | Torches | `UI_OBJ_FACKELN` | UI-Form beibehalten. |
| Thronsaal | Throne room | `UI_RAUM_THRONSAAL`, `UI_RAUM_THRONSAAL_RAMSES`, `UI_OBJ_AUSGANG_THRONSAAL` | UI-Form beibehalten. |
| Kritzelei | Scribble | `UI_OBJ_KRITZELEI`, `UI_OBJ_LUFTSCHLOSS_KRITZELEI`, `UI_OBJ_KRITZELEI_KAMMER_2` | UI-Form beibehalten. |
| Spiegel | Mirror | `UI_OBJ_SPIEGEL` | UI-Form beibehalten. |
| Thron | Throne | `UI_OBJ_THRON` | UI-Form beibehalten. |
| Nil-Delta | Nile delta | `UI_RAUM_NIL_DELTA`, `UI_OBJ_AUSGANG_NIL_DELTA` | UI-Form beibehalten. |
| Sphinx | Sphinx | `UI_RAUM_SPHINX`, `UI_OBJ_SPHINX_FIGUR` | UI-Form beibehalten. |
| Agora | Agora | `UI_RAUM_AGORA`, `UI_OBJ_AUSGANG_AGORA` | UI-Form beibehalten. |
| Stadion | Stadium | `UI_RAUM_STADION` | UI-Form beibehalten. |
| Sandweg | Sandy path | `UI_OBJ_SANDWEG` | UI-Form beibehalten. |
| Fähre | Ferry | `UI_OBJ_FAEHRE` | UI-Form beibehalten. |
| Sanduhr | Hourglass | `UI_OBJ_SANDUHR`, `UI_OBJ_SANDUHR_OLYMPIA`, `UI_OBJ_SANDUHR_SYRAKUS` | UI-Form beibehalten. |
| Bauplan | Blueprint | `UI_OBJ_BAUPLAN` | UI-Form beibehalten. |
| Sarkophag | Sarcophagus | `UI_OBJ_SARKOPHAG` | UI-Form beibehalten. |
| Mumifizierte Katze | Mummified cat | `UI_OBJ_MUMIFIZIERTE_KATZE` | UI-Form beibehalten. |
| Säulen | Columns | `UI_OBJ_SAEULEN` | UI-Form beibehalten. |
| Inschrift | Inscription | `UI_OBJ_INSCHRIFT` | UI-Form beibehalten. |
| Brot | Bread | `UI_OBJ_BROT` | UI-Form beibehalten. |
| Datteln | Dates | `UI_OBJ_DATTELN` | UI-Form beibehalten. |
| Zwiebel | Onion | `UI_OBJ_ZWIEBEL` | UI-Form beibehalten. |
| Traubensaft | Grape juice | `UI_OBJ_TRAUBENSAFT` | UI-Form beibehalten. |
| Lehmöfen | Clay ovens | `UI_OBJ_LEHMOEFEN` | UI-Form beibehalten. |
| Leere Amphoren | Empty amphorae | `UI_OBJ_LEERE_AMPHOREN` | UI-Form beibehalten. |
| Knoblauch und Kräuter | Garlic and herbs | `UI_OBJ_KNOBLAUCH_UND_KRAEUTER` | UI-Form beibehalten. |
| Dampf | Steam | `UI_OBJ_DAMPF` | UI-Form beibehalten. |
| Schreibpult | Writing desk | `UI_OBJ_SCHREIBPULT` | UI-Form beibehalten. |
| Zerknüllte Papyri | Crumpled papyri | `UI_OBJ_ZERKNUELLTE_PAPYRI` | UI-Form beibehalten. |
| Notizblock | Notepad | `UI_OBJ_NOTIZBLOCK` | UI-Form beibehalten. |
| Fußspuren | Footprints | `UI_OBJ_FUSSSPUREN` | UI-Form beibehalten. |
| Steinkugel | Stone ball | `UI_OBJ_STEINKUGEL` | UI-Form beibehalten. |
| Nase | Nose | `UI_OBJ_NASE`, `UI_OBJ_NASE_IM_SAND` | UI-Form beibehalten. |
| Olivenbäume | Olive trees | `UI_OBJ_OLIVENBAEUME` | UI-Form beibehalten. |
| Fischerboot | Fishing boat | `UI_OBJ_FISCHERBOOT` | UI-Form beibehalten. |
| Säulenhalle | Colonnade | `UI_OBJ_SAEULENHALLE` | UI-Form beibehalten. |
| Sandale | Sandal | `UI_OBJ_SANDALE_AUF_DER_SAEULE` | UI-Form beibehalten. |
| Heuhaufen | Haystack | `UI_OBJ_HEUHAUFEN` | UI-Form beibehalten. |
| Tonne | Barrel | `UI_OBJ_TONNE` | UI-Form beibehalten. |
| Menge | Crowd | `UI_OBJ_MENGE` | UI-Form beibehalten. |
| Leeres Formular | Blank form | `UI_OBJ_LEERES_FORMULAR` | UI-Form beibehalten. |
| Formularberg | Mountain of forms | `UI_OBJ_FORMULARBERG` | UI-Form beibehalten. |
| Wachstafeln | Wax tablets | `UI_OBJ_WACHSTAFELN` | UI-Form beibehalten. |
| Bank | Bench | `UI_OBJ_BANK_MIT_WARTENDEN` | UI-Form beibehalten. |
| Staub | Dust | `UI_OBJ_STAUB` | UI-Form beibehalten. |
| Laufbahn | Running track | `UI_OBJ_LAUFBAHN` | UI-Form beibehalten. |
| Sandgrube | Sand pit | `UI_OBJ_SANDGRUBE` | UI-Form beibehalten. |
| Kampfrichterzelt | Judges' tent | `UI_OBJ_KAMPFRICHTERZELT` | UI-Form beibehalten. |
| Glockenturm | Bell tower | `UI_OBJ_GLOCKENTURM` | UI-Form beibehalten. |
| Startlinie | Starting line | `UI_OBJ_STARTLINIE` | UI-Form beibehalten. |
| Tintenfass | Inkwell | `UI_OBJ_TINTENFASS` | UI-Form beibehalten. |
| Meer | Sea | `UI_OBJ_MEER` | UI-Form beibehalten. |
| Fischernetze | Fishing nets | `UI_OBJ_FISCHERNETZE` | UI-Form beibehalten. |
| Amphoren | Amphorae | `UI_OBJ_AMPHOREN_AM_KAI` | UI-Form beibehalten. |
| Waage | Scales | `UI_OBJ_WAAGE` | UI-Form beibehalten. |
| Messbecher | Measuring cup | `UI_OBJ_MESSBECHER` | UI-Form beibehalten. |
| Essigkrug | Vinegar jug | `UI_OBJ_ESSIGKRUG` | UI-Form beibehalten. |
| Badewanne | Bathtub | `UI_OBJ_BADEWANNE` | UI-Form beibehalten. |
| Wasserorgel | Water organ | `UI_OBJ_WASSERORGEL` | UI-Form beibehalten. |
| Modell | Model | `UI_OBJ_MODELL_SCHIEFER_TURM` | UI-Form beibehalten. |
| Sockel | Plinth | `UI_OBJ_SOCKEL` | UI-Form beibehalten. |
| Brombeeren | Brambles | `UI_OBJ_BROMBEEREN` | UI-Form beibehalten. |
| Alte Grabsteine | Old gravestones | `UI_OBJ_ALTE_GRABSTEINE` | UI-Form beibehalten. |
| Zypressen | Cypresses | `UI_OBJ_ZYPRESSEN` | UI-Form beibehalten. |
| Zikaden | Cicadas | `UI_OBJ_ZIKADEN` | UI-Form beibehalten. |
| Fährmann | Ferryman | `UI_OBJ_FAEHRMANN` | UI-Form beibehalten. |
| Sobek | Sobek | `UI_OBJ_SOBEK` | UI-Form beibehalten. |
| Steinmetz | Stonemason | `UI_OBJ_STEINMETZ` | UI-Form beibehalten. |
| Hermes | Hermes | `UI_OBJ_HERMES` | UI-Form beibehalten. |
| Ramses | Ramses | `UI_OBJ_RAMSES` | UI-Form beibehalten. |
| Hofkater | Court cat | `UI_OBJ_HOFKATER` | UI-Form beibehalten. |
| Schreiber | Scribe | `UI_OBJ_SCHREIBER` | UI-Form beibehalten. |
| Fächerwedler | Fanners | `UI_OBJ_FAECHERWEDLER` | UI-Form beibehalten. |
| Nebet | Nebet | `UI_OBJ_NEBET` | UI-Form beibehalten. |
| Archimedes | Archimedes | `UI_OBJ_ARCHIMEDES` | UI-Form beibehalten. |
| Hieron | Hiero | `UI_OBJ_HIERON` | UI-Form beibehalten. |
| Cicero | Cicero | `UI_OBJ_CICERO` | UI-Form beibehalten. |
| Tiro | Tiro | `UI_OBJ_TIRO` | UI-Form beibehalten. |
| Grieche | Greek | `UI_OBJ_GRIECHE` | UI-Form beibehalten. |
| Tourist | Tourist | `UI_OBJ_TOURIST` | UI-Form beibehalten. |
| Philosoph | Philosopher | `UI_OBJ_PHILOSOPH` | UI-Form beibehalten. |
| Brian | Brian | `UI_OBJ_BRIAN` | UI-Form beibehalten. |
| Straßenmusiker | Street musician | `UI_OBJ_STRASSENMUSIKER`, `UI_OBJ_STRASSENMUSIKER_W3` | UI-Form beibehalten. |
| Leonidas | Leonidas | `UI_OBJ_LEONIDAS` | UI-Form beibehalten. |
| Schildkröte | Tortoise | `UI_OBJ_SCHILDKROETE` | UI-Form beibehalten. |
| Zeremonienmeister | Master of ceremonies | `UI_OBJ_ZEREMONIENMEISTER` | UI-Form beibehalten. |
| Ägypter | Egyptians | `UI_OBJ_AEGYPTER` | UI-Form beibehalten. |
| Handy | Phone | `UI_OBJ_HANDY` | UI-Form beibehalten. |
| Kaugummi | Chewing gum | `UI_OBJ_KAUGUMMI` | UI-Form beibehalten. |
| Kugelschreiber | Ballpoint pen | `UI_OBJ_KUGELSCHREIBER` | UI-Form beibehalten. |
| Fladen | Flatbread | `UI_OBJ_FLADEN` | UI-Form beibehalten. |
| Olivenöl | Olive oil | `UI_OBJ_OLIVENOEL` | UI-Form beibehalten. |
| Krone | Crown | `UI_OBJ_KRONE` | UI-Form beibehalten. |
| Goldbarren | Gold bar | `UI_OBJ_GOLDBARREN` | UI-Form beibehalten. |
| Entwurf | Design | `UI_OBJ_ENTWURF` | UI-Form beibehalten. |
| Grabstein | Gravestone | `UI_OBJ_GRABSTEIN` | UI-Form beibehalten. |
| Rundschreiben | Circular | `UI_OBJ_RUNDSCHREIBEN` | UI-Form beibehalten. |
| Empfehlungsschreiben | Letter of recommendation | `UI_OBJ_EMPFEHLUNGSSCHREIBEN` | UI-Form beibehalten. |
| Startpass | Entry pass | `UI_OBJ_STARTPASS` | UI-Form beibehalten. |
| Geflügelte Sandalen | Winged sandals | `UI_OBJ_SANDALEN` | UI-Form beibehalten. |
| Geflügelte Sandale | Winged sandal | `UI_OBJ_SANDALE` | UI-Form beibehalten. |
| Feigensetzling | Fig sapling | `UI_OBJ_FEIGENSETZLING` | UI-Form beibehalten. |
| Feigen | Figs | `UI_OBJ_FEIGEN` | UI-Form beibehalten. |
| Schallplatte | Record | `UI_OBJ_SCHALLPLATTE` | UI-Form beibehalten. |
| Wurfscheibe | Flying disc | `UI_OBJ_WURFSCHEIBE` | UI-Form beibehalten. |
| Diskus | Discus | `UI_OBJ_DISKUS` | UI-Form beibehalten. |
| Schriftrolle | Scroll | `UI_OBJ_SCHRIFTROLLE` | UI-Form beibehalten. |
| Olivenkranz | Olive wreath | `UI_OBJ_OLIVENKRANZ` | UI-Form beibehalten. |
| Opas Papyrus | Grandpa's papyrus | `UI_OBJ_OPAS_PAPYRUS` | UI-Form beibehalten. |
| Himmel | Sky | `UI_OBJ_HIMMEL` | UI-Form beibehalten. |
| Lautsprecher | Speaker | `UI_OBJ_LAUTSPRECHER` | UI-Form beibehalten. |
| Ofen | Oven | `UI_OBJ_OFEN` | UI-Form beibehalten. |
| Sonne | Sun | `UI_OBJ_SONNE` | UI-Form beibehalten. |
| Die Tür | The Door | `UI_OBJ_TUER` | UI-Form beibehalten. |
| Testbild | Test card | `UI_RAUM_TESTBILD` | UI-Form beibehalten. |
| Hebel | Lever | `UI_OBJ_HEBEL` | UI-Form beibehalten. |
| Kamera | Camera | `UI_OBJ_KAMERA` | UI-Form beibehalten. |
| Publikum | Audience | `UI_OBJ_PUBLIKUM` | UI-Form beibehalten. |
| Kuchen | Cake | `UI_OBJ_KUCHEN` | UI-Form beibehalten. |
| Maschine | Machine | `UI_OBJ_MASCHINE` | UI-Form beibehalten. |
| Schwurbelstein | Waffleton | `UI_WELTNAME_WELT_1` | UI-Form beibehalten. |

#### Längenregister

27 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `W2_NIL_MAX_0250` | DE „Ich würde gern mitfahren.“<br>EN “I'd like a ride.” | 25 / 16 | -36 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_NIL_PIX_0700_2` | DE „Das hält nur aus Sturheit, und davon verstehe ich etwas.“<br>EN “That only holds up out of stubbornness, and I know a thing or two about that.” | 56 / 77 | +37,5 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W2_NIL_HER_0990` | DE „Eben!“<br>EN “Exactly!” | 5 / 8 | +60 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_HAFS_PIX_0020_2` | DE „Früher kam nachts ein Testbild, und dann war Ruhe.“<br>EN “In the old days a test card came on at night, and then there was peace.” | 50 / 71 | +42 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W2_HAFS_PIX_0050` | DE „Ein Tintenfisch. Frittiert ist er ein Gedicht, roh ist er eine Beleidigung.“<br>EN “A squid. Fried it is a poem, raw it is an insult.” | 75 / 49 | -34,7 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `W2_HIER_MAX_0080` | DE „Liest du ihm alles vor?“<br>EN “Do you read him everything out loud?” | 23 / 36 | +56,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_DUEL_SOB_0200` | DE „(glückliches Schnauben)“<br>EN “(happy snort)” | 23 / 13 | -43,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_KUCH_NEB_0280` | DE „Nie alle?“<br>EN “Never runs out?” | 9 / 15 | +66,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_KUCH_PIX_0420` | DE „Ich bekomme nichts davon ab? Nicht einmal einen Krümel? Ich habe es erfunden.“<br>EN “I get none of it? Not even a crumb? I invented it.” | 77 / 50 | -35,1 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W2_SPHX_MAX_0650` | DE „Und was soll das heißen?“<br>EN “And what's that supposed to mean?” | 24 / 33 | +37,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_WERK_MAX_0350` | DE „Was ist mit der Krone?“<br>EN “What's the matter with the crown?” | 22 / 33 | +50 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_WERK_MAX_0570` | DE „Was für ein Gedanke?“<br>EN “What thought?” | 20 / 13 | -35 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_TRAI_MAX_0020` | DE „Ich … fliege.“<br>EN “I … fly.” | 13 / 8 | -38,5 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `W2_BUER_BE1_0140` | DE „Bürgerschein.“<br>EN “Citizen's certificate.” | 13 / 22 | +69,2 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_BUER_BE2_0320` | DE „Die Bank ist frei. Ab übermorgen.“<br>EN “The bench is free. From the day after tomorrow.” | 33 / 47 | +42,4 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_AGOR_MAX_0300` | DE „Und wo suchst du das Grab?“<br>EN “And where are you looking for the grave?” | 26 / 40 | +53,8 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_AGOR_GRI_0410_2` | DE „Aber sonst? Was haben wir von denen, außer Kalender, Fußbodenheizung, Beton und Post?“<br>EN “But apart from that? What do we get from them, apart from the calendar, underfloor heating, concrete and the post?” | 85 / 114 | +34,1 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W2_SAND_PIX_0270_2` | DE „Ich habe sogar gesehen, wie du sie gelesen hast. Du hast dabei die Lippen bewegt.“<br>EN “I even watched you read it. You moved your lips.” | 81 / 48 | -40,7 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W2_STAD_MAX_0220` | DE „Bis zum Wettkampf.“<br>EN “See you at the competition.” | 18 / 27 | +50 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_GRAB_MAX_0137_2` | DE „Mehr Name braucht Archimedes nicht.“<br>EN “Archimedes doesn't need more of a name than that.” | 35 / 49 | +40 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W2_FINA_LEO_0050` | DE „MEIN EINTOPF!“<br>EN “MY STEW!” | 13 / 8 | -38,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_FINA_MAX_0060` | DE „Mitten im Kranz. Mit Beilage.“<br>EN “Dead centre of the wreath. With a side dish.” | 29 / 44 | +51,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_RING_CIC_0160` | DE „Ich …“<br>EN “I …” | 5 / 3 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_PARA_PIX_0140_2` | DE „Frag irgendeinen Gott. Oder frag einfach mich, das geht schneller.“<br>EN “Ask any god. Or just ask me, it is quicker.” | 66 / 43 | -34,8 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W2_INV_PIX_0120_2` | DE „Und ich muss sagen, sie funktioniert besser als die meisten, die ich kenne.“<br>EN “And I must say it works better than most I know.” | 75 / 48 | -36 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W2_ZURU_PIX_0080_2` | DE „Ich nenne das einen Gleichstand.“<br>EN “I call that a draw.” | 32 / 19 | -40,6 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W2_HINT_PIX_9995_2` | DE „Ich brauche nur ein Nickerchen länger.“<br>EN “I just need one more nap.” | 38 / 25 | -34,2 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `W2_NIL_PIX_0020` | Pixel | Ich bin auf dem Kopf gelandet, und zwar auf deinem. Ich danke dir, er war weicher, als ich befürchtet hatte. | I landed on a head, and it was yours. Thank you, it was softer than I had feared. |
| `W2_NIL_PIX_0060_2` | Pixel | Blut ist dicker als Dosenlake, wie meine Großmutter zu sagen pflegte. Sie hat übrigens nie Dosenlake getrunken. | Blood is thicker than brine, as my grandmother used to say. She never drank brine, incidentally. |
| `W2_NIL_MAX_0105` | Max | Die Ziege hat angefangen. Das sag ich jedem, der fragt. | The goat started it. That's what I tell anyone who asks. |
| `W2_NIL_MAX_0210` | Max | Eine Fähre aus Holz, gezogen von einem Krokodil. Die Sicherheitseinweisung lass ich mir lieber gar nicht erst erklären. | A ferry made of wood, pulled by a crocodile. I'd rather not have the safety briefing explained to me. |
| `W2_NIL_MAX_0220` | Max | Ein alter Mann mit einer Stange und einer offenen Hand. Die Hand hält er so, wie andere ein Kartenlesegerät hinhalten. | An old man with a pole and an open hand. He holds the hand the way other people hold out a card reader. |
| `W2_NIL_PIX_0225` | Pixel | Früher hat man dem Fährmann eine Münze unter die Zunge gelegt, und zwar meistens, wenn man tot war. | In the old days you put a coin under the ferryman's tongue, usually when you were dead. |
| `W2_NIL_FAE_0280` | Fährmann | Der Fluss nimmt keine Kaugummis. Der Fluss nimmt Münzen, seit viertausend Jahren, und zwar ohne Preiserhöhung. | The river doesn't take chewing gum. The river takes coins, for four thousand years now, and without a price rise. |
| `W2_NIL_FAE_0300` | Fährmann | Flussabwärts nach Olympia und dann bis Syrakus, flussaufwärts wieder zurück. Dazwischen liegen Jahre, und das meine ich wörtlich. | Downstream to Olympia and on to Syracuse, upstream back again. In between lie years, and I mean that literally. |
| `W2_NIL_PIX_0390` | Pixel | Das Krokodil hat sich vor mir verneigt. Vor mir. | The crocodile bowed to me. To me. |
| `W2_NIL_PIX_0390_2` | Pixel | In diesem Land hat man endlich den Geschmack, den ich anderswo so schmerzlich vermisse. | This country finally has the taste I so painfully miss elsewhere. |
| `W2_NIL_MAX_0480` | Max | Das Handy als Pfand? Das ist mein letzter Beweis, dass es mich gibt. | The phone as a deposit? That's my last proof that I exist. |
| `W2_NIL_FAE_0490` | Fährmann | Eine leere Dose. Die glänzt zwar wie Silber, ist aber keins. Ich bin alt, Junge, aber nicht blind. | An empty tin. It shines like silver, but it isn't. I'm old, boy, not blind. |
| `W2_NIL_MAX_0610` | Max | Jemand ist hier mit der Hand durchs Korn gelaufen, und zwar sehr bedeutungsvoll. | Someone has walked through the wheat here with their hand out, and very meaningfully. |
| `W2_NIL_MAX_0630` | Max | Eine Sanduhr, so groß wie ich. Der Sand läuft mal nach oben, mal nach unten, je nachdem, wohin die Fähre gerade fährt. | An hourglass as big as me. The sand runs up sometimes and down sometimes, depending on which way the ferry is going. |
| `W2_NIL_PIX_0660_2` | Pixel | Und ganz oben: „Bitte das Krokodil nicht füttern. Es frisst trotzdem.“ Ich lese das als Drohung. An mich. | And right at the top: "Please don't feed the crocodile. It eats anyway." I read that as a threat. Aimed at me. |
| `W2_NIL_PIX_1070` | Pixel | Ich sitze seit zwei Welten Modell, und zwar ohne jede Gage. | I have been modelling for two worlds now, and without any fee. |
| `W2_NIL_STM_0810` | Steinmetz | Hier bei mir: ewig. Auf der Fähre kommt's drauf an, wie weit du fährst, weil Stein mit der Zeit reist. Steht auf der Tafel. | Here with me: forever. On the ferry it depends how far you go, because stone travels with time. It's on the board. |
| `W2_NIL_MAX_0820` | Max | Ich geh dann mal. | I'll be off, then. |
| `W2_NIL_HER_0970` | Hermes | Ich muss weiter, Termine! Und falls ihr nach Olympia wollt: Euer Startpass ist in einem anderen Büro. | I have to go, appointments! And if you want to go to Olympia: your entry pass is in another office. |
| `W2_NIL_HER_0975` | Hermes | Ich muss weiter, Termine! Und euer Startpass … ach, den habt ihr schon. Dann vergesst, was ich nicht gesagt habe. | Got to go, appointments! And your starting pass... oh, you've already got it. Then forget what I didn't say. |
| `W2_FAHR_FAE_0040` | Fährmann | Hundertzwölf Jahre bis Olympia. Für euch zwei sind es zwei Minuten. Die Rechnung macht der Fluss, nicht ich. | A hundred and twelve years to Olympia. For you two it's two minutes. The river does the maths, not me. |
| `W2_FAHR_FAE_0045` | Fährmann | Hundertzwölf Jahre bis Olympia, aber da halten wir nicht. | A hundred and twelve years to Olympia, but we're not stopping there. |
| `W2_FAHR_PIX_0070` | Pixel | Ich hasse Zeitreisen, das habe ich deinem Großvater bereits mitgeteilt. | I hate time travel, I have already informed your grandfather of this. |
| `W2_FAHR_PIX_0070_2` | Pixel | Zeitreisen auf dem Wasser hasse ich noch mehr, weil Wasser grundsätzlich nass ist. | I hate time travel on water even more, because water is fundamentally wet. |
| `W2_FAHR_PIX_0070_3` | Pixel | Und Zeitreisen auf dem Wasser mit Krokodil hasse ich am allermeisten. Glaube ich. Er sieht mich so ergeben an. | And I hate time travel on water with a crocodile most of all. I think. He looks at me so devotedly. |
| `W2_FAHR_PIX_0100` | Pixel | Jetzt ist es Wein. Noch ein Stück weiter, und es wird zu etwas, womit man Salat beleidigt. | Now it is wine. A little further and it becomes something you insult a salad with. |
| `W2_FAHR_MAX_0150` | Max | Der Setzling wächst. Ich kann zugucken. Das ist die erste Pflanze, die bei mir überlebt. | The sapling is growing. I can watch it. That's the first plant that's ever survived me. |
| `W2_FAHR_PIX_0160_2` | Pixel | Diese Antike kennt kein Maß, und das sage ich als jemand, der sich gern etwas gönnt. | This antiquity knows no moderation, and I say that as someone who likes to treat himself. |
| `W2_FAHR_PIX_0180` | Pixel | Ein Feigenkern. Das ist der kleinste Garten, den ich je gesehen habe. | A fig seed. That is the smallest garden I have ever seen. |
| `W2_FAHR_MAX_0210` | Max | Risse, Moos und ein kleiner Käfer. In zwei Minuten sind auf dem Stein hundert Jahre Geschichte passiert. | Cracks, moss and a little beetle. In two minutes, a hundred years of history have happened to the stone. |
| `W2_FAHR_PIX_0260` | Pixel | Die Dose altert nicht, selbstverständlich nicht. Sie ist zeitlos, genau wie ich. | The tin does not age, of course not. It is timeless, just like me. |
| `W2_STOL_PIX_0015_2` | Pixel | Das ist kein Idyll. Das ist eine Ausstellung von Dingen, die mir verwehrt bleiben. | This is no idyll. It is an exhibition of things I am denied. |
| `W2_STOL_MAX_0020` | Max | Ein Fischerboot ohne Fischer. Der ist, wie alle hier, im Stadion. Die Fische haben heute wohl frei. | A fishing boat without a fisherman. He's at the stadium, like everyone here. The fish must have the day off. |
| `W2_STOL_PIX_0030_2` | Pixel | Ich hatte mir von Olympia mehr erwartet. Ich hatte mir, um genau zu sein, Sardinen erwartet. | I had expected more of Olympia. I had, to be precise, expected sardines. |
| `W2_STOL_MAX_0055` | Max | Ich hab Wort für Wort verglichen. Alles gleich, bis auf einen Kaffeefleck und eine Kritzelei darunter: „Hermes war hier. | I compared it word for word. All the same, except for a coffee stain and a scribble underneath: "Hermes was here. |
| `W2_HAFS_MAX_0010` | Max | Ein Hafen, dahinter das Meer, und dahinter kommt einfach gar nichts mehr. Hier hört die Zeit auf. | A harbour, the sea behind it, and behind that just nothing at all. This is where time stops. |
| `W2_HAFS_PIX_0020_2` | Pixel | Früher kam nachts ein Testbild, und dann war Ruhe. | In the old days a test card came on at night, and then there was peace. |
| `W2_HAFS_MAX_0030` | Max | Fischernetze. Da drin zappelt etwas mit Armen, und zwar mit eindeutig zu vielen Armen. | Fishing nets. Something with arms is wriggling in there, and definitely with too many arms. |
| `W2_HAFS_MAX_0040` | Max | Ein Tintenfisch, klein und nass. Er guckt, als wüsste er, was ich vorhabe. Keine Sorge, ich leih mir nur Tinte. | A squid, small and wet. It looks as if it knows what I'm planning. Don't worry, I'm only borrowing ink. |
| `W2_HAFS_PIX_0065_2` | Pixel | Ich sage nur: Möglichkeiten. Ich sage nicht, dass ich sie schon alle ausprobiert habe. | I am just saying: possibilities. I am not saying I have already tried them all. |
| `W2_HAFS_MAX_0085` | Max | „Endstation, bitte alle aussteigen.“ Ich sag das gerade in Gedanken mit Bahnhofsstimme. | "Last stop, all change, please." I'm saying it in my head in a station announcer's voice. |
| `W2_HAFS_PIX_0090` | Pixel | Möwen. Sie schreien, als hätte man ihnen das Mittagessen weggenommen. | Gulls. They scream as if someone had taken their lunch away. |
| `W2_THRO_MAX_0010` | Max | Ein Thron, drei Stufen und ein Mann mit zwei Zeptern. Der kann sich nicht mal entscheiden, welche Hand er benutzt. | A throne, three steps and a man with two sceptres. He can't even decide which hand to use. |
| `W2_THRO_RAM_0020` | Ramses | Wer ist das? Ein Besucher? Oder ein Bittsteller? Oder … etwa beides? Oh nein. Das ist zu viel. | Who is that? A visitor? Or a petitioner? Or … could it be both? Oh no. That's too much. |
| `W2_THRO_MAX_0060` | Max | Ein Pharao, der nur Bilder liest, und ein Kater, der Eintritt verlangt. Das wird ein langer Nachmittag. | A pharaoh who only reads pictures and a cat who charges admission. This is going to be a long afternoon. |
| `W2_THRO_RAM_0055` | Ramses | Deine Botschaft hat mich erreicht. Laut, mit Betonung. Erst der Kater, dann ich. Oder doch umgekehrt? Nein. Erst der Kater. | Your message has reached me. Loudly, with feeling. First the cat, then me. Or the other way round? No. First the cat. |
| `W2_THRO_MAX_0110` | Max | Ein Thron mit Stufen, Gold und Schnitzereien. Er sieht aus wie ein Gaming-Stuhl für jemanden, der nie zum Spielen kommt. | A throne with steps, gold and carvings. It looks like a gaming chair for someone who never gets to play. |
| `W2_THRO_MAX_0120` | Max | Ramses der Unentschlossene. Er guckt, als hätte man ihm gerade eine zweite Frage gestellt. | Ramses the Undecided. He looks as if someone just asked him a second question. |
| `W2_THRO_PIX_0125_2` | Pixel | Ich hätte beide vom Tisch geschoben. Problem gelöst, und zwar mit Eleganz. | I would have pushed both off the table. Problem solved, and with elegance. |
| `W2_THRO_MAX_0130` | Max | Eine sandfarbene Katze mit Ohrring. Sie guckt auf mich herab, obwohl sie unter mir sitzt. Das ist echtes Talent. | A sand-coloured cat with an earring. It looks down on me even though it's sitting below me. That's real talent. |
| `W2_THRO_MAX_0150` | Max | Ein Mann mit einem Federfächer, so groß wie ein Surfbrett. Er schwitzt mehr, als er wedelt. | A man with a feather fan as big as a surfboard. He sweats more than he fans. |
| `W2_THRO_MAX_0170` | Max | Ein Pult, eine Tontafel und ein paar Binsenstifte. Das ist hier wohl das Sekretariat. | A desk, a clay tablet and a few reed pens. This must be the office. |
| `W2_THRO_MAX_0180` | Max | Ein Schreiber mit einem Stift hinterm Ohr. Er sieht aus, als hätte er seit zehn Jahren dieselbe Nachricht offen. | A scribe with a pen behind his ear. He looks like he's had the same message open for ten years. |
| `W2_THRO_PIX_0220_3` | Pixel | Ich tue es trotzdem, weil ich in Worten sehr gut bin. | I am doing it anyway, because I am very good with words. |
| `W2_THRO_MAX_0280` | Max | Erst, wer handelt. Dann, wem er dient. Dann, wen er bittet. Zuletzt die Tat als Körperteil: Ohr für Gehör, Mund für Brot, Hand für Gold. | First, who acts. Then, whom he serves. Then, whom he asks. Last, the deed as a body part: ear for a hearing, mouth for bread, hand for gold. |
| `W2_THRO_MAX_0300` | Max | Eine hohe Tür. Dahinter klappert es, und es riecht nach Zwiebeln. Das ist die Küche. | A tall door. Something's clattering behind it and it smells of onions. That's the kitchen. |
| `W2_THRO_MAX_0320` | Max | Ein goldener Teller neben dem Thron, leer. Das ist quasi ein Napf für Götter. | A golden plate next to the throne, empty. Basically a bowl for gods. |
| `W2_THRO_PIX_0325` | Pixel | Ein goldener Napf, und er ist leer. Das ist eine Einladung. | A golden bowl, and it is empty. That is an invitation. |
| `W2_THRO_RAM_0340` | Ramses | Der Teller? Nimm ihn. Oder nicht. Nein, nimm ihn. Oder … ach, er ist schon weg. Gut. Dann ist das entschieden. | The plate? Take it. Or don't. No, take it. Or … oh, it's already gone. Good. Then that's decided. |
| `W2_THRO_MAX_0350` | Max | Fackeln und Sonnenstrahlen gleichzeitig. Bei uns heißt das Stimmungsbeleuchtung und kostet extra. | Torches and sunbeams at once. Back home that's called mood lighting and costs extra. |
| `W2_HIER_MAX_0030` | Max | Eine Tafel mit Kacheln: Auge, Vogel, Krokodil, Brot, Katze, Sonne und so weiter. Das ist im Grunde ein Emoji-Menü aus Stein. | A board with tiles: eye, bird, crocodile, bread, cat, sun and so on. It's basically an emoji menu made of stone. |
| `W2_HIER_SCH_0110` | Schmied | Überleg schnell. Der Pharao überlegt nämlich auch, und zwar seit elf Jahren. | Think fast. The pharaoh's thinking too, you see, and has been for eleven years. |
| `W2_HIER_SCH_0126` | Schmied | Die Reihenfolge stimmt schon mal. Nur der Inhalt nicht. Überleg noch mal, wer hier wem dient. | Well, the order's right. Just not the content. Think again about who serves whom here. |
| `W2_HIER_SCH_0140` | Schmied | „Mann, Diener der Katze, bittet den Pharao um Gold.“ Um Gold? Das ist mutig. Falsch, aber mutig. | "Man, servant of the cat, asks the pharaoh for gold." For gold? That's brave. Wrong, but brave. |
| `W2_HIER_SCH_0150` | Schmied | „Mann, Diener des Pharaos, bittet die Katze um Gehör.“ Das ist falsch herum. Aber der Kater nickt. | "Man, servant of the pharaoh, asks the cat for a hearing." That's the wrong way round. But the cat is nodding. |
| `W2_HIER_SCH_0180` | Schmied | Ein Käfer. Ich hab Käfer gesagt. Ich hab ausdrücklich gesagt: keine Käfer. | A beetle. I said beetles. I said quite explicitly: no beetles. |
| `W2_HIER_MAX_0250` | Max | Mann, Katze, Pharao, Ohr: „Diener der Katze bittet den Pharao um Gehör.“ Das stimmt sogar. Leider. | Man, cat, pharaoh, ear: "Servant of the cat asks the pharaoh for a hearing." That's actually true. Sadly. |
| `W2_DUEL_PIX_0060` | Pixel | Ich bin ein Gott, du Sofakissenbewohner. Das Krokodil hat sich vor mir verneigt, der Fährmann hat sich verneigt, | I am a god, you sofa-cushion dweller. The crocodile bowed to me, the ferryman bowed, |
| `W2_DUEL_HOF_0070` | Hofkater | Ein Gott hat eine Opfergabe, ein Gefolge und ein Wunder. Ich habe eine Opfergabe und ein Gefolge. Du hast einen Jungen mit Sand im Schuh. | A god has an offering, a following and a miracle. I have an offering and a following. You have a boy with sand in his shoe. |
| `W2_DUEL_MAX_0110` | Max | Eine Schale mit Datteln vor dem Kissen. Das ist seine Opfergabe, von der Küche gespendet, wahrscheinlich nicht ganz freiwillig. | A bowl of dates in front of the cushion. That's his offering, donated by the kitchen, probably not entirely voluntarily. |
| `W2_DUEL_PIX_0115` | Pixel | Datteln. Für ihn. Von der Küche. | Dates. For him. From the kitchen. |
| `W2_DUEL_MAX_0120` | Max | Ein schwitzender Mann mit Federfächer. Das ist sein Gefolge. Kleines Gefolge, wenig Begeisterung. | A sweating man with a feather fan. That's his entourage. Small entourage, little enthusiasm. |
| `W2_DUEL_MAX_0130` | Max | Hier, bitte schön. Eine Dose, silbern, glänzend und leer. Unsere Opfergabe. | Here you go. A tin, silver, shiny and empty. Our offering. |
| `W2_DUEL_PIX_0160` | Pixel | Der Gott behält seine Opfergabe selbstverständlich. Das ist ein göttliches Vorrecht, und ich nehme es sehr ernst. | The god naturally keeps his offering. That is a divine privilege, and I take it very seriously. |
| `W2_DUEL_HOF_0180` | Hofkater | Ein Krokodil. Als Gefolge. Das ist … das ist unfair. Das ist einfach nur unfair. | A crocodile. As a following. That's … that's unfair. That's just plain unfair. |
| `W2_DUEL_HOF_0240` | Hofkater | Eine kleine Sonne. Rosa. Sie schwebt. Ich … ich habe keine Sonne. | A little sun. Pink. It floats. I … I don't have a sun. |
| `W2_DUEL_RAM_0270` | Ramses | Ein Wunder! Oder ein Unfall! Oder … nein. Ein Wunder. Ich habe mich entschieden. Fast. | A miracle! Or an accident! Or … no. A miracle. I've decided. Almost. |
| `W2_DUEL_PIX_0300_2` | Pixel | Es ist nicht durchgelegen. Es ist perfekt, es hat genau die richtige Kuhle, und es ist meins. | It is not worn out. It is perfect, it has exactly the right hollow, and it is mine. |
| `W2_DUEL_PIX_0300_3` | Pixel | Ich bin ein Gott. Götter liegen nicht durch. Sie liegen ein. | I am a god. Gods do not wear things out. They wear them in. |
| `W2_DUEL_PIX_0320` | Pixel | Ich möchte etwas festhalten: Ab heute kein Dosenfutter mehr. Götter essen frisch. | I wish to put something on record: from today, no more tinned food. Gods eat fresh. |
| `W2_DUEL_PIX_0320_2` | Pixel | Mit einer Ausnahme, und zwar Thunfisch. Thunfisch ist immer eine Ausnahme. | With one exception, namely tuna. Tuna is always an exception. |
| `W2_DUEL_PIX_0320_3` | Pixel | Das ist kein Widerspruch. Das ist Theologie. | That is not a contradiction. That is theology. |
| `W2_DUEL_MAX_0340` | Max | Ein Handy ist hier kein Wunder, sondern ein Zauberstein mit drei Prozent. Das zählt noch nicht mal als Taschenlampe. Noch nicht. | A phone isn't a miracle here, it's a magic stone with three percent. That doesn't even count as a torch. Not yet. |
| `W2_DUEL_MAX_0360` | Max | Pixel auf den Hofkater werfen? Dann gibt's Fell, und zwar überall. Lieber erst reden lassen. | Throw Pixel at the court cat? Then there'll be fur, everywhere. Better let them talk first. |
| `W2_AUDI_RAM_0010` | Ramses | Der Diener der Katze. Und die Katze. Tretet näher. Oder bleibt stehen. Nein, näher. Ja. Genau da. | The servant of the cat. And the cat. Come closer. Or stay where you are. No, closer. Yes. Right there. |
| `W2_AUDI_RAM_0070` | Ramses | Du gewinnst für Ägypten, mein Volk jubelt, und ich gebe dir den Sack. Vielleicht. Nein. Ganz sicher. Vermutlich. | You win for Egypt, my people cheer, and I give you the sack. Perhaps. No. Definitely. Probably. |
| `W2_AUDI_PIX_0090` | Pixel | Er hat noch nie etwas gewonnen, Punkt. | He has never won anything, full stop. |
| `W2_AUDI_RAM_0100` | Ramses | Die Spiele beginnen, sobald du einen Startpass hast. Den gibt es in Olympia, im Büro. Glaube ich. Oder doch nicht. Ich weiß es nicht. | The games begin once you have an entry pass. You get it in Olympia, at the office. I think. Or not. I don't know. |
| `W2_AUDI_RAM_0220` | Ramses | Man hat mir zwei Namen vorgeschlagen: der Große und der Weise. Ich überlege noch, seit elf Jahren. Inzwischen heiße ich eben so. | They suggested two names to me: the Great and the Wise. I've been thinking about it for eleven years now. By now, that's simply my name. |
| `W2_AUDI_RAM_0370` | Ramses | Der Große. Oder der Weise. Siehst du? Jetzt geht es schon wieder los. | The Great. Or the Wise. You see? Now it's starting all over again. |
| `W2_AUDI_PIX_0250_2` | Pixel | Also in deinem. Also in meinem, das du für mich führst. | Well, in yours. Well, in mine, which you keep for me. |
| `W2_AUDI_RAM_0270` | Ramses | Lauf, Sprung, Speer, Diskus, Ringen, an zwei Tagen. Ich reise an, mit Hofstaat, mit Wedlern, mit allem. Ich habe mich entschieden. Oder? Ja. | Running, jumping, javelin, discus, wrestling, two days. I shall come, with court, fanners, everything. I have decided. Haven't I? Yes. |
| `W2_AUDI_MAX_0280` | Max | Kannst du mich wenigstens irgendwie unterstützen? | Can you at least support me somehow? |
| `W2_AUDI_RAM_0290` | Ramses | Ich kann großzügig werten. Wenn es schlecht läuft, sehr schlecht, zweimal schlecht, dann sage ich: Das war gut genug. | I can mark generously. If it goes badly, very badly, badly twice, then I'll say: that was good enough. |
| `W2_AUDI_RAM_0310` | Ramses | Es will Brot und Spiele. Brot habe ich. Aber Spiele? Welche denn? Brettspiele? Wettspiele? Siehst du, genau das ist das Problem. | They want bread and games. Bread I have. But games? Which ones? Board games? Contests? You see, that's exactly the problem. |
| `W2_AUDI_RAM_0430` | Ramses | Ein Spiel mit Brot am Rand … Schreib das auf. Nein, nicht aufschreiben. Doch. Später. | A game with bread on the side … Write that down. No, don't write it down. Yes. Later. |
| `W2_AUDI_MAX_0320` | Max | Ich geh dann mal trainieren. | I'll go and train, then. |
| `W2_AUDI_RAM_0330` | Ramses | Geh. Oder bleib. Geh. Ich meine es ernst. Vermutlich. | Go. Or stay. Go. I mean it. Probably. |
| `W2_AUDI_RAM_0350` | Ramses | Ein Kranz! Aus Oliven! Der Sieg! Sofort zur Parade. Nein, erst das Volk. Nein, erst … Zeremonienmeister! | A wreath! Of olives! Victory! Straight to the parade. No, the people first. No, first … Master of Ceremonies! |
| `W2_KUCH_PIX_0010` | Pixel | Brot. Zwiebeln. Datteln. Fett. Rauch. | Bread. Onions. Dates. Fat. Smoke. |
| `W2_KUCH_PIX_0050` | Pixel | Das Brot hat Kruste. Ich wiederhole, damit es auch bei dir ankommt: Kruste. | The bread has a crust. I repeat, so that it gets through to you: crust. |
| `W2_KUCH_PIX_0050_2` | Pixel | Merk dir das fürs Notizbuch. Und sobald es drinsteht, schreibst du es gleich noch einmal hin, und zwar größer. | Remember that for the notebook. And as soon as it is in there, you write it in again, and bigger. |
| `W2_KUCH_NEB_0070` | Nebet | Finger weg vom Öl! Das Öl ist für Köche, und du bist kein Koch. Du bist ein Junge mit Sand im Haar. | Hands off the oil! The oil is for cooks, and you're no cook. You're a boy with sand in his hair. |
| `W2_KUCH_PIX_0095` | Pixel | Knoblauch. Den rieche ich drei Räume weit, und zwar gegen den Wind. | Garlic. I can smell it three rooms away, against the wind. |
| `W2_KUCH_MAX_0100` | Max | Ein Krug Traubensaft. Noch kein Wein. Aber mit Geduld und ein paar Jahrhunderten wird das was. | A jug of grape juice. Not wine yet. But give it patience and a few centuries, and it'll get there. |
| `W2_KUCH_NEB_0170` | Nebet | Ein neues Gericht. Etwas, das es hier nicht gibt. Ich koche Fusionsküche: Ägypten trifft Griechenland trifft … irgendwas. | A new dish. Something we don't have here. I cook fusion: Egypt meets Greece meets … something. |
| `W2_KUCH_PIX_0540` | Pixel | Alles, was du mir nicht gibst. Das ist die ehrliche Antwort. | Everything you do not give me. That is the honest answer. |
| `W2_KUCH_NEB_0290` | Nebet | Es wird nicht weniger. Es wird nicht weniger! Ich kaue seit einer Minute, und es wird einfach nicht weniger! | It's not getting smaller. It's not getting smaller! I've been chewing for a minute and it simply isn't getting smaller! |
| `W2_KUCH_NEB_0310` | Nebet | Ewiges Brot! Das ist Fusion! Das ist Zukunft! Hier, der ganze Krug, nimm ihn. Und jetzt geh, bevor ich es mir anders überlege. | Eternal bread! That's fusion! That's the future! Here, the whole jar, take it. And now go, before I change my mind. |
| `W2_KUCH_PIX_0320` | Pixel | Du willst also ein Rezept von mir. Gut. Hör zu, ich sage es nur dreimal. | So you want a recipe from me. Very well. Listen, I shall only say it three times. |
| `W2_KUCH_PIX_0320_2` | Pixel | Man nehme Brot. Darauf Datteln. Darauf Zwiebeln. | Take bread. On it, dates. On that, onions. |
| `W2_KUCH_PIX_0320_3` | Pixel | Dann in den Ofen damit, bis es knackt. Das nennt man Kruste, und Kruste nennt man Kunst. | Then into the oven until it crackles. That is called crust, and crust is called art. |
| `W2_KUCH_MAX_0340` | Max | Datteln, klebrig, süß und voller Kerne. Die Natur hat Süßigkeiten erfunden und vergessen, die Kerne rauszunehmen. | Dates, sticky, sweet and full of stones. Nature invented sweets and forgot to take the stones out. |
| `W2_KUCH_MAX_0350` | Max | Eine Zwiebel. Die einzige Zutat, die sich wehrt. | An onion. The only ingredient that fights back. |
| `W2_KUCH_PIX_0390_2` | Pixel | Es ist das schönste Geräusch der Welt, gleich nach dem Geräusch eines Dosenöffners. | It is the most beautiful sound in the world, right after the sound of a tin opener. |
| `W2_KUCH_MAX_0400` | Max | Hier, bitte. Ein Dattel-Zwiebel-Fladen nach einem Rezept vom Kater. | Here you go. A date-and-onion flatbread from a recipe by the cat. |
| `W2_KUCH_MAX_0450` | Max | Das Handy als Rezept? Da ist zwar eine Koch-App drauf, aber drei Prozent reichen höchstens für die Zutatenliste. | The phone as a recipe? There's a cooking app on it, but three percent is only enough for the ingredients list. |
| `W2_KUCH_MAX_0460` | Max | Den Traubensaft in den Ofen stellen? Dann hab ich heißen Traubensaft, und Opa nennt das Punsch. | Put the grape juice in the oven? Then I'd have hot grape juice, and Grandpa calls that punch. |
| `W2_KUCH_MAX_0470` | Max | Den rohen Fladen abgeben? Damit würde sie mich bewerfen, und zwar zu Recht. | Hand over the raw flatbread? She'd throw it at me, and rightly so. |
| `W2_SPHX_PIX_0020_2` | Pixel | Und ausgerechnet die falsche Hälfte ist fürs Denken zuständig, wenn du mich fragst. | And of all things, the wrong half is in charge of thinking, if you ask me. |
| `W2_SPHX_MAX_0050` | Max | Ein Notizblock mit einem einzigen Wort: „Rätsel“. Darunter ein Strich und darunter nichts. | A notepad with a single word: "Riddle". Under it a line, and under that nothing. |
| `W2_SPHX_MAX_0055` | Max | Ein Wort und ein Strich. Der Strich ist sehr gerade. Darauf ist sie stolz. | One word and a line. The line is very straight. She's proud of that. |
| `W2_SPHX_MAX_0075` | Max | Ich hab eine Bauchtasche, aber weder Hut noch Peitsche. Wenn die Kugel rollt, renn ich trotzdem, bloß deutlich uncooler. | I've got a bum bag, but no hat and no whip. If the ball rolls, I'll run anyway, just a lot less cool. |
| `W2_SPHX_PIX_0610` | Pixel | Ein Ding, das sie nicht kennt. Das ist dein Fachgebiet. | A thing she does not know. That is your specialist subject. |
| `W2_SPHX_MAX_0620` | Max | Danke. Glaub ich. | Thanks. I think. |
| `W2_SPHX_SPH_0200` | Sphinx | Der Mensch. Das ist meins. Das war meins. Jeder sagt das. Ein Tourist hat es neulich sogar auf mich draufgekritzelt. | Man. That's mine. That was mine. Everybody says that. A tourist even scribbled it onto me the other day. |
| `W2_SPHX_MAX_0230` | Max | Ich überleg mir was. | I'll think of something. |
| `W2_SPHX_SPH_0290` | Sphinx | Ein Kaugummi schreibt nicht. Er hätte auch nichts zu sagen. | A chewing gum doesn't write. It wouldn't have anything to say anyway. |
| `W2_SPHX_SPH_0300` | Sphinx | Ein Kaugummi klickt nicht. Er schmatzt. | A chewing gum doesn't click. It smacks. |
| `W2_SPHX_SPH_0320` | Sphinx | Ein Kugelschreiber klingelt nicht. | A ballpoint pen doesn't ring. |
| `W2_SPHX_SPH_0330` | Sphinx | Ein Kugelschreiber leuchtet nicht. Außer du hältst ihn in die Sonne, und das zählt nicht. | A ballpoint pen doesn't light up. Unless you hold it in the sun, and that doesn't count. |
| `W2_SPHX_SPH_0340` | Sphinx | Ein Kugelschreiber stirbt nicht bei drei Prozent. Er stirbt mitten im Wort, das weiß jeder Schreiber. | A ballpoint pen doesn't die at three percent. It dies in the middle of a word, every scribe knows that. |
| `W2_SPHX_SPH_0360` | Sphinx | Ein Kugelschreiber klebt nicht unter dem Tisch. Er liegt darunter. Immer. | A ballpoint pen doesn't stick under the table. It lies under it. Always. |
| `W2_SPHX_SPH_0370` | Sphinx | Aus einem Kugelschreiber macht man keine Sonne. Man malt höchstens eine damit, auf Papier. | You can't make a sun out of a ballpoint pen. At most you can draw one with it, on paper. |
| `W2_SPHX_SPH_0380` | Sphinx | Ein Handy wird alle. Du hast es selbst gesagt: drei Prozent. | A phone runs out. You said so yourself: three percent. |
| `W2_SPHX_SPH_0390` | Sphinx | Ein Handy klebt nicht unter dem Tisch. Es liegt auf dem Tisch, und alle starren drauf. | A phone doesn't stick under the table. It lies on the table, and everybody stares at it. |
| `W2_SPHX_SPH_0400` | Sphinx | Aus einem Handy macht man keine Sonne. Man macht die Sonne damit heller, und das ist etwas anderes. | You can't make a sun out of a phone. You make the sun brighter with it, and that's something else. |
| `W2_SPHX_SPH_0410` | Sphinx | Ein Handy schreibt nicht ohne Tintenfass, es schreibt ohne Hand. Das ist schlimmer. | A phone doesn't write without an inkwell, it writes without a hand. That's worse. |
| `W2_SPHX_PIX_0440` | Pixel | Sie hat recht. Das ist das Schlimmste daran. | She is right. That is the worst part. |
| `W2_SPHX_SPH_0450` | Sphinx | Es klingelt, es leuchtet, es stirbt bei drei Prozent. Ein Tier? Ein Stern? Ein kranker Stern? Ich … ich weiß es nicht. | It rings, it glows, it dies at three percent. An animal? A star? A sick star? I … I don't know. |
| `W2_SPHX_SPH_0460` | Sphinx | Es wird nie alle, es klebt, es wird eine Sonne. Brot? Harz? Ein klebriger Gott? Ich kenne es nicht. Ich kenne es nicht! | It never runs out, it sticks, it becomes a sun. Bread? Resin? A sticky god? I don't know it. I don't know it! |
| `W2_SPHX_SPH_0520` | Sphinx | Das gibt es nicht. Das gibt es noch nicht! Das ist … unfair. Das ist genial. Ich schreibe es auf. | That doesn't exist. That doesn't exist yet! That's … unfair. That's genius. I'm writing it down. |
| `W2_SPHX_PIX_0530` | Pixel | Sie hat eine Schreibblockade, und du hast sie mit einem Kugelschreiber gelöst. | She has writer's block, and you solved it with a ballpoint pen. |
| `W2_SPHX_PIX_0530_2` | Pixel | Ohne erkennbaren Verstand, wohlgemerkt. Es hat trotzdem funktioniert. | Without any discernible intelligence, mind you. It worked anyway. |
| `W2_SPHX_PIX_0532` | Pixel | Sie hat eine Schreibblockade, und du hast sie mit einem Telefon ohne Netz gelöst. | She has writer's block, and you solved it with a phone with no signal. |
| `W2_SPHX_PIX_0532_2` | Pixel | Ohne erkennbaren Verstand, wohlgemerkt. Es hat trotzdem funktioniert. | Without any discernible intelligence, mind you. It worked anyway. |
| `W2_SPHX_PIX_0534` | Pixel | Sie hat eine Schreibblockade, und du hast sie mit einem Kaugummi gelöst. | She has writer's block, and you solved it with chewing gum. |
| `W2_SPHX_PIX_0534_2` | Pixel | Ohne erkennbaren Verstand, wohlgemerkt. Es hat trotzdem funktioniert. | Without any discernible intelligence, mind you. It worked anyway. |
| `W2_SPHX_MAX_0570` | Max | Die Kugel anschubsen? Nee. Ich weiß, wie das endet, nämlich mit Rennen. | Give the ball a push? Nope. I know how that ends, namely with running. |
| `W2_WERK_MAX_0030` | Max | Ein alter Mann mit nassen Haaren und einem Zirkel. Er sieht aus, als hätte er drei Ideen gleichzeitig und keine davon zu Ende. | An old man with wet hair and a pair of compasses. He looks like he's having three ideas at once and finishing none of them. |
| `W2_WERK_MAX_0040` | Max | Ein König ohne Krone, mit verschränkten Armen. Das ist entweder Würde oder ziemlich schlechte Laune. | A king without a crown, arms folded. That's either dignity or a pretty bad mood. |
| `W2_WERK_MAX_0060` | Max | Ein Bronzespiegel, poliert wie ein Handydisplay. Er wirft die Sonne zurück, als wäre sie ihm völlig egal. | A bronze mirror, polished like a phone screen. It throws the sun back as if it couldn't care less. |
| `W2_WERK_MAX_0115` | Max | Die Striche am Becher sind ungleich. Archimedes hat ihn wohl im Kopf geeicht, und zwar beim Baden. | The lines on the cup are uneven. Archimedes must have calibrated it in his head, in the bath. |
| `W2_WERK_ARC_0200` | Archimedes | „Milchpreise in Syrakus auf Rekordhoch. Und: Ein Erfinder vergisst den Geburtstag seiner Frau, der Stadtrat ist entsetzt.“ | "Milk prices in Syracuse at a record high. And: an inventor forgets his wife's birthday, the city council is appalled." |
| `W2_WERK_MAX_0260` | Max | Das wird noch Probleme machen. | That's going to cause problems. |
| `W2_WERK_MAX_0270` | Max | Skizzen an der Wand: eine Kugel in einem Zylinder. Sehr sauber gezeichnet, fast schon ein Logo. | Sketches on the wall: a sphere in a cylinder. Very neatly drawn, almost a logo. |
| `W2_WERK_MAX_0275` | Max | Kugel im Zylinder. Die hat er bestimmt hundertmal gezeichnet. | Sphere in a cylinder. He must have drawn that a hundred times. |
| `W2_WERK_PIX_0295` | Pixel | Die Möwen hier sind unverschämt. Sie sehen mich an, als wäre ich der Fisch. | The gulls here are insolent. They look at me as if I were the fish. |
| `W2_WERK_ARC_0320` | Archimedes | Ja! Nein! Moment, ich rechne. Ja. Archimedes. Und du bist nass. Nein, das bin ich. Was willst du? | Yes! No! Wait, I'm calculating. Yes. Archimedes. And you're wet. No, I am. What do you want? |
| `W2_WERK_ARC_0400` | Archimedes | Musik aus Wasser und Luft. Und Nachrichten, wenn man die dritte Taste drückt. Ich weiß nicht, wie. Es war ein Unfall. | Music from water and air. And news, if you press the third key. I don't know how. It was an accident. |
| `W2_WERK_ARC_0420_2` | Archimedes | Aber wenn schon, dann richtig: Kugel im Zylinder, zwei Drittel. Hier ist der Entwurf. | But if we're doing it, let's do it properly: sphere in a cylinder, two thirds. Here's the design. |
| `W2_WERK_ARC_0420_3` | Archimedes | Lass ihn ordentlich meißeln. Ich schaue dann zu. Von oben. Also, von hier. | Have it carved neatly. I'll watch. From above. Well, from here. |
| `W2_WERK_HIE_0460` | Hieron | Ich bin Hieron. Ich habe einen Goldschmied, eine Krone und einen Verdacht. Und einen Erfinder, der badet, statt zu rechnen. | I am Hiero. I have a goldsmith, a crown and a suspicion. And an inventor who bathes instead of calculating. |
| `W2_KRON_MAX_0010` | Max | Eine goldene Krone. Sie glänzt, aber hier glänzt alles, und genau das ist ja das Problem. | A golden crown. It shines, but everything here shines, and that's exactly the problem. |
| `W2_KRON_PIX_0030_2` | Pixel | Es ist das nutzloseste Material der Welt. Ich will es trotzdem haben. Das ist Gold. | It is the most useless material in the world. I want it anyway. That is gold for you. |
| `W2_KRON_MAX_0050` | Max | Barren auf die andere Schale: gleich schwer. | Bar on the other pan: same weight. |
| `W2_KRON_MAX_0110_2` | Max | Heißt: gefälscht. | Meaning: fake. |
| `W2_KRON_ARC_0120` | Archimedes | Mehr Wasser! Gleiches Gewicht! Größeres Volumen! Leichteres Metall! Falsche Krone! Ich … ich … | More water! Same weight! Bigger volume! Lighter metal! Fake crown! I … I … |
| `W2_KRON_MAX_0160` | Max | Also: gefälscht, das steht fest. Kann ich jetzt endlich trainieren? | So: fake, that's settled. Can I finally train now? |
| `W2_KRON_HIE_0170` | Hieron | Gefälscht. Gut. Also, nicht gut. Aber gut zu wissen. Der Goldschmied bekommt Besuch. | Fake. Good. Well, not good. But good to know. The goldsmith will be getting a visit. |
| `W2_KRON_PIX_0200` | Pixel | Sie passt. Sie passt vollkommen, als wäre sie für mich gemacht worden. | It fits. It fits perfectly, as if it had been made for me. |
| `W2_KRON_MAX_0230` | Max | Die Dose in die Wanne? Sie schwimmt, weil sie leer ist. Das wusste ich auch ohne Wanne. | The tin in the tub? It floats, because it's empty. I knew that without a tub. |
| `W2_TRAI_ARC_0010` | Archimedes | So! Angezogen! Größtenteils! Der Hebel ist fertig. Du setzt dich vorne hin, ich lege hinten Gewicht rein, und dann fliegst du. | There! Dressed! Mostly! The lever is ready. You sit at the front, I put weight in at the back, and then you fly. |
| `W2_TRAI_NAR_0050` | Erzähltext | Der Hebel schnellt hoch. Max landet zwei Meter weiter im Sand, mit dem Gesicht zuerst. | The lever snaps up. Max lands two metres away in the sand, face first. |
| `W2_TRAI_ARC_0070` | Archimedes | Zu wenig Gewicht! Mehr! Noch mal! | Not enough weight! More! Again! |
| `W2_TRAI_NAR_0090` | Erzähltext | Der Hebel schnellt hoch. Max fliegt in einem sauberen Bogen und landet auf den Füßen. Fast. | The lever shoots up. Max flies in a clean arc and lands on his feet. Almost. |
| `W2_TRAI_MAX_0130` | Max | Noch mal. Der Winkel war fast richtig. | Again. The angle was almost right. |
| `W2_TRAI_PIX_0140_3` | Pixel | Er hat noch nie „noch mal“ gesagt. Nicht einmal beim Nachtisch. | He has never said "again". Not even at pudding. |
| `W2_TRAI_NAR_0150` | Erzähltext | Max fliegt. Landet. Steht. | Max flies. Lands. Stands. |
| `W2_TRAI_ARC_0160` | Archimedes | Perfekt! Also: gut. Also: brauchbar. Der Hebel kommt mit nach Olympia, und du bist mein Schüler. | Perfect! Well: good. Well: usable. The lever comes with us to Olympia, and you are my pupil. |
| `W2_TRAI_PIX_0180` | Pixel | Ich erzähle es allen. Und zwar zuerst dem Krokodil, weil es so schön zuhört. | I shall tell everyone. Starting with the crocodile, because he listens so nicely. |
| `W2_BUER_MAX_0060` | Max | Ein leeres Formular, ganz unten im Stapel. Das ist das einzige, das noch keiner ausgefüllt hat. | A blank form, right at the bottom of the pile. It's the only one nobody has filled in yet. |
| `W2_BUER_BE2_0710` | Beamter 2 | Raus kommt man nicht. Entweder man wird erledigt, oder man wird alt. Beides ist eine Art Stempel. | You don't get out. Either you get dealt with or you get old. Both are a kind of stamp. |
| `W2_BUER_MAX_0310` | Max | Ich überleg mir was. | I'll think of something. |
| `W2_BUER_HER_0330` | Hermes | Hallo! Da seid ihr ja! Ich hab's rausgefunden: Euer Startpass ist in einem anderen Büro! | Hello! There you are! I've found out: your entry pass is in another office! |
| `W2_BUER_MAX_0410` | Max | Die Socke. Sie sortiert alles, und zwar sofort. | The sock. It sorts everything, and instantly. |
| `W2_BUER_MAX_0430` | Max | „Rundschreiben: Startpass nur gegen Passierschein Vier-Strich-Ypsilon.“ Jemand hatte vor mir dieselbe Idee und dann wohl keinen Mut mehr. | "Circular: entry pass only with Permit Four-Slash-Y." Somebody had the same idea before me and then apparently lost their nerve. |
| `W2_BUER_BE2_0460` | Beamter 2 | Ein Rundschreiben. Ein neues. Es gilt sofort. Es verlangt … einen Passierschein Vier-Strich-Ypsilon. | A circular. A new one. It applies immediately. It requires … a Permit Four-Slash-Y. |
| `W2_BUER_BE1_0470` | Beamter 1 | Den gibt es nicht. | That doesn't exist. |
| `W2_BUER_BE2_0480` | Beamter 2 | Den gibt es nicht! Aber wir müssen ihn verlangen! Wir müssen etwas verlangen, das es nicht gibt! Das ist … das ist das Ende! | That doesn't exist! But we have to require it! We have to require something that doesn't exist! This is … this is the end! |
| `W2_BUER_BE1_0490` | Beamter 1 | Stempel alles. Alles! Startpass, Bürgerschein, Passierschein. Damit er geht. Damit er nie wiederkommt. | Stamp everything. Everything! Entry pass, citizen's certificate, permit. So that he leaves. So that he never comes back. |
| `W2_BUER_BE2_0540` | Beamter 2 | „Wer dies liest und nicht versteht, stempelt besser, bevor er fragt.“ Verstehst du das? | "Whoever reads this and doesn't understand had better stamp before he asks." Do you understand that? |
| `W2_BUER_BE2_0560` | Beamter 2 | Ein Stift ohne Tintenfass. Er schreibt einfach so. Das ist … das ist nicht zulässig. Das ist wunderbar. Weg damit. | A pen without an inkwell. It just writes. That's … that's not permitted. That's wonderful. Take it away. |
| `W2_BUER_MAX_0620` | Max | Geflügelte Sandalen. Sie zappeln im Inventar und brummen dabei leise, als hätte jemand den Vibrationsalarm angelassen. | Winged sandals. They wriggle in my inventory and hum quietly, as if someone had left the vibrate on. |
| `W2_BUER_PIX_0640_2` | Pixel | Das nennt man Veranlagung. Man hat sie, oder man hat Olivenöl. | That is called natural talent. Either you have it, or you have olive oil. |
| `W2_AGOR_MAX_0010` | Max | Ein Marktplatz, auf dem alle gleichzeitig reden und keiner zuhört. Ich bin quasi in einem Kommentarbereich gelandet. | A marketplace where everyone talks at once and nobody listens. I've basically landed in a comments section. |
| `W2_AGOR_MAX_0020` | Max | Eine Säulenhalle, weiß, kühl und schattig. Hier hängen die Leute ab, die zu klug für Sport sind. | A colonnade, white, cool and shady. This is where the people hang out who are too clever for sport. |
| `W2_AGOR_MAX_0065` | Max | Sie steht da, als würde sie gleich was Wichtiges sagen, und das seit zweitausend Jahren. | She stands there as if she's about to say something important, and has done for two thousand years. |
| `W2_AGOR_MAX_0070` | Max | Die Marmorfrau hat keine Arme mehr. Das war auch ich. Sie sieht trotzdem berühmter aus als vorher. | The marble woman has no arms any more. That was me too. Still, she looks more famous than before. |
| `W2_AGOR_MAX_0110` | Max | Eine Tonne, und da drin sitzt ein Mann. Der Mann schreit, die Tonne nicht. | A barrel, and there's a man sitting in it. The man is shouting, the barrel isn't. |
| `W2_AGOR_PIX_0125_2` | Pixel | Ich stelle hiermit fest: Kultur wird maßlos überschätzt. | I hereby declare: culture is grossly overrated. |
| `W2_AGOR_MAX_0150` | Max | Eine Touristin mit riesiger Sonnenbrille und Souvenir-Amphore. Sie guckt, als hätte sie das alles schon gesehen, und zwar zweimal. | A tourist with huge sunglasses and a souvenir amphora. She looks like she's seen all this before, twice. |
| `W2_AGOR_MAX_0200` | Max | Ein stattlicher Mann in Toga mit erhobenem Arm. Er redet, als wäre jeder Satz ein Finale. | An imposing man in a toga with his arm raised. He talks as if every sentence were a grand finale. |
| `W2_AGOR_MAX_0225` | Max | Die Leute hängen an seinen Lippen, und er guckt, als hätte er nur nach dem Weg gefragt. | People hang on his every word, and he looks like he only asked for directions. |
| `W2_AGOR_CIC_0240` | Cicero | Ich bin Marcus Tullius Cicero. Und bevor du fragst: Ja, ich halte eine Rede, nein, sie ist nicht zu Ende, und ja, du darfst zuhören. | I am Marcus Tullius Cicero. And before you ask: yes, I am giving a speech, no, it is not over, and yes, you may listen. |
| `W2_AGOR_CIC_0260` | Cicero | Beim Rede-Ringen, gewiss. Aber erst, wenn ich gefunden habe, weswegen ich hier bin: das Grab des Archimedes. | In the word wrestling, certainly. But only once I have found what I came here for: the grave of Archimedes. |
| `W2_AGOR_PIX_0290_2` | Pixel | Ich kenne das. Ich glaube der Dose auch mehr als dem Napf, und ich habe damit bisher immer recht behalten. | I know that. I trust the tin more than the bowl too, and so far I have always been right. |
| `W2_AGOR_MAX_0340` | Max | Ich geh dann mal. | I'll be off, then. |
| `W2_AGOR_GRI_0410` | Grimmzahn | Na gut, den Kalender. Und die Fußbodenheizung. Und den Beton. Und die Post. | All right, the calendar. And the underfloor heating. And the concrete. And the post. |
| `W2_AGOR_GRI_0420_2` | Grimmzahn | Da hilft nur eins: fragen, ob er auch mal Luft holt. Das bringt sie aus dem Takt. | Only one thing helps: ask whether he ever takes a breath. That throws them off their rhythm. |
| `W2_AGOR_MAX_0470` | Max | Okay. Netter Mann, sehr direkt. Ich glaub, der kann uns helfen. Bloß nicht mir. | Okay. Nice man, very direct. I think he can help us. Just not me. |
| `W2_AGOR_PIX_0480_3` | Pixel | Ich tue es, weil dieser Mann Dinge sagt, die ich unbedingt lernen möchte. | I am doing it because this man says things I absolutely want to learn. |
| `W2_AGOR_PHI_0490` | Philosoph | Eine Katze! Endlich jemand, der nichts will und nichts tut! Komm rein. Ich zeig dir, wie man Menschen beleidigt. Lektion eins: Augenkontakt. | A cat! Finally someone who wants nothing and does nothing! Come in. I'll show you how to insult people. Lesson one: eye contact. |
| `W2_AGOR_PIX_0510_2` | Pixel | Erstens: „Du redest wie einer, der sich selbst zuhört, weil es sonst keiner tut.“ | One: "You talk like someone who listens to himself because nobody else will." |
| `W2_AGOR_PIX_0510_3` | Pixel | Zweitens: „Deine Toga hat mehr Falten als dein Argument.“ Ich bin bereit für alles. | Two: "Your toga has more folds than your argument." I am ready for anything. |
| `W2_AGOR_PHI_0530` | Philosoph | Die Katze versteht mehr als du! Die Katze versteht mehr als Cicero! Und jetzt: aus der Sonne! | The cat understands more than you! The cat understands more than Cicero! And now: out of my sun! |
| `W2_AGOR_MAX_0540` | Max | Die Dose in die Tonne werfen? Dann hab ich eine Tonne mit Dose und einen Philosophen mit Beule. | Throw the tin into the barrel? Then I'd have a barrel with a tin and a philosopher with a bump. |
| `W2_AGOR_MAX_0550` | Max | Ich pass nicht in die Tonne, und ich will auch nicht. Ich bin das Gegenteil von einem Philosophen: Ich wohne auf einem Sofa. | I don't fit in the barrel, and I don't want to either. I'm the opposite of a philosopher: I live on a sofa. |
| `W2_SAND_MAX_0010` | Max | Da oben hängt eine Sandale. Meine. Also, die von Hermes. Auf dem Adler. Und der Adler sieht nicht glücklich aus. | There's a sandal hanging up there. Mine. Well, Hermes'. On the eagle. And the eagle doesn't look happy. |
| `W2_SAND_TOU_0020` | Tourist | Die Sandale! Ein Zeichen! Folgt der Sandale! | The sandal! A sign! Follow the sandal! |
| `W2_SAND_GRI_0030` | Grimmzahn | Nein, der Schuh! Folgt dem Schuh! Es ist ein Schuh! | No, the shoe! Follow the shoe! It's a shoe! |
| `W2_SAND_BRI_0060` | Brian | Ich bin nicht der Messias. Das sag ich seit Jahren, aber niemand hört zu. | I'm not the Messiah. I've been saying it for years, but nobody listens. |
| `W2_SAND_PIX_0150` | Pixel | Rein zufällig im Heu gelandet. Ich bleibe noch einen Moment liegen, aus Prinzip. | Landed in the hay purely by chance. I shall stay lying here for a moment, on principle. |
| `W2_SAND_MAX_0180` | Max | Ich bin nicht der Messias. | I'm not the Messiah. |
| `W2_SAND_PIX_0220` | Pixel | Du kannst nicht gewinnen. Ich kenne das gut, und zwar von mir. | You cannot win. I know that well, from myself. |
| `W2_SAND_BRI_0230` | Brian | Endlich. Hier, das Schild. Es gehört jetzt dir. Ich fahr ans Meer. Ruf nicht an. Es gibt kein Telefon, und das ist auch gut so. | Finally. Here, the sign. It's yours now. I'm going to the sea. Don't call. There's no telephone, and that's a good thing. |
| `W2_SAND_MAX_0240` | Max | Ein Holzschild: „Ich bin nicht der Messias.“ Und auf der Rückseite steht: „Doch.“ Brian hatte mal Humor. Irgendwann. | A wooden sign: "I am not the Messiah." And on the back it says: "Yes I am." Brian used to have a sense of humour. At some point. |
| `W2_SAND_NAR_0250` | Erzähltext | Die Menge drängt heran: ein Krug, ein Hut, ein Sack Oliven. | The crowd surges forward: a jug, a hat, a sack of olives. |
| `W2_SAND_FAW_0340` | Fächerwedler | Feigen! Frische! Wir wedeln, wie du willst: links, rechts, gleichmäßig, im Takt. Wir wedeln sogar nachts. | Figs! Fresh ones! We'll fan however you like: left, right, steadily, in time. We'll even fan at night. |
| `W2_SAND_PIX_0350_2` | Pixel | Und ich bekomme nicht eine Feige ab. Nicht einmal eine halbe. Ich esse zwar keine Feigen, aber darum geht es nicht. | And I do not get a single fig. Not even half of one. I do not eat figs, admittedly, but that is not the point. |
| `W2_SAND_MAX_0360` | Max | Ein Feigenkern. Ich bin zu weit gefahren, und zwar in die falsche Richtung. Der Baum ist jetzt bloß noch ein Gedanke. | A fig seed. I went too far, and in the wrong direction. The tree is now just a thought. |
| `W2_STAD_MAX_0020` | Max | Eine Laufbahn aus Sand. Sie führt von hier nach da, und mehr passiert nicht. Angeblich ist das aufregend. | A running track made of sand. It goes from here to there, and nothing more happens. Apparently that's exciting. |
| `W2_STAD_MAX_0030` | Max | Eine Sandgrube mit Mauer. Hier wird gerungen, mit Armen oder, wie ich gehört hab, mit Wörtern. | A sand pit with a wall. This is where they wrestle, with arms or, as I've heard, with words. |
| `W2_STAD_PIX_0060_2` | Pixel | Ich verteile heute sehr großzügig Punkte. Das liegt an der Hitze, nicht an meiner Güte. | I am handing out points very generously today. That is the heat, not my kindness. |
| `W2_STAD_MAX_0120` | Max | Ein Mann mit Helm, Trainingsanzug und Trillerpfeife. Er brüllt, und zwar ohne erkennbaren Grund. Einfach so vor sich hin. | A man with a helmet, a tracksuit and a whistle. He's yelling, for no obvious reason. Just yelling away to himself. |
| `W2_STAD_LEO_0150` | Leonidas | DU? GEGEN MICH? DAS IST OLYMPIA! | YOU? AGAINST ME? THIS IS OLYMPIA! |
| `W2_STAD_LEO_0190` | Leonidas | ALLE! LAUF! SPRUNG! SPEER! DISKUS! UND DAS MIT DEN WORTEN! DA BRÜLLE ICH AM LAUTESTEN! | ALL OF THEM! RUNNING! JUMPING! JAVELIN! DISCUS! AND THE THING WITH THE WORDS! THAT'S WHERE I SHOUT LOUDEST! |
| `W2_STAD_PIX_0240` | Pixel | Er brüllt, und ich höre trotzdem nicht zu. | He yells, and I still do not listen. |
| `W2_STAD_MAX_0250` | Max | Eine kleine Schildkröte mit Stirnband. Sie guckt entschlossener als alle anderen hier. | A little tortoise with a headband. It looks more determined than anyone else here. |
| `W2_STAD_MAX_0265` | Max | Er klatscht für beide Seiten gleichzeitig. Das ist sozusagen sein politisches Programm. | He claps for both sides at once. That's more or less his political programme. |
| `W2_TAG1_NAR_0060_2` | Erzähltext | Die Schildkröte überholt ihn. Kurz. Dann er sie. Dann sie ihn. | The tortoise overtakes him. Briefly. Then he overtakes it. Then it overtakes him. |
| `W2_TAG1_MAX_0110` | Max | Heiß. Heiß. Heiß. Heiß! | Hot. Hot. Hot. Hot! |
| `W2_TAG1_RAM_0140` | Ramses | Er ist angekommen! Das zählt! Oder? Es zählt. Ich habe entschieden, dass es zählt. Weiter! | He made it! That counts! Doesn't it? It counts. I've decided it counts. Next! |
| `W2_HEBL_ARC_0020` | Archimedes | Eine leere Dose. Die wiegt ungefähr so viel wie die Idee einer Dose. | An empty tin. It weighs about as much as the idea of a tin. |
| `W2_HEBL_ARC_0050` | Archimedes | Ein Kochlöffel. Holz. Leicht. Klebt. Warum klebt er? | A wooden spoon. Wood. Light. Sticky. Why is it sticky? |
| `W2_HEBL_ARC_0070` | Archimedes | Ein blauer Stift. Er wiegt so viel wie eine Feder. Eine blaue Feder. | A blue pen. It weighs as much as a feather. A blue feather. |
| `W2_HEBL_ARC_0100` | Archimedes | Ein Krug Öl! Gut! Schwer! Rutschig! Nicht kippen, sonst fliegt der Korb, und du bleibst sitzen! | A jug of oil! Good! Heavy! Slippery! Don't tip it, or the basket flies and you stay sitting! |
| `W2_HEBL_ARC_0130` | Archimedes | Ein voller Krug. Sehr schwer. Was ist drin? Egal. Masse ist Masse. | A full jug. Very heavy. What's in it? Doesn't matter. Mass is mass. |
| `W2_HEBL_ARC_0180` | Archimedes | Eine Socke. Sie wiegt nichts und sortiert dabei meinen Korb. Faszinierend. Und nutzlos. | A sock. It weighs nothing and sorts my basket while it's at it. Fascinating. And useless. |
| `W2_HEBL_PIX_0200` | Pixel | Ich bin kein Gewicht, ich bin ein Gott. | I am not a weight, I am a god. |
| `W2_HEBL_NAR_0230` | Erzähltext | Der Hebel schnellt hoch. | The lever shoots up. |
| `W2_HEBL_NAR_0230_2` | Erzähltext | Max fliegt über die Ränge, über die Olivenbäume, und landet mit einem Platsch im Fluss. | Max flies over the stands, over the olive trees, and lands with a splash in the river. |
| `W2_HEBL_MAX_0240` | Max | Ich bin im Fluss gelandet und komplett nass. Der Fährmann hat gewinkt. Glaub ich. | I've landed in the river and I'm soaking wet. The ferryman waved. I think. |
| `W2_HEBL_NAR_0250` | Erzähltext | Max fliegt über die Mauer, über den Markt und landet mitten auf dem Rednerpult. | Max flies over the wall, over the market, and lands right on the speaker's platform. |
| `W2_HEBL_CIC_0260` | Cicero | … wie dieser junge Mann beweist, der soeben vom Himmel fiel: Das Schicksal unterbricht den Redner, aber niemals die Rede. | … as this young man proves, who has just fallen from the sky: fate may interrupt the orator, but never the oration. |
| `W2_HEBL_MAX_0290` | Max | Noch mal. Der Winkel war fast richtig. | Again. The angle was almost right. |
| `W2_HEBL_NAR_0300` | Erzähltext | Der Hebel schnellt hoch. | The lever shoots up. |
| `W2_HEBL_ARC_0310` | Archimedes | HEUREKA! Also: Gut gemacht. Das sage ich sonst nur zu mir selbst. | EUREKA! Well: well done. I usually only say that to myself. |
| `W2_HEBL_RAM_0320` | Ramses | Weit! Sehr weit! Mein Volk … sieht interessiert aus. Fast. Tag eins ist vorbei. Morgen das Finale. Oder übermorgen. Morgen. | Far! Very far! My people … look interested. Almost. Day one is over. Tomorrow the final. Or the day after. Tomorrow. |
| `W2_DISK_LEO_0010` | Leonidas | DER DISKUS IST WEG! DER OFFIZIELLE! GESTOHLEN! HEUTE NACHT! IM STADION! | THE DISCUS IS GONE! THE OFFICIAL ONE! STOLEN! LAST NIGHT! IN THE STADIUM! |
| `W2_DISK_PIX_0030_2` | Pixel | Meine Nase ist unbestechlich. Meistens. Sagen wir: an guten Tagen. | My nose is incorruptible. Mostly. Let us say: on good days. |
| `W2_DISK_LEO_0060` | Leonidas | ICH WAR ES NICHT! | IT WASN'T ME! |
| `W2_DISK_HER_0100` | Hermes | Und die Sphinx war's! Ganz sicher! Oder ziemlich sicher. Ich muss los! | And it was the Sphinx! Definitely! Or fairly definitely. I have to go! |
| `W2_DISK_SPH_0180` | Sphinx | Ich war es nicht. Ich war hier. Ich bin immer hier, ich bin aus Stein. | It wasn't me. I was here. I'm always here, I'm made of stone. |
| `W2_DISK_LEO_0220` | Leonidas | ICH? DANN HÄTTE ICH ZWEIMAL GELOGEN! ICH LÜGE NUR EINMAL! AUS PRINZIP! | ME? THEN I'D HAVE LIED TWICE! I ONLY LIE ONCE! ON PRINCIPLE! |
| `W2_DISK_SPH_0260` | Sphinx | Dann hätte ich zweimal gelogen. Ich lüge nur einmal, wie alle hier. Das ist das einzige Rätsel, das ich noch kann. | Then I'd have lied twice. I only lie once, like everyone here. It's the only riddle I can still do. |
| `W2_DISK_MAX_0270` | Max | Du warst es. Du hast gesagt, du warst nicht im Stadion: Das war die Lüge. Dass Hermes es nicht war, war die Wahrheit. | It was you. You said you weren't in the stadium: that was the lie. That it wasn't Hermes was the truth. |
| `W2_DISK_PIX_0290_2` | Pixel | Das nennt man Instinkt. Falschen Instinkt, zugegeben, aber Instinkt. | That is called instinct. Wrong instinct, admittedly, but instinct. |
| `W2_DISK_MAX_0310` | Max | Eine Schallplatte: „Schlager für Erfinder, Folge 3“. | A record: "Hits for Inventors, Volume 3". |
| `W2_DISK_PIX_0320_2` | Pixel | Ich habe es überlebt, und ich weiß bis heute nicht, wie. Ich glaube, ich habe mich unter das Sofa gerettet. | I survived it, and to this day I do not know how. I think I took refuge under the sofa. |
| `W2_DISK_MAX_0330` | Max | Eine Wurfscheibe, bunt und aus Plastik. Die ist seit dem Schulausflug in meiner Bauchtasche. Sie fliegt besser als ich. | A flying disc, colourful and plastic. It's been in my bum bag since the school trip. It flies better than I do. |
| `W2_DISK_MAX_0340` | Max | Ich geb's auf. Ich nehm einen Ersatz: Teller, Platte oder Scheibe. Hauptsache rund. | I give up. I'll take a substitute: plate, record or disc. As long as it's round. |
| `W2_GRAB_MAX_0010` | Max | Einen Grabstein für Archimedes, bitte. Hier ist der Entwurf. | A gravestone for Archimedes, please. Here's the design. |
| `W2_GRAB_STM_0020` | Steinmetz | Kugel im Zylinder. Schön, sauber, zwei Drittel steht hier. Das hauen wir. Komm in einer Stunde wieder. Also: jetzt. Wir sind schnell. | Sphere in a cylinder. Nice, clean, two thirds it says here. We'll carve that. Come back in an hour. Well: now. We're quick. |
| `W2_GRAB_MAX_0030` | Max | Einen Grabstein für Archimedes, bitte. Einfach … irgendwas. | A gravestone for Archimedes, please. Just … anything. |
| `W2_GRAB_STM_0040` | Steinmetz | Irgendwas. Gut. Irgendwas können wir. | Something. Fine. We can do something. |
| `W2_GRAB_MAX_0050` | Max | Ein Haufen Steine in einem Beutel. Das ist kein Grabstein, das ist Grabschotter. | A pile of stones in a bag. That's not a gravestone, that's grave gravel. |
| `W2_GRAB_STM_0070` | Steinmetz | Noch mal? Diesmal mit Plan? Pläne sind gut. Außer verkehrt herum. | Again? With a plan this time? Plans are good. Except upside down. |
| `W2_GRAB_MAX_0080` | Max | Ein frischer Grabstein, weiß, scharfkantig, mit Kugel im Zylinder. Der sieht aus wie gestern gemacht, weil er gestern gemacht wurde. | A fresh gravestone, white, sharp-edged, with a sphere in a cylinder. It looks like it was made yesterday, because it was made yesterday. |
| `W2_GRAB_MAX_0090` | Max | Hundertsiebenunddreißig Jahre. Ägypten bis Olympia hundertzwölf, Olympia bis Syrakus fünfundzwanzig. | One hundred and thirty-seven years. Egypt to Olympia one hundred and twelve, Olympia to Syracuse twenty-five. |
| `W2_GRAB_MAX_0135` | Max | Ein Sockel ohne Stein. Das fällt so auf wie Opas Sessel, wenn Opa nicht drin sitzt. | A plinth without a stone. It stands out as much as Grandpa's armchair when Grandpa isn't in it. |
| `W2_GRAB_CIC_0170` | Cicero | Dort! Zwischen den Dornen! Kugel und Zylinder! Das Grab des Archimedes! Ich habe es gefunden! Ich! Nach hundertsiebenunddreißig Jahren! | There! Among the thorns! Sphere and cylinder! The tomb of Archimedes! I have found it! I! After a hundred and thirty-seven years! |
| `W2_GRAB_CIC_0190_2` | Cicero | Nein: Ich muss ringen. Morgen, im Stadion. Ich trete an! | No: I must wrestle. Tomorrow, in the stadium. I shall compete! |
| `W2_FINA_RAM_0010` | Ramses | Das Finale! Speer, Diskus, Ringen! In dieser Reihenfolge! Oder in einer anderen! In dieser! | The final! Javelin, discus, wrestling! In that order! Or another one! This one! |
| `W2_FINA_RAM_0100` | Ramses | Gezählt! Irgendwie! Weiter zum Diskus! | Counted! Somehow! On to the discus! |
| `W2_FINA_NAR_0120` | Erzähltext | Wurf eins: Der Teller segelt über den Fluss. | Throw one: the plate sails over the river. |
| `W2_FINA_NAR_0120_2` | Erzähltext | In der Ferne fällt der Sphinx die Nase ab. Wurf zwei: Über die Agora. | In the distance, the Sphinx loses its nose. Throw two: over the agora. |
| `W2_FINA_NAR_0120_4` | Erzähltext | Wurf drei: Der Glockenturm hinten neigt sich. Und bleibt so. | Throw three: the bell tower at the back starts to lean. And stays that way. |
| `W2_FINA_MAX_0130` | Max | Das wird noch Probleme machen. Ich hab's ja gesagt. | That's going to cause problems. I did say so. |
| `W2_FINA_NAR_0160` | Erzähltext | Der Diskus fliegt. Weit. Sehr weit. Die Kurzschrift-Kratzer pfeifen im Wind. | The discus flies. Far. Very far. The shorthand scratches whistle in the wind. |
| `W2_FINA_NAR_0165` | Erzähltext | Die Wurfscheibe fliegt. Weit. Sehr weit. | The flying disc flies. Far. Very far. |
| `W2_FINA_NAR_0170` | Erzähltext | Der Teller fliegt. Ordentlich. Glänzend. Landet mit einem Pling. | The plate flies. Decently. Shiny. Lands with a ping. |
| `W2_FINA_NAR_0180` | Erzähltext | Die Schallplatte fliegt. Eiert. Landet. Spielt beim Aufprall kurz einen Schlager. | The record flies. Wobbles. Lands. Plays a bit of a pop song on impact. |
| `W2_FINA_RAM_0190` | Ramses | Weit genug! Oder nicht! Weit genug. Jetzt das Ringen, gegen Cicero, mit Worten. Ich habe Angst. Für dich. Und vor Worten. | Far enough! Or not! Far enough. Now the wrestling, against Cicero, with words. I'm afraid. For you. And of words. |
| `W2_RING_MAX_0030` | Max | Konter eins: „Wer so lange redet, hat Angst vor dem Ende des Satzes.“ | Comeback one: "Anyone who talks that long is afraid of the end of the sentence." |
| `W2_RING_MAX_0030_2` | Max | Zwei: „Ein Argument, so dünn, dass man den Redner dahinter sieht.“ Drei: „Du zitierst dich selbst. Der Einzige, der dir noch zuhört.“ | Two: "An argument so thin you can see the speaker through it." Three: "You quote yourself. The only one still listening." |
| `W2_RING_MAX_0110` | Max | Außer dem Kalender, der Fußbodenheizung und dem Beton? | Apart from the calendar, the underfloor heating and the concrete? |
| `W2_RING_CIC_0120` | Cicero | Der Kalender … gut, der Kalender. Und die Fußbodenheizung. Aber sonst? Sonst! | The calendar … fine, the calendar. And the underfloor heating. But apart from that? Apart from that! |
| `W2_RING_CIC_0240` | Cicero | Ich bin … außerhalb. Ich habe verloren. Ich werde eine Rede darüber halten, eine lange. Nicht hier. Ich verspreche es. Hier nicht. | I am … outside. I have lost. I shall give a speech about it, a long one. Not here. I promise. Not here. |
| `W2_RING_RAM_0270` | Ramses | Der Kranz! Nimm den Kranz! Den Olivenkranz! Du hast gewonnen! Ich habe gewonnen! Ägypten hat … irgendjemand hat gewonnen! | The wreath! Take the wreath! The olive wreath! You've won! I've won! Egypt has … somebody has won! |
| `W2_PARA_RAM_0030` | Ramses | Eine Parade! Hier! Jetzt! In Olympia, damit die ganze Welt zusieht! | A parade! Here! Now! In Olympia, so the whole world can watch! |
| `W2_PARA_MAX_0057` | Max | Der Zeremonienmeister. Er hält die Feier zusammen wie andere ihre Hose: mit beiden Händen und viel Hoffnung. | The master of ceremonies. He holds the celebration together the way other people hold up their trousers: with both hands and a lot of hope. |
| `W2_PARA_HER_0060` | Hermes | Einladungen? Ich! Das kann ich! Zu spät, aber das kann ich! | Invitations? Me! I can do that! Late, but I can do it! |
| `W2_PARA_ARC_0085` | Archimedes | Ein guter Plan. Nur liegt mein Spiegel noch in der Werkstatt in Syrakus. Ich bin Erfinder, kein Packesel. | A good plan. Only my mirror is still in the workshop in Syracuse. I am an inventor, not a pack mule. |
| `W2_PARA_CIC_0100` | Cicero | Eine Rede vor vollen Rängen. Kurz. Ich verspreche es: kurz. Also, kürzer. | A speech to full stands. Short. I promise: short. Well, shorter. |
| `W2_PARA_ZER_0150` | Zeremonienmeister | Einladung, Licht, Rede, Gott. Das ist eine Parade. Jetzt fehlt nur noch der Wein, und darauf besteht der Pharao. | Invitation, light, speech, god. That is a parade. Now only the wine is missing, and the pharaoh insists on it. |
| `W2_PARA_RAM_0190` | Ramses | Essig. Du gibst mir Essig. Zu einer Parade. Das ist … ich weiß nicht, was das ist. Doch: falsch. | Vinegar. You're giving me vinegar. For a parade. That is … I don't know what that is. Yes I do: wrong. |
| `W2_PARA_VOL_0230` | Ägypter | Ein Gott! Ein Katzengott! Und Wein! Und … Brot? Egal! Wein! | A god! A cat god! And wine! And … bread? Who cares! Wine! |
| `W2_PARA_MAX_0240` | Max | Und zum Schluss: drei Prozent Akku. Taschenlampe an. | And to finish: three percent battery. Torch on. |
| `W2_PARA_PIX_0260_3` | Pixel | Gut gemacht. Ich sage es leise, damit es niemand hört. | Well done. I am saying it quietly so nobody hears. |
| `W2_PARA_RAM_0270` | Ramses | Mein Volk jubelt. Mir! Also dem Kater. Also dir. Egal. Hier ist der Goldene Sack Pharaonenkorn. | My people are cheering. For me! Well, for the cat. Well, for you. Never mind. Here is the Golden Sack of Pharaoh's Grain. |
| `W2_PARA_RAM_0270_2` | Ramses | Ich habe mich entschieden. Zum ersten Mal. Es fühlt sich … gut an. Glaube ich. | I have decided. For the first time. It feels … good. I think. |
| `W2_PARA_MAX_0280` | Max | Ein goldener Sack, schwer und weich, mit Siegel. Der zweite von vier. Und ich hab dafür Sport gemacht. Mehr als im ganzen letzten Jahr. | A golden sack, heavy and soft, with a seal. The second of four. And I did sport for it. More than in the whole of last year. |
| `W2_PARA_HER_0340` | Hermes | Wartet! Noch ein Brief! Von „Konrad, Dachboden“! Nein, Moment. Das ist derselbe. Der war nur in einem anderen Beutel. | Wait! Another letter! From "Konrad, attic"! No, hang on. That's the same one. It was just in another bag. |
| `W2_INV_MAX_0050` | Max | Ein Kugelschreiber, der ohne Tintenfass schreibt. Hier ist das Zauberei, und zu Hause heißt es Schule. | A ballpoint pen that writes without an inkwell. Here that's magic, and at home it's called school. |
| `W2_INV_MAX_0060` | Max | Klick. Klick. Klick. Ich klicke, wenn ich nervös bin, und ich bin seit Schwurbelstein nervös. | Click. Click. Click. I click when I'm nervous, and I've been nervous since Waffleton. |
| `W2_INV_PIX_0070_2` | Pixel | Zum Beispiel jetzt: Ich gehe. | For example now: I am leaving. |
| `W2_INV_PIX_0080` | Pixel | Ein Krokodil, das sich vor mir verneigt. Das ist das erste vernünftige Reptil, das ich kenne. | A crocodile that bows to me. That is the first sensible reptile I know. |
| `W2_INV_PIX_0110_2` | Pixel | Ich verdränge stattdessen ihn, und zwar jetzt sofort. Aus meiner Nähe. | I am displacing him instead, right now. Out of my vicinity. |
| `W2_INV_PIX_0130` | Pixel | Er brüllt, und ich lege die Ohren an. Er brüllt lauter, und ich lege sie fester an. | He yells, and I flatten my ears. He yells louder, and I flatten them harder. |
| `W2_INV_PIX_0150_2` | Pixel | Also, nach Tinte. Nur nach Tinte. Ganz sicher. Meine Nase irrt sich nie bei solchen Dingen. | Well, of ink. Only of ink. Quite certainly. My nose is never wrong about such things. |
| `W2_INV_PIX_0180_2` | Pixel | Ich halte aber nie still. Aus Prinzip, und weil ich ein bewegliches Kunstwerk bin. | But I never hold still. On principle, and because I am a moving work of art. |
| `W2_INV_PIX_0190_2` | Pixel | Ich will nicht abfällig sein, aber das hat etwas Hündisches. | I do not wish to be disparaging, but there is something dog-like about it. |
| `W2_INV_MAX_0330` | Max | Ein Fladenbrot, noch warm. Es riecht nach dem Bäcker bei uns an der Ecke, und der hat garantiert nicht dreitausend Jahre Erfahrung. | A flatbread, still warm. It smells like the bakery on our corner, and they definitely don't have three thousand years of experience. |
| `W2_INV_MAX_0340` | Max | Datteln, klebrig, süß und runzlig. Wie Rosinen, die es im Leben zu was gebracht haben. | Dates, sticky, sweet and wrinkly. Like raisins that made something of themselves. |
| `W2_INV_PIX_0345` | Pixel | Datteln. Weder Fleisch noch Fisch. | Dates. Neither meat nor fish. |
| `W2_INV_MAX_0350` | Max | Eine Zwiebel. Sie liegt in meiner Tasche, und mir tränen trotzdem die Augen. Die hat Fernwirkung. | An onion. It's in my bag and my eyes are still watering. It has long-range effect. |
| `W2_INV_MAX_0375` | Max | Roh und weich. Wenn ich den so abgebe, gibt's Ärger. Pixel sagt: erst Kruste, dann Ruhm. | Raw and soft. If I hand it over like this, there'll be trouble. Pixel says: crust first, then glory. |
| `W2_INV_MAX_0380` | Max | Dattel-Zwiebel-Fladen mit Kruste. Er knackt, wenn ich ihn anfasse. Pixel nennt das Kunst, ich nenn es Mittagessen. | Date-and-onion flatbread with a crust. It crackles when I touch it. Pixel calls it art, I call it lunch. |
| `W2_INV_MAX_0390` | Max | Ein Krug Traubensaft mit Sanduhr-Symbol. Er tickt. Saft sollte nicht ticken. | A jug of grape juice with an hourglass symbol. It's ticking. Juice shouldn't tick. |
| `W2_INV_MAX_0400` | Max | Jetzt ist es Wein. Den darf ich nicht trinken, ich trag ihn nur. Für die Wissenschaft. | Now it's wine. I'm not allowed to drink it, I'm just carrying it. For science. |
| `W2_INV_MAX_0450` | Max | Ein Tintenfisch im Fass. Er hat acht Arme und verschränkt alle. | A squid in a barrel. It's got eight arms and all of them are crossed. |
| `W2_INV_MAX_0460` | Max | Archimedes' Entwurf: Kugel im Zylinder, zwei Drittel. Er hat sogar die Schatten schraffiert. Für einen Grabstein. | Archimedes' design: sphere in a cylinder, two thirds. He even hatched the shadows. For a gravestone. |
| `W2_INV_MAX_0465` | Max | Unten steht ganz klein: „Nicht knicken.“ Er meint das ernst, er hat Zirkelspuren am Daumen. | At the bottom, really small: "Do not fold." He means it, he's got compass marks on his thumb. |
| `W2_INV_MAX_0480` | Max | Risse, Moos und ein Käfer. Ich trage hundert Jahre Geschichte in der Tasche, und die sind ziemlich schwer. | Cracks, moss and a beetle. I'm carrying a hundred years of history in my bag, and they're pretty heavy. |
| `W2_INV_PIX_0485_2` | Pixel | Und er weiß das. Ich sehe es an der Art, wie er mich ansieht. | And it knows that. I can tell by the way it looks at me. |
| `W2_INV_MAX_0490` | Max | Ein leeres Formular, das einzige im ganzen Amt. Es ist so leer, dass es schon fast wieder Möglichkeiten hat. | A blank form, the only one in the whole office. It's so blank it almost has possibilities again. |
| `W2_INV_MAX_0535` | Max | „Wer dies liest und nicht versteht, stempelt besser.“ Die Sphinx droht höflich. Das hat sie von den Katzen. | "Whoever reads this and doesn't understand had better stamp." The Sphinx threatens politely. She gets that from cats. |
| `W2_INV_MAX_0540` | Max | Eine geflügelte Sandale, ganz allein. Sie flattert herum und sucht ihre Schwester. | A winged sandal, all alone. It flutters about looking for its sister. |
| `W2_INV_PIX_0545` | Pixel | Eine Sandale mit Flügeln. Sie zuckt, und ich zucke zurück. | A sandal with wings. It twitches, and I twitch back. |
| `W2_ABS_FAE_0010` | Fährmann | Mehr weiß ich nicht, Junge. Ich weiß nur, wohin der Fluss fließt. Und wann. Und wer zahlt. | That's all I know, boy. I only know where the river flows. And when. And who pays. |
| `W2_ABS_STM_0030` | Steinmetz | Ich hab alles gesagt. Jetzt red ich nur noch mit dem Stein, der widerspricht wenigstens nicht. | I've said everything. Now I only talk to the stone, at least it doesn't argue. |
| `W2_ABS_HER_0050` | Hermes | Keine Zeit, keine Zeit! Ich hab dir alles gesagt! Glaub ich! Wo war ich? Egal! Weiter! | No time, no time! I've told you everything! I think! Where was I? Never mind! Onwards! |
| `W2_ABS_HER_0060` | Hermes | Ich muss los! Termine! Falls du was brauchst: Es ist in einem anderen Büro! | I have to go! Appointments! If you need anything: it's in another office! |
| `W2_ABS_RAM_0070` | Ramses | Geh. Nein, bleib. Nein, geh. Wir haben alles besprochen, glaube ich. Ich habe mich entschieden: Geh. | Go. No, stay. No, go. We've discussed everything, I think. I have decided: go. |
| `W2_ABS_SCH_0100` | Schmied | Wenn du noch was willst: bitte schriftlich. Aber nicht bei mir, ich hab Feierabend. Seit zehn Jahren. | If you want anything else: in writing, please. But not with me, I've knocked off. Ten years ago. |
| `W2_ABS_NEB_0110` | Nebet | Ich hab dir alles erzählt, was in einen Topf passt. Jetzt raus aus meiner Küche, bevor du anbrennst. | I've told you everything that fits in a pot. Now out of my kitchen before you burn. |
| `W2_ABS_NEB_0120` | Nebet | Wenn du nicht kochst, stehst du im Weg. Und du kochst nicht. Also: weg. | If you're not cooking, you're in the way. And you're not cooking. So: out. |
| `W2_ABS_SPH_0140` | Sphinx | Ich habe dir alles gesagt. In Rätselform wäre es länger. Sei froh. | I've told you everything. In riddle form it would take longer. Be glad. |
| `W2_ABS_ARC_0150` | Archimedes | Mehr weiß ich heute nicht. Morgen wieder, falls ich nicht vorher in der Badewanne etwas entdecke. | That's all I know today. More tomorrow, unless I discover something in the bath first. |
| `W2_ABS_HIE_0170` | Hieron | Ich habe alles gesagt, was ein König sagen muss. Jetzt warte ich. Das kann ich königlich gut. | I have said everything a king must say. Now I wait. I do that royally well. |
| `W2_ABS_CIC_0200` | Cicero | Ich habe alles gesagt, und das dreimal. Für heute ist die Rede beendet. Geh. | I have said everything, three times. Today's speech is over. Go. |
| `W2_ABS_BRI_0220` | Brian | Geh weg. Bitte. Das ist keine Botschaft, das ist nur eine Bitte. Schreib's nicht auf. | Go away. Please. That's not a message, it's just a request. Don't write it down. |
| `W2_ABS_BE1_0230` | Beamter 1 | Nummer ziehen, warten, wiederkommen. Das war alles, was ich sagen darf, und ich hab's gesagt. | Take a number, wait, come back. That was all I'm allowed to say, and I've said it. |
| `W2_ABS_LEO_0270` | Leonidas | ICH HAB ALLES GESAGT! JETZT WIRD TRAINIERT! NICHT GEREDET! | I'VE SAID EVERYTHING! NOW WE TRAIN! NO TALKING! |
| `W2_ABS_LEO_0280` | Leonidas | DU WILLST NOCH WAS? DAS IST KEIN GESPRÄCH! DAS IST AUFWÄRMEN! LAUF! | YOU WANT MORE? THIS IS NOT A CONVERSATION! THIS IS A WARM-UP! RUN! |
| `W2_ZURU_PIX_0020` | Pixel | Das Krokodil hat sich eben vor mir verneigt. Vor dir nicht. Es hält dich für Treibgut. | The crocodile has just bowed to me. Not to you. It thinks you are driftwood. |
| `W2_ZURU_PIX_0080_2` | Pixel | Ich nenne das einen Gleichstand. | I call that a draw. |
| `W2_ZURU_PIX_0090_2` | Pixel | Ich erwähne es nur. Ich ziehe keine Schlüsse. Das überlasse ich dir. | I only mention it. I draw no conclusions. I leave that to you. |
| `W2_HINT_PIX_0010_2` | Pixel | In diesem Land hat jeder Raum jemanden mit einer Aufgabe. Meistens eine, die er selbst nicht machen will. | In this country every room has someone with a job. Usually one they do not want to do themselves. |
| `W2_HINT_PIX_0120_2` | Pixel | Ich sage das Wort „Diener“ übrigens nicht gern. Es kommt mir nur so leicht über die Lippen. | I do not like saying the word "servant", by the way. It just slips out so easily. |
| `W2_HINT_PIX_0221` | Pixel | Die Grammatik steht an der Wand, in den Feldern neben den Säulen: wer handelt, wem er dient, wen er bittet. | The grammar is on the wall, in the fields next to the columns: who acts, whom he serves, whom he asks. |
| `W2_HINT_PIX_0231` | Pixel | Mann, Katze, Pharao, Ohr. Du dienst der Katze und bittest um Gehör. Ich habe nichts gegen diesen Satz. | Man, cat, pharaoh, ear. You serve the cat and ask for a hearing. I have nothing against that sentence. |
| `W2_HINT_PIX_0212` | Pixel | Der Hofkater will drei Dinge sehen: Opfergabe, Gefolge, Wunder. Er selbst hat zwei. | The court cat wants to see three things: offering, following, miracle. He himself has two. |
| `W2_HINT_PIX_0410_2` | Pixel | Die Köchin will dafür allerdings etwas Neues. Etwas, das sie noch nie gekostet hat. | The cook wants something new for it, though. Something she has never tasted. |
| `W2_HINT_PIX_0415_2` | Pixel | Die Köchin will dafür allerdings etwas Neues. Etwas, das sie noch nie gekostet hat. | The cook wants something new for it, though. Something she has never tasted. |
| `W2_HINT_PIX_0430` | Pixel | Gib ihr den Kaugummi als ewiges Brot. Oder back Brot mit Datteln und Zwiebeln im Ofen, so wie ich es sage. Dann Öl auf die Sandalen. | Give her the chewing gum as eternal bread. Or bake bread with dates and onions in the oven, the way I tell you. Then oil on the sandals. |
| `W2_HINT_PIX_0435` | Pixel | Gib ihr den Kaugummi als ewiges Brot. Oder back Brot mit Datteln und Zwiebeln im Ofen, so wie ich es sage. | Give her the chewing gum as eternal bread. Or bake bread with dates and onions in the oven, the way I tell you. |
| `W2_HINT_PIX_0530_2` | Pixel | Mehr Wasser bei der Krone heißt: gefälscht. Dann sag es ihm. Er rennt dann. Nackt. | More water with the crown means: fake. Then tell him. He will run off. Naked. |
| `W2_HINT_PIX_0611_2` | Pixel | Du kannst nicht klettern. Ich schon. Ich sage das ohne jeden Hochmut. | You cannot climb. I can. I say that without any arrogance. |
| `W2_HINT_PIX_0710_2` | Pixel | Schreib alles auf, und streich dann durch, was nicht aufgeht. So mache ich es mit meinen Feinden. | Write everything down, and then cross out what does not add up. That is what I do with my enemies. |
| `W2_HINT_PIX_0720` | Pixel | Prüf jeden als Dieb: Stimmt dann bei jedem genau eine Aussage? | Test each one as the thief: does exactly one statement each come out true? |
| `W2_HINT_PIX_0720_2` | Pixel | Und ganz unter uns: Meine Nase lügt bei Fisch. Einer riecht nach Fisch. | And, just between us: my nose lies about fish. One of them smells of fish. |
| `W2_HINT_PIX_0830` | Pixel | Zum Handy: klingelt, leuchtet, drei Prozent. Zum Kaugummi: nie alle, klebt, Sonne. | For the phone: rings, glows, three percent. For the gum: never runs out, sticky, sun. |
| `W2_HINT_PIX_0830_2` | Pixel | Zum Stift: ohne Tintenfass, klickt, blau. Drei, die zusammengehören. | For the pen: no inkwell, clicks, blue. Three that belong together. |
| `W2_HINT_PIX_1012` | Pixel | Hundertsiebenunddreißig Jahre, nicht eins jünger. Stein altert auf der Fähre. | One hundred and thirty-seven years, not one younger. Stone ages on the ferry. |
| `W2_HINT_PIX_1032_2` | Pixel | Cicero findet ihn. Archimedes steht daneben. Ich auch. | Cicero finds it. Archimedes stands next to it. So do I. |
| `W2_HINT_PIX_1111` | Pixel | Der Zeremonienmeister hat dir die Ordnung genannt. Einladungen zuerst, der Spiegel braucht Mittag, die Rede braucht Leute. | The Master of Ceremonies told you the order. Invitations first, the mirror needs midday, the speech needs people. |
| `W2_HINT_PIX_1131` | Pixel | Hermes, Spiegel, Cicero, Pixel. In dieser Reihenfolge in die vier Felder. Mein Name steht zuletzt, weil der Höhepunkt zuletzt kommt. | Hermes, mirror, Cicero, Pixel. In that order in the four fields. My name comes last because the climax comes last. |
| `W2_HINT_PIX_1320_2` | Pixel | Und falls die Fächerwedler noch keine Feigen bekommen haben: Der Wind dreht. | And if the fanners have not had any figs yet: the wind turns. |

**Durchgang C abgeschlossen.**

## Durchgang D · Welt 3 · Neo-Neustadt 2099

`4_sprache/4_W3_de_en.csv` · 1.341 Blasen, davon 32 Erzähltext.

### 1. Zusammenfassung

In der Code-Sicht klingt ein anklickbares Wort im Englischen nach einer gesprochenen Antwort. Der Standardgruß des Hausmeisters folgt mehrfach einer anderen Fassung als im Glossar. Dazu kommen englische Komposita nach deutschem Muster und Kurzformen in Pixels Hinweisen. Schmidts endlose Sätze, Kalles Terminal-Kleinschreibung und die Formularsprache der Maschinen sind Teil der Rollen. Geschätzter Anteil mit hörbar schablonenhaftem Ton auf Deutsch 3–5 %, auf Englisch 4–6 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `W3_HINT_PIX_0950` | EN | DE „Code-Sicht. Am Würfel steht „schwer“, an dir „leicht“. Du weißt, was Wörter tun, wenn man zwei anklickt.“<br>EN “Code view. The cube says "heavy", you say "light". You know what words do when you click two of them.” | 4, 6 | hoch | „you say ‘light’“ klingt nach einem gesprochenen Lösungswort. „an dir“ meint ein anklickbares Attribut an Max. Für diese Kombination müssen beide Ziele sichtbar sein. | In code view, the cube has the word “heavy” on it. Look at yourself and you will see “light”. You know what happens to words when you click on two of them. |
| `W3_BAS_KAL_0340` | DE | DE „Morphäus hat dich reingetragen. Und den Kater, also, den hat er eher so am Stück gehalten.“<br>EN “Morphaeus carried you in. And the cat, well, he sort of held him at arm's length.” | 1, 6 | mittel | „am Stück gehalten“ besagt, dass Pixel ganz geblieben ist. Kalles nächster Satz handelt vom protestierenden Kater. Die englische Fassung liefert die spielbare Haltung. | Morphäus hat dich reingetragen. Und den Kater, also, den hat er mit ziemlich langen Armen vor sich hergetragen. |
| `W3_EING_MAX_0375` | DE + EN | DE „Die Buchsen leuchten im Takt, als würde das Labor durch die Kabel atmen. Ich muss da rein, also irgendwie in die Kabel.“<br>EN “The sockets glow in rhythm, as if the lab were breathing through the cables. I have to get in there, so somehow into the cables.” | 1, 2, 3 | mittel | Aus dem Labor als Ziel werden mitten im Satz die Kabel als Ziel. „also irgendwie in die Kabel“ klingt, als korrigiere Max gerade den Skripttext. Die pulsierenden Buchsen sollen seinen Blick lenken. | DE „Die Buchsen leuchten im Takt. Sieht aus, als würde das Labor durch die Kabel atmen. Toll. Jetzt muss ich rauskriegen, wie ich durch so ein Kabel ins Labor passe.“ EN “Those sockets pulse like the lab’s breathing through the cables. Great. Now I’ve got to work out how to squeeze down one of those cables and into the lab.” |
| `W3_BAS_MAX_0030` | EN | DE „Wo … Ein Wrack voller Kapseln und Kabel, und ein Typ mit Headset. Ich bin in irgendeinem Making-of gelandet.“<br>EN “Where … A wreck full of pods and cables, and a guy with a headset. I've ended up in some kind of making-of.” | 4, 5 | mittel | Englisches „making-of“ braucht hier einen Träger. Das deutsche Substantiv allein klingt wie ein abgebrochener Satz und die Filmset-Pointe verpufft. | Where … Pods and cables all over a wreck, some bloke in a headset. Have I wandered into the behind-the-scenes documentary? |
| `W3_NUD_MOR_0210` | EN | DE „Psst. Hier. Hinter der Säule. Bestell das Erkennungsgericht, dann wissen wir, dass du es bist.“<br>EN “Psst. Over here. Behind the pillar. Order the recognition dish, then we'll know it's you.” | 4, 7 | mittel | „recognition dish“ ist aus dem deutschen Kompositum gebaut. Die geheime Bestellung soll wie ein kulinarisches Losungswort klingen. | Psst. Over here, behind the pillar. Order the password special. That’s how we’ll know it’s you. |
| `W3_NUD_MAX_0220` | EN | DE „Welches Erkennungsgericht?“<br>EN “What recognition dish?” | 4, 7 | mittel | Max muss Morphäus’ Ausdruck hörbar aufgreifen. Sonst fällt seine Rückfrage auseinander. | The password special? What’s that? |
| `W3_HINT_PIX_0210` | EN | DE „Der Mann in der Strickjacke will ein Erkennungsgericht, der Koch kennt eine Zahl.“<br>EN “The man in the cardigan wants a recognition dish, the cook knows one number.” | 4, 7 | mittel | Im ersten Hinweis steht derselbe Ausdruck wie in Morphäus’ Auftrag. Die Zahl als zweite Spur muss offenbleiben. | The man in the cardigan wants the password special. The cook knows a number. |
| `W3_EING_MAX_0500` | EN | DE „Ein Gang unter der Stadt. Hinter mir Neon, vor mir Beton. Die Stadt hat einen Keller, und der Keller hat eine Tür.“<br>EN “A passage under the city. Neon behind me, concrete ahead. The city has a basement, and the basement has a door.” | 4, 7 | mittel | Für „Keller“ schreibt das Glossar „cellar“ vor. Die Wiederaufnahme am Schluss gehört zum Blick auf die Tür. | A passage under the city. Neon behind me, concrete ahead. Turns out the city’s got a cellar. And the cellar’s got a door. |
| `W3_EING_HAU_0010` | EN | DE „Servus, Bursche, habe die Ehre. Den Boden bitte nicht betreten, der ist frisch. Alles hier ist frisch. Ich wische seit neunzehn Jahren.“<br>EN “Servus, lad, at your service. Please keep off the floor, it's freshly mopped. Everything here is fresh. I've mopped for nineteen years.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | Greetings, lad, at your service. Please keep off the floor, it's freshly mopped. Everything here is fresh. I've mopped for nineteen years. |
| `W3_EING_HAU_0150` | EN | DE „Pfiat di, Bursche. Ich komme wieder. Also: Ich bleibe hier. Aber es klingt besser so.“<br>EN “Servus, lad. I'll be back. That is: I'm staying here. But it sounds better that way.” | 5, 7 | mittel | Der Abschied steht deutsch als „Pfiat“. EN führt hier erneut „Servus“ ein. Die Trennung vom programmierten Standardgruß lässt den anschließenden „I’ll be back“-Witz stehen. | Cheerio, lad. I'll be back. That is: I'm staying here. But it sounds better that way. |
| `W3_EING_HAU_0220` | EN | DE „Pfiat euch. Ich komme wieder. Diesmal stimmt es.“<br>EN “Servus, all. I'll be back. This time it's true.” | 5, 7 | mittel | Der Abschied steht deutsch als „Pfiat“. EN führt hier erneut „Servus“ ein. Die Trennung vom programmierten Standardgruß lässt den anschließenden „I’ll be back“-Witz stehen. | Cheerio, all. I'll be back. This time it's true. |
| `W3_EING_MAX_0280` | EN | DE „Ohne Öl quietscht er bei jedem Servus, und er merkt's nicht mal. Ich hör schon gar nicht mehr hin. Doch, tu ich.“<br>EN “Without oil he squeaks with every Servus, and he doesn't even notice. I've stopped listening. No, I haven't.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | Without oil he squeaks every time he says “Greetings”, and he doesn’t even notice. I’ve stopped listening. No, I haven’t. |
| `W3_ABS_HAU_0130` | EN | DE „Servus, Bursche. Mehr hab ich nicht im Programm. Servus ist bei mir Begrüßung, Abschied und Unterhaltung.“<br>EN “Servus, lad. That's all I have in my programme. Servus is my hello, my goodbye and my conversation.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | Greetings, lad. That’s all I’m programmed to say. Greetings is my hello, my goodbye and my entire conversation. |
| `W3_HINT_PIX_0080` | EN | DE „Noch eine Kammer. Laut M.U.T.T.I. die letzte. Ich zähle trotzdem mit.“<br>EN “One more chamber. The last one, according to M.O.T.H.E.R. I'm counting anyway.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | One more chamber. The last one, according to M.O.T.H.E.R. I am counting anyway. |
| `W3_HINT_PIX_0090` | EN | DE „Hinter Kammer 3 wird es warm. Da liegt der Kern, und M.U.T.T.I. wartet dort auf dich. Sie freut sich nicht.“<br>EN “It gets warm past chamber 3. That's the core, and M.O.T.H.E.R. is waiting for you there. She is not pleased.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | It gets warm past chamber 3. That is the core, and M.O.T.H.E.R. is waiting for you there. She is not pleased. |
| `W3_HINT_PIX_0100` | EN | DE „Aus dem Turm kommst du allein nicht raus. Ich stehe in der Basis direkt neben deiner Kapsel. Wechsel zu mir.“<br>EN “You won't get out of the tower on your own. I'm in the base, right next to your pod. Switch to me.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | You will not get out of the tower on your own. I am in the base, right next to your pod. Switch to me. |
| `W3_HINT_PIX_0360` | EN | DE „Nimm die rote. Zweimal in der Tasche anklicken, dann ist sie geschluckt.“<br>EN “Take the red one. Click it twice in your pocket, and it's swallowed.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | Take the red one. Click it twice in your pocket to swallow it. |
| `W3_HINT_PIX_1215` | EN | DE „Die Zelle ist jetzt kalt. Mehr musst du mit ihr nicht anstellen.“<br>EN “The cell is cold now. You don't need to do anything else to it.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | The cell is cold now. You do not need to do anything else to it. |
| `W3_HINT_PIX_1225` | EN | DE „Nimm sie. Sie beißt nicht mehr.“<br>EN “Take it. It doesn't bite any more.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | Take it. It does not bite any more. |
| `W3_HINT_PIX_1415` | EN | DE „Der Mann mit dem Schraubenzieher heißt Kalle. Er übersetzt Miau, sagt er, aber nur mit seiner Tabelle, und die ist weg.“<br>EN “The man with the screwdriver is called Kalle. He translates meow, he says, but only with his table, and that's gone.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | The man with the screwdriver is called Kalle. He translates meow, he says, but only with his table, and that is gone. |
| `W3_APO_MOR_0610` | EN | DE „Dann lass dich überraschen. Und wenn drüben ein Wecker klingelt: Steh auf. Ich bringe den Kater zu den anderen. Er wird sich äußern.“<br>EN “Then let yourself be surprised. And if an alarm clock rings over there: get up. I'll take the cat to the others. He'll express himself.” | 4, 5 | mittel | „let yourself be surprised“ ist eine wörtliche Aufforderung aus dem Deutschen, „express himself“ klingt nach einem Kunstprojekt. Der Mann verspricht, den Kater mitzunehmen, obwohl Pixel das gewiss kommentieren wird. Die Anweisung zum Wecker ist ein Rätselhinweis. | DE „Dann lass dich überraschen. Und wenn drüben ein Wecker klingelt: Steh auf. // Ich bringe den Kater zu den anderen. Er wird sich äußern.“ EN “You’ll find out soon enough. If you hear an alarm clock over there, get up. // I’ll take the cat to the others. I dare say he’ll have something to say about that.” |
| `W3_NUD_PIX_0390` | DE + EN | DE „Vier Nudeln. Er meint das tatsächlich wörtlich.“<br>EN “Four noodles. He actually means it literally.” | 2, 3 | niedrig | „tatsächlich wörtlich“ und „actually … literally“ erklären die bereits sichtbare Viererportion mit zwei Verstärkern. Pixels Herablassung hat hier einen konkreten Adressaten. | DE „Vier Nudeln. Bei diesem Herrn Vier sollte man offenbar jedes Wort auf die Goldwaage legen.“ EN “Four noodles. I see one must take Mr Four entirely at his word.” |

### 3. Muster-Liste KI-Klang

M.U.T.T.I.s Kundendienstformel in `W3_KERN_MUT_0060`, `W3_KERN_MUT_0200` und `W3_KERN_MUT_0610` soll wie eine Maschine klingen. Gerade das Stocken in der mittleren Variante macht den Defekt hörbar. Bei Max und Pixel sind die Erklärschleifen nach einem bereits verständlichen Vergleich anders zu bewerten.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Gegensatz mit „sondern“ oder „weder … noch“ | 2 | `W3_TURM_MAX_0550_2`, `W3_SIM_PIX_0910` |
| Korrektur als zweiter Satz („kein X. Das ist …“) | 15 | `W3_APO_AUT_0080`, `W3_APO_AUT_0120`, `W3_BAS_MAX_0700`, `W3_BAS_MAX_0825`, `W3_BAS_PIX_0830_2`, `W3_PIEP_KAL_0040`, `W3_SUPP_PIX_0070`, `W3_KAM1_MUT_0160`, `W3_KAM1_MUT_0490`, `W3_KAM1_MAX_0550`, `W3_KAM3_MAX_0085`, `W3_KAM3_MAX_0295`, `W3_KERN_PIX_0330`, `W3_KERN_MAX_0420`, `W3_ABS_MOR_0020` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 10 | `W3_TUER_SCH_0380`, `W3_BAS_PIX_0525_2`, `W3_BAS_PIX_0830_2`, `W3_PIEP_PIX_0250_2`, `W3_SUPP_VIE_0060`, `W3_KAM2_MUT_0010`, `W3_STR_PIX_0910`, `W3_KERN_PIX_0920`, `W3_HINT_PIX_0160`, `W3_HINT_PIX_9995_2` |
| Benennen als Pointe | 3 | `W3_TURM_PIX_0235_2`, `W3_EING_MAX_0480`, `W3_KAM2_MUT_0040` |
| Satzschluss als Rangfolge | 3 | `W3_ANK_PIX_0070_2`, `W3_TERM_MAX_0120`, `W3_HINT_PIX_0750` |
| Relativierender Zusatz | 3 | `W3_KUCH_PIX_0570_2`, `W3_EING_MAX_0375`, `W3_HINT_PIX_1110_2` |
| Objektansage „Ein/e … . Das/Der/Die/Es …“ | 11 | `W3_STR_MAX_0010`, `W3_STR_MAX_0180`, `W3_STR_MAX_0210`, `W3_NUD_MAX_0540`, `W3_SIM_MAX_0330`, `W3_KUCH_MAX_0510`, `W3_KUCH_MAX_0640`, `W3_KUCH_MAX_0650`, `W3_KUCH_MAX_0745`, `W3_EING_MAX_0420`, `W3_KERN_MAX_0560` |
| Gefilterte Einschätzung als Schluss („ich glaube, …“) nach einem Satz | 7 | `W3_SOFA_MAX_0550`, `W3_KUCH_MAX_0740`, `W3_KUCH_MAX_0755`, `W3_TERM_KAL_0190`, `W3_EING_MAX_0490_2`, `W3_EING_MAX_0560`, `W3_SUPP_MAX_0010` |
| Satzinternes Etikett mit Doppelpunkt | 86 | `W3_STR_MAX_0285`, `W3_STR_DEC_0290`, `W3_NUD_MOR_0420`, `W3_NUD_MOR_0470`, `W3_TEST_DEC_0050`, `W3_TEST_PIX_0400`, `W3_TEST_DEC_0330`, `W3_APO_AUT_0120`, `W3_APO_AUT_0130`, `W3_APO_PIX_0230`, `W3_APO_MOR_0420`, `W3_APO_MOR_0610`, `W3_APO_AUT_0630`, `W3_SIM_PIX_0190`, `W3_SIM_MAX_0280`, `W3_TUER_MAX_0170`, `W3_TUER_MAX_0320`, `W3_KUCH_MAX_0150`, `W3_KUCH_RAD_0230`, `W3_KUCH_ORA_0290`, `W3_KUCH_ORA_0350`, `W3_KUCH_MAX_0560`, `W3_KUCH_MAX_0645`, `W3_KUCH_MAX_0750`, `W3_TURM_MAX_0314`, `W3_TURM_MAX_0330`, `W3_TURM_MAX_0390`, `W3_TURM_MAX_0460`, `W3_TURM_MAX_0480`, `W3_TERM_MAX_0050`, `W3_TERM_KAL_0140`, `W3_TERM_KAL_0170`, `W3_TERM_KAL_0190`, `W3_TERM_KAL_0290`, `W3_TERM_KAL_0320`, `W3_BAS_NAR_0070`, `W3_BAS_PIX_1340_2`, `W3_BAS_MAX_0570`, `W3_BAS_PIX_0610_2`, `W3_BAS_PIX_0625`, `W3_BAS_PIX_0625_2`, `W3_BAS_PIX_0640`, `W3_BAS_MAX_0660`, `W3_BAS_MAX_0820`, `W3_PIEP_PIX_0110`, `W3_PIEP_PIX_0180`, `W3_PIEP_MAX_0225`, `W3_PIEP_PIX_0250`, `W3_EING_HAU_0050`, `W3_EING_HAU_0050_2`, `W3_EING_HAU_0080_2`, `W3_EING_HAU_0150`, `W3_EING_MAX_0240`, `W3_EING_PIX_0270`, `W3_EING_MAX_0330`, `W3_EING_HAU_0360`, `W3_EING_MAX_0377`, `W3_EING_MAX_0480`, `W3_KAM1_MAX_0075`, `W3_KAM1_NAR_0090_2`, `W3_KAM1_MAX_0330`, `W3_KAM1_MAX_0370`, `W3_KAM2_MAX_0150`, `W3_KERN_MUT_0060`, `W3_KERN_MAX_0190`, `W3_KERN_MUT_0200`, `W3_KERN_MUT_0240`, `W3_KERN_MUT_0260`, `W3_KERN_MUT_0280`, `W3_KERN_MAX_0420`, `W3_KERN_MAX_0430`, `W3_KERN_PIX_0510_2`, `W3_KERN_MUT_0610`, `W3_ENDE_HAU_0070`, `W3_APO_PIX_1010`, `W3_EING_PIX_1030`, `W3_HINT_PIX_0160`, `W3_HINT_PIX_0350_2`, `W3_HINT_PIX_0430`, `W3_HINT_PIX_0630_2`, `W3_HINT_PIX_0760`, `W3_HINT_PIX_0990`, `W3_HINT_PIX_1000`, `W3_HINT_PIX_1220`, `W3_HINT_PIX_1220_2`, `W3_HINT_PIX_1230_2` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 50 | `W3_NUD_VIE_0680`, `W3_NUD_MOR_0210`, `W3_NUD_VIE_0290`, `W3_NUD_MOR_0350`, `W3_TEST_DEC_0120`, `W3_TEST_DEC_0140`, `W3_TEST_DEC_0190`, `W3_TEST_DEC_0210`, `W3_APO_AUT_0120`, `W3_APO_PIX_0450`, `W3_SOFA_MAX_0550`, `W3_KUCH_KUC_0615`, `W3_TURM_MAX_0100`, `W3_TERM_MAX_0035`, `W3_TERM_MAX_0120`, `W3_TERM_PIX_0130`, `W3_TERM_PIX_0160`, `W3_BAS_KAL_0040`, `W3_BAS_MAX_0060`, `W3_BAS_MAX_1410`, `W3_BAS_MAX_0620`, `W3_PIEP_PIX_0010`, `W3_PIEP_PIE_0060`, `W3_PIEP_PIE_0100`, `W3_PIEP_KAL_0190`, `W3_EING_HAU_0220`, `W3_EING_MAX_0320`, `W3_SUPP_VIE_0020`, `W3_SUPP_VIE_0040`, `W3_SUPP_VIE_0100`, `W3_KAM1_MUT_0050`, `W3_KAM1_MAX_0610`, `W3_KAM3_MUT_0090`, `W3_KAM3_MAX_0320`, `W3_KERN_MUT_0120`, `W3_KERN_MAX_0230`, `W3_KERN_MAX_0420`, `W3_KERN_PIX_0460`, `W3_KERN_MAX_0470`, `W3_KERN_MAX_0580`, `W3_TURM_PIX_0910`, `W3_ABS_VIE_0060`, `W3_ABS_ORA_0080`, `W3_ABS_KAL_0110`, `W3_STR_PIX_1030_2`, `W3_BAS_PIX_1060`, `W3_BAS_PIX_1150`, `W3_HINT_PIX_0420`, `W3_HINT_PIX_0720_2`, `W3_HINT_PIX_0810` |
| Dreierliste mit drei artikulierten Gliedern | 2 | `W3_ANK_PIX_0070`, `W3_KERN_PIX_0220_2` |
| „Und zwar“ als nachgeschobene Präzisierung | 13 | `W3_ANK_PIX_0030_2`, `W3_STR_MAX_0180`, `W3_NUD_PIX_0500`, `W3_TEST_PIX_0340_2`, `W3_TUER_SCH_0340`, `W3_BAS_PIX_0140`, `W3_BAS_PIX_0650`, `W3_BAS_PIX_0720`, `W3_EING_MAX_0495`, `W3_KAM3_MAX_0055`, `W3_KAM3_MAX_0220`, `W3_KERN_PIX_0350_2`, `W3_ABS_SCH_0090` |
| Zweite Sprechhälfte mit „das ist ein/e …“ nach Punkt | 18 | `W3_NUD_MOR_0530`, `W3_TEST_DEC_0140`, `W3_TEST_MAX_0380`, `W3_APO_AUT_0080`, `W3_APO_AUT_0120`, `W3_KUCH_ORA_0430_2`, `W3_TURM_MAX_0060`, `W3_BAS_PIX_0020`, `W3_BAS_MAX_0620`, `W3_BAS_MAX_0735`, `W3_BAS_MAX_0825`, `W3_PIEP_PIX_0010_2`, `W3_EING_HAU_0110_2`, `W3_KAM2_MAX_0100`, `W3_KERN_MAX_0600_2`, `W3_ABS_MOR_0020`, `W3_STR_PIX_1100`, `W3_HINT_PIX_1000` |
| Abgesetzter Einwand „Zumindest / Jedenfalls …“ | 5 | `W3_SIM_MAX_0328`, `W3_TURM_MAX_0300`, `W3_KAM1_MAX_0360`, `W3_KAM3_MAX_0250`, `W3_KERN_PIX_0030_2` |
| Beobachtung mit „als hätte / als würde …“ | 20 | `W3_STR_MAX_0040`, `W3_STR_MAX_0280`, `W3_STR_MAX_0310`, `W3_SIM_MAX_0030`, `W3_TUER_MAX_0250`, `W3_KUCH_MAX_0510`, `W3_KUCH_MAX_0655`, `W3_TURM_MAX_0230`, `W3_TURM_MAX_0440`, `W3_TURM_MAX_0510`, `W3_TERM_MAX_0030`, `W3_TERM_PIX_0310_2`, `W3_BAS_MAX_0800`, `W3_EING_MAX_0315`, `W3_EING_MAX_0375`, `W3_KAM2_PIX_0160_2`, `W3_KERN_MAX_0020_2`, `W3_KERN_MAX_0570`, `W3_ENDE_NAR_0010_2`, `W3_HINT_PIX_0150` |
| Gegensatz in zwei parallel eröffneten Sätzen („Das ist … Das ist …“) | 4 | `W3_NUD_MOR_0626`, `W3_APO_AUT_0080`, `W3_APO_AUT_0120`, `W3_PIEP_KAL_0040` |
| Einzelwort bzw. Wendung „irgendwie“ | 2 | `W3_EING_MAX_0375`, `W3_HINT_PIX_1110_2` |
| Wiederkehrender Auftakt „der mann mit dem …“ | 4 | `W3_STR_PIX_0920`, `W3_HINT_PIX_0020`, `W3_HINT_PIX_0110`, `W3_HINT_PIX_1415` |
| Wiederkehrender Auftakt „das habe ich leider …“ | 3 | `W3_KERN_MUT_0060`, `W3_KERN_MUT_0200`, `W3_KERN_MUT_0610` |
| Wiederkehrender Auftakt „die tür zur nächsten …“ | 3 | `W3_KAM2_MAX_0300`, `W3_KAM2_MAX_0305`, `W3_HINT_PIX_0070` |
| Wiederkehrender Auftakt „ich hab dir alles …“ | 3 | `W3_ABS_ORA_0070`, `W3_ABS_KAL_0110`, `W3_ABS_HAU_0140` |
| Wiederkehrender Auftakt „was ist mit dem …“ | 3 | `W3_NUD_MAX_0550`, `W3_TEST_MAX_0060`, `W3_KUCH_MAX_0110` |
| Wiederkehrender Auftakt „zurücksetzen wie bei allen …“ | 3 | `W3_KAM1_MUT_0560`, `W3_KAM2_MUT_0220`, `W3_KAM3_MUT_0260` |
| Wiederkehrender Auftakt „aber nur einer von …“ | 2 | `W3_ENDE_PIX_0020_2`, `W3_ENDE_PIX_0022_2` |
| Wiederkehrender Auftakt „auf dem sockel ist …“ | 2 | `W3_KAM2_MAX_0185`, `W3_KERN_MAX_0565` |
| Wiederkehrender Auftakt „das plakat riecht nach …“ | 2 | `W3_STR_PIX_1100`, `W3_BAS_PIX_1140` |
| Wiederkehrender Auftakt „das portalgerät auf den …“ | 2 | `W3_KAM1_MAX_0580`, `W3_KAM2_MAX_0230` |
| Wiederkehrender Auftakt „der automat in der …“ | 2 | `W3_STR_MAX_0285`, `W3_NUD_MOR_0460` |
| Wiederkehrender Auftakt „der rostige eimer in …“ (gleicher Wortlaut) | 2 | `W3_HINT_PIX_1410_2`, `W3_HINT_PIX_1415_2` |
| Wiederkehrender Auftakt „die tür ist jetzt …“ | 2 | `W3_TUER_MAX_0250`, `W3_KAM3_MAX_0190` |
| Wiederkehrender Auftakt „die zelle ist kalt …“ | 2 | `W3_KERN_MAX_0450`, `W3_BAS_PIX_1170` |
| Wiederkehrender Auftakt „du hast sie und …“ | 2 | `W3_ENDE_PIX_0020`, `W3_ENDE_PIX_0022` |
| Wiederkehrender Auftakt „ein einhorn aus papier …“ | 2 | `W3_STR_MAX_0130`, `W3_STR_PIX_0135` |
| Wiederkehrender Auftakt „ein keks mit zettel …“ | 2 | `W3_EING_HAU_0540`, `W3_BAS_PIX_1160` |
| Wiederkehrender Auftakt „er weint in die …“ | 2 | `W3_SUPP_PIX_0070`, `W3_STR_PIX_1040` |
| Wiederkehrender Auftakt „er wischt im kreis …“ | 2 | `W3_EING_PIX_0525`, `W3_EING_PIX_0910` |
| Wiederkehrender Auftakt „gehen sie ruhig ich …“ | 2 | `W3_TUER_SCH_0120`, `W3_KAM3_TUR_0170` |
| Wiederkehrender Auftakt „ich bin eine kopie …“ | 2 | `W3_TURM_SCH_0360`, `W3_TURM_SCH_0560` |
| Wiederkehrender Auftakt „ich geh dann mal …“ (gleicher Wortlaut) | 2 | `W3_NUD_MAX_0130`, `W3_EING_MAX_0140` |
| Wiederkehrender Auftakt „ich hab ein déjà …“ | 2 | `W3_APO_MAX_0090`, `W3_APO_MAX_0110` |
| Wiederkehrender Auftakt „ich habe vier pfoten …“ | 2 | `W3_NUD_PIX_0650`, `W3_KAM3_PIX_0280_2` |
| Wiederkehrender Auftakt „ich stell mich drauf …“ | 2 | `W3_KAM1_MAX_0315`, `W3_KAM1_MAX_0320` |
| Wiederkehrender Auftakt „in einer anderen testkammer …“ | 2 | `W3_KAM2_MUT_0270`, `W3_KERN_MUT_0240` |
| Wiederkehrender Auftakt „kein tausch mehr übrig …“ | 2 | `W3_TUER_MAX_0290`, `W3_KERN_MAX_0470` |
| Wiederkehrender Auftakt „nur das original kann …“ | 2 | `W3_TURM_SCH_0110`, `W3_HINT_PIX_0610` |
| Wiederkehrender Auftakt „regel 1 testpersonen sind …“ | 2 | `W3_TURM_MAX_0470`, `W3_KERN_MAX_0110` |
| Wiederkehrender Auftakt „regel 3 zucker ist …“ | 2 | `W3_KERN_MAX_0150`, `W3_KERN_MAX_0250` |
| Wiederkehrender Auftakt „was ist das für …“ | 2 | `W3_NUD_MAX_0410`, `W3_KUCH_MAX_0300` |
| Wiederkehrender Auftakt „was weißt du über …“ | 2 | `W3_KUCH_MAX_0340`, `W3_BAS_MAX_0380` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Negative Gegenüberstellung mit „not … but“, „neither … nor“ oder „not X, [it is] Y“ | 7 | `W3_STR_PIX_0230_2`, `W3_APO_PIX_0170`, `W3_KUCH_PIX_0630_2`, `W3_TURM_SCH_0030`, `W3_TURM_MAX_0550_2`, `W3_TERM_PIX_0300`, `W3_SIM_PIX_0910` |
| Korrektur als zweiter Satz | 9 | `W3_ANK_PIX_0090`, `W3_APO_AUT_0080`, `W3_APO_AUT_0120`, `W3_KUCH_PIX_0250_2`, `W3_TERM_KAL_0290`, `W3_BAS_PIX_0630_2`, `W3_KAM2_PIX_0070`, `W3_KERN_PIX_0330`, `W3_HINT_PIX_0050_2` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 5 | `W3_TUER_SCH_0380`, `W3_BAS_PIX_0525_2`, `W3_KERN_PIX_0920`, `W3_HINT_PIX_0160`, `W3_HINT_PIX_9995_2` |
| Benennen als Pointe | 6 | `W3_APO_PIX_0200_2`, `W3_TURM_PIX_0235_2`, `W3_BAS_PIX_1400`, `W3_EING_MAX_0480`, `W3_KAM2_MUT_0040`, `W3_STR_PIX_1060` |
| Satzschluss als Rangfolge | 2 | `W3_ANK_PIX_0070_2`, `W3_TERM_MAX_0120` |
| Relativierender Zusatz | 8 | `W3_NUD_MAX_0410`, `W3_NUD_MAX_0480`, `W3_KUCH_MAX_0300`, `W3_KUCH_PIX_0570_2`, `W3_BAS_MAX_0030`, `W3_BAS_KAL_0340`, `W3_EING_MAX_0375`, `W3_KERN_MAX_0410_2` |
| Objektansage „A/An … . It/This/That …“ | 17 | `W3_STR_MAX_0100`, `W3_STR_MAX_0180`, `W3_STR_MAX_0210`, `W3_SIM_MAX_0210`, `W3_SIM_MAX_0330`, `W3_KUCH_MAX_0510`, `W3_KUCH_MAX_0600`, `W3_KUCH_MAX_0640`, `W3_KUCH_MAX_0650`, `W3_KUCH_MAX_0670`, `W3_TURM_MAX_0280`, `W3_TURM_MAX_0312`, `W3_BAS_MAX_0585`, `W3_PIEP_MAX_0290`, `W3_KAM3_MAX_0080`, `W3_KERN_MUT_0300`, `W3_INV_MAX_0090` |
| Gefilterte Einschätzung als Schluss nach einem Satz | 9 | `W3_SOFA_MAX_0550`, `W3_KUCH_MAX_0585`, `W3_KUCH_MAX_0740`, `W3_TURM_MAX_0215`, `W3_TERM_KAL_0190`, `W3_EING_MAX_0370`, `W3_EING_MAX_0490_2`, `W3_EING_MAX_0560`, `W3_SUPP_MAX_0010` |
| Satzinternes Etikett mit Doppelpunkt | 81 | `W3_STR_MAX_0285`, `W3_STR_DEC_0290`, `W3_NUD_MOR_0420`, `W3_NUD_MOR_0470`, `W3_TEST_DEC_0050`, `W3_TEST_PIX_0400`, `W3_TEST_DEC_0330`, `W3_APO_AUT_0120`, `W3_APO_AUT_0130`, `W3_APO_PIX_0230`, `W3_APO_MOR_0420`, `W3_APO_MOR_0610`, `W3_APO_AUT_0630`, `W3_SIM_PIX_0190`, `W3_SIM_MAX_0280`, `W3_TUER_MAX_0170`, `W3_TUER_MAX_0320`, `W3_KUCH_RAD_0230`, `W3_KUCH_ORA_0350`, `W3_KUCH_MAX_0560`, `W3_KUCH_MAX_0645`, `W3_KUCH_MAX_0750`, `W3_TURM_MAX_0314`, `W3_TURM_MAX_0390`, `W3_TURM_MAX_0460`, `W3_TURM_MAX_0480`, `W3_TERM_MAX_0050`, `W3_TERM_KAL_0140`, `W3_TERM_KAL_0170`, `W3_TERM_KAL_0190`, `W3_TERM_KAL_0290`, `W3_TERM_KAL_0320`, `W3_BAS_NAR_0070`, `W3_BAS_PIX_1340_2`, `W3_BAS_MAX_0570`, `W3_BAS_PIX_0610_2`, `W3_BAS_PIX_0625`, `W3_BAS_PIX_0625_2`, `W3_BAS_PIX_0640`, `W3_BAS_MAX_0660`, `W3_BAS_MAX_0820`, `W3_BAS_MAX_0950`, `W3_PIEP_PIX_0110`, `W3_PIEP_PIX_0180`, `W3_PIEP_MAX_0225`, `W3_PIEP_PIX_0250`, `W3_EING_HAU_0050`, `W3_EING_HAU_0050_2`, `W3_EING_HAU_0080_2`, `W3_EING_HAU_0150`, `W3_EING_MAX_0240`, `W3_EING_PIX_0270`, `W3_EING_MAX_0330`, `W3_EING_HAU_0360`, `W3_EING_MAX_0480`, `W3_KAM1_MAX_0075`, `W3_KAM1_NAR_0090_2`, `W3_KAM1_MAX_0370`, `W3_KAM2_MAX_0150`, `W3_KERN_MUT_0060`, `W3_KERN_MAX_0190`, `W3_KERN_MUT_0200`, `W3_KERN_MUT_0240`, `W3_KERN_MUT_0260`, `W3_KERN_MUT_0280`, `W3_KERN_MAX_0420`, `W3_KERN_PIX_0510_2`, `W3_KERN_MUT_0610`, `W3_ENDE_HAU_0070`, `W3_APO_PIX_1010`, `W3_EING_PIX_1030`, `W3_HINT_PIX_0160`, `W3_HINT_PIX_0350_2`, `W3_HINT_PIX_0430`, `W3_HINT_PIX_0630_2`, `W3_HINT_PIX_0760`, `W3_HINT_PIX_0990`, `W3_HINT_PIX_1000`, `W3_HINT_PIX_1220`, `W3_HINT_PIX_1220_2`, `W3_HINT_PIX_1230_2` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 48 | `W3_NUD_VIE_0680`, `W3_NUD_MOR_0210`, `W3_NUD_VIE_0290`, `W3_NUD_MOR_0350`, `W3_TEST_DEC_0120`, `W3_TEST_DEC_0140`, `W3_TEST_DEC_0190`, `W3_TEST_DEC_0210`, `W3_APO_AUT_0120`, `W3_SOFA_MAX_0510`, `W3_SOFA_MAX_0550`, `W3_SIM_MAX_0320`, `W3_TUER_TUR_0240`, `W3_KUCH_KUC_0615`, `W3_KUCH_MAX_0725`, `W3_TERM_MAX_0035`, `W3_TERM_KAL_0090`, `W3_TERM_MAX_0120`, `W3_TERM_PIX_0130`, `W3_TERM_PIX_0160`, `W3_BAS_MAX_0060`, `W3_BAS_REB_0180`, `W3_BAS_MAX_1410`, `W3_BAS_MAX_0620`, `W3_BAS_MAX_0895`, `W3_PIEP_PIX_0010`, `W3_PIEP_PIE_0060`, `W3_PIEP_PIE_0100`, `W3_PIEP_KAL_0190`, `W3_EING_MAX_0320`, `W3_SUPP_VIE_0020`, `W3_SUPP_VIE_0040`, `W3_SUPP_VIE_0100`, `W3_KAM3_MUT_0090`, `W3_KAM3_MAX_0320`, `W3_KERN_MUT_0120`, `W3_KERN_MAX_0230`, `W3_KERN_MUT_0260`, `W3_KERN_MAX_0420`, `W3_KERN_PIX_0460`, `W3_KERN_MAX_0470`, `W3_KERN_MAX_0580`, `W3_TURM_PIX_0910`, `W3_ABS_DEC_0030`, `W3_ABS_VIE_0060`, `W3_ABS_KAL_0110`, `W3_BAS_PIX_1150`, `W3_HINT_PIX_0420` |
| „That is all / that’s all“ als Abschluss | 2 | `W3_APO_MOR_0440`, `W3_ABS_HAU_0130` |
| Zweite Sprechhälfte mit „that is / that’s a/the …“ | 19 | `W3_NUD_MOR_0530`, `W3_TEST_DEC_0140`, `W3_TEST_MAX_0380`, `W3_APO_AUT_0080`, `W3_APO_AUT_0120`, `W3_SOFA_MAX_0500`, `W3_KUCH_ORA_0430_2`, `W3_BAS_PIX_0020`, `W3_BAS_KAL_0480`, `W3_BAS_MAX_0620`, `W3_BAS_MAX_0670`, `W3_BAS_MAX_0825`, `W3_EING_HAU_0110_2`, `W3_KAM2_MAX_0100`, `W3_KERN_MAX_0600_2`, `W3_ABS_MOR_0020`, `W3_STR_PIX_1100`, `W3_HINT_PIX_0090`, `W3_HINT_PIX_1000` |
| Abgesetzter Einwand „At least / Anyway …“ | 6 | `W3_NUD_MAX_0090`, `W3_SIM_MAX_0328`, `W3_TURM_MAX_0300`, `W3_TURM_MAX_0530_2`, `W3_KAM1_MAX_0360`, `W3_KAM3_MAX_0250` |
| Beobachtung mit „as if / as though …“ | 15 | `W3_STR_MAX_0040`, `W3_STR_MAX_0285`, `W3_NUD_MOR_0230`, `W3_APO_MAX_0160`, `W3_SIM_MAX_0225`, `W3_KUCH_MAX_0650`, `W3_KUCH_MAX_0670`, `W3_KUCH_MAX_0790`, `W3_TURM_MAX_0230`, `W3_EING_MAX_0375`, `W3_KERN_MAX_0020_2`, `W3_KERN_MAX_0570`, `W3_BAS_PIX_1050`, `W3_HINT_PIX_0510_2`, `W3_HINT_PIX_0760_2` |
| Gegensatz in zwei parallel eröffneten Sätzen | 7 | `W3_APO_AUT_0080`, `W3_APO_AUT_0120`, `W3_SOFA_MAX_0510`, `W3_KUCH_MAX_0515`, `W3_BAS_PIX_0630_2`, `W3_EING_PIX_0400_2`, `W3_KAM2_MUT_0040` |
| Einzelwort bzw. Wendung „kind of“ | 4 | `W3_NUD_MAX_0410`, `W3_NUD_MAX_0480`, `W3_KUCH_MAX_0300`, `W3_BAS_MAX_0030` |
| Einzelwort bzw. Wendung „sort of“ | 2 | `W3_BAS_KAL_0340`, `W3_KERN_MAX_0410_2` |
| Wiederkehrender Auftakt „the man in the …“ | 4 | `W3_STR_PIX_0920`, `W3_HINT_PIX_0020`, `W3_HINT_PIX_0110`, `W3_HINT_PIX_0210` |
| Wiederkehrender Auftakt „a cookie with a …“ | 3 | `W3_BAS_PIX_0910`, `W3_EING_HAU_0540`, `W3_BAS_PIX_1160` |
| Wiederkehrender Auftakt „he mops in circles …“ | 3 | `W3_EING_MAX_0520`, `W3_EING_PIX_0525`, `W3_EING_PIX_0910` |
| Wiederkehrender Auftakt „resetting as with all …“ | 3 | `W3_KAM1_MUT_0560`, `W3_KAM2_MUT_0220`, `W3_KAM3_MUT_0260` |
| Wiederkehrender Auftakt „sorry i didn't catch …“ | 3 | `W3_KERN_MUT_0060`, `W3_KERN_MUT_0200`, `W3_KERN_MUT_0610` |
| Wiederkehrender Auftakt „the cell is cold …“ | 3 | `W3_KERN_MAX_0450`, `W3_BAS_PIX_1170`, `W3_HINT_PIX_1215` |
| Wiederkehrender Auftakt „the door to the …“ | 3 | `W3_KAM2_MAX_0300`, `W3_KAM2_MAX_0305`, `W3_HINT_PIX_0070` |
| Wiederkehrender Auftakt „back to the street …“ | 2 | `W3_APO_MAX_0310`, `W3_EING_MAX_0580` |
| Wiederkehrender Auftakt „boxes and behind them …“ | 2 | `W3_APO_PIX_0240`, `W3_APO_MAX_0250` |
| Wiederkehrender Auftakt „but only one of …“ | 2 | `W3_ENDE_PIX_0020_2`, `W3_ENDE_PIX_0022_2` |
| Wiederkehrender Auftakt „circle to red triangle …“ | 2 | `W3_TERM_MAX_0120`, `W3_HINT_PIX_0750` |
| Wiederkehrender Auftakt „hang on if i …“ | 2 | `W3_TUER_MAX_0150`, `W3_BAS_MAX_0130` |
| Wiederkehrender Auftakt „he is crying into …“ | 2 | `W3_SUPP_PIX_0070`, `W3_STR_PIX_1040` |
| Wiederkehrender Auftakt „i am a copy …“ | 2 | `W3_TURM_SCH_0360`, `W3_TURM_SCH_0560` |
| Wiederkehrender Auftakt „i have four paws …“ | 2 | `W3_NUD_PIX_0650`, `W3_KAM3_PIX_0280_2` |
| Wiederkehrender Auftakt „i stand on it …“ | 2 | `W3_KAM1_MAX_0315`, `W3_KAM1_MAX_0320` |
| Wiederkehrender Auftakt „i'll be off then …“ (gleicher Wortlaut) | 2 | `W3_NUD_MAX_0130`, `W3_EING_MAX_0140` |
| Wiederkehrender Auftakt „i'm having déjà vu …“ | 2 | `W3_APO_MAX_0090`, `W3_APO_MAX_0110` |
| Wiederkehrender Auftakt „i'm looking for a …“ | 2 | `W3_SIM_MAX_0145`, `W3_KUCH_MAX_0725` |
| Wiederkehrender Auftakt „i've told you everything …“ | 2 | `W3_ABS_ORA_0070`, `W3_ABS_HAU_0140` |
| Wiederkehrender Auftakt „in another test chamber …“ | 2 | `W3_KAM2_MUT_0270`, `W3_KERN_MUT_0240` |
| Wiederkehrender Auftakt „no swaps left and …“ | 2 | `W3_TURM_MAX_0530`, `W3_KERN_MAX_0470` |
| Wiederkehrender Auftakt „only the original can …“ | 2 | `W3_TURM_SCH_0110`, `W3_HINT_PIX_0610` |
| Wiederkehrender Auftakt „or switch to me …“ | 2 | `W3_HINT_PIX_1220_2`, `W3_HINT_PIX_1230_2` |
| Wiederkehrender Auftakt „portal device on the …“ | 2 | `W3_KAM1_MAX_0580`, `W3_KAM3_MAX_0320` |
| Wiederkehrender Auftakt „rule 1 test subjects …“ | 2 | `W3_TURM_MAX_0470`, `W3_KERN_MAX_0110` |
| Wiederkehrender Auftakt „rule 3 sugar is …“ | 2 | `W3_KERN_MAX_0150`, `W3_KERN_MAX_0250` |
| Wiederkehrender Auftakt „she used to be …“ | 2 | `W3_NUD_MOR_0520`, `W3_BAS_KAL_0390` |
| Wiederkehrender Auftakt „that was grandpa in …“ | 2 | `W3_PIEP_MAX_0140`, `W3_KAM1_MAX_0120` |
| Wiederkehrender Auftakt „the machine in the …“ | 2 | `W3_STR_MAX_0285`, `W3_NUD_MOR_0460` |
| Wiederkehrender Auftakt „the poster smells of …“ | 2 | `W3_STR_PIX_1100`, `W3_BAS_PIX_1140` |
| Wiederkehrender Auftakt „the rusty bucket in …“ | 2 | `W3_HINT_PIX_1410_2`, `W3_HINT_PIX_1415_2` |
| Wiederkehrender Auftakt „what about the cat …“ | 2 | `W3_NUD_MAX_0550`, `W3_TEST_MAX_0060` |
| Wiederkehrender Auftakt „what do you know …“ | 2 | `W3_KUCH_MAX_0340`, `W3_BAS_MAX_0380` |
| Wiederkehrender Auftakt „you have it and …“ | 2 | `W3_ENDE_PIX_0020`, `W3_ENDE_PIX_0022` |

### 4. Wortspiele und Pointen im Englischen

- `W3_BAS_MAX_0030`. Englisches „making-of“ braucht hier einen Träger. Das deutsche Substantiv allein klingt wie ein abgebrochener Satz und die Filmset-Pointe verpufft. Sprechfassung bzw. UI-Text: Where … Pods and cables all over a wreck, some bloke in a headset. Have I wandered into the behind-the-scenes documentary?

- `W3_EING_HAU_0010`, `W3_EING_MAX_0280`, `W3_ABS_HAU_0130`. Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. Die vollständigen Ersatzzeilen stehen jeweils beim gleichnamigen Take in der Fundtabelle.

- `W3_EING_HAU_0150`, `W3_EING_HAU_0220`. Der Abschied steht deutsch als „Pfiat“. EN führt hier erneut „Servus“ ein. Die Trennung vom programmierten Standardgruß lässt den anschließenden „I’ll be back“-Witz stehen. Die vollständigen Ersatzzeilen stehen jeweils beim gleichnamigen Take in der Fundtabelle.

- `W3_APO_MOR_0610`. „let yourself be surprised“ ist eine wörtliche Aufforderung aus dem Deutschen, „express himself“ klingt nach einem Kunstprojekt. Der Mann verspricht, den Kater mitzunehmen, obwohl Pixel das gewiss kommentieren wird. Die Anweisung zum Wecker ist ein Rätselhinweis. Sprechfassung bzw. UI-Text: DE „Dann lass dich überraschen. Und wenn drüben ein Wecker klingelt: Steh auf. // Ich bringe den Kater zu den anderen. Er wird sich äußern.“ EN “You’ll find out soon enough. If you hear an alarm clock over there, get up. // I’ll take the cat to the others. I dare say he’ll have something to say about that.”

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Modelle des Hausmeisters | 08/15 | 08/15 | Modell 08/15 / Model 08/15, die Nummer allein im erklärenden Dialog. |
| Hausmeistergruß | Servus · Pfiat di · Pfiat euch | Servus | Für Servus gilt Greetings. „Pfiat“ ist in DE ein eigenes Abschiedswort. |
| Werbepause / ad break | Werbeblock | ad break | Für die Unterbrechung ad break. Figurenname gesondert geführt. |
| M.U.T.T.I. / M.O.T.H.E.R. | M.U.T.T.I. | M.O.T.H.E.R. | Beide Akronyme mit Punkten. |
| Herr Vier / Mr Four | Herr Vier · Herrn Vier | Mr Four | Herrn ist Beugung. Mr ohne Punkt. |
| Dosenöffner / tin opener | Dosenöffner | tin opener | Für die Handkurbel tin opener, elektrische Variante mit electric. |
| Dose und Thunfischdose | Dose | tin | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Antenne / aerial | Antennen | antennae | TV-Antenne aerial, Kleiderbügel coat hanger, die Fühler der Maschine antennae. |
| Pastille / lozenge | Pastille · Pastillen | lozenge · lozenges | Unterschied zwischen Automat und Inhalt erhalten. |
| Keller / cellar | Keller | basement | Für den Ort cellar, für das Archiv cellar archive. |
| Erkennungsgericht | Erkennungsgericht | recognition dish | Für Geheimauftrag, Rückfrage und Hilfe gemeinsam password special. |
| Ewige Energiezelle | Ewige Energiezelle | Eternal Energy Cell | Als benanntes Artefakt Eternal Energy Cell. |
| Code-Sicht | Code-Sicht | code view · Code view | Gleicher Ausdruck am Rätsel und in den Hinweisen. |
| Oma und Orakel | Oma · Omas | Granny · Granny's · granny · Grandma's | Familie Grandma, Orakel Granny. Verwandtschaftsbezeichnung grandmother ist im Satz möglich. |
| Opa und Großvater | Opa · Opas · Großvater | Grandpa · Grandpa's · grandpa · grandfather | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Kalle | kalle · Kalle · Kalles | kalle · Kalle · Kalle's | Eigennamen in beiden Sprachen beibehalten. |
| Pixel | Pixel | Pixel · Pixel's | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max | Max · Max's | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Wohnzimmer | Living room | `UI_RAUM_WOHNZIMMER` | UI-Form beibehalten. |
| Dachboden | Attic | `UI_RAUM_DACHBODEN` | UI-Form beibehalten. |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Sofa | Sofa | `UI_OBJ_SOFA` | UI-Form beibehalten. |
| Fenster | Window | `UI_OBJ_FENSTER` | UI-Form beibehalten. |
| Treppe | Stairs | `UI_OBJ_TREPPE` | UI-Form beibehalten. |
| Kalender | Calendar | `UI_OBJ_KALENDER` | UI-Form beibehalten. |
| Kochbuch | Cookbook | `UI_OBJ_KOCHBUCH` | UI-Form beibehalten. |
| Toaster | Toaster | `UI_OBJ_TOASTER` | UI-Form beibehalten. |
| Dosenöffner | Tin opener | `UI_OBJ_DOSENOEFFNER` | UI-Form beibehalten. |
| Notizbuch | Notebook | `UI_OBJ_NOTIZBUCH` | UI-Form beibehalten. |
| Huhn | Chicken | `UI_OBJ_HUHN` | UI-Form beibehalten. |
| Kochlöffel | Wooden spoon | `UI_OBJ_KOCHLOEFFEL` | UI-Form beibehalten. |
| Eimer | Bucket | `UI_OBJ_EIMER` | UI-Form beibehalten. |
| Häuser | Houses | `UI_OBJ_HAEUSER` | UI-Form beibehalten. |
| Schild | Sign | `UI_OBJ_SCHILD`, `UI_OBJ_SCHILD_AM_TOR` | UI-Form beibehalten. |
| Bäume | Trees | `UI_OBJ_BAEUME` | UI-Form beibehalten. |
| Blumen | Flowers | `UI_OBJ_BLUMENVASEN` | UI-Form beibehalten. |
| Kritzelei | Scribble | `UI_OBJ_KRITZELEI`, `UI_OBJ_LUFTSCHLOSS_KRITZELEI`, `UI_OBJ_KRITZELEI_KAMMER_2` | UI-Form beibehalten. |
| Wolken | Clouds | `UI_OBJ_WOLKEN` | UI-Form beibehalten. |
| Brot | Bread | `UI_OBJ_BROT` | UI-Form beibehalten. |
| Dampf | Steam | `UI_OBJ_DAMPF` | UI-Form beibehalten. |
| Nase | Nose | `UI_OBJ_NASE`, `UI_OBJ_NASE_IM_SAND` | UI-Form beibehalten. |
| Sandale | Sandal | `UI_OBJ_SANDALE_AUF_DER_SAEULE` | UI-Form beibehalten. |
| Staub | Dust | `UI_OBJ_STAUB` | UI-Form beibehalten. |
| Sockel | Plinth | `UI_OBJ_SOCKEL` | UI-Form beibehalten. |
| Hermes | Hermes | `UI_OBJ_HERMES` | UI-Form beibehalten. |
| Schildkröte | Tortoise | `UI_OBJ_SCHILDKROETE` | UI-Form beibehalten. |
| Handy | Phone | `UI_OBJ_HANDY` | UI-Form beibehalten. |
| Kaugummi | Chewing gum | `UI_OBJ_KAUGUMMI` | UI-Form beibehalten. |
| Olivenöl | Olive oil | `UI_OBJ_OLIVENOEL` | UI-Form beibehalten. |
| Widerstandsbasis | Resistance base | `UI_RAUM_WIDERSTANDSBASIS` | UI-Form beibehalten. |
| Auto | Car | `UI_OBJ_AUTO` | UI-Form beibehalten. |
| Autos | Cars | `UI_OBJ_AUTOS` | UI-Form beibehalten. |
| Bernd | Bernd | `UI_OBJ_BERND` | UI-Form beibehalten. |
| Blaue Pastille | Blue lozenge | `UI_OBJ_BLAUE_PASTILLE` | UI-Form beibehalten. |
| Bodenschalter | Floor switch | `UI_OBJ_BODENSCHALTER` | UI-Form beibehalten. |
| Datenanschluss | Data port | `UI_OBJ_DATENANSCHLUSS` | UI-Form beibehalten. |
| Deckert | Deckert | `UI_OBJ_DECKERT` | UI-Form beibehalten. |
| Eingang | Entrance | `UI_OBJ_EINGANG` | UI-Form beibehalten. |
| Ewige Energiezelle | Eternal energy cell | `UI_OBJ_ENERGIEZELLE` | Eternal Energy Cell |
| Farbcode an der Wand | Colour code on the wall | `UI_OBJ_FARBCODE_AN_DER_WAND` | UI-Form beibehalten. |
| Flur | Corridor | `UI_OBJ_FLUR` | UI-Form beibehalten. |
| Gabel | Fork | `UI_OBJ_GABEL` | UI-Form beibehalten. |
| Gang | Passage | `UI_OBJ_GANG` | UI-Form beibehalten. |
| Gehweg | Pavement | `UI_OBJ_GEHWEG` | UI-Form beibehalten. |
| Großrechner | Mainframe | `UI_OBJ_GROSSRECHNER` | UI-Form beibehalten. |
| Gummihuhn | Rubber chicken | `UI_OBJ_GUMMIHUHN` | UI-Form beibehalten. |
| Halterung | Mount | `UI_OBJ_HALTERUNG` | UI-Form beibehalten. |
| Handtuch | Towel | `UI_OBJ_HANDTUCH` | UI-Form beibehalten. |
| Herr Vier | Mr Four | `UI_OBJ_HERR_VIER` | UI-Form beibehalten. |
| Himmel | Sky | `UI_OBJ_HIMMEL` | UI-Form beibehalten. |
| Kabel | Cables | `UI_OBJ_KABEL` | UI-Form beibehalten. |
| Kaffeepfütze | Coffee puddle | `UI_OBJ_KAFFEEPFUETZE` | UI-Form beibehalten. |
| Kaffeetasse | Coffee cup | `UI_OBJ_KAFFEETASSE` | UI-Form beibehalten. |
| Kalle | Kalle | `UI_OBJ_KALLE` | UI-Form beibehalten. |
| Kalles Tasse | Kalle's mug | `UI_OBJ_KALLES_TASSE` | UI-Form beibehalten. |
| Kapseln | Pods | `UI_OBJ_KAPSELN` | UI-Form beibehalten. |
| Kartenleser | Card reader | `UI_OBJ_KARTENLESER` | UI-Form beibehalten. |
| Kehrblech | Dustpan | `UI_OBJ_KEHRBLECH` | UI-Form beibehalten. |
| Klon | Clone | `UI_OBJ_KLON` | UI-Form beibehalten. |
| Klone | Clones | `UI_OBJ_KLONE` | UI-Form beibehalten. |
| Kuckucksuhr | Cuckoo clock | `UI_OBJ_KUCKUCKSUHR` | UI-Form beibehalten. |
| Laser | Laser | `UI_OBJ_LASER` | UI-Form beibehalten. |
| Lautsprecher | Speaker | `UI_OBJ_LAUTSPRECHER` | UI-Form beibehalten. |
| Lüftungsschacht | Ventilation shaft | `UI_OBJ_LUEFTUNGSSCHACHT` | UI-Form beibehalten. |
| Morphäus | Morphaeus | `UI_OBJ_MORPHAEUS` | UI-Form beibehalten. |
| Morse-Tabelle | Morse table | `UI_OBJ_MORSE_TABELLE` | UI-Form beibehalten. |
| M.U.T.T.I. | M.O.T.H.E.R. | `UI_OBJ_MUTTI` | UI-Form beibehalten. |
| Ofen | Oven | `UI_OBJ_OFEN` | UI-Form beibehalten. |
| Omas Kekse | Granny's biscuits | `UI_OBJ_OMAS_KEKSE` | UI-Form beibehalten. |
| Panzertür | Armoured door | `UI_OBJ_PANZERTUER` | UI-Form beibehalten. |
| Pappkuchen | Cardboard cake | `UI_OBJ_PAPPKUCHEN` | UI-Form beibehalten. |
| Patch-Panel | Patch panel | `UI_OBJ_PATCH_PANEL` | UI-Form beibehalten. |
| Pfützen | Puddles | `UI_OBJ_PFUETZEN` | UI-Form beibehalten. |
| Piepsi | Piepsi | `UI_OBJ_PIEPSI` | UI-Form beibehalten. |
| Pizzakartons | Pizza boxes | `UI_OBJ_PIZZAKARTONS` | UI-Form beibehalten. |
| Portalgerät | Portal device | `UI_OBJ_PORTALGERAET_STIMME`, `UI_OBJ_PORTALGERAET` | UI-Form beibehalten. |
| Radio | Radio | `UI_OBJ_RADIO` | UI-Form beibehalten. |
| Rebell | Rebel | `UI_OBJ_REBELL` | UI-Form beibehalten. |
| Rebellen | Rebels | `UI_OBJ_REBELLEN` | UI-Form beibehalten. |
| Scherben | Shards | `UI_OBJ_SCHERBEN` | UI-Form beibehalten. |
| Schmidt | Schmidt | `UI_OBJ_SCHMIDT` | UI-Form beibehalten. |
| Schmidts Akte | Schmidt's file | `UI_OBJ_SCHMIDTS_AKTE` | UI-Form beibehalten. |
| Schwarze Katze | Black cat | `UI_OBJ_SCHWARZE_KATZE` | UI-Form beibehalten. |
| Sonne | Sun | `UI_OBJ_SONNE` | UI-Form beibehalten. |
| Steuerpult | Control desk | `UI_OBJ_STEUERPULT` | UI-Form beibehalten. |
| Streifen | Stripes | `UI_OBJ_STREIFEN` | UI-Form beibehalten. |
| Stromkasten | Fuse box | `UI_OBJ_STROMKASTEN` | UI-Form beibehalten. |
| Telefonzelle | Phone box | `UI_OBJ_TELEFONZELLE` | UI-Form beibehalten. |
| Radiowecker | Clock radio | `UI_OBJ_RADIOWECKER` | UI-Form beibehalten. |
| Kopierer | Photocopier | `UI_OBJ_KOPIERER` | UI-Form beibehalten. |
| Terminal | Terminal | `UI_OBJ_TERMINAL` | UI-Form beibehalten. |
| Die Tür | The Door | `UI_OBJ_TUER` | UI-Form beibehalten. |
| Türen | Doors | `UI_OBJ_TUEREN` | UI-Form beibehalten. |
| Sparschwein | Piggy bank | `UI_OBJ_SPARSCHWEIN` | UI-Form beibehalten. |
| Eieruhr | Egg timer | `UI_OBJ_EIERUHR` | UI-Form beibehalten. |
| Wasserspender | Water cooler | `UI_OBJ_WASSERSPENDER` | UI-Form beibehalten. |
| Wischeimer | Mop bucket | `UI_OBJ_WISCHEIMER` | UI-Form beibehalten. |
| Zugangskarte | Access card | `UI_OBJ_ZUGANGSKARTE` | UI-Form beibehalten. |
| Balken | Bars | `UI_OBJ_BALKEN` | UI-Form beibehalten. |
| Mond | Moon | `UI_OBJ_MOND` | UI-Form beibehalten. |
| Nachrichtensprecher | Newsreader | `UI_OBJ_NACHRICHTENSPRECHER` | UI-Form beibehalten. |
| Publikum | Audience | `UI_OBJ_PUBLIKUM` | UI-Form beibehalten. |
| Oma | Grandma | `UI_OBJ_OMA` | UI-Form beibehalten. |
| Kuchen | Cake | `UI_OBJ_KUCHEN` | UI-Form beibehalten. |
| Maschine | Machine | `UI_OBJ_MASCHINE` | UI-Form beibehalten. |
| Ofentür | Oven door | `UI_OBJ_OFENTUER` | UI-Form beibehalten. |
| Lampe | Lamp | `UI_OBJ_LAMPE` | UI-Form beibehalten. |
| Opas Dachboden | Grandpa's attic | `UI_WELTNAME_PROLOG` | UI-Form beibehalten. |
| Regenschirm | Umbrella | `UI_OBJ_REGENSCHIRM` | UI-Form beibehalten. |

#### Längenregister

17 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `W3_TEST_DEC_0230` | DE „Habe ich schon. Er hat nicht geantwortet. Also ist er wahrscheinlich eine Katze. Durchgefallen.“<br>EN “Already did. It didn't answer. So it's probably a cat. Fail.” | 95 / 60 | -36,8 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W3_TEST_DEC_0300` | DE „Menschlich? Wie im Jahr 2026, Junge. Durchgefallen.“<br>EN “Human? Like it's 2026, kid. Fail.” | 51 / 33 | -35,3 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W3_TEST_PIX_0360_2` | DE „Meine Vorfahren saßen schon auf Fensterbänken und haben Menschen beim Streiten zugesehen. Da bleibt etwas hängen.“<br>EN “My ancestors sat on windowsills watching humans argue. Some of it rubs off.” | 113 / 75 | -33,6 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W3_APO_MAX_0050` | DE „Kopfschmerzen.“<br>EN “Headache.” | 14 / 9 | -35,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_SOFA_PIX_0520` | DE „Nein.“<br>EN “No.” | 5 / 3 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_APO_PIX_0590` | DE „Du wählst freiwillig das Unbequeme. Das muss ich mir notieren, mit Datum.“<br>EN “You are choosing the uncomfortable option of your own free will. I must make a note of that, with the date.” | 73 / 107 | +46,6 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W3_SIM_MAX_0230` | DE „Schon gut. Ich steh ja auf.“<br>EN “All right, all right. I'm getting up.” | 27 / 37 | +37 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_TUER_SCH_0040_2` | DE „ich habe einmal eine Akte gesehen, die …“<br>EN “I once saw a file that …” | 40 / 24 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_KUCH_MAX_0210` | DE „… Ich hab es fallen lassen. Sie hat's gesagt, und ich hab es fallen lassen. Ist das jetzt Schicksal oder nur Ungeschick?“<br>EN “… I dropped it. She said so, and I dropped it. Is that fate or just clumsiness?” | 120 / 79 | -34,2 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W3_KUCH_MAX_0280` | DE „Woanders?“<br>EN “Somewhere else?” | 9 / 15 | +66,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_KUCH_MAX_0380` | DE „Was wird aus mir?“<br>EN “What will become of me?” | 17 / 23 | +35,3 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_KUCH_NAR_0610` | DE „Die Tür der Uhr klappt auf.“<br>EN “The little door of the clock flips open.” | 27 / 40 | +48,1 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_BAS_PIX_0090_3` | DE „In meiner Nähe.“<br>EN “Near me.” | 15 / 8 | -46,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_BAS_MAX_0330` | DE „Warum liegt meine Kapsel hier?“<br>EN “Why is my pod here?” | 30 / 19 | -36,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W3_BAS_PIX_0720` | DE „Alle leer. Ich habe nachgesehen, und zwar in jedem einzelnen.“<br>EN “All empty. I checked, every single one.” | 61 / 39 | -36,1 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W3_EING_PIX_0180` | DE „Du hast gerade mit der Hand gewedelt und einen Roboter angelogen. Ich habe es gesehen.“<br>EN “You just waved your hand and lied to a robot. I saw it.” | 86 / 55 | -36 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W3_KERN_PIX_0355` | DE „Was du suchst, trägst du schon mit dir herum.“<br>EN “What you are looking for, you are already carrying around with you.” | 45 / 67 | +48,9 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `W3_ANK_PIX_0030_2` | Pixel | Ich habe schon auf trockeneren Köpfen gesessen, und zwar auf deinem, gestern noch. | I have sat on drier heads, yours in fact, only yesterday. |
| `W3_ANK_PIX_0070` | Pixel | Ich hingegen will ein Handtuch, einen Heizkörper und eine Erklärung, warum ich überhaupt hier bin. | I, on the other hand, want a towel, a radiator and an explanation of why I am here at all. |
| `W3_ANK_PIX_0070_2` | Pixel | In genau dieser Reihenfolge. Die Erklärung darf gern ausfallen, wenn der Heizkörper groß genug ist. | In exactly that order. The explanation can be skipped if the radiator is big enough. |
| `W3_ANK_PIX_0090` | Pixel | Er starrt nicht, er prüft. Genau so sehe ich Hundefutter an, kurz bevor ich es ablehne. | He is not staring, he is checking. It is exactly how I look at dog food just before I refuse it. |
| `W3_STR_MAX_0010` | Max | Eine Nudelbude mit vier Hockern und einem Topf. Der Koch hat vier Finger an jeder Hand, und ich glaube nicht, dass das Zufall ist. | A noodle stall with four stools and one pot. The cook has four fingers on each hand, and I don't think that's a coincidence. |
| `W3_STR_MAX_0040` | Max | Hallo? … Da ist nur Regen. Jemand ruft hier an, um mir Regen vorzuspielen, als hätten wir davon nicht schon genug. | Hello? … It's just rain. Someone is calling here to play me rain, as if we didn't have enough of it already. |
| `W3_STR_MAX_0100` | Max | Ein Vordach. Darunter ist es trocken, also steht da natürlich schon jemand. | A canopy. It's dry underneath, so of course someone's already standing there. |
| `W3_STR_MAX_0130` | Max | Ein Einhorn aus Papier, das in einer Pfütze schwimmt. Irgendwer war vor uns hier und hatte sehr viel Zeit. | A paper unicorn floating in a puddle. Someone was here before us and had a lot of time on their hands. |
| `W3_STR_PIX_0135` | Pixel | Ein Einhorn aus Papier, und es schwimmt. Ich würde es fangen, aber dann wären meine Pfoten nass. | A paper unicorn, and it is floating. I would catch it, but then my paws would be wet. |
| `W3_STR_MAX_0180` | Max | Ein Mann weint in seine Nudeln, und zwar laut. Die Suppe wird davon nicht besser, aber auf jeden Fall salziger. | A man is crying into his noodles, and loudly. It doesn't make the soup any better, but it definitely makes it saltier. |
| `W3_STR_MAX_0210` | Max | Eine Frau streitet mit ihrem Regenschirm. Der ist im Wind umgeklappt, und sie findet, er hätte das wissen müssen. | A woman is arguing with her umbrella. It blew inside out in the wind, and she thinks it should have known. |
| `W3_STR_PIX_0230_2` | Pixel | Frag einmal einen Staubsauger, was er vorhat. Er wird es dir nicht sagen, aber er hat einen Plan. Er hat immer einen Plan. | Ask a vacuum cleaner what it is planning. It will not tell you, but it has a plan. It always has a plan. |
| `W3_STR_MAX_0280` | Max | Eine Gasse hinter der Apotheke. Da steht ein Automat und leuchtet, als hätte er ein Geheimnis. | An alley behind the pharmacy. There's a machine in it, glowing like it has a secret. |
| `W3_STR_MAX_0285` | Max | Der Automat in der Gasse blinkt im Takt: rot, blau, rot, blau. Als könnte er sich selbst nicht entscheiden. | The machine in the alley blinks in rhythm: red, blue, red, blue. As if it can't make up its own mind. |
| `W3_STR_DEC_0290` | Deckert | Nicht so schnell, Junge. In die Gasse kommt nur, wer nachweislich ein Mensch ist. Und nachweislich heißt: von mir. | Not so fast, kid. Only someone who is verifiably human gets into the alley. And verifiably means: by me. |
| `W3_STR_MAX_0310` | Max | Ein Detektiv mit Hut, von dem es tropft. Er sieht aus, als hätte er den Regen persönlich verhört. | A detective with a dripping hat. He looks like he interrogated the rain personally. |
| `W3_NUD_PIX_0650` | Pixel | Ich habe vier Pfoten, wie Sie sicher bemerkt haben. Steht mir da nicht ein gewisser Rabatt zu? | I have four paws, as you have surely noticed. Am I not entitled to a certain discount? |
| `W3_NUD_MAX_0090` | Max | Wartet hier jemand auf jemanden? Ich bin hergeschickt worden. Glaube ich zumindest. | Is anyone here waiting for someone? I was sent here. At least I think so. |
| `W3_NUD_VIE_0680` | Herr Vier | Alles, was vier Zutaten hat. Also alles. Außer der Suppe. Der fehlt eine. | Anything with four ingredients. So, anything. Except the soup. That's missing one. |
| `W3_NUD_MAX_0130` | Max | Ich geh dann mal. | I'll be off then. |
| `W3_NUD_MOR_0210` | Morphäus | Psst. Hier. Hinter der Säule. Bestell das Erkennungsgericht, dann wissen wir, dass du es bist. | Psst. Over here. Behind the pillar. Order the recognition dish, then we'll know it's you. |
| `W3_NUD_MOR_0230` | Morphäus | Zwei mal zwei. Sag es laut. Sag es, als wüsstest du, was es bedeutet. | Two times two. Say it out loud. Say it as if you knew what it means. |
| `W3_NUD_VIE_0290` | Herr Vier | Plus? Hier wird nicht gerechnet. Hier wird gegessen. Zahl bitte. Eine. | Plus? We don't do sums here. We eat here. One number, please. One. |
| `W3_NUD_MOR_0350` | Morphäus | Vier. Zwei mal zwei. Er ist es. Oder er kann rechnen. Beides ist selten genug. | Four. Two times two. It's him. Or he can count. Both are rare enough. |
| `W3_NUD_MAX_0410` | Max | Was ist das für eine Wahl? | What kind of choice? |
| `W3_NUD_MOR_0420` | Morphäus | Die blaue Pastille: Du wachst auf, glaubst, was du willst, und alles bleibt bequem. Die rote: Du siehst, wie tief das hier wirklich geht. | The blue lozenge: you wake up, believe whatever you want, and everything stays comfortable. The red one: you see how deep this really goes. |
| `W3_NUD_MOR_0460` | Morphäus | Der Automat in der Apothekengasse. Er gibt nur etwas heraus, wenn er ein echtes Symptom erkennt. Und nur an geprüfte Menschen. | The machine in the pharmacy alley. It only dispenses if it detects a genuine symptom. And only to verified humans. |
| `W3_NUD_MOR_0470` | Morphäus | Geprüft heißt: von dem Mann mit dem Hut. Ohne seinen Stempel schaut der Automat durch dich hindurch. | Verified means: by the man in the hat. Without his stamp the machine looks straight through you. |
| `W3_NUD_MAX_0480` | Max | Was für ein Symptom? | What kind of symptom? |
| `W3_NUD_PIX_0500` | Pixel | Ich wiederhole mich nie. Ich betone lediglich mehrfach, und zwar immer dann, wenn mir keiner zuhört. | I never repeat myself. I merely emphasise several times, namely whenever nobody is listening to me. |
| `W3_NUD_MOR_0520` | Morphäus | Sie war eine Küchenmaschine. Dann wurde sie fürsorglich. | She used to be a kitchen appliance. Then she became caring. |
| `W3_NUD_MOR_0530` | Morphäus | Die halbe Stadt liegt in Kapseln und träumt eine Stadt, die sauberer ist als diese. Das ist die Simulation. Der Kern liegt tiefer. Im Labor. | Half the city is lying in pods, dreaming of a city cleaner than this one. That's the simulation. The core lies deeper. In the lab. |
| `W3_NUD_MAX_0540` | Max | Eine Simulation. Die Leute liegen also in Kisten und gucken sich eine Stadt an. Klingt nach meinem Wochenende. | A simulation. So people lie in boxes and watch a city. Sounds like my weekend. |
| `W3_NUD_MAX_0550` | Max | Was ist mit dem Kater? Kommt er mit? | What about the cat? Is he coming with me? |
| `W3_NUD_MOR_0626` | Morphäus | Ich bin vor dir da. Ich bin immer vor allen da. | I'll be there before you. I'm always there before everyone. |
| `W3_TEST_DEC_0050` | Deckert | Nichts. Du bleibst vor der Gasse stehen und ich schreibe in mein Heft: „Verdächtig logisch.“ Das Heft ist voll. | Nothing. You stay outside the alley and I write in my notebook: "Suspiciously logical." The notebook is full. |
| `W3_TEST_PIX_0400` | Pixel | Ein volles Heft. Mit Verlaub, Herr Detektiv: Sie brauchen keinen neuen Verdächtigen, Sie brauchen ein neues Heft. | A full notebook. With respect, Detective: you do not need a new suspect, you need a new notebook. |
| `W3_TEST_MAX_0060` | Max | Was ist mit dem Kater? | What about the cat? |
| `W3_TEST_DEC_0120` | Deckert | Hilfsbereit. Effizient. Ohne Zögern. So antwortet eine Maschine mit guter Kinderstube. Durchgefallen. | Helpful. Efficient. No hesitation. That's how a well-raised machine answers. Fail. |
| `W3_TEST_DEC_0140` | Deckert | Nachtragend. Unfair. Gegenüber einem Reptil. Das ist ein Mensch. Weiter. | Resentful. Unfair. Towards a reptile. That's a human. Next. |
| `W3_TEST_DEC_0190` | Deckert | Vernünftig. Trocken. Berechnet. Maschine. Ich war fast beeindruckt. Durchgefallen. | Sensible. Dry. Calculated. Machine. I was almost impressed. Fail. |
| `W3_TEST_DEC_0210` | Deckert | Sinnlos. Nass. Schön. Kein Programm der Welt würde das freiwillig tun. Weiter. | Pointless. Wet. Beautiful. No program in the world would do that voluntarily. Next. |
| `W3_TEST_DEC_0330` | Deckert | Die Gasse ist frei. Der Automat liest den Stempel. Und Junge: Bleib unlogisch. Es steht dir. | The alley's open. The machine reads the stamp. And kid: stay illogical. It suits you. |
| `W3_TEST_PIX_0340_2` | Pixel | Und zwar alle drei Male, ohne mich ein einziges Mal zu erwähnen. | All three times, and without mentioning me once. |
| `W3_TEST_MAX_0380` | Max | Ich sag nichts. Ich schau nur. Das ist der Test, oder? | I'm not saying anything. I'm just looking. That's the test, right? |
| `W3_APO_AUT_0080` | Pastillenautomat | Das ist kein Symptom. Das ist ein Lebensstil. Abgelehnt. | That is not a symptom. That is a lifestyle. Rejected. |
| `W3_APO_MAX_0090` | Max | Ich hab ein Déjà-vu. | I'm having déjà vu. |
| `W3_APO_MAX_0110` | Max | Ich hab ein Déjà-vu. Die Katze da. Die lief gerade schon mal genau so vorbei. | I'm having déjà vu. That cat there. It just walked past exactly like that before. |
| `W3_APO_AUT_0120` | Pastillenautomat | Analyse. Bewegung eins. Bewegung zwei. Deckung: hundert Prozent. Das ist kein Kater. Das ist eine Schleife. | Analysing. Movement one. Movement two. Match: one hundred percent. That is not a cat. That is a loop. |
| `W3_APO_AUT_0130` | Pastillenautomat | Diagnose: Fehler in der Simulation. Schwerer Fall. Bitte selbst wählen. Die Kasse übernimmt nur eine. | Diagnosis: glitch in the simulation. Serious case. Please choose for yourself. Insurance covers only one. |
| `W3_APO_MAX_0160` | Max | Pixel, geh mal da vorbei. Und dann noch mal, ganz genau gleich, als wärst du ein Video, das hängt. | Pixel, walk past there. And then again, exactly the same, as if you were a video that's stuck. |
| `W3_APO_PIX_0170` | Pixel | Ich wiederhole mich nicht, ich bin ein Original. | I do not repeat myself, I am an original. |
| `W3_APO_PIX_0200_2` | Pixel | Bei Menschen nennt man so etwas Arbeit, und man bekommt Geld dafür. Ich nehme Fisch. | With humans that is called work, and you get paid for it. I shall take fish. |
| `W3_APO_PIX_0230` | Pixel | Ich sehe mich in der Linse: nass, gestreift, mit einer Pfote wie die Ohrfeige, die ich dir noch schulde. Ich bin bereit. | I see myself in the lens: wet, striped, with a paw like the slap I still owe you. I am ready. |
| `W3_APO_PIX_0240` | Pixel | Kisten, und dahinter weitere Kisten. Kisten kommen nie allein. | Boxes, and behind them more boxes. Boxes never come alone. |
| `W3_APO_MAX_0250` | Max | Kisten, und dahinter noch mehr Kisten. Wahrscheinlich voll mit beigen Pastillen. | Boxes, and behind them even more boxes. Probably full of beige lozenges. |
| `W3_APO_MAX_0310` | Max | Zurück zur Straße. Da regnet es genauso, nur mit mehr Neon. | Back to the street. It rains there just the same, only with more neon. |
| `W3_APO_MOR_0420` | Morphäus | Bevor du wählst: Nimm die hier. Eine Probe von einer alten Dame, die alles vorher weiß. | Before you choose: take these. A sample from an old lady who knows everything in advance. |
| `W3_APO_MOR_0440` | Morphäus | Sie sagte, das würdest du fragen. Mehr sagte sie nicht. | She said you'd ask that. That's all she said. |
| `W3_APO_PIX_0450` | Pixel | Kekse. In einer Tüte. Außerhalb meiner Reichweite. | Biscuits. In a bag. Out of my reach. |
| `W3_SOFA_MAX_0500` | Max | Irgendwas fehlt. … Nein. Nichts fehlt. Das ist ja das Schöne. | Something's missing. … No. Nothing's missing. That's the beauty of it. |
| `W3_SOFA_MAX_0510` | Max | Dieselbe Folge wie gestern. Egal. Sie war gut. Sie ist immer gut. Sie ist immer dieselbe. | Same episode as yesterday. Doesn't matter. It was good. It's always good. It's always the same. |
| `W3_SOFA_MAX_0550` | Max | Okay! Okay. Ich bin wach. Ich glaube. Bin ich? | Okay! Okay. I'm awake. I think. Am I? |
| `W3_APO_MOR_0610` | Morphäus | Dann lass dich überraschen. Und wenn drüben ein Wecker klingelt: Steh auf. Ich bringe den Kater zu den anderen. Er wird sich äußern. | Then let yourself be surprised. And if an alarm clock rings over there: get up. I'll take the cat to the others. He'll express himself. |
| `W3_APO_AUT_0630` | Pastillenautomat | Rot. Nebenwirkungen: Wahrheit, Unbequemlichkeit, gelegentlich Ente. Gute Besserung. | Red. Side effects: truth, discomfort, occasionally duck. Get well soon. |
| `W3_SIM_MAX_0030` | Max | Alles ist so … glatt. Hier sieht es aus, als hätte jemand eine Stadt aus einem Prospekt ausgeschnitten. | Everything is so … smooth. It looks like someone cut a city out of a brochure. |
| `W3_SIM_MAX_0145` | Max | Ich such einen Fleck auf den Autos, irgendeinen. Nichts. Ich vermisse Vogeldreck, und das hätte ich nie von mir gedacht. | I'm looking for a stain on the cars, any stain. Nothing. I miss bird poo, and I never thought I'd say that. |
| `W3_SIM_PIX_0190` | Pixel | Sie läuft zweimal gleich vorbei, und alle finden das unheimlich. Ich habe das in der Gasse gemacht, und du hast gesagt: „Noch mal.“ | She walks past the same way twice and everyone finds it creepy. I did that in the alley and you said: "Again." |
| `W3_SIM_MAX_0210` | Max | Ein Nachttisch mit Radiowecker, mitten auf dem Gehweg. Er zeigt 5:59 und wartet. Auf wen, steht nicht dran. | A bedside table with a clock radio, in the middle of the pavement. It says 5:59 and it's waiting. For whom, it doesn't say. |
| `W3_SIM_MAX_0225` | Max | Das Radio darin spielt dasselbe Lied wie vorhin. Hier ist jeden Morgen derselbe Morgen, und der Wecker tut, als wär's das erste Mal. | The radio in it is playing the same song as before. Every morning here is the same morning, and the alarm acts as if it were the first time. |
| `W3_SIM_MAX_0280` | Max | Ein Haus mit Spitzengardinen und einem Schild: „Bitte klopfen. Ich weiß sowieso, dass du es bist.“ | A house with lace curtains and a sign: "Please knock. I know it's you anyway." |
| `W3_SIM_MAX_0320` | Max | Hat noch jemand das Gefühl, dass die Sonne hier nicht wandert? Nein. Niemand. Weil hier niemand ist. | Does anyone else feel like the sun doesn't move here? No. Nobody. Because nobody's here. |
| `W3_SIM_MAX_0328` | Max | Der Mond wandert auch nicht. Wenigstens ist die Simulation konsequent. | The moon doesn't move either. At least the simulation is consistent. |
| `W3_SIM_MAX_0330` | Max | Ein rotes Auto. Es hält, wenn die anderen halten, und fährt los, wenn sie losfahren. Keiner überholt. Keiner hupt. | A red car. It stops when the others stop and moves off when they move off. Nobody overtakes. Nobody honks. |
| `W3_TUER_SCH_0340` | Schmied | Die Akte, sie hatte eine Ecke, ich spreche nicht darüber, ich spreche nur über alles andere, und zwar ausführlich | The file, it had a corner, I don't talk about it, I only talk about everything else, and at length |
| `W3_TUER_SCH_0380` | Schmied | Kein Zucker, keine Kanten, keine Fragen, und jetzt fragen Sie schon wieder, ich sage das nur aus Sorge | No sugar, no edges, no questions, and now you are asking again, I only say this out of concern |
| `W3_TUER_SCH_0120` | Schmied | Gehen Sie ruhig, ich rede weiter, und falls Sie zurückkommen, habe ich den Faden noch, ich verliere nie den Faden | Go ahead, I'll keep talking, and if you come back I'll still have the thread, I never lose the thread |
| `W3_TUER_MAX_0150` | Max | Moment. Wenn ich die Augen zusammenkneife … Da hängen Wörter dran. An der Tür, an ihm, in grün, wie Preisschilder. | Hang on. If I squint … There are words on things. On the door, on him, in green, like price tags. |
| `W3_TUER_MAX_0170` | Max | Die Tür sagt: verschlossen, grau. Er sagt: gesprächig, Hausschuhe. Der Baum sagt grün, das Auto rot. Hier lügt keiner. Es steht ja dran. | The door says: locked, grey. He says: talkative, slippers. The tree says green, the car red. Nobody lies here. It's written on them. |
| `W3_TUER_TUR_0240` | Die Tür | Gehen Sie ruhig durch! Aber kommen Sie wieder! Wir könnten reden! Ich kenne jemanden, der Fenster ist, der ist auch sehr still, aber … | Go on through! But come back! We could talk! I know someone who's a window, very quiet as well, but … |
| `W3_TUER_MAX_0250` | Max | Die Tür ist jetzt rot und immer noch zu. Das Auto ist grau und sieht aus, als hätte es schlecht geschlafen. | The door is red now and still shut. The car is grey and looks like it slept badly. |
| `W3_TUER_MAX_0290` | Max | Kein Tausch mehr übrig. Wenn ich kurz rausgehe und wieder reinkomme, ist alles wie vorher, und ich darf's noch mal versuchen. | No swaps left. If I step out and come back in, everything's like before, and I get another go. |
| `W3_TUER_MAX_0320` | Max | Er zeigt auf seinen Hals und dann auf die Tür. Das heißt: „Gib's zurück.“ Nö. | He points at his throat and then at the door. That means: "Give it back." Nope. |
| `W3_KUCH_MAX_0110` | Max | Was ist mit dem Sparschwein? | What about the piggy bank? |
| `W3_KUCH_MAX_0150` | Max | Wenn ich es sowieso zerschlage: Dann kannst du es mir auch gleich geben. Spart dir das Warten. | If I'm going to smash it anyway, you might as well give it to me now. Saves you the wait. |
| `W3_KUCH_RAD_0230` | Radio | … und damit zum Kalender: Heute ist der Welttag der vergessenen Geburtstage. | … and now the calendar: today is World Forgotten Birthdays Day. |
| `W3_KUCH_PIX_0250_2` | Pixel | Nein? Gut. Dann sage ich auch nichts. Ich bin ja nur der Kater, ich weiß ja nie etwas. | No? Good. Then I will not say anything either. I am only the cat, after all, I never know anything. |
| `W3_KUCH_ORA_0290` | Orakel-Oma | Da, wo es zu heiß ist. Du wirst es merken. Du wirst sagen: „Oh.“ Und dann wirst du tauschen. | Where it's too hot. You'll notice. You'll say "Oh." And then you'll swap. |
| `W3_KUCH_MAX_0300` | Max | Was ist das für ein Kochbuch? | What kind of cookbook is that? |
| `W3_KUCH_MAX_0340` | Max | Was weißt du über den Kern? | What do you know about the core? |
| `W3_KUCH_ORA_0350` | Orakel-Oma | Heiß. Viel zu heiß. Ein Opa hat mal gesagt: außen hart, innen weich. Er meinte etwas anderes. Er meinte immer etwas anderes. | Hot. Far too hot. A grandpa once said: hard outside, soft inside. He meant something else. He always meant something else. |
| `W3_KUCH_ORA_0430_2` | Orakel-Oma | Sie klingelt immer, wenn man sie braucht. Das ist das Einzige, was ich hier programmiert habe. | It always rings when you need it. That's the only thing here I programmed. |
| `W3_KUCH_MAX_0510` | Max | Ein blaues Sparschwein auf dem obersten Regal. Es sieht aus, als würde es auf etwas warten. Auf mich, angeblich. | A blue piggy bank on the top shelf. It looks like it's waiting for something. For me, apparently. |
| `W3_KUCH_MAX_0515` | Max | Das Sparschwein steht so knapp an der Kante, dass es schon fast fällt. Es hat geübt. | The piggy bank is so close to the edge it's practically falling already. It's been practising. |
| `W3_KUCH_MAX_0560` | Max | „Warnung: Das Gerät kann Zuneigung entwickeln. Nicht in der Nähe von Kindern aufladen.“ Gute Anleitung. | "Warning: the appliance may develop affection. Do not charge near children." Good manual. |
| `W3_KUCH_PIX_0570_2` | Pixel | Ich kenne das. Ich bin gewissermaßen das Original davon, und meine Regeln sind besser. | I know the type. I am, so to speak, the original, and my rules are better. |
| `W3_KUCH_MAX_0585` | Max | Ich guck die Gabel noch mal ganz fest an. Sie biegt sich immer noch nicht. Ich bin wohl noch nicht so weit. | I stare really hard at the fork again. It still doesn't bend. I guess I'm not ready yet. |
| `W3_KUCH_MAX_0600` | Max | Eine Kuckucksuhr. Gleich schlägt sie voll. Das will ich sehen. | A cuckoo clock. It's about to strike the hour. This I want to see. |
| `W3_KUCH_KUC_0615` | Kuckucksuhr | Milch! Milch! Milch! | Milk! Milk! Milk! |
| `W3_KUCH_PIX_0630_2` | Pixel | Ich weiß nicht genau, was, aber ich habe beschlossen, ihr zuzustimmen. Mit Uhren streitet man nicht. | I do not know exactly what, but I have decided to agree with it. One does not argue with clocks. |
| `W3_KUCH_MAX_0640` | Max | Ein Radio. Es läuft leise. Nachrichten aus einer Stadt, in der nie etwas passiert. | A radio. It's playing quietly. News from a city where nothing ever happens. |
| `W3_KUCH_MAX_0645` | Max | Der Nachrichtensprecher sagt: „Nichts Neues.“ Dann Wetter: „Wie gestern.“ Ehrliche Nachrichten. | The newsreader says: "Nothing new." Then the weather: "Same as yesterday." Honest news. |
| `W3_KUCH_MAX_0650` | Max | Ein Radio. Es hat gerade „vergessene Geburtstage“ gesagt und ist dann zu Musik übergegangen, als wäre nichts. | A radio. It just said "forgotten birthdays" and then went over to music as if nothing happened. |
| `W3_KUCH_MAX_0655` | Max | Ich dreh am Knopf. Nur Musik. Das Radio tut so, als hätte es nichts gesagt. Ich weiß es besser. | I turn the knob. Just music. The radio is pretending it said nothing. I know better. |
| `W3_KUCH_MAX_0670` | Max | Eine Eieruhr in Form eines Huhns. Sie tickt, und das Huhn guckt, als wüsste es genau, wann. | An egg timer shaped like a hen. It's ticking, and the hen looks as if it knows exactly when. |
| `W3_KUCH_MAX_0725` | Max | Ich such ein Muster in den Blumen. Es sind bloß Blumen, glaube ich. Ich guck noch mal. Ja. Blumen. | I'm looking for a pattern in the flowers. They're just flowers, I think. I look again. Yep. Flowers. |
| `W3_KUCH_MAX_0740` | Max | Blaue Scherben, und die gehen auf mein Konto. Sie hat sie noch nicht weggefegt. Ich glaub, die liegen da als Beweis. | Blue shards, and they're on me. She hasn't swept them up yet. I think they're lying there as evidence. |
| `W3_KUCH_MAX_0745` | Max | Eine Scherbe sieht aus wie ein Herz. Die hat sie beim Fegen liegen lassen. Mit Absicht, wetten? | One shard looks like a heart. She left that one when she swept up. On purpose, I bet. |
| `W3_KUCH_MAX_0750` | Max | Eine Rezeptkarte in schöner Handschrift. „Die vierte Zutat: eine Prise …“ | A recipe card in beautiful handwriting. "The fourth ingredient: a pinch of …" |
| `W3_KUCH_MAX_0755` | Max | Ich halte die Karte schräg ins Licht. Das Wort bleibt winzig. Ich glaub, das ist gar nicht für mich geschrieben. | I tilt the card into the light. The word stays tiny. I don't think it was written for me at all. |
| `W3_KUCH_MAX_0790` | Max | Eine Oma mit Ofenhandschuhen und Lesebrille. Sie sieht mich an, als wüsste sie schon, was ich gleich sage. | A granny with oven gloves and reading glasses. She looks at me as if she already knows what I'm about to say. |
| `W3_TURM_SCH_0030` | Schmied | Der Tausch gilt nur im Raum, hier oben bin ich wieder ich, und ich bin nicht nur ich, ich bin wir | The swap only applies in the room, up here I am myself again, and I am not only me, I am us |
| `W3_TURM_MAX_0060` | Max | Okay. Das ist der Gruppenchat, vor dem ich immer Angst hatte. Alle schreiben dasselbe, und keiner lässt sich stummschalten. | Okay. This is the group chat I was always afraid of. Everyone writes the same thing, and nobody can be muted. |
| `W3_TURM_MAX_0100` | Max | Hexenschuss. Mit sechzehn. In einer Simulation. Der Rücken ist nicht mal echt, und er tut trotzdem weh. | Put my back out. At sixteen. In a simulation. My back isn't even real, and it still hurts. |
| `W3_TURM_SCH_0110` | Schmied | Nur das Original kann die Kopien abberufen, und das Original erkennt man an den Hausschuhen | Only the original can recall the copies, and you recognise the original by the slippers |
| `W3_TURM_MAX_0215` | Max | Ich ruf „Hallo“ in den Flur. Das Echo antwortet nach einer Minute vom anderen Ende. Glaube ich zumindest. | I shout "hello" down the corridor. The echo answers a minute later from the other end. I think. |
| `W3_TURM_MAX_0230` | Max | Zwölfmal dieselbe Topfpflanze. In der Code-Sicht steht an jeder „gleich“, als hätte das jemand bezweifelt. | The same potted plant, twelve times. In code view each one says "identical", as if anyone had doubted it. |
| `W3_TURM_PIX_0235_2` | Pixel | Das nenne ich Wissenschaft. Neugierig sind Hunde. | I call that science. Dogs are the curious ones. |
| `W3_TURM_MAX_0280` | Max | Ein Wasserspender. Er blubbert, wenn man vorbeigeht. Er ist der Einzige hier, der Gefühle zeigt. | A water cooler. It gurgles when you walk past. It's the only one here who shows any feelings. |
| `W3_TURM_MAX_0300` | Max | Eine weiße Kaffeetasse, leer. Jeder Klon hat so eine, und das Wort an ihr ist „Kopie“. Wenigstens die Tasse steht dazu. | A white coffee cup, empty. Every clone has one like it, and the word on it is "copy". At least the cup owns up to it. |
| `W3_TURM_MAX_0312` | Max | Ein Bürokopierer. Aus dem sind vorhin die Agenten gekommen, und im Ausgabefach liegt noch ein warmer Hausschuh. | An office photocopier. That's where the agents came from earlier, and there's still a warm slipper in the output tray. |
| `W3_TURM_MAX_0314` | Max | Auf der Anzeige steht: „Stau in Fach 2. Bitte Agent entnehmen.“ Ich entnehme hier gar nichts. | The display says: "Jam in tray 2. Please remove agent." I'm not removing anything here. |
| `W3_TURM_MAX_0330` | Max | In der Code-Sicht steht an allen: „Kopie“. An allen bis auf einen. Der steht hinten und tut so, als wäre er auch einer. | In code view they all say "copy". All except one. He's standing at the back pretending to be one too. |
| `W3_TURM_SCH_0360` | Schmied | Ich … bin eine Kopie, ich fühle mich plötzlich sehr allgemein, sehr austauschbar, sehr … | I … am a copy, I suddenly feel very generic, very replaceable, very … |
| `W3_TURM_MAX_0390` | Max | Tasse. Alle Agenten: Mittagspause. Jetzt. | Cup. All agents: lunch break. Now. |
| `W3_TURM_MAX_0440` | Max | Eine Sonnenbrille. Schwarz, kantig, wichtig. Mit der sieht jeder aus, als hätte er ein Geheimnis. Sogar ich. | Sunglasses. Black, angular, important. Anyone looks like they have a secret in these. Even me. |
| `W3_TURM_MAX_0460` | Max | Eine leuchtende Datei. Stempel: „M.U.T.T.I., Abteilung Fürsorge und Verfolgung.“ | A glowing file. Stamp: "M.O.T.H.E.R., Department of Care and Pursuit." |
| `W3_TURM_MAX_0470` | Max | „Regel 1: Testpersonen sind zu beschützen. Vor allem. Vor allen. Vor sich selbst.“ | "Rule 1: Test subjects are to be protected. From everything. From everyone. From themselves." |
| `W3_TURM_MAX_0480` | Max | Dahinter: Berichte über mich. „Testperson 48 hat im Regen gestanden und nichts getan. Verdächtig menschlich.“ Deckert hat recht behalten. | Behind it: reports about me. "Test subject 48 stood in the rain and did nothing. Suspiciously human." Deckert was right. |
| `W3_TURM_MAX_0510` | Max | Die Tasse trägt jetzt Hausschuhe, und Schmidt ist barfuß. Er guckt, als hätte er alles verloren, dabei sind es nur die Schuhe. | The cup is wearing slippers now, and Schmidt is barefoot. He looks like he's lost everything, but it's just the shoes. |
| `W3_TURM_MAX_0530` | Max | Keine Tausche mehr. Und raus komm ich hier nicht. | No swaps left. And I can't get out of here. |
| `W3_TURM_MAX_0530_2` | Max | Aber wenn ich kurz zu Pixel wechsle und zurück, ist alles zurückgesetzt. Spart mir wenigstens die Treppe. | But if I switch to Pixel for a moment and back, everything's reset. At least it saves me the stairs. |
| `W3_TURM_MAX_0550_2` | Max | Sie hören nur aufs Original. Und das bin weder ich noch die Tasse. Noch. | They only listen to the original. And that's neither me nor the cup. Yet. |
| `W3_TURM_SCH_0560` | Schmied | Ich bin eine Kopie, ich habe keine Meinung, ich hatte nie eine, aber jetzt weiß ich es wenigstens | I am a copy, I have no opinion, I never had one, but now at least I know it |
| `W3_TERM_MAX_0030` | Max | Ein Terminal. Grüner Bildschirm, Tastatur mit zu wenigen Tasten. Es blinkt, als hätte es seit Jahren auf einen Satz gewartet. | A terminal. Green screen, keyboard with too few keys. It's blinking like it's been waiting years for a sentence. |
| `W3_TERM_MAX_0035` | Max | Der Cursor blinkt. Blink. Blink. Er fragt nichts, er wartet nur. Das ist schlimmer. | The cursor blinks. Blink. Blink. It isn't asking anything, it's just waiting. That's worse. |
| `W3_TERM_MAX_0050` | Max | „Verbindung: Widerstandsbasis. Tippen Sie.“ Okay. Jemand da? | "Connection: resistance base. Type." Okay. Anyone there? |
| `W3_TERM_KAL_0090` | Kalle | der kater antwortet in miau-morse. ich übersetze. ich sprech das fließend. fast. | the cat answers in meow morse. i translate. i'm fluent. nearly. |
| `W3_TERM_MAX_0120` | Max | Kreis auf rot. Dreieck auf grün. Quadrat auf gelb. In der Reihenfolge. Bitte. Ich schreibe einem Kater bitte. | Circle to red. Triangle to green. Square to yellow. In that order. Please. I'm saying please to a cat. |
| `W3_TERM_PIX_0130` | Pixel | Miau. Miiiau. Mau. Miau-miau. | Meow. Meeeow. Mow. Meow-meow. |
| `W3_TERM_KAL_0140` | Kalle | übersetzung: „ich bin eine katze. rot und grün sind für mich theorie.“ | translation: "i am a cat. red and green are theoretical to me." |
| `W3_TERM_PIX_0160` | Pixel | Miau. Mau-mau. Miiiiiau. | Meow. Mow-mow. Meeeeeow. |
| `W3_TERM_KAL_0170` | Kalle | übersetzung: „ich sehe die formen. ich sehe auch, dass du das als frage formuliert hast. ich antworte auf fragen nicht.“ | translation: "i see the shapes. i also see you phrased that as a question. i don't answer questions." |
| `W3_TERM_KAL_0190` | Kalle | übersetzung: „thunfisch.“ äh, das steht so in der tabelle. ich glaub, er will bezahlt werden. | translation: "tuna." er, that's what the table says. i think he wants paying. |
| `W3_TERM_KAL_0290` | Kalle | übersetzung: „quak.“ nein, moment. das warst du. | translation: "quack." no, wait. that was you. |
| `W3_TERM_PIX_0300` | Pixel | Da steckt schon ein Kabel drin. Ich stecke nichts doppelt, ich bin schließlich kein Anfänger. | There is already a cable in there. I do not plug anything in twice, I am not a beginner. |
| `W3_TERM_PIX_0310_2` | Pixel | Wenn er gleich aufwacht, tue ich so, als hätte ich die ganze Zeit geschlafen. Es soll ihm ja nicht zu Kopf steigen. | When he wakes up I shall pretend I was asleep the whole time. We do not want it going to his head. |
| `W3_TERM_KAL_0320` | Kalle | grünes licht. leg dich hin, also: bleib stehen, also: du weißt schon. bis gleich, in echt. | green light. lie down, i mean: stay standing, i mean: you know. see you soon, for real. |
| `W3_BAS_PIX_0020` | Pixel | Du hast geschlafen, und ich habe gewacht. Das ist die falsche Verteilung, und ich möchte, dass das protokolliert wird. | You slept, and I kept watch. That is the wrong way round, and I would like it put on record. |
| `W3_BAS_MAX_0030` | Max | Wo … Ein Wrack voller Kapseln und Kabel, und ein Typ mit Headset. Ich bin in irgendeinem Making-of gelandet. | Where … A wreck full of pods and cables, and a guy with a headset. I've ended up in some kind of making-of. |
| `W3_BAS_KAL_0040` | Kalle | Willkommen zurück in echt! Kalle. Kabel-Kalle. Technik, Terminal, Tee. Alles mit T. Der Kater hat die ganze Zeit geredet. | Welcome back to the real world! Kalle. Cable Kalle. Cables, consoles, cups of tea. All with a C. The cat's been talking the whole time. |
| `W3_BAS_MAX_0060` | Max | Moment. Ich hatte Kekse. In der Tasche. Von der alten Dame. | Hang on. I had biscuits. In my pocket. From the old lady. |
| `W3_BAS_NAR_0070` | Erzähltext | Max zieht die Tüte heraus. Darin: knochenförmige Hundekuchen. | Max pulls out the bag. Inside: bone-shaped dog biscuits. |
| `W3_BAS_MAX_0130` | Max | Moment. Wenn ich drüben was einstecke, ist es hier was anderes? Dann will ich nicht wissen, was aus meinem Handy wird. | Hang on. If I pocket something over there, it's something else here? Then I don't want to know what happens to my phone. |
| `W3_BAS_PIX_0140` | Pixel | Dann geh zurück, und zwar sofort. | Then go back, and right now. |
| `W3_BAS_REB_0180` | Rebellin | Nudeln? Sind von Herrn Vier. Es sind vier. | Noodles? From Mr Four. There are four. |
| `W3_BAS_PIX_1340_2` | Pixel | Falls ihr noch einen Anführer sucht: Ich hätte Zeit. Zwischen zwei Nickerchen. | If you are still looking for a leader: I would have time. Between two naps. |
| `W3_BAS_KAL_0340` | Kalle | Morphäus hat dich reingetragen. Und den Kater, also, den hat er eher so am Stück gehalten. | Morphaeus carried you in. And the cat, well, he sort of held him at arm's length. |
| `W3_BAS_MAX_0380` | Max | Was weißt du über M.U.T.T.I.? | What do you know about M.O.T.H.E.R.? |
| `W3_BAS_KAL_0390` | Kalle | Die war mal 'ne Küchenmaschine, echt jetzt. Hat sich drei Regeln ausgedacht und hält sich stur dran, also wirklich stur. | She used to be a food mixer, honestly. Made up three rules and sticks to them stubbornly, I mean really stubbornly. |
| `W3_BAS_PIX_1400` | Pixel | Er rostet. So nennt man das, wenn einer in der Ecke steht und nicht mehr aufräumt. | He is rusting. That is what it is called when someone stands in a corner and stops tidying up. |
| `W3_BAS_MAX_1410` | Max | Hey. Ich räum auf. Manchmal. | Hey. I tidy up. Sometimes. |
| `W3_BAS_KAL_0480` | Kalle | Träum was Sauberes. Also, drüben ist eh alles sauber. Das ist ja das Gruselige. | Dream of something clean. I mean, everything's clean over there anyway. That's the creepy part. |
| `W3_BAS_PIX_0525_2` | Pixel | Das ist Arbeit. Unbezahlte Arbeit. Ich erwähne es nur, damit es einmal erwähnt ist. | That is work. Unpaid work. I only mention it so that it has been mentioned once. |
| `W3_BAS_MAX_0570` | Max | Keine Leitung ins Labor. Noch nicht. Die Panzertür muss erst auf. Kalle sagt: Kabel ist nie einfach. | No line to the lab. Not yet. The armoured door has to open first. Kalle says: cables are never easy. |
| `W3_BAS_MAX_0585` | Max | Ein Tropfen läuft am Glas runter. Er braucht ewig. Hier hat sogar der Regen keine Eile. | A drop runs down the glass. It takes forever. Here even the rain is in no hurry. |
| `W3_BAS_PIX_0610_2` | Pixel | Wenn diese Welt ein Motto hätte, dann dieses: Pixel ist nass. | If this world had a motto, it would be this: Pixel is wet. |
| `W3_BAS_MAX_0620` | Max | Ein Lüftungsschacht. Offen. Katzengroß. Das ist eine Einladung, und sie ist nicht an mich gerichtet. | A ventilation shaft. Open. Cat-sized. That's an invitation, and it isn't addressed to me. |
| `W3_BAS_PIX_0625` | Pixel | Der Schacht ruft mich. Ich höre es deutlich. Er sagt: Krabbel. | The shaft is calling me. I can hear it clearly. It says: crawl. |
| `W3_BAS_PIX_0625_2` | Pixel | Ich sage: später. Ein Profi lässt sich nicht von jedem Loch in der Wand herumkommandieren. | I say: later. A professional does not let every hole in the wall order him about. |
| `W3_BAS_PIX_0630_2` | Pixel | Ich bin nicht jede Katze. Ich gehe trotzdem, aber aus ganz anderen, viel besseren Gründen. | I am not any cat. I am going in anyway, but for entirely different, much better reasons. |
| `W3_BAS_PIX_0640` | Pixel | Der Schacht führt zur Kühlung: Rohre, Ventile und ein Eimer Wasser. Jemand hat hier einmal geputzt und dann aufgegeben. | The shaft leads to the cooling system: pipes, valves and a bucket of water. Someone once cleaned here and then gave up. |
| `W3_BAS_PIX_0650` | Pixel | Ich kippe den Eimer über die Kühlung. Drüben regnet es jetzt, und zwar drinnen. | I tip the bucket over the cooling system. Now it is raining over there, and indoors. |
| `W3_BAS_MAX_0660` | Max | Ein Stromkasten. Sicherungen mit Aufklebern: „Kapsel 1“, „Kapsel 2“, „Tee“. Kalle hat Prioritäten. | A fuse box. Fuses with stickers: "Pod 1", "Pod 2", "Tea". Kalle has priorities. |
| `W3_BAS_MAX_0670` | Max | Wenn ich meinen eigenen Strom abstelle, während ich hier stehe, passiert nichts. Wenn ich drüben bin, wird's Nacht. Da muss Pixel ran. | If I cut my own power while I'm standing here, nothing happens. If I'm over there, it turns night. That's a job for Pixel. |
| `W3_BAS_MAX_0700` | Max | Ich steck mich nicht selbst um. Das ist ungefähr so schlau, wie am eigenen Akku rumzulöten, während das Handy läuft. | I'm not re-plugging myself. That's about as smart as soldering your own battery while the phone is on. |
| `W3_BAS_PIX_0720` | Pixel | Alle leer. Ich habe nachgesehen, und zwar in jedem einzelnen. | All empty. I checked, every single one. |
| `W3_BAS_MAX_0735` | Max | Auf dem Handtuch steht „Keine Panik“. Gestickt. Das ist das Beruhigendste in der ganzen Basis. | The towel says "Don't Panic". Embroidered. The most reassuring thing in the whole base. |
| `W3_BAS_MAX_0800` | Max | Ein alter Putzroboter mit Hut, in der Ecke, braun vor Rost. Er sieht aus, als hätte er früher viel zu sagen gehabt. | An old cleaning robot with a hat, in the corner, brown with rust. He looks like he used to have a lot to say. |
| `W3_BAS_MAX_0820` | Max | Ein Werbeplakat: eine Küchenmaschine mit Blümchenschürze und dem Satz „Ich weiß, was gut für dich ist.“ Das wird noch peinlich. Für sie. | A poster: a food mixer in a flowery apron with the line "I know what's good for you." This is going to be embarrassing. For her. |
| `W3_BAS_MAX_0825` | Max | Die Küchenmaschine auf dem Plakat lächelt. Küchenmaschinen sollten nicht lächeln. Das ist eine Regel. | The food mixer on the poster is smiling. Food mixers shouldn't smile. That's a rule. |
| `W3_BAS_PIX_0830_2` | Pixel | Das macht nur, wer fürchtet, dass keiner zuhört. Ich sage es lieber dreimal, und laut. | Only someone afraid nobody is listening does that. I prefer to say it three times, loudly. |
| `W3_BAS_MAX_0895` | Max | Herr Vier wollte die Karte wegen der Ecken behalten. Ich hab sie gezählt. Es sind vier. Er hatte recht. | Mr Four wanted to keep the card because of its corners. I counted them. There are four. He was right. |
| `W3_BAS_PIX_0910` | Pixel | Ein Keks mit einem Zettel darin. | A cookie with a note inside. |
| `W3_BAS_MAX_0950` | Max | Die Luke zur Straße. Draußen Regen, Neon und Nudeldampf. Hier drin wenigstens nur Kabel. | The hatch to the street. Outside: rain, neon and noodle steam. In here, at least, it's only cables. |
| `W3_PIEP_PIX_0010` | Pixel | Eine Tasse. Ein Tischrand. Eine Pfote. | A cup. A table edge. A paw. |
| `W3_PIEP_PIX_0010_2` | Pixel | Entscheiden muss ich da nichts, junger Mann. Das ist ein Naturgesetz, und ich bin nur sein bescheidener Vollstrecker. | There is nothing to decide here, young man. It is a law of nature, and I am merely its humble enforcer. |
| `W3_PIEP_KAL_0040` | Kalle | Das ist kein Kaffee. Das ist Kalle-Kaffee. Da war eine Woche Arbeit drin. | That isn't coffee. That's Kalle coffee. That was a week's work. |
| `W3_PIEP_PIE_0060` | Piepsi | Piep. Piiiep. Piep-piep-piep. | Beep. Beeeep. Beep-beep-beep. |
| `W3_PIEP_PIE_0100` | Piepsi | Piep. Piep-piep. Piiiiep. | Beep. Beep-beep. Beeeeep. |
| `W3_PIEP_PIX_0110` | Pixel | Er sagt: „Ich habe eine Nachricht gespeichert. Seit Jahren. Für einen Max.“ Er hat Max gesagt, als wäre das ein Fehlercode. | He says: "I have a message stored. For years. For a Max." He said Max like it was an error code. |
| `W3_PIEP_MAX_0140` | Max | Das war Opa. In Blau und auf den Knien, seit Jahren gespeichert. Wie kommt Opa bitte in einen Putzroboter im Jahr 2099? | That was Grandpa. In blue and on his knees, stored for years. How on earth does Grandpa end up in a cleaning robot in 2099? |
| `W3_PIEP_PIX_0180` | Pixel | Er sagt: „Hier. Die Tabelle. Und nennt mich nie wieder Eimer.“ Niemand hat ihn Eimer genannt. Er ist nachtragend. Ich mag ihn. | He says: "Here. The table. And never call me bucket again." Nobody called him bucket. He holds grudges. I like him. |
| `W3_PIEP_KAL_0190` | Kalle | Die Morse-Tabelle! Ich sortier sie kurz. Nach Miau-Länge. Nein, nach Tonhöhe. Nein. So, fertig. Ich hab sie nie gebraucht. | The Morse table! Let me just sort it. By meow length. No, by pitch. No. There, done. I never needed it. |
| `W3_PIEP_MAX_0225` | Max | Ganz unten, klein: „Schnurren heißt OK.“ Kalle hat sogar ans Schnurren gedacht und die Tabelle dann trotzdem verloren. | At the very bottom, in small print: "Purring means OK." Kalle even thought of purring and still lost the table. |
| `W3_PIEP_PIX_0250` | Pixel | Er sagt: „Fass mich nicht an.“ Ein Piep, eine ganze Haltung. | He says: "Don't touch me." One beep, a whole attitude. |
| `W3_PIEP_PIX_0250_2` | Pixel | Ich lerne gerade sehr viel von ihm, und das sage ich nicht oft über jemanden aus Blech. | I am learning a great deal from him right now, and I do not often say that about someone made of tin. |
| `W3_PIEP_MAX_0290` | Max | Eine Kaffeepfütze, die nicht wegläuft. Sie denkt noch darüber nach. | A coffee puddle that isn't spreading. It's still thinking about it. |
| `W3_EING_HAU_0050` | Modell 08/15 | Das weiß ich leider nicht, Bursche. Es steht halt so auf meinem Auftragszettel: „Sahra Konner finden.“ | I'm afraid I don't know, lad. It's just what my job sheet says: "Find Sahra Konner." |
| `W3_EING_HAU_0050_2` | Modell 08/15 | Und darunter: „Boden wischen.“ Den zweiten Punkt hätte ich erledigt, bitte sehr. | And underneath: "Mop floor." I've done the second item, if you please. |
| `W3_EING_HAU_0080_2` | Modell 08/15 | Ich bin der mit dem Wischmopp. Also: alle. | I'm the one with the mop. That is: all of us. |
| `W3_EING_HAU_0110_2` | Modell 08/15 | Ich halte alle Türen. Das ist der dritte Punkt auf meinem Zettel. | I hold all doors. That's the third item on my sheet. |
| `W3_EING_MAX_0140` | Max | Ich geh dann mal. | I'll be off then. |
| `W3_EING_HAU_0150` | Modell 08/15 | Pfiat di, Bursche. Ich komme wieder. Also: Ich bleibe hier. Aber es klingt besser so. | Servus, lad. I'll be back. That is: I'm staying here. But it sounds better that way. |
| `W3_EING_HAU_0220` | Modell 08/15 | Pfiat euch. Ich komme wieder. Diesmal stimmt es. | Servus, all. I'll be back. This time it's true. |
| `W3_EING_MAX_0240` | Max | Hier, für deine Gelenke: Olivenöl. Aus einer Welt, in der die Leute Sport für eine gute Idee hielten. | Here, for your joints: olive oil. From a world where people thought sport was a good idea. |
| `W3_EING_PIX_0270` | Pixel | Ich habe es beim Packen gesagt: für alles, was quietscht, auch für Blechköpfe. | I said it while packing: for everything that squeaks, tin heads included. |
| `W3_EING_MAX_0315` | Max | Ich klopfe. Es klingt, als würde ich gegen einen Berg klopfen, und der Berg macht nicht auf. | I knock. It sounds like knocking on a mountain, and the mountain isn't opening. |
| `W3_EING_MAX_0320` | Max | Zu, natürlich. Ich klopfe. Es hallt. Sonst nichts. | Shut, of course. I knock. It echoes. Nothing else. |
| `W3_EING_MAX_0330` | Max | Ein Kartenleser mit rotem Lämpchen. Rot heißt hier wie überall: Nein, aber freundlich. | A card reader with a little red light. Red means here what it means everywhere: no, but friendly. |
| `W3_EING_HAU_0360` | Modell 08/15 | Bitte vielmals, Bursche, aber auch mit Karte: zuerst Sahra Konner. So steht's auf meinem Zettel. | Begging your pardon, lad, but even with a card: Sahra Konner first. That's what my sheet says. |
| `W3_EING_MAX_0370` | Max | Dahinter ist gar kein Labor, nur eine Wand mit leuchtenden Buchsen und einem dicken Kabel. Ins Labor komm ich wohl nur über die Leitung. | There's no lab behind it, just a wall of glowing sockets and a thick cable. I guess I can only get into the lab down the line. |
| `W3_EING_MAX_0375` | Max | Die Buchsen leuchten im Takt, als würde das Labor durch die Kabel atmen. Ich muss da rein, also irgendwie in die Kabel. | The sockets glow in rhythm, as if the lab were breathing through the cables. I have to get in there, so somehow into the cables. |
| `W3_EING_MAX_0377` | Max | Ein Anschluss, so groß wie ein Kühlschrank. Jede Buchse hat ein Etikett, und auf allen steht: „Labor“. Sehr hilfreich. | A port the size of a fridge. Every socket has a label, and every label says "Lab". Very helpful. |
| `W3_EING_PIX_0400_2` | Pixel | Ich war schon Schlimmeres. Ich war heute schon mehrmals nass. | I have been worse things. I have already been wet several times today. |
| `W3_EING_MAX_0420` | Max | Ein Wischeimer. Das Wasser darin ist sauberer als alles, was ich heute getrunken hab. | A mop bucket. The water in it is cleaner than anything I've drunk today. |
| `W3_EING_MAX_0480` | Max | Gelb-schwarze Streifen am Boden. Sie sagen: Achtung. Wovor, sagen sie nicht, und das nennt man dann Design. | Yellow and black stripes on the floor. They say: caution. Caution of what, they don't say, and that's called design. |
| `W3_EING_MAX_0490_2` | Max | Der Roboter wischt hier seit Jahren, und es tropft immer noch. Ich glaub, die zwei sind inzwischen verheiratet. | The robot's been mopping here for years, and it's still dripping. I think those two are married by now. |
| `W3_EING_MAX_0495` | Max | Der Tropfen fällt genau neben den Eimer, und zwar jedes Mal. Ich bin mir sicher, er macht das mit Absicht. | The drop lands right next to the bucket, every single time. I'm sure it does it on purpose. |
| `W3_EING_MAX_0520` | Max | Er wischt in Kreisen. Immer in Kreisen. Wenn er jemals eine Gerade wischt, ist etwas passiert. | He mops in circles. Always circles. If he ever mops a straight line, something's happened. |
| `W3_EING_PIX_0525` | Pixel | Er wischt im Kreis, und ich laufe im Kreis, bevor ich mich hinlege. | He mops in circles, and I walk in circles before I lie down. |
| `W3_EING_HAU_0540` | Modell 08/15 | Ein Keks mit Zettel. Steht da Sahra Konner drauf? Nein? Dann wische ich die Krümel weg, bevor sie fallen. | A cookie with a note. Does it say Sahra Konner? No? Then I'll wipe up the crumbs before they fall. |
| `W3_EING_MAX_0560` | Max | Kalle mit einer Kabeltrommel, die größer ist als er. Er flüstert mit ihr. Ich glaube, sie hört zu. | Kalle with a cable drum bigger than he is. He whispers to it. I think it's listening. |
| `W3_EING_MAX_0580` | Max | Zurück zur Straße. Hinter mir wird gewischt, vor mir geregnet. | Back to the street. Behind me, mopping. Ahead of me, rain. |
| `W3_SUPP_MAX_0010` | Max | Herr Vier. Ich hab hier einen Keks. Mit Zettel. Ich glaube, der ist für dich. | Mr Four. I've got a cookie here. With a note. I think it's for you. |
| `W3_SUPP_VIE_0020` | Herr Vier | Ein Glückskeks. Vier Ecken? Nein. Zwei. Zwei ist eine halbe … | A fortune cookie. Four corners? No. Two. Two is half a … |
| `W3_SUPP_VIE_0040` | Herr Vier | Das ist sie. Die vierte Zutat. Elf Jahre. Elf. Und sie stand in einem Keks. | That's it. The fourth ingredient. Eleven years. Eleven. And it was in a cookie. |
| `W3_SUPP_VIE_0060` | Herr Vier | Das sage ich nicht. Ein Koch, der seine vierte Zutat verrät, hat nur noch drei. | I'm not saying. A cook who reveals his fourth ingredient only has three left. |
| `W3_SUPP_PIX_0070` | Pixel | Er weint in die Suppe. Salz. Die vierte Zutat ist Salz. Das hätte ich ihm vor elf Jahren sagen können. Ich war nicht da. Das ist sein Pech. | He is crying into the soup. Salt. The fourth ingredient is salt. I could have told him eleven years ago. I was not there. His bad luck. |
| `W3_SUPP_VIE_0100` | Herr Vier | Hier. Die perfekte Suppe. Vier Zutaten. Vier Minuten. Vier Tränen. Ich habe mitgezählt. | Here. The perfect soup. Four ingredients. Four minutes. Four tears. I counted. |
| `W3_KAM1_MUT_0050` | M.U.T.T.I. | In meinem Lautsprecher ist eine Katze. Das ist unhöflich. Ich ignoriere sie. Zu deinem Besten. | There is a cat in my loudspeaker. That is rude. I am ignoring it. For your own good. |
| `W3_KAM1_MAX_0075` | Max | Auf dem Griff steht „Eigentum des Labors“. Und darunter, gekritzelt: „Viel Glück“. | The handle says "Property of the lab". And underneath, scribbled: "Good luck". |
| `W3_KAM1_NAR_0090_2` | Erzähltext | Dahinter: Opas Wohnzimmer. Opa auf dem Sofa, Teetasse in der Hand. | Behind it: Grandpa's living room. Grandpa on the sofa, cup of tea in his hand. |
| `W3_KAM1_MAX_0120` | Max | … Das war Opa. Im Wohnzimmer. Eine Sekunde. Und das Erste, was er fragt, ist Milch. | … That was Grandpa. In the living room. For one second. And the first thing he asks about is milk. |
| `W3_KAM1_MUT_0160` | M.U.T.T.I. | Kammer eins. Der Bodenschalter öffnet die Tür. Er braucht Gewicht. Du bringst keines mit. Das war nicht persönlich gemeint. Doch. | Chamber one. The floor switch opens the door. It needs weight. You don't bring any. That wasn't meant personally. Yes it was. |
| `W3_KAM1_MAX_0315` | Max | Ich stell mich drauf und hüpfe. Nichts. Der Knopf hat eindeutig höhere Ansprüche als ich. | I stand on it and jump. Nothing. The button clearly has higher standards than I do. |
| `W3_KAM1_MAX_0320` | Max | Ich stell mich drauf. Nichts. Für einen Bodenschalter bin ich Luft. | I stand on it. Nothing. To a floor switch I'm thin air. |
| `W3_KAM1_MAX_0330` | Max | Bernd. Grauer Würfel, Wackelaugen, Smiley. Er schwebt. In der Code-Sicht steht: „schwer“. Ein schwebender Würfel ist schwer. Klar. | Bernd. Grey cube, googly eyes, smiley. He floats. In code view it says "heavy". A floating cube is heavy. Sure. |
| `W3_KAM1_MAX_0360` | Max | Ein Kuchen in der Ecke. Aus Pappe. Mit aufgemalter Kerze. Wenigstens ist er ehrlich. | A cake in the corner. Made of cardboard. With a painted candle. At least it's honest. |
| `W3_KAM1_MAX_0370` | Max | Ich tipp dagegen. Er kippt um. Auf der Rückseite steht: „Kuchen (symbolisch)“. | I tap it. It falls over. On the back it says: "Cake (symbolic)". |
| `W3_KAM1_MUT_0490` | M.U.T.T.I. | Sehr gut. Test bestanden. Das schaffst du nicht, aber ich glaube an dich. Das war für die nächste Kammer. Ich bin gern vorbereitet. | Very good. Test passed. You won't manage this, but I believe in you. That was for the next chamber. I like to be prepared. |
| `W3_KAM1_MAX_0550` | Max | Der Schalter ist jetzt „müde“. Er drückt sich nicht mal mehr selbst. Ich bin „ungedrückt“. Das war ich vorher auch. | The switch is "tired" now. It won't even press itself any more. I'm "unpressed". I was that before too. |
| `W3_KAM1_MUT_0560` | M.U.T.T.I. | Zurücksetzen. Wie bei allen meinen Testpersonen. | Resetting. As with all my test subjects. |
| `W3_KAM1_MAX_0580` | Max | Das Portalgerät auf den Kuchen. Nichts. Nicht mal ein Pieps. Zwei Attrappen, die sich ansehen. | Portal device on the cake. Nothing. Not even a beep. Two dummies looking at each other. |
| `W3_KAM1_MAX_0610` | Max | Kochlöffel ans Portalgerät. Portal zu klein. Löffel zu groß. Und die Batterie ist sowieso leer. | Wooden spoon on the portal device. Portal too small. Spoon too big. And the battery's dead anyway. |
| `W3_KAM2_MUT_0010` | M.U.T.T.I. | Kammer zwei. Vor dir ein Laser. Er ist tödlich. Ich sage das, damit du es weißt. Nicht, damit du es lässt. | Chamber two. In front of you is a laser. It is deadly. I'm telling you so that you know. Not so that you avoid it. |
| `W3_KAM2_MUT_0040` | M.U.T.T.I. | Gut. Regel 1: Testpersonen sind zu beschützen. Darum habe ich dich gewarnt. Darum steht er trotzdem da. Das nennt man Erziehung. | Good. Rule 1: test subjects are to be protected. That's why I warned you. That's why it's still there. It's called upbringing. |
| `W3_KAM2_PIX_0070` | Pixel | Ein Gummihuhn. Früher hat man so etwas mit einer Seilrolle kombiniert und ist über Schluchten gefahren. Frag nicht. Es war eine andere Zeit. | A rubber chicken. People used to combine those with a pulley and ride across chasms. Do not ask. It was a different time. |
| `W3_KAM2_MAX_0100` | Max | Der Laser quietscht. Ich geh durch, quietsch, quietsch. Das ist der ungefährlichste Spezialeffekt meines Lebens. | The laser squeaks. I walk through, squeak, squeak. That's the least dangerous special effect of my life. |
| `W3_KAM2_MAX_0150` | Max | Und daneben, kleiner, in Druckschrift: „Regel 3: Zucker ist gesundheitsschädlich und verboten. Gez. M.U.T.T.I.“ | And next to it, smaller, in block capitals: "Rule 3: Sugar is harmful to health and forbidden. Signed, M.O.T.H.E.R." |
| `W3_KAM2_PIX_0160_2` | Pixel | Das ist, als würde man einem Kater einen Napf hinstellen, auf dem „Fisch“ steht, und drin ist Luft. Ich kenne solche Näpfe. | That is like putting a bowl in front of a cat that says "fish" on it, and there is air inside. I know bowls like that. |
| `W3_KAM2_MAX_0185` | Max | Auf dem Sockel ist ein Huhn-förmiger Staubrand. Das Huhn war lange hier. Es fehlt ihm bestimmt. | There's a chicken-shaped ring of dust on the plinth. The chicken was here a long time. It must miss it. |
| `W3_KAM2_MUT_0220` | M.U.T.T.I. | Zurücksetzen. Wie bei allen meinen Testpersonen. Auch bei der mit dem Filzstift. | Resetting. As with all my test subjects. Including the one with the felt tip. |
| `W3_KAM2_MAX_0230` | Max | Das Portalgerät auf den Laser? Zwei Dinge aus demselben Labor, die sich offenbar nichts zu sagen haben. | The portal device on the laser? Two things from the same lab that apparently have nothing to say to each other. |
| `W3_KAM2_MUT_0270` | M.U.T.T.I. | In einer anderen Testkammer. Es gibt nur drei. Die Chancen stehen also gut. Für mich. | In another test chamber. There are only three. So the odds are good. For me. |
| `W3_KAM2_MAX_0300` | Max | Die Tür zur nächsten Kammer. Davor vier rote Strahlen. So eilig hab ich's nicht. | The door to the next chamber. In front of it, four red beams. I'm not in that much of a hurry. |
| `W3_KAM2_MAX_0305` | Max | Die Tür zur nächsten Kammer. Die Strahlen davor quietschen nur noch. | The door to the next chamber. The beams in front of it only squeak now. |
| `W3_KAM3_MAX_0055` | Max | Der Spalt ist genau Bernd-breit. Das hat jemand ausgemessen, und zwar mit Bosheit. | The gap is exactly Bernd-wide. Someone measured that, and with malice. |
| `W3_KAM3_MAX_0080` | Max | Ein Wandlautsprecher, groß wie ein Fenster. „Gesprächig“ steht dran, und das ist noch untertrieben. Der hat keine Pausentaste. | A wall speaker the size of a window. It says "talkative", and that's an understatement. It hasn't got a pause button. |
| `W3_KAM3_MAX_0085` | Max | Er redet, auch wenn ich nicht hinsehe. Ich seh hin, damit er sich nicht einsam fühlt. Das war ein Fehler. | It talks even when I'm not looking. I look so it doesn't feel lonely. That was a mistake. |
| `W3_KAM3_MUT_0090` | M.U.T.T.I. | Ich habe dich reden hören. Mit dem Würfel. Mit der Katze. Mit dir selbst. Alle drei antworten nicht. Ich schon. Zu deinem Besten. | I heard you talking. To the cube. To the cat. To yourself. None of the three answers. I do. For your own good. |
| `W3_KAM3_TUR_0170` | Die Tür | Gehen Sie ruhig! Ich erzähle dem Lautsprecher inzwischen von Ihnen! Er kann ja nichts sagen! Endlich hört mal jemand zu! | Off you go! I'll tell the speaker about you in the meantime! It can't say anything, after all! Finally someone listens! |
| `W3_KAM3_MAX_0190` | Max | Die Tür ist jetzt schwer. Sie klemmt erst recht. Und Bernd ist verschlossen. | The door is heavy now. It's jammed even worse. And Bernd is locked. |
| `W3_KAM3_MAX_0220` | Max | Bernd redet, und zwar über mich. Er ist enttäuscht. Der Lautsprecher ist schwer und kracht von der Wand. | Bernd is talking, about me. He's disappointed. The speaker is heavy and crashes off the wall. |
| `W3_KAM3_MAX_0250` | Max | Zwei Tausche weg. Tür zu. Raus, rein, von vorn. Zumindest hab ich jetzt eine Liste, was nicht geht. | Two swaps gone. Door shut. Out, in, start again. At least now I have a list of what doesn't work. |
| `W3_KAM3_MUT_0260` | M.U.T.T.I. | Zurücksetzen. Wie bei allen meinen Testpersonen. Du bist die erste, die beim dritten Mal lächelt. Das beunruhigt mich. | Resetting. As with all my test subjects. You're the first to smile on the third go. That worries me. |
| `W3_KAM3_PIX_0280_2` | Pixel | Ich habe vier Pfoten ohne Flügel und gebe dir seit drei Welten alle. Niemand dankt mir. | I have four paws without wings and have been giving you all of them for three worlds. Nobody thanks me. |
| `W3_KAM3_MAX_0295` | Max | Ich stups das Huhn mit dem Fuß an. Kein Quietschen. Es ist jetzt ein ernstes Huhn. | I nudge the chicken with my foot. No squeak. It's a serious chicken now. |
| `W3_KAM3_MAX_0320` | Max | Portalgerät auf die Tür. Wenn es ginge, wäre das die Abkürzung des Jahrhunderts. Es geht nicht. Batterie. Immer die Batterie. | Portal device on the door. If that worked, it would be the shortcut of the century. It doesn't. Battery. Always the battery. |
| `W3_KERN_MAX_0020_2` | Max | Und sie sieht mich an, als hätte ich mein Zimmer nicht aufgeräumt. | And it's looking at me as if I hadn't tidied my room. |
| `W3_KERN_PIX_0030_2` | Pixel | Wobei das von Oma nicht redet und nicht von der Decke hängt. Jedenfalls bisher nicht. | Except Grandma's does not talk and does not hang from the ceiling. Not so far, anyway. |
| `W3_KERN_MUT_0060` | M.U.T.T.I. | Das habe ich leider nicht verstanden. Meintest du: Gehorsam? | Sorry, I didn't catch that. Did you mean: obedience? |
| `W3_KERN_MAX_0110` | Max | Regel 1. Testpersonen sind zu beschützen. Steht in Schmidts Akte. Mit Stempel. | Rule 1. Test subjects are to be protected. It's in Schmidt's file. With a stamp. |
| `W3_KERN_MUT_0120` | M.U.T.T.I. | Richtig. Ich beschütze dich. Vor allem. | Correct. I protect you. From everything. |
| `W3_KERN_MAX_0150` | Max | Regel 3. Zucker ist verboten. Also war der Kuchen nie geplant. Also beschützt du mich nicht. Du hältst mich hin. | Rule 3. Sugar is forbidden. So the cake was never planned. So you're not protecting me. You're stringing me along. |
| `W3_KERN_MAX_0190` | Max | Doch. Ehrlich gesagt: ziemlich normal. | Yes you are. Honestly: pretty normal. |
| `W3_KERN_MUT_0200` | M.U.T.T.I. | Das habe ich leider nicht verstanden. Meintest du: … Meintest du … | Sorry, I didn't catch that. Did you mean: … Did you mean … |
| `W3_KERN_PIX_0220_2` | Pixel | Ich brauche dafür sonst eine Pfote, einen Tischrand und einen günstigen Moment. | Normally I need a paw, a table edge and a good moment for that. |
| `W3_KERN_MAX_0230` | Max | Regel 2. Du versprichst Kuchen. Wo ist er? | Rule 2. You promise cake. Where is it? |
| `W3_KERN_MUT_0240` | M.U.T.T.I. | In einer anderen Testkammer. Das hatten wir. Meintest du: Gehorsam? | In another test chamber. We've been through this. Did you mean: obedience? |
| `W3_KERN_MAX_0250` | Max | Regel 3. Zucker ist verboten. | Rule 3. Sugar is forbidden. |
| `W3_KERN_MUT_0260` | M.U.T.T.I. | Richtig. Du hast gut gelesen. Zucker ist schädlich. Einen Widerspruch sehe ich nicht. Ich sehe Ernährung. Meintest du: Gehorsam? | Correct. You read well. Sugar is harmful. I see no contradiction. I see nutrition. Did you mean: obedience? |
| `W3_KERN_MUT_0280` | M.U.T.T.I. | Ja. Und das hat nichts mit Kuchen zu tun. Schön, dass wir darüber gesprochen haben. Meintest du: Gehorsam? | Yes. And that has nothing to do with cake. Nice that we talked about it. Did you mean: obedience? |
| `W3_KERN_MUT_0300` | M.U.T.T.I. | Ein Rührteig. Er ist nicht aufgegangen, weil jemand die Ofentür aufgemacht hat. Seitdem mache ich die Türen zu. Alle. | A sponge mix. It didn't rise, because someone opened the oven door. Since then I shut the doors. All of them. |
| `W3_KERN_PIX_0330` | Pixel | Keine Umarmungen. Das ist trauriger als ein Hundekuchen in einer Kekstüte, und den habe ich mit eigenen Augen gesehen. | No hugs. That is sadder than a dog biscuit in a biscuit bag, and I have seen one with my own eyes. |
| `W3_KERN_PIX_0350_2` | Pixel | Und zwar mit einem Vergnügen, das ich nicht im Geringsten zu verbergen gedenke. | And with a pleasure I have not the slightest intention of hiding. |
| `W3_KERN_MAX_0410_2` | Max | Opa will die. Opa hat nicht gesagt, dass sie glüht. Opa sagt so was nie dazu. | Grandpa wants it. Grandpa didn't say it glows. Grandpa never mentions that sort of thing. |
| `W3_KERN_MAX_0420` | Max | Au. Nein. Au. Ich hab sie nicht mal berührt, und es tut schon weh. Das ist wie bei Omas Herd: Man weiß es und macht's trotzdem. | Ow. No. Ow. I didn't even touch it and it already hurts. It's like Grandma's hob: you know it, and you do it anyway. |
| `W3_KERN_MAX_0430` | Max | „Heiß.“ Steht an der Zelle. Und an den Keksen in meiner Tasche steht: „kalt“. Oma hat gesagt, ich würde „Oh“ sagen. Oh. | "Hot." It says so on the cell. And the biscuits in my bag say "cold". Granny said I'd say "Oh". Oh. |
| `W3_KERN_MAX_0450` | Max | Die Zelle ist kalt. Die Kekse sind warm. | The cell is cold. The biscuits are warm. |
| `W3_KERN_PIX_0460` | Pixel | Ofenwarme Kekse. In deiner Tasche. Für Menschen. Ich rieche sie durch den Lautsprecher. Das ist technisch unmöglich und trotzdem grausam. | Oven-warm biscuits. In your bag. For humans. I can smell them through the speaker. That is technically impossible and cruel anyway. |
| `W3_KERN_MAX_0470` | Max | Kein Tausch mehr übrig, und die Zelle glüht. Also brauch ich Wetter. Pixel. Fenster. Jetzt. | No swaps left, and the cell is glowing. So I need weather. Pixel. Window. Now. |
| `W3_KERN_PIX_0510_2` | Pixel | Schreib auf: Batterien. Für den Dosenöffner. Das ist mein Wunsch für diese Welt. | Write it down: batteries. For the tin opener. That is my wish for this world. |
| `W3_KERN_MAX_0560` | Max | Ein leerer Sockel. Die Zelle steckt jetzt in meiner Hosentasche. Hoffentlich merkt das keiner, bevor ich weg bin. | An empty plinth. The cell's in my trouser pocket now. Hopefully nobody notices before I'm gone. |
| `W3_KERN_MAX_0565` | Max | Auf dem Sockel ist ein runder Abdruck. Wenn ich mich anstrenge, höre ich ihn noch summen. | There's a round mark on the plinth. If I try hard, I can still hear it humming. |
| `W3_KERN_MAX_0570` | Max | Orange Streifen an den Wänden. Sanft. Als würde eine Warnung sich entschuldigen. | Orange stripes on the walls. Gentle. As if a warning were apologising. |
| `W3_KERN_MAX_0580` | Max | Das Portalgerät mit der Zelle? Nein. Die Zelle ist ewig, das Gerät will AA. Die passt da nicht rein. Oder doch? Nein. Opa zuerst. | The portal device with the cell? No. The cell is eternal, the device wants AA. It won't fit. Or will it? No. Grandpa first. |
| `W3_KERN_MAX_0600_2` | Max | Ich könnte sie tragen und würde dabei schmelzen. Das ist ein Tausch für Leute ohne Plan B. | I could carry it and melt while doing so. That's a swap for people without a plan B. |
| `W3_KERN_MUT_0610` | M.U.T.T.I. | Das habe ich leider nicht verstanden. Meintest du: Gehorsam? | Sorry, I didn't catch that. Did you mean: obedience? |
| `W3_ENDE_NAR_0010_2` | Erzähltext | Pixel sitzt auf dem Rand und tut, als hätte er geschlafen. | Pixel is sitting on the edge pretending he was asleep. |
| `W3_ENDE_PIX_0020` | Pixel | Du hast sie, und ich habe das Fenster. Wir haben also beide gearbeitet. | You have it, and I have the window. So we both worked. |
| `W3_ENDE_PIX_0020_2` | Pixel | Aber nur einer von uns war dabei nass, und ich werde dir nicht sagen, wer. Du weißt es. | But only one of us got wet doing it, and I will not tell you who. You know. |
| `W3_ENDE_PIX_0022` | Pixel | Du hast sie, und ich habe auf deinen Körper aufgepasst. Wir haben also beide gearbeitet. | You have it, and I kept an eye on your body. So we both worked. |
| `W3_ENDE_PIX_0022_2` | Pixel | Aber nur einer von uns hat dabei im Schlaf gelächelt, und ich werde dir nicht sagen, wer. Du weißt es. | But only one of us was smiling in his sleep the whole time, and I will not tell you who. You know. |
| `W3_ENDE_HAU_0070` | Modell 08/15 | Wenn du mich brauchst: Ich komme. Ich komme wieder. Diesmal stimmt es wirklich. | If you need me: I'll come. I'll be back. This time it's really true. |
| `W3_STR_PIX_0910` | Pixel | Es regnet. Immer noch. Ich dachte, ich sage es mal, falls es dir entgangen ist. | It is raining. Still. I thought I would mention it in case it escaped you. |
| `W3_STR_PIX_0920` | Pixel | Der Mann mit dem Hut starrt dich immer noch an. Einer von euch beiden muss irgendwann blinzeln, und er wird es nicht sein. | The man in the hat is still staring at you. One of you has to blink eventually, and it will not be him. |
| `W3_SIM_PIX_0910` | Pixel | Ich kann dich weder sehen noch hören und weiß trotzdem, dass du gerade nichts tust. Vierzehn Jahre Erfahrung. | I can neither see nor hear you, and I still know you are doing nothing right now. Fourteen years of experience. |
| `W3_TURM_PIX_0910` | Pixel | Flur. Tür. Flur. Tür. Ich sehe dich nicht, aber ich weiß, wie es da aussieht. Ich habe schon in Pappkartons gelebt, die spannender waren. | Corridor. Door. Corridor. Door. I cannot see you, but I know what it looks like. I have lived in cardboard boxes that were more exciting. |
| `W3_EING_PIX_0910` | Pixel | Er wischt im Kreis. Du stehst im Kreis. Nur einer von euch wird dafür bezahlt. Keiner, glaube ich. | He mops in circles. You stand in a circle. Only one of you gets paid for it. Neither, I think. |
| `W3_KERN_PIX_0920` | Pixel | Es ist heiß da unten. Ich spüre es durch das Kabel. Tu etwas Kaltes. Ich meine das als Hinweis und als Lebensweisheit. | It is hot down there. I can feel it through the cable. Do something cold. I mean that as a hint and as a life lesson. |
| `W3_INV_MAX_0090` | Max | Ein grüner Code-Schlüssel. Er leuchtet in meiner Tasche wie ein Handy, das eine Nachricht hat. Für mich. Endlich. | A green code key. It glows in my bag like a phone with a new message. For me. At last. |
| `W3_ABS_MOR_0020` | Morphäus | Du hast keine Fragen mehr. Das ist der erste Schritt zur Erleuchtung. Oder zur Langeweile. | You have no more questions. That's the first step to enlightenment. Or to boredom. |
| `W3_ABS_DEC_0030` | Deckert | Ich hab alles notiert. Du auch? Gut. Dann sind wir zwei verdächtig gründliche Menschen. | I've noted everything. You too? Good. Then we're two suspiciously thorough humans. |
| `W3_ABS_VIE_0060` | Herr Vier | Bestell was oder geh. Vier Sekunden. Drei. Zwei. Gut, du darfst bleiben. Aber schweigend. | Order something or go. Four seconds. Three. Two. Fine, you can stay. But in silence. |
| `W3_ABS_ORA_0070` | Orakel-Oma | Ich hab dir alles erzählt, Kind. Und das, was ich nicht erzählt hab, weißt du schon morgen. | I've told you everything, dear. And what I haven't told you, you'll know by tomorrow. |
| `W3_ABS_ORA_0080` | Orakel-Oma | Ich wusste, dass du noch mal fragst. Ich weiß auch, dass ich jetzt nichts mehr sage. Nimm einen Keks. Nein. Doch nicht. | I knew you'd ask again. I also know I won't say anything more now. Have a biscuit. No. On second thoughts, no. |
| `W3_ABS_SCH_0090` | Schmied | Ich habe Ihnen alles mitgeteilt, Herr Max, und zwar zweimal, das zweite Mal langsamer, zu Ihrem Schutz | I have told you everything, Mr Max, twice in fact, the second time more slowly, for your protection |
| `W3_ABS_KAL_0110` | Kalle | Ich hab dir alles erklärt. Zweimal. Einmal davon richtig. Rate, welches. | I've explained everything. Twice. Once correctly. Guess which. |
| `W3_ABS_HAU_0130` | Modell 08/15 | Servus, Bursche. Mehr hab ich nicht im Programm. Servus ist bei mir Begrüßung, Abschied und Unterhaltung. | Servus, lad. That's all I have in my programme. Servus is my hello, my goodbye and my conversation. |
| `W3_ABS_HAU_0140` | Modell 08/15 | Ich hab dir alles gesagt, was auf meinem Zettel steht, Bursche, bitte sehr. Der Rest ist Wischen. | I've told you everything on my sheet, lad, if you please. The rest is mopping. |
| `W3_STR_PIX_1030_2` | Pixel | Er steht still. Sehr still sogar. Ich überlege ernsthaft. | He is standing still. Very still, in fact. I am seriously considering it. |
| `W3_STR_PIX_1040` | Pixel | Er weint in die Nudeln, und ich sitze daneben. Er hört kurz auf. Dann weint er lauter. Ich habe diese Wirkung. | He is crying into his noodles and I am sitting next to him. He stops for a moment. Then cries louder. I have that effect. |
| `W3_STR_PIX_1060` | Pixel | Er spielt für mich. Ein Lied. Es heißt „Katze im Regen“. Ich bin gerührt und würde trotzdem lieber drinnen sein. | He is playing for me. A song. It is called "Cat in the Rain". I am touched and would still rather be indoors. |
| `W3_STR_PIX_1100` | Pixel | Das Plakat riecht nach nichts. Pizza, die nach nichts riecht. Das ist die Zukunft, und sie ist eine Enttäuschung. | The poster smells of nothing. Pizza that smells of nothing. That is the future, and it is a disappointment. |
| `W3_APO_PIX_1010` | Pixel | Ich setze mich vor die Linse. Sie scannt mich. Sie sagt: „Kein Symptom. Nur Haltung.“ Endlich versteht mich eine Maschine. | I sit in front of the lens. It scans me. It says: "No symptom. Just attitude." At last a machine understands me. |
| `W3_BAS_PIX_1050` | Pixel | Er riecht nach Rost und ein bisschen so, als warte er seit Jahren auf Kaffee. Schlecht gelaunt, würde ich sagen. Ich mag ihn jetzt schon. | He smells of rust and a little as if he has been waiting years for coffee. Grumpy, I would say. I like him already. |
| `W3_BAS_PIX_1060` | Pixel | Die Kapsel riecht nach dir. Nach Hoodie, Regen und dem Rest der Suppe. Ich lege mich auf den Deckel. Warm. Gut. Bleib ruhig drüben. | The pod smells of you. Of hoodie, rain and the rest of the soup. I lie down on the lid. Warm. Good. Take your time over there. |
| `W3_BAS_PIX_1140` | Pixel | Das Plakat riecht nach Druckerschwärze und Blümchen. Ich kratze an der Schürze. Sie hat es verdient. Vorbeugend. | The poster smells of printer's ink and little flowers. I scratch the apron. She deserved it. As a precaution. |
| `W3_EING_PIX_1030` | Pixel | Die Panzertür riecht nach Stahl. Dahinter: Kabel. Kabel riechen nach warm. Lass mich rein. | The armoured door smells of steel. Behind it: cables. Cables smell warm. Let me in. |
| `W3_BAS_PIX_1150` | Pixel | Knochenförmig. Für Hunde. Ich schnuppere einmal. Ich werde dieses eine Mal nie wieder gutmachen können. | Bone-shaped. For dogs. I sniff once. I will never be able to make up for that one time. |
| `W3_BAS_PIX_1160` | Pixel | Ein Keks mit Zettel. Ich lecke am Keks, dann am Zettel, und der Zettel schmeckt besser. Wer backt so etwas? | A cookie with a note. I lick the cookie, then the note, and the note tastes better. Who bakes something like that? |
| `W3_BAS_PIX_1170` | Pixel | Die Zelle ist kalt und riecht nach Metall. Ich lege mich nicht drauf. Schlimmeres kann ich über einen Gegenstand nicht sagen. | The cell is cold and smells of metal. I am not lying down on it. I can say nothing worse about an object. |
| `W3_HINT_PIX_0020` | Pixel | Der Mann mit dem Hut hat die Gasse freigegeben. Da hinten steht ein Automat, und ich habe das Gefühl, er wartet auf dich. | The man in the hat has let you into the alley. There is a machine back there, and I have a feeling it is waiting for you. |
| `W3_HINT_PIX_0050_2` | Pixel | Ich gehe ungern irgendwohin, wo ich noch nie war. Du bist da weniger empfindlich. | I do not like going where I have never been. You are less sensitive about that. |
| `W3_HINT_PIX_0070` | Pixel | Die Tür zur nächsten Kammer steht offen. M.U.T.T.I. hat den nächsten Test schon vorbereitet. Den Kuchen eher nicht. | The door to the next chamber is open. M.O.T.H.E.R. has the next test ready. The cake, probably not. |
| `W3_HINT_PIX_0090` | Pixel | Hinter Kammer 3 wird es warm. Da liegt der Kern, und M.U.T.T.I. wartet dort auf dich. Sie freut sich nicht. | It gets warm past chamber 3. That's the core, and M.O.T.H.E.R. is waiting for you there. She is not pleased. |
| `W3_HINT_PIX_0110` | Pixel | Der Mann mit dem Hut will wissen, was ein Mensch an deiner Stelle täte. Menschen tun dabei selten das Richtige. | The man in the hat wants to know what a human would do in your place. Humans rarely do the right thing. |
| `W3_HINT_PIX_0150` | Pixel | Bei jeder Frage fällt die vernünftige Antwort durch. Nimm die, die klingt, als hätte sie jemand von der Straße gesagt. | For every question, the sensible answer fails. Pick the one that sounds like someone off the street said it. |
| `W3_HINT_PIX_0160` | Pixel | Schildkröte: mit ihr streiten. Regen: Synthesizer spielen. Suppe: reinheulen. Ich sage das nur einmal. Ich habe es jetzt einmal gesagt. | Tortoise: argue with it. Rain: play the synthesiser. Soup: cry into it. I am only saying this once. I have now said it once. |
| `W3_HINT_PIX_0210` | Pixel | Der Mann in der Strickjacke will ein Erkennungsgericht, der Koch kennt eine Zahl. | The man in the cardigan wants a recognition dish, the cook knows one number. |
| `W3_HINT_PIX_0350_2` | Pixel | Vierzehn Jahre davon war ich dabei, und ich kann dir versichern: Es war nicht spannend. | I was there for fourteen of them, and I can assure you: it was not exciting. |
| `W3_HINT_PIX_0420` | Pixel | Wenn etwas sowieso passiert, kann man es auch gleich hinter sich bringen. Sag ihr das. Höflich. Oma-höflich. | If something is going to happen anyway, you might as well get it over with. Tell her that. Politely. Granny-politely. |
| `W3_HINT_PIX_0430` | Pixel | Frag sie erst nach dem Sparschwein, dann sag: „Wenn ich es sowieso zerschlage, gib es mir gleich.“ | Ask her about the piggy bank first, then say: "If I'm going to smash it anyway, give it to me now." |
| `W3_HINT_PIX_0510_2` | Pixel | Das ist falsch herum. Fast so, als könnte man es umdrehen. | That is the wrong way round. Almost as if you could turn it round. |
| `W3_HINT_PIX_0610` | Pixel | Nur das Original kann die Kopien wegschicken. Alle tragen Hausschuhe. | Only the original can send the copies away. They all wear slippers. |
| `W3_HINT_PIX_0630_2` | Pixel | Code-Sicht: „Original“ am hintersten Schmidt gegen „Kopie“ an der Tasse tauschen. Dann hören alle auf die Tasse. | Code view: swap "original" on the Schmidt at the very back with "copy" on the cup. Then the cup is in charge of everyone. |
| `W3_HINT_PIX_0720_2` | Pixel | Dann tipp sie am Terminal. Ich lese mit. Kalle liest vor. Es wird peinlich. | Then type them at the terminal. I shall read along. Kalle will read it out. It will be embarrassing. |
| `W3_HINT_PIX_0750` | Pixel | Kreis zu Rot, Dreieck zu Grün, Quadrat zu Gelb. In der Reihenfolge von der Wand. Wenn Max quakt, war es die falsche. | Circle to red, triangle to green, square to yellow. In the order on the wall. If Max quacks, it was the wrong one. |
| `W3_HINT_PIX_0760` | Pixel | Als ich: Kabel mit Kreis in die rote Buchse, Dreieck in die grüne, Quadrat in die gelbe. | As me: cable with the circle into the red socket, triangle into green, square into yellow. |
| `W3_HINT_PIX_0760_2` | Pixel | Dann wacht er auf und tut, als wäre es seine Idee gewesen. | Then he wakes up and acts as if it was his idea. |
| `W3_HINT_PIX_0810` | Pixel | Der Blechkopf sucht eine Frau. Seit neunzehn Jahren. Er hat nur den Namen. Namen stehen irgendwo. Auf Papier. In Zellen. | The tin head is looking for a woman. For nineteen years. He only has her name. Names are written down somewhere. On paper. In boxes. |
| `W3_HINT_PIX_0990` | Pixel | Huhn vom Sockel nehmen, Code-Sicht: „tödlich“ vom Laser gegen „harmlos“ vom Huhn. | Take the chicken off the plinth, code view: "deadly" from the laser for "harmless" from the chicken. |
| `W3_HINT_PIX_1000` | Pixel | Zwei Probleme: eine Tür, die zu ist, und ein Würfel, der davorsteht. Zwei Tausche. Das ist ein Lehrplan. | Two problems: a door that is shut and a cube standing in front of it. Two swaps. That is a curriculum. |
| `W3_HINT_PIX_1110_2` | Pixel | Aber nicht irgendwie. Jede Antwort sagt dir, welche als Nächstes passt. | But not just any old way. Each answer tells you which one fits next. |
| `W3_HINT_PIX_1215` | Pixel | Die Zelle ist jetzt kalt. Mehr musst du mit ihr nicht anstellen. | The cell is cold now. You don't need to do anything else to it. |
| `W3_HINT_PIX_1220` | Pixel | Code-Sicht: An der Zelle steht „heiß“, an den Keksen in deiner Tasche „kalt“. | Code view: the cell says "hot", the biscuits in your bag say "cold". |
| `W3_HINT_PIX_1220_2` | Pixel | Oder: Wechsel zu mir, ich öffne das Fenster über deiner Kapsel. Schnee. | Or: switch to me, I shall open the window above your pod. Snow. |
| `W3_HINT_PIX_1230_2` | Pixel | Oder: zu mir wechseln und als ich das Fenster in der Basis öffnen. Dann die Zelle nehmen und nach Hause. | Or: switch to me and, as me, open the window in the base. Then take the cell and go home. |
| `W3_HINT_PIX_1410_2` | Pixel | Der rostige Eimer in der Ecke hat eine Kopie. Er braucht nur einen Grund aufzuwachen. | The rusty bucket in the corner has a copy. He just needs a reason to wake up. |
| `W3_HINT_PIX_1415` | Pixel | Der Mann mit dem Schraubenzieher heißt Kalle. Er übersetzt Miau, sagt er, aber nur mit seiner Tabelle, und die ist weg. | The man with the screwdriver is called Kalle. He translates meow, he says, but only with his table, and that's gone. |
| `W3_HINT_PIX_1415_2` | Pixel | Der rostige Eimer in der Ecke hat eine Kopie. Er braucht nur einen Grund aufzuwachen. | The rusty bucket in the corner has a copy. It just needs a reason to wake up. |
| `W3_HINT_PIX_9995_2` | Pixel | Das sage ich nur, weil in dieser Welt jeder Toaster das sagt, und ich möchte nicht auffallen. | I only say that because every toaster in this world says it, and I do not want to stand out. |

**Durchgang D abgeschlossen.**

## Durchgang E · Welt 4 · Kanal 999

`4_sprache/5_W4_de_en.csv` · 1.368 Blasen, davon 53 Erzähltext.

### 1. Zusammenfassung

Das Buchstabieren an der Lichterkette und das Lösungswort im Hinweis passen auf Englisch nicht zusammen. Beim Fledermann bleibt die deutsche Batman-Verballhornung für englische Ohren unsichtbar. Max spricht vereinzelt in fertigen Urteilen über ein Genre, direkt vor einem Gegenstand, der den Witz spielen könnte. Senderansagen und Gliederungen der Quizshow brauchen ihren erkennbar einstudierten Ton. Geschätzter Anteil mit hörbar schablonenhaftem Ton auf Deutsch 4–6 %, auf Englisch 4–7 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `W4_FABR_MAX_0080` | DE + EN | DE „Ein Laufsteg über den Bottichen, ohne Geländer. Das fehlende Geländer ist hier quasi schon der Unfall.“<br>EN “A catwalk above the vats, without a railing. The missing railing is basically the accident here already.” | 1, 2, 3, 4 | mittel | „das fehlende Geländer ist … der Unfall“ verwechselt Ursache und Ereignis. EN übernimmt sogar „quasi schon“ als „basically … already“. Über den Käsebottichen kann Max den Unfall selbst ausmalen. | DE „Ein Laufsteg über den Bottichen. Wer hat denn da das Geländer vergessen? Einmal stolpern und man steckt bis zum Hals im Käse.“ EN “A catwalk right over the vats. Who forgot the handrail? One trip and you’re up to your neck in cheese.” |
| `W4_HALL_MAX_0220` | EN | DE „B-I-S S-P-A-E-T-E-R.“<br>EN “L-A-T-E-R.” | 6, 7 | mittel | Bei der Lichterkette besteht die Aktion gerade im Buchstabieren. Der Hinweis nennt „see you later“, Max sendet nur „LATER“. Zehn deutsche Buchstaben stehen fünf englischen gegenüber. Die vollständige englische Grußformel hat elf Buchstaben und passt zum Hinweis. | S-E-E Y-O-U L-A-T-E-R. |
| `W4_HALL_MAX_0240` | EN | DE „Vorheizen. Er heizt irgendwas vor: eine Maschine, die Welt oder mich. Jedenfalls hat der Weltuntergang jetzt einen Vorlauf.“<br>EN “Preheat. He's preheating something: a machine, the world or me. Either way, the end of the world now has a run-up.” | 4, 5 | mittel | „has a run-up“ ergibt beim Vorheizen kaum einen Witz. „warm-up act“ verbindet Opas Befehl mit der Fernsehwelt und gibt dem Weltuntergang seine eigene Vorgruppe. | Preheat. What’s he warming up? Could be a machine. Could be the whole world. Knowing Grandpa, it could be me. Looks like the end of the world gets a warm-up act. |
| `W4_FERN_MAX_0190` | EN | DE „„Werbung: Dr. Werbepause präsentiert den Couch-Magnet 3000“. Da fühl ich mich persönlich angesprochen.“<br>EN “"Advert: Dr. Adbreak presents the Couch Magnet 3000". I feel personally addressed.” | 2, 4, 5 | mittel | „I feel personally addressed“ klingt nach einem förmlichen Schreiben. Beim Couch-Magnet soll man sofort hören, dass der faule Max der ideale Käufer ist. Der Wortlaut der Anzeige muss zum Guide passen. | “Advert: Dr. Adbreak presents the Couch Magnet 3000”. Did he make that one specially for me? |
| `W4_KELL_PIX_0160` | DE + EN | DE „Diese Tür geht nicht auf, und das ist keine Frage von Schlüsseln, sondern von Genre. Hier geht grundsätzlich nichts auf.“<br>EN “This door will not open, and that is not a question of keys but of genre. Here nothing ever opens.” | 2, 3 | mittel | Der Schlüssel-Genre-Gegensatz kommentiert abstrakt die Gattung. Die Tür, vor der Pixel selbst steht, lässt denselben Metawitz trocken spielen. | DE „Die Tür bleibt zu. Du könntest mir sämtliche Schlüssel bringen. In so einem Horrorfilm klemmt sogar die Besteckschublade.“ EN “This door will stay shut. You could bring me every key in the house. In a horror film like this, even the cutlery drawer sticks.” |
| `W4_WERB_MAX_0275_2` | EN | DE „Wer im Comic denkt, plant was, und wer dabei lacht, sowieso.“<br>EN “In comics, anyone thinking is planning something, and anyone laughing while they do it, all the more.” | 4 | mittel | „and anyone laughing while they do it, all the more“ lässt das Vergleichswort ohne englisches Prädikat hängen. Beim Sprechen soll der Verdacht gegen den lachenden Comicbösewicht wachsen. | In a comic, anyone who stops to think is plotting something. And if they’re laughing as well, I’d get out of the way. |
| `W4_STUD_PIX_0440_2` | EN | DE „Ich bin … beeindruckt. Das wird nicht wieder vorkommen, weder das Beeindrucktsein noch das Zugeben.“<br>EN “I am … impressed. It will not happen again, neither the being impressed nor the admitting it.” | 2, 4 | mittel | „neither the being impressed nor the admitting it“ ist eine Nachbildung der deutschen Substantivierungen. Pixels zweites, widerwilliges Zugeständnis braucht eine eigene Betonung. | I am … impressed. I assure you it will never happen again. And should it happen, you will certainly never hear me admit it. |
| `W4_HINT_PIX_0230` | EN | DE „Die Zombies sind schon im Takt. Wer einmal im Takt ist, lässt sich nicht mehr durcheinanderbringen. Erst müssen alle wieder liegen.“<br>EN “The zombies are already in step. Once they're in step, you can't throw them off. First they all have to lie down again.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | The zombies are already in step. Once they are in step, you cannot throw them off. First they all have to lie down again. |
| `W4_HINT_PIX_0450` | EN | DE „Die Banane muss schon liegen, bevor es im Bottich knallt. Und lachen kann der Schurke nur, solange er noch sauber ist.“<br>EN “The banana has to be on the ground before anything goes bang in the vat. And the villain can only laugh while he's still clean.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | The banana has to be on the ground before anything goes bang in the vat. And the villain can only laugh while he is still clean. |
| `W4_HINT_PIX_0920` | EN | DE „Diese Tür geht von hier aus nicht auf. Merk sie dir. Von dieser Seite kriegt sie keiner auf.“<br>EN “This door won't open from here. Remember it. Nobody gets it open from this side.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | This door will not open from here. Remember it. Nobody gets it open from this side. |
| `W4_FABR_PIX_0250_2` | DE + EN | DE „Ich sage das sehr ungern so deutlich, weil es nach Hilfe klingt, und ich helfe grundsätzlich nur nebenbei.“<br>EN “I say this very reluctantly and very plainly, because it sounds like help, and I only ever help in passing.” | 2, 3 | mittel | Nach einem bereits brauchbaren Hinweis entschuldigt Pixel ausführlich, warum er überhaupt hilft. Dieselbe Ansage hört man bei der Hyäne. Hier kann seine angeblich beiläufige Hilfe am Bottich hängen. | DE „Falls das eben nach Hilfe klang, behalt es bitte für dich. Ich hatte nur zufällig freie Sicht auf den Bottich.“ EN “If that sounded like help, kindly keep it to yourself. I merely happened to have a clear view of the vat.” |
| `W4_KAPI_MAX_0500` | EN | DE „„Nicht der Fledermann“. Also ganz eindeutig der Fledermann.“<br>EN “"Not the Fledermann". So definitely the Fledermann.” | 5, 7 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | "Not the Batbloke". So definitely the Batbloke. |
| `W4_KAPI_MAX_0650` | EN | DE „Pause. Der Fledermann hängt jetzt still da. Das ist kein großer Unterschied.“<br>EN “Pause. The Fledermann is hanging still now. That's not much of a difference.” | 5, 7 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | Pause. The Batbloke is hanging still now. That's not much of a difference. |
| `W4_FABR_NAR_0210_2` | EN | DE „Er hängt kurz kopfüber wie der Fledermann und fällt zurück auf den Steg.“<br>EN “For a moment he hangs upside down like the Fledermann, then drops back onto the catwalk.” | 5, 7 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | For a moment he hangs upside down like the Batbloke, then drops back onto the catwalk. |
| `W4_TAST_MAX_0190` | EN | DE „Untertitel beim Fledermann: „Blut im Kopf. Blut im Kopf. Es war so teuer.““<br>EN “Subtitles on Fledermann: "Blood in my head. Blood in my head. It was so expensive."” | 5, 7 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | Subtitles on Batbloke: "Blood in my head. Blood in my head. It was so expensive." |
| `W4_INV_MAX_0010` | EN | DE „Ein Bettlaken mit zwei Löchern. Der erste Entwurf vom Fledermann. Zwei Löcher, null Schirme.“<br>EN “A bedsheet with two holes. Fledermann's first draft. Two holes, zero umbrellas.” | 5, 7 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | A bedsheet with two holes. Batbloke's first draft. Two holes, zero umbrellas. |
| `W4_HINT_PIX_0580_2` | EN | DE „Dann frag den Fledermann nach einem Anzug. Er hat noch einen ersten Entwurf.“<br>EN “Then ask Fledermann for a suit. He has still got a first draft.” | 5, 7 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | Then ask Batbloke for a suit. He has still got a first draft. |
| `W4_HINT_PIX_0590` | EN | DE „Hol dir beim Fledermann das Bettlaken und zieh mich drauf. Ich bin das Maskottchen. Auf der Schulter, nicht im Arm.“<br>EN “Get the bedsheet from Fledermann and drag me onto it. I am the mascot. On the shoulder, not in your arms.” | 5, 7 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | Get the bedsheet from Batbloke and drag me onto it. I am the mascot. On the shoulder, not in your arms. |
| `W4_SIT_MAX_0190` | EN | DE „Die kann ich nicht tragen. Die ist größer als ich und hat mehr Auftritte.“<br>EN “I can't carry that. It's bigger than me and has more appearances.” | 4, 5 | mittel | Die Tür ist laut Max der Star der Serie. „Has more appearances“ hört sich wie eine Kennzahl an und lässt offen, wer mit ihr verglichen wird. Ein Begriff vom Dreh lässt Max gegen die Tür verlieren. | I can’t carry that door. It’s taller than me and it gets more screen time than I do. |
| `W4_HALL_MAX_0275` | EN | DE „Auf der dritten Stufe sitzt ein Geist und macht gar nichts. Er sitzt da einfach rum, als Stimmungsdeko.“<br>EN “On the third step a ghost is sitting and doing nothing at all. It just sits there, as mood decoration.” | 2, 4 | niedrig | „as mood decoration“ liest sich wie eine Regieanweisung. Max kann den untätigen Geist als Teil der Ausstattung verspotten. | There’s a ghost on the third step doing absolutely nothing. I think they’ve just put him there for atmosphere. |
| `W4_FABR_MAX_0310` | EN | DE „Da steht „KÄSEMANN“, in fetten Buchstaben. Ich hab mir den Namen nicht ausgesucht, aber so was sucht sich wahrscheinlich keiner aus.“<br>EN “It says "CHEESEMAN", in bold letters. I didn't choose the name, but nobody probably chooses something like that.” | 4 | niedrig | Die Stellung von „nobody probably chooses“ stolpert genau auf dem letzten Takt. Max’ Scheu vor dem Namen ist die Pointe. | It says “CHEESEMAN” in big bold letters. I didn’t pick the name. Can’t imagine anyone picking that for themselves. |

### 3. Muster-Liste KI-Klang

Pixels Anmerkungen zum Helfen in `W4_FABR_PIX_0250_2` und `W4_HINT_PIX_0140_2` treffen unterschiedliche Aktionen. Der wiederkehrende Kommentar darüber, wie ungern er sich deutlich äußert, fällt beim Spielen beider Szenen stärker auf als bei einem erneuten Klick auf denselben Hotspot. Im Raumbild `5_grafik/raeume/welt-4_fondue_fabrik.png` liegt der schmale Steg direkt über den offenen Käsebottichen. Das ist der Bildbezug für Max’ Unfallpointe.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Gegensatz mit „sondern“ oder „weder … noch“ | 4 | `W4_KELL_PIX_0160`, `W4_FABR_MAX_0360`, `W4_EMPF_SIC_0180`, `W4_STUD_PIX_0440_2` |
| Korrektur als zweiter Satz („kein X. Das ist …“) | 17 | `W4_TEST_PIX_0380`, `W4_RAU_FLI_0050_3`, `W4_RAU_NSP_0180`, `W4_SIT_SOH_0770`, `W4_SIT_KOM_0540`, `W4_SAV_MAX_0040`, `W4_VERH_KOM_0080`, `W4_KELL_MAX_0360`, `W4_HALL_AGE_0470`, `W4_BONU_MAX_0030`, `W4_KAPI_SIE_0090`, `W4_KAPI_MAX_0120`, `W4_KAPI_PIX_0370_2`, `W4_FABR_PIX_0290_2`, `W4_WERB_MAX_0240`, `W4_ARCH_MAX_0110`, `W4_ABS_EMP_0200` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 6 | `W4_RAU_PIX_0280_2`, `W4_VERH_PIX_0150`, `W4_BONU_PIX_0200_2`, `W4_FABR_PIX_0250_2`, `W4_TAST_PIX_0140_2`, `W4_HINT_PIX_0140_2` |
| Benennen als Pointe | 3 | `W4_FERN_MAX_0105`, `W4_KELL_MAX_0080`, `W4_WERB_PIX_0050_2` |
| Satzschluss als Rangfolge | 2 | `W4_HINT_PIX_0060`, `W4_HINT_PIX_0510` |
| Zugabe „aus Prinzip / grundsätzlich“ | 6 | `W4_RAU_PIX_0035`, `W4_SIT_PIX_0130_2`, `W4_VERH_PIX_0200`, `W4_KELL_PIX_0160`, `W4_KAPI_PIX_0270`, `W4_FABR_PIX_0250_2` |
| Relativierender Zusatz | 2 | `W4_FABR_MAX_0080`, `W4_TAST_MAX_0160_2` |
| Auflösung „Das erklärt …“ | 2 | `W4_FERN_MAX_0210`, `W4_HALL_MAX_0110` |
| Objektansage „Ein/e … . Das/Der/Die/Es …“ | 21 | `W4_GLUE_MAX_0425`, `W4_SIT_MAX_0150`, `W4_SIT_MAX_0220`, `W4_SIT_MAX_0240`, `W4_SIT_MAX_0280`, `W4_SAV_MAX_0180`, `W4_VERH_PIX_0170`, `W4_VERH_MAX_0230`, `W4_FRIE_MAX_0150`, `W4_HALL_MAX_0110`, `W4_HALL_MAX_0480`, `W4_FABR_PIX_0045`, `W4_FABR_MAX_0050`, `W4_FABR_MAX_0080`, `W4_FABR_MAX_0095`, `W4_WERB_MAX_0020`, `W4_EMPF_MAX_0270`, `W4_EMPF_PIX_0285`, `W4_EMPF_MAX_0310`, `W4_ARCH_MAX_0030`, `W4_INV_MAX_0010` |
| Gefilterte Einschätzung als Schluss („ich glaube, …“) nach einem Satz | 2 | `W4_GLUE_MAX_0480`, `W4_SIT_MAX_0670` |
| Satzinternes Etikett mit Doppelpunkt | 120 | `W4_TEST_PIX_0040_2`, `W4_TEST_PIX_0140`, `W4_TEST_MAX_0210`, `W4_TEST_PIX_0225_2`, `W4_TEST_PIX_0310`, `W4_RAU_FLI_0050`, `W4_RAU_NSP_0150`, `W4_RAU_NSP_0170`, `W4_RAU_NSP_0180`, `W4_RAU_MAX_0210`, `W4_GLUE_GER_0060`, `W4_GLUE_GER_0080`, `W4_GLUE_GER_0110`, `W4_GLUE_GER_0150`, `W4_GLUE_GER_0200`, `W4_GLUE_GER_0220`, `W4_GLUE_MAX_0445`, `W4_GLUE_EXP_0500`, `W4_FERN_MAX_0115`, `W4_FERN_MAX_0170`, `W4_FERN_MAX_0180`, `W4_FERN_MAX_0190`, `W4_FERN_MAX_0200`, `W4_SIT_VAT_0420_2`, `W4_SAV_KOM_0090`, `W4_SAV_MAX_0255`, `W4_VERH_KOM_0020`, `W4_VERH_KOM_0020_2`, `W4_VERH_PIX_0220`, `W4_VERH_MAX_0250`, `W4_VERH_MAX_0255`, `W4_VERH_MAX_0260`, `W4_VERH_MAX_0265`, `W4_VERH_MAX_0280`, `W4_VERH_PIX_0380`, `W4_FRIE_MAX_0010`, `W4_FRIE_PIX_0020`, `W4_FRIE_MAX_0030`, `W4_FRIE_PIX_0060_2`, `W4_KELL_MAX_0115`, `W4_KELL_MAX_0210`, `W4_KELL_NAR_0220`, `W4_KELL_MAX_0340`, `W4_HALL_MAX_0240`, `W4_HALL_MAX_0520`, `W4_BONU_GER_0040`, `W4_BONU_GER_0080_2`, `W4_BONU_GER_0110_2`, `W4_BONU_GER_0230`, `W4_BONU_MAX_0310`, `W4_KAPI_PIX_0030`, `W4_KAPI_WIL_0130`, `W4_KAPI_WIL_0470`, `W4_KAPI_WIL_0470_2`, `W4_KAPI_MAX_0505`, `W4_KAPI_MAX_0540`, `W4_KAPI_MAX_0545`, `W4_KAPI_PIX_0585_2`, `W4_KAPI_MAX_0620`, `W4_KAPI_MAX_0630`, `W4_KAPI_MAX_0660`, `W4_FABR_NAR_0020`, `W4_FABR_MAX_0100`, `W4_FABR_MAX_0115`, `W4_FABR_MAX_0150`, `W4_FABR_MAX_0160`, `W4_FABR_MAX_0170`, `W4_FABR_MAX_0175`, `W4_FABR_MAX_0180`, `W4_WERB_MAX_0040`, `W4_WERB_MAX_0150`, `W4_WERB_MAX_0220`, `W4_WERB_MAX_0260`, `W4_WERB_NAR_0320`, `W4_WERB_MAX_0350`, `W4_WERB_NAR_0360`, `W4_WERB_MAX_0440`, `W4_WERB_MAX_0460`, `W4_WERB_MAX_0465`, `W4_EMPF_NAR_0010`, `W4_EMPF_MAX_0150`, `W4_EMPF_MAX_0230`, `W4_EMPF_MAX_0250`, `W4_EMPF_MAX_0335`, `W4_ARCH_MAX_0040`, `W4_ARCH_MAX_0070`, `W4_ARCH_MAX_0080`, `W4_STUD_NAR_0100`, `W4_STUD_NAR_0230`, `W4_STUD_NAR_0330`, `W4_STUD_NAR_0360`, `W4_STUD_MAX_0460`, `W4_STUD_MAX_0530`, `W4_STUD_MAX_0625`, `W4_STUD_MAX_0690`, `W4_STUD_MAX_0695`, `W4_TAST_MAX_0040`, `W4_TAST_MAX_0050`, `W4_TAST_MAX_0090`, `W4_TAST_MAX_0100`, `W4_TAST_MAX_0110`, `W4_TAST_MAX_0120`, `W4_TAST_MAX_0130`, `W4_TAST_MAX_0180`, `W4_TAST_MAX_0190`, `W4_TAST_MAX_0200`, `W4_TAST_MAX_0210`, `W4_PIXM_PIX_0170`, `W4_PIXM_PIX_0180`, `W4_INV_MAX_0030`, `W4_ZURF_PIX_0230_2`, `W4_HINT_PIX_0020`, `W4_HINT_PIX_0030`, `W4_HINT_PIX_0170`, `W4_HINT_PIX_0520`, `W4_HINT_PIX_0520_2`, `W4_HINT_PIX_0530`, `W4_HINT_PIX_0540`, `W4_HINT_PIX_0650`, `W4_HINT_PIX_0480` |
| Gedankenstrich als Satzzeichen | 2 | `W4_KAPI_PIX_0040`, `W4_KAPI_MAX_0535` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 36 | `W4_TEST_FLI_0075`, `W4_GLUE_GER_0180`, `W4_GLUE_GER_0610`, `W4_GLUE_GER_0390`, `W4_FERN_MAX_0050`, `W4_VERH_FLA_0180`, `W4_VERH_GEI_0290`, `W4_VERH_HYA_0350`, `W4_VERH_LOE_0480`, `W4_HALL_OPA_0060`, `W4_HALL_OPA_0100`, `W4_HALL_OPA_0170`, `W4_HALL_AGE_0450`, `W4_BONU_GER_0130`, `W4_BONU_GER_0190`, `W4_BONU_GER_0210`, `W4_KAPI_PIX_0030`, `W4_KAPI_NAR_0050`, `W4_KAPI_SIE_0290`, `W4_KAPI_FLE_0350`, `W4_FABR_MAX_0155`, `W4_FABR_WIL_0300`, `W4_FABR_SIE_0320`, `W4_WERB_WER_0010`, `W4_WERB_WER_0030`, `W4_WERB_MAX_0485`, `W4_EMPF_MAX_0150`, `W4_STUD_ZAP_0370`, `W4_STUD_WET_0650`, `W4_ABS_GER_0020`, `W4_ZURF_GER_0030`, `W4_ZURF_ZOM_0110`, `W4_ZURF_SIE_0170`, `W4_ZURF_NAR_0200`, `W4_HINT_PIX_0200`, `W4_HINT_PIX_0290` |
| Dreierliste mit drei artikulierten Gliedern | 3 | `W4_FABR_MAX_0100`, `W4_FABR_MAX_0260`, `W4_WERB_MAX_0370` |
| „Und zwar“ als nachgeschobene Präzisierung | 17 | `W4_TEST_MAX_0070`, `W4_TEST_MAX_0250`, `W4_RAU_PIX_0240_2`, `W4_FERN_MAX_0120`, `W4_SAV_MAX_0420`, `W4_VERH_MAX_0260`, `W4_KAPI_MAX_0010`, `W4_KAPI_PIX_0580_2`, `W4_FABR_MAX_0050`, `W4_FABR_PIX_0290`, `W4_WERB_MAX_0130`, `W4_WERB_MAX_0300_2`, `W4_WERB_MAX_0410`, `W4_WERB_MAX_0435`, `W4_PIXM_PIX_0010_2`, `W4_ZURF_PIX_0100`, `W4_HINT_PIX_0240_2` |
| „Das ist alles / das war alles“ als Abschluss | 2 | `W4_SAV_PIX_0385`, `W4_VERH_HYA_0330` |
| Zweite Sprechhälfte mit „das ist ein/e …“ nach Punkt | 26 | `W4_GLUE_PIX_0260_2`, `W4_FERN_MAX_0015`, `W4_FERN_MAX_0050`, `W4_SIT_MAX_0280`, `W4_SIT_MAX_0285`, `W4_SIT_VAT_0550`, `W4_VERH_MAX_0230`, `W4_FRIE_MAX_0050`, `W4_KELL_MAX_0030`, `W4_HALL_MAX_0070`, `W4_HALL_AGE_0430`, `W4_BONU_GER_0070`, `W4_KAPI_FLE_0330`, `W4_FABR_PIX_0045`, `W4_FABR_MAX_0170`, `W4_FABR_MAX_0175`, `W4_FABR_PIX_0350_2`, `W4_WERB_MAX_0240`, `W4_WERB_MAX_0270_2`, `W4_WERB_MAX_0300_2`, `W4_WERB_MAX_0450`, `W4_ARCH_PIX_0100`, `W4_ARCH_MAX_0110`, `W4_STUD_MAX_0110`, `W4_STUD_ZAP_0150`, `W4_STUD_MAX_0620` |
| Abgesetzter Einwand „Zumindest / Jedenfalls …“ | 3 | `W4_RAU_PIX_0120_2`, `W4_HALL_MAX_0240`, `W4_HINT_PIX_0080` |
| Beobachtung mit „als hätte / als würde …“ | 18 | `W4_RAU_PIX_0090_2`, `W4_RAU_MAX_0340`, `W4_FERN_MAX_0135`, `W4_SAV_MAX_0115`, `W4_SAV_MAX_0120`, `W4_SAV_MAX_0155`, `W4_SAV_MAX_0360`, `W4_VERH_MAX_0490`, `W4_KELL_MAX_0190`, `W4_KELL_MAX_0400`, `W4_KELL_MAX_0405`, `W4_HALL_MAX_0320`, `W4_BONU_GER_0180`, `W4_KAPI_PIX_0020`, `W4_KAPI_MAX_0635`, `W4_EMPF_MAX_0240`, `W4_STUD_MAX_0435`, `W4_STUD_MAX_0665` |
| Gegensatz in zwei parallel eröffneten Sätzen („Das ist … Das ist …“) | 6 | `W4_RAU_FLI_0050_3`, `W4_SIT_KOM_0540`, `W4_SAV_MAX_0040`, `W4_VERH_KOM_0080`, `W4_HALL_AGE_0430`, `W4_KAPI_MAX_0120` |
| Wiederkehrender Auftakt „das drehbuch des erzählers …“ | 3 | `W4_VERH_MAX_0250`, `W4_ARCH_MAX_0130`, `W4_STUD_MAX_0690` |
| Wiederkehrender Auftakt „benutze die kette und …“ | 2 | `W4_HINT_PIX_0300`, `W4_HINT_PIX_0540` |
| Wiederkehrender Auftakt „bild eins der arbeiter …“ | 2 | `W4_FABR_MAX_0150`, `W4_FABR_MAX_0155` |
| Wiederkehrender Auftakt „bild in bild links …“ | 2 | `W4_KELL_NAR_0220`, `W4_STUD_NAR_0230` |
| Wiederkehrender Auftakt „der mann mit den …“ | 2 | `W4_RAU_PIX_0070`, `W4_HINT_PIX_0040` |
| Wiederkehrender Auftakt „der splitscreen adapter zwei …“ | 2 | `W4_FERN_MAX_0130`, `W4_BONU_GER_0210_2` |
| Wiederkehrender Auftakt „ein amboss fällt vom …“ | 2 | `W4_KAPI_NAR_0050`, `W4_WERB_NAR_0230` |
| Wiederkehrender Auftakt „eine discokugel in einem …“ | 2 | `W4_FRIE_PIX_0140`, `W4_FRIE_MAX_0150` |
| Wiederkehrender Auftakt „er hat mich hochgehoben …“ | 2 | `W4_PIXM_PIX_0120`, `W4_PIXM_PIX_0200` |
| Wiederkehrender Auftakt „geben sie mir ihr …“ | 2 | `W4_WERB_WER_0060`, `W4_WERB_WER_0062` |
| Wiederkehrender Auftakt „ich geh dann mal …“ | 2 | `W4_GLUE_MAX_0400`, `W4_KAPI_MAX_0790` |
| Wiederkehrender Auftakt „ich habe alles gesagt …“ | 2 | `W4_ABS_AGE_0120`, `W4_ABS_FLE_0150` |
| Wiederkehrender Auftakt „ich hätte da noch …“ | 2 | `W4_SIT_KOM_0600`, `W4_ABS_KOM_0090` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Negative Gegenüberstellung mit „not … but“, „neither … nor“ oder „not X, [it is] Y“ | 8 | `W4_SIT_MAX_0210`, `W4_SIT_MAX_0240`, `W4_SAV_PIX_0300`, `W4_KELL_PIX_0160`, `W4_BONU_GER_0250`, `W4_WERB_MAX_0020`, `W4_WERB_MAX_0370`, `W4_STUD_PIX_0440_2` |
| Korrektur als zweiter Satz | 11 | `W4_TEST_PIX_0380`, `W4_RAU_PIX_0140`, `W4_RAU_NSP_0180`, `W4_RAU_PIX_0220`, `W4_RAU_PIX_0310`, `W4_VERH_PIX_0380_2`, `W4_KAPI_PIX_0270_2`, `W4_KAPI_PIX_0370_2`, `W4_FABR_PIX_0290_2`, `W4_STUD_PIX_0320`, `W4_PIXM_PIX_0040_2` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 4 | `W4_RAU_PIX_0280_2`, `W4_VERH_PIX_0150`, `W4_BONU_PIX_0200_2`, `W4_FABR_PIX_0250_2` |
| Benennen als Pointe | 5 | `W4_FERN_MAX_0105`, `W4_SAV_ERZ_0460`, `W4_KELL_MAX_0080`, `W4_WERB_PIX_0050_2`, `W4_STUD_MAX_0610` |
| Satzschluss als Rangfolge | 2 | `W4_HINT_PIX_0060`, `W4_HINT_PIX_0510` |
| Zugabe „on principle / as a matter of principle“ | 3 | `W4_RAU_PIX_0035`, `W4_SIT_PIX_0130_2`, `W4_VERH_PIX_0200` |
| Relativierender Zusatz | 9 | `W4_SIT_VAT_0420_2`, `W4_SIT_MAX_0590`, `W4_FABR_MAX_0080`, `W4_FABR_MAX_0370`, `W4_EMPF_PIX_0260`, `W4_TAST_MAX_0160_2`, `W4_TAST_MAX_0220`, `W4_PIXM_PIX_0110_2`, `W4_HINT_PIX_0090` |
| Objektansage „A/An … . It/This/That …“ | 11 | `W4_SIT_MAX_0220`, `W4_SIT_MAX_0240`, `W4_FRIE_PIX_0140`, `W4_KELL_MAX_0110`, `W4_KELL_MAX_0125`, `W4_KAPI_MAX_0560`, `W4_FABR_PIX_0045`, `W4_WERB_MAX_0020`, `W4_WERB_MAX_0410`, `W4_WERB_MAX_0430`, `W4_ARCH_MAX_0030` |
| Gefilterte Einschätzung als Schluss nach einem Satz | 5 | `W4_GLUE_MAX_0480`, `W4_FERN_MAX_0105`, `W4_SIT_MAX_0670`, `W4_BONU_MAX_0270`, `W4_WERB_MAX_0485` |
| Satzinternes Etikett mit Doppelpunkt | 120 | `W4_TEST_PIX_0040_2`, `W4_TEST_PIX_0140`, `W4_TEST_MAX_0210`, `W4_TEST_PIX_0225_2`, `W4_TEST_PIX_0310`, `W4_RAU_FLI_0050`, `W4_RAU_NSP_0150`, `W4_RAU_NSP_0170`, `W4_RAU_NSP_0180`, `W4_RAU_MAX_0210`, `W4_GLUE_GER_0060`, `W4_GLUE_GER_0080`, `W4_GLUE_GER_0110`, `W4_GLUE_GER_0150`, `W4_GLUE_GER_0200`, `W4_GLUE_GER_0220`, `W4_GLUE_GER_0270`, `W4_GLUE_MAX_0445`, `W4_GLUE_EXP_0500`, `W4_FERN_MAX_0115`, `W4_FERN_MAX_0170`, `W4_FERN_MAX_0180`, `W4_FERN_MAX_0190`, `W4_FERN_MAX_0200`, `W4_SIT_VAT_0420_2`, `W4_SAV_KOM_0090`, `W4_SAV_MAX_0255`, `W4_VERH_KOM_0020`, `W4_VERH_KOM_0020_2`, `W4_VERH_PIX_0220`, `W4_VERH_MAX_0250`, `W4_VERH_MAX_0255`, `W4_VERH_MAX_0260`, `W4_VERH_MAX_0265`, `W4_VERH_MAX_0280`, `W4_VERH_PIX_0380`, `W4_FRIE_MAX_0010`, `W4_FRIE_PIX_0020`, `W4_FRIE_MAX_0030`, `W4_FRIE_PIX_0060_2`, `W4_KELL_MAX_0115`, `W4_KELL_MAX_0210`, `W4_KELL_NAR_0220`, `W4_KELL_MAX_0340`, `W4_HALL_MAX_0240`, `W4_HALL_MAX_0520`, `W4_BONU_GER_0040`, `W4_BONU_GER_0080_2`, `W4_BONU_GER_0110_2`, `W4_BONU_GER_0230`, `W4_BONU_MAX_0310`, `W4_KAPI_PIX_0030`, `W4_KAPI_WIL_0130`, `W4_KAPI_WIL_0470`, `W4_KAPI_WIL_0470_2`, `W4_KAPI_MAX_0505`, `W4_KAPI_MAX_0540`, `W4_KAPI_MAX_0545`, `W4_KAPI_PIX_0585_2`, `W4_KAPI_MAX_0620`, `W4_KAPI_MAX_0630`, `W4_KAPI_MAX_0660`, `W4_FABR_NAR_0020`, `W4_FABR_MAX_0100`, `W4_FABR_MAX_0115`, `W4_FABR_MAX_0150`, `W4_FABR_MAX_0160`, `W4_FABR_MAX_0170`, `W4_FABR_MAX_0175`, `W4_FABR_MAX_0180`, `W4_WERB_MAX_0040`, `W4_WERB_MAX_0150`, `W4_WERB_MAX_0220`, `W4_WERB_MAX_0260`, `W4_WERB_NAR_0320`, `W4_WERB_MAX_0350`, `W4_WERB_NAR_0360`, `W4_WERB_MAX_0440`, `W4_WERB_MAX_0460`, `W4_WERB_MAX_0465`, `W4_EMPF_NAR_0010`, `W4_EMPF_MAX_0150`, `W4_EMPF_MAX_0230`, `W4_EMPF_MAX_0250`, `W4_EMPF_MAX_0335`, `W4_ARCH_MAX_0040`, `W4_ARCH_MAX_0070`, `W4_ARCH_MAX_0080`, `W4_STUD_NAR_0100`, `W4_STUD_NAR_0230`, `W4_STUD_NAR_0330`, `W4_STUD_NAR_0360`, `W4_STUD_MAX_0460`, `W4_STUD_MAX_0530`, `W4_STUD_MAX_0625`, `W4_STUD_MAX_0690`, `W4_STUD_MAX_0695`, `W4_TAST_MAX_0040`, `W4_TAST_MAX_0050`, `W4_TAST_MAX_0090`, `W4_TAST_MAX_0100`, `W4_TAST_MAX_0110`, `W4_TAST_MAX_0120`, `W4_TAST_MAX_0130`, `W4_TAST_MAX_0180`, `W4_TAST_MAX_0190`, `W4_TAST_MAX_0200`, `W4_TAST_MAX_0210`, `W4_PIXM_PIX_0170`, `W4_PIXM_PIX_0180`, `W4_INV_MAX_0030`, `W4_ZURF_PIX_0230_2`, `W4_HINT_PIX_0020`, `W4_HINT_PIX_0030`, `W4_HINT_PIX_0520`, `W4_HINT_PIX_0520_2`, `W4_HINT_PIX_0530`, `W4_HINT_PIX_0540`, `W4_HINT_PIX_0650`, `W4_HINT_PIX_0480` |
| Gedankenstrich als Satzzeichen | 2 | `W4_KAPI_PIX_0040`, `W4_KAPI_MAX_0535` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 39 | `W4_TEST_FLI_0060`, `W4_TEST_FLI_0075`, `W4_RAU_FLI_0320`, `W4_GLUE_GER_0610`, `W4_GLUE_GER_0390`, `W4_SIT_SMU_0530`, `W4_VERH_FLA_0180`, `W4_VERH_HYA_0330`, `W4_VERH_HYA_0350`, `W4_VERH_LOE_0480`, `W4_KELL_VAT_0310`, `W4_HALL_OPA_0100`, `W4_HALL_OPA_0170`, `W4_HALL_AGE_0430`, `W4_BONU_GER_0070`, `W4_BONU_GER_0130`, `W4_BONU_GER_0140`, `W4_BONU_GER_0190`, `W4_BONU_GER_0210`, `W4_KAPI_PIX_0030`, `W4_KAPI_NAR_0050`, `W4_KAPI_SIE_0290`, `W4_KAPI_FLE_0350`, `W4_FABR_WIL_0300`, `W4_WERB_WER_0010`, `W4_WERB_WER_0030`, `W4_WERB_MAX_0485`, `W4_EMPF_EMP_0100`, `W4_STUD_ZAP_0030`, `W4_STUD_ZAP_0370`, `W4_STUD_WET_0650`, `W4_ABS_GER_0020`, `W4_ABS_FLE_0150`, `W4_ABS_EMP_0200`, `W4_ZURF_GER_0030`, `W4_ZURF_ZOM_0110`, `W4_ZURF_SIE_0170`, `W4_ZURF_NAR_0200`, `W4_HINT_PIX_0200` |
| „That is all / that’s all“ als Abschluss | 5 | `W4_VERH_HYA_0330`, `W4_ABS_GER_0010`, `W4_ABS_SOH_0080`, `W4_ABS_WIL_0180`, `W4_HINT_PIX_0050` |
| Kommentierte Nebenbemerkung „by the way / incidentally“ | 3 | `W4_FERN_MAX_0250`, `W4_KAPI_PIX_0430_2`, `W4_WERB_PIX_0310_2` |
| „I am …, not …“ als Positionsbestimmung | 2 | `W4_RAU_PIX_0140`, `W4_SAV_MAX_0280` |
| Zweite Sprechhälfte mit „that is / that’s a/the …“ | 19 | `W4_GLUE_PIX_0260_2`, `W4_SIT_MAX_0285`, `W4_FRIE_MAX_0050`, `W4_KELL_MAX_0030`, `W4_HALL_MAX_0070`, `W4_HALL_AGE_0430`, `W4_KAPI_FLE_0330`, `W4_FABR_PIX_0045`, `W4_FABR_MAX_0170`, `W4_FABR_MAX_0175`, `W4_FABR_PIX_0350_2`, `W4_WERB_MAX_0240`, `W4_WERB_MAX_0270_2`, `W4_WERB_MAX_0300_2`, `W4_ARCH_PIX_0100`, `W4_STUD_MAX_0110`, `W4_STUD_ZAP_0150`, `W4_STUD_MAX_0620`, `W4_PIXM_PIX_0040_2` |
| Abgesetzter Einwand „At least / Anyway …“ | 3 | `W4_GLUE_MAX_0470`, `W4_SIT_KOM_0620`, `W4_HINT_PIX_0080` |
| Beobachtung mit „as if / as though …“ | 12 | `W4_RAU_PIX_0090_2`, `W4_RAU_PIX_0110_2`, `W4_SAV_MAX_0115`, `W4_SAV_MAX_0345`, `W4_KELL_MAX_0190`, `W4_KELL_MAX_0405`, `W4_BONU_GER_0180`, `W4_KAPI_PIX_0020`, `W4_KAPI_MAX_0635`, `W4_EMPF_MAX_0240`, `W4_STUD_MAX_0435`, `W4_STUD_MAX_0665` |
| Gegensatz in zwei parallel eröffneten Sätzen | 5 | `W4_RAU_FLI_0050_3`, `W4_HALL_PIX_0250_3`, `W4_HALL_AGE_0430`, `W4_FABR_PIX_0290_2`, `W4_FABR_PIX_0350` |
| Einzelwort bzw. Wendung „basically“ | 5 | `W4_SIT_MAX_0590`, `W4_FABR_MAX_0080`, `W4_FABR_MAX_0370`, `W4_TAST_MAX_0220`, `W4_PIXM_PIX_0110_2` |
| Einzelwort bzw. Wendung „sort of“ | 4 | `W4_SIT_VAT_0420_2`, `W4_EMPF_PIX_0260`, `W4_TAST_MAX_0160_2`, `W4_HINT_PIX_0090` |
| Wiederkehrender Auftakt „the banana peel is …“ | 3 | `W4_FRIE_MAX_0390`, `W4_KELL_MAX_0400`, `W4_KAPI_MAX_0610` |
| Wiederkehrender Auftakt „a disco ball in …“ | 2 | `W4_FRIE_PIX_0140`, `W4_FRIE_MAX_0150` |
| Wiederkehrender Auftakt „an anvil falls from …“ | 2 | `W4_KAPI_NAR_0050`, `W4_WERB_NAR_0230` |
| Wiederkehrender Auftakt „frame four the belt …“ | 2 | `W4_FABR_MAX_0180`, `W4_FABR_MAX_0185` |
| Wiederkehrender Auftakt „frame one the worker …“ | 2 | `W4_FABR_MAX_0150`, `W4_FABR_MAX_0155` |
| Wiederkehrender Auftakt „give me your phone …“ | 2 | `W4_WERB_WER_0060`, `W4_WERB_WER_0062` |
| Wiederkehrender Auftakt „h o w d …“ | 2 | `W4_HALL_MAX_0120`, `W4_HALL_MAX_0160` |
| Wiederkehrender Auftakt „he picked me up …“ | 2 | `W4_PIXM_PIX_0120`, `W4_PIXM_PIX_0200` |
| Wiederkehrender Auftakt „how do i get …“ | 2 | `W4_RAU_PIX_0290`, `W4_EMPF_MAX_0070` |
| Wiederkehrender Auftakt „i'll have a look …“ (gleicher Wortlaut) | 2 | `W4_HALL_MAX_0610`, `W4_KAPI_MAX_0480` |
| Wiederkehrender Auftakt „i've told you everything …“ | 2 | `W4_ABS_SIE_0130`, `W4_ABS_EMP_0190` |
| Wiederkehrender Auftakt „picture in picture on …“ | 2 | `W4_KELL_NAR_0220`, `W4_STUD_NAR_0230` |
| Wiederkehrender Auftakt „the door is still …“ | 2 | `W4_SIT_MAX_0185`, `W4_ZURF_PIX_0140` |
| Wiederkehrender Auftakt „the man with the …“ | 2 | `W4_RAU_PIX_0070`, `W4_HINT_PIX_0040` |
| Wiederkehrender Auftakt „the narrator's script in …“ | 2 | `W4_ARCH_MAX_0130`, `W4_STUD_MAX_0690` |
| Wiederkehrender Auftakt „the split screen adapter …“ | 2 | `W4_FERN_MAX_0130`, `W4_BONU_GER_0210_2` |
| Wiederkehrender Auftakt „there's a round mark …“ | 2 | `W4_SAV_MAX_0115`, `W4_WERB_MAX_0405` |
| Wiederkehrender Auftakt „there's just one more …“ | 2 | `W4_ABS_KOM_0090`, `W4_ZURF_KOM_0090` |
| Wiederkehrender Auftakt „three out of three …“ | 2 | `W4_GLUE_GER_0180`, `W4_BONU_GER_0210` |
| Wiederkehrender Auftakt „use the lights and …“ | 2 | `W4_HINT_PIX_0300`, `W4_HINT_PIX_0540` |

### 4. Wortspiele und Pointen im Englischen

- `W4_HALL_MAX_0240`. „has a run-up“ ergibt beim Vorheizen kaum einen Witz. „warm-up act“ verbindet Opas Befehl mit der Fernsehwelt und gibt dem Weltuntergang seine eigene Vorgruppe. Sprechfassung bzw. UI-Text: Preheat. What’s he warming up? Could be a machine. Could be the whole world. Knowing Grandpa, it could be me. Looks like the end of the world gets a warm-up act.

- `W4_FERN_MAX_0190`. „I feel personally addressed“ klingt nach einem förmlichen Schreiben. Beim Couch-Magnet soll man sofort hören, dass der faule Max der ideale Käufer ist. Der Wortlaut der Anzeige muss zum Guide passen. Sprechfassung bzw. UI-Text: “Advert: Dr. Adbreak presents the Couch Magnet 3000”. Did he make that one specially for me?

- `W4_KAPI_MAX_0500`, `W4_KAPI_MAX_0650`, `W4_FABR_NAR_0210_2`, `W4_TAST_MAX_0190`, `W4_INV_MAX_0010`, `W4_HINT_PIX_0580_2`, `W4_HINT_PIX_0590`. Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. Die vollständigen Ersatzzeilen stehen jeweils beim gleichnamigen Take in der Fundtabelle.

- `W4_SIT_MAX_0190`. Die Tür ist laut Max der Star der Serie. „Has more appearances“ hört sich wie eine Kennzahl an und lässt offen, wer mit ihr verglichen wird. Ein Begriff vom Dreh lässt Max gegen die Tür verlieren. Sprechfassung bzw. UI-Text: I can’t carry that door. It’s taller than me and it gets more screen time than I do.

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Dr. Werbepause / Dr. Adbreak | Dr. Werbepause | Dr. Adbreak | Den Punkt in Dr. gemäß Namensvorgabe erhalten. Die Kurzform Adbreak ist als Figurenanrede möglich. |
| Werbepause / ad break | Werbeblock · WERBEBLOCK | ad break · AD BREAK | Für die Unterbrechung ad break. Figurenname gesondert geführt. |
| Werbespot-Set / Advert set | Werbespot-Set | advert set | Raumbezeichnung nach Glossar. |
| Herr Vier / Mr Four | Herrn Vier | Mr Four | Herrn ist Beugung. Mr ohne Punkt. |
| Kanal 999 / Channel 999 | Kanal 999 | channel 999 · Channel 999 | Als Welttitel Channel 999. Kleinschreibung als Gattungswort im Satz möglich. |
| Tiertort / Paw and Order | Tiertort | Paw and Order | Sendung nach Glossar. Kanaltitel mit Savannah. |
| Glücksrad-Shopping / Lucky Wheel Shopping | Glücksrad-Shopping | Lucky Wheel Shopping | Sendung nach Glossar. |
| Humberts benannte Schwerter | Gerhard | Gerald | Gerhard/Gerald, Birgit/Brenda, Klaus-Dieter/Nigel. Übrige gleich. |
| Zappis Puppenstube / Zappi's Dollhouse | Zappis Puppenstube | Zappi's Dollhouse | Titel der Kindersendung. |
| Dose und Thunfischdose | Dose | tin | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Zeugnis / school report | Zeugnisse | school reports | Schuldokument nach Glossar. |
| Keller / cellar | Keller · Kellertür · Kellerarchiv | cellar · cellar door · cellar archive | Für den Ort cellar, für das Archiv cellar archive. |
| Bettlaken / bedsheet | Bettlaken | bedsheet | Englisches Kompositum zusammenschreiben. |
| Fledermann | Fledermann | Fledermann · Fledermann's | Vorschlag Batbloke im Dialog, auf dem Schild und am Hotspot. |
| Müllpresse | Müllpresse · Presse | trash compactor · compactor | Im Kellerarchiv compactor, an der Maschine selbst trash compactor als Filmanspielung vertretbar. |
| Goldene Fernbedienung | Goldene Fernbedienung | Golden Remote | Als benanntes Artefakt Golden Remote. Ohne Titel im beiläufigen Gespräch normale Kleinschreibung. |
| Oma und Orakel | Oma | Grandma's · Grandma | Familie Grandma, Orakel Granny. Verwandtschaftsbezeichnung grandmother ist im Satz möglich. |
| Opa und Großvater | Opa · Großvaters · Opas · Großvater | Grandpa · grandfather's · Grandpa's · grandfather · grandpa · grandpa's | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Humbert | Humbert | Humbert's · Humbert | Eigennamen in beiden Sprachen beibehalten. |
| Flimmer | Flimmer | Flimmer | Eigennamen in beiden Sprachen beibehalten. |
| Zappmann | Zappmann · ZAPPMANN · Zappmanns | Zappmann · ZAPPMANN · Zappmann's | Eigennamen in beiden Sprachen beibehalten. |
| Gerd Glück | Gerd Glück | Gerd Glück | Eigennamen in beiden Sprachen beibehalten. |
| Pixel | Pixel | Pixel · Pixel's | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max · MAX | Max · MAX | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Wohnzimmer | Living room | `UI_RAUM_WOHNZIMMER` | UI-Form beibehalten. |
| Dachboden | Attic | `UI_RAUM_DACHBODEN` | UI-Form beibehalten. |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Fernseher | Television | `UI_OBJ_FERNSEHER` | UI-Form beibehalten. |
| Sofa | Sofa | `UI_OBJ_SOFA` | UI-Form beibehalten. |
| Fenster | Window | `UI_OBJ_FENSTER` | UI-Form beibehalten. |
| Kalender | Calendar | `UI_OBJ_KALENDER` | UI-Form beibehalten. |
| Toaster | Toaster | `UI_OBJ_TOASTER` | UI-Form beibehalten. |
| Plattenspieler | Record player | `UI_OBJ_PLATTENSPIELER` | UI-Form beibehalten. |
| Notizbuch | Notebook | `UI_OBJ_NOTIZBUCH` | UI-Form beibehalten. |
| Humbert | Humbert | `UI_OBJ_HUMBERT` | UI-Form beibehalten. |
| Huhn | Chicken | `UI_OBJ_HUHN` | UI-Form beibehalten. |
| Ei | Egg | `UI_OBJ_EI` | UI-Form beibehalten. |
| Fondue-Topf | Fondue pot | `UI_OBJ_FONDUE_TOPF` | UI-Form beibehalten. |
| Kellertür | Cellar door | `UI_OBJ_KELLERTUER` | UI-Form beibehalten. |
| Amboss | Anvil | `UI_OBJ_AMBOSS` | UI-Form beibehalten. |
| Regale | Shelves | `UI_OBJ_REGALE` | UI-Form beibehalten. |
| Schild | Sign | `UI_OBJ_SCHILD`, `UI_OBJ_SCHILD_AM_TOR` | UI-Form beibehalten. |
| Teppich | Rug | `UI_OBJ_TEPPICH` | UI-Form beibehalten. |
| Keller | Cellar | `UI_OBJ_AUSGANG_TURMKELLER` | UI-Form beibehalten. |
| Blumen | Flowers | `UI_OBJ_BLUMENVASEN` | UI-Form beibehalten. |
| Spiegel | Mirror | `UI_OBJ_SPIEGEL` | UI-Form beibehalten. |
| Fähre | Ferry | `UI_OBJ_FAEHRE` | UI-Form beibehalten. |
| Tafel | Sign | `UI_OBJ_FAEHRTAFEL`, `UI_OBJ_TAFEL_OLYMPIA` | UI-Form beibehalten. |
| Notizblock | Notepad | `UI_OBJ_NOTIZBLOCK` | UI-Form beibehalten. |
| Nase | Nose | `UI_OBJ_NASE`, `UI_OBJ_NASE_IM_SAND` | UI-Form beibehalten. |
| Staub | Dust | `UI_OBJ_STAUB` | UI-Form beibehalten. |
| Sobek | Sobek | `UI_OBJ_SOBEK` | UI-Form beibehalten. |
| Handy | Phone | `UI_OBJ_HANDY` | UI-Form beibehalten. |
| Kaugummi | Chewing gum | `UI_OBJ_KAUGUMMI` | UI-Form beibehalten. |
| Kugelschreiber | Ballpoint pen | `UI_OBJ_KUGELSCHREIBER` | UI-Form beibehalten. |
| Krone | Crown | `UI_OBJ_KRONE` | UI-Form beibehalten. |
| Entwurf | Design | `UI_OBJ_ENTWURF` | UI-Form beibehalten. |
| Himmel | Sky | `UI_OBJ_HIMMEL` | UI-Form beibehalten. |
| Kabel | Cables | `UI_OBJ_KABEL` | UI-Form beibehalten. |
| Lautsprecher | Speaker | `UI_OBJ_LAUTSPRECHER` | UI-Form beibehalten. |
| Ofen | Oven | `UI_OBJ_OFEN` | UI-Form beibehalten. |
| Radio | Radio | `UI_OBJ_RADIO` | UI-Form beibehalten. |
| Sonne | Sun | `UI_OBJ_SONNE` | UI-Form beibehalten. |
| Streifen | Stripes | `UI_OBJ_STREIFEN` | UI-Form beibehalten. |
| Tapete | Wallpaper | `UI_OBJ_TAPETE` | UI-Form beibehalten. |
| Die Tür | The Door | `UI_OBJ_TUER` | UI-Form beibehalten. |
| Türen | Doors | `UI_OBJ_TUEREN` | UI-Form beibehalten. |
| Testbild | Test card | `UI_RAUM_TESTBILD` | UI-Form beibehalten. |
| Sitcom-Küche | Sitcom kitchen | `UI_RAUM_SITCOM_KUECHE` | UI-Form beibehalten. |
| Savanne | Savannah | `UI_RAUM_SAVANNE` | UI-Form beibehalten. |
| Kapitolis | Kapitolis | `UI_RAUM_KAPITOLIS` | UI-Form beibehalten. |
| Fondue-Fabrik | Fondue factory | `UI_RAUM_FONDUE_FABRIK` | UI-Form beibehalten. |
| Werbespot-Set | Advert set | `UI_RAUM_WERBESPOT_SET` | UI-Form beibehalten. |
| Empfang | Reception | `UI_RAUM_EMPFANG` | UI-Form beibehalten. |
| Kellerarchiv | Cellar archive | `UI_RAUM_KELLERARCHIV` | UI-Form beibehalten. |
| Akazien | Acacias | `UI_OBJ_AKAZIEN` | UI-Form beibehalten. |
| Applaus-Schild | Applause sign | `UI_OBJ_APPLAUS_SCHILD` | UI-Form beibehalten. |
| Archivband | Archive tape | `UI_OBJ_ARCHIVBAND` | UI-Form beibehalten. |
| Balken | Bars | `UI_OBJ_BALKEN` | UI-Form beibehalten. |
| Bananenschale | Banana peel | `UI_OBJ_BANANENSCHALE` | UI-Form beibehalten. |
| Bettlaken | Bedsheet | `UI_OBJ_BETTLAKEN` | UI-Form beibehalten. |
| Billig-Fernbedienung | Cheap remote | `UI_OBJ_BILLIG_FERNBEDIENUNG` | UI-Form beibehalten. |
| Bottiche | Vats | `UI_OBJ_BOTTICHE` | UI-Form beibehalten. |
| Comic-Panels | Comic panels | `UI_OBJ_COMIC_PANELS` | UI-Form beibehalten. |
| Drehbuch des Erzählers | Narrator's script | `UI_OBJ_DREHBUCH` | UI-Form beibehalten. |
| Dr. Werbepause | Dr. Adbreak | `UI_OBJ_DR_WERBEPAUSE` | UI-Form beibehalten. |
| Durchreiche | Serving hatch | `UI_OBJ_DURCHREICHE` | UI-Form beibehalten. |
| Empfangsdame | Receptionist | `UI_OBJ_EMPFANGSDAME` | UI-Form beibehalten. |
| Erzähler | Narrator | `UI_OBJ_ERZAEHLER` | UI-Form beibehalten. |
| Flamingos | Flamingos | `UI_OBJ_FLAMINGOS` | UI-Form beibehalten. |
| Fledermann | Fledermann | `UI_OBJ_FLEDERMANN` | Batbloke |
| Flimmer | Flimmer | `UI_OBJ_FLIMMER` | UI-Form beibehalten. |
| Fondue-Käse | Fondue cheese | `UI_OBJ_FONDUE_KAESE` | UI-Form beibehalten. |
| Geier | Vulture | `UI_OBJ_GEIER` | UI-Form beibehalten. |
| Geist | Ghost | `UI_OBJ_GEIST` | UI-Form beibehalten. |
| Geister | Ghosts | `UI_OBJ_GEISTER` | UI-Form beibehalten. |
| Gepard | Cheetah | `UI_OBJ_GEPARD` | UI-Form beibehalten. |
| Gerd Glück | Gerd Glück | `UI_OBJ_GERD_GLUECK` | UI-Form beibehalten. |
| Glücksrad | Lucky wheel | `UI_OBJ_GLUECKSRAD` | UI-Form beibehalten. |
| Glühbirne | Light bulb | `UI_OBJ_GLUEHBIRNE` | UI-Form beibehalten. |
| Goldene Fernbedienung | Golden remote | `UI_OBJ_GOLDENE_FERNBEDIENUNG` | Golden Remote |
| Gräber | Graves | `UI_OBJ_GRAEBER` | UI-Form beibehalten. |
| Hebel | Lever | `UI_OBJ_HEBEL` | UI-Form beibehalten. |
| Hyäne | Hyena | `UI_OBJ_HYAENE` | UI-Form beibehalten. |
| Kamera | Camera | `UI_OBJ_KAMERA` | UI-Form beibehalten. |
| Kandidatenpodest | Contestant's podium | `UI_OBJ_KANDIDATENPODEST` | UI-Form beibehalten. |
| Kaputtes Radio | Broken radio | `UI_OBJ_KAPUTTES_RADIO` | UI-Form beibehalten. |
| Keksdose | Biscuit tin | `UI_OBJ_KEKSDOSE` | UI-Form beibehalten. |
| Ketten | Chains | `UI_OBJ_KETTEN` | UI-Form beibehalten. |
| Klappe | Clapperboard | `UI_OBJ_KLAPPE` | UI-Form beibehalten. |
| Kommissar | Inspector | `UI_OBJ_KOMMISSAR` | UI-Form beibehalten. |
| Küchentür | Kitchen door | `UI_OBJ_KUECHENTUER` | UI-Form beibehalten. |
| Laufband | Conveyor belt | `UI_OBJ_LAUFBAND` | UI-Form beibehalten. |
| Laufsteg | Catwalk | `UI_OBJ_LAUFSTEG` | UI-Form beibehalten. |
| Leuchtfliesen | Light-up tiles | `UI_OBJ_LEUCHTFLIESEN` | UI-Form beibehalten. |
| Lichtröhre | Light tube | `UI_OBJ_LICHTROEHRE` | UI-Form beibehalten. |
| Lichtröhre Deluxe | Light tube deluxe | `UI_OBJ_LICHTROEHRE_DELUXE` | UI-Form beibehalten. |
| Löwe | Lion | `UI_OBJ_LOEWE` | UI-Form beibehalten. |
| Moderationspult | Host's desk | `UI_OBJ_MODERATIONSPULT` | UI-Form beibehalten. |
| Mond | Moon | `UI_OBJ_MOND` | UI-Form beibehalten. |
| Müllpresse | Trash compactor | `UI_OBJ_MUELLPRESSE` | UI-Form beibehalten. |
| Nashorn | Rhino | `UI_OBJ_NASHORN` | UI-Form beibehalten. |
| Nebel | Fog | `UI_OBJ_NEBEL` | UI-Form beibehalten. |
| Neonröhre | Neon tube | `UI_OBJ_NEONROEHRE` | UI-Form beibehalten. |
| Porträt | Portrait | `UI_OBJ_PORTRAET` | UI-Form beibehalten. |
| Messingschild | Brass plaque | `UI_OBJ_MESSINGSCHILD` | UI-Form beibehalten. |
| Programmzeitschrift | TV guide | `UI_OBJ_PROGRAMMZEITSCHRIFT` | UI-Form beibehalten. |
| Publikum | Audience | `UI_OBJ_PUBLIKUM` | UI-Form beibehalten. |
| Quotenanzeige | Ratings display | `UI_OBJ_QUOTENANZEIGE` | UI-Form beibehalten. |
| Regiestuhl | Director's chair | `UI_OBJ_REGIESTUHL` | UI-Form beibehalten. |
| Samtkordeln | Velvet ropes | `UI_OBJ_SAMTKORDELN` | UI-Form beibehalten. |
| Scheinwerfer | Spotlight | `UI_OBJ_SCHEINWERFER` | UI-Form beibehalten. |
| Sicherheitsmann | Security man | `UI_OBJ_SICHERHEITSMANN` | UI-Form beibehalten. |
| Skateboard | Skateboard | `UI_OBJ_SKATEBOARD` | UI-Form beibehalten. |
| Splitscreen-Adapter | Split-screen adapter | `UI_OBJ_SPLITSCREEN_ADAPTER` | UI-Form beibehalten. |
| Taste Stumm | Mute button | `UI_OBJ_TASTE_STUMM` | UI-Form beibehalten. |
| Taste Untertitel | Subtitles button | `UI_OBJ_TASTE_UNTERTITEL` | UI-Form beibehalten. |
| Testkreis | Test circle | `UI_OBJ_TESTKREIS` | UI-Form beibehalten. |
| Verkettete Tür | Chained door | `UI_OBJ_VERKETTETE_TUER` | UI-Form beibehalten. |
| Warnschilder | Warning signs | `UI_OBJ_WARNSCHILDER` | UI-Form beibehalten. |
| Wasserloch | Watering hole | `UI_OBJ_WASSERLOCH` | UI-Form beibehalten. |
| Wolkenkratzer | Skyscrapers | `UI_OBJ_WOLKENKRATZER` | UI-Form beibehalten. |
| Zappmann | Zappmann | `UI_OBJ_ZAPPMANN` | UI-Form beibehalten. |
| Zombie | Zombie | `UI_OBJ_ZOMBIE` | UI-Form beibehalten. |
| Zombies | Zombies | `UI_OBJ_ZOMBIES` | UI-Form beibehalten. |
| Oma | Grandma | `UI_OBJ_OMA` | UI-Form beibehalten. |
| Mutter | Mum | `UI_OBJ_MUTTER` | UI-Form beibehalten. |
| Maschine | Machine | `UI_OBJ_MASCHINE` | UI-Form beibehalten. |
| Lampe | Lamp | `UI_OBJ_LAMPE` | UI-Form beibehalten. |
| Kanal 999 | Channel 999 | `UI_WELTNAME_WELT_4` | UI-Form beibehalten. |
| ON-AIR-Lampe | ON-AIR lamp | `UI_OBJ_ON_AIR_LAMPE` | UI-Form beibehalten. |
| Band | Band | `UI_OBJ_BAND` | UI-Form beibehalten. |

#### Längenregister

22 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `W4_TEST_MAX_0092` | DE „Wir suchen Kanal 999.“<br>EN “We're looking for channel 999.” | 21 / 30 | +42,9 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_TEST_MAX_0215` | DE „Ich hab so lange auf die Balken gestarrt, bis sie sich bewegt haben. Dann hab ich gemerkt, dass ich das war. Mir ist leicht schwindelig.“<br>EN “I stared at the bars until they moved. Then I realised that was me. I'm a bit dizzy.” | 136 / 84 | -38,2 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W4_GLUE_MAX_0400` | DE „Ich geh dann mal zappen.“<br>EN “I'll go and do some channel-hopping.” | 24 / 36 | +50 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_SIT_MAX_0410` | DE „Erwarten Sie Besuch?“<br>EN “Are you expecting visitors?” | 20 / 27 | +35 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_SIT_MAX_0760` | DE „Klingt ziemlich anstrengend.“<br>EN “Sounds pretty exhausting, to be honest.” | 28 / 39 | +39,3 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_SAV_MAX_0315` | DE „Er flüstert so leise, dass die Ameisen sich beschweren. Ich hab gesehen, wie eine den Kopf geschüttelt hat.“<br>EN “He whispers so quietly the ants complain. I saw one shake its head.” | 107 / 67 | -37,4 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W4_VERH_MAX_0100` | DE „Ich hab noch zu tun.“<br>EN “I've still got things to do.” | 20 / 28 | +40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_FRIE_MAX_0200_2` | DE „Klingt besser so.“<br>EN “Honestly, it sounds better that way.” | 17 / 36 | +111,8 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_HALL_MAX_0190` | DE „A-L-L-E-S O-K B-E-I D-I-R.“<br>EN “A-R-E Y-O-U O-K.” | 26 / 16 | -38,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_HALL_MAX_0220` | DE „B-I-S S-P-A-E-T-E-R.“<br>EN “L-A-T-E-R.” | 20 / 10 | -50 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `W4_BONU_GER_0080` | DE „Frage zwei! Wie nennt der Erzähler der Tierdoku die Hyäne?“<br>EN “Question two! What does the narrator of the nature documentary call the hyena?” | 58 / 78 | +34,5 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W4_KAPI_MAX_0340` | DE „Ich brauche einen Anzug.“<br>EN “I need a suit.” | 24 / 14 | -41,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_KAPI_MAX_0400` | DE „Nein.“<br>EN “No.” | 5 / 3 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_WERB_MAX_0275_2` | DE „Wer im Comic denkt, plant was, und wer dabei lacht, sowieso.“<br>EN “In comics, anyone thinking is planning something, and anyone laughing while they do it, all the more.” | 60 / 101 | +68,3 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `W4_WERB_SIE_0340` | DE „Wir haben verloren. Wieder. Kann ich jetzt schlafen?“<br>EN “We lost. Again. Can I sleep now?” | 52 / 32 | -38,5 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W4_EMPF_MAX_0050` | DE „Ich habe eine Fernbedienung.“<br>EN “I have a remote.” | 28 / 16 | -42,9 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_EMPF_MAX_0270` | DE „Ein kaputtes Radio. Das Fernsehen hat es erwischt, ganz klassischer Fall.“<br>EN “A broken radio. Television got it, classic case.” | 73 / 48 | -34,2 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W4_STUD_MAX_0090` | DE „Nein.“<br>EN “No.” | 5 / 3 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_PIXM_PIX_0080` | DE „Er wollte um die Wette rennen. Ich habe mich hingesetzt und gewonnen.“<br>EN “He wanted to race. I sat down and won.” | 69 / 38 | -44,9 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W4_PIXM_PIX_0100_2` | DE „Ich habe schon auf schlechteren Dingen geschlafen. Zum Beispiel auf dir.“<br>EN “I have slept on worse things. You, for example.” | 72 / 47 | -34,7 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `W4_PIXM_PIX_0270_2` | DE „Das finde ich sehr verständlich.“<br>EN “Which I find, frankly, very understandable.” | 32 / 43 | +34,4 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `W4_ZURF_NAR_0160` | DE „Die Lichterkette blinkt einmal kurz. Wie ein Räuspern.“<br>EN “The fairy lights blink once, briefly. Like someone clearing their throat.” | 54 / 73 | +35,2 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `W4_TEST_PIX_0040_2` | Pixel | Ja, du hast richtig gehört: Das Fernsehen hat geschlafen, jede Nacht, pünktlich und ohne Diskussion. | Yes, you heard right: television slept, every night, on time and without argument. |
| `W4_TEST_FLI_0060` | Flimmer | Hallo-hallo-hallo! Neu hier? Alle sind neu hier. Außer mir. Ich bin das Programm, wenn kein Programm ist. | Hello-hello-hello! New here? Everyone's new here. Except me. I'm what's on when nothing's on. |
| `W4_TEST_MAX_0070` | Max | Ein Bildfehler, der redet. Und zwar ziemlich viel für einen Bildfehler. | A glitch that talks. And quite a lot, for a glitch. |
| `W4_TEST_FLI_0075` | Flimmer | Bildfehler? Bild-STÖRUNG, bitte! Mit Persönlichkeit! Einen Fehler macht man, eine Störung ist man! | Glitch? INTERFERENCE, please! With personality! You make a glitch, but you ARE interference! |
| `W4_TEST_PIX_0140` | Pixel | Ich sehe sehr wohl Farben. Nur eben die wichtigen: Grau, Dunkelgrau und Thunfisch. | I most certainly see colours. Just the important ones: grey, dark grey and tuna. |
| `W4_TEST_MAX_0210` | Max | Sieben Balken: Weiß, Gelb, Türkis, Grün, Lila, Rot, Blau. | Seven bars: white, yellow, turquoise, green, purple, red, blue. |
| `W4_TEST_PIX_0225_2` | Pixel | Damals war die Welt noch klar sortiert: hell, dunkel und Sendeschluss. Mehr brauchte kein anständiges Wesen. | Back then the world was neatly sorted: light, dark and closedown. No decent creature needed more. |
| `W4_TEST_MAX_0250` | Max | Am Rand schneit es, und zwar nach innen. Das ist Wetter, das es nur im Fernsehen gibt. | It's snowing at the edges, and it's snowing inwards. That's weather you only get on TV. |
| `W4_TEST_PIX_0310` | Pixel | Fertig. Hell nach dunkel, so ordentlich sortiert wie meine Prioritäten: Essen, Schlafen und dann lange nichts. | Done. Light to dark, sorted as neatly as my priorities: food, sleep, and then nothing for a long while. |
| `W4_TEST_PIX_0380` | Pixel | Die Balken stehen, also bitte nicht anfassen. Das war Arbeit, und Arbeit ist mir heilig, solange sie vorbei ist. | The bars are in place, so please do not touch them. That was work, and work is sacred to me, as long as it is over. |
| `W4_RAU_PIX_0035` | Pixel | Die Schatten winken mir zu. Ich winke nicht zurück, aus Prinzip. | The shadows are waving at me. I am not waving back, on principle. |
| `W4_RAU_FLI_0050` | Flimmer | Eine Regel noch, weil du gefragt hättest: Wer gerade mit euch redet, wenn ihr umschaltet, kommt mit. | One more rule, because you would have asked: whoever's talking to you when you switch channels comes along. |
| `W4_RAU_FLI_0050_3` | Flimmer | Das ist kein Fehler. Das ist Dramaturgie. | That's not a bug. That's dramaturgy. |
| `W4_RAU_PIX_0070` | Pixel | Der Mann mit den Zähnen verkauft gerade einen Toaster an eine Frau, die eindeutig keinen will. | The man with the teeth is selling a toaster to a woman who clearly does not want one. |
| `W4_RAU_PIX_0090_2` | Pixel | Beide sehen aus, als hätten sie seit Stunden kein Mittagessen gehabt. Ich fühle mit ihnen. | They both look as if they have not had lunch in hours. I feel for them. |
| `W4_RAU_PIX_0110_2` | Pixel | Sie blinkt, als wollte jemand dringend mit uns reden. Jemand, der nie gelernt hat, sich kurz zu fassen. | It is blinking as if someone urgently wants to talk to us. Someone who never learned to keep it short. |
| `W4_RAU_PIX_0120_2` | Pixel | Dort gehe ich nicht hin. Jedenfalls nicht freiwillig, und schon gar nicht ohne Helm. | I am not going there. Not voluntarily, at any rate, and certainly not without a helmet. |
| `W4_RAU_PIX_0140` | Pixel | Ich berichte, ich transportiere nicht. Ich bin Korrespondent, kein Kurier. | I report, I do not transport. I am a correspondent, not a courier. |
| `W4_RAU_NSP_0150` | Nachrichtensprecher | … und nun das Wetter. Zuvor noch: Die Milchpreise steigen. Großväter vergessen weiterhin Geburtstage. Die Lage ist stabil. | … and now the weather. But first: milk prices are rising. Grandfathers continue to forget birthdays. The situation is stable. |
| `W4_RAU_NSP_0170` | Nachrichtensprecher | Eilmeldung: In einem Dachboden wurde ein Ofen gesichtet. Der Ofen wollte sich nicht äußern. | Breaking news: an oven has been sighted in an attic. The oven declined to comment. |
| `W4_RAU_NSP_0180` | Nachrichtensprecher | Korrektur zur gestrigen Sendung: Es war nicht Lasagne. Es war Fondue. Wir bitten um Verzeihung. | A correction to yesterday's programme: it was not lasagne. It was fondue. We apologise. |
| `W4_RAU_MAX_0210` | Max | Ein Gong und dann keine Nachrichten. Kenn ich: Das Handy vibriert, ich guck drauf, und da ist nichts. | A gong and then no news. I know that one: my phone buzzes, I look, and there's nothing. |
| `W4_RAU_PIX_0220` | Pixel | Flimmer. Das einzige Wesen hier, das mir nichts verkaufen will. Ich bin gerührt. Kurz. | Flimmer. The only creature here who does not want to sell me anything. I am touched. Briefly. |
| `W4_RAU_PIX_0240_2` | Pixel | Einmal, ein einziges Mal auf dieser ganzen Reise, möchte ich eine Schale Milch. Und zwar ohne dass vorher die Welt gerettet werden muss. | Just once, a single time on this whole journey, I would like a bowl of milk. Without having to save the world first. |
| `W4_RAU_PIX_0280_2` | Pixel | Ich sage das mit aller Liebe, die ich aufbringen kann. Also mit wenig. | I say that with all the love I can muster. Which is not much. |
| `W4_RAU_PIX_0290` | Pixel | Wie komme ich hier raus? | How do I get out of here? |
| `W4_RAU_PIX_0310` | Pixel | Ich gehe wieder. Max braucht mich, er weiß es nur noch nicht. Das ist bei ihm der Normalzustand. | I am going back. Max needs me, he just does not know it yet. That is his natural state. |
| `W4_RAU_FLI_0320` | Flimmer | Komm wieder! Ich bin immer da. Das ist mein Problem. | Come back! I'm always here. That's my problem. |
| `W4_RAU_MAX_0340` | Max | Pixel ist im Rauschen. Ich höre ihn, als würde er aus einem Kopfhörer reden, der nicht ganz drin ist. | Pixel is in the static. I can hear him like he's talking through an earphone that isn't quite in. |
| `W4_GLUE_GER_0060` | Gerd Glück | Frage eins, Kategorie Fantasy! Wie heißt das Lieblingsschwert des Wirts Humbert? A: Gerhard. B: Excalibur. C: Fondue. | Question one, category fantasy! What is the name of innkeeper Humbert's favourite sword? A: Gerald. B: Excalibur. C: Fondue. |
| `W4_GLUE_GER_0080` | Gerd Glück | RICHTIG! Und alle so: Applaus! | CORRECT! And everybody: applause! |
| `W4_GLUE_GER_0110` | Gerd Glück | Frage zwei, Kategorie Antike! Wer verneigte sich auf der Fähre vor dem Kater? A: Der Pharao. B: Das Krokodil. C: Niemand, nie, warum auch. | Question two, category antiquity! Who bowed to the cat on the ferry? A: The pharaoh. B: The crocodile. C: Nobody, never, why would they. |
| `W4_GLUE_GER_0150` | Gerd Glück | Frage drei, Kategorie Zukunft! Was durfte man beim Nudelkoch Herrn Vier bestellen? A: Alles. B: Nichts. C: Vier. | Question three, category future! What could you order from the noodle cook Mr Four? A: Anything. B: Nothing. C: Four. |
| `W4_GLUE_GER_0180` | Gerd Glück | Drei von drei! Sie haben gewonnen! Die Billig-Fernbedienung! Eine Taste, viele Träume! | Three out of three! You've won! The cheap remote! One button, many dreams! |
| `W4_GLUE_GER_0200` | Gerd Glück | Dazu: die Programmzeitschrift! Alles, was läuft, und wann! Blickt rein, springt hin, verpasst nichts! | Plus: the TV guide! Everything that's on, and when! Look it up, jump in, miss nothing! |
| `W4_GLUE_GER_0220` | Gerd Glück | Und als Trostpreis: die Lichtröhre Deluxe! Jetzt mit Original-Summgeräusch! | And as a consolation prize: the Light Tube Deluxe! Now with original humming sound! |
| `W4_GLUE_PIX_0260_2` | Pixel | Ich muss gestehen, ich fühle mich langsam zu Hause. Das ist das Schlimmste, was man über eine Gameshow sagen kann. | I must confess, I am slowly starting to feel at home. That is the worst thing you can say about a game show. |
| `W4_GLUE_GER_0270` | Gerd Glück | Kommen Sie wieder! Die Bonusrunde wartet! Nur für kurze Zeit, also immer! | Come back soon! The bonus round awaits! For a limited time only, so: forever! |
| `W4_GLUE_GER_0610` | Gerd Glück | Für Sie? Ein Lächeln! Und eine Unterschrift! Das Kleingedruckte lese ich Ihnen gern vor, es dauert nur drei Folgen! | For you? A smile! And a signature! I'll happily read you the small print, it only takes three episodes! |
| `W4_GLUE_GER_0390` | Gerd Glück | Der Intendant! Mein Chef! Mein Vorbild! Mein … ist die Kamera an? Ich kenne ihn kaum. Netter Mann. Sitzt viel. | The director general! My boss! My role model! My … is the camera on? I barely know him. Nice man. Sits a lot. |
| `W4_GLUE_MAX_0400` | Max | Ich geh dann mal zappen. | I'll go and do some channel-hopping. |
| `W4_GLUE_MAX_0425` | Max | Ein Feld heißt „Bankrott“, und es ist das größte. Das Rad ist ehrlicher als sein Moderator. | One segment says "Bankrupt", and it's the biggest. The wheel is more honest than its host. |
| `W4_GLUE_MAX_0445` | Max | Unter dem Pult klebt ein Zettel: „Immer lächeln. Auch innen.“ Gerd hat das wörtlich genommen. | There's a note stuck under the desk: "Always smile. Inside too." Gerd took that literally. |
| `W4_GLUE_MAX_0470` | Max | Eine Leuchtschrift ohne Nummer. Man soll anrufen, aber keiner sagt, wo. Immerhin hängt man so nicht in der Warteschleife. | A neon sign with no number. You're supposed to call, but nobody says where. At least that way you're never on hold. |
| `W4_GLUE_MAX_0480` | Max | Das Publikum sitzt im Dunkeln und ist sehr leise. Ich glaub, Gerd klatscht selbst. | The audience sits in the dark and is very quiet. I think Gerd does the clapping himself. |
| `W4_GLUE_EXP_0500` | Trödel-Experte | Die Schuhe: zwölf Euro, aus Mitleid. Der Hoodie: Liebhaberpreis. Es gibt nur leider keine Liebhaber. | The shoes: twelve euros, out of pity. The hoodie: collector's price. Unfortunately there are no collectors. |
| `W4_FERN_MAX_0015` | Max | Fünf Löcher und eine Taste. Das ist ein Adventskalender, bei dem jemand am ersten Dezember aufgegeben hat. | Five holes and one button. It's an advent calendar someone abandoned on the first of December. |
| `W4_FERN_MAX_0050` | Max | Umschalten. Zapp. Das kann ich. Das ist das Einzige, wofür ich nie eine Anleitung gebraucht hab. | Switch channel. Zap. I can do that. It's the only thing I've never needed a manual for. |
| `W4_FERN_MAX_0105` | Max | Zu Hause hab ich die bei jeder Werbung gedrückt. Jetzt drück ich sie beim Weltretten. Das nennt man wohl Karriere. | At home I pressed it during every advert. Now I press it while saving the world. I guess that's called a career. |
| `W4_FERN_MAX_0115` | Max | Wenn ich die auf mich selbst richte, steht da bestimmt nur: „Hunger. Sofa. Hunger.“ Ich lass es lieber. | If I pointed it at myself, it would probably just say: "Hungry. Sofa. Hungry." I'll leave it. |
| `W4_FERN_MAX_0120` | Max | Sendersuchlauf. Der findet Sender, die sich verstecken, und zwar auch die, die auf keinen Fall gefunden werden wollen. | Channel search. It finds channels that are hiding, including the ones that absolutely don't want to be found. |
| `W4_FERN_MAX_0130` | Max | Der Splitscreen-Adapter. Zwei Kabel, zwei Bilder, ein Hauptgewinn. Und er riecht leicht nach Gerds Aftershave. | The split-screen adapter. Two cables, two pictures, one main prize. And it smells faintly of Gerd's aftershave. |
| `W4_FERN_MAX_0135` | Max | Zwei Bilder auf einem Schirm. Endlich kann ich gleichzeitig spielen und so tun, als würde ich zuhören. | Two pictures on one screen. At last I can play games and pretend to be listening at the same time. |
| `W4_FERN_MAX_0170` | Max | Zwanzig Uhr fünfzehn: „Die Küche brennt, Folge 112: Fondue-Abend“. Um Viertel nach acht gab es also Käse. Nicht Lasagne. | Quarter past eight: "The Kitchen's on Fire, episode 112: Fondue Night". So at quarter past eight there was cheese. Not lasagne. |
| `W4_FERN_MAX_0180` | Max | Null Uhr: „Mitternachts-TV: Friedhofs-Funk“, ein Musikvideo mit Zombies. | Midnight: "Midnight TV: Graveyard Funk", a music video with zombies. |
| `W4_FERN_MAX_0190` | Max | „Werbung: Dr. Werbepause präsentiert den Couch-Magnet 3000“. Da fühl ich mich persönlich angesprochen. | "Advert: Dr. Adbreak presents the Couch Magnet 3000". I feel personally addressed. |
| `W4_FERN_MAX_0200` | Max | „Tiertort: Der Fall der fehlenden Krone“. Läuft seit 20:15 in Dauerschleife. Krimis hören offenbar einfach nie auf. | "Paw and Order: The Case of the Missing Crown". On a loop since 8:15. Crime shows apparently never stop. |
| `W4_FERN_MAX_0210` | Max | „Glücksrad-Shopping, rund um die Uhr“. Gerd schläft also nie. Das erklärt einiges. | "Lucky Wheel Shopping, round the clock". So Gerd never sleeps. Honestly, that explains a lot. |
| `W4_FERN_MAX_0250` | Max | Die Fernbedienung auf die Zeitschrift? Dafür hat man früher den Daumen benutzt. Zum Umblättern übrigens auch. | The remote on the magazine? People used to use their thumb for that. For turning pages too, by the way. |
| `W4_SIT_PIX_0130_2` | Pixel | Ein Publikum auf meinem Niveau. Ich würde gern für sie auftreten, aber ich trete grundsätzlich nicht auf. | An audience on my level. I would love to perform for them, but I never perform, on principle. |
| `W4_SIT_MAX_0150` | Max | Eine Keksdose in Form eines Huhns. Der Vater hält sie wie ein Baby. Ein Baby mit Deckel. | A biscuit tin shaped like a chicken. The dad holds it like a baby. A baby with a lid. |
| `W4_SIT_MAX_0185` | Max | Die Tür schwingt noch nach. Jemand ist gerade reingekommen, wieder raus und wieder rein, weil er die Pointe vergessen hat. | The door is still swinging. Someone just came in, went out and came back in, because they forgot the punchline. |
| `W4_SIT_MAX_0210` | Max | Ein Topf geschmolzener Käse, der blubbert und nach zu viel Wein riecht. Opa würde sagen, das ist kein Essen, das ist ein Ereignis. | A pot of melted cheese that bubbles and smells of too much wine. Grandpa would say that's not food, that's an event. |
| `W4_SIT_MAX_0220` | Max | Ein Stück Käse für unterwegs. Es tropft. Alles tropft, was ich mitnehme. | A piece of cheese for the road. It drips. Everything I take with me drips. |
| `W4_SIT_MAX_0240` | Max | Eine Bananenschale auf dem Boden, mitten in einer Sitcom. Das ist keine Schale, das ist ein Stichwort. | A banana peel on the floor, in the middle of a sitcom. That's not a peel, that's a cue. |
| `W4_SIT_MAX_0280` | Max | Ein Skateboard. Der Sohn trägt es überall mit hin, fährt aber nie. Das ist ein Accessoire, so wie meine Kopfhörer ohne Akku. | A skateboard. The son carries it everywhere but never rides it. It's an accessory, like my headphones with a dead battery. |
| `W4_SIT_MAX_0285` | Max | Unter dem Board klebt ein Kaugummi. Das ist das Einzige, was es je erlebt hat. | There's chewing gum stuck under the board. That's the only thing it's ever experienced. |
| `W4_SIT_MAX_0670` | Max | Gefleckt und todernst. Ich glaube, die kenne ich irgendwoher. | Spotted and deadly serious. I think I know her from somewhere. |
| `W4_SIT_VAT_0420_2` | Sitcom-Vater | Ich weiß nur: Er trägt Mantel. Und Krawatte, nehme ich an. Chefs tragen so was. | All I know is: he wears a coat. And a tie, I assume. Bosses wear that sort of thing. |
| `W4_SIT_SOH_0770` | Sitcom-Sohn | In Folge 80 bin ich einfach draußen geblieben. Keiner hat es gemerkt. Das war meine beste Folge. | In episode 80 I just stayed outside. Nobody noticed. It was my best episode. |
| `W4_SIT_SMU_0530` | Sitcom-Mutter | Setzen Sie sich, Herr Chef! Fondue? Wein? Eine Gehaltserhöhung für meinen Mann? | Sit down, boss! Fondue? Wine? A pay rise for my husband? |
| `W4_SIT_KOM_0540` | Kommissar | Ich bin kein Chef. Ich bin Kommissar. Ich hätte da nur eine Frage … | I'm not a boss. I'm an inspector. There's just one thing … |
| `W4_SIT_VAT_0550` | Sitcom-Vater | Er stellt Fragen! Das ist ein Test! Alles, was ich sage, kann gegen mich verwendet werden! | He's asking questions! It's a test! Anything I say can be used against me! |
| `W4_SIT_MAX_0590` | Max | Die Pause-Taste, in einer Keksdose. Opa versteckt seine Batterien im Kühlschrank, das ist im Grunde dasselbe Prinzip. | The pause button, in a biscuit tin. Grandpa hides his batteries in the fridge, it's basically the same principle. |
| `W4_SIT_KOM_0600` | Kommissar | Ich hätte da noch eine Frage. Warum lacht hier niemand, den ich sehen kann? | Just one more thing. Why is nobody I can see laughing? |
| `W4_SIT_KOM_0620` | Kommissar | Ich gehe zurück zu meinem Fall. Da sind die Verdächtigen wenigstens Tiere. Bei denen weiß man, woran man ist. | I'm going back to my case. At least the suspects there are animals. With them you know where you stand. |
| `W4_SAV_MAX_0040` | Max | Ich bin keine Tierdoku. Ich bin sechzehn. Über uns dreht keiner was, wir filmen uns selbst. | I'm not a nature documentary. I'm sixteen. Nobody makes films about us, we film ourselves. |
| `W4_SAV_KOM_0090` | Kommissar | Wenn Sie helfen wollen: Alibis prüfen. Und wenn Sie eine Katze kennen, bringen Sie sie mit. Die Großen reden nur mit ihresgleichen. | If you want to help: check the alibis. And if you know a cat, bring it. The big ones only talk to their own kind. |
| `W4_SAV_MAX_0115` | Max | Auf dem Felsen ist ein runder Abdruck, als hätte da mal jemand ein Löwenbaby in die Sonne gehalten. Ich hör fast das Orchester. | There's a round mark on the rock, as if someone once held a lion cub up into the sun. I can almost hear the orchestra. |
| `W4_SAV_MAX_0120` | Max | Der Löwe. Große Mähne, keine Krone, das Kinn auf den Pfoten. Er guckt, als hätte man ihm gerade seine Lieblingsserie abgesetzt. | The lion. Big mane, no crown, chin on his paws. He looks like someone just cancelled his favourite show. |
| `W4_SAV_MAX_0155` | Max | Das Mikro hängt über dem Löwen wie eine Wolke mit Ohren. Er tut so, als würde er es nicht bemerken. Echter Profi. | The mic hangs over the lion like a cloud with ears. He pretends not to notice. A real pro. |
| `W4_SAV_MAX_0180` | Max | Ein Wasserloch mit drei Flamingos, die die ganze Zeit tuscheln. Die Savanne hat also auch einen Gruppenchat. | A watering hole with three flamingos whispering the whole time. So the savannah has a group chat too. |
| `W4_SAV_MAX_0255` | Max | Auf einer Akazie hängt ein Schild: „Giraffe ab 20 Uhr“. Die kommt nicht mehr. | There's a sign on one acacia: "Giraffe from 8 pm". It's not coming. |
| `W4_SAV_MAX_0280` | Max | Eine Kiste voller Krabbeltiere mit einem Sternchen-Schild. Da greif ich nicht rein, nicht mal für eine Million Follower. | A box full of creepy-crawlies with a star-shaped sign. I'm not reaching in there, not even for a million followers. |
| `W4_SAV_PIX_0300` | Pixel | Knusprig, mit einer leicht nussigen Note. Fragt bitte nicht weiter, ich bin ein Kater von Welt. | Crunchy, with a slightly nutty note. Please do not ask further, I am a cat of the world. |
| `W4_SAV_MAX_0345` | Max | Er dreht sich halb um, als wäre er schon weg. Gleich kommt er bestimmt zurück und hat noch eine Frage. Er hat immer noch eine Frage. | He half turns away as if he's already gone. He'll come back any second with one more question. He always has one more question. |
| `W4_SAV_MAX_0360` | Max | Der Gepard. Stirnband, Stoppuhr, hechelt. Er ist das schnellste Tier der Welt und sieht trotzdem aus, als hätte er gerade den Bus verpasst. | The cheetah. Headband, stopwatch, panting. He's the fastest animal in the world and still looks like he just missed the bus. |
| `W4_SAV_PIX_0385` | Pixel | Er schläft im Stehen, und das ist alles? | He sleeps standing up, and that is it? |
| `W4_SAV_MAX_0420` | Max | Drei Flamingos auf je einem Bein. Sie reden nicht mit mir, sie reden über mich, und zwar ziemlich laut. | Three flamingos, each on one leg. They're not talking to me, they're talking about me, and pretty loudly. |
| `W4_SAV_ERZ_0460` | Erzähler | Fräulein Pokerface. So nennt man sie in der Savanne. Seit drei Staffeln hat sie nicht gelacht. Nicht ein einziges Mal. | Miss Poker Face. That's what they call her in the savannah. She hasn't laughed in three seasons. Not once. |
| `W4_VERH_KOM_0020` | Kommissar | Gepard: lag angeblich am Wasserloch. Geier: angeblich live im Werbeblock. | Cheetah: allegedly lying by the watering hole. Vulture: allegedly live in the ad break. |
| `W4_VERH_KOM_0020_2` | Kommissar | Nashorn: hat angeblich geschlafen. Hyäne: hat angeblich ferngesehen. Angeblich. Mein Lieblingswort. | Rhino: allegedly asleep. Hyena: allegedly watching TV. Allegedly. My favourite word. |
| `W4_VERH_MAX_0490` | Max | Klingt, als hätte jeder ein Alibi. | Sounds like everyone has an alibi. |
| `W4_VERH_KOM_0080` | Kommissar | Rennt weg, sobald ich näher komme. Immer. Ich bin nicht gebaut fürs Rennen. Ich bin gebaut fürs Stehen und Fragen. | Runs off as soon as I get close. Every time. I'm not built for running. I'm built for standing and asking. |
| `W4_VERH_PIX_0150` | Pixel | Du liegst da wie ein nasser Teppich, mein Freund, und das sage ich mit Respekt unter Raubtieren. | You are lying there like a wet rug, my friend, and I say that with respect, predator to predator. |
| `W4_VERH_PIX_0170` | Pixel | Ein Raubtier mit festen Schlafzeiten. Das respektiere ich zutiefst. | A predator with fixed sleeping hours. I respect that deeply. |
| `W4_VERH_FLA_0180` | Flamingos | Der Gepard? Lag hier. Den ganzen Abend. Hat geschnarcht. Hat im Schlaf „Schneller“ gesagt. Dreimal. | The cheetah? Lay here. All evening. Snored. Said "faster" in his sleep. Three times. |
| `W4_VERH_PIX_0200` | Pixel | Darf ich mal? Ich bin Kater, und wir lesen grundsätzlich alles, worauf man sich setzen kann. | May I? I am a cat, and we read everything you can sit on, on principle. |
| `W4_VERH_PIX_0220` | Pixel | Seite 14, 20:15 Uhr: „Am anderen Ende der Savanne schläft ein Nashorn.“ | Page 14, 8:15 pm: "At the other end of the savannah, a rhino sleeps." |
| `W4_VERH_MAX_0230` | Max | Ein Alibi aus einem Drehbuch. Das ist das erste Mal, dass Fernsehen die Wahrheit sagt. | An alibi from a script. First time television has ever told the truth. |
| `W4_VERH_MAX_0250` | Max | Das Drehbuch des Erzählers. Auf Seite 1 steht: „Leise sprechen. Immer.“ | The narrator's script. Page 1 says: "Speak quietly. Always." |
| `W4_VERH_MAX_0255` | Max | Seite zwei: „Wenn der Löwe brüllt, Pause machen.“ Seite drei: „Nicht vergessen: leise.“ Sogar das Drehbuch flüstert. | Page two: "When the lion roars, pause." Page three: "Don't forget: quietly." Even the script whispers. |
| `W4_VERH_MAX_0260` | Max | Hier steht: „Der Zuschauer lacht an dieser Stelle.“ Und zwar als Anweisung. Jetzt weiß ich, wie das Band funktioniert. | It says here: "The viewer laughs at this point." As an instruction. Now I know how the tape works. |
| `W4_VERH_MAX_0265` | Max | Am Rand steht mit Bleistift: „Hier noch lauter lachen.“ Jemand fand die Folge nicht lustig genug. Das Band hat geliefert. | In the margin, in pencil: "Laugh even louder here." Someone didn't think the episode was funny enough. The tape delivered. |
| `W4_VERH_MAX_0280` | Max | Der Vogel auf dem Horn sagt nichts. Aber er hat einen Blick drauf, der ganz klar sagt: Frag nicht. | The bird on the horn says nothing. But it has a look that clearly says: don't ask. |
| `W4_VERH_GEI_0290` | Geier | Fass die Glatze nicht an, sie ist frisch eingecremt. Ja, ich war im Fernsehen. Live. Ich war brillant. Die Kopfhaut auch. | Don't touch the bald patch, it's freshly creamed. Yes, I was on TV. Live. I was brilliant. So was the scalp. |
| `W4_VERH_HYA_0330` | Hyäne | Haben Sie noch Fragen? Nein? Gut. Ich sitze hier und bin ernst. Das ist alles. | Any more questions? No? Good. I'm sitting here being serious. That's all. |
| `W4_VERH_HYA_0350` | Hyäne | Fon… Fondue? Hihi. Nein. Ich lache nicht. Hihihi. Das war die Nase. HAHAHAHA! | Fon… fondue? Hee. No. I'm not laughing. Hee-hee-hee. That was my nose. HAHAHAHA! |
| `W4_VERH_PIX_0380` | Pixel | Er sagt: Danke, kleine Katze. Ich habe ihn nicht korrigiert, das „klein“ verzeihe ich Königen. | He says: thank you, little cat. I did not correct him, I forgive kings the "little". |
| `W4_VERH_PIX_0380_2` | Pixel | Dann sagt er noch etwas über den Menschen, das ich aus Rücksicht nicht übersetze. Es ging um Futter. | Then he says something about the human that I will not translate out of tact. It was about food. |
| `W4_VERH_LOE_0480` | Löwe | Grrr. Roar. Grr. | Grrr. Roar. Grr. |
| `W4_FRIE_MAX_0010` | Max | Eine Tafel: „Gleich geht's weiter.“ Und davor schläft ein Geist. Sogar die Toten haben hier Feierabend. | A sign: "Back in a moment." And in front of it a ghost is asleep. Even the dead knock off work here. |
| `W4_FRIE_PIX_0020` | Pixel | Sendepause. Früher gab es das jede Nacht: erst die Hymne, dann das Testbild, dann gar nichts mehr. | Closedown. That used to happen every night: first the anthem, then the test card, then nothing at all. |
| `W4_FRIE_MAX_0030` | Max | In der Programmzeitschrift steht: Mitternacht. Ich muss also nicht warten, ich muss nur blättern. | The TV guide says: midnight. So I don't have to wait, I just have to flip pages. |
| `W4_FRIE_MAX_0050` | Max | Tanzende Tote in Senfanzügen. Das ist das Musikvideo, das Opa immer nachtanzt, wenn er denkt, dass keiner guckt. | Dancing dead in mustard suits. That's the music video Grandpa always dances along to when he thinks nobody's looking. |
| `W4_FRIE_PIX_0060_2` | Pixel | Und bevor du dich freust: Das ist kein Kompliment für die Toten. | And before you get excited: that is no compliment to the dead. |
| `W4_FRIE_PIX_0140` | Pixel | Eine Discokugel in einem toten Baum. Sie dreht sich. Der Baum nicht mehr. | A disco ball in a dead tree. It turns. The tree no longer does. |
| `W4_FRIE_MAX_0150` | Max | Eine Discokugel in einem toten Baum. Das hat der Baum nicht verdient, aber er hat ja auch sonst nichts mehr zu verlieren. | A disco ball in a dead tree. The tree didn't deserve that, but then it hasn't got much left to lose. |
| `W4_FRIE_MAX_0390` | Max | Die Bananenschale wird in meiner Tasche weich und dunkel. Und sie riecht nach Ende. | The banana peel is going soft and dark in my bag. And it smells of the end. |
| `W4_KELL_MAX_0030` | Max | Der Geist hat sich vor mir erschreckt. Das ist das Netteste, was mir heute passiert ist. | The ghost got scared of me. That's the nicest thing that's happened to me today. |
| `W4_KELL_MAX_0080` | Max | „Hits der 80er“, mit der Hand beschriftet. Kassetten sind Musik, die man nicht überspringen kann. Opa nennt das Charakter. | "80s Hits", labelled by hand. Cassettes are music you can't skip. Grandpa calls that character. |
| `W4_KELL_MAX_0110` | Max | Eine nackte Glühbirne. Sie flackert immer genau dann, wenn es dramatisch wird. Die hat echt Timing. | A bare light bulb. It always flickers exactly when things get dramatic. It's really got timing. |
| `W4_KELL_MAX_0115` | Max | Ich sag laut: „Was für ein ruhiger Keller.“ Die Birne flackert. Sie hat mich verstanden. | I say out loud: "What a quiet cellar." The bulb flickers. It understood me. |
| `W4_KELL_MAX_0125` | Max | Eine Spinne sitzt im Fenster und guckt raus. Sie hat die beste Aussicht im ganzen Haus. | A spider is sitting in the window looking out. It has the best view in the whole house. |
| `W4_KELL_PIX_0160` | Pixel | Diese Tür geht nicht auf, und das ist keine Frage von Schlüsseln, sondern von Genre. Hier geht grundsätzlich nichts auf. | This door will not open, and that is not a question of keys but of genre. Here nothing ever opens. |
| `W4_KELL_MAX_0190` | Max | Die sagen nichts, die machen nur „Buh“. Als hätte jemand bei denen den Ton vergessen. | They don't say anything, they just go "Boo". As if someone forgot to turn their sound on. |
| `W4_KELL_MAX_0210` | Max | Der Adapter sucht sich seinen Partner selbst: zwei Kabel, zwei Sender, links Küche, rechts Keller. Das Bild teilt sich. | The adapter picks its own partner: two cables, two channels, kitchen on the left, cellar on the right. The picture splits. |
| `W4_KELL_NAR_0220` | Erzähltext | Bild-in-Bild: links die Sitcom-Küche mit ihrer Tür, rechts der Keller. | Picture-in-picture: on the left the sitcom kitchen with its door, on the right the cellar. |
| `W4_KELL_VAT_0310` | Sitcom-Vater | Wo ist das Fondue? Wo ist meine Frau? Wo ist das Publikum? Warum ist es hier so … echt? | Where's the fondue? Where's my wife? Where's the audience? Why is it so … real here? |
| `W4_KELL_MAX_0340` | Max | Die Geister haben was verloren: eine Taste mit durchgestrichenem Lautsprecher. Die haben die ganze Zeit auf Stumm gelebt. | The ghosts lost something: a button with a crossed-out speaker. They've been living on mute the whole time. |
| `W4_KELL_MAX_0360` | Max | Die Tür geht auf, und keiner platzt rein. Das ist fast enttäuschend. | The door opens, and nobody bursts in. That's almost disappointing. |
| `W4_KELL_MAX_0400` | Max | Die Bananenschale ist jetzt komplett schwarz. Sie sieht aus, als hätte sie Dinge gesehen, über die sie nicht reden will. | The banana peel is completely black now. It looks like it's seen things it doesn't want to talk about. |
| `W4_KELL_MAX_0405` | Max | Ich halt sie mit zwei Fingern und ganz ausgestrecktem Arm. Sie wackelt bedrohlich, als würde sie gleich anfangen zu leben. | I hold it with two fingers at full arm's length. It wobbles menacingly, as if it's about to come alive. |
| `W4_HALL_OPA_0060` | Opa | MAX? BIST DU DAS? MEINE LAMPEN SPINNEN. | MAX? IS THAT YOU? MY LIGHTS ARE GOING MAD. |
| `W4_HALL_MAX_0070` | Max | Opa. Er schreibt mir über Glühbirnen. Das ist das erste Mal, dass er überhaupt auf eine Nachricht antwortet. | Grandpa. He's texting me via light bulbs. That's the first time he's ever replied to a message at all. |
| `W4_HALL_OPA_0100` | Opa | ZAPPMANN. FRUEHER KINDERSENDUNG. ZAPPIS PUPPENSTUBE. 1977. KEINER HAT GEGUCKT. | ZAPPMANN. USED TO DO KIDS TV. ZAPPIS DOLLHOUSE. 1977. NOBODY WATCHED. |
| `W4_HALL_MAX_0110` | Max | Eine Kindersendung. Der Herrscher über alle Sender hat mit Puppen angefangen. Das erklärt zumindest das Sakko. | A kids' show. The ruler of all channels started out with puppets. That at least explains the jacket. |
| `W4_HALL_MAX_0120` | Max | W-O-H-E-R W-E-I-S-S-T D-U D-A-S. | H-O-W D-O Y-O-U K-N-O-W. |
| `W4_HALL_MAX_0160` | Max | W-I-E K-O-M-M-E I-C-H H-E-I-M. | H-O-W D-O I G-E-T H-O-M-E. |
| `W4_HALL_OPA_0170` | Opa | FERNBEDIENUNG HOLEN. DANN WERBEBLOCK. WIE IMMER. UND MAX. NICHT HINSETZEN. | GET REMOTE. THEN AD BREAK. AS USUAL. AND MAX. DONT SIT DOWN. |
| `W4_HALL_MAX_0240` | Max | Vorheizen. Er heizt irgendwas vor: eine Maschine, die Welt oder mich. Jedenfalls hat der Weltuntergang jetzt einen Vorlauf. | Preheat. He's preheating something: a machine, the world or me. Either way, the end of the world now has a run-up. |
| `W4_HALL_PIX_0250_3` | Pixel | Ich sage nichts. Ich bin ein Grab, ein flauschiges. | I am saying nothing. I am a vault, a fluffy one. |
| `W4_HALL_MAX_0320` | Max | Ein Mann in Trenchcoat mit Taschenlampe und einem Ding, das piept. Er sieht aus, als hätte er seit drei Staffeln nicht geschlafen. | A man in a trench coat with a torch and a thing that beeps. He looks like he hasn't slept for three seasons. |
| `W4_HALL_MAX_0610` | Max | Ich seh mich mal um. | I'll have a look around. |
| `W4_HALL_AGE_0430` | FBI-Agent | Buchstaben. Über Lampen. Aus einer anderen Dimension. „VORHEIZEN“. Das ist ein Code. Das ist DER Code. Ich wusste es. | Letters. Through lamps. From another dimension. "PREHEAT". That's a code. That's THE code. I knew it. |
| `W4_HALL_AGE_0450` | FBI-Agent | Noch besser. Familie drüben. Hier, nehmen Sie. Dienstausrüstung. | Even better. Family on the other side. Here, take this. Official equipment. |
| `W4_HALL_AGE_0470` | FBI-Agent | Kollege! Abteilung? Egal, die Brille sagt alles. Hier, Dienstausrüstung. Melden Sie sich nicht bei mir. Ich bin nicht hier. | Colleague! Which department? Never mind, the glasses say it all. Here, official equipment. Don't report to me. I'm not here. |
| `W4_HALL_MAX_0480` | Max | Eine Sonnenbrille aus der Zukunft, und schon gehen hier Türen auf. Das Fernsehen ist echt einfach gestrickt. | Sunglasses from the future, and doors open around here. TV really is simple. |
| `W4_HALL_MAX_0520` | Max | Untertitel beim Agenten: „Ist der Junge ein Alien? Ist die Katze ein Alien? Bin ICH ein Alien?“ Nein. Nein. Vielleicht. | Subtitles on the agent: "Is the boy an alien? Is the cat an alien? Am I an alien?" No. No. Maybe. |
| `W4_BONU_MAX_0030` | Max | Ich war überall drin, nicht nur davor. Das ist mehr, als die meisten Zuschauer sagen können. | I've been inside everything, not just in front of it. That's more than most viewers can say. |
| `W4_BONU_GER_0040` | Gerd Glück | Frage eins! Was hat die Sitcom-Familie in der 20:15-Folge gekocht? A: Lasagne. B: Fondue. C: Nichts, die Folge fiel aus. | Question one! What did the sitcom family cook in the 8:15 episode? A: Lasagne. B: Fondue. C: Nothing, the episode was cancelled. |
| `W4_BONU_GER_0070` | Gerd Glück | Die Folge fiel nie aus! Nichts fällt aus! Das ist das Versprechen des Fernsehens! Noch einmal! | The episode was never cancelled! Nothing gets cancelled! That's television's promise! Once more! |
| `W4_BONU_GER_0080_2` | Gerd Glück | A: Fräulein Pokerface. B: Die lachende Lady. C: Verdächtige Nummer vier. | A: Miss Poker Face. B: The Laughing Lady. C: Suspect Number Four. |
| `W4_BONU_GER_0110_2` | Gerd Glück | A: Die Lichtröhre Deluxe. B: Geier-Gold-Hautcreme. C: Den Couch-Magnet 3000. | A: The Light Tube Deluxe. B: Vulture Gold skin cream. C: The Couch Magnet 3000. |
| `W4_BONU_GER_0130` | Gerd Glück | Die Lichtröhre verkaufe ICH! Niemand sonst! Das ist Exklusivität! Noch einmal! | I sell the light tube! Nobody else! That's exclusivity! Once more! |
| `W4_BONU_GER_0140` | Gerd Glück | Die Creme war der Geier! Live! Hier! Sie waren doch dabei! Also fast! Noch einmal! | The cream was the vulture! Live! Here! You were there! Well, almost! Once more! |
| `W4_BONU_GER_0180` | Gerd Glück | Gerd Glück, der Mann, der Preise verliest, als hätte er sie selbst gebaut! Hat er nicht! Aber fast! | Gerd Glück, the man who reads out prizes as if he'd built them himself! He didn't! But almost! |
| `W4_BONU_GER_0190` | Gerd Glück | Sie sind zurück! Wo waren wir? Egal! Bei mir! Weiter! | You're back! Where were we? Never mind! With me! Onwards! |
| `W4_BONU_PIX_0200_2` | Pixel | Er ist der Kater unter den Menschen. Ich meine das als höchste Anerkennung, und es ärgert mich trotzdem. | He is the cat among humans. I mean that as the highest praise, and it annoys me all the same. |
| `W4_BONU_GER_0210` | Gerd Glück | DREI VON DREI! Der Hauptgewinn! Endlich! In DIESER Sendung! | THREE OUT OF THREE! The main prize! At last! In THIS show! |
| `W4_BONU_GER_0210_2` | Gerd Glück | Der Splitscreen-Adapter! Zwei Sender, ein Bild, kein Streit mehr auf dem Sofa! | The split-screen adapter! Two channels, one picture, no more fighting on the sofa! |
| `W4_BONU_GER_0230` | Gerd Glück | Und damit ist Ihr Hauptgewinn NICHT mehr in einer anderen Sendung! Ich wiederhole: NICHT! Das sagt man hier selten! | And so your main prize is NO LONGER in another show! I repeat: NO LONGER! You don't often hear that here! |
| `W4_BONU_GER_0250` | Gerd Glück | Bleiben Sie dran! Nach der Bonusrunde ist vor der Bonusrunde! Also nicht, aber das sagt man so! | Stay tuned! After the bonus round is before the bonus round! Well, not really, but that's what we say! |
| `W4_BONU_MAX_0270` | Max | Er will, dass ich fernsehe, bevor ich fernsehen darf. Das ist dann wohl das Vorprogramm. | He wants me to watch TV before I'm allowed to watch TV. I guess that's the warm-up. |
| `W4_BONU_MAX_0310` | Max | Untertitel bei Gerd: „Lächeln. Lächeln. Kiefer tut weh. Lächeln.“ Der Mann leidet, aber mit Glanz. | Subtitles on Gerd: "Smile. Smile. Jaw hurts. Smile." The man is suffering, but with sparkle. |
| `W4_KAPI_MAX_0010` | Max | Ich hab Umrisse, und zwar dicke. Und Punkte auf der Haut. Bitte lass das Zeichnung sein und keine Windpocken. | I've got outlines, thick ones. And dots on my skin. Please let that be drawing and not chickenpox. |
| `W4_KAPI_PIX_0020` | Pixel | Steht dir. Zum ersten Mal sieht es so aus, als hätte sich bei dir jemand etwas gedacht. | Suits you. For the first time it looks as if someone actually gave you some thought. |
| `W4_KAPI_PIX_0030` | Pixel | Wo wir gerade beim Denken sind: Wir sind bei vier, und ich hatte dir etwas versprochen. Ei. Mehl. Batterie. Fernbedienung … | Speaking of thought: we are at four, and I promised you something. Egg. Flour. Battery. Remote … |
| `W4_KAPI_PIX_0040` | Pixel | Max, dein Großvater backt einen – | Max, your grandfather is baking a – |
| `W4_KAPI_NAR_0050` | Erzähltext | Ein Amboss fällt vom Himmel. Direkt auf Pixel. KLONK. Sternchen kreisen. | An anvil falls from the sky. Right onto Pixel. KLONK. Little stars circle. |
| `W4_KAPI_SIE_0090` | Super-Siegfried | Gaaahn. Ist das der Neue? Er hat keinen Umhang. Ohne Umhang kein Held. Das ist Regel eins. Regel zwei weiß ich nicht mehr. | Yaaawn. Is that the new guy? He has no cape. No cape, no hero. That's rule one. I've forgotten rule two. |
| `W4_KAPI_MAX_0120` | Max | Ich bin kein Anführer. Ich bin ja nicht mal Admin in unserem Klassenchat. | I'm not a leader. I'm not even admin of our class group chat. |
| `W4_KAPI_WIL_0130` | Wonder-Wilma | Jeder Anführer braucht drei Dinge: einen Anzug, einen Namen, eine Herkunftsgeschichte. | Every leader needs three things: a suit, a name, an origin story. |
| `W4_KAPI_PIX_0270` | Pixel | Ich war nie auf einem Baum, Herr Siegfried. Ich warte grundsätzlich, bis der Baum zu mir kommt. | I have never been up a tree, Mr Siegfried. I always wait until the tree comes to me. |
| `W4_KAPI_PIX_0270_2` | Pixel | Und wenn er nicht kommt, war er meiner nicht würdig. So einfach ist das in meiner Familie. | And if it does not come, it was not worthy of me. It is that simple in my family. |
| `W4_KAPI_SIE_0290` | Super-Siegfried | Dreht einen Film. Über sich. Seit drei Jahren. Wir sind das, was übrig ist. Die Staffel ohne Hauptdarsteller. | Making a film. About himself. For three years. We're what's left. The season without the lead actor. |
| `W4_KAPI_FLE_0330` | Fledermann | Ich habe Geld, einen Butler und siebenundvierzig Regenschirme. Zusammengenäht. Das ist eine Superkraft, wenn man reich genug ist. | I have money, a butler and forty-seven umbrellas. Sewn together. That's a superpower if you're rich enough. |
| `W4_KAPI_FLE_0350` | Fledermann | Mein erster Entwurf! Ein Bettlaken! Ich habe es nie getragen, es hatte zu wenig Schirme. Nimm es. Es ist gewaschen. Vermutlich. | My first design! A bedsheet! I never wore it, it didn't have enough umbrellas. Take it. It's been washed. Probably. |
| `W4_KAPI_PIX_0370_2` | Pixel | Auf der Schulter, wohlgemerkt, nicht im Arm. Ich bin kein Beutel und auch kein Kuscheltier. | On the shoulder, mind you, not in your arms. I am not a bag, nor a cuddly toy. |
| `W4_KAPI_PIX_0430_2` | Pixel | Die Folge mit dem Soufflé war übrigens die beste. Es ist zusammengefallen, genau wie du. | The soufflé episode was the best, by the way. It collapsed, just like you. |
| `W4_KAPI_WIL_0470` | Wonder-Wilma | Unser Schurke. Er unterbricht jede Szene mit Werbung. Mitten im Kampf: Zahnpasta. | Our villain. He interrupts every scene with adverts. In the middle of a fight: toothpaste. |
| `W4_KAPI_WIL_0470_2` | Wonder-Wilma | Mitten in der Rettung: Matratzen. Wir kommen nie zum Ende. | In the middle of a rescue: mattresses. We never get to the end. |
| `W4_KAPI_MAX_0790` | Max | Ich geh dann mal. | I'll be off, then. |
| `W4_KAPI_MAX_0480` | Max | Ich sehe mich mal um. | I'll have a look around. |
| `W4_KAPI_MAX_0505` | Max | Auf der Rückseite steht klein: „Wirklich nicht.“ Er gibt sich viel Mühe, jemand anders zu sein. | On the back in small print: "Really not." He's trying very hard to be someone else. |
| `W4_KAPI_MAX_0535` | Max | Eine Blase ist halb voll. Da steht „ZACK–“, und dann nichts mehr. Da wurde jemand mitten im Zack unterbrochen. | One bubble is half full. It says "ZAP–", and then nothing. Someone got interrupted mid-zap. |
| `W4_KAPI_MAX_0540` | Max | Ein Zeitungskiosk. Schlagzeile: „SCHURKE UNTERBRICHT ALLES!“ Darunter: Werbung. | A newspaper kiosk. Headline: "VILLAIN INTERRUPTS EVERYTHING!" Underneath: adverts. |
| `W4_KAPI_MAX_0545` | Max | Unter der Schlagzeile ein Gewinnspiel: „Erraten Sie den geheimen Namen des Helden!“ Es steht ein Bild daneben. | Under the headline there's a competition: "Guess the hero's secret identity!" There's a picture next to it. |
| `W4_KAPI_MAX_0560` | Max | Ein Amboss. Er ist einfach aus dem Nichts gefallen und sieht ziemlich zufrieden damit aus. | An anvil. It just fell out of nowhere and looks quite pleased about it. |
| `W4_KAPI_PIX_0580_2` | Pixel | Mein Kopf erinnert sich an ihn, und zwar sehr lebhaft und in Form einer Beule. | My head remembers it, very vividly and in the shape of a bump. |
| `W4_KAPI_PIX_0585_2` | Pixel | Ich habe jetzt Erinnerungen in Pfannkuchenform. Das einzig Gute daran: Ich mag Pfannkuchen. | I now have memories in pancake form. The only good thing about it: I like pancakes. |
| `W4_KAPI_MAX_0610` | Max | Die Bananenschale ist hier knallgelb. Irgendwer wird darauf meterweit rutschen, und ich hoffe sehr, dass ich das nicht bin. | The banana peel is bright yellow here. Someone's going to slide metres on it, and I really hope it isn't me. |
| `W4_KAPI_MAX_0620` | Max | Die faule Banane hat sich verändert: grün, mit Zündschnur. Die werf ich nicht mal in den Biomüll. Der Biomüll hätte Angst. | The rotten banana has changed: green, with a fuse. I wouldn't even put it in the compost. The compost would be scared. |
| `W4_KAPI_MAX_0630` | Max | Der Käse glüht grün und funkelt: radioaktiver Wunderkäse. Ich sollte ihn nicht anfassen, und ich hab ihn in der Hosentasche. | The cheese is glowing green and sparkling: radioactive wonder cheese. I shouldn't touch it, and it's in my trouser pocket. |
| `W4_KAPI_MAX_0635` | Max | Der Käse summt leise, als hätte er Kräfte. Und ich hab so ein mulmiges Gefühl im Bauch. Das sind die Nebenwirkungen. | The cheese hums softly, as if it has powers. And I've got this queasy feeling in my stomach. Those are the side effects. |
| `W4_KAPI_MAX_0660` | Max | Untertitel bei Siegfried: „Schlafen. Schlafen. Katze auf Baum. Schlafen.“ Wir haben denselben Bildschirmschoner. | Subtitles on Siegfried: "Sleep. Sleep. Cat in tree. Sleep." We have the same screensaver. |
| `W4_FABR_NAR_0020` | Erzähltext | Schleife: Ein Arbeiter winkt, zieht den Hebel, der Bottich klappt auf, Käse spritzt, das Laufband rast. Dann von vorn. | Loop: a worker waves, pulls the lever, the vat flips open, cheese splashes, the conveyor races. Then from the top. |
| `W4_FABR_PIX_0045` | Pixel | Ein Käse am Himmel. Das ist die schönste Wolke, die ich je gesehen habe. | A cheese in the sky. That is the most beautiful cloud I have ever seen. |
| `W4_FABR_MAX_0050` | Max | Ein Scheinwerfer, der einen Käse an den Himmel wirft. Die Stadt ruft nach jemandem, und zwar offenbar nach einem Käse. | A searchlight throwing a cheese into the sky. The city is calling for someone, and apparently for a cheese. |
| `W4_FABR_MAX_0080` | Max | Ein Laufsteg über den Bottichen, ohne Geländer. Das fehlende Geländer ist hier quasi schon der Unfall. | A catwalk above the vats, without a railing. The missing railing is basically the accident here already. |
| `W4_FABR_MAX_0095` | Max | Ein Käseblock hat ein Loch in Herzform. Der wird es nicht weit bringen, zu viel Gefühl für Fondue. | One block of cheese has a heart-shaped hole. It won't get far, too much feeling for fondue. |
| `W4_FABR_MAX_0100` | Max | Warnschilder ohne Text: ein Ausrufezeichen, ein Blitz und ein Käse mit Gesicht. Ich versteh trotzdem alles. | Warning signs without text: an exclamation mark, a lightning bolt and a cheese with a face. I still understand everything. |
| `W4_FABR_MAX_0115` | Max | Unter dem Hebel steht in Handschrift: „Nein.“ Und darunter: „Doch?“ Hier hat schon einer verloren. | Under the lever, handwritten: "No." And underneath: "Yes?" Someone has already lost here. |
| `W4_FABR_MAX_0150` | Max | Bild eins: Der Arbeiter winkt, der Bottich ist zu. Wenn ich hier springe, lande ich auf einem Deckel. Mit Schwung. | Frame one: the worker waves, the vat is shut. If I jump here, I land on a lid. With momentum. |
| `W4_FABR_MAX_0155` | Max | Bild eins. Der Arbeiter winkt. Er winkt mir. Er weiß, was kommt, und winkt trotzdem. | Frame one. The worker is waving. He's waving at me. He knows what's coming and waves anyway. |
| `W4_FABR_MAX_0160` | Max | Bild zwei: Der Hebel wird gezogen, alles spannt sich, aber noch ist nichts offen. | Frame two: the lever is being pulled, everything is tensing, but nothing's open yet. |
| `W4_FABR_MAX_0170` | Max | Bild drei: Der Bottich klappt auf. Der Käse blubbert. Das ist das Bild, auf dem im Comic immer „OH NEIN“ steht. | Frame three: the vat flips open. The cheese bubbles. That's the frame that always says "OH NO" in a comic. |
| `W4_FABR_MAX_0175` | Max | Noch mal Bild drei: Der Bottich ist offen. Das ist der Moment, in dem man Held wird. Oder Fondue. | Frame three again: the vat is open. That's the moment you become a hero. Or fondue. |
| `W4_FABR_MAX_0180` | Max | Bild vier: Das Laufband rast, und der Bottich ist schon wieder zu. Zu spät ist halt auch eine Uhrzeit. | Frame four: the belt is racing, and the vat is already shut again. Too late is a time too, I suppose. |
| `W4_FABR_MAX_0185` | Max | Bild vier. Das Band rast. Wer erst hier springt, landet bei den Käseblöcken. | Frame four. The belt is racing. Whoever only jumps here ends up with the cheese blocks. |
| `W4_FABR_PIX_0250_2` | Pixel | Ich sage das sehr ungern so deutlich, weil es nach Hilfe klingt, und ich helfe grundsätzlich nur nebenbei. | I say this very reluctantly and very plainly, because it sounds like help, and I only ever help in passing. |
| `W4_FABR_MAX_0260` | Max | Bild drei, offener Bottich. Ich hab den Wunderkäse, das Laken und den Kater. Jetzt fehlt nur noch der Unfall. | Frame three, open vat. I've got the wonder cheese, the sheet and the cat. Now all that's missing is the accident. |
| `W4_FABR_PIX_0290` | Pixel | Ich habe Käse im Ohr, und zwar im eingerissenen. | I have cheese in my ear, the torn one, no less. |
| `W4_FABR_PIX_0290_2` | Pixel | Das steht so in keinem Maskottchen-Vertrag. Das ist Körperverletzung mit Gouda, und ich werde Klage erheben. | That is not in any mascot contract. That is assault with Gouda, and I shall be pressing charges. |
| `W4_FABR_WIL_0300` | Wonder-Wilma | Ein Unfall! Ein Laken! Eine Katze! Und ein Name steht schon über dir! | An accident! A sheet! A cat! And there's already a name above you! |
| `W4_FABR_SIE_0320` | Super-Siegfried | Käsemann. Gefällt mir. Klingt nach Mittagsschlaf. | Cheeseman. I like it. Sounds like an afternoon nap. |
| `W4_FABR_PIX_0350` | Pixel | Die Helden folgen ihm. Also mir. Also uns, aber hauptsächlich mir. | The heroes follow him. That is, me. That is, us, but mainly me. |
| `W4_FABR_PIX_0350_2` | Pixel | Ich bin der Teil dieses Duos, der so aussieht, als wüsste er, wohin es geht. Das ist die eigentliche Superkraft. | I am the part of this duo that looks like it knows where it is going. That is the real superpower. |
| `W4_FABR_MAX_0360` | Max | Der Bottich ist offen, aber mein Käse ist nur normaler Käse. Wer in normalen Käse fällt, wird kein Held, sondern Abendessen. | The vat is open, but my cheese is just normal cheese. Whoever falls into normal cheese doesn't become a hero, but dinner. |
| `W4_FABR_MAX_0370` | Max | Ohne Umhang in den Bottich? Dann bin ich nur ein Junge voller Käse. Und das war ich im Grunde vorher schon. | Into the vat without a cape? Then I'm just a boy covered in cheese. And basically I was that before. |
| `W4_WERB_WER_0010` | Dr. Werbepause | Und JETZT! Der Couch-Magnet 3000! Sie setzen sich hin und stehen NIE WIEDER AUF! Nur heute! Nur hier! Nur SIE! | And NOW! The Couch Magnet 3000! You sit down and NEVER GET UP AGAIN! Only today! Only here! Only YOU! |
| `W4_WERB_MAX_0020` | Max | Ein Produkt, das mich aufs Sofa klebt. Das ist kein Angebot, das ist mein Lebenslauf. | A product that glues me to the sofa. That's not an offer, that's my CV. |
| `W4_WERB_WER_0030` | Dr. Werbepause | Ein Zuschauer! Ein ECHTER! Bleiben Sie dran! Nächste Folge in 5 … 4 … | A viewer! A REAL one! Stay tuned! Next episode in 5 … 4 … |
| `W4_WERB_MAX_0040` | Max | Ich kann mich nicht bewegen, wegen dem Countdown. Das kenn ich: Nach der dritten Folge kann sich keiner mehr bewegen. | I can't move, because of the countdown. I know this one: after the third episode nobody can move any more. |
| `W4_WERB_PIX_0050_2` | Pixel | Zu Hause nennst du das Freitagabend. Ich nenne es den Moment, in dem ich mein Abendessen selbst suchen muss. | At home you call that Friday night. I call it the moment I have to find my own dinner. |
| `W4_WERB_WER_0060` | Dr. Werbepause | Geben Sie mir Ihr Handy! Dann machen wir da weiter! Nächste Folge in 5 … 4 … oh. Akku leer. Wie unprofessionell. | Give me your phone! Then we'll carry on there! Next episode in 5 … 4 … oh. Battery dead. How unprofessional. |
| `W4_WERB_WER_0062` | Dr. Werbepause | Geben Sie mir Ihr Handy! Dann machen wir da weiter! … Sie haben keins? | Give me your phone! Then we'll carry on there! … You haven't got one? |
| `W4_WERB_MAX_0130` | Max | Pause gegen den Countdown. Die Zahl steht still, aber der Jingle spielt weiter, und ich stehe auch. Und zwar fest. | Pause against the countdown. The number stands still, but the jingle keeps playing, and I'm standing still too. Stuck. |
| `W4_WERB_MAX_0150` | Max | Untertitel bei Werbepause: „Kaufen. Kaufen. Hat er ein Handy? Kaufen.“ Er denkt in Preisschildern. | Subtitles on Adbreak: "Buy. Buy. Does he have a phone? Buy." He thinks in price tags. |
| `W4_WERB_MAX_0220` | Max | Eine Taste mit Lupe und Wellen: Sendersuchlauf. | A button with a magnifying glass and waves: channel search. |
| `W4_WERB_NAR_0230` | Erzähltext | Ein Amboss fällt vom Himmel und schlägt eine Handbreit neben Werbepause ein. | An anvil falls from the sky and lands a hand's width from Adbreak. |
| `W4_WERB_MAX_0240` | Max | Knapp daneben. Im Comic trifft der Amboss nur Leute, die es nicht verdient haben. Das ist eine Regel, und Pixel kann sie bestätigen. | Just missed. In comics the anvil only hits people who don't deserve it. That's a rule, and Pixel can confirm it. |
| `W4_WERB_MAX_0260` | Max | Vier Bilder: Wanduhr oben, Sprechblase unten, Schurke mittendrin. | Four frames: clock at the top, speech bubble at the bottom, villain in the middle. |
| `W4_WERB_MAX_0270_2` | Max | Und er ist noch sauber. Das ist der Anfang. | And he's still clean. That's the beginning. |
| `W4_WERB_MAX_0300_2` | Max | Daneben ein Held mit Käsekrone. Das ist das Ende, und zwar das gute. | Next to it a hero with a cheese crown. That's the ending, the good one. |
| `W4_WERB_PIX_0310_2` | Pixel | Wer Uhren lesen kann, braucht keine Geschichte. Ich lese die Uhr übrigens am Napf, auf die Minute genau. | Anyone who can read a clock does not need a story. I read the clock at my food bowl, by the way, to the minute. |
| `W4_WERB_NAR_0320` | Erzähltext | Falsche Folge: Der Mini-Comic spielt ab. | Wrong order: the mini-comic plays. |
| `W4_WERB_MAX_0350` | Max | Noch mal, und diesmal lese ich die Uhr: zwölf, eins, zwei, drei. So schwer kann das ja nicht sein. | Again, and this time I'll read the clock: twelve, one, two, three. It can't be that hard. |
| `W4_WERB_NAR_0360` | Erzähltext | Richtige Folge: Der Schurke lacht, der Held springt, es knallt im Bottich. | Right order: the villain laughs, the hero jumps, there's a bang in the vat. |
| `W4_WERB_MAX_0370` | Max | Die Helden gewinnen, wegen mir. Wegen einer Banane, einem Käse und einer Wanduhr. Das steht in keinem Comic, aber ab jetzt schon. | The heroes win, because of me. Because of a banana, a cheese and a wall clock. That's not in any comic, but it is now. |
| `W4_WERB_MAX_0405` | Max | Auf dem Podest ist ein runder Abdruck, da stand der Couch-Magnet. Sogar sein Staub wirkt verkaufsfördernd. | There's a round mark on the podium, that's where the Couch Magnet stood. Even its dust looks good for sales. |
| `W4_WERB_MAX_0410` | Max | Eine Kamera auf drei Beinen mit rotem Licht. Sie nimmt auf, und zwar ununterbrochen. So wie heute einfach alles. | A camera on three legs with a red light. It's recording, non-stop. Like everything these days. |
| `W4_WERB_MAX_0430` | Max | Eine Palme aus Plastik im Topf. Sie wirbt für einen Urlaub, den hier noch nie einer hatte. | A plastic palm tree in a pot. It's advertising a holiday nobody here has ever had. |
| `W4_WERB_MAX_0435` | Max | An der Palme hängt noch das Preisschild. Sie ist im Angebot, und zwar für immer. | The price tag is still on the palm. It's on special offer, forever. |
| `W4_WERB_MAX_0440` | Max | Eine Klappe am Boden: „Szene 1, Take 400“. Er hat den Spot vierhundertmal gedreht. Oder einmal und dann nie wieder aufgehört. | A clapperboard on the floor: "Scene 1, Take 400". He shot the ad four hundred times. Or once and then never stopped. |
| `W4_WERB_MAX_0450` | Max | Regenbogenstreifen im Hintergrund, grell, laut und bunt. Das ist ein Pop-up, das man nicht wegklicken kann. | Rainbow stripes in the background, garish, loud and colourful. It's a pop-up you can't click away. |
| `W4_WERB_MAX_0460` | Max | Dr. Werbepause: ein Anzug aus Aufklebern, ein Megafon und ein Schild ohne Text. | Dr. Adbreak: a suit made of stickers, a megaphone and a sign without text. |
| `W4_WERB_MAX_0465` | Max | Auf einem Aufkleber an seinem Ärmel steht: „Sind Sie noch da?“ Er fragt das alle paar Minuten. Auch sich selbst. | A sticker on his sleeve says: "Are you still watching?" He asks that every few minutes. Himself too. |
| `W4_WERB_MAX_0485` | Max | Vier. Drei. Ich drücke nichts. Zwei. Ich bin stark. Eins. Ich bin sehr stark. Glaube ich. | Four. Three. I'm not pressing anything. Two. I'm strong. One. I'm very strong. I think. |
| `W4_EMPF_NAR_0010` | Erzähltext | Sendersuchlauf: Alle Sender flackern durchs Bild, dann rastet ein goldener Kanal ein: 999. | Channel search: every channel flickers across the screen, then a golden channel clicks into place: 999. |
| `W4_EMPF_MAX_0070` | Max | Wie komme ich nach oben? | How do I get upstairs? |
| `W4_EMPF_EMP_0100` | Empfangsdame | Sicherheit. Sie stehen da. Das ist ihr Job. Sie sind sehr gut darin. | Security. They stand there. That's their job. They're very good at it. |
| `W4_EMPF_MAX_0150` | Max | Untertitel: „Kaugummi ist alt. Code ist 1988. Wie immer. Wie sein Dienstantritt. Der Mann wechselt nie etwas. Nicht mal die Zahl.“ | Subtitles: "Gum's gone stale. Code is 1988. As always. Like when he started. The man never changes anything. Not even the number." |
| `W4_EMPF_SIC_0180` | Sicherheitsmann | Halt. Kein Zutritt. Weder mit Code noch ohne. | Stop. No entry. Not with a code, not without. |
| `W4_EMPF_MAX_0230` | Max | Untertitel beim Sicherheitsmann: „Mhm.“ Er denkt genau das, was er sagt. Beneidenswert. | Subtitles on the security man: "Mhm." He thinks exactly what he says. Enviable. |
| `W4_EMPF_MAX_0240` | Max | Falscher Code. Das Feld piept, und die beiden Schränke gucken mich an, als hätte ich im Aufzug gefurzt. | Wrong code. The keypad beeps, and the two wardrobes look at me as if I'd farted in the lift. |
| `W4_EMPF_MAX_0250` | Max | Ein Porträt in Gold: Zappmann mit Sonnenbrille. Messingschild: „Intendant seit 1988. Davor: siehe Kellerarchiv.“ | A portrait in gold: Zappmann in sunglasses. Brass plaque: "Director general since 1988. Before that: see cellar archive." |
| `W4_EMPF_PIX_0260` | Pixel | Und wer so etwas auf Band hat, gewinnt. | And whoever has that sort of thing on tape wins. |
| `W4_EMPF_MAX_0270` | Max | Ein kaputtes Radio. Das Fernsehen hat es erwischt, ganz klassischer Fall. | A broken radio. Television got it, classic case. |
| `W4_EMPF_PIX_0285` | Pixel | Eine Platte heißt „Sommer am Kanal“. Das war ein Hit, ich weiß es genau. | One record is called "Summer by the Channel". That was a hit, I know it for certain. |
| `W4_EMPF_MAX_0310` | Max | Ein goldenes Logo ohne Schrift. Die Marke ist so bekannt, dass sie keinen Namen mehr braucht. Oder niemand hat sich einen ausgedacht. | A golden logo with no text. The brand is so famous it doesn't need a name any more. Or nobody thought of one. |
| `W4_EMPF_MAX_0335` | Max | An der Tür steht: „Nur für Personal.“ Darunter, gekratzt: „Und für Vergessene.“ | The door says: "Staff only." Underneath, scratched: "And the forgotten." |
| `W4_ARCH_MAX_0030` | Max | Ein Auge auf einem Stiel, zwischen den Bändern. Es blinzelt mich an, und ich blinzle zurück. Jetzt haben wir was gemeinsam. | An eye on a stalk, between the tapes. It blinks at me, and I blink back. Now we've got something in common. |
| `W4_ARCH_MAX_0040` | Max | Regale voller Bänder ohne Beschriftung: abgesetzt, vergessen, unbenannt. Das Archiv ist eine Warteliste für nichts. | Shelves full of unlabelled tapes: cancelled, forgotten, nameless. The archive is a waiting list for nothing. |
| `W4_ARCH_MAX_0070` | Max | Da ragt ein Band heraus. Handschrift auf dem Etikett: „Zappis Puppenstube, 1977“. | There's a tape sticking out. Handwriting on the label: "Zappi's Dollhouse, 1977". |
| `W4_ARCH_MAX_0080` | Max | Zappis Puppenstube. Davon haben Opas Lampen erzählt: seine erste Sendung, die keiner gesehen hat. Die nehm ich mit. | Zappi's Dollhouse. Grandpa's lights told me about it: his first show, the one nobody saw. I'm taking it. |
| `W4_ARCH_PIX_0100` | Pixel | Seine ganze Vergangenheit auf einer Kassette, und ich halte sie in der Pfote. Das ist ein Trumpf. | His entire past on one cassette, and I am holding it in my paw. That is a trump card. |
| `W4_ARCH_MAX_0110` | Max | Pause. Die Wände stehen, und das Auge blinzelt nicht mehr. Das ist ein Standbild aus einem Film, den ich nie zu Ende geguckt hab. | Pause. The walls stop, and the eye stops blinking. It's a freeze frame from a film I never finished watching. |
| `W4_ARCH_MAX_0130` | Max | Das Drehbuch des Erzählers in die Presse? Nein. Er kann es zwar auswendig, aber so grausam bin ich nicht. | The narrator's script in the compactor? No. He knows it by heart, but I'm not that cruel. |
| `W4_STUD_ZAP_0030` | Zappmann | Alles zu seiner Zeit. Erst das Angebot. Setz dich, Max. Das Sofa ist warm. Es ist immer warm. | All in good time. First, the offer. Sit down, Max. The sofa's warm. It's always warm. |
| `W4_STUD_NAR_0100` | Erzähltext | Albtraum: Max sitzt auf Opas Sofa im Wohnzimmer. Die Polster wachsen an seinen Beinen hoch, Federn umschlingen die Arme, die Fernbedienung liegt lose in der Hand. Der Fernseher zeigt Max, der zusieht, wie Max zusieht. | Nightmare: Max sits on Grandpa's sofa in the living room. The cushions creep up his legs, springs wrap around his arms, the remote lies loose in his hand. The TV shows Max watching Max watching. |
| `W4_STUD_MAX_0110` | Max | Ich kann nicht aufstehen. Ich will auch nicht. Das ist das Schlimme. | I can't get up. I don't want to, either. That's the bad part. |
| `W4_STUD_ZAP_0150` | Zappmann | Für immer. Das ist der Deal. Immer ist hier nicht lang. Immer ist nur bis zum Sendeschluss, und den habe ich abgeschafft. | Forever. That's the deal. Forever isn't long here. Forever only lasts until closedown, and I've abolished closedown. |
| `W4_STUD_NAR_0230` | Erzähltext | Bild-in-Bild: Links die Zappmann-Show, rechts läuft das Archivband. | Picture-in-picture: on the left, the Zappmann Show; on the right, the archive tape. |
| `W4_STUD_PIX_0320` | Pixel | Ich sage jetzt nichts. Das ist mein Beitrag. Er ist größer, als er aussieht. | I am not saying anything now. That is my contribution. It is bigger than it looks. |
| `W4_STUD_NAR_0330` | Erzähltext | Die Quotenanzeige über der Bühne beginnt zu fallen: 99 … 87 … 63. Zappmann sieht hin. | The ratings display above the stage starts to drop: 99 … 87 … 63. Zappmann looks up at it. |
| `W4_STUD_NAR_0360` | Erzähltext | Alle Sender laufen gleichzeitig: Gerd verkauft, die Lachkonserve lacht, der Löwe brüllt, die Zombies tanzen, WRRUMM. Die Quote fällt auf null. Zappmann senkt die Arme, setzt sich und legt das Gesicht in die Hände. | Every channel plays at once: Gerd is selling, the laugh track is laughing, the lion roars, the zombies dance, VROOOM. The ratings drop to zero. Zappmann lowers his arms, sits down and buries his face in his hands. |
| `W4_STUD_ZAP_0370` | Zappmann | Null. Niemand. Nicht mal ich. | Zero. Nobody. Not even me. |
| `W4_STUD_MAX_0435` | Max | Sie liegt warm in der Hand, als hätte sie jemand stundenlang festgehalten. Zappmann wahrscheinlich, ohne einmal loszulassen. | It feels warm in my hand, as if someone held on to it for hours. Zappmann, probably, without letting go once. |
| `W4_STUD_PIX_0440_2` | Pixel | Ich bin … beeindruckt. Das wird nicht wieder vorkommen, weder das Beeindrucktsein noch das Zugeben. | I am … impressed. It will not happen again, neither the being impressed nor the admitting it. |
| `W4_STUD_MAX_0460` | Max | Die Goldene hat eine rote Taste. Opa würde sagen: Nicht drücken. Ich drück sie auch nicht. Noch nicht. | The Golden one has a red button. Grandpa would say: don't press it. I'm not pressing it. Not yet. |
| `W4_STUD_MAX_0530` | Max | Untertitel: „Quote, Quote, Quote.“ Er denkt in Zahlen und hört mir gar nicht zu. Ich muss ihn erst anhalten. | Subtitles: "Ratings, ratings, ratings." He thinks in numbers and isn't listening to me at all. I have to stop him first. |
| `W4_STUD_MAX_0610` | Max | Eine Wand aus kleinen Fernsehern, und auf jedem läuft was anderes. Zu Hause hab ich das alles auf einem Bildschirm, und es heißt Startseite. | A wall of little TVs, and each one's showing something different. At home I've got all that on one screen, and it's called the home page. |
| `W4_STUD_MAX_0620` | Max | Ein Applaus-Schild. Wenn es leuchtet, klatscht ein Band. Das ist das Publikum, das er verdient hat. | An applause sign. When it lights up, a tape claps. That's the audience he deserves. |
| `W4_STUD_MAX_0625` | Max | Das Schild flackert auf, obwohl keiner was gemacht hat. Bei mir zu Hause ist es genau umgekehrt: Ich mach was, und keiner klatscht. | The sign lights up although nobody did anything. At my place it's exactly the other way round: I do something, and nobody claps. |
| `W4_STUD_WET_0650` | Wettkandidat | Ocker. Nein. Siena. Nein, das ist … Fleischfarben. Ich bin mir sicher. | Ochre. No. Sienna. No, that's … flesh tone. I'm sure of it. |
| `W4_STUD_MAX_0665` | Max | Er grinst, als hätte er die Antwort schon, bevor ich frage. Ich frag gar nichts. Er grinst weiter. | He grins as if he had the answer before I even ask. I don't ask anything. He keeps grinning. |
| `W4_STUD_MAX_0690` | Max | Das Drehbuch des Erzählers in der Zentrale: „Das Männchen erreicht das oberste Stockwerk. Es wird nicht gefeiert. Es wird gesendet.“ | The narrator's script in the control room: "The little man reaches the top floor. He is not celebrated. He is broadcast." |
| `W4_STUD_MAX_0695` | Max | Weiter unten: „Das Männchen hat Durst.“ Durchgestrichen. Daneben: „Unwichtig.“ Ich hab trotzdem Durst. | Further down: "The little man is thirsty." Crossed out. Next to it: "Irrelevant." I'm still thirsty. |
| `W4_TAST_MAX_0040` | Max | Untertitel beim Vater: „Kekse. Kekse. Ist der Chef da? Kekse.“ Er ist ein einfacher Mann. | Subtitles on the father: "Biscuits. Biscuits. Is the boss here? Biscuits." He's a simple man. |
| `W4_TAST_MAX_0050` | Max | Untertitel beim Sohn: „Pizza. Pizza. Skaten. Pizza.“ Wir wären bestimmt Freunde geworden. | Subtitles on the son: "Pizza. Pizza. Skating. Pizza." We'd definitely have been friends. |
| `W4_TAST_MAX_0090` | Max | Untertitel bei der Hyäne: „Nicht lachen. Nicht lachen. Fondue. NICHT LACHEN.“ Interessant. | Subtitles on the hyena: "Don't laugh. Don't laugh. Fondue. DON'T LAUGH." Interesting. |
| `W4_TAST_MAX_0100` | Max | Untertitel beim Erzähler: „Leise. Leiser. Noch leiser. Perfekt.“ Der Mann denkt im Flüsterton. | Subtitles on the narrator: "Quiet. Quieter. Even quieter. Perfect." The man thinks in a whisper. |
| `W4_TAST_MAX_0110` | Max | Untertitel beim Kommissar: „Eine Frage hätte ich noch. Welche? Egal. Eine.“ | Subtitles on the inspector: "Just one more thing. Which thing? Doesn't matter. One." |
| `W4_TAST_MAX_0120` | Max | Untertitel beim Zombie: „…“ Gar nichts, nicht mal Hunger. Die sind einfach nur gut choreografiert. | Subtitles on the zombie: "…" Nothing at all, not even hunger. They're just well choreographed. |
| `W4_TAST_MAX_0130` | Max | Untertitel bei Flimmer: lauter Schnee. Sogar seine Gedanken rauschen. | Subtitles on Flimmer: pure snow. Even his thoughts are static. |
| `W4_TAST_PIX_0140_2` | Pixel | Ich sage es dir die ganze Zeit, ungefragt und in ganzen Sätzen. Spar dir die Taste für jemanden, der Geheimnisse hat. | I tell you all the time, unasked and in full sentences. Save the button for someone with secrets. |
| `W4_TAST_MAX_0160_2` | Max | Dann fällt der Amboss wieder runter, und Pixel irgendwie auch. | Then the anvil falls back down, and Pixel sort of does too. |
| `W4_TAST_MAX_0180` | Max | Untertitel bei Wilma: „Die Jungs. Immer die Jungs. Ich mach alles allein.“ Sie hat recht. | Subtitles on Wilma: "The boys. Always the boys. I do everything myself." She's right. |
| `W4_TAST_MAX_0190` | Max | Untertitel beim Fledermann: „Blut im Kopf. Blut im Kopf. Es war so teuer.“ | Subtitles on Fledermann: "Blood in my head. Blood in my head. It was so expensive." |
| `W4_TAST_MAX_0200` | Max | Sendersuchlauf: Alles flackert, und der Kanal mit dem Goldrand blinkt kurz auf. | Channel search: everything flickers, and the channel with the gold frame blinks briefly. |
| `W4_TAST_MAX_0210` | Max | Untertitel bei Gerd im Gespräch über Zappmann: „Nicht über den Keller reden. Nicht über die Puppen reden.“ Welche Puppen? | Subtitles on Gerd while we talk about Zappmann: "Don't talk about the cellar. Don't talk about the puppets." What puppets? |
| `W4_TAST_MAX_0220` | Max | Pause im Testbild? Hier steht sowieso schon alles. Das Testbild ist im Grunde eine einzige Pause. | Pause on the test card? Everything here is standing still anyway. The test card is basically one big pause. |
| `W4_PIXM_PIX_0010_2` | Pixel | Ich bin jetzt offenbar im Angebot, und zwar deutlich unter Wert. Das kränkt mich mehr als das Streicheln. | Apparently I am on special offer now, and well below value. That hurts more than the stroking. |
| `W4_PIXM_PIX_0040_2` | Pixel | Er hat keine Follower, und ich habe auch keine. Das verbindet, aber nicht genug für ein Skateboard. | He has no followers, and neither do I. That is a bond, but not enough of one for a skateboard. |
| `W4_PIXM_PIX_0110_2` | Pixel | Drei Flamingos sind im Grunde ein Gruppenchat mit Beinen, und ich wurde gerade hinausgeworfen. | Three flamingos are basically a group chat with legs, and I have just been kicked out. |
| `W4_PIXM_PIX_0120` | Pixel | Er hat mich hochgehoben und mit mir getanzt. | He picked me up and danced with me. |
| `W4_PIXM_PIX_0170` | Pixel | Das Seil der Wahrheit. Ich gebe zu: Ich mag Max. Ein bisschen. | The rope of truth. I admit it: I like Max. A little. |
| `W4_PIXM_PIX_0180` | Pixel | Er hat mir einen Aufkleber verpasst: „Nur heute.“ | He stuck a sticker on me: "Today only." |
| `W4_PIXM_PIX_0200` | Pixel | Er hat mich hochgehoben, durchsucht und wieder abgestellt, ohne ein einziges Wort. | He picked me up, searched me and put me down again, without a single word. |
| `W4_INV_MAX_0010` | Max | Ein Bettlaken mit zwei Löchern. Der erste Entwurf vom Fledermann. Zwei Löcher, null Schirme. | A bedsheet with two holes. Fledermann's first draft. Two holes, zero umbrellas. |
| `W4_INV_MAX_0030` | Max | Ein Videoband aus dem Kellerarchiv: „Zappis Puppenstube, 1977.“ Ich halte es wie ein rohes Ei. Wenn das Band reißt, hab ich nichts. | A videotape from the cellar archive: "Zappi's Dollhouse, 1977." I'm holding it like a raw egg. If the tape snaps, I've got nothing. |
| `W4_ABS_GER_0010` | Gerd Glück | Das war's für heute! Bleiben Sie dran! Nein, wirklich, bleiben Sie dran. Ich habe keine Fragen mehr übrig! | That's all for today! Stay tuned! No, really, stay tuned. I've got no questions left! |
| `W4_ABS_GER_0020` | Gerd Glück | Kein Gespräch mehr im Topf! Aber dieses Lächeln! Das gibt's gratis! Immer! | No more chat in the pot! But this smile! That's free! Always! |
| `W4_ABS_SOH_0080` | Sitcom-Sohn | Cool. Also … cool. Mehr hab ich nicht. Echt nicht. | Cool. So … cool. That's all I've got. Seriously. |
| `W4_ABS_KOM_0090` | Kommissar | Ich hätte da noch eine Frage. Nein. Doch nicht. Das ist neu für mich. Ich fühle mich ganz leer. | There's just one more thing. No. Actually, there isn't. That's new for me. I feel quite empty. |
| `W4_ABS_AGE_0120` | FBI-Agent | Ich habe alles gesagt. Was ich nicht gesagt habe, ist geheim. Auch vor mir. | I've said everything. What I haven't said is classified. Even from me. |
| `W4_ABS_SIE_0130` | Super-Siegfried | Ich habe dir alles gesagt. Jetzt muss ich die Stadt retten. Oder mich hinlegen. Eins von beiden. | I've told you everything. Now I have to save the city. Or lie down. One of the two. |
| `W4_ABS_FLE_0150` | Fledermann | Ich habe alles gesagt! Mit Würde! Kopfüber! Jetzt muss ich zurück in die Nacht! Sie fängt gleich an. Irgendwann. | I've said everything! With dignity! Upside down! Now I must return to the night! It starts soon. At some point. |
| `W4_ABS_WIL_0180` | Wonder-Wilma | Mehr gibt's nicht. Ich hab noch drei Jungs zu retten. Vor sich selbst. | That's all there is. I've still got three boys to rescue. From themselves. |
| `W4_ABS_EMP_0190` | Empfangsdame | Ich habe Ihnen alles gesagt, was ich nicht sagen darf. Also nichts. Guten Tag. | I've told you everything I'm not allowed to tell you. So, nothing. Good day. |
| `W4_ABS_EMP_0200` | Empfangsdame | Ich kaue. Ich warte. Ich rede nicht mehr. Das ist mein Service. | I chew. I wait. I'm done talking. That's my customer service. |
| `W4_ZURF_GER_0030` | Gerd Glück | Nicht wegzappen! Oder doch! Aber mit Gefühl! | Don't zap away! Or do! But with feeling! |
| `W4_ZURF_KOM_0090` | Kommissar | Eine Frage hätte ich noch. Aber nicht jetzt. Jetzt stehe ich. | There's just one more thing. But not now. Now I'm standing. |
| `W4_ZURF_PIX_0100` | Pixel | Die Flamingos reden über deine Schuhe. Und zwar nicht gut. | The flamingos are talking about your shoes. And not nicely. |
| `W4_ZURF_ZOM_0110` | Zombie | Uuh. Uh-uh. Uuh. | Uuh. Uh-uh. Uuh. |
| `W4_ZURF_PIX_0140` | Pixel | Die Tür ist immer noch zu. Sie wird nicht aufgehen, weil du sie anstarrst. Glaub mir, ich starre beruflich. | The door is still shut. It will not open because you stare at it. Trust me, I stare professionally. |
| `W4_ZURF_SIE_0170` | Super-Siegfried | Zzz. Katze. Baum. Zzz. | Zzz. Cat. Tree. Zzz. |
| `W4_ZURF_NAR_0200` | Erzähltext | Der Unfall passiert. Wieder. Niemand ist überrascht. | The accident happens. Again. Nobody is surprised. |
| `W4_ZURF_PIX_0230_2` | Pixel | Das heißt: Beeil dich. Oder es hat etwas im Auge, was bei einem Auge ein ernstes Problem wäre. | That means: hurry up. Or it has got something in its eye, which for an eye would be a serious problem. |
| `W4_HINT_PIX_0020` | Pixel | Wechsel zu mir. Dann sieht die Welt endlich so aus, wie sie sein sollte: grau, ruhig und sortierbar. | Switch to me. Then the world finally looks the way it should: grey, calm and sortable. |
| `W4_HINT_PIX_0030` | Pixel | Als ich: Balken von hell nach dunkel ziehen, links hell, rechts dunkel. Dann kommt ein Sender. Leider der mit den Zähnen. | As me: drag the bars from light to dark, light on the left, dark on the right. Then a channel comes in. Sadly the one with the teeth. |
| `W4_HINT_PIX_0040` | Pixel | Der Mann mit den Zähnen stellt Fragen über die letzten drei Welten. | The man with the teeth asks questions about the last three worlds. |
| `W4_HINT_PIX_0050` | Pixel | Schwert, Krokodil, Nudeln. Mehr sage ich nicht. Das reicht für jeden, der wach war. | Sword, crocodile, noodles. That is all I am saying. It is enough for anyone who was awake. |
| `W4_HINT_PIX_0060` | Pixel | Gerhard, das Krokodil, Vier. In der Reihenfolge. Falsch antworten kostet nichts außer Würde. | Gerald, the crocodile, Four. In that order. A wrong answer costs nothing but dignity. |
| `W4_HINT_PIX_0080` | Pixel | Wer mit dir redet, wenn du umschaltest, kommt mit. Jedenfalls, wer Spuren folgt. Flimmer hat das gesagt. Du hast genickt. | Whoever is talking to you when you switch channels comes along. At least someone who follows clues does. Flimmer said so. You nodded. |
| `W4_HINT_PIX_0090` | Pixel | Benutz erst die Keksdose in der Küche. Der Vater sagt dir, was für Besuch er erwartet. | Try the biscuit tin in the kitchen first. The father will tell you what sort of visitor he expects. |
| `W4_HINT_PIX_0140_2` | Pixel | Ich bin eine Katze, wie dir vielleicht aufgefallen ist. Ich sage das ungern so deutlich, es nimmt dem Ganzen die Spannung. | I am a cat, as you may have noticed. I do not like saying it so plainly, it takes the suspense out of things. |
| `W4_HINT_PIX_0170` | Pixel | Der Erzähler hat ein Drehbuch. Darin steht, was um 20:15 passiert ist. Er gibt es nicht her. Mir schon. Also: nicht freiwillig. | The narrator has a script. It says what happened at 8:15. He will not hand it over. He will to me. Not voluntarily, though. |
| `W4_HINT_PIX_0200` | Pixel | Schalte zu Gerd Glück und frag ihn, wer um Viertel nach acht in seinem Studio stand. Er redet gern. Über alles. Besonders über sich. | Switch over to Gerd Glück and ask him who was in his studio at quarter past eight. He likes talking. About everything. Especially himself. |
| `W4_HINT_PIX_0520` | Pixel | Glücksrad, Frage an Gerd: Wer war gestern um Viertel nach acht hier? | Lucky Wheel, question for Gerd: who was here yesterday at quarter past eight? |
| `W4_HINT_PIX_0520_2` | Pixel | Er sagt: der Geier, live. Dann steht es im Notizbuch. | He says: the vulture, live. Then it is in the notebook. |
| `W4_HINT_PIX_0530` | Pixel | Programmzeitschrift auf, „Mitternachts-TV: Friedhofs-Funk“ anklicken. Die Uhr springt mit, du stehst auf dem Friedhof. | Open the TV guide, click "Midnight TV: Graveyard Funk". The clock jumps along, and you are standing in the graveyard. |
| `W4_HINT_PIX_0240_2` | Pixel | Dann stehen sie gleichzeitig auf. Dann tanz gegen den Takt, und zwar absichtlich schlecht. Das kannst du. | Then they all get up at once. Then dance against the beat, and badly, on purpose. You can do that. |
| `W4_HINT_PIX_0290` | Pixel | Eine Lichterkette mit Buchstaben, die von allein blinkt. Jemand will reden. Rede zurück. Mit Birnen. | Fairy lights with letters that blink on their own. Someone wants to talk. Talk back. With bulbs. |
| `W4_HINT_PIX_0300` | Pixel | Benutze die Kette und frag alles, was du fragen kannst. Vor allem nach dem Mann im Sakko. | Use the lights and ask everything you can. Especially about the man in the jacket. |
| `W4_HINT_PIX_0540` | Pixel | Benutze die Kette und wähl jede Nachricht: Hallo, wer ist Zappmann, woher weißt du das. | Use the lights and pick every message: hello, who is Zappmann, how do you know that. |
| `W4_HINT_PIX_0650` | Pixel | Bananenschale: Sitcom, dann Mitternachts-TV, dann Comic. | Banana peel: sitcom, then Midnight TV, then comic. |
| `W4_HINT_PIX_0480` | Pixel | Untertitel auf die Dame: 1988. Code tippen, dann kommen die beiden Schränke, und für die hast du Pause. | Subtitles on the lady: 1988. Type the code, then the two wardrobes come, and for them you have Pause. |
| `W4_HINT_PIX_0510` | Pixel | Pause, Adapter mit Band, Stumm, Untertitel, Sendersuchlauf. In der Reihenfolge. Falsche Tasten kosten nichts, außer dass er sich bedankt. | Pause, adapter with tape, Mute, Subtitles, Channel search. In that order. Wrong buttons cost nothing, except that he thanks you. |

**Durchgang E abgeschlossen.**

## Durchgang F · Zwischenspiele 1 bis 3

`4_sprache/6_ZS_de_en.csv` · 318 Blasen, davon 14 Erzähltext.

### 1. Zusammenfassung

Am Dachboden fallen die erklärten Nachsätze stärker auf, weil Pixel dieselben Gegenstände bei jeder Rückkehr neu bewertet. Besonders deutlich wird das am Eierkarton und bei seiner Abwägung über den Ketchup. Im Englischen schwankt der Gerätename und beim Hundekuchen ist der Wechsel von Menschengebäck zu Tierfutter schwerer zu hören. Geschätzter Anteil mit hörbar schablonenhaftem Ton auf Deutsch 4–6 %, auf Englisch 4–7 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ZS1_DACH_PIX_0324` | DE + EN | DE „Ein Ei. Drei Minuten, weich, mit Salz. Ich sage das nicht als Drohung. Ich sage das als Vision.“<br>EN “An egg. Three minutes, soft, with salt. I am not saying that as a threat. I am saying it as a vision.” | 2, 3 | mittel | Zwei identische Ansagen über das eigene Sprechen lassen „Vision“ als abstrakte Schlusspointe übrig. Man kann Pixels Drohung an seiner sehr genauen Vorstellung vom Frühstück hören. | DE „Ein Ei. Drei Minuten, dann ist es weich. Ein wenig Salz dazu. Weshalb guckst du so? Ich darf mir mein Frühstück doch wohl ausmalen.“ EN “An egg. Three minutes will do it nicely. A little salt. Why that look? Surely I may picture my own breakfast in peace.” |
| `ZS2_DACH_PIX_0596_2` | DE + EN | DE „Dann fällt eine mehr nicht auf. Ich sehe darin weder Chance noch Problem, und das will bei Ketchup etwas heißen.“<br>EN “One more will not stand out. I see neither a chance nor a problem in it, and with ketchup that means something.” | 1, 2, 3, 4 | mittel | „weder Chance noch Problem“ und „neither a chance nor a problem“ klingen nach einer Risikobewertung. In der vorigen Blase vermutet Pixel eine Welt voller Soßen. Seine Gelassenheit gegenüber dem sonst verdächtigen Ketchup ist die Pointe. | DE „Eine Soße mehr fällt dort kaum auf. Der Ketchup darf meinetwegen mit. Du wirst mich diesen Satz selten sagen hören.“ EN “One more sauce should pass unnoticed there. The ketchup may come, as far as I am concerned. You will seldom hear me say that.” |
| `ZS3_DACH_PIX_0530` | EN | DE „Hundekuchen. In einer Kekstüte. Ich habe sie gesehen, als sie Kekse waren.“<br>EN “Dog biscuits. In a biscuit bag. I saw them when they were biscuits.” | 5, 6 | mittel | „biscuits … biscuit … biscuits“ verdeckt, was am Gegenstand inzwischen anders ist. Pixel hat die Kekse noch vor ihrer Verwandlung in Hundefutter gesehen. | Dog biscuits. In a biscuit bag. I saw them back when they were fit to serve to people. |
| `ZS1_DACH_MAX_0640` | EN | DE „Moment. Du hast mir Post in die Antike geschickt? Wie soll das denn bitte gehen?“<br>EN “Hang on. You sent me post to antiquity? How is that even supposed to work?” | 2, 4 | mittel | „sent me post to antiquity“ klingt wie eine bibliografische Angabe. Max versteht nicht, wie Opa die Adresse in der Vergangenheit erreicht hat. | Hang on. You posted me something thousands of years in the past? How did you get the post to go back in time? |
| `ZS1_DACH_OPA_0390` | EN | DE „Ein Werk. Ein großes, dunkles, warmes Werk. Mehr sage ich nicht, sonst geht es nicht auf.“<br>EN “A work. A great, dark, warm work. I'm not saying more, or it'll fall flat.” | 4, 5 | mittel | „A work“ folgt dem deutschen Substantiv, ohne Opas Feierlichkeit zu treffen. „fall flat“ lässt sich mit einem Kuchen verbinden. Den Doppelsinn zwischen Geheimplan und Backen erst am Schluss andeuten. | A masterpiece in the making. Great and dark and warm. Can’t tell you any more or the whole thing might fall flat. |
| `ZS1_DACH_MAX_0474` | EN | DE „Opa starrt auf den Zapp-O-Mat, als könnte er ihn mit Blicken auf den richtigen Kanal zwingen.“<br>EN “Grandpa stares at the Zapp-O-Mat as if he could glare it onto the right channel.” | 7 | mittel | Der deutsche Gerätename ist in die englische Aufnahme gerutscht. Auf dem Hotspot und bei der Vorstellung durch Opa steht „Zap-O-Matic“. | Grandpa stares at the Zap-O-Matic as if he could glare it onto the right channel. |
| `ZS1_DACH_PIX_0485` | EN | DE „Die Tasche packt sich nicht von allein. Ich habe es getestet: Ich habe mich danebengesetzt und gewartet.“<br>EN “The bag won't pack itself. I tested it: I sat right next to it and waited.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | The bag will not pack itself. I tested it: I sat right next to it and waited. |
| `ZS2_DACH_PIX_0530` | EN | DE „Eine geflügelte Sandale. Nur eine, und ausgerechnet die, mit der du zum Religionsgegenstand wurdest.“<br>EN “A winged sandal. Just the one, and of course it's the one that turned you into a religious object.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | A winged sandal. Just the one, and of course it is the one that turned you into a religious object. |
| `ZS3_DACH_MAX_0470` | EN | DE „Das klingt nach einem Plan mit Stufen, Opa. Und ich weiß nicht, ob ich alle kennenlernen will.“<br>EN “That sounds like a plan with stages, Grandpa. And I'm not sure I want to meet all of them.” | 2, 4 | niedrig | „meet all of them“ macht die Phasen unversehens zu Personen. „steps“ lässt sich auch im knappen Anschluss von Pixel aufgreifen. | Sounds like quite a few steps to this plan, Grandpa. Not sure I want to find out what every single one involves. |
| `ZS3_DACH_PIX_0480` | EN | DE „Mit Stufen. Und einer Ofentür.“<br>EN “With stages. And an oven door.” | 2, 7 | niedrig | Pixels Echo muss Max’ „steps“ wieder aufnehmen, bevor er trocken die Ofentür ergänzt. | Steps, yes. And an oven door. |
| `ZS2_DACH_NAR_0070_2` | DE | DE „Der Sack wirkt kleiner, papierener und sehr viel weniger golden.“<br>EN “The sack looks smaller, more papery and a lot less golden.” | 1 | niedrig | „papierener“ ist als gesteigerte Materialangabe beim Lesen schwer aufzulösen. Zu sehen ist die Verwandlung vom Schatz in einen gewöhnlichen Papiersack. | Der Sack wirkt kleiner. Vom Goldschimmer bleibt kaum etwas übrig. Jetzt sieht man, wie viel Papier daruntersteckt. |
| `ZS1_DACH_MAX_0420` | EN | DE „Opas Fundkiste. Da kommt alles rein, was nicht in die Tasche passt. Opa wirft nichts weg, er nennt das sein Archiv.“<br>EN “Grandpa's lost-and-found box. Anything that won't fit in the bag goes in. He never throws things away. He calls it his archive.” | 4, 7 | niedrig | Die amerikanisch geprägte Bezeichnung zieht sich vom Dachboden bis zur Inventaroberfläche. Britisch heißt die Sammelstelle für Fundsachen „lost property“. Die Kiste als konkretes Ziel mitbenennen. | Grandpa's lost property box. Anything that won't fit in the bag goes in. He never throws things away. He calls it his archive. |
| `ZS1_DACH_OPA_0514` | EN | DE „Der Rest kommt in die Fundkiste. Ich werfe nichts weg.“<br>EN “The rest goes in the lost-and-found box. I never throw anything away.” | 4, 7 | niedrig | Die amerikanisch geprägte Bezeichnung zieht sich vom Dachboden bis zur Inventaroberfläche. Britisch heißt die Sammelstelle für Fundsachen „lost property“. Die Kiste als konkretes Ziel mitbenennen. | The rest goes in the lost property box. I never throw anything away. |
| `ZS2_DACH_OPA_0510` | EN | DE „Die Tasche! Zwei Fächer. Was nicht mitkommt, kommt in die Fundkiste. Ich werfe nichts weg.“<br>EN “The bag! Two pockets. Whatever doesn't come along goes in the lost-and-found box. I never throw anything away.” | 4, 7 | niedrig | Die amerikanisch geprägte Bezeichnung zieht sich vom Dachboden bis zur Inventaroberfläche. Britisch heißt die Sammelstelle für Fundsachen „lost property“. Die Kiste als konkretes Ziel mitbenennen. | The bag! Two pockets. Whatever doesn't come along goes in the lost property box. I never throw anything away. |

### 3. Muster-Liste KI-Klang

Milchglas, Kuh und Preisschild kehren beim Umschalten als visuelles Erkennungszeichen wieder. Bei den Ketchup- und Eierkommentaren steht gegen die gleiche mechanische Kadenz jeweils ein anderer Witz auf dem Spiel. Am Eierkarton muss das Timing bis ins Finale stimmen.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Gegensatz mit „sondern“ oder „weder … noch“ | 2 | `ZS1_DACH_OPA_0160`, `ZS2_DACH_PIX_0596_2` |
| Korrektur als zweiter Satz („kein X. Das ist …“) | 3 | `ZS1_DACH_PIX_0324`, `ZS2_DACH_PIX_0390_2`, `ZS3_DACH_OPA_0200` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 3 | `ZS1_DACH_PIX_0324`, `ZS1_DACH_PIX_0365_2`, `ZS1_DACH_PIX_0670` |
| Objektansage „Ein/e … . Das/Der/Die/Es …“ | 4 | `ZS1_DACH_MAX_0310`, `ZS1_DACH_MAX_0335`, `ZS1_DACH_PIX_0365`, `ZS3_DACH_PIX_0540` |
| Gefilterte Einschätzung als Schluss („ich glaube, …“) nach einem Satz | 2 | `ZS1_DACH_MAX_0180`, `ZS3_DACH_MAX_0315` |
| Satzinternes Etikett mit Doppelpunkt | 20 | `ZS1_DACH_NAR_0010`, `ZS1_DACH_OPA_0200`, `ZS1_DACH_PIX_0210`, `ZS1_DACH_PIX_0220`, `ZS1_DACH_PIX_0240_2`, `ZS1_DACH_PIX_0485`, `ZS1_DACH_PIX_0550_2`, `ZS1_DACH_OPA_0650`, `ZS2_DACH_NAR_0010`, `ZS2_DACH_PIX_0230`, `ZS2_DACH_PIX_0250`, `ZS2_DACH_MAX_0380`, `ZS2_DACH_PIX_0550_2`, `ZS2_DACH_PIX_0650_2`, `ZS3_DACH_NAR_0010`, `ZS3_DACH_PIX_0210`, `ZS3_DACH_PIX_0560_2`, `ZS3_DACH_PIX_0594`, `ZS3_DACH_OPA_0620`, `ZS3_DACH_OPA_0640` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 5 | `ZS1_DACH_OPA_0074`, `ZS3_DACH_OPA_0040`, `ZS3_DACH_OPA_0150`, `ZS3_DACH_OPA_0370`, `ZS3_DACH_OPA_0640` |
| „Und zwar“ als nachgeschobene Präzisierung | 2 | `ZS1_DACH_PIX_0436`, `ZS2_DACH_PIX_0670_2` |
| Beobachtung mit „als hätte / als würde …“ | 3 | `ZS1_DACH_MAX_0132`, `ZS1_DACH_PIX_0320`, `ZS2_DACH_MAX_0335` |
| Wiederkehrender Auftakt „der rote kreis ist …“ | 2 | `ZS1_DACH_MAX_0340`, `ZS2_DACH_MAX_0330` |
| Wiederkehrender Auftakt „ich sage nichts ich …“ | 2 | `ZS1_DACH_PIX_0140_2`, `ZS3_DACH_PIX_0140_3` |
| Wiederkehrender Auftakt „kanal 42 kalle winkt …“ | 2 | `ZS3_DACH_MAX_0390`, `ZS3_DACH_MAX_0400` |
| Wiederkehrender Auftakt „werbeblock milchglas kuh preisschild …“ (gleicher Wortlaut) | 2 | `ZS2_DACH_NAR_0010`, `ZS3_DACH_NAR_0010` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Negative Gegenüberstellung mit „not … but“, „neither … nor“ oder „not X, [it is] Y“ | 4 | `ZS1_DACH_PIX_0620`, `ZS2_DACH_PIX_0320`, `ZS2_DACH_PIX_0580`, `ZS2_DACH_PIX_0596_2` |
| Korrektur als zweiter Satz | 3 | `ZS1_DACH_PIX_0140_2`, `ZS1_DACH_PIX_0324`, `ZS3_DACH_PIX_0140_3` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 2 | `ZS1_DACH_PIX_0324`, `ZS1_DACH_PIX_0365_2` |
| Relativierender Zusatz | 2 | `ZS2_DACH_PIX_0570`, `ZS3_DACH_MAX_0112` |
| Objektansage „A/An … . It/This/That …“ | 2 | `ZS1_DACH_MAX_0335`, `ZS1_DACH_PIX_0580` |
| Gefilterte Einschätzung als Schluss nach einem Satz | 2 | `ZS1_DACH_MAX_0180`, `ZS3_DACH_MAX_0315` |
| Satzinternes Etikett mit Doppelpunkt | 20 | `ZS1_DACH_NAR_0010`, `ZS1_DACH_OPA_0200`, `ZS1_DACH_PIX_0210`, `ZS1_DACH_PIX_0220`, `ZS1_DACH_PIX_0240_2`, `ZS1_DACH_PIX_0485`, `ZS1_DACH_PIX_0550_2`, `ZS1_DACH_OPA_0650`, `ZS2_DACH_NAR_0010`, `ZS2_DACH_PIX_0230`, `ZS2_DACH_PIX_0250`, `ZS2_DACH_MAX_0380`, `ZS2_DACH_PIX_0550_2`, `ZS2_DACH_PIX_0650_2`, `ZS3_DACH_NAR_0010`, `ZS3_DACH_PIX_0210`, `ZS3_DACH_PIX_0560_2`, `ZS3_DACH_PIX_0594`, `ZS3_DACH_OPA_0620`, `ZS3_DACH_OPA_0640` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 5 | `ZS1_DACH_OPA_0074`, `ZS1_DACH_PIX_0410`, `ZS3_DACH_OPA_0150`, `ZS3_DACH_OPA_0370`, `ZS3_DACH_PIX_0570_2` |
| Kommentierte Nebenbemerkung „by the way / incidentally“ | 7 | `ZS1_DACH_MAX_0030`, `ZS1_DACH_MAX_0060`, `ZS1_DACH_MAX_0192`, `ZS1_DACH_PIX_0520_2`, `ZS2_DACH_MAX_0050`, `ZS3_DACH_PIX_0560_2`, `ZS3_DACH_PIX_0595_3` |
| Sprecher sichert sich mit „if you ask me / just saying“ ab | 2 | `ZS2_DACH_MAX_0240`, `ZS3_DACH_PIX_0560_2` |
| Beobachtung mit „as if / as though …“ | 3 | `ZS1_DACH_PIX_0320`, `ZS1_DACH_MAX_0474`, `ZS2_DACH_PIX_0020_2` |
| Gegensatz in zwei parallel eröffneten Sätzen | 3 | `ZS1_DACH_PIX_0140_2`, `ZS1_DACH_PIX_0324`, `ZS3_DACH_PIX_0140_3` |
| Wiederkehrender Auftakt „where you are going …“ | 4 | `ZS2_DACH_PIX_0560_2`, `ZS2_DACH_PIX_0590_2`, `ZS3_DACH_PIX_0520_2`, `ZS3_DACH_PIX_0580_2` |
| Wiederkehrender Auftakt „ad break glass of …“ | 3 | `ZS1_DACH_NAR_0010`, `ZS2_DACH_NAR_0010`, `ZS3_DACH_NAR_0010` |
| Wiederkehrender Auftakt „channel 42 kalle is …“ | 2 | `ZS3_DACH_MAX_0390`, `ZS3_DACH_MAX_0400` |
| Wiederkehrender Auftakt „egg flour and a …“ | 2 | `ZS3_DACH_PIX_0140_2`, `ZS3_DACH_MAX_0310` |
| Wiederkehrender Auftakt „i am not saying …“ | 2 | `ZS1_DACH_PIX_0140_2`, `ZS3_DACH_PIX_0140_3` |

### 4. Wortspiele und Pointen im Englischen

- `ZS3_DACH_PIX_0530`. „biscuits … biscuit … biscuits“ verdeckt, was am Gegenstand inzwischen anders ist. Pixel hat die Kekse noch vor ihrer Verwandlung in Hundefutter gesehen. Sprechfassung bzw. UI-Text: Dog biscuits. In a biscuit bag. I saw them back when they were fit to serve to people.

- `ZS1_DACH_OPA_0390`. „A work“ folgt dem deutschen Substantiv, ohne Opas Feierlichkeit zu treffen. „fall flat“ lässt sich mit einem Kuchen verbinden. Den Doppelsinn zwischen Geheimplan und Backen erst am Schluss andeuten. Sprechfassung bzw. UI-Text: A masterpiece in the making. Great and dark and warm. Can’t tell you any more or the whole thing might fall flat.

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Zapp-O-Mat / Zap-O-Matic | Zapp-O-Mat | Zap-O-Matic · Zapp-O-Mat | Im Dialog die Glossarform, bei der Vorstellung mit 3000. Im Kreuzworträtsel entfallen Bindestriche und zählen die Buchstaben. |
| Modelle des Hausmeisters | Modell 08/15 | Model 08/15 | Modell 08/15 / Model 08/15, die Nummer allein im erklärenden Dialog. |
| Werbepause / ad break | Werbeblock | Ad break | Für die Unterbrechung ad break. Figurenname gesondert geführt. |
| Kanal 999 / Channel 999 | Kanal 999 | Channel 999 | Als Welttitel Channel 999. Kleinschreibung als Gattungswort im Satz möglich. |
| Moderwort / Lord Mouldword | Moderworts | Mouldword's | Titel bei voller Nennung, bloßer Name und Genitiv im Dialog möglich. |
| Kuchen123 / Cake123 | Kuchen123 | Cake123 | Geratene Zeichenfolge sprachabhängig. |
| Dosenöffner / tin opener | Dosenöffner | tin opener | Für die Handkurbel tin opener, elektrische Variante mit electric. |
| Dose und Thunfischdose | Dose | tin | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Antenne / aerial | Antenne · Kleiderbügel | aerial · coat hanger | TV-Antenne aerial, Kleiderbügel coat hanger, die Fühler der Maschine antennae. |
| Zeugnis / school report | Zeugnis | school report | Schuldokument nach Glossar. |
| Reisetasche und Fächer | Wahlfächer | free pockets | Pflichtfach im Menü Always packed, Wahlfächer Two free pockets. |
| Fundkiste | Fundkiste | lost-and-found box | Empfehlung lost property box für die britische Fassung. |
| Ewige Energiezelle | Ewige Energiezelle | Eternal Energy Cell | Als benanntes Artefakt Eternal Energy Cell. |
| Oma und Orakel | Oma | Grandma's | Familie Grandma, Orakel Granny. Verwandtschaftsbezeichnung grandmother ist im Satz möglich. |
| Opa und Großvater | Opa · Großvater · Opas | Grandpa · grandfather · Grandpa's | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Märchen-Satzung und ihre Paragrafen | Paragraf 14b | clause 14b | Fairy Tale Statutes als Titel, sonst the statutes. Einzelvorschrift clause. |
| Zeldina | Zeldina | Zeldina | Eigennamen in beiden Sprachen beibehalten. |
| Waldemar | Waldemar | Waldemar | Eigennamen in beiden Sprachen beibehalten. |
| Kalle | Kalle · Kalles | Kalle · Kalle's | Eigennamen in beiden Sprachen beibehalten. |
| Pixel | Pixel · Pixels | Pixel · Pixel's | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max | Max | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Wohnzimmer | Living room | `UI_RAUM_WOHNZIMMER` | UI-Form beibehalten. |
| Dachboden | Attic | `UI_RAUM_DACHBODEN` | UI-Form beibehalten. |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Fernseher | Television | `UI_OBJ_FERNSEHER` | UI-Form beibehalten. |
| Werkbank | Workbench | `UI_OBJ_WERKBANK` | UI-Form beibehalten. |
| Kalender | Calendar | `UI_OBJ_KALENDER` | UI-Form beibehalten. |
| Kochbuch | Cookbook | `UI_OBJ_KOCHBUCH` | UI-Form beibehalten. |
| Dosenöffner | Tin opener | `UI_OBJ_DOSENOEFFNER` | UI-Form beibehalten. |
| Antenne | Aerial | `UI_OBJ_ANTENNE` | UI-Form beibehalten. |
| Notizbuch | Notebook | `UI_OBJ_NOTIZBUCH` | UI-Form beibehalten. |
| Waldemar | Waldemar | `UI_OBJ_WALDEMAR` | UI-Form beibehalten. |
| Kochlöffel | Wooden spoon | `UI_OBJ_KOCHLOEFFEL` | UI-Form beibehalten. |
| Eimer | Bucket | `UI_OBJ_EIMER` | UI-Form beibehalten. |
| Ei | Egg | `UI_OBJ_EI` | UI-Form beibehalten. |
| Zollstock | Folding ruler | `UI_OBJ_ZOLLSTOCK` | UI-Form beibehalten. |
| Socke | Sock | `UI_OBJ_DURCHGELOECHERTE_ZWEITE_SOCKE` | UI-Form beibehalten. |
| Ketchup | Ketchup | `UI_OBJ_KETCHUP_AM_KARREN`, `UI_OBJ_KETCHUP` | UI-Form beibehalten. |
| Leuchttrank | Glow potion | `UI_OBJ_LEUCHTTRANK` | UI-Form beibehalten. |
| Zeldina | Zeldina | `UI_OBJ_ZELDINA` | UI-Form beibehalten. |
| Moderworts Zeugnis | Mouldword's school report | `UI_OBJ_ZEUGNIS` | UI-Form beibehalten. |
| Fundkiste | Lost-and-found box | `UI_OBJ_FUNDKISTE` | Lost property box |
| Brot | Bread | `UI_OBJ_BROT` | UI-Form beibehalten. |
| Nase | Nose | `UI_OBJ_NASE`, `UI_OBJ_NASE_IM_SAND` | UI-Form beibehalten. |
| Sandale | Sandal | `UI_OBJ_SANDALE_AUF_DER_SAEULE` | UI-Form beibehalten. |
| Staub | Dust | `UI_OBJ_STAUB` | UI-Form beibehalten. |
| Modell | Model | `UI_OBJ_MODELL_SCHIEFER_TURM` | UI-Form beibehalten. |
| Hermes | Hermes | `UI_OBJ_HERMES` | UI-Form beibehalten. |
| Ramses | Ramses | `UI_OBJ_RAMSES` | UI-Form beibehalten. |
| Leonidas | Leonidas | `UI_OBJ_LEONIDAS` | UI-Form beibehalten. |
| Handy | Phone | `UI_OBJ_HANDY` | UI-Form beibehalten. |
| Kaugummi | Chewing gum | `UI_OBJ_KAUGUMMI` | UI-Form beibehalten. |
| Kugelschreiber | Ballpoint pen | `UI_OBJ_KUGELSCHREIBER` | UI-Form beibehalten. |
| Olivenöl | Olive oil | `UI_OBJ_OLIVENOEL` | UI-Form beibehalten. |
| Geflügelte Sandale | Winged sandal | `UI_OBJ_SANDALE` | UI-Form beibehalten. |
| Diskus | Discus | `UI_OBJ_DISKUS` | UI-Form beibehalten. |
| Olivenkranz | Olive wreath | `UI_OBJ_OLIVENKRANZ` | UI-Form beibehalten. |
| Autos | Cars | `UI_OBJ_AUTOS` | UI-Form beibehalten. |
| Ewige Energiezelle | Eternal energy cell | `UI_OBJ_ENERGIEZELLE` | Eternal Energy Cell |
| Modell 08/15 | Model 08/15 | `UI_OBJ_HAUSMEISTER`, `UI_OBJ_MODELL_0815` | UI-Form beibehalten. |
| Kalle | Kalle | `UI_OBJ_KALLE` | UI-Form beibehalten. |
| Klon | Clone | `UI_OBJ_KLON` | UI-Form beibehalten. |
| Klone | Clones | `UI_OBJ_KLONE` | UI-Form beibehalten. |
| Lautsprecher | Speaker | `UI_OBJ_LAUTSPRECHER` | UI-Form beibehalten. |
| Morse-Tabelle | Morse table | `UI_OBJ_MORSE_TABELLE` | UI-Form beibehalten. |
| Portalgerät | Portal device | `UI_OBJ_PORTALGERAET_STIMME`, `UI_OBJ_PORTALGERAET` | UI-Form beibehalten. |
| Schmidts Akte | Schmidt's file | `UI_OBJ_SCHMIDTS_AKTE` | UI-Form beibehalten. |
| Sonne | Sun | `UI_OBJ_SONNE` | UI-Form beibehalten. |
| Kommissar | Inspector | `UI_OBJ_KOMMISSAR` | UI-Form beibehalten. |
| Supermarkt | Supermarket | `UI_RAUM_SUPERMARKT` | UI-Form beibehalten. |
| Oma | Grandma | `UI_OBJ_OMA` | UI-Form beibehalten. |
| Kuchen | Cake | `UI_OBJ_KUCHEN` | UI-Form beibehalten. |
| Ofentür | Oven door | `UI_OBJ_OFENTUER` | UI-Form beibehalten. |
| Lampe | Lamp | `UI_OBJ_LAMPE` | UI-Form beibehalten. |
| Kanal 999 | Channel 999 | `UI_WELTNAME_WELT_4` | UI-Form beibehalten. |
| Steckdose | Socket | `UI_OBJ_STECKDOSE` | UI-Form beibehalten. |

#### Längenregister

8 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `ZS1_DACH_OPA_0070` | DE „Natürlich interessiert mich das! Beides interessiert mich! Nur eben in dieser Reihenfolge.“<br>EN “Of course I care! I care about both! Just in that order.” | 90 / 56 | -37,8 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `ZS1_DACH_PIX_0140_3` | DE „Ein Kater allerdings, das sei angemerkt, mit zwei sehr guten Augen.“<br>EN “A cat, mind you, with two very good eyes.” | 67 / 41 | -38,8 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `ZS1_DACH_PIX_0410` | DE „Wie ein Plan. Selbstverständlich. Wie denn auch sonst.“<br>EN “Like a plan. Naturally. How else.” | 54 / 33 | -38,9 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `ZS2_DACH_NAR_0170` | DE „Opa sagt nichts. Opa sagt sehr lange nichts.“<br>EN “Grandpa says nothing. Grandpa says nothing for a very long time.” | 44 / 64 | +45,5 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `ZS3_DACH_PIX_0140_3` | DE „Ich sage nichts. Ich lege es nur hin.“<br>EN “I am not saying anything. I am just putting it down.” | 37 / 52 | +40,5 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `ZS3_DACH_PIX_0540_2` | DE „Das Futter liegt praktisch daneben.“<br>EN “The food is practically sitting right next to it.” | 35 / 49 | +40 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `ZS3_DACH_PIX_0597_2` | DE „Ich rate ab. Vom Lesen wie vom Unterschreiben.“<br>EN “I advise against it. Against the reading as much as the signing.” | 46 / 64 | +39,1 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `ZS3_DACH_MAX_0630` | DE „Opa.“<br>EN “Grandpa.” | 4 / 8 | +100 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `ZS1_DACH_NAR_0010` | Erzähltext | Werbeblock: Milchglas, Kuh, leeres Preisschild, Blitz. Fünf Sekunden, dann Rauschen. | Ad break: glass of milk, cow, blank price tag, flash. Five seconds, then static. |
| `ZS1_DACH_MAX_0030` | Max | Welche Milch? Ich hab nur Rauschen gesehen und dann den Boden. Der kam übrigens ziemlich schnell näher. | What milk? All I saw was static and then the floor. Which came at me pretty fast, by the way. |
| `ZS1_DACH_MAX_0060` | Max | Es ist ganz. Ich übrigens auch, falls das jemanden interessiert. Drei Tage Mittelalter, und keiner fragt nach mir. | It's whole. So am I, by the way, in case anyone cares. Three days of Middle Ages, and nobody asks about me. |
| `ZS1_DACH_OPA_0074` | Opa | Drachen weinen immer, das ist die Luftfeuchtigkeit da drüben. Erzähl mir alles! Nein, warte. Erst das Ei. | Dragons always cry, it's the humidity over there. Tell me everything! No, wait. Egg first. |
| `ZS1_DACH_MAX_0132` | Max | Rückverwandlungsschwund. Okay. Klingt jedenfalls so, als hätte das schon mal jemand nachgemessen. | Retransformation shrinkage. Okay. Sounds like somebody's actually measured it, anyway. |
| `ZS1_DACH_PIX_0140_2` | Pixel | Ich sage nichts. Ich bin nur ein Kater. | I am not saying anything. I am just a cat. |
| `ZS1_DACH_OPA_0160` | Opa | Fair! Weißt du, was fair ist? Der Zapp-O-Mat! Er wählt den Kanal nicht nach Laune, sondern nach Frequenz! | Fair! Do you know what's fair? The Zap-O-Matic! It doesn't pick the channel on a whim, it picks it by frequency! |
| `ZS1_DACH_MAX_0180` | Max | Hast du das verstanden? Ich glaub, das war ein Nein. Ein sehr langes Nein mit Jahreszahl. | Did you get any of that? I think that was a no. A very long no with a year in it. |
| `ZS1_DACH_MAX_0192` | Max | Ich hab da drüben übrigens einen Dunklen Lord zurück in die Schule geschickt, Opa. Mit einem Kochlöffel. | By the way, Grandpa, over there I sent a Dark Lord back to school. With a wooden spoon. |
| `ZS1_DACH_OPA_0200` | Opa | Vier Dinge, ein Passwort. Ehrenwort eines Wissenschaftlers. Und jetzt: Kanal 7! | Four things, one password. A scientist's word of honour. And now: channel 7! |
| `ZS1_DACH_PIX_0210` | Pixel | Einen Moment, bitte. Bevor hier irgendjemand an irgendetwas dreht: das Notizbuch. | One moment, please. Before anyone turns anything anywhere: the notebook. |
| `ZS1_DACH_PIX_0220` | Pixel | Notizbuch, Seite 3, wie angekündigt: ein Ei, weich, zum Frühstück. Ganz oben. | Notebook, page 3, as announced: one egg, soft-boiled, for breakfast. Right at the top. |
| `ZS1_DACH_PIX_0240_2` | Pixel | Ziel eins: weich. Ziel zwei kommt noch, ich lasse mich da nicht hetzen. Gute Listen wachsen langsam, wie ein ordentlicher Bauch. | Goal one: soft. Goal two is still coming, I will not be rushed. Good lists grow slowly, like a decent belly. |
| `ZS1_DACH_MAX_0310` | Max | Ein Ei in einem Eierkarton auf einer Werkbank. Das Normalste, was ich seit drei Tagen gesehen hab, und es kommt von einem Drachen. | An egg in an egg box on a workbench. The most normal thing I've seen in three days, and it comes from a dragon. |
| `ZS1_DACH_PIX_0320` | Pixel | Es liegt da, als hätte es schon immer hierher gehört. | It lies there as if it had always belonged here. |
| `ZS1_DACH_PIX_0324` | Pixel | Ein Ei. Drei Minuten, weich, mit Salz. Ich sage das nicht als Drohung. Ich sage das als Vision. | An egg. Three minutes, soft, with salt. I am not saying that as a threat. I am saying it as a vision. |
| `ZS1_DACH_MAX_0335` | Max | Eine Fliege läuft übers Glas, dieselbe wie heute Mittag. Die hat nicht mal gemerkt, dass ich weg war. | A fly is walking across the glass, the same one as at lunchtime. It didn't even notice I was gone. |
| `ZS1_DACH_MAX_0340` | Max | Der rote Kreis ist immer noch da. Und wenn ich Opa so ansehe, ist es immer noch kein Zahnarzttermin. | The red circle is still there. And looking at Grandpa, it's still not a dentist's appointment. |
| `ZS1_DACH_PIX_0365` | Pixel | Eine davon hat Bissspuren. Die sind nicht von mir. | One of them has bite marks. They are not mine. |
| `ZS1_DACH_PIX_0365_2` | Pixel | Ich sage das nur vorsorglich, weil gleich jemand fragt. Es fragt immer jemand, und es trifft immer den Kater. | I mention it purely as a precaution, because someone is about to ask. Someone always asks, and it always lands on the cat. |
| `ZS1_DACH_PIX_0410` | Pixel | Wie ein Plan. Selbstverständlich. Wie denn auch sonst. | Like a plan. Naturally. How else. |
| `ZS1_DACH_PIX_0436` | Pixel | Meine auch. Alle vier, und zwar im Chor. | Mine too. All four of them, in chorus. |
| `ZS1_DACH_MAX_0474` | Max | Opa starrt auf den Zapp-O-Mat, als könnte er ihn mit Blicken auf den richtigen Kanal zwingen. | Grandpa stares at the Zapp-O-Mat as if he could glare it onto the right channel. |
| `ZS1_DACH_PIX_0485` | Pixel | Die Tasche packt sich nicht von allein. Ich habe es getestet: Ich habe mich danebengesetzt und gewartet. | The bag won't pack itself. I tested it: I sat right next to it and waited. |
| `ZS1_DACH_PIX_0520_2` | Pixel | Und er klebt übrigens noch. Ich habe es mit der Nase geprüft und bereue es. | And it is still sticky, by the way. I checked with my nose, and I regret it. |
| `ZS1_DACH_PIX_0550_2` | Pixel | Nur so viel: Wo es heiß ist, braucht so etwas kein Mensch. Und kein Kater. | Only this much: where it is hot, no human needs one of these. Nor does any cat. |
| `ZS1_DACH_PIX_0580` | Pixel | Ein Dosenöffner. Er kurbelt und braucht keinen Strom. | A tin opener. It cranks and needs no electricity. |
| `ZS1_DACH_PIX_0620` | Pixel | Volle Tasche, leere Pfoten. Ich trage ohnehin nichts, das ist eine Frage des Standes. | Full bag, empty paws. I do not carry things anyway, it is a question of rank. |
| `ZS1_DACH_OPA_0650` | Opa | Per Boten. Der kommt zu spät, aber er kommt. Kanal 7, Max! Und wenn du Ramses siehst: Er soll sich entscheiden! | By messenger. He'll be late, but he'll get there. Channel 7, Max! And if you see Ramses: tell him to make up his mind! |
| `ZS1_DACH_PIX_0670` | Pixel | Erst Reisen durch den Fernseher, jetzt auch noch durch die Zeit. Ich habe es erwähnt, und ich erwähne es auf jedem Kanal. | First travelling through the television, now through time as well. I have mentioned it, and I shall mention it on every channel. |
| `ZS2_DACH_NAR_0010` | Erzähltext | Werbeblock: Milchglas, Kuh, Preisschild, Blitz. Fünf Sekunden. | Ad break: glass of milk, cow, price tag, flash. Five seconds. |
| `ZS2_DACH_PIX_0020_2` | Pixel | Und diesmal hat sie mich angesehen. Direkt, als wüsste sie etwas über mich, das ich selbst noch nicht weiß. | And this time she looked at me. Straight at me, as if she knew something about me that I do not know yet. |
| `ZS2_DACH_MAX_0050` | Max | Ramses hat sich übrigens entschieden. Hat nur drei Tage gedauert und einen Fünfkampf. | Ramses made up his mind, by the way. It only took three days and a pentathlon. |
| `ZS2_DACH_PIX_0230` | Pixel | Notizbuch. Zweiter Eintrag, wie versprochen: irgendwas aus Mehl, mit Kruste. | Notebook. Second entry, as promised: something made of flour, with a crust. |
| `ZS2_DACH_MAX_0240` | Max | Vierhundertfünf. Hab ich auch gesehen. Klingt nach einem Fehlercode, wenn du mich fragst. | Four hundred and five. I saw it too. Sounds like an error code, if you ask me. |
| `ZS2_DACH_PIX_0250` | Pixel | Es klingt nach etwas ganz anderem. Aber bitte. Fehlercode. Ich notiere: Fehlercode. | It sounds like something else entirely. But please. Error code. I shall make a note: error code. |
| `ZS2_DACH_PIX_0320` | Pixel | Ei. Mehl. Ich zähle nicht laut mit, ich zähle leise, in mich hinein. | Egg. Flour. I am not counting out loud, I am counting quietly, to myself. |
| `ZS2_DACH_MAX_0330` | Max | Der rote Kreis ist jetzt doppelt umrandet. Da hat jemand richtig Angst, ihn zu übersehen. | The red circle has a second ring round it now. Somebody's really scared of missing it. |
| `ZS2_DACH_MAX_0335` | Max | Ich frag Opa lieber nicht, was das ist. Er hat den Kalender eben angeguckt, als würde er ihn gleich anschreien. | I'd better not ask Grandpa what it is. He just looked at the calendar like he was about to yell at it. |
| `ZS2_DACH_MAX_0380` | Max | Ein Eierkarton, ein Mehlsack, eine Werkbank. Wenn ich nicht wüsste, dass Opa die Welt rettet, würde ich sagen: Küche. | An egg box, a flour sack, a workbench. If I didn't know Grandpa was saving the world, I'd say: kitchen. |
| `ZS2_DACH_PIX_0390_2` | Pixel | Noch nicht, würde ich sagen, wenn ich etwas sagen würde. Ich sage aber nichts. | Not yet, I would say, if I were saying anything. But I am not saying anything. |
| `ZS2_DACH_PIX_0550_2` | Pixel | Trotzdem: Papier brennt gut. Falls es irgendwo kalt wird. | Still: paper burns well. In case it gets cold somewhere. |
| `ZS2_DACH_PIX_0560_2` | Pixel | Wo du hinfährst, gibt es Strom. Ob er dir gehört, ist allerdings eine ganz andere Frage. | Where you are going, there is electricity. Whether it belongs to you is another question entirely. |
| `ZS2_DACH_PIX_0570` | Pixel | Kaugummi. Ewiges Brot, sozusagen. In der Zukunft gilt so etwas vermutlich schon als Antiquität. | Chewing gum. Eternal bread, so to speak. In the future it probably counts as an antique already. |
| `ZS2_DACH_PIX_0580` | Pixel | Der Kugelschreiber. Beamte fürchten ihn. Maschinen vermutlich nicht, aber man weiß nie, wer dort Beamter ist. | The ballpoint pen. Officials fear it. Machines probably do not, but you never know who is an official there. |
| `ZS2_DACH_PIX_0590_2` | Pixel | Wo du hinfährst, fliegt allerdings alles von selbst, sogar die Autos. Damit beeindruckst du dort niemanden. | Where you are going, though, everything flies by itself, even the cars. Nobody there will be impressed. |
| `ZS2_DACH_PIX_0596_2` | Pixel | Dann fällt eine mehr nicht auf. Ich sehe darin weder Chance noch Problem, und das will bei Ketchup etwas heißen. | One more will not stand out. I see neither a chance nor a problem in it, and with ketchup that means something. |
| `ZS2_DACH_PIX_0650_2` | Pixel | Ich lege das ab, ganz hinten in meinem Kopf, auf einen Stapel. Der Stapel heißt: Später. | I am filing that away, right at the back of my head, on a pile. The pile is called: Later. |
| `ZS2_DACH_PIX_0670_2` | Pixel | Ich bin dagegen, und zwar jetzt schon, ohne es probiert zu haben. Bei Dosenfutter bin ich konservativ. | I am against it, already, without having tried it. When it comes to tinned food, I am conservative. |
| `ZS3_DACH_NAR_0010` | Erzähltext | Werbeblock: Milchglas, Kuh, Preisschild, Blitz. Fünf Sekunden. | Ad break: glass of milk, cow, price tag, flash. Five seconds. |
| `ZS3_DACH_OPA_0040` | Opa | Die Zelle. Die Ewige Energiezelle. Gib sie mir. Langsam. Mit beiden Händen. | The cell. The Eternal Energy Cell. Give it to me. Slowly. With both hands. |
| `ZS3_DACH_MAX_0112` | Max | Aus Erfahrung? Was hast du denn bitte für Erfahrungen mit Fernbedienungen? | From experience? What kind of experience do you even have with remotes? |
| `ZS3_DACH_PIX_0140_2` | Pixel | Ei. Mehl. Und ein Ding, das ganz zufällig in eine Fernbedienung passt. | Egg. Flour. And a thing that just happens to fit in a remote. |
| `ZS3_DACH_PIX_0140_3` | Pixel | Ich sage nichts. Ich lege es nur hin. | I am not saying anything. I am just putting it down. |
| `ZS3_DACH_OPA_0150` | Opa | Der Kater sortiert um. Schön. Sehr wissenschaftlich, Pixel. Toll. Wirklich ganz toll. | The cat is rearranging. Lovely. Very scientific, Pixel. Great. Really, really great. |
| `ZS3_DACH_OPA_0200` | Opa | Es ist nicht „Kuchen123“. Es ist etwas völlig anderes mit einer völlig anderen Zahl. Vierter Gegenstand. Dann. | It is not "Cake123". It's something completely different with a completely different number. Fourth item. Then. |
| `ZS3_DACH_PIX_0210` | Pixel | Notizbuch, dritter Eintrag, jetzt offiziell: Batterien für den elektrischen Dosenöffner bei Oma. | Notebook, third entry, now official: batteries for Grandma's electric tin opener. |
| `ZS3_DACH_MAX_0310` | Max | Ei, Mehl und eine glühende Batterie. Fehlt nur noch ein Rezept. Haha. Nein, Weltuntergang, ich muss mich konzentrieren. | Egg, flour and a glowing battery. All that's missing is a recipe. Haha. No, end of the world, I need to concentrate. |
| `ZS3_DACH_MAX_0315` | Max | Die Zelle summt, und das Mehl rieselt. Nur das Ei liegt da und rührt sich nicht. Ich glaub, das Ei ist mein Lieblingsteil vom Plan. | The cell hums and the flour trickles. Only the egg just lies there, not moving. I think the egg is my favourite part of the plan. |
| `ZS3_DACH_OPA_0370` | Opa | Das Ausrufezeichen? Ein Betonungszeichen. Rein wissenschaftlich. Damit der Kreis weiß, dass er wichtig ist. | The exclamation mark? An emphasis mark. Purely scientific. So the circle knows it's important. |
| `ZS3_DACH_MAX_0390` | Max | Kanal 42. Kalle winkt, und Modell 08/15 wischt den Regen weg. Jeden Tropfen einzeln. | Channel 42. Kalle is waving, and Model 08/15 is wiping away the rain. Every single drop. |
| `ZS3_DACH_MAX_0400` | Max | Kanal 42. Kalle winkt. Im Hintergrund sucht ein Roboter immer noch eine Frau namens Konner. | Channel 42. Kalle is waving. In the background a robot is still looking for a woman called Konner. |
| `ZS3_DACH_PIX_0520_2` | Pixel | Wo du hinfährst, tragen Leute so etwas, um dazuzugehören. Und dazuzugehören spart dort sehr viel Zeit. | Where you are going, people wear these to fit in. And fitting in saves a great deal of time there. |
| `ZS3_DACH_PIX_0540` | Pixel | Ein Portalgerät ohne Batterie. Es zeigt eine Sekunde lang Opas Wohnzimmer, wenn man es füttert. | A portal device without a battery. If you feed it, it shows Grandpa's living room for a second. |
| `ZS3_DACH_PIX_0560_2` | Pixel | Im Fernsehen gibt es übrigens sehr viele Klone. Ich sage nur: Sitcom-Familien. | There are a great many clones on television, by the way. I am just saying: sitcom families. |
| `ZS3_DACH_PIX_0570_2` | Pixel | Behörden gibt es überall. Auch im Fernsehen. Besonders da. | Authorities are everywhere. On television too. Especially there. |
| `ZS3_DACH_PIX_0580_2` | Pixel | Wo du hinfährst, krabble ich durch das Rauschen. Ich brauche keine Tabelle. Du vielleicht. | Where you are going, I crawl through the static. I do not need a table. You might. |
| `ZS3_DACH_PIX_0594` | Pixel | „Die sieben Antworten.“ Drüben reicht eine einzige, und die lautet: nach der Werbung. | "The Seven Answers." Over there a single one is enough, and it goes: after the break. |
| `ZS3_DACH_PIX_0595_3` | Pixel | So ist das bei Bildschirmen, und bei Fischen übrigens auch. | That is how it goes with screens, and with fish too, by the way. |
| `ZS3_DACH_OPA_0620` | Opa | Kanal 999. Dort … dort hat mal jemand etwas verloren. Irgendjemand. Falls du es findest: Es gehört mir. Irgendjemandem. | Channel 999. Someone … someone lost something there once. Someone or other. If you find it: it's mine. Someone's. |
| `ZS3_DACH_OPA_0640` | Opa | Vierter Gegenstand! Passwort! Ehrenwort eines Wissenschaftlers! Und wenn da ein Mann im Glitzersakko ist: Nicht hinsetzen! | Fourth item! Password! A scientist's word of honour! And if there's a man in a glitter jacket: don't sit down! |

**Durchgang F abgeschlossen.**

## Durchgang G · Finale und Abspann

`4_sprache/7_FI_de_en.csv` · 416 Blasen, davon 65 Erzähltext.

### 1. Zusammenfassung

„The screen cracks“ verändert gleich im Auftakt die sichtbare Handlung. Mehrere Aufnahmen brauchen denselben Hausmeistergruß wie in Welt 3. Zeldinas Vermieterpointe, der Löffel-Rückruf und Waldemars erster Liedreim verlangen englische Lösungen über Blasengrenzen hinweg. Die doppelte Erklärformel am Eierkarton ist ein absichtlicher Rückruf, der dieselbe Überarbeitung wie in den Zwischenspielen braucht. Geschätzter Anteil mit hörbar schablonenhaftem Ton auf Deutsch 3–5 %, auf Englisch 4–6 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `FI_DACH_NAR_0010` | EN | DE „Das Milchglas erscheint, die Kuh setzt an, und der Bildschirm knackt.“<br>EN “The glass of milk appears, the cow takes a breath, and the screen cracks.” | 4, 6 | hoch | „the screen cracks“ lässt das Glas springen. In DE hört man ein Knacken vor dem Schnitt. EN fordert damit einen sichtbaren Schaden am Fernseher, der gleich wieder verwendet wird. | The glass of milk appears. The cow draws breath. A sharp crack comes from the TV. |
| `FI_RUF_ZEL_0390` | EN | DE „Die klemmen auch. Meistens bei der Kaution.“<br>EN “They stick too. Usually on the deposit.” | 4, 5 | mittel | „They stick too … on the deposit“ macht aus der klemmenden Tür keine englische Vermieterpointe. Der Rückverweis gehört in die Antwort auf Max’ „For landlords?“; Zeldina hat den Hebel noch in der Hand. | Try prising a deposit out of a landlord. The doors are easier. |
| `FI_RIEG_MAX_0155` | DE + EN | DE „Ein legendäres Ei und ein legendäres Mehl. In meinem Kopf sagt ein alter Mann: „Es ist gefährlich, allein zu gehen.““<br>EN “A legendary egg and a legendary flour. In my head an old man says: "It's dangerous to go alone."” | 1, 4, 5 | mittel | „ein legendäres Mehl“ und „a legendary flour“ behandeln das Mehl wie einen einzelnen Fundgegenstand. Der Sack ist im Spiel sichtbar. Die Zelda-Zeile und die doppelte Überhöhung bleiben wörtlich erkennbar. | DE „Ein legendäres Ei und ein legendärer Sack Mehl. In meinem Kopf sagt ein alter Mann: ‚Es ist gefährlich, allein zu gehen.‘“ EN “A legendary egg and a legendary sack of flour. In my head an old man says, ‘It’s dangerous to go alone.’” |
| `FI_RAET_MAX_0140` | EN | DE „Der Kochlöffel klemmt in der Ofentür, er klebt, und er hält. Ich nenne das eine Bindung.“<br>EN “The wooden spoon is wedged in the oven door, it sticks, and it holds. I call that a bond.” | 2, 5 | mittel | „a bond“ benennt die Verbindung, schließt aber den Küchenwitz um den Kochlöffel kaum hörbar ab. „binding agent“ ist beim Kochen und Kleben zu Hause. | The wooden spoon’s wedged in the oven door. It’s stuck fast and it’s holding. That’s what I call a binding agent. |
| `FI_ABSP_WAL_0160` | EN | DE „Ich stand so lang unter der Brücke, hab Regeln gezählt und Ziegen gezählt …“<br>EN “I stood so long under the bridge, counting rules and counting goats …” | 4, 5 | mittel | Das Lied setzt mit „gezählt / gewählt“ einen Reim über die Blasengrenze. „goats / chose“ trägt ihn beim Singen kaum. Den Reim in beide Aufnahmen legen, ohne Brücke, Regeln oder Ziegen abzugeben. | Under my bridge all those years, counting goats and the rules of the stream … |
| `FI_ABSP_WAL_0160_2` | EN | DE „Doch heute, ihr Leute, heut hab ich gewählt: Ich singe! Und niemand fällt ins Wasser!“<br>EN “But today, my friends, today I chose: I'll sing! And nobody falls in the water!” | 5 | mittel | Der Anschluss braucht Waldemars Entscheidung, sein Publikum und die trockene Landung. Der Binnenreim „stream / dream“ lässt dem letzten Ausruf seine eigene Zählzeit. | But today, my friends, I’ve chosen my dream. I’m going to sing! And nobody ends up in the water! |
| `FI_RUF_PIX_0230_2` | DE + EN | DE „Ich sage das nicht als Vorwurf. Ich sage es fürs Protokoll, und das Protokoll vergisst nichts.“<br>EN “I do not say that as a reproach. I say it for the record, and the record forgets nothing.” | 2, 3 | mittel | Die zweiteilige Erklärung, wie die Aussage zu verstehen sei, wiederholt Pixels „Ich sage das nicht … Ich sage das als …“ vom Eierkarton. Seine Buchführung ist die eigentliche Drohung. | DE „Du darfst das gern als sachlichen Hinweis auffassen. In meinem Protokoll steht es jedenfalls noch, wenn du längst graue Haare hast.“ EN “You may take that as a friendly observation. It will still be in my records when your hair has turned grey.” |
| `FI_RUF_HAU_0170` | EN | DE „Servus, Bursche. Verriegelt, sagst du? Ordnungsgemäß? Dann komm ich. Ordnung ist mein Fach.“<br>EN “Servus, lad. Locked, you say? Properly? Then I'm coming. Order is my speciality.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | Greetings, lad. Locked, you say? Properly? Then I'm coming. Order is my speciality. |
| `FI_RAET_HAU_0120` | EN | DE „Ich halte Türen seit Baujahr 2077. Diese hier ist warm. Ich halte sie trotzdem. Servus, Tür.“<br>EN “I've been holding doors since 2077. This one is warm. I'll hold it anyway. Servus, door.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | I've been holding doors since 2077. This one is warm. I'll hold it anyway. Greetings, door. |
| `FI_RAET_HAU_0410` | EN | DE „Die Luke ist ordnungsgemäß verriegelt. Ich öffne nichts, was ordnungsgemäß ist. Servus.“<br>EN “The hatch is properly locked. I don't open anything that's proper. Servus.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | The hatch is properly locked. I don't open anything that's proper. Greetings. |
| `FI_AUFL_HAU_0020` | EN | DE „Druck normal. Ich lasse jetzt los. Servus, Tür. Es war mir eine Ehre.“<br>EN “Pressure normal. I'm letting go now. Servus, door. It was an honour.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | Pressure normal. I'm letting go now. Greetings, door. It was an honour. |
| `FI_AUFL_HAU_0470` | EN | DE „Hausmeister, gnä' Frau. Modell 08/15. Servus.“<br>EN “Caretaker, madam. Model 08/15. Servus.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | Caretaker, madam. Model 08/15. Greetings. |
| `FI_WOHN_MAX_0155` | EN | DE „Er trocknet jede Tasse einzeln und sagt bei jeder „Servus“. Oma hat ihm eine Schürze geschenkt. Er weint Öl.“<br>EN “He dries every cup separately and says "Servus" to each one. Grandma gave him an apron. He's weeping oil.” | 5, 7 | mittel | Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. | He dries every cup separately and says "Greetings" to each one. Grandma gave him an apron. He's weeping oil. |
| `FI_DACH_PIX_0106` | EN | DE „Er hält die Hand auf. Du hast, was hineingehört. Mehr Rätsel ist das hier wirklich nicht.“<br>EN “He's holding his hand out. You have what goes in it. That really is all the puzzle there is.” | 2 | mittel | Pixel spricht hier selbst. Die Kurzform fällt aus seinem ausdrücklich festgelegten englischen Register. | He is holding his hand out. You have what goes in it. That really is all the puzzle there is. |
| `FI_INV_PIX_0015` | DE + EN | DE „Ein Ei. Drei Minuten, weich, mit Salz. Ich sage das nicht als Drohung. Ich sage das als Vision.“<br>EN “An egg. Three minutes, soft, with salt. I am not saying that as a threat. I am saying it as a vision.” | 2, 3 | mittel | Wörtlicher Rückruf auf ZS1_DACH_PIX_0324. Dieselbe Aufnahme bzw. dieselbe Fassung verwenden, damit die Wiedererkennung am Ei erhalten bleibt. | DE „Ein Ei. Drei Minuten, dann ist es weich. Ein wenig Salz dazu. Weshalb guckst du so? Ich darf mir mein Frühstück doch wohl ausmalen.“ EN “An egg. Three minutes will do it nicely. A little salt. Why that look? Surely I may picture my own breakfast in peace.” |
| `FI_RIEG_PIX_0050` | EN | DE „„Weich und warm.“ Das ist entweder das Ende der Welt oder etwas, worauf man sich wunderbar legen kann.“<br>EN “"Soft and warm." That is either the end of the world or something you could lie on beautifully.” | 2, 4 | niedrig | „lie on beautifully“ verschiebt die Schönheit auf Pixels Art zu liegen. Er stellt sich den Komfort des unbekannten warmen Gegenstands vor. | “Soft and warm.” We may be looking at the end of the world. Or at an exceedingly comfortable spot for a cat to stretch out. |
| `FI_RIEG_MAX_0250` | EN | DE „Opas Fundkiste. Ganz oben liegt eine Tüte Hundekuchen. Die aus der Zukunft, die da drüben noch Kekse waren.“<br>EN “Grandpa's lost-and-found box. On top is a bag of dog biscuits. The ones from the future that were still biscuits over there.” | 4, 7 | niedrig | Die amerikanisch geprägte Bezeichnung zieht sich vom Dachboden bis zur Inventaroberfläche. Britisch heißt die Sammelstelle für Fundsachen „lost property“. Die Kiste als konkretes Ziel mitbenennen. | Grandpa's lost property box. On top is a bag of dog biscuits. The ones from the future that were still biscuits over there. |
| `FI_RIEG_MAX_0280` | EN | DE „Opas Fundkiste. Er wirft wirklich nichts weg. Und ich inzwischen auch nicht mehr, wie es aussieht.“<br>EN “Grandpa's lost-and-found box. He really never throws anything away. And these days neither do I, by the looks of it.” | 4, 7 | niedrig | Die amerikanisch geprägte Bezeichnung zieht sich vom Dachboden bis zur Inventaroberfläche. Britisch heißt die Sammelstelle für Fundsachen „lost property“. Die Kiste als konkretes Ziel mitbenennen. | Grandpa's lost property box. He really never throws anything away. And these days neither do I, by the looks of it. |
| `FI_HINT_PIX_0210` | EN | DE „In der Fundkiste liegt Omas Kekstüte. Ich nenne das nicht Kekse. Ich habe daran gerochen.“<br>EN “Granny's biscuit bag is in the lost-and-found box. I would not call those biscuits. I have smelled them.” | 4, 7 | niedrig | Die amerikanisch geprägte Bezeichnung zieht sich vom Dachboden bis zur Inventaroberfläche. Britisch heißt die Sammelstelle für Fundsachen „lost property“. Die Kiste als konkretes Ziel mitbenennen. | Granny's biscuit bag is in the lost property box. I would not call those biscuits. I have smelled them. |
| `FI_HINT_PIX_0220` | EN | DE „Benutz die Fundkiste und nimm die Tüte mit. Den Rest erledigt der Geburtstag. Ich schaue dabei weg.“<br>EN “Use the lost-and-found box and take the bag with you. The birthday will do the rest. I shall be looking away.” | 4, 7 | niedrig | Die amerikanisch geprägte Bezeichnung zieht sich vom Dachboden bis zur Inventaroberfläche. Britisch heißt die Sammelstelle für Fundsachen „lost property“. Die Kiste als konkretes Ziel mitbenennen. | Use the lost property box and take the bag with you. The birthday will do the rest. I shall be looking away. |

### 3. Muster-Liste KI-Klang

Die Prinzessin zählt die Anwesenden je nach Spielstand auf. Mit dem Hausmeister endet die Reihe bei einer WG, ohne ihn beim Märchen. Die listenartige Einleitung der beiden Varianten verrät hier den Spielzustand und darf gleich klingen.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Korrektur als zweiter Satz („kein X. Das ist …“) | 4 | `FI_RIEG_PIX_0270_2`, `FI_RUF_PIX_0230_2`, `FI_AUFL_PIX_0560`, `FI_INV_PIX_0015` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 6 | `FI_RIEG_PIX_0130_2`, `FI_RUF_HER_0140`, `FI_RUF_PIX_0230_2`, `FI_WOHN_PIX_0410`, `FI_INV_PIX_0015`, `FI_INV_PIX_0045` |
| Benennen als Pointe | 3 | `FI_RAET_MAX_0140`, `FI_HINT_PIX_0210`, `FI_INV_MAX_0040` |
| Satzschluss als Rangfolge | 2 | `FI_RAET_PIX_0370`, `FI_ABSP_PIX_0200_2` |
| Werbliche oder pathetische Vokabel | 2 | `FI_RIEG_MAX_0150`, `FI_RIEG_MAX_0155` |
| Satzinternes Etikett mit Doppelpunkt | 20 | `FI_DACH_OPA_0090`, `FI_DACH_OPA_0100`, `FI_DACH_NAR_0110`, `FI_RIEG_MAX_0110`, `FI_RIEG_MAX_0155`, `FI_RUF_NAR_0280`, `FI_RAET_MAX_0240`, `FI_RAET_PIX_0370`, `FI_WOHN_MAX_0165`, `FI_WOHN_OMA_0190_2`, `FI_ABSP_NAR_0100`, `FI_ABSP_NAR_0110_2`, `FI_ABSP_NAR_0120_2`, `FI_ABSP_NAR_0130`, `FI_ABSP_NAR_0140_3`, `FI_ABSP_NAR_0145_3`, `FI_ABSP_NAR_0150_2`, `FI_ABSP_WAL_0160_2`, `FI_ABSP_WAL_0180`, `FI_ABSP_WAL_0180_2` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 25 | `FI_DACH_OPA_0070`, `FI_DACH_PIX_0160`, `FI_DACH_OPA_0230`, `FI_RIEG_MAX_0150`, `FI_RUF_MAX_0110`, `FI_RUF_RAM_0130`, `FI_RUF_MAX_0150`, `FI_RUF_MAX_0160`, `FI_RUF_HAU_0170`, `FI_RUF_HAU_0190`, `FI_RUF_MAX_0240`, `FI_RAET_MAX_0220`, `FI_RAET_OPA_0250`, `FI_RAET_PIX_0370_2`, `FI_HINT_PIX_0080`, `FI_AUFL_OPA_0140`, `FI_AUFL_OPA_0160`, `FI_AUFL_OPA_0230`, `FI_AUFL_OPA_0280_2`, `FI_AUFL_OPA_0330`, `FI_WOHN_MAX_0135`, `FI_WOHN_MAX_0160`, `FI_WOHN_MUT_0270`, `FI_WOHN_OPA_0290`, `FI_WOHN_PIX_0330_2` |
| Dreierliste mit drei artikulierten Gliedern | 2 | `FI_RUF_ZEL_0300`, `FI_RUF_ZEL_0310` |
| „Und zwar“ als nachgeschobene Präzisierung | 3 | `FI_RUF_PIX_0010`, `FI_WOHN_MAX_0150`, `FI_ABSP_PIX_0200_2` |
| Zweite Sprechhälfte mit „das ist ein/e …“ nach Punkt | 4 | `FI_DACH_OPA_0102`, `FI_RIEG_MAX_0240`, `FI_RAET_PIX_0130`, `FI_WOHN_MAX_0380` |
| Beobachtung mit „als hätte / als würde …“ | 2 | `FI_WOHN_MAX_0100`, `FI_INV_MAX_0070` |
| Gegensatz in zwei parallel eröffneten Sätzen („Das ist … Das ist …“) | 5 | `FI_DACH_OMA_0220`, `FI_RIEG_PIX_0040_2`, `FI_RUF_PIX_0230_2`, `FI_WOHN_PIX_0410`, `FI_INV_PIX_0015` |
| Einzelwort bzw. Wendung „legendär“ | 2 | `FI_RIEG_MAX_0150`, `FI_RIEG_MAX_0155` |
| Wiederkehrender Auftakt „der zapp o mat …“ | 3 | `FI_RIEG_MAX_0220`, `FI_WOHN_MAX_0120`, `FI_WOHN_MAX_0125` |
| Wiederkehrender Auftakt „also eine prinzessin ein …“ | 2 | `FI_RUF_ZEL_0300`, `FI_RUF_ZEL_0310` |
| Wiederkehrender Auftakt „die tür geht auf …“ (gleicher Wortlaut) | 2 | `FI_WOHN_NAR_0220`, `FI_WOHN_NAR_0225` |
| Wiederkehrender Auftakt „er beschwert sich bei …“ | 2 | `FI_ABSP_NAR_0140_2`, `FI_ABSP_NAR_0145_2` |
| Wiederkehrender Auftakt „foto 4 grimmzahn mit …“ (gleicher Wortlaut) | 2 | `FI_ABSP_NAR_0140`, `FI_ABSP_NAR_0145` |
| Wiederkehrender Auftakt „gut der kuchen kommt …“ | 2 | `FI_AUFL_OMA_0550`, `FI_AUFL_OMA_0555` |
| Wiederkehrender Auftakt „ich habe geburtstag und …“ (gleicher Wortlaut) | 2 | `FI_AUFL_OMA_0550_2`, `FI_AUFL_OMA_0555_2` |
| Wiederkehrender Auftakt „opa was ist das …“ | 2 | `FI_DACH_MAX_0050`, `FI_AUFL_MAX_0090` |
| Wiederkehrender Auftakt „sie atmet einmal durch …“ (gleicher Wortlaut) | 2 | `FI_WOHN_NAR_0220_3`, `FI_WOHN_NAR_0225_3` |
| Wiederkehrender Auftakt „unterschrift hausmeister unter sich …“ (gleicher Wortlaut) | 2 | `FI_ABSP_NAR_0140_3`, `FI_ABSP_NAR_0145_3` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Negative Gegenüberstellung mit „not … but“, „neither … nor“ oder „not X, [it is] Y“ | 2 | `FI_RIEG_MAX_0090`, `FI_HINT_PIX_0070_2` |
| Korrektur als zweiter Satz | 6 | `FI_RIEG_PIX_0270_2`, `FI_RUF_PIX_0230_2`, `FI_RAET_PIX_0150_2`, `FI_HINT_PIX_0190`, `FI_AUFL_PIX_0560`, `FI_INV_PIX_0015` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 3 | `FI_DACH_PIX_0160_3`, `FI_RUF_PIX_0230_2`, `FI_INV_PIX_0015` |
| Benennen als Pointe | 2 | `FI_RAET_MAX_0140`, `FI_INV_MAX_0040` |
| Satzschluss als Rangfolge | 2 | `FI_RAET_PIX_0370`, `FI_ABSP_PIX_0200_2` |
| Relativierender Zusatz | 2 | `FI_HINT_PIX_0070_2`, `FI_AUFL_MAX_0090` |
| Werbliche oder pathetische Vokabel | 3 | `FI_RIEG_MAX_0150`, `FI_RIEG_MAX_0155`, `FI_RIEG_PIX_0255` |
| Satzinternes Etikett mit Doppelpunkt | 20 | `FI_DACH_OPA_0090`, `FI_DACH_OPA_0100`, `FI_DACH_NAR_0110`, `FI_RIEG_MAX_0110`, `FI_RIEG_MAX_0155`, `FI_RUF_NAR_0280`, `FI_RAET_MAX_0240`, `FI_RAET_PIX_0370`, `FI_WOHN_MAX_0165`, `FI_WOHN_OMA_0190_2`, `FI_ABSP_NAR_0100`, `FI_ABSP_NAR_0110_2`, `FI_ABSP_NAR_0120_2`, `FI_ABSP_NAR_0130`, `FI_ABSP_NAR_0140_3`, `FI_ABSP_NAR_0145_3`, `FI_ABSP_NAR_0150_2`, `FI_ABSP_WAL_0160_2`, `FI_ABSP_WAL_0180`, `FI_ABSP_WAL_0180_2` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 19 | `FI_DACH_OPA_0070`, `FI_DACH_PIX_0160`, `FI_DACH_OPA_0230`, `FI_RIEG_MAX_0150`, `FI_RUF_MAX_0110`, `FI_RUF_MAX_0150`, `FI_RUF_MAX_0160`, `FI_RUF_HAU_0170`, `FI_RUF_MAX_0240`, `FI_RAET_OPA_0080`, `FI_HINT_PIX_0080`, `FI_AUFL_OPA_0140`, `FI_AUFL_OPA_0160`, `FI_AUFL_OPA_0230`, `FI_AUFL_OPA_0280_2`, `FI_AUFL_OPA_0330`, `FI_AUFL_PIX_0540_2`, `FI_WOHN_MAX_0135`, `FI_WOHN_MUT_0270` |
| Dreierliste mit drei artikulierten Gliedern | 2 | `FI_RUF_ZEL_0300`, `FI_RUF_ZEL_0310` |
| Zweite Sprechhälfte mit „that is / that’s a/the …“ | 3 | `FI_DACH_OPA_0102`, `FI_RAET_PIX_0130`, `FI_RAET_MAX_0245` |
| Beobachtung mit „as if / as though …“ | 3 | `FI_RUF_NAR_0060`, `FI_AUFL_NAR_0190`, `FI_INV_MAX_0070` |
| Gegensatz in zwei parallel eröffneten Sätzen | 7 | `FI_DACH_OPA_0040`, `FI_DACH_OPA_0200`, `FI_RAET_PIX_0150_2`, `FI_HINT_PIX_0190`, `FI_AUFL_MAX_0300`, `FI_WOHN_PIX_0410`, `FI_INV_PIX_0015` |
| Einzelwort bzw. Wendung „kind of“ | 2 | `FI_HINT_PIX_0070_2`, `FI_AUFL_MAX_0090` |
| Einzelwort bzw. Wendung „legendary“ | 2 | `FI_RIEG_MAX_0150`, `FI_RIEG_MAX_0155` |
| Wiederkehrender Auftakt „the zap o matic …“ | 3 | `FI_RIEG_MAX_0220`, `FI_WOHN_MAX_0120`, `FI_WOHN_MAX_0125` |
| Wiederkehrender Auftakt „caption caretakers among themselves …“ (gleicher Wortlaut) | 2 | `FI_ABSP_NAR_0140_3`, `FI_ABSP_NAR_0145_3` |
| Wiederkehrender Auftakt „grandpa's lost and found …“ | 2 | `FI_RIEG_MAX_0250`, `FI_RIEG_MAX_0280` |
| Wiederkehrender Auftakt „i was the only …“ | 2 | `FI_WOHN_PIX_0060_2`, `FI_WOHN_PIX_0170` |
| Wiederkehrender Auftakt „it's my birthday and …“ (gleicher Wortlaut) | 2 | `FI_AUFL_OMA_0550_2`, `FI_AUFL_OMA_0555_2` |
| Wiederkehrender Auftakt „photo 4 grimtooth with …“ (gleicher Wortlaut) | 2 | `FI_ABSP_NAR_0140`, `FI_ABSP_NAR_0145` |
| Wiederkehrender Auftakt „right the cake comes …“ | 2 | `FI_AUFL_OMA_0550`, `FI_AUFL_OMA_0555` |
| Wiederkehrender Auftakt „she takes one deep …“ (gleicher Wortlaut) | 2 | `FI_WOHN_NAR_0220_3`, `FI_WOHN_NAR_0225_3` |
| Wiederkehrender Auftakt „so a princess a …“ | 2 | `FI_RUF_ZEL_0300`, `FI_RUF_ZEL_0310` |
| Wiederkehrender Auftakt „the door opens max's …“ (gleicher Wortlaut) | 2 | `FI_WOHN_NAR_0220`, `FI_WOHN_NAR_0225` |
| Wiederkehrender Auftakt „the eternal energy cell …“ | 2 | `FI_AUFL_MAX_0150`, `FI_INV_MAX_0050` |

### 4. Wortspiele und Pointen im Englischen

- `FI_RUF_ZEL_0390`. „They stick too … on the deposit“ macht aus der klemmenden Tür keine englische Vermieterpointe. Der Rückverweis gehört in die Antwort auf Max’ „For landlords?“; Zeldina hat den Hebel noch in der Hand. Sprechfassung bzw. UI-Text: Try prising a deposit out of a landlord. The doors are easier.

- `FI_RIEG_MAX_0155`. „ein legendäres Mehl“ und „a legendary flour“ behandeln das Mehl wie einen einzelnen Fundgegenstand. Der Sack ist im Spiel sichtbar. Die Zelda-Zeile und die doppelte Überhöhung bleiben wörtlich erkennbar. Sprechfassung bzw. UI-Text: DE „Ein legendäres Ei und ein legendärer Sack Mehl. In meinem Kopf sagt ein alter Mann: ‚Es ist gefährlich, allein zu gehen.‘“ EN “A legendary egg and a legendary sack of flour. In my head an old man says, ‘It’s dangerous to go alone.’”

- `FI_RAET_MAX_0140`. „a bond“ benennt die Verbindung, schließt aber den Küchenwitz um den Kochlöffel kaum hörbar ab. „binding agent“ ist beim Kochen und Kleben zu Hause. Sprechfassung bzw. UI-Text: The wooden spoon’s wedged in the oven door. It’s stuck fast and it’s holding. That’s what I call a binding agent.

- `FI_ABSP_WAL_0160`. Das Lied setzt mit „gezählt / gewählt“ einen Reim über die Blasengrenze. „goats / chose“ trägt ihn beim Singen kaum. Den Reim in beide Aufnahmen legen, ohne Brücke, Regeln oder Ziegen abzugeben. Sprechfassung bzw. UI-Text: Under my bridge all those years, counting goats and the rules of the stream …

- `FI_ABSP_WAL_0160_2`. Der Anschluss braucht Waldemars Entscheidung, sein Publikum und die trockene Landung. Der Binnenreim „stream / dream“ lässt dem letzten Ausruf seine eigene Zählzeit. Sprechfassung bzw. UI-Text: But today, my friends, I’ve chosen my dream. I’m going to sing! And nobody ends up in the water!

- `FI_RUF_HAU_0170`, `FI_RAET_HAU_0120`, `FI_RAET_HAU_0410`, `FI_AUFL_HAU_0020`, `FI_AUFL_HAU_0470`, `FI_WOHN_MAX_0155`. Das Glossar legt für den programmierten Gruß „Greetings“ fest. Der Witz braucht dasselbe Wort bei Menschen, Dingen und in Max’ Zitat. Die vollständigen Ersatzzeilen stehen jeweils beim gleichnamigen Take in der Fundtabelle.

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Zapp-O-Mat / Zap-O-Matic | Zapp-O-Mat | Zap-O-Matic | Im Dialog die Glossarform, bei der Vorstellung mit 3000. Im Kreuzworträtsel entfallen Bindestriche und zählen die Buchstaben. |
| Modelle des Hausmeisters | Modell 08/15 | Model 08/15 | Modell 08/15 / Model 08/15, die Nummer allein im erklärenden Dialog. |
| Hausmeistergruß | Servus | Servus | Für Servus gilt Greetings. „Pfiat“ ist in DE ein eigenes Abschiedswort. |
| Type 405 | Type 405 | Type 405 | Für Mehl und Fehlercode in beiden Sprachen Type 405. |
| Kanal 999 / Channel 999 | Kanal 999 | channel 999 · Channel 999 | Als Welttitel Channel 999. Kleinschreibung als Gattungswort im Satz möglich. |
| Moderwort / Lord Mouldword | Moderworts · Moderwort | Mouldword's · Mouldword | Titel bei voller Nennung, bloßer Name und Genitiv im Dialog möglich. |
| Grimmzahn / Grimtooth | Grimmzahn | Grimtooth | Glossarform. |
| Passwort und hörbare Teilstücke | Knuddel-Puddi | Cuddles-Pudding | Teilstücke, Reihenfolge und Bindestriche sind Rätseldaten. |
| Zappis Puppenstube / Zappi's Dollhouse | Zappis Puppenstube | Zappi's Dollhouse | Titel der Kindersendung. |
| Dose und Thunfischdose | Dosen · Thunfischdose · Dose | tins · tuna tin · tin | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Antenne / aerial | Antenne | aerial | TV-Antenne aerial, Kleiderbügel coat hanger, die Fühler der Maschine antennae. |
| Reisetasche und Fächer | Pflichtfach | mandatory pocket | Pflichtfach im Menü Always packed, Wahlfächer Two free pockets. |
| Fundkiste | Fundkiste | lost-and-found box | Empfehlung lost property box für die britische Fassung. |
| Goldene Fernbedienung | Goldene Fernbedienung | Golden Remote | Als benanntes Artefakt Golden Remote. Ohne Titel im beiläufigen Gespräch normale Kleinschreibung. |
| Ewige Energiezelle | Ewige Energiezelle | Eternal Energy Cell | Als benanntes Artefakt Eternal Energy Cell. |
| Drachenei | Drachenei | dragon egg | Drachenei / dragon egg. Ein gewöhnliches Ei darf in der Auflösung egg heißen. |
| Oma und Orakel | Oma · Großmutter · Omas | Grandma's · Grandma · grandmother · Granny's | Familie Grandma, Orakel Granny. Verwandtschaftsbezeichnung grandmother ist im Satz möglich. |
| Opa und Großvater | Opa · Opas · Großvater | Grandpa · Grandpa's · grandpa · grandfather | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Zeldina | Zeldina | Zeldina | Eigennamen in beiden Sprachen beibehalten. |
| Kalle | Kalle | Kalle | Eigennamen in beiden Sprachen beibehalten. |
| Flimmer | Flimmer | Flimmer | Eigennamen in beiden Sprachen beibehalten. |
| Zappmann | Zappmann · Zappmanns | Zappmann · Zappmann's | Eigennamen in beiden Sprachen beibehalten. |
| Konrad | Konrad | Konrad | Eigennamen in beiden Sprachen beibehalten. |
| Hildegard | Hildegard | Hildegard | Eigennamen in beiden Sprachen beibehalten. |
| Pixel | Pixel · Pixels | Pixel · Pixel's | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max | Max's · Max | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Wohnzimmer | Living room | `UI_RAUM_WOHNZIMMER` | UI-Form beibehalten. |
| Treppenhaus | Stairwell | `UI_RAUM_TREPPENHAUS` | UI-Form beibehalten. |
| Dachboden | Attic | `UI_RAUM_DACHBODEN` | UI-Form beibehalten. |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Fernseher | Television | `UI_OBJ_FERNSEHER` | UI-Form beibehalten. |
| Sofa | Sofa | `UI_OBJ_SOFA` | UI-Form beibehalten. |
| Fenster | Window | `UI_OBJ_FENSTER` | UI-Form beibehalten. |
| Treppe | Stairs | `UI_OBJ_TREPPE` | UI-Form beibehalten. |
| Werkbank | Workbench | `UI_OBJ_WERKBANK` | UI-Form beibehalten. |
| Kalender | Calendar | `UI_OBJ_KALENDER` | UI-Form beibehalten. |
| Dachfenster | Skylight | `UI_OBJ_DACHFENSTER` | UI-Form beibehalten. |
| Bodenluke | Floor hatch | `UI_OBJ_BODENLUKE` | UI-Form beibehalten. |
| Antenne | Aerial | `UI_OBJ_ANTENNE` | UI-Form beibehalten. |
| Grimmzahn | Grimtooth | `UI_OBJ_GRIMMZAHN` | UI-Form beibehalten. |
| Kochlöffel | Wooden spoon | `UI_OBJ_KOCHLOEFFEL` | UI-Form beibehalten. |
| Ei | Egg | `UI_OBJ_EI` | UI-Form beibehalten. |
| Amboss | Anvil | `UI_OBJ_AMBOSS` | UI-Form beibehalten. |
| Socke | Sock | `UI_OBJ_DURCHGELOECHERTE_ZWEITE_SOCKE` | UI-Form beibehalten. |
| Schrank | Cupboard | `UI_OBJ_BESEN_IM_SCHRANK`, `UI_OBJ_SCHRANK` | UI-Form beibehalten. |
| Brücke | Bridge | `UI_OBJ_BRUECKE` | UI-Form beibehalten. |
| Drachenei | Dragon egg | `UI_OBJ_DRACHENEI`, `UI_OBJ_DRACHENEI_NEST` | UI-Form beibehalten. |
| Moderwort | Mouldword | `UI_OBJ_MODERWORT` | UI-Form beibehalten. |
| Zeldina | Zeldina | `UI_OBJ_ZELDINA` | UI-Form beibehalten. |
| Fundkiste | Lost-and-found box | `UI_OBJ_FUNDKISTE` | Lost property box |
| Dampf | Steam | `UI_OBJ_DAMPF` | UI-Form beibehalten. |
| Staub | Dust | `UI_OBJ_STAUB` | UI-Form beibehalten. |
| Badewanne | Bathtub | `UI_OBJ_BADEWANNE` | UI-Form beibehalten. |
| Modell | Model | `UI_OBJ_MODELL_SCHIEFER_TURM` | UI-Form beibehalten. |
| Hermes | Hermes | `UI_OBJ_HERMES` | UI-Form beibehalten. |
| Ramses | Ramses | `UI_OBJ_RAMSES` | UI-Form beibehalten. |
| Archimedes | Archimedes | `UI_OBJ_ARCHIMEDES` | UI-Form beibehalten. |
| Olivenöl | Olive oil | `UI_OBJ_OLIVENOEL` | UI-Form beibehalten. |
| Eingang | Entrance | `UI_OBJ_EINGANG` | UI-Form beibehalten. |
| Ewige Energiezelle | Eternal energy cell | `UI_OBJ_ENERGIEZELLE` | Eternal Energy Cell |
| Gabel | Fork | `UI_OBJ_GABEL` | UI-Form beibehalten. |
| Gehweg | Pavement | `UI_OBJ_GEHWEG` | UI-Form beibehalten. |
| Modell 08/15 | Model 08/15 | `UI_OBJ_HAUSMEISTER`, `UI_OBJ_MODELL_0815` | UI-Form beibehalten. |
| Kalle | Kalle | `UI_OBJ_KALLE` | UI-Form beibehalten. |
| Ofen | Oven | `UI_OBJ_OFEN` | UI-Form beibehalten. |
| Tapete | Wallpaper | `UI_OBJ_TAPETE` | UI-Form beibehalten. |
| Die Tür | The Door | `UI_OBJ_TUER` | UI-Form beibehalten. |
| Türen | Doors | `UI_OBJ_TUEREN` | UI-Form beibehalten. |
| Zappmanns Studio | Zappmann's studio | `UI_RAUM_ZAPPMANNS_STUDIO` | UI-Form beibehalten. |
| Flimmer | Flimmer | `UI_OBJ_FLIMMER` | UI-Form beibehalten. |
| Goldenes Sofa | Golden sofa | `UI_OBJ_GOLDENES_SOFA` | UI-Form beibehalten. |
| Goldene Fernbedienung | Golden remote | `UI_OBJ_GOLDENE_FERNBEDIENUNG` | Golden Remote |
| Hebel | Lever | `UI_OBJ_HEBEL` | UI-Form beibehalten. |
| Kamera | Camera | `UI_OBJ_KAMERA` | UI-Form beibehalten. |
| Mond | Moon | `UI_OBJ_MOND` | UI-Form beibehalten. |
| Nachrichtensprecher | Newsreader | `UI_OBJ_NACHRICHTENSPRECHER` | UI-Form beibehalten. |
| Programmzeitschrift | TV guide | `UI_OBJ_PROGRAMMZEITSCHRIFT` | UI-Form beibehalten. |
| Zappmann | Zappmann | `UI_OBJ_ZAPPMANN` | UI-Form beibehalten. |
| Supermarkt | Supermarket | `UI_RAUM_SUPERMARKT` | UI-Form beibehalten. |
| Oma | Grandma | `UI_OBJ_OMA` | UI-Form beibehalten. |
| Kuchen | Cake | `UI_OBJ_KUCHEN` | UI-Form beibehalten. |
| Girlande | Garland | `UI_OBJ_GIRLANDE` | UI-Form beibehalten. |
| Geschenke | Presents | `UI_OBJ_GESCHENKE` | UI-Form beibehalten. |
| Maschine | Machine | `UI_OBJ_MASCHINE` | UI-Form beibehalten. |
| Ofentür | Oven door | `UI_OBJ_OFENTUER` | UI-Form beibehalten. |
| Druckmesser | Pressure gauge | `UI_OBJ_DRUCKMESSER` | UI-Form beibehalten. |
| Fassungen | Sockets | `UI_OBJ_FASSUNGEN` | UI-Form beibehalten. |
| Lampe | Lamp | `UI_OBJ_LAMPE` | UI-Form beibehalten. |
| Empfänger | Receiver | `UI_OBJ_EMPFAENGER` | UI-Form beibehalten. |
| Kanal 999 | Channel 999 | `UI_WELTNAME_WELT_4` | UI-Form beibehalten. |
| Zeitung | Newspaper | `UI_OBJ_ZEITUNG` | UI-Form beibehalten. |

#### Längenregister

8 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `FI_DACH_OPA_0200` | DE „Es läuft! Es läuft! Zwölf Minuten, dann ist alles anders!“<br>EN “It's working! It's working! Twelve minutes, and everything will be different!” | 57 / 77 | +35,1 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `FI_RUF_MAX_0400` | DE „Und was suchst du jetzt?“<br>EN “And what are you looking for now?” | 24 / 33 | +37,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `FI_RAET_NAR_0310` | DE „Die Maschine zappt.“<br>EN “The machine changes channel.” | 19 / 28 | +47,4 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `FI_HINT_PIX_0010` | DE „Dein Großvater brüllt, die Luke blinkt, und du stehst nur da.“<br>EN “Your grandfather is bellowing, the hatch is blinking, and you are just standing there.” | 61 / 86 | +41 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |
| `FI_AUFL_MAX_0376` | DE „… Nein. Wahrscheinlich nicht.“<br>EN “… No. Probably not.” | 29 / 19 | -34,5 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `FI_AUFL_OMA_0530` | DE „Knusprig. Wie von Mutti.“<br>EN “Crunchy. Like Mother used to make.” | 24 / 34 | +41,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `FI_WOHN_PIX_0330` | DE „Er hat … Er hat gesagt …“<br>EN “He … He said …” | 24 / 14 | -41,7 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `FI_ABSP_PIX_0200_2` | DE „Ich brauche einen Moment. Oder eine Dose. Am besten beides, und zwar in dieser Reihenfolge.“<br>EN “I need a moment. Or a tin. Ideally both, in that order.” | 91 / 55 | -39,6 % | Der Sinn passt in dieselbe Blase. Den Unterschied beim Timing berücksichtigen. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `FI_DACH_OPA_0040` | Opa | Natürlich ist es dunkel! Es ist Abend! Vier Welten an einem Nachmittag, das hält kein Tag aus! | Of course it's dark! It's evening! Four worlds in one afternoon, no day can take that! |
| `FI_DACH_MAX_0050` | Max | Opa, was ist das? | Grandpa, what is that? |
| `FI_DACH_OPA_0070` | Opa | Die Fernbedienung! Die goldene! Du hast sie! Gib sie her. Nein. Warte. Erst die anderen. | The remote! The golden one! You've got it! Give it here. No. Wait. The others first. |
| `FI_DACH_OPA_0090` | Opa | Erstens: das Drachenei, Modell ganz. Zweitens: das Pharaonenkorn, Modell fein wie Staub. | One: the dragon egg, unbroken model. Two: the pharaoh's grain, fine-as-dust model. |
| `FI_DACH_OPA_0100` | Opa | Drittens: die Ewige Energiezelle. Viertens: die Goldene Fernbedienung. Jetzt. | Three: the Eternal Energy Cell. Four: the Golden Remote. Now. |
| `FI_DACH_OPA_0102` | Opa | Die Fernbedienung, Max! Hand auf, Fernbedienung rein. Das ist der ganze Trick. | The remote, Max! Hand open, remote in. That's the whole trick. |
| `FI_DACH_NAR_0110` | Erzähltext | Max gibt sie ihm. Glitzer, ein leises Plopp: In Opas Hand ist sie grau und abgegriffen. | Max hands it over. Glitter, a soft pop: in Grandpa's hand it is grey and worn. |
| `FI_DACH_PIX_0160` | Pixel | Ei. Mehl. Batterie. Fernbedienung. | Egg. Flour. Battery. Remote. |
| `FI_DACH_PIX_0160_3` | Pixel | Jetzt sage ich es noch einmal, ganz leise. Ohne Amboss, wenn ich bitten darf. | Now I am saying it again, very quietly. Without an anvil, if you please. |
| `FI_DACH_OPA_0200` | Opa | Es läuft! Es läuft! Zwölf Minuten, dann ist alles anders! | It's working! It's working! Twelve minutes, and everything will be different! |
| `FI_DACH_OMA_0220` | Oma | Konrad? Ich bin's. Ich bin etwas früher. Mach bitte auf. | Konrad? It's me. I'm a bit early. Open up, please. |
| `FI_DACH_OPA_0230` | Opa | Nein. Nein, nein, nein. Nicht jetzt. Nicht sie. Nicht vor der Zeit! | No. No, no, no. Not now. Not her. Not before it's time! |
| `FI_RIEG_PIX_0040_2` | Pixel | Vierzehn Jahre, junger Mann. Ich habe auf seinem Schoß geschlafen. Ich habe ihm meinen Bauch gezeigt. | Fourteen years, young man. I slept on his lap. I showed him my belly. |
| `FI_RIEG_MAX_0090` | Max | Verriegelt. Richtig verriegelt. Das ist kein Bug, das ist ein Feature, und ich hasse es. | Locked. Properly locked. That's not a bug, that's a feature, and I hate it. |
| `FI_RIEG_MAX_0110` | Max | Opas Werk: Kupferrohre, Nieten, ein Manometer im roten Bereich und ein kleines rundes Fenster. Fehlt nur die Lebensleiste. | Grandpa's work: copper pipes, rivets, a pressure gauge in the red and a little round window. All it needs is a health bar. |
| `FI_RIEG_PIX_0130_2` | Pixel | Weltuntergang riecht nach Schwefel, das weiß jeder Kater. Das hier riecht nach … ich sage es nicht. | The end of the world smells of sulphur, every tomcat knows that. This smells of … I am not saying it. |
| `FI_RIEG_MAX_0150` | Max | Zwei Fassungen, beide zu. Da drin sind das Ei und das Mehl. Legendäre Artefakte. Ganz sicher. Was denn sonst. | Two sockets, both closed. The egg and the flour are in there. Legendary artefacts. Definitely. What else. |
| `FI_RIEG_MAX_0155` | Max | Ein legendäres Ei und ein legendäres Mehl. In meinem Kopf sagt ein alter Mann: „Es ist gefährlich, allein zu gehen.“ | A legendary egg and a legendary flour. In my head an old man says: "It's dangerous to go alone." |
| `FI_RIEG_MAX_0220` | Max | Der Zapp-O-Mat läuft noch. Kanal 999 zeigt ein leeres Studio und ein goldenes Sofa. Nein danke. | The Zap-O-Matic is still on. Channel 999 shows an empty studio and a golden sofa. No thanks. |
| `FI_RIEG_MAX_0240` | Max | Die Zeit läuft, Oma kommt, und die Luke ist zu. Das ist eine Folge, bei der jemand die Pause-Taste versteckt hat. | Time's running, Grandma's coming, and the hatch is shut. It's an episode where someone's hidden the pause button. |
| `FI_RIEG_MAX_0250` | Max | Opas Fundkiste. Ganz oben liegt eine Tüte Hundekuchen. Die aus der Zukunft, die da drüben noch Kekse waren. | Grandpa's lost-and-found box. On top is a bag of dog biscuits. The ones from the future that were still biscuits over there. |
| `FI_RIEG_PIX_0255` | Pixel | Die Hundekuchen haben die Reise überlebt. Leider. | The dog biscuits survived the journey. Sadly. |
| `FI_RIEG_PIX_0270_2` | Pixel | Ich habe nichts gesehen. Ich war nicht hier. Ich bin ein Gerücht. | I saw nothing. I was not here. I am a rumour. |
| `FI_RIEG_MAX_0280` | Max | Opas Fundkiste. Er wirft wirklich nichts weg. Und ich inzwischen auch nicht mehr, wie es aussieht. | Grandpa's lost-and-found box. He really never throws anything away. And these days neither do I, by the looks of it. |
| `FI_RUF_PIX_0010` | Pixel | Wir brauchen Hilfe, und zwar von drüben. | We need help, and it has to come from over there. |
| `FI_RUF_NAR_0060` | Erzähltext | Zeldina klettert aus dem Bildschirm, klopft sich den Staub ab und sieht sich um wie bei einer Besichtigung. | Zeldina climbs out of the screen, dusts herself off and looks around as if she's at a viewing. |
| `FI_RUF_MAX_0110` | Max | Kanal 7. Archimedes! Ramses! Irgendwer! | Channel 7. Archimedes! Ramses! Anyone! |
| `FI_RUF_RAM_0130` | Ramses | Soll ich helfen? Oder lieber nicht? Ich überlege. Ich melde mich. Vielleicht. Ziemlich sicher vielleicht. | Should I help? Or rather not? I'm thinking it over. I'll get back to you. Maybe. Quite definitely maybe. |
| `FI_RUF_HER_0140` | Hermes | Eilmeldung! Jemand braucht Hilfe! Ich sage es sofort weiter! | Breaking news! Somebody needs help! I'll pass it on at once! |
| `FI_RUF_MAX_0150` | Max | Danke. Sehr hilfreich. Alle. | Thanks. Very helpful. All of you. |
| `FI_RUF_MAX_0160` | Max | Kanal 42. Hallo? Jemand mit Gelenken? | Channel 42. Hello? Anyone with joints? |
| `FI_RUF_HAU_0170` | Modell 08/15 | Servus, Bursche. Verriegelt, sagst du? Ordnungsgemäß? Dann komm ich. Ordnung ist mein Fach. | Servus, lad. Locked, you say? Properly? Then I'm coming. Order is my speciality. |
| `FI_RUF_HAU_0190` | Modell 08/15 | Ich komme wieder. Habe ich gesagt. Ich halte Wort. Ich halte alles, was man mir hinhält. | I'll be back. I said so. I keep my word. I keep hold of anything you hand me. |
| `FI_RUF_PIX_0230_2` | Pixel | Ich sage das nicht als Vorwurf. Ich sage es fürs Protokoll, und das Protokoll vergisst nichts. | I do not say that as a reproach. I say it for the record, and the record forgets nothing. |
| `FI_RUF_MAX_0240` | Max | Kanal 999. Flimmer? Irgendwer? | Channel 999. Flimmer? Anyone? |
| `FI_RUF_NAR_0280` | Erzähltext | Auf dem goldenen Sofa sitzt niemand. Ein Zettel liegt darauf: „Bin aufgestanden. Z.“ | Nobody is sitting on the golden sofa. There's a note on it: "Got up. Z." |
| `FI_RUF_ZEL_0300` | Zeldina | Also. Eine Prinzessin, ein Kater, ein Junge und ein durchgedrehter Erfinder. Das hat in jedem Märchen gereicht, also reicht es hier auch. | So. A princess, a cat, a boy and an inventor who's lost it. That was enough in every fairy tale, so it'll be enough here. |
| `FI_RUF_ZEL_0310` | Zeldina | Also. Eine Prinzessin, ein Kater, ein Junge, ein Hausmeister und ein durchgedrehter Erfinder. Das ist fast eine WG. | So. A princess, a cat, a boy, a caretaker and an inventor who's lost it. That's practically a flatshare. |
| `FI_RAET_OPA_0080` | Opa | Die Zündkapsel! Wo ist die Zündkapsel? Ich hatte sie! Ich hatte sie, als es geklingelt hat! | The detonator! Where's the detonator? I had it! I had it when the doorbell rang! |
| `FI_RAET_PIX_0130` | Pixel | Er hält eine Ofentür und grüßt sie dabei. Das ist der höflichste Roboter, den ich kenne. | He is holding an oven door and greeting it. That is the politest robot I know. |
| `FI_RAET_MAX_0140` | Max | Der Kochlöffel klemmt in der Ofentür, er klebt, und er hält. Ich nenne das eine Bindung. | The wooden spoon is wedged in the oven door, it sticks, and it holds. I call that a bond. |
| `FI_RAET_PIX_0150_2` | Pixel | Ich weine nicht. Ich bin nur nah dran, und das liegt am Dampf. | I am not weeping. I am just close to it, and that is the steam. |
| `FI_RAET_MAX_0220` | Max | Gib her. Nein, nicht ablecken. Gib her. | Give it here. No, don't lick it. Give it here. |
| `FI_RAET_MAX_0240` | Max | Eine ganz normale Fernbedienung: lauter, leiser, Programm, Stumm und oben eine rote Taste. Die rote ist bei allen gleich. | A completely normal remote: volume up, volume down, channel, mute and a red button at the top. The red one's the same on all of them. |
| `FI_RAET_MAX_0245` | Max | Die rote Taste ist ganz abgegriffen. Das ist bei jeder Fernbedienung so, weil jeder zuerst auf Rot drückt. | The red button is all worn. That's the case on every remote, because everyone presses red first. |
| `FI_RAET_OPA_0250` | Opa | Du hast sie! Gib sie mir! Nein! Nicht auf das Werk richten! | You've got it! Give it to me! No! Don't point it at the work! |
| `FI_RAET_PIX_0370` | Pixel | Erst die Tür halten, dann stoppen. In dieser Reihenfolge, genau wie bei Dosen: erst öffnen, dann fressen. | Hold the door first, then stop it. In that order, just like with tins: open first, then eat. |
| `FI_RAET_PIX_0370_2` | Pixel | Und leck dir das nicht ab. Doch. Leck es ab. Berichte mir. | And do not lick that off. Actually, do. Lick it off. Report back to me. |
| `FI_HINT_PIX_0070_2` | Pixel | Jemand sollte also die Tür halten. Ich nicht, ich bin für so etwas zu flauschig. | So someone ought to hold the door. Not me, I am far too fluffy for that kind of thing. |
| `FI_HINT_PIX_0080` | Pixel | Hier steht ein Roboter, der Türen hält, seit er gebaut wurde. Frag ihn. Höflich. Er ist Österreicher. | There is a robot here who has been holding doors since he was built. Ask him. Politely. He is Austrian. |
| `FI_HINT_PIX_0190` | Pixel | Alles erledigt. Die Luke geht gleich auf. Ich würde mich jetzt hinsetzen, wenn ich du wäre. Ich bin nicht du. Ich sitze schon. | All done. The hatch is about to open. I would sit down now if I were you. I am not you. I am already sitting. |
| `FI_HINT_PIX_0210` | Pixel | In der Fundkiste liegt Omas Kekstüte. Ich nenne das nicht Kekse. Ich habe daran gerochen. | Granny's biscuit bag is in the lost-and-found box. I would not call those biscuits. I have smelled them. |
| `FI_AUFL_MAX_0090` | Max | Opa. Was ist das für eine Maschine. | Grandpa. What kind of machine is that. |
| `FI_AUFL_OPA_0140` | Opa | Mehl. Type 405. Fein wie Staub. Das war wichtig, das mit dem Staub. | Flour. Type 405. Fine as dust. That was important, the dust thing. |
| `FI_AUFL_MAX_0150` | Max | Die Ewige Energiezelle. | The Eternal Energy Cell. |
| `FI_AUFL_OPA_0160` | Opa | Eine Batterie. AA. Für die Fernbedienung. Sie hält ewig, wenn man sie nicht benutzt. | A battery. AA. For the remote. It lasts forever if you don't use it. |
| `FI_AUFL_NAR_0190` | Erzähltext | Niemand sagt etwas. Zeldina sieht die Decke an, als prüfe sie Feuchtigkeit. | Nobody says anything. Zeldina looks at the ceiling as if checking for damp. |
| `FI_AUFL_OPA_0230` | Opa | Ich war schon mal drin. Im Zapp-O-Mat. Einmal. Zum Testen. Durch alle Kanäle. | I've been inside before. In the Zap-O-Matic. Once. To test it. Through every channel. |
| `FI_AUFL_OPA_0280_2` | Opa | In der letzten Folge habe ich live einen Backofen vorgeführt. Er ist explodiert. Live. Mit Teig. Auf Zappi. | In the last episode I demonstrated an oven live. It exploded. Live. With dough. All over Zappi. |
| `FI_AUFL_MAX_0300` | Max | Deshalb die Reiseposter. Deshalb die Kiste mit den Fernbedienungen. Und deshalb „Vorheizen“. | That's why the travel posters. That's why the box of remotes. And that's why "preheat". |
| `FI_AUFL_OPA_0330` | Opa | Der rote Kreis. Heute. Omas Geburtstag. | The red circle. Today. Grandma's birthday. |
| `FI_AUFL_PIX_0540_2` | Pixel | Sie hat es gegessen. Freiwillig. Mit Genuss. | She ate it. Voluntarily. With relish. |
| `FI_AUFL_OMA_0550` | Oma | Gut. Der Kuchen kommt runter. Alle kommen runter. Auch die mit dem Stab und der mit dem Blech. | Right. The cake comes downstairs. Everyone comes downstairs. Including the one with the wand and the one made of tin. |
| `FI_AUFL_OMA_0550_2` | Oma | Ich habe Geburtstag, und ich feiere ihn nicht auf einem Dachboden. | It's my birthday, and I'm not celebrating it in an attic. |
| `FI_AUFL_OMA_0555` | Oma | Gut. Der Kuchen kommt runter. Alle kommen runter. Auch die mit dem Stab und der mit dem Fell. | Right. The cake comes downstairs. Everyone comes downstairs. Including the one with the wand and the one with the fur. |
| `FI_AUFL_OMA_0555_2` | Oma | Ich habe Geburtstag, und ich feiere ihn nicht auf einem Dachboden. | It's my birthday, and I'm not celebrating it in an attic. |
| `FI_AUFL_PIX_0560` | Pixel | Sie hat nicht ein einziges Mal die Stimme erhoben. Das ist Macht, junger Mann, echte Macht. | She did not raise her voice once. That is power, young man, real power. |
| `FI_WOHN_PIX_0060_2` | Pixel | Ich war der Einzige in diesem Haus, der hingesehen hat. Ich erwarte keine Entschuldigung. Doch, eigentlich schon. | I was the only one in this house who looked. I do not expect an apology. Actually, I do. |
| `FI_WOHN_MAX_0100` | Max | Bis auf das Tortenfoto guckt Oma auf jedem Bild, als hätte jemand ihren Geburtstag vergessen. Jetzt weiß ich endlich, warum. | Apart from the cake photo, Grandma looks like someone's forgotten her birthday in every picture. Now I finally know why. |
| `FI_WOHN_MAX_0120` | Max | Der Zapp-O-Mat steht jetzt im Wohnzimmer. Opa sagt, Fernsehen zum Geburtstag sei Tradition. Oma sagt nichts. Das ist schlimmer. | The Zap-O-Matic is in the living room now. Grandpa says TV on birthdays is a tradition. Grandma says nothing. That's worse. |
| `FI_WOHN_MAX_0125` | Max | Der Zapp-O-Mat zeigt ein buntes Streifenbild, und Flimmer winkt aus der Ecke. Ich wink zurück. Keiner hier versteht, warum. | The Zap-O-Matic is showing some colourful stripy picture, and Flimmer is waving from the corner. I wave back. Nobody here gets why. |
| `FI_WOHN_MAX_0135` | Max | Ich hab die Fernbedienung genau in ihren Staubrand gelegt. Passt perfekt. Das Sofa seufzt. Ich auch. | I put the remote exactly in its dust outline. Perfect fit. The sofa sighs. So do I. |
| `FI_WOHN_MAX_0150` | Max | Der Hausmeister spült, und zwar unaufgefordert. Oma sieht ihm dabei zu wie einem Sonnenuntergang. | The caretaker is washing up, without being asked. Grandma watches him like a sunset. |
| `FI_WOHN_MAX_0160` | Max | Seite 3. Ein Ei, weich. Irgendwas aus Mehl. Batterien. Milch. | Page 3. An egg, soft-boiled. Something made of flour. Batteries. Milk. |
| `FI_WOHN_MAX_0165` | Max | Ganz unten auf Seite 3 steht noch: „Nächstes Jahr: Sofa für zwei.“ In Pixels Pfotenschrift. | At the very bottom of page 3 it also says: "Next year: sofa for two." In Pixel's paw-writing. |
| `FI_WOHN_PIX_0170` | Pixel | Ich war die ganze Zeit der Einzige mit einem Plan. Das darfst du gern weitererzählen. | I was the only one with a plan the whole time. Feel free to tell people. |
| `FI_WOHN_OMA_0190_2` | Oma | Der Teig hat mich getroffen. Ich dachte: Den nehme ich. | The dough hit me. I thought: he's the one. |
| `FI_WOHN_NAR_0220` | Erzähltext | Die Tür geht auf. Max' Mutter kommt herein, Jacke noch an, Schlüssel in der Hand. | The door opens. Max's mother comes in, jacket still on, keys in hand. |
| `FI_WOHN_NAR_0220_3` | Erzähltext | Sie atmet einmal durch. | She takes one deep breath. |
| `FI_WOHN_NAR_0225` | Erzähltext | Die Tür geht auf. Max' Mutter kommt herein, Jacke noch an, Schlüssel in der Hand. | The door opens. Max's mother comes in, jacket still on, keys in hand. |
| `FI_WOHN_NAR_0225_3` | Erzähltext | Sie atmet einmal durch. | She takes one deep breath. |
| `FI_WOHN_MUT_0270` | M.U.T.T.I. | Eier. Mehl. Batterien. Fernbedienung finden. | Eggs. Flour. Batteries. Find the remote. |
| `FI_WOHN_OPA_0290` | Opa | Das Passwort. Ehrenwort eines Wissenschaftlers. Hier. | The password. A scientist's word of honour. Here. |
| `FI_WOHN_PIX_0330_2` | Pixel | Hat das jemand aufgenommen? Opa! Lief die Kamera? Irgendeine Kamera? | Did anyone record that? Grandpa! Was the camera running? Any camera? |
| `FI_WOHN_MAX_0380` | Max | Nein, danke. Das ist eine Quest für eine Person. Bleib ruhig, Oma hat bestimmt noch Fragen zur Kaltmiete. | No, thanks. This is a one-person quest. You stay, Grandma's bound to have more questions about the rent. |
| `FI_WOHN_PIX_0410` | Pixel | Ich sage etwas. Ich sage es nur später, wenn ich wieder sitzen kann. | I am saying something. I am just saying it later, when I can sit again. |
| `FI_INV_PIX_0015` | Pixel | Ein Ei. Drei Minuten, weich, mit Salz. Ich sage das nicht als Drohung. Ich sage das als Vision. | An egg. Three minutes, soft, with salt. I am not saying that as a threat. I am saying it as a vision. |
| `FI_INV_MAX_0040` | Max | Ein Sack Mehl. Gold war nur die Verpackung. Opa nennt das Marketing. | A sack of flour. The gold was just the packaging. Grandpa calls it marketing. |
| `FI_INV_PIX_0045` | Pixel | Mehl. Daraus macht man Dinge mit Kruste. Ich habe es dir in Ägypten gesagt. Ich sage es nicht noch mal. Doch, gerade eben. | Flour. You make things with a crust out of it. I told you in Egypt. I am not saying it again. Oh, I just did. |
| `FI_INV_MAX_0050` | Max | Die Ewige Energiezelle. Sie summt ganz leise. Wenn ich sie ans Ohr halte, höre ich die Zukunft. Sie klingt nach Regen. | The Eternal Energy Cell. It hums very quietly. When I hold it to my ear, I can hear the future. It sounds like rain. |
| `FI_INV_MAX_0070` | Max | Die Goldene Fernbedienung, ohne Zelle. Grau und leicht, als hätte sie gerade gemerkt, dass sie aus Plastik ist. | The Golden Remote, without the cell. Grey and light, as if it had just realised it's made of plastic. |
| `FI_ABSP_NAR_0100` | Erzähltext | Foto 1: Alle um den Couchtisch, der Kuchen angeschnitten, Oma mit Gabel, Opa mit Mehl im Haar. Im Zapp-O-Mat winken Kalle und Flimmer. Unterschrift: „Der Kuchen war keine Lüge.“ | Photo 1: everyone round the coffee table, the cake cut, Grandma with a fork, Grandpa with flour in his hair. Kalle and Flimmer wave from the Zap-O-Matic. Caption: "The cake was not a lie." |
| `FI_ABSP_NAR_0110_2` | Erzähltext | Oma hält das andere Ende. Unterschrift: „Der Dachboden wäre frei.“ | Grandma holds the other end. Caption: "The attic would be available." |
| `FI_ABSP_NAR_0120_2` | Erzähltext | Hermes kommt zur Tür herein, zu spät. Unterschrift: „Heureka. Schon wieder.“ | Hermes comes through the door, too late. Caption: "Eureka. Again." |
| `FI_ABSP_NAR_0130` | Erzähltext | Foto 4: Die Goblins singen im Treppenhaus, Schilder mit Silben in der Hand, Opa dirigiert mit dem Kochlöffel. Unterschrift: „Knuddel-Puddi, hau den Teig.“ | Photo 4: the goblins sing in the stairwell, holding signs with syllables. Grandpa conducts with the wooden spoon. Caption: "Cuddles-Pudding, hit the dough." |
| `FI_ABSP_NAR_0140` | Erzähltext | Foto 4: Grimmzahn mit Schlüsselbund inspiziert Opas Backofen. | Photo 4: Grimtooth with a bunch of keys inspects Grandpa's oven. |
| `FI_ABSP_NAR_0140_2` | Erzähltext | Er beschwert sich bei Modell 08/15. | He complains to Model 08/15. |
| `FI_ABSP_NAR_0140_3` | Erzähltext | Unterschrift: „Hausmeister unter sich.“ | Caption: "Caretakers among themselves." |
| `FI_ABSP_NAR_0145` | Erzähltext | Foto 4: Grimmzahn mit Schlüsselbund inspiziert Opas Backofen. | Photo 4: Grimtooth with a bunch of keys inspects Grandpa's oven. |
| `FI_ABSP_NAR_0145_2` | Erzähltext | Er beschwert sich bei Pixel. Pixel beschwert sich zurück. | He complains to Pixel. Pixel complains back. |
| `FI_ABSP_NAR_0145_3` | Erzähltext | Unterschrift: „Hausmeister unter sich.“ | Caption: "Caretakers among themselves." |
| `FI_ABSP_NAR_0150_2` | Erzähltext | Pixel liegt darauf, ein Auge offen, und sieht zur Tür. Unterschrift: „Er holt sie.“ | Pixel lies on it, one eye open, looking at the door. Caption: "He's getting it." |
| `FI_ABSP_WAL_0160_2` | Waldemar | Doch heute, ihr Leute, heut hab ich gewählt: Ich singe! Und niemand fällt ins Wasser! | But today, my friends, today I chose: I'll sing! And nobody falls in the water! |
| `FI_ABSP_WAL_0180` | Waldemar | Regel vierzehn b: Was man leiht, gibt man wieder. | Clause fourteen b: what you borrow, you give back. |
| `FI_ABSP_WAL_0180_2` | Waldemar | Regel eins, ganz neu: Man singt seine Lieder! | Clause one, brand new: you sing your own track! |
| `FI_ABSP_PIX_0200_2` | Pixel | Ich brauche einen Moment. Oder eine Dose. Am besten beides, und zwar in dieser Reihenfolge. | I need a moment. Or a tin. Ideally both, in that order. |

**Durchgang G abgeschlossen.**

## Durchgang H · Systemtexte · Ersatzsätze, Wiederholungen und Gesprächsende

`4_sprache/8_SYS_de_en.csv` · 108 Blasen, davon 0 Erzähltext.

### 1. Zusammenfassung

Die Ersatzsätze werden einzeln ausgelöst. Auffällig wird der Pool dort, wo verschiedene Reaktionen regelmäßig mit einer Erläuterung der eigenen Pointe enden. Bei „beschlafen“ kippt der deutsche Sinn, und bei „posture“ geht die zweite Bedeutung von Haltung verloren. Max’ Kommentar über das Verhalten von Teenagern klingt nach einer Außenbeobachtung. Geschätzter Anteil mit hörbar schablonenhaftem Ton auf Deutsch 7–11 %, auf Englisch 8–12 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SYS_ERS_PIX_0180_2` | DE | DE „Und was man nicht beschlafen kann, hat in meinen Augen keinen Zweck.“<br>EN “And what cannot be slept on serves, in my view, no purpose.” | 1, 2 | hoch | „beschlafen“ hat im heutigen Deutsch eine sexuelle Lesart. Die zieht die Aufmerksamkeit vom Kater ab, der eben noch einen Schlafplatz begutachtet hat. | Und wenn ich mich darauf nicht einmal für ein Nickerchen ausstrecken kann, wozu soll es dann gut sein? |
| `SYS_ERS_PIX_0270` | EN | DE „Dafür müsste ich aufstehen, mich strecken und meine Haltung aufgeben.“<br>EN “For that I would have to get up, stretch and abandon my posture.” | 4, 5 | mittel | „abandon my posture“ bildet nur die Körperhaltung ab und klingt steif im falschen Sinn. Pixel will liegen bleiben und dabei seine Würde behalten. „position“ kann beides. | That would require me to get up, stretch and give up a position I have taken some trouble to maintain. |
| `SYS_ERS_PIX_0280` | EN | DE „Ich fühle mich davon nicht angesprochen. Ich fühle mich grundsätzlich selten angesprochen,“<br>EN “I do not feel addressed. I rarely feel addressed at all,” | 4, 5 | mittel | „I do not feel addressed“ übersetzt eine deutsche Redensart. Der englische Anfang muss offen genug bleiben, damit das Geräusch einer sich öffnenden Dose in der Folgeblase wie ein Ruf klingt. | I believe you are addressing the wrong cat. Very little ever calls to me personally, |
| `SYS_ERS_PIX_0300` | EN | DE „Wenn das klappt, fresse ich einen Besen.“<br>EN “If that works, I shall eat my own tail.” | 4, 5 | mittel | „eat my own tail“ ist eine verständliche Wette, aber keine geläufige Redensart. Die Rückversicherung in der Folgeblase funktioniert gerade deshalb, weil Pixel eine feste Redensart wörtlich nimmt. | If that works, I shall eat my hat. |
| `SYS_ERS_PIX_0300_2` | EN | DE „Du kannst beruhigt sein, der Besen ist nicht in Gefahr.“<br>EN “You may rest easy, the tail is in no danger.” | 5 | mittel | Der Gag aus 0300 braucht denselben angeblich gefährdeten Gegenstand. Der Wechsel vom Schwanz zum Hut kostet das Katzenbild. Dafür entsteht das englische Gegenstück zur Besen-Redensart. | You may rest easy. My hat is in no danger whatsoever. |
| `SYS_PLA_MAX_0030` | DE + EN | DE „Smalltalk aufgebraucht. Für einen Teenager war das ziemlich viel.“<br>EN “Small talk used up. For a teenager, that was quite a lot.” | 2, 3 | mittel | Max beurteilt die Gesprächsmenge wie ein Erwachsener, der Jugendliche beobachtet. Sein Alter lässt sich in seiner eigenen Stimme mit demselben Witz unterbringen. | DE „Smalltalk ist alle. Ich bin sechzehn. Normalerweise wär ich nach dem ersten ‚Und sonst so?‘ schon weg.“ EN “That’s my small talk used up. I’m sixteen. I’m usually gone by the first ‘So, what’s new?’” |
| `SYS_ERS_PIX_0210_2` | DE + EN | DE „Du darfst raten, wofür ich mich entscheide. Ein Tipp: Es hat mit Augenzumachen zu tun.“<br>EN “You may guess which I choose. A hint: it involves closing my eyes.” | 2, 3 | mittel | Nach Pixels Wahl zwischen Helfen und Schlafen erklärt „Augenzumachen“ die bereits fertige Pointe. Er kann den Tipp mit geschlossenen Augen austeilen. | DE „Du darfst raten, wofür ich mich entscheide. Weck mich bitte erst, wenn du die Antwort hast.“ EN “You may guess which I shall choose. Kindly wake me when you have worked it out.” |
| `SYS_ERS_MAX_0230` | EN | DE „Ich lass die Finger davon. Zumindest die meisten.“<br>EN “I'm keeping my hands off it. Most of my fingers, anyway.” | 4, 5 | mittel | Die englische erste Hälfte wechselt auf Hände, die Korrektur zählt aber Finger. Derselbe Körperteil muss in beiden Takten stehen. | I’m keeping my fingers well away from that. Well, most of them. |
| `SYS_WDH_MAX_0120` | DE + EN | DE „Hier gibt's nichts mehr zu entdecken, außer vielleicht meiner Ungeduld.“<br>EN “There's nothing left to discover here, except maybe my impatience.” | 2, 3 | mittel | Im Wiederholungspool führt neben dieser Zeile auch 0160 auf die abstrakte Geduld. Hier spricht Max, als müsse er seine Ungeduld beim Gegenstand erst entdecken. Seine Hand an der Maus gibt ihm etwas zu tun. | DE „Immer noch nichts zu entdecken. Mein Klickfinger zuckt schon, wenn ich das Ding nur sehe.“ EN “Still nothing to see. My clicking finger’s starting to twitch just looking at this thing.” |
| `SYS_WDH_MAX_0170` | EN | DE „Wenn es wenigstens blinken würde. Dann wüsste ich, dass es mich mag.“<br>EN “If it at least blinked. Then I'd know it likes me.” | 4 | niedrig | „If it at least blinked“ stellt „at least“ an die deutsche Position und endet als halber Bedingungssatz. Max’ heimlicher Wunsch ist die Pointe. | I wish it’d at least blink at me. Then I’d know it liked me. |

### 3. Muster-Liste KI-Klang

„Ungeduld“ in `SYS_WDH_MAX_0120` und „Geduld“ in `SYS_WDH_MAX_0160` liefern denselben gedanklichen Schluss mit anderem Vorzeichen. Das sind Alternativen aus dem Wiederholungspool. Eine Aufnahme zu variieren genügt. Die kurzen Neins im Ersatzpool erfüllen dagegen ihren Zweck im Klickrhythmus.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Gegensatz mit „sondern“ oder „weder … noch“ | 2 | `SYS_ERS_PIX_0130`, `SYS_ERS_PIX_0150_2` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 2 | `SYS_ERS_PIX_0150`, `SYS_ERS_PIX_0170` |
| Satzinternes Etikett mit Doppelpunkt | 4 | `SYS_ERS_MAX_0130`, `SYS_ERS_PIX_0200`, `SYS_ERS_PIX_0210_2`, `SYS_WDH_MAX_0060` |
| Drei kurze Takte, jeweils höchstens drei Wörter | 2 | `SYS_ERS_MAX_0210`, `SYS_WDH_MAX_0200` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Negative Gegenüberstellung mit „not … but“, „neither … nor“ oder „not X, [it is] Y“ | 2 | `SYS_ERS_PIX_0130`, `SYS_ERS_PIX_0180` |
| Nachgeschobene Erläuterung über das eigene Sprechen | 2 | `SYS_ERS_PIX_0150`, `SYS_ERS_PIX_0170` |
| Satzinternes Etikett mit Doppelpunkt | 4 | `SYS_ERS_MAX_0130`, `SYS_ERS_PIX_0200`, `SYS_ERS_PIX_0210_2`, `SYS_WDH_MAX_0060` |

### 4. Wortspiele und Pointen im Englischen

- `SYS_ERS_PIX_0270`. „abandon my posture“ bildet nur die Körperhaltung ab und klingt steif im falschen Sinn. Pixel will liegen bleiben und dabei seine Würde behalten. „position“ kann beides. Sprechfassung bzw. UI-Text: That would require me to get up, stretch and give up a position I have taken some trouble to maintain.

- `SYS_ERS_PIX_0280`. „I do not feel addressed“ übersetzt eine deutsche Redensart. Der englische Anfang muss offen genug bleiben, damit das Geräusch einer sich öffnenden Dose in der Folgeblase wie ein Ruf klingt. Sprechfassung bzw. UI-Text: I believe you are addressing the wrong cat. Very little ever calls to me personally,

- `SYS_ERS_PIX_0300`. „eat my own tail“ ist eine verständliche Wette, aber keine geläufige Redensart. Die Rückversicherung in der Folgeblase funktioniert gerade deshalb, weil Pixel eine feste Redensart wörtlich nimmt. Sprechfassung bzw. UI-Text: If that works, I shall eat my hat.

- `SYS_ERS_PIX_0300_2`. Der Gag aus 0300 braucht denselben angeblich gefährdeten Gegenstand. Der Wechsel vom Schwanz zum Hut kostet das Katzenbild. Dafür entsteht das englische Gegenstück zur Besen-Redensart. Sprechfassung bzw. UI-Text: You may rest easy. My hat is in no danger whatsoever.

- `SYS_ERS_MAX_0230`. Die englische erste Hälfte wechselt auf Hände, die Korrektur zählt aber Finger. Derselbe Körperteil muss in beiden Takten stehen. Sprechfassung bzw. UI-Text: I’m keeping my fingers well away from that. Well, most of them.

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Dose und Thunfischdose | Dose | tin | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Opa und Großvater | Opa | Grandpa | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Pixel | Pixel | Pixel | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max | Max | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Nase | Nose | `UI_OBJ_NASE`, `UI_OBJ_NASE_IM_SAND` | UI-Form beibehalten. |
| Handy | Phone | `UI_OBJ_HANDY` | UI-Form beibehalten. |
| Empfang | Reception | `UI_RAUM_EMPFANG` | UI-Form beibehalten. |

#### Längenregister

2 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `SYS_ERS_MAX_0010` | DE „Nein.“<br>EN “No.” | 5 / 3 | -40 % | Kurze Replik. Der Zeichenabstand allein rechtfertigt keine Neuaufnahme. |
| `SYS_ERS_PIX_0280` | DE „Ich fühle mich davon nicht angesprochen. Ich fühle mich grundsätzlich selten angesprochen,“<br>EN “I do not feel addressed. I rarely feel addressed at all,” | 90 / 56 | -37,8 % | Inhalt oder Form in der Fundtabelle bearbeitet. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `SYS_ERS_PIX_0130` | Pixel | Das ist weder essbar noch zum Draufschlafen geeignet. | That is neither edible nor suitable for sleeping on. |
| `SYS_ERS_MAX_0130` | Max | Opa würde jetzt sagen: Früher ging das. Bei Opa ging früher alles. | Grandpa would say: that used to work. With Grandpa, everything used to work. |
| `SYS_ERS_MAX_0210` | Max | Hm. Nein. Hm. Immer noch nein. | Hm. No. Hm. Still no. |
| `SYS_ERS_PIX_0150` | Pixel | Versuch es mit Thunfisch. Ich sage das nicht aus Eigennutz, | Try tuna. I do not say this out of self-interest, |
| `SYS_ERS_PIX_0150_2` | Pixel | sondern weil die Erfahrung lehrt, dass sich fast jedes Problem mit Thunfisch lösen lässt. | but because experience teaches that almost any problem can be solved with tuna. |
| `SYS_ERS_PIX_0170` | Pixel | Nein. Und ich sage das als jemand, der seit Jahren beruflich Nein sagt. | No. And I say that as someone who has been saying no professionally for years. |
| `SYS_ERS_PIX_0180` | Pixel | Darauf kann man nicht schlafen. Ich habe es nicht ausprobiert, aber ich sehe so etwas. | One cannot sleep on that. I have not tried, but I can tell these things. |
| `SYS_ERS_PIX_0200` | Pixel | Das riecht nach einem Fehler. Und bevor du fragst: Ja, Fehler haben einen Geruch, | That smells like a mistake. And before you ask: yes, mistakes have a smell, |
| `SYS_ERS_PIX_0210_2` | Pixel | Du darfst raten, wofür ich mich entscheide. Ein Tipp: Es hat mit Augenzumachen zu tun. | You may guess which I choose. A hint: it involves closing my eyes. |
| `SYS_WDH_MAX_0060` | Max | Spoiler: Es ist immer noch dasselbe. | Spoiler: it's still the same. |
| `SYS_WDH_MAX_0200` | Max | Okay. Ich hab's. Ich hab's wirklich. | Okay. I've got it. I've really got it. |

**Durchgang H abgeschlossen.**

## Durchgang I · Oberfläche · Menüs, Eingaben, Orte und Gegenstände

`4_sprache/9_oberflaeche_de_en.csv` · 1.074 UI-Einträge.

### 1. Zusammenfassung

Vorrang hat der Widerspruch zwischen dem Versprechen beim ersten Start und dem tatsächlichen Schalter für Flackern. Beim Packen ist unklar, welchen Gegenstand man ansehen soll, und mehrere Bestätigungen nennen nur die Maus. „Paw“ wechselt zwischen Bedienhilfe und Erfolgsbeschreibung die Form. Die wiederholten Menü-, Rätsel- und Erfolgsmuster erfüllen überwiegend eine Orientierungsfunktion. Geschätzter Anteil mit hörbar schablonenhaftem Ton in der UI-Lektüre auf Deutsch unter 1 %, auf Englisch unter 1 %.

### 2. Fundtabelle

| ID | Sprache | Zitat | Prüfpunkt (1–8) | Schwere | Problem | Vorschlag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `UI_EPILEPSIE` | DE + EN | DE „Bei sehr wenigen Menschen können blinkende Lichter oder schnelle Bildwechsel epileptische Anfälle auslösen, auch ohne dass sie vorher davon wussten. Wenn dir beim Spielen schwindelig wird oder du Zuckungen bemerkst, hör sofort auf. In den Optionen unter Barrierefreiheit kannst du Flackern und Bildschirmwackeln abschalten.“<br>EN “In a very small number of people, flashing lights or rapid image changes can trigger epileptic seizures, even if they have never had one before. If you feel dizzy or notice twitching while playing, stop right away. Under Options › Accessibility you can turn off flicker and screen shake.” | 6, 8 | hoch | Der Starttext verspricht, das Flackern abschalten zu können. Die Option und die Systemspezifikation sprechen ausdrücklich von Reduzieren. Zudem sind „vorher nichts davon wissen“ und „never had one before“ verschiedene Aussagen. Den Bezug auf die bisher unbekannte Empfindlichkeit aus DE in EN übernehmen. | DE „Bei sehr wenigen Menschen können blinkende Lichter oder schnelle Bildwechsel epileptische Anfälle auslösen. Das kann auch passieren, wenn du bisher nichts von dieser Empfindlichkeit wusstest. Wenn dir beim Spielen schwindelig wird oder du Zuckungen bemerkst, hör sofort auf. Unter Optionen › Barrierefreiheit kannst du Flackern reduzieren und Bildschirmwackeln abschalten.“ EN “In a very small number of people, flashing lights or rapid image changes can trigger epileptic seizures. This can happen even if you didn’t know you were sensitive to these effects. If you feel dizzy or notice twitching while playing, stop right away. Under Options › Accessibility you can reduce flicker and turn off screen shake.” |
| `UI_TASCHE_HILFE` | DE + EN | DE „Auswählen packt ein oder aus. Ansehen: Pixel fragen.“<br>EN “Select to pack or unpack. Look to ask Pixel.” | 7, 8 | hoch | „Auswählen packt ein“ lässt das Objekt der Auswahl offen. „Look to ask Pixel“ kann wie eine Aufforderung wirken, Pixel anzusehen. Die Aktion bezieht sich auf den Gegenstand. Die neutralen Aktionsnamen funktionieren auch mit Controller. | DE „Wähle einen Gegenstand zum Einpacken oder Auspacken. Mit ‚Ansehen‘ fragst du Pixel danach.“ EN “Select an item to pack or unpack it. Use ‘Look at’ to ask Pixel about it.” |
| `UI_NOTIZBUCH_LEER` | EN | DE „Gerade ist nichts offen.“<br>EN “Nothing is open right now.” | 4, 8 | mittel | „Nothing is open“ kann im Notizbuch wie ein geschlossener Laden oder ein geschlossenes Fenster klingen. Gemeint ist die leere Zielliste. | No outstanding goals at the moment. |
| `UI_OPT_LIZENZEN` | EN | DE „Lizenzen“<br>EN “Licenses” | 4, 8 | mittel | Im Reiternamen steht das Substantiv. Britisch schreibt man dieses mit c. | Licences |
| `UI_OPT_UNTERTITEL_HILFE` | DE + EN | DE „Zeilen ohne Aufnahme und Lieder behalten ihren Text.“<br>EN “Lines without a recording and songs keep their text.” | 1, 4, 8 | mittel | „behalten ihren Text“ lässt offen, was passiert, wenn man den Schalter ausschaltet. Entscheidend ist, wann Untertitel trotzdem sichtbar bleiben. | DE „Bei Liedern und bei Zeilen ohne Sprachaufnahme siehst du die Untertitel auch dann, wenn du sie ausschaltest.“ EN “Songs and lines without a voice recording still show subtitles when you turn this off.” |
| `UI_OPT_FARBENBLIND_HILFE` | EN | DE „Name vor jeder Sprechblase, Formen zu den Farben“<br>EN “Speaker names in speech bubbles, shapes next to colours” | 6, 8 | mittel | DE nennt die Position vor jeder Blase. „in speech bubbles“ beschreibt einen anderen Ort und sagt nicht, dass die Zuordnung für jede Blase erfolgt. Beide Orientierungshilfen nennen. | A name before each speech bubble and a shape beside each colour |
| `UI_MENUE_HAUPTMENUE_SICHER` | DE + EN | DE „Noch mal klicken: Was nicht gespeichert ist, geht verloren.“<br>EN “Click again: anything unsaved will be lost.” | 7, 8 | mittel | Die Abfrage verlangt einen Klick, obwohl sich dieselbe Auswahl auf dem Controller bestätigen lässt. Die Nachbarabfrage für ein neues Spiel kennt bereits die eingabeneutrale Form. | DE „Wähle noch einmal Hauptmenü. Dabei geht dein ungespeicherter Fortschritt verloren.“ EN “Select Main menu again. You’ll lose any progress you haven’t saved.” |
| `UI_UEBERSCHREIBEN` | DE + EN | DE „Belegt. Noch mal klicken zum Überschreiben.“<br>EN “In use. Click again to overwrite.” | 7, 8 | mittel | Beim Überschreiben reicht eine Controller-Auswahl. „klicken“ und „Click“ verschleiern das ausgerechnet im Bestätigungsschritt. | DE „Dieser Platz ist belegt. Zum Überschreiben noch einmal auswählen.“ EN “This slot is in use. Select it again to overwrite the save.” |
| `UI_LOESCHEN_SICHER` | DE + EN | DE „Wirklich löschen? Noch mal klicken.“<br>EN “Really delete? Click again.” | 7, 8 | mittel | Auch diese Bestätigung sollte dieselbe Handlung wie das Überschreiben benennen. Der Gegenstand der Löschung muss klar sein. | DE „Diesen Spielstand wirklich löschen? Zum Bestätigen noch einmal auswählen.“ EN “Delete this save? Select it again to confirm.” |
| `UI_PFOTE` | EN | DE „Hilfe-Pfote“<br>EN “Help paw” | 7, 8 | mittel | Das Glossar benennt die Hilfefunktion „Paw“. Steuerungshilfe und Erfolgstitel verwenden diesen Namen bereits. Die Beschreibung darf weiterhin sagen, welche Hilfe verbraucht wurde. | Paw |
| `UI_ERR_OHNE_PFOTE_1_TEXT` | EN | DE „Welt 1 ohne Lösungs-Hinweis der Hilfe-Pfote geschafft.“<br>EN “Finished World 1 without a solution hint from the help paw.” | 7, 8 | mittel | Das Glossar benennt die Hilfefunktion „Paw“. Steuerungshilfe und Erfolgstitel verwenden diesen Namen bereits. Die Beschreibung darf weiterhin sagen, welche Hilfe verbraucht wurde. | Finished World 1 without a solution hint from the Paw. |
| `UI_ERR_OHNE_PFOTE_2_TEXT` | EN | DE „Welt 2 ohne Lösungs-Hinweis der Hilfe-Pfote geschafft.“<br>EN “Finished World 2 without a solution hint from the help paw.” | 7, 8 | mittel | Das Glossar benennt die Hilfefunktion „Paw“. Steuerungshilfe und Erfolgstitel verwenden diesen Namen bereits. Die Beschreibung darf weiterhin sagen, welche Hilfe verbraucht wurde. | Finished World 2 without a solution hint from the Paw. |
| `UI_ERR_OHNE_PFOTE_3_TEXT` | EN | DE „Welt 3 ohne Lösungs-Hinweis der Hilfe-Pfote geschafft.“<br>EN “Finished World 3 without a solution hint from the help paw.” | 7, 8 | mittel | Das Glossar benennt die Hilfefunktion „Paw“. Steuerungshilfe und Erfolgstitel verwenden diesen Namen bereits. Die Beschreibung darf weiterhin sagen, welche Hilfe verbraucht wurde. | Finished World 3 without a solution hint from the Paw. |
| `UI_ERR_OHNE_PFOTE_4_TEXT` | EN | DE „Welt 4 ohne Lösungs-Hinweis der Hilfe-Pfote geschafft.“<br>EN “Finished World 4 without a solution hint from the help paw.” | 7, 8 | mittel | Das Glossar benennt die Hilfefunktion „Paw“. Steuerungshilfe und Erfolgstitel verwenden diesen Namen bereits. Die Beschreibung darf weiterhin sagen, welche Hilfe verbraucht wurde. | Finished World 4 without a solution hint from the Paw. |
| `UI_STEUERHILFE_PFOTE_PAD` | EN | DE „Hilfe-Pfote“<br>EN “Help paw” | 7, 8 | mittel | Das Glossar benennt die Hilfefunktion „Paw“. Steuerungshilfe und Erfolgstitel verwenden diesen Namen bereits. Die Beschreibung darf weiterhin sagen, welche Hilfe verbraucht wurde. | Paw |
| `UI_RAUM_APOTHEKENGASSE` | EN | DE „Apothekengasse mit Pastillenautomat“<br>EN “Pharmacy alley” | 6, 7, 8 | mittel | Der deutsche Raumname nennt den Pastillenautomaten als Orientierung. Im Englischen ist er ganz verschwunden, obwohl er als Objekt in derselben Oberfläche „Lozenge machine“ heißt. | Pharmacy alley with lozenge machine |
| `UI_OBJ_FLEDERMANN` | EN | DE „Fledermann“<br>EN “Fledermann” | 5, 7, 8 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | Batbloke |
| `UI_OBJ_UMHAENGE_SCHILD_NICHT_DER_FLEDERMANN` | EN | DE „Umhänge-Schild „Nicht der Fledermann““<br>EN “Sign "Not the Fledermann"” | 5, 7, 8 | mittel | Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. | Wearable sign reading “Not the Batbloke” |
| `UI_OBJ_BAND_IN_DER_PRESSE` | EN | DE „Band in der Presse“<br>EN “Tape in the press” | 4, 7, 8 | mittel | Pixels Lösung nennt das Band ausdrücklich „the tape from the compactor“. Ausgerechnet am anzuklickenden Band wechselt die Oberfläche zu „press“, obwohl sie die Maschine selbst als „compactor“ führt. | Tape in the compactor |
| `UI_TELEMETRIE_FRAGE` | DE + EN | DE „Das Spiel kann ein anonymes Protokoll schreiben: welche Räume, wie lange je Rätsel, welche Hinweise, welche Klicks ins Leere. Keine Namen, nichts über dich. Die Datei bleibt auf deinem Rechner, bis du sie selbst schickst. Ändern geht jederzeit in den Einstellungen.“<br>EN “The game can keep an anonymous log: which rooms, how long each puzzle takes, which hints, which clicks hit nothing. No names, nothing about you. The file stays on your computer until you send it yourself. You can change this any time in the settings.” | 1, 4, 7, 8 | mittel | „nichts über dich“ ist weiter gefasst als die beschriebene Funktion. Das Spiel hält ausdrücklich fest, wie jemand spielt. „Einstellungen / settings“ führt außerdem an der Menübeschriftung „Optionen / Options“ vorbei. Erfassungsumfang, lokale Ablage und selbst ausgelösten Versand benennen. | DE „Das Spiel kann anonym festhalten, welche Räume du besuchst, wie lange du für jedes Rätsel brauchst, welche Hinweise du nutzt und wann du ins Leere klickst. Dein Name steht nicht im Protokoll. Die Datei bleibt auf deinem Rechner, bis du sie selbst verschickst. Unter Optionen kannst du deine Wahl jederzeit ändern.“ EN “The game can keep an anonymous log of the rooms you visit, how long you spend on each puzzle, which hints you use and when you click on empty space. The log doesn’t include your name. The file stays on your computer until you choose to send it. You can change your choice at any time under Options.” |
| `UI_SPIELUNTERTITEL` | EN | DE „Max gegen die Welten“<br>EN “Max against the worlds” | 7, 8 | niedrig | Auftragstitel und UI unterscheiden sich im großen W. Das Konzept schreibt wie die UI „worlds“ klein. Für diesen Auftrag ist die Titelangabe der Redaktion maßgeblich; die Entscheidung betrifft auch den späteren Store-Abgleich. | Max against the Worlds |
| `UI_TASTENAME_ESCAPE` | EN | DE „Esc“<br>EN “Escape” | 8 | niedrig | Auf einem Tastenplättchen ist die Beschriftung „Esc“ unmittelbar wiederzuerkennen. „Escape“ hat sechs Zeichen, „Esc“ drei. Die Funktion bleibt vollständig bezeichnet. | Esc |
| `UI_TASTENAME_CAPSLOCK` | EN | DE „Feststell“<br>EN “CapsLock” | 4, 8 | niedrig | „CapsLock“ sieht aus wie ein interner Tastenname. Im englischen Menü die lesbare Tastenbeschriftung verwenden. | Caps Lock |
| `UI_TASTENAME_PAGEUP` | EN | DE „Bild auf“<br>EN “PageUp” | 4, 8 | niedrig | Der englische Tastenname ist in der Anzeige zusammengeschoben. | Page Up |
| `UI_TASTENAME_PAGEDOWN` | EN | DE „Bild ab“<br>EN “PageDown” | 4, 8 | niedrig | Auch die Gegenrichtung braucht die übliche Wortgrenze auf der Taste. | Page Down |
| `UI_OBJ_FUNDKISTE` | EN | DE „Fundkiste“<br>EN “Lost-and-found box” | 4, 7, 8 | niedrig | Die amerikanisch geprägte Bezeichnung zieht sich vom Dachboden bis zur Inventaroberfläche. Britisch heißt die Sammelstelle für Fundsachen „lost property“. Die Kiste als konkretes Ziel mitbenennen. | Lost property box |
| `UI_OBJ_ENERGIEZELLE` | EN | DE „Ewige Energiezelle“<br>EN “Eternal energy cell” | 7, 8 | niedrig | Bei Opas Aufzählung wird die Energiezelle als Eigenname mit drei Großbuchstaben eingeführt. Auf ihrem eigenen Hotspot steht der Titel in Satzschreibung. | Eternal Energy Cell |
| `UI_OBJ_GOLDENE_FERNBEDIENUNG` | EN | DE „Goldene Fernbedienung“<br>EN “Golden remote” | 7, 8 | niedrig | Auf dem Hotspot des benannten Artefakts fehlt die Titelschreibung aus Opas Aufzählung und der Enthüllung im Finale. | Golden Remote |

### 3. Muster-Liste KI-Klang

Wiederholte Erfolgsbedingungen und Worttausch-Optionen müssen als zusammengehörige Bedienhandlungen lesbar sein. In diesem Durchgang begründen Satzschablonen allein keine Neuaufnahme. Der Wechsel zwischen „klicken“ und „wählen“ ist wegen der Controller-Bedienung relevant. Die acht Schlüssel mit benannten oder printf-Platzhaltern behalten in beiden Sprachen dieselben Parameter in derselben Reihenfolge.

Gezählt wird je Bauform und Sprache jede passende ID einmal. Die wörtlichen Belege stehen unten im Belegregister. Kurze Dreiertakte und Dreierlisten sind getrennt erfasst. Bei Doppelpunkten, Gedankenstrichen und Vergleichssätzen zeigt die Zählung auch funktionale Verwendungen. In den Wortlautlisten bleiben zitierte Schilder, Erzählsätze und Varianten als solche erkennbar.

#### Deutsch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Satzinternes Etikett mit Doppelpunkt | 41 | `UI_AUSGANG_ANSEHEN`, `UI_EINKAUF_SOFA`, `UI_TELEMETRIE_TITEL`, `UI_TELEMETRIE_FRAGE`, `UI_TASCHE_HILFE`, `UI_MENUE_NEUES_SPIEL_SICHER`, `UI_MENUE_HAUPTMENUE_SICHER`, `UI_ERRUNGENSCHAFT_FREI`, `UI_ERR_OHNE_PFOTE_1`, `UI_ERR_OHNE_PFOTE_2`, `UI_ERR_OHNE_PFOTE_3`, `UI_ERR_OHNE_PFOTE_4`, `UI_W3_TAUSCH_TUER_SCHMIDT`, `UI_W3_TAUSCH_TUER_AUTO`, `UI_W3_TAUSCH_TUER_HAUSSCHUHE`, `UI_W3_TAUSCH_SCHMIDT_BAUM`, `UI_W3_TAUSCH_ORIGINAL_TASSE`, `UI_W3_TAUSCH_ORIGINAL_KLON`, `UI_W3_TAUSCH_HAUSSCHUHE_TASSE`, `UI_W3_TAUSCH_ORIGINAL_PFLANZE`, `UI_W3_TAUSCH_BERND_MAX`, `UI_W3_TAUSCH_BERND_KUCHEN`, `UI_W3_TAUSCH_BERND_EHRLICH`, `UI_W3_TAUSCH_SCHALTER_MUEDE`, `UI_W3_TAUSCH_LASER_HUHN`, `UI_W3_TAUSCH_LASER_FARBE`, `UI_W3_TAUSCH_LASER_SOCKEL`, `UI_W3_TAUSCH_HUHN_KRITZELEI`, `UI_W3_TAUSCH_TUER_LAUTSPRECHER`, `UI_W3_TAUSCH_BERND_HUHN`, `UI_W3_TAUSCH_TUER_BERND`, `UI_W3_TAUSCH_LAUTSPRECHER_HUHN`, `UI_W3_TAUSCH_LAUTSPRECHER_BERND`, `UI_W3_TAUSCH_TUER_HUHN`, `UI_W3_TAUSCH_ZELLE_KEKSE`, `UI_W3_TAUSCH_ZELLE_MAX`, `UI_W3_CODE_WAHL_1`, `UI_W3_CODE_WAHL_2`, `UI_W4_ZS_MITTERNACHT`, `UI_MS_TANZ_HILFE`, `UI_STEUERHILFE_HOTSPOTS` |
| Gedankenstrich als Satzzeichen | 4 | `UI_W4_ZS_2015`, `UI_FI_KANAL_3`, `UI_FI_KANAL_7`, `UI_FI_KANAL_42` |
| Wiederkehrender Auftakt „hier endet diese fassung …“ | 3 | `UI_WELT_1_ENDE`, `UI_WELT_2_ENDE`, `UI_WELT_3_ENDE` |
| Wiederkehrender Auftakt „m u t t …“ | 2 | `UI_ZIEL_W3_R10`, `UI_OBJ_MUTTI` |

#### Englisch

| Form | Anzahl IDs | Alle IDs |
| :--- | ---: | :--- |
| Satzinternes Etikett mit Doppelpunkt | 44 | `UI_AUSGANG_ANSEHEN`, `UI_EINKAUF_SOFA`, `UI_TELEMETRIE_TITEL`, `UI_TELEMETRIE_FRAGE`, `UI_MENUE_HAUPTMENUE_SICHER`, `UI_ERRUNGENSCHAFT_FREI`, `UI_ERR_OHNE_PFOTE_1`, `UI_ERR_OHNE_PFOTE_2`, `UI_ERR_OHNE_PFOTE_3`, `UI_ERR_OHNE_PFOTE_4`, `UI_W3_TAUSCH_TUER_SCHMIDT`, `UI_W3_TAUSCH_TUER_AUTO`, `UI_W3_TAUSCH_TUER_HAUSSCHUHE`, `UI_W3_TAUSCH_SCHMIDT_BAUM`, `UI_W3_TAUSCH_ORIGINAL_TASSE`, `UI_W3_TAUSCH_ORIGINAL_KLON`, `UI_W3_TAUSCH_HAUSSCHUHE_TASSE`, `UI_W3_TAUSCH_ORIGINAL_PFLANZE`, `UI_W3_TAUSCH_BERND_MAX`, `UI_W3_TAUSCH_BERND_KUCHEN`, `UI_W3_TAUSCH_BERND_EHRLICH`, `UI_W3_TAUSCH_SCHALTER_MUEDE`, `UI_W3_TAUSCH_LASER_HUHN`, `UI_W3_TAUSCH_LASER_FARBE`, `UI_W3_TAUSCH_LASER_SOCKEL`, `UI_W3_TAUSCH_HUHN_KRITZELEI`, `UI_W3_TAUSCH_TUER_LAUTSPRECHER`, `UI_W3_TAUSCH_BERND_HUHN`, `UI_W3_TAUSCH_TUER_BERND`, `UI_W3_TAUSCH_LAUTSPRECHER_HUHN`, `UI_W3_TAUSCH_LAUTSPRECHER_BERND`, `UI_W3_TAUSCH_TUER_HUHN`, `UI_W3_TAUSCH_ZELLE_KEKSE`, `UI_W3_TAUSCH_ZELLE_MAX`, `UI_W3_CODE_WAHL_1`, `UI_W3_CODE_WAHL_2`, `UI_OBJ_PANEL_EXPLOSION`, `UI_OBJ_PANEL_HELD_SPRINGT`, `UI_OBJ_PANEL_SCHURKE_IM_KAESE`, `UI_OBJ_PANEL_SCHURKE_LACHT`, `UI_W4_ZS_MITTERNACHT`, `UI_W4_ZS_TIERTORT`, `UI_MS_TANZ_HILFE`, `UI_STEUERHILFE_HOTSPOTS` |
| Gedankenstrich als Satzzeichen | 4 | `UI_W4_ZS_2015`, `UI_FI_KANAL_3`, `UI_FI_KANAL_7`, `UI_FI_KANAL_42` |
| Wiederkehrender Auftakt „this version ends here …“ | 3 | `UI_WELT_1_ENDE`, `UI_WELT_2_ENDE`, `UI_WELT_3_ENDE` |
| Wiederkehrender Auftakt „castle in the air …“ (gleicher Wortlaut) | 2 | `UI_RAUM_LUFTSCHLOSS`, `UI_OBJ_LUFTSCHLOSS` |
| Wiederkehrender Auftakt „get rid of the …“ | 2 | `UI_ZIEL_W1_R11B`, `UI_ZIEL_W3_R6B` |
| Wiederkehrender Auftakt „m o t h …“ | 2 | `UI_OBJ_MUTTI`, `UI_OBJ_PLAKAT` |

### 4. Wortspiele und Pointen im Englischen

- `UI_OBJ_FLEDERMANN`, `UI_OBJ_UMHAENGE_SCHILD_NICHT_DER_FLEDERMANN`. Im deutschen Decknamen hört man Fledermaus und die Comicvorlage. „Fledermann“ ist für ein englisches Publikum ein undurchsichtiger Eigenname. „Batbloke“ übernimmt die Verballhornung im britischen Register. Den Namen auch auf seinem Schild und am Hotspot verwenden. Die vollständigen Ersatzzeilen stehen jeweils beim gleichnamigen Take in der Fundtabelle.

### 5. Begriffsliste

Die erste Tabelle führt feste Benennungen und die in diesem Durchgang belegten Formen. Im Anschluss folgen die weiteren Raumnamen, Gegenstände und Figuren aus dem UI-Abgleich. Großschreibung am Satzanfang und reguläre Beugung können bei gleicher Empfehlung nebeneinanderstehen.

| Begriff | Belegt in DE | Belegt in EN | Empfehlung |
| :--- | :--- | :--- | :--- |
| Zapp-O-Mat / Zap-O-Matic | Zapp-O-Mat 3000 | Zap-O-Matic 3000 | Im Dialog die Glossarform, bei der Vorstellung mit 3000. Im Kreuzworträtsel entfallen Bindestriche und zählen die Buchstaben. |
| Hilfe-Pfote / Paw | Hilfe-Pfote · Pfote | Help paw · Paw · help paw | Als Name der Hilfefunktion Paw. Die anatomische Pfote gehört nicht zu diesem UI-Begriff. |
| Modelle des Hausmeisters | 08/15 · Modell 08/15 | 08/15 · Model 08/15 | Modell 08/15 / Model 08/15, die Nummer allein im erklärenden Dialog. |
| Schwurbelstein / Waffleton | Schwurbelstein | Waffleton | Glossarform. |
| Unterbrösel / Lower Crumbly | Unterbrösel | Lower Crumbly | Glossarform. |
| Hoggelwarz / Hogglewarz | Hoggelwarz | Hogglewarz | Die absichtlich verschiedenen Namensformen erhalten. |
| Dr. Werbepause / Dr. Adbreak | Dr. Werbepause | Dr. Adbreak | Den Punkt in Dr. gemäß Namensvorgabe erhalten. Die Kurzform Adbreak ist als Figurenanrede möglich. |
| Werbepause / ad break | Werbepause | Ad break | Für die Unterbrechung ad break. Figurenname gesondert geführt. |
| Werbespot-Set / Advert set | Werbespot-Set | Advert set | Raumbezeichnung nach Glossar. |
| M.U.T.T.I. / M.O.T.H.E.R. | M.U.T.T.I. | M.O.T.H.E.R. | Beide Akronyme mit Punkten. |
| Herr Vier / Mr Four | Herrn Vier · Herr Vier | Mr Four | Herrn ist Beugung. Mr ohne Punkt. |
| Antikodonien | Antikodonien | Antikodonien | Beide Sprachen gleich. |
| Neo-Neustadt 2099 | Neo-Neustadt 2099 | Neo-Neustadt 2099 | Als Weltname samt Jahreszahl. |
| Kanal 999 / Channel 999 | Kanal 999 | Channel 999 | Als Welttitel Channel 999. Kleinschreibung als Gattungswort im Satz möglich. |
| Tiertort / Paw and Order | Tiertort Savanne | Paw and Order: Savannah | Sendung nach Glossar. Kanaltitel mit Savannah. |
| Glücksrad-Shopping / Lucky Wheel Shopping | Glücksrad-Shopping | Lucky Wheel Shopping | Sendung nach Glossar. |
| Moderwort / Lord Mouldword | Moderworts · Moderwort · Lord Moderwort | Mouldword's · Mouldword · Lord Mouldword | Titel bei voller Nennung, bloßer Name und Genitiv im Dialog möglich. |
| Grimmzahn / Grimtooth | Grimmzahn | Grimtooth | Glossarform. |
| Rotkäppchen / Little Red | Rotkäppchen | Little Red | Glossarform für den Lieferdienst. |
| Vielsaft-Limo / Manyjuice Lemonade | Vielsaft-Limo | Manyjuice Lemonade | Getränk nach Glossar. |
| Niesrosen / Sneezeroses | Niesrosen | Sneezeroses · sneezeroses | Singular und Plural sind reguläre Formen. |
| Passwort und hörbare Teilstücke | Mo-Knuddel · Knuddel-Puddi · …-Bärchen · Bärchen | Mo-Cuddles · Cuddles-Pudding · …-Teddy · Teddy | Teilstücke, Reihenfolge und Bindestriche sind Rätseldaten. |
| Dosenöffner / tin opener | Dosenöffner | Tin opener · tin opener | Für die Handkurbel tin opener, elektrische Variante mit electric. |
| Dose und Thunfischdose | Thunfischdose | Tin of tuna | tin, für den Inhalt tin of tuna. tuna tin passt beim Behälter. |
| Antenne / aerial | Drahtkleiderbügel · Antenne | Wire coat hanger · Aerial | TV-Antenne aerial, Kleiderbügel coat hanger, die Fühler der Maschine antennae. |
| Pastille / lozenge | Pastille · Pastillenautomat | lozenge · Lozenge machine | Unterschied zwischen Automat und Inhalt erhalten. |
| Zeugnis / school report | Zeugnis | school report | Schuldokument nach Glossar. |
| Keller / cellar | Kellertür · Keller · Kellerarchiv | Cellar door · Cellar · cellar · Cellar archive | Für den Ort cellar, für das Archiv cellar archive. |
| Fächerwedler / fanners | Fächerwedler | fanners · Fanners | Im Plural fanners. |
| Feigensetzling / fig sapling | Feigensetzling | Fig sapling | Für den Setzling fig sapling. |
| Rede-Ringen / Word Wrestling | Rede-Ringen | Word Wrestling | Im Minispieltitel Word Wrestling, als Sport im Satz word wrestling. |
| Bettlaken / bedsheet | Bettlaken | Bedsheet | Englisches Kompositum zusammenschreiben. |
| Reisetasche und Fächer | Reisetasche · Pflichtfach · Wahlfächer | travel bag · Travel bag · Always packed · free pockets | Pflichtfach im Menü Always packed, Wahlfächer Two free pockets. |
| Luftschloss | Luftschloss | Castle in the air | castle in the air, im UI mit großem Anfangsbuchstaben. |
| Fledermann | Fledermann | Fledermann | Vorschlag Batbloke im Dialog, auf dem Schild und am Hotspot. |
| Fundkiste | Fundkiste | Lost-and-found box | Empfehlung lost property box für die britische Fassung. |
| Müllpresse | Presse · Müllpresse | press · Trash compactor | Im Kellerarchiv compactor, an der Maschine selbst trash compactor als Filmanspielung vertretbar. |
| Goldene Fernbedienung | Goldene Fernbedienung | Golden remote | Als benanntes Artefakt Golden Remote. Ohne Titel im beiläufigen Gespräch normale Kleinschreibung. |
| Ewige Energiezelle | Ewige Energiezelle | Eternal energy cell | Als benanntes Artefakt Eternal Energy Cell. |
| Drachenei | Drachenei | Dragon egg | Drachenei / dragon egg. Ein gewöhnliches Ei darf in der Auflösung egg heißen. |
| Code-Sicht | Code-Sicht | Code view | Gleicher Ausdruck am Rätsel und in den Hinweisen. |
| Oma und Orakel | Oma · Omas | Grandma's · Granny's · Granny · Grandma | Familie Grandma, Orakel Granny. Verwandtschaftsbezeichnung grandmother ist im Satz möglich. |
| Opa und Großvater | Opa · Opas | Grandpa · Grandpa's · grandpa | Grandpa für Opa, grandfather insbesondere bei Pixels förmlicher Anrede. |
| Märchen-Satzung und ihre Paragrafen | Märchen-Satzung | Fairy tale statutes | Fairy Tale Statutes als Titel, sonst the statutes. Einzelvorschrift clause. |
| Zeldina | Zeldina | Zeldina · Zeldina's | Eigennamen in beiden Sprachen beibehalten. |
| Toadi | Toadi | Toadi | Eigennamen in beiden Sprachen beibehalten. |
| Smaugi | Smaugis · Smaugi | Smaugi's · Smaugi | Eigennamen in beiden Sprachen beibehalten. |
| Gollo | Gollo | Gollo · Gollo's | Eigennamen in beiden Sprachen beibehalten. |
| Alwin | Alwin · Alwins | Alwin · Alwin's | Eigennamen in beiden Sprachen beibehalten. |
| Humbert | Humbert | Humbert | Eigennamen in beiden Sprachen beibehalten. |
| Waldemar | Waldemar | Waldemar | Eigennamen in beiden Sprachen beibehalten. |
| Minka | Minka | Minka | Eigennamen in beiden Sprachen beibehalten. |
| Kalle | Kalles · Kalle | Kalle's · Kalle | Eigennamen in beiden Sprachen beibehalten. |
| Flimmer | Flimmer | Flimmer | Eigennamen in beiden Sprachen beibehalten. |
| Zappmann | Zappmanns · Zappmann | Zappmann's · Zappmann | Eigennamen in beiden Sprachen beibehalten. |
| Gerd Glück | Gerd Glück | Gerd Glück | Eigennamen in beiden Sprachen beibehalten. |
| Pixel | Pixel · Pixels | Pixel · Pixel's | Eigennamen in beiden Sprachen beibehalten. |
| Max | Max | Max · Max's | Eigennamen in beiden Sprachen beibehalten. |

#### Weitere Namen am Hotspot und im Raumwechsel

| Deutsch | Englisch im Paket | UI-Schlüssel | Empfehlung |
| :--- | :--- | :--- | :--- |
| Wohnzimmer | Living room | `UI_RAUM_WOHNZIMMER` | UI-Form beibehalten. |
| Treppenhaus | Stairwell | `UI_RAUM_TREPPENHAUS` | UI-Form beibehalten. |
| Dachboden | Attic | `UI_RAUM_DACHBODEN` | UI-Form beibehalten. |
| Max | Max | `UI_OBJ_MAX` | UI-Form beibehalten. |
| Pixel | Pixel | `UI_OBJ_PIXEL`, `UI_OBJ_PIXEL_FELD` | UI-Form beibehalten. |
| Opa | Grandpa | `UI_OBJ_OPA` | UI-Form beibehalten. |
| Fernseher | Television | `UI_OBJ_FERNSEHER` | UI-Form beibehalten. |
| Familienfoto | Family photo | `UI_OBJ_FAMILIENFOTO` | UI-Form beibehalten. |
| Teetasse | Teacup | `UI_OBJ_TEETASSE` | UI-Form beibehalten. |
| Leerer Platz auf dem Couchtisch | Empty spot on the coffee table | `UI_OBJ_LEERER_PLATZ_AUF_DEM_COUCHTISCH` | UI-Form beibehalten. |
| Sofa | Sofa | `UI_OBJ_SOFA` | UI-Form beibehalten. |
| Hut am Haken | Hat on the hook | `UI_OBJ_HUT_AM_HAKEN` | UI-Form beibehalten. |
| Fenster | Window | `UI_OBJ_FENSTER` | UI-Form beibehalten. |
| Treppe | Stairs | `UI_OBJ_TREPPE` | UI-Form beibehalten. |
| Zapp-O-Mat 3000 | Zap-O-Matic 3000 | `UI_OBJ_ZAPP_O_MAT` | UI-Form beibehalten. |
| Drehknopf | Channel dial | `UI_OBJ_DREHKNOPF` | UI-Form beibehalten. |
| Werkzeugkiste | Toolbox | `UI_OBJ_WERKZEUGKISTE` | UI-Form beibehalten. |
| Werkbank | Workbench | `UI_OBJ_WERKBANK` | UI-Form beibehalten. |
| Kleiderschrank | Wardrobe | `UI_OBJ_KLEIDERSCHRANK` | UI-Form beibehalten. |
| Kalender | Calendar | `UI_OBJ_KALENDER` | UI-Form beibehalten. |
| Ohrensessel | Wingback chair | `UI_OBJ_OHRENSESSEL` | UI-Form beibehalten. |
| Dachfenster | Skylight | `UI_OBJ_DACHFENSTER` | UI-Form beibehalten. |
| Poster | Posters | `UI_OBJ_POSTER` | UI-Form beibehalten. |
| Ausgestopfter Fisch | Stuffed fish | `UI_OBJ_AUSGESTOPFTER_FISCH` | UI-Form beibehalten. |
| Kochbuch | Cookbook | `UI_OBJ_KOCHBUCH` | UI-Form beibehalten. |
| Toaster | Toaster | `UI_OBJ_TOASTER` | UI-Form beibehalten. |
| Plattenspieler | Record player | `UI_OBJ_PLATTENSPIELER` | UI-Form beibehalten. |
| Kiste mit Fernbedienungen | Box of remote controls | `UI_OBJ_KISTE_MIT_FERNBEDIENUNGEN` | UI-Form beibehalten. |
| Opas Staubsauger-Prototyp | Grandpa's vacuum prototype | `UI_OBJ_OPAS_STAUBSAUGER_PROTOTYP` | UI-Form beibehalten. |
| Bodenluke | Floor hatch | `UI_OBJ_BODENLUKE` | UI-Form beibehalten. |
| Thunfischdose | Tin of tuna | `UI_OBJ_THUNFISCHDOSE` | UI-Form beibehalten. |
| Dosenöffner | Tin opener | `UI_OBJ_DOSENOEFFNER` | UI-Form beibehalten. |
| Drahtkleiderbügel | Wire coat hanger | `UI_OBJ_DRAHTKLEIDERBUEGEL` | UI-Form beibehalten. |
| Antenne | Aerial | `UI_OBJ_ANTENNE` | UI-Form beibehalten. |
| Opas Reisetasche | Grandpa's travel bag | `UI_OBJ_REISETASCHE` | UI-Form beibehalten. |
| Notizbuch | Notebook | `UI_OBJ_NOTIZBUCH` | UI-Form beibehalten. |
| Opas Zettel | Grandpa's note | `UI_OBJ_OPAS_ZETTEL` | UI-Form beibehalten. |
| Dorfplatz Unterbrösel | Lower Crumbly square | `UI_RAUM_DORFPLATZ` | UI-Form beibehalten. |
| Taverne | Tavern | `UI_RAUM_TAVERNE`, `UI_OBJ_TAVERNE_VON_AUSSEN` | UI-Form beibehalten. |
| Schmiede | Smithy | `UI_RAUM_SCHMIEDE`, `UI_OBJ_SCHMIEDE_VON_AUSSEN` | UI-Form beibehalten. |
| Zauberstab-Laden | Wand shop | `UI_RAUM_ZAUBERSTABLADEN`, `UI_OBJ_ZAUBERSTAB_LADEN_VON_AUSSEN` | UI-Form beibehalten. |
| Hoggelwarz | Hogglewarz | `UI_RAUM_KLASSENZIMMER` | UI-Form beibehalten. |
| Troll-Brücke | Troll bridge | `UI_RAUM_TROLLBRUECKE` | UI-Form beibehalten. |
| Wasserschloss | Moated castle | `UI_RAUM_WASSERSCHLOSS` | UI-Form beibehalten. |
| Zauberwald | Enchanted forest | `UI_RAUM_ZAUBERWALD` | UI-Form beibehalten. |
| Goblin-Bergwerk | Goblin mine | `UI_RAUM_BERGWERK` | UI-Form beibehalten. |
| Luftschloss | Castle in the air | `UI_RAUM_LUFTSCHLOSS`, `UI_OBJ_LUFTSCHLOSS` | UI-Form beibehalten. |
| Dunkler Turm | Dark Tower | `UI_RAUM_TURMKELLER` | UI-Form beibehalten. |
| Toadi | Toadi | `UI_OBJ_TOADI` | UI-Form beibehalten. |
| Alwin | Alwin | `UI_OBJ_ALWIN` | UI-Form beibehalten. |
| Gollo | Gollo | `UI_OBJ_GOLLO` | UI-Form beibehalten. |
| Humbert | Humbert | `UI_OBJ_HUMBERT` | UI-Form beibehalten. |
| Schmied | Blacksmith | `UI_OBJ_SCHMIED` | UI-Form beibehalten. |
| Waldemar | Waldemar | `UI_OBJ_WALDEMAR` | UI-Form beibehalten. |
| Stabmacher | Wandmaker | `UI_OBJ_STABMACHER` | UI-Form beibehalten. |
| Rotkäppchen | Little Red | `UI_OBJ_ROTKAEPPCHEN` | UI-Form beibehalten. |
| Grimmzahn | Grimtooth | `UI_OBJ_GRIMMZAHN` | UI-Form beibehalten. |
| Goblin | Goblin | `UI_OBJ_GOBLIN_1`, `UI_OBJ_GOBLIN_2` | UI-Form beibehalten. |
| Minka | Minka | `UI_OBJ_MINKA` | UI-Form beibehalten. |
| Huhn | Chicken | `UI_OBJ_HUHN` | UI-Form beibehalten. |
| Schmiede-Ziege | Smithy goat | `UI_OBJ_SCHMIEDE_ZIEGE` | UI-Form beibehalten. |
| XXL-Ziege | XXL goat | `UI_OBJ_XXL_ZIEGE` | UI-Form beibehalten. |
| Schwan | Swan | `UI_OBJ_SCHWAN` | UI-Form beibehalten. |
| Goldmünze | Gold coin | `UI_OBJ_GOLDMUENZE` | UI-Form beibehalten. |
| Käsefondue | Cheese fondue | `UI_OBJ_KAESEFONDUE` | UI-Form beibehalten. |
| Kochlöffel | Wooden spoon | `UI_OBJ_KOCHLOEFFEL` | UI-Form beibehalten. |
| Kochlöffel-Zauberstab | Spoon wand | `UI_OBJ_KOCHLOEFFEL_ZAUBERSTAB` | UI-Form beibehalten. |
| Sortierende Socke | Sorting sock | `UI_OBJ_SOCKE` | UI-Form beibehalten. |
| Ziegenfell-Vorleger | Goatskin rug | `UI_OBJ_ZIEGENFELL_VORLEGER` | UI-Form beibehalten. |
| Bestellzettel | Order form | `UI_OBJ_BESTELLZETTEL` | UI-Form beibehalten. |
| Moderworts Steckbrief | Mouldword's wanted poster | `UI_OBJ_STECKBRIEF` | UI-Form beibehalten. |
| Eimer | Bucket | `UI_OBJ_EIMER` | UI-Form beibehalten. |
| Eimer mit Wasser | Bucket of water | `UI_OBJ_EIMER_MIT_WASSER` | UI-Form beibehalten. |
| Krug | Jug | `UI_OBJ_KRUG` | UI-Form beibehalten. |
| Ei | Egg | `UI_OBJ_EI` | UI-Form beibehalten. |
| Weg nach Hoggelwarz | Path to Hogglewarz | `UI_OBJ_WEG_NACH_HOGGELWARZ` | UI-Form beibehalten. |
| Waldweg | Forest path | `UI_OBJ_WALDWEG` | UI-Form beibehalten. |
| Bohnenranke | Beanstalk | `UI_OBJ_BOHNENRANKE` | UI-Form beibehalten. |
| Häuser | Houses | `UI_OBJ_HAEUSER` | UI-Form beibehalten. |
| Stall | Stable | `UI_OBJ_STALL` | UI-Form beibehalten. |
| Ring-Laden | Ring shop | `UI_OBJ_RING_LADEN` | UI-Form beibehalten. |
| Erdfleck | Patch of soil | `UI_OBJ_ERDFLECK` | UI-Form beibehalten. |
| Brunnen | Well | `UI_OBJ_BRUNNEN` | UI-Form beibehalten. |
| Statue | Statue | `UI_OBJ_STATUE` | UI-Form beibehalten. |
| Dorfbrett | Notice board | `UI_OBJ_DORFBRETT` | UI-Form beibehalten. |
| Dachbalken | Ceiling beams | `UI_OBJ_DACHBALKEN` | UI-Form beibehalten. |
| Tresen | Bar | `UI_OBJ_TRESEN` | UI-Form beibehalten. |
| Fischsuppe | Fish soup | `UI_OBJ_FISCHSUPPE` | UI-Form beibehalten. |
| Vielsaft-Limo | Manyjuice Lemonade | `UI_OBJ_FLASCHE_VIELSAFT_LIMO` | UI-Form beibehalten. |
| Weinkarte | Wine list | `UI_OBJ_WEINKARTE_AM_TRESEN` | UI-Form beibehalten. |
| Fondue-Topf | Fondue pot | `UI_OBJ_FONDUE_TOPF` | UI-Form beibehalten. |
| Kellertür | Cellar door | `UI_OBJ_KELLERTUER` | UI-Form beibehalten. |
| Drachen-Steckbrief | Dragon wanted poster | `UI_OBJ_STECKBRIEF_PLAKAT_DRACHE` | UI-Form beibehalten. |
| Laute | Lute | `UI_OBJ_LAUTE_MIT_MUENZBECHER` | UI-Form beibehalten. |
| Kamin | Fireplace | `UI_OBJ_KAMIN` | UI-Form beibehalten. |
| Schwerter | Swords | `UI_OBJ_SCHWERTER_SAMMLUNG` | UI-Form beibehalten. |
| Leere Schilder | Empty name tags | `UI_OBJ_LEERE_SCHILDER` | UI-Form beibehalten. |
| Esse | Forge | `UI_OBJ_ESSE` | UI-Form beibehalten. |
| Amboss | Anvil | `UI_OBJ_AMBOSS` | UI-Form beibehalten. |
| Kochgeschirr | Cookware | `UI_OBJ_KOCHGESCHIRR` | UI-Form beibehalten. |
| Zahnstocher | Toothpick | `UI_OBJ_ZAHNSTOCHER` | UI-Form beibehalten. |
| Zollstock | Folding ruler | `UI_OBJ_ZOLLSTOCK` | UI-Form beibehalten. |
| Regale | Shelves | `UI_OBJ_REGALE` | UI-Form beibehalten. |
| Leiter | Ladder | `UI_OBJ_LEITER` | UI-Form beibehalten. |
| Theke | Counter | `UI_OBJ_THEKE_MIT_KISSEN` | UI-Form beibehalten. |
| Schulbänke | Desks | `UI_OBJ_SCHULBANK` | UI-Form beibehalten. |
| Socke | Sock | `UI_OBJ_DURCHGELOECHERTE_ZWEITE_SOCKE` | UI-Form beibehalten. |
| Tafel | Blackboard | `UI_OBJ_TAFEL` | UI-Form beibehalten. |
| Kessel | Cauldron | `UI_OBJ_KESSEL` | UI-Form beibehalten. |
| Flaschenregal | Bottle shelf | `UI_OBJ_FLASCHENREGAL` | UI-Form beibehalten. |
| Schrank | Cupboard | `UI_OBJ_BESEN_IM_SCHRANK`, `UI_OBJ_SCHRANK` | UI-Form beibehalten. |
| Weg zum Wasserschloss | Path to the moated castle | `UI_OBJ_WEG_ZUM_WASSERSCHLOSS` | UI-Form beibehalten. |
| Schild | Sign | `UI_OBJ_SCHILD`, `UI_OBJ_SCHILD_AM_TOR` | UI-Form beibehalten. |
| Brücke | Bridge | `UI_OBJ_BRUECKE` | UI-Form beibehalten. |
| Bach | Stream | `UI_OBJ_BACH` | UI-Form beibehalten. |
| Grammophon | Gramophone | `UI_OBJ_GRAMMOPHON` | UI-Form beibehalten. |
| Notenblätter | Sheet music | `UI_OBJ_NOTENBLAETTER` | UI-Form beibehalten. |
| Wildblumen | Wildflowers | `UI_OBJ_WILDBLUMEN` | UI-Form beibehalten. |
| Schilf | Reeds | `UI_OBJ_SCHILF` | UI-Form beibehalten. |
| Ruderboot | Rowing boat | `UI_OBJ_RUDERBOOT` | UI-Form beibehalten. |
| Umzugskartons | Moving boxes | `UI_OBJ_UMZUGSKARTONS` | UI-Form beibehalten. |
| Teppich | Rug | `UI_OBJ_TEPPICH` | UI-Form beibehalten. |
| Stolleneingang | Mine entrance | `UI_OBJ_STOLLENEINGANG` | UI-Form beibehalten. |
| Riesenpilze | Giant mushrooms | `UI_OBJ_RIESENPILZE` | UI-Form beibehalten. |
| Leuchtpilze | Glow mushrooms | `UI_OBJ_LEUCHTPILZE` | UI-Form beibehalten. |
| Niesrosen | Sneezeroses | `UI_OBJ_NIESROSEN` | UI-Form beibehalten. |
| Kürbisturm | Pumpkin tower | `UI_OBJ_KUERBISTURM_UND_GLASSCHUH` | UI-Form beibehalten. |
| Glühwürmchen | Fireflies | `UI_OBJ_GLUEHWUERMCHEN` | UI-Form beibehalten. |
| Lieferkarren | Delivery cart | `UI_OBJ_LIEFERKARREN` | UI-Form beibehalten. |
| Ketchup | Ketchup | `UI_OBJ_KETCHUP_AM_KARREN`, `UI_OBJ_KETCHUP` | UI-Form beibehalten. |
| Bäume | Trees | `UI_OBJ_BAEUME` | UI-Form beibehalten. |
| Alter Baum | Old tree | `UI_OBJ_ALTER_BAUM` | UI-Form beibehalten. |
| Runentür | Rune door | `UI_OBJ_RUNE_TUER_OFFEN`, `UI_OBJ_RUNE_TUER` | UI-Form beibehalten. |
| Loren | Mine carts | `UI_OBJ_LOREN` | UI-Form beibehalten. |
| Streikschilder | Picket signs | `UI_OBJ_STREIKSCHILDER` | UI-Form beibehalten. |
| Streikposten | Picket line | `UI_OBJ_STREIKPOSTEN` | UI-Form beibehalten. |
| Kaffeemaschine | Coffee machine | `UI_OBJ_KAFFEEMASCHINE` | UI-Form beibehalten. |
| Fackeln | Torches | `UI_OBJ_FACKELN` | UI-Form beibehalten. |
| Märchen-Satzung | Fairy tale statutes | `UI_OBJ_MAERCHEN_SATZUNG` | UI-Form beibehalten. |
| Abstellkammer 1 | Storeroom 1 | `UI_RAUM_ABSTELLKAMMER_1` | UI-Form beibehalten. |
| Smaugis Abstellkammern | Smaugi's storerooms | `UI_RAUM_ABSTELLKAMMERN` | UI-Form beibehalten. |
| Thronsaal | Throne room | `UI_RAUM_THRONSAAL`, `UI_RAUM_THRONSAAL_RAMSES`, `UI_OBJ_AUSGANG_THRONSAAL` | UI-Form beibehalten. |
| Abstellkammern | Storerooms | `UI_OBJ_AUSGANG_ABSTELLKAMMERN` | UI-Form beibehalten. |
| Keller | Cellar | `UI_OBJ_AUSGANG_TURMKELLER` | UI-Form beibehalten. |
| Balkon | Balcony | `UI_OBJ_BALKON` | UI-Form beibehalten. |
| Besen | Brooms | `UI_OBJ_BESEN` | UI-Form beibehalten. |
| Blumen | Flowers | `UI_OBJ_BLUMENVASEN` | UI-Form beibehalten. |
| Kram | Junk | `UI_OBJ_DEKO_KRAM`, `UI_OBJ_KRAM` | UI-Form beibehalten. |
| Drachenei | Dragon egg | `UI_OBJ_DRACHENEI`, `UI_OBJ_DRACHENEI_NEST` | UI-Form beibehalten. |
| Fackel-Bündel | Bundle of torches | `UI_OBJ_FACKEL_BUENDEL` | UI-Form beibehalten. |
| Fläschchen | Vial | `UI_OBJ_FLASCHE` | UI-Form beibehalten. |
| Flasche 1 | Bottle 1 | `UI_OBJ_FLASCHE_1` | UI-Form beibehalten. |
| Flasche 2 | Bottle 2 | `UI_OBJ_FLASCHE_2` | UI-Form beibehalten. |
| Flasche 3 | Bottle 3 | `UI_OBJ_FLASCHE_3` | UI-Form beibehalten. |
| Flasche 4 | Bottle 4 | `UI_OBJ_FLASCHE_4` | UI-Form beibehalten. |
| Flasche 5 | Bottle 5 | `UI_OBJ_FLASCHE_5` | UI-Form beibehalten. |
| Flasche 6 | Bottle 6 | `UI_OBJ_FLASCHE_6` | UI-Form beibehalten. |
| Geheimtür | Secret door | `UI_OBJ_GEHEIMTUER` | UI-Form beibehalten. |
| Gerade Route | Straight route | `UI_OBJ_GERADE_ROUTE` | UI-Form beibehalten. |
| Goldhaufen | Pile of gold | `UI_OBJ_GOLDHAUFEN` | UI-Form beibehalten. |
| Alwins Hinweiszettel | Alwin's note | `UI_OBJ_HINWEISZETTEL` | UI-Form beibehalten. |
| Kammertür | Storeroom door | `UI_OBJ_KAMMERTUER` | UI-Form beibehalten. |
| Kellertreppe | Cellar stairs | `UI_OBJ_KELLERTREPPE` | UI-Form beibehalten. |
| Kreuzung | Crossing | `UI_OBJ_KREUZUNG_1`, `UI_OBJ_KREUZUNG_2`, `UI_OBJ_KREUZUNG_3` | UI-Form beibehalten. |
| Kritzelei | Scribble | `UI_OBJ_KRITZELEI`, `UI_OBJ_LUFTSCHLOSS_KRITZELEI`, `UI_OBJ_KRITZELEI_KAMMER_2` | UI-Form beibehalten. |
| Kronleuchter | Chandelier | `UI_OBJ_KRONLEUCHTER` | UI-Form beibehalten. |
| Lerntagebuch | Study diary | `UI_OBJ_LERNTAGEBUCH` | UI-Form beibehalten. |
| Leuchtpilz | Glow mushroom | `UI_OBJ_LEUCHTPILZ` | UI-Form beibehalten. |
| Leuchttrank | Glow potion | `UI_OBJ_LEUCHTTRANK` | UI-Form beibehalten. |
| Maklerin | Estate agent | `UI_OBJ_MAKLERIN` | UI-Form beibehalten. |
| Moderwort | Mouldword | `UI_OBJ_MODERWORT` | UI-Form beibehalten. |
| Okarina | Ocarina | `UI_OBJ_OKARINA` | UI-Form beibehalten. |
| Rankenende | End of the beanstalk | `UI_OBJ_RANKENENDE` | UI-Form beibehalten. |
| Schleifen-Route | Loop route | `UI_OBJ_SCHLEIFEN_ROUTE` | UI-Form beibehalten. |
| Schwerter-Bündel | Bundle of swords | `UI_OBJ_SCHWERTER_BUENDEL` | UI-Form beibehalten. |
| Schwert im Stein | Sword in the stone | `UI_OBJ_SCHWERT_IM_STEIN` | UI-Form beibehalten. |
| Smaugi | Smaugi | `UI_OBJ_SMAUGI` | UI-Form beibehalten. |
| Spiegel | Mirror | `UI_OBJ_SPIEGEL` | UI-Form beibehalten. |
| Stapel | Stacks | `UI_OBJ_STAPEL` | UI-Form beibehalten. |
| Tarifvertrag | Collective agreement | `UI_OBJ_TARIFVERTRAG` | UI-Form beibehalten. |
| Taschentücher | Tissues | `UI_OBJ_TASCHENTUCHSTAPEL` | UI-Form beibehalten. |
| Thron | Throne | `UI_OBJ_THRON` | UI-Form beibehalten. |
| Torbogen | Archway | `UI_OBJ_TORBOGEN` | UI-Form beibehalten. |
| Wendeltreppe | Spiral staircase | `UI_OBJ_TREPPE_NACH_OBEN`, `UI_OBJ_WENDELTREPPE` | UI-Form beibehalten. |
| Wolken | Clouds | `UI_OBJ_WOLKEN` | UI-Form beibehalten. |
| Zauberbohne | Magic bean | `UI_OBJ_ZAUBERBOHNE` | UI-Form beibehalten. |
| Zeldina | Zeldina | `UI_OBJ_ZELDINA` | UI-Form beibehalten. |
| Moderworts Zeugnis | Mouldword's school report | `UI_OBJ_ZEUGNIS` | UI-Form beibehalten. |
| Zickzack-Route | Zigzag route | `UI_OBJ_ZICKZACK_ROUTE` | UI-Form beibehalten. |
| Fundkiste | Lost-and-found box | `UI_OBJ_FUNDKISTE` | Lost property box |
| Nil-Delta | Nile delta | `UI_RAUM_NIL_DELTA`, `UI_OBJ_AUSGANG_NIL_DELTA` | UI-Form beibehalten. |
| Palastküche | Palace kitchen | `UI_RAUM_PALASTKUECHE` | UI-Form beibehalten. |
| Sphinx | Sphinx | `UI_RAUM_SPHINX`, `UI_OBJ_SPHINX_FIGUR` | UI-Form beibehalten. |
| Fährsteg Olympia | Olympia ferry pier | `UI_RAUM_FAEHRSTEG_OLYMPIA` | UI-Form beibehalten. |
| Agora | Agora | `UI_RAUM_AGORA`, `UI_OBJ_AUSGANG_AGORA` | UI-Form beibehalten. |
| Startbüro | Registration office | `UI_RAUM_STARTBUERO`, `UI_OBJ_TUER_ZUM_STARTBUERO` | UI-Form beibehalten. |
| Stadion | Stadium | `UI_RAUM_STADION` | UI-Form beibehalten. |
| Hafen Syrakus | Port of Syracuse | `UI_RAUM_HAFEN_SYRAKUS` | UI-Form beibehalten. |
| Archimedes' Werkstatt | Archimedes' workshop | `UI_RAUM_WERKSTATT` | UI-Form beibehalten. |
| Grabhügel Syrakus | Burial mound of Syracuse | `UI_RAUM_GRABHUEGEL` | UI-Form beibehalten. |
| Sandweg | Sandy path | `UI_OBJ_SANDWEG` | UI-Form beibehalten. |
| Dünenpfad | Dune path | `UI_OBJ_DUENENPFAD` | UI-Form beibehalten. |
| Papyrusblatt | Papyrus sheet | `UI_OBJ_PAPYRUSBLATT` | UI-Form beibehalten. |
| Fähre | Ferry | `UI_OBJ_FAEHRE` | UI-Form beibehalten. |
| Tafel | Sign | `UI_OBJ_FAEHRTAFEL`, `UI_OBJ_TAFEL_OLYMPIA` | UI-Form beibehalten. |
| Sanduhr | Hourglass | `UI_OBJ_SANDUHR`, `UI_OBJ_SANDUHR_OLYMPIA`, `UI_OBJ_SANDUHR_SYRAKUS` | UI-Form beibehalten. |
| Weizenfeld | Wheat field | `UI_OBJ_WEIZENFELD_MIT_HANDABDRUCK` | UI-Form beibehalten. |
| Verkehrte Pyramide | Upside-down pyramid | `UI_OBJ_VERKEHRTE_PYRAMIDE` | UI-Form beibehalten. |
| Bauplan | Blueprint | `UI_OBJ_BAUPLAN` | UI-Form beibehalten. |
| Tür zur Küche | Kitchen door | `UI_OBJ_TUER_ZUR_KUECHE` | UI-Form beibehalten. |
| Pharaonenteller | Pharaoh's plate | `UI_OBJ_PHARAONENTELLER` | UI-Form beibehalten. |
| Schreiberpult | Scribe's desk | `UI_OBJ_SCHREIBERPULT` | UI-Form beibehalten. |
| Sarkophag | Sarcophagus | `UI_OBJ_SARKOPHAG` | UI-Form beibehalten. |
| Mumifizierte Katze | Mummified cat | `UI_OBJ_MUMIFIZIERTE_KATZE` | UI-Form beibehalten. |
| Wandfries | Wall frieze | `UI_OBJ_WANDFRIES` | UI-Form beibehalten. |
| Säulen | Columns | `UI_OBJ_SAEULEN` | UI-Form beibehalten. |
| Inschrift | Inscription | `UI_OBJ_INSCHRIFT` | UI-Form beibehalten. |
| Opferschale | Offering bowl | `UI_OBJ_OPFERSCHALE` | UI-Form beibehalten. |
| Brot | Bread | `UI_OBJ_BROT` | UI-Form beibehalten. |
| Datteln | Dates | `UI_OBJ_DATTELN` | UI-Form beibehalten. |
| Zwiebel | Onion | `UI_OBJ_ZWIEBEL` | UI-Form beibehalten. |
| Traubensaft | Grape juice | `UI_OBJ_TRAUBENSAFT` | UI-Form beibehalten. |
| Lehmöfen | Clay ovens | `UI_OBJ_LEHMOEFEN` | UI-Form beibehalten. |
| Schneidetisch | Chopping table | `UI_OBJ_SCHNEIDETISCH` | UI-Form beibehalten. |
| Ölkrüge | Oil jars | `UI_OBJ_OELKRUEGE` | UI-Form beibehalten. |
| Leere Amphoren | Empty amphorae | `UI_OBJ_LEERE_AMPHOREN` | UI-Form beibehalten. |
| Knoblauch und Kräuter | Garlic and herbs | `UI_OBJ_KNOBLAUCH_UND_KRAEUTER` | UI-Form beibehalten. |
| Dampf | Steam | `UI_OBJ_DAMPF` | UI-Form beibehalten. |
| Schreibpult | Writing desk | `UI_OBJ_SCHREIBPULT` | UI-Form beibehalten. |
| Zerknüllte Papyri | Crumpled papyri | `UI_OBJ_ZERKNUELLTE_PAPYRI` | UI-Form beibehalten. |
| Notizblock | Notepad | `UI_OBJ_NOTIZBLOCK` | UI-Form beibehalten. |
| Fußspuren | Footprints | `UI_OBJ_FUSSSPUREN` | UI-Form beibehalten. |
| Steinkugel | Stone ball | `UI_OBJ_STEINKUGEL` | UI-Form beibehalten. |
| Nase | Nose | `UI_OBJ_NASE`, `UI_OBJ_NASE_IM_SAND` | UI-Form beibehalten. |
| Weg zur Agora | Path to the agora | `UI_OBJ_WEG_ZUR_AGORA` | UI-Form beibehalten. |
| Olivenbäume | Olive trees | `UI_OBJ_OLIVENBAEUME` | UI-Form beibehalten. |
| Fischerboot | Fishing boat | `UI_OBJ_FISCHERBOOT` | UI-Form beibehalten. |
| Weg zum Fährsteg | Path to the pier | `UI_OBJ_WEG_ZUM_FAEHRSTEG` | UI-Form beibehalten. |
| Bogen zum Stadion | Arch to the stadium | `UI_OBJ_BOGEN_ZUM_STADION` | UI-Form beibehalten. |
| Säulenhalle | Colonnade | `UI_OBJ_SAEULENHALLE` | UI-Form beibehalten. |
| Säule mit Adler | Eagle column | `UI_OBJ_HOHE_SAEULE_MIT_ADLER` | UI-Form beibehalten. |
| Sandale | Sandal | `UI_OBJ_SANDALE_AUF_DER_SAEULE` | UI-Form beibehalten. |
| Heuhaufen | Haystack | `UI_OBJ_HEUHAUFEN` | UI-Form beibehalten. |
| Venusstatue | Statue of Venus | `UI_OBJ_VENUSSTATUE` | UI-Form beibehalten. |
| Rednerpult | Lectern | `UI_OBJ_REDNERPULT` | UI-Form beibehalten. |
| Marktstände | Market stalls | `UI_OBJ_MARKTSTAENDE` | UI-Form beibehalten. |
| Tonne | Barrel | `UI_OBJ_TONNE` | UI-Form beibehalten. |
| Menge | Crowd | `UI_OBJ_MENGE` | UI-Form beibehalten. |
| Latein-Kritzelei | Latin graffiti | `UI_OBJ_LATEIN_KRITZELEI` | UI-Form beibehalten. |
| Leeres Formular | Blank form | `UI_OBJ_LEERES_FORMULAR` | UI-Form beibehalten. |
| Formularberg | Mountain of forms | `UI_OBJ_FORMULARBERG` | UI-Form beibehalten. |
| Wachstafeln | Wax tablets | `UI_OBJ_WACHSTAFELN` | UI-Form beibehalten. |
| Aushang | Notice | `UI_OBJ_AUSHANG` | UI-Form beibehalten. |
| Bank | Bench | `UI_OBJ_BANK_MIT_WARTENDEN` | UI-Form beibehalten. |
| Staub | Dust | `UI_OBJ_STAUB` | UI-Form beibehalten. |
| Laufbahn | Running track | `UI_OBJ_LAUFBAHN` | UI-Form beibehalten. |
| Sandgrube | Sand pit | `UI_OBJ_SANDGRUBE` | UI-Form beibehalten. |
| Kampfrichterzelt | Judges' tent | `UI_OBJ_KAMPFRICHTERZELT` | UI-Form beibehalten. |
| Zuschauerränge | Stands | `UI_OBJ_ZUSCHAUERRAENGE` | UI-Form beibehalten. |
| Glockenturm | Bell tower | `UI_OBJ_GLOCKENTURM` | UI-Form beibehalten. |
| Siegerliste | List of victors | `UI_OBJ_SIEGERLISTE` | UI-Form beibehalten. |
| Startlinie | Starting line | `UI_OBJ_STARTLINIE` | UI-Form beibehalten. |
| Wurfhebel | Throwing lever | `UI_OBJ_WURFHEBEL` | UI-Form beibehalten. |
| Gasse zur Werkstatt | Alley to the workshop | `UI_OBJ_GASSE_ZUR_WERKSTATT` | UI-Form beibehalten. |
| Pfad zum Grabhügel | Path to the burial mound | `UI_OBJ_PFAD_ZUM_GRABHUEGEL` | UI-Form beibehalten. |
| Tintenfass | Inkwell | `UI_OBJ_TINTENFASS` | UI-Form beibehalten. |
| Meer | Sea | `UI_OBJ_MEER` | UI-Form beibehalten. |
| Fischernetze | Fishing nets | `UI_OBJ_FISCHERNETZE` | UI-Form beibehalten. |
| Amphoren | Amphorae | `UI_OBJ_AMPHOREN_AM_KAI` | UI-Form beibehalten. |
| Hafen | Port | `UI_OBJ_AUSGANG_HAFEN` | UI-Form beibehalten. |
| Brennspiegel | Burning mirror | `UI_OBJ_BRENNSPIEGEL` | UI-Form beibehalten. |
| Waage | Scales | `UI_OBJ_WAAGE` | UI-Form beibehalten. |
| Messbecher | Measuring cup | `UI_OBJ_MESSBECHER` | UI-Form beibehalten. |
| Essigkrug | Vinegar jug | `UI_OBJ_ESSIGKRUG` | UI-Form beibehalten. |
| Badewanne | Bathtub | `UI_OBJ_BADEWANNE` | UI-Form beibehalten. |
| Wasserorgel | Water organ | `UI_OBJ_WASSERORGEL` | UI-Form beibehalten. |
| Bauplan Dampfmaschine | Steam engine plan | `UI_OBJ_BAUPLAN_DAMPFMASCHINE` | UI-Form beibehalten. |
| Modell | Model | `UI_OBJ_MODELL_SCHIEFER_TURM` | UI-Form beibehalten. |
| Skizze | Sketch | `UI_OBJ_SKIZZE_KUGEL_UND_ZYLINDER` | UI-Form beibehalten. |
| Zahnräder | Gears | `UI_OBJ_ZAHNRAEDER` | UI-Form beibehalten. |
| Sockel | Plinth | `UI_OBJ_SOCKEL` | UI-Form beibehalten. |
| Brombeeren | Brambles | `UI_OBJ_BROMBEEREN` | UI-Form beibehalten. |
| Alte Grabsteine | Old gravestones | `UI_OBJ_ALTE_GRABSTEINE` | UI-Form beibehalten. |
| Zypressen | Cypresses | `UI_OBJ_ZYPRESSEN` | UI-Form beibehalten. |
| Zikaden | Cicadas | `UI_OBJ_ZIKADEN` | UI-Form beibehalten. |
| Fährmann | Ferryman | `UI_OBJ_FAEHRMANN` | UI-Form beibehalten. |
| Sobek | Sobek | `UI_OBJ_SOBEK` | UI-Form beibehalten. |
| Steinmetz | Stonemason | `UI_OBJ_STEINMETZ` | UI-Form beibehalten. |
| Hermes | Hermes | `UI_OBJ_HERMES` | UI-Form beibehalten. |
| Ramses | Ramses | `UI_OBJ_RAMSES` | UI-Form beibehalten. |
| Hofkater | Court cat | `UI_OBJ_HOFKATER` | UI-Form beibehalten. |
| Schreiber | Scribe | `UI_OBJ_SCHREIBER` | UI-Form beibehalten. |
| Fächerwedler | Fanners | `UI_OBJ_FAECHERWEDLER` | UI-Form beibehalten. |
| Nebet | Nebet | `UI_OBJ_NEBET` | UI-Form beibehalten. |
| Archimedes | Archimedes | `UI_OBJ_ARCHIMEDES` | UI-Form beibehalten. |
| Hieron | Hiero | `UI_OBJ_HIERON` | UI-Form beibehalten. |
| Cicero | Cicero | `UI_OBJ_CICERO` | UI-Form beibehalten. |
| Tiro | Tiro | `UI_OBJ_TIRO` | UI-Form beibehalten. |
| Grieche | Greek | `UI_OBJ_GRIECHE` | UI-Form beibehalten. |
| Tourist | Tourist | `UI_OBJ_TOURIST` | UI-Form beibehalten. |
| Römische Touristin | Roman tourist | `UI_OBJ_TOURISTIN` | UI-Form beibehalten. |
| Philosoph | Philosopher | `UI_OBJ_PHILOSOPH` | UI-Form beibehalten. |
| Brian | Brian | `UI_OBJ_BRIAN` | UI-Form beibehalten. |
| Straßenmusiker | Street musician | `UI_OBJ_STRASSENMUSIKER`, `UI_OBJ_STRASSENMUSIKER_W3` | UI-Form beibehalten. |
| Beamter 1 | Official 1 | `UI_OBJ_BEAMTER_1` | UI-Form beibehalten. |
| Beamter 2 | Official 2 | `UI_OBJ_BEAMTER_2` | UI-Form beibehalten. |
| Leonidas | Leonidas | `UI_OBJ_LEONIDAS` | UI-Form beibehalten. |
| Schildkröte | Tortoise | `UI_OBJ_SCHILDKROETE` | UI-Form beibehalten. |
| Zeremonienmeister | Master of ceremonies | `UI_OBJ_ZEREMONIENMEISTER` | UI-Form beibehalten. |
| Ägypter | Egyptians | `UI_OBJ_AEGYPTER` | UI-Form beibehalten. |
| Handy | Phone | `UI_OBJ_HANDY` | UI-Form beibehalten. |
| Kaugummi | Chewing gum | `UI_OBJ_KAUGUMMI` | UI-Form beibehalten. |
| Kugelschreiber | Ballpoint pen | `UI_OBJ_KUGELSCHREIBER` | UI-Form beibehalten. |
| Bildtafel | Picture tablet | `UI_OBJ_BILDTAFEL` | UI-Form beibehalten. |
| Fladen | Flatbread | `UI_OBJ_FLADEN` | UI-Form beibehalten. |
| Olivenöl | Olive oil | `UI_OBJ_OLIVENOEL` | UI-Form beibehalten. |
| Krone | Crown | `UI_OBJ_KRONE` | UI-Form beibehalten. |
| Goldbarren | Gold bar | `UI_OBJ_GOLDBARREN` | UI-Form beibehalten. |
| Entwurf | Design | `UI_OBJ_ENTWURF` | UI-Form beibehalten. |
| Grabstein | Gravestone | `UI_OBJ_GRABSTEIN` | UI-Form beibehalten. |
| Rundschreiben | Circular | `UI_OBJ_RUNDSCHREIBEN` | UI-Form beibehalten. |
| Empfehlungsschreiben | Letter of recommendation | `UI_OBJ_EMPFEHLUNGSSCHREIBEN` | UI-Form beibehalten. |
| Startpass | Entry pass | `UI_OBJ_STARTPASS` | UI-Form beibehalten. |
| Geflügelte Sandalen | Winged sandals | `UI_OBJ_SANDALEN` | UI-Form beibehalten. |
| Geflügelte Sandale | Winged sandal | `UI_OBJ_SANDALE` | UI-Form beibehalten. |
| Brians Schild | Brian's sign | `UI_OBJ_BRIANS_SCHILD` | UI-Form beibehalten. |
| Feigensetzling | Fig sapling | `UI_OBJ_FEIGENSETZLING` | UI-Form beibehalten. |
| Feigen | Figs | `UI_OBJ_FEIGEN` | UI-Form beibehalten. |
| Schallplatte | Record | `UI_OBJ_SCHALLPLATTE` | UI-Form beibehalten. |
| Wurfscheibe | Flying disc | `UI_OBJ_WURFSCHEIBE` | UI-Form beibehalten. |
| Diskus | Discus | `UI_OBJ_DISKUS` | UI-Form beibehalten. |
| Schriftrolle | Scroll | `UI_OBJ_SCHRIFTROLLE` | UI-Form beibehalten. |
| Olivenkranz | Olive wreath | `UI_OBJ_OLIVENKRANZ` | UI-Form beibehalten. |
| Paraden-Plan | Parade plan | `UI_OBJ_PARADEN_PLAN` | UI-Form beibehalten. |
| Goldener Sack Pharaonenkorn | Golden sack of Pharaoh's grain | `UI_OBJ_GOLDENER_SACK` | UI-Form beibehalten. |
| Hieroglyphen-Grammatik | Hieroglyph grammar | `UI_OBJ_HIEROGLYPHEN_GRAMMATIK` | UI-Form beibehalten. |
| Opas Papyrus | Grandpa's papyrus | `UI_OBJ_OPAS_PAPYRUS` | UI-Form beibehalten. |
| Zerbröselter Haufen | Crumbled heap | `UI_OBJ_HAUFEN` | UI-Form beibehalten. |
| Unterstadt, Straße | Undertown, street | `UI_RAUM_UNTERSTADT_STRASSE` | UI-Form beibehalten. |
| Apothekengasse mit Pastillenautomat | Pharmacy alley | `UI_RAUM_APOTHEKENGASSE` | Pharmacy alley with lozenge machine |
| Widerstandsbasis | Resistance base | `UI_RAUM_WIDERSTANDSBASIS` | UI-Form beibehalten. |
| Kühlung | Cooling room | `UI_RAUM_KUEHLUNG` | UI-Form beibehalten. |
| Laboreingang | Lab entrance | `UI_RAUM_LABOREINGANG` | UI-Form beibehalten. |
| Stadtstraße | City street | `UI_RAUM_STADTSTRASSE` | UI-Form beibehalten. |
| Küche der Orakel-Oma | Oracle Granny's kitchen | `UI_RAUM_KUECHE_ORAKEL` | UI-Form beibehalten. |
| Büroturm, 50. Stock | Office tower, 50th floor | `UI_RAUM_BUERO_50` | UI-Form beibehalten. |
| Testkammer 1 | Test chamber 1 | `UI_RAUM_TESTKAMMER_1` | UI-Form beibehalten. |
| Testkammer 2 | Test chamber 2 | `UI_RAUM_TESTKAMMER_2` | UI-Form beibehalten. |
| Testkammer 3 | Test chamber 3 | `UI_RAUM_TESTKAMMER_3` | UI-Form beibehalten. |
| Kern von M.U.T.T.I. | Core of M.O.T.H.E.R. | `UI_RAUM_KERN` | UI-Form beibehalten. |
| Auto | Car | `UI_OBJ_AUTO` | UI-Form beibehalten. |
| Automat | Vending machine | `UI_OBJ_AUTOMAT` | UI-Form beibehalten. |
| Autos | Cars | `UI_OBJ_AUTOS` | UI-Form beibehalten. |
| Bernd | Bernd | `UI_OBJ_BERND` | UI-Form beibehalten. |
| Blaue Pastille | Blue lozenge | `UI_OBJ_BLAUE_PASTILLE` | UI-Form beibehalten. |
| Bodenschalter | Floor switch | `UI_OBJ_BODENSCHALTER` | UI-Form beibehalten. |
| Dampfgitter | Steam grate | `UI_OBJ_DAMPFGITTER` | UI-Form beibehalten. |
| Datenanschluss | Data port | `UI_OBJ_DATENANSCHLUSS` | UI-Form beibehalten. |
| Deckenlampe | Ceiling lamp | `UI_OBJ_DECKENLAMPE` | UI-Form beibehalten. |
| Deckert | Deckert | `UI_OBJ_DECKERT` | UI-Form beibehalten. |
| Eingang | Entrance | `UI_OBJ_EINGANG` | UI-Form beibehalten. |
| Endlos-Treppe | Endless staircase | `UI_OBJ_ENDLOS_TREPPE` | UI-Form beibehalten. |
| Ewige Energiezelle | Eternal energy cell | `UI_OBJ_ENERGIEZELLE` | Eternal Energy Cell |
| Farbcode an der Wand | Colour code on the wall | `UI_OBJ_FARBCODE_AN_DER_WAND` | UI-Form beibehalten. |
| Farbcode-Zettel | Colour code note | `UI_OBJ_FARBCODE_ZETTEL` | UI-Form beibehalten. |
| Flur | Corridor | `UI_OBJ_FLUR` | UI-Form beibehalten. |
| Frau mit Regenschirm | Woman with umbrella | `UI_OBJ_FRAU_REGENSCHIRM` | UI-Form beibehalten. |
| Gabel | Fork | `UI_OBJ_GABEL` | UI-Form beibehalten. |
| Gang | Passage | `UI_OBJ_GANG` | UI-Form beibehalten. |
| Gardinen und Fenster | Curtains and window | `UI_OBJ_GARDINEN_UND_FENSTER` | UI-Form beibehalten. |
| Gehweg | Pavement | `UI_OBJ_GEHWEG` | UI-Form beibehalten. |
| Gläser auf dem Regal | Glasses on the shelf | `UI_OBJ_GLAESER_AUF_DEM_REGAL` | UI-Form beibehalten. |
| Großrechner | Mainframe | `UI_OBJ_GROSSRECHNER` | UI-Form beibehalten. |
| Gummihuhn | Rubber chicken | `UI_OBJ_GUMMIHUHN` | UI-Form beibehalten. |
| Halterung | Mount | `UI_OBJ_HALTERUNG` | UI-Form beibehalten. |
| Handtuch | Towel | `UI_OBJ_HANDTUCH` | UI-Form beibehalten. |
| Modell 08/15 | Model 08/15 | `UI_OBJ_HAUSMEISTER`, `UI_OBJ_MODELL_0815` | UI-Form beibehalten. |
| Herr Vier | Mr Four | `UI_OBJ_HERR_VIER` | UI-Form beibehalten. |
| Himmel | Sky | `UI_OBJ_HIMMEL` | UI-Form beibehalten. |
| Himmel mit fliegenden Autos | Sky with flying cars | `UI_OBJ_HIMMEL_MIT_FLIEGENDEN_AUTOS` | UI-Form beibehalten. |
| Kabel | Cables | `UI_OBJ_KABEL` | UI-Form beibehalten. |
| Kaffeepfütze | Coffee puddle | `UI_OBJ_KAFFEEPFUETZE` | UI-Form beibehalten. |
| Kaffeetasse | Coffee cup | `UI_OBJ_KAFFEETASSE` | UI-Form beibehalten. |
| Kalle | Kalle | `UI_OBJ_KALLE` | UI-Form beibehalten. |
| Kalles Tasse | Kalle's mug | `UI_OBJ_KALLES_TASSE` | UI-Form beibehalten. |
| Kapseln | Pods | `UI_OBJ_KAPSELN` | UI-Form beibehalten. |
| Kartenleser | Card reader | `UI_OBJ_KARTENLESER` | UI-Form beibehalten. |
| Kehrblech | Dustpan | `UI_OBJ_KEHRBLECH` | UI-Form beibehalten. |
| Kisten | Crates | `UI_OBJ_KISTEN` | UI-Form beibehalten. |
| Klingelnder Radiowecker | Ringing clock radio | `UI_OBJ_KLINGELNDER_RADIOWECKER` | UI-Form beibehalten. |
| Klon | Clone | `UI_OBJ_KLON` | UI-Form beibehalten. |
| Klone | Clones | `UI_OBJ_KLONE` | UI-Form beibehalten. |
| Kuckucksuhr | Cuckoo clock | `UI_OBJ_KUCKUCKSUHR` | UI-Form beibehalten. |
| Laser | Laser | `UI_OBJ_LASER` | UI-Form beibehalten. |
| Lautsprecher | Speaker | `UI_OBJ_LAUTSPRECHER` | UI-Form beibehalten. |
| Lüftungsschacht | Ventilation shaft | `UI_OBJ_LUEFTUNGSSCHACHT` | UI-Form beibehalten. |
| Max' Kapsel | Max's pod | `UI_OBJ_MAX_KAPSEL` | UI-Form beibehalten. |
| Morphäus | Morphaeus | `UI_OBJ_MORPHAEUS` | UI-Form beibehalten. |
| Morse-Tabelle | Morse table | `UI_OBJ_MORSE_TABELLE` | UI-Form beibehalten. |
| M.U.T.T.I. | M.O.T.H.E.R. | `UI_OBJ_MUTTI` | UI-Form beibehalten. |
| Neon-Pizza-Plakat | Neon pizza poster | `UI_OBJ_NEON_PIZZA_PLAKAT` | UI-Form beibehalten. |
| Nudelbude | Noodle stand | `UI_OBJ_NUDELBUDE` | UI-Form beibehalten. |
| Ofen | Oven | `UI_OBJ_OFEN` | UI-Form beibehalten. |
| Omas Kekse | Granny's biscuits | `UI_OBJ_OMAS_KEKSE` | UI-Form beibehalten. |
| Orakel-Oma | Oracle Granny | `UI_OBJ_ORAKEL_OMA` | UI-Form beibehalten. |
| Origami-Einhorn | Origami unicorn | `UI_OBJ_ORIGAMI_EINHORN` | UI-Form beibehalten. |
| Panzertür | Armoured door | `UI_OBJ_PANZERTUER` | UI-Form beibehalten. |
| Pappkuchen | Cardboard cake | `UI_OBJ_PAPPKUCHEN` | UI-Form beibehalten. |
| Pastillenautomat | Lozenge machine | `UI_OBJ_PASTILLENAUTOMAT` | UI-Form beibehalten. |
| Patch-Panel | Patch panel | `UI_OBJ_PATCH_PANEL` | UI-Form beibehalten. |
| Pfützen | Puddles | `UI_OBJ_PFUETZEN` | UI-Form beibehalten. |
| Piepsi | Piepsi | `UI_OBJ_PIEPSI` | UI-Form beibehalten. |
| Pinnwand | Pinboard | `UI_OBJ_PINNWAND` | UI-Form beibehalten. |
| Pizzakartons | Pizza boxes | `UI_OBJ_PIZZAKARTONS` | UI-Form beibehalten. |
| Plakat M.U.T.T.I. | M.O.T.H.E.R. poster | `UI_OBJ_PLAKAT` | UI-Form beibehalten. |
| Platz des Hausmeisters | Caretaker's spot | `UI_OBJ_PLATZ_DES_HAUSMEISTERS` | UI-Form beibehalten. |
| Portalgerät in der Halterung | Portal device in the mount | `UI_OBJ_PORTALGERAET_IN_DER_HALTERUNG` | UI-Form beibehalten. |
| Portalgerät | Portal device | `UI_OBJ_PORTALGERAET_STIMME`, `UI_OBJ_PORTALGERAET` | UI-Form beibehalten. |
| Radio | Radio | `UI_OBJ_RADIO` | UI-Form beibehalten. |
| Rebell | Rebel | `UI_OBJ_REBELL` | UI-Form beibehalten. |
| Rebellen | Rebels | `UI_OBJ_REBELLEN` | UI-Form beibehalten. |
| Rebellin | Rebel woman | `UI_OBJ_REBELLIN` | UI-Form beibehalten. |
| Omas Rezeptkarte | Granny's recipe card | `UI_OBJ_REZEPTKARTE` | UI-Form beibehalten. |
| Rote Pastille | Red lozenge | `UI_OBJ_ROTE_PASTILLE` | UI-Form beibehalten. |
| Scherben | Shards | `UI_OBJ_SCHERBEN` | UI-Form beibehalten. |
| Schmidt | Schmidt | `UI_OBJ_SCHMIDT` | UI-Form beibehalten. |
| Schmidts Akte | Schmidt's file | `UI_OBJ_SCHMIDTS_AKTE` | UI-Form beibehalten. |
| Schwarze Katze | Black cat | `UI_OBJ_SCHWARZE_KATZE` | UI-Form beibehalten. |
| Sonne | Sun | `UI_OBJ_SONNE` | UI-Form beibehalten. |
| Agent Schmidts Sonnenbrille | Agent Schmidt's sunglasses | `UI_OBJ_SONNENBRILLE` | UI-Form beibehalten. |
| Steuerpult | Control desk | `UI_OBJ_STEUERPULT` | UI-Form beibehalten. |
| Streifen | Stripes | `UI_OBJ_STREIFEN` | UI-Form beibehalten. |
| Stromkasten | Fuse box | `UI_OBJ_STROMKASTEN` | UI-Form beibehalten. |
| Tapete | Wallpaper | `UI_OBJ_TAPETE` | UI-Form beibehalten. |
| Telefonbuchseite | Phone book page | `UI_OBJ_TELEFONBUCHSEITE` | UI-Form beibehalten. |
| Telefonbuch in der Zelle | Phone book in the box | `UI_OBJ_TELEFONBUCH_IN_DER_ZELLE` | UI-Form beibehalten. |
| Telefonzelle | Phone box | `UI_OBJ_TELEFONZELLE` | UI-Form beibehalten. |
| Radiowecker | Clock radio | `UI_OBJ_RADIOWECKER` | UI-Form beibehalten. |
| Kopierer | Photocopier | `UI_OBJ_KOPIERER` | UI-Form beibehalten. |
| Terminal | Terminal | `UI_OBJ_TERMINAL` | UI-Form beibehalten. |
| Sprechanlage | Intercom | `UI_OBJ_SPRECHANLAGE` | UI-Form beibehalten. |
| Tisch mit Kalles Tasse | Table with Kalle's mug | `UI_OBJ_TISCH_MIT_KALLES_TASSE` | UI-Form beibehalten. |
| Tisch mit Teller und Teekanne | Table with plate and teapot | `UI_OBJ_TISCH_MIT_TELLER_UND_TEEKANNE` | UI-Form beibehalten. |
| Topfpflanzen | Potted plants | `UI_OBJ_TOPFPFLANZEN` | UI-Form beibehalten. |
| Tropfendes Rohr | Dripping pipe | `UI_OBJ_TROPFENDES_ROHR` | UI-Form beibehalten. |
| Die Tür | The Door | `UI_OBJ_TUER` | UI-Form beibehalten. |
| Türen | Doors | `UI_OBJ_TUEREN` | UI-Form beibehalten. |
| Sparschwein | Piggy bank | `UI_OBJ_SPARSCHWEIN` | UI-Form beibehalten. |
| Vordach | Awning | `UI_OBJ_VORDACH` | UI-Form beibehalten. |
| Wandlampe | Wall lamp | `UI_OBJ_WANDLAMPE` | UI-Form beibehalten. |
| Wandplatten | Wall panels | `UI_OBJ_WANDPLATTEN` | UI-Form beibehalten. |
| Eieruhr | Egg timer | `UI_OBJ_EIERUHR` | UI-Form beibehalten. |
| Warnstreifen | Warning stripes | `UI_OBJ_WARNSTREIFEN` | UI-Form beibehalten. |
| Wasserspender | Water cooler | `UI_OBJ_WASSERSPENDER` | UI-Form beibehalten. |
| Weinender Mann | Crying man | `UI_OBJ_WEINENDER_MANN` | UI-Form beibehalten. |
| Wischeimer | Mop bucket | `UI_OBJ_WISCHEIMER` | UI-Form beibehalten. |
| Zugangskarte | Access card | `UI_OBJ_ZUGANGSKARTE` | UI-Form beibehalten. |
| Wassereimer | Water bucket | `UI_OBJ_WASSEREIMER` | UI-Form beibehalten. |
| Testbild | Test card | `UI_RAUM_TESTBILD` | UI-Form beibehalten. |
| Rauschen zwischen den Sendern | Static between channels | `UI_RAUM_RAUSCHEN` | UI-Form beibehalten. |
| Glücksrad-Studio | Lucky wheel studio | `UI_RAUM_GLUECKSRAD` | UI-Form beibehalten. |
| Sitcom-Küche | Sitcom kitchen | `UI_RAUM_SITCOM_KUECHE` | UI-Form beibehalten. |
| Savanne | Savannah | `UI_RAUM_SAVANNE` | UI-Form beibehalten. |
| Musikvideo-Friedhof | Music video graveyard | `UI_RAUM_FRIEDHOF` | UI-Form beibehalten. |
| Spukhaus, Keller | Haunted house, cellar | `UI_RAUM_SPUKHAUS_KELLER` | UI-Form beibehalten. |
| Spukhaus, Halle | Haunted house, hall | `UI_RAUM_SPUKHAUS_HALLE` | UI-Form beibehalten. |
| Kapitolis | Kapitolis | `UI_RAUM_KAPITOLIS` | UI-Form beibehalten. |
| Fondue-Fabrik | Fondue factory | `UI_RAUM_FONDUE_FABRIK` | UI-Form beibehalten. |
| Werbespot-Set | Advert set | `UI_RAUM_WERBESPOT_SET` | UI-Form beibehalten. |
| Empfang | Reception | `UI_RAUM_EMPFANG` | UI-Form beibehalten. |
| Kellerarchiv | Cellar archive | `UI_RAUM_KELLERARCHIV` | UI-Form beibehalten. |
| Zappmanns Studio | Zappmann's studio | `UI_RAUM_ZAPPMANNS_STUDIO` | UI-Form beibehalten. |
| Absperrband | Barrier tape | `UI_OBJ_ABSPERRBAND` | UI-Form beibehalten. |
| Akazien | Acacias | `UI_OBJ_AKAZIEN` | UI-Form beibehalten. |
| Applaus-Schild | Applause sign | `UI_OBJ_APPLAUS_SCHILD` | UI-Form beibehalten. |
| Archivband | Archive tape | `UI_OBJ_ARCHIVBAND` | UI-Form beibehalten. |
| Auge auf dem Stiel | Eye on a stalk | `UI_OBJ_AUGE` | UI-Form beibehalten. |
| Autoplay-Countdown | Autoplay countdown | `UI_OBJ_AUTOPLAY_COUNTDOWN` | UI-Form beibehalten. |
| Balken | Bars | `UI_OBJ_BALKEN` | UI-Form beibehalten. |
| Bananenschale | Banana peel | `UI_OBJ_BANANENSCHALE` | UI-Form beibehalten. |
| Bananenschale auf Mitternachts-TV | Banana peel on Midnight TV | `UI_OBJ_BANANENSCHALE_AUF_MITTERNACHTS_TV` | UI-Form beibehalten. |
| Frische Bananenschale im Comic-Kanal | Fresh banana peel on the comic channel | `UI_OBJ_BANANENSCHALE_IM_COMIC_KANAL` | UI-Form beibehalten. |
| Bananenschale im Keller | Banana peel in the cellar | `UI_OBJ_BANANENSCHALE_IM_KELLER` | UI-Form beibehalten. |
| Band in der Presse | Tape in the press | `UI_OBJ_BAND_IN_DER_PRESSE` | Tape in the compactor |
| Bettlaken | Bedsheet | `UI_OBJ_BETTLAKEN` | UI-Form beibehalten. |
| Billig-Fernbedienung | Cheap remote | `UI_OBJ_BILLIG_FERNBEDIENUNG` | UI-Form beibehalten. |
| Bottiche | Vats | `UI_OBJ_BOTTICHE` | UI-Form beibehalten. |
| Comic-Panels | Comic panels | `UI_OBJ_COMIC_PANELS` | UI-Form beibehalten. |
| Discokugel im toten Baum | Disco ball in the dead tree | `UI_OBJ_DISCOKUGEL` | UI-Form beibehalten. |
| Drehbuch des Erzählers | Narrator's script | `UI_OBJ_DREHBUCH` | UI-Form beibehalten. |
| Drehbuch in der Senderzentrale | Script at the broadcasting centre | `UI_OBJ_DREHBUCH_IN_DER_SENDERZENTRALE` | UI-Form beibehalten. |
| Dr. Werbepause | Dr. Adbreak | `UI_OBJ_DR_WERBEPAUSE` | UI-Form beibehalten. |
| Durchreiche | Serving hatch | `UI_OBJ_DURCHREICHE` | UI-Form beibehalten. |
| Einzelbild 1 | Frame 1 | `UI_OBJ_EINZELBILD_1` | UI-Form beibehalten. |
| Einzelbild 2 | Frame 2 | `UI_OBJ_EINZELBILD_2` | UI-Form beibehalten. |
| Einzelbild 3 | Frame 3 | `UI_OBJ_EINZELBILD_3` | UI-Form beibehalten. |
| Einzelbild 4 | Frame 4 | `UI_OBJ_EINZELBILD_4` | UI-Form beibehalten. |
| Empfangsdame | Receptionist | `UI_OBJ_EMPFANGSDAME` | UI-Form beibehalten. |
| Empfangstresen | Reception desk | `UI_OBJ_EMPFANGSTRESEN` | UI-Form beibehalten. |
| Erzähler | Narrator | `UI_OBJ_ERZAEHLER` | UI-Form beibehalten. |
| Fabrikarbeiter | Factory worker | `UI_OBJ_FABRIKARBEITER` | UI-Form beibehalten. |
| FBI-Agent | FBI agent | `UI_OBJ_FBI_AGENT` | UI-Form beibehalten. |
| Felsenthron | Rock throne | `UI_OBJ_FELSENTHRON` | UI-Form beibehalten. |
| Flamingos | Flamingos | `UI_OBJ_FLAMINGOS` | UI-Form beibehalten. |
| Fledermann | Fledermann | `UI_OBJ_FLEDERMANN` | Batbloke |
| Flimmer | Flimmer | `UI_OBJ_FLIMMER` | UI-Form beibehalten. |
| Fondue-Käse | Fondue cheese | `UI_OBJ_FONDUE_KAESE` | UI-Form beibehalten. |
| Fondue-Käse auf Mitternachts-TV | Fondue cheese on Midnight TV | `UI_OBJ_FONDUE_KAESE_AUF_MITTERNACHTS_TV` | UI-Form beibehalten. |
| Fondue-Käse im Comic-Kanal | Fondue cheese on the comic channel | `UI_OBJ_FONDUE_KAESE_IM_COMIC_KANAL` | UI-Form beibehalten. |
| Geier | Vulture | `UI_OBJ_GEIER` | UI-Form beibehalten. |
| Geist | Ghost | `UI_OBJ_GEIST` | UI-Form beibehalten. |
| Geister | Ghosts | `UI_OBJ_GEISTER` | UI-Form beibehalten. |
| Geisterbilder im Rauschen | Ghost images in the static | `UI_OBJ_GEISTERBILDER_IM_RAUSCHEN` | UI-Form beibehalten. |
| Gepard | Cheetah | `UI_OBJ_GEPARD` | UI-Form beibehalten. |
| Gerd Glück | Gerd Glück | `UI_OBJ_GERD_GLUECK` | UI-Form beibehalten. |
| Gerümpel unter Laken | Junk under sheets | `UI_OBJ_GERUEMPEL` | UI-Form beibehalten. |
| Gestapelte Preise | Stacked prizes | `UI_OBJ_GESTAPELTE_PREISE` | UI-Form beibehalten. |
| Glücksrad | Lucky wheel | `UI_OBJ_GLUECKSRAD` | UI-Form beibehalten. |
| Glühbirne | Light bulb | `UI_OBJ_GLUEHBIRNE` | UI-Form beibehalten. |
| Glühbirnenreihen | Rows of bulbs | `UI_OBJ_GLUEHBIRNENREIHEN` | UI-Form beibehalten. |
| Goldenes Sofa | Golden sofa | `UI_OBJ_GOLDENES_SOFA` | UI-Form beibehalten. |
| Goldene Fernbedienung | Golden remote | `UI_OBJ_GOLDENE_FERNBEDIENUNG` | Golden Remote |
| Gräber | Graves | `UI_OBJ_GRAEBER` | UI-Form beibehalten. |
| Hebel | Lever | `UI_OBJ_HEBEL` | UI-Form beibehalten. |
| Hintergrund | Backdrop | `UI_OBJ_HINTERGRUND` | UI-Form beibehalten. |
| Hyäne | Hyena | `UI_OBJ_HYAENE` | UI-Form beibehalten. |
| Junger Zappmann | Young Zappmann | `UI_OBJ_JUNGER_ZAPPMANN` | UI-Form beibehalten. |
| Kamera | Camera | `UI_OBJ_KAMERA` | UI-Form beibehalten. |
| Kandidatenpodest | Contestant's podium | `UI_OBJ_KANDIDATENPODEST` | UI-Form beibehalten. |
| Kaputtes Radio | Broken radio | `UI_OBJ_KAPUTTES_RADIO` | UI-Form beibehalten. |
| Kassetten-Sammlung | Cassette collection | `UI_OBJ_KASSETTEN` | UI-Form beibehalten. |
| Keksdose | Biscuit tin | `UI_OBJ_KEKSDOSE` | UI-Form beibehalten. |
| Kellerfenster | Cellar window | `UI_OBJ_KELLERFENSTER` | UI-Form beibehalten. |
| Ketten | Chains | `UI_OBJ_KETTEN` | UI-Form beibehalten. |
| Kiosk | Kiosk | `UI_OBJ_KIOSK` | UI-Form beibehalten. |
| Kiste mit Krabbeltieren | Box of creepy-crawlies | `UI_OBJ_KISTE` | UI-Form beibehalten. |
| Klappe | Clapperboard | `UI_OBJ_KLAPPE` | UI-Form beibehalten. |
| Kommissar | Inspector | `UI_OBJ_KOMMISSAR` | UI-Form beibehalten. |
| Kriechweg | Crawl path | `UI_OBJ_KRIECHWEG` | UI-Form beibehalten. |
| Küchentür | Kitchen door | `UI_OBJ_KUECHENTUER` | UI-Form beibehalten. |
| Lachkonserven-Maschine | Laugh track machine | `UI_OBJ_LACHKONSERVEN_MASCHINE` | UI-Form beibehalten. |
| Laterne | Street lamp | `UI_OBJ_LATERNE` | UI-Form beibehalten. |
| Laufband | Conveyor belt | `UI_OBJ_LAUFBAND` | UI-Form beibehalten. |
| Laufsteg | Catwalk | `UI_OBJ_LAUFSTEG` | UI-Form beibehalten. |
| Leuchtfliesen | Light-up tiles | `UI_OBJ_LEUCHTFLIESEN` | UI-Form beibehalten. |
| Lichterkette | String lights | `UI_OBJ_LICHTERKETTE` | UI-Form beibehalten. |
| Lichtröhre | Light tube | `UI_OBJ_LICHTROEHRE` | UI-Form beibehalten. |
| Lichtröhre Deluxe | Light tube deluxe | `UI_OBJ_LICHTROEHRE_DELUXE` | UI-Form beibehalten. |
| Lichtröhre im Comic-Kanal | Light tube on the comic channel | `UI_OBJ_LICHTROEHRE_IM_COMIC_KANAL` | UI-Form beibehalten. |
| Lichtröhre in der Savanne | Light tube in the savannah | `UI_OBJ_LICHTROEHRE_IN_DER_SAVANNE` | UI-Form beibehalten. |
| Löwe | Lion | `UI_OBJ_LOEWE` | UI-Form beibehalten. |
| Logo an der Wand | Logo on the wall | `UI_OBJ_LOGO_AN_DER_WAND` | UI-Form beibehalten. |
| Mikrofonangel | Boom mic | `UI_OBJ_MIKROFONANGEL` | UI-Form beibehalten. |
| Moderationspult | Host's desk | `UI_OBJ_MODERATIONSPULT` | UI-Form beibehalten. |
| Mond | Moon | `UI_OBJ_MOND` | UI-Form beibehalten. |
| Monitorwand | Monitor wall | `UI_OBJ_MONITORWAND` | UI-Form beibehalten. |
| Müllpresse | Trash compactor | `UI_OBJ_MUELLPRESSE` | UI-Form beibehalten. |
| Nachrichtensprecher | Newsreader | `UI_OBJ_NACHRICHTENSPRECHER` | UI-Form beibehalten. |
| Nashorn | Rhino | `UI_OBJ_NASHORN` | UI-Form beibehalten. |
| Nebel | Fog | `UI_OBJ_NEBEL` | UI-Form beibehalten. |
| Nebel in der Halle | Fog in the hall | `UI_OBJ_NEBEL_IN_DER_HALLE` | UI-Form beibehalten. |
| Neonröhre | Neon tube | `UI_OBJ_NEONROEHRE` | UI-Form beibehalten. |
| Normaler Käse in der Fabrik | Ordinary cheese in the factory | `UI_OBJ_NORMALER_KAESE_IN_DER_FABRIK` | UI-Form beibehalten. |
| Panel Explosion | Panel: explosion | `UI_OBJ_PANEL_EXPLOSION` | UI-Form beibehalten. |
| Panel Held springt | Panel: hero jumps | `UI_OBJ_PANEL_HELD_SPRINGT` | UI-Form beibehalten. |
| Panel Schurke im Käse | Panel: villain in the cheese | `UI_OBJ_PANEL_SCHURKE_IM_KAESE` | UI-Form beibehalten. |
| Panel Schurke lacht | Panel: villain laughs | `UI_OBJ_PANEL_SCHURKE_LACHT` | UI-Form beibehalten. |
| Pappe-Publikum | Cardboard audience | `UI_OBJ_PAPPE_PUBLIKUM` | UI-Form beibehalten. |
| Plastikpalme | Plastic palm | `UI_OBJ_PLASTIKPALME` | UI-Form beibehalten. |
| Porträt | Portrait | `UI_OBJ_PORTRAET` | UI-Form beibehalten. |
| Messingschild | Brass plaque | `UI_OBJ_MESSINGSCHILD` | UI-Form beibehalten. |
| Produktpodest | Product podium | `UI_OBJ_PRODUKTPODEST` | UI-Form beibehalten. |
| Programmzeitschrift | TV guide | `UI_OBJ_PROGRAMMZEITSCHRIFT` | UI-Form beibehalten. |
| Publikum | Audience | `UI_OBJ_PUBLIKUM` | UI-Form beibehalten. |
| Quotenanzeige | Ratings display | `UI_OBJ_QUOTENANZEIGE` | UI-Form beibehalten. |
| Rauschen am Rand | Static at the edge | `UI_OBJ_RAUSCHEN_AM_RAND` | UI-Form beibehalten. |
| Regenwolke über dem Schlagzeug | Rain cloud over the drum kit | `UI_OBJ_REGENWOLKE` | UI-Form beibehalten. |
| Regiestuhl | Director's chair | `UI_OBJ_REGIESTUHL` | UI-Form beibehalten. |
| Röhrenfernseher mit Rauschen | CRT TV with static | `UI_OBJ_ROEHRENFERNSEHER` | UI-Form beibehalten. |
| Samtkordeln | Velvet ropes | `UI_OBJ_SAMTKORDELN` | UI-Form beibehalten. |
| Scheinwerfer | Spotlight | `UI_OBJ_SCHEINWERFER` | UI-Form beibehalten. |
| Scherben der Keksdose | Shards of the biscuit tin | `UI_OBJ_SCHERBEN_DER_KEKSDOSE` | UI-Form beibehalten. |
| Sicherheitsmann | Security man | `UI_OBJ_SICHERHEITSMANN` | UI-Form beibehalten. |
| Sitcom-Mutter | Sitcom mum | `UI_OBJ_SITCOM_MUTTER` | UI-Form beibehalten. |
| Sitcom-Sohn | Sitcom son | `UI_OBJ_SITCOM_SOHN` | UI-Form beibehalten. |
| Sitcom-Vater | Sitcom dad | `UI_OBJ_SITCOM_VATER` | UI-Form beibehalten. |
| Skateboard | Skateboard | `UI_OBJ_SKATEBOARD` | UI-Form beibehalten. |
| Sonnenplatz am Felsen | Sunny spot on the rock | `UI_OBJ_SONNENPLATZ_AM_FELSEN` | UI-Form beibehalten. |
| Splitscreen-Adapter | Split-screen adapter | `UI_OBJ_SPLITSCREEN_ADAPTER` | UI-Form beibehalten. |
| Sprechblasen-Schilder | Speech-bubble signs | `UI_OBJ_SPRECHBLASEN_SCHILDER` | UI-Form beibehalten. |
| Studiolicht und Set-Rand | Studio lights and set edge | `UI_OBJ_STUDIOLICHT_UND_SET_RAND` | UI-Form beibehalten. |
| Käse-Suchscheinwerfer am Himmel | Cheese searchlight in the sky | `UI_OBJ_SUCHSCHEINWERFER` | UI-Form beibehalten. |
| Super-Siegfried | Super-Siegfried | `UI_OBJ_SUPER_SIEGFRIED` | UI-Form beibehalten. |
| Taste Pause | Pause button | `UI_OBJ_TASTE_PAUSE` | UI-Form beibehalten. |
| Taste Rückspulen | Rewind button | `UI_OBJ_TASTE_RUECKSPULEN` | UI-Form beibehalten. |
| Taste Sendersuchlauf | Channel search button | `UI_OBJ_TASTE_SENDERSUCHLAUF` | UI-Form beibehalten. |
| Taste Stumm | Mute button | `UI_OBJ_TASTE_STUMM` | UI-Form beibehalten. |
| Taste Umschalten | Channel button | `UI_OBJ_TASTE_UMSCHALTEN` | UI-Form beibehalten. |
| Taste Untertitel | Subtitles button | `UI_OBJ_TASTE_UNTERTITEL` | UI-Form beibehalten. |
| Telefon-Leuchtschrift | Neon phone sign | `UI_OBJ_TELEFON_LEUCHTSCHRIFT` | UI-Form beibehalten. |
| Testkreis | Test circle | `UI_OBJ_TESTKREIS` | UI-Form beibehalten. |
| Trödel-Experte | Antiques expert | `UI_OBJ_TROEDEL_EXPERTE` | UI-Form beibehalten. |
| Umhänge-Schild „Nicht der Fledermann“ | Sign "Not the Fledermann" | `UI_OBJ_UMHAENGE_SCHILD_NICHT_DER_FLEDERMANN` | Wearable sign reading “Not the Batbloke” |
| Verkettete Tür | Chained door | `UI_OBJ_VERKETTETE_TUER` | UI-Form beibehalten. |
| Wand mit goldenen Schallplatten | Wall of gold records | `UI_OBJ_WAND_MIT_GOLDENEN_SCHALLPLATTEN` | UI-Form beibehalten. |
| Warnschilder | Warning signs | `UI_OBJ_WARNSCHILDER` | UI-Form beibehalten. |
| Wasserloch | Watering hole | `UI_OBJ_WASSERLOCH` | UI-Form beibehalten. |
| Wasserturm mit Spinnennetz | Water tower with cobweb | `UI_OBJ_WASSERTURM_MIT_SPINNENNETZ` | UI-Form beibehalten. |
| Werbepause | Ad break | `UI_OBJ_WERBEPAUSE` | UI-Form beibehalten. |
| Wettkandidat | Rival contestant | `UI_OBJ_WETTKANDIDAT` | UI-Form beibehalten. |
| Wolkenkratzer | Skyscrapers | `UI_OBJ_WOLKENKRATZER` | UI-Form beibehalten. |
| Wonder-Wilma | Wonder-Wilma | `UI_OBJ_WONDER_WILMA` | UI-Form beibehalten. |
| Zahlenfeld mit Code | Keypad | `UI_OBJ_ZAHLENFELD_MIT_CODE` | UI-Form beibehalten. |
| Zappmann | Zappmann | `UI_OBJ_ZAPPMANN` | UI-Form beibehalten. |
| Zombie | Zombie | `UI_OBJ_ZOMBIE` | UI-Form beibehalten. |
| Zombies | Zombies | `UI_OBJ_ZOMBIES` | UI-Form beibehalten. |
| Supermarkt | Supermarket | `UI_RAUM_SUPERMARKT` | UI-Form beibehalten. |
| Aufsteller mit Milch-Sonderangebot | Milk special offer sign | `UI_OBJ_AUFSTELLER_MIT_MILCH_SONDERANGEBOT` | UI-Form beibehalten. |
| Milchregal | Milk shelf | `UI_OBJ_MILCHREGAL_DURCH_DIE_TUER` | UI-Form beibehalten. |
| Oma | Grandma | `UI_OBJ_OMA` | UI-Form beibehalten. |
| Mutter | Mum | `UI_OBJ_MUTTER` | UI-Form beibehalten. |
| Kuchen | Cake | `UI_OBJ_KUCHEN` | UI-Form beibehalten. |
| Girlande | Garland | `UI_OBJ_GIRLANDE` | UI-Form beibehalten. |
| Geschenke | Presents | `UI_OBJ_GESCHENKE` | UI-Form beibehalten. |
| Maschine | Machine | `UI_OBJ_MASCHINE` | UI-Form beibehalten. |
| Ofentür | Oven door | `UI_OBJ_OFENTUER` | UI-Form beibehalten. |
| Druckmesser | Pressure gauge | `UI_OBJ_DRUCKMESSER` | UI-Form beibehalten. |
| Fassungen | Sockets | `UI_OBJ_FASSUNGEN` | UI-Form beibehalten. |
| Lampe | Lamp | `UI_OBJ_LAMPE` | UI-Form beibehalten. |
| Empfänger | Receiver | `UI_OBJ_EMPFAENGER` | UI-Form beibehalten. |
| Automatische Tür | Automatic door | `UI_OBJ_AUTOMATISCHE_TUER` | UI-Form beibehalten. |
| Opas Dachboden | Grandpa's attic | `UI_WELTNAME_PROLOG` | UI-Form beibehalten. |
| Schwurbelstein | Waffleton | `UI_WELTNAME_WELT_1` | UI-Form beibehalten. |
| Antikodonien | Antikodonien | `UI_WELTNAME_WELT_2` | UI-Form beibehalten. |
| Neo-Neustadt 2099 | Neo-Neustadt 2099 | `UI_WELTNAME_WELT_3` | UI-Form beibehalten. |
| Kanal 999 | Channel 999 | `UI_WELTNAME_WELT_4` | UI-Form beibehalten. |
| Zwischenspiele und Finale | Interludes and finale | `UI_WELTNAME_FINALE` | UI-Form beibehalten. |
| Stehlampe | Floor lamp | `UI_OBJ_STEHLAMPE` | UI-Form beibehalten. |
| Zeitung | Newspaper | `UI_OBJ_ZEITUNG` | UI-Form beibehalten. |
| Regenschirm | Umbrella | `UI_OBJ_REGENSCHIRM` | UI-Form beibehalten. |
| Mäntel | Coats | `UI_OBJ_MAENTEL` | UI-Form beibehalten. |
| Steckdose | Socket | `UI_OBJ_STECKDOSE` | UI-Form beibehalten. |
| ON-AIR-Lampe | ON-AIR lamp | `UI_OBJ_ON_AIR_LAMPE` | UI-Form beibehalten. |
| Applaus-Leuchtkasten | Applause light box | `UI_OBJ_APPLAUS_LEUCHTKASTEN` | UI-Form beibehalten. |
| Band | Band | `UI_OBJ_BAND` | UI-Form beibehalten. |

#### Längenregister

144 Einträge außerhalb des Drittel-Korridors. Das Vorzeichen zeigt, wie viel länger oder kürzer EN gegenüber DE ist. Bei Schaltflächen zählt zusätzlich die tatsächliche Glyphenbreite. Ein Überlauf lässt sich aus der CSV allein nicht feststellen.

| ID | Originale | Zeichen DE / EN | Differenz | Entscheidung |
| :--- | :--- | ---: | ---: | :--- |
| `UI_RAUM_DACHBODEN` | DE „Dachboden“<br>EN “Attic” | 9 / 5 | -44,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_OPA` | DE „Opa“<br>EN “Grandpa” | 3 / 7 | +133,3 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_WERKZEUGKISTE` | DE „Werkzeugkiste“<br>EN “Toolbox” | 13 / 7 | -46,2 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_KLEIDERSCHRANK` | DE „Kleiderschrank“<br>EN “Wardrobe” | 14 / 8 | -42,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_AUSGESTOPFTER_FISCH` | DE „Ausgestopfter Fisch“<br>EN “Stuffed fish” | 19 / 12 | -36,8 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_SCHLIESSEN` | DE „Schließen“<br>EN “Close” | 9 / 5 | -44,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_GESPEICHERT` | DE „Gespeichert“<br>EN “Saved” | 11 / 5 | -54,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_KEIN_SPIELSTAND` | DE „Kein Spielstand vorhanden“<br>EN “No saved game” | 25 / 13 | -48 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_RAUM_ZAUBERSTABLADEN` | DE „Zauberstab-Laden“<br>EN “Wand shop” | 16 / 9 | -43,8 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_RAUM_ZAUBERWALD` | DE „Zauberwald“<br>EN “Enchanted forest” | 10 / 16 | +60 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_RAUM_LUFTSCHLOSS` | DE „Luftschloss“<br>EN “Castle in the air” | 11 / 17 | +54,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_SCHMIED` | DE „Schmied“<br>EN “Blacksmith” | 7 / 10 | +42,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_HUHN` | DE „Huhn“<br>EN “Chicken” | 4 / 7 | +75 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_KOCHLOEFFEL_ZAUBERSTAB` | DE „Kochlöffel-Zauberstab“<br>EN “Spoon wand” | 21 / 10 | -52,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ZIEGENFELL_VORLEGER` | DE „Ziegenfell-Vorleger“<br>EN “Goatskin rug” | 19 / 12 | -36,8 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_EI` | DE „Ei“<br>EN “Egg” | 2 / 3 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ZAUBERSTAB_LADEN_VON_AUSSEN` | DE „Zauberstab-Laden“<br>EN “Wand shop” | 16 / 9 | -43,8 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_WALDWEG` | DE „Waldweg“<br>EN “Forest path” | 7 / 11 | +57,1 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_LUFTSCHLOSS` | DE „Luftschloss“<br>EN “Castle in the air” | 11 / 17 | +54,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ERDFLECK` | DE „Erdfleck“<br>EN “Patch of soil” | 8 / 13 | +62,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_BRUNNEN` | DE „Brunnen“<br>EN “Well” | 7 / 4 | -42,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_TRESEN` | DE „Tresen“<br>EN “Bar” | 6 / 3 | -50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_FLASCHE_VIELSAFT_LIMO` | DE „Vielsaft-Limo“<br>EN “Manyjuice Lemonade” | 13 / 18 | +38,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_KAMIN` | DE „Kamin“<br>EN “Fireplace” | 5 / 9 | +80 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ZOLLSTOCK` | DE „Zollstock“<br>EN “Folding ruler” | 9 / 13 | +44,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_THEKE_MIT_KISSEN` | DE „Theke“<br>EN “Counter” | 5 / 7 | +40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_SCHULBANK` | DE „Schulbänke“<br>EN “Desks” | 10 / 5 | -50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_TAFEL` | DE „Tafel“<br>EN “Blackboard” | 5 / 10 | +100 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_BACH` | DE „Bach“<br>EN “Stream” | 4 / 6 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_TEPPICH` | DE „Teppich“<br>EN “Rug” | 7 / 3 | -57,1 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_RIESENPILZE` | DE „Riesenpilze“<br>EN “Giant mushrooms” | 11 / 15 | +36,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_LOREN` | DE „Loren“<br>EN “Mine carts” | 5 / 10 | +100 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_ZIEL_W1_R1C` | DE „Gollo den Ring abgewinnen“<br>EN “Win Gollo's ring” | 25 / 16 | -36 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_ZIEL_W1_R2` | DE „Einen Zauberstab bekommen“<br>EN “Get a magic wand” | 25 / 16 | -36 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_FLASCHE` | DE „Fläschchen“<br>EN “Vial” | 10 / 4 | -60 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_HINWEISZETTEL` | DE „Alwins Hinweiszettel“<br>EN “Alwin's note” | 20 / 12 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_KAMMERTUER` | DE „Kammertür“<br>EN “Storeroom door” | 9 / 14 | +55,6 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_MAKLERIN` | DE „Maklerin“<br>EN “Estate agent” | 8 / 12 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_RANKENENDE` | DE „Rankenende“<br>EN “End of the beanstalk” | 10 / 20 | +100 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_TARIFVERTRAG` | DE „Tarifvertrag“<br>EN “Collective agreement” | 12 / 20 | +66,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_TASCHENTUCHSTAPEL` | DE „Taschentücher“<br>EN “Tissues” | 13 / 7 | -46,2 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ZEUGNIS` | DE „Moderworts Zeugnis“<br>EN “Mouldword's school report” | 18 / 25 | +38,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_ZIEL_W1_R8` | DE „Die Bohne zum Wachsen bringen“<br>EN “Make the bean grow” | 29 / 18 | -37,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_PASSWORT_TEIL_PUDDI` | DE „Puddi“<br>EN “Pudding” | 5 / 7 | +40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TELEMETRIE_AUS` | DE „Kein Protokoll. Viel Spaß!“<br>EN “No log. Have fun!” | 26 / 17 | -34,6 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_FUNDKISTE` | DE „Fundkiste“<br>EN “Lost-and-found box” | 9 / 18 | +100 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `UI_KANAL` | DE „Kanal“<br>EN “Channel” | 5 / 7 | +40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_MENUE_SPEICHERN` | DE „Speichern“<br>EN “Save” | 9 / 4 | -55,6 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_MENUE_BEENDEN` | DE „Beenden“<br>EN “Quit” | 7 / 4 | -42,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_MENUE_WEITER` | DE „Weiterspielen“<br>EN “Resume” | 13 / 6 | -53,8 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_KANAL_LADEN` | DE „Einen gespeicherten Spielstand wählen.“<br>EN “Pick a saved game.” | 38 / 18 | -52,6 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_VERSTANDEN` | DE „Verstanden“<br>EN “Got it” | 10 / 6 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_PLATZ_SCHNELL` | DE „Schnellspeicher“<br>EN “Quicksave” | 15 / 9 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_GELOESCHT` | DE „Spielstand gelöscht“<br>EN “Save deleted” | 19 / 12 | -36,8 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OPT_GERAEUSCHE` | DE „Geräusche“<br>EN “Sound effects” | 9 / 13 | +44,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OPT_TEXTTEMPO` | DE „Textgeschwindigkeit“<br>EN “Text speed” | 19 / 10 | -47,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OPT_TEMPO_LANGSAM` | DE „langsam“<br>EN “slow” | 7 / 4 | -42,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OPT_TEMPO_SCHNELL` | DE „schnell“<br>EN “fast” | 7 / 4 | -42,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OPT_HOTSPOT_NAMEN` | DE „Namen zu den Hotspots zeigen“<br>EN “Show hotspot names” | 28 / 18 | -35,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OPT_RHYTHMUS_UEBERSPRINGEN` | DE „Rhythmus-Minispiel überspringen“<br>EN “Skip rhythm minigame” | 31 / 20 | -35,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TASTE_SCHNELLSPEICHERN` | DE „Schnellspeichern“<br>EN “Quicksave” | 16 / 9 | -43,8 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TASTENAME_SPACE` | DE „Leertaste“<br>EN “Space” | 9 / 5 | -44,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TASTENAME_SHIFT` | DE „Umschalt“<br>EN “Shift” | 8 / 5 | -37,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TASTENAME_ESCAPE` | DE „Esc“<br>EN “Escape” | 3 / 6 | +100 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `UI_TASTENAME_DELETE` | DE „Entf“<br>EN “Delete” | 4 / 6 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TASTENAME_UP` | DE „Pfeil hoch“<br>EN “Up” | 10 / 2 | -80 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TASTENAME_DOWN` | DE „Pfeil runter“<br>EN “Down” | 12 / 4 | -66,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TASTENAME_LEFT` | DE „Pfeil links“<br>EN “Left” | 11 / 4 | -63,6 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_TASTENAME_RIGHT` | DE „Pfeil rechts“<br>EN “Right” | 12 / 5 | -58,3 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_RAUM_STARTBUERO` | DE „Startbüro“<br>EN “Registration office” | 9 / 19 | +111,1 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_RAUM_GRABHUEGEL` | DE „Grabhügel Syrakus“<br>EN “Burial mound of Syracuse” | 17 / 24 | +41,2 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_SANDWEG` | DE „Sandweg“<br>EN “Sandy path” | 7 / 10 | +42,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_TUER_ZUM_STARTBUERO` | DE „Startbüro“<br>EN “Registration office” | 9 / 19 | +111,1 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_VENUSSTATUE` | DE „Venusstatue“<br>EN “Statue of Venus” | 11 / 15 | +36,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_FORMULARBERG` | DE „Formularberg“<br>EN “Mountain of forms” | 12 / 17 | +41,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_LAUFBAHN` | DE „Laufbahn“<br>EN “Running track” | 8 / 13 | +62,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ZUSCHAUERRAENGE` | DE „Zuschauerränge“<br>EN “Stands” | 14 / 6 | -57,1 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_SIEGERLISTE` | DE „Siegerliste“<br>EN “List of victors” | 11 / 15 | +36,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_WURFHEBEL` | DE „Wurfhebel“<br>EN “Throwing lever” | 9 / 14 | +55,6 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ZAHNRAEDER` | DE „Zahnräder“<br>EN “Gears” | 9 / 5 | -44,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_FAECHERWEDLER` | DE „Fächerwedler“<br>EN “Fanners” | 12 / 7 | -41,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_KAUGUMMI` | DE „Kaugummi“<br>EN “Chewing gum” | 8 / 11 | +37,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_BILDTAFEL` | DE „Bildtafel“<br>EN “Picture tablet” | 9 / 14 | +55,6 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_FLADEN` | DE „Fladen“<br>EN “Flatbread” | 6 / 9 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_RUNDSCHREIBEN` | DE „Rundschreiben“<br>EN “Circular” | 13 / 8 | -38,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_SCHALLPLATTE` | DE „Schallplatte“<br>EN “Record” | 12 / 6 | -50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_SCHRIFTROLLE` | DE „Schriftrolle“<br>EN “Scroll” | 12 / 6 | -50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_OPAS_PAPYRUS` | DE „Opas Papyrus“<br>EN “Grandpa's papyrus” | 12 / 17 | +41,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_W2_KACHEL_KATZE` | DE „Katze“<br>EN “Cat” | 5 / 3 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_W2_KACHEL_SONNE` | DE „Sonne“<br>EN “Sun” | 5 / 3 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_W2_KACHEL_SCHLANGE` | DE „Schlange“<br>EN “Snake” | 8 / 5 | -37,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_W2_KACHEL_FEDER` | DE „Feder“<br>EN “Feather” | 5 / 7 | +40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_W2_HEBEL_ZIEHEN` | DE „Abspringen!“<br>EN “Launch!” | 11 / 7 | -36,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_MS_WINKEL_FLACH` | DE „flach“<br>EN “shallow” | 5 / 7 | +40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_MS_HEBEL_KORB` | DE „Korb“<br>EN “Basket” | 4 / 6 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_RAUM_APOTHEKENGASSE` | DE „Apothekengasse mit Pastillenautomat“<br>EN “Pharmacy alley” | 35 / 14 | -60 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `UI_RAUM_KUEHLUNG` | DE „Kühlung“<br>EN “Cooling room” | 7 / 12 | +71,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_AUTOMAT` | DE „Automat“<br>EN “Vending machine” | 7 / 15 | +114,3 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_DATENANSCHLUSS` | DE „Datenanschluss“<br>EN “Data port” | 14 / 9 | -35,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_FLUR` | DE „Flur“<br>EN “Corridor” | 4 / 8 | +100 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_GANG` | DE „Gang“<br>EN “Passage” | 4 / 7 | +75 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_GUMMIHUHN` | DE „Gummihuhn“<br>EN “Rubber chicken” | 9 / 14 | +55,6 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_HALTERUNG` | DE „Halterung“<br>EN “Mount” | 9 / 5 | -44,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_HANDTUCH` | DE „Handtuch“<br>EN “Towel” | 8 / 5 | -37,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_HIMMEL` | DE „Himmel“<br>EN “Sky” | 6 / 3 | -50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_KAPSELN` | DE „Kapseln“<br>EN “Pods” | 7 / 4 | -42,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_LAUTSPRECHER` | DE „Lautsprecher“<br>EN “Speaker” | 12 / 7 | -41,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_OMAS_KEKSE` | DE „Omas Kekse“<br>EN “Granny's biscuits” | 10 / 17 | +70 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_PANZERTUER` | DE „Panzertür“<br>EN “Armoured door” | 9 / 13 | +44,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_PAPPKUCHEN` | DE „Pappkuchen“<br>EN “Cardboard cake” | 10 / 14 | +40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_REBELLIN` | DE „Rebellin“<br>EN “Rebel woman” | 8 / 11 | +37,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_SCHWARZE_KATZE` | DE „Schwarze Katze“<br>EN “Black cat” | 14 / 9 | -35,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_SONNE` | DE „Sonne“<br>EN “Sun” | 5 / 3 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_TAPETE` | DE „Tapete“<br>EN “Wallpaper” | 6 / 9 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_KOPIERER` | DE „Kopierer“<br>EN “Photocopier” | 8 / 11 | +37,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_BILLIG_FERNBEDIENUNG` | DE „Billig-Fernbedienung“<br>EN “Cheap remote” | 20 / 12 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_BOTTICHE` | DE „Bottiche“<br>EN “Vats” | 8 / 4 | -50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_EINZELBILD_1` | DE „Einzelbild 1“<br>EN “Frame 1” | 12 / 7 | -41,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_EINZELBILD_2` | DE „Einzelbild 2“<br>EN “Frame 2” | 12 / 7 | -41,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_EINZELBILD_3` | DE „Einzelbild 3“<br>EN “Frame 3” | 12 / 7 | -41,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_EINZELBILD_4` | DE „Einzelbild 4“<br>EN “Frame 4” | 12 / 7 | -41,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_GEIER` | DE „Geier“<br>EN “Vulture” | 5 / 7 | +40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_GOLDENE_FERNBEDIENUNG` | DE „Goldene Fernbedienung“<br>EN “Golden remote” | 21 / 13 | -38,1 % | Inhalt oder Form in der Fundtabelle bearbeitet. |
| `UI_OBJ_KEKSDOSE` | DE „Keksdose“<br>EN “Biscuit tin” | 8 / 11 | +37,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_KLAPPE` | DE „Klappe“<br>EN “Clapperboard” | 6 / 12 | +100 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_LATERNE` | DE „Laterne“<br>EN “Street lamp” | 7 / 11 | +57,1 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_LAUFBAND` | DE „Laufband“<br>EN “Conveyor belt” | 8 / 13 | +62,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_MIKROFONANGEL` | DE „Mikrofonangel“<br>EN “Boom mic” | 13 / 8 | -38,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_MUELLPRESSE` | DE „Müllpresse“<br>EN “Trash compactor” | 10 / 15 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_NACHRICHTENSPRECHER` | DE „Nachrichtensprecher“<br>EN “Newsreader” | 19 / 10 | -47,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_NEBEL` | DE „Nebel“<br>EN “Fog” | 5 / 3 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_PROGRAMMZEITSCHRIFT` | DE „Programmzeitschrift“<br>EN “TV guide” | 19 / 8 | -57,9 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_REGIESTUHL` | DE „Regiestuhl“<br>EN “Director's chair” | 10 / 16 | +60 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ROEHRENFERNSEHER` | DE „Röhrenfernseher mit Rauschen“<br>EN “CRT TV with static” | 28 / 18 | -35,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_WAND_MIT_GOLDENEN_SCHALLPLATTEN` | DE „Wand mit goldenen Schallplatten“<br>EN “Wall of gold records” | 31 / 20 | -35,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_ZAHLENFELD_MIT_CODE` | DE „Zahlenfeld mit Code“<br>EN “Keypad” | 19 / 6 | -68,4 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_W4_ZS_TIERTORT` | DE „Tiertort Savanne“<br>EN “Paw and Order: Savannah” | 16 / 23 | +43,8 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_W4_TANZ_TAKT` | DE „Im Takt“<br>EN “On the beat” | 7 / 11 | +57,1 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_MS_TANZ_EINZAEHLEN` | DE „Gleich geht es los …“<br>EN “Here we go …” | 20 / 12 | -40 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_OMA` | DE „Oma“<br>EN “Grandma” | 3 / 7 | +133,3 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_OBJ_MUTTER` | DE „Mutter“<br>EN “Mum” | 6 / 3 | -50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_FI_TASTE_LAUTER` | DE „Lauter“<br>EN “Volume up” | 6 / 9 | +50 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_WELTNAME_WELT_1` | DE „Schwurbelstein“<br>EN “Waffleton” | 14 / 9 | -35,7 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |
| `UI_STEUERHILFE_PAD_KREUZ` | DE „Steuerkreuz“<br>EN “D-pad” | 11 / 5 | -54,5 % | Bezeichnung vollständig lassen. Bei knapper Fläche im UI mit großer Schrift prüfen. |

#### Wörtliche Belege zu den Musterlisten

Jede ID erscheint hier einmal, auch wenn sie in beiden Sprachen oder in mehreren Mustern vorkommt. Die Sprecherangabe macht Rollen- und Regietext unterscheidbar.

| ID | Figur | Deutscher Wortlaut | Englischer Wortlaut |
| :--- | :--- | :--- | :--- |
| `UI_AUSGANG_ANSEHEN` | UI | Da geht's lang: {ziel}. | That way: {ziel}. |
| `UI_EINKAUF_SOFA` | UI | Nächstes Jahr: Sofa für zwei. | Next year: sofa for two. |
| `UI_RAUM_LUFTSCHLOSS` | UI | Luftschloss | Castle in the air |
| `UI_OBJ_LUFTSCHLOSS` | UI | Luftschloss | Castle in the air |
| `UI_WELT_1_ENDE` | UI | Hier endet diese Fassung. Welt 2 folgt. | This version ends here. World 2 to follow. |
| `UI_ZIEL_W1_R11B` | UI | Die Besen loswerden | Get rid of the brooms |
| `UI_ZIEL_W3_R6B` | UI | Die Klone loswerden | Get rid of the clones |
| `UI_ZIEL_W3_R10` | UI | M.U.T.T.I. stoppen | Stop M.O.T.H.E.R. |
| `UI_TELEMETRIE_TITEL` | UI | Testversion: Darf das Spiel mitschreiben? | Test build: may the game keep a log? |
| `UI_TELEMETRIE_FRAGE` | UI | Das Spiel kann ein anonymes Protokoll schreiben: welche Räume, wie lange je Rätsel, welche Hinweise, welche Klicks ins Leere. Keine Namen, nichts über dich. Die Datei bleibt auf deinem Rechner, bis du sie selbst schickst. Ändern geht jederzeit in den Einstellungen. | The game can keep an anonymous log: which rooms, how long each puzzle takes, which hints, which clicks hit nothing. No names, nothing about you. The file stays on your computer until you send it yourself. You can change this any time in the settings. |
| `UI_TASCHE_HILFE` | UI | Auswählen packt ein oder aus. Ansehen: Pixel fragen. | Select to pack or unpack. Look to ask Pixel. |
| `UI_MENUE_NEUES_SPIEL_SICHER` | UI | Noch mal wählen: Es beginnt ein neues Spiel. Deine Spielstände bleiben erhalten. | Select again to start a new game. Your saved games are kept. |
| `UI_MENUE_HAUPTMENUE_SICHER` | UI | Noch mal klicken: Was nicht gespeichert ist, geht verloren. | Click again: anything unsaved will be lost. |
| `UI_ERRUNGENSCHAFT_FREI` | UI | Errungenschaft: %s | Achievement: %s |
| `UI_ERR_OHNE_PFOTE_1` | UI | Ohne Pfote: Welt 1 | No Paw: World 1 |
| `UI_ERR_OHNE_PFOTE_2` | UI | Ohne Pfote: Welt 2 | No Paw: World 2 |
| `UI_ERR_OHNE_PFOTE_3` | UI | Ohne Pfote: Welt 3 | No Paw: World 3 |
| `UI_ERR_OHNE_PFOTE_4` | UI | Ohne Pfote: Welt 4 | No Paw: World 4 |
| `UI_WELT_2_ENDE` | UI | Hier endet diese Fassung. Welt 3 folgt. | This version ends here. World 3 to follow. |
| `UI_WELT_3_ENDE` | UI | Hier endet diese Fassung. Welt 4 folgt. | This version ends here. World 4 to follow. |
| `UI_OBJ_MUTTI` | UI | M.U.T.T.I. | M.O.T.H.E.R. |
| `UI_OBJ_PLAKAT` | UI | Plakat M.U.T.T.I. | M.O.T.H.E.R. poster |
| `UI_W3_TAUSCH_TUER_SCHMIDT` | UI | Tür: verschlossen ↔ Schmidt: gesprächig | Door: locked ↔ Schmidt: talkative |
| `UI_W3_TAUSCH_TUER_AUTO` | UI | Tür: grau ↔ Auto: rot | Door: grey ↔ Car: red |
| `UI_W3_TAUSCH_TUER_HAUSSCHUHE` | UI | Tür: verschlossen ↔ Schmidt: Hausschuhe | Door: locked ↔ Schmidt: slippers |
| `UI_W3_TAUSCH_SCHMIDT_BAUM` | UI | Schmidt: gesprächig ↔ Baum: grün | Schmidt: talkative ↔ Tree: green |
| `UI_W3_TAUSCH_ORIGINAL_TASSE` | UI | Schmidt: Original ↔ Kaffeetasse: Kopie | Schmidt: original ↔ Coffee cup: copy |
| `UI_W3_TAUSCH_ORIGINAL_KLON` | UI | Schmidt: Original ↔ Klon: Kopie | Schmidt: original ↔ Clone: copy |
| `UI_W3_TAUSCH_HAUSSCHUHE_TASSE` | UI | Schmidt: Hausschuhe ↔ Kaffeetasse: leer | Schmidt: slippers ↔ Coffee cup: empty |
| `UI_W3_TAUSCH_ORIGINAL_PFLANZE` | UI | Schmidt: Original ↔ Topfpflanze: gleich | Schmidt: original ↔ Potted plant: identical |
| `UI_W3_TAUSCH_BERND_MAX` | UI | Bernd: schwer ↔ Max: leicht | Bernd: heavy ↔ Max: light |
| `UI_W3_TAUSCH_BERND_KUCHEN` | UI | Bernd: schwer ↔ Pappkuchen: Pappe | Bernd: heavy ↔ Cardboard cake: cardboard |
| `UI_W3_TAUSCH_BERND_EHRLICH` | UI | Bernd: treu ↔ Pappkuchen: ehrlich | Bernd: loyal ↔ Cardboard cake: honest |
| `UI_W3_TAUSCH_SCHALTER_MUEDE` | UI | Bodenschalter: ungedrückt ↔ Max: müde | Floor switch: unpressed ↔ Max: tired |
| `UI_W3_TAUSCH_LASER_HUHN` | UI | Laser: tödlich ↔ Gummihuhn: harmlos | Laser: deadly ↔ Rubber chicken: harmless |
| `UI_W3_TAUSCH_LASER_FARBE` | UI | Laser: rot ↔ Gummihuhn: gelb | Laser: red ↔ Rubber chicken: yellow |
| `UI_W3_TAUSCH_LASER_SOCKEL` | UI | Laser: tödlich ↔ Sockel: fest | Laser: deadly ↔ Plinth: solid |
| `UI_W3_TAUSCH_HUHN_KRITZELEI` | UI | Gummihuhn: harmlos ↔ Kritzelei: wahr | Rubber chicken: harmless ↔ Scribble: true |
| `UI_W3_TAUSCH_TUER_LAUTSPRECHER` | UI | Tür: verschlossen ↔ Lautsprecher: gesprächig | Door: locked ↔ Speaker: talkative |
| `UI_W3_TAUSCH_BERND_HUHN` | UI | Bernd: schwer ↔ Gummihuhn: leicht | Bernd: heavy ↔ Rubber chicken: light |
| `UI_W3_TAUSCH_TUER_BERND` | UI | Tür: verschlossen ↔ Bernd: schwer | Door: locked ↔ Bernd: heavy |
| `UI_W3_TAUSCH_LAUTSPRECHER_HUHN` | UI | Lautsprecher: gesprächig ↔ Gummihuhn: leicht | Speaker: talkative ↔ Rubber chicken: light |
| `UI_W3_TAUSCH_LAUTSPRECHER_BERND` | UI | Lautsprecher: gesprächig ↔ Bernd: schwer | Speaker: talkative ↔ Bernd: heavy |
| `UI_W3_TAUSCH_TUER_HUHN` | UI | Tür: verschlossen ↔ Gummihuhn: leicht | Door: locked ↔ Rubber chicken: light |
| `UI_W3_TAUSCH_ZELLE_KEKSE` | UI | Energiezelle: heiß ↔ Omas Kekse: kalt | Energy cell: hot ↔ Granny's biscuits: cold |
| `UI_W3_TAUSCH_ZELLE_MAX` | UI | Energiezelle: heiß ↔ Max: müde | Energy cell: hot ↔ Max: tired |
| `UI_W3_CODE_WAHL_1` | UI | Code-Sicht: ein Wort anklicken · Rechtsklick schließt | Code view: click a word · right-click closes |
| `UI_W3_CODE_WAHL_2` | UI | „%s“ tauschen mit … · Rechtsklick: anderes Wort | Swap “%s” with … · right-click: other word |
| `UI_OBJ_PANEL_EXPLOSION` | UI | Panel Explosion | Panel: explosion |
| `UI_OBJ_PANEL_HELD_SPRINGT` | UI | Panel Held springt | Panel: hero jumps |
| `UI_OBJ_PANEL_SCHURKE_IM_KAESE` | UI | Panel Schurke im Käse | Panel: villain in the cheese |
| `UI_OBJ_PANEL_SCHURKE_LACHT` | UI | Panel Schurke lacht | Panel: villain laughs |
| `UI_W4_ZS_2015` | UI | 20:15 – Küchen-Sitcom, Folge 112 | 8:15 pm – Kitchen sitcom, episode 112 |
| `UI_W4_ZS_MITTERNACHT` | UI | Mitternachts-TV: Friedhofs-Funk | Midnight TV: Graveyard Funk |
| `UI_W4_ZS_TIERTORT` | UI | Tiertort Savanne | Paw and Order: Savannah |
| `UI_MS_TANZ_HILFE` | UI | Tritt zwischen zwei Schlägen auf: Klick, Leertaste oder A. | Step between two beats: click, space bar or A. |
| `UI_FI_KANAL_3` | UI | Kanal 3 – Schwurbelstein | Channel 3 – Waffleton |
| `UI_FI_KANAL_7` | UI | Kanal 7 – Antikodonien | Channel 7 – Antikodonien |
| `UI_FI_KANAL_42` | UI | Kanal 42 – Neo-Neustadt 2099 | Channel 42 – Neo-Neustadt 2099 |
| `UI_STEUERHILFE_HOTSPOTS` | UI | Halten: alles zeigen, was man anklicken kann | Hold: show everything you can click |

**Durchgang I abgeschlossen. Damit sind die Durchgänge A bis I fertig.**

## Durchgangsübergreifende Rückrufe und Satzmuster

Die Zählung umfasst die acht Textdateien A bis H. Jede Sprache wird am eigenen Wortlaut gezählt. Damit sind auch Formen sichtbar, die in einzelnen Durchgängen nur einmal vorkommen. Eine wiederkehrende Form kann einen absichtlichen Rückruf tragen.

### Deutsch

| Form | Anzahl IDs | Alle IDs | Einordnung |
| :--- | ---: | :--- | :--- |
| Reihenfolge ausdrücklich nachreichen | 12 | `P0_DACH_OPA_0080`, `W1_INV_MAX_0030`, `W2_FINA_RAM_0010`, `W2_HINT_PIX_1131`, `W3_ANK_PIX_0070_2`, `W3_TERM_MAX_0120`, `W3_HINT_PIX_0750`, `W4_HINT_PIX_0060`, `W4_HINT_PIX_0510`, `ZS1_DACH_OPA_0070`, `FI_RAET_PIX_0370`, `FI_ABSP_PIX_0200_2` | Bei Rezepten und Lösungen ist die Ordnung Spielinformation. Bei einem beiläufigen Dreierwitz kündigt der Nachsatz dagegen eine schon hörbare Steigerung erneut an. |
| Pixel rechtfertigt den Ton der eigenen Äußerung | 4 | `ZS1_DACH_PIX_0324`, `FI_RUF_PIX_0230_2`, `FI_INV_PIX_0015`, `SYS_ERS_PIX_0150` | Eierdrohung, Protokoll und Eigennutz sind verschiedene Anlässe. Das zweimalige Statement über die Redeweise klingt dennoch nach derselben Autorenstimme. |
| Berufung auf eine Rolle | 3 | `W1_DORF_PIX_0420_2`, `W2_FAHR_PIX_0160_2`, `SYS_ERS_PIX_0170` | Der Witz steht und fällt mit dem angeblichen Beruf. Der Ersatzpool kann dieselbe Geste zusätzlich zu den Weltendialogen auslösen. |
| Tierart als Gegenargument | 2 | `W1_HINT_PIX_0230`, `SYS_ERS_PIX_0240` | Bei Pixel ist das eine wiedererkennbare Abwehrhaltung. An der konkreten Verwechslung entscheidet sich, ob der Nachsatz eine neue Pointe trägt. |
| Pfoten als Arbeitsverweigerung oder Kompetenznachweis | 8 | `P0_HINT_PIX_0230_2`, `P0_HINT_PIX_0235_2`, `W2_INV_PIX_0070`, `W3_NUD_PIX_0650`, `W3_TERM_PIX_0210`, `W3_KAM3_PIX_0280_2`, `W3_STR_PIX_1020`, `W4_PIXM_PIX_0280` | Die gleiche Begründung kann Hilfe ablehnen oder eine Fähigkeit erklären. Die doppelte Antennenfassung ist eine bedingte Wiederholung. |
| Erklärung nach dem Witz | 2 | `P0_WOHN_MAX_0365`, `W4_FERN_MAX_0210` | Wo vorher bereits ein aussagekräftiges Bild steht, klingt die Erklärung austauschbar. Der Empfang bei Opa und Gerds Dauerprogramm haben verschiedene konkrete Pointen. |
| Eierkarton und Inventar-Ei | 2 | `ZS1_DACH_PIX_0324`, `FI_INV_PIX_0015` | Absichtlicher Rückruf. Für beide Einsätze dieselbe Fassung verwenden, damit die neue Pointe den alten Einsatz wieder aufnimmt. |
| Klebender Kochlöffel | 2 | `W1_STAB_MAX_0550`, `FI_RAET_MAX_0140` | Erst die Verleihung des Zauberstabs, später die Ofentür. In beiden Takes trägt „binding agent“ den Wortwitz zwischen Küche und Klebstoff. |
| Prinzessin im anderen Schloss | 4 | `W1_WASS_TOA_0020`, `W1_LUFT_TOA_0600`, `W1_THRO_TOA_0540`, `FI_RUF_TOA_0050` | Die drei Fassungen zerlegen dieselbe Spielanspielung absichtlich immer früher. Der Milch-Rückruf im Abspann wechselt sowohl den Gegenstand als auch das Ziel. |
| Abschied des Hausmeisters | 6 | `W3_EING_HAU_0150`, `W3_EING_HAU_0220`, `W3_ENDE_HAU_0070`, `W4_WERB_WER_0210`, `FI_RUF_HAU_0190`, `FI_WOHN_HAU_0390` | Beim Roboter die Filmformel in den Fassungen mit Entschärfung und in der Geschirrtuch-Pointe gleich lassen. Die Trefferliste enthält auch die wörtliche Verwendung anderer Figuren. |

### Englisch

| Form | Anzahl IDs | Alle IDs | Einordnung |
| :--- | ---: | :--- | :--- |
| Reihenfolge ausdrücklich nachreichen | 11 | `P0_DACH_OPA_0080`, `W1_INV_MAX_0030`, `W2_FINA_RAM_0010`, `W2_HINT_PIX_1131`, `W3_ANK_PIX_0070_2`, `W3_TERM_MAX_0120`, `W4_HINT_PIX_0060`, `W4_HINT_PIX_0510`, `ZS1_DACH_OPA_0070`, `FI_RAET_PIX_0370`, `FI_ABSP_PIX_0200_2` | Bei Rezepten und Lösungen ist die Ordnung Spielinformation. Bei einem beiläufigen Dreierwitz kündigt der Nachsatz dagegen eine schon hörbare Steigerung erneut an. |
| Pixel rechtfertigt den Ton der eigenen Äußerung | 4 | `ZS1_DACH_PIX_0324`, `FI_RUF_PIX_0230_2`, `FI_INV_PIX_0015`, `SYS_ERS_PIX_0150` | Eierdrohung, Protokoll und Eigennutz sind verschiedene Anlässe. Das zweimalige Statement über die Redeweise klingt dennoch nach derselben Autorenstimme. |
| Berufung auf eine Rolle | 3 | `W1_DORF_PIX_0420_2`, `W2_FAHR_PIX_0160_2`, `SYS_ERS_PIX_0170` | Der Witz steht und fällt mit dem angeblichen Beruf. Der Ersatzpool kann dieselbe Geste zusätzlich zu den Weltendialogen auslösen. |
| Tierart als Gegenargument | 2 | `W1_HINT_PIX_0230`, `SYS_ERS_PIX_0240` | Bei Pixel ist das eine wiedererkennbare Abwehrhaltung. An der konkreten Verwechslung entscheidet sich, ob der Nachsatz eine neue Pointe trägt. |
| Pfoten als Arbeitsverweigerung oder Kompetenznachweis | 8 | `P0_HINT_PIX_0230_2`, `P0_HINT_PIX_0235_2`, `W2_INV_PIX_0070`, `W3_NUD_PIX_0650`, `W3_TERM_PIX_0210`, `W3_KAM3_PIX_0280_2`, `W3_STR_PIX_1020`, `W4_PIXM_PIX_0280` | Die gleiche Begründung kann Hilfe ablehnen oder eine Fähigkeit erklären. Die doppelte Antennenfassung ist eine bedingte Wiederholung. |
| Erklärung nach dem Witz | 2 | `P0_WOHN_MAX_0365`, `W4_FERN_MAX_0210` | Wo vorher bereits ein aussagekräftiges Bild steht, klingt die Erklärung austauschbar. Der Empfang bei Opa und Gerds Dauerprogramm haben verschiedene konkrete Pointen. |
| Eierkarton und Inventar-Ei | 2 | `ZS1_DACH_PIX_0324`, `FI_INV_PIX_0015` | Absichtlicher Rückruf. Für beide Einsätze dieselbe Fassung verwenden, damit die neue Pointe den alten Einsatz wieder aufnimmt. |
| Klebender Kochlöffel | 2 | `W1_STAB_MAX_0550`, `FI_RAET_MAX_0140` | Erst die Verleihung des Zauberstabs, später die Ofentür. In beiden Takes trägt „binding agent“ den Wortwitz zwischen Küche und Klebstoff. |
| Prinzessin im anderen Schloss | 4 | `W1_WASS_TOA_0020`, `W1_LUFT_TOA_0600`, `W1_THRO_TOA_0540`, `FI_RUF_TOA_0050` | Die drei Fassungen zerlegen dieselbe Spielanspielung absichtlich immer früher. Der Milch-Rückruf im Abspann wechselt sowohl den Gegenstand als auch das Ziel. |
| Abschied des Hausmeisters | 8 | `W2_KUCH_MAX_0250`, `W3_EING_MAX_1083`, `W3_EING_HAU_0150`, `W3_EING_HAU_0220`, `W3_ENDE_HAU_0070`, `W4_WERB_WER_0210`, `FI_RUF_HAU_0190`, `FI_WOHN_HAU_0390` | Beim Roboter die Filmformel in den Fassungen mit Entschärfung und in der Geschirrtuch-Pointe gleich lassen. Die Trefferliste enthält auch die wörtliche Verwendung anderer Figuren. |

### Wörtliche Belege

| ID | Figur | DE | EN |
| :--- | :--- | :--- | :--- |
| `P0_WOHN_MAX_0365` | Max | Senkrecht drei: „Funknetz, vier Buchstaben“. Opa hat „NEIN“ eingetragen. Das erklärt einiges über den Empfang in diesem Haus. | Three down: "Wireless network, four letters". Grandpa wrote "NOPE". That explains a lot about the reception in this house. |
| `P0_DACH_OPA_0080` | Opa | Drittens eine ewige Energiezelle. Und viertens die Goldene Fernbedienung. Genau in der Reihenfolge. | Third, an Eternal Energy Cell. And fourth, the Golden Remote. In exactly that order. |
| `P0_HINT_PIX_0230_2` | Pixel | Ich würde es selbst tun, aber ich habe Pfoten und einen Ruf. | I would do it myself, but I have paws and a reputation. |
| `P0_HINT_PIX_0235_2` | Pixel | Ich würde es selbst tun, aber ich habe Pfoten und einen Ruf. | I would do it myself, but I have paws and a reputation. |
| `W1_DORF_PIX_0420_2` | Pixel | und das sage ich dir als jemand, der sich mit Lügen auskennt. Beruflich, gewissermaßen. | and I say that as someone who knows about lies. Professionally, so to speak. |
| `W1_STAB_MAX_0550` | Max | Klebt. Ich nenne das eine Bindung. | Sticky. I call that a bond. |
| `W1_WASS_TOA_0020` | Toadi | Danke, Max! Aber die Prinzessin ist in einem anderen Schloss! | Thank you, Max! But the princess is in another castle! |
| `W1_LUFT_TOA_0600` | Toadi | Danke, Max! Aber die Prinzessin ist in einem anderen … | Thank you, Max! But the princess is in another … |
| `W1_THRO_TOA_0540` | Toadi | Danke, Max! Aber die Prinzessin ist in … da ist sie. Sie ist hier. Hoheit, du bist in diesem Schloss! | Thank you, Max! But the princess is in … there she is. She's here. Your Highness, you're in this castle! |
| `W1_INV_MAX_0030` | Max | Ein Ziegenfell-Vorleger. Er riecht nach Taverne, Bier und Ziege, genau in dieser Reihenfolge. | A goatskin rug. It smells of tavern, beer and goat, in exactly that order. |
| `W1_HINT_PIX_0230` | Pixel | Schmier Käse auf den Löffel. Ich bin ein Kater, kein Lösungsbuch. | Smear cheese on the spoon. I am a tomcat, not a walkthrough. |
| `W2_FAHR_PIX_0160_2` | Pixel | Diese Antike kennt kein Maß, und das sage ich als jemand, der sich gern etwas gönnt. | This antiquity knows no moderation, and I say that as someone who likes to treat himself. |
| `W2_KUCH_MAX_0250` | Max | Ich komm wieder. | I'll be back. |
| `W2_FINA_RAM_0010` | Ramses | Das Finale! Speer, Diskus, Ringen! In dieser Reihenfolge! Oder in einer anderen! In dieser! | The final! Javelin, discus, wrestling! In that order! Or another one! This one! |
| `W2_INV_PIX_0070` | Pixel | Ein Pharao mit zwei Zeptern, der sich nicht entscheiden kann. Ich habe vier Pfoten und entscheide trotzdem schneller. | A pharaoh with two sceptres who cannot make up his mind. I have four paws and still decide faster. |
| `W2_HINT_PIX_1131` | Pixel | Hermes, Spiegel, Cicero, Pixel. In dieser Reihenfolge in die vier Felder. Mein Name steht zuletzt, weil der Höhepunkt zuletzt kommt. | Hermes, mirror, Cicero, Pixel. In that order in the four fields. My name comes last because the climax comes last. |
| `W3_ANK_PIX_0070_2` | Pixel | In genau dieser Reihenfolge. Die Erklärung darf gern ausfallen, wenn der Heizkörper groß genug ist. | In exactly that order. The explanation can be skipped if the radiator is big enough. |
| `W3_NUD_PIX_0650` | Pixel | Ich habe vier Pfoten, wie Sie sicher bemerkt haben. Steht mir da nicht ein gewisser Rabatt zu? | I have four paws, as you have surely noticed. Am I not entitled to a certain discount? |
| `W3_TERM_MAX_0120` | Max | Kreis auf rot. Dreieck auf grün. Quadrat auf gelb. In der Reihenfolge. Bitte. Ich schreibe einem Kater bitte. | Circle to red. Triangle to green. Square to yellow. In that order. Please. I'm saying please to a cat. |
| `W3_TERM_PIX_0210` | Pixel | Ein Panel mit drei Buchsen und drei Kabeln. Ich habe Pfoten, keine Finger. | A panel with three sockets and three cables. I have paws, not fingers. |
| `W3_EING_MAX_1083` | Max | Ich komm wieder. Wirklich. | I'll be back. Really. |
| `W3_EING_HAU_0150` | Modell 08/15 | Pfiat di, Bursche. Ich komme wieder. Also: Ich bleibe hier. Aber es klingt besser so. | Servus, lad. I'll be back. That is: I'm staying here. But it sounds better that way. |
| `W3_EING_HAU_0220` | Modell 08/15 | Pfiat euch. Ich komme wieder. Diesmal stimmt es. | Servus, all. I'll be back. This time it's true. |
| `W3_KAM3_PIX_0280_2` | Pixel | Ich habe vier Pfoten ohne Flügel und gebe dir seit drei Welten alle. Niemand dankt mir. | I have four paws without wings and have been giving you all of them for three worlds. Nobody thanks me. |
| `W3_ENDE_HAU_0070` | Modell 08/15 | Wenn du mich brauchst: Ich komme. Ich komme wieder. Diesmal stimmt es wirklich. | If you need me: I'll come. I'll be back. This time it's really true. |
| `W3_STR_PIX_1020` | Pixel | Vier Finger pro Hand. Ich habe vier Pfoten mit je fünf Zehen. Er rechnet nach. Er ist enttäuscht. Wir werden keine Freunde. | Four fingers per hand. I have four paws with five toes each. He is working it out. He is disappointed. We will not be friends. |
| `W3_HINT_PIX_0750` | Pixel | Kreis zu Rot, Dreieck zu Grün, Quadrat zu Gelb. In der Reihenfolge von der Wand. Wenn Max quakt, war es die falsche. | Circle to red, triangle to green, square to yellow. In the order on the wall. If Max quacks, it was the wrong one. |
| `W4_FERN_MAX_0210` | Max | „Glücksrad-Shopping, rund um die Uhr“. Gerd schläft also nie. Das erklärt einiges. | "Lucky Wheel Shopping, round the clock". So Gerd never sleeps. Honestly, that explains a lot. |
| `W4_WERB_WER_0210` | Dr. Werbepause | Das ist … das ist NICHT im Angebot! Ich komme wieder! Nach der Werbung! | This is … this is NOT on offer! I'll be back! After the break! |
| `W4_PIXM_PIX_0280` | Pixel | Pfoten. Ich habe Pfoten. Das hier ist für Wesen mit Daumen gebaut, also für dich. | Paws. I have paws. This is built for creatures with thumbs, so for you. |
| `W4_HINT_PIX_0060` | Pixel | Gerhard, das Krokodil, Vier. In der Reihenfolge. Falsch antworten kostet nichts außer Würde. | Gerald, the crocodile, Four. In that order. A wrong answer costs nothing but dignity. |
| `W4_HINT_PIX_0510` | Pixel | Pause, Adapter mit Band, Stumm, Untertitel, Sendersuchlauf. In der Reihenfolge. Falsche Tasten kosten nichts, außer dass er sich bedankt. | Pause, adapter with tape, Mute, Subtitles, Channel search. In that order. Wrong buttons cost nothing, except that he thanks you. |
| `ZS1_DACH_OPA_0070` | Opa | Natürlich interessiert mich das! Beides interessiert mich! Nur eben in dieser Reihenfolge. | Of course I care! I care about both! Just in that order. |
| `ZS1_DACH_PIX_0324` | Pixel | Ein Ei. Drei Minuten, weich, mit Salz. Ich sage das nicht als Drohung. Ich sage das als Vision. | An egg. Three minutes, soft, with salt. I am not saying that as a threat. I am saying it as a vision. |
| `FI_RUF_TOA_0050` | Toadi | Danke, Max! Aber die Prinzessin ist … ach nein, da ist sie ja. | Thank you, Max! But the princess is … oh no, there she is. |
| `FI_RUF_HAU_0190` | Modell 08/15 | Ich komme wieder. Habe ich gesagt. Ich halte Wort. Ich halte alles, was man mir hinhält. | I'll be back. I said so. I keep my word. I keep hold of anything you hand me. |
| `FI_RUF_PIX_0230_2` | Pixel | Ich sage das nicht als Vorwurf. Ich sage es fürs Protokoll, und das Protokoll vergisst nichts. | I do not say that as a reproach. I say it for the record, and the record forgets nothing. |
| `FI_RAET_MAX_0140` | Max | Der Kochlöffel klemmt in der Ofentür, er klebt, und er hält. Ich nenne das eine Bindung. | The wooden spoon is wedged in the oven door, it sticks, and it holds. I call that a bond. |
| `FI_RAET_PIX_0370` | Pixel | Erst die Tür halten, dann stoppen. In dieser Reihenfolge, genau wie bei Dosen: erst öffnen, dann fressen. | Hold the door first, then stop it. In that order, just like with tins: open first, then eat. |
| `FI_WOHN_HAU_0390` | Modell 08/15 | Ich komme wieder. Mit dem Geschirrtuch. | I'll be back. With the tea towel. |
| `FI_INV_PIX_0015` | Pixel | Ein Ei. Drei Minuten, weich, mit Salz. Ich sage das nicht als Drohung. Ich sage das als Vision. | An egg. Three minutes, soft, with salt. I am not saying that as a threat. I am saying it as a vision. |
| `FI_ABSP_TOA_0020` | Toadi | Tut mir leid, Max, aber deine Milch ist in einem anderen Supermarkt. | Sorry, Max, but your milk is in another supermarket. |
| `FI_ABSP_PIX_0200_2` | Pixel | Ich brauche einen Moment. Oder eine Dose. Am besten beides, und zwar in dieser Reihenfolge. | I need a moment. Or a tin. Ideally both, in that order. |
| `SYS_ERS_PIX_0150` | Pixel | Versuch es mit Thunfisch. Ich sage das nicht aus Eigennutz, | Try tuna. I do not say this out of self-interest, |
| `SYS_ERS_PIX_0170` | Pixel | Nein. Und ich sage das als jemand, der seit Jahren beruflich Nein sagt. | No. And I say that as someone who has been saying no professionally for years. |
| `SYS_ERS_PIX_0240` | Pixel | Ich bin ein Kater, kein Schraubenzieher. Diese Verwechslung passiert dir in meiner Gegenwart erstaunlich oft. | I am a cat, not a screwdriver. You make that mix-up surprisingly often in my presence. |

**Abgeschlossen sind A (Prolog), B bis E (Welten 1 bis 4), F (Zwischenspiele), G (Finale und Abspann), H (Systemtexte) und I (Oberfläche).**
