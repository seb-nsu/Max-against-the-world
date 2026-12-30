extends RefCounted
## Gesten der Welt 4 (Aufbau und Arten wie in gesten_einsatz.gd, das diese Tabellen einliest):
##   ZEILE   Zeilen-ID → [Kürzel der Figur, Bewegung, Art (vor, mit, statt_talk, bleibt, halten,
##           halten_mit), Sekunden bei halten]
##   RUHE    Figur-ID → [{geste, raum, abschnitt, nach, vor, schalter}]
##   WARTEN  Figur-ID → [{gesten, abstand: [min, max], halten, raum, abschnitt, nach, vor, schalter}]
## Zugeordnet nach den Regie-Angaben in docs/skript/welt-4.md. Die Bewegungen kommen aus den
## Posenbögen W4-P01, W4-P02, W4-P06 bis W4-P29 und den Tierbögen W4-T01 bis T06 (tools/grafik_w4/gesten_w4.py, Folgen in gesten_folgen.txt).
## Max und Pixel stehen in gesten_einsatz.gd; Pixels Welt-4-Posen (Bögen W4-P05a/b) hier unten. Fledermann hat reden_finger und laken_werfen nur
## kopfüber (Kapitolis); in anderen Räumen wird die Geste still übergangen.

const ZEILE := {
	# Max mit der Fernbedienung (Bogen W4-P01)
	# W4_FERN_NAR_0060 (Umschalten): Max drückt in welt_4.gd (_bild_umschalten), der Satz kommt erst im neuen Raum
	"W4_FERN_MAX_0270": ["MAX", "fernbedienung_schuetteln", "mit"],  # im Studio geht Umschalten nicht
	"W4_WERB_MAX_0040": ["MAX", "erstarren", "mit"],  # Countdown: kann sich nicht bewegen
	"W4_EMPF_NAR_0010": ["MAX", "suchlauf", "mit"],  # Sendersuchlauf
	# Max mit der Lichtröhre (Bogen W4-P02)
	"W4_GLUE_MAX_0540": ["MAX", "lichtroehre_heben", "mit"],  # summt, außerhalb des Comic-Kanals
	"W4_SAV_MAX_0440": ["MAX", "lichtroehre_heben", "mit"],  # leuchtet nur ein bisschen
	"W4_FRIE_MAX_0380": ["MAX", "lichtroehre_heben", "mit"],  # leuchtet im Nebel
	"W4_KAPI_MAX_0590": ["MAX", "lichtroehre_schwingen", "mit"],  # WRRUMM im Comic-Kanal
	"W4_KAPI_MAX_0010": ["MAX", "haende_ansehen", "mit"],  # betrachtet seine Hände
	# Pixel (Bögen W4-P05a, W4-P05b; Farben an das Grundblatt angeglichen, pixel_farben_nach.py)
	"W4_KAPI_PIX_0030": ["PIX", "kerzengerade", "mit"],  # sitzt kerzengerade und zählt auf
	"W4_STUD_PIX_0120": ["PIX", "hoodie_ziehen", "mit"],  # zieht Max am Hoodie aus dem Sofa
	"W4_FABR_PIX_0350": ["PIX", "heldenpose", "mit"],  # macht die Heldenpose nach
	# Friedhof: ein Zombie verbeugt sich beim Zurückschieben (tools/nacharbeit/zombie_verbeugen.py, 6.12.)
	"W4_FRIE_MAX_0090": ["ZOM", "verbeugen", "am_ende", 1.8],  # „Einer verbeugt sich dabei.“
	# Glücksrad (Rätsel 1, Bonusrunde)
	"W4_GLUE_GER_0010": ["GER", "reden_arme", "mit"],  # Mikro vor Max' Gesicht
	"W4_GLUE_GER_0030": ["GER", "preisschild", "mit"],  # Preisschild am Ärmel baumelt
	"W4_GLUE_GER_0050": ["GER", "rad_drehen", "am_ende", 1.3],  # dreht das Rad an
	"W4_GLUE_GER_0180": ["GER", "praesentieren", "mit"],  # Preis-Podest dreht sich
	"W4_GLUE_GER_0220": ["GER", "blister", "mit"],  # hält die Blisterpackung ins Licht
	"W4_GLUE_GER_0270": ["GER", "winken", "mit"],
	"W4_GLUE_GER_0390": ["GER", "laecheln_einfrieren", "halten_mit", 2.5],
	"W4_BONU_GER_0160": ["GER", "eigenwerbung", "mit"],  # Selbstwerbung, Schleife
	"W4_BONU_GER_0170": ["GER", "eigenwerbung", "mit"],
	"W4_BONU_GER_0180": ["GER", "eigenwerbung", "mit"],
	"W4_BONU_GER_0210": ["GER", "praesentieren", "mit"],  # Preis-Podest, Konfetti
	# Sitcom-Küche (Rätsel 2, 3)
	"W4_SIT_SMU_0010": ["SMU", "reden_huefte", "mit"],
	"W4_SIT_SOH_0040": ["SOH", "zeigen", "mit"],  # zeigt auf Max
	"W4_SIT_SMU_0050": ["SMU", "augen_verdrehen", "mit"],
	"W4_SIT_VAT_0070": ["VAT", "dose_umklammern", "mit"],  # drückt die Keksdose fester
	"W4_SIT_SOH_0440": ["SOH", "arme_verschraenken", "mit"],
	"W4_SIT_KOM_0510": ["KOM", "umsehen", "mit"],  # sieht sich um, Zigarre
	"W4_SIT_VAT_0520": ["VAT", "aufspringen", "mit"],  # springt auf
	"W4_SIT_SMU_0530": ["SMU", "lachen", "mit"],  # LAC, Applaus
	# W4_SIT_KOM_0540 ohne Geste: im Stand ist der Finger schon erhoben,
	# reden_finger zeigte nur einen Zeichnungswechsel (R6-AN-107)
	"W4_SIT_SOH_0560": ["SOH", "schulterzucken", "mit"],
	"W4_SIT_VAT_0570": ["VAT", "arme_hoch", "mit"],  # reißt die Arme hoch, die Dose fliegt
	# Savanne und Verhör (Rätsel 4)
	"W4_SAV_ERZ_0010": ["ERZ", "fluestern", "statt_talk"],  # flüsternd, hinter dem Busch
	"W4_SAV_ERZ_0045": ["ERZ", "fluestern", "statt_talk"],
	"W4_SAV_KOM_0050": ["KOM", "seufzen", "mit"],  # seufzt, kaut auf der Zigarre
	"W4_SAV_ERZ_0460": ["ERZ", "fluestern", "statt_talk"],
	"W4_VERH_KOM_0020": ["KOM", "notieren", "mit"],  # ins Notizbuch
	"W4_VERH_ERZ_0210": ["ERZ", "drehbuch_suchen", "am_ende", 3.0],  # „… Moment.“ Er greift ins Leere
	"W4_VERH_PIX_0220": ["PIX", "drehbuch_lesen", "statt_talk"],  # liest „Seite 14“ aus dem Heft vor
	"W4_VERH_ERZ_0240": ["ERZ", "drehbuch_zurueck", "mit"],
	"W4_VERH_KOM_0390": ["KOM", "notizbuch_zu", "vor"],  # klappt das Notizbuch zu
	"W4_VERH_HYA_0400": ["KOM", "abfuehren", "mit"],  # die Hyäne wird abgeführt
	"W4_VERH_KOM_0410": ["KOM", "taste_geben", "vor"],  # gibt die Taste Rückspulen
	# Tiere der Savanne (Bögen W4-T01 bis T06)
	"W4_SAV_LOE_0060": ["LOE", "bruellen_auf", "mit"],  # GRRROAAAR; springt aus dem Liegen auf
	"W4_SAV_LOE_0130": ["LOE", "augen_rollen", "mit"],
	"W4_VERH_FLA_0180": ["FLA", "tuscheln", "mit"],  # der vordere tuschelt, dann „oh!“
	"W4_VERH_GEI_0290": ["GEI", "eincremen", "mit"],  # frisch eingecremte Glatze
	# W4_VERH_HYA_0350 (lachen, Krone fällt): welt_4.gd (_hyaene_lacht)
	"W4_VERH_LOE_0370": ["LOE", "bruellen", "mit"],  # im Stehen; davor und danach welt_4.gd (_loewe_kroent_sich)
	# Friedhof: Rückspulen, die Zombies steigen ins Grab und im Takt wieder heraus
	"W4_FRIE_MAX_0200": ["ZOM", "ins_grab", "bleibt"],
	"W4_FRIE_PIX_0220": ["ZOM", "aufstehen", "mit"],  # Pfoten vors Maul, platzt, rollt auf den Rücken, Krone fällt
	# Spukhaus-Halle (Rätsel 8)
	# Spukhaus-Keller: Geister
	# Flimmer (W4-B01 bis B03): ploppt bei W4_TEST_FLI_0060 aus dem Rauschen (welt_4.gd, _flimmer_ploppt), flackert in Ruhe
	"W4_TEST_FLI_0120": ["FLI", "kichern", "mit"],  # kichert, flackert
	# Käsemann (Bögen W4-P04 und W4-P04b auf max_kaesemann)
	"W4_FABR_MAX_0340": ["MAX", "heldenpose", "mit"],  # „Ich bin Käsemann“
	"W4_WERB_MAX_0180": ["MAX", "erklaeren", "mit"],  # „Die Schale muss schlimmer werden“
	# W4_WERB_MAX_0190 „Ich werfe.“: die Geste beginnt erst am Satzende (welt_4.gd, _wurf_vorbereiten)
	"W4_WERB_MAX_0370": ["MAX", "heldenpose", "mit"],  # die Helden gewinnen
	"W4_FERN_MAX_0280": ["MAX", "maske_ab", "bleibt"],  # Maske hoch, Umhang auf, dann Kanalwechsel
	"W4_KELL_GST_0020": ["GST", "erschrecken", "mit"],  # einer erschrickt vor Max
	"W4_KELL_GST_0290": ["GST", "fliehen", "mit"],  # fliehen in Panik
	"W4_HALL_AGE_0330": ["AGE", "geraet", "mit"],  # richtet das Gerät auf Max
	"W4_HALL_AGE_0430": ["AGE", "lesen", "mit"],  # liest, Taschenlampe zittert
	"W4_HALL_AGE_0450": ["AGE", "taste_geben", "mit"],  # gibt die Taste Untertitel
	"W4_HALL_AGE_0470": ["AGE", "brille", "mit"],  # Sonnenbrille erkannt
	# Kapitolis, Fondue-Fabrik, Werbespot (Rätsel 10, 11)
	"W4_KAPI_PIX_0070": ["PIX", "benommen", "mit"],  # nach dem Amboss, Sternchen kreisen (W4-B15)
	"W4_KAPI_SIE_0090": ["SIE", "gaehnen", "mit"],  # schwebt heran, gähnt
	"W4_KAPI_FLE_0100": ["FLE", "reden_finger", "mit"],  # kopfüber an der Laterne
	"W4_KAPI_WIL_0110": ["WIL", "seil_schwingen", "mit"],
	"W4_KAPI_SIE_0240": ["SIE", "zurueckschweben", "mit"],  # schwebt einen Meter zurück
	"W4_KAPI_WIL_0410": ["WIL", "seil_werfen", "vor"],
	"W4_FABR_WIL_0300": ["WIL", "zeigen", "am_ende", 2.3],  # zeigt auf die Sprechblase über Max
	"W4_FABR_SIE_0320": ["SIE", "salutieren", "mit"],  # salutiert, gähnt
	"W4_WERB_SIE_0340": ["SIE", "gaehnen", "mit"],
	"W4_WERB_WER_0010": ["WER", "megafon", "mit"],
	"W4_WERB_WER_0060": ["WER", "handy_nehmen", "mit"],  # nimmt Max' Handy, gibt es zurück
	# W4_WERB_WER_0120 (springt vom Podest) und das Aufrappeln nach 0160: welt_4.gd, _werbepause_…
	"W4_WERB_NAR_0160": ["WER", "ausrutschen", "teil", 0, 0],  # die Schale liegt
	"W4_WERB_NAR_0160_2": ["WER", "ausrutschen", "teil_mit", 1, 29],  # tritt drauf, rutscht aus
	"W4_WERB_WER_0170": ["WER", "aufkleber_kurz", "mit"],  # grinst, unverletzt im Angebot
	"W4_WERB_NAR_0200": ["WER", "gestank_flucht", "vor"],  # hält sich die Nase, rennt weg
	"W4_WERB_NAR_0230_2": ["WER", "amboss", "mit"],  # der Amboss liegt daneben (effekte.gd), er blinzelt
	# Empfang (Rätsel 12)
	"W4_EMPF_SIC_0180": ["SIC", "seitschritt", "mit"],  # beide treten vor den Aufzug
	# Zappmanns Studio (Finale). Ab dem Archivband sitzt er auf dem Sofa (welt_4.gd, _zappmann_sitzt:
	# Ruhe und Reden als Sitzbild); hinsetzen und aufstehen spielt welt_4.gd selbst.
	"W4_STUD_ZAP_0030": ["ZAP", "sofa_klopfen", "mit"],
	"W4_STUD_ZAP_0050": ["ZAP", "arme_ausbreiten", "mit"],
	"W4_STUD_ZAP_0180": ["ZAP", "publikum", "mit"],  # redet ins Publikum
	"W4_STUD_ZAP_0210": ["ZAP", "monitorwand", "mit"],  # zeigt auf die Monitorwand
	"W4_STUD_ZAP_0240": ["ZAP", "starren", "mit"],  # starrt auf das Bild
	"W4_STUD_NAR_0280": ["ZAP", "gesicht_haende", "mit"],  # sitzt und sagt nichts
	"W4_STUD_ZAP_0340": ["ZAP", "halb_aufstehen", "mit"],  # steht halb auf
	"W4_STUD_NAR_0360": ["ZAP", "gesicht_haende", "mit"],  # Aufgeben
	"W4_STUD_ZAP_0390": ["ZAP", "fernbedienung", "mit"],  # hält sie hin, bis Max sie nimmt (_goldene_nehmen)
}

const RUHE := {
	"troedel_experte": [{geste = "schaetzen", raum = "gluecksrad"}],
	"fabrikarbeiter": [{geste = "hebel", raum = "fondue_fabrik"}],  # Dauerschleife (W4_FABR_NAR_0020)
	"empfangsdame": [{geste = "kaugummi", raum = "empfang"}],
	"junger_zappmann": [{geste = "puppenspiel", raum = "zappmanns_studio"}],  # Archivband
	"wettkandidat": [{geste = "buntstift", raum = "zappmanns_studio"}],
	"nashorn": [{geste = "schnarchen", raum = "savanne"}],  # schläft (W4_SAV_NAS_0400)
	"flimmer": [{geste = "flackern"}],  # W4-B01: Rauschen flackert, blinzelt
}

const WARTEN := {
	"gerd_glueck":
	[{gesten = ["praesentieren", "preisschild"], raum = "gluecksrad", abstand = [15.0, 30.0]}],
	# Die Keksdose zerspringt in R3 (Nr 1218): danach kein Streicheln mehr
	"sitcom_vater":
	[{gesten = ["dose_streicheln"], raum = "sitcom_kueche", vor = "R3", abstand = [15.0, 35.0]}],
	"sitcom_mutter":
	[{gesten = ["augen_verdrehen"], raum = "sitcom_kueche", abstand = [20.0, 40.0]}],
	"sitcom_sohn":
	[
		{
			gesten = ["arme_verschraenken", "schulterzucken"],
			raum = "sitcom_kueche",
			abstand = [20.0, 40.0]
		}
	],
	"kommissar": [{gesten = ["notieren", "umsehen"], abstand = [20.0, 40.0]}],
	"fbi_agent": [{gesten = ["geraet"], raum = "spukhaus_halle", abstand = [20.0, 40.0]}],
	"super_siegfried": [{gesten = ["gaehnen"], abstand = [20.0, 40.0]}],
	"wonder_wilma": [{gesten = ["seil_schwingen"], raum = "kapitolis", abstand = [20.0, 40.0]}],
	"dr_werbepause":
	[{gesten = ["megafon", "aufkleber_polieren"], raum = "werbespot_set", abstand = [15.0, 30.0]}],
	"flamingos": [{gesten = ["tuscheln"], abstand = [15.0, 35.0]}],
	"geier": [{gesten = ["eincremen"], abstand = [15.0, 35.0]}],
	"loewe":
	[
		{
			gesten = ["schnauben", "augen_rollen"],
			raum = "savanne",
			vor = "R4",
			abstand = [20.0, 40.0]
		}
	],
	# 9.12. (Prüfung der Werkzeuge): Figuren, die bisher nur ihre Ruhe-Schleife hatten. Nur Gesten,
	# die wieder im Standbild enden. Gepard, Fledermann, Sicherheitsmann und Bernd haben keine
	# passende Bewegung im Bogen (hinlegen und davonschweben enden anders, der Seitschritt gehört zum Aufzug).
	"hyaene": [{gesten = ["lachen"], raum = "savanne", abstand = [20.0, 40.0]}],
	# Fable-Review R6-AN-103: drehbuch_suchen nicht als Warte-Geste (das Heft klemmt im Stand schon unter dem Arm)
	"erzaehler": [{gesten = ["fluestern"], raum = "savanne", abstand = [20.0, 40.0]}],
	"zombie": [{gesten = ["verbeugen"], raum = "friedhof", abstand = [30.0, 60.0]}],
	"geist": [{gesten = ["erschrecken"], abstand = [25.0, 45.0]}],
	# sitzt er auf dem Sofa (welt_4.gd, _zappmann_sitzt), spielt CQRaum keine Warte-Geste
	"zappmann":
	[{gesten = ["arme_ausbreiten", "publikum"], raum = "zappmanns_studio", abstand = [20.0, 40.0]}],
}
