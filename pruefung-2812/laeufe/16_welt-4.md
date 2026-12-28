# Lauf 16_welt-4

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## sitcom_mutter/lachen
- Figur: Sitcom-Mutter, Bewegung: Lachen
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,0 statt 2,3 Sekunden.
- Tafeln: tafeln/sitcom_mutter__lachen.png (vergrößert 3-fach)
- Raumtafel: raum/sitcom_mutter__lachen.jpg
- Tempo: 110 ms je Bild, zusammen 2970 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 3, 4, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 5, 4, 3, 3, 2, 1, 0, 0]
- Räume: Sitcom-Küche
- Einsatz: welt-4, Satz W4_SIT_SMU_0530 (mit): „Setzen Sie sich, Herr Chef! Fondue? Wein? Eine Gehaltserhöhung für meinen Mann?“

## sitcom_sohn/arme_verschraenken
- Figur: Sitcom-Sohn, Bewegung: Arme verschränken
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,6 statt 2,0 Sekunden.
- Tafeln: tafeln/sitcom_sohn__arme_verschraenken.png (vergrößert 4-fach)
- Raumtafel: raum/sitcom_sohn__arme_verschraenken.jpg
- Tempo: 120 ms je Bild, zusammen 3600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 4, 3, 2, 1, 0, 0]
- Räume: Sitcom-Küche
- Einsatz: welt-4, Satz W4_SIT_SOH_0440 (mit): „Fondue. Seit 112 Folgen. Ich träume von Pizza. Mein Vertrag verbietet Pizza.“
- Einsatz: welt-4, im Hintergrund oder beim Warten: [ { gesten = ["arme_verschraenken", "schulterzucken"]

## sitcom_sohn/schulterzucken
- Figur: Sitcom-Sohn, Bewegung: Schulterzucken
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,2 statt 1,8 Sekunden.
- Tafeln: tafeln/sitcom_sohn__schulterzucken.png (vergrößert 3-fach)
- Raumtafel: raum/sitcom_sohn__schulterzucken.jpg
- Tempo: 120 ms je Bild, zusammen 2160 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 3, 2, 1, 0, 0]
- Räume: Sitcom-Küche
- Einsatz: welt-4, Satz W4_SIT_SOH_0560 (mit): „Papa, du klingst wie in Folge 87.“
- Einsatz: welt-4, im Hintergrund oder beim Warten: [ { gesten = ["arme_verschraenken", "schulterzucken"]

## sitcom_sohn/zeigen
- Figur: Sitcom-Sohn, Bewegung: Zeigen
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,2 statt 1,9 Sekunden.
- Tafeln: tafeln/sitcom_sohn__zeigen.png (vergrößert 3-fach)
- Raumtafel: raum/sitcom_sohn__zeigen.jpg
- Tempo: 110 ms je Bild, zusammen 2200 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 6, 6, 6, 6, 6, 6, 6, 5, 4, 3, 2, 1, 0]
- Räume: Sitcom-Küche
- Einsatz: welt-4, Satz W4_SIT_SOH_0040 (mit): „Hey, wer ist der Typ in der Küche?“

## super_siegfried/salutieren
- Figur: Super-Siegfried, Bewegung: Salutieren
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,2 statt 1,8 Sekunden.
- Tafeln: tafeln/super_siegfried__salutieren.png (vergrößert 3-fach)
- Raumtafel: raum/super_siegfried__salutieren.jpg
- Tempo: 120 ms je Bild, zusammen 2160 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 3, 2, 1, 0, 0]
- Räume: Fondue-Fabrik, Kapitolis, Werbespot-Set
- Einsatz: welt-4, Satz W4_FABR_SIE_0320 (mit): „Käsemann. Gefällt mir. Klingt nach Mittagsschlaf.“

## wonder_wilma/joggen
- Figur: wonder_wilma, Bewegung: joggen
- Zuletzt geändert, so soll es sein: Wilmas Lasso verschwindet und wechselt die Farbe → Sie holt das Seil ein, beim Joggen ist es durchgehend gelb.
- Tafeln: tafeln/wonder_wilma__joggen.png (vergrößert 3-fach)
- Tempo: 80 ms je Bild, zusammen 1760 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1]
- Räume: Fondue-Fabrik, Kapitolis, Werbespot-Set
- Einsatz: im Code skripte/welt_2.gd:767: "joggen"
- Einsatz: im Code skripte/welt_2.gd:793: "joggen"
- Einsatz: im Code skripte/welt_2.gd:1698: await _figur_laeuft("Hermes", Vector2(-40, ziel.y), ziel, 125.0, "joggen")

## wonder_wilma/seil_schwingen
- Figur: Wonder-Wilma, Bewegung: Seil schwingen
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,8 statt 1,4 Sekunden.
- Tafeln: tafeln/wonder_wilma__seil_schwingen.png (vergrößert 3-fach)
- Raumtafel: raum/wonder_wilma__seil_schwingen.jpg
- Tempo: 115 ms je Bild, zusammen 1840 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 0, 0]
- Räume: Fondue-Fabrik, Kapitolis, Werbespot-Set
- Einsatz: welt-4, Satz W4_KAPI_WIL_0110 (mit): „Jungs. Der Junge ist kein Held. Aber er ist der Einzige, der heute gekommen ist. Also ist er unser Anführer.“
- Einsatz: welt-4, im Hintergrund oder beim Warten: {gesten = ["seil_schwingen"], raum = "kapitolis", abstand = [20.0, 40.0]}

## wonder_wilma/seil_werfen
- Figur: wonder_wilma, Bewegung: seil_werfen
- Zuletzt geändert, so soll es sein: Wilmas Lasso verschwindet und wechselt die Farbe → Sie holt das Seil ein, beim Joggen ist es durchgehend gelb.
- Tafeln: tafeln/wonder_wilma__seil_werfen_1.png, tafeln/wonder_wilma__seil_werfen_2.png, tafeln/wonder_wilma__seil_werfen_3.png, tafeln/wonder_wilma__seil_werfen_4.png (vergrößert 2-fach)
- Tempo: 80 ms je Bild, zusammen 3120 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 0]
- Räume: Fondue-Fabrik, Kapitolis, Werbespot-Set
- Einsatz: welt-4, Satz W4_KAPI_WIL_0410 (vor): „Zu spät.“

## wonder_wilma/zeigen
- Figur: Wonder-Wilma, Bewegung: Zeigen
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,1 statt 1,7 Sekunden.
- Tafeln: tafeln/wonder_wilma__zeigen.png (vergrößert 3-fach)
- Raumtafel: raum/wonder_wilma__zeigen.jpg
- Tempo: 150 ms je Bild, zusammen 2100 ms, einmal
- Abspielfolge der Zellen: [0, 0, 2, 3, 4, 5, 1, 1, 5, 4, 3, 2, 0, 0]
- Räume: Fondue-Fabrik, Kapitolis, Werbespot-Set
- Einsatz: welt-4, Satz W4_FABR_WIL_0300 (mit): „Ein Unfall! Ein Laken! Eine Katze! Und ein Name steht schon über dir!“

## zappmann/arme_ausbreiten
- Figur: Zappmann, Bewegung: Arme ausbreiten
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,6 statt 1,3 Sekunden.
- Tafeln: tafeln/zappmann__arme_ausbreiten.png (vergrößert 3-fach)
- Raumtafel: raum/zappmann__arme_ausbreiten.jpg
- Tempo: 150 ms je Bild, zusammen 1650 ms, einmal
- Abspielfolge der Zellen: [2, 2, 2, 3, 4, 5, 6, 1, 1, 0, 0]
- Räume: Zappmanns Studio
- Einsatz: welt-4, Satz W4_STUD_ZAP_0050 (mit): „Hör mir zu. Du wärst die Show. Alle schauen dir zu. Du musst nie wieder etwas tun.“
- Einsatz: welt-4, im Hintergrund oder beim Warten: {gesten = ["arme_ausbreiten", "publikum"], raum = "zappmanns_studio", abstand = [20.0, 40.0]}

## zappmann/fernbedienung
- Figur: Zappmann, Bewegung: Fernbedienung reichen
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,6 statt 1,8 Sekunden.
- Tafeln: tafeln/zappmann__fernbedienung.png (vergrößert 3-fach)
- Raumtafel: raum/zappmann__fernbedienung.jpg
- Tempo: 130 ms je Bild, zusammen 2600 ms, einmal
- Abspielfolge der Zellen: [1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
- Räume: Zappmanns Studio
- Einsatz: welt-4, Satz W4_STUD_ZAP_0390 (mit): „Hier. Die Goldene. Vor ein paar Wochen ist sie mir aufs Sofa gefallen.“

## zappmann/gesicht_haende
- Figur: zappmann, Bewegung: gesicht_haende
- Zuletzt geändert, so soll es sein: Zappmann springt beim Zusammensinken → Neu: Zwischenbilder, in denen er sich vorbeugt. Die Hüfte bleibt auf dem Sofa.
- Tafeln: tafeln/zappmann__gesicht_haende_1.png, tafeln/zappmann__gesicht_haende_2.png, tafeln/zappmann__gesicht_haende_3.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 2070 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14, 14, 14, 14, 14, 14, 14, 14]
- Räume: Zappmanns Studio
- Einsatz: welt-4, Satz W4_STUD_NAR_0280 (mit): „Stille. Das Applaus-Schild erlischt. Zappmann sitzt auf dem Sofa und sagt nichts.“
- Einsatz: welt-4, Satz W4_STUD_NAR_0360 (mit): „Alle Sender laufen gleichzeitig: Gerd verkauft, die Lachkonserve lacht, der Löwe brüllt, die Zombies tanzen, WRRUMM. Die Quote fällt auf null. Zappmann senkt die Arme und“

## zappmann/monitorwand
- Figur: Zappmann, Bewegung: Monitorwand
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,6 statt 1,3 Sekunden.
- Tafeln: tafeln/zappmann__monitorwand.png (vergrößert 3-fach)
- Raumtafel: raum/zappmann__monitorwand.jpg
- Tempo: 150 ms je Bild, zusammen 1650 ms, einmal
- Abspielfolge der Zellen: [0, 0, 2, 3, 1, 1, 1, 3, 2, 0, 0]
- Räume: Zappmanns Studio
- Einsatz: welt-4, Satz W4_STUD_ZAP_0210 (mit): „Du hast meine Show angehalten. Das hat seit 1988 keiner gewagt. Weil ich der Einzige bin, der das darf.“
