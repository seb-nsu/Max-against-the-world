extends SceneTree
## Bildschirmfotos aus dem echten Spiel (nicht headless), um die Oberfläche zu prüfen.
##
## Aufruf (aus dem Ordner game/, unter Linux ohne Bildschirm mit xvfb-run):
##   xvfb-run -s "-screen 0 1920x1080x24" godot --path . --rendering-driver opengl3 \
##       --resolution 1920x1080 -s res://tests/bildschirmfoto.gd -- ZIELORDNER [--sprache=en] [--grossschrift]
## Schreibt foto_1_sprechblase.png, foto_2_leiste.png, foto_3_gespraech.png,
## foto_4_reisetasche.png (Zwischenspiel 1, Reisetasche mit Pixels Kommentar) und foto_5_notizbuch.png.
## Mit --dunkel stattdessen nur foto_6_dunkel_handy.png (dunkle Apothekengasse in Welt 3, Zeiger auf dem
## Handy; Prüffund 64).
## --grossschrift schaltet die Einstellung „Große Schrift“ für den Lauf ein und am Ende wieder aus.

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
var ziel := "user://fotos/"


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var gross := false
	var dunkel := false
	for a in OS.get_cmdline_user_args():
		if a == "--dunkel":
			dunkel = true
		elif a == "--grossschrift":
			gross = true
		elif a.begins_with("--sprache="):
			TranslationServer.set_locale(a.trim_prefix("--sprache="))  # z. B. --sprache=en
		else:
			ziel = a.trim_suffix("/") + "/"
	DirAccess.make_dir_recursive_absolute(ziel)
	# Steuerungshilfe aus, sonst verdeckt sie Leiste, Gespräch und Notizbuch (eigenes Foto in
	# bildschirmfoto_menues.gd); eigene Einstellungsdatei, damit die echte unberührt bleibt
	var einst = root.get_node("Einstellungen")
	einst.datei = "user://foto_settings.cfg"
	einst.setze("grosse_schrift", gross)
	var hinweis_vorher = einst.wert("steuerung_hinweis")
	einst.setze("steuerung_hinweis", false)
	root.get_node("E").settings.auto_continue_text = false
	CQSaveLoad.ordner = "user://foto_saves/"
	if dunkel:
		root.get_node("Spiel").testmodus = true
		change_scene_to_file(STARTRAUM)
		await _warte(3.0)
		await _dunkel_handy(root.get_node("Spiel"))
		einst.setze("grosse_schrift", false)
		einst.setze("steuerung_hinweis", hinweis_vorher)
		quit(0)
		return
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
	# Zeigertext zum Gegenstand unter dem Zeiger (Prüffund 1424: vorher stand „Sofa“ neben der
	# Maus über der Wand): Zeiger auf den ersten Gegenstand der Leiste, dessen Name als Text
	var name_unter := ""
	var leiste := root.find_child("SimpleClickBar", true, false)
	var box: Control = leiste.get("box") if leiste else null
	for k in box.get_children() if box else []:
		if k is Control and k.visible and k.size.x > 0.0:
			var mitte: Vector2 = (k as Control).get_global_rect().get_center()
			bewegung = InputEventMouseMotion.new()
			bewegung.position = mitte
			bewegung.global_position = mitte
			Input.parse_input_event(bewegung)
			name_unter = tr(str(k.get("description")))
			break
	await _warte(0.5)
	root.get_node("G").show_hover_text(name_unter)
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
	# Die Auswahlleiste blieb nach stop() stehen und lag in foto_4 über Pixels Blase
	var menue := root.find_child("DialogMenu", true, false)
	if menue:
		menue.hide()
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
	# Zeiger in die Mitte: oben klappte er die Leiste über die Kopfzeilen der Tasche auf
	var mitte := InputEventMouseMotion.new()
	mitte.position = Vector2(320, 200)
	mitte.global_position = mitte.position
	Input.parse_input_event(mitte)
	root.get_node("R").goto_room("Dachboden")
	await _warte(4.0)
	var tasche = load("res://skripte/reisetasche.gd").new(1)  # erst zur Laufzeit: braucht die Autoloads
	root.get_node("G").block()  # wie Spiel.reisetasche_packen: Leiste zu, sonst lag sie über den Kopfzeilen
	spiel.hud.visible = false
	var n = spiel.REISETASCHE.instantiate()
	spiel.add_child(n)
	n.zeigen(tasche)
	tasche.beruehren("Socke")
	await _warte(1.5)
	await _foto("foto_4_reisetasche")
	n.queue_free()
	spiel.hud.visible = true
	root.get_node("G").unblock()
	einst.setze("grosse_schrift", false)
	einst.setze("steuerung_hinweis", hinweis_vorher)
	quit(0)


## Dunkle Szene (Prüffund 64): Apothekengasse in Welt 3, dunkelster Raum; Leiste offen, Zeiger auf dem Handy.
## Läuft als eigener Durchgang (--dunkel) ab dem Testmodus-Start: Nach Gespräch und Reisetasche blieben
## deren Flächen stehen und verdeckten den Raum.
func _dunkel_handy(sp) -> void:
	var z3 = root.get_node("Zustand")
	z3.abschnitt = "welt-3"
	z3.setze_wert("W3_EBENE", "realitaet")
	var i3 = root.get_node("I")
	i3.is_restoring = true
	sp.geben("Handy")
	i3.is_restoring = false
	sp.herkunft_raum = ""
	root.get_node("R").goto_room("Apothekengasse")
	for t in 40:
		if (
			root.get_node("E").in_room
			and str(root.get_node("R").current.script_name) == "Apothekengasse"
		):
			break
		await _warte(0.25)
	for t in 80:  # Ankunftsszene (Kamerafahrt zum Automaten) abwarten
		if sp.in_szene == 0 and not root.get_node("E").playing_queue:
			break
		await _warte(0.25)
	await _warte(1.0)
	var zeiger := InputEventMouseMotion.new()
	zeiger.position = Vector2(320, 7)
	zeiger.global_position = zeiger.position
	Input.parse_input_event(zeiger)
	await _warte(1.0)
	var handy = i3.get_item_instance("Handy")
	root.get_node("G").show_hover_text(tr(handy.description) if handy else "Handy")
	await _foto("foto_6_dunkel_handy")
	root.get_node("G").show_hover_text()


func _warte(s: float) -> void:
	await create_timer(s).timeout


func _foto(name: String) -> void:
	await process_frame
	await process_frame
	var bild := root.get_texture().get_image()
	var pfad := ziel + name + ".png"
	bild.save_png(pfad)
	print("Foto: ", pfad, " ", bild.get_size())
