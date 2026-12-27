# Lauf 03_max

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## max/pastille
- Figur: Max, Bewegung: Pastille
- Zuletzt geändert, so soll es sein: Neu gezeichnet im Strich des Stands. Der Arm wechselt nicht mehr.
- Tafeln: tafeln/max__pastille_1.png, tafeln/max__pastille_2.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 1870 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0]
- Einsatz: welt-3, Satz W3_APO_MAX_0570 (vor): „Das war … voll gemütlich. Ich wär fast liegen geblieben. Die nicht.“

## max/portalgeraet
- Figur: Max, Bewegung: Portalgerät
- Zuletzt geändert, so soll es sein: Neu gezeichnet im Strich des Stands.
- Tafeln: tafeln/max__portalgeraet_1.png, tafeln/max__portalgeraet_2.png, tafeln/max__portalgeraet_3.png, tafeln/max__portalgeraet_4.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 2000 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 0]
- Einsatz: welt-3, Satz W3_KAM1_NAR_0090 (vor): „Max drückt ab. Ein schimmerndes rundes Loch öffnet sich in der Wand.“

## max/sparschwein
- Figur: Max, Bewegung: Sparschwein
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__sparschwein.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 3900 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 3, 3, 3, 3, 3, 4, 5, 5, 6, 7, 8, 7, 6, 7, 8, 7, 6, 7, 8, 7, 6, 6, 5, 5, 7, 8, 7, 6, 7, 8, 7, 6, 5, 5]
- Einsatz: im Code skripte/welt_3.gd:2256: if CQFigur.gesten_aus() or not mx is CQFigur or not mx.hat_animation("sparschwein"):
- Einsatz: im Code skripte/welt_3.gd:2266: mx.geste("sparschwein", false, CQFigur.GESTE_HALTEN)
- Einsatz: im Code skripte/welt_3.gd:2269: await Spiel.get_tree().create_timer(mx.bild_zeit("sparschwein", 3) - fall).timeout

## max/sparschwein_faellt
- Figur: Max, Bewegung: Sparschwein fällt
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__sparschwein_faellt.png (vergrößert 3-fach)
- Tempo: 70 ms je Bild, zusammen 1330 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 7, 8, 9]
- Einsatz: im Code skripte/welt_3.gd:2233: mx.geste("sparschwein_faellt", false)
- Einsatz: im Code skripte/welt_3.gd:2234: await Spiel.get_tree().create_timer(mx.bild_zeit("sparschwein_faellt", 5)).timeout

## max/speer
- Figur: Max, Bewegung: Speer werfen
- Zuletzt geändert, so soll es sein: Neu gezeichnet. Dauert jetzt 2,6 statt 2,2 Sekunden.
- Tafeln: tafeln/max__speer_1.png, tafeln/max__speer_2.png, tafeln/max__speer_3.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 2600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8, 8, 8, 9, 10, 10, 10, 10, 10, 11, 12, 13, 0, 0]
- Einsatz: welt-2, Satz W2_FINA_NAR_0040 (vor): „Max wirft. Der Speer steigt, der Wind trägt ihn.“
- Einsatz: welt-2, Satz W2_FINA_NAR_0070 (vor): „Max wirft. Der Wind dreht, dreht wieder, der Speer spießt Leonidas' Teller auf und verschwindet im Kampfrichterzelt.“

## max/talk_hand
- Figur: Max, Bewegung: Reden mit Handbewegung
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/max__talk_hand.png (vergrößert 4-fach)
- Tempo: 130 ms je Bild, zusammen 1950 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 0, 2, 2, 3, 3, 4, 4, 4, 5, 5, 4]
- Einsatz: einsatz, Satz P0_WOHN_MAX_0002 (statt_talk): „Ich bin Max, und ich bin gerade zu Besuch bei Opa. Opa ist Erfinder.“
- Einsatz: einsatz, Satz P0_WOHN_MAX_0010 (statt_talk): „Ein Balken. Ich hab das Handy schon ans Fenster gehalten, über den Kopf und unters Kissen. Ein einziger Balken.“
- Einsatz: einsatz, Satz P0_WOHN_MAX_0040 (statt_talk): „Kann die Wissenschaft nicht runterkommen? Ich hab gerade die perfekte Liegeposition gefunden.“

## max/teig_gesicht
- Figur: Max, Bewegung: Teig Gesicht
- Zuletzt geändert, so soll es sein: Der Teig bleibt bis zum Ende des Satzes im Gesicht. Dauert jetzt 3,1 statt 2,7 Sekunden.
- Tafeln: tafeln/max__teig_gesicht_1.png, tafeln/max__teig_gesicht_2.png, tafeln/max__teig_gesicht_3.png (vergrößert 3-fach)
- Tempo: 90 ms je Bild, zusammen 3150 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
- Einsatz: finale, Satz FI_RAET_NAR_0350 (bleibt_mit): „Max drückt Stopp. Die Ofentür fliegt auf, ein Schwall brauner Teig klatscht Max ins Gesicht.“

## max/teig_weg
- Figur: Max, Bewegung: Teig weg
- Zuletzt geändert, so soll es sein: Neu: Der Teig rutscht sichtbar herunter.
- Tafeln: tafeln/max__teig_weg.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 1500 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 2, 3, 4, 5, 6, 7, 7, 7, 8, 8, 9]
- Einsatz: finale, Satz FI_RAET_MAX_0360 (vor): „Schokolade. Das ist Schokolade. Warum ist der Weltuntergang aus Schokolade.“

## max/treppe_ab_walk
- Figur: Max, Bewegung: Treppe hinuntergehen
- Zuletzt geändert, so soll es sein: Beine neu: Sie kommen jetzt aus dem Seitengang, die Hose behält ihre Form.
- Tafeln: tafeln/max__treppe_ab_walk_1.png, tafeln/max__treppe_ab_walk_2.png (vergrößert 3-fach)
- Tempo: 95 ms je Bild, zusammen 1520 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
- Einsatz: im Code skripte/objekte/cq_raum.gd:224: if runter and _hat_animation(c, "treppe_ab_walk"):

## max/treppe_walk
- Figur: Max, Bewegung: Treppe gehen
- Zuletzt geändert, so soll es sein: Beine neu: Sie kommen jetzt aus dem Seitengang, die Hose behält ihre Form.
- Tafeln: tafeln/max__treppe_walk_1.png, tafeln/max__treppe_walk_2.png (vergrößert 3-fach)
- Tempo: 95 ms je Bild, zusammen 1520 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
- Einsatz: im Code skripte/objekte/cq_raum.gd:226: elif _hat_animation(c, "treppe_walk"):
