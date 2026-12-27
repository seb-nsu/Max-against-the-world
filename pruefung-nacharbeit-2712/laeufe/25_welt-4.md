# Lauf 25_welt-4

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## sitcom_vater/dose_umklammern
- Figur: Sitcom-Vater, Bewegung: Dose umklammern
- Zuletzt geändert, so soll es sein: Neue Nase und neuer Mund auch hier, sonst unverändert.
- Tafeln: tafeln/sitcom_vater__dose_umklammern.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 6, 7, 0]
- Räume: Sitcom-Küche, Spukhaus, Keller
- Einsatz: welt-4, Satz W4_SIT_VAT_0070 (mit): „In meiner Küche gibt es keine Tasten. Nur Kekse. Und die gehören mir.“

## sitcom_vater/talk_leer
- Figur: Sitcom-Vater, Bewegung: Talk leer
- Zuletzt geändert, so soll es sein: Er hat jetzt eine deutliche Nase und einen klaren Mund. Beides ist in allen seinen Bewegungen gleich, auch beim Springen, Gehen und auf der Kiste.
- Tafeln: tafeln/sitcom_vater__talk_leer.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Sitcom-Küche, Spukhaus, Keller
- Einsatz: im Code skripte/welt_4.gd:1054: v.talk_animation = "talk_leer" if leer else "talk"

## sitcom_vater_kiste/talk
- Figur: Sitcom-Vater auf der Kiste, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Neue Nase und klarer Mund auch auf der Kiste.
- Tafeln: tafeln/sitcom_vater_kiste__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Sitcom-Küche, Spukhaus, Keller
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## troedel_experte/schaetzen
- Figur: Trödel-Experte, Bewegung: Schätzen
- Zuletzt geändert, so soll es sein: Neu gezeichnet mit klaren Konturen: Er beugt sich vor und schaut durch die Lupe.
- Tafeln: tafeln/troedel_experte__schaetzen_1.png, tafeln/troedel_experte__schaetzen_2.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 3240 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
- Räume: Glücksrad-Studio
- Einsatz: welt-4, im Hintergrund oder beim Warten: {geste = "schaetzen", raum = "gluecksrad"}

## wettkandidat/buntstift
- Figur: Wettkandidat, Bewegung: Buntstift raten
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Er kaut am Buntstift, überlegt und streckt ihn dann triumphierend hoch.
- Tafeln: tafeln/wettkandidat__buntstift_1.png, tafeln/wettkandidat__buntstift_2.png, tafeln/wettkandidat__buntstift_3.png (vergrößert 3-fach)
- Tempo: 150 ms je Bild, zusammen 4200 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 0]
- Räume: Zappmanns Studio
- Einsatz: im Skript nicht zugeordnet

## wonder_wilma/joggen
- Figur: Wonder-Wilma, Bewegung: Joggen
- Zuletzt geändert, so soll es sein: Das Seil ist durchgehend gelb. Dauert jetzt 1,8 statt 1,6 Sekunden.
- Tafeln: tafeln/wonder_wilma__joggen.png (vergrößert 3-fach)
- Tempo: 80 ms je Bild, zusammen 1760 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1]
- Räume: Fondue-Fabrik, Kapitolis, Werbespot-Set
- Einsatz: im Code skripte/welt_2.gd:767: "joggen"
- Einsatz: im Code skripte/welt_2.gd:793: "joggen"
- Einsatz: im Code skripte/welt_2.gd:1623: await _figur_laeuft("Hermes", Vector2(-40, ziel.y), ziel, 125.0, "joggen")

## wonder_wilma/seil_werfen
- Figur: Wonder-Wilma, Bewegung: Seil werfen
- Zuletzt geändert, so soll es sein: Neu: Sie holt das Seil nach dem Wurf wieder ein. Dauert jetzt 3,1 statt 2,4 Sekunden.
- Tafeln: tafeln/wonder_wilma__seil_werfen_1.png, tafeln/wonder_wilma__seil_werfen_2.png, tafeln/wonder_wilma__seil_werfen_3.png, tafeln/wonder_wilma__seil_werfen_4.png (vergrößert 2-fach)
- Tempo: 80 ms je Bild, zusammen 3120 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 0]
- Räume: Fondue-Fabrik, Kapitolis, Werbespot-Set
- Einsatz: welt-4, Satz W4_KAPI_WIL_0410 (vor): „Zu spät.“

## zappmann/gesicht_haende
- Figur: Zappmann, Bewegung: Gesicht Hände
- Zuletzt geändert, so soll es sein: Neu: Zwischenbilder, in denen er sich vorbeugt. Die Hüfte bleibt auf dem Sofa.
- Tafeln: tafeln/zappmann__gesicht_haende_1.png, tafeln/zappmann__gesicht_haende_2.png, tafeln/zappmann__gesicht_haende_3.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 2070 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14, 14, 14, 14, 14, 14, 14, 14]
- Räume: Zappmanns Studio
- Einsatz: welt-4, Satz W4_STUD_NAR_0280 (vor): „Stille. Das Applaus-Schild erlischt. Zappmann sitzt auf dem Sofa und sagt nichts.“
- Einsatz: welt-4, Satz W4_STUD_NAR_0360 (vor): „Alle Sender laufen gleichzeitig: Gerd verkauft, die Lachkonserve lacht, der Löwe brüllt, die Zombies tanzen, WRRUMM. Die Quote fällt auf null. Zappmann senkt die Arme und“

## zappmann/sitzen_reden
- Figur: Zappmann, Bewegung: Sitzen reden
- Zuletzt geändert, so soll es sein: Mund sauber neu gesetzt, ohne Farbreste daneben.
- Tafeln: tafeln/zappmann__sitzen_reden_1.png, tafeln/zappmann__sitzen_reden_2.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Zappmanns Studio
- Einsatz: im Code skripte/welt_4.gd:972: c.talk_animation = "sitzen_reden" if c.hat_animation("sitzen_reden") else "sitzen"
- Einsatz: im Code skripte/welt_4.gd:972: c.talk_animation = "sitzen_reden" if c.hat_animation("sitzen_reden") else "sitzen"

## zappmann/starren_steht
- Figur: Zappmann, Bewegung: Starren steht
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/zappmann__starren_steht.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 8600 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 5, 5, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 5, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
- Räume: Zappmanns Studio
- Einsatz: im Code skripte/welt_4.gd:3482: if an and z is CQFigur and z.hat_animation("starren_steht"):
- Einsatz: im Code skripte/welt_4.gd:3483: z.geste_halten("starren_steht", 30.0, false)
