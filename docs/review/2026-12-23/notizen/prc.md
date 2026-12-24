# Notiz prc: Animationen aus den PRs 166 bis 172

Prüfer prc, Review 23.12.2026. Fundnummern `R6-PR-301` aufwärts. Vergleichsstand `main` f5429588.
Geprüft am fertigen Material unter `/home/user/pr-pruef/<NR>/` (Prüfblatt und `messwerte.md`), dazu eigene Vergrößerungen der verschiedenen Zellen (`werkzeuge/prc_zoom.py`). Nichts am Spiel geändert.

**Geprüfte PRs (Commit):** 166 (2f27b7e8), 167 (87ff3b59), 168 (96a0fb7d), 169 (95e91079), 170 (8155a323), 171 (430a9d2e), 172 (6601c775).

**Zahl der Animationen:** 120 Blatt-Animationen in den sieben PRs; 94 bewertet, 26 als bildgleich nur eingetragen (hyaene/lachen in PR 170 gleich PR 168; 25 in PR 172 gleich PR 162).

**Zählung der Urteile (94 bewertete):** Sprite 46 sauber, 37 brauchbar, 11 schwach. Bewegung 65 rund, 20 brauchbar, 9 schwach. Gegen main 63 besser, 11 gleich, 7 schlechter, 13 neu.

| PR | bewertet | Sprite sauber / brauchbar / schwach | Bewegung rund / brauchbar / schwach | gegen main besser / gleich / schlechter / neu |
|---|---|---|---|---|
| 166 | 10 | 2 / 7 / 1 | 3 / 7 / 0 | 10 / 0 / 0 / 0 |
| 167 | 10 | 4 / 5 / 1 | 9 / 1 / 0 | 9 / 1 / 0 / 0 |
| 168 | 17 | 5 / 10 / 2 | 12 / 3 / 2 | 13 / 3 / 1 / 0 |
| 169 | 10 | 6 / 4 / 0 | 9 / 1 / 0 | 10 / 0 / 0 / 0 |
| 170 | 25 (+1 bildgleich) | 19 / 0 / 6 | 18 / 7 / 0 | 6 / 0 / 6 / 13 |
| 171 | 6 | 3 / 2 / 1 | 5 / 0 / 1 | 5 / 1 / 0 / 0 |
| 172 | 16 (+25 bildgleich) | 7 / 9 / 0 | 9 / 1 / 6 | 10 / 6 / 0 / 0 |

**Nicht geprüft (Kurzfassung, Einzelheiten am Ende):** kein Durchspiel, also weder Szene noch Zeitpunkt im Spiel; Raum bei tourist, touristin, allen Leonidas-Animationen, pixel gehen_hinten, gezogen und gehen_vorn, schmidt, zauberbesen, pixel_ziege, zeldina, Zappmann im Sitzen; die Kür (Raumaufnahmen in `/home/user/wt/c` nachholen) ist nicht gemacht, Godot wurde nicht gestartet.

Urteile: Sprite sauber / brauchbar / schwach, Bewegung rund / brauchbar / schwach, gegen main besser / gleich / schlechter / neu. Bildnummern zählen ab 0 in der Folge der Animation.

## PR 166 (2f27b7e8), 10 Animationen

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| tourist / stirn_wischen | brauchbar | rund | besser | Figur nicht im Ausschnitt der Aufnahme (steht bei x 975, Kamera zeigt den linken Teil der Agora); nach Zahlen Skala 0,89 gegen Max 0,91 | Zehn statt drei Zellen, das Heben des Arms ist jetzt weich; Bild 5 (Zwischenbild) hat eine Hand als Knäuel mit Spirale, das Auge ist ein dunkler Fleck und an der linken Hutkrempe hängt ein loser brauner Bildpunkt; die Tafel ist in Bild 0 und 1 hell und aufgeklappt, ab Bild 2 dunkelbraun mit Zackenrand (wie auf main). |
| touristin / amphore | brauchbar | brauchbar | besser | wie tourist (x 1030, nicht im Ausschnitt); Skala 0,90 gegen Max 0,92 | Amphore und Fächer tauschen die Hände (Bild 0: Amphore im linken Bildarm, Fächer rechts; ab Bild 6 umgekehrt), das gab es auf main schon als harten Schnitt; die zwei neuen Zwischenbilder 4 und 5 machen daraus eine Übergabe, in Bild 5 ist der Fächer aber ein gepunkteter Klumpen und die Amphore ein Stummel. |
| touristin / faecheln_mustern | schwach | brauchbar | besser | wie tourist | Bild 25 und 26: Kopf dreht für zwei Bilder frontal und ist anders gezeichnet (runder, kleiner, in 26 Punkte am Kinn, Amphore vor dem Hals, Fächer klappt zur Hüfte); Fächer wechselt in Bild 14 in den Amphoren-Arm, in Bild 27 tauschen Amphore und Fächer die Seite, in Bild 39 zurück; die drei Teile (fächeln, Brille rücken, Amphore mustern) sind lesbar. |
| weinender_mann / weinen | brauchbar | rund | besser | in Ordnung (sitzt am Tresen, Hocker auf dem Boden, Skala 0,79 gegen Max 0,84) | 13 statt 4 Zellen, Nudeln werden in Bild 16 bis 19 sichtbar hochgezogen, Gesicht und Schale bleiben gleich; die Stäbchenhand ist in Bild 3 bis 11 ganz weg (nicht hinter der Schale zu ahnen), am Kragen kommt ab Bild 13 ein brauner Fleck dazu. |
| wonder_wilma / zeigen | brauchbar | brauchbar | besser | in Ordnung (steht hinter dem Amboss, etwa so groß wie Max) | Der Arm hebt sich jetzt in vier Stufen und der Zeigefinger ist klar; der Wechsel vom Stand (Bild 1) in die Zeigehaltung (Bild 2) bleibt ein Sprung: Figur wird höher (185 auf 194), Haar und Kopf größer, Beine auseinander, Mitte springt 21,5 Bildpunkte; hinter der linken Wade hängen in allen Zeigebildern zwei lose rosa Bildpunkte. |
| zappmann / arme_ausbreiten | sauber | rund | besser | in Ordnung (einen Kopf größer als Max, Füße auf dem Boden vor dem Sofa) | Neues Zwischenbild 3 mit gesenkten Armen, danach leichtes Atmen in der offenen Haltung; Hände mit Daumen und vier Fingern, Gesicht und Brille bleiben gleich. |
| zappmann / monitorwand | brauchbar | brauchbar | besser | in Ordnung (Daumen zeigt zur Monitorwand) | Zwei neue Zwischenbilder; in Bild 2 hängt die rechte Hand als gespreizte dünne Finger herab, in Bild 3 und 4 sind die Zähne bläulich und der Kopf etwas schmaler als im Stand. |
| zappmann / publikum | sauber | brauchbar | besser | in Ordnung | Ein neues Zwischenbild 2, sonst Halten; Hand auf der Brust und offene Hand sauber, Mund geht passend auf. |
| zauberbesen / fegen | brauchbar | brauchbar | besser | Raum nicht geprüft (keine Zuordnung) | Sieben statt drei Zellen, der Besen wiegt hin und her; das Bild mit hochgerissenen Armen (6 und 13) fällt aus der Reihe, Arme sind nur einen Bildpunkt dicke Striche. |
| zauberbesen / haarspur | brauchbar | brauchbar | besser | Raum nicht geprüft (keine Zuordnung) | Kippen nach links jetzt mit zwei Stufen; in Bild 1 und 4 liegt links unten ein loser roter Bildpunkt abseits der Haare. |

## PR 167 (87ff3b59), 10 Animationen

Alle zehn sind von wenigen Zellen auf 11 bis 28 Zellen neu gezeichnet. Das ist der stärkste PR der Liste: Bewegungen durchweg weich, Figuren bleiben sich gleich.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| schwan / fauchen | sauber | rund | besser | in Ordnung (schwimmt neben dem Steg, Flügel ragen nicht aus dem Bild) | 28 Zellen: Hals streckt sich, Flügel gehen in Stufen auf und wieder zu, Schnabel offen in Bild 10 bis 21; keine Löcher, Kontur und Weiß wie im Stand. |
| sitcom_vater / aufspringen | sauber | rund | besser | in Ordnung (Schatten bleibt am Boden, Sprung etwa 30 Bildpunkte) | Hocke, Absprung, Landung mit Nachfedern; Huhn, Weste und Gesicht bleiben in allen geprüften Bildern gleich. |
| sitcom_vater / arme_hoch | schwach | brauchbar | gleich | in Ordnung (Größe); Huhn siehe Befund | Das Huhn wird in Bild 4 und 5 nach vorn gestoßen und ist in Bild 6 ersatzlos weg (auf main flog es nach oben aus dem Bild, eine Feder blieb); in Bild 5 ist es zu einem Klumpen ohne Beine verformt; in Bild 7 bis 10 sind die Arme überlang (Höhe 219 statt 195 Bildpunkte) mit spitzen Krallenfingern, erst Bild 13 hat fünf klare Finger; in Bild 6 verdeckt der Arm das halbe Gesicht. |
| sobek_land / kriechen | sauber | rund | besser | in Ordnung (Aufnahmeort hinter dem Fährmann am Wasser, Fußlinie 65 bis 67) | 18 Zellen zu 60 ms, Beine greifen sauber durch, Hut und Lid bleiben; kein Rutschen in der Zelle (Mitte-Sprung 1). |
| steinmetz / meisseln | brauchbar | rund | besser | in Ordnung (Meißel sitzt am Steinblock); Figur im Raum deutlich dunkler und röter als auf dem Blatt, das gilt dort auch für den Fährmann und kommt nicht aus diesem PR | Ausholen, Vorbeugen, Schlag, Aufrichten; Hammer und Meißel behalten Form und Hand; in Bild 13 bis 15 (Zurückschwingen) verschmelzen Kopftuch, Arm und Hammer zu einem Klumpen, das Gesicht ist weg; der Hammer endet rund fünf Bildpunkte über dem Meißel. |
| troedel_experte / schaetzen | sauber | rund | besser | Größe in Ordnung; in der Aufnahme steht Max vor ihm (Aufnahmeort) | 27 Zellen: Lupe vom Auge nehmen, vorbeugen, prüfen, aufrichten; Lupe, Hand und Gesicht in allen geprüften Bildern klar. |
| wonder_wilma / seil_werfen | brauchbar | rund | besser | in Ordnung (Seil vor Fassade und Straße sichtbar, Zelle 341 Bildpunkte breit, nichts abgeschnitten) | Körper bleibt anders als bei zeigen in den Maßen des Stands; das geworfene Seil ist ein ein Bildpunkt dünner heller Strich ohne Kontur und in Bild 6 und 9 stellenweise unterbrochen, die Rolle an der Hüfte bleibt dabei unverändert voll; in Bild 9 verdeckt der Arm das Gesicht. |
| zappmann / halb_aufstehen | brauchbar | rund | besser | Sitz nicht prüfbar (Aufnahme spielt die Sitzhaltung frei stehend neben dem Sofa) | 23 Zellen: vorrutschen, halb hochstemmen, zurücksinken; in Bild 6 ist die Zeigehand ein Knäuel mit hellen Punkten, in Bild 3 und 6 lose weiße Bildpunkte am Halfter; Gesicht und Jacke bleiben. |
| zappmann / gesicht_haende | brauchbar | rund | besser | wie halb_aufstehen | Vorbeugen jetzt in Stufen statt als Schnitt; in den Zwischenbildern 6 bis 10 haben die Hände braune Flecken, die es im Stand nicht gibt, und die Brille zeigt in Bild 8 nur ein dunkles Glas; Endhaltung (12 bis 14) sauber. |
| zeldina / stab_fangen | brauchbar | rund | besser | nicht beurteilbar: Aufnahme auf dem Dachboden, dort von Opa verdeckt; der Aufruf steht im Thronsaal (`room_thronsaal.gd:132`) | Arm hebt sich weich, Hand öffnet sich (Bild 8 bis 11, vier spitze Finger), der Stab ist ab Bild 12 ohne Anflug in der Hand (wie auf main); ab Bild 14 dreht der Kopf ins Halbprofil und der Ausschnitt des Kleids ist heller als im Stand; in Bild 2 hängt ein Handrest unten an der Hüfte. |

## PR 168 (96a0fb7d), 17 Animationen

Stand der drei bekannten Rückmeldungen: **Kalles Finger** ist behoben (Zelle 139 auf 153 breit, Finger endet bei 150). **Leonidas' linker Schuh** ist im Stand, im Reden und in `ruhe_gemalt` behoben (keine Löcher mehr, rechte Sohle vollständig), in den Gesten aber nicht angeglichen (R6-PR-304). **Kommissar, Buch-Hand und Zigarre:** in `umsehen` behoben, in `abfuehren` weiter da (R6-PR-303).

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| goblin_2 / gaehnen | brauchbar | brauchbar | gleich | in Ordnung (klein neben den anderen Goblins, Skala 0,86) | Neun statt vier Zellen, der Krug geht mit beiden Händen über den Kopf; ab Bild 8 ist der Kopf zwischen den Armen eingeklemmt und die Stirn hinter dem Krug, die Silhouette war auf main (Arme im V) klarer; in allen Gähn-Bildern fehlen die untersten drei Zeilen der Schuhe (Fuß 143 statt 146), die Figur zuckt beim Wechsel aus dem Stand um drei Bildpunkte. |
| hermes / tasche | sauber | rund | besser | Größe in Ordnung; Aufnahme stellt ihn vor den Fährmann (Aufnahmeort) | 15 statt 3 Zellen: aus dem Lauf anhalten, in die Tasche greifen, kramen, weiter; Tasche, Rollen, Flügelhelm und Hand bleiben klar. |
| hermes / reden_pose_ein | schwach | schwach | schlechter | Figur ist in der Raumaufnahme für die Dauer der Animation unsichtbar | Alle sechs Bilder sind leer: Die Zellen 23 bis 25 des Blatts sind im PR geleert, `reden_pose_ein` zeigt weiter auf `von: 23`; „KEINE Aufrufe“ in den Messwerten stimmt nicht, `cq_figur.gd:1066` spielt `<Redebewegung>_ein` selbst ab (R6-PR-302). |
| hyaene / lachen (auch PR 170, bildgleich) | sauber | rund | besser | in Ordnung (am Wasserloch, liegt beim Wälzen auf dem Boden auf) | 21 statt 5 Zellen: lacht im Sitzen, kippt nach vorn, wälzt sich, steht auf, setzt sich; Flecken und Gesicht bleiben; Bild 25 (Abrollen) ist als einzelnes Bild schwer zu lesen. |
| kalle / jubel | sauber | rund | besser | Größe in Ordnung; Aufnahme schneidet ihn am rechten Bildrand an (Kamera) | Funkgerät abstellen, aufrichten, Fäuste hoch, wieder aufnehmen; Hände, Streifenpulli, Weste und Gerät bleiben in allen 13 Zellen gleich; in Bild 10 dreht er in einem Schritt von der Seite nach vorn. |
| kalle / tabelle | brauchbar | rund | besser | wie jubel | Sauber gezeichnet; das Blatt Papier liegt in Bild 7 plötzlich auf dem Boden (vorher nichts da), wird aufgehoben, gelesen, wieder hingelegt und ist danach weg; seine Spitze berührt in Bild 7 und 8 den rechten Zellenrand. |
| kalle / zeigen | sauber | rund | besser | wie jubel | Arm hebt sich in vier Stufen, Zeigefinger ganz im Bild (behoben); in Bild 2 ist die Hand kurz eine Klaue. |
| klon / hausschuh | sauber | rund | besser | Größe in Ordnung (Skala 0,71 gegen Max 0,77); Aufnahme stellt ihn hinter Max | Bein hebt sich in fünf Stufen, Hand geht aufs Knie, Tasse bleibt ruhig in der Hand; Pantoffel und Anzug wie im Stand. |
| kommissar / umsehen | brauchbar | rund | besser | in Ordnung (vor dem Busch, Füße am Boden) | Echte Drehung über den Rücken zur anderen Schulter in zehn Zellen; Zigarre und Buch bleiben, wo sie sind (behoben); in Bild 2 ist die Hand mit dem erhobenen Finger verwaschen, in Bild 8 bis 10 hat er einen deutlichen Schnurrbart, den der Stand nicht hat. |
| kommissar / abfuehren | schwach | rund | besser | in Ordnung | Bewegung jetzt 13 Zellen statt 2; aber ab Bild 3 ist das Buch nicht mehr dunkel in der vorderen Hand, sondern ein großer beiger Block unter dem hinteren Arm, die Zigarre wird von dick und braun mit Glut zu einem dünnen dunklen Strich, das Gesicht bekommt einen Schnurrbart; die Greifhand hat spitze Krallenfinger und berührt in Bild 5 den Zellenrand. |
| leonidas / idle | brauchbar | rund | besser | nicht geprüft: Leonidas ist in keiner der sieben Aufnahmen im Bild (leeres Stadion) | Nur die Schuhe sind geändert (Ausschnitt 66,211 bis 146,219): linker Schuh ohne grüne Löcher, rechte Sohle geschlossen; an der Hosenkontur bleiben 21 magentafarbene Bildpunkte. |
| leonidas / ruhe_gemalt | brauchbar | rund | besser | nicht geprüft | Bildvergleich: dieselbe Schuhkorrektur wie idle, sonst gleich; Prüfblatt nicht eigens angesehen; kein Aufruf im Code. |
| leonidas / talk | brauchbar | rund | besser | nicht geprüft | Dieselbe Schuhkorrektur in allen 20 Bildern, Mund und Körper unverändert. |
| leonidas / talk_alt | brauchbar | rund | besser | nicht geprüft | Bildvergleich: dieselbe Schuhkorrektur, sonst gleich; Prüfblatt nicht eigens angesehen; kein Aufruf im Code. |
| leonidas / bruellen | brauchbar | brauchbar | gleich | nicht geprüft | Nur die fünf Stand-Bilder am Anfang und Ende haben die neuen Schuhe; die 43 Gestenbilder sind unverändert, dort sind Füße und Gesicht dunkler gezeichnet als im Stand, und die vier Haltungen (Fäuste, Pfeife, Stopp, Zeigen) wechseln hart. |
| leonidas / dehnen | brauchbar | brauchbar | besser | nicht geprüft | Acht statt drei Zellen, Ausfallschritt mit zwei Zwischenstufen hin und zurück, danach 1,2 s fast starr; Hautton in den Schrittbildern dunkler als im Stand. |
| leonidas / pfeife_drehen (andere Fassung in PR 158) | brauchbar | schwach | gleich | nicht geprüft | Unverändert drei Zellen: ein Griff-Bild, dann 16 Bilder Standbild mit der Pfeife vor dem Mund, gedreht wird nichts; PR 158 hat dieselbe Geste mit elf Zellen (Arm hebt sich, greift die Pfeife am Band, zieht sie hoch) und ist klar besser, hat aber die Schuhkorrektur nicht. |

## PR 169 (95e91079), 10 Animationen

Durchweg neu gezeichnete Folgen mit 12 bis 26 Zellen, kein Urteil „schwach“.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| pixel / aufstehen | sauber | rund | besser | in Ordnung (Rauschen, liegt und steht auf dem Boden, Skala 0,94) | Sitzen, ablegen, Katzenbuckel mit Gähnen, aufstehen in 23 Zellen; Streifen, Halsband und Schwanzspitze bleiben. |
| pixel / gehen_hinten | brauchbar | rund | besser | nicht geprüft: Pixel ist in der Aufnahme (Dachboden) nicht im Ausschnitt | 15 Zellen zu 37 ms, Schwanz pendelt, Körper wiegt; von hinten sind nur zwei kurze Beinstummel zu sehen und fast keine Streifen, die Figur ist 46 bis 49 hoch gegen 60 im Stand. |
| pixel / gezogen | brauchbar | rund | besser | nicht geprüft: wie gehen_hinten | Erschrecken, ducken, dann gestreckt nach rechts gezogen; große orange Augen wie auf main; ab Bild 8 fehlen der weiße Brustfleck und der Anhänger am Halsband. |
| pixel / niesen | sauber | rund | besser | in Ordnung (Dorfplatz, klein, Skala 0,59) | Kopf zurück, Niesen mit offenem Maul in Bild 12, Schwanz schlägt hoch und legt sich wieder; keine Sprünge. |
| pixel_ziege / gehen | sauber | brauchbar | besser | Raum nicht geprüft (keine Aufnahme) | 14 statt 8 Zellen; Fell, Hörnchen und Halsband bleiben; der Körper steht fast still (Mitte-Sprung 1, kein Auf und Ab), nur die kurzen Beine trippeln. |
| rebellin / essen | sauber | rund | besser | in Ordnung (vor den Kisten, Füße am Boden) | Nudeln werden mit den Stäbchen aus der Schachtel gezogen und zum Mund geführt, 21 Zellen ohne Sprung; Hände, Schachtel, Brille und Jackenaufnäher bleiben. |
| schmidt / hausschuh | sauber | rund | besser | nicht geprüft: Schmidt steht bei x 1090 außerhalb des Ausschnitts | 22 Zellen, Bein hebt sich, Fuß wippt mit dem Pantoffel, setzt ab; die Mappe hat oben einen verwaschenen Rand ohne Kontur, das ist schon im Stand auf main so. |
| schmidt / kopierer | brauchbar | rund | besser | nicht geprüft: wie hausschuh | Arm hebt sich in Stufen zum Zeigen und senkt sich; im letzten Zwischenbild (22) hängt rechts neben der Mappe ein gelblicher Handrest. |
| schmiede_ziege / drehen | sauber | rund | besser | in Ordnung (Schmiede, etwa hüfthoch neben Max) | Dreht jetzt über die Vorderansicht statt als Schnitt, Schwert bleibt im Maul und wird von vorn richtig verkürzt; Glocke und Hufe bleiben. |
| schreiber / strecken_gaehnen | brauchbar | rund | besser | in Ordnung (sitzt am Boden; im Raum durch das Raumlicht dunkler als auf dem Blatt) | Hände heben, strecken, gähnen in 12 Zellen; in Bild 7 und 8 liegt der Unterarm quer über dem Gesicht, Auge und Nase sind weg. |


## PR 170 (8155a323), 26 Animationen

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| hyaene / lachen | bildgleich mit PR 168 | | | | dort bewertet (sauber, rund, besser) |
| hyaene / lachen_sitzt | sauber | rund | neu | Savanne, Größe passt | 88 Bilder aus 8 Zellen, alle Zellen stammen aus `lachen` (Bytevergleich); Blatt nicht eigens angesehen |
| hyaene / lachen_umfallen | sauber | rund | neu | Savanne, Größe passt | Zellen aus `lachen`; Blatt nicht eigens angesehen |
| hyaene / lachen_liegt | sauber | brauchbar | neu | Savanne, Größe passt | Schleife aus nur 2 Zellen (0,32 s), wirkt bei längerem Liegen mechanisch; Blatt nicht eigens angesehen |
| hyaene / lachen_auf | sauber | rund | neu | Savanne, Größe passt | rückwärts gespieltes Umfallen, liest sich als Aufstehen |
| loewe / krone_aufstehen | sauber | rund | neu | Savanne, Skala 0,69, steht etwa so hoch wie Max | Gewicht verlagert sich sichtbar, Pfoten bleiben am Boden |
| loewe / krone_steht | sauber | rund | neu | wie oben | ein Standbild, passt zum Ende von krone_aufstehen |
| loewe / bruellen | sauber | rund | neu | wie oben | Maul öffnet weit, Mähne geht mit, 6 Zellen |
| loewe / krone_drehen | sauber | rund | neu | wie oben | Drehung über Zwischenansicht, kein Spiegelsprung |
| loewe / krone_gehen | sauber | rund | neu | wie oben | vier Beine klar getrennt, Krone im Maul bleibt ruhig |
| loewe / krone_wenden | sauber | rund | neu | wie oben | Krone bleibt beim Wenden im Maul |
| loewe / krone_nehmen | sauber | rund | neu | wie oben | Krone liegt im Sprite am Boden und wird mit dem Maul gegriffen, gut lesbar |
| loewe / krone_sprung | sauber | rund | neu | wie oben | in der Zelle ein Aufbäumen, Füße bleiben am Boden; ob er im Spiel auf dem Felsen landet, hängt an der Verschiebung in `welt_4.gd:2003` (nicht geprüft) |
| loewe / krone_aufsetzen | sauber | rund | neu | wie oben | Pfote setzt die Krone auf; Kronenspitze berührt den oberen Zellenrand (kosmetisch); danach harter Wechsel auf loewe_krone, siehe R6-PR-305 |
| loewe_krone / idle | sauber | rund | besser | Savanne, Größe passt | nur die Krone umgefärbt (grau auf gold), sonst gleich main; Stil weicht vom neuen Löwen ab, siehe R6-PR-305 |
| loewe_krone / talk | sauber | rund | besser | Savanne, Größe passt | nur Kronenbereich geändert (Bildvergleich), Blatt nicht eigens angesehen |
| max / barfuss | sauber | rund | besser | Nil-Delta, Skala 0,93, passt | 16 statt 8 Zellen, Zehen und Fersen lesbar, Figur bleibt schlank wie im Stand |
| max / aufheben | **schwach** | brauchbar | **schlechter** | Dachboden, Skala 0,94 | Pulli aufgebläht (Rumpf 62 statt 49 Bildpunkte breit), Sackärmel schon in Bild 0, Hände braune Stummel ohne Finger; R6-PR-306 |
| max / schulterzucken | **schwach** | brauchbar | **schlechter** | Nil-Delta, Skala 0,93 | Bild 0 und 1: Rumpf als runder Ballon (63 gegen 49 breit), Arme verschwinden im Pulli; R6-PR-306 |
| max / zeigen | **schwach** | brauchbar | **schlechter** | Unterstadt-Straße, Skala 0,90 | Arm ein dicker Schlauch, Hand ein Stummel mit Spitze, main hatte dünnen Arm mit klarem Finger; R6-PR-306 |
| max / hexenschuss_gehen | sauber | rund | besser | Unterstadt-Straße, Skala 0,90, passt | 16 Zellen, Hand im Rücken, gebeugter Gang ohne Rutschen |
| max_kaesemann / barfuss | sauber | rund | besser | nicht eigens angesehen (gleiche Zelle und Skala wie max) | wie max, weißer Umhang folgt sauber |
| max_kaesemann / aufheben | **schwach** | brauchbar | **schlechter** | nicht eigens angesehen | gleiche Aufblähung und Stummelhände wie max; R6-PR-306 |
| max_kaesemann / schulterzucken | **schwach** | brauchbar | **schlechter** | nicht eigens angesehen | gleicher Ballonrumpf in Bild 0 und 1; R6-PR-306 |
| max_kaesemann / zeigen | **schwach** | brauchbar | **schlechter** | nicht eigens angesehen | gleicher Schlaucharm; R6-PR-306 |
| max_kaesemann / hexenschuss_gehen | sauber | rund | besser | nicht eigens angesehen | wie max |

## PR 171 (430a9d2e), 6 Animationen

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| max / tasche | brauchbar | rund | besser | Nil-Delta, Skala 0,93, passt | 12 statt 3 Zellen: Hände gehen in die Bauchtasche, kramen, eine Hand kommt offen heraus; in Bild 2 und 3 sind beide Hände groß und klobig, der Pulli wird beim Kramen etwas breiter (noch glaubhaft). |
| max / landung | sauber | rund (ein Bild) | besser | Nil-Delta, passt (der zweite Kater in der Aufnahme ist ein Aufnahmefehler, im Spiel ist Pixel dort unsichtbar, `welt_2.gd:727`) | Jeans jetzt blau wie im Stand, Kater mit rotem Halsband; Fassung in PR 149 fast gleich (83 Bildpunkte Unterschied), gleichwertig. |
| max / aufrappeln | **schwach** | **schwach** | gleich | Nil-Delta, Größe passt | Gegenüber main nur 15 Bildpunkte geändert: weiter 2 Zellen und die alte dunkle Hose, während landung und sneaker davor und der Stand danach blaue Jeans zeigen; Fassung in PR 149 (9 Zellen, blaue Jeans, beginnt im Landebild) ist klar besser, weitere Fassung in PR 160 (nicht angesehen); R6-PR-307. |
| max / sneaker | sauber | rund | besser | Nil-Delta, passt | 35 statt 5 Zellen: greift zum Schuh, zieht mit verzerrtem Gesicht, Socke sichtbar, Sand rieselt und häuft sich, Schuh wieder an, Hände abklopfen, zurück ins Sitzbild; einziger schneller Sprung von Bild 22 auf 23 (Schuh von Brusthöhe an den Fuß); klar besser als PR 149 (5 Zellen). |
| max / wenden | brauchbar | rund | besser | Dachboden, Skala 0,94, passt | 11 statt 5 Zellen über die Vorderansicht, Gesicht und Füße drehen mit; in Bild 7 und 8 hängt der hintere Ärmel als breiter Sack mit Stummelhand. |
| max_kaesemann / werfen | sauber | rund | besser | Unterstadt-Straße, Skala 0,90, passt | 19 statt 4 Zellen: holt das grüne Stück aus der Tasche, holt aus, wirft, Umhang weht nach, Finger lesbar; das Wurfstück fliegt in Bild 11 bis 13 noch in der Zelle mit (ob im Spiel zusätzlich ein eigenes Objekt fliegt, nicht geprüft). |

## PR 172 (6601c775), 41 Animationen (16 eigene Fassungen bewertet, 25 bildgleich mit PR 162)

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| moderwort / zaubern | sauber | rund | besser | Thronsaal, Skala 0,88, passt (deutlich größer als Max, wie bisher) | 14 statt 4 Zellen: Stab hebt sich in Stufen über den Kopf und schnellt nach vorn, Stern an der Spitze, Hand mit Tuch bleibt ruhig. |
| oma / arme_verschraenken | sauber | rund | besser | Treppenhaus, Skala 0,91, passt (durch Raumlicht dunkler) | 6 statt 2 Zellen, Arme greifen übereinander, Blick wird streng, Hände in der Endpose lesbar. |
| oma / kuchen_schneiden | sauber | brauchbar | besser | Treppenhaus, passt | 10 statt 2 Zellen, Messer und flache Hand klar; das Messer ist von Bild 0 auf 2 ohne Griff in die Tasche plötzlich da, und sie schneidet in die Luft (weder im Sprite noch in der Aufnahme ein Kuchen; ob die Szene einen zeigt, nicht geprüft). |
| oma / zeigefinger | sauber | rund | besser | Treppenhaus, passt | 12 statt 2 Zellen: Finger erst nach vorn, dann erhoben, Brauen und Mund gehen mit, Finger in jedem Bild klar. |
| opa / batterie_einlegen | brauchbar | **schwach** | gleich | nicht eigens angesehen (Dachboden, gleiche Stelle wie klein) | Weiter 2 Zellen; die Gestenzelle zeigt den alten Opa (rote Brille, Tasche ohne Werkzeug), der Stand davor und danach den neuen; bessere Fassung in PR 162 (4 Zellen), weitere in PR 150; R6-PR-308. |
| opa / dirigieren | brauchbar | **schwach** | gleich | nicht eigens angesehen | wie batterie_einlegen; PR 162 hat 8 Zellen, weitere Fassung in PR 150; R6-PR-308. |
| opa / ei_einsetzen | brauchbar | **schwach** | gleich | nicht eigens angesehen | wie batterie_einlegen; PR 162 hat 6 Zellen, weitere Fassung in PR 150; R6-PR-308. |
| opa / fernbedienung_zielen | brauchbar | rund | besser | Dachboden, Skala 0,96, passt (etwa so groß wie Max) | 13 statt 2 Zellen: greift in die Jackentasche, holt die Fernbedienung heraus, zielt, grinst; in Bild 3 bis 8 dreht der Kopf ins Dreiviertelprofil, die Brille ist dort zwei große Messingringe und im Profil nur ein Band (sichtbarer Wechsel); Fassungen in PR 150 und 162 haben nur 2 Zellen. |
| opa / klein | brauchbar | rund | besser | Dachboden, Skala 0,95, passt | 9 statt 2 Zellen: sackt zusammen, ringt die Hände, besorgtes Gesicht; in Bild 5 bis 11 fehlt das Werkzeug in den Jackentaschen, das der Stand zeigt; Fassungen in PR 150 und 162 haben nur 2 Zellen. |
| opa / mehl_lachen | brauchbar | **schwach** | gleich | nicht eigens angesehen | wie batterie_einlegen; PR 162 hat 6 Zellen, weitere Fassung in PR 150; R6-PR-308. |
| opa / zettel_reichen | brauchbar | **schwach** | gleich | nicht eigens angesehen | wie batterie_einlegen; PR 162 hat 6 Zellen, weitere Fassung in PR 150; R6-PR-308. |
| opa / zuendkapsel_hoch | brauchbar | **schwach** | gleich | nicht eigens angesehen | wie batterie_einlegen; PR 162 hat 5 Zellen, weitere Fassung in PR 150; R6-PR-308. |
| orakel_oma / kehren | sauber | rund | besser | Orakel-Küche, Skala 0,87, passt (neben Herd und Max) | 37 statt 5 Zellen: bückt sich, fegt die Scherben mit dem Handfeger auf die Schaufel, richtet sich auf, Schaufel und Feger baumeln; wie auf main verschwindet das Blech aus dem Stand von Bild 0 auf 2 ohne Übergang. |
| pixel / fauchen | sauber | rund | besser | Dorfplatz, Skala 0,59, passt | 18 statt 5 Zellen: steht aus dem Sitzen auf, Buckel, Schwanz gesträubt, Ohren an, Maul offen. |
| pixel / gehen_vorn | brauchbar | rund | besser | nicht geprüft: Kater in der Aufnahme (Dachboden) nicht im Ausschnitt | 14 statt 8 Zellen, Schwanz pendelt, Pfoten wechseln sauber; das Halsband ist fast nur dunkel, rote Bildpunkte flackern zwischen 0 und 8 je Bild (im Stand 32, auf main gleichmäßig 4). |
| pixel / springen | sauber | rund | besser | Nil-Delta, Skala 0,93, passt (Schatten bleibt am Boden) | 19 statt 7 Zellen: ducken, abdrücken, gestreckter Flug, Landung auf den Vorderpfoten, Ende im Stand. |
| aegypter / schulterzucken | bildgleich mit PR 162 | | | | nicht angesehen |
| oma / idle, reden_pose, ruhe_gemalt, talk, walk (5) | bildgleich mit PR 162 | | | | nicht angesehen |
| opa / erklaeren, idle, kopf_kratzen, panik, reden_pose, ruhe_gemalt, suchen, talk, talk_alt, walk, walk_alt (11) | bildgleich mit PR 162 | | | | nicht angesehen |
| pixel / drehbuch_stibitzen, hebel, hoodie_ziehen, kriechen, ohrfeige (5) | bildgleich mit PR 162 | | | | nicht angesehen |
| wonder_wilma / joggen | bildgleich mit PR 162 | | | | nicht angesehen |
| xxl_ziege / gehen | bildgleich mit PR 162 | | | | nicht angesehen |
| zappmann / hinsetzen | bildgleich mit PR 162 | | | | nicht angesehen |

## Funde

Belege liegen in `docs/review/2026-12-23/belege/prc/` (GIF: main links, PR rechts, Spieltempo), Prüfblätter in `/home/user/pr-pruef/<NR>/`. Zeilenangaben der Aufrufe stammen aus `messwerte.md` (Pfad relativ zu `game/`), soweit nicht anders vermerkt.

### R6-PR-301 Touristin: Gegenstände wechseln die Hand, Kopf für zwei Bilder anders gezeichnet
- Priorität: wichtig. Kategorie: Sprite (Gegenstände, Gesicht).
- Fundstelle: PR 166, Blatt touristin, `faecheln_mustern` (Bild 14, 25 bis 27, 39) und `amphore` (Bild 4 bis 6); Agora; `skripte/gesten_welt_2.gd:50`, `:285`.
- Beleg: `touristin__faecheln_mustern_pr166.gif`, `touristin__faecheln_mustern_pr166_blatt.png`.
- Vorschlag: Amphore und Fächer je einer Hand fest zuweisen und die Bilder 25 und 26 aus dem Profilkopf ableiten; dieselbe Art Fehler wie die bekannte Rückmeldung zum Kommissar.

### R6-PR-302 Hermes: `reden_pose_ein` zeigt auf geleerte Zellen
- Priorität: wichtig. Kategorie: Einbau (Blatt und Daten passen nicht zusammen).
- Fundstelle: PR 168, Blatt hermes, Zellen 23 bis 25 leer, `game/daten/figuren/hermes.json` `reden_pose_ein` mit `von: 23`; gespielt von `skripte/objekte/cq_figur.gd:1066` vor `reden_pose` bei `skripte/gesten_welt_2.gd:121`, `:123`, `:125`. Hermes wäre dort 0,72 s unsichtbar. Im Spiel nicht gesehen (nur gelesen), die Raumaufnahme zeigt ihn unsichtbar.
- Beleg: `hermes__reden_pose_ein_pr168.gif`, `hermes__reden_pose_ein_pr168_blatt.png`.
- Vorschlag: Blatt und Daten neu erzeugen, sodass `reden_pose_ein` wieder gefüllte Zellen hat oder entfällt (Datei nicht von Hand ändern).

### R6-PR-303 Kommissar `abfuehren`: Buch, Zigarre und Gesicht wechseln weiter
- Priorität: wichtig (bekannte Rückmeldung, hier nicht behoben). Kategorie: Sprite (Gegenstände, Gesicht, Hand).
- Fundstelle: PR 168, Blatt kommissar, `abfuehren` ab Bild 3 (Buch als beiger Block unter dem hinteren Arm, Zigarre dünner Strich, Schnurrbart, Krallenfinger; Bild 5 berührt den Zellenrand); `skripte/gesten_welt_4.gd:64`. In `umsehen` ist der Fehler behoben.
- Beleg: `kommissar__abfuehren_pr168.gif`, `kommissar__abfuehren_pr168_blatt.png`.
- Vorschlag: die Zellen ab Bild 3 mit Buch, Zigarre und Gesicht aus dem Stand neu erzeugen.

### R6-PR-304 Leonidas: Gesten nicht an den korrigierten Stand angeglichen, `pfeife_drehen` ohne Bewegung
- Priorität: wichtig für `pfeife_drehen` (Zusammenführung mit PR 158), sonst kosmetisch. Kategorie: Sprite (Füße, Hautton), Bewegung.
- Fundstelle: PR 168, Blatt leonidas; `pfeife_drehen` (3 Zellen, 16 Bilder Standbild; `skripte/gesten_welt_2.gd:132`, `:134`, `:136`, `:232`), `bruellen` (43 Gestenbilder mit dunkleren Füßen und Gesicht; `skripte/gesten_welt_2.gd:131`, `:133`, `:135`, `:137`), `dehnen`. Raum nicht geprüft.
- Beleg: `leonidas__pfeife_drehen_pr168.gif`, `leonidas__pfeife_drehen_pr168_blatt.png`, `leonidas__pfeife_drehen_pr158_zum_vergleich.gif`.
- Vorschlag: beim Zusammenführen `pfeife_drehen` aus PR 158 (11 Zellen, klar besser) nehmen und die Schuhkorrektur aus PR 168 darauf anwenden; Gestenbilder im Hautton an den Stand angleichen.

### R6-PR-305 Löwe: harter Stilwechsel am Ende von `krone_aufsetzen`
- Priorität: wichtig. Im Spiel nicht gesehen, nur Bilder verglichen und Code gelesen. Kategorie: Sprite (Farben, Gesicht), Übergang.
- Fundstelle: PR 170, Blatt loewe `krone_aufsetzen` (letztes Bild) gegen Blatt loewe_krone `idle`; Savanne; `skripte/welt_4.gd:1979` bis `:1987` (nach der Geste sofort `_variante("Loewe","loewe_krone")`). Neuer Löwe: rötlichbraune Mähne, flächig, Schmunzeln; loewe_krone: blassere schraffierte Mähne, neutrales Gesicht, Krone an anderer Stelle.
- Beleg: `loewe__krone_aufsetzen_ende_gegen_loewe_krone_pr170.png`.
- Vorschlag: loewe_krone (idle, talk) aus dem neuen Löwen neu ableiten oder das letzte Bild der Geste als Stand der Variante verwenden.

### R6-PR-306 Max: `aufheben`, `schulterzucken` und `zeigen` blähen die Figur auf (Sammelfund, 6 Animationen)
- Priorität: wichtig (Hauptfigur, `aufheben` läuft bei jedem Aufheben). Kategorie: Sprite (Proportionen, Hände).
- Fundstelle: PR 170, Blätter max und max_kaesemann. Rumpfbreite im ersten Bild 62 (`aufheben`), 63 (`schulterzucken`), 54 (`zeigen`) gegen 49 im Stand; Fläche 5612, 6057, 5636 gegen 4918 Bildpunkte; „Anfang zu Ruhe" 1496, 1473, 718 Bildpunkte, auf main je 0. Hände sind Stummel ohne Finger, der Zeigearm ein dicker Schlauch (Fläche 6851 gegen 5413 auf main). Aufrufe: `skripte/spiel.gd:1216`, `:1238` (aufheben), `skripte/spiel.gd:774`, `skripte/gesten_welt_4.gd:53` (schulterzucken), `skripte/spiel.gd:725`, `skripte/gesten_welt_4.gd:45` (zeigen) und weitere.
- Beleg: `max__aufheben_pr170.gif`, `max__schulterzucken_pr170.gif`, `max__zeigen_pr170.gif` mit je `_blatt.png`, `max_kaesemann__fuenf_animationen_pr170.png`.
- Vorschlag: diese drei Gesten nicht übernehmen (main behalten) oder aus dem Stand-Sprite mit dem Teile-Rig neu bauen; `barfuss` und `hexenschuss_gehen` aus demselben PR sind sauber und können bleiben.

### R6-PR-307 Max `aufrappeln` in PR 171: alte dunkle Hose zwischen blauen Jeans, nur 2 Zellen
- Priorität: wichtig. Kategorie: Sprite (Farben), Bewegung, Zusammenführung.
- Fundstelle: PR 171, Blatt max, `aufrappeln`; Nil-Delta; `skripte/welt_2.gd:748`. Davor laufen `landung` (`:725`) und `sneaker` (`:737`), beide in PR 171 mit blauen Jeans; `aufrappeln` beginnt wieder im alten Sitzbild mit dunkler Hose und anderem Kater, danach Stand mit blauen Jeans.
- Beleg: `max__aufrappeln_pr171_gegen_pr149.png`, `max__aufrappeln_pr171.gif`.
- Vorschlag: `aufrappeln` aus PR 149 nehmen (9 Zellen, blaue Jeans, beginnt im Landebild), `sneaker` aus PR 171 (35 Zellen, klar besser als PR 149), `landung` aus einem der beiden (fast gleich); PR 160 hat eine dritte Fassung von `aufrappeln` (nicht angesehen).

### R6-PR-308 Opa in PR 172: sechs Gesten bleiben Zwei-Zellen-Schnitt im alten Aussehen (Sammelfund)
- Priorität: wichtig (Zusammenführung mit PR 162). Kategorie: Bewegung, Sprite (Gesicht, Jacke).
- Fundstelle: PR 172, Blatt opa: `batterie_einlegen`, `dirigieren`, `ei_einsetzen`, `mehl_lachen`, `zettel_reichen`, `zuendkapsel_hoch`; Dachboden; `skripte/gesten_finale.gd:10`, `:11`, `:12`, `:43`, `:44`, `:46`, `skripte/gesten_einsatz.gd:63`. Die Gestenzelle zeigt die rote Brille und Taschen ohne Werkzeug, der neue Stand ein dunkles Band und Werkzeug in den Taschen. PR 162 hat alle sechs neu mit 4 bis 8 Zellen.
- Beleg: `opa__sechs_gesten_pr172_main_gegen_pr.png`, je Geste `opa__<animation>_pr172.gif` und `_blatt.png`.
- Vorschlag: beim Zusammenführen die sechs Gesten aus PR 162 nehmen, `fernbedienung_zielen` und `klein` aus PR 172 (dort 13 und 9 Zellen, in PR 150 und 162 nur 2).

### R6-PR-309 Sitcom-Vater `arme_hoch`: Huhn verschwindet, Arme überlang
- Priorität: wichtig. Kategorie: Sprite (Gegenstand, Hände, Proportionen).
- Fundstelle: PR 167, Blatt sitcom_vater, `arme_hoch` Bild 4 bis 10; `skripte/gesten_welt_4.gd:54`, `skripte/welt_4.gd:857`, `:862`. Ob im Spiel ein eigenes Objekt weiterfliegt, nicht geprüft.
- Beleg: `sitcom_vater__arme_hoch_pr167.gif`, `sitcom_vater__arme_hoch_pr167_blatt.png`.
- Vorschlag: Huhn wie auf main nach oben aus dem Bild fliegen lassen, Arme auf die Länge des Stands kürzen, Finger wie in Bild 13.

### R6-PR-310 Lose Bildpunkte und Handreste (Sammelfund)
- Priorität: kosmetisch. Kategorie: Sprite (Kontur, Reste).
- Fundstelle: PR 166 tourist/stirn_wischen Bild 5 (Hutkrempe; `skripte/gesten_welt_2.gd:167`), wonder_wilma/zeigen (zwei rosa Bildpunkte hinter der Wade), zauberbesen/haarspur Bild 1 und 4 (`game/rooms/turmkeller/room_turmkeller.gd:82`); PR 167 zappmann/halb_aufstehen Bild 3 und 6 (`skripte/gesten_welt_4.gd:120`), zeldina/stab_fangen Bild 2 (`game/rooms/thronsaal/room_thronsaal.gd:132`); PR 168 leonidas idle und talk (21 magentafarbene Bildpunkte an der Hose); PR 169 schmidt/kopierer Bild 22 (`skripte/gesten_welt_3.gd:51`).
- Beleg: Prüfblätter `/home/user/pr-pruef/<NR>/<blatt>__<animation>.png`, Bildnummern in den Tabellen.
- Vorschlag: Einzelpunkte in der Quelle entfernen und Blatt neu erzeugen; die automatische Prüfung um „einzelne Bildpunkte abseits der Figur" ergänzen.

### R6-PR-311 Zellenrand und Fußlinie (Sammelfund)
- Priorität: kosmetisch. Kategorie: Einbau (Zelle).
- Fundstelle: PR 168 goblin_2/gaehnen (unterste drei Schuhzeilen fehlen, Figur zuckt um 3 Bildpunkte; `skripte/gesten_welt_4.gd:94`), kalle/tabelle Bild 7 und 8 (Papier am rechten Rand; `skripte/gesten_welt_3.gd:82`), kommissar/abfuehren Bild 5 (rechter Rand); PR 170 loewe/krone_aufsetzen (Kronenspitze am oberen Rand; `skripte/welt_4.gd:1979`).
- Beleg: Prüfblätter wie oben; Messung der Zellränder in den Tabellen.
- Vorschlag: Zellen um einige Bildpunkte vergrößern, Goblin-Gähnbilder auf die Fußlinie des Stands setzen.

### R6-PR-312 Gegenstände erscheinen oder verschwinden ohne Übergang (Sammelfund)
- Priorität: kosmetisch. Kategorie: Sprite (Gegenstände).
- Fundstelle: PR 168 kalle/tabelle (Papier liegt in Bild 7 plötzlich am Boden); PR 172 oma/kuchen_schneiden (Messer von Bild 0 auf 2 da, kein Kuchen; `skripte/gesten_finale.gd:33`), orakel_oma/kehren (Blech weg, Schaufel da, wie main; `skripte/gesten_welt_3.gd:49`); PR 167 zeldina/stab_fangen (Stab ohne Anflug in der Hand, wie main), wonder_wilma/seil_werfen (Rolle an der Hüfte bleibt voll; `skripte/gesten_welt_4.gd:99`).
- Beleg: Prüfblätter wie oben.
- Vorschlag: je ein Griff-Bild ergänzen (Tasche, Tisch) oder den Gegenstand im Raum als eigenes Objekt zeigen.

### R6-PR-313 Einzelne Kleinigkeiten
- Priorität: kosmetisch. Kategorie: Sprite und Bewegung.
- Fundstelle: PR 166 wonder_wilma/zeigen (Sprung vom Stand in die Zeigehaltung: Höhe 185 auf 194, Mitte springt 21,5 Bildpunkte); PR 170 hyaene/lachen_liegt (Schleife aus 2 Zellen; `skripte/welt_4.gd:1870`); PR 171 max/sneaker (schneller Sprung Bild 22 auf 23; `skripte/welt_2.gd:737`); PR 172 pixel/gehen_vorn (Rot des Halsbands flackert; `skripte/objekte/cq_figur.gd:639`), opa/fernbedienung_zielen (Brille wechselt mit der Kopfdrehung; `skripte/gesten_finale.gd:13`), opa/klein (Werkzeug in den Taschen fehlt in Bild 5 bis 11; `skripte/gesten_finale.gd:23`).
- Beleg: Prüfblätter wie oben.
- Vorschlag: bei Gelegenheit nachziehen, kein Hindernis für die Übernahme.

## Die schwächsten zehn

1. hermes / reden_pose_ein (PR 168): alle Bilder leer, R6-PR-302.
2. max / aufheben (PR 170, auch max_kaesemann): aufgebläht, Stummelhände, schlechter als main, R6-PR-306.
3. max / schulterzucken (PR 170, auch max_kaesemann): Ballonrumpf, R6-PR-306.
4. max / zeigen (PR 170, auch max_kaesemann): Schlaucharm, R6-PR-306.
5. max / aufrappeln (PR 171): alte Hose, 2 Zellen, R6-PR-307.
6. kommissar / abfuehren (PR 168): Buch, Zigarre, Gesicht wechseln, R6-PR-303.
7. sitcom_vater / arme_hoch (PR 167): Huhn weg, Arme überlang, R6-PR-309.
8. touristin / faecheln_mustern (PR 166): Gegenstände wechseln die Hand, R6-PR-301.
9. leonidas / pfeife_drehen (PR 168): gedreht wird nichts, R6-PR-304.
10. opa / die sechs Zwei-Zellen-Gesten (PR 172), R6-PR-308.

## Die besten zehn

1. max / sneaker (PR 171): 35 Zellen, Mimik, Socke, rieselnder Sand, Kater bleibt auf dem Kopf.
2. pixel / springen (PR 172): Ducken, Flug, Landung ohne Bruch.
3. pixel / fauchen (PR 172): Buckel, gesträubter Schwanz, klare Silhouette.
4. max_kaesemann / werfen (PR 171): Ausholen, Wurf, wehender Umhang, Finger lesbar.
5. orakel_oma / kehren (PR 172): 37 Zellen, Feger und Schaufel durchgehend sauber.
6. loewe / krone_nehmen und krone_aufsetzen (PR 170): Krone mit Maul und Pfote glaubhaft geführt.
7. schwan / fauchen (PR 167): 28 Zellen, Flügel öffnen in Stufen.
8. troedel_experte / schaetzen (PR 167): Lupe, Hand und Gesicht in allen Bildern klar.
9. hermes / tasche (PR 168): aus dem Lauf anhalten, kramen, weiter.
10. oma / zeigefinger (PR 172): Finger, Brauen und Mund arbeiten zusammen; dazu moderwort / zaubern (PR 172) und schmiede_ziege / drehen (PR 169).

## Nicht geprüft

- Kein Durchspiel: Szene, Zeitpunkt und Zusammenspiel mit Text und Ton im Spiel sind nicht gesehen. Alle Aussagen zu Aufrufen sind gelesen, nicht gespielt (R6-PR-302 und R6-PR-305 ausdrücklich „nur gelesen").
- Raum nicht geprüft: tourist und touristin (PR 166, nicht im Ausschnitt), zauberbesen/fegen und haarspur (PR 166, keine Raumzuordnung), zeldina/stab_fangen (PR 167, verdeckt, falscher Raum), Zappmann im Sitzen (PR 167, Aufnahme frei stehend), alle sieben Leonidas-Animationen (PR 168, nicht im Bild), pixel/gehen_hinten und gezogen, schmidt/hausschuh und kopierer, pixel_ziege/gehen (PR 169), pixel/gehen_vorn (PR 172, nicht im Ausschnitt). Die Kür (Aufnahmen in `/home/user/wt/c` nachholen) ist nicht gemacht.
- Raumzeile nicht eigens angesehen (gleiche Zelle, Stelle und Skala wie eine angesehene Animation): die fünf max_kaesemann-Animationen in PR 170, die sechs Zwei-Zellen-Gesten von Opa in PR 172.
- Prüfblatt nicht eigens angesehen, nur Bildvergleich: leonidas/ruhe_gemalt und talk_alt (PR 168), hyaene/lachen_sitzt, lachen_umfallen, lachen_liegt und loewe_krone/talk (PR 170).
- Nicht angesehen, weil bildgleich mit PR 162: die 25 Animationen am Ende der Tabelle zu PR 172; hyaene/lachen in PR 170 ist bei PR 168 bewertet.
- Andere Fassungen außerhalb meiner Liste nur so weit angesehen, wie der Auftrag es verlangt: PR 149 (max aufrappeln, landung, sneaker), PR 158 (leonidas/pfeife_drehen); PR 150, 160 und 162 nur gezählt (Zellen je Geste), nicht bewertet.
- Offen im Spiel: ob das Huhn (sitcom_vater), der Kuchen (oma) und das Wurfstück (max_kaesemann/werfen) als eigene Objekte im Raum dazukommen; ob der Löwe bei `krone_sprung` auf dem Felsen landet (`skripte/welt_4.gd:2003`).
- In den Aufnahmen zu PR 171 sitzt ein zweiter Kater vor Max: Aufnahmefehler, kein Fund (im Spiel ist Pixel dort unsichtbar, `skripte/welt_2.gd:727`).

Hilfsskripte: `werkzeuge/prc_zoom.py`, `werkzeuge/prc_beleg.py`, `werkzeuge/prc_kombi.py`.
