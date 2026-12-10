extends SceneTree
## Werkzeug Figurenlauf-Aufnahme (kein CI-Test, Prio 1 03.12.): eine Figur in ihrem Raum läuft mit ihrer
## Gangart von x1 nach x2; alle 60 ms ein Bild des Kameraausschnitts. Für GIFs in Spieltempo vor dem Zeigen.
##   godot --path game --resolution 640x360 -s res://tests/werkzeuge/figurlauf_aufnahme.gd -- \
##       AUSGABE WELT RAUM FIGUR X1 X2 [TEMPO] [ANIM] [SCHALTER,…] [VARIANTE] [Y] [Y2]
## Y2: Ziel-Fußlinie für Wege in die Tiefe (Gang nach vorn/hinten prüfen).
## SCHALTER sind Rätsel-IDs, die vorher als gelöst gelten (z. B. R6), oder Zustände mit „=“ (W4_X=1).

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
var aus := ""
var laeuft := false


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var a := OS.get_cmdline_user_args()
	aus = ProjectSettings.globalize_path(a[0].trim_suffix("/") + "/")
	DirAccess.make_dir_recursive_absolute(aus)
	var welt: String = a[1]
	var raum: String = a[2]
	var figur: String = a[3]
	var x1 := float(a[4])
	var x2 := float(a[5])
	var tempo := float(a[6]) if a.size() > 6 else 90.0
	var anim: String = a[7] if a.size() > 7 else "walk"
	var schalter: String = a[8] if a.size() > 8 else ""
	var variante: String = a[9] if a.size() > 9 else ""
	var S = root.get_node("Spiel")
	var Z = root.get_node("Zustand")
	S.testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	if welt != "prolog":
		S.welt_beginnen(welt)
		await _warte_bis(
			func(): return S.in_szene == 0 and _raum_id() not in ["", "wohnzimmer"], 30.0
		)
	S.in_szene = 0
	for s in schalter.split(",", false):
		if "=" in s:
			Z.setze(s.get_slice("=", 0))
		else:
			Z.loese(s)
	await _gehe(raum)
	var f = root.get_node("C").get_character(figur)
	S.figur_hier(figur, true)
	if variante != "" and f.has_method("grafik_laden"):
		f.grafik_laden("" if variante == "-" else variante)
	var y: float = f.position.y
	if a.size() > 10:
		y = float(a[10])  # Fußlinie für Figuren, die vorher nicht im Raum standen
	S.hinstellen(f, Vector2(x1, y))
	S.testmodus = false
	if root.get_node("R").current.has_method("_effekte_setzen"):
		root.get_node("R").current._effekte_setzen()  # im Testmodus beim Betreten ausgelassen
	for i in 10:
		await process_frame
	_aufnehmen(figur, 12.0)
	var y2 := float(a[11]) if a.size() > 11 else y
	if x1 == x2 and y2 == y:  # gleiche Stelle: die Bewegung „anim“ als Geste abspielen (Gesten in Spieltempo prüfen)
		await create_timer(0.3).timeout
		await f.geste(anim)
	else:
		await f.laufen_zu(Vector2(x2, y2), tempo, anim)
	await create_timer(0.4).timeout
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
