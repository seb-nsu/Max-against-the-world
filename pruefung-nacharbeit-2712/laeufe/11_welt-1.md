# Lauf 11_welt-1

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## schmied/haemmern
- Figur: Schmied, Bewegung: Hämmern
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/schmied__haemmern_1.png, tafeln/schmied__haemmern_2.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 1400 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 6, 7, 8, 8, 9, 0, 0]
- Räume: Schmiede
- Einsatz: im Code game/rooms/schmiede/room_schmiede.gd:56: if HAEMMERN_AN and ap and ap.has_animation("haemmern") and not Spiel.testmodus:
- Einsatz: im Code game/rooms/schmiede/room_schmiede.gd:57: C.Schmied.idle_animation = "haemmern"
- Einsatz: im Code game/rooms/schmiede/room_schmiede.gd:67: if not ap or ap.current_animation != "haemmern":

## schmied/idle
- Figur: Schmied, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/schmied__idle.png (vergrößert 4-fach)
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Schmiede
- Einsatz: Ruhebild im Raum

## schmied/reden_pose
- Figur: Schmied, Bewegung: Redegeste
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/schmied__reden_pose_1.png, tafeln/schmied__reden_pose_2.png (vergrößert 3-fach)
- Tempo: 150 ms je Bild, zusammen 1350 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 4, 5, 6, 7]
- Räume: Schmiede
- Einsatz: welt-1, Satz W1_ABS_SCH_0150 (statt_talk): „Ich hab dir alles erzählt. Jetzt schmiede ich. Die Ziege meckert. So ist die Arbeitsteilung.“
- Einsatz: welt-1, Satz W1_SCHM_SCH_0280 (statt_talk): „Du willst sie? Nimm sie! Nimm sie mit! Ich schmiede dir ein Denkmal! Aus Blech, aber ein Denkmal!“
- Einsatz: welt-1, Satz W1_SCHM_SCH_0760 (statt_talk): „Hab ich versucht. Sie war schneller wieder da als ich. Seitdem nenne ich sie Kollegin.“

## schmied/schweiss_abwischen
- Figur: Schmied, Bewegung: Schweiss abwischen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 1,3 statt 1,0 Sekunden.
- Tafeln: tafeln/schmied__schweiss_abwischen.png (vergrößert 3-fach)
- Tempo: 145 ms je Bild, zusammen 1305 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 0]
- Räume: Schmiede
- Einsatz: welt-1, Satz W1_SCHM_SCH_0220 (mit): „Seit die Ziege hier wohnt, frisst sie jede Klinge. Pfannen frisst sie nicht. Also Pfannen. Das ist Marktwirtschaft.“
- Einsatz: welt-1, Satz W1_SCHM_SCH_0710 (mit): „Kundschaft! Pfannen, Töpfe, Kellen. Schwerter hab ich keine mehr. Frag die Ziege.“
- Einsatz: welt-1, im Hintergrund oder beim Warten: {gesten = ["schweiss_abwischen"], raum = "schmiede", abstand = [15.0, 30.0]}

## schmied/talk
- Figur: Schmied, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/schmied__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Schmiede
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## schmied/walk
- Figur: Schmied, Bewegung: Gehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/schmied__walk.png (vergrößert 3-fach)
- Tempo: 45 ms je Bild, zusammen 360 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Schmiede
- Einsatz: Gehen zur Seite

## schmiede_ziege/gehen
- Figur: Schmiede-Ziege, Bewegung: Gehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Die Schritte sind schneller.
- Tafeln: tafeln/schmiede_ziege__gehen.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 720 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Dorfplatz Unterbrösel, Schmiede, Troll-Brücke
- Einsatz: Gehen zur Seite

## schmiede_ziege/talk
- Figur: Schmiede-Ziege, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Nachgebessert. Dauert jetzt 2,2 statt 0,6 Sekunden.
- Tafeln: tafeln/schmiede_ziege__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Dorfplatz Unterbrösel, Schmiede, Troll-Brücke
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## schwan/talk
- Figur: Schwan, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Nachgebessert. Dauert jetzt 2,2 statt 0,6 Sekunden. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/schwan__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Wasserschloss
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## smaugi/kram_hergeben
- Figur: Smaugi, Bewegung: Kram hergeben
- Zuletzt geändert, so soll es sein: Die Teekanne wird hervorgeholt und erscheint nicht mehr aus dem Nichts. Diese Bewegung kommt nur noch bei der Teekanne, nicht mehr bei Schwertern, Fackeln und Leuchter. Dauert jetzt 3,1 statt 2,9 Sekunden.
- Tafeln: tafeln/smaugi__kram_hergeben_1.png, tafeln/smaugi__kram_hergeben_2.png, tafeln/smaugi__kram_hergeben_3.png, tafeln/smaugi__kram_hergeben_4.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 3120 ms, einmal
- Abspielfolge der Zellen: [6, 6, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 2, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 4]
- Räume: Smaugis Abstellkammern
- Einsatz: welt-1, Satz W1_SMAU_SMA_0510 (vor): „Macht dich das glücklich?“

## stabmacher/idle
- Figur: Stabmacher, Bewegung: Stehen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/stabmacher__idle.png (vergrößert 4-fach)
- Tempo: 320 ms je Bild, zusammen 1280 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3]
- Räume: Zauberstab-Laden
- Einsatz: Ruhebild im Raum

## stabmacher/mustern
- Figur: Stabmacher, Bewegung: Mustern
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/stabmacher__mustern_1.png, tafeln/stabmacher__mustern_2.png (vergrößert 3-fach)
- Tempo: 140 ms je Bild, zusammen 3500 ms, Schleife
- Abspielfolge der Zellen: [10, 9, 8, 7, 0, 0, 3, 4, 5, 6, 1, 1, 6, 5, 4, 3, 0, 0, 7, 8, 9, 10, 2, 2, 2]
- Räume: Zauberstab-Laden
- Einsatz: welt-1, Satz W1_STAB_STA_0710 (vor): „Ein Kunde! Oder ein Verirrter? Bei mir ist das oft dasselbe.“
- Einsatz: welt-1, Satz W1_ABS_STA_0110 (mit): „Der Kunde wählt den Stab nicht. Und das Gespräch wählt den Kunden nicht. Wir sind fertig.“
- Einsatz: welt-1, Satz W1_STAB_STA_0220 (mit): „Der Stab wählt den Zauberer. Nicht umgekehrt. Ich habe noch drei.“

## stabmacher/talk
- Figur: Stabmacher, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/stabmacher__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Zauberstab-Laden
- Einsatz: Reden bei jedem Satz ohne eigene Geste
