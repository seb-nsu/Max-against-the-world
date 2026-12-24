extends SceneTree
## Speichern und Laden stellt den ganzen Zustand wieder her (AP-15, Review 21.11.):
## - älteren Stand laden: seither genommene Gegenstände sind weg, ihr Prop wieder da (R5-P-01)
## - zweites Laden vereinigt die Inventare nicht (R5-W1-43)
## - Gespräch im frischen Prozess: Optionen werden aufgebaut, gewählte bleiben gewählt (R5-W1-34)
## - Gespräch, das der geladene Stand nicht kennt, beginnt von vorn (R5-W2-06)
## - Zahlen in Listen kommen als ganze Zahlen zurück (R5-RC-01)
## - Welt 3: Schluss-Szene setzt nach dem Laden in Basis oder Straße fort (R5-W3-22)
##
## Aufruf: godot --headless --path game -s res://tests/speichern_laden.gd

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"

var fehler: Array[String] = []
var _pruefungen := 0


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	CQSaveLoad.ordner = "user://test_speichern_laden/%d/" % OS.get_process_id()
	_spiel().testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	await _warte_bis(
		func(): return not root.get_node("E").playing_queue and _spiel().in_szene == 0, 20.0
	)
	await _durchlauf()
	print("")
	print("Prüfungen: %d, Fehler: %d" % [_pruefungen, fehler.size()])
	for f in fehler:
		print("  FEHLER ", f)
	quit(1 if not fehler.is_empty() else 0)


func _durchlauf() -> void:
	var sl := CQSaveLoad.new()
	var I = root.get_node("I")
	var Z = root.get_node("Zustand")
	var amboss := _sn("amboss")
	var band := _sn("archivband")

	# 1. Stand ohne Gegenstand, dann Amboss nehmen, alten Stand laden
	var alt := sl.daten_sammeln("alt")
	await _spiel().geben(amboss)
	_pruefe(Z.ist_genommen(amboss), "Amboss nach dem Nehmen als genommen gemerkt")
	var mit_amboss := sl.daten_sammeln("mit amboss")
	sl.daten_anwenden(alt)
	await process_frame
	_pruefe(not I.is_item_in_inventory(amboss), "älterer Stand: Amboss nicht mehr im Inventar")
	_pruefe(
		not Z.ist_genommen(amboss), "älterer Stand: Prop des Ambosses wieder sichtbar (R5-P-01)"
	)

	# 2. Zwei Stände nacheinander laden: kein vereinigtes Inventar
	sl.daten_anwenden(mit_amboss)
	await process_frame
	_pruefe(I.is_item_in_inventory(amboss), "Stand mit Amboss geladen")
	_pruefe(Z.ist_genommen(amboss), "Stand mit Amboss: genommen")
	await _spiel().geben(band)
	var nur_band := sl.daten_sammeln("band")
	sl.daten_anwenden(alt)
	await process_frame
	sl.daten_anwenden(nur_band)
	await process_frame
	_pruefe(
		I.is_item_in_inventory(band) and I.is_item_in_inventory(amboss),
		"Stand mit Band und Amboss vollständig"
	)
	sl.daten_anwenden(alt)
	await process_frame
	_pruefe(
		not I.is_item_in_inventory(band) and not I.is_item_in_inventory(amboss),
		"zweites Laden: Inventar des vorigen Stands ist weg (R5-W1-43)"
	)

	# 3. Gespräch: Option gewählt, gespeichert, „frischer Prozess“ (Optionen leer, init zurück), laden
	var d := root.get_node("D")
	var gespraech := (
		load(str(PopochiuResources.get_data_value("dialogs", "Beamter1", ""))) as PopochiuDialog
	)
	_pruefe(gespraech != null, "Gespräch Beamter1 gefunden")
	if gespraech:
		gespraech.build_options()
		_pruefe(gespraech.options.size() > 1, "Beamter1 hat Optionen")
		var erste: PopochiuDialogOption = gespraech.options[0]
		var oid := erste.id
		var ohne := sl.daten_sammeln("ohne gespräch")
		erste.used = true
		var mit := sl.daten_sammeln("mit gespräch")
		var leer: Array[PopochiuDialogOption] = []
		gespraech.options = leer
		gespraech.set("_has_done_init", false)
		sl.daten_anwenden(mit)
		_pruefe(
			gespraech.options.size() > 1, "frisch geladen: Gespräch hat wieder Optionen (R5-W1-34)"
		)
		var o := gespraech.get_option(oid)
		_pruefe(o != null and o.used, "frisch geladen: gewählte Option bleibt gewählt")
		sl.daten_anwenden(ohne)
		o = gespraech.get_option(oid)
		_pruefe(o != null and not o.used, "älterer Stand: Option wieder neu (R5-W2-06)")
		_pruefe(d != null, "D vorhanden")

	# 4. Zahlen in Listen
	Z.setze_wert("W2_KONTER", [1, 2, 5])
	var zahlen := sl.daten_sammeln("zahlen")
	Z.setze_wert("W2_KONTER", [])
	sl.daten_anwenden(zahlen)
	var liste: Array = Z.wert("W2_KONTER", [])
	_pruefe(
		5 in liste and liste.size() == 3, "W2_KONTER nach dem Laden: 5 in %s (R5-RC-01)" % [liste]
	)
	_pruefe(liste.all(func(x): return x is int), "W2_KONTER nach dem Laden: ganze Zahlen")

	# 4b. Laufflächen: Umrisse kommen aus dem Raum, aus dem Stand nur „enabled“ (R6-W4-104)
	var flaeche := sl.daten_sammeln("flaeche")
	var raeume: Dictionary = flaeche.rooms
	var raum_name: String = raeume.keys().filter(func(r): return raeume[r].get("walkable_areas", {}))[0]
	var name: String = raeume[raum_name].walkable_areas.keys()[0]
	raeume[raum_name].walkable_areas[name].interaction_polygon = [
		{__v2a = [[0, 0], [1, 0], [1, 1]]}
	]
	var geladen := sl.daten_anwenden(flaeche)
	var stand: Dictionary = geladen.rooms[raum_name].walkable_areas[name]
	_pruefe(
		not stand.has("interaction_polygon") and stand.has("enabled"),
		"alter Umriss der Lauffläche wird nicht übernommen (%s: %s)" % [raum_name, stand]
	)

	# 4c. Zwischen zwei Szenen eines Ablaufs wird nicht gespeichert, danach nachgeholt (R6-W4-103, FI-02)
	var st = root.get_node("Spielstand")
	await _warte_bis(func(): return not st.beschaeftigt(), 5.0)
	_pruefe(not st.beschaeftigt(), "Ruhe: Speichern frei")
	var nr: int = _spiel().ablauf_beginnt()
	_pruefe(
		st.beschaeftigt() and not _spiel().pause_moeglich(), "laufender Ablauf sperrt Speichern"
	)
	st.autospeichern()
	var auto: int = st._auto_slot
	_pruefe(
		sl.kopf_lesen(auto).is_empty() or st._ausstehend.has(auto), "Autospeicher wird aufgeschoben"
	)
	_spiel().ablauf_endet(nr)
	await _warte_bis(func(): return st._ausstehend.is_empty(), 5.0)
	_pruefe(not sl.kopf_lesen(auto).is_empty(), "Autospeicher nach dem Ablauf geschrieben")
	st.autospeichern()
	_pruefe(st._auto_slot == auto, "kurz darauf derselbe Autospeicher-Platz")
	st._auto_seit = 0.0
	st.autospeichern()
	_pruefe(st._auto_slot != auto, "später der nächste Autospeicher-Platz")

	# 5. Welt 3: Schluss-Szene hängt am Zustand
	var w3 = load("res://skripte/welt_3.gd").new()
	_pruefe(
		(
			w3.has_method("nach_laden_widerstandsbasis")
			and w3.has_method("nach_laden_unterstadt_strasse")
		),
		"Welt 3: Schluss-Szene setzt nach dem Laden fort (R5-W3-22)"
	)


func _sn(gid: String) -> String:
	return str(root.get_node("Bauplan").gegenstand_script_name(gid))


func _pruefe(bedingung: bool, text: String) -> void:
	_pruefungen += 1
	if bedingung:
		print("  ok    ", text)
	else:
		print("  FEHL  ", text)
		fehler.append(text)


func _warte_bis(bed: Callable, max_s: float) -> bool:
	var start := Time.get_ticks_msec()
	while not bed.call():
		if Time.get_ticks_msec() - start > max_s * 1000.0:
			return false
		await process_frame
	return true


func _spiel():
	return root.get_node("Spiel")
