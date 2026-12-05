extends SceneTree
## Werkzeug Kapitolis-Amboss (kein CI-Test): spielt das erste Betreten von Kapitolis in Spieltempo ab
## (Amboss fällt auf Pixel, W4_KAPI_NAR_0050 bis 0070) und speichert alle 100 ms das Bild. Danach ein
## Raumwechsel und zurück, wie nach dem Laden eines Spielstands: Pixel darf nicht hinter dem Amboss stehen
## (cq_raum.gd, hinter_prop). Gibt am Ende Pixels Platz und das verdeckende Prop aus.
##
## Aufruf (mit Fenster):
##   godot --path game --resolution 640x360 -s res://tests/werkzeuge/kapitolis_amboss_aufnahme.gd -- AUSGABE
## Ausgabe: AUSGABE/szene_000.png …, AUSGABE/wieder_000.png …

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
var aus := ""
var laeuft := false


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var args := OS.get_cmdline_user_args()
	aus = (args[0] if args.size() > 0 else "user://kapitolis_amboss").trim_suffix("/") + "/"
	aus = ProjectSettings.globalize_path(aus)
	DirAccess.make_dir_recursive_absolute(aus)
	var spiel = root.get_node("Spiel")
	spiel.testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	spiel.welt_beginnen("welt-4")
	await _warte_bis(
		func(): return spiel.in_szene == 0 and _raum_id() not in ["", "wohnzimmer"], 30.0
	)
	await create_timer(2.0).timeout
	await _warte_bis(func(): return spiel.in_szene == 0, 30.0)
	# Erstes Betreten mit Szene in Spieltempo; Text läuft von selbst weiter (Einstellung „automatisch“)
	root.get_node("E").settings.auto_continue_text = true
	spiel.testmodus = false
	_aufnehmen("szene", 90.0, 0.1)
	root.get_node("R").goto_room(root.get_node("Bauplan").raum_script_name("kapitolis"))
	await _warte_bis(func(): return _raum_id() == "kapitolis" and root.get_node("E").in_room, 15.0)
	await create_timer(1.0).timeout
	await _warte_bis(func(): return spiel.in_szene == 0, 85.0)
	await create_timer(1.5).timeout
	laeuft = false
	await create_timer(0.3).timeout
	_bericht("nach der Szene")
	# Raum verlassen und wieder betreten (wie ein geladener Spielstand im Amboss-Zustand)
	spiel.testmodus = true
	for raum in ["fondue_fabrik", "kapitolis"]:
		root.get_node("R").goto_room(root.get_node("Bauplan").raum_script_name(raum))
		await _warte_bis(func(): return _raum_id() == raum and root.get_node("E").in_room, 15.0)
		await _warte_bis(func(): return spiel.in_szene == 0, 30.0)
	await _frames(30)
	_aufnehmen("wieder", 1.0, 0.1)
	await create_timer(1.1).timeout
	laeuft = false
	_bericht("nach Wiederbetreten")
	print("FERTIG ", aus)
	quit(0)


func _bericht(wann: String) -> void:
	var r = root.get_node("R").current
	var pix = root.get_node("Spiel").figur("PIX")
	if not is_instance_valid(pix) or not pix.is_inside_tree():
		print("PIXEL ", wann, ": nicht im Raum")
		return
	var prop = r.hinter_prop(pix.position)
	print(
		"PIXEL ",
		wann,
		": ",
		pix.position,
		" Max ",
		root.get_node("C").player.position,
		" hinter ",
		prop.script_name if prop else "nichts"
	)


func _frames(n: int) -> void:
	for i in n:
		await process_frame


func _aufnehmen(name: String, max_s: float, takt: float) -> void:
	laeuft = true
	var n := 0
	var ende := Time.get_ticks_msec() + int(max_s * 1000)
	while laeuft and Time.get_ticks_msec() < ende:
		await create_timer(takt).timeout
		var img := root.get_texture().get_image()
		img.convert(Image.FORMAT_RGBA8)
		img.resize(640, 360, Image.INTERPOLATE_NEAREST)
		img.save_png(aus + "%s_%03d.png" % [name, n])
		n += 1


func _raum_id() -> String:
	var r = root.get_node("R").current
	return r.raum_id() if is_instance_valid(r) and r.has_method("raum_id") else ""


func _warte_bis(bed: Callable, max_s: float) -> bool:
	var ende := Time.get_ticks_msec() + int(max_s * 1000)
	while not bed.call():
		if Time.get_ticks_msec() > ende:
			return false
		await process_frame
	return true
