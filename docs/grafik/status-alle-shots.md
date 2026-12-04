# Status aller Shot-IDs (Posen, Bewegungen, Effekte, lebendige Hintergründe)

Angelegt am 15. November 2026, Zweig-Angaben am 17. November auf main nachgeführt (beide Zweige seit 16. November gemergt; Review 17.11., WF-09). Quelle der IDs: die Tabellenzeilen in docs/grafik/fertige-prompts/welt-1.md, welt-2.md, 02-prolog-und-finale.md und 00-weltenuebergreifend.md auf origin/main, genau 233 IDs (W1-P-IDs gibt es nicht). Bilder liegen in `E:\Claude\Spiele-Basis\assets\max\quelle` (Pfade relativ dazu, verworfene Fassungen nicht gezählt), gebaute Bewegungen in `assets\runde2\bewegungen\<name>`.

## Zusammenfassung

Stand 2. Dezember 2026 (Review 21.11., WF-13): Zahlen je Abschnitt aus den Tabellenzeilen gezählt mit `python3 tools/shot_status.py` (die CI prüft, dass der Block aktuell ist). Die Spalte „im Spiel“ wird weiter je Runde von Hand nachgeführt; die Prio-1-Pakete AP-01 bis AP-14 tragen dort ihre IDs mit PR-Nummer ein. Die Welt-3-Zeilen „auf Zweig“ vom 21.11. sind seit PR #46 in main. Welt 4 führt ihre Liste im Welt-4-Thread (PR #48).

<!-- zusammenfassung -->
| Abschnitt | im Spiel | abgedeckt durch andere Grafik | fertig, nicht im Spiel | bewusst zurückgestellt | offen | gesamt |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Prolog und Finale (PF) | 57 | 4 | 0 | 0 | 6 | 67 |
| Welt 1 (W1) | 94 | 0 | 0 | 0 | 0 | 94 |
| Welt 2 (W2) | 101 | 0 | 0 | 0 | 1 | 102 |
| weltenübergreifend (WU) | 32 | 0 | 0 | 0 | 0 | 32 |
| Welt 3 (W3) | 131 | 3 | 0 | 0 | 0 | 134 |
| Welt 4 (W4) | 88 | 2 | 0 | 1 | 47 | 138 |
| **gesamt** | **503** | **9** | **0** | **1** | **54** | **567** |
<!-- /zusammenfassung -->

## Alle IDs

| ID | Titel | Art | Quelle (Bogen/Bild) | Bewegung gebaut | im Spiel | offen: Grund, wer erledigt |
| --- | --- | --- | --- | --- | --- | --- |
| PF-B01 | Pixel: Aufwachen vom Thunfisch | Bewegung | nacht/PF-B01_kater_aufwachen_thunfisch.png (+1 weitere) | pixel_aufwachen | eingebaut, in main (PR #30) |  |
| PF-B02 | Opa: Erklären | Bewegung | nacht/PF-B02_opa_erklaeren.png | opa_erklaeren | eingebaut, in main (PR #30) |  |
| PF-B03 | Opa: Panik | Bewegung | nacht/PF-B03_opa_panik.png | opa_panik | eingebaut, in main (PR #30) |  |
| PF-B04 | Oma: Treppe steigen | Bewegung | Spiel-Sprite oma (gehen) + Lukenkante | oma: walk beim Hochsteigen | eingebaut (PR #55) | Oma steigt aus der offenen Luke, die Vorderkante verdeckt sie unten (finale.gd `_oma_durch_luke`, 04.12.); alter Streifen auf E: passte nicht zum Spiel-Sprite |
| PF-B05 | Mutter: Liste lesen | Bewegung | quellen_031220/finale/PF-B05_mutter_liste.png | mutter: liste_lesen | eingebaut (PR #55) | zu FI_WOHN_MUT_0270 („liest vor“), gesten_finale.gd |
| PF-B06 | Zeldina: Zauberstab einsetzen | Bewegung | quellen_031220/finale/PF-B06_zeldina_zauberstab.png (Kleid) | zeldina_finale: zauberstab_einsetzen | eingebaut (PR #55) | Zeldina geht neben den Lukenriegel, Geste zu FI_RAET_NAR_0030; Riegelblech aus dem Bogen entfernt, Funken gelb |
| PF-B07 | Roboter-Hausmeister: Ofentür halten | Bewegung | tools/nacharbeit/quellen/modell0815_ofentuer.png | modell_0815: ofentuer_halten | eingebaut (PR #55) | Nach Schritt B rollt Modell 08/15 an die Ofentür und hält sie bis F1d (finale.gd `_roboter_haelt_tuer`, 04.12.) |
| PF-B08 | Gegenwart-Effekt: Verwandlung | Effekt | nacht/PF-B08_effekt_verwandlung.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| PF-B09 | Effekt: Maschine läuft | Effekt | runde2/ambiente/PF-B09_effekt_maschine.png | finale_dampf | eingebaut (PR #55) | Nur die Dampfwolken, warm getönt, aus dem Schlot, solange die Maschine läuft (effekte.py dampf); die Lämpchen-Reihe passt nicht zu den gemalten Lampen |
| PF-B10 | Effekt: Teig-Schwall | Effekt | runde2/ambiente/PF-B10_effekt_teig.png | effekt_teig | eingebaut (PR #55) | Trifft Max ins Gesicht bei FI_RAET_NAR_0350, zusammen mit seiner Geste teig_gesicht (finale.gd _teig_schwall) |
| PF-B11 | Effekt: Staubwolke | Effekt | nacht/PF-B11_effekt_staubwolke.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| PF-B12 | Opa: Gehen | Bewegung | runde2/PF-B12_opa_gehen_c.png | nein | in main: opa: walk (Bein-Rig) |  |
| PF-B13 | Opa: Reden | Bewegung | runde2/PF-B13_opa_reden.png | opa_reden | eingebaut, in main (PR #30) |  |
| PF-B14 | Opa: An der Werkbank schrauben | Bewegung | runde2/PF-B14_opa_werkbank.png (+1 weitere) | opa_werkbank | eingebaut, in main (PR #30) |  |
| PF-B15 | Opa: Kopf kratzen | Bewegung | fehlt | opa_kopf_kratzen | eingebaut, in main (PR #30) |  |
| PF-R01 | Dachboden | Raum | w0_bg_dachboden_v03 mit drei Lichtstimmungen | – | eingebaut, in main |  |
| PF-R02 | Dachboden, Finale | Raum | w0_bg_dachboden_finale_v01, finale2_v01 | – | eingebaut (PR #55) | Maschine im Hintergrund gemalt; Kalenderkreis per kalender.py |
| PF-R03 | Wohnzimmer | Raum | w0_bg_wohnzimmer_v03 | – | eingebaut, in main |  |
| PF-R04 | Wohnzimmer, Geburtstag | Raum | w0_bg_wohnzimmer_geburtstag_v01 | – | eingebaut (PR #55) | Kuchen, Girlande, Geschenke gemalt (prolog.yaml F1d) |
| PF-R05 | Treppenhaus | Raum | w0_bg_treppenhaus_v02 | – | eingebaut, in main | Abend-Fassung w0_bg_treppenhaus_abend_v01 liegt vor (PR #55) |
| PF-R06 | Supermarkt | Raum | w0_bg_supermarkt_v01 | – | eingebaut (PR #55) | ersetzt den Platzhalter (finale.yaml) |
| PF-F01 | Max | Figur | max.png | – | eingebaut, in main |  |
| PF-F02 | Pixel | Figur | pixel.png | – | eingebaut, in main |  |
| PF-F03 | Pixel, schlafend | Figur | pixel.png, Bewegung schlafen | – | abgedeckt durch andere Grafik (Bewegung schlafen) |  |
| PF-F04 | Opa Konrad | Figur | opa.png | – | eingebaut, in main |  |
| PF-F05 | Opa auf dem Sofa | Figur | – | – | nicht eingebaut | Welt 3/4-Szene; Gemini (PC-Sitzung, Freigabe AP-08 bis AP-14) oder Sebastian im Chat |
| PF-F06 | Oma | Figur | quellen_031220/finale (Figurenblatt) | oma | eingebaut (PR #55) | Stand, Ruhe/Reden mit Mund, Gang aus dem Lauf-Rig, 7 Gesten |
| PF-F07 | Mutter | Figur | quellen_031220/finale (Figurenblatt) | mutter | eingebaut (PR #55) | Stand, Ruhe/Reden mit Mund, Gang aus dem Lauf-Rig, 3 Gesten |
| PF-F08 | Max mit Drachenei | Figur | – | – | nicht eingebaut | Zwischenspiel, nicht Finale: die Rückkehr läuft im Spiel ohne dieses Bild (Mitbringsel seit AP-09 als Inventarbild); nur nötig, wenn Sebastian es will |
| PF-F09 | Max mit Pharaonenkorn | Figur | – | – | nicht eingebaut | Zwischenspiel, nicht Finale: die Rückkehr läuft im Spiel ohne dieses Bild (Mitbringsel seit AP-09 als Inventarbild); nur nötig, wenn Sebastian es will |
| PF-F10 | Max mit Energiezelle | Figur | – | – | nicht eingebaut | Zwischenspiel, nicht Finale: die Rückkehr läuft im Spiel ohne dieses Bild (Mitbringsel seit AP-09 als Inventarbild); nur nötig, wenn Sebastian es will |
| PF-F11 | Max mit Goldener Fernbedienung | Figur | quellen_031220/finale/PF-F11_max_goldene_fernbedienung.png | max: goldene_fernbedienung | eingebaut, auf Zweig (PR #55) | als Geste (tools/grafik_finale/gesten_finale.py, Regie in game/skripte/gesten_finale.gd) |
| PF-F12 | Opa mit Zündkapsel | Figur | quellen_031220/finale/PF-F12_opa_zuendkapsel.png | opa: zuendkapsel_hoch | eingebaut, auf Zweig (PR #55) | als Geste (tools/grafik_finale/gesten_finale.py, Regie in game/skripte/gesten_finale.gd) |
| PF-F13 | Oma mit Gabel | Figur | quellen_031220/finale/PF-F13_oma_gabel.png | oma: gabel | eingebaut, auf Zweig (PR #55) | als Geste (tools/grafik_finale/gesten_finale.py, Regie in game/skripte/gesten_finale.gd) |
| PF-F14 | Zeldina, Finale | Figur | quellen_031220/finale/PF-F14_zeldina_finale.png | zeldina_finale | eingebaut | Eigenes Blatt zeldina_finale (figuren_stand.py, Ruhe/Reden mit Mund, Gang aus dem Lauf-Rig, 8 Bilder, zwei Beine geprüft); finale.gd lädt es im Finale |
| PF-F15 | Pixel auf dem Schrank | Figur | quellen_031220/finale/PF-F15_pixel_schrank.png | pixel/auf_schrank | eingebaut (PR #55) | Liegt ab FI_WOHN_NAR_0220 auf dem Schrank, fällt bei FI_WOHN_NAR_0320 mit vom_schrank_fallen vor das Sofa (finale.gd) |
| PF-P01 | Oma | Posenbogen | quellen_031220/finale/PF-P01_oma.png | oma: arme_verschraenken, zeigefinger, haende_huefte, kuchen_schneiden | eingebaut, auf Zweig (PR #55) | tools/grafik_finale/gesten_finale.py, Regie in game/skripte/gesten_finale.gd |
| PF-P02 | Oma 2 | Posenbogen | quellen_031220/finale/PF-P02_oma2.png | oma: keks_beissen, massband | eingebaut, auf Zweig (PR #55) | Maßband erst für die Abspann-Fotos |
| PF-P03 | Mutter | Posenbogen | quellen_031220/finale/PF-P03_mutter.png | mutter: erschrocken, durchatmen, zettel_hinhalten | eingebaut, auf Zweig (PR #55) | Pose 3 (bückt sich an einen Hocker aus dem Bogen) ausgelassen |
| PF-P04 | Opa Finale | Posenbogen | quellen_031220/finale/PF-P04_opa_finale.png | opa: ei_einsetzen, batterie_einlegen, fernbedienung_zielen, suchen | eingebaut, auf Zweig (PR #55) | tools/grafik_finale/gesten_finale.py, Regie in game/skripte/gesten_finale.gd |
| PF-P05 | Opa Finale 2 | Posenbogen | quellen_031220/finale/PF-P05_opa_finale2.png | opa: klein, zettel_reichen, dirigieren, mehl_lachen | eingebaut, auf Zweig (PR #55) | dirigieren erst für die Abspann-Fotos |
| PF-P06 | Zeldina Finale | Posenbogen | quellen_031220/finale/PF-P06_zeldina_finale.png | abstauben, decke_ansehen, kuchenteller, massband | eingebaut | Auf dem Blatt zeldina_finale; an FI_RUF_NAR_0060, FI_AUFL_NAR_0190, FI_WOHN_ZEL_0370 |
| PF-P07 | Roboter-Hausmeister | Posenbogen | – | – | – | Claude über die Gemini-API, nach dem Konzeptblatt der Figur |
| PF-P08 | Max Finale | Posenbogen | quellen_031220/finale/PF-P08_max_finale.png | max: teig_gesicht, kopf_schuetteln | eingebaut, auf Zweig (PR #55) | tools/grafik_finale/gesten_finale.py, Regie in game/skripte/gesten_finale.gd |
| PF-P09 | Pixel Finale | Posenbogen | quellen_031220/finale/PF-P09_pixel_finale_v2.png | pixel: entsetzt | eingebaut, auf Zweig (PR #55) | liegende Pose im Abspann-Foto 5 (abspann_fotos.py) |
| PF-B16 | Effekt: Aus dem Bildschirm | Effekt | quellen_031220/finale/PF-B16_aus_dem_bildschirm.png | finale_aus_dem_bildschirm | eingebaut, auf Zweig (PR #55) | Max kommt im Finale aus dem Zapp-O-Mat (finale.gd `_kommt`) |
| PF-B17 | Effekt: Ofenfenster zappt | Effekt | quellen_031220/finale/PF-B17_ofenfenster_zappt.png | finale_ofenfenster | eingebaut, auf Zweig (PR #55) | Fehlversuch Taste Programm (FI_RAET_NAR_0310) |
| PF-B18 | Effekt: Kuchenduft | Effekt | quellen_031220/finale/PF-B18_kuchenduft.png | finale_kuchenduft | eingebaut, auf Zweig (PR #55) | ab F1d aus der offenen Ofentür |
| PF-B19 | Effekt: Zündkapsel glimmt | Effekt | quellen_031220/finale/PF-B19_zuendkapsel_glimmt.png | finale_glimmen | eingebaut, auf Zweig (PR #55) | als Lichtfleck unter dem Ohrensessel gerechnet (tools/grafik_finale/effekte.py) |
| PF-B20 | Effekt: Kerzen | Effekt | quellen_031220/finale/PF-B20_kerzen.png | finale_kerzen | eingebaut, auf Zweig (PR #55) | Flammen von Hand auf dem gemalten Kuchen, bis der Kuchen angeschnitten ist |
| PF-G01 | Prolog (1×7) | Gegenstände | – | – | eingebaut, in main |  |
| PF-G02 | Gegenwart (2×4) | Gegenstände | – | – | nicht eingebaut | im Spiel: Ei, Batterie, Omas Kekse; es fehlen Mehlsack, Einkaufsliste, WLAN-Zettel, Milchflasche, Kuchenstück |
| PF-G03 | Deko Opas Haus (3×4) | Gegenstände | – | – | abgedeckt durch andere Grafik (ins Dachboden-Bild gemalt) |  |
| PF-G04 | Zapp-O-Mat 3000 | Gegenstände | – | – | eingebaut, in main |  |
| PF-G05 | Einsaug-Effekt | Gegenstände | – | – | eingebaut, auf Zweig (PR #55) | Sog am Zapp-O-Mat beim Ende des Prologs (spiel.gd `prolog_beenden`) |
| PF-G06 | Werkbank-Ablage | Gegenstände | quellen_031220/finale/PF-G06_werkbank_ablage.png (Vorlage) | ja: props/werkbank_drachenei.png, werkbank_goldener_sack.png, werkbank_energiezelle.png | eingebaut (PR #55) | Aseprite-Durchgang 4.12.: kleine Sprites aus den Inventarbildern (tools/nacharbeit/werkbank_ablage.py); was abgegeben ist, liegt in jedem späteren Zwischenspiel auf der Werkbank (room_dachboden.gd `_werkbank_ablage`) |
| PF-G07 | Kalenderkreis | Gegenstände | – | – | eingebaut, auf Zweig (PR #55) | direkt in die Lichtfassungen gemalt (tools/grafik_finale/kalender.py): ab ZS2 doppelt, ab ZS3 mit Ausrufezeichen; Gemini-Bogen passte nicht zum gemalten Kalender |
| PF-G08 | Dachlampe | Gegenstände | – | – | abgedeckt durch andere Grafik (Lampe per tools/stimmung.py --lampe) |  |
| PF-G09 | Fundkiste | Gegenstände | quellen_031220/finale/PF-G09_fundkiste.png | – | abgedeckt durch andere Grafik (Kiste voll ins Bild gemalt, Reste liegen obenauf als Inventarbilder, room_dachboden.gd `_fundkiste_obenauf`) |  |
| PF-G10 | Werbeblock | Gegenstände | quellen_031220/werbeblock/pf_g10_milch, _kuh, _preisschild | game/grafik/werbeblock (tools/grafik_finale/werbeblock.sh) | eingebaut (PR #55) | Spiel.werbeblock_zeigen(): je 1,6 s hinter der geschlossenen Blende, in jedem Zwischenspiel und vor dem Finale |
| PF-G11 | Lukenriegel | Gegenstände | quellen_031220/finale/PF-G11_lukenriegel.png | finale_lukenlampe | eingebaut, auf Zweig (PR #55) | Riegel ist in beide Finale-Hintergründe gemalt (zu, offen); die Lampe blinkt bis F1d (tools/grafik_finale/effekte.py) |
| PF-G12 | Lukenklappe offen | Gegenstände | tools/nacharbeit/quellen/PF-G12_luke_offen_gemini.png | – | eingebaut (PR #55) | Ausschnitt des Finale-Hintergrunds mit offener Luke (tools/nacharbeit/luke_offen.py, 04.12.) |
| PF-G13 | Kochlöffel im Ofen | Gegenstände | – | – | eingebaut, auf Zweig (PR #55) | aus dem Inventarbild verkleinert (tools/grafik_finale/loeffel.py): in der Ofentür, nach der Auflösung in der Teigpfütze |
| PF-G14 | Kuchen angeschnitten | Gegenstände | – | – | eingebaut, auf Zweig (PR #55) | angeschnittener Kuchen ab FI_WOHN_NAR_0010; der ganze Kuchen mit Kerzen ist ins Wohnzimmer gemalt |
| PF-G15 | Abspann-Requisiten | Gegenstände | quellen_031220/finale/PF-G15_abspann_requisiten.png | ja: einblendungen/abspann_foto_1 bis 5 (4a, 4b_0815, 4b_pixel) | eingebaut (PR #55) | Wanne, Teller und Silbenschilder in den Abspann-Fotos (tools/grafik_finale/abspann_fotos.py); das Maßband halten Zeldina und Oma schon in ihren Posen |
| PF-P10 | Max wird gezogen | Posenbogen | quellen_031220/finale/PF-P10_max_gezogen.png | max: gezogen | eingebaut, auf Zweig (PR #55) | Abreise durch den Zapp-O-Mat (spiel.gd `_abreise`, Prolog und Zwischenspiele) |
| PF-P11 | Pixel wird gezogen | Posenbogen | quellen_031220/finale/PF-P11_pixel_gezogen.png | pixel: gezogen | eingebaut, auf Zweig (PR #55) | Abreise durch den Zapp-O-Mat (spiel.gd `_abreise`) |
| W1-B01 | Toadi: Rennen | Bewegung | nacht/W1-B01_toadi_rennen.png (+5 weitere) | nein | in main: toadi: walk (3D-Rig) |  |
| W1-B02 | Toadi: Keuchen | Bewegung | nacht/W1-B02_toadi_keuchen.png | toadi_keuchen | eingebaut, in main (PR #30) |  |
| W1-B03 | Toadi: Auf Max zeigen | Bewegung | nacht/W1-B03_toadi_zeigen.png | toadi_auf_max_zeigen | eingebaut, in main (PR #30) |  |
| W1-B04 | Pixel: Minka umgarnen | Bewegung | nacht/W1-B04_kater_minka_umgarnen.png (+3 weitere) | pixel_minka_umgarnen | eingebaut, in main (PR #30) |  |
| W1-B05 | Wirt Humbert: In den Keller gehen | Bewegung | nacht/W1-B05_humbert_keller.png (+3 weitere) | humbert_keller | eingebaut, in main (PR #30) |  |
| W1-B06 | Gollo: Ring werfen | Bewegung | nacht/W1-B06_gollo_ring_werfen.png (+2 weitere) | gollo_ring_werfen | eingebaut, in main (PR #30) |  |
| W1-B07 | Max: Kochlöffel schwingen | Bewegung | nacht/W1-B07_max_kochloeffel.png (+1 weitere) | max_kochloeffel | eingebaut, in main (PR #30) |  |
| W1-B08 | Max: Ziege melken | Bewegung | nacht/W1-B08_max_ziege_melken.png (+1 weitere) | max_melken | eingebaut, in main (PR #30) |  |
| W1-B09 | Max: Bohne pflanzen und gießen | Bewegung | nacht/W1-B09_max_bohne_pflanzen.png (+1 weitere) | max_bohne | eingebaut, in main (PR #30) |  |
| W1-B10 | Bohnenranke: Wachsen | Effekt | nacht/W1-B10_bohnenranke_wachsen.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B11 | Niesrosen: Aufgehen | Effekt | nacht/W1-B11_niesrosen_aufgehen.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B12 | Troll Waldemar: Musical-Nummer | Bewegung | nacht/W1-B12_waldemar_musical.png | waldemar_musical | eingebaut, in main (PR #30) |  |
| W1-B13 | Troll Waldemar: Fußbad | Bewegung | nacht/W1-B13_waldemar_fussbad.png | waldemar_fussbad | eingebaut, in main (PR #30) |  |
| W1-B14 | Zeldina: Gehen und Kiste tragen | Bewegung | nacht/W1-B14_zeldina_kiste_tragen.png (+2 weitere) | nein | in main: zeldina: walk (Bein-Rig) |  |
| W1-B15 | Pixel als Ziege: Brücke überqueren | Bewegung | nacht/W1-B15_kater_als_ziege.png (+1 weitere) | pixel_ziege_gehen | eingebaut, in main (PR #30) |  |
| W1-B16 | Ziegen: Gehen | Bewegung | nacht/W1-B16_ziege_gehen.png (+4 weitere) | schmiede_ziege_gehen, xxl_ziege_gehen | eingebaut, in main (PR #30) |  |
| W1-B17 | Zauberbesen: Fegen | Bewegung | nacht/W1-B17_zauberbesen_fegen.png | zauberbesen_fegen | eingebaut, in main (PR #30) |  |
| W1-B18 | Zauberbesen: Haarspur jagen | Bewegung | nacht/W1-B18_zauberbesen_haarspur.png | zauberbesen_haarspur | eingebaut, in main (PR #30) |  |
| W1-B19 | Pixel: Haare verlieren | Bewegung | nacht/W1-B19_kater_haare_verlieren.png (+1 weitere) | pixel_haare | eingebaut, in main (PR #30) |  |
| W1-B20 | Lord Moderwort: Zaubern | Bewegung | nacht/W1-B20_moderwort_zaubern.png | moderwort_zaubern | eingebaut, in main (PR #30) |  |
| W1-B21 | Lord Moderwort: Niesen | Bewegung | nacht/W1-B21_moderwort_niesen.png (+1 weitere) | moderwort_niesen | eingebaut, in main (PR #30) |  |
| W1-B22 | Fluch wird Käse: Effekt | Effekt | nacht/W1-B22_effekt_fluch_kaese.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B23 | Pilz-Verwandlung: Effekt | Effekt | nacht/W1-B23_effekt_pilz.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B24 | Smaugi: Kram hergeben | Bewegung | nacht/W1-B24_smaugi_kram_hergeben.png (+3 weitere) | smaugi_kram_hergeben | eingebaut, in main (PR #30) |  |
| W1-B25 | Smaugi: Gerührt schniefen | Bewegung | nacht/W1-B25_smaugi_schniefen.png | smaugi_schniefen | eingebaut, in main (PR #30) |  |
| W1-B26 | Alwin Grauwald: Rühren | Bewegung | nacht/W1-B26_alwin_ruehren.png (+8 weitere) | alwin_ruehren | in main: alwin: ruehren (ältere Fassung); neue Fassung auf claude/gesten-menschen |  |
| W1-B27 | Schmied: Hämmern | Bewegung | nacht/W1-B27_schmied_haemmern.png (+5 weitere) | schmied_haemmern | in main: schmied: haemmern (ältere Fassung); neue Fassung auf claude/gesten-menschen |  |
| W1-B28 | Übungsbesen: Pixel jagen | Bewegung | nacht/W1-B28_uebungsbesen_jagen.png | uebungsbesen_jagen | eingebaut, in main (PR #30) |  |
| W1-B29 | Zauberbesen: Max wegfegen | Bewegung | nacht/W1-B29_zauberbesen_max_wegfegen.png (+4 weitere) | zauberbesen_max_wegfegen | eingebaut, in main (PR #30) |  |
| W1-B30 | Wirt Humbert: Krug polieren | Bewegung | nacht/W1-B30_humbert_krug_polieren.png (+1 weitere) | humbert_polieren | eingebaut, in main (PR #30) |  |
| W1-B31 | Zauberstabmacher: Mustern | Bewegung | nacht/W1-B31_stabmacher_mustern.png | stabmacher_mustern | eingebaut, in main (PR #30) |  |
| W1-B32 | Rotkäppchen: Pakete balancieren | Bewegung | nacht/W1-B32_rotkaeppchen_pakete.png | rotkaeppchen_pakete | eingebaut, in main (PR #30) |  |
| W1-B33 | Maklerin: Notieren | Bewegung | nacht/W1-B33_maklerin_notieren.png | maklerin_notieren | eingebaut, in main (PR #30) |  |
| W1-B34 | Grimmzahn: Protestieren | Bewegung | nacht/W1-B34_grimmzahn_protestieren.png | grimmzahn_protest | eingebaut, in main (PR #30) |  |
| W1-B35 | Goblin-Arbeiter 1: Pickel schwingen | Bewegung | nacht/W1-B35_goblin1_pickel.png | goblin_1_pickel | eingebaut, in main (PR #30) |  |
| W1-B36 | Goblin-Arbeiter 2: Gähnen und strecken | Bewegung | nacht/W1-B36_goblin2_gaehnen.png (+2 weitere) | goblin_2_gaehnen | eingebaut, in main (PR #30) |  |
| W1-B37 | Wirtskatze Minka: Putzen | Bewegung | nacht/W1-B37_minka_putzen.png | minka_putzen | eingebaut, in main (PR #30) |  |
| W1-B38 | Taverne-Huhn: Aufplustern | Bewegung | nacht/W1-B38_huhn_aufplustern.png | huhn_plustern | eingebaut, in main (PR #30) |  |
| W1-B39 | Schmiede-Ziege: Im Kreis drehen | Bewegung | nacht/W1-B39_schmiedeziege_drehen.png | schmiede_ziege_drehen | eingebaut, in main (PR #30) |  |
| W1-B40 | XXL-Ziege: Wiederkäuen | Bewegung | nacht/W1-B40_xxlziege_wiederkaeuen.png | xxl_ziege_kauen | eingebaut, in main (PR #30) |  |
| W1-B41 | Schwan: Fauchen | Bewegung | nacht/W1-B41_schwan_fauchen.png | schwan_fauchen | eingebaut, in main (PR #30) |  |
| W1-B42 | Wirtskatze Minka: Gehen | Bewegung | runde2/W1-B42_minka_gehen_d.png (+6 weitere) | nein | in main: minka: walk |  |
| W1-B43 | Schmied: Hufeisen ins Feuer legen | Bewegung | runde2/W1-B43_schmied_ins_feuer.png (+2 weitere) | schmied_ins_feuer | eingebaut, in main (PR #30) |  |
| W1-B44 | Schmied: Blasebalg treten | Bewegung | runde2/W1-B44_schmied_blasebalg.png (+1 weitere) | schmied_blasebalg | eingebaut, in main (PR #30) |  |
| W1-B45 | Schmied: Glühendes Eisen zum Amboss | Bewegung | runde2/W1-B45_schmied_zum_amboss.png (+1 weitere) | schmied_zum_amboss | eingebaut, in main (PR #30) |  |
| W1-B46 | Schmied: Abschrecken | Bewegung | runde2/W1-B46_schmied_abschrecken.png (+1 weitere) | schmied_abschrecken | eingebaut, in main (PR #30) |  |
| W1-B47 | Schmied: Reden | Bewegung | runde2/W1-B47_schmied_reden.png | schmied_reden | eingebaut, in main (PR #30) |  |
| W1-B48 | Alwin Grauwald: Reden mit der Kelle | Bewegung | runde2/W1-B48_alwin_reden_kelle.png | alwin_reden_kelle | eingebaut, in main (PR #30) |  |
| W1-B49 | Toadi: Reden | Bewegung | runde2/W1-B49_toadi_reden.png (+2 weitere) | toadi_reden | eingebaut, in main (PR #30) |  |
| W1-B50 | Wirt Humbert: Reden | Bewegung | runde2/W1-B50_humbert_reden.png (+4 weitere) | humbert_reden | eingebaut, in main (PR #30) |  |
| W1-B51 | Gollo: Reden | Bewegung | runde2/W1-B51_gollo_reden.png (+2 weitere) | gollo_reden | eingebaut, in main (PR #30) |  |
| W1-B52 | Zauberstabmacher: Reden | Bewegung | runde2/W1-B52_zauberstabmacher_reden.png | stabmacher_reden | eingebaut, in main (PR #30) |  |
| W1-B53 | Rotkäppchen: Reden | Bewegung | runde2/W1-B53_rotkaeppchen_reden.png | rotkaeppchen_reden | eingebaut, in main (PR #30) |  |
| W1-B54 | Maklerin: Reden | Bewegung | runde2/W1-B54_maklerin_reden.png | maklerin_reden | eingebaut, in main (PR #30) |  |
| W1-B55 | Grimmzahn: Reden | Bewegung | runde2/W1-B55_grimmzahn_reden.png (+1 weitere) | grimmzahn_reden | eingebaut, in main (PR #30) |  |
| W1-B56 | Troll Waldemar: Reden | Bewegung | runde2/W1-B56_waldemar_reden.png (+2 weitere) | waldemar_reden | eingebaut, in main (PR #30) |  |
| W1-B57 | Zeldina: Reden | Bewegung | runde2/W1-B57_zeldina_reden.png | zeldina_reden | eingebaut, in main (PR #30) |  |
| W1-B58 | Lord Moderwort: Reden | Bewegung | runde2/W1-B58_moderwort_reden.png (+2 weitere) | moderwort_reden | eingebaut, in main (PR #30) |  |
| W1-B59 | Smaugi: Reden | Bewegung | runde2/W1-B59_smaugi_reden.png (+2 weitere) | smaugi_reden | eingebaut, in main (PR #30) |  |
| W1-B60 | Goblin-Arbeiter 1: Reden | Bewegung | runde2/W1-B60_goblin1_reden.png | goblin_1_reden | eingebaut, in main (PR #30) |  |
| W1-B61 | Taverne: Kaminfeuer | lebendiger Hintergrund | runde2/ambiente/W1-B61_kaminfeuer.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B62 | Taverne: Fondue blubbert | lebendiger Hintergrund | runde2/ambiente/W1-B62_fondue.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B63 | Schmiede: Esse glüht | lebendiger Hintergrund | runde2/ambiente/W1-B63_esse.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B64 | Schmiede: Funken beim Schlag | lebendiger Hintergrund | runde2/ambiente/W1-B64_funken.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B65 | Klassenzimmer: Kessel blubbert | lebendiger Hintergrund | runde2/ambiente/W1-B65_kessel.png (+2 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B66 | Zauberstab-Laden: Schachtel ruckelt | lebendiger Hintergrund | runde2/ambiente/W1-B66_schachtel.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B67 | Troll-Brücke: Fisch springt | lebendiger Hintergrund | runde2/ambiente/W1-B67_fisch.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B68 | Troll-Brücke: Schmetterling | lebendiger Hintergrund | runde2/ambiente/W1-B68_schmetterling.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B69 | Zauberwald: Eule im hohlen Baum | lebendiger Hintergrund | runde2/ambiente/W1-B69_eule.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B70 | Fackel: Brennen | lebendiger Hintergrund | runde2/ambiente/W1-B70_fackel.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B71 | Luftschloss: Wimpel flattern | lebendiger Hintergrund | runde2/ambiente/W1-B71_wimpel.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B72 | Luftschloss: Brunnen plätschert | lebendiger Hintergrund | runde2/ambiente/W1-B72_brunnen.png (+2 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B73 | Goblin-Bergwerk: Steinchen rieseln | lebendiger Hintergrund | runde2/ambiente/W1-B73_steinchen.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B74 | Glitzern: Funkeln | lebendiger Hintergrund | runde2/ambiente/W1-B74_glitzern.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B75 | Wasserschloss: Ente schwimmt | lebendiger Hintergrund | runde2/ambiente/W1-B75_ente.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B76 | Dorfplatz: Huhn pickt | lebendiger Hintergrund | runde2/ambiente/W1-B76_huhn.png (+2 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B77 | Toadi: Hände ringen | Bewegung | fehlt | toadi_haende_ringen | eingebaut, in main (PR #30) |  |
| W1-B78 | Gollo: Ringschachtel streicheln | Bewegung | runde2/W1-B78_gollo_ringschachtel.png (+1 weitere) | gollo_ringschachtel | eingebaut, in main (PR #30) |  |
| W1-B79 | Zeldina: Kiste absetzen und Schwert prüfen | Bewegung | runde2/W1-B79_zeldina_kiste_schwert.png (+1 weitere) | zeldina_kiste_schwert | eingebaut, in main (PR #30) |  |
| W1-B80 | Troll Waldemar: Im Regelbuch blättern | Bewegung | runde2/W1-B80_waldemar_regelbuch.png | waldemar_regelbuch | eingebaut, in main (PR #30) |  |
| W1-B81 | Lord Moderwort: Nase putzen | Bewegung | runde2/W1-B81_moderwort_nase_putzen.png (+3 weitere) | moderwort_nase_putzen | eingebaut, in main (PR #30) |  |
| W1-B82 | Smaugi: Staubwedel | Bewegung | runde2/W1-B82_smaugi_staubwedel.png (+2 weitere) | smaugi_staubwedel | eingebaut, in main (PR #30) |  |
| W1-B83 | Alwin Grauwald: Lesebrille und Kochbuch | Bewegung | runde2/W1-B83_alwin_kochbuch.png (+2 weitere) | alwin_kochbuch | eingebaut, in main (PR #30) |  |
| W1-B84 | Schmied: Schweiß abwischen | Bewegung | runde2/W1-B84_schmied_schweiss.png | schmied_schweiss_abwischen | eingebaut, in main (PR #30) |  |
| W1-B85 | Goblin-Arbeiter 2: Reden | Bewegung | runde2/W1-B85_goblin2_reden.png | goblin_2_reden | eingebaut, in main (PR #30) |  |
| W1-B86 | Zauberwald: Eichhörnchen | lebendiger Hintergrund | runde2/ambiente/W1-B86_eichhoernchen.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B87 | Goblin-Bergwerk: Lore rollt | lebendiger Hintergrund | runde2/ambiente/W1-B87_lore.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W1-B88 | Kerze: Brennen | lebendiger Hintergrund | runde2/ambiente/W1-B88_kerze.png | ja: ambiente/kerze.png | eingebaut (PR #55) | Flamme auf der Kerze am Tresen der Taverne (Layout, Zeichenlinie vor dem Tresen-Vordergrund) |
| W1-P01 | Pixel niest | Posenbogen | quellen_031220/nacharbeit/W1-P01_pixel_niest_204041.png | ja: pixel.png | eingebaut (PR #55) | Geste „niesen“ zu W1_WALD_PIX_0540 (gesten_welt_1.gd); Bogen über tools/grafik_finale/gesten_finale.py |
| W1-P02 | Zeldina Thronsaal | Posenbogen | quellen_031220/nacharbeit/W1-P02_zeldina_thronsaal.png | ja: zeldina.png, props/w1_zauberstab.png | eingebaut (PR #55) | Geste „stab_fangen“; der Stab fliegt beim Niesen im Bogen von Moderwort zu ihr (room_thronsaal.gd, _stab_fliegt), Stab aus Pose 1 geschnitten |
| W1-B89 | Smaugi: Atem | Effekt | quellen_031220/nacharbeit/W1-B89_smaugi_atem.png | – | eingebaut (PR #55) | Rauchringe vor der Schnauze, alle 2 bis 5 s (Layout abstellkammern) |
| W1-B90 | Schwan: Wasserringe | Effekt | quellen_031220/nacharbeit/W1-B90_schwan_wasserringe.png | – | eingebaut (PR #55) | Ringe hinter dem Schwan auf dem Wasser, Schleife (Layout wasserschloss) |
| W1-B91 | Waldemar: Fußbad blubbert | Effekt | quellen_031220/nacharbeit/W1-B91_fussbad.png | – | eingebaut (PR #55) | Blasen über dem Zuber zur Zeile W1_BRUE_WAL_0960 (effekte.gd); Dampffahnen gehen beim Verkleinern verloren |
| W1-G09 | Requisiten Welt 1 (1×3: Zauberstab, Ring, Kerze) | Gegenstände | von Hand (tools/nacharbeit/kerze_ring.py) und Zauberstab aus W1-P02 | ja: ambiente/w1_kerze_halter.png, props/w1_ring.png, props/w1_zauberstab.png | eingebaut (PR #55) | ohne Gemini: Kerze und Ring in Pixeln gesetzt; Ring fliegt bei Gollos Wurf, Stab beim Niesen |
| W2-B01 | Sobek, an Land: Kriechen | Bewegung | runde2/W2-B01_sobek_kriechen_a.png | sobek_land_kriechen | eingebaut, in main (PR #30) |  |
| W2-B02 | Hofkater: Beleidigt weggehen | Bewegung | runde2/W2-B02_hofkater_gehen_a.png | hofkater_weggehen | eingebaut, in main (PR #30) |  |
| W2-B03 | Schildkröte: Laufen | Bewegung | runde2/W2-B03_schildkroete_laufen_a.png | schildkroete_laufen | eingebaut, in main (PR #30) |  |
| W2-B04 | Sobek, im Wasser: Treiben | Bewegung | runde2/W2-B04_sobek_treiben.png (+3 weitere) | sobek_reden, sobek_treiben | eingebaut, in main (PR #30) |  |
| W2-B05 | Sobek, im Wasser: Fähre ziehen | Bewegung | runde2/W2-B05_sobek_faehre_ziehen.png (+3 weitere) | sobek_faehre_ziehen | eingebaut, in main (PR #30) |  |
| W2-B06 | Sobek, an Land: Verbeugen | Bewegung | runde2/W2-B06_sobek_verbeugen.png (+1 weitere) | sobek_land_verbeugen | eingebaut, in main (PR #30) |  |
| W2-B07 | Sobek, an Land: Gähnen | Bewegung | runde2/W2-B07_sobek_gaehnen.png (+2 weitere) | sobek_land_gaehnen | eingebaut, in main (PR #30) |  |
| W2-B08 | Hofkater: Putzen | Bewegung | runde2/W2-B08_hofkater_putzen.png | hofkater_putzen | eingebaut, in main (PR #30) |  |
| W2-B09 | Hofkater: Schwanz zucken | Bewegung | runde2/W2-B09_hofkater_schwanz.png | hofkater_schwanz_zucken | eingebaut, in main (PR #30) |  |
| W2-B10 | Schildkröte: Kopf einziehen | Bewegung | runde2/W2-B10_schildkroete_kopf.png | schildkroete_kopf_einziehen | eingebaut, in main (PR #30) |  |
| W2-B11 | Nil-Delta: Feluke segelt | lebendiger Hintergrund | runde2/ambiente/W2-B11_feluke.png (+2 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B12 | Nil-Delta: Ibis stakst | lebendiger Hintergrund | runde2/ambiente/W2-B12_ibis.png (+2 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B13 | Nil-Delta: Fischer wirft das Netz | lebendiger Hintergrund | runde2/ambiente/W2-B13_fischer_netz.png (+3 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B14 | Nil-Delta: Libelle | lebendiger Hintergrund | runde2/ambiente/W2-B14_libelle.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B15 | Hafen Syrakus: Segelschiff auf See | lebendiger Hintergrund | runde2/ambiente/W2-B15_segelschiff.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B16 | Hafen Syrakus: Möwe fliegt | lebendiger Hintergrund | runde2/ambiente/W2-B16_moewe_fliegt.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B17 | Hafen Syrakus: Möwe auf dem Pfahl | lebendiger Hintergrund | runde2/ambiente/W2-B17_moewe_pfahl.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B18 | Hafen Syrakus: Hafenarbeiter mit Amphore | lebendiger Hintergrund | runde2/ambiente/W2-B18_hafenarbeiter.png (+2 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B19 | Hafen Syrakus: Tintenfisch zappelt | lebendiger Hintergrund | runde2/ambiente/W2-B19_tintenfisch.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B20 | Fährsteg Olympia: Ziege grast | lebendiger Hintergrund | runde2/ambiente/W2-B20_ziege_grast.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B21 | Sanduhr: Sand rieselt | lebendiger Hintergrund | runde2/ambiente/W2-B21_sanduhr.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B22 | Palastküche: Ofenfeuer | lebendiger Hintergrund | runde2/ambiente/W2-B22_ofenfeuer.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B23 | Sphinx: Geier kreist | lebendiger Hintergrund | runde2/ambiente/W2-B23_geier.png (+2 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B24 | Grabhügel Syrakus: Eidechse | lebendiger Hintergrund | runde2/ambiente/W2-B24_eidechse.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B25 | Archimedes' Werkstatt: Wasserorgel blubbert | lebendiger Hintergrund | runde2/ambiente/W2-B25_wasserorgel.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B26 | Stadion: Zuschauer jubeln | lebendiger Hintergrund | runde2/ambiente/W2-B26_zuschauer.png (+3 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B27 | Stadion: Wimpel flattern | lebendiger Hintergrund | runde2/ambiente/W2-B27_wimpel_stadion.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B28 | Agora: Tauben picken | lebendiger Hintergrund | runde2/ambiente/W2-B28_tauben_picken.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B29 | Agora: Taube fliegt auf | lebendiger Hintergrund | runde2/ambiente/W2-B29_taube_fliegt.png (+1 weitere) | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B30 | Agora: Menge im Hintergrund | lebendiger Hintergrund | runde2/ambiente/W2-B30_menge.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B31 | Startbüro: Wartende auf der Bank | lebendiger Hintergrund | runde2/ambiente/W2-B31_wartende.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B32 | Sobek, an Land: Schwanz wedeln | Bewegung | runde2/W2-B32_sobek_schwanz.png (+1 weitere) | sobek_land_schwanz_wedeln | eingebaut, in main (PR #30) |  |
| W2-B33 | Sobek, an Land: Hut zurechtrücken | Bewegung | runde2/W2-B33_sobek_hut.png (+1 weitere) | sobek_land_hut_zurechtruecken | eingebaut, in main (PR #30) |  |
| W2-B34 | Schildkröte: Rennen | Bewegung | runde2/W2-B34_schildkroete_rennen.png (+1 weitere) | schildkroete_rennen | eingebaut, in main (PR #30) |  |
| W2-B35 | Hafen Syrakus: Ruderboot mit Fässern | lebendiger Hintergrund | runde2/ambiente/W2-B35_ruderboot.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B36 | Nil-Delta: Wasserträgerin | lebendiger Hintergrund | runde2/ambiente/W2-B36_wassertraegerin.png | nein | eingebaut, in main (PR #32) (PR #32) |  |
| W2-B37 | Leonidas: Losrennen | Bewegung | runde2/W2-B37_leonidas_losrennen.png (+1 weitere) | leonidas_losrennen | eingebaut, in main (PR #30) |  |
| W2-P01 | Max Tag 1 | Figuren-Pose (Posenbogen) | nacht/W2-P01_max_tag1.png | max_heisser_sand, max_katapult | eingebaut, in main (PR #30) |  |
| W2-P02 | Max Finaltag | Figuren-Pose (Posenbogen) | nacht/W2-P02_max_finaltag.png | max_diskus, max_speer, max_wackeln | eingebaut, in main (PR #30) |  |
| W2-P03 | Ramses | Figuren-Pose (Posenbogen) | nacht/W2-P03_ramses.png (+2 weitere) | ramses_unentschlossen | eingebaut, in main (PR #30) |  |
| W2-P04 | Sobek | Figuren-Pose (Posenbogen) | nacht/W2-P04_sobek_land.png | sobek_land_kriechen, sobek_land_verbeugen | eingebaut, in main (PR #30) | abgedeckt durch sobek_land_kriechen, sobek_land_verbeugen (W2-B01, W2-B06) |
| W2-P05 | Hofkater | Figuren-Pose (Posenbogen) | nacht/W2-P05_hofkater.png | hofkater_abziehen | eingebaut, in main (PR #30) |  |
| W2-P06 | Schildkröte | Figuren-Pose (Posenbogen) | nacht/W2-P06_schildkroete.png | schildkroete_laufen | eingebaut, in main (PR #30) | abgedeckt durch schildkroete_laufen (W2-B03, gleiche Laufbewegung) |
| W2-P07 | Archimedes | Figuren-Pose (Posenbogen) | nacht/W2-P07_archimedes_heureka.png | archimedes_heureka | eingebaut, in main (PR #30) |  |
| W2-P08 | Hermes | Figuren-Pose (Posenbogen) | nacht/W2-P08_hermes.png (+2 weitere) | hermes_joggen | eingebaut, in main (PR #30) |  |
| W2-P09 | Leonidas | Figuren-Pose (Posenbogen) | nacht/W2-P09_leonidas.png | leonidas_bruellen | eingebaut, in main (PR #30) |  |
| W2-P10 | Cicero | Figuren-Pose (Posenbogen) | nacht/W2-P10_cicero.png | cicero_rede | eingebaut, in main (PR #30) |  |
| W2-P11 | Philosoph | Figuren-Pose (Posenbogen) | nacht/W2-P11_philosoph.png | philosoph_schimpfen | eingebaut, in main (PR #30) |  |
| W2-P12 | Fächerwedler | Figuren-Pose (Posenbogen) | nacht/W2-P12_faecherwedler.png | faecherwedler_faecheln | eingebaut, in main (PR #30) |  |
| W2-P13 | Nebet | Figuren-Pose (Posenbogen) | nacht/W2-P13_nebet.png | nebet_probieren, nebet_ruehren | eingebaut, in main (PR #30) |  |
| W2-P14 | Hieron | Figuren-Pose (Posenbogen) | nacht/W2-P14_hieron.png | hieron_ungeduld | eingebaut, in main (PR #30) |  |
| W2-P15 | Tiro | Figuren-Pose (Posenbogen) | nacht/W2-P15_tiro.png | tiro_schreiben | eingebaut, in main (PR #30) |  |
| W2-P16 | Palastschreiber | Figuren-Pose (Posenbogen) | nacht/W2-P16_palastschreiber.png | schreiber_schreiben, schreiber_strecken_gaehnen | eingebaut, in main (PR #30) |  |
| W2-P17 | Publikum | Figuren-Pose (Posenbogen) | nacht/W2-P17_publikum.png | publikum_einschlafen | nicht eingebaut | Bewegung fertig; Publikum hat noch kein Spiel-Sprite |
| W2-P18 | Fährmann | Figuren-Pose (Posenbogen) | nacht/W2-P18_faehrmann.png (+1 weitere) | faehrmann_muenze, faehrmann_staken | eingebaut, in main (PR #30) |  |
| W2-P19 | Steinmetz | Figuren-Pose (Posenbogen) | nacht/W2-P19_steinmetz.png | steinmetz_meisseln, steinmetz_stirn_wischen | eingebaut, in main (PR #30) |  |
| W2-P20 | Zeremonienmeister | Figuren-Pose (Posenbogen) | nacht/W2-P20_zeremonienmeister.png (+1 weitere) | zeremonienmeister_ankuendigen | eingebaut, in main (PR #30) |  |
| W2-P21 | Brian | Figuren-Pose (Posenbogen) | nacht/W2-P21_brian.png | brian_abwehren | eingebaut, in main (PR #30) |  |
| W2-P22 | Beamter 1 | Figuren-Pose (Posenbogen) | nacht/W2-P22_beamter1.png | beamter_1_eindoesen | eingebaut, in main (PR #30) |  |
| W2-P23 | Beamter 2 | Figuren-Pose (Posenbogen) | nacht/W2-P23_beamter2.png | beamter_2_stempeln | eingebaut, in main (PR #30) |  |
| W2-P24 | Römische Touristin | Figuren-Pose (Posenbogen) | nacht/W2-P24_touristin.png | touristin_faecheln_mustern | eingebaut, in main (PR #30) |  |
| W2-P25 | Ägypter aus dem Volk | Figuren-Pose (Posenbogen) | nacht/W2-P25_aegypter.png | aegypter_klatschen | eingebaut, in main (PR #30) |  |
| W2-P26 | Straßenmusiker | Figuren-Pose (Posenbogen) | nacht/W2-P26_strassenmusiker.png | strassenmusiker_lyra | eingebaut, in main (PR #30) |  |
| W2-P27 | Sobek im Wasser | Figuren-Pose (Posenbogen) | nacht/W2-P27_sobek_wasser.png | sobek_treiben, sobek_reden | eingebaut, in main (PR #30) | abgedeckt durch sobek_treiben, sobek_reden (neu gemalt als W2-B04/W2-P48 im Format des Sprites) |
| W2-P28 | Ramses | Figuren-Pose (Posenbogen) | runde2/W2-P28_ramses.png (+2 weitere) | ramses_kopftuch, ramses_reden, ramses_zepter_wiegen | eingebaut, in main (PR #30) |  |
| W2-P29 | Fährmann | Figuren-Pose (Posenbogen) | runde2/W2-P29_faehrmann.png (+3 weitere) | faehrmann_bart_kratzen, faehrmann_gaehnen, faehrmann_reden | eingebaut, in main (PR #30) |  |
| W2-P30 | Köchin Nebet | Figuren-Pose (Posenbogen) | runde2/W2-P30_nebet.png (+1 weitere) | nebet_abschmecken, nebet_mehl_wischen, nebet_reden | eingebaut, in main (PR #30) |  |
| W2-P31 | Palastschreiber | Figuren-Pose (Posenbogen) | runde2/W2-P31_schreiber.png (+3 weitere) | schreiber_einnicken, schreiber_reden, schreiber_stift_kauen | eingebaut, in main (PR #30) |  |
| W2-P32 | Archimedes | Figuren-Pose (Posenbogen) | runde2/W2-P32_archimedes.png | archimedes_gruebeln, archimedes_kopf_kratzen, archimedes_reden | eingebaut, in main (PR #30) |  |
| W2-P33 | König Hieron | Figuren-Pose (Posenbogen) | runde2/W2-P33_hieron.png (+1 weitere) | hieron_bart_streichen, hieron_finger_trommeln, hieron_reden | eingebaut, in main (PR #30) |  |
| W2-P34 | Cicero | Figuren-Pose (Posenbogen) | runde2/W2-P34_cicero.png | cicero_armreif, cicero_raeuspern, cicero_reden | eingebaut, in main (PR #30) |  |
| W2-P35 | Tiro | Figuren-Pose (Posenbogen) | runde2/W2-P35_tiro.png (+1 weitere) | tiro_kritzeln, tiro_reden, tiro_umsehen | eingebaut, in main (PR #30) |  |
| W2-P36 | Leonidas | Figuren-Pose (Posenbogen) | runde2/W2-P36_leonidas.png | leonidas_dehnen, leonidas_pfeife_drehen, leonidas_reden | eingebaut, in main (PR #30) |  |
| W2-P37 | Hermes | Figuren-Pose (Posenbogen) | runde2/W2-P37_hermes.png (+1 weitere) | hermes_reden, hermes_tasche | eingebaut, in main (PR #30) |  |
| W2-P38 | Brian | Figuren-Pose (Posenbogen) | runde2/W2-P38_brian.png | brian_reden, brian_schild_richten, brian_seufzen | eingebaut, in main (PR #30) |  |
| W2-P39 | Philosoph | Figuren-Pose (Posenbogen) | runde2/W2-P39_philosoph.png (+2 weitere) | philosoph_bart_kratzen, philosoph_laterne_spaehen, philosoph_reden | eingebaut, in main (PR #30) |  |
| W2-P40 | Römischer Tourist | Figuren-Pose (Posenbogen) | runde2/W2-P40_tourist.png (+1 weitere) | tourist_hut_faecheln, tourist_reden, tourist_stirn_wischen | eingebaut, in main (PR #30) |  |
| W2-P41 | Römische Touristin | Figuren-Pose (Posenbogen) | runde2/W2-P41_touristin.png (+2 weitere) | touristin_amphore, touristin_reden | eingebaut, in main (PR #30) |  |
| W2-P42 | Beamter 2 | Figuren-Pose (Posenbogen) | runde2/W2-P42_beamter2.png | beamter_2_brille_putzen, beamter_2_haare_richten, beamter_2_reden | eingebaut, in main (PR #30) |  |
| W2-P43 | Fächerwedler | Figuren-Pose (Posenbogen) | runde2/W2-P43_faecherwedler.png (+1 weitere) | faecherwedler_bauch, faecherwedler_reden | eingebaut, in main (PR #30) |  |
| W2-P44 | Zeremonienmeister | Figuren-Pose (Posenbogen) | runde2/W2-P44_zeremonienmeister.png (+2 weitere) | zeremonienmeister_federkrone, zeremonienmeister_reden | eingebaut, in main (PR #30) |  |
| W2-P45 | Steinmetz | Figuren-Pose (Posenbogen) | runde2/W2-P45_steinmetz.png (+2 weitere) | steinmetz_reden, steinmetz_staub_pusten | eingebaut, in main (PR #30) |  |
| W2-P46 | Ägypter aus dem Volk | Figuren-Pose (Posenbogen) | runde2/W2-P46_aegypter.png | aegypter_reden, aegypter_schulterzucken | eingebaut, in main (PR #30) |  |
| W2-P47 | Straßenmusiker | Figuren-Pose (Posenbogen) | runde2/W2-P47_strassenmusiker.png (+1 weitere) | strassenmusiker_reden, strassenmusiker_stimmen | eingebaut, in main (PR #30) |  |
| W2-P48 | Sobek im Wasser | Figuren-Pose (Posenbogen) | runde2/W2-P48_sobek_wasser.png (+1 weitere) | sobek_reden | eingebaut, in main (PR #30) |  |
| W2-P49 | Hofkater | Figuren-Pose (Posenbogen) | runde2/W2-P49_hofkater.png | hofkater_reden | eingebaut, in main (PR #30) |  |
| W2-P50 | Beamter 1 | Figuren-Pose (Posenbogen) | runde2/W2-P50_beamter1.png | beamter_1_gaehnen, beamter_1_reden | eingebaut, in main (PR #30) |  |
| W2-P51 | Ramses | Figuren-Pose (Posenbogen) | runde2/W2-P51_ramses.png (+2 weitere) | ramses_zepter_tauschen | eingebaut, in main (PR #30) |  |
| W2-P52 | Köchin Nebet | Figuren-Pose (Posenbogen) | runde2/W2-P52_nebet.png (+1 weitere) | nebet_teig_kneten | eingebaut, in main (PR #30) |  |
| W2-P53 | Archimedes | Figuren-Pose (Posenbogen) | runde2/W2-P53_archimedes.png | archimedes_zirkel | eingebaut, in main (PR #30) |  |
| W2-P54 | Fährmann | Figuren-Pose (Posenbogen) | runde2/W2-P54_faehrmann.png | faehrmann_gaehnen_stab | eingebaut, in main (PR #30) |  |
| W2-P55 | Cicero | Figuren-Pose (Posenbogen) | runde2/W2-P55_cicero.png | cicero_toga_zupfen | eingebaut, in main (PR #30) |  |
| W2-P56 | Tiro | Figuren-Pose (Posenbogen) | runde2/W2-P56_tiro.png | tiro_tafel_glaetten | eingebaut, in main (PR #30) |  |
| W2-P57 | Philosoph | Figuren-Pose (Posenbogen) | runde2/W2-P57_philosoph.png | philosoph_laterne_putzen | eingebaut, in main (PR #30) |  |
| W2-P58 | Römische Touristin | Figuren-Pose (Posenbogen) | runde2/W2-P58_touristin.png | touristin_brille_putzen | eingebaut, in main (PR #30) |  |
| W2-P59 | Beamter 2 | Figuren-Pose (Posenbogen) | runde2/W2-P59_beamter2.png | beamter_2_stempel_anhauchen | eingebaut, in main (PR #30) |  |
| W2-P60 | Fächerwedler | Figuren-Pose (Posenbogen) | runde2/W2-P60_faecherwedler.png | faecherwedler_arm_ausschuetteln | eingebaut, in main (PR #30) |  |
| W2-P61 | Ägypter aus dem Volk | Figuren-Pose (Posenbogen) | runde2/W2-P61_aegypter.png | aegypter_fuss_tippen | eingebaut, in main (PR #30) |  |
| W2-P62 | Max Kaugummi | Posenbogen | quellen_031220/nacharbeit/W2-P62_max_kaugummi.png | ja: max.png | eingebaut (PR #55) | Geste „kaugummi“ vor W2_DUEL_NAR_0230 (welt_2.gd, _kaugummi_sonne); Jeans und Blase nachgefärbt |
| W2-P63 | Pixel Kletterpartie | Posenbogen | tools/nacharbeit/quellen/W2-P63_pixel_kletterpartie_v3.png | – | eingebaut (PR #55) | Vier Posen an der Säule: klettern, hängen, angeln, Fall ins Heu (tools/nacharbeit/pixel_kletterpartie.py, welt_2.gd `_kletterpartie`, 04.12.) |
| W2-P64 | Max Landung | Posenbogen | quellen_031220/nacharbeit/W2-P64_max_landung_v2.png | ja: max.png | eingebaut (PR #55) | „landung“ gehalten, „aufrappeln“ vor W2_NIL_PIX_0020, Pixel springt herunter (welt_2.gd); Jeans bleiben dunkel wie im Bogen |
| W2-B38 | Kaugummiblase: Blase | Effekt | quellen_031220/nacharbeit/W2-B38_kaugummiblase.png | ja: ambiente/w2_kaugummiblase.png | eingebaut (PR #55) | löst sich vom Mund und steigt leuchtend unter die Decke (Tween in _kaugummi_sonne) |
| WU-B01 | Max: Gehen | Bewegung | fehlt | nein | in main: max: walk |  |
| WU-B02 | Max: Gehen nach vorn und nach hinten | Bewegung | nacht/WU-B02_max_gehen_hinten.png (+1 weitere) | max_gehen_hinten, max_gehen_vorn | eingebaut, in main (PR #30) |  |
| WU-B03 | Max: Stehen | Bewegung | fehlt | nein | in main: max: idle |  |
| WU-B04 | Max: Sprechen | Bewegung | fehlt | nein | in main: max: talk |  |
| WU-B05 | Max: Aufheben | Bewegung | nacht/WU-B05_max_aufheben.png (+1 weitere) | max_aufheben | eingebaut, in main (PR #30) |  |
| WU-B06 | Max: Benutzen | Bewegung | nacht/WU-B06_max_benutzen.png (+1 weitere) | max_benutzen | eingebaut, in main (PR #30) |  |
| WU-B07 | Max: Schulterzucken | Bewegung | nacht/WU-B07_max_schulterzucken.png (+1 weitere) | max_schulterzucken | eingebaut, in main (PR #30) |  |
| WU-B08 | Max: Gähnen | Bewegung | nacht/WU-B08_max_gaehnen.png (+2 weitere) | max_gaehnen | eingebaut, in main (PR #30) |  |
| WU-B09 | Max: Auf dem Sofa | Bewegung | fehlt | nein | in main: max (Sofa) |  |
| WU-B10 | Max: Vom Sofa aufstehen | Bewegung | nacht/WU-B10_max_vom_sofa_aufstehen.png (+1 weitere) | max_vom_sofa_aufstehen | eingebaut, in main (PR #30) |  |
| WU-B11 | Pixel: Gehen | Bewegung | fehlt | nein | in main: pixel: walk |  |
| WU-B12 | Pixel: Gehen nach vorn und nach hinten | Bewegung | nacht/WU-B12_kater_gehen_vorn_hinten.png (+2 weitere) | pixel_gehen_hinten, pixel_gehen_vorn | eingebaut, in main (PR #30) |  |
| WU-B13 | Pixel: Stehen | Bewegung | fehlt | nein | in main: pixel: stehen |  |
| WU-B14 | Pixel: Schlafen | Bewegung | fehlt | nein | in main: pixel: schlafen |  |
| WU-B15 | Pixel: Putzen | Bewegung | nacht/WU-B15_kater_putzen.png (+3 weitere) | pixel_putzen | eingebaut, in main (PR #30) |  |
| WU-B16 | Pixel: Springen und Klettern | Bewegung | nacht/WU-B16_kater_springen_klettern.png (+3 weitere) | pixel_springen | eingebaut, in main (PR #30) |  |
| WU-B17 | Pixel: Schnuppern | Bewegung | nacht/WU-B17_kater_schnuppern.png (+3 weitere) | pixel_schnuppern | eingebaut, in main (PR #30) |  |
| WU-B18 | Pixel: Tragen | Bewegung | nacht/WU-B18_kater_tragen.png (+3 weitere) | pixel_tragen | eingebaut, in main (PR #30) |  |
| WU-B19 | Pixel: Fauchen | Bewegung | nacht/WU-B19_kater_fauchen.png (+3 weitere) | pixel_fauchen | eingebaut, in main (PR #30) |  |
| WU-B20 | Pixel: Ohrfeige | Bewegung | nacht/WU-B20_kater_ohrfeige.png (+1 weitere) | pixel_ohrfeige | eingebaut, in main (PR #30) |  |
| WU-B21 | Pixel: Vom Schrank fallen | Bewegung | nacht/WU-B21_kater_vom_schrank_fallen.png (+2 weitere) | pixel_vom_schrank_fallen | eingebaut, in main (PR #30) |  |
| WU-B22 | Max: Wenden | Bewegung | runde2/WU-B22_max_wenden.png (+1 weitere) | max_wenden | eingebaut, in main (PR #30) |  |
| WU-B23 | Max: Fallen und landen | Bewegung | runde2/WU-B23_max_fallen.png (+1 weitere) | max_fallen | eingebaut, in main (PR #30) |  |
| WU-B24 | Max: Vom Boden aufstehen | Bewegung | runde2/WU-B24_max_aufstehen.png (+1 weitere) | max_vom_boden_aufstehen | eingebaut, in main (PR #30) |  |
| WU-B25 | Pixel: Aufstehen | Bewegung | runde2/WU-B25_pixel_aufstehen.png (+2 weitere) | pixel_aufstehen | eingebaut, in main (PR #30) |  |
| WU-B26 | Pixel: Hinlegen | Bewegung | runde2/WU-B26_pixel_hinlegen.png (+3 weitere) | pixel_hinlegen | eingebaut, in main (PR #30) |  |
| WU-B27 | Max: Kopf kratzen | Bewegung | runde2/WU-B27_max_kopf_kratzen.png | max_kopf_kratzen | eingebaut, in main (PR #30) |  |
| WU-B28 | Max: Zeigen | Bewegung | runde2/WU-B28_max_zeigen.png | max_zeigen | eingebaut, in main (PR #30) |  |
| WU-B29 | Max: Hinsetzen | Bewegung | runde2/WU-B29_max_hinsetzen.png (+1 weitere) | max_hinsetzen | eingebaut, in main (PR #30) |  |
| WU-B30 | Max: Reden mit Gesten | Bewegung | runde2/WU-B30_max_reden.png (+1 weitere) | max_reden | eingebaut, in main (PR #30) |  |
| WU-B31 | Pixel: Reden | Bewegung | runde2/WU-B31_pixel_reden.png (+4 weitere) | pixel_reden | eingebaut, in main (PR #30) |  |
| WU-B32 | Pixel: Schwanz zucken | Bewegung | runde2/WU-B32_pixel_schwanz.png (+1 weitere) | pixel_schwanz_zucken | eingebaut, in main (PR #30) |  |

## Welt 3

Angelegt am 18. November 2026 aus `fertige-prompts/welt-3.md` (111 IDs, damals noch kein Bild im Spiel). Verlauf bis 20. November 2026: alle 27 Konzeptblätter liegen unter `welt3/konzept/` (Name = Nummer), Phase 1 (Unterstadt) gebaut (Nachbesserung 20.11. nach Sebastians Rückmeldung: Halbposen als Zwischenbilder in allen Gesten, Katze neu gemalt statt gerendert): Stand-Sprites der Unterstadt-Figuren, Posenbögen W3-P01, P08, P09, P16 bis P18, P23 bis P25, Bewegungen W3-B01, B19 bis B21, dazu die Läufe von Morphäus und Deckert (Teile-Rig, `welt3/bewegungen/morphaeus_gehen` und `deckert_gehen`). Prüfbilder unter `welt3/pruefung/`. Phase 2 (20.11.): alle übrigen Stand-Sprites, Posenbögen W3-P02 bis P07, P10 bis P15, P19 bis P22, P26 bis P29 (57 Bewegungen, Halbposen wo brauchbar), Läufe Schmidt und Klon, Bildfolgen und Effekte W3-B02 bis B09, B11 bis B16, B22, B26, B30 bis B32. Danach (20.11.): Effekte auf Sebastians Räumen R01 bis R05 und R07 bis R11, Gegenstände G01 bis G07 und Nahansichten N01 bis N05 über die Gemini-API, Piepsi fahren (B37). Reden und Ruhe (Mund, Kopf, Atmen) für 17 Figuren per Code aus dem Stand-Sprite (`tools/grafik_w3/reden_ruhe.py`, Rigs in `tools/figuren/`, Streifen unter `welt3/reden_ruhe/`), dazu Morphäus nicken und Herr Vier Kopf schütteln. Nachbesserung 20.11. nach Sebastians Liste: Pixel-Posen auf die Farben seines Spiel-Sprites, Augen bernsteinfarben; Kalle mit angeglichener Kopfgröße und eigenem Stand ohne Laptop für Kabel, Entsetzt, Tabelle und Jubel; 15 fehlende Halbposen einzeln bestellt (Deckert, Morphäus, Frau, Max, Kalle, Hausmeister); Ratte (18 px) und Vogelschwarm (13 px je Vogel) größer. Vollständigkeitsprüfung 20.11. (jede Regie-Angabe im Skript gegen die Bewegungen, jede Zeile „Lebendige Hintergründe“ gegen die Effekte): neu W3-P30 Morphäus hält den Kater, W3-P31 Max mit Portalgerät, W3-B38 bis B45 (Küchenradio, Kuckucksuhr, Kartenleser, drei Lautsprecher, Tür in Kammer 3, Verwandlung in die Ente), M.U.T.T.I. Ruhe (Antennen wippen), Max auf Opas Sofa mit Handy (Standbild für die Blaue-Pastille-Szene, `welt3/stand/max_sofa_handy.png`). Meshy-Durchsicht 20.11.: eigene Gangarten aus Bibliotheks-Clips (12 Credits, Task 01a1f8c7…): Morphäus Thoughtful Walk, Deckert Casual Walk, Schmidt, Klon und Passant Proud Strut (alte Fassungen als *_gehen_maxgang), Max hinkt nach dem Hexenschuss (max_hexenschuss_gehen, Injured Walk), Klone steigen die Treppe (klon_treppe, Max' Treppen-Winkel, kostenlos); Winkel und Konfigurationen unter `3d/clips/` und `tools/grafik_w3/gang_*.json`. Offen bleiben die Räume R06 und R12 mit B29 und B34 sowie die Stadtstraßen-Kulisse, die erst mit dem Bild geht (Radiowecker spricht und klingelt, rote Autos im Takt), die Nahansichten von Sebastian (Schrift setzt Claude) und die Code-Sicht (Einbau). Arbeitsdateien und Befehlsliste unter `E:\Claude\Spiele-Basis\assets\max\quelle\3d\welt3\` (`liste_phase1.txt`). Reihenfolge der Grundlagenbilder steht oben in `fertige-prompts/welt-3.md`. Nachtrag 20.11.: Max' Zeitlupen-Ausweichen und der Locher-Wurf des Klons über Meshy Text zu Bewegung (2 × 10 Credits, Tasks 01a1f8cf-8e74…, 01a1f8cf-e050…) als Haltungsvorlage für 6 neue Zwischenposen (Gemini, 7 Bilder). Meshy Welt 3 gesamt: 36 Credits. Meshy-Runde 2 (20.11., Sebastians Freigabe „ca. 45 Credits“): sechs Swift-Clips Text zu Bewegung (je 3 Credits) als Haltungsvorlage: Oma kehrt (2 neue Posen), Deckert Seitschritt (W3-B47), Morphäus fängt mit Schwung (1), Kalle Kabel wackeln und aufstehen (2), Max Kapsel aufstehen/hinlegen (W3-B48, W3-B49; 4 Kapselbilder auf derselben Kapsel, 1 Figurpose). Meshy Welt 3 gesamt: 54 Credits. Einbau 20.11. (PR #43): Figuren-Sheets mit Reden/Ruhe, Läufen und allen Gesten aus `welt3/bewegungen` über `tools/grafik_w3/figuren_einbau.py`, Gesten an Skriptzeilen in `game/skripte/gesten_welt_3.gd`, raumgebundene Effekte über `tools/grafik_w3/effekte_einbau.py`, Inventar-Icons und Props über `tools/grafik_w3/gegenstaende_einbau.py`. Noch nicht im Spiel: Effekte, die an Ereignisse gebunden sind (Kopieren, Portal, Verwandlung, Fächer öffnen, Hausmeister rollen, Hologramm, Lautsprecher und Radio beim Reden, Schnee), Max als Ente und in Pfütze, Kapsel und auf dem Sofa, Opa als Hologramm, Passant und Vogelschwarm (Stadtstraße).

**Stand 21. November 2026 (Review-Umsetzung AP-01 bis AP-10, Zweig `claude/project-thread-w7ya4x`, noch nicht in main):** „in main (PR #43)“ heißt, die Grafik kam mit dem ersten Einbau vom 20.11. ins Spiel; „Nacharbeit in main (PR #46)“ heißt, der Zweig ändert das Bild oder seinen Aufruf (zweite Fassung der zwölf Hintergründe und 18 raumabhängige Effekte als `_v02`, Fußlinie der Gesten, Mopp, Mund, Schmidt ohne dritten Fuß, Autos ohne Strich, Nahansichten Fassung 3); „eingebaut auf Zweig“ heißt, erst der Zweig zeigt die Grafik im Spiel (Bild-Pointen aus AP-05, Kapsel `w3_kapsel_max_v02`, Hausmeister rollt neu, mitsprechende Lautsprecher). Ob jede Welt-3-Bewegung und jeder Effekt einen Aufruf hat, prüft `tools/grafik_fundstellen.py` in der CI; bewusst zurückgestellte stehen dort mit Grund. Die Zahlen gelten für diesen Abschnitt (133 IDs):

| Status | Anzahl |
| --- | --- |
| eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | 85 |
| eingebaut, in main (PR #46) | 22 |
| eingebaut, in main (PR #43) | 19 |
| abgedeckt durch Hintergrund oder Code-Effekt | 3 |
| nicht eingebaut | 2 |
| gebaut, bewusst zurückgestellt | 2 |
| **gesamt** | **133** |

Offene Grafik in Welt 3: Max in der Pfütze bei der Ankunft (F21), fliegender Locher und Konfetti (G06), schmollender Lautsprecher in Kammer 3 neu auf dem _v02-Bild (B36), Morphäus hält den Kater (P30, braucht Pixel-Ausblenden), Pixels Handtuch auf dem Dachboden für Zwischenspiel 3 (W3-N-05, ohne ID), Stadtstraße nachts ohne eigenes Raumlicht; 25 abgelöste `_v01`-Effektdateien ohne Fundstelle liegen noch unter `game/grafik/ambiente/` (Löschen entscheidet Sebastian).

| ID | Titel | Art | Quelle (Bogen/Bild) | Bewegung gebaut | im Spiel | offen: Grund, wer erledigt |
| --- | --- | --- | --- | --- | --- | --- |
| W3-R01 | Unterstadt, Straße | Raum | welt3/raeume/W3-R01_unterstadt.jpeg (Panorama 32:9) | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_unterstadt_strasse_v01 (1280 breit), Tresen der Nudelbude als Vordergrund | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): raeume_v2/W3-R01_unterstadt_strasse.jpeg → w3_bg_unterstadt_strasse_v02 (Einhorn handgroß), Tresen samt Hockern als Vordergrund w3_tresen_nudelbude_v02 |
| W3-R02 | Apothekengasse mit Pastillenautomat | Raum | welt3/raeume/W3-R02_apothekengasse.jpeg + W3-R02b_apothekengasse_offen.jpeg (32:9) | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_apothekengasse_v01 + _faecher_offen (1280 breit) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_apothekengasse_v02 + _faecher_offen_v02 (nur die Fächer eingesetzt), Linse scannt _v02 |
| W3-R03 | Widerstandsbasis | Raum | welt3/raeume/W3-R03_widerstandsbasis.jpeg + R03b (Fenster offen) + R03c (Fenster offen, Kaffee am Boden) | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_widerstandsbasis_v01 + _schnee, _kaffee, _schnee_kaffee (1280 breit) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_widerstandsbasis_v02 (Türrahmen übermalt, Tasse an der Tischkante) + _schnee (Fenster, Flocken, Schnee auf Kapsel 1–2) + _kaffee (Kaffeespur gemalt) + _schnee_kaffee; Großrechner _v02 |
| W3-R04 | Kühlung (Ende des Lüftungsschachts) | Raum | welt3/raeume/W3-R04_kuehlung.jpeg + W3-R04b_kuehlung_eimer_gekippt.jpeg | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_kuehlung_v01 + _taut (nach dem Eimer) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_kuehlung_v02 + _taut_v02, Lüfter _v02 |
| W3-R05 | Laboreingang | Raum | welt3/raeume/W3-R05_laboreingang.jpeg + W3-R05b_laboreingang_offen.jpeg | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_laboreingang_v01 + _offen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_laboreingang_v02 + _offen_v02 (nur die Tür), Kartenleser _v02 |
| W3-R06 | Stadtstraße | Raum | welt3/raeume/W3-R06_stadtstrasse.jpeg + W3-R06b_stadtstrasse_nacht.jpeg (Panorama 32:9) | Bild da (20.11.), Pixelfassung in welt3/raeume/pixel; Platzierung (Laufline, Passanten, Katze, Autos, Vögel, Klickflächen) in effekte/fertig/W3-R06_platzierung.json | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_stadtstrasse_v02 und _nacht_v02 (eigenes Vollbild), Weckeranzeige schwarz, Nachttisch Tag/Nacht als Vordergrund w3_nachttisch[_nacht]_v02, Wecker und Sprechanlage _v02, Autos auf der Fahrbahn, Max über den Zebrastreifen bis zur Glastür; eingebaut (20.11.): vierte Wolke rechts entfernt (raeume_pixelieren.py, bei Tag und Nacht), Skala 0,8 vorn, Tiefe 0,69, Max an der Glastür 104 px; Nacht nach Pixels Stromkasten (W3_NACHT, bis zum nächsten Aufwachen) |
| W3-R07 | Küche der Orakel-Oma | Raum | welt3/raeume/W3-R07_kueche_orakel.jpeg + W3-R07b_kueche_scherben.jpeg | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_kueche_orakel_v01 + _scherben | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_kueche_orakel_v02 (drittes Glas, Regal verlängert) + _scherben_v02, Eieruhr und Kuckucksuhr _v02 |
| W3-R08 | Büroturm, 50. Stock | Raum | welt3/raeume/W3-R08_buero_50.jpeg | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_buero_50_v01 | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): raeume_v2/W3-R08_buero_50.jpeg → w3_bg_buero_50_v02 (1280 breit, Vorraum mit endlosem Flur), Terminal, Kopierer, Klone hinter dem Fenster _v02 |
| W3-R09 | Testkammer 1 | Raum | welt3/raeume/W3-R09_testkammer_1.jpeg + W3-R09b_testkammer_1_offen.jpeg | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_testkammer_1_v01 + _offen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_testkammer_1_v02 + _offen_v02 |
| W3-R10 | Testkammer 2 | Raum | welt3/raeume/W3-R10_testkammer_2.jpeg + W3-R10b_testkammer_2_laser_harmlos.jpeg | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_testkammer_2_v01 + _laser_gestoert | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_testkammer_2_v02 (Krakel statt Schein-Schrift) + _laser_gestoert_v02 |
| W3-R11 | Testkammer 3 | Raum | welt3/raeume/W3-R11_testkammer_3.jpeg + W3-R11b_testkammer_3_offen.jpeg | gepixelt (`tools/grafik_w3/raeume_pixelieren.py`), w3_bg_testkammer_3_v01 + _offen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_testkammer_3_v02 + _offen_v02 |
| W3-R12 | Kern von M.U.T.T.I. | Raum | welt3/raeume/W3-R12_kern.jpeg; vereist und Sockel leer als Bearbeitung des Grundbilds (Gemini-API), nur die Zelle eingesetzt (zustand_einsetzen.py); Sebastians graue Fassung als W3-R12b_kern_vereist_grau; Code-Sicht W3-R12_kern_code | Bild da (20.11.), Pixelfassungen in welt3/raeume/pixel | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | zweite Fassung 21.11. auf dem Zweig (AP-09): w3_bg_kern_v02 + _vereist_v02 + _sockel_leer_v02 (nur Zelle/Sockel eingesetzt), Lichtband, Flimmern, Kabelpuls _v02; eingebaut (20.11.): Pixelfassungen übernommen (kern_uebernehmen.py), vereist ab W3_ZELLE_KALT, Sockel leer nach R11; Zelle ist im Bild gemalt, das Prop bleibt durchsichtig; M.U.T.T.I. bei [470, 300] noch abnehmen |
| W3-R13 | Code-Sicht | Raum | aus den Hintergründen (`tools/grafik_w3/code_sicht.py`) | grüne Umrisse für Büroturm und Testkammern 1 bis 3 | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Code-Sicht-Bilder aus den _v02-Hintergründen, zweistufige Wahl mit Etiketten (AP-02, `code_sicht_wahl.gd`) |
| W3-F01 | M.U.T.T.I. | Figur | welt3/konzept/W3-F01_mutti.jpeg (+ welt3/konzept/W3-F01b_mutti_aus.jpeg) | Stand-Sprite welt3/stand/mutti (+ mutti_aus).png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | mutti_aus ab Rätsel 10 (AP-05) |
| W3-F02 | Morphäus | Figur | welt3/konzept/W3-F02_morphaeus.jpeg | Stand-Sprite welt3/stand/morphaeus.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Stand wie die Posen, Brille auf der Stirn (AP-06); tritt aus dem Schatten (AP-05) |
| W3-F03 | Orakel-Oma | Figur | welt3/konzept/W3-F03_orakel_oma.jpeg | Stand-Sprite welt3/stand/orakel_oma.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F04 | Agent Schmidt | Figur | welt3/konzept/W3-F04_agent_schmidt.jpeg (+ welt3/konzept/W3-F04b_schmidt_ohne_brille.jpeg) | Stand-Sprite welt3/stand/schmidt (+ schmidt_ohne_brille).png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | ohne dritten Fuß (AP-06); ohne Brille ab Rätsel 6b (AP-05) |
| W3-F05 | Schmidt-Klon | Figur | welt3/konzept/W3-F05_schmidt_klon.jpeg | Stand-Sprite welt3/stand/klon.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | geht zur Treppe ab (AP-05); Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F06 | Roboter-Hausmeister | Figur | welt3/konzept/W3-F06_roboter_hausmeister.jpeg | Stand-Sprite welt3/stand/hausmeister.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Mopp-Kopf am Boden, gelbes Rundauge (AP-06); rollt nach Rätsel 8 davon (B30) |
| W3-F07 | Detektiv Deckert | Figur | welt3/konzept/W3-F07_deckert.jpeg | Stand-Sprite welt3/stand/deckert.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | redet mit Mund (AP-05); Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F08 | Herr Vier | Figur | welt3/konzept/W3-F08_herr_vier.jpeg | Stand-Sprite welt3/stand/herr_vier.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F09 | Kabel-Kalle | Figur | welt3/konzept/W3-F09_kabel_kalle.jpeg | Stand-Sprite welt3/stand/kalle.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F10 | Bernd | Figur | welt3/konzept/W3-F10_bernd.jpeg | Stand-Sprite welt3/stand/bernd.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | schwebt heran und zur Decke (AP-05); Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F11 | Rebellin | Figur | welt3/konzept/W3-F11_rebellin.jpeg | Stand-Sprite welt3/stand/rebellin.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F12 | Rebell | Figur | welt3/konzept/W3-F12_rebell.jpeg | Stand-Sprite welt3/stand/rebell.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F13 | Piepsi | Figur | welt3/konzept/W3-F13_piepsi.jpeg (+ welt3/konzept/W3-F13b_piepsi_rostig.jpeg) | Stand-Sprite welt3/stand/piepsi (+ piepsi_rostig).png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | fährt nach Rätsel 13 Freudenkreise (AP-05) |
| W3-F14 | Opa als Hologramm | Figur | welt3/konzept/W3-F14_opa_hologramm.jpeg | Stand-Sprite welt3/stand/opa_hologramm.png | eingebaut, in main (PR #46) | Hologramm über Piepsi in Rätsel 13 (AP-05) |
| W3-F15 | Weinender Mann | Figur | welt3/konzept/W3-F15_weinender_mann.jpeg | Stand-Sprite welt3/stand/weinender_mann.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F16 | Frau mit Regenschirm | Figur | welt3/konzept/W3-F16_frau_regenschirm.jpeg | Stand-Sprite welt3/stand/frau_regenschirm.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Stand mit geschlossenem Mund, redet mit Mund (AP-06, 1 Gemini-Bild) |
| W3-F17 | Straßenmusiker im Regen | Figur | welt3/konzept/W3-F17_strassenmusiker.jpeg | Stand-Sprite welt3/stand/strassenmusiker.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-F18 | Schwarze Katze | Figur | welt3/konzept/W3-F18_schwarze_katze.jpeg | Stand-Sprite welt3/stand/schwarze_katze.png | eingebaut, in main (PR #43) |  |
| W3-F19 | Max als Ente | Figur | welt3/konzept/W3-F19_max_ente.jpeg | Stand-Sprite welt3/stand/max_ente.png | eingebaut, in main (PR #46) | Ente beim falschen Kabel in Rätsel 7b (AP-05) |
| W3-F20 | Max in der Kapsel | Figur | welt3/konzept/W3-F20_max_kapsel.jpeg (+ welt3/konzept/W3-F20b_max_kapsel_offen.jpeg); zweite Fassung: Gemini-Posenbogen (4 Posen, Deckel offen) → game/grafik/ambiente/w3_kapsel_max_v02.png | Stand-Sprite welt3/stand/max_kapsel (+ max_kapsel_offen).png | eingebaut, in main (PR #46) | ersetzt durch `w3_kapsel_max_v02.png` (Kasten der zweiten Fassung: liegt, sitzt, auf der Kante, leer; `tools/grafik_w3/kapsel_v02.py`, 1 Gemini-Bild); das alte Stand-Sprite zeigt die seitliche Kapsel und wird nicht genutzt |
| W3-F21 | Max in der Pfütze | Figur | welt3/konzept/W3-F21_max_pfuetze.jpeg (+ welt3/konzept/W3-F21b_max_pfuetze_kater_springt.jpeg) | ja: max: pfuetze, pfuetze_sprung (Konzeptblätter F21 und F21b als Bogen, gesten_finale.py) | eingebaut (PR #55) | Ankunft: Max sitzt bis W3_ANK_PIX_0030 in der Pfütze, Pixel springt vor MAX_0040 ab (welt_3.gd) |
| W3-F22 | Passant der Simulation | Figur | welt3/konzept/W3-F22_passant.png | Stand-Sprite welt3/stand/passant.png, Lauf welt3/bewegungen/passant_gehen (Teile-Rig, 8 Bilder) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neue Bahn auf der _v02-Stadtstraße (AP-09) |
| W3-P01 | Max Unterstadt | Posenbogen | welt3/posen/W3-P01_max_unterstadt_b.png | ja: welt3/bewegungen/max_regen_wischen, max_handy, max_stempel_ansehen, max_hexenschuss, max_ruecken_halten (gelegentliche Ruhe-Geste nach dem Hexenschuss) | eingebaut, in main (PR #43) | Hinken mit eigenem Tempo (85 ms, 90 px/s, AP-05) |
| W3-P02 | Max Büroturm | Posenbogen | welt3/posen/W3-P02_max_buero.png | ja: welt3/bewegungen/max_zeitlupe (4 Zwischenposen nach Meshy-Text-zu-Bewegung) | eingebaut, in main (PR #43) |  |
| W3-P03 | Max Welt 3 | Posenbogen | welt3/posen/W3-P03_max_welt3.png | ja: welt3/bewegungen/max_pastille, _schlucken, _code_sicht, _gedankentrick | eingebaut, in main (PR #43) |  |
| W3-P04 | Max Basis | Posenbogen | welt3/posen/W3-P04_max_basis.png (+ _zw) | ja: welt3/bewegungen/max_tasche, _nudeln, _tippen, _hochhalten | eingebaut, in main (PR #43) |  |
| W3-P05 | Max als Ente | Posenbogen | welt3/posen/W3-P05_max_ente.png | ja: welt3/bewegungen/max_ente_watscheln (= W3-B02) | eingebaut, in main (PR #46) | = B02 |
| W3-P06 | Pixel Basis | Posenbogen | welt3/posen/W3-P06_pixel_basis.png | ja: welt3/bewegungen/pixel_kabel, pixel_morse | eingebaut, in main (PR #43) |  |
| W3-P07 | Pixel Basis 2 | Posenbogen | welt3/posen/W3-P07_pixel_basis2.png | ja: welt3/bewegungen/pixel_tasse, _hebel, _schieben | eingebaut, in main (PR #43) | `schieben` zurückgestellt (keine Regie-Stelle, Tasse spielt `tasse`) |
| W3-P08 | Morphäus | Posenbogen | welt3/posen/W3-P08_morphaeus.png + konzept/W3-P08_zusatz_morphaeus_schulterzucken.jpeg | ja: welt3/bewegungen/morphaeus_schild_zeigen, _brille_hochschieben, _haende_falten, _schulterzucken | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P09 | Morphäus 2 | Posenbogen | welt3/posen/W3-P09_morphaeus2.png | ja: welt3/bewegungen/morphaeus_schild_umdrehen, _leere_hand, _kekse_reichen, _fangen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P10 | Orakel-Oma | Posenbogen | welt3/posen/W3-P10_orakel_oma.png (+ _zw) | ja: welt3/bewegungen/orakel_oma_reden, _zum_regal, _stirn, _sparschwein | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P11 | Orakel-Oma Küche | Posenbogen | welt3/posen/W3-P11_orakel_oma2.png (+ _zw) | ja: welt3/bewegungen/orakel_oma_kehren, _ofen, _haende_falten | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P12 | Agent Schmidt | Posenbogen | welt3/posen/W3-P12_schmidt.png (+ _zw) | ja: welt3/bewegungen/schmidt_reden, _stumm, _kopierer, _fliege | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | `fliege` als Warte-Geste (AP-05); Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P13 | Agent Schmidt 2 | Posenbogen | welt3/posen/W3-P13_schmidt2.png (+ _zw) | ja: welt3/bewegungen/schmidt_hausschuh, _brille_ab, _akte | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | nach `brille_ab` bleibt Schmidt ohne Brille (AP-05); Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P14 | Schmidt-Klon | Posenbogen | welt3/posen/W3-P14_klon.png (+ _zw) | ja: welt3/bewegungen/klon_werfen (2 Zwischenposen nach Meshy-Text-zu-Bewegung), _umsehen, _hausschuh | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P15 | Roboter-Hausmeister | Posenbogen | welt3/posen/W3-P15_hausmeister.png (+ _zw) | ja: welt3/bewegungen/hausmeister_reden, _lesen, _verbeugen, _warten | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Mopp in allen Posen gleich herum (AP-06) |
| W3-P16 | Detektiv Deckert | Posenbogen | welt3/posen/W3-P16_deckert.png | ja: welt3/bewegungen/deckert_reden, _notieren, _stempeln | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | talk wieder Mund-Schleife, Armgeste als rede_geste (AP-05); Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P17 | Herr Vier | Posenbogen | welt3/posen/W3-P17_herr_vier.png | ja: welt3/bewegungen/herr_vier_vier_finger, _haende_zeigen, _kochen_strahlend, _schale_hinstellen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P18 | Herr Vier 2 | Posenbogen | welt3/posen/W3-P18_herr_vier2.png | ja: welt3/bewegungen/herr_vier_glueckskeks, _zettel_lesen, _kochen_weinend, _karte_reichen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P19 | Kabel-Kalle | Posenbogen | welt3/posen/W3-P19_kalle.png | ja: welt3/bewegungen/kalle_fluestern, _lachen, _zeigen, _tippen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P20 | Kabel-Kalle 2 | Posenbogen | welt3/posen/W3-P20_kalle2.png (+ _zw) | ja: welt3/bewegungen/kalle_kabel, _entsetzt, _tabelle, _jubel | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P21 | Rebellin | Posenbogen | welt3/posen/W3-P21_rebellin.png | ja: welt3/bewegungen/rebellin_karton, _essen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P22 | Rebell | Posenbogen | welt3/posen/W3-P22_rebell.png | ja: welt3/bewegungen/rebell_essen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P23 | Straßenmusiker | Posenbogen | welt3/posen/W3-P23_strassenmusiker.png | ja: welt3/bewegungen/strassenmusiker_spielen (= W3-B19) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P24 | Weinender Mann | Posenbogen | welt3/posen/W3-P24_weinender_mann.png | ja: welt3/bewegungen/weinender_mann_weinen (= W3-B20) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P25 | Frau mit Regenschirm | Posenbogen | welt3/posen/W3-P25_frau_regenschirm.png | ja: welt3/bewegungen/frau_regenschirm_schimpfen (= W3-B21) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P26 | M.U.T.T.I. | Posenbogen | welt3/posen/W3-P26_mutti.png | ja: welt3/bewegungen/mutti_sprechen, _beleidigt, _herunterfahren | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | nach dem Herunterfahren bleibt sie aus (`mutti_aus`, AP-05) |
| W3-P27 | Bernd | Posenbogen | welt3/posen/W3-P27_bernd.png | ja: welt3/bewegungen/bernd_davonschweben | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-P28 | Piepsi | Posenbogen | welt3/posen/W3-P28_piepsi.png | ja: welt3/bewegungen/piepsi_hochfahren, _piepen | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | `fahren` nach Rätsel 13 (AP-05) |
| W3-P29 | Opa als Hologramm | Posenbogen | welt3/posen/W3-P29_opa_hologramm.png | ja: welt3/bewegungen/opa_hologramm_flehen | eingebaut, in main (PR #46) | Hologramm-Szene in Rätsel 13 (AP-05) |
| W3-P30 | Morphäus 3 | Posenbogen | welt3/posen/zusatz/morphaeus_haelt_kater.png | ja: welt3/bewegungen/morphaeus_kater_halten | eingebaut, auf Zweig (PR #52) | AP-12: Morphäus geht zu Pixel, fängt ihn, Pixel wird ausgeblendet (`welt_3.gd` `_morphaeus_faengt_pixel`); `fangen` dafür zurückgestellt |
| W3-P31 | Max Labor | Posenbogen | welt3/posen/zusatz/max_portalgeraet.png | ja: welt3/bewegungen/max_portalgeraet | eingebaut, in main (PR #43) |  |
| W3-P32 | Detektiv Deckert 2 | Posenbogen | welt3/posen/zusatz/W3-P32_deckert_regen_zaehlen.png | ja: welt3/bewegungen/deckert_regen_zaehlen (Ruhe-Schleife) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-B01 | Schwarze Katze: Zweimal vorbeilaufen | Bewegung | welt3/katze/W3-B01_katze_f1 bis f8 (Gemini gemalt, Beinstellung aus dem Blender-Render) | ja: welt3/bewegungen/schwarze_katze_gehen, 8 Bilder | eingebaut, in main (PR #43) | die Figur `schwarze_katze` läuft per `welt_3.gd`; der Effekt `w3_schwarze_katze_gehen` ist doppelt und zurückgestellt |
| W3-B02 | Max als Ente: Watscheln | Bewegung | posen/W3-P05_max_ente.png | ja: welt3/bewegungen/max_ente_watscheln, 8 Bilder Schleife | eingebaut, in main (PR #46) | Rätsel 7b, falsches Kabel (AP-05) |
| W3-B03 | Pixel: Schacht kriechen | Bewegung | posen/W3-B03_pixel_kriechen.png | ja: welt3/bewegungen/pixel_kriechen, 4 Bilder Schleife | eingebaut, in main (PR #43) |  |
| W3-B04 | Bernd: Beleidigt davonschweben | Bewegung | posen/W3-P27_bernd.png | ja: welt3/bewegungen/bernd_davonschweben, 6 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | auch Heranschweben in Kammer 1 (AP-05) |
| W3-B05 | Piepsi: Hochfahren | Bewegung | posen/W3-P28_piepsi.png | ja: welt3/bewegungen/piepsi_hochfahren, 8 Bilder | eingebaut, in main (PR #43) |  |
| W3-B06 | Piepsi: Piepen | Bewegung | posen/W3-P28_piepsi.png | ja: welt3/bewegungen/piepsi_piepen, 4 Bilder Schleife | eingebaut, in main (PR #43) |  |
| W3-B07 | M.U.T.T.I.: Sprechen | Bewegung | posen/W3-P26_mutti.png | ja: welt3/bewegungen/mutti_sprechen, 4 Bilder Schleife | eingebaut, in main (PR #43) |  |
| W3-B08 | M.U.T.T.I.: Herunterfahren | Bewegung | posen/W3-P26_mutti.png | ja: welt3/bewegungen/mutti_herunterfahren, 8 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | danach Variante `mutti_aus` (AP-05) |
| W3-B09 | Roboter-Hausmeister: Wischen | Bewegung | posen/W3-B09_hausmeister_wischen.png | ja: welt3/bewegungen/hausmeister_wischen, 4 Bilder Schleife | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Mopp am Boden (AP-06) |
| W3-B10 | Agent Schmidt: Kopieren | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum2.py) | ja: effekte/fertig/W3-B10_kopieren (Lage in der JSON) | eingebaut, in main (PR #46) | neu auf dem _v02-Büro (`w3_kopieren_v02`), Kopie geht an ihren Platz (AP-05) |
| W3-B11 | Verwandlung: Effekt | Bewegung | Code (tools/grafik_w3/effekte_code.py) | ja: effekte/fertig/W3-B11_verwandlung, 6 Bilder | eingebaut, in main (PR #46) | Glitch zur Ente und zurück (AP-05) |
| W3-B12 | Portal: Effekt | Bewegung | effekte/W3-B12_portal_inhalt.png | ja: effekte/fertig/W3-B12_portal, 8 Bilder | eingebaut, in main (PR #46) | Portal in Kammer 1, eine Sekunde (AP-05) |
| W3-B13 | Regen: Effekt | Bewegung | Code | ja: effekte/fertig/W3-B13_regen, 4 Bilder, 640×360 kachelbar | eingebaut, in main (PR #43) |  |
| W3-B14 | Schnee: Effekt | Bewegung | Code | ja: effekte/fertig/W3-B14_schnee, 4 Bilder, 640×360 kachelbar | eingebaut, in main (PR #46) | Stadtstraße bei offenem Fenster, Kern bei Lösung B (AP-05) |
| W3-B15 | Hologramm: Effekt | Bewegung | Code | ja: effekte/fertig/W3-B15_hologramm, 6 Bilder | eingebaut, in main (PR #46) | über Piepsi in Rätsel 13 (AP-05) |
| W3-B16 | Unterstadt: Fliegende Autos | Bewegung | effekte/W3-B16_auto.png | ja: effekte/fertig/W3-B16_fliegendes_auto, 6 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neue Bahn (AP-09) |
| W3-B17 | Unterstadt: Nudeltopf dampft | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum.py) | ja: effekte/fertig/W3-B17_nudeltopf_dampf (Lage im Raum in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neue Lage (AP-09) |
| W3-B18 | Unterstadt: Neonschild mit Wackelkontakt | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum.py) | ja: effekte/fertig/W3-B18_neonschild (Lage im Raum in der JSON) | abgedeckt durch Hintergrund oder Code-Effekt | Neonschild flackert als Code-Effekt (`flackern`) auf dem _v02-Bild; die Bildfolge der ersten Fassung ist zurückgestellt |
| W3-B19 | Straßenmusiker: Spielen | Bewegung | posen/W3-P23_strassenmusiker.png | ja: welt3/bewegungen/strassenmusiker_spielen, 11 Bilder Schleife | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-B20 | Weinender Mann: Weinen | Bewegung | posen/W3-P24_weinender_mann.png | ja: welt3/bewegungen/weinender_mann_weinen, 12 Bilder Schleife | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-B21 | Frau mit Regenschirm: Schimpfen | Bewegung | posen/W3-P25_frau_regenschirm.png | ja: welt3/bewegungen/frau_regenschirm_schimpfen, 12 Bilder Schleife | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-B22 | Apothekengasse: Ratte huscht | Bewegung | effekte/W3-B22_ratte.png | ja: effekte/fertig/W3-B22_ratte, 6 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neue Bahn (AP-09) |
| W3-B23 | Apothekengasse: Automat scannt | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum.py) | ja: effekte/fertig/W3-B23_automat_scannt (Lage im Raum in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B24 | Widerstandsbasis: Großrechner | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum.py) | ja: effekte/fertig/W3-B24_grossrechner (Lage im Raum in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B25 | Kühlung: Ventilator | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum.py) | ja: effekte/fertig/W3-B25_ventilator (Lage im Raum in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B26 | Stadtstraße: Vogelschwarm im Takt | Bewegung | effekte/W3-B26_vogel.png | ja: effekte/fertig/W3-B26_vogelschwarm, 6 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neue Bahn (AP-09) |
| W3-B27 | Küche der Orakel-Oma: Eieruhr | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum2.py) | ja: effekte/fertig/W3-B27_eieruhr (Lage in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B28 | Büroturm, 50. Stock: Klone tippen | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum2.py) | ja: effekte/fertig/W3-B28_klone_tippen (hinter der Glasscheibe links) (Lage in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu hinter dem Fenster im Flur (`_v02`, AP-09) |
| W3-B29 | Kern von M.U.T.T.I.: Lichtband | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum4.py) | ja: effekte/fertig/W3-B29_kern_lichtband, 8 Bilder (Lage in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B30 | Roboter-Hausmeister: Rollen | Bewegung | Code aus dem Stand-Sprite | ja: effekte/fertig/W3-B30_hausmeister_rollen, 6 Bilder; neu 21.11. aus dem korrigierten Stand (`hausmeister_rollen.py`) | eingebaut, in main (PR #46) | neu aus Bild 0 des korrigierten Hausmeister-Blatts (Mopp am Boden, Figurengröße; `tools/grafik_w3/hausmeister_rollen.py`), rollt nach Rätsel 8 davon |
| W3-B31 | Roboter-Hausmeister: Arm drehen | Bewegung | posen/W3-B31_hausmeister_arm.png (Meshy) | ja: welt3/bewegungen/hausmeister_arm_drehen, 6 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Mopp richtig herum (AP-06) |
| W3-B32 | Piepsi: Drucken | Bewegung | posen/W3-B32_piepsi_drucken.png | ja: welt3/bewegungen/piepsi_drucken, 6 Bilder | eingebaut, in main (PR #43) |  |
| W3-B33 | Pastillenautomat: Fächer öffnen | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum.py) | ja: effekte/fertig/W3-B33_faecher_oeffnen (Lage im Raum in der JSON) | eingebaut, in main (PR #46) | `w3_faecher_oeffnen_v02`, letztes Bild hält bis zum Hintergrundwechsel (AP-05) |
| W3-B34 | Glastür Büroturm: Reden | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum4.py) | ja: effekte/fertig/W3-B34_glastuer_redet (+ _nacht), 4 Bilder (Lage in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild, Tag und Nacht (`_v02`, AP-09) |
| W3-B35 | Bürokopierer: Rattern | Bewegung | Code aus dem pixelierten Raum (tools/grafik_w3/effekte_raum2.py) | ja: effekte/fertig/W3-B35_kopierer (Lage in der JSON) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B36 | Testkammer 3: Tür und Lautsprecher | Bewegung | Code auf dem v02-Hintergrund (tools/nacharbeit/lautsprecher_schmollt.py) | ja: ambiente/w3_lautsprecher_schmollt.png | eingebaut (PR #55) | schmollender Lautsprecher zur Zeile `KAM3_MUT_0130`: Brauen und Schmollmund leuchten im Gitter, kleines Hmpf-Wölkchen (Effekte.BILDER); Beleg `prio1/w3_lautsprecher_schmollt.gif` |
| W3-B37 | Piepsi: Fahren | Bewegung | Code aus dem Stand-Sprite | ja: welt3/bewegungen/piepsi_fahren, 4 Bilder Schleife | eingebaut, in main (PR #46) | nach Rätsel 13 (AP-05) |
| W3-B38 | Küche der Orakel-Oma: Küchenradio spricht | Bewegung | Code (effekte_raum3.py) | ja: effekte/fertig/W3-B38_kuechenradio | eingebaut, in main (PR #46) | `_v02` und `_r4_v02`, spricht mit Radio und Pixel (AP-05) |
| W3-B39 | Küche der Orakel-Oma: Kuckucksuhr ruft | Bewegung | Code | ja: effekte/fertig/W3-B39_kuckucksuhr | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild, Kuckuck mit Sprechblase (AP-07) |
| W3-B40 | Laboreingang: Kartenleser blinkt | Bewegung | Code | ja: effekte/fertig/W3-B40_kartenleser | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B41 | Testkammer 1: Lautsprecher spricht | Bewegung | Code | ja: effekte/fertig/W3-B41_lautsprecher_kammer1 | eingebaut, in main (PR #46) | `_v02`, spricht mit M.U.T.T.I. und Pixel (AP-05) |
| W3-B42 | Testkammer 2: Lautsprecher spricht | Bewegung | Code | ja: effekte/fertig/W3-B42_lautsprecher_kammer2 | eingebaut, in main (PR #46) | `_v02`, spricht mit M.U.T.T.I. und Pixel (AP-05) |
| W3-B43 | Testkammer 3: Lautsprecher spricht | Bewegung | Code | ja: effekte/fertig/W3-B43_lautsprecher_kammer3 | eingebaut, in main (PR #46) | `_v02`, spricht mit M.U.T.T.I. und Pixel (AP-05) |
| W3-B44 | Testkammer 3: Tür redet | Bewegung | Code | ja: effekte/fertig/W3-B44_tuer_kammer3_redet | eingebaut, in main (PR #46) | `_v02`, spricht bis Rätsel 9d (AP-05) |
| W3-B45 | Max: Verwandlung in die Ente | Bewegung | Code | ja: effekte/fertig/W3-B45_verwandlung_figur | eingebaut, in main (PR #46) | Glitch zur Ente (AP-05) |
| W3-B46 | Büroturm, 50. Stock: Terminal spricht | Bewegung | Code (effekte_raum3.py) | ja: effekte/fertig/W3-B46_terminal_buero | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B47 | Detektiv Deckert: zur Seite treten | Bewegung | Meshy Text zu Bewegung + Halbpose (posen/halb/deckert_seitschritt_a.png) | ja: welt3/bewegungen/deckert_seitschritt | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Gesten auf der Fußlinie des Stands (AP-06) |
| W3-B48 | Max: in der Kapsel aufsetzen und aussteigen | Bewegung | Meshy Text zu Bewegung + Kapselbilder (stand/max_kapsel_liegt_offen, _halb, _beine_raus, kapsel_leer_offen) + Halbpose | ja: welt3/bewegungen/max_kapsel_aufstehen (Kapsel), max_kapsel_aussteigen (Figur) | eingebaut, in main (PR #46) | beim Aufwachen über `w3_kapsel_max_v02.png` (liegt, setzt sich auf, Kante), danach `kapsel_aussteigen`; die Bildfolge `kapsel_aufstehen` mit der seitlichen Kapsel ist zurückgestellt |
| W3-B49 | Max: sich in die Kapsel legen (Rätsel 9) | Bewegung | wie W3-B48, rückwärts, am Ende Deckel zu (max_kapsel) | ja: welt3/bewegungen/max_kapsel_einsteigen (Figur), max_kapsel_hinlegen (Kapsel) | eingebaut, in main (PR #46) | `kapsel_einsteigen`, danach `w3_kapsel_max_v02.png` rückwärts; `kapsel_hinlegen` zurückgestellt |
| W3-B50 | Stadtstraße: Radiowecker 5:59 (Doppelpunkt blinkt) | Bewegung | Code (effekte_raum4.py), eigene 3×5-Ziffern | ja: effekte/fertig/W3-B50_radiowecker_559 (+ _nacht) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild, Tag und Nacht (`_v02`, AP-09) |
| W3-B51 | Stadtstraße: Radiowecker klingelt 6:00 | Bewegung | Code (effekte_raum4.py) | ja: effekte/fertig/W3-B51_radiowecker_klingelt (+ _nacht), 6 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild, Tag und Nacht (`_v02`, AP-09) |
| W3-B52 | Kern: Hitzeflimmern über der Zelle | Bewegung | Code (effekte_raum4.py) | ja: effekte/fertig/W3-B52_kern_hitzeflimmern, 4 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B53 | Kern: Kabel pulsieren orange | Bewegung | Code (effekte_raum4.py) | ja: effekte/fertig/W3-B53_kern_kabel_puls, 6 Bilder | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | neu auf dem _v02-Bild (`_v02`, AP-09) |
| W3-B54 | Stadtstraße: rote Autos fahren im Takt | Bewegung | effekte/W3-B54_auto_seite.png (Gemini-API) + effekte_auto_takt.py | ja: effekte/fertig/W3-B54_auto_im_takt, 4 Bilder (drei Kopien, Takt in der Platzierung) | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | ohne waagrechten Strich, auf der gemalten Fahrbahn (AP-06, AP-09) |
| W3-G01 | Verwandlung (2×4) | Gegenstände | welt3/gegenstaende/W3-G01_verwandlung.png (Gemini-API) | ja: welt3/gegenstaende/sprites/inventar: rezeptkarte(_glueckskeks), schmidts_akte(_ordner), zugangskarte(_code_schluessel), omas_kekse_hundekuchen | eingebaut, in main (PR #43) |  |
| W3-G02 | Kekse-Zustände (1×2) | Gegenstände | welt3/gegenstaende/W3-G02_kekse.png (Gemini-API) | ja: welt3/gegenstaende/sprites/inventar: omas_kekse, omas_kekse_ofenwarm | eingebaut, in main (PR #43) |  |
| W3-G03 | Unterstadt (2×3) | Gegenstände | welt3/gegenstaende/W3-G03_unterstadt.png (Gemini-API) | ja: welt3/gegenstaende/sprites/inventar: rote_/blaue_pastille, kaffeetasse, telefonbuchseite, farbcode_zettel, morse_tabelle | eingebaut, in main (PR #43) |  |
| W3-G04 | Labor (1×5) | Gegenstände | welt3/gegenstaende/W3-G04_labor.png (Gemini-API) | ja: welt3/gegenstaende/sprites/inventar: portalgeraet, gummihuhn(_toedlich), energiezelle(_vereist) | eingebaut, in main (PR #43) |  |
| W3-G05 | Omas Sparschwein (1×3, Szenen-Sprites für Rätsel 4, kein Inventar) | Gegenstände | welt3/gegenstaende/W3-G05_G06_sparschwein_locher.png (Gemini-API) | ja: welt3/gegenstaende/sprites/szene: sparschwein, rezeptrolle, scherben | abgedeckt durch Hintergrund oder Code-Effekt | Sparschwein im Küchenbild gemalt, ab Rätsel 4 Scherben-Variante des Hintergrunds; Rezeptrolle als eigenes Sprite nicht genutzt |
| W3-G06 | Locher (1×2, Szenen-Sprites für das Zeitlupen-Ausweichen im Büroturm, kein Inventar) | Gegenstände | welt3/gegenstaende/W3-G05_G06_sparschwein_locher.png (Gemini-API) | ja: props/w3_locher.png von Hand (tools/nacharbeit/locher.py), Konfetti im Code | eingebaut (PR #55) | Locher segelt in Zeitlupe über Max, Konfetti-Spur (welt_3.gd, _locher_fliegt) |
| W3-G07 | Deko Welt 3 (3×3) | Gegenstände | welt3/gegenstaende/W3-G07_deko.png (Gemini-API) | ja: welt3/gegenstaende/sprites/szene: gabel, pizzakartons, kuchen, pinnwand, origami_einhorn, handtuch, synthesizer, grossrechner, kuckucksuhr | abgedeckt durch Hintergrund oder Code-Effekt | Deko ist in den _v02-Hintergründen gemalt |
| W3-N01 | Telefonbuchseite (Rätsel 8) | Nahansicht | welt3/nahansichten/W3-N01_*.png (Sebastian, Gemini, 20.11.; Schrift perspektivisch mit tools/nahansichten_welt3_schrift.py, Entwürfe in nahansichten/v1) | ja: welt3/nahansichten/fertig/telefonbuchseite.png und _en.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Fassung 3 mit eigener Pixelschrift ohne Verzerrung (AP-08) |
| W3-N02 | Akte (Regel 1) | Nahansicht | welt3/nahansichten/W3-N02_*.png (Sebastian, Gemini, 20.11.; Schrift perspektivisch mit tools/nahansichten_welt3_schrift.py, Entwürfe in nahansichten/v1) | ja: welt3/nahansichten/fertig/schmidts_akte.png und _en.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Fassung 3 mit eigener Pixelschrift ohne Verzerrung (AP-08) |
| W3-N03 | Kochbuch (Regel 2) | Nahansicht | welt3/nahansichten/W3-N03_*.png (Sebastian, Gemini, 20.11.; Schrift perspektivisch mit tools/nahansichten_welt3_schrift.py, Entwürfe in nahansichten/v1) | ja: welt3/nahansichten/fertig/kochbuch.png und _en.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Fassung 3 mit eigener Pixelschrift ohne Verzerrung (AP-08) |
| W3-N04 | Kritzelei (Regel 3) | Nahansicht | welt3/nahansichten/W3-N04_*.png (Sebastian, Gemini, 20.11.; Schrift perspektivisch mit tools/nahansichten_welt3_schrift.py, Entwürfe in nahansichten/v1) | ja: welt3/nahansichten/fertig/kritzelei_kammer_2.png und _en.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Fassung 3 mit eigener Pixelschrift ohne Verzerrung (AP-08) |
| W3-N05 | Morse-Tabelle (Rätsel 13) | Nahansicht | welt3/nahansichten/W3-N05_*.png (Sebastian, Gemini, 20.11.; Schrift perspektivisch mit tools/nahansichten_welt3_schrift.py, Entwürfe in nahansichten/v1) | ja: welt3/nahansichten/fertig/morse_tabelle.png und _en.png | eingebaut, in main (PR #43), Nacharbeit in main (PR #46) | Fassung 3 mit eigener Pixelschrift ohne Verzerrung (AP-08) |
| W3-B47 | M.U.T.T.I.: Dampfseufzer | Effekt | quellen_031220/nacharbeit/W3-B47_dampfseufzer.png | ja: ambiente/w3_dampfseufzer.png | eingebaut (PR #55) | am Halsgelenk zur Zeile W3_KERN_NAR_0210 (effekte.gd) |

## Welt 4

Angelegt am 26. November 2026 aus `fertige-prompts/welt-4.md` (138 IDs, noch kein Bild erzeugt, Zweig `claude/project-thread-pmnx1g`). Rohbau aller Räume unter `docs/grafik/skizzen/welt-4/rohbau/`. Nach jeder Runde hier nachführen (Quelle, gebaut, im Spiel, offen), keine weiteren Offen-Listen.

**Stand 27. November 2026 (Zweig `claude/project-thread-pmnx1g`, PR #48):** Alle Räume, Gegenstände und Nahansichten aus Gemini (Rohbau, Notiz und Skizze als Vorlage; Nahansichten mit ihrem Raum als Stilvorlage). Räume gepixelt mit `tools/grafik_w4/raeume_pixelieren.py` (Zustände nur an der geänderten Stelle eingesetzt), Layout `tools/layout/welt-4.yaml` auf die Bilder gemessen, Nahansichten mit Schrift aus `tools/nahansichten_welt4_schrift.py`. Figuren (27.11. abends): alle 30 Konzeptblätter von Sebastian als Stand-Sprites, 28 davon im Spiel (zweite Posen als Bildvariante je Raum oder Rätselstand: Fledermann kopfüber in Kapitolis, Vater auf der Kiste, Löwe mit Krone, Gepard liegt). Reden und Ruhe (27.11. nachts, `tools/grafik_w4/reden_ruhe.py`): alle 30 Figuren atmen und reden, Menschen und Hyäne/Löwe mit Mund, übrige Tiere mit Kopfnicken, Flimmer/Geist/Flamingos schweben, Fledermann kopfüber pendelt; Siegfried gähnt in der Ruhe-Schleife. Läufe, Posenbögen und Bewegungen sind noch offen.

| Status | Anzahl |
| --- | --- |
| eingebaut auf Zweig (PR #48) | 22 |
| Figur eingebaut auf Zweig, Stand mit Ruhe und Reden (Lauf, Gesten offen) | 28 |
| Bild fertig, noch nicht im Spiel | 8 |
| offen | 80 |
| **gesamt** | **138** |

| ID | Titel | Art | Quelle (Bogen/Bild) | Bewegung gebaut | im Spiel | offen: Grund, wer erledigt |
| --- | --- | --- | --- | --- | --- | --- |
| W4-R01 | Testbild | Raum | Welt 4/Hintergründe/korrigiert/W4-R01_testbild_a/b/c (Gemini, 27.11.) | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_testbild_v01, _geordnet (R1), _graustufen | eingebaut auf Zweig (PR #48) | _graustufen noch ohne Verwendung im Spiel |
| W4-R02 | Rauschen zwischen den Sendern | Raum | Welt 4/Hintergründe/korrigiert/W4-R02_rauschen | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_rauschen_v01 | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R03 | Glücksrad-Studio | Raum | Welt 4/Hintergründe/korrigiert/W4-R03_gluecksrad | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_gluecksrad_v01 | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R04 | Sitcom-Küche | Raum | Welt 4/Hintergründe/korrigiert/W4-R04_sitcom_kueche_a/b/c (Gemini, 27.11.) | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_sitcom_kueche_v01, _scherben (R3), _tuer_weg (R6), _scherben_tuer_weg | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R05 | Savanne | Raum | Welt 4/Hintergründe/korrigiert/W4-R05_savanne | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_savanne_v01 | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R06 | Musikvideo-Friedhof | Raum | Welt 4/Hintergründe/korrigiert/W4-R06_friedhof_a/b/c | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_friedhof_v01, _graeber_offen (W4_ZOMBIES_START), _tor_offen (R5b) | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R07 | Spukhaus, Keller | Raum | Welt 4/Hintergründe/korrigiert/W4-R07_spukhaus_keller_a/b | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_spukhaus_keller_v01, _sitcomtuer (R6) | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R08 | Spukhaus, Halle | Raum | Welt 4/Hintergründe/korrigiert/W4-R08_spukhaus_halle_a/b | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_spukhaus_halle_v01, Lichterkette als Ambiente w4_lichterkette_v01 (2 Bilder) | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R09 | Kapitolis | Raum | Welt 4/Hintergründe/korrigiert/W4-R09_kapitolis_a/b | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_kapitolis_v01 (ohne Amboss), Amboss als Prop | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R10 | Fondue-Fabrik | Raum | Welt 4/Hintergründe/korrigiert/W4-R10_fondue_fabrik_a/b | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_fondue_fabrik_v01, _offen (R10c) | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R11 | Werbespot-Set | Raum | Welt 4/Hintergründe/korrigiert/W4-R11_werbespot_set_a/b | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_werbespot_set_v01, _leer (R11c) | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R12 | Empfang | Raum | Welt 4/Hintergründe/korrigiert/W4-R12_empfang (Panorama 32:9) | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_empfang_v01 (1280 breit) | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R13 | Zappmanns Studio | Raum | Welt 4/Hintergründe/korrigiert/W4-R13_zappmanns_studio_a/b/c | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_zappmanns_studio_v01, _applaus_aus, _quote_rot und beides (Kampf) | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-R14 | Zappmanns erste Kindersendung | Raum | Welt 4/Hintergründe/korrigiert/W4-R14_kindersendung | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_kindersendung_v01 | eingebaut (PR #55) | Bild-in-Bild beim Archivband (W4_STUD_NAR_0230 bis 0260, welt_4.gd `_archivband_bild`), davor der junge Zappmann mit Handpuppe (04.12.) |
| W4-R15 | Kellerarchiv | Raum | Welt 4/Hintergründe/korrigiert/W4-R15_kellerarchiv | gepixelt (`tools/grafik_w4/raeume_pixelieren.py`): w4_bg_kellerarchiv_v01, Archivband als Prop ausgeschnitten | eingebaut auf Zweig (PR #48) | Figuren fehlen noch; Skala und Laufbereich im Spiel anspielen |
| W4-F01 | Gerd Glück | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F02 | Trödel-Experte | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F03 | Flimmer | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F04 | Max auf dem Testbild | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut (PR #55) | Bildvariante max_testbild (liegt) bei der Ankunft bis W4_TEST_PIX_0020, Pixel sitzt auf der Brust und springt ab (welt_4.gd `_ankunft_liegen`, 04.12.) |
| W4-F05 | Sitcom-Vater | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F06 | Sitcom-Mutter | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F07 | Sitcom-Sohn | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F08 | Kommissar | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F09 | Erzähler | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F10 | Löwe | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F11 | Hyäne | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F12 | Gepard | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F13 | Geier | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F14 | Nashorn | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F15 | Flamingo | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F16 | Zombie | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F17 | Zombie im Grab | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F18 | Geist | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F19 | FBI-Agent | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F20 | Super-Siegfried | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F21 | Fledermann | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F22 | Wonder-Wilma | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F23 | Dr. Werbepause | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F24 | Fabrikarbeiter | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F25 | Empfangsdame | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F26 | Sicherheitsmann | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F27 | Zappmann | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F28 | Junger Zappmann | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F29 | Wettkandidat | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | eingebaut auf Zweig (PR #48), Stand mit Ruhe und Reden | Lauf und Gesten fehlen noch |
| W4-F30 | Max als Käsemann | Figur | Welt 4/Figuren/ (Gemini, 27.11.; Zuordnung in `tools/grafik_w4/figuren_stand.py`) | Stand-Sprite (`tools/grafik_w4/figuren_stand.py`), zweite Posen als Bildvariante | – | Stand fertig; Käsemann nur im Comic-Kanal (Entscheidungen, W4_FERN_MAX_0280), Einbau mit Reden und Wurf |
| W4-P01 | Max Fernbedienung | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P02 | Max Lichtröhre | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P03 | Max Fabrik | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P04 | Käsemann | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P05 | Pixel Welt 4 | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P06 | Gerd Glück | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P07 | Gerd Glück 2 | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P08 | Trödel-Experte | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P09 | Sitcom-Vater | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P10 | Sitcom-Vater 2 | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P11 | Sitcom-Mutter | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P12 | Sitcom-Sohn | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P13 | Kommissar | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P14 | Kommissar 2 | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P15 | Erzähler | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P16 | FBI-Agent | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P17 | Super-Siegfried | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P18 | Fledermann | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P19 | Wonder-Wilma | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P20 | Dr. Werbepause | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P21 | Dr. Werbepause 2 | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P22 | Fabrikarbeiter | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P23 | Empfangsdame | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P24 | Sicherheitsmann | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P25 | Zappmann | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P26 | Zappmann 2 | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P27 | Zappmann 3 | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P28 | Junger Zappmann | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-P29 | Wettkandidat | Posenbogen | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B01 | Flimmer: Flackern | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B02 | Flimmer: Aus dem Rauschen ploppen | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B03 | Flimmer: Kichern | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B04 | Gepard: Sprinten und umfallen | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B05 | Hyäne: Lachen, Krone fällt | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B06 | Hyäne: Lachend abgeführt | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B07 | Löwe: Schmollen | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B08 | Löwe: Sprung und Krone | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B09 | Geier: Eincremen | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B10 | Nashorn: Schnarchen | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B11 | Flamingo: Tuscheln | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B12 | Zombies: Aufstehen aus dem Grab | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B13 | Geister: Vorbeischweben | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B14 | Geister: Erschrecken und fliehen | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B15 | Pixel: Sternchen nach dem Amboss | Bewegung | – | – | – | Claude (Meshy oder Gemini-API), nach dem Konzeptblatt |
| W4-B16 | Glücksrad: Rad dreht | Bewegung | – | Code: Raum-Effekt (ausschnitt, regen, blinzeln) | eingebaut (PR #55) | Rad aus dem Hintergrund dreht, solange Gerd redet (tools/layout/welt-4.yaml effekte, cq_raum.gd, 04.12.) |
| W4-B17 | Glücksrad-Studio: Preis-Podest dreht | Bewegung | quellen_031220/welt4/effekte/W4-B17_podest.png | – | nicht eingebaut | Bilder des Bogens unterschiedlich groß, das Podest springt; bleibt gemalt, bis Aseprite-Durchgang |
| W4-B18 | Sitcom-Küche: Fondue-Topf blubbert | Bewegung | quellen_031220/welt4/effekte/W4-B18_fonduetopf.png | w4_fonduetopf (4 Bilder) | eingebaut (PR #55) | Schleife über dem gemalten Topf (welt-4.yaml effekte) |
| W4-B19 | Sitcom-Küche: Lachkonserve wackelt | Bewegung | Prop aus W4-G10 | w4_lachkonserve_wackelt (6 Bilder, tools/nacharbeit/lachkonserve_wackelt.py) | eingebaut (PR #55) | Einmal-Effekt bei W4_SIT_MAX_0030 über der Maschine (CQEffekte.BILDER) |
| W4-B20 | Sitcom-Küche: Keksdose zerspringt | Bewegung | quellen_031220/welt4/effekte/W4-B20_keksdose.png | w4_keksdose | eingebaut (PR #55) | Einmal-Effekt bei W4_SIT_NAR_0580 (CQEffekte.BILDER) |
| W4-B21 | Savanne: Regenwolke über dem Schlagzeug | Bewegung | – | Code: Raum-Effekt (ausschnitt, regen, blinzeln) | eingebaut (PR #55) | Tropfen fallen unter der gemalten Wolke (tools/layout/welt-4.yaml effekte, cq_raum.gd, 04.12.) |
| W4-B22 | Savanne: Krabbelkiste | Bewegung | – | Code: Raum-Effekt (ausschnitt, regen, blinzeln) | eingebaut (PR #55) | Kiste rumort ab und zu (tools/layout/welt-4.yaml effekte, cq_raum.gd, 04.12.) |
| W4-B23 | Musikvideo-Friedhof: Leuchtfliesen | Bewegung | quellen_031220/welt4/effekte/W4-B23_leuchtfliesen.png | w4_leuchtfliesen (4 Bilder) | eingebaut (PR #55) | Schleife über der gemalten Tanzfläche |
| W4-B24 | Musikvideo-Friedhof: Discokugel | Bewegung | quellen_031220/welt4/effekte/W4-B24_discokugel.png | w4_discokugel (4 Bilder) | eingebaut (PR #55) | Schleife |
| W4-B25 | Musikvideo-Friedhof: Hände winken | Bewegung | quellen_031220/welt4/effekte/W4-B25_haende_winken.png (Gemini, 04.12.) | w4_haende_winken (4 Bilder) | eingebaut (PR #55) | Fünf Zombiehände winken versetzt über den gemalten (welt-4.yaml effekte) |
| W4-B26 | Musikvideo-Friedhof: Tor schwingt auf | Bewegung | quellen_031220/welt4/effekte/W4-B26_tor.png | – | nicht eingebaut | Tor im Bogen höher und schmaler als das gemalte, Pfeiler doppelt; der Hintergrund wechselt ohnehin auf _tor_offen |
| W4-B27 | Spukhaus, Keller: Röhrenfernseher | Bewegung | quellen_031220/welt4/effekte/W4-B27_roehrenfernseher.png | w4_roehrenfernseher (4 Bilder) | eingebaut (PR #55) | Schleife, Rauschen |
| W4-B28 | Spukhaus, Keller: Ketten fallen | Bewegung | quellen_031220/welt4/effekte/W4-B28_ketten.png | w4_ketten | eingebaut (PR #55) | Einmal-Effekt bei W4_KELL_NAR_0270 |
| W4-B29 | Kapitolis: Amboss fällt | Bewegung | quellen_031220/welt4/effekte/W4-B29_amboss.png | w4_amboss | eingebaut (PR #55) | Einmal-Effekt bei W4_KAPI_NAR_0050 (auf Pixel) und W4_WERB_NAR_0230 |
| W4-B30 | Fondue-Fabrik: Käse blubbert | Bewegung | quellen_031220/welt4/effekte/W4-B30_kaese_blubbert.png | w4_kaese_blubbert (4 Bilder, nur Oberteil) | eingebaut (PR #55) | Schleife in beiden offenen Bottichen |
| W4-B31 | Fondue-Fabrik: Laufband | Bewegung | Raumbild (Gemini-Band vom 04.12. passte nicht zum Knick) | ja: ambiente/w4_laufband.png (tools/nacharbeit/laufband.py) | eingebaut (PR #55) | Aseprite-Durchgang 4.12.: das gemalte Band bleibt, seine Vorderkante läuft (Glieder wandern, fünf Rollen drehen sich), 8 Bilder |
| W4-B32 | Fondue-Fabrik: Deckel springt auf | Bewegung | quellen_031220/welt4/effekte/W4-B32_deckel.png | w4_deckel | eingebaut (PR #55) | Einmal-Effekt bei W4_FABR_NAR_0270 (SPLASH) |
| W4-B33 | Fondue-Fabrik: Käse-Platsch | Bewegung | quellen_031220/welt4/effekte/W4-B33_kaese_platsch.png (Gemini, 04.12.) | w4_kaese_platsch (6 Bilder) | eingebaut (PR #55) | Einmal-Effekt bei W4_FABR_MAX_0280 über dem Bottich (CQEffekte.BILDER) |
| W4-B34 | Werbespot-Set: Couch-Magnet brummt | Bewegung | – | Code: Raum-Effekt ausschnitt/brummen | eingebaut (PR #55) | Der gemalte Magnet zittert, bis das Set leer ist (tools/layout/welt-4.yaml, 04.12.) |
| W4-B35 | Werbespot-Set: Stinkwolke | Bewegung | quellen_031220/welt4/effekte/W4-B35_stinkwolke.png | w4_stinkwolke | eingebaut (PR #55) | Einmal-Effekt bei W4_WERB_NAR_0200 |
| W4-B36 | Empfang: Monitor am Tresen | Bewegung | quellen_031220/welt4/effekte/W4-B36_monitor.png | w4_monitor (4 Bilder) | eingebaut (PR #55) | Schleife |
| W4-B37 | Zappmanns Studio: Monitorwand | Bewegung | quellen_031220/welt4/effekte/W4-B37_monitorwand.png | – | abgedeckt durch andere Grafik | Bogen hat zwei Reihen Monitore, die gemalte Wand drei; die Wand bleibt gemalt |
| W4-B38 | Zappmanns Studio: Band klatscht | Bewegung | quellen_031220/welt4/effekte/W4-B38_band_klatscht.png (Gemini, 04.12.) | – | bewusst zurückgestellt | Die gemalte Band steht hinter Quotenanzeige und Kamera; ein Bild darüber würde beide verdecken, und die Bilder des Bogens springen gegeneinander |
| W4-B39 | Zappmanns Studio: Quote fällt | Bewegung | quellen_031220/welt4/effekte/W4-B39_quote.png | w4_quote | eingebaut (PR #55) | Einmal-Effekt bei W4_STUD_NAR_0330 über der gemalten Anzeige |
| W4-B40 | Max: Comic-Look-Wechsel | Bewegung | Shader statt Bildfolge (game/shader/comic_wechsel.gdshader) | ja: Welle aus Rasterpunkten und Tuschestrichen | eingebaut (PR #55) | beim ersten Betreten des Comic-Kanals (welt_4.gd `_comic_welle`); darunter schaltet der Figuren-Shader um (W4-G7). Beleg `prio1/w4_comic_welle.gif` |
| W4-B41 | Umschalten: Effekt | Bewegung | – | Code: shader/tv_stoerung.gdshader | eingebaut (PR #55) | Zeilen reißen aus, Rauschen, Balken rollt (welt_4.gd `_tv_effekt`, 04.12.; bei „Flackern reduzieren“ ohne Rauschen) |
| W4-B42 | Pause: Effekt | Bewegung | – | Code: shader/tv_stoerung.gdshader | eingebaut (PR #55) | Störband unten, Anzeige „II“ (welt_4.gd `_tv_effekt`, 04.12.; bei „Flackern reduzieren“ ohne Rauschen) |
| W4-B43 | Rückspulen: Effekt | Bewegung | – | Code: shader/tv_stoerung.gdshader | eingebaut (PR #55) | Spurbänder laufen hoch, Anzeige „<<“ (welt_4.gd `_tv_effekt`, 04.12.; bei „Flackern reduzieren“ ohne Rauschen) |
| W4-B44 | Stumm: Effekt | Bewegung | quellen_031220/welt4/effekte/W4-B44_stumm.png | w4_stumm | eingebaut (PR #55) | Einmal-Effekt bei W4_STUD_NAR_0280 |
| W4-B45 | Sendersuchlauf: Effekt | Bewegung | – | Code: shader/tv_stoerung.gdshader | eingebaut (PR #55) | Bild rollt und rauscht, Kanalnummer zählt hoch (welt_4.gd `_tv_effekt`, 04.12.; bei „Flackern reduzieren“ ohne Rauschen) |
| W4-B46 | Kanal 999: Senderanzeige | Bewegung | – | Code: shader/tv_stoerung.gdshader | eingebaut (PR #55) | Anzeige „CH 999“ beim Sprung in die Senderzentrale (welt_4.gd `_tv_effekt`, 04.12.; bei „Flackern reduzieren“ ohne Rauschen) |
| W4-B47 | Lampenflackern: Effekt | Bewegung | quellen_031220/welt4/effekte/W4-B47_lampenflackern.png | w4_lampenflackern (4 Bilder) | eingebaut (PR #55) | Glühbirne im Spukhaus-Keller flackert (Schleife) |
| W4-B48 | WRRUMM-Blase: Effekt | Bewegung | quellen_031220/welt4/effekte/W4-B48_wrrumm.png | w4_wrrumm | eingebaut (PR #55) | Einmal-Effekt bei W4_STUD_NAR_0360 |
| W4-B49 | Testbild: Balken rasten ein | Bewegung | – | Code: minispiel_balken.gd `_einrasten`, `_glitzern` | eingebaut (PR #55) | Getauschte Balken federn an ihren Platz, beim Lösen laufen Funken über die Kanten (04.12.) |
| W4-B50 | Rauschen: Geisterbilder | Bewegung | – | Code: Raum-Effekt ausschnitt/stoerung | eingebaut (PR #55) | Die gemalten Geisterbilder flackern ab und zu mit springenden Zeilen (tools/layout/welt-4.yaml, cq_raum.gd, 04.12.) |
| W4-B51 | Müllpresse: Wände rücken, Auge blinzelt | Bewegung | – | Code: Raum-Effekt (ausschnitt, regen, blinzeln) | eingebaut (PR #55) | Presse ruckt ab und zu, das Auge auf dem Stiel blinzelt (tools/layout/welt-4.yaml effekte, cq_raum.gd, 04.12.) |
| W4-G01 | Tasten-Symbole (2×3, 32×32) | Gegenstände | Welt 4/Gegenstände/W4-G01_*.png (Gemini, 27.11.) | ja: taste_umschalten, _pause, _rueckspulen, _stumm, _untertitel, _sendersuchlauf (Icons 36 px), Props taste_stumm und taste_sendersuchlauf | eingebaut auf Zweig (PR #48) |  |
| W4-G02 | Splitscreen-Adapter (1×1) | Gegenstände | Welt 4/Gegenstände/W4-G02_*.png (Gemini, 27.11.) | ja: splitscreen_adapter | eingebaut auf Zweig (PR #48) |  |
| W4-G03 | Genre-Ketten (2×3) | Gegenstände | Welt 4/Gegenstände/W4-G03_*.png (Gemini, 27.11.) | ja: bananenschale (frisch, faulig, stinkbombe), fondue_kaese (normal, leuchtend, wunderkaese), bettlaken (bettlaken, superhelden_anzug), dazu Props | eingebaut auf Zweig (PR #48) |  |
| W4-G04 | Sender (2×2) | Gegenstände | Welt 4/Gegenstände/W4-G04_*.png (Gemini, 27.11.) | ja: programmzeitschrift (Icon) | eingebaut auf Zweig (PR #48) |  |
| W4-G05 | Comic-Panels (1×4, Sortier-Bildschirm, kein Inventar) | Gegenstände | tools/nacharbeit/quellen/W4-G05_comic_panels.png (Gemini, 27.11.) | ja: ambiente/w4_comic_panels.png (tools/nacharbeit/comic_panels.py) | eingebaut (PR #55) | Sortier-Bildschirm oberflaeche/minispiel_panels.gd: Panels gemischt oben, Klick legt sie unten der Reihe nach, Klick auf einen Platz nimmt zurück (04.12.) |
| W4-G06 | Drehbuch (1×1) | Gegenstände | Welt 4/Gegenstände/W4-G06_*.png (Gemini, 27.11.) | ja: drehbuch (Icon und Prop) | eingebaut auf Zweig (PR #48) |  |
| W4-G07 | Lichtröhre Deluxe (1×1) | Gegenstände | Welt 4/Gegenstände/W4-G07_*.png (Gemini, 27.11.) | ja: lichtroehre_deluxe | eingebaut auf Zweig (PR #48) |  |
| W4-G08 | Archivband (1×1) | Gegenstände | Welt 4/Gegenstände/W4-G08_*.png (Gemini, 27.11.) | ja: archivband (Icon, Prop aus dem Kellerarchiv) | eingebaut auf Zweig (PR #48) |  |
| W4-G09 | Szenen-Requisiten (2×3, kein Inventar) | Gegenstände | Welt 4/Gegenstände/W4-G09_*.png (Gemini, 27.11.) | – | abgedeckt durch andere Grafik | Keksdose und Ketten im Raumbild gemalt (Hotspots keksdose, ketten), Scherben als W4-B20, Krone als Löwen-Variante loewe_krone; Funkgerät und Blase haben keinen Hotspot in Welt 4 |
| W4-G10 | Deko Welt 4 (3×3) | Gegenstände | quellen_031220/welt4/gegenstaende/W4-G10_deko.png | w4_lachkonserve (tools/ambiente.yaml) | eingebaut (PR #55) | Nur die Lachkonserven-Maschine fehlte im gemalten Raum (Sitcom-Küche, vordergrund); Radio, Platten, Kassetten, Discokugel, Schlagzeug, Toaster, Schild sind in den Hintergründen gemalt |
| W4-N01 | Programmzeitschrift (Rätsel 4, 5, 9, 11) | Nahansicht | Welt 4/Nahansichten/W4-N01_programmzeitschrift.png (Gemini, 27.11., Raum als Stilvorlage) | ja: nahansichten/programmzeitschrift.png und _en.png, Schrift mit `tools/nahansichten_welt4_schrift.py` | eingebaut auf Zweig (PR #48) |  |
| W4-N02 | Messingschild am Porträt (Rätsel 12) | Nahansicht | Welt 4/Nahansichten/W4-N02_messingschild.png (Gemini, 27.11., Raum als Stilvorlage) | ja: nahansichten/messingschild.png und _en.png, Schrift mit `tools/nahansichten_welt4_schrift.py` | eingebaut (PR #55) | Ansehen Porträt im Empfang zeigt die Nahansicht nach W4_EMPF_MAX_0250 (welt_4.gd) |
| W4-N03 | Pausentafel Mitternachts-TV (Rätsel 5) | Nahansicht | Welt 4/Nahansichten/W4-N03_pausentafel.png (Gemini, 27.11., Raum als Stilvorlage) | ja: nahansichten/pausentafel.png und _en.png, Schrift mit `tools/nahansichten_welt4_schrift.py` | eingebaut (PR #55) | Einblendung beim Umschalten auf Mitternachts-TV vor Rätsel 5a; zählt nicht als Nahansicht |
