extends SceneTree
## Werkzeug Tiergesten-Aufnahme (kein CI-Test): spielt die Gesten der Tiere (Bögen W4-T01 bis T06) im echten Raum ab
## und speichert alle 60 ms den Kameraausschnitt, damit Lage, Fußlinie und Überdeckung mit den anderen Figuren
## im Spiel geprüft werden. Max steht neben dem Tier, damit die Kamera es zeigt.
##
## Aufruf (mit Fenster, unter Linux mit xvfb-run):
##   godot --path game --resolution 640x360 -s res://tests/werkzeuge/tiergesten_aufnahme.gd -- AUSGABE
## Ausgabe: AUSGABE/<kürzel>_<geste>_000.png …

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
const SAVANNE := [
	["LOE", "schnauben"],
	["LOE", "augen_rollen"],
	["HYA", "lachen"],
	["FLA", "tuscheln"],
	["GEI", "eincremen"],
	["NAS", "schnarchen"],
	["LOE", "krone_aufstehen"],
	["LOE", "bruellen"],
	["LOE", "krone_nehmen"],
	["LOE", "krone_sprung"],
	["LOE", "krone_aufsetzen"]
]
const KELLER := [["GST", "erschrecken"], ["GST", "fliehen"], ["GST", "flucht"]]
const FRIEDHOF := [["ZOM", "ins_grab"], ["ZOM", "aufstehen"]]
var aus := ""
var laeuft := false


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var args := OS.get_cmdline_user_args()
	aus = (args[0] if args.size() > 0 else "user://tiergesten").trim_suffix("/") + "/"
	aus = ProjectSettings.globalize_path(aus)
	DirAccess.make_dir_recursive_absolute(aus)
	var S = root.get_node("Spiel")
	S.testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	S.welt_beginnen("welt-4")
	await _warte_bis(func(): return S.in_szene == 0 and _raum_id() not in ["", "wohnzimmer"], 30.0)
	S.in_szene = 0
	for raum in ["savanne", "spukhaus_keller", "friedhof"]:
		S.testmodus = true
		await _gehe(raum)
		S.testmodus = false  # sonst überspringt geste() die Animation
		for g in {"savanne": SAVANNE, "spukhaus_keller": KELLER, "friedhof": FRIEDHOF}[raum]:
			var f = S.figur(g[0])
			if f == null or not f.hat_animation(g[1]):
				print("FEHLT ", g)
				continue
			root.get_node("C").player.position = Vector2(
				clampf(f.position.x + 90.0, 60.0, 1220.0), 340.0
			)
			for i in 20:
				await process_frame
			_aufnehmen("%s_%s" % [g[0].to_lower(), g[1]], 12.0)
			if g[1] == "flucht":  # Wegschweben wie in welt_4.gd (_geist_flucht)
				await S.regeln()._geist_flucht()
			else:
				await f.geste(g[1])
			await create_timer(0.3).timeout
			laeuft = false
			await create_timer(0.2).timeout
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
