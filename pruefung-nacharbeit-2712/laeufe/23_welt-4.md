# Lauf 23_welt-4

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## hyaene/lachen_umfallen
- Figur: Hyäne, Bewegung: Lachen umfallen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hyaene__lachen_umfallen.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 990 ms, einmal
- Abspielfolge der Zellen: [0, 1, 1, 2, 3, 2, 3, 4, 5, 6, 7]
- Räume: Savanne
- Einsatz: im Code skripte/welt_4.gd:2347: or not (h is CQFigur and h.is_inside_tree() and h.hat_animation("lachen_umfallen"))
- Einsatz: im Code skripte/welt_4.gd:2374: h.geste("lachen_umfallen", false)
- Einsatz: im Code skripte/welt_4.gd:2375: await baum.create_timer(h.bild_zeit("lachen_umfallen", HYAENE_AUF_RUECKEN)).timeout

## hyaene/talk
- Figur: Hyäne, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/hyaene__talk.png (vergrößert 4-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Savanne
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## hyaene/walk
- Figur: Hyäne, Bewegung: Gehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Die Schritte sind schneller.
- Tafeln: tafeln/hyaene__walk_1.png, tafeln/hyaene__walk_2.png (vergrößert 3-fach)
- Tempo: 70 ms je Bild, zusammen 1050 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
- Räume: Savanne
- Einsatz: Gehen zur Seite

## junger_zappmann/puppenspiel
- Figur: Junger Zappmann, Bewegung: Puppenspiel
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/junger_zappmann__puppenspiel.png (vergrößert 4-fach)
- Tempo: 160 ms je Bild, zusammen 2880 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 2, 2, 2, 2, 2, 2]
- Räume: Zappmanns Studio
- Einsatz: welt-4, im Hintergrund oder beim Warten: {geste = "puppenspiel", raum = "zappmanns_studio"}

## kommissar/abfuehren
- Figur: Kommissar, Bewegung: Abführen
- Zuletzt geändert, so soll es sein: Der helle Streifen unter dem Kinn ist weg, dort ist jetzt Bart.
- Tafeln: tafeln/kommissar__abfuehren_1.png, tafeln/kommissar__abfuehren_2.png, tafeln/kommissar__abfuehren_3.png (vergrößert 3-fach)
- Tempo: 85 ms je Bild, zusammen 1275 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
- Räume: Savanne, Sitcom-Küche
- Einsatz: welt-4, Satz W4_VERH_HYA_0400 (mit): „Es war so eine schöne Krone. Und so ein schlechter Witz. Fondue! HAHA.“

## kommissar/notieren
- Figur: Kommissar, Bewegung: Notieren
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Er hält das Notizbuch vor sich, und der Stift schreibt auf der Seite. Die Zeilen werden mehr. Dauert jetzt 4,5 statt 2,1 Sekunden.
- Tafeln: tafeln/kommissar__notieren.png (vergrößert 3-fach)
- Tempo: 130 ms je Bild, zusammen 4550 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 4, 5, 6, 7, 8, 9, 10, 11, 4, 5, 6, 7, 8, 9, 10, 11, 4, 3, 2, 1, 0, 0]
- Räume: Savanne, Sitcom-Küche
- Einsatz: welt-4, Satz W4_VERH_KOM_0020 (mit): „Gepard: lag angeblich am Wasserloch. Geier: angeblich live im Werbeblock.“
- Einsatz: welt-4, im Hintergrund oder beim Warten: {gesten = ["notieren", "umsehen"], abstand = [20.0, 40.0]}

## loewe/augen_rollen
- Figur: Löwe, Bewegung: Augen rollen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 2,2 statt 1,1 Sekunden.
- Tafeln: tafeln/loewe__augen_rollen.png (vergrößert 3-fach)
- Tempo: 140 ms je Bild, zusammen 2240 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 0, 0]
- Räume: Savanne
- Einsatz: welt-4, Satz W4_SAV_LOE_0130 (mit): „GROAR. Grrr.“
- Einsatz: welt-4, im Hintergrund oder beim Warten: [ { gesten = ["schnauben", "augen_rollen"]

## loewe/krone_aufsetzen
- Figur: Löwe, Bewegung: Krone aufsetzen
- Zuletzt geändert, so soll es sein: Die Krone sitzt beim Loslassen schon da, wo sie bleibt. Dauert jetzt 2,7 statt 2,4 Sekunden.
- Tafeln: tafeln/loewe__krone_aufsetzen_1.png, tafeln/loewe__krone_aufsetzen_2.png, tafeln/loewe__krone_aufsetzen_3.png, tafeln/loewe__krone_aufsetzen_4.png, tafeln/loewe__krone_aufsetzen_5.png, tafeln/loewe__krone_aufsetzen_6.png (vergrößert 3-fach)
- Tempo: 60 ms je Bild, zusammen 2700 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 13, 14, 14, 15, 16, 17, 18, 19, 20, 21, 21, 21, 21, 21, 21]
- Räume: Savanne
- Einsatz: im Code skripte/welt_4.gd:2481: await l.geste("krone_aufsetzen", true, CQFigur.GESTE_HALTEN)

## loewe/krone_drehen
- Figur: Löwe, Bewegung: Krone drehen
- Zuletzt geändert, so soll es sein: Genommen ist jetzt „Krone wenden“, wie du vorgeschlagen hast, ohne die goldene Krone. Die Pfoten bewegen sich beim Umdrehen mit. Dauert jetzt 1,4 statt 1,0 Sekunden.
- Tafeln: tafeln/loewe__krone_drehen_1.png, tafeln/loewe__krone_drehen_2.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 1440 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7]
- Räume: Savanne
- Einsatz: im Code skripte/welt_4.gd:2447: await l.geste("krone_drehen", true, CQFigur.GESTE_HALTEN)
