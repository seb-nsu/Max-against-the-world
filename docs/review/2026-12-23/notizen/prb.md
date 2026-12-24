# Prüfer prb: Animationen der PRs 154, 155, 156, 157, 161, 162, 163, 164, 165

Stand: abgeschlossen, 23. Dezember 2026. Nur geprüft, nichts am Spiel geändert, nichts committet.

| PR | Commit | Animationen | Sprite sauber / brauchbar / schwach | Bewegung rund / brauchbar / schwach | gegen main besser / gleich |
|---|---|---|---|---|---|
| 154 | 77dd7540 | 11 | 3 / 7 / 1 | 6 / 5 / 0 | 10 / 1 |
| 155 | 38a2cbfa | 20 | 11 / 9 / 0 | 15 / 5 / 0 | 10 / 10 |
| 156 | 49dad006 | 9 | 5 / 4 / 0 | 6 / 3 / 0 | 8 / 1 |
| 157 | 6e5ba271 | 8 | 4 / 3 / 1 | 6 / 2 / 0 | 7 / 1 |
| 161 | 19e08467 | 10 | 6 / 4 / 0 | 7 / 3 / 0 | 10 / 0 |
| 162 | a7182763 | 37 | 23 / 14 / 0 | 28 / 8 / 1 | 25 / 12 |
| 163 | 83358a68 | 9 | 6 / 3 / 0 | 9 / 0 / 0 | 9 / 0 |
| 164 | 968927cf | 10 | 7 / 3 / 0 | 10 / 0 / 0 | 10 / 0 |
| 165 | 8fb707fa | 20 | 13 / 7 / 0 | 16 / 3 / 1 | 17 / 3 |
| Summe | | 134 | 78 / 54 / 2 | 103 / 29 / 2 | 106 / 28 |

Keine Animation ist schlechter als auf main, keine ist ganz neu. Die Zwischenbilder haben das Umspringen zwischen Stand und Pose fast überall beseitigt. Was bleibt, sind vor allem Mängel am Sprite, die schon auf main stehen und in die neuen Zwischenbilder übernommen wurden (falsche Armfarbe, fehlende Gegenstände, Gesicht in anderem Strich), und vier Gesten, die weiter nur aus zwei bis vier Zellen bestehen. Sieben Funde, R6-PR-201 bis R6-PR-207, stehen unten.

Nicht geprüft (Einzelheiten am Ende): neun Figuren stehen außerhalb der Raumaufnahme oder sind dort nicht zu sehen, fünf Aufnahmen zeigen nicht die Szene aus dem Spiel, kein Godot-Lauf, kein Ton, keine Fassungen aus PRs außerhalb dieser Liste.

Methode: je Animation das Prüfblatt aus `/home/user/pr-pruef/<NR>/` angesehen (Zeilen main, PR, Raum, Raum ganz), `messwerte.md` gelesen, bei Händen, Gesicht und Gegenständen die verschiedenen Zellen der Folge 2- bis 3-fach vergrößert (`werkzeuge/prb_zoom.py`, liest die Bilder aus Git, ändert nichts). Kein Godot gestartet, nichts neu erzeugt. Bildnummern zählen ab 0 in der Abspielfolge.

Urteile: Sprite sauber / brauchbar / schwach, Bewegung rund / brauchbar / schwach, gegen main besser / gleich / schlechter / neu.

## PR 154 (77dd7540): Zwischenbilder für 11 vorhandene Gesten, Welt 2 und 3

Alle elf sind auf main vorhanden und bekommen im PR gemalte Zwischenbilder (2 bis 4 Zellen werden 4 bis 15). Das Umspringen zwischen Stand und Pose ist damit überall weg. Größe und Fußlinie unverändert, keine halbtransparenten Bildpunkte, keine neuen Farben.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| archimedes / gruebeln | brauchbar | rund | besser | Größe in Ordnung; Farben siehe R6-PR-201; weiße Kästchen am Kinn siehe „Nicht geprüft“ | Zirkel wandert sauber von der rechten in die linke Hand (Bild 3), Hand am Bart gut lesbar; in Bild 3 liegen beide Hände als Knäuel am Zirkel, die hochgehende Hand in Bild 26 ist ein Klumpen mit Daumen. |
| beamter_1 / eindoesen | brauchbar | rund | besser | in Ordnung (sitzt hinter dem Tresen, Skala 0,68) | Kopf sinkt in vier Stufen auf die Rolle, Aufschrecken mit runden Augen (Bild 31) ist gut; in Bild 34 und 35 ist das Gesicht weicher gezeichnet als im Stand (Augenringe, Schädelkontur leicht ausgefranst). |
| beamter_2 / brille_putzen | brauchbar | brauchbar | besser | in Ordnung | Stempel wird jetzt sichtbar in den Gürtel gesteckt (Bild 3 bis 6), Brille ab, Putzen am Rocksaum; in Bild 4 bis 6 dreht sich der Oberkörper aus dem Profil fast frontal (Mitte springt 18,5 px), in Bild 9 ist die Brille nur noch zwei helle Punkte. |
| beamter_2 / haare_richten | schwach | brauchbar | gleich (Sprite), besser (Bewegung) | in Ordnung | Der Arm, der zum Kopf geht, ist dunkelbraun statt hautfarben und hat einen braunen Ärmel am hellen Hemd (Bild 5 bis 21); in Bild 5 und 6 ist die Hand eine Klaue aus vier Strichen. Der Fehler steht schon auf main, der PR hat ihn in die neuen Zwischenbilder übernommen. Siehe R6-PR-202. |
| bernd / davonschweben | sauber | rund | besser | in Ordnung (Würfel 59×56 px im Bild) | Würfel dreht sich jetzt in 13 Stufen statt 4 einmal um sich, Augen und Smiley bleiben formtreu. |
| brian / abwehren | brauchbar | rund | besser | in Ordnung; Farben siehe R6-PR-201 | Abwehrhände, Schild greifen, Zusammenzucken, Hand vors Gesicht: Mimik gut; im Rückweg fehlen in Bild 41 beide Arme (schmaler Rumpf, nur ein Handrest unten links), ein Bild lang. |
| brian / schild_richten | sauber | rund | besser | in Ordnung | Hände fassen die Schildecken, Schild wird gerade gezogen; in Bild 4 und 5 ein hellerer Fleck im Schild. |
| brian / seufzen | brauchbar | brauchbar | besser | in Ordnung | Blick nach oben mit offenem Mund ist gut lesbar; das Schild ist in der Geste ein Rechteck mit Kontur, im Stand ein heller Fleck ohne Kontur (schon auf main); Bild 3 mit weit vorgestrecktem Arm fällt aus der Reihe (Mitte springt 8 px). |
| cicero / armreif | brauchbar | brauchbar | besser | in Ordnung (steht auf dem Sockel) | Arm senkt sich jetzt in drei Stufen; in Bild 5 und 6 ist der Unterarm ein kurzer Stumpf mit dunklen Punkten, der Armreif ist erst ab Bild 7 als Reif zu erkennen. |
| cicero / raeuspern | sauber | rund | besser | in Ordnung | Faust vor dem Mund, Blick zur Seite, saubere Zwischenbilder. |
| cicero / toga_zupfen | brauchbar | brauchbar | besser | in Ordnung | Griff an den Kragen gut; die Pose ab Bild 17 (frontal, deutlich breiter, rundes Grinsegesicht) ist eine andere Körperform als der Stand, schon auf main so. |

## PR 155 (38a2cbfa): Zwischenbilder für 10 Gesten, Welt 2 bis 4; Fächerwedler und Fährmann mit nachgezogenem Gesicht

Zehn Gesten bekommen Zwischenbilder (2 bis 4 Zellen werden 5 bis 13). Bei Fächerwedler und Fährmann sind Stand und Reden nur im Gesicht nachgezogen (Fächerwedler 12 Bildpunkte an Nase und Kinn, Fährmann 52 bis 56 Bildpunkte an Auge und Nase), `staken` und `gaehnen_stab` sind bis auf diese Stelle bildgleich mit main. Fußlinie überall unverändert, keine halbtransparenten Bildpunkte, keine neuen Farben. Der Fächerwedler steht im Thronsaal bei x 1112 und ist auf keiner Raumaufnahme im Bild.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| deckert / stempeln | sauber | rund | besser | in Ordnung (161 px, Skala 0,74, Max 0,80; steht in der Schlange unter der Markise) | Neun Zellen statt drei: Stempel wird gehoben, gesenkt und mehrmals aufs Kissen in der unteren Hand gedrückt; Stempel und Hände bleiben formtreu. |
| dr_werbepause / megafon | brauchbar | rund | besser | in Ordnung (Skala 0,81, Max 0,84; steht neben dem Sessel) | Karton geht in drei Stufen hoch, Grinsen mit Zähnen ist gut; ab Bild 5 fehlt der Stern auf dem Karton und der Karton ist größer als in Bild 0 bis 4 (R6-PR-206). |
| dr_werbepause / aufkleber_polieren | brauchbar | brauchbar | besser | in Ordnung | 13 Zellen statt 2: Megafon sinkt (Bild 2 bis 4), Drehung nach vorn (Bild 5), Tuch poliert den Karton vor der Brust; in der Pose steht er frontal mit größerem Kopf, die Mitte springt 16 px, das Megafon ist in Bild 4 nur halb am Bein zu sehen. |
| empfangsdame / kaugummi | sauber | rund | besser | Größe in Ordnung (107 px, Skala 0,70, Max 0,73); Standort siehe „Nicht geprüft“ | Zwölf Zellen statt vier: Blase wächst (Bild 4 bis 14), platzt aufs Gesicht (Bild 18), Hand wischt sie weg (Bild 19, 20), Handy wieder hoch; Hände sauber, sehr lesbar. |
| erzaehler / fluestern | brauchbar | rund | besser | nicht geprüft (x 1200, außerhalb der Aufnahme) | Geht in drei Stufen in die Hocke, Hand hinter dem Mikro am Mund, Mappe bleibt unter dem Arm; in Bild 5 ist das Gesicht verwaschen (rosa Fleck statt Mund). |
| faecherwedler / idle | sauber | rund | gleich | nicht geprüft (nicht im Bild) | Nur die Kontur an Nase und Kinn ist geschlossen, sonst bildgleich mit main. |
| faecherwedler / talk | sauber | rund | gleich | nicht geprüft | Wie idle, Mundbilder unverändert. |
| faecherwedler / talk_alt | sauber | brauchbar | gleich | nicht geprüft | Vier Bilder, unverändert bis auf die Gesichtskontur; kein Aufruf im Code. |
| faecherwedler / ruhe_gemalt | sauber | rund | gleich | nicht geprüft | Wie idle; kein Aufruf im Code. |
| faecherwedler / arm_ausschuetteln | brauchbar | rund | besser | nicht geprüft | Zehn Zellen statt vier: Hand löst sich vom Stiel, Arm wird vor dem Körper und nach hinten ausgeschüttelt; in Bild 3 und 4 ist die Hand ein dunkler Knäuel, in Bild 8 hängt der Arm überlang nach hinten mit Hakenhand, ab Bild 20 ist die Faust am Stiel dunkelbraun statt hautfarben. |
| faecherwedler / bauch | brauchbar | rund | besser | nicht geprüft | Sieben Zellen statt drei: Wedel wird abgestellt, Hand geht an den Bauch, Rücken krümmt sich; der Stiel reicht in der Pose bis zum Boden und ist damit gut doppelt so lang wie im Stand (schon auf main), in Bild 3 und 4 ein hautfarbener Streifen am linken Rand des Schurzes. |
| faehrmann / idle | sauber | rund | gleich | Größe in Ordnung (Skala 0,92, Max 0,94); im Raum dunkelrot statt orange, siehe R6-PR-201 | Auge und Nase leicht nachgezogen, sonst bildgleich mit main. |
| faehrmann / talk | sauber | rund | gleich | wie idle | Sechs Mundbilder, unverändert bis auf das Gesicht. |
| faehrmann / talk_alt | sauber | brauchbar | gleich | wie idle | Vier Bilder, unverändert bis auf das Gesicht; kein Aufruf im Code. |
| faehrmann / ruhe_gemalt | sauber | rund | gleich | wie idle | Wie idle; kein Aufruf im Code. |
| faehrmann / bart_kratzen | brauchbar | rund | besser | in Ordnung; Farben siehe R6-PR-201 | Acht Zellen statt drei: Bettelhand geht zum Kinn, Finger kratzen (Bild 6, 8), Faust am Bart (Bild 9, 10); in Bild 3 ist der Stab ausgefranst mit dunklen Flecken, in Bild 4 ist die Hand am Stab ein dunkler Klumpen, die Finger kratzen neben dem Bart statt darin. |
| faehrmann / gaehnen | brauchbar | rund | besser | in Ordnung; Farben siehe R6-PR-201 | Elf Zellen statt drei: Hand geht vor den Mund, Hut rutscht in den Nacken, Mund weit offen; starke Mimik. In Bild 4 und 5 ist der Hut gesprenkelt und die Krempe ausgefranst, ab Bild 9 sitzt der Hut als formloser Sack im Nacken und der kahle Kopf ist größer als im Stand. |
| faehrmann / gaehnen_stab | brauchbar | brauchbar | gleich | in Ordnung; Farben siehe R6-PR-201 | Unverändert vier Zellen: der Hut springt von Bild 16 auf 17 ohne Zwischenbild in den Nacken und von Bild 34 auf 35 zurück; hier keine Zwischenbilder ergänzt, obwohl `gaehnen` sie bekommen hat. |
| faehrmann / muenze | brauchbar | rund | besser | in Ordnung; Farben siehe R6-PR-201 | Sieben Zellen statt vier: Hand hebt die Münze, er beißt darauf (Bild 16, 17); die Münze ist ein dunkelbrauner Klumpen ohne Münzfarbe und in keinem Bild als Münze zu erkennen, beim Beißen dreht der Kopf aus dem Profil nach vorn (R6-PR-206). |
| faehrmann / staken | sauber | brauchbar | gleich | in Ordnung (Stab sticht vor ihm in den Sand); Farben siehe R6-PR-201 | Unverändert drei Zellen: Stand, ein Zwischenbild (Bild 3), zehn Bilder Ausfallschritt, die Mitte springt 9,5 px; kein Staken, nur eine gehaltene Pose. Weitere Fassung in PR 151. |

## PR 156 (49dad006): Zwischenbilder für 9 vorhandene Gesten, Welt 3 und 4

Wie PR 154: vorhandene Gesten mit mehr Zellen (2 bis 4 werden 4 bis 12). Fußlinie, Höhe und Farben unverändert, keine halbtransparenten Bildpunkte.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| fbi_agent / geraet | sauber | rund | besser | Größe in Ordnung (169 px, Max 0,85); steht in der Aufnahme von Max abgewandt (Aufnahme, kein Fund); Farben siehe R6-PR-201 | Gerät bleibt in Form und Hand, die freie Hand geht in vier Stufen an die Hüfte. |
| fbi_agent / lesen | brauchbar | brauchbar | gleich | wie oben | Nur eine Zelle mehr; aus dem kleinen Gerät wird in Bild 3 ein großer Block (Gegenstand wechselt die Form, schon auf main), das Gesicht ist in Bild 3 bis 18 weicher gemalt (orange Brauen statt dunkler Augenringe), vor der Brust ein grauer runder Fleck und ein braunes Gekritzel an den Händen (Bild 5). |
| fbi_agent / taste_geben | brauchbar | rund | besser | wie oben | Zwölf Zellen, das Reichen ist jetzt flüssig; das Gerät in der erhobenen Hand wird in Bild 2 ohne Übergang zu einem dunklen runden Ding (wohl die Taste), in Bild 17 ist die Hand leer, in Bild 18 ist das Gerät wieder da (R6-PR-206), das Gesicht wechselt zwischen Bild 3 und 4 den Zeichenstil (Augenringe weg, orange Brauen), offene Hand in Bild 13 ist sauber. |
| geier / eincremen | sauber | rund | besser | in Ordnung (70 px, sitzt auf dem Ast); Farben siehe R6-PR-201 | Spiegel hoch, Kopf unter den Flügel, Cremetopf bleibt im Fuß: jede Stufe lesbar, Gegenstände formtreu. |
| gerd_glueck / eigenwerbung | brauchbar | brauchbar | besser | in Ordnung (191 px, Max 0,95) | Ein Zwischenbild mehr (Bild 2); das Sakko wechselt zwischen Bild 3 (dunkle Pailletten-Punkte) und Bild 5 (glatt glänzend) das Muster, der Körper ist in der Pose fast doppelt so breit wie im Profil-Stand (beides schon auf main). |
| gerd_glueck / preisschild | brauchbar | brauchbar | besser | in Ordnung | Mikro sinkt jetzt in zwei Stufen an die Hüfte, Griff ans Preisschild lesbar; in Bild 6 ist der Kopf schmaler und das Kinn spitzer als im Stand, das Mikro unten links nur ein dunkler Klumpen. |
| hausmeister / lesen | sauber | rund | besser | Größe in Ordnung (192 px, Max 0,89); Max steht in der Aufnahme vor ihm (Aufnahme) | Zettel wird jetzt sichtbar gehoben und wieder gesenkt (Bild 17), Mopp lehnt in der Zeit am Bauch. |
| hausmeister / verbeugen | sauber | rund | besser | in Ordnung | Kopf neigt sich in drei Stufen, Mopp bleibt in der Hand. |
| hausmeister / ofentuer_halten | sauber | rund | besser | Raum nicht aussagekräftig (Szene ist im Finale, `finale.gd:753`; Aufnahme im Laboreingang) | Hände gehen gespreizt an die Tür und drücken, Auge wird beim Drücken zum Ring; Schleife ohne Sprung. |

## PR 157 (6e5ba271): Zwischenbilder für vorhandene Gesten, Welt 1 bis 4

Wie PR 154 und 156. Fußlinie und Höhe unverändert, keine halbtransparenten Bildpunkte.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| hieron / bart_streichen | sauber | rund | besser | in Ordnung (169 px, Max 0,99; steht wie auf main vor der Wanne); Farben siehe R6-PR-201 | Hand löst sich aus den verschränkten Armen und geht in drei Stufen an den Bart, Gesicht und Umhang bleiben gleich. |
| huhn / plustern | sauber | rund | besser | in Ordnung (38 px, sitzt im Korb) | Zehn Zellen statt vier, das Aufplustern schwillt gleichmäßig an und ab. |
| kalle / fluestern | brauchbar | brauchbar | besser | Kalle steht in der Aufnahme am rechten Bildrand und ist halb abgeschnitten (Position 900; Aufnahme, siehe „Nicht geprüft“) | Hand am Mund (Bild 9 bis 12) sauber mit Fingern; der Weg dorthin geht in Bild 4 über einen waagerecht nach vorn gestreckten Arm (Mitte springt 12,5 px), die Fingerspitzen sind in Bild 4 bis 7 dunkel statt hautfarben. |
| kalle / lachen | brauchbar | rund | besser | wie oben | Hand auf den Bauch, Kopf in den Nacken (Bild 8) mit breitem Lachen, gut lesbar; in Bild 4 hängt unter der Hand ein dunkler Strich, der Kopf in Bild 8 ist etwas größer gezeichnet. |
| kalle / tippen | sauber | rund | besser | wie oben | Laptop wird sichtbar aus der Tasche gezogen (Bild 3 bis 5), aufgeklappt (6, 7) und betippt (9 bis 13), Aufkleber bleiben gleich. Beste Gegenstands-Animation der Gruppe. |
| klon / umsehen | sauber | rund | besser | Größe in Ordnung (154 px, Max 0,77); Max verdeckt ihn in der Aufnahme (Aufnahme) | Kopf dreht über zwei Stufen nach vorn und zurück, Brille und Tasse bleiben formtreu. |
| kommissar / seufzen | schwach | brauchbar | gleich (Sprite), besser (Bewegung) | in Ordnung (154 px, Max 0,83) | Ab Bild 3 fehlen Zigarre und Stift ersatzlos, der graue Schnurrbart ist in Bild 4 bis 17 dunkelbraun, der Mantel einen Ton dunkler (6 neue Farben). Steht so schon auf main, der PR hat nur die Zwischenbilder 2 und 3 ergänzt. Siehe R6-PR-203. |
| kommissar / taste_geben | brauchbar | rund | besser | in Ordnung | 14 Zellen, das Reichen ist flüssig; die Zigarre fällt in Bild 3 weg und ist erst im letzten Bild wieder da, der Stift fehlt von Bild 4 bis 13, Mantel leicht heller als im Stand. Der Schnurrbart bleibt hier grau (anders als bei seufzen). |

## PR 161 (19e08467): Zwischenbilder für 10 vorhandene Gesten

Wie die vorigen. Fußlinie und Höhe unverändert, keine halbtransparenten Bildpunkte.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| max_kaesemann / tasche | brauchbar | brauchbar | besser | in Ordnung (Nil-Delta, Skala 0,93, Umhang und Brille sitzen) | Griff in die Bauchtasche jetzt in acht Stufen; der Hoodie bläht sich ab Bild 4 zu einem runden Bauch auf, fast doppelt so tief wie im Stand, und ist in Bild 3 bis 13 einen Ton heller als in Bild 0. Hände an der Tasche (Bild 10 bis 12) sind sauber. |
| modell_0815 / lesen | sauber | rund | besser | Größe in Ordnung (217 px, Max 0,96); in der Aufnahme von Opa und Max halb verdeckt (Aufnahme) | Wie hausmeister/lesen in PR 156 (gleiche Figur, anderes Blatt): Zettel heben und senken in Stufen. |
| modell_0815 / verbeugen | sauber | rund | besser | wie oben | Zehn Zellen, Kopf neigt sich weich, Mopp bleibt in der Hand. Eine weitere Fassung gibt es nicht; modell_0815/wischen und walk liegen in PR 148 und 149. |
| moderwort_kochloeffel / zaubern | sauber | rund | besser | Größe in Ordnung (183 px, Max 0,90); steht in der Aufnahme von Max abgewandt (Aufnahme) | Arm mit Kochlöffel hebt sich in drei Stufen, Löffel bleibt formtreu. Die Fassung mit Zauberstab (moderwort/zaubern) liegt in PR 172. |
| morphaeus / brille_hochschieben | sauber | rund | besser | in Ordnung (195 px, Max 0,95); Schild überdeckt Max in der Aufnahme (Aufnahme) | Schild wird gekippt und an die Hüfte genommen, die freie Hand greift mit zwei Fingern an die Brille; in Bild 6 und 7 hat das Schild keine Schriftzeilen. Weitere Fassung in PR 149. |
| morphaeus / haende_falten | brauchbar | rund | besser | in Ordnung | Hände falten sich vor dem Schild; das Schild verliert in Bild 7 die Schriftzeilen und ist in Bild 9 und 10 deutlich kleiner als im Stand. Weitere Fassung in PR 149. |
| morphaeus / schulterzucken | brauchbar | brauchbar | besser | in Ordnung | Offene Hand mit Fingern ist gut; Bild 7 und 8 sind in anderem Strich gemalt als 4, 5 und 9 bis 11 (Kopf mit mehr Haar, Schild heller und größer, Figur 8 px nach links versetzt), das gibt einen Ruck. Weitere Fassung in PR 149. |
| mutter / erschrocken | brauchbar | brauchbar | besser | Raum nicht geprüft: die Aufnahme zeigt eine leere Ecke des Dachbodens, im Bild lief eine Szene („Wird nach der Szene gespeichert“) | Wehendes Haar und großer Blick sind gut; der Schlüsselbund ist im Stand nicht da und taucht in Bild 2 in der vorgestreckten Hand auf, Kopf und Oberkörper sind in Bild 3 bis 9 sichtbar größer als im Stand (Mitte springt 13,5 px). |
| nebet / abschmecken | sauber | rund | besser | Größe in Ordnung (160 px, Max 0,90); Farben siehe R6-PR-201 (Haut und Schürze im Raum deutlich dunkler) | Kelle geht in sechs Stufen zum Mund, Augen schließen sich, Mehlfleck auf der Wange bleibt. Sehr sauber. |
| nebet / probieren | sauber | rund | besser | wie oben | Hand in die Hüfte, Kelle an den Mund, Körper dreht leicht auf; Kelle formtreu. |

## PR 162 (a7182763): Oma mit neuer Tasche, Opa mit breiterer Zelle und Zwischenbildern, Pixel, Ziege, Wilma, Zappmann

Baut auf PR 150 auf.

### Oma (Zelle 134×191, Raum finale/treppenhaus, 173 px hoch, Max 0,93)

Tasche: In allen acht Oma-Animationen sitzt sie gleich (Riemen in der Armbeuge, Tasche ganz sichtbar an der Hüfte, gleiche Form und Farbe). Einzige Abweichung ist haende_huefte, dort schwingt sie mit dem Arm nach außen (Bild 3 bis 5) und kommt wieder zurück; das passt zur Pose. Im Raum ist Oma stark abgedunkelt, das Gesicht fast braun (R6-PR-201).

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| oma / idle | sauber | rund | besser | in Ordnung | Zwei Zellen (Atmen), Tasche jetzt ganz zu sehen statt halb hinter der Hand; Faust vor dem Bauch sauber. Bildgleich in PR 150 und 172. |
| oma / talk | sauber | rund | besser | in Ordnung | Sechs Mundstellungen, Tasche und Hand unverändert. Bildgleich in PR 150 und 172. |
| oma / walk | sauber | rund | besser | in Ordnung (läuft in der Aufnahme links aus dem Bild, Aufnahme) | 15 Zellen statt 8, Schritt mit Durchschwung, Tasche wippt leicht mit; der Arm mit der Faust schwingt nicht, das passt zur Tasche. Bildgleich in PR 150 und 172. |
| oma / ruhe_gemalt | sauber | rund | besser | in Ordnung | Dieselben zwei Zellen wie idle; kein Aufruf im Code gefunden (Vorlage fürs Atmen). Bildgleich in PR 150 und 172. |
| oma / reden_pose | sauber | rund | besser | in Ordnung | Vier Bilder aus den Mundzellen von talk; 51 Aufrufe. Bildgleich in PR 150 und 172. |
| oma / gabel | brauchbar | brauchbar | besser | in Ordnung | Gabel mit Kuchenstück taucht in Bild 2 in der Faust auf (im Stand ist die Hand leer), Mund in Bild 4 und 5 ein großes schwarzes Loch, Kopf in Bild 5 mit anderem Dutt und 4 px versetzt. Gabel selbst bleibt formtreu. |
| oma / haende_huefte | brauchbar | rund | besser | in Ordnung | Drehung nach vorn in drei Stufen, strenger Blick mit offenem Mund ist gut; Tasche hängt in Bild 4 und 5 außen am Handgelenk und ist in Bild 5 größer und gekippt. |
| oma / keks_beissen | brauchbar | brauchbar | besser | in Ordnung | Keks taucht in Bild 2 auf, wird in Bild 4 bis 6 und 18 bis 20 gebissen, danach ein Rest zwischen den Fingern (gut); in Bild 4, 5 und 18 bis 20 ist der Kopf gesenkt und anders gezeichnet (Brille, Wange), Mitte springt 11,5 px, 7 neue Farben. |

### Opa (Zelle 228×209 statt 184×209, Raum meist finale/dachboden, 199 px hoch, Max 0,97)

Gegen PR 150: In 162 hat Opa im Stand und in allen daraus abgeleiteten Zellen weiße Socken zwischen Hose und Schuh und zwei deutlich getrennte Schuhe (Unterschied je Bild 472 px im Kasten x 100 bis 141, y 191 bis 209); sonst sind idle, talk, talk_alt, reden_pose, ruhe_gemalt, erklaeren, kopf_kratzen, panik bildgleich mit 150. Bei batterie_einlegen, dirigieren, ei_einsetzen, mehl_lachen, zettel_reichen und zuendkapsel_hoch hat 150 nur Stand und eine Pose (9 Bilder aus 2 Zellen), 162 hat 4 bis 8 Zellen mit gemalten Zwischenbildern; die Endpose ist dasselbe Bild (Stichprobe dirigieren, zettel_reichen, batterie_einlegen). Gegen PR 172 (nur Zahlen, Bilder nicht angesehen): idle, talk, walk, suchen und die übrigen mit „=“ geführten sind bildgleich. Bei fernbedienung_zielen und klein hat 172 die reichere Fassung (32 Bilder aus 13 Zellen und 29 aus 9, in 162 je 9 aus 2). Bei batterie_einlegen, dirigieren, ei_einsetzen, mehl_lachen, zettel_reichen und zuendkapsel_hoch ist es umgekehrt: 172 hat nur Stand und Pose (9 Bilder aus 2 Zellen), 162 hat 4 bis 8 Zellen. Beim Zusammenführen also die zwei aus 172 und die sechs aus 162 nehmen.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| opa / idle | sauber | rund | gleich | in Ordnung | Vier Zellen Atmen wie auf main, neu sind nur die weißen Socken und die breitere Zelle. Bildgleich in PR 172, andere Fassung in PR 150 (ohne Socken). |
| opa / talk | sauber | rund | gleich | in Ordnung (Spukhaus-Halle, 181 px, Max 0,88) | Drei Mundzellen, sonst wie idle. Bildgleich in 172, 150 ohne Socken. |
| opa / talk_alt | sauber | rund | gleich | in Ordnung | Vier Bilder aus drei Zellen; kein Aufruf im Code gefunden. Bildgleich in 172. |
| opa / walk | sauber | rund | gleich | in Ordnung (Nil-Delta, läuft hinter dem Fährmann durch, Aufnahme) | 15 Zellen statt 16, zwei Beine in jedem Bild, Durchschwung da, Arme pendeln leicht; 47 neue Farben stammen aus Socken und Schattierung der Hose. Bildgleich in 172, 150 ohne Socken. |
| opa / walk_alt | brauchbar | brauchbar | gleich | in Ordnung | Der alte Gang mit 8 Zellen, ohne Socken; kein Aufruf im Code gefunden. Bildgleich in PR 150 und 172. |
| opa / reden_pose | sauber | rund | gleich | in Ordnung (Nil-Delta; steht in der Aufnahme im Fährmann, Aufnahme) | Neun Zellen mit redenden Händen wie auf main, plus Socken. Bildgleich in 172. |
| opa / ruhe_gemalt | sauber | rund | gleich | in Ordnung | Zellen wie idle; kein Aufruf im Code gefunden. Bildgleich in 172. |
| opa / erklaeren | sauber | rund | gleich | in Ordnung | Sechs Zellen als Schleife, beide Hände vor der Brust, wie main plus Socken. Bildgleich in 172. |
| opa / kopf_kratzen | sauber | rund | gleich | in Ordnung | Hand am Hinterkopf, sechs Zellen, wie main plus Socken. Bildgleich in 172. |
| opa / panik | sauber | rund | gleich | in Ordnung | Zwölf Zellen, Arme abwechselnd hoch, wie main plus Socken. Bildgleich in 172. |
| opa / suchen | sauber | rund | besser | in Ordnung (kniet vor Max, nichts verdeckt) | 22 Zellen statt 3: bückt sich, geht auf alle viere, tastet mit beiden Händen, steht wieder auf. Hände mit Fingern, Gesicht bleibt Opa. Beste Animation des PRs. Im Knien fehlen die Werkzeuge in der Jackentasche bis auf einen Rest. Bildgleich in 172, 150 bis auf die Socken gleich. |
| opa / klein | brauchbar | brauchbar | gleich | in Ordnung | Nur Stand und eine Pose (Hände vor der Brust), kein Zwischenbild; in der Pose fehlen die Socken (R6-PR-204). Weitere Fassung in PR 172. |
| opa / fernbedienung_zielen | brauchbar | schwach | gleich | in Ordnung | Nur Stand und eine Pose: Opa springt in einem Bild in den Ausfallschritt mit gestrecktem Arm (Mitte 26,5 px), Socken sind in der Pose weg (R6-PR-204). Die einzige Finale-Geste ohne Zwischenbilder. Weitere Fassung in PR 172. Siehe R6-PR-205. |
| opa / batterie_einlegen | brauchbar | brauchbar | besser | in Ordnung | Vier Zellen statt zwei; im Zwischenbild 4 ist der Kopf ein anderer (dunkle Brille, kantiges Gesicht, schwarzes Kabel hängt herab), in Bild 6 rote Brille und Stirnfalten, das Kabel ist weg. Gerät in der Hand bleibt rot und gleich groß. Weitere Fassung in PR 172. |
| opa / ei_einsetzen | brauchbar | rund | besser | in Ordnung | Hände senken sich in zwei Stufen, Ei im Becher taucht in Bild 4 auf, wird in 5 und 6 abgedeckt und eingesetzt; in Bild 6 ist die Brille rot statt braun. Weitere Fassung in PR 172. |
| opa / zettel_reichen | brauchbar | brauchbar | besser | in Ordnung (Zettel reicht bis an Max) | Offene Hand in Bild 3 hat Finger; der Zettel ist erst in Bild 4 da, der Körper lehnt sich dabei 20 px vor und wieder zurück, in Bild 5 und 6 ist die Jackentasche leer. Weitere Fassung in PR 172. |
| opa / dirigieren | brauchbar | rund | besser | in Ordnung | Kochlöffel kommt in Bild 3 von unten in die Hand und geht in vier Stufen hoch, Augen schließen sich (gut); ab Bild 6 sind die Werkzeuge in der Brusttasche weg, neben dem Löffel steht in Bild 7 und 8 ein dünner heller Strich aus der Hand. Weitere Fassung in PR 172. |
| opa / mehl_lachen | sauber | rund | besser | in Ordnung | Lachen in drei Stufen, dann Mehlflecken auf Jacke und Haar (Bild 5), die in Bild 6 kleiner werden. Lesbar und im Stil. Weitere Fassung in PR 172. |
| opa / zuendkapsel_hoch | brauchbar | brauchbar | besser | in Ordnung | Geht in die Knie (Bild 2, 3), reckt die Faust (4) und hält die Kapsel hoch (5); die Kapsel ist in Bild 4 noch nicht in der Faust und in Bild 5 plötzlich da, die Figur ist in Bild 3 bis 5 kleiner gezeichnet (Höhe 184 statt 200). Weitere Fassung in PR 172. |


### Übrige Figuren in PR 162

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| orakel_oma / haende_falten | brauchbar | rund | besser | in Ordnung (Küche, 178 px, Max 0,92) | Zwei Zwischenbilder mehr; das Backblech sinkt in Bild 3 und ist ab Bild 4 ersatzlos weg, bis es am Ende wieder da ist (schon auf main), Handschuhe und Gesicht bleiben sauber. |
| aegypter / schulterzucken | sauber | rund | besser | Raum nicht geprüft (Figur steht bei x 1090 außerhalb des aufgenommenen Bildes) | 15 Zellen: Arme lösen sich, Körper dreht nach vorn, beide Handflächen nach oben, zurück. Hände mit Fingern, Gesicht gleich. Bildgleich in PR 150 und 172. |
| pixel / ohrfeige | sauber | brauchbar | besser | in Ordnung (Unterstadt, 92 px) | 27 eigene Zellen, Fell und Halsband durchgehend sauber; es ist jetzt ein Satz nach vorn mit gestreckter Pfote (Bild 9 bis 12, rund 0,3 s) statt des Aufrichtens mit Hieb wie auf main. Passt zum Text „springt ins Traumbild“, der Hieb selbst ist kurz. Bildgleich in 172, andere Fassung in PR 150. |
| pixel / hebel | sauber | rund | besser | in Ordnung (Nil-Delta, 96 px) | Steht auf, richtet sich auf, drückt mit der Pfote oben, 18 Zellen. Bildgleich in PR 150 und 172. |
| pixel / kriechen | sauber | rund | besser | in Ordnung | 22 Zellen statt 4, flach am Boden, Beine greifen sichtbar. Bildgleich in 172, andere Fassung in PR 150. |
| pixel / drehbuch_stibitzen | sauber | rund | besser | in Ordnung (Rauschen) | Steht auf, schnappt das Blatt vom Boden (Bild 10) und trägt es im Maul weg; endet gewollt im Gehen, nicht im Stand. Bildgleich in 172, andere Fassung in PR 150. |
| pixel / hoodie_ziehen | brauchbar | rund | besser | Raum nicht aussagekräftig (im Spiel sitzt Max im Sofa; in der Aufnahme liegt der Stoff frei am Boden) | Duckt sich, packt den Stoffzipfel und zieht in mehreren Stufen; der Stoff ist erst ein flacher Lappen (Bild 10), dann ein Klumpen mit langem dünnem Keil bis an den Zellenrand (Bild 16 bis 26). Ob der Keil an Max' Hoodie anschließt, zeigt die Aufnahme nicht. Bildgleich in 172, andere Fassung in PR 150. |
| wonder_wilma / joggen | brauchbar | rund | besser | in Ordnung (Kapitolis, 200 px, Max 0,92) | Zehn Zellen, Knie hoch, Arme schwingen gegenläufig, Lasso bleibt in derselben Hand; Lasso und Oberkörper sind von Bild zu Bild verschieden groß (Bild 0 gegen 2 und 4). Bildgleich in PR 150 und 172. |
| xxl_ziege / gehen | sauber | rund | besser | in Ordnung (Dorfplatz, Skala 0,59, 145 px; füllt wie gewollt die linke Bildhälfte) | 22 Zellen, Fell und Hörner bleiben gleich, Beine wechseln sichtbar. Bildgleich in 172, andere Fassung in PR 150. |
| zappmann / hinsetzen | sauber | rund | besser | Sitzt in der Aufnahme neben dem Sofa in der Luft (Aufnahme, im Spiel `welt_4.gd:821`; nicht geprüft) | 16 Zellen statt 9: Arme sinken, Drehung, in die Hocke, sitzen, Bein übergeschlagen, Zeigearm. Goldjacke und Brille durchgehend gleich. Bildgleich in PR 150 und 172. |

## PR 163 (83358a68): Zwischenbilder für Philosoph und sieben Pixel-Gesten

Fußlinie unverändert, keine halbtransparenten Bildpunkte, keine neuen Farben außer bei entsetzt (1). Die Pixel-Gesten sind nicht nur ergänzt, sondern neu aufgebaut (17 Zellen statt 3 oder 4); Pixel wendet sich in vier davon dem Spieler zu.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| philosoph / bart_kratzen | sauber | rund | besser | Größe in Ordnung (Fass 126 px, Max 0,94); Max steht in der Aufnahme vor dem Fass (Aufnahme); Farben siehe R6-PR-201 | Zeigefinger senkt sich, Hand geht in zwei Stufen an den Bart, Blick wird nachdenklich; Öllampe am Boden bleibt. |
| philosoph / laterne_spaehen | brauchbar | rund | besser | wie oben | Greift nach unten (Bild 2) und hebt die Laterne; aus der flachen Öllampe am Boden wird dabei eine Hängelaterne mit Bügel (Gegenstand wechselt die Form, schon auf main), in Bild 4 steht eine zweite lose Flamme vor der Brust. Zugekniffenes Auge ist gut. |
| pixel / kabel | brauchbar | rund | besser | in Ordnung (Unterstadt, 92 px) | Stecker liegt am Boden (Bild 3), Pixel duckt sich, packt ihn und sitzt mit dem Kabel im Maul; das Kabel ist vor der Schnauze ein schwarzer Block, der das halbe Gesicht deckt (Bild 13 bis 23), und läuft als dicker Strich bis an den Zellenrand. |
| pixel / morse | sauber | rund | besser | in Ordnung | Tippt mit der Pfote auf den Boden, dreht den Kopf zum Spieler und tippt weiter; Gesicht von vorn sauber. |
| pixel / tasse | sauber | rund | besser | in Ordnung (Sprite); die Tasse selbst nicht geprüft | Richtet sich auf die Hinterbeine auf und wischt mit der Pfote oben entlang, danach zufriedener Blick zum Spieler. Die Tasse ist nicht mehr im Sprite (auf main fiel sie neben der Pfote); ob sie im Raum als eigenes Bild fällt, zeigt die Aufnahme nicht (`gesten_welt_3.gd:75`). |
| pixel / kerzengerade | sauber | rund | besser | in Ordnung (Rauschen, 97 px) | Dreht sich zum Spieler, sitzt aufrecht mit großen Augen, acht Zellen; Zwischenbild 4 mit halb gedrehtem Kopf ist etwas schief, fällt im Tempo nicht auf. |
| pixel / heldenpose | sauber | rund | besser | in Ordnung | Blick nach oben, dann zum Spieler mit entschlossenen Brauen und gehobener Faustpfote. Mimik gut. |
| pixel / entsetzt | brauchbar | rund | besser | Raum nicht geprüft (Pixel ist in der Aufnahme auf dem Dachboden nicht im Bild) | Riesige Augen und offenes Maul lesen sich sofort; in der Pose (Bild 3 bis 10) ist das Fell deutlich dunkler grau als im Stand, und der türkise Anhänger am Halsband ist weg oder golden (schon auf main). |
| pixel / benommen | sauber | rund | besser | in Ordnung | Kopf pendelt mit halb geschlossenen Augen zum Spieler und zurück, 17 Zellen, kein Sprung. |

## PR 164 (968927cf): Zwischenbilder für 10 vorhandene Gesten, Welt 2 bis 4

Fußlinie und Höhe unverändert, keine halbtransparenten Bildpunkte, keine neuen Farben.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| ramses / kopftuch | brauchbar | rund | besser | Raum nicht geprüft (Ramses steht bei x 955 außerhalb des aufgenommenen Bildes) | Steckt Krummstab und Geißel in den Gürtel (Bild 3, 4), richtet mit beiden Händen das Kopftuch und nimmt sie wieder (20, 21): endlich klar, wo die Zepter bleiben. In Bild 5 sind die Finger an der Stirn graublau statt hautfarben, in Bild 4 ist der Oberkörper schmaler (Mitte springt 13,5 px). |
| ramses / zepter_wiegen | sauber | rund | besser | wie oben | Krummstab und Geißel pendeln in fünf kleinen Stufen, Blick geht dabei zur Seite; ruhig und formtreu. |
| rebell / essen | sauber | rund | besser | Raum nicht geprüft (steht bei x 962 außerhalb des Bildes; links im Bild ist die Rebellin) | Stäbchen tauchen in die Schachtel, ziehen Nudeln hoch (Bild 4 bis 6), Biss, Kauen, zurück; Nudeln, Stäbchen und Schachtel bleiben formtreu. Sehr gute Gegenstands-Animation. |
| schreiber / schreiben | sauber | rund | besser | Größe in Ordnung (129 px, sitzt neben dem Tisch); Farben siehe R6-PR-201 (helle Haut wird im Raum orangebraun) | Hand geht ans Ohr, zieht die Binse hinter dem Ohr hervor (Bild 4 bis 8), führt sie aufs Knie und schreibt mit kleinen Strichen; Rückweg ebenso. Jede Stufe lesbar, Finger sauber. |
| schreiber / stift_kauen | sauber | rund | besser | wie oben | Wie schreiben bis zur Binse, dann an den Mund und kauen (Bild 14 bis 17, Mund bewegt sich); in Bild 13 liegt die Hand als Knäuel vor dem Gesicht, ein Bild lang. |
| sitcom_mutter / augen_verdrehen | sauber | rund | besser | Größe in Ordnung (148 px, Max 0,79); Farben siehe R6-PR-201 (Haut im Raum dunkelbraun, Kleid dunkelgrün) | Hand öffnet sich in zwei Stufen zur Seite, Augen gehen nach oben; Finger einzeln. |
| sitcom_mutter / lachen | sauber | rund | besser | wie oben | Winkt ab (Bild 2 bis 4), Hand auf die Brust, Kopf in den Nacken mit breitem Lachen (7, 8); die beste Mimik in diesem PR. |
| sitcom_sohn / zeigen | sauber | rund | besser | Raum nicht geprüft (steht bei x 1000 außerhalb des Bildes) | Hand kommt aus der Tasche und streckt sich in sechs Stufen zum Zeigen, Grinsen mit Zähnen; in Bild 1 ist der Arm kurz ein Stumpf am Shirt. |
| sitcom_sohn / arme_verschraenken | brauchbar | rund | besser | wie oben | Arme kommen aus den Taschen und verschränken sich; in Bild 2 und 3 bläht sich der Ärmel zu einem breiten Dreieck, die Finger in Bild 3 sind dunkel statt hautfarben. |
| sitcom_sohn / schulterzucken | brauchbar | rund | besser | wie oben | Dreht nach vorn, beide Hände offen mit Fingern; in der Pose (Bild 4, 5) hat das T-Shirt eine Knopfleiste mit Kragen, im Stand nicht (schon auf main). |

## PR 165 (8fb707fa): Stabmacher und Steinmetz nachgebessert, Zwischenbilder für neun Gesten

Stabmacher: Alle Zellen des Blatts sind nachgebessert (je Bild rund 208 px: graue Flecken hinter Ohr und Nacken sind jetzt Haut, Ohr klarer, Schuhkontur). Steinmetz: Der Meißel ist jetzt grau statt hautbraun (36 px je Bild). Fußlinie und Höhe überall unverändert, keine halbtransparenten Bildpunkte. Beide Figuren sind im Raum stark abgedunkelt (R6-PR-201): der Stabmacher hat orangebraune Haut und fast schwarze Hosen, der Steinmetz ist dunkelbraun.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund |
|---|---|---|---|---|---|
| smaugi / schniefen | sauber | rund | besser | Größe in Ordnung (219 px, Drache); steht in der Aufnahme vor Max (Aufnahme); im Raum dunkelrot statt rosa (R6-PR-201) | Tuch kommt jetzt in zwei Stufen vom Bauch an die Schnauze (Bild 3, 4), Schnäuzen, Wölkchen; Staubwedel bleibt in der Hand. |
| sobek_land / gaehnen | sauber | rund | besser | Größe in Ordnung (199×57 px); liegt in der Aufnahme hinter dem Fährmann (Aufnahme) | Maul öffnet sich in vier Stufen statt zwei, Zähne und Zunge sauber, Hut bleibt. |
| stabmacher / idle | sauber | rund | besser | in Ordnung (163 px, Max 0,84); Farben siehe oben | Zwei Zellen Atmen wie auf main, nur die Nachbesserung am Kopf. |
| stabmacher / talk | sauber | rund | besser | in Ordnung | Sechs Mundzellen, nachgebessert. |
| stabmacher / talk_alt | sauber | rund | besser | in Ordnung | Vier Zellen; kein Aufruf im Code gefunden. |
| stabmacher / walk | brauchbar | brauchbar | gleich | in Ordnung (läuft vor der Theke) | Acht Zellen in 0,46 s, Hände bleiben vor dem Bauch, zwei Beine in jedem Bild; nur nachgebessert. Weitere Fassung in PR 151 und 153. |
| stabmacher / mustern | sauber | brauchbar | besser | in Ordnung | Elf Zellen statt drei: Maßband spannen, zusammenlegen, Finger ans Monokel, zurück; Maßband und Hände formtreu. Die Folge beginnt aber mit dem gespannten Maßband (Bild 0), also mit einem Sprung aus dem Stand (Anfang zu Ruhe 3565 px, auf main 1668). |
| stabmacher / reden_pose | brauchbar | rund | gleich | in Ordnung | Neun Zellen wie auf main, nachgebessert; in der Pose ist die Weste vorn geschlossen grün, im Stand offen mit weißem Hemd (schon auf main), im Raum sieht man den Wechsel beim Einsetzen. |
| stabmacher / ruhe_gemalt | sauber | rund | besser | in Ordnung | Zellen wie idle; kein Aufruf im Code gefunden. |
| steinmetz / idle | sauber | rund | besser | in Ordnung (181 px, Max 0,89, steht am Stein); Farben siehe oben | Zwei Zellen Atmen, Meißel jetzt als Metall zu erkennen. |
| steinmetz / talk | sauber | rund | besser | in Ordnung | Sechs Mundzellen, Meißel grau. |
| steinmetz / talk_alt | sauber | rund | besser | in Ordnung | Drei Zellen; kein Aufruf im Code gefunden. |
| steinmetz / ruhe_gemalt | sauber | rund | besser | in Ordnung | Zellen wie idle; kein Aufruf im Code gefunden. |
| steinmetz / meisseln | brauchbar | schwach | gleich | in Ordnung (Meißel zeigt auf den Stein) | Weiterhin nur zwei Zellen: vier Bilder Hammer oben, zwei Bilder Schlag im Ausfallschritt; die Füße springen dabei vom Stand in den weiten Schritt und zurück (Mitte 15 px). Neu ist nur der graue Meißel. Weitere Fassung in PR 167. Siehe R6-PR-205. |
| steinmetz / staub_pusten | brauchbar | brauchbar | besser | in Ordnung | Hammer sinkt an die Hüfte, Meißel geht vors Gesicht; in der Pose (Bild 4, 5) steht er frontal, ist breiter und hat ein rundes Gesicht ohne das Grinsen vom Stand, eine Staubwolke gibt es nicht. |
| steinmetz / stirn_wischen | brauchbar | rund | besser | in Ordnung | Hammerhand geht in drei Stufen an die Stirn, Meißel an den Gürtel; in Bild 5 bis 7 steht der Hammerkopf links neben dem Kopf, ohne sichtbaren Stiel dazwischen. |
| strassenmusiker / stimmen | brauchbar | rund | besser | in Ordnung (172 px, Max 0,92) | Kopf neigt sich in zwei Stufen zur Lyra, Hand am Wirbel; die Lyra ist in Bild 4 und 5 größer und breiter als im Stand. |
| super_siegfried / gaehnen | sauber | rund | besser | in Ordnung (201 px; schwebt wie im Stand über dem Schatten) | Arme gehen erst zur Seite (Bild 3), dann hoch, Mund weit offen, Fäuste sauber; sechs Zellen statt zwei. |
| tiro / tafel_glaetten | sauber | rund | besser | in Ordnung (157 px, Max 0,90) | Tafel kommt in drei Stufen aus der Tasche, Griffel dazu, Schreiben, Kopf senkt sich (Bild 18 bis 21), Tafel zurück; 15 Zellen, sehr lesbar. |
| tiro / umsehen | brauchbar | rund | besser | in Ordnung | Kopf dreht über vorn zur anderen Seite; das Gesicht in Bild 7 (über die Schulter) ist verzogen, die Augen sitzen am Rand. |

## Funde

Belege liegen in `docs/review/2026-12-23/belege/prb/`. Bildnummern zählen ab 0 in der Abspielfolge.

### R6-PR-201 (wichtig, Technik und Farben): Figuren mit Atem-Shader sind im Raum deutlich dunkler als gemalt

- Fundstelle: alle Räume, in denen eine Nebenfigur atmet. Gesehen in den Raumaufnahmen zu Brian und Archimedes (PR 154), Fährmann (PR 155, nil_delta), FBI-Agent und Geier (156), Hieron (157), Nebet (161), Oma (162, treppenhaus), Philosoph (163), Schreiber und Sitcom-Mutter (164), Stabmacher, Steinmetz, Smaugi, Straßenmusiker, Tiro (165). Opa ist nicht betroffen. Code: `game/shader/atem_schnitt.gdshader`, letzte Zeile `COLOR = farbe * COLOR;`, gesetzt in `game/skripte/objekte/cq_figur.gd:1384` bis `:1399` (geladen in Zeile 1313).
- Beschreibung: Die Farbe im Raum ist das Quadrat der gemalten Farbe. Brian: Blatt (184, 111, 80), Raum (133, 48, 25), das ist je Kanal c²/255. Der Fährmann hat im Raum einen dunkelroten statt orangen Kittel und dunkelbraune Haut, Oma ein fast braunes Gesicht. In Godot 4 enthält `COLOR` im Fragment-Teil schon die Texturfarbe, der Shader multipliziert sie ein zweites Mal. Der Shader stammt von main (Commit ac6faa29, PR 112) und ist kein Fehler dieser PRs; er trifft aber jede hier geprüfte Figur, die atmet. Der Prüfer prc hat dieselbe Abdunklung bei Steinmetz und Schreiber gesehen.
- Beleg: `atem_shader_brian_blatt_gegen_raum.png`, `atem_shader_faehrmann_blatt_gegen_raum.png` (oben Blatt, unten Raumaufnahme).
- Vorschlag: Im Shader nur das Alpha ändern, also `COLOR.a` in den ausgeblendeten Zeilen auf 0 setzen und die Farbe nicht noch einmal mit der Textur multiplizieren. Danach die Screenshot-Referenzen neu aufnehmen.
- Grenze: aus Aufnahme und Code abgeleitet, nicht im laufenden Spiel nachgestellt. In `docs/offene-punkte.md`, `docs/entscheidungen.md` und `ALLE_FUNDE.csv` nicht gefunden.

### R6-PR-202 (wichtig, Sprite): Beamter 2 richtet die Haare mit einem dunkelbraunen Arm

- Fundstelle: PR 154, `beamter_2 / haare_richten`, Welt 2. Aufrufe `skripte/gesten_welt_2.gd:95`, `:97`, `:207`.
- Beschreibung: Der Arm, der zum Kopf geht, ist dunkelbraun statt hautfarben und hat einen braunen Ärmel am hellen Hemd (Bild 5 bis 21). In Bild 5 und 6 ist die Hand eine Klaue aus vier Strichen. Der Fehler steht schon auf main, der PR hat ihn in die neuen Zwischenbilder übernommen.
- Beleg: `beamter_2__haare_richten_pr154.gif` (main links, PR rechts), `beamter_2__haare_richten_pr154_blatt.png`.
- Vorschlag: Arm und Hand in Haut- und Hemdfarbe des Stands neu malen, die Zwischenbilder daraus ableiten.

### R6-PR-203 (wichtig, Sprite und Gegenstand): Kommissar verliert beim Seufzen Zigarre und Stift

- Fundstelle: PR 157, `kommissar / seufzen` (Aufrufe `skripte/gesten_welt_4.gd:58`, `skripte/gesten_welt_2.gd:213`) und `kommissar / taste_geben` (`skripte/gesten_welt_4.gd:65`, `:90`).
- Beschreibung: Bei seufzen fehlen ab Bild 3 Zigarre und Stift, der Schnurrbart ist in Bild 4 bis 17 dunkelbraun statt grau, der Mantel dunkler (6 neue Farben). Bei taste_geben fehlt die Zigarre von Bild 3 bis zum vorletzten Bild, der Stift in Bild 4 bis 13. Schon auf main so; verwandt mit Fund 1245 der Prüfung vom 11. Dezember (dort Mantelsaum, Schuhe, Schnurrbartrand), Zigarre und Stift sind dort nicht genannt.
- Beleg: `kommissar__seufzen_pr157.gif`, `kommissar__seufzen_pr157_blatt.png`.
- Vorschlag: Zigarre, Stift und Schnurrbartfarbe aus dem Stand in alle Gestenzellen übernehmen.

### R6-PR-204 (kosmetisch, Sprite): Opas neue weiße Socken fehlen in vier Animationen

- Fundstelle: PR 162, `opa / fernbedienung_zielen` (`skripte/gesten_finale.gd:13`), `opa / klein` (`skripte/gesten_finale.gd:23`, `:24`), `opa / walk_alt` (kein Aufruf), `opa / werkbank` (in PR 162 unverändert, ohne Prüfblatt, nur gezählt).
- Beschreibung: Der Stand hat 60 weiße Bildpunkte im Fußbereich, die Posen von fernbedienung_zielen 6, klein 5, walk_alt 0 bis 6, werkbank 0. Beim Wechsel zwischen Stand und Pose blitzen die Socken weg und wieder auf.
- Beleg: `opa_socken_stand_gegen_gesten_pr162.png`.
- Vorschlag: Socken in diese Zellen nachtragen oder für fernbedienung_zielen und klein die Fassung aus PR 172 nehmen (siehe R6-PR-205) und dort die Socken prüfen.

### R6-PR-205 (wichtig, Bewegung): Vier Gesten springen weiter ohne Zwischenbild in die Pose

- Fundstelle: PR 162 `opa / fernbedienung_zielen` (zwei Zellen, Stand in Ausfallschritt, Mitte springt 26,5 px, `skripte/gesten_finale.gd:13`) und `opa / klein` (zwei Zellen, `skripte/gesten_finale.gd:23`, `:24`); PR 165 `steinmetz / meisseln` (zwei Zellen, Füße springen, Mitte 15 px, `skripte/gesten_welt_2.gd:189`); PR 155 `faehrmann / gaehnen_stab` (vier Zellen, Hut springt von Bild 16 auf 17 in den Nacken, `skripte/gesten_welt_2.gd:220`).
- Beschreibung: Alle anderen Gesten derselben Figuren haben in diesen PRs gemalte Zwischenbilder bekommen, diese vier nicht; im Vergleich fallen sie jetzt stärker auf. Zu Opa und Steinmetz gibt es ältere Funde (815 und 1016 vom 11. Dezember), die andere Stellen derselben Animationen betreffen.
- Beleg: `opa__fernbedienung_zielen_pr162.gif`, `opa__klein_pr162.gif`, `steinmetz__meisseln_pr165.gif`, `faehrmann__gaehnen_stab_pr155.gif`, jeweils mit `_blatt.png`.
- Vorschlag: Für die beiden Opa-Gesten die Fassung aus PR 172 nehmen (dort 13 und 9 Zellen statt 2, nach Zahlen, von mir nicht angesehen), für meisseln die aus PR 167 (vom Prüfer prc mit „rund“ bewertet); für gaehnen_stab zwei Zwischenbilder für den Hut malen.

### R6-PR-206 (kosmetisch, Gegenstände): Gegenstände wechseln mitten in der Geste Form oder tauchen ohne Übergang auf

- Fundstelle und Beschreibung, Sammelfund:
  - PR 155 `dr_werbepause / megafon` (`skripte/gesten_welt_4.gd:156`): ab Bild 5 fehlt der Stern auf dem Karton, der Karton ist größer.
  - PR 155 `faehrmann / muenze` (`skripte/gesten_welt_2.gd:23`, `:24`): die Münze ist ein dunkelbrauner Klumpen, in keinem Bild als Münze zu erkennen.
  - PR 156 `fbi_agent / taste_geben` (`skripte/gesten_welt_4.gd:65`, `:90`): das Gerät in der Hand wird in Bild 2 zu einem dunklen runden Ding, in Bild 17 ist die Hand leer.
  - PR 163 `philosoph / laterne_spaehen` (`skripte/gesten_welt_2.gd:49`, `:244`): aus der flachen Öllampe am Boden wird in Bild 3 eine Hängelaterne mit Bügel.
  - Ohne eigenen Beleg, nur in den Tabellen beschrieben: `oma / gabel`, `oma / keks_beissen`, `opa / zuendkapsel_hoch`, `mutter / erschrocken`, `orakel_oma / haende_falten`.
- Beleg: `gegenstaende_wechseln_sammelbeleg.png` (von oben: FBI-Agent, Dr. Werbepause, Fährmann, Philosoph; Bildnummer über jeder Zelle).
- Vorschlag: Den Gegenstand aus dem Stand in die Zwischenbilder übernehmen (Stern, Lampe), der Münze eine helle Münzfarbe geben.

### R6-PR-207 (kosmetisch, Sprite): Gesicht und Kopf sind in einzelnen Zwischenbildern in anderem Strich gemalt

- Fundstelle und Beschreibung, Sammelfund:
  - PR 156 `fbi_agent / lesen` (`skripte/gesten_welt_4.gd:89`, `skripte/gesten_welt_3.gd:91`): Bild 3 bis 18 weicheres Gesicht mit orangen Brauen statt dunkler Augenringe.
  - PR 162 `opa / batterie_einlegen` (`skripte/gesten_finale.gd:11`): Bild 4 und 5 rötlicheres, kantigeres Gesicht, Kopf weiter gedreht.
  - PR 161 `morphaeus / schulterzucken` (`skripte/gesten_welt_4.gd:53`, `:146`, `skripte/spiel.gd:774` und drei weitere): Bild 7 und 8 mit anderem Kopf, Figur 8 px versetzt.
  - PR 165 `steinmetz / staub_pusten` (`skripte/gesten_welt_2.gd:70`, `:269`): Bild 4 und 5 rundes helleres Gesicht ohne das Grinsen vom Stand.
  - PR 165 `tiro / umsehen` (`skripte/gesten_welt_4.gd:49` und vier weitere): Bild 6 bis 8 Kopf von vorn und im Halbprofil breiter als im Stand, in Bild 7 sitzen die Augen am Rand.
- Beleg: `gesicht_stilwechsel_sammelbeleg.png` (von oben in dieser Reihenfolge, Bildnummer über jeder Zelle).
- Vorschlag: In den betroffenen Zellen den Kopf aus dem Stand einsetzen und nur Blick und Mund ändern.

## Die schwächsten zehn

1. `kommissar / seufzen` (PR 157): Zigarre und Stift weg, Schnurrbart in falscher Farbe (R6-PR-203).
2. `beamter_2 / haare_richten` (PR 154): dunkelbrauner Arm mit Klauenhand (R6-PR-202).
3. `opa / fernbedienung_zielen` (PR 162): zwei Zellen, Sprung in den Ausfallschritt, Socken weg (R6-PR-205, R6-PR-204).
4. `steinmetz / meisseln` (PR 165): zwei Zellen, Füße springen (R6-PR-205).
5. `opa / klein` (PR 162): zwei Zellen, Socken weg.
6. `faehrmann / gaehnen_stab` (PR 155): Hut springt ohne Zwischenbild in den Nacken.
7. `fbi_agent / lesen` (PR 156): Gerät wird zum Block, Gesicht wechselt den Strich.
8. `morphaeus / schulterzucken` (PR 161): Bild 7 und 8 passen nicht zu den Nachbarn, Ruck.
9. `steinmetz / staub_pusten` (PR 165): Pose frontal und breiter, anderes Gesicht, keine Staubwolke.
10. `faehrmann / muenze` (PR 155): die Münze, um die es geht, ist nicht zu erkennen.

## Die besten zehn

1. `tiro / tafel_glaetten` (PR 165): 15 Zellen, Tafel und Griffel bleiben formtreu, jede Stufe lesbar.
2. `empfangsdame / kaugummi` (PR 155): Blase wächst, platzt aufs Gesicht, wird weggewischt.
3. `kalle / tippen` (PR 157).
4. `opa / suchen` (PR 162).
5. `nebet / abschmecken` (PR 161).
6. `geier / eincremen` (PR 156).
7. `bernd / davonschweben` (PR 154): Drehung in 13 Stufen.
8. `rebell / essen` (PR 164).
9. `schreiber / schreiben` (PR 164).
10. `deckert / stempeln` (PR 155): Stempel und Hände bleiben über neun Zellen sauber.

Ebenfalls gut: `pixel / hebel`, `pixel / kriechen`, `pixel / morse` (PR 163), `sitcom_mutter / lachen` (PR 164), `zappmann / hinsetzen` (PR 162), `faehrmann / gaehnen` als Mimik (PR 155).

## Nicht geprüft

- Raum nicht geprüft, weil die Figur außerhalb des aufgenommenen Bildausschnitts steht: `aegypter / schulterzucken` (x 1090), `ramses` beide (x 955), `rebell / essen` (x 962), `sitcom_sohn` alle drei (x 1000), `erzaehler / fluestern` (x 1200), `faecherwedler` alle sechs (x 1112), `pixel / entsetzt` (Pixel nicht im Bild), `kalle` (am Bildrand halb abgeschnitten, x 900), `mutter / erschrocken` (leere Ecke, Szene lief).
- Raumaufnahme zeigt nicht die Szene aus dem Spiel: `hausmeister / ofentuer_halten` (im Spiel `skripte/finale.gd:753`), `zappmann / hinsetzen` (sitzt in der Aufnahme neben dem Sofa in der Luft, im Spiel `skripte/welt_4.gd:821`), `pixel / hoodie_ziehen` (Stoffkeil ohne Max), `pixel / tasse` (Tasse ist nicht im Sprite, `skripte/gesten_welt_3.gd:75`), `empfangsdame / kaugummi` (sitzt in der Aufnahme neben dem Tresen).
- `archimedes / gruebeln`: weiße Kästchen am Kinn in der Raumaufnahme, Herkunft nicht geklärt.
- Kein Godot gestartet, also keine Geste in ihrer Szene, kein GIF in Spieltempo aus dem Raum, kein Ton, kein Zusammenspiel mit Sprechblasen. R6-PR-201 ist nicht im laufenden Spiel nachgestellt.
- Fassungen aus PRs außerhalb dieser Liste (148 bis 153, 166 bis 172) nicht angesehen; zu PR 150 und 172 nur der Zahlenvergleich im Abschnitt Opa.
- Ohne Aufruf im Code (laut `messwerte.md`) und deshalb nur am Blatt bewertet: `ruhe_gemalt` und `talk_alt` der Figuren, `opa / walk_alt`.
- Kleine eingeschlossene durchsichtige Stellen in neuen Zwischenbildern von PR 155 nur gezählt, nicht einzeln angesehen (Fährmann gaehnen Bild 4 bis 10 je 1 bis 4 Bildpunkte, muenze Bild 16 7 Bildpunkte, bart_kratzen Bild 9 5 Bildpunkte; auf main dort 0). Ob das Löcher oder gewollte Lücken zwischen Hand und Bart sind, ist offen.
