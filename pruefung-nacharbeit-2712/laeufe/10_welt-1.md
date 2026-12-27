# Lauf 10_welt-1

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## humbert/walk
- Figur: Humbert, Bewegung: Gehen (Seite)
- Zuletzt geändert, so soll es sein: Die Schritte sind langsamer.
- Tafeln: tafeln/humbert__walk_1.png, tafeln/humbert__walk_2.png (vergrößert 3-fach)
- Tempo: 67 ms je Bild, zusammen 804 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Räume: Smaugis Abstellkammern, Taverne „Zum tänzelnden Pony-Express“
- Einsatz: Gehen zur Seite

## maklerin/idle
- Figur: Maklerin, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/maklerin__idle.png (vergrößert 4-fach)
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Luftschloss
- Einsatz: Ruhebild im Raum

## maklerin/notieren
- Figur: Maklerin, Bewegung: Notieren
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Aus der Gegenprüfung: Neu gezeichnet: Hand und Klemmbrett sind klar zu erkennen, der Stift schreibt.
- Tafeln: tafeln/maklerin__notieren_1.png, tafeln/maklerin__notieren_2.png, tafeln/maklerin__notieren_3.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 3380 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
- Räume: Luftschloss
- Einsatz: welt-1, im Hintergrund oder beim Warten: {gesten = ["notieren"], raum = "luftschloss", vor = "R9", abstand = [15.0, 25.0]}

## maklerin/notieren_reden
- Figur: Maklerin, Bewegung: Notieren reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/maklerin__notieren_reden.png (vergrößert 3-fach)
- Tempo: 150 ms je Bild, zusammen 1800 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 2, 1]
- Räume: Luftschloss
- Einsatz: welt-1, Satz W1_LUFT_MAK_0420 (mit): „Vier. Feilschen kostet extra. Fünf, wenn Sie so weitergucken.“
- Einsatz: welt-1, Satz W1_ABS_MAK_0230 (mit): „Für weitere Fragen vereinbaren Sie bitte einen Besichtigungstermin. Den nächsten habe ich in drei Jahren.“
- Einsatz: welt-1, Satz W1_LUFT_MAK_0030 (mit): „Besichtigung läuft! Drei Monatsmieten Provision, in Drachengold, sonst keine Schlüssel. Nächster!“

## maklerin/talk
- Figur: Maklerin, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/maklerin__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Luftschloss
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## maklerin/walk
- Figur: Maklerin, Bewegung: Gehen (Seite)
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Die Schritte sind langsamer.
- Tafeln: tafeln/maklerin__walk_1.png, tafeln/maklerin__walk_2.png (vergrößert 3-fach)
- Tempo: 63 ms je Bild, zusammen 756 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Räume: Luftschloss
- Einsatz: Gehen zur Seite

## minka/talk
- Figur: Minka, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Nachgebessert. Dauert jetzt 2,2 statt 0,6 Sekunden.
- Tafeln: tafeln/minka__talk.png (vergrößert 5-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Taverne „Zum tänzelnden Pony-Express“
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## minka/walk
- Figur: Minka, Bewegung: Gehen (Seite)
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Die Schritte sind langsamer.
- Tafeln: tafeln/minka__walk.png (vergrößert 3-fach)
- Tempo: 75 ms je Bild, zusammen 600 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Taverne „Zum tänzelnden Pony-Express“
- Einsatz: Gehen zur Seite

## moderwort/niesen
- Figur: Moderwort, Bewegung: Niesen
- Zuletzt geändert, so soll es sein: Das Niesen kommt erst auf „HAAATSCHIIII!“ am Ende des Satzes. Lose Punkte entfernt. Dauert jetzt 1,5 statt 0,8 Sekunden.
- Tafeln: tafeln/moderwort__niesen_1.png, tafeln/moderwort__niesen_2.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 1530 ms, einmal
- Abspielfolge der Zellen: [0, 1, 1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 6, 6, 7, 7, 0]
- Räume: Thronsaal
- Einsatz: welt-1, Satz W1_THRO_MOD_0250 (am_ende, 1.3): „Was … was ist das … nein … NEIN … HAAATSCHIIII!“

## moderwort/talk
- Figur: Moderwort, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Nachgebessert.
- Tafeln: tafeln/moderwort__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Thronsaal
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## moderwort_kochloeffel/idle
- Figur: Moderwort mit Kochlöffel, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/moderwort_kochloeffel__idle.png (vergrößert 3-fach)
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Thronsaal
- Einsatz: Ruhebild im Raum

## moderwort_kochloeffel/talk
- Figur: Moderwort mit Kochlöffel, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/moderwort_kochloeffel__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Thronsaal
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## moderwort_kochloeffel/zaubern
- Figur: Moderwort mit Kochlöffel, Bewegung: Zaubern
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/moderwort_kochloeffel__zaubern.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 2040 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 2, 3, 4, 5, 1, 1, 1, 1, 5, 4, 3, 2, 0, 0]
- Räume: Thronsaal
- Einsatz: welt-1, Satz W1_THRO_MOD_0050 (vor): „DIE MAKLERIN! Sie war schon hier! Sie hat Fotos gemacht! Vom Schlafzimmer!“
- Einsatz: welt-1, Satz W1_THRO_MOD_0010 (mit): „Wer wagt es … hatschi … meinen Thronsaal zu betreten?“
- Einsatz: welt-1, Satz W1_THRO_MOD_0210 (mit): „Ein Kochlöffel? Ich habe einen echten Stab! Zittere! Hat… hatschi.“

## rotkaeppchen/pakete
- Figur: Rotkäppchen, Bewegung: Pakete tragen
- Zuletzt geändert, so soll es sein: Nachgebessert. Dauert jetzt 2,4 statt 1,7 Sekunden.
- Tafeln: tafeln/rotkaeppchen__pakete_1.png, tafeln/rotkaeppchen__pakete_2.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 2400 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14, 0, 0]
- Räume: Dorfplatz Unterbrösel, Zauberwald
- Einsatz: welt-1, im Hintergrund oder beim Warten: {geste = "pakete"}
