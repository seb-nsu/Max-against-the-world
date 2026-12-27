# Lauf 19_welt-3

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## klon/werfen
- Figur: Klon, Bewegung: Werfen
- Zuletzt geändert, so soll es sein: Neu gezeichnet: Er wirft jetzt mit dem ganzen Körper. Er holt aus, macht einen Schritt nach vorn und wirft mit gestrecktem Arm. Zum steifen Klon passt, dass der Kaffee dabei gerade bleibt und er danach dasteht, als wäre nichts gewesen. Dauert jetzt 3,4 statt 2,5 Sekunden.
- Tafeln: tafeln/klon__werfen_1.png, tafeln/klon__werfen_2.png, tafeln/klon__werfen_3.png, tafeln/klon__werfen_4.png, tafeln/klon__werfen_5.png, tafeln/klon__werfen_6.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 3410 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 10, 11, 11, 12, 13, 14, 14, 15, 15, 15, 16, 16, 17, 18, 19, 20, 21, 0, 0]
- Räume: Büroturm, 50. Stock
- Einsatz: welt-3, Satz W3_TURM_KLO_0070 (vor): „Zu Ihrem Schutz.“

## morphaeus/kekse_halten
- Figur: Morphäus, Bewegung: Kekse halten
- Zuletzt geändert, so soll es sein: Er hält Max die Tüte hin.
- Tafeln: tafeln/morphaeus__kekse_halten.png (vergrößert 4-fach)
- Tempo: 300 ms je Bild, zusammen 300 ms, Schleife
- Abspielfolge der Zellen: [0]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: im Code skripte/welt_3.gd:1389: await m.geste("kekse_reichen", true, "kekse_halten")

## morphaeus/kekse_reden
- Figur: Morphäus, Bewegung: Kekse reden
- Zuletzt geändert, so soll es sein: Beim Reden bleibt die Hand mit der Tüte ausgestreckt.
- Tafeln: tafeln/morphaeus__kekse_reden.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: im Code skripte/welt_3.gd:1386: if not m is CQFigur or not m.is_inside_tree() or not m.hat_animation("kekse_reden"):
- Einsatz: im Code skripte/welt_3.gd:1390: m.talk_animation = "kekse_reden"

## morphaeus/kekse_reichen
- Figur: Morphäus, Bewegung: Kekse reichen
- Zuletzt geändert, so soll es sein: Er holt die Tüte zum Satz „Nimm die hier“ hervor und hält sie Max hin.
- Tafeln: tafeln/morphaeus__kekse_reichen.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 900 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 2, 3, 4, 5, 6, 7]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: im Code skripte/welt_3.gd:1389: await m.geste("kekse_reichen", true, "kekse_halten")

## morphaeus/kekse_weg
- Figur: Morphäus, Bewegung: Kekse weg
- Zuletzt geändert, so soll es sein: Erst nach dem Satz geht die Hand zurück.
- Tafeln: tafeln/morphaeus__kekse_weg.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 770 ms, einmal
- Abspielfolge der Zellen: [4, 4, 4, 3, 2, 1, 0]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: im Code skripte/welt_3.gd:1394: m.geste("kekse_weg", false)

## morphaeus/talk
- Figur: Morphäus, Bewegung: Reden
- Zuletzt geändert, so soll es sein: Der ganze Kiefer mit Bart bewegt sich jetzt mit, der Mund geht deutlich weiter auf.
- Tafeln: tafeln/morphaeus__talk.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## morphaeus/walk
- Figur: Morphäus, Bewegung: Gehen (Seite)
- Zuletzt geändert, so soll es sein: Neu gezeichnet: feste Schuhe, die in jedem Bild gleich aussehen, und die Jacke liegt sauber über der Hose. Der Gang hat jetzt 12 Bilder.
- Tafeln: tafeln/morphaeus__walk_1.png, tafeln/morphaeus__walk_2.png (vergrößert 3-fach)
- Tempo: 100 ms je Bild, zusammen 1200 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
- Räume: Apothekengasse mit Pastillenautomat, Unterstadt, Straße
- Einsatz: Gehen zur Seite

## mutti/beleidigt
- Figur: M.U.T.T.I., Bewegung: Beleidigt
- Zuletzt geändert, so soll es sein: Neu gezeichnet.
- Tafeln: tafeln/mutti__beleidigt.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 2400 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0]
- Räume: Kern von M.U.T.T.I., Testkammer 1, Testkammer 2, Testkammer 3
- Einsatz: welt-3, im Hintergrund oder beim Warten: {gesten = ["beleidigt"], raum = "kern", vor = "R10", abstand = [20.0, 40.0]}

## mutti/herunterfahren
- Figur: M.U.T.T.I., Bewegung: Herunterfahren
- Zuletzt geändert, so soll es sein: Sie sinkt ohne Rücksprung ab.
- Tafeln: tafeln/mutti__herunterfahren_1.png, tafeln/mutti__herunterfahren_2.png (vergrößert 3-fach)
- Tempo: 150 ms je Bild, zusammen 1050 ms, einmal
- Abspielfolge der Zellen: [0, 0, 1, 1, 1, 2, 2]
- Räume: Kern von M.U.T.T.I., Testkammer 1, Testkammer 2, Testkammer 3
- Einsatz: welt-3, Satz W3_KERN_NAR_0210 (bleibt): „Das Auge wird dunkel. Die Antennen sinken. Die Maschine sinkt mit einem langen Dampfseufzer.“

## mutti/talk
- Figur: M.U.T.T.I., Bewegung: Reden
- Zuletzt geändert, so soll es sein: Mutti hat jetzt einen sichtbaren Mund: Die Schüssel über dem Schneebesen klappt beim Reden auf und zu, dahinter glüht es. Dauert jetzt 2,2 statt 0,6 Sekunden.
- Tafeln: tafeln/mutti__talk_1.png, tafeln/mutti__talk_2.png, tafeln/mutti__talk_3.png (vergrößert 3-fach)
- Tempo: 110 ms je Bild, zusammen 2200 ms, Schleife
- Abspielfolge der Zellen: [2, 1, 0, 4, 5, 5, 4, 3, 1, 2, 2, 0, 4, 3, 5, 4, 0, 1, 2, 1]
- Räume: Kern von M.U.T.T.I., Testkammer 1, Testkammer 2, Testkammer 3
- Einsatz: Reden bei jedem Satz ohne eigene Geste

## orakel_oma/sparschwein
- Figur: Orakel-Oma, Bewegung: Sparschwein
- Zuletzt geändert, so soll es sein: Sie zeigt jetzt auf das Sparschwein, das im Regal steht. Das Blech behält sie in der anderen Hand.
- Tafeln: tafeln/orakel_oma__sparschwein.png (vergrößert 3-fach)
- Tempo: 120 ms je Bild, zusammen 2520 ms, einmal
- Abspielfolge der Zellen: [0, 0, 3, 3, 4, 4, 5, 5, 1, 1, 2, 2, 2, 2, 2, 1, 1, 6, 6, 0, 0]
- Räume: Küche der Orakel-Oma
- Einsatz: im Code skripte/welt_3.gd:2256: if CQFigur.gesten_aus() or not mx is CQFigur or not mx.hat_animation("sparschwein"):
- Einsatz: im Code skripte/welt_3.gd:2266: mx.geste("sparschwein", false, CQFigur.GESTE_HALTEN)
- Einsatz: im Code skripte/welt_3.gd:2269: await Spiel.get_tree().create_timer(mx.bild_zeit("sparschwein", 3) - fall).timeout
