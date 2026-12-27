# Lauf 07_finale

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## pixel/gezogen
- Figur: Pixel, Bewegung: Gezogen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/pixel__gezogen.png (vergrößert 3-fach)
- Tempo: 50 ms je Bild, zusammen 1100 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 9, 10, 11, 12, 13, 9]
- Einsatz: im Code skripte/spiel.gd:1917: if c.hat_animation("gezogen"):
- Einsatz: im Code skripte/spiel.gd:1918: c.geste("gezogen", false, CQFigur.GESTE_HALTEN)

## pixel/haare
- Figur: Pixel, Bewegung: Haare ausschütteln
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 2,4 statt 1,7 Sekunden. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/pixel__haare.png (vergrößert 3-fach)
- Tempo: 85 ms je Bild, zusammen 2380 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13]
- Einsatz: einsatz, Satz W1_TURM_PIX_0200 (vor): „Schüttel.“
- Einsatz: einsatz, Satz W1_TURM_PIX_0210 (vor): „Noch einmal. Mein Winterfell geht für diese Aufgabe komplett drauf,“
- Einsatz: einsatz, Satz W1_TURM_PIX_0220 (vor): „Die letzte Spur. Wenn dein Großvater fragt, warum ich kahl bin,“

## pixel/handtuch_schlafen
- Figur: Pixel, Bewegung: Auf dem Handtuch schlafen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/pixel__handtuch_schlafen.png (vergrößert 6-fach)
- Tempo: 320 ms je Bild, zusammen 320 ms, Schleife
- Abspielfolge der Zellen: [1]
- Einsatz: einsatz, im Hintergrund oder beim Warten: { geste = "handtuch_schlafen", raum = "dachboden", zwischenspiel = 3, schalter = "ZS3_ANKUNFT" }

## pixel/hinlegen
- Figur: Pixel, Bewegung: Hinlegen
- Zuletzt geändert, so soll es sein: Das Gesicht stimmt in jedem Bild, dazu Zwischenbilder für den Schwanz.
- Tafeln: tafeln/pixel__hinlegen.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 3360 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 4, 5, 5, 6, 6, 6, 7, 7, 8, 8, 8, 8, 10, 10, 10, 11, 11, 11, 12, 12, 12, 12]
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:284: and C.Pixel.hat_animation("hinlegen")
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:288: await C.Pixel.geste("hinlegen", true, "schlafen")
- Einsatz: im Code skripte/welt_4.gd:2158: await g.geste("hinlegen", true, g.GESTE_HALTEN)

## pixel/hoodie_ziehen
- Figur: Pixel, Bewegung: Hoodie ziehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 6,0 statt 4,6 Sekunden. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/pixel__hoodie_ziehen.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 6000 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 12, 11, 10, 9, 8, 7, 8, 9, 10, 11, 12, 13, 12, 11, 10, 9, 8, 7, 8, 9, 10, 11, 12, 13, 12, 11, 10, 9, 8, 6, 5, 4, 3, 2, 1, 0]
- Einsatz: welt-4, Satz W4_STUD_PIX_0120 (mit): „Max. Max! Du bist mit dem Sofa verwachsen!“

## pixel/minka_umgarnen
- Figur: Pixel, Bewegung: Minka umgarnen
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Pixel geht zu Minka, schmiegt sich an und reibt den Kopf an ihr. Minka ist jetzt so groß wie sonst im Raum. Dauert jetzt 4,7 statt 2,9 Sekunden. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/pixel__minka_umgarnen.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 4680 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 0]
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:135: or not C.Pixel.hat_animation("minka_umgarnen")
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:142: await C.Pixel.geste("minka_umgarnen")

## pixel/niesen
- Figur: Pixel, Bewegung: Niesen
- Zuletzt geändert, so soll es sein: Die Schwanzspitze bleibt durchgehend grau.
- Tafeln: tafeln/pixel__niesen.png (vergrößert 3-fach)
- Tempo: 75 ms je Bild, zusammen 1875 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 5, 6, 7, 8, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 0, 0]
- Einsatz: einsatz, Satz ZS2_DACH_NAR_0090 (mit): „Eine Staubwolke steigt auf. Pixel niest.“
- Einsatz: welt-1, Satz W1_WALD_PIX_0540 (vor): „Hatschi.“

## pixel/schnuppern
- Figur: Pixel, Bewegung: Schnuppern
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/pixel__schnuppern.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 2600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 0, 0]
- Einsatz: einsatz, Satz W1_ANK_PIX_0040 (vor): „Auf Kanal 3, wenn ich den Drehknopf richtig gelesen habe, und ich lese Drehknöpfe grundsätzlich richtig.“
- Einsatz: einsatz, Satz W2_DISK_PIX_0070 (vor): „Er riecht nach Eintopf. Von seiner Mutter.“
- Einsatz: einsatz, Satz W2_DISK_PIX_0110 (vor): „Er riecht nach Wind, nach Post und nach Eile.“

## pixel/walk
- Figur: Pixel, Bewegung: Gehen
- Zuletzt geändert, so soll es sein: Gang neu gezeichnet. Aus der Gegenprüfung: Die Schwanzspitze ist grau wie im Sitzen.
- Tafeln: tafeln/pixel__walk.png (vergrößert 3-fach)
- Tempo: 32 ms je Bild, zusammen 384 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Einsatz: Gehen zur Seite

## pixel_ziege/talk
- Figur: Pixel als Ziege, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Nachgebessert. Dauert jetzt 2,2 statt 0,6 Sekunden.
- Tafeln: tafeln/pixel_ziege__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## hausmeister/lesen
- Figur: Modell 08/15, Bewegung: Lesen
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Er holt den Zettel hoch, der Latz bleibt da. Dauert jetzt 3,0 statt 2,6 Sekunden.
- Tafeln: tafeln/hausmeister__lesen_1.png, tafeln/hausmeister__lesen_2.png, tafeln/hausmeister__lesen_3.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 3000 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 0]
- Räume: Dachboden, Wohnzimmer
- Einsatz: welt-3, Satz W3_EING_HAU_0200 (vor): „Siebenundvierzig. Siebenundvierzig Sahra Konners. Bursche, das ist der schönste Tag meines Betriebslebens.“

## hausmeister/ofentuer_halten
- Figur: Modell 08/15, Bewegung: Ofentür halten
- Zuletzt geändert, so soll es sein: Du hattest recht, die Hose war fleckig und dunkler als im Stand. Die Pose ist jetzt neu gezeichnet und hat dieselben Farben und dünnen Linien. Dazu winkt er kurz herein. Dauert jetzt 4,5 statt 3,5 Sekunden.
- Tafeln: tafeln/hausmeister__ofentuer_halten_1.png, tafeln/hausmeister__ofentuer_halten_2.png (vergrößert 3-fach)
- Tempo: 140 ms je Bild, zusammen 4480 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 0, 0, 0, 13, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 6, 7, 8, 9, 10, 11, 12]
- Räume: Dachboden, Wohnzimmer
- Einsatz: im Code skripte/finale.gd:896: var pose := "ofentuer_halten" if r.hat_animation("ofentuer_halten") else "idle"
- Einsatz: im Code skripte/finale.gd:896: var pose := "ofentuer_halten" if r.hat_animation("ofentuer_halten") else "idle"

## hausmeister/ofentuer_start
- Figur: Modell 08/15, Bewegung: Ofentür Start
- Zuletzt geändert, so soll es sein: Die letzten Bilder passen jetzt zur neuen Pose an der Ofentür.
- Tafeln: tafeln/hausmeister__ofentuer_start_1.png, tafeln/hausmeister__ofentuer_start_2.png (vergrößert 3-fach)
- Tempo: 160 ms je Bild, zusammen 1440 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8]
- Räume: Dachboden, Wohnzimmer
- Einsatz: im Code skripte/finale.gd:907: if laufen and r.hat_animation("ofentuer_start"):
- Einsatz: im Code skripte/finale.gd:908: await r.geste("ofentuer_start")  # Prüfung 24.12.: Mopp anlehnen, Hände heben, statt sofort Hände oben

## hausmeister/spuelen
- Figur: Modell 08/15, Bewegung: Spülen
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Die Hand führt den Schwamm. Dauert jetzt 1,0 statt 0,6 Sekunden.
- Tafeln: tafeln/hausmeister__spuelen_1.png, tafeln/hausmeister__spuelen_2.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 1040 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Dachboden, Wohnzimmer
- Einsatz: im Code skripte/finale.gd:915: if not (r is CQFigur) or not r.is_inside_tree() or not r.hat_animation("spuelen"):
- Einsatz: im Code skripte/finale.gd:917: r.idle_animation = "spuelen"
