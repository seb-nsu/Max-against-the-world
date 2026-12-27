# Lauf 02_max

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## max/gehen_vorn
- Figur: Max, Bewegung: Gehen nach vorn
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__gehen_vorn.png (vergrößert 3-fach)
- Tempo: 75 ms je Bild, zusammen 900 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Einsatz: Gehen auf die Kamera zu

## max/hinknien_dose
- Figur: Max, Bewegung: Hinknien Dose
- Zuletzt geändert, so soll es sein: Das Knie ist ganz, und die Dose bleibt beim Aufstehen in der Hand.
- Tafeln: tafeln/max__hinknien_dose_1.png, tafeln/max__hinknien_dose_2.png (vergrößert 3-fach)
- Tempo: 80 ms je Bild, zusammen 2480 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 5, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 10, 11, 12, 13, 14, 15, 0, 0]
- Einsatz: einsatz, Satz P0_DACH_MAX_0285 (vor): „Hey, Pixel. Riech mal, was ich hier hab.“

## max/hinknien_tasse
- Figur: Max, Bewegung: Hinknien Tasse
- Zuletzt geändert, so soll es sein: Das Knie ist ganz. Er stellt die Tasse ab.
- Tafeln: tafeln/max__hinknien_tasse_1.png, tafeln/max__hinknien_tasse_2.png (vergrößert 3-fach)
- Tempo: 80 ms je Bild, zusammen 2560 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 5, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 10, 11, 12, 13, 14, 15, 16, 0, 0]
- Einsatz: einsatz, Satz P0_DACH_MAX_0367 (vor): „Bitte sehr: Thunfisch an kaltem Tee, serviert in Opas Teetasse.“

## max/kochloeffel
- Figur: Max, Bewegung: Kochlöffel
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__kochloeffel_1.png, tafeln/max__kochloeffel_2.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 1870 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 3, 4, 4, 5, 6, 7, 7, 8, 9, 10, 10]
- Einsatz: welt-1, Satz W1_STAB_STA_0510 (vor): „Er hängt an dir! Siehst du, wie er hängt! Er hat dich gewählt!“
- Einsatz: welt-1, Satz W1_STAB_MAX_0590 (vor): „Schwing. Nichts. Noch nichts. Aber es hat sich schon ziemlich dramatisch angefühlt.“

## max/kopf_kratzen
- Figur: Max, Bewegung: Kopf kratzen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__kopf_kratzen.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 1870 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 3, 3, 4, 4, 4, 4, 5, 6, 6, 6, 0, 0]
- Einsatz: einsatz, Satz W1_LUFT_MAX_0570 (vor): „Moment. Wenn die Maklerin Moderwort den Turm abschwatzt … wird der Turm frei.“

## max/landung
- Figur: Max, Bewegung: Landung
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__landung.png (vergrößert 4-fach)
- Tempo: 200 ms je Bild, zusammen 200 ms, Schleife
- Abspielfolge der Zellen: [0]
- Einsatz: im Code skripte/welt_2.gd:810: or not (C.Max is CQFigur and C.Max.hat_animation("landung"))
- Einsatz: im Code skripte/welt_2.gd:815: C.Max.geste("landung", false, CQFigur.GESTE_HALTEN)

## max/lichtroehre_schwingen
- Figur: Max, Bewegung: Lichtröhre schwingen
- Zuletzt geändert, so soll es sein: Kopf und Hals bleiben jetzt bis zum Schluss verbunden. Der Rückweg läuft über dieselben Bilder wie der Hinweg. Aus der Gegenprüfung: Neu gezeichnet. Der Fund betraf nur den Käsemann, der normale Max hatte dieselben Fehler.
- Tafeln: tafeln/max__lichtroehre_schwingen_1.png, tafeln/max__lichtroehre_schwingen_2.png, tafeln/max__lichtroehre_schwingen_3.png, tafeln/max__lichtroehre_schwingen_4.png, tafeln/max__lichtroehre_schwingen_5.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 2070 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 6, 7, 8, 8, 9, 10, 11, 11, 11, 11, 11, 12, 13, 14, 15, 0]
- Einsatz: welt-4, Satz W4_KAPI_MAX_0590 (vor): „WRRUMM. Eine riesige Blase, und die Helden weichen zurück. Die Lichtröhre ist hier ganz offiziell eine Waffe.“

## max/melken
- Figur: Max, Bewegung: Melken
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__melken_1.png, tafeln/max__melken_2.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 1430 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
- Einsatz: im Code game/characters/schmiede_ziege/character_schmiede_ziege.gd:87: if CQFigur.gesten_aus() or not is_instance_valid(m) or not m.hat_animation("melken"):
- Einsatz: im Code game/characters/schmiede_ziege/character_schmiede_ziege.gd:91: m.geste_halten("melken", 120.0, false)

## max/mit_drachenei
- Figur: Max, Bewegung: Mit Drachenei
- Zuletzt geändert, so soll es sein: Der orange Fleck auf dem Schuh ist weg.
- Tafeln: tafeln/max__mit_drachenei.png (vergrößert 4-fach)
- Tempo: 80 ms je Bild, zusammen 240 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2]
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:934: const MITBRINGSEL_GESTE := {1: "mit_drachenei", 2: "mit_kornsack", 3: "mit_energiezelle"}

## max/mit_energiezelle
- Figur: Max, Bewegung: Mit Energiezelle
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 0,9 statt 0,5 Sekunden.
- Tafeln: tafeln/max__mit_energiezelle.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 910 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 2, 3, 4, 4]
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:934: const MITBRINGSEL_GESTE := {1: "mit_drachenei", 2: "mit_kornsack", 3: "mit_energiezelle"}

## max/nudeln
- Figur: Max, Bewegung: Nudeln
- Zuletzt geändert, so soll es sein: Neu gezeichnet im Strich des Stands.
- Tafeln: tafeln/max__nudeln_1.png, tafeln/max__nudeln_2.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2310 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 10, 11, 12, 13, 14, 15, 16, 17, 0]
- Einsatz: welt-3, Satz W3_SUPP_MAX_0110 (vor): „Die ist … wirklich gut. Ich könnte fast reinweinen. Ich sag's nur, ich mach's nicht.“
