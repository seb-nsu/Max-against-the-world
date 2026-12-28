# Lauf 08_welt-2

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## faecherwedler/faecheln
- Figur: Fächerwedler, Bewegung: Fächeln
- Tafeln: tafeln/faecherwedler__faecheln_1.png, tafeln/faecherwedler__faecheln_2.png, tafeln/faecherwedler__faecheln_3.png (vergrößert 3-fach)
- Raumtafel: raum/faecherwedler__faecheln.jpg
- Tempo: 110 ms je Bild, zusammen 2530 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 4, 5, 6, 7, 8, 9, 10, 11, 3, 2, 1]
- Räume: Stadion, Thronsaal
- Einsatz: welt-2, im Hintergrund oder beim Warten: {geste = "faecheln"}

## faecherwedler/idle
- Figur: Fächerwedler, Bewegung: Stehen
- Tafeln: tafeln/faecherwedler__idle.png (vergrößert 4-fach)
- Raumtafel: raum/faecherwedler__idle.jpg
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Stadion, Thronsaal
- Einsatz: Ruhebild im Raum

## faecherwedler/talk
- Figur: Fächerwedler, Bewegung: Reden
- Tafeln: tafeln/faecherwedler__talk.png (vergrößert 3-fach)
- Raumtafel: raum/faecherwedler__talk.jpg
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Stadion, Thronsaal
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## faehrmann/bart_kratzen
- Figur: Fährmann, Bewegung: Bart kratzen
- Tafeln: tafeln/faehrmann__bart_kratzen.png (vergrößert 3-fach)
- Raumtafel: raum/faehrmann__bart_kratzen.jpg
- Tempo: 120 ms je Bild, zusammen 3720 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 6, 7, 8, 1, 1, 3, 4, 5, 4, 3, 1, 3, 4, 5, 4, 3, 1, 3, 4, 5, 4, 3, 1, 8, 7, 6, 0, 0]
- Räume: Fährsteg Olympia, Hafen Syrakus, Nil-Delta mit Fährsteg
- Einsatz: welt-2, Satz W2_NIL_FAE_0490 (mit): „Eine leere Dose. Die glänzt zwar wie Silber, ist aber keins. Ich bin alt, Junge, aber nicht blind.“
- Einsatz: welt-2, Satz W2_ABS_FAE_0010 (mit): „Mehr weiß ich nicht, Junge. Ich weiß nur, wohin der Fluss fließt. Und wann. Und wer zahlt.“
- Einsatz: welt-2, Satz W2_FAHR_FAE_0045 (mit): „Hundertzwölf Jahre bis Olympia, aber da halten wir nicht.“

## faehrmann/gaehnen
- Figur: Fährmann, Bewegung: Gähnen
- Tafeln: tafeln/faehrmann__gaehnen.png (vergrößert 3-fach)
- Raumtafel: raum/faehrmann__gaehnen.jpg
- Tempo: 120 ms je Bild, zusammen 4080 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 3, 4, 5, 6, 1, 7, 8, 9, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10, 9, 8, 7, 1, 6, 5, 4, 3, 0, 0]
- Räume: Fährsteg Olympia, Hafen Syrakus, Nil-Delta mit Fährsteg
- Einsatz: welt-2, im Hintergrund oder beim Warten: {gesten = ["gaehnen", "gaehnen_stab", "bart_kratzen"], abstand = [20.0, 40.0]}

## hermes/reden_pose
- Figur: Hermes, Bewegung: Redegeste
- Tafeln: tafeln/hermes__reden_pose.png (vergrößert 4-fach)
- Raumtafel: raum/hermes__reden_pose.jpg
- Tempo: 150 ms je Bild, zusammen 1200 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 1, 2, 2, 2, 1]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Stadion, Startbüro
- Einsatz: welt-2, Satz W2_ABS_HER_0050 (statt_talk): „Keine Zeit, keine Zeit! Ich hab dir alles gesagt! Glaub ich! Wo war ich? Egal! Weiter!“
- Einsatz: welt-2, Satz W2_BUER_HER_0610 (statt_talk): „Meine Sandalen? Klar, nimm sie! Die wollen sowieso immer weg. Schnür sie gut, sonst sind sie vor dir im Ziel. Oder in Ägypten.“
- Einsatz: welt-2, Satz W2_NIL_HER_0975 (statt_talk): „Ich muss weiter, Termine! Und euer Startpass … ach, den habt ihr schon. Dann vergesst, was ich nicht gesagt habe.“

## hermes/tasche
- Figur: Hermes, Bewegung: Tasche
- Tafeln: tafeln/hermes__tasche_1.png, tafeln/hermes__tasche_2.png (vergrößert 3-fach)
- Raumtafel: raum/hermes__tasche.jpg
- Tempo: 90 ms je Bild, zusammen 2880 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 7, 8, 9, 10, 11, 12, 13, 14, 7, 7, 6, 5, 4, 3, 2, 1, 0]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Stadion, Startbüro
- Einsatz: welt-2, Satz W2_NIL_HER_0910 (vor): „Post! Eilpost! Dringend und älter als ich! Tut mir leid, ich bin beim Orakel falsch abgebogen!“
- Einsatz: welt-2, Satz W2_PARA_HER_0340 (vor): „Wartet! Noch ein Brief! Von „Konrad, Dachboden“! Nein, Moment. Das ist derselbe. Der war nur in einem anderen Beutel.“
- Einsatz: welt-2, Satz W2_BUER_HER_0330 (mit): „Hallo! Da seid ihr ja! Ich hab's rausgefunden: Euer Startpass ist in einem anderen Büro!“

## hieron/bart_streichen
- Figur: Hieron, Bewegung: Bart streichen
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,6 statt 3,0 Sekunden.
- Tafeln: tafeln/hieron__bart_streichen.png (vergrößert 3-fach)
- Raumtafel: raum/hieron__bart_streichen.jpg
- Tempo: 120 ms je Bild, zusammen 3600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 3, 4, 5, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 6, 5, 4, 3, 0, 0]
- Räume: Archimedes' Werkstatt
- Einsatz: welt-2, Satz W2_ABS_HIE_0180 (mit): „Wenn du mich noch mal ansprichst, will ich eine Lösung hören. Oder eine Krone. Am liebsten beides.“
- Einsatz: welt-2, Satz W2_WERK_HIE_0620 (mit): „Genau. Dann erklär mir das bitte. Ich verstehe es nämlich auch nicht, und ich bin der König.“
- Einsatz: welt-2, im Hintergrund oder beim Warten: [ { gesten = ["bart_streichen", "finger_trommeln"]

## hieron/finger_trommeln
- Figur: Hieron, Bewegung: Finger trommeln
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,5 statt 2,0 Sekunden.
- Tafeln: tafeln/hieron__finger_trommeln.png (vergrößert 3-fach)
- Raumtafel: raum/hieron__finger_trommeln.jpg
- Tempo: 150 ms je Bild, zusammen 2550 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0]
- Räume: Archimedes' Werkstatt
- Einsatz: welt-2, Satz W2_WERK_HIE_0500 (mit): „Eine falsche Krone tragen? Dann bin ich ein falscher König.“
- Einsatz: welt-2, im Hintergrund oder beim Warten: [ { gesten = ["bart_streichen", "finger_trommeln"]

## hieron/ungeduld
- Figur: Hieron, Bewegung: Ungeduld
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,5 statt 2,8 Sekunden.
- Tafeln: tafeln/hieron__ungeduld_1.png, tafeln/hieron__ungeduld_2.png (vergrößert 3-fach)
- Raumtafel: raum/hieron__ungeduld.jpg
- Tempo: 150 ms je Bild, zusammen 3450 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 7, 8, 9, 10, 11, 0]
- Räume: Archimedes' Werkstatt
- Einsatz: welt-2, Satz W2_WERK_HIE_0480 (mit): „Hier, die Krone und der Barren, beide gleich schwer.“
- Einsatz: welt-2, Satz W2_KRON_HIE_0170 (mit): „Gefälscht. Gut. Also, nicht gut. Aber gut zu wissen. Der Goldschmied bekommt Besuch.“

## leonidas/bruellen
- Figur: Leonidas, Bewegung: Brüllen
- Tafeln: tafeln/leonidas__bruellen_1.png, tafeln/leonidas__bruellen_2.png (vergrößert 3-fach)
- Raumtafel: raum/leonidas__bruellen.jpg
- Tempo: 120 ms je Bild, zusammen 5760 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 3, 4, 3, 4, 3, 4, 3, 4, 3, 4, 3, 3, 2, 11, 5, 8, 8, 7, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 6, 11, 0, 0]
- Räume: Stadion
- Einsatz: welt-2, Satz W2_STAD_LEO_0130 (mit): „WER BIST DU?“
- Einsatz: welt-2, Satz W2_DISK_LEO_0010 (mit): „DER DISKUS IST WEG! DER OFFIZIELLE! GESTOHLEN! HEUTE NACHT! IM STADION!“
- Einsatz: welt-2, Satz W2_FINA_LEO_0050 (mit): „MEIN EINTOPF!“
