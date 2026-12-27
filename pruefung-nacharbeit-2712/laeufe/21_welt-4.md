# Lauf 21_welt-4

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## dr_werbepause/ausrutschen
- Figur: Dr. Werbepause, Bewegung: Ausrutschen
- Zuletzt geändert, so soll es sein: Die Bananenschale liegt vorher da. Er tritt genau zum Satz darauf und fällt.
- Tafeln: tafeln/dr_werbepause__ausrutschen_1.png, tafeln/dr_werbepause__ausrutschen_2.png, tafeln/dr_werbepause__ausrutschen_3.png, tafeln/dr_werbepause__ausrutschen_4.png, tafeln/dr_werbepause__ausrutschen_5.png, tafeln/dr_werbepause__ausrutschen_6.png, tafeln/dr_werbepause__ausrutschen_7.png, tafeln/dr_werbepause__ausrutschen_8.png (vergrößert 2-fach)
- Tempo: 100 ms je Bild, zusammen 2900 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_NAR_0160 (teil, 0, 0): „Die gelbe Schale liegt.“
- Einsatz: welt-4, Satz W4_WERB_NAR_0160_2 (teil_mit, 1, 29): „Werbepause tritt drauf, rutscht quer durchs Set, durch die Kulisse, zurück durch die Kulisse.“

## dr_werbepause/gestank_flucht
- Figur: Dr. Werbepause, Bewegung: Gestank Flucht
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Er hält sich nur noch die Nase zu und wedelt die grünen Schwaden weg. Der halbe Schritt am Ende ist weg. Das Rennen kommt danach als eigene Bewegung bis aus dem Bild, und zwar jetzt vorwärts statt rückwärts. Dauert jetzt 3,8 statt 1,0 Sekunden.
- Tafeln: tafeln/dr_werbepause__gestank_flucht_1.png, tafeln/dr_werbepause__gestank_flucht_2.png, tafeln/dr_werbepause__gestank_flucht_3.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 3840 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 7, 8, 9, 10, 11, 12, 13, 14, 15, 7, 6, 5, 4, 3, 0]
- Räume: Werbespot-Set
- Einsatz: welt-4, Satz W4_WERB_NAR_0200 (vor): „PFFFT. Grüne Schwaden.“

## empfangsdame/kaugummi
- Figur: Empfangsdame, Bewegung: Kaugummi
- Zuletzt geändert, so soll es sein: Neu gezeichnet: rosa Kaugummi mit klarer Hand. Dauert jetzt 4,3 statt 3,4 Sekunden.
- Tafeln: tafeln/empfangsdame__kaugummi_1.png, tafeln/empfangsdame__kaugummi_2.png (vergrößert 3-fach)
- Tempo: 140 ms je Bild, zusammen 4340 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 0, 0]
- Räume: Empfang
- Einsatz: im Code skripte/welt_2.gd:36: "kaugummi": "W2_FAHR_MAX_0250",
- Einsatz: im Code skripte/welt_2.gd:67: "kaugummi": ["nie_alle", "klebt", "sonne"],
- Einsatz: im Code skripte/welt_2.gd:71: "kaugummi":

## empfangsdame/talk
- Figur: Empfangsdame, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Der Mund sitzt jetzt an der richtigen Stelle im Gesicht.
- Tafeln: tafeln/empfangsdame__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Empfang
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## erzaehler/idle
- Figur: Erzähler, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/erzaehler__idle.png (vergrößert 5-fach)
- Tempo: 272 ms je Bild, zusammen 1088 ms, Schleife
- Abspielfolge der Zellen: [1, 2, 3, 0]
- Räume: Savanne
- Einsatz: Ruhebild im Raum

## erzaehler/stand_ohne_heft
- Figur: Erzähler, Bewegung: Stand ohne heft
- Zuletzt geändert, so soll es sein: Neu: Nach dem Diebstahl steht er ohne Blätter da.
- Tafeln: tafeln/erzaehler__stand_ohne_heft.png (vergrößert 5-fach)
- Tempo: 272 ms je Bild, zusammen 1088 ms, Schleife
- Abspielfolge der Zellen: [1, 2, 3, 0]
- Räume: Savanne
- Einsatz: im Code skripte/welt_4.gd:2251: if e is CQFigur and e.hat_animation("stand_ohne_heft"):
- Einsatz: im Code skripte/welt_4.gd:2252: e.idle_animation = "idle" if da else "stand_ohne_heft"

## erzaehler/talk
- Figur: Erzähler, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/erzaehler__talk.png (vergrößert 4-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Savanne
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## erzaehler/talk_ohne_heft
- Figur: Erzähler, Bewegung: Talk ohne heft
- Zuletzt geändert, so soll es sein: Neu: Er redet ohne die gestohlenen Blätter weiter.
- Tafeln: tafeln/erzaehler__talk_ohne_heft.png (vergrößert 4-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Savanne
- Einsatz: im Code skripte/welt_4.gd:2253: e.talk_animation = "talk" if da else "talk_ohne_heft"

## fabrikarbeiter/erschrocken
- Figur: Fabrikarbeiter, Bewegung: Erschrocken
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/fabrikarbeiter__erschrocken.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 3330 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 4, 4, 3, 4, 3, 4, 3, 4, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 3, 2, 1, 0]
- Räume: Fondue-Fabrik
- Einsatz: im Code skripte/objekte/cq_w4_szenen.gd:259: if bob is CQFigur and bob.is_inside_tree() and bob.hat_animation("erschrocken"):
- Einsatz: im Code skripte/objekte/cq_w4_szenen.gd:260: bob.geste("erschrocken", false)
