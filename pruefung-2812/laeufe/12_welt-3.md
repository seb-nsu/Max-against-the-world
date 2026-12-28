# Lauf 12_welt-3

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## kalle/lachen
- Figur: Kalle, Bewegung: Lachen
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,6 statt 2,4 Sekunden.
- Tafeln: tafeln/kalle__lachen.png (vergrößert 3-fach)
- Raumtafel: raum/kalle__lachen.jpg
- Tempo: 120 ms je Bild, zusammen 3600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 3, 4, 5, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 5, 4, 3, 0, 0]
- Räume: Dachboden, Laboreingang, Widerstandsbasis
- Einsatz: welt-3, Satz W3_BAS_KAL_0110 (mit): „Haha! Ja! Das macht sie immer, also, die Simulation, die übersetzt alles.“
- Einsatz: welt-3, im Hintergrund oder beim Warten: {gesten = ["tippen", "tippen", "lachen"], raum = "widerstandsbasis", abstand = [15.0, 30.0]}

## kalle/zeigen
- Figur: Kalle, Bewegung: Zeigen
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,2 statt 1,8 Sekunden.
- Tafeln: tafeln/kalle__zeigen.png (vergrößert 3-fach)
- Raumtafel: raum/kalle__zeigen.jpg
- Tempo: 90 ms je Bild, zusammen 3240 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 4, 3, 2, 1, 0, 0]
- Räume: Dachboden, Laboreingang, Widerstandsbasis
- Einsatz: welt-3, Satz W3_BAS_KAL_0150 (mit): „Das Terminal neben deiner Kapsel bringt dich zurück, also, rüber.“

## morphaeus/brille_hochschieben
- Figur: Morphäus, Bewegung: Brille hochschieben
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,4 statt 2,9 Sekunden.
- Tafeln: tafeln/morphaeus__brille_hochschieben.png (vergrößert 3-fach)
- Raumtafel: raum/morphaeus__brille_hochschieben.jpg
- Tempo: 140 ms je Bild, zusammen 3360 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 3, 4, 5, 6, 1, 1, 7, 8, 2, 2, 2, 8, 7, 1, 1, 6, 5, 4, 3, 0, 0]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: welt-3, Satz W3_NUD_MOR_0210 (mit): „Psst. Hier. Hinter der Säule. Bestell das Erkennungsgericht, dann wissen wir, dass du es bist.“
- Einsatz: welt-3, im Hintergrund oder beim Warten: {gesten = ["haende_falten", "brille_hochschieben"], abstand = [20.0, 35.0]}

## morphaeus/kater_halten
- Figur: Morphäus, Bewegung: Kater halten
- Tafeln: tafeln/morphaeus__kater_halten_1.png, tafeln/morphaeus__kater_halten_2.png, tafeln/morphaeus__kater_halten_3.png, tafeln/morphaeus__kater_halten_4.png (vergrößert 2-fach)
- Raumtafel: raum/morphaeus__kater_halten.jpg
- Tempo: 100 ms je Bild, zusammen 2800 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: im Code skripte/welt_3.gd:1670: if mor == null or pix == null or not mor.hat_animation("kater_halten"):
- Einsatz: im Code skripte/welt_3.gd:1680: mor.geste("kater_halten", false, CQFigur.GESTE_HALTEN)

## morphaeus/nicken
- Figur: Morphäus, Bewegung: Nicken
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,4 statt 1,2 Sekunden.
- Tafeln: tafeln/morphaeus__nicken.png (vergrößert 4-fach)
- Raumtafel: raum/morphaeus__nicken.jpg
- Tempo: 150 ms je Bild, zusammen 1350 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 4, 4, 2, 1, 0, 0]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: welt-3, Satz W3_NUD_MOR_0610 (mit): „Antworte ihm nicht so, wie du denkst. Antworte so, wie die Leute hier es tun. Sieh dich um.“

## orakel_oma/haende_falten
- Figur: Orakel-Oma, Bewegung: Hände falten
- Tafeln: tafeln/orakel_oma__haende_falten.png (vergrößert 3-fach)
- Raumtafel: raum/orakel_oma__haende_falten.jpg
- Tempo: 120 ms je Bild, zusammen 4560 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 2, 3, 4, 5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 4, 3, 2, 0, 0, 0]
- Räume: Küche der Orakel-Oma
- Einsatz: welt-3, im Hintergrund oder beim Warten: {gesten = ["haende_falten"], raum = "kueche_orakel", abstand = [20.0, 35.0]}

## orakel_oma/kehren
- Figur: Orakel-Oma, Bewegung: Kehren
- Tafeln: tafeln/orakel_oma__kehren_1.png, tafeln/orakel_oma__kehren_2.png, tafeln/orakel_oma__kehren_3.png (vergrößert 2-fach)
- Raumtafel: raum/orakel_oma__kehren.jpg
- Tempo: 90 ms je Bild, zusammen 5310 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 42, 42, 42, 42, 42, 43, 44, 45, 46, 47, 48, 49, 50, 0, 0]
- Räume: Küche der Orakel-Oma
- Einsatz: welt-3, Satz W3_KUCH_ORA_0220 (mit): „Das ist dasselbe, Kind. Ungeschick ist einfach Schicksal, das keine Lust hatte, sich vorzustellen.“

## orakel_oma/ofen
- Figur: Orakel-Oma, Bewegung: Zum Ofen bücken
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,4 statt 1,6 Sekunden.
- Tafeln: tafeln/orakel_oma__ofen.png (vergrößert 3-fach)
- Raumtafel: raum/orakel_oma__ofen.jpg
- Tempo: 120 ms je Bild, zusammen 3360 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 0, 0]
- Räume: Küche der Orakel-Oma
- Einsatz: welt-3, Satz W3_KUCH_ORA_0010 (mit): „Setz dich. Du willst gleich fragen, ob ich wirklich alles vorher weiß. Ja. Du willst dann einen Keks. Nein. Die sind noch heiß.“

## orakel_oma/rede_geste
- Figur: Orakel-Oma, Bewegung: Redegeste
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,9 statt 1,1 Sekunden.
- Tafeln: tafeln/orakel_oma__rede_geste.png (vergrößert 4-fach)
- Raumtafel: raum/orakel_oma__rede_geste.jpg
- Tempo: 120 ms je Bild, zusammen 2880 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0]
- Räume: Küche der Orakel-Oma
- Einsatz: welt-3, Satz W3_KUCH_ORA_0030 (mit): „Doch. Und bevor du gehst, wirst du mein Sparschwein zerschlagen. Das blaue. Vom Regal.“
- Einsatz: welt-3, Satz W3_KUCH_ORA_0120 (mit): „Da steckt mein Geheimrezept drin. Das Gewürz für die Kekse.“

## orakel_oma/stirn
- Figur: Orakel-Oma, Bewegung: Stirn
- Tafeln: tafeln/orakel_oma__stirn.png (vergrößert 3-fach)
- Raumtafel: raum/orakel_oma__stirn.jpg
- Tempo: 120 ms je Bild, zusammen 1560 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 4, 4, 4, 4, 3, 2, 1, 0]
- Räume: Küche der Orakel-Oma
- Einsatz: welt-3, Satz W3_KUCH_ORA_0160 (halten_mit, 2.0): „…“

## orakel_oma/zum_regal
- Figur: Orakel-Oma, Bewegung: Zum Regal
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,4 statt 1,6 Sekunden.
- Tafeln: tafeln/orakel_oma__zum_regal.png (vergrößert 3-fach)
- Raumtafel: raum/orakel_oma__zum_regal.jpg
- Tempo: 120 ms je Bild, zusammen 3360 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 3, 2, 1, 0]
- Räume: Küche der Orakel-Oma
- Einsatz: welt-3, Satz W3_KUCH_ORA_0050 (mit): „Das haben alle gesagt. Alle siebenundvierzig. Ich hab eine Liste. Neben den Rezepten.“
- Einsatz: welt-3, Satz W3_KUCH_ORA_0170 (vor): „Siebenundvierzig Leute, und keiner hat das gesagt. Ich wusste, dass du es sagst. Ich hab nur gehofft, du lässt dir Zeit.“
