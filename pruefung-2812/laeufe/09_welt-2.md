# Lauf 09_welt-2

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## leonidas/dehnen
- Figur: Leonidas, Bewegung: Dehnen
- Tafeln: tafeln/leonidas__dehnen_1.png, tafeln/leonidas__dehnen_2.png (vergrößert 3-fach)
- Raumtafel: raum/leonidas__dehnen.jpg
- Tempo: 100 ms je Bild, zusammen 3200 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 6, 5, 6, 7, 7, 7, 6, 5, 6, 7, 7, 7, 6, 5, 4, 3, 2, 1, 0, 0]
- Räume: Stadion
- Einsatz: welt-2, im Hintergrund oder beim Warten: {gesten = ["dehnen", "pfeife_drehen"], raum = "stadion", abstand = [15.0, 30.0]}

## leonidas/idle
- Figur: Leonidas, Bewegung: Stehen
- Tafeln: tafeln/leonidas__idle.png (vergrößert 4-fach)
- Raumtafel: raum/leonidas__idle.jpg
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Stadion
- Einsatz: Ruhebild im Raum

## leonidas/pfeife_drehen
- Figur: Leonidas, Bewegung: Pfeife drehen
- Tafeln: tafeln/leonidas__pfeife_drehen_1.png, tafeln/leonidas__pfeife_drehen_2.png (vergrößert 3-fach)
- Raumtafel: raum/leonidas__pfeife_drehen.jpg
- Tempo: 120 ms je Bild, zusammen 3720 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 8, 10, 8, 8, 9, 8, 10, 8, 8, 8, 7, 6, 5, 4, 3, 2, 1, 0, 0]
- Räume: Stadion
- Einsatz: welt-2, Satz W2_DISK_LEO_0220 (mit): „ICH? DANN HÄTTE ICH ZWEIMAL GELOGEN! ICH LÜGE NUR EINMAL! AUS PRINZIP!“
- Einsatz: welt-2, Satz W2_STAD_LEO_0190 (mit): „ALLE! LAUF! SPRUNG! SPEER! DISKUS! UND DAS MIT DEN WORTEN! DA BRÜLLE ICH AM LAUTESTEN!“
- Einsatz: welt-2, Satz W2_STAD_LEO_0350 (mit): „WER LAUTER IST, GEWINNT! SO HABE ICH ES IMMER VERSTANDEN! BIS JETZT HAT NIEMAND WIDERSPROCHEN!“

## leonidas/rueckwaerts
- Figur: Leonidas, Bewegung: Rückwärts
- Tafeln: tafeln/leonidas__rueckwaerts.png (vergrößert 3-fach)
- Raumtafel: raum/leonidas__rueckwaerts.jpg
- Tempo: 100 ms je Bild, zusammen 800 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Stadion
- Einsatz: im Code skripte/welt_2.gd:2944: await leo.laufen_zu(ziel, 70.0, "rueckwaerts", true)

## leonidas/talk
- Figur: Leonidas, Bewegung: Reden
- Tafeln: tafeln/leonidas__talk.png (vergrößert 3-fach)
- Raumtafel: raum/leonidas__talk.jpg
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Stadion
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## leonidas/walk
- Figur: Leonidas, Bewegung: Gehen (Seite)
- Tafeln: tafeln/leonidas__walk.png (vergrößert 3-fach)
- Raumtafel: raum/leonidas__walk.jpg
- Tempo: 100 ms je Bild, zusammen 800 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Stadion
- Einsatz: Gehen zur Seite

## nebet/abschmecken
- Figur: Nebet, Bewegung: Abschmecken
- Tafeln: tafeln/nebet__abschmecken.png (vergrößert 3-fach)
- Raumtafel: raum/nebet__abschmecken.jpg
- Tempo: 120 ms je Bild, zusammen 3360 ms, einmal
- Abspielfolge der Zellen: [0, 0, 3, 4, 1, 5, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 6, 5, 1, 4, 3, 0, 0]
- Räume: Palastküche
- Einsatz: welt-2, Satz W2_KUCH_NEB_0150 (mit): „Jeder braucht Öl! Der Pharao braucht Öl, die Wedler brauchen Öl, und der Kater braucht Öl, wenn man ihn ansieht.“
- Einsatz: welt-2, Satz W2_KUCH_NEB_0240 (mit): „Ich habe hundert Rezepte, mir fehlt das hundertunderste. Frag doch deinen Kater. Katzen wissen, was schmeckt, das ist ihr ganzer Beruf.“
- Einsatz: welt-2, Satz W2_KUCH_NEB_0520 (mit): „Die Bäume tragen erst wieder in ein paar Jahren, und die Wedler wollen nicht warten. Wedler warten nie, Wedler wedeln.“

## nebet/probieren
- Figur: Nebet, Bewegung: Probieren
- Tafeln: tafeln/nebet__probieren.png (vergrößert 3-fach)
- Raumtafel: raum/nebet__probieren.jpg
- Tempo: 120 ms je Bild, zusammen 3120 ms, einmal
- Abspielfolge der Zellen: [0, 0, 3, 1, 4, 5, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 5, 4, 1, 3, 0, 0]
- Räume: Palastküche
- Einsatz: welt-2, Satz W2_KUCH_NEB_0280 (vor): „Nie alle?“
- Einsatz: welt-2, Satz W2_KUCH_NEB_0410 (vor): „Süß, scharf und knusprig. Und das Rezept ist von einer Katze! Das ist Fusion in Reinform. Der ganze Krug gehört dir.“

## nebet/ruehren
- Figur: Nebet, Bewegung: Rühren
- Tafeln: tafeln/nebet__ruehren.png (vergrößert 4-fach)
- Raumtafel: raum/nebet__ruehren.jpg
- Tempo: 130 ms je Bild, zusammen 1040 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 1, 1, 1, 2, 2]
- Räume: Palastküche
- Einsatz: welt-2, im Hintergrund oder beim Warten: {geste = "ruehren", raum = "palastkueche"}

## philosoph/bart_kratzen
- Figur: Philosoph, Bewegung: Bart kratzen
- Tafeln: tafeln/philosoph__bart_kratzen.png (vergrößert 3-fach)
- Raumtafel: raum/philosoph__bart_kratzen.jpg
- Tempo: 120 ms je Bild, zusammen 2760 ms, einmal
- Abspielfolge der Zellen: [0, 0, 3, 4, 5, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 6, 5, 4, 3, 0, 0]
- Räume: Agora
- Einsatz: welt-2, im Hintergrund oder beim Warten: [ { gesten = ["laterne_spaehen", "laterne_putzen", "bart_kratzen"]

## philosoph/laterne_putzen
- Figur: Philosoph, Bewegung: Laterne putzen
- Tafeln: tafeln/philosoph__laterne_putzen_1.png, tafeln/philosoph__laterne_putzen_2.png (vergrößert 3-fach)
- Raumtafel: raum/philosoph__laterne_putzen.jpg
- Tempo: 120 ms je Bild, zusammen 4560 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 10, 9, 10, 11, 10, 9, 10, 11, 10, 9, 10, 11, 10, 9, 10, 11, 10, 8, 7, 6, 5, 4, 3, 2, 1, 0]
- Räume: Agora
- Einsatz: welt-2, im Hintergrund oder beim Warten: [ { gesten = ["laterne_spaehen", "laterne_putzen", "bart_kratzen"]

## philosoph/laterne_spaehen
- Figur: Philosoph, Bewegung: Laterne spähen
- Tafeln: tafeln/philosoph__laterne_spaehen.png (vergrößert 3-fach)
- Raumtafel: raum/philosoph__laterne_spaehen.jpg
- Tempo: 120 ms je Bild, zusammen 2880 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 6, 4, 2, 0, 0]
- Räume: Agora
- Einsatz: welt-2, Satz W2_AGOR_MAX_0450 (mit): „Hallo? Alles okay da drin?“
- Einsatz: welt-2, im Hintergrund oder beim Warten: [ { gesten = ["laterne_spaehen", "laterne_putzen", "bart_kratzen"]
