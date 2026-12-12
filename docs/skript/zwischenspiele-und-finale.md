# Skript Zwischenspiele und Finale

Das Skript der drei Zwischenspiele (Rückkehren auf den Dachboden nach Welt 1, 2 und 3: Werbeblock, Artefakt-Abgabe, Passwort-Versuch, Pixels Notizbuch, Ansehen-Zeilen für den jeweiligen Dachboden-Zustand und Reisetasche packen mit Pixels Kommentaren) sowie des kompletten Finales (Heimkehr, Stufe 1 als Spielphase, Hilferuf, letztes Rätsel mit Hinweisen und Fehlversuchen, Stufe 2, Geburtstag, Abspann-Szene und Abspann): 170 Zeilen Zwischenspiele und 280 Zeilen Finale samt Abspann, zusammen 450. Kurzform wie im Prolog: ID, Sprecher, Text, Regie oder Auslöser; Bedingungen stehen in der letzten Spalte (Schalter W3\_FREUND\_0815 für Modell 08/15 als Freund, FI\_KEKSE\_DABEI für Omas Kekse: gesetzt, sobald die Kekstüte im Inventar ist, also eingepackt für Welt 4 oder im Finale aus der Fundkiste genommen, Goblin-Weg A/B, FI\_LUKE\_ERKANNT für den Abschluss von Finale Stufe 1). Sprecherkürzel neu: HAU für Modell 08/15, ZEL Zeldina, TOA Toadi, WAL Waldemar, FLI Flimmer, GER Gerd Glück, ARC Archimedes, RAM Ramses, HER Hermes, KAL Kalle; dazu die festen Kürzel OMA, MUT und NAR (Erzähler, Sprecher „–“) aus den Spielsystemen. Räume, Gegenstände und Schalter stehen in der [Welt-Tabelle Finale](../welten/finale.yaml), Abläufe, Lösungen und Hinweisstufen in [Rätsel Finale](../raetsel/finale.md). Ersatzzeilen gelten aus dem Prolog-Skript.

## 1. Zwischenspiel 1: Rückkehr nach Welt 1 (Kanal 3)

Szene. Fünf Sekunden Werbeblock auf dem Zapp-O-Mat (Milchglas, Kuh, Preisschild, Blitz), dann purzeln Max und Pixel aus dem Bildschirm. Dachboden am späten Nachmittag, das Licht durchs Dachfenster steht noch hoch. Max hält das Drachenei. Rückverwandlungs-Effekt (Glitzer, Plopp) beim Ablegen; Opa erklärt ihn weg, Max glaubt ihm.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| ZS1\_DACH\_NAR\_0010 | – | Werbeblock: Milchglas, Kuh, leeres Preisschild, Blitz. Fünf Sekunden, dann Rauschen. | Effekt Werbeblock, Jingle Werbeblock-Spot |
| ZS1\_DACH\_PIX\_0020 | Pixel | Milch. Fünf Sekunden lang nichts als Milch, ein Glas und eine Kuh. // Und niemand in diesem Haushalt fragt sich, warum. Niemand außer mir, wie üblich. | kommt aus dem Bildschirm, schüttelt sich |
| ZS1\_DACH\_MAX\_0030 | Max | Welche Milch? Ich hab nur Rauschen gesehen und dann den Boden. Der kam übrigens ziemlich schnell näher. | landet auf dem Boden, Ei im Arm |
| ZS1\_DACH\_PIX\_0040 | Pixel | Ihr Menschen seht nie die Werbung, immer nur das Programm. // Das ist, wenn ich das anmerken darf, euer ganzes Problem als Spezies. Eins von mehreren. |  |
| ZS1\_DACH\_OPA\_0050 | Opa | Max! Das Ei! Du hast das Ei! Ist es ganz? Sag mir, dass es ganz ist, ich kann nicht hinsehen! | stürzt heran, Hände zittern |
| ZS1\_DACH\_MAX\_0060 | Max | Es ist ganz. Ich übrigens auch, falls das jemanden interessiert. Drei Tage Mittelalter, und keiner fragt nach mir. |  |
| ZS1\_DACH\_OPA\_0070 | Opa | Natürlich interessiert mich das! Beides interessiert mich! Nur eben in dieser Reihenfolge. | nimmt das Ei wie ein Baby |
| ZS1\_DACH\_MAX\_0072 | Max | Der Drache hat ein bisschen geweint, als ich's mitgenommen hab. Jetzt trägt er Kopftuch und räumt auf. Lange Geschichte. |  |
| ZS1\_DACH\_OPA\_0074 | Opa | Drachen weinen immer, das ist die Luftfeuchtigkeit da drüben. Erzähl mir alles! Nein, warte. Erst das Ei. | wiegt das Ei |
| ZS1\_DACH\_OPA\_0080 | Opa | Der Eierkarton! Modell Spezialzwecke, sechsfach gepolstert. Den hab ich extra für heute aufgehoben. | holt einen gewöhnlichen Eierkarton von der Werkbank |
| ZS1\_DACH\_MAX\_0090 | Max | Opa, das ist ein Eierkarton. Da waren mal Eier drin. Ganz normale Eier aus dem Supermarkt. |  |
| ZS1\_DACH\_OPA\_0100 | Opa | Für Spezialzwecke. Steht doch drauf. Hab ich selbst draufgeschrieben, also stimmt es. | zeigt auf eine Bleistiftkritzelei: „Spezialzwecke“ |
| ZS1\_DACH\_NAR\_0110 | – | Opa legt das Ei in den Karton. Glitzer, ein leises Plopp. Das Ei sieht plötzlich sehr nach Ei aus. | Effekt Verwandlung; Werkbank-Ablage Zustand 1 |
| ZS1\_DACH\_MAX\_0120 | Max | Komisch. Drüben war es größer. Und goldener. Und es hatte Schuppen, ich schwör's, ich hab es durch den halben Turm getragen. |  |
| ZS1\_DACH\_OPA\_0130 | Opa | Rückverwandlungsschwund. Völlig normal. Drüben ist alles ein bisschen größer, das macht das Fernsehen. | schnell, zu schnell |
| ZS1\_DACH\_MAX\_0132 | Max | Rückverwandlungsschwund. Okay. Klingt jedenfalls so, als hätte das schon mal jemand nachgemessen. | glaubt ihm |
| ZS1\_DACH\_PIX\_0140 | Pixel | Gestern noch Bio-Freiland mit eigenem Drachen als Wachpersonal. Heute ein Eierkarton. // Ich sage nichts. Ich bin nur ein Kater. // Ein Kater allerdings, das sei angemerkt, mit zwei sehr guten Augen. |  |
| ZS1\_DACH\_MAX\_0142 | Max | Ich hab auch Augen. Und die sehen ein Ei in einem Eierkarton, sonst gar nichts. |  |
| ZS1\_DACH\_MAX\_0150 | Max | Okay. Ein Ding ist da, drei fehlen noch. Dann wär ein Viertel vom Passwort jetzt doch nur fair, oder? | Hände in der Bauchtasche |
| ZS1\_DACH\_OPA\_0160 | Opa | Fair! Weißt du, was fair ist? Der Zapp-O-Mat! Er wählt den Kanal nicht nach Laune, sondern nach Frequenz! | Finger erhoben, Vortragsmodus |
| ZS1\_DACH\_OPA\_0170 | Opa | 1962 hat man geglaubt, Fernsehen kommt aus der Steckdose. Ich habe bewiesen, dass es auch zurückgeht! // Die Antenne, Modell Kleiderbügel, ist nur das Empfangsorgan. Das Sendeorgan bist du! | Erklären-Animation |
| ZS1\_DACH\_MAX\_0180 | Max | Hast du das verstanden? Ich glaub, das war ein Nein. Ein sehr langes Nein mit Jahreszahl. | zu Pixel |
| ZS1\_DACH\_PIX\_0190 | Pixel | Das war ein Nein mit Fußnoten. Dein Großvater ist ein Vortrag auf zwei Beinen. // Ich höre ihm seit vierzehn Jahren zu, meistens im Schlaf, und habe noch nie das Ende erlebt. |  |
| ZS1\_DACH\_MAX\_0192 | Max | Ich hab da drüben übrigens einen Dunklen Lord zurück in die Schule geschickt, Opa. Mit einem Kochlöffel. |  |
| ZS1\_DACH\_OPA\_0194 | Opa | Siehst du! Und das ganz ohne WLAN. Stell dir vor, was du mit WLAN alles nicht geschafft hättest. | strahlt |
| ZS1\_DACH\_OPA\_0200 | Opa | Vier Dinge, ein Passwort. Ehrenwort eines Wissenschaftlers. Und jetzt: Kanal 7! |  |
| ZS1\_DACH\_MAX\_0202 | Max | Jetzt sofort? Ich bin gerade erst gelandet. Meine Schuhe sind gefühlt noch im Mittelalter. |  |
| ZS1\_DACH\_OPA\_0204 | Opa | Erst wird gepackt, dann gedreht. Dreh am Knopf, wenn du so weit bist, und die Tasche steht bereit. | nickt zum Drehknopf |
| ZS1\_DACH\_PIX\_0210 | Pixel | Einen Moment, bitte. Bevor hier irgendjemand an irgendetwas dreht: das Notizbuch. | springt auf die Werkbank, Pfote aufs Notizbuch |
| ZS1\_DACH\_PIX\_0220 | Pixel | Notizbuch, Seite 3, wie angekündigt: ein Ei, weich, zum Frühstück. Ganz oben. // Nicht dieses Ei, um Himmels willen. Dieses Ei hat eine Vorgeschichte und einen Drachen als Mutter. | Notizbuch Seite 3, Eintrag 1; Jingle Notizbuch |
| ZS1\_DACH\_MAX\_0230 | Max | Du hast die Liste wirklich angefangen. Ich dachte, das war ein Witz. |  |
| ZS1\_DACH\_PIX\_0240 | Pixel | Jeder braucht eine Liste. Deine ist leer, meine hat Ziele. // Ziel eins: weich. Ziel zwei kommt noch, ich lasse mich da nicht hetzen. Gute Listen wachsen langsam, wie ein ordentlicher Bauch. |  |

Ansehen auf dem Dachboden, Zustand später Nachmittag. Alle Prolog-Zeilen der unveränderten Objekte bleiben gültig; hier nur, was sich verändert hat.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS1\_DACH\_MAX\_0310 | Max | Ein Ei in einem Eierkarton auf einer Werkbank. Das Normalste, was ich seit drei Tagen gesehen hab, und es kommt von einem Drachen. | Ansehen: Werkbank-Ablage (Ei) |
| ZS1\_DACH\_MAX\_0315 | Max | Ein Drache hat das Ei gewärmt, als wär's sein eigenes. Jetzt liegt es neben Schrauben. Opa hat ein Talent für Ehrfurcht. | Ansehen: Werkbank-Ablage (Ei), zweites Mal |
| ZS1\_DACH\_PIX\_0320 | Pixel | Es liegt da, als hätte es schon immer hierher gehört. // Dinge aus Märchen sollten sich auf einer Werkbank fremd fühlen. Dieses hier hat schon einen Stammplatz. | Ansehen: Werkbank-Ablage, zweites Mal |
| ZS1\_DACH\_MAX\_0322 | Max | Größe M, Freilandhaltung, Drache. Steht so nicht drauf. Sollte es aber. | Ansehen: Werkbank-Ablage (Ei), drittes Mal |
| ZS1\_DACH\_PIX\_0324 | Pixel | Ein Ei. Drei Minuten, weich, mit Salz. Ich sage das nicht als Drohung. Ich sage das als Vision. | Ansehen: Werkbank-Ablage, drittes Mal |
| ZS1\_DACH\_MAX\_0330 | Max | Das Licht hat sich kaum bewegt. Drüben war ich Tage weg, und hier ist höchstens eine Folge vergangen. | Ansehen: Dachfenster |
| ZS1\_DACH\_MAX\_0335 | Max | Eine Fliege läuft übers Glas, dieselbe wie heute Mittag. Die hat nicht mal gemerkt, dass ich weg war. | Ansehen: Dachfenster, zweites Mal |
| ZS1\_DACH\_MAX\_0340 | Max | Der rote Kreis ist immer noch da. Und wenn ich Opa so ansehe, ist es immer noch kein Zahnarzttermin. | Ansehen: Kalender |
| ZS1\_DACH\_MAX\_0345 | Max | Ich hab nachgezählt, wie viele Tage es noch bis zum Kreis sind. Es sind keine mehr. Opa weiß das, deshalb schwitzt er. | Ansehen: Kalender, zweites Mal |
| ZS1\_DACH\_MAX\_0350 | Max | Kanal 3 läuft noch. Ich seh den Turm, und Zeldina hängt gerade Gardinen auf. Sieht aus, als wär sie angekommen. | Ansehen: Zapp-O-Mat |
| ZS1\_DACH\_PIX\_0355 | Pixel | Sie misst die Gardinen mit dem Zollstock nach. Zweimal. // So misst nur jemand, der viel zu lange auf eine eigene Wohnung gewartet hat. Ich kenne das von Futterlieferungen. | Ansehen: Zapp-O-Mat, zweites Mal |
| ZS1\_DACH\_PIX\_0360 | Pixel | Siebzehn Fernbedienungen, und dein Großvater fragt ausgerechnet dich, ob du seine gesehen hast. // Denk einmal darüber nach. Ich tue das schon länger, meistens nachts, auf genau dieser Kiste. | Ansehen: Kiste mit Fernbedienungen |
| ZS1\_DACH\_PIX\_0365 | Pixel | Eine davon hat Bissspuren. Die sind nicht von mir. // Ich sage das nur vorsorglich, weil gleich jemand fragt. Es fragt immer jemand, und es trifft immer den Kater. | Ansehen: Kiste mit Fernbedienungen, zweites Mal |
| ZS1\_DACH\_MAX\_0370 | Max | Der Sessel ist noch bequemer als heute Mittag. Er hat geübt. | Ansehen: Ohrensessel |
| ZS1\_DACH\_MAX\_0375 | Max | Ich setz mich da nicht rein. Wer sich da reinsetzt, wacht in drei Jahren mit Bart auf und hat drei Staffeln verpasst. | Ansehen: Ohrensessel, zweites Mal |

Gespräch mit Opa in der freien Phase (Regel wie im Prolog: Max stellt die Frage, gelesene Optionen verschwinden, „Ich geh packen“ bleibt). Die Prolog-Optionen gelten im Zwischenspiel nicht mehr; ist alles gefragt, kommen Opas Abschiedszeilen aus dem Prolog.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| ZS1\_DACH\_MAX\_0380 | Max | Opa, was wird das eigentlich mit den vier Dingen? | Option Opa |
| ZS1\_DACH\_OPA\_0390 | Opa | Ein Werk. Ein großes, dunkles, warmes Werk. Mehr sage ich nicht, sonst geht es nicht auf. | geheimnisvoll, dann erschrocken über sich selbst |
| ZS1\_DACH\_MAX\_0400 | Max | „Aufgehen“? Du meinst, so wie ein Plan aufgeht. Oder? |  |
| ZS1\_DACH\_PIX\_0410 | Pixel | Wie ein Plan. Selbstverständlich. Wie denn auch sonst. | schnuppert Richtung Opa |
| ZS1\_DACH\_MAX\_0430 | Max | Wie lange war ich eigentlich weg? | Option Opa |
| ZS1\_DACH\_OPA\_0432 | Opa | Eine Folge. Mit Werbung. Drüben läuft die Zeit schneller, der Zapp-O-Mat spult vor. Deshalb merkt deine Mutter nichts. | zufrieden |
| ZS1\_DACH\_MAX\_0434 | Max | Drüben waren es Tage, Opa. Frag meine Füße. |  |
| ZS1\_DACH\_PIX\_0436 | Pixel | Meine auch. Alle vier, und zwar im Chor. // Ich bin ein Wohnungskater. Meine Pfoten sind für Teppich gebaut, und drüben gab es drei Tage lang nur Burggraben und Ziegenpfad. |  |
| ZS1\_DACH\_MAX\_0440 | Max | Was kommt auf Kanal 7? | Option Opa |
| ZS1\_DACH\_OPA\_0442 | Opa | Die Antike! Pyramiden, Philosophen, Olympia. Und ein Pharao, der sich nicht entscheiden kann. | Finger erhoben |
| ZS1\_DACH\_MAX\_0444 | Max | Wofür soll er sich denn entscheiden? |  |
| ZS1\_DACH\_OPA\_0446 | Opa | Für irgendwas. Seit Jahren. Da unten wird alles in dreifacher Ausfertigung erledigt. Nimm was mit, das Ordnung schafft. | Hinweis auf die Sortierende Socke |
| ZS1\_DACH\_MAX\_0450 | Max | Opa, der rote Kreis im Kalender. Da sind keine Tage mehr bis dahin. | Option Opa |
| ZS1\_DACH\_OPA\_0452 | Opa | Ein Termin. Ein runder Termin. Deshalb ja auch der Kreis. Das ist doch völlig logisch. | schaut auf die Werkbank, nicht auf Max |
| ZS1\_DACH\_PIX\_0454 | Pixel | Er riecht wieder nach Angst. Diesmal außerdem ein wenig nach Kuchen. // Zweimal dieselbe Ausrede. Beim dritten Mal trägt er sie als Feiertag in den Kalender ein. |  |
| ZS1\_DACH\_MAX\_0460 | Max | Ich geh packen. | Option Opa, beendet das Gespräch |
| ZS1\_DACH\_OPA\_0462 | Opa | Der Knopf wartet. Die Tasche auch, und die ist strenger als ich. | zeigt zum Drehknopf |

Fundkiste (neu am Kistenstapel, ab Zwischenspiel 1):

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS1\_DACH\_MAX\_0420 | Max | Opas Fundkiste. Da kommt alles rein, was nicht in die Tasche passt. Opa wirft nichts weg, er nennt das sein Archiv. | Ansehen: Fundkiste; gilt in allen drei Zwischenspielen |
| ZS1\_DACH\_MAX\_0425 | Max | Ganz unten liegt ein Zauberwürfel, halb gelöst, seit 1982. Opa sagt, das ist ein Langzeitprojekt. | Ansehen: Fundkiste, zweites Mal; gilt in allen drei Zwischenspielen |

Freie Phase, gilt in allen drei Zwischenspielen (Review 21.11., R5-P-21 und R5-P-26, Sebastian 03.12.): statt der Prolog-Zeilen oder der Ersatzzeile.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS1\_DACH\_MAX\_0470 | Max | Pixel sitzt vor dem Fernseher und starrt aufs Bild. So aufmerksam guckt er sonst nur, wenn ich eine Dose öffne. | Ansehen: Pixel; gilt in allen drei Zwischenspielen |
| ZS1\_DACH\_MAX\_0472 | Max | Pixel will jetzt nicht gestreichelt werden. Er will, dass ich endlich packe. | Benutzen: Pixel; gilt in allen drei Zwischenspielen |
| ZS1\_DACH\_MAX\_0474 | Max | Opa starrt auf den Zapp-O-Mat, als könnte er ihn mit Blicken auf den richtigen Kanal zwingen. | Ansehen: Opa; gilt in allen drei Zwischenspielen |
| ZS1\_DACH\_MAX\_0476 | Max | Der Drehknopf. Mein Ticket in die nächste Welt. Ohne gepackte Tasche lässt Opa mich aber nicht einsteigen. | Ansehen: Drehknopf; gilt in allen drei Zwischenspielen |
| ZS1\_DACH\_MAX\_0478 | Max | Ich wühl da nicht drin. Opa hat ein Ordnungssystem, und ich will nicht schuld sein, wenn es einstürzt. | Benutzen: Fundkiste; gilt in allen drei Zwischenspielen |
| ZS1\_DACH\_MAX\_0480 | Max | Ich lass das Licht an. Im Dunkeln pack ich garantiert die falsche Socke ein. | Benutzen: Lampe; Zwischenspiel 3 |
| ZS1\_DACH\_PIX\_0485 | Pixel | Die Tasche packt sich nicht von allein. Ich habe es getestet: Ich habe mich danebengesetzt und gewartet. | Zuruf nach 45 Sekunden ohne Eingabe, sobald Opa ans Packen erinnert hat; statt der Prolog-Zurufe; gilt in allen drei Zwischenspielen |

Reisetasche packen für Welt 2. Bildschirm Reisetasche (eigene Überlagerung aus den Spielsystemen, keine der 14 Nahansichten): Pflichtfach (Notizbuch, Thunfischdose, Kochlöffel) ist gefüllt, zwei Wahlfächer sind leer. Das Packen beginnt, sobald Max in der freien Phase den Drehknopf benutzt: Opa hält ihn auf und öffnet die Tasche (0510); nach dem Bestätigen folgen Opas Abschied und der zweite Dreh am Knopf (0660). So läuft es in allen drei Zwischenspielen. Daneben liegen alle Gegenstände, die Max aus Welt 1 noch hat, dazu der Dosenöffner aus dem Prolog, den Opa aufgehoben hat. Pixel kommentiert jeden beim Berühren; der Kommentar ist kryptisch, aber ehrlich. Was nicht eingepackt wird, legt Opa in die „Fundkiste“ auf dem Dachboden.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS1\_DACH\_OPA\_0510 | Opa | Zwei Wahlfächer, nicht mehr. Die Tasche hat Prinzipien, und die hab ich ihr beigebracht. | öffnet die Tasche, Bildschirm Reisetasche |
| ZS1\_DACH\_MAX\_0512 | Max | Zwei? Ich hab ungefähr ein halbes Mittelalter in den Hosentaschen. |  |
| ZS1\_DACH\_OPA\_0514 | Opa | Der Rest kommt in die Fundkiste. Ich werfe nichts weg. | klopft auf die Kiste am Kistenstapel; Max legt die Reste der Welt hinein (R5-W2-36) |
| ZS1\_DACH\_PIX\_0520 | Pixel | Der Kochlöffel reist ab jetzt immer mit. Er hat sich das verdient, mehr als manche in diesem Raum. // Und er klebt übrigens noch. Ich habe es mit der Nase geprüft und bereue es. | Berühren: Kochlöffel (Pflichtfach); auch in Zwischenspiel 2 und 3 |
| ZS1\_DACH\_PIX\_0530 | Pixel | Der Thunfisch bleibt. Über Gepäck lasse ich mit mir reden, junger Mann. Über meinen Glauben nicht. | Berühren: Thunfischdose (Pflichtfach); auch in Zwischenspiel 2 und 3 |
| ZS1\_DACH\_PIX\_0535 | Pixel | Das Notizbuch. Darin steht meine Liste, und die reist mit, solange ich atme. Danach wird sie vorgelesen. | Berühren: Notizbuch (Pflichtfach); auch in Zwischenspiel 2 und 3 |
| ZS1\_DACH\_PIX\_0540 | Pixel | Die Socke sortiert alles, was man ihr gibt. // Wo es Beamte gibt, gibt es Stapel, und wo es Stapel gibt, ist so eine Socke Gold wert. Ich kenne mich mit Wäschekörben aus. | Berühren: Sortierende Socke; auch in Zwischenspiel 2 und 3 |
| ZS1\_DACH\_PIX\_0550 | Pixel | Ein Ziegenfell. Ich habe eine Zeit lang darin gelebt, und ich spreche nicht darüber. // Nur so viel: Wo es heiß ist, braucht so etwas kein Mensch. Und kein Kater. | Berühren: Ziegenfell-Vorleger; auch in Zwischenspiel 2 und 3 |
| ZS1\_DACH\_PIX\_0560 | Pixel | Moderworts Zeugnis. Ungenügend in Zaubertränke. // Es beeindruckt niemanden, wenn ich das sagen darf. Außer vielleicht Mütter, und die nicht im guten Sinn. | Berühren: Moderworts Zeugnis; auch in Zwischenspiel 2 und 3 |
| ZS1\_DACH\_PIX\_0570 | Pixel | Der Eimer. Waldemar hat ihn zurückgegeben, nach Paragraf 14b. // Am Nil allerdings gibt es Wasser genug, und Krokodile auch. Einen Eimer braucht man dort höchstens zum Weglaufen. | Berühren: Eimer |
| ZS1\_DACH\_PIX\_0580 | Pixel | Ein Dosenöffner. Er kurbelt und braucht keinen Strom. // Merk dir das gut. Irgendwann braucht alles Strom, und dann sitzt man vor einer vollen Dose und weint. | Berühren: Dosenöffner; auch in Zwischenspiel 2 und 3 |
| ZS1\_DACH\_PIX\_0590 | Pixel | Der Leuchttrank. Er leuchtet, das ist alles. Wo wir hinfahren, scheint ohnehin die Sonne. Rechne selbst. | Berühren: Leuchttrank; nur Goblin-Weg B |
| ZS1\_DACH\_PIX\_0600 | Pixel | Ketchup. Gilt in diesem Königreich als Blut, als Soße und als Unterschrift. // In der Antike kennt das noch keiner. Das ist entweder eine Chance oder ein Problem, und ich wette auf beides. | Berühren: Ketchup; nur Goblin-Weg B |
| ZS1\_DACH\_MAX\_0610 | Max | Zwei Fächer, zwei Dinge. Die Tasche ist strenger als jede Fluggesellschaft. | Beim Versuch, ein drittes einzupacken |
| ZS1\_DACH\_PIX\_0620 | Pixel | Volle Tasche, leere Pfoten. Ich trage ohnehin nichts, das ist eine Frage des Standes. | Bestätigen der Auswahl |
| ZS1\_DACH\_OPA\_0630 | Opa | Diesmal kein Zettel. Ich hab vorgearbeitet. Drüben wartet die Post auf dich. | schließt die Tasche |
| ZS1\_DACH\_MAX\_0640 | Max | Moment. Du hast mir Post in die Antike geschickt? Wie soll das denn bitte gehen? |  |
| ZS1\_DACH\_OPA\_0650 | Opa | Per Boten. Der kommt zu spät, aber er kommt. Kanal 7, Max! Und wenn du Ramses siehst: Er soll sich entscheiden! | zeigt auf den Drehknopf |
| ZS1\_DACH\_MAX\_0660 | Max | Kanal 7. | Benutzen: Drehknopf; Wirbel, Übergang Welt 2 |
| ZS1\_DACH\_PIX\_0670 | Pixel | Erst Reisen durch den Fernseher, jetzt auch noch durch die Zeit. Ich habe es erwähnt, und ich erwähne es auf jedem Kanal. // Zeitreisen bekommen mir nicht. Danach weiß mein Magen nie, ob gerade Frühstück ist. | hinterher |

Hilfe-Pfote in den Zwischenspielen: Es gibt kein Rätsel, offen ist nur das Packen. Pixel sagt in allen drei Zwischenspielen dieselbe Zeile.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS1\_HINT\_PIX\_0010 | Pixel | Dreh am Knopf, dann packen wir. Ist die Tasche zu, dreh noch mal. Mehr gibt es hier nicht zu tun, so leid es mir auch tut. // Ich hätte es gern komplizierter. Dann wäre ich wenigstens unentbehrlich. | Hilfe-Pfote in Zwischenspiel 1 bis 3, nichts offen |

## 2. Zwischenspiel 2: Rückkehr nach Welt 2 (Kanal 7)

Szene. Werbeblock, dann Ankunft. Dachboden am frühen Abend, das Licht liegt flacher und wärmer, die Lampe ist noch aus. Max trägt den Goldenen Sack Pharaonenkorn. Der rote Kreis im Kalender ist jetzt doppelt umrandet. Max ist ein Stück weniger maulig als bei der ersten Rückkehr.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| ZS2\_DACH\_NAR\_0010 | – | Werbeblock: Milchglas, Kuh, Preisschild, Blitz. Fünf Sekunden. | Effekt Werbeblock, Jingle Werbeblock-Spot |
| ZS2\_DACH\_PIX\_0020 | Pixel | Schon wieder Milch. Dieselbe Kuh, dasselbe Glas. // Und diesmal hat sie mich angesehen. Direkt, als wüsste sie etwas über mich, das ich selbst noch nicht weiß. | kommt aus dem Bildschirm |
| ZS2\_DACH\_MAX\_0030 | Max | Du siehst Kühe im Rauschen. Ich seh vor allem Sand in meinen Schuhen, ungefähr eine halbe Wüste. | klopft die Sneaker aus, Sand rieselt |
| ZS2\_DACH\_OPA\_0040 | Opa | Das Korn! Der goldene Sack! Max, du bist ein Held! Ein Held, Modell Enkel! | stürzt heran |
| ZS2\_DACH\_MAX\_0050 | Max | Ramses hat sich übrigens entschieden. Hat nur drei Tage gedauert und einen Fünfkampf. |  |
| ZS2\_DACH\_OPA\_0060 | Opa | Drei Tage! Hier waren es zwanzig Minuten. Der Zapp-O-Mat komprimiert die Zeit. Das Prinzip hab ich vom Schnellkochtopf. |  |
| ZS2\_DACH\_NAR\_0070 | – | Opa stellt den Sack neben den Eierkarton. Glitzer, Plopp. // Der Sack wirkt kleiner, sieht mehr nach Papier aus und ist sehr viel weniger golden. | Effekt Verwandlung; Werkbank-Ablage Zustand 2 |
| ZS2\_DACH\_OPA\_0080 | Opa | Rückverwandlungsschwund. Hab ich doch gesagt. Ganz normal, das kennt jeder Wissenschaftler. | klopft den Sack ab |
| ZS2\_DACH\_NAR\_0090 | – | Eine Staubwolke steigt auf. Pixel niest. | Staubwolke-Effekt |
| ZS2\_DACH\_PIX\_0100 | Pixel | Hatschi. // Bäckerei. | niest, dann trocken |
| ZS2\_DACH\_MAX\_0110 | Max | Gesundheit. Und was? |  |
| ZS2\_DACH\_PIX\_0120 | Pixel | Es riecht nach Bäckerei. Ich sage nur, was meine Nase mir sagt, und meine Nase ist ein Präzisionsinstrument. // Sie lügt ausschließlich bei Fisch, und auch da nur aus Höflichkeit. Das hier ist kein Fisch. |  |
| ZS2\_DACH\_OPA\_0130 | Opa | Das ist der Duft der Pharaonen! Uralt! Legendär! Den riecht man nicht einfach, den atmet man ehrfürchtig ein! | schiebt den Sack ein Stück weiter von Pixel weg |
| ZS2\_DACH\_MAX\_0140 | Max | Opa. Zwei von vier, das ist die Hälfte. In jeder Serie wär jetzt Midseason-Pause, mit Cliffhanger und allem. |  |
| ZS2\_DACH\_OPA\_0150 | Opa | Und? |  |
| ZS2\_DACH\_MAX\_0160 | Max | Und da wär ein halbes Passwort doch fair. Oder … ich helf dir dafür. Im Haushalt. Abwaschen oder so. | sieht weg, als hätte er sich versprochen |
| ZS2\_DACH\_NAR\_0170 | – | Opa sagt nichts. Opa sagt sehr lange nichts. | Opa friert ein, Pixel starrt |
| ZS2\_DACH\_PIX\_0180 | Pixel | Ist er kaputt? Hast du ihn kaputt gemacht? // So still habe ich ihn noch nie erlebt, nicht einmal beim Mittagsschlaf, und da schnarcht er wie eine Kreissäge. |  |
| ZS2\_DACH\_OPA\_0190 | Opa | Du hast gerade … Haushalt gesagt. Freiwillig. Ohne dass dich jemand gefragt hat. | heiser |
| ZS2\_DACH\_MAX\_0200 | Max | Ich nehm es zurück. Das war ein Versprecher, das hat der Sand gemacht. |  |
| ZS2\_DACH\_OPA\_0210 | Opa | Zu spät! Ich hab's gehört, und der Kater hat's auch gehört! Das Passwort gibt es trotzdem erst nach dem vierten Ding. | wieder ganz der Alte |
| ZS2\_DACH\_MAX\_0220 | Max | Natürlich. |  |
| ZS2\_DACH\_PIX\_0230 | Pixel | Notizbuch. Zweiter Eintrag, wie versprochen: irgendwas aus Mehl, mit Kruste. // Nicht dieser Sack, bewahre. Dieser Sack hat ein Siegel mit einer Zahl darauf, und ich mag Zahlen nicht. Sie verraten zu viel. | Notizbuch Seite 3, Eintrag 2; Jingle Notizbuch |
| ZS2\_DACH\_MAX\_0240 | Max | Vierhundertfünf. Hab ich auch gesehen. Klingt nach einem Fehlercode, wenn du mich fragst. |  |
| ZS2\_DACH\_PIX\_0250 | Pixel | Es klingt nach etwas ganz anderem. Aber bitte. Fehlercode. Ich notiere: Fehlercode. |  |

Ansehen auf dem Dachboden, Zustand früher Abend.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS2\_DACH\_MAX\_0310 | Max | Ein Ei und ein Sack Mehl. Wenn da jetzt noch Zucker dazukommt, wird mir das hier echt zu häuslich. | Ansehen: Werkbank-Ablage (Ei, Sack) |
| ZS2\_DACH\_MAX\_0315 | Max | Ei und Mehl nebeneinander. Ich seh sie an und denk an nichts. Ganz bewusst an gar nichts. | Ansehen: Werkbank-Ablage (Ei, Sack), zweites Mal |
| ZS2\_DACH\_PIX\_0320 | Pixel | Ei. Mehl. Ich zähle nicht laut mit, ich zähle leise, in mich hinein. // Und bei vier, das verspreche ich dir, sage ich etwas. Laut und mit Betonung. | Ansehen: Werkbank-Ablage, zweites Mal |
| ZS2\_DACH\_MAX\_0330 | Max | Der rote Kreis ist jetzt doppelt umrandet. Da hat jemand richtig Angst, ihn zu übersehen. | Ansehen: Kalender |
| ZS2\_DACH\_MAX\_0335 | Max | Ich frag Opa lieber nicht, was das ist. Er hat den Kalender eben angeguckt, als würde er ihn gleich anschreien. | Ansehen: Kalender, zweites Mal |
| ZS2\_DACH\_OPA\_0340 | Opa | Der zweite Kreis? Ein Verstärkungskreis. Der hält den ersten zusammen. Rein technisch. | Reden: Opa nach Kalender |
| ZS2\_DACH\_PIX\_0350 | Pixel | Er lügt schon wieder. Es riecht nach Angst, wie beim letzten Mal. // Und diesmal, wenn ich das ergänzen darf, auch nach Mehl. Die Lügen in diesem Haus werden immer nahrhafter. |  |
| ZS2\_DACH\_MAX\_0360 | Max | Das Licht ist orange geworden. Drüben drei Tage, hier ein Nachmittag. Mein Magen rechnet in Tagen. | Ansehen: Dachfenster |
| ZS2\_DACH\_MAX\_0365 | Max | Die Sonne steht so tief, dass Pixels Schatten aussieht wie ein Tiger. Er weiß das. Er bleibt genau da liegen. | Ansehen: Dachfenster, zweites Mal |
| ZS2\_DACH\_MAX\_0370 | Max | Kanal 7. Hermes steht immer noch da und winkt. Der merkt bestimmt erst morgen, dass ich weg bin. | Ansehen: Zapp-O-Mat |
| ZS2\_DACH\_MAX\_0375 | Max | Im Hintergrund trainiert Leonidas. Ich hör ihn durch Opas Lautsprecher brüllen. // Der ist nur Mono, und trotzdem klingt der eine Spartaner wie ein ganzer Fanblock. | Ansehen: Zapp-O-Mat, zweites Mal |
| ZS2\_DACH\_MAX\_0380 | Max | Ein Eierkarton, ein Mehlsack, eine Werkbank. Wenn ich nicht wüsste, dass Opa die Welt rettet, würde ich sagen: Küche. | Ansehen: Werkbank |
| ZS2\_DACH\_PIX\_0385 | Pixel | Mehl, Eier, eine Werkbank. // Sollte dein Großvater jetzt auch noch eine Schürze umbinden, ziehe ich aus. Zu den Nachbarn. Die haben Lachs. | Ansehen: Werkbank, zweites Mal |
| ZS2\_DACH\_PIX\_0390 | Pixel | Siebzehn Fernbedienungen, und keine davon ist golden. // Noch nicht, würde ich sagen, wenn ich etwas sagen würde. Ich sage aber nichts. | Ansehen: Kiste mit Fernbedienungen |
| ZS2\_DACH\_PIX\_0395 | Pixel | Ich habe sie sortiert, nach Geschmack. Die mit den Gummitasten schmecken am besten. // Erzähl das bitte niemandem. Ein Kater hat einen Ruf zu verlieren. | Ansehen: Kiste mit Fernbedienungen, zweites Mal |
| ZS2\_DACH\_MAX\_0400 | Max | Der Sessel. Ich hab einen Fünfkampf hinter mir und setz mich trotzdem nicht. Mit mir stimmt was nicht. | Ansehen: Ohrensessel |
| ZS2\_DACH\_MAX\_0405 | Max | Auf der Armlehne ist ein tiefer Abdruck von Opas Ellbogen. Der Sessel kennt Opa schon länger als ich. | Ansehen: Ohrensessel, zweites Mal |
| ZS2\_DACH\_MAX\_0410 | Max | Opa, warum muss das Korn „fein wie Staub“ sein? | Reden: Opa, Option |
| ZS2\_DACH\_OPA\_0420 | Opa | Weil Klumpen alles ruinieren. Alles! Ein einziger Klumpen, und das ganze Werk fällt in sich zusammen! | dramatisch |
| ZS2\_DACH\_MAX\_0430 | Max | Das Werk. Das in sich zusammenfällt. Wenn es Klumpen hat. Opa, hörst du dir eigentlich manchmal selbst zu? |  |
| ZS2\_DACH\_OPA\_0440 | Opa | So ist Wissenschaft. Frag nicht weiter, du bringst mich nur durcheinander, und dann wird alles klumpig. |  |

Reisetasche packen für Welt 3. Gegenstände aus Welt 1, die Max damals eingepackt hatte, bekommen ihre Zeile aus Zwischenspiel 1; neu sind die Dinge aus Welt 2. Das Olivenöl ist der Schlüssel zu Modell 08/15 (Welt 3) und damit zum Roboter im Finale; Pixels Kommentar ist deshalb der deutlichste.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS2\_DACH\_OPA\_0510 | Opa | Die Tasche! Zwei Fächer. Was nicht mitkommt, kommt in die Fundkiste. Ich werfe nichts weg. | öffnet die Tasche; Max legt die Reste der Welt in die Fundkiste (R5-W2-36), dann Bildschirm Reisetasche |
| ZS2\_DACH\_PIX\_0520 | Pixel | Olivenöl. Für alles, was quietscht, auch für Blechköpfe. // Wo du hinfährst, quietscht vieles. Und manches, was dort quietscht, wäre für ein paar Tropfen sehr dankbar. | Berühren: Olivenöl |
| ZS2\_DACH\_PIX\_0530 | Pixel | Eine geflügelte Sandale. Nur eine, und ausgerechnet die, mit der du zum Religionsgegenstand wurdest. // Leicht, flattert und hat Eigenschaften. Und Eigenschaften, so sagt man, kann man tauschen. | Berühren: Hermes' geflügelte Sandale; auch in Zwischenspiel 3 |
| ZS2\_DACH\_PIX\_0540 | Pixel | Der Olivenkranz. Gold, das kein Gold ist, und damit passt er hervorragend zum Rest dieses Dachbodens. // Theoretisch essbar. Ich habe es probiert. Die Antwort ist nein. | Berühren: Olivenkranz; auch in Zwischenspiel 3 |
| ZS2\_DACH\_PIX\_0550 | Pixel | „Die sieben Antworten.“ Sieben Konter, und kein einziger davon gegen eine Küchenmaschine. // Trotzdem: Papier brennt gut. Falls es irgendwo kalt wird. | Berühren: Schriftrolle „Die sieben Antworten“ |
| ZS2\_DACH\_PIX\_0560 | Pixel | Dein Handy. Drei Prozent. Es hat mehr Welten gesehen als du Ladekabel. // Wo du hinfährst, gibt es Strom. Ob er dir gehört, ist allerdings eine ganz andere Frage. | Berühren: Handy; nur wenn in Welt 2 nicht verbraucht |
| ZS2\_DACH\_PIX\_0570 | Pixel | Kaugummi. Ewiges Brot, sozusagen. In der Zukunft gilt so etwas vermutlich schon als Antiquität. | Berühren: Kaugummi; nur wenn in Welt 2 nicht verbraucht |
| ZS2\_DACH\_PIX\_0580 | Pixel | Der Kugelschreiber. Beamte fürchten ihn. Maschinen vermutlich nicht, aber man weiß nie, wer dort Beamter ist. | Berühren: Kugelschreiber; nur wenn in Welt 2 nicht verbraucht |
| ZS2\_DACH\_PIX\_0590 | Pixel | Der Diskus, oder was auch immer du da geworfen hast. Rund, flach, fliegt. // Wo du hinfährst, fliegt allerdings alles von selbst, sogar die Autos. Damit beeindruckst du dort niemanden. | Berühren: Diskus oder Ersatz; nur wenn behalten |
| ZS2\_DACH\_PIX\_0592 | Pixel | Der Eimer. In der Zukunft soll es ohne Pause regnen. // Ein einzelner Eimer gegen so viel Regen. Ich bewundere seinen Mut. Willst du ihm das wirklich antun? | Berühren: Eimer; aus der Fundkiste |
| ZS2\_DACH\_PIX\_0594 | Pixel | Der Leuchttrank leuchtet immer noch. // Die Zukunft leuchtet an jeder Hauswand, in Farben, die es gar nicht gibt. Daneben ist er eine Kerze am Mittag. | Berühren: Leuchttrank; aus der Fundkiste, nur Goblin-Weg B |
| ZS2\_DACH\_PIX\_0596 | Pixel | Ketchup. In der Zukunft ist bestimmt alles Soße, was man essen darf. // Eine Soße mehr fällt dort kaum auf. Der Ketchup darf meinetwegen mit. Du wirst mich diesen Satz selten sagen hören. | Berühren: Ketchup; aus der Fundkiste, nur Goblin-Weg B |
| ZS2\_DACH\_MAX\_0600 | Max | Zwei Fächer. Ich will einen Rucksack mit Cloud, wo man alles reinlädt und nie wiederfindet. | Beim Versuch, ein drittes einzupacken |
| ZS2\_DACH\_PIX\_0610 | Pixel | Gepackt. Ich habe nichts davon getragen und bin trotzdem vollkommen erschöpft. Mitgefühl ist anstrengend. | Bestätigen der Auswahl |
| ZS2\_DACH\_OPA\_0620 | Opa | Kanal 42. Die Zukunft. Dort gibt es eine … Dame, die alles besser weiß. Hör nicht auf sie. Hör auf dich. | ernst, kurz |
| ZS2\_DACH\_MAX\_0630 | Max | Moment. Du warst schon mal da? |  |
| ZS2\_DACH\_OPA\_0640 | Opa | Ich hab … Prospekte gesehen. Kanal 42, Max! Und bring den Kern heil zurück! | zu schnell, zeigt auf den Drehknopf |
| ZS2\_DACH\_PIX\_0650 | Pixel | „Prospekte.“ Er hat „Prospekte“ gesagt. // Ich lege das ab, ganz hinten in meinem Kopf, auf einen Stapel. Der Stapel heißt: Später. | zu Max |
| ZS2\_DACH\_MAX\_0660 | Max | Kanal 42. | Benutzen: Drehknopf; Wirbel, Übergang Welt 3 |
| ZS2\_DACH\_PIX\_0670 | Pixel | Die Zukunft. Ich wette, dort gibt es Dosenfutter aus dem Drucker. // Ich bin dagegen, und zwar jetzt schon, ohne es probiert zu haben. Bei Dosenfutter bin ich konservativ. | hinterher |

## 3. Zwischenspiel 3: Rückkehr nach Welt 3 (Kanal 42)

Szene. Werbeblock, dann Ankunft. Abendrot durchs Dachfenster, Opa hat die Lampe angeknipst. Max trägt die Ewige Energiezelle, sie glüht orange. Die Kiste mit den kaputten Fernbedienungen steht ab jetzt offen. Omas Kekse sind auf dem Dachboden Hundekuchen (Verwandlungsregel aus Welt 3 gilt in jeder Realität). Max steht spürbar aufrechter.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| ZS3\_DACH\_NAR\_0010 | – | Werbeblock: Milchglas, Kuh, Preisschild, Blitz. Fünf Sekunden. | Effekt Werbeblock, Jingle Werbeblock-Spot |
| ZS3\_DACH\_PIX\_0020 | Pixel | Dreimal Milch. So oft wiederhole nicht einmal ich mich, wenn ich Hunger habe. // Jemand will, dass in diesem Haus etwas gekauft wird. | kommt aus dem Bildschirm |
| ZS3\_DACH\_MAX\_0030 | Max | Es regnet nicht mehr. Ich hatte schon vergessen, wie sich das anfühlt, wenn einem nichts auf den Kopf tropft. | sieht an sich herunter, noch nass |
| ZS3\_DACH\_OPA\_0040 | Opa | Die Zelle. Die Ewige Energiezelle. Gib sie mir. Langsam. Mit beiden Händen. | kommt mit ausgestreckten Armen, fast andachtsvoll |
| ZS3\_DACH\_MAX\_0050 | Max | Sie war eiskalt. Im Fernseher ist sie wieder warm geworden. // Das ist eine lange Geschichte mit einer Küchenmaschine, die mich nicht leiden konnte. | reicht sie über |
| ZS3\_DACH\_NAR\_0060 | – | Opa hält die Zelle ins Licht. Glitzer, Plopp. Sie ist jetzt genau so groß wie sein kleiner Finger. | Effekt Verwandlung |
| ZS3\_DACH\_OPA\_0070 | Opa | Rückverwandlungs… | fängt an |
| ZS3\_DACH\_MAX\_0080 | Max | …schwund. Ich weiß. |  |
| ZS3\_DACH\_NAR\_0090 | – | Opa trägt die Zelle über den Dachboden und legt sie in die Kiste mit den kaputten Fernbedienungen. // Dann schließt er die Kiste nicht. | Kiste bleibt offen |
| ZS3\_DACH\_MAX\_0100 | Max | Du legst die ewige Energiequelle der Menschheit zu deinem Fernbedienungsschrott. Einfach so. |  |
| ZS3\_DACH\_OPA\_0110 | Opa | Dort ist sie am sichersten. Niemand sucht Wertvolles bei Fernbedienungen. Das weiß ich aus Erfahrung. | ausweichend |
| ZS3\_DACH\_MAX\_0112 | Max | Aus Erfahrung? Was hast du denn bitte für Erfahrungen mit Fernbedienungen? |  |
| ZS3\_DACH\_PIX\_0120 | Pixel | Seltsam, sagt Max. Verdächtig, sage ich. // Und rein statistisch bin in diesem Haushalt ich derjenige, der recht hat. Ich führe darüber Buch. | zu Max |
| ZS3\_DACH\_NAR\_0130 | – | Pixel springt in die Kiste, wühlt, taucht mit der Zelle im Maul wieder auf. // Er legt sie auf die Werkbank, genau neben Ei und Mehl. | Werkbank-Ablage Zustand 3, Zelle glüht |
| ZS3\_DACH\_PIX\_0140 | Pixel | Reliquien gehören auf den Altar, zu den anderen Reliquien. // Ei. Mehl. Und ein Ding, das ganz zufällig in eine Fernbedienung passt. // Ich sage nichts. Ich lege es nur hin. | setzt sich kerzengerade, Schwanz um die Pfoten |
| ZS3\_DACH\_OPA\_0150 | Opa | Der Kater sortiert um. Schön. Sehr wissenschaftlich, Pixel. Toll. Wirklich ganz toll. | schwitzt |
| ZS3\_DACH\_MAX\_0160 | Max | Drei von vier. Das Passwort ist „Kuchen123“. Oder? | trocken, aus dem Nichts |
| ZS3\_DACH\_NAR\_0170 | – | Opa verschluckt sich. | Panik-Animation, kurz |
| ZS3\_DACH\_OPA\_0180 | Opa | Eins-zwei-drei? Wie kommst du auf eine dreistellige Zahl? Wer hat dir das gesagt? Der Kater? Hat der Kater was gesagt? |  |
| ZS3\_DACH\_MAX\_0190 | Max | Du. Gerade eben. |  |
| ZS3\_DACH\_OPA\_0200 | Opa | Es ist nicht „Kuchen123“. Es ist etwas völlig anderes mit einer völlig anderen Zahl. Vierter Gegenstand. Dann. | fest |
| ZS3\_DACH\_PIX\_0210 | Pixel | Notizbuch, dritter Eintrag, jetzt offiziell: Batterien für den elektrischen Dosenöffner bei Oma. // Ja, ich weiß, wie das klingt. Nein, ich erkläre es nicht. Ein Kater muss nicht alles begründen. | Notizbuch Seite 3, Eintrag 3; Jingle Notizbuch |
| ZS3\_DACH\_MAX\_0220 | Max | Ei, Mehl, Batterien. Pixel, deine Liste sieht langsam aus wie ein Einkaufszettel. |  |
| ZS3\_DACH\_PIX\_0230 | Pixel | Alle guten Listen sehen so aus. Endlich merkst du etwas. // Leider das Falsche. Aber kleine Fortschritte soll man loben, sagt man. Bei Hunden. |  |

Ansehen auf dem Dachboden, Zustand Abendrot mit Lampe.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS3\_DACH\_MAX\_0310 | Max | Ei, Mehl und eine glühende Batterie. Fehlt nur noch ein Rezept. Haha. Nein, Weltuntergang, ich muss mich konzentrieren. | Ansehen: Werkbank-Ablage (Ei, Sack, Zelle) |
| ZS3\_DACH\_MAX\_0315 | Max | Die Zelle summt, und das Mehl rieselt. Nur das Ei liegt da und rührt sich nicht. Ich glaub, das Ei ist mein Lieblingsteil vom Plan. | Ansehen: Werkbank-Ablage (Ei, Sack, Zelle), zweites Mal |
| ZS3\_DACH\_PIX\_0320 | Pixel | Drei. Ich habe bis drei gezählt, leise, wie versprochen. // Bei vier sage ich etwas. Ein Kater hält sein Wort. Meistens jedenfalls. | Ansehen: Werkbank-Ablage, zweites Mal |
| ZS3\_DACH\_MAX\_0330 | Max | Die Kiste steht offen, und siebzehn Fernbedienungen gucken raus wie Vogelküken. | Ansehen: Kiste mit Fernbedienungen |
| ZS3\_DACH\_MAX\_0335 | Max | Eine ist runtergefallen und hat dabei den Fernseher angeschaltet. Siebzehn Stück, und die einzige, die funktioniert, tut es aus Versehen. | Ansehen: Kiste mit Fernbedienungen, zweites Mal |
| ZS3\_DACH\_PIX\_0340 | Pixel | Sechzehn kaputt. Sechzehn ohne Batterie. // Hier hat jemand sehr lange nach etwas gesucht. Und es nicht gefunden. Und es niemandem erzählt. | Ansehen: Kiste, zweites Mal |
| ZS3\_DACH\_MAX\_0350 | Max | Abendrot. Drüben war ich eine Woche im Regen, und hier sind nicht mal die Abendnachrichten vorbei. | Ansehen: Dachfenster |
| ZS3\_DACH\_MAX\_0355 | Max | Draußen fliegt ein Flugzeug vorbei, und mir kommt es total langsam vor. Ich hab mich viel zu schnell an die Zukunft gewöhnt. | Ansehen: Dachfenster, zweites Mal |
| ZS3\_DACH\_MAX\_0360 | Max | Doppelt umrandet, und jetzt noch ein Ausrufezeichen. Das ist heute. Irgendwas ist heute, und ich komm nicht drauf. | Ansehen: Kalender |
| ZS3\_DACH\_MAX\_0365 | Max | Das Ausrufezeichen ist so fest gemalt, dass der Stift durchs Papier gegangen ist. Der nächste Monat hat jetzt auch einen Termin. | Ansehen: Kalender, zweites Mal |
| ZS3\_DACH\_OPA\_0370 | Opa | Das Ausrufezeichen? Ein Betonungszeichen. Rein wissenschaftlich. Damit der Kreis weiß, dass er wichtig ist. | Reden: Opa nach Kalender |
| ZS3\_DACH\_PIX\_0380 | Pixel | Angst, Mehl und jetzt auch noch Verzweiflung. // Seine Nase würde für ihn lügen. Meine nicht. Meine ist unbestechlich, außer mit Lachs. |  |
| ZS3\_DACH\_MAX\_0390 | Max | Kanal 42. Kalle winkt, und Modell 08/15 wischt den Regen weg. Jeden Tropfen einzeln. | Ansehen: Zapp-O-Mat; nur mit W3\_FREUND\_0815 |
| ZS3\_DACH\_MAX\_0395 | Max | Modell 08/15 winkt mit dem Mopp, und ich wink zurück. Ich hab jetzt einen Brieffreund mit Putzplan. | Ansehen: Zapp-O-Mat, zweites Mal; nur mit W3\_FREUND\_0815 |
| ZS3\_DACH\_MAX\_0400 | Max | Kanal 42. Kalle winkt. Im Hintergrund sucht ein Roboter immer noch eine Frau namens Konner. | Ansehen: Zapp-O-Mat; ohne W3\_FREUND\_0815 |
| ZS3\_DACH\_MAX\_0405 | Max | Er sucht und sucht. Ich hätte ihm helfen können. Ich guck jetzt woanders hin. | Ansehen: Zapp-O-Mat, zweites Mal; ohne W3\_FREUND\_0815 |
| ZS3\_DACH\_MAX\_0410 | Max | Opas Lampe brummt. Hier oben brummt alles, sobald es Strom kriegt. Außer Pixel, der brummt nur, wenn er will. | Ansehen: Lampe |
| ZS3\_DACH\_PIX\_0415 | Pixel | Sie brummt. Ich brumme auch, allerdings nur, wenn man mich streichelt, und auch dann nur nach Absprache. // Die Lampe tut es umsonst und für jeden. Das ist billig. | Ansehen: Lampe, zweites Mal |
| ZS3\_DACH\_MAX\_0420 | Max | Der Sessel. Unter ihm ist Staub, und über ihm bin bald ich. Gleich nach dem vierten Ding. | Ansehen: Ohrensessel |
| ZS3\_DACH\_MAX\_0425 | Max | Ich darf noch nicht. Aber ich hab mir den Platz schon mal angesehen, und die Delle hat genau meine Größe. | Ansehen: Ohrensessel, zweites Mal |
| ZS3\_DACH\_MAX\_0430 | Max | Opas Kochbuch. Die Seite mit dem Eselsohr ist jetzt aufgeschlagen, und da steht „Vorheizen“. Unterstrichen. | Ansehen: Kochbuch; neu ab ZS3 |
| ZS3\_DACH\_MAX\_0435 | Max | Auf der Seite ist ein Fettfleck in Herzform. Kochbücher haben anscheinend Gefühle. Ich zum Glück nicht, ich bin sechzehn. | Ansehen: Kochbuch, zweites Mal; neu ab ZS3 |
| ZS3\_DACH\_PIX\_0440 | Pixel | Vorheizen. Merk dir das Wort. Du wirst es noch brauchen, und dann wirst du an mich denken. |  |
| ZS3\_DACH\_MAX\_0450 | Max | Opa, was genau passiert, wenn das vierte Ding da ist? | Reden: Opa, Option |
| ZS3\_DACH\_OPA\_0460 | Opa | Dann wird es warm. Dann wird es dunkel. Dann wird es gut. // Oder alles bricht zusammen und ich muss in ein anderes Land ziehen. | ernst, dann leiser |
| ZS3\_DACH\_MAX\_0470 | Max | Das klingt nach einem Plan mit Stufen, Opa. Und ich weiß nicht, ob ich alle kennenlernen will. |  |
| ZS3\_DACH\_PIX\_0480 | Pixel | Mit Stufen. Und einer Ofentür. // Ich schweige ab jetzt. Ich habe ohnehin schon viel zu viel gesagt, und keiner hat zugehört. | sieht weg |

Reisetasche packen für Welt 4. Neu sind die Dinge aus Welt 3. Omas Kekse liegen als Hundekuchen neben der Tasche; Pixel kommentiert sie mit seinem entsetzten Gesicht. Ob Max sie einpackt oder in der Fundkiste lässt, ist egal: Beides reicht für den Bonus-Gag im Finale.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| ZS3\_DACH\_OPA\_0510 | Opa | Letztes Packen. Zwei Fächer. Danach brauchst du die Tasche nie wieder. Hoffe ich. Hab ich ausgerechnet. | öffnet die Tasche, Bildschirm Reisetasche |
| ZS3\_DACH\_PIX\_0520 | Pixel | Die Sonnenbrille eines Mannes, der nie blinzelt. // Wo du hinfährst, tragen Leute so etwas, um dazuzugehören. Und dazuzugehören spart dort sehr viel Zeit. | Berühren: Agent Schmidts Sonnenbrille |
| ZS3\_DACH\_PIX\_0530 | Pixel | Hundekuchen. In einer Kekstüte. Ich habe sie gesehen, als sie Kekse waren. // Ich werde das nie verwinden. // Alte Damen mögen Knuspriges. Irgendeine alte Dame. Irgendwann. | Berühren: Omas Kekse (Hundekuchen); Mimik entsetzt |
| ZS3\_DACH\_PIX\_0540 | Pixel | Ein Portalgerät ohne Batterie. Es zeigt eine Sekunde lang Opas Wohnzimmer, wenn man es füttert. // Das Futter liegt praktisch daneben. | Berühren: Portalgerät |
| ZS3\_DACH\_PIX\_0550 | Pixel | Siebenundvierzig Mal Konner, Sahra. Ein Blechkopf hat sie alle besucht. Oder keine. // Papier reist gut. Wertlos, aber leicht. | Reserve, kommt nicht vor: Modell 08/15 nimmt die Telefonbuchseite in Welt 3 (R8) mit; ID bleibt vergeben |
| ZS3\_DACH\_PIX\_0560 | Pixel | Eine Kaffeetasse, die man für das Original hält, und jeder Klon gehorcht ihr. // Im Fernsehen gibt es übrigens sehr viele Klone. Ich sage nur: Sitcom-Familien. | Berühren: Kaffeetasse |
| ZS3\_DACH\_PIX\_0570 | Pixel | Schmidts Akte. Hier Papier, drüben Daten. „Abteilung Fürsorge und Verfolgung.“ // Behörden gibt es überall. Auch im Fernsehen. Besonders da. | Berühren: Schmidts Akte |
| ZS3\_DACH\_PIX\_0580 | Pixel | Kalles Morse-Tabelle. Miau, Miau, Pause, Miau. // Wo du hinfährst, krabble ich durch das Rauschen. Ich brauche keine Tabelle. Du vielleicht. | Berühren: Morse-Tabelle |
| ZS3\_DACH\_PIX\_0590 | Pixel | Das Olivenöl, beziehungsweise der Rest davon. Es hat seine Pflicht getan. // Ich würde es hierlassen. Hier oben quietscht bald einiges, glaub mir. | Berühren: Olivenöl; nur wenn noch im Inventar |
| ZS3\_DACH\_PIX\_0591 | Pixel | Der Eimer. Im Fernsehen kippt so etwas immer von einer Tür auf einen Kopf. // Ich habe diese Sendungen studiert. Der Kopf ist jedes Mal der falsche. | Berühren: Eimer; aus der Fundkiste |
| ZS3\_DACH\_PIX\_0592 | Pixel | Der Leuchttrank. Gegen die Zähne eines Moderators hat er keine Chance. // Lass ihn hier. | Berühren: Leuchttrank; aus der Fundkiste, nur Goblin-Weg B |
| ZS3\_DACH\_PIX\_0593 | Pixel | Ketchup. Im Fernsehen ist das seit jeher Blut, das weiß jede Katze, die Krimis schaut. // Jedes Opfer dort riecht nach Pommes, und kein Kommissar sagt etwas. | Berühren: Ketchup; aus der Fundkiste, nur Goblin-Weg B |
| ZS3\_DACH\_PIX\_0594 | Pixel | „Die sieben Antworten.“ Drüben reicht eine einzige, und die lautet: nach der Werbung. // Sieben wären dort Verschwendung. | Berühren: Schriftrolle „Die sieben Antworten“; aus der Fundkiste |
| ZS3\_DACH\_PIX\_0595 | Pixel | Dein Handy, immer noch drei Prozent. // Du willst einen kleinen Bildschirm in einen großen mitnehmen. Der große frisst den kleinen. // So ist das bei Bildschirmen, und bei Fischen übrigens auch. | Berühren: Handy; aus der Fundkiste, nur wenn in Welt 2 nicht verbraucht |
| ZS3\_DACH\_PIX\_0596 | Pixel | Kaugummi. Unter jedem Stuhl jeder Talkshow klebt seit Jahrzehnten welches. // Du würdest also nichts Neues beitragen. | Berühren: Kaugummi; aus der Fundkiste, nur wenn in Welt 2 nicht verbraucht |
| ZS3\_DACH\_PIX\_0597 | Pixel | Der Kugelschreiber. Damit unterschreiben sie drüben Verträge, die keiner gelesen hat. // Ich rate ab. Vom Lesen wie vom Unterschreiben. | Berühren: Kugelschreiber; aus der Fundkiste, nur wenn in Welt 2 nicht verbraucht |
| ZS3\_DACH\_PIX\_0598 | Pixel | Die Scheibe, was immer sie diesmal ist. Rund und flach genug für eine fliegende Untertasse. // Im Fernsehen fliegen nur Torten, und die treffen immer. Dagegen bist du mit dem Ding ein Anfänger. | Berühren: Diskus oder Ersatz; aus der Fundkiste, nur wenn behalten |
| ZS3\_DACH\_MAX\_0600 | Max | Zwei Fächer, letzte Welt. Die Tasche ist immer noch hart. Von mir kann man das nach drei Welten nicht mehr behaupten. | Beim Versuch, ein drittes einzupacken |
| ZS3\_DACH\_PIX\_0610 | Pixel | Gepackt. Zum letzten Mal. // Ich spreche ein Gebet für die Tasche. Es ist kurz, sie hat ja auch nicht viel geleistet. | Bestätigen der Auswahl |
| ZS3\_DACH\_OPA\_0620 | Opa | Kanal 999. Dort … dort hat mal jemand etwas verloren. Irgendjemand. Falls du es findest: Es gehört mir. Irgendjemandem. | sieht die Kiste an, dann weg |
| ZS3\_DACH\_MAX\_0630 | Max | Opa. |  |
| ZS3\_DACH\_OPA\_0640 | Opa | Vierter Gegenstand! Passwort! Ehrenwort eines Wissenschaftlers! Und wenn da ein Mann im Glitzersakko ist: Nicht hinsetzen! | zeigt auf den Drehknopf |
| ZS3\_DACH\_PIX\_0650 | Pixel | Er kennt den Mann im Glitzersakko. // Ich lege das zu „Prospekte“. Der Stapel wächst, und bald kann ich darauf schlafen. | zu Max |
| ZS3\_DACH\_MAX\_0660 | Max | Kanal 999. | Benutzen: Drehknopf; Wirbel, Übergang Welt 4 |
| ZS3\_DACH\_PIX\_0670 | Pixel | Fernsehen. Endlich etwas, das ich verstehe. Ich habe mehr Stunden davor verbracht als du. // Auf dir. | hinterher |

## 4. Finale: Heimkehr (FI\_DACH)

Szene. Kein Werbeblock: Die Goldene Fernbedienung bricht den Spot nach einer halben Sekunde ab. Dachboden bei Nacht, Lampe an, Mond im Dachfenster. In der Mitte steht Opas große Maschine mit zwei Fassungen und dem Empfänger für die Fernbedienung (Grafik Prolog und Finale, Dachboden Finale). Max steht gerade, Hände aus der Tasche. Die Szene läuft bis zur Verriegelung ohne Spielereingriff.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| FI\_DACH\_NAR\_0010 | – | Das Milchglas erscheint, die Kuh setzt an, und der Bildschirm knackt. // Die Goldene Fernbedienung in Max' Hand blinkt einmal. Schnitt auf den Dachboden. | Werbeblock bricht ab, kein Jingle |
| FI\_DACH\_PIX\_0020 | Pixel | Kein Werbeblock. Keine Kuh. // Mir fehlt etwas, und ich wusste bis eben nicht, dass mir so etwas überhaupt fehlen kann. | kommt aus dem Bildschirm, sieht sich um |
| FI\_DACH\_MAX\_0030 | Max | Es ist dunkel. Opa, es ist richtig dunkel geworden. |  |
| FI\_DACH\_OPA\_0040 | Opa | Natürlich ist es dunkel! Es ist Abend! Vier Welten an einem Nachmittag, das hält kein Tag aus! | steht an der Maschine, Schraubenzieher hinterm Ohr |
| FI\_DACH\_MAX\_0050 | Max | Opa, was ist das? | zeigt auf die Maschine |
| FI\_DACH\_OPA\_0060 | Opa | Das Werk. Ich habe es aufgebaut, während du weg warst. Viermal zwanzig Minuten. Ich bin selbst überrascht. |  |
| FI\_DACH\_OPA\_0070 | Opa | Die Fernbedienung! Die goldene! Du hast sie! Gib sie her. Nein. Warte. Erst die anderen. | greift, zieht die Hand zurück |
| FI\_DACH\_NAR\_0080 | – | Opa nimmt das Ei aus dem Karton und legt es feierlich in die linke Fassung. // Dann den Mehlsack in die rechte. Die Maschine schluckt beides mit einem Klack. | Fassungen schließen sich |
| FI\_DACH\_OPA\_0090 | Opa | Erstens: das Drachenei, Modell ganz. Zweitens: das Pharaonenkorn, Modell fein wie Staub. | zählt an den Fingern |
| FI\_DACH\_OPA\_0100 | Opa | Drittens: die Ewige Energiezelle. Viertens: die Goldene Fernbedienung. Jetzt. | hält die Hand auf; Spielphase: der Spieler gibt ihm die Fernbedienung (Fernbedienung auf Opa) |
| FI\_DACH\_OPA\_0102 | Opa | Die Fernbedienung, Max! Hand auf, Fernbedienung rein. Das ist der ganze Trick. | jeder andere Klick während der Übergabe, abwechselnd mit 0104 |
| FI\_DACH\_OPA\_0104 | Opa | Max. Die Fernbedienung. Ich halte die Hand nicht zur Dekoration auf. | jeder andere Klick während der Übergabe, abwechselnd mit 0102 |
| FI\_DACH\_PIX\_0106 | Pixel | Er hält die Hand auf. Du hast, was hineingehört. Mehr Rätsel ist das hier wirklich nicht. | Hilfe-Pfote während der Übergabe |
| FI\_DACH\_NAR\_0110 | – | Max gibt sie ihm. Glitzer, ein leises Plopp: In Opas Hand ist sie grau und abgegriffen. // Opa klappt hinten den Deckel auf, schiebt die Zelle von der Werkbank hinein, klappt zu. | Effekt Verwandlung, dann nur ein Klick; Opa hält ab jetzt die graue Fernbedienung |
| FI\_DACH\_OPA\_0120 | Opa | Die Zündkapsel. Fertig geladen. | hält sie hoch wie ein Schwert |
| FI\_DACH\_MAX\_0130 | Max | Das ist eine Fernbedienung. |  |
| FI\_DACH\_OPA\_0140 | Opa | Zündkapsel. Mit Tasten. |  |
| FI\_DACH\_MAX\_0150 | Max | Ich bin eine ganze Welt lang hinter einer Fernbedienung hergerannt und hab gedacht, das ist ein Artefakt. | sieht seine Hand an |
| FI\_DACH\_PIX\_0160 | Pixel | Ei. Mehl. Batterie. Fernbedienung. // Im Comic-Kanal habe ich das schon einmal laut gesagt, und dann kam ein Amboss. // Jetzt sage ich es noch einmal, ganz leise. Ohne Amboss, wenn ich bitten darf. | sieht nach oben, sicherheitshalber |
| FI\_DACH\_NAR\_0190 | – | Opa richtet die Zündkapsel auf den Empfänger und drückt. Die Maschine brummt an. // Lampen blinken, Rauch steigt, die Nadel am Druckmesser wandert nach rechts. | Maschine startet, Licht flackert |
| FI\_DACH\_OPA\_0200 | Opa | Es läuft! Es läuft! Zwölf Minuten, dann ist alles anders! | Erklären-Animation, glücklich |
| FI\_DACH\_NAR\_0210 | – | Unten klingelt es. Zweimal. Eine Stimme ruft von unten herauf. | Türklingel, dann Oma aus dem Off |
| FI\_DACH\_OMA\_0220 | Oma (von unten) | Konrad? Ich bin's. Ich bin etwas früher. Mach bitte auf. | gedämpft durch die Decke |
| FI\_DACH\_OPA\_0230 | Opa | Nein. Nein, nein, nein. Nicht jetzt. Nicht sie. Nicht vor der Zeit! | wird blass, Haare noch wilder |
| FI\_DACH\_NAR\_0240 | – | Die Maschine zischt. Ein eiserner Riegel fährt über die Bodenluke, eine rote Lampe blinkt. // Die Druckanzeige steht im roten Bereich. | Luke verriegelt sich, Lampe blinkt |
| FI\_DACH\_OPA\_0250 | Opa | Teig… Drucküberlastung! Sicherheitsverriegelung! Das Werk schützt sich selbst! |  |
| FI\_DACH\_MAX\_0260 | Max | Opa, Oma steht unten vor der Tür, und wir sind hier oben mit deinem Werk eingesperrt. |  |
| FI\_DACH\_OPA\_0270 | Opa | Niemand hält mein dunkles Werk auf! Sie darf es nicht erfahren, bevor es vollendet ist! | brüllt gegen den Lärm, Panik-Animation |
| FI\_DACH\_MAX\_0280 | Max | Okay. Das klang jetzt ziemlich nach Endgegner. | ernst, Spielphase beginnt |

## 5. Finale, Stufe 1: Verriegelt (FI\_RIEG)

Spielphase. Max muss die Luke und die Maschine untersuchen, während Opa seine Sätze brüllt und Pixel nervös wird. Schalter FI\_LUKE\_ERKANNT wird gesetzt, sobald Max die Luke benutzt hat. Erst dann geht es mit dem Hilferuf weiter (Abschnitt 6). Opas drei Weltherrschafts-Sätze kommen in dieser Reihenfolge, jeder Klick auf Opa löst den nächsten aus, danach in Schleife (ab der zweiten Runde statt 0020 die Variante 0022). Oma ruft nach dem zweiten und dritten Satz von unten. Keine Uhr: Die Zeitangaben der Graubox sind durch Klicks ersetzt (finale.gd, Prüffund 242).

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| FI\_RIEG\_OPA\_0010 | Opa | Die Welt wird weich werden! Weich und warm! | Zuruf 1, auch Reden: Opa |
| FI\_RIEG\_OPA\_0020 | Opa | Noch zwölf Minuten, dann kennt mich jeder in diesem Haus! | Zuruf 2 |
| FI\_RIEG\_OPA\_0022 | Opa | Auf meiner Uhr sind das immer noch zwölf Minuten! Wer hat den Kurzzeitwecker an die Verriegelung angeschlossen? | Zuruf, Variante beim zweiten Durchlauf der Verriegelung |
| FI\_RIEG\_OPA\_0030 | Opa | Keiner verlässt diesen Dachboden, bis es aufgegangen ist! | Zuruf 3 |
| FI\_RIEG\_PIX\_0040 | Pixel | Ich habe ihn immer für harmlos gehalten. Vierzehn Jahre lang. // Vierzehn Jahre, junger Mann. Ich habe auf seinem Schoß geschlafen. Ich habe ihm meinen Bauch gezeigt. | nach Zuruf 1; Mimik entsetzt |
| FI\_RIEG\_PIX\_0050 | Pixel | „Weich und warm.“ Das ist entweder das Ende der Welt oder etwas, worauf man sich wunderbar legen kann. // Und ich weiß ehrlich nicht, welches von beiden ich mir wünschen soll. | nach Zuruf 2 |
| FI\_RIEG\_OMA\_0060 | Oma (von unten) | Konrad? Warum riecht es hier im ganzen Treppenhaus nach verbranntem Zucker? | nach Opas zweitem Zuruf |
| FI\_RIEG\_OMA\_0070 | Oma (von unten) | Ich komme jetzt hoch. Ich zähle nicht bis drei. Ich komme einfach. | nach Opas drittem Zuruf; kurzer Schnitt ins Treppenhaus (Abend, Luke oben zu): Oma steigt die Treppe hinauf (Animation Treppe steigen), dann zurück auf den Dachboden; sie wartet ab jetzt unter der Luke |
| FI\_RIEG\_MAX\_0080 | Max | Die Luke. Ein Eisenriegel, so dick wie mein Arm, und eine rote Lampe, die mich auslacht. | Ansehen: Bodenluke |
| FI\_RIEG\_MAX\_0085 | Max | Ich hab am Riegel gezogen, und der Riegel hat zurückgezogen. Er hat gewonnen, und ich hab jetzt einen Abdruck an der Hand. | Ansehen: Bodenluke, zweites Mal |
| FI\_RIEG\_MAX\_0090 | Max | Verriegelt. Richtig verriegelt. Das ist kein Bug, das ist ein Feature, und ich hasse es. | Benutzen: Bodenluke; setzt FI\_LUKE\_ERKANNT |
| FI\_RIEG\_PIX\_0100 | Pixel | Unter einer Tür würde ich durchpassen. Durch Eisen leider nicht. // Ich habe es nie probiert, und ich probiere es auch jetzt nicht. Es gibt Grenzen, und eine davon ist Eisen. | nach Benutzen: Bodenluke |
| FI\_RIEG\_MAX\_0110 | Max | Opas Werk: Kupferrohre, Nieten, ein Manometer im roten Bereich und ein kleines rundes Fenster. Fehlt nur die Lebensleiste. | Ansehen: Maschine |
| FI\_RIEG\_MAX\_0115 | Max | Wenn das Ding eine zweite Phase hat, renne ich. Endgegner haben immer eine zweite Phase, und die ist immer schlimmer. | Ansehen: Maschine, zweites Mal |
| FI\_RIEG\_MAX\_0120 | Max | Hinter dem Fenster bläht sich etwas Braunes auf. Es wächst. Ob es mich sieht, weiß ich nicht, und ich will es auch nicht wissen. | Ansehen: Ofentür |
| FI\_RIEG\_PIX\_0125 | Pixel | Etwas Braunes, das wächst und warm riecht. Ich habe gleichzeitig Hunger und Angst. // Das sind, nebenbei bemerkt, meine zwei Lieblingsgefühle. Sonst habe ich sie nur nacheinander. | Ansehen: Ofentür, zweites Mal |
| FI\_RIEG\_PIX\_0130 | Pixel | Es riecht. Es riecht nicht nach Weltuntergang. // Weltuntergang riecht nach Schwefel, das weiß jeder Kater. Das hier riecht nach … ich sage es nicht. |  |
| FI\_RIEG\_MAX\_0140 | Max | Die Nadel steht im Roten. Rot ist nie gut. Außer bei Sneakern. | Ansehen: Druckmesser |
| FI\_RIEG\_MAX\_0145 | Max | Ich hab ans Glas geklopft, und die Nadel hat gezittert. Dann hab ich aufgehört zu klopfen. Wir verstehen uns jetzt. | Ansehen: Druckmesser, zweites Mal |
| FI\_RIEG\_MAX\_0150 | Max | Zwei Fassungen, beide zu. Da drin sind das Ei und das Mehl. Legendäre Artefakte. Ganz sicher. Was denn sonst. | Ansehen: Fassungen |
| FI\_RIEG\_MAX\_0155 | Max | Ein legendäres Ei und ein legendäres Mehl. Fehlt nur noch eine legendäre Gebrauchsanweisung. | Ansehen: Fassungen, zweites Mal |
| FI\_RIEG\_MAX\_0160 | Max | Eine kleine Schüsselantenne. Da hat Opa die Zündkapsel draufgehalten. Also die Fernbedienung. Also das Ding. | Ansehen: Empfänger |
| FI\_RIEG\_MAX\_0165 | Max | Die Antenne dreht sich mit, wenn ich mich bewege. Sie zielt. Ich hoffe, sie zielt freundlich. | Ansehen: Empfänger, zweites Mal |
| FI\_RIEG\_MAX\_0170 | Max | Opa. Rotes Gesicht, weiße Haare, Schraubenzieher hinterm Ohr. Wenn das der Endgegner ist, war der Rest Tutorial. | Ansehen: Opa |
| FI\_RIEG\_MAX\_0175 | Max | Er schwitzt und lächelt gleichzeitig. Opa hat nichts zu verbergen, außer ungefähr allem. | Ansehen: Opa, zweites Mal |
| FI\_RIEG\_MAX\_0180 | Max | Finger weg, sagt er. Ich fass es auch nicht an, ich hab Angst, dass es zurückfasst. | Benutzen: Maschine |
| FI\_RIEG\_OPA\_0190 | Opa | Finger weg! Das ist auf den Grad genau eingestellt! Auf den Grad! | nach Benutzen: Maschine |
| FI\_RIEG\_MAX\_0200 | Max | Der Mond. Von draußen sieht das hier oben bestimmt total gemütlich aus. | Ansehen: Dachfenster |
| FI\_RIEG\_MAX\_0205 | Max | Da blinkt ein Stern. Wahrscheinlich ein Satellit, der gerade Kanal 999 guckt und sich über uns kaputtlacht. | Ansehen: Dachfenster, zweites Mal |
| FI\_RIEG\_MAX\_0210 | Max | Zu klein für mich, zu hoch für Pixel, und für Oma sowieso viel zu weit oben. Das ist kein Ausgang. | Benutzen: Dachfenster |
| FI\_RIEG\_MAX\_0220 | Max | Der Zapp-O-Mat läuft noch. Kanal 999 zeigt ein leeres Studio und ein goldenes Sofa. Nein danke. | Ansehen: Zapp-O-Mat |
| FI\_RIEG\_MAX\_0225 | Max | Das Sofa auf Kanal 999 dreht sich langsam zu mir. Ich dreh mich weg. Das hab ich da drüben gelernt. | Ansehen: Zapp-O-Mat, zweites Mal |
| FI\_RIEG\_PIX\_0230 | Pixel | Der Fernseher ist der einzige Ausgang hier oben. Und, das sei betont, auch der einzige Eingang. // Denk einmal darüber nach, wer durch Eingänge so alles hereinkommt. Gute Bekannte zum Beispiel. | nach Ansehen: Zapp-O-Mat; nur mit FI\_LUKE\_ERKANNT |
| FI\_RIEG\_MAX\_0240 | Max | Die Zeit läuft, Oma kommt, und die Luke ist zu. Das ist eine Folge, bei der jemand die Pause-Taste versteckt hat. | wenn Max den Drehknopf vor der Luke benutzt (Regeln Finale) |
| FI\_RIEG\_MAX\_0250 | Max | Opas Fundkiste. Ganz oben liegt eine Tüte Hundekuchen. Die aus der Zukunft, die da drüben noch Kekse waren. | Ansehen: Fundkiste; nur wenn Omas Kekse darin liegen; gilt auch in Abschnitt 6 und 7 |
| FI\_RIEG\_PIX\_0255 | Pixel | Die Hundekuchen haben die Reise überlebt. Leider. // Manche Dinge sind ewiger als jede Energiezelle, und fast alle davon sind ungenießbar. | Ansehen: Fundkiste, zweites Mal; nur wenn Omas Kekse darin liegen; gilt auch in Abschnitt 6 und 7 |
| FI\_RIEG\_MAX\_0260 | Max | Die Kekse von der alten Dame, die alles vorher weiß. Vielleicht wusste sie auch, wofür ich die mal brauche. | Benutzen: Fundkiste; nur wenn Omas Kekse darin liegen; Tüte ins Inventar, setzt FI\_KEKSE\_DABEI |
| FI\_RIEG\_PIX\_0270 | Pixel | Du nimmst die Hundekuchen mit. Jetzt. Während deine Großmutter die Treppe heraufkommt. // Ich habe nichts gesehen. Ich war nicht hier. Ich bin ein Gerücht. | nach 0260; Mimik entsetzt |
| FI\_RIEG\_MAX\_0280 | Max | Opas Fundkiste. Er wirft wirklich nichts weg. Und ich inzwischen auch nicht mehr, wie es aussieht. | Ansehen: Fundkiste; ohne Kekse darin |
| FI\_RIEG\_MAX\_0285 | Max | Ganz oben liegt ein Gutschein „Einmal Rasenmähen“, von mir, aus der zweiten Klasse. Opa hat ihn nie eingelöst. Nur behalten. | Ansehen: Fundkiste, zweites Mal; ohne Kekse darin |

## 6. Finale: Hilferuf über den Zapp-O-Mat (FI\_RUF)

Szene mit vier Drehknopf-Stufen. Nach FI\_LUKE\_ERKANNT dreht Max den Knopf einmal durch alle vier Kanäle; der Spieler klickt jeden Kanal selbst an (Reihenfolge frei). Auf jedem Kanal winkt jemand kurz durch den Bildschirm, nur Zeldina (Kanal 3) und, mit Schalter W3\_FREUND\_0815, Modell 08/15 (Kanal 42) kommen heraus. Die Kanalwahl bleibt offen, bis alle vier Kanäle angeklickt sind; dann fasst Zeldina zusammen (0300 oder 0310), und Abschnitt 7 beginnt. Die Gesprächsoptionen 0320 bis 0360 bleiben in Abschnitt 7 wählbar.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| FI\_RUF\_PIX\_0010 | Pixel | Wir brauchen Hilfe, und zwar von drüben. // Du kennst dort Leute. Ich kenne dort vor allem Essen, aber das kommt leider nicht, wenn man es ruft. | nach FI\_LUKE\_ERKANNT |
| FI\_RUF\_MAX\_0020 | Max | Ein Hilferuf per Fernseher. Ich hoffe, irgendwer da drüben hat die Benachrichtigungen an. | geht zum Zapp-O-Mat |
| FI\_RUF\_MAX\_0030 | Max | Kanal 3. Zeldina! Wir hängen fest, Opa ist durchgedreht und die Tür ist zu! | Benutzen: Drehknopf, Kanal 3 |
| FI\_RUF\_ZEL\_0040 | Zeldina | Eine verschlossene Tür, ein durchgedrehter Vermieter und ein Dachboden? Ich komme. Das ist meine Kernkompetenz. | im Bildschirm, Moderworts Zauberstab in der Hand |
| FI\_RUF\_TOA\_0050 | Toadi | Danke, Max! Aber die Prinzessin ist … ach nein, da ist sie ja. | im Hintergrund, Pilzhut schief |
| FI\_RUF\_NAR\_0060 | – | Zeldina klettert aus dem Bildschirm, klopft sich den Staub ab und sieht sich um wie bei einer Besichtigung. | Zeldina betritt den Dachboden, Jingle Figur gewonnen |
| FI\_RUF\_ZEL\_0070 | Zeldina | Schräge Decke, Dachfenster, Altbau. Hübsch. Wie sieht es denn mit den Nebenkosten aus? | sieht nach oben |
| FI\_RUF\_MAX\_0080 | Max | Zeldina, das ist ein Notfall. Keine Besichtigung. |  |
| FI\_RUF\_ZEL\_0090 | Zeldina | Alles ist eine Besichtigung, wenn man lange genug hinsieht. Also gut. Wo brennt's? | sieht die Maschine |
| FI\_RUF\_PIX\_0100 | Pixel | Noch nirgends, Prinzessin. Und genau das finde ich so beunruhigend. |  |
| FI\_RUF\_MAX\_0110 | Max | Kanal 7. Archimedes! Ramses! Irgendwer! | Benutzen: Drehknopf, Kanal 7 |
| FI\_RUF\_ARC\_0120 | Archimedes | Heureka! Nein, Moment, falscher Anlass. Ein verriegelter Dachboden? Hebel! Du brauchst einen Hebel! | im Bildschirm, nass, mit Handtuch |
| FI\_RUF\_RAM\_0130 | Ramses | Soll ich helfen? Oder lieber nicht? Ich überlege. Ich melde mich. Vielleicht. Ziemlich sicher vielleicht. | im Hintergrund, Fächerwedler wedeln |
| FI\_RUF\_HER\_0140 | Hermes | Eilmeldung! Jemand braucht Hilfe! Ich sage es sofort weiter! | rennt durchs Bild |
| FI\_RUF\_MAX\_0150 | Max | Danke. Sehr hilfreich. Alle. |  |
| FI\_RUF\_MAX\_0160 | Max | Kanal 42. Hallo? Jemand mit Gelenken? | Benutzen: Drehknopf, Kanal 42 |
| FI\_RUF\_HAU\_0170 | Modell 08/15 | Servus, Bursche. Verriegelt, sagst du? Ordnungsgemäß? Dann komm ich. Ordnung ist mein Fach. | im Bildschirm, Gelenke geölt; nur W3\_FREUND\_0815 |
| FI\_RUF\_NAR\_0180 | – | Modell 08/15 steigt aus dem Bildschirm, verbeugt sich blechern und sieht die Maschine an wie einen Fleck, der weg muss. | Roboter betritt den Dachboden; nur W3\_FREUND\_0815; Jingle Figur gewonnen |
| FI\_RUF\_HAU\_0190 | Modell 08/15 | Ich komme wieder. Habe ich gesagt. Ich halte Wort. Ich halte alles, was man mir hinhält. | nur W3\_FREUND\_0815 |
| FI\_RUF\_KAL\_0200 | Kalle | Max! Alter! Der Hausmeister ist unterwegs zu Konner Nummer 31. Ich kann dir Miau-Morse schicken. Hilft das? | im Bildschirm; nur ohne W3\_FREUND\_0815 |
| FI\_RUF\_MAX\_0210 | Max | Nein, Kalle. Ehrlich gesagt nicht. | nur ohne W3\_FREUND\_0815 |
| FI\_RUF\_KAL\_0220 | Kalle | Dachte ich mir. Viel Glück, Mann. Du hast noch den Löffel! | winkt; nur ohne W3\_FREUND\_0815 |
| FI\_RUF\_PIX\_0230 | Pixel | Hättest du den Blechkopf geölt, stünde er jetzt hier. // Ich sage das nicht als Vorwurf. Ich sage es fürs Protokoll, und das Protokoll vergisst nichts. | nur ohne W3\_FREUND\_0815 |
| FI\_RUF\_MAX\_0240 | Max | Kanal 999. Flimmer? Irgendwer? | Benutzen: Drehknopf, Kanal 999 |
| FI\_RUF\_FLI\_0250 | Flimmer | Max! Zschh! Ich kann nicht raus, ich bin Rauschen! Aber ich drück dir die Daumen! Ich hab keine Daumen! Zschh! | im Bildschirm, flackert |
| FI\_RUF\_GER\_0260 | Gerd Glück | Eingesperrt? Dann brauchen Sie den Gerd-Glück-Dietrich, nur für kurze Zeit, jetzt mit Gratis-Gerd! | im Hintergrund, Glitzersakko-Lichter |
| FI\_RUF\_MAX\_0270 | Max | Zappmann? | leise |
| FI\_RUF\_NAR\_0280 | – | Auf dem goldenen Sofa sitzt niemand. Ein Zettel liegt darauf: „Bin aufgestanden. Z.“ | Kamera kurz aufs Sofa |
| FI\_RUF\_MAX\_0290 | Max | Gut. Gut für ihn. |  |
| FI\_RUF\_ZEL\_0300 | Zeldina | Also. Eine Prinzessin, ein Kater, ein Junge und ein durchgedrehter Erfinder. Das hat in jedem Märchen gereicht, also reicht es hier auch. | nach allen vier Kanälen; ohne W3\_FREUND\_0815 |
| FI\_RUF\_ZEL\_0310 | Zeldina | Also. Eine Prinzessin, ein Kater, ein Junge, ein Hausmeister und ein durchgedrehter Erfinder. Das ist fast eine WG. | nach allen vier Kanälen; mit W3\_FREUND\_0815 |
| FI\_RUF\_MAX\_0320 | Max | Zeldina, was war das für ein Zauberstab? | Reden: Zeldina, Option |
| FI\_RUF\_ZEL\_0330 | Zeldina | Moderworts. Den hab ich im Duell gefangen, und zurückhaben wollte er ihn dann nicht mehr. // Ich benutze ihn für klemmende Türen. Und für Vermieter. | Hinweis auf Schritt A |
| FI\_RUF\_MAX\_0380 | Max | Für Vermieter? |  |
| FI\_RUF\_ZEL\_0390 | Zeldina | Die klemmen auch. Meistens bei der Kaution. |  |
| FI\_RUF\_MAX\_0340 | Max | Und, hat sich der Turm gelohnt? | Reden: Zeldina, Option |
| FI\_RUF\_ZEL\_0350 | Zeldina | Sieben Stockwerke, kein Aufzug, ein Drache als Untermieter. Ich liebe ihn. Ich suche trotzdem weiter. Man sucht immer weiter. |  |
| FI\_RUF\_MAX\_0400 | Max | Und was suchst du jetzt? |  |
| FI\_RUF\_ZEL\_0410 | Zeldina | Was mit Aufzug. Und ohne Drachen. Der darf aber zu Besuch kommen, er bringt immer Kohlen mit. |  |
| FI\_RUF\_MAX\_0360 | Max | Wie geht's den Gelenken? | Reden: Modell 08/15, Option; nur W3\_FREUND\_0815 |
| FI\_RUF\_HAU\_0370 | Modell 08/15 | Geschmeidig, Bursche. Olivenöl, kalt gepresst. Ich fühle mich wie Baujahr neu. Was soll ich halten? | Hinweis auf Schritt B |

## 7. Finale: Das letzte Rätsel (FI\_RAET)

Vier Schritte, die in jeder Reihenfolge begonnen, aber nur in einer beendet werden können. (A) Zeldina hebelt den Riegel der Luke auf; die Luke bleibt trotzdem zu, weil der Teig-Druck sie von innen festhält (Druckmesser). (B) Die Ofentür muss gehalten werden, bevor die Maschine stoppt: Modell 08/15 hält sie (W3\_FREUND\_0815), sonst klemmt Max den Kochlöffel aus dem Pflichtfach hinein. (C) Die Zündkapsel: Opa hat sie vor Schreck fallen lassen, die Zelle ist herausgesprungen, beides liegt unter dem Ohrensessel; die Zelle so weit hinten, dass nur Pixel sie holen kann (Figurenwechsel). (D) Die rote Taste: Fernbedienung auf den Empfänger, Opa brüllt, Max drückt. Stoppt Max die Maschine vor (B), platzt der Teig heraus, kein Scheitern, nur ein Gag, und der Druck baut sich wieder auf. Das Ende (D) braucht B und C; A ist dafür nicht zwingend, weil beim Stopp auch die Sicherheitsverriegelung zurückfährt, aber Zeldinas Hebeln zeigt, dass der Druck das eigentliche Problem ist. Fehlversuche mit eigener Zeile stehen am Ende der Tabelle. Hinweise in Abschnitt 7b.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| FI\_RAET\_MAX\_0010 | Max | Zeldina, die Luke. Kriegst du die auf? | Reden: Zeldina, Option; Schritt A |
| FI\_RAET\_ZEL\_0020 | Zeldina | Ein Eisenriegel, und ein ziemlich dicker. Ach, wie niedlich. | kniet an der Luke |
| FI\_RAET\_NAR\_0030 | – | Zeldina rammt den schwarzen Zauberstab in den Riegel und dreht. // Funken. Der Riegel springt auf. Die Luke rührt sich trotzdem nicht. | Animation Zauberstab einsetzen; Schritt A gelöst |
| FI\_RAET\_ZEL\_0040 | Zeldina | Der Riegel ist offen. Aber da drückt etwas von innen dagegen. Etwas Großes. Etwas Weiches. |  |
| FI\_RAET\_MAX\_0050 | Max | Der Druck. Die Nadel. Solange das Ding läuft, bleibt die Luke zu, egal was wir machen. | sieht zum Druckmesser |
| FI\_RAET\_PIX\_0060 | Pixel | Dann muss das Ding aufhören zu laufen. Und wer sagt dem Ding, dass es aufhören soll? // Derjenige mit der Zündkapsel. Sieh dir deinen Opa an. Was hat er in der Hand? |  |
| FI\_RAET\_MAX\_0070 | Max | Nichts. Er hat gar nichts in der Hand. Er fuchtelt nur mit leeren Händen herum. | sieht Opa an |
| FI\_RAET\_OPA\_0080 | Opa | Die Zündkapsel! Wo ist die Zündkapsel? Ich hatte sie! Ich hatte sie, als es geklingelt hat! | Panik-Animation, sucht am Boden |
| FI\_RAET\_MAX\_0090 | Max | Zeldina, Opa, der Roboter und ich. Wenn wir jetzt die Luke aufkriegen, kommt Oma rein, und das Ding läuft noch. | Reden: Zeldina nach Schritt A; nur W3\_FREUND\_0815 |
| FI\_RAET\_MAX\_0095 | Max | Zeldina, Opa und ich. Wenn wir jetzt die Luke aufkriegen, kommt Oma rein, und das Ding läuft noch. | Reden: Zeldina nach Schritt A; ohne W3\_FREUND\_0815 |
| FI\_RAET\_ZEL\_0100 | Zeldina | Dann stoppt es. Und haltet vorher die Ofentür. Ich hab mal gesehen, was ein Drache macht, wenn man die Tür zu früh aufmacht. | Hinweis auf Schritt B |
| FI\_RAET\_MAX\_0110 | Max | Du kannst die Ofentür halten? | Reden: Modell 08/15, Option; nur W3\_FREUND\_0815; Schritt B |
| FI\_RAET\_HAU\_0120 | Modell 08/15 | Ich halte Türen seit Baujahr 2080. Diese hier ist warm. Ich halte sie trotzdem. Servus, Tür. | stellt sich an die Ofentür, Animation Ofentür halten; Schritt B gelöst |
| FI\_RAET\_PIX\_0130 | Pixel | Er hält eine Ofentür und grüßt sie dabei. Das ist der höflichste Roboter, den ich kenne. // Zugegeben, ich kenne nur zwei, und der andere wollte mich staubsaugen. | nur W3\_FREUND\_0815 |
| FI\_RAET\_MAX\_0140 | Max | Der Kochlöffel klemmt in der Ofentür, er klebt, und er hält. Ich nenne das eine Bindung. | Kochlöffel auf Ofentür; ohne W3\_FREUND\_0815; Schritt B gelöst |
| FI\_RAET\_PIX\_0150 | Pixel | Ein Kochlöffel hält den Weltuntergang auf. Moderwort hätte geweint. // Ich weine nicht. Ich bin nur nah dran, und das liegt am Dampf. | nach Kochlöffel in der Ofentür; ohne W3\_FREUND\_0815 |
| FI\_RAET\_MAX\_0160 | Max | Der Blechkopf hat die Tür im Griff. Der Löffel bleibt, wo er ist. | Kochlöffel auf Ofentür; mit W3\_FREUND\_0815, sobald 08/15 die Tür hält (F1b); davor Pixel mit FI\_HINT\_PIX\_0080 |
| FI\_RAET\_MAX\_0170 | Max | Unter dem Sessel glänzt was Rotes, immer wenn die Warnlampe blinkt. Wie eine Benachrichtigung, die keiner liest. | Ansehen: Ohrensessel; Schritt C |
| FI\_RAET\_MAX\_0175 | Max | Es glänzt immer noch rot im Blinklicht. Eine ungelesene Nachricht unter dem Sessel, und Opa hat die Mitteilungen aus. | Ansehen: Ohrensessel, zweites Mal; Schritt C |
| FI\_RAET\_MAX\_0180 | Max | Da. Die Fernbe… die Zündkapsel. Der Deckel ist offen. Die Zelle ist weg. | Benutzen: Ohrensessel; Fernbedienung ohne Zelle ins Inventar |
| FI\_RAET\_MAX\_0190 | Max | Da hinten glüht was. Ganz hinten an der Wand. Mein Arm ist zu kurz und der Sessel zu schwer. | Benutzen: Ohrensessel, zweites Mal |
| FI\_RAET\_PIX\_0200 | Pixel | Ich passe da drunter. Ich sage nicht gern, dass ich irgendwo drunterpasse, es klingt so nach Diät. // Wechsle zu mir. Und sieh bitte nicht hin, wenn ich krieche. | Hinweis auf Figurenwechsel |
| FI\_RAET\_PIX\_0210 | Pixel | Staub. Eine Socke. Ein Keks von 1998. Und eine glühende Zelle. // Ich nehme die Zelle. Den Keks merke ich mir für schlechte Zeiten. | als Pixel: Benutzen: Ohrensessel; Zelle in Pixels Maul |
| FI\_RAET\_MAX\_0220 | Max | Gib her. Nein, nicht ablecken. Gib her. | Pixel auf Max oder Figurenwechsel zurück; Zelle ins Inventar |
| FI\_RAET\_MAX\_0230 | Max | Zelle rein, Deckel zu. Zündkapsel. Mit Tasten. Oh nein, ich klinge schon wie Opa. | Kombinieren: Zelle mit Fernbedienung; Schritt C gelöst |
| FI\_RAET\_MAX\_0240 | Max | Eine ganz normale Fernbedienung: lauter, leiser, Programm, Stumm und oben eine rote Taste. Die rote ist bei allen gleich. | Ansehen: Zündkapsel im Inventar |
| FI\_RAET\_MAX\_0245 | Max | Die rote Taste ist ganz abgegriffen. Das ist bei jeder Fernbedienung so, weil jeder zuerst auf Rot drückt. | Ansehen: Zündkapsel im Inventar, zweites Mal |
| FI\_RAET\_OPA\_0250 | Opa | Du hast sie! Gib sie mir! Nein! Nicht auf das Werk richten! | als Max die Zündkapsel auf den Empfänger richtet; Schritt D |
| FI\_RAET\_NAR\_0260 | – | Max richtet die Zündkapsel auf den Empfänger. Vier Tasten leuchten. Der Spieler wählt. | Tastenauswahl: Lauter, Programm, Stumm, Rot |
| FI\_RAET\_OPA\_0270 | Opa | Nicht die rote Taste! | sobald der Zeiger über der roten Taste liegt |
| FI\_RAET\_MAX\_0280 | Max | Die rote Taste heißt Stopp, Opa. Auf jeder Fernbedienung der Welt. | drückt; nur wenn Schritt B gelöst; Schritt D gelöst, weiter mit Abschnitt 8 |
| FI\_RAET\_NAR\_0290 | – | Die Maschine wird lauter. Viel lauter. Die Nadel zittert. | Fehlversuch: Taste Lauter |
| FI\_RAET\_OPA\_0300 | Opa | Nicht lauter! Es hört doch schon! | Fehlversuch: Taste Lauter |
| FI\_RAET\_NAR\_0310 | – | Die Maschine zappt. // Im Fenster der Ofentür ist der Teig kurz ein Nachrichtensprecher, dann wieder Teig. | Fehlversuch: Taste Programm |
| FI\_RAET\_PIX\_0320 | Pixel | „Milchpreise steigen“, hat er gesagt, und „Großväter vergessen weiterhin Geburtstage“. // Das war eine sehr kurze Sendung. Aber eine sehr deutliche. | Fehlversuch: Taste Programm |
| FI\_RAET\_NAR\_0330 | – | Opa redet weiter, aber man hört nichts. Die Maschine brummt ungestört. | Fehlversuch: Taste Stumm |
| FI\_RAET\_PIX\_0340 | Pixel | Behalt diese Taste gut im Gedächtnis. Wir werden sie später noch brauchen, bei jedem einzelnen Vortrag. | Fehlversuch: Taste Stumm |
| FI\_RAET\_NAR\_0350 | – | Max drückt Stopp. Die Ofentür fliegt auf, ein Schwall brauner Teig klatscht Max ins Gesicht. // Die Tür fällt zu, die Maschine brummt weiter, die Nadel wandert zurück ins Rote. | Fehlversuch: Rote Taste vor Schritt B; Teig-Effekt |
| FI\_RAET\_MAX\_0360 | Max | Schokolade. Das ist Schokolade. Warum ist der Weltuntergang aus Schokolade. | wischt sich das Gesicht ab |
| FI\_RAET\_PIX\_0370 | Pixel | Erst die Tür halten, dann stoppen. In dieser Reihenfolge, genau wie bei Dosen: erst öffnen, dann fressen. // Und leck dir das nicht ab. Doch. Leck es ab. Berichte mir. | nach Fehlversuch Rote Taste vor Schritt B |
| FI\_RAET\_OPA\_0380 | Opa | Siehst du! Siehst du, was passiert, wenn man mein Werk nicht respektiert! | nach Fehlversuch Rote Taste vor Schritt B |
| FI\_RAET\_MAX\_0390 | Max | Der Zauberstab öffnet Türen, keine Maschinen. Und Zeldina lässt ihn sowieso nicht los. | Fehlversuch: Zeldina auf Maschine |
| FI\_RAET\_ZEL\_0400 | Zeldina | Ich hebele Riegel, keine Öfen. Für Öfen gibt es Fachleute. | Fehlversuch: Zeldina auf Ofentür |
| FI\_RAET\_HAU\_0410 | Modell 08/15 | Die Luke ist ordnungsgemäß verriegelt. Ich öffne nichts, was ordnungsgemäß ist. Servus. | Fehlversuch: Modell 08/15 auf Luke; nur W3\_FREUND\_0815 |
| FI\_RAET\_MAX\_0420 | Max | Der Löffel passt nicht in den Riegel. Er klebt bloß dran, und das hilft keinem. | Fehlversuch: Kochlöffel auf Luke |
| FI\_RAET\_PIX\_0430 | Pixel | Die Thunfischdose hält keine Ofentür. Sie hält mich bei Laune, und das ist ihre einzige Aufgabe. | Fehlversuch: Thunfischdose auf Ofentür |
| FI\_RAET\_OPA\_0440 | Opa | Die Zelle ist nichts ohne die Kapsel! Nichts! Strom ohne Auftrag! | Fehlversuch: Zelle allein auf Empfänger |
| FI\_RAET\_MAX\_0450 | Max | Ich ziele, ich drücke, nichts. Ich bin im Endkampf und brauche Batterien. Typisch. | Fehlversuch: Fernbedienung ohne Zelle auf Empfänger |
| FI\_RAET\_MAX\_0460 | Max | Opa die Zündkapsel geben? Er hat sie schon einmal fallen lassen. Und er hat sie schon einmal benutzt. Lieber nicht. | Fehlversuch: Zündkapsel auf Opa |
| FI\_RAET\_OPA\_0470 | Opa | Ja! Gib sie … nein. Nein, ich will sie gar nicht. Meine Hände zittern. Mach du. | nach Fehlversuch Zündkapsel auf Opa |

## 7b. Finale: Hinweise der Hilfe-Pfote (FI\_HINT)

Drei Stufen je Schritt nach dem Hinweissystem (Spielsysteme). Schritt 0 ist die Luke in Stufe 1, Schritte A bis D gehören zu Abschnitt 7. Pixel spricht hier normal, er steht neben Max. Datei game/daten/hinweise/finale.json: FI\_R01\_0 bis FI\_R01\_D. Der Bonus-Gag mit Omas Keksen (F2) hat drei eigene Stufen (0200 bis 0220); er ist gelöst, sobald Max die Tüte aus der Fundkiste nimmt oder sie schon aus Welt 3 mitbringt.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| FI\_HINT\_PIX\_0010 | Pixel | Dein Großvater brüllt, die Luke blinkt, und du stehst nur da. // Einer von euch dreien sollte etwas tun, und ich tippe nicht auf die Luke. | Schritt 0, Stufe 1 |
| FI\_HINT\_PIX\_0020 | Pixel | Die Luke. Sieh sie dir an, und dann fass sie an. Danach wissen wir wenigstens, was wir wissen. | Schritt 0, Stufe 2 |
| FI\_HINT\_PIX\_0030 | Pixel | Benutz die Luke. Sie geht nicht auf. Aber erst, wenn du es versucht hast, denkst du über Alternativen nach. So bist du. | Schritt 0, Stufe 3 |
| FI\_HINT\_PIX\_0040 | Pixel | Hier steht eine Prinzessin mit dem Zauberstab eines Dunklen Lords herum. // Im Fernsehen nennt man so etwas Besetzung. | Schritt A, Stufe 1 |
| FI\_HINT\_PIX\_0050 | Pixel | Zeldina hat dir gesagt, wofür sie den Stab benutzt. Türen. Vermieter. Hier gibt es eine Tür. | Schritt A, Stufe 2 |
| FI\_HINT\_PIX\_0060 | Pixel | Rede mit Zeldina und frag sie nach der Luke. Sie hebelt den Riegel auf. // Ich hätte es selbst getan, aber ich bin heute fürs Zusehen eingeteilt. | Schritt A, Stufe 3 |
| FI\_HINT\_PIX\_0070 | Pixel | Hinter dem kleinen Fenster wächst etwas. Wenn das Ding stehen bleibt, will das Etwas heraus. // Jemand sollte also die Tür halten. Ich nicht, ich bin für so etwas zu flauschig. | Schritt B, Stufe 1 |
| FI\_HINT\_PIX\_0080 | Pixel | Hier steht ein Roboter, der Türen hält, seit er gebaut wurde. Frag ihn. Höflich. Er ist Österreicher. | Schritt B, Stufe 2; nur W3\_FREUND\_0815 |
| FI\_HINT\_PIX\_0090 | Pixel | Kein Roboter da. Aber im Pflichtfach liegt etwas, das klemmt und klebt und sich noch nie beschwert hat. | Schritt B, Stufe 2; ohne W3\_FREUND\_0815 |
| FI\_HINT\_PIX\_0100 | Pixel | Rede mit Modell 08/15 und lass ihn die Ofentür halten. Er wird sie grüßen. Lass ihn. | Schritt B, Stufe 3; nur W3\_FREUND\_0815 |
| FI\_HINT\_PIX\_0110 | Pixel | Klemm den Kochlöffel in die Ofentür. Er hat einen Dunklen Lord überstanden, er übersteht Teig. | Schritt B, Stufe 3; ohne W3\_FREUND\_0815 |
| FI\_HINT\_PIX\_0120 | Pixel | Die Maschine hört nur auf das, was dein Opa in der Hand hatte. Hatte. Vergangenheit. Wo ist es jetzt? | Schritt C, Stufe 1 |
| FI\_HINT\_PIX\_0130 | Pixel | Unter Sesseln liegt alles, was Menschen fallen lassen. Sieh unter den Sessel. Dann wechsel zu mir, ich passe da drunter. | Schritt C, Stufe 2 |
| FI\_HINT\_PIX\_0140 | Pixel | Die Fernbedienung liegt unter dem Sessel, die Zelle ganz hinten. Du nimmst die Fernbedienung, ich hole die Zelle, du steckst sie rein. // Ich hasse es, wenn ich Arbeitsschritte aufzählen muss. | Schritt C, Stufe 3 |
| FI\_HINT\_PIX\_0150 | Pixel | Du hast eine Fernbedienung. Da vorne ist ein Empfänger. Du hast vier Welten lang nichts anderes gemacht als zielen und drücken. | Schritt D, Stufe 1 |
| FI\_HINT\_PIX\_0160 | Pixel | Dein Opa schreit bei einer Taste besonders laut. Menschen schreien immer bei der richtigen. | Schritt D, Stufe 2 |
| FI\_HINT\_PIX\_0170 | Pixel | Richte die Zündkapsel auf den Empfänger und drück die rote Taste. Stopp. | Schritt D, Stufe 3 |
| FI\_HINT\_PIX\_0180 | Pixel | Ich denke noch nach. Es sieht aus wie Starren, und es ist auch Starren. Aber mit Inhalt. | Wartezeile Finale, vor der nächsten Stufe |
| FI\_HINT\_PIX\_0190 | Pixel | Alles erledigt. Die Luke geht gleich auf. Ich würde mich jetzt hinsetzen, wenn ich du wäre. Ich bin nicht du. Ich sitze schon. | nichts offen, nach Schritt D |
| FI\_HINT\_PIX\_0200 | Pixel | Unten hat jemand Geburtstag. Das steht seit Wochen im Kalender. // Dein Großvater hat es trotzdem geschafft. Mit leeren Händen geht man da nicht hin. Sagt man. | Reserve, kommt nicht vor: verriet den Geburtstag vor Opas Geständnis (Prüffund 246); ID bleibt vergeben |
| FI\_HINT\_PIX\_0210 | Pixel | In der Fundkiste liegt Omas Kekstüte. Ich nenne das nicht Kekse. Ich habe daran gerochen. | Bonus Kekse, Stufe 1 bis 3 (eine Zeile für alle Stufen, Prüffund 246) |
| FI\_HINT\_PIX\_0220 | Pixel | Benutz die Fundkiste und nimm die Tüte mit. Den Rest erledigt der Geburtstag. Ich schaue dabei weg. | Reserve, kommt nicht vor: verriet den Geburtstag vor Opas Geständnis (Prüffund 246); ID bleibt vergeben |

## 8. Finale, Stufe 2: Die Auflösung (FI\_AUFL)

Szene. Die Maschine fährt herunter, die Nadel sinkt, Dampf zieht ab. Die Ofentür geht langsam auf (Modell 08/15 öffnet sie, oder der Kochlöffel fällt heraus). Es riecht nach Kuchen. Opa wird klein, Max wird ruhig, Pixel bekommt recht. Die vier Dinge fragt der Spieler selbst ab (`FI_AUFL_MAX_0110` bis `0170`): Ei, Korn und Zelle in beliebiger Reihenfolge, zuletzt die Fernbedienung. Danach öffnet sich die Luke, Oma steht darin. Varianten nach W3\_FREUND\_0815 und FI\_KEKSE\_DABEI.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| FI\_AUFL\_NAR\_0010 | – | Die Maschine seufzt. // Die Lampen gehen eine nach der anderen aus, die Nadel fällt ins Grüne, der Riegel klackt zurück. // Stille. | Maschine stoppt, Jingle Rätsel gelöst |
| FI\_AUFL\_HAU\_0020 | Modell 08/15 | Druck normal. Ich lasse jetzt los. Servus, Tür. Es war mir eine Ehre. | öffnet die Ofentür vorsichtig; nur W3\_FREUND\_0815 |
| FI\_AUFL\_NAR\_0030 | – | Der Kochlöffel fällt aus der Tür und bleibt am Boden kleben. Die Tür schwingt auf. | ohne W3\_FREUND\_0815 |
| FI\_AUFL\_NAR\_0040 | – | Aus der Maschine quillt Duft. Warm, süß, braun. | Dampf-Effekt, warmes Licht |
| FI\_AUFL\_MAX\_0050 | Max | Das riecht nach … | hält inne |
| FI\_AUFL\_PIX\_0060 | Pixel | Sag es. |  |
| FI\_AUFL\_MAX\_0070 | Max | Kuchen. Das riecht nach Kuchen. |  |
| FI\_AUFL\_PIX\_0080 | Pixel | Bäckerei. Ich habe es gesagt, nach Welt 2, laut und deutlich, mit Niesen. // Aber niemand hört dem Kater zu. Niemand hört jemals dem Kater zu. |  |
| FI\_AUFL\_MAX\_0090 | Max | Opa. Was ist das für eine Maschine. | sehr ruhig |
| FI\_AUFL\_OPA\_0100 | Opa | Ein … Backofen. Ein selbstgebauter. Mit Dampfdruck und Rührwerk. Modell Konrad. | ganz klein, Goggles rutschen |
| FI\_AUFL\_MAX\_0110 | Max | Das Drachenei. | Spieler wählt; Ei, Korn und Zelle in freier Reihenfolge |
| FI\_AUFL\_OPA\_0120 | Opa | Ein Ei. Freiland. |  |
| FI\_AUFL\_MAX\_0130 | Max | Das Pharaonenkorn. | Spieler wählt; freie Reihenfolge |
| FI\_AUFL\_OPA\_0140 | Opa | Mehl. Type 405. Fein wie Staub. Das war wichtig, das mit dem Staub. |  |
| FI\_AUFL\_MAX\_0150 | Max | Die Ewige Energiezelle. | Spieler wählt; freie Reihenfolge |
| FI\_AUFL\_OPA\_0160 | Opa | Eine Batterie. AA. Für die Fernbedienung. Sie hält ewig, wenn man sie nicht benutzt. |  |
| FI\_AUFL\_MAX\_0170 | Max | Und die Goldene Fernbedienung ist einfach die vom Wohnzimmertisch. | Spieler wählt; erst nach den drei anderen |
| FI\_AUFL\_OPA\_0180 | Opa | Die ich seit Wochen suche. Ja. Ohne die geht der Ofen nicht an. |  |
| FI\_AUFL\_NAR\_0190 | – | Niemand sagt etwas. Zeldina sieht die Decke an, als prüfe sie Feuchtigkeit. | Pause |
| FI\_AUFL\_MAX\_0200 | Max | Ich war in vier Welten. Ich habe einen Troll ins Fußbad gestellt, einen Pharao zu einer Entscheidung gebracht … // eine KI in den Wahnsinn geredet und einen Fernsehchef vom Sofa geholt. // Für einen Einkaufszettel. |  |
| FI\_AUFL\_OPA\_0210 | Opa | Für einen Kuchen, Max. Das ist etwas ganz anderes. |  |
| FI\_AUFL\_MAX\_0220 | Max | Und die Fernbedienung? Du hast mich heute Nachmittag gefragt, ob ich sie gesehen hab. |  |
| FI\_AUFL\_OPA\_0230 | Opa | Ich war schon mal drin. Im Zapp-O-Mat. Einmal. Zum Testen. Durch alle Kanäle. // Auf Kanal 999 ist sie mir aus der Tasche gefallen, direkt in Zappmanns Studio. // Und ich wollte nicht zugeben, wo sie liegt. Vor dem Kater schon gar nicht. | sieht Pixel nicht an |
| FI\_AUFL\_PIX\_0240 | Pixel | Ich hab's gewusst. Seit Kanal 42. // Das Hologramm. „Hilf mir, Max.“ Wer hinterlässt eine Notfall-Nachricht in einer Welt, in der er angeblich nie war? |  |
| FI\_AUFL\_MAX\_0250 | Max | Und was er backt, wolltest du mir im Comic-Kanal sagen. Dann kam der Amboss. |  |
| FI\_AUFL\_PIX\_0260 | Pixel | Das zählt als Zensur. Ich habe bereits eine Beschwerde im Kopf, und sie ist ausgesprochen scharf formuliert. |  |
| FI\_AUFL\_MAX\_0270 | Max | Und Zappmann? Du kennst ihn. Lange Geschichte, hast du geblinkt. Ich hab Zeit. |  |
| FI\_AUFL\_OPA\_0280 | Opa | 1977. „Zappis Puppenstube.“ Ich war der Bastel-Onkel. Jeden Samstag. // In der letzten Folge habe ich live einen Backofen vorgeführt. Er ist explodiert. Live. Mit Teig. Auf Zappi. | leise, dann mit einem Rest Stolz |
| FI\_AUFL\_OPA\_0290 | Opa | Danach wollte ihn keiner mehr vor einer Kamera sehen. Da hat er sich eben einen eigenen Sender gebaut. // Und ich backe seitdem nur noch heimlich. Auf dem Dachboden. Mit Verriegelung. |  |
| FI\_AUFL\_MAX\_0295 | Max | Opa. Zappi sagt, 1977 ist verziehen. | nach 0290, leise |
| FI\_AUFL\_MAX\_0300 | Max | Deshalb die Reiseposter. Deshalb die Kiste mit den Fernbedienungen. Und deshalb „Vorheizen“. |  |
| FI\_AUFL\_PIX\_0310 | Pixel | Deshalb „Prospekte“. Mein Stapel war richtig. Mein Stapel ist immer richtig, und heute Nacht schlafe ich darauf. |  |
| FI\_AUFL\_MAX\_0320 | Max | Und wofür der Kuchen? Wofür der ganze Weltuntergang? | zeigt auf den Kalender |
| FI\_AUFL\_OPA\_0330 | Opa | Der rote Kreis. Heute. Omas Geburtstag. // Ich habe ihn vergessen. Bis gestern Abend. Und einkaufen … die Schlange an der Kasse, die Parkplätze, die Leute. // Ich hatte einen Fernseher, der in Welten führt. Also. |  |
| FI\_AUFL\_MAX\_0340 | Max | Du warst zu faul zum Einkaufen. |  |
| FI\_AUFL\_OPA\_0350 | Opa | Ich war effizient. |  |
| FI\_AUFL\_MAX\_0360 | Max | Du hast mich in vier Welten geschickt, weil du nicht zum Supermarkt wolltest. |  |
| FI\_AUFL\_OPA\_0370 | Opa | Wenn sie es merkt, geht die Welt unter. Meine jedenfalls. Das war nie gelogen, Max. Nichts davon war gelogen. Nur … groß gesagt. |  |
| FI\_AUFL\_MAX\_0372 | Max | Opa. Du hättest mich auch einfach fragen können, ob ich für dich einkaufen geh. |  |
| FI\_AUFL\_OPA\_0374 | Opa | Hätte ich. Und was hättest du gesagt? | sieht ihn lange an |
| FI\_AUFL\_MAX\_0376 | Max | … Nein. Wahrscheinlich nicht. | nach einer Pause |
| FI\_AUFL\_PIX\_0380 | Pixel | Es riecht nach Kuchen und nach Reue. // Reue riecht bei Menschen nach nassem Hund. Ich gehe ans Fenster. |  |
| FI\_AUFL\_NAR\_0390 | – | Die Luke geht auf. Oma steht in der Öffnung, Handtasche am Arm, und sieht: // Rauch, einen Kuchen, eine Prinzessin, einen Kater, ihren Mann. | Oma betritt den Dachboden; mit W3\_FREUND\_0815 zusätzlich der Roboter |
| FI\_AUFL\_OMA\_0400 | Oma | Konrad. | nur das |
| FI\_AUFL\_OPA\_0410 | Opa | Hildegard. Du bist früh. | Hildegard: festgelegt am 9. November 2026 |
| FI\_AUFL\_OMA\_0420 | Oma | Die Bahn war pünktlich. Es gibt also doch noch Wunder. | mustert Zeldina |
| FI\_AUFL\_OMA\_0430 | Oma | Du bist also die Neue. | zu Zeldina |
| FI\_AUFL\_ZEL\_0440 | Zeldina | Ich suche nur eine Wohnung. |  |
| FI\_AUFL\_OMA\_0450 | Oma | Der Dachboden wäre frei. | sieht Opa an |
| FI\_AUFL\_OMA\_0460 | Oma | Und Sie sind? | zu Modell 08/15; nur W3\_FREUND\_0815 |
| FI\_AUFL\_HAU\_0470 | Modell 08/15 | Hausmeister, gnä' Frau. Modell 08/15. Servus. | verbeugt sich; nur W3\_FREUND\_0815 |
| FI\_AUFL\_OMA\_0480 | Oma | Endlich mal einer, der putzt. | nur W3\_FREUND\_0815 |
| FI\_AUFL\_OMA\_0490 | Oma | Max. Du stehst so gerade. Was ist denn mit dir passiert? | zu Max |
| FI\_AUFL\_MAX\_0500 | Max | Lange Geschichte, Oma. Ungefähr vier Staffeln. |  |
| FI\_AUFL\_MAX\_0510 | Max | Oma. Die sind … von einer alten Dame, die alles vorher weiß. Alles Gute zum Geburtstag. | automatisch nach 0500, nur FI\_KEKSE\_DABEI (Tüte im Inventar): Max überreicht die Tüte |
| FI\_AUFL\_NAR\_0520 | – | Oma nimmt einen Hundekuchen, beißt ab, kaut. Pixel macht sein entsetztes Gesicht. | nur FI\_KEKSE\_DABEI; Mimik Pixel entsetzt |
| FI\_AUFL\_OMA\_0530 | Oma | Knusprig. Schmeckt nach Hundekuchen. Wie von Mutti. | nur FI\_KEKSE\_DABEI |
| FI\_AUFL\_PIX\_0540 | Pixel | Ich werde das nie verwinden. Ich habe es schon einmal gesagt, und jetzt gilt es doppelt. // Sie hat es gegessen. Freiwillig. Mit Genuss. | nur FI\_KEKSE\_DABEI |
| FI\_AUFL\_OMA\_0550 | Oma | Gut. Der Kuchen kommt runter. Alle kommen runter. Auch die mit dem Stab und der mit dem Blech. // Ich habe Geburtstag, und ich feiere ihn nicht auf einem Dachboden. | geht die Treppe hinunter; Übergang Wohnzimmer; nur W3\_FREUND\_0815 |
| FI\_AUFL\_OMA\_0555 | Oma | Gut. Der Kuchen kommt runter. Alle kommen runter. Auch die mit dem Stab und der mit dem Fell. // Ich habe Geburtstag, und ich feiere ihn nicht auf einem Dachboden. | geht die Treppe hinunter; Übergang Wohnzimmer; ohne W3\_FREUND\_0815 |
| FI\_AUFL\_PIX\_0560 | Pixel | Sie hat nicht ein einziges Mal die Stimme erhoben. Das ist Macht, junger Mann, echte Macht. // Ich werde sie studieren. Aus sicherer Entfernung, vom Schrank aus. | hinterher |

## 9. Finale: Wohnzimmer, Geburtstag (FI\_WOHN)

Szene mit kurzer freier Phase. Wohnzimmer, Variante Geburtstag: Girlande, Luftballons, der Kuchen auf dem Couchtisch, Opa hat den Zapp-O-Mat auf dem Rolltisch mit heruntergeschoben („Fernsehen zum Geburtstag, Tradition“). Zeldina und, mit W3\_FREUND\_0815, der Roboter sitzen mit am Tisch. Nach dem Anschneiden darf der Spieler kurz alles ansehen; die Mutter kommt, sobald Max mit Oma oder Opa gesprochen hat oder nach 60 Sekunden.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| FI\_WOHN\_NAR\_0010 | – | Der Kuchen steht auf dem Couchtisch. // Er ist schief, dampft und sieht großartig aus. Oma schneidet an. | Kuchen auf dem Couchtisch, Kerzen |
| FI\_WOHN\_OMA\_0020 | Oma | Er ist aufgegangen. Das muss man dir lassen, Konrad. Er ist aufgegangen. | probiert |
| FI\_WOHN\_OPA\_0030 | Opa | Zwölf Minuten bei Dampfdruck, Rührwerk auf Stufe … | setzt an |
| FI\_WOHN\_OMA\_0040 | Oma | Kuchen ohne Milch? Konrad. | stutzt, legt die Gabel hin |
| FI\_WOHN\_OPA\_0050 | Opa | Milch war … Milch war auf keinem Kanal. | ganz leise |
| FI\_WOHN\_PIX\_0060 | Pixel | Milch war auf jedem Kanal. Fünf Sekunden lang, dreimal, mit Kuh. // Ich war der Einzige in diesem Haus, der hingesehen hat. Ich erwarte keine Entschuldigung. Doch, eigentlich schon. |  |
| FI\_WOHN\_MAX\_0070 | Max | Der Kuchen. Schief, braun und warm. Das war also der Endgegner, und Oma hat ihn eben besiegt. | Ansehen: Kuchen |
| FI\_WOHN\_MAX\_0075 | Max | Der Kuchen dampft noch. Er hat vier Welten, einen Drachen und einen Endkampf hinter sich. Er sieht dafür sehr entspannt aus. | Ansehen: Kuchen, zweites Mal |
| FI\_WOHN\_MAX\_0080 | Max | Eine Girlande. Opa hat sie aufgehängt, während ich in der Antike war, mit Reißzwecken, direkt in Omas Tapete. | Ansehen: Girlande |
| FI\_WOHN\_MAX\_0085 | Max | Die Girlande hängt schief. Opa sagt, das ist Absicht. Oma sagt, das ist Opa. Beide haben recht. | Ansehen: Girlande, zweites Mal |
| FI\_WOHN\_MAX\_0090 | Max | Kleine Geschenke. Eins davon ist eine Fernbedienungshülle. Opa lernt dazu, nur eben langsam. | Ansehen: Geschenke |
| FI\_WOHN\_MAX\_0095 | Max | Ein Geschenk ist in Zeitung eingewickelt, genauer gesagt in die Programmzeitschrift. Ich erkenne Opas Eselsohren. | Ansehen: Geschenke, zweites Mal |
| FI\_WOHN\_MAX\_0100 | Max | Bis auf das Tortenfoto guckt Oma auf jedem Bild, als hätte jemand ihren Geburtstag vergessen. Jetzt weiß ich endlich, warum. | Ansehen: Familienfoto |
| FI\_WOHN\_MAX\_0105 | Max | Daneben ist noch ein Haken frei, für das zweite Foto, auf dem Oma lacht. Opa sucht gerade die Kamera. | Ansehen: Familienfoto, zweites Mal |
| FI\_WOHN\_MAX\_0110 | Max | Das Sofa sieht kleiner aus als heute Mittag. Oder ich bin größer geworden. Beides eher unwahrscheinlich. | Ansehen: Sofa |
| FI\_WOHN\_PIX\_0115 | Pixel | Das Sofa. Mein Revier. Ich habe es euch Menschen ein paar Welten lang überlassen, aus reiner Großzügigkeit. // Die Leihfrist ist jetzt abgelaufen. | Ansehen: Sofa, zweites Mal |
| FI\_WOHN\_MAX\_0120 | Max | Der Zapp-O-Mat steht jetzt im Wohnzimmer. Opa sagt, Fernsehen zum Geburtstag sei Tradition. Oma sagt nichts. Das ist schlimmer. | Ansehen: Zapp-O-Mat |
| FI\_WOHN\_MAX\_0125 | Max | Der Zapp-O-Mat zeigt ein buntes Streifenbild, und Flimmer winkt aus der Ecke. Ich wink zurück. Keiner hier versteht, warum. | Ansehen: Zapp-O-Mat, zweites Mal |
| FI\_WOHN\_MAX\_0130 | Max | Hier lag die Fernbedienung, und jetzt liegt sie wieder da. Der Staubrand passt ganz genau. | Ansehen: Fernbedienung auf dem Couchtisch |
| FI\_WOHN\_MAX\_0135 | Max | Ich hab die Fernbedienung genau in ihren Staubrand gelegt. Passt perfekt. Das Sofa seufzt. Ich auch. | Ansehen: Fernbedienung auf dem Couchtisch, zweites Mal |
| FI\_WOHN\_PIX\_0140 | Pixel | Zeldina prüft die Tapete auf Schimmel und fragt deine Großmutter nach der Kaltmiete. // Und deine Großmutter antwortet ihr. Mit Zahlen. Ich habe ein wenig Angst. | Ansehen: Zeldina |
| FI\_WOHN\_PIX\_0145 | Pixel | Sie hat gefragt, ob das Schloss renoviert ist, und deine Großmutter hat Ja gesagt. // Ich glaube, sie meinte das Bad. Und ich glaube, das wird niemand je aufklären. | Ansehen: Zeldina, zweites Mal |
| FI\_WOHN\_MAX\_0150 | Max | Der Hausmeister spült, und zwar unaufgefordert. Oma sieht ihm dabei zu wie einem Sonnenuntergang. | Ansehen: Modell 08/15; nur W3\_FREUND\_0815 |
| FI\_WOHN\_MAX\_0155 | Max | Er trocknet jede Tasse einzeln und sagt bei jeder „Servus“. Oma hat ihm eine Schürze geschenkt. Er weint Öl. | Ansehen: Modell 08/15, zweites Mal; nur W3\_FREUND\_0815 |
| FI\_WOHN\_MAX\_0160 | Max | Seite 3. Ein Ei, weich. Irgendwas aus Mehl. Batterien. Milch. // Pixel. Deine Einkaufsliste ist Opas Einkaufsliste. | Ansehen: Notizbuch |
| FI\_WOHN\_MAX\_0165 | Max | Ganz unten auf Seite 3 steht noch: „Nächstes Jahr: Sofa für zwei.“ In Pixels Pfotenschrift. | Ansehen: Notizbuch, zweites Mal |
| FI\_WOHN\_PIX\_0170 | Pixel | Ich war die ganze Zeit der Einzige mit einem Plan. Das darfst du gern weitererzählen. // Lachs stand allerdings nicht drauf, und das verzeihe ich dem Universum nie. |  |
| FI\_WOHN\_MAX\_0180 | Max | Oma, wusstest du, dass Opa im Fernsehen war? | Reden: Oma, Option |
| FI\_WOHN\_OMA\_0190 | Oma | Ich habe ihn dort kennengelernt. Ich saß in der ersten Reihe, als der Ofen explodierte. // Der Teig hat mich getroffen. Ich dachte: Den nehme ich. | ohne eine Miene zu verziehen; mit 0180 auch direkt nach Opas 0210, wenn Max zuerst mit Opa spricht (Prüffund 429) |
| FI\_WOHN\_PIX\_0420 | Pixel | Romantisch. Mit Teig. Ich muss mich kurz setzen. |  |
| FI\_WOHN\_OMA\_0430 | Oma | Er hat sich entschuldigt. Mit einem Kuchen. Seitdem backt er mir jedes Jahr einen. Meistens explodiert keiner. |  |
| FI\_WOHN\_MAX\_0200 | Max | Opa, und das Passwort? | Reden: Opa, Option |
| FI\_WOHN\_OPA\_0210 | Opa | Gleich. Ich hab's aufgeschrieben. Es liegt irgendwo, wo ich jeden Tag hinsehe. | klopft seine Taschen ab |
| FI\_WOHN\_NAR\_0220 | – | Die Tür geht auf. Max' Mutter kommt herein, Jacke noch an, Schlüssel in der Hand. // Sie sieht einen Roboter beim Spülen, eine Prinzessin mit Kuchen, einen Kater auf dem Schrank. // Sie atmet einmal durch. | Mutter betritt das Wohnzimmer; nur W3\_FREUND\_0815 |
| FI\_WOHN\_NAR\_0225 | – | Die Tür geht auf. Max' Mutter kommt herein, Jacke noch an, Schlüssel in der Hand. // Sie sieht eine Prinzessin mit Kuchen, einen Kater auf dem Schrank und Geschirr, das niemand spült. // Sie atmet einmal durch. | Mutter betritt das Wohnzimmer; ohne W3\_FREUND\_0815 |
| FI\_WOHN\_MUT\_0230 | Mutter | Guten Abend. Alles Gute, Mama. | küsst Oma auf die Wange, sieht sich nicht weiter um |
| FI\_WOHN\_MUT\_0240 | Mutter | Ich frage nicht. Ich hatte Spätschicht. Ich frage morgen, und dann ausführlich. | zu Max |
| FI\_WOHN\_NAR\_0250 | – | Sie hebt einen zerknitterten Zettel vom Couchtisch auf, direkt neben der Fernbedienung. | Zettel als Sprite, keine Nahansicht; die Mutter liest vor |
| FI\_WOHN\_MUT\_0260 | Mutter | Papa, das ist deine Einkaufsliste. Du hast nichts davon gekauft, oder? | Animation Liste lesen |
| FI\_WOHN\_MUT\_0270 | Mutter | Eier. Mehl. Batterien. Fernbedienung finden. // Und Milch. Wo ist die Milch? | liest vor |
| FI\_WOHN\_NAR\_0280 | – | Stille. Pixel peilt vom Schrank aus das Sofa an. Den Sprung hat er tausendmal gemacht. // Opa zieht einen zweiten Zettel aus der Strickjacke und hält ihn Max hin. // Darauf steht etwas mit vielen Zeichen. | Opa hält das WLAN-Passwort hin |
| FI\_WOHN\_OPA\_0290 | Opa | Das Passwort. Ehrenwort eines Wissenschaftlers. Hier. | leise |
| FI\_WOHN\_NAR\_0300 | – | Max sieht den Zettel an. Dann steht er auf. Er nimmt ihn nicht. | Max steht auf, aufrechte Pose |
| FI\_WOHN\_MAX\_0310 | Max | Ich hol sie. | ohne Murren, zum ersten Mal |
| FI\_WOHN\_NAR\_0320 | – | Pixel verfehlt das Sofa und fällt vor Schreck vom Schrank auf den Teppich. | Pixel fällt |
| FI\_WOHN\_PIX\_0330 | Pixel | Er hat … Er hat gesagt … // Hat das jemand aufgenommen? Opa! Lief die Kamera? Irgendeine Kamera? | vom Boden |
| FI\_WOHN\_OPA\_0340 | Opa | Max. Das Passwort. Du hast es ja gar nicht genommen. | hält den Zettel noch in der Luft |
| FI\_WOHN\_MAX\_0350 | Max | Später. Erst die Milch. Man macht eine Quest fertig, bevor man die nächste anfängt. | zieht die Jacke an |
| FI\_WOHN\_OMA\_0360 | Oma | Der Junge ist in Ordnung. Du nicht, Konrad. Aber der Junge. |  |
| FI\_WOHN\_ZEL\_0370 | Zeldina | Soll ich mitkommen? Ich kenne mich mit Suchen aus, ich suche seit Jahren eine Wohnung. | halb aufgestanden |
| FI\_WOHN\_MAX\_0380 | Max | Nein, danke. Das ist eine Quest für eine Person. Bleib ruhig, Oma hat bestimmt noch Fragen zur Kaltmiete. |  |
| FI\_WOHN\_HAU\_0390 | Modell 08/15 | Ich komme wieder. Mit dem Geschirrtuch. | aus der Küche; nur W3\_FREUND\_0815 |
| FI\_WOHN\_MAX\_0400 | Max | Ich geh dann mal. Und niemand sagt jetzt was. | an der Tür, zum Spieler gewandt |
| FI\_WOHN\_PIX\_0410 | Pixel | Ich sage etwas. Ich sage es nur später, wenn ich wieder sitzen kann. | vom Teppich |

## 9b. Inventar ansehen (FI\_INV)

Rechtsklick auf einen Gegenstand in der Inventarleiste. Erstes Mal die erste Zeile, zweites Mal die Zweitzeile, danach der Wiederholungs-Pool (siehe `05-spielsysteme.md`). Gegenstände, die hier fehlen, haben ihre Ansehen-Zeile schon in ihrem Abschnitt oder im Abschnitt, aus dem sie mitreisen.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| FI\_INV\_MAX\_0010 | Max | Das Drachenei. Warm, schwer, mit Schuppenmuster. Opa sagt, es muss ganz bleiben. Ich trag es wie ein rohes Ei. Was es ist. | Ansehen: Drachenei, drachenei; Reserve, kommt nicht vor: Opa nimmt Ei und Sack schon in der Ankunftsszene; ID bleibt vergeben |
| FI\_INV\_PIX\_0015 | Pixel | Ein Ei. Drei Minuten, weich, mit Salz. Ich sage das nicht als Drohung. Ich sage das als Vision. | Ansehen: Drachenei, drachenei, zweites Mal; Reserve, kommt nicht vor: Opa nimmt Ei und Sack schon in der Ankunftsszene; ID bleibt vergeben |
| FI\_INV\_MAX\_0020 | Max | Ein Ei. Einfach ein Ei. Ich hab eine Welt dafür gerettet. Es guckt mich an, als wäre das normal. | Ansehen: Drachenei, ei; Reserve, kommt nicht vor: Opa nimmt Ei und Sack schon in der Ankunftsszene; ID bleibt vergeben |
| FI\_INV\_MAX\_0025 | Max | Größe M, Freilandhaltung, Drache. Steht so nicht drauf. Sollte es aber. | Ansehen: Drachenei, ei, zweites Mal; Reserve, kommt nicht vor: Opa nimmt Ei und Sack schon in der Ankunftsszene; ID bleibt vergeben |
| FI\_INV\_MAX\_0030 | Max | Der goldene Sack mit Pharaonenkorn. Mit Siegel. Er knistert vornehm, wenn ich ihn bewege. | Ansehen: Goldener Sack Pharaonenkorn, goldener_sack; Reserve, kommt nicht vor: Opa nimmt Ei und Sack schon in der Ankunftsszene; ID bleibt vergeben |
| FI\_INV\_MAX\_0035 | Max | Ein ganzer Pharao konnte sich nicht entscheiden, aber beim Korn war er sich sicher. Ich hab Respekt vor diesem Sack. | Ansehen: Goldener Sack Pharaonenkorn, goldener_sack, zweites Mal; Reserve, kommt nicht vor: Opa nimmt Ei und Sack schon in der Ankunftsszene; ID bleibt vergeben |
| FI\_INV\_MAX\_0040 | Max | Ein Sack Mehl. Gold war nur die Verpackung. Opa nennt das Marketing. | Ansehen: Goldener Sack Pharaonenkorn, mehlsack; Reserve, kommt nicht vor: Opa nimmt Ei und Sack schon in der Ankunftsszene; ID bleibt vergeben |
| FI\_INV\_PIX\_0045 | Pixel | Mehl. Daraus macht man Dinge mit Kruste. Ich habe es dir in Ägypten gesagt. Ich sage es nicht noch mal. Doch, gerade eben. | Ansehen: Goldener Sack Pharaonenkorn, mehlsack, zweites Mal; Reserve, kommt nicht vor: Opa nimmt Ei und Sack schon in der Ankunftsszene; ID bleibt vergeben |
| FI\_INV\_MAX\_0050 | Max | Die Ewige Energiezelle. Sie summt ganz leise. Wenn ich sie ans Ohr halte, höre ich die Zukunft. Sie klingt nach Regen. | Ansehen: Ewige Energiezelle, ewig |
| FI\_INV\_MAX\_0055 | Max | Sie leuchtet im Dunkeln der Tasche. Meine Tasche hat jetzt Stimmungslicht. | Ansehen: Ewige Energiezelle, ewig, zweites Mal |
| FI\_INV\_MAX\_0060 | Max | Eine Batterie. Eine sehr, sehr gute Batterie. Ich hab eine KI dafür abgeschaltet, die Fernbedienung soll sich mal freuen. | Ansehen: Ewige Energiezelle, batterie |
| FI\_INV\_MAX\_0065 | Max | Auf der Seite steht „ewig“. Ich glaub's. Diese Batterie überlebt uns alle. Und die Fernbedienung auch. | Ansehen: Ewige Energiezelle, batterie, zweites Mal |
| FI\_INV\_MAX\_0070 | Max | Die Goldene Fernbedienung, ohne Zelle. Grau und leicht, als hätte sie gerade gemerkt, dass sie aus Plastik ist. | Ansehen: Goldene Fernbedienung, grau_ohne_zelle |
| FI\_INV\_MAX\_0075 | Max | Hinten ist das Batteriefach offen und leer. Es wartet, ungefähr so, wie ich freitags auf den Schulschluss warte. | Ansehen: Goldene Fernbedienung, grau_ohne_zelle, zweites Mal |

## 10. Abspann-Szene und Abspann (FI\_ABSP, FI\_SUPM)

Szene. Auf dem Weg zur Tür kommt Max am Zapp-O-Mat vorbei und dreht aus Gewohnheit am Knopf. Dann der Supermarkt-Eingang am späten Abend mit zwei Ansehen-Zeilen und dem letzten Schritt durch die Tür. Danach der Abspann: fünf Geburtstagsfotos mit Bildunterschriften, während Troll Waldemar seine Musical-Nummer singt (Text ist Entwurf; laut `04-audio.md` schreibt der Autor den endgültigen Text). Nach dem Abspann ein letzter Satz von Pixel. Foto 4 hat zwei Fassungen nach dem Goblin-Weg.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| FI\_ABSP\_NAR\_0010 | – | Max geht am Zapp-O-Mat vorbei. Seine Hand findet den Drehknopf von selbst. Klick. | Max am Zapp-O-Mat im Wohnzimmer |
| FI\_ABSP\_TOA\_0020 | Toadi | Tut mir leid, Max, aber deine Milch ist in einem anderen Supermarkt. | auf dem Bildschirm, Pilzhut schief |
| FI\_ABSP\_MAX\_0030 | Max | Natürlich ist sie das. | schaltet aus, geht |
| FI\_ABSP\_PIX\_0040 | Pixel | Das ist ein Cliffhanger. Ich hasse Cliffhanger, junger Mann. // Ich hasse sie fast so sehr wie Zeitreisen, und das will etwas heißen. | vom Teppich, zum Spieler |
| FI\_SUPM\_NAR\_0050 | – | Schnitt. Supermarkt-Eingang am späten Abend. // Max steht vor der Glastür, Hände nicht in der Tasche. | Hintergrund Supermarkt |
| FI\_SUPM\_MAX\_0060 | Max | Ein Zeichen. Ein ziemlich deutliches Zeichen sogar. | Ansehen: Aufsteller mit Milch-Sonderangebot |
| FI\_SUPM\_MAX\_0065 | Max | „Nur heute.“ Ich wusste, dass das kommt. Es steht seit vier Welten in den Sternen. Und auf dem Aufsteller. | Ansehen: Aufsteller mit Milch-Sonderangebot, zweites Mal |
| FI\_SUPM\_MAX\_0070 | Max | Die letzte Quest. Ganz ohne Drachen. | Ansehen: Milchregal durch die Tür |
| FI\_SUPM\_MAX\_0075 | Max | Die Milch steht ganz hinten. Natürlich. Jeder Laden ist ein Dungeon, und die Milch ist der Schatz im letzten Raum. | Ansehen: Milchregal durch die Tür, zweites Mal |
| FI\_SUPM\_MAX\_0080 | Max | Kein Rauschen, kein Kanal, nur eine Tür, die von selbst aufgeht. // Zum ersten Mal heute will niemand was von mir. | Benutzen: Automatische Tür |
| FI\_SUPM\_NAR\_0090 | – | Die Tür gleitet auf. Max geht hinein. // Das Licht aus dem Laden fällt auf den Gehweg. Schwarzblende. | Ende, Titelthema setzt ein, Jingle Welt geschafft |
| FI\_ABSP\_NAR\_0100 | – | Foto 1: Alle um den Couchtisch, der Kuchen angeschnitten, Oma mit Gabel, Opa mit Mehl im Haar. Im Zapp-O-Mat winken Kalle und Flimmer. Unterschrift: „Der Kuchen war keine Lüge.“ | Abspann-Foto 1 |
| FI\_ABSP\_NAR\_0110 | – | Foto 2: Zeldina misst mit Moderworts Zauberstab die Wohnzimmerwand aus. // Oma hält das andere Ende. Unterschrift: „Der Dachboden wäre frei.“ | Abspann-Foto 2 |
| FI\_ABSP\_NAR\_0120 | – | Foto 3: Archimedes in Opas Badewanne, Ramses zwischen zwei Kuchenstücken, unentschlossen. // Hermes kommt zur Tür herein, zu spät. Unterschrift: „Heureka. Schon wieder.“ | Abspann-Foto 3 |
| FI\_ABSP\_NAR\_0130 | – | Foto 4: Die Goblins singen im Treppenhaus, Schilder mit Silben in der Hand, Opa dirigiert mit dem Kochlöffel. Unterschrift: „Knuddel-Puddi, hau den Teig.“ | Abspann-Foto 4; nur Goblin-Weg A |
| FI\_ABSP\_NAR\_0140 | – | Foto 4: Grimmzahn mit Schlüsselbund inspiziert Opas Backofen. // Er beschwert sich bei Modell 08/15. // Unterschrift: „Hausmeister unter sich.“ | Abspann-Foto 4; nur Goblin-Weg B, mit W3\_FREUND\_0815 |
| FI\_ABSP\_NAR\_0145 | – | Foto 4: Grimmzahn mit Schlüsselbund inspiziert Opas Backofen. // Er beschwert sich bei Pixel. Pixel beschwert sich zurück. // Unterschrift: „Hausmeister unter sich.“ | Abspann-Foto 4; nur Goblin-Weg B, ohne W3\_FREUND\_0815 |
| FI\_ABSP\_NAR\_0150 | – | Foto 5: Max' leerer Platz auf dem Sofa. // Pixel liegt darauf, ein Auge offen, und sieht zur Tür. Unterschrift: „Er holt sie.“ | Abspann-Foto 5 |
| FI\_ABSP\_WAL\_0160 | Waldemar | Ich stand so lang unter der Brücke, hab Regeln gezählt und Ziegen gezählt … // Doch heute, ihr Leute, heut hab ich gewählt: Ich singe! Und niemand fällt ins Wasser! | Musical-Nummer, Strophe (Entwurf); Untertitel |
| FI\_ABSP\_WAL\_0170 | Waldemar | Ein Ei und ein Mehl und ein Knopf und ein Licht, // vier Welten, ein Kuchen, und Milch gab es nicht! | Refrain (Entwurf) |
| FI\_ABSP\_WAL\_0180 | Waldemar | Regel vierzehn b: Was man leiht, gibt man wieder. // Regel eins, ganz neu: Man singt seine Lieder! | zweite Strophe (Entwurf), Tonartwechsel |
| FI\_ABSP\_WAL\_0190 | Waldemar | Und wer heute noch sitzt, der steht morgen auf … // … und hooolt sieeee! | Schlusston, lang; im Hintergrund gehen die Niesrosen in Opas Blumenkasten auf |
| FI\_ABSP\_PIX\_0200 | Pixel | Er hat die Milch geholt. Freiwillig. Ohne Passwort. // Ich brauche einen Moment. Oder eine Dose. Am besten beides, und zwar in dieser Reihenfolge. | nach dem Abspann, Pixel allein auf dem Sofa, Schwarzbild mit Sprechblase; danach Hauptmenü |
