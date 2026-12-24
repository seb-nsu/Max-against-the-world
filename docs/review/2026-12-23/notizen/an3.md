# Prüfer an3: Bestand der Animationen auf main, Finale (14 Blätter) und Welt 4 Teil 2 (11 Blätter)

Stand 23.12.2026, main f5429588. Nur geprüft und dokumentiert, nichts am Spiel geändert, kein Godot gestartet.

Methode: Prüfblätter unter `/home/user/pr-pruef/main-finale/` und `/home/user/pr-pruef/main-welt-4/`, Zahlen aus `messwerte.md`. Weil Hände und Gesichter auf den Prüfblättern zu klein sind, je Figur Seiten mit jeder verschiedenen Zelle 2- bis 3-fach auf Grün und Bildern der Raumaufnahme (`werkzeuge/an3_seite.py`), bei Verdacht Vergrößerung einzelner Zellen. Aufrufstellen aus den Gestentabellen `game/skripte/gesten_*.gd` nachgelesen (die Trefferliste in `messwerte.md` sucht nur nach dem Animationsnamen und trifft auch fremde Figuren).

Zählung: 142 Animationen einzeln angesehen (82 Finale, 60 Welt 4), davon 23 `ruhe_gemalt` nur als Werkzeugquelle (Blick, kein Bewegungsurteil).

- Sprite: 95 sauber, 42 brauchbar, 5 schwach.
- Bewegung (119 Folgen): 4 rund, 111 brauchbar, 4 schwach.
- Raum: kein Befund zu Größe oder Stand; ein Befund zum Einbau (Naht beim Sicherheitsmann, R6-AN-304). Grenzen der Aufnahmen stehen unter „Nicht geprüft“.
- 34 der 119 Folgen ruft kein Code auf (R6-AN-301).
- Neue Funde: R6-AN-301 bis R6-AN-306 (3 wichtig, 3 kosmetisch). Alte Funde: in den Tabellen als „weiterhin offen“ mit Nummer oder „erledigt“ (erledigt: R5-AN-11, extern Nr 1301, 1413, 911).
- Belege: `docs/review/2026-12-23/belege/an3/` (GIF und verkleinertes Prüfblatt für jede Folge mit „schwach“, dazu Ausschnitte zu den Funden).

Spalte „Stelle im Spiel“: „Engine“ = Stand, Reden oder Gang ruft `cq_figur.gd` selbst. Pfade ohne Ordner meinen `game/skripte/`. „nie aufgerufen“ = kein Aufruf im Code gefunden (nur gelesen).

# Teil Finale (82 Animationen)

Vorab zum Raum: Laut `docs/welten/finale.yaml` (Z. 128–160) stehen Toadi, Archimedes, Ramses, Hermes und Kalle im Finale nicht im Raum, sondern erscheinen nur als Bildschirm-Einblendung (`groesse_px: 0`); Waldemar singt im Abspann über einem Foto (`finale.gd:1303`), die Blätter `zeldina` und `zeldina_stab` gehören zu Welt 1 (`room_thronsaal.gd:31`). Die Raumaufnahme stellt diese Figuren technisch auf den Dachboden (an Opas Platz, Opa steht davor) oder ins Wohnzimmer. Das ist keine Szene des Spiels. Die Größe gegen Max ist trotzdem angegeben (Standhöhe mal Skala, Max 185 px mal Skala), als Vergleich der Blätter untereinander. Ihre Gesten laufen in den Welten 1 bis 3; die Aufrufstelle steht in der Tabelle.

## archimedes (Welt 2; Aufnahme Dachboden, Skala 0,94, 170 px gegen Max 178 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (0,96 von Max, gebückt; steht technisch hinter Opa) | Engine | Vier Zellen, Oberkörper und Kopf heben sich 1 px, kein Blinzeln. Zirkelhand mit einzeln lesbaren Fingern, zweite Hand im Rücken, Gewandfransen und Bart ruhig. |
| talk | sauber | brauchbar | in Ordnung | Engine | Sechs Zellen, Mund öffnet sich deutlich (Zellen 4 und 5 mit rotem Mundraum und Zahnreihe), dazu der 1-px-Hub. Kein Arm, keine Braue. |
| talk_alt | brauchbar | brauchbar | in Ordnung | nie aufgerufen | Zelle 1: durchsichtiger waagerechter Schlitz, rund 20 px, durch den hinteren Oberarm (Grün scheint durch). Extern Nr 1082, weiterhin offen. Folge unbenutzt (R6-AN-301). |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen (keine ARC-Zeile in gesten_welt_2.gd) | Zwei Posen je 750 ms: erhobener Zeigefinger mit offenem Mund, dann vorgebeugt mit Zirkel. Beide Hände sauber, Zirkel bleibt in derselben Hand. Harter Wechsel (extern Nr 1066, Geschmack). Unbenutzt (R6-AN-301). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## archimedes_handtuch (Welt 2, Wechsel bei welt_2.gd:1651; Aufnahme Dachboden, Skala 0,94, 170 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | brauchbar | brauchbar | in Ordnung (wie archimedes) | Engine | Handtuch statt Gewand, Körper und Zirkelhand sauber, 1-px-Hub, kein Blinzeln. Auf der untersten Bildzeile lose dunkle Striche neben den Füßen (x 85, 129–137, 145–146, nachgemessen): extern Nr 1057, weiterhin offen. |
| talk | brauchbar | brauchbar | in Ordnung | Engine | Mund wie bei archimedes gut lesbar (Zellen 4, 5). Dieselben Bodenstriche. |
| reden_pose | brauchbar | brauchbar | in Ordnung | nie aufgerufen | Zelle 1: durchsichtiger Schlitz 20 px durch hintere Schulter und Tuch (bei x 108, y 67), Zelle 3: Fehlkante 5 px am Unterarm. Extern Nr 1059, weiterhin offen. Mund geht auf, Körper bleibt. Unbenutzt (R6-AN-301). |
| heureka | brauchbar | brauchbar | in Ordnung (läuft am Platz, im Spiel als Lauf aus dem Raum) | welt_2.gd:1655 (Ersatzgang, cq_figur.gd:585) | Acht Bilder zu 70 ms: Beine laufen sauber, zwei Beine immer unterscheidbar, das hintere als dunkelbraunes Schattenbein (3 neue Farben, im Stand sind beide Beine hautfarben). Oberkörper, Zirkelhand und Ellbogen stehen dabei fast still, Gesicht wechselt auf Lachen: extern Nr 1012, weiterhin offen. Fußlinie hält (192). |
| ruhe_gemalt | brauchbar | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## hermes (Welt 2; Aufnahme Dachboden, Skala 0,96, 181 px gegen Max 181 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (gleich groß wie Max; steht technisch in Opa) | Engine | Faust, Tasche mit Rollen, Flügelhelm sauber. Der Stand ist ein eingefrorener Laufschritt auf zwei Fußspitzen (extern Nr 1035, weiterhin offen). 1-px-Hub, kein Blinzeln. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet und schließt lesbar (Zellen 3 bis 5), Körper bleibt im Laufschritt. |
| talk_alt | brauchbar | brauchbar | in Ordnung | nie aufgerufen | Zelle 3: ausgefranste Ärmelkante und helle Linie am Unterarm (extern Nr 1090, weiterhin offen). Unbenutzt (R6-AN-301). |
| reden_pose | brauchbar | brauchbar | in Ordnung | gesten_welt_2.gd:121, 123 (statt talk, 3 Zeilen) | Drei Zellen, Hermes steht plötzlich aufrecht auf ganzen Sohlen und hält eine Schriftrolle, die im Stand nicht da ist; Gesicht glatter gezeichnet als im Stand (dünnere Kontur). Sprung vom Laufschritt in den Stand: 3206 px Unterschied, Mitte 8,5 px (Nr 1035, weiterhin offen). Rollenhand und Mund in sich sauber. |
| joggen_posen | brauchbar | brauchbar | in Ordnung | gesten_welt_2.gd:186 (Ruhe-Geste) | Vier Posen zu 130 ms, Knieheben am Platz, liest sich als Joggen. Hinteres Bein als dunkelbraunes Schattenbein. Die Tasche springt zwischen den Posen: in 0 und 2 vor dem Bauch mit drei Rollen, in 1 und 3 seitlich mit ein bis zwei Rollen; der hängende Arm in 1 endet in einer dunklen Krallenhand. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## kalle (Welt 3; Aufnahme Dachboden, Skala 0,94, 184 px gegen Max 178 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,04 von Max; steht technisch hinter Opa) | Engine | Nur zwei Zellen (Folge 0 1 1 0), 1-px-Hub, kein Blinzeln. Headset, Streifenärmel, Weste, Laptop unterm Arm bleiben ruhig. |
| talk | sauber | brauchbar | in Ordnung | Engine | Sechs Zellen, Mund unter dem Schnurrbart öffnet sich (Zelle 5 rot), sonst nur der Hub. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen (keine KAL-Zeile) | Vier Zellen, fast bildgleich mit talk: nur der Mund. Unbenutzt (R6-AN-301). |
| kabel | schwach | brauchbar | Hocke 147–180 px im Blatt, sitzt am Boden | gesten_welt_3.gd:73 (W3_BAS_KAL_0160, „vor“) | 30 Bilder aus 6 Zellen, 3,6 s. Die Zellen sind in drei Maßstäben gezeichnet: In Zelle 0 (Anfang und Ende, je 360 ms) ist der Kopf rund 1,3-mal so breit wie im Stand und in den Zellen 6, 2, 3; Zelle 5 liegt dazwischen. Kalle schrumpft also beim Greifen und wächst am Ende wieder (R6-AN-302). Dazu wechselt die Weste von Goldbraun (0, 5) zu hellem Orange (6, 2, 3, 4) und die Schuhe von grauweiß zu blau (alt W3-15, weiterhin offen); Laptop springt vom Arm auf den Boden (extern Nr 1104, weiterhin offen), in Zelle 4 ist das Kabel weg (Nr 1135, weiterhin offen), Fußlinie dort 8 px tiefer (212 statt 204). Hände in sich lesbar (Stecker in 2, 3). Ablauf selbst verständlich: hocken, Kabel greifen, stecken, zurückzucken. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Zwei Zellen, bildgleich mit idle. |

## kalle_ohne_laptop (Quellblatt, wird im Spiel nicht geladen: `tools/grafik_fundstellen.py:61`; Aufnahme Dachboden, 184 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung | nie aufgerufen (Blatt wird nirgends geladen) | Wie kalle ohne Gerät, freie Hand hängt, zwei Zellen, 1-px-Hub. Hand als Fäustling mit Daumen, in der Größe unauffällig. |
| talk | sauber | brauchbar | in Ordnung | nie aufgerufen | Mund wie bei kalle (Zelle 5 rot). |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Vier fast gleiche Zellen, nur Mund. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## modell_0815 (Finale, Dachboden und Wohnzimmer, nur mit W3_FREUND_0815; Skala 0,96, 188 px gegen Max 181 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,04 von Max, sehr breit, Rollen auf dem Boden; in der Aufnahme steht er in Opa) | Engine | Zwei Zellen (0 1 1 0): Kopf und Oberteil heben sich 1 px. Das gelbe Auge pulsiert nicht. Greifer am Mopp mit drei Fingern klar, Latzhose, Rollen und Mopp ruhig (extern Nr 1397, Geschmack). |
| talk | sauber | brauchbar | in Ordnung | Engine | Sprechgitter leuchtet orange auf (Zellen 4, 5), rund 40 Bildpunkte, im Raum etwa 4 × 4 px groß. Sonst nur der Hub (Nr 1399). |
| reden_pose | brauchbar | brauchbar | in Ordnung | nie aufgerufen (keine HAU-Zeile in gesten_finale.gd) | Gitter leuchtet in 1 und 3 gelb, in 2 orange. Zelle 1: durchsichtiger Schlitz 29 px lang oben auf der Schulter (x 48–76, y 73; Grün scheint durch), neu (R6-AN-303). Unbenutzt (R6-AN-301). |
| arm_drehen | schwach | brauchbar | in Ordnung (Arm ragt bis Kopfhöhe von Opa) | nie aufgerufen im Finale (gesten_welt_3.gd:92 gilt dem Blatt hausmeister) | Fünf Zellen zu 160 ms. Zelle 1 ist anders gemalt: körnig gerasterte Flächen, die Schulterplatte sitzt mitten auf dem Rumpf, der Rumpf wird zur glatten Tonne (extern Nr 1391). Zelle 2: Arm senkrecht mit Zeigefinger; Zelle 3: zwei Hände am Stiel, der Stiel ist plötzlich rund 20 px länger und reicht bis Kopfhöhe, der bewegte Arm endet stumpf (Nr 1350). Sprung von hinten unten nach senkrecht oben in einem Bild (Nr 1370). Alle drei weiterhin offen. |
| rede_geste | brauchbar | schwach | in Ordnung | nie aufgerufen im Finale (gesten_welt_3.gd:114 gilt dem Blatt hausmeister) | Zwei Zellen, 9 Bilder: Das Gitter leuchtet 0,6 s gelb, die Kopfkante ändert sich leicht, kein Arm bewegt sich. Als „Geste“ nicht zu erkennen (extern Nr 1371, weiterhin offen). |
| warten | brauchbar | brauchbar | in Ordnung | nie aufgerufen im Finale (gesten_welt_3.gd:144 gilt hausmeister, Laboreingang) | 34 Bilder aus 3 Zellen, 4,1 s: Mopp heranziehen, beide Hände oben auf den Stiel, Kopf senkt sich. Gute Idee, gut lesbar. Aber der Unterbau rückt dabei rund 6 px nach links (Nr 1372), der Wischkopf schrumpft vom breiten Fächer zum Knäuel, das Blau der Hose wechselt (Nr 1374). Weiterhin offen. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## mutter (Finale, Wohnzimmer; Standhöhe 195 px mal 0,95 = 185 px gegen Max 174 px)

Die Raumaufnahmen zeigen die Mutter trotz der Angabe „finale/wohnzimmer“ auf dem Dachboden hinter Opa (dunkel abgeschattet); bei `idle` (Position 77,330) ist sie gar nicht im Ausschnitt. Ihr Platz im Wohnzimmer ist damit nicht geprüft.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | nicht geprüft (Aufnahme zeigt sie nicht); rechnerisch 1,07 von Max | Engine | Vier Zellen (Folge 1 2 3 0), 1-px-Hub von Kopf und Schultern, kein Blinzeln zu erkennen. Profil, Pferdeschwanz, Jacke ruhig. Der Schlüssel an der hängenden Hand ist ein dunkles Bündel aus wenigen Bildpunkten, im Raum nicht als Schlüssel lesbar (vgl. extern Nr 1393). |
| talk | sauber | brauchbar | wie idle | Engine | Mund öffnet sich lesbar (Zelle 5), sonst nur der Hub (Nr 1400, Geschmack). |
| reden_pose | sauber | brauchbar | wie idle | nie aufgerufen (keine MUT-Zeile mit reden_pose) | Vier fast gleiche Zellen, nur 3 × 3 Bildpunkte am Mund (Nr 1403). Unbenutzt (R6-AN-301). |
| durchatmen | brauchbar | brauchbar | Dachboden-Aufnahme: bleibt am Platz | gesten_finale.gd:40 (FI_WOHN_MUT_0240) | Zwei Zellen, 8 Bilder: Augen zu, Kinn und Schultern hoch, 0,7 s gehalten, zurück. Lesbar und passend zur Zeile „Ich frage nicht.“ Kein Ausatmen (Nr 1379, Geschmack). In der Pose andere Schuhe (dunkle Kappen) und ein anderer Handumriss (Nr 1375, weiterhin offen). |
| liste_lesen | brauchbar | brauchbar | bleibt am Platz | gesten_finale.gd:42 (FI_WOHN_MUT_0270) | Fünf Zellen, 22 Bilder, 2,9 s: Zettel mit beiden Händen, Blick senkt sich, Finger einzeln lesbar, Zettel bleibt gleich groß. Gesicht in Zelle 2 weicher, Mundstrich fehlt fast (Nr 1376, weiterhin offen), Jeans flächiger und Schuhe mit dunklen Sohlen (Nr 1375). Hände springen im ersten Bild aus dem Hängen bis vors Gesicht (Nr 1377). Der Schlüssel verschwindet für die Dauer der Geste. |
| zettel_hinhalten | brauchbar | brauchbar | bleibt am Platz | gesten_finale.gd:41 (FI_WOHN_MUT_0260) | Zwei Zellen: aus dem Profil in eine Dreiviertelansicht, eine Hand in der Hüfte, die andere hält den Zettel vor; 0,7 s. Hände und Zettel klar, Ausdruck passt. Harter Ansichtswechsel ohne Zwischenbild, Füße springen auseinander (Nr 1378). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## oma (Finale, Treppenhaus; Skala 0,91, 172 px gegen Max 172 px). Nur `massband`, die übrigen Animationen ersetzt ein offener PR.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| massband | brauchbar | brauchbar | in Ordnung (gleich groß wie Max, steht auf den Dielen neben der Tür, Türrahmen deutlich höher) | nie aufgerufen (nicht in gesten_finale.gd; R6-AN-301) | Zwei Zellen, 9 Bilder: Oma spannt das Band zwischen beiden Händen, 0,7 s. Finger lesbar, Brille und Dutt bleiben. Das Band ist hautfarben und läuft an der Unterarmkante entlang, im Raum liest es sich als dünner Stock (extern Nr 1408). Rocksaum rutscht in der Pose 5 px tiefer, die Handtasche schwenkt vor den Bauch (Nr 1380, weiterhin offen). |

## ramses (Welt 2; Aufnahme Dachboden, Skala 0,94, 189 px gegen Max 178 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,06 von Max; steht technisch hinter Opa) | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln. Krummstab und Geißel in einer Hand klar getrennt, Kopftuchstreifen ruhig. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich (Zellen 4, 5 dunkler Mundraum). R5-AN-11 („zwei Posen, kein Mund“) ist damit erledigt. Kein Arm. |
| talk_alt | sauber | brauchbar | in Ordnung | nie aufgerufen | Vier Zellen, kleine helle Kerben am Haubenrand in 1 und 3 (extern Nr 1095). Unbenutzt (R6-AN-301). |
| reden_pose | brauchbar | brauchbar | in Ordnung | nie aufgerufen (keine RAM-Zeile mit reden_pose) | Zwei Posen je 750 ms in Dreiviertelansicht (Stand ist Profil): Krummstab quer an der Hüfte, dann erhoben. Gesicht dort glatter und heller gezeichnet als im Stand. Unbenutzt (R6-AN-301). |
| unentschlossen | brauchbar | brauchbar | in Ordnung | gesten_welt_2.gd:28, 29, 146, 149, 152, 155 („mit“) und Ruhe-Geste Z. 252 | 43 Bilder aus 5 Zellen, 5,2 s: Blick, dann dreht der Körper aus dem Profil in die Dreiviertelansicht, Krummstab sinkt, hebt sich, beide Zeichen auseinander. Lesbar als Abwägen, Hände und beide Zeichen in jeder Zelle vollständig. Der Wechsel Profil zu Dreiviertel (Zelle 1 auf 2) ist ein harter Schnitt, das Gesicht wechselt dabei die Zeichenart (dünnere Kontur, anderes Auge), die Schärpe rückt in die Mitte. |
| zepter_tauschen | brauchbar | brauchbar | in Ordnung | gesten_welt_2.gd:30 (W2_THRO_RAM_0340) und Ruhe-Geste Z. 252 | 35 Bilder aus 5 Zellen, 4,2 s: Zeichen kreuzen und wechseln die Seite, gut zu verfolgen. Ab Zelle 1 werden Gesichtsschatten und Konturen dunkler, der Schurz bekommt einen schwarzen Bund (extern Nr 1044, weiterhin offen). Am Ende springen die Zeichen in einem Bild zurück in die Standhand. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## toadi (Welt 1; im Finale nur Einblendung; Aufnahme Dachboden, Skala 0,96, 104 px gegen Max 181 px)

In dieser Aufnahme steht zusätzlich Ramses im Raum (Rest einer früheren Aufnahme, kein Spielzustand).

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (0,57 von Max, reicht ihm bis zur Brust, passt zur kleinen Figur; steht technisch vor Opas Beinen) | Engine | Vier Zellen, Hut und Kopf heben sich 1 px, kein Blinzeln. Gefaltete Hände, Hutstreifen, rote Wangen ruhig. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund geht deutlich auf (roter Mundraum), bei der kleinen Figur gut zu sehen. |
| talk_alt | sauber | brauchbar | in Ordnung | nie aufgerufen | Vier Zellen, Mund und Brauen. Unbenutzt (R6-AN-301). |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen (keine TOA-Zeile mit reden_pose) | Acht Zellen, die Hände sinken von der Brust und öffnen sich, Mund geht mit. Die flüssigste Redefolge dieser Gruppe, aber unbenutzt (R6-AN-301). Ärmelenden als helle Rechtecke (extern Nr 993). |
| auf_max_zeigen | sauber | brauchbar | in Ordnung | gesten_welt_1.gd:14 („vor“), 110, 112, 114, 116, 118 („mit“) | Sechs Zellen, 10 Bilder, 1,4 s: Arm löst sich von der Brust und streckt sich in vier Stufen, Zeigefinger in Zelle 5 erkennbar, zurück über 4 und 2. Sauber gezeichnet. Der gestreckte Finger steht nur 2 Bilder (extern Nr 947, weiterhin offen); im Dorf bei Skala 0,53 zu klein (R5-AN-53). |
| haende_ringen | sauber | brauchbar | in Ordnung | gesten_welt_1.gd:109, 111, 113, 115, 117, 119 („mit“), Ruhe-Geste Z. 167 | Sechs Zellen, 0,8 s: Die Hände bleiben fast deckungsgleich vor dem Kittel, das Ringen ist nicht zu erkennen (extern Nr 961, weiterhin offen). Was trägt, ist das Gesicht: besorgter Mund, Brauen. |
| keuchen | brauchbar | brauchbar | in Ordnung | room_dorfplatz.gd:193, room_thronsaal.gd:283, dialog_maklerin.gd:90, gesten_welt_1.gd:17 | Vier Zellen zu 180 ms: vorgebeugt, Atemwölkchen vor dem Mund. Lesbar. Hut schmaler mit senkrechter Kante, Schuhe 2 px über der Standlinie und rund 4 px versetzt (extern Nr 948, weiterhin offen). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## waldemar (Welt 1; im Finale nur Abspann über Foto, finale.gd:1303; Aufnahme Dachboden trotz Angabe „wohnzimmer“, Skala 0,96, 259 px gegen Max 181 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | technisch: 1,43 von Max, der Kopf reicht bis an die Lampe, für die Dachschräge zu groß; steht im Finale aber nie im Raum | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln. Weste, Fliege, Buch unterm Arm, Zehen sauber. |
| talk | sauber | brauchbar | wie idle | Engine | Mund ändert sich nur in 14 bis 22 Bildpunkten unter der großen Nase (gemessen), bei 270 px Figurhöhe kaum zu sehen; sonst der Hub. |
| talk_alt | brauchbar | brauchbar | bei dieser Aufnahme nicht im Ausschnitt (Position 77,330) | nie aufgerufen | Zelle 1: durchsichtiger Schlitz 20 px zwischen Schulter und Oberarm (x 114–133, y 103), Zelle 3 kleiner Schnitt am Brustrand. Extern Nr 915, weiterhin offen. Unbenutzt (R6-AN-301). |
| reden_pose | brauchbar | brauchbar | wie idle | nie aufgerufen (keine WAL-Zeile mit reden_pose) | 26 Bilder aus 6 Zellen: Zeigearm, Hand aufs Buch, Arm sinkt. Zeigefinger und Hände gut. Gesicht ohne die dunklen Züge des Stands, Nase als helle Fläche (extern Nr 969, weiterhin offen). Unbenutzt (R6-AN-301). |
| regelbuch | brauchbar | brauchbar | wie idle | gesten_welt_1.gd:28, 29 („vor“), 120 bis 135 („mit“), zusammen 18 Zeilen | 14 Bilder aus 5 Zellen, 1,7 s: Finger am Kinn, blättern, Buch auf, Buch zu mit erhobener Faust. Buch und Finger in jeder Zelle klar, gut lesbar. In den Zellen 1 und 2 ist der Kopf dunkler mit größerer hängender Nase und schwerer Braue, die Weste endet als Gürtellinie über dem Bauch. Ende in Zelle 4 (Faust oben), dann Sprung in den Stand. |
| musical | schwach | brauchbar | Arm ragt in Zelle 4 über den Kopf, in der Aufnahme bis vor den Kalender | gesten_welt_1.gd:33, 34 (statt talk, W1_WALD_WAL_0490 und 0500) | 26 Bilder aus 6 Zellen, 3,4 s: Mund auf, Arm hebt sich in Stufen bis über den Kopf, Hand aufs Herz. Als Singen gut lesbar, Finger der offenen Hand einzeln. Aber die Zellen 2, 4 und 5 sind anders gemalt als 0, 1 und 3: dicke dunkelblaue Konturen, fleckiges dunkleres Grün, kleinerer Kopf. Bei der Folge 1 2 3 4 3 2 1 5 flackert die ganze Figur alle 260 ms zwischen zwei Zeichenarten (extern Nr 951, weiterhin offen). Im Wald zudem außerhalb des Bildes (R5-W1-17). |
| fussbad | schwach | brauchbar | wie idle | gesten_welt_1.gd:30 (W1_BRUE_WAL_0960, halten 3,2 s) | 20 Bilder aus 6 Zellen: Fuß in den Zuber, hinsetzen, planschen. Seit dem 21.11. von 2 auf 6 Zellen erweitert, das Planschen ist jetzt da. Die Zellen 1, 3 und 5 haben dicke dunkle Konturen und einen kleineren dunklen Kopf, 2 und 4 feine rotbraune Linien: Flackern bei jedem Planschen (extern Nr 952, weiterhin offen). Der Zuber ist in 1, 3, 5 klein und dunkel, in 2 und 4 breiter und hell und hat dort einen durchsichtigen Schlitz von 67 px über die ganze Breite (y 306). Waldemar sitzt ohne Sitz in der Luft; Zuber erscheint und verschwindet mit der Geste (Nr 906, weiterhin offen). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## zeldina (Welt 1, mit Karton und Schwert; Aufnahme Dachboden, Skala 0,96, 188 px gegen Max 181 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,04 von Max; steht technisch hinter Opa) | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln. Karton, Schwert quer darauf, weiße Handschuhe, Krönchen ruhig. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich lesbar (Zelle 5), sonst nur der Hub. |
| talk_alt | sauber | brauchbar | in Ordnung | nie aufgerufen | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| reden_pose | sauber | rund | in Ordnung | gesten_welt_1.gd:136 ff. (statt talk, 14 Zeilen) | 21 Bilder aus 6 Zellen, 2,3 s: Die freie Hand löst sich vom Karton, hebt sich mit gespreizten Fingern, zeigt, legt sich zurück; Mund geht mit. Karton und Schwert bleiben fest. Kleid eine Spur dunkler als im Stand (Mittel 34/77/68 gegen 39/85/71), fällt nicht auf. |
| kiste_schwert | schwach | brauchbar | in Ordnung (Karton steht rechts auf dem Boden) | gesten_welt_1.gd:188 (Ruhe-Geste im Luftschloss, alle 20 bis 40 s) | 14 Bilder aus 10 Zellen, 1,8 s: absetzen, Schwert greifen, heben, prüfen, zurücklegen, Karton aufnehmen. Mit den Zwischenzellen 7 und 6 ist der Ablauf jetzt verständlich (extern Nr 911 zum fehlenden Absetzen: erledigt). Aber die Zellen sind verschieden groß gezeichnet: Haarbreite 25 px in Zelle 1, 28 im Stand, 34 in Zelle 2, 37 in Zelle 7 (gemessen), der Kopf pumpt also beim Bücken um die Hälfte; in 4 und 5 dreht das Gesicht in die Dreiviertelansicht mit anderen Augen. Der getragene Karton ist rund 50 px breit, der abgestellte 62 px. Alt A-04 (21,9 % Größenabweichung), weiterhin offen. Zelle 7: durchsichtiger Schlitz 17 px an der Schwertspitze. Handschuhe und Schwertgriff in sich sauber. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## zeldina_finale (Finale, Dachboden und Wohnzimmer, geladen bei finale.gd:439; Skala 0,94, 184 px gegen Max 178 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,04 von Max, Kopf auf Höhe der oberen Anzeigen der Maschine, Stiefel auf den Dielen; bei `abstauben` frei zwischen Maschine und Sessel zu sehen) | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln. Stabhand mit Daumen und Fingern, freie Hand als Faust, Krönchen. Der Stab ist dünn und dunkel und verliert sich vor dem Hintergrund (extern Nr 175). Kleid petrol, im Blatt `zeldina` (Welt 1) grün. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich lesbar (Zelle 5 rot), Stab und Hand senken sich 1 px mit (Nr 1402, Geschmack). |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen im Finale (die 14 ZEL-Zeilen stehen in gesten_welt_1.gd) | Vier Zellen, nur 3 × 3 Bildpunkte am Mund (Nr 1405). Unbenutzt (R6-AN-301). |
| abstauben | brauchbar | brauchbar | in Ordnung | gesten_finale.gd:15 (FI_RUF_NAR_0060) | 16 Bilder aus 4 Zellen, 1,9 s: Hand an die Hüfte, dann drei graue Staubflöckchen am Rock, die zwischen zwei Lagen wechseln. Die Hand streicht nicht, sie liegt nur auf; ohne die Flöckchen wäre nichts zu erkennen (extern Nr 1385, weiterhin offen). Zelle 2 dreht den Oberkörper kurz zum Betrachter, der Unterrock wird fast schwarz (Nr 1390). |
| decke_ansehen | brauchbar | brauchbar | in Ordnung | gesten_finale.gd:25 (FI_AUFL_NAR_0190, halten 2,5 s) | Zwei Zellen: Kopf in Dreiviertelansicht nach oben, Finger am Kinn, Stab bleibt in der anderen Hand. Als Pose gut lesbar und hübsch. Harter Schnitt aus dem Profil, das Gesicht ist in der Pose anders gezeichnet (größere Augen), Rock schmaler. |
| kuchenteller | brauchbar | brauchbar | in Ordnung (Teller links ragt in der Aufnahme vor die Maschine) | gesten_finale.gd:37 (FI_WOHN_ZEL_0370) | 13 Bilder aus 3 Zellen, 1,6 s: greift nach hinten zum Teller, hält ihn frontal vor der Brust und lacht. Teller mit Rand und Kuchenstück in 2-facher Größe klar, im Raum ein dunkler Fleck vor dem dunklen Mieder (extern Nr 1387, weiterhin offen). Frontalgesicht mit offenem Lachen passt, ist aber ein dritter Gesichtstyp neben Profil und Dreiviertel. |
| massband | brauchbar | brauchbar | in Ordnung | nie aufgerufen (nicht in gesten_finale.gd; R6-AN-301) | Zwei Zellen: Band zwischen beiden Händen auf Schulterhöhe, Stab steckt mit in der rechten Faust. Band hell und dünn, liest sich als Stock (extern Nr 1388). |
| zauberstab_einsetzen | sauber | brauchbar | in Ordnung (Funken auf Brusthöhe von Opa) | gesten_finale.gd:19 (FI_RAET_NAR_0030), Hinweis finale.gd:714 | 18 Bilder aus 4 Zellen, 2,2 s: zielt mit beiden Händen, Funkenstern, richtet sich auf. Entschlossenes Gesicht, Stab und Hände klar, Funken in Orange gut sichtbar. Jede der drei Posen steht 0,6 bis 1 s, der Stern steht starr und verschwindet im selben Bild wie die Arme (extern Nr 1357, weiterhin offen); Stabende in Zelle 1 als T-Stück (Nr 1409). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## zeldina_stab (Welt 1, Variante nach `stab_fangen`, room_thronsaal.gd:31 und :165; Aufnahme Dachboden, 184 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (wie zeldina; steht technisch hinter Opa) | Engine | Wie zeldina, dazu der Stab senkrecht in der vorderen Hand. Hand, Karton und Schwert sauber, 1-px-Hub, kein Blinzeln. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich (Zelle 5), sonst nur der Hub. |
| talk_alt | sauber | brauchbar | in Ordnung | nie aufgerufen | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

Dem Blatt fehlt `reden_pose`; was die 14 ZEL-Zeilen mit `reden_pose` nach dem Stabfang zeigen, ist nicht geprüft.

# Teil Welt 4, zweiter Teil (60 Animationen)

## sicherheitsmann (Empfang, vor dem Aufzug; Skala 0,71, 153 px gegen Max 135 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | Größe in Ordnung (1,14 von Max, gut einen Kopf größer, Aufzugtür deutlich höher, Schuhe und Schatten auf dem Boden). Aber: im Raum läuft in der oberen Atemlage eine 1 px hohe durchsichtige Naht quer durch die Brust, die gelbe Tür scheint durch (R6-AN-304) | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln (Sonnenbrille). Knopf im Ohr, verschränkte Arme, Hände als kleine helle Flecken auf Schwarz lesbar; Ärmel und Sakko gehen ineinander über (extern Nr 172). |
| talk | sauber | brauchbar | wie idle, Naht auch hier (Raumbild 0 und 11) | Engine | Mund öffnet sich lesbar (Zellen 4, 5 rot), bei dem kahlen Kopf gut zu sehen. Arme bleiben verschränkt. |
| reden_pose | sauber | brauchbar | wie idle, Naht in Raumbild 10 und 11 | nie aufgerufen (keine SIC-Zeile mit reden_pose) | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| seitschritt | brauchbar | rund | in Ordnung (Ausfallschritt bleibt vor der Tür, Schatten geht mit); nach der Geste wieder die Naht | gesten_welt_4.gd:111 (W4_EMPF_SIC_0180, „mit“) | 30 Zellen zu 90 ms, 2,7 s: Arme lösen sich, weiter Schritt, flache Hand nach vorn, 1 s gehalten. Die flüssigste Geste der Gruppe, Stopp-Hand mit Fingern, Faust an der Hüfte, Gesicht bleibt. Schwächen: Im Lauf verlieren Brille, Ohr und Revers Zeichnung, große schwarze Flächen (extern Nr 1339); beide Füße gleiten zugleich auseinander (Nr 1296, weiterhin offen); Ende in der Stopp-Pose, dann Sprung zurück in die verschränkten Arme (Ende zu Ruhe 9643 px). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## sitcom_mutter (Sitcom-Küche, rechts am Tresen; Skala 0,76, 147 px gegen Max 146 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (gleich groß wie Max, Tresen bis zur Hüfte, Füße auf dem Bühnenboden; steht am rechten Bildrand, extern Nr 147) | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln. Flächiger Sitcom-Stil, Hände in den Hüften mit Fingern, Schürzenmuster ruhig. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich lesbar (Zellen 4, 5), Hände bleiben in den Hüften. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen (keine SMU-Zeile mit reden_pose) | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| reden_huefte | brauchbar | schwach | in Ordnung | gesten_welt_4.gd:44 (W4_SIT_SMU_0010, „mit“) | Zwei Zellen, 9 Bilder: Mund auf, mehr nicht; die Hände liegen schon im Stand an der Hüfte (extern Nr 1340). Was sich sichtbar ändert, ist das Falsche: Das Schürzenmuster verwäscht und die Schürze wird rund 10 px länger, das Auge wird größer (Nr 1216, weiterhin offen). Als Geste nicht zu erkennen. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## sitcom_sohn (Sitcom-Küche, Position 1000,304; rechnerisch 146 px gegen Max 148 px)

Keine Raumbilder: Der Sohn steht zu Beginn rechts außerhalb des Kameraausschnitts (Vater bei x 700 erscheint im Bild bei 440, der Sohn läge bei 740). Größe im Raum deshalb nur gerechnet.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | nicht geprüft (nicht im Ausschnitt); rechnerisch 0,98 von Max | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln. Kappe verkehrt herum, Hände in den Hosentaschen, Grinsen, weiße Schuhe: klar und stabil. |
| talk | sauber | brauchbar | nicht geprüft | Engine | Mund öffnet sich lesbar (Zelle 5 rot), sonst nur der Hub. |
| reden_pose | sauber | brauchbar | nicht geprüft | nie aufgerufen (SOH-Zeilen nutzen zeigen, arme_verschraenken, schulterzucken) | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## sitcom_vater (Sitcom-Küche, vor dem Tresen; Skala 0,76, 148 px gegen Max 146 px)

Der Gegenstand im Arm ist laut Skript die „Keksdose in Form eines Huhns“ (W4_SIT_MAX_0150); die Animationsnamen `dose_*` passen also zum weißen Huhn.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (gleich groß wie Max, Tresenkante auf Bauchhöhe, Pantoffeln und Schatten auf dem Boden) | Engine | Vier Zellen (Folge 2 3 0 1), 1-px-Hub, kein Blinzeln. Huhn-Dose im Arm mit rotem Kamm klar, Finger der Haltehand einzeln, Weste und Hemd ruhig. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund ist ein roter Fleck von 3 × 2 Bildpunkten unter der Nase (Zellen 4, 5), bei Skala 0,76 kaum zu sehen; sonst nur der Hub. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen (keine VAT-Zeile mit reden_pose) | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| dose_streicheln | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:140 (Ruhe-Geste vor R3, alle 15 bis 35 s) | Zwei Zellen, 8 Bilder: Kopf neigt sich zur Dose, die Hand liegt auf dem Huhnkopf, weicher Blick. Als Pose nett und lesbar. Kein Streichen (eine Lage, 0,6 s); Kopf und Frisur sind in der Pose runder gezeichnet, die Dose ist größer und gedreht (10 neue Farben). Extern Nr 1300, weiterhin offen. |
| dose_umklammern | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:47 (W4_SIT_VAT_0070, „mit“) | Zwei Zellen, 9 Bilder: drückt die Dose mit beiden Armen an die Brust, Mund offen, Oberkörper kippt 2 px. Lesbar, dem Streicheln aber sehr ähnlich (Nr 1300). Hose in der Pose mit dunkleren Faltenstrichen. |
| idle_leer | sauber | brauchbar | Größe in Ordnung; in der Aufnahme steht vor den verschränkten Armen ein blassgelber Umriss der Huhn-Dose (Gegenstand der Szene, die im Anfangszustand noch da ist; kein Spielzustand, siehe „Nicht geprüft“) | welt_4.gd:848–850 (nach W4_KEKSDOSE_KAPUTT oder R3) | Vier Zellen, verschränkte Arme mit Fäusten, sonst wie idle. Sauber, passt nahtlos zum Stand mit Dose (546 px Unterschied, nur Arme). |
| talk_leer | sauber | brauchbar | wie idle_leer | welt_4.gd:854 | Sechs Zellen, Mund wie bei talk, in den Zellen 1 und 4 dunklere Augenpartie. Arme bleiben verschränkt. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## sitcom_vater_kiste (Variante im Spukhaus-Keller, welt_4.gd:793 und :1977; Aufnahme in der Sitcom-Küche, Skala 0,76, 124 px gegen Max 146 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | Küche: in Ordnung (sitzend 0,85 von Max, Kiste steht auf dem Boden). Der echte Ort Spukhaus-Keller ist nicht aufgenommen (extern Nr 217 „zu klein“ deshalb nicht nachgeprüft) | Engine | Vier Zellen (Folge 3 0 1 2), Oberkörper 1 px, kein Blinzeln. Sitzt zusammengesunken auf der Holzkiste, Hände auf den Knien, finsterer Blick: klare, stimmige Pose. |
| talk | sauber | brauchbar | wie idle | Engine | Mund als roter Fleck (Zellen 4, 5), Hände bleiben auf den Knien (extern Nr 1343, Geschmack). |
| reden_pose | sauber | brauchbar | wie idle | nie aufgerufen | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## super_siegfried (Kapitolis, vor dem Kiosk; Skala 0,90, 194 px gegen Max 170 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,14 von Max, schwebt rund 10 px über dem Gehweg mit Schatten darunter, Kioskdach knapp über dem Kopf) | Engine | Sechs Zellen (Folge 1 2 3 4 5 0), 1-px-Hub, müder Blick. Der Mund bleibt zu: das Gähnen im Stand aus extern Nr 1301 ist nicht mehr da (erledigt). Brezel-Emblem, Cape, hängende Hand mit Fingern sauber. Er schwebt, wippt aber nicht. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich lesbar (Zelle 5 rot), sonst nur der Hub. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen (SIE-Zeilen nutzen gaehnen, salutieren, zurueckschweben) | Vier Zellen mit weit offenem dunklem Mund (1, 3), deutlicher als talk. Unbenutzt (R6-AN-301). |
| salutieren | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:101 (W4_FABR_SIE_0320, „mit“) | Zwei Zellen, 9 Bilder: Hand an die Stirn, Kopf dreht in die Dreiviertelansicht, 0,6 s. Lesbar, Hand und Ärmel klar. In der Pose bekommen die braunen Stiefel orange Schäfte, die Frisur wird glatter, die Augenlinien fallen weg (extern Nr 1344). Harter Schnitt hin und zurück. |
| zurueckschweben | brauchbar | brauchbar | in Ordnung (kippt rund 20 px nach hinten vor die Kioskwand, Schatten bleibt) | gesten_welt_4.gd:97 (W4_KAPI_SIE_0240, „mit“) | Zwei Zellen, 8 Bilder: verschränkte Arme, Körper kippt samt Cape nach hinten, Augen zu. Witzig und sofort lesbar. Ein einziger Schnitt in die Schräglage und nach 0,56 s zurück, kein Ausschweben (extern Nr 1302, Geschmack). Stiefel auch hier mit orangen Schäften, Cape dunkler. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## troedel_experte (Glücksrad-Studio, rechts; Skala 0,94, 184 px gegen Max 176 px). `gluecksrad` und `schaetzen` ersetzt ein offener PR.

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | Größe in Ordnung (1,05 von Max, etwa so groß wie der Moderator am Pult). In der Aufnahme steht Max genau vor ihm, nur Kopf und Lupe sind zu sehen (Aufnahmeplatz von Max, kein Fund am Spiel) | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln. Schmale Figur, Lupe mit violettem Glas vor dem Auge, Haltehand mit Fingern, Tweedsakko ruhig. |
| talk | sauber | brauchbar | wie idle | Engine | Mund öffnet sich lesbar (Zellen 4, 5), Lupe bleibt vor dem Auge. |
| reden_pose | sauber | brauchbar | wie idle | nie aufgerufen | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## wettkandidat (Zappmanns Studio, vor dem goldenen Sofa; Skala 0,72, 136 px gegen Max 133 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,02 von Max, Sofalehne auf Hüfthöhe, Schuhe auf dem Boden) | Engine | Vier Zellen, 1-px-Hub. Augenbinde, Stift am Mund, Schachtel mit Stiften in der anderen Hand, Finger einzeln: klar und eigen. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich um den Stift herum (Zellen 4, 5), lesbar; Stift bleibt am Mund. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| buntstift | brauchbar | brauchbar | in Ordnung (Ausfallschritt und erhobener Arm bleiben vor dem Sofa) | gesten_welt_4.gd:130 (Ruhe-Geste in Zappmanns Studio) | 26 Bilder aus 3 Zellen, 3,9 s: vorbeugen und kosten (1,2 s), aufrichten, Stift triumphierend hoch mit offenem Lachen (1 s). Die Pointe ist ohne Text verständlich, Gesicht und Hände in allen drei Zellen sauber, Weste farbgleich (gemessen). Schwächen: nur drei Standbilder mit harten Schnitten; in Zelle 1 springen die Beine auf, die vordere Sohle wandert 5 px (extern Nr 1304, weiterhin offen); in Zelle 2 stehen die Schuhe 4 px über der Standlinie (Fuß 187 statt 191), der hochgehaltene Stift ist nur ein dunkler Splitter. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## wonder_wilma (Kapitolis, auf der Straße; Skala 0,90, 166 px gegen Max 170 px)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (0,98 von Max, steht auf dem Asphalt neben dem Amboss; Pixel sitzt in der Aufnahme vor ihren Füßen) | Engine | Vier Zellen, 1-px-Hub, kein Blinzeln. Locken, Stirnband, Body, Stulpen, aufgerolltes Seil in der hinteren Hand: klar, Finger am Seil lesbar. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich lesbar (Zelle 5 rot), sonst nur der Hub. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen (WIL-Zeilen nutzen seil_schwingen, seil_werfen, zeigen) | Vier Zellen, nur Mund. Unbenutzt (R6-AN-301). |
| seil_schwingen | brauchbar | brauchbar | in Ordnung (Schlaufe ragt bis vor die rote Hauswand, bleibt im Bild) | gesten_welt_4.gd:96 (W4_KAPI_WIL_0110, „mit“) und :154 (Ruhe-Geste in Kapitolis) | 16 Bilder aus 5 Zellen zu 90 ms: aus dem Profil in eine Dreiviertelansicht mit gebeugten Knien, Lasso als große Ellipse über dem Kopf, drei Umläufe. Sofort lesbar. Die hintere Hand ist jetzt eine leere Faust: das zweite Seil aus extern Nr 1413 ist weg (erledigt). Die Ellipse steht fast starr, nur helle Abschnitte und das Verbindungsstück wandern (Nr 1305, weiterhin offen); Stulpen und Schuhe verlieren Rippen und Schnürung (Nr 1345). Harter Schnitt vom Stand in die Wurfhaltung und zurück. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |

## zappmann (Zappmanns Studio; Skala 0,75, 156 px gegen Max 144 px)

Die Aufnahme spielt alle Folgen am Stehplatz (450,306). Die Sitzfolgen zeigen ihn dort neben dem Sofa in der Luft; im Spiel sitzt er bei `ZAPP_SOFA` (365,288, welt_4.gd:306). Der Sitz auf dem Sofa ist damit nicht geprüft (dazu R6-W4-213).

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,08 von Max, Sofalehne auf Hüfthöhe, goldene Schuhe auf dem spiegelnden Boden) | Engine | Vier Zellen (Folge 1 2 3 0), 1-px-Hub, kein Blinzeln (getönte Brille). Showpose mit ausgebreiteten Armen, beide Hände offen mit Fingern, Tolle, Goldjacke, Holster mit Fernbedienung: die klarste Standfigur der Gruppe. |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund öffnet sich breit mit Zahnreihe (Zellen 4, 5), gut lesbar. Arme bleiben ausgebreitet. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen (keine ZAP-Zeile mit reden_pose) | Vier Zellen mit breitem Lachen, nur Mund. Unbenutzt (R6-AN-301). |
| sitzen | sauber | schwach | Sitz nicht geprüft (siehe oben) | welt_4.gd:819 (als `talk_animation`), :821, :823 (als `idle_animation`), cq_raum.gd:1602 | Ein einziges Bild, als Ruhe und als Reden zugleich: zurückgelehnt, Arm mit Zeigefinger ausgestreckt, Lächeln. Die Pose ist sauber gezeichnet. Im Sitzen atmet er nicht und redet ohne Mund, in jeder Zeile ohne eigene Geste steht ein Standbild (R6-AN-305, nur gelesen). |
| sofa_klopfen | brauchbar | rund | in Ordnung | gesten_welt_4.gd:114 (W4_STUD_ZAP_0030, „mit“) | 19 Zellen zu 100 ms: Der vordere Arm senkt sich flüssig, die Hand bleibt 0,6 s flach unten, hebt sich wieder. Weiche Bewegung ohne Sprung zum Stand. Liest sich als Einladung, kein Klopfen, weil die Hand nicht federt (extern Nr 1308, weiterhin offen). In den Laufzellen glattere Tolle und weniger Glanz als im gemalten Stand (Nr 1346). |
| starren | brauchbar | brauchbar | Sitz nicht geprüft | gesten_welt_4.gd:118 (W4_STUD_ZAP_0240, „mit“) | 30 Zellen zu 90 ms im Sitzen: Arm bleibt ausgestreckt, 2 s lang ändert sich fast nichts, in den letzten sechs Zellen geht der Mund auf. Der Schreck sitzt nur im Mund, die Augen hinter den braunen Gläsern sind nicht zu lesen, Brillenrahmen und Haaransatz rutschen dabei (Nr 1309, weiterhin offen). |
| fernbedienung | brauchbar | schwach | Sitz nicht geprüft; in der Aufnahme springt die Figur sichtbar zur Seite | gesten_welt_4.gd:122 (W4_STUD_ZAP_0390, „mit“) | Zwei Zellen, 14 Bilder: Gesicht in den Händen, dann zurückgelehnt mit der Fernbedienung in der vorgestreckten Hand. Beide Bilder für sich gut (Hände vor dem Gesicht, ernste Miene). Zwischen ihnen springt die waagerechte Mitte um 30 px, der Sitzpunkt rutscht mit, die Fernbedienung ist ohne Griff zum Holster da (Nr 1222 und 1311, weiterhin offen). |
| aufstehen | brauchbar | rund | in Ordnung (endet in der Showpose am Stehplatz) | welt_4.gd:828 (`_zappmann_sitzt(false, true)`) | 33 Bilder aus 32 Zellen zu 100 ms: vorbeugen, hochdrücken, Hand ans Holster, Arme breiten sich aus. Flüssig, Gewicht stimmt, endet bildgleich im Stand. Die Fernbedienung verschwindet aus der Hand, bevor sie das Holster erreicht (Nr 1311); Schuhe wandern beim Hochkommen (Fuß 208 bis 211). |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |


## zombie (Friedhof, rechts neben der Tanzfläche zwischen den Grabsteinen; Skala 0,74, 144 px gegen Max 141 px)

Bekannt und hier nicht neu gemeldet: Im Raum steht ein Zombie statt sechs (R6-W4-109).

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (1,03 von Max, Schuhe auf dem Weg, der Raum tönt den gelben Anzug braun) | Engine | Vier Zellen (Folge 1 2 3 0), 1-px-Hub, kein Blinzeln. Disco-Pose: Zeigefinger hoch, grüne Hand in der Hüfte mit einzelnen Fingern, zerrissener Anzug, Krawatte, ein Auge gelb. Klar lesbar. |
| talk | sauber | brauchbar | in Ordnung | Engine | Nur vier Zellen zu 154 ms (0,62 s) statt der sechs Mundstufen der anderen Figuren. Der Kiefer klappt in zwei Zellen auf, sonst steht alles. Als Zombie-Mümmeln lesbar, aber sichtbar gleichförmiger als die übrigen Redefolgen. |
| ins_grab | brauchbar | brauchbar | in Ordnung (Erdhügel liegt auf dem Weg, Pixel sitzt daneben, nichts verdeckt) | gesten_welt_4.gd:74 (W4_FRIE_MAX_0200, „bleibt“) | 16 Bilder aus 7 Zellen zu 110 ms: Erde sammelt sich an den Füßen, er steht auf dem Hügel, hockt sich hinein, steckt bis zur Hüfte, Finger wieder hoch. Die Handlung ist lesbar und das Schlussbild (Zelle 6) ist das beste der Folge. In Zelle 3 steht er erst höher und aufrechter, in Zelle 4 schießt ein Bein weit nach rechts: extern Nr 1312, weiterhin offen. Ab Zelle 3 dunklere, dickere Kontur als im Stand. In Zelle 1 ein kleiner durchsichtiger Schlitz (R6-AN-303). |
| aufstehen | brauchbar | brauchbar | in Ordnung, mit Aufnahmegrenze (siehe R6-AN-306) | gesten_welt_4.gd:75 (W4_FRIE_PIX_0220, „mit“) | 22 Bilder zu 120 ms, die Zellen von ins_grab rückwärts, dann Erdreste, die verschwinden, Ende bildgleich im Stand. Derselbe Höhensprung und Beinsprung in Gegenrichtung (Nr 1312, weiterhin offen). Zelle 6: Schlitz von 6 px bei (85,193) am Schuh (R6-AN-303). Im ersten Raumbild der Aufnahme steht der Oberkörper der Ruhepose noch über dem Hügel (R6-AN-306). |
| verbeugen | brauchbar | brauchbar | in Ordnung | gesten_welt_4.gd:30 (W4_FRIE_MAX_0090, „mit“), :174 (Ruhe-Geste auf dem Friedhof) | 10 Bilder aus 7 Zellen zu 100 ms: Kopf und Schultern neigen sich rund 20 px, Beine und Hüfthand stehen. Als knappe Verbeugung lesbar, im Raum bei 144 px eher ein Nicken. Am tiefsten Punkt (Zellen 3, 4) liegt die Zeigehand ohne sichtbaren Arm als kleiner Fleck auf dem Haar: extern Nr 1347, weiterhin offen. Kleine Schlitze von 1 bis 2 px in den Zellen 2, 3, 5, 6. |

# Funde

Belege liegen unter `docs/review/2026-12-23/belege/an3/`. Bekannte Funde stehen nur in den Tabellen („weiterhin offen“ mit alter Nummer oder „erledigt“), hier stehen nur neue.

## R6-AN-301 Ungenutzte Folgen in den Blättern (kosmetisch, Kategorie Einbau)

- Fundstelle: Blätter in `game/grafik/figuren/` gegen die Gestentabellen `game/skripte/gesten_welt_1.gd` bis `gesten_welt_4.gd`, `gesten_finale.gd`, `gesten_einsatz.gd` und die Weltskripte.
- Befund: 34 der 119 echten Folgen (ohne `ruhe_gemalt`) ruft kein Code auf.
  - `talk_alt` bei archimedes, hermes, ramses, toadi, waldemar, zeldina, zeldina_stab: der Name kommt in keinem Skript vor. Drei davon tragen bekannte Zeichenfehler (extern Nr 1082, 1090, 915), die damit im Spiel nie zu sehen sind.
  - `reden_pose` bei allen Figuren außer hermes (3 Zeilen) und zeldina in Welt 1 (14 Zeilen). `zeldina_stab` hat keine `reden_pose`; ob die 14 Zeilen nach dem Wechsel auf dieses Blatt noch vorkommen, ist nicht geprüft.
  - `massband` bei oma und zeldina_finale.
  - `arm_drehen`, `rede_geste`, `warten`, `reden_pose` bei modell_0815: `gesten_finale.gd` hat keine Zeile für das Modell, die Zeilen in `gesten_welt_3.gd` (Z. 92, 114) gelten dem Blatt `hausmeister`.
  - Das ganze Blatt `kalle_ohne_laptop` (4 Folgen) lädt nichts; `tools/grafik_fundstellen.py:61` führt es als Quellblatt.
- Beleg: Suche nach den Namen in `game/skripte/` und `game/characters/` (nur gelesen), Spalte „Stelle im Spiel“ der Tabellen.
- Vorschlag: Je Folge entscheiden: einbauen (zum Beispiel `massband` in der Maßband-Szene, `reden_pose` als „statt_talk“ in zwei bis drei langen Zeilen je Figur) oder aus dem Blatt nehmen. Nacharbeit an `talk_alt` lohnt erst nach dieser Entscheidung.

## R6-AN-302 Kalle schrumpft und wächst in `kabel` (wichtig, Kategorie Sprite)

- Fundstelle: Blatt `kalle`, Folge `kabel`, Aufruf `game/skripte/gesten_welt_3.gd:73` (W3_BAS_KAL_0160, „vor“).
- Befund: Zelle 0 (Anfang und Ende, je 360 ms) zeigt Kopf und Oberkörper rund 1,3-mal so groß wie der Stand und wie die Zellen 6, 2 und 3; Zelle 5 liegt dazwischen. In 3,6 s wechselt der Maßstab zweimal. Dazu die bekannten Farbwechsel von Weste und Schuhen (alt W3-15) und der springende Laptop (extern Nr 1104).
- Beleg: `kalle__kabel_zellen_0_6_2_3.png` (Stand und vier Zellen nebeneinander, 2-fach), `kalle__kabel.gif`, `kalle__kabel_pruefblatt.png`.
- Vorschlag: Zellen 0 und 5 auf die Kopfgröße des Stands verkleinern und neu einsetzen, oder die Hocke als einen Bogen im selben Gemini-Chat aus dem Stand neu erzeugen (höchstens vier Posen, Regel in CLAUDE.md).

## R6-AN-303 Durchsichtige Schlitze in einzelnen Zellen (kosmetisch, Kategorie Sprite, Sammelfund)

- Fundstelle und Befund (gezählt mit `werkzeuge/an3_loch.py`, jede Zelle gegen die Standzelle):
  - modell_0815 `reden_pose` Zelle 1: 29 px lange Lücke quer über die Schultern (x 48–76, y 73), der Hintergrund scheint zwischen Kopf und Rumpf durch. Die Folge ist derzeit unbenutzt.
  - waldemar `fussbad` Zellen 2 und 4: 67 bis 68 px über die ganze Zuberbreite (y 306). Aufruf `gesten_welt_1.gd:30`.
  - zeldina `kiste_schwert` Zelle 7: 17 px. Aufruf `gesten_welt_1.gd:188`.
  - zombie `ins_grab` Zelle 1 und `aufstehen` Zelle 6: bis 6 px am Schuh (85,193); `verbeugen` Zellen 2, 3, 5, 6: 1 bis 2 px.
  - Bekannt und weiterhin offen: archimedes `talk_alt` Zelle 1 (Nr 1082), archimedes_handtuch `reden_pose` Zellen 1 und 3 (Nr 1059), waldemar `talk_alt` Zelle 1 (Nr 915), hermes `talk_alt` Zelle 3 (Nr 1090).
- Beleg: `modell_0815__reden_pose_schlitz_zelle1.png` (auf Magenta, 3-fach), `waldemar__fussbad_heller_grund.png`, `zeldina__kiste_schwert_pruefblatt.png`.
- Vorschlag: Die Lochprüfung der Läufe („keine Löcher“) auf alle Gestenzellen ausdehnen und die Zeilen mit der Nachbarzeile schließen. Reihenfolge: zuerst die drei Folgen, die das Spiel aufruft.

## R6-AN-304 Naht quer durch den Sicherheitsmann, wenn er atmet (wichtig, Kategorie Einbau)

- Fundstelle: Empfang (Welt 4), Figur `sicherheitsmann` vor dem Aufzug, Skala 0,71, gespiegelt. Technik: Atem-Kopie in `game/skripte/objekte/cq_figur.gd` Z. 1496–1512, Brustlinie 93 aus `game/daten/figuren_stand.json` Z. 87.
- Befund: In der Raumaufnahme liegt eine 1 px hohe durchsichtige Zeile quer durch die Brust (Zeile 75 des Raumbilds); das Gelb der Aufzugtür scheint durch das schwarze Sakko. Gefunden in `idle` (Raumbild 0), `talk` (0, 11), `reden_pose` (10, 11), `ruhe_gemalt` (11) und nach `seitschritt` (11), also immer in der Ruhe mit gehobener Brust. Auf Schwarz vor Gelb fällt die Zeile sofort auf.
- Beleg: `sicherheitsmann_idle_naht_raum_x4.png` (Raumbild 0 und 1 von `idle`, 4-fach: mit und ohne Naht).
- Vorschlag: Ursache vermutlich Rundung bei gebrochener Skala (1 Quellzeile sind 0,71 Bildschirmzeilen): Kopie und Schnittkante treffen sich nicht auf derselben Bildschirmzeile. Die Kopie zwei statt einer Zeile überlappen lassen oder ihre Lage auf ganze Bildschirmpunkte runden; danach alle atmenden Figuren mit Skala unter 1 vor hellem Grund nachsehen. `werkzeuge/an3_naht.py` sucht die Zeile, liefert aber bei Figuren hinter anderen Figuren Fehlalarme. Bei den übrigen Figuren meines Teils war keine Naht am Bild zu bestätigen.

## R6-AN-305 Zappmann sitzt als Standbild und redet ohne Mund (wichtig, Kategorie Bewegung, nur gelesen)

- Fundstelle: `game/skripte/welt_4.gd:819–823` (`_zappmann_sitzt`): `talk_animation = "sitzen"` und `idle_animation = "sitzen"`; Blatt `zappmann`, Folge `sitzen` mit einem Bild.
- Befund: Solange Zappmann auf dem Sofa sitzt, steht bei jeder Zeile ohne eigene Geste ein einziges Bild: kein Atem, kein Mund. Nur `sofa_klopfen`, `starren` und `fernbedienung` bringen Bewegung. Das Studio ist seine Hauptszene. Im laufenden Spiel nicht nachgestellt (kein Godot), aus Blatt und Skript gelesen.
- Beleg: `zappmann__sitzen_pruefblatt.png`, `zappmann__sitzen.gif` (ein Bild).
- Vorschlag: Aus dem Sitzbild eine Redefolge mit drei bis vier Mundstufen bauen (nur die Mundstelle einsetzen, wie bei den anderen Figuren) und als `talk_animation` setzen; für die Ruhe den 1-px-Hub des Oberkörpers.

## R6-AN-306 Oberkörper der Ruhepose bleibt ein Bild lang stehen, wenn eine Geste beginnt (kosmetisch, Kategorie Einbau)

- Fundstelle: `game/skripte/objekte/cq_figur.gd`: `_geste_spielen` setzt bei Z. 945 `geste_laeuft = true` und spielt die Folge, die Atem-Kopie wird aber erst im nächsten `_process` ausgeblendet (Z. 1499).
- Befund: Im ersten Raumbild von zombie `aufstehen` steht die Kopie des Ruhe-Oberkörpers (bis zur Brustlinie) noch in voller Höhe, darunter schon die Zelle im Erdhügel: zwei Zombies übereinander. Die Aufnahme startet die Geste aus der Ruhe; im Spiel folgt `aufstehen` auf `ins_grab` mit „bleibt“, dort tritt es so nicht auf. Der Mechanismus gilt aber für jede Geste, die aus der Ruhe in der Phase mit gehobener Brust startet. Meist ist das erste Gestenbild dem Stand ähnlich, dann sieht man nichts. Im laufenden Spiel nicht nachgestellt; ob dort ein Bild gezeichnet wird, hängt von der Reihenfolge im Frame ab.
- Beleg: `zombie_aufstehen_raumbild0_atemkopie_x2.png` (Raumbild 0 und 1, 2-fach).
- Vorschlag: Beim Start einer Geste die Kopie sofort ausblenden und den Shader-Wert „aktiv“ auf 0 setzen, nicht erst im nächsten `_process`.

# Die schwächsten zehn

1. kalle `kabel`: drei Maßstäbe in einer Folge, Farbwechsel, springender Laptop (R6-AN-302).
2. waldemar `musical`: flackert zwischen zwei Zeichenarten, und das in zwei Liedzeilen statt des Redens (extern Nr 951).
3. waldemar `fussbad`: dasselbe Flackern, dazu der Schlitz im Zuber (Nr 952, R6-AN-303).
4. zeldina `kiste_schwert`: Kopf pumpt um die Hälfte, Gesicht wechselt die Ansicht (A-04), läuft als Ruhe-Geste alle 20 bis 40 s.
5. modell_0815 `arm_drehen`: Zelle 1 anders gemalt, Stiel wird länger, Arm endet stumpf (Nr 1391, 1350, 1370); derzeit unbenutzt.
6. zappmann `fernbedienung`: zwei gute Bilder, dazwischen 30 px Sprung (Nr 1222, 1311).
7. zappmann `sitzen`: ein Bild für Ruhe und Reden (R6-AN-305).
8. sitcom_mutter `reden_huefte`: als Geste nicht zu erkennen, die Schürze ändert sich statt der Arme (Nr 1340, 1216).
9. modell_0815 `rede_geste`: nur das Gitter leuchtet (Nr 1371); derzeit unbenutzt.
10. zombie `aufstehen` und `ins_grab`: Höhensprung und Beinsprung mitten im Einsinken (Nr 1312).

# Die besten zehn

1. zeldina `reden_pose`: einzige Folge mit sauberem Sprite und runder Bewegung, Hand und Mund gehen zusammen.
2. zappmann `aufstehen`: 32 Zellen, Gewicht stimmt, endet bildgleich im Stand.
3. sicherheitsmann `seitschritt`: flüssigste Geste der Gruppe, Stopp-Hand klar.
4. zappmann `sofa_klopfen`: weiche Armbewegung ohne Sprung.
5. wettkandidat `buntstift`: Pointe ohne Text verständlich.
6. zeldina_finale `zauberstab_einsetzen`: klare Posen, Funken gut sichtbar.
7. toadi `auf_max_zeigen`: saubere Stufen, Finger erkennbar.
8. mutter `liste_lesen`: Hände und Zettel lesbar, ruhige Folge.
9. super_siegfried `zurueckschweben`: witzig und sofort lesbar, trotz nur zwei Zellen.
10. zappmann `idle`: die klarste Standfigur des Teils.

# Nicht geprüft

- Kein laufendes Spiel: alle Aussagen zum Raum stammen aus den vorhandenen Raumaufnahmen der Prüfblätter. R6-AN-305 und R6-AN-306 sind aus Skript und Aufnahme gelesen, nicht im Spiel nachgestellt.
- Archimedes, Ramses, Hermes, Kalle und Toadi stehen im Finale nicht im Raum (nur Einblendung). Ihre Aufnahme auf dem Dachboden ist keine Spielszene; Größe und Stand in ihren eigenen Welten sind hier nicht geprüft.
- Mutter: die Aufnahme zeigt sie trotz Angabe „wohnzimmer“ nicht am Platz, `idle` liegt außerhalb des Ausschnitts. Größe nur gerechnet (1,07 von Max).
- Waldemar: Aufnahme auf dem Dachboden statt im Wald, `talk_alt` außerhalb des Ausschnitts.
- sitcom_sohn: steht außerhalb des Kameraausschnitts, keine Raumbilder; Größe nur gerechnet.
- sitcom_vater_kiste: Aufnahme in der Sitcom-Küche statt im Spukhaus-Keller.
- Zappmann im Sitzen: Aufnahme am Stehplatz statt bei `ZAPP_SOFA`; Sitz auf dem Sofa nicht geprüft.
- Trödel-Experte: in der Aufnahme teils von Max verdeckt.
- Finale-Aufnahmen enthalten Reste früherer Figuren (Ramses bei Toadi, Kalle hinter Modell 08/15); beim Sitcom-Vater in `idle_leer` und `talk_leer` ein blassgelber Dosenumriss (Szenengegenstand im Anfangszustand). Beides Aufnahme, kein Fund.
- Naht der Atem-Kopie (R6-AN-304): nur beim Sicherheitsmann am Bild bestätigt. Bei Figuren, die hinter anderen stehen oder vor dunklem Grund, ist sie in den Aufnahmen nicht sicher zu sehen.
- oma (nur `massband`) und troedel_experte (ohne `gluecksrad`, `schaetzen`): die übrigen Folgen ersetzen offene PRs und gehören nicht zu diesem Teil.
- Ton, Text und Zeitpunkt der Gesten im Dialog.
