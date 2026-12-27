# Lauf 01_max

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## max/aufrappeln
- Figur: Max, Bewegung: Aufrappeln
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__aufrappeln_1.png, tafeln/max__aufrappeln_2.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 990 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8]
- Einsatz: im Code skripte/welt_2.gd:833: await C.Max.geste("aufrappeln")

## max/benutzen
- Figur: Max, Bewegung: Benutzen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 1,9 statt 1,3 Sekunden.
- Tafeln: tafeln/max__benutzen.png (vergrößert 3-fach)
- Tempo: 150 ms je Bild, zusammen 1950 ms, einmal
- Abspielfolge der Zellen: [0, 6, 1, 1, 2, 2, 3, 4, 3, 4, 5, 6, 0]
- Einsatz: einsatz, Satz P0_DACH_MAX_0480 (vor): „So, die Antenne sitzt. Damit bin ich ab heute Techniker.“
- Einsatz: einsatz, Satz P0_DACH_MAX_0670 (vor): „Kanal 3. Da wären wir.“
- Einsatz: einsatz, Satz W2_KRON_MAX_0040 (vor): „Krone auf die Waage. Die Schale geht runter, und sonst passiert nichts.“

## max/bohne
- Figur: Max, Bewegung: Bohne
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 5,7 statt 2,4 Sekunden.
- Tafeln: tafeln/max__bohne_1.png, tafeln/max__bohne_2.png, tafeln/max__bohne_3.png, tafeln/max__bohne_4.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 5720 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 2, 2, 2, 2, 2, 2, 3, 4, 5, 6, 7, 8, 9, 8, 9, 8, 9, 9, 9, 10, 11, 12, 13, 13, 14, 15, 16, 17, 17, 18, 18, 18, 18, 18, 18, 18, 18, 19, 19, 19, 19, 20, 21, 22, 23, 23, 23, 23, 23]
- Einsatz: welt-1, Satz W1_DORF_MAX_1140 (vor): „Gießen. Und jetzt warten wir drei Wochen, oder …“

## max/diskus
- Figur: Max, Bewegung: Diskus
- Zuletzt geändert, so soll es sein: Der lose Strich hinter dem Rücken ist weg.
- Tafeln: tafeln/max__diskus_1.png, tafeln/max__diskus_2.png, tafeln/max__diskus_3.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 1700 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
- Einsatz: welt-2, Satz W2_FINA_NAR_0120 (vor): „Wurf eins: Der Teller segelt über den Fluss.“
- Einsatz: welt-2, Satz W2_FINA_NAR_0160 (vor): „Der Diskus fliegt. Weit. Sehr weit. Die Kurzschrift-Kratzer pfeifen im Wind.“
- Einsatz: welt-2, Satz W2_FINA_NAR_0165 (vor): „Die Wurfscheibe fliegt. Weit. Sehr weit.“

## max/erstarren
- Figur: Max, Bewegung: Erstarren
- Zuletzt geändert, so soll es sein: Andere Idee: Max friert mitten im Schritt ein, ein Bein in der Luft. Nur die Augen wandern, und er blinzelt. Die blauen Flecken an den Fingern sind weg. Dauert jetzt 4,5 statt 2,4 Sekunden.
- Tafeln: tafeln/max__erstarren_1.png, tafeln/max__erstarren_2.png, tafeln/max__erstarren_3.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 4510 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 8, 8, 9, 10, 9, 8, 8, 8, 11, 11, 11, 12, 12, 13, 13, 13, 8, 8, 14, 15, 14, 8, 8, 8, 8, 8, 2, 1, 0]
- Einsatz: welt-4, Satz W4_WERB_MAX_0040 (mit): „Ich kann mich nicht bewegen, wegen dem Countdown. Das kenn ich: Nach der dritten Folge kann sich keiner mehr bewegen.“

## max/fallen
- Figur: Max, Bewegung: Fallen
- Zuletzt geändert, so soll es sein: Beide Schuhe sind rot, das Zeichen auf dem Pulli ist türkis, die Umschläge sind da.
- Tafeln: tafeln/max__fallen_1.png, tafeln/max__fallen_2.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 1100 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 3, 3, 4, 5, 5, 5, 5]
- Einsatz: im Code game/rooms/dorfplatz/room_dorfplatz.gd:121: C.Max.geste("fallen", false, CQFigur.GESTE_HALTEN)
- Einsatz: im Code game/rooms/dorfplatz/room_dorfplatz.gd:122: fall = maxf(0.3, C.Max.bild_zeit("fallen", 3))  # Bild 3: Aufprall
- Einsatz: im Code game/rooms/dorfplatz/room_dorfplatz.gd:232: and C.Max.hat_animation("fallen")

## max/fernbedienung_druecken
- Figur: Max, Bewegung: Fernbedienung drücken
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Er holt die Fernbedienung aus der Tasche, hebt den Arm fließend, zielt und drückt. Dauert jetzt 2,8 statt 1,9 Sekunden.
- Tafeln: tafeln/max__fernbedienung_druecken_1.png, tafeln/max__fernbedienung_druecken_2.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 2790 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 12, 14, 13, 12, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
- Einsatz: welt-4, Satz W4_FERN_NAR_0060 (vor): „Rauschen wischt übers Bild. Der neue Sender steht.“

## max/gedankentrick
- Figur: Max, Bewegung: Gedankentrick
- Zuletzt geändert, so soll es sein: Hand und Ärmel neu gezeichnet. Sie bleibt über die ganze Bewegung dieselbe Hand. Dauert jetzt 2,9 statt 1,8 Sekunden.
- Tafeln: tafeln/max__gedankentrick_1.png, tafeln/max__gedankentrick_2.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 2900 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 5, 6, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 10, 10, 10, 11, 12, 13, 14, 15, 0, 0]
- Einsatz: welt-3, Satz W3_EING_MAX_0160 (vor): „Das ist nicht der Junge, den du suchst.“

## max/gehen_hinten
- Figur: Max, Bewegung: Gehen nach hinten
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__gehen_hinten.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 900 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
- Einsatz: Gehen von der Kamera weg
