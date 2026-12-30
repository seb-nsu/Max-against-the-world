class_name CQW4Tasten
extends RefCounted
## Was eine Taste der Fernbedienung im Raum auslöst, solange Max den Satz dazu sagt (30.12.2026). Vorher
## beschrieb er nur, was passiert („Der Gepard friert mitten im Sprint ein“), und im Bild saß der Gepard da.
##   Pause       alles steht (CQRaum.einfrieren), Gerd friert im Lächeln ein, der Agent mit offenem Mund
##   Rückspulen  die Bewegungen laufen rückwärts, Amboss fliegt hoch und fällt wieder, das Rad dreht zurück
##   Stumm       Musik und Geräusche schweigen, wer gemeint ist, redet lautlos weiter
##   Suchlauf    Gerd macht einfach weiter Werbung
## Läuft neben dem Satz her, legt nichts im Spielstand ab und bleibt im Testmodus und beim Überspringen aus.

const FREI := ["Max", "Pixel"]  # die beiden stehen vor dem Fernseher, nicht darin
const BUSSE := ["Musik", "Geraeusche"]
const SPRINT_ZIEL := Vector2(96, -2)  # vom Platz des Geparden aus, bis kurz vor die Hyäne
const SPRUNG_BILD := 0  # gestreckt in der Luft
const AMBOSS_HOCH := 0.55
const SONNE := Color(1.0, 0.86, 0.55)

var _raum: CQRaum = null
var _aufraeumen: Array[Callable] = []
var _stille: Array[int] = []


func an(taste: String, objekt := "") -> void:
	_raum = R.current as CQRaum
	if _raum == null or CQFigur.gesten_aus():
		_raum = null
		return
	match taste:
		"taste_pause":
			await _pause()
		"taste_rueckspulen":
			_rueckwaerts()
		"taste_stumm":
			_stumm(objekt)
		"taste_sendersuchlauf":
			_geste("GerdGlueck", "eigenwerbung")


func aus() -> void:
	if _raum == null:
		return
	if is_instance_valid(_raum) and _raum == R.current:
		for schritt in _aufraeumen:
			await schritt.call()
	_ton_zurueck()
	_aufraeumen.clear()
	_raum = null


#region Pause ######################################################################################
func _pause() -> void:
	var g := _figur("Gepard")
	if g:
		await _sprint(g)
	var gerd := _figur("GerdGlueck")
	if gerd and gerd.hat_animation("laecheln_einfrieren"):
		gerd.geste_halten("laecheln_einfrieren", 60.0, false)
		await _warten(0.55)
		_aufraeumen.append(gerd.geste_ende)
	var agent := _figur("FbiAgent")
	if agent:
		_mund_auf(agent)
	_raum.einfrieren(true, FREI)
	if g and g.hat_animation("rennen"):
		(g.get_node("Sprite2D") as Sprite2D).frame = g.sheet_bild("rennen", SPRUNG_BILD)
	var ambiente := _raum.get_node_or_null("Ambiente")
	if ambiente:
		ambiente.set_process(false)
	_aufraeumen.append(
		func() -> void:
			_raum.einfrieren(false, FREI)
			if is_instance_valid(ambiente):
				ambiente.set_process(true)
	)
	if g:
		_aufraeumen.append(_sprint_zurueck.bind(g, g.get_meta("cq_platz", g.position)))


## Der Gepard springt auf und rennt los; mitten im gestreckten Sprung hält ihn die Pause an.
func _sprint(g: CQFigur) -> void:
	if not g.hat_animation("rennen"):
		return
	g.set_meta("cq_platz", g.position)
	g.laufen_zu(g.position + SPRINT_ZIEL, 330.0, "rennen")
	await _warten(0.2)
	if is_instance_valid(g._lauf_tween):
		g._lauf_tween.pause()


func _sprint_zurueck(g: CQFigur, platz: Vector2) -> void:
	if not is_instance_valid(g) or not g.is_inside_tree():
		return
	if is_instance_valid(g._lauf_tween):
		g._lauf_tween.kill()  # er wendet dort, wo er stand; weiter vorn sitzt die Hyäne
		g._lauf_tween = null
		g.sync_buffered_position()
	await g.laufen_zu(Vector2(-140, platz.y), 380.0, "rennen")
	await _warten(0.3)
	await g.laufen_zu(platz, 340.0, "rennen")
	g.schauen_zu(platz.x + 100.0)
	g.remove_meta("cq_platz")


## Bleibt mit offenem Mund stehen (Bild „offen“ aus den Mundstufen).
func _mund_auf(c: CQFigur) -> void:
	var stufen: Array = Klang.mund_figur(c.objekt_id()).get("stufen", [])
	if stufen.is_empty() or not c.hat_animation("talk"):
		return
	var ap := c.get_node("AnimationPlayer") as AnimationPlayer
	ap.play("talk")
	ap.pause()
	(c.get_node("Sprite2D") as Sprite2D).frame = int((stufen[0] as Array).back())
	_aufraeumen.append(_mund_zu.bind(c))


func _mund_zu(c) -> void:  # ohne Typ: die Figur kann schon weg sein
	if is_instance_valid(c) and not c.geste_laeuft:
		c._zur_ruhe()


#endregion


#region Rückspulen #################################################################################
func _rueckwaerts() -> void:
	var rid := _raum.raum_id()
	for c in _raum.get_characters():
		if c is CQFigur and not String(c.script_name) in FREI:
			_rueckwaerts_spielen(c as CQFigur)
	match rid:
		"savanne":
			_sonne()
		"kapitolis":
			_amboss()
		"gluecksrad":
			Spiel.regeln()._rad_drehen(_raum, -1.0)


func _rueckwaerts_spielen(c: CQFigur) -> void:
	var ap := c.get_node_or_null("AnimationPlayer") as AnimationPlayer
	if ap == null or c.is_moving:
		return
	var redet := String(c.script_name) in ["GerdGlueck", "Erzaehler"]
	var anim: String = "talk" if redet and c.hat_animation("talk") else ap.assigned_animation
	if anim.is_empty():
		return
	ap.play_backwards(anim)
	_aufraeumen.append(_mund_zu.bind(c))


## „Die Sonne geht kurz wieder auf“: warmes Licht zieht über die Savanne und sinkt wieder.
func _sonne() -> void:
	var ebene := CanvasLayer.new()
	ebene.layer = 1
	var licht := ColorRect.new()
	licht.set_anchors_preset(Control.PRESET_FULL_RECT)
	licht.mouse_filter = Control.MOUSE_FILTER_IGNORE
	licht.color = SONNE
	var mat := CanvasItemMaterial.new()
	mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	licht.material = mat
	licht.modulate.a = 0.0
	ebene.add_child(licht)
	_raum.add_child(ebene)
	var t := licht.create_tween()
	t.tween_property(licht, "modulate:a", 0.28, 1.1).set_trans(Tween.TRANS_SINE)
	t.tween_interval(1.2)
	t.tween_property(licht, "modulate:a", 0.0, 1.6).set_trans(Tween.TRANS_SINE)
	t.tween_callback(ebene.queue_free)


## Der Amboss fliegt aus seinem Krater in den Himmel und kommt mit dem zweiten Teil des Satzes wieder herunter.
func _amboss() -> void:
	var prop := _raum.get_prop("Amboss")
	if not is_instance_valid(prop) or not prop.visible:
		return
	var sp := Sprite2D.new()
	sp.texture = preload("res://grafik/props/amboss_faellt.png")
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = 60
	sp.position = Spiel.regeln()._amboss_ort(prop)
	_raum.add_child(sp)
	prop.visible = false
	var hoch := sp.create_tween()
	hoch.tween_interval(0.5)
	hoch.tween_property(sp, "position:y", -60.0, AMBOSS_HOCH).set_ease(Tween.EASE_IN).set_trans(
		Tween.TRANS_QUAD
	)
	var ort: Vector2 = sp.position
	var faellt := func(zeile: String) -> void:
		if not zeile.ends_with("_2") or not is_instance_valid(sp):
			return
		var t := sp.create_tween()
		t.tween_interval(0.5)
		t.tween_property(sp, "position:y", ort.y, 0.38).set_ease(Tween.EASE_IN).set_trans(
			Tween.TRANS_QUAD
		)
		t.tween_callback(
			func() -> void:
				if is_instance_valid(prop):
					prop.visible = true
				CQEffekte.wackeln(1.8, 0.35)
				var pix := _figur("Pixel")
				if pix:
					pix.geste("benommen", false)
				sp.queue_free()
		)
	Spiel.zeile_gesagt.connect(faellt)
	_aufraeumen.append(
		func() -> void:
			if Spiel.zeile_gesagt.is_connected(faellt):
				Spiel.zeile_gesagt.disconnect(faellt)
			if is_instance_valid(prop):
				prop.visible = true
			if is_instance_valid(sp):
				sp.queue_free()
	)


#endregion


#region Stumm ######################################################################################
func _stumm(objekt: String) -> void:
	for bus in BUSSE:
		var nr := AudioServer.get_bus_index(bus)
		if nr >= 0 and not AudioServer.is_bus_mute(nr):  # in den Optionen auf null: bleibt danach stumm
			AudioServer.set_bus_mute(nr, true)
			_stille.append(nr)
	_raum.tree_exiting.connect(_ton_zurueck, CONNECT_ONE_SHOT)  # Raum weg (Laden): Ton trotzdem wieder an
	match _raum.raum_id():
		"savanne":
			_geste("Loewe", "bruellen_auf")
		"sitcom_kueche":
			for n in ["SitcomVater", "SitcomMutter", "SitcomSohn"]:
				_lautlos_reden(n)
	if objekt == "gerd_glueck":
		_lautlos_reden("GerdGlueck")
	elif objekt == "fbi_agent":
		_lautlos_reden("FbiAgent")


func _lautlos_reden(sn: String) -> void:
	var c := _figur(sn)
	if c == null:
		return
	c._satz_nr += 1
	c.redet_ohne_text = true
	c._mund_schluessel = ""  # nicht Max' Stimme nachsprechen
	c._play_talk()
	_aufraeumen.append(_stumm_ende.bind(c))


func _stumm_ende(c) -> void:
	if is_instance_valid(c):
		c.mund_ohne_text_ende()


func _ton_zurueck() -> void:
	for nr in _stille:
		AudioServer.set_bus_mute(nr, false)
	_stille.clear()


#endregion


func _geste(sn: String, anim: String) -> void:
	var c := _figur(sn)
	if c and c.hat_animation(anim):
		c.geste(anim, false)


func _figur(sn: String) -> CQFigur:
	var c := C.get_character(sn) as CQFigur
	return c if is_instance_valid(c) and c.is_inside_tree() and c.visible else null


func _warten(sekunden: float) -> void:
	await Spiel.get_tree().create_timer(sekunden).timeout
