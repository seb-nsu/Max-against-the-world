# Prüfer an1: Bestand der Animationen Welt 4 auf main (Teil 1, 20 Blätter)

Stand 23.12.2026, main f5429588. Geprüft: dr_werbepause, empfangsdame, erzaehler, fbi_agent, flamingos, fledermann, fledermann_kopfueber, flimmer, geier, geist, gepard, gerd_glueck, hyaene, kommissar, loewe, nashorn, opa (nur `werkbank`), opa_hologramm, pixel, pixel_ziege. Zusammen 105 Animationen, ohne die, die ein offener PR ersetzt.

Methode: Prüfblätter unter `/home/user/pr-pruef/main-welt-4/` und `messwerte.md`; weil Hände und Gesichter dort zu klein sind, je Figur ein eigenes Blatt mit jeder verschiedenen Zelle 2- bis 3-fach auf Grün, dazu der Pixelunterschied jeder Zelle zum Standbild (`werkzeuge/an1_blatt.py`). Raum: je Figur „Raum ganz“ aus einem Prüfblatt, die Raumzeile nur bei den unter „Nicht geprüft“ genannten Animationen. Löcher gezählt mit `werkzeuge/an1_loecher.py`. Bekanntes abgeglichen mit den Animationsfunden der externen Prüfung (Nr …) und dem Review vom 21.11. (R5-AN-…). Nichts am Spiel geändert, kein Godot gestartet. Fortsetzung eines abgebrochenen Laufs: dr_werbepause stammt vom Vorgänger.

**Zählung (105 Animationen in 20 Blättern):**

- Sprite: 79 sauber, 23 brauchbar, 3 schwach (fledermann_kopfueber `laken_werfen`, kommissar `reden_finger`, pixel `schieben`).
- Bewegung: 12 rund, 76 brauchbar, 4 schwach (kommissar `reden_finger`, opa `werkbank`, fledermann_kopfueber `reden_finger`, pixel `schieben`); 12 Werkzeugquellen `ruhe_gemalt` ohne Urteil, 1 nicht abgespielt (pixel_ziege `walk`).
- Raum: 60 in Ordnung, 7 mit Befund (flamingos 3 zu klein und halb verdeckt, nashorn 3 zu klein wie R6-W4-112, hyaene `walk` massiger als das Sitzbild), 25 nicht geprüft (Aufnahme zeigt die Figur nicht oder am falschen Ort), 13 ohne Raum (Quellen, nicht abgespielt).
- Stelle im Spiel: 40 Engine (Stand, Reden, Gang), 39 mit Aufruf, 14 nie aufgerufen (12 × `reden_pose`, pixel `schieben`, pixel `tragen`), 12 Quellen.
- Funde R6-AN-101 bis R6-AN-110: 3 wichtig (105, 107, 110), 7 kosmetisch. Dazu der Stand von rund 35 früher gemeldeten Fehlern (Abschnitt unter den Funden).

**Gesamtbild:** Die Blätter sind sauber gezeichnet (keine Löcher im Stand, stabile Konturen und Farben, Hände lesbar). Schwach ist die Machart der Bewegung: 14 von 20 Ständen sind zwei Bilder mit 1 px Hub ohne Blinzeln; Reden heißt bei zehn Figuren 4 bis 13 Bildpunkte am Mund; die meisten Gesten sind ein bis drei Posen mit hartem Schnitt, und in der Pose ist die Figur oft neu gezeichnet (Stil, Farbe, Gegenstand wechseln). Gut sind die Folgen aus dem Teile-Rig oder mit vielen Zellen (Gerd `winken`, Kommissar `notieren`, Erzähler `drehbuch_suchen`, Flimmer, Pixel `idle` und `vom_schrank_fallen`).

Spalte „Stelle im Spiel“: „Engine“ = Stand, Reden oder Gang ruft `cq_figur.gd` selbst. Zeilen ohne Pfad meinen `game/skripte/`.

## dr_werbepause (Werbespot-Set, Skala 0,81)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (162 px, gut einen Kopf größer als Max, schlaksige Karikatur) | Engine | Zwei verschiedene Bilder (Zellen 1 und 2 gleich, 0 und 3 gleich): Oberkörper mit Megafon und Schild hebt sich 1 px, 0,6 s oben, 0,6 s unten. Kein Blinzeln. Megafonhand mit vier Fingern, Schildhand lesbar, Tupfenmuster bleibt stehen. Schild leer bis auf Stern (bekannt Nr 216). |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund ändert sich nur in 8 bis 10 Bildpunkten unter dem Schnurrbart (Zellen 1, 2), dazu der 1-px-Hub aus dem Stand (Zellen 4, 5). Im Raum bei Skala 0,81 liest man das Wippen, den Mund kaum. |
| amboss | sauber | brauchbar | in Ordnung | gesten_welt_4.gd:109 (W4_WERB_NAR_0230, „vor“) | Zwei Zellen: Stand, dann 1,4 s die gestauchte Frontalfigur mit Sternen. Witzig und sofort lesbar, Megafon und Schild bleiben in den Händen, Zähne und Augen klar. Harter Schnitt ohne Zwischenbild, die Sterne stehen still, Ende in der Stauchung (Ende zu Ruhe 10 073 px), der Rücksprung in den Stand ist ein zweiter Schnitt. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Kopf nickt (Zelle 1: 310 px am Kopf), Zelle 3 mit offenem rotem Mund, deutlicher als `talk`. Liegt ungenutzt im Blatt (R6-AN-101). |


## empfangsdame (Empfang, Skala 0,70)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (sitzend 105 px, Kopf auf Brusthöhe von Max; schwarzer Stuhl auf dunklem Boden bekannt Nr 149) | Engine | Zwei verschiedene Bilder (1 und 2 gleich): Oberkörper und Kopf 1 px, 0,74 s oben, 0,74 s unten. Hände auf den Knien mit lesbaren Fingern, Gesicht mit halb geschlossenem Lid klar. Die Kaugummiblase steht in allen Bildern gleich groß vor dem Mund, sie wächst und platzt im Stand nie; kein Blinzeln. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund ändert sich in 8 bis 10 Bildpunkten direkt hinter der Blase (Zellen 1, 2), dazu der 1-px-Hub (Zellen 4, 5). Sie redet mit aufgeblasener Blase vor dem Mund, im Raum bei Skala 0,70 sind das rund 5 Bildpunkte: Man sieht Wippen, kein Sprechen (R6-AN-102). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Vier Zellen mit rotem, offenem Mund und Blase tiefer am Kinn, Kopf nickt 1 px. Deutlich lesbarer als `talk`, liegt ungenutzt im Blatt (R6-AN-101). |

## erzaehler (Savanne, Skala 0,81)

Raum: Die Aufnahme zeigt den Erzähler nicht (er steht bei x = 1200, der Bildausschnitt endet am Nashorn bei x ≈ 940). Größe im Raum deshalb nicht geprüft.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | nicht geprüft (nicht im Bild) | Engine | Hockt mit Mikrofon in der rechten Faust und hellem Heft unter dem linken Arm. Zwei verschiedene Bilder: Oberkörper 1 px, 0,54 s je Lage. Brille, Hut, Hemdtaschen, Socken sauber. Kein Blinzeln. |
| talk | sauber | brauchbar | nicht geprüft | Engine | Mund im Profil ändert sich in 8 bis 10 Bildpunkten (Zellen 1, 2), dazu der 1-px-Hub. |
| drehbuch_suchen | brauchbar | brauchbar | nicht geprüft | gesten_welt_4.gd:61 (W4_VERH_ERZ_0210, „mit“); Warte-Geste gesten_welt_4.gd:173 | 19 Zellen, flüssig und lesbar: Heft weg, richtet sich auf, Hand an die Brusttasche, erschrockenes Gesicht von vorn (Zellen 4 bis 9), hockt sich hin und tastet mit gespreizter Hand den Boden ab (15 bis 19). Schwächen: Beim Aufrichten wird er nicht größer (Höhe 152 gegen 149), die Beine sind dann zu kurz; in Zelle 11 und 12 verliert die Brille den dunklen Rahmen, das Gesicht ist kurz hell und leer; endet tastend am Boden (Ende zu Ruhe 3814 px), danach Schnitt zurück in den Stand, in dem das Heft wieder unter dem Arm klemmt (R6-AN-103). Als Warte-Geste alle 20 bis 40 s sucht er das Heft, das er im Stand hält. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | nicht geprüft | nie aufgerufen | Kopf nickt (Zelle 1: 258 px), roter Mund in Zelle 1 und 3. Ungenutzt (R6-AN-101). |

## fbi_agent (Spukhaus Halle, Skala 0,83)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (rund 162 px, gut einen Kopf größer als Max mit 150 px; steht im Nebel auf dem Boden) | Engine | Zwei verschiedene Bilder: Oberkörper bis zur Hüfte 1 px, 0,7 s je Lage. Messgerät in der einen, Stift in der anderen Hand, Finger lesbar, Augenringe und Krawatte klar. Kein Blinzeln. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund 8 bis 10 Bildpunkte (Zellen 1, 2) plus 1-px-Hub. Im Raum kaum zu sehen. |
| brille | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:91 (W4_HALL_AGE_0470, „mit“) | Drei Posen je 0,24 s: Stand, Brille mit beiden Händen vor der Krawatte, Brille auf der Nase (0,6 s), zurück. Lesbar, die Sonnenbrille ist klar. Schwächen: Das Messgerät verschwindet in Zelle 1 aus der Hand, in Zelle 2 sitzt dafür ein heller Fleck an der Manteltasche, der wie ein Riss aussieht; der Mantel ist in Zelle 2 heller und unten schmaler als im Stand; kein Zwischenbild, Mitte springt 6 px. Er setzt die Brille nach 0,6 s wieder ab. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Kopf nickt, roter Mund in Zelle 1 und 3. Ungenutzt (R6-AN-101). |

## flamingos (Savanne, Skala 0,70)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | zu klein: die Gruppe misst 59 px, die sitzende Hyäne davor 95 px, Max rund 150 px; die Hyäne verdeckt den linken Vogel halb (R6-AN-104) | Engine | Drei verschiedene Bilder. Die ganze Gruppe hebt sich um 2 px samt Füßen (Fußlinie 86 bis 88), die Vögel stehen aber im Wasser: ein leichtes Schweben im Takt statt Wiegen. Drei gleiche Vögel mit gleichem Beinwinkel (bekannt Nr 169). Kontur und Rosa stabil. |
| talk | sauber | brauchbar | wie idle | Engine | Vier Zellen je 163 ms: Köpfe rücken 2 px, in Zelle 3 alle drei Hälse zugleich weiter nach rechts. Liest sich als gemeinsames Kopfnicken, Schnäbel öffnen sich nicht erkennbar. |
| tuscheln | brauchbar | brauchbar | wie idle (im Raum rund 40 px Bewegung, lesbar) | gesten_welt_4.gd:69 (W4_VERH_FLA_0180, „mit“); Warte-Geste :157 alle 15 bis 35 s | Vier Posen je 0,65 s mit Rückkehr in den Stand: linker Vogel beugt den Hals zum mittleren, mittlerer dreht den Kopf, mittlerer beugt sich weit nach links, alle drei reißen die Schnäbel auf („oh!“). Gut lesbar und die einzige Bewegung mit Charakter. Schwächen: Posen wechseln ohne Zwischenbild, der Körper des jeweils aktiven Vogels wird sichtbar größer (Zelle 1 rechts, Zelle 3 Mitte). Füße bleiben stehen. |

## fledermann (aufrecht; Skala 0,76)

Raum: Die Aufnahme stellt die aufrechte Figur an den Laternenplatz in Kapitolis, dort hängt im Spiel die Kopfüber-Fassung (`welt_4.gd:792`). Größe der aufrechten Figur in ihren Räumen deshalb nicht geprüft.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | brauchbar | brauchbar | nicht geprüft (falscher Ort) | Engine | Zwei verschiedene Bilder: Kopf, Schultern und Karte 1 px, 0,74 s je Lage. Zylinder, Profil, Flügelrippen sauber. Die helle Karte vor der Brust ist eine leere, flache Fläche in Hautfarbe ohne Zeichnung und ohne Hand, die sie hält; sie liest sich als Loch im Mantel (bekannt Nr 1235, weiterhin offen). Kein Blinzeln. |
| talk | brauchbar | brauchbar | nicht geprüft | Engine | Mund im Profil 10 bis 13 Bildpunkte (Zellen 1, 2), roter Mundwinkel lesbar, dazu der 1-px-Hub. Karte und Arme unbewegt (Nr 1235). |
| ruhe_gemalt | brauchbar | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | brauchbar | brauchbar | nicht geprüft | nie aufgerufen | Kopf nickt (298 px), Mund rot offen. Ungenutzt (R6-AN-101). |

## fledermann_kopfueber (Kapitolis, Skala 0,76)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | rund | in Ordnung (hängt am Laternenarm, 136 px; im Raum fast nur schwarze Fläche, bekannt Nr 146) | Engine | Pendelt: Stand, Körper ab der Hüfte 2 px nach links, Stand, 2 px nach rechts, Füße fest an der Laterne. Zylinder in der Hand, Gesicht mit hellem Auge klar. Eine der wenigen Ruheschleifen, die zur Lage der Figur passt. |
| talk | sauber | brauchbar | in Ordnung | Engine | Dasselbe Pendeln mit 150 ms je Bild, der Kopf schwingt mit (6440 px geändert). Kein eigenes Mundbild erkennbar, das Reden liest sich als schnelleres Schaukeln. |
| reden_finger | brauchbar | schwach | in Ordnung | gesten_welt_4.gd:95 (W4_KAPI_FLE_0100, „mit“) | Eine Pose, 0,6 s: Der Arm knickt vor die Brust, die Hand mit dem Finger ist ein Fleck von etwa 8 × 10 px mitten im schwarzen Mantel. Im Raum (schwarze Figur, Skala 0,76) erkennt man keinen erhobenen Finger. Dazu wird der Körper in der Pose weicher gezeichnet und die Socken werden blau (bekannt Nr 1236, weiterhin offen). |
| laken_werfen | schwach | brauchbar | in Ordnung, das Laken ist im Raum als weißer Fleck neben dem Kopf gut zu sehen | gesten_welt_4.gd:98 (W4_KAPI_FLE_0350, „vor“) | Drei Posen: Lakenknäuel in der Hand (0,33 s), offene Hand mit fünf Fingern und abgelöstes Laken (0,22 s), Laken fällt (0,44 s), Rücksprung. Das Loslassen ist jetzt zu sehen (Nr 1190 erledigt). Neu: In Zelle 3 und 1 ist das Laken am Zellenrand gerade abgeschnitten (34 und 27 Bildpunkte am linken, 43 und 39 am unteren Rand), die Beine stoßen oben an den Zellenrand (24 und 20 Bildpunkte), und der Körper ist in diesen zwei Zellen eine andere Zeichnung: Flügelrippen verwischt, Violettstich, blaue Socken (R6-AN-105; Stilwechsel bekannt Nr 1236). Am Ende ist das Laken mit dem Rücksprung weg. |

## flimmer (Testbild und Rauschen, Skala 0,80)

Raum: Flimmer fehlt zu Beginn des Abschnitts, die Aufnahme stellt ihn neben Max; dort verdecken ihn Pixel und Max' Beine halb. Das ist die Aufnahme, kein Fund. Größe: 43 px hoch, so groß wie der sitzende Kater, passt. Im Rauschen geht er im Hintergrund unter (bekannt Nr 170, R6-W4-120).

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | rund | in Ordnung | Engine | Drei verschiedene Bilder: Der Klumpen quillt 1 bis 2 px, die Körnung wechselt in jedem Bild (Fernsehschnee), große Augen mit Glanzpunkt bleiben stabil. Kontur geschlossen, keine Löcher. |
| talk | sauber | brauchbar | in Ordnung | Engine | Stand, Zelle 1, Stand, Zelle 3 je 170 ms: Körper und Körnung wackeln, der Mund bleibt ein kurzer dunkler Strich. Kein Mundbild, das Reden liest sich als Zittern. Für ein Wesen aus Rauschen vertretbar. |
| flackern | sauber | rund | in Ordnung | Ruhe-Schleife gesten_welt_4.gd:132 | Drei Körnungen je 0,39 s und einmal je Umlauf geschlossene Augen (Zelle 3, 0,26 s). Das einzige Blinzeln unter den 20 Blättern. |
| kichern | sauber | rund | in Ordnung | gesten_welt_4.gd:79 (W4_TEST_FLI_0120, „mit“) | Augen werden zu Lachbögen, der Körper staucht sich zweimal mit Funken, dann zurück. Acht Zellen, klar lesbar, endet im Stand. In Zelle 7 sind die Augen kleiner als im Stand (bekannt Nr 1316, weiterhin offen, im Spiel kaum sichtbar). |
| ploppen | sauber | rund | in Ordnung | welt_4.gd:924 | Scheibe, Pfütze, Kugel, Säule, Augen ploppen auf, Stand. Sieben Zellen in 1,4 s, die beste Verwandlung der Welt. Zellen 3 bis 5 sind glatt statt körnig, das liest sich als Entstehen. |
| ploppen_weg | sauber | rund | in Ordnung | welt_4.gd:931 | Dieselben Zellen rückwärts in 1 s, endet auf der Scheibe. Dass die Scheibe im Rauschen stehen bleibt, ist R6-W4-120. |

## geier (Savanne, Skala 0,68)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (70 px, sitzt oben rechts auf dem kahlen Baum, gut sichtbar vor dem Himmel) | Engine | Zwei verschiedene Bilder: Kopf, Brust und Spiegel 1 px, 0,72 s je Lage, Ast und Krallen stehen. Rosa Kopf, Halskrause, Handspiegel und dunkle Federhand sauber, Auge als Schlitz lesbar. Kein Blinzeln. |
| talk | sauber | brauchbar | in Ordnung | Engine | Schnabel 5 bis 13 Bildpunkte (Zellen 1, 2) plus 1-px-Hub. Bei Skala 0,68 und der Entfernung im Bild sieht man davon nichts außer dem Wippen. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Kopf und Schnabel schwenken um rund 2 px (250 px geändert), deutlicher als `talk`. Ungenutzt (R6-AN-101). |

## geist (Spukhaus Keller, Skala 0,72)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | rund | in Ordnung (58 px, knapp halb so hoch wie Max, schwebt vor dem Fernseher; dass Max ihn beim Betreten anschneidet, ist bekannt Nr 35) | Engine | Drei verschiedene Bilder, der ganze Geist hebt sich 2 px und sinkt wieder (Fußlinie 84 bis 86), der Saum ändert sich dabei leicht. Passt zu einem schwebenden Laken. Augen und Mund als schwarze Flecken klar, Kontur geschlossen, grauer Schatten links stabil. |
| talk | sauber | rund | in Ordnung | Engine | Vier Zellen je 157 ms: Mund wird größer und kleiner, in Zelle 3 stellen sich die Augen schräg. Eine der wenigen Redeschleifen, bei der man das Sprechen im Raum sieht. |
| erschrecken | sauber | brauchbar | in Ordnung (Arme reichen 10 px weiter nach außen, nichts verdeckt) | gesten_welt_4.gd:86 (W4_KELL_GST_0020, „mit“); Warte-Geste :175 alle 25 bis 45 s | Eine Pose für 0,55 s: Arme hoch, Mund lang gezogen, Saum fliegt auf. Sofort lesbar. Schnitt hin und zurück ohne Zwischenbild (Mitte springt 5,5 px), die Pose hat eine dickere dunkle Kante links als der Stand. Als Warte-Geste erschrickt er alle halbe Minute ohne Anlass. |
| flucht | sauber | brauchbar | in Ordnung | welt_4.gd:2081 (`laufen_zu` mit 260 px/s) | Zwei Zellen je 90 ms, gestreckt mit Tempostrichen, der ganze Umriss zittert 1 bis 2 px auf und ab (bekannt Nr 1317). Als Flugbild für eine Sekunde in Ordnung. Blickrichtung gegen `fliehen` siehe Nr 1238 (nicht geprüft, `fliehen` ist PR-ersetzt). |
| schweben | sauber | brauchbar | nicht geprüft (im Spiel halb durchsichtig quer durch den Raum, welt_4.gd:2003; die Aufnahme zeigt ihn am Platz) | welt_4.gd:2037 | Vier Zellen, die sich nur in 9 bis 10 Bildpunkten am Saum unterscheiden: praktisch ein Standbild, die Bewegung kommt aus dem Gleiten im Code. Die gerade Schnittkante unten (Nr 1192) ist bis auf 5 Bildpunkte weg: erledigt. |

## gepard (Savanne, Skala 0,84)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (sitzend 85 px gegen Max 150 px, links am Bildrand frei sichtbar, steht auf dem Boden) | Engine | Zwei verschiedene Bilder: Kopf und Brust 1 px, 0,62 s je Lage, Pfoten stehen. Stirnband, Tränenstreifen, Brustmarke und Flecken sauber und stabil. Kein Blinzeln, Schwanz und Ohren unbewegt. |
| talk | sauber | brauchbar | in Ordnung | Engine | Maul 4 bis 10 Bildpunkte (Zellen 1, 2) plus 1-px-Hub. Im Raum nur als Wippen zu sehen. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Kopf hebt und senkt sich (217 px geändert), Maul offen. Ungenutzt (R6-AN-101). |

## gerd_glueck (Glücksrad, Skala 0,94)

Raum: Gerd misst 189 px gegen Max mit rund 150 px, ein langer Showmaster, das trägt. Dass er vor seinem Pult steht, ist R6-W4-118 (bekannt).

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (bis auf R6-W4-118) | Engine | Zwei verschiedene Bilder: Oberkörper mit Mikrofon und Schildchen 1 px, 0,72 s je Lage. Tolle, Paillettenjackett, weiße Schuhe sauber. Das Preisschild hängt mit Luftspalt unter der Hand (bekannt Nr 1319 und Nr 52, weiterhin offen). Kein Blinzeln. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund mit Zähnen 20 bis 25 Bildpunkte (Zellen 1, 2), bei Skala 0,94 im Raum zu erkennen; dazu der 1-px-Hub. Besser lesbar als bei den anderen Menschen der Welt. |
| reden_arme | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:32 (W4_GLUE_GER_0010, „mit“) | Zwei Posen in Dreiviertelansicht, Mikrofon am Mund, freie Hand offen nach außen, 0,6 s gehalten. Als große Showgeste sofort lesbar, Hand mit Daumen und Fingern sauber. Schwächen: Sprung vom Profil in die Dreiviertelansicht ohne Zwischenbild (Mitte 11 px, Füße springen in den Ausfallschritt), das Schildchen hängt jetzt an der freien Hand statt unter dem Mikrofon (bekannt Nr 1242), Zelle 2 hat 106 eingeschlossene durchsichtige Bildpunkte in Ärmel und Jackett (R6-AN-106). |
| blister | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:36 (W4_GLUE_GER_0220, „mit“) | Zwei Posen: hebt eine kleine helle Packung auf Augenhöhe, grinst. Die Packung ist 10 × 14 px groß und als Blister nicht zu erkennen, nur als helles Kärtchen. Zwei Schildchen statt einem (am erhobenen Arm und unter dem Mikrofon). Zelle 2 mit 208 durchsichtigen Bildpunkten im Ärmel und am Saum (R6-AN-106). Sprung in die Dreiviertelansicht wie bei `reden_arme`. |
| winken | sauber | rund | in Ordnung | gesten_welt_4.gd:37 (W4_GLUE_GER_0270, „mit“) | 18 Zellen: Der freie Arm kommt von der Hüfte hoch, winkt zweimal neben dem Kopf, sinkt zurück; dabei lächelt er mit offenem Mund. Gleichmäßig, Hand mit lesbaren Fingern, Körper bleibt der Stand, beginnt und endet im Stand. Keine Löcher mehr (Nr 1194 und Nr 1241 für `winken` erledigt). Die beste Geste dieser Figur. |
| laecheln_einfrieren | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:38 (W4_GLUE_GER_0390, „halten_mit“ 2,5 s) | Grinsen mit Zähnen, 1,9 s starr gehalten: passt zur Regie. Zelle 1 (zweimal 0,24 s) hat 98 durchsichtige Bildpunkte quer über die Jackettbrust, Zelle 2 noch 49 (bekannt Nr 1194, weiterhin offen, R6-AN-106). Das Jackett wechselt zwischen Zelle 1 und 2 sichtbar das Muster. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Kopf nickt, Mund mit Zähnen und rotem Innenraum. Ungenutzt (R6-AN-101). |

## hyaene (Savanne, Skala 0,83)

Raum: Das Abendlicht der Savanne färbt alle Figuren stark orange (Gepard im Blatt 240/174/93, im Raum 226/119/34); die helle Hyäne wird dadurch dunkel rotbraun. Gilt für alle Tiere, kein eigener Fund.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (sitzend 95 px, steht auf dem Boden; sitzt vor dem Tümpel und verdeckt den linken Flamingo, siehe R6-AN-104) | Engine | Zwei verschiedene Bilder: Kopf und Brust 1 px, 0,68 s je Lage. Flecken, Ohren, Schnauze, mürrisches Auge sauber. Kein Blinzeln, Ohren unbewegt. |
| talk | sauber | brauchbar | in Ordnung | Engine | Schnauze 4 bis 8 Bildpunkte (Zellen 1, 2) plus 1-px-Hub: im Raum nur Wippen. |
| walk | brauchbar | brauchbar | im Raum 86 px hoch und rund 115 px lang, wirkt neben der schmalen Sitzfigur (rund 40 px breit) deutlich massiger; Füße auf dem Boden | Engine beim `laufen_zu` in `_hyaene_abgang`, welt_4.gd:1822 und 1823 (die Abführung, R6-W4-108) | 15 Bilder je 110 ms aus dem 3D-Rig: vier Beine in zwei Paaren, kein Loch, kein Zittern, Rücken ruhig. Die Zeichnung ist weicher schattiert und ohne die harte Kontur des Sitzbildes, im Raum bei 0,83 fällt das kaum auf. Der Schwanz wechselt zwischen abgestreckt (Zellen 0, 5 bis 8, 14) und eingeklemmt (2, 3, 10 bis 12) (bekannt Nr 1243, weiterhin offen). Vom Sitzen in den Gang gibt es kein Aufstehen: Schnitt. Rutschen der Pfoten (Nr 1198) aus dem Blatt nicht zu beurteilen, siehe „Nicht geprüft“. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Kopf nickt (328 px geändert). Ungenutzt (R6-AN-101). |

## kommissar (Savanne, Skala 0,78; als Gast in der Sitcom-Küche)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (153 px, so groß wie Max, steht vor dem Busch auf dem Boden) | Engine | Zwei verschiedene Bilder: Oberkörper 1 px, 0,72 s je Lage. Glatze, Schnurrbart, Zigarre, Trenchcoat sauber. Er hält im Stand schon das Notizbuch vor der Brust und den Zeigefinger erhoben, Finger einzeln lesbar. Kein Blinzeln, die Zigarre glimmt nicht. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund unter dem Schnurrbart 8 bis 10 Bildpunkte (Zellen 1, 2) plus 1-px-Hub: im Raum nur Wippen. |
| reden_finger | schwach | schwach | in Ordnung | gesten_welt_4.gd:52 (W4_SIT_KOM_0540, „mit“) | Die Pose ist dieselbe Haltung wie der Stand (Finger war schon oben), aber neu und weicher gezeichnet: Mantel fleckig, Zigarre schrumpft zum dunklen Stummel, Schnurrbart ohne Rand, die Figur wird 2 px kürzer (Fuß 196 statt 198), 6 neue Farben. Im Spiel sieht man 0,6 s lang keine Geste, sondern ein Umspringen der Zeichnung (bekannt Nr 1245 für den Stilwechsel, weiterhin offen; neu: die Geste zeigt nichts, R6-AN-107). |
| notieren | sauber | brauchbar | in Ordnung | gesten_welt_4.gd:60 (W4_VERH_KOM_0020, „mit“); Warte-Geste :151 alle 20 bis 40 s | Aus dem Teile-Rig: Hand in die Manteltasche, Buch heraus, aufschlagen, Stift setzt viermal an (Zellen 3 und 4 im Wechsel), zurück in die Tasche. Hände und Stift sauber, das Schreiben bewegt sich jetzt (Nr 1247 erledigt). Schwäche am Anschluss: Der Stand hält schon ein Notizbuch und den Finger hoch; die Geste beginnt mit einem Schnitt auf „Hände in den Taschen“ (Anfang zu Ruhe 575 px), holt ein zweites Buch aus der Tasche und springt am Ende zurück auf Buch vor der Brust (R6-AN-108). |
| notizbuch_zu | sauber | brauchbar | in Ordnung | gesten_welt_4.gd:63 (W4_VERH_KOM_0390, „vor“) | Drei Zellen aus `notieren`: offenes Buch, zugeklappt, Hände in den Taschen, 1,05 s. Lesbar. Gleicher Anschlussfehler: Danach steht er wieder mit Buch in der Hand (R6-AN-108). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Kopf nickt (322 px geändert). Ungenutzt (R6-AN-101). |

## loewe (Savanne, Skala 0,69)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (liegend 90 px hoch, 113 px breit vor dem Felsenthron, auf dem Boden) | Engine | Zwei verschiedene Bilder: Kopf und Rücken 1 px, 0,66 s je Lage. Gelangweilter Blick, Kinn auf den Pfoten, Mähne und Schwanzquaste sauber. Kein Blinzeln, Schwanz unbewegt. |
| talk | sauber | brauchbar | in Ordnung | Engine | Stand, Zelle 1, Stand, Zelle 3 je 141 ms: Kopf und Schnauze verschieben sich um 1 bis 2 px (965 px geändert), das Maul öffnet sich nicht sichtbar. Liest sich als Brummen mit geschlossenem Maul, passt zur Figur. |
| augen_rollen | brauchbar | brauchbar | in Ordnung (das Auge ist im Raum rund 3 px groß, die Geste ist dort kaum zu sehen) | gesten_welt_4.gd:68 (W4_SAV_LOE_0130, „mit“); Warte-Geste :162 | Eine Pose, 0,56 s: Pupillen nach oben. In dieser Zelle ist der ganze Löwe neu gezeichnet (5835 px geändert), rechts an der Mähne taucht ein zweites Ohr auf (bekannt Nr 1321, weiterhin offen). |
| sprung_krone | brauchbar | brauchbar | in Ordnung (springt auf der Stelle vor dem Felsen; stehend mit Krone 140 px, so hoch wie Max) | gesten_welt_4.gd:72 (W4_VERH_LOE_0370, „bleibt“, danach Blatt loewe_krone) | Sieben Zellen in 2,7 s: Absprung, zwei Bilder Sprung mit aufgerissenem Maul, Landung mit Sternchen (neu gegenüber Nr 1200), Krone mit der Pfote auf den Kopf (1,2 s), zufriedener Stand mit Krone. Die Pointe sitzt, die Krone ist klar. Schwächen: Vom Liegen in den Absprung ohne Zwischenbild (Mitte springt 45 px); die zwei Brüllbilder (Zellen 2, 3) sind ein anderer, realistischerer Löwenkopf als davor und danach; in Zelle 1 ist das Auge durchsichtig (17 Bildpunkte Loch, der Hintergrund scheint durch, R6-AN-109); die Krone ist plötzlich in der Pfote. |

## nashorn (Savanne, Skala 0,79)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | zu klein (91 px hoch, bekannt R6-W4-112); steht auf dem Boden, rechts am Bildrand angeschnitten, solange die Kamera links steht | Engine (in der Savanne läuft stattdessen `schnarchen`) | Zwei verschiedene Bilder: Rumpf und Kopf 1 px, 0,68 s je Lage, Füße fest. Geschlossenes Auge, Hautfalten, Zehen, Vogel auf dem Horn sauber. Das Ohr ist ein dunkles, fast rechteckiges Feld und liest sich eher als Flicken. |
| talk | sauber | brauchbar | wie idle | Engine | Stand, Zelle 1, Stand, Zelle 3 je 165 ms: Der Kopf senkt und hebt sich um 1 px (920 px geändert), das Maul bleibt zu. Für die eine Zeile „Chrrrr.“ ausreichend. |
| schnarchen | sauber | brauchbar | wie idle | Ruhe-Schleife gesten_welt_4.gd:131 (Savanne) | Drei Zellen, 3,7 s je Umlauf: Der Rücken hebt sich in zwei Stufen um 1 bis 2 px und sinkt wieder, in Zelle 2 dreht der Vogel den Kopf um (bekannt Nr 1338). Ruhig und ohne Sprung, aber als Schnarchen nur am Ton zu erkennen: kein offenes Maul, kein Zeichen. Verblassende Konturen (Nr 1295) sind im Blatt nicht mehr zu sehen: erledigt. |

## opa (nur `werkbank`; die übrigen Animationen des Blatts ersetzt ein offener PR)

Raum: Die Aufnahme stellt Opa in die Spukhaus-Halle der Welt 4; `werkbank` läuft nur auf dem Dachboden. Größe und Platz an der Werkbank deshalb nicht geprüft.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| werkbank | brauchbar | schwach | nicht geprüft (falscher Ort) | Ruhe-Schleife auf dem Dachboden: game/rooms/dachboden/room_dachboden.gd:113, 131, 378, 695, 1161 | Fünf gemalte Posen: schraubt am Gerät (Zellen 0, 1), kratzt sich am Kopf (2), hält das Gerät dicht vor die Brille (3), fasst an die Brille (4). Jede Pose für sich ist gut: Hände mit Fingern, Schraubendreher, Gerät, Mimik. Als Schleife zu hastig: Folge 0,1,0,1,2,3,3,3,4,1 mit 120 ms, also alle 1,2 s einmal schrauben, Kopfkratzen für ein einziges Bild (0,12 s), 0,36 s Gerät vors Gesicht, 0,12 s Brille, von vorn. Zwischen den Posen springt der Arm von der Hüfte zum Kopf ohne Zwischenbild, in Zelle 3 sind Brille und Haar anders gezeichnet. Das liest sich als Zappeln, nicht als Tüfteln (R6-AN-110). Im Review vom 21.11. kam die Schleife im Spiel nicht vor (Zeile „Opa, Szenenspiel“), dort ohne Urteil. |

## opa_hologramm (tritt in Welt 3 auf, `welt_3.gd:753`)

Raum: Die Aufnahme stellt das Hologramm in die Spukhaus-Halle der Welt 4, dort kommt es nicht vor. Größe (64 px bei Skala 0,85) und Flackern aus dem Code (`welt_3.gd:2989`) deshalb nicht geprüft.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | nicht geprüft (falscher Ort) | Engine | Kniend, Hände gefaltet, ganz in Cyan mit violettem Schein am Boden. Zwei verschiedene Bilder im Wechsel 0,64 s: Oberkörper 1 px. Umriss klar, Opa erkennt man nur an der Haartolle (bekannt Nr 163). Kein Blinzeln. |
| talk | sauber | brauchbar | nicht geprüft | Engine | Mund und Kinn 16 bis 26 Bildpunkte (Zellen 1, 2) plus Hub; bei der kleinen Figur ein sichtbarer Anteil. |
| flehen | sauber | brauchbar | nicht geprüft | gesten_welt_3.gd:116 (W3_PIEP_OPA_0120, „halten_mit“ 3 s) | Drei Posen: Hände vor der Brust, Hände am Kinn, Arme nach oben gestreckt (0,64 s), zurück über die Mitte. Die Zwischenpose auf Kinnhöhe ist da (Nr 1150 erledigt). Zelle 1 hat dunklere Armkonturen als die anderen und 51 eingeschlossene durchsichtige Bildpunkte zwischen den Armen (Zwischenraum, kein Loch im Körper). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Zwei Zellen, bildgleich mit idle. |
| reden_pose | sauber | brauchbar | nicht geprüft | nie aufgerufen (die Tabellen-Einträge „OPA“, „reden_pose“ in gesten_einsatz.gd:58 und :62 gelten dem Prolog-Opa) | Nur 4 bis 26 Bildpunkte am Mund, schwächer als `talk`. Ungenutzt (R6-AN-101). |

## pixel (Kater, alle Welten; Aufnahme im Rauschen, Skala 0,94)

Raum: Pixel ist in den Aufnahmen aller Räume neben Max zu sehen (Empfang, Savanne, Spukhaus, Glücksrad, Testbild): sitzend rund 55 px, reicht Max bis zum Knie, steht auf dem Boden. Die Szenen der Gesten (Dachboden, Taverne, Finale-Schrank, Kreuzung) zeigt die Aufnahme nicht; dort steht „nicht geprüft“.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | rund | in Ordnung | Engine | 26 Bilder, 4,2 s: atmet (Zelle 1), blinzelt einmal (Zelle 2, 0,16 s), zuckt einmal mit dem Ohr (Zelle 3). Halsband, Anhänger, Streifen stabil. Die beste Ruheschleife der 20 Blätter und die einzige mit Blinzeln außer Flimmer. |
| talk | sauber | brauchbar | in Ordnung | Engine (sitzend) | Roter Mundpunkt, 5 bis 6 Bildpunkte (Zellen 1, 2), dazu das Atmen aus dem Stand. Im Raum sieht man das Rot an der Schnauze gerade so. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Vier Zellen, in Zelle 3 hebt sich der Kopf (153 px). Ungenutzt (R6-AN-101). |
| stehen | sauber | brauchbar | in Ordnung | game/characters/pixel/character_pixel.gd:23, 28, 34 (Stand nach dem Gehen) | Acht Zellen je 300 ms, die sich nur in wenigen Bildpunkten unterscheiden (Blinzeln in Zelle 6, Schwanzspitze). Ruhig. Die Stehzeichnung ist dunkler und stärker gestreift als die Sitzzeichnung; beim Wechsel Sitzen/Stehen sieht man zwei Fassungen des Katers. |
| talk_stehen | sauber | brauchbar | in Ordnung | character_pixel.gd:113, 117 | Mund offen in drei Stufen im Stehen. Damit redet Pixel nicht mehr sitzend, wenn er steht: R5-AN-52 (Sprung bei jedem Zeilenwechsel) ist laut Code behoben, im Spiel hier nicht nachgespielt (nur gelesen). |
| schlafen | sauber | rund | nicht geprüft (Dachboden, Thronsaal) | Ruhe: room_dachboden.gd:220, welt_2.gd:2157 | Eingerollt, vier Zellen je 550 ms, der Rücken hebt und senkt sich. Ruhig und richtig im Tempo. |
| handtuch_schlafen | sauber | brauchbar | nicht geprüft (Dachboden, Zwischenspiel 3) | Ruhe: gesten_einsatz.gd:574 | Ein einziges Bild: eingerollt auf dem türkisen Handtuch. Hübsch gezeichnet, aber starr; das Atmen aus `schlafen` fehlt hier. |
| auf_schrank | sauber | brauchbar | nicht geprüft (Finale) | finale.gd:1111 (gehalten) | Ein Bild: liegt auf der Kante, Bein und Schwanz hängen herab. Als gehaltene Pose in Ordnung. |
| vom_schrank_fallen | sauber | rund | nicht geprüft (Finale) | finale.gd:1130 | 18 Zellen: rudert mit aufgerissenen Augen, kippt, fällt gestreckt, landet platt, der Schwanz sinkt nach. Flüssig und komisch, die beste Bewegung des Blatts. Bewusst überzeichnet (runde orange Augen). In Zelle 4 bis 6 stoßen die Ohrspitzen an den oberen Zellenrand. Endet liegend, der Anschluss an den Stand ist Sache der Szene. |
| schieben | schwach | schwach | nicht geprüft | nie aufgerufen | Eine Pose: Der Kater endet unten mitten im Bauch an einer geraden Kante und rechts an einer senkrechten Linie, Hinterbeine fehlen (bekannt Nr 798, weiterhin offen). Solange kein Aufruf da ist, sieht es niemand; aus dem Blatt nehmen oder fertig zeichnen. |
| tragen | brauchbar | brauchbar | nicht geprüft | nie aufgerufen | Acht Zellen Gang mit waagerechtem Schwanz und etwas Dunklem im Maul, das man nicht erkennt. Zelle 3 ist weicher gezeichnet als die übrigen, der Schwanz ändert dort die Form (bekannt Nr 829). Ungenutzt. |
| walk | sauber | brauchbar | in Ordnung | Engine | Acht Zellen, vier Beine in zwei Paaren (vorn hell, hinten dunkel), Rücken ruhig, Schwanz steil. Keine Löcher. Tempo setzt die Engine; das Trippeln (Nr 825) ist aus dem Blatt nicht zu beurteilen, siehe „Nicht geprüft“. |
| schwanz_zucken | brauchbar | brauchbar | in Ordnung | gesten_einsatz.gd:105 (W2_THRO_PIX_0040); Warte-Geste :597 alle 10 bis 25 s | Vier Zellen: Der Schwanz zuckt, aber jede Zelle ist ein neu gezeichneter Kater: Kopf in Zelle 1 größer und gedreht, Auge in Zelle 2 zu, Brustweiß und Körperbreite wechseln (bekannt Nr 888, weiterhin offen). Weil das die häufigste Warte-Geste des Spiels ist, sieht man das Wackeln des ganzen Katers oft. |
| putzen | brauchbar | brauchbar | in Ordnung | Warte-Geste gesten_einsatz.gd:597 | Leckt die Pfote (Zellen 1, 2 im Wechsel), streckt sie, kratzt sich geduckt hinter dem Ohr (Zelle 4, 0,42 s), zurück. Lesbar. Zelle 4 ist eine andere Zeichnung (Kater flach und länger, Anhänger groß und türkis), der Wechsel von Vorder- zu Hinterpfote springt (bekannt Nr 889). |
| schnuppern | brauchbar | brauchbar | in Ordnung | gesten_einsatz.gd:99 bis :104 (W1_ANK_PIX_0040 und fünf weitere, „vor“) | Duckt sich zum Boden (Zelle 2), Schnurrhaare als dunkles Kreuz (Zelle 3), richtet sich auf mit rotem Zungenfleck (Zelle 4). Lesbar. Zelle 2 und 3 sind dunkler und stärker gestreift als der Stand (bekannt Nr 893). |
| haare | brauchbar | brauchbar | nicht geprüft (Kreuzung im Turm) | gesten_einsatz.gd:111 bis :113 (W1_TURM_PIX_0200 bis 0220, „vor“) | Steht, schüttelt sich dreimal mit fliegenden Büscheln, dann liegt ein Haufen hinter ihm (0,9 s gehalten). Lesbar. Der Kater wechselt von der dunklen Stehzeichnung (Zelle 0) auf eine sichtbar hellere (Zellen 1 bis 4); der Haufen erscheint in einem Bild (bekannt Nr 875). |
| minka_umgarnen | brauchbar | brauchbar | nicht geprüft (Taverne) | game/rooms/taverne/room_taverne.gd:133, 140 | Minka ist in die Zellen mitgezeichnet: Pixel reibt sich an ihr (0, 1), sitzt an ihr (2, 3), geht vor ihr vorbei (4 bis 7). Die Zwischenzelle 8 (0,22 s) zeigt Pixel doppelt so groß wie Minka, davor und danach sind beide gleich groß; in Zelle 5 bis 7 hat Pixels Schwanz einen weißen Rand (Minkas Schwanz dahinter), der wie ein heller Saum wirkt. Der Wechsel von „sitzt neben ihr“ zu „geht vor ihr“ bleibt ein Sprung (bekannt Nr 869, weiterhin offen). |
| aufwachen | brauchbar | brauchbar | nicht geprüft (Dachboden) | room_dachboden.gd:261, 264 | Zehn Zellen, 4 s: Kopf hoch, setzt sich auf, sitzt, streckt sich, gähnt mit rotem Maul, steht. Klar besser als die drei Bilder vom 21.11. (damals „schwach“): erledigt bis auf Reste. Reste: Zellen 4 und 5 sind fleckiger schattiert als die Nachbarn (Nr 813, Zelle 3 ist aus der Folge genommen); in Zelle 9 hängt ein einfarbiger Schwanz nach hinten, in Zelle 10 steht er steil mit weißer Spitze. |
| hinlegen | brauchbar | brauchbar | nicht geprüft (Dachboden) | room_dachboden.gd:279 (danach `schlafen`) | Dieselben Zellen rückwärts in 3,2 s, endet eingerollt und geht in `schlafen` über (Ende zu Ruhe passt zu `schlafen`). Gleiche Reste wie `aufwachen` (Nr 814). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Vier Zellen der Ruheschleife ohne die langen Pausen (Nr 871: nur Quelle). |

## pixel_ziege (Pixel im Ziegenfell, Welt 1; Aufnahme im Rauschen, Skala 0,94)

Raum: Die Fassung gehört zum Ziegenfell-Rätsel der Welt 1; die Aufnahme im Rauschen der Welt 4 sagt nichts über Größe und Platz dort. Nicht geprüft.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | nicht geprüft (falscher Ort) | Engine | Zwei verschiedene Bilder: Rücken und Kopf 1 px, 0,64 s je Lage. Weißes Fell als Decke über dem Kater, Hörnchen, rotes Halsband, müde orange Augen sauber. Kein Blinzeln, obwohl der Kater ohne Fell blinzelt. Fell als gleichmäßige weiße Fläche und fehlendes Türkis am Halsband: bekannt Nr 165. |
| talk | sauber | brauchbar | nicht geprüft | Engine | Stand, Zelle 1, Stand, Zelle 3 je 150 ms: Kopf und Hals rücken 1 px (375 px geändert), kein Mundbild. Liest sich als Kopfnicken. |
| walk | sauber | (nicht abgespielt) | – | wird beim Laden durch `gehen` ersetzt (`cq_figur.gd`, bekannt Nr 905); `gehen` ist PR-ersetzt und anderswo bewertet | Die vier Zellen sind bildgleich mit idle, also Stehen ohne Schritt. Für sich wäre das ein Gleiten; im Spiel läuft es nicht. Kein Fund, aber die Folge kann aus dem Blatt. |

## Funde

Belege liegen unter `docs/review/2026-12-23/belege/an1/`. Zeilenangaben ohne Pfad meinen `game/skripte/`.

| Nr | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag |
|---|---|---|---|---|---|---|
| R6-AN-101 | kosmetisch | Animation, ungenutzt | `reden_pose` in 12 Blättern: dr_werbepause, empfangsdame, erzaehler, fbi_agent, fledermann, geier, gepard, gerd_glueck, hyaene, kommissar, opa_hologramm, pixel; kein Eintrag in `gesten_welt_4.gd`, `gesten_einsatz.gd` (dort nur der Prolog-Opa, :58 und :62), `cq_figur.gd` | Jedes dieser Blätter trägt eine Redefolge mit Kopfnicken und offenem rotem Mund, die im Spiel nie läuft. Abgespielt wird `talk` mit 4 bis 13 geänderten Bildpunkten am Mund, die im Raum bei Skala 0,7 bis 0,85 kaum zu sehen sind. Dazu ungenutzt: pixel `schieben` (unfertig, Nr 798) und pixel `tragen`. | Tabellen oben (Bildpunkte je Zelle aus `werkzeuge/an1_blatt.py`); `messwerte.md` „Aufrufe“ | Entweder die Nick-Zellen aus `reden_pose` in die `talk`-Folge mischen (keine neue Grafik) oder die Folgen aus den Blättern nehmen. `schieben` und `tragen` entfernen oder fertig zeichnen. |
| R6-AN-102 | kosmetisch | Animation, Reden | empfang; empfangsdame `talk` (Engine, `cq_figur.gd:1011`) | Die Empfangsdame redet mit aufgeblasener Kaugummiblase vor dem Mund. Die Mundbewegung (8 bis 10 Bildpunkte) liegt genau hinter der Blase, die Blase selbst bewegt sich beim Reden nicht. | Tabelle empfangsdame; `/home/user/pr-pruef/main-welt-4/empfangsdame__talk.png` | In den `talk`-Zellen die Blase weglassen oder klein an den Mundwinkel setzen (die Geste `kaugummi` zeigt sie ohnehin). |
| R6-AN-103 | kosmetisch | Animation, Gegenstand | savanne; erzaehler `drehbuch_suchen`, gesten_welt_4.gd:61 und Warte-Geste :173; Stand-Zelle idle 0; Requisit `drehbuch` in `game/daten/raeume/welt-4.json` Z. 2154 bei (1170, 322) | Weiterhin offen: Nr 1229. Das Heft klemmt vor und nach dem Suchen unter dem Arm, es gibt nur ein Blatt `erzaehler`. Neu dazu: Als Warte-Geste alle 20 bis 40 s sucht er ein Heft, das er im Stand hält, und laut Raumdaten liegt zusätzlich ein Drehbuch als Requisit neben ihm (nur gelesen, der Erzähler ist in der Aufnahme nicht im Bild). | `belege/an1/erzaehler_heft_und_suchen.png` | `drehbuch_suchen` aus der Warte-Liste nehmen. Nach dem Diebstahl (R4c) eine Standfassung ohne Heft, oder das Heft aus dem Stand nehmen und nur das Requisit zeigen. |
| R6-AN-104 | kosmetisch | Größe, Verdeckung | savanne; flamingos (290, 306) Skala 0,70 und hyaene (250, 340; `game/daten/raeume/welt-4.json` Z. 1715) | Die Flamingo-Gruppe misst im Raum 59 px, die sitzende Hyäne davor 95 px, Max rund 150 px: Die Vögel sind kleiner als ein sitzendes Raubtier und wirken wie Spielzeug am Tümpel. Die Hyäne sitzt 40 px links davor und verdeckt den linken Vogel halb. | `belege/an1/savanne_flamingos_groesse.png` | Flamingos auf Skala 0,9 bis 1,0 (rund 80 px) und 30 px nach rechts, oder die Hyäne nach links rücken. |
| R6-AN-105 | wichtig | Animation, Sprite | kapitolis; fledermann_kopfueber `laken_werfen`, gesten_welt_4.gd:98 (W4_KAPI_FLE_0350) | Das geworfene Laken ist in Zelle 3 und 1 am Zellenrand gerade abgeschnitten (links 34 und 27, unten 43 und 39 Bildpunkte auf dem Rand), die Beine stoßen oben an den Rand. Die Figur ist in diesen Zellen neu gezeichnet (verwischte Flügel, Violettstich, blaue Socken; Nr 1236). Das Laken ist das einzige Helle an der schwarzen Figur, der Schnitt liegt also genau dort, wo man hinsieht. | `belege/an1/fledermann_laken_zellenrand.png`, `fledermann_kopfueber__laken_werfen_main.gif`, `…_pruefblatt.png` | Zelle um 20 px nach links und unten vergrößern oder das Laken als eigenes Requisit fallen lassen; Körper der Zellen 3 und 1 aus Zelle 2 übernehmen. |
| R6-AN-106 | kosmetisch | Animation, Löcher | gluecksrad; gerd_glueck `blister` (:36), `laecheln_einfrieren` (:38), `reden_arme` (:32) | Weiterhin offen: Nr 1194. Eingeschlossene durchsichtige Bildpunkte im Jackett: `blister` Zelle 2 208, `laecheln_einfrieren` Zelle 1 98 und Zelle 2 49, `reden_arme` Zelle 2 106 (bei `blister` Zelle 1 sind die 99 zum Teil der Spalt zwischen Arm und Brust). Vor dem rosa Vorhang blitzen sie als helle Punkte an Ärmel und Saum. `winken` ist sauber. | `belege/an1/gerd_loecher_magenta.png`; Zählung mit `werkzeuge/an1_loecher.py` | Löcher mit der Jackettfarbe füllen (wie bei `winken` geschehen). |
| R6-AN-107 | wichtig | Animation, Geste | sitcom_kueche; kommissar `reden_finger`, gesten_welt_4.gd:52 (W4_SIT_KOM_0540) | Die Geste „Finger erhoben“ zeigt dieselbe Haltung wie der Stand, in dem der Finger schon oben ist. Sichtbar wird nur der Wechsel der Zeichnung: fleckiger Mantel, Zigarre fast weg, Figur 2 px kürzer, 0,6 s lang, dann zurück. Stilwechsel bekannt als Nr 1245 (weiterhin offen). | `belege/an1/kommissar_stand_gegen_reden_finger.png`, `kommissar__reden_finger_main.gif`, `…_pruefblatt.png` | Eintrag aus der Gestentabelle nehmen (der Stand zeigt die Geste schon) oder eine echte zweite Pose aus dem Teile-Rig wie bei `notieren` (Finger tippt zweimal nach vorn). |
| R6-AN-108 | kosmetisch | Animation, Anschluss | savanne; kommissar `notieren` (:60, Warte-Geste :151), `notizbuch_zu` (:63) | Der Stand hält ein Notizbuch vor der Brust und den Finger hoch. `notieren` beginnt mit einem Schnitt auf „beide Hände in den Manteltaschen“ (575 Bildpunkte Unterschied), holt ein Buch aus der Tasche, steckt es zurück und springt dann wieder auf Buch vor der Brust. `notizbuch_zu` endet mit Händen in den Taschen, danach hält er das Buch wieder. | Blatt aus `an1_blatt.py kommissar` (Zellen notieren 0 bis 4 gegen idle 0); `/home/user/pr-pruef/main-welt-4/kommissar__notieren.png` | Die Folge mit Zelle 2 (Buch geschlossen in der Hand) beginnen und enden lassen, die Taschen-Zellen 0 und 1 weglassen. |
| R6-AN-109 | kosmetisch | Animation, Loch | savanne; loewe `sprung_krone` Zelle 1, gesten_welt_4.gd:72 (W4_VERH_LOE_0370) | Im Absprungbild ist das Auge durchsichtig (17 Bildpunkte), der Hintergrund scheint durch; zu sehen für 0,2 s. | `belege/an1/loewe_sprung_zelle1_auge.png` | Auge mit Weiß und Pupille füllen. |
| R6-AN-110 | wichtig | Animation, Tempo | Dachboden (Prolog); opa `werkbank`, game/rooms/dachboden/room_dachboden.gd:113, 131, 378, 695, 1161 (Zeilen aus `messwerte.md`) | Fünf gute Einzelposen laufen als Schleife von 1,2 s: Kopfkratzen und Brillengriff stehen je ein Bild (0,12 s), dazwischen springt der Arm ohne Zwischenbild. Opa zappelt, während er laut Szene ruhig tüftelt, und das in der ersten Szene des Spiels. | `belege/an1/opa__werkbank_main.gif`, `opa__werkbank_pruefblatt.png` | Nur die Folge ändern, keine neue Grafik: Schrauben (0, 1) sechs- bis achtmal im Wechsel mit 180 ms, dann je einmal Kopfkratzen und Gerät vors Gesicht mit 0,6 bis 0,8 s Haltezeit, Umlauf 5 bis 6 s. |

### Stand der früher gemeldeten Fehler (externe Prüfung 11.12., Review 21.11.)

- **Erledigt:** Nr 1190 (Laken löst sich jetzt von der Hand), Nr 1192 (Schnittkante am Geist-Saum), Nr 1247 (Kommissar schreibt), Nr 1150 (Hologramm, Zwischenpose), Nr 1295 (Nashorn, Konturen), Nr 1241 und Nr 1194 für `winken`, Nr 1200 zum Teil (Löwe hat eine Landung), Nr 813 und „Pixel aufwachen, 3 Bilder“ vom 21.11. zum großen Teil, R5-AN-52 laut Code (`talk_stehen`, nur gelesen).
- **Weiterhin offen:** Nr 1229 (Erzähler, Heft), Nr 1188 zum Teil (Erzähler wird beim Aufrichten nicht größer), Nr 1314 (Agent, heller Fleck an der Tasche), Nr 1234 und Nr 1315 (Flamingos: Körper wachsen beim Tuscheln, Füße heben sich im Stand um 2 px), Nr 1235 (Fledermann, leere Karte), Nr 1236 (Fledermann kopfüber, Stilwechsel und Finger im Mantel), Nr 1194 für `blister`, `laecheln_einfrieren`, `reden_arme` (R6-AN-106), Nr 1242 und Nr 1319 (Gerds Schildchen), Nr 1245 (Kommissar, Stilwechsel), Nr 1321 (Löwe, zweites Ohr), Nr 1243 (Hyäne, Schwanz), Nr 1316 (Flimmer, Augen kleiner), Nr 1317 (Geist `flucht` zittert), Nr 1338 (Vogel auf dem Nashorn), Nr 798, 829, 869, 875, 888, 889, 893 (Pixel), Nr 163, 165, 169 (Erkennbarkeit Hologramm, Ziegenfell, gestempelte Flamingos).
- **R5-AN-57 (alle Nebenfiguren atmen im selben Takt):** Die Standzeiten sind jetzt je Figur verschieden (301 bis 368 ms), der Gleichtakt ist damit weg. Geblieben ist die Machart: Bei 14 der 20 Blätter besteht der Stand aus zwei Bildern mit 1 px Hub, ohne Blinzeln, ohne Ohr, Schwanz oder Hand. Es blinzeln nur Pixel und Flimmer (dort in `flackern`).

## Die schwächsten zehn

1. kommissar / `reden_finger`: Geste zeigt nichts, nur die Zeichnung springt um (R6-AN-107).
2. opa / `werkbank`: fünf Posen in 1,2 s, Zappeln statt Tüfteln (R6-AN-110).
3. fledermann_kopfueber / `laken_werfen`: Laken am Zellenrand abgeschnitten, Körper neu gezeichnet (R6-AN-105).
4. fledermann_kopfueber / `reden_finger`: Finger als 8-px-Fleck im schwarzen Mantel, nicht lesbar (Nr 1236).
5. pixel / `schieben`: unten und rechts abgeschnittene Pose, zum Glück ohne Aufruf (Nr 798).
6. gerd_glueck / `blister`: Packung nicht erkennbar, zwei Schildchen, 208 durchsichtige Bildpunkte (R6-AN-106).
7. fbi_agent / `brille`: Messgerät verschwindet, heller Fleck an der Tasche, Brille nach 0,6 s wieder ab.
8. pixel / `schwanz_zucken`: bei der häufigsten Warte-Geste wackelt der ganze Kater (Nr 888).
9. loewe / `augen_rollen`: im Raum 3 px Auge, dafür ganzer Löwe neu gezeichnet mit zweitem Ohr (Nr 1321).
10. empfangsdame / `talk`: redet hinter der Kaugummiblase (R6-AN-102).

## Die besten zehn

1. pixel / `vom_schrank_fallen`: 18 Zellen, flüssig, komisch.
2. pixel / `idle`: atmet, blinzelt, zuckt mit dem Ohr.
3. flimmer / `ploppen` (und rückwärts `ploppen_weg`): klare Verwandlung in sieben Zellen.
4. gerd_glueck / `winken`: sauberes Rig, beginnt und endet im Stand.
5. flimmer / `kichern`: Mimik und Stauchen, endet im Stand.
6. fledermann_kopfueber / `idle`: Pendeln mit festen Füßen.
7. geist / `talk`: Mund und Augen bewegen sich sichtbar.
8. flimmer / `flackern`: Körnung und Blinzeln als Ruhe.
9. pixel / `schlafen`: ruhiges Atmen im richtigen Tempo.
10. erzaehler / `drehbuch_suchen`: 19 Zellen Schauspiel (erschrecken, abtasten, am Boden suchen); schwach nur am Anschluss (R6-AN-103).

## Nicht geprüft

- **Kein Spiel, kein Film.** Urteile zur Bewegung stammen aus den Einzelzellen, der Folge und den Zeiten (`an1_blatt.py`, `messwerte.md`), nicht aus einem betrachteten Ablauf im Spiel. Die GIFs unter `belege/an1/` sind erzeugt, aber von mir nur als Einzelbilder beurteilt. Rutschen der Pfoten beim Gang (hyaene `walk`, Nr 1198; pixel `walk`, Nr 825) braucht einen Film in Zeitlupe.
- **Szenen.** Die Raumaufnahme zeigt den Anfangsplatz, nicht die Szene: Übergang loewe zu loewe_krone, Geist `schweben` quer durch den Raum, Fledermanns Laken nach dem Wurf, Pixels Gesten auf dem Dachboden, in der Taverne, an der Turm-Kreuzung und am Schrank im Finale.
- **Raum ohne brauchbare Aufnahme (25 Zeilen):** erzaehler (steht außerhalb des Bildausschnitts), fledermann aufrecht (Aufnahme am Platz der Kopfüber-Fassung), opa `werkbank` und opa_hologramm (Aufnahme in Welt 4, Auftritt auf dem Dachboden und in Welt 3), pixel_ziege (Auftritt in Welt 1), geist `schweben`, zehn Gesten und Ruheposen von Pixel.
- **Mund im Raum.** Ob man die Mundschleifen bei Skala 0,7 bis 0,85 sieht, ist aus Bildpunktzahl und Skala geschlossen, nicht aus einer vergrößerten Raumaufnahme je Figur.
- **dr_werbepause** stammt vom abgebrochenen Vorgänger und ist unverändert übernommen, nicht neu angesehen.
- Je Animation wurde das Figurenblatt angesehen; das einzelne Prüfblatt mit Raumzeile nur bei erzaehler `drehbuch_suchen`, fbi_agent `brille`, fledermann_kopfueber `laken_werfen`, flimmer `kichern`, geist `erschrecken`, gerd_glueck `reden_arme`, hyaene `walk`, loewe `sprung_krone`. Für die übrigen gilt die Raumaussage der Figur (gleicher Platz, gleiche Skala).
- Die Animationen, die ein offener PR ersetzt (`pr-ersetzte-animationen.txt`), sind nicht bewertet.
