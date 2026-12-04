# Haltungsvorlagen Welt 4 (PC-Liste Zeile 21)

Strichfiguren in der Seitenansicht (Blick nach rechts, naher Arm und naher Fuß dunkel, ferner hell), je zehn
Bilder gleichmäßig aus dem Clip; die Zahl unter jedem Bild ist die Bildnummer im Clip. Sie dienen beim Bestellen
der Welt-4-Posenbögen als Haltungsvorlage (wie in Welt 3, `docs/lessons-learned.md`): Haltung und Gewicht aus der
Vorlage, Aussehen aus dem Konzeptblatt. Das Aussehen bleibt gemalt.

Erzeugt am 4.12.2026 im Prio-1-Thread. Rohdaten (BVH, Werbepauses FBX) auf dem PC unter
`E:\Claude\Spiele-Basis\assets\max\quelle\3d\welt4\haltungen\`, Bibliotheks-Clips unter den Clips vom 3.12.; Zeichnen mit
`tools/grafik_w3/t2m_bvh_strich.py` (BVH und FBX). Kosten: zehn Swift-Clips zu 3 Credits und Werbepauses
Ausrutscher als Prime-Clip zu 10 Credits, zusammen 40 Credits aus der Freigabe `meshy-welt4-finale`. Die Dateien
`bib_*` stammen aus den Bibliotheks-Clips vom 3.12. (schon bezahlt).

| Posenbogen | Pose | Vorlage |
| --- | --- | --- |
| W4-P06 Gerd Glück | (1) spricht ins Mikrofon, anderer Arm weit | `gerd_mikro` |
| W4-P06 Gerd Glück | (2) greift das Rad und dreht es | `gerd_rad` (Arm nach vorn, der Schwung selbst ist schwach) |
| W4-P07 Gerd Glück 2 | (1) winkt, (3) zeigt mit dem Daumen auf sich | `gerd_winken`, `bib_wave_one_hand`, `bib_big_wave_hello` |
| W4-P07 Gerd Glück 2 | (4) präsentiert, verbeugt sich leicht | `bib_formal_bow` (Bilder 15 bis 18 für „leicht“) |
| W4-P09 Sitcom-Vater | (2) springt erschrocken hoch, (3) Arme hoch | `vater_schreck`, `bib_victory_cheer` |
| W4-P10 Sitcom-Vater 2 | (1) platzt herein, Arme weit | `bib_jazz_hands` |
| W4-P10 Sitcom-Vater 2 | (2) schaut verwirrt, (3) setzt sich auf die Kiste | `vater_kiste`, `bib_look_around_dumbfounded` |
| W4-P11 Sitcom-Mutter | (1) Hände in den Hüften, (2) Hand ausgeschlagen | `bib_talk_with_left_hand_on_hip`, `bib_stand_talking_angry` |
| W4-P12 Sitcom-Sohn | (1) zeigt nach vorn, (3) zuckt mit den Schultern | `sohn_zeigen`, `bib_shrug` |
| W4-P16 FBI-Agent | (1) Gerät mit gestrecktem Arm, (4) Sonnenbrille aufsetzen | `fbi_zeigen` |
| W4-P17 Super-Siegfried | Muskeln zeigen | `bib_show_both_arm_muscles` |
| W4-P19 Wonder-Wilma | (1) Seil über dem Kopf, (2) Lasso-Wurf, (3) zeigt hoch | `wilma_seil` |
| W4-P20 Dr. Werbepause | (1) spricht mit erhobener Hand | `bib_talk_with_left_hand_raised` |
| W4-P21 Dr. Werbepause 2 | (1) Beine schießen nach vorn, (2) liegt auf dem Rücken | `werbepause_ausrutschen` (Bilder 18 bis 22 und ab 30) |
| W4-P25 Zappmann | (1) Arme weit wie ein Showmaster, (3) Hand erhoben | `bib_jazz_hands`, `bib_talk_with_left_hand_raised`, `bib_motivational_cheer` |
| W4-P26 Zappmann 2 | (2) halb aufstehen, (3) Gesicht in den Händen | `zapp_sofa` |
| W4-P27 Zappmann 3 | (1) Fernbedienung übergeben, (2) langsam aufstehen | `zapp_uebergabe` |
| (Kommissar, Sitcom-Mutter) | Finger-Wackeln „nein“ | `bib_finger_wag_no` |

Grenze der Seitenansicht: Gesten, die quer zur Kamera laufen (Winken, Schulterzucken), sieht man von der Seite
kaum. Dort gilt die Posenbeschreibung im Prompt, die Vorlage zeigt nur Standbein und Rumpf.
