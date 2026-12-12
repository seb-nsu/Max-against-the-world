# Abgleich D5: Geminis Gegenprüfung Grafik (Durchgänge 5a und 5b)

Grundlage: gemini_re4.txt vollständig (alle Antwortblöcke bis zum Minispiel-Nachtrag, Zeile 1592), aktuelle ALLE_FUNDE.csv (Stand nach D1 bis D4). Geprüft an den Bildern in pruefpaket/5_grafik (raeume, hintergruende_einzeln, figuren_aufstellung, gegenstaende, nahansichten, einblendungen), an den Minispiel-Aufnahmen in Downloads\pruefpaket\pruefpaket\5_grafik\oberflaeche sowie lesend an tools/layout/*.yaml und game/. Raumbilder sind 1280 × 720, Koordinaten unten in Spielpixeln (640 × 360). Später gelieferte Blöcke gehen früheren vor.

## Abweichungen

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
|---|---|---|---|---|
| 1 | Links der Vasen keine ruhige Wand, Max besser bei x 230 bis 250; Robenärmel aufhellen | Links der Vasen liegt ein schmaler Wandstreifen (etwa x 92 bis 130) zwischen Türblatt und Vasen unter der Fackel; die breite ruhige Wand liegt rechts der Vasen (etwa 200 bis 285). Robenärmel ist Sprite-Arbeit | teilweise | Aenderung und Befund ergänzt; Robenärmel nach Nr 379 |
| 2 | Max 18 px nach rechts reicht nicht, Opa ragt in den Kalender | Max (etwa x 503 bis 547) stünde 18 px weiter auf dem Klappenring vor dem Staubsauger; Opas Haar schneidet die Kalenderunterkante | Gemini hat recht | Aenderung: Opa 15 bis 20 px links, Max höchstens 5 bis 8 px rechts; Code nennt figuren.opa |
| 3 | 150 px Max an der Trollbrücke zu groß gegen den Troll | Max 87 px, Waldemar 107 px; Aufstellung 278 zu 189 px. Mit 150 px wäre Max größer als der Troll; gleicher Faktor für beide schiebt Waldemar (Füße y 168) oben aus dem Bild | Gemini hat recht | Aenderung, Befund, Code: Max 110 bis 120 px, Waldemar 145 bis 155 px, Start x etwa 60; Zauberwald 140 bis 150 px |
| 5 | Schilf nicht kürzen, Max auf den Sandweg; Torschild leer | Freier Sandweg rechts vom Schilf (etwa x 100 bis 250); skala ist raumweit (gilt für Toadi mit). Torschild ist Hotspot schild_am_tor | Gemini hat recht | Aenderung, Code; Skala-Teil gestrichen, Torschild nach Nr 18 |
| 6 | Derselbe Blickfehler auch in Taverne und Schmiede | Zoom: Max blickt nach rechts zur Tür oder hinaus in Taverne, Schmiede, Zauberstabladen, Agora, Stadion, Werkstatt, Orakel-Küche. cq_raum.gd setzt beim Betreten nur die Position (Spiel.hinstellen) | Gemini hat recht | Ort_IDs, Befund, Aenderung, Code: eine allgemeine Drehregel beim Betreten |
| 488 | Max aus dem Türrahmen 20 px nach innen | Position vor dem hellen Außenbereich liest sich gut; Fehler ist die Blickrichtung | teilweise | Aenderung verweist auf Nr 6 |
| 140 | Pixel einen Balken tiefer | Unter dem obersten Querbalken folgen Wand und das Drachenbrett, einen tieferen Balken gibt es nicht | teilweise | Aenderung: Balken lassen oder Oberkante des Drachenbretts |
| 152 | Zange, Reflex ergänzen | Der Schmied hält einen Hammer; Reflex wäre Sprite-Arbeit, die Fuge ist Bildarbeit | teilweise | Befund, Aenderung, Code getrennt |
| 16 | Tapetenrechteck und Tischfleck auch in abend und geburtstag | In abend_v01 und geburtstag_v01 an derselben Stelle (Tischfleck in geburtstag zum Teil vom Kuchen verdeckt) | Gemini hat recht | Ort_IDs, Aenderung, Code, Aufwand M |
| 18 | „beschriften“ widerspricht Code; Dorfplatz-Anschlagbrett leer | Aenderung und Code widersprechen sich. Dorfbrett trägt im Spiel die Props Bestellzettel und Steckbrief | teilweise | Aenderung, Code, Ort_IDs (Torschild); Dorfbrett verworfen |
| 373 | Startpose Liegen fehlt, Grafik neu | room_wohnzimmer.gd setzt die Liegepose schon (max_liegend.png, _liegen_an). Offen: Fernseher läuft im Prolog (_fernseher_an), Regie und P0_WOHN_MAX_0170 sagen aus | teilweise | Empfehlung umsetzen, Prio A, Grafik leer, Aufwand S, Aenderung und Code zum Fernseher |
| 197 | Prio C zu niedrig | Treppenhaus ist zweiter Demo-Raum, Layout in Minuten, gleich wie Nr 2 und 4 | Gemini hat recht | Prio A |
| 374, 156 | Doppelte Startpunkt-Änderung | Beide ändern finale/supermarkt marker.start; Max steht im Dunkeln vor den Wagen | Gemini hat recht | 374 nur Endpose und Pixel prüfen, Grafik leer; 156 übernimmt Standpunkt |
| 7 | Streikparolen nicht auf Deutsch beschriften | Drei leere Streikschilder bestätigt; Hintergründe haben keine EN-Fassung | Gemini hat recht | Aenderung: Symbole oder leer |
| 9 | Kein Kürzel in den Hintergrund | Lesbare Kritzelei steckt in der Nahansicht (Nr 12, DE und EN) | Gemini hat recht | Urteil teilweise, Prio C, Aenderung |
| 376 | Lila Fleck ist die Rune der Rune-Tür | welt-1.yaml bergwerk: Ausgang turmkeller (rune_tuer, gesperrt bis W1_BERG_MAX_0170) liegt genau dort | Gemini hat recht | Urteil berechtigt, umsetzen A, Aenderung, Code |
| 42, 68 | 68 „Luke nicht anfassen“ widerspricht 42 (Grundplatte); Abschnitt ist Finale | Beide Finalbilder zeigen Luke mit Lukenriegel und Lampe; dieselben Dateien | Gemini hat recht | 42 Aenderung ergänzt; 68 Abschnitt und Aenderung |
| 65 | Parallel zu Nr 41 an denselben Dateien | Gleiche zwei Sphinx-Dateien | Gemini hat recht | Code mit Reihenfolge, Aufwand S |
| 66 | „SUPERMARKT“ widerspricht Code; drittes Schild | Drittes leeres Schild an der rechten Glastür vorhanden | Gemini hat recht | Befund, Aenderung |
| 38, 142 | Kammer 3 doppelt gezählt | Max’ Haar schneidet in Kammer 3 das Lüftergitter; Code von 38 nennt nur Kammer 1 | Gemini hat recht | 38 Aenderung gekürzt, 142 Befund |
| 39 | Max nach rechts, nicht links | Wettkandidat steht links von Max (etwa x 265 bis 313), Lücke bis Zappmanns Hand (ab etwa 400) | Gemini hat recht | Aenderung: 25 bis 35 px rechts; Schild-Satz nach Nr 50 |
| 384 | Lichtschein unsauber, Farbzählung 6.571 gegen 8.434 | Schein liegt halbdurchsichtig über den Kisten, untere Kante gerade. Die Dateien haben je etwa 40 Farben, Geminis Zahl stimmt nicht | teilweise | Urteil teilweise, umsetzen C, Befund mit korrigiertem Beleg |
| 386 | Zwei statt drei Zeilen, kein STREIK | Zwei Kritzelzeilen am Bogen | Gemini hat recht | Befund, Urteil falsch, nicht umsetzen, Aenderung, Grafik leer |
| 64 | Oberfläche Prio A, Minispiele in den Umfang | Demo zeigt die Oberfläche ab dem ersten Klick; Aufnahmen liegen in Downloads\...\oberflaeche vor | Gemini hat recht | Prio A, Aenderung, Code |
| 53 | Minka Prio höher | Liest sich im Raumbild klar als weiße Katze; Bögen machen M | Tabelle bleibt | keine |
| 50 | Schild in allen vier Studio-Zuständen, kein APPLAUS | Schildbereich pixelgleich zwischen v01 und quote_rot sowie applaus_aus und aus_quote_rot | Gemini hat recht | Ort_IDs, Aenderung, Code |
| 62 | Sandale ist schon doppelt | Icon sandalen zeigt eine zweite, versetzte Sandale | Gemini hat recht | Urteil falsch, nicht umsetzen, Prio und Grafik leer |
| 49 | ±25 Grauwerte gefährden die Reihenfolge | Graustufen y 200: Wand 91 bis 177 (Mittel etwa 140), Balken 115, 244, 49, 208, 81 | Gemini hat recht | Aenderung: Grauwert lassen, 1-px-Kontur |
| 46 | Tanzfläche springt zwischen graeber_offen und tor_offen | Kacheln und Muster ändern sich zwischen beiden Dateien | Gemini hat recht | Code: graeber_offen als Grundplatte |
| 58, 183 | Foto 1 doppelt, Schild doppelt | 58 und 183 tragen beide Teile | Gemini hat recht | 58 Aenderung, 183 Aenderung und Code |
| 379 | Robenärmel dazu, vor der Demo entscheiden | Dieselbe Sprite-Arbeit wie Nr 1 | Gemini hat recht | Aenderung, Prio A |
| 380 | Nicht umsetzen | Ohrkerbe und Cyan-Punkt am Sprite lesbar | Gemini hat recht | Empfehlung, Grafik, Aenderung |
| 378 | „Keine Umfärbung“ falsch | loewe dunkelbraune Mähne, loewe_krone blasses Ocker | teilweise | Aenderung |
| 63 | Auch die Rundschreiben-Icons | Z4/S10 und Z5/S1 sind blaue Kritzel ohne klares Blatt | Gemini hat recht | Code |
| 51 | Weinender Mann gehört nicht dazu | weinender_mann hat eine saubere Jacke | Gemini hat recht | Aenderung |
| 381 | Prüfen reicht | Wie Tabelle | Tabelle bleibt | keine |
| 13 | Zusatz widerspricht dem Vorschlag | Drei Bock-Zeilen brauchen Platz unten | Gemini hat recht | Aenderung |
| 60, 218 | Dieselbe Nahansicht, DE und EN | kritzelei_kammer_2_en vorhanden | Gemini hat recht | 60 Code, 218 Aenderung und Code |
| 220 | Blinkende Figur Prio B | Figur nur in einem der beiden Bilder | Gemini hat recht | Prio B, Aenderung |
| 217 | Kopf kleiner, Prio B | Kopf von sitcom_vater_kiste deutlich kleiner | Gemini hat recht | Prio B, Code mit Bögen |
| 475 | Abspann 4a: verzerrte KI-Schrift | Schilder lauten KNUD, DEL, PUDDI (gesetzt, nicht verzerrt); EN heißt der Name Cuddles-Pudding, keine _en-Fassung | teilweise | Urteil, Empfehlung, Prio C, Befund, Aenderung, Grafik, Code |
| 212 | Naht auch in fondue_fabrik_v01 | Spalte x 320: Helligkeit 99 gegen 150 daneben, in v01 und offen_v01 | Gemini hat recht | Ort_IDs, Prio B, Code |
| 162 | Alle Welt-2-v02 milchig | 5. Perzentil: startbuero_v02 132 (Ausreißer), faehrsteg 70, hafen 77, übrige Welt-2-Räume 19 bis 96 | teilweise | Befund, Aenderung (nur Startbüro) |
| 194, 187 | Zelle „ewig“; fremde Sätze vertauscht | welt_3.gd setzt vereist/gluehend, finale.gd batterie; „ewig“ ist kein Icon-Zustand | Gemini hat recht | 194 Code und Aenderung, 187 Aenderung |
| 189, 222 | Wortgleicher Text | Beide tragen G5-15 ganz | Gemini hat recht | 189 auf Untertitel-Taste, 222 ohne |
| 205, 43 | Sonnenring doppelt | 43 baut Parade aus dem Grundbild | Gemini hat recht | 205 Aenderung und Code; 43 bleibt |
| 171 | Opa nicht umsetzen, Aufwand wie Nr 380 | Alle Bögen einer Hauptfigur für Taschenwerkzeug | teilweise | Empfehlung prüfen, Prio leer, Aufwand L |
| 178 bis 182 | DE und EN fehlen; 179/180 vertauscht | Alle fünf Nahansichten haben _en; Morse- und Akte-Satz stehen vertauscht | Gemini hat recht | Code je Zeile; 178 Befund; 179, 180 Aenderung |
| 208, 209, 210, 147 | Wortvorschläge widersprechen Code; Küche hat vier Zustände | Hintergründe ohne EN; sitcom_kueche hat scherben, tuer_weg, scherben_tuer_weg | Gemini hat recht | Aenderung, 208 Code; 147 Schild nach 208 |
| 204, 483, 158 | Fährtafel leer; dieselben Schilder an den anderen Häfen | nil_delta Hotspot faehrtafel mit Nahansicht; leere Schilder auch faehrsteg_v02 und hafen_v02 | Gemini hat recht | 204 Ort_IDs, Aenderung, Code, Aufwand M; 483 Urteil und Aenderung; 158 Verweis |
| 484, 206 | Fenster widersprüchlich, 12 Felder | Fenster hat 8 Felder (2 × 4) | teilweise | 484 Aenderung, 206 Befund |
| 512 | Reines Schwarz bei rebell | rebell 27 %, rebellin 25 %, Max 0 % unter RGB 15 | teilweise | Urteil teilweise, Befund; nicht umsetzen bleibt |
| 471 | Teilmenge von 472 | Wortgleiche Retusche-Regel | Gemini hat recht | Aenderung |
| 492, 377 | Abgelehnte Zeile mit Anweisungen | Raumbild stadtstrasse: Nachttisch steht am Tag bündig | Gemini hat recht | 492 Aenderung, 377 Aenderung ergänzt |
| 138 | Toga endet in der Luft | Toga endet etwa 30 px über dem Podest rechts vom schmalen Pult | Gemini hat recht | Prio B, Befund, Code |
| 150, 214 | Leonidas widersprüchlich | Gleiches Sprite, entsättigen gegen Blau lassen | Gemini hat recht | 150 Aenderung und Code, 214 Code und Aufwand M |
| 151 | Stegwärts verschlimmert | Sanduhrsäule etwa x 60 bis 105, Fährmann 86 bis 158 | Gemini hat recht | Aenderung, Code |
| 153 | Wartende nicht vergrößern | Widerspricht Nr 496 | Gemini hat recht | Aenderung |
| 154, 489 | Links stehen Amphore und Spiegel | Am Raumbild bestätigt | Gemini hat recht | 154 und 489 Aenderung |
| 36 | Rechts der Tür hängt der Kartenleser | Kartenleser etwa x 424 bis 446, freie Wand 450 bis 550 | Gemini hat recht | Aenderung |
| 145 | Keine helle Türfläche | Flur hat nur dunkle schmale Türen | Gemini hat recht | Aenderung |
| 32 | Links liegt die Kiste | Kiste x 200 bis 282, Rad bis 240 | Gemini hat recht | Aenderung, Code |
| 34 | Links verdeckt Max das Regal | Freie Wand rechts vom Behälter vor der Treppe | Gemini hat recht | Aenderung |
| 35 | 80 px landen auf der VHS-Kassette | Kassette etwa x 240 bis 260 | Gemini hat recht | Aenderung |
| 201, 502 | Widerspruch Rauschen | Dieselben Lichthöfe derselben Datei | Gemini hat recht | 201 nicht umsetzen |
| 149 | Max verdeckt das Messingschild | Kopf vor dem Schild unter dem Porträt (Nahansicht messingschild) | Gemini hat recht | Befund, Aenderung, Code, Aufwand M |
| 146, 168, 385 | Mehrfachzählung | Gleiches Sprite, Sprechblasen in 385 | Gemini hat recht | 146 Aenderung und Code |
| 143, 196 | Doppelt; Figur hat Nudelbox | Rechts angeschnitten rebell mit Nudelbox | Gemini hat recht | 143 Aenderung, 196 Befund, Aenderung, Code |
| 200 | Seitenflächen falsch beschrieben | Weiß und Blau rechts, Rot, Cyan, Grün links, Gelb frontal, nur Magenta ohne | Gemini hat recht | Befund, Aenderung, Code |
| 207 | Testkammer 1 hat Fugen | Streuung unten: TK1 46,7, TK2 9,1, TK3 15,6 | Gemini hat recht | Aenderung, Code |
| 199, 148 | Figur ist kommissar, kein Fehler | Layout savanne: kommissar [700, 326]; Lücke zu Max’ Gesicht; links Felsen | Gemini hat recht | beide Urteil falsch, nicht umsetzen; Befund |
| 490, 505 | Gleiche Lichterkette | Wie 505 | Gemini hat recht | 490 Urteil falsch, Aenderung |
| 10, 163 bis 170, 172 bis 177, 216 | Figuren mit Bögen als S ohne Bögen | Für alle diese Figuren liegen Bögen in 6_animationen/boegen | Gemini hat recht | Code mit Bögen, Aufwand M (16 Zeilen) |

## Lücken

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
|---|---|---|---|---|
| NEU | Küche Orakel: Max verdeckt beim Start das Kochbuch | marker.start [330, 342], Prop kochbuch [330, 222, 42, 28] mit Nahansicht | Gemini hat recht | NEU Prio B, Layout, S |
| NEU | Hafen Syrakus: Krokodil-Fähre schwebt, Dach abgeschnitten | Prop krokodil_faehre ist ein Floß mit Strohdach bei [118, 178], auf Horizonthöhe; Dach nur links der Sanduhr als gelbes Stück. Am Fährsteg ist der Anschnitt gewollt | teilweise | NEU Prio B, Layout, S |
| NEU | Minispiele: Platzhalterkästen MAX, CIC, PIX, ZOM | minispiel_1 bis 10; minispiel_ringen.gd Z. 8 nennt „Graubox … Platzhalter“ | Gemini hat recht | NEU Prio B, Grafik neu, L |
| NEU | Minispiele: Text über Knöpfen und Rahmen | minispiel_2 (Öl-Zeile über Winkel-Knöpfen, über Rand), minispiel_5 und 6 | Gemini hat recht | NEU Prio B, Code M |
| NEU | Minispiele: Raum-Symbole und Zeiger, Spalt | minispiel_1 Sprechblase und Auge unter der Fahne; Sanduhr- und Mauszeiger im Ringen; Spalt zum Stadion | Gemini hat recht | NEU Prio C, Code S |
| (in 6) | Taverne und Schmiede: Blick zur Tür | siehe Nr 6 | Gemini hat recht | in Nr 6 |
| (in 149) | Empfang: Messingschild verdeckt | siehe Nr 149 | Gemini hat recht | in Nr 149 |
| (in 204) | Leere Fährschilder an drei Häfen | siehe Nr 204 | Gemini hat recht | in Nr 204 |
| (in 212) | Fondue-Naht auch im Grundzustand | siehe Nr 212 | Gemini hat recht | in Nr 212 |
| (in 162) | Welt-2-v02 milchig | nur startbuero_v02 fällt heraus | teilweise | in Nr 162 |
| (in 194) | Energiezelle „ewig“ ohne Verwendung | siehe Nr 194 | Gemini hat recht | in Nr 194 |
| (in 475) | Abspann 4a Schrift | siehe Nr 475 | teilweise | in Nr 475 |
| (in 66) | Drittes Supermarktschild | siehe Nr 66 | Gemini hat recht | in Nr 66 |
| verworfen | archimedes_handtuch gleicht archimedes | Weißes Tuch ohne Gürtel gegen zerrissene Tunika mit Gürtel, klar verschieden | Tabelle bleibt | keine |
| verworfen | Dorfplatz: leeres Anschlagbrett | Im Spiel hängen Bestellzettel und Steckbrief als Props darauf | Tabelle bleibt | keine |

## Zählung

Abweichungstabelle oben: 73 Einträge (zum Teil mehrere Nr je Eintrag), zusammen 108 geänderte Tabellenzeilen. Davon Gemini hat recht 58, teilweise 13, Tabelle bleibt 2 (Nr 53, 381). Lücken: 15 Punkte; 5 als NEU übernommen, 8 in bestehende Zeilen eingearbeitet, 2 verworfen. aenderungen_D5.csv: 234 Zeilen (229 Zelländerungen, 5 NEU).

## Fazit

Geminis Grafikprüfung hält am Bild weitgehend: vor allem die Layoutvorschläge der Tabelle wurden an den Raumbildern nachgemessen und landen oft auf dem nächsten Objekt (Kiste, Kassette, Kartenleser, Klappenring, Amphore). Wichtigster neuer Befund ist der Blickfehler beim Betreten, der in sieben Räumen steckt und mit einer Regel in cq_raum.gd zu lösen ist; dazu kommen Platzhalter-Grafik in allen drei Minispielen. Eigene Fehler Geminis betreffen Belege (Farbzählung, verzerrte Schrift, milchige v02-Räume, Dorfbrett, Handtuch), nicht die Richtung der Urteile.

## Neue Gemini-Punkte und Verbleib

| Neuer Punkt | Verbleib |
|---|---|
| Blick zur Tür in Taverne und Schmiede (dazu am Bild Zauberstabladen, Agora, Stadion, Werkstatt, Orakel-Küche) | Nr 6 (Ort_IDs, Befund, Aenderung, Code); Nr 488 verweist |
| Max verdeckt Kochbuch in der Orakel-Küche | NEU |
| Fähre in Hafen Syrakus schwebt, Dach abgeschnitten | NEU (teilweise) |
| Messingschild im Empfang verdeckt | Nr 149 |
| Leere Fährschilder Fährsteg Olympia und Hafen Syrakus, Startbüro-Pergament | Nr 204 (Pergament im Startbüro nicht übernommen: reines Wanddekor, kein Fehler) |
| Naht in fondue_fabrik_v01 | Nr 212 |
| Welt-2-v02 milchig | Nr 162, nur startbuero_v02 |
| Energiezelle „ewig“ | Nr 194 |
| Abspann 4a Silbenschilder | Nr 475 |
| Drittes Supermarktschild | Nr 66 |
| Torschild Wasserschloss | Nr 18 |
| Robenärmel Moderwort | Nr 379 |
| Opa in den Kalender | Nr 2 |
| Rune der Rune-Tür | Nr 376 |
| Tapete und Tischfleck in abend und geburtstag | Nr 16 |
| Studio-Schild in quote_rot-Zuständen | Nr 50 |
| Sitcom-Küche in vier Zuständen | Nr 208 |
| Rundschreiben-Icons | Nr 63 |
| Bögen bei 16 Figurenzeilen | Nr 10, 163 bis 170, 172 bis 177, 216 |
| Liegepose existiert, Fernseher läuft | Nr 373 |
| Minispiele: Platzhalterkästen | NEU |
| Minispiele: Text über Knöpfen und Rahmen | NEU |
| Minispiele: Raum-Symbole, Zeiger, Spalt | NEU |
| archimedes_handtuch zu ähnlich | verworfen (klar verschieden) |
| Leeres Dorfbrett | verworfen (Props im Spiel) |

Offen bleibt nur Nr 64 außerhalb der Minispiele: Raum-Dialog, Leiste, Menüs und EN-Oberfläche hat Gemini nicht gesehen; die Aufnahmen liegen in Downloads\pruefpaket\pruefpaket\5_grafik\oberflaeche.
