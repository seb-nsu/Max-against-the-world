extends SceneTree
## Werkzeug Tierlauf-Aufnahme (kein CI-Test): spielt die Tier-Bewegungen der Savanne (Gepard-Sprint, Hyänen-Abgang)
## im echten Raum ab und speichert Bild für Bild den Kameraausschnitt, damit Laufweg, Tiefe und Überdeckung mit den
## anderen Figuren im Spiel geprüft werden (nicht nur im zusammengesetzten GIF).
##
## Aufruf (mit Fenster, unter Linux mit xvfb-run):
##   godot --path game --resolution 640x360 -s res://tests/werkzeuge/tierlauf_aufnahme.gd -- AUSGABE
## Ausgabe: AUSGABE/gepard_000.png …, AUSGABE/hyaene_000.png … (alle 60 ms ein Bild).

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
var aus := ""
var laeuft := false


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var args := OS.get_cmdline_user_args()
	aus = (args[0] if args.size() > 0 else "user://tierlauf").trim_suffix("/") + "/"
	aus = ProjectSettings.globalize_path(aus)
	DirAccess.make_dir_recursive_absolute(aus)
	var S = root.get_node("Spiel")
	S.testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	S.welt_beginnen("welt-4")
	await _warte_bis(func(): return S.in_szene == 0 and _raum_id() not in ["", "wohnzimmer"], 30.0)
	S.in_szene = 0
	for versuch in 3:
		root.get_node("R").goto_room(root.get_node("Bauplan").raum_script_name("savanne"))
		await _warte_bis(
			func(): return _raum_id() == "savanne" and root.get_node("E").in_room, 15.0
		)
		await _warte_bis(func(): return S.in_szene == 0, 30.0)
		if _raum_id() == "savanne":
			break
	for i in 20:
		await process_frame
	var W = S.regeln()
	var mx = root.get_node("C").player
	S.testmodus = false
	mx.position = Vector2(330, 340)
	for i in 30:
		await process_frame
	_aufnehmen("gepard", 7.0)
	await W._gepard_sprint()
	root.get_node("Zustand").setze("W4_GEPARD_LIEGT")
	W._bildvarianten("savanne")
	await create_timer(1.0).timeout
	laeuft = false
	await create_timer(0.2).timeout
	_aufnehmen("hyaene", 14.0)
	CQW4Leine.kommen()
	await create_timer(4.0).timeout
	await CQW4Leine.abfuehren()
	await create_timer(0.5).timeout
	laeuft = false
	await create_timer(0.2).timeout
	print("FERTIG ", aus)
	quit(0)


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
