extends SceneTree
## Werkzeug W4-Reste-Aufnahme (kein CI-Test): spielt die Bewegungen vom 4.12. im echten Raum ab und speichert alle
## 60 ms das Bild: Flimmer (W4-B01 bis B03) im Testbild, Pixel benommen mit Sternchen (W4-B15) in Kapitolis, den
## schwebenden Geist und einen vorbeiziehenden (W4-B13) im Spukhaus-Keller und in der Halle und den Käsemann
## (W4-P04, P04b) in der Fondue-Fabrik.
##
## Aufruf (mit Fenster):
##   godot --path game --resolution 640x360 -s res://tests/werkzeuge/w4_reste_aufnahme.gd -- AUSGABE
## Ausgabe: AUSGABE/<name>_000.png …

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
var aus := ""
var laeuft := false


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var args := OS.get_cmdline_user_args()
	aus = (args[0] if args.size() > 0 else "user://w4_reste").trim_suffix("/") + "/"
	aus = ProjectSettings.globalize_path(aus)
	DirAccess.make_dir_recursive_absolute(aus)
	var S = root.get_node("Spiel")
	S.testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	S.welt_beginnen("welt-4")
	await _warte_bis(func(): return S.in_szene == 0 and _raum_id() not in ["", "wohnzimmer"], 30.0)
	S.in_szene = 0
	var C = root.get_node("C")

	# Testbild: Flimmer
	await _gehe("testbild")
	S.testmodus = false
	var f = S.figur("FLI")
	C.player.position = Vector2(f.position.x - 110.0, 330.0)
	await _frames(20)
	for g in ["ploppen", "flackern", "kichern", "ploppen_weg"]:
		_aufnehmen("flimmer_" + g, 6.0)
		if g == "flackern":
			f.geste_halten(g, 5.2, false)
			await create_timer(5.3).timeout
		else:
			await f.geste(g)
		await create_timer(0.3).timeout
		laeuft = false
		await create_timer(0.2).timeout
	if not f.is_inside_tree():
		S.figur_hier("Flimmer", true)

	# Kapitolis: Amboss, dann Sternchen über Pixel
	S.testmodus = true
	await _gehe("kapitolis")
	S.testmodus = false
	await _frames(30)
	_aufnehmen("pixel_sternchen", 4.0)
	var fx = load("res://skripte/effekte.gd")
	fx.zeilen_bild("W4_KAPI_NAR_0050")
	await create_timer(0.8).timeout
	fx.zeilen_bild("W4_KAPI_PIX_0070")
	var pix = S.figur("PIX")
	if is_instance_valid(pix) and pix.is_inside_tree():
		await pix.geste("benommen")
	await create_timer(0.5).timeout
	laeuft = false
	await create_timer(0.2).timeout
	# dieselbe Geste ohne den Amboss-Prop davor (am Standplatz verdeckt er Pixel bis auf den Kopf)
	var amboss = root.get_node("R").current.get_prop("Amboss")
	if is_instance_valid(pix) and pix.is_inside_tree() and is_instance_valid(amboss):
		amboss.visible = false
		await _frames(10)
		_aufnehmen("pixel_benommen_frei", 4.0)
		fx.zeilen_bild("W4_KAPI_PIX_0070")
		await pix.geste("benommen")
		await create_timer(0.5).timeout
		laeuft = false
		await create_timer(0.2).timeout
		amboss.visible = true

	# Spukhaus-Keller: Geist schwebt
	S.testmodus = true
	await _gehe("spukhaus_keller")
	S.testmodus = false
	var g = S.figur("GST")
	C.player.position = Vector2(clampf(g.position.x + 120.0, 60.0, 600.0), 340.0)
	await _frames(20)
	S.regeln()._geist_schweben()
	_aufnehmen("geist_schweben", 5.4)
	await create_timer(5.5).timeout
	laeuft = false
	await create_timer(0.2).timeout
	_aufnehmen("geist_vorbei", 12.6)
	await S.regeln().geist_zieht_vorbei(root.get_node("R").current, true, 180.0)
	laeuft = false
	await create_timer(0.2).timeout

	# Spukhaus-Halle: ein Geist zieht nach links vorbei
	S.testmodus = true
	await _gehe("spukhaus_halle")
	S.testmodus = false
	await _frames(20)
	_aufnehmen("geist_vorbei_halle", 12.6)
	await S.regeln().geist_zieht_vorbei(root.get_node("R").current, false, 170.0)
	laeuft = false
	await create_timer(0.2).timeout

	# Fondue-Fabrik: Käsemann
	S.testmodus = true
	await _gehe("fondue_fabrik")
	S.testmodus = false
	S.regeln()._variante("Max", "max_kaesemann")
	await _frames(20)
	for k in ["heldenpose", "voran", "maske_ab", "erklaeren", "werfen"]:
		_aufnehmen("kaesemann_" + k, 6.0)
		await C.player.geste(k)
		await create_timer(0.5).timeout
		laeuft = false
		await create_timer(0.2).timeout
		C.player.geste_ende()
	# Maske im Gang und beim Reden (kaesemann.py, Überarbeitung 4.12. abends)
	_aufnehmen("kaesemann_laufen", 5.0)
	var start: Vector2 = C.player.position
	await C.player.walk_to(start + Vector2(-140.0, 0.0))
	await C.player.walk_to(start)
	laeuft = false
	await create_timer(0.2).timeout
	_aufnehmen("kaesemann_reden", 2.5)
	C.player.play_animation("talk")
	await create_timer(2.4).timeout
	laeuft = false
	C.player.play_animation("idle")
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
	await _frames(20)


func _frames(n: int) -> void:
	for i in n:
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
