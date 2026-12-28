# Lauf 07_welt-2

Zu prüfen (jede Animation einzeln, alle genannten Tafeln ansehen):

## waldemar/regelbuch
- Figur: Waldemar, Bewegung: Regelbuch
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,6 statt 3,1 Sekunden.
- Tafeln: tafeln/waldemar__regelbuch_1.png, tafeln/waldemar__regelbuch_2.png, tafeln/waldemar__regelbuch_3.png, tafeln/waldemar__regelbuch_4.png, tafeln/waldemar__regelbuch_5.png (vergrößert 3-fach)
- Raumtafel: raum/waldemar__regelbuch.jpg
- Tempo: 150 ms je Bild, zusammen 3600 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 4, 5, 6, 7, 8, 9, 10, 11, 4, 3, 2, 1]
- Räume: Troll-Brücke, Wohnzimmer, Zauberwald
- Einsatz: welt-1, Satz W1_BRUE_WAL_0220 (vor): „Regel eins: Niemand überquert die Brücke, bevor das Märchen abgelaufen ist. Regel zwei: siehe Regel eins. Regel drei: Lies das Schild.“
- Einsatz: welt-1, Satz W1_BRUE_WAL_0460 (vor): „… Ich prüfe.“
- Einsatz: welt-1, Satz W1_ABS_WAL_0030 (mit): „Paragraf neunzehn: Ein Gespräch endet, wenn alles gesagt ist. Es ist alles gesagt. Bitte weitergehen.“

## archimedes/kopf_kratzen
- Figur: Archimedes, Bewegung: Kopf kratzen
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,3 statt 1,8 Sekunden.
- Tafeln: tafeln/archimedes__kopf_kratzen_1.png, tafeln/archimedes__kopf_kratzen_2.png (vergrößert 3-fach)
- Raumtafel: raum/archimedes__kopf_kratzen.jpg
- Tempo: 130 ms je Bild, zusammen 2340 ms, einmal
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 7, 8, 5, 6, 7, 8, 9, 10, 11, 12, 13]
- Räume: Archimedes' Werkstatt, Dachboden, Grabhügel Syrakus, Stadion
- Einsatz: welt-2, Satz W2_KRON_ARC_0060 (vor): „Siehst du! Gleich! Die Waage sagt nichts! Die Waage ist nutzlos! Ich hab sie trotzdem lieb.“
- Einsatz: welt-2, Satz W2_HEBL_ARC_0100 (mit): „Ein Krug Öl! Gut! Schwer! Rutschig! Nicht kippen, sonst fliegt der Korb, und du bleibst sitzen!“
- Einsatz: welt-2, Satz W2_HEBL_ARC_0150 (mit): „Ein Brief mit Fettfleck. „Fein wie Staub.“ Dann wiegt er auch so viel. Der Fleck vielleicht ein Gramm.“

## archimedes_handtuch/heureka_posen
- Figur: archimedes_handtuch, Bewegung: heureka_posen
- Zuletzt geändert, so soll es sein: Archimedes hat ein Loch statt Auge → Augen und Zähne sind gefüllt, nichts flackert.
- Tafeln: tafeln/archimedes_handtuch__heureka_posen_1.png, tafeln/archimedes_handtuch__heureka_posen_2.png (vergrößert 3-fach)
- Raumtafel: raum/archimedes_handtuch__heureka_posen.jpg
- Tempo: 90 ms je Bild, zusammen 1350 ms, einmal
- Abspielfolge der Zellen: [10, 0, 1, 2, 3, 4, 5, 4, 5, 4, 6, 7, 8, 9, 10]
- Räume: Archimedes' Werkstatt, Dachboden, Grabhügel Syrakus, Stadion
- Einsatz: im Code skripte/welt_2.gd:1884: await arc.geste("heureka_posen")

## beamter_1/aufschrecken
- Figur: beamter_1, Bewegung: aufschrecken
- Zuletzt geändert, so soll es sein: Beamter 1 macht das Gegenteil vom Text → Er schläft vorher ein, schreckt zum Satz kurz hoch und schläft wieder ein. Der Staub wirbelt beim richtigen Satz.
- Tafeln: tafeln/beamter_1__aufschrecken.png (vergrößert 3-fach)
- Raumtafel: raum/beamter_1__aufschrecken.jpg
- Tempo: 120 ms je Bild, zusammen 1440 ms, einmal
- Abspielfolge der Zellen: [1, 1, 1, 4, 5, 8, 2, 2, 2, 2, 9, 0]
- Räume: Startbüro
- Einsatz: welt-2, Satz W2_BUER_BE1_0470 (vor): „Den gibt es nicht.“

## beamter_1/einnicken
- Figur: beamter_1, Bewegung: einnicken
- Zuletzt geändert, so soll es sein: Beamter 1 macht das Gegenteil vom Text → Er schläft vorher ein, schreckt zum Satz kurz hoch und schläft wieder ein. Der Staub wirbelt beim richtigen Satz.
- Tafeln: tafeln/beamter_1__einnicken.png (vergrößert 5-fach)
- Raumtafel: raum/beamter_1__einnicken.jpg
- Tempo: 140 ms je Bild, zusammen 980 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 0, 2, 2, 2]
- Räume: Startbüro
- Einsatz: im Code skripte/welt_2.gd:1530: if b is CQFigur and b.hat_animation("einnicken") and not CQFigur.gesten_aus():
- Einsatz: im Code skripte/welt_2.gd:1531: b.geste("einnicken", false, CQFigur.GESTE_HALTEN)

## beamter_1/kurz_wach
- Figur: beamter_1, Bewegung: kurz_wach
- Zuletzt geändert, so soll es sein: Beamter 1 macht das Gegenteil vom Text → Er schläft vorher ein, schreckt zum Satz kurz hoch und schläft wieder ein. Der Staub wirbelt beim richtigen Satz.
- Tafeln: tafeln/beamter_1__kurz_wach.png (vergrößert 3-fach)
- Raumtafel: raum/beamter_1__kurz_wach.jpg
- Tempo: 120 ms je Bild, zusammen 2160 ms, einmal
- Abspielfolge der Zellen: [1, 1, 4, 5, 6, 7, 8, 2, 2, 2, 2, 2, 2, 2, 9, 3, 3, 1]
- Räume: Startbüro
- Einsatz: welt-2, Satz W2_BUER_NAR_0420_2 (bleibt_mit): „Rollen fliegen, Staub steigt, Beamter 1 wacht kurz auf und schläft wieder ein.“

## beamter_2/haare_richten
- Figur: Beamter 2, Bewegung: Haare richten
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,6 statt 2,9 Sekunden.
- Tafeln: tafeln/beamter_2__haare_richten.png (vergrößert 3-fach)
- Raumtafel: raum/beamter_2__haare_richten.jpg
- Tempo: 120 ms je Bild, zusammen 3600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 2, 3, 4, 5, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 6, 5, 4, 3, 2, 0, 0]
- Räume: Startbüro
- Einsatz: welt-2, Satz W2_BUER_BE2_0300 (mit): „Nur, wenn ein neues Rundschreiben kommt. Dann machen wir, was drinsteht, sofort und egal, was.“
- Einsatz: welt-2, Satz W2_BUER_BE2_0560 (mit): „Ein Stift ohne Tintenfass. Er schreibt einfach so. Das ist … das ist nicht zulässig. Das ist wunderbar. Weg damit.“
- Einsatz: welt-2, im Hintergrund oder beim Warten: [ { gesten = ["stempel_anhauchen", "brille_putzen", "haare_richten"]

## beamter_2/reden_pose
- Figur: Beamter 2, Bewegung: Redegeste
- Zuletzt geändert, so soll es sein: Dauert jetzt 1,8 statt 1,0 Sekunden.
- Tafeln: tafeln/beamter_2__reden_pose.png (vergrößert 3-fach)
- Raumtafel: raum/beamter_2__reden_pose.jpg
- Tempo: 130 ms je Bild, zusammen 1820 ms, Schleife
- Abspielfolge der Zellen: [0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7]
- Räume: Startbüro
- Einsatz: welt-2, Satz W2_BUER_BE2_0260 (statt_talk): „Richtig. Und den Bürgerschein bekommst du nur mit Startpass. Das System funktioniert, seit vierhundert Jahren.“
- Einsatz: welt-2, Satz W2_BUER_BE2_0480 (statt_talk): „Den gibt es nicht! Aber wir müssen ihn verlangen! Wir müssen etwas verlangen, das es nicht gibt! Das ist … das ist das Ende!“
- Einsatz: welt-2, Satz W2_BUER_BE2_0730 (statt_talk): „Jemand mit Siegel. Oder jemand, der eins gefunden hat. Wir prüfen keine Siegel, wir verneigen uns vor ihnen.“

## cicero/raeuspern
- Figur: Cicero, Bewegung: Räuspern
- Zuletzt geändert, so soll es sein: Dauert jetzt 3,6 statt 2,6 Sekunden. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/cicero__raeuspern.png (vergrößert 3-fach)
- Raumtafel: raum/cicero__raeuspern.jpg
- Tempo: 120 ms je Bild, zusammen 3600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 0, 2, 3, 4, 5, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 6, 5, 4, 3, 2, 0, 0]
- Räume: Agora, Grabhügel Syrakus, Stadion
- Einsatz: welt-2, Satz W2_AGOR_CIC_0240 (vor): „Ich bin Marcus Tullius Cicero. Und bevor du fragst: Ja, ich halte eine Rede, nein, sie ist nicht zu Ende, und ja, du darfst zuhören.“
- Einsatz: welt-2, Satz W2_AGOR_CIC_0610 (mit): „Ich habe es ausgerechnet. Dreimal, mit einer Rede dazwischen. Jedes Mal kamen hundertsiebenunddreißig Jahre heraus. Und eine Erkältung.“
- Einsatz: welt-2, Satz W2_RING_CIC_0180 (mit): „Falsch! Daneben! Und dafür hörst du jetzt meine Rede über die Pflicht. Alle drei Teile.“

## cicero/reden_pose
- Figur: Cicero, Bewegung: Redegeste
- Zuletzt geändert, so soll es sein: Dauert jetzt 2,2 statt 1,1 Sekunden. Dazu kleine Farbkorrekturen aus der Gegenprüfung.
- Tafeln: tafeln/cicero__reden_pose.png (vergrößert 3-fach)
- Raumtafel: raum/cicero__reden_pose.jpg
- Tempo: 140 ms je Bild, zusammen 2240 ms, Schleife
- Abspielfolge der Zellen: [0, 0, 0, 0, 1, 2, 3, 4, 3, 4, 3, 4, 5, 6, 7, 7]
- Räume: Agora, Grabhügel Syrakus, Stadion
- Einsatz: welt-2, Satz W2_ABS_CIC_0190 (statt_talk): „Ich könnte dir noch drei Stunden über die Tugend erzählen. Aber dafür brauche ich Zuschauer, und du zählst nur halb.“
- Einsatz: welt-2, Satz W2_AGOR_CIC_0310 (statt_talk): „In Syrakus, auf dem Hügel vor der Stadt, zwischen Dornen und Brombeeren. Dort liegt es, das weiß ich. Ich finde es nur nicht.“
- Einsatz: welt-2, Satz W2_GRAB_CIC_0240 (statt_talk): „Ein Haufen! Seit Jahren suche ich das Grab eines Genies, und man zeigt mir einen Haufen. Alt ist der nicht. Nur schlecht gemacht.“

## faecherwedler/bauch
- Figur: Fächerwedler, Bewegung: Bauch
- Tafeln: tafeln/faecherwedler__bauch.png (vergrößert 3-fach)
- Raumtafel: raum/faecherwedler__bauch.jpg
- Tempo: 120 ms je Bild, zusammen 3600 ms, einmal
- Abspielfolge der Zellen: [0, 0, 3, 4, 5, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 6, 5, 4, 3, 0, 0]
- Räume: Stadion, Thronsaal
- Einsatz: welt-2, Satz W2_THRO_FAW_0160 (vor): „Wir wedeln für Lohn. Für Feigen würden wir besser wedeln, und für frische Feigen würden wir sogar gerade wedeln.“
- Einsatz: welt-2, im Hintergrund oder beim Warten: {gesten = ["arm_ausschuetteln", "bauch"], abstand = [20.0, 35.0]}
