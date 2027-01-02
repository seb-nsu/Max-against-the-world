extends RefCounted
## Regeln von Welt 3, Neo-Neustadt 2099 (raetsel/welt-3.md, skript/welt-3.md).
##
## Aufbau wie skripte/welt_2.gd: Die Basisklassen melden Ereignisse an ereignis(art, obj, item),
## die Behandler heißen nach Art und Objekt-ID (benutzen_automat(), gegenstand_hausmeister(),
## option_deckert_0090() …) und liefern true, wenn sie das Ereignis erledigt haben.
##
## Zwei Ebenen: Max' Geist ist in der Realität, der Simulation oder dem Labor (Wert W3_EBENE),
## sein Körper liegt dann in der Kapsel der Widerstandsbasis. Solange er nicht in der Realität
## ist, sind Max und Pixel getrennt: Der Figurenwechsel springt in den Raum der anderen Figur
## (W3_MAX_RAUM, W3_PIXEL_RAUM), und keiner steht neben dem anderen.
##
## Code-Sicht (ab Rätsel 5): Benutzen auf einem Tauschobjekt zeigt die Wörter des Raums; Max klickt
## ein Wort an einem Objekt an, dann eins an einem anderen, und die beiden tauschen (zweistufige
## Wahl, oberflaeche/code_sicht_wahl.gd). Tausche und Budget gelten nur, solange Max im Raum bleibt
## (_tausch, nie gespeichert); gespeichert wird nur, ob das Rätsel gelöst ist.

#region Konstanten ################################################################################
const SIMULATION := ["stadtstrasse", "kueche_orakel", "buero_50"]
const LABOR := ["testkammer_1", "testkammer_2", "testkammer_3", "kern"]

## Tausche je Raum: Text (UI), beteiligte Objekte (für die Etiketten der Code-Sicht), Zeilen,
## gelöst-Kennung (leer = Fehltausch), benötigt Gegenstand
const TAUSCHE := {
	"stadtstrasse":
	[
		{
			"text": "UI_W3_TAUSCH_TUER_SCHMIDT",
			"objekte": ["tuer", "schmidt"],
			"loesung": "R5",
			"zeilen":
			[
				"W3_TUER_NAR_0190",
				"W3_TUER_TUR_0200",
				"W3_TUER_TUR_0210",
				"W3_TUER_SCH_0220",
				"W3_TUER_MAX_0230"
			]
		},
		{
			"text": "UI_W3_TAUSCH_TUER_AUTO",
			"objekte": ["tuer", "auto"],
			"zeilen": ["W3_TUER_MAX_0250"]
		},
		{
			"text": "UI_W3_TAUSCH_TUER_HAUSSCHUHE",
			"objekte": ["tuer", "schmidt"],
			"zeilen": ["W3_TUER_MAX_0260", "W3_TUER_SCH_0270"]
		},
		{
			"text": "UI_W3_TAUSCH_SCHMIDT_BAUM",
			"objekte": ["schmidt", "baeume"],
			"zeilen": ["W3_TUER_MAX_0280"]
		},
	],
	"buero_50":
	[
		{
			"text": "UI_W3_TAUSCH_ORIGINAL_TASSE",
			"objekte": ["schmidt", "kaffeetasse"],
			"loesung": "R6a",
			"braucht": "kaffeetasse",
			"zeilen":
			["W3_TURM_NAR_0350", "W3_TURM_SCH_0360", "W3_TURM_KLO_0370", "W3_TURM_MAX_0380"]
		},
		{
			"text": "UI_W3_TAUSCH_ORIGINAL_KLON",
			"objekte": ["schmidt", "klon"],
			"zeilen": ["W3_TURM_MAX_0490", "W3_TURM_KLO_0500"]
		},
		{
			"text": "UI_W3_TAUSCH_HAUSSCHUHE_TASSE",
			"objekte": ["schmidt", "kaffeetasse"],
			"braucht": "kaffeetasse",
			"zeilen": ["W3_TURM_MAX_0510"]
		},
		{
			"text": "UI_W3_TAUSCH_ORIGINAL_PFLANZE",
			"objekte": ["schmidt", "topfpflanzen"],
			"zeilen": ["W3_TURM_MAX_0520"]
		},
	],
	"testkammer_1":
	[
		# R5-W3-07: Der Tausch macht Max nur schwer; gelöst ist R9b erst auf dem Schalter
		{
			"text": "UI_W3_TAUSCH_BERND_MAX",
			"objekte": ["bernd", "max"],
			"loesung": "max_schwer",
			"zeilen": ["W3_KAM1_NAR_0440", "W3_KAM1_MAX_0450"]
		},
		{
			"text": "UI_W3_TAUSCH_BERND_KUCHEN",
			"objekte": ["bernd", "pappkuchen"],
			"zeilen": ["W3_KAM1_MAX_0530"]
		},
		{
			"text": "UI_W3_TAUSCH_BERND_EHRLICH",
			"objekte": ["bernd", "pappkuchen"],
			"zeilen": ["W3_KAM1_MAX_0540"]
		},
		{
			"text": "UI_W3_TAUSCH_SCHALTER_MUEDE",
			"objekte": ["bodenschalter", "max"],
			"zeilen": ["W3_KAM1_MAX_0550"]
		},
	],
	"testkammer_2":
	[
		{
			"text": "UI_W3_TAUSCH_LASER_HUHN",
			"objekte": ["laser", "gummihuhn"],
			"loesung": "R9c",
			"braucht": "gummihuhn",
			"zeilen": ["W3_KAM2_NAR_0090", "W3_KAM2_MAX_0100", "W3_KAM2_MUT_0120"]
		},
		{
			"text": "UI_W3_TAUSCH_LASER_FARBE",
			"objekte": ["laser", "gummihuhn"],
			"braucht": "gummihuhn",
			"zeilen": ["W3_KAM2_MAX_0190"]
		},
		{
			"text": "UI_W3_TAUSCH_LASER_SOCKEL",
			"objekte": ["laser", "sockel"],
			"zeilen": ["W3_KAM2_MAX_0200"]
		},
		{
			"text": "UI_W3_TAUSCH_HUHN_KRITZELEI",
			"objekte": ["gummihuhn", "kritzelei"],
			"braucht": "gummihuhn",
			"zeilen": ["W3_KAM2_MAX_0210"]
		},
	],
	"testkammer_3":
	[
		{
			"text": "UI_W3_TAUSCH_TUER_LAUTSPRECHER",
			"objekte": ["tuer", "lautsprecher"],
			"loesung": "tuer",
			"zeilen":
			[
				"W3_KAM3_NAR_0100",
				"W3_KAM3_TUR_0110",
				"W3_KAM3_MAX_0120",
				"W3_KAM3_MUT_0130",
				"W3_KAM3_PIX_0140"
			]
		},
		{
			"text": "UI_W3_TAUSCH_BERND_HUHN",
			"objekte": ["bernd", "gummihuhn"],
			"loesung": "bernd",
			"braucht": "gummihuhn",
			"zeilen": ["W3_KAM3_NAR_0150", "W3_KAM3_MAX_0160"]
		},
		{
			"text": "UI_W3_TAUSCH_TUER_BERND",
			"objekte": ["tuer", "bernd"],
			"zeilen": ["W3_KAM3_MAX_0190", "W3_KAM3_PIX_0200"]
		},
		{
			"text": "UI_W3_TAUSCH_LAUTSPRECHER_HUHN",
			"objekte": ["lautsprecher", "gummihuhn"],
			"braucht": "gummihuhn",
			"zeilen": ["W3_KAM3_MAX_0210"]
		},
		{
			"text": "UI_W3_TAUSCH_LAUTSPRECHER_BERND",
			"objekte": ["lautsprecher", "bernd"],
			"zeilen": ["W3_KAM3_MAX_0220", "W3_KAM3_BER_0230"]
		},
		{
			"text": "UI_W3_TAUSCH_TUER_HUHN",
			"objekte": ["tuer", "gummihuhn"],
			"braucht": "gummihuhn",
			"zeilen": ["W3_KAM3_MAX_0240"]
		},
	],
	"kern":
	[
		{
			"text": "UI_W3_TAUSCH_ZELLE_KEKSE",
			"objekte": ["energiezelle", "omas_kekse"],
			"loesung": "kern",
			"braucht": "omas_kekse",
			"zeilen": ["W3_KERN_NAR_0440", "W3_KERN_MAX_0450", "W3_KERN_PIX_0460"]
		},
		{
			"text": "UI_W3_TAUSCH_ZELLE_MAX",
			"objekte": ["energiezelle", "max"],
			"zeilen": ["W3_KERN_MAX_0600"]
		},
	],
}
const BUDGET := {
	"stadtstrasse": 2,
	"buero_50": 2,
	"testkammer_1": 2,
	"testkammer_2": 2,
	"testkammer_3": 2,
	"kern": 1
}
const BUDGET_LEER := {
	"stadtstrasse": ["W3_TUER_MAX_0290"],
	"buero_50": ["W3_TURM_MAX_0530"],
	# Büro und Kammer 1 haben keinen offenen Ausgang: Die Zeilen nennen den Figurenwechsel (W3-R08-01)
	"testkammer_1": ["W3_KAM1_MUT_0570", "W3_KAM1_PIX_0575"],
	"testkammer_2": ["W3_KAM1_MUT_0570"],
	"testkammer_3": ["W3_KAM3_MAX_0250"],
	"kern": ["W3_KERN_MAX_0470"]
}
## Zurücksetzen beim Wiederbetreten nach Fehltauschen
const ZURUECK := {
	"stadtstrasse": "W3_TUER_MAX_0300",
	"buero_50": "W3_TURM_SCH_0540",
	"testkammer_1": "W3_KAM1_MUT_0560",
	"testkammer_2": "W3_KAM2_MUT_0220",
	"testkammer_3": "W3_KAM3_MUT_0260"
}
## Objekte, deren Benutzen die Code-Sicht öffnet (je Raum)
const TAUSCH_OBJEKTE := {
	"stadtstrasse": ["tuer", "schmidt"],
	"buero_50": ["klone", "schmidt", "klon"],
	"testkammer_1": ["bernd", "bodenschalter"],
	"testkammer_2": ["laser", "sockel"],
	"testkammer_3": ["tuer", "lautsprecher", "bernd"],  # Kern: benutzen_energiezelle()
}
## Rätsel, das den Raum löst (danach keine Code-Sicht mehr dort)
const RAUM_RAETSEL := {
	"stadtstrasse": "R5",
	"buero_50": "R6a",
	"testkammer_1": "R9b",
	"testkammer_2": "R9c",
	"testkammer_3": "R9d",
	"kern": "R11"
}

## Mensch-Test (R1b): je Frage logisch, menschlich (mit Beobachtung), Unsinn
const TEST := [
	{
		"frage": "W3_TEST_DEC_0100",
		"beobachtung": "W3_BEOBACHTUNG_SCHIRM",
		"antworten":
		[
			["W3_TEST_MAX_0110", "W3_TEST_DEC_0120"],
			["W3_TEST_MAX_0130", "W3_TEST_DEC_0140"],
			["W3_TEST_MAX_0150", "W3_TEST_DEC_0160"]
		]
	},
	{
		"frage": "W3_TEST_DEC_0170",
		"beobachtung": "W3_BEOBACHTUNG_MUSIKER",
		"antworten":
		[
			["W3_TEST_MAX_0180", "W3_TEST_DEC_0190"],
			["W3_TEST_MAX_0200", "W3_TEST_DEC_0210"],
			["W3_TEST_MAX_0220", "W3_TEST_DEC_0230"]
		]
	},
	{
		"frage": "W3_TEST_DEC_0240",
		"beobachtung": "W3_BEOBACHTUNG_SUPPE",
		"antworten":
		[
			["W3_TEST_MAX_0250", "W3_TEST_DEC_0260"],
			["W3_TEST_MAX_0270", "W3_TEST_DEC_0280"],
			["W3_TEST_MAX_0290", "W3_TEST_DEC_0300"]
		]
	},
]
## Stelle der menschlichen Antwort je Frage (oben, unten, Mitte)
const MENSCH_STELLE := [0, 2, 1]
## Beobachtungen (R1a): Figur → Schalter
const BEOBACHTUNG := {
	"frau_regenschirm": "W3_BEOBACHTUNG_SCHIRM",
	"strassenmusiker_w3": "W3_BEOBACHTUNG_MUSIKER",
	"weinender_mann": "W3_BEOBACHTUNG_SUPPE"
}

## Patch-Panel (R7b): Kabel → richtige Buchse und Zeile
const KABEL := {
	"kreis": ["rot", "W3_TERM_PIX_0220"],
	"dreieck": ["gruen", "W3_TERM_PIX_0230"],
	"quadrat": ["gelb", "W3_TERM_PIX_0240"]
}
const BUCHSEN := ["rot", "gruen", "gelb"]

## Pixel auf Figuren, deren Auslöser der Bauplan nicht zuordnet (gebeugte Namen)
const PIXEL_AUF := {"herr_vier": "W3_STR_PIX_1020", "weinender_mann": "W3_STR_PIX_1040"}

## Objekte, deren Regel benutzen_<id>() auch Pixel als Spielfigur behandelt (ist_pixel()). Ein Klick
## von Pixel (Art „pixel“) geht dorthin; liefert die Regel false, schnuppert Pixel wie sonst.
const PIXEL_BENUTZT := [
	"patch_panel",
	"kalles_tasse",
	"tisch_mit_kalles_tasse",
	"lueftungsschacht",
	"wassereimer",
	"fenster",
	"stromkasten",
	"max_kapsel",
	"automat",
	"pastillenautomat",
	"terminal"
]
## Rätselschritte, die Pixel als Spielfigur löst (ortsbezogene Hilfe-Pfote, W3-04)
const PIXEL_SCHRITTE := ["R7b", "R13"]

## Erste Szene beim Betreten
const ERSTES_BETRETEN := {
	"kueche_orakel":
	[
		"W3_KUCH_ORA_0010",
		"W3_KUCH_MAX_0020",
		"W3_KUCH_ORA_0030",
		"W3_KUCH_MAX_0040",
		"W3_KUCH_ORA_0050"
	],
	"testkammer_2": ["W3_KAM2_MUT_0010"],
	"testkammer_3": ["W3_KAM3_MUT_0010", "W3_KAM3_BER_0020", "W3_KAM3_PIX_0040"],
	"kern":
	[
		"W3_KERN_MUT_0010",
		"W3_KERN_MAX_0020",
		"W3_KERN_PIX_0030",
		"W3_KERN_MUT_0040",
		"W3_KERN_MAX_0050",
		"W3_KERN_MUT_0060"
	],
}

## Tauschzustand des aktuellen Raums (nie gespeichert): raum, budget, geloest[], fehl
var _tausch := {}
## Paradoxon (R10): Stufe 0–2 im laufenden Gespräch
var _paradox_stufe := 0
#endregion


#region Verteiler ##################################################################################
func ereignis(art: String, obj: Variant, item: Variant) -> bool:
	var oid := _id(obj)
	var iid = _id(item) if item is Object else item
	if art == "figur_wechseln":
		await _wechsel_getrennt()
		return true
	if art == "kombinieren":
		for m in ["kombi_%s_%s" % [oid, iid], "kombi_%s_%s" % [iid, oid]]:
			if has_method(m):
				return bool(await call(m))
		return false
	if art in ["nach_option", "nach_einstieg"]:
		var m := ("option_%s_%s" % [oid, iid]) if art == "nach_option" else "einstieg_" + oid
		return bool(await call(m)) if has_method(m) else false
	if art == "raum_betreten":
		await _raum_betreten(obj)
		return false
	# GD-W3-04: Pastille auf Max oder auf den Automaten heißt schlucken (wie zweimal anklicken)
	if (
		art == "gegenstand"
		and iid in ["rote_pastille", "blaue_pastille"]
		and oid in ["max", "automat"]
	):
		return bool(await call("benutzen_inventar_" + iid, obj, null))
	# Erste Worte und Zwischenbemerkungen, bevor das Gespräch (oder die Code-Sicht) beginnt
	if art == "benutzen" and not Spiel.ist_pixel() and obj is PopochiuCharacter:
		await _vor_gespraech(oid)
	# Code-Sicht: Benutzen auf einem Tauschobjekt
	if art == "benutzen" and not Spiel.ist_pixel() and oid in TAUSCH_OBJEKTE.get(_raum_id(), []):
		if await _code_sicht(oid):
			return true
	var name := "%s_%s" % [art, oid]
	if has_method(name):
		return bool(await call(name, obj, iid))
	# Pixel als Spielfigur klickt ein Objekt an: Die Basisklassen melden das als Art „pixel“, die
	# Regeln von Welt 3 stehen aber als benutzen_<id>() mit ist_pixel() (Review 20.11., W3-01).
	if art == "pixel" and Spiel.ist_pixel() and oid in PIXEL_BENUTZT:
		return bool(await call("benutzen_" + oid, obj, iid))
	if art == "pixel" and obj is PopochiuCharacter and PIXEL_AUF.has(oid):
		await _sag(PIXEL_AUF[oid])
		return true
	return false


## Prüffund 75: Im Büro im 50. Stock kommt Max allein nicht weiter (der Turm hat keinen Ausgang);
## dort darf der Spieler auch vor dem ersten Aufwachen zu Pixel wechseln. Die Szene „erstes
## Aufwachen“ holt das Spiel nach R7b ohnehin nach.
func _wechsel_aus_buero() -> bool:
	return str(Zustand.wert("W3_MAX_RAUM", "")) == "buero_50"


func wert(art: String, obj: Variant, item: Variant) -> Variant:
	match art:
		"zustand":
			return _zustand_gegenstand(_id(obj))
		"bedingung_text":
			return _bedingung_text(str(obj))
		"option_sichtbar":
			var m := "sichtbar_%s_%s" % [_id(obj), item]
			return call(m) if has_method(m) else null
		"antworten":
			var m := "antworten_%s_%s" % [_id(obj), item]
			return call(m) if has_method(m) else null
		"zustand_anwenden":
			_figuren_anwenden(obj)
			return true
		"partner_getrennt":
			# In die Kühlung passt nur Pixel (durch den Lüftungsschacht); Max wartet in der Basis
			return getrennt() or _raum_id() == "kuehlung"
		"wechsel_getrennt":
			return getrennt()
		"wechsel_moeglich":
			# R5-W3-19: Vor dem ersten Aufwachen weiß Max nichts von der Basis; kein Blick dorthin
			if getrennt():
				return Zustand.ist("W3_ERSTES_AUFWACHEN") or _wechsel_aus_buero()
			return null
		"wechsel_gesperrt":
			return (
				"W3_SIM_MAX_0065"
				if (
					getrennt()
					and not Zustand.ist("W3_ERSTES_AUFWACHEN")
					and not _wechsel_aus_buero()
				)
				else null
			)
		"pixel_ausgang":
			# Pixel geht sonst durch keine Tür; Schacht und Kühlung sind seine (W3-01)
			return _id(obj) == "ausgang_kuehlung" or _raum_id() == "kuehlung"
		"hinweis_rang":
			return _hinweis_rang(str(obj), str(item))
		"hinweis_vorher":
			return _hinweis_vorher(str(obj))
		"hinweis_wegweiser":
			return _hinweis_wegweiser()
		"zuruf_ok":
			return _zuruf_ok(obj)
	return null


## Zurufe, die nur in einem bestimmten Zustand passen (Review 21.11., M-10). Nur Bedingungen im
## Code, die Zeilen selbst bleiben unverändert. null: keine Einschränkung.
func _zuruf_ok(zr: Dictionary) -> Variant:
	var zeile := str(zr.get("zeile", ""))
	# R5-W3-02: In der Simulation redet Pixel erst, wenn er „auf der Leitung“ ist
	if (
		str(zr.get("sprecher", "")) == "PIX"
		and ebene() == "simulation"
		and not Zustand.ist("W3_PIXEL_AUF_LEITUNG")
	):
		return false
	match zeile:
		"W3_EING_PIX_0910":
			# R5-W3-09: „Er wischt im Kreis“ nur, solange der Hausmeister da ist
			return is_instance_valid(R.current) and R.current.has_character("Hausmeister")
		"W3_APO_PIX_0920":
			# GD-W3-06: „… auf die Pastillen starrst“ erst, wenn es die Pastillen gibt
			return _hat("rote_pastille") or _hat("blaue_pastille")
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


## Zeilen-IDs und eigene Schritte (Callables, etwa ein Effekt zwischen zwei Zeilen) als Szene
func _szene(zeilen: Array) -> void:
	var schritte := []
	for z in zeilen:
		schritte.append(z if z is Callable else Spiel.z(z.split("_")[2], z))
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


## Rätsel lösen, ohne dabei Schalter zu setzen, die eigene Bedingungen haben (W3_FREUND_0815 nur mit
## Olivenöl, Regeln erst aus der Nahansicht).
func _loese(id: String, ausnahmen: Array = []) -> void:
	var vorher := {}
	for s in ausnahmen:
		vorher[s] = Zustand.ist(s)
	Zustand.loese(id)
	for s in ausnahmen:
		Zustand.setze(s, vorher[s])


func ebene() -> String:
	return str(Zustand.wert("W3_EBENE", "realitaet"))


## Max ist nicht in der Realität: Max und Pixel stehen in verschiedenen Räumen.
func getrennt() -> bool:
	return ebene() != "realitaet"


func _zustand_gegenstand(id: String) -> Variant:
	var echt := ebene() == "realitaet"
	match id:
		"omas_kekse":
			if Zustand.ist("W3_KEKSE_WARM"):
				return "ofenwarm"
			# GD-W3-05: Hundekuchen erst, wenn Max einmal aufgewacht ist (vorher war er nie „drüben“)
			return "hundekuchen" if echt and Zustand.ist("W3_ERSTES_AUFWACHEN") else "kalt"
		"rezeptkarte":
			return "glueckskeks" if echt else "rezeptkarte"
		"schmidts_akte":
			return "ordner" if echt else "datei"
		"zugangskarte":
			return "plastikkarte" if echt else "code_schluessel"
		"energiezelle":
			return "vereist" if Zustand.ist("W3_ZELLE_KALT") or echt else "gluehend"
		"gummihuhn":
			return (
				"toedlich"
				if _tausch.get("raum", "") == "testkammer_2" and "R9c" in _tausch.get("geloest", [])
				else "harmlos"
			)
	return null


func _bedingung_text(text: String) -> Variant:
	match text:
		"Simulation":
			return ebene() == "simulation"
		"Realität":
			return ebene() == "realitaet"
		"Pixel auf der Leitung":
			return Zustand.ist("W3_PIXEL_AUF_LEITUNG")
		"vor dem Tausch":
			return not _raum_geloest()
		"nach dem Tausch":
			return _raum_geloest()
		"nach Hexenschuss":
			return Zustand.ist("W3_HEXENSCHUSS")
		"ohne Olivenöl in der Tasche":
			return not _hat("olivenoel")
		"mit Olivenöl":
			return _hat("olivenoel")
		"nur bei W3_FREUND_0815":
			return Zustand.ist("W3_FREUND_0815")
		"nach dem Portal":
			return Zustand.ist("W3_PORTAL_BENUTZT")
		"Max wach":
			return not getrennt()
		"Max schläft":
			return getrennt()
		"vor der Lösung", "vor der Szene":
			return not Zustand.geloest("R4") if _raum_id() == "kueche_orakel" else null
		"nach der Szene":
			return Zustand.geloest("R4")
		"Panzertür offen":
			return Zustand.ist("W3_PANZERTUER_OFFEN")
		"nach dem zweiten Tausch":
			return Zustand.geloest("R9d")
	return null


func _raum_geloest() -> bool:
	var r: String = RAUM_RAETSEL.get(_raum_id(), "")
	return not r.is_empty() and Zustand.geloest(r)


#endregion


#region Ebenen und Figurenwechsel ##################################################################
## Wechsel zwischen den getrennten Figuren: in den Raum der anderen Figur springen.
func _wechsel_getrennt() -> void:
	var rid := _raum_id()
	Klang.geraeusch("wechsel")
	I.active = null
	var ziel: String
	if C.player == C.Max:
		Zustand.setze_wert("W3_MAX_RAUM", rid)
		C.player = C.get_character("Pixel")  # C.Pixel fehlt, solange Pixel in diesem Lauf in keinem Raum stand
		ziel = str(Zustand.wert("W3_PIXEL_RAUM", "widerstandsbasis"))
	else:
		Zustand.setze_wert("W3_PIXEL_RAUM", rid)
		C.player = C.Max
		ziel = str(Zustand.wert("W3_MAX_RAUM", "stadtstrasse"))
	Spiel.figur_gewechselt.emit(C.player)
	Spiel.herkunft_raum = ""
	await R.goto_room(Bauplan.raum_script_name(ziel))


## Max legt sich in die Kapsel (oder schluckt die rote Pastille) und erscheint im Zielraum.
func _einschlafen(ziel: String) -> void:
	var rid := _raum_id()
	if rid == "widerstandsbasis" and C.player == C.Max:
		await _kapsel_einsteigen()
	Zustand.setze_wert("W3_EBENE", "labor" if ziel in LABOR else "simulation")
	Zustand.setze_wert(
		"W3_PIXEL_RAUM",
		rid if rid in ["widerstandsbasis", "laboreingang", "kuehlung"] else "widerstandsbasis"
	)
	Zustand.setze_wert("W3_MAX_RAUM", ziel)
	if ziel in SIMULATION:
		# Errungenschaft Déjà-vu (05-spielsysteme.md): jedes Betreten der Simulation zählt
		Zustand.setze_wert(
			"W3_SIMULATION_BESUCHE", int(Zustand.wert("W3_SIMULATION_BESUCHE", 0)) + 1
		)
	C.player = C.Max
	Zustand.setze("W3_WECKER_KLINGELT", false)  # jeder Traum beginnt um 5:59
	_wecker_bis = 0
	Spiel.herkunft_raum = "Zelle" if ziel in SIMULATION else "Kapsel"
	await R.goto_room(Bauplan.raum_script_name(ziel))


## Max wacht in seiner Kapsel in der Widerstandsbasis auf.
func _aufwachen() -> void:
	Zustand.setze_wert("W3_EBENE", "realitaet")
	Zustand.setze("W3_NACHT", false)  # Pixel hat den Strom längst wieder an
	Zustand.setze_wert("W3_MAX_RAUM", "widerstandsbasis")
	I.active = null
	C.player = C.Max
	Spiel.figur_gewechselt.emit(C.player)
	Spiel.herkunft_raum = "Kapsel"
	# Max steigt in der Basis aus seiner Kapsel, sobald der Raum steht (W3-10); bis dahin liegt er unsichtbar darin
	if (
		not CQFigur.gesten_aus()
		and is_instance_valid(C.Max)
		and C.Max.hat_animation("kapsel_aussteigen")
	):
		_aus_der_kapsel = true
		C.Max.modulate.a = 0.0
	await Spiel.raum_wechseln_und_warten(Bauplan.raum_script_name("widerstandsbasis"))
	if _aus_der_kapsel:
		# Als Szene: Sonst ließ das Spiel mitten im Aussteigen speichern, und nach dem Laden stand Max
		# an der Liegestelle in der Kapsel statt davor (Klick-Durchspieltest AP-24, Ladeprobe w3_25)
		Spiel.in_szene += 1
		await _kapsel_aussteigen()
		Spiel.in_szene -= 1


## Klingelnder Radiowecker oder Omas Eieruhr: zurück in die Realität. Die Werte W3_LETZTE_ZELLE und
## W3_ZELLE_BENUTZT heißen noch nach der Fassung mit Telefonzellen (Spielstände bleiben gültig).
func _wecker_aufstehen(wecker: String, zeile: String) -> void:
	Zustand.setze_wert("W3_LETZTE_ZELLE", wecker)
	await _sag(zeile)
	await _aufwachen()


func _raum_betreten(raum: CQRaum) -> void:
	var rid := raum.raum_id()
	# Tauschzustand gilt nur im Raum
	var vorher: Dictionary = _tausch
	_tausch = {"raum": rid, "budget": BUDGET.get(rid, 0), "geloest": [], "fehl": false}
	if rid in TAUSCHE and vorher.get("raum", "") != rid:
		_tausch["zurueck"] = rid in _liste("W3_FEHLTAUSCHE") and not _raum_geloest()
	# Kammer 1: Wer hinausgeht, ist danach wieder leicht (R5-W3-07)
	if rid == "testkammer_1" and not Zustand.geloest("R9b"):
		Zustand.setze("W3_MAX_SCHWER", false)
	# Kammer 3 mit Hermes' Sandale: ein Tausch mehr
	if rid == "testkammer_3" and (_hat("sandale") or _hat("sandalen")):
		_tausch["budget"] = 3
	if C.player == C.Max and getrennt():
		Zustand.setze_wert("W3_MAX_RAUM", rid)
	elif C.player.script_name == "Pixel" and getrennt():
		Zustand.setze_wert("W3_PIXEL_RAUM", rid)


func _figuren_anwenden(raum: CQRaum) -> void:
	var rid := raum.raum_id()
	if rid == "testkammer_2":
		_laser_flaeche(raum)
	if Zustand.geloest("R9d"):  # ältere Spielstände: Tür offen, Huhn am Boden (R5-AN-71)
		for sch in ["W3_KAM3_TUER", "W3_KAM3_HUHN"]:
			if not Zustand.ist(sch):
				Zustand.setze(sch)
	var plan := {
		"Morphaeus":
		(
			rid in ["unterstadt_strasse", "apothekengasse"]
			and Zustand.geloest("R2")
			and not Zustand.geloest("R3b")
		),
		"Hausmeister": rid == "laboreingang" and not Zustand.geloest("R8"),
		"Klon": rid == "buero_50" and not Zustand.geloest("R6b"),
		"Bernd":
		(
			(rid == "testkammer_1" and not Zustand.geloest("R9b"))
			or (
				rid == "testkammer_3"
				and not Zustand.geloest("R9d")
				and not Zustand.ist("W3_KAM3_HUHN")
			)
		),  # nach dem Huhn-Tausch davongeschwebt (R5-AN-71)
		"Kalle": rid == "widerstandsbasis",
		"Mutti": rid == "kern",  # in den Testkammern nur Stimme aus dem Lautsprecher
		"Opa": _hologramm_laeuft,  # nur als Hologramm (R13) und als Stimme durch das Portal
		"PortalgeraetStimme": false,  # nur Stimme
	}
	for sn in plan:
		var pos := Vector2.INF
		if plan[sn] and not raum.has_character(sn) and raum.has_marker(sn):
			pos = raum.get_marker_position(sn)
		Spiel.figur_hier(sn, plan[sn], pos)
	# Zustand, den eine Geste herbeigeführt hat, bleibt (Review 20.11., W3-R12-01, W3-R08-03)
	_variante("Mutti", "mutti_aus" if Zustand.geloest("R10") else "")
	_variante("Schmidt", "schmidt_ohne_brille" if Zustand.geloest("R6b") else "")
	_variante("Opa", "opa_hologramm" if _hologramm_laeuft else "")
	if rid == "buero_50":
		# Sonnenbrille und Akte trägt Schmidt; Max bekommt sie erst in Rätsel 6 (W3-R08-03)
		for p in raum.get_props():
			if p.has_method("objekt_id") and p.objekt_id() in ["sonnenbrille", "schmidts_akte"]:
				p.visible = false
	if is_instance_valid(C.Max) and not (_aus_der_kapsel and rid == "widerstandsbasis"):
		# Max ist nur unsichtbar, solange er in der Kapsel liegt (_aufwachen) oder sich gerade hineinlegt
		_aus_der_kapsel = false
		C.Max.modulate.a = 1.0
	_max_gang()
	if rid == "stadtstrasse":
		_wecker_anzeigen()
		_katze_schleife()


## Der Radiowecker zeigt 5:59 und klingelt erst eine halbe Minute nach dem Einschlafen (W3-B50,
## W3-B51). Davor gilt die Klickfläche „Radiowecker“, danach „klingelnder Radiowecker“.
const WECKER_SEKUNDEN := 30.0
var _wecker_wartet := false
## Wann der Wecker in diesem Traum klingelt (Ticks, 0 = noch nicht gestellt). Einmal je Traum gestellt,
## nicht bei jedem Betreten (Review 20.11., W3-R06-04).
var _wecker_bis := 0


func _wecker_anzeigen() -> void:
	var raum = R.current
	if not is_instance_valid(raum) or _raum_id() != "stadtstrasse":
		return
	var klingelt := Zustand.ist("W3_WECKER_KLINGELT")
	for h in raum.get_hotspots():
		if h.script_name == "Radiowecker":
			h.visible = not klingelt
		elif h.script_name == "KlingelnderRadiowecker":
			h.visible = klingelt


func _wecker_warten() -> void:
	if _wecker_wartet or Spiel.testmodus or Zustand.ist("W3_WECKER_KLINGELT"):
		return
	_wecker_wartet = true
	if _wecker_bis == 0:
		_wecker_bis = Time.get_ticks_msec() + int(WECKER_SEKUNDEN * 1000)
	while Time.get_ticks_msec() < _wecker_bis and _raum_id() == "stadtstrasse":
		await Spiel.get_tree().create_timer(0.5).timeout
	_wecker_wartet = false
	if _raum_id() != "stadtstrasse" or Zustand.ist("W3_WECKER_KLINGELT"):
		return
	Zustand.setze("W3_WECKER_KLINGELT")
	Klang.geraeusch("radiowecker")
	_wecker_anzeigen()


## Die schwarze Katze der Simulation läuft immer gleich über die Bordsteinkante, von rechts nach
## links, alle 20 Sekunden (Déjà-vu, W3_SIM_MAX_0040; Platzierung W3-R06_platzierung.json)
const KATZE_WEG := [1300.0, -60.0, 306.0]  # von x, nach x, Fußlinie
const KATZE_TEMPO := 45.0  # px/s, gemütlich
var _katze_laeuft := false


func _katze_schleife() -> void:
	if _katze_laeuft or Spiel.testmodus:
		return
	_katze_laeuft = true
	while _raum_id() == "stadtstrasse":
		var k: PopochiuCharacter = C.get_runtime_character("SchwarzeKatze")
		if not is_instance_valid(k) or not k.is_inside_tree():
			break
		Spiel.hinstellen(k, Vector2(KATZE_WEG[0], KATZE_WEG[2]))
		k.update_scale()
		k.face_left()
		k.play_animation("walk")
		# Beine im Takt des Wegs wie bei laufen_zu (Animationsprüfung 10.12.2026: vorher rutschten die
		# Pfoten, weil das Tempo am Beinfaktor vorbei lief)
		if k is CQFigur:
			(k as CQFigur)._gang_tempo((k as CQFigur)._bein_faktor("walk", KATZE_TEMPO))
		var tw := k.create_tween()
		tw.tween_property(
			k, "position:x", KATZE_WEG[1], (KATZE_WEG[0] - KATZE_WEG[1]) / KATZE_TEMPO
		)
		await tw.finished
		if not is_instance_valid(k):
			break
		k.sync_buffered_position()  # AP-04: sonst springt die Katze beim nächsten Bild an den Start zurück
		k._play_idle()
		await Spiel.get_tree().create_timer(20.0).timeout
	_katze_laeuft = false


## Nach dem Hexenschuss hinkt Max bis zum Ende der Welt (Hand am Rücken, W3-B47), mit eigenem Tempo: Der Körper
## läuft 75 statt 150 px/s (W3-R08-04). Der Gang passt genau dazu (16 Bilder zu 50 ms, schritt_px 60, Paket P21).
const HINKEN_TEMPO := 75.0


func _max_gang(hinkt := true) -> void:
	if not is_instance_valid(C.Max) or not C.Max.has_method("hat_animation"):
		return
	if not C.Max.has_meta("tempo_normal"):
		C.Max.set_meta("tempo_normal", C.Max.walk_speed)
	var gang := "walk"
	var tempo: float = C.Max.get_meta("tempo_normal")
	if hinkt and Zustand.ist("W3_HEXENSCHUSS") and C.Max.hat_animation("hexenschuss_gehen"):
		gang = "hexenschuss_gehen"
		tempo = HINKEN_TEMPO
	C.Max.walk_animation = gang
	C.Max.walk_speed = tempo


#endregion


#region Ankunft und Räume ##########################################################################
func nach_uebergang_unterstadt_strasse(_raum, _x) -> bool:
	if _telefon_wartet():
		_telefonzelle_klingelt()  # läuft nebenher, Max ist frei
		return true
	if _einmal("W3_ANKUNFT"):
		Zustand.setze("W3_WECHSEL_FREI")
		_in_der_pfuetze()
		await _szene(
			[
				"W3_ANK_NAR_0010",
				"W3_ANK_MAX_0020",
				"W3_ANK_PIX_0030",
				_aus_der_pfuetze,
				"W3_ANK_MAX_0040",
				"W3_ANK_PIX_0050",
				"W3_ANK_MAX_0060",
				"W3_ANK_PIX_0070",
				"W3_ANK_MAX_0080",
				"W3_ANK_PIX_0090",
				"W3_ANK_MAX_0100",
				"W3_ANK_PIX_0110"
			]
		)
		await _aus_der_pfuetze()  # falls übersprungen
		return true
	return false


## Ankunft (W3-F21): Max sitzt nass in der Pfütze, Pixel auf seinem Kopf (im Bild gemalt, die Figur Pixel ist
## so lange unsichtbar). Vor W3_ANK_MAX_0040 („steht auf, Pixel springt herunter“) springt Pixel ab.
var _in_pfuetze := false


func _in_der_pfuetze() -> void:
	var p = C.get_character("Pixel")
	if (
		CQFigur.gesten_aus()
		or not (C.Max is CQFigur and C.Max.hat_animation("pfuetze"))
		or not p is CQFigur
	):
		return
	p.visible = false
	# unsichtbar auf Max' Kopf, damit Pixels Zeile W3_ANK_PIX_0030 („vom Kopf aus“) dort steht
	Spiel.hinstellen(p, C.Max.position + Vector2(-8, -100) * C.Max.scale.y)
	C.Max.geste("pfuetze", false, CQFigur.GESTE_HALTEN)
	_in_pfuetze = true


func _aus_der_pfuetze() -> void:
	if not _in_pfuetze:
		return
	_in_pfuetze = false
	var p = C.get_character("Pixel")
	if not E.cutscene_skipped and C.Max.hat_animation("pfuetze_sprung"):
		C.Max.geste("pfuetze_sprung", false, CQFigur.GESTE_HALTEN)
		await Spiel.get_tree().create_timer(0.45).timeout
	C.Max.geste_ende()
	if is_instance_valid(p):
		var seite := -1.0 if C.Max.get_node("Sprite2D").flip_h else 1.0
		Spiel.hinstellen(p, C.Max.position + Vector2(seite * 48.0, 0))
		p.visible = true
		if not E.cutscene_skipped and p is CQFigur and p.hat_animation("springen"):
			await p.geste("springen")


func nach_uebergang_stadtstrasse(_raum, _x) -> bool:
	if _einmal("W3_SIM_GESEHEN"):
		await _szene(
			[
				"W3_SIM_NAR_0010",
				"W3_SIM_MAX_0020",
				"W3_SIM_MAX_0030",
				"W3_SIM_MAX_0040",
				"W3_SIM_MAX_0050",
				"W3_SIM_MAX_0060"
			]
		)
	if int(Zustand.wert("W3_SIMULATION_BESUCHE", 0)) >= 3 and _einmal("W3_DEJA_VU"):
		await _sag("W3_SIM_PIX_0250")
	await _zurueckgesetzt()
	_wecker_warten()
	return true


## Spielstand auf der Stadtstraße geladen: Der Wecker läuft neu an, sonst bliebe er für immer auf 5:59
## (ChatGPT-Prüfung 19.12., 6.A). Die halbe Minute zählt ab dem Laden.
func nach_laden_stadtstrasse(_raum, _x) -> bool:
	if not _wecker_wartet:
		_wecker_bis = 0
	_wecker_warten()
	return false


func nach_uebergang_kueche_orakel(_raum, _x) -> bool:
	return await _erstes_betreten("kueche_orakel")


func nach_uebergang_buero_50(_raum, _x) -> bool:
	if _einmal("W3_TURM_GESEHEN"):
		if not CQFigur.gesten_aus():
			Spiel.figur_hier("Klon", false)  # kommt erst aus dem Kopierer (W3-B10)
		await _szene(
			[
				"W3_TURM_SCH_0010",
				"W3_TURM_MAX_0020",
				"W3_TURM_SCH_0030",
				_kopie_steigt_aus,
				"W3_TURM_SCH_0040",
				"W3_TURM_KLO_0050",
				"W3_TURM_MAX_0060",
				"W3_TURM_KLO_0070",
				_klon_wirft,
				_zeitlupe_beugen,
				"W3_TURM_NAR_0080",
				"W3_TURM_MAX_0090",
				_zeitlupe_aufrichten,
				"W3_TURM_MAX_0100"
			]
		)
		Zustand.setze("W3_HEXENSCHUSS")
		await _szene([_klon_hausschuh, "W3_TURM_SCH_0110", "W3_TURM_KLO_0120", "W3_TURM_MAX_0130"])
	await _zurueckgesetzt()
	return true


func nach_uebergang_widerstandsbasis(_raum, _x) -> bool:
	if Spiel.ist_pixel() or getrennt():
		return true
	if _einmal("W3_ERSTES_AUFWACHEN"):
		await _szene(
			[
				"W3_BAS_NAR_0010",
				"W3_BAS_PIX_0020",
				"W3_BAS_MAX_0030",
				"W3_BAS_KAL_0040",
				"W3_BAS_PIX_0050",
				"W3_BAS_MAX_0060",
				"W3_BAS_NAR_0070",
				"W3_BAS_PIX_0080",
				"W3_BAS_PIX_0090",
				"W3_BAS_MAX_0100",
				"W3_BAS_KAL_0110",
				"W3_BAS_KAL_0120",
				"W3_BAS_MAX_0130",
				"W3_BAS_PIX_0140",
				"W3_BAS_KAL_0150",
				"W3_BAS_KAL_0160"
			]
		)
		Zustand.setze("W3_PIXEL_AUF_LEITUNG")
		await _szene(["W3_BAS_PIX_0170", "W3_BAS_REB_0180", "W3_BAS_MAX_0190"])
	return true


func nach_uebergang_testkammer_1(_raum, _x) -> bool:
	if _einmal("W3_LABOR_GESEHEN"):
		await _szene(
			[
				"W3_KAM1_NAR_0010",
				"W3_KAM1_MUT_0020",
				"W3_KAM1_MAX_0030",
				"W3_KAM1_PIX_0040",
				"W3_KAM1_MUT_0050",
				"W3_KAM1_MUT_0060"
			]
		)
	await _zurueckgesetzt()
	return true


func nach_uebergang_testkammer_2(_raum, _x) -> bool:
	await _erstes_betreten("testkammer_2")
	await _zurueckgesetzt()
	return true


func nach_uebergang_testkammer_3(_raum, _x) -> bool:
	await _erstes_betreten("testkammer_3")
	if _tausch.get("budget", 0) == 3 and not Zustand.geloest("R9d"):
		await _szene(["W3_KAM3_MAX_0270", "W3_KAM3_PIX_0280"])
	await _zurueckgesetzt()
	return true


func nach_uebergang_kern(_raum, _x) -> bool:
	await _erstes_betreten("kern")
	await _loesung_b()
	return true


## Lösung B: Pixel hat das Fenster über der Kapsel geöffnet, es schneit auf Max' Körper. Greift beim
## Betreten des Kerns und direkt nach dem Paradoxon, wenn das Fenster schon offen war (W3-R03-06).
func _loesung_b() -> void:
	if (
		Zustand.ist("W3_SCHNEE")
		and Zustand.geloest("R10")
		and not Zustand.ist("W3_ZELLE_KALT")
		and _raum_id() == "kern"
	):
		Zustand.setze("W3_ZELLE_KALT")
		Zustand.setze("W3_ZELLE_SCHNEE")  # für Pixels Schlusszeile („ich habe das Fenster“)
		await _szene(["W3_KERN_NAR_0480", "W3_KERN_MAX_0490"])


func _erstes_betreten(rid: String) -> bool:
	if not ERSTES_BETRETEN.has(rid) or not _einmal("W3_ERST_" + rid.to_upper()):
		return false
	await _szene(ERSTES_BETRETEN[rid])
	return true


## Wiederbetreten nach Fehltauschen: alles zurückgesetzt.
func _zurueckgesetzt() -> void:
	if _tausch.get("zurueck", false) and ZURUECK.has(_raum_id()):
		Zustand.setze_wert(
			"W3_FEHLTAUSCHE", _liste("W3_FEHLTAUSCHE").filter(func(r): return r != _raum_id())
		)
		await _sag(ZURUECK[_raum_id()])


## Büroturm: hinaus nur über Rätsel 7 (Einbahn).
func ausgang_ausgang_stadtstrasse(_obj, _x) -> bool:
	if _raum_id() == "buero_50":
		await _sag("W3_TURM_MAX_0570" if Zustand.geloest("R6b") else "W3_TURM_MAX_0250")
		return true
	return false


## Apothekengasse erst nach dem Mensch-Test
func ausgang_ausgang_apothekengasse(_obj, _x) -> bool:
	if _raum_id() == "unterstadt_strasse" and not Zustand.geloest("R1b"):
		await _sag("W3_STR_DEC_0290")
		return true
	return false


## Die Kühlung erreicht nur Pixel, durch den Lüftungsschacht.
func ausgang_ausgang_kuehlung(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		if _einmal("W3_SCHACHT"):
			await _szene(["W3_BAS_PIX_0630", "W3_BAS_PIX_0640"])
		return false
	await _sag("W3_BAS_MAX_0620")
	return true


func benutzen_lueftungsschacht(_obj, _x) -> bool:
	if not Spiel.ist_pixel():
		return false
	if _einmal("W3_SCHACHT"):
		await _szene(["W3_BAS_PIX_0630", "W3_BAS_PIX_0640"])
	await Spiel.raum_wechseln("kuehlung")
	return true


#endregion


#region Rätsel 1: Der Mensch-Test ##################################################################
func ansehen_frau_regenschirm(_obj, _x) -> bool:
	_beobachtung("frau_regenschirm")
	return false


func ansehen_strassenmusiker_w3(_obj, _x) -> bool:
	_beobachtung("strassenmusiker_w3")
	return false


func ansehen_weinender_mann(_obj, _x) -> bool:
	_beobachtung("weinender_mann")
	return false


func _beobachtung(fig: String) -> void:
	if _einmal(BEOBACHTUNG[fig]):
		Klang.geraeusch("notiz")
	if BEOBACHTUNG.values().all(func(s): return Zustand.ist(s)) and not Zustand.geloest("R1a"):
		Zustand.loese("R1a")


func option_deckert_0090() -> bool:
	if Zustand.geloest("R1b"):
		return false
	var frage := 0
	while frage < TEST.size():
		var f: Dictionary = TEST[frage]
		await _sag(f.frage)
		var wahl: Array = [f.antworten[0], f.antworten[2]]
		if Zustand.ist(f.beobachtung):
			# je Frage eine andere Stelle, damit das Muster die Antwort nicht verrät (ChatGPT 19.12., 6.B)
			wahl.insert(MENSCH_STELLE[frage], f.antworten[1])
		var w := await Spiel.auswahl(wahl.map(func(a): return a[0]))
		if w < 0:
			return true
		await _szene(wahl[w])
		if wahl[w] == f.antworten[1]:
			frage += 1
		else:
			return true  # falsche Antwort: der Test beginnt beim nächsten Mal ohne Strafe neu
	await _szene(
		[
			"W3_TEST_DEC_0310",
			"W3_TEST_MAX_0320",
			"W3_TEST_DEC_0330",
			"W3_TEST_PIX_0340",
			"W3_TEST_MAX_0350",
			"W3_TEST_PIX_0360"
		]
	)
	Zustand.loese("R1b")
	return true


## Der Test bleibt nach dem Durchfallen wählbar („(bleibt)“ im Skript), bis er bestanden ist
## (Review 20.11., W3-R01-01).
func sichtbar_deckert_0090() -> Variant:
	return not Zustand.geloest("R1b")


#endregion


#region Rätsel 2: Die Nudelbude ####################################################################
func option_herr_vier_0090() -> bool:
	if Zustand.geloest("R2"):
		return false
	await _szene(
		[
			_morphaeus_im_schatten,
			"W3_NUD_MOR_0210",
			"W3_NUD_MAX_0220",
			"W3_NUD_MOR_0230",
			"W3_NUD_PIX_0240"
		]
	)
	await bestellen()
	if not Zustand.geloest("R2"):
		_morphaeus_weg()  # Bestellung abgebrochen: er wartet wieder im Schatten
	return true


func bestellen() -> void:
	await _sag("W3_NUD_VIE_0250")
	var optionen := ["W3_NUD_MAX_0260", "W3_NUD_MAX_0280", "W3_NUD_MAX_0300", "W3_NUD_MAX_0320"]
	var antwort := {
		"W3_NUD_MAX_0260": "W3_NUD_VIE_0270",
		"W3_NUD_MAX_0280": "W3_NUD_VIE_0290",
		"W3_NUD_MAX_0320": "W3_NUD_VIE_0330"
	}
	while true:
		var w := await Spiel.auswahl(optionen)
		if w < 0:
			return
		var o: String = optionen[w]
		await _sag(o)
		if o != "W3_NUD_MAX_0300":
			await _sag(antwort[o])
			continue
		break
	await _szene(
		[
			"W3_NUD_VIE_0310",
			"W3_NUD_PIX_0340",
			_morphaeus_tritt_vor,
			"W3_NUD_MOR_0350",
			"W3_NUD_MAX_0360",
			"W3_NUD_MOR_0370",
			_schale_kommt,
			"W3_NUD_VIE_0380",
			"W3_NUD_PIX_0390"
		]
	)
	Zustand.loese("R2")
	_figuren_anwenden(R.current)


## Die Schale aus „schale_hinstellen“ bleibt auf dem Tresen stehen, wenn Herr Vier sie loslässt (sie war mit dem
## nächsten Bild wieder weg, Sebastian 25.12.2026). Sie steht dort, bis der Raum wechselt.
func _schale_kommt() -> void:
	var vier := C.get_character("HerrVier") as CQFigur
	if CQFigur.gesten_aus() or not is_instance_valid(vier) or not vier.is_inside_tree():
		return
	var props: Node = R.current.get_node("Props")
	if props.has_node("Schale"):
		props.get_node("Schale").free()
	var sp := vier.get_node("Sprite2D") as Sprite2D
	var schale := Sprite2D.new()
	schale.name = "Schale"
	schale.texture = load("res://grafik/props/w3_schale.png")
	schale.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	schale.scale = vier.scale.abs()
	schale.modulate = R.current.aktuelles_licht()
	schale.position = Vector2(roundf(vier.position.x + 38.0 * schale.scale.x), 300.0)  # vor dem Tresen (299)
	schale.offset = Vector2(0, (218.0 - 300.0) / schale.scale.y - 9.0)
	schale.visible = false
	props.add_child(schale)
	var losgelassen := vier.sheet_bild("schale_hinstellen", 10)
	sp.frame_changed.connect(
		func():
			if is_instance_valid(schale) and sp.frame == losgelassen:
				schale.visible = true
	)


## Max isst aus dieser Schale: Solange er sie in der Hand hat, ist der Tresen leer (30.12.2026: vorher zwei Schalen).
func _schale_zu_max() -> void:
	var m := C.Max as CQFigur
	var schale := R.current.get_node_or_null("Props/Schale") as Sprite2D
	if CQFigur.gesten_aus() or m == null or schale == null:
		return
	var sp := m.get_node("Sprite2D") as Sprite2D
	var ab := m.sheet_bild("nudeln", 2)
	var bis := m.sheet_bild("nudeln", 15)
	sp.frame_changed.connect(
		func():
			if is_instance_valid(schale):
				schale.visible = sp.frame < ab or sp.frame > bis
	)


## „Und das hier.“: Zieht Herr Vier die Hand zurück, rutscht die weiße Karte über den Tresen bis vor Max und
## bleibt dort liegen, bis er sie nimmt (30.12.2026: vorher war sie nach drei Sekunden weg).
func _karte_kommt() -> void:
	var vier := C.get_character("HerrVier") as CQFigur
	if CQFigur.gesten_aus() or not is_instance_valid(vier) or not vier.is_inside_tree():
		return
	var gross := absf(vier.scale.x)
	var hand := vier.position + Vector2(28.0, -107.0) * gross
	var karte := Sprite2D.new()
	karte.name = "Karte"
	karte.texture = load("res://grafik/props/w3_karte.png")
	karte.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	karte.scale = vier.scale.abs()
	karte.modulate = R.current.aktuelles_licht()
	karte.position = Vector2(hand.x, 300.5)  # vor dem Tresen (299) und der Schale (300)
	karte.offset = Vector2(0, (hand.y - 300.5) / gross)
	karte.visible = false
	R.current.get_node("Props").add_child(karte)
	var sp := vier.get_node("Sprite2D") as Sprite2D
	var gezeigt := vier.sheet_bild("karte_reichen", 2)
	var zurueck := vier.sheet_bild("karte_reichen", 1)
	var vorher := [-1]
	sp.frame_changed.connect(
		func():
			if is_instance_valid(karte) and vorher[0] == gezeigt and sp.frame == zurueck:
				karte.visible = true
				var weg := karte.create_tween().set_parallel().set_ease(Tween.EASE_OUT)
				weg.set_trans(Tween.TRANS_QUAD)
				weg.tween_property(karte, "position:x", 268.0, 0.4)
				weg.tween_property(karte, "offset:y", (221.0 - 300.5) / gross, 0.4)
			vorher[0] = sp.frame
	)


## Max greift nach der Karte; sie verschwindet vom Tresen, sobald er sie in den Händen hat.
func _karte_zu_max() -> void:
	var m := C.Max as CQFigur
	var karte := R.current.get_node_or_null("Props/Karte") as Sprite2D
	if karte == null:
		return
	if m != null and karte.visible and not CQFigur.gesten_aus():
		m.schauen_zu(karte.position.x)
		var sp := m.get_node("Sprite2D") as Sprite2D
		var genommen := m.sheet_bild("benutzen", 5)  # Bild 5: die Hand schließt sich
		var weg := func():
			if is_instance_valid(karte) and sp.frame == genommen:
				karte.visible = false
		sp.frame_changed.connect(weg)
		await m.geste("benutzen")
		sp.frame_changed.disconnect(weg)
	if is_instance_valid(karte):
		karte.queue_free()


## Bestellen geht auch ohne den Umweg über das Gespräch, sobald Morphäus' Hinweis da ist.
func sichtbar_herr_vier_0090() -> Variant:
	return not Zustand.geloest("R2")


## Morphäus beschreibt das Symptom (R3a)
func option_morphaeus_0600() -> bool:
	if _einmal("W3_WENIGER_LOGISCH"):
		await _sag("W3_NUD_MAX_0620")
	return false


## Kalle erzählt von der verlorenen Morse-Tabelle (0410): ab jetzt darf die Pfote sie nennen (R5-W3-10)
func option_kalle_0400() -> bool:
	Zustand.setze("W3_TABELLE_BEKANNT")
	return false


func option_morphaeus_0480() -> bool:
	Zustand.setze("W3_SYMPTOM_BEKANNT")
	return false


func sichtbar_morphaeus_0480() -> Variant:
	return _option_gewaehlt("Morphaeus", "0450")


## GD-W3-02: Nach dem Mensch-Test (R1b) geht Max nicht mehr „zum Detektiv“, sondern in die Gasse.
func sichtbar_morphaeus_0600() -> Variant:
	return not Zustand.geloest("R1b")


func sichtbar_morphaeus_0624() -> Variant:
	return Zustand.geloest("R1b")


func sichtbar_morphaeus_0550() -> Variant:
	return _option_gewaehlt("Morphaeus", "0450")


func _option_gewaehlt(dialog_sn: String, id: String) -> bool:
	var d: PopochiuDialog = D.get_instance(dialog_sn)
	if not is_instance_valid(d):
		return false
	var o := d.get_option(id)
	return is_instance_valid(o) and o.used


#endregion


#region Rätsel 3: Der Pastillenautomat #############################################################
func benutzen_automat(_obj, _x) -> bool:
	return await _automat()


func benutzen_pastillenautomat(_obj, _x) -> bool:
	return await _automat()


func _automat() -> bool:
	if Spiel.ist_pixel():
		# Pixel läuft auf eigene Faust einmal vorbei: zählt nicht, Max sieht den Unterschied
		if (
			Zustand.ist("W3_SYMPTOM_BEKANNT")
			and not Zustand.ist("W3_PIXEL_DOPPELT")
			and not Zustand.geloest("R3a")
		):
			await _szene([_pixel_vorbei.bind(false), "W3_APO_PIX_0180", _pixel_zurueck])
			Zustand.setze("W3_PIXEL_EINMAL")
			return true
		return false
	if (
		Zustand.ist("W3_PIXEL_EINMAL")
		and not Zustand.ist("W3_PIXEL_DOPPELT")
		and _einmal("W3_PIXEL_NICHT_GLEICH")
	):
		await _sag("W3_APO_MAX_0220")
		return true
	if not Zustand.geloest("R1b"):
		await _sag("W3_APO_AUT_0030")
		return true
	if Zustand.geloest("R3a"):
		await _pastillen_hinweis()
		return true
	await _sag("W3_APO_AUT_0040")
	var optionen := ["W3_APO_MAX_0050", "W3_APO_MAX_0070"]
	if Zustand.ist("W3_SYMPTOM_BEKANNT"):
		optionen.append("W3_APO_MAX_0110" if Zustand.ist("W3_PIXEL_DOPPELT") else "W3_APO_MAX_0090")
	optionen.append("W3_APO_MAX_0140")
	var w := await Spiel.auswahl(optionen)
	if w < 0:
		return true
	match optionen[w]:
		"W3_APO_MAX_0050":
			await _szene(["W3_APO_MAX_0050", "W3_APO_AUT_0060"])
		"W3_APO_MAX_0070":
			await _szene(["W3_APO_MAX_0070", "W3_APO_AUT_0080"])
		"W3_APO_MAX_0090":
			await _szene(["W3_APO_MAX_0090", "W3_APO_AUT_0100"])
		"W3_APO_MAX_0140":
			await _szene(["W3_APO_MAX_0140", "W3_APO_AUT_0150"])
		"W3_APO_MAX_0110":
			await _szene(["W3_APO_MAX_0110", "W3_APO_AUT_0120", _faecher_auf, "W3_APO_AUT_0130"])
			Zustand.loese("R3a")
			_faecher_weg()
			await _geben_beide("rote_pastille", "blaue_pastille")
			await _szene(
				["W3_APO_MAX_0410", _kekse_reichen, "W3_APO_MOR_0420", _kekse_reichen.bind(false)]
			)
			await _geben("omas_kekse")
			await _szene(["W3_APO_MAX_0430", "W3_APO_MOR_0440", "W3_APO_PIX_0450"])
	return true


## „Nimm die hier.“ Morphaeus holt erst die Tüte hervor und hält sie Max hin, solange er davon redet;
## danach ist sie weg und er greift wieder zum Schild (an = false).
func _kekse_reichen(an := true) -> void:
	var m = C.get_character("Morphaeus")
	if not m is CQFigur or not m.is_inside_tree() or not m.hat_animation("kekse_reden"):
		return
	if an:
		await m.geste("kekse_reichen", true, "kekse_halten")
		m.talk_animation = "kekse_reden"
	else:
		m.talk_animation = "talk"
		m.idle_animation = "idle"
		m.geste("kekse_weg", false)


func _pastillen_hinweis() -> void:
	await _sag("W3_APO_PIX_0920")


## R5-AN-72: Max biegt sich zurück (Bild 0 bis 5 von „zeitlupe“) und bleibt so hängen, solange der
## Erzähler die Zeitlupe beschreibt; erst nach „Ich komm nicht mehr hoch“ richtet er sich mit der Hand
## im Kreuz auf (Bild 6 bis 10).
## Der Klon holt erst aus, wenn er an seinem Platz steht; der Locher verlässt die Hand, wenn Max sich biegt
## (Funde B43 und B44, 27.12.2026).
const WURF_LOS := 16  # Schritt der Folge „werfen“, ab dem die Hand leer ist


func _klon_wirft() -> void:
	var k = C.get_character("Klon")
	if CQFigur.gesten_aus() or not k is CQFigur or not k.is_inside_tree():
		return
	while is_instance_valid(k) and k._lauf_tween and k._lauf_tween.is_running():
		await Spiel.get_tree().process_frame
		if CQFigur.gesten_aus():
			return
	if k.hat_animation("werfen"):
		k.geste("werfen", false)
		await E.wait(WURF_LOS * 0.11)


func _zeitlupe_beugen() -> void:
	if is_instance_valid(C.Max) and C.Max is CQFigur:
		(C.Max as CQFigur).geste("zeitlupe", false, CQFigur.GESTE_HALTEN, 0, 3)
	_locher_fliegt()  # läuft nebenher, während der Erzähler die Zeitlupe beschreibt


## W3-G06: Der Locher des Klons segelt in Zeitlupe über den zurückgebogenen Max hinweg und zieht eine Spur
## Konfetti hinter sich her (W3_TURM_NAR_0080). Locher von Hand gesetzt (tools/nacharbeit/locher.py).
const LOCHER := "res://grafik/props/w3_locher.png"
const KONFETTI_FARBEN := [
	Color("f77622"),
	Color("fee761"),
	Color("63c74d"),
	Color("2ce8f5"),
	Color("e43b44"),
	Color("f4f4f8")
]


func _locher_fliegt() -> void:
	var klon = C.get_character("Klon")
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not is_instance_valid(R.current)
		or not is_instance_valid(klon)
		or not klon.is_inside_tree()
		or not is_instance_valid(C.Max)
	):
		return
	var raum: Node2D = R.current
	var s: float = absf(C.Max.scale.y)
	var richtung := signf(C.Max.position.x - klon.position.x)
	if richtung == 0.0:
		richtung = 1.0
	var start: Vector2 = (
		klon.position + Vector2(richtung * 24.0, -118.0) * Vector2(1.0, absf(klon.scale.y))
	)
	var ziel: Vector2 = C.Max.position + Vector2(richtung * 150.0, -150.0 * s)
	var locher := Sprite2D.new()
	locher.texture = load(LOCHER)
	locher.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	locher.flip_h = richtung < 0.0
	locher.scale = Vector2(s, s) * 1.4
	locher.z_index = 40
	locher.position = start
	raum.add_child(locher)
	var dauer := 8.0  # Zeitlupe: noch unterwegs, wenn der Erzähler von der Konfettispur spricht
	var t := raum.create_tween()
	t.tween_method(
		func(k: float):
			if is_instance_valid(locher):
				locher.position = start.lerp(ziel, k) + Vector2(0, -sin(k * PI) * 40.0 * s)
				locher.rotation = richtung * k * PI * 0.6,
		0.0,
		1.0,
		dauer
	)
	var zaehler := 0
	while t.is_running() and is_instance_valid(locher):
		zaehler += 1
		if zaehler % 2 == 0:
			_konfetti(raum, locher.position - Vector2(richtung * 9.0 * s, 0), s)
		await raum.get_tree().create_timer(0.07).timeout
	if is_instance_valid(locher):
		var weg := raum.create_tween()
		weg.tween_property(locher, "modulate:a", 0.0, 0.3)
		weg.tween_callback(locher.queue_free)


func _konfetti(raum: Node2D, pos: Vector2, s: float) -> void:
	for i in 2:
		var punkt := ColorRect.new()
		punkt.color = KONFETTI_FARBEN[randi() % KONFETTI_FARBEN.size()]
		punkt.size = Vector2(2, 2) * maxf(1.0, roundf(s * 1.4))
		punkt.position = pos + Vector2(randf_range(-4, 4), randf_range(-3, 3))
		punkt.z_index = 39
		raum.add_child(punkt)
		var t := raum.create_tween().set_parallel()
		t.tween_property(punkt, "position:y", punkt.position.y + randf_range(30.0, 60.0) * s, 2.4)
		t.tween_property(punkt, "position:x", punkt.position.x + randf_range(-10.0, 10.0), 2.4)
		t.tween_property(punkt, "modulate:a", 0.0, 0.8).set_delay(1.6)
		t.chain().tween_callback(punkt.queue_free)


func _zeitlupe_aufrichten() -> void:
	if is_instance_valid(C.Max) and C.Max is CQFigur:
		(C.Max as CQFigur).geste("zeitlupe", false, "", 4)


## Der Weg am Automaten vorbei (Layout apothekengasse: Automat bei x 572 bis 708).
const DEJAVU_WEG := [Vector2(520, 322), Vector2(760, 322)]
var _dejavu_laeuft := false


func _dejavu_aktiv() -> bool:
	return (
		not Spiel.testmodus
		and not E.cutscene_skipped
		and is_instance_valid(R.current)
		and R.current.has_character("Pixel")
		and _raum_id() == "apothekengasse"
	)


## Startet den Gang und kehrt sofort zurück; Pixel spricht im Gehen.
func _pixel_vorbei(flackern: bool) -> void:
	if not _dejavu_aktiv():
		return
	await Spiel.kamera_zu(640.0, 120.0)  # Automat in die Bildmitte
	_dejavu_gang(C.get_character("Pixel") as CQFigur, flackern)


func _dejavu_gang(pix: CQFigur, flackern: bool) -> void:
	if pix == null:
		return
	await _dejavu_zu_ende(pix)
	_dejavu_laeuft = true
	await pix.laufen_zu(DEJAVU_WEG[0], 120.0)
	if flackern:
		_linse_flackert()
	await pix.laufen_zu(DEJAVU_WEG[1], 55.0)  # würdevoll langsam
	_dejavu_laeuft = false


## Wartet, bis Pixel am Ende seines Wegs ist. Ist sein Satz schon weg (weitergeklickt), trabt er den Rest; vorher
## wartete man bis zu 16 Sekunden stumm auf den würdevollen Gang (30.12.2026).
func _dejavu_zu_ende(pix: CQFigur) -> void:
	while _dejavu_laeuft:
		pix.gang_beschleunigen(120.0)
		await Spiel.get_tree().process_frame


func _pixel_zurueck() -> void:
	if not _dejavu_aktiv():
		return
	var pix := C.get_character("Pixel") as CQFigur
	await _dejavu_zu_ende(pix)
	if is_instance_valid(C.Max):
		var ziel: Vector2 = C.Max.position + Vector2(-50 if C.Max.position.x > 100 else 50, 4)
		await pix.laufen_zu(ziel, 120.0)
		pix.schauen_zu(C.Max.position.x)


## Die Linse des Automaten flackert zweimal (die Maschine erkennt das Déjà-vu).
func _linse_flackert() -> void:
	var blitz := ColorRect.new()
	blitz.position = Vector2(600, 150)
	blitz.size = Vector2(80, 70)
	blitz.color = Color(0.6, 1.0, 0.9, 0.0)
	var mat := CanvasItemMaterial.new()
	mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	blitz.material = mat
	blitz.z_index = 40
	R.current.add_child(blitz)
	var t := blitz.create_tween()
	for i in 2:
		t.tween_property(blitz, "color:a", 0.55, 0.06)
		t.tween_property(blitz, "color:a", 0.0, 0.18)
		t.tween_interval(0.12)
	t.tween_callback(blitz.queue_free)


## Pixel soll zweimal gleich am Automaten vorbeigehen (erst nach Morphäus' Hinweis).
func benutzen_pixel(_obj, _x) -> bool:
	if (
		_raum_id() != "apothekengasse"
		or not Zustand.ist("W3_SYMPTOM_BEKANNT")
		or Zustand.geloest("R3a")
	):
		return false
	if Zustand.ist("W3_PIXEL_DOPPELT"):
		await _sag("W3_APO_PIX_0210")
		return true
	# R5-W3-26: Das Déjà-vu ist zu sehen. Pixel läuft zu 0180 und 0190 je einmal auf demselben Weg
	# am Automaten vorbei; beim zweiten Mal flackert die Linse.
	await _szene(
		[
			"W3_APO_MAX_0160",
			"W3_APO_PIX_0170",
			_pixel_vorbei.bind(false),
			"W3_APO_PIX_0180",
			_pixel_vorbei.bind(true),
			"W3_APO_PIX_0190",
			_pixel_zurueck,
			"W3_APO_PIX_0200"
		]
	)
	Zustand.setze("W3_PIXEL_DOPPELT")
	return true


func benutzen_inventar_blaue_pastille(_obj, _x) -> bool:
	await _szene(
		[
			"W3_APO_MAX_0460",
			"W3_APO_AUT_0470",
			_sofa_traum_an,
			"W3_SOFA_NAR_0480",
			"W3_SOFA_MAX_0490",
			"W3_SOFA_MAX_0500",
			"W3_SOFA_MAX_0510",
			_sofa_pixel_springt,
			"W3_SOFA_PIX_0520",
			"W3_SOFA_MAX_0530",
			"W3_SOFA_PIX_0540",
			"W3_SOFA_MAX_0550",
			_sofa_traum_aus,
			"W3_SOFA_PIX_0560",
			"W3_APO_MAX_0570"
		]
	)
	_sofa_traum_weg()
	return true


func benutzen_inventar_rote_pastille(_obj, _x) -> bool:
	# R5-AN-64: Morphäus geht zu Pixel, fängt ihn dort (kater_halten, endet mit dem Kater im Arm) und
	# hält ihn bis zur Blende.
	# Er hält ihn auch nach dem letzten Satz, bis das Bild schwarz ist (Runde 9, B67)
	var mor := C.get_character("Morphaeus") as CQFigur
	if is_instance_valid(mor):
		mor.geste_ueber_szene = true
	await _szene(
		[
			"W3_APO_MAX_0580",
			"W3_APO_PIX_0590",
			"W3_APO_MAX_0600",
			_morphaeus_faengt_pixel,
			"W3_APO_MOR_0610",
			"W3_APO_PIX_0620",
			"W3_APO_AUT_0630"
		]
	)
	await _abgeben("rote_pastille")
	# Die Wahl ist gefallen: Die blaue bleibt beim Automaten (Review 20.11., W3-R02-03)
	await _abgeben("blaue_pastille")
	Zustand.loese("R3b")
	await _einschlafen("stadtstrasse")
	if is_instance_valid(mor):
		mor.geste_ueber_szene = false
	_pixel_wieder_frei()
	return true


var _pixel_gefangen := false


func _morphaeus_faengt_pixel() -> void:
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not is_instance_valid(R.current)
		or not R.current.has_character("Morphaeus")
		or not R.current.has_character("Pixel")
	):
		return
	var mor := C.get_character("Morphaeus") as CQFigur
	var pix := C.get_character("Pixel") as CQFigur
	if mor == null or pix == null or not mor.hat_animation("kater_halten"):
		return
	# von der Seite, auf der Max nicht steht, damit Morphäus nicht in Max landet
	var von_links := mor.position.x < pix.position.x
	if is_instance_valid(C.Max) and absf(C.Max.position.x - pix.position.x) < 150.0:
		von_links = C.Max.position.x > pix.position.x
	# 110 px Abstand: im Bild springt Pixel 110 px vor Morphäus vom Boden in seine Hände (PixelLab-Fassung 22.12.2026)
	var ziel := pix.position + Vector2(-110.0 if von_links else 110.0, 4.0)
	await mor.laufen_zu(ziel, 80.0)
	mor.schauen_zu(pix.position.x)
	mor.geste("kater_halten", false, CQFigur.GESTE_HALTEN)
	# Pixel ist ab Bild 16 in der Animation (am Boden, 110 px vor Morphäus); so lange sitzt die echte Figur da und
	# sieht zu ihm hin (Runde 9, B30). Der Text danach wartet, bis er Pixel gefangen hat (Bild 20 bei 100 ms)
	var griff := mor.bild_zeit("kater_halten", 16)
	pix.schauen_zu(mor.position.x)
	await Spiel.get_tree().create_timer(griff).timeout
	if is_instance_valid(pix):
		pix.visible = false
		Spiel.hinstellen(pix, mor.position + Vector2(0, 2))  # Pixels Sätze kommen aus Morphäus' Armen
		_pixel_gefangen = true
	await Spiel.get_tree().create_timer(maxf(0.1, 2.1 - griff)).timeout


func _pixel_wieder_frei() -> void:
	if not _pixel_gefangen:
		return
	_pixel_gefangen = false
	var pix := C.get_character("Pixel")
	if is_instance_valid(pix):
		pix.visible = true
	var mor := C.get_character("Morphaeus") as CQFigur
	if is_instance_valid(mor):
		mor.geste_ende()


#endregion


#region Ebenenwechsel: Wecker, Terminal, Kapsel #####################################################
## Die Telefonzelle der Unterstadt ist kein Sprungpunkt (W3_STR_MAX_0040 aus dem Bauplan), am Ende
## klingelt dort der Werbeblock. In der Simulation wecken nur Wecker.
func benutzen_radiowecker(_obj, _x) -> bool:
	# Beim ersten Aufstehen 0230, danach 0240. Vor dem ersten Klingeln weiß Max noch nicht, dass
	# der Wecker ihn rausholt: er tippt auf die Anzeige, es bleibt 5:59.
	if not Zustand.ist("W3_WECKER_KLINGELT") and not Zustand.ist("W3_ZELLE_BENUTZT"):
		await _sag("W3_SIM_MAX_0215")
		return true
	var zeile := "W3_SIM_MAX_0240" if Zustand.ist("W3_ZELLE_BENUTZT") else "W3_SIM_MAX_0230"
	Zustand.setze("W3_ZELLE_BENUTZT")
	await _wecker_aufstehen("stadtstrasse", zeile)
	return true


func benutzen_klingelnder_radiowecker(obj, x) -> bool:
	Zustand.setze("W3_WECKER_KLINGELT")  # die Klickfläche gibt es nur, solange er klingelt
	return await benutzen_radiowecker(obj, x)


func benutzen_eieruhr(_obj, _x) -> bool:
	await _wecker_aufstehen("kueche_orakel", "W3_KUCH_MAX_0680")
	return true


## Terminal neben der Kapsel (Basis) oder im 50. Stock (Rätsel 7)
func benutzen_terminal(obj, x) -> bool:
	if _raum_id() == "buero_50":
		return await _turm_terminal()
	if Spiel.ist_pixel():
		return false
	var ziele := ["UI_W3_ZIEL_STADT", "UI_W3_ZIEL_LABOR", "UI_W2_DOCH_NICHT"]
	var w := await Spiel.auswahl(ziele)
	if w == 0:
		await _sag("W3_BAS_MAX_0560")
		await _einschlafen(str(Zustand.wert("W3_LETZTE_ZELLE", "stadtstrasse")))
	elif w == 1:
		if not Zustand.geloest("R9a"):
			await _sag("W3_BAS_MAX_0570")
			return true
		await _sag("W3_BAS_MAX_0560")
		await _einschlafen("testkammer_1")
	return true


## Pixel schüttelt die Kapsel und holt Max zurück.
func benutzen_max_kapsel(_obj, _x) -> bool:
	if not Spiel.ist_pixel():
		return false
	if not getrennt():
		return false
	# Aus dem Büroturm führt nur Rätsel 7 hinaus; Schütteln würde R7 und R13 überspringen
	# (Review 20.11., W3-R08-02, Entscheidung Sebastian: sperren)
	if str(Zustand.wert("W3_MAX_RAUM", "")) == "buero_50" and not Zustand.geloest("R7b"):
		await _sag("W3_BAS_PIX_0545")
		return true
	await _sag("W3_BAS_PIX_0540")
	await _aufwachen()
	return true


func benutzen_stromkasten(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		await _sag("W3_BAS_PIX_0680")
		# Gag: drüben wird es Nacht (Stadtstraße W3-R06b), bis Max das nächste Mal aufwacht
		if getrennt():
			Zustand.setze("W3_NACHT")
		return true
	await _sag("W3_BAS_MAX_0670")
	return true


func benutzen_patch_panel(_obj, _x) -> bool:
	if Spiel.ist_pixel():
		return await _kabel_stecken()
	await _sag("W3_BAS_MAX_0700")
	return true


func benutzen_fenster(_obj, _x) -> bool:
	if _raum_id() != "widerstandsbasis":
		return false
	if not Spiel.ist_pixel():
		await _sag("W3_BAS_MAX_0590")
		return true
	if Zustand.ist("W3_SCHNEE") and ebene() == "labor" and not Zustand.ist("W3_ZELLE_KALT"):
		await _sag("W3_BAS_PIX_0615")  # bleibt offen, solange Max im Labor ist (W3-R03-06)
	elif Zustand.ist("W3_SCHNEE"):
		Zustand.setze("W3_SCHNEE", false)
		await _sag("W3_BAS_PIX_0610")
	else:
		Zustand.setze("W3_SCHNEE")
		await _sag("W3_BAS_PIX_0600")
	return true


func benutzen_wassereimer(_obj, _x) -> bool:
	if not Spiel.ist_pixel():
		return false
	await _sag("W3_BAS_PIX_0650")
	Zustand.setze("W3_EIMER_GEKIPPT")  # Kühlung taut (Hintergrund W3-R04b)
	return true


## Ansehen in der Kühlung: Die Kühlung hat keinen eigenen Szenen-Code, Pixels Zeilen stehen unter
## BAS (Review 20.11., W3-13). Andere Räume behalten ihre Zeilen aus dem Bauplan.
func ansehen_wassereimer(_obj, _x) -> bool:
	if _raum_id() != "kuehlung":
		return false
	await _sag("W3_BAS_PIX_0960")
	return true


func ansehen_ausgang_widerstandsbasis(_obj, _x) -> bool:
	if _raum_id() != "kuehlung":
		return false
	await _sag("W3_BAS_PIX_0970")
	return true


#endregion


#region Code-Sicht und Tausche ######################################################################
## Rätsel 5: Beim ersten Ansehen der Tür am Glaseingang schaltet Max die Code-Sicht frei und sieht
## die Wörter gleich (Regie 0150–0180). Die Glasfläche gehört zur Tür: Ansehen des Ausgangs zählt
## vor der Freischaltung mit (Review 20.11., W3-R06-01, ansehen_ausgang_buero_50()).
func ansehen_tuer(_obj, _x, erste_zeile := "W3_TUER_MAX_0130") -> bool:
	if _raum_id() != "stadtstrasse" or Zustand.ist("W3_CODE_SICHT"):
		return false
	# Prüffund 76: schon beim ersten Ansehen schaltet Max die Code-Sicht frei (0130, dann 0150)
	if _einmal("W3_TUER_ANGESEHEN"):
		await _sag(erste_zeile)
	await _sag("W3_TUER_MAX_0150")
	Zustand.setze("W3_CODE_SICHT")
	_code_frisch = true
	await _code_sicht("tuer")
	return true


## Die Glastür ist zugleich der Ausgang zum Büroturm; vor der Freischaltung zählt ihr Ansehen wie
## das der Tür (erstes Mal die Zeile des Ausgangs, gleich danach die Freischaltung, Prüffund 76).
func ansehen_ausgang_buero_50(obj, x) -> bool:
	if _raum_id() != "stadtstrasse" or Zustand.ist("W3_CODE_SICHT"):
		return false
	return await ansehen_tuer(obj, x, "W3_SIM_MAX_0260")


## Sprechanlage der Glastür (Klickfläche kommt mit dem Layout, siehe AP-02-Antwort): wie die Tür.
func ansehen_sprechanlage(obj, x) -> bool:
	return await ansehen_ausgang_buero_50(obj, x)


## Code-Sicht im Raum: Wörter zeigen, zwei wählen lassen, tauschen (W3-03, zweistufige Wahl statt
## einer Liste fertiger Tauschsätze). true, wenn die Code-Sicht zuständig war.
##
## Ein Paar mit eigenem Eintrag in TAUSCHE spielt dessen Zeilen (Lösung oder Fehltausch mit Pointe).
## Jedes andere Paar aus zwei Objekten ist auch ein Tausch: Es kostet einen Versuch und zählt als
## Fehltausch, Max sagt die allgemeine Zeile 0390. Begründung: Laut Rätseldoku kann Max beliebige
## Eigenschaften zwischen zwei Dingen tauschen, und jeder Tausch kostet Budget; ein kostenloses
## Durchprobieren würde die Paare mit Pointe (und damit die Lösung) verraten. Kostenlos und ohne
## Tausch bleiben nur zwei Wörter am selben Objekt (0400) und das Zurücktauschen eines schon gelösten
## Paares in Kammer 3 (0410). Etiketten bleiben nach Fehltauschen, wie sie waren (wie bisher die
## Liste); nach einem Lösungstausch in Kammer 3 stehen die beiden Wörter am neuen Objekt.
func _code_sicht(_oid: String) -> bool:
	var rid := _raum_id()
	if not Zustand.ist("W3_CODE_SICHT") or _raum_geloest():
		return false
	if rid == "kern" and (not Zustand.geloest("R10") or Zustand.ist("W3_ZELLE_KALT")):
		return false
	# R5-W3-14: Kammer 1 erst nach M.U.T.T.I.s Vorstellung von Bernd; nach dem Tausch fehlt nur der Schalter
	if (
		rid == "testkammer_1"
		and (not Zustand.ist("W3_BERND_VORGESTELLT") or Zustand.ist("W3_MAX_SCHWER"))
	):
		return false
	if _code_offen:
		return true  # zweiter Klick, während die Code-Sicht schon offen ist
	if _tausch.get("budget", 0) <= 0:
		await _szene(BUDGET_LEER.get(rid, []))
		return true
	_code_offen = true
	Klang.geraeusch("code_sicht")  # Code-Sicht an
	_code_sicht_zeigen(rid, true)  # Wörter außerhalb des Bildausschnitts an den Rand holen
	var erst := _code_einfuehrung(rid)
	if not erst.is_empty():
		await _szene(erst)
	while is_instance_valid(_code_wahl):
		Spiel.in_szene += 1  # Figurenwechsel und Zurufe ruhen, Controller rastet nur auf Wörtern ein
		var wahl: Array = await _code_wahl.waehlen()
		Spiel.in_szene -= 1
		if wahl.is_empty():
			_code_sicht_weg()
			Klang.geraeusch("code_sicht")  # und wieder aus
			break
		var a: Dictionary = _code_woerter[wahl[0]]
		var b: Dictionary = _code_woerter[wahl[1]]
		if a.oid == b.oid:
			await _sag("W3_TUER_MAX_0400")
			continue
		if _code_zurueck(rid, a, b):
			await _sag("W3_TUER_MAX_0410")
			continue
		Telemetrie.auswahl("%s:%s ↔ %s:%s" % [a.oid, a.wort, b.oid, b.wort], 0)
		_code_sicht_weg()
		var t := _code_tausch(rid, a, b)
		await _tauschen(
			rid,
			t if not t.is_empty() else {"zeilen": ["W3_TUER_MAX_0390"], "objekte": [a.oid, b.oid]}
		)
		break
	_code_offen = false
	_code_frisch = false
	return true


## Zeilen beim ersten Öffnen je Raum, gesprochen, während die Wörter schon zu sehen sind.
func _code_einfuehrung(rid: String) -> Array:
	match rid:
		"stadtstrasse":
			if _einmal("W3_CODE_TUTORIAL"):
				# 0160/0170 nur direkt nach der Freischaltung (alte Spielstände haben sie schon gehört)
				return (
					(["W3_TUER_MAX_0160", "W3_TUER_MAX_0170"] if _code_frisch else [])
					+ ["W3_TUER_MAX_0180"]
				)
		"buero_50":
			if _einmal("W3_CODE_KLONE"):
				return ["W3_TURM_MAX_0330", "W3_TURM_MAX_0340"]
		"testkammer_1":
			if _einmal("W3_CODE_KAM1"):
				return ["W3_KAM1_MAX_0430"]
		"testkammer_2":
			if _hat("gummihuhn") and _einmal("W3_CODE_KAM2"):
				return ["W3_KAM2_MAX_0080"]
		"kern":
			if _einmal("W3_CODE_KERN"):
				return ["W3_KERN_MAX_0430"]
	return []


## Wörter des Raums aus den Tauschtexten („Tür: verschlossen ↔ Schmidt: gesprächig“, also auch auf
## Englisch): je Wort {oid (wo es gerade hängt), von (wo es herkommt), wort, name}. Gelöste Tausche
## in Kammer 3 stehen vertauscht.
func _code_woerter_lesen(rid: String) -> Array:
	var liste := []
	var gesehen := {}
	for t: Dictionary in TAUSCHE.get(rid, []):
		var haelften := tr(t.text).split("↔")
		for i in mini(haelften.size(), t.get("objekte", []).size()):
			var teil := haelften[i].split(":")
			var oid: String = t.objekte[i]
			var wort := teil[teil.size() - 1].strip_edges()
			if gesehen.has(oid + "|" + wort):
				continue
			gesehen[oid + "|" + wort] = true
			liste.append({"oid": oid, "von": oid, "wort": wort, "name": teil[0].strip_edges()})
	for t: Dictionary in TAUSCHE.get(rid, []):
		if t.get("loesung", "") in _tausch.get("geloest", []):
			var paar := _code_paar(t)
			for w: Dictionary in liste:
				if w.von == paar[0].oid and w.wort == paar[0].wort:
					w.oid = paar[1].oid
				elif w.von == paar[1].oid and w.wort == paar[1].wort:
					w.oid = paar[0].oid
	return liste


## Die beiden Wörter eines Tauschs: [{oid, wort}, {oid, wort}]
func _code_paar(t: Dictionary) -> Array:
	var haelften := tr(t.text).split("↔")
	var paar := []
	for i in 2:
		var teil := haelften[i].split(":")
		paar.append({"oid": t.objekte[i], "wort": teil[teil.size() - 1].strip_edges()})
	return paar


## Eintrag in TAUSCHE für zwei gewählte Wörter (an ihren jetzigen Objekten), sonst {}.
func _code_tausch(rid: String, a: Dictionary, b: Dictionary) -> Dictionary:
	for t: Dictionary in TAUSCHE.get(rid, []):
		if t.get("loesung", "") in _tausch.get("geloest", []):
			continue
		var p := _code_paar(t)
		var passt := func(x: Dictionary, y: Dictionary) -> bool:
			return x.oid == y.oid and x.wort == y.wort
		if (
			(passt.call(a, p[0]) and passt.call(b, p[1]))
			or (passt.call(a, p[1]) and passt.call(b, p[0]))
		):
			return t
	return {}


## Die zwei Wörter eines schon gelösten Tauschs zurücktauschen?
func _code_zurueck(rid: String, a: Dictionary, b: Dictionary) -> bool:
	for t: Dictionary in TAUSCHE.get(rid, []):
		if not t.get("loesung", "") in _tausch.get("geloest", []):
			continue
		var p := _code_paar(t)
		var ids := [a.von + "|" + a.wort, b.von + "|" + b.wort]
		if p[0].oid + "|" + p[0].wort in ids and p[1].oid + "|" + p[1].wort in ids:
			return true
	return false


## Code-Sicht als Bild (grafik/welt-3.md): der Hintergrund als grüne Umrisse
## (tools/grafik_w3/code_sicht.py) über dem Hintergrund und unter den Figuren, die Figuren grün
## getönt, an jedem Tauschobjekt die Wörter als Knöpfe (oberflaeche/code_sicht_wahl.gd).
## Gegenstände, die ein Tausch braucht, sind nur in Max' Tasche wählbar; im Raum steht ihr Etikett
## ausgegraut (wie früher: zu sehen, aber nicht in der Auswahl).
const CODE_SICHT_BILD := "res://grafik/oberflaeche/code_sicht/%s.png"
const CODE_WAHL := "res://oberflaeche/code_sicht_wahl.gd"
var _code_wahl: Node = null
var _code_woerter: Array = []
var _code_toenung := {}
var _code_offen := false
## Die Code-Sicht öffnet sich direkt nach der Freischaltung (für die Einführungszeilen 0160/0170)
var _code_frisch := false


func _code_sicht_zeigen(rid: String, am_rand := false) -> void:
	_code_sicht_weg()
	var raum := R.current
	if not is_instance_valid(raum) or not raum.has_node("Props/Background"):
		return
	var bg := raum.get_node("Props/Background") as Node2D
	if ResourceLoader.exists(CODE_SICHT_BILD % rid):
		var bild := Sprite2D.new()
		bild.name = "CodeSicht"
		bild.texture = load(CODE_SICHT_BILD % rid)
		bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		bild.modulate.a = 0.92
		bild.centered = false
		bg.add_child(bild)  # über dem Hintergrund, unter Figuren und Props
		# Am Sprite des Hintergrunds ausrichten, nicht am Prop-Knoten: Popochiu setzt den Knoten auf
		# seine Baseline (y 0) und das Sprite darunter auf y 180 (Review 20.11., W3-02, L-S08).
		bild.global_position = _bild_oben_links(bg)
	for c in raum.get_characters():
		_code_toenung[c] = c.modulate
		c.modulate = Color(0.45, 1.0, 0.55, c.modulate.a)
	_code_wahl = (load(CODE_WAHL) as GDScript).new()
	_code_wahl.name = "CodeSichtWahl"
	_code_wahl.am_rand = am_rand
	Spiel.add_child(_code_wahl)
	_code_woerter = []
	var reihen := {}  # oid → [Wörter], in der Reihenfolge der Tausche
	var namen := {}  # oid → Name aus dem Tauschtext („Omas Kekse“)
	for w: Dictionary in _code_woerter_lesen(rid):
		if not reihen.has(w.oid):
			reihen[w.oid] = []
		reihen[w.oid].append(w)
		namen[w.von] = w.name
	var braucht := {}
	for t: Dictionary in TAUSCHE.get(rid, []):
		if t.has("braucht"):
			braucht[t.braucht] = true
	var max_versatz := 0.0
	for oid: String in reihen:
		var ort := _code_ort(raum, oid)
		var praefix := ""
		var aktiv := not braucht.has(oid) or _hat(oid)
		if ort == Vector2.INF:
			if not _hat(oid):
				continue
			# Gegenstand in Max' Tasche: Etikett neben Max
			ort = _code_ort(raum, "max") + Vector2(0, -14.0 - max_versatz)
			max_versatz += 14.0
			praefix = namen.get(oid, reihen[oid][0].name)
		var eintraege := []
		for w: Dictionary in reihen[oid]:
			eintraege.append({"oid": oid, "wort": w.wort, "aktiv": aktiv})
			_code_woerter.append(w)
		_code_wahl.reihe(
			eintraege, ort, praefix, str(namen.get(oid, reihen[oid][0].get("name", "")))
		)
	_code_wahl.anordnen(raum.width if "width" in raum else 640.0)


## Obere linke Ecke des Hintergrundbilds in Weltkoordinaten (Sprite2D des Background-Props).
func _bild_oben_links(bg: Node2D) -> Vector2:
	var sp := bg.get_node_or_null("Sprite2D") as Sprite2D
	if sp == null or sp.texture == null:
		return bg.global_position
	return sp.to_global(sp.get_rect().position)


## Oberkante (Mitte) eines Objekts im Raum: Figur, Hotspot oder Prop; INF, wenn nicht da.
func _code_ort(raum: CQRaum, oid: String) -> Vector2:
	for c in raum.get_characters():
		if (
			c.has_method("objekt_id") and c.objekt_id() == oid
			or str(c.script_name).to_snake_case() == oid
		):
			var h := 60.0
			if c.has_node("Sprite2D") and c.get_node("Sprite2D").texture:
				var sp := c.get_node("Sprite2D") as Sprite2D
				h = sp.get_rect().size.y * absf(sp.scale.y) * absf(c.scale.y)
			return c.global_position + Vector2(0, -h - 4.0)
	for o in raum.get_hotspots() + raum.get_props():
		if o.has_method("objekt_id") and o.objekt_id() == oid and o.visible:
			var oben := 0.0
			for p in o.interaction_polygon:
				oben = minf(oben, p.y)
			return o.global_position + Vector2(0, oben - 2.0)
	return Vector2.INF


func _code_sicht_weg() -> void:
	if is_instance_valid(_code_wahl):
		_code_wahl.queue_free()
	_code_wahl = null
	if is_instance_valid(R.current) and R.current.has_node("Props/Background/CodeSicht"):
		R.current.get_node("Props/Background/CodeSicht").queue_free()
	for c in _code_toenung:
		if is_instance_valid(c):
			c.modulate = _code_toenung[c]
	_code_toenung.clear()


## R6-FA-13: Tausch Zelle/Kekse wirkt mit dem Erzählsatz; beide Schalter zusammen, damit nie die
## kalte Zelle mit kalten Keksen im Spielstand steht.
func _zelle_kuehlt() -> void:
	Zustand.setze("W3_KEKSE_WARM")
	_hintergrund_blende("W3_ZELLE_KALT", 0.8)


func _tauschen(rid: String, t: Dictionary) -> void:
	if rid == "testkammer_3":
		t = _kammer3_tausch(t)
	_tausch.budget = int(_tausch.budget) - 1
	Klang.geraeusch("glitch")  # jeder Tausch ist ein Fehler im Bild
	var zeilen: Array = t.zeilen.duplicate()
	var i := zeilen.find("W3_KAM1_NAR_0460")
	if i >= 0:
		zeilen.insert(i + 1, _bernd_zur_decke)  # „schwebt beleidigt zur Decke“ (W3-R09-02)
	# R5-AN-71: Die Wirkung kommt mit der Erzählerzeile, nicht als harter Wechsel nach dem ganzen Text
	for paar in [
		["W3_KAM2_NAR_0090", _hintergrund_blende.bind("W3_LASER_MATT", 0.8)],
		["W3_KAM2_MAX_0100", _max_durch_den_laser],
		["W3_KAM3_NAR_0100", _hintergrund_blende.bind("W3_KAM3_TUER", 0.6)],
		["W3_KAM3_NAR_0150", _bernd_schwebt_davon],
		# R6-FA-13: die Zelle wird mit dem Erzählsatz matt und frostig, nicht erst nach dem Gespräch
		["W3_KERN_NAR_0440", _zelle_kuehlt]
	]:
		var k := zeilen.find(paar[0])
		if k >= 0:
			zeilen.insert(k, paar[1])
	await _szene(zeilen)
	var l: String = t.get("loesung", "")
	if l.is_empty():
		_tausch["fehl"] = true
		_tausch["fehl_objekte"] = _tausch.get("fehl_objekte", []) + t.get("objekte", [])
		_tausch["fehl_paare"] = _tausch.get("fehl_paare", []) + [t.get("text", "")]
		var fehl := _liste("W3_FEHLTAUSCHE")
		if not rid in fehl:
			fehl.append(rid)
			Zustand.setze_wert("W3_FEHLTAUSCHE", fehl)
	else:
		_tausch.geloest.append(l)
		match l:
			"R5":
				_loese("R5")
			"R6a":
				_loese("R6a")
			"max_schwer":
				Zustand.setze("W3_MAX_SCHWER")
			"R9c":
				_loese("R9c", ["W3_REGEL_3"])
			"tuer", "bernd":
				if "tuer" in _tausch.geloest and "bernd" in _tausch.geloest:
					await _abgeben("gummihuhn")  # bleibt am Boden von Kammer 3
					_loese("R9d")
					_figuren_anwenden(R.current)
			"kern":
				Zustand.setze("W3_KEKSE_WARM")
				Zustand.setze("W3_ZELLE_KALT")
	if (
		_tausch.budget <= 0
		and not _raum_geloest()
		and not (rid == "kern" and Zustand.ist("W3_ZELLE_KALT"))
		and not (rid == "testkammer_1" and Zustand.ist("W3_MAX_SCHWER"))
	):
		await _szene(BUDGET_LEER.get(rid, []))


#endregion


## R5-W3-15: In Kammer 3 erzählen die Zeilen, was wirklich geschieht, nicht nur das Wortpaar.
## Hat ein Fehltausch eines der beiden Dinge schon verändert, trifft der Lösungstausch nicht mehr:
## Er zählt als Fehltausch (nach „verschlossen ↔ schwer“ wird die schwere Tür leicht, 0245).
## Wird Bernd vor der Tür getauscht, redet die Tür noch nicht (0165 statt 0160).
func _kammer3_tausch(t: Dictionary) -> Dictionary:
	var l: String = t.get("loesung", "")
	if l.is_empty():
		return t
	if l == "bernd" and "UI_W3_TAUSCH_TUER_BERND" in _tausch.get("fehl_paare", []):
		return {"zeilen": ["W3_KAM3_MAX_0245"], "objekte": t.objekte}
	for oid in t.objekte:
		if oid in _tausch.get("fehl_objekte", []):
			return {"zeilen": ["W3_TUER_MAX_0390"], "objekte": t.objekte}
	if l == "bernd" and not "tuer" in _tausch.get("geloest", []):
		var neu := t.duplicate()
		neu.zeilen = ["W3_KAM3_NAR_0150", "W3_KAM3_MAX_0165"]
		return neu
	if l == "tuer" and "bernd" in _tausch.get("geloest", []):
		# Bernd ist schon weg: Erst jetzt ist das ganze Chaos beisammen (0160 nach den Tür-Zeilen)
		var neu := t.duplicate()
		neu.zeilen = t.zeilen + ["W3_KAM3_MAX_0160"]
		return neu
	return t


#region Rätsel 4: Das Sparschwein des Orakels #####################################################
func sichtbar_orakel_oma_0150() -> Variant:
	return (
		_option_gewaehlt("OrakelOma", "0110")
		and _option_gewaehlt("OrakelOma", "0130")
		and not Zustand.geloest("R4")
	)


func sichtbar_orakel_oma_0130() -> Variant:
	return not Zustand.geloest("R4")


func option_orakel_oma_0150() -> bool:
	if Zustand.geloest("R4"):
		return false
	await _zettelchen_nehmen()
	await _geben("rezeptkarte")
	await CQW3Kehren.abwarten()
	_loese("R4", ["W3_REGEL_2"])
	CQW3Kehren.bilder_weg()
	return false


## R6-FA-12: Das Sparschwein zerbricht zur zweiten Blase von W3_KUCH_NAR_0200 („Scherben …“), nicht
## erst nach dem Gespräch. Der Schalter blendet die Küche auf das Scherben-Bild über (wie R4).
func _sparschwein_faellt(blase: String) -> void:
	if blase == "W3_KUCH_NAR_0200" or blase == "W3_KUCH_NAR_0200_1":
		_sparschwein_schuetteln()
	if blase == "W3_KUCH_MAX_0210":
		CQW3Kehren.hingehen()
	elif blase == "W3_KUCH_RAD_0230":
		if Spiel.zeile_gesagt.is_connected(_sparschwein_faellt):
			Spiel.zeile_gesagt.disconnect(_sparschwein_faellt)
		CQW3Kehren.zurueckgehen()
	if blase != "W3_KUCH_NAR_0200_2":
		return
	if not _schwein_gefallen:
		await _schwein_rutscht()


## Es rutscht noch im Satz „Dann rutscht es ihm aus der Hand“ (Runde 9, C148), beim Weiterklicken spätestens
## zu „Scherben“.
func _schwein_rutscht() -> void:
	_schwein_gefallen = true
	var mx = C.get_character("Max")
	if _schwein_in_hand and mx is CQFigur and not E.cutscene_skipped:
		# Es rutscht ihm aus den Händen; die Scherben liegen da, wenn es unten ankommt
		mx.geste("sparschwein_faellt", false)
		await Spiel.get_tree().create_timer(mx.bild_zeit("sparschwein_faellt", 5)).timeout
	_schwein_in_hand = false
	_scherben_sofort()
	_zettelchen_hin()
	CQEffekte.wackeln(1.0, 0.3)
	Zustand.setze("W3_SPARSCHWEIN_ZERBROCHEN")
	if is_instance_valid(_regal_leer):
		var t := _regal_leer.create_tween()
		t.tween_interval(1.0)
		t.tween_callback(_regal_leer.queue_free)
	CQW3Kehren.platz_machen()


## Max holt das Sparschwein vom Regal und schüttelt es (Sebastian 25.12.2026: vorher blieb es oben stehen). Das
## Regal ist gemalt: Ein Ausschnitt aus dem Scherben-Bild räumt es leer, das Schwein kippt Max in die Hände.
const SCHWEIN_REGAL := Rect2(375, 105, 46, 39)
const SCHWEIN_MITTE := Vector2(397, 128)
## Mitte des Schweins über Max' Kopf (Bild 3 von „sparschwein“), vom Fußpunkt aus im Maß des Blatts
const SCHWEIN_HAND := Vector2(23, -185)
const KUECHE_SCHERBEN := preload("res://grafik/hintergruende/w3_bg_kueche_orakel_scherben_v03.png")
const SCHERBEN := Rect2(370, 326, 82, 32)
var _schwein_in_hand := false
var _schwein_gefallen := false
var _zettelchen: Sprite2D = null
var _regal_leer: Sprite2D = null


## Die Scherben liegen im selben Augenblick da, das Raumbild blendet erst danach über
func _scherben_sofort() -> void:
	if CQFigur.gesten_aus() or _raum_id() != "kueche_orakel":
		return
	var props := R.current.get_node("Props")
	var sp := Sprite2D.new()
	sp.texture = KUECHE_SCHERBEN
	sp.region_enabled = true
	sp.region_rect = SCHERBEN
	sp.centered = false
	sp.position = Vector2(SCHERBEN.position.x, 181.0)
	sp.offset.y = SCHERBEN.position.y - 181.0
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	props.add_child(sp)
	props.move_child(sp, props.get_node("Background").get_index() + 1)
	sp.z_index = (props.get_node("Background") as Node2D).z_index
	var t := sp.create_tween()
	t.tween_interval(1.5)
	t.tween_callback(sp.queue_free)


## Das gerollte Zettelchen liegt zwischen den Scherben, bis Max es aufhebt (Runde 9, B70)
func _zettelchen_hin() -> void:
	if CQFigur.gesten_aus() or _raum_id() != "kueche_orakel":
		return
	var props := R.current.get_node("Props")
	_zettelchen = Sprite2D.new()
	_zettelchen.texture = preload("res://grafik/props/w3_zettelchen.png")
	_zettelchen.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_zettelchen.position = Vector2(431, 181)
	_zettelchen.offset.y = 344.0 - 181.0
	_zettelchen.z_index = (props.get_node("Background") as Node2D).z_index
	props.add_child(_zettelchen)


func _zettelchen_nehmen() -> void:
	var mx = C.get_character("Max")
	if not is_instance_valid(_zettelchen):
		return
	if mx is CQFigur and mx.hat_animation("aufheben") and not CQFigur.gesten_aus():
		mx.schauen_zu(_zettelchen.position.x)
		mx.geste("aufheben", false)
		await Spiel.get_tree().create_timer(mx.bild_zeit("aufheben", 7)).timeout
	if is_instance_valid(_zettelchen):
		_zettelchen.queue_free()


func _sparschwein_schuetteln() -> void:
	var mx = C.get_character("Max")
	if CQFigur.gesten_aus() or not mx is CQFigur or not mx.hat_animation("sparschwein"):
		return
	if E.cutscene_skipped or _raum_id() != "kueche_orakel":
		return
	# Pixel sitzt sonst da, wo gleich die Scherben liegen und Max ihnen ausweicht
	var kater := C.get_character("Pixel") as CQFigur
	if kater and kater.visible and kater.position.x > 290.0 and kater.position.x < 530.0:
		kater.laufen_zu(Vector2(545, 338), 110.0)
	var platz := Vector2(SCHWEIN_MITTE.x - SCHWEIN_HAND.x * absf(mx.scale.x), mx.position.y)
	if mx.position.distance_to(platz) > 4.0:
		await mx.laufen_zu(platz, 130.0)
	if _schwein_gefallen or E.cutscene_skipped:
		return  # weggeklickt: Die Scherben liegen schon da
	mx.schauen_zu(mx.position.x + 100.0)
	mx.geste("sparschwein", false, CQFigur.GESTE_HALTEN)
	_schwein_in_hand = true
	var fall := 0.16
	await Spiel.get_tree().create_timer(mx.bild_zeit("sparschwein", 4) - fall).timeout
	if not _schwein_in_hand or not is_instance_valid(R.current):
		return
	var props := R.current.get_node("Props")
	_regal_leer = Sprite2D.new()
	var leer := AtlasTexture.new()
	leer.atlas = KUECHE_SCHERBEN
	leer.region = SCHWEIN_REGAL
	_regal_leer.texture = leer
	_regal_leer.centered = false
	# Unterhalb der Bildmitte verankert, damit es beim Überblenden über dem alten Bild liegt (nach y sortiert)
	_regal_leer.position = Vector2(SCHWEIN_REGAL.position.x, 181.0)
	_regal_leer.offset.y = SCHWEIN_REGAL.position.y - 181.0
	_regal_leer.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	props.add_child(_regal_leer)
	props.move_child(_regal_leer, props.get_node("Background").get_index() + 1)
	_regal_leer.z_index = (props.get_node("Background") as Node2D).z_index
	var schwein := Sprite2D.new()
	schwein.texture = preload("res://grafik/ambiente/w3_sparschwein.png")
	schwein.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	schwein.position = SCHWEIN_MITTE
	R.current.add_child(schwein)
	var t := schwein.create_tween().set_parallel()
	var hand: Vector2 = mx.position + SCHWEIN_HAND * absf(mx.scale.x)
	t.tween_property(schwein, "position", hand, fall).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_IN
	)
	t.tween_property(schwein, "scale:x", -1.0, fall)  # dreht sich im Fallen zu ihm um
	await t.finished
	schwein.queue_free()
	var rest: float = mx.get_node("AnimationPlayer").get_animation("sparschwein").length
	await Spiel.get_tree().create_timer(rest - mx.bild_zeit("sparschwein", 4)).timeout
	if _schwein_in_hand and not _schwein_gefallen and _raum_id() == "kueche_orakel":
		await _schwein_rutscht()


func ansehen_kochbuch(obj, _x) -> bool:
	if obj is Object:
		await obj.ansehen()
	await Spiel.nahansicht_zeigen("kochbuch")
	Zustand.setze("W3_REGEL_2")
	return true


## Kuckucksuhr: Der Kuckuck ruft „Milch!“ als Sprechblase an der Uhr statt als Erzählzeile oben im
## Bild (Review 20.11., W3-R07-02). Die Blase kommt über die
## Objektstimme der Uhr (wie Brunnen und Spiegel in Welt 1), mit eigener kleiner Stimme (KUC).
func benutzen_kuckucksuhr(obj, _x) -> bool:
	var vogel := _kuckuck_raus()
	await _sag("W3_KUCH_NAR_0610")
	const RUF := "W3_KUCH_KUC_0615"
	Spiel.protokoll.append(RUF)
	Spiel.zeile_gesagt.emit(RUF)
	if not Spiel.testmodus and obj is PopochiuClickable:
		await Spiel._objekt_sagt("KUC", obj, RUF)
	_kuckuck_rein(vogel)
	await _sag("W3_KUCH_MAX_0620")
	if Zustand.ist("W3_PIXEL_AUF_LEITUNG"):
		await _sag("W3_KUCH_PIX_0630")
	return true


## R6-FA-14: Der Kuckuck (PixelLab, 24.12.) schnellt aus dem Türchen der Uhr (Loch bei 210/114 im
## Küchenbild), nickt beim Ruf und fährt danach wieder hinein.
const KUCKUCK_LOCH := Vector2(211, 114)


func _kuckuck_raus() -> Sprite2D:
	var raum := R.current
	if Spiel.testmodus or not is_instance_valid(raum) or _raum_id() != "kueche_orakel":
		return null
	var v := Sprite2D.new()
	v.texture = preload("res://grafik/ambiente/w3_kuckuck.png")
	v.offset = Vector2(4, -2)  # dreht um den Ansatz am Türchen (Körper rechts, Kopf links)
	v.position = KUCKUCK_LOCH
	v.scale = Vector2(0.1, 0.1)
	v.z_index = 1
	raum.add_child(v)
	var t := v.create_tween()
	t.tween_interval(0.3)
	t.tween_property(v, "scale", Vector2(1.15, 1.15), 0.12)
	t.parallel().tween_property(v, "position:x", KUCKUCK_LOCH.x - 7.0, 0.12)
	t.tween_property(v, "scale", Vector2.ONE, 0.08)
	for k in 6:
		t.tween_property(v, "rotation_degrees", -12.0 if k % 2 == 0 else 0.0, 0.18)
	return v


func _kuckuck_rein(v: Sprite2D) -> void:
	if not is_instance_valid(v):
		return
	var t := v.create_tween()
	t.tween_property(v, "rotation_degrees", 0.0, 0.05)
	t.tween_property(v, "position:x", KUCKUCK_LOCH.x, 0.15)
	t.parallel().tween_property(v, "scale", Vector2(0.1, 0.1), 0.15)
	t.tween_callback(v.queue_free)


func gegenstand_orakel_oma(_obj, iid) -> bool:
	match iid:
		"omas_kekse":
			await _sag("W3_KUCH_MAX_0760")
			return true
		"rezeptkarte":
			await _szene(["W3_KUCH_MAX_0770", "W3_KUCH_ORA_0780"])
			return true
	return false


#endregion


#region Rätsel 6 und 7: Büroturm ###################################################################
func gegenstand_klone(_obj, iid) -> bool:
	return await _tasse_befiehlt(iid)


func gegenstand_klon(_obj, iid) -> bool:
	return await _tasse_befiehlt(iid)


func benutzen_inventar_kaffeetasse(_obj, _x) -> bool:
	if _raum_id() != "buero_50":
		return false
	return await _tasse_befiehlt("kaffeetasse")


func _tasse_befiehlt(iid: String) -> bool:
	if iid != "kaffeetasse":
		return false
	if not Zustand.geloest("R6a"):
		await _sag("W3_TURM_MAX_0550")
		return true
	if Zustand.geloest("R6b"):
		return false
	await _szene(
		[
			"W3_TURM_MAX_0390",
			"W3_TURM_KLO_0400",
			"W3_TURM_KLO_0410",
			_klon_geht_ab,
			"W3_TURM_MAX_0420",
			"W3_TURM_SCH_0430",
			_schmidt_ohne_brille,
			"W3_TURM_MAX_0440"
		]
	)
	await _geben("sonnenbrille")
	await _szene(["W3_TURM_SCH_0450", "W3_TURM_MAX_0460"])
	await _geben("schmidts_akte")
	while _klon_unterwegs:
		await Spiel.get_tree().process_frame
	_loese("R6b", ["W3_REGEL_1"])
	_figuren_anwenden(R.current)
	await _sag("W3_TURM_MAX_0570")
	return true


## Regel 1 steht in der Akte (Nahansicht); beim ersten Lesen auch die Berichte über Max.
func ansehen_inventar_schmidts_akte(_obj, _x) -> bool:
	var neu := not "schmidts_akte" in Zustand.nahansichten
	await Spiel.nahansicht_zeigen("schmidts_akte")
	Zustand.setze("W3_REGEL_1")
	if not neu:
		return false
	await _szene(["W3_TURM_MAX_0470", "W3_TURM_MAX_0480"])
	return true


func benutzen_farbcode_an_der_wand(_obj, _x) -> bool:
	if _hat("farbcode_zettel") or Zustand.geloest("R7a"):
		return false
	await _sag("W3_TERM_MAX_0020")
	await _geben("farbcode_zettel")
	return true


func _turm_terminal() -> bool:
	if _einmal("W3_TERMINAL_TURM"):
		await _szene(
			["W3_TERM_MAX_0050", "W3_TERM_KAL_0060", "W3_TERM_KAL_0070", "W3_TERM_MAX_0080"]
		)
		if not _hat("morse_tabelle"):
			Zustand.setze("W3_TABELLE_BEKANNT")
			await _szene(["W3_TERM_KAL_0100", "W3_TERM_MAX_0110"])
		return true
	if Zustand.geloest("R7a"):
		await _sag("W3_TERM_MAX_0200")
		return true
	if not _hat("farbcode_zettel"):
		await _sag("W3_TERM_MAX_0380")
		return true
	return await gegenstand_terminal(null, "farbcode_zettel")


func gegenstand_terminal(_obj, iid) -> bool:
	if _raum_id() != "buero_50":
		return false
	match iid:
		"handy":
			await _sag("W3_TERM_MAX_0040")
			return true
		"farbcode_zettel":
			if not _hat("morse_tabelle"):
				Zustand.setze("W3_TABELLE_BEKANNT")
				await _szene(["W3_TERM_KAL_0100", "W3_TERM_MAX_0110"])
				return true
			await _szene(["W3_TERM_KAL_0090", "W3_TERM_MAX_0120"])
			await _abgeben("farbcode_zettel")
			await _szene(
				[
					"W3_TERM_PIX_0130",
					"W3_TERM_KAL_0140",
					"W3_TERM_MAX_0150",
					"W3_TERM_PIX_0160",
					"W3_TERM_KAL_0170",
					"W3_TERM_MAX_0180",
					"W3_TERM_KAL_0190",
					"W3_TERM_MAX_0200"
				]
			)
			Zustand.loese("R7a")
			return true
	return false


## Rätsel 7b: Pixel steckt die drei Kabel (als Spielfigur in der Basis).
func _kabel_stecken() -> bool:
	if not Zustand.geloest("R7a") or Zustand.geloest("R7b"):
		await _sag("W3_TERM_PIX_0210")
		return true
	await _sag("W3_TERM_PIX_0210")
	var gesteckt := []
	for kabel in ["kreis", "dreieck", "quadrat"]:
		while true:
			var frei := BUCHSEN.filter(func(b): return not b in gesteckt)
			# Mit der Farbenblind-Hilfe steht das Zeichen der Buchse als Form davor (● ▲ ■)
			var w := await Spiel.auswahl_gemischt(
				(
					BUCHSEN.map(
						func(b): return CQEffekte.mit_farbsymbol(b, "UI_W3_BUCHSE_" + b.to_upper())
					)
					+ ["UI_W2_DOCH_NICHT"]
				),
				0,
				BUCHSEN.size()
			)  # R5-W3-04: Buchsen gemischt, „Doch nicht“ bleibt unten
			if w < 0 or w >= BUCHSEN.size():
				return true
			var b: String = BUCHSEN[w]
			if not b in frei:
				await _sag("W3_TERM_PIX_0300")
			elif b == KABEL[kabel][0]:
				await _sag(KABEL[kabel][1])
				gesteckt.append(b)
				break
			else:
				# falsches Kabel: Max ist drüben kurz eine Ente
				await _szene(
					[
						"W3_TERM_PIX_0250",
						_ente_an,
						"W3_TERM_MAX_0260",
						_ente_zurueck,
						"W3_TERM_MAX_0270",
						_ente_aus,
						"W3_TERM_PIX_0280",
						"W3_TERM_KAL_0290"
					]
				)
				_ente_aus()
	await _szene(["W3_TERM_PIX_0310", "W3_TERM_KAL_0320", "W3_TERM_MAX_0330", "W3_TERM_NAR_0340"])
	Zustand.loese("R7b")
	await _aufwachen()
	return true


#endregion

#region Rätsel 13: Kalles Morse-Tabelle ############################################################
## Läuft die Szene schon (zweiter Klick auf die Tasse währenddessen), nichts ein zweites Mal starten.
var _r13_laeuft := false


func benutzen_kalles_tasse(_obj, _x) -> bool:
	if _r13_laeuft:
		return true
	if Zustand.geloest("R13"):
		return false
	if not Spiel.ist_pixel():
		await _sag("W3_PIEP_MAX_0270")
		return true
	_r13_laeuft = true
	# R5-W3-24: Pixel geht an den Tisch, die Tasse kippt sichtbar (Kaffee-Hintergrund ab NAR 0030)
	await _pixel_an_den_tisch()
	var szene := [
		"W3_PIEP_PIX_0010",
		"W3_PIEP_KAL_0020",
		_kaffee_kippt,
		"W3_PIEP_NAR_0030",
		"W3_PIEP_KAL_0040",
		"W3_PIEP_NAR_0050",
		"W3_PIEP_PIE_0060",
		"W3_PIEP_PIX_0070",
		"W3_PIEP_KAL_0080",
		"W3_PIEP_PIX_0090",
		"W3_PIEP_PIE_0100",
		_hologramm_an,
		"W3_PIEP_PIX_0110",
		"W3_PIEP_OPA_0120",
		"W3_PIEP_OPA_0130",
		_hologramm_aus,
		"W3_PIEP_MAX_0140",
		"W3_PIEP_PIX_0150",
		"W3_PIEP_MAX_0160",
		"W3_PIEP_PIE_0170",
		"W3_PIEP_PIX_0180",
		"W3_PIEP_KAL_0190"
	]
	if getrennt():
		szene.erase("W3_PIEP_MAX_0140")  # R5-W3-13: Max ist drüben und hat Opa nicht gesehen
	await _szene(szene)
	_hologramm_aus()
	await _geben("morse_tabelle")  # in Max' Inventar, auch wenn er in der Kapsel liegt
	await _szene(["W3_PIEP_PIX_0200", "W3_PIEP_KAL_0210"])
	Zustand.loese("R13")
	_r13_laeuft = false
	return true


func benutzen_tisch_mit_kalles_tasse(obj, x) -> bool:
	if Spiel.ist_pixel() and Zustand.geloest("R13"):
		await _sag("W3_PIEP_PIX_0260")
		return true
	return await benutzen_kalles_tasse(obj, x)


## Kalles Antwort nach Rätsel 13 ist eine Antwortvariante, keine eigene Frage.
func sichtbar_kalle_0420() -> Variant:
	return false


## Nach Rätsel 13 antwortet Kalle auf „Kannst du Miau-Morse?“ mit 0420 statt der verlorenen Tabelle
## (0410). Die Zeile steht im Bauplan als eigene, unsichtbare Option; ihre Antworten sind leer, darum
## wird sie hier gebaut.
func antworten_kalle_0400() -> Variant:
	if not Zustand.geloest("R13"):
		return null
	return [
		{"zeile": "W3_BAS_KAL_0420", "sprecher": "KAL", "blasen": ["W3_BAS_KAL_0420"], "regie": ""}
	]


## Pixels Radio-Kommentar zum Welttag der vergessenen Geburtstage (0250) nur, wenn Kalle ihn schon auf
## die Leitung gelegt hat; die Oma ist auch beim ersten Simulationsbesuch erreichbar (Lektorat 07.12.).
func antworten_orakel_oma_0150() -> Variant:
	if not Zustand.geloest("R4") and not Spiel.zeile_gesagt.is_connected(_sparschwein_faellt):
		_schwein_gefallen = false
		Spiel.zeile_gesagt.connect(_sparschwein_faellt)
	if Zustand.ist("W3_PIXEL_AUF_LEITUNG"):
		return null
	for o in Bauplan.dialog("OrakelOma").get("optionen", []):
		if o.id == "0150":
			return o.antworten.filter(func(a): return a.zeile != "W3_KUCH_PIX_0250")
	return null


#endregion


#region Rätsel 8 und 9a: Laboreingang ###############################################################
func gegenstand_hausmeister(_obj, iid) -> bool:
	match iid:
		"thunfischdose":
			await _sag("W3_EING_MAX_0530")
			return true
		"olivenoel":
			if Zustand.ist("W3_FREUND_0815"):
				return false
			await _sag("W3_EING_MAX_0240")
			await _szene(["W3_EING_HAU_0250", "W3_EING_HAU_0260", "W3_EING_PIX_0270"])
			Zustand.setze("W3_FREUND_0815")
			return true
		"telefonbuchseite":
			# Mit Öl in der Tasche warnt Pixel einmal, bevor der Roboter für immer losrollt
			if (
				_hat("olivenoel")
				and not Zustand.ist("W3_FREUND_0815")
				and _einmal("W3_OEL_WARNUNG")
			):
				await _sag("W3_EING_PIX_0185")
				return true
			await _szene(
				[
					"W3_EING_MAX_0190",
					"W3_EING_HAU_0200",
					"W3_EING_HAU_0210",
					_hausmeister_rollt_los,
					"W3_EING_HAU_0220",
					"W3_EING_PIX_0230"
				]
			)
			while _hausmeister_rollt:
				await Spiel.get_tree().process_frame
			await _abgeben("telefonbuchseite")
			_loese("R8", ["W3_FREUND_0815"])
			_figuren_anwenden(R.current)
			return true
	return false


func gegenstand_kartenleser(_obj, iid) -> bool:
	if iid != "zugangskarte":
		return false
	if not Zustand.geloest("R8"):
		await _sag("W3_EING_HAU_0360")
		return true
	await _sag("W3_EING_MAX_0350")
	await _abgeben("zugangskarte")  # bleibt im Leser stecken
	Zustand.setze("W3_PANZERTUER_OFFEN")
	return true


func benutzen_datenanschluss(_obj, _x) -> bool:
	if not Zustand.ist("W3_PANZERTUER_OFFEN") or Zustand.geloest("R9a"):
		return false
	await _szene(["W3_EING_KAL_0380", "W3_EING_KAL_0390", "W3_EING_PIX_0400", "W3_EING_MAX_0410"])
	Zustand.loese("R9a")
	return true


func benutzen_panzertuer(obj, x) -> bool:
	if Zustand.ist("W3_PANZERTUER_OFFEN"):
		return await benutzen_datenanschluss(obj, x)
	return false


#endregion


#region Rätsel 12: Die vierte Zutat ################################################################
func gegenstand_herr_vier(_obj, iid) -> bool:
	const FALSCH := {
		"omas_kekse": "W3_SUPP_MAX_0170",
		"thunfischdose": "W3_SUPP_MAX_0180",
		"schmidts_akte": "W3_SUPP_VIE_0190"
	}
	if FALSCH.has(iid):
		await _sag(FALSCH[iid])
		return true
	if iid != "rezeptkarte" or Zustand.geloest("R12"):
		return false
	await _szene(
		[
			"W3_SUPP_MAX_0010",
			"W3_SUPP_VIE_0020",
			"W3_SUPP_VIE_0030",
			"W3_SUPP_VIE_0040",
			"W3_SUPP_MAX_0050",
			"W3_SUPP_VIE_0060",
			"W3_SUPP_PIX_0070",
			"W3_SUPP_VIE_0080",
			"W3_SUPP_PIX_0090",
			_schale_kommt,
			"W3_SUPP_VIE_0100",
			_schale_zu_max,
			"W3_SUPP_MAX_0110",
			"W3_SUPP_WEI_0120",
			_karte_kommt,
			"W3_SUPP_VIE_0130",
			_karte_zu_max
		]
	)
	await _abgeben("rezeptkarte")
	await _geben("zugangskarte")
	await _szene(["W3_SUPP_MAX_0140", "W3_SUPP_PIX_0150"])
	Zustand.loese("R12")
	return true


#endregion


#region Rätsel 9: Testkammern ######################################################################
func benutzen_portalgeraet_in_der_halterung(_obj, _x) -> bool:
	if _hat("portalgeraet") or Zustand.ist("W3_PORTAL_GENOMMEN"):
		return false
	Zustand.setze("W3_PORTAL_GENOMMEN")
	if R.current != null and R.current.has_method("geraet_nehmen"):
		await R.current.geraet_nehmen()
	await _sag("W3_KAM1_MAX_0080")
	await _geben("portalgeraet")
	return true


func benutzen_inventar_portalgeraet(_obj, _x) -> bool:
	if not _einmal("W3_PORTAL_BENUTZT"):
		return false
	await _szene(
		[
			"W3_KAM1_NAR_0090",
			_portal_auf,
			"W3_KAM1_OPA_0100",
			_portal_zu,
			"W3_KAM1_POR_0110",
			"W3_KAM1_MAX_0120",
			"W3_KAM1_PIX_0130",
			"W3_KAM1_MAX_0140",
			"W3_KAM1_MUT_0150"
		]
	)
	_portal_weg()
	if _einmal("W3_BERND_VORGESTELLT"):
		await _szene(
			[
				"W3_KAM1_MUT_0160",
				_bernd_schwebt_heran,
				"W3_KAM1_BER_0170",
				"W3_KAM1_MUT_0180",
				"W3_KAM1_MAX_0190",
				"W3_KAM1_PIX_0200"
			]
		)
	return true


func benutzen_bodenschalter(_obj, _x) -> bool:
	if Zustand.geloest("R9b"):
		return false
	if Zustand.ist("W3_MAX_SCHWER"):
		# R5-W3-07: Max steht schwer auf dem Schalter (hingegangen ist er schon), erst jetzt geht die Tür auf
		_loese("R9b")  # vorher: _bernd_zur_decke blendet Bernd nur nach R9b aus
		await _szene(
			[
				"W3_KAM1_NAR_0460",
				_bernd_zur_decke,
				"W3_KAM1_MAX_0470",
				"W3_KAM1_PIX_0480",
				"W3_KAM1_MUT_0490"
			]
		)
		return true
	if not Zustand.ist("W3_CODE_SICHT") or not Zustand.ist("W3_BERND_VORGESTELLT"):
		await _sag("W3_KAM1_MAX_0320")
		return true
	return await _code_sicht("bodenschalter")


func benutzen_laser(_obj, _x) -> bool:
	if Zustand.geloest("R9c") or not Zustand.ist("W3_CODE_SICHT"):
		return false
	return await _code_sicht("laser")


## Kritzelei: Max' Ansehen-Zeile, dann die Nahansicht mit Regel 3 (beim ersten Mal vorgelesen).
func ansehen_kritzelei(obj, _x) -> bool:
	if obj is Object:
		await obj.ansehen()
	var neu := not "kritzelei_kammer_2" in Zustand.nahansichten
	await Spiel.nahansicht_zeigen("kritzelei_kammer_2")
	Zustand.setze("W3_REGEL_3")
	if neu:
		await _szene(["W3_KAM2_MAX_0150", "W3_KAM2_PIX_0160"])
	return true


func ansehen_kritzelei_kammer_2(obj, x) -> bool:
	return await ansehen_kritzelei(obj, x)


#endregion


#region Rätsel 10 und 11: Kern #####################################################################
func _regeln() -> int:
	return ["W3_REGEL_1", "W3_REGEL_2", "W3_REGEL_3"].filter(func(r): return Zustand.ist(r)).size()


func benutzen_mutti(_obj, _x) -> bool:
	if _raum_id() != "kern":
		return await _mutti_kammer()
	if Zustand.geloest("R10"):
		await _sag("W3_KERN_MUT_0610")
		return true
	if _regeln() < 3:
		await _sag("W3_KERN_MAX_0340")
		# Regel 1 steht in der Akte, die Max schon trägt; nur Regel 2 liegt außerhalb des Labors
		# (Review 20.11., W3-R12-02: die alte Zeile schickte auch bei ungelesener Akte hinaus)
		var pixel := _regel_fehlt_zeile()
		if not pixel.is_empty():
			await _sag(pixel)
		return true
	await _paradoxon()
	return true


## Pixels Zeile, wenn Max M.U.T.T.I. mit zu wenigen Regeln anspricht: ungelesene Akte (Regel 1)
## vor dem Kochbuch (Regel 2); fehlt nur Regel 3 (Kritzelei im Labor), zeigt Pixel auf die
## Kammer mit dem Gekritzel (Prüffund 78).
func _regel_fehlt_zeile() -> String:
	if not Zustand.ist("W3_REGEL_1") and _hat("schmidts_akte"):
		return "W3_KERN_PIX_0355"
	if not Zustand.ist("W3_REGEL_1") or not Zustand.ist("W3_REGEL_2"):
		return "W3_KERN_PIX_0350"
	if not Zustand.ist("W3_REGEL_3"):
		return "W3_KERN_PIX_0357"
	return ""


func _paradoxon() -> void:
	_paradox_stufe = 0
	while true:
		var optionen := [
			"UI_W3_REGEL_1",
			"UI_W3_REGEL_2",
			"UI_W3_REGEL_3",
			"W3_KERN_MAX_0290",
			"W3_KERN_MAX_0310",
			"UI_W2_DOCH_NICHT"
		]
		var w := await Spiel.auswahl_gemischt(optionen, 0, 3)  # R5-W3-05: Regeln nicht in Lösungsreihenfolge
		if w < 0 or w == 5:
			return
		match w:
			0:
				if _paradox_stufe == 0:
					await _szene(["W3_KERN_MAX_0110", "W3_KERN_MUT_0120"])
					_paradox_stufe = 1
				elif _paradox_stufe == 2:
					await _szene(["W3_KERN_MAX_0270", "W3_KERN_MUT_0280"])
				else:
					await _szene(["W3_KERN_MAX_0110", "W3_KERN_MUT_0120"])
			1:
				if _paradox_stufe == 1:
					await _szene(["W3_KERN_MAX_0130", "W3_KERN_MUT_0140"])
					_paradox_stufe = 2
				else:
					await _szene(["W3_KERN_MAX_0230", "W3_KERN_MUT_0240"])
			2:
				if _paradox_stufe == 2:
					await _szene(
						[
							"W3_KERN_MAX_0150",
							"W3_KERN_MUT_0160",
							"W3_KERN_MUT_0170",
							"W3_KERN_MUT_0180",
							"W3_KERN_MAX_0190",
							"W3_KERN_MUT_0200",
							"W3_KERN_NAR_0210",
							_mutti_aus,
							"W3_KERN_PIX_0220"
						]
					)
					Zustand.loese("R10")
					await _loesung_b()
					return
				await _szene(["W3_KERN_MAX_0250", "W3_KERN_MUT_0260"])
			3:
				await _szene(["W3_KERN_MAX_0290", "W3_KERN_MUT_0300"])
			4:
				await _szene(["W3_KERN_MAX_0310", "W3_KERN_MUT_0320", "W3_KERN_PIX_0330"])


func benutzen_energiezelle(obj, _x) -> bool:
	if _raum_id() != "kern":
		return false
	if not Zustand.ist("W3_ZELLE_KALT"):
		if Zustand.geloest("R10") and await _code_sicht("energiezelle"):
			if not Zustand.ist("W3_ZELLE_KALT"):
				return true
		else:
			await _sag("W3_KERN_MAX_0420")
			return true
	# kalt: nehmen, Welt geschafft
	await Spiel.nehmen(obj, obj.bauplan())
	_loese("R11", ["W3_KEKSE_WARM"])
	await _szene(["W3_KERN_PIX_0510", "W3_KERN_PIX_0520", "W3_KERN_MAX_0530"])
	await _abschluss()
	return true


func gegenstand_energiezelle(_obj, iid) -> bool:
	if iid == "portalgeraet":
		await _sag("W3_KERN_MAX_0580")
		return true
	return false


func kombi_energiezelle_portalgeraet() -> bool:
	await _sag("W3_KERN_MAX_0580")
	return true


#endregion


#region Gesprächsanfänge, Kammer-Gags, Fehlkombinationen ############################################
## Erste Worte (Regie „Reden: …, erstes Mal“) und Bemerkungen zum Stand, bevor das Gespräch
## der Figur beginnt. Spielt nie selbst das Gespräch.
func _vor_gespraech(oid: String) -> void:
	match oid:
		"deckert":
			if Zustand.geloest("R1b"):
				if _einmal("W3_DECKERT_NACH_TEST"):
					await _sag("W3_TEST_DEC_0370")
			elif _einmal("W3_DECKERT_ERSTES_MAL"):
				await _szene(["W3_TEST_DEC_0010", "W3_TEST_DEC_0020", "W3_TEST_PIX_0030"])
			elif (
				not BEOBACHTUNG.values().any(func(b): return Zustand.ist(b))
				and _einmal("W3_DECKERT_SCHWEIGEN")
			):
				await _szene(["W3_TEST_MAX_0380", "W3_TEST_DEC_0390"])
		"herr_vier":
			if Zustand.geloest("R12"):
				if _einmal("W3_VIER_NACH_SUPPE"):
					await _sag("W3_SUPP_VIE_0160")
			elif _einmal("W3_VIER_ERSTES_MAL"):
				await _sag("W3_NUD_VIE_0010")
		"schmidt":
			if (
				_raum_id() == "stadtstrasse"
				and not Zustand.geloest("R5")
				and _einmal("W3_SCHMIDT_ERSTES_MAL")
			):
				await _szene(["W3_TUER_SCH_0010", "W3_TUER_SCH_0020"])
		"hausmeister":
			if _raum_id() != "laboreingang" or Zustand.geloest("R8"):
				return
			if _einmal("W3_HAUSMEISTER_ERSTES_MAL"):
				await _szene(["W3_EING_HAU_0010", "W3_EING_MAX_0020", "W3_EING_HAU_0030"])
			elif _einmal("W3_GEDANKENTRICK"):
				await _szene(["W3_EING_MAX_0160", "W3_EING_HAU_0170", "W3_EING_PIX_0180"])
		"kalle":
			if Zustand.geloest("R13") and _einmal("W3_KALLE_NEUER_KAFFEE"):
				await _sag("W3_PIEP_KAL_0280")


## Schmidt nach dem Tausch: vor der Tür stumm, im Büroturm die Kopie ohne Meinung.
func benutzen_schmidt(_obj, _x) -> bool:
	match _raum_id():
		"stadtstrasse":
			if Zustand.geloest("R5"):
				await _sag("W3_TUER_SCH_0220")
				return true
		"buero_50":
			if Zustand.geloest("R6a"):
				await _sag("W3_TURM_SCH_0560")
				if not Zustand.geloest("R7b") and _einmal("W3_SCHMIDT_TASSE_MIT"):
					await _sag("W3_TERM_SCH_0370")
				return true
	return false


## Die Tür vor dem Büroturm: zu, solange Schmidt redet; danach redet sie.
## In Kammer 3 hängt ihre Zeile davon ab, was schon getauscht ist („vor den Tauschen“, „nach beiden Tauschen“).
func benutzen_tuer(_obj, _x) -> bool:
	if _raum_id() == "testkammer_3":
		var fertig: Array = _tausch.get("geloest", [])
		if Zustand.geloest("R9d"):
			await _sag("W3_KAM3_TUR_0170")
		else:
			await _sag("W3_KAM3_MAX_0055" if "tuer" in fertig else "W3_KAM3_MAX_0060")
		return true
	if _raum_id() != "stadtstrasse":
		return false
	await _sag("W3_TUER_TUR_0240" if Zustand.geloest("R5") else "W3_TUER_MAX_0140")
	return true


## In der Apothekengasse begrüßt er Max einmal mit seiner eigenen Zeile, dann öffnet sich das Gespräch (B60).
func benutzen_morphaeus(_obj, _x) -> bool:
	if _raum_id() == "apothekengasse" and _einmal("W3_MORPHAEUS_GASSE"):
		await _sag("W3_APO_MOR_0300")
	return false


func benutzen_rebell(_obj, _x) -> bool:
	await _sag("W3_BAS_REL_0850")
	return true


func benutzen_rebellin(_obj, _x) -> bool:
	await _sag("W3_BAS_REB_0860")
	return true


func benutzen_piepsi(_obj, _x) -> bool:
	if not Zustand.geloest("R13"):
		return false
	await _sag("W3_PIEP_PIE_0240")
	if _einmal("W3_PIEPSI_UEBERSETZT"):
		await _sag("W3_PIEP_PIX_0250")
	return true


## M.U.T.T.I. aus dem Lautsprecher in den Kammern: der Kuchen ist immer woanders.
func _mutti_kammer() -> bool:
	match _raum_id():
		"testkammer_1":
			if Zustand.geloest("R9b"):
				await _szene(["W3_KAM1_MAX_0500", "W3_KAM1_MUT_0510", "W3_KAM1_MAX_0520"])
				return true
		"testkammer_2":
			await _szene(["W3_KAM2_MAX_0260", "W3_KAM2_MUT_0270"])
			return true
		"testkammer_3":
			if not Zustand.geloest("R9d"):
				await _szene(["W3_KAM3_MAX_0300", "W3_KAM3_MUT_0310"])
				return true
	return false


## Kammer 2 verlassen, nachdem der Laser quietscht: M.U.T.T.I. lobt, Max fragt doch.
## Solange der Laser tödlich ist, sagt Max, warum nicht (R5-W3-16).
func ausgang_ausgang_testkammer_3(_obj, _x) -> bool:
	if _raum_id() == "testkammer_2" and not Zustand.geloest("R9c"):
		await _sag("W3_KAM2_MAX_0030")
		return true
	if _raum_id() == "testkammer_2" and Zustand.geloest("R9c") and _einmal("W3_KAM2_VERLASSEN"):
		await _szene(["W3_KAM2_MUT_0250", "W3_KAM2_MAX_0260", "W3_KAM2_MUT_0270"])
		if _hat("gummihuhn"):
			await _sag("W3_KAM2_MAX_0130")
	return false


## Kammer 3 verlassen: M.U.T.T.I. merkt, dass ihr Lautsprecher-Tausch mit dem Raum endet.
## Vor der Lösung: eigene Zeile statt Ersatzzeile (R5-W3-16).
func ausgang_ausgang_kern(_obj, _x) -> bool:
	if _raum_id() == "testkammer_3" and not Zustand.geloest("R9d"):
		var geloest: Array = _tausch.get("geloest", [])
		await _sag(
			(
				"W3_KAM3_MAX_0345"
				if "bernd" in geloest
				else "W3_KAM3_MAX_0055" if "tuer" in geloest else "W3_KAM3_MAX_0060"
			)
		)
		return true
	if _raum_id() == "testkammer_3" and Zustand.geloest("R9d") and _einmal("W3_KAM3_VERLASSEN"):
		await _sag("W3_KAM3_MUT_0180")
	return false


func gegenstand_bernd(_obj, iid) -> bool:
	if iid != "thunfischdose":
		return false
	await _sag("W3_KAM1_MAX_0590")
	if Zustand.ist("W3_PIXEL_AUF_LEITUNG"):
		await _sag("W3_KAM1_PIX_0600")
	return true


## Im Kern mit Code-Sicht: beim zweiten Blick auf die Kekse die Ersatzpointe.
func ansehen_inventar_omas_kekse(_obj, _x) -> bool:
	if _raum_id() != "kern" or Zustand.ist("W3_ZELLE_KALT") or not Zustand.geloest("R10"):
		return false
	if _einmal("W3_KEKSE_IM_KERN_1"):
		return false
	if _einmal("W3_KEKSE_IM_KERN_2"):
		await _sag("W3_KERN_MAX_0590")
		return true
	return false


func kombi_kochloeffel_portalgeraet() -> bool:
	await _sag("W3_KAM1_MAX_0610")
	return true


## Telefonbuch in der Zelle: Ansehen, dann die Seite mit den 47 Konners (Nahansicht).
func ansehen_telefonbuch_in_der_zelle(obj, _x) -> bool:
	if obj is Object:
		await obj.ansehen()
	await Spiel.nahansicht_zeigen("telefonbuchseite")
	await _sag("W3_STR_MAX_0070")
	Zustand.setze("W3_TELEFONBUCH_GELESEN")
	return true


## R5-W3-23 (Sebastian, 03.12.2026): Benutzen des Telefonbuchs nimmt die Seite, wie der Klick aufs
## Eselsohr. Wer das Buch nie angesehen hat, sieht vorher die Seite mit den Konners (0070).
func benutzen_telefonbuch_in_der_zelle(_obj, _x) -> bool:
	var seite: Node = (
		R.current.get_prop("Telefonbuchseite") if is_instance_valid(R.current) else null
	)
	if not is_instance_valid(seite) or not seite.visible:
		return false
	if _einmal("W3_TELEFONBUCH_GELESEN"):
		await Spiel.hingehen(seite)
		await Spiel.nahansicht_zeigen("telefonbuchseite")
		await _sag("W3_STR_MAX_0070")
	await Spiel.nehmen(seite, seite.bauplan())
	return true


## Die Morse-Tabelle als Nahansicht (N05), danach Max' Ansehen-Zeile (Review 20.11., W3-N-01)
func ansehen_inventar_morse_tabelle(_obj, _x) -> bool:
	await Spiel.nahansicht_zeigen("morse_tabelle")
	return false


func ansehen_inventar_telefonbuchseite(_obj, _x) -> bool:
	await Spiel.nahansicht_zeigen("telefonbuchseite")
	return false


#endregion

#region Bild-Pointen und Bewegungen (Review 20.11., AP-05) ############################################
## Gebaute Bildfolgen und Varianten an ihre Ereignisse gehängt (W3-07, W3-10, W3-17, W3-R08-03, W3-R09-02,
## W3-R12-01). Alles hier ist Darstellung: Im Testmodus und beim Überspringen (CQFigur.gesten_aus()) passiert
## nichts außer dem Aufräumen, die Regeln bleiben, wie sie waren.
const AMBIENTE := "res://grafik/ambiente/"
var _aus_der_kapsel := false
var _hologramm_laeuft := false
var _klon_unterwegs := false
var _hausmeister_rollt := false
var _traum: Node2D = null
var _traum_vorher := {}
var _ente: Node2D = null
var _portal: Sprite2D = null
var _faecher: Sprite2D = null
var _hologramm: Sprite2D = null
var _hologramm_flackern: Tween = null


## Figur sn auf eine Bildvariante setzen (leer = ihr normales Blatt), nur wenn sie im Raum steht.
func _variante(sn: String, variante: String) -> void:
	var c = C.get_character(sn)
	if not c is CQFigur or not c.is_inside_tree():
		return
	var soll := variante if variante != c.objekt_id() else ""
	if c.grafik_variante != soll:
		c.grafik_laden(soll)


## Bildfolge als Sprite in Props des Raums (nach baseline sortiert wie die Ambiente-Effekte), Fußpunkt unten
## in der Mitte; baseline < 0: der Fußpunkt.
func _bild_sprite(
	pfad: String, bilder: int, fuss: Vector2, baseline := -1.0, eltern: Node = null
) -> Sprite2D:
	var sp := Sprite2D.new()
	sp.texture = load(pfad)
	sp.hframes = maxi(1, bilder)
	sp.centered = false
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var w := sp.texture.get_width() / float(sp.hframes)
	var h := float(sp.texture.get_height())
	var basis := baseline if baseline >= 0.0 else fuss.y
	sp.position = Vector2(roundf(fuss.x), basis)
	sp.offset = Vector2(-roundf(w / 2.0), roundf(fuss.y - basis) - h)
	(eltern if eltern else R.current.get_node("Props")).add_child(sp)
	return sp


## Bilder von bis bis (einschließlich) einmal abspielen.
func _bilder_spielen(sp: Sprite2D, von: int, bis: int, fps: float) -> void:
	if not is_instance_valid(sp):
		return
	var t := sp.create_tween()
	t.tween_method(
		func(f: float) -> void:
			if is_instance_valid(sp):
				sp.frame = clampi(int(f), von, bis),
		float(von),
		float(bis) + 0.999,
		(bis - von + 1) / fps
	)
	await t.finished


## Gemalte Bildfolge einmal im Raum. halten: das letzte Bild bleibt stehen (das Sprite kommt zurück).
func _bildfolge(
	pfad: String, bilder: int, fuss: Vector2, fps := 9.0, baseline := -1.0, halten := false
) -> Sprite2D:
	if (
		CQFigur.gesten_aus()
		or not is_instance_valid(R.current)
		or not R.current.has_node("Props")
		or not ResourceLoader.exists(pfad)
	):
		return null
	var sp := _bild_sprite(pfad, bilder, fuss, baseline)
	await _bilder_spielen(sp, 0, bilder - 1, fps)
	if halten:
		return sp
	if is_instance_valid(sp):
		sp.queue_free()
	return null


## Schleife (Hologramm, Hausmeister rollt): läuft, bis das Sprite weg ist.
func _schleife(sp: Sprite2D, fps: float) -> void:
	var t := sp.create_tween().set_loops()
	t.tween_method(
		func(f: float) -> void:
			if is_instance_valid(sp):
				sp.frame = int(f) % sp.hframes,
		0.0,
		float(sp.hframes) - 0.001,
		sp.hframes / fps
	)


## Linke obere Ecke des sichtbaren Bildausschnitts in Raumkoordinaten (breite Räume scrollen).
func _bild_ecke() -> Vector2:
	return R.current.get_viewport().get_canvas_transform().affine_inverse() * Vector2.ZERO


# --- Blaue Pastille: Opas Wohnzimmer als Traumbild, Pixel ohrfeigt Max wach (W3-07, SOFA 0480 bis 0560) ---
const TRAUM_BILD := AMBIENTE + "w3_sofa_traum.png"
const TRAUM_PIXEL := Vector2(40, 332)  # links vom Kopf auf dem Sofa (Bild 640×360)
const TRAUM_PIXEL_SKALA := 1.8  # Max liegt dort in doppelter Größe


func _sofa_traum_an() -> void:
	if CQFigur.gesten_aus() or not ResourceLoader.exists(TRAUM_BILD) or is_instance_valid(_traum):
		return
	_traum = Node2D.new()
	_traum.z_index = 100
	_traum.position = _bild_ecke().round()
	var bild := Sprite2D.new()
	bild.texture = load(TRAUM_BILD)
	bild.centered = false
	bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_traum.add_child(bild)
	_traum.modulate.a = 0.0
	R.current.add_child(_traum)  # Max bleibt stehen (sonst fährt die Kamera mit); seine Blasen kommen von dort
	var t := _traum.create_tween()
	t.tween_property(_traum, "modulate:a", 1.0, 0.8)  # „Bildschirm wird weich und warm“
	await t.finished


## Pixel springt von links ins Traumbild (die Ohrfeigen spielt die Tabelle ZEILE an 0520 und 0540).
func _sofa_pixel_springt() -> void:
	var px = C.get_character("Pixel")
	if not is_instance_valid(_traum) or not px is CQFigur or not px.is_inside_tree():
		return
	_traum_vorher["pixel"] = [
		px.get_parent(), px.position, px.scale, px.z_index, px.scaling_region, px.default_scale
	]
	px.reparent(_traum, false)
	px.scaling_region = {}  # sonst setzt Popochiu die Größe aus der Tiefe der Gasse zurück
	px.default_scale = Vector2.ONE * TRAUM_PIXEL_SKALA
	px.scale = Vector2.ONE * TRAUM_PIXEL_SKALA
	px.position = TRAUM_PIXEL + Vector2(-90, 8)
	px.sync_buffered_position()
	await px.springen_zu(TRAUM_PIXEL, 40.0, 0.45)
	px.schauen_zu(px.global_position.x + 10.0)


## „Bild flackert“ (nach 0550): das Traumbild flackert weg, zurück in der Gasse.
func _sofa_traum_aus() -> void:
	if is_instance_valid(_traum) and not CQFigur.gesten_aus():
		var t := _traum.create_tween()
		for a in [0.3, 1.0, 0.15, 0.8, 0.0]:
			t.tween_property(_traum, "modulate:a", a, 0.09)
		await t.finished
	_sofa_traum_weg()


func _sofa_traum_weg() -> void:
	if _traum_vorher.has("pixel"):
		var px = C.get_character("Pixel")
		var v: Array = _traum_vorher["pixel"]
		if is_instance_valid(px) and is_instance_valid(v[0]):
			px.reparent(v[0], false)
			px.position = v[1]
			px.default_scale = v[5]
			px.scaling_region = v[4]
			px.scale = v[2]
			px.z_index = v[3]
			px.sync_buffered_position()
			px.update_scale()
	_traum_vorher.clear()
	if is_instance_valid(_traum):
		_traum.queue_free()
	_traum = null


# --- Fächer des Automaten öffnen sich (AUT_0130, W3-B33); ab R3a zeigt der Hintergrund sie offen ---
func _faecher_auf() -> void:
	_faecher = await _bildfolge(
		AMBIENTE + "w3_faecher_oeffnen_v02.png", 6, Vector2(641, 254), 8.0, 298.0, true
	)


func _faecher_weg() -> void:
	if not is_instance_valid(_faecher):
		return
	var sp := _faecher
	_faecher = null
	# erst nach dem Wechsel des Hintergrunds (CQRaum._process) weg, sonst blitzt das geschlossene Bild auf
	for i in 3:
		await Spiel.get_tree().process_frame
	if is_instance_valid(sp):
		sp.queue_free()


# --- M.U.T.T.I. fährt herunter und bleibt aus (W3-R12-01): Geste an NAR_0210 (bleibt), danach die Variante ---
func _mutti_aus() -> void:
	_variante("Mutti", "mutti_aus")


# --- Schmidt nimmt die Brille ab und behält sie ab (W3-R08-03) ---
func _schmidt_ohne_brille() -> void:
	_variante("Schmidt", "schmidt_ohne_brille")


# --- Büro 50: Schmidt kopiert sich (TURM_SCH_0030, W3-B10), die Kopie geht an ihren Platz im Flur (W3-17) ---
const KOPIE_FUSS := Vector2(336, 318)  # wie tools/grafik_w3/effekte_raum_v02.py
## Tempo der Gänge der Nebenfiguren bei Größe 1; mal Größe, damit die Füße nicht rutschen (W3-17, AN-09)
const GANG_TEMPO := {"Klon": 72.0, "Morphaeus": 80.0}


func _gang_tempo(c: Node2D) -> float:
	return float(GANG_TEMPO.get(c.script_name, 80.0)) * absf(c.scale.x)


func _kopie_steigt_aus() -> void:
	var raum: CQRaum = R.current
	if raum.has_character("Klon"):
		return
	var ziel := raum.get_marker_position("Klon") if raum.has_marker("Klon") else Vector2(600, 282)
	var sp := await _bildfolge(
		AMBIENTE + "w3_kopieren_v02.png", 8, Vector2(379, 320), 9.0, KOPIE_FUSS.y, true
	)
	if sp == null:
		Spiel.figur_hier("Klon", true, ziel)
		return
	Spiel.figur_hier("Klon", true, KOPIE_FUSS)
	var k = C.get_character("Klon")
	await Spiel.get_tree().process_frame  # Größe aus der Tiefe, dann erst das Bild der Folge weg
	sp.queue_free()
	if k is CQFigur:
		k.laufen_zu(ziel, _gang_tempo(k))


# --- Büro 50: „Mittagspause“, der Klon geht zur Treppe und steigt in die Decke (TURM_KLO_0400/0410, W3-17) ---
# Eine Stufe ist 12 px tief und 18 px hoch. „treppe“ macht zwei Tritte in 0,88 s: sechs Stufen in 2,64 s.
const TREPPE_UNTEN := Vector2(1020, 303)
const TREPPE_OBEN := Vector2(1094, 195)
const TREPPE_DAUER := 2.64


## „alle heben ein Bein mit rosa Hausschuh“: der Klon mit Schmidt (dessen Geste steht in der Tabelle ZEILE)
func _klon_hausschuh() -> void:
	var k = C.get_character("Klon")
	if k is CQFigur and k.is_inside_tree():
		k.geste("hausschuh", false)


func _klon_geht_ab() -> void:
	var k = C.get_character("Klon")
	if CQFigur.gesten_aus() or not k is CQFigur or not k.is_inside_tree():
		return
	_klon_unterwegs = true
	_klon_weg(k)


func _klon_weg(k: CQFigur) -> void:
	await k.laufen_zu(TREPPE_UNTEN, _gang_tempo(k))
	if is_instance_valid(k) and k.is_inside_tree():
		k.schauen_zu(TREPPE_OBEN.x)
		if k.hat_animation("treppe"):
			(k.get_node("AnimationPlayer") as AnimationPlayer).play("treppe")
		# Auf der Treppe bleibt er gleich groß, sonst schrumpft er mit der Raumtiefe
		var groesse: Vector2 = k.default_scale
		k.default_scale = k.scale
		k.ignore_region_scaling = true
		var steigen := func(pos: Vector2) -> void:
			k.position = pos
			k.sync_buffered_position()
		var t := k.create_tween().set_parallel()
		t.tween_method(steigen, k.position, TREPPE_OBEN, TREPPE_DAUER)
		t.tween_property(k, "modulate:a", 0.0, 0.8).set_delay(TREPPE_DAUER - 0.8)
		await t.finished
		if is_instance_valid(k):
			Spiel.figur_hier("Klon", false)
			k.modulate.a = 1.0
			k.default_scale = groesse
			k.ignore_region_scaling = false
	_klon_unterwegs = false


# --- Nudelbude: Morphäus wartet im Schatten an der Säule und tritt bei 0350 heraus (W3-17) ---
const MOR_SCHATTEN := Vector2(356, 292)
const MOR_VORN := Vector2(410, 302)


func _morphaeus_im_schatten() -> void:
	if CQFigur.gesten_aus() or R.current.has_character("Morphaeus"):
		return
	Spiel.figur_hier("Morphaeus", true, MOR_SCHATTEN)
	var m = C.get_character("Morphaeus")
	m.modulate.a = 0.35
	m.clickable = false
	if is_instance_valid(C.Max):
		m.schauen_zu(C.Max.position.x)


func _morphaeus_tritt_vor() -> void:
	if CQFigur.gesten_aus():
		return
	if not R.current.has_character("Morphaeus"):
		_morphaeus_im_schatten()
	var m = C.get_character("Morphaeus")
	if not m is CQFigur:
		return
	var t := m.create_tween()
	t.tween_property(m, "modulate:a", 1.0, 1.0)
	await m.laufen_zu(MOR_VORN, _gang_tempo(m))
	m.clickable = true
	if is_instance_valid(C.Max):
		m.schauen_zu(C.Max.position.x)


func _morphaeus_weg() -> void:
	var m = C.get_character("Morphaeus")
	if is_instance_valid(m) and R.current.has_character("Morphaeus") and not Zustand.geloest("R2"):
		Spiel.figur_hier("Morphaeus", false)
		m.modulate.a = 1.0
		m.clickable = true


# --- Laboreingang: Modell 08/15 rollt los, Richtung Straße (EING_HAU_0210/0220, W3-B30) ---
const ROLLEN_ZIEL_X := -80.0


func _hausmeister_rollt_los() -> void:
	var h = C.get_character("Hausmeister")
	if CQFigur.gesten_aus() or not h is CQFigur or not h.is_inside_tree():
		return
	_hausmeister_rollt = true
	_rollen(h)


func _rollen(h: CQFigur) -> void:
	var sp := _bild_sprite(AMBIENTE + "w3_hausmeister_rollen.png", 6, h.position, h.position.y)
	sp.scale = Vector2(absf(h.scale.x), h.scale.y)
	sp.flip_h = true  # das Bild schaut nach rechts, er rollt nach links hinaus
	sp.modulate = h.modulate
	_schleife(sp, 9.0)
	h.get_node("Sprite2D").visible = false  # die Figur bleibt für die Blase (0220 im Abgehen)
	var dauer := absf(h.position.x - ROLLEN_ZIEL_X) / 75.0
	# R5-AN-65: Steht Max auf dem Weg, rollt er hinter ihm vorbei statt durch ihn hindurch
	var start := h.position
	var bahn_y := start.y
	if (
		is_instance_valid(C.Max)
		and C.Max.is_inside_tree()
		and C.Max.position.x < start.x
		and absf(C.Max.position.y - start.y) < 24.0
	):
		bahn_y = maxf(C.Max.position.y - 18.0, 292.0)
	var t := h.create_tween()
	t.tween_method(
		func(x: float) -> void:
			var y := lerpf(start.y, bahn_y, clampf((start.x - x) / 40.0, 0.0, 1.0))
			if is_instance_valid(h):
				h.position = Vector2(x, y)
			if is_instance_valid(sp):
				sp.position = Vector2(roundf(x), roundf(y))
				sp.modulate.a = clampf((x - ROLLEN_ZIEL_X) / 60.0, 0.0, 1.0),
		h.position.x,
		ROLLEN_ZIEL_X,
		dauer
	)
	await t.finished
	if is_instance_valid(sp):
		sp.queue_free()
	if is_instance_valid(h):
		h.get_node("Sprite2D").visible = true
	_hausmeister_rollt = false


## Rechts neben dem Tisch: Von hier reicht Pixels Pfote bis zur Tasse; vorn vor dem Tisch blieb sie unter der
## Platte (Runde 9, B52)
const TASSE_GEHE := Vector2(1106, 302)
const TASSE_KIPPT := preload("res://grafik/props/kaffeetasse_kippt.png")
const TASSE_LIEGT := preload("res://grafik/props/kaffeetasse_liegt.png")
const TISCH_LEER := preload("res://grafik/hintergruende/w3_bg_widerstandsbasis_kaffee_v02.png")


func _pixel_an_den_tisch() -> void:
	var pix := C.get_character("Pixel") as CQFigur
	if (
		Spiel.testmodus
		or pix == null
		or not pix.is_inside_tree()
		or pix.position.distance_to(TASSE_GEHE) < 30.0
	):
		return
	await pix.laufen_zu(TASSE_GEHE, 120.0)
	pix.schauen_zu(TASSE_GEHE.x - 20.0)


## Schalter W3_KAFFEE wechselt den Hintergrund auf „Kaffee am Boden“ (Layout hintergrund_nach); das
## alte Bild blendet darüber aus, statt hart zu springen.
func _kaffee_kippt() -> void:
	# Runde 9 (B52): Die Tasse kippte ohne Pixels Zutun. Jetzt schlägt er in dem Moment zu, in dem sie fällt.
	var pix := C.get_character("Pixel") as CQFigur
	if not CQFigur.gesten_aus() and pix and pix.is_inside_tree() and pix.hat_animation("tasse"):
		pix.geste("tasse", false)
		await E.wait(pix.bild_zeit("tasse", 11))
		await _tasse_faellt(pix)
	_hintergrund_blende("W3_KAFFEE", 0.4)


## Die Tasse fällt sichtbar vom Tisch, statt nur auszublenden. Gemalt ist sie im Raumbild, darum deckt ein Stück
## vom Bild „Kaffee am Boden“ sie ab. Sie bleibt genau dort liegen, wo sie in diesem Bild gemalt ist.
func _tasse_faellt(pix: CQFigur) -> void:
	var raum := R.current
	if (
		not is_instance_valid(raum)
		or Spiel.testmodus
		or E.cutscene_skipped
		or Zustand.ist("W3_KAFFEE")
	):
		return
	var bg := raum.get_node("Props/Background") as Node2D
	var leer := Sprite2D.new()
	leer.texture = TISCH_LEER
	leer.centered = false
	leer.region_enabled = true
	leer.region_rect = Rect2(1048, 214, 38, 28)
	leer.position = leer.region_rect.position
	leer.z_index = bg.z_index
	bg.add_sibling(leer)
	var tasse := Sprite2D.new()
	tasse.texture = TASSE_KIPPT
	tasse.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	tasse.position = Vector2(1070, 230)
	tasse.z_index = pix.z_index - 1
	raum.add_child(tasse)
	var t := tasse.create_tween()
	t.tween_property(tasse, "rotation", -0.6, 0.12).set_ease(Tween.EASE_IN).set_trans(
		Tween.TRANS_QUAD
	)
	t.parallel().tween_property(tasse, "position", Vector2(1064, 232), 0.12)
	t.tween_property(tasse, "position", Vector2(1062, 303), 0.3).set_ease(Tween.EASE_IN).set_trans(
		Tween.TRANS_QUAD
	)
	t.parallel().tween_property(tasse, "rotation", -PI / 2.0, 0.3)
	t.tween_callback(
		func() -> void:
			tasse.texture = TASSE_LIEGT
			tasse.rotation = 0.0
	)
	t.tween_property(tasse, "position:y", 298.0, 0.07).set_ease(Tween.EASE_OUT).set_trans(
		Tween.TRANS_QUAD
	)
	t.tween_property(tasse, "position:y", 303.0, 0.07).set_ease(Tween.EASE_IN).set_trans(
		Tween.TRANS_QUAD
	)
	t.tween_interval(0.6)
	t.tween_callback(leer.queue_free)
	t.tween_callback(tasse.queue_free)
	await E.wait(0.42)


## Setzt einen Schalter, der über „hintergrund_nach“ das Raumbild wechselt, und blendet das alte Bild
## darüber weich aus (R5-W3-24, R5-AN-71: Wirkung mit dem Text statt harter Wechsel danach).
func _hintergrund_blende(schalter: String, dauer := 1.2) -> void:
	var raum := R.current
	if (
		is_instance_valid(raum)
		and raum.has_node("Props/Background")
		and not Spiel.testmodus
		and not E.cutscene_skipped
	):
		var bg: Node = raum.get_node("Props/Background")
		var alt := bg.duplicate(0) as CanvasItem
		if alt:
			bg.get_parent().add_child(alt)
			bg.get_parent().move_child(alt, bg.get_index() + 1)
			var t := alt.create_tween()
			t.tween_property(alt, "modulate:a", 0.0, dauer)
			t.tween_callback(alt.queue_free)
	Zustand.setze(schalter)


# --- Basis, R13: Piepsi spielt Opas Hologramm ab (PIEP_PIE_0100 bis OPA_0130, W3-07) ---
func _hologramm_an() -> void:
	var p = C.get_character("Piepsi")
	if CQFigur.gesten_aus() or not is_instance_valid(p) or not p.is_inside_tree():
		return
	var oben: Vector2 = p.position + Vector2(0, -58.0 * absf(p.scale.y))  # Projektor oben auf Piepsi
	_hologramm = _bild_sprite(AMBIENTE + "w3_hologramm.png", 6, oben + Vector2(0, 4), oben.y - 2.0)
	_hologramm.modulate.a = 0.0
	_schleife(_hologramm, 9.0)
	var t := _hologramm.create_tween()
	t.tween_property(_hologramm, "modulate:a", 0.75, 0.5)
	await t.finished
	_hologramm_laeuft = true
	Spiel.figur_hier("Opa", true, oben)
	var o = C.get_character("Opa")
	if o is CQFigur:
		o.grafik_laden("opa_hologramm")
		o.clickable = false
		_hologramm_flackern = o.create_tween().set_loops()  # blau, flackernd
		for a in [0.85, 0.55, 0.8, 0.7]:
			_hologramm_flackern.tween_property(o, "modulate:a", a, 0.12)


func _hologramm_aus() -> void:
	var o = C.get_character("Opa")
	if _hologramm_flackern and _hologramm_flackern.is_valid():
		_hologramm_flackern.kill()  # Opa ist eine Figur für alle Welten: sein Flackern darf nicht bleiben
	_hologramm_flackern = null
	if _hologramm_laeuft and is_instance_valid(o):
		_hologramm_laeuft = false
		Spiel.figur_hier("Opa", false)
		o.grafik_laden("")
		o.modulate.a = 1.0
		o.clickable = true
	_hologramm_laeuft = false
	if is_instance_valid(_hologramm):
		var sp := _hologramm
		_hologramm = null
		var t := sp.create_tween()
		t.tween_property(sp, "modulate:a", 0.0, 0.3)  # „Aufnahme bricht ab, Rauschen“
		t.tween_callback(sp.queue_free)


# --- Kammer 1: Portal zu Opas Wohnzimmer, eine Sekunde (KAM1_NAR_0090 bis POR_0110, W3-B12) ---
func _portal_auf() -> void:
	if CQFigur.gesten_aus() or not is_instance_valid(C.Max):
		return
	var x: float = C.Max.position.x + (110.0 if C.Max.position.x < 320.0 else -110.0)
	x = clampf(x, 215.0, 345.0)  # auf den Wandplatten
	C.Max.schauen_zu(x)
	_portal = _bild_sprite(AMBIENTE + "w3_portal.png", 8, Vector2(x, 262), 270.0)
	_portal.frame = 0
	await _bilder_spielen(_portal, 0, 3, 9.0)


func _portal_zu() -> void:
	if is_instance_valid(_portal):
		_portal_schliessen(_portal)  # schließt sich während der Batteriewarnung
	_portal = null


func _portal_schliessen(sp: Sprite2D) -> void:
	await _bilder_spielen(sp, 4, 7, 9.0)
	if is_instance_valid(sp):
		sp.queue_free()


func _portal_weg() -> void:
	if is_instance_valid(_portal):
		_portal.queue_free()
	_portal = null


# --- Kammer 1: Bernd schwebt heran (KAM1_BER_0170) und nach dem Tausch beleidigt zur Decke (NAR_0460) ---
func _bernd_schwebt_heran() -> void:
	var b = C.get_character("Bernd")
	if (
		CQFigur.gesten_aus()
		or not b is CQFigur
		or not b.is_inside_tree()
		or not is_instance_valid(C.Max)
	):
		return
	var richtung := signf(C.Max.position.x - b.position.x)
	var ziel: Vector2 = b.position + Vector2(30.0 * richtung, 0)
	b.schauen_zu(C.Max.position.x)
	var t := b.create_tween()
	t.tween_property(b, "position", ziel + Vector2(0, -6), 0.6).set_trans(Tween.TRANS_SINE)
	t.tween_property(b, "position", ziel, 0.4).set_trans(Tween.TRANS_SINE)
	await t.finished


func _bernd_zur_decke() -> void:
	var b = C.get_character("Bernd")
	if CQFigur.gesten_aus() or not b is CQFigur or not b.is_inside_tree():
		return
	var t := b.create_tween().set_parallel()
	t.tween_property(b, "position:y", b.position.y - 140.0, 2.2).set_trans(Tween.TRANS_SINE)
	t.tween_property(b, "modulate:a", 0.0, 2.2).set_ease(Tween.EASE_IN)
	t.chain().tween_callback(
		func() -> void:
			if is_instance_valid(b) and R.current.has_character("Bernd") and Zustand.geloest("R9b"):
				Spiel.figur_hier("Bernd", false)
			b.modulate.a = 1.0
	)


# --- Kammer 2 und 3 (R5-AN-71) ---
## Max geht durch den matten Laser zur Tür nach Kammer 3, während er es sagt.
func _max_durch_den_laser() -> void:
	if CQFigur.gesten_aus() or not C.Max is CQFigur or not C.Max.is_inside_tree():
		return
	(C.Max as CQFigur).laufen_zu(Vector2(598, 304), 80.0)  # hinter dem Lasertor (x 455 bis 570)


## Bernd steigt mit „davonschweben“ aus dem Spalt, das Huhn plumpst zu Boden und bleibt dort liegen
## (Vordergrund „huhn“ mit dem Schalter W3_KAM3_HUHN).
func _bernd_schwebt_davon() -> void:
	var b = C.get_character("Bernd")
	if CQFigur.gesten_aus() or not b is CQFigur or not b.is_inside_tree():
		Zustand.setze("W3_KAM3_HUHN")
		return
	var start: Vector2 = b.position
	(b as CQFigur).geste("davonschweben", false, CQFigur.GESTE_HALTEN)
	var t := b.create_tween().set_parallel()
	t.tween_property(b, "position:y", start.y - 150.0, 2.4).set_trans(Tween.TRANS_SINE).set_ease(
		Tween.EASE_IN
	)
	t.tween_property(b, "modulate:a", 0.0, 2.4).set_ease(Tween.EASE_IN)
	t.chain().tween_callback(
		func() -> void:
			if is_instance_valid(b):
				b.visible = false
				b.modulate.a = 1.0
				b.position = start
				if b.has_method("sync_buffered_position"):
					b.sync_buffered_position()
	)
	_huhn_faellt(start)


func _huhn_faellt(bernd_pos: Vector2) -> void:
	var pfad := "res://grafik/props/gummihuhn.png"
	if not ResourceLoader.exists(pfad):
		Zustand.setze("W3_KAM3_HUHN")
		return
	var h := Sprite2D.new()
	h.texture = load(pfad)
	h.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	h.position = bernd_pos + Vector2(-10, -60)
	h.z_index = 5
	R.current.add_child(h)
	var t := h.create_tween()
	(
		t
		. tween_property(h, "position", Vector2(HUHN_BODEN.x, HUHN_BODEN.y - 9.0), 0.45)
		. set_ease(Tween.EASE_IN)
		. set_trans(Tween.TRANS_QUAD)
	)
	t.tween_property(h, "position:y", HUHN_BODEN.y - 14.0, 0.1)  # kleiner Hüpfer, es quietscht
	t.tween_property(h, "position:y", HUHN_BODEN.y - 9.0, 0.1)
	await t.finished
	Zustand.setze("W3_KAM3_HUHN")
	await Spiel.get_tree().process_frame
	if is_instance_valid(h):
		h.queue_free()


const HUHN_BODEN := Vector2(458, 306)  # Fußpunkt, wie Vordergrund „huhn“ in tools/layout/welt-3.yaml

# --- Basis, R7b: falsches Kabel, drüben im Büroturm ist Max kurz eine Ente (TERM_MAX_0260, W3-B11/B45) ---
## Bild im Bild oben rechts: Ausschnitt des Büros am Terminal, Max verwandelt sich mit dem Code-Glitch.
const ENTE_AUSSCHNITT := Rect2(760, 140, 270, 190)
const ENTE_FUSS := Vector2(110, 180)  # im Ausschnitt
const ENTE_SKALA := 0.6


func _figur_bild(id: String, anim: String) -> Dictionary:
	var pfad := "res://daten/figuren/%s.json" % id
	if (
		not FileAccess.file_exists(pfad)
		or not ResourceLoader.exists("res://grafik/figuren/%s.png" % id)
	):
		return {}
	var d: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(pfad))
	if not d.animationen.has(anim):
		return {}
	var a: Dictionary = d.animationen[anim]
	var gesamt := 0
	for e: Dictionary in d.animationen.values():
		gesamt = maxi(gesamt, int(e.von) + int(e.bilder))
	var folge: Array = a.get("folge", range(int(a.bilder)))
	return {
		"tex": load("res://grafik/figuren/%s.png" % id),
		"spalten": int(d.get("spalten", gesamt)),
		"gesamt": gesamt,
		"h": float(d.bild[1]),
		"bilder": folge.map(func(i): return int(a.von) + int(i)),
		"ms": float(a.ms)
	}


func _figur_sprite(info: Dictionary, fuss: Vector2) -> Sprite2D:
	var sp := Sprite2D.new()
	sp.texture = info.tex
	sp.hframes = info.spalten
	sp.vframes = ceili(float(info.gesamt) / info.spalten)
	sp.frame = info.bilder[0]
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.offset = Vector2(0, -info.h / 2.0)
	sp.position = fuss
	return sp


func _ente_an() -> void:
	if CQFigur.gesten_aus() or is_instance_valid(_ente) or not is_instance_valid(R.current):
		return
	var mensch := _figur_bild("max", "idle")
	var ente := _figur_bild("max_ente", "watscheln")
	var buero := "res://grafik/hintergruende/w3_bg_buero_50_v02.png"
	if mensch.is_empty() or ente.is_empty() or not ResourceLoader.exists(buero):
		return
	_ente = Node2D.new()
	_ente.z_index = 100
	_ente.position = (
		_bild_ecke().round() + Vector2(640 - 18 - ENTE_AUSSCHNITT.size.x * ENTE_SKALA, 58)
	)  # unter der Pfote oben rechts
	_ente.scale = Vector2.ONE * ENTE_SKALA
	var rahmen := ColorRect.new()
	rahmen.color = Color("63c74d")
	rahmen.position = Vector2(-4, -4) / ENTE_SKALA
	rahmen.size = ENTE_AUSSCHNITT.size + Vector2(8, 8) / ENTE_SKALA
	_ente.add_child(rahmen)
	var bild := Sprite2D.new()
	bild.texture = load(buero)
	bild.region_enabled = true
	bild.region_rect = ENTE_AUSSCHNITT
	bild.centered = false
	bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_ente.add_child(bild)
	var m := _figur_sprite(mensch, ENTE_FUSS)
	m.name = "Mensch"
	m.scale = Vector2.ONE * 0.85  # Größe im Büro vorn
	_ente.add_child(m)
	var e := _figur_sprite(ente, ENTE_FUSS)
	e.name = "Ente"
	e.scale = Vector2.ONE * 0.85
	e.visible = false
	_ente.add_child(e)
	_ente.modulate.a = 0.0
	R.current.add_child(_ente)
	var t := _ente.create_tween()
	t.tween_property(_ente, "modulate:a", 1.0, 0.25)
	await t.finished
	await _ente_glitch(true)
	# watscheln, solange das Bild steht
	var schritte: Array = ente.bilder
	var w := e.create_tween().set_loops()
	w.tween_method(
		func(f: float) -> void:
			if is_instance_valid(e):
				e.frame = schritte[int(f) % schritte.size()],
		0.0,
		float(schritte.size()) - 0.001,
		schritte.size() * ente.ms / 1000.0
	)


## Grüner Code-Glitch über der Figur (W3-B45 in Max' Größe, zurück W3-B11 in Entengröße); in der Mitte wechselt
## Mensch und Ente.
func _ente_glitch(zur_ente: bool) -> void:
	if not is_instance_valid(_ente):
		return
	var pfad := AMBIENTE + ("w3_verwandlung_figur.png" if zur_ente else "w3_verwandlung.png")
	var g := _bild_sprite(pfad, 6, ENTE_FUSS + Vector2(0, 4 if zur_ente else -10), -1.0, _ente)
	g.scale = Vector2.ONE * (0.85 if zur_ente else 1.2)
	var t := g.create_tween()
	t.tween_method(
		func(f: float) -> void:
			if not is_instance_valid(g) or not is_instance_valid(_ente):
				return
			g.frame = clampi(int(f), 0, 5)
			if int(f) >= 3:
				_ente.get_node("Ente").visible = zur_ente
				_ente.get_node("Mensch").visible = not zur_ente,
		0.0,
		5.999,
		6 * 0.07
	)
	await t.finished
	if is_instance_valid(g):
		g.queue_free()


func _ente_zurueck() -> void:
	await _ente_glitch(false)


func _ente_aus() -> void:
	if not is_instance_valid(_ente):
		_ente = null
		return
	var e := _ente
	_ente = null
	var t := e.create_tween()
	t.tween_property(e, "modulate:a", 0.0, 0.25)
	t.tween_callback(e.queue_free)


# --- Kapsel (W3-10): aussteigen beim Aufwachen, einsteigen vor dem Ebenenwechsel ---
## Die Bildfolgen „kapsel_aufstehen“ und „kapsel_hinlegen“ im Max-Blatt zeigen die Kapsel der ersten Fassung
## (seitlich). Für den Kasten der zweiten Hintergründe gibt es w3_kapsel_max_v02.png (tools/grafik_w3/kapsel_v02.py):
## Deckel offen mit Max liegend, sitzend, auf der rechten Kante, leer. Danach bzw. davor die freie Figur rechts
## neben dem Kasten mit aussteigen/einsteigen.
const KAPSEL_FUSS := Vector2(326, 316)  # rechts neben Max' Kasten, wo die Beine über die Kante hängen
const KAPSEL_BILD := AMBIENTE + "w3_kapsel_max_v02.png"
const KAPSEL_BILD_FUSS := Vector2(287, 307)  # Bild 93 × 169, oben links (240, 138) auf dem Hintergrund
const KAPSEL_BILD_BASIS := 292.0  # hinter Max, der davor steht
const KAPSEL_HALTEN := [0.7, 0.5, 0.6]  # liegt, sitzt, auf der Kante (Sekunden)


func _kapsel_bild() -> Sprite2D:
	if (
		not ResourceLoader.exists(KAPSEL_BILD)
		or not is_instance_valid(R.current)
		or not R.current.has_node("Props")
	):
		return null
	return _bild_sprite(KAPSEL_BILD, 4, KAPSEL_BILD_FUSS, KAPSEL_BILD_BASIS)


func _max_hinstellen(mx, pos: Vector2) -> void:
	mx.position = pos
	if mx.has_method("sync_buffered_position"):
		mx.sync_buffered_position()


func _kapsel_aussteigen() -> void:
	_aus_der_kapsel = false
	var mx = C.Max
	if not is_instance_valid(mx):
		return
	if CQFigur.gesten_aus() or not mx.hat_animation("kapsel_aussteigen"):
		mx.modulate.a = 1.0
		return
	var sp := _kapsel_bild()
	if sp:
		for i in 3:  # Deckel auf: liegt, setzt sich auf, rutscht auf die Kante
			sp.frame = i
			await mx.get_tree().create_timer(KAPSEL_HALTEN[i]).timeout
		sp.frame = 3  # leer, Max steht daneben in der Hocke
		_max_hinstellen(mx, KAPSEL_FUSS)
	mx.schauen_zu(mx.position.x + 10.0)
	mx.geste("kapsel_aussteigen", false)
	mx.modulate.a = 1.0
	await mx.get_tree().create_timer(0.85).timeout
	if is_instance_valid(sp):
		sp.queue_free()  # Deckel zu: der Hintergrund zeigt den geschlossenen Kasten


func _kapsel_einsteigen() -> void:
	var mx = C.Max
	if (
		CQFigur.gesten_aus()
		or not is_instance_valid(mx)
		or not mx.hat_animation("kapsel_einsteigen")
	):
		return
	if mx.position.distance_to(KAPSEL_FUSS) > 6.0:
		await mx.walk_to(KAPSEL_FUSS)
	var sp := _kapsel_bild()
	if sp:
		sp.frame = 3  # Deckel geht auf, bevor er einsteigt
	mx.schauen_zu(mx.position.x + 10.0)
	await mx.geste("kapsel_einsteigen", true, CQFigur.GESTE_HALTEN)
	if sp:
		mx.modulate.a = 0.0
		mx.geste_ende()
		for i in [2, 1, 0]:  # auf die Kante, hineinsetzen, hinlegen
			sp.frame = i
			await mx.get_tree().create_timer(KAPSEL_HALTEN[i]).timeout
		sp.queue_free()  # Deckel zu
		return
	var t := mx.create_tween()
	t.tween_property(mx, "modulate:a", 0.0, 0.3)
	await t.finished
	mx.geste_ende()  # unsichtbar bis zum nächsten Raum (_figuren_anwenden macht ihn wieder sichtbar)


#endregion


#region Hilfe-Pfote ################################################################################
## Ortsbezogene Auswahl (Review 20.11., W3-04): 0 = Schritt im Raum der aktiven Figur, 1 = auf ihrer
## Ebene erreichbar (Max im Büroturm: nur Pixels Schritte), 2 = über den Figurenwechsel oder einen
## Ebenenwechsel, 3 = gerade nicht erreichbar.
func _hinweis_rang(schritt: String, raum: String) -> int:
	var hier := _raum_id()
	if raum == hier:
		return 0
	if (
		str(Zustand.wert("W3_MAX_RAUM", "")) == "buero_50"
		and getrennt()
		and not Zustand.geloest("R7b")
	):
		return 1 if schritt in PIXEL_SCHRITTE else 3  # Max sitzt im Turm fest, nur Pixel kann etwas tun
	if Spiel.ist_pixel():
		return 1 if schritt in PIXEL_SCHRITTE else 2
	return 1 if _ebene_von(raum) == _ebene_von(hier) else 2


func _ebene_von(raum: String) -> String:
	if raum in SIMULATION:
		return "simulation"
	if raum in LABOR:
		return "labor"
	return "realitaet"


## Vor den Stufen: Max im Turm festgesetzt (R5-W3-10); bei R10: fehlt eine Regel, sagt die Pfote dasselbe wie Pixel am Lautsprecher (W3-R12-02).
func _hinweis_vorher(schritt: String) -> Variant:
	# R5-W3-10: Max sitzt im Turm fest, der Schritt geht nur woanders: zu Pixel wechseln
	if (
		not Spiel.ist_pixel()
		and _hinweis_rang(schritt, str(Hinweise._schritt(schritt).get("raum", ""))) == 3
	):
		return "W3_HINT_PIX_0100"
	if schritt != "R10" or _regeln() >= 3:
		return null
	var z := _regel_fehlt_zeile()
	return z if not z.is_empty() else null


## [gelöst, Raum noch nie betreten, Zeile]; „start“ gilt immer
const WEGWEISER := [
	["R1b", "apothekengasse", "W3_HINT_PIX_0020"],
	["R5", "buero_50", "W3_HINT_PIX_0030"],
	["R3b", "kueche_orakel", "W3_HINT_PIX_0040"],
	["start", "laboreingang", "W3_HINT_PIX_0050"],
	["R9a", "testkammer_1", "W3_HINT_PIX_0060"],
	["R9b", "testkammer_2", "W3_HINT_PIX_0070"],
	["R9c", "testkammer_3", "W3_HINT_PIX_0080"],
	["R9d", "kern", "W3_HINT_PIX_0090"]
]


## Nichts offen, weil der nächste Pflichtschritt in einem noch nie betretenen Raum liegt: ein Satz, der
## den Ort nennt (W3-05). Sonst null (dann die eigene „nichts offen“-Zeile).
func _hinweis_wegweiser() -> Variant:
	if _telefon_wartet():
		return "W3_ENDE_PIX_0110"  # die Zelle klingelt für Max (R5-W3-25)
	for w in WEGWEISER:
		if (w[0] == "start" or Zustand.geloest(w[0])) and not Zustand.war_in(w[1]):
			return w[2]
	return null


#endregion


#region Abschluss ##################################################################################
## Pixels Lob nur ohne einen einzigen Hinweis der Stufe 3 in dieser Welt
func _hinweis_stufe_3() -> bool:
	for r in Zustand.alle_raetsel("welt-3"):
		if Hinweise.stufe(str(r.get("id", "")), "welt-3") >= 3:
			return true
	return false


func _abschluss() -> void:
	_ende_laeuft = true
	await _aufwachen()
	await _abschluss_basis()


## Schluss-Szene am gespeicherten Zustand (R5-W3-22): Nach dem Wechsel in die Basis wird automatisch
## gespeichert. Wer während der Szene beendet und fortsetzt, steht mit gelöstem R11 in der Basis
## oder auf der Straße; dort geht es nach dem Laden weiter.
var _ende_laeuft := false


func nach_laden_widerstandsbasis(_raum, _x) -> bool:
	if not Zustand.geloest("R11") or _ende_laeuft or Zustand.ist("W3_ENDE_ABSCHIED"):
		return false
	_ende_laeuft = true
	await _abschluss_basis()
	return true


func nach_laden_unterstadt_strasse(_raum, _x) -> bool:
	if not Zustand.geloest("R11") or _ende_laeuft:
		return false
	# Ältere Stände (vor der Teilung) mitten in der Straßenszene: Abschied war schon, die Zelle klingelt
	Zustand.setze("W3_ENDE_ABSCHIED")
	await _telefonzelle_klingelt()
	return true


func _abschluss_basis() -> void:
	# „Ich habe das Fenster“ nur bei Lösung B; über Omas Kekse (Lösung A) die zweite Fassung
	var pixel := "W3_ENDE_PIX_0020" if Zustand.ist("W3_ZELLE_SCHNEE") else "W3_ENDE_PIX_0022"
	var zeilen := ["W3_ENDE_NAR_0010", pixel, "W3_ENDE_KAL_0030", "W3_ENDE_REB_0050"]
	if Zustand.ist("W3_FREUND_0815"):
		zeilen.append_array(["W3_ENDE_HAU_0060", "W3_ENDE_HAU_0070"])
	if not _hinweis_stufe_3():
		zeilen.append("W3_ENDE_PIX_0080")
	await _szene(zeilen)
	# R5-W3-25 (Sebastian 3.12.): geteilt statt gekürzt. Nach dem Abschied ist man frei; auf der
	# Straße klingelt die Telefonzelle (0090), Max geht selbst hin und hebt ab (0100–0140).
	Zustand.setze("W3_ENDE_ABSCHIED")
	_ende_laeuft = false
	Spielstand.autospeichern()


## Abschied gesehen, Telefonzelle noch nicht abgehoben
func _telefon_wartet() -> bool:
	return Zustand.ist("W3_ENDE_ABSCHIED") and not Zustand.ist("W3_ENDE_ABGEHOBEN")


## Straße nach dem Abschied: einmal die Erzählerzeile 0090, dann klingelt die Zelle immer wieder,
## bis Max abhebt oder die Straße verlässt.
func _telefonzelle_klingelt() -> void:
	if not _telefon_wartet():
		return
	if _einmal("W3_ENDE_KLINGELN_GEHOERT"):
		await _szene(["W3_ENDE_NAR_0090"])
	var raum := R.current
	while (
		not Spiel.testmodus and _telefon_wartet() and is_instance_valid(raum) and R.current == raum
	):
		await Spiel.get_tree().create_timer(6.0).timeout
		if (
			_telefon_wartet()
			and is_instance_valid(raum)
			and R.current == raum
			and Spiel.in_szene == 0
		):
			Klang.geraeusch("telefonzelle")


func benutzen_telefonzelle(_obj, _x) -> bool:
	if not _telefon_wartet() or Spiel.ist_pixel():
		return false
	_ende_laeuft = true
	Zustand.setze("W3_ENDE_ABGEHOBEN")
	await _abschluss_strasse()
	return true


var _gabel: Sprite2D = null


## Max nimmt den Hörer ab und behält ihn am Ohr, solange die Milch wirbt; danach legt er auf (Runde 11).
func _hoerer(ab: bool) -> void:
	var m = Spiel.figur("MAX")
	if not m is CQFigur or not m.is_inside_tree():
		return
	if ab:
		m.schauen_zu(m.global_position.x + 20.0)  # der Apparat hängt rechts in der Zelle
		_gabel_leer()
		await m.geste("hoerer_ab")
		m.geste_halten("hoerer", 60.0, false)
	else:
		m.geste_ende()
		m.geste("hoerer_auf", false)
		await Spiel.get_tree().create_timer(0.44).timeout  # die Hand lässt los, der Hörer hängt wieder
		if is_instance_valid(_gabel):
			_gabel.queue_free()
		await Spiel.get_tree().create_timer(0.22).timeout


## Solange Max den Hörer hat, hängt keiner am Apparat
func _gabel_leer() -> void:
	if CQFigur.gesten_aus() or _raum_id() != "unterstadt_strasse":
		return
	var props := R.current.get_node("Props")
	_gabel = Sprite2D.new()
	_gabel.texture = load("res://grafik/props/w3_telefon_ohne_hoerer.png")
	_gabel.centered = false
	_gabel.position = Vector2(505, 181)
	_gabel.offset.y = 150.0 - 181.0
	_gabel.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	props.add_child(_gabel)
	props.move_child(_gabel, props.get_node("Background").get_index() + 1)
	_gabel.z_index = (props.get_node("Background") as Node2D).z_index
	var warten := Spiel.get_tree().create_timer(0.33)  # bis die Hand am Hörer ist
	_gabel.visible = false
	warten.timeout.connect(
		func():
			if is_instance_valid(_gabel):
				_gabel.visible = true
	)


func _abschluss_strasse() -> void:
	await _szene(
		[
			"W3_ENDE_MAX_0100",
			"W3_ENDE_PIX_0110",
			_hoerer.bind(true),
			"W3_ENDE_MAX_0120",
			_hoerer.bind(false),
			"W3_ENDE_PIX_0130",
			"W3_ENDE_DEC_0140"
		]
	)
	_max_gang(false)
	await Spiel.zwischenspiel_beginnen(3)
	_ende_laeuft = false


#endregion

## Nach R9c ist der Laser harmlos, lag aber weiter quer über der Tür zu Kammer 3: Wer auf die Tür
## klickte, bekam meist die Laser-Zeile (R5-W3-08). Danach nur noch der linke Pfosten.
const LASER_GANZ := [Vector2(-52, -46), Vector2(52, -46), Vector2(52, 46), Vector2(-52, 46)]
const LASER_PFOSTEN := [Vector2(-52, -46), Vector2(-36, -46), Vector2(-36, 46), Vector2(-52, 46)]


func _laser_flaeche(raum: CQRaum) -> void:
	var laser := raum.get_hotspot("Laser")
	if not is_instance_valid(laser):
		return
	var soll := PackedVector2Array(LASER_PFOSTEN if Zustand.geloest("R9c") else LASER_GANZ)
	if laser.interaction_polygon != soll:
		laser.interaction_polygon = soll
		var form := laser.get_node_or_null("InteractionPolygon") as CollisionPolygon2D
		if form:
			form.polygon = soll
