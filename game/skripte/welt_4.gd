extends RefCounted
## Regeln von Welt 4, Kanal 999 (raetsel/welt-4.md, skript/welt-4.md).
##
## Aufbau wie skripte/welt_3.gd: Die Basisklassen melden Ereignisse an ereignis(art, obj, item),
## die Behandler heißen nach Art und Objekt-ID (benutzen_lichterkette(), gegenstand_hyaene(),
## option_gerd_glueck_0010() …) und liefern true, wenn sie das Ereignis erledigt haben.
##
## Sender: Die Kanäle verbindet kein Ausgang, nur die Taste Umschalten (Auswahl der Sender) und
## die Programmzeitschrift (Sendungen zu festen Zeiten: Mitternachts-TV, Werbespot, Kanal 999).
## Tasten der Fernbedienung sind eigene Gegenstände; allein benutzt wirken sie auf den Sender,
## auf eine Figur oder ein Objekt gezogen auf dieses (_taste()).
##
## Genre-Logik: Gegenstände, die Max in einen Sender trägt, nehmen dessen Genre an (Werte
## W4_KAESE, W4_BANANE): Grusel macht den Käse leuchtend und die Banane faulig, der Comic-Kanal
## macht aus leuchtendem Käse Wunderkäse und aus fauliger Banane eine Stinkbombe.
##
## Pixel krabbelt durchs Rauschen zwischen den Sendern (Rand des Testbilds) und späht von dort in
## die Kanäle. Solange er dort ist, sind Max und Pixel getrennt (W4_PIXEL_IM_RAUSCHEN).

#region Konstanten ################################################################################
## Sender in der Reihenfolge der Umschalt-Auswahl
const KANAELE := [
	"gluecksrad", "sitcom_kueche", "savanne", "friedhof", "kapitolis", "werbespot_set", "empfang"
]
## Rätsel, ab dem ein Sender per Umschalten erreichbar ist
const KANAL_FREI := {
	"gluecksrad": "R2",
	"sitcom_kueche": "R2",
	"savanne": "R2",
	"kapitolis": "R2",
	"friedhof": "R5a",
	"werbespot_set": "R11a",
	"empfang": "R12a"
}
## Genre je Raum (Spukhaus gehört zum Mitternachts-TV, die Fabrik zum Comic-Kanal)
const GENRE := {
	"friedhof": "grusel",
	"spukhaus_keller": "grusel",
	"spukhaus_halle": "grusel",
	"kapitolis": "comic",
	"fondue_fabrik": "comic"
}
## Räume, in denen Max nach R10 als Käsemann zu sehen ist
const COMIC_KANAL := ["kapitolis", "fondue_fabrik", "werbespot_set"]
const SENDERZENTRALE := ["empfang", "kellerarchiv", "zappmanns_studio"]
const TASTEN := [
	"taste_pause",
	"taste_rueckspulen",
	"taste_stumm",
	"taste_untertitel",
	"taste_sendersuchlauf",
	"splitscreen_adapter"
]

## Programmzeitschrift: Eintrag → [Text, Zeile]; Klick auf Mitternacht, Werbespot und Kanal 999
## führt hin (_zeitschrift())
const ZEITSCHRIFT := [
	["2015", "UI_W4_ZS_2015", "W4_FERN_MAX_0170"],
	["mitternacht", "UI_W4_ZS_MITTERNACHT", "W4_FERN_MAX_0180"],
	["werbespot", "UI_W4_ZS_WERBESPOT", "W4_FERN_MAX_0190"],
	["tiertort", "UI_W4_ZS_TIERTORT", "W4_FERN_MAX_0200"],
	["gluecksrad", "UI_W4_ZS_GLUECKSRAD", "W4_FERN_MAX_0210"],
	["kanal_999", "UI_W4_ZS_LEER", "W4_FERN_MAX_0220"],
]

## Quiz (R2) und Bonusrunde (R9): Frage, richtige Antwort (0–2), Zeilen bei richtig, bei falsch
const QUIZ := [
	[
		"W4_GLUE_GER_0060",
		0,
		["W4_GLUE_MAX_0070", "W4_GLUE_GER_0080"],
		["W4_GLUE_GER_0090", "W4_GLUE_GER_0090"]
	],
	[
		"W4_GLUE_GER_0110",
		1,
		["W4_GLUE_MAX_0120", "W4_GLUE_PIX_0130"],
		["W4_GLUE_GER_0140", "W4_GLUE_GER_0140"]
	],
	["W4_GLUE_GER_0150", 2, ["W4_GLUE_MAX_0160"], ["W4_GLUE_GER_0170", "W4_GLUE_GER_0170"]],
]
const BONUS := [
	["W4_BONU_GER_0040", 1, ["W4_BONU_MAX_0050"], ["W4_BONU_GER_0060", "W4_BONU_GER_0070"]],
	["W4_BONU_GER_0080", 0, ["W4_BONU_MAX_0090"], ["W4_BONU_GER_0100", "W4_BONU_GER_0100"]],
	["W4_BONU_GER_0110", 2, ["W4_BONU_MAX_0120"], ["W4_BONU_GER_0130", "W4_BONU_GER_0140"]],
]
const ANTWORTEN := ["UI_W4_ANTWORT_A", "UI_W4_ANTWORT_B", "UI_W4_ANTWORT_C"]

## Opas Nachrichten an der Lichterkette (R7): Auswahlzeile, Folgezeilen
const NACHRICHTEN := [
	["W4_HALL_MAX_0050", ["W4_HALL_OPA_0060", "W4_HALL_MAX_0070", "W4_HALL_PIX_0080"]],
	["W4_HALL_MAX_0090", ["W4_HALL_OPA_0100", "W4_HALL_MAX_0110"]],
	["W4_HALL_MAX_0120", ["W4_HALL_OPA_0130", "W4_HALL_MAX_0140", "W4_HALL_PIX_0150"]],
	["W4_HALL_MAX_0160", ["W4_HALL_OPA_0170", "W4_HALL_MAX_0180"]],
	["W4_HALL_MAX_0190", ["W4_HALL_OPA_0200", "W4_HALL_MAX_0210"]],
	["W4_HALL_MAX_0220", ["W4_HALL_OPA_0230", "W4_HALL_MAX_0240", "W4_HALL_PIX_0250"]],
]

## Comic-Panels (R11d) in der richtigen Reihenfolge
const PANELS := [
	"panel_schurke_lacht", "panel_held_springt", "panel_explosion", "panel_schurke_im_kaese"
]

## Einzelbilder der Fabrik (R10c): falsche Bilder enden in Gags
const EINZELBILD_FALSCH := {
	0: ["W4_FABR_NAR_0190", "W4_FABR_MAX_0200"],
	1: ["W4_FABR_NAR_0210", "W4_FABR_MAX_0220"],
	3: ["W4_FABR_NAR_0230", "W4_FABR_MAX_0240"]
}
## Max' Pose zu jedem Einzelbild (tools/grafik_w4/max_posen_w4.py aus dem Bogen W4-P03): abgeprallt, kopfüber am
## Hebel, in Folie; Bild drei endet mit dem Herausklettern aus dem Bottich (FABR_MAX_0280)
const EINZELBILD_POSE := {
	0: "res://grafik/figuren/max_posen/fabrik_1.png",
	1: "res://grafik/figuren/max_posen/fabrik_2.png",
	3: "res://grafik/figuren/max_posen/fabrik_3.png",
	2: "res://grafik/figuren/max_posen/fabrik_4.png"
}

## Gags der Tasten je Raum (allein benutzt) und je Figur (auf die Figur gezogen)
const TASTE_RAUM := {
	"taste_pause":
	{
		"sitcom_kueche": "W4_TAST_MAX_0010",
		"savanne": "W4_TAST_MAX_0060",
		"spukhaus_halle": "W4_HALL_MAX_0510",
		"friedhof": "W4_FRIE_MAX_0360",
		"fondue_fabrik": "W4_FABR_MAX_0390",
		"kapitolis": "W4_KAPI_MAX_0650",
		"gluecksrad": "W4_BONU_MAX_0280",
		"kellerarchiv": "W4_ARCH_MAX_0110",
		"testbild": "W4_TAST_MAX_0220",
		"spukhaus_keller": "W4_KELL_MAX_0410"
	},
	"taste_rueckspulen":
	{
		"sitcom_kueche": "W4_TAST_MAX_0020",
		"savanne": "W4_TAST_MAX_0070",
		"kapitolis": "W4_TAST_MAX_0160",
		"spukhaus_keller": "W4_KELL_MAX_0420",
		"gluecksrad": "W4_BONU_MAX_0290",
		"kellerarchiv": "W4_ARCH_MAX_0120"
	},
	"taste_stumm":
	{
		"sitcom_kueche": "W4_TAST_MAX_0030",
		"savanne": "W4_TAST_MAX_0080",
		"kapitolis": "W4_TAST_MAX_0170",
		"friedhof": "W4_FRIE_MAX_0370",
		"fondue_fabrik": "W4_FABR_MAX_0400"
	},
	"taste_sendersuchlauf": {"gluecksrad": "W4_BONU_MAX_0320"},
}
const TASTE_FIGUR := {
	"taste_untertitel":
	{
		"sitcom_vater": "W4_TAST_MAX_0040",
		"sitcom_sohn": "W4_TAST_MAX_0050",
		"hyaene": "W4_TAST_MAX_0090",
		"erzaehler": "W4_TAST_MAX_0100",
		"kommissar": "W4_TAST_MAX_0110",
		"zombie": "W4_TAST_MAX_0120",
		"flimmer": "W4_TAST_MAX_0130",
		"wonder_wilma": "W4_TAST_MAX_0180",
		"fledermann": "W4_TAST_MAX_0190",
		"gerd_glueck": "W4_BONU_MAX_0310",
		"super_siegfried": "W4_KAPI_MAX_0660",
		"fbi_agent": "W4_HALL_MAX_0520",
		"dr_werbepause": "W4_WERB_MAX_0150",
		"sicherheitsmann": "W4_EMPF_MAX_0230"
	},
	"taste_stumm": {"gerd_glueck": "W4_BONU_MAX_0300", "fbi_agent": "W4_HALL_MAX_0530"},
}

## Reden mit Figuren ohne Gespräch (als Max)
const REDEN := {
	"loewe": ["W4_SAV_LOE_0130", "W4_SAV_MAX_0140"],
	"nashorn": ["W4_SAV_MAX_0390", "W4_SAV_NAS_0400", "W4_SAV_MAX_0410"],
	"geier": ["W4_VERH_GEI_0290", "W4_VERH_MAX_0300"],
	"geist": ["W4_KELL_GST_0180", "W4_KELL_MAX_0190"],
	"sicherheitsmann": ["W4_EMPF_SIC_0220"],
	"wettkandidat": ["W4_STUD_WET_0650"],
	"troedel_experte": ["W4_GLUE_EXP_0500", "W4_GLUE_EXP_0520"],
}

## Tasten im Inventar ansehen: erstes Mal, ab dem zweiten Mal (Pause: ansehen_inventar_taste_pause)
const TASTE_ANSEHEN := {
	"taste_rueckspulen": ["W4_FERN_MAX_0080", "W4_FERN_PIX_0090"],
	"taste_stumm": ["W4_FERN_MAX_0100", "W4_FERN_MAX_0105"],
	"taste_untertitel": ["W4_FERN_MAX_0110", "W4_FERN_MAX_0115"],
	"taste_sendersuchlauf": ["W4_FERN_MAX_0120", "W4_FERN_MAX_0125"],
	"splitscreen_adapter": ["W4_FERN_MAX_0130", "W4_FERN_MAX_0135"],
}
## Pixel schnuppert an Gegenständen (Ansehen als Pixel)
const SCHNUPPERN := {
	"fondue_kaese": "W4_PIXM_PIX_0240",
	"bananenschale": "W4_PIXM_PIX_0250",
	"amboss": "W4_PIXM_PIX_0260",
	"archivband": "W4_PIXM_PIX_0270",
	"billig_fernbedienung": "W4_FERN_PIX_0260"
}
## Geräte für Menschen mit Daumen (Pixel benutzt sie)
const DAUMEN_OBJEKTE := ["zahlenfeld_mit_code", "hebel", "lichterkette", "moderationspult"]
## Pixel schnuppert an Objekten im Raum
const SCHNUPPERN_OBJEKT := {
	"keksdose": "W4_PIXM_PIX_0230", "scherben_der_keksdose": "W4_PIXM_PIX_0230"
}

## Pixel auf Mensch (PIXM)
const PIXEL_AUF := {
	"gerd_glueck": "W4_PIXM_PIX_0010",
	"sitcom_vater": "W4_PIXM_PIX_0020",
	"sitcom_mutter": "W4_PIXM_PIX_0030",
	"sitcom_sohn": "W4_PIXM_PIX_0040",
	"kommissar": "W4_PIXM_PIX_0050",
	"loewe": "W4_PIXM_PIX_0060",
	"hyaene": "W4_PIXM_PIX_0070",
	"gepard": "W4_PIXM_PIX_0080",
	"geier": "W4_PIXM_PIX_0090",
	"nashorn": "W4_PIXM_PIX_0100",
	"flamingos": "W4_PIXM_PIX_0110",
	"zombie": "W4_PIXM_PIX_0120",
	"geist": "W4_PIXM_PIX_0130",
	"fbi_agent": "W4_PIXM_PIX_0140",
	"super_siegfried": "W4_PIXM_PIX_0150",
	"fledermann": "W4_PIXM_PIX_0160",
	"wonder_wilma": "W4_PIXM_PIX_0170",
	"dr_werbepause": "W4_PIXM_PIX_0180",
	"empfangsdame": "W4_PIXM_PIX_0190",
	"sicherheitsmann": "W4_PIXM_PIX_0200",
	"zappmann": "W4_PIXM_PIX_0210",
	"flimmer": "W4_PIXM_PIX_0220"
}

## Szenen beim ersten Betreten
const ERSTES_BETRETEN := {
	"sitcom_kueche":
	[
		"W4_SIT_SMU_0010",
		"W4_SIT_VAT_0020",
		"W4_SIT_MAX_0030",
		"W4_SIT_SOH_0040",
		"W4_SIT_SMU_0050",
		"W4_SIT_MAX_0060",
		"W4_SIT_VAT_0070",
		"W4_SIT_MAX_0080",
		"W4_SIT_PIX_0090"
	],
	"savanne":
	[
		"W4_SAV_ERZ_0010",
		"W4_SAV_MAX_0020",
		"W4_SAV_ERZ_0030",
		"W4_SAV_MAX_0040",
		"W4_SAV_ERZ_0045",
		"W4_SAV_KOM_0050",
		"W4_SAV_LOE_0060",
		"W4_SAV_KOM_0070",
		"W4_SAV_MAX_0080",
		"W4_SAV_KOM_0090",
		"W4_SAV_PIX_0100"
	],
	"spukhaus_keller": ["W4_KELL_MAX_0010", "W4_KELL_GST_0020", "W4_KELL_MAX_0030"],
	"spukhaus_halle": ["W4_HALL_MAX_0010", "W4_HALL_PIX_0020"],
	"kapitolis":
	[
		"W4_KAPI_MAX_0010",
		"W4_KAPI_PIX_0020",
		"W4_KAPI_PIX_0030",
		"W4_KAPI_PIX_0040",
		"W4_KAPI_NAR_0050",
		"W4_KAPI_MAX_0060",
		"W4_KAPI_PIX_0070",
		"W4_KAPI_MAX_0080",
		"W4_KAPI_SIE_0090",
		"W4_KAPI_FLE_0100",
		"W4_KAPI_WIL_0110",
		"W4_KAPI_MAX_0120",
		"W4_KAPI_WIL_0130"
	],
	"fondue_fabrik": ["W4_FABR_MAX_0010", "W4_FABR_NAR_0020", "W4_FABR_MAX_0030"],
	"empfang":
	[
		"W4_EMPF_MAX_0020",
		"W4_EMPF_PIX_0030",
		"W4_EMPF_EMP_0040",
		"W4_EMPF_MAX_0050",
		"W4_EMPF_EMP_0060",
		"W4_EMPF_MAX_0065"
	],
	"kellerarchiv": ["W4_ARCH_MAX_0010"],
	"zappmanns_studio": ["W4_STUD_ZAP_0010", "W4_STUD_MAX_0020", "W4_STUD_ZAP_0030"],
}

## Spähen aus dem Rauschen: Sender → Pixels Zeile
const SPAEHEN := {
	"gluecksrad": "W4_RAU_PIX_0070",
	"sitcom_kueche": "W4_RAU_PIX_0080",
	"savanne": "W4_RAU_PIX_0090",
	"friedhof": "W4_RAU_PIX_0100",
	"kapitolis": "W4_RAU_PIX_0120",
	"empfang": "W4_RAU_PIX_0130"
}

## Spielfläche des Zombie-Tanzes (Regeln in skripte/minispiele/zombie_tanz.gd)
## Zappmann sitzt im Kampf ab dem Archivband auf dem Goldenen Sofa (rechter Platz), bis er aufgibt.
const ZAPP_SOFA := Vector2(365, 288)
const ZAPP_GESPRAECH := Vector2(440, 306)  # Max rechts neben dem Sofa, nicht vor dem Sitzenden (R6-W4-213)
const TANZ_FELD := preload("res://oberflaeche/minispiel_tanz.gd")
const BALKEN_FELD := preload("res://oberflaeche/minispiel_balken.gd")
const EINZELBILD_FELD := preload("res://oberflaeche/minispiel_einzelbild.gd")
const PANEL_FELD := preload("res://oberflaeche/minispiel_panels.gd")
## Zahl der Fehlversuche beim Zombie-Tanz (nur im Raum)
var _tanz_fehler := 0
## Verwandlungen von Käse und Banane beim Betreten, gesagt nach dem Übergang (R5-W4-12)
var _genre_zeilen := []
## Sturz in den Bottich oder Albtraum, solange das Bild steht (W4-215)
var _bildszene: CQW4Szenen = null
#endregion


#region Verteiler ##################################################################################
func ereignis(art: String, obj: Variant, item: Variant) -> bool:
	var oid := _id(obj)
	var iid = _id(item) if item is Object else item
	if art == "kombinieren":
		for m in ["kombi_%s_%s" % [oid, iid], "kombi_%s_%s" % [iid, oid]]:
			if has_method(m):
				return bool(await call(m))
		return false
	if art in ["nach_option", "nach_einstieg"]:
		if oid == "kommissar":
			Zustand.setze("W4_KOMMISSAR_FOLGT")  # wer beim Umschalten mit Max redet, kommt mit (R3)
			# Prüffund 394: Weiß Max, wen die Dose erwartet, sagt einmal ein Hinweis, dass Umschalten
			# jetzt den Kommissar mitnimmt (vorher wirkte die Taste wie gesperrt)
			if (
				Zustand.ist("W4_BESUCH_BEKANNT")
				and not _g("R3")
				and _hat("billig_fernbedienung")
				and _einmal("W4_GAST_HINWEIS")
				and Spiel.hud != null
			):
				Spiel.hud.melden(tr("UI_W4_GAST_MITNEHMEN"), 4.0)
		var m: String = ("option_%s_%s" % [oid, iid]) if art == "nach_option" else "einstieg_" + oid
		return bool(await call(m)) if has_method(m) else false
	if art == "raum_betreten":
		await _raum_betreten(obj)
		return false
	if art == "nach_laden" and obj is CQRaum:
		_comic_look(GENRE.get(obj.raum_id(), "") == "comic")  # Spielstand im Comic-Kanal geladen
		_bonusrunde_freigeben()
		return false
	if art == "nach_uebergang" and _umgeschaltet:
		await _sender_steht()
	if art == "nach_uebergang" and not _genre_zeilen.is_empty():
		var zeilen := _genre_zeilen.duplicate()
		_genre_zeilen.clear()
		for z in zeilen:
			await _sag(z)
	# Tasten: allein benutzt auf den Sender, gezogen auf ein Objekt oder eine Figur
	if art == "benutzen_inventar" and oid in TASTEN:
		return await _taste(oid, "")
	if art == "gegenstand" and str(iid) in TASTEN:
		return await _taste(str(iid), oid)
	# Prüffund 398: Das Archivband auf Zappmann oder die Monitorwand gezogen wirkt im Kampf wie der
	# Splitscreen-Adapter (Pfote 0510 und Rätseldatei sprechen vom Einlegen des Bands)
	if (
		art == "gegenstand"
		and str(iid) == "archivband"
		and oid in ["zappmann", "monitorwand"]
		and _hat("splitscreen_adapter")
		and _raum_id() == "zappmanns_studio"
		and int(Zustand.wert("W4_KAMPF", 0)) > 0
		and not _g("R13")
	):
		return await _taste("splitscreen_adapter", oid)
	# Pixel mit Max' Inventar: im Rauschen Korrespondent, sonst fehlen die Daumen
	if Spiel.ist_pixel() and art == "benutzen_inventar":
		await _sag("W4_RAU_PIX_0140" if Zustand.ist("W4_PIXEL_IM_RAUSCHEN") else "W4_PIXM_PIX_0280")
		return true
	if Spiel.ist_pixel() and art == "ansehen_inventar" and SCHNUPPERN.has(oid):
		await _sag(SCHNUPPERN[oid])
		return true
	if art == "ansehen_inventar" and TASTE_ANSEHEN.has(oid):
		var zeilen: Array = TASTE_ANSEHEN[oid]
		await _sag(zeilen[0] if _zaehle("W4_ANSEHEN_" + oid.to_upper()) == 1 else zeilen[1])
		return true
	if art == "pixel_nehmen":
		await _sag("W4_PIXM_PIX_0290")
		return true
	var name := "%s_%s" % [art, oid]
	if has_method(name):
		return bool(await call(name, obj, iid))
	if art == "pixel" and SCHNUPPERN_OBJEKT.has(oid):
		await _sag(SCHNUPPERN_OBJEKT[oid])
		return true
	if art == "pixel" and oid in DAUMEN_OBJEKTE:
		await _sag("W4_PIXM_PIX_0280")
		return true
	if art == "benutzen" and obj is PopochiuCharacter and REDEN.has(oid) and not Spiel.ist_pixel():
		await _szene(REDEN[oid])
		return true
	if art == "pixel" and obj is PopochiuCharacter and PIXEL_AUF.has(oid):
		await _sag(PIXEL_AUF[oid])
		return true
	return false


func wert(art: String, obj: Variant, item: Variant) -> Variant:
	match art:
		"zustand":
			return _zustand_gegenstand(_id(obj))
		"bedingung_text":
			return _bedingung_text(str(obj))
		"option_sichtbar":
			var m: String = "sichtbar_%s_%s" % [_id(obj), item]
			return call(m) if has_method(m) else null
		"zustand_anwenden":
			_figuren_anwenden(obj, true)
			return true
		"partner_getrennt":
			return Zustand.ist("W4_PIXEL_IM_RAUSCHEN")
		"boden_gesperrt":  # R6-W4-206: Der Countdown hält Max fest, bis Stumm ihn anhält
			if (
				_id(obj) == "werbespot_set"
				and not _g("R11b")
				and Zustand.war_in("werbespot_set")
				and C.player == C.get_character("Max")
			):
				return "W4_WERB_MAX_0040"
			return null
		"wechsel_moeglich":
			return false if Zustand.ist("W4_PIXEL_IM_RAUSCHEN") else null
		"zeile_gehoert":
			return _zeile_gehoert(str(item))
		"zuruf_ok":
			return _zuruf_ok(str(obj.get("zeile", "")))
		"pixel_ansehen":
			return true  # Pixel sagt beim Ansehen selbst etwas, nicht Max (R6-W4-123)
		"hinweis_rang":
			return _hinweis_rang(str(obj), str(item))
		"hinweis_vorher":
			return _hinweis_vorher(str(obj))
		"hinweis_wegweiser":
			return _hinweis_vorher("")
		"hinweis_liegt":
			return _hinweis_liegt(str(obj))
		"notizbuch_ziele":
			return ["UI_ZIEL_W4_HEIM"] if _g("R13") else []
		"notizbuch_zusatz":
			return _alibi_notizen()  # mit dem Werbespot-Eintrag (Prüffund 240)
	return null


## Prüffund 80: Nach der Aussage beim Kommissar listet das Notizbuch die vier Alibis und welche
## schon geprüft sind; so sieht man, warum die Hyäne noch „einfach nur ernst“ ist.
func _alibi_notizen() -> Array:
	var out := []
	# Prüffund 240: Was im Werbespot lief, steht für die Bonusrunde im Notizbuch
	if _g("R11a") and not _g("R9"):
		out.append(tr("UI_W4_NB_COUCHMAGNET"))
	# Prüffund 396: nach der ersten Verwandlung, bis Käse und Banane beide gebraucht sind
	if Zustand.ist("W4_GENRE_GEMERKT") and not (_g("R10a") and _g("R11c")):
		out.append(tr("UI_W4_NB_GENREKETTE"))
	if Zustand.ist("W4_CODE_BEKANNT") and not _g("R12b"):
		out.append(tr("UI_W4_NB_CODE"))
	# Pixels Hinweis zur Bonusrunde verweist auf diesen Eintrag (R6-W4-121)
	if (Zustand.ist("W4_POKERFACE") or _g("R4")) and not _g("R9"):
		out.append(tr("UI_W4_NB_POKERFACE"))
	if _g("R4") or not Zustand.ist("W4_AUSSAGE_VERDAECHTIGE"):
		return out
	out.append(tr("UI_W4_NB_ALIBIS"))
	for e in [
		["R4a", "UI_OBJ_HYAENE"],
		["R4b", "UI_OBJ_GEPARD"],
		["R4c", "UI_OBJ_NASHORN"],
		["R4d", "UI_OBJ_GEIER"]
	]:
		var stand := "UI_W4_NB_GEPRUEFT" if _g(e[0]) else "UI_W4_NB_OFFEN"
		out.append("%s: %s" % [tr(e[1]), tr(stand)])
	return out


## Hilfe-Pfote nach Ort (Review 21.11., R5-W4-06): erst der Sender, in dem Max steht, dann
## besuchte Sender, nie betretene zuletzt.
func _hinweis_rang(_schritt: String, raum: String) -> int:
	if raum == _raum_id():
		return 0
	return 1 if Zustand.war_in(raum) else 2


## Brückenzeilen (R5-W4-06): Max steht an einer Stelle, die noch zu ist, und der nächste Schritt
## liegt in einem anderen Sender. Statt kommentarlos woandershin zu zeigen, sagt Pixel das.
func _hinweis_vorher(schritt: String) -> Variant:
	if _hinweis_rang(schritt, str(Hinweise._schritt(schritt).get("raum", ""))) == 0:
		return null
	var hier := _raum_id()
	if hier == "friedhof" and _g("R5a") and not _g("R5") and not _hat("taste_rueckspulen"):
		return "W4_HINT_PIX_0910"
	if hier == "spukhaus_keller" and not _g("R6") and not _hat("splitscreen_adapter"):
		return "W4_HINT_PIX_0920"
	return null


## Tasten, die nach einem Rätsel am Boden liegen: Rätsel, Raum, Hinweis. Lagen sie unbemerkt da, sagte die
## Pfote „Nichts mehr offen“ (Review 23.12., R6-W4-203 und 222).
const LIEGT := {
	"taste_stumm": ["R6", "spukhaus_keller", "UI_W4_HINWEIS_STUMM"],
	"taste_sendersuchlauf": ["R11", "werbespot_set", "UI_W4_HINWEIS_SUCHLAUF"]
}


## Pfote zeigt auf eine liegende Taste (im selben Raum immer, sonst wenn nichts anderes offen ist) und nach
## dem Sieg auf die Goldene Fernbedienung in der Leiste (R6-W4-214).
func _hinweis_liegt(schritt: String) -> Variant:
	if _g("R13"):
		return {text = "UI_W4_HINWEIS_GOLDENE"} if _hat("goldene_fernbedienung") else null
	# Was die Stufen erst holen lassen, hat Max schon in der Leiste (R6-W4-223)
	if schritt == "R10b" and _hat("bettlaken"):
		return {text = "UI_W4_HINWEIS_LAKEN", objekt = "pixel"}
	if schritt == "R11c" and _zustand_gegenstand("bananenschale") == "Stinkbombe":
		return {text = "UI_W4_HINWEIS_STINKBOMBE"}
	for t in LIEGT:
		var l: Array = LIEGT[t]
		if _g(l[0]) and not _hat(t) and (schritt.is_empty() or _raum_id() == l[1]):
			return {text = l[2], objekt = t}
	return null


## Zurufe von Figuren, die nach dem Rätsel fort sind (R6-W4-223). null: keine Einschränkung.
func _zuruf_ok(zeile: String) -> Variant:
	match zeile:
		"W4_ZURF_GST_0130":
			return not _g("R6")
		"W4_ZURF_WER_0210":
			return not _g("R11c")
	return null


func _id(o: Variant) -> String:
	if o == null:
		return ""
	if o is String:
		return o
	if o is PopochiuInventoryItem:
		if o.script_name == Spiel.PIXEL_FELD:
			return "pixel"
		return str(Bauplan.gegenstand(o.script_name).get("id", o.script_name.to_snake_case()))
	if o is CQRaum:
		return o.raum_id()
	if o is PopochiuDialog:
		return str(Bauplan.dialog(o.script_name).get("id", o.script_name.to_snake_case()))
	if o is Object and o.has_method("objekt_id"):
		return o.objekt_id()
	if o is Object and "script_name" in o:
		return str(o.script_name).to_snake_case()
	return str(o)


#endregion


#region Hilfen #####################################################################################
func _sag(zeile: String) -> void:
	await Spiel.sagen(zeile.split("_")[2], zeile)


func _szene(zeilen: Array) -> void:
	var schritte := []
	for z in zeilen:
		if z is Callable:
			schritte.append(z)
		else:
			schritte.append(Spiel.z(z.split("_")[2], z))
	await Spiel.szene(schritte)


func _hat(id: String) -> bool:
	return (
		is_instance_valid(C.Max)
		and I.is_item_in_inventory(Bauplan.gegenstand_script_name(id), C.Max)
	)


func _geben(id: String) -> void:
	await Spiel.geben(Bauplan.gegenstand_script_name(id))


func _geben_beide(id: String, id2: String) -> void:
	await Spiel.geben_beide(Bauplan.gegenstand_script_name(id), Bauplan.gegenstand_script_name(id2))


func _abgeben(id: String) -> void:
	if _hat(id):
		await Spiel.abgeben(Bauplan.gegenstand_script_name(id))


func _raum_id() -> String:
	return R.current.raum_id() if is_instance_valid(R.current) and R.current is CQRaum else ""


func _liste(name: String) -> Array:
	return (Zustand.wert(name, []) as Array).duplicate()


func _einmal(schalter: String) -> bool:
	if Zustand.ist(schalter):
		return false
	Zustand.setze(schalter)
	return true


## Raum zum ersten Mal mit Szene betreten (Wert W4_BETRETEN: Liste der Räume)
func _erstmals(rid: String) -> bool:
	var l := _liste("W4_BETRETEN")
	if rid in l:
		return false
	l.append(rid)
	Zustand.setze_wert("W4_BETRETEN", l)
	return true


## Zähler je Schlüssel (gespeichert), liefert den neuen Stand
func _zaehle(name: String) -> int:
	var n := int(Zustand.wert(name, 0)) + 1
	Zustand.setze_wert(name, n)
	return n


func _g(id: String) -> bool:
	return Zustand.geloest(id)


func _zustand_gegenstand(id: String) -> Variant:
	match id:
		"fondue_kaese":
			return str(Zustand.wert("W4_KAESE", "normal"))
		"bananenschale":
			return str(Zustand.wert("W4_BANANE", "frisch"))
		"bettlaken":
			return "Superhelden-Anzug" if _g("R10b") else "Bettlaken"
		"billig_fernbedienung":
			return "sechs Tasten" if TASTEN.any(func(t): return _hat(t)) else "eine Taste"
	return null


func _bedingung_text(text: String) -> Variant:
	match text:
		"während R4 offen":
			return not _g("R4")
		"Voraussetzungen erfüllt":
			return not _g("R9")  # die Option prüft selbst, ob Gerd die Bonusrunde startet
		"ohne Beweis, nach dem ersten Gespräch":
			return not _g("R8") and int(Zustand.wert("W4_AGENT_GESPRAECHE", 0)) >= 2
		"vor der Begegnung":
			return not _g("R13")
		"Pixel", "als Pixel, Kaskade":
			return Spiel.ist_pixel()
		"nach Rückspulen":
			return Zustand.ist("W4_ZOMBIES_START")
		"Stinkbombe":
			return _zustand_gegenstand("bananenschale") == "Stinkbombe"
		"nach dem Grusel-Sender":
			# Käse oder Banane haben sich auf einem Grusel-Sender verwandelt (_raum_betreten)
			return (
				_zustand_gegenstand("fondue_kaese") != "normal"
				or _zustand_gegenstand("bananenschale") != "frisch"
			)
		"ohne Grusel-Sender":
			return _zustand_gegenstand("fondue_kaese") == "normal"
	return null


## Szenenzeilen, nach denen Gesprächsoptionen erscheinen (Fledermann 0340 nach Wilmas Hinweis)
func _zeile_gehoert(zeile: String) -> bool:
	match zeile:
		"W4_KAPI_WIL_0130":
			return Zustand.war_in("kapitolis")
	return false


## betreten: beim Betreten und Laden kommt jede Figur auf ihren Platz laut Raumplan, auch wenn sie noch einen
## aus einem anderen Raum trägt (Review 23.12., R6-W4-106, 207); mitten im Raum nur, wer neu dazukommt.
func _figuren_anwenden(raum: CQRaum, betreten := false) -> void:
	var rid := raum.raum_id()
	var im_sitcom := Zustand.ist("W4_KOMMISSAR_IN_SITCOM")
	var plan := {
		"Kommissar": (rid == "savanne" and not im_sitcom) or (rid == "sitcom_kueche" and im_sitcom),
		"SitcomVater":
		(rid == "sitcom_kueche" and not _g("R6")) or (rid == "spukhaus_keller" and _g("R6")),
		"Hyaene": rid == "savanne" and not _g("R4"),
		"Geist": rid == "spukhaus_keller" and not _g("R6"),
		"SuperSiegfried":
		(  # flieht bei KELL_GST_0290
			(rid == "kapitolis" and not _g("R10"))
			or (rid in ["fondue_fabrik", "werbespot_set"] and _g("R10"))
		),
		"Fledermann":
		(
			(rid == "kapitolis" and not _g("R10"))
			or (rid in ["fondue_fabrik", "werbespot_set"] and _g("R10"))
		),
		"WonderWilma":
		(
			(rid == "kapitolis" and not _g("R10"))
			or (rid in ["fondue_fabrik", "werbespot_set"] and _g("R10"))
		),
		"DrWerbepause": rid == "werbespot_set" and not _g("R11c"),
		# vor der Ankunftsszene noch im Rauschen: ploppt bei W4_TEST_FLI_0060 heraus (_flimmer_ploppt, W4-B02);
		"Flimmer":
		(
			# W4_ANKUNFT hält ältere Spielstände (vor dem Schalter W4_FLIMMER_DA) richtig
			(
				rid == "testbild"
				and not _g("R1")
				and (Zustand.ist("W4_FLIMMER_DA") or Zustand.ist("W4_ANKUNFT"))
			)
			or rid == "rauschen"
		),
		"Opa": false,  # nur Stimme aus dem Wohnzimmer (Lichterkette)
		"Nachrichtensprecher": false,  # körperlos, aus dem Schnee
		"JungerZappmann": false,  # nur auf dem Archivband
	}
	for sn in plan:
		if not Bauplan.figur(sn).get("raeume", []).has(rid) and not raum.has_character(sn):
			continue
		var pos := Vector2.INF
		if plan[sn] and (betreten or not raum.has_character(sn)):
			pos = raum.layout_platz(sn)
		Spiel.figur_hier(sn, plan[sn], pos)
	# Props, die erst ein Rätsel freigibt (gesammelte blendet CQRaum schon aus)
	var props := {
		"TasteStumm": _g("R6"), "TasteSendersuchlauf": _g("R11c"), "Drehbuch": not _g("R4c")
	}
	if rid == "kapitolis":
		props["Bettlaken"] = Zustand.ist("W4_LAKEN_GEWORFEN")
	_kopien_anwenden(raum)
	if plan["Geist"]:
		_geist_schweben()
	if rid in GEISTER_ZUG_RAEUME and not _g("R6"):
		_geister_ziehen(raum)
	# Nach der Genre-Tür (R6) sind die Geister geflohen: keine Klickfläche „Geister“ mehr (ChatGPT-Prüfung 19.12.)
	var geister := raum.get_hotspot("Geister") if rid == "spukhaus_keller" else null
	if is_instance_valid(geister):
		geister.visible = not _g("R6")
	for p in raum.get_props():
		if p.script_name == "Drehbuch" and p.has_node("Sprite2D"):
			p.get_node("Sprite2D").hide()  # gemalt ist es unter dem Arm des Erzählers (R6-W4-125)
		if props.has(p.script_name):
			# Auch einblenden, wenn das Rätsel mitten im Raum fällt (Taste Stumm nach der Genre-Tür):
			# sichtbar, solange das Rätsel es freigibt und Max es noch nicht genommen hat
			var g: String = p.bauplan().get("gegenstand", "") if p is CQProp else ""
			var genommen: bool = (
				not g.is_empty() and Zustand.ist_genommen(Bauplan.gegenstand_script_name(g))
			)
			p.visible = props[p.script_name] and not genommen


## Bild nach Text (Fable-Review R6-W4-109, 211): sechs Zombies tanzen im Gleichschritt vor dem Gittertor, bis sie
## übereinanderfallen (danach liegt der Haufen als Deko-Bild aus dem Layout, „nach: W4_ZOMBIES_LIEGEN“); am Aufzug
## stehen zwei Wachen. Die Kopien sind stumme Bilder der Figur (CQFigurKopien) und folgen ihren Bildern.
const ZOMBIE_KOPIEN := [
	# zwei Reihen auf der Tanzfläche, die Figur selbst steht vorn rechts; alle zeigen in dieselbe Richtung
	{pos = Vector2(236, 243)},
	{pos = Vector2(304, 243)},
	{pos = Vector2(372, 243)},
	{pos = Vector2(270, 264)},
	{pos = Vector2(338, 264)},
]
## „Einer verbeugt sich dabei“ (W4_FRIE_MAX_0090): verbeugen macht nur die Figur
const ZOMBIE_FOLGT := ["idle", "talk", "ins_grab", "aufstehen", "umfallen"]
## Mitte des Haufens (Layout „zombie_haufen“): dorthin purzeln sie beim Umfallen
const ZOMBIE_HAUFEN_X := 350.0
const WACHE_KOPIE := [{pos = Vector2(900, 306), spiegeln = true, versatz = 2}]


func _kopien_anwenden(raum: CQRaum) -> void:
	var rid := raum.raum_id()
	var zombie := C.get_character("Zombie") as CQFigur
	if rid == "friedhof" and is_instance_valid(zombie):
		var stehen := not Zustand.ist("W4_ZOMBIES_LIEGEN") and not _g("R5")
		Spiel.figur_hier("Zombie", stehen)
		CQFigurKopien.setzen(raum, zombie, ZOMBIE_KOPIEN if stehen else [], ZOMBIE_FOLGT)
	var wache := C.get_character("Sicherheitsmann") as CQFigur
	if rid == "empfang" and is_instance_valid(wache) and raum.has_character("Sicherheitsmann"):
		if not raum.has_node("Props/Kopien_Sicherheitsmann"):
			CQFigurKopien.setzen(raum, wache, WACHE_KOPIE, ["idle", "seitschritt"])


## Staub über dem Wechsel von den liegenden Zombies zum Haufen (Fund B70)
func _haufen_staub() -> void:
	const STAUB := "res://grafik/ambiente/effekt_staubwolke.png"
	for x in [300.0, 350.0, 400.0]:
		CQEffekte.bildfolge(R.current, STAUB, 5, Vector2(x, 292), 7.0, 60, 0.2, 3.2)
	await Spiel.get_tree().create_timer(0.25).timeout


## Die Zombies fallen übereinander (gewonnener Tanz oder Flimmers Standby): alle kippen um und purzeln dabei
## aufeinander zu, dann liegt der Haufen. gleich: ohne Bewegung, wenn das Tanzfeld das Umfallen schon gezeigt hat.
func _zombies_fallen(gleich := false) -> void:
	if Zustand.ist("W4_ZOMBIES_LIEGEN"):
		return
	var zombie := C.get_character("Zombie") as CQFigur
	var platz := Vector2.INF
	if (
		is_instance_valid(zombie)
		and zombie.is_inside_tree()
		and not CQFigur.gesten_aus()
		and zombie.hat_animation("umfallen")
		and not gleich
	):
		platz = zombie.position
		var alle: Array[Node2D] = [zombie]
		var kopien := R.current.get_node_or_null("Props/Kopien_Zombie") as CQFigurKopien
		if kopien:
			alle.append_array(kopien.knoten())
		var t := zombie.create_tween().set_parallel()
		for k in alle:
			var ziel := ZOMBIE_HAUFEN_X + (k.position.x - 321.0) * 0.35
			t.tween_property(k, "position:x", ziel, 0.45).set_delay(0.35)
		Klang.geraeusch("zombie")
		await zombie.geste("umfallen", true, CQFigur.GESTE_HALTEN)
		await _haufen_staub()
	Zustand.setze("W4_ZOMBIES_LIEGEN")
	if is_instance_valid(R.current) and R.current.raum_id() == "friedhof":
		_figuren_anwenden(R.current)
		if gleich and not CQFigur.gesten_aus():
			await Spiel.get_tree().create_timer(0.3).timeout  # der Haufen im Raum steht, bevor das Tanzfeld verschwindet
	if is_instance_valid(zombie) and platz != Vector2.INF:
		zombie.geste_ende()
		zombie.position = platz


#endregion


#region Ankunft und Räume ##########################################################################
func _raum_betreten(raum: CQRaum) -> void:
	var rid := raum.raum_id()
	_tanz_fehler = 0
	_bildvarianten(rid)
	_comic_look(GENRE.get(rid, "") == "comic")
	if rid == "kapitolis" and not "kapitolis" in _liste("W4_BETRETEN") and not CQFigur.gesten_aus():
		raum.get_prop("Amboss").visible = false  # fällt erst noch; sonst läge er in der Blende schon da
		_gehweg_ganz(raum)
	if rid == "rauschen":  # sonst bleibt das letzte Bild von „ploppen_weg“ stehen (R6-W4-120)
		var f = C.get_character("Flimmer")
		if f is CQFigur and f.is_inside_tree():
			f.geste_ende()
			f._play_idle()
	if rid != "rauschen" and not Zustand.ist("W4_PIXEL_IM_RAUSCHEN"):
		Zustand.setze_wert("W4_MAX_RAUM", rid)
	# Genre-Logik: Max' Gegenstände nehmen das Genre des Senders an
	_genre_zeilen.append_array(_genre_anwenden(GENRE.get(rid, "")))


## Comic-Kanal (W4-G7): Max (auch als Käsemann) und Pixel mit Kontur und Rasterpunkten per Shader;
## beim ersten Mal läuft eine Welle aus Rasterpunkten über das Bild (W4-B40). Sonst Shader aus.
func _comic_look(an: bool) -> void:
	var mat: ShaderMaterial = null
	if an:
		mat = ShaderMaterial.new()
		mat.shader = load("res://shader/comic_figur.gdshader")
	for sn in ["Max", "Pixel"]:
		var c = C.get_character(sn)
		if not is_instance_valid(c):
			continue
		for teil in ["Sprite2D", "Pose"]:
			var sp := c.get_node_or_null(teil) as CanvasItem
			if sp:
				sp.material = mat
	if an and _einmal("W4_COMIC_LOOK_GESEHEN") and not Spiel.testmodus:
		_comic_welle()


func _comic_welle() -> void:
	var ebene := CanvasLayer.new()
	ebene.layer = 60
	var flaeche := ColorRect.new()
	flaeche.set_anchors_preset(Control.PRESET_FULL_RECT)
	flaeche.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var mat := ShaderMaterial.new()
	mat.shader = load("res://shader/comic_wechsel.gdshader")
	flaeche.material = mat
	ebene.add_child(flaeche)
	Spiel.get_tree().root.add_child(ebene)
	var t := ebene.create_tween()
	t.tween_method(
		func(f: float) -> void: mat.set_shader_parameter("fortschritt", f), 0.0, 1.0, 1.1
	)
	t.tween_callback(ebene.queue_free)


## Käse und Banane nehmen das Genre an. Liefert die Zeilen zur Verwandlung, die einmal von selbst
## fallen (Review 21.11., R5-W4-12: vorher nur über Schein-Klickflächen im Raum zu hören); beim
## Betreten erst nach dem Übergang (_genre_zeilen), vorher sind die Figuren noch nicht da.
func _genre_anwenden(genre: String) -> Array:
	var zeilen := []
	match genre:
		"grusel":
			if _hat("fondue_kaese") and _zustand_gegenstand("fondue_kaese") == "normal":
				Zustand.setze_wert("W4_KAESE", "leuchtend")
				zeilen.append("W4_FRIE_PIX_0400")
			if _hat("bananenschale") and _zustand_gegenstand("bananenschale") == "frisch":
				Zustand.setze_wert("W4_BANANE", "faulig")
				zeilen.append("W4_FRIE_MAX_0390")
		"comic":
			if _hat("fondue_kaese") and _zustand_gegenstand("fondue_kaese") == "leuchtend":
				Zustand.setze_wert("W4_KAESE", "Wunderkäse")
				Zustand.loese("R10a")
				zeilen.append("W4_KAPI_MAX_0630")
			if _hat("bananenschale") and _zustand_gegenstand("bananenschale") == "faulig":
				Zustand.setze_wert("W4_BANANE", "Stinkbombe")
				zeilen.append("W4_KAPI_MAX_0620")
	if not zeilen.is_empty():
		Zustand.setze("W4_GENRE_GEMERKT")  # Notizbuch: die Kette Grusel, dann Comic (Prüffund 396)
	return zeilen


## Käse und Banane im Inventar ansehen: die Zeile zum Zustand (R5-W4-12).
func ansehen_inventar_fondue_kaese(_obj, _x) -> bool:
	match _zustand_gegenstand("fondue_kaese"):
		"leuchtend":
			await _sag(
				"W4_FRIE_PIX_0405" if _zaehle("W4_KAESE_LEUCHTET") > 1 else "W4_FRIE_PIX_0400"
			)
		"Wunderkäse":
			await _sag("W4_KAPI_MAX_0635" if _zaehle("W4_KAESE_WUNDER") > 1 else "W4_KAPI_MAX_0630")
		_:
			if GENRE.get(_raum_id(), "") != "comic":
				return false
			await _sag("W4_KAPI_MAX_0645" if _zaehle("W4_KAESE_COMIC") > 1 else "W4_KAPI_MAX_0640")
	return true


func ansehen_inventar_bananenschale(_obj, _x) -> bool:
	match _zustand_gegenstand("bananenschale"):
		"faulig":
			# erst weich und dunkel, im Keller ganz schwarz
			var zeilen := (
				["W4_KELL_MAX_0400", "W4_KELL_MAX_0405"]
				if _raum_id() == "spukhaus_keller"
				else ["W4_FRIE_MAX_0390", "W4_FRIE_MAX_0395"]
			)
			await _sag(zeilen[1 if _zaehle("W4_BANANE_" + _raum_id()) > 1 else 0])
		"Stinkbombe":
			await _sag("W4_KAPI_MAX_0625" if _zaehle("W4_BANANE_BOMBE") > 1 else "W4_KAPI_MAX_0620")
		_:
			if GENRE.get(_raum_id(), "") != "comic":
				return false
			await _sag("W4_KAPI_MAX_0615" if _zaehle("W4_BANANE_COMIC") > 1 else "W4_KAPI_MAX_0610")
	return true


## Figuren mit zweitem Bild (tools/grafik_w4/figuren_stand.py): Fledermann hängt in Kapitolis am Laternenarm,
## der Vater sitzt im Spukhaus-Keller auf der Kiste, Löwe mit Krone nach dem Savannen-Fall, Gepard liegt nach
## dem Sprint.
func _bildvarianten(rid: String) -> void:
	_variante("Fledermann", "fledermann_kopfueber" if rid == "kapitolis" else "")
	_variante("SitcomVater", "sitcom_vater_kiste" if rid == "spukhaus_keller" else "")
	_vater_ohne_dose()
	_variante("Loewe", "loewe_krone" if _g("R4") else "")
	if rid == "savanne" and _g("R4"):
		_loewe_auf_felsen()
	if rid == "savanne":
		_erzaehler_heft(not _hat("drehbuch"))
		# Der Text des Geiers steht unter ihm am Stamm, sonst verdeckt er Kopf und Hände (Runde 9, B64)
		var geier := C.get_character("Geier")
		if is_instance_valid(geier):
			geier.dialog_pos_offset = Vector2(0, 110) / geier.scale.abs()
	_variante("Gepard", "gepard_liegt" if Zustand.ist("W4_GEPARD_LIEGT") or _g("R4b") else "")
	# Käsemann: Max mit Käsemaske und Umhang (tools/grafik_w4/kaesemann.py), nur im Comic-Kanal ab R10,
	# bis er ihn zum ersten Mal verlässt (W4_KAESEMANN_ABGELEGT in _sender_wechseln)
	_variante(
		"Max",
		(
			"max_kaesemann"
			if rid in COMIC_KANAL and _g("R10") and not Zustand.ist("W4_KAESEMANN_ABGELEGT")
			else ""
		)
	)
	if rid == "zappmanns_studio" and int(Zustand.wert("W4_KAMPF", 0)) >= 3 and not _g("R13"):
		_zappmann_sitzt(true)


## Zappmann aufs Sofa (Ruhe und Reden als Sitzbild) oder wieder auf die Beine; mit Geste hinsetzen/aufstehen.
func _zappmann_sitzt(sitzt: bool, mit_geste := false) -> void:
	var c = C.get_character("Zappmann")
	if not c is CQFigur or not c.is_inside_tree() or not c.hat_animation("sitzen"):
		return
	if sitzt:
		c.position = ZAPP_SOFA
		c.update_scale()
		c.walk_to_point = c.to_local(ZAPP_GESPRAECH)
		# Fable-Review R6-AN-305: eigene Redefolge im Sitzen (Mundstufen aus talk), sonst stand ein einziges Bild
		c.talk_animation = "sitzen_reden" if c.hat_animation("sitzen_reden") else "sitzen"
		if mit_geste:
			await c.geste("hinsetzen", true, "sitzen")
		else:
			c.idle_animation = "sitzen"
			c._play_idle()
	else:
		c.talk_animation = "talk"
		c.walk_to_point = Vector2.ZERO
		if mit_geste:
			await c.geste("aufstehen", true, "idle")
		else:
			c.idle_animation = "idle"
			c._play_idle()


## Figur sn auf eine Bildvariante setzen (leer = ihr normales Blatt), nur wenn sie im Raum steht.
## Prüffund 1218: Nach W4_SIT_VAT_0570 ist die Hühner-Keksdose zersprungen. Im normalen Bild steht, redet und
## geht der Vater danach mit leeren Händen (idle_leer, talk_leer, walk_leer aus
## tools/nacharbeit/prueffunde_animation.py nr_1218); die Kisten-Variante hat ohnehin keine Dose.
func _dose_zerspringt() -> void:
	Zustand.setze("W4_KEKSDOSE_KAPUTT")
	_vater_ohne_dose()


## Zur Geste arme_hoch (W4_SIT_VAT_0570) wirft der Vater die Hühnerdose hoch. Bis zum Loslassen ist sie im Bogen
## gezeichnet, danach fliegt sie als eigenes Bild nach oben aus dem Raum; zu W4_SIT_NAR_0580 kommt sie wieder
## herunter und zerspringt (CQEffekte.BILDER). Maße: tools/nacharbeit/gifs25_pixellab.py nr_96.
const DOSE_BILD := "res://grafik/props/w4_huehnerdose.png"
const DOSE_IN_DER_HAND := Vector2(49.5, -168.5)  # Mitte der Dose im Wurfbild, vom Fußpunkt aus (Blattpixel)
const DOSE_LOS := 0.56  # sieben Schritte à 80 ms: ab hier sind die Hände im Bogen leer


func _dose_fliegt() -> void:
	var v = C.get_character("SitcomVater")
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or CQFigur.gesten_aus()
		or not (v is CQFigur and v.is_inside_tree() and v.hat_animation("arme_hoch"))
	):
		return
	var ap: AnimationPlayer = v.get_node("AnimationPlayer")
	var geduld := 3.0  # die Geste beginnt erst mit der nächsten Zeile
	while ap.current_animation != "arme_hoch" or ap.current_animation_position < DOSE_LOS:
		geduld -= v.get_process_delta_time()
		await Spiel.get_tree().process_frame
		if geduld < 0.0 or E.cutscene_skipped or not is_instance_valid(v) or not v.is_inside_tree():
			return
	_dose_zerspringt()  # redet er nach der Geste weiter, sind seine Hände schon leer
	var links: bool = v.get_node("Sprite2D").flip_h
	var seite := -1.0 if links else 1.0
	var dose := Sprite2D.new()
	dose.texture = load(DOSE_BILD)
	dose.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	dose.flip_h = links
	dose.scale = v.scale
	dose.z_index = 50
	dose.position = (
		v.position + Vector2(DOSE_IN_DER_HAND.x * seite, DOSE_IN_DER_HAND.y) * v.scale.y
	)
	v.get_parent().add_child(dose)
	var t := dose.create_tween().set_parallel()
	t.tween_property(dose, "position:y", -40.0, 0.5).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_OUT
	)
	t.tween_property(dose, "position:x", dose.position.x + 14.0 * seite, 0.5)
	t.tween_property(dose, "rotation", TAU * 0.6 * seite, 0.5)
	t.chain().tween_callback(dose.queue_free)


func _vater_ohne_dose() -> void:
	var v = C.get_character("SitcomVater")
	if not v is CQFigur or not v.is_inside_tree():
		return
	var leer: bool = (
		(Zustand.ist("W4_KEKSDOSE_KAPUTT") or _g("R3")) and v.hat_animation("idle_leer")
	)
	var idle_soll := "idle_leer" if leer else "idle"
	if v.idle_animation == idle_soll:
		return
	v.idle_animation = idle_soll
	v.talk_animation = "talk_leer" if leer else "talk"
	v.walk_animation = "walk_leer" if leer else "walk"
	if not v.is_moving and not v.is_talking:
		v.idle()


func _variante(sn: String, variante: String) -> void:
	var c = C.get_character(sn)
	if not c is CQFigur or not c.is_inside_tree():
		return
	var soll := variante if variante != c.objekt_id() else ""
	if c.grafik_variante != soll:
		c.grafik_laden(soll)


## Szene beim ersten Betreten (einmal je Raum)
func _erstes_betreten(rid: String) -> bool:
	if not ERSTES_BETRETEN.has(rid) or not _erstmals(rid):
		return false
	await _szene(ERSTES_BETRETEN[rid])
	return true


func nach_uebergang_testbild(_raum, _x) -> bool:
	if _einmal("W4_ANKUNFT"):
		Zustand.setze("W4_WECHSEL_FREI")
		await _szene(
			[
				_ankunft_liegen.bind(true),
				"W4_TEST_MAX_0010",
				_ankunft_pixel_springt,
				"W4_TEST_PIX_0020",
				_ankunft_liegen.bind(false),
				"W4_TEST_MAX_0030",
				"W4_TEST_PIX_0040",
				"W4_TEST_MAX_0050",
				_flimmer_ploppt,
				"W4_TEST_FLI_0060",
				"W4_TEST_MAX_0070",
				"W4_TEST_FLI_0075",
				"W4_TEST_FLI_0080",
				"W4_TEST_PIX_0090"
			]
		)
		return true
	return false


## Flimmers Auftrag: Er lief bis zum 24.12. gleich mit der Ankunft (2 Minuten 45 ohne Eingabe, R6-W4-130). Jetzt fragt
## der Spieler Flimmer; wer gleich an die Balken geht, hört ihn davor. Wer die Ankunft überspringt, verpasst ihn nicht.
func _flimmer_auftrag() -> bool:
	if _g("R1") or not Zustand.ist("W4_ANKUNFT") or not _einmal("W4_FLIMMER_AUFTRAG"):
		return false
	await _szene(
		[
			"W4_TEST_MAX_0092",
			"W4_TEST_FLI_0094",
			"W4_TEST_MAX_0096",
			"W4_TEST_FLI_0098",
			"W4_TEST_FLI_0100",
			"W4_TEST_MAX_0110",
			"W4_TEST_FLI_0120",
			"W4_TEST_MAX_0130",
			"W4_TEST_PIX_0140"
		]
	)
	return true


func benutzen_flimmer(_obj, _x) -> bool:
	return _raum_id() == "testbild" and await _flimmer_auftrag()


## W4-B02: Flimmer ploppt aus dem Rauschen am rechten Bildrand (Marke „Flimmer“ im Testbild) und bleibt da.
func _flimmer_ploppt() -> void:
	Zustand.setze("W4_FLIMMER_DA")
	var raum := R.current as CQRaum
	if raum == null or raum.raum_id() != "testbild":
		return
	Spiel.figur_hier(
		"Flimmer",
		true,
		raum.get_marker_position("Flimmer") if raum.has_marker("Flimmer") else Vector2.INF
	)
	var f = C.get_character("Flimmer")
	if f is CQFigur and f.is_inside_tree():
		await f.geste("ploppen")


## W4-B02 rückwärts: Flimmer zieht sich ins Rauschen zurück, wenn das Bild steht (nach W4_TEST_PIX_0370).
func _flimmer_weg() -> void:
	var f = C.get_character("Flimmer")
	if f is CQFigur and f.is_inside_tree():
		await f.geste_und_weg("ploppen_weg")


## W4-F04: Max landet rücklings auf dem Testbild, Pixel sitzt auf seiner Brust (W4_TEST_MAX_0010) und
## springt bei W4_TEST_PIX_0020 ab; danach steht Max auf.
const ANKUNFT_BRUST := 36.0  # so hoch sitzt Pixel auf dem liegenden Max
var _pixel_auf_brust := false


func _ankunft_liegen(liegt: bool) -> void:
	_variante("Max", "max_testbild" if liegt else "")
	var p = C.get_character("Pixel")
	if not (p is CQFigur) or not p.is_inside_tree():
		return
	if not liegt:
		if _pixel_auf_brust:  # Szene übersprungen: Pixel nicht in der Luft lassen
			(p.get_node("Sprite2D") as Node2D).position.y += ANKUNFT_BRUST
			_pixel_auf_brust = false
		return
	p.position = C.Max.position + Vector2(-25, 1)
	(p.get_node("Sprite2D") as Node2D).position.y -= ANKUNFT_BRUST
	_pixel_auf_brust = true


func _ankunft_pixel_springt() -> void:
	var p = C.get_character("Pixel")
	if not (p is CQFigur) or not p.is_inside_tree() or not _pixel_auf_brust:
		return
	_pixel_auf_brust = false
	var bild := p.get_node("Sprite2D") as Node2D
	var t := p.create_tween()
	t.tween_property(p, "position", C.Max.position + Vector2(-110, 0), 0.45)
	(
		t
		. parallel()
		. tween_property(bild, "position:y", bild.position.y + ANKUNFT_BRUST, 0.45)
		. set_trans(Tween.TRANS_BACK)
		. set_ease(Tween.EASE_IN)
	)
	await t.finished
	p.schauen_zu(C.Max.position.x)


func nach_uebergang_gluecksrad(_raum, _x) -> bool:
	if _g("R1") and not _g("R2"):
		return await _quiz_begruessung()
	return false


func nach_uebergang_sitcom_kueche(_raum, _x) -> bool:
	var erst := await _erstes_betreten("sitcom_kueche")
	if Zustand.ist("W4_KOMMISSAR_KOMMT"):
		Zustand.setze("W4_KOMMISSAR_KOMMT", false)
		await _besuch_r3()
		return true
	return erst


func nach_uebergang_savanne(_raum, _x) -> bool:
	return await _erstes_betreten("savanne")


func nach_uebergang_friedhof(_raum, _x) -> bool:
	if _erstmals("friedhof"):
		await _szene(["W4_FRIE_NAR_0040", "W4_FRIE_MAX_0050", "W4_FRIE_PIX_0060"])
		return true
	return false


func nach_uebergang_spukhaus_keller(_raum, _x) -> bool:
	return await _erstes_betreten("spukhaus_keller")


func nach_uebergang_spukhaus_halle(_raum, _x) -> bool:
	return await _erstes_betreten("spukhaus_halle")


func nach_uebergang_kapitolis(_raum, _x) -> bool:
	if "kapitolis" in _liste("W4_BETRETEN"):
		return false
	_amboss_holen()
	var fertig := await _erstes_betreten("kapitolis")
	_amboss_da()  # falls übersprungen
	return fertig


## Der Amboss liegt erst in seinem Krater, wenn er vom Himmel gefallen ist (Runde 9, B55: Vorher steckte er schon
## beim Betreten im Boden, und zum Satz fiel ein zweiter, kleinerer).
const AMBOSS_FLUG := preload("res://grafik/props/amboss_faellt.png")
const AMBOSS_FALL := 0.38


func _amboss_holen() -> void:
	var prop := R.current.get_prop("Amboss") if is_instance_valid(R.current) else null
	if CQFigur.gesten_aus() or not is_instance_valid(prop):
		return
	prop.visible = false
	_gehweg_ganz(R.current)
	Spiel.zeile_gesagt.connect(_amboss_faellt)


## Der Krater ist ins Raumbild gemalt. Bis der Amboss ihn schlägt, liegt darüber ein Stück heiler Gehweg.
const GEHWEG_GANZ := preload("res://grafik/props/kapitolis_gehweg_ganz.png")
var _gehweg: Sprite2D


func _gehweg_ganz(raum) -> void:
	if CQFigur.gesten_aus() or is_instance_valid(_gehweg) or not raum.has_node("Props/Background"):
		return
	var bg := raum.get_node("Props/Background") as Node2D
	_gehweg = Sprite2D.new()
	_gehweg.texture = GEHWEG_GANZ
	_gehweg.centered = false
	_gehweg.position = Vector2(330, 295)
	_gehweg.z_index = bg.z_index
	bg.add_sibling(_gehweg)


func _krater_auf() -> void:
	if is_instance_valid(_gehweg):
		_gehweg.queue_free()


## Bildmitte des Ambosses: Der Raum legt die Position für die Tiefe an die Unterkante und schiebt das Bild hoch
func _amboss_ort(prop: Node2D) -> Vector2:
	var bild := prop.get_node_or_null("Sprite2D") as Sprite2D
	return bild.global_position + bild.offset * prop.scale if bild else prop.position


func _amboss_da() -> void:
	if Spiel.zeile_gesagt.is_connected(_amboss_faellt):
		Spiel.zeile_gesagt.disconnect(_amboss_faellt)
	var prop := R.current.get_prop("Amboss") if is_instance_valid(R.current) else null
	_krater_auf()
	if is_instance_valid(prop):
		prop.visible = true


func _amboss_faellt(zeile: String) -> void:
	if zeile != "W4_KAPI_NAR_0050":
		return
	Spiel.zeile_gesagt.disconnect(_amboss_faellt)
	var pix := C.get_character("Pixel") as CQFigur
	var prop := R.current.get_prop("Amboss")
	if pix == null or not pix.is_inside_tree() or not is_instance_valid(prop):
		_amboss_da()
		return
	var raum := R.current
	var sp := Sprite2D.new()
	sp.texture = AMBOSS_FLUG
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = 60
	var kopf := pix.position + Vector2(0, -58)
	sp.position = Vector2(kopf.x, -50.0)
	raum.add_child(sp)
	var t := sp.create_tween()
	t.tween_property(sp, "position", kopf, AMBOSS_FALL).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_IN
	)
	await t.finished
	if not is_instance_valid(raum) or raum != R.current:
		return
	CQEffekte.wackeln(2.0, 0.4)
	pix.strecken(Vector2(1.35, 0.45), 0.5)
	pix.geste("benommen", false)
	Spiel.effekt_einmal("w4_sternchen", 16, pix.position + Vector2(-4, -78), 6.0)
	# Er prallt ab und schlägt daneben seinen Krater
	var von := sp.position
	var nach := _amboss_ort(prop)
	var ab := sp.create_tween()
	ab.tween_method(
		func(k: float): sp.position = von.lerp(nach, k) + Vector2(0, -56.0 * 4.0 * k * (1.0 - k)),
		0.0,
		1.0,
		0.5
	)
	await ab.finished
	if is_instance_valid(sp):
		sp.queue_free()
	if is_instance_valid(raum) and raum == R.current:
		_krater_auf()
		prop.visible = true
		CQEffekte.wackeln(1.5, 0.3)


func nach_uebergang_fondue_fabrik(_raum, _x) -> bool:
	return await _erstes_betreten("fondue_fabrik")


func nach_uebergang_werbespot_set(_raum, _x) -> bool:
	if _erstmals("werbespot_set"):
		var zeilen := [
			"W4_WERB_WER_0010",
			"W4_WERB_MAX_0020",
			"W4_WERB_WER_0030",
			"W4_WERB_MAX_0040",
			"W4_WERB_PIX_0050",
			"W4_WERB_WER_0060",
			"W4_WERB_MAX_0070",
			"W4_WERB_WER_0080",
			"W4_WERB_MAX_0090"
		]
		if not _hat("handy"):  # Handy in Welt 2 verbraucht oder in der Fundkiste geblieben
			zeilen[5] = "W4_WERB_WER_0062"
			zeilen[6] = "W4_WERB_MAX_0072"
		if not _hat("taste_stumm"):
			zeilen.append("W4_WERB_PIX_0510")
		await _szene(zeilen)
		return true
	return false


func nach_uebergang_empfang(_raum, _x) -> bool:
	return await _erstes_betreten("empfang")


func nach_uebergang_kellerarchiv(_raum, _x) -> bool:
	return await _erstes_betreten("kellerarchiv")


func nach_uebergang_zappmanns_studio(_raum, _x) -> bool:
	return await _erstes_betreten("zappmanns_studio")


func nach_uebergang_rauschen(_raum, _x) -> bool:
	var n := _zaehle("W4_RAUSCHEN_BESUCHE")
	if n == 1:
		await _szene(["W4_RAU_PIX_0010", "W4_RAU_FLI_0020", "W4_RAU_FLI_0040", "W4_RAU_MAX_0340"])
	elif n == 2:
		Klang.geraeusch("gong")
		await _szene(["W4_RAU_NAR_0190", "W4_RAU_PIX_0200", "W4_RAU_MAX_0210"])
	elif n == 3:
		await _szene(["W4_RAU_NSP_0150", "W4_RAU_PIX_0160"])
	elif n == 5:
		await _sag("W4_RAU_NSP_0170")
	elif not _g("R4"):
		await _sag("W4_RAU_NSP_0180")
	return true


#endregion


#region Sender: Umschalten, Programmzeitschrift, Rauschen ##########################################
func benutzen_inventar_taste_umschalten(_obj, _x) -> bool:
	await _umschalten()
	return true


func benutzen_inventar_billig_fernbedienung(_obj, _x) -> bool:
	await _umschalten()
	return true


func kombi_billig_fernbedienung_programmzeitschrift() -> bool:
	await _sag("W4_FERN_MAX_0250")
	return true


func _umschalten() -> void:
	var rid := _raum_id()
	if rid == "zappmanns_studio" and not _g("R13"):
		await _sag("W4_FERN_MAX_0270")
		return
	if _einmal("W4_UMGESCHALTET"):
		await _szene(["W4_FERN_MAX_0050", "W4_RAU_FLI_0050", "W4_RAU_MAX_0060"])
	var ziele := []
	for k in KANAELE:
		if k != rid and (_g(KANAL_FREI[k]) or k == "friedhof"):
			ziele.append(k)
	var texte: Array = ziele.map(func(k): return "UI_RAUM_" + k.to_upper())
	texte.append("UI_MENUE_ZURUECK")
	var wahl := await Spiel.auswahl(texte)
	if wahl < 0 or wahl >= ziele.size():
		return
	var ziel: String = ziele[wahl]
	if ziel == "friedhof" and not _g("R5a"):
		# Mitternachts-TV läuft nur um Mitternacht: erst die Pausentafel mit dem schlafenden Geist (W4-N03)
		await Spiel.nahansicht_zeigen("pausentafel")
		await _szene(["W4_FRIE_MAX_0010", "W4_FRIE_PIX_0020"])
		for z in _genre_anwenden("grusel"):  # R5-W4-05: die Pausentafel zählt als Mitternachts-TV
			await _sag(z)
		if _hat("taste_rueckspulen"):
			await _sag("W4_FRIE_MAX_0030")
		return
	await _sender_wechseln(ziel, rid)


## Sprung in einen Sender. Kommissar und Bonusrunde hängen am Umschalten.
## gedrueckt: Max hat eben erst gedrückt (Suchlauf), er tut es nicht gleich noch einmal
func _sender_wechseln(ziel: String, von := "", gedrueckt := false) -> void:
	if von == "sitcom_kueche" and Zustand.ist("W4_KOMMISSAR_IN_SITCOM"):
		await _sag("W4_SIT_MAX_0660")
		Zustand.setze("W4_KOMMISSAR_IN_SITCOM", false)
	# R5-W4-01: nur wenn Max weiß, wen die Dose erwartet (Dose oder Vater gefragt)
	if (
		von == "savanne"
		and ziel == "sitcom_kueche"
		and Zustand.ist("W4_KOMMISSAR_FOLGT")
		and Zustand.ist("W4_BESUCH_BEKANNT")
		and not _g("R3")
		and _hat("billig_fernbedienung")
	):
		Zustand.setze("W4_KOMMISSAR_KOMMT")
	Zustand.setze("W4_KOMMISSAR_FOLGT", false)
	# Käsemann gibt es nur im Comic-Kanal (Entscheidung 26. Nov. 2026): beim ersten Verlassen Maske ab
	if (
		von in COMIC_KANAL
		and not ziel in COMIC_KANAL
		and _g("R10")
		and _einmal("W4_KAESEMANN_ABGELEGT")
	):
		await _sag("W4_FERN_MAX_0280")
	await _bild_umschalten(ziel, gedrueckt)


## Max drückt, das Bild versinkt im Rauschen, darunter wechselt der Raum, und das Rauschen gibt den neuen Sender
## frei; erst dann kommt der Satz dazu (_sender_steht). Vorher wurde das alte Bild wieder klar, der Erzähler sagte
## „Der neue Sender steht“, und danach blendete der Raum schwarz über (30.12.2026).
var _umgeschaltet := false


func _bild_umschalten(ziel: String, gedrueckt: bool) -> void:
	if not CQFigur.gesten_aus():
		var m := C.get_character("Max") as CQFigur
		if not gedrueckt and m and m.is_inside_tree() and m.hat_animation("fernbedienung_druecken"):
			m.geste("fernbedienung_druecken", false)
			await Spiel.get_tree().create_timer(TASTE_GEDRUECKT).timeout
		_tv_effekt("kanal_999" if ziel == "empfang" else "umschalten", 0.0, "umschalten")
		await _tv_blende(0.0, 0.5, 0.35)
		if m:
			m.geste_ende()
	else:
		Klang.geraeusch("umschalten")
	I.active = null
	Spiel.herkunft_raum = ""
	_umgeschaltet = true
	await R.goto_room(Bauplan.raum_script_name(ziel), not is_instance_valid(_tv_ebene))


## Im neuen Raum: Max hält die Fernbedienung noch hoch und lässt sie sinken, während das Rauschen vergeht.
func _sender_steht() -> void:
	_umgeschaltet = false
	var m := C.get_character("Max") as CQFigur
	if m and m.is_inside_tree() and C.player == m and not CQFigur.gesten_aus():
		m.geste("fernbedienung_druecken", false, "", 13)
	_rauschen_vergeht()
	await _sag("W4_FERN_NAR_0060")


func _rauschen_vergeht() -> void:
	var ebene := _tv_ebene
	await _tv_blende(0.5, 1.0, 0.6)
	if is_instance_valid(ebene):
		(ebene.get_child(0) as CanvasItem).hide()
		if ebene.get_child_count() > 1:  # „CH 999“ steht noch einen Augenblick
			await Spiel.get_tree().create_timer(1.4).timeout
	if is_instance_valid(ebene):
		ebene.queue_free()


func _tv_blende(von: float, bis: float, dauer: float) -> void:
	if not is_instance_valid(_tv_ebene):
		return
	var mat := (_tv_ebene.get_child(0) as CanvasItem).material as ShaderMaterial
	var t := _tv_ebene.create_tween()
	t.tween_method(
		func(f: float) -> void: mat.set_shader_parameter("fortschritt", f), von, bis, dauer
	)
	await t.finished


func benutzen_inventar_programmzeitschrift(_obj, _x) -> bool:
	if _einmal("W4_ZEITSCHRIFT_BENUTZT"):
		await _sag("W4_FERN_MAX_0240")
	var texte: Array = ZEITSCHRIFT.map(func(e): return e[1])
	if _g("R12a"):
		texte[5] = "UI_W4_ZS_KANAL_999"
	# Prüffund 79: Fehlt vor der Tür im Spukhauskeller nur noch der Werbespot, ist der Kasten markiert
	if _g("R3") and _g("R4") and not _g("R11a"):
		texte[2] = "» " + tr(texte[2])
	texte.append("UI_MENUE_ZURUECK")
	var wahl := await Spiel.auswahl(texte)
	if wahl < 0 or wahl >= ZEITSCHRIFT.size():
		return true
	var e: Array = ZEITSCHRIFT[wahl]
	await _zeitschrift_gefunden(e[0])
	match e[0]:
		"2015":
			await _sag(e[2])
			Zustand.setze("W4_FOLGE_2015_GELESEN")
			if Zustand.ist("W4_MUTTER_FONDUE"):
				Zustand.loese("R4a")  # die Mutter hat das Fondue schon bestätigt
		"mitternacht":
			await _sag(e[2])
			if _g("R2"):
				Zustand.loese("R5a")
				await _sender_wechseln("friedhof", _raum_id())
		"werbespot":
			await _sag(e[2])
			if _g("R2"):
				Zustand.loese("R11a")
				await _sender_wechseln("werbespot_set", _raum_id())
		"kanal_999":
			if _g("R12a"):
				await _sag("W4_FERN_MAX_0230")
				if not _raum_id() in SENDERZENTRALE:
					await _sender_wechseln("empfang", _raum_id())
			else:
				await _sag(e[2])
		_:
			await _sag(e[2])
	return true


## Errungenschaft Zapp-Meister: jeder Eintrag der Programmzeitschrift einmal angeklickt, der
## leere Kanal erst, wenn er Kanal 999 heißt.
func _zeitschrift_gefunden(eintrag: String) -> void:
	if eintrag == "kanal_999" and not _g("R12a"):
		return
	var gefunden := _liste("W4_ZEITSCHRIFT_GEFUNDEN")
	if not eintrag in gefunden:
		gefunden.append(eintrag)
		Zustand.setze_wert("W4_ZEITSCHRIFT_GEFUNDEN", gefunden)
	if gefunden.size() >= ZEITSCHRIFT.size():
		Zustand.setze("W4_ALLE_KANAELE")


## Porträt im Empfang: Max liest das Messingschild vor (W4_EMPF_MAX_0250), dazu die Nahansicht (W4-N02).
func ansehen_portraet(obj, _x) -> bool:
	if obj is Object:
		await obj.ansehen()
	await Spiel.nahansicht_zeigen("messingschild")
	return true


func ansehen_inventar_programmzeitschrift(_obj, _x) -> bool:
	if Zustand.ist("W4_ZEITSCHRIFT_ANGESEHEN"):
		await _sag("W4_FERN_PIX_0160")
		return true
	Zustand.setze("W4_ZEITSCHRIFT_ANGESEHEN")
	await _sag("W4_FERN_MAX_0150")
	await Spiel.nahansicht_zeigen("programmzeitschrift")
	return true


## Pixel krabbelt am Rand des Testbilds ins Rauschen (ab R1).
func pixel_rauschen_am_rand(_obj, _x) -> bool:
	if not Spiel.ist_pixel() or not _g("R1"):
		return false
	Zustand.setze("W4_PIXEL_IM_RAUSCHEN")
	Spiel.herkunft_raum = ""
	await R.goto_room(Bauplan.raum_script_name("rauschen"))
	return true


## Kriechweg: in einen Sender spähen oder zurück zu Max.
func benutzen_kriechweg(obj, x) -> bool:
	return await pixel_kriechweg(obj, x)


## Das zweite leuchtende Tor rechts führt in dieselben Sender (R6-W4-122).
func benutzen_kriechweg_rechts(obj, x) -> bool:
	return await pixel_kriechweg(obj, x)


func pixel_kriechweg_rechts(obj, x) -> bool:
	return await pixel_kriechweg(obj, x)


func ansehen_kriechweg_rechts(_obj, _x) -> bool:
	await _sag("W4_RAU_PIX_0335" if _zaehle("W4_ANSEHEN_TOR_RECHTS") > 1 else "W4_RAU_PIX_0330")
	return true


func pixel_kriechweg(_obj, _x) -> bool:
	var ziele := SPAEHEN.keys().filter(func(k): return _g(KANAL_FREI[k]) or k == "friedhof")
	var texte: Array = ziele.map(func(k): return "UI_RAUM_" + k.to_upper())
	texte.append("UI_MENUE_ZURUECK")
	var wahl := await Spiel.auswahl(texte)
	if wahl >= 0 and wahl < ziele.size():
		var k: String = ziele[wahl]
		await _sag("W4_RAU_PIX_0110" if k == "friedhof" and _g("R5") else SPAEHEN[k])
		return true
	Zustand.setze("W4_PIXEL_IM_RAUSCHEN", false)
	C.player = C.get_character("Pixel")
	Spiel.herkunft_raum = ""
	await R.goto_room(Bauplan.raum_script_name(str(Zustand.wert("W4_MAX_RAUM", "testbild"))))
	return true


#endregion

#region Tasten #####################################################################################
## W4-B41 bis B46: Videostörung beim Druck auf eine Taste (shader/tv_stoerung.gdshader) und die Anzeige oben
## rechts wie bei einem alten Videorekorder. Läuft neben der Szene her, ohne sie aufzuhalten. Stumm (B44) zeigt
## sein Symbol schon über die Untertitel.
const TV_GOLD := Color("ffd24a")
const TV_ART := {
	"umschalten": 0, "taste_pause": 1, "taste_rueckspulen": 2, "taste_sendersuchlauf": 3
}
const TV_ANZEIGE := {
	"taste_pause": "II",
	"taste_rueckspulen": "<<",
	"taste_sendersuchlauf": "CH 1",
	"kanal_999": "CH 999"
}
const TV_DAUER := {"taste_pause": 1.4, "taste_rueckspulen": 1.6, "taste_sendersuchlauf": 1.4}
## So lange braucht Max, bis die Fernbedienung oben ist und er drückt (fernbedienung_druecken, suchlauf).
## Vorher rauschte das Bild schon, während er sie noch aus der Tasche zog (30.12.2026).
const TASTE_GEDRUECKT := 1.05
## Das Zeichen (II, <<) bleibt stehen, bis der Satz zur Taste zu Ende ist
var _tv_halten := false
var _tv_ebene: CanvasLayer = null


func _tv_loslassen() -> void:
	_tv_halten = false
	if is_instance_valid(_tv_ebene):
		_tv_ebene.queue_free()


## Umschalten (auch auf 999) bleibt im vollen Rauschen stehen, bis _rauschen_vergeht es wieder wegnimmt.
func _tv_effekt(art: String, verzug := 0.0, geraeusch := "") -> void:
	if Spiel.testmodus or E.cutscene_skipped:
		if geraeusch != "":
			Klang.geraeusch(geraeusch)
		return
	if verzug > 0.0 and C.player == C.get_character("Max"):
		var uhr := Spiel.get_tree().create_timer(verzug)
		uhr.timeout.connect(_tv_effekt.bind(art, 0.0, geraeusch))
		return
	if geraeusch != "":
		Klang.geraeusch(geraeusch)
	var dauer: float = TV_DAUER.get(art, 1.0)
	var ebene := CanvasLayer.new()
	ebene.layer = 60
	if is_instance_valid(_tv_ebene):
		_tv_ebene.queue_free()
	_tv_ebene = ebene
	var flaeche := ColorRect.new()
	flaeche.set_anchors_preset(Control.PRESET_FULL_RECT)
	flaeche.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var mat := ShaderMaterial.new()
	mat.shader = load("res://shader/tv_stoerung.gdshader")
	mat.set_shader_parameter("art", TV_ART.get(art, 0))
	mat.set_shader_parameter("weich", 0.0 if CQEffekte.flackern_erlaubt() else 1.0)
	flaeche.material = mat
	ebene.add_child(flaeche)
	if TV_ANZEIGE.has(art):
		ebene.add_child(_tv_zeichen(art, dauer))
	Spiel.get_tree().root.add_child(ebene)
	if TV_ART.get(art, 0) == 0:
		return
	var t := ebene.create_tween()
	t.tween_method(
		func(f: float) -> void: mat.set_shader_parameter("fortschritt", f), 0.0, 1.0, dauer
	)
	t.tween_callback(flaeche.hide)
	if art == "taste_sendersuchlauf":
		t.tween_interval(1.8)  # die goldene 999 bleibt kurz stehen
	t.tween_callback(_tv_fertig.bind(ebene))


func _tv_fertig(ebene: CanvasLayer) -> void:
	if not _tv_halten:
		ebene.queue_free()


## Anzeige oben rechts; blinkt, beim Suchlauf zählt sie hoch, bis die 999 in Gold einrastet.
func _tv_zeichen(art: String, dauer: float) -> Label:
	var l := Label.new()
	l.text = TV_ANZEIGE[art]
	l.position = Vector2(440, 44)  # unter dem Pfotenknopf
	l.size = Vector2(186, 40)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	l.add_theme_font_override("font", load("res://schriften/nunito-extrabold.ttf"))
	l.add_theme_font_size_override("font_size", 26)
	l.add_theme_color_override("font_color", TV_GOLD if art == "kanal_999" else Color("5dff6a"))
	l.add_theme_color_override("font_outline_color", Color("10301a"))
	l.add_theme_constant_override("outline_size", 6)
	l.ready.connect(_tv_zeichen_bewegen.bind(l, art, dauer), CONNECT_ONE_SHOT)
	return l


func _tv_zeichen_bewegen(l: Label, art: String, dauer: float) -> void:
	var t := l.create_tween()
	if art == "taste_sendersuchlauf":
		for k in [7, 18, 33, 52, 71, 96, 140, 260, 512, 777, 999]:
			t.tween_interval(dauer / 12.0)
			t.tween_callback(func() -> void: l.text = "CH %d" % k)
		t.tween_callback(l.add_theme_color_override.bind("font_color", TV_GOLD))
	elif art != "kanal_999":
		t.set_loops()
		t.tween_property(l, "modulate:a", 0.35 if CQEffekte.flackern_erlaubt() else 0.8, 0.25)
		t.tween_property(l, "modulate:a", 1.0, 0.25)


## Taste allein (oid leer) oder auf ein Objekt/eine Figur. Erst die Rätsel, dann die Gags.
func _taste(t: String, oid: String) -> bool:
	var rid := _raum_id()
	if t in TV_ART:
		var suchlauf := t == "taste_sendersuchlauf" and not rid in SENDERZENTRALE and not _g("R12a")
		_tv_effekt(t, TASTE_GEDRUECKT if suchlauf else 0.0)
	if rid == "zappmanns_studio" and int(Zustand.wert("W4_KAMPF", 0)) > 0 and not _g("R13"):
		await _kampf(t)
		return true
	match t:
		"taste_rueckspulen":
			if rid == "friedhof" and not _g("R5"):
				await _zombies_zurueck()
				return true
			if rid == "fondue_fabrik" and not _g("R10c"):
				await _einzelbilder()
				return true
			if rid == "werbespot_set" and not _g("R11b"):
				await _sag("W4_WERB_MAX_0140")
				return true
		"taste_pause":
			if rid == "werbespot_set" and not _g("R11b"):
				await _sag("W4_WERB_MAX_0130")
				return true
			if (
				rid == "empfang"
				and oid in ["", "sicherheitsmann"]
				and Zustand.ist("W4_CODE_EINGEGEBEN")
				and not _g("R12b")
			):
				await _wachen_einfrieren()
				Zustand.loese("R12b")
				Zustand.loese("R12")
				return true
		"taste_stumm":
			if (
				rid == "werbespot_set"
				and oid in ["", "autoplay_countdown", "dr_werbepause"]
				and not _g("R11b")
			):
				await _szene(
					[
						"W4_WERB_NAR_0100",
						"W4_WERB_MAX_0110",
						_werbepause_springt,
						"W4_WERB_WER_0120",
						_werbepause_aufs_podest
					]
				)
				Zustand.loese("R11b")
				return true
		"taste_untertitel":
			if oid == "empfangsdame":
				await _szene(["W4_EMPF_MAX_0150", "W4_EMPF_MAX_0160"])
				Zustand.setze("W4_CODE_BEKANNT")
				return true
		"taste_sendersuchlauf":
			if not rid in SENDERZENTRALE:
				if not _g("R12a"):
					await _sag("W4_EMPF_NAR_0010")
					Zustand.loese("R12a")
					await _sender_wechseln("empfang", rid, true)
				else:
					await _sag("W4_TAST_MAX_0200")
					await _sender_wechseln("empfang", rid)
				return true
		"splitscreen_adapter":
			if rid == "spukhaus_keller":
				if _g("R6"):
					await _sag("W4_KELL_MAX_0390")
				elif oid in ["roehrenfernseher", "verkettete_tuer", ""]:
					await _genre_tuer()
				else:
					return false
				return true
			if rid != "zappmanns_studio":
				await _sag("W4_FERN_MAX_0140")
				return true
	if t == "taste_untertitel" and oid == "pixel":
		return await kombi_taste_untertitel_pixel()
	if t == "taste_pause" and oid.is_empty() and rid == "spukhaus_halle":
		if not _g("R7"):
			await _taste_satz(t, "W4_HALL_MAX_0540")
		else:
			await _taste_satz(
				t, "W4_HALL_MAX_0510" if _zaehle("W4_PAUSE_HALLE") == 1 else "W4_TAST_MAX_0150"
			)
		return true
	if (
		t == "taste_untertitel"
		and oid == "gerd_glueck"
		and Zustand.ist("W4_GERD_PUPPEN_GEFRAGT")
		and _einmal("W4_GERD_UNTERTITEL_PUPPEN")
	):
		await _sag("W4_TAST_MAX_0210")
		return true
	if rid == "spukhaus_keller" and oid.is_empty() and t != "taste_stumm" and _g("R6"):
		return false  # Geister weg, Tür offen: die Kellerzeilen passen nicht mehr (R6-W4-223)
	if oid.is_empty() and TASTE_RAUM.get(t, {}).has(rid):
		await _taste_satz(t, TASTE_RAUM[t][rid])
		return true
	if TASTE_FIGUR.get(t, {}).has(oid):
		await _taste_satz(t, TASTE_FIGUR[t][oid], oid)
		return true
	return false


## Satz zu einer Taste; solange er läuft, tut der Raum, was Max beschreibt, und das Zeichen oben rechts bleibt
func _taste_satz(t: String, zeile: String, oid := "") -> void:
	_tv_halten = true
	var bild := CQW4Tasten.new()
	await bild.an(t, oid)
	await _sag(zeile)
	_tv_loslassen()
	await bild.aus()


## Gegenstand auf Pixel im Raum gezogen: dasselbe wie auf sein Feld in der Leiste (R6-W4-210)
func gegenstand_pixel(_obj, iid) -> bool:
	if iid == "bettlaken":
		return await kombi_bettlaken_pixel()
	return false


func kombi_taste_untertitel_pixel() -> bool:
	await _sag("W4_TAST_PIX_0140")
	return true


func ansehen_inventar_taste_pause(_obj, _x) -> bool:
	await _sag("W4_FERN_MAX_0075" if _zaehle("W4_ANSEHEN_PAUSE") > 1 else "W4_FERN_MAX_0070")
	return true


#endregion


#region R1 Testbild und R2 Glücksrad ###############################################################
## Max sieht keine Ordnung in den Balken (Zeilen aus dem Bauplan, 0270, 0280).
func benutzen_balken(_obj, _x) -> bool:
	if _g("R1"):
		await _sag("W4_TEST_PIX_0380")
		return true
	return await _flimmer_auftrag()


## Pixel (als Figur oder auf die Balken gezogen) sortiert in Graustufen von hell nach dunkel.
func pixel_balken(_obj, _x) -> bool:
	if _g("R1"):
		await _sag("W4_TEST_PIX_0380")
		return true
	await _flimmer_auftrag()
	await _sag("W4_TEST_PIX_0290")
	# Minispiel (Review 21.11., R5-W4-08 c): Pixel tauscht die Balken in Graustufen von Hand
	var feld := Spiel.minispiel_oeffnen(BALKEN_FELD)
	feld.zeigen(CQTestbildBalken.new())
	var ergebnis: String = await feld.runde()
	while ergebnis == "falsch":
		await _sag("W4_TEST_PIX_0300")
		if feld.automatik():
			break
		# Offen bleiben: Vorher ging das Fenster zu und die ganze Anordnung war weg (R6-W4-124)
		ergebnis = await feld.runde()
	Spiel.minispiel_schliessen()
	if ergebnis != "fertig":
		return true
	# Die Balken im Raum stehen sofort so, wie Pixel sie sortiert hat (hintergrund_nach im Layout), sie hängen
	# aber noch verschieden tief. Zum Satz „Die Balken rasten ein“ schnappen sie hoch (Runde 9, C137).
	Zustand.setze("W4_BALKEN_SORTIERT")
	_balken_lose()
	await _szene(
		[
			"W4_TEST_PIX_0310",
			_testbild_glitzern_gleich,
			"W4_TEST_NAR_0320",
			"W4_TEST_FLI_0330",
			"W4_TEST_MAX_0340",
			"W4_TEST_GER_0350",
			"W4_TEST_MAX_0360",
			"W4_TEST_PIX_0370",
			_flimmer_weg
		]
	)
	Zustand.loese("R1")
	I.active = null
	C.player = C.Max
	Spiel.figur_gewechselt.emit(C.player)
	Spiel.herkunft_raum = ""
	await R.goto_room(Bauplan.raum_script_name("gluecksrad"))
	return true


## Fragerunde: falsche Antworten kosten nichts, Gerd stellt dieselbe Frage neu.
func _fragen(fragen: Array, bonus := false) -> void:
	for f in fragen:
		var fehler := 0
		while true:
			await _sag(f[0])
			var karte := _quizkarte(f[0])
			var antworten: Array = karte.antworten
			if bonus:
				antworten.append("W4_BONU_MAX_0150")  # kurz wegschalten und nachsehen
			var wahl := await Spiel.auswahl(antworten, karte.frage)
			if bonus and wahl == 3:
				await _bonus_pause()
				continue
			if wahl == f[1]:
				await _szene(f[2])
				break
			# Gerds Antworten stehen in der Reihenfolge der falschen Buchstaben. Vorher zählte der Abstand zur
			# richtigen Antwort, und in der Bonusrunde kam die Zeile zur anderen Antwort (R6-W4-116).
			var falsch: Array = f[3]
			await _sag(falsch[0] if wahl == (1 if f[1] == 0 else 0) else falsch[1])
			fehler += 1
			if fragen == QUIZ and fehler == 1 and f == QUIZ[0]:
				await _sag("W4_GLUE_MAX_0100")


## Frage und Antworten aus Gerds Zeile, damit beide in der Auswahl stehen bleiben („Antwort A“ bis „C“ ohne
## Text zwang zum Merken oder Neuladen; Review 23.12., R6-W4-110). Passt der Aufbau nicht, gilt die alte Liste.
func _quizkarte(zeile: String) -> Dictionary:
	var teile: Array = []
	for b in Spiel.blasen(zeile):
		teile.append(tr(b))
	var text := " ".join(teile)
	var a := text.find("A: ")
	var b := text.find(" B: ", a)
	var c := text.find(" C: ", b)
	if a < 0 or b < 0 or c < 0:
		return {frage = "", antworten = ANTWORTEN.duplicate()}
	var frage := text.left(a).strip_edges()
	return {
		frage = frage.substr(frage.rfind("! ") + 2) if "! " in frage else frage,
		antworten =
		[text.substr(a, b - a), text.substr(b, c - b), text.substr(c)].map(
			func(t): return t.strip_edges().trim_suffix(".")
		)
	}


## Max schaltet mitten in der Bonusrunde weg: Gerd wirbt für sich selbst, bis Max zurück ist.
func _bonus_pause() -> void:
	await _sag("W4_BONU_MAX_0150")
	var werbung := ["W4_BONU_GER_0160", "W4_BONU_GER_0170", "W4_BONU_GER_0180"]
	await _sag(werbung[(_zaehle("W4_BONUS_PAUSEN") - 1) % werbung.size()])
	# Prüffund 240: Wegschalten heißt nachsehen; die Programmzeitschrift geht dabei auf
	if _hat("programmzeitschrift"):
		await Spiel.nahansicht_zeigen("programmzeitschrift")
	await _sag("W4_BONU_GER_0190")
	if _einmal("W4_BONUS_KATER_UNTER_MENSCHEN"):
		await _sag("W4_BONU_PIX_0200")


## Gerd geht vor „dreht das Rad an“ (Geste rad_drehen) ans Glücksrad und danach zurück ans Pult (Raumprüfung
## 24.12.2026: vom Pult aus griff die Faust 140 px neben dem Rad ins Leere; Sebastian: „ja lasse ihn ans rad gehen“).
## Weg: Gerd steht hinter dem Pult (Vordergrund ab Fuß 299, x 328–416), kommt links dahinter hervor und tritt erst
## dort nach vorn (Fund B72, 27.12.2026: vorher sprang er durchs Pult nach vorn). Die Kiste steht seit 24.12.
## hinten an der Wand (x 219–289, Unterkante 284,
## tools/nacharbeit/gluecksrad_kiste.py), der Radfuß endet bei x 212. Zurück denselben Weg.
const GERD_WEG := [Vector2(300, 298), Vector2(270, 302)]
var _gerd_pult := Vector2.ZERO
var _gerd_blick_links := true


func _gerd_ans_rad(hin: bool) -> void:
	var g := Spiel.figur("GER") as CQFigur
	if not is_instance_valid(g):
		return
	if hin:
		_gerd_pult = g.position
		_gerd_blick_links = g.has_node("Sprite2D") and g.get_node("Sprite2D").flip_h
	elif _gerd_pult == Vector2.ZERO:
		return
	elif _rad_offen and not CQFigur.gesten_aus():  # Satz weggeklickt: Er dreht trotzdem
		g.geste("rad_drehen", false)
		while _rad_offen and not CQFigur.gesten_aus():
			await E.get_tree().process_frame
		while g.geste_laeuft and not CQFigur.gesten_aus():
			await E.get_tree().process_frame
	var weg: Array = GERD_WEG.duplicate()
	if not hin:
		weg = [GERD_WEG[0], _gerd_pult]
	for p: Vector2 in weg:
		await g.laufen_zu(p, 120.0)  # walk_speed; schritt_px 108 in 0,84 s
	if hin:
		_rad_mit_griff(g)  # läuft neben dem Satz her
	if hin or _gerd_blick_links:
		g.schauen_zu(g.position.x - 10.0)  # zum Rad; zurück am Pult wieder wie vorher
	else:
		g.schauen_zu(g.position.x + 10.0)


## Das Glücksrad dreht sich, sobald Gerds Faust es herunterreißt (Sebastian 24.12.2026: „sollte sich das rad
## dann nicht drehen?“). Scheibe und Zeigerspitze sind aus dem Hintergrund geschnitten
## (tools/nacharbeit/gluecksrad_scheibe.py); die Scheibe dreht drei volle Runden und läuft aus, steht danach
## also genau wie im Hintergrund und verschwindet wieder.
const RAD_MITTE := Vector2(172.5, 196.0)
const RAD_DAUER := 3.6
var _rad_offen := false


## Wartet neben dem Satz her, bis Gerds Geste „rad_drehen“ beginnt („Drehen wir es an!“), dreht ihn dabei zum Rad
## und lässt die Scheibe los, sobald die Faust herunterzieht (Bild 7). Vorher lief das Rad eine Sekunde nach seiner
## Ankunft los, und er zog mit dem Rücken zum Rad ins Leere (30.12.2026).
func _rad_mit_griff(g: CQFigur) -> void:
	_rad_offen = true
	var ap := g.get_node_or_null("AnimationPlayer") as AnimationPlayer
	while is_instance_valid(g) and g.is_inside_tree() and not CQFigur.gesten_aus():
		if g.geste_laeuft and ap and ap.current_animation == "rad_drehen":
			g.schauen_zu(RAD_MITTE.x)
			await E.get_tree().create_timer(g.bild_zeit("rad_drehen", 7)).timeout
			_rad_offen = false
			_rad_drehen(R.current)
			return
		await E.get_tree().process_frame
	_rad_offen = false


func _rad_drehen(raum: Node, richtung := 1.0) -> void:
	if not is_instance_valid(raum) or Spiel.testmodus or PopochiuUtils.e.cutscene_skipped:
		return
	var props := raum.get_node_or_null("Props")
	if props == null:
		return
	var scheibe := Sprite2D.new()
	scheibe.texture = load("res://grafik/props/w4_gluecksrad_scheibe.png")
	scheibe.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	scheibe.position = RAD_MITTE
	var zeiger := Sprite2D.new()
	zeiger.texture = load("res://grafik/props/w4_gluecksrad_zeiger.png")
	zeiger.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	zeiger.position = RAD_MITTE
	var nach := props.get_node_or_null("Background")
	var stelle := nach.get_index() + 1 if nach else 0
	props.add_child(scheibe)
	props.move_child(scheibe, stelle)
	props.add_child(zeiger)
	props.move_child(zeiger, stelle + 1)
	Klang.geraeusch("gluecksrad_ticken")  # „Rad dreht, Ticken wird langsamer“ (Regie zu W4_GLUE_GER_0050)
	var t := scheibe.create_tween()
	var dreh := t.tween_property(scheibe, "rotation", TAU * 3.0 * richtung, RAD_DAUER)
	dreh.set_trans(Tween.TRANS_QUART)
	dreh.set_ease(Tween.EASE_OUT)
	await t.finished
	scheibe.queue_free()
	zeiger.queue_free()


## Gerds Begrüßung beim Ankommen; das Quiz beginnt, wenn Max ihn anspricht (R6-W4-130: vorher liefen Testbild-Ende
## und Begrüßung knapp drei Minuten ohne Eingabe durch).
func _quiz_begruessung() -> bool:
	if not _einmal("W4_GERD_BEGRUESST"):
		return false
	await _szene(
		[
			"W4_GLUE_GER_0010",
			"W4_GLUE_MAX_0020",
			"W4_GLUE_GER_0030",
			"W4_GLUE_MAX_0040",
			"W4_GLUE_GER_0045"
		]
	)
	return true


func _quiz_r2() -> void:
	await _quiz_begruessung()
	await _szene([_gerd_ans_rad.bind(true), "W4_GLUE_GER_0050", _gerd_ans_rad.bind(false)])
	await _fragen(QUIZ)
	await _szene(
		[
			"W4_GLUE_GER_0180",
			"W4_GLUE_MAX_0190",
			_geben_beide.bind("billig_fernbedienung", "taste_umschalten"),
			"W4_GLUE_GER_0200",
			"W4_GLUE_MAX_0210",
			"W4_GLUE_GER_0220",
			_geben.bind("programmzeitschrift"),
			"W4_GLUE_MAX_0230",
			"W4_GLUE_GER_0240",
			_geben.bind("lichtroehre_deluxe"),
			"W4_GLUE_MAX_0250",
			"W4_GLUE_PIX_0260",
			"W4_GLUE_GER_0270"
		]
	)
	for g in [
		"billig_fernbedienung", "taste_umschalten", "programmzeitschrift", "lichtroehre_deluxe"
	]:
		await _geben(g)  # falls übersprungen
	Zustand.loese("R2")


func benutzen_inventar_lichtroehre_deluxe(_obj, _x) -> bool:
	match _raum_id():
		"kapitolis":
			await _szene(["W4_KAPI_MAX_0590", "W4_KAPI_PIX_0600"])
		"savanne":
			await _sag("W4_SAV_MAX_0440")
		"friedhof":
			await _sag("W4_FRIE_MAX_0380")
		_:
			await _sag("W4_GLUE_MAX_0540")
	return true


## Die Dose erwartet Besuch: ab jetzt kommt der Kommissar mit, wenn Max umschaltet (R5-W4-01).
func benutzen_keksdose(_obj, _x) -> bool:
	if not Spiel.ist_pixel():
		Zustand.setze("W4_BESUCH_BEKANNT")
	return false


func option_sitcom_vater_0410() -> bool:
	Zustand.setze("W4_BESUCH_BEKANNT")
	return false


## Aussagen des Kommissars: erst danach fragt Max die Zeugen (R5-W4-04).
func option_kommissar_0010() -> bool:
	Zustand.setze("W4_AUSSAGE_VERDAECHTIGE")
	return false


func option_kommissar_0030() -> bool:
	Zustand.setze("W4_AUSSAGE_HYAENE")
	return false


func option_kommissar_0050() -> bool:
	Zustand.setze("W4_AUSSAGE_GEIER")
	return false


## Fragen, die sich mit dem Rätsel erledigt haben (R6-W4-121, 223). null: Bedingung aus dem Skript.
func sichtbar_sitcom_vater_0390() -> Variant:
	return false if _g("R3") else null


func sichtbar_sitcom_vater_0410() -> Variant:
	return false if _g("R3") else null


func sichtbar_empfangsdame_0070() -> Variant:
	return false if _g("R12") else null


func sichtbar_wonder_wilma_0440() -> Variant:
	return false if _g("R10") else null


func sichtbar_wonder_wilma_0460() -> Variant:
	return false if _g("R11c") else null


func sichtbar_fledermann_0300() -> Variant:
	return false if _raum_id() != "kapitolis" else null  # am Boden hängt er nicht


func sichtbar_gerd_glueck_0330() -> bool:
	return not _g("R4") and Zustand.ist("W4_AUSSAGE_GEIER")


func sichtbar_sitcom_mutter_0320() -> bool:
	return not _g("R4") and Zustand.ist("W4_AUSSAGE_HYAENE")


func sichtbar_sitcom_mutter_0350() -> bool:
	return not _g("R4") and Zustand.ist("W4_AUSSAGE_VERDAECHTIGE")


## Gerd über Zappmann: danach verrät die Untertitel-Taste, was er verschweigt.
func option_gerd_glueck_0380() -> bool:
	Zustand.setze("W4_GERD_PUPPEN_GEFRAGT")
	return false


## Gerd bestätigt das Alibi des Geiers (R4d).
func option_gerd_glueck_0330() -> bool:
	Zustand.loese("R4d")
	return false


## Was Gerd für die Bonusrunde (R9) verlangt: Sitcom, Savanne und den Werbespot.
func _bonusrunde_bereit() -> bool:
	return _g("R3") and _g("R4") and _g("R11a") and _hat("programmzeitschrift")


## Die Option erscheint erst, wenn die Runde wirklich beginnen kann. Vorher war sie da, wurde abgewiesen und
## galt danach als gewählt: Sie kam nie wieder, und R9 blieb unlösbar (Review 23.12., R6-W4-101).
func sichtbar_gerd_glueck_0010() -> bool:
	return _bonusrunde_bereit() and not _g("R9")


## Alte Stände, in denen die Option schon abgewiesen wurde: wieder als neu führen.
func _bonusrunde_freigeben() -> void:
	if _g("R9"):
		return
	var gespraech: PopochiuDialog = D.get_instance("GerdGlueck")
	if gespraech == null:
		return
	gespraech.build_options()
	for opt in gespraech.options:
		if opt.id == "0010":
			opt.used = false


## Gerds Abweisung hört, wer sich vor der Zeit ans Pult stellt.
func benutzen_moderationspult(_obj, _x) -> bool:
	if Spiel.ist_pixel() or _raum_id() != "gluecksrad":
		return false
	if not _g("R2") or _g("R9") or _bonusrunde_bereit():
		return false
	await _szene(["W4_BONU_GER_0260", "W4_BONU_MAX_0270"])
	return true


## Quiz (R2) nachholen: Stände aus dem laufenden Quiz standen ohne Frage im Studio (R6-W4-114)
func benutzen_gerd_glueck(_obj, _x) -> bool:
	if Spiel.ist_pixel() or not _g("R1") or _g("R2"):
		return false
	await _quiz_r2()
	return true


## Mitten im Kampf bleibt der Aufzug zu (R6-W4-229). Hinausgehen muss hier niemand: Ohne Archivband und Adapter
## kommt Max gar nicht erst herauf; fehlt einem alten Stand doch etwas, bleibt die Tür offen.
func ausgang_ausgang_empfang(_obj, _x) -> bool:
	if (
		_raum_id() != "zappmanns_studio"
		or int(Zustand.wert("W4_KAMPF", 0)) <= 0
		or _g("R13")
		or not _hat("archivband")
		or not _hat("splitscreen_adapter")
	):
		return false
	await _sag("W4_STUD_MAX_0670")
	return true


## Bonusrunde (R9): drei Fragen über die anderen Sender.
func option_gerd_glueck_0010() -> bool:
	await _szene(["W4_BONU_GER_0020", "W4_BONU_MAX_0030"])
	await _fragen(BONUS, true)
	await _szene(
		[
			"W4_BONU_GER_0210",
			"W4_BONU_MAX_0220",
			_geben.bind("splitscreen_adapter"),
			"W4_BONU_GER_0230",
			"W4_BONU_PIX_0240",
			"W4_BONU_GER_0250"
		]
	)
	await _geben("splitscreen_adapter")
	Zustand.loese("R9")
	return true


#endregion


#region R3 Sitcom und R4 Savanne ###################################################################
func benutzen_kuechentuer(_obj, _x) -> bool:
	await _sag("W4_SIT_MAX_0190")
	return true


## Der Kommissar kommt als Gast in die Sitcom; der Vater lässt die Keksdose fallen (R3).
func _besuch_r3() -> void:
	Zustand.setze("W4_KOMMISSAR_IN_SITCOM")
	if is_instance_valid(R.current):
		_figuren_anwenden(R.current)
	# Er kommt zur Küche herein (PC-Liste Zeile 20): vom linken Bildrand an seinen Platz, nicht durch Max
	var k = C.get_character("Kommissar")
	if k is CQFigur and k.is_inside_tree():
		var platz: Vector2 = k.position
		k.hinstellen(Vector2(platz.x - 230.0, platz.y))
		await k.laufen_zu(platz, 90.0)
	await _szene(
		[
			"W4_SIT_KOM_0510",
			"W4_SIT_VAT_0520",
			"W4_SIT_SMU_0530",
			"W4_SIT_KOM_0540",
			"W4_SIT_VAT_0550",
			"W4_SIT_SOH_0560",
			func(): _dose_fliegt(),  # wartet selbst auf die Geste, hält die Szene nicht auf
			"W4_SIT_VAT_0570",
			_dose_zerspringt,
			"W4_SIT_NAR_0580",
			"W4_SIT_MAX_0590",
			_geben.bind("taste_pause"),
			"W4_SIT_KOM_0600",
			"W4_SIT_MAX_0610",
			"W4_SIT_KOM_0620",
			"W4_SIT_VAT_0630",
			"W4_SIT_SMU_0640"
		]
	)
	await _geben("taste_pause")
	Zustand.loese("R3")
	_dose_zerspringt()  # nach Esc fehlt der Schritt aus der Szene (R6-W4-117)


## Die Mutter bestätigt das Fondue (R4a). Gelöst ist der Schritt, sobald Max auch die
## 20:15-Folge in der Zeitschrift gelesen hat, in welcher Reihenfolge auch immer.
func option_sitcom_mutter_0320() -> bool:
	Zustand.setze("W4_MUTTER_FONDUE")
	if Zustand.ist("W4_FOLGE_2015_GELESEN"):
		Zustand.loese("R4a")
	return false


## Max nähert sich dem Geparden: Sprint, nach zwanzig Sekunden liegt er (R4b).
func benutzen_gepard(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		return await pixel_gepard(null, null)
	if Zustand.ist("W4_GEPARD_LIEGT"):
		await _sag("W4_VERH_GEP_0140")
	else:
		await _sag("W4_VERH_GEP_0120")
		await _gepard_sprint()
		await _sag("W4_VERH_MAX_0130")
		Zustand.setze("W4_GEPARD_LIEGT")
		_bildvarianten(_raum_id())
		if _einmal("W4_ERZAEHLER_GEPARD"):
			await _sag("W4_VERH_ERZ_0090")
	return true


## Sprint (Beinstellung aus dem Meshy-Clip, von Gemini nachgemalt; tools/grafik_w4/tier_meshy.py): weg von Max
## links aus dem Bild, ohne andere Tiere zu kreuzen; kommt zurück, legt sich hin und liegt dann an seinem Platz
## (Variante gepard_liegt über _bildvarianten).
func _gepard_sprint() -> void:
	var g = C.get_character("Gepard")
	if not g is CQFigur or not g.is_inside_tree() or not g.hat_animation("rennen"):
		return
	var platz: Vector2 = g.position
	await g.laufen_zu(Vector2(-140, platz.y + 10.0), 380.0, "rennen")
	g.position = Vector2(-140, platz.y + 6.0)
	if not Spiel.testmodus:
		await g.get_tree().create_timer(1.5).timeout
	await g.laufen_zu(platz, 340.0, "rennen")
	g.schauen_zu(platz.x + 100.0)
	# bremst, trabt aus und legt sich hin (Bogen W4-T09); bleibt liegen, bis die Variante gepard_liegt greift
	await g.geste("hinlegen", true, g.GESTE_HALTEN)


func pixel_gepard(_obj, _x) -> bool:
	if not Zustand.ist("W4_GEPARD_LIEGT"):
		await _sag("W4_PIXM_PIX_0080")
		return true
	await _szene(["W4_VERH_PIX_0150", "W4_VERH_GEP_0160", "W4_VERH_PIX_0170"])
	Zustand.setze("W4_GEPARD_VERHOERT")
	return true


func benutzen_flamingos(_obj, _x) -> bool:
	if Zustand.ist("W4_GEPARD_VERHOERT") and not _g("R4b"):
		await _szene(["W4_VERH_FLA_0180", "W4_VERH_MAX_0190"])
		Zustand.loese("R4b")
		_bildvarianten(_raum_id())
		return true
	return false


func pixel_flamingos(obj, x) -> bool:
	if Zustand.ist("W4_GEPARD_VERHOERT") and not _g("R4b"):
		return await benutzen_flamingos(obj, x)
	await _sag(PIXEL_AUF["flamingos"])
	return true


## Pixel stibitzt das Drehbuch des Erzählers (R4c); Max darf es nicht nehmen.
func benutzen_drehbuch(obj, _x) -> bool:
	if not Spiel.ist_pixel():
		await _sag("W4_SAV_ERZ_0330")
		return true
	await _szene(
		[
			"W4_VERH_PIX_0200",
			_drehbuch_stibitzen.bind(obj),
			"W4_VERH_ERZ_0210",
			_drehbuch_ablegen,
			"W4_VERH_PIX_0220",
			"W4_VERH_MAX_0230"
		]
	)
	if obj is PopochiuProp:
		obj.hide()
	if is_instance_valid(_heft_liegt):
		_heft_liegt.queue_free()
	await _geben("drehbuch")
	_erzaehler_heft(false)
	Zustand.loese("R4c")
	return true


## Zu „Die Katze nähert sich dem Skript“ schleicht Pixel los und nimmt das Heft ins Maul; ab da liegt es nicht
## mehr beim Erzähler. Der sucht es erst am Ende seines Satzes („Der Erzähler ist … Moment.“, gesten_welt_4.gd).
const HEFT_BILD := "res://grafik/props/drehbuch_heft.png"
const HEFT_IM_MAUL := 1.4  # Sekunden bis zu dem Bild, in dem er zubeißt
const HEFT_IN_DER_HAND := 64  # Blattbild, ab dem der Erzähler es beim Aufheben (drehbuch_zurueck) selbst hält


func _drehbuch_stibitzen(obj) -> void:
	var p = C.get_character("Pixel")
	if CQFigur.gesten_aus() or not p is CQFigur or not p.is_inside_tree():
		return
	p.geste("drehbuch_stibitzen", false, CQFigur.GESTE_HALTEN)
	await p.get_tree().create_timer(HEFT_IM_MAUL - 0.6).timeout
	if is_instance_valid(obj) and obj is PopochiuProp:
		obj.hide()
	var heft := _heft_rutscht(p)
	_erzaehler_heft(false)
	await p.get_tree().create_timer(0.6).timeout
	if is_instance_valid(heft):
		heft.queue_free()


## Das Heft rutscht dem Erzähler unter dem Arm heraus und landet flach vor Pixels Nase (Runde 9, C134)
func _heft_rutscht(p: CQFigur) -> Sprite2D:
	var e := C.get_character("Erzaehler") as CQFigur
	if e == null or not e.is_inside_tree():
		return null
	var heft := Sprite2D.new()
	heft.texture = load(HEFT_BILD)
	heft.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	heft.scale = e.scale.abs()
	heft.z_index = 1
	heft.position = e.position + Vector2(1.0, -62.0) * e.scale.abs()
	R.current.add_child(heft)
	var links := (p.get_node("Sprite2D") as Sprite2D).flip_h
	var ziel := p.position + Vector2(-44.0 if links else 44.0, -5.0) * p.scale.abs()
	var t := heft.create_tween().set_parallel()
	t.tween_property(heft, "position:x", ziel.x, 0.38)
	t.tween_property(heft, "position:y", ziel.y, 0.38).set_ease(Tween.EASE_IN).set_trans(
		Tween.TRANS_QUAD
	)
	t.tween_property(heft, "scale", heft.scale * Vector2(0.9, 0.4), 0.12).set_delay(0.26)
	return heft


## Er legt das Heft vor sich ab und liest daraus vor.
func _drehbuch_ablegen() -> void:
	var p = C.get_character("Pixel")
	if CQFigur.gesten_aus() or not p is CQFigur or not p.is_inside_tree():
		return
	p.geste_ende()
	var heft := Sprite2D.new()
	heft.texture = load(HEFT_BILD)
	heft.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	heft.scale = p.scale.abs() * Vector2(0.9, 0.4)
	heft.position = (
		(p.position + Vector2(-42.0 if (p.get_node("Sprite2D") as Sprite2D).flip_h else 42.0, -6.0))
		. round()
	)
	heft.z_index = p.z_index
	R.current.add_child(heft)
	_heft_liegt = heft


var _heft_liegt: Sprite2D


## Der Erzähler hat das Heft unter dem Arm, solange Pixel oder Max es nicht haben.
func _erzaehler_heft(da: bool) -> void:
	var e = C.get_character("Erzaehler")
	if e is CQFigur and e.hat_animation("stand_ohne_heft"):
		e.idle_animation = "idle" if da else "stand_ohne_heft"
		e.talk_animation = "talk" if da else "talk_ohne_heft"
		# sofort umschalten, sonst steckt das Heft noch unter dem Arm, während es schon fällt (30.12.2026)
		if e.is_inside_tree() and not e.is_talking and not e.is_moving:
			e._play_idle()


func _erzaehler_heft_gleich() -> void:
	if not CQFigur.gesten_aus():
		await Spiel.get_tree().create_timer(0.8).timeout
		_erzaehler_heft(true)


## Zurückgegeben wird es ihm vor die Füße: Dort liegt es, bis er es bei seinem Satz aufhebt.
func _heft_hinlegen() -> void:
	var e := C.get_character("Erzaehler") as CQFigur
	if CQFigur.gesten_aus() or e == null or not e.is_inside_tree():
		return
	var heft := Sprite2D.new()
	heft.texture = load(HEFT_BILD)
	heft.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	heft.scale = e.scale.abs() * Vector2(0.9, 0.4)
	var bild := e.get_node("Sprite2D") as Sprite2D
	heft.position = (
		(e.position + Vector2(-29.0 if bild.flip_h else 29.0, -3.0) * e.scale.abs()).round()
	)
	heft.z_index = e.z_index
	R.current.add_child(heft)
	for i in 120:
		await heft.get_tree().process_frame
		if not is_instance_valid(heft) or not is_instance_valid(bild):
			return
		if bild.frame >= HEFT_IN_DER_HAND and bild.frame < HEFT_IN_DER_HAND + 7:
			break
	heft.queue_free()


func pixel_drehbuch(obj, x) -> bool:
	if _raum_id() != "savanne" or _g("R4c"):
		return false
	var vorher := C.player
	C.player = C.get_character("Pixel")
	await benutzen_drehbuch(obj, x)
	C.player = vorher
	return true


func benutzen_hyaene(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		return false
	if _zaehle("W4_REDEN_HYAENE") == 1:
		await _szene(["W4_VERH_HYA_0310", "W4_VERH_MAX_0320"])
	else:
		await _sag("W4_VERH_HYA_0330")
	return true


func gegenstand_hyaene(_obj, iid) -> bool:
	if not iid in ["programmzeitschrift", "notizbuch"]:
		return false
	if not (_g("R4a") and _g("R4b") and _g("R4c") and _g("R4d")):
		await _sag("W4_VERH_HYA_0440")
		return true
	await _szene(
		[
			"W4_VERH_MAX_0340",
			_hyaene_lacht,
			"W4_VERH_HYA_0350",
			"W4_VERH_NAR_0360",
			_loewe_steht_auf,
			"W4_VERH_LOE_0370",
			_loewe_kroent_sich,
			"W4_VERH_PIX_0380",
			"W4_VERH_KOM_0390",
			func(): _kommissar_kommt(),  # läuft neben dem Satz
			"W4_VERH_HYA_0400",
			"W4_VERH_ERZ_0405",
			_zur_hyaene_schwenken,
			_hyaene_abgang,
			"W4_VERH_KOM_0410",
			Spiel.abgaenge_zu_ende.bind(["Hyaene"]),
			_geben.bind("taste_rueckspulen"),
			"W4_VERH_MAX_0420",
			"W4_VERH_ERZ_0430"
		]
	)
	await _geben("taste_rueckspulen")
	Zustand.loese("R4")
	_bildvarianten(_raum_id())
	return true


## Der Erzähler hat gerade rechts gesprochen: Die Kamera geht zurück zur Hyäne, sonst spielt die Abführung außerhalb
## des Bildes (R6-W4-108).
func _zur_hyaene_schwenken() -> void:
	var h = C.get_character("Hyaene")
	if h is CQFigur and h.is_inside_tree():
		await Spiel.kamera_zu(h.global_position.x)


## Löwe mit Krone auf dem unteren Felsvorsprung (Wunsch Sebastian, 22.12.): Fußpunkt der Figur. loewe_krone
## nutzt dieselbe Zelle wie die Bewegungen auf loewe, beim Wechsel springt nichts.
const LOEWE_FELSEN := Vector2(545, 204)
const LOEWE_GEHE := Vector2(460, 320)  # Max stellt sich vor den Felsen (wie beim Felsenthron)
## So weit links der Zellmitte stehen seine Füße in den Bewegungen auf loewe (Pixel der Zelle)
const LOEWE_FUESSE := 21.5
## Weg zur Krone: ein Doppelschritt von krone_gehen (4 px der Zelle je Bild, dann rutschen die Pfoten nicht)
const LOEWE_SCHRITT := 64.0
const LOEWE_SCHRITT_Y := 16.0
const KRONE_BILD := "res://grafik/props/krone_loewe.png"
## Mitte der Krone in krone_nehmen, Bild 0: Pixel vor den Füßen und über dem Fußpunkt
const KRONE_VOR_LOEWE := Vector2(95.5, 9)
const KRONE_ROLLZEIT := 1.9
## Dauer der Bilder „lacht im Sitzen“ bis zum „HAHAHAHA!“ (Stimme W4_VERH_HYA_0350, deutsch und englisch)
const HYAENE_KIPPT_NACH := 7.2

## Bild von lachen_umfallen (gezählt ab dem kleinsten Bild der Folge), in dem sie auf den Rücken fällt
const HYAENE_AUF_RUECKEN := 7

var _krone: Node2D = null
var _krone_rollt_noch := false


## Die Hyäne verkneift sich das Lachen, platzt und kippt beim „HAHAHAHA!“ auf den Rücken; dabei fällt ihr die Krone
## aus dem Fell (VERH_HYA_0350, NAR_0360). Läuft neben den Zeilen her; wer weiterklickt, sieht sie sofort kippen.
func _hyaene_lacht() -> void:
	var h = C.get_character("Hyaene")
	var l = C.get_character("Loewe")
	if (
		CQFigur.gesten_aus()
		or not (h is CQFigur and h.is_inside_tree() and h.hat_animation("lachen_umfallen"))
		or not (l is CQFigur and l.is_inside_tree() and l.hat_animation("krone_nehmen"))
		or not R.current.has_node("Characters")
	):
		return
	_krone_rollt_noch = true
	_hyaene_kippt(h, l)


func _hyaene_kippt(h: CQFigur, l: CQFigur) -> void:
	var baum := Spiel.get_tree()
	var zeit := 0.0
	while not h.is_talking and zeit < 3.0 and not E.cutscene_skipped:  # Kamera schwenkt noch
		await baum.process_frame
		zeit += h.get_process_delta_time()
	h.geste("lachen_sitzt", false, CQFigur.GESTE_HALTEN)
	zeit = 0.0
	# Wer die Zeile wegklickt, soll nicht warten: Dann kippt sie sofort
	while h.is_talking and zeit < HYAENE_KIPPT_NACH and not E.cutscene_skipped:
		await baum.process_frame
		zeit += h.get_process_delta_time()
	if E.cutscene_skipped or not h.is_inside_tree():
		_krone_rollt_noch = false
		h.geste_ende()
		return
	h.idle_animation = "lachen_liegt"
	h.talk_animation = "lachen_liegt"
	h.geste("lachen_umfallen", false)
	await baum.create_timer(h.bild_zeit("lachen_umfallen", HYAENE_AUF_RUECKEN)).timeout
	if not E.cutscene_skipped and h.is_inside_tree() and l.is_inside_tree():
		await _krone_rollt(h, l)
	_krone_rollt_noch = false


## Die Krone springt aus dem Fell, prallt auf und rollt am Wasserloch vorbei bis vor den Felsen.
func _krone_rollt(h: CQFigur, l: CQFigur) -> void:
	_krone_weg()
	# Eigener Fußpunkt unter den Figuren: So sortiert sie sich nach ihrer Tiefe ein
	_krone = Node2D.new()
	var bild := Sprite2D.new()
	bild.texture = load(KRONE_BILD)
	bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_krone.add_child(bild)
	_krone.scale = l.scale
	R.current.get_node("Characters").add_child(_krone)
	var start: Vector2 = h.position + Vector2(-4, 3)
	var ziel := _krone_ziel(l)
	var ruhe: float = -KRONE_VOR_LOEWE.y - 1.0 / l.scale.y
	# ganze Umdrehungen, damit sie aufrecht liegen bleibt; Umfang der Krone rund 60 px
	var runden: float = roundf(start.distance_to(ziel) / (60.0 * l.scale.x))
	# Hüpfer: [Anteil des Wegs bis zum Aufprall, Höhe]; der erste kommt aus dem Fell, danach rollt sie aus
	var huepfer := [[0.3, 46.0], [0.52, 16.0], [0.66, 6.0]]
	var schritt := func(k: float) -> void:
		var weg := 1.0 - pow(1.0 - k, 1.7)
		_krone.position = start.lerp(ziel, weg)
		_krone.position.y = lerpf(start.y, ziel.y, smoothstep(0.2, 1.0, weg))
		bild.rotation = snappedf(TAU * runden * weg, TAU / 24.0)
		var hoch := 0.0
		var von := 0.0
		for e: Array in huepfer:
			if k < e[0]:
				var t_h := (k - von) / (float(e[0]) - von)
				# Der erste Bogen beginnt schon oben im Fell
				hoch = float(e[1]) * (4.0 * t_h * (1.0 - t_h) if von > 0.0 else 1.0 - t_h * t_h)
				break
			von = e[0]
		bild.position.y = ruhe - 2.0 * absf(sin(bild.rotation)) - hoch
	schritt.call(0.0)
	var t := _krone.create_tween()
	t.tween_method(schritt, 0.0, 1.0, KRONE_ROLLZEIT)
	await t.finished


## Hier bleibt die Krone liegen: einen Doppelschritt links vom Löwen, genau vor seinem Maul.
func _krone_ziel(l: CQFigur) -> Vector2:
	var fuss: float = l.position.x - (LOEWE_FUESSE + LOEWE_SCHRITT) * l.scale.x
	return Vector2(fuss - KRONE_VOR_LOEWE.x * l.scale.x, l.position.y + LOEWE_SCHRITT_Y + 1.0)


func _krone_weg() -> void:
	if is_instance_valid(_krone):
		_krone.queue_free()
	_krone = null


## Der Löwe sieht die Krone liegen, steht auf und dreht sich zu ihr; so bleibt er (auch beim Reden) stehen.
func _loewe_steht_auf() -> void:
	var l = C.get_character("Loewe")
	if CQFigur.gesten_aus() or not (l is CQFigur and l.is_inside_tree()):
		return
	while _krone_rollt_noch and not E.cutscene_skipped:
		await Spiel.get_tree().process_frame
	if CQFigur.gesten_aus():
		return
	l.ignore_region_scaling = true
	l.default_scale = l.scale
	l.schauen_zu(l.global_position.x + 50.0)
	l.talk_animation = "krone_steht"
	l.idle_animation = "krone_steht"
	await l.geste("krone_aufstehen", true, CQFigur.GESTE_HALTEN)
	await l.geste("krone_drehen", true, CQFigur.GESTE_HALTEN)
	_loewe_spiegeln(l, true)
	l.geste_ende()


## Gespiegelt steht er auf denselben Füßen: Das Bild sitzt nicht mittig in seiner Zelle.
func _loewe_spiegeln(l: CQFigur, links: bool) -> void:
	l.position.x += (-2.0 if links else 2.0) * LOEWE_FUESSE * l.scale.x
	l.sync_buffered_position()
	l.blick_fest = "links" if links else "rechts"  # sonst dreht ihn die nächste Zeile zu Max
	l.blick_setzen(l.blick_fest)


## Er geht zur Krone, nimmt sie ins Maul, dreht sich zum Felsen, springt hinauf und setzt sie dort auf.
func _loewe_kroent_sich() -> void:
	var l = C.get_character("Loewe")
	if l is CQFigur and l.is_inside_tree() and not CQFigur.gesten_aus():
		while l.geste_laeuft and not E.cutscene_skipped:  # brüllt noch
			await Spiel.get_tree().process_frame
		var t: Tween = l.create_tween()
		var ziel: Vector2 = l.position + Vector2(-LOEWE_SCHRITT * l.scale.x, LOEWE_SCHRITT_Y)
		var weg := func(p: Vector2) -> void:
			l.position = p
			l.sync_buffered_position()
		t.tween_method(weg, l.position, ziel, 1.28)
		await l.geste("krone_gehen", true, CQFigur.GESTE_HALTEN)
		t.kill()
		weg.call(ziel)
		_hyaene_steht_auf()
		_krone_weg()  # ab hier ist sie mit im Bild des Löwen
		await l.geste("krone_nehmen", true, CQFigur.GESTE_HALTEN)
		_loewe_spiegeln(l, false)
		await l.geste("krone_wenden", true, CQFigur.GESTE_HALTEN)
		await _loewe_springt(l)
		await l.geste("krone_aufsetzen", true, CQFigur.GESTE_HALTEN)
	_krone_weg()
	_hyaene_steht_auf()
	if l is CQFigur and l.is_inside_tree():
		l.idle_animation = "idle"
		l.talk_animation = "talk"
		l.blick_fest = ""
		_variante("Loewe", "loewe_krone")
		_loewe_auf_felsen()
		l.geste_ende()


func _hyaene_steht_auf() -> void:
	var h = C.get_character("Hyaene")
	if not (h is CQFigur and h.is_inside_tree()) or h.idle_animation != "lachen_liegt":
		return
	h.idle_animation = "idle"
	h.talk_animation = "talk"
	h.geste("lachen_auf", false)


## Die Bilder von krone_sprung stehen mit den Pfoten auf der Fußlinie; den Bogen fliegt die Figur selbst, von Bild 7
## (gestreckt) bis Bild 11 (Vorderpfoten landen).
func _loewe_springt(l: CQFigur) -> void:
	var ab := l.bild_zeit("krone_sprung", 7)
	var dauer := l.bild_zeit("krone_sprung", 11) - ab
	var start := l.position
	var t := l.create_tween()
	t.tween_interval(ab)
	t.tween_callback(func(): l.in_der_luft = true)
	t.tween_method(
		func(k: float):
			l.position = CQFigur.flugpunkt(start, LOEWE_FELSEN, LOEWE_FELSEN.y - 12.0, k)
			l.sync_buffered_position(),
		0.0,
		1.0,
		dauer
	)
	t.tween_callback(func(): l.in_der_luft = false)
	await l.geste("krone_sprung", true, CQFigur.GESTE_HALTEN)
	t.kill()
	l.in_der_luft = false


## Endstand nach dem Fall: mit Krone auf dem Felsen, so groß wie unten.
func _loewe_auf_felsen() -> void:
	var l = C.get_character("Loewe")
	if not (l is CQFigur and l.is_inside_tree()):
		return
	if not l.ignore_region_scaling:
		l.ignore_region_scaling = true
		l.default_scale = l.scale
	l.scale = l.default_scale
	l.schauen_zu(l.global_position.x + 50.0)
	l.position = LOEWE_FELSEN
	l.sync_buffered_position()
	l.walk_to_point = l.to_local(LOEWE_GEHE)


## Während die Hyäne noch lacht, holt der Kommissar sie: Er stellt sich rechts neben sie, Max macht ihm rückwärts
## Platz. Vorher ging er erst los, wenn alle fertig geredet hatten, stand dann hinter Max und lief wieder zurück; die
## Szene war fast 14 Sekunden stumm (30.12.2026).
func _kommissar_kommt() -> void:
	var h = C.get_character("Hyaene")
	var k = C.get_character("Kommissar")
	if (
		CQFigur.gesten_aus()
		or not (h is CQFigur and h.is_inside_tree())
		or not (k is CQFigur and k.is_inside_tree() and k.visible)
	):
		return
	k.laufen_zu(h.position + Vector2(66, 0), 100.0)
	var m = C.Max
	if m.is_inside_tree() and m.position.x > h.position.x and m.position.x < h.position.x + 120.0:
		await Spiel.get_tree().create_timer(1.6).timeout  # erst, wenn der Kommissar näher kommt
		if not CQFigur.gesten_aus():
			m.laufen_zu(Vector2(h.position.x + 134.0, m.position.y), 60.0, "walk", true)


## Die Hyäne wird lachend abgeführt (VERH_HYA_0400): Beinstellung aus dem Meshy-Clip, von Gemini nachgemalt
## (tools/grafik_w4/tier_meshy.py). Erst nach vorn an den Bildrand, dann links hinaus, damit sie nicht über den
## liegenden Geparden läuft; der Kommissar wendet sich schon Max zu, während sie noch geht (Spiel.abgaenge_zu_ende).
func _hyaene_abgang() -> void:
	var h = C.get_character("Hyaene")
	if not h is CQFigur or not h.is_inside_tree():
		return
	var k = C.get_character("Kommissar")
	var mit_k: bool = k is CQFigur and k.is_inside_tree() and k.visible
	while mit_k and k.laeuft_gerade() and not E.cutscene_skipped:
		await Spiel.get_tree().process_frame
	if mit_k:
		k.schauen_zu(h.position.x)
		k.geste("abfuehren", false)
		if not CQFigur.gesten_aus():
			await Spiel.get_tree().create_timer(k.bild_zeit("abfuehren", 6)).timeout  # Hand ausgestreckt
	if h.hat_animation("aufstehen"):
		await h.geste("aufstehen")
	var vorn := Vector2(h.position.x - 30.0, 357.0)
	Spiel.geht_ab("Hyaene", [vorn, Vector2(-100, 357.0)], 78.0)
	if CQFigur.gesten_aus():
		Spiel.figur_hier("Hyaene", false)
		return
	await Spiel.get_tree().create_timer(1.2).timeout
	if mit_k and C.Max.is_inside_tree():
		k.schauen_zu(C.Max.position.x)
		C.Max.schauen_zu(k.position.x)


func gegenstand_geier(_obj, iid) -> bool:
	if iid == "notizbuch":
		await _sag("W4_VERH_MAX_0450")
		return true
	return false


func pixel_loewe(_obj, _x) -> bool:
	await _szene(["W4_VERH_PIX_0470", "W4_VERH_LOE_0480"])
	return true


func pixel_felsenthron(_obj, _x) -> bool:
	await _sag("W4_VERH_MAX_0460")
	return true


#endregion

#region R5 Friedhof und R6 Keller ##################################################################
## „Sie schieben mich zurück. Im Takt.“ Max weicht in drei Schüben rückwärts, der Blick bleibt bei den Zombies.
const SCHUB := Vector2(-26, 4)
const SCHUEBE := 3
const SCHUB_DAUER := 0.42


func _zombies_schieben() -> void:
	var m = C.get_character("Max")
	if not m is CQFigur or not m.is_inside_tree() or CQFigur.gesten_aus():
		return
	var ap: AnimationPlayer = m.get_node("AnimationPlayer")
	var kopien := R.current.get_node_or_null("Props/Kopien_Zombie") as CQFigurKopien
	var platz := Vector2.ZERO
	if kopien and kopien.bild(SCHIEBER):
		platz = kopien.knoten()[SCHIEBER].position
		await _schieber_geht(kopien, m.position + SCHIEBER_ABSTAND, true)
	for i in SCHUEBE:
		if m.position.x + SCHUB.x < 40.0:
			break
		ap.play_backwards("walk")
		_schieber_schiebt(kopien, m.position + SCHIEBER_ABSTAND + SCHUB)
		var t: Tween = m.create_tween()
		# hinstellen() statt position: Popochiu setzt eine bloße position beim nächsten Bild zurück
		t.tween_method(
			func(p: Vector2) -> void: m.hinstellen(p.round()),
			m.position,
			(m.position + SCHUB).round(),
			SCHUB_DAUER
		)
		await t.finished
		m._zur_ruhe()
		await m.get_tree().create_timer(0.16).timeout
	if platz != Vector2.ZERO:
		_schieber_zurueck(kopien, platz)  # nicht abwarten: Er reiht sich ein, während Max redet


## Der vordere Zombie tritt aus der Reihe, legt Max die Hand auf und geht bei jedem Schub mit (Runde 9, B69).
const SCHIEBER := 4  # Nummer der Kopie (ZOMBIE_KOPIEN), vorn in der Mitte
const SCHIEBER_ABSTAND := Vector2(57, -4)
const SCHIEBER_MITTE := 42.0  # so weit links von der Bildmitte steht er in den Bildern von „aufstehen“


func _schieber_geht(kopien: CQFigurKopien, ziel: Vector2, links: bool) -> void:
	kopien.ausgenommen = SCHIEBER
	var k := kopien.knoten()[SCHIEBER]
	var b := kopien.bild(SCHIEBER)
	b.flip_h = links
	var ruhe := (kopien.figur.get_node("Sprite2D") as Sprite2D).offset
	b.offset = ruhe + Vector2(-SCHIEBER_MITTE if links else SCHIEBER_MITTE, 0)
	var raum := R.current as CQRaum
	var von := k.position
	var dauer := von.distance_to(ziel) / 95.0
	var t := k.create_tween()
	t.tween_method(
		func(w: float) -> void:
			if not is_instance_valid(k) or not is_instance_valid(b):
				return
			k.position = von.lerp(ziel, w).round()
			k.scale = Vector2.ONE * raum.skala_bei(k.position.y)
			b.frame = kopien.figur.sheet_bild("aufstehen", 20 + int(w * dauer / 0.12) % 8),
		0.0,
		1.0,
		dauer
	)
	await t.finished


func _schieber_schiebt(kopien: CQFigurKopien, ziel: Vector2) -> void:
	if not is_instance_valid(kopien) or kopien.ausgenommen != SCHIEBER:
		return
	var k := kopien.knoten()[SCHIEBER]
	kopien.bild(SCHIEBER).frame = kopien.figur.sheet_bild("aufstehen", 19)
	k.create_tween().tween_property(k, "position", ziel.round(), SCHUB_DAUER)


func _schieber_zurueck(kopien: CQFigurKopien, platz: Vector2) -> void:
	await Spiel.get_tree().create_timer(0.35).timeout
	if not is_instance_valid(kopien):
		return
	await _schieber_geht(kopien, platz, false)
	if is_instance_valid(kopien):
		kopien.bild(SCHIEBER).offset = (kopien.figur.get_node("Sprite2D") as Sprite2D).offset
		kopien.ausgenommen = -1


func _tanzflaeche() -> bool:
	if _g("R5"):
		return false
	if not Zustand.ist("W4_ZOMBIES_START"):
		await _szene(["W4_FRIE_ZOM_0080", _zombies_schieben, "W4_FRIE_MAX_0090"])
		return true
	# Optionen, Barrierefreiheit: „Rhythmus-Minispiel überspringen“. Flimmer macht sein Angebot sofort
	# und Max nimmt an, wie nach zwei Fehlversuchen (Steam: „Playable without Quick Time Events“).
	if Einstellungen.wert("rhythmus_ueberspringen"):
		await _szene(["W4_FRIE_FLI_0300", "W4_FRIE_MAX_0310", "W4_FRIE_FLI_0330"])
		await _r5_geloest()
		return true
	await _sag("W4_FRIE_MAX_0240")
	# Rhythmus-Minispiel (Regeln: skripte/minispiele/zombie_tanz.gd, Spielfläche:
	# oberflaeche/minispiel_tanz.gd): Max tritt zwischen den Schlägen auf.
	var feld := Spiel.minispiel_oeffnen(TANZ_FELD)
	feld.zeigen(CQZombieTanz.new())
	var gewonnen: bool = await feld.runde()
	var ohne: bool = feld.ohne_rhythmus
	if gewonnen:
		await _sag("W4_FRIE_ZOM_0250")
		await _zombies_fallen(true)  # „Sie liegen übereinander wie ein Haufen Wäsche“ (W4_FRIE_PIX_0270)
	Spiel.minispiel_schliessen()
	if ohne:  # Prüffund 395: wie die Option „Rhythmus-Minispiel überspringen“
		await _szene(["W4_FRIE_FLI_0300", "W4_FRIE_MAX_0310", "W4_FRIE_FLI_0330"])
		await _r5_geloest()
		return true
	if gewonnen:
		await _szene(["W4_FRIE_MAX_0260", "W4_FRIE_PIX_0270"])
		await _r5_geloest()
		return true
	_tanz_fehler += 1
	if _tanz_fehler == 1:
		await _sag("W4_FRIE_MAX_0280")
		return true
	await _szene(["W4_FRIE_MAX_0290", "W4_FRIE_FLI_0300"])
	if await Spiel.auswahl(["W4_FRIE_MAX_0310", "W4_FRIE_MAX_0320"]) == 0:
		await _szene(["W4_FRIE_MAX_0310", "W4_FRIE_FLI_0330"])
		await _r5_geloest()
	else:
		await _sag("W4_FRIE_MAX_0320")
	return true


func _r5_geloest() -> void:
	await _zombies_fallen()
	# R6-FA-16: „Das Gittertor schwingt auf.“ Das offene Tor blendet mit dem Satz über, statt nach
	# dem Gespräch hart zu wechseln.
	await _szene([_tor_blende, "W4_FRIE_NAR_0340", "W4_FRIE_MAX_0350"])
	Zustand.loese("R5b")
	Zustand.loese("R5")


## Das Tor geht mit dem Erzählsatz auf; CQRaum blendet den Hintergrund dabei über.
func _tor_blende() -> void:
	Zustand.loese("R5b")


func benutzen_zombies(_obj, _x) -> bool:
	return await _tanzflaeche()


func benutzen_leuchtfliesen(_obj, _x) -> bool:
	return await _tanzflaeche()


func benutzen_zombie(_obj, _x) -> bool:
	return await _tanzflaeche()


## Pause am Aufzug (R6-W4-211): beide Wachen frieren ein (die Kopie folgt dem Bild der Figur), Max geht zwischen
## ihnen hindurch zur Aufzugtür.
func _wachen_einfrieren() -> void:
	var wache := C.get_character("Sicherheitsmann") as CQFigur
	var ap: AnimationPlayer = (
		wache.get_node_or_null("AnimationPlayer") if is_instance_valid(wache) else null
	)
	if ap:
		ap.pause()
	var gang := func() -> void:
		if is_instance_valid(C.player) and not Spiel.testmodus:
			await C.player.walk_to(Vector2(864, 296))
	gang.call()
	await _szene(["W4_EMPF_NAR_0200", "W4_EMPF_MAX_0210"])
	if ap and is_instance_valid(ap):
		ap.play()


func _zombies_zurueck() -> void:
	if Zustand.ist("W4_ZOMBIES_START"):
		await _sag("W4_FRIE_MAX_0230")
		return
	await _szene(["W4_FRIE_MAX_0200", "W4_FRIE_MAX_0210", "W4_FRIE_PIX_0220"])
	Zustand.setze("W4_ZOMBIES_START")


## Die Küchentür kommt per Bild-in-Bild in den Keller (R6).
## Seit der ChatGPT-Prüfung 19.12. (D3) schiebt der Spieler die Tür selbst (oberflaeche/genre_tuer.gd);
## im Testmodus und in den Anspieltests rutscht sie von allein.
const GENRE_TUER := preload("res://oberflaeche/genre_tuer.gd")


func _genre_tuer() -> void:
	Spiel.in_szene += 1  # kein Speichern und kein Pausemenü, solange das Bild-in-Bild offen ist
	await _sag("W4_KELL_MAX_0210")
	var bild: CanvasLayer = null
	if not Spiel.testmodus:
		bild = GENRE_TUER.new()
		bild.name = "GenreTuer"
		Spiel.add_child(bild)
		Spiel.hud.visible = false  # Porträts und Pfote lägen über dem Bild
	await _szene(["W4_KELL_NAR_0220", "W4_KELL_MAX_0230"])
	if is_instance_valid(bild):
		G.block()  # Leiste zu
		var art: String = await bild.zug()
		while art == "pfote":
			for z in Hinweise.naechste_zeilen("R6"):
				await _sag(z)
			G.block()
			art = await bild.zug()
		G.unblock()
		if art == "zurueck":
			bild.queue_free()
			Spiel.hud.visible = true
			Spiel.in_szene -= 1
			return
	await _szene(["W4_KELL_SOH_0240", "W4_KELL_SMU_0250", "W4_KELL_MAX_0260"])
	if is_instance_valid(bild):
		bild.queue_free()
		Spiel.hud.visible = true
	await _szene(
		[
			"W4_KELL_NAR_0270",
			_vater_kommt_herein,
			"W4_KELL_VAT_0280",
			"W4_KELL_GST_0290",
			_geist_flucht,
			"W4_KELL_MAX_0300",
			"W4_KELL_VAT_0310",
			"W4_KELL_MAX_0320",
			"W4_KELL_VAT_0330",
			"W4_KELL_NAR_0430"
		]
	)
	Spiel.in_szene -= 1
	Zustand.loese("R6")
	if is_instance_valid(R.current):
		_figuren_anwenden(R.current)


## Der Vater kommt durch die neue Tür die Stufen herunter (KELL_VAT_0280, PC-Liste Zeile 20): Gang aus dem
## Lauf-Rig im normalen Bild, am Platz setzt er sich auf die Kiste (Variante sitcom_vater_kiste).
func _vater_kommt_herein() -> void:
	if not is_instance_valid(R.current) or _raum_id() != "spukhaus_keller":
		return
	var platz := Vector2(240, 300)
	Spiel.figur_hier("SitcomVater", true, Vector2(105, 282))
	var v = C.get_character("SitcomVater")
	if not v is CQFigur or not v.is_inside_tree():
		return
	if v.grafik_variante != "":
		v.grafik_laden("")
	_vater_ohne_dose()
	await v.laufen_zu(platz, 80.0)
	_variante("SitcomVater", "sitcom_vater_kiste")
	_vater_ohne_dose()


## W4-B13 ohne eigene Bilder: Der Geist schwebt im Keller sacht auf und ab und ein Stück hin und her (Tween auf dem
## Sprite, die Figur selbst bleibt stehen, Klickfläche und Gesten unberührt). Ruhebild bleibt seine Ruhe-Schleife.
## Im Testmodus still, damit die Bildvergleiche gleich bleiben.
const GEIST_WEG := [Vector2(5, -3), Vector2(0, -6), Vector2(-5, -3), Vector2(0, 0)]


func _geist_schweben() -> void:
	var g = C.get_character("Geist")
	if Spiel.testmodus or not g is CQFigur or not g.is_inside_tree():
		return
	var sp := g.get_node("Sprite2D") as Node2D
	if sp.has_meta("schwebt"):
		return
	sp.set_meta("schwebt", true)
	var basis := sp.position
	var t := sp.create_tween().set_loops()
	for p: Vector2 in GEIST_WEG:
		t.tween_property(sp, "position", basis + p, 1.3).set_trans(Tween.TRANS_SINE).set_ease(
			Tween.EASE_IN_OUT
		)


## W4-B13 „Geister: Vorbeischweben“: Ab und zu zieht ein Geist halb durchsichtig quer durch den Spukhaus-Raum
## (Bogen W4-B13, Schleife „schweben“ der Figur geist, Blick in Zugrichtung). Er gleitet langsam auf einer sanften
## Sinuskurve von Rand zu Rand und blendet an den Rändern ein und aus. Reines Ambiente ohne Text und Klickfläche,
## nur außerhalb von Szenen, im Testmodus nie (Bildvergleiche).
const GEISTER_ZUG_RAEUME := ["spukhaus_keller", "spukhaus_halle"]
const GEISTER_ZUG_PAUSE := Vector2(16.0, 30.0)  # Sekunden zwischen zwei Zügen
const GEISTER_ZUG_DAUER := 12.0
const GEISTER_ZUG_HOEHE := Vector2(150.0, 205.0)  # Fußlinie des Geists (oben genug, dass er über den Köpfen schwebt)


func _geister_ziehen(raum: CQRaum) -> void:
	if Spiel.testmodus or raum.has_meta("geister_zug"):
		return
	raum.set_meta("geister_zug", true)
	var pause := randf_range(5.0, 9.0)
	while is_instance_valid(raum) and raum.is_inside_tree():
		await raum.get_tree().create_timer(pause).timeout
		pause = randf_range(GEISTER_ZUG_PAUSE.x, GEISTER_ZUG_PAUSE.y)
		if not is_instance_valid(raum) or not raum.is_inside_tree():
			return
		if _g("R6"):  # die Geister sind geflohen (Genre-Tür)
			raum.remove_meta("geister_zug")
			return
		if Spiel.in_szene == 0:
			await geist_zieht_vorbei(
				raum, randf() < 0.5, randf_range(GEISTER_ZUG_HOEHE.x, GEISTER_ZUG_HOEHE.y)
			)


## Ein Zug: eigenes Sprite aus dem Blatt der Figur geist (nicht die Figur selbst, die im Keller stehen bleibt).
func geist_zieht_vorbei(raum: Node, nach_rechts: bool, y: float) -> void:
	var daten: Variant = JSON.parse_string(
		FileAccess.get_file_as_string("res://daten/figuren/geist.json")
	)
	if typeof(daten) != TYPE_DICTIONARY or not daten.animationen.has("schweben"):
		return
	var a: Dictionary = daten.animationen.schweben
	var gesamt := 0
	for e: Dictionary in daten.animationen.values():
		gesamt = maxi(gesamt, int(e.von) + int(e.bilder))
	var sp := Sprite2D.new()
	sp.texture = load("res://grafik/figuren/geist.png")
	sp.hframes = int(daten.get("spalten", gesamt))
	sp.vframes = ceili(float(gesamt) / sp.hframes)
	sp.offset = Vector2(0, -float(daten.bild[1]) / 2.0)
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.flip_h = not nach_rechts
	sp.modulate = Color(1, 1, 1, 0)
	sp.z_index = 5
	raum.add_child(sp)
	var folge: Array = a.get("folge", range(int(a.bilder)))
	var takt := float(a.ms) / 1000.0
	var x0 := -60.0 if nach_rechts else 700.0
	var x1 := 700.0 if nach_rechts else -60.0
	var schritt := func(k: float) -> void:
		if not is_instance_valid(sp):
			return
		sp.position = Vector2(lerpf(x0, x1, k), y + sin(k * TAU * 2.5) * 7.0).round()
		var t_s := k * GEISTER_ZUG_DAUER
		sp.frame = int(a.von) + int(folge[int(t_s / takt) % folge.size()])
	var t := sp.create_tween()
	t.tween_method(schritt, 0.0, 1.0, GEISTER_ZUG_DAUER)
	var blende := sp.create_tween()
	blende.tween_property(sp, "modulate:a", 0.65, 1.5)
	blende.tween_interval(GEISTER_ZUG_DAUER - 3.0)
	blende.tween_property(sp, "modulate:a", 0.0, 1.5)
	await t.finished
	if is_instance_valid(sp):
		sp.queue_free()


## Der Geist flieht (KELL_GST_0290) von Max weg durch die Wand und bleibt danach fort (Flucht-Pose aus
## Bogen W4-T05, Schleife „flucht“).
func _geist_flucht() -> void:
	var g = C.get_character("Geist")
	if not g is CQFigur or not g.is_inside_tree():
		return
	var ziel_x := -80.0 if C.player.position.x > g.position.x else 720.0
	await g.laufen_zu(Vector2(ziel_x, g.position.y - 20.0), 260.0, "flucht")
	Spiel.figur_hier("Geist", false)


## Laken im Keller: nur ein Gag, das echte Bettlaken wirft der Fledermann.
func benutzen_bettlaken(_obj, _x) -> bool:
	if _raum_id() == "spukhaus_keller":
		await _sag("W4_KELL_MAX_0380")
		return true
	return false


#endregion


#region R7 Lichterkette und R8 Agent ###############################################################
func benutzen_lichterkette(_obj, _x) -> bool:
	if _g("R7") and _lichterkette_offen().is_empty():
		await _sag("W4_HALL_MAX_0260")
		return true
	await _sag("W4_HALL_MAX_0040")
	while true:
		var offen := _lichterkette_offen()
		if offen.is_empty():
			break
		var wahl := await Spiel.auswahl(offen.map(func(i): return NACHRICHTEN[i][0]))
		if wahl < 0:
			break
		var n: int = offen[wahl]
		await _szene([NACHRICHTEN[n][0]] + NACHRICHTEN[n][1])
		var gehoert := _liste("W4_NACHRICHTEN")
		gehoert.append(n)
		Zustand.setze_wert("W4_NACHRICHTEN", gehoert)
		if n == NACHRICHTEN.size() - 1:
			Zustand.loese("R7")
			break  # die letzte Nachricht beendet das Gespräch
	return true


## Nachrichten, die Max an der Lichterkette noch wählen kann. Pflicht sind nur 2 und 3 (die 3 braucht
## FI_AUFL_MAX_0270) und „Bis später“: Das kommt, sobald 2 und 3 gehört sind, und löst R7
## (ChatGPT-Prüfung 19.12., D2: vorher erst nach allen fünf, 126 s statt 69 s). 1, 4 und 5 bleiben
## wählbar, solange sie nicht gehört sind, auch nach „Bis später“.
func _lichterkette_offen() -> Array:
	var gehoert := _liste("W4_NACHRICHTEN")
	var offen := []
	for i in NACHRICHTEN.size():
		if i in gehoert or (i == 2 and not 1 in gehoert):
			continue
		if i == NACHRICHTEN.size() - 1 and not (1 in gehoert and 2 in gehoert):
			continue
		offen.append(i)
	return offen


func gegenstand_fbi_agent(_obj, iid) -> bool:
	if _g("R8"):
		return false
	if iid == "notizbuch" and _g("R7"):
		await _szene(
			[
				"W4_HALL_MAX_0420",
				_taschenlampe_zittert,
				"W4_HALL_AGE_0430",
				"W4_HALL_MAX_0440",
				"W4_HALL_AGE_0450",
				_geben.bind("taste_untertitel"),
				"W4_HALL_MAX_0460"
			]
		)
	elif iid == "sonnenbrille":
		await _szene(["W4_HALL_AGE_0470", _geben.bind("taste_untertitel"), "W4_HALL_MAX_0480"])
	else:
		return false
	await _geben("taste_untertitel")
	Zustand.loese("R8")
	return true


## CT-3: „liest, Taschenlampe zittert“ (W4_HALL_AGE_0430). Ein kleiner Lichtfleck auf dem Lesegerät in seinen
## Händen zittert und flackert, solange er liest (etwa vier Sekunden), dann blendet er aus.
func _taschenlampe_zittert() -> void:
	var a = C.get_character("FbiAgent")
	if not (a is CQFigur) or not a.is_inside_tree() or Spiel.testmodus:
		return
	var sp := a.get_node_or_null("Sprite2D") as Sprite2D
	var seite := -1.0 if sp and sp.flip_h else 1.0
	var licht := Polygon2D.new()
	var punkte := PackedVector2Array()
	for j in 12:
		var w := TAU * j / 12.0
		punkte.append(Vector2(cos(w) * 9.0, sin(w) * 6.0))
	licht.polygon = punkte
	licht.color = Color("fff4b0", 0.4)
	var mitte := Vector2(25.0 * seite, -150.0)  # Kind der Figur: Größe und Lage gehen mit
	licht.position = mitte
	a.add_child(licht)
	var t := licht.create_tween()
	for i in 28:
		t.tween_callback(
			func():
				licht.position = mitte + Vector2(randi_range(-2, 2), randi_range(-1, 1))
				licht.modulate.a = randf_range(0.55, 1.0) if CQEffekte.flackern_erlaubt() else 0.8
		)
		t.tween_interval(0.14)
	t.tween_property(licht, "modulate:a", 0.0, 0.3)
	t.tween_callback(licht.queue_free)


## Agent Schmidts Sonnenbrille aus Welt 3 in der Halle aufgesetzt: Abkürzung für R8
func benutzen_inventar_sonnenbrille(_obj, _x) -> bool:
	if _raum_id() != "spukhaus_halle" or _g("R8"):
		return false
	return await gegenstand_fbi_agent(null, "sonnenbrille")


#endregion


#region R10 Käsemann ###############################################################################
func option_fledermann_0340() -> bool:
	await _laken_fliegt()
	Zustand.setze("W4_LAKEN_GEWORFEN")
	if is_instance_valid(R.current):
		_figuren_anwenden(R.current)
	return false


## Der Fledermann lässt das Laken dorthin segeln, wo es danach liegt (Runde 9, B20: Vorher hing es in der Luft und
## war dann weg).
const LAKEN_FLUG := preload("res://grafik/props/laken_fliegt.png")


func _laken_fliegt() -> void:
	var fle := C.get_character("Fledermann") as CQFigur
	var prop := R.current.get_prop("Bettlaken") if is_instance_valid(R.current) else null
	if CQFigur.gesten_aus() or fle == null or not fle.is_inside_tree() or prop == null:
		return
	fle.geste("laken_werfen", false)
	await fle.get_tree().create_timer(fle.bild_zeit("laken_werfen", 2)).timeout
	var sp := Sprite2D.new()
	sp.texture = LAKEN_FLUG
	sp.hframes = 2
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = 60
	R.current.add_child(sp)
	var bild := fle.get_node("Sprite2D") as Sprite2D
	var von := fle.position + Vector2(48.0 if bild.flip_h else -48.0, -30.0)
	var nach := prop.position + Vector2(0, -22)
	var segeln := func(k: float) -> void:
		sp.position = von.lerp(nach, k) + Vector2(sin(k * TAU * 1.25) * 26.0 * (1.0 - k), 0.0)
		sp.rotation = sin(k * TAU * 1.25 + 0.6) * 0.3 * (1.0 - k)
		sp.frame = int(k * 8.0) % 2
	segeln.call(0.0)
	var t := sp.create_tween()
	t.tween_method(segeln, 0.0, 1.0, 1.6).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN)
	# am Boden sackt es zu dem Häufchen zusammen, das danach dort liegt
	t.tween_property(sp, "scale", Vector2(0.95, 0.35), 0.16)
	t.parallel().tween_property(sp, "position", nach + Vector2(0, 21), 0.16)
	await t.finished
	sp.queue_free()


func kombi_bettlaken_pixel() -> bool:
	if _g("R10b"):
		return false
	await _sag("W4_KAPI_PIX_0370")
	Zustand.loese("R10b")
	return true


## Klick auf den Topf nimmt den Käse daneben, solange er noch dort liegt (R6-W4-107).
func benutzen_fondue_topf(_obj, _x) -> bool:
	var kaese = R.current.get_prop("FondueKaese") if is_instance_valid(R.current) else null
	if not is_instance_valid(kaese) or not kaese.visible:
		return false
	await kaese._on_click()
	return true


func ansehen_normaler_kaese_in_der_fabrik(_obj, _x) -> bool:
	await _sag("W4_FABR_PIX_0385" if _zaehle("W4_ANSEHEN_KAESE_FABRIK") > 1 else "W4_FABR_PIX_0380")
	return true


func gegenstand_bottiche(_obj, iid) -> bool:
	if iid == "amboss":
		await _sag("W4_FABR_MAX_0410")
		return true
	return false


## Max zeigt eine Einzelpose (leer: zurück zum Sprite)
func _max_pose(bild: String) -> void:
	if C.player is CQFigur:
		await C.player.pose_zeigen(bild, 0.15)


## Rückspulen in der Fabrik hält den Unfall an vier Einzelbildern an; Bild drei ist der offene
## Bottich (R10c).
func _einzelbilder() -> void:
	await _sag("W4_FABR_MAX_0140")
	var feld := Spiel.minispiel_oeffnen(EINZELBILD_FELD)
	feld.zeigen()
	var wahl: int = await feld.wahl()
	Spiel.minispiel_schliessen()
	if EINZELBILD_FALSCH.has(wahl):
		var f: Array = EINZELBILD_FALSCH[wahl]
		await _szene(
			[
				f[0],
				_max_pose.bind(EINZELBILD_POSE[wahl]),
				f[1],
				_max_pose.bind(""),
				"W4_FABR_PIX_0250"
			]
		)
		return
	if wahl != 2:
		return
	if _zustand_gegenstand("fondue_kaese") != "Wunderkäse" or not _hat("fondue_kaese"):
		await _sag("W4_FABR_MAX_0360")
		return
	if not (_hat("bettlaken") and _g("R10b")):
		await _sag("W4_FABR_MAX_0370")
		return
	await _szene(
		[
			"W4_FABR_MAX_0260",
			func(): _bildszene = CQW4Szenen.sturz_an(),
			"W4_FABR_NAR_0270",
			_variante.bind("Max", "max_kaesemann"),  # Käsemann steigt aus dem Bottich
			func(): await CQW4Szenen.sturz_aus(_bildszene),
			"W4_FABR_MAX_0280",
			"W4_FABR_PIX_0290",
			"W4_FABR_WIL_0300",
			"W4_FABR_MAX_0310",
			"W4_FABR_SIE_0320",
			"W4_FABR_FLE_0330",
			"W4_FABR_MAX_0340",
			"W4_FABR_PIX_0350"
		]
	)
	Zustand.loese("R10c")
	Zustand.loese("R10")
	_bildvarianten(_raum_id())  # jetzt Käsemann
	if is_instance_valid(_bildszene):
		_bildszene.queue_free()  # ab hier zeigt der Hintergrund selbst den offenen Bottich


#endregion


#region R11 Werbespot ##############################################################################
func gegenstand_dr_werbepause(_obj, iid) -> bool:
	match iid:
		"bananenschale":
			if _zustand_gegenstand("bananenschale") != "Stinkbombe":
				await _szene(
					[
						_werbepause_vom_podest,
						"W4_WERB_NAR_0160",
						_werbepause_aufs_podest,
						"W4_WERB_WER_0170",
						"W4_WERB_MAX_0180"
					]
				)
				return true
			if not _g("R10"):
				await _sag("W4_WERB_MAX_0490")
				return true
			if not _g("R11b"):
				await _sag("W4_WERB_MAX_0090")
				return true
			await _szene(
				[
					_wurf_vorbereiten,
					"W4_WERB_MAX_0190",
					_wurf_abschliessen,
					"W4_WERB_NAR_0200",
					"W4_WERB_WER_0210",
					_werbepause_flucht,
					"W4_WERB_WIL_0250"
				]
			)
			await _abgeben("bananenschale")
			Zustand.loese("R11c")
			if is_instance_valid(R.current):
				_figuren_anwenden(R.current)
			return true
		"amboss":
			await _szene(["W4_WERB_NAR_0230", "W4_WERB_MAX_0240"])
			return true
	return false


## Stinkbombe: Der Wurf fällt auf „Ich werfe.“ am Ende von WERB_MAX_0190. Er beginnt WURF_VORLAUF Sekunden vor dem
## Ende der Aufnahme (Deutsch und Englisch verschieden lang); ohne Stimme oder nach einem Klick gleich nach dem Satz.
## „PFFFT“ kommt erst, wenn die Schale aus der Hand ist.
const WURF_ZEILE := "W4_WERB_MAX_0190"
const WURF_VORLAUF := 1.5
const WURF_FLUG := 1.3  # Sekunden vom Ausholen, bis die Schale weg ist
var _wurf_offen := false
var _wurf_start := 0


func _wurf_vorbereiten() -> void:
	_wurf_offen = C.Max is CQFigur and C.Max.hat_animation("werfen") and not CQFigur.gesten_aus()
	_wurf_auf_stichwort()  # läuft neben dem Satz her


func _wurf_auf_stichwort() -> void:
	while _wurf_offen and not CQFigur.gesten_aus():
		if Klang.stimme_rest(WURF_ZEILE) <= WURF_VORLAUF:
			_werfen()
			return
		await E.get_tree().process_frame


func _werfen() -> void:
	_wurf_offen = false
	_wurf_start = Time.get_ticks_msec()
	C.Max.geste("werfen", false)


func _wurf_abschliessen() -> void:
	if CQFigur.gesten_aus():
		_wurf_offen = false
		return
	if _wurf_offen:
		_werfen()
	while (
		C.Max.geste_laeuft
		and Time.get_ticks_msec() - _wurf_start < WURF_FLUG * 1000
		and not CQFigur.gesten_aus()
	):
		await E.get_tree().process_frame


## Werbepause steht auf dem Podest. Zum Ausrutschen läuft er auf den freien Boden rechts davon, damit er und die
## Schale nicht über Podest und Max liegen; danach steht er wieder oben (Sebastian 27.12.2026).
const PODEST := Vector2(693, 271)
const RUTSCHPLATZ := Vector2(790, 306)


func _werbepause() -> CQFigur:
	var w = C.get_character("DrWerbepause")
	if CQFigur.gesten_aus() or not w is CQFigur or not w.is_inside_tree():
		return null
	return w


func _werbepause_vom_podest() -> void:
	var w := _werbepause()
	if w == null:
		return
	# Er springt schwungvoll herunter, die Schale liegt einen Schritt vor ihm. Vorher rannte er grundlos auf sie zu
	# (Sebastian, 28.12.2026)
	w.schauen_zu(w.position.x + 100.0)
	await _werbepause_huepft(w, RUTSCHPLATZ, "sprung_kurz", 0.4, 0.6)
	if not is_instance_valid(w) or CQFigur.gesten_aus():
		return
	C.Max.schauen_zu(w.position.x)
	if not Spiel.zeile_gesagt.is_connected(_werbepause_rappelt):
		Spiel.zeile_gesagt.connect(_werbepause_rappelt)


## „rutscht quer durchs Set, durch die Kulisse, zurück durch die Kulisse“: Vorher fiel er nur um und lag bis zum
## Ende des Satzes still (30.12.2026). Vom Aufschlag an gleitet er rechts aus dem Bild und kommt wieder herein.
func _werbepause_rutscht(w: CQFigur) -> void:
	await E.get_tree().create_timer(w.bild_zeit("ausrutschen", 12)).timeout
	if not is_instance_valid(w) or CQFigur.gesten_aus():
		return
	var gleiten := func(x: float):
		w.position.x = x
		w.sync_buffered_position()
	var t := w.create_tween()
	t.tween_method(gleiten, RUTSCHPLATZ.x, RUTSCHPLATZ.x + 330.0, 0.75)
	t.tween_interval(0.55)
	(
		t
		. tween_method(gleiten, RUTSCHPLATZ.x + 330.0, RUTSCHPLATZ.x, 1.0)
		. set_trans(Tween.TRANS_QUAD)
		. set_ease(Tween.EASE_OUT)
	)


## Zur dritten Blase („Dann steht er wieder auf dem Podest“): aufrappeln, dann zurück.
func _werbepause_rappelt(blase: String) -> void:
	var w := _werbepause()
	if w != null and blase == "W4_WERB_NAR_0160_2":
		_werbepause_rutscht(w)
	if blase != "W4_WERB_NAR_0160_3":
		return
	Spiel.zeile_gesagt.disconnect(_werbepause_rappelt)
	if w == null:
		return
	await w.geste("aufrappeln")
	if is_instance_valid(w) and not CQFigur.gesten_aus():
		await w.laufen_zu(PODEST, 260.0, "rennen")


func _werbepause_aufs_podest() -> void:
	if Spiel.zeile_gesagt.is_connected(_werbepause_rappelt):
		Spiel.zeile_gesagt.disconnect(_werbepause_rappelt)
	var w = C.get_character("DrWerbepause")
	if not w is CQFigur or not w.is_inside_tree():
		return
	while (
		is_instance_valid(w) and (w.geste_laeuft or (w._lauf_tween and w._lauf_tween.is_running()))
	):
		await Spiel.get_tree().process_frame
		if CQFigur.gesten_aus():
			break
	if not is_instance_valid(w):
		return
	if w.position.distance_to(PODEST) > 2.0:
		await w.laufen_zu(PODEST, 260.0, "rennen")
	if is_instance_valid(w):
		w.hinstellen(PODEST)
		w.schauen_zu(C.Max.position.x)


## „springt vom Podest“ (W4_WERB_WER_0120): Während der Flugbilder geht es nach vorn auf den Boden.
func _werbepause_springt() -> void:
	var w := _werbepause()
	if w == null or not w.hat_animation("sprung"):
		return
	var seite := -1.0 if C.Max.position.x < w.position.x else 1.0
	w.schauen_zu(w.position.x + seite * 100.0)
	var ziel := Vector2(PODEST.x + (66.0 if seite > 0.0 else 40.0), 312.0)
	await _werbepause_huepft(w, ziel, "sprung", 0.8, 0.9)


func _werbepause_huepft(w: CQFigur, ziel: Vector2, geste: String, ab: float, flug: float) -> void:
	var t := w.create_tween()
	t.tween_interval(ab)
	t.tween_method(
		func(pos: Vector2):
			w.position = pos
			w.sync_buffered_position(),
		w.position,
		ziel,
		flug
	)
	await w.geste(geste)


## Werbepause rennt nach rechts aus dem Bild (WERB_NAR_0200, PC-Liste Zeile 20): Renn-Gang aus dem Lauf-Rig.
func _werbepause_flucht() -> void:
	var w = C.get_character("DrWerbepause")
	if not w is CQFigur or not w.is_inside_tree():
		return
	await w.laufen_zu(Vector2(1400, 308), 330.0, "rennen")
	Spiel.figur_hier("DrWerbepause", false)


func gegenstand_werbepause(obj, iid) -> bool:
	return await gegenstand_dr_werbepause(obj, iid)


func benutzen_produktpodest(_obj, _x) -> bool:
	if _g("R11b") and not _g("R11c"):
		await _sag("W4_WERB_MAX_0470")
		return true
	return false


## Zeigt die Panels (Nummern in w4_comic_panels.png) nebeneinander unter der Erzählzeile, eins nach
## dem anderen mit kleinem Aufploppen. Liefert die Ebene für _comic_weg().
func _comic_abspielen(folge: Array) -> CanvasLayer:
	if Spiel.testmodus or E.cutscene_skipped:
		return null
	const BILDER := preload("res://grafik/ambiente/w4_comic_panels.png")
	const GROESSE := Vector2(100, 96)
	const MASS := 1.4
	const LUECKE := 8.0
	var ebene := CanvasLayer.new()
	ebene.layer = 55
	Spiel.add_child(ebene)
	var breite := folge.size() * GROESSE.x * MASS + (folge.size() - 1) * LUECKE
	var x0 := (640.0 - breite) / 2.0
	var t: Tween = null
	for k in folge.size():
		var bild := TextureRect.new()
		var at := AtlasTexture.new()
		at.atlas = BILDER
		at.region = Rect2(Vector2(int(folge[k]) * GROESSE.x, 0), GROESSE)
		bild.texture = at
		bild.size = GROESSE
		bild.pivot_offset = GROESSE / 2.0
		bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		bild.mouse_filter = Control.MOUSE_FILTER_IGNORE
		bild.position = Vector2(
			x0 + k * (GROESSE.x * MASS + LUECKE) + GROESSE.x * (MASS - 1.0) / 2.0, 120.0
		)
		bild.scale = Vector2.ZERO
		ebene.add_child(bild)
		if t == null:
			t = bild.create_tween()
		t.tween_interval(0.5 if k == 0 else 0.7)
		t.tween_property(bild, "scale", Vector2.ONE * MASS * 1.1, 0.15)
		t.tween_property(bild, "scale", Vector2.ONE * MASS, 0.1)
	return ebene


func _comic_weg(ebene: CanvasLayer) -> void:
	if not is_instance_valid(ebene):
		return
	var t := ebene.create_tween()
	for c in ebene.get_children():
		t.parallel().tween_property(c, "modulate:a", 0.0, 0.3)
	t.tween_callback(ebene.queue_free)


func benutzen_taste_sendersuchlauf(_obj, _x) -> bool:
	if not _g("R11d"):
		await _sag("W4_WERB_MAX_0500")
		return true
	return false  # Nehmen aus dem Bauplan (0220)


## Comic-Panels sortieren (R11d): vier Panels auf dem Sortier-Bildschirm der Reihe nach legen.
func ansehen_comic_panels(_obj, _x) -> bool:
	if not _g("R11c") or _g("R11d"):
		return false
	var fehl := int(Zustand.wert("W4_PANEL_FEHLER", 0))
	await _sag(
		(
			"W4_WERB_MAX_0350"
			if fehl > 0
			else ("W4_WERB_MAX_0265" if Zustand.ist("W4_PANELS_GESEHEN") else "W4_WERB_MAX_0260")
		)
	)
	Zustand.setze("W4_PANELS_GESEHEN")
	# Sortier-Bildschirm (W4-G05): Panels oben anklicken, sie landen unten der Reihe nach
	var feld := Spiel.minispiel_oeffnen(PANEL_FELD)
	feld.zeigen(PANELS)
	var folge: Array = await feld.reihe()
	Spiel.minispiel_schliessen()
	if folge.is_empty():
		return true
	var reihe := folge.map(func(i): return PANELS[i])
	# R6-FA-18: Der Mini-Comic läuft groß im Bild, Panel für Panel in der gelegten Reihenfolge
	var comic := _comic_abspielen(folge)
	if reihe == PANELS:
		await _sag("W4_WERB_NAR_0360")
		_comic_weg(comic)
		await _szene(["W4_WERB_MAX_0370", "W4_WERB_WIL_0380", "W4_WERB_FLE_0390"])
		Zustand.loese("R11d")
		Zustand.loese("R11")
		return true
	await _sag("W4_WERB_NAR_0320")
	_comic_weg(comic)
	await _szene(["W4_WERB_MAX_0330", "W4_WERB_SIE_0340"])
	Zustand.setze_wert("W4_PANEL_FEHLER", fehl + 1)
	if fehl == 0:
		await _sag("W4_WERB_PIX_0310")
	return true


func benutzen_comic_panels(obj, x) -> bool:
	return await ansehen_comic_panels(obj, x)


## Die vier Einzelflächen decken „Comic-Panels“ fast ganz zu: Ein Linksklick auf jedes Panel öffnet den
## Sortierbildschirm, Ansehen bleibt die Einzelzeile (Review 23.12., R6-W4-208).
func benutzen_panel_schurke_lacht(obj, x) -> bool:
	return await ansehen_comic_panels(obj, x)


func benutzen_panel_held_springt(obj, x) -> bool:
	return await ansehen_comic_panels(obj, x)


func benutzen_panel_explosion(obj, x) -> bool:
	return await ansehen_comic_panels(obj, x)


func benutzen_panel_schurke_im_kaese(obj, x) -> bool:
	return await ansehen_comic_panels(obj, x)


#endregion


#region R12 Senderzentrale #########################################################################
func benutzen_zahlenfeld_mit_code(_obj, _x) -> bool:
	if _g("R12b"):
		return false
	if not _g("R7"):
		await _sag("W4_EMPF_PIX_0350")
	elif not _hat("archivband"):
		await _sag("W4_EMPF_PIX_0340")
	elif not Zustand.ist("W4_CODE_BEKANNT"):
		await _sag("W4_EMPF_MAX_0240")
	else:
		await _szene(["W4_EMPF_MAX_0170", "W4_EMPF_SIC_0180", "W4_EMPF_MAX_0190"])
		Zustand.setze("W4_CODE_EINGEGEBEN")
	return true


## Das Archivband nimmt Max erst, wenn er von der Lichterkette weiß, was es ist: Opas Antwort auf
## „Wer ist Zappmann“ (Nachricht 2) nennt die Puppenstube. Vorher hing das an ganz R7, und wer die
## Antwort schon kannte, hörte trotzdem „Ich kenn keinen, der so heißt“ (Prüffund 397).
func _band_bekannt() -> bool:
	return _g("R7") or 1 in _liste("W4_NACHRICHTEN")


func benutzen_archivband(_obj, _x) -> bool:
	if _band_bekannt():
		return false  # Nehmen aus dem Bauplan (0080)
	await _sag("W4_ARCH_MAX_0090")
	return true


func ansehen_band_in_der_presse(_obj, _x) -> bool:
	if _hat("archivband") or _g("R13"):
		await Spiel.ersatz("", true)  # das Band steckt nicht mehr drin (R6-W4-223)
		return true
	var zweites := _zaehle("W4_ANSEHEN_BAND") > 1
	if _band_bekannt():
		await _sag("W4_ARCH_MAX_0075" if zweites else "W4_ARCH_MAX_0070")
	else:
		await _sag("W4_ARCH_MAX_0095" if zweites else "W4_ARCH_MAX_0090")
	return true


func gegenstand_muellpresse(_obj, iid) -> bool:
	if iid == "drehbuch":
		await _sag("W4_ARCH_MAX_0130")
		return true
	return false


#endregion


#region R13 Zappmann ###############################################################################
func ansehen_goldenes_sofa(_obj, _x) -> bool:
	if _g("R13") or int(Zustand.wert("W4_KAMPF", 0)) > 0:
		return false
	await _sag("W4_STUD_MAX_0045" if Zustand.ist("W4_SOFA_GESEHEN") else "W4_STUD_MAX_0040")
	Zustand.setze("W4_SOFA_GESEHEN")
	await _angebot()
	return true


func benutzen_goldenes_sofa(obj, x) -> bool:
	return await ansehen_goldenes_sofa(obj, x)


func benutzen_zappmann(obj, x) -> bool:
	if Spiel.ist_pixel():
		return false
	return await ansehen_goldenes_sofa(obj, x)


## Das Sofa-Angebot: Zusagen enden im Albtraum, erst die Ablehnung startet den Kampf.
func _angebot() -> void:
	await _szene(["W4_STUD_ZAP_0050", "W4_STUD_PIX_0060"])
	while true:
		var wahl := await Spiel.auswahl(
			["W4_STUD_MAX_0070", "W4_STUD_MAX_0080", "W4_STUD_MAX_0090"]
		)
		match wahl:
			0:
				await _szene(
					[
						"W4_STUD_MAX_0070",
						func(): _bildszene = await CQW4Szenen.albtraum_an(),
						"W4_STUD_NAR_0100",
						"W4_STUD_MAX_0110",
						func(): await CQW4Szenen.albtraum_pixel(_bildszene),
						"W4_STUD_PIX_0120",
						func(): CQW4Szenen.albtraum_aus(_bildszene),
						"W4_STUD_NAR_0130",
						"W4_STUD_ZAP_0140"
					]
				)
			1:
				await _szene(["W4_STUD_MAX_0080", "W4_STUD_ZAP_0150"])
			_:
				await _szene(
					[
						"W4_STUD_MAX_0090",
						"W4_STUD_MAX_0160",
						"W4_STUD_PIX_0170",
						"W4_STUD_ZAP_0180",
						"W4_STUD_MAX_0190"
					]
				)
				Zustand.setze_wert("W4_KAMPF", 1)
				return


## R6-FA-17: „Die Balken rasten ein.“ Eine Sekunde lang glitzert das ganze Bild (Lichtpunkte wie
## der Effekt „glitzern“, nur bildfüllend und dichter). Läuft neben dem Satz her.
## Das Glitzerlicht kommt erst mit seinem Satz („Glitzerlicht fällt durchs Bild“), der zweiten Blase (Runde 9, C61)
func _testbild_glitzern_gleich() -> void:
	_testbild_glitzern_warten()  # nicht abwarten, die Szene läuft weiter


func _testbild_glitzern_warten() -> void:
	while not Spiel.testmodus and not E.cutscene_skipped:
		var zeile: String = await Spiel.zeile_gesagt
		if zeile == "W4_TEST_NAR_0320_2":
			_testbild_glitzern()
			return
		if not zeile.begins_with("W4_TEST_NAR_0320"):
			return


const BALKEN_X := [109, 171, 233, 295, 356, 416, 478]
const BALKEN_BREIT := 54
const BALKEN_UNTEN := 250
const BALKEN_TIEFER := [9, 4, 12, 6, 10, 3, 8]


func _balken_lose() -> void:
	if Spiel.testmodus or CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return
	var props := R.current.get_node_or_null("Props")
	if props == null:
		return
	var halter := Node2D.new()
	var bild: Texture2D = load("res://grafik/hintergruende/w4_bg_testbild_geordnet_v01.png")
	for i in BALKEN_X.size():
		var b := Sprite2D.new()
		b.centered = false
		b.texture = bild
		b.region_enabled = true
		b.region_rect = Rect2(BALKEN_X[i], 0, BALKEN_BREIT, BALKEN_UNTEN)
		b.position = Vector2(BALKEN_X[i], BALKEN_TIEFER[i])
		b.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		halter.add_child(b)
	props.add_child(halter)
	props.move_child(halter, 0)
	halter.modulate.a = 0.0
	halter.create_tween().tween_property(halter, "modulate:a", 1.0, 0.5)  # wie der neue Hintergrund
	while not E.cutscene_skipped:
		var zeile: String = await Spiel.zeile_gesagt
		if not is_instance_valid(halter):
			return
		if zeile != "W4_TEST_PIX_0310":
			break
	if not is_instance_valid(halter):
		return
	var t := halter.create_tween()
	for b: Node2D in halter.get_children():
		t.tween_property(b, "position:y", 0.0, 0.13).set_trans(Tween.TRANS_BACK).set_ease(
			Tween.EASE_OUT
		)
	await t.finished
	if is_instance_valid(halter):
		halter.queue_free()


func _testbild_glitzern() -> void:
	var raum := R.current
	if not is_instance_valid(raum) or not raum.has_node("Props") or CQFigur.gesten_aus():
		return
	var n := Node2D.new()
	n.z_index = 50
	raum.get_node("Props").add_child(n)
	var sicht := raum.get_viewport().get_canvas_transform().affine_inverse()
	var oben_links: Vector2 = sicht * Vector2.ZERO
	var ende := Time.get_ticks_msec() + 1000
	_glitzern_laufen(n, oben_links, ende)


func _glitzern_laufen(n: Node2D, ol: Vector2, ende: int) -> void:
	while is_instance_valid(n) and Time.get_ticks_msec() < ende:
		for k in 10:
			# kleiner Stern: Kreuz aus fünf Pixeln je Arm-Länge 2
			var p := Polygon2D.new()
			p.polygon = PackedVector2Array(
				[
					Vector2(-1, -3),
					Vector2(1, -3),
					Vector2(1, -1),
					Vector2(3, -1),
					Vector2(3, 1),
					Vector2(1, 1),
					Vector2(1, 3),
					Vector2(-1, 3),
					Vector2(-1, 1),
					Vector2(-3, 1),
					Vector2(-3, -1),
					Vector2(-1, -1)
				]
			)
			p.color = Color(1, 1, 0.92, 0.95)
			p.position = (ol + Vector2(randf_range(0, 640), randf_range(0, 360))).round()
			n.add_child(p)
			var t := p.create_tween()
			t.tween_property(p, "position:x", p.position.x + 3.0, 0.5)
			t.parallel().tween_property(p, "modulate:a", 0.0, 0.5)
			t.tween_callback(p.queue_free)
		await Engine.get_main_loop().process_frame
	if is_instance_valid(n):
		await Engine.get_main_loop().create_timer(0.6).timeout
		if is_instance_valid(n):
			n.queue_free()


func _studio_pause(an: bool) -> void:
	var raum := R.current
	if not raum is CQRaum or CQFigur.gesten_aus():
		return
	raum.einfrieren(an, ["Zappmann"])
	var z = C.get_character("Zappmann")
	# Er steht mitten im Studio; „starren“ ist die Fassung auf dem Sofa
	if an and z is CQFigur and z.hat_animation("starren_steht"):
		z.geste_halten("starren_steht", 30.0, false)
	elif not an and z is CQFigur:
		z.geste_ende()


## Zappmann hört auf zu starren und redet, während um ihn herum alles angehalten ist.
func _zappmann_regt_sich() -> void:
	var z := C.get_character("Zappmann") as CQFigur
	if z and not CQFigur.gesten_aus():
		z.geste_ende()


## Kampf: Pause, Bild-in-Bild mit Archivband, Stumm, Untertitel, Sendersuchlauf. Falsche Tasten
## sagen, was fehlt; Scheitern gibt es nicht.
func _kampf(t: String) -> void:
	var schritt := int(Zustand.wert("W4_KAMPF", 1))
	match t:
		"taste_rueckspulen":
			await _sag("W4_STUD_ZAP_0510")
		"taste_pause":
			if schritt == 1:
				# R6-FA-15: Für den Erzählsatz steht alles, nur Zappmann starrt und blinzelt. Es steht auch
				# noch, während er sich darüber beschwert (30.12.2026: vorher spielte die Show schon weiter)
				await _szene(
					[
						_studio_pause.bind(true),
						"W4_STUD_NAR_0200",
						_zappmann_regt_sich,
						"W4_STUD_ZAP_0210",
						_studio_pause.bind(false),
						"W4_STUD_MAX_0220"
					]
				)
				Zustand.setze_wert("W4_KAMPF", 2)
			else:
				await _sag("W4_STUD_MAX_0580")
		"splitscreen_adapter":
			if not _hat("archivband"):
				await _sag("W4_STUD_MAX_0550")
			elif schritt < 2:
				await _sag("W4_STUD_MAX_0560")
			elif schritt == 2:
				await _szene(
					[
						_zappmann_sitzt.bind(true, true),
						_archivband_bild.bind(true),
						"W4_STUD_NAR_0230",
						"W4_STUD_ZAP_0240",
						"W4_STUD_MAX_0250",
						"W4_STUD_NAR_0260",
						_archivband_bild.bind(false)
					]
				)
				Zustand.setze_wert("W4_KAMPF", 3)
			else:
				await Spiel.ersatz()
		"taste_stumm":
			if schritt < 2:
				await _sag("W4_STUD_MAX_0520")
			elif schritt == 3:
				await _szene(["W4_STUD_MAX_0270", "W4_STUD_NAR_0280", "W4_STUD_MAX_0290"])
				Zustand.setze("W4_APPLAUS_AUS")  # Hintergrund: Applaus-Schild aus
				Zustand.setze_wert("W4_KAMPF", 4)
			else:
				await Spiel.ersatz()
		"taste_untertitel":
			if schritt == 4:
				await _szene(
					["W4_STUD_ZAP_0300", "W4_STUD_MAX_0310", "W4_STUD_PIX_0320", "W4_STUD_NAR_0330"]
				)
				Zustand.setze("W4_QUOTE_ROT")  # Hintergrund: Quote eingebrochen
				Zustand.setze_wert("W4_KAMPF", 5)
			elif schritt < 2:
				await _sag("W4_STUD_MAX_0530")
			else:
				await Spiel.ersatz()  # „Ich muss ihn erst anhalten“ passt nach der Pause nicht mehr
		"taste_sendersuchlauf":
			if schritt == 5:
				await _sieg()
			elif schritt < 4:
				await _sag("W4_STUD_MAX_0540")
			else:
				await Spiel.ersatz()  # der Ton ist schon aus


## W4-R14: Bild-in-Bild mit dem Archivband (W4_STUD_NAR_0230 bis 0260). Rechts oben läuft Zappmanns erste
## Kindersendung (Raumbild w4_bg_kindersendung, verkleinert, leicht vergilbt), davor der junge Zappmann
## mit der Handpuppe (Blatt junger_zappmann, Folge „puppenspiel“).
const ARCHIV_RAHMEN := Rect2(338, 46, 288, 162)  # 0,45 × 640 × 360, unter der Pfote oben rechts
const ARCHIV_FIGUR := Vector2(205, 302)  # Fußpunkt im Raumbild, links neben der Puppenbühne
var _archiv: CanvasLayer


func _archivband_bild(an: bool) -> void:
	if is_instance_valid(_archiv):
		_archiv.queue_free()
		_archiv = null
	if not an:
		return
	_archiv = CanvasLayer.new()
	_archiv.layer = 5  # unter den Sprechblasen (Ebene 10)
	var rand := ColorRect.new()
	rand.color = Color("181425")
	rand.position = ARCHIV_RAHMEN.position - Vector2(3, 3)
	rand.size = ARCHIV_RAHMEN.size + Vector2(6, 6)
	rand.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_archiv.add_child(rand)
	var bild := TextureRect.new()
	bild.texture = load("res://grafik/hintergruende/w4_bg_kindersendung_v01.png")
	bild.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	bild.stretch_mode = TextureRect.STRETCH_SCALE
	bild.position = ARCHIV_RAHMEN.position
	bild.size = ARCHIV_RAHMEN.size
	bild.mouse_filter = Control.MOUSE_FILTER_IGNORE
	bild.modulate = Color(1.0, 0.94, 0.82)
	_archiv.add_child(bild)
	var massstab := ARCHIV_RAHMEN.size.x / 640.0
	var figur := Sprite2D.new()
	figur.texture = load("res://grafik/figuren/junger_zappmann.png")
	figur.hframes = 11
	figur.frame = 8
	figur.centered = false
	figur.offset = Vector2(-47, -191)
	figur.scale = Vector2(massstab, massstab)
	figur.position = ARCHIV_RAHMEN.position + ARCHIV_FIGUR * massstab
	figur.modulate = bild.modulate
	_archiv.add_child(figur)
	var folge := [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 2, 2, 2, 2, 2, 2]
	var t := figur.create_tween().set_loops()
	for f in folge:
		t.tween_callback(func(): figur.frame = 8 + f)
		t.tween_interval(0.16)
	Spiel.get_tree().root.add_child(_archiv)


## Die Übergabe (Runde 9, B73): Max stellt sich so vor das Sofa, dass die Hände sich treffen, und nimmt Zappmann
## die Goldene zum zweiten Satzteil ab („Sie gehört einem alten Mann“).
func _max_zur_goldenen() -> void:
	var mx := C.get_character("Max") as CQFigur
	var z := C.get_character("Zappmann") as CQFigur
	if CQFigur.gesten_aus() or mx == null or z == null or not mx.is_inside_tree():
		return
	# Auf der Seite bleiben, auf der er steht: Dreht Zappmann sich im Sitzen um, springt er
	var seite := -1.0 if mx.position.x < z.position.x else 1.0
	var platz := Vector2(z.position.x + seite * ZAPP_HAND * absf(z.scale.x), ZAPP_GESPRAECH.y)
	platz.x += seite * MAX_HAND * (R.current as CQRaum).skala_bei(platz.y)
	var px := C.get_character("Pixel") as CQFigur
	if px != null and px.is_inside_tree() and absf(px.position.x - platz.x) < 50.0:
		px.laufen_zu(Vector2(platz.x + seite * 62.0, px.position.y), 110.0)
	await mx.laufen_zu(platz, 110.0)
	if px != null and px.is_inside_tree():
		px.schauen_zu(z.position.x)
	mx.schauen_zu(z.position.x)
	z.schauen_zu(mx.position.x)
	if not Spiel.zeile_gesagt.is_connected(_goldene_nehmen):
		Spiel.zeile_gesagt.connect(_goldene_nehmen)


## Max steht nach der Übergabe dicht am Sofa. Er macht Platz, sonst steht Zappmann verdeckt hinter ihm auf (30.12.2026).
func _zappmann_steht_auf() -> void:
	var mx := C.get_character("Max") as CQFigur
	if not CQFigur.gesten_aus() and mx != null and mx.is_inside_tree():
		var seite := -1.0 if mx.position.x < ZAPP_SOFA.x else 1.0
		var platz := Vector2(ZAPP_SOFA.x + seite * 66.0, ZAPP_GESPRAECH.y + 12.0)
		if absf(mx.position.x - ZAPP_SOFA.x) < 60.0:
			await mx.laufen_zu(platz, 80.0)
			mx.schauen_zu(ZAPP_SOFA.x)
	await _zappmann_sitzt(false, true)


const ZAPP_HAND := -4.0  # Fernbedienung in „fernbedienung“, vom Fußpunkt aus im Maß des Blatts
const MAX_HAND := 47.0  # Fingerspitze in „goldene_nehmen“


func _goldene_nehmen(blase: String) -> void:
	if blase in ["W4_STUD_ZAP_0390", "W4_STUD_ZAP_0390_1"]:
		return
	Spiel.zeile_gesagt.disconnect(_goldene_nehmen)
	var mx := C.get_character("Max") as CQFigur
	var z := C.get_character("Zappmann") as CQFigur
	if CQFigur.gesten_aus() or E.cutscene_skipped or mx == null or z == null:
		return
	if blase != "W4_STUD_ZAP_0390_2" or not mx.hat_animation("goldene_nehmen"):
		return
	mx.geste("goldene_nehmen", false)
	await Spiel.get_tree().create_timer(mx.bild_zeit("goldene_nehmen", 5)).timeout
	if is_instance_valid(z) and z.geste_laeuft:
		z.geste_ende()


func _sieg() -> void:
	var zeilen := [
		"W4_STUD_ZAP_0340",
		"W4_STUD_MAX_0350",
		"W4_STUD_NAR_0360",
		"W4_STUD_ZAP_0370",
		"W4_STUD_MAX_0380",
		_max_zur_goldenen,
		"W4_STUD_ZAP_0390",
		"W4_STUD_MAX_0400",
		_geben.bind("goldene_fernbedienung"),
		_zappmann_steht_auf,
		"W4_STUD_ZAP_0410"
	]
	if not _hinweis_stufe_3():
		zeilen.append("W4_STUD_PIX_0440")
	zeilen.append("W4_STUD_PIX_0450")
	await _szene(zeilen)
	await _geben("goldene_fernbedienung")
	# Pixels vierter Wunsch auf Seite 3: Milch (W4_STUD_PIX_0450)
	Zustand.setze_wert("EINKAUFSLISTE", maxi(int(Zustand.wert("EINKAUFSLISTE", 0)), 4))
	Zustand.loese("R13")


## Goldene Fernbedienung ansehen: beim zweiten Mal (0435) zählt Pixel einmal die Backzutaten auf
## (0420). Stand vorher in der Pflichtszene nach dem Sieg und nahm Opas Auftritt im Finale
## vorweg (Prüffund 435, Sebastian 12.12.2026).
func ansehen_inventar_goldene_fernbedienung(_obj, _x) -> bool:
	var n := int(Zustand.wert("W4_GOLD_ANGESEHEN", 0)) + 1
	Zustand.setze_wert("W4_GOLD_ANGESEHEN", n)
	if n == 1:
		await _sag("W4_STUD_MAX_0430")
		return true
	await _sag("W4_STUD_MAX_0435")
	if n == 2:
		await _sag("W4_STUD_PIX_0420")
	return true


func gegenstand_zappmann(_obj, iid) -> bool:
	if iid == "amboss":
		await _sag("W4_STUD_MAX_0680")
		return true
	return false


## Die Goldene Fernbedienung bringt Max heim: Werbeblock, dann das Finale auf dem Dachboden.
func benutzen_inventar_goldene_fernbedienung(_obj, _x) -> bool:
	if not _g("R13"):
		return false
	await _sag("W4_STUD_MAX_0460")
	await _abschluss()
	return true


#endregion


#region Abschluss ##################################################################################
## Pixels Lob nur ohne einen einzigen Hinweis der Stufe 3 in dieser Welt
#region Gesprächsanfänge, Inventar-Blicke, Rauschen ###############################################
## Pixel und Flimmer im Rauschen: kleines Gespräch mit vier Fragen.
func pixel_flimmer(_obj, _x) -> bool:
	if _raum_id() != "rauschen":
		return false
	if _einmal("W4_FLIMMER_GESCHNUPPERT"):
		await _sag("W4_PIXM_PIX_0220")
	var optionen := [
		"UI_W4_FLIMMER_HUNGER", "W4_RAU_PIX_0260", "W4_RAU_PIX_0290", "W4_RAU_PIX_0310"
	]
	while true:
		var w := await Spiel.auswahl(optionen)
		match w:
			0:
				await _szene(
					["W4_RAU_FLI_0230", "W4_RAU_PIX_0240", "W4_RAU_FLI_0250", "W4_RAU_PIX_0255"]
				)
			1:
				await _szene(["W4_RAU_PIX_0260", "W4_RAU_FLI_0270", "W4_RAU_PIX_0280"])
			2:
				await _szene(["W4_RAU_PIX_0290", "W4_RAU_FLI_0300"])
			_:
				if w == 3:
					await _szene(["W4_RAU_PIX_0310", "W4_RAU_FLI_0320"])
				return true
	return true


## Billig-Fernbedienung: Max' Blick hängt davon ab, wie viele Tasten schon drinstecken.
func ansehen_inventar_billig_fernbedienung(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		return false  # Schnuppern (SCHNUPPERN) oder Max' Zeile
	var n := TASTEN.filter(func(t): return _hat(t)).size()
	var stufe := "0" if n == 0 else ("1" if n <= 2 else ("4" if n < TASTEN.size() else "6"))
	var zweites := _zaehle("W4_ANSEHEN_FERNBEDIENUNG_" + stufe) > 1
	match stufe:
		"0":
			await _sag("W4_FERN_MAX_0015" if zweites else "W4_FERN_MAX_0010")
		"1":
			await _sag("W4_FERN_MAX_0025" if zweites else "W4_FERN_MAX_0020")
		"4":
			await _sag("W4_FERN_MAX_0035" if zweites else "W4_FERN_MAX_0030")
		"6":
			await _sag("W4_FERN_MAX_0035" if zweites else "W4_FERN_MAX_0030")
			await _sag("W4_FERN_PIX_0045" if zweites else "W4_FERN_PIX_0040")
	return true


## Drehbuch des Erzählers in anderen Sendern: dort steht anderes drin.
func ansehen_inventar_drehbuch(_obj, _x) -> bool:
	var rid := _raum_id()
	if rid == "sitcom_kueche":
		await _sag("W4_VERH_MAX_0265" if _zaehle("W4_DREHBUCH_SITCOM") > 1 else "W4_VERH_MAX_0260")
		return true
	if GENRE.get(rid, "") == "comic":
		await _sag("W4_VERH_MAX_0275" if _zaehle("W4_DREHBUCH_COMIC") > 1 else "W4_VERH_MAX_0270")
		return true
	if rid == "zappmanns_studio":
		await _sag("W4_STUD_MAX_0695" if _zaehle("W4_DREHBUCH_STUDIO") > 1 else "W4_STUD_MAX_0690")
		return true
	return false


## Das Drehbuch zurück an den Erzähler: er verzeiht, Max behält es trotzdem nicht.
func gegenstand_erzaehler(_obj, iid) -> bool:
	if iid != "drehbuch":
		return false
	_erzaehler_heft_gleich()  # nicht abwarten: Er hebt es zu seinem Satz auf und hat es danach unter dem Arm
	_heft_hinlegen()
	await _sag("W4_VERH_ERZ_0240")
	await _abgeben("drehbuch")
	_erzaehler_heft(true)
	return true


## Archivband im Inventar: Pixel kommentiert einmal, was es wert ist.
func ansehen_inventar_archivband(obj, _x) -> bool:
	if Spiel.ist_pixel() or not obj is Object:
		return false
	await Spiel.ansehen(
		obj.bauplan().get("ansehen", []), "Gegenstand/" + obj.script_name, obj.zustand()
	)
	if _einmal("W4_ARCHIVBAND_TRUMPF"):
		await _sag("W4_ARCH_PIX_0100")
	return true


## Nashorn: beim ersten Mal das Gespräch, danach hat nur noch der Vogel einen Blick.
func benutzen_nashorn(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		return false
	if _einmal("W4_NASHORN_GEREDET"):
		await _szene(REDEN["nashorn"])
	else:
		await _sag("W4_VERH_MAX_0280")
	return true


## Hyäne ansehen: der Erzähler flüstert ihren Spitznamen (Antwort für die Bonusrunde, R9).
func ansehen_hyaene(obj, _x) -> bool:
	if Spiel.ist_pixel() or not obj is Object:
		return false
	await obj.ansehen()
	if _einmal("W4_POKERFACE"):
		await _sag("W4_SAV_ERZ_0460")
	return true


## Trödel-Experte: Pixel fragt nach seinem Wert, wenn er dabei ist.
func benutzen_troedel_experte(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		return false
	var zeilen := ["W4_GLUE_EXP_0500"]
	if not Zustand.ist("W4_PIXEL_IM_RAUSCHEN"):
		zeilen.append("W4_GLUE_PIX_0510")
	zeilen.append("W4_GLUE_EXP_0520")
	await _szene(zeilen)
	return true


## FBI-Agent: beim ersten Ansprechen die Begrüßung mit Detektor, nach R8 bleibt er einfach.
func benutzen_fbi_agent(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		return false
	if _g("R8"):
		await _sag("W4_HALL_AGE_0500")
		return true
	if _zaehle("W4_AGENT_GESPRAECHE") == 1:
		await _szene(["W4_HALL_AGE_0330", "W4_HALL_MAX_0340", "W4_HALL_AGE_0350"])
	elif _g("R7"):
		# Dialogweg ohne Brille: Hat Max Opas Nachrichten, holt er das Notizbuch beim zweiten Gespräch selbst raus
		return await gegenstand_fbi_agent(_obj, "notizbuch")
	return false


#endregion


func _hinweis_stufe_3() -> bool:
	for r in Zustand.alle_raetsel("welt-4"):
		if Hinweise.stufe(str(r.get("id", "")), "welt-4") >= 3:
			return true
	return false


func _abschluss() -> void:
	await Spiel.finale_beginnen()
#endregion
