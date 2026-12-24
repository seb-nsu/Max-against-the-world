extends SceneTree
## Headless-Test der drei Schalter aus den Optionen (05-spielsysteme.md, Optionen): Untertitel,
## Bildschirmwackeln aus und Farbenblind-Hilfe. Dazu die Symbolschrift, die Haken, Kreuz, Note,
## Formen und Tauschpfeil an beide Schriften hängt. Ein Teil läuft ohne Testmodus mit echten
## Sprechblasen, damit auch geprüft ist, was der Spieler sieht.
##
## Aufruf: godot --headless --path game -s res://tests/schalter.gd

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"
const EFFEKTE := "res://skripte/effekte.gd"
const EINSATZ := "res://skripte/klang_einsatz.gd"
const PLATZHALTER := "res://skripte/platzhalter_klang.gd"
const ZEILE := "P0_WOHN_MAX_0010"
## Eine Zeile, zu der es nie eine Aufnahme gibt.
const OHNE_AUFNAHME := "TEST_OHNE_MAX_0010"
const LIED := "W1_WALD_WAL_0490"

var fehler: Array[String] = []
var _pruefungen := 0


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	var ordner := "user://test_schalter/%d/" % OS.get_process_id()
	DirAccess.make_dir_recursive_absolute(ordner)
	CQSaveLoad.ordner = ordner + "saves/"
	var einst = root.get_node("Einstellungen")
	einst.datei = ordner + "settings.cfg"
	einst.laden()
	_spiel().testmodus = true
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return root.get_node("E").in_room, 15.0)
	# Die Einstiegsszene des Prologs spricht noch: erst danach gehört die Sprechblase dem Test
	await _warte_bis(
		func(): return not root.get_node("E").playing_queue and _spiel().in_szene == 0, 20.0
	)
	await _durchlauf(einst)
	print("")
	print("Prüfungen: %d, Fehler: %d" % [_pruefungen, fehler.size()])
	for f in fehler:
		print("  FEHLER: ", f)
	if is_instance_valid(current_scene):
		current_scene.queue_free()
	for i in 3:
		await process_frame
	quit(0 if fehler.is_empty() else 1)


func _durchlauf(einst) -> void:
	var S = _spiel()
	var K = root.get_node("Klang")
	var E = root.get_node("E")
	var F = load(EFFEKTE)
	var L = load(EINSATZ)

	print("Schriften")
	var symbole: Font = load(F.SYMBOLSCHRIFT)
	var fehlt := []
	for z in F.SYMBOL_ZEICHEN:
		if not symbole.has_char(z.unicode_at(0)):
			fehlt.append(z)
	_pruefe(fehlt.is_empty(), "Symbolschrift hat alle acht Zeichen %s" % [fehlt])
	var angehaengt := true
	for pfad in F.SCHRIFTEN:
		var schrift: FontFile = load(pfad)
		angehaengt = angehaengt and symbole in schrift.fallbacks
	_pruefe(angehaengt, "Symbolschrift hängt an Nunito und Pixelify Sans")
	var thema: Theme = load(F.THEMA)
	_pruefe(
		thema.get_font("italics_font", "RichTextLabel") is FontVariation,
		"Thema hat eine kursive Schrift für Liedzeilen"
	)

	print("Untertitel")
	var probe: AudioStreamWAV = load(PLATZHALTER).klang("ui_klick")
	_pruefe(
		einst.wert("untertitel") and S.blase_zeigen(ZEILE, ZEILE),
		"Standard: Untertitel an, Text erscheint"
	)
	einst.setze("untertitel", false)
	_pruefe(
		S.blase_zeigen(OHNE_AUFNAHME, OHNE_AUFNAHME),
		"Untertitel aus, Zeile ohne Aufnahme: Text bleibt"
	)
	K.probe_stimmen[ZEILE] = probe
	K.probe_stimmen[LIED] = probe
	_pruefe(
		K.hat_stimme(ZEILE) and not S.blase_zeigen(ZEILE, ZEILE),
		"Untertitel aus, Zeile mit Aufnahme: kein Text"
	)
	_pruefe(S.blase_zeigen(LIED, LIED), "Untertitel aus, gesungene Zeile mit Aufnahme: Text bleibt")
	var lied: String = S.blasen_text(LIED, LIED)
	_pruefe(lied == "[i]♪ %s[/i]" % tr(LIED), "Liedzeile: kursiv mit einer Note davor")
	_pruefe(S.blasen_text(ZEILE, ZEILE) == ZEILE, "Gesprochene Zeile: unverändert")
	var ohne := []
	for z in L.LIED:
		if tr(z) == z:
			ohne.append(z)
	_pruefe(
		ohne.is_empty() and L.LIED.size() == 8,
		"Die acht gesungenen Zeilen stehen im Skript %s" % [ohne]
	)
	# Echte Sprechblasen: ohne Text nur die Aufnahme, mit Untertiteln der Text
	S.testmodus = false
	E.settings.auto_continue_text = false
	S.ohne_text.clear()
	var blase := _blase()
	var gezeigt := [false]
	var redet := [false]
	var max_figur = S.figur("MAX")
	var merker := func():
		gezeigt[0] = gezeigt[0] or blase.modulate.a > 0.0
		redet[0] = (
			redet[0]
			or (
				is_instance_valid(max_figur)
				and max_figur.redet_ohne_text
				and max_figur.current_animation == max_figur.talk_animation
			)
		)
	process_frame.connect(merker)
	await S.sagen("MAX", ZEILE)
	process_frame.disconnect(merker)
	_pruefe(
		S.ohne_text == [ZEILE] and not gezeigt[0],
		"Untertitel aus: Die Zeile läuft ohne Sprechblase"
	)
	_pruefe(redet[0], "Untertitel aus: Max bewegt trotzdem den Mund (R5-EXT-02)")
	_pruefe(
		is_instance_valid(max_figur) and not max_figur.redet_ohne_text,
		"Danach steht Max wieder still"
	)
	_pruefe(not K._stimme.playing, "Danach ist die Aufnahme zu Ende")
	einst.setze("untertitel", true)
	var text: String = await _echte_blase(S, "MAX", ZEILE)
	_pruefe(
		text == tr(ZEILE) and S.ohne_text == [ZEILE],
		"Untertitel an: Der Text steht in der Sprechblase"
	)
	# R5-EXT-01: Der Mund läuft so lange wie die Aufnahme, nicht so lange wie die geschätzte Redezeit
	var lang := AudioStreamWAV.new()
	lang.mix_rate = 22050
	lang.format = AudioStreamWAV.FORMAT_16_BITS
	var sekunden: float = maxf(1.0, max_figur.redezeit(tr(ZEILE)) - 2.0)  # kürzer als geschätzt
	var stille := PackedByteArray()
	stille.resize(int(lang.mix_rate * sekunden) * 2)
	lang.data = stille
	K.probe_stimmen[ZEILE] = lang
	var dauer: float = await _mund_dauer(S, max_figur, "MAX", ZEILE)
	_pruefe(
		absf(dauer - sekunden) < 0.25,
		(
			"Mund läuft so lange wie die Aufnahme (%.2f s, Aufnahme %.2f s) (R5-EXT-01)"
			% [dauer, sekunden]
		)
	)
	K.probe_stimmen[ZEILE] = probe

	print("Farbenblind-Hilfe")
	_pruefe(
		(
			F.mit_sprecher("Opa", "Hallo.") == "Hallo."
			and F.farbsymbol("rot") == ""
			and F.mit_farbsymbol("rot", "UI_W3_BUCHSE_ROT") == "UI_W3_BUCHSE_ROT"
		),
		"Hilfe aus: kein Name, kein Zeichen"
	)
	einst.setze("sprechername", true)
	_pruefe(
		F.mit_sprecher("Opa", "Hallo.") == "Opa: Hallo." and F.farbsymbol("rot") == "",
		"Sprechername allein: Name vor der Blase, keine Farbzeichen (Prüffund 1418)"
	)
	einst.setze("sprechername", false)
	einst.setze("farbenblind", true)
	_pruefe(F.mit_sprecher("Opa", "Hallo.") == "Opa: Hallo.", "Hilfe an: Name vor der Sprechblase")
	_pruefe(
		(
			F.farbsymbol("rot") == tr("UI_FARBZEICHEN_ROT")
			and F.farbsymbol("gruen") == tr("UI_FARBZEICHEN_GRUEN")
			and F.farbsymbol("gelb") == tr("UI_FARBZEICHEN_GELB")
			and F.farbsymbol("gelb") != "■"
		),
		"Hilfe an: Kennbuchstabe je Farbe, keine Kabelform (Prüffund 391)"
	)
	_pruefe(
		(
			F.mit_farbsymbol("gelb", "UI_W3_BUCHSE_GELB")
			== tr("UI_FARBZEICHEN_GELB") + " " + tr("UI_W3_BUCHSE_GELB")
		),
		"Hilfe an: Buchse mit Zeichen davor"
	)
	E.history.clear()
	text = await _echte_blase(S, "MAX", ZEILE)
	_pruefe(
		text == "%s: %s" % [tr("UI_OBJ_MAX"), tr(ZEILE)],
		"Hilfe an: „Max: …“ steht in der Sprechblase"
	)
	_pruefe(
		not E.history.is_empty() and str(E.history[0].text) == tr(ZEILE),
		"Der Verlauf bekommt den Text ohne doppelten Namen"
	)
	text = await _echte_blase(S, "OPA", "P0_WOHN_OPA_0030")
	_pruefe(
		text.begins_with(tr("UI_OBJ_OPA") + ": "),
		"Hilfe an: auch die Stimme von oben trägt ihren Namen"
	)
	einst.setze("farbenblind", false)
	text = await _echte_blase(S, "MAX", ZEILE)
	_pruefe(text == tr(ZEILE), "Hilfe aus: Sprechblase ohne Namen")

	print("Hintergrund der Sprechblasen")
	var bl := _blase()
	await _echte_blase(S, "MAX", ZEILE)
	_pruefe(
		not bl.rich_text_label.has_theme_stylebox_override("normal"),
		"Hintergrund 0: kein Kasten hinter der Blase"
	)
	var groesse_ohne: Vector2 = bl.rich_text_label.size
	einst.setze("blasen_hintergrund", 60)
	await _echte_blase(S, "MAX", ZEILE)
	var kasten = bl.rich_text_label.get_theme_stylebox("normal")
	_pruefe(
		(
			bl.rich_text_label.has_theme_stylebox_override("normal")
			and kasten is StyleBoxFlat
			and is_equal_approx(kasten.bg_color.a, 0.6)
		),
		"Hintergrund 60: dunkler Kasten mit 60 % Deckkraft"
	)
	_pruefe(
		bl.rich_text_label.size == groesse_ohne,
		"Hintergrund ändert Größe und Umbruch der Blase nicht"
	)
	einst.setze("blasen_hintergrund", 0)
	await _echte_blase(S, "MAX", ZEILE)
	_pruefe(
		not bl.rich_text_label.has_theme_stylebox_override("normal"),
		"Hintergrund zurück auf 0: Kasten wieder weg"
	)
	S.testmodus = true
	K.probe_stimmen.clear()

	print("Gang und Ruhe (AP-03)")
	var mf = S.figur("MAX")
	var skala := absf(mf.scale.x)
	var natur: float = mf.gang_tempo_natuerlich("walk")
	_pruefe(
		absf(natur / skala - mf.walk_speed) < 8.0,
		(
			"Max: Schrittweite passt zu walk_speed %.0f px/s bei Größe 1 (%.0f)"
			% [mf.walk_speed, natur / skala]
		)
	)
	_pruefe(
		(
			is_equal_approx(mf._bein_faktor("walk", natur), 1.0)
			and is_equal_approx(mf._bein_faktor("walk", natur * 0.2), mf.BEINE_MIN)
			and is_equal_approx(mf._bein_faktor("walk", natur * 1.3), 1.3)
		),
		"Beine laufen im Takt des Wegs, begrenzt"
	)
	mf.play_animation("talk")
	mf._play_idle()
	var ap: AnimationPlayer = mf.get_node("AnimationPlayer")
	var soll: float = (
		ap.get_animation(ap.current_animation).length
		* float(absi(hash(mf.objekt_id())) % 1000)
		/ 1000.0
	)
	_pruefe(
		absf(ap.current_animation_position - soll) < 0.02,
		"Ruhe beginnt an der Stelle aus dem Namen (%.2f s)" % soll
	)
	var p_mitte: Vector2 = mf.flugpunkt(Vector2(0, 300), Vector2(200, 280), 200.0, 0.5)
	var hoechster := 1000.0
	for i in 101:
		hoechster = minf(
			hoechster, mf.flugpunkt(Vector2(0, 300), Vector2(200, 280), 200.0, i / 100.0).y
		)
	var ende: Vector2 = mf.flugpunkt(Vector2(0, 300), Vector2(200, 280), 200.0, 1.0)
	_pruefe(
		(
			absf(hoechster - 200.0) < 0.1
			and is_equal_approx(p_mitte.x, 100.0)
			and is_equal_approx(ende.y, 280.0)
		),
		"Flugbahn: Scheitel genau auf der angegebenen Höhe, auch bei ungleich hohen Stellen"
	)

	print("Figuren-Position (AP-04)")
	var opa = root.get_node("C").get_character("Opa")
	S.figur_hier("Opa", true, Vector2(200, 300))
	var opa_ap: AnimationPlayer = opa.get_node("AnimationPlayer")
	opa.redet_ohne_text = true
	opa_ap.play("panik_ein")
	opa_ap.advance(5.0)
	opa._play_idle()
	_pruefe(
		opa_ap.current_animation == "panik", "Nach der Einleitung läuft die Redebewegung weiter"
	)
	opa.redet_ohne_text = false
	opa._play_idle()
	# wie nach einem echten laufen_zu aus dem Bild: Position und Puffer draußen
	opa.position = Vector2(900, 300)
	opa.sync_buffered_position()
	_pruefe(S.figuren_ausserhalb().size() == 1, "Prüfung meldet eine Figur außerhalb des Raums")
	S.figur_hier("Opa", false)
	S.figur_hier("Opa", true, Vector2(300, 300))
	opa.update_position()  # das macht Popochiu bei jedem Bildwechsel
	_pruefe(
		opa.position == Vector2(300, 300),
		"Nach Heraus- und Hereinnehmen bleibt die Figur am neuen Platz (%s)" % [opa.position]
	)
	opa.position = Vector2(900, 300)
	opa.sync_buffered_position()
	opa.hinstellen(Vector2(250, 300))
	opa.update_position()
	_pruefe(
		opa.position == Vector2(250, 300),
		"hinstellen hält auch nach dem nächsten Bild (%s)" % [opa.position]
	)
	S.figur_hier("Opa", true, Vector2(220, 300))
	opa.update_position()
	_pruefe(
		opa.position == Vector2(220, 300) and S.figuren_ausserhalb().is_empty(),
		"figur_hier mit Platz versetzt auch eine Figur, die schon da ist"
	)
	S.figur_hier("Opa", false)

	print("Bildschirmwackeln")
	var fremd := []
	for z in F.WACKELN:
		if tr(z) == z:
			fremd.append(z)
	_pruefe(fremd.is_empty(), "Jede Zeile der Wackel-Tabelle steht im Skript %s" % [fremd])
	F.gewackelt.clear()
	await S.sagen("NAR", "W4_KAPI_NAR_0050")
	_pruefe(
		F.gewackelt == ["W4_KAPI_NAR_0050"] and E.camera.is_shaking,
		"Der Amboss fällt: Das Bild wackelt"
	)
	await S.sagen("MAX", ZEILE)
	_pruefe(F.gewackelt.size() == 1, "Eine Zeile ohne Eintrag wackelt nicht")
	await _warte_bis(func(): return not E.camera.is_shaking, 3.0)
	einst.setze("wackeln_aus", true)
	await S.sagen("NAR", "W4_KAPI_NAR_0050")
	_pruefe(
		F.gewackelt.size() == 1 and not E.camera.is_shaking,
		"Bildschirmwackeln aus: Das Bild bleibt ruhig"
	)
	var ebene := CanvasLayer.new()
	root.add_child(ebene)
	_pruefe(not F.wackeln_ebene(ebene), "Bildschirmwackeln aus: auch die Minispiele bleiben ruhig")
	einst.setze("wackeln_aus", false)
	_pruefe(F.wackeln_ebene(ebene), "Bildschirmwackeln an: Die Ebene der Minispiele wackelt")
	ebene.queue_free()


## Sagt die Zeile mit echter Sprechblase, liefert ihren Text ohne Auszeichnung und klickt sie weg.
func _echte_blase(S, kuerzel: String, zeile: String) -> String:
	var blase := _blase()
	var fertig := [false]
	var lauf := func():
		await S.sagen(kuerzel, zeile)
		fertig[0] = true
	lauf.call()
	await _warte_bis(
		func(): return blase.modulate.a > 0.0 and blase.rich_text_label.get_parsed_text() != "", 5.0
	)
	var text: String = blase.rich_text_label.get_parsed_text()
	blase.stop()  # Text ganz zeigen, dann wie ein Klick weiter
	await create_timer(0.3).timeout  # Popochiu blendet das Weiter-Zeichen erst nach 0,2 s ein
	blase.disappear()
	await _warte_bis(func(): return fertig[0], 5.0)
	_pruefe(fertig[0], "Sprechblase „%s“ lässt sich wegklicken" % zeile)
	return text


## Wie lange bewegt die Figur bei einer echten Sprechblase den Mund? Danach wie ein Klick weiter.
func _mund_dauer(S, figur, kuerzel: String, zeile: String) -> float:
	var blase := _blase()
	var fertig := [false]
	var lauf := func():
		await S.sagen(kuerzel, zeile)
		fertig[0] = true
	lauf.call()
	await _warte_bis(func(): return figur.current_animation == figur.talk_animation, 5.0)
	var start := Time.get_ticks_msec()
	await _warte_bis(func(): return figur.current_animation != figur.talk_animation, 10.0)
	var dauer := (Time.get_ticks_msec() - start) / 1000.0
	blase.stop()
	await create_timer(0.3).timeout
	blase.disappear()
	await _warte_bis(func(): return fertig[0], 5.0)
	return dauer


## Popochius Sprechblase über der Figur
func _blase() -> Control:
	return root.get_node("G").gui.find_child("DialogOverhead", true, false)


func _pruefe(bedingung: bool, text: String) -> void:
	_pruefungen += 1
	if bedingung:
		print("ok      ", text)
	else:
		fehler.append(text)
		print("FEHLER  ", text)


func _warte_bis(bed: Callable, max_s: float) -> bool:
	var start := Time.get_ticks_msec()
	while not bed.call():
		if Time.get_ticks_msec() - start > max_s * 1000.0:
			return false
		await process_frame
	return true


func _spiel():
	return root.get_node("Spiel")
