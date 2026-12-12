# Abgleich EF: Geminis Gegenprüfung der Animationsbefunde, Welt 4 (E1, E2) und Finale (F)

Geprüft am 12.12.2026 an den Spielblättern in `game/grafik/figuren` (seit den Bögen vom 11.12. unverändert, letzter Grafik-Commit 10.12.) und im Code von `max-against-the-world` (nur gelesen). Messungen mit Pillow im Scratchpad.

## Kurzfazit

Gemini liegt in E und F überwiegend richtig: 80 von 93 Abweichungen halten der Prüfung stand, vor allem bei den zu hohen B-Prioritäten im Finale und bei den gehaltenen 2-Bild-Gesten. Geminis Vermutung zu den geerbten `max_kaesemann`-Reihen stimmt und reicht weiter, als Gemini annahm. Der Käsemann ist nur im Comic-Kanal ab R10 aktiv (`welt_4.gd:792–800`), und 44 der 73 Käsemann-Zeilen standen zur Umsetzung, obwohl ihre Bewegungen dort nie laufen. Gemini irrt bei der Hühnerdose des Sitcom-Vaters (es gibt kein eigenes Flugobjekt), beim Moppausschnitt (der Bogen schneidet ab, das Spielblatt hat Platz) und bei zwei Lücken (Zombie verbeugt sich doch, Zeldinas Bild 0 ist mit S identisch). Den Fehler im Jackett von Gerd Glück hat Gemini unterschätzt: Auch die Bilder 2 haben viele kleine Löcher.

## Zählung

| | Anzahl |
| :--- | ---: |
| Abweichungen Geminis gesamt (E1 31, E2 37, F 25) | 93 |
| Gemini hat recht | 80 |
| teilweise | 11 |
| Tabelle bleibt | 2 |
| Lücken übernommen (3 neue Zeilen, 1 in Nr 1194 ergänzt) | 4 |
| Lücken verworfen | 3 |
| Zusätzlich aus der Repo-Prüfung: Zeilen ohne Gemini-Abweichung auf „nicht umsetzen“ | 17 |
| Zusätzlich ergänzt (Zusammenfassungen, Hinweise): 1194, 1216, 1272, 1275, 1380 | 5 |

`aenderungen_EF.csv`: 360 Zellenänderungen an 115 Nr und 3 neue Zeilen. Alle Alt-Werte sind per Skript gegen ALLE_FUNDE.csv geprüft (360 von 360 stimmen).

## Spiel-Repo: Welche Käsemann-Reihen laufen?

`max_kaesemann` ist kein eigenes Blatt. `tools/grafik_w4/kaesemann.py` legt Maske und Umhang über jedes Bild von `max.png`, deshalb hat der Käsemann alle Bewegungen von Max. Er wird nur über `_bildvarianten` gesetzt, wenn der Raum in `COMIC_KANAL` (kapitolis, fondue_fabrik, werbespot_set) liegt, R10 gelöst ist und `W4_KAESEMANN_ABGELEGT` fehlt.

- **Laufen als Käsemann:** idle, talk (Mundstufen), talk_hand (Comic-Zeilen in `gesten_einsatz.gd:531–535`), walk, gehen_hinten/gehen_vorn (als walk_u/walk_d, `cq_figur.gd:635`), aufheben/benutzen (`spiel.gd:1223`), gaehnen und kopf_kratzen (Wartegesten ohne Abschnittsfilter, `gesten_einsatz.gd:594`), heldenpose, erklaeren, werfen, maske_ab (`gesten_welt_4.gd:81–85`), erstarren (Werbespot), lichtroehre_schwingen (Kapitolis), fernbedienung_druecken.
- **Laufen nie als Käsemann:** walk_alt (kein Aufruf), voran (kein Aufruf), ruhe_gemalt (nur Werkzeugquelle), treppe_walk und treppe_ab_walk (nur Räume mit `stufen`, das hat nur der Prolog), fallen, melken, barfuss, speer, heisser_sand, diskus, katapult, wackeln, bohne, wenden, kochloeffel, kapsel_*, zeitlupe, tippen, gezogen, aufrappeln, landung, sneaker, pfuetze*, hexenschuss*, gedankentrick, code_sicht, handy, stempel_ansehen, portalgeraet, mit_*, vom_boden_aufstehen, vom_sofa_aufstehen, hinsetzen, hinknien_*, kopf_schuetteln, fernbedienung_schuetteln, suchlauf, lichtroehre_heben und die übrigen Gesten aus Prolog bis Welt 3 und Finale.
- **Weitere Platzhalter in E/F:** `wonder_wilma · joggen` läuft nie. Wilma hat keinen `laufen_zu`, joggen ist nur ihr Ersatzgang (`cq_figur.gd:584`). Alle anderen Gänge in E/F laufen wirklich: Kommissar, Hyäne, Sitcom-Vater, Gepard (rennen), Dr. Werbepause (rennen), Zeldina, Oma, Mutter und Modell 0815.

Folge: 27 Gemini-Abweichungen und 17 Zeilen, denen Gemini zustimmt, gehen auf „nicht umsetzen“, mit Verweis auf die Code-Stelle. Körperfehler, die auch in `max.png` stecken, gehören zur max-Zeile; ein neu erzeugter Käsemann übernimmt die Korrektur.

## Schlussurteil-Top-10: Was davon E und F betrifft

| Top-10 (Release) | Ergebnis hier |
| :--- | :--- |
| 1 · Nr 1258 Cape in gehen_hinten | bestätigt, B, M. Die Füße stimmen. Der Umhang fehlt in allen acht Rückenbildern; die Korrektur gehört in den Generator. |
| 2 · Nr 1291 mit 1292 | bestätigt, beide B. In erklaeren 1 sitzt zusätzlich die Maske auf der Stirn; voran wird nie aufgerufen. |
| 3 · Nr 1199 Kommissar walk | bestätigt, B, M |
| 4 · Nr 1196 mit 1194 Gerd Glück | bestätigt und erweitert: in 1194 zusammengefasst, dazu preisschild; auch die Bilder 2 haben 73 bis 82 Löcher |
| 5 · Nr 1217 mit 1298 Sitcom-Vater walk | 1217 bestätigt, M. 1298 bleibt eigene Zeile (anderer Fehler), wird aber im selben Arbeitsgang erledigt |
| 6 · Nr 1236 Fledermann kopfüber | bestätigt, C → B, M |
| 10 · Nr 1348 mit 1349 Modell 0815 wischen | 1348 bleibt wie in der Tabelle (der Mopp passt nach dem Verschieben ins Spielblatt), 1349 mit Geminis Korrektur |

## Abweichungen E1 (welt-4, Bögen dr_werbepause_1 bis max_kaesemann_1)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1236 | sofort, B, M | recht | reden_finger 1 und laken_werfen 1: Kopf rund 40 px höher, Gesicht rötlich ohne Monokel, Körper kürzer, 550 ms | Urteil berechtigt, Prio B, Aufwand M, Korrektur ergänzt |
| 1223 | Megafon fehlt in 1, 2 um 180° gedreht, 2 spiegeln | recht | handy_nehmen 1 ohne Megafon, 2 nach rechts mit Megafon an der Hüfte; die Tabellenkorrektur verschiebt den Bruch nur | Urteil teilweise, Prio B, Korrektur ersetzt |
| 1201 | Kapuzen-Korrektur erzeugt Sprung 5→6, M | teilweise | fallen läuft nie als Käsemann (Dorfplatz, `welt_2.gd:1747`) | nicht umsetzen, Urteil teilweise |
| 1202 | Schleife auf 5–7 begrenzen | teilweise | melken nur an der Schmiede-Ziege in Welt 1 | nicht umsetzen |
| 1230 | Manuskript sichtbar | recht | fluestern 1: weiße Mappe unter dem Arm | Urteil falsch, nicht umsetzen |
| 1252 | roter Fleck ist der Mund | recht | talk 1–3 vergrößert: rote Öffnung ersetzt den linken Mundstrich aus 0; keine eigenen Mundbilder (`mund/figuren.json`: nur „zu“) | Urteil falsch, nicht umsetzen |
| 1228 | Abfolge 1, 0, 2, 3 | recht | 0 kleine Blase, 1 keine, 2 große, 3 Hand | Urteil teilweise, neue Abfolge 1×8, 0×6, 2×4, 3×6 |
| 1227 | nicht einzeln, mit 1187 | recht | rennen 0–7: Oberkörper starrer Block | nicht umsetzen, Verweis auf 1187 |
| 1190 | 2-Bild-Halten normal | teilweise | Laken verschwindet bei 1→0. Kein Flugobjekt, das Prop erscheint über `W4_LAKEN_GEWORFEN` (`welt_4.gd:2139`) | Urteil teilweise, Prio C, mit 1236 |
| 1200 | Cartoon-Sprung, C, M | recht | sprung_krone 1–3 gleiche Silhouette, 3 nur 100 ms | Prio C, Aufwand M |
| 1203 | walk_alt nicht umsetzen | recht | kein Aufruf in game/ | nicht umsetzen |
| 1196 | mit 1194 zusammenführen | recht | praesentieren 1: 23 eingeschlossene Löcher | nicht umsetzen → 1194; 1194 erweitert, M |
| 1242 | blister falsch, praesentieren springt | teilweise | blister: Etikett bleibt an der Hüfte. praesentieren 1/2: **zwei** Etiketten zugleich | Urteil teilweise, Ort und Korrektur angepasst |
| 1256 | Profil verdeckt den Arm | recht | gaehnen 2–5 | Urteil falsch, nicht umsetzen |
| 1316 | Befund falsch | teilweise | kichern 7 = S; ploppen 7 mit leicht kleineren Augen | Urteil teilweise (bleibt nicht umsetzen) |
| 1224, 1225, 1246, 1247 | gewollte 2-Bild-Gesten | recht | jeweils 1 gehalten, lesbar | Geschmack, nicht umsetzen |
| 1255 | Hocke genügt | recht | aufheben 3: Hand knapp über den Schuhspitzen | Geschmack, nicht umsetzen (Umhang als neue Zeile) |
| 1249 | keine Ortsbewegung | recht | abfuehren ist „mit“, der Weg läuft mit walk (`welt_4.gd:1781–1796`) | Urteil falsch, nicht umsetzen |
| 1250 | Unterschied gering | recht | walk 3/7 wenige px | nicht umsetzen, nach 1199 prüfen |
| 1187, 1199, 1198, 1193, 1188 | Aufwand M | recht | 8-Bild-Zyklen bzw. drei Ganzkörperposen | Aufwand M, Verweise ergänzt |
| 1245 | seufzen 2 auch, M | recht | seufzen 2 = 1 (langer Mantel, braune Schuhe) | Aufwand M, Korrektur ergänzt |
| 1253 | Aufwand M, mit 1254 | teilweise | barfuss läuft nur in `welt_2.gd:1820` | nicht umsetzen |
| 1254 | nicht umsetzen | recht | wie 1253 | nicht umsetzen |
| 1244 | Comic-Schnitt | recht | lachen 2→3 | Geschmack, nicht umsetzen |

## Abweichungen E2 (welt-4, Bögen max_kaesemann_10 bis zombie)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1258 | Füße richtig, Cape fehlt, B | recht | gehen_hinten 3/7 sind gespiegelte Durchgänge; der Umhang ist nur ein Streifen links am Bein | Urteil teilweise, Prio B, M, Korrektur im Generator |
| 1291 | Kostümbruch S→Aktion, B | recht | heldenpose 1, erklaeren 1–2, maske_ab, werfen sind Dreiviertelzeichnungen mit Kragen; erklaeren 1 mit Maske auf der Stirn | Prio B, M, Befund und Korrektur ergänzt |
| 1292 | B, kein Rückwechsel zu S | recht | maske_ab ist „bleibt“, danach Kanalwechsel (`gesten_welt_4.gd:85`) | Urteil teilweise, Prio B |
| 1340 | wie 1216, B | recht | reden_huefte 1 mit großen Flecken | in 1216 aufgenommen |
| 1297 | in 1216 | recht | gleiches Bild augen_verdrehen 2 | nicht umsetzen → 1216 |
| 1218 | Szenenübergabe an Huhn-Sprite | **Tabelle bleibt** | Kein Flugobjekt, keine Variante ohne Dose; nach „mit“ steht der Vater wieder mit Dose da, obwohl sie zerspringt (`welt_4.gd:1624–1643`) | Urteil berechtigt, M, Korrektur: Variante ohne Dose ab R3 |
| 1222 | ganze Pose verschieben | recht | gebückte Pose 25–30 px rechts vom Sitzpunkt | Korrektur ersetzt |
| 1220 | Aufwand M | teilweise | joggen läuft nie (Wilma ohne `laufen_zu`) | nicht umsetzen |
| 1217 | M, mit 1298 | recht | Querkante und Pantoffelreste in allen 8 Bildern | Aufwand M |
| 1298 | doppelt zu 1217 | teilweise | anderer Fehler (Gleiten, Huhn) in derselben Reihe | bleibt C, im selben Arbeitsgang |
| 1206, 1211, 1212, 1267, 1268, 1281, 1285, 1286, 1266, 1269, 1270 | geerbt oder falsch, nicht umsetzen | recht | laufen nie als Käsemann (Code-Stellen in der CSV) | nicht umsetzen |
| 1204, 1205, 1208, 1209, 1213 | erst Nutzung prüfen, sonst B, M | recht | Nutzung geprüft: läuft nie als Käsemann | nicht umsetzen |
| 1257, 1271, 1278, 1283, 1290 | mit der Hauptzeile zusammenfassen | recht | Hauptzeilen fallen weg, diese ebenso | nicht umsetzen |
| 1215 | M, mit 1290 | teilweise | Treppengang nur im Prolog (`prolog.yaml:74`) | nicht umsetzen |
| 1302 | 2-Bild-Comicstruktur | recht | zurueckschweben wie gaehnen und salutieren | Geschmack, nicht umsetzen |
| 1262 | 4→0 kein Sprung, Bild 1 einfügen | teilweise | Die Abfolge ohne Bild 1 ist Absicht (`tools/nacharbeit/folgen_animationspruefung.py`); talk ist die Mundreihe | Urteil falsch, nicht umsetzen |
| 1288 | mit 1293, M | recht | gleiche Schuhe und Bündchen | Aufwand M |
| 1293 | in 1288 | recht | doppelt | nicht umsetzen → 1288 |
| 1311 | mit 1222 abstimmen | recht | nur der Sitzsprung überschneidet sich | Hinweis ergänzt |

## Abweichungen F (finale)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1371 | sofort, B | recht | rede_geste 1: beiger Fleck auf der Kopffront, 600 ms | Prio B |
| 1357 | Rücksprung auf 1 erzeugt Fehler | recht | 1 zeigt Zielgesicht und Querstrich (Nr 1409) | Urteil teilweise, Abfolge ersetzt |
| 1348 | Verschieben schneidet Mopp ab | **Tabelle bleibt** | Zelle 166 px, Mopp in wischen 0 endet bei x 137, nach +25 px bei 162; der Rand liegt nur im Bogen | Urteil berechtigt, sonst unverändert |
| 1349 | Stielrichtung falsch | recht | wischen 0: Klaue rechts oberhalb des Stiels, Verlängerung nach links oben liefe in den Körper | Urteil teilweise, Korrektur ersetzt |
| 1360 | Vergleich mit Oma falsch, C | recht | oma walk: Arm und Tasche ebenfalls starr | teilweise, Prio C, M |
| 1352 | Aufwand M | recht | Stiefel in 6–8 Bildern | M, Prüfpunkt aus 1367 |
| 1364 | 2 px reichen nicht, M | recht | Dutt im ganzen Gang 4–5 px tiefer als S | teilweise, M, Korrektur ersetzt |
| 1356, 1353, 1370, 1358, 1359, 1361, 1362, 1363, 1365, 1366, 1373, 1374, 1392 | B zu streng, C | recht | kurze Haltezeiten (95–240 ms), 2-Bild-Posen, ruhiger Oberkörper wie bei allen Menschen im Finale | teilweise, Prio C, wo nötig M |
| 1391 | nicht umsetzen | teilweise | Naht glättet sich in 160 ms; bleibt als Feinschliff | teilweise, Prio C |
| 1367 | in 1352 | recht | Codex selbst ungesichert | nicht umsetzen → 1352 |
| 1378, 1379 | gewollte 2-Bild-Gesten | recht | zettel_hinhalten 1, durchatmen 1 lesbar | Geschmack, nicht umsetzen |
| 1381 | doppelt zu 1380 | recht | gleicher Saumsprung auf oma_2 | nicht umsetzen → 1380, 1380 um gabel erweitert |

## Lücken

| Durchgang | Lücke | Verbleib | Beleg |
| :--- | :--- | :--- | :--- |
| E1 | dr_werbepause ausrutschen, Positionssprung | **neue Zeile**, B, teilweise bestätigt | Weiter Sprung nach rechts stimmt nicht. Tatsächlich kehrt sich die Fallrichtung um: in 1 Kopf rechts oben, in 2 Kopf links unten. Korrektur: 2 spiegeln, mit Nr 1185 |
| E1 | max_kaesemann aufheben 3, Cape verschwindet | **neue Zeile**, B | Umhang in 3 nur ein schmaler Rest unter dem Gesäß; aufheben läuft bei jedem Bodenfund (`spiel.gd:1223`) |
| E1 | gerd_glueck preisschild, Textur und Mikrofon | **in Nr 1194 ergänzt** | Textur: transparente Löcher (75 in Bild 2). Mikrofon: falsch, es bleibt in 1 und 2 unten in der Hand |
| E2 | zombie verbeugen, keine Verbeugung | verworfen | Kopf und Schultern sinken bis Bild 4 um 20 px nach vorn; die Verbeugung ist lesbar, Nr 1347 deckt die Handdetails |
| E2 | wonder_wilma seil_schwingen, zwei Seile | **neue Zeile**, B | Aufgerolltes Seil bleibt in 1–4 in der linken Hand, während rechts das Lasso kreist; Nr 1305 nennt nur die Schlaufenbahn |
| E2 | max_kaesemann_7, Kostüm fehlt in landung bis pfuetze_sprung | verworfen | Diese Reihen laufen nie als Käsemann (Welt 2 und 3) |
| F | zeldina_finale zauberstab_einsetzen, Bild 0 versetzt | verworfen | Bild 0 ist pixelgleich mit S (gleiche Bounding Box 13–113, gleiche Pixelzahl 8447); der Versatz liegt nur im Bogen |
