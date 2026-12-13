extends SceneTree
## Bildschirmfotos aus dem echten Spiel (nicht headless), um die Oberfläche zu prüfen.
##
## Aufruf (aus dem Ordner game/, unter Linux ohne Bildschirm mit xvfb-run):
##   xvfb-run -s "-screen 0 1920x1080x24" godot --path . --rendering-driver opengl3 \
##       --resolution 1920x1080 -s res://tests/bildschirmfoto.gd -- ZIELORDNER [--sprache=en]
## Schreibt foto_1_sprechblase.png, foto_2_leiste.png, foto_3_gespraech.png und
## foto_4_reisetasche.png (Zwischenspiel 1, Reisetasche mit Pixels Kommentar) und foto_5_notizbuch.png.

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
var ziel := "user://fotos/"


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--sprache="):
			TranslationServer.set_locale(a.trim_prefix("--sprache="))  # z. B. --sprache=en
		else:
			ziel = a.trim_suffix("/") + "/"
	DirAccess.make_dir_recursive_absolute(ziel)
	root.get_node("E").settings.auto_continue_text = false
	CQSaveLoad.ordner = "user://foto_saves/"
	# Steuerungshilfe aus, sonst verdeckt sie Leiste, Gespräch und Notizbuch (eigenes Foto in
	# bildschirmfoto_menues.gd); eigene Einstellungsdatei, damit die echte unberührt bleibt
	var einst = root.get_node("Einstellungen")
	einst.datei = "user://foto_settings.cfg"
	einst.setze("steuerung_hinweis", false)
	change_scene_to_file(STARTRAUM)
	# Intro: Opa ruft aus dem Off, Max antwortet; die erste Blase abwarten
	await _warte(5.0)
	await _foto("foto_1_sprechblase")
	# Text weiterklicken, bis das Intro durch ist
	for i in 40:
		var g = root.get_node("G")
		if not g.gui.is_showing_dialog_line and root.get_node("Spiel").in_szene == 0:
			break
		var k := InputEventMouseButton.new()
		k.button_index = MOUSE_BUTTON_LEFT
		k.pressed = true
		Input.parse_input_event(k)
		await _warte(0.4)
	# Leiste aufklappen: Maus an den oberen Rand, Objektname unter dem Zeiger
	# Ohne warp_mouse: Die Leiste liest die Lage aus dem Ereignis (WF-09, WF-10)
	var bewegung := InputEventMouseMotion.new()
	bewegung.position = Vector2(320, 7)
	bewegung.global_position = bewegung.position
	Input.parse_input_event(bewegung)
	await _warte(1.0)
	root.get_node("G").show_hover_text("Sofa")
	await _foto("foto_2_leiste")
	# Gespräch mit Opa: Auswahl unten
	root.get_node("G").show_hover_text()
	var dialog = root.get_node("D").get_instance("Opa")
	if dialog:
		dialog.start()
	await _warte(2.0)
	await _foto("foto_3_gespraech")
	if dialog:
		dialog.stop()
	await _warte(1.0)
	# Notizbuch (Ziele und Seiten, nach dem Intro)
	var sp = root.get_node("Spiel")
	sp.notizbuch_oeffnen()
	await _warte(1.0)
	await _foto("foto_5_notizbuch")
	if sp.has_node("Notizbuch"):
		sp.get_node("Notizbuch").queue_free()
	await _warte(0.5)
	# Reisetasche im Zwischenspiel 1: Dachboden, ein paar Gegenstände aus Welt 1
	var zustand = root.get_node("Zustand")
	zustand.abschnitt = "finale"
	zustand.setze_wert("ZWISCHENSPIEL", 1)
	zustand.setze("ZS1_EI_ABGEGEBEN")
	var spiel = root.get_node("Spiel")
	var inv = root.get_node("I")
	inv.is_restoring = true  # ohne die Einblend-Wartezeit der Leiste
	for sn in ["Kochloeffel", "Socke", "Eimer", "Zeugnis", "ZiegenfellVorleger", "Ketchup"]:
		spiel.geben(sn)
	inv.is_restoring = false
	root.get_node("R").goto_room("Dachboden")
	await _warte(4.0)
	var tasche = load("res://skripte/reisetasche.gd").new(1)  # erst zur Laufzeit: braucht die Autoloads
	spiel.hud.visible = false
	var n = spiel.REISETASCHE.instantiate()
	spiel.add_child(n)
	n.zeigen(tasche)
	tasche.beruehren("Socke")
	await _warte(1.5)
	await _foto("foto_4_reisetasche")
	quit(0)


func _warte(s: float) -> void:
	await create_timer(s).timeout


func _foto(name: String) -> void:
	await process_frame
	await process_frame
	var bild := root.get_texture().get_image()
	var pfad := ziel + name + ".png"
	bild.save_png(pfad)
	print("Foto: ", pfad, " ", bild.get_size())
