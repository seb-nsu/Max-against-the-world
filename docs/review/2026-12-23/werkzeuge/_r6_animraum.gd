extends SceneTree
## Review 23.12.2026: eine Animation im echten Raum abspielen und als Bildfolge sichern (kein CI-Test, ändert nichts).
## Nach dem Muster von game/tests/werkzeuge/tiergesten_aufnahme.gd, aber mit Abschnitt, Raum, Figur und Animation als Parameter.
##
## Benutzen: diese Datei nach <checkout>/game/tests/_r6_animraum.gd kopieren (Muster _*.gd ist in .gitignore), dann
##   xvfb-run -a /home/user/werkzeug/godot-gl --path <checkout>/game --audio-driver Dummy --resolution 640x360 \
##       -s res://tests/_r6_animraum.gd -- AUSGABE ABSCHNITT RAUM AUFTRAG [AUFTRAG …]
## ABSCHNITT: prolog | welt-1 … welt-4 | finale | zs1 | zs2 | zs3   (stellt nur den Anfangszustand her)
## RAUM:      Raum-ID aus docs/welten/<abschnitt>.yaml (z. B. savanne). Mehrere Räume: je Raum ein eigener Aufruf.
## AUFTRAG:   FIGUR:ANIMATION[:art=ART][:var=BLATT][:pos=x,y][:name=ORDNERNAME]
##   FIGUR      Sprecherkürzel (LOE, ZAP, MAX, PIX …) oder Skriptname der Figur (SitcomVater); MAX = Spielfigur.
##              Steht die Figur nicht im Raum, wird sie mit Spiel.figur_hier(Skriptname) hingestellt.
##   ANIMATION  Name aus game/daten/figuren/<figur>.json
##   ART        geste (Standard: einmal spielen, danach Ruhe) | gang (läuft 140 px hin und zurück mit dieser Animation)
##              | halten (3 s als Schleife) | stand (2 s nur stehen; ANIMATION wird nicht gespielt)
##   BLATT      anderes Blatt der Figur (z. B. var=max_kaesemann, var=gepard_liegt)
##   x,y        Raumkoordinaten, an die die Figur vorher gestellt wird (sonst bleibt sie, wo der Raum sie hat;
##              steht sie nicht im Raum, kommt sie 110 px links neben Max)
## Zusatz VOR den Aufträgen: max=x,y stellt Max an eine feste Stelle (sonst 90 px neben die Figur), ohnemax blendet Max aus.
## Ausgabe: AUSGABE/<figur oder blatt>__<animation>/b_0001.png … (640×360, alle 50 ms) und fps.txt; danach
##   python3 /home/user/werkzeug/gif_bauen.py AUSGABE/<figur>_<animation> ZIEL.gif --ausschnitt x y w h --skala 2 [--bogen ZIEL.png]
## Am Ende schreibt es je Auftrag eine Zeile „MASS …“ mit Raumposition, Skala und Bildhöhe der Figur.

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
const SCHRITT := 0.05
var aus := ""
var laeuft := false
var _ordner := ""
var _n := 0


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var args := OS.get_cmdline_user_args()
	if args.size() < 4:
		print("Aufruf: AUSGABE ABSCHNITT RAUM AUFTRAG …")
		quit(2)
		return
	aus = ProjectSettings.globalize_path(args[0].trim_suffix("/") + "/")
	DirAccess.make_dir_recursive_absolute(aus)
	var abschnitt := args[1]
	var raum := args[2]
	var S = root.get_node("Spiel")
	var C = root.get_node("C")
	S.testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 20.0)
	if abschnitt == "finale":
		S.finale_beginnen()
	elif abschnitt.begins_with("zs"):
		S.zwischenspiel_beginnen(int(abschnitt.substr(2)))
	elif abschnitt != "prolog":
		S.welt_beginnen(abschnitt)
	await _warte_bis(func(): return S.in_szene == 0 and _raum_id() != "", 40.0)
	S.in_szene = 0
	await _gehe(raum)
	if _raum_id() != raum:
		print("FEHLER Raum nicht erreicht: ", raum, " (bin in ", _raum_id(), ")")
		quit(1)
		return
	var max_fest := Vector2.INF
	var max_start: Vector2 = C.player.position
	var ohne_max := false
	for a in args.slice(3):
		if a.begins_with("max="):
			var t := a.get_slice("=", 1).split(",")
			max_fest = Vector2(float(t[0]), float(t[1]))
			continue
		if a == "ohnemax":
			ohne_max = true
			continue
		var teile := a.split(":")
		var wer := teile[0]
		var anim := teile[1] if teile.size() > 1 else "idle"
		var art := "geste"
		var variante := ""
		var pos := Vector2.INF
		var ausgabe_name := ""
		for t in teile.slice(2):
			if t.begins_with("art="):
				art = t.get_slice("=", 1)
			elif t.begins_with("var="):
				variante = t.get_slice("=", 1)
			elif t.begins_with("name="):
				ausgabe_name = t.get_slice("=", 1)
			elif t.begins_with("pos="):
				var t2 := t.get_slice("=", 1).split(",")
				pos = Vector2(float(t2[0]), float(t2[1]))
		if ausgabe_name == "":
			ausgabe_name = variante if variante != "" else wer.to_lower()
		var name := "%s__%s" % [ausgabe_name, anim]
		var f = C.player if wer.to_upper() == "MAX" else S.figur(wer)
		if f == null:
			print("FEHLT Figur ", name)
			continue
		var r = root.get_node("R").current
		if f != C.player and not r.has_character(f.script_name):
			S.figur_hier(f.script_name, true, pos if pos != Vector2.INF else C.player.position + Vector2(-110.0, 0.0))
			await _frames(10)
		elif pos != Vector2.INF:
			f.hinstellen(pos)
		f.visible = true
		f.modulate.a = 1.0
		f.grafik_laden(variante)
		if art != "stand" and not f.hat_animation(anim):
			print("FEHLT Animation ", name)
			f.grafik_laden("")
			continue
		C.player.visible = not ohne_max
		if f != C.player:
			var b: float = 640.0
			if r.get("breite") != null:
				b = maxf(float(r.get("breite")), 640.0)
			S.hinstellen(C.player, max_fest if max_fest != Vector2.INF else Vector2(clampf(f.position.x + 90.0, 60.0, b - 60.0), minf(f.position.y + 14.0, 350.0) if f.position.y > 230.0 else max_start.y))
		S.testmodus = false  # sonst überspringt geste() die Animation
		f._play_idle()
		await _frames(25)
		var bs: Vector2 = f.get_global_transform_with_canvas().origin
		for i in 90:  # Kamera zur Ruhe kommen lassen
			await _frames(3)
			var bs2: Vector2 = f.get_global_transform_with_canvas().origin
			if bs2.distance_to(bs) < 0.5:
				break
			bs = bs2
		_aufnehmen(name, 16.0)
		await create_timer(0.4).timeout
		match art:
			"gang":
				var start: Vector2 = f.position
				var tempo: float = f.gang_tempo_natuerlich(anim) if f.has_method("gang_tempo_natuerlich") else 70.0
				await f.laufen_zu(start + Vector2(-120.0, 0.0), tempo, anim)
				await f.laufen_zu(start, tempo, anim)
			"halten":
				f.geste_halten(anim, 2.5, false)
				await create_timer(2.6).timeout
			"stand":
				await create_timer(1.5).timeout
			_:
				await f.geste(anim)
		await create_timer(0.4).timeout
		laeuft = false
		await create_timer(0.15).timeout
		var hoehe := -1.0
		var breite := -1.0
		var spr = f.get_node_or_null("Sprite2D")
		if spr and spr.texture:
			hoehe = (spr.texture.get_height() / float(maxi(spr.vframes, 1))) * absf(f.scale.y * spr.scale.y)
			breite = (spr.texture.get_width() / float(maxi(spr.hframes, 1))) * absf(f.scale.x * spr.scale.x)
		print("MASS %s raum=%s pos=%d,%d schirm=%d,%d skala=%.2f zelle_im_bild=%.0fx%.0f bilder=%d max_schirm=%d,%d max_skala=%.2f" % [name, raum, f.position.x, f.position.y, bs.x, bs.y, f.scale.y, breite, hoehe, _n, C.player.get_global_transform_with_canvas().origin.x, C.player.get_global_transform_with_canvas().origin.y, C.player.scale.y])
		f.geste_ende()
		if variante != "":
			f.grafik_laden("")
		S.testmodus = true
	print("FERTIG ", aus)
	quit(0)


func _gehe(raum: String) -> void:
	var S = root.get_node("Spiel")
	for versuch in 3:
		if _raum_id() == raum:
			break
		root.get_node("R").goto_room(root.get_node("Bauplan").raum_script_name(raum))
		await _warte_bis(func(): return _raum_id() == raum and root.get_node("E").in_room, 20.0)
		await _warte_bis(func(): return S.in_szene == 0, 40.0)
	S.in_szene = 0
	await _frames(20)


func _frames(n: int) -> void:
	for i in n:
		await process_frame


func _aufnehmen(name: String, max_s: float) -> void:
	laeuft = true
	_n = 0
	_ordner = aus + name + "/"
	DirAccess.make_dir_recursive_absolute(_ordner)
	var f := FileAccess.open(_ordner + "fps.txt", FileAccess.WRITE)
	f.store_string(str(1.0 / SCHRITT))
	f.close()
	var ende := Time.get_ticks_msec() + int(max_s * 1000)
	while laeuft and Time.get_ticks_msec() < ende:
		await create_timer(SCHRITT).timeout
		var img := root.get_texture().get_image()
		img.convert(Image.FORMAT_RGBA8)
		img.resize(640, 360, Image.INTERPOLATE_NEAREST)
		_n += 1
		img.save_png(_ordner + "b_%04d.png" % _n)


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
