# Lauf 13_welt-1

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## xxl_ziege/talk
- Figur: XXL-Ziege, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 2,2 statt 0,6 Sekunden.
- Tafeln: tafeln/xxl_ziege__talk_1.png, tafeln/xxl_ziege__talk_2.png, tafeln/xxl_ziege__talk_3.png, tafeln/xxl_ziege__talk_4.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Dorfplatz Unterbrösel, Troll-Brücke
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## xxl_ziege/walk
- Figur: XXL-Ziege, Bewegung: Gehen (Seite)
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Die Schritte sind schneller.
- Tafeln: tafeln/xxl_ziege__walk_1.png, tafeln/xxl_ziege__walk_2.png, tafeln/xxl_ziege__walk_3.png, tafeln/xxl_ziege__walk_4.png (vergrößert 2-fach)
- Tempo: 95 ms je Bild, zusammen 1140 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Räume: Dorfplatz Unterbrösel, Troll-Brücke
- Einsatz: Gehen zur Seite

## zauberbesen/talk
- Figur: Zauberbesen, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 2,2 statt 0,6 Sekunden.
- Tafeln: tafeln/zauberbesen__talk.png (vergrößert 5-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Abstellkammer 1, Dunkler Turm, Keller, Smaugis Abstellkammern
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## zauberbesen/walk
- Figur: Zauberbesen, Bewegung: Gehen (Seite)
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/zauberbesen__walk.png (vergrößert 6-fach)
- Tempo: 200 ms je Bild, zusammen 800 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Abstellkammer 1, Dunkler Turm, Keller, Smaugis Abstellkammern
- Einsatz: Gehen zur Seite

## zeldina/idle
- Figur: Zeldina, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/zeldina__idle.png (vergrößert 4-fach)
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Einsatz: Ruhebild im Raum

## zeldina/kiste_schwert
- Figur: Zeldina, Bewegung: Kiste Schwert
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/zeldina__kiste_schwert_1.png, tafeln/zeldina__kiste_schwert_2.png, tafeln/zeldina__kiste_schwert_3.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 3300 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 9, 10, 10, 10, 11, 11, 11, 11, 9, 8, 7, 6, 5, 4, 4, 3, 2, 1, 0]
- Einsatz: welt-1, im Hintergrund oder beim Warten: {gesten = ["kiste_schwert"], raum = "luftschloss", abstand = [20.0, 40.0]}

## zeldina/reden_pose
- Figur: Zeldina, Bewegung: Redegeste
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 2,4 statt 0,9 Sekunden.
- Tafeln: tafeln/zeldina__reden_pose.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 2400 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 4, 3, 5, 4, 3, 4, 5, 4, 3, 6, 7, 0, 0]
- Einsatz: welt-1, Satz W1_ABS_ZEL_0010 (statt_talk): „Wir haben alles besprochen. Ich muss packen. Eine Prinzessin zieht nicht einfach um. Sie zieht mit Stil um.“
- Einsatz: welt-1, Satz W1_BERG_ZEL_0410 (statt_talk): „Ich. Der Turm wird demnächst neu vergeben. Ich hätte gern jemanden, der sich über alles beschwert. Das hält die Mieter wach.“
- Einsatz: welt-1, Satz W1_LUFT_ZEL_0190 (statt_talk): „Ein Kater! Komm her. Nein? Gut. Katzen, die nicht kommen, sind die ehrlichen.“

## zeldina/stab_fangen
- Figur: Zeldina, Bewegung: Stab fangen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/zeldina__stab_fangen_1.png, tafeln/zeldina__stab_fangen_2.png, tafeln/zeldina__stab_fangen_3.png (vergrößert 3-fach)
- Tempo: 70 ms je Bild, zusammen 2030 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 17, 17, 17, 17, 17, 17, 17, 17, 17, 17]
- Einsatz: im Code game/rooms/thronsaal/room_thronsaal.gd:132: if not (z is CQFigur and z.hat_animation("stab_fangen")) or not ResourceLoader.exists(STAB):
- Einsatz: im Code game/rooms/thronsaal/room_thronsaal.gd:149: z.geste("stab_fangen", false)
- Einsatz: im Code game/rooms/thronsaal/room_thronsaal.gd:168: and ap.current_animation == "stab_fangen"

## zeldina/talk
- Figur: Zeldina, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/zeldina__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Einsatz: Reden bei jedem Satz ohne eigene Geste
