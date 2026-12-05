extends SceneTree
## Werkzeug Käsemann-Aufnahme (kein CI-Test): Welt 4 mit gelöstem R10 in Kapitolis, Max läuft ein Stück;
## alle 60 ms ein Bild des Kameraausschnitts, dann in die Savanne (dort wieder normaler Max).
##   godot --path game --resolution 640x360 -s res://tests/werkzeuge/kaesemann_aufnahme.gd -- AUSGABE

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
var aus := ""
var laeuft := false


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var args := OS.get_cmdline_user_args()
	aus = ProjectSettings.globalize_path(
		(args[0] if args.size() > 0 else "user://kaesemann").trim_suffix("/") + "/"
	)
	DirAccess.make_dir_recursive_absolute(aus)
	var S = root.get_node("Spiel")
	S.testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	S.welt_beginnen("welt-4")
	await _warte_bis(func(): return S.in_szene == 0 and _raum_id() not in ["", "wohnzimmer"], 30.0)
	S.in_szene = 0
	root.get_node("Zustand").loese("R10")
	for raum in ["kapitolis", "savanne"]:
		await _gehe(raum)
		S.testmodus = false
		var mx = root.get_node("C").player
		mx.position = Vector2(200, 330)
		for i in 10:
			await process_frame
		_aufnehmen(raum, 4.0)
		await mx.laufen_zu(Vector2(330, 330), 70.0)
		await create_timer(0.5).timeout
		laeuft = false
		await create_timer(0.2).timeout
		S.testmodus = true
	print("FERTIG ", aus)
	quit(0)


func _gehe(raum: String) -> void:
	var S = root.get_node("Spiel")
	for versuch in 3:
		root.get_node("R").goto_room(root.get_node("Bauplan").raum_script_name(raum))
		await _warte_bis(func(): return _raum_id() == raum and root.get_node("E").in_room, 15.0)
		await _warte_bis(func(): return S.in_szene == 0, 30.0)
		if _raum_id() == raum:
			break
	for i in 20:
		await process_frame


func _aufnehmen(name: String, max_s: float) -> void:
	laeuft = true
	var n := 0
	var ende := Time.get_ticks_msec() + int(max_s * 1000)
	while laeuft and Time.get_ticks_msec() < ende:
		await create_timer(0.06).timeout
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
