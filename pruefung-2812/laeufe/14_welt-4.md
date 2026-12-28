# Lauf 14_welt-4

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## dr_werbepause/amboss
- Figur: dr_werbepause, Bewegung: amboss
- Zuletzt geändert, so soll es sein: Dr. Werbepause bekommt zwei Ambosse ab → Kein zweiter Amboss mehr auf seinem Kopf. Der eine fällt daneben, er blinzelt.
- Tafeln: tafeln/dr_werbepause__amboss.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 2520 ms, einmal
- Abspielfolge der Zellen: [2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 0, 0]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_NAR_0230_2 (mit): „Er blinzelt, ihm passiert nichts.“

## dr_werbepause/ausrutschen
- Figur: dr_werbepause, Bewegung: ausrutschen
- Zuletzt geändert, so soll es sein: Der Sturz kommt vor dem Text → Schale liegt vorher da, Sturz zum passenden Satz, Aufstehen neu gezeichnet.
- Tafeln: tafeln/dr_werbepause__ausrutschen_1.png, tafeln/dr_werbepause__ausrutschen_2.png, tafeln/dr_werbepause__ausrutschen_3.png, tafeln/dr_werbepause__ausrutschen_4.png, tafeln/dr_werbepause__ausrutschen_5.png, tafeln/dr_werbepause__ausrutschen_6.png, tafeln/dr_werbepause__ausrutschen_7.png, tafeln/dr_werbepause__ausrutschen_8.png (vergrößert 2-fach)
- Tempo: 100 ms je Bild, zusammen 2900 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_NAR_0160 (teil, 0, 0): „Die gelbe Schale liegt.“
- Einsatz: welt-4, Satz W4_WERB_NAR_0160_2 (teil_mit, 1, 29): „Werbepause tritt drauf, rutscht quer durchs Set, durch die Kulisse, zurück durch die Kulisse.“

## dr_werbepause/handy_nehmen
- Figur: Dr. Werbepause, Bewegung: Handy nehmen
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,5 statt 2,4 Sekunden.
- Tafeln: tafeln/dr_werbepause__handy_nehmen_1.png, tafeln/dr_werbepause__handy_nehmen_2.png (vergrößert 3-fach)
- Raumtafel: raum/dr_werbepause__handy_nehmen.jpg
- Tempo: 110 ms je Bild, zusammen 3520 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 7, 6, 5, 4, 3, 2, 1, 0]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_WER_0060 (mit): „Geben Sie mir Ihr Handy! Dann machen wir da weiter! Nächste Folge in 5 … 4 … oh. Akku leer. Wie unprofessionell.“

## dr_werbepause/megafon
- Figur: Dr. Werbepause, Bewegung: Megafon
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,7 statt 2,2 Sekunden.
- Tafeln: tafeln/dr_werbepause__megafon.png (vergrößert 3-fach)
- Raumtafel: raum/dr_werbepause__megafon.jpg
- Tempo: 150 ms je Bild, zusammen 2700 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 3, 4, 5, 6, 2, 2, 6, 5, 4, 3, 1, 1, 0, 0]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_WER_0010 (mit): „Und JETZT! Der Couch-Magnet 3000! Sie setzen sich hin und stehen NIE WIEDER AUF! Nur heute! Nur hier! Nur SIE!“
- Einsatz: welt-4, im Hintergrund oder beim Warten: {gesten = ["megafon", "aufkleber_polieren"], raum = "werbespot_set", abstand = [15.0, 30.0]}

## empfangsdame/kaugummi
- Figur: empfangsdame, Bewegung: kaugummi
- Zuletzt geändert, so soll es sein: Kaugummi sieht aus wie schwarze Zweige → Neu gezeichnet: rosa Kaugummi mit klarer Hand.
- Tafeln: tafeln/empfangsdame__kaugummi_1.png, tafeln/empfangsdame__kaugummi_2.png (vergrößert 3-fach)
- Raumtafel: raum/empfangsdame__kaugummi.jpg
- Tempo: 140 ms je Bild, zusammen 4340 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 0, 0]
- Räume: Empfang
- Einsatz: im Code skripte/welt_2.gd:36: "kaugummi": "W2_FAHR_MAX_0250",
- Einsatz: im Code skripte/welt_2.gd:67: "kaugummi": ["nie_alle", "klebt", "sonne"],
- Einsatz: im Code skripte/welt_2.gd:71: "kaugummi":

## erzaehler/drehbuch_suchen
- Figur: Erzähler, Bewegung: Drehbuch suchen
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,6 statt 2,2 Sekunden.
- Tafeln: tafeln/erzaehler__drehbuch_suchen.png (vergrößert 3-fach)
- Raumtafel: raum/erzaehler__drehbuch_suchen.jpg
- Tempo: 100 ms je Bild, zusammen 3600 ms, einmal
- Abspielfolge der Zellen: [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19]
- Räume: Savanne
- Einsatz: welt-4, Satz W4_VERH_ERZ_0210 (am_ende, 3.0): „Die Katze nähert sich dem Skript. Der Erzähler bemerkt es nicht, denn der Erzähler ist mit Erzählen beschäftigt. Der Erzähler ist … Moment.“

## erzaehler/drehbuch_zurueck
- Figur: Erzähler, Bewegung: Drehbuch zurück
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,2 statt 1,0 Sekunden.
- Tafeln: tafeln/erzaehler__drehbuch_zurueck.png (vergrößert 3-fach)
- Raumtafel: raum/erzaehler__drehbuch_zurueck.jpg
- Tempo: 150 ms je Bild, zusammen 1200 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Savanne
- Einsatz: welt-4, Satz W4_VERH_ERZ_0240 (mit): „Das Skript ist zurück. Der Erzähler verzeiht. Der Erzähler hat ohnehin alles auswendig gelernt, seit Staffel zwei.“

## fbi_agent/brille
- Figur: FBI-Agent, Bewegung: Brille
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,2 statt 1,4 Sekunden.
- Tafeln: tafeln/fbi_agent__brille.png (vergrößert 3-fach)
- Raumtafel: raum/fbi_agent__brille.jpg
- Tempo: 120 ms je Bild, zusammen 3240 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]
- Räume: Spukhaus, Halle
- Einsatz: welt-4, Satz W4_HALL_AGE_0470 (mit): „Kollege! Abteilung? Egal, die Brille sagt alles. Hier, Dienstausrüstung. Melden Sie sich nicht bei mir. Ich bin nicht hier.“

## fbi_agent/taste_geben
- Figur: fbi_agent, Bewegung: taste_geben
- Zuletzt geändert, so soll es sein: Aus einer Kugel wird die Taste → Die graue Taste ist von Anfang an in der Hand.
- Tafeln: tafeln/fbi_agent__taste_geben.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 3120 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 8, 8, 8, 8, 7, 6, 5, 4, 3, 2, 1, 0, 0]
- Räume: Spukhaus, Halle
- Einsatz: welt-4, Satz W4_HALL_AGE_0450 (vor): „Noch besser. Familie drüben. Hier, nehmen Sie. Dienstausrüstung.“

## fledermann_kopfueber/laken_werfen
- Figur: Fledermann kopfüber, Bewegung: Laken werfen
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,9 statt 1,4 Sekunden.
- Tafeln: tafeln/fledermann_kopfueber__laken_werfen.png (vergrößert 3-fach)
- Raumtafel: raum/fledermann_kopfueber__laken_werfen.jpg
- Tempo: 110 ms je Bild, zusammen 1870 ms, einmal
- Abspielfolge der Zellen: [0, 0, 2, 2, 2, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0]
- Räume: Fondue-Fabrik, Kapitolis, Werbespot-Set
- Einsatz: welt-4, Satz W4_KAPI_FLE_0350 (vor): „Mein erster Entwurf! Ein Bettlaken! Ich habe es nie getragen, es hatte zu wenig Schirme. Nimm es. Es ist gewaschen. Vermutlich.“

## flimmer/kichern
- Figur: Flimmer, Bewegung: Kichern
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,9 statt 2,2 Sekunden.
- Tafeln: tafeln/flimmer__kichern.png (vergrößert 3-fach)
- Raumtafel: raum/flimmer__kichern.jpg
- Tempo: 145 ms je Bild, zusammen 2900 ms, einmal
- Abspielfolge der Zellen: [0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 5, 5, 4, 4, 7, 7, 0]
- Räume: Dachboden, Rauschen zwischen den Sendern, Testbild
- Einsatz: welt-4, Satz W4_TEST_FLI_0120 (mit): „In der richtigen! Hell nach dunkel, ganz einfach. Also einfach für Leute, die keine Farben sehen. Ich sehe nur Rauschen. Du siehst zu viel.“
