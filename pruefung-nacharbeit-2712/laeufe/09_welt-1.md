# Lauf 09_welt-1

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## gollo/ring_werfen
- Figur: Gollo, Bewegung: Ring werfen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 3,6 statt 1,3 Sekunden.
- Tafeln: tafeln/gollo__ring_werfen_1.png, tafeln/gollo__ring_werfen_2.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 3630 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 2, 3, 4, 5, 6, 7, 8, 8, 8, 9, 9, 10, 10, 9, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 0]
- Räume: Taverne „Zum tänzelnden Pony-Express“
- Einsatz: welt-1, Satz W1_TAV_GOL_1210 (mit): „Niemand hat eine Dose Thunfisch! Das kann man nicht wissen! Das ist Betrug!“

## gollo/ringschachtel
- Figur: Gollo, Bewegung: Ringschachtel
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Schuhe und Mantel wie im Stand. Dauert jetzt 3,4 statt 1,6 Sekunden.
- Tafeln: tafeln/gollo__ringschachtel_1.png, tafeln/gollo__ringschachtel_2.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 3380 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
- Räume: Taverne „Zum tänzelnden Pony-Express“
- Einsatz: welt-1, im Hintergrund oder beim Warten: {geste = "ringschachtel", raum = "taverne", vor = "R1c"}

## gollo/walk
- Figur: Gollo, Bewegung: Gehen (Seite)
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Die Schritte sind langsamer.
- Tafeln: tafeln/gollo__walk.png (vergrößert 3-fach)
- Tempo: 80 ms je Bild, zusammen 720 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8]
- Räume: Taverne „Zum tänzelnden Pony-Express“
- Einsatz: Gehen zur Seite

## grimmzahn/idle
- Figur: Grimmzahn, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/grimmzahn__idle.png (vergrößert 3-fach)
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Dunkler Turm, Keller, Goblin-Bergwerk, Smaugis Abstellkammern
- Einsatz: Ruhebild im Raum

## grimmzahn/protest
- Figur: Grimmzahn, Bewegung: Protest
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 3,4 statt 2,2 Sekunden.
- Tafeln: tafeln/grimmzahn__protest.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 3380 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 1, 2, 2, 2, 2, 1, 0, 1, 2, 2, 2, 2, 1, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3]
- Räume: Dunkler Turm, Keller, Goblin-Bergwerk, Smaugis Abstellkammern
- Einsatz: welt-1, im Hintergrund oder beim Warten: {geste = "protest", raum = "bergwerk", vor = "R10"}

## grimmzahn/talk
- Figur: Grimmzahn, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/grimmzahn__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Dunkler Turm, Keller, Goblin-Bergwerk, Smaugis Abstellkammern
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## grimmzahn/talk_geste
- Figur: Grimmzahn, Bewegung: Talk Geste
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/grimmzahn__talk_geste.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2310 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 3, 2, 2, 4, 4, 4]
- Räume: Dunkler Turm, Keller, Goblin-Bergwerk, Smaugis Abstellkammern
- Einsatz: welt-1, Satz W1_BERG_GRI_0010 (mit): „STREIK! Keiner kommt durch! Nicht mal du, Langer!“
- Einsatz: welt-1, Satz W1_BERG_GRI_0320 (mit): „Bessere Fackeln! Unsere leuchten wie nasse Kerzen! Weißt du, wie oft ich im Dunkeln den Daumen getroffen habe?“
- Einsatz: welt-1, Satz W1_BERG_GRI_0380 (mit): „Gar nicht. Oder du gibst uns Licht und unterschreibst. Oder du machst mir ein besseres Angebot. Ich bin Gewerkschafter, keine Mauer.“

## grimmzahn/walk
- Figur: Grimmzahn, Bewegung: Gehen (Seite)
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/grimmzahn__walk_1.png, tafeln/grimmzahn__walk_2.png (vergrößert 3-fach)
- Tempo: 50 ms je Bild, zusammen 600 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Räume: Dunkler Turm, Keller, Goblin-Bergwerk, Smaugis Abstellkammern
- Einsatz: Gehen zur Seite

## huhn/plustern
- Figur: Huhn, Bewegung: Plustern
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/huhn__plustern.png (vergrößert 5-fach)
- Tempo: 110 ms je Bild, zusammen 2750 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 4, 4, 5, 4, 5, 4, 5, 4, 4, 4, 4, 4, 3, 2, 1]
- Räume: Taverne „Zum tänzelnden Pony-Express“
- Einsatz: welt-1, Satz W1_TAV_PIX_1470 (vor): „Sie heißt Berta. Sie legt, seit sie denken kann, und sie denkt nicht viel.“
- Einsatz: welt-1, im Hintergrund oder beim Warten: {gesten = ["plustern"], abstand = [20.0, 40.0]}

## huhn/springen
- Figur: Huhn, Bewegung: Springen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/huhn__springen.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 990 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
- Räume: Taverne „Zum tänzelnden Pony-Express“
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:1113: if pix.hat_animation("springen"):
- Einsatz: im Code game/rooms/dachboden/room_dachboden.gd:1114: await pix.geste("springen")
- Einsatz: im Code skripte/welt_3.gd:923: if not E.cutscene_skipped and p is CQFigur and p.hat_animation("springen"):

## huhn/talk
- Figur: Huhn, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 2,2 statt 0,6 Sekunden.
- Tafeln: tafeln/huhn__talk.png (vergrößert 5-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Taverne „Zum tänzelnden Pony-Express“
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## humbert/gehen_leer
- Figur: Humbert, Bewegung: Gehen leer
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/humbert__gehen_leer_1.png, tafeln/humbert__gehen_leer_2.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 720 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Smaugis Abstellkammern, Taverne „Zum tänzelnden Pony-Express“
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:357: kopie.frame = hum.sheet_bild("gehen_leer", 0)
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:371: kopie.frame = hum.sheet_bild("gehen_leer", int(k * 6.0) % 8)
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:398: await hum.laufen_zu(TUER_STAND, 60.0, "gehen_leer")

## humbert/keller
- Figur: Humbert, Bewegung: Keller
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/humbert__keller.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 1100 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 3, 4, 4, 5, 5]
- Räume: Smaugis Abstellkammern, Taverne „Zum tänzelnden Pony-Express“
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:289: var letztes: int = C.Humbert.sheet_bild("keller", 5)
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:307: ap.play("keller", -1, -1.0, true)
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:314: await hum.geste("keller", true, CQFigur.GESTE_HALTEN)

## humbert/talk
- Figur: Humbert, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/humbert__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Smaugis Abstellkammern, Taverne „Zum tänzelnden Pony-Express“
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## humbert/tuer_griff
- Figur: Humbert, Bewegung: Tür griff
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/humbert__tuer_griff.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 600 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 2, 2]
- Räume: Smaugis Abstellkammern, Taverne „Zum tänzelnden Pony-Express“
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:392: or not hum.hat_animation("tuer_griff")
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:402: await hum.geste("tuer_griff", true, CQFigur.GESTE_HALTEN)
- Einsatz: im Code game/rooms/taverne/room_taverne.gd:424: if not hum.hat_animation("tuer_griff"):
