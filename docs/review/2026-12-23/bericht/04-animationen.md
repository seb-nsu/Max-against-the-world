# Kapitel 4: Animationen

Vier Teile: der Bestand von Welt 4 und Finale auf `main` (4.1), fehlende Animationen in allen Welten (4.2), Größenverhältnisse (4.3) und, getrennt davon, die Animationen der offenen PRs 148 bis 172 (4.4).

**Wie geprüft wurde.** Für jede Animation gibt es ein Prüfblatt: alle Bilder der Folge vergrößert auf Grün, bei PRs darunter die Fassung von `main`, darunter eine Aufnahme im echten Raum mit Max daneben (aufgenommen in Godot mit `werkzeuge/_r6_animraum.gd`), dazu Messwerte (Bilder, Zeiten, Fußlinie, Höhe gegen den Stand, Unterschied von Anfang und Ende zum Stand, Sprung der Mitte, halb durchsichtige Bildpunkte, neue Farben, Aufrufstellen im Code, Platz und Skala im Raum). Sieben Prüfer haben jedes Blatt einzeln angesehen und zwei Urteile vergeben:

- **Sprite** (die Zeichnung selbst: Hände, Gesicht, Gegenstände, Proportionen, Kontur, Farben, Löcher, Anschluss an das Stand-Sprite): sauber, brauchbar, schwach.
- **Bewegung** (Ablauf, Zwischenbilder, Tempo, Anfang und Ende im Stand): rund, brauchbar, schwach.

Dazu Einbau und Größe im Raum und, bei PRs, der Vergleich mit `main`. Zu jeder Animation mit „schwach“ liegen ein GIF in Spieltempo und das verkleinerte Prüfblatt im Belegordner. Die Tabellen je Figur stehen in den Notizen: `notizen/an1.md`, `an2.md`, `an3.md` (Bestand), `pra.md`, `prb.md`, `prc.md`, `prd.md` (PRs), `fa.md` (fehlende Animationen und Größen). Die wichtigen Funde hat der Hauptprüfer an den Belegen nachgesehen, drei davon nachgerechnet oder im Spiel nachgestellt (R6-PR-201, R6-AN-304, R6-PR-302).

**Grenze der Methode.** Die Raumaufnahme zeigt die Animation am Anfangsplatz der Figur im Abschnitt, nicht in der Szene. Ob eine Geste zum gesprochenen Satz passt und ob sie in der Szene im Bild liegt, ist damit nur dort beurteilt, wo die Durchspieler es gesehen haben (Kapitel 2 und 3). Die Bewegung ist an Einzelbildern, Folge und Zeiten beurteilt; die GIFs sind erzeugt, aber nicht jedes als Film angesehen.

## 4.1 Bestand Welt 4 und Finale auf main

334 Animationen in 50 Blättern. Nicht dabei sind die Animationen, die ein offener PR ersetzt (Liste `notizen/pr-ersetzte-animationen.txt`, 338 Stück); sie stehen in 4.4.

| Teil | Animationen | Sprite sauber / brauchbar / schwach | Bewegung rund / brauchbar / schwach | ohne Bewegungsurteil |
|---|---|---|---|---|
| Welt 4, Nebenfiguren Teil 1 (20 Blätter, `an1.md`) | 105 | 79 / 23 / 3 | 12 / 76 / 4 | 13 |
| Max, Käsemann, Ente, Pilz, Testbild (`an2.md`) | 87 | 27 / 42 / 18 | 14 / 65 / 8 | 0 |
| Finale (14 Blätter) und Welt 4 Teil 2 (11 Blätter, `an3.md`) | 142 | 95 / 42 / 5 | 4 / 111 / 4 | 23 |
| Summe | 334 | 201 / 107 / 26 | 30 / 252 / 16 | 36 |

„Ohne Bewegungsurteil“ sind die Werkzeugquellen `ruhe_gemalt` und pixel_ziege `walk`, die das Spiel nicht abspielt.

**Gesamtbild.** Die Blätter sind sauber gezeichnet: keine Löcher im Stand, stabile Konturen und Farben, Hände meist lesbar. Schwach ist die Machart der Bewegung. Bei 14 der 20 Nebenfiguren aus Welt 4 besteht der Stand aus zwei Bildern mit 1 px Hub, ohne Blinzeln. Reden heißt bei zehn Figuren 4 bis 13 geänderte Bildpunkte am Mund, die im Raum bei Skala 0,7 bis 0,85 kaum zu sehen sind. Die meisten Gesten sind ein bis drei Posen mit hartem Schnitt, und in der Pose ist die Figur oft neu gezeichnet. Deshalb steht bei der Bewegung fast überall „brauchbar“ und nur 30-mal „rund“. Gut sind die Folgen aus dem Teile-Rig oder mit vielen Zellen. Max' Stand, Reden und Gang sind sauber.

### Wichtigster Fund: Atmende Nebenfiguren sind im Spiel dunkler als gemalt

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-PR-201 | wichtig | Einbau, Farben | alle Räume; `game/shader/atem_schnitt.gdshader` (letzte Zeile `COLOR = farbe * COLOR;`), gesetzt in `game/skripte/objekte/cq_figur.gd` Z. 1384–1399 für jede Figur mit `atmen` in `game/daten/figuren_stand.json` (102 von 116 Einträgen) | **Jede atmende Figur wird mit dem Quadrat ihrer Farben gezeichnet.** In Godot 4 enthält `COLOR` im Fragment-Teil schon die Texturfarbe, der Shader multipliziert sie ein zweites Mal. Haut (217,174,154) wird zu (185,119,93), das Sakko des Sicherheitsmanns zu reinem Schwarz ohne Zeichnung, Brians Kittel dunkelrot statt orange. Max, Pixel und Opa atmen nicht und behalten ihre Farben; Nebenfiguren stehen deshalb dunkler und satter neben ihnen, als sie gemalt sind. Der Fehler steht seit PR 112 (10.12.) auf `main`; der Kommentar im Code („ohne Material zeichnete Godot sie heller als das Hauptbild“) beschreibt die Folge, nicht die Ursache. Gefunden vom PR-Prüfer an den Raumaufnahmen, gilt für `main`. | `belege/nachpruefung/atem_shader_sicherheitsmann_blatt_gegen_spiel.png`, `belege/prb/atem_shader_brian_blatt_gegen_raum.png`, `belege/prb/atem_shader_faehrmann_blatt_gegen_raum.png` | Im Shader nur das Alpha ändern (`COLOR.a = 0.0` in den ausgeblendeten Zeilen) und die Farbe nicht noch einmal multiplizieren. Danach alle Räume ansehen: Die Figuren werden heller, Räume mit Tönung (Spukhaus, Dorfplatz) können eine Anpassung brauchen. Screenshot-Referenzen neu aufnehmen. | **im Spiel bestätigt:** Foto aus dem Durchspiel im Empfang, Sicherheitsmann und Empfangsdame haben 0 Bildpunkte in Blattfarbe und 105 bzw. 22 in der quadrierten Farbe; Max im selben Foto 1313 in Blattfarbe |
| R6-AN-304 | wichtig | Einbau | empfang; Figur `sicherheitsmann`, Skala 0,71; Atem-Kopie in `cq_figur.gd` Z. 1496–1512, Brustlinie 93 in `figuren_stand.json` | **Beim Atmen geht eine 1 px hohe durchsichtige Naht quer durch die Brust.** Das Gelb der Aufzugtür scheint durch das schwarze Sakko, immer in der Phase mit gehobener Brust. Vermutlich Rundung bei gebrochener Skala: Kopie und Schnittkante treffen nicht dieselbe Bildschirmzeile. Bei anderen Figuren vor dunklem Grund oder hinter anderen nicht sicher zu sehen. | `belege/nachpruefung/atem_naht_sicherheitsmann_vier_fotos.png`, `belege/an3/sicherheitsmann_idle_naht_raum_x4.png` | Kopie zwei Zeilen überlappen lassen oder ihre Lage auf ganze Bildschirmpunkte runden; danach alle atmenden Figuren mit Skala unter 1 vor hellem Grund ansehen. | **im Spiel bestätigt:** acht Fotos im Abstand von 0,4 s im Empfang, die Naht ist in zwei davon zu sehen |

### Animationen mit Urteil „schwach“ (GIF im Belegordner)

| Figur / Animation | Sprite | Bewegung | Wo im Spiel | Warum | GIF |
|---|---|---|---|---|---|
| kommissar / `reden_finger` | schwach | schwach | Sitcom-Küche, `gesten_welt_4.gd:52` | zeigt dieselbe Haltung wie der Stand, sichtbar ist nur das Umspringen der Zeichnung (R6-AN-107) | `belege/an1/kommissar__reden_finger_main.gif` |
| opa / `werkbank` | sauber | schwach | Dachboden, erste Szene des Spiels | fünf Posen in 1,2 s, Opa zappelt (R6-AN-110) | `belege/an1/opa__werkbank_main.gif` |
| fledermann_kopfueber / `laken_werfen` | schwach | brauchbar | Kapitolis, `gesten_welt_4.gd:98` | Laken am Zellenrand abgeschnitten (R6-AN-105) | `belege/an1/fledermann_kopfueber__laken_werfen_main.gif` |
| fledermann_kopfueber / `reden_finger` | brauchbar | schwach | Kapitolis | Finger als 8-px-Fleck im schwarzen Mantel (Nr 1236, weiterhin offen) | `belege/an1/fledermann_kopfueber__reden_finger_main.gif` |
| pixel / `schieben` | schwach | schwach | nie aufgerufen | abgeschnittene Pose (Nr 798) | `belege/an1/pixel__schieben_main.gif` |
| max / `melken` | schwach | schwach | Welt 1, Schmiede | Gesicht in jeder Zelle anders (R6-AN-205) | `belege/an2/max__melken_main.gif` |
| max / `teig_gesicht` | schwach | brauchbar | Finale, `gesten_finale.gd:21` | Gesicht nicht zu lesen, Teig braun wie die Haare (R6-AN-206) | `belege/an2/max__teig_gesicht_main.gif` |
| max / `katapult` | brauchbar | schwach | Welt 2 | neun gleiche Flugbilder (extern 809, weiterhin offen) | `belege/an2/max__katapult_main.gif` |
| max / `treppe_ab_walk` | brauchbar | schwach | Treppen, `cq_raum.gd:188` | Beine als Block, 14 px über der Linie (extern 822, weiterhin offen) | `belege/an2/max__treppe_ab_walk_main.gif` |
| max / `kapsel_aufstehen`, `kapsel_hinlegen` | schwach | brauchbar | nie aufgerufen | Altfassung | `belege/an2/max__kapsel_*_main.gif` |
| max_kaesemann / `talk_hand` | schwach | brauchbar | Comic-Kanal, jede Redegeste | Maske in einer Zelle halb (R6-AN-201) | `belege/an2/max_kaesemann__talk_hand_main.gif` |
| max_kaesemann / `gehen_vorn` | schwach | schwach | Comic-Kanal, Gang zum Spieler | gelbe Brille statt Maske, Umhang nur Zipfel (R6-AN-202) | `belege/an2/max_kaesemann__gehen_vorn_main.gif` |
| max_kaesemann / `heisser_sand`, `speer`, `diskus`, `melken`, `katapult`, `bohne`, `zeitlupe`, `teig_gesicht`, `wenden`, `treppe_ab_walk`, `kapsel_*` | schwach | brauchbar bis schwach | laufen im Kostüm nicht (nur gelesen) | Umhang verschwindet oder wird zur Platte, Maske fehlt (R6-AN-204) | je `belege/an2/max_kaesemann__<name>_main.gif` |
| max_pilz / `gehen_vorn` | brauchbar | schwach | Welt 1 | extern 908, weiterhin offen | `belege/an2/max_pilz__gehen_vorn_blatt.png` |
| kalle / `kabel` | schwach | brauchbar | Welt 3, `gesten_welt_3.gd:73` | drei Maßstäbe in einer Folge (R6-AN-302) | `belege/an3/kalle__kabel.gif` |
| waldemar / `musical`, `fussbad` | schwach | brauchbar | Welt 1 | flackert zwischen zwei Zeichenarten (extern 951, 952, weiterhin offen), Schlitz im Zuber | `belege/an3/waldemar__musical.gif`, `waldemar__fussbad.gif` |
| zeldina / `kiste_schwert` | schwach | brauchbar | Welt 1, Ruhe-Geste alle 20 bis 40 s | Kopf pumpt, Gesicht wechselt die Ansicht (A-04, weiterhin offen) | `belege/an3/zeldina__kiste_schwert.gif` |
| modell_0815 / `arm_drehen`, `rede_geste` | schwach / brauchbar | brauchbar / schwach | nie aufgerufen | Nr 1391, 1350, 1370, 1371 | `belege/an3/modell_0815__*.gif` |
| sitcom_mutter / `reden_huefte` | brauchbar | schwach | Sitcom-Küche | als Geste nicht zu erkennen (Nr 1340, 1216, weiterhin offen) | `belege/an3/sitcom_mutter__reden_huefte.gif` |
| zappmann / `sitzen` | sauber | schwach | Studio, ganze Kampfszene | ein Bild für Ruhe und Reden (R6-AN-305) | `belege/an3/zappmann__sitzen.gif` |
| zappmann / `fernbedienung` | brauchbar | schwach | Studio | zwei gute Bilder, dazwischen 30 px Sprung (Nr 1222, 1311, weiterhin offen) | `belege/an3/zappmann__fernbedienung.gif` |

### Neue Funde im Bestand

Zeilenangaben ohne Pfad meinen `game/skripte/`. „Nr“ und „extern“ sind Nummern der Prüfung vom 11.12. (`ALLE_FUNDE.csv`).

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-AN-105 | wichtig | Sprite | kapitolis; fledermann_kopfueber `laken_werfen`, `gesten_welt_4.gd:98` (`W4_KAPI_FLE_0350`) | Das geworfene Laken ist in zwei Zellen am Zellenrand gerade abgeschnitten (links 34 und 27, unten 43 und 39 Bildpunkte auf dem Rand), die Beine stoßen oben an. Das Laken ist das einzige Helle an der schwarzen Figur. | `belege/an1/fledermann_laken_zellenrand.png`, GIF | Zelle vergrößern und das Laken ganz zeichnen | am Beleg angesehen |
| R6-AN-107 | wichtig | Bewegung | sitcom_kueche; kommissar `reden_finger`, `gesten_welt_4.gd:52` | Die Geste „Finger erhoben“ zeigt die Haltung des Stands, in dem der Finger schon oben ist. Zu sehen ist 0,6 s lang ein Wechsel der Zeichnung (fleckiger Mantel, Zigarre fast weg, 2 px kürzer). | `belege/an1/kommissar_stand_gegen_reden_finger.png`, GIF | Eintrag aus der Gestentabelle nehmen oder eine echte zweite Pose | am Beleg angesehen |
| R6-AN-110 | wichtig | Tempo | Dachboden (Prolog); opa `werkbank`, `game/rooms/dachboden/room_dachboden.gd:113`, `:131`, `:378`, `:695`, `:1161` | Fünf gute Einzelposen als Schleife von 1,2 s: Kopfkratzen und Brillengriff stehen je 0,12 s, dazwischen springt der Arm. Opa zappelt in der ersten Szene des Spiels. | `belege/an1/opa__werkbank_main.gif` | Nur die Folge ändern: Schrauben sechs- bis achtmal im Wechsel mit 180 ms, dann je einmal Kopfkratzen und Blick aufs Gerät, je 0,6 s | am Beleg angesehen |
| R6-AN-201 | wichtig | Sprite | Comic-Kanal; max_kaesemann `talk_hand` Zelle 2; `gesten_einsatz.gd:515`, `:516`, `:531`–`:535` | Dreht Max das Gesicht zum Spieler, bleibt von der Maske ein gelbes Rechteck über einem Auge (27 statt 59 gelbe Bildpunkte), ohne Band. Die Maske flackert bei jeder Redegeste. | `belege/an2/maske_fehlstellen.png`, GIF | In `tools/grafik_w4/kaesemann.py` die Maske für diese Zelle wie in `kopf_kratzen` setzen, Blatt neu erzeugen | am Beleg angesehen |
| R6-AN-202 | wichtig | Sprite, Bewegung | Comic-Kanal; max_kaesemann `gehen_vorn`, alle 8 Zellen; `objekte/cq_figur.gd:636`, `:648` | Von vorn ist die Maske ein dünner gelber Rahmen um beide Augen (liest sich als Brille), der Umhang ein Streifen an der Hüfte. Die Beine sind die alte Fassung (extern 1259, 799, weiterhin offen). Die offenen PRs ersetzen nur die Max-Fassung. | `belege/an2/max_kaesemann__gehen_vorn_blatt.png`, GIF | Nach dem Merge der neuen Max-Fassung das Käsemann-Blatt neu erzeugen, Frontmaske gefüllt | am Beleg angesehen |
| R6-AN-205 | wichtig | Sprite, Bewegung | Welt 1, Schmiede; max `melken`; `game/characters/schmiede_ziege/character_schmiede_ziege.gd:87`, `:91` | Grinsen, gefletschte Zähne, Profil, brauner Fleck wie ein Schnurrbart: Bei 140 ms je Bild flackert das Gesicht. Dazu die bekannten Posenwechsel (extern 832, weiterhin offen). | `belege/an2/max_melken_gesichter.png`, GIF | Ein Gesicht festlegen und in alle Zellen einsetzen; Schleife auf die vier Zellen der Hocke kürzen | am Beleg angesehen |
| R6-AN-206 | wichtig | Sprite | Finale, Dachboden; max `teig_gesicht`, `gesten_finale.gd:21` (`FI_RAET_NAR_0350`) | Ab Zelle 4 kein Auge und kein Mund, der Teig ist braun wie die Haare und hängt wie ein Bart, die Hände sind dunkle Klumpen. 1,9 s Stillstand, endet nicht im Stand. | `belege/an2/max_teig_gesicht_zellen.png`, GIF | Teig hell, ein Auge frei lassen, Folge auf rund 10 Zellen kürzen | am Beleg angesehen |
| R6-AN-302 | wichtig | Sprite | Welt 3; kalle `kabel`, `gesten_welt_3.gd:73` | Kopf und Oberkörper sind in Zelle 0 rund 1,3-mal so groß wie im Stand; in 3,6 s wechselt der Maßstab zweimal. | `belege/an3/kalle__kabel_zellen_0_6_2_3.png`, GIF | Zellen 0 und 5 auf die Kopfgröße des Stands bringen | am Beleg angesehen |
| R6-AN-305 | wichtig | Bewegung | zappmanns_studio; `welt_4.gd:819–823` (`talk_animation` und `idle_animation` = `sitzen`, ein Bild) | Solange Zappmann auf dem Sofa sitzt, steht bei jeder Zeile ohne eigene Geste ein einziges Bild: kein Atem, kein Mund. Das ist seine Hauptszene. | `belege/an3/zappmann__sitzen_pruefblatt.png` | Aus dem Sitzbild eine Redefolge mit drei bis vier Mundstufen bauen und als `talk_animation` setzen | nur gelesen (Blatt und Skript), im Spiel nicht nachgestellt |
| R6-AN-101, R6-AN-301 | kosmetisch | Einbau | `reden_pose` in fast allen Blättern, `talk_alt` bei sieben Figuren, `massband` (oma, zeldina_finale), drei Gesten von modell_0815, Blatt `kalle_ohne_laptop` | 14 von 105 und 34 von 119 Folgen ruft kein Code auf. Die ungenutzte `reden_pose` hat Kopfnicken und offenen Mund, während das gespielte `talk` kaum zu sehen ist. | Tabellen in `an1.md`, `an3.md` | Je Folge entscheiden: `reden_pose` in zwei bis drei langen Zeilen je Figur einsetzen oder aus dem Blatt nehmen | nein |
| R6-AN-102 | kosmetisch | Bewegung | empfang; empfangsdame `talk` | Sie redet hinter der starren Kaugummiblase. | Prüfblatt | Blase in den Redezellen weglassen | nein |
| R6-AN-103 | kosmetisch | Gegenstand | savanne; erzaehler `drehbuch_suchen`, `gesten_welt_4.gd:61`, Warte-Geste `:173` | Das Heft klemmt vor und nach dem Suchen unter dem Arm (Nr 1229, weiterhin offen); neu: Er sucht es auch als Warte-Geste alle 20 bis 40 s. | `belege/an1/erzaehler_heft_und_suchen.png` | Warte-Geste streichen oder ein Blatt ohne Heft | nein |
| R6-AN-104 | kosmetisch | Größe | savanne; flamingos (290,306), Skala 0,70 | Die Flamingos messen 59 px, die sitzende Hyäne davor 95 und verdeckt den linken Vogel halb. | `belege/an1/savanne_flamingos_groesse.png` | Skala 0,9 bis 1,0 und 30 px nach rechts | nein |
| R6-AN-106 | kosmetisch | Löcher | gluecksrad; gerd_glueck `blister`, `laecheln_einfrieren`, `reden_arme` | Durchsichtige Bildpunkte im Jackett (bis 208 je Zelle), blitzen vor dem rosa Vorhang (Nr 1194, weiterhin offen; `winken` ist sauber). | `belege/an1/gerd_loecher_magenta.png` | mit der Jackettfarbe füllen | nein |
| R6-AN-108 | kosmetisch | Anschluss | savanne; kommissar `notieren`, `notizbuch_zu` | Der Stand hält das Buch vor der Brust, die Geste beginnt mit Händen in den Taschen und holt ein Buch heraus. | Prüfblatt | Folge mit der Buch-Pose beginnen und enden lassen | nein |
| R6-AN-109 | kosmetisch | Loch | savanne; loewe `sprung_krone` Zelle 1 | Auge durchsichtig (17 Bildpunkte), 0,2 s. | `belege/an1/loewe_sprung_zelle1_auge.png` | füllen | nein |
| R6-AN-203 | kosmetisch | Sprite | Comic-Kanal; max_kaesemann `benutzen` Zelle 5 | Maske rutscht 7 px auf die Stirn, Umhang schrumpft beim Einstieg. | `belege/an2/maske_fehlstellen.png` | Maskenanker korrigieren | nein |
| R6-AN-204 | kosmetisch | Bestand | `game/grafik/figuren/max_kaesemann.png`, `tools/grafik_w4/kaesemann.py`; Kostüm nur laut `welt_4.gd:797–805` | 35 der 46 Käsemann-Folgen gehören zu Szenen, in denen Max das Kostüm nicht trägt; genau dort liegen die kaputten Umhänge und fehlenden Masken. Die Umhangfehler sind entschieden („nicht umsetzen“), die Maskenstellen sind neu. | je GIF in `belege/an2/` | Nicht reparieren, sondern das Blatt nur aus den Folgen erzeugen, die im Comic-Kanal laufen können | nein (Reichweite des Kostüms nur gelesen) |
| R6-AN-207 | kosmetisch | Gegenstand | Welt 2; max `diskus` | Der Diskus wechselt zwischen Zelle 3 und 4 Form und Größe. | `belege/an2/max_diskus_gegenstand.png` | Diskus aus Zelle 3 übernehmen | nein |
| R6-AN-208 | kosmetisch | Sprite | max `benutzen` (41 Aufrufstellen), `gaehnen`, `kochloeffel`, `suchlauf`, `hinsetzen` | Ab Zelle 1 eine andere Zeichnung als der Stand: kein Hosenaufschlag, flache Schuhe, Logo als Quadrat, 2 bis 3 px kleiner. Füße und Logo springen am Anfang und Ende. | `belege/an2/max_stand_gegen_geste.png` | Beim nächsten Neubau Unterkörper aus dem Stand übernehmen | nein |
| R6-AN-209 | kosmetisch | Farbe | max `zeitlupe` Zelle 5–7, `treppe_ab_walk` | Ferne Hand dunkelbraun, hinterer Schuh graubraun. | `belege/an2/max_hand_und_schuh_farbe.png` | angleichen | nein |
| R6-AN-210 | kosmetisch | Sprite | testbild; max_testbild `idle`, `welt_4.gd:941` | Grobes Gesicht, stumpfere Farben als Max, Standbild. | `belege/an2/max_testbild_idle.png` | Gesicht und Farben aus `fallen` übernehmen | nein |
| R6-AN-211, R6-AN-212 | kosmetisch | Bestand | Max-Blätter | `ruhe_gemalt` bildgleich `idle`, `walk_alt`, `kapsel_*`, `voran` ungenutzt. Die offenen PRs ersetzen zwölf Max-Folgen, die Käsemann-Gegenstücke bleiben alt. | `an2.md` | Nach dem Merge `kaesemann.py` neu laufen lassen | nein |
| R6-AN-303 | kosmetisch | Löcher | modell_0815 `reden_pose` Zelle 1 (29 px), waldemar `fussbad` Zellen 2 und 4 (67 px), zeldina `kiste_schwert` Zelle 7, zombie `ins_grab`, `aufstehen` | Durchsichtige Schlitze quer durch die Figur. | `belege/an3/modell_0815__reden_pose_schlitz_zelle1.png`, `waldemar__fussbad_heller_grund.png` | Lochprüfung der Läufe auf alle Gestenzellen ausdehnen | nein |
| R6-AN-306 | kosmetisch | Einbau | `objekte/cq_figur.gd` Z. 945 gegen Z. 1499 | Die Atem-Kopie des Oberkörpers bleibt ein Bild lang stehen, wenn eine Geste aus der Ruhe mit gehobener Brust startet. In der Aufnahme von zombie `aufstehen` stehen zwei Zombies übereinander; im Spiel folgt die Geste dort auf eine andere, ob man es sieht, ist offen. | `belege/an3/zombie_aufstehen_raumbild0_atemkopie_x2.png` | Kopie beim Start einer Geste sofort ausblenden | nein |

### Stand der früher gemeldeten Animationsfehler (Welt 4 und Finale)

Einzeln in den Tabellen der Notizen, hier die Zusammenfassung.

- **Erledigt gesehen:** Nr 1190 (Laken löst sich von der Hand), 1192 (Geist, Schnittkante), 1247 (Kommissar schreibt), 1150 (Hologramm), 1295 (Nashorn, Konturen), 1241 und 1194 für Gerds `winken`, 1200 zum Teil (Löwe landet), 813, 840, 895, 866, 1286, 1108 (Ente neu gebaut), 1301, 1413, 911, R5-AN-04 (Kiste in `hinsetzen`), R5-AN-11, R5-AN-52 (nur gelesen), R5-AN-57 (Gleichtakt beim Atmen ist weg).
- **Weiterhin offen** (Auswahl, alle auf `main` noch zu sehen): Nr 1229, 1188 zum Teil, 1314, 1234, 1315, 1235, 1236, 1194 (drei Gesten), 1242, 1319, 1245, 1321, 1243, 1316, 1317, 888, 798; extern 804, 809, 821, 822, 831, 832, 834, 835, 836, 839, 857, 859, 862, 863, 878, 879, 880, 908, 1272; 951, 952, 1312, 1222, 1311, 1340, 1216, 1391, 1350, 1370, 1371, 1082, 1059, 915, 1090, 1057; A-04, A-07, W3-15, R5-AN-05, R5-AN-06, R5-AN-68. Die Umhangfunde 1201 bis 1215 und 1287 sind entschieden („nicht umsetzen“) und unverändert.

### Die besten zehn im Bestand

1. pixel / `vom_schrank_fallen` (18 Zellen, flüssig, komisch)
2. pixel / `idle` (atmet, blinzelt, zuckt mit dem Ohr)
3. flimmer / `ploppen`, `kichern`, `flackern`
4. zappmann / `aufstehen` (32 Zellen, Gewicht stimmt, endet bildgleich im Stand)
5. gerd_glueck / `winken` (sauberes Rig)
6. zeldina / `reden_pose` (Hand und Mund gehen zusammen)
7. sicherheitsmann / `seitschritt`
8. max / Stand, Reden, `walk`, `vom_boden_aufstehen`, `kopf_kratzen`
9. erzaehler / `drehbuch_suchen` (19 Zellen Schauspiel; schwach nur am Anschluss)
10. zeldina_finale / `zauberstab_einsetzen`, mutter / `liste_lesen`, toadi / `auf_max_zeigen`

## 4.2 Wo fehlt eine Animation? (alle Welten)

Geprüft am Code: alle 234 Erzählerzeilen mit dem Code um ihre Aufrufstelle, alle 128 Übergaben (`Spiel.geben`, `Spiel.abgeben`), die Gesten- und Effekt-Tabellen und die zustandsabhängigen Bilder im Layout. **Alles in diesem Teil ist „nur gelesen“:** Gemeldet ist, wo laut Code an der Zeile nichts gespielt wird. Welt 4 und Finale sind zusätzlich in den Durchspielen gesehen (Kapitel 2 und 3).

**Stand der 19 Stellen vom 21.11.:** 15 sind inzwischen im Code angelegt (Abreise durch den Zapp-O-Mat, Landung Welt 3, Stadionlauf, Ziegen über die Brücke, Kaugummiblase, M.U.T.T.I. mit Dampf, Bohnenranke, Déjà-vu, Morphäus fängt Pixel, Humberts Rückkehr und weitere). Weiterhin offen: Verneigen des Gefolges (R6-FA-05), Sandalen beim Stadionlauf (R6-FA-06), Fahrt der Fähre. Nicht nachgesehen: Opas Nachricht in Welt 3.

### Top 10 fehlende Animationen über alle Welten

| Rang | Stelle | Was fehlt | Nummer | Neue Bilder |
|---|---|---|---|---|
| 1 | Welt 4, Fondue-Fabrik: Sturz in den Bottich (`W4_FABR_NAR_0270`, `welt_4.gd:2264`) | Max, Käse und Pixel fallen nicht; nur eine Einblendung am Deckel | R6-W4-215 | 4 bis 6; max_kaesemann `voran` liegt ungenutzt im Blatt |
| 2 | Welt 2, Thronsaal: Brennspiegel-Wunder (`W2_DUEL_NAR_0260`, `welt_2.gd:1257`) | Lichtstrahl, Blitz, Hofkater fällt vom Kissen: nur Text | R6-FA-04 | 5 (Hofkater), Strahl per Tween |
| 3 | Finale, Supermarkt: „Max geht hinein“ (`FI_SUPM_NAR_0090`, `finale.gd:1285`) | Max bleibt vor der Tür stehen, letzte Handlung des Spiels | R6-FI-07 | 0 |
| 4 | Welt 4, Studio: Albtraum auf dem Sofa (`W4_STUD_NAR_0100`, `welt_4.gd:2469`) | vier Sätze ohne Bild | R6-W4-215 | 1 Einblendung |
| 5 | Welt 4, Savanne: Abführung der Hyäne | spielt außerhalb des Bildes | R6-W4-108 | 0 (Kamera) |
| 6 | Welt 1, Abstellkammern: Smaugi gibt das Ei (`W1_SMAU_SMA_0620`, `room_abstellkammern.gd:112–126`) | Das Ziel der ganzen Welt wechselt ohne Geste den Besitzer | R6-FA-01 | 0 bis 6 |
| 7 | Welt 2, Thronsaal: Das Gefolge verneigt sich (`W2_DUEL_NAR_0280`, `welt_2.gd:1278`) | niemand verneigt sich; Sobeks `verbeugen` liegt ungenutzt im Blatt | R6-FA-05 (weiterhin offen) | 0 bis 6 |
| 8 | Welt 2, Stadion: Die Sandalen schießen in den Himmel (`W2_TAG1_NAR_0080`, `0100`, `welt_2.gd:1816`, `1821`) | kein Prop; begründet das Sandalen-Rätsel | R6-FA-06 (weiterhin offen) | 1 Prop |
| 9 | Welt 4, Friedhof: sechs tanzende Zombies | im Raum steht einer | R6-W4-109 | Kopien der vorhandenen Figur |
| 10 | Welt 4, Empfang: Pause, Max geht zwischen den Wachen durch (`W4_EMPF_NAR_0200`, `welt_4.gd:1354`) | kein Gang, kein Einfrieren | R6-W4-215 | 0 |

Sechs der zehn brauchen kein oder höchstens ein neues Bild.

### Alle Funde zu fehlenden Animationen

| Nr. | Priorität | Raum | Fundstelle | Laut Text | Was der Code spielt | Vorschlag |
|---|---|---|---|---|---|---|
| R6-FA-01 | wichtig | Welt 1, Abstellkammern | `W1_SMAU_SMA_0620`, `room_abstellkammern.gd:112–126` | Smaugi: „Nimm das Ei. Es war nie meins.“ | `schniefen` als Redebewegung, dann `Spiel.geben("Drachenei")` ohne Geste | Smaugi schiebt das Ei mit der Schnauze vor, Max `aufheben` |
| R6-FA-02 | kosmetisch | Welt 1, Dorfplatz | `hotspot_brunnen.gd:84–89` | Münze in den Brunnen, Brunnen gibt die Bohne | hingehen, dann Tausch ohne Geste | Max `benutzen`, Münze als Prop im Bogen, Platscher |
| R6-FA-03 | kosmetisch | Welt 1, Luftschloss | `W1_LUFT_NAR_0510` | „Pixel öffnet den Mund. Es kommt nichts.“ | nichts | Pixel `entsetzt` (vorhanden) |
| R6-FA-04 | wichtig | Welt 2, Thronsaal Ramses | `W2_DUEL_NAR_0260`, `welt_2.gd:1257` | Lichtstrahl, weißer Blitz, Hofkater fällt vom Kissen | nur Text; das Kaugummi-Wunder daneben hat eine Animation | Strahl per Tween, Bildblitz, Hofkater 5 Bilder |
| R6-FA-05 | wichtig, weiterhin offen | Welt 2, Thronsaal Ramses | `W2_DUEL_NAR_0280`, `welt_2.gd:1278` | Schreiber, Fächerwedler, Diener und Sobek verneigen sich vor Pixel | nur Text | Sobeks `verbeugen` an die Zeile hängen, Schreiber und Fächerwedler je 3 Bilder |
| R6-FA-06 | wichtig, weiterhin offen | Welt 2, Stadion | `W2_TAG1_NAR_0080`, `0100`, `welt_2.gd:1816`, `1821` | Die Sandalen schießen in den Himmel | Lauf ist da, Sandalen nicht | zwei Props mit `_flug` |
| R6-FA-07 | kosmetisch | Welt 2, Startbüro | `W2_BUER_NAR_0420`, `welt_2.gd:1409` | Die Socke wirbelt durch den Formularberg | nur Text | Staubwolke, Beamter 1 `eindoesen` |
| R6-FA-08 | kosmetisch | Welt 2, Agora | `W2_AGOR_NAR_0500`, `welt_2.gd:2507–2518` | Pixel steigt in die Tonne | nur Text | Pixel springt zur Tonne, ausblenden, Tonne wackelt |
| R6-FA-09 | kosmetisch | Welt 2, Agora | `W2_SAND_NAR_0250`, `welt_2.gd:2190` | Die Menge drängt heran, ein Kind gibt den Setzling | nur Text und Übergabe | Touristen zwei Schritte, Max `aufheben` |
| R6-FA-10 | kosmetisch | Welt 2, Nil-Delta | `W2_NIL_NAR_0110`, `welt_2.gd:663` | Ein Krokodil hebt den Kopf | nur Klang | 4 Bilder für `sobek` |
| R6-FA-11 | kosmetisch | Welt 2, Stadion | `W2_RING_NAR_0230`, `welt_2.gd:2843` | Cicero an, auf, hinter der Mauer | Minispiel schon geschlossen | vor dem Schließen im Minispiel spielen |
| R6-FA-12 | kosmetisch | Welt 3, Küche des Orakels | `W3_KUCH_NAR_0200` | Sparschwein rutscht aus der Hand | nur der Hintergrundwechsel danach | Max `benutzen`, Klirren, Wackeln |
| R6-FA-13 | kosmetisch | Welt 3, Bürotür, Turm, Testkammer 1, Kern | `welt_3.gd:33`, `:64`, `:90`, `:187` | Wirkung eines Tauschs („Die Tür springt auf“) | Bildwechsel erst nach dem Text | dieselbe Lösung wie in Kammer 2 und 3 (`welt_3.gd:2068–2073`) |
| R6-FA-14 | kosmetisch | Welt 3, Küche des Orakels | `W3_KUCH_NAR_0610`, `welt_3.gd:2176` | Die Tür der Kuckucksuhr klappt auf | nur Text | 2 Bilder als Einblendung |
| R6-FA-15 | kosmetisch | Welt 4, Studio | `W4_STUD_NAR_0200`, `welt_4.gd:2501` | Pause: alles friert ein, nur Zappmann blinzelt | Ambiente und Ruhe-Schleifen laufen weiter | für die Zeile anhalten, Zappmann `starren` |
| R6-FA-16 | kosmetisch | Welt 4, Friedhof | `W4_FRIE_NAR_0340`, `welt_4.gd:1893–1896` | „Das Gittertor schwingt auf.“ | Tor wechselt hart nach dem Satz | überblenden oder 3 Bilder |
| R6-FA-17 | kosmetisch | Welt 4, Testbild | `W4_TEST_NAR_0320`, `welt_4.gd:1456` | Balken rasten ein, Glitzerlicht | nur Text | vorhandenes Glitzern bildfüllend für 1 s |
| R6-FA-18 | kosmetisch | Welt 4, Werbespot-Set | `W4_WERB_NAR_0320`, `0360`, `welt_4.gd:2369`, `2374` | „Der Mini-Comic spielt ab …“ | nur Text | die drei Panels nacheinander groß einblenden |
| R6-FA-19 | kosmetisch | Zwischenspiel 2, Dachboden | `ZS2_DACH_NAR_0090`, `room_dachboden.gd:969–970` | Staubwolke, Pixel niest | Staubwolke ja, Niesen nein (`niesen` ist im Blatt) | ein Tabelleneintrag |
| R6-FA-20 | kosmetisch | Zwischenspiel 3, Dachboden | `ZS3_DACH_NAR_0170`, `room_dachboden.gd:833` | Opa verschluckt sich | nichts | Opa `panik` kurz |
| R6-FA-21 | kosmetisch | Finale, Dachboden | `FI_AUFL_NAR_0010`, `0030`, `finale.gd:939–960` | Lampen gehen nacheinander aus, die Nadel fällt, der Löffel fällt aus der Tür | Zustand wechselt hart, bevor der Erzähler spricht | Zustand in drei Schritten zur Zeile setzen |
| R6-FA-22 | kosmetisch | Finale, Dachboden | `FI_AUFL_NAR_0520`, `finale.gd:987` | Pixel macht sein entsetztes Gesicht | Oma `keks_beissen`, Pixel nichts | ein Tabelleneintrag (`entsetzt` ist vorhanden) |

Ohne eigene Nummer: Pixel sitzt nicht auf dem Kapselrand (`W3_BAS_NAR_0010`, weiterhin offen vom 21.11.); der Teig als Nachrichtensprecher im Ofenfenster (`FI_RAET_NAR_0310`); die goldene Krone der Hyäne hat kein Bild (`W4_VERH_NAR_0360`; PR 170 bringt dazu neue Folgen, ob die Krone dort rollt, ist offen).

**Vorhanden, aber nie abgespielt** (ohne 85-mal `ruhe_gemalt`): sobek_land `verbeugen`, sobek `faehre_ziehen`, pixel `tragen` (passt zur Zelle im Maul im Finale, R6-FI-21) und `schieben`, morphaeus `fangen`, oma und zeldina_finale `massband`, max und max_kaesemann `kapsel_aufstehen`, `kapsel_hinlegen`, max_kaesemann `voran`, schmied `abschrecken`, `blasebalg`, `ins_feuer`, `zum_amboss` (bewusst), xxl_ziege `kauen`, cicero `redegesten`, wonder_wilma `joggen`.

## 4.3 Größenverhältnisse der Figuren zueinander und zum Hintergrund

Welt 4 und Finale sind im Spiel gemessen (Kapitel 2 und 3). Für alle Welten hat ein Prüfer 55 Referenzaufnahmen angesehen und 55 Räume aus Layout und Blatt gerechnet (`werkzeuge/fa_groessen.py`).

- **Menschen untereinander stimmen.** Kein Erwachsener weicht mehr als 15 % vom plausiblen Maß ab. An der oberen Grenze liegen Leonidas, der Sicherheitsmann und Super-Siegfried, alle drei als Hünen gezeichnet.
- **Füße:** In den 55 Aufnahmen steht keine Figur sichtbar in der Luft oder im Boden. Im Spiel gesehen: Fledermann schwebt im Werbespot-Set (R6-W4-207).
- **Pixel** misst sitzend 53 bis 57 px neben einem Max von 160 bis 175 px. Für eine Katze ist das rund ein Viertel zu groß, aber in jedem Raum gleich und gut lesbar; kein Fund.
- **Deutliche Größenfehler** (in Kapitel 2 und 3 belegt): Max vor dem Supermarkt 1,45-mal so hoch wie die Tür (R6-FI-08, wichtig), Nashorn reicht Max bis zur Hüfte (R6-W4-112, wichtig), rote Türen der Fondue-Fabrik (R6-W4-219), Geist 60 px (R6-W4-226), Flamingos (R6-AN-104), Wohnzimmertür (R6-FI-27).

| Nr. | Priorität | Fundstelle | Beschreibung | Beleg | Vorschlag |
|---|---|---|---|---|---|
| R6-GR-01 | kosmetisch | Welt 3, stadtstrasse; `tools/layout/welt-3.yaml` (`tiefe 0.565`) | Die Haustüren sind rund 103 px hoch, Max misst am hinteren Gehweg 105 px, Schmidt 114: Ein Erwachsener passt nicht hindurch. | `belege/fa/stadtstrasse_tueren_gegen_max.png` | `tiefe` auf etwa 0,48 oder den hinteren Gehweg aus dem Laufbereich nehmen |
| R6-GR-02 | kosmetisch | Welt 1, dorfplatz; Haus mit der runden Tür | Tür rund 75 px, Max davor 73 bis 77. Für ein Hexenhäuschen vertretbar. | `belege/fa/dorfplatz_runde_tuer_gegen_max.png` | lassen oder Skala von 0,72 auf 0,65 |
| R6-GR-03 | kosmetisch | Welt 4, werbespot_set; Hintergrund | Der Regiestuhl ist 151 px hoch, Max daneben 155: Die Lehne reicht ihm bis zur Stirn. | `belege/fa/werbespot_regiestuhl_gegen_max.png` | Stuhl auf etwa 105 px |
| R6-GR-04 | kosmetisch | Welt 1, turmkeller; `zauberbesen` | Die fegenden Besen sind 66 bis 78 px hoch, Max 140 bis 170. Der Erzähler lässt einen solchen Besen Max wegfegen. | `belege/fa/turmkeller_besen_gegen_max.png` | Besen auf das 1,4-Fache |
| R6-GR-05 | kosmetisch | `docs/welten/welt-1.yaml` bis `welt-4.yaml`, Spalte `groesse_px` | Die Tabelle, die laut `00-aufbau.md` die Größe besitzt, weicht bei neun Einträgen um mehr als 8 % vom Blatt ab (Nashorn 201 gegen 115, Löwe 201 gegen 129, Empfangsdame, Erzähler, Huhn, Sobek, schwarze Katze, Opa in Welt 3 und 4). | Ausgabe von `werkzeuge/fa_groessen.py` | Tabelle nachführen; beim Nashorn das Blatt an die Tabelle anpassen, das löst R6-W4-112 |

## 4.4 Animationen der offenen PRs 148 bis 172 (getrennt vom Bestand)

Alle 25 PRs waren am 23.12.2026 um 19:47 Uhr offen und nicht gemergt; `main` enthält keine dieser Animationen. Geprüft sind die Zweigspitzen vom Morgen des 23.12., am Abend nachgesehen: unverändert.

| PR | Commit | PR | Commit | PR | Commit | PR | Commit | PR | Commit |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 030ab34a | 153 | 15347021 | 158 | 528507b5 | 163 | 83358a68 | 168 | 96a0fb7d |
| 149 | 9cc6176e | 154 | 77dd7540 | 159 | 1ffc36c5 | 164 | 968927cf | 169 | 95e91079 |
| 150 | 941731d0 | 155 | 38a2cbfa | 160 | b4d6789c | 165 | 8fb707fa | 170 | 8155a323 |
| 151 | 50fa062c | 156 | 49dad006 | 161 | 19e08467 | 166 | 2f27b7e8 | 171 | 430a9d2e |
| 152 | ce16714b | 157 | 6e5ba271 | 162 | a7182763 | 167 | 87ff3b59 | 172 | 6601c775 |

428 Prüfblätter, das sind 338 verschiedene Animationen in 382 Fassungen (mehrere PRs ändern dieselbe Animation). 361 sind einzeln bewertet, 67 als bildgleich zu `main` oder zu einem anderen PR nur eingetragen.

| PRs | bewertet | Sprite sauber / brauchbar / schwach | Bewegung rund / brauchbar / schwach | gegen main besser / gleich / schlechter / neu |
|---|---|---|---|---|
| 148–153 (`pra.md`) | 80 | 60 / 16 / 4 | 57 / 17 / 3 (3 wie main) | 71 / 6 / 3 / 0 |
| 154–157, 161–165 (`prb.md`) | 134 | 78 / 54 / 2 | 103 / 29 / 2 | 106 / 28 / 0 / 0 |
| 166–172 (`prc.md`) | 94 | 46 / 37 / 11 | 65 / 20 / 9 | 63 / 11 / 7 / 13 |
| 158–160, Max' Gesten (`prd.md`) | 53 | 4 / 38 / 11 | 21 / 29 / 3 | 47 / 6 / 0 / 0 |
| Summe | 361 | 188 / 145 / 28 | 246 / 95 / 17 | 287 / 51 / 10 / 13 |

**Gesamtbild.** Die neuen Fassungen sind fast durchweg besser als `main`: mehr eigene Bilder, das Umspringen zwischen Stand und Pose ist fast überall weg, Gegenstände bleiben in der Hand, das dunkle zweite Bein der Gänge ist verschwunden. Im Raum stimmen Größe und Stand überall, wo es eine Aufnahme gibt. Was bleibt, sind Mängel am Sprite: Hände ohne Finger oder als Zacken, Gegenstände, die Form oder Hand wechseln, Köpfe in anderem Strich in einzelnen Zwischenbildern, und Stellen, an denen ein PR den Käsemann oder den Stand nicht mitgezogen hat. Schlechter als `main` sind zehn Fassungen (unten genannt). **Max' Gesten in den PRs 158 bis 160** sind flüssiger als auf `main`, aber das, was Sebastian stört, ist im heutigen Stand noch da: Der Pulli wechselt bei fast jeder Geste den Schnitt, Hände sind oft Zacken oder fehlen, Gegenstände sind kaum zu erkennen. Dieser Teil wird im Thread „Animationen für GIF-Überarbeitung auswählen“ überarbeitet; das Urteil gilt für die genannten Commits.

### Funde in den PRs

| Nr. | Priorität | Kategorie | PR und Fundstelle | Beschreibung | Beleg | Vorschlag |
|---|---|---|---|---|---|---|
| R6-PR-101 | wichtig | Sprite, Bewegung | PR 149; max_kaesemann `lichtroehre_schwingen`, `gesten_welt_4.gd:22` (Kapitolis) | Das Käsemann-Blatt hat weiter die alte Fassung mit 4 Zellen: runde Brille statt Käsemaske, das Schlagbild fehlt. Max ohne Maske hat im selben PR 26 neue Bilder. | `belege/pra/max_kaesemann__lichtroehre_schwingen_pr149.gif` | neue Folge mit `kaesemann.py` auf das Käsemann-Blatt umrechnen |
| R6-PR-102 | wichtig (`gezogen`), sonst kosmetisch | Sprite, Bewegung | PR 149; max_kaesemann `gezogen` (`spiel.gd:1803`), `sneaker`, `vom_sofa_aufstehen` | Käsemann nicht nachgezogen: `gezogen` nur 2 Zellen mit 72 px Sprung, bei `sneaker` blinkt der Umhang. | `belege/pra/max_kaesemann__gezogen_pr149.gif`, `…sneaker…` | `gezogen` neu umrechnen, die anderen vom Käsemann-Blatt nehmen |
| R6-PR-103 | wichtig | Gegenstand | PR 149; modell_0815 `wischen` | Der Mopp klappt bei Start und Ende um, in Bild 6 ist der Moppkopf ein brauner Fleck vor der Brust. | `belege/pra/modell_0815__wischen_pr149.gif` | Fassung aus PR 148 nehmen (16 Zellen, sauber) |
| R6-PR-104 | wichtig | Bewegung, Gegenstand | PR 151; beamter_2 `stempeln`, `gesten_welt_2.gd:57`, `:59` | Nur noch 7 Bilder in 0,98 s: Der Arm streckt sich nach vorn, der Stempel geht nie auf den Tisch. Schlechter als `main` (dort Ausholen, Aufdrücken, Anhauchen in 4,4 s). | `belege/pra/beamter_2__stempeln_pr151.gif` | Stempel nach unten führen, Dauer um 2 s |
| R6-PR-105 | wichtig (`staken`), kosmetisch (`walk`) | Sprite | PR 151 faehrmann `staken` (`gesten_welt_2.gd:25`), PR 152 faehrmann `walk` | Anderer Strich als der Stand: braune statt fast schwarze Kontur, kürzerer glatter Kittel, kürzerer Bart. PR 155 ändert den Stand des Fährmanns. | `belege/pra/faehrmann__staken_pr151.gif`, `faehrmann_hermes_stand_gegen_gang_zoom.png` | Fährmann nur zusammen mit PR 155 beurteilen und mergen |
| R6-PR-106 | kosmetisch | Gegenstand | PR 148; dr_werbepause `sprung`, `ausrutschen`, `rennen` | Der Stern auf dem Karton fehlt, Beine im Flug ohne Punktmuster, Ruck am Ende von `sprung`. | `belege/pra/dr_werbepause__sprung_pr148.gif` | Stern nachziehen; `rennen` aus PR 151 nehmen |
| R6-PR-107 | kosmetisch | Anschluss | PR 149 max `lichtroehre_schwingen`, PR 150 pixel `drehbuch_stibitzen`, PR 148 archimedes_handtuch `heureka_posen`, PR 149 morphaeus `kater_halten`, PR 151 dr_werbepause `handy_nehmen` | Folgen ohne Stand-Bild am Anfang oder Ende. | `belege/pra/` | je ein Übergangsbild |
| R6-PR-108 | kosmetisch | Hände | PR 148 archimedes `kopf_kratzen`, PR 152 kommissar `walk` Bild 0 | Faust ohne Finger beim Kratzen, verschmierte Hand. | `belege/pra/archimedes__kopf_kratzen_pr148_blatt.png` | Finger öffnen |
| R6-PR-109 | kosmetisch | Bewegung | PR 151; gerd_glueck `rad_drehen`, `gesten_welt_4.gd:34` | Liest sich als Winken; in `praesentieren` fehlt das breite Grinsen von `main`. | `belege/pra/gerd_glueck__rad_drehen_pr151.gif` | Griff ans Rad zeichnen |
| R6-PR-110 | kosmetisch | Proportion | PR 148 goblin_1 `pickel`, PR 150 pixel `hoodie_ziehen`, `ohrfeige`, PR 152 vier Gänge 2 bis 6 px kleiner als der Stand | Kleinigkeiten. | `belege/pra/` | bei Gelegenheit |
| R6-PR-202 | wichtig | Sprite | PR 154; beamter_2 `haare_richten`, `gesten_welt_2.gd:95`, `:97`, `:207` | Dunkelbrauner Arm mit braunem Ärmel am hellen Hemd, Hand als Klaue. Schon auf `main` so, in die Zwischenbilder übernommen. | `belege/prb/beamter_2__haare_richten_pr154.gif` | Arm und Hand in den Farben des Stands neu malen |
| R6-PR-203 | wichtig | Sprite, Gegenstand | PR 157; kommissar `seufzen` (`gesten_welt_4.gd:58`), `taste_geben` (`:65`, `:90`) | Zigarre und Stift fehlen in den meisten Bildern, Schnurrbart dunkelbraun statt grau. Schon auf `main` so. | `belege/prb/kommissar__seufzen_pr157.gif` | Zigarre, Stift und Schnurrbart aus dem Stand übernehmen |
| R6-PR-204 | kosmetisch | Sprite | PR 162; opa `fernbedienung_zielen`, `klein`, `walk_alt`, `werkbank` | Opas neue weiße Socken fehlen in vier Animationen und blitzen beim Wechsel. | `belege/prb/opa_socken_stand_gegen_gesten_pr162.png` | Socken nachtragen |
| R6-PR-205 | wichtig | Bewegung | PR 162 opa `fernbedienung_zielen`, `klein`; PR 165 steinmetz `meisseln`; PR 155 faehrmann `gaehnen_stab` | Vier Gesten springen weiter ohne Zwischenbild in die Pose. | `belege/prb/opa__fernbedienung_zielen_pr162.gif` und drei weitere | Opa aus PR 172 nehmen (13 und 9 Zellen), `meisseln` aus PR 167 |
| R6-PR-206 | kosmetisch | Gegenstände | PR 155 dr_werbepause `megafon`, faehrmann `muenze`; PR 156 fbi_agent `taste_geben`; PR 163 philosoph `laterne_spaehen` | Gegenstände wechseln Form oder tauchen ohne Übergang auf (Münze als brauner Klumpen, Öllampe wird Hängelaterne). | `belege/prb/gegenstaende_wechseln_sammelbeleg.png` | Gegenstand aus dem Stand übernehmen |
| R6-PR-207 | kosmetisch | Sprite | PR 156 fbi_agent `lesen`; PR 162 opa `batterie_einlegen`; PR 161 morphaeus `schulterzucken`; PR 165 steinmetz `staub_pusten`, tiro `umsehen` | Kopf in einzelnen Zwischenbildern in anderem Strich. | `belege/prb/gesicht_stilwechsel_sammelbeleg.png` | Kopf aus dem Stand einsetzen |
| R6-PR-301 | wichtig | Sprite | PR 166; touristin `faecheln_mustern`, `amphore`, `gesten_welt_2.gd:50`, `:285` | Amphore und Fächer wechseln die Hand, Kopf für zwei Bilder anders gezeichnet. | `belege/prc/touristin__faecheln_mustern_pr166.gif` | Gegenstände je einer Hand fest zuweisen |
| R6-PR-302 | wichtig | Einbau | PR 168; Blatt hermes, Zellen 23 bis 25 leer, `game/daten/figuren/hermes.json` `reden_pose_ein` mit `von: 23`; gespielt von `objekte/cq_figur.gd:1060–1067` vor `reden_pose` (`gesten_welt_2.gd:121`, `:123`, `:125`) | **Hermes wäre dort 0,72 s unsichtbar.** Der PR hat die drei Zellen geleert, die Daten zeigen weiter darauf. Vom Hauptprüfer nachgezählt: auf `main` 6622, 6520, 5851 deckende Bildpunkte, im PR 0, 0, 0. | `belege/prc/hermes__reden_pose_ein_pr168.gif` | Blatt und Daten neu erzeugen, bevor der PR gemergt wird |
| R6-PR-303 | wichtig | Sprite | PR 168; kommissar `abfuehren`, `gesten_welt_4.gd:64` | Buch, Zigarre und Gesicht wechseln ab Bild 3 weiter (Sebastians Rückmeldung vom 22.12. ist in `umsehen` behoben, hier nicht). | `belege/prc/kommissar__abfuehren_pr168.gif` | Zellen ab Bild 3 neu erzeugen |
| R6-PR-304 | wichtig (`pfeife_drehen`) | Sprite, Bewegung | PR 168; leonidas `pfeife_drehen`, `bruellen`, `dehnen` | `pfeife_drehen` hat 3 Zellen und 16 Bilder Standbild; Gestenbilder mit dunkleren Füßen und Gesicht als der korrigierte Stand. | `belege/prc/leonidas__pfeife_drehen_pr168.gif` | `pfeife_drehen` aus PR 158 nehmen (11 Zellen) und die Schuhkorrektur aus PR 168 darauf anwenden |
| R6-PR-305 | wichtig | Übergang | PR 170; loewe `krone_aufsetzen` gegen Blatt loewe_krone, `welt_4.gd:1979–1987` | Harter Stilwechsel am Ende: neuer Löwe mit rötlicher, flächiger Mähne, danach das alte Blatt mit blasser, schraffierter Mähne. Nur an Bildern verglichen. | `belege/prc/loewe__krone_aufsetzen_ende_gegen_loewe_krone_pr170.png` | loewe_krone aus dem neuen Löwen ableiten |
| R6-PR-306 | wichtig | Sprite | PR 170; max und max_kaesemann `aufheben` (`spiel.gd:1216`, `:1238`), `schulterzucken`, `zeigen` | Die Figur bläht sich auf: Rumpfbreite 62, 63, 54 gegen 49 im Stand, Hände sind Stummel, der Zeigearm ein Schlauch. Schlechter als `main`; `aufheben` läuft bei jedem Aufheben. | `belege/prc/max__aufheben_pr170.gif`, `max__schulterzucken_pr170.gif`, `max__zeigen_pr170.gif` | diese drei nicht übernehmen (main behalten) |
| R6-PR-307 | wichtig | Sprite, Bewegung | PR 171; max `aufrappeln`, `welt_2.gd:748` | Zwischen `landung` und Stand mit blauen Jeans steht das alte Sitzbild mit dunkler Hose, nur 2 Zellen. | `belege/prc/max__aufrappeln_pr171_gegen_pr149.png` | `aufrappeln` aus PR 149, `sneaker` aus PR 171 |
| R6-PR-308 | wichtig | Bewegung, Sprite | PR 172; opa `batterie_einlegen`, `dirigieren`, `ei_einsetzen`, `mehl_lachen`, `zettel_reichen`, `zuendkapsel_hoch` | Sechs Gesten bleiben Zwei-Zellen-Schnitt im alten Aussehen (rote Brille, Taschen ohne Werkzeug). | `belege/prc/opa__sechs_gesten_pr172_main_gegen_pr.png` | die sechs aus PR 162 nehmen |
| R6-PR-309 | wichtig | Sprite | PR 167; sitcom_vater `arme_hoch`, `gesten_welt_4.gd:54`, `welt_4.gd:857`, `:862` | Das Huhn verschwindet, die Arme sind überlang. | `belege/prc/sitcom_vater__arme_hoch_pr167.gif` | Huhn wie auf `main` aus dem Bild fliegen lassen, Arme kürzen |
| R6-PR-310 bis 313 | kosmetisch | Sprite, Einbau | PR 166 bis 172, Sammelfunde | Lose Bildpunkte (darunter 21 magentafarbene an Leonidas' Hose in `idle` und `talk`), Zellenrand berührt, Gegenstände ohne Übergang, Kleinigkeiten. | Prüfblätter, Liste in `prc.md` | Einzelpunkte entfernen; automatische Prüfung um „einzelne Bildpunkte abseits der Figur“ ergänzen |
| R6-PR-401 | wichtig | Sprite | PR 158, 159, 160; max und max_kaesemann, fast jede Geste | **Max' Pulli wechselt den Schnitt.** Stand: unten schmal, Hand in der Bauchtasche. Gestenbilder: gerader breiter Saum, dünner hängender Ärmel, kleinere Kapuze. Rund 550 von 2800 Bildpunkten an Rücken und Saum weichen ab, in 23 bis 36 Bildern je Folge. Im Spiel ein Ruck am Bauch beim Beginn und Ende. Nur `kaugummi` und `schlucken` behalten den Stand-Körper. | `belege/prd/pulli_stand_gegen_geste_pr158_pr160.png` | Rumpf der Gesten an den Stand angleichen oder die Hand im ersten und letzten Zwischenbild sichtbar aus der Tasche kommen lassen |
| R6-PR-402 | wichtig | Sprite (Hände) | PR 158 `haende_ansehen`, `code_sicht`, `hexenschuss`, `kopf_schuetteln`, `gedankentrick`, `hinknien_tasse`; PR 159 `mit_drachenei`, `mit_energiezelle`, `regen_wischen`, `stempel_ansehen`, `ruecken_halten`; PR 160 `tippen`, `kapsel_einsteigen`, `heldenpose` | **Hände als Zacken, Gabeln und Krallen, in mehreren Bildern ganz ohne Hand.** Bildnummern je Geste in `prd.md`. Gute Hände als Vorbild: `erklaeren`, `pastille`, `gedankentrick` ab Bild 8, `fernbedienung_druecken`. | `belege/prd/haende_gesicht_pr158.png`, `max__haende_ansehen_pr158.gif`, `max__tippen_pr160.gif` | Hände als geschlossene Form mit Handrücken malen, keine Striche von einem Bildpunkt |
| R6-PR-403 | kosmetisch | Einbau | PR 159; Blatt max_kaesemann | Zehn Gesten sind nur in max geändert, der Käsemann behält die alten Fassungen. | `belege/prd/kaesemann_alt_gegen_max_neu_pr159.png` | wie in PR 158 und 160 nachführen |
| R6-PR-404 | wichtig | Gegenstände | PR 158 `hochhalten`; PR 159 `mit_energiezelle`, `mit_drachenei`, `mit_kornsack`, `nudeln`, `stempel_ansehen`, `lichtroehre_heben`; PR 160 `goldene_fernbedienung` (17 Aufrufe, darunter `finale.gd:266`, `:453`, `welt_4.gd:2611`), `handy`, `portalgeraet`, `hinknien_dose` | **Gegenstände sind nicht zu erkennen oder sehen je Geste anders aus.** Energiezelle als orangefarbener Becher, Goldene Fernbedienung als braunschwarzer Klumpen, Portalgerät als weißer Klecks ohne rote Spitze, Drachenei wächst. Die neuen Bilder benutzen fast nur Max' eigene Farben. | `belege/prd/gegenstaende_pr158_pr159_pr160.png`, `endposen_mit_gegenstand_pr159.png` | jedem Gegenstand zwei bis drei eigene Farben aus seinem Inventarbild geben und ihn als festes Stück einsetzen |
| R6-PR-405 | kosmetisch | Sprite | PR 158; max_kaesemann `hinknien_tasse` | Umhang fehlt in 25 von 33 Bildern. | `belege/prd/max_kaesemann__hinknien_tasse_pr158_umhang.png` | Geste im Käsemann-Blatt weglassen |
| R6-PR-406 | wichtig | Sprite (Stil) | PR 160 `fernbedienung_schuetteln` (`gesten_welt_4.gd:15`), `kapsel_einsteigen`, `kapsel_aussteigen`, `hinknien_dose`; PR 159 `nudeln` | Fünf Gesten bleiben ganz oder in den Zwischenbildern im alten Strich (Frontansicht mit größerem Kopf, ohne dunkle Kontur). Fund 811 vom 11.12. weiterhin offen. | `belege/prd/alter_strich_pr160.png` | wie die übrigen Gesten neu aus dem Stand aufbauen |
| R6-PR-407 | wichtig | Sprite (Gesicht) | PR 158; max und max_kaesemann `code_sicht`, `welt_3.gd:1820`, `:1831` | Hand und Brille sind in Bild 6 bis 20 ein dunkles Knäuel, kein Auge. | `belege/prd/max__code_sicht_pr158_einzelbilder.png` | Brille als klares Stück, Hand nur an den Bügel |
| R6-PR-408 | wichtig (`heldenpose`), sonst kosmetisch | Bewegung | PR 160 `heldenpose` (`gesten_welt_4.gd:81`, `:84`); PR 158 `hexenschuss`, `haende_ansehen`, `kopf_schuetteln`; PR 159 `ruecken_halten`, `stempel_ansehen` | Gesten zeigen etwas anderes, als sie sollen: `heldenpose` benutzt die Körperbilder von `hexenschuss` (die Fassung auf `main` liest sich besser), beim Hexenschuss liegt die Hand vorn an der Hüfte statt am Rücken. | `belege/prd/max_kaesemann__heldenpose_pr160.gif` | `heldenpose` von `main` behalten |
| R6-PR-409 | kosmetisch | Sprite | PR 160 `aufrappeln`, `handy`; PR 159 `nudeln`; PR 158 maklerin `notieren` | Kleinigkeiten (graue Schuhkappen, einzelne rote Bildpunkte, Klemmbrett schrumpft). | `belege/prd/` | bei Gelegenheit |

### Welche Fassung nehmen, wenn mehrere PRs dieselbe Animation ändern

| Animation | Nehmen | Nicht nehmen | Grund |
|---|---|---|---|
| dr_werbepause `rennen` | PR 151 (bildgleich 153) | PR 148 | Stern auf dem Karton, Punktmuster durchgehend |
| modell_0815 `wischen` | PR 148 | PR 149 | kein umklappender Mopp |
| max `aufrappeln` | PR 149 | PR 171, PR 160 | 9 Zellen, blaue Jeans, beginnt im Landebild |
| max `sneaker` | PR 171 | PR 149 | 35 Zellen |
| opa `fernbedienung_zielen`, `klein` | PR 172 | PR 150, PR 162 | 13 und 9 Zellen statt 2 |
| opa `batterie_einlegen`, `dirigieren`, `ei_einsetzen`, `mehl_lachen`, `zettel_reichen`, `zuendkapsel_hoch` | PR 162 | PR 172 | 4 bis 8 Zellen im neuen Aussehen |
| leonidas `pfeife_drehen` | PR 158, dazu die Schuhkorrektur aus PR 168 | PR 168 | 11 Zellen statt Standbild |
| steinmetz `meisseln` | PR 167 | PR 165 | dort mit Zwischenbildern |
| max `aufheben`, `schulterzucken`, `zeigen` | `main` behalten | PR 170 | R6-PR-306 |
| max_kaesemann `heldenpose` | `main` behalten | PR 160 | R6-PR-408 |
| beamter_2 `stempeln` | `main` behalten, bis nachgebessert | PR 151 | R6-PR-104 |

### Einschätzung je PR

| PR | Einschätzung aus Sicht der Animationen | Vor dem Merge zu klären |
|---|---|---|
| 148 | gut (13, keine schlechter) | Stern bei Dr. Werbepause (106) |
| 149 | gut für Max, Kalle, Morphäus | Käsemann nachziehen (101, 102); `wischen` aus 148 (103) |
| 150 | gut | nichts Wichtiges |
| 151 (enthält 153) | gut | `stempeln` (104); Fährmann mit 155 zusammen ansehen (105) |
| 152 | gut (Gänge) | Fährmann wie 151 |
| 154, 155, 156, 157, 161, 163, 164 | gut, keine Fassung schlechter als `main` | alte Sprite-Fehler in den Zwischenbildern (202, 203, 206, 207) |
| 162 | gut (Oma mit neuer Tasche durchgehend) | Opa: zwei Gesten aus 172 (205), Socken (204) |
| 165 | gut | `meisseln` (205) |
| 166 | brauchbar | Touristin (301) |
| 167 | gut | `arme_hoch` (309) |
| 168 | **so nicht mergen** | Hermes unsichtbar (302); `abfuehren` (303); `pfeife_drehen` (304) |
| 169 | gut | nichts Wichtiges |
| 170 | geteilt: Hyäne, Löwe, `barfuss`, `hexenschuss_gehen` gut | drei Max-Gesten nicht übernehmen (306); Löwe mit Krone (305) |
| 171 | gut bis auf `aufrappeln` | 307 |
| 172 | gut für Oma, Pixel, zwei Opa-Gesten | sechs Opa-Gesten aus 162 (308) |
| 158, 159, 160 | in Überarbeitung; flüssiger als `main`, Sprite noch nicht gut | 401, 402, 404, 406, 407, 408 |

### Die schwächsten zehn in den PRs

1. max / `fernbedienung_schuetteln` (PR 160): Frontansicht in fremdem Strich
2. max / `aufheben`, `schulterzucken`, `zeigen` (PR 170): aufgebläht, schlechter als `main`
3. max / `code_sicht` (PR 158): Gesicht zerläuft
4. max_kaesemann / `lichtroehre_schwingen` (PR 149): Brille statt Maske
5. beamter_2 / `stempeln` (PR 151): stempelt nicht
6. max / `haende_ansehen` (PR 158) und `tippen` (PR 160): Krallenhände
7. max / `nudeln` (PR 159): alter Strich, Schale wechselt
8. hermes / `reden_pose_ein` (PR 168): leere Zellen
9. max_kaesemann / `heldenpose` (PR 160): keine Heldenpose mehr
10. modell_0815 / `wischen` (PR 149): Mopp klappt um

### Die besten zehn in den PRs

1. beamter_1 / `gaehnen` (PR 148): 30 eigene Bilder
2. gepard / `hinlegen`, `rennen` (PR 148)
3. hausmeister / `wischen` (PR 148)
4. opa / `suchen` (PR 150): 26 Zellen, Brillenfehler von `main` weg
5. max / `kaugummi` (PR 158): Körper bleibt der Stand
6. loewe / `schnauben` (PR 158)
7. max / `vom_sofa_aufstehen`, `gezogen` (PR 149)
8. kalle / `entsetzt` (PR 149): starke Mimik, Hände mit Fingern
9. max_kaesemann / `erklaeren` (PR 160): beste Hände
10. max / `sneaker` (PR 171), geist / `fliehen` (PR 151), zappmann / `hinsetzen` (PR 150)

## Nicht geprüft (Animationen)

- **Die Szene im Spiel.** Raumaufnahmen zeigen den Anfangsplatz, nicht die Szene. Ob Gerd am Rad steht, wo Max beim Schwingen der Röhre steht, ob eine Geste zum Satz passt, ist nur dort beurteilt, wo es in Kapitel 2 und 3 steht.
- **Raum ohne brauchbare Aufnahme:** im Bestand 25 Animationen aus `an1.md` (Erzähler außerhalb des Ausschnitts, Fledermann aufrecht, Opa `werkbank`, opa_hologramm, pixel_ziege, zehn Pixel-Gesten), 8 von Max und Käsemann (eine Aufnahmegruppe lief in die Zeitgrenze), Mutter, sitcom_sohn, Waldemar, Zappmann im Sitzen; in den PRs unter anderem Tourist, Touristin, alle Leonidas-Animationen, Schmidt, Zauberbesen, einzelne Gänge. Die Listen stehen am Ende jeder Notiz.
- **Gäste des Finales** (Archimedes, Ramses, Hermes, Kalle, Toadi) stehen im Finale nicht im Raum; ihre Aufnahme auf dem Dachboden ist keine Spielszene.
- **Bewegung als Film:** beurteilt an Einzelbildern, Folge und Zeiten. Pfotenrutschen bei Hyäne und Pixel braucht einen Film in Zeitlupe.
- **Bestand der Welten 1 bis 3** außerhalb der PRs: nicht Teil dieses Auftrags. Animationen dieser Welten sind nur bewertet, soweit ein PR sie ändert oder die Figur im Finale auftritt.
- **Reichweite des Käsemann-Kostüms** und die meisten Aufrufstellen: nur gelesen.
- R6-AN-305 und R6-AN-306: nicht im Spiel nachgestellt.
- 67 bildgleiche PR-Fassungen sind nicht noch einmal einzeln bewertet.
