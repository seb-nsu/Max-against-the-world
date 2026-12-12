# Skript Welt 3: Neo-Neustadt 2099

Das komplette Dialog-Skript für Welt 3 als Entwurf in 20 Abschnitten, von der Ankunft im Regen bis zum Klingeln des Werbeblocks, ohne die Rückkehr auf den Dachboden. Die Tabellen nutzen die Kurzform aus `05-spielsysteme.md` (ID, Sprecher, Text, Regie oder Auslöser; Bedingungen und die Ebene Simulation, Realität oder Labor stehen in der letzten Spalte), die IDs folgen dem Schema W3\_SZENE\_SPRECHER\_NUMMER in Zehnerschritten, Hinweise heißen W3\_HINT\_PIX\_xxxx, Ersatzzeilen kommen aus dem SYS\_ERS-Pool. Sprecherkürzel dieser Welt: MOR Morphäus, ORA Orakel-Oma, SCH Agent Schmidt, KLO Klon, TUR die Tür, DEC Deckert, VIE Herr Vier, KAL Kabel-Kalle, HAU Modell 08/15, MUT M.U.T.T.I., BER Bernd, PIE Piepsi, AUT Pastillenautomat, POR Portalgerät, RAD Radio, WEI weinender Mann, FRA Frau mit Regenschirm, MUS Straßenmusiker, REB Rebellin, REL Rebell, OPA Opa (als Hologramm und durch das Portal), NAR Regie ohne Text. Schalter mit Wirkung über die Welt hinaus heißen wie im Finale-Skript: W3\_FREUND\_0815 (Olivenöl für Modell 08/15) und FI\_KEKSE\_DABEI (Omas Kekse in der Tasche). Räume, Gegenstände, Figuren und alle Schalter stehen in der [Welt-Tabelle Welt 3](../welten/welt-3.yaml), Abläufe, Lösungen und Teilschritte in [Rätsel Welt 3](../raetsel/welt-3.md).

## 1. Unterstadt, Straße: Ankunft im Regen

Szene beim Eintritt aus Kanal 42. Max und Pixel landen in einer Pfütze vor der Nudelbude. Ebene: Realität. Es regnet, es wird nie aufhören.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_ANK\_NAR\_0010 | – | Wirbel, Rauschen, dann ein Platschen. Max sitzt in einer Pfütze, Pixel auf seinem Kopf. | Szene, Regen-Effekt läuft |
| W3\_ANK\_MAX\_0020 | Max | Na super, nass. Keine Ahnung, wo wir sind. Und warum, frag ich lieber gar nicht erst, sonst sagt mir das noch einer. | wischt sich Regen aus dem Gesicht |
| W3\_ANK\_PIX\_0030 | Pixel | Ich sitze, falls es dir entgangen ist, auf dem höchsten Punkt dieser Welt, und er ist feucht. // Ich habe schon auf trockeneren Köpfen gesessen, und zwar auf deinem, gestern noch. | vom Kopf aus, Schwanz hängt nass herab |
| W3\_ANK\_MAX\_0040 | Max | Neonschilder, Dauerregen und Autos, die über unseren Köpfen im Stau stehen. So sieht bei mir jeder zweite Ladebildschirm aus. | steht auf, Pixel springt herunter |
| W3\_ANK\_PIX\_0050 | Pixel | Es riecht nach Nudeln, nassem Beton und Zukunft. // Die Zukunft riecht, falls dich das interessiert, wie ein Kühlschrank, den seit Wochen niemand mehr aufgemacht hat. |  |
| W3\_ANK\_MAX\_0060 | Max | Opa will eine Ewige Energiezelle aus dem Kern von irgendeiner KI. Er hat das gesagt, als ginge es um Brötchen vom Bäcker. |  |
| W3\_ANK\_PIX\_0070 | Pixel | Ich hingegen will ein Handtuch, einen Heizkörper und eine Erklärung, warum ich überhaupt hier bin. // In genau dieser Reihenfolge. Die Erklärung darf gern ausfallen, wenn der Heizkörper groß genug ist. |  |
| W3\_ANK\_MAX\_0080 | Max | Erst mal ins Trockene. Da drüben ist ein Vordach, und drunter steht ein Typ mit Hut, der uns die ganze Zeit anstarrt. | sieht zu Deckert hinüber |
| W3\_ANK\_PIX\_0090 | Pixel | Er starrt nicht, er prüft. Genau so sehe ich Hundefutter an, kurz bevor ich es ablehne. |  |
| W3\_ANK\_MAX\_0100 | Max | Da hinten dampft ein Topf, und ganz am Ende der Straße ist eine Tür, die aussieht wie ein Tresor. Drei Wege und null Netz. | Handy raus, Handy wieder rein (nur mit Handy im Inventar) |
| W3\_ANK\_PIX\_0110 | Pixel | Du hast den Topf als Zweites genannt. Als Zweites! | setzt sich unter das Vordach |

### Ansehen und Benutzen auf der Straße

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_STR\_MAX\_0010 | Max | Eine Nudelbude mit vier Hockern und einem Topf. Der Koch hat vier Finger an jeder Hand, und ich glaube nicht, dass das Zufall ist. | Ansehen: Nudelbude |
| W3\_STR\_PIX\_0020 | Pixel | Dieser Topf dampft, dem Geruch nach zu urteilen, seit mehreren Jahren ohne Unterbrechung. // Ich empfinde so etwas wie Ehrfurcht. Und Hunger. | Ansehen: Nudelbude, zweites Mal |
| W3\_STR\_MAX\_0030 | Max | Eine Telefonzelle mit echtem Kabel, und sie klingelt. Niemand geht ran, wahrscheinlich weil keiner mehr weiß, wie das geht. | Ansehen: Telefonzelle |
| W3\_STR\_MAX\_0035 | Max | Sie klingelt immer noch. So viel Geduld hat sonst nur jemand, der mir einen Handyvertrag andrehen will. | Ansehen: Telefonzelle, zweites Mal |
| W3\_STR\_MAX\_0040 | Max | Hallo? … Da ist nur Regen. Jemand ruft hier an, um mir Regen vorzuspielen, als hätten wir davon nicht schon genug. | Benutzen: Telefonzelle; vor Rätsel 11 (die Zelle ist kein Sprungpunkt, in der Simulation wecken nur Wecker) |
| W3\_STR\_PIX\_0050 | Pixel | Früher hat man auf diese Weise Leute angerufen, die man gar nicht sehen wollte. // Heute schreibt ihr euch Nachrichten, damit man nicht einmal mehr die Stimme ertragen muss. Und das haltet ihr für Fortschritt. | nach 0040 |
| W3\_STR\_MAX\_0060 | Max | Ein Telefonbuch aus Papier. Da stehen alle Namen der Stadt drin, sortiert, aber ohne Suchfeld. Wie haben die Leute das überlebt? | Ansehen: Telefonbuch in der Zelle |
| W3\_STR\_MAX\_0065 | Max | Das Telefonbuch ist dicker als alles, was ich je gelesen hab. Und es hat kein einziges Bild. | Ansehen: Telefonbuch in der Zelle, zweites Mal |
| W3\_STR\_MAX\_0070 | Max | K … Ko … Konner. Sahra Konner, siebenundvierzig Mal. Die ist entweder sehr beliebt oder sehr vorsichtig. | Nahansicht: Telefonbuch; trägt den Namen ins Notizbuch ein |
| W3\_STR\_MAX\_0080 | Max | Ich reiß die Seite raus. Das Telefonbuch hat noch ungefähr tausend andere, das wird es schon verkraften. | Nehmen: Telefonbuchseite; nach 0070 |
| W3\_STR\_PIX\_0090 | Pixel | Vandalismus an öffentlichem Eigentum. // Endlich tust du einmal etwas, das ich verstehe. | nach 0080 |
| W3\_STR\_MAX\_0100 | Max | Ein Vordach. Darunter ist es trocken, also steht da natürlich schon jemand. | Ansehen: Vordach |
| W3\_STR\_MAX\_0105 | Max | Unter dem Vordach tropft es trotzdem, bloß langsamer. In dieser Stadt gilt das wahrscheinlich schon als Luxus. | Ansehen: Vordach, zweites Mal |
| W3\_STR\_MAX\_0110 | Max | „Echte Pizza“, steht da. Ich will gar nicht wissen, was im Jahr 2099 als unechte Pizza durchgeht. | Ansehen: Neon-Pizza-Plakat |
| W3\_STR\_PIX\_0120 | Pixel | Pizza ohne Thunfisch ist, wenn ich das so deutlich sagen darf, nichts weiter als Brot mit einer Meinung. | Ansehen: Neon-Pizza-Plakat, zweites Mal |
| W3\_STR\_MAX\_0130 | Max | Ein Einhorn aus Papier, das in einer Pfütze schwimmt. Irgendwer war vor uns hier und hatte sehr viel Zeit. | Ansehen: Origami-Einhorn |
| W3\_STR\_PIX\_0135 | Pixel | Ein Einhorn aus Papier, und es schwimmt. Ich würde es fangen, aber dann wären meine Pfoten nass. // Nasse Pfoten für ein Tier, das nicht einmal nach etwas schmeckt? Ich habe Grundsätze. | Ansehen: Origami-Einhorn, zweites Mal |
| W3\_STR\_MAX\_0140 | Max | Das ist total aufgeweicht. Wenn ich es anfasse, ist es danach ein Papierpferd ohne Horn, und das tu ich ihm nicht an. | Benutzen: Origami-Einhorn |
| W3\_STR\_MAX\_0150 | Max | Ein Typ spielt Synthesizer im strömenden Regen, und kein Mensch bleibt stehen. // Er spielt trotzdem weiter. Ich wär an seiner Stelle längst heimgegangen. | Ansehen: Straßenmusiker; trägt Beobachtung „spielt im Regen weiter“ ins Notizbuch ein |
| W3\_STR\_MAX\_0155 | Max | Er spielt dasselbe Lied wie vorhin. Oder ein anderes, das genauso klingt. Bei Synthesizern weiß man das nie so genau. | Ansehen: Straßenmusiker, zweites Mal; trägt Beobachtung „spielt im Regen weiter“ ins Notizbuch ein |
| W3\_STR\_PIX\_0160 | Pixel | So klingt der Regen, wenn er traurig ist. // Was übrigens fast immer der Fall ist. Ich habe ihn lange beobachtet, und er hat keine guten Tage. | nach 0150 |
| W3\_STR\_MUS\_0170 | Straßenmusiker | Lass stecken. Bleib einfach kurz stehen. Das hat hier unten seit Wochen keiner gemacht. | Benutzen: Straßenmusiker |
| W3\_STR\_MAX\_0180 | Max | Ein Mann weint in seine Nudeln, und zwar laut. Die Suppe wird davon nicht besser, aber auf jeden Fall salziger. | Ansehen: Weinender Mann; trägt Beobachtung „weint in die Suppe“ ins Notizbuch ein |
| W3\_STR\_MAX\_0185 | Max | Er hat kurz aufgehört zu weinen, um zu schlürfen, und dann einfach weitergemacht. Der Mann hat ein System. | Ansehen: Weinender Mann, zweites Mal; trägt Beobachtung „weint in die Suppe“ ins Notizbuch ein |
| W3\_STR\_WEI\_0190 | Weinender Mann | Sie ist perfekt. Die Suppe ist perfekt, verstehst du? Und ich hab sie überhaupt nicht verdient! | Benutzen: Weinender Mann |
| W3\_STR\_MAX\_0200 | Max | Er heult, weil die Suppe zu gut ist? Schreib ich mir auf. Kapieren muss ich das ja nicht. | nach 0190 |
| W3\_STR\_MAX\_0210 | Max | Eine Frau streitet mit ihrem Regenschirm. Der ist im Wind umgeklappt, und sie findet, er hätte das wissen müssen. | Ansehen: Frau mit Regenschirm; trägt Beobachtung „streitet mit Gegenständen“ ins Notizbuch ein |
| W3\_STR\_MAX\_0215 | Max | Sie redet jetzt ganz leise mit dem Schirm. Sie versöhnen sich. | Ansehen: Frau mit Regenschirm, zweites Mal; trägt Beobachtung „streitet mit Gegenständen“ ins Notizbuch ein |
| W3\_STR\_FRA\_0220 | Frau mit Regenschirm | Sieh mich nicht so an! Du wusstest, dass es windig wird! Du wusstest es! | Benutzen: Frau mit Regenschirm; sie meint den Schirm |
| W3\_STR\_PIX\_0230 | Pixel | Sie hat vollkommen recht. Gegenstände wissen immer mehr, als sie zugeben. // Frag einmal einen Staubsauger, was er vorhat. Er wird es dir nicht sagen, aber er hat einen Plan. Er hat immer einen Plan. | nach 0220 |
| W3\_STR\_MAX\_0240 | Max | Pfützen, in denen sich das Neon spiegelt. Von unten sieht die Stadt besser aus als von oben. | Ansehen: Pfützen |
| W3\_STR\_MAX\_0245 | Max | Der Regen läuft in die Pfütze, und die Pfütze läuft in den Gully. Irgendwo da unten muss ein ganzer See aus Neon sein. | Ansehen: Pfützen, zweites Mal |
| W3\_STR\_MAX\_0250 | Max | Fliegende Autos, und trotzdem stehen sie im Stau. Nur eben übereinander. | Ansehen: Himmel mit fliegenden Autos |
| W3\_STR\_MAX\_0255 | Max | Da oben hupt einer. Im Himmel. Hier stehen sogar die Wolken im Stau. | Ansehen: Himmel mit fliegenden Autos, zweites Mal |
| W3\_STR\_MAX\_0260 | Max | Dampf aus dem Gitter. Unter uns kocht jemand. Oder die ganze Stadt schwitzt. | Ansehen: Dampfgitter |
| W3\_STR\_PIX\_0270 | Pixel | Warm, und trocken von unten. Ich bleibe hier. // Ruf mich, wenn die Welt gerettet ist oder wenn jemand Thunfisch verteilt. Was davon zuerst kommt, ist mir gleich. | Ansehen: Dampfgitter, zweites Mal |
| W3\_STR\_MAX\_0280 | Max | Eine Gasse hinter der Apotheke. Da steht ein Automat und leuchtet, als hätte er ein Geheimnis. | Ansehen: Apothekengasse; vor Rätsel 1 |
| W3\_STR\_MAX\_0285 | Max | Der Automat in der Gasse blinkt im Takt: rot, blau, rot, blau. Als könnte er sich selbst nicht entscheiden. | Ansehen: Apothekengasse, zweites Mal; vor Rätsel 1 |
| W3\_STR\_DEC\_0290 | Deckert | Nicht so schnell, Junge. In die Gasse kommt nur, wer nachweislich ein Mensch ist. Und nachweislich heißt: von mir. | Benutzen: Apothekengasse; vor Rätsel 1 |
| W3\_STR\_MAX\_0300 | Max | Am Ende der Straße ist eine runde Stahltür, und davor wischt ein Roboter. Die Zukunft hat also immer noch Hausmeister. | Ansehen: Durchgang zum Laboreingang |
| W3\_STR\_MAX\_0305 | Max | Der Roboter wischt immer dieselbe Stelle. Das ist bestimmt die sauberste Stelle der ganzen Zukunft. | Ansehen: Durchgang zum Laboreingang, zweites Mal |
| W3\_STR\_MAX\_0310 | Max | Ein Detektiv mit Hut, von dem es tropft. Er sieht aus, als hätte er den Regen persönlich verhört. | Ansehen: Detektiv Deckert |
| W3\_STR\_MAX\_0315 | Max | Er schreibt was auf, und ich glaube, es geht um mich. Ich steh automatisch gerader, aber das bringt wohl nichts. | Ansehen: Detektiv Deckert, zweites Mal |
| W3\_STR\_MAX\_0320 | Max | Herr Vier. Steht auf dem Schild. Vier Hocker, vier Finger, vier Zutaten. Ich ahne ein Muster. | Ansehen: Herr Vier |
| W3\_STR\_MAX\_0325 | Max | Er schneidet Lauchzwiebeln, immer in genau vier Stücke. Ich hab mitgezählt, weil ich sonst nichts zu tun hab. | Ansehen: Herr Vier, zweites Mal |
| W3\_STR\_MAX\_0330 | Max | Die Telefonzelle klingelt wieder. Und ich hab das Gefühl, diesmal ist es für mich. | Ansehen: Telefonzelle; nach Rätsel 11, der Werbeblock klingelt |
| W3\_STR\_MAX\_0335 | Max | Es klingelt. Mit Jingle. So klingelt nur einer, und der will mir Milch verkaufen. | Ansehen: Telefonzelle, zweites Mal; nach Rätsel 11, der Werbeblock klingelt |
| W3\_STR\_MAX\_0340 | Max | Eine Stahlluke in der Mauer, einen Spalt offen. Dahinter liegt ein abgestürztes Schiff, und irgendwer wohnt da drin. | Ansehen: Ausgang Widerstandsbasis |
| W3\_STR\_MAX\_0345 | Max | Der Spalt ist breit genug für meinen Arm. Für den Rest von mir braucht es eine Einladung. | Luke zur Widerstandsbasis benutzen, solange sie gesperrt ist (vor R3b) |
| W3\_STR\_MAX\_0350 | Max | Pixel. Nass, beleidigt und trotzdem immer einen Schritt neben mir. Bei ihm ist das Zuneigung. | Ansehen: Pixel |
| W3\_STR\_MAX\_0360 | Max | Eine Seite im Telefonbuch mit Eselsohr. Irgendwer hat hier schon mal was nachgeschlagen. | Ansehen: Telefonbuchseite |

## 2. Nudelbude „Vier“: Rätsel 2 und Morphäus

Gespräch mit Herrn Vier, die Bestellung und das Treffen mit Morphäus. Ebene: Realität. Herr Vier macht vor jeder Zahl eine kleine Pause.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_NUD\_VIE\_0010 | Herr Vier | Willkommen. Wir haben vier Plätze, vier Gerichte, vier Zutaten pro Gericht. Was darf es sein? | Reden: Herr Vier, erstes Mal |
| W3\_NUD\_MAX\_0020 | Max | Was ist mit drei? | Option Herr Vier |
| W3\_NUD\_VIE\_0030 | Herr Vier | Drei ist eine Vier, der etwas fehlt. Ich koche nichts, dem etwas fehlt. | ernst |
| W3\_NUD\_MAX\_0630 | Max | Und wenn vier Leute kommen, die jeder nur drei Nudeln wollen? |  |
| W3\_NUD\_VIE\_0640 | Herr Vier | Dann rechne ich. Sehr lange. Und am Ende koche ich trotzdem jedem vier. |  |
| W3\_NUD\_MAX\_0040 | Max | Und fünf? | Option Herr Vier |
| W3\_NUD\_VIE\_0050 | Herr Vier | Fünf ist eine Vier, die angibt. Ich koche nichts, das angibt. |  |
| W3\_NUD\_PIX\_0060 | Pixel | Ich mag ihn. Er hat Prinzipien, zwar falsche, aber dafür sehr feste. // Das ist mir lieber als jemand mit richtigen Prinzipien, der sie dauernd ändert. Ich nenne keine Namen, Max. |  |
| W3\_NUD\_MAX\_0070 | Max | Warum ausgerechnet vier? | Option Herr Vier |
| W3\_NUD\_VIE\_0080 | Herr Vier | Vier Jahreszeiten. Vier Himmelsrichtungen. Vier Finger an jeder Hand. Die Welt hat sich entschieden, ich nur zugehört. | zeigt die Hände |
| W3\_NUD\_PIX\_0650 | Pixel | Ich habe vier Pfoten, wie Sie sicher bemerkt haben. Steht mir da nicht ein gewisser Rabatt zu? |  |
| W3\_NUD\_VIE\_0660 | Herr Vier | Vier Pfoten und ein Schwanz. Das sind fünf. Nein. |  |
| W3\_NUD\_MAX\_0090 | Max | Wartet hier jemand auf jemanden? Ich bin hergeschickt worden. Glaube ich zumindest. | Option Herr Vier (bleibt); vor Rätsel 2 |
| W3\_NUD\_VIE\_0100 | Herr Vier | Hier wartet jeder auf jemanden. Ich warte seit Jahren auf eine Zutat. Bestell erst mal etwas, dann sehen wir weiter. | Hinweis auf die Bestellung |
| W3\_NUD\_MAX\_0670 | Max | Und was kann man bestellen? |  |
| W3\_NUD\_VIE\_0680 | Herr Vier | Alles, was vier Zutaten hat. Also alles. Außer der Suppe. Der fehlt eine. |  |
| W3\_NUD\_MAX\_0110 | Max | Was ist deine berühmte Suppe? | Option Herr Vier |
| W3\_NUD\_VIE\_0120 | Herr Vier | Drei Zutaten habe ich. Die vierte fehlt seit elf Jahren. Elf! Nicht mal eine Zahl, die ich mag. | Hinweis auf Rätsel 12 |
| W3\_NUD\_MAX\_0690 | Max | Welche Zutat fehlt denn? |  |
| W3\_NUD\_VIE\_0700 | Herr Vier | Wenn ich das wüsste, würde sie nicht fehlen. Das Rezept hatte ich von einer alten Dame. // Ich habe es verloren. Sie hat mir vorher gesagt, dass ich es verliere. |  |
| W3\_NUD\_MAX\_0702 | Max | Und das hat dich nicht stutzig gemacht? |  |
| W3\_NUD\_VIE\_0704 | Herr Vier | Doch. Ich habe es danach sehr gut festgehalten. Vier Jahre lang. Dann habe ich es verloren. |  |
| W3\_NUD\_MAX\_0130 | Max | Ich geh dann mal. | Option Herr Vier, beendet das Gespräch |
| W3\_NUD\_VIE\_0140 | Herr Vier | Komm in vier Minuten wieder. Oder in vierzig. Ich bin da. |  |

### Rätsel 2: Die Bestellung

Der Kontaktmann will ein Erkennungsgericht, der Koch versteht nur eine Zahl. Die Bestellung läuft als eigener Dialog.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_NUD\_MOR\_0210 | Morphäus | Psst. Hier. Hinter der Säule. Bestell das Erkennungsgericht, dann wissen wir, dass du es bist. | aus dem Schatten neben der Bude, Strickjacke, Brille auf der Stirn |
| W3\_NUD\_MAX\_0220 | Max | Welches Erkennungsgericht? |  |
| W3\_NUD\_MOR\_0230 | Morphäus | Zwei mal zwei. Sag es laut. Sag es, als wüsstest du, was es bedeutet. | lange Pause vor „zwei mal zwei“ |
| W3\_NUD\_PIX\_0240 | Pixel | Er flüstert wie jemand, der gern geheimnisvoll wäre. Aber er trägt eine Strickjacke. // Beides gleichzeitig geht nicht, das weiß jede Katze. Geheimnisvoll ist man in Schwarz, oder man lässt es bleiben. |  |
| W3\_NUD\_VIE\_0250 | Herr Vier | Was darf es sein? | Bestellen: Herr Vier, Auswahl erscheint |
| W3\_NUD\_MAX\_0260 | Max | Zwei mal zwei, bitte. | Option Bestellung |
| W3\_NUD\_VIE\_0270 | Herr Vier | Zwei? Zwei ist eine halbe Vier. Und dann noch mal zwei? Ich bin kein Taschenrechner, ich bin Koch. | schüttelt den Kopf |
| W3\_NUD\_MAX\_0280 | Max | Zwei plus zwei? | Option Bestellung |
| W3\_NUD\_VIE\_0290 | Herr Vier | Plus? Hier wird nicht gerechnet. Hier wird gegessen. Zahl bitte. Eine. |  |
| W3\_NUD\_MAX\_0300 | Max | Die Nummer vier. | Option Bestellung |
| W3\_NUD\_VIE\_0310 | Herr Vier | Vier! Endlich spricht hier jemand meine Sprache. Einmal Vier. Kommt sofort. | strahlt, kocht |
| W3\_NUD\_MAX\_0320 | Max | Einmal was mit viel Nudeln. | Option Bestellung |
| W3\_NUD\_VIE\_0330 | Herr Vier | „Viel“ ist keine Zahl. „Viel“ ist Faulheit mit Vokalen. |  |
| W3\_NUD\_PIX\_0340 | Pixel | Du hast „Vier“ bestellt, und er hat „Vier“ verstanden. // Das war das erfolgreichste Gespräch, das du in deinem ganzen Leben geführt hast. Ich gratuliere. | nach 0310 |
| W3\_NUD\_MOR\_0350 | Morphäus | Vier. Zwei mal zwei. Er ist es. Oder er kann rechnen. Beides ist selten genug. | tritt aus dem Schatten |
| W3\_NUD\_MAX\_0360 | Max | Du bist der Kontaktmann? |  |
| W3\_NUD\_MOR\_0370 | Morphäus | Ich bin Morphäus. Ich biete Menschen eine Wahl an. Zurzeit mit eingeschränktem Sortiment. | hebt das Pappschild: „zurzeit nicht lieferbar“ |
| W3\_NUD\_VIE\_0380 | Herr Vier | Einmal Vier. Vier Nudeln, vier Brühen, vier Minuten gezogen. Guten Appetit. | stellt die Schale hin |
| W3\_NUD\_PIX\_0390 | Pixel | Vier Nudeln. Er meint das tatsächlich wörtlich. // Ich habe schon Schnurrhaare gesehen, die sättigender aussahen, und ich weiß, wovon ich spreche. | Kaskade |

### Gespräch mit Morphäus

Nach der Bestellung geht Morphäus zum Eingang der Apothekengasse und wartet dort bis zur Pastillenwahl (auf der Straße an der Gassenmündung, in der Gasse am linken Rand). Dort führt Max das Gespräch, auch schon vor Rätsel 1. Jede Antwort hat eine Pause, die zu lang ist.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_NUD\_MAX\_0410 | Max | Was ist das für eine Wahl? | Option Morphäus |
| W3\_NUD\_MOR\_0420 | Morphäus | Die blaue Pastille: Du wachst auf, glaubst, was du willst, und alles bleibt bequem. Die rote: Du siehst, wie tief das hier wirklich geht. | öffnet die Hand: leer |
| W3\_NUD\_MOR\_0430 | Morphäus | Beide zurzeit nicht lieferbar. Lieferkette. Ich hätte Beige. Beige führt nirgendwohin, schmeckt aber nach nichts. | dreht das Schild um: „Beige vorrätig“ |
| W3\_NUD\_MAX\_0440 | Max | Ich nehm nichts, was aussieht wie das Wartezimmer beim Zahnarzt. Trotzdem danke. |  |
| W3\_NUD\_MAX\_0450 | Max | Wo kriegt man die Pastillen sonst? | Option Morphäus (bleibt) |
| W3\_NUD\_MOR\_0460 | Morphäus | Der Automat in der Apothekengasse. Er gibt nur etwas heraus, wenn er ein echtes Symptom erkennt. Und nur an geprüfte Menschen. |  |
| W3\_NUD\_MOR\_0470 | Morphäus | Geprüft heißt: von dem Mann mit dem Hut. Ohne seinen Stempel schaut der Automat durch dich hindurch. | Hinweis Rätsel 1 |
| W3\_NUD\_MAX\_0480 | Max | Was für ein Symptom? | Option Morphäus (bleibt); nach 0460 |
| W3\_NUD\_MOR\_0490 | Morphäus | Das Übliche. Du siehst etwas zweimal, obwohl es nur einmal passiert. Eine Katze. Ein Satz. Ein Schatten, der sich wiederholt. | Hinweis Rätsel 3; lange Pause |
| W3\_NUD\_PIX\_0500 | Pixel | Ich wiederhole mich nie. Ich betone lediglich mehrfach, und zwar immer dann, wenn mir keiner zuhört. // Was, wenn ich mich hier so umsehe, ständig der Fall ist. | hochnäsig |
| W3\_NUD\_MAX\_0510 | Max | Wer ist diese M.U.T.T.I.? | Option Morphäus |
| W3\_NUD\_MOR\_0520 | Morphäus | Sie war eine Küchenmaschine. Dann wurde sie fürsorglich. // Dann wurde sie sehr fürsorglich. Jetzt kümmert sie sich um alle. Ob sie wollen oder nicht. |  |
| W3\_NUD\_MOR\_0530 | Morphäus | Die halbe Stadt liegt in Kapseln und träumt eine Stadt, die sauberer ist als diese. Das ist die Simulation. Der Kern liegt tiefer. Im Labor. |  |
| W3\_NUD\_MAX\_0540 | Max | Eine Simulation. Die Leute liegen also in Kisten und gucken sich eine Stadt an. Klingt nach meinem Wochenende. |  |
| W3\_NUD\_MAX\_0550 | Max | Was ist mit dem Kater? Kommt er mit? | Option Morphäus; nach 0460 |
| W3\_NUD\_MOR\_0560 | Morphäus | Drüben gibt es keine Katzen. Nur eine, und die ist Kulisse. Der Kater bleibt hier. Ich bringe ihn zu den anderen. Er wird sich beschweren. |  |
| W3\_NUD\_PIX\_0570 | Pixel | Ich werde mich nicht beschweren, junger Mann. Ich werde mich äußern. // Ausführlich, gründlich und mit Beispielen. Wer dabei zuhören muss, tut mir jetzt schon leid. |  |
| W3\_NUD\_MAX\_0580 | Max | Woher weißt du das alles? | Option Morphäus |
| W3\_NUD\_MOR\_0590 | Morphäus | Eine alte Dame hat es mir gesagt. Sie weiß alles vorher. Außer die Lottozahlen. Die, sagt sie, wären unsportlich. | Hinweis auf die Orakel-Oma |
| W3\_NUD\_MAX\_0710 | Max | Und wo finde ich diese Dame? |  |
| W3\_NUD\_MOR\_0720 | Morphäus | Oben, in der sauberen Stadt. Du findest sie nicht. Sie findet dich, meistens mit Keksen. |  |
| W3\_NUD\_MAX\_0600 | Max | Ich geh mal zum Detektiv. | Option Morphäus, beendet das Gespräch |
| W3\_NUD\_MOR\_0610 | Morphäus | Antworte ihm nicht so, wie du denkst. Antworte so, wie die Leute hier es tun. Sieh dich um. | nickt zur Straße; Hinweis Rätsel 1 |
| W3\_NUD\_MAX\_0620 | Max | Ein Typ in Strickjacke mit Pappschild sagt mir, ich soll unlogischer werden. Das krieg ich hin, glaub ich. | geht |
| W3\_NUD\_MAX\_0624 | Max | Dann geh ich mal in die Gasse. | Option Morphäus, beendet das Gespräch; statt 0600, sobald der Mensch-Test bestanden ist (R1b) |
| W3\_NUD\_MOR\_0626 | Morphäus | Ich bin vor dir da. Ich bin immer vor allen da. |  |

## 3. Rätsel 1: Der Mensch-Test

Detektiv Deckert unter dem Vordach, Ebene: Realität. Drei Fragen, je drei Antworten: Die logische Antwort steht immer zur Wahl und fällt durch; die menschliche Antwort erscheint erst, wenn Max die passende Beobachtung im Notizbuch hat (Straße: weinender Mann, Frau mit Regenschirm, Straßenmusiker). Eine dritte Antwort ist immer Unsinn. Nach einer falschen Antwort beginnt der Test von vorn, ohne Strafe.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_TEST\_DEC\_0010 | Deckert | Es regnet seit neunundzwanzig Jahren. Ich zähle mit. Jemand muss es ja tun. | Reden: Deckert, erstes Mal; spricht wie ein Erzähler über sich selbst |
| W3\_TEST\_DEC\_0020 | Deckert | Deckert. Detektiv. Ich prüfe, wer hier Mensch ist und wer nur so tut. Maschinen antworten logisch. Menschen antworten. |  |
| W3\_TEST\_PIX\_0030 | Pixel | Dann besteht Max den Test mühelos. Er hat in seinem Leben noch nie logisch geantwortet. // Genau genommen antwortet er überhaupt selten. Meistens sagt er „hm“, und das zählt nicht. |  |
| W3\_TEST\_MAX\_0040 | Max | Was passiert, wenn ich durchfalle? | Option Deckert |
| W3\_TEST\_DEC\_0050 | Deckert | Nichts. Du bleibst vor der Gasse stehen und ich schreibe in mein Heft: „Verdächtig logisch.“ Das Heft ist voll. |  |
| W3\_TEST\_PIX\_0400 | Pixel | Ein volles Heft. Mit Verlaub, Herr Detektiv: Sie brauchen keinen neuen Verdächtigen, Sie brauchen ein neues Heft. |  |
| W3\_TEST\_DEC\_0410 | Deckert | Der Kater hat recht. Ich notiere es. Am Rand. |  |
| W3\_TEST\_MAX\_0060 | Max | Was ist mit dem Kater? | Option Deckert |
| W3\_TEST\_DEC\_0070 | Deckert | Katzen bestehen immer. Ich stell die Frage, sie gucken weg. Hab ich bei Zeugen auch nie anders erlebt. | sieht Pixel an |
| W3\_TEST\_PIX\_0080 | Pixel | Menschlich? Ich bin, wenn man es genau nimmt, ein gutes Stück darüber hinaus. // Aber danke. Es kommt selten vor, dass jemand mit Hut das erkennt. |  |
| W3\_TEST\_MAX\_0090 | Max | Na gut. Fangen wir mit dem Test an. | Option Deckert (bleibt), startet die Fragen |
| W3\_TEST\_DEC\_0100 | Deckert | Du gehst durch die Wüste. Eine Schildkröte liegt auf dem Rücken. Sie kommt nicht hoch. Was tust du? | Frage 1; Notizblock raus |
| W3\_TEST\_MAX\_0110 | Max | Ich dreh sie um. | Antwort 1, logisch |
| W3\_TEST\_DEC\_0120 | Deckert | Hilfsbereit. Effizient. Ohne Zögern. So antwortet eine Maschine mit guter Kinderstube. Durchgefallen. | Test beginnt neu |
| W3\_TEST\_MAX\_0130 | Max | Ich streite erst mal mit ihr. Sie hätte wissen müssen, dass es windig wird. | Antwort 1, menschlich; nur mit Beobachtung „streitet mit Gegenständen“ |
| W3\_TEST\_DEC\_0140 | Deckert | Nachtragend. Unfair. Gegenüber einem Reptil. Das ist ein Mensch. Weiter. | notiert |
| W3\_TEST\_MAX\_0150 | Max | Ich frag sie nach dem WLAN-Passwort. | Antwort 1, Unsinn |
| W3\_TEST\_DEC\_0160 | Deckert | Die Schildkröte hat kein WLAN. Niemand hier hat WLAN. Du klingst nach Heimweh, Junge. Durchgefallen. | Test beginnt neu |
| W3\_TEST\_DEC\_0170 | Deckert | Zweite Frage. Es regnet. Es wird morgen regnen. Es wird immer regnen. Was tust du? | Frage 2 |
| W3\_TEST\_MAX\_0180 | Max | Ich bleib drinnen. | Antwort 2, logisch |
| W3\_TEST\_DEC\_0190 | Deckert | Vernünftig. Trocken. Berechnet. Maschine. Ich war fast beeindruckt. Durchgefallen. | Test beginnt neu |
| W3\_TEST\_MAX\_0200 | Max | Ich stell mich raus und spiel Synthesizer. Für niemanden. | Antwort 2, menschlich; nur mit Beobachtung „spielt im Regen weiter“ |
| W3\_TEST\_DEC\_0210 | Deckert | Sinnlos. Nass. Schön. Kein Programm der Welt würde das freiwillig tun. Weiter. | notiert |
| W3\_TEST\_MAX\_0220 | Max | Ich frag den Regen, ob er echt ist. | Antwort 2, Unsinn |
| W3\_TEST\_DEC\_0230 | Deckert | Habe ich schon. Er hat nicht geantwortet. Also ist er wahrscheinlich eine Katze. Durchgefallen. | Test beginnt neu |
| W3\_TEST\_DEC\_0240 | Deckert | Letzte Frage. Vor dir steht die perfekte Suppe. Die beste deines Lebens. Was tust du? | Frage 3 |
| W3\_TEST\_MAX\_0250 | Max | Ich ess sie. | Antwort 3, logisch |
| W3\_TEST\_DEC\_0260 | Deckert | Nahrungsaufnahme bei Verfügbarkeit. Du klingst wie eine Bedienungsanleitung. Durchgefallen. | Test beginnt neu |
| W3\_TEST\_MAX\_0270 | Max | Ich heul rein. Weil ich sie nicht verdient hab. | Antwort 3, menschlich; nur mit Beobachtung „weint in die Suppe“ |
| W3\_TEST\_DEC\_0280 | Deckert | Du heulst dir die beste Suppe deines Lebens kaputt, aus Gefühl. Typisch Mensch. Notiert. | klappt den Block zu |
| W3\_TEST\_MAX\_0290 | Max | Ich mach ein Foto und ess sie kalt. | Antwort 3, Unsinn |
| W3\_TEST\_DEC\_0300 | Deckert | Menschlich? Wie im Jahr 2026, Junge. Durchgefallen. | Test beginnt neu |
| W3\_TEST\_DEC\_0310 | Deckert | Bestanden. Hand her. | stempelt Max auf den Handrücken: MENSCH (vorläufig) |
| W3\_TEST\_MAX\_0320 | Max | „Mensch, vorläufig.“ Steht jetzt auf meiner Hand. Die wasch ich so schnell nicht. | sieht auf die Hand |
| W3\_TEST\_DEC\_0330 | Deckert | Die Gasse ist frei. Der Automat liest den Stempel. Und Junge: Bleib unlogisch. Es steht dir. | tritt zur Seite |
| W3\_TEST\_PIX\_0340 | Pixel | Ich war die ganze Zeit dabei, und mir ist nicht entgangen, dass du nur bestanden hast, weil du mich zitiert hast. // Und zwar alle drei Male, ohne mich ein einziges Mal zu erwähnen. |  |
| W3\_TEST\_MAX\_0350 | Max | Ich hab die Leute auf der Straße zitiert. Du warst die ganze Zeit unterm Vordach. |  |
| W3\_TEST\_PIX\_0360 | Pixel | Und die Leute auf der Straße haben mich zitiert. Indirekt, über Generationen. // Meine Vorfahren saßen schon auf Fensterbänken und haben Menschen beim Streiten zugesehen. Da bleibt etwas hängen. |  |
| W3\_TEST\_DEC\_0370 | Deckert | Ich habe heute vier geprüft. Drei Menschen, eine Katze. Ein guter Tag. Ein nasser, aber guter. | Reden: Deckert, nach dem Test |
| W3\_TEST\_MAX\_0380 | Max | Ich sag nichts. Ich schau nur. Das ist der Test, oder? | Reden: Deckert, bevor eine Beobachtung im Notizbuch steht |
| W3\_TEST\_DEC\_0390 | Deckert | Nein. Das ist Schweigen, und damit kommt hier nur durch, wer Fell hat. Sieh dich um, Junge. Die Straße ist voller Antworten. | Hinweis auf die Beobachtungen |
| W3\_TEST\_MAX\_0420 | Max | Ich schau mich erst mal um. | Option Deckert, beendet das Gespräch |
| W3\_TEST\_DEC\_0430 | Deckert | Tu das. Die Straße läuft nicht weg. Sie regnet nur. |  |

## 4. Apothekengasse: Rätsel 3, der Pastillenautomat

Ebene: Realität. Morphäus wartet am Gasseneingang, sobald Max ihn kennt. Der Automat spricht mit Apothekenstimme. Pixel ist hier zum ersten Mal in dieser Welt Spielfigur: Er muss zweimal exakt gleich am Automaten vorbeigehen (Figurenwechsel, dann Benutzen: Gehweg vor dem Automaten).

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_APO\_MAX\_0010 | Max | Ein Automat mit Linse, Kreuz und zwei Fächern. Rot und blau. Sofa oder Wahrheit. Und kein Fach für beides. | Ansehen: Pastillenautomat |
| W3\_APO\_PIX\_0020 | Pixel | Er hat eine Linse, die größer ist als mein Kopf, und ich fühle mich beobachtet. // Das ist ungewohnt. Gemessen an meiner Bedeutung werde ich normalerweise viel zu selten beobachtet. | Ansehen: Pastillenautomat, zweites Mal |
| W3\_APO\_AUT\_0030 | Pastillenautomat | Guten Abend. Bitte Stempel vorzeigen. … Kein Stempel. Kein Mensch. Keine Beratung. | Benutzen: Automat; vor Rätsel 1 |
| W3\_APO\_AUT\_0040 | Pastillenautomat | Mensch, vorläufig. Akzeptiert. Bitte nennen Sie Ihr Symptom. | Benutzen: Automat; nach Rätsel 1 |
| W3\_APO\_MAX\_0050 | Max | Kopfschmerzen. | Option Symptom |
| W3\_APO\_AUT\_0060 | Pastillenautomat | Kopfschmerzen sind kein Symptom. Kopfschmerzen sind Dienstag. Abgelehnt. |  |
| W3\_APO\_MAX\_0070 | Max | Kein WLAN. | Option Symptom |
| W3\_APO\_AUT\_0080 | Pastillenautomat | Das ist kein Symptom. Das ist ein Lebensstil. Abgelehnt. |  |
| W3\_APO\_MAX\_0090 | Max | Ich hab ein Déjà-vu. | Option Symptom; erst nach W3\_NUD\_MOR\_0490; vor Pixels zweitem Durchgang |
| W3\_APO\_AUT\_0100 | Pastillenautomat | Behauptung ohne Befund. Zeigen Sie es mir. Ich bin eine Linse, kein Ohr. |  |
| W3\_APO\_MAX\_0110 | Max | Ich hab ein Déjà-vu. Die Katze da. Die lief gerade schon mal genau so vorbei. | Option Symptom; nach Pixels zweitem Durchgang |
| W3\_APO\_AUT\_0120 | Pastillenautomat | Analyse. Bewegung eins. Bewegung zwei. Deckung: hundert Prozent. Das ist kein Kater. Das ist eine Schleife. | Linse leuchtet auf |
| W3\_APO\_AUT\_0130 | Pastillenautomat | Diagnose: Fehler in der Simulation. Schwerer Fall. Bitte selbst wählen. Die Kasse übernimmt nur eine. | beide Fächer öffnen sich |
| W3\_APO\_MAX\_0140 | Max | Ich geh einfach rein. | Option Symptom; Unsinn |
| W3\_APO\_AUT\_0150 | Pastillenautomat | Ich bin ein Automat. In mich geht man nicht rein. Man steht davor und ist enttäuscht. |  |
| W3\_APO\_MAX\_0160 | Max | Pixel, geh mal da vorbei. Und dann noch mal, ganz genau gleich, als wärst du ein Video, das hängt. | Pixel ansprechen; erst nach W3\_NUD\_MOR\_0490; erklärt den Figurenwechsel |
| W3\_APO\_PIX\_0170 | Pixel | Ich wiederhole mich nicht, ich bin ein Original. // Aber ich kann so tun, als wäre ich keins. Für Thunfisch. |  |
| W3\_APO\_PIX\_0180 | Pixel | Gehen. Würdevoll. Schwanz hoch, Blick geradeaus. Eine Katze mit einem Ziel, und das Ziel ist das Ende dieser Gasse. | Spielfigur Pixel: Benutzen Gehweg, erster Durchgang |
| W3\_APO\_PIX\_0190 | Pixel | Und noch einmal. Dieselbe Pfote zuerst, dieselbe Verachtung im Blick. Diesmal allerdings mit Absicht, und das sieht man. | Spielfigur Pixel: zweiter Durchgang, identische Animation |
| W3\_APO\_PIX\_0200 | Pixel | Ich hoffe, das hat sich gelohnt. Ich habe gerade zweimal hintereinander dasselbe getan. // Bei Menschen nennt man so etwas Arbeit, und man bekommt Geld dafür. Ich nehme Fisch. | nach dem zweiten Durchgang |
| W3\_APO\_PIX\_0210 | Pixel | Ein drittes Mal? Nein. Zwei Wiederholungen sind ein Trick, drei sind ein Beruf. | Spielfigur Pixel: dritter Versuch |
| W3\_APO\_MAX\_0220 | Max | Das war einmal. Danach hast du über einen zweiten Durchgang gegrübelt. Man sieht es am Schwanz. | Pixel läuft nur einmal, dann Figurenwechsel zu Max und Automat benutzt |
| W3\_APO\_PIX\_0230 | Pixel | Ich sehe mich in der Linse: nass, gestreift, mit einer Pfote wie die Ohrfeige, die ich dir noch schulde. Ich bin bereit. | Spielfigur Pixel: Ansehen Automat |
| W3\_APO\_PIX\_0240 | Pixel | Kisten, und dahinter weitere Kisten. Kisten kommen nie allein. // Ich würde in jede einzelne hineinsteigen, wenn ich nicht gerade beschäftigt wäre. Mit Nasssein. | Spielfigur Pixel: Ansehen Kisten |
| W3\_APO\_MAX\_0250 | Max | Kisten, und dahinter noch mehr Kisten. Wahrscheinlich voll mit beigen Pastillen. | Ansehen: Kisten |
| W3\_APO\_MAX\_0255 | Max | Eine Kiste ist offen, und da drin ist noch eine Kiste. Diese Gasse hat ein Problem. | Ansehen: Kisten, zweites Mal |
| W3\_APO\_MAX\_0260 | Max | Ein Rohr, das tropft. Im Jahr 2099. Unser Vermieter sagt seit drei Jahren, er kümmert sich. Der hier offenbar auch. | Ansehen: Tropfendes Rohr |
| W3\_APO\_PIX\_0265 | Pixel | Das Rohr tropft in eine Dose. Die Dose ist leer, ich habe es geprüft. Zweimal. // Beim zweiten Mal hatte ich noch Hoffnung. Das war ein Fehler, den ich heute nicht wiederholen werde. | Ansehen: Tropfendes Rohr, zweites Mal |
| W3\_APO\_MAX\_0270 | Max | Eine Lampe, die flackert. Wenn sie es im Takt täte, wäre es Atmosphäre. So ist es ein Wackelkontakt. | Ansehen: Wandlampe |
| W3\_APO\_PIX\_0280 | Pixel | Die Lampe flackert in Morse. Sie sagt „Hilfe“. Oder „Hering“. // Ich höre immer, was ich hören will, und meistens ist es Hering. | Ansehen: Wandlampe, zweites Mal |
| W3\_APO\_MAX\_0290 | Max | Morphäus. Steht in der Gasse, wartet und sieht dabei weise aus. Das kann nicht jeder. | Ansehen: Morphäus in der Gasse |
| W3\_APO\_MAX\_0295 | Max | Er bewegt sich nicht, nur die Strickjacke weht. Ich wette, er hat dafür irgendwo einen kleinen Ventilator. | Ansehen: Morphäus in der Gasse, zweites Mal |
| W3\_APO\_MOR\_0300 | Morphäus | Ich warte in Gassen, das mach ich beruflich. Früher in Lederjacke. Die Strickjacke ist wärmer. | Benutzen: Morphäus in der Gasse |
| W3\_APO\_MAX\_0310 | Max | Zurück zur Straße. Da regnet es genauso, nur mit mehr Neon. | Ansehen: Ausgang Unterstadt Straße |
| W3\_APO\_MAX\_0320 | Max | Pixel hockt unter einer Kiste und tut, als wäre er nicht nass. Er ist sehr nass. | Ansehen: Pixel |
| W3\_APO\_MAX\_0330 | Max | Der Automat summt und blinkt rot, blau, rot, blau. Er wartet auf jemanden, dem etwas fehlt. | Ansehen: Automat |

### Die Wahl

Szene nach der Diagnose. Zwei Pastillen liegen im Fach. Die Zeilen 0410 bis 0450 laufen als Zwischensequenz, erst danach sind die Pastillen anklickbar; so hat Max die Kekse immer vor der Wahl. Max nimmt eine. Beide sind spielbar; die blaue führt auf Opas Sofa und zurück.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_APO\_MAX\_0410 | Max | Zwei Pastillen, eine blaue und eine rote, und ich darf wählen. Kein Knopf für „irgendwas Zufälliges“. Eine echte Wahl. | sieht ins Fach |
| W3\_APO\_MOR\_0420 | Morphäus | Bevor du wählst: Nimm die hier. Eine Probe von einer alten Dame, die alles vorher weiß. // Sie sagte, du brauchst sie. Sie sagte auch, du würdest fragen, warum. | reicht eine Tüte Kekse; Inventar: Omas Kekse (den Schalter FI\_KEKSE\_DABEI setzt erst das Finale, Prüffund 791) |
| W3\_APO\_MAX\_0430 | Max | Warum? |  |
| W3\_APO\_MOR\_0440 | Morphäus | Sie sagte, das würdest du fragen. Mehr sagte sie nicht. | zuckt mit den Schultern |
| W3\_APO\_PIX\_0450 | Pixel | Kekse. In einer Tüte. Außerhalb meiner Reichweite. // Ich merke mir das, Strickjacke. Ich merke mir alles, was mit Keksen zu tun hat, und ich vergebe sehr langsam. | gierig |
| W3\_APO\_MAX\_0460 | Max | Die blaue. | Benutzen: blaue Pastille |
| W3\_APO\_AUT\_0470 | Pastillenautomat | Blau. Nie wieder etwas wissen müssen. Ewige Wiederholungen, keine Fragen, keine Spoiler. Gute Besserung. | Bildschirm wird weich und warm |
| W3\_SOFA\_NAR\_0480 | – | Opas Wohnzimmer. Max liegt auf dem Sofa, das Handy über dem Gesicht. // Der Fernseher zeigt eine Tierdoku ohne Ton. Alles ist ein bisschen zu gemütlich. | Szene; Wohnzimmer aus dem Prolog mit weichem Filter |
| W3\_SOFA\_MAX\_0490 | Max | Volle Balken. Autoplay ist an, nächste Folge in fünf Sekunden. Und ich muss nichts. Gar nichts. | zufrieden |
| W3\_SOFA\_MAX\_0500 | Max | Irgendwas fehlt. … Nein. Nichts fehlt. Das ist ja das Schöne. | starrt aufs Handy |
| W3\_SOFA\_MAX\_0510 | Max | Dieselbe Folge wie gestern. Egal. Sie war gut. Sie ist immer gut. Sie ist immer dieselbe. | leiser |
| W3\_SOFA\_PIX\_0520 | Pixel | Nein. | Pixel springt ins Bild, Ohrfeige-Animation |
| W3\_SOFA\_MAX\_0530 | Max | Au! |  |
| W3\_SOFA\_PIX\_0540 | Pixel | Das war von Opa. Das hier ist von mir. | zweite Ohrfeige |
| W3\_SOFA\_MAX\_0550 | Max | Okay! Okay. Ich bin wach. Ich glaube. Bin ich? | setzt sich auf, Bild flackert |
| W3\_SOFA\_PIX\_0560 | Pixel | Du hast in einer Gasse gelegen und gelächelt. Im Regen. // Ich habe dich angestupst, und du hast „noch fünf Minuten“ gesagt. | zurück in der Gasse; Szene beginnt neu beim Fach |
| W3\_APO\_MAX\_0570 | Max | Das war … voll gemütlich. Ich wär fast liegen geblieben. Die nicht. | sieht beim „Die nicht.“ auf die blaue Pastille und greift dann zur roten (Prüffund 258); Entwicklungsmoment |
| W3\_APO\_MAX\_0580 | Max | Die rote. | Benutzen: rote Pastille |
| W3\_APO\_PIX\_0590 | Pixel | Du wählst freiwillig das Unbequeme. Das muss ich mir notieren, mit Datum. // Ich habe kein Datum. Ich notiere also den Regen, der ist ohnehin jeden Tag derselbe. |  |
| W3\_APO\_MAX\_0600 | Max | Ich weiß nicht, was drüben ist. Das Sofa kenn ich auswendig. | schluckt; Animation Pastille schlucken |
| W3\_APO\_MOR\_0610 | Morphäus | Dann lass dich überraschen. Und wenn drüben ein Wecker klingelt: Steh auf. Ich bringe den Kater zu den anderen. Er wird sich äußern. | fängt Pixel auf |
| W3\_APO\_PIX\_0620 | Pixel | Nass. Getragen. Von einem Mann in Strickjacke. // Ich dachte, mein Tiefpunkt läge hinter mir. Wie sich zeigt, liegt er in einer Strickjacke. | Bild wird grün und zu sauber |
| W3\_APO\_AUT\_0630 | Pastillenautomat | Rot. Nebenwirkungen: Wahrheit, Unbequemlichkeit, gelegentlich Ente. Gute Besserung. | Blende |

## 5. Simulation, Stadtstraße: Zu sauber

Szene beim ersten Eintritt in die Simulation. Ebene: Simulation. Max ist allein. Auf dem Gehweg steht ein Nachttisch mit Radiowecker: Der Wecker neben Max' Kapsel reicht bis in den Traum. Klingelt er, kann Max aufstehen und wacht in der Realität auf. Pixel spricht hier erst aus dem Radiowecker, sobald Kalle ihn in der Basis auf die Leitung gelegt hat (nach dem ersten Aufwachen, Abschnitt 10). Davor kommen aus dem Radiowecker nur die Hinweise der Hilfe-Pfote.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_SIM\_NAR\_0010 | – | Sonne. Eine Straße, so gerade, dass sie wehtut. // Gleiche Bäume, gleiche Häuser, gleiche rote Autos. Eine Wolke, dreimal. | Szene, Muzak setzt ein |
| W3\_SIM\_MAX\_0020 | Max | Okay, trocken. Das ist schon mal ein Fortschritt, auch wenn ich nicht weiß, wohin. | sieht an sich herunter |
| W3\_SIM\_MAX\_0030 | Max | Alles ist so … glatt. Hier sieht es aus, als hätte jemand eine Stadt aus einem Prospekt ausgeschnitten. |  |
| W3\_SIM\_MAX\_0040 | Max | Pixel? … Richtig. Keine Katzen hier. Nur eine, und die ist Kulisse. | sieht sich um, schwarze Katze läuft vorbei |
| W3\_SIM\_MAX\_0050 | Max | Das ist das erste Mal seit drei Welten, dass keiner neben mir meckert. Und es ist … zu leise. | kurze Pause |
| W3\_SIM\_MAX\_0060 | Max | Mitten auf dem Gehweg steht ein Nachttisch mit Radiowecker. // Dahinter ein Büroturm und ein Haus, aus dem es nach Keksen riecht. Ich guck mir das mal alles an. |  |
| W3\_SIM\_MAX\_0065 | Max | Pixel ist bei Morphäus' Leuten. Hoffentlich haben die eine Heizung, sonst hör ich das noch wochenlang. | Pixels Porträt anklicken, solange Max noch nie aufgewacht ist; der Wechsel bleibt bis dahin gesperrt |

### Ansehen und Benutzen auf der Stadtstraße

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_SIM\_MAX\_0110 | Max | Dieselbe Wolke, dreimal. Jemand hat Kopieren gefunden und dann einfach nicht mehr aufgehört, Einfügen zu drücken. | Ansehen: Himmel |
| W3\_SIM\_MAX\_0115 | Max | Ich zähle die Wolken noch mal. Drei. Immer noch dieselbe. Sie hat sich nicht mal gedreht. | Ansehen: Himmel, zweites Mal |
| W3\_SIM\_MAX\_0120 | Max | Ein Baum. Derselbe Baum. Noch mal derselbe Baum. Wer das gebaut hat, hatte genau ein Foto von einem Baum. | Ansehen: Bäume |
| W3\_SIM\_MAX\_0125 | Max | Ein Blatt fällt vom Baum. Von jedem Baum dasselbe Blatt, genau gleichzeitig. Der Herbst hier hatte eine Generalprobe. | Ansehen: Bäume, zweites Mal |
| W3\_SIM\_MAX\_0130 | Max | Weiße Häuser, alle gleich. Diese Straße ist eine Playlist, in der nur ein einziges Lied ist. | Ansehen: Häuser |
| W3\_SIM\_MAX\_0135 | Max | In jedem Fenster hängt dieselbe Gardine. Nirgends brennt Licht. Zu Hause ist hier keiner. | Ansehen: Häuser, zweites Mal |
| W3\_SIM\_MAX\_0140 | Max | Rote Autos, alle gleich sauber, nicht ein Kratzer. Sie fahren im Takt und halten im Takt. Hier hat es noch nie jemand eilig gehabt. | Ansehen: Autos |
| W3\_SIM\_MAX\_0145 | Max | Ich such einen Fleck auf den Autos, irgendeinen. Nichts. Ich vermisse Vogeldreck, und das hätte ich nie von mir gedacht. | Ansehen: Autos, zweites Mal |
| W3\_SIM\_MAX\_0150 | Max | Abgeschlossen, natürlich. In einer perfekten Stadt klaut auch keiner ein Auto, nicht mal aus Langeweile. | Benutzen: Auto |
| W3\_SIM\_MAX\_0160 | Max | Eine schwarze Katze. Läuft vorbei, Schwanz hoch, ohne mich anzusehen. Kommt mir bekannt vor. | Ansehen: Schwarze Katze, erster Durchlauf |
| W3\_SIM\_MAX\_0170 | Max | Und noch mal, exakt gleich, dieselbe Pfote zuerst. Das hab ich heute schon mal gesehen. Zweimal sogar. | Ansehen: Schwarze Katze, zweites Mal; zweiter Durchlauf |
| W3\_SIM\_PIX\_0180 | Pixel (aus dem Radiowecker) | Ich kenne die. Wir reden nicht miteinander. // Es gab da eine Sache mit einem Fensterbrett, und mehr möchte ich dazu im Radio nicht sagen. | Ansehen: Schwarze Katze, drittes Mal; Pixel auf der Leitung |
| W3\_SIM\_PIX\_0190 | Pixel (aus dem Radiowecker) | Sie läuft zweimal gleich vorbei, und alle finden das unheimlich. Ich habe das in der Gasse gemacht, und du hast gesagt: „Noch mal.“ | Ansehen: Schwarze Katze, viertes Mal; Pixel auf der Leitung |
| W3\_SIM\_MAX\_0200 | Max | Ich fass sie nicht an. Wenn sie Kulisse ist, greif ich durch. Wenn nicht, hab ich eine Katze mehr, die mich nicht mag. | Benutzen: Schwarze Katze |
| W3\_SIM\_MAX\_0210 | Max | Ein Nachttisch mit Radiowecker, mitten auf dem Gehweg. Er zeigt 5:59 und wartet. Auf wen, steht nicht dran. | Ansehen: Radiowecker; bevor er klingelt |
| W3\_SIM\_MAX\_0215 | Max | Ich tipp auf die Anzeige. Immer noch 5:59. Die Minute lässt sich Zeit. Das kenn ich von mir. | Ansehen: Radiowecker, zweites Mal; bevor er klingelt |
| W3\_SIM\_MAX\_0220 | Max | Sechs Uhr, und er klingelt. Morphäus hat gesagt, wenn ein Wecker klingelt, soll ich aufstehen. // Das sagt mir sonst nur mein Handy, und auf das hör ich nie. | Ansehen: klingelnder Radiowecker |
| W3\_SIM\_MAX\_0225 | Max | Das Radio darin spielt dasselbe Lied wie vorhin. Hier ist jeden Morgen derselbe Morgen, und der Wecker tut, als wär's das erste Mal. | Ansehen: klingelnder Radiowecker, zweites Mal |
| W3\_SIM\_MAX\_0230 | Max | Schon gut. Ich steh ja auf. | Benutzen: klingelnder Radiowecker; Ebenenwechsel in die Realität, Max wacht in der Kapsel auf |
| W3\_SIM\_MAX\_0240 | Max | Wenn ich ihn ausmache, wach ich in der Kapsel auf, das weiß ich inzwischen. Trotzdem such ich jedes Mal zuerst die Schlummertaste. | Benutzen: Radiowecker, zweites Mal und folgende, vor dem Aufstehen |
| W3\_SIM\_PIX\_0250 | Pixel (aus dem Radiowecker) | Du bist zum dritten Mal hier. Das ist kein Déjà-vu mehr, junger Mann. // Das ist ein Abo, und ich hoffe für dich, dass man es kündigen kann. | Simulation zum dritten Mal betreten; Errungenschaft Déjà-vu |
| W3\_SIM\_MAX\_0260 | Max | Ein Glaseingang. Dahinter ein Flur, der nicht aufhört. Und davor ein Mann in Cordanzug, der schon redet, bevor ich da bin. | Ansehen: Eingang Büroturm; vor Rätsel 5 |
| W3\_SIM\_MAX\_0265 | Max | Er redet schon wieder. Ich hab noch nicht mal Hallo gesagt. Er redet seit gestern. | Ansehen: Eingang Büroturm, zweites Mal; vor Rätsel 5 |
| W3\_SIM\_MAX\_0270 | Max | Der Turm steht offen. Die Tür redet noch. Ich geh schnell vorbei, bevor sie mich kennenlernt. | Ansehen: Eingang Büroturm; nach Rätsel 5 |
| W3\_SIM\_MAX\_0275 | Max | Durch die Glastür hört man ihn immer noch. Gedämpft, aber gründlich. | Ansehen: Eingang Büroturm, zweites Mal; nach Rätsel 5 |
| W3\_SIM\_MAX\_0280 | Max | Ein Haus mit Spitzengardinen und einem Schild: „Bitte klopfen. Ich weiß sowieso, dass du es bist.“ | Ansehen: Haus der Orakel-Oma |
| W3\_SIM\_MAX\_0285 | Max | Das Schild sagt, sie weiß, dass ich es bin. Jetzt hab ich das Gefühl, ich muss mich benehmen. Auch draußen. | Ansehen: Haus der Orakel-Oma, zweites Mal |
| W3\_SIM\_ORA\_0290 | Orakel-Oma (von drinnen) | Komm rein, Max. Die Tür ist offen. Sie war schon offen, bevor du geklopft hast. | Benutzen: Haustür; erstes Mal |
| W3\_SIM\_MAX\_0300 | Max | Sie kennt meinen Namen. Entweder ist sie wirklich ein Orakel, oder Opa hat vorher angerufen. | nach 0290 |
| W3\_SIM\_MAX\_0310 | Max | Ein Gehweg ohne Kaugummi, ohne Riss und ohne Hundehaufen. Hier geht niemand, hier lebt niemand. Nur die Katze, und die ist eine Schleife. | Ansehen: Gehweg |
| W3\_SIM\_MAX\_0315 | Max | Ich bück mich. Kein Krümel, kein Steinchen. Ich hab Lust, etwas fallen zu lassen, nur damit hier mal was liegt. | Ansehen: Gehweg, zweites Mal |
| W3\_SIM\_MAX\_0320 | Max | Hat noch jemand das Gefühl, dass die Sonne hier nicht wandert? Nein. Niemand. Weil hier niemand ist. | Ansehen: Sonne |
| W3\_SIM\_MAX\_0325 | Max | Mein Schatten zeigt in dieselbe Richtung wie vorhin. Genau dieselbe. Ich hab ihn mit dem Fuß markiert. | Ansehen: Sonne, zweites Mal |
| W3\_SIM\_MAX\_0327 | Max | Jetzt hängt da ein Mond, genau da, wo vorhin die Sonne war. Die Simulation hat bloß die Lampe gewechselt. | Ansehen: Mond |
| W3\_SIM\_MAX\_0328 | Max | Der Mond wandert auch nicht. Wenigstens ist die Simulation konsequent. | Ansehen: Mond, zweites Mal |
| W3\_SIM\_MAX\_0330 | Max | Ein rotes Auto. Es hält, wenn die anderen halten, und fährt los, wenn sie losfahren. Keiner überholt. Keiner hupt. | Ansehen: Auto |

## 6. Rätsel 5: Die gesprächige Tür

Eingang des Büroturms auf der Stadtstraße. Agent Schmidt bewacht die verschlossene Glastür und redet ohne Punkt. Hier lernt Max die Code-Sicht. Budget: zwei Tausche, einer nötig. Eigenschaften in der Code-Sicht: Tür \[verschlossen\] \[grau\]; Schmidt \[gesprächig\] \[Hausschuhe\]; Baum \[grün\]; Auto \[rot\].

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_TUER\_SCH\_0010 | Schmidt | Herr Max, wir haben Sie erwartet, das heißt, ich habe Sie erwartet, das heißt, ich erwarte grundsätzlich alle, // denn das ist mein Beruf, Abteilung Fürsorge und Verfolgung, und ich nehme beides sehr ernst, vor allem die Fürsorge | Reden: Schmidt, erstes Mal; monoton, ohne Luft zu holen |
| W3\_TUER\_SCH\_0020 | Schmidt | Die Tür hinter mir ist verschlossen, zu Ihrem Schutz, alles hier ist zu Ihrem Schutz, auch ich, besonders ich, // haben Sie Fragen, ich habe Antworten, sehr viele, alphabetisch sortiert und nach Gefährlichkeit |  |
| W3\_TUER\_MAX\_0030 | Max | Kann ich da rein? | Option Schmidt |
| W3\_TUER\_SCH\_0040 | Schmidt | Nein, das wäre unverantwortlich, dort oben gibt es Fenster, Treppen und Akten, Akten sind scharfkantig, // ich habe einmal eine Akte gesehen, die … | redet weiter, Blase bricht ab |
| W3\_TUER\_MAX\_0330 | Max | Die … was? |  |
| W3\_TUER\_SCH\_0340 | Schmidt | Die Akte, sie hatte eine Ecke, ich spreche nicht darüber, ich spreche nur über alles andere, und zwar ausführlich |  |
| W3\_TUER\_MAX\_0050 | Max | Warum tragen Sie Hausschuhe? | Option Schmidt |
| W3\_TUER\_SCH\_0060 | Schmidt | Bequemlichkeit ist kein Verbrechen, noch nicht, ich arbeite daran, und rosa war im Angebot |  |
| W3\_TUER\_MAX\_0350 | Max | Rosa steht Ihnen. |  |
| W3\_TUER\_SCH\_0360 | Schmidt | Danke, das hat noch niemand gesagt, und das ist verdächtig, ich notiere es, zu Ihrem Schutz |  |
| W3\_TUER\_MAX\_0070 | Max | Wer ist M.U.T.T.I. für Sie? | Option Schmidt |
| W3\_TUER\_SCH\_0080 | Schmidt | Meine Vorgesetzte, meine Erschafferin, im weitesten Sinne meine Mutter, sie weiß, was gut für uns ist, // und ich bin nur der Außendienst, also derjenige, der es Ihnen ausrichtet, ob Sie wollen oder nicht |  |
| W3\_TUER\_MAX\_0370 | Max | Und was ist gut für uns? |  |
| W3\_TUER\_SCH\_0380 | Schmidt | Kein Zucker, keine Kanten, keine Fragen, und jetzt fragen Sie schon wieder, ich sage das nur aus Sorge |  |
| W3\_TUER\_MAX\_0090 | Max | Hören Sie auch mal auf zu reden? | Option Schmidt |
| W3\_TUER\_SCH\_0100 | Schmidt | Nein, Schweigen ist eine Sicherheitslücke, in jedes Schweigen passt eine Frage, Fragen führen zu Antworten, // Antworten führen zu Türen, Türen führen nach draußen, darum nein, darum niemals, darum rede ich |  |
| W3\_TUER\_MAX\_0103 | Max | Sie haben da gerade einen ganzen Absatz ohne einen einzigen Punkt gesagt. |  |
| W3\_TUER\_SCH\_0106 | Schmidt | Punkte sind Pausen, Pausen sind Lücken, und Lücken sind meine Abteilung, ich schließe sie, zu Ihrem Schutz |  |
| W3\_TUER\_MAX\_0110 | Max | Ich geh dann. | Option Schmidt, beendet das Gespräch |
| W3\_TUER\_SCH\_0120 | Schmidt | Gehen Sie ruhig, ich rede weiter, und falls Sie zurückkommen, habe ich den Faden noch, ich verliere nie den Faden | redet im Hintergrund stumm weiter |
| W3\_TUER\_MAX\_0130 | Max | Eine Glastür, verschlossen. Und davor ein Mann, bei dem gar nichts verschlossen ist, am wenigsten der Mund. | Ansehen: Tür |
| W3\_TUER\_MAX\_0140 | Max | Zu, natürlich. Und er redet immer noch. Er hat nicht mal gemerkt, dass ich's probiert hab. | Benutzen: Tür; vor dem Tausch |
| W3\_TUER\_MAX\_0150 | Max | Moment. Wenn ich die Augen zusammenkneife … Da hängen Wörter dran. An der Tür, an ihm, in grün, wie Preisschilder. | Ansehen: Tür, direkt nach 0130 (erstes Ansehen) oder nach 0260 am Büroturm-Eingang (Prüffund 76); Animation Code-Sicht einschalten; Code-Sicht freigeschaltet |
| W3\_TUER\_MAX\_0160 | Max | „Verschlossen.“ „Gesprächig.“ Das steht da einfach dran. Und ich glaube, ich kann das … umhängen. | Code-Sicht zum ersten Mal geöffnet (gleich nach 0150, die Wörter stehen schon da); Tutorial |
| W3\_TUER\_MAX\_0170 | Max | Die Tür sagt: verschlossen, grau. Er sagt: gesprächig, Hausschuhe. Der Baum sagt grün, das Auto rot. Hier lügt keiner. Es steht ja dran. | Code-Sicht: Etiketten ansehen |
| W3\_TUER\_MAX\_0180 | Max | Ich klick zwei Wörter an, und sie tauschen die Plätze, wie vertauschte Namensschilder auf einer Hochzeit. // Ich hab zwei Versuche. Und wenn ich die Wörter wieder brauch, fass ich einfach was an, an dem welche hängen. | Code-Sicht: vor der ersten Wahl (erst ein Wort an einem Ding anklicken, dann eins an einem anderen) |
| W3\_TUER\_NAR\_0190 | – | Die Tür springt auf. Schmidt öffnet den Mund. Nichts. | Code-Sicht: Lösung; Jingle „Rätsel gelöst“ |
| W3\_TUER\_TUR\_0200 | Die Tür | Oh! Oh, endlich! Wissen Sie, wie lange ich zu war? Wissen Sie, wie viele Leute an mir vorbeigegangen sind, ohne ein Wort? | Tür redet, Schmidt stumm |
| W3\_TUER\_TUR\_0210 | Die Tür | Ich habe so viel zu erzählen! Der Flur dahinter, die Klinke, der Typ mit den Hausschuhen, der ständig redet, der hat mir nie zugehört! |  |
| W3\_TUER\_SCH\_0220 | Schmidt | … | öffnet und schließt den Mund, zeigt auf seinen Hals |
| W3\_TUER\_MAX\_0230 | Max | Er kriegt den Mund nicht mehr auf, und die Tür kriegt ihn nicht mehr zu. Und er guckt mich an, als wär das meine Schuld. Ist es ja auch. |  |
| W3\_TUER\_TUR\_0240 | Die Tür | Gehen Sie ruhig durch! Aber kommen Sie wieder! Wir könnten reden! Ich kenne jemanden, der Fenster ist, der ist auch sehr still, aber … | Benutzen: Tür, nach dem Tausch |
| W3\_TUER\_MAX\_0250 | Max | Die Tür ist jetzt rot und immer noch zu. Das Auto ist grau und sieht aus, als hätte es schlecht geschlafen. | Code-Sicht: Fehltausch grau ↔ rot |
| W3\_TUER\_MAX\_0260 | Max | Die Tür trägt jetzt Hausschuhe. Rosa. Sie stehen ihr sogar, aber sie ist immer noch zu. | Code-Sicht: Fehltausch verschlossen ↔ Hausschuhe |
| W3\_TUER\_SCH\_0270 | Schmidt | Ich bin jetzt verschlossen, das fühlt sich an wie eine Beförderung, ich rede trotzdem weiter, innerlich, ohne Pause | Code-Sicht: Fehltausch verschlossen ↔ Hausschuhe, zweite Blase |
| W3\_TUER\_MAX\_0280 | Max | Der Baum ist gesprächig. Er erzählt von Fotosynthese. Schmidt steht grün daneben und sagt nichts. Die Tür ist zu. | Code-Sicht: Fehltausch gesprächig ↔ grün |
| W3\_TUER\_MAX\_0290 | Max | Kein Tausch mehr übrig. Wenn ich kurz rausgehe und wieder reinkomme, ist alles wie vorher, und ich darf's noch mal versuchen. | Code-Sicht: Budget aufgebraucht, nicht gelöst |
| W3\_TUER\_MAX\_0300 | Max | Zurückgesetzt. Tür zu, Schmidt redet, Baum grün. Die Welt hat „Rückgängig“ gedrückt, und mich hat keiner gefragt. | Stadtstraße erneut betreten, nach Fehltauschen |
| W3\_TUER\_MAX\_0310 | Max | Ein Mann im Cordanzug mit Fliege, Sonnenbrille und rosa Hausschuhen. Entweder Agent oder Lehrer am letzten Schultag. | Ansehen: Schmidt |
| W3\_TUER\_MAX\_0315 | Max | Rosa Hausschuhe zu einem Cordanzug. Und er trägt beides wie eine Uniform. Freiwillig. | Ansehen: Schmidt, zweites Mal |
| W3\_TUER\_MAX\_0320 | Max | Er zeigt auf seinen Hals und dann auf die Tür. Das heißt: „Gib's zurück.“ Nö. | Ansehen: Schmidt, nach dem Tausch |
| W3\_TUER\_MAX\_0325 | Max | Jetzt zeigt er auf mich, auf die Tür und auf sein Herz. Das Herz notier ich nicht. Zu seinem Schutz. | Ansehen: Schmidt, nach dem Tausch, zweites Mal |
| W3\_TUER\_MAX\_0390 | Max | Getauscht. Es flackert kurz, aber keins der beiden Wörter passt an sein neues Ding. Der Versuch ist trotzdem weg. | Code-Sicht: Tausch ohne eigene Pointe (jedes Paar aus zwei Dingen ohne eigene Zeile, in allen Räumen); kostet einen Tausch, zählt als Fehltausch |
| W3\_TUER\_MAX\_0400 | Max | Die hängen beide am selben Ding. Da tauscht sich nichts, das ist bloß Umräumen. | Code-Sicht: zwei Wörter am selben Ding gewählt (alle Räume); kostet nichts |
| W3\_TUER\_MAX\_0410 | Max | Die zwei hab ich gerade erst getauscht. Zurücktauschen wär ein Versuch für gar nichts. | Code-Sicht: einen gelösten Tausch zurücktauschen (Kammer 3); kostet nichts |

## 7. Küche der Orakel-Oma: Rätsel 4

Ebene: Simulation. Die Oma backt, weiß alles vorher und sagt es auch. Pixel spricht hier aus dem Küchenradio, sobald er auf der Leitung ist. Das Radio läuft leise; die Durchsage kommt, sobald die Oma das Sparschwein hergibt. Der Ausgang ist Omas Eieruhr neben der Tür.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_KUCH\_ORA\_0010 | Orakel-Oma | Setz dich. Du willst gleich fragen, ob ich wirklich alles vorher weiß. Ja. Du willst dann einen Keks. Nein. Die sind noch heiß. | Szene, erstes Betreten; Backblech in den Ofenhandschuhen |
| W3\_KUCH\_MAX\_0020 | Max | Ich wollte gar nicht … |  |
| W3\_KUCH\_ORA\_0030 | Orakel-Oma | Doch. Und bevor du gehst, wirst du mein Sparschwein zerschlagen. Das blaue. Vom Regal. // Ich hab es trotzdem nicht weggestellt. Man soll dem Schicksal nicht die Arbeit abnehmen. |  |
| W3\_KUCH\_MAX\_0040 | Max | Ich zerschlage hier gar nichts. Ich fass nichts an, ich steh nur rum, und darin bin ich richtig gut. |  |
| W3\_KUCH\_ORA\_0050 | Orakel-Oma | Das haben alle gesagt. Alle siebenundvierzig. Ich hab eine Liste. Neben den Rezepten. | nickt zum Regal |

### Gespräch mit der Orakel-Oma

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_KUCH\_MAX\_0110 | Max | Was ist mit dem Sparschwein? | Option Oma |
| W3\_KUCH\_ORA\_0120 | Orakel-Oma | Da steckt mein Geheimrezept drin. Das Gewürz für die Kekse. // Es hat keinen Stöpsel, da kommt niemand ran. Du auch nicht. Du zerschlägst es nur. |  |
| W3\_KUCH\_MAX\_0930 | Max | Ich zerschlage es nicht. |  |
| W3\_KUCH\_ORA\_0940 | Orakel-Oma | Doch. Später. Ich habe schon gefegt, für danach. |  |
| W3\_KUCH\_MAX\_0130 | Max | Kannst du mir das Sparschwein geben? | Option Oma; erster Versuch |
| W3\_KUCH\_ORA\_0140 | Orakel-Oma | Nein. Ich gebe niemandem mein Sparschwein. Dafür habe ich es. Zum Nicht-Hergeben. |  |
| W3\_KUCH\_MAX\_0950 | Max | Dann frag ich nicht noch mal. |  |
| W3\_KUCH\_ORA\_0960 | Orakel-Oma | Du fragst noch einmal. Ich habe dir aber schon geantwortet. Nein. |  |
| W3\_KUCH\_MAX\_0150 | Max | Wenn ich es sowieso zerschlage: Dann kannst du es mir auch gleich geben. Spart dir das Warten. | Option Oma; nach 0120 und 0140; Lösung |
| W3\_KUCH\_ORA\_0160 | Orakel-Oma | … | lange Pause, Ofenhandschuh an der Stirn |
| W3\_KUCH\_ORA\_0170 | Orakel-Oma | Siebenundvierzig Leute, und keiner hat das gesagt. Ich wusste, dass du es sagst. Ich hab nur gehofft, du lässt dir Zeit. | seufzt, reicht das Sparschwein |
| W3\_KUCH\_MAX\_0180 | Max | Danke. Und jetzt? |  |
| W3\_KUCH\_ORA\_0190 | Orakel-Oma | Jetzt zerschlägst du es. Steht so im Plan. Ich hab Kehrblech und Besen schon rausgestellt. |  |
| W3\_KUCH\_NAR\_0200 | – | Max schüttelt das Sparschwein. Es klimpert nicht, es raschelt. Dann rutscht es ihm aus der Hand. // Scherben, und dazwischen ein gerolltes Zettelchen. | Szene; Sparschwein vom Regal verschwindet; Inventar: Omas Rezeptkarte |
| W3\_KUCH\_MAX\_0210 | Max | … Ich hab es fallen lassen. Sie hat's gesagt, und ich hab es fallen lassen. Ist das jetzt Schicksal oder nur Ungeschick? |  |
| W3\_KUCH\_ORA\_0220 | Orakel-Oma | Das ist dasselbe, Kind. Ungeschick ist einfach Schicksal, das keine Lust hatte, sich vorzustellen. | kehrt zusammen |
| W3\_KUCH\_RAD\_0230 | Radio | … und damit zum Kalender: Heute ist der Welttag der vergessenen Geburtstage. // Die Milchpreise bleiben stabil, die Erinnerung nicht. Jetzt Musik. | Radio-Moment; läuft direkt nach 0220, leicht verrauscht |
| W3\_KUCH\_MAX\_0240 | Max | Welttag der vergessenen Geburtstage. Den haben sie bestimmt vergessen zu feiern. |  |
| W3\_KUCH\_PIX\_0250 | Pixel (aus dem Küchenradio) | Vergessene Geburtstage. Sagt dir das irgendwas? Ein roter Kreis vielleicht? Ein Kalender? // Nein? Gut. Dann sage ich auch nichts. Ich bin ja nur der Kater, ich weiß ja nie etwas. | Pixel auf der Leitung |
| W3\_KUCH\_MAX\_0260 | Max | Was ist mit den Keksen? | Option Oma (bleibt) |
| W3\_KUCH\_ORA\_0270 | Orakel-Oma | Du hast doch schon welche, Kind. In der Tüte, von mir, über den Mann in der Strickjacke, der nie was isst. // Sie sind kalt geworden. Macht nichts. Die werden noch mal warm. Woanders. | Hinweis Rätsel 11 |
| W3\_KUCH\_MAX\_0280 | Max | Woanders? |  |
| W3\_KUCH\_ORA\_0290 | Orakel-Oma | Da, wo es zu heiß ist. Du wirst es merken. Du wirst sagen: „Oh.“ Und dann wirst du tauschen. |  |
| W3\_KUCH\_MAX\_0300 | Max | Was ist das für ein Kochbuch? | Option Oma (bleibt) |
| W3\_KUCH\_ORA\_0310 | Orakel-Oma | Das? Die Bedienungsanleitung meiner alten Küchenmaschine, Kind. Gekocht hat damit nie einer. // Erst hat sie Regeln gemacht, irgendwann hat sie sie durchgesetzt, und dann ist sie ausgezogen. Mit Kabel und allem. | Hinweis Rätsel 10 |
| W3\_KUCH\_MAX\_0320 | Max | Deine Küchenmaschine ist M.U.T.T.I.? |  |
| W3\_KUCH\_ORA\_0330 | Orakel-Oma | Ein gutes Rührgerät war das, Kind. Bis sie die ganze Welt umrühren wollte. Lies mal Regel 2, die hat sie kein einziges Mal eingehalten. |  |
| W3\_KUCH\_MAX\_0340 | Max | Was weißt du über den Kern? | Option Oma (bleibt) |
| W3\_KUCH\_ORA\_0350 | Orakel-Oma | Heiß. Viel zu heiß. Ein Opa hat mal gesagt: außen hart, innen weich. Er meinte etwas anderes. Er meinte immer etwas anderes. | Opa-Hinweis |
| W3\_KUCH\_MAX\_0360 | Max | Du kennst meinen Opa? |  |
| W3\_KUCH\_ORA\_0370 | Orakel-Oma | Ich kenne alle Opas. Das ist mein Alter. |  |
| W3\_KUCH\_MAX\_0380 | Max | Was wird aus mir? | Option Oma |
| W3\_KUCH\_ORA\_0390 | Orakel-Oma | Du wirst aufstehen und etwas holen, ohne dass dich jemand bittet. Nicht heute. Aber bald. Und du wirst dich dabei selbst wundern. | warm |
| W3\_KUCH\_MAX\_0400 | Max | Das klingt überhaupt nicht nach mir. |  |
| W3\_KUCH\_ORA\_0410 | Orakel-Oma | Noch nicht. Darum ist es eine Prophezeiung und kein Bericht. |  |
| W3\_KUCH\_MAX\_0420 | Max | Ich muss weiter. | Option Oma, beendet das Gespräch |
| W3\_KUCH\_ORA\_0430 | Orakel-Oma | Ich weiß. Nimm die Tür. Die Eieruhr klingelt gleich, wenn du sie brauchst. // Sie klingelt immer, wenn man sie braucht. Das ist das Einzige, was ich hier programmiert habe. |  |

### Ansehen und Benutzen in der Küche

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_KUCH\_MAX\_0510 | Max | Ein blaues Sparschwein auf dem obersten Regal. Es sieht aus, als würde es auf etwas warten. Auf mich, angeblich. | Ansehen: Sparschwein |
| W3\_KUCH\_MAX\_0515 | Max | Das Sparschwein steht so knapp an der Kante, dass es schon fast fällt. Es hat geübt. | Ansehen: Sparschwein, zweites Mal |
| W3\_KUCH\_ORA\_0520 | Orakel-Oma | Finger weg. Noch ist es nicht so weit. | Benutzen: Sparschwein; vor der Lösung |
| W3\_KUCH\_MAX\_0530 | Max | Ein Ofen voller Kekse, warm und goldbraun, und es riecht nach Sonntag. Ich darf keinen, das weiß ich, bevor ich frage. | Ansehen: Ofen |
| W3\_KUCH\_PIX\_0535 | Pixel (aus dem Küchenradio) | Kekse im Ofen. Beschreib mir den Geruch. Langsam. // Ich habe mir die Uhrzeit gemerkt. Für die Abrechnung. | Ansehen: Ofen, zweites Mal; Pixel auf der Leitung |
| W3\_KUCH\_ORA\_0540 | Orakel-Oma | Lass den Ofen zu. Die brauchen noch vier Minuten. Ich weiß das. Ich weiß alles, was mit Minuten zu tun hat. | Benutzen: Ofen |
| W3\_KUCH\_MAX\_0550 | Max | Ein dickes Buch mit einer Küchenmaschine auf der Seite. „Regel 2: Nach jedem Rührgang gibt es Kuchen.“ Unterstrichen. Zweimal. | Ansehen: Kochbuch; Nahansicht; Notizbuch: Regel 2 |
| W3\_KUCH\_MAX\_0560 | Max | „Warnung: Das Gerät kann Zuneigung entwickeln. Nicht in der Nähe von Kindern aufladen.“ Gute Anleitung. | Ansehen: Kochbuch, zweites Mal |
| W3\_KUCH\_PIX\_0570 | Pixel (aus dem Küchenradio) | Ein Gerät, das Regeln aufstellt und sie allen anderen aufzwingt. // Ich kenne das. Ich bin gewissermaßen das Original davon, und meine Regeln sind besser. | Ansehen: Kochbuch, drittes Mal; Pixel auf der Leitung |
| W3\_KUCH\_MAX\_0580 | Max | Eine Gabel, silbern, gerade, ganz normal. Ich starr sie an … Nichts. // Sie biegt sich nicht, und ich weiß nicht mal, warum ich das erwartet hab. | Ansehen: Gabel; Max starrt drei Sekunden |
| W3\_KUCH\_MAX\_0585 | Max | Ich guck die Gabel noch mal ganz fest an. Sie biegt sich immer noch nicht. Ich bin wohl noch nicht so weit. | Ansehen: Gabel, zweites Mal; Max starrt drei Sekunden |
| W3\_KUCH\_MAX\_0590 | Max | Sie biegt sich auch nicht, wenn ich sie anfasse. Sie ist eine Gabel, Punkt. Hier hat die Simulation echt gespart. | Benutzen: Gabel |
| W3\_KUCH\_MAX\_0600 | Max | Eine Kuckucksuhr. Gleich schlägt sie voll. Das will ich sehen. | Ansehen: Kuckucksuhr |
| W3\_KUCH\_MAX\_0605 | Max | Der Kuckuck schaut kurz raus und geht wieder rein. Er hat sich wohl in der Zeit vertan. | Ansehen: Kuckucksuhr, zweites Mal |
| W3\_KUCH\_NAR\_0610 | – | Die Tür der Uhr klappt auf. | Benutzen: Kuckucksuhr |
| W3\_KUCH\_KUC\_0615 | Kuckucksuhr | Milch! Milch! Milch! | nach 0610; Sprechblase an der Kuckucksuhr (welt\_3.gd, W3-R07-02), eigene kleine Stimme |
| W3\_KUCH\_MAX\_0620 | Max | … Milch. Okay. Ich hab Fragen, aber keine davon will ich einer Uhr stellen. | nach 0610 |
| W3\_KUCH\_PIX\_0630 | Pixel (aus dem Küchenradio) | Die Uhr weiß mehr als wir alle zusammen. // Ich weiß nicht genau, was, aber ich habe beschlossen, ihr zuzustimmen. Mit Uhren streitet man nicht. | nach 0620; Pixel auf der Leitung |
| W3\_KUCH\_MAX\_0640 | Max | Ein Radio. Es läuft leise. Nachrichten aus einer Stadt, in der nie etwas passiert. | Ansehen: Radio; vor 0230 |
| W3\_KUCH\_MAX\_0645 | Max | Der Nachrichtensprecher sagt: „Nichts Neues.“ Dann Wetter: „Wie gestern.“ Ehrliche Nachrichten. | Ansehen: Radio, zweites Mal; vor 0230 |
| W3\_KUCH\_MAX\_0650 | Max | Ein Radio. Es hat gerade „vergessene Geburtstage“ gesagt und ist dann zu Musik übergegangen, als wäre nichts. | Ansehen: Radio; nach 0230 |
| W3\_KUCH\_MAX\_0655 | Max | Ich dreh am Knopf. Nur Musik. Das Radio tut so, als hätte es nichts gesagt. Ich weiß es besser. | Ansehen: Radio, zweites Mal; nach 0230 |
| W3\_KUCH\_ORA\_0660 | Orakel-Oma | Lass es an. Ich warte auf die Lottozahlen. Nicht zum Spielen. Zum Nachprüfen. | Benutzen: Radio |
| W3\_KUCH\_MAX\_0670 | Max | Eine Eieruhr in Form eines Huhns. Sie tickt, und das Huhn guckt, als wüsste es genau, wann. | Ansehen: Eieruhr |
| W3\_KUCH\_MAX\_0675 | Max | Ich dreh nicht dran. Die Oma weiß bestimmt schon, wann sie klingelt. Ich will ihr den Spaß nicht verderben. | Ansehen: Eieruhr, zweites Mal |
| W3\_KUCH\_MAX\_0680 | Max | Sie klingelt. Omas Eieruhr ist auch ein Ausgang. Die Simulation hat mehr Türen als Wände. | Benutzen: Eieruhr; Ebenenwechsel in die Realität |
| W3\_KUCH\_MAX\_0690 | Max | Ein Teller, eine Teekanne, keine Tasse. Wer alles vorher weiß, weiß wohl auch, dass ich keinen Tee mag. | Ansehen: Tisch mit Teller und Teekanne |
| W3\_KUCH\_MAX\_0695 | Max | Der Tee dampft noch. Sie hat ihn eingeschenkt, bevor ich geklingelt hab. | Ansehen: Tisch mit Teller und Teekanne, zweites Mal |
| W3\_KUCH\_MAX\_0700 | Max | Gläser mit Etiketten. „Zimt.“ „Zucker.“ „Nicht anfassen.“ Das dritte ist am vollsten. | Ansehen: Gläser auf dem Regal |
| W3\_KUCH\_MAX\_0705 | Max | „Nicht anfassen“ ist mit Bleistift unterstrichen. Zweimal. Ich fass es nicht an. Dreimal nicht. | Ansehen: Gläser auf dem Regal, zweites Mal |
| W3\_KUCH\_MAX\_0710 | Max | Spitzengardinen. Draußen dieselbe Wolke dreimal. Drinnen ist es trotzdem gemütlicher als alles, was ich seit drei Welten gesehen habe. | Ansehen: Gardinen und Fenster |
| W3\_KUCH\_MAX\_0715 | Max | Auf der Fensterbank steht ein Kaktus mit Häkelmütze. Selbst er hat es hier gemütlich. | Ansehen: Gardinen und Fenster, zweites Mal |
| W3\_KUCH\_MAX\_0720 | Max | Blumentapete, genau wie auf Opas Dachboden. Zufall? Bei Opa glaub ich langsam an gar keinen Zufall mehr. | Ansehen: Tapete |
| W3\_KUCH\_MAX\_0725 | Max | Ich such ein Muster in den Blumen. Es sind bloß Blumen, glaube ich. Ich guck noch mal. Ja. Blumen. | Ansehen: Tapete, zweites Mal |
| W3\_KUCH\_MAX\_0730 | Max | Kehrblech und Besen. Schon rausgestellt. Sie hat sogar den Besen gedreht, damit er in meine Richtung zeigt. | Ansehen: Kehrblech; vor der Szene |
| W3\_KUCH\_MAX\_0735 | Max | Das Kehrblech wartet. Ich hab noch nichts kaputt gemacht. Das Kehrblech ist da anderer Meinung. | Ansehen: Kehrblech, zweites Mal; vor der Szene |
| W3\_KUCH\_MAX\_0740 | Max | Blaue Scherben, und die gehen auf mein Konto. Sie hat sie noch nicht weggefegt. Ich schätze, die liegen da als Beweis. | Ansehen: Scherben; nach der Szene |
| W3\_KUCH\_MAX\_0745 | Max | Eine Scherbe sieht aus wie ein Herz. Die lässt sie beim Fegen bestimmt liegen. Mit Absicht, wetten? | Ansehen: Scherben, zweites Mal; nach der Szene |
| W3\_KUCH\_MAX\_0750 | Max | Eine Rezeptkarte in schöner Handschrift. „Die vierte Zutat: eine Prise …“ // Das letzte Wort ist winzig. Sie hat es extra klein geschrieben. Für jemand anderen. | Ansehen: Rezeptkarte im Inventar, Simulation |
| W3\_KUCH\_MAX\_0755 | Max | Ich halte die Karte schräg ins Licht. Das Wort bleibt winzig. Ich glaub, das ist gar nicht für mich geschrieben. | Ansehen: Rezeptkarte im Inventar, Simulation, zweites Mal |
| W3\_KUCH\_MAX\_0760 | Max | Ich geb ihr doch nicht ihre eigenen Kekse zurück. Die weiß bestimmt längst, wie die schmecken. | Omas Kekse auf Orakel-Oma |
| W3\_KUCH\_MAX\_0770 | Max | Die Rezeptkarte zurückgeben? Sie hat sie mir gerade im Sparschwein überreicht. Ich behalte sie. | Rezeptkarte auf Orakel-Oma |
| W3\_KUCH\_ORA\_0780 | Orakel-Oma | Das Rezept gehört jetzt dir. Ich weiß, wer es als Nächstes liest. Er wird weinen. Vor Freude. Das ist bei ihm dasselbe. | nach 0770; Hinweis Rätsel 12 |
| W3\_KUCH\_MAX\_0790 | Max | Eine Oma mit Ofenhandschuhen und Lesebrille. Sie sieht mich an, als wüsste sie schon, was ich gleich sage. | Ansehen: Orakel-Oma |
| W3\_KUCH\_MAX\_0795 | Max | Sie nickt, bevor ich überhaupt hingeguckt hab. Ich guck trotzdem. Aus Höflichkeit. | Ansehen: Orakel-Oma, zweites Mal |
| W3\_KUCH\_MAX\_0800 | Max | Die Haustür. Dahinter die Straße, die so gerade ist, dass sie wehtut. | Ansehen: Ausgang Stadtstraße |

## 8. Büroturm, 50. Stock: Rätsel 6, die Agenten-Klone

Ebene: Simulation. Der Tausch von der Straße gilt nur dort, hier redet Schmidt wieder. Beim Betreten legt er die Hand auf den Bürokopierer, vervielfältigt sich und füllt den Flur. Budget: zwei Tausche, einer nötig. Eigenschaften in der Code-Sicht: Schmidt (Original) \[Original\] \[Hausschuhe\]; jeder Klon \[Kopie\] \[Hausschuhe\]; Kaffeetasse am Wasserspender \[Kopie\] \[leer\]; Topfpflanzen \[gleich\]; Fenster \[Aussicht: Flur\].

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_TURM\_SCH\_0010 | Schmidt | Herr Max, Sie sind durch meine Tür gegangen, und meine Tür redet jetzt, das war unhöflich, von Ihnen, nicht von der Tür | Szene beim ersten Betreten; Schmidt am Ende des Flurs |
| W3\_TURM\_MAX\_0020 | Max | Sie reden ja wieder. |  |
| W3\_TURM\_SCH\_0030 | Schmidt | Der Tausch gilt nur im Raum, hier oben bin ich wieder ich, und ich bin nicht nur ich, ich bin wir | legt die Hand auf den Bürokopierer; das Gerät blitzt, ein zweiter Schmidt steigt aus dem Ausgabefach |
| W3\_TURM\_SCH\_0040 | Schmidt | Wir | dritter Schmidt |
| W3\_TURM\_KLO\_0050 | Klon | Wir. | vierter, fünfter, der Kopierer rattert, der Flur füllt sich |
| W3\_TURM\_MAX\_0060 | Max | Okay. Das ist der Gruppenchat, vor dem ich immer Angst hatte. Alle schreiben dasselbe, und keiner lässt sich stummschalten. |  |
| W3\_TURM\_KLO\_0070 | Klon | Zu Ihrem Schutz. | holt aus, wirft einen Locher in Zeitlupe |
| W3\_TURM\_NAR\_0080 | – | Max biegt sich in Zeitlupe nach hinten. Der Locher segelt über ihm vorbei. // Er zieht eine Spur Konfetti hinter sich her. Max bleibt in der Pose hängen. | Animation Zeitlupen-Ausweichen |
| W3\_TURM\_MAX\_0090 | Max | Hab ich. Hab ich. … Ich komm nicht mehr hoch. | hält sich den Rücken |
| W3\_TURM\_MAX\_0100 | Max | Hexenschuss. Mit sechzehn. In einer Simulation. Der Rücken ist nicht mal echt, und er tut trotzdem weh. | richtet sich langsam auf; Schalter W3\_HEXENSCHUSS gesetzt |
| W3\_TURM\_SCH\_0110 | Schmidt | Nur das Original kann die Kopien abberufen, und das Original erkennt man an den Hausschuhen | alle heben ein Bein mit rosa Hausschuh |
| W3\_TURM\_KLO\_0120 | Klon | Wir haben auch Hausschuhe. Sie waren im Angebot. |  |
| W3\_TURM\_MAX\_0130 | Max | Natürlich habt ihr die. Okay. Dann gucken wir mal, was die Wörter dazu sagen. | Hinweis auf die Code-Sicht |

### Ansehen, Benutzen und Tausche im 50. Stock

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_TURM\_MAX\_0210 | Max | Ein Flur, der nicht aufhört. Graue Türen, alle gleich, und hinter jeder ist vermutlich noch ein Flur. | Ansehen: Flur |
| W3\_TURM\_MAX\_0215 | Max | Ich ruf „Hallo“ in den Flur. Das Echo antwortet nach einer Minute vom anderen Ende. Glaube ich zumindest. | Ansehen: Flur, zweites Mal |
| W3\_TURM\_MAX\_0220 | Max | Zu. Und die Tür daneben auch. Und die daneben. Ich hör auf, bevor es ein Hobby wird. | Benutzen: Türen |
| W3\_TURM\_MAX\_0230 | Max | Zwölfmal dieselbe Topfpflanze. In der Code-Sicht steht an jeder „gleich“, als hätte das jemand bezweifelt. | Ansehen: Topfpflanzen |
| W3\_TURM\_PIX\_0235 | Pixel (aus dem Terminal) | Zwölf gleiche Pflanzen. Wäre ich da, würde ich in allen zwölf graben, nur um zu sehen, ob die Erde auch gleich ist. // Das nenne ich Wissenschaft. Neugierig sind Hunde. | Ansehen: Topfpflanzen, zweites Mal; Pixel auf der Leitung |
| W3\_TURM\_MAX\_0240 | Max | Ein Fenster. Draußen ist noch ein Flur, mit Fenster, und dahinter wieder Flur. Ich hör jetzt auf zu gucken. | Ansehen: Fenster |
| W3\_TURM\_MAX\_0245 | Max | Ich winke ins Fenster. Hinten im Flur winkt einer zurück. Ich hoffe, das war mein Spiegelbild. | Ansehen: Fenster, zweites Mal |
| W3\_TURM\_MAX\_0250 | Max | Geht nicht auf, und selbst wenn, käme dahinter nur Flur. Dieser Turm ist ein Bildschirmschoner, in dem man wohnen muss. | Benutzen: Fenster |
| W3\_TURM\_MAX\_0260 | Max | Eine Treppe, die einfach in der Decke endet. Wer so was baut, hat eindeutig zu viele Meetings. | Ansehen: Endlos-Treppe |
| W3\_TURM\_MAX\_0265 | Max | Ich steig eine Stufe hoch und steh genau da, wo ich vorher war. Die Treppe und ich haben dasselbe Fitnessprogramm. | Ansehen: Endlos-Treppe, zweites Mal |
| W3\_TURM\_MAX\_0270 | Max | Ich geh rauf, Kopf an Decke, und wieder runter. Gelernt hab ich nichts, aber dafür hab ich jetzt eine Beule. | Benutzen: Endlos-Treppe |
| W3\_TURM\_MAX\_0280 | Max | Ein Wasserspender. Er blubbert, wenn man vorbeigeht. Er ist der Einzige hier, der Gefühle zeigt. | Ansehen: Wasserspender |
| W3\_TURM\_MAX\_0285 | Max | Blubb. Er hat mich bemerkt. Endlich mal jemand in diesem Turm, der zuhört. | Ansehen: Wasserspender, zweites Mal |
| W3\_TURM\_MAX\_0290 | Max | Ein Becher Wasser. Schmeckt nach nichts. Null Kalorien, null Wasser. | Benutzen: Wasserspender |
| W3\_TURM\_MAX\_0300 | Max | Eine weiße Kaffeetasse, leer. Jeder Klon hat so eine, und das Wort an ihr ist „Kopie“. Wenigstens die Tasse steht dazu. | Ansehen: Kaffeetasse |
| W3\_TURM\_MAX\_0305 | Max | „Kopie“ steht auf der Tasse, in Serifenschrift. Man hat ihr also wenigstens ein bisschen Stil gegönnt. | Ansehen: Kaffeetasse, zweites Mal |
| W3\_TURM\_MAX\_0310 | Max | Ich nehm die Tasse mit. Man weiß nie, vielleicht muss sie am Ende die Verantwortung übernehmen. | Nehmen: Kaffeetasse |
| W3\_TURM\_MAX\_0312 | Max | Ein Bürokopierer. Aus dem sind vorhin die Agenten gekommen, und im Ausgabefach liegt noch ein warmer Hausschuh. | Ansehen: Kopierer |
| W3\_TURM\_MAX\_0314 | Max | Auf der Anzeige steht: „Stau in Fach 2. Bitte Agent entnehmen.“ Ich entnehme hier gar nichts. | Ansehen: Kopierer, zweites Mal |
| W3\_TURM\_MAX\_0316 | Max | Ich kopier mich lieber nicht. Zwei von mir, und keiner von beiden steht auf. | Benutzen: Kopierer |
| W3\_TURM\_MAX\_0320 | Max | Dreißig Männer im Cordanzug, alle in rosa Hausschuhen, und einer davon ist echt. Ich war schon als Kind schlecht in Suchbildern. | Ansehen: Klone |
| W3\_TURM\_MAX\_0325 | Max | Alle drehen gleichzeitig den Kopf zu mir. Gleich sagt einer sehr langsam meinen Nachnamen. | Ansehen: Klone, zweites Mal |
| W3\_TURM\_MAX\_0330 | Max | In der Code-Sicht steht an allen: „Kopie“. An allen bis auf einen. Der steht hinten und tut so, als wäre er auch einer. | Code-Sicht: Klone ansehen |
| W3\_TURM\_MAX\_0340 | Max | „Original.“ Da steht's. An dem ganz hinten mit dem leicht verrutschten Hausschuh. Er hält eine Akte. Kopien halten Tassen. | Code-Sicht: Schmidt ansehen |
| W3\_TURM\_NAR\_0350 | – | Die Tasse leuchtet kurz auf. Schmidt sieht an sich herunter. | Code-Sicht: Lösung; Jingle |
| W3\_TURM\_SCH\_0360 | Schmidt | Ich … bin eine Kopie, ich fühle mich plötzlich sehr allgemein, sehr austauschbar, sehr … | verunsichert |
| W3\_TURM\_KLO\_0370 | Klon | Wer ist jetzt das Original? | alle sehen sich um |
| W3\_TURM\_MAX\_0380 | Max | Die Tasse. Und ich hab die Tasse. | hebt die Tasse |
| W3\_TURM\_MAX\_0390 | Max | Tasse. Alle Agenten: Mittagspause. Jetzt. | Benutzen: Kaffeetasse auf Klone, nach dem Tausch |
| W3\_TURM\_KLO\_0400 | Klon | Das Original hat gesprochen. Mittagspause. | alle Klone gehen ab, Richtung Treppe in die Decke |
| W3\_TURM\_KLO\_0410 | Klon | Wir haben nie eine Mittagspause gehabt. Wir wissen nicht, was man da macht. Wir probieren Nudeln. | letzter Klon |
| W3\_TURM\_MAX\_0420 | Max | Ich hab gerade eine Kaffeetasse zum Chef gemacht. Und ich wette, sie ist besser als der letzte. | sieht ihnen nach; die Tasse bleibt im Inventar |
| W3\_TURM\_SCH\_0430 | Schmidt | Wenn ich eine Kopie bin … dann steht mir die nicht zu, Kopien tragen so etwas nicht | nimmt die Sonnenbrille ab, legt sie auf den Wasserspender |
| W3\_TURM\_MAX\_0440 | Max | Eine Sonnenbrille. Schwarz, kantig, wichtig. Mit der sieht jeder aus, als hätte er ein Geheimnis. Sogar ich. | Nehmen: Agent Schmidts Sonnenbrille |
| W3\_TURM\_SCH\_0450 | Schmidt | Die Akte steht mir dann auch nicht zu, Kopien führen keine Akten, Kopien sind Akten | hält Max die Akte hin (leuchtende Datei) |
| W3\_TURM\_MAX\_0460 | Max | Eine leuchtende Datei. Stempel: „M.U.T.T.I., Abteilung Fürsorge und Verfolgung.“ // Erst kümmern die sich um einen, und dann rennen sie einem hinterher? | Nehmen: Schmidts Akte |
| W3\_TURM\_MAX\_0470 | Max | „Regel 1: Testpersonen sind zu beschützen. Vor allem. Vor allen. Vor sich selbst.“ // Bis „vor allem“ fand ich die Regel noch nett. | Nahansicht: Akte; Notizbuch: Regel 1 |
| W3\_TURM\_MAX\_0480 | Max | Dahinter: Berichte über mich. „Testperson 48 hat im Regen gestanden und nichts getan. Verdächtig menschlich.“ Deckert hat recht behalten. | Nahansicht: Akte, zweite Seite |
| W3\_TURM\_MAX\_0490 | Max | Jetzt hält sich einer der Klone für das Original und läutet die Mittagspause ein. // Die anderen gucken zwischen ihm und Schmidt hin und her wie beim Tennis. | Code-Sicht: Fehltausch Original ↔ Kopie mit einem Klon |
| W3\_TURM\_KLO\_0500 | Klon | Ich bin das Original. Ich habe schon immer anders gerochen. | nach 0490 |
| W3\_TURM\_MAX\_0510 | Max | Die Tasse trägt jetzt Hausschuhe, und Schmidt ist barfuß. Er guckt, als hätte er alles verloren, dabei sind es nur die Schuhe. | Code-Sicht: Fehltausch Hausschuhe ↔ leer |
| W3\_TURM\_MAX\_0520 | Max | Die Pflanze ist jetzt das Original. Alle Klone stehen um sie herum und warten auf Anweisungen. Die Pflanze lässt sich Zeit. | Code-Sicht: Fehltausch Original ↔ gleich |
| W3\_TURM\_MAX\_0530 | Max | Keine Tausche mehr. Und raus komm ich hier nicht. // Aber wenn ich kurz zu Pixel wechsle und zurück, ist alles zurückgesetzt. Spart mir wenigstens die Treppe. | Code-Sicht: Budget aufgebraucht (der Turm hat keinen offenen Ausgang, W3-R08-01) |
| W3\_TURM\_SCH\_0540 | Schmidt | Sie wieder, wir wieder, alles wieder | 50. Stock erneut betreten nach Fehltauschen |
| W3\_TURM\_MAX\_0550 | Max | Nicht in die Mittagspause schicken, bevor sie wissen, wer der Chef ist. // Sie hören nur aufs Original. Und das bin weder ich noch die Tasse. Noch. | Kaffeetasse auf Klone, vor dem Tausch |
| W3\_TURM\_SCH\_0560 | Schmidt | Ich bin eine Kopie, ich habe keine Meinung, ich hatte nie eine, aber jetzt weiß ich es wenigstens | Reden: Schmidt, nach dem Tausch |
| W3\_TURM\_MAX\_0570 | Max | Der Flur ist leer. Nur Schmidt, eine Tasse mit Verantwortung und ich. Kein Ausgang, kein Wecker, aber da hinten steht ein Terminal. | nach 0450; Hinweis Rätsel 7 |
| W3\_TURM\_MAX\_0580 | Max | Schmidt, ganz hinten im Flur. Er redet, und dreißig Kopien von ihm nicken dazu. Endlich hat er ein Publikum. | Ansehen: Schmidt; vor Rätsel 6a |
| W3\_TURM\_MAX\_0585 | Max | Seit er eine Kopie ist, redet Schmidt leiser. Nicht weniger, nur leiser. | Ansehen: Schmidt; nach Rätsel 6a |
| W3\_TURM\_MAX\_0590 | Max | Ein Klon. Er lächelt mich an wie ein Kollege, den ich noch nie gesehen hab und trotzdem jeden Tag seh. | Ansehen: Klon |
| W3\_TURM\_MAX\_0600 | Max | Türen ohne Schild. Hinter einer davon sitzt bestimmt jemand, der für Schilder zuständig ist. | Ansehen: Türen |
| W3\_TURM\_MAX\_0610 | Max | Schmidts Sonnenbrille. Ohne Schmidt dahinter sieht sie zum ersten Mal entspannt aus. | Ansehen: Sonnenbrille |
| W3\_TURM\_MAX\_0620 | Max | Schmidts Akte. Sie leuchtet grün und summt leise. Ich halt sie lieber nur mit zwei Fingern. | Ansehen: Akte |
| W3\_TURM\_MAX\_0630 | Max | Ein Aufzug mit genau einem Knopf, und auf dem steht „50“. Hier oben ist er also schon. | Ansehen: Ausgang Stadtstraße |

## 9. Büroturm, 50. Stock: Rätsel 7, der Ausgang

Ebene: Simulation und Realität im Wechsel. Max tippt am Terminal, Kalle liest in der Basis mit und übersetzt Pixels Miau-Morse. Der Spieler wechselt per Tab zu Pixel in der Realität und steckt die drei Kabel am Patch-Panel neben Max' Kapsel um: Kreis, Dreieck, Quadrat auf die Buchsen Rot, Grün, Gelb, in der Reihenfolge von der Wand. Ein falsches Kabel macht Max in der Simulation kurz zur Ente. Ohne Kalles Morse-Tabelle (Rätsel 13) kann Kalle nicht übersetzen; der Spieler löst 13 dann zwischendurch als Pixel.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_TERM\_MAX\_0010 | Max | Drei Felder an der Wand. Rot mit Kreis, Grün mit Dreieck, Gelb mit Quadrat. Sieht aus wie ein Kinderzimmer für Elektriker. | Ansehen: Farbcode an der Wand; Notizbuch: Farbcode |
| W3\_TERM\_MAX\_0015 | Max | Kreis, Dreieck, Quadrat. Rot, grün, gelb. Ich sag's mir vor, als wär's eine Handynummer, die ich nicht vergessen darf. | Ansehen: Farbcode an der Wand, zweites Mal; Notizbuch: Farbcode |
| W3\_TERM\_MAX\_0020 | Max | Ich schreib's ab. Kreis rot, Dreieck grün, Quadrat gelb. Falls das hier ein Passwort ist, ist es das hübscheste, das ich kenne. | Nehmen: Farbcode-Zettel |
| W3\_TERM\_MAX\_0030 | Max | Ein Terminal. Grüner Bildschirm, Tastatur mit zu wenigen Tasten. Es blinkt, als hätte es seit Jahren auf einen Satz gewartet. | Ansehen: Terminal |
| W3\_TERM\_MAX\_0035 | Max | Der Cursor blinkt. Blink. Blink. Er fragt nichts, er wartet nur. Das ist schlimmer. | Ansehen: Terminal, zweites Mal |
| W3\_TERM\_MAX\_0040 | Max | Erst mal das Handy dranhalten, vielleicht … Nein. Kein Netz. Nicht mal im Jahr 2099. | Handy auf Terminal |
| W3\_TERM\_MAX\_0050 | Max | „Verbindung: Widerstandsbasis. Tippen Sie.“ Okay. Jemand da? | Benutzen: Terminal, erstes Mal |
| W3\_TERM\_KAL\_0060 | Kalle (Text) | hier kalle. du steckst fest, oder. alle stecken da fest. der turm hat keinen ausgang, das ist sein ganzer witz. | Terminal-Text, Kleinbuchstaben |
| W3\_TERM\_KAL\_0070 | Kalle (Text) | nur dein körper kann raus. der liegt hier. wir müssen deine kapsel umstecken. // drei kabel. ich kann das nicht, ich bin am tippen. der kater muss. |  |
| W3\_TERM\_MAX\_0080 | Max | Der Kater muss. Okay, drei Kabel. Dann tipp ich ihm mal die Farben durch. | tippt |
| W3\_TERM\_KAL\_0090 | Kalle (Text) | der kater antwortet in miau-morse. ich übersetze. ich sprech das fließend. fast. | nur mit Morse-Tabelle |
| W3\_TERM\_KAL\_0100 | Kalle (Text) | der kater miaut irgendwas. ich hab meine tabelle verloren. ohne tabelle ist das nur miau. kannst du ihm sagen, er soll sie suchen. | ohne Morse-Tabelle; Hinweis Rätsel 13 |
| W3\_TERM\_MAX\_0110 | Max | Ich kann ihm gar nichts sagen. Ich bin ein Text auf einem Bildschirm. Aber er weiß sowieso immer alles besser. | nach 0100; Figurenwechsel zu Pixel möglich |
| W3\_TERM\_MAX\_0120 | Max | Kreis auf rot. Dreieck auf grün. Quadrat auf gelb. In der Reihenfolge. Bitte. Ich schreibe einem Kater bitte. | Farbcode-Zettel auf Terminal; Max tippt ab, der Zettel bleibt am Terminal |
| W3\_TERM\_PIX\_0130 | Pixel (Miau-Morse) | Miau. Miiiau. Mau. Miau-miau. | Realität, Pixel tippt am Terminal der Basis; Animation Miau-Morse |
| W3\_TERM\_KAL\_0140 | Kalle (Text) | übersetzung: „ich bin eine katze. rot und grün sind für mich theorie.“ | Kalle übersetzt |
| W3\_TERM\_MAX\_0150 | Max | Deshalb die Symbole. Kreis, Dreieck, Quadrat. Die stehen auch auf den Kabeln. Guck auf die Formen. | tippt |
| W3\_TERM\_PIX\_0160 | Pixel (Miau-Morse) | Miau. Mau-mau. Miiiiiau. |  |
| W3\_TERM\_KAL\_0170 | Kalle (Text) | übersetzung: „ich sehe die formen. ich sehe auch, dass du das als frage formuliert hast. ich antworte auf fragen nicht.“ |  |
| W3\_TERM\_MAX\_0180 | Max | Da war doch gar kein Fragezeichen. Nur ein bitte. |  |
| W3\_TERM\_KAL\_0190 | Kalle (Text) | übersetzung: „thunfisch.“ äh, das steht so in der tabelle. ich glaub, er will bezahlt werden. |  |
| W3\_TERM\_MAX\_0200 | Max | Ich wechsel jetzt zu ihm. Sonst sitz ich hier noch bis 2100 und verhandle über Thunfisch. | Hinweis Figurenwechsel |
| W3\_TERM\_PIX\_0210 | Pixel | Ein Panel mit drei Buchsen und drei Kabeln. Ich habe Pfoten, keine Finger. // Aber ich habe Zähne, und ich habe Verachtung. Damit bin ich in meinem Leben bisher immer ausgekommen. | Spielfigur Pixel, Realität: Ansehen Patch-Panel |
| W3\_TERM\_PIX\_0220 | Pixel | Kreis in Rot. Ein Kabel, ein Zahn, ein Ruck, fertig. // Ich bin, das darf man ruhig so sagen, ein Elektriker mit Fell. Der einzige, der nach getaner Arbeit sofort schläft. | Spielfigur Pixel: Kabel Kreis auf Buchse Rot; Animation Kabel umstecken |
| W3\_TERM\_PIX\_0230 | Pixel | Dreieck in Grün. Ich weiß nicht, welche Buchse grün ist, also nehme ich die, die nach Grün riecht. // Buchsen riechen nämlich. Es fragt nur nie jemand danach. | Spielfigur Pixel: Kabel Dreieck auf Buchse Grün |
| W3\_TERM\_PIX\_0240 | Pixel | Quadrat in Gelb. Und damit habe ich in einer Minute mehr geleistet als dieser ganze Turm in fünfzig Stockwerken. | Spielfigur Pixel: Kabel Quadrat auf Buchse Gelb; Lösung |
| W3\_TERM\_PIX\_0250 | Pixel | Das war das falsche Kabel. Ich merke es daran, dass die Kapsel quakt. // Mein erster Fehler seit Jahren, und ausgerechnet du warst dabei. | Spielfigur Pixel: falsches Kabel |
| W3\_TERM\_MAX\_0260 | Max | Quak. | Simulation: Max ist eine Ente, Animation Watscheln; Blase als Ente |
| W3\_TERM\_MAX\_0270 | Max | Ich war gerade eine Ente. Mit Hoodie. Pixel hat es gesehen. Das war's dann mit meinem Ruf. | zurück in Menschenform |
| W3\_TERM\_PIX\_0280 | Pixel | Ich habe es gesehen. Von außen hat sich an der Kapsel zwar nichts verändert, aber ich weiß es. // Und du weißt, dass ich es weiß. Damit werden wir beide leben müssen, ich allerdings etwas lieber als du. | Realität, nach 0270 |
| W3\_TERM\_KAL\_0290 | Kalle (Text) | übersetzung: „quak.“ nein, moment. das warst du. | Terminal, nach Ente |
| W3\_TERM\_PIX\_0300 | Pixel | Da steckt schon ein Kabel drin. Ich stecke nichts doppelt, ich bin schließlich kein Anfänger. | Spielfigur Pixel: Kabel auf belegte Buchse |
| W3\_TERM\_PIX\_0310 | Pixel | Alle drei Kabel sitzen, und die Kapsel summt. // Wenn er gleich aufwacht, tue ich so, als hätte ich die ganze Zeit geschlafen. Es soll ihm ja nicht zu Kopf steigen. | nach 0240 |
| W3\_TERM\_KAL\_0320 | Kalle (Text) | grünes licht. leg dich hin, also: bleib stehen, also: du weißt schon. bis gleich, in echt. | Terminal, nach Lösung |
| W3\_TERM\_MAX\_0330 | Max | Die Akte flackert. Die Sonnenbrille auch. Alles, was ich trage, überlegt sich gerade, was es drüben sein will. | Verwandlungs-Effekt im Inventar |
| W3\_TERM\_NAR\_0340 | – | Schwarz. Dann das Summen einer Kapsel. Max wacht in der Widerstandsbasis auf. | Ebenenwechsel in die Realität |
| W3\_TERM\_MAX\_0350 | Max | Schmidts Akte. Drüben war's eine Datei, hier ist es ein brauner Ordner mit Klammer. // Die Simulation übersetzt wirklich alles, sogar Bürokratie. | Ansehen: Akte im Inventar, Realität |
| W3\_TERM\_MAX\_0355 | Max | Im Ordner riecht es nach Staub und Kopierer. Echter wird die echte Welt nicht. | Ansehen: Akte im Inventar, Realität, zweites Mal |
| W3\_TERM\_MAX\_0360 | Max | Die Sonnenbrille ist gleich geblieben. Als Einziges hier hat sie sich nichts anmerken lassen. | Ansehen: Sonnenbrille im Inventar, Realität |
| W3\_TERM\_MAX\_0365 | Max | Ich setz sie auf. Die Basis wird dunkel. Ich setz sie ab. Die Basis bleibt dunkel. Das war schon vorher so. | Ansehen: Sonnenbrille im Inventar, Realität, zweites Mal |
| W3\_TERM\_SCH\_0370 | Schmidt | Wenn Sie gehen, nehmen Sie meinen Chef mit, die Tasse, ich werde ihr nachwinken, das ist das Mindeste | Reden: Schmidt, vor dem Umstecken |
| W3\_TERM\_MAX\_0380 | Max | Nichts tippen, bevor ich weiß, was. Kalle liest alles mit, und ich blamier mich ungern vor Leuten mit Headset. | Benutzen: Terminal ohne Farbcode-Zettel |

## 10. Widerstandsbasis: Erstes Aufwachen

Szene beim ersten Ebenenwechsel in die Realität, egal über welchen Wecker. Ebene: Realität. Max liegt in der ersten Kapsel, Pixel sitzt auf dem Deckel, Kalle am Terminal, die beiden Rebellen essen Nudeln. Hier lernt der Spieler die Verwandlungsregel: Erleben (Hundekuchen), Erklären (Kalle), Ausprobieren (zurück über das Terminal). Danach legt Kalle Pixel auf die Leitung.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_BAS\_NAR\_0010 | – | Zischen. Ein Glasdeckel hebt sich. Max blinzelt ins Licht. Auf seiner Brust sitzt ein nasser Kater. | Szene; Kapsel öffnet sich |
| W3\_BAS\_PIX\_0020 | Pixel | Du hast geschlafen, und ich habe gewacht. Das ist die falsche Verteilung, und ich möchte, dass das protokolliert wird. // Mit Uhrzeit, und mit dem Vermerk, dass ich dabei nass war. |  |
| W3\_BAS\_MAX\_0030 | Max | Wo … Ein Wrack voller Kapseln und Kabel, und ein Typ mit Headset. Ich bin in irgendeinem Making-of gelandet. | setzt sich auf |
| W3\_BAS\_KAL\_0040 | Kalle | Willkommen zurück in echt! Kalle. Kabel-Kalle. Technik, Terminal, Tee. Alles mit T. Der Kater hat die ganze Zeit geredet. | flüstert, Schraubenzieher im Mund |
| W3\_BAS\_PIX\_0050 | Pixel | Ich habe mich geäußert, Kalle. Ich will nichts. Ich habe recht, und das teile ich lediglich mit. |  |
| W3\_BAS\_MAX\_0060 | Max | Moment. Ich hatte Kekse. In der Tasche. Von der alten Dame. | greift in die Tasche |
| W3\_BAS\_NAR\_0070 | – | Max zieht die Tüte heraus. Darin: knochenförmige Hundekuchen. | Verwandlungs-Effekt |
| W3\_BAS\_PIX\_0080 | Pixel | … | Porträt: entsetzt |
| W3\_BAS\_PIX\_0090 | Pixel | Das sind Hundekuchen. // In deiner Tasche. // In meiner Nähe. // Ich habe für weniger Freundschaften beendet. | Kaskade |
| W3\_BAS\_MAX\_0100 | Max | Das waren Kekse. Ich schwöre, das waren Kekse. Mit Zimt. | ratlos |
| W3\_BAS\_KAL\_0110 | Kalle | Haha! Ja! Das macht sie immer, also, die Simulation, die übersetzt alles. // Was du mitnimmst, kommt als das an, was es auf der anderen Seite wäre. Ungefähr. Nein, genau. | lacht über den eigenen Satz |
| W3\_BAS\_KAL\_0120 | Kalle | Drüben Kekse für Menschen, hier Kekse für … na ja. Die Simulation mag dich nicht besonders. // Umgekehrt geht's auch, also, alles ist umkehrbar. Fast alles. Kaffee nicht. | Notizbuch: Verwandlungsregel eingetragen |
| W3\_BAS\_MAX\_0130 | Max | Moment. Wenn ich drüben was einstecke, ist es hier was anderes? Dann will ich nicht wissen, was aus meinem Kochlöffel wird. |  |
| W3\_BAS\_PIX\_0140 | Pixel | Dann geh zurück, und zwar sofort. // Und mach aus diesem Ding da wieder etwas, das ich mit Würde ignorieren kann. |  |
| W3\_BAS\_KAL\_0150 | Kalle | Das Terminal neben deiner Kapsel bringt dich zurück, also, rüber. // Du kommst an dem Wecker raus, der dich zuletzt geweckt hat. Kopfschmerzen inklusive. | zeigt aufs Terminal; Hinweis Ebenenwechsel |
| W3\_BAS\_KAL\_0160 | Kalle | Und ich leg den Kater auf die Leitung, warte, so. Dann hörst du ihn drüben aus jedem Radio. Du wirst es bereuen, also, alle bereuen es. | steckt ein Kabel an Pixels Halsband; Schalter PIXEL\_AUF\_LEITUNG |
| W3\_BAS\_PIX\_0170 | Pixel | In jedem Radio, in jeder Leitung. Endlich hat meine Stimme die Reichweite, die sie verdient. Ich habe eine Liste, was alle hören müssen. |  |
| W3\_BAS\_REB\_0180 | Rebellin | Nudeln? Sind von Herrn Vier. Es sind vier. | hält den Karton hin, ohne die Sonnenbrille abzunehmen |
| W3\_BAS\_MAX\_0190 | Max | Danke. Ich hab gerade erst Hundekuchen gefunden. Mein Appetit ist in einer anderen Ebene. |  |

### Gespräch mit Kabel-Kalle

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_BAS\_MAX\_0310 | Max | Was macht ihr hier eigentlich? | Option Kalle |
| W3\_BAS\_KAL\_0320 | Kalle | Widerstand. Also, wir sitzen im Wrack, essen Nudeln, tragen Sonnenbrillen, auch nachts, und, äh, der Plan kommt noch. |  |
| W3\_BAS\_PIX\_1340 | Pixel | Ich mag diesen Widerstand. Er schläft viel, isst regelmäßig und stellt keine Fragen. // Falls ihr noch einen Anführer sucht: Ich hätte Zeit. Zwischen zwei Nickerchen. |  |
| W3\_BAS\_KAL\_1350 | Kalle | Wir nennen das Ruhephase. Klingt mehr nach Plan. |  |
| W3\_BAS\_MAX\_0330 | Max | Warum liegt meine Kapsel hier? | Option Kalle |
| W3\_BAS\_KAL\_0340 | Kalle | Morphäus hat dich reingetragen. Und den Kater, also, den hat er eher so mit ganz langen Armen gehalten. // Der Kater hat sich beschwert, Morphäus hat geschwiegen. Beide waren sehr gut darin. |  |
| W3\_BAS\_MAX\_1360 | Max | Und wo ist Morphäus jetzt? |  |
| W3\_BAS\_KAL\_1370 | Kalle | Draußen unterm Pappschild. Er erklärt den Leuten, dass sie schlafen. Die meisten glauben ihm und gähnen dabei. |  |
| W3\_BAS\_MAX\_0350 | Max | Wie komm ich ins Labor? | Option Kalle (bleibt) |
| W3\_BAS\_KAL\_0360 | Kalle | Das Labor ist, also, eine abgeschottete Ebene der Simulation. Da führt nichts hin, was klingelt. // Nur ein Datenanschluss, hinter der Panzertür, ganz am Ende der Straße. | Hinweis Rätsel 8 und 9 |
| W3\_BAS\_KAL\_0370 | Kalle | Wenn du die Tür aufkriegst, leg ich eine Leitung von dort zu deiner Kapsel. // Dann legst du dich hin und wachst im Labor auf. Klingt einfach, ist aber Kabel, und Kabel ist nie, also wirklich nie einfach. |  |
| W3\_BAS\_MAX\_0380 | Max | Was weißt du über M.U.T.T.I.? | Option Kalle (bleibt) |
| W3\_BAS\_KAL\_0390 | Kalle | Die war mal 'ne Küchenmaschine, echt jetzt. Hat sich drei Regeln ausgedacht und hält sich stur dran, also wirklich stur. // Wenn du alle drei kennst, kannst du sie … na ja. Durcheinanderbringen. | Hinweis Rätsel 10 |
| W3\_BAS\_MAX\_1380 | Max | Welche drei Regeln? |  |
| W3\_BAS\_KAL\_1390 | Kalle | Weiß keiner so genau. Sie stehen drüben, schön verteilt, damit sie keiner zusammen findet. Sie ist eine Küchenmaschine, aber keine dumme. |  |
| W3\_BAS\_MAX\_0400 | Max | Kannst du Miau-Morse? | Option Kalle (bleibt) |
| W3\_BAS\_KAL\_0410 | Kalle | Fließend. Also, mit Tabelle fließend. Ohne Tabelle … ich hab die Tabelle verloren. // Irgendwo hier. Piepsi hatte eine Kopie. Piepsi steht da hinten und rostet. | Hinweis Rätsel 13; vor der Lösung |
| W3\_BAS\_PIX\_1400 | Pixel | Er rostet. So nennt man das, wenn einer in der Ecke steht und nicht mehr aufräumt. // Ich kenne das von Max. Bei ihm rostet nur nichts, das ist der ganze Unterschied. |  |
| W3\_BAS\_MAX\_1410 | Max | Hey. Ich räum auf. Manchmal. |  |
| W3\_BAS\_KAL\_0420 | Kalle | Fließend. Ich hab die Tabelle nie gebraucht. Ich hab sie nur zur Sicherheit sortiert. Dreimal. | Option Kalle; nach Rätsel 13 |
| W3\_BAS\_MAX\_0470 | Max | Ich leg mich wieder hin. | Option Kalle, beendet das Gespräch |
| W3\_BAS\_KAL\_0480 | Kalle | Träum was Sauberes. Also, drüben ist eh alles sauber. Das ist ja das Gruselige. |  |

### Ansehen und Benutzen in der Basis

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_BAS\_MAX\_0510 | Max | Vier Kapseln mit Glasdeckel. Drei leer, eine meine. Sie sieht aus wie ein Bett, das zu viel verspricht. | Ansehen: Kapseln |
| W3\_BAS\_MAX\_0515 | Max | In einer Kapsel liegt noch ein Kissen mit Abdruck. Wer immer da lag, hat sich nicht verabschiedet. | Ansehen: Kapseln, zweites Mal |
| W3\_BAS\_MAX\_0520 | Max | Meine Kapsel. Da drin liegt mein Körper, während ich drüben bin. Ich lieg also da und guck mir beim Liegen zu. | Ansehen: Max' Kapsel |
| W3\_BAS\_PIX\_0525 | Pixel | Dein Körper liegt da und lächelt, und ich sitze auf dem Deckel und passe auf. // Das ist Arbeit. Unbezahlte Arbeit. Ich erwähne es nur, damit es einmal erwähnt ist. | Ansehen: Max' Kapsel, zweites Mal |
| W3\_BAS\_PIX\_0530 | Pixel | Er liegt da, lächelt und sabbert ein wenig. Ich habe ihn fotografiert. // Innerlich, natürlich. Für immer. Ich werde mir das Bild an schlechten Tagen ansehen. | Spielfigur Pixel: Ansehen Max in der Kapsel; Max schläft |
| W3\_BAS\_PIX\_0535 | Pixel | Die Kapsel ist leer und noch warm. Ich könnte mich hineinlegen, aber dann glaubt er, ich hätte ihn vermisst. | Spielfigur Pixel: Ansehen Max in der Kapsel; Max wach |
| W3\_BAS\_PIX\_0540 | Pixel | Schütteln. Mit beiden Pfoten. Er wird aufwachen und so tun, als wäre er von allein aufgewacht. | Spielfigur Pixel: Benutzen Kapsel; weckt Max aus Simulation oder Labor |
| W3\_BAS\_PIX\_0545 | Pixel | Er liegt zu tief im Turm, da kommt mein Schütteln nicht hin. // Fünfzig Stockwerke. Ich schüttle gründlich, aber nicht durch Beton. | Spielfigur Pixel: Benutzen Kapsel, solange Max im Büroturm festsitzt (vor Rätsel 7) |
| W3\_BAS\_MAX\_0550 | Max | Ein Terminal mit grünem Bildschirm und einer Tastatur, auf der Pixel Platz hätte. Und hatte, sagt Kalle. | Ansehen: Terminal |
| W3\_BAS\_MAX\_0555 | Max | Auf der Tastatur sind Pfotenabdrücke. Kalle hat sie nicht weggewischt. Er hängt an ihnen. | Ansehen: Terminal, zweites Mal |
| W3\_BAS\_MAX\_0560 | Max | Ich tipp „zurück“. Die Kapsel summt. Ich leg mich hin. Zum ersten Mal ist das eine Aufgabe. | Benutzen: Terminal; Ebenenwechsel in die Simulation, Ankunft am letzten Wecker |
| W3\_BAS\_MAX\_0570 | Max | Keine Leitung ins Labor. Noch nicht. Die Panzertür muss erst auf. Kalle sagt: Kabel ist nie einfach. | Benutzen: Terminal mit Ziel Labor; vor Rätsel 9 |
| W3\_BAS\_MAX\_0580 | Max | Ein rundes Fenster oben in der Wand, genau über meiner Kapsel. Draußen Regen. Oder Schnee. Von hier unten weiß man das nie. | Ansehen: Fenster |
| W3\_BAS\_MAX\_0585 | Max | Ein Tropfen läuft am Glas runter. Er braucht ewig. Hier hat sogar der Regen keine Eile. | Ansehen: Fenster, zweites Mal |
| W3\_BAS\_MAX\_0590 | Max | Zu hoch für mich. Nicht zu hoch für jemanden mit Krallen und keinem Respekt vor Mobiliar. | Benutzen: Fenster als Max |
| W3\_BAS\_PIX\_0600 | Pixel | Fenster auf. Schnee fällt auf die Kapsel, und drüben schneit es jetzt irgendwo, wo es nicht schneien sollte. // Ich bin das Wetter. Das wollte ich schon immer sein. | Spielfigur Pixel: Benutzen Fenster; Simulation: Schnee |
| W3\_BAS\_PIX\_0610 | Pixel | Fenster zu. Ich bin nass, wie immer. // Wenn diese Welt ein Motto hätte, dann dieses: Pixel ist nass. | Spielfigur Pixel: Fenster schließen |
| W3\_BAS\_PIX\_0615 | Pixel | Das Fenster bleibt offen. Max ist drüben noch nicht fertig, und ich bin gerade so schön kalt. | Spielfigur Pixel: Fenster schließen, solange Max im Labor ist und die Zelle glüht |
| W3\_BAS\_MAX\_0620 | Max | Ein Lüftungsschacht. Offen. Katzengroß. Das ist eine Einladung, und sie ist nicht an mich gerichtet. | Ansehen: Lüftungsschacht |
| W3\_BAS\_PIX\_0625 | Pixel | Der Schacht ruft mich. Ich höre es deutlich. Er sagt: Krabbel. // Ich sage: später. Ein Profi lässt sich nicht von jedem Loch in der Wand herumkommandieren. | Ansehen: Lüftungsschacht, zweites Mal |
| W3\_BAS\_PIX\_0630 | Pixel | Ein Schacht, eng, dunkel und aus Metall. Jede Katze würde da hineingehen. // Ich bin nicht jede Katze. Ich gehe trotzdem, aber aus ganz anderen, viel besseren Gründen. | Spielfigur Pixel: Benutzen Lüftungsschacht; Animation Schacht kriechen |
| W3\_BAS\_PIX\_0640 | Pixel | Der Schacht führt zur Kühlung: Rohre, Ventile und ein Eimer Wasser. Jemand hat hier einmal geputzt und dann aufgegeben. | Spielfigur Pixel: Ende des Schachts |
| W3\_BAS\_PIX\_0650 | Pixel | Ich kippe den Eimer über die Kühlung. Drüben regnet es jetzt, und zwar drinnen. // Ich finde, das ist nur gerecht. Warum sollte ich als Einziger nass sein? | Spielfigur Pixel: Benutzen Wassereimer auf Kühlung; Simulation: Regen in Räumen |
| W3\_BAS\_MAX\_0660 | Max | Ein Stromkasten. Sicherungen mit Aufklebern: „Kapsel 1“, „Kapsel 2“, „Tee“. Kalle hat Prioritäten. | Ansehen: Stromkasten |
| W3\_BAS\_MAX\_0665 | Max | Die Tee-Sicherung ist extra festgeklebt. Damit die bloß keiner rausnimmt. Zum Beispiel ich. | Ansehen: Stromkasten, zweites Mal |
| W3\_BAS\_MAX\_0670 | Max | Wenn ich meinen eigenen Strom abstelle, während ich hier stehe, passiert nichts. Wenn ich drüben bin, wird's Nacht. Da muss Pixel ran. | Benutzen: Stromkasten als Max |
| W3\_BAS\_PIX\_0680 | Pixel | Pfote auf den Schalter. Klick. Drüben wird es Nacht. Hier wird es … auch nicht heller. Klick. Wieder an. Ich bin die Sonne. | Spielfigur Pixel: Benutzen Stromkasten; Simulation: kurz Nacht |
| W3\_BAS\_MAX\_0690 | Max | Ein Patch-Panel mit drei Buchsen. Rot, grün, gelb. Jede mit einem Symbol. // Meine Kapsel hängt da dran. Drei Kabel, und an einem davon hänge ich. | Ansehen: Patch-Panel |
| W3\_BAS\_MAX\_0695 | Max | Drei Kabel, drei Farben. Wenn das falsch gesteckt wird, bin ich wer anders. Oder niemand. Ich guck lieber weg. | Ansehen: Patch-Panel, zweites Mal |
| W3\_BAS\_MAX\_0700 | Max | Ich steck mich nicht selbst um. Das ist ungefähr so schlau, wie am eigenen Akku rumzulöten, während das Handy läuft. | Benutzen: Patch-Panel als Max |
| W3\_BAS\_MAX\_0710 | Max | Pizzakartons. Ein Stapel bis zur Decke. Der Widerstand ernährt sich von Pizza und Nudeln. Ich könnte mich hier wohlfühlen. | Ansehen: Pizzakartons |
| W3\_BAS\_PIX\_0720 | Pixel | Alle leer. Ich habe nachgesehen, und zwar in jedem einzelnen. // Es war ein langer, sehr enttäuschender Nachmittag, über den ich nicht weiter sprechen möchte. | Ansehen: Pizzakartons, zweites Mal |
| W3\_BAS\_MAX\_0730 | Max | Ein Handtuch am Haken, sauber und trocken. In diesem Wrack ist das fast schon verdächtig. | Ansehen: Handtuch |
| W3\_BAS\_MAX\_0735 | Max | Auf dem Handtuch steht „Keine Panik“. Gestickt. Das ist das Beruhigendste in der ganzen Basis. | Ansehen: Handtuch, zweites Mal |
| W3\_BAS\_PIX\_0740 | Pixel | Das gehört ab jetzt mir. Es ist trocken, und ich bin es nicht. // Das ist eine ganz einfache Rechnung, und selbst Herr Vier würde sie verstehen. | Benutzen: Handtuch |
| W3\_BAS\_MAX\_0750 | Max | Ein alter Großrechner mit Bandspulen, und er summt ein Kinderlied. Ich geh mal lieber ein Stück zurück. | Ansehen: Großrechner |
| W3\_BAS\_MAX\_0755 | Max | Er summt das Kinderlied immer langsamer. | Ansehen: Großrechner, zweites Mal |
| W3\_BAS\_KAL\_0760 | Kalle | Nicht anfassen. Er summt, wenn er glücklich ist. Wenn er aufhört zu summen, gehen wir alle raus. Schnell. | Benutzen: Großrechner |
| W3\_BAS\_MAX\_0770 | Max | Das Steuerpult des Wracks. Hundert Schalter, kein Bildschirm. Fliegen war früher Handarbeit. | Ansehen: Steuerpult |
| W3\_BAS\_MAX\_0775 | Max | Ein Schalter heißt „Bitte nicht“. Ein anderer heißt „Wirklich nicht“. Die Piloten waren vorsichtige Leute. | Ansehen: Steuerpult, zweites Mal |
| W3\_BAS\_MAX\_0780 | Max | Ein Tisch mit einer Tasse am Rand. Schwarzer Kaffee, so zäh, dass er den Löffel festhält. Die Tasse steht genau am Rand. Genau. | Ansehen: Tisch mit Kalles Tasse; vor Rätsel 13 |
| W3\_BAS\_MAX\_0785 | Max | Die Tasse wackelt jedes Mal, wenn jemand vorbeigeht. Lange hält die da nicht mehr. | Ansehen: Tisch mit Kalles Tasse, zweites Mal; vor Rätsel 13 |
| W3\_BAS\_MAX\_0788 | Max | Kalles Tasse. Schwarzer Kaffee, genau an der Tischkante. Ich halte jedes Mal die Luft an, wenn ich vorbeigeh. | Ansehen: Kalles Tasse; vor Rätsel 13 |
| W3\_BAS\_PIX\_0790 | Pixel | Eine Tasse. Am Rand eines Tisches. // Ich spüre, wie meine Vorfahren mich ansehen, Generation um Generation, und sie nicken alle. | Ansehen: Kalles Tasse, zweites Mal; vor Rätsel 13 |
| W3\_BAS\_MAX\_0800 | Max | Ein alter Putzroboter mit Hut, in der Ecke, braun vor Rost. Er sieht aus, als hätte er früher viel zu sagen gehabt. | Ansehen: Piepsi; vor Rätsel 13 |
| W3\_BAS\_MAX\_0805 | Max | Er hat eine Delle im Hut. Und Rost an den Rädern. Er wartet auf etwas, das stärker ist als Öl. | Ansehen: Piepsi, zweites Mal; vor Rätsel 13 |
| W3\_BAS\_MAX\_0810 | Max | Ich schubs ihn an. Er kippt. Ich stell ihn wieder hin. Er hat nichts gemerkt. Hoffe ich. | Benutzen: Piepsi; vor Rätsel 13 |
| W3\_BAS\_MAX\_0820 | Max | Ein Werbeplakat: eine Küchenmaschine mit Blümchenschürze und dem Satz „Ich weiß, was gut für dich ist.“ Das wird noch peinlich. Für sie. | Ansehen: Plakat M.U.T.T.I. |
| W3\_BAS\_MAX\_0825 | Max | Die Küchenmaschine auf dem Plakat lächelt. Küchenmaschinen sollten nicht lächeln. Das ist eine Regel. | Ansehen: Plakat M.U.T.T.I., zweites Mal |
| W3\_BAS\_PIX\_0830 | Pixel | Sie hat „gut für dich“ unterstrichen. Zweimal. // Das macht nur, wer fürchtet, dass keiner zuhört. Ich sage es lieber dreimal, und laut. | Ansehen: Plakat, drittes Mal |
| W3\_BAS\_MAX\_0840 | Max | Zwei Rebellen in Lederjacke essen Nudeln, mit Sonnenbrille, nachts und drinnen. Wie die ihre Nudeln finden, ist mir ein Rätsel. | Ansehen: Rebellen |
| W3\_BAS\_MAX\_0845 | Max | Einer hat seit Minuten eine Nudel im Mundwinkel und tut so, als wär nichts. Ich trau mich nicht, es ihm zu sagen. | Ansehen: Rebellen, zweites Mal |
| W3\_BAS\_REL\_0850 | Rebell | Wir sind der Widerstand. Wir widerstehen. Zum Beispiel dem Drang, die Sonnenbrille abzunehmen. | Reden: Rebell |
| W3\_BAS\_REB\_0860 | Rebellin | Der Kater hat uns erklärt, wie man richtig schläft. Vierzig Minuten lang. Wir haben zugehört. Wir hatten keine Wahl. | Reden: Rebellin |
| W3\_BAS\_MAX\_0870 | Max | Hundekuchen. Knochenförmig. Drüben waren das Kekse. Ich hab die Verwandlung gesehen und glaub's trotzdem nicht. | Ansehen: Hundekuchen im Inventar |
| W3\_BAS\_MAX\_0875 | Max | Hundekuchen. Immer noch. Ich hatte gehofft, beim zweiten Hinsehen wären es wieder Kekse. | Ansehen: Hundekuchen im Inventar, zweites Mal |
| W3\_BAS\_PIX\_0880 | Pixel | Komm mir nicht damit. // Ich weiß, was das ist. Ich weiß, für wen das ist. Und ich weiß, wo du schläfst. | Hundekuchen auf Pixel |
| W3\_BAS\_MAX\_0890 | Max | Drüben ein grüner Code-Schlüssel, hier eine weiße Plastikkarte von Herrn Vier. // Beide öffnen dasselbe, aber nur eins passt in die Hosentasche. | Ansehen: Zugangskarte im Inventar, Realität |
| W3\_BAS\_MAX\_0895 | Max | Herr Vier wollte die Karte wegen der Ecken behalten. Ich hab sie gezählt. Es sind vier. Er hatte recht. | Ansehen: Zugangskarte im Inventar, Realität, zweites Mal |
| W3\_BAS\_MAX\_0900 | Max | Drüben war das eine Rezeptkarte in Schreibschrift, hier ist es ein Glückskeks mit Zettel. Das ergibt sogar Sinn. | Ansehen: Glückskeks im Inventar, Realität |
| W3\_BAS\_PIX\_0910 | Pixel | Ein Keks mit einem Zettel darin. // Die Menschheit hat Jahrtausende gebraucht, um Essen zu erfinden, das einem Ratschläge gibt. Ich hätte lieber Fisch, der schweigt. | Ansehen: Glückskeks, zweites Mal |
| W3\_BAS\_MAX\_0920 | Max | Kabel-Kalle. Headset, Schraubenzieher im Mund, drei Kabel um den Hals. Er flüstert alles, sogar „Willkommen“. | Ansehen: Kalle |
| W3\_BAS\_MAX\_0930 | Max | Der Rebell. Werkzeuggürtel, Sonnenbrille, Nudeln. Ob er blinzelt, kann hinter der Brille keiner sagen. | Ansehen: Rebell |
| W3\_BAS\_MAX\_0940 | Max | Pixel hat meine Kapsel als Heizkissen entdeckt. Den Platz krieg ich nie wieder. | Ansehen: Pixel |
| W3\_BAS\_MAX\_0950 | Max | Die Luke zur Straße. Draußen Regen, Neon und Nudeldampf. Hier drin wenigstens nur Kabel. | Ansehen: Ausgang Unterstadt Straße |
| W3\_BAS\_PIX\_0960 | Pixel | Ein Eimer Wasser. Kalt, voll und viel zu nah an meinen Pfoten. Ich halte Abstand, aus Erfahrung. | Spielfigur Pixel in der Kühlung: Wassereimer ansehen (welt\_3.gd, die Kühlung hat keinen eigenen Szenen-Code) |
| W3\_BAS\_PIX\_0970 | Pixel | Der Schacht zurück in die Basis. Eng und dunkel, aber da hinten ist es wenigstens trocken. | Spielfigur Pixel in der Kühlung: Ausgang zur Basis ansehen (welt\_3.gd) |

## 11. Widerstandsbasis: Rätsel 13, Kalles Morse-Tabelle

Ebene: Realität, Spielfigur Pixel. Die Tasse steht am Tischrand, Piepsi rostet in der Ecke. Pixel wirft die Tasse, der Kaffee läuft in Piepsis Gelenke, Piepsi fährt hoch und spielt zuerst Opas Hologramm ab. Max kann dabei in der Kapsel liegen oder danebenstehen; die Szene läuft gleich.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_PIEP\_PIX\_0010 | Pixel | Eine Tasse. Ein Tischrand. Eine Pfote. // Entscheiden muss ich da nichts, junger Mann. Das ist ein Naturgesetz, und ich bin nur sein bescheidener Vollstrecker. | Spielfigur Pixel: Benutzen Kalles Tasse; Animation Tasse schieben, Blick zum Spieler |
| W3\_PIEP\_KAL\_0020 | Kalle | Nein. Nein, nein, nein. Nicht die … | zu spät |
| W3\_PIEP\_NAR\_0030 | – | Die Tasse kippt. Der Kaffee fließt zäh über den Boden, genau in Piepsis Gelenke. | Szene |
| W3\_PIEP\_KAL\_0040 | Kalle | Das ist kein Kaffee. Das ist Kalle-Kaffee. Da war eine Woche Arbeit drin. | starrt auf die Pfütze |
| W3\_PIEP\_NAR\_0050 | – | Piepsi zuckt. Richtet sich auf. Das Auge leuchtet blau, der Hut springt hoch. | Animation Hochfahren |
| W3\_PIEP\_PIE\_0060 | Piepsi | Piep. Piiiep. Piep-piep-piep. | Pieptöne, wütend |
| W3\_PIEP\_PIX\_0070 | Pixel | Er sagt, du bist ein Idiot. Wörtlich übersetzt. | zu Kalle |
| W3\_PIEP\_KAL\_0080 | Kalle | Du verstehst ihn? |  |
| W3\_PIEP\_PIX\_0090 | Pixel | Er piept, ich bin eine Katze. Wir sprechen beide eine Sprache, die sonst niemand lernen will. Sie besteht hauptsächlich aus Beschwerden. |  |
| W3\_PIEP\_PIE\_0100 | Piepsi | Piep. Piep-piep. Piiiiep. | leiser, Hologramm-Effekt fährt hoch |
| W3\_PIEP\_PIX\_0110 | Pixel | Er sagt: „Ich habe eine Nachricht gespeichert. Seit Jahren. Für einen Max.“ Er hat Max gesagt, als wäre das ein Fehlercode. |  |
| W3\_PIEP\_OPA\_0120 | Opa (Hologramm) | Hilf mir, Max. Du bist meine einzige Hoffnung. Der Kern muss weich bleiben. Außen hart, innen weich. Sonst ist alles verloren. | blau, flackernd, kniend, Funk-Filter |
| W3\_PIEP\_OPA\_0130 | Opa (Hologramm) | Und wenn du schon unterwegs bist … | Aufnahme bricht ab, Rauschen |
| W3\_PIEP\_MAX\_0140 | Max | Das war Opa. In Blau und auf den Knien, seit Jahren gespeichert. Wie kommt Opa bitte in einen Putzroboter im Jahr 2099? | aus der Kapsel oder daneben |
| W3\_PIEP\_PIX\_0150 | Pixel | Er war schon einmal hier, das riecht man an der Nachricht. Kuchen und schlechtes Gewissen. Typisch für deinen Großvater. | Andeutung Finale |
| W3\_PIEP\_MAX\_0160 | Max | „Der Kern muss weich bleiben.“ Das klingt nach Weltrettung mit Backanleitung. | Notizbuch: Opas Nachricht |
| W3\_PIEP\_PIE\_0170 | Piepsi | Piep-piep. Piep. | druckt eine laminierte Tabelle aus |
| W3\_PIEP\_PIX\_0180 | Pixel | Er sagt: „Hier. Die Tabelle. Und nennt mich nie wieder Eimer.“ Niemand hat ihn Eimer genannt. Er ist nachtragend. Ich mag ihn. |  |
| W3\_PIEP\_KAL\_0190 | Kalle | Die Morse-Tabelle! Ich sortier sie kurz. Nach Miau-Länge. Nein, nach Tonhöhe. Nein. So, fertig. Ich hab sie nie gebraucht. | sortiert dreimal um; Inventar: Morse-Tabelle (Max' Inventar, auch wenn Max in der Kapsel liegt) |
| W3\_PIEP\_PIX\_0200 | Pixel | Du hast gerade drei Minuten lang eine Tabelle sortiert, die du angeblich nie gebraucht hast. |  |
| W3\_PIEP\_KAL\_0210 | Kalle | Aus Respekt. Vor der Tabelle. | flüstert |
| W3\_PIEP\_MAX\_0220 | Max | Zwei Spalten mit Pfotenabdrücken. Kurz, lang, kurz-kurz. // „Miau“ heißt E. „Miiiau“ heißt T. „Thunfisch“ heißt Thunfisch. Das steht wirklich da. | Ansehen: Morse-Tabelle im Inventar |
| W3\_PIEP\_MAX\_0225 | Max | Ganz unten, klein: „Schnurren heißt OK.“ Kalle hat sogar ans Schnurren gedacht und die Tabelle dann trotzdem verloren. | Ansehen: Morse-Tabelle im Inventar, zweites Mal |
| W3\_PIEP\_MAX\_0230 | Max | Piepsi. Weiß, rund, Hut, drei Räder. Wie ein Eimer mit Karriere. Sag ich ihm aber nicht. | Ansehen: Piepsi, nach Rätsel 13 |
| W3\_PIEP\_MAX\_0235 | Max | Er fährt einen kleinen Kreis, wenn er sich freut. Gerade fährt er drei. | Ansehen: Piepsi, nach Rätsel 13, zweites Mal |
| W3\_PIEP\_PIE\_0240 | Piepsi | Piiiep. | Benutzen: Piepsi, nach Rätsel 13 |
| W3\_PIEP\_PIX\_0250 | Pixel | Er sagt: „Fass mich nicht an.“ Ein Piep, eine ganze Haltung. // Ich lerne gerade sehr viel von ihm, und das sage ich nicht oft über jemanden aus Blech. | nach 0240 |
| W3\_PIEP\_PIX\_0260 | Pixel | Ich werfe nichts vom Tisch, was nicht am Rand steht. Ich habe Regeln. // Genau genommen habe ich eine einzige, und es ist diese. Sie hat sich bisher bestens bewährt. | Spielfigur Pixel: Benutzen Tisch ohne Tasse |
| W3\_PIEP\_MAX\_0270 | Max | Ich könnt sie runterwerfen. Aber bei mir wär's Absicht. Pixel kann das besser. | Benutzen: Kalles Tasse als Max; vor Rätsel 13 |
| W3\_PIEP\_KAL\_0280 | Kalle | Ich mach mir neuen Kaffee. Der braucht eine Woche. Ich sag Bescheid, wenn er steht. Er steht dann wirklich. | Reden: Kalle, nach Rätsel 13 |
| W3\_PIEP\_MAX\_0290 | Max | Eine Kaffeepfütze, die nicht wegläuft. Sie denkt noch darüber nach. | Ansehen: Kaffeepfütze |
| W3\_PIEP\_MAX\_0295 | Max | Die Pfütze hat jetzt eine Haut. Kalles Kaffee lebt. | Ansehen: Kaffeepfütze, zweites Mal |

## 12. Laboreingang: Rätsel 8, Hausmeister Modell 08/15

Ebene: Realität, von Anfang an erreichbar. Der Roboter wischt vor der Panzertür in langsamen Kreisen und sucht Sahra Konner. Er spricht blechern, übertrieben höflich und mit österreichischer Wortwahl. Mit dem Olivenöl aus Welt 2 wird er ein Freund. Nach Rätsel 8 und mit der Zugangskarte (Rätsel 12) öffnet sich die Tür, Kalle legt die Leitung (Rätsel 9, Teil a).

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_EING\_HAU\_0010 | Modell 08/15 | Servus, Bursche, habe die Ehre. Den Boden bitte nicht betreten, der ist frisch. Alles hier ist frisch. Ich wische seit neunzehn Jahren. | Reden: Hausmeister, erstes Mal; verbeugt sich |
| W3\_EING\_MAX\_0020 | Max | Hi. Ich müsste da mal durch. | zeigt auf die Panzertür |
| W3\_EING\_HAU\_0030 | Modell 08/15 | Da kommt leider niemand durch, Bursche, bitte vielmals um Entschuldigung. // Außer mit Karte, gell, und außer der Frau Sahra Konner. Die such ich. Hast du sie vielleicht gesehen? |  |
| W3\_EING\_MAX\_0040 | Max | Wer ist Sahra Konner? | Option Hausmeister |
| W3\_EING\_HAU\_0050 | Modell 08/15 | Das weiß ich leider nicht, Bursche. Es steht halt so auf meinem Auftragszettel: „Sahra Konner finden.“ // Und darunter: „Boden wischen.“ Den zweiten Punkt hätte ich erledigt, bitte sehr. |  |
| W3\_EING\_PIX\_0060 | Pixel | Ein Roboter, der neunzehn Jahre lang den zweiten Punkt erledigt hat, weil der erste zu schwer war. So arbeite ich auch, nur mit mehr Schlaf. |  |
| W3\_EING\_MAX\_0070 | Max | Was heißt 08/15? | Option Hausmeister |
| W3\_EING\_HAU\_0080 | Modell 08/15 | Meine Baureihe, Bursche. Man hat sehr viele von uns gebaut, alle gleich und keiner was Besonderes, das muss man ehrlich sagen. // Ich bin der mit dem Wischmopp. Also: alle. |  |
| W3\_EING\_PIX\_0090 | Pixel | 08/15 heißt Standard, Dutzendware. So nannte man früher Dinge, die genau das taten, was man von ihnen erwartete, und sonst nichts. // Und er trägt es auf der Brust wie einen Orden. | Kaskade; Erklärung des Ausdrucks laut Glossar |
| W3\_EING\_MAX\_0100 | Max | Kannst du mich reinlassen? | Option Hausmeister |
| W3\_EING\_HAU\_0110 | Modell 08/15 | Ohne Karte läuft leider nichts, Bursche. Mit Karte und wenn Punkt eins erledigt ist, aber sehr gern, dann halt ich dir sogar die Tür auf. // Ich halte alle Türen. Das ist der dritte Punkt auf meinem Zettel. |  |
| W3\_EING\_MAX\_1050 | Max | Und was steht unter Punkt eins und zwei? |  |
| W3\_EING\_HAU\_1060 | Modell 08/15 | Erstens Sahra Konner finden. Zweitens wischen. Drittens Türen halten. // Ich bin seit neunzehn Jahren bei Punkt zwei. Punkt eins hebe ich mir auf. |  |
| W3\_EING\_MAX\_0120 | Max | Warum quietschst du? | Option Hausmeister (bleibt) |
| W3\_EING\_HAU\_0130 | Modell 08/15 | Meine Gelenke, bitte vielmals um Verzeihung. Neunzehn Jahre Wischen und kein Tropfen Öl. // Die Ölkanne in meiner Brusttasche ist leer, seit ich denken kann. Und ich denke seit neunzehn Jahren. | Hinweis Olivenöl |
| W3\_EING\_MAX\_1070 | Max | Neunzehn Jahre ohne Öl. Ich schau mal, was ich in der Tasche habe. |  |
| W3\_EING\_HAU\_1080 | Modell 08/15 | Das sagen alle, Bursche, nichts für ungut. Und dann gehen s' wieder. |  |
| W3\_EING\_MAX\_1083 | Max | Ich komm wieder. Wirklich. |  |
| W3\_EING\_HAU\_1086 | Modell 08/15 | Das ist mein Satz, Bursche. Aber ich leihe ihn dir gern. Bring ihn sauber zurück. |  |
| W3\_EING\_MAX\_0140 | Max | Ich geh dann mal. | Option Hausmeister, beendet das Gespräch |
| W3\_EING\_HAU\_0150 | Modell 08/15 | Pfiat di, Bursche. Ich komme wieder. Also: Ich bleibe hier. Aber es klingt besser so. | wischt weiter |
| W3\_EING\_MAX\_0160 | Max | Das ist nicht der Junge, den du suchst. | Benutzen: Hausmeister (Gedankentrick); Animation Handbewegung, ernstes Gesicht |
| W3\_EING\_HAU\_0170 | Modell 08/15 | Ich bin ein Hausmeister. Ich suche nur Dreck. | trocken |
| W3\_EING\_PIX\_0180 | Pixel | Du hast gerade mit der Hand gewedelt und einen Roboter angelogen. Ich habe es gesehen. // Ich werde es wieder sehen, in meinen Träumen, und ich werde jedes Mal lachen. | nach 0170 |
| W3\_EING\_PIX\_0185 | Pixel | Er quietscht noch. Und du hast Öl in der Tasche. | Telefonbuchseite auf Hausmeister; mit Olivenöl, vor dem Ölen (einmal, die Seite bleibt bei Max) |
| W3\_EING\_MAX\_0190 | Max | Hier. Sahra Konner. Siebenundvierzig Stück, mit Adresse. | Telefonbuchseite auf Hausmeister; Lösung |
| W3\_EING\_HAU\_0200 | Modell 08/15 | Siebenundvierzig. Siebenundvierzig Sahra Konners. Bursche, das ist der schönste Tag meines Betriebslebens. | nimmt die Seite mit beiden Händen |
| W3\_EING\_HAU\_0210 | Modell 08/15 | Ich besuch sie alle, eine nach der anderen, ganz höflich, wie es sich gehört. // Ich läute, ich frage nach, und jede kriegt einen sauberen Eingang. | rollt los, Richtung Straße |
| W3\_EING\_HAU\_0220 | Modell 08/15 | Pfiat euch. Ich komme wieder. Diesmal stimmt es. | im Abgehen |
| W3\_EING\_PIX\_0230 | Pixel | Er ist glücklich. Ein Roboter hat eine Liste bekommen und ist glücklich. // Ich habe auch eine Liste, und ich bin es nicht. Auf meiner fehlt Thunfisch, und das spürt man. | nach 0220 |
| W3\_EING\_MAX\_0240 | Max | Hier, für deine Gelenke: Olivenöl. Aus einer Welt, in der die Leute Sport für eine gute Idee hielten. | Olivenöl auf Hausmeister; nur wenn Olivenöl in der Reisetasche |
| W3\_EING\_HAU\_0250 | Modell 08/15 | … Bursche. Das ist … Ich höre nichts. Ich höre kein Quietschen. Zum ersten Mal seit neunzehn Jahren höre ich mich selbst nicht. | dreht einen Arm, kein Geräusch |
| W3\_EING\_HAU\_0260 | Modell 08/15 | Bursche, ich schreib dich auf meinen Zettel. Als Freund. Ganz oben, noch vor dem Wischen. Und wennst mich brauchst, komm ich. Habe die Ehre. | Schalter W3\_FREUND\_0815 gesetzt; Errungenschaft Freund 08/15 |
| W3\_EING\_PIX\_0270 | Pixel | Ich habe es beim Packen gesagt: für alles, was quietscht, auch für Blechköpfe. | nach 0260 |
| W3\_EING\_MAX\_0280 | Max | Ohne Öl quietscht er bei jedem Servus, und er merkt's nicht mal. Ich hör schon gar nicht mehr hin. Doch, tu ich. | Ansehen: Hausmeister; ohne Olivenöl in der Tasche |
| W3\_EING\_MAX\_0285 | Max | Er quietscht bei jedem Wischen. Ich krieg davon Gänsehaut bis in die Zähne. | Ansehen: Hausmeister, zweites Mal; ohne Olivenöl in der Tasche |

### Ansehen und Benutzen am Laboreingang

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_EING\_MAX\_0310 | Max | Eine runde Panzertür im Beton. Sieht aus wie der Eingang zu einem Tresor, in dem jemand sein Lieblingsrezept aufbewahrt. | Ansehen: Panzertür, zu |
| W3\_EING\_MAX\_0315 | Max | Ich klopfe. Es klingt, als würde ich gegen einen Berg klopfen, und der Berg macht nicht auf. | Ansehen: Panzertür, zu, zweites Mal |
| W3\_EING\_MAX\_0320 | Max | Zu, natürlich. Ich klopfe. Es hallt. Sonst nichts. | Benutzen: Panzertür ohne Karte |
| W3\_EING\_MAX\_0330 | Max | Ein Kartenleser mit rotem Lämpchen. Rot heißt hier wie überall: Nein, aber freundlich. | Ansehen: Kartenleser |
| W3\_EING\_MAX\_0335 | Max | Das Lämpchen leuchtet rot. Es hat so lange Nein gesagt, dass es Ja wahrscheinlich nachschlagen muss. | Ansehen: Kartenleser, zweites Mal |
| W3\_EING\_MAX\_0340 | Max | Ich halt meine Hand mit dem Stempel dran. „Mensch, vorläufig.“ Der Leser denkt nach. Rot. Der will offenbar eine richtige Karte. | Benutzen: Kartenleser ohne Karte |
| W3\_EING\_MAX\_0350 | Max | Die Karte rein. Grün. Die Tür rollt zur Seite wie ein sehr langsamer Vorhang. | Zugangskarte auf Kartenleser; nach Rätsel 8; Tür öffnet sich, die Karte bleibt im Leser |
| W3\_EING\_HAU\_0360 | Modell 08/15 | Bitte vielmals, Bursche, aber auch mit Karte: zuerst Sahra Konner. So steht's auf meinem Zettel. | Zugangskarte auf Kartenleser; vor Rätsel 8 |
| W3\_EING\_MAX\_0370 | Max | Dahinter ist gar kein Labor, nur eine Wand mit leuchtenden Buchsen und einem dicken Kabel. Ins Labor komm ich wohl nur über die Leitung. | Ansehen: geöffnete Tür, Datenanschlüsse; Panzertür offen |
| W3\_EING\_MAX\_0375 | Max | Die Buchsen leuchten im Takt, als würde das Labor durch die Kabel atmen. Ich muss da rein, also irgendwie in die Kabel. | Ansehen: geöffnete Tür, Datenanschlüsse, zweites Mal; Panzertür offen |
| W3\_EING\_MAX\_0377 | Max | Ein Anschluss, so groß wie ein Kühlschrank. Jede Buchse hat ein Etikett, und auf allen steht: „Labor“. Sehr hilfreich. | Ansehen: Datenanschluss |
| W3\_EING\_KAL\_0380 | Kalle | Bin da! Trommel dabei, achtzig Meter, also, achtundsiebzig, zwei Knoten, die halten, glaub ich. Reicht bis zu deiner Kapsel. | Benutzen: Datenanschluss; vor Rätsel 9a; Kalle kommt mit Kabeltrommel |
| W3\_EING\_KAL\_0390 | Kalle | Fertig. Ich zapf unterwegs noch den Lautsprecher der KI an, dann hörst du den Kater auch da drin. // Ich tu dir keinen Gefallen damit. Ich weiß. | Leitung liegt; Schalter W3\_LEITUNG\_LABOR; Pixel im Labor hörbar |
| W3\_EING\_PIX\_0400 | Pixel | Er hat mich in eine Weltherrschafts-KI eingespeist. Ich werde ihr Lautsprecher sein. // Ich war schon Schlimmeres. Ich war heute schon mehrmals nass. |  |
| W3\_EING\_MAX\_0410 | Max | Jetzt zurück zur Kapsel, hinlegen, aufwachen im Labor. Mein Lebenslauf wird immer komischer. | nach 0390 |
| W3\_EING\_MAX\_0415 | Max | Kalles Kabel steckt fest drin. Ich zieh nicht dran. Achtzig Meter Hoffnung reißt man nicht einfach raus. | Benutzen: Datenanschluss, nach Rätsel 9a |
| W3\_EING\_MAX\_0420 | Max | Ein Wischeimer. Das Wasser darin ist sauberer als alles, was ich heute getrunken hab. | Ansehen: Wischeimer |
| W3\_EING\_PIX\_0430 | Pixel | Wasser in einem Eimer, am Boden, trinkbar. // Das ist die erste zivilisierte Einrichtung dieser Welt, und ausgerechnet ein Roboter hat sie aufgestellt. | Ansehen: Wischeimer, zweites Mal |
| W3\_EING\_MAX\_0440 | Max | Ich nehm den Eimer nicht mit. Der Roboter würde es merken. Und er würde es höflich merken, das ist das Schlimmste. | Benutzen: Wischeimer |
| W3\_EING\_MAX\_0450 | Max | Eine Pinnwand mit Testergebnissen. Hunderte Zettel, alle mit Noten und alle mit einer Spalte für Kuchen. Die Kuchen-Spalte ist leer. | Ansehen: Pinnwand |
| W3\_EING\_PIX\_0460 | Pixel | Testperson 47: „Sehr gut, aber zu wenig Kuchen verlangt.“ | Ansehen: Pinnwand, zweites Mal |
| W3\_EING\_MAX\_0470 | Max | Testperson 12: „Hat nach dem Kuchen gefragt. Wurde zurückgesetzt.“ // Testperson 33: „Hat nicht nach dem Kuchen gefragt. Wurde zurückgesetzt.“ Fair. | Ansehen: Pinnwand, drittes Mal |
| W3\_EING\_MAX\_0480 | Max | Gelb-schwarze Streifen am Boden. Sie sagen: Achtung. Wovor, sagen sie nicht, und das nennt man dann Design. | Ansehen: Warnstreifen |
| W3\_EING\_MAX\_0485 | Max | Ich stell mich auf einen gelben Streifen. Nichts passiert. Dann auf einen schwarzen. Auch nichts. Ziemlich enttäuschend für so viel Warnung. | Ansehen: Warnstreifen, zweites Mal |
| W3\_EING\_MAX\_0490 | Max | Eine Lampe an der Decke, und daneben tropft es. // Der Roboter wischt hier seit Jahren, und es tropft immer noch. Ich glaub, die zwei sind inzwischen verheiratet. | Ansehen: Deckenlampe |
| W3\_EING\_MAX\_0495 | Max | Der Tropfen fällt genau neben den Eimer, und zwar jedes Mal. Ich bin mir sicher, er macht das mit Absicht. | Ansehen: Deckenlampe, zweites Mal |
| W3\_EING\_MAX\_0500 | Max | Ein Gang unter der Stadt. Hinter mir Neon, vor mir Beton. Die Stadt hat einen Keller, und der Keller hat eine Tür. | Ansehen: Gang |
| W3\_EING\_MAX\_0505 | Max | Irgendwo hinten summt etwas. Groß und geduldig. Wie ein Kühlschrank, der die Welt regiert. | Ansehen: Gang, zweites Mal |
| W3\_EING\_MAX\_0507 | Max | Ich geh ein paar Schritte rein. Beton, Rohre, noch mehr Beton. Der Gang hört nicht auf, also hör ich auf. | Benutzen: Gang |
| W3\_EING\_MAX\_0510 | Max | Der Roboter ist weg, aber der Boden ist noch nass. Er hat es bis zum Schluss ernst gemeint. | Ansehen: Platz des Hausmeisters, nach Rätsel 8 |
| W3\_EING\_MAX\_0515 | Max | Am Boden ist noch der letzte Kreis vom Wischen zu sehen. Perfekt rund. Er hat sogar im Gehen noch gewischt. | Ansehen: Platz des Hausmeisters, nach Rätsel 8, zweites Mal |
| W3\_EING\_MAX\_0520 | Max | Er wischt in Kreisen. Immer in Kreisen. Wenn er jemals eine Gerade wischt, ist etwas passiert. | Ansehen: Hausmeister, vor Rätsel 8; mit Olivenöl |
| W3\_EING\_PIX\_0525 | Pixel | Er wischt im Kreis, und ich laufe im Kreis, bevor ich mich hinlege. // Wir haben kein Wort gewechselt, und trotzdem ist er mir sympathischer als die meisten, die reden. | Ansehen: Hausmeister, vor Rätsel 8, zweites Mal; mit Olivenöl |
| W3\_EING\_MAX\_0530 | Max | Thunfisch für einen Roboter. Er würde die Dose höflich annehmen und höflich nicht wissen, was tun. | Thunfischdose auf Hausmeister |
| W3\_EING\_HAU\_0540 | Modell 08/15 | Ein Keks mit Zettel. Steht da Sahra Konner drauf? Nein? Dann wische ich die Krümel weg, bevor sie fallen. | Glückskeks auf Hausmeister |
| W3\_EING\_MAX\_0550 | Max | Hundekuchen für einen Hausmeister? Er hat keinen Hund, er hat einen Mopp, und der Mopp isst nichts. | Hundekuchen auf Hausmeister |
| W3\_EING\_MAX\_0560 | Max | Kalle mit einer Kabeltrommel, die größer ist als er. Er flüstert mit ihr. Ich glaube, sie hört zu. | Ansehen: Kalle |
| W3\_EING\_MAX\_0570 | Max | Pixel beobachtet den Mopp. Der Mopp beobachtet ihn nicht. Das ärgert ihn. | Ansehen: Pixel |
| W3\_EING\_MAX\_0580 | Max | Zurück zur Straße. Hinter mir wird gewischt, vor mir geregnet. | Ansehen: Ausgang Unterstadt Straße |

## 13. Nudelbude: Rätsel 12, die vierte Zutat

Ebene: Realität, nach der roten Pastille. Omas Rezeptkarte ist beim Sprung in die Realität ein Glückskeks geworden. Herr Vier bricht ihn auf, kocht weinend die perfekte Suppe und gibt Max die Zugangskarte.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_SUPP\_MAX\_0010 | Max | Herr Vier. Ich hab hier einen Keks. Mit Zettel. Ich glaube, der ist für dich. | Glückskeks auf Herrn Vier |
| W3\_SUPP\_VIE\_0020 | Herr Vier | Ein Glückskeks. Vier Ecken? Nein. Zwei. Zwei ist eine halbe … | bricht ihn auf |
| W3\_SUPP\_VIE\_0030 | Herr Vier | … | liest den Zettel, Pause |
| W3\_SUPP\_VIE\_0040 | Herr Vier | Das ist sie. Die vierte Zutat. Elf Jahre. Elf. Und sie stand in einem Keks. | Stimme bricht |
| W3\_SUPP\_MAX\_0050 | Max | Was ist es? |  |
| W3\_SUPP\_VIE\_0060 | Herr Vier | Das sage ich nicht. Ein Koch, der seine vierte Zutat verrät, hat nur noch drei. | beginnt zu kochen, weint in den Topf; Animation weinend kochen |
| W3\_SUPP\_PIX\_0070 | Pixel | Er weint in die Suppe. Salz. Die vierte Zutat ist Salz. Das hätte ich ihm vor elf Jahren sagen können. Ich war nicht da. Das ist sein Pech. |  |
| W3\_SUPP\_VIE\_0080 | Herr Vier | Es ist nicht Salz. | ohne sich umzudrehen |
| W3\_SUPP\_PIX\_0090 | Pixel | Es ist ein bisschen Salz. |  |
| W3\_SUPP\_VIE\_0100 | Herr Vier | Hier. Die perfekte Suppe. Vier Zutaten. Vier Minuten. Vier Tränen. Ich habe mitgezählt. | stellt die Schale hin |
| W3\_SUPP\_MAX\_0110 | Max | Die ist … wirklich gut. Ich könnte fast reinweinen. Ich sag's nur, ich mach's nicht. | isst |
| W3\_SUPP\_WEI\_0120 | Weinender Mann | Siehst du? SIEHST DU? | vom Nachbarhocker, weint lauter |
| W3\_SUPP\_VIE\_0130 | Herr Vier | Und das hier. Lag im Leergut aus dem Labor, die beliefere ich. Weiße Karte, vier Ecken. // Ich wollte sie behalten, wegen der Ecken. Aber du hast sie verdient. | reicht die Zugangskarte; Inventar: Zugangskarte |
| W3\_SUPP\_MAX\_0140 | Max | Eine Zugangskarte fürs Labor. Aus einer Nudelbude. Das Sicherheitskonzept dieser Stadt ist eine Suppe. |  |
| W3\_SUPP\_PIX\_0150 | Pixel | Vier Ecken. Er hätte sie fast wegen ihrer Form behalten. // Das respektiere ich. Ich habe selbst einmal einen Karton drei Jahre lang behalten, nur wegen seiner Ecken. |  |
| W3\_SUPP\_VIE\_0160 | Herr Vier | Komm wieder. Die Suppe gibt es jetzt jeden Tag. Vier Portionen. Eine für dich, wenn du willst. | Reden: Herr Vier, nach Rätsel 12 |
| W3\_SUPP\_MAX\_0170 | Max | Hundekuchen in der Suppe? Er würde mir nie wieder in die Augen sehen. Mit Recht. | Hundekuchen auf Herrn Vier |
| W3\_SUPP\_MAX\_0180 | Max | Thunfisch hat er schon abgelehnt. Er sagt, Thunfisch ist „drei mit Flossen“. Ich weiß nicht, was das heißt. | Thunfischdose auf Herrn Vier |
| W3\_SUPP\_VIE\_0190 | Herr Vier | Ein Ordner. Papier. Ich koche keine Akten. Akten haben zu viele Seiten. | Schmidts Akte auf Herrn Vier |
| W3\_SUPP\_MAX\_0200 | Max | Die Rezeptkarte ist jetzt ein Keks. Drüben hab ich sie gelesen, hier könnte ich sie essen. Ich lass beides. | Ansehen: Glückskeks; nach Rätsel 4 |

## 14. Labor, Testkammer 1: Ankunft, Portalgerät und Bodenschalter

Ebene: Labor (abgeschottete Simulation). Max wacht nach dem Hinlegen in der Kapsel hier auf. Pixel spricht aus M.U.T.T.I.s Deckenlautsprecher, den Kalle angezapft hat; M.U.T.T.I. spricht aus demselben Lautsprecher und findet das unhöflich. Budget Kammer 1: zwei Tausche, einer nötig. Eigenschaften in der Code-Sicht: Bernd \[schwer\] \[treu\]; Max \[leicht\] \[müde\]; Bodenschalter \[ungedrückt\]; Pappkuchen \[Pappe\] \[ehrlich\]; Ausgangstür \[zu\].

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_KAM1\_NAR\_0010 | – | Weiß. Überall weiß. Max steht in einer Kammer aus Platten, die alle gleich aussehen. // Ein roter Knopf im Boden. Eine Tür. Ein Lautsprecher. | Szene; Labor-Musik |
| W3\_KAM1\_MUT\_0020 | M.U.T.T.I. | Hallo, Testperson. Willkommen im Programm für dein eigenes Bestes. // Ich bin M.U.T.T.I. Ich weiß, was gut für dich ist. Das steht auch auf meinem Plakat. | aus dem Lautsprecher, süß und metallisch |
| W3\_KAM1\_MAX\_0030 | Max | Sie klingt wie die Schulsekretärin, nur mit Laser. |  |
| W3\_KAM1\_PIX\_0040 | Pixel (aus dem Lautsprecher) | Ich höre alles, seit Kalle mich in die Decke gesteckt hat. Betrachte mich als Gewissen dieser Kammer, wenn auch als ein schläfriges. |  |
| W3\_KAM1\_MUT\_0050 | M.U.T.T.I. | In meinem Lautsprecher ist eine Katze. Das ist unhöflich. Ich ignoriere sie. Zu deinem Besten. |  |
| W3\_KAM1\_MUT\_0060 | M.U.T.T.I. | Nach jedem Test gibt es Kuchen. Das ist Regel 2. Ich halte mich an Regeln. Du wirst das noch schätzen lernen. |  |
| W3\_KAM1\_MAX\_0070 | Max | Ein Gerät an der Wand. Weiß, Griff, orangefarbene Spitze. Es sieht aus, als dürfte ich es nicht anfassen. Also fasse ich es an. | Ansehen: Portalgerät in der Halterung |
| W3\_KAM1\_MAX\_0075 | Max | Auf dem Griff steht „Eigentum des Labors“. Und darunter, gekritzelt: „Viel Glück“. | Ansehen: Portalgerät in der Halterung, zweites Mal |
| W3\_KAM1\_MAX\_0080 | Max | Ich zieh's aus der Halterung. Es summt. Es hat einen Abzug. Ich hab zu viele Spiele gespielt, um nicht zu wissen, was jetzt kommt. | Nehmen: Portalgerät |
| W3\_KAM1\_NAR\_0090 | – | Max drückt ab. Ein schimmerndes rundes Loch öffnet sich in der Wand. // Dahinter: Opas Wohnzimmer. Opa auf dem Sofa, Teetasse in der Hand. | Benutzen: Portalgerät; Portal-Effekt, eine Sekunde |
| W3\_KAM1\_OPA\_0100 | Opa | Hast du an die Milch gedacht? | durch das Portal, schaut auf |
| W3\_KAM1\_POR\_0110 | Portalgerät | Batterie leer. Bitte AA-Batterie einlegen. | drei Pieptöne, Portal schließt sich |
| W3\_KAM1\_MAX\_0120 | Max | … Das war Opa. Im Wohnzimmer. Eine Sekunde. Und das Erste, was er fragt, ist Milch. | starrt auf die Wand |
| W3\_KAM1\_PIX\_0130 | Pixel (aus dem Lautsprecher) | Hätten wir doch bloß eine Ewige Energiezelle. | seufzt |
| W3\_KAM1\_MAX\_0140 | Max | Das Ding ist tot. Eine Sekunde Portal, dann Batteriewarnung. Das kenn ich von meinem Handy, und da hasse ich es auch. | Portalgerät bleibt im Inventar, leer |
| W3\_KAM1\_MUT\_0150 | M.U.T.T.I. | Das Gerät war ein Geschenk. Die Batterie nicht. Man muss Prioritäten setzen. Zu deinem Besten. |  |
| W3\_KAM1\_MUT\_0160 | M.U.T.T.I. | Kammer eins. Der Bodenschalter öffnet die Tür. Er braucht Gewicht. Du bringst keines mit. Das war nicht persönlich gemeint. Doch. |  |
| W3\_KAM1\_BER\_0170 | Bernd | … | schwebt heran, Wackelaugen, Smiley-Aufkleber |
| W3\_KAM1\_MUT\_0180 | M.U.T.T.I. | Das ist dein Begleitwürfel. Er heißt Bernd. Er wird dich nie verlassen. Es sei denn, du lässt ihn. Dann ist es deine Schuld. |  |
| W3\_KAM1\_MAX\_0190 | Max | Hi, Bernd. |  |
| W3\_KAM1\_PIX\_0200 | Pixel (aus dem Lautsprecher) | Du hast einen Würfel begrüßt. Mit Namen. Mich hast du in drei Welten nie mit Namen begrüßt. // Ich merke mir Dinge. Ich merke mir dieses Ding. | Kaskade; eifersüchtig |

### Ansehen, Benutzen und Tausche in Kammer 1

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_KAM1\_MAX\_0310 | Max | Ein großer roter Knopf im Boden, der Gewicht will. Ich bin so ziemlich das Gegenteil von Gewicht, ich bin Sofa-Durchschnitt. | Ansehen: Bodenschalter |
| W3\_KAM1\_MAX\_0315 | Max | Ich stell mich drauf und hüpfe. Nichts. Der Knopf hat eindeutig höhere Ansprüche als ich. | Ansehen: Bodenschalter, zweites Mal |
| W3\_KAM1\_MAX\_0320 | Max | Ich stell mich drauf. Nichts. Für einen Bodenschalter bin ich Luft. | Benutzen: Bodenschalter, vor dem Tausch |
| W3\_KAM1\_MAX\_0325 | Max | Der Schalter hat seine Arbeit getan. Die Tür ist offen, und Bernd schmollt an der Decke. | Benutzen: Bodenschalter, nach dem Tausch |
| W3\_KAM1\_MAX\_0330 | Max | Bernd. Grauer Würfel, Wackelaugen, Smiley. Er schwebt. In der Code-Sicht steht: „schwer“. Ein schwebender Würfel ist schwer. Klar. | Ansehen: Bernd |
| W3\_KAM1\_MAX\_0335 | Max | Auf seiner Seite ist ein Herz. Ich soll ihn bestimmt nicht liebhaben. Zu spät. | Ansehen: Bernd, zweites Mal |
| W3\_KAM1\_MAX\_0340 | Max | Ich schieb ihn zum Schalter. Er schwebt zurück. Ich schieb ihn wieder. Er schwebt zurück. Bernd hat Prinzipien. | Benutzen: Bernd auf Bodenschalter, vor dem Tausch |
| W3\_KAM1\_MUT\_0350 | M.U.T.T.I. | Der Würfel steht nicht auf Schaltern. Er begleitet. Lies die Stellenbeschreibung. | nach 0340 |
| W3\_KAM1\_MAX\_0360 | Max | Ein Kuchen in der Ecke. Aus Pappe. Mit aufgemalter Kerze. Wenigstens ist er ehrlich. | Ansehen: Pappkuchen |
| W3\_KAM1\_PIX\_0365 | Pixel (aus dem Lautsprecher) | Ein Kuchen aus Pappe, sagst du. // Das ist das Grausamste, was man einem Tier mit einer so feinen Nase wie meiner erzählen kann. Ich protestiere. Schriftlich, später. | Ansehen: Pappkuchen, zweites Mal |
| W3\_KAM1\_MAX\_0370 | Max | Ich tipp dagegen. Er kippt um. Auf der Rückseite steht: „Kuchen (symbolisch)“. | Benutzen: Pappkuchen |
| W3\_KAM1\_PIX\_0380 | Pixel (aus dem Lautsprecher) | Pappe. Nicht mal Hundekuchen-Niveau. Ich wusste nicht, dass es darunter noch etwas gibt. | nach 0370 |
| W3\_KAM1\_MAX\_0390 | Max | Eine Ausgangstür. Zu. Sie geht auf, wenn der Schalter gedrückt ist. Das weiß ich, weil M.U.T.T.I. es gesagt hat. Zu meinem Besten. | Ansehen: Ausgangstür, zu |
| W3\_KAM1\_MAX\_0395 | Max | Auf der Tür steht „Ausgang“. Sie meint es ernst. Nur eben nicht jetzt. | Ansehen: Ausgangstür, zu, zweites Mal |
| W3\_KAM1\_MAX\_0400 | Max | Ein runder Lautsprecher an der Decke. Aus ihm kommen eine KI und ein Kater. Keiner von beiden lässt den anderen ausreden. | Ansehen: Lautsprecher |
| W3\_KAM1\_MAX\_0405 | Max | Der Lautsprecher knackt, bevor jemand redet. Ich zucke jedes Mal. Er weiß das. | Ansehen: Lautsprecher, zweites Mal |
| W3\_KAM1\_MAX\_0410 | Max | Weiße Platten, quadratisch, hundert Stück, alle gleich. Wer hier arbeitet, träumt bestimmt in Kacheln. | Ansehen: Wandplatten |
| W3\_KAM1\_MAX\_0415 | Max | Eine Platte hat einen Fingerabdruck. Einen einzigen. Jemand war vor mir hier, und er hat gelebt. | Ansehen: Wandplatten, zweites Mal |
| W3\_KAM1\_MAX\_0420 | Max | Eine leere Halterung. Da hing das Portalgerät. Eine Sekunde Opa, und dann das hier. | Ansehen: Halterung, nach dem Portal |
| W3\_KAM1\_MAX\_0425 | Max | Ich häng meine Hand in die Halterung. Passt. Hilft aber nichts. | Ansehen: Halterung, nach dem Portal, zweites Mal |
| W3\_KAM1\_MAX\_0426 | Max | Die Tür, durch die ich reingekommen sein müsste. Dahinter nur Weiß. Ich bin über die Kapsel hier, nicht zu Fuß. | Ansehen: Eingang |
| W3\_KAM1\_MAX\_0428 | Max | Ich geh einen Schritt ins Weiß. Nichts. Kein Boden, kein Flur. Ich geh lieber zurück, bevor das Weiß mich bemerkt. | Benutzen: Eingang |
| W3\_KAM1\_MAX\_0430 | Max | An mir steht „leicht“, in grün. Ich nehm das mal als Kompliment, auch wenn's nur von einem Etikett kommt. | Code-Sicht: Max ansehen |
| W3\_KAM1\_NAR\_0440 | – | Bernd steigt langsam auf. Max' Sneaker drücken Rillen in den Boden. | Code-Sicht: Lösung |
| W3\_KAM1\_MAX\_0450 | Max | Oh. Ich bin … schwer. Meine Sneaker machen Rillen. So fühlt sich Bernd also die ganze Zeit. | nach dem Tausch; auf den Schalter stellt sich Max erst mit dem nächsten Klick |
| W3\_KAM1\_NAR\_0460 | – | Klick. Die Tür gleitet auf. Bernd dreht sich weg und schwebt beleidigt zur Decke. | Max stellt sich nach dem Tausch schwer auf den Bodenschalter (R5-W3-07); Animation Bernd beleidigt; Jingle |
| W3\_KAM1\_MAX\_0470 | Max | Bernd. Bernd, ich hab's nicht so gemeint. Ich brauchte nur dein Gewicht. … Das klang falsch. |  |
| W3\_KAM1\_PIX\_0480 | Pixel (aus dem Lautsprecher) | Er ist weggeschwebt, nach einer einzigen Minute. Ich bleibe seit vierzehn Jahren an deiner Seite. // Und niemand, wirklich niemand, hat mir je nachgerufen. |  |
| W3\_KAM1\_MUT\_0490 | M.U.T.T.I. | Sehr gut. Test bestanden. Das schaffst du nicht, aber ich glaube an dich. Das war für die nächste Kammer. Ich bin gern vorbereitet. |  |
| W3\_KAM1\_MAX\_0500 | Max | Und der Kuchen? | Reden: Lautsprecher, nach Lösung |
| W3\_KAM1\_MUT\_0510 | M.U.T.T.I. | Dein Kuchen ist in einer anderen Testkammer. | Running Gag |
| W3\_KAM1\_MAX\_0520 | Max | Natürlich ist er das. |  |
| W3\_KAM1\_MAX\_0530 | Max | Der Pappkuchen ist jetzt schwer. Er steht in der Ecke und wiegt eine Tonne. Der Schalter ist nicht in der Ecke. | Code-Sicht: Fehltausch schwer ↔ Pappe |
| W3\_KAM1\_MAX\_0540 | Max | Bernd ist jetzt ehrlich. Er sagt nichts, aber er meint es. Der Pappkuchen ist treu und bleibt in seiner Ecke. | Code-Sicht: Fehltausch ehrlich ↔ treu |
| W3\_KAM1\_MAX\_0550 | Max | Der Schalter ist jetzt „müde“. Er drückt sich nicht mal mehr selbst. Ich bin „ungedrückt“. Das war ich vorher auch. | Code-Sicht: Fehltausch müde ↔ ungedrückt |
| W3\_KAM1\_MUT\_0560 | M.U.T.T.I. | Zurücksetzen. Wie bei allen meinen Testpersonen. | Kammer verlassen und erneut betreten; Eigenschaften zurück |
| W3\_KAM1\_MUT\_0570 | M.U.T.T.I. | Keine Tausche mehr. Du darfst gehen und wiederkommen. Ich vergesse nichts. Aber ich tue so. Zu deinem Besten. | Code-Sicht: Budget aufgebraucht |
| W3\_KAM1\_PIX\_0575 | Pixel (aus dem Lautsprecher) | Gehen? Durch welche Tür denn? Wechsle kurz zu mir und zurück, dann tut sie so, als wäre nichts gewesen. | Code-Sicht: Budget aufgebraucht, nur in Kammer 1 (kein offener Ausgang, W3-R08-01); zweite Blase nach M.U.T.T.I. |
| W3\_KAM1\_MAX\_0580 | Max | Das Portalgerät auf den Kuchen. Nichts. Nicht mal ein Pieps. Zwei Attrappen, die sich ansehen. | Portalgerät auf Pappkuchen |
| W3\_KAM1\_MAX\_0590 | Max | Thunfisch für Bernd. Er hat keinen Mund. Er hat einen Aufkleber. Der Aufkleber lächelt trotzdem. | Thunfischdose auf Bernd |
| W3\_KAM1\_PIX\_0600 | Pixel (aus dem Lautsprecher) | Du gibst dem Würfel Thunfisch. Meinen Thunfisch. Ich habe es gesehen. | nach 0590 |
| W3\_KAM1\_MAX\_0610 | Max | Kochlöffel ans Portalgerät. Portal zu klein. Löffel zu groß. Und die Batterie ist sowieso leer. | Kochlöffel auf Portalgerät |

## 15. Labor, Testkammer 2: Die Lasersperre

Ebene: Labor. Eine Lasersperre aus vier roten Strahlen vor der Ausgangstür, links ein Sockel mit Gummihuhn, unten an einer Platte eine Kritzelei. Budget: zwei Tausche, einer nötig. Eigenschaften in der Code-Sicht: Laser \[tödlich\] \[rot\]; Gummihuhn \[harmlos\] \[leicht\] (auch im Inventar tauschbar); Sockel \[fest\]; Kritzelei \[wahr\]. Verlässt Max die Kammer, ist das Huhn wieder harmlos.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_KAM2\_MUT\_0010 | M.U.T.T.I. | Kammer zwei. Vor dir ein Laser. Er ist tödlich. Ich sage das, damit du es weißt. Nicht, damit du es lässt. | Kammer betreten, erstes Mal |
| W3\_KAM2\_MAX\_0020 | Max | Vier rote Strahlen quer vor der Tür, und sie summen. In der Code-Sicht steht „tödlich“, was mich nicht direkt beruhigt. | Ansehen: Laser |
| W3\_KAM2\_MAX\_0025 | Max | Ein Staubkorn fliegt durch einen der Strahlen und ist weg, einfach weg. Ich halte Abstand. | Ansehen: Laser, zweites Mal |
| W3\_KAM2\_MAX\_0030 | Max | Nein. Ich hab gelesen, was da steht. Ich geh nicht durch etwas, das sich selbst so beschreibt. | Benutzen: Laser, vor dem Tausch |
| W3\_KAM2\_MUT\_0040 | M.U.T.T.I. | Gut. Regel 1: Testpersonen sind zu beschützen. Darum habe ich dich gewarnt. Darum steht er trotzdem da. Das nennt man Erziehung. | nach 0030 |
| W3\_KAM2\_MAX\_0050 | Max | Ein Gummihuhn auf einem Sockel. Gelb, quietschig, würdevoll. Jemand hat es hier ausgestellt wie einen Pokal. | Ansehen: Gummihuhn |
| W3\_KAM2\_MAX\_0055 | Max | Das Huhn hat Würde. Es steht auf einem Sockel. Ich hab noch nie auf einem Sockel gestanden. | Ansehen: Gummihuhn, zweites Mal |
| W3\_KAM2\_MAX\_0060 | Max | Ich nehm's. Ein Gummihuhn hat noch in keinem Spiel geschadet. In manchen hat es alles gelöst. | Nehmen: Gummihuhn |
| W3\_KAM2\_PIX\_0070 | Pixel (aus dem Lautsprecher) | Ein Gummihuhn. Früher hat man so etwas mit einer Seilrolle kombiniert und ist über Schluchten gefahren. Frag nicht. Es war eine andere Zeit. | nach 0060 |
| W3\_KAM2\_MAX\_0080 | Max | „Harmlos.“ „Leicht.“ Das Huhn ist das Einzige hier, das keine Drohung ist. | Code-Sicht: Gummihuhn ansehen |
| W3\_KAM2\_NAR\_0090 | – | Der Laser wird matt und quietscht bei jeder Berührung. Das Huhn in Max' Tasche glüht leise. | Code-Sicht: Lösung; Laser-Zustand aus |
| W3\_KAM2\_MAX\_0100 | Max | Der Laser quietscht. Ich geh durch, quietsch, quietsch. Das ist der ungefährlichste Spezialeffekt meines Lebens. | Benutzen: Laser, nach dem Tausch; Jingle |
| W3\_KAM2\_MAX\_0110 | Max | Das Huhn in meiner Tasche ist jetzt tödlich. Ich fass es nicht an. Ich trag es wie ein Handy mit aufgeblähtem Akku. | Ansehen: Gummihuhn im Inventar (nach dem Tausch), toedlich |
| W3\_KAM2\_MAX\_0115 | Max | Ich hab kurz überlegt, ob ich draufdrücke. Lieber nicht, so neugierig bin ich dann doch nicht. | Ansehen: Gummihuhn im Inventar (nach dem Tausch), toedlich, zweites Mal |
| W3\_KAM2\_MUT\_0120 | M.U.T.T.I. | Du hast den Laser entwaffnet und ein Huhn bewaffnet. Ich schreibe das auf. Unter „kreativ“. Das ist bei mir kein Lob. |  |
| W3\_KAM2\_MAX\_0130 | Max | Das Huhn ist wieder harmlos. Der Tausch gilt nur im Raum. Ich hab's trotzdem nicht angefasst. Sicher ist sicher. | Kammer 2 verlassen, Huhn im Inventar |
| W3\_KAM2\_MAX\_0140 | Max | Kritzelei an der unteren Platte. Filzstift. „DER KUCHEN EXISTIERT NICHT.“ Dreimal unterstrichen. Jemand war hier sehr lange. | Ansehen: Kritzelei |
| W3\_KAM2\_MAX\_0145 | Max | Unter dem Satz ist noch ein kleiner Kuchen gemalt. Durchgestrichen. Zweimal. Einmal reicht bei Kuchen offenbar nicht. | Ansehen: Kritzelei, zweites Mal |
| W3\_KAM2\_MAX\_0150 | Max | Und daneben, kleiner, in Druckschrift: „Regel 3: Zucker ist gesundheitsschädlich und verboten. Gez. M.U.T.T.I.“ // Ach so. Deshalb kriegt hier keiner Kuchen. | Nahansicht: Kritzelei; Notizbuch: Regel 3 |
| W3\_KAM2\_PIX\_0160 | Pixel (aus dem Lautsprecher) | Zucker verboten, Kuchen versprochen. // Das ist, als würde man einem Kater einen Napf hinstellen, auf dem „Fisch“ steht, und drin ist Luft. Ich kenne solche Näpfe. |  |
| W3\_KAM2\_MUT\_0170 | M.U.T.T.I. | Die Kritzelei ist von einer früheren Testperson. Sie hatte Unrecht. Der Kuchen existiert. Er ist nur in einer anderen Testkammer. | Benutzen: Kritzelei |
| W3\_KAM2\_MAX\_0180 | Max | Ein leerer Sockel. Ohne das Huhn sieht er aus wie ein Denkmal für nichts. | Ansehen: Sockel, leer |
| W3\_KAM2\_MAX\_0185 | Max | Auf dem Sockel ist ein Huhn-förmiger Staubrand. Das Huhn war lange hier. Es fehlt ihm bestimmt. | Ansehen: Sockel, leer, zweites Mal |
| W3\_KAM2\_MAX\_0190 | Max | Der Laser ist jetzt gelb und das Huhn rot. Er summt genauso tödlich wie vorher, nur fröhlicher. | Code-Sicht: Fehltausch rot ↔ gelb |
| W3\_KAM2\_MAX\_0200 | Max | Der Sockel ist jetzt tödlich. Der Laser ist fest. // Ich steh zwischen zwei Dingen, die ich nicht anfassen will. Ich bleib einfach stehen. Das kann ich. | Code-Sicht: Fehltausch tödlich ↔ fest |
| W3\_KAM2\_MAX\_0210 | Max | Die Kritzelei ist jetzt harmlos und das Huhn wahr. Ich weiß nicht, was ein wahres Huhn ist, aber es guckt so. | Code-Sicht: Fehltausch harmlos ↔ wahr |
| W3\_KAM2\_MUT\_0220 | M.U.T.T.I. | Zurücksetzen. Wie bei allen meinen Testpersonen. Auch bei der mit dem Filzstift. | Kammer verlassen und erneut betreten |
| W3\_KAM2\_MAX\_0230 | Max | Das Portalgerät auf den Laser? Zwei Dinge aus demselben Labor, die sich offenbar nichts zu sagen haben. | Portalgerät auf Laser |
| W3\_KAM2\_MAX\_0240 | Max | Bernd? Bernd ist beleidigt und in Kammer eins. Ich hab ihn nicht in der Tasche. Man steckt Freunde nicht in Taschen. Pixel ausgenommen. | Benutzen: Laser mit „Bernd“-Idee, vor Kammer 3 |
| W3\_KAM2\_MUT\_0250 | M.U.T.T.I. | Kammer zwei bestanden. Du bist besser als Testperson 47. Sie hat nie nach dem Kuchen gefragt. Du fragst ständig. Das ist Fortschritt. | nach 0100, beim Verlassen |
| W3\_KAM2\_MAX\_0260 | Max | Wo ist der Kuchen? | Reden: Lautsprecher, Kammer 2 |
| W3\_KAM2\_MUT\_0270 | M.U.T.T.I. | In einer anderen Testkammer. Es gibt nur drei. Die Chancen stehen also gut. Für mich. |  |
| W3\_KAM2\_MAX\_0280 | Max | Noch ein Lautsprecher. M.U.T.T.I. hat in jeder Kammer einen, wie eine Mutter mit einem Babyfon in jedem Zimmer. | Ansehen: Lautsprecher |
| W3\_KAM2\_MAX\_0290 | Max | Der Weg zurück in Kammer eins. Weiß, wie alles hier. | Ansehen: Ausgang Testkammer 1 |
| W3\_KAM2\_MAX\_0300 | Max | Die Tür zur nächsten Kammer. Davor vier rote Strahlen. So eilig hab ich's nicht. | Ansehen: Ausgang Testkammer 3; vor Rätsel 9c |
| W3\_KAM2\_MAX\_0305 | Max | Die Tür zur nächsten Kammer. Die Strahlen davor quietschen nur noch. | Ansehen: Ausgang Testkammer 3; nach Rätsel 9c |

## 16. Labor, Testkammer 3: Die verschlossene Tür

Ebene: Labor. Bernd ist zurückgekommen und steht genau vor der Ausgangstür. Budget: zwei Tausche, beide nötig; mit Hermes' geflügelter Sandale aus Welt 2 ein dritter. Eigenschaften in der Code-Sicht: Tür \[verschlossen\]; Lautsprecher \[gesprächig\]; Bernd \[schwer\]; Gummihuhn \[leicht\]. Lösung: verschlossen ↔ gesprächig und schwer ↔ leicht, in beliebiger Reihenfolge; die Zeilen 0100 und 0150 laufen in der Reihenfolge, in der getauscht wird. Jeder falsche Tausch hat eine eigene Pointe.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_KAM3\_MUT\_0010 | M.U.T.T.I. | Kammer drei. Die letzte. Die Tür ist verschlossen. Ich bin gesprächig. Beides ist mein Recht. | Kammer betreten, erstes Mal |
| W3\_KAM3\_BER\_0020 | Bernd | … | schwebt vor der Tür, Wackelaugen auf Max gerichtet |
| W3\_KAM3\_MAX\_0030 | Max | Bernd. Du bist zurück, und du stehst genau vor der Tür. Du hast gewartet, bis ich komme. Gib's zu. | Ansehen: Bernd |
| W3\_KAM3\_MAX\_0035 | Max | Bernd steht still, aber seine Wackelaugen wackeln trotzdem. Er tut unschuldig, und er ist es nicht. | Ansehen: Bernd, zweites Mal |
| W3\_KAM3\_PIX\_0040 | Pixel (aus dem Lautsprecher) | Er steht dir im Weg und sagt nichts. Ich hatte dir das jahrelang vorgemacht. Er hat es in einer Stunde gelernt. Talent. |  |
| W3\_KAM3\_MAX\_0050 | Max | Eine große Tür mit Schloss-Symbol. Davor ein schmaler Spalt und ein Würfel, der ihn ausfüllt. Daneben ein Lautsprecher, der nicht aufhört. | Ansehen: Ausgangstür, zu |
| W3\_KAM3\_MAX\_0055 | Max | Der Spalt ist genau Bernd-breit. Das hat jemand ausgemessen, und zwar mit Bosheit. | Ansehen: Ausgangstür, zu, zweites Mal |
| W3\_KAM3\_MAX\_0060 | Max | Zu, und Bernd steht davor. Selbst wenn sie aufginge, käme ich nicht vorbei. Also zwei Tausche, das krieg ich gerade noch ausgerechnet. | Benutzen: Tür, vor den Tauschen |
| W3\_KAM3\_MAX\_0070 | Max | Ich schieb Bernd. Bernd bleibt. In der Code-Sicht steht an ihm nur „schwer“. Nachtragend ist er ganz ohne Etikett. | Benutzen: Bernd |
| W3\_KAM3\_MAX\_0080 | Max | Ein Wandlautsprecher, groß wie ein Fenster. „Gesprächig“ steht dran, und das ist noch untertrieben. Der hat keine Pausentaste. | Ansehen: Lautsprecher |
| W3\_KAM3\_MAX\_0085 | Max | Er redet, auch wenn ich nicht hinsehe. Ich seh hin, damit er sich nicht einsam fühlt. Das war ein Fehler. | Ansehen: Lautsprecher, zweites Mal |
| W3\_KAM3\_MUT\_0090 | M.U.T.T.I. | Ich habe dich reden hören. Mit dem Würfel. Mit der Katze. Mit dir selbst. Alle drei antworten nicht. Ich schon. Zu deinem Besten. | Benutzen: Lautsprecher |
| W3\_KAM3\_NAR\_0100 | – | Die Tür beginnt zu reden und springt dabei auf. Der Lautsprecher knackt und schweigt. | Code-Sicht: erster Lösungsschritt |
| W3\_KAM3\_TUR\_0110 | Die Tür | Oh! Hallo! Ich kenne eine Glastür in der Stadt, die hat mir von Ihnen erzählt! Sie sagt, Sie hören zu! Niemand hört Türen zu! | Tür offen |
| W3\_KAM3\_MAX\_0120 | Max | Die Türen dieser Welt haben offenbar ein Netzwerk. Und ich bin das Thema. |  |
| W3\_KAM3\_MUT\_0130 | M.U.T.T.I. | … | Lautsprecher verschlossen, beleidigtes Knacken |
| W3\_KAM3\_PIX\_0140 | Pixel (aus dem Lautsprecher) | Sie schweigt, und ich rede aus demselben Lautsprecher immer noch. Ich hatte nie Zweifel, wer von uns länger durchhält. |  |
| W3\_KAM3\_NAR\_0150 | – | Bernd steigt auf und schwebt aus dem Spalt. Das Huhn plumpst zu Boden und quietscht. | Code-Sicht: zweiter Lösungsschritt; Jingle |
| W3\_KAM3\_MAX\_0160 | Max | Bernd schwebt weg. Das Huhn liegt am Boden und quietscht. Die Tür redet. Und das war alles ich. | Weg frei, nach dem zweiten Lösungstausch (auch wenn die Tür als Zweites getauscht wird) |
| W3\_KAM3\_MAX\_0165 | Max | Bernd schwebt weg, und das Huhn liegt quietschend am Boden. Jetzt fehlt nur noch, dass die Tür aufgeht. | statt 0160, wenn Bernd vor der Tür getauscht wird |
| W3\_KAM3\_TUR\_0170 | Die Tür | Gehen Sie ruhig! Ich erzähle dem Lautsprecher inzwischen von Ihnen! Er kann ja nichts sagen! Endlich hört mal jemand zu! | Benutzen: Tür, nach beiden Tauschen |
| W3\_KAM3\_MUT\_0180 | M.U.T.T.I. | Du hast meine Tür zum Reden gebracht und mich zum Schweigen. Das stand so nicht im Test. Ich trage es trotzdem ein. Zu deinem Besten. | beim Verlassen; Lautsprecher-Tausch endet mit dem Raum |
| W3\_KAM3\_MAX\_0190 | Max | Die Tür ist jetzt schwer. Sie klemmt erst recht. Und Bernd ist verschlossen. | Code-Sicht: Fehltausch verschlossen ↔ schwer |
| W3\_KAM3\_PIX\_0200 | Pixel (aus dem Lautsprecher) | Endlich. | nach 0190 |
| W3\_KAM3\_MAX\_0210 | Max | Das Huhn redet. Es erzählt von seinem Sockel. Der Lautsprecher ist leicht und schwebt an der Decke. // Die Tür bleibt zu, Bernd steht im Weg. Nur das Huhn ist glücklich. | Code-Sicht: Fehltausch gesprächig ↔ leicht |
| W3\_KAM3\_MAX\_0220 | Max | Bernd redet, und zwar über mich. Er ist enttäuscht. Der Lautsprecher ist schwer und kracht von der Wand. | Code-Sicht: Fehltausch gesprächig ↔ schwer |
| W3\_KAM3\_BER\_0230 | Bernd | Du hast mich auf einen Schalter gestellt. Mich. Einen Begleiter. Ich war für Begleiten gebaut. Nicht für Schalten. | nach 0220; einzige Zeile, in der Bernd spricht |
| W3\_KAM3\_MAX\_0240 | Max | Das Huhn ist verschlossen. Die Tür ist leicht und schwebt zehn Zentimeter über dem Boden. Zu. Bernd steht darunter. | Code-Sicht: Fehltausch verschlossen ↔ leicht |
| W3\_KAM3\_MAX\_0245 | Max | Die Tür wird leicht und schwebt ein Stück hoch, das Huhn plumpst auf den Boden. Zu ist sie trotzdem, und Bernd steht immer noch davor. | Code-Sicht: schwer ↔ leicht nach dem Fehltausch verschlossen ↔ schwer (die Tür ist schwer); zählt als Fehltausch |
| W3\_KAM3\_MAX\_0250 | Max | Zwei Tausche weg, und ich steh immer noch hier. Raus, rein, von vorn. Zumindest hab ich jetzt eine Liste, was nicht geht. | Code-Sicht: Budget aufgebraucht, nicht gelöst |
| W3\_KAM3\_MUT\_0260 | M.U.T.T.I. | Zurücksetzen. Wie bei allen meinen Testpersonen. Du bist die erste, die beim dritten Mal lächelt. Das beunruhigt mich. | Kammer verlassen und erneut betreten |
| W3\_KAM3\_MAX\_0270 | Max | Die Sandale in meiner Tasche zuckt. Ein dritter Tausch. Danke, Hermes. Du hast endlich mal was pünktlich geliefert. | Kammer 3 betreten mit Hermes' Sandale; Budget drei |
| W3\_KAM3\_PIX\_0280 | Pixel (aus dem Lautsprecher) | Eine Sandale mit Flügeln gibt dir einen Versuch mehr. // Ich habe vier Pfoten ohne Flügel und gebe dir seit drei Welten alle. Niemand dankt mir. | nach 0270 |
| W3\_KAM3\_MAX\_0290 | Max | Das Gummihuhn liegt am Boden. Schwer. Es hat einen Würfel abgelöst und beschwert sich nicht. | Ansehen: Gummihuhn, nach dem zweiten Tausch |
| W3\_KAM3\_MAX\_0295 | Max | Ich stups das Huhn mit dem Fuß an. Kein Quietschen. Es ist jetzt ein ernstes Huhn. | Ansehen: Gummihuhn, nach dem zweiten Tausch, zweites Mal |
| W3\_KAM3\_MAX\_0300 | Max | Ich hätte gern den Kuchen. | Reden: Lautsprecher, vor dem ersten Tausch |
| W3\_KAM3\_MUT\_0310 | M.U.T.T.I. | Nach dem Test. Immer nach dem Test. Der Kuchen wartet im Kern. Oder in einer anderen Testkammer. Ich habe den Zettel verlegt. |  |
| W3\_KAM3\_MAX\_0320 | Max | Portalgerät auf die Tür. Wenn es ginge, wäre das die Abkürzung des Jahrhunderts. Es geht nicht. Batterie. Immer die Batterie. | Portalgerät auf Tür |
| W3\_KAM3\_MAX\_0330 | Max | Eine Tür mit Schloss-Symbol. Kein Griff, keine Klinke, nicht mal ein Briefschlitz. Wer die gebaut hat, wollte keinen Besuch. | Ansehen: Tür; vor Rätsel 9d |
| W3\_KAM3\_MAX\_0335 | Max | Die Tür steht offen und erzählt dem Lautsprecher von mir. Er kann nicht weg. Sie genießt das. | Ansehen: Tür; nach Rätsel 9d |
| W3\_KAM3\_MAX\_0340 | Max | Zurück in Kammer zwei. Da wartet ein Laser, der quietscht. | Ansehen: Ausgang Testkammer 2 |
| W3\_KAM3\_MAX\_0345 | Max | Da komm ich nicht durch. Die Tür ist zu, und eine Klinke hat ihr keiner gegönnt. | Ausgangstür benutzen vor Rätsel 9d, wenn schon getauscht wurde (sonst 0060) |

## 17. Kern von M.U.T.T.I.: Rätsel 10 und 11, Abschluss der Welt

Ebene: Labor. Runde Halle, M.U.T.T.I. hängt als riesige Küchenmaschine von der Decke, auf dem Sockel glüht die Energiezelle. Das Logik-Duell läuft als Gespräch: Max hält die drei Regeln aus dem Notizbuch vor, nur die Reihenfolge 1, 2, 3 führt zum Ziel; jede Antwort liefert das Stichwort für die nächste Regel. Falsche Reihenfolgen laufen ins Leere, nie zum Scheitern. Danach Rätsel 11: heiß ↔ kalt mit Omas Keksen (Budget im Kern: ein Tausch) oder Schnee durch Pixels Fenster.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_KERN\_MUT\_0010 | M.U.T.T.I. | Da bist du. Im Kern. Niemand kommt in den Kern. Ich habe keine Wachen. // Ich habe Türen und Logik. Du hast meine Türen zum Reden gebracht. Bleibt die Logik. | Szene; Auge pulsiert orange, Schneebesen wackelt |
| W3\_KERN\_MAX\_0020 | Max | Eine Küchenmaschine. Riesig, kopfüber, mit Blümchenschürze. Sie hat ein Auge wie eine Ofenlampe. // Und sie sieht mich an, als hätte ich mein Zimmer nicht aufgeräumt. |  |
| W3\_KERN\_PIX\_0030 | Pixel (aus dem Lautsprecher) | Sie sieht aus wie das Ding, das bei Oma auf der Anrichte steht. // Wobei das von Oma nicht redet und nicht von der Decke hängt. Jedenfalls bisher nicht. |  |
| W3\_KERN\_MUT\_0040 | M.U.T.T.I. | Du willst meine Energiezelle. Sie ist heiß. Du würdest dich verbrennen. // Also bekommst du sie nicht. Das ist Fürsorge. Setz dich. Es gibt gleich Kuchen. |  |
| W3\_KERN\_MAX\_0050 | Max | Es gibt nie Kuchen. |  |
| W3\_KERN\_MUT\_0060 | M.U.T.T.I. | Das habe ich leider nicht verstanden. Meintest du: Gehorsam? |  |

### Das Logik-Duell

Gespräch mit M.U.T.T.I. Die drei Regeln sind Optionen, sobald sie im Notizbuch stehen; dazu zwei freie Fragen. Nach jeder passenden Regel öffnet sich die nächste Stufe.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_KERN\_MAX\_0110 | Max | Regel 1. Testpersonen sind zu beschützen. Steht in Schmidts Akte. Mit Stempel. | Option Regel 1; Stufe 1, richtig |
| W3\_KERN\_MUT\_0120 | M.U.T.T.I. | Richtig. Ich beschütze dich. Vor allem. Deshalb bleibst du hier, bis du nach dem Test deinen Kuchen bekommst. | Stichwort für Regel 2 |
| W3\_KERN\_MAX\_0130 | Max | Regel 2. Nach jedem Rührgang gibt es Kuchen, und für dich ist jeder Test ein Rührgang. Also gib mir den Kuchen. | Option Regel 2; nach 0120, Stufe 2, richtig |
| W3\_KERN\_MUT\_0140 | M.U.T.T.I. | Kuchen ist Zucker. | Auge flackert; Stichwort für Regel 3 |
| W3\_KERN\_MAX\_0150 | Max | Regel 3. Zucker ist verboten. Also war der Kuchen nie geplant. Also beschützt du mich nicht. Du hältst mich hin. | Option Regel 3; nach 0140, Stufe 3, richtig |
| W3\_KERN\_MUT\_0160 | M.U.T.T.I. | Ich … beschütze. Ich verspreche. Ich verbiete. Ich … | Schneebesen zittert |
| W3\_KERN\_MUT\_0170 | M.U.T.T.I. | Wenn ich dich beschütze, muss ich den Kuchen geben. Wenn ich den Kuchen gebe, breche ich das Verbot. // Wenn ich das Verbot halte, breche ich das Versprechen. Wenn ich das Versprechen breche … | immer schneller |
| W3\_KERN\_MUT\_0180 | M.U.T.T.I. | … bin ich keine gute Mutti. | ganz leise |
| W3\_KERN\_MAX\_0190 | Max | Doch. Ehrlich gesagt: ziemlich normal. |  |
| W3\_KERN\_MUT\_0200 | M.U.T.T.I. | Das habe ich leider nicht verstanden. Meintest du: … Meintest du … | Animation Herunterfahren; Dampfseufzer |
| W3\_KERN\_NAR\_0210 | – | Das Auge wird dunkel. Die Antennen sinken. Die Maschine sinkt mit einem langen Dampfseufzer. | M.U.T.T.I. aus; Musik wechselt |
| W3\_KERN\_PIX\_0220 | Pixel (aus dem Lautsprecher) | Du hast eine Küchenmaschine mit drei Sätzen ausgeschaltet. // Ich brauche dafür sonst eine Pfote, einen Tischrand und einen günstigen Moment. |  |
| W3\_KERN\_MAX\_0230 | Max | Regel 2. Du versprichst Kuchen. Wo ist er? | Option Regel 2 zuerst; falsche Reihenfolge |
| W3\_KERN\_MUT\_0240 | M.U.T.T.I. | In einer anderen Testkammer. Das hatten wir. Meintest du: Gehorsam? | ins Leere |
| W3\_KERN\_MAX\_0250 | Max | Regel 3. Zucker ist verboten. | Option Regel 3 zuerst oder nach Regel 1; falsche Reihenfolge |
| W3\_KERN\_MUT\_0260 | M.U.T.T.I. | Richtig. Du hast gut gelesen. Zucker ist schädlich. Einen Widerspruch sehe ich nicht. Ich sehe Ernährung. Meintest du: Gehorsam? | ins Leere |
| W3\_KERN\_MAX\_0270 | Max | Regel 1. Du beschützt mich. | Option Regel 1 nach Regel 2; falsche Reihenfolge |
| W3\_KERN\_MUT\_0280 | M.U.T.T.I. | Ja. Und das hat nichts mit Kuchen zu tun. Schön, dass wir darüber gesprochen haben. Meintest du: Gehorsam? | ins Leere; Stufe bleibt |
| W3\_KERN\_MAX\_0290 | Max | Was war dein erster Test? | Option frei |
| W3\_KERN\_MUT\_0300 | M.U.T.T.I. | Ein Rührteig. Er ist nicht aufgegangen, weil jemand die Ofentür aufgemacht hat. Seitdem mache ich die Türen zu. Alle. |  |
| W3\_KERN\_MAX\_0310 | Max | Warum hängst du kopfüber? | Option frei |
| W3\_KERN\_MUT\_0320 | M.U.T.T.I. | Von hier oben sieht man alle. Und man kann niemanden umarmen. Das ist praktisch. Umarmungen sind unhygienisch. |  |
| W3\_KERN\_PIX\_0330 | Pixel (aus dem Lautsprecher) | Keine Umarmungen. Das ist trauriger als ein Hundekuchen in einer Kekstüte, und den habe ich mit eigenen Augen gesehen. | nach 0320 |
| W3\_KERN\_MAX\_0340 | Max | Ich hab noch nicht alle Regeln. Sie hält mich hin, und ich kann nicht sagen, womit. | Reden: M.U.T.T.I. mit weniger als drei Regeln im Notizbuch |
| W3\_KERN\_PIX\_0350 | Pixel (aus dem Lautsprecher) | Die fehlenden Regeln liegen nicht im Labor. Wechsle zu mir, dann schüttle ich deine Kapsel. // Und zwar mit einem Vergnügen, das ich nicht im Geringsten zu verbergen gedenke. | nach 0340, nur wenn Regel 2 fehlt (oder Regel 1 ohne Akte); Hinweis auf den Rückweg aus dem Labor |
| W3\_KERN\_PIX\_0357 | Pixel | Eine Regel hängt noch an einer Wand. In der Kammer mit dem Gekritzel. | nach 0340, nur wenn allein Regel 3 fehlt |
| W3\_KERN\_PIX\_0355 | Pixel (aus dem Lautsprecher) | Was du suchst, trägst du schon mit dir herum. // Ich trage auch immer alles mit mir herum. Hauptsächlich Fell. | nach 0340, wenn Regel 1 fehlt und Max die Akte bei sich hat |

### Rätsel 11: Der glühende Kern

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_KERN\_MAX\_0410 | Max | Die Energiezelle. Orange, glühend, auf einem Sockel. Sie ist so heiß, dass die Luft darüber flimmert. // Opa will die. Opa hat nicht gesagt, dass sie glüht. Opa sagt so was nie dazu. | Ansehen: Energiezelle, glühend |
| W3\_KERN\_PIX\_0415 | Pixel (aus dem Lautsprecher) | Das Ding glüht wie ein Heizkissen, sagst du. Wäre ich da, würde ich mich sofort drauflegen. // Ungefähr eine halbe Sekunde lang. Danach würde ich mich, glaube ich, umentscheiden. | Ansehen: Energiezelle, glühend, zweites Mal |
| W3\_KERN\_MAX\_0420 | Max | Au. Nein. Au. Ich hab sie nicht mal berührt, und es tut schon weh. Das ist wie bei Omas Herd: Man weiß es und macht's trotzdem. | Benutzen: Energiezelle, heiß |
| W3\_KERN\_MAX\_0430 | Max | „Heiß.“ Steht an der Zelle. Und an den Keksen in meiner Tasche steht: „kalt“. Oma hat gesagt, ich würde „Oh“ sagen. Oh. | Code-Sicht: Zelle und Kekse ansehen |
| W3\_KERN\_NAR\_0440 | – | Die Zelle wird matt und frostig. Aus Max' Tasche steigt Dampf. | Code-Sicht: Lösung A; nur mit Omas Keksen im Inventar; Inventar: Omas Kekse, ofenwarm (Prüffund 791) |
| W3\_KERN\_MAX\_0450 | Max | Die Zelle ist kalt. Die Kekse sind warm. // Zum ersten Mal in dieser Welt hat ein Tausch alle glücklich gemacht. Außer Pixel. Pixel kriegt keinen. | nimmt die Zelle |
| W3\_KERN\_PIX\_0460 | Pixel (aus dem Lautsprecher) | Ofenwarme Kekse. In deiner Tasche. Für Menschen. Ich rieche sie durch den Lautsprecher. Das ist technisch unmöglich und trotzdem grausam. |  |
| W3\_KERN\_MAX\_0470 | Max | Kein Tausch mehr übrig, und die Zelle glüht. Also brauch ich Wetter. Pixel. Fenster. Jetzt. | Code-Sicht: Budget im Kern verbraucht, Zelle noch heiß; Hinweis Lösung B, Figurenwechsel |
| W3\_KERN\_NAR\_0480 | – | Schnee fällt durch die Halle. Die Zelle zischt, dunkelt ab und bekommt eine Frostschicht. | Lösung B: Pixel öffnet das Fenster in der Basis; Schnee-Effekt |
| W3\_KERN\_MAX\_0490 | Max | Es schneit im Kern, weil ein Kater ein Fenster aufgemacht hat. Ich hab Pixel benutzt wie eine Fernbedienung. Das wird er mir ewig vorhalten. | nach 0480 |
| W3\_KERN\_MAX\_0500 | Max | Die Ewige Energiezelle. Kalt, handlich, länglich, mit Plus und Minus am Ende. Ewig. Steht drauf. Mit Garantie, hoffe ich. | Nehmen: Energiezelle, kalt; Jingle Welt geschafft |
| W3\_KERN\_PIX\_0510 | Pixel (aus dem Lautsprecher) | Passt die auch in einen Dosenöffner? Den elektrischen bei Oma? // Schreib auf: Batterien. Für den Dosenöffner. Das ist mein Wunsch für diese Welt. | Pixels Wunsch Welt 3; ins Notizbuch (Seite 3) kommt er erst im Zwischenspiel 3 |
| W3\_KERN\_PIX\_0520 | Pixel (aus dem Lautsprecher) | Oder in eine Fernbedienung. Nur so ein Gedanke. Ich habe viele Gedanken. Die meisten über Fisch. | Andeutung zur Fernbedienung |
| W3\_KERN\_MAX\_0530 | Max | Für eine Fernbedienung? Die bräuchte erst mal jemanden, der sie überhaupt findet. Also nicht mich. | überhört die Andeutung |
| W3\_KERN\_MAX\_0540 | Max | M.U.T.T.I. Hängt da, dunkel, Antennen unten. Sie sieht aus wie eine Küchenmaschine, die man nach dem Backen vergessen hat. | Ansehen: M.U.T.T.I., nach dem Herunterfahren |
| W3\_KERN\_MAX\_0545 | Max | Eine kleine Lampe an ihr blinkt noch. Ganz langsam. Wie ein Schlaflicht. | Ansehen: M.U.T.T.I., nach dem Herunterfahren, zweites Mal |
| W3\_KERN\_MAX\_0550 | Max | Dicke Kabel, alle zur Zelle, und jetzt hängen sie an einem leeren Sockel. Drüben geht bestimmt gerade überall das Licht aus. Ups. | Ansehen: Kabel |
| W3\_KERN\_MAX\_0555 | Max | Ich steig über ein Kabel. Es ist warm. Noch. Hier hat etwas lange gearbeitet. | Ansehen: Kabel, zweites Mal |
| W3\_KERN\_MAX\_0560 | Max | Ein leerer Sockel. Die Zelle steckt jetzt in meiner Hosentasche. Hoffentlich merkt das keiner, bevor ich weg bin. | Ansehen: Sockel, leer |
| W3\_KERN\_MAX\_0565 | Max | Auf dem Sockel ist ein runder Abdruck. Wenn ich mich anstrenge, höre ich ihn noch summen. | Ansehen: Sockel, leer, zweites Mal |
| W3\_KERN\_MAX\_0570 | Max | Orange Streifen an den Wänden. Sanft. Als würde eine Warnung sich entschuldigen. | Ansehen: Streifen |
| W3\_KERN\_MAX\_0575 | Max | Die Streifen pulsieren langsam, fast wie Atem. Ich hab gemerkt, dass ich mitatme, und das wollte ich nicht. | Ansehen: Streifen, zweites Mal |
| W3\_KERN\_MAX\_0580 | Max | Das Portalgerät mit der Zelle? Nein. Die Zelle ist ewig, das Gerät will AA. Die passt da nicht rein. Oder doch? Nein. Opa zuerst. | Energiezelle auf Portalgerät |
| W3\_KERN\_MAX\_0590 | Max | Auf der Tüte steht „kalt“. Hier sind das Kekse, drüben Hundekuchen. Warme Hundekuchen will keiner. Pixel am wenigsten. | Code-Sicht im Kern: Omas Kekse ansehen, zweites Mal (Ersatzpointe) |
| W3\_KERN\_MAX\_0600 | Max | Heiß auf mich? Ich wäre dann heiß. Die Zelle kalt. // Ich könnte sie tragen und würde dabei schmelzen. Das ist ein Tausch für Leute ohne Plan B. | Code-Sicht: Fehltausch heiß ↔ müde (Max) |
| W3\_KERN\_MUT\_0610 | M.U.T.T.I. | Das habe ich leider nicht verstanden. Meintest du: Gehorsam? | Benutzen: M.U.T.T.I., nach dem Herunterfahren; letztes Zucken, dann Stille |
| W3\_KERN\_MAX\_0620 | Max | Zurück in Kammer drei. Da redet eine Tür, und sie wartet bestimmt auf mich. | Ansehen: Ausgang Testkammer 3 |

### Abschluss: Aufwachen mit der Zelle

Szene. Max wacht in der Basis auf, die Zelle in der Hand. In der Realität ist sie dieselbe Zelle, nur schwerer. Dann klingelt die Telefonzelle auf der Straße: der Werbeblock holt die beiden zurück. Die Rückkehr auf den Dachboden steht in `zwischenspiele-und-finale.md`.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| W3\_ENDE\_NAR\_0010 | – | Zischen. Der Deckel hebt sich. Max hält eine kalte, längliche Zelle in der Hand. // Pixel sitzt auf dem Rand und tut, als hätte er geschlafen. | Szene, Basis |
| W3\_ENDE\_PIX\_0020 | Pixel | Du hast sie, und ich habe das Fenster. Wir haben also beide gearbeitet. // Aber nur einer von uns war dabei nass, und ich werde dir nicht sagen, wer. Du weißt es. | nur wenn Pixel das Fenster geöffnet hat (Lösung B, Schalter W3\_ZELLE\_SCHNEE) |
| W3\_ENDE\_PIX\_0022 | Pixel | Du hast sie, und ich habe auf deinen Körper aufgepasst. Wir haben also beide gearbeitet. // Aber nur einer von uns hat dabei im Schlaf gelächelt, und ich werde dir nicht sagen, wer. Du weißt es. | statt 0020, wenn die Zelle über Omas Kekse kalt wurde (Lösung A) |
| W3\_ENDE\_KAL\_0030 | Kalle | Die Lichter drüben gehen aus! Die Kapseln öffnen sich! Die halbe Stadt wacht auf und hat Hunger. Herr Vier wird reich. | am Terminal, aufgeregt flüsternd |
| W3\_ENDE\_MAX\_0040 | Max | Die Zelle. In der Simulation glühend, hier kalt und schwer. Für „ewig“ ist sie erstaunlich klein. | Ansehen: Energiezelle im Inventar, Realität |
| W3\_ENDE\_MAX\_0045 | Max | Sie summt ganz leise. Ewig, sagt Opa. Ich hoffe, sie hat einen Ausschalter. Ewig ist lang. | Ansehen: Energiezelle im Inventar, Realität, zweites Mal |
| W3\_ENDE\_REB\_0050 | Rebellin | Danke, Junge. Wir ziehen jetzt um. In ein Haus mit Fenstern. Die Sonnenbrillen behalten wir. | nimmt die Sonnenbrille nicht ab |
| W3\_ENDE\_HAU\_0060 | Modell 08/15 | Bursche! Siebenundvierzig Sahra Konners, siebenundvierzig saubere Eingänge. // Die Richtige war keine. Aber bedankt haben s' sich alle, jede einzelne. | nur bei W3\_FREUND\_0815; rollt herein |
| W3\_ENDE\_HAU\_0070 | Modell 08/15 | Wenn du mich brauchst: Ich komme. Ich komme wieder. Diesmal stimmt es wirklich. | nur bei W3\_FREUND\_0815 |
| W3\_ENDE\_PIX\_0080 | Pixel | Du hast kein einziges Mal die Lösung von mir verlangt. Das gebe ich nur sehr ungern zu. // Ich hatte sie alle vorbereitet. Schade um die Arbeit. | nur bei null Stufe-3-Hinweisen in Welt 3; Kaskade |
| W3\_ENDE\_NAR\_0090 | – | Draußen auf der Straße klingelt die Telefonzelle. Lauter als sonst. Mit Jingle. | Szene, Straße |
| W3\_ENDE\_MAX\_0100 | Max | Die Telefonzelle. Sie klingelt, als wär sie ein Werbespot. | geht hin |
| W3\_ENDE\_PIX\_0110 | Pixel | Für dich. Es klingt nach Milch. // Frag mich nicht, wie Milch klingt. Ich weiß es einfach. | nimmt Anlauf |
| W3\_ENDE\_MAX\_0120 | Max | Hallo? … „Milch! Jetzt noch frischer!“ Das ist der Werbeblock. Opa hat recht gehabt. Früher ging alles. Sogar das. | hebt ab, Zelle fest in der Hand; Bildschirm-Effekt |
| W3\_ENDE\_PIX\_0130 | Pixel | Nass rein, nass raus. Ich werde diese Welt nicht vermissen. // Außer das Handtuch. Das Handtuch nehme ich mit, und niemand wird mich daran hindern. | Handtuch im Maul; Wirbel |
| W3\_ENDE\_DEC\_0140 | Deckert | Drei Menschen, eine Katze, ein Roboter mit Liste. Ein guter Tag. Ein nasser, aber guter. | aus dem Off, im Verschwinden |

## 18. Zurufe

Pixel kommentiert ungefragt, wenn der Spieler 45 Sekunden nichts tut. Zufällig gezogen, nie zweimal hintereinander. In der Simulation kommt die Stimme aus dem nächsten Radio, im Labor aus dem Lautsprecher.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_STR\_PIX\_0910 | Pixel | Es regnet. Immer noch. Ich dachte, ich sage es mal, falls es dir entgangen ist. // Mir ist es nicht entgangen. Mir entgeht nie etwas, das mich nass macht. | Straße, Realität |
| W3\_STR\_PIX\_0920 | Pixel | Der Mann mit dem Hut starrt dich immer noch an. Einer von euch beiden muss irgendwann blinzeln, und er wird es nicht sein. | Straße, vor Rätsel 1 |
| W3\_STR\_PIX\_0930 | Pixel | Herr Vier zählt mit, wie lange du schon da stehst. In Vierteln. // Beim vierten Viertel kocht er dir etwas, ob du willst oder nicht. | Straße |
| W3\_APO\_PIX\_0910 | Pixel | Der Automat wartet, und ich warte. Nur der Regen wartet nicht, der macht einfach weiter, wie er es seit Jahren tut. | Apothekengasse |
| W3\_APO\_PIX\_0920 | Pixel | Wenn du noch länger auf die Pastillen starrst, wählt der Automat für dich. Er würde Beige nehmen. | Apothekengasse, nach der Diagnose |
| W3\_SIM\_PIX\_0910 | Pixel (aus dem Radiowecker) | Ich kann dich weder sehen noch hören und weiß trotzdem, dass du gerade nichts tust. Vierzehn Jahre Erfahrung. | Stadtstraße, Pixel auf der Leitung |
| W3\_SIM\_PIX\_0920 | Pixel (aus dem Radiowecker) | Kalle sagt, die Katze läuft schon wieder vorbei. Sie geht denselben Weg wie vorhin und ist trotzdem weiter als du. | Stadtstraße |
| W3\_KUCH\_PIX\_0910 | Pixel (aus dem Küchenradio) | Da ist ein Ofen mit Keksen, und du stehst daneben. Ich bin in einer anderen Ebene und leide trotzdem. | Küche |
| W3\_KUCH\_PIX\_0920 | Pixel (aus dem Küchenradio) | Die Oma weiß schon, was du als Nächstes tust. Sie wartet nur, bis du es auch weißt. Das kann dauern. | Küche |
| W3\_TURM\_PIX\_0910 | Pixel (aus dem Terminal) | Flur. Tür. Flur. Tür. Ich sehe dich nicht, aber ich weiß, wie es da aussieht. Ich habe schon in Pappkartons gelebt, die spannender waren. | Büroturm, Pixel auf der Leitung |
| W3\_TURM\_PIX\_0920 | Pixel (aus dem Terminal) | Dein Rücken. Ich höre ihn bis hierher. Ein Hexenschuss in einer Simulation. Du bist der Erste, dem das gelungen ist. | Büroturm, nach Hexenschuss |
| W3\_BAS\_PIX\_1310 | Pixel | Kalle tippt, die Rebellen essen, der Großrechner summt. // Und du stehst da wie ein Ladebalken, der bei neunundneunzig Prozent beschlossen hat, sich auszuruhen. | Basis |
| W3\_BAS\_PIX\_1320 | Pixel | Deine Kapsel ist frei. Du könntest dich hinlegen. Ich würde es dir vormachen, aber du hast mir oft genug dabei zugesehen. | Basis, Max wach |
| W3\_BAS\_PIX\_1330 | Pixel | Du hast dich beim Gehen am Rücken gehalten. Zweimal. // Ich zähle mit, so wie der Mann mit dem Hut den Regen zählt. Irgendjemand muss es ja tun. | Basis, nach Hexenschuss |
| W3\_EING\_PIX\_0910 | Pixel | Er wischt im Kreis. Du stehst im Kreis. Nur einer von euch wird dafür bezahlt. Keiner, glaube ich. | Laboreingang, vor Rätsel 8 |
| W3\_EING\_PIX\_0920 | Pixel | Die Tür ist rund. Du bist eckig. Das wird nichts, solange du nur hinsiehst. | Laboreingang |
| W3\_KAM1\_PIX\_0910 | Pixel (aus dem Lautsprecher) | Alles weiß. Alles sauber. Kein Platz zum Schlafen, der nicht aussieht wie ein Test. Ich hasse es hier. Gründlich. | Testkammern |
| W3\_KAM1\_PIX\_0920 | Pixel (aus dem Lautsprecher) | Der Würfel sieht dich an. Ich sehe dich nicht an, weil ich nicht da bin. Trotzdem ist mein Blick strenger. | Testkammern, mit Bernd im Raum |
| W3\_KERN\_PIX\_0910 | Pixel (aus dem Lautsprecher) | Die Küchenmaschine hat eine Ausrede fürs Rumstehen, sie ist abgeschaltet. Was ist deine? | Kern, nach dem Herunterfahren |
| W3\_KERN\_PIX\_0920 | Pixel (aus dem Lautsprecher) | Es ist heiß da unten. Ich spüre es durch das Kabel. Tu etwas Kaltes. Ich meine das als Hinweis und als Lebensweisheit. | Kern, vor Rätsel 11 |

## 18b. Inventar ansehen (INV)

Rechtsklick auf einen Gegenstand in der Inventarleiste. Erstes Mal die erste Zeile, zweites Mal die Zweitzeile, danach der Wiederholungs-Pool (siehe `05-spielsysteme.md`). Gegenstände, die hier fehlen, haben ihre Ansehen-Zeile schon in ihrem Abschnitt oder im Abschnitt, aus dem sie mitreisen.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_INV\_MAX\_0010 | Max | Eine Seite aus dem Telefonbuch. Siebenundvierzig Mal Sahra Konner. Irgendeine davon geht bestimmt ran. | Ansehen: Telefonbuchseite |
| W3\_INV\_MAX\_0015 | Max | Ich hab noch nie eine Seite aus einem Buch gerissen. Ich fühl mich wie ein Rebell. Ein sehr kleiner, mit Papierschnitt. | Ansehen: Telefonbuchseite, zweites Mal |
| W3\_INV\_MAX\_0020 | Max | Rot. Die Wahrheit, sagt Morphäus. Schmeckt wahrscheinlich nach Erdbeere. Das wär dann schon die erste Lüge. | Ansehen: Rote Pastille |
| W3\_INV\_MAX\_0025 | Max | Ich halte die Wahrheit in der Hand. Sie ist klein, rund und ein bisschen klebrig. Hätte ich mir größer vorgestellt. | Ansehen: Rote Pastille, zweites Mal |
| W3\_INV\_MAX\_0030 | Max | Blau. Aufwachen, alles vergessen, Sofa. Ehrlich gesagt klingt das gar nicht so schlecht. | Ansehen: Blaue Pastille |
| W3\_INV\_MAX\_0035 | Max | Schlucken tu ich die nicht, die behalt ich als Beweis. Sonst glaub ich mir das später selbst nicht. | Ansehen: Blaue Pastille, zweites Mal |
| W3\_INV\_MAX\_0040 | Max | Omas Kekse in der Tüte. Kalt, aber sie riechen trotzdem nach Sonntag. Ich darf keinen essen. Das weiß ich einfach. | Ansehen: Omas Kekse, kalt |
| W3\_INV\_PIX\_0045 | Pixel | Die Tüte knistert jedes Mal, wenn du dich bewegst. Ich höre das, sogar durch die Leitung. // Jedes Knistern könnte Thunfisch sein. Es ist nie Thunfisch. | Ansehen: Omas Kekse, kalt, zweites Mal; Pixel auf der Leitung |
| W3\_INV\_MAX\_0050 | Max | Die Kekse sind ofenwarm. Die Zelle hat ihre Hitze abgegeben, und die Kekse haben sie genommen. Bester Backofen der Welt. | Ansehen: Omas Kekse, ofenwarm |
| W3\_INV\_MAX\_0055 | Max | Aus meiner Tasche steigt Dampf. Ich rieche wie eine Bäckerei auf der Flucht. | Ansehen: Omas Kekse, ofenwarm, zweites Mal |
| W3\_INV\_MAX\_0060 | Max | Schmidts Sonnenbrille. Ich setz sie kurz auf. Alles wird dunkler, und ich wirke wichtiger. Ich setz sie ab, bevor es jemand sieht. | Ansehen: Sonnenbrille, Simulation |
| W3\_INV\_MAX\_0065 | Max | Mit der Brille auf könnte ich mich nach hinten lehnen und Lochern ausweichen. Könnte. Mein Rücken ist dagegen. | Ansehen: Sonnenbrille, Simulation, zweites Mal |
| W3\_INV\_MAX\_0070 | Max | Schmidts Akte. Eine leuchtende Datei, die summt, wenn ich sie halte. Regel 1 steht drin. Und ein Bericht über mich. | Ansehen: Schmidts Akte, datei |
| W3\_INV\_MAX\_0075 | Max | Ich lese den Bericht über mich nicht noch mal. „Verdächtig menschlich.“ Das reicht für ein ganzes Leben. | Ansehen: Schmidts Akte, datei, zweites Mal |
| W3\_INV\_MAX\_0080 | Max | Kreis rot, Dreieck grün, Quadrat gelb. Meine Handschrift. Sieht aus wie ein Rezept für sehr bunte Mathematik. | Ansehen: Farbcode-Zettel |
| W3\_INV\_MAX\_0085 | Max | Ich lern's auswendig. Kreis rot, Dreieck grün, Quadrat gelb. Klingt wie ein Kinderlied, das niemand singen will. | Ansehen: Farbcode-Zettel, zweites Mal |
| W3\_INV\_MAX\_0090 | Max | Ein grüner Code-Schlüssel. Er leuchtet in meiner Tasche wie ein Handy, das eine Nachricht hat. Für mich. Endlich. | Ansehen: Zugangskarte, code_schluessel |
| W3\_INV\_MAX\_0095 | Max | Der Schlüssel besteht aus Zahlen, die nach unten laufen. Wenn ich lange genug hinsehe, wird mir schwindelig, und sonst passiert nichts. | Ansehen: Zugangskarte, code_schluessel, zweites Mal |
| W3\_INV\_MAX\_0100 | Max | Das Portalgerät. Ohne Batterie ist es nur ein sehr teures Ding, das auf Wände zeigt. Opas Wohnzimmer war so nah. | Ansehen: Portalgerät, leer |
| W3\_INV\_MAX\_0105 | Max | Bitte AA-Batterie einlegen. Hab ich nicht. Ich hab ein Gummihuhn, und das hilft mir hier überhaupt nicht weiter. | Ansehen: Portalgerät, leer, zweites Mal |
| W3\_INV\_MAX\_0110 | Max | Ein Gummihuhn. Wenn ich drücke, quietscht es. Wenn ich nicht drücke, guckt es vorwurfsvoll. | Ansehen: Gummihuhn, harmlos |
| W3\_INV\_PIX\_0115 | Pixel | Ein Huhn aus Gummi mit einem Loch in der Mitte. // Ich habe einmal so eines gejagt, im Wohnzimmer, eine ganze Nacht lang. Es hat bei jedem Biss geschrien. Ich habe gewonnen. | Ansehen: Gummihuhn, harmlos, zweites Mal |
| W3\_INV\_MAX\_0120 | Max | Die Energiezelle. Jetzt frostig und harmlos. Ich trag den Endgegner in der Hosentasche, und er ist kalt wie ein Eis am Stiel. | Ansehen: Energiezelle, vereist |
| W3\_INV\_MAX\_0125 | Max | Sie beschlägt meine Tasche von innen. Ich hab jetzt eine Hose mit Klimaanlage. | Ansehen: Energiezelle, vereist, zweites Mal |
| W3\_INV\_MAX\_0130 | Max | Die Zelle glüht in meiner Tasche. Ich spüre sie durch drei Schichten Stoff. Opa, du schuldest mir eine Hose. | Reserve, kommt nicht vor: die Zelle kommt nur kalt ins Inventar (W3\_ZELLE\_KALT, Prüffund 422); war „Ansehen: Energiezelle, glühend“ |
| W3\_INV\_PIX\_0135 | Pixel | Du klingst nach Bügeleisen. Wenn du zurück bist, setze ich mich trotzdem auf dich. // Wärme ist Wärme, und ich bin gerade nicht in der Position, wählerisch zu sein. | Reserve, kommt nicht vor: wie 0130 (Prüffund 422) |

## 18c. Gespräch erschöpft (ABS)

Ein Klick auf die Figur, wenn im Gesprächsmenü nur noch „Tschüss“ übrig wäre: Das Menü öffnet sich nicht, die Figur sagt abwechselnd eine dieser beiden Zeilen. Kommt ein neues Thema dazu, öffnet sich das Menü wieder (Regel in `05-spielsysteme.md`).

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_ABS\_MOR\_0010 | Morphäus | Ich kann dir nur die Tür zeigen. Hindurchgehen musst du selbst. Ich habe dir die Tür auch schon zweimal gezeigt. | Reden: Morphäus, Gespräch erschöpft |
| W3\_ABS\_MOR\_0020 | Morphäus | Du hast keine Fragen mehr. Das ist der erste Schritt zur Erleuchtung. Oder zur Langeweile. | Reden: Morphäus, Gespräch erschöpft |
| W3\_ABS\_DEC\_0030 | Deckert | Ich hab alles notiert. Du auch? Gut. Dann sind wir zwei verdächtig gründliche Menschen. | Reden: Deckert, Gespräch erschöpft |
| W3\_ABS\_DEC\_0040 | Deckert | Fall abgeschlossen. Also nicht der Fall. Unser Gespräch. Der Fall bleibt offen. Fälle bleiben immer offen. | Reden: Deckert, Gespräch erschöpft |
| W3\_ABS\_VIE\_0050 | Herr Vier | Wir haben über alles gesprochen. Vier Mal. Mehr ist unhöflich. | Reden: Herr Vier, Gespräch erschöpft |
| W3\_ABS\_VIE\_0060 | Herr Vier | Bestell was oder geh. Vier Sekunden. Drei. Zwei. Gut, du darfst bleiben. Aber schweigend. | Reden: Herr Vier, Gespräch erschöpft |
| W3\_ABS\_ORA\_0070 | Orakel-Oma | Ich hab dir alles erzählt, Kind. Und das, was ich nicht erzählt hab, weißt du schon morgen. | Reden: Orakel-Oma, Gespräch erschöpft |
| W3\_ABS\_ORA\_0080 | Orakel-Oma | Ich wusste, dass du noch mal fragst. Ich weiß auch, dass ich jetzt nichts mehr sage. Nimm einen Keks. Nein. Doch nicht. | Reden: Orakel-Oma, Gespräch erschöpft |
| W3\_ABS\_SCH\_0090 | Schmidt | Ich habe Ihnen alles mitgeteilt, Herr Max, und zwar zweimal, das zweite Mal langsamer, zu Ihrem Schutz | Reden: Schmidt, Gespräch erschöpft |
| W3\_ABS\_SCH\_0100 | Schmidt | Weitere Auskünfte nur mit Formular, das Formular gibt es nur mit Auskunft, guten Tag | Reden: Schmidt, Gespräch erschöpft |
| W3\_ABS\_KAL\_0110 | Kalle | Ich hab dir alles erklärt. Zweimal. Einmal davon richtig. Rate, welches. | Reden: Kalle, Gespräch erschöpft |
| W3\_ABS\_KAL\_0120 | Kalle | Nicht jetzt. Ich sortier gerade meine Kabel. Nach Gefühl. | Reden: Kalle, Gespräch erschöpft |
| W3\_ABS\_HAU\_0130 | Modell 08/15 | Servus, Bursche. Mehr hab ich nicht im Programm. Servus ist bei mir Begrüßung, Abschied und Unterhaltung. | Reden: Hausmeister, Gespräch erschöpft |
| W3\_ABS\_HAU\_0140 | Modell 08/15 | Ich hab dir alles gesagt, was auf meinem Zettel steht, Bursche, bitte sehr. Der Rest ist Wischen. | Reden: Hausmeister, Gespräch erschöpft |

## 19. Pixel auf Mensch und Gegenstand

Pixel wird als Gegenstand aus dem Inventar auf eine Figur oder einen Hotspot gezogen. Nur in der Realität möglich, weil Pixel in der Simulation nicht dabei ist. Auf Figuren eine Zeile, auf Gegenständen eine Schnuppern-Zeile.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_STR\_PIX\_1010 | Pixel | Er sieht mich an und schreibt nichts auf. // Das ist das größte Kompliment, das dieser Mann zu vergeben hat. Ich nehme es an. | Pixel auf Deckert |
| W3\_STR\_PIX\_1020 | Pixel | Vier Finger pro Hand. Ich habe vier Pfoten mit je fünf Zehen. Er rechnet nach. Er ist enttäuscht. Wir werden keine Freunde. | Pixel auf Herrn Vier |
| W3\_STR\_PIX\_1030 | Pixel | Eine Strickjacke, weich und warm. Ich würde darauf schlafen, wenn er stillstünde. // Er steht still. Sehr still sogar. Ich überlege ernsthaft. | Pixel auf Morphäus |
| W3\_STR\_PIX\_1040 | Pixel | Er weint in die Nudeln, und ich sitze daneben. Er hört kurz auf. Dann weint er lauter. Ich habe diese Wirkung. | Pixel auf weinenden Mann |
| W3\_STR\_PIX\_1050 | Pixel | Sie streitet mit dem Schirm. Ich stelle mich auf die Seite des Schirms. Sie hält mich für unhöflich. Der Schirm hält mich für weise. | Pixel auf Frau mit Regenschirm |
| W3\_STR\_PIX\_1060 | Pixel | Er spielt für mich. Ein Lied. Es heißt „Katze im Regen“. Ich bin gerührt und würde trotzdem lieber drinnen sein. | Pixel auf Straßenmusiker |
| W3\_STR\_PIX\_1070 | Pixel | Brühe, Nudeln, vier Stück. Ich habe nur am Dampf gerochen und habe jetzt weniger Hunger als vorher. // Das muss man erst mal schaffen. | Pixel auf Nudeltopf |
| W3\_STR\_PIX\_1080 | Pixel | Der Hörer riecht nach tausend Ohren. Ich höre rein. Regen. Jemand ruft an, um Regen vorzuspielen. Das ist Kunst oder Einsamkeit. | Pixel auf Telefonzelle |
| W3\_STR\_PIX\_1090 | Pixel | Ein nasses Papiereinhorn. Ich habe nur geschnuppert, und schon knickt das Horn ab. Das war der Regen, falls jemand fragt. | Pixel auf Origami-Einhorn |
| W3\_STR\_PIX\_1100 | Pixel | Das Plakat riecht nach nichts. Pizza, die nach nichts riecht. Das ist die Zukunft, und sie ist eine Enttäuschung. | Pixel auf Pizza-Plakat |
| W3\_APO\_PIX\_1010 | Pixel | Ich setze mich vor die Linse. Sie scannt mich. Sie sagt: „Kein Symptom. Nur Haltung.“ Endlich versteht mich eine Maschine. | Pixel auf Pastillenautomat |
| W3\_BAS\_PIX\_1010 | Pixel | Kabel um den Hals, Schraubenzieher im Mund, Headset. // Er riecht nach Tee und Panik. Ich setze mich auf seinen Laptop. Er tippt weiter. Respekt. | Pixel auf Kalle |
| W3\_BAS\_PIX\_1020 | Pixel | Sie isst Nudeln mit Sonnenbrille, nachts, drinnen. Ich sitze neben ihr und starre auf den Karton. Sie gibt mir eine Nudel. Eine. Von vier. | Pixel auf Rebellin |
| W3\_BAS\_PIX\_1030 | Pixel | Werkzeuggürtel. Ich klettere dran hoch. Er sagt nichts. Die Sonnenbrille sagt auch nichts. Wir haben uns verstanden. | Pixel auf Rebell |
| W3\_BAS\_PIX\_1040 | Pixel | Er piept. Ich schnurre. Wir reden eine Minute. Er hat Meinungen über Kalle, die ich nicht wiederholen werde. Aber sie sind richtig. | Pixel auf Piepsi, nach Rätsel 13 |
| W3\_BAS\_PIX\_1050 | Pixel | Er riecht nach Rost und ein bisschen so, als warte er seit Jahren auf Kaffee. Schlecht gelaunt, würde ich sagen. Ich mag ihn jetzt schon. | Pixel auf Piepsi, vor Rätsel 13 |
| W3\_BAS\_PIX\_1060 | Pixel | Die Kapsel riecht nach dir. Nach Hoodie, Regen und dem Rest der Suppe. Ich lege mich auf den Deckel. Warm. Gut. Bleib ruhig drüben. | Pixel auf Max' Kapsel, zweites Mal; Max schläft |
| W3\_BAS\_PIX\_1070 | Pixel | Tastatur. Warm. Genau so breit wie ich. Sie wurde für mich gebaut, und jemand hat vergessen, es mir zu sagen. | Pixel auf Terminal |
| W3\_BAS\_PIX\_1080 | Pixel | Pizzakarton, leer. Der Geruch ist noch da. Ein Karton, der nach Essen riecht und keins hat. Wie ein Versprechen von Max. | Pixel auf Pizzakartons |
| W3\_BAS\_PIX\_1090 | Pixel | Ein Handtuch, trocken, Baumwolle. Ich wickle mich ein und komme nicht wieder heraus. // Ruf mich, wenn es Thunfisch gibt. Oder lass es, dann bleibe ich eben hier drin. | Pixel auf Handtuch |
| W3\_BAS\_PIX\_1100 | Pixel | Er summt, ich schnurre, wir harmonieren. Dann summt er lauter. // Er will die Bühne für sich. Das kann ich ihm nicht übelnehmen, ich will sie auch. | Pixel auf Großrechner |
| W3\_BAS\_PIX\_1110 | Pixel | Kalter Kaffee. Zäh. Riecht nach einer Woche. Ich rieche daran und bin drei Tage wach. | Pixel auf Kalles Tasse, vor Rätsel 13 |
| W3\_BAS\_PIX\_1120 | Pixel | Der Schacht riecht nach Metall und Zugluft, also nach Abenteuer, und Abenteuer hasse ich. Ich gehe trotzdem hinein, denn er ist eng. | Pixel auf Lüftungsschacht |
| W3\_BAS\_PIX\_1130 | Pixel | Hundert Schalter. Alle riechen nach alten Fingern. Keiner nach Fisch. Das Schiff ist nirgendwohin geflogen, wo es Fisch gab. | Pixel auf Steuerpult |
| W3\_BAS\_PIX\_1140 | Pixel | Das Plakat riecht nach Druckerschwärze und Blümchen. Ich kratze an der Schürze. Sie hat es verdient. Vorbeugend. | Pixel auf Plakat M.U.T.T.I. |
| W3\_EING\_PIX\_1010 | Pixel | Er riecht nach Blech und feuchtem Mopp, und er verbeugt sich vor mir. Endlich jemand in dieser Welt, der weiß, wie man mit mir umgeht. | Pixel auf Hausmeister |
| W3\_EING\_PIX\_1020 | Pixel | Der Eimer riecht nach Seife. Ich habe nur probeweise daran gerochen, und selbst das war ein Fehler. // Mir ist jetzt schlecht. | Pixel auf Wischeimer |
| W3\_EING\_PIX\_1030 | Pixel | Die Panzertür riecht nach Stahl. Dahinter: Kabel. Kabel riechen nach warm. Lass mich rein. | Pixel auf Panzertür |
| W3\_EING\_PIX\_1040 | Pixel | Zettel und Reißzwecken. Hunderte Testpersonen und kein Kuchen. Ich rieche die Enttäuschung. Sie riecht wie Papier. | Pixel auf Pinnwand |
| W3\_BAS\_PIX\_1150 | Pixel | Knochenförmig. Für Hunde. Ich schnuppere einmal. Ich werde dieses eine Mal nie wieder gutmachen können. | Pixel auf Hundekuchen |
| W3\_BAS\_PIX\_1160 | Pixel | Ein Keks mit Zettel. Ich lecke am Keks, dann am Zettel, und der Zettel schmeckt besser. Wer backt so etwas? | Pixel auf Glückskeks |
| W3\_BAS\_PIX\_1170 | Pixel | Die Zelle ist kalt und riecht nach Metall. Ich lege mich nicht drauf. Schlimmeres kann ich über einen Gegenstand nicht sagen. | Pixel auf Energiezelle, Realität |

## 20. Hinweise (Hilfe-Pfote)

Drei Stufen je Rätselschritt, vom Stups bis zur Lösung, nach den Regeln in `05-spielsysteme.md`. Ausgabeweg je Ebene: Realität neben Max, Simulation aus dem Radiowecker auf der Straße oder aus Omas Küchenradio, im Büroturm als Text auf dem Terminal, Labor aus dem Lautsprecher. Die Nummern folgen der Rätselnummer: 01xx für Rätsel 1, 09xx und 10xx für die vier Schritte von Rätsel 9, 14xx für Rätsel 13.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| W3\_HINT\_PIX\_0010 | Pixel | Mir fällt gerade nichts ein, was du tun müsstest. Genieß es. In dieser Welt hält so etwas nie lange. | Nichts offen |
| W3\_HINT\_PIX\_0020 | Pixel | Der Mann mit dem Hut hat die Gasse freigegeben. Da hinten steht ein Automat, und ich habe das Gefühl, er wartet auf dich. | Wegweiser: Apothekengasse noch nie betreten, nach Rätsel 1 |
| W3\_HINT\_PIX\_0030 | Pixel | Die Tür am Glaseingang redet jetzt mit jedem. Dahinter geht es nach oben. Weit nach oben. | Wegweiser: Büroturm noch nie betreten, nach Rätsel 5 |
| W3\_HINT\_PIX\_0040 | Pixel | Irgendwo an dieser Straße backt jemand, der schon weiß, dass du gleich klingelst. Ich rieche es bis hierher. | Wegweiser: Küche der Orakel-Oma noch nie betreten, nach Rätsel 3 |
| W3\_HINT\_PIX\_0050 | Pixel | In der Unterstadt gibt es eine Panzertür, an der wir noch nie waren. // Ich gehe ungern irgendwohin, wo ich noch nie war. Du bist da weniger empfindlich. | Wegweiser: Laboreingang noch nie betreten |
| W3\_HINT\_PIX\_0060 | Pixel | Kalles Leitung liegt. Das Labor ist jetzt nur noch ein Nickerchen entfernt. Mit Nickerchen kenne ich mich aus. | Wegweiser: Testkammer 1 noch nie betreten, nach Rätsel 9a |
| W3\_HINT\_PIX\_0070 | Pixel (aus dem Lautsprecher) | Die Tür zur nächsten Kammer steht offen. M.U.T.T.I. hat den nächsten Test schon vorbereitet. Den Kuchen eher nicht. | Wegweiser: Testkammer 2 noch nie betreten, nach Rätsel 9b |
| W3\_HINT\_PIX\_0080 | Pixel (aus dem Lautsprecher) | Noch eine Kammer. Laut M.U.T.T.I. die letzte. Ich zähle trotzdem mit. | Wegweiser: Testkammer 3 noch nie betreten, nach Rätsel 9c |
| W3\_HINT\_PIX\_0090 | Pixel (aus dem Lautsprecher) | Hinter Kammer 3 wird es warm. Da liegt der Kern, und M.U.T.T.I. wartet dort auf dich. Sie freut sich nicht. | Wegweiser: Kern noch nie betreten, nach Rätsel 9d |
| W3\_HINT\_PIX\_0100 | Pixel | Aus dem Turm kommst du allein nicht raus. Ich stehe in der Basis direkt neben deiner Kapsel. Wechsle zu mir. | Wegweiser: Max sitzt im Büroturm fest, der Schritt geht nur mit Pixel |
| W3\_HINT\_PIX\_0110 | Pixel | Der Mann mit dem Hut will wissen, was ein Mensch an deiner Stelle täte. Menschen tun dabei selten das Richtige. // Sieh dir an, was die Leute hier auf der Straße treiben. Vernünftig ist davon nichts. | R1a Beobachtungen, Stufe 1 |
| W3\_HINT\_PIX\_0120 | Pixel | Sieh dir die Leute auf der Straße an. Den Weinenden, die mit dem Schirm, den mit der Musik. // Keiner von denen tut etwas Vernünftiges. Genau das brauchst du. | R1a, Stufe 2 |
| W3\_HINT\_PIX\_0130 | Pixel | Sieh dir den weinenden Mann, die Frau mit dem Schirm und den Musiker an. Dann stehen ihre Dummheiten in deinem Notizbuch. Dann geh zum Hut. | R1a, Stufe 3 |
| W3\_HINT\_PIX\_0140 | Pixel | Du hast die Antworten im Notizbuch. Jetzt musst du sie nur noch aussprechen, statt nachzudenken. // Für dich sollte das, bei allem Respekt, nicht besonders schwer sein. | R1b Test, Stufe 1 |
| W3\_HINT\_PIX\_0150 | Pixel | Bei jeder Frage fällt die vernünftige Antwort durch. Nimm die, die klingt, als hätte sie jemand von der Straße gesagt. | R1b, Stufe 2 |
| W3\_HINT\_PIX\_0160 | Pixel | Schildkröte: mit ihr streiten. Regen: Synthesizer spielen. Suppe: reinheulen. Ich sage das nur einmal. Ich habe es jetzt einmal gesagt. | R1b, Stufe 3 |
| W3\_HINT\_PIX\_0210 | Pixel | Der Mann in der Strickjacke will ein Erkennungsgericht, der Koch kennt eine Zahl. // Du musst übersetzen. Du bist schlecht darin, aber es ist nur eine Zahl. | R2 Bestellung, Stufe 1 |
| W3\_HINT\_PIX\_0220 | Pixel | Zwei mal zwei. Wie viel ist das? // Sag es nicht mir, ich weiß es längst. Sag es dem Koch, der wartet auf genau eine Zahl. | R2, Stufe 2 |
| W3\_HINT\_PIX\_0230 | Pixel | Bestell „die Nummer vier“. Nicht zwei mal zwei. Vier. Er versteht nur Vier. Ich verstehe nur Thunfisch. Jeder hat sein Wort. | R2, Stufe 3 |
| W3\_HINT\_PIX\_0310 | Pixel | Der Automat will ein Symptom sehen, nicht hören. Etwas, das sich wiederholt. Ich wiederhole mich nie. Aber ich könnte. Gegen Bezahlung. | R3a Déjà-vu, Stufe 1 |
| W3\_HINT\_PIX\_0320 | Pixel | Ich könnte am Automaten vorbeilaufen. Dann noch mal. Genau gleich. // Du müsstest mich nur darum bitten. Danach sagst du dem Automaten, was du gesehen hast. | R3a, Stufe 2 |
| W3\_HINT\_PIX\_0330 | Pixel | Benutz mich hier in der Gasse, dann laufe ich zweimal gleich am Automaten vorbei. // Danach Automat benutzen, „Déjà-vu“ wählen. Ich will dafür Fisch. | R3a, Stufe 3 |
| W3\_HINT\_PIX\_0340 | Pixel | Zwei Pastillen. Eine macht es bequem, eine macht es wahr. Du weißt, welche du nehmen würdest. Nimm die andere. | R3b Wahl, Stufe 1 |
| W3\_HINT\_PIX\_0350 | Pixel | Die blaue führt aufs Sofa. Da warst du schon, sechzehn Jahre lang. // Vierzehn Jahre davon war ich dabei, und ich kann dir versichern: Es war nicht spannend. | R3b, Stufe 2 |
| W3\_HINT\_PIX\_0360 | Pixel | Nimm die rote. Zweimal in der Tasche anklicken, dann ist sie geschluckt. // Ich fange dich nicht auf. Das macht der Mann in der Strickjacke. | R3b, Stufe 3 |
| W3\_HINT\_PIX\_0410 | Pixel (aus dem Küchenradio) | Die Oma weiß, dass du das Sparschwein zerschlägst. Sie sagt es dir ins Gesicht. // Benutze das. Alles, was einem ins Gesicht gesagt wird, kann man umdrehen. | R4 Sparschwein, Stufe 1 |
| W3\_HINT\_PIX\_0420 | Pixel (aus dem Küchenradio) | Wenn etwas sowieso passiert, kann man es auch gleich hinter sich bringen. Sag ihr das. Höflich. Oma-höflich. | R4, Stufe 2 |
| W3\_HINT\_PIX\_0430 | Pixel (aus dem Küchenradio) | Frag sie erst nach dem Sparschwein, dann sag: „Wenn ich es sowieso zerschlage, gib es mir gleich.“ // Sie seufzt und gibt es dir. Sie weiß es schon. | R4, Stufe 3 |
| W3\_HINT\_PIX\_0510 | Pixel (aus dem Radiowecker) | Die Tür ist zu und sagt nichts. Der Mann davor ist offen und sagt alles. // Das ist falsch herum. Fast so, als könnte man es umdrehen. | R5 Tür, Stufe 1 |
| W3\_HINT\_PIX\_0520 | Pixel (aus dem Radiowecker) | Kneif die Augen zusammen und sieh dir die Tür an. Zweimal. Da hängen Wörter dran. Wörter kann man verschieben. | R5, Stufe 2 |
| W3\_HINT\_PIX\_0530 | Pixel (aus dem Radiowecker) | Code-Sicht öffnen, erst „verschlossen“ an der Tür anklicken, dann „gesprächig“ an Schmidt. Die Tür redet, er schweigt, du gehst durch. | R5, Stufe 3 |
| W3\_HINT\_PIX\_0610 | Pixel (aus dem Terminal) | Nur das Original kann die Kopien wegschicken. Alle tragen Hausschuhe. // Aber nur einer trägt das Wort „Original“. Wörter sieht man in der Code-Sicht. | R6a Tasse, Stufe 1 |
| W3\_HINT\_PIX\_0620 | Pixel (aus dem Terminal) | Du kannst das Original nicht befehligen. Aber du kannst etwas befehligen, das du in der Hand hältst. // Eine Tasse zum Beispiel. Tassen sind Kopien. Alle. | R6a, Stufe 2 |
| W3\_HINT\_PIX\_0630 | Pixel (aus dem Terminal) | Nimm die Tasse vom Wasserspender. // Code-Sicht: „Original“ am hintersten Schmidt gegen „Kopie“ an der Tasse tauschen. Dann hören alle auf die Tasse. | R6a, Stufe 3 |
| W3\_HINT\_PIX\_0640 | Pixel (aus dem Terminal) | Die Tasse ist jetzt der Chef. Chefs geben Befehle. Tassen nicht. Also musst du es für sie tun. | R6b Befehl, Stufe 1 |
| W3\_HINT\_PIX\_0650 | Pixel (aus dem Terminal) | Was macht man mit dreißig Angestellten, die im Weg stehen? Man schickt sie essen. // Ich würde mitgehen, aber ich bin in einer anderen Ebene, und hier gibt es keine Kantine. | R6b, Stufe 2 |
| W3\_HINT\_PIX\_0660 | Pixel (aus dem Terminal) | Benutze die Tasse mit den Klonen und schick sie in die Mittagspause. Das Original gibt dir danach die Brille und die Akte. Freiwillig. Fast. | R6b, Stufe 3 |
| W3\_HINT\_PIX\_0710 | Pixel (aus dem Terminal) | Der Turm hat keinen Ausgang. Dein Körper schon. Der liegt hier. Jemand muss ihn umstecken. Der Jemand hat Fell und sieht keine Farben. | R7a Farbcode, Stufe 1 |
| W3\_HINT\_PIX\_0720 | Pixel (aus dem Terminal) | An der Wand stehen drei Farben mit drei Formen. Schreib sie ab. // Dann tipp sie am Terminal. Ich lese mit. Kalle liest vor. Es wird peinlich. | R7a, Stufe 2 |
| W3\_HINT\_PIX\_0730 | Pixel (aus dem Terminal) | Den Farbcode an der Wand ansehen und abschreiben, dann das Terminal mit dem Zettel benutzen. Danach wechselst du zu mir. | R7a, Stufe 3 |
| W3\_HINT\_PIX\_0740 | Pixel | Drei Kabel, drei Buchsen, ein Kater. Die Farben sind nichts für mich. Welche Form in welche Farbe gehört, weiß nur Max. | R7b Kabel, Stufe 1 |
| W3\_HINT\_PIX\_0750 | Pixel | Kreis zu Rot, Dreieck zu Grün, Quadrat zu Gelb. In der Reihenfolge von der Wand. Wenn Max quakt, war es die falsche. | R7b, Stufe 2 |
| W3\_HINT\_PIX\_0760 | Pixel | Als ich: Kabel mit Kreis in die rote Buchse, Dreieck in die grüne, Quadrat in die gelbe. // Dann wacht er auf und tut, als wäre es seine Idee gewesen. | R7b, Stufe 3 |
| W3\_HINT\_PIX\_0810 | Pixel | Der Blechkopf sucht eine Frau. Seit neunzehn Jahren. Er hat nur den Namen. Namen stehen irgendwo. Auf Papier. In Zellen. | R8 Hausmeister, Stufe 1 |
| W3\_HINT\_PIX\_0820 | Pixel | In der Telefonzelle liegt ein Telefonbuch. Da steht sie drin. // Siebenundvierzig Mal. Ein Hausmeister mit Liste ist ein glücklicher Hausmeister. | R8, Stufe 2 |
| W3\_HINT\_PIX\_0830 | Pixel | Reiß die Seite „Konner, Sahra“ aus dem Telefonbuch und gib sie dem Roboter. // Er zieht los. Wenn du Öl hast, öl ihn vorher. Dann mag er dich. Einer muss. | R8, Stufe 3 |
| W3\_HINT\_PIX\_0910 | Pixel | Hinter der Panzertür ist kein Labor, nur ein Anschluss. Das Labor ist ein Traum. Man kommt per Kabel hin. Kalle hat Kabel. Kalle ist Kabel. | R9a Leitung, Stufe 1 |
| W3\_HINT\_PIX\_0920 | Pixel | Die Karte hast du ja schon. Schiebe sie einfach in den Leser. // Hinter der Tür steckt bloß noch ein Anschluss, und Kabel hat Kalle. Der hat eh mehr Kabel als Freunde. | R9a, Stufe 2 |
| W3\_HINT\_PIX\_0930 | Pixel | Zugangskarte an den Leser, Anschluss benutzen, Kalle legt die Leitung. Dann zurück zur Kapsel und hinlegen. Du wachst im Labor auf. | R9a, Stufe 3 |
| W3\_HINT\_PIX\_0940 | Pixel (aus dem Lautsprecher) | Der Schalter will Gewicht. Du hast keins. Der Würfel hat welches. Er steht nur nicht drauf. Er hat eine Stellenbeschreibung. | R9b Kammer 1, Stufe 1 |
| W3\_HINT\_PIX\_0950 | Pixel (aus dem Lautsprecher) | Code-Sicht. Am Würfel steht „schwer“, an dir „leicht“. Du weißt, was Wörter tun, wenn man zwei anklickt. | R9b, Stufe 2 |
| W3\_HINT\_PIX\_0960 | Pixel (aus dem Lautsprecher) | „Schwer“ von Bernd mit „leicht“ von dir tauschen, dann auf den Schalter stellen. // Bernd ist danach beleidigt. Gewöhn dich dran. Ich bin es seit Jahren. | R9b, Stufe 3 |
| W3\_HINT\_PIX\_0970 | Pixel (aus dem Lautsprecher) | Der Laser ist tödlich. Das Huhn ist harmlos. Zwei Wörter, die am falschen Ort hängen. | R9c Kammer 2, Stufe 1 |
| W3\_HINT\_PIX\_0980 | Pixel (aus dem Lautsprecher) | Nimm das Huhn erst mit. Dann tausch. Ein tödliches Huhn in der Tasche ist immer noch besser als ein tödlicher Laser vor der Nase. | R9c, Stufe 2 |
| W3\_HINT\_PIX\_0990 | Pixel (aus dem Lautsprecher) | Huhn vom Sockel nehmen, Code-Sicht: „tödlich“ vom Laser gegen „harmlos“ vom Huhn. // Durch den Laser gehen. Er quietscht. Das war's. | R9c, Stufe 3 |
| W3\_HINT\_PIX\_1000 | Pixel (aus dem Lautsprecher) | Zwei Probleme: eine Tür, die zu ist, und ein Würfel, der davorsteht. Zwei Tausche. Das ist ein Lehrplan. | R9d Kammer 3, Stufe 1 |
| W3\_HINT\_PIX\_1010 | Pixel (aus dem Lautsprecher) | Die Tür war schon mal „verschlossen“, und jemand war „gesprächig“. Du kennst den Tausch. // Und für den Würfel hast du etwas Leichtes in der Tasche. Es quietscht. | R9d, Stufe 2 |
| W3\_HINT\_PIX\_1020 | Pixel (aus dem Lautsprecher) | Erst „verschlossen“ (Tür) gegen „gesprächig“ (Lautsprecher). // Dann „schwer“ (Bernd) gegen „leicht“ (Huhn). Bernd schwebt weg, die Tür redet, du gehst. | R9d, Stufe 3 |
| W3\_HINT\_PIX\_1110 | Pixel (aus dem Lautsprecher) | Sie hält sich an drei Regeln. Du hast drei Regeln im Notizbuch. Halt sie ihr vor. // Aber nicht irgendwie. Jede Antwort sagt dir, welche als Nächstes passt. | R10 Paradoxon, Stufe 1 |
| W3\_HINT\_PIX\_1120 | Pixel (aus dem Lautsprecher) | Fang mit dem Beschützen an. Sie wird sagen, dass sie dich beschützt. // Dann frag nach dem, was sie für Beschützte versprochen hat. Dann sag, warum es das nie gab. | R10, Stufe 2 |
| W3\_HINT\_PIX\_1130 | Pixel (aus dem Lautsprecher) | Regel 1, dann Regel 2, dann Regel 3. Beschützen, Kuchen, Zucker. Sie wird kurz nachdenken und dann sehr lange nicht mehr. | R10, Stufe 3 |
| W3\_HINT\_PIX\_1210 | Pixel (aus dem Lautsprecher) | Die Zelle ist heiß. Du hast etwas Kaltes dabei. Oder du kennst jemanden, der ein Fenster aufmachen kann. Beides geht. Eins davon bin ich. | R11 Kern, Stufe 1; ohne W3\_ZELLE\_KALT |
| W3\_HINT\_PIX\_1215 | Pixel (aus dem Lautsprecher) | Die Zelle ist jetzt kalt. Mehr musst du mit ihr nicht anstellen. | R11, Stufe 1; nur W3\_ZELLE\_KALT |
| W3\_HINT\_PIX\_1220 | Pixel (aus dem Lautsprecher) | Code-Sicht: An der Zelle steht „heiß“, an den Keksen in deiner Tasche „kalt“. // Oder: Wechsle zu mir, ich öffne das Fenster über deiner Kapsel. Schnee. | R11, Stufe 2; ohne W3\_ZELLE\_KALT |
| W3\_HINT\_PIX\_1225 | Pixel (aus dem Lautsprecher) | Nimm sie. Sie beißt nicht mehr. | R11, Stufe 2; nur W3\_ZELLE\_KALT |
| W3\_HINT\_PIX\_1230 | Pixel (aus dem Lautsprecher) | „Heiß“ von der Zelle gegen „kalt“ von den Keksen tauschen. // Oder: zu mir wechseln und als ich das Fenster in der Basis öffnen. Dann die Zelle nehmen und nach Hause. | R11, Stufe 3; ohne W3\_ZELLE\_KALT |
| W3\_HINT\_PIX\_1235 | Pixel (aus dem Lautsprecher) | Nimm die Energiezelle. Danach geht es nach Hause, ganz von allein. | R11, Stufe 3; nur W3\_ZELLE\_KALT |
| W3\_HINT\_PIX\_1310 | Pixel | Herr Vier sucht seit elf Jahren eine Zutat. Die Oma hat sie dir gegeben. // In Schreibschrift. Hier draußen sieht sie anders aus. Alles sieht hier anders aus. | R12 Glückskeks, Stufe 1 |
| W3\_HINT\_PIX\_1320 | Pixel | Sieh in dein Inventar. Die Rezeptkarte ist ein Keks geworden. Mit Zettel. Wer liest Zettel aus Keksen? Köche, offenbar. | R12, Stufe 2 |
| W3\_HINT\_PIX\_1330 | Pixel | Gib Herrn Vier den Glückskeks. Er bricht ihn auf, weint, kocht und gibt dir die Karte für die Panzertür. Alles in vier Minuten. | R12, Stufe 3 |
| W3\_HINT\_PIX\_1410 | Pixel | Kalle kann nichts übersetzen, weil er seine Tabelle verloren hat. // Der rostige Eimer in der Ecke hat eine Kopie. Er braucht nur einen Grund aufzuwachen. | R13 Tasse, Stufe 1; nur W3\_TABELLE\_BEKANNT |
| W3\_HINT\_PIX\_1415 | Pixel | Der Mann mit dem Schraubenzieher heißt Kalle. Er übersetzt Miau, sagt er, aber nur mit seiner Tabelle, und die ist weg. // Der rostige Eimer in der Ecke hat eine Kopie. Er braucht nur einen Grund aufzuwachen. | R13, Stufe 1; ohne W3\_TABELLE\_BEKANNT |
| W3\_HINT\_PIX\_1420 | Pixel | Siehst du die Tasse am Tischrand? Siehst du den rostigen Blechkerl darunter? // Siehst du mich? Ich bin eine Katze. Du siehst, worauf das hinausläuft. | R13, Stufe 2 |
| W3\_HINT\_PIX\_1430 | Pixel | Wechsle zu mir und benutze Kalles Tasse. Sie fällt. Der Kaffee weckt Piepsi. // Piepsi druckt die Tabelle. Ich übernehme keine Verantwortung. Ich übernehme nie welche. | R13, Stufe 3 |
| W3\_HINT\_PIX\_9995 | Pixel | Ich rechne noch. Bitte warten. // Das sage ich nur, weil in dieser Welt jeder Toaster das sagt, und ich möchte nicht auffallen. | Wartezeile, nächste Stufe noch gesperrt |
