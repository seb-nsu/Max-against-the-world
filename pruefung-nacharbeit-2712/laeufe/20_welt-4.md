# Lauf 20_welt-4

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## piepsi/idle
- Figur: Piepsi, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Nachgebessert. Dauert jetzt 2,5 statt 0,3 Sekunden.
- Tafeln: tafeln/piepsi__idle.png (vergrößert 4-fach)
- Tempo: 170 ms je Bild, zusammen 2550 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Widerstandsbasis
- Einsatz: Ruhebild im Raum

## schmidt/fliege
- Figur: Schmidt, Bewegung: Fliege richten
- Zuletzt geändert, so soll es sein: Nachgebessert. Dauert jetzt 3,2 statt 1,8 Sekunden.
- Tafeln: tafeln/schmidt__fliege.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 3240 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 7, 8, 8, 7, 8, 8, 8, 7, 6, 5, 4, 3, 2, 1, 0, 0]
- Räume: Büroturm, 50. Stock, Stadtstraße
- Einsatz: welt-3, im Hintergrund oder beim Warten: {gesten = ["fliege"], raum = "stadtstrasse", abstand = [20.0, 40.0]}

## schmidt/kopierer
- Figur: Schmidt, Bewegung: Kopierer
- Zuletzt geändert, so soll es sein: Die linke Hand ist neu gezeichnet, mit Fingern vom ersten Bild an. Dauert jetzt 2,5 statt 1,8 Sekunden.
- Tafeln: tafeln/schmidt__kopierer_1.png, tafeln/schmidt__kopierer_2.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 2520 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 4, 4, 5, 6, 7, 6, 5, 8, 8, 8, 5, 6, 7, 6, 5, 8, 8, 9, 10, 11, 0, 0]
- Räume: Büroturm, 50. Stock, Stadtstraße
- Einsatz: welt-3, Satz W3_TURM_SCH_0030 (vor): „Der Tausch gilt nur im Raum, hier oben bin ich wieder ich, und ich bin nicht nur ich, ich bin wir“

## schwarze_katze/walk
- Figur: Schwarze Katze, Bewegung: Gehen
- Zuletzt geändert, so soll es sein: Gang neu gezeichnet. Die vier Beine laufen nacheinander.
- Tafeln: tafeln/schwarze_katze__walk.png (vergrößert 3-fach)
- Tempo: 55 ms je Bild, zusammen 660 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Räume: Stadtstraße
- Einsatz: Gehen zur Seite

## dr_werbepause/amboss
- Figur: Dr. Werbepause, Bewegung: Amboss
- Zuletzt geändert, so soll es sein: Kein zweiter Amboss mehr auf seinem Kopf. Der eine fällt daneben, er blinzelt.
- Tafeln: tafeln/dr_werbepause__amboss.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 1320 ms, einmal
- Abspielfolge der Zellen: [2, 2, 2, 1, 2, 2, 1, 2, 2, 1, 0, 0]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_NAR_0230_2 (mit): „Er blinzelt, ihm passiert nichts.“

## dr_werbepause/aufkleber_polieren
- Figur: Dr. Werbepause, Bewegung: Aufkleber polieren
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Er klemmt sich Schild und Megafon sichtbar unter den Arm, poliert dann den Aufkleber und nimmt beides auf demselben Weg wieder hoch. Außerdem schaut er jetzt im ganzen Spiel zu Max, vorher stand er von ihm abgewandt. Dauert jetzt 6,2 statt 5,1 Sekunden.
- Tafeln: tafeln/dr_werbepause__aufkleber_polieren_1.png, tafeln/dr_werbepause__aufkleber_polieren_2.png, tafeln/dr_werbepause__aufkleber_polieren_3.png, tafeln/dr_werbepause__aufkleber_polieren_4.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 6240 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 16, 17, 18, 19, 20, 21, 22, 23, 16, 17, 18, 19, 20, 21, 22, 23, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 0]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_WER_0170 (mit): „Das war … der Rutsch-O-Mat! Jetzt neu! Ich bin unverletzt und IM ANGEBOT!“
- Einsatz: welt-4, im Hintergrund oder beim Warten: {gesten = ["megafon", "aufkleber_polieren"], raum = "werbespot_set", abstand = [15.0, 30.0]}

## dr_werbepause/aufrappeln
- Figur: Dr. Werbepause, Bewegung: Aufrappeln
- Zuletzt geändert, so soll es sein: Neu: Nach dem Sturz steht er in eigenen Bildern wieder auf.
- Tafeln: tafeln/dr_werbepause__aufrappeln_1.png, tafeln/dr_werbepause__aufrappeln_2.png, tafeln/dr_werbepause__aufrappeln_3.png, tafeln/dr_werbepause__aufrappeln_4.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 1760 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_NAR_0160_3 (mit): „Dann steht er wieder auf dem Podest.“
