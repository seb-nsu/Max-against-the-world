# Lauf 16_welt-2

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## hermes/joggen_posen
- Figur: Hermes, Bewegung: Joggen auf der Stelle
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 0,7 statt 0,5 Sekunden.
- Tafeln: tafeln/hermes__joggen_posen_1.png, tafeln/hermes__joggen_posen_2.png (vergrößert 3-fach)
- Tempo: 55 ms je Bild, zusammen 660 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Räume: Dachboden, Nil-Delta mit Fährsteg, Stadion, Startbüro
- Einsatz: welt-2, im Hintergrund oder beim Warten: {geste = "joggen_posen"}

## hieron/talk
- Figur: Hieron, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hieron__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Archimedes' Werkstatt
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## hofkater/abziehen
- Figur: Hofkater, Bewegung: Abziehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hofkater__abziehen.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 2500 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 6, 5, 4, 3, 2, 1, 0]
- Räume: Thronsaal
- Einsatz: welt-2, Satz W2_DUEL_HOF_0290 (vor): „Drei zu zwei. Ich gratuliere nicht, ich gehe. Das Kissen ist sowieso durchgelegen.“

## hofkater/aufstehen
- Figur: Hofkater, Bewegung: Aufstehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hofkater__aufstehen.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 720 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Thronsaal
- Einsatz: im Code game/characters/pixel/character_pixel.gd:91: if hat_animation("aufstehen") and not gesten_aus() and not _abseits():
- Einsatz: im Code game/characters/pixel/character_pixel.gd:92: geste("aufstehen", false)
- Einsatz: im Code game/characters/pixel/character_pixel.gd:149: anim in ["aufstehen", HINSETZEN, "idle"]

## hofkater/idle
- Figur: Hofkater, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hofkater__idle.png (vergrößert 6-fach)
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Thronsaal
- Einsatz: Ruhebild im Raum

## hofkater/putzen
- Figur: Hofkater, Bewegung: Putzen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hofkater__putzen.png (vergrößert 5-fach)
- Tempo: 120 ms je Bild, zusammen 2640 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 0, 0, 1, 2, 3, 3, 3, 4, 4, 4, 4, 3, 3, 4, 4, 4, 5, 6]
- Räume: Thronsaal
- Einsatz: welt-2, im Hintergrund oder beim Warten: {gesten = ["putzen"], vor = "R2b", abstand = [15.0, 30.0]}

## hofkater/schwanz_zucken
- Figur: Hofkater, Bewegung: Schwanz zucken
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hofkater__schwanz_zucken.png (vergrößert 6-fach)
- Tempo: 120 ms je Bild, zusammen 1440 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 1, 2, 2, 2, 3, 3, 2, 1]
- Räume: Thronsaal
- Einsatz: welt-2, im Hintergrund oder beim Warten: {geste = "schwanz_zucken", vor = "R2b"}

## hofkater/talk
- Figur: Hofkater, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hofkater__talk.png (vergrößert 6-fach)
- Tempo: 150 ms je Bild, zusammen 2700 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 2, 3, 3, 3, 3, 3, 3]
- Räume: Thronsaal
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## hofkater/weggehen
- Figur: Hofkater, Bewegung: Weggehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hofkater__weggehen.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 800 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Thronsaal
- Einsatz: im Code skripte/objekte/cq_figur.gd:612: const ERSATZ_GAENGE := ["joggen", "kriechen", "laufen", "weggehen", "losrennen", "heureka"]

## ramses/zepter_tauschen
- Figur: Ramses, Bewegung: Zepter tauschen
- Zuletzt geändert, so soll es sein: Nachgebessert.
- Tafeln: tafeln/ramses__zepter_tauschen.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 4200 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0]
- Räume: Dachboden, Stadion, Thronsaal
- Einsatz: welt-2, Satz W2_THRO_RAM_0340 (mit): „Der Teller? Nimm ihn. Oder nicht. Nein, nimm ihn. Oder … ach, er ist schon weg. Gut. Dann ist das entschieden.“
- Einsatz: welt-2, im Hintergrund oder beim Warten: [ { gesten = ["unentschlossen", "zepter_tauschen", "zepter_wiegen", "kopftuch"]

## schildkroete/idle
- Figur: Schildkröte, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Nachgebessert.
- Tafeln: tafeln/schildkroete__idle.png (vergrößert 6-fach)
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Stadion
- Einsatz: Ruhebild im Raum

## sobek/idle
- Figur: Sobek, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet: kräftige dunkle Kontur, Schuppen auf dem Rücken, helle Lichtkante und ein heller Unterkiefer. Er blinzelt, nur der Schwanz bewegt sich im Wasser. Dauert jetzt 4,0 statt 2,0 Sekunden.
- Tafeln: tafeln/sobek__idle.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 3960 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 4, 5, 5, 4, 0, 0, 0, 0, 1, 2, 2, 1]
- Räume: Nil-Delta mit Fährsteg, Thronsaal
- Einsatz: Ruhebild im Raum

## sobek/kopf_heben
- Figur: Sobek, Bewegung: Kopf heben
- Zuletzt geändert, so soll es sein: Mit neu gezeichnet, damit Sobek beim Kopfheben genauso aussieht wie beim Warten und Reden. Dauert jetzt 3,9 statt 2,2 Sekunden.
- Tafeln: tafeln/sobek__kopf_heben.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 3900 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9, 9, 10, 10, 10, 10, 11, 11, 0]
- Räume: Nil-Delta mit Fährsteg, Thronsaal
- Einsatz: welt-2, Satz W2_NIL_NAR_0110 (mit): „Im Wasser neben dem Steg hebt ein Krokodil den Kopf, sieht Pixel und senkt ihn langsam wieder.“

## sobek/talk
- Figur: Sobek, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet: kräftige dunkle Kontur, Schuppen und heller Unterkiefer. Beim Reden geht das Maul jetzt deutlich auf. Dauert jetzt 2,0 statt 1,5 Sekunden.
- Tafeln: tafeln/sobek__talk.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 2040 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 1, 0, 4, 4, 0, 1, 3, 2, 1, 0, 0, 4, 1, 0]
- Räume: Nil-Delta mit Fährsteg, Thronsaal
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## sobek_land/talk
- Figur: Sobek an Land, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Das Maul geht weit auf, der Kopf hebt sich mit. Körper und Hut bleiben gleich. Dauert jetzt 2,0 statt 0,6 Sekunden.
- Tafeln: tafeln/sobek_land__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 1980 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 1, 3, 4, 3, 4, 5, 6, 1, 3, 0, 4, 2, 2, 4, 3]
- Räume: Nil-Delta mit Fährsteg, Thronsaal
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## strassenmusiker/lyra
- Figur: Straßenmusiker, Bewegung: Lyra spielen
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Er zupft die Saiten, singt mit zurückgelegtem Kopf und verbeugt sich am Ende. Dauert jetzt 5,6 statt 5,2 Sekunden.
- Tafeln: tafeln/strassenmusiker__lyra_1.png, tafeln/strassenmusiker__lyra_2.png, tafeln/strassenmusiker__lyra_3.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 5590 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 0]
- Räume: Agora
- Einsatz: welt-2, im Hintergrund oder beim Warten: {gesten = ["lyra", "lyra", "stimmen"], raum = "agora", abstand = [8.0, 15.0]}
