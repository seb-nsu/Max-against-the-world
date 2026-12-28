# Lauf 04_familie

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## mutter/walk
- Figur: mutter, Bewegung: walk
- Zuletzt geändert, so soll es sein: Loch im Schuh der Mutter → Das Loch im hinteren Schuh ist gefüllt.
- Tafeln: tafeln/mutter__walk_1.png, tafeln/mutter__walk_2.png (vergrößert 3-fach)
- Raumtafel: raum/mutter__walk.jpg
- Tempo: 90 ms je Bild, zusammen 900 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
- Räume: Wohnzimmer
- Einsatz: Gehen zur Seite

## opa/batterie_einlegen
- Figur: opa, Bewegung: batterie_einlegen
- Zuletzt geändert, so soll es sein: Die graue Fernbedienung ist rotbraun → In beiden Bewegungen grau.
- Tafeln: tafeln/opa__batterie_einlegen_1.png, tafeln/opa__batterie_einlegen_2.png (vergrößert 3-fach)
- Raumtafel: raum/opa__batterie_einlegen.jpg
- Tempo: 120 ms je Bild, zusammen 3840 ms, einmal
- Abspielfolge der Zellen: [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 0]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Spukhaus, Halle, Testkammer 1, Widerstandsbasis, Wohnzimmer
- Einsatz: finale, Satz FI_DACH_NAR_0110 (mit): „Max gibt sie ihm. Glitzer, ein leises Plopp: In Opas Hand ist sie grau und abgegriffen.“

## opa/ei_einsetzen
- Figur: opa, Bewegung: ei_einsetzen
- Zuletzt geändert, so soll es sein: Hühnerei statt Drachenei → Neu gezeichnet: Er nimmt das goldene Drachenei und setzt es in die Fassung.
- Tafeln: tafeln/opa__ei_einsetzen.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 1760 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 12, 12]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Spukhaus, Halle, Testkammer 1, Widerstandsbasis, Wohnzimmer
- Einsatz: im Code skripte/finale.gd:618: await opa.geste("ei_einsetzen", true, CQFigur.GESTE_HALTEN)

## opa/fernbedienung_zielen
- Figur: opa, Bewegung: fernbedienung_zielen
- Zuletzt geändert, so soll es sein: Die graue Fernbedienung ist rotbraun → In beiden Bewegungen grau.
- Tafeln: tafeln/opa__fernbedienung_zielen_1.png, tafeln/opa__fernbedienung_zielen_2.png (vergrößert 3-fach)
- Raumtafel: raum/opa__fernbedienung_zielen.jpg
- Tempo: 85 ms je Bild, zusammen 2720 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 10, 9, 8, 7, 6, 5, 2, 1, 0]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Spukhaus, Halle, Testkammer 1, Widerstandsbasis, Wohnzimmer
- Einsatz: finale, Satz FI_DACH_NAR_0190 (mit): „Opa richtet die Zündkapsel auf den Empfänger und drückt. Die Maschine brummt an.“

## opa/klein
- Figur: Opa, Bewegung: Klein
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,3 statt 2,6 Sekunden.
- Tafeln: tafeln/opa__klein.png (vergrößert 3-fach)
- Raumtafel: raum/opa__klein.jpg
- Tempo: 115 ms je Bild, zusammen 3335 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 6, 6, 7, 8, 8, 7, 6, 6, 6, 7, 8, 8, 7, 6, 6, 5, 4, 3, 2, 1, 0]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Spukhaus, Halle, Testkammer 1, Widerstandsbasis, Wohnzimmer
- Einsatz: finale, Satz FI_AUFL_OPA_0100 (mit): „Ein … Backofen. Ein selbstgebauter. Mit Dampfdruck und Rührwerk. Modell Konrad.“
- Einsatz: finale, Satz FI_AUFL_OPA_0330 (mit): „Der rote Kreis. Heute. Omas Geburtstag.“

## opa/mehl_lachen
- Figur: opa, Bewegung: mehl_lachen
- Zuletzt geändert, so soll es sein: Das Mehl ist sofort wieder weg → Er lacht weiter, solange er spricht. Das Mehl, das plötzlich da und wieder weg war, ist entfernt.
- Tafeln: tafeln/opa__mehl_lachen.png (vergrößert 4-fach)
- Raumtafel: raum/opa__mehl_lachen.jpg
- Tempo: 120 ms je Bild, zusammen 2640 ms, einmal
- Abspielfolge der Zellen: [0, 0, 2, 3, 4, 3, 4, 3, 4, 3, 4, 3, 4, 3, 4, 3, 4, 3, 2, 2, 0, 0]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Spukhaus, Halle, Testkammer 1, Widerstandsbasis, Wohnzimmer
- Einsatz: finale, Satz FI_WOHN_OPA_0290 (mit): „Das Passwort. Ehrenwort eines Wissenschaftlers. Hier.“

## opa_hologramm/reden_pose
- Figur: Opa als Hologramm, Bewegung: Redegeste
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,4 statt 0,6 Sekunden.
- Tafeln: tafeln/opa_hologramm__reden_pose.png (vergrößert 6-fach)
- Raumtafel: raum/opa_hologramm__reden_pose.jpg
- Tempo: 120 ms je Bild, zusammen 2400 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 2, 1, 0, 0, 2, 3, 3, 1, 0, 2, 1, 0, 3, 2, 1, 1]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Spukhaus, Halle, Testkammer 1, Widerstandsbasis, Wohnzimmer
- Einsatz: einsatz, Satz P0_DACH_OPA_0030 (statt_talk): „Passwörter sind was für Leute, die eine Zukunft haben. Und so, wie es gerade aussieht, haben wir vielleicht keine mehr.“
- Einsatz: einsatz, Satz P0_DACH_OPA_0110 (statt_talk): „Vier Dinge, dann kriegst du das Passwort. Ehrenwort eines Wissenschaftlers. Ich unterschreib's dir auch.“

## pixel/aufstehen
- Figur: pixel, Bewegung: aufstehen
- Zuletzt geändert, so soll es sein: Pixels Schwanzspitze wechselt die Farbe → Überall grau, in allen Bewegungen von Pixel.
- Tafeln: tafeln/pixel__aufstehen.png (vergrößert 3-fach)
- Raumtafel: raum/pixel__aufstehen.jpg
- Tempo: 65 ms je Bild, zusammen 1625 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 22]
- Einsatz: im Code game/characters/pixel/character_pixel.gd:91: if hat_animation("aufstehen") and not gesten_aus() and not _abseits():
- Einsatz: im Code game/characters/pixel/character_pixel.gd:92: geste("aufstehen", false)
- Einsatz: im Code game/characters/pixel/character_pixel.gd:149: anim in ["aufstehen", HINSETZEN, "idle"]

## pixel/aufwachen
- Figur: pixel, Bewegung: aufwachen
- Zuletzt geändert, so soll es sein: Pixel hat kurz ein anderes Gesicht → Gesicht stimmt in jedem Bild, dazu Zwischenbilder.
- Tafeln: tafeln/pixel__aufwachen.png (vergrößert 3-fach)
- Raumtafel: raum/pixel__aufwachen.jpg
- Tempo: 120 ms je Bild, zusammen 4800 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 4, 4, 4, 4, 4, 5, 5, 5, 6, 6, 6, 13, 14, 15, 16, 17, 18, 7, 7, 8, 8, 9, 10, 11, 12, 12]
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:270: and C.Pixel.hat_animation("aufwachen")
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:273: await C.Pixel.geste("aufwachen", true, "stehen")

## pixel/benommen
- Figur: Pixel, Bewegung: Benommen
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,0 statt 2,4 Sekunden.
- Tafeln: tafeln/pixel__benommen.png (vergrößert 3-fach)
- Raumtafel: raum/pixel__benommen.jpg
- Tempo: 150 ms je Bild, zusammen 3000 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 0, 0]
- Einsatz: welt-4, Satz W4_KAPI_PIX_0070 (mit): „Was wollte ich sagen? Egal.“

## pixel/drehbuch_stibitzen
- Figur: pixel, Bewegung: drehbuch_stibitzen
- Zuletzt geändert, so soll es sein: Das gestohlene Drehbuch verschwindet → Pixel holt das Heft zum passenden Satz und trägt es weg. Der Erzähler greift danach ins Leere und redet ohne Blätter weiter.
- Tafeln: tafeln/pixel__drehbuch_stibitzen.png (vergrößert 3-fach)
- Tempo: 140 ms je Bild, zusammen 3920 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
- Einsatz: im Code skripte/welt_4.gd:2238: p.geste("drehbuch_stibitzen", false, CQFigur.GESTE_HALTEN)

## pixel/heldenpose
- Figur: Pixel, Bewegung: Heldenpose
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,6 statt 2,6 Sekunden. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/pixel__heldenpose.png (vergrößert 3-fach)
- Raumtafel: raum/pixel__heldenpose.jpg
- Tempo: 120 ms je Bild, zusammen 3600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 7, 6, 5, 4, 2, 0, 0]
- Einsatz: welt-4, Satz W4_FABR_PIX_0350 (mit): „Die Helden folgen ihm. Also mir. Also uns, aber hauptsächlich mir.“

## pixel/hinlegen
- Figur: pixel, Bewegung: hinlegen
- Zuletzt geändert, so soll es sein: Pixel hat kurz ein anderes Gesicht → Gesicht stimmt in jedem Bild, dazu Zwischenbilder.
- Tafeln: tafeln/pixel__hinlegen.png (vergrößert 3-fach)
- Raumtafel: raum/pixel__hinlegen.jpg
- Tempo: 120 ms je Bild, zusammen 4080 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 4, 5, 5, 18, 17, 16, 15, 14, 13, 6, 6, 6, 7, 7, 8, 8, 8, 8, 10, 10, 10, 11, 11, 11, 12, 12, 12, 12]
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:284: and C.Pixel.hat_animation("hinlegen")
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:288: await C.Pixel.geste("hinlegen", true, "schlafen")
- Einsatz: im Code skripte/welt_4.gd:2176: await g.geste("hinlegen", true, g.GESTE_HALTEN)
