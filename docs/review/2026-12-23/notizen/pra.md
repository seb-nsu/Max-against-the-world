# Prüfer pra: Animationen aus den PRs 148 bis 153

Stand 23.12.2026. Geprüft am Prüfblatt (main, PR, Raum), bei Verdacht mit Vergrößerung aus den Einzelbildern, dazu Pixelvergleich der Bilder gegen main und zwischen den PRs. Nichts am Spiel geändert.

| PR | Commit | Animationen | einzeln bewertet | bildgleich oder fast gleich zu main | Verweis |
|---|---|---|---|---|---|
| 148 | 030ab34a | 13 | 13 | 0 | 0 |
| 149 | 9cc6176e | 32 | 18 | 14 (Morphäus) | 0 |
| 150 | 941731d0 | 36 | 19 | 17 (Opa, je 14 Bildpunkte anders) | 0 |
| 151 | 50fa062c | 20 | 20 | 0 | 0 |
| 152 | ce16714b | 10 | 10 | 0 | 0 |
| 153 | 15347021 | 10 | 0 | 0 | 10 (bildgleich zu 151) |
| Summe | | 121 | 80 | 31 | 10 |

Urteile über die 80 einzeln bewerteten:

| PR | Sprite sauber / brauchbar / schwach | Bewegung rund / brauchbar / schwach | gegen main besser / gleich / schlechter |
|---|---|---|---|
| 148 | 7 / 6 / 0 | 9 / 4 / 0 | 12 / 1 / 0 |
| 149 | 11 / 4 / 3 | 10 / 6 / 2 | 14 / 2 (+14) / 2 |
| 150 | 17 / 2 / 0 | 13 / 3 / 0 (3 wie main) | 16 / 3 (+17) / 0 |
| 151 | 17 / 2 / 1 | 15 / 4 / 1 | 19 / 0 / 1 |
| 152 | 8 / 2 / 0 | 10 / 0 / 0 | 10 / 0 / 0 |
| Summe | 60 / 16 / 4 | 57 / 17 / 3 (3 wie main) | 71 / 6 (+31) / 3 |

Kurz: Die neuen Fassungen sind fast durchweg besser als main (mehr eigene Bilder, Gegenstände bleiben in der Hand, das dunkle zweite Bein der Gänge ist weg). Schwach sind vier Stellen: Käsemann wurde in PR 149 nicht mitgezogen, der Roboter-Mopp in PR 149 klappt um, das Stempeln von Beamter 2 in PR 151 stempelt nicht mehr, und der Fährmann ist in PR 151 und 152 in anderem Strich gezeichnet als sein Stand. Hände: meist erkennbar (Kalle, Opa, Dr. Werbepause am Handy, Archimedes mit Zeigefinger); schwächer bei Archimedes in PR 148 (Faust, Knubbel) und in einem Bild des Kommissars.

Nicht geprüft: siehe Ende.

Welche Fassung nehmen, wenn zwei meiner PRs dieselbe Animation ändern:
- dr_werbepause/rennen: PR 151 (= 153) ist besser als PR 148 (Stern auf dem Karton da, Punktmuster auf beiden Beinen durchgehend).
- modell_0815/wischen: PR 148 ist besser als PR 149 (kein umklappender Mopp).

## PR 148 (030ab34a): 13 Animationen

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| archimedes / kopf_kratzen | brauchbar | rund | besser | in Ordnung (Werkstatt, Skala 0,90 neben Max 0,93; Haut im Raum orange getönt, das ist das Raumlicht von Welt 2 und steht so auch im Referenzbild) | 14 eigene Zellen statt 2; Arm geht über den Kopf, die Hand ist dort eine geschlossene Faust mit Knöcheln (Bilder 5 bis 12), kein Finger kratzt; Zirkel bleibt in der anderen Hand, Gesicht stabil. |
| archimedes_handtuch / heureka_posen | brauchbar | brauchbar | besser | in Ordnung, Sprung hebt sichtbar ab | Hocke, Sprung mit beiden Armen hoch, Landung; Zirkel bleibt jetzt in der Hand (auf main verschwand er). Hand am Zirkel ist ein Knubbel ohne Finger (Bilder 4 bis 8). Mit 1,08 s sehr kurz für den Heureka-Moment; erstes Bild weicht 1734 Bildpunkte vom Stand ab (kleiner Ruck beim Start). Der Rennteil von main ist entfallen. |
| beamter_1 / gaehnen | sauber | rund | besser | in Ordnung (hinter dem Tresen, Skala 0,68) | 30 eigene Bilder: Hand hebt sich offen, geht vor den Mund, Kopf kippt zurück, Mund auf, zurück zum Papyrus; Papyrus und Hocker unverändert. |
| dr_werbepause / sprung | brauchbar | brauchbar | besser | in Ordnung (Füße auf dem Boden, Sprunghöhe passt) | Megafon und Karton bleiben in ihren Händen. Im Flug (Bilder 9 bis 15) sind Unterschenkel und Füße nur dunkle Spitzen ohne Punktmuster, am Knie blaue Randpunkte. Der Stern auf dem Karton fehlt in allen Bildern (Stand hat ihn). Letztes Bild ist die Landehocke mit gesenktem Megafon (6734 Bildpunkte neben dem Stand): beim Rückfall in den Stand ruckt die Figur. |
| dr_werbepause / ausrutschen | brauchbar | rund | besser | Ablauf in Ordnung; liegt in der Aufnahme auf dem Sesselpodest (Aufnahmeort, kein Fund) | Klarer Ablauf mit Banane, Flug, Aufprall, 2,9 s. Liegend ist der Körper rund 240 Bildpunkte lang gegen 200 im Stand (etwa 20 % gestreckt); Megafon liegt quer unter der Hüfte; Stern auf dem Karton fehlt. |
| dr_werbepause / rennen | brauchbar | brauchbar | besser | in Ordnung | 11 statt 4 Bilder, Beine laufen sauber durch; beide Arme bleiben starr oben (Megafon, Karton), in den Bildern 9 und 10 verliert das hintere Bein das Punktmuster. Weitere Fassung in PR 151 = 153, siehe dort. |
| gepard / hinlegen | sauber | rund | besser | in Ordnung | 17 eigene Bilder vom Sitzen über die Vorderbeine in die Lage; Flecken, Stirnband und Anhänger bleiben; Endbild deckt sich genau mit gepard_liegt/idle (129×37). |
| gepard / rennen | sauber | rund | besser | in Ordnung (läuft rund 10 px über der Fußlinie, mit Schatten; für Galopp passend) | 8 Bilder Galopp bei 50 ms, Streck- und Sammelphase klar; Stirnband mit Knoten und Anhänger in jedem Bild. |
| gepard_liegt / idle | sauber | rund (ein Bild) | gleich | in Ordnung | Liegebild jetzt 129×37 statt 154×45, also 16 % kleiner als auf main; passt dafür zum Ende von hinlegen. |
| goblin_1 / pickel | brauchbar | rund | besser | Größe in Ordnung (Skala 0,85); Figur im Bergwerk fast schwarz, das ist das Raumlicht (cq_raum.gd:126, nur gelesen), kein Fund | Ausholen über den Kopf, Schlag im Ausfallschritt, zurück; in den Schlagbildern (16 bis 20) ist der Kopf rund ein Drittel größer und heller gezeichnet als beim Ausholen (Stilbruch, schon auf main so). |
| hausmeister / wischen | sauber | rund | besser | in Ordnung (Laboreingang, neben dem Eimer) | 16 Zellen: Mopp fährt vor und zurück, Körper beugt mit, Hände bleiben am Stiel, Pfütze am Umkehrpunkt. |
| hofkater / abziehen | sauber | brauchbar | besser | in Ordnung (auf dem Kissen) | Aufstehen, Schwanz hoch, wieder setzen; Wechsel vom schmalen Stand-Sitzbild (Bild 0) in die Seitenansicht (Bild 2) ist ein kleiner Posensprung (Mitte 10 px). |
| modell_0815 / wischen | sauber | rund | besser | Größe in Ordnung (Dachboden, Skala 0,94) | Bildgleich zu hausmeister/wischen. Weitere Fassung in PR 149, siehe dort. |
## PR 149 (9cc6176e): 32 Animationen

14 Morphäus-Animationen sind Bild für Bild gleich wie auf main (nur das Blatt wurde umgebaut); sie stehen in einer Sammelzeile.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| kalle / entsetzt | brauchbar | rund | besser | Größe in Ordnung (Dachboden, Skala 0,94; steht in der Aufnahme hinter Opa, kein Fund) | 18 Zellen: springt aus der Hocke auf, Abwehrhände vor der Brust, dann Hände an den Kopf; Hände haben erkennbare Finger, Mimik stark (Mund auf, Brille). Am Rücken hängen in den Bildern 7 bis 14 einzelne lose dunkle Punkte. |
| max / aufrappeln | sauber | rund | besser | in Ordnung (Nil-Delta, Skala 0,93); in der Aufnahme steht Pixel zusätzlich daneben, weil der Kater im Sprite sitzt | 9 eigene Bilder vom Sitzen ins Knien, Jeans jetzt blau statt hoodiefarben, Kater mit Halsband und Streifen. Weitere Fassungen in PR 160 und 171. |
| max / gehen_hinten | sauber | rund | besser | in Ordnung | 15 Bilder, Arme schwingen jetzt mit, Sohlen wechseln sauber. |
| max / gehen_vorn | sauber | rund | besser | in Ordnung | 13 Bilder, Hände aus der Tasche, Arme schwingen; Füße stehen 2 bis 5 px über der Fußlinie des Stands (kleiner Ruck beim Anhalten möglich). |
| max / gezogen | sauber | rund | besser | in Ordnung | 14 eigene Bilder: Stemmen, Abheben, Flug; Jeans blau, Hände mit gespreizten Fingern im Flug. |
| max / landung | sauber | rund (ein Bild) | besser | in Ordnung | Ein Bild, nur neu gefärbt (Jeans blau, Kater mit Halsband). Weitere Fassung in PR 171. |
| max / lichtroehre_schwingen | brauchbar | brauchbar | besser | in Ordnung (Testbild, Skala 0,84) | 26 eigene Bilder mit Ausholen über den Kopf und Lichtbogen; auf main trug Max am Ende plötzlich eine Brille, das ist weg. Aber: Die Folge beginnt im Ausfallschritt mit Röhre (8190 Bildpunkte neben dem Stand) und endet mit erhobener Röhre (6447), aufgerufen wird sie aus dem Stand (gesten_welt_4.gd:22): Röhre und Pose springen am Anfang und am Ende. Bild 3 zeigt die Röhre als breiten Fächer. |
| max / sneaker | sauber | brauchbar | besser | in Ordnung | Dieselben 5 Zellen wie auf main, nur neu gefärbt (Jeans blau, Kater); Ablauf unverändert stufig. Weitere Fassung in PR 171. |
| max / vom_sofa_aufstehen | sauber | rund | besser | Sofa fehlt am Aufnahmeort (kein Fund) | 15 eigene Bilder: vorbeugen, Hände auf die Knie, hoch; endet genau im Stand. Das Strecken von main ist entfallen. |
| max_kaesemann / gehen_hinten | sauber | rund | besser | in Ordnung | Wie max/gehen_hinten, Umhang liegt ruhig auf dem Rücken. |
| max_kaesemann / gezogen | brauchbar | schwach | schlechter | in Ordnung | Nicht nachgezogen: nur noch 2 Zellen (Stemmen, dann sofort Flug, Sprung der Mitte 72 px), das Zwischenbild von main fehlt; Jeans weiter hoodiefarben, während max/gezogen 14 neue Bilder mit blauer Jeans hat. |
| max_kaesemann / landung | sauber | rund (ein Bild) | besser | in Ordnung | Neu gefärbt wie max/landung, Maske und Umhang da. Im Spiel nicht erreichbar (Käsemann gibt es nur im Comic-Kanal, nur gelesen). |
| max_kaesemann / lichtroehre_schwingen | schwach | schwach | schlechter | in Ordnung | Alte Fassung mit 4 Zellen: In den Bildern 11 bis 14 trägt Max eine runde Brille statt der Käsemaske; das Schlagbild mit waagerechter Röhre von main ist entfallen, die Röhre springt von der Schulter nach unten. Die neue Fassung von max fehlt hier. |
| max_kaesemann / sneaker | schwach | brauchbar | gleich | in Ordnung | Der Umhang ist in den Bildern 1 und 5 bis 11 da und fehlt in den Bildern 2 bis 4 und 12 bis 15 (blinkt). Im Spiel nicht erreichbar (Aufruf welt_2.gd:737, Käsemann nur in Welt 4; nur gelesen). |
| max_kaesemann / vom_sofa_aufstehen | brauchbar | brauchbar | gleich | Sofa fehlt am Aufnahmeort (kein Fund) | Alte Fassung mit Strecken; Umhang wechselt die Größe (klein in 4 bis 9, groß in 10 bis 13). Im Spiel nicht erreichbar (Prolog; nur gelesen). |
| modell_0815 / walk | sauber | brauchbar | besser | in Ordnung (Dachboden, Skala 0,94, steht auf dem Boden; Aufnahme mit Art „halten“ nachgeholt, Figur steht dabei hinter Opa; den Weg durch den Raum zeigt das nicht) | 16 Bilder aus 8 Zellen, Roboter rollt mit leichtem Wippen und kleiner Armbewegung, Mopp bleibt am Boden; viel Bewegung ist es nicht, zum Rollen passt es. |
| modell_0815 / wischen | schwach | brauchbar | besser | Größe in Ordnung (Dachboden, Skala 0,94) | Im ersten und letzten Bild sitzt der Moppkopf oben am Stiel, im Stand liegt er unten am Boden: der Mopp klappt beim Start und am Ende um. In Bild 6 ist der Moppkopf ein brauner Schmierfleck vor der Brust. Die Fassung aus PR 148 hat das nicht und ist die bessere. |
| morphaeus / kater_halten | sauber | rund | besser | in Ordnung (Unterstadt, Skala 0,90); der Kater sitzt im Sprite, in der Aufnahme steht Pixel zusätzlich daneben | 26 eigene Bilder: Zettel fällt, bücken, Kater greifen, hochnehmen; Hände greifen sichtbar zu, Kater bleibt gestreift. Im Arm hat der Kater einen türkisen Punkt am Halsband, am Boden nicht. Erstes Bild weicht 2751 Bildpunkte vom Stand ab (Zettel tief statt vor der Brust). |
| morphaeus / idle, talk, walk, nicken, brille_hochschieben, fangen, haende_falten, kekse_reichen, leere_hand, schild_umdrehen, schild_zeigen, schulterzucken, ruhe_gemalt, reden_pose (14) | nicht neu bewertet | nicht neu bewertet | gleich | nicken angesehen: in Ordnung | Bildgleich zu main (jedes Bild verglichen, gleiche Dauer). fangen und ruhe_gemalt haben keinen Aufruf im Code. Für brille_hochschieben, haende_falten und schulterzucken gibt es eine weitere Fassung in PR 161. |
## PR 150 (941731d0): 36 Animationen

Opa: 17 der 19 Animationen unterscheiden sich von main nur in 14 Bildpunkten je Bild (Hautpunkte am Ohr und im Haar ausgebessert; pixelweise verglichen) und sind im Blatt um 22 px verschoben. XXL-Ziege idle, talk, walk: je 86 Bildpunkte anders (weißer Fleck im Horn ist jetzt braun). Diese Zeilen sind gesammelt.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| aegypter / schulterzucken | sauber | rund | besser | nicht geprüft (Figur steht bei 1090,300 außerhalb des aufgenommenen Bilds, keine Raumzeile) | 15 Zellen statt 2: Arme lösen sich aus der Verschränkung, öffnen mit Handflächen nach oben, zurück; Hände klar, Schurz und Kopf stabil. Bildgleich in PR 162 und 172. |
| oma / idle | sauber | rund | besser | in Ordnung (Treppenhaus, Skala 0,91, etwas kleiner als Max) | Neu mit Handtasche über dem Arm, Hand als Faust am Riemen; Atmen 1 px. Bilder sind dieselben wie in talk (verglichen). Bildgleich in PR 162 und 172. |
| oma / talk | sauber | brauchbar | besser | in Ordnung | Wie idle, dazu Mundbilder; der Mund ist auf 640×360 sehr klein, Körper bleibt starr (wie auf main). |
| oma / reden_pose | sauber | brauchbar | besser | in Ordnung | Vier Bilder mit rotem Mund, sonst wie idle. |
| oma / ruhe_gemalt | sauber | rund | besser | in Ordnung | Wie idle (zwei von vier Bildern identisch geprüft); kein Aufruf im Code. |
| oma / walk | sauber | rund | besser | in Ordnung (läuft in der Aufnahme links aus dem Bild, Aufnahmeort) | 15 statt 8 Bilder, Schritte gleichmäßig, Tasche schwingt nicht mit, Hand bleibt vor der Brust. |
| opa / suchen | sauber | rund | besser | in Ordnung (Dachboden an der Werkzeugkiste, Skala 0,92) | 26 Zellen: bücken, auf Hände und Knie, umsehen, wieder hoch; die rote Brille, die auf main beim Bücken plötzlich da war, ist weg; Hände stützen sichtbar auf. |
| opa / walk | sauber | rund | besser | in Ordnung (Nil-Delta, Skala 0,93) | 15 neue Bilder mit größeren Schritten statt Schlurfen, gebeugte Haltung bleibt; in den Bildern 11 bis 13 blitzt am Knöchel Weiß auf (Socke), Füße bis 3 px über der Fußlinie. |
| opa / idle, talk, talk_alt, reden_pose, ruhe_gemalt, walk_alt, erklaeren, kopf_kratzen, panik, klein, dirigieren, batterie_einlegen, ei_einsetzen, fernbedienung_zielen, mehl_lachen, zettel_reichen, zuendkapsel_hoch (17) | nicht neu bewertet | nicht neu bewertet | gleich | idle angesehen: in Ordnung (Dachboden) | 14 Bildpunkte je Bild gegen main geändert, sonst gleich. Für fast alle gibt es weitere Fassungen in PR 162 und 172 (Opa neu), walk_alt ist dort bildgleich. |
| pixel / drehbuch_stibitzen | sauber | brauchbar | besser | in Ordnung (Rauschen, Skala 0,94) | 15 eigene Bilder: aufstehen, schnuppern, Blatt ins Maul, Schwanz hoch. Endet stehend mit Blatt im Maul (1819 Bildpunkte neben dem Stand): beim Rückfall in den Stand sitzt Pixel schlagartig und das Blatt ist weg. Weitere Fassung in PR 162 = 172. |
| pixel / hebel | sauber | rund | besser | in Ordnung | 18 Zellen: richtet sich auf, drückt mit beiden Pfoten nach oben, setzt sich wieder; sauberer Anschluss an den Stand (1 Bildpunkt). Bildgleich in PR 162 und 172. |
| pixel / hoodie_ziehen | brauchbar | rund | besser | Stoffstreifen endet in der Aufnahme an Max' Knie statt am Hoodiesaum (hängt vom Abstand ab) | Pixel beißt in einen blaugrauen Stoffzipfel und zerrt rückwärts, der Stoff ist Teil des Sprites und wird in den Bildern 7 bis 10 zu einem langen geraden Streifen. Weitere Fassung in PR 162 = 172. |
| pixel / kriechen | sauber | rund | besser | in Ordnung | 16 statt 4 Bilder; Pixel ist dabei 40 px hoch statt 27 auf main, liest sich eher als geducktes Schleichen denn als Kriechen. Weitere Fassung in PR 162 = 172. |
| pixel / ohrfeige | brauchbar | rund | besser | in Ordnung (Unterstadt) | Stellt sich auf die Hinterbeine und wischt mit der Pfote; in den Bildern 8 und 9 ist der Arm ein doppelt so langer gerader weißer Balken (Wischspur). Weitere Fassung in PR 162 = 172. |
| wonder_wilma / joggen | sauber | rund | besser | in Ordnung (Kapitolis, Skala 0,90) | 10 Zellen statt 2: Knie heben abwechselnd, Arm pumpt, Lasso bleibt in derselben Hand an der Hüfte. Bildgleich in PR 162 und 172. |
| xxl_ziege / gehen | sauber | rund | besser | in Ordnung (Dorfplatz im Stall, Skala 0,59) | Dieselben 16 Bilder wie auf main, weißer Fleck im Horn entfernt, 60 statt 75 ms. Weitere Fassung in PR 162 = 172. |
| xxl_ziege / idle, talk, walk (3) | sauber | wie main | gleich | wie gehen | Nur der weiße Fleck im Horn ist braun übermalt (86 Bildpunkte), sonst gleich main. |
| zappmann / hinsetzen | sauber | rund | besser | Sofa fehlt am Aufnahmeort (sitzt in der Luft, kein Fund); Größe in Ordnung (Skala 0,75) | 16 eigene Bilder statt 5: Arme senken, in die Hocke, sitzen, Zeigearm ausstrecken; endet sitzend wie auf main. Bildgleich in PR 162 und 172. |
## PR 151 (50fa062c): 20 Animationen

PR 151 enthält PR 153. Die zehn Animationen, die in beiden vorkommen (dr_werbepause/rennen, hermes/joggen, maklerin/walk, moderwort/walk, mutter/walk, sitcom_vater/walk und walk_leer, stabmacher/walk, waldemar/walk, zeldina/walk), sind hier bewertet.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| archimedes / zirkel | sauber | rund | besser | in Ordnung (Werkstatt, Skala 0,90) | 19 Zellen statt 4: beugt sich, zieht mit dem Zirkel einen Bogen am Boden, richtet sich mit erhobenem Zeigefinger auf; Zirkel bleibt in der Hand, Zeigefinger klar. Mit 3,1 s kürzer als auf main (4,7 s). |
| beamter_2 / stempeln | brauchbar | schwach | schlechter | in Ordnung (hinter dem Tresen, Skala 0,68) | Nur noch 7 Bilder in 0,98 s: Der Arm streckt sich waagerecht nach vorn, der Stempel geht nie nach unten auf den Tisch, und in den Bildern 2 bis 5 ist der Stempel bis auf den Griff verschwunden. Ausholen, Aufdrücken und Anhauchen von main (4,4 s) sind entfallen. Liest sich als Zeigen, nicht als Stempeln. |
| deckert / seitschritt | sauber | rund | besser | in Ordnung (Unterstadt, Skala 0,74) | 12 eigene Bilder statt 2: Ausfallschritt zur Seite, Mantel schwingt, zurück; Handy und Gesicht stabil. Endet 502 Bildpunkte neben dem Stand (kaum sichtbar). |
| dr_werbepause / gestank_flucht | brauchbar | brauchbar | besser | in Ordnung | Rümpft die Nase, lehnt sich zurück, läuft los; Megafon und Karton bleiben jetzt oben (auf main hing das Megafon plötzlich am Bein). Die Hand vor der Nase von main fehlt, der Gestank ist nur noch am Gesicht zu lesen; endet mitten im Laufschritt (gewollt, Flucht). |
| dr_werbepause / handy_nehmen | sauber | rund | besser | in Ordnung | Klemmt den Karton unter den Arm, zieht das Handy, hebt es ans Gesicht, steckt es weg; Megafon bleibt in der anderen Hand, Finger am Handy erkennbar. Erstes und letztes Bild halten den Karton schon tief (1822 Bildpunkte neben dem Stand, kleiner Ruck). |
| dr_werbepause / rennen | sauber | rund | besser | in Ordnung (läuft über das Podest, Aufnahmeort) | 12 Bilder, Stern auf dem Karton ist da, Punktmuster auf beiden Beinen durchgehend; besser als die Fassung aus PR 148 (dort fehlt der Stern, hinteres Bein verliert das Muster). Bildgleich in PR 153. |
| erzaehler / drehbuch_zurueck | sauber | rund | besser | nicht geprüft (Figur bei 1200,334 außerhalb des aufgenommenen Bilds) | 8 eigene Bilder: hockt, greift das Blatt vom Boden, steht auf, Blatt vor der Brust; endet sauber im Stand (163 Bildpunkte). |
| faehrmann / staken | schwach | brauchbar | besser | in Ordnung (Nil-Delta, Skala 0,92) | Ab Bild 3 ist die Figur in anderem Strich gezeichnet als der Stand: Kontur braun (62,39,49) statt fast schwarz (24,20,37), Kittel glatt statt zerfranst, Bart kürzer, Hut flacher. Die Bewegung selbst (Stange schräg setzen, stemmen, zurück) ist deutlich besser als die 3 Zellen von main; das letzte Bild hält die Stange noch schräg (3463 Bildpunkte neben dem Stand, Ruck). Weitere Fassung in PR 155. |
| geist / fliehen | sauber | rund | besser | in Ordnung (Spukhaus-Keller, Skala 0,72) | 13 eigene Bilder: erschrickt, reißt die Arme hoch, dreht ab und zieht nach rechts weg; Gesicht (Augen, Mund) in jedem Bild klar. |
| gerd_glueck / praesentieren | sauber | rund | besser | in Ordnung (hinter dem Pult, Skala 0,94) | Verbeugung mit ausgestreckter offener Hand, Mikrofon bleibt in der anderen; das breite Grinsen von main ist einem neutralen Lächeln gewichen (weniger Showmaster). |
| gerd_glueck / rad_drehen | sauber | brauchbar | besser | Hand erreicht das Rad nicht (Rad steht rund 130 px weiter links; Szene nicht geprüft) | Arm hoch mit gespreizten Fingern, Schwung nach vorn unten; liest sich eher als Winken und Abwinken denn als Drehen eines Rads. |
| hermes / joggen | sauber | rund | besser | Größe in Ordnung (Skala 0,94; steht in der Aufnahme auf dem Fährmann, Aufnahmeort) | 12 Bilder; das dunkelbraune zweite Bein von main ist jetzt hautfarben, Tasche mit Rollen bleibt stabil; Kontur etwas heller als im Stand (Braun statt Schwarz), in der Vergrößerung kaum zu sehen. Bildgleich in PR 153. |
| maklerin / walk | sauber | rund | besser | in Ordnung (Luftschloss, Skala 0,75) | 12 Bilder, beide Beine jetzt im selben Hautton, Klemmbrett ruhig; 51 ms je Bild ist zügig, passt zur Figur. Bildgleich in PR 153 (gilt auch für moderwort, mutter, sitcom_vater, stabmacher, waldemar, zeldina). |
| moderwort / walk | sauber | brauchbar | besser | in Ordnung (Thronsaal, Skala 0,88) | 12 Bilder, die Robe verdeckt die Füße fast ganz, sichtbar ist nur ein leichtes Schwingen des Saums: er gleitet eher, als dass er geht. Größe jetzt wie der Stand (main war 3 px höher). |
| mutter / walk | sauber | rund | besser | nicht geprüft (Aufnahme zeigt die Figur nicht: falscher Raum, abgedunkelt) | 12 Bilder, gleichmäßige Schritte, Schuhe weiß, Jacke und Zopf stabil. |
| sitcom_vater / walk | sauber | rund | besser | in Ordnung (Sitcom-Küche, Skala 0,76) | 12 neu gezeichnete Bilder mit echten Schritten statt Schlurfen, Huhn bleibt im Arm. |
| sitcom_vater / walk_leer | sauber | rund | besser | in Ordnung | Wie walk ohne Huhn, Hände vor dem Bauch. |
| stabmacher / walk | sauber | rund | besser | in Ordnung (Zauberstabladen, Skala 0,83) | 12 Bilder mit 39 ms, große Schritte, Hände und Maßband stabil. Weitere Fassung in PR 165. |
| waldemar / walk | sauber | rund | besser | in Ordnung (Skala 0,94; er überragt Opa und Max deutlich, wie im Stand) | 12 Bilder; Höhe jetzt 265 bis 270 wie der Stand (main war beim Gehen 10 bis 16 px größer als im Stand), Buch bleibt unter dem Arm. |
| zeldina / walk | sauber | rund | besser | in Ordnung (Dachboden, Skala 0,94) | 12 Bilder, Rock schwingt, Stiefel sichtbar, Kiste mit Schwert bleibt; Höhe jetzt wie der Stand (main war 7 bis 9 px größer). |
## PR 152 (ce16714b): 10 Animationen

Alle zehn sind Gänge mit 12 statt 8 Bildern. Gemeinsam: Das dunkel gefärbte zweite Bein von main ist weg, die Schritte sind größer, die Köpfe und Gegenstände bleiben ruhig.

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz |
|---|---|---|---|---|---|
| alwin / walk | sauber | rund | besser | in Ordnung (Klassenzimmer, Skala 0,75; läuft in der Aufnahme durch den Kessel, Aufnahmeort) | Kelle bleibt in der Hand, Schürze und Sterne stabil; beim Gehen 3 bis 6 px kleiner als im Stand (203 bis 206 gegen 209). |
| faehrmann / walk | brauchbar | rund | besser | in Ordnung (Nil-Delta, Skala 0,92) | Schritte gut, Stab und Schale bleiben. Aber anders gezeichnet als der Stand: Kittel kürzer und fast ohne Fransen (endet über dem Knie), Kontur braun statt schwarz, Rücken weniger krumm; beim Losgehen wechselt der Kittel sichtbar. |
| goblin_2 / walk | sauber | rund | besser | Größe in Ordnung (Bergwerk, Skala 0,86); der Bildstreifen zeigt nur den rechten Bildrand, Bewegung im Raum nicht geprüft | Krug bleibt vor dem Bauch, Beine machen jetzt echte Schritte; 2 bis 4 px kleiner als im Stand. |
| gollo / walk | sauber | rund | besser | in Ordnung (Taverne, Skala 0,87) | Umhang schwingt leicht, Hände vor der Brust, Gesicht stabil; schließt fast nahtlos an den Stand an (197 bis 338 Bildpunkte). |
| grimmzahn / walk | sauber | rund | besser | in Ordnung (Bergwerk, Skala 0,86) | Schild bleibt ruhig an der Stange, Helm und Weste stabil; 2 bis 4 px kleiner als im Stand. |
| humbert / walk | sauber | rund | besser | in Ordnung (Taverne hinter dem Tresen, Skala 0,82; Beine dort verdeckt) | Krug und Tuch bleiben in den Händen, Schürze schwingt nicht; 3 bis 5 px kleiner als im Stand. |
| kommissar / walk | brauchbar | rund | besser | in Ordnung (Savanne, Skala 0,78) | Trägt jetzt auch beim Gehen die Zigarre wie im Stand (auf main verschwand sie beim Gehen). In Bild 0 ist die Hand mit dem erhobenen Finger verschmiert (dunkle Punkte, Fingerspitze grau), in den übrigen Bildern sauber. |
| rotkaeppchen / walk | sauber | rund | besser | in Ordnung (Zauberwald, Skala 0,68) | Pakete bleiben ruhig im Arm, Zopf und Kappe stabil, beide Beine gleich gefärbt. |
| toadi / walk | sauber | rund | besser | in Ordnung (Dachboden, Skala 0,94; reicht Opa bis zur Hüfte, wie im Stand) | Kindlicher Laufschritt mit hohem Knie, Hut und Gesicht stabil; eher ein Rennen als ein Gehen, passt zur Figur. |
| zeldina_finale / walk | sauber | rund | besser | in Ordnung (Dachboden, Skala 0,96) | Rock schwingt, Stiefel sichtbar, Zauberstab bleibt in der erhobenen Hand. |

## PR 153 (15347021): 10 Animationen

Alle zehn (dr_werbepause/rennen, hermes/joggen, maklerin/walk, moderwort/walk, mutter/walk, sitcom_vater/walk, sitcom_vater/walk_leer, stabmacher/walk, waldemar/walk, zeldina/walk) sind Bild für Bild und in der Dauer gleich wie in PR 151 (pixelweise verglichen). Urteile siehe PR 151. Die Prüfblätter von 153 habe ich deshalb nicht einzeln angesehen.
## Funde

Belege liegen in `docs/review/2026-12-23/belege/pra/` (GIF: main links, PR rechts, Spieltempo; `_blatt.png`: verkleinertes Prüfblatt; `_zoom.png`: Vergrößerung aus den Einzelbildern).

**R6-PR-101, wichtig, Sprite und Bewegung.** PR 149, max_kaesemann / lichtroehre_schwingen. Aufruf `game/skripte/gesten_welt_4.gd:22` (W4_KAPI_MAX_0590, Kapitolis). Kapitolis gehört zum Comic-Kanal, dort ist Max ab R10 der Käsemann (`game/skripte/welt_4.gd:797` bis 806, nur gelesen). Das Käsemann-Blatt hat weiter die alte Fassung mit 4 Zellen: In den Bildern 11 bis 14 trägt Max eine runde Brille statt der Käsemaske, das Schlagbild mit waagerechter Röhre ist gegenüber main entfallen, die Röhre springt von der Schulter nach unten. Max ohne Maske hat im selben PR 26 neue Bilder. Beleg: `max_kaesemann__lichtroehre_schwingen_pr149.gif`, `…_blatt.png`. Vorschlag: die neue Folge von max mit `kaesemann.py` auf das Käsemann-Blatt umrechnen, sonst sieht der Spieler je nach Spielstand zwei verschiedene Fassungen.

**R6-PR-102, wichtig (gezogen), sonst kosmetisch, Sprite und Bewegung.** PR 149, Käsemann nicht nachgezogen (Sammelfund).
- max_kaesemann / gezogen (`game/skripte/spiel.gd:1803`): nur noch 2 Zellen, Sprung der Mitte 72 px, Jeans hoodiefarben; max/gezogen hat 14 neue Bilder. Ob der Sog als Käsemann vorkommt: nicht geprüft. Beleg: `max_kaesemann__gezogen_pr149.gif`, `…_blatt.png`.
- max_kaesemann / sneaker (`game/skripte/welt_2.gd:737`): Umhang blinkt (da in Bild 1 und 5 bis 11, weg in 2 bis 4 und 12 bis 15). Beleg: `max_kaesemann__sneaker_pr149.gif`, `…_blatt.png`.
- max_kaesemann / vom_sofa_aufstehen (`game/rooms/wohnzimmer/room_wohnzimmer.gd:199`): Umhang wechselt die Größe. Beleg: Prüfblatt `/home/user/pr-pruef/149/max_kaesemann__vom_sofa_aufstehen.png` (nicht ins Repo kopiert).
- sneaker, landung und vom_sofa_aufstehen liegen in Welt 2 und im Prolog; den Käsemann gibt es nur im Comic-Kanal von Welt 4 (nur gelesen). Vorschlag: diese Animationen vom Käsemann-Blatt nehmen statt sie zu pflegen, gezogen neu umrechnen.

**R6-PR-103, wichtig, Gegenstand.** PR 149, modell_0815 / wischen. Aufruf der Geste belegt nur für HAU in Welt 3 (`game/skripte/gesten_welt_3.gd:89`, `:125`); ob der Roboter im Finale wischt: nicht geprüft. Im ersten und letzten Bild sitzt der Moppkopf oben am Stiel, im Stand liegt er am Boden: der Mopp klappt bei Start und Ende um. In Bild 6 ist der Moppkopf ein brauner Schmierfleck vor der Brust. Beleg: `modell_0815__wischen_pr149.gif`, `…_blatt.png`. Vorschlag: die Fassung aus PR 148 nehmen (bildgleich zum Hausmeister, 16 Zellen, sauber).

**R6-PR-104, wichtig, Bewegung und Gegenstand.** PR 151, beamter_2 / stempeln. Aufruf `game/skripte/gesten_welt_2.gd:57` und `:59` (R3, gibt den Startpass). Nur noch 7 Bilder in 0,98 s: Der Arm streckt sich waagerecht nach vorn, der Stempel geht nie auf den Tisch, in den Bildern 2 bis 5 ist nur noch der Griff zu sehen. main hatte Ausholen, Aufdrücken und Anhauchen in 4,4 s (dort alter Fund 1068 nur zum Takt). Liest sich als Zeigen. Beleg: `beamter_2__stempeln_pr151.gif`, `…_blatt.png`, `…_zoom.png`. Vorschlag: Stempel nach unten führen (mindestens ein Bild mit Kontakt zum Tisch), Stempelkopf in allen Bildern zeichnen, Dauer um 2 s.

**R6-PR-105, wichtig (staken), kosmetisch (walk), Sprite.** Fährmann in anderem Strich als der Stand. PR 151, faehrmann / staken (`game/skripte/gesten_welt_2.gd:25`); PR 152, faehrmann / walk (Engine). Ab Bild 3 von staken und in allen Gangbildern: Kontur braun (62,39,49) statt fast schwarz (24,20,37), Kittel kürzer und glatt statt zerfranst, Bart kürzer, Hut flacher. Beim Wechsel Stand zu Gang oder Staken ändert sich der Kittel sichtbar. Beleg: `faehrmann__staken_pr151.gif`, `…_blatt.png`, `…_zoom.png`, `faehrmann__walk_pr152.gif`, `…_blatt.png`, `faehrmann_hermes_stand_gegen_gang_zoom.png`. Hinweis: PR 155 ändert den Stand des Fährmanns (idle, talk, ruhe_gemalt) und hat eine eigene Fassung von staken; ob die neuen Bilder zu jenem Stand passen, habe ich nicht geprüft. Vorschlag: Fährmann nur zusammen mit PR 155 beurteilen und mergen, sonst Kittel und Kontur an den Stand angleichen.

**R6-PR-106, kosmetisch, Gegenstand und Muster.** PR 148, dr_werbepause / sprung, ausrutschen, rennen (`game/skripte/gesten_welt_4.gd:105`, `:106`, `game/skripte/welt_4.gd:1709`). Der Stern auf dem Karton fehlt in allen drei Folgen (Stand und PR 151 haben ihn). Im Flug (sprung, Bilder 9 bis 15) und im Lauf (Bilder 9, 10) verlieren Unterschenkel das Punktmuster. sprung endet in der Landehocke mit gesenktem Megafon (6734 Bildpunkte neben dem Stand), danach Ruck in den Stand. Liegend ist der Körper rund 20 % länger als im Stand. Beleg: `dr_werbepause__sprung_pr148.gif`, `…_blatt.png`, `dr_werbepause__ausrutschen_pr148_blatt.png`. Vorschlag: Stern nachziehen, ein Aufrichtbild ans Ende von sprung, rennen aus PR 151 nehmen.

**R6-PR-107, kosmetisch, Bewegung (Anschluss an den Stand).** Sammelfund, Folgen ohne Stand-Bild am Anfang oder Ende:
- PR 149, max / lichtroehre_schwingen (`gesten_welt_4.gd:22`): beginnt im Ausfallschritt mit Röhre (8190 Bildpunkte neben dem Stand), endet mit erhobener Röhre (6447). Der alte Fund 843 (Röhrenspitze springt) ist durch die Zwischenbilder behoben. Beleg: `max__lichtroehre_schwingen_pr149.gif`, `…_blatt.png`.
- PR 150, pixel / drehbuch_stibitzen (`gesten_welt_4.gd:26`): endet stehend mit Blatt im Maul (1819), danach sitzt Pixel schlagartig ohne Blatt. Beleg: `pixel__drehbuch_stibitzen_pr150.gif`, `…_blatt.png`.
- PR 148, archimedes_handtuch / heureka_posen (`game/skripte/welt_2.gd:1652`): erstes Bild 1734 Bildpunkte neben dem Stand, dazu nur 1,08 s. Beleg: Prüfblatt `/home/user/pr-pruef/148/archimedes_handtuch__heureka_posen.png`.
- PR 149, morphaeus / kater_halten (`game/skripte/welt_3.gd:1606`): Anfang 2751, Ende 2462. PR 151, dr_werbepause / handy_nehmen (`gesten_welt_4.gd:104`): 1822 an beiden Enden.
- Vorschlag: je ein Übergangsbild oder das Stand-Bild an Anfang und Ende; bei drehbuch_stibitzen prüfen, ob die Szene das Blatt danach als Gegenstand weiterführt (nicht geprüft).

**R6-PR-108, kosmetisch, Hände.** PR 148, archimedes / kopf_kratzen (`game/skripte/gesten_welt_2.gd:40`): Hand über dem Kopf ist in den Bildern 5 bis 12 eine geschlossene Faust, kein Finger kratzt. archimedes_handtuch / heureka_posen: Hand am Zirkel ohne Finger (Bilder 4 bis 8). PR 152, kommissar / walk: Hand mit erhobenem Finger in Bild 0 verschmiert. Beleg: `archimedes__kopf_kratzen_pr148_blatt.png`, `kommissar__walk_pr152_zoom.png`. Vorschlag: Finger in den Kratzbildern öffnen; beim Kommissar Bild 0 durch die Hand aus Bild 3 ersetzen.

**R6-PR-109, kosmetisch, Bewegung.** PR 151, gerd_glueck / rad_drehen (`game/skripte/gesten_welt_4.gd:34`, „dreht das Rad an“). Arm hoch mit gespreizten Fingern, dann Schwung nach vorn unten; liest sich als Winken. In der Aufnahme steht das Rad rund 130 px links von der Hand; ob die Szene ihn ans Rad stellt: nicht geprüft. Dazu fehlt in praesentieren das breite Grinsen von main. Beleg: `gerd_glueck__rad_drehen_pr151.gif`, `…_blatt.png`.

**R6-PR-110, kosmetisch, Proportion und Gegenstand.**
- PR 148, goblin_1 / pickel (`game/skripte/gesten_welt_1.gd:60`): Kopf in den Schlagbildern 16 bis 20 rund ein Drittel größer und heller als beim Ausholen (schon auf main so). Beleg: `goblin_1__pickel_pr148_blatt.png`.
- PR 150, pixel / hoodie_ziehen (`gesten_welt_4.gd:27`): Stoffzipfel wird in den Bildern 7 bis 10 ein langer gerader Streifen und endet in der Aufnahme an Max' Knie. pixel / ohrfeige (`gesten_welt_3.gd:39`): Arm in den Bildern 8 und 9 ein doppelt so langer weißer Balken. Beleg: `pixel__hoodie_ziehen_pr150_blatt.png`.
- PR 152: alwin, goblin_2, grimmzahn, humbert sind im Gang 2 bis 6 px kleiner als im Stand (Zahlen in `messwerte.md`); beim Anhalten kleiner Größensprung. PR 149, max / gehen_vorn: Füße 2 bis 5 px über der Fußlinie.

## Die schwächsten zehn

1. max_kaesemann / lichtroehre_schwingen (PR 149): Brille statt Maske, alte Fassung.
2. beamter_2 / stempeln (PR 151): stempelt nicht, Stempel verschwindet.
3. modell_0815 / wischen (PR 149): Mopp klappt um, Schmierfleck in Bild 6.
4. max_kaesemann / gezogen (PR 149): zwei Zellen, Sprung.
5. faehrmann / staken (PR 151): anderer Strich als der Stand.
6. max_kaesemann / sneaker (PR 149): Umhang blinkt.
7. max_kaesemann / vom_sofa_aufstehen (PR 149): Umhang wechselt die Größe.
8. dr_werbepause / sprung (PR 148): Stern fehlt, Beine im Flug ohne Muster, Ruck am Ende.
9. gerd_glueck / rad_drehen (PR 151): liest sich als Winken.
10. faehrmann / walk (PR 152): Kittel kürzer als im Stand.

## Die besten zehn

1. beamter_1 / gaehnen (PR 148): 30 eigene Bilder, Hand, Kopf und Mund stimmen.
2. gepard / hinlegen und gepard / rennen (PR 148): flüssig, Endbild passt genau auf das Liegebild.
3. hausmeister / wischen (PR 148): Mopp, Körper und Hände arbeiten zusammen.
4. opa / suchen (PR 150): 26 Zellen, Brillenfehler von main weg.
5. max / vom_sofa_aufstehen und max / gezogen (PR 149): eigene Bilder, sauberer Anschluss.
6. kalle / entsetzt (PR 149): starke Mimik, Hände mit Fingern.
7. morphaeus / kater_halten (PR 149): bücken, greifen, hochnehmen ohne Sprung in der Mitte.
8. archimedes / zirkel (PR 151): Zirkel bleibt in der Hand, Zeigefinger klar.
9. geist / fliehen (PR 151) und deckert / seitschritt (PR 151).
10. pixel / hebel (PR 150), aegypter / schulterzucken (PR 150), zappmann / hinsetzen (PR 150), sitcom_vater / walk (PR 151).

## Nicht geprüft

- Die Szene im Spiel und der Zeitpunkt: Die Raumaufnahme spielt die Animation am Anfangsort des Abschnitts, nicht in der Szene. Ob Gerd am Rad steht, ob Pixel am Hoodie zieht, wo Max beim Schwingen steht, ist nicht belegt.
- Raum ohne brauchbare Aufnahme: aegypter / schulterzucken (PR 150, Figur außerhalb des Bilds), erzaehler / drehbuch_zurueck (PR 151, ebenso), mutter / walk (PR 151, Aufnahme zeigt die Figur nicht), goblin_2 / walk (PR 152, nur Bildrand). modell_0815 / walk (PR 149) ist mit Art „halten“ nachgeholt, also nur im Stehen (`belege/pra/modell_0815__walk_pr149_raum.png`).
- 31 Animationen, die gegen main gleich oder fast gleich sind (Morphäus 14, Opa 17), sind nicht neu bewertet; ihr Urteil steht im Bestand. Die zehn Prüfblätter von PR 153 sind nicht einzeln angesehen (bildgleich zu PR 151).
- Fassungen derselben Animation in anderen PRs (155, 160, 161, 162, 165, 171, 172) und welche davon die beste ist.
- Ob die Käsemann-Animationen aus Prolog und Welt 2 und ob modell_0815 / wischen im Spiel je gezeigt werden: nur im Code gelesen.
- morphaeus / fangen, morphaeus / ruhe_gemalt, oma / ruhe_gemalt: laut `messwerte.md` kein Aufruf im Code gefunden; ob die Engine sie auf anderem Weg nutzt, ist nicht geprüft.
- Die Tönung der Figuren im Raum (orange Haut in Welt 2, dunkle Goblins im Bergwerk) ist Raumlicht (`game/skripte/objekte/cq_raum.gd:126`, nur gelesen) und nicht bewertet.
- Ton, Text, Spielbarkeit.

Hinweis zur Arbeitskopie: `/home/user/wt/a` steht nach der nachgeholten Aufnahme abgetrennt auf `pr/149` (importiert), mit der ignorierten Datei `game/tests/_r6_animraum.gd`.
