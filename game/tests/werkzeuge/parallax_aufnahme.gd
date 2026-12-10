extends SceneTree
## Werkzeug Parallax-Aufnahme (kein CI-Test, 10.12.2026): fährt die Kamera in breiten Räumen von links
## nach rechts und speichert jedes Bild, damit sich die Parallax-Ebenen (Layout „ebenen“) im Raum mit
## allen Figuren als GIF in Spieltempo prüfen lassen (Bilder zusammensetzen: tools/parallax_gif.py).
##
##   godot --path game -s res://tests/werkzeuge/parallax_aufnahme.gd -- ABSCHNITT AUSGABE nur=raum,raum [schritt=8]
##   [stand=X]  statt der Fahrt 12 s Zeitraffer mit der Kamera bei X
##   [leben]    Ruhe-Schleifen der Figuren an (sonst Testmodus: feste Bilder)
## Ausgabe: AUSGABE/<raum>/bild_000.png …

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
var aus := ""
var welt := ""
var nur: Array = []
var schritt := 8
var stand := -1
var leben := false


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var bp = root.get_node("Bauplan")
	for a in OS.get_cmdline_user_args():
		if a.begins_with("nur="):
			nur = Array(a.trim_prefix("nur=").split(","))
		elif a.begins_with("schritt="):
			schritt = int(a.trim_prefix("schritt="))
		elif a.begins_with("stand="):
			stand = int(a.trim_prefix("stand="))
		elif a == "leben":
			leben = true
		elif bp.plaene.has(a):
			welt = a
		else:
			aus = a.trim_suffix("/") + "/"
	if welt == "" or aus == "":
		print("FEHLER: Aufruf -- ABSCHNITT AUSGABE [nur=…]")
		quit(2)
		return
	var spiel = root.get_node("Spiel")
	spiel.testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	if welt != "prolog":
		spiel.welt_beginnen(welt)
		await _warte_bis(func(): return _raum_id() != "" and _raum_id() != "wohnzimmer", 15.0)
		await _warte_bis(func(): return spiel.in_szene == 0, 30.0)
		spiel.in_szene = 0
	for r in bp.plaene[welt].get("raeume", []):
		if not nur.is_empty() and not r.id in nur:
			continue
		await _geh(r.id)
		if _raum_id() != r.id:
			print("FEHLER: Raum %s nicht erreicht" % r.id)
			continue
		if leben:
			spiel.testmodus = false
			root.get_node("R").current.ruhe_anwenden()
		await _fahrt(r.id)
		spiel.testmodus = true
	print("FERTIG")
	quit(0)


func _fahrt(rid: String) -> void:
	var raum = root.get_node("R").current
	var breite := int(raum.get("width")) if raum.get("width") else 640
	var ziel := aus + rid + "/"
	DirAccess.make_dir_recursive_absolute(ziel)
	var figuren = root.get_node("C")
	var kam: Camera2D = root.get_node("E").camera
	var besitzer = figuren.camera_owner
	figuren.camera_owner = null
	var hud = root.get_node("Spiel").hud
	if is_instance_valid(hud):
		hud.visible = false
	var n := 0
	var wege: Array = range(320, breite - 320 + 1, schritt)
	if wege.is_empty() or wege[-1] != breite - 320:
		wege.append(breite - 320)
	var zeitraffer := breite <= 640 or stand >= 0
	if zeitraffer:
		wege = []  # Raum scrollt nicht: 12 s Zeitraffer im Stand (treibender Nebel), alle 0,1 s ein Bild
		for k in 120:
			wege.append(stand if stand >= 0 else 320)
	for cx in wege:
		kam.position = Vector2(cx, kam.position.y)
		kam.reset_smoothing()
		if zeitraffer and n > 0:
			await create_timer(0.1).timeout
		for i in 20 if n == 0 else 2:
			await process_frame
		var im := root.get_texture().get_image()
		im.convert(Image.FORMAT_RGBA8)
		im.resize(640, 360, Image.INTERPOLATE_NEAREST)
		im.save_png(ziel + "bild_%03d.png" % n)
		n += 1
	if is_instance_valid(hud):
		hud.visible = true
	figuren.camera_owner = besitzer
	print("RAUM ", rid, " ", n, " Bilder")


func _geh(rid: String) -> void:
	for versuch in 3:
		await _warte_bis(func(): return root.get_node("Spiel").in_szene == 0, 30.0)
		root.get_node("Spiel").herkunft_raum = ""
		root.get_node("R").goto_room(root.get_node("Bauplan").raum_script_name(rid))
		await _warte_bis(
			func():
				var r = root.get_node("R").current
				return r != null and r.has_method("raum_id") and r.raum_id() == rid and r.is_current,
			15.0
		)
		await _warte_bis(func(): return root.get_node("Spiel").in_szene == 0, 30.0)
		for i in 10:
			await process_frame
		if _raum_id() == rid:
			return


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
