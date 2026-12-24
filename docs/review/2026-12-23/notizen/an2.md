# an2: Bestand der Animationen von Max auf main (Review 23.12.2026)

Prüfer an2. Stand: `main` f5429588 (Arbeitskopie auf Zweig `claude/project-thread-s9mh21`), Material `/home/user/pr-pruef/main-welt-4/`. Nur geprüft und dokumentiert, nichts am Spiel geändert, kein Godot gestartet.

## Kopf

- Geprüft: 87 Animationen in fünf Blättern (max 32, max_kaesemann 46, max_ente 3, max_pilz 5, max_testbild 1). Die Animationen, die ein offener PR ersetzt (`notizen/pr-ersetzte-animationen.txt`), fehlen hier absichtlich.
- Urteil Sprite: sauber 27, brauchbar 42, schwach 18.
- Urteil Bewegung: rund 14, brauchbar 65, schwach 8.

| Blatt | Animationen | Sprite sauber / brauchbar / schwach | Bewegung rund / brauchbar / schwach |
|---|---|---|---|
| max | 32 | 13 / 15 / 4 | 6 / 23 / 3 |
| max_kaesemann | 46 | 11 / 21 / 14 | 6 / 36 / 4 |
| max_ente | 3 | 1 / 2 / 0 | 0 / 3 / 0 |
| max_pilz | 5 | 2 / 3 / 0 | 2 / 2 / 1 |
| max_testbild | 1 | 0 / 1 / 0 | 0 / 1 / 0 |

- Raum: Alle Aufnahmen stammen aus dem Prüfraum `welt-4/testbild` (Position 320,320, Skala 0,84; `idle` von Max bei 580,314). Größe und Stand auf dem Boden passen überall, wo es eine Aufnahme gibt. Ohne Raumaufnahme (8): max_kaesemann/idle, max_kaesemann/benutzen, max_kaesemann/gaehnen, max_kaesemann/kopf_kratzen, max_kaesemann/fallen, max_kaesemann/melken, max_kaesemann/walk_alt, max_ente/watscheln.
- Nie aufgerufen (9): max/kapsel_aufstehen, max/kapsel_hinlegen, max/ruhe_gemalt, max/walk_alt, max_kaesemann/kapsel_aufstehen, max_kaesemann/kapsel_hinlegen, max_kaesemann/ruhe_gemalt, max_kaesemann/walk_alt, max_kaesemann/voran.
- Vorgehen: je Animation jede verschiedene Zelle 2-fach auf Grün angesehen, Max und Käsemann untereinander (`werkzeuge/an2_blatt.py`, `an2_mini.py`), Köpfe und Gegenstände bei Verdacht 3- bis 4-fach (`an2_kopf.py`). Dazu gerechnet: Löcher, Größe von Umhang und Maske je Zelle, Körpervergleich Käsemann gegen Max (`an2_koerper.py`), lose Bildpunkte, Bildgleichheit von `ruhe_gemalt` und `idle`. Die „Löcher“ aus der Zählung sind bis auf die genannten Stellen echte Lücken zwischen Arm und Körper, keine Fehler.
- In den Raumbildern liegt der Mauszeiger (weiße Hand mit Auge) in der Bildmitte und damit auf dem Kopf der Figur. Das ist die Aufnahme, kein Fund. Gesichter sind deshalb nur am Blatt beurteilt.
- Wichtigste Ergebnisse: Der Stand, das Reden und der Gang von Max sind sauber. Schwach sind bei Max `melken` und `teig_gesicht` (Gesicht) sowie `treppe_ab_walk` und `katapult` (Bewegung, beide schon bekannt). Beim Käsemann sind von den acht Animationen, die im Kostüm überhaupt zu sehen sind, zwei schwach: `talk_hand` (Maske in einer Zelle halb) und `gehen_vorn` (Brille statt Maske). Die vielen kaputten Umhänge (Speer, Diskus, heißer Sand, Bohne, Zeitlupe) liegen in Animationen, die im Kostüm nach dem Code nie laufen.

## max (32)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | rund | in Ordnung | Engine (Stand), cq_figur.gd:1493 | Atmen über 8 Zellen hin und zurück, Blinzeln in Zelle 5, keine Löcher, Fuß fest. |
| benutzen | brauchbar | brauchbar | in Ordnung | cq_prop.gd:41, cq_figur.gd:690 (41 Stellen) | Zellen 1 bis 6 sind eine andere Zeichnung als der Stand (kein Hosenaufschlag, flachere Schuhe, Logo als Quadrat statt Strich, 2 bis 3 px kleiner); Hände in Zelle 3 und 4 mit erkennbaren Fingern. Wechsel 2 → 3 schon bekannt (extern 880). |
| gaehnen | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:94, gesten_welt_1.gd:189 (11 Stellen) | Gähnen mit offenem Mund in Zelle 3 und 4 gut lesbar, Fäuste sauber; Zeichnungswechsel zum Stand wie bei benutzen; Ende 3 → 5 abgehackt (extern 878, weiterhin offen). |
| kopf_kratzen | sauber | rund | in Ordnung | spiel.gd:772, gesten_welt_2.gd:40 (17 Stellen) | Körper bleibt der Stand (Aufschlag, Schuhe), Hand am Hinterkopf mit Fingern, Blick zum Spieler in Zelle 3 und 4; Arm kommt in Zelle 1 ohne Zwischenbild hinter den Körper. |
| talk | sauber | brauchbar | in Ordnung | Engine (Reden), cq_figur.gd:1011 | Sechs Mundformen, Körper pixelgleich zum Stand; kein Atmen, kein Blinzeln (extern 854, als Geschmack gewertet). |
| talk_hand | brauchbar | brauchbar | in Ordnung | gesten_einsatz.gd:120 ff. (447 Stellen) | Hände sauber (offene Hand Zelle 0 und 4, Faust an der Brust 2 und 3); Körper breiter als der Stand, Hände hängen statt in der Tasche; Zelle 2 dreht das Gesicht für 260 ms zum Spieler. Zelle 1 wird nie gespielt, Naht 4 → 0 (extern 879, weiterhin offen). |
| reden_pose | sauber | brauchbar | in Ordnung | gesten_welt_1.gd:59 (51 Stellen) | Vier Zellen fast gleich dem Stand, nur Mund und 1 px Atmen; unauffällig, kein Fehler. |
| wackeln | brauchbar | brauchbar | in Ordnung | cq_raum.gd:1101, gesten_welt_2.gd:17, welt_2.gd:1752 | Zelle 1 ist ein Gangbild, Zellen 2 bis 6 eine Dreiviertel-Zeichnung auf einem Bein (Logo als Fleck, offene Hände mit Fingern, sauber); 2 bis 6 fast dieselbe Zeichnung leicht gekippt; Sprung 1 → 2 in einem Takt (extern 834, weiterhin offen). |
| heisser_sand | brauchbar | brauchbar | in Ordnung | gesten_welt_2.gd:12 | Barfuß ab Zelle 0 (Stand hat Schuhe: Sprung beim Einstieg, wenn Max vorher Schuhe trägt). Zelle 2 mit größerem Kopf und Zähnen, Zellen 3 bis 7 Frontansicht mit kleinerem Kopf; 3, 4, 7 und 5, 6 je dieselbe Zeichnung, nur verschoben (extern 804, weiterhin offen). Hände mit gespreizten Fingern sauber. |
| speer | brauchbar | brauchbar | in Ordnung | gesten_welt_2.gd:14, :15 | Speer als Gegenstand in Zelle 1 bis 6 gleich lang und gleichfarbig; in Zelle 3 bis 5 liegt der Schaft quer über den Augen. Ab Zelle 7 ist der Speer weg, kein Geschoss (R5-AN-68, weiterhin offen). Sprünge 1 → 2 und 10 → 11 (extern 835, weiterhin offen). |
| diskus | brauchbar | brauchbar | in Ordnung | gesten_welt_2.gd:16, :18 bis :20, klang_einsatz.gd:52 (16 Stellen) | Der Diskus wechselt die Form: in Zelle 2 und 3 eine graue Scheibe mit Ring (rund 20 px), in Zelle 4 bis 8 ein dunkles Oval von halber Größe. Schuhe in Zelle 2 und 3 mit schwarzen Riemen, sonst rot. In Zelle 9 ist die Hand leer, kein Geschoss (extern 836, R5-AN-05 und R5-AN-68, weiterhin offen). |
| fallen | brauchbar | brauchbar | in Ordnung | welt_2.gd:1750, room_dorfplatz.gd:121 (5 Stellen) | Sturz in 4 Zellen gut lesbar, Schreckgesicht mit großen Augen, Staubwolken in Zelle 3. Beginnt nicht im Stand (R5-AN-06). Ab Zelle 5 liegt die Kapuze über dem Kopf, das Gesicht ist weg (extern 831, weiterhin offen). |
| melken | schwach | schwach | in Ordnung | character_schmiede_ziege.gd:87, :91 | Das Gesicht ist in jeder der 8 Zellen ein anderes: Grinsen (0), Zähne (1), Profil (2), verzogene Linien (4), in Zelle 5 und 6 ein brauner Fleck wie ein Schnurrbart, in 7 ein großer brauner Mund; bei 140 ms flackert das. Max wechselt zwischen Hocke (0, 1, 4 bis 7) und Kniesitz (2, 3), die Hände springen vom Euter auf den Rücken, der Krug bekommt ab Zelle 4 einen längeren Hals (extern 832, weiterhin offen). Ziege und Krug sind mitgemalt. |
| hinsetzen | brauchbar | brauchbar | in Ordnung (sitzt im Prüfraum in der Luft, im Spiel auf Hebel oder Sofa; Szene nicht geprüft) | welt_4.gd:821, gesten_einsatz.gd:89, :90 | Die mitgemalte Kiste aus R5-AN-04 ist weg (erledigt). Zellen 1 bis 8 bleiben eine andere Zeichnung als der Stand (kein Aufschlag, dunkle Sohle). Zelle 3: vor den Fingerspitzen zwei dunkle Blöcke (extern 1276). Sitzpose 4 bis 8 sauber, Gesäß rückt noch nach links (extern 839, weiterhin offen). |
| katapult | brauchbar | schwach | in Ordnung (Flug auf der Stelle, im Spiel bewegt der Code die Figur; nicht geprüft) | welt_2.gd:1731 | Zellen 0 bis 2 Sitz auf dem Brett, barfuß, Dreiviertel-Gesicht; Zelle 3 Abwurf; Zellen 4 bis 12 sind neunmal dieselbe Flugzeichnung, nur um wenige Bildpunkte versetzt (extern 809, weiterhin offen). Finger gespreizt und spitz, aber je Hand zählbar. |
| kochloeffel | brauchbar | brauchbar | in Ordnung | gesten_welt_1.gd:22, :23, welt_2.gd:130, finale.gd:784 (13 Stellen) | Löffel in allen Zellen gleiche Farbe und Form, bleibt in derselben Hand; Funken in Zelle 7 und 8 als lose orange Bildpunkte gewollt. Körper ohne Aufschlag wie bei benutzen. Endet in Zelle 10 mit Löffel an der Hüfte, nicht im Stand (extern 863, weiterhin offen). |
| bohne | brauchbar | brauchbar | in Ordnung | gesten_welt_1.gd:15 | Ablauf gut lesbar: Bohne zeigen, knien, eindrücken, Eimer holen, gießen. Zellen 1, 2 und 12 sind eine breitere Dreiviertel-Zeichnung mit größerem Kopf als der Stand. Eimer steht ab Zelle 0 im Bild, bekommt in Zelle 8 einen hohen Henkel und wechselt in Zelle 12 die Hand; endet nicht im Stand (extern 862, R5-AN-06, weiterhin offen). Wasserstrahl und Erdfleck sauber. |
| zeitlupe | brauchbar | rund | in Ordnung | welt_3.gd:1361, :1446 | Zurückbeugen in 10 Zellen flüssig, tiefste Pose 1,44 s gehalten, endet im Stand. Die ferne Hand ist in Zelle 5 bis 7 dunkelbraun wie ein Handschuh, in Zelle 2 bis 4 hautfarben. Beide Schuhe rollen auf die Spitzen (extern 1271). |
| teig_gesicht | schwach | brauchbar | in Ordnung | gesten_finale.gd:21 | Das Gesicht ist ab Zelle 4 nicht mehr zu lesen: kein Auge, dunkle Striche über Nase und Mund, in Zelle 22 ein roter Bildpunkt an der Augenstelle. Der Teig ist braun wie die Haare und hängt wie ein Bart am Kinn; die Hände sind dunkle Klumpen mit Zacken; lose Bildpunkte um die Figur (Zelle 2, 3, 12). Zellen 6 bis 22 sind fast gleich (1,9 s Stillstand mit einzelnen Tropfen). Endet nicht im Stand (2371 px Unterschied). |
| vom_boden_aufstehen | sauber | rund | in Ordnung | gesten_einsatz.gd:91, room_dorfplatz.gd:233 (8 Stellen) | Liegen, Aufstützen, Sitzen, Knien, Hocke, Stand in 9 Zellen, jede Zelle ein eigener Schritt, Hände und Gesicht sauber, endet im Stand. Fußlinie jetzt durchgehend 200 (extern 840 erledigt). Schließt an die Endpose von fallen an (Kapuze über dem Kopf). |
| kapsel_aufstehen | schwach | brauchbar | in Ordnung (Kapsel steht mitten im Prüfraum) | nie aufgerufen (welt_3.gd:3685 nennt die Folge nur im Kommentar) | Alte Kapsel mitgemalt; Max darin kleiner, mit grauem Pulli und in Zelle 1 bis 3 schwarzen statt braunen Haaren; Zelle 4 ist die leere Kapsel. Schon als ungenutzt bekannt (R5-AN, W3-10; extern 808). |
| kapsel_hinlegen | schwach | brauchbar | in Ordnung (wie oben) | nie aufgerufen | Rückwärtsfolge derselben Bilder; Zelle 4 mit Deckel zeigt einen anderen, größeren Kopf mit offenen Augen (extern 1267). Ungenutzt. |
| suchlauf | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:17 | Zwei Zellen: Stand und Arm hoch mit Gerät. Gerät und Hand sind ein schmaler dunkler Strich über dem Kopf, als Fernbedienung nicht zu erkennen (extern 859, weiterhin offen). Pose ohne Hosenaufschlag. Kein Zwischenbild. |
| pfuetze | sauber | brauchbar | in Ordnung | welt_3.gd:900, :907 | Ein einzelnes Bild (Zelle 1): Max sitzt in der Pfütze, der Kater auf dem Kopf. Zeichnung sauber, Pfütze mitgemalt. Standbild ohne Atmen. |
| pfuetze_sprung | sauber | brauchbar | in Ordnung | welt_3.gd:916, :917 | Ein einzelnes Bild: der Kater im Absprung über Max. Sauber gezeichnet; als Schleife hängt der Kater in der Luft, solange das Bild steht (extern 861, dort als falsch gewertet; Szene nicht geprüft). |
| ruhe_gemalt | sauber | rund | in Ordnung | nie aufgerufen | Alle 8 Zellen bildgleich zu idle (nachgerechnet), nur ohne Rücklauf. Doppelt und ungenutzt. |
| stand_aufrecht | sauber | brauchbar | in Ordnung | finale.gd:1204, :1205 | Ein Bild: Max aufrecht, Hände hängen, 45 Farbtöne mehr als der Stand (feinere Schattierung), sauber. Kein Atmen. |
| talk_aufrecht | sauber | brauchbar | in Ordnung | finale.gd:1206 | stand_aufrecht mit sechs Mundformen; der Mund ändert je Zelle nur 3 bis 9 Bildpunkte, am Bildschirm kaum zu sehen. |
| walk | sauber | rund | in Ordnung | Engine (Gehen), cq_figur.gd:478 | 16 Zellen zu 44 ms, in jeder Zelle zwei Beine, Aufschlag und Schuhe wie im Stand, Fuß fest auf 200, Kopf ruhig (Höhe 182 bis 185). Oberkörper fast starr, Hände in der Tasche (extern 818, als Geschmack gewertet). |
| walk_alt | sauber | brauchbar | in Ordnung | nie aufgerufen | Alte Fassung mit 8 Zellen und kurzem Schritt, Beine eng beieinander; Füße rutschen bei diesem Vorschub (extern 817). Ungenutzt (A-07, weiterhin offen). |
| treppe_walk | sauber | brauchbar | in Ordnung (auf ebenem Boden aufgenommen, Fuß hebt bis 9 px; Treppe nicht geprüft) | cq_raum.gd:190 | 16 Zellen, zwei Beine in jeder Zelle, hinteres Bein und hinterer Schuh abgedunkelt. Das Knie kommt hoch, Kopf und Pulli bleiben fast auf einer Höhe (extern 821, weiterhin offen). |
| treppe_ab_walk | brauchbar | schwach | in Ordnung (auf ebenem Boden schwebt die Hocke 12 px; Treppe nicht geprüft) | cq_raum.gd:188 | In Zelle 4 bis 7 und 12 bis 15 (die Hälfte der Schleife) zieht Max beide Beine unter den Pulli zu einem Block, die Sohlen liegen bis 14 px über der Standlinie: liest sich als Hüpfen in der Hocke, nicht als Absteigen (extern 822, weiterhin offen). Der hintere Schuh ist in Zelle 0 bis 3 und 8 bis 11 graubraun statt rot. |

## max_kaesemann (46)

Der Körper ist in allen 46 Animationen derselbe wie bei Max: Der Vergleich Zelle gegen Zelle (`werkzeuge/an2_koerper.py`) findet in keiner Zelle fehlende Körperbildpunkte; die Unterschiede liegen in Maske, Band und Umhang. In der Spalte „Befund“ steht deshalb vor allem, ob Maske und Umhang sitzen. Zahlen in px sind die weißen Bildpunkte des Umhangs (Stand: 904) und die gelben der Maske (Stand: 46). „Im Kostüm zu sehen“: Das Kostüm trägt Max laut `game/skripte/welt_4.gd:797` bis `:805` nur in den Räumen kapitolis, fondue_fabrik und werbespot_set ab R10, bis er den Comic-Kanal verlässt (nur gelesen, nicht gespielt).

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | rund | Raum nicht geprüft (keine Aufnahme) | Engine (Stand); im Kostüm zu sehen | Bildgleich zu Max plus Maske und Umhang; Maske und Umhang in allen 8 Zellen gleich (Umhang 901 bis 908 px). |
| benutzen | brauchbar | brauchbar | Raum nicht geprüft (keine Aufnahme) | cq_prop.gd:41 (41 Stellen); im Kostüm zu sehen | Körper wie Max. Maske rutscht in Zelle 5 (Bild 7) auf die Stirn, das Auge liegt frei; Umhang schrumpft vom Stand (904 px) auf 604 bis 820 px und ist in Zelle 1 und 6 am schmalsten. |
| gaehnen | brauchbar | brauchbar | Raum nicht geprüft (keine Aufnahme) | gesten_welt_4.gd:94 (11 Stellen); im Kostüm nicht zu sehen (nur gelesen) | Maske in allen 7 Zellen über dem Auge; Umhang wächst beim Strecken von 813 auf 1422 px und fällt als starre Fläche (extern 1256 als falsch gewertet). |
| kopf_kratzen | sauber | rund | Raum nicht geprüft (keine Aufnahme) | spiel.gd:772 (17 Stellen); im Kostüm zu sehen | Maske folgt dem Kopf auch im Blick zum Spieler (Zelle 3, 4: beide Augen bedeckt), Umhang gleichmäßig 1059 bis 1109 px. |
| talk | sauber | brauchbar | in Ordnung | Engine (Reden); im Kostüm zu sehen | Bildgleich zu Max plus Maske und Umhang, beide in allen 6 Zellen gleich (46 und 904 px). |
| talk_hand | schwach | brauchbar | in Ordnung | gesten_einsatz.gd:120 ff. (447 Stellen); im Kostüm zu sehen | Zelle 2 (Bilder 5 und 6, 260 ms je Durchlauf): Maske nur ein gelbes Rechteck über dem nahen Auge, ohne Band, das zweite Auge liegt frei (27 statt 59 gelbe Bildpunkte). Zelle 3: Maske steht 3 px vor der Stirn über. Umhang ruhig (1057 bis 1090 px). |
| reden_pose | sauber | brauchbar | in Ordnung | gesten_welt_1.gd:59 (51 Stellen); im Kostüm: nicht geklärt | Bildgleich zu Max plus Maske und Umhang. |
| wackeln | brauchbar | brauchbar | in Ordnung | cq_raum.gd:1101, gesten_welt_2.gd:17; im Kostüm nicht zu sehen (nur gelesen) | Zelle 1: Maske nur als gelber Rahmen wie eine Brille (23 statt 46 bis 56 gelbe Bildpunkte). Umhang springt von 860 auf 1670 bis 1880 px und steht als starres Dreieck neben dem Bein. Körper wie Max (extern 1260). |
| heisser_sand | schwach | brauchbar | in Ordnung | gesten_welt_2.gd:12; im Kostüm nicht zu sehen (nur gelesen) | Umhang in Zelle 3 bis 7 ein weißes Rechteck mit harter Kante am ausgestreckten Arm (2615 px gegen 904 im Stand); in Zelle 5 und 6 nur noch ein Rahmen, durch den der Hintergrund scheint (Loch 1022 und 972 px). Maske sitzt in 3 bis 7 auf Wange und Nase statt über den Augen (extern 1205, dort „nicht umsetzen“; weiterhin zu sehen). |
| speer | schwach | brauchbar | in Ordnung | gesten_welt_2.gd:14, :15; im Kostüm nicht zu sehen (nur gelesen) | Umhang fehlt in Zelle 1 ganz (6 px), ist in Zelle 3 bis 5 eine 3500 px große weiße Platte mit waagerechter Unterkante, ab Zelle 6 ein Streifen von 67 px (extern 1204, 1257). Maske in Zelle 1 blass und halb (30 gelbe Bildpunkte). |
| diskus | schwach | brauchbar | in Ordnung | gesten_welt_2.gd:16 (16 Stellen); im Kostüm nicht zu sehen (nur gelesen) | Umhang verschwindet in Zelle 3 bis 6 (17, 7, 6, 6 px gegen 904 im Stand) und ist in Zelle 7 bis 11 ein Streifen von 67 px hinter dem Bein (extern 1209, dort „nicht umsetzen“; weiterhin zu sehen). Maske in allen 13 Zellen über den Augen. Diskus wie bei Max. |
| fallen | brauchbar | brauchbar | Raum nicht geprüft (keine Aufnahme) | welt_2.gd:1750 (5 Stellen); im Kostüm nicht zu sehen (nur gelesen) | Maske in Zelle 0 bis 4 richtig, ab 5 ist das Gesicht unter der Kapuze (keine Maske nötig). Umhang liegt als weißer Keil unter dem Kopf wie ein Kissen (extern 1201). |
| melken | schwach | schwach | Raum nicht geprüft (keine Aufnahme) | character_schmiede_ziege.gd:87, :91; im Kostüm nicht zu sehen (nur gelesen) | Gesicht und Posenwechsel wie Max. Maske in allen 8 Zellen, in Zelle 5 rutscht sie auf die Wange. Umhang nur in Zelle 2 zu sehen (weißer Streifen links), in den anderen sieben Zellen fehlt er (extern 1202). |
| hinsetzen | brauchbar | brauchbar | in Ordnung (sitzt im Prüfraum in der Luft) | welt_4.gd:821, gesten_einsatz.gd:89, :90; im Kostüm nicht zu sehen (nur gelesen) | Maske in allen 9 Zellen richtig. Umhang halbiert sich beim ersten Bild (904 → 442 px) und liegt ab Zelle 4 als weißes Polster unter dem Gesäß. Körper wie Max. |
| katapult | schwach | schwach | in Ordnung | welt_2.gd:1731; im Kostüm nicht zu sehen (nur gelesen) | Zelle 3 (Abwurf): keine Maske, nur ein dünner Rahmen wie eine Brille (2 gelbe Bildpunkte). Zellen 0 bis 2: Maske als gelber Block, der vor der Stirn übersteht. Umhang erst weißes Polster unter dem Brett (217 px), in Zelle 3 eine Platte von 1900 px, danach 528 px. Flug wie Max (extern 1277). |
| kochloeffel | brauchbar | brauchbar | in Ordnung | gesten_welt_1.gd:22 (13 Stellen); im Kostüm nicht zu sehen (nur gelesen) | Maske in allen 11 Zellen über den Augen. Umhang flackert: 1057 px in Zelle 3, 316 px in Zelle 4, 700 px in Zelle 5 (extern 1282 nennt nur den Löffel). |
| bohne | schwach | brauchbar | in Ordnung | gesten_welt_1.gd:15; im Kostüm nicht zu sehen (nur gelesen) | Umhang verschwindet: 214 px in Zelle 1 und 2, dann 9, 3, 2, 2, 46, 0 px in Zelle 3 bis 8 (Stand 904); in 9 von 13 Zellen steht Max ohne Umhang da (extern 1213, 1283, dort „nicht umsetzen“). Maske in Zelle 0 bis 11 über den Augen, in Zelle 12 (Blick zum Spieler) nur ein gelbes Gitter wie eine Brille. |
| zeitlupe | schwach | rund | in Ordnung | welt_3.gd:1361, :1446; im Kostüm nicht zu sehen (nur gelesen) | Umhang wird zu weißen Rechtecken und Stufen: Zelle 1 eine Platte von 2958 px, Zelle 2 ein flacher Sockel, in Zelle 3 nur noch ein Rahmen mit Loch (1668 px Hintergrund scheinen durch), Zelle 4 (1,44 s gehalten) eine Platte mit gerader Oberkante (extern 1208, dort „nicht umsetzen“). Maske folgt dem gekippten Kopf. |
| teig_gesicht | schwach | brauchbar | in Ordnung | gesten_finale.gd:21; im Kostüm nicht zu sehen (nur gelesen) | Wie Max, dazu: Die Maske fehlt in Zelle 16, 17, 21 und 22 ganz (0 gelbe Bildpunkte), also auch im letzten, stehenbleibenden Bild. Der Umhang schrumpft von 2892 px (Zelle 2) auf einen Lappen von 88 bis 200 px an der Hüfte (extern 1331 nennt nur die Spritzer). |
| vom_boden_aufstehen | brauchbar | rund | in Ordnung | gesten_einsatz.gd:91 (8 Stellen); im Kostüm nicht zu sehen (nur gelesen) | Körper wie Max. Maske ab Zelle 1 richtig (Zelle 0: Gesicht unter der Kapuze). Umhang: 0 px im Liegen, 451 px in Zelle 1, dann 92, 4, 19, 4 px beim Knien, erst ab Zelle 7 wieder voll (extern 1287, dort „nicht umsetzen“). |
| kapsel_aufstehen | schwach | brauchbar | in Ordnung (Kapsel steht mitten im Prüfraum) | nie aufgerufen | Wie Max; in der Kapsel sitzt Max ohne Maske und ohne Umhang (extern 1206). Ungenutzt. |
| kapsel_hinlegen | schwach | brauchbar | in Ordnung (wie oben) | nie aufgerufen | Wie Max, ohne Maske; in Zelle 4 hängt links außen an der Kapsel ein weißer Umhangzipfel (460 px), der zu nichts gehört (extern 1267). Ungenutzt. |
| suchlauf | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:17; im Kostüm nicht zu sehen (nur gelesen) | Wie Max; Maske in beiden Zellen richtig, Umhang 904 und 1116 px (extern 1272, weiterhin offen). |
| pfuetze | brauchbar | brauchbar | in Ordnung | welt_3.gd:900, :907; im Kostüm nicht zu sehen (nur gelesen) | Maske sitzt. Der Umhang fehlt; links am Hals bleiben 7 lose weiße Bildpunkte stehen. |
| pfuetze_sprung | brauchbar | brauchbar | in Ordnung | welt_3.gd:916, :917; im Kostüm nicht zu sehen (nur gelesen) | Maske sitzt. Vom Umhang nur 45 weiße Bildpunkte als Splitter links am Kopf (extern 1281 nennt nur den Kater). |
| ruhe_gemalt | sauber | rund | in Ordnung | nie aufgerufen | Bildgleich zu idle des Käsemanns (nachgerechnet). Doppelt und ungenutzt. |
| stand_aufrecht | sauber | brauchbar | in Ordnung | finale.gd:1204, :1205; im Kostüm nicht zu sehen (nur gelesen) | Wie Max plus Maske und Umhang (948 px). |
| talk_aufrecht | sauber | brauchbar | in Ordnung | finale.gd:1206; im Kostüm nicht zu sehen (nur gelesen) | Wie Max plus Maske und Umhang, beide in allen 6 Zellen gleich. |
| walk | brauchbar | rund | in Ordnung | Engine (Gehen), cq_figur.gd:478; im Kostüm zu sehen | Körper wie Max, Maske in allen 16 Zellen gleich (44 px). Umhang 927 bis 1045 px, nur in Zelle 2 und 10 ein Bild lang auf 653 px verschmälert (zweimal je Durchlauf, je 44 ms). |
| walk_alt | sauber | brauchbar | Raum nicht geprüft (keine Aufnahme) | nie aufgerufen | Wie Max plus Maske und Umhang (872 bis 988 px). Ungenutzt (extern 1203). |
| treppe_walk | brauchbar | brauchbar | in Ordnung | cq_raum.gd:190; im Kostüm: nicht geklärt | Wie Max; Maske fest. Umhang halbiert sich in Zelle 2, 3, 10 und 11 (397 px gegen 724 bis 895 px), also zweimal je Durchlauf (extern 1289). |
| treppe_ab_walk | schwach | schwach | in Ordnung | cq_raum.gd:188; im Kostüm: nicht geklärt | Wie Max; dazu schrumpft der Umhang in der Hocke auf einen Zipfel (159, dann 31 bis 33 px in Zelle 4 bis 7 und 12 bis 15) und ist im nächsten Schritt wieder 470 px groß (extern 1215, 1290, dort „nicht umsetzen“). Maske fest. |
| gehen_vorn | schwach | schwach | in Ordnung | Engine (Gehen zum Spieler), cq_figur.gd:636, :648; im Kostüm zu sehen | In allen 8 Zellen ist die Maske nur ein dünner gelber Rahmen um beide Augen, die Augen sind zu sehen: eine gelbe Brille, keine Maske (10 gelbe Bildpunkte gegen 46 im Stand). Der Umhang ist ein schmaler weißer Streifen nur an der linken Hüfte (135 bis 266 px). Beine: 4 Zellen derselbe Fuß vorn, dann Seitenwechsel ohne Durchschwung (extern 1259 und 799, weiterhin offen). Die Max-Fassung wird in einem offenen PR ersetzt, die Käsemann-Fassung nicht. |
| regen_wischen | brauchbar | brauchbar | in Ordnung | gesten_welt_3.gd:13; im Kostüm nicht zu sehen (nur gelesen) | Drei Zellen: Stand, Faust hoch, Ärmel vor dem Gesicht (verdeckt die Maske, passt). Faust in Zelle 1 dunkel wie der Ärmel, kein Wischweg (extern 1327). Umhang ruhig (1099 bis 1102 px). |
| ruecken_halten | brauchbar | brauchbar | in Ordnung | gesten_einsatz.gd:588 (Welt 3 nach dem Hexenschuss); im Kostüm nicht zu sehen (nur gelesen) | Drei Zellen, Hand an der Hüfte, verzogenes Gesicht, Maske sitzt; unter den Fingern ein dunkler gerader Fortsatz (extern 1330). Umhang 781 bis 889 px. |
| schlucken | brauchbar | brauchbar | in Ordnung | gesten_welt_3.gd:37; im Kostüm nicht zu sehen (nur gelesen) | Drei Zellen; in Zelle 1 (Kopf im Nacken) liegt die Maske auf Stirn und Haar, das Auge darunter ist frei. Die Bewegung liest sich als Blinzeln (extern 857, 1328, weiterhin offen). |
| stempel_ansehen | brauchbar | brauchbar | in Ordnung | gesten_welt_3.gd:31; im Kostüm nicht zu sehen (nur gelesen) | Drei Zellen; Maske in allen richtig, auch im Blick zum Spieler. Der blaue Abdruck springt erst in Zelle 2 auf die Hand (extern 885, 1270). |
| lichtroehre_heben | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:19 bis :21 (laut Kommentar außerhalb des Comic-Kanals); im Kostüm nicht zu sehen (nur gelesen) | Zwei Zellen: Stand und Röhre über der Schulter im breiten Stand. Die Maske ist hier eine richtige Maske (auf main keine Brille wie bei lichtroehre_schwingen in PR 149, R6-PR-101). Das Heben selbst fehlt (extern 882). Umhang wächst von 904 auf 1380 px. |
| pastille | brauchbar | brauchbar | in Ordnung | gesten_welt_3.gd:36; im Kostüm nicht zu sehen (nur gelesen) | Drei Zellen; das dunkle Kügelchen wechselt von der nahen Hand (Zelle 1) in die andere Hand am Mund (Zelle 2) (extern 1333). Maske und Umhang ruhig. |
| nudeln | brauchbar | brauchbar | in Ordnung | gesten_welt_3.gd:98; im Kostüm nicht zu sehen (nur gelesen) | Vier Zellen; Schale und Stäbchen bleiben in Form und Hand gleich, zwischen Schale und Mund wird nichts geführt (extern 1336). Maske und Umhang ruhig (1099 bis 1136 px). |
| mit_drachenei | sauber | brauchbar | in Ordnung | room_dachboden.gd:925; im Kostüm nicht zu sehen (nur gelesen) | Zwei Zellen; das Ei ist sauber gemalt (orange Schuppen), beide Hände umfassen es, Maske sitzt. Nur 120 ms Übergang, dann steht das Haltebild (extern 865, 1285). |
| mit_kornsack | sauber | brauchbar | in Ordnung | room_dachboden.gd:925; im Kostüm nicht zu sehen (nur gelesen) | Zwei Zellen; Sack über der Schulter, Schrittpose, Maske sitzt. Die losen Bildpunkte hinter der Ferse aus extern 895 und 1286 sind weg (erledigt, nachgezählt: keine losen Teile). |
| mit_energiezelle | sauber | brauchbar | in Ordnung | room_dachboden.gd:925; im Kostüm nicht zu sehen (nur gelesen) | Zwei Zellen; Zelle in der Hand klar erkennbar, Maske sitzt. Lose Bildpunkte aus extern 866 und 1286 sind weg (erledigt, nachgezählt). |
| wenden | schwach | brauchbar | in Ordnung | room_dorfplatz.gd:207; im Kostüm nicht zu sehen (nur gelesen) | Fünf Zellen Drehung über die Frontansicht. Die Maske sitzt in Zelle 1 an der Schläfe, in Zelle 2 (220 ms) als gelber Klotz auf Wange und Nase, in Zelle 3 am anderen Ohr; erst Zelle 4 trifft die Augen. Der Umhang bleibt nach der Drehung links, also vor der Figur (extern 1214, dort „nicht umsetzen“). |
| voran | brauchbar | brauchbar | in Ordnung | nie aufgerufen (nur game/tests/werkzeuge/w4_reste_aufnahme.gd:116) | Zwei Zellen: Stand und gemalte Heldenpose mit Zeigefinger. In der Pose sind Maske (runde Dominomaske) und Umhang (Kragen und Schleife, hellblau schattiert) anders gezeichnet als im Stand (extern 1291, weiterhin offen). Ungenutzt. |
| maske_ab | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:85 (W4_FERN_MAX_0280); im Kostüm zu sehen | Fünf Zellen: Griff an die Maske, Maske auf die Stirn, Maske in der Hand, Hände am Umhangknoten. Hände und Gesicht sauber gemalt. Ab Zelle 1 andere Zeichnung als der Stand (Dreiviertel-Ansicht, Umhang mit Kragen). In Zelle 4 ist die Maske aus der Hand verschwunden, ohne dass Max sie wegsteckt. Die Hand greift in Zelle 1 jetzt an die Maske (extern 1292 zum Teil erledigt). |

## max_ente (3)

Die Ente ist keine spielbare Variante, sondern wird in `welt_3.gd:3593` als kleines Bild eingeblendet (nur gelesen).

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | brauchbar | brauchbar | Im Prüfraum dunkler als das Blatt (Pulli 33,48,61 statt 92,111,125), Ursache nicht geklärt; Größe dort 84 px gegen 155 px bei Max. Im Spiel nur als Einblendung, nicht geprüft | Engine (Stand), aber die Figur erscheint nur als Einblendung mit watscheln (welt_3.gd:3593, nur gelesen): idle läuft dort nicht | Zwei Zellen, die sich um wenige Bildpunkte unterscheiden (Lid). Ente mit Max' Haaren, Schnabel und Schuhe klar. Pulli grau statt dunkelblau wie bei Max; je Zelle ein loser Bildpunkt. |
| talk | brauchbar | brauchbar | wie idle | Engine (Reden), läuft in der Einblendung nicht (nur gelesen) | Drei Zellen, der Schnabel öffnet sich um 1 bis 2 px; je Zelle ein loser Bildpunkt. |
| watscheln | sauber | brauchbar | Raum nicht geprüft (keine Aufnahme) | welt_3.gd:3593 (Einblendung Büro, Skala 0,6) | 16 verschiedene Zellen zu 100 ms (bei extern 1108 waren es fünf Zeichnungen: seitdem neu gebaut); die Schuhe wechseln sichtbar, in jeder Zelle beide Füße oder einer vor dem anderen, kein Loch. Der Körper wippt 1 bis 2 px und steht 1 bis 3 px über der Standlinie (Fuß 106 bis 108 gegen 109). Schritt klein, mehr Wackeln als Gehen. |

## max_pilz (5)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | rund | in Ordnung (mit Hut 185 px hoch, steht auf dem Boden) | Engine (Stand) | Acht Zellen Atmen wie Max, Hut in Form und Streifen fest, keine Löcher. |
| talk | brauchbar | brauchbar | in Ordnung | Engine (Reden) | Sechs Zellen mit Handgesten statt nur Mund: offene Hand, beide Hände, Faust an der Brust. Zelle 1 ist dunkler und schmaler gezeichnet als die anderen (andere Schattierung), Zelle 2 dreht das Gesicht zum Spieler. Hände mit erkennbaren Fingern. |
| walk | sauber | rund | in Ordnung | Engine (Gehen) | Acht Zellen zu 60 ms, zwei Beine in jeder Zelle, hinteres Bein abgedunkelt, Fuß fest auf 233, Hut ruhig. Aufschläge breiter als im Stand. Oberkörper starr (extern 980, dort „nicht umsetzen“). |
| gehen_vorn | brauchbar | schwach | in Ordnung | Engine (Gehen zum Spieler), cq_figur.gd:636, :648 | Vier Zellen lang derselbe Schuh vorn, in Zelle 4 Seitenwechsel ohne Durchschwung (extern 908, Priorität A, weiterhin offen). Die Figur ist 5 bis 7 px kleiner als im Stand (213 bis 215 gegen 220). Gesicht und Logo sauber. |
| gehen_hinten | brauchbar | brauchbar | in Ordnung | Engine (Gehen vom Spieler weg), cq_figur.gd:636 | Acht Zellen zu 60 ms; in Zelle 3, 4 und 7 klappt eine große hellblaue Sohle hoch, in Zelle 1 und 5 nur eine kleine rote Schuhspitze: die beiden Halbschritte sind ungleich (extern 932, weiterhin offen). Rückenansicht sauber. |

## max_testbild (1)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | brauchbar | brauchbar | in Ordnung (liegt am Boden, 159 px lang, passt zu Max' Standhöhe 155 px) | welt_4.gd:941 (Variante, solange Max im Testbild liegt) | Ein einzelnes Bild, kein Atmen. Das Gesicht ist grob: das Auge ein schwarzer Fleck, kein Mund. Die erhobene Hand endet in einer dunklen Zacke, die andere Hand ist sauber. Alle Farben stumpfer als bei Max (Pulli 70,71,100 statt 58,68,102; Haut 216,160,132 statt 232,183,150; Jeans 37,70,107 statt 18,78,137). |

## Funde

Belege liegen in `docs/review/2026-12-23/belege/an2/`. Je schwacher Animation gibt es `<blatt>__<animation>_main.gif` (Spieltempo, 3-fach) und `<blatt>__<animation>_blatt.png` (Prüfblatt verkleinert).

### R6-AN-201 (wichtig, Sprite): Käsemann `talk_hand`, Maske in Zelle 2 nur halb

- Fundstelle: `max_kaesemann` / `talk_hand`, Zelle 2 (Bilder 5 und 6 der Folge, 260 ms je Durchlauf von 1,95 s). Aufrufe im Kostüm: `game/skripte/gesten_einsatz.gd:515`, `:516`, `:531` bis `:535` (sieben Zeilen von Max in Kapitolis, Fabrik, Werbespot und beim Fernsehen), dazu überall, wo die Regie `talk_hand` statt `talk` setzt.
- Beschreibung: Wenn Max das Gesicht zum Spieler dreht, bleibt von der Maske ein gelbes Rechteck über dem nahen Auge, ohne Band, das zweite Auge liegt frei (27 statt 59 gelbe Bildpunkte). Im nächsten Bild (Zelle 3) ist die Maske wieder ganz da und steht 3 px vor der Stirn über. Die Maske flackert also bei jeder Redegeste.
- Beleg: `maske_fehlstellen.png` (Köpfe von links: Stand richtig, `talk_hand` 2, `talk_hand` 3, …), `max_kaesemann__talk_hand_main.gif`.
- Vorschlag: In `tools/grafik_w4/kaesemann.py` die Maske für diese Zelle wie in `kopf_kratzen` Zelle 3 und 4 setzen (dort sind im Blick zum Spieler beide Augen bedeckt), Blatt neu erzeugen.

### R6-AN-202 (wichtig, Sprite und Bewegung): Käsemann `gehen_vorn`, Brille statt Maske

- Fundstelle: `max_kaesemann` / `gehen_vorn`, alle 8 Zellen. Aufruf: `game/skripte/objekte/cq_figur.gd:636`, `:648` (Gang zum Spieler hin, im Kostüm zu sehen).
- Beschreibung: Von vorn ist die Maske nur ein dünner gelber Rahmen um beide Augen, die Augen sind zu sehen (10 gelbe Bildpunkte gegen 46 im Stand). Das liest sich als gelbe Brille. Der Umhang ist ein schmaler weißer Streifen an der linken Hüfte (135 bis 266 px gegen 904). Beim Losgehen zum Spieler wechselt Max also von Maske und Umhang zu Brille und Zipfel. Die Beine sind die alte Fassung: vier Zellen derselbe Fuß vorn, dann Seitenwechsel (extern 1259 und 799, weiterhin offen).
- Dazu: Die Max-Fassung von `gehen_vorn` wird in einem offenen PR ersetzt, die Käsemann-Fassung steht nicht in `notizen/pr-ersetzte-animationen.txt`. Nach dem Merge laufen Max und Käsemann verschieden.
- Beleg: `maske_fehlstellen.png` (vierter Kopf), `max_kaesemann__gehen_vorn_main.gif`, `max_kaesemann__gehen_vorn_blatt.png`.
- Vorschlag: Nach dem Merge der neuen Max-Fassung das Käsemann-Blatt neu erzeugen und die Frontmaske als gefüllte Maske zeichnen (wie in `maske_ab` Zelle 1), Umhang hinter beiden Schultern.

### R6-AN-203 (kosmetisch, Sprite): Käsemann `benutzen`, Maske rutscht auf die Stirn

- Fundstelle: `max_kaesemann` / `benutzen`, Zelle 5 (Bild 7, 120 ms). Aufruf: `game/skripte/objekte/cq_prop.gd:41`, `cq_figur.gd:690` (jede Benutzen-Geste, im Kostüm zu sehen).
- Beschreibung: In Zelle 5 liegt die Maske 7 px höher als in den Nachbarzellen auf Stirn und Haar, das Auge darunter ist frei. Der Umhang schrumpft beim Einstieg von 904 auf 615 px und beim Ausstieg auf 604 px.
- Beleg: `maske_fehlstellen.png` (fünfter Kopf).
- Vorschlag: Maskenanker für Zelle 5 korrigieren, Umhang in Zelle 1 und 6 an die Nachbarn angleichen.

### R6-AN-204 (kosmetisch, Sammelfund): Käsemann-Blatt trägt 35 Animationen mit, die im Kostüm nie laufen, darunter alle mit kaputtem Umhang

- Fundstelle: `game/grafik/figuren/max_kaesemann.png`, erzeugt von `tools/grafik_w4/kaesemann.py`; Kostüm nur laut `game/skripte/welt_4.gd:797` bis `:805` (nur gelesen).
- Beschreibung: Von den 46 geprüften Animationen sind im Kostüm acht zu sehen (`idle`, `talk`, `walk`, `gehen_vorn`, `benutzen`, `kopf_kratzen`, `talk_hand`, `maske_ab`), bei drei ist es nicht geklärt (`treppe_walk`, `treppe_ab_walk`, `reden_pose`), 35 gehören zu Szenen der Welten 1 bis 3, des Dachbodens oder des Finales. Genau dort liegen die sichtbaren Fehler, weil Maske und Umhang nach Regel aufgesetzt sind:
  - Umhang verschwindet: `diskus` Zelle 3 bis 6 (6 bis 17 px), `bohne` Zelle 3 bis 8 (0 bis 46 px), `speer` Zelle 1 (6 px), `vom_boden_aufstehen` Zelle 3 bis 5 (4 bis 19 px), `melken` (in 7 von 8 Zellen), `pfuetze` (7 lose Bildpunkte), `treppe_ab_walk` Zelle 5 bis 7 (31 px).
  - Umhang wird zur Platte oder zum Rahmen: `speer` Zelle 3 bis 5 (rund 3500 px), `heisser_sand` Zelle 3 bis 7 (2615 px, in Zelle 5 und 6 nur ein Rahmen mit Loch), `zeitlupe` Zelle 1 bis 6 (Rechtecke, in Zelle 3 ein Rahmen mit 1668 px Loch), `katapult` Zelle 3 (1900 px), `teig_gesicht` Zelle 2 (2892 px).
  - Maske fehlt oder ist eine Brille: `katapult` Zelle 3, `speer` Zelle 1, `wackeln` Zelle 1, `bohne` Zelle 12, `teig_gesicht` Zelle 16, 17, 21, 22 (fehlt ganz), `schlucken` Zelle 1 (auf der Stirn), `wenden` Zelle 1 bis 3, `heisser_sand` Zelle 3 bis 7 (auf der Wange), `kapsel_aufstehen` und `kapsel_hinlegen` (keine Maske).
- Bekannt: Die Umhangfehler stehen in der externen Prüfung (1201, 1202, 1204, 1205, 1208, 1209, 1213, 1214, 1215, 1287) und sind dort mit „nicht umsetzen“ entschieden. Neu sind die Maskenstellen in `katapult`, `speer`, `wackeln`, `bohne`, `teig_gesicht` und `schlucken` und die Zuordnung, dass keine dieser Animationen im Kostüm läuft.
- Beleg: `maske_fehlstellen.png`, `max_kaesemann__heisser_sand_main.gif`, `max_kaesemann__speer_main.gif`, `max_kaesemann__diskus_main.gif`, `max_kaesemann__bohne_main.gif`, `max_kaesemann__zeitlupe_main.gif`, `max_kaesemann__katapult_main.gif`, `max_kaesemann__teig_gesicht_main.gif`, `max_kaesemann__wenden_main.gif`, je mit `_blatt.png`.
- Vorschlag: Nicht reparieren. Das Käsemann-Blatt nur aus den Animationen erzeugen, die im Comic-Kanal laufen können (Liste aus `gesten_welt_4.gd`, `gesten_einsatz.gd` für die W4-Zeilen und den Animationen der Engine), für alles andere auf das Max-Blatt zurückfallen. Vorher im Spiel prüfen, ob das Kostüm wirklich nirgends sonst getragen wird.

### R6-AN-205 (wichtig, Sprite und Bewegung): Max `melken`, Gesicht in jeder Zelle anders

- Fundstelle: `max` / `melken` (und bildgleich `max_kaesemann` / `melken`), Schleife 8 Zellen zu 140 ms. Aufruf: `game/characters/schmiede_ziege/character_schmiede_ziege.gd:87`, `:91` (Welt 1, Schmiede).
- Beschreibung: Grinsen (Zelle 0), gefletschte Zähne (1), Profil (2), verzogene Linien (4), in Zelle 5 und 6 ein brauner Fleck unter der Nase wie ein Schnurrbart, in Zelle 7 ein großer brauner Mund. Bei 140 ms je Bild flackert das Gesicht. Dazu die schon bekannten Sprünge: Hocke (0, 1, 4 bis 7) gegen Kniesitz (2, 3), Hände vom Euter auf den Rücken, Krug mit längerem Hals ab Zelle 4 (extern 832, weiterhin offen).
- Beleg: `max_melken_gesichter.png` (Köpfe der Zellen 0 bis 7), `max__melken_main.gif`, `max__melken_blatt.png`.
- Vorschlag: Ein Gesicht festlegen (Zelle 0 oder 2) und in alle Zellen einsetzen; die Schleife auf die vier Zellen der Hocke mit Händen am Euter kürzen.

### R6-AN-206 (wichtig, Sprite): Max `teig_gesicht`, Gesicht nicht zu lesen

- Fundstelle: `max` / `teig_gesicht` (und `max_kaesemann`), 22 Zellen. Aufruf: `game/skripte/gesten_finale.gd:21` (`FI_RAET_NAR_0350`, 2,5 s gehalten).
- Beschreibung: Ab Zelle 4 hat das Gesicht kein Auge und keinen Mund mehr, nur dunkle Striche; der Teig ist braun wie die Haare und hängt wie ein Bart am Kinn, die Hände sind dunkle Klumpen mit Zacken. Zellen 6 bis 22 sind fast gleich (1,9 s Stillstand mit einzelnen Tropfen). Die Folge endet nicht im Stand. Die externe Prüfung nennt nur die Spritzer auf dem Pulli (1331, „nicht umsetzen“).
- Beleg: `max_teig_gesicht_zellen.png` (Zellen 2, 3, 6, 12, 22 von Max, 4, 16, 22 vom Käsemann), `max__teig_gesicht_main.gif`, `max__teig_gesicht_blatt.png`.
- Vorschlag: Teig hell (Teigfarbe) statt braun, ein Auge frei lassen, Hände mit hellem Teig statt dunkel; Folge auf rund 10 Zellen kürzen.

### R6-AN-207 (kosmetisch, Gegenstand): Max `diskus`, der Diskus wechselt Form und Größe

- Fundstelle: `max` / `diskus`, Zelle 3 gegen Zelle 4. Aufruf: `game/skripte/gesten_welt_2.gd:16`, `:18` bis `:20`.
- Beschreibung: In Zelle 2 und 3 ist der Diskus eine graue Scheibe mit Ring (rund 20 px), in Zelle 4 bis 8 ein dunkles Oval von halber Größe. In Zelle 2 und 3 haben die Schuhe schwarze Riemen. Die Sprünge der Bewegung und das fehlende Geschoss sind bekannt (R5-AN-05, R5-AN-68, extern 836).
- Beleg: `max_diskus_gegenstand.png` (Zelle 3, 4, 8).
- Vorschlag: Den Diskus aus Zelle 3 in die Zellen 4 bis 8 übernehmen (von der Kante gesehen als schmale graue Ellipse gleicher Länge).

### R6-AN-208 (kosmetisch, Sammelfund): Gesten von Max sind eine andere Zeichnung als der Stand

- Fundstelle: `max` / `benutzen`, `gaehnen`, `kochloeffel`, `suchlauf`, `hinsetzen`, jeweils ab Zelle 1; Aufrufe siehe Tabelle (`benutzen` an 41 Stellen).
- Beschreibung: Der Stand hat einen grauen Hosenaufschlag, hohe rote Schuhe und das Logo als Strich. Die Gestenzellen haben lange Hosenbeine ohne Aufschlag, flache Schuhe mit heller Spitze, das Logo als Quadrat und sind 2 bis 3 px kleiner. Beim ersten und letzten Bild jeder Geste springen Füße und Logo. `kopf_kratzen`, `talk` und `reden_pose` behalten den Stand und zeigen, dass es auch ohne Sprung geht.
- Beleg: `max_stand_gegen_geste.png` (Beine von links: Stand, `benutzen` 1, `gaehnen` 1, `kochloeffel` 1, `suchlauf` 1, `hinsetzen` 1).
- Vorschlag: Beim nächsten Neubau dieser Gesten Unterkörper und Logo aus dem Stand übernehmen (Teile-Rig), nur Arme und Kopf bewegen.

### R6-AN-209 (kosmetisch, Farbe): einzelne Hände und Schuhe wechseln die Farbe

- Fundstelle: `max` / `zeitlupe` Zelle 5 bis 7 (`welt_3.gd:1361`): ferne Hand dunkelbraun, in Zelle 2 bis 4 hautfarben. `max` / `treppe_ab_walk` Zelle 0 bis 3 und 8 bis 11 (`cq_raum.gd:188`): hinterer Schuh graubraun statt rot.
- Beleg: `max_hand_und_schuh_farbe.png` (`zeitlupe` 4, 5, 6; `treppe_ab_walk` 0, 5; `walk` 0 zum Vergleich).
- Vorschlag: Hand in Hautton mit Schatten, Schuh in dunklem Rot wie in `walk`.

### R6-AN-210 (kosmetisch, Sprite): `max_testbild` / `idle`, grobes Gesicht und stumpfe Farben

- Fundstelle: `max_testbild` / `idle`, ein Bild; Aufruf `game/skripte/welt_4.gd:941` (Max liegt im Testbild).
- Beschreibung: Das Auge ist ein schwarzer Fleck, ein Mund fehlt, die erhobene Hand endet in einer dunklen Zacke. Pulli, Haut und Jeans sind stumpfer als bei Max (70,71,100 statt 58,68,102; 216,160,132 statt 232,183,150; 37,70,107 statt 18,78,137). Es ist ein Standbild ohne Atmen. Größe und Lage im Raum passen.
- Beleg: `max_testbild_idle.png` (5-fach), Farbwerte aus `game/grafik/figuren/max_testbild.png` und `max.png` (häufigste Farbe je Fläche).
- Vorschlag: Gesicht und Farben aus der Endpose von `fallen` oder aus `vom_boden_aufstehen` Zelle 1 übernehmen, zwei Zellen Atmen.

### R6-AN-211 (kosmetisch, Bestand): doppelte und ungenutzte Folgen in den Max-Blättern

- Fundstelle: `max` und `max_kaesemann` je `ruhe_gemalt` (alle 8 Zellen bildgleich zu `idle`, nachgerechnet), `walk_alt`, `kapsel_aufstehen`, `kapsel_hinlegen`; `max_kaesemann` / `voran` (nur in `game/tests/werkzeuge/w4_reste_aufnahme.gd:116`); `talk_hand` Zelle 1 wird in der Folge nie gezeigt. Im Code gesucht mit grep über `game/`.
- Bekannt: `walk_alt` und die Kapselfolgen als Altfassungen (A-07, W3-10, weiterhin offen). Neu: `ruhe_gemalt` und `voran`.
- Beleg: Suche im Code (keine Treffer außer `welt_3.gd:3685`, ein Kommentar), Zählung in `messwerte.md` („Aufrufe im Code (0)“).
- Vorschlag: aus den Blättern nehmen, wenn der Max-Bogen ohnehin neu gebaut wird; `talk_hand` Zelle 1 als Übergang an der Naht 4 → 0 einsetzen (extern 879).

### R6-AN-212 (kosmetisch, Einbau): offene PRs ersetzen Max-Fassungen, die Käsemann-Gegenstücke bleiben alt

- Fundstelle: `notizen/pr-ersetzte-animationen.txt` nennt `max/gehen_vorn`, `lichtroehre_heben`, `mit_drachenei`, `mit_energiezelle`, `mit_kornsack`, `nudeln`, `pastille`, `regen_wischen`, `ruecken_halten`, `schlucken`, `stempel_ansehen`, `wenden`, aber nicht die gleichnamigen Folgen von `max_kaesemann`.
- Beschreibung: Nach dem Merge zeigen Max und Käsemann bei diesen zwölf Namen verschiedene Zeichnungen. Im Kostüm zu sehen ist davon nur `gehen_vorn` (siehe R6-AN-202); die übrigen elf fallen unter R6-AN-204.
- Beleg: die Liste selbst; `/home/user/pr-pruef/main-welt-4/max_kaesemann__<name>.png` ist vorhanden, `max__<name>.png` fehlt.
- Vorschlag: `tools/grafik_w4/kaesemann.py` nach dem Merge laufen lassen und das Blatt neu erzeugen.

## Weiterhin offen (alte Nummern, auf main noch zu sehen)

- extern 804 `heisser_sand` (dieselbe Zeichnung, nur verschoben), 809 `katapult` (neun gleiche Flugbilder), 821 `treppe_walk` (Rumpf steigt nicht), 822 `treppe_ab_walk` (Beine als Block, 14 px über der Linie), 831 `fallen` (Kopf unter der Kapuze), 832 `melken` (Posenwechsel), 834 `wackeln`, 835 `speer`, 836 `diskus`, 839 `hinsetzen`, 859 und 1272 `suchlauf` (Gerät nicht zu erkennen), 862 `bohne`, 863 `kochloeffel`, 878 `gaehnen`, 879 `talk_hand` (Naht), 880 `benutzen`, 857 `schlucken`, 908 `max_pilz` `gehen_vorn`, 932 `max_pilz` `gehen_hinten`, 1259 und 799 Käsemann `gehen_vorn`, 1291 `voran`.
- R5-AN-05 (`diskus`, Sprung in die Hocke), R5-AN-06 (`bohne`, `fallen`, `melken`, `katapult`, `kochloeffel` beginnen nicht im Stand), R5-AN-68 (Speer und Diskus ohne Geschoss), A-07 (Altfassungen im Bogen).
- Die Umhangfunde 1201 bis 1215, 1287 sind unverändert zu sehen; sie sind mit „nicht umsetzen“ entschieden (siehe R6-AN-204).

## Erledigt

- R5-AN-04: Die mitgemalte Kiste in `hinsetzen` ist weg.
- extern 840: `vom_boden_aufstehen` hat die Fußlinie jetzt durchgehend auf 200.
- extern 895, 866, 1286: keine losen Bildpunkte mehr in `mit_kornsack` und `mit_energiezelle` (Käsemann, nachgezählt).
- extern 1108: `max_ente` / `watscheln` ist neu gebaut (16 verschiedene Zellen statt fünf Zeichnungen), der Schritt ist zu sehen.
- extern 1292 (`maske_ab`): Die Hand greift jetzt in Zelle 1 an die Maske. Offen bleibt, dass die Maske in Zelle 4 aus der Hand verschwindet.

## Bekannt aus dieser Runde (R6-PR-101, R6-PR-102)

- R6-PR-101 (Brille statt Maske in `lichtroehre_schwingen`, PR 149): In der Bestandsfolge `lichtroehre_heben` des Käsemanns auf main sitzt eine richtige Maske. `lichtroehre_schwingen` und `gezogen` selbst sind von PRs ersetzt und hier nicht geprüft; „auch auf main“ kann ich für diese beiden deshalb nicht bestätigen. Dasselbe Bild einer Brille statt Maske gibt es auf main in `gehen_vorn`, `wackeln` Zelle 1, `speer` Zelle 1, `katapult` Zelle 3 und `bohne` Zelle 12 (R6-AN-202, R6-AN-204).

## Die schwächsten zehn

1. `max` / `melken`: Gesicht flackert, Pose springt (R6-AN-205).
2. `max` / `teig_gesicht`: Gesicht nicht zu lesen, langer Stillstand (R6-AN-206).
3. `max_kaesemann` / `gehen_vorn`: Brille statt Maske, Umhang ein Zipfel, alte Beine (R6-AN-202).
4. `max_kaesemann` / `talk_hand`: Maske flackert bei jeder Redegeste (R6-AN-201).
5. `max` und `max_kaesemann` / `treppe_ab_walk`: Hüpfen in der Hocke (extern 822), beim Käsemann pumpt dazu der Umhang.
6. `max_pilz` / `gehen_vorn`: Seitenwechsel ohne Schritt (extern 908).
7. `max` und `max_kaesemann` / `katapult`: neun gleiche Flugbilder (extern 809), beim Käsemann Zelle 3 ohne Maske.
8. `max_kaesemann` / `heisser_sand`: Umhang als Rechteck und Rahmen, Maske auf der Wange (im Kostüm nicht zu sehen).
9. `max_kaesemann` / `zeitlupe`: Umhang als Stufen und Rahmen (im Kostüm nicht zu sehen).
10. `max_kaesemann` / `speer`, `diskus`, `bohne`: Umhang weg oder Platte (im Kostüm nicht zu sehen).

Außer Wertung, weil nie aufgerufen: `kapsel_aufstehen` und `kapsel_hinlegen` (anderer Max in alter Kapsel).

## Die besten zehn

1. `max` / `idle`: Atmen und Blinzeln, keine Naht.
2. `max` / `walk`: 16 Zellen, zwei Beine in jedem Bild, Füße fest.
3. `max` / `vom_boden_aufstehen`: neun eigene Schritte, endet im Stand.
4. `max` / `kopf_kratzen`: bleibt im Stand-Körper, Hand und Blick sauber.
5. `max` / `zeitlupe`: flüssigste Geste des Blatts.
6. `max` / `bohne`: lange Handlung, in jedem Bild lesbar.
7. `max_pilz` / `walk`: sauberer Gang mit ruhigem Hut.
8. `max_pilz` / `idle`: wie Max, Hut fest.
9. `max_kaesemann` / `kopf_kratzen`: Maske folgt dem Kopf auch im Blick zum Spieler.
10. `max_kaesemann` / `mit_drachenei`: Gegenstand und Hände sauber gemalt.

## Nicht geprüft

- Raum: acht Animationen ohne Aufnahme (Liste im Kopf), nur am Blatt bewertet.
- Alle Raumaufnahmen stammen aus dem Prüfraum, nicht aus der Szene. Nicht geprüft sind deshalb: Zeitpunkt und Ort im Spiel, Verdeckung durch andere Figuren, die Treppengänge auf einer echten Treppe, `katapult` im Flug, `hinsetzen` auf Hebel oder Sofa, `melken` an der Ziege der Schmiede, die Ente in der Einblendung.
- Gesichter im Raum (Mauszeiger liegt auf dem Kopf).
- Ob das Käsemann-Kostüm wirklich nur im Comic-Kanal getragen wird und ob es dort Treppen gibt: nur aus `welt_4.gd` gelesen, nicht gespielt.
- Warum `max_ente` im Prüfraum dunkler erscheint als das Blatt (Pulli 33,48,61 statt 92,111,125): nicht geklärt; im Spiel läuft die Ente nur als Einblendung.
- Bewegung ist an Einzelbildern und Messwerten beurteilt; die GIFs sind als Beleg gebaut, laufendes Bild konnte ich nicht ansehen.
- Die Spalte „Aufrufe im Code“ in `messwerte.md` zählt Namenstreffer, auch von anderen Figuren (zum Beispiel `gaehnen` bei Super-Siegfried, `hinsetzen` beim Zappmann, `wackeln` als Effekt in `cq_raum.gd`). Die Stellen in den Tabellen sind daraus übernommen und nur bei den Funden nachgelesen.
- Animationen, die ein offener PR ersetzt, und alle anderen Figuren.
