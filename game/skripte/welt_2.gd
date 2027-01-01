extends RefCounted
## Regeln von Welt 2, Antikodonien (raetsel/welt-2.md, skript/welt-2.md).
##
## Die Basisklassen melden ihre Ereignisse an ereignis(art, obj, item) (Spiel.regel). Hier
## heißen die Behandler nach Art und Objekt-ID: benutzen_faehre(), gegenstand_nebet(),
## pixel_sobek(), ansehen_inventar_handy(), kombi_brot_datteln(), option_ramses_0210(),
## nach_uebergang_nil_delta() … Jeder liefert true, wenn er das Ereignis erledigt hat; sonst gilt
## das Standardverhalten aus dem Bauplan. Werte ohne Warten (Zustand der Gegenstände, Bedingungen
## in Worten, Figuren im Raum) liefert wert().
##
## Gespeichert wird nur in Zustand (Schalter W2_*, Werte W2_*); alles andere ist abgeleitet:
## - W2_FAEHRE_STEG: Anlegestelle der Zeitfähre. Alter von Grabstein, Traubensaft und Essigkrug
##   folgt allein daraus (Tabelle „Zeitrechnung der Fähre“).
## - W2_FEIGE_ZUSTAND: setzling, feigenbaum oder feigenkern.
## - W2_BAUSTEINE (Rätsel-Bausteine der Sphinx), W2_KONTER (Konter 1–7 fürs Rede-Ringen).

#region Konstanten ################################################################################
const STEGE := ["nil_delta", "faehrsteg_olympia", "hafen_syrakus"]
## Jahre ab Ägypten (Ägypten–Olympia 112, Olympia–Syrakus 25)
const JAHRE := {"nil_delta": 0, "faehrsteg_olympia": 112, "hafen_syrakus": 137}
## Gegenstände mit Sanduhr (Alter hängt von der Anlegestelle ab); trägt Max einen, zeigt die
## Flusskarte die Jahre je Abschnitt (Sebastian 5.12.: erst, wenn man am Rätsel ist)
const ALTERND := ["grabstein", "traubensaft", "essigkrug"]
const ANKUNFT := {
	"nil_delta": "W2_FAHR_FAE_0300",
	"faehrsteg_olympia": "W2_FAHR_FAE_0280",
	"hafen_syrakus": "W2_FAHR_FAE_0290",
}
## Getränke: Alter → Stufe 0 Traubensaft, 1 Wein, 2 Essig (Schwellen 50 und 100 Jahre)
const GETRAENK := ["Traubensaft", "Wein", "Essig"]
## Der Essigkrug ist in Syrakus 120 Jahre alt: Alter = Jahre des Stegs − 17
const ESSIGKRUG_VERSATZ := -17
## Ohne Sanduhr: ein Kommentar je Ding auf einer Fahrt (FAHR 0240–0270)
const ZEITLOS := {
	"handy": "W2_FAHR_MAX_0240",
	"kaugummi": "W2_FAHR_MAX_0250",
	"thunfischdose": "W2_FAHR_PIX_0260",
	"olivenoel": "W2_FAHR_MAX_0270"
}

## Hieroglyphen-Tafel (2a): 16 Kacheln, Zielsatz Mann, Katze, Pharao, Ohr
const KACHELN := [
	"mann",
	"katze",
	"pharao",
	"ohr",
	"mund",
	"hand",
	"auge",
	"krokodil",
	"skarabaeus",
	"haus",
	"vogel",
	"sonne",
	"wasser",
	"schlange",
	"lotus",
	"feder"
]
const BOTSCHAFT := ["mann", "katze", "pharao", "ohr"]
## Kacheln, die ein Wesen zeigen (Felder 1 bis 3); Feld 4 ist die Bitte (R5-W2-04)
const WESEN := ["mann", "katze", "pharao", "krokodil", "vogel", "schlange", "skarabaeus"]

## Sphinx (8): Bausteine je Wunderding und die Kommentare zum ersten falschen Baustein
const BAUSTEINE := {
	"handy": ["klingelt", "leuchtet", "stirbt"],
	"kaugummi": ["nie_alle", "klebt", "sonne"],
	"kugelschreiber": ["schreibt", "klickt", "blau"],
}
const SPHINX_FALSCH := {
	"kaugummi":
	{
		"klingelt": "0260",
		"leuchtet": "0270",
		"stirbt": "0280",
		"schreibt": "0290",
		"klickt": "0300",
		"blau": "0310"
	},
	"kugelschreiber":
	{
		"klingelt": "0320",
		"leuchtet": "0330",
		"stirbt": "0340",
		"nie_alle": "0350",
		"klebt": "0360",
		"sonne": "0370"
	},
	"handy":
	{
		"nie_alle": "0380",
		"klebt": "0390",
		"sonne": "0400",
		"schreibt": "0410",
		"klickt": "0420",
		"blau": "0430"
	},
}
const SPHINX_RICHTIG := {
	"handy": ["0450", "0490"], "kaugummi": ["0460", "0500"], "kugelschreiber": ["0470", "0510"]
}

## Rede-Ringen: Konter-Zeilen und welche Konter auf welche Beleidigung (Linie) passen
const KONTER_ZEILE := {
	1: "W2_RING_MAX_0170",
	2: "W2_RING_MAX_0100",
	3: "W2_RING_MAX_0130",
	4: "W2_RING_MAX_0110",
	5: "W2_RING_MAX_0150",
	6: "W2_RING_MAX_0140",
	7: "W2_RING_MAX_0090"
}
const BELEIDIGUNG := {
	1: "W2_RING_CIC_0040",
	2: "W2_RING_CIC_0050",
	3: "W2_RING_CIC_0060",
	4: "W2_RING_CIC_0070",
	5: "W2_RING_CIC_0080"
}
## 4 und 5 nehmen Konter 1 und 5 beide an: beide passen auf Endlosreden (ChatGPT 19.12., 6.C)
const PASSEND := {1: [2, 7], 2: [4], 3: [3, 6], 4: [5, 1], 5: [1, 5]}
## Fürs Sammeln (Rätsel 9) gilt weiter je Beleidigung der eigene Konter, damit beide Griechen-Konter Pflicht bleiben
const PASSEND_SAMMELN := {1: [2, 7], 2: [4], 3: [3, 6], 4: [5], 5: [1]}

## Archimedes' Hebel: Gewichte der Gegenstände im Korb; richtig ist 8 bis 10 (Pixel allein: 9).
## Der Winkel verschiebt die Kraft um eine Stufe (skripte/minispiele/hebel.gd).
const GEWICHT := {
	"thunfischdose": 0,
	"notizbuch": 1,
	"kochloeffel": 1,
	"handy": 1,
	"kugelschreiber": 0,
	"kaugummi": 0,
	"startpass": 1,
	"olivenoel": 6,
	"waage": 4,
	"tintenfass": 3,
	"traubensaft": 12,
	"essigkrug": 12,
	"pharaonenteller": 3,
	"opas_papyrus": 0,
	"messbecher": 1,
	"brennspiegel": 3,
	"socke": 0,
	"pixel": 9
}
const HEBEL_KOMMENTAR := {
	"thunfischdose": "W2_HEBL_ARC_0020",
	"notizbuch": "W2_HEBL_ARC_0040",
	"kochloeffel": "W2_HEBL_ARC_0050",
	"handy": "W2_HEBL_ARC_0060",
	"kugelschreiber": "W2_HEBL_ARC_0070",
	"kaugummi": "W2_HEBL_ARC_0080",
	"startpass": "W2_HEBL_ARC_0090",
	"olivenoel": "W2_HEBL_ARC_0100",
	"waage": "W2_HEBL_ARC_0110",
	"tintenfass": "W2_HEBL_ARC_0120",
	"traubensaft": "W2_HEBL_ARC_0130",
	"essigkrug": "W2_HEBL_ARC_0130",
	"pharaonenteller": "W2_HEBL_ARC_0140",
	"opas_papyrus": "W2_HEBL_ARC_0150",
	"messbecher": "W2_HEBL_ARC_0160",
	"brennspiegel": "W2_HEBL_ARC_0170",
	"socke": "W2_HEBL_ARC_0180",
	"pixel": "W2_HEBL_ARC_0190"
}
## Spielflächen der zwei Minispiele (Regeln in skripte/minispiele/)
const HEBEL_FELD := preload("res://oberflaeche/minispiel_hebel.gd")
const FLUSSKARTE := preload("res://oberflaeche/flusskarte.gd")
const RINGEN_FELD := preload("res://oberflaeche/minispiel_ringen.gd")

## Diskus-Diebstahl (7): Verhör, Pixels Nase, Anklage
const VERDAECHTIGE := {
	"leonidas":
	{
		"verhoer": ["W2_DISK_MAX_0040", "W2_DISK_LEO_0050", "W2_DISK_LEO_0060"],
		"nase": ["W2_DISK_PIX_0070"],
		"anklage": ["W2_DISK_MAX_0210", "W2_DISK_LEO_0220"]
	},
	"hermes":
	{
		"verhoer": ["W2_DISK_MAX_0080", "W2_DISK_HER_0090", "W2_DISK_HER_0100"],
		"nase": ["W2_DISK_PIX_0110"],
		"anklage": ["W2_DISK_MAX_0230", "W2_DISK_HER_0240"]
	},
	"tiro":
	{
		"verhoer": ["W2_DISK_MAX_0120", "W2_DISK_TIR_0130", "W2_DISK_TIR_0140"],
		"nase": ["W2_DISK_PIX_0150", "W2_DISK_MAX_0160"],  # 0160 nur nach Flasche 4 in Welt 1, sonst 0165
		"anklage": []
	},
	"sphinx_figur":
	{
		"verhoer": ["W2_DISK_MAX_0170", "W2_DISK_SPH_0180", "W2_DISK_SPH_0190"],
		"nase": ["W2_DISK_PIX_0200"],
		"anklage": ["W2_DISK_MAX_0250", "W2_DISK_SPH_0260"]
	},
}
const WURFGERAETE := ["diskus", "wurfscheibe", "pharaonenteller", "schallplatte"]

## Paraden-Plan (11a): Feld 1 bis 4
const PARADE := ["hermes", "brennspiegel", "cicero", "pixel"]
const PARADE_TEXT := {
	"hermes": "UI_OBJ_HERMES",
	"brennspiegel": "UI_OBJ_BRENNSPIEGEL",
	"cicero": "UI_OBJ_CICERO",
	"pixel": "UI_OBJ_PIXEL"
}

## Pixel auf Menschen (INV 0070–0210); Tiere reden mit Pixel über den Bauplan
const PIXEL_AUF := {
	"ramses": "W2_INV_PIX_0070",
	"faehrmann": "W2_INV_PIX_0090",
	"nebet": "W2_INV_PIX_0100",
	"archimedes": "W2_INV_PIX_0110",
	"cicero": "W2_INV_PIX_0120",
	"leonidas": "W2_INV_PIX_0130",
	"hermes": "W2_INV_PIX_0140",
	"tiro": "W2_INV_PIX_0150",
	"brian": "W2_INV_PIX_0160",
	"beamter_1": "W2_BUER_BE1_0590",
	"beamter_2": "W2_INV_PIX_0170",
	"steinmetz": "W2_INV_PIX_0180",
	"faecherwedler": "W2_INV_PIX_0190",
	"zeremonienmeister": "W2_INV_PIX_0200",
	"tourist": "W2_INV_PIX_0210",
	"sphinx_figur": "W2_SPHX_PIX_0580"
}

## Figuren ohne Gespräch: eine kurze Szene beim Reden
const REDEN := {
	"tourist": ["W2_AGOR_TOU_0140"],
	"tiro": ["W2_AGOR_MAX_0360", "W2_AGOR_TIR_0370"],
	"philosoph": ["W2_AGOR_MAX_0450", "W2_AGOR_PHI_0460", "W2_AGOR_MAX_0470"]
}

## Erstes Betreten
const ERSTES_BETRETEN := {
	"thronsaal_ramses":
	[
		"W2_THRO_MAX_0010",
		"W2_THRO_RAM_0020",
		"W2_THRO_HOF_0030",
		"W2_THRO_PIX_0040",
		"W2_THRO_SCH_0050",
		"W2_THRO_MAX_0060"
	],
	"palastkueche": ["W2_KUCH_PIX_0010"],
	"werkstatt": ["W2_WERK_MAX_0010", "W2_WERK_PIX_0020"],
	"startbuero": ["W2_BUER_MAX_0010", "W2_BUER_PIX_0020"],
	"agora": ["W2_AGOR_MAX_0010"],
	"stadion": ["W2_STAD_MAX_0010"],
	"grabhuegel": ["W2_GRAB_MAX_0100"],
}

## Tonne auf der Agora, vom Fuß des Philosophen gemessen: Platz davor, untere Kante der Öffnung, hinten drin
const TONNE_DAVOR := Vector2(112, 10)
const TONNE_RAND := Vector2(46, -7)
const TONNE_TIEF := -52.0
var _pixel_vor_tonne := Vector2.ZERO


## Von vorn rechts in die Öffnung springen und nach hinten in die Tonne gehen (Sebastian 25.12.2026: vorher
## tauchte Pixel seitlich hinter der Tonne auf und ab)
func _pixel_tonne_rein() -> void:
	var px = C.get_character("Pixel")
	var ph = C.get_character("Philosoph")
	if CQFigur.gesten_aus() or not px is CQFigur or not is_instance_valid(ph):
		return
	_pixel_vor_tonne = ph.position + TONNE_DAVOR
	await px.laufen_zu(_pixel_vor_tonne, 110.0)
	px.z_index = 1  # vor der Tonne, nicht hinter ihrem Rand
	await px.springen_zu(ph.position + TONNE_RAND, 26.0, 0.4)
	px.z_index = 0
	px.visible = false
	await _pixel_in_der_tonne(px, ph, TONNE_RAND.x, TONNE_TIEF)
	# Tonne (mit dem Philosophen) wackelt, solange es drinnen rumort
	var bild := ph.get_node_or_null("Sprite2D") as Node2D
	if bild:
		var t := bild.create_tween()
		for k in 8:
			t.tween_property(bild, "rotation_degrees", 3.0 if k % 2 == 0 else -3.0, 0.12)
			t.tween_interval(0.12 if k != 3 else 0.5)
		t.tween_property(bild, "rotation_degrees", 0.0, 0.1)


func _pixel_tonne_raus() -> void:
	var px = C.get_character("Pixel")
	var ph = C.get_character("Philosoph")
	if CQFigur.gesten_aus() or not px is CQFigur or _pixel_vor_tonne == Vector2.ZERO:
		return
	if is_instance_valid(ph):
		await _pixel_in_der_tonne(px, ph, TONNE_TIEF, TONNE_RAND.x)
		px.hinstellen(ph.position + TONNE_RAND)
	px.visible = true
	px.z_index = 1
	await px.springen_zu(_pixel_vor_tonne, 26.0, 0.4)
	px.z_index = 0
	_pixel_vor_tonne = Vector2.ZERO


## Pixel geht in der Öffnung von x0 nach x1 (vom Fuß der Tonne gemessen). Der linke Tonnenrand verdeckt ihn:
## Eine Maske zeigt nur die Öffnung und alles rechts davon.
func _pixel_in_der_tonne(px: CQFigur, ph: Node2D, x0: float, x1: float) -> void:
	var sp := px.get_node_or_null("Sprite2D") as Sprite2D
	if not sp or PopochiuUtils.e.cutscene_skipped:
		return
	var maske := Polygon2D.new()
	var rand := PackedVector2Array()
	for i in 13:  # linker Bogen der Öffnung, von oben nach unten
		var w := PI * (0.5 + i / 12.0)
		rand.append(Vector2(26.0 + 31.0 * cos(w), -61.0 - 55.0 * sin(w)))
	rand.append_array([Vector2(26, 40), Vector2(240, 40), Vector2(240, -200), Vector2(26, -200)])
	maske.polygon = rand
	maske.clip_children = CanvasItem.CLIP_CHILDREN_ONLY
	maske.position = ph.position + Vector2(0, 1)  # vor dem Philosophen einsortiert
	var kopie := Sprite2D.new()
	kopie.texture = sp.texture
	kopie.hframes = sp.hframes
	kopie.vframes = sp.vframes
	kopie.centered = sp.centered
	kopie.offset = sp.offset
	kopie.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	kopie.scale = px.scale.abs()
	kopie.flip_h = x1 < x0
	maske.add_child(kopie)
	R.current.get_node("Props").add_child(maske)
	var t := maske.create_tween()
	t.tween_method(
		func(x: float):
			kopie.position = Vector2(roundf(x), TONNE_RAND.y - 1.0)
			kopie.frame = px.sheet_bild("walk", int(absf(x - x0) / 4.0) % 8),
		x0,
		x1,
		absf(x1 - x0) / 75.0
	)
	await t.finished
	maske.queue_free()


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
		var m := ("option_%s_%s" % [oid, iid]) if art == "nach_option" else "einstieg_" + oid
		return bool(await call(m)) if has_method(m) else false
	# GD-W2-08: Im Götter-Duell wirkt der Kaugummi auch auf Hofkater, Pixel, Max und Ramses (kauen)
	if (
		art == "gegenstand"
		and iid == "kaugummi"
		and oid in ["hofkater", "pixel", "max", "ramses"]
		and await benutzen_inventar_kaugummi(obj, null)
	):
		return true
	var name := "%s_%s" % [art, oid]
	if has_method(name):
		return bool(await call(name, obj, iid))
	# allgemeine Fälle
	if obj is PopochiuCharacter:
		match art:
			"pixel":
				return await _pixel_auf_figur(oid)
			"benutzen":
				return await _reden_kurz(oid)
	return false


func wert(art: String, obj: Variant, item: Variant) -> Variant:
	match art:
		"zustand":
			return _zustand_gegenstand(_id(obj))
		"bedingung_text":
			return _bedingung_text(str(obj))
		"hinweis_rang":
			# R5-W2-33 (b): Die Pfote nimmt zuerst einen Schritt im Raum, in dem Max steht
			return 0 if str(item) == _raum_id() else 1
		"option_sichtbar":
			var m := "sichtbar_%s_%s" % [_id(obj), item]
			return call(m) if has_method(m) else null
		"zustand_anwenden":
			_figuren_anwenden(obj)
			return true
		"notizbuch_zusatz":
			return _verhoer_notizen()
		"hinweis_vorher":
			# Prüffund 230: Vor dem Grab-Rätsel erst zu Cicero schicken, solange seine Forderung fehlt
			if str(obj) == "R10a" and not Zustand.ist("W2_CICERO_FORDERUNG"):
				return "W2_HINT_PIX_1005"
			return null
		"folge_ok":
			# R5-W2-52: Archimedes kommentiert Brennspiegel und Essig nur, wenn er in der Werkstatt
			# steht (nach R13 ist er im Stadion).
			if str(obj.get("sprecher", "")) == "ARC" and is_instance_valid(R.current):
				return R.current.has_character("Archimedes")
			return null
	return null


## Notizbuch Seite 2: die gehörten Aussagen der Diskus-Verdächtigen (Review 17.11., W2-34)
func _verhoer_notizen() -> Array:
	var out := []
	# Prüffund 226: Ziel mit Zähler, solange der Diskus fehlt
	if _diskus_offen():
		var n := 0
		for k in VERDAECHTIGE:
			var gefragt: String = "W2_VERHOERT_" + str(k).to_upper()
			if Zustand.ist(gefragt):
				n += 1
		if n > 0:
			out.append(tr("UI_W2_NB_DISKUS") % [n, VERDAECHTIGE.size()])
	for id in VERDAECHTIGE:
		var verhoert: String = "W2_VERHOERT_" + id.to_upper()
		if not Zustand.ist(verhoert):
			continue
		var name := tr("UI_OBJ_" + id.to_upper())
		for z in VERDAECHTIGE[id].verhoer.slice(1):
			out.append("%s: %s" % [name, tr(z)])
	return out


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


## Breite des aktuellen Raums (für Auf- und Abtritte über den Bildrand).
func _raum_breite() -> float:
	return (
		float(R.current.get("width"))
		if is_instance_valid(R.current) and R.current.get("width")
		else 640.0
	)


## Figur läuft mit eigener Animation von außerhalb des Bildes herein oder hinaus.
func _figur_laeuft(sn: String, von: Vector2, nach: Vector2, tempo: float, anim: String) -> void:
	var f = C.get_character(sn)
	if f == null or not f.has_method("laufen_zu"):
		return
	Spiel.hinstellen(f, von)
	# Während des Laufs keine Klicks: sonst lief Max los und in die nächste Szene hinein
	# (Review 17.11., W2-05)
	G.block()
	await f.laufen_zu(nach, tempo, anim)
	G.unblock()


func _raum_id() -> String:
	return R.current.raum_id() if is_instance_valid(R.current) and R.current is CQRaum else ""


func _einmal(schalter: String) -> bool:
	if Zustand.ist(schalter):
		return false
	Zustand.setze(schalter)
	return true


func _liste(name: String) -> Array:
	return (Zustand.wert(name, []) as Array).duplicate()


func _baustein(b: String) -> void:
	var l := _liste("W2_BAUSTEINE")
	if not b in l:
		l.append(b)
		Zustand.setze_wert("W2_BAUSTEINE", l)
		Klang.geraeusch("notiz")


func _konter(nummern: Array) -> void:
	var l := _liste("W2_KONTER")
	for n in nummern:
		if not int(n) in l:
			l.append(int(n))
	l.sort()
	Zustand.setze_wert("W2_KONTER", l)
	Klang.geraeusch("notiz")
	# Rätsel 9: für jede Beleidigung ein Konter (Schriftrolle plus beide Griechen-Konter)
	if Zustand.geloest("R8") and not Zustand.geloest("R9"):
		var alle := true
		for linie in PASSEND_SAMMELN:
			if not PASSEND_SAMMELN[linie].any(func(k): return k in l):
				alle = false
		if alle:
			Zustand.loese("R9")


func audienz() -> bool:
	return Zustand.ist("W2_AUDIENZ")


func steg() -> String:
	return str(Zustand.wert("W2_FAEHRE_STEG", "nil_delta"))


func _getraenk(alter: int) -> int:
	return 0 if alter < 50 else (1 if alter < 100 else 2)


func _alter(id: String, s := "") -> int:
	if s.is_empty():
		s = steg()
	return int(JAHRE[s]) + (ESSIGKRUG_VERSATZ if id == "essigkrug" else 0)


func _zustand_gegenstand(id: String) -> Variant:
	match id:
		"traubensaft", "essigkrug":
			return GETRAENK[_getraenk(_alter(id))]
		"grabstein":
			return ["frisch", "grau", "verwittert"][STEGE.find(steg())]
		"feigensetzling":
			return (
				{
					"setzling": "Feigensetzling",
					"feigenbaum": "Feigenbaum",
					"feigenkern": "Feigenkern"
				}
				. get(str(Zustand.wert("W2_FEIGE_ZUSTAND", "setzling")))
			)
		"fladen":
			return str(Zustand.wert("W2_FLADEN", "mit Datteln"))
		"olivenoel":
			return "angebrochen" if Zustand.ist("W2_SANDALEN_GEOELT") else "voll"
		"rundschreiben":
			return str(Zustand.wert("W2_RUNDSCHREIBEN", "mit Kugelschreiber"))
	return null


## Bedingungen, die das Skript in Worten nennt. Beschreibungen ohne Bedingung gelten immer.
func _bedingung_text(text: String) -> Variant:
	match text:
		"nach der Audienz":
			return audienz()
		"vor der Sandale":
			return not Zustand.geloest("R6a")
		"nach dem Besuch in Syrakus":
			# Max kennt Archimedes erst aus der Werkstatt, nicht schon vom Hafen (Codex-Tiefenreview 05.12.)
			return Zustand.war_in("werkstatt")
		"nach Ciceros Forderung (R10), und nach Tag 1":
			return Zustand.ist("W2_CICERO_FORDERUNG") and Zustand.geloest("R12")
		"Wettkampftage":
			return _wettkampf()
		"nach dem Training":
			return Zustand.geloest("R5")
		"vor dem Training":
			return not Zustand.geloest("R5")  # Review 17.11., X-08: galt vorher immer
		"vor dem Finaltag":
			return not Zustand.geloest("R13")
		"nach dem Finaltag":
			return Zustand.geloest("R13")
		"während des Duells":
			return Zustand.ist("W2_DUELL") and not Zustand.geloest("R2b")
	return null


func _wettkampf() -> bool:
	return Zustand.ist("W2_TAG1_LAEUFT") or Zustand.ist("W2_FINALTAG") or Zustand.geloest("R13")


#endregion


#region Figuren in den Räumen ######################################################################
func sobek_folgt() -> bool:
	return Zustand.ist("W2_SOBEK_FOLGT") and not Zustand.geloest("R2b")


## Wer wo steht, folgt aus dem Spielstand (nie gespeichert).
func _figuren_anwenden(raum: CQRaum) -> void:
	var rid := raum.raum_id()
	var tag := _wettkampf()
	var plan := {
		"Sobek": rid == "nil_delta" or (sobek_folgt() and rid == "thronsaal_ramses"),
		"Hofkater": rid == "thronsaal_ramses" and not Zustand.geloest("R2b"),
		"Ramses": (rid == "thronsaal_ramses" and not tag) or (rid == "stadion" and tag),
		"Faecherwedler": (rid == "thronsaal_ramses" and not tag) or (rid == "stadion" and tag),
		"Archimedes": (rid == "werkstatt" and not tag) or (rid == "stadion" and tag),
		"Cicero":
		(
			# R5-W2-41: Cicero steht schon beim Finaltag (Ringen) im Stadion, nicht erst danach
			(rid == "agora" and not Zustand.geloest("R13") and not Zustand.ist("W2_FINALTAG"))
			or (rid == "stadion" and (Zustand.geloest("R13") or Zustand.ist("W2_FINALTAG")))
		),
		"Hermes":
		(
			(
				rid == "startbuero"
				and Zustand.ist("W2_HERMES_IM_BUERO")
				and not Zustand.geloest("R12")
			)
			or (
				rid == "stadion"
				and (Zustand.geloest("R12") and not Zustand.geloest("R7") or Zustand.geloest("R13"))
			)
		),
		"Brian": rid == "agora" and not Zustand.geloest("R6a"),
		"Zeremonienmeister": rid == "stadion" and Zustand.geloest("R13"),
		"Aegypter": rid == "stadion" and Zustand.geloest("R13"),
	}
	for sn in plan:
		var marker: String = (
			{
				"Sobek": "Sobek",
				"Hofkater": "Kissen",
				"Ramses": "Ramses",
				"Faecherwedler": "Wedler",
				"Archimedes": "Archimedes",
				"Cicero": "Cicero",
				"Hermes": "Hermes",
				"Zeremonienmeister": "Zeremonienmeister",
				"Aegypter": "Aegypter"
			}
			. get(sn, "")
		)
		var pos := Vector2.INF
		if plan[sn] and not raum.has_character(sn) and raum.has_marker(marker):
			pos = raum.get_marker_position(marker)
		# Sobek liegt nach dem Götter-Duell wieder an seinem Platz, nicht unter dem Fährmann (R5-W2-08)
		if sn == "Sobek" and plan[sn] and not sobek_folgt() and raum.has_marker(marker):
			pos = raum.get_marker_position(marker)
		Spiel.figur_hier(sn, plan[sn], pos)
	# Der Fährmann steht an jedem Steg an seinem Platz; die Schritte zum Stegende vor der Abfahrt
	# bleiben sonst als neue Stelle gespeichert (AP-04, R5-W2-40)
	if raum.has_character("Faehrmann"):
		var platz := raum.layout_platz("Faehrmann")
		var fae: PopochiuCharacter = C.get_character("Faehrmann")
		if platz != Vector2.INF and not fae.is_moving:
			Spiel.hinstellen(fae, platz)
	# Sobek kriecht Pixel hinterher (2b, Gefolge); an Land mit eigenem Bild (grafik/figuren/sobek_land.png)
	if raum.has_character("Sobek"):
		var sobek: Node = C.get_character("Sobek")
		var land := "sobek_land" if sobek_folgt() else ""
		if sobek.has_method("grafik_laden") and sobek.get("grafik_variante") != land:
			sobek.call("grafik_laden", land)
	if (
		sobek_folgt()
		and raum.has_character("Sobek")
		and is_instance_valid(C.Pixel)
		and C.Pixel.is_inside_tree()
	):
		# hinter Pixel, mit Abstand: das Land-Bild ist rund 230 Pixel lang, der Fußpunkt liegt in der Mitte
		# Steht Pixel nah am linken Rand, kriecht Sobek rechts von ihm (Review 17.11., W2-16)
		var seite := -150.0 if C.Pixel.position.x - 150.0 >= 60.0 else 150.0
		var ziel := _sobek_platz(raum, seite)
		var sob: PopochiuCharacter = C.get_character("Sobek")
		# Sichtbar hinterherkriechen (R5-W2-09): ein Stück weiter hinten anfangen und mit dem
		# vorhandenen Gang „kriechen“ (sobek_land) aufschließen; ohne Platz nach hinten nur hinstellen
		var start := ziel + Vector2(signf(seite) * 120.0, 0)
		if (
			Spiel.testmodus
			or start.x < 60.0
			or start.x > raum.width - 60.0
			or not sob.has_method("laufen_zu")
		):
			Spiel.hinstellen(sob, ziel)
		else:
			Spiel.hinstellen(sob, start)
			sob.call("laufen_zu", ziel, 45.0, "kriechen")
	# Die Sandale hängt erst nach Tag 1 auf der Säule und nur, bis Pixel sie holt (Review 17.11., W2-26)
	if rid == "agora" and raum.has_node("Hotspots/SandaleAufDerSaeule"):
		raum.get_node("Hotspots/SandaleAufDerSaeule").visible = (
			Zustand.geloest("R12") and not Zustand.geloest("R6a")
		)
	# Der Wurfhebel steht erst nach dem Training im Stadion (Review 17.11., W2-37)
	if rid == "stadion" and raum.has_node("Hotspots/Wurfhebel"):
		raum.get_node("Hotspots/Wurfhebel").visible = Zustand.geloest("R5")


#endregion


#region Ankunft und Räume ##########################################################################
func nach_uebergang_nil_delta(_raum, _x) -> bool:
	if _einmal("W2_ANKUNFT"):
		Zustand.setze("W2_WECHSEL_FREI")
		await _szene(
			[
				_landung,
				_sneaker,
				"W2_NIL_MAX_0010",
				_von_max_kopf,
				"W2_NIL_PIX_0020",
				"W2_NIL_MAX_0030",
				"W2_NIL_PIX_0040",
				"W2_NIL_MAX_0050",
				"W2_NIL_PIX_0060",
				"W2_NIL_MAX_0070",
				"W2_NIL_PIX_0080",
				"W2_NIL_MAX_0090",
				"W2_NIL_PIX_0100",
				"W2_NIL_MAX_0105",
				"W2_NIL_NAR_0110",
				"W2_NIL_PIX_0120"
			]
		)
		await _von_max_kopf()  # übersprungene Szene: Pixel wieder sichtbar, Max steht
		return true
	# Hermes bringt Opas Papyrus beim ersten Betreten nach der ersten Fährfahrt
	if int(Zustand.wert("W2_FAHRTEN", 0)) > 0 and _einmal("W2_OPAS_PAPYRUS"):
		var raum: CQRaum = R.current
		var ziel: Vector2 = (
			raum.get_marker_position("Hermes") if raum.has_marker("Hermes") else Vector2(400, 320)
		)
		# Hermes joggt von rechts herein (Animation „joggen“)
		Spiel.figur_hier("Hermes", true, ziel)
		await _figur_laeuft(
			"Hermes",
			Vector2(minf(ziel.x + 380.0, _raum_breite() + 60.0), ziel.y),
			ziel,
			125.0,
			"joggen"
		)
		await _szene(["W2_NIL_HER_0910", "W2_NIL_MAX_0920"])
		await _geben("opas_papyrus")
		# R5-W2-19: Hat Max den Startpass schon, passt Hermes' Büro-Hinweis nicht mehr (0975 statt 0970–0990)
		# Prüffund 415: Hat Hermes den Startpass schon im Amt verkündet (0330), sagt er es hier nicht
		# noch einmal; erzählt er es hier zuerst, kommt im Amt 0332 statt 0330.
		var schluss := (
			["W2_NIL_HER_0975"]
			if _hat("startpass")
			else (
				[]
				if Zustand.ist("W2_HERMES_IM_BUERO")
				else ["W2_NIL_HER_0970", "W2_NIL_MAX_0980", "W2_NIL_HER_0990"]
			)
		)
		if not schluss.is_empty() and schluss[0] == "W2_NIL_HER_0970":
			Zustand.setze("W2_HERMES_BUERO_GESAGT")
		await _szene(
			["W2_NIL_HER_0930", "W2_NIL_OPA_0940", "W2_NIL_MAX_0950", "W2_NIL_PIX_0960"] + schluss
		)
		await _figur_laeuft(
			"Hermes",
			ziel,
			Vector2(minf(ziel.x + 380.0, _raum_breite() + 60.0), ziel.y),
			125.0,
			"joggen"
		)
		Spiel.figur_hier("Hermes", false)
		return true
	return false


## Landung im Nil-Delta (W2-P64): Max sitzt benommen im Staub, Pixel auf seinem Kopf (beide im Bild der
## Geste „landung“, der echte Pixel ist so lange unsichtbar). Vor W2_NIL_PIX_0020 („klettert von Max' Kopf“)
## rappelt Max sich auf, Pixel springt herunter.
var _gelandet := false


func _landung() -> void:
	var p = C.get_character("Pixel")
	if (
		CQFigur.gesten_aus()
		or not (C.Max is CQFigur and C.Max.hat_animation("landung"))
		or not p is CQFigur
	):
		return
	p.visible = false
	C.Max.geste("landung", false, CQFigur.GESTE_HALTEN)
	_gelandet = true


## Zu W2_NIL_MAX_0010 („Sand. Im Schuh …“) schüttelt Max im Sitzen den Sneaker aus (W2-P65, Codex-Tiefenreview
## 05.12.); die Bewegung endet wieder im Sitzbild der Landung und bleibt dort bis zum Aufrappeln stehen.
func _sneaker() -> void:
	if _gelandet and C.Max.hat_animation("sneaker"):
		C.Max.geste("sneaker", false, CQFigur.GESTE_HALTEN)


## Fußpunkt der Katze auf Max' Kopf in „aufrappeln“, von seinem Fußpunkt aus (Blattpixel, Blick nach rechts)
const PIXEL_AUF_KOPF := Vector2(46, -146)


func _von_max_kopf() -> void:
	if not _gelandet:
		return
	_gelandet = false
	var p = C.get_character("Pixel")
	C.Max.geste_ende()
	if not E.cutscene_skipped:
		await C.Max.geste("aufrappeln")
	if not is_instance_valid(p):
		return
	if E.cutscene_skipped or not p is CQFigur or not p.hat_animation("springen"):
		p.visible = true
		return
	# Die Katze springt vom Kopf auf ihren Platz, Max steht währenddessen auf (Fund B1, 27.12.2026)
	var boden: Vector2 = p.position
	var links: bool = (C.Max.get_node("Sprite2D") as Sprite2D).flip_h
	var auf := PIXEL_AUF_KOPF * Vector2(-1.0 if links else 1.0, 1.0)
	var kopf: Vector2 = C.Max.position + auf * C.Max.scale.y
	p.hinstellen(kopf)
	p.visible = true
	if C.Max.hat_animation("aufrappeln_steh"):
		C.Max.geste("aufrappeln_steh", false)
	await p.springen_zu(boden, 40.0)
	p.hinstellen(boden)
	while C.Max.geste_laeuft:
		await get_tree().process_frame


## Kaugummi-Sonne (W2-P62, W2-B38): Max kaut, die Blase wächst vor seinem Gesicht; dann löst sie sich, steigt
## leuchtend unter die Decke und bleibt dort kurz als kleine Sonne stehen.
const KAUGUMMIBLASE := "res://grafik/ambiente/w2_kaugummiblase.png"
const BLASE_AM_MUND := Vector2(34, -151)  # Mitte der großen Blase in Pose 3, vom Fußpunkt aus (Blattpixel)


func _kaugummi_sonne() -> void:
	if Spiel.testmodus or E.cutscene_skipped or not is_instance_valid(R.current):
		return
	var m = C.Max
	if not CQFigur.gesten_aus() and m is CQFigur and m.hat_animation("kaugummi"):
		await m.geste("kaugummi")
	if not ResourceLoader.exists(KAUGUMMIBLASE):
		return
	var links: bool = m.get_node("Sprite2D").flip_h
	var sp := Sprite2D.new()
	sp.texture = load(KAUGUMMIBLASE)
	sp.hframes = 6
	sp.frame = 3
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = 50
	sp.position = (
		m.position
		+ Vector2(BLASE_AM_MUND.x * (-1.0 if links else 1.0), BLASE_AM_MUND.y) * m.scale.y
	)
	R.current.add_child(sp)
	var tw := sp.create_tween()
	tw.tween_property(sp, "position:y", 46.0, 2.2).set_trans(Tween.TRANS_SINE).set_ease(
		Tween.EASE_OUT
	)
	tw.parallel().tween_property(sp, "frame", 5, 1.4).set_delay(0.4)
	tw.tween_interval(1.0)
	tw.tween_property(sp, "modulate:a", 0.0, 0.6)
	tw.tween_callback(sp.queue_free)
	await get_tree().create_timer(1.2).timeout


## Erstes Betreten der übrigen Räume (Szenen aus dem Skript)
func _erstes_betreten(rid: String) -> bool:
	if rid in ERSTES_BETRETEN and _einmal("W2_BESUCHT_" + rid.to_upper()):
		await _szene(ERSTES_BETRETEN[rid])
		return true
	return false


func nach_uebergang_thronsaal_ramses(_raum, _x) -> bool:
	if await _erstes_betreten("thronsaal_ramses"):
		return true
	if Zustand.ist("W2_DUELL") and sobek_folgt() and not Zustand.ist("W2_DUELL_GEFOLGE"):
		await _gefolge()
		return true
	if Zustand.geloest("R2a") and Zustand.geloest("R2b") and not audienz():
		await _audienz()
		return true
	return false


func nach_uebergang_palastkueche(_raum, _x) -> bool:
	return await _erstes_betreten("palastkueche")


func nach_uebergang_werkstatt(_raum, _x) -> bool:
	return await _erstes_betreten("werkstatt")


func nach_uebergang_startbuero(_raum, _x) -> bool:
	return await _erstes_betreten("startbuero")


func nach_uebergang_grabhuegel(_raum, _x) -> bool:
	return await _erstes_betreten("grabhuegel")


func nach_uebergang_stadion(_raum, _x) -> bool:
	return await _erstes_betreten("stadion")


func nach_uebergang_agora(_raum, _x) -> bool:
	if await _erstes_betreten("agora"):
		return true
	# Die Sandale liegt oben auf der Säule: die Menge streitet (nach Tag 1)
	if Zustand.geloest("R12") and not Zustand.geloest("R6a") and _einmal("W2_SANDALE_GESEHEN"):
		await _szene(
			["W2_SAND_TOU_0020", "W2_SAND_GRI_0030", "W2_SAND_TOU_0040", "W2_SAND_PIX_0050"]
		)
		return true
	return false


## Die Sandale auf der Säule gibt es nur zwischen Tag 1 und Rätsel 6a.
func ansehen_sandale_auf_der_saeule(obj, _x) -> bool:
	if not Zustand.geloest("R12") or Zustand.geloest("R6a"):
		await Spiel.ersatz()
		return true
	return false


#endregion


#region Rätsel 1: Die Krokodil-Fähre und die Zeitfähre ############################################
func benutzen_faehre(_obj, _x) -> bool:
	if not Zustand.geloest("R1"):
		await _sag("W2_NIL_MAX_0380")
		return true
	await flusskarte()
	return true


func pixel_faehre(_obj, _x) -> bool:
	if Zustand.geloest("R1"):
		if Spiel.ist_pixel():
			await Spiel.wechsel_regel("pixel_tuer")
		else:
			await flusskarte()
		return true
	await _szene(
		[
			"W2_NIL_MAX_0400",
			"W2_NIL_FAE_0410",
			"W2_NIL_FAE_0420",
			"W2_NIL_MAX_0430",
			"W2_NIL_PIX_0440",
			"W2_NIL_MAX_0450",
			"W2_NIL_FAE_0460"
		]
	)
	Zustand.loese("R1")
	if Spiel.ist_pixel():
		Spiel.figur_wechseln(false)
	await flusskarte()
	return true


func pixel_sobek(_obj, _x) -> bool:
	if not Zustand.geloest("R1"):
		await _sag("W2_NIL_PIX_0390")
	elif not Zustand.geloest("R2b") and not Zustand.ist("W2_SOBEK_FOLGT"):
		# Am Anlaufpunkt verdeckt ihn der Fährmann (Runde 9, C149)
		if C.Pixel is CQFigur and not CQFigur.gesten_aus() and C.Pixel.position.x < 372.0:
			await C.Pixel.laufen_zu(Vector2(376, C.Pixel.position.y), 110.0)
		await _sag("W2_INV_PIX_0080")
		# R5-W2-09 (Sebastian, 03.12.2026): Pixel ruft Sobek, und man sieht ihn aus dem Wasser kriechen.
		await _sag("W2_INV_PIX_0085")
		var sobek: PopochiuCharacter = C.get_character("Sobek")
		var vorher: Vector2 = sobek.position if is_instance_valid(sobek) else Vector2.INF
		Zustand.setze("W2_SOBEK_FOLGT")
		Spiel.regel_wert("zustand_anwenden", R.current)
		if vorher != Vector2.INF and is_instance_valid(sobek) and not Spiel.testmodus:
			# Platz neben Pixel wie in zustand_anwenden. sobek.position taugt nicht als Ziel: Dort steht er schon auf
			# dem zurückgesetzten Anlaufpunkt und kröche dann genau über Pixel (Runde 9, A1)
			var seite := -150.0 if C.Pixel.position.x - 150.0 >= 60.0 else 150.0
			var ziel := _sobek_platz(R.current, seite)
			Spiel.hinstellen(sobek, vorher)
			await sobek.laufen_zu(ziel, 45.0, "kriechen")
			if C.Pixel is CQFigur:  # „Hinter mir.“
				C.Pixel.schauen_zu(2.0 * C.Pixel.position.x - ziel.x)
	else:
		await _sag("W2_INV_PIX_0080")
	return true


## Die Flusskarte: von jedem Steg zu den beiden anderen (auch Ägypten–Syrakus ohne Halt).
func flusskarte() -> void:
	if _einmal("W2_FLUSSKARTE_OFFEN"):
		await _szene(["W2_FAHR_PIX_0020", "W2_FAHR_MAX_0010"])
	elif _einmal("W2_FLUSSKARTE_ZWEITES"):
		await _sag("W2_FAHR_MAX_0015")
	var hier := steg()
	var ziele: Array = STEGE.filter(func(s): return s != hier)
	var texte: Array = ziele.map(func(s): return "UI_RAUM_" + s.to_upper()) + ["UI_W2_DOCH_NICHT"]
	var wahl := -1
	if Spiel.testmodus or not Spiel.vorgabe_auswahl.is_empty():
		# Tests wählen weiter über die Textauswahl (Index in ziele, ziele.size() = doch nicht)
		wahl = await Spiel.auswahl(texte)
	else:
		# Die Karte als Bildschirm mit drei Stegen (P15, oberflaeche/flusskarte.gd)
		var karte := Spiel.minispiel_oeffnen(FLUSSKARTE)
		karte.zeigen(STEGE, hier, JAHRE if ALTERND.any(_hat) else {})
		wahl = await karte.wahl()
		Spiel.minispiel_schliessen()
		if wahl < 0:
			wahl = ziele.size()  # wie „Doch nicht“ in der Textauswahl
		Telemetrie.auswahl(str(texte[wahl]), wahl)
	if wahl < 0 or wahl >= ziele.size():
		return
	await fahren(ziele[wahl])


## Eine Fahrt: Abfahrt, Altern und Verjüngen im Inventar, Ankunft im Zielraum.
func fahren(ziel: String) -> void:
	var von := steg()
	var i := STEGE.find(von)
	var j := STEGE.find(ziel)
	var abwaerts := j > i
	# Der Fährmann geht die paar Schritte zum Stegende (Animation „walk“)
	var fae = C.get_character("Faehrmann")
	if fae != null and fae.has_method("laufen_zu") and fae.is_inside_tree() and fae.visible:
		# 70 px/s: langsamer rutschen die Füße, auch mit den Beinen auf 0,6 (AP-03, R5-AN-09; vorher 45)
		await fae.laufen_zu(Vector2(maxf(30.0, fae.position.x - 50.0), fae.position.y), 70.0)
	var zeilen := ["W2_FAHR_FAE_0030"]
	var fahrten := int(Zustand.wert("W2_FAHRTEN", 0))
	if fahrten == 0:
		zeilen.append_array(["W2_FAHR_PIX_0070", "W2_FAHR_SOB_0080"])
	# Dinge ohne Sanduhr-Symbol: je einmal ein Blick während der Fahrt
	for id in ZEITLOS:
		if _hat(id) and _einmal("W2_ZEITLOS_" + id.to_upper()):
			zeilen.append(ZEITLOS[id])
			break
	if von == "nil_delta" and ziel == "hafen_syrakus" and _einmal("W2_FAHRT_DIREKT"):
		# R5-W2-20: Direktfahrt, beide Strecken in einer Ansage (112 + 25 = 137)
		zeilen.append("W2_FAHR_FAE_0045")
		Zustand.setze("W2_FAHRT_OLYMPIA")
		Zustand.setze("W2_FAHRT_SYRAKUS")
	if von == "nil_delta" and ziel != "nil_delta" and _einmal("W2_FAHRT_OLYMPIA"):
		zeilen.append("W2_FAHR_FAE_0040")
	if ziel == "hafen_syrakus" and _einmal("W2_FAHRT_SYRAKUS"):
		zeilen.append("W2_FAHR_FAE_0050")
	if not abwaerts and _einmal("W2_FAHRT_AUFWAERTS"):
		zeilen.append("W2_FAHR_MAX_0060")
	# Getränke: jede Schwelle, die ein Krug überschreitet
	for id in ["traubensaft", "essigkrug"]:
		if _hat(id):
			zeilen.append_array(
				_getraenk_zeilen(_getraenk(_alter(id, von)), _getraenk(_alter(id, ziel)))
			)
	if _hat("grabstein"):
		var a := i
		while a != j:
			a += 1 if abwaerts else -1
			if abwaerts:
				zeilen.append("W2_FAHR_MAX_0200" if a == 1 else "W2_FAHR_MAX_0210")
			elif not "W2_FAHR_MAX_0230" in zeilen:
				zeilen.append("W2_FAHR_MAX_0230")
		if ziel == "hafen_syrakus":
			zeilen.append("W2_FAHR_PIX_0220")
	if _hat("feigensetzling"):
		if abwaerts:
			zeilen.append_array(["W2_FAHR_MAX_0150", "W2_FAHR_PIX_0160"])
			Zustand.setze_wert("W2_FEIGE_ZUSTAND", "feigenbaum")
		else:
			zeilen.append_array(["W2_FAHR_MAX_0170", "W2_FAHR_PIX_0180"])
			Zustand.setze_wert("W2_FEIGE_ZUSTAND", "feigenkern")
	if _hat("feigen"):
		zeilen.append("W2_FAHR_MAX_0190")
	# Abfahrt: Glocke und Sanduhr-Dreh, während der Überfahrt rieselt der Sand
	Klang.geraeusch("zeitfaehre")
	await _sag(zeilen.pop_front())
	Klang.geraeusch("sanduhr")
	zeilen.append(ANKUNFT[ziel])
	await _szene(zeilen)
	# Reife Feigen pflückt Max gleich nach der Ankunft (Review 17.11., R6b: „Baum im Inventar
	# benutzen“ musste man erraten); der Weg über das Inventar bleibt
	if (
		_hat("feigensetzling")
		and Zustand.wert("W2_FEIGE_ZUSTAND", "") == "feigenbaum"
		and not _hat("feigen")
		and not Zustand.geloest("R6b")
	):
		await _szene(["W2_SAND_MAX_0300", "W2_SAND_PIX_0310"])
		await _geben("feigen")
	Zustand.setze_wert("W2_FAEHRE_STEG", ziel)
	Zustand.setze_wert("W2_FAHRTEN", fahrten + 1)
	Spiel.herkunft_raum = "Faehre"
	await R.goto_room(Bauplan.raum_script_name(ziel))


func _getraenk_zeilen(a: int, b: int) -> Array:
	var out := []
	while a != b:
		if b > a:
			out.append(["W2_FAHR_MAX_0090", "W2_FAHR_PIX_0100"][a])
			a += 1
		else:
			out.append(["W2_FAHR_MAX_0130", "W2_FAHR_MAX_0120"][a - 1])
			a -= 1
	if b == 2 and not out.is_empty():
		out.append("W2_FAHR_MAX_0110")
	return out


## Fährtafel: Nahansicht, Max liest die drei Zeilen vor (Notizbuch Seite 2)
func ansehen_faehrtafel(obj, _x) -> bool:
	if obj is Object:
		await obj.ansehen()
	var neu := not "faehrtafel" in Zustand.nahansichten
	await Spiel.nahansicht_zeigen("faehrtafel")
	await _sag("W2_NIL_MAX_0650")
	if neu:
		await _sag("W2_NIL_PIX_0660")
	return true


## Feigensetzling ins Schilf (oder in die Erde am Ufer): lieber nicht
func gegenstand_schilf(_obj, iid) -> bool:
	if iid == "feigensetzling":
		await _sag("W2_SAND_MAX_0390")
		return true
	return false


#endregion


#region Rätsel 2a: Die Hieroglyphen-Botschaft #######################################################
func einstieg_schreiber() -> bool:
	if not _hat("bildtafel") and not Zustand.geloest("R2a"):
		await _geben("bildtafel")
	return false


func ansehen_inschrift(obj, _x) -> bool:
	await obj.ansehen()
	var neu := not "hieroglyphen_grammatik" in Zustand.nahansichten
	await Spiel.nahansicht_zeigen("hieroglyphen_grammatik")
	if neu:
		await _szene(["W2_THRO_MAX_0280", "W2_THRO_PIX_0290"])
	return true


func benutzen_inschrift(obj, x) -> bool:
	return await ansehen_inschrift(obj, x)


func benutzen_inventar_bildtafel(_obj, _x) -> bool:
	await botschaft_legen()
	return true


func kombi_bildtafel_pixel() -> bool:
	await _sag("W2_HIER_MAX_0300")
	return true


func gegenstand_schreiber(_obj, iid) -> bool:
	if iid == "bildtafel":
		await botschaft_legen()
		return true
	return false


## Vier Kacheln nacheinander; der Schreiber liest vor (Pointen nach dem ersten passenden Fall).
func botschaft_legen() -> void:
	if Zustand.geloest("R2a"):
		await Spiel.ersatz()
		return
	if _raum_id() != "thronsaal_ramses":
		await _sag("W2_HIER_MAX_0030")
		return
	var satz := []
	for feld in 4:
		# GD-W2-07: Kacheln gemischt statt Lösung oben, dazu „Doch nicht“ zum Abbrechen
		var w := await Spiel.auswahl_gemischt(
			KACHELN.map(func(k): return "UI_W2_KACHEL_" + k.to_upper()) + ["UI_W2_DOCH_NICHT"],
			0,
			KACHELN.size()
		)
		if w < 0 or w >= KACHELN.size():
			return
		satz.append(KACHELN[w])
	if satz == BOTSCHAFT:
		await _szene(
			["W2_HIER_MAX_0250", "W2_HIER_SCH_0260", "W2_HIER_PIX_0270", "W2_HIER_SCH_0280"]
		)
		Zustand.loese("R2a")
		await _abgeben("bildtafel")
		if Zustand.geloest("R2b"):
			await _audienz()
		return
	var pointe := []
	match satz:
		["krokodil", "katze", "pharao", "mund"]:
			pointe = ["W2_HIER_SCH_0130"]
		["mann", "katze", "pharao", "hand"]:
			pointe = ["W2_HIER_SCH_0140"]
		["mann", "pharao", "katze", "ohr"]:
			pointe = ["W2_HIER_SCH_0150", "W2_HIER_PIX_0160"]
	if pointe.is_empty():
		if satz[0] == "katze" and satz[1] == "mann":
			pointe = ["W2_HIER_PIX_0170"]
		elif "skarabaeus" in satz:
			pointe = ["W2_HIER_SCH_0180"]
		elif satz[2] == "haus":
			pointe = ["W2_HIER_SCH_0190"]
		elif satz[0] == "vogel" and satz[1] == "krokodil":
			pointe = ["W2_HIER_SCH_0200"]
		elif satz[0] == "pharao":
			pointe = ["W2_HIER_SCH_0210"]
		elif satz[3] == "sonne":
			pointe = ["W2_HIER_SCH_0220"]
		elif satz[3] == "wasser":
			pointe = ["W2_HIER_SCH_0230"]
		elif satz[3] == "mund" and satz.slice(0, 3) == BOTSCHAFT.slice(0, 3):
			pointe = ["W2_HIER_SCH_0240"]
	if pointe.is_empty():
		# R5-W2-04: ohne eigene Pointe kein „Ich les es vor“, nur was falsch ist:
		# Reihenfolge (drei Wesen, dann eine Sache) oder Inhalt
		var ordnung: bool = (
			satz.slice(0, 3).all(func(k): return k in WESEN) and not satz[3] in WESEN
		)
		await _sag("W2_HIER_SCH_0126" if ordnung else "W2_HIER_SCH_0125")
		return
	await _szene(["W2_HIER_SCH_0120"] + pointe)


#endregion


#region Rätsel 2b: Das Götter-Duell und die Audienz ################################################
func benutzen_hofkater(_obj, _x) -> bool:
	await _szene(["W2_DUEL_MAX_0010", "W2_DUEL_HOF_0020", "W2_DUEL_MAX_0030"])
	return true


func pixel_hofkater(_obj, _x) -> bool:
	if not Spiel.ist_pixel():
		await _sag("W2_DUEL_MAX_0360")
		return true
	if Zustand.ist("W2_DUELL"):
		await _sag("W2_DUEL_PIX_0040")
		return true
	await _szene(
		[
			"W2_DUEL_PIX_0040",
			"W2_DUEL_HOF_0050",
			"W2_DUEL_PIX_0060",
			"W2_DUEL_HOF_0070",
			"W2_DUEL_PIX_0080",
			"W2_DUEL_MAX_0090",
			"W2_DUEL_MAX_0100"
		]
	)
	Zustand.setze("W2_DUELL")
	if sobek_folgt() and R.current.has_character("Sobek"):
		await _gefolge()
	return true


func gegenstand_hofkater(_obj, iid) -> bool:
	match iid:
		"thunfischdose":
			await _opfergabe()
			return true
		"handy":
			await _sag("W2_DUEL_MAX_0340")
			_baustein("leuchtet")
			return true
		"kugelschreiber":
			await _sag("W2_DUEL_MAX_0330")
			return true
	return false


func gegenstand_opferschale(_obj, iid) -> bool:
	if iid == "thunfischdose":
		await _opfergabe()
		return true
	return false


func _opfergabe() -> void:
	if not Zustand.ist("W2_DUELL"):
		await _sag("W2_DUEL_HOF_0350")
		return
	if Zustand.ist("W2_DUELL_OPFER"):
		await Spiel.ersatz()
		return
	await _szene(["W2_DUEL_MAX_0130", "W2_DUEL_HOF_0140", "W2_DUEL_PIX_0150", "W2_DUEL_PIX_0160"])
	Zustand.setze("W2_DUELL_OPFER")
	await _duell_pruefen()


func _gefolge() -> void:
	await _szene(["W2_DUEL_MAX_0170", "W2_DUEL_HOF_0180", "W2_DUEL_PIX_0190", "W2_DUEL_SOB_0200"])
	Zustand.setze("W2_DUELL_GEFOLGE")
	await _duell_pruefen()


func ansehen_inventar_kaugummi(obj, _x) -> bool:
	if Zustand.ist("W2_DUELL") and not Zustand.geloest("R2b") and _raum_id() == "thronsaal_ramses":
		await _sag("W2_DUEL_MAX_0210")
		return true
	await _wunderding(
		obj, "Gegenstand/Kaugummi", ["W2_INV_MAX_0030", "W2_INV_MAX_0040"], ["nie_alle", "klebt"]
	)
	return true


func benutzen_inventar_kaugummi(_obj, _x) -> bool:
	if (
		Zustand.ist("W2_DUELL")
		and not Zustand.ist("W2_DUELL_WUNDER")
		and _raum_id() == "thronsaal_ramses"
	):
		await _szene(["W2_DUEL_MAX_0220", _kaugummi_sonne, "W2_DUEL_NAR_0230", "W2_DUEL_HOF_0240"])
		await _abgeben("kaugummi")
		_baustein("sonne")
		await _wunder()
		return true
	return false


func benutzen_inventar_brennspiegel(_obj, _x) -> bool:
	# Der Spiegel zählt immer; mit Kaugummi in der Tasche lobt Pixel den sparsamen Weg (Review 17.11.,
	# W2-15: sonst war der Bonus „alle drei Wunderdinge behalten“ unerreichbar)
	if (
		Zustand.ist("W2_DUELL")
		and not Zustand.ist("W2_DUELL_WUNDER")
		and _raum_id() == "thronsaal_ramses"
	):
		await _szene(["W2_DUEL_MAX_0250", CQW2Blitz.bereit, "W2_DUEL_NAR_0260"])
		if _hat("kaugummi"):
			await _sag("W2_DUEL_PIX_0265")
		await _wunder()
		return true
	return false


func _wunder() -> void:
	await _sag("W2_DUEL_RAM_0270")
	Zustand.setze("W2_DUELL_WUNDER")
	await _duell_pruefen()


func _duell_pruefen() -> void:
	if not (
		Zustand.ist("W2_DUELL_OPFER")
		and Zustand.ist("W2_DUELL_GEFOLGE")
		and Zustand.ist("W2_DUELL_WUNDER")
	):
		return
	await _sobek_kommt_an()
	_hofstaat_verneigt_sich()  # neben dem Satz
	await _szene(
		[
			Spiel.z_erste("NAR", "W2_DUEL_NAR_0280"),
			_hofkater_zaehlt,
			Spiel.z_rest("NAR", "W2_DUEL_NAR_0280"),
			"W2_DUEL_HOF_0290"
		]
	)
	_hofkater_zieht_ab()  # nicht abwarten: Pixel kommentiert, während der Kater geht (0300)
	await _szene(["W2_DUEL_PIX_0300", "W2_DUEL_MAX_0310", "W2_DUEL_PIX_0320"])
	Zustand.loese("R2b")
	Spiel.figur_hier("Hofkater", false)
	if Zustand.geloest("R2a"):
		await _audienz()


## Sobek kriecht erst zu Ende, bevor er sich verbeugt: Die Geste brach sonst den Gang ab, und er glitt liegend durch
## den Saal (Runde 1.1.2027).
func _sobek_kommt_an() -> void:
	if CQFigur.gesten_aus() or not R.current.has_character("Sobek"):
		return
	var sobek := C.get_character("Sobek") as CQFigur
	while is_instance_valid(sobek) and sobek.laeuft_gerade() and not CQFigur.gesten_aus():
		await R.get_tree().process_frame


## W2_DUEL_NAR_0280: Sobek verbeugt sich laut Gestentabelle, Schreiber und Fächerwedler senken den Kopf (Runde 9, B36)
func _hofstaat_verneigt_sich() -> void:
	if CQFigur.gesten_aus():
		return
	for k: String in ["Schreiber", "Faecherwedler"]:
		if is_instance_valid(R.current) and R.current.has_character(k):
			var f := C.get_character(k) as CQFigur
			if f and f.hat_animation("verneigen"):
				f.geste("verneigen", false)


## „Der Hofkater zählt nach. Dreimal.“: Die Kamera ist schon bei ihm, der Schwanz zuckt (30.12.2026: vorher stand
## der Satz über dem leeren linken Saal).
func _hofkater_zaehlt() -> void:
	if CQFigur.gesten_aus() or not R.current.has_character("Hofkater"):
		return
	var kater := C.get_character("Hofkater") as CQFigur
	if kater:
		await Spiel.kamera_zu(kater.global_position.x, 290.0)
		kater.geste("schwanz_zucken", false)


## R2b: der Hofkater zieht beleidigt ab (W2-B02, Bewegung „weggehen“) zur Tür zum Nil-Delta. Den
## Satz sagt er noch im Sitzen, danach steht er einmal auf (Fund B29, 27.12.2026).
func _hofkater_zieht_ab() -> void:
	if (
		CQFigur.gesten_aus()
		or not is_instance_valid(R.current)
		or not R.current.has_character("Hofkater")
	):
		return
	var kater = C.get_character("Hofkater")
	if not kater is CQFigur:
		return
	var tuer: Vector2 = (
		R.current.get_marker_position("VonNilDelta")
		if R.current.has_marker("VonNilDelta")
		else kater.position + Vector2(-320, 0)
	)
	if kater.hat_animation("aufstehen"):
		await kater.geste("aufstehen")
	await kater.laufen_zu(tuer, 55.0)
	await kater.ausblenden_und_weg()


func _audienz() -> void:
	if audienz():
		return
	await _szene(
		[
			"W2_AUDI_RAM_0010",
			"W2_AUDI_MAX_0020",
			"W2_AUDI_RAM_0030",
			"W2_AUDI_PIX_0040",
			"W2_AUDI_RAM_0050",
			"W2_AUDI_MAX_0060",
			"W2_AUDI_RAM_0070",
			"W2_AUDI_MAX_0080",
			"W2_AUDI_PIX_0090",
			"W2_AUDI_MAX_0095",
			"W2_AUDI_RAM_0100",
			"W2_AUDI_MAX_0110"
		]
	)
	Zustand.setze("W2_AUDIENZ")


## Vor der Audienz empfängt Ramses nur schriftlich.
func benutzen_ramses(_obj, _x) -> bool:
	if not audienz():
		# R5-W2-05: nach der Botschaft (R2a) antwortet Ramses selbst
		await _sag("W2_THRO_RAM_0055" if Zustand.geloest("R2a") else "W2_THRO_SCH_0050")
		return true
	return false


## Der Teller neben dem Thron ist erst nach der Audienz zu haben.
func benutzen_pharaonenteller(_obj, _x) -> bool:
	if not audienz():
		await Spiel.ersatz()
		return true
	return false


#endregion


#region Rätsel 3: Der Passierschein ################################################################
func option_beamter_1_0210() -> bool:
	await _hermes_im_buero()
	return false


func option_beamter_2_0310() -> bool:
	await _hermes_im_buero()
	return false


## Hermes joggt durch die Tür links herein.
func _hermes_joggt_herein() -> void:
	var hermes := C.get_character("Hermes")
	var raum := R.current as CQRaum
	if hermes == null or raum == null or not raum.has_marker("Hermes"):
		return
	var ziel: Vector2 = raum.get_marker_position("Hermes")
	if is_instance_valid(D.current_dialog):  # im Gespräch regelt Popochiu die Eingabe selbst
		Spiel.hinstellen(hermes, Vector2(-40, ziel.y))
		await (hermes as CQFigur).laufen_zu(ziel, 125.0, "joggen")
	else:
		await _figur_laeuft("Hermes", Vector2(-40, ziel.y), ziel, 125.0, "joggen")


func _hermes_im_buero() -> void:
	if not _einmal("W2_HERMES_IM_BUERO"):
		return
	Spiel.regel_wert("zustand_anwenden", R.current)
	await _hermes_joggt_herein()
	var gruss := "W2_BUER_HER_0332" if Zustand.ist("W2_HERMES_BUERO_GESAGT") else "W2_BUER_HER_0330"
	await _szene([gruss, "W2_BUER_MAX_0340", "W2_BUER_HER_0350", "W2_BUER_PIX_0360"])


func ansehen_aushang(obj, _x) -> bool:
	await obj.ansehen()
	var neu := not "aushang" in Zustand.nahansichten
	await Spiel.nahansicht_zeigen("aushang")
	if neu:
		await _szene(["W2_BUER_MAX_0090", "W2_BUER_PIX_0100"])
	return true


func kombi_kugelschreiber_leeres_formular() -> bool:
	if Zustand.geloest("R3b"):
		await _sag("W2_BUER_MAX_0375")
		return true
	await _sag("W2_BUER_MAX_0370")
	_baustein("schreibt")
	if not audienz():
		return true
	await _rundschreiben("mit Kugelschreiber", ["W2_BUER_MAX_0380"])
	await _abgeben("kugelschreiber")
	await _abgeben("leeres_formular")
	return true


func kombi_tintenfass_papyrusblatt() -> bool:
	if Zustand.geloest("R3b"):
		await _sag("W2_BUER_MAX_0375")
		return true
	await _sag("W2_BUER_MAX_0390")
	if not audienz():
		return true
	await _rundschreiben("mit Tinte", ["W2_BUER_MAX_0400"])
	await _abgeben("tintenfass")
	await _abgeben("papyrusblatt")
	return true


func gegenstand_formularberg(_obj, iid) -> bool:
	if iid == "socke" and audienz() and not Zustand.geloest("R3a") and not Zustand.geloest("R3b"):
		await _rundschreiben(
			"gefunden",
			[
				"W2_BUER_MAX_0410",
				_beamter_schlaeft,
				"W2_BUER_NAR_0420",  # zur zweiten Blase fliegen die Rollen (_formularberg_wirbel)
				"W2_BUER_MAX_0430",
				"W2_BUER_PIX_0440"
			]
		)
		return true
	return false


## Beamter 1 nickt ein, bevor die Socke wirbelt; „wacht kurz auf und schläft wieder ein“ steht in
## gesten_welt_2.gd an der zweiten Blase.
func _beamter_schlaeft() -> void:
	var b = C.get_character("Beamter1")
	if b is CQFigur and b.hat_animation("einnicken") and not CQFigur.gesten_aus():
		b.geste("einnicken", false, CQFigur.GESTE_HALTEN)
	if not Spiel.zeile_gesagt.is_connected(_formularberg_wirbel):
		Spiel.zeile_gesagt.connect(_formularberg_wirbel)


func _formularberg_wirbel(blase: String) -> void:
	if blase == "W2_BUER_NAR_0420":
		CQW2Fluege.socke_wirbelt()
	if blase != "W2_BUER_NAR_0420_2":
		return
	Spiel.zeile_gesagt.disconnect(_formularberg_wirbel)
	_formularberg_staub()
	CQW2Fluege.rollen_fliegen()


## Die Socke wirbelt durch den Formularberg: zwei Staubwolken über dem Berg.
func _formularberg_staub() -> void:
	if CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return
	var pfad := "res://grafik/ambiente/effekt_staubwolke.png"
	CQEffekte.bildfolge(R.current, pfad, 5, Vector2(545, 160), 6.0, 50, 0.25, 2.4)
	get_tree().create_timer(0.4).timeout.connect(
		func():
			if is_instance_valid(R.current):
				CQEffekte.bildfolge(R.current, pfad, 5, Vector2(605, 225), 6.0, 50, 0.25, 2.0)
	)


func _rundschreiben(art: String, zeilen: Array) -> void:
	await _szene(zeilen)
	Zustand.setze_wert("W2_RUNDSCHREIBEN", art)
	await _geben("rundschreiben")
	Zustand.loese("R3a")


func gegenstand_beamter_1(obj, iid) -> bool:
	return await _schalter(obj, iid)


func gegenstand_beamter_2(obj, iid) -> bool:
	if iid == "kugelschreiber":
		await _sag("W2_BUER_BE2_0560")
		_baustein("schreibt")
		return true
	return await _schalter(obj, iid)


func _schalter(_obj, iid) -> bool:
	if iid in ["rundschreiben", "empfehlungsschreiben"] and Zustand.geloest("R3b"):
		await _sag("W2_BUER_MAX_0375")
		return true
	match iid:
		"rundschreiben":
			await _szene(
				[
					"W2_BUER_MAX_0450",
					"W2_BUER_BE2_0460",
					"W2_BUER_BE1_0470",
					"W2_BUER_BE2_0480",
					"W2_BUER_BE1_0490",
					"W2_BUER_NAR_0500",
					"W2_BUER_BE2_0510"
				]
			)
			await _abgeben("rundschreiben")
		"empfehlungsschreiben":
			await _szene(["W2_BUER_MAX_0530", "W2_BUER_BE2_0540", "W2_BUER_BE1_0550"])
			await _abgeben("empfehlungsschreiben")
		_:
			return false
	await _geben("startpass")
	Zustand.loese("R3b")
	# Hermes leiht Max gleich seine Sandalen
	Zustand.setze("W2_HERMES_IM_BUERO")
	Spiel.regel_wert("zustand_anwenden", R.current)
	await _hermes_joggt_herein()
	await _szene(["W2_BUER_MAX_0600", "W2_BUER_HER_0610"])
	await _geben("sandalen")
	return true


#endregion


#region Rätsel 4: Das Olivenöl #####################################################################
func gegenstand_nebet(_obj, iid) -> bool:
	match iid:
		"kaugummi":
			if Zustand.geloest("R4"):
				return false
			await _szene(
				[
					"W2_KUCH_MAX_0270",
					"W2_KUCH_NEB_0280",
					"W2_KUCH_NEB_0290",
					"W2_KUCH_PIX_0300",
					"W2_KUCH_NEB_0310"
				]
			)
			await _abgeben("kaugummi")
			_baustein("nie_alle")
			await _oel()
			return true
		"fladen":
			if Zustand.wert("W2_FLADEN", "") != "mit Kruste":
				await _sag("W2_KUCH_MAX_0470")
				return true
			await _szene(["W2_KUCH_MAX_0400", "W2_KUCH_NEB_0410", "W2_KUCH_PIX_0420"])
			await _abgeben("fladen")
			await _oel()
			return true
	return false


func _oel() -> void:
	await _geben("olivenoel")
	Zustand.loese("R4")


## Pixel sagt sein Rezept an, sobald Nebet nach einem Rezept gefragt wurde (0240)
func benutzen_pixel(_obj, _x) -> bool:
	if (
		_raum_id() == "palastkueche"
		and not Zustand.geloest("R4")
		and _option_gewaehlt("Nebet", "0230")
		and _einmal("W2_REZEPT")
	):
		await _sag("W2_KUCH_PIX_0320")
		return true
	return false


func _option_gewaehlt(dialog_sn: String, id: String) -> bool:
	var d: PopochiuDialog = D.get_instance(dialog_sn)
	if not is_instance_valid(d):
		return false
	var o := d.get_option(id)
	return is_instance_valid(o) and o.used


func kombi_brot_datteln() -> bool:
	await _sag("W2_KUCH_MAX_0360")
	await _abgeben("brot")
	await _abgeben("datteln")
	Zustand.setze_wert("W2_FLADEN", "mit Datteln")
	await _geben("fladen")
	return true


func kombi_fladen_zwiebel() -> bool:
	if Zustand.wert("W2_FLADEN", "") != "mit Datteln":
		return false
	await _sag("W2_KUCH_MAX_0370")
	await _abgeben("zwiebel")
	Zustand.setze_wert("W2_FLADEN", "roh")
	return true


## Nebet wehrt ab, solange das Öl nicht verdient ist
func benutzen_oelkruege(_obj, _x) -> bool:
	if Zustand.geloest("R4"):
		return false
	await _sag("W2_KUCH_NEB_0070")
	return true


func gegenstand_lehmoefen(_obj, iid) -> bool:
	if iid == "pixel":
		await _sag("W2_KUCH_PIX_0480")
		return true
	if iid == "fladen" and Zustand.wert("W2_FLADEN", "") == "mit Datteln":
		await _sag("W2_KUCH_MAX_0385")  # GD-W2-12: ohne Zwiebel noch nicht nach Pixels Rezept
		return true
	if iid == "fladen" and Zustand.wert("W2_FLADEN", "") == "roh":
		await _szene(["W2_KUCH_MAX_0380", "W2_KUCH_PIX_0390"])
		Zustand.setze_wert("W2_FLADEN", "mit Kruste")
		return true
	return false


func kombi_olivenoel_sandalen() -> bool:
	if Zustand.ist("W2_SANDALEN_GEOELT"):
		return false
	await _szene(["W2_BUER_MAX_0630", "W2_BUER_PIX_0640"])
	Zustand.setze("W2_SANDALEN_GEOELT")
	return true


#endregion


#region Rätsel 5: Archimedes' Krone und das Training ###############################################
func option_hieron_0470() -> bool:
	if not Zustand.geloest("R5") and not _hat("krone"):
		await _geben_beide("krone", "goldbarren")
	return false


func sichtbar_hieron_0470() -> Variant:
	return not Zustand.geloest("R5")


func kombi_krone_waage() -> bool:
	await _sag("W2_KRON_MAX_0040")
	Zustand.setze("W2_KRONE_AUF_WAAGE")
	return true


func kombi_goldbarren_waage() -> bool:
	if Zustand.ist("W2_KRONE_AUF_WAAGE"):
		await _szene(["W2_KRON_MAX_0050", "W2_KRON_ARC_0060"])
	else:
		await _sag("W2_KRON_MAX_0260")
	return true


func gegenstand_badewanne(_obj, iid) -> bool:
	match iid:
		"pixel":
			await _szene(["W2_KRON_MAX_0210", "W2_KRON_PIX_0220"])
			return true
		"thunfischdose":
			await _sag("W2_KRON_MAX_0230")
			return true
		"brennspiegel":
			await _sag("W2_KRON_MAX_0270")
			return true
		"krone":
			await _sag("W2_KRON_MAX_0070")
			Zustand.setze_wert("W2_GETAUCHT", "krone")
			return true
		"goldbarren":
			await _sag("W2_KRON_MAX_0090")
			Zustand.setze_wert("W2_GETAUCHT", "goldbarren")
			return true
		"messbecher":
			match Zustand.wert("W2_GETAUCHT", ""):
				"krone":
					await _sag("W2_KRON_MAX_0080")
					Zustand.setze("W2_KRONE_GEMESSEN")
				"goldbarren":
					await _sag("W2_KRON_MAX_0100")
					Zustand.setze("W2_BARREN_GEMESSEN")
				_:
					await _sag("W2_KRON_MAX_0250")
					return true
			if Zustand.ist("W2_KRONE_GEMESSEN") and Zustand.ist("W2_BARREN_GEMESSEN"):
				await _heureka()
			return true
	return false


func _heureka() -> void:
	# Heureka: Archimedes im Handtuch macht einen Freudensprung (heureka_posen, vor 0130) und rennt
	# aus der Werkstatt (Animation „heureka“)
	await _szene(["W2_KRON_MAX_0110", "W2_KRON_ARC_0120"])
	var arc = C.get_character("Archimedes")
	if arc != null and arc.has_method("grafik_laden"):
		var start: Vector2 = arc.position
		CQW2Fluege.gewand(arc)
		arc.grafik_laden("archimedes_handtuch")
		arc.geste("heureka_posen", false)  # Sprung und Ruf zusammen (Runde 9, B31)
		await _szene(["W2_KRON_ARC_0130"])
		await _figur_laeuft(
			"Archimedes", start, Vector2(_raum_breite() + 80, start.y), 300.0, "heureka"
		)
		Spiel.figur_hier("Archimedes", false)
		await _szene(
			["W2_KRON_HIE_0140", "W2_KRON_PIX_0150", "W2_KRON_MAX_0160", "W2_KRON_HIE_0170"]
		)
		# „sobald er zurück ist. Und angezogen.“: Er hat keinen Gang, also vergeht die Zeit im Schwarzen
		await Spiel.zeitsprung(
			func():
				if R.current.has_node("Props/Gewand"):
					R.current.get_node("Props/Gewand").queue_free()
				arc.grafik_laden("")
				Spiel.figur_hier("Archimedes", true, start)
		)
	else:
		await _szene(["W2_KRON_ARC_0130"])
		await _szene(
			["W2_KRON_HIE_0140", "W2_KRON_PIX_0150", "W2_KRON_MAX_0160", "W2_KRON_HIE_0170"]
		)
	await _abgeben("krone")
	await _abgeben("goldbarren")
	Zustand.loese("R5")
	# Trainings-Szene: dreimal am Hebel, beim dritten Mal „Noch mal.“
	# R5-AN-67: Max setzt sich an den Wurfhebel und fliegt jedes Mal sichtbar im Bogen; die drei Würfe
	# unterscheiden sich wie im Text (Gesicht im Sand, fast auf den Füßen, steht)
	await _szene(
		[
			"W2_TRAI_ARC_0010",
			"W2_TRAI_MAX_0020",
			"W2_TRAI_ARC_0030",
			_zum_hebel,
			"W2_TRAI_MAX_0040",
			_katapult_los.bind(1),
			"W2_TRAI_NAR_0050",
			"W2_TRAI_PIX_0060",
			"W2_TRAI_ARC_0070",
			"W2_TRAI_MAX_0080",
			_aus_dem_sand,
			_zum_hebel,
			_katapult_los.bind(2),
			"W2_TRAI_NAR_0090",
			_katapult_zu_ende,
			"W2_TRAI_ARC_0100",
			_aus_dem_sand,  # „Noch mal.“: steht von selbst auf
			"W2_TRAI_MAX_0110",
			"W2_TRAI_PIX_0120",
			_zum_hebel,
			"W2_TRAI_MAX_0130",
			"W2_TRAI_PIX_0140",
			_katapult_los.bind(3),
			"W2_TRAI_NAR_0150",
			"W2_TRAI_ARC_0160",
			"W2_TRAI_MAX_0170",
			"W2_TRAI_PIX_0180"
		]
	)


## Platz auf dem Wurfhebel (Layout: Hebel bei x 440, Laufziel 445/290)
const HEBEL_PIXEL := Vector2(372, 344)
const HEBEL_SITZ := Vector2(457, 296)  # Max sitzt auf dem Drehklotz (Sitz liegt 37 px links der Füße)
## Landeplätze der drei Würfe: kurz (zwei Meter), weiter Bogen, sauber
const FLUG_ZIEL := [Vector2(495, 346), Vector2(540, 350), Vector2(528, 348)]  # vorn, vor Pixel
const FLUG_HOEHE := [40.0, 110.0, 95.0]


func _zum_hebel() -> void:
	var mx := C.get_character("Max") as CQFigur
	if CQFigur.gesten_aus() or mx == null or not mx.is_inside_tree():
		return
	# Pixel räumt die Landebahn, sonst liegt Max halb auf ihm (Runde 9)
	var kater := C.get_character("Pixel") as CQFigur
	if kater and kater.visible and kater.position.x > HEBEL_PIXEL.x + 12.0:
		kater.laufen_zu(HEBEL_PIXEL, 90.0)
	if mx.position.distance_to(HEBEL_SITZ) > 6.0:
		await mx.laufen_zu(HEBEL_SITZ, 110.0)
	mx.schauen_zu(HEBEL_SITZ.x + 100.0)


var _katapult_fliegt := false


## Der Wurf läuft neben dem Erzählsatz her (Runde 9, B32: Vorher lag Max schon wieder auf den Füßen,
## bevor „Der Hebel schnellt hoch“ zu hören war).
func _katapult_los(nr: int) -> void:
	_katapult_fliegt = true
	_katapult_nebenher(nr)  # ohne await: Die Szene spricht sofort weiter


func _katapult_nebenher(nr: int) -> void:
	if not CQFigur.gesten_aus():
		await get_tree().create_timer(0.35).timeout  # „Der Hebel …“ ist zu hören, dann schnellt er
	await _katapult_flug(nr)
	_katapult_fliegt = false


func _katapult_zu_ende() -> void:
	while _katapult_fliegt and not CQFigur.gesten_aus():
		await get_tree().process_frame


## Ein Wurf: Max fliegt mit der Katapult-Geste im Bogen vom Hebel zum Landeplatz. Wurf 1 endet im Sand,
## Wurf 2 fast auf den Füßen (wackeln, dann doch im Sand), Wurf 3 steht. Nach 1 und 2 bleibt er liegen, bis
## _aus_dem_sand() kommt („weil ich eh schon im Sand liege“).
func _katapult_flug(nr: int) -> void:
	var mx := C.get_character("Max") as CQFigur
	if CQFigur.gesten_aus() or mx == null or not mx.is_inside_tree():
		return
	var start := mx.position
	var ziel: Vector2 = FLUG_ZIEL[nr - 1]
	var hoehe: float = FLUG_HOEHE[nr - 1]
	await Wurfhebel.schnellt(mx)
	mx.geste("katapult", false)
	var t := mx.create_tween()
	(
		t
		. tween_method(
			func(k: float):
				if is_instance_valid(mx):
					mx.position = start.lerp(ziel, k) + Vector2(0, -hoehe * 4.0 * k * (1.0 - k))
					if mx.has_method("sync_buffered_position"):
						mx.sync_buffered_position(),
			0.0,
			1.0,
			0.45 + hoehe / 300.0
		)
		. set_trans(Tween.TRANS_LINEAR)
	)
	await t.finished
	match nr:
		1:
			await mx.geste("fallen", true, CQFigur.GESTE_HALTEN)
		2:
			await mx.geste("wackeln", true, CQFigur.GESTE_HALTEN)  # ohne Standbild vor dem Fallen
			await mx.geste("fallen", true, CQFigur.GESTE_HALTEN)
		_:
			mx.geste_ende()  # Prüffund 809: nicht in der Flugpose stehen bleiben, die Folge endet am Scheitel


## Vollprüfung 24.12.: nicht aus dem Liegen direkt in den Stand springen, sondern aufstehen. Liegepose und
## Anfang des Aufstehens liegen im Blatt versetzt: verschoben beginnen und beim Aufstehen auf den Fußpunkt
## zurückgleiten (wie Dorfplatz, _max_steht_auf).
func _aus_dem_sand() -> void:
	await _katapult_zu_ende()
	var mx := C.get_character("Max") as CQFigur
	if CQFigur.gesten_aus() or mx == null or not mx.is_inside_tree() or not mx.geste_gehalten:
		return
	if not mx.hat_animation("vom_boden_aufstehen"):
		mx.geste_ende()
		return
	var bild := mx.get_node("Sprite2D") as Sprite2D
	bild.position.x = -mx.bild_versatz(
		mx.letztes_bild("fallen"), mx.sheet_bild("vom_boden_aufstehen", 0)
	)
	var dauer: float = mx.get_node("AnimationPlayer").get_animation("vom_boden_aufstehen").length
	mx.create_tween().tween_property(bild, "position:x", 0.0, maxf(0.2, dauer)).set_trans(
		Tween.TRANS_SINE
	)
	await mx.geste("vom_boden_aufstehen")
	bild.position.x = 0.0


#endregion


#region Wettkampftag 1 (R12): Sandalen-Lauf und Archimedes' Hebel ##################################
func benutzen_startlinie(_obj, _x) -> bool:
	if Zustand.geloest("R13"):
		return false
	if not _hat("startpass") and not Zustand.geloest("R12"):
		await _sag("W2_STAD_MAX_0280")
		return true
	if not Zustand.geloest("R12"):
		if Zustand.ist("W2_TAG1_LAEUFT"):
			await Spiel.ersatz()
		elif not Zustand.geloest("R5"):
			await _sag("W2_STAD_MAX_0290")
		elif not Zustand.ist("W2_SANDALEN_GEOELT") and _einmal("W2_RIEMEN_ERINNERT"):
			# Prüffund 73: einmal an die trockenen Riemen erinnern, beim zweiten Mal startet Tag 1
			await _sag("W2_STAD_MAX_0285")
		else:
			await _tag_1()
		return true
	if not (Zustand.geloest("R7") and Zustand.geloest("R9") and Zustand.geloest("R10b")):
		# Erst die allgemeine Zeile, danach das erste fehlende Teil (Review 17.11., W2-36)
		await _sag("W2_STAD_MAX_0300")
		if not Zustand.geloest("R7"):
			await _sag("W2_STAD_MAX_0301")
		elif not Zustand.geloest("R9"):
			await _sag("W2_STAD_MAX_0302")
		else:
			await _sag("W2_STAD_MAX_0303")
		return true
	if not Zustand.geloest("R6b") and _einmal("W2_WEDLER_ERINNERT"):
		await _sag("W2_STAD_MAX_0310")
		return true
	await _finaltag()
	return true


func _tag_1() -> void:
	Zustand.setze("W2_TAG1_LAEUFT")
	await Spiel.zeitsprung(Spiel.regel_wert.bind("zustand_anwenden", R.current))
	var geoelt := Zustand.ist("W2_SANDALEN_GEOELT")
	var z := func(id: String) -> Callable: return Spiel.z(id.split("_")[2], id)
	# R5-AN-63, R5-W2-25: Leonidas rennt bei „MARATHON!“ los, nicht nach der ganzen Erzählung, und Max
	# läuft die Bahn entlang, während der Erzähler den Lauf beschreibt.
	var lauf := [
		z.call("W2_TAG1_RAM_0010"),
		_leonidas_los,
		z.call("W2_TAG1_LEO_0020"),
		z.call("W2_TAG1_MAX_0030"),
		z.call("W2_TAG1_LEO_0040")
	]
	if geoelt:
		lauf += [
			z.call("W2_TAG1_MAX_0050"),
			_bahn_los.bind("walk"),
			z.call("W2_TAG1_NAR_0060"),
			z.call("W2_TAG1_PIX_0070"),
			_bahn_ende,
			z.call("W2_TAG1_NAR_0080"),
			z.call("W2_TAG1_MAX_0090")
		]
	else:
		lauf += [
			_barfuss_im_sand,
			CQW2Fluege.sandalen,  # R6-FA-06: eine Richtung Agora, eine Richtung Sonne
			z.call("W2_TAG1_NAR_0100"),
			z.call("W2_TAG1_MAX_0110"),
			_bahn_los.bind("barfuss"),
			z.call("W2_TAG1_NAR_0060"),
			_bahn_ende,
			z.call("W2_TAG1_PIX_0120"),
			z.call("W2_TAG1_MAX_0130")
		]
	lauf += [
		z.call("W2_TAG1_RAM_0140"),
		z.call("W2_TAG1_LEO_0150"),
		z.call("W2_TAG1_MAX_0160"),
		z.call("W2_TAG1_PIX_0170"),
		_barfuss.bind(false),  # solange die Kamera bei Pixel ist: Max hat seine Schuhe wieder an
		z.call("W2_HEBL_ARC_0010")
	]
	if geoelt:
		Spiel.zeile_gesagt.connect(_riemen_reissen)
	await Spiel.szene(lauf)
	if geoelt:
		Spiel.zeile_gesagt.disconnect(_riemen_reissen)
	_barfuss(false)
	_leonidas_zurueck()  # falls übersprungen
	await _abgeben("sandalen")
	Zustand.setze("W2_LAUF_GEOELT", geoelt)
	Zustand.setze_wert("W2_KORB", [])


## Tag 1: Leonidas rennt los und biegt falsch ab (LEO 0020), die Schildkröte kriecht an allen vorbei
## (NAR 0060). Die Bewegungen waren gebaut, aber nie aufgerufen (Review 17.11., W2-38).
var _leo_start := Vector2.ZERO
var _bahn_laeuft := 0


func _leonidas_los() -> void:
	if not is_instance_valid(R.current) or not R.current.has_character("Leonidas"):
		return
	var leo := C.get_character("Leonidas") as CQFigur
	_leo_start = leo.position
	_leo_rennt(leo)


func _leo_rennt(leo: CQFigur) -> void:
	# links aus dem Bild, „falsch abgebogen“; zur Siegerehrung (RAM 0140) steht er wieder an seinem Platz
	await leo.laufen_zu(Vector2(-80, leo.position.y), 260.0, "losrennen")
	if is_instance_valid(leo) and _leo_start != Vector2.ZERO:
		leo.visible = false


func _leonidas_zurueck() -> void:
	if (
		_leo_start == Vector2.ZERO
		or not is_instance_valid(R.current)
		or not R.current.has_character("Leonidas")
	):
		return
	var leo := C.get_character("Leonidas") as CQFigur
	Spiel.hinstellen(leo, _leo_start)  # AP-04, R5-W2-24: mit Abgleich, sonst zurück auf −80
	leo.visible = true
	leo.schauen_zu(_leo_start.x - 100.0)
	_leo_start = Vector2.ZERO


## Max und die Schildkröte laufen gleichzeitig die Bahn entlang nach links (Kamera folgt Max); die
## Erzählzeile läuft dabei. _bahn_ende wartet, bis beide angekommen sind, und holt Leonidas zurück.
## Runde 9 (Tempo): Der Lauf war nach 3,5 Sekunden vorbei, der Erzähler brauchte 9. Jetzt laufen beide zuerst
## nebeneinander, und erst zu „Die Schildkröte überholt ihn. Kurz. Dann er sie. Dann sie ihn.“ passiert das auch.
const BAHN_LAENGE := 580.0
const BAHN_TEMPO := 84.0
## Vorsprung der Schildkröte vor Max in Pixeln: am Start, beim Nebeneinander, danach beim Überholen
const BAHN_NEBEN := -34.0
const BAHN_WECHSEL: Array[float] = [46.0, -40.0, 58.0]


func _bahn_los(gang: String) -> void:
	if not is_instance_valid(R.current):
		return
	var kroete: CQFigur = (
		C.get_character("Schildkroete") if R.current.has_character("Schildkroete") else null
	)
	_bahn_laeuft = 0
	if not is_instance_valid(C.Max):
		return
	var p: Vector2 = C.Max.position
	var ziel := Vector2(maxf(120.0, p.x - BAHN_LAENGE), p.y)
	_bahn_laeuft += 1
	_laeuft_und_fertig(C.Max, ziel, BAHN_TEMPO, gang)
	if kroete:
		_bahn_laeuft += 1
		_kroete_laeuft(kroete, ziel)


func _laeuft_und_fertig(f: CQFigur, ziel: Vector2, tempo: float, gang: String) -> void:
	await f.laufen_zu(ziel, tempo, gang)
	_bahn_laeuft -= 1


## Die Schildkröte läuft mit Abstand zu Max mit und wechselt dreimal die Führung; am Ende liegt sie vorn
## („Letzter, hinter der Schildkröte“, Runde 9, B38).
func _kroete_laeuft(kroete: CQFigur, max_ziel: Vector2) -> void:
	var ende := Vector2(max_ziel.x - BAHN_WECHSEL[2], kroete.position.y)
	if CQFigur.gesten_aus() or not kroete.is_inside_tree() or not kroete.hat_animation("rennen"):
		Spiel.hinstellen(kroete, ende)
		_bahn_laeuft -= 1
		return
	kroete.geste_halten("rennen", 60.0, false)
	kroete.schauen_zu(ende.x)
	var vor: float = C.Max.position.x - kroete.position.x
	var von := vor
	var nach := BAHN_NEBEN
	var dauer := 2.4
	var zeit := 0.0
	var wechsel := -1
	while is_instance_valid(kroete) and is_instance_valid(C.Max) and not E.cutscene_skipped:
		await get_tree().process_frame
		var rest: float = C.Max.position.x - max_ziel.x
		if wechsel < 0 and ("W2_TAG1_NAR_0060_2" in Spiel.protokoll.slice(-1) or rest < 200.0):
			wechsel = 0
			dauer = maxf(0.6, rest / BAHN_TEMPO / 3.0)
			von = vor
			nach = BAHN_WECHSEL[0]
			zeit = 0.0
		zeit += Spiel.get_process_delta_time()
		vor = lerpf(von, nach, smoothstep(0.0, 1.0, minf(1.0, zeit / dauer)))
		if wechsel >= 0 and zeit >= dauer:
			wechsel += 1
			if wechsel >= BAHN_WECHSEL.size():
				break
			von = vor
			nach = BAHN_WECHSEL[wechsel]
			zeit = 0.0
		kroete.position.x = C.Max.position.x - vor
		kroete.sync_buffered_position()
	if is_instance_valid(kroete):
		kroete.geste_ende()
		Spiel.hinstellen(kroete, ende)
	_bahn_laeuft -= 1


## Ohne Sandalen bleibt Max bis zum Ende von Tag 1 barfuß (Runde 9, B37)
func _barfuss(an := true) -> void:
	var m := C.Max as CQFigur
	if not is_instance_valid(m) or not m.hat_animation("stand_barfuss"):
		return
	m.idle_animation = "stand_barfuss" if an else "idle"
	m.talk_animation = "talk_barfuss" if an else "talk"
	if m.is_inside_tree() and not m.geste_laeuft and not m.is_moving and not m.is_talking:
		m._play_idle()


## Mit geölten Riemen reißen die Sandalen erst im Ziel (Folgeblase W2_TAG1_NAR_0080_2)
func _riemen_reissen(zeile: String) -> void:
	if zeile == "W2_TAG1_NAR_0080_2":
		_barfuss()
		CQW2Fluege.sandalen()


func _bahn_ende() -> void:
	while _bahn_laeuft > 0 and not E.cutscene_skipped and not Spiel.testmodus:
		await get_tree().process_frame
	_leonidas_zurueck()


func get_tree() -> SceneTree:
	return Engine.get_main_loop() as SceneTree


## Hebel-Minispiel: Gegenstände (und Pixel) in den Korb, dann abspringen.
func gegenstand_wurfhebel(_obj, iid) -> bool:
	if not Zustand.ist("W2_TAG1_LAEUFT") or _raum_id() != "stadion":
		return false
	var korb := _liste("W2_KORB")
	if iid in korb:
		await Spiel.ersatz()
		return true
	if iid in HEBEL_KOMMENTAR:
		await _sag(HEBEL_KOMMENTAR[iid])
	else:
		await Spiel.ersatz()
		return true
	match iid:
		"thunfischdose":
			await _sag("W2_HEBL_PIX_0030")  # Pixel holt sie sofort wieder heraus
			return true
		"pixel":
			await _sag("W2_HEBL_PIX_0200")
	korb.append(iid)
	Zustand.setze_wert("W2_KORB", korb)
	return true


func pixel_wurfhebel(obj, _x) -> bool:
	if Zustand.ist("W2_TAG1_LAEUFT") and _raum_id() == "stadion":
		return await gegenstand_wurfhebel(obj, "pixel")
	return false


## Der Hebel öffnet seine Spielfläche: Taschen und Korb, Winkel, Absprung. Jeder Zug kommt von
## dort zurück; die Kommentare und Fehlversuche bleiben dieselben wie beim Benutzen im Raum.
func benutzen_wurfhebel(_obj, _x) -> bool:
	if not Zustand.ist("W2_TAG1_LAEUFT") or _raum_id() != "stadion":
		return false
	var hebel := CQHebel.new(
		GEWICHT, _liste("W2_KORB"), int(Zustand.wert("W2_WINKEL", CQHebel.MITTEL))
	)
	var feld := Spiel.minispiel_oeffnen(HEBEL_FELD)
	feld.zeigen(hebel, _hebel_taschen())
	var ende := ""  # "treffer", "nachsicht" (Tag 1 endet) oder "zu" (später weiter)
	while ende.is_empty():
		var zug: Array = await feld.naechster_zug()
		match str(zug[0]):
			"rein":
				await gegenstand_wurfhebel(null, str(zug[1]))
			"raus":
				var korb := _liste("W2_KORB")
				korb.erase(str(zug[1]))
				Zustand.setze_wert("W2_KORB", korb)
			"winkel":
				Zustand.setze_wert("W2_WINKEL", int(zug[1]))
			"leeren":
				Zustand.setze_wert("W2_KORB", [])
			"sprung":
				ende = await _hebel_sprung(feld, hebel)
			_:
				ende = "zu"
		hebel.korb = _liste("W2_KORB")
		hebel.winkel = int(Zustand.wert("W2_WINKEL", CQHebel.MITTEL))
		if ende.is_empty():
			feld.neu_aufstellen()
	Spiel.minispiel_schliessen()
	Klang.raum_musik(_raum_id())
	if ende != "zu":
		await _tag_1_ende(ende == "treffer")
	return true


## Was Max in den Korb legen kann: alles aus seinen Taschen, wozu Archimedes etwas sagt, und Pixel.
func _hebel_taschen() -> Array:
	var out := []
	for id in HEBEL_KOMMENTAR:
		if id != "pixel" and _hat(id):
			out.append(id)
	out.append("pixel")
	return out


## Absprung: "treffer" oder "nachsicht" (Ramses' großzügige Wertung), wenn Tag 1 damit endet,
## sonst "" (Fehlversuch, der Korb ist wieder leer).
func _hebel_sprung(feld, hebel: CQHebel) -> String:
	var ergebnis := hebel.ergebnis()
	var fehler := int(Zustand.wert("W2_HEBEL_FEHLER", 0))
	await feld.sprung(ergebnis)
	if ergebnis == "treffer":
		Klang.geraeusch("stadion_jubel")
		await _szene(["W2_HEBL_NAR_0300", "W2_HEBL_ARC_0310"])
		return "treffer"
	if ergebnis == "leicht":
		await _szene(["W2_HEBL_NAR_0210", "W2_HEBL_MAX_0220"])
	elif fehler % 2 == 0:
		await _szene(["W2_HEBL_NAR_0230", "W2_HEBL_MAX_0240"])
	else:
		await _szene(["W2_HEBL_NAR_0250", "W2_HEBL_CIC_0260"])
	fehler += 1
	Zustand.setze_wert("W2_HEBEL_FEHLER", fehler)
	Zustand.setze_wert("W2_KORB", [])
	if fehler >= 2 and await _nachsicht("W2_HEBL_RAM_0270", "W2_HEBL_MAX_0290"):
		return "nachsicht"
	return ""


## Ramses' großzügige Wertung nach zwei Fehlversuchen: true, wenn Max annimmt.
## „Weiter versuchen“ hat je Minispiel eine eigene Zeile (R5-W2-44: im Ringen gibt es keinen Winkel).
func _nachsicht(zeile: String, weiter: String) -> bool:
	await _sag(zeile)
	var w := await Spiel.auswahl(["W2_HEBL_MAX_0280", weiter])
	await _sag("W2_HEBL_MAX_0280" if w == 0 else weiter)
	return w == 0


func _tag_1_ende(bestleistung: bool) -> void:
	await _szene(["W2_HEBL_RAM_0320", "W2_HEBL_LEO_0330"])
	Zustand.setze("W2_TAG1_LAEUFT", false)
	Zustand.setze_wert("W2_KORB", [])
	Zustand.loese("R12")  # setzt alle Schalter von R12; die Bestleistungen danach richtig
	Zustand.setze("W2_LAUF_BESTLEISTUNG", Zustand.ist("W2_LAUF_GEOELT"))
	Zustand.setze("W2_HEBEL_BESTLEISTUNG", bestleistung)
	# „GESTOHLEN! HEUTE NACHT!“: Dazwischen liegt die Nacht
	await Spiel.zeitsprung(Spiel.regel_wert.bind("zustand_anwenden", R.current))
	# Nach Tag 1 findet Max Schallplatte und Wurfscheibe in seinen Taschen; der Diskus ist weg.
	await _geben_beide("schallplatte", "wurfscheibe")
	await _szene(["W2_DISK_LEO_0010", "W2_DISK_MAX_0020", "W2_DISK_PIX_0030"])


#endregion


#region Rätsel 6: Das Zeichen der Sandale und die Feigen ###########################################
func pixel_hohe_saeule_mit_adler(_obj, _x) -> bool:
	return await _sandale_angeln()


func pixel_sandale_auf_der_saeule(_obj, _x) -> bool:
	return await _sandale_angeln()


func _sandale_angeln() -> bool:
	if (
		not Spiel.ist_pixel()
		or not Zustand.geloest("R12")
		or Zustand.geloest("R6a")
		or _hat("sandale")
	):
		return false
	await _szene(
		[
			"W2_SAND_PIX_0130",
			_kletterpartie,
			"W2_SAND_NAR_0140",
			_kletter_warten,
			"W2_SAND_PIX_0150",
			_kletter_aufstehen
		]
	)
	await _geben("sandale")
	return true


## W2-P63: Pixel klettert die Säule hoch, hängt am Adler, angelt die Sandale und fällt ins Heu. Die vier Posen
## (tools/nacharbeit/pixel_kletterpartie.py) spielen als eigenes Bild an der Säule, Pixel selbst ist so lange
## versteckt. Läuft neben dem Erzählertext; _kletter_warten wartet vor Pixels nächstem Satz auf die Landung.
const KLETTER_BILD := "res://grafik/ambiente/w2_pixel_kletterpartie.png"
const KLETTER_GROESSE := Vector2(37, 67)
const KLETTER_HALT := [18.75, 18.0]  # x der haltenden Pfote in Pose 2 und 3
const SAEULE_X := 897.0
const ADLER_KANTE := 58.0  # Oberkante des Kapitells unter dem Adler
const HEU := Vector2(900, 306)
var _kletter_laeuft := false


func _kletterpartie() -> void:
	var p = C.get_character("Pixel")
	if (
		not (p is CQFigur and p.is_inside_tree())
		or E.cutscene_skipped
		or Spiel.testmodus
		or not ResourceLoader.exists(KLETTER_BILD)
		or not is_instance_valid(R.current)
	):
		return
	_kletter_laeuft = true
	_kletter_ablauf(p)


func _kletter_ablauf(p: CQFigur) -> void:
	var sp := Sprite2D.new()
	sp.texture = load(KLETTER_BILD)
	sp.hframes = 4
	sp.centered = false
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = 40
	R.current.add_child(sp)
	var w := KLETTER_GROESSE.x
	var h := KLETTER_GROESSE.y
	var fuss: float = p.position.y
	p.visible = false
	# 1: an der Säule hoch, in kleinen Rucken (Pfote für Pfote)
	sp.frame = 0
	sp.position = Vector2(SAEULE_X - w / 2.0, fuss - h)
	var ziel_y := ADLER_KANTE + 4.0
	var t := sp.create_tween()
	var schritte := 8
	for i in schritte:
		var y := lerpf(fuss - h, ziel_y, float(i + 1) / schritte)
		t.tween_property(sp, "position:y", y, 0.22).set_trans(Tween.TRANS_SINE).set_ease(
			Tween.EASE_OUT
		)
		t.tween_interval(0.05)
	await t.finished
	# 2: hängt mit beiden Pfoten am Kapitell, schaukelt kurz
	sp.frame = 1
	sp.position = Vector2(SAEULE_X - KLETTER_HALT[0], ADLER_KANTE)
	t = sp.create_tween()
	t.tween_property(sp, "position:x", sp.position.x + 2.0, 0.3).set_trans(Tween.TRANS_SINE)
	t.tween_property(sp, "position:x", sp.position.x - 1.0, 0.3).set_trans(Tween.TRANS_SINE)
	await t.finished
	# 3: eine Pfote hält, die andere angelt nach der Sandale
	sp.frame = 2
	sp.position = Vector2(SAEULE_X - KLETTER_HALT[1], ADLER_KANTE)
	await R.current.get_tree().create_timer(1.1).timeout
	# 4: rücklings ins Heu
	sp.frame = 3
	sp.position = Vector2(SAEULE_X - w / 2.0, ADLER_KANTE + 2.0)
	t = sp.create_tween()
	(
		t
		. tween_property(sp, "position", Vector2(HEU.x - w / 2.0, HEU.y - h + 10.0), 0.75)
		. set_trans(Tween.TRANS_QUAD)
		. set_ease(Tween.EASE_IN)
	)
	await t.finished
	sp.queue_free()
	p.position = HEU
	p.visible = true
	p.idle_animation = "schlafen"  # „Ich bleibe noch einen Moment liegen, aus Prinzip.“
	p._play_idle()
	_kletter_laeuft = false


func _kletter_warten() -> void:
	while _kletter_laeuft:
		await Engine.get_main_loop().process_frame


func _kletter_aufstehen() -> void:
	var p = C.get_character("Pixel")
	if p is CQFigur and p.idle_animation == "schlafen":
		p.idle_animation = "idle"
		p._play_idle()


func benutzen_inventar_sandale(_obj, _x) -> bool:
	if Zustand.geloest("R6a") or _raum_id() != "agora":
		return false
	await _szene(
		[
			"W2_SAND_MAX_0160",
			"W2_SAND_TOU_0170",
			"W2_SAND_MAX_0180",
			"W2_SAND_GRI_0190",
			"W2_SAND_MAX_0200",
			"W2_SAND_TOU_0210",
			"W2_SAND_PIX_0220",
			"W2_SAND_BRI_0230"
		]
	)
	await _geben("brians_schild")
	# „Ich fahr ans Meer.“ Steht er im Bild, geht er im Schwarzen, sonst unbemerkt
	var brian := C.get_character("Brian")
	if is_instance_valid(brian) and Spiel.im_bild(brian):
		await Spiel.zeitsprung(Spiel.figur_hier.bind("Brian", false))
	else:
		Spiel.figur_hier("Brian", false)
	_menge_draengt()
	CQW2Fluege.setzling_in_der_hand()
	await _sag("W2_SAND_NAR_0250")
	Zustand.setze_wert("W2_FEIGE_ZUSTAND", "setzling")
	await _geben("feigensetzling")
	Zustand.loese("R6a")
	return true


## R6-FA-09: „Die Menge drängt heran“: die Touristen machen zwei Schritte auf Max zu (ohne Gang im
## Blatt als zwei kleine Hüpfer).
## Schrittweite im Blatt (schritt_px der Gänge)
const MENGE_SCHRITT := {"Tourist": 75.0, "Touristin": 60.0}


func _menge_draengt() -> void:
	if Spiel.testmodus or CQFigur.gesten_aus():
		return
	var mx = C.get_character("Max")
	for n in ["Tourist", "Touristin"]:
		var f = C.get_character(n)
		if not is_instance_valid(f) or not is_instance_valid(mx) or not f.visible:
			continue
		# Ein Doppelschritt auf Max zu: Der Gang beginnt und endet im Stand
		var weite := float(MENGE_SCHRITT[n]) * absf(f.scale.x)
		var abstand := absf(mx.position.x - f.position.x)
		# Beide gleich weit, sonst schiebt sich einer vor den anderen
		var weg := minf(120.0 * absf(f.scale.x), maxf(weite, abstand - 60.0))
		f.laufen_zu(f.position + Vector2(weg * signf(mx.position.x - f.position.x), 0), weite)


func benutzen_inventar_feigensetzling(_obj, _x) -> bool:
	if Zustand.wert("W2_FEIGE_ZUSTAND", "") != "feigenbaum" or _hat("feigen"):
		return false
	await _szene(["W2_SAND_MAX_0300", "W2_SAND_PIX_0310"])
	await _geben("feigen")
	return true


func gegenstand_faecherwedler(_obj, iid) -> bool:
	match iid:
		"feigen":
			if Zustand.geloest("R6b") or Zustand.geloest("R13"):
				return false
			await Spiel.hingehen(_obj)  # R5-W2-33 (c): Max geht zu den Wedlern
			await _szene(["W2_SAND_MAX_0330", "W2_SAND_FAW_0340", "W2_SAND_PIX_0350"])
			await _abgeben("feigen")
			Zustand.loese("R6b")
			return true
		"feigensetzling":
			var z: String = _zustand_gegenstand("feigensetzling")
			await _sag(
				{
					"Feigensetzling": "W2_SAND_FAW_0280",
					"Feigenbaum": "W2_SAND_MAX_0380",
					"Feigenkern": "W2_SAND_FAW_0370"
				}[z]
			)
			return true
	return false


func benutzen_faecherwedler(_obj, _x) -> bool:
	if not Zustand.geloest("R6b"):
		await _sag("W2_THRO_FAW_0160")
		return true
	return false


#endregion


#region Rätsel 7: Der Diskus-Diebstahl #############################################################
func _diskus_offen() -> bool:
	return Zustand.geloest("R12") and not Zustand.geloest("R7")


func benutzen_leonidas(_obj, _x) -> bool:
	return await _verdaechtiger("leonidas")


func benutzen_hermes(_obj, _x) -> bool:
	return await _verdaechtiger("hermes")


func benutzen_tiro(_obj, _x) -> bool:
	if await _verdaechtiger("tiro"):
		return true
	return await _reden_kurz("tiro")


func benutzen_sphinx_figur(_obj, _x) -> bool:
	return await _verdaechtiger("sphinx_figur")


## Verhör beim ersten Ansprechen, danach: anklagen, reden oder (bei Leonidas) einen Ersatz nehmen.
func _verdaechtiger(id: String) -> bool:
	if not _diskus_offen():
		return false
	var v: Dictionary = VERDAECHTIGE[id]
	if _einmal("W2_VERHOERT_" + id.to_upper()):
		await _szene(v.verhoer)
		return true
	# Anklagen oder aufgeben erst, wenn alle acht Aussagen im Notizbuch stehen
	for k in VERDAECHTIGE:
		var verhoert: String = "W2_VERHOERT_" + k.to_upper()
		if not Zustand.ist(verhoert):
			return false
	var texte := ["UI_W2_ANKLAGEN", "UI_W2_NOCHMAL", "UI_W2_REDEN"]
	# Aufgeben, sobald alle acht Aussagen gesammelt sind (Codex-Review 05.12., Sebastian; vorher erst
	# nach einer falschen Anklage, Review 17.11., W2-35)
	if id == "leonidas":
		texte.append("W2_DISK_MAX_0340")
	texte.append("UI_W2_DOCH_NICHT")
	var w := await Spiel.auswahl(texte)
	match texte[w] if w >= 0 else "":
		"UI_W2_ANKLAGEN":
			if id == "tiro":
				# Prüffund 1415: Von Pixels Nase reden Max und Pixel nur, wenn Pixel an Tiro geschnuppert hat
				if Zustand.ist("W2_TIRO_GESCHNUPPERT"):
					await _szene(["W2_DISK_MAX_0270", "W2_DISK_TIR_0280", "W2_DISK_PIX_0290"])
				else:
					await _szene([Spiel.z_erste("MAX", "W2_DISK_MAX_0270"), "W2_DISK_TIR_0280"])
				await _geben("diskus")
				Zustand.loese("R7")
				await _hermes_geht()
			else:
				await _szene(v.anklage)
				Zustand.setze("W2_DISKUS_FALSCH_ANGEKLAGT")
			return true
		"UI_W2_NOCHMAL":
			# Aussagen nachhören (Review 17.11., W2-34); im Notizbuch stehen sie zusätzlich
			await _szene(v.verhoer.slice(1))
			return true
		"W2_DISK_MAX_0340":
			await _sag("W2_DISK_MAX_0340")
			Zustand.setze("W2_DISKUS_ERSATZ")
			Zustand.loese("R7")
			await _hermes_geht()
			return true
		"UI_W2_REDEN":
			return false
	return true


## Nach R7 ist Hermes bis zur Parade (R13) nicht mehr im Stadion (Plan in zustand_anwenden). Bisher
## stand er dort, bis Max den Raum verließ, und fehlte erst nach dem Laden (Klick-Durchspieltest AP-24,
## Ladeprobe w2_r7_geloest). Jetzt joggt er gleich hinaus.
func _hermes_geht() -> void:
	if _raum_id() != "stadion" or not R.current.has_character("Hermes") or Zustand.geloest("R13"):
		return
	var her = C.get_character("Hermes")
	if her == null or not her.visible:
		return
	var raus := -40.0 if her.position.x < _raum_breite() / 2.0 else _raum_breite() + 60.0
	await _figur_laeuft("Hermes", her.position, Vector2(raus, her.position.y), 125.0, "joggen")
	Spiel.figur_hier("Hermes", false)


func _pixel_auf_figur(id: String) -> bool:
	if _diskus_offen() and id in VERDAECHTIGE:
		var nase: Array = VERDAECHTIGE[id].nase.duplicate()
		# Prüffund 413: An Pixels falsche Nase bei den Flaschen erinnert Max nur, wenn es sie gab
		if "W2_DISK_MAX_0160" in nase and not Zustand.ist("W1_FLASCHE4_GESCHNUPPERT"):
			nase[nase.find("W2_DISK_MAX_0160")] = "W2_DISK_MAX_0165"
		await _szene(nase)
		if id == "tiro":
			Zustand.setze("W2_TIRO_GESCHNUPPERT")
		return true
	if id in PIXEL_AUF:
		await _sag(PIXEL_AUF[id])
		return true
	return false


func _reden_kurz(id: String) -> bool:
	if id in REDEN:
		await _szene(REDEN[id])
		return true
	return false


#endregion


#region Rätsel 8: Die Sphinx mit Schreibblockade ###################################################
func einstieg_faehrmann() -> bool:
	_baustein("stirbt")
	return false


func ansehen_inventar_handy(obj, _x) -> bool:
	await _wunderding(
		obj, "Gegenstand/Handy", ["W2_INV_MAX_0010", "W2_INV_MAX_0020"], ["klingelt", "leuchtet"]
	)
	return true


func ansehen_inventar_kugelschreiber(obj, _x) -> bool:
	await _wunderding(
		obj,
		"Gegenstand/Kugelschreiber",
		["W2_INV_MAX_0050", "W2_INV_MAX_0060"],
		["schreibt", "klickt"]
	)
	return true


## Wunderding ansehen: Beide Sätze (und damit beide Sphinx-Bausteine) gleich beim ersten Mal, nicht
## erst beim zweiten Ansehen (Review 17.11., W2-22; wie beim Kalender im Prolog).
func _wunderding(obj, ort: String, zeilen: Array, bausteine: Array) -> void:
	var z := await Spiel.ansehen(obj.bauplan().get("ansehen", []), ort)
	if z == zeilen[0]:
		await _sag(zeilen[1])
		_baustein(bausteine[0])
		_baustein(bausteine[1])
	elif z == zeilen[1]:
		_baustein(bausteine[1])


func gegenstand_tiro(_obj, iid) -> bool:
	if iid == "kugelschreiber":
		await _sag("W2_AGOR_TIR_0380")
		_baustein("blau")
		return true
	return false


## Schriftrolle ansehen; steht Max dabei vor der Sphinx, ergänzt sie einmal (0550).
func ansehen_inventar_schriftrolle(obj, _x) -> bool:
	if obj is Object:
		await Spiel.ansehen(obj.bauplan().get("ansehen", []), "Gegenstand/Schriftrolle")
	if _raum_id() == "sphinx" and not Zustand.geloest("R9") and _einmal("W2_ROLLE_BEI_SPHINX"):
		await _sag("W2_SPHX_SPH_0550")
	return true


func gegenstand_sphinx_figur(_obj, iid) -> bool:
	if iid in ["handy", "kaugummi", "kugelschreiber"]:
		await _sag("W2_SPHX_MAX_0560")
		return true
	return false


## „Ich stell dir ein Rätsel“: Wort wählen, dann drei Bausteine aus dem Notizbuch.
func option_sphinx_figur_0250() -> bool:
	if Zustand.geloest("R8"):
		await Spiel.ersatz()
		return false
	var woerter := ["handy", "kaugummi", "kugelschreiber"]
	var w := await Spiel.auswahl(
		woerter.map(func(x): return "UI_OBJ_" + x.to_upper()) + ["UI_W2_DOCH_NICHT"]
	)
	if w < 0 or w >= woerter.size():
		return false
	var wort: String = woerter[w]
	var vorrat := _liste("W2_BAUSTEINE")
	if vorrat.size() < 3:
		await _sag("W2_SPHX_SPH_0255")
		return false
	var gesammelt := vorrat.duplicate()
	var gelegt := []
	for n in 3:
		# R5-W2-11: gemischt (nicht in Sammelreihenfolge) und mit „Doch nicht“
		var b := await Spiel.auswahl_gemischt(
			vorrat.map(func(x): return "UI_W2_BAUSTEIN_" + x.to_upper()) + ["UI_W2_DOCH_NICHT"],
			0,
			vorrat.size()
		)
		if b < 0 or b >= vorrat.size():
			return false
		gelegt.append(vorrat[b])
		vorrat.remove_at(b)
	# R5-W2-11: Zwei passen, der dritte Baustein ist noch gar nicht gesammelt
	var passend := gelegt.filter(func(x): return x in BAUSTEINE[wort]).size()
	if passend == 2 and not BAUSTEINE[wort].all(func(x): return x in gesammelt):
		await _sag("W2_SPHX_SPH_0375")
		return false
	for b in gelegt:
		if not b in BAUSTEINE[wort]:
			await _sag("W2_SPHX_SPH_" + SPHINX_FALSCH[wort][b])
			var n := Zustand.ansehen_zaehlen("W2_SPHINX_FEHLVERSUCHE")
			if n % 3 == 0:
				await _sag("W2_SPHX_PIX_0440")
			return false
	await _szene(["W2_SPHX_SPH_" + SPHINX_RICHTIG[wort][0], "W2_SPHX_SPH_0480"])
	await _geben("schriftrolle")
	Zustand.loese("R8")
	_konter([1, 2, 3])
	# R5-W2-11: Pixel nennt das Ding, mit dem Max gelöst hat
	var pix: String = {"handy": "W2_SPHX_PIX_0532", "kaugummi": "W2_SPHX_PIX_0534"}.get(
		wort, "W2_SPHX_PIX_0530"
	)
	await _szene(["W2_SPHX_MAX_" + SPHINX_RICHTIG[wort][1], "W2_SPHX_SPH_0520", pix])
	return false


## R5-W2-11: Nach der Lösung stellt Max kein Rätsel mehr.
func sichtbar_sphinx_figur_0250() -> Variant:
	return not Zustand.geloest("R8")


## Empfehlungsschreiben (Weg C): nach Rätsel 8, solange der Startpass noch fehlt
func sichtbar_sphinx_figur_0210() -> Variant:
	return Zustand.geloest("R8") and not Zustand.geloest("R3b") and not _hat("empfehlungsschreiben")


func option_sphinx_figur_0210() -> bool:
	await _geben("empfehlungsschreiben")
	return false


#endregion


#region Rätsel 9: Konter sammeln ###################################################################
func einstieg_grieche() -> bool:
	_konter([4])
	return false


func option_grieche_0420() -> bool:
	_konter([5])
	return false


func benutzen_menge(_obj, _x) -> bool:
	var d: PopochiuDialog = D.get_instance("Grieche")
	if is_instance_valid(d):
		await d.start()
		return true
	return false


## Review 21.11., R5-W2-14: Der Philosoph sitzt in der Tonne; Pixel auf ihn zählt wie Pixel auf
## die Tonne (die Tonne gewann nur an 10 von 36 Stellen gegen ihn).
func pixel_philosoph(obj, x) -> bool:
	return await pixel_tonne(obj, x)


func pixel_tonne(_obj, _x) -> bool:
	if not Spiel.ist_pixel() or 6 in _liste("W2_KONTER"):
		return false
	await _szene(
		[
			"W2_AGOR_PIX_0480",
			"W2_AGOR_PHI_0490",
			_pixel_tonne_rein,  # R6-FA-08: Pixel springt hinein, die Tonne wackelt beim Satz
			"W2_AGOR_NAR_0500",
			_pixel_tonne_raus,
			"W2_AGOR_PIX_0510",
			"W2_AGOR_MAX_0520",
			"W2_AGOR_PHI_0530"
		]
	)
	_konter([6, 7])
	return true


#endregion


#region Rätsel 10: Ein Grab für Archimedes #########################################################
func option_cicero_0250() -> bool:
	Zustand.setze("W2_CICERO_FORDERUNG")
	return false


func option_archimedes_0410() -> bool:
	if not _hat("entwurf") and not Zustand.geloest("R10a"):
		await _geben("entwurf")
	return false


## Review 21.11., R5-W2-45: „Ich brauche einen Trainer“ (0330) und „Was ist mit der Krone?“ (0350)
## passen nur, solange die Krone ungeprüft ist; danach hat Archimedes beides selbst erledigt.
func sichtbar_archimedes_0330() -> Variant:
	return false if Zustand.geloest("R5") else null


func sichtbar_archimedes_0350() -> Variant:
	return false if Zustand.geloest("R5") else null


func sichtbar_archimedes_0410() -> Variant:
	return (
		Zustand.geloest("R5")
		and Zustand.ist("W2_CICERO_FORDERUNG")
		and Zustand.geloest("R12")
		and not Zustand.geloest("R10a")
		and not _hat("entwurf")
	)


## Ohne Entwurf bestellt Max „irgendwas“ und bekommt einen zerbröselten Haufen (Gag).
func benutzen_steinmetz(_obj, _x) -> bool:
	if (
		Zustand.ist("W2_CICERO_FORDERUNG")
		and not Zustand.geloest("R10a")
		and not _hat("entwurf")
		and not Zustand.ist("W2_HAUFEN_BESTELLT")
	):
		# R5-W2-33 (a): erst fragen, dann den Haufen bestellen
		var w := await Spiel.auswahl(["W2_GRAB_MAX_0030", "W2_GRAB_MAX_0032"])
		if w == 1:
			await _szene(["W2_GRAB_MAX_0032", "W2_GRAB_STM_0034"])
			return true
		if w != 0:
			return true
		Zustand.setze("W2_HAUFEN_BESTELLT")
		await _szene(["W2_GRAB_MAX_0030", "W2_GRAB_STM_0040"])
		await _geben("haufen")
		return true
	return false


func gegenstand_steinmetz(_obj, iid) -> bool:
	if iid != "entwurf":
		return false
	var zeilen := ["W2_GRAB_MAX_0010"]
	if _hat("haufen"):
		zeilen.append("W2_GRAB_STM_0070")
		await _abgeben("haufen")
	zeilen.append("W2_GRAB_STM_0020")
	await _szene(zeilen)
	await _abgeben("entwurf")
	await _geben("grabstein")
	Zustand.loese("R10a")
	return true


## Der Stein steht, sobald Max ihn gebracht hat, und Max tritt zur Seite. Vorher stand er davor, der Sockel war bis
## zum Ende der Szene leer, und Cicero zeigte ihm bei „Dort!“ ins Gesicht (30.12.2026).
const MAX_AM_GRAB := Vector2(228, 288)


func _grabstein_steht() -> void:
	if CQFigur.gesten_aus() or not C.Max is CQFigur:
		return
	var props := R.current.get_node_or_null("Props")
	var grund := props.get_node_or_null("Background") as PopochiuProp if props else null
	if grund:
		var stein := Sprite2D.new()
		stein.name = "Grabstein"
		stein.texture = load("res://grafik/hintergruende/w2_bg_grabhuegel_grabstein_v01.png")
		stein.centered = false
		stein.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		props.add_child(stein)
		props.move_child(stein, grund.get_index() + 1)
	await C.Max.laufen_zu(MAX_AM_GRAB, 110.0)
	C.Max.schauen_zu(320.0)


## Cicero und Archimedes stehen erst am Grab, wenn der Stein steht, und sind danach wieder weg.
func _am_grab(da: bool) -> void:
	var raum := R.current as CQRaum
	for sn: String in ["Cicero", "Archimedes"]:
		var platz := raum.get_marker_position(sn) if raum.has_marker(sn) else Vector2.INF
		Spiel.figur_hier(sn, da, platz if da else Vector2.INF)
		var f := C.get_character(sn) as CQFigur
		if da and f and f.is_inside_tree() and not CQFigur.gesten_aus():
			f.schauen_zu(320.0)


func gegenstand_sockel(_obj, iid) -> bool:
	match iid:
		"grabstein":
			if _zustand_gegenstand("grabstein") != "verwittert":
				await _sag("W2_GRAB_MAX_0090")
				return true
			await _szene(
				[
					"W2_GRAB_MAX_0160",
					_grabstein_steht,
					Spiel.zeitsprung.bind(_am_grab.bind(true)),
					"W2_GRAB_CIC_0170",
					"W2_GRAB_ARC_0180",
					"W2_GRAB_CIC_0190",
					"W2_GRAB_PIX_0200",
					"W2_GRAB_ARC_0210",
					"W2_GRAB_MAX_0215"
				]
			)
			await _abgeben("grabstein")
			Zustand.loese("R10b")
			await Spiel.zeitsprung(
				func():
					if R.current.has_node("Props/Grabstein"):
						R.current.get_node("Props/Grabstein").queue_free()  # ab hier zeigt ihn der Hintergrund
					_am_grab(false)
			)
			return true
		"haufen":
			await _sag("W2_GRAB_CIC_0240")
			return true
		"pixel":
			await _sag("W2_GRAB_MAX_0260")
			return true
	return false


#endregion

#region Finaltag (R13): Speer, Diskus, Rede-Ringen ##################################################
const WURFPLATZ := Vector2(690, 320)


## R5-AN-68: Speer und Diskus fliegen nicht in Leonidas. Steht er näher als 150 Pixel an Max, tritt
## er zurück, und Max wirft von ihm weg.
func _wurfbahn_frei() -> void:
	if (
		not is_instance_valid(R.current)
		or not R.current.has_character("Leonidas")
		or not is_instance_valid(C.player)
	):
		return
	var leo: PopochiuCharacter = C.get_character("Leonidas")
	# Vom Eingang ganz rechts flögen Speer und Diskus sofort aus dem Bild (Runde 9): Max geht an Leonidas
	# vorbei und wirft über den Platz, Richtung Kampfrichterzelt
	if C.player.global_position.x > leo.global_position.x and leo.global_position.x > 700.0:
		if Spiel.testmodus or not (C.player is CQFigur):
			Spiel.hinstellen(C.player, WURFPLATZ)
		else:
			await C.player.laufen_zu(WURFPLATZ, C.player.walk_speed)
	var dx := leo.global_position.x - C.player.global_position.x
	if absf(dx) < 150.0:
		var ziel := Vector2(
			C.player.global_position.x + signf(dx if dx != 0.0 else -1.0) * 150.0,
			leo.global_position.y
		)
		ziel.x = clampf(ziel.x, 30.0, float(R.current.width) - 30.0)
		if leo is CQFigur:
			# Schritt zurück (PC-Liste Zeile 24): Leonidas dreht sich zu Max, hält kurz inne und geht dann
			# rückwärts weg (sein Gang in umgekehrter Bildfolge, Füße stehen fest)
			var dreht: bool = (
				(C.player.global_position.x < leo.global_position.x)
				!= (leo.get_node("Sprite2D") as Sprite2D).flip_h
			)
			leo.schauen_zu(C.player.global_position.x)
			if dreht and not Spiel.testmodus:
				await get_tree().create_timer(0.3).timeout
			await leo.laufen_zu(ziel, 70.0, "rueckwaerts", true)
		else:
			Spiel.hinstellen(leo, ziel)
		if leo.has_method("schauen_zu"):
			leo.schauen_zu(C.player.global_position.x)
	if C.player.has_method("schauen_zu"):
		C.player.schauen_zu(
			(
				C.player.global_position.x
				- signf(leo.global_position.x - C.player.global_position.x) * 100.0
			)
		)


## Wer zum Finaltag dazukommt, steht an seinem Raum-Platz; steht Max gerade dort, rückt die Figur
## zur Seite statt in ihm zu stehen.
func _zuschauer_nicht_auf_max() -> void:
	if not is_instance_valid(R.current) or not is_instance_valid(C.player):
		return
	var px := C.player.global_position.x
	for sn in ["Archimedes", "Cicero", "Ramses", "Faecherwedler"]:
		if not R.current.has_character(sn):
			continue
		var f: PopochiuCharacter = C.get_character(sn)
		var dx := f.global_position.x - px
		if absf(dx) < 50.0:
			var x := px + (70.0 if dx >= 0.0 or px < 80.0 else -70.0)
			Spiel.hinstellen(
				f, Vector2(clampf(x, 30.0, float(R.current.width) - 30.0), f.global_position.y)
			)


func _finaltag() -> void:
	# R5-W2-41: Ramses, die Fächerwedler, Archimedes und Cicero sind beim Finaltag im Stadion
	Zustand.setze("W2_FINALTAG")
	await Spiel.zeitsprung(
		func():
			Spiel.regel_wert("zustand_anwenden", R.current)
			_zuschauer_nicht_auf_max()
	)
	await _wurfbahn_frei()
	var bestochen := Zustand.geloest("R6b")
	var speer := ["W2_FINA_RAM_0010", "W2_FINA_MAX_0020"]
	if bestochen:
		speer += [
			"W2_FINA_FAW_0030", "@speer", "W2_FINA_NAR_0040", "W2_FINA_LEO_0050", "W2_FINA_MAX_0060"
		]
	else:
		speer += ["@speer", "W2_FINA_NAR_0070", "W2_FINA_LEO_0050", "W2_FINA_MAX_0080"]
	speer += [
		"W2_FINA_PIX_0090",
		"W2_FINA_RAM_0100",
		"W2_FINA_MAX_0110",
		"@pharaonenteller",
		"W2_FINA_NAR_0120",
		"W2_FINA_MAX_0130",
		"W2_FINA_PIX_0140",
		"W2_FINA_MAX_0150"
	]
	await Spiel.szene(_mit_wuerfen(speer))
	# Nasen-Diskus: Wurfgegenstand wählen
	var geraete: Array = WURFGERAETE.filter(func(g): return _hat(g))
	var wahl := 0
	if geraete.size() > 1:
		wahl = maxi(0, await Spiel.auswahl(geraete.map(func(g): return "UI_OBJ_" + g.to_upper())))
	var geraet: String = geraete[wahl] if not geraete.is_empty() else "schallplatte"
	await Spiel.szene(
		_mit_wuerfen(
			[
				"@" + geraet,
				{
					"diskus": "W2_FINA_NAR_0160",
					"wurfscheibe": "W2_FINA_NAR_0165",
					"pharaonenteller": "W2_FINA_NAR_0170",
					"schallplatte": "W2_FINA_NAR_0180"
				}[geraet],
				"W2_FINA_RAM_0190"
			]
		)
	)
	var nachsicht := await _rede_ringen()
	Zustand.loese("R13")  # setzt alle Schalter von R13; die Bestleistungen danach richtig
	Zustand.setze("W2_SPEER_BESTLEISTUNG", bestochen)
	# Nur der echte Diskus ist eine Bestleistung; die Wurfscheibe aus dem Ersatz fliegt „fast so weit“
	# (Review 17.11., W2-35: sonst kostete Aufgeben nichts)
	Zustand.setze("W2_DISKUS_BESTLEISTUNG", geraet == "diskus")
	Zustand.setze("W2_RINGEN_BESTLEISTUNG", not nachsicht)
	if fuenfkampf():
		await _sag("W2_RING_PIX_0290")
	await Spiel.zeitsprung(Spiel.regel_wert.bind("zustand_anwenden", R.current))
	# Parade: das Volk will Brot und Spiele
	await _szene(["W2_PARA_VOL_0010", "W2_PARA_VOL_0020", "W2_PARA_RAM_0030", "W2_PARA_ZER_0040"])
	await _geben("paraden_plan")


## R5-W2-42: Würfe sichtbar. „@bild“ vor einer Zeile startet den Flug des Gegenstands (Bild aus
## grafik/gegenstaende), während Max' Wurfgeste („vor“ in gesten_welt_2.gd) läuft; ohne Bild (Speer)
## bleibt es bei der Geste.
func _mit_wuerfen(zeilen: Array) -> Array:
	var schritte := []
	for z: String in zeilen:
		if z.begins_with("@"):
			schritte.append(CQW2Fluege.wurf.bind(z.substr(1)))
		else:
			schritte.append(Spiel.z(z.split("_")[2], z))
	return schritte


## Barfuß schon zum Erzählsatz „Max steht barfuß im heißen Sand“ (Fund B31)
func _barfuss_im_sand() -> void:
	_barfuss()
	if C.Max is CQFigur and C.Max.hat_animation("heisser_sand"):
		C.Max.geste("heisser_sand", false, CQFigur.GESTE_HALTEN, 0, 0)


## Rede-Ringen (Regeln: skripte/minispiele/rede_ringen.gd, Spielfläche:
## oberflaeche/minispiel_ringen.gd): Cicero steht auf der Linie seiner Beleidigung; ein Treffer
## schiebt ihn eine Linie weiter, ein Fehlversuch eine zurück. Falsche Konter bleiben je Linie
## ausgegraut. Liefert true, wenn Max Ramses' großzügige Wertung angenommen hat.
func _rede_ringen() -> bool:
	await _szene(["W2_RING_CIC_0010", "W2_RING_MAX_0020"])
	var ringen := CQRedeRingen.new(_liste("W2_KONTER"), PASSEND)
	var feld := Spiel.minispiel_oeffnen(RINGEN_FELD)
	feld.zeigen(ringen, KONTER_ZEILE)
	var nachsicht := false
	while not ringen.gewonnen():
		await _sag(BELEIDIGUNG[ringen.linie])
		var k: int = await feld.konter_wahl()
		await _sag(KONTER_ZEILE[k])
		if ringen.kontern(k):
			await feld.treffer()
			if k == 4:
				await _sag("W2_RING_CIC_0120")
			elif k == 5:
				await _sag("W2_RING_CIC_0160")
			continue
		await _sag("W2_RING_CIC_0180")
		await _sag("W2_RING_NAR_0190")
		await feld.zeitraffer()
		await _szene(["W2_RING_PIX_0200", "W2_RING_MAX_0210"])
		await feld.zurueck()
		if ringen.fehler == 2 and await _nachsicht("W2_RING_RAM_0220", "W2_RING_MAX_0225"):
			nachsicht = true
			break
	# R6-FA-11: Ciceros Abgang über die Mauer noch im Minispiel, zum Erzählsatz
	var sieg := ["W2_RING_CIC_0240"]
	if ringen.gewonnen():
		feld.abgang()
		Spiel.erzaehl_y = 4  # sonst liegt der Satz über Ciceros Gesicht (Fund B62)
		await _sag("W2_RING_NAR_0230")
		Spiel.erzaehl_y = Spiel.ERZAEHL_OBEN
	else:
		sieg.push_front("W2_RING_NAR_0230")
	Spiel.minispiel_schliessen()
	Klang.raum_musik(_raum_id())
	# Prüffund 1414: „Sätze aus einer Tonne“ und Pixels „Zwei dieser Sätze stammen von mir“ nur, wenn
	# Pixel in der Tonne war (Konter 6 und 7)
	if 6 in _liste("W2_KONTER"):
		sieg.append_array(["W2_RING_MAX_0250", "W2_RING_PIX_0260"])
	sieg.append("W2_RING_RAM_0270")
	await _szene(sieg)
	await _geben("olivenkranz")
	return nachsicht


func fuenfkampf() -> bool:
	for s in [
		"W2_LAUF_BESTLEISTUNG",
		"W2_HEBEL_BESTLEISTUNG",
		"W2_SPEER_BESTLEISTUNG",
		"W2_DISKUS_BESTLEISTUNG",
		"W2_RINGEN_BESTLEISTUNG"
	]:
		if not Zustand.ist(s):
			return false
	return true


#endregion


#region Rätsel 11: Die Siegesparade und der Wein ###################################################
func benutzen_inventar_paraden_plan(_obj, _x) -> bool:
	await parade_planen()
	return true


## R5-W2-47: Ein Klick auf den Zeremonienmeister öffnet den Plan, solange die Parade offen ist.
func benutzen_zeremonienmeister(_obj, _x) -> bool:
	if Zustand.geloest("R11a") or _raum_id() != "stadion" or not _hat("paraden_plan"):
		return false
	await _sag("W2_PARA_MAX_0056")
	await parade_planen()
	return true


func gegenstand_zeremonienmeister(_obj, iid) -> bool:
	if iid == "paraden_plan":
		await parade_planen()
		return true
	return false


func parade_planen() -> void:
	if Zustand.geloest("R11a") or _raum_id() != "stadion":
		await Spiel.ersatz()
		return
	var frei := PARADE.duplicate()
	var plan := []
	for feld in 4:
		var w := await Spiel.auswahl_gemischt(frei.map(func(p): return PARADE_TEXT[p]))  # R5-W2-50
		if w < 0:
			return
		plan.append(frei[w])
		frei.remove_at(w)
	var zeilen := []
	for feld in 4:
		match plan[feld]:
			"hermes":
				zeilen.append("W2_PARA_HER_0060" if feld == 0 else "W2_PARA_HER_0070")
			"brennspiegel":
				zeilen.append("W2_PARA_ARC_0080" if feld == 1 else "W2_PARA_ARC_0090")
			"cicero":
				(
					zeilen
					. append(
						[
							"W2_PARA_CIC_0110",
							"W2_PARA_CIC_0110",
							"W2_PARA_CIC_0100",
							"W2_PARA_CIC_0120"
						][feld]
					)
				)
			"pixel":
				zeilen.append("W2_PARA_PIX_0130" if feld == 3 else "W2_PARA_PIX_0140")
	await _szene(zeilen)
	if plan != PARADE:
		return
	if not _hat("brennspiegel"):
		# Prüffund 74: Archimedes hat seinen Spiegel selbst dabei, der Plan gilt trotzdem
		await _sag("W2_PARA_ARC_0085")
	await _szene(["W2_PARA_ZER_0150", "W2_PARA_RAM_0160"])
	Zustand.loese("R11a")


func gegenstand_ramses(_obj, iid) -> bool:
	if not Zustand.geloest("R11a") or Zustand.geloest("R11b"):
		return false
	if not iid in ["traubensaft", "essigkrug"]:
		return false
	var z: String = _zustand_gegenstand(iid)
	match z:
		"Wein":
			await _szene(["W2_PARA_MAX_0170", "W2_PARA_RAM_0180"])
			await Spiel.max_geste("benutzen")  # R5-W2-51: der Wein geht sichtbar über
			await _abgeben(iid)
			Zustand.loese("R11b")
			await _abschluss()
		"Essig":
			await _szene(["W2_PARA_RAM_0190", "W2_PARA_PIX_0210"])
		_:
			await _szene(["W2_PARA_RAM_0200", "W2_PARA_PIX_0210"])
	return true


## Parade (R5-W2-51): nur Bewegung, keine Zeile. Übersprungen oder im Test passiert nichts.
var _kissen: Sprite2D
var _pixel_boden := Vector2.ZERO


func _parade_aktiv() -> bool:
	return not Spiel.testmodus and not E.cutscene_skipped and is_instance_valid(R.current)


func _parade_los() -> void:
	if not _parade_aktiv():
		return
	var breite := float(R.current.width)
	if R.current.has_character("Hermes"):
		var her := C.get_character("Hermes") as CQFigur
		if her:
			_hermes_runde(her, breite)
	if R.current.has_character("Pixel") and ResourceLoader.exists(KISSEN):
		_pixel_schwebt(C.get_character("Pixel"), breite)


func _hermes_runde(her: CQFigur, breite: float) -> void:
	var start := her.position
	her.hinstellen(Vector2(-40.0, start.y + 12.0))
	await her.laufen_zu(Vector2(breite + 40.0, start.y + 12.0), 125.0, "joggen")
	if is_instance_valid(her):
		her.hinstellen(start)
		her.schauen_zu(
			C.player.global_position.x if is_instance_valid(C.player) else start.x - 10.0
		)


const KISSEN := "res://grafik/props/pixel_kissen.png"


func _pixel_schwebt(pix: Node2D, breite: float) -> void:
	# Pixel schwebt vorn auf der Laufbahn an Max heran und bleibt neben ihm
	_pixel_boden = pix.position
	var mx: float = (
		C.get_character("Max").position.x if R.current.has_character("Max") else breite / 2.0
	)
	var seite := -1.0 if mx > 300.0 else 1.0
	var start := Vector2(clampf(mx + seite * 260.0, 30.0, breite - 30.0), 318.0)
	var ziel := Vector2(clampf(mx + seite * 55.0, 30.0, breite - 30.0), 318.0)
	_kissen = Sprite2D.new()
	_kissen.texture = load(KISSEN)
	_kissen.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_kissen.position = Vector2(0, -6)
	pix.add_child(_kissen)
	Spiel.hinstellen(pix, start)
	var spr := pix.get_node_or_null("Sprite2D") as Sprite2D
	if spr:
		spr.flip_h = ziel.x < start.x
	_pixel_boden = ziel
	var t := pix.create_tween()
	t.tween_method(
		func(k: float):
			if is_instance_valid(pix):
				pix.position = Vector2(
					lerpf(start.x, ziel.x, k),
					ziel.y - 18.0 * minf(k * 6.0, 1.0) + 2.5 * sin(k * TAU * 4.0)
				)
				if pix.has_method("sync_buffered_position"):
					pix.sync_buffered_position(),
		0.0,
		1.0,
		7.0
	)


func _parade_ende() -> void:
	if is_instance_valid(_kissen):
		var pix := _kissen.get_parent() as Node2D
		_kissen.queue_free()
		if is_instance_valid(pix) and _pixel_boden != Vector2.ZERO:
			Spiel.hinstellen(pix, Vector2(pix.position.x, _pixel_boden.y))
	_kissen = null
	_pixel_boden = Vector2.ZERO


func _lichtkegel() -> void:
	if not _parade_aktiv() or not R.current.has_character("Max"):
		return
	var kegel := Polygon2D.new()
	var quelle: Vector2 = C.get_character("Max").position + Vector2(0, -70)
	kegel.polygon = PackedVector2Array([Vector2.ZERO, Vector2(-60, -230), Vector2(60, -230)])
	kegel.vertex_colors = PackedColorArray(
		[Color(1, 1, 0.92, 0.6), Color(1, 1, 0.92, 0.0), Color(1, 1, 0.92, 0.0)]
	)
	kegel.modulate.a = 0.0
	var mat := CanvasItemMaterial.new()
	mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	kegel.material = mat
	kegel.position = quelle
	kegel.z_index = 50
	kegel.rotation = -0.9
	R.current.add_child(kegel)
	var t := kegel.create_tween()
	t.tween_property(kegel, "modulate:a", 1.0, 0.3)
	t.tween_property(kegel, "rotation", 0.9, 2.4).set_trans(Tween.TRANS_SINE)
	t.tween_property(kegel, "modulate:a", 0.0, 0.2)  # „Das Handy piept einmal und wird schwarz.“
	t.tween_callback(kegel.queue_free)


## Parade, Goldener Sack, Abschied und Übergang ins Zwischenspiel 2
func _abschluss() -> void:
	var alle_drei := _hat("handy") and _hat("kaugummi") and _hat("kugelschreiber")
	# R5-W2-51: Die Parade ist zu sehen: Hermes rennt über die Bahn, Pixel schwebt auf seinem Kissen
	# hinterher (NAR 0220), der Lichtkegel des Handys streift über die Ränge (NAR 0250).
	var z := func(id: String) -> Callable: return Spiel.z(id.split("_")[2], id)
	var zeilen := [_parade_los, z.call("W2_PARA_NAR_0220"), z.call("W2_PARA_VOL_0230")]
	if _hat("handy"):
		zeilen += [z.call("W2_PARA_MAX_0240"), _lichtkegel, z.call("W2_PARA_NAR_0250")]
	if alle_drei:
		zeilen.append(z.call("W2_PARA_PIX_0260"))
	zeilen.append(z.call("W2_PARA_RAM_0270"))
	await Spiel.szene(zeilen)
	_parade_ende()
	Zustand.setze("W2_WUNDERDINGE_BEHALTEN", alle_drei)
	# R5-W2-51: Handy und Sack wechseln sichtbar die Hand, Max schaut dabei zu Ramses
	if R.current.has_character("Ramses") and C.player.has_method("schauen_zu"):
		C.player.schauen_zu(C.get_character("Ramses").position.x)
	if _hat("handy"):
		await Spiel.max_geste("benutzen")
		await _abgeben("handy")
	await _geben("goldener_sack")
	await Spiel.max_geste("hochhalten_sack")
	zeilen = ["W2_PARA_PIX_0300", "W2_PARA_MAX_0310", "W2_PARA_PIX_0320"]
	if int(Zustand.stufe3_zaehler.get("welt-2", 0)) == 0:
		zeilen.append("W2_PARA_PIX_0330")
	zeilen += ["W2_PARA_HER_0340", "W2_PARA_ARC_0350", "W2_PARA_MAX_0360"]
	await _szene(zeilen)
	Zustand.setze("W2_GESCHAFFT")
	await Spiel.zwischenspiel_beginnen(2)


#endregion


## Platz für den kriechenden Sobek bei Pixel, ohne vor einer anderen Figur zu liegen (Review 21.11.,
## GD-W2-10: im Thronsaal lag er quer vor dem Schreiber). Erst die übliche Seite, dann weiter weg,
## dann die andere Seite; ohne freien Platz die übliche.
func _sobek_platz(raum: PopochiuRoom, seite: float) -> Vector2:
	var basis: Vector2 = C.Pixel.position + Vector2(0, 5)
	for dx in [seite, -seite, seite * 1.6, -seite * 1.6, seite * 2.4, -seite * 2.4, seite * 3.2]:
		var p: Vector2 = basis + Vector2(dx, 0)
		if p.x < 60.0 or p.x > raum.width - 60.0:
			continue
		var frei := true
		for c in raum.get_characters():
			if c.script_name in ["Max", "Pixel", "Sobek"] or not c.visible:
				continue
			if (
				absf(c.position.y - p.y) < 40.0
				and absf(c.position.x - p.x) < 115.0 + Spiel._figur_breite(c) / 2.0
			):
				frei = false
				break
		if frei:
			return p
	return basis + Vector2(seite, 0)
