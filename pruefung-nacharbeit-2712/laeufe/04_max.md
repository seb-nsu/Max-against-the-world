# Lauf 04_max

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## max/vom_boden_aufstehen
- Figur: Max, Bewegung: Vom Boden aufstehen
- Zuletzt geändert, so soll es sein: Schuhe ganz, dazu ein Zwischenbild beim Aufstehen.
- Tafeln: tafeln/max__vom_boden_aufstehen_1.png, tafeln/max__vom_boden_aufstehen_2.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 1680 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10]
- Einsatz: einsatz, Satz W2_TRAI_MAX_0110 (vor): „Noch mal.“

## max/wackeln
- Figur: Max, Bewegung: Wackeln
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__wackeln_1.png, tafeln/max__wackeln_2.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 3, 2, 4, 5, 6, 7, 8, 9, 10, 11, 10, 8, 12, 0, 0]
- Einsatz: welt-2, Satz W2_FINA_MAX_0130 (vor): „Das wird noch Probleme machen. Ich hab's ja gesagt.“

## max/zeitlupe
- Figur: Max, Bewegung: Zeitlupe
- Zuletzt geändert, so soll es sein: Der Arm ist ergänzt. Im Spiel bleibt er jetzt zurückgebogen, bis er „Ich komm nicht mehr hoch“ gesagt hat, und richtet sich dann erst auf.
- Tafeln: tafeln/max__zeitlupe_1.png, tafeln/max__zeitlupe_2.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 5760 ms, einmal
- Abspielfolge der Zellen: [0, 1, 1, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 7, 7, 8, 8, 8, 9, 9, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 0, 0, 0]
- Einsatz: im Code skripte/welt_3.gd:1406: (C.Max as CQFigur).geste("zeitlupe", false, CQFigur.GESTE_HALTEN, 0, 5)
- Einsatz: im Code skripte/welt_3.gd:1491: (C.Max as CQFigur).geste("zeitlupe", false, "", 6)

## max_kaesemann/benutzen
- Figur: Max als Käsemann, Bewegung: Benutzen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 1,6 statt 1,3 Sekunden.
- Tafeln: tafeln/max_kaesemann__benutzen.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 1560 ms, einmal
- Abspielfolge der Zellen: [0, 6, 1, 1, 2, 2, 3, 4, 3, 4, 5, 6, 0]
- Einsatz: einsatz, Satz P0_DACH_MAX_0480 (vor): „So, die Antenne sitzt. Damit bin ich ab heute Techniker.“
- Einsatz: einsatz, Satz P0_DACH_MAX_0670 (vor): „Kanal 3. Da wären wir.“
- Einsatz: einsatz, Satz W2_KRON_MAX_0040 (vor): „Krone auf die Waage. Die Schale geht runter, und sonst passiert nichts.“

## max_kaesemann/erstarren
- Figur: Max als Käsemann, Bewegung: Erstarren
- Zuletzt geändert, so soll es sein: Andere Idee: Er friert mitten im Schritt ein, ein Bein in der Luft, nur die Augen bewegen sich. Die Maske sitzt in jedem Bild auf den Augen. Dauert jetzt 4,5 statt 2,4 Sekunden.
- Tafeln: tafeln/max_kaesemann__erstarren_1.png, tafeln/max_kaesemann__erstarren_2.png, tafeln/max_kaesemann__erstarren_3.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 4510 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 8, 8, 9, 10, 9, 8, 8, 8, 11, 11, 11, 12, 12, 13, 13, 13, 8, 8, 14, 15, 14, 8, 8, 8, 8, 8, 2, 1, 0]
- Einsatz: welt-4, Satz W4_WERB_MAX_0040 (mit): „Ich kann mich nicht bewegen, wegen dem Countdown. Das kenn ich: Nach der dritten Folge kann sich keiner mehr bewegen.“

## max_kaesemann/fernbedienung_druecken
- Figur: Max als Käsemann, Bewegung: Fernbedienung drücken
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Hand und Arm sind neu, der Arm geht fließend hoch. Die Maske sitzt in jedem Bild auf den Augen. Dauert jetzt 2,8 statt 1,1 Sekunden.
- Tafeln: tafeln/max_kaesemann__fernbedienung_druecken_1.png, tafeln/max_kaesemann__fernbedienung_druecken_2.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 2790 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 12, 14, 13, 12, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
- Einsatz: welt-4, Satz W4_FERN_NAR_0060 (vor): „Rauschen wischt übers Bild. Der neue Sender steht.“

## max_kaesemann/gehen_hinten
- Figur: Max als Käsemann, Bewegung: Gehen nach hinten
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max_kaesemann__gehen_hinten.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 900 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
- Einsatz: Gehen von der Kamera weg

## max_kaesemann/gehen_vorn
- Figur: Max als Käsemann, Bewegung: Gehen nach vorn
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max_kaesemann__gehen_vorn.png (vergrößert 3-fach)
- Tempo: 75 ms je Bild, zusammen 900 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Einsatz: Gehen auf die Kamera zu

## max_kaesemann/kopf_kratzen
- Figur: Max als Käsemann, Bewegung: Kopf kratzen
- Zuletzt geändert, so soll es sein: Nachgebessert. Dauert jetzt 2,0 statt 1,9 Sekunden.
- Tafeln: tafeln/max_kaesemann__kopf_kratzen_1.png, tafeln/max_kaesemann__kopf_kratzen_2.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 2040 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0]
- Einsatz: einsatz, Satz W1_LUFT_MAX_0570 (vor): „Moment. Wenn die Maklerin Moderwort den Turm abschwatzt … wird der Turm frei.“

## max_kaesemann/lichtroehre_schwingen
- Figur: Max als Käsemann, Bewegung: Lichtröhre schwingen
- Zuletzt geändert, so soll es sein: Kopf und Hals bleiben auch hier bis zum Schluss verbunden. Aus der Gegenprüfung: Neu gezeichnet: Schuhe und Umschläge wie im Stand, nichts abgeschnitten, kein Rücksprung.
- Tafeln: tafeln/max_kaesemann__lichtroehre_schwingen_1.png, tafeln/max_kaesemann__lichtroehre_schwingen_2.png, tafeln/max_kaesemann__lichtroehre_schwingen_3.png, tafeln/max_kaesemann__lichtroehre_schwingen_4.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 2070 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 9, 10, 11, 12, 12, 12, 13, 14, 15, 16, 17, 0]
- Einsatz: welt-4, Satz W4_KAPI_MAX_0590 (vor): „WRRUMM. Eine riesige Blase, und die Helden weichen zurück. Die Lichtröhre ist hier ganz offiziell eine Waffe.“
