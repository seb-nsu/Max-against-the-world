# Lauf 01_max

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## max/aufheben
- Figur: Max, Bewegung: Aufheben
- Tafeln: tafeln/max__aufheben.png (vergrößert 3-fach)
- Raumtafel: raum/max__aufheben.jpg
- Tempo: 110 ms je Bild, zusammen 1430 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 3, 3, 7, 7, 4, 5, 6, 6, 0]
- Einsatz: im Code skripte/spiel.gd:1330: if e.size() >= 2 and String(e[1]) in ["aufheben", "benutzen"]:
- Einsatz: im Code skripte/spiel.gd:1352: var anim := "aufheben" if boden else "benutzen"

## max/code_sicht
- Figur: Max, Bewegung: Code Sicht
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,9 statt 1,3 Sekunden.
- Tafeln: tafeln/max__code_sicht.png (vergrößert 4-fach)
- Raumtafel: raum/max__code_sicht.jpg
- Tempo: 120 ms je Bild, zusammen 1920 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0]
- Einsatz: welt-3, Satz W3_TUER_MAX_0150 (vor): „Moment. Wenn ich die Augen zusammenkneife … Da hängen Wörter dran. An der Tür, an ihm, in grün, wie Preisschilder.“

## max/diskus
- Figur: max, Bewegung: diskus
- Zuletzt geändert, so soll es sein: Loser Strich beim Diskuswurf → Der lose Strich hinter dem Rücken ist weg.
- Tafeln: tafeln/max__diskus_1.png, tafeln/max__diskus_2.png, tafeln/max__diskus_3.png (vergrößert 3-fach)
- Raumtafel: raum/max__diskus.jpg
- Tempo: 100 ms je Bild, zusammen 1700 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
- Einsatz: welt-2, Satz W2_FINA_NAR_0120 (vor): „Wurf eins: Der Teller segelt über den Fluss.“
- Einsatz: welt-2, Satz W2_FINA_NAR_0160 (vor): „Der Diskus fliegt. Weit. Sehr weit. Die Kurzschrift-Kratzer pfeifen im Wind.“
- Einsatz: welt-2, Satz W2_FINA_NAR_0165 (vor): „Die Wurfscheibe fliegt. Weit. Sehr weit.“

## max/fallen
- Figur: max, Bewegung: fallen
- Zuletzt geändert, so soll es sein: Max verliert beim Fallen einen Schuh → Zeichen, Schuhe, Sohlen und Umschläge ergänzt.
- Tafeln: tafeln/max__fallen_1.png, tafeln/max__fallen_2.png (vergrößert 3-fach)
- Raumtafel: raum/max__fallen.jpg
- Tempo: 100 ms je Bild, zusammen 1100 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 3, 3, 4, 5, 5, 5, 5]
- Einsatz: im Code game/rooms/dorfplatz/room_dorfplatz.gd:121: C.Max.geste("fallen", false, CQFigur.GESTE_HALTEN)
- Einsatz: im Code game/rooms/dorfplatz/room_dorfplatz.gd:122: fall = maxf(0.3, C.Max.bild_zeit("fallen", 3))  # Bild 3: Aufprall
- Einsatz: im Code game/rooms/dorfplatz/room_dorfplatz.gd:232: and C.Max.hat_animation("fallen")

## max/fernbedienung_schuetteln
- Figur: Max, Bewegung: Fernbedienung schütteln
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,3 statt 1,0 Sekunden.
- Tafeln: tafeln/max__fernbedienung_schuetteln.png (vergrößert 4-fach)
- Raumtafel: raum/max__fernbedienung_schuetteln.jpg
- Tempo: 145 ms je Bild, zusammen 1305 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 1, 3, 1, 0, 0]
- Einsatz: welt-4, Satz W4_FERN_MAX_0270 (mit): „Umschalten geht hier nicht. Das Studio hat keine Nachbarn, es ist eine Sackgasse mit sehr teurem Teppich.“

## max/goldene_fernbedienung
- Figur: Max, Bewegung: Goldene Fernbedienung
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,9 statt 1,1 Sekunden.
- Tafeln: tafeln/max__goldene_fernbedienung.png (vergrößert 4-fach)
- Raumtafel: raum/max__goldene_fernbedienung.jpg
- Tempo: 120 ms je Bild, zusammen 2880 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 0]
- Einsatz: finale, Satz FI_DACH_OPA_0070 (mit): „Die Fernbedienung! Die goldene! Du hast sie! Gib sie her. Nein. Warte. Erst die anderen.“

## max/haende_ansehen
- Figur: Max, Bewegung: Hände ansehen
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,4 statt 1,7 Sekunden.
- Tafeln: tafeln/max__haende_ansehen.png (vergrößert 4-fach)
- Raumtafel: raum/max__haende_ansehen.jpg
- Tempo: 130 ms je Bild, zusammen 3380 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 0, 0]
- Einsatz: welt-4, Satz W4_KAPI_MAX_0010 (mit): „Ich hab Umrisse, und zwar dicke. Und Punkte auf der Haut. Bitte lass das Zeichnung sein und keine Windpocken.“

## max/heisser_sand
- Figur: Max, Bewegung: Heisser Sand
- Tafeln: tafeln/max__heisser_sand_1.png, tafeln/max__heisser_sand_2.png (vergrößert 3-fach)
- Raumtafel: raum/max__heisser_sand.jpg
- Tempo: 80 ms je Bild, zusammen 2160 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1, 0]
- Einsatz: welt-2, Satz W2_TAG1_MAX_0110 (mit): „Heiß. Heiß. Heiß. Heiß!“

## max/hexenschuss
- Figur: Max, Bewegung: Hexenschuss
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,2 statt 1,9 Sekunden.
- Tafeln: tafeln/max__hexenschuss.png (vergrößert 4-fach)
- Tempo: 120 ms je Bild, zusammen 2160 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 1, 1, 0, 0, 0, 0]
- Einsatz: im Skript nicht zugeordnet

## max/hinknien_dose
- Figur: max, Bewegung: hinknien_dose
- Zuletzt geändert, so soll es sein: Knie abgeschnitten, Dose löst sich auf → Knie ergänzt, Dose bleibt in der Hand, die Tasse stellt er ab.
- Tafeln: tafeln/max__hinknien_dose_1.png, tafeln/max__hinknien_dose_2.png (vergrößert 3-fach)
- Raumtafel: raum/max__hinknien_dose.jpg
- Tempo: 80 ms je Bild, zusammen 2560 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 10, 11, 12, 13, 14, 15, 0, 0]
- Einsatz: einsatz, Satz P0_DACH_MAX_0285 (vor): „Hey, Pixel. Riech mal, was ich hier hab.“

## max/hinknien_tasse
- Figur: max, Bewegung: hinknien_tasse
- Zuletzt geändert, so soll es sein: Knie abgeschnitten, Dose löst sich auf → Knie ergänzt, Dose bleibt in der Hand, die Tasse stellt er ab.
- Tafeln: tafeln/max__hinknien_tasse_1.png, tafeln/max__hinknien_tasse_2.png (vergrößert 3-fach)
- Raumtafel: raum/max__hinknien_tasse.jpg
- Tempo: 80 ms je Bild, zusammen 2800 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 10, 11, 12, 12, 5, 4, 3, 2, 1, 0, 0]
- Einsatz: einsatz, Satz P0_DACH_MAX_0367 (vor): „Bitte sehr: Thunfisch an kaltem Tee, serviert in Opas Teetasse.“
