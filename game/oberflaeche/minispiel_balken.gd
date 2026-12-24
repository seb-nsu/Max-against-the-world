extends CQMinispiel
## Spielfläche der Testbild-Balken (raetsel/welt-4.md, Rätsel 1; Regeln in
## skripte/minispiele/testbild_balken.gd). Pixels Sicht: sieben Balken in Graustufen. Einen
## Balken auf einen anderen ziehen oder nacheinander anklicken tauscht beide. „Fertig“ lässt
## Pixel prüfen, „Doch nicht“ bricht ab. Bedienung mit Maus, Tastatur oder Controller (die
## Balken sind Knöpfe, Auswahl mit Enter oder A).

const FENSTER := Rect2(80, 30, 480, 300)
const BALKEN_POS := Vector2(30, 40)
const BALKEN_GROESSE := Vector2(54, 180)
const ABSTAND := 6.0

var balken: CQTestbildBalken
var _fenster: Panel
var knoepfe: Array[Button] = []
var _gewaehlt := -1
var _gezogen := -1
var fertig_knopf: Button
var ab_knopf: Button


func zeigen(b: CQTestbildBalken) -> void:
	balken = b
	_fenster = STIL.panel(FENSTER.position, FENSTER.size)
	add_child(_fenster)
	var titel := STIL.label(tr("UI_MS_BALKEN_TITEL"), 9, STIL.GELB)
	titel.position = Vector2(8, 1)
	_fenster.add_child(titel)
	for i in balken.anzahl():
		var k := Button.new()
		k.focus_mode = Control.FOCUS_ALL
		k.position = BALKEN_POS + Vector2(i * (BALKEN_GROESSE.x + ABSTAND), 0)
		k.size = BALKEN_GROESSE
		k.pressed.connect(_geklickt.bind(i))
		k.button_down.connect(func(): _gezogen = i)
		_fenster.add_child(k)
		knoepfe.append(k)
	var fertig := STIL.knopf(tr("UI_MS_BALKEN_FERTIG"), 9)
	fertig.pressed.connect(zug_melden.bind(["fertig"]))
	_fenster.add_child(fertig)
	fertig_knopf = fertig
	fertig.position = Vector2(120, 230)
	fertig.size = Vector2(110, 22)
	var ab := STIL.knopf(tr("UI_MENUE_ZURUECK"), 9)
	ab.pressed.connect(zug_melden.bind(["ab"]))
	_fenster.add_child(ab)
	ab_knopf = ab
	ab.position = Vector2(250, 230)
	ab.size = Vector2(110, 22)
	var hilfe := STIL.label(tr("UI_MS_BALKEN_HILFE"), 8, STIL.GRAU)
	# Umbrechen: Der deutsche Satz lief rechts aus dem Fenster (Review 23.12., R6-W4-124)
	hilfe.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	hilfe.position = Vector2(12, 258)
	hilfe.size = Vector2(456, 34)
	hilfe.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_fenster.add_child(hilfe)
	_auffrischen()
	blase("Pixel", FENSTER.position + Vector2(240, 30))
	if not knoepfe.is_empty():
		knoepfe[0].grab_focus.call_deferred()


## Bis „Fertig“ oder „Doch nicht“: "fertig" (sortiert), "falsch" (Fertig, aber noch nicht
## sortiert; die Anordnung bleibt, runde() läuft beim nächsten Aufruf weiter) oder "ab". Im
## Testmodus kommt der Ausgang aus Spiel.vorgabe_auswahl (0 = sortieren, sonst „falsch“),
## wie früher die Auswahl aus drei Reihenfolgen.
func runde() -> String:
	if automatik():
		var w := (
			int(Spiel.vorgabe_auswahl.pop_front()) if not Spiel.vorgabe_auswahl.is_empty() else 0
		)
		Telemetrie.auswahl("UI_W4_BALKEN_HELL_DUNKEL" if w == 0 else "UI_W4_BALKEN_BUNT", w)
		if w == 0:
			balken.loesen()
		return "fertig" if balken.fertig() else "falsch"
	while true:
		var z := await zug()
		match z[0]:
			"ab":
				return "ab"
			"fertig":
				if balken.fertig():
					await _glitzern()
					return "fertig"
				return "falsch"
			"tausch":
				balken.tauschen(int(z[1]), int(z[2]))
				Klang.geraeusch("ui_klick")
				_auffrischen()
				_einrasten(int(z[1]))
				_einrasten(int(z[2]))
	return "ab"


## W4-B49: ein getauschter Balken rutscht mit kleinem Federn an seinen Platz.
func _einrasten(i: int) -> void:
	var k := knoepfe[i]
	var ziel := BALKEN_POS + Vector2(i * (BALKEN_GROESSE.x + ABSTAND), 0)
	k.position = ziel + Vector2(0, -10)
	var t := k.create_tween()
	t.tween_property(k, "position", ziel, 0.3).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


## Alle Balken richtig: Funken laufen von links nach rechts an den Kanten entlang.
func _glitzern() -> void:
	for i in knoepfe.size():
		var k := knoepfe[i]
		for j in 4:
			var f := ColorRect.new()
			f.color = Color(1, 1, 0.8)
			f.size = Vector2(2, 2)
			f.mouse_filter = Control.MOUSE_FILTER_IGNORE
			f.position = (
				k.position
				+ Vector2([0.0, BALKEN_GROESSE.x - 2.0][j % 2], randf_range(0, BALKEN_GROESSE.y))
			)
			_fenster.add_child(f)
			var t := f.create_tween()
			t.tween_property(f, "scale", Vector2(2, 2), 0.15)
			t.parallel().tween_property(f, "modulate:a", 0.0, 0.35)
			t.tween_callback(f.queue_free)
		await get_tree().create_timer(0.06).timeout
	await get_tree().create_timer(0.3).timeout


func _geklickt(i: int) -> void:
	if not wartet:
		return
	if _gewaehlt < 0:
		_gewaehlt = i
		_auffrischen()
		return
	var a := _gewaehlt
	_gewaehlt = -1
	if a == i:
		_auffrischen()
		return
	zug_melden(["tausch", a, i])


## Ziehen: Maus über einem anderen Balken loslassen tauscht beide.
func _input(event: InputEvent) -> void:
	if not (
		event is InputEventMouseButton
		and not event.pressed
		and event.button_index == MOUSE_BUTTON_LEFT
	):
		return
	var von := _gezogen
	_gezogen = -1
	if von < 0 or not wartet:
		return
	for j in knoepfe.size():
		if (
			j != von
			and knoepfe[j].get_global_rect().has_point(knoepfe[j].get_global_mouse_position())
		):
			_gewaehlt = -1
			zug_melden(["tausch", von, j])
			get_viewport().set_input_as_handled()
			return


func _auffrischen() -> void:
	# Prüffund 393: Mit der Farbenblind-Hilfe steht auf jedem Balken seine Helligkeitsstufe (1 = hellster)
	var stufen := []
	for i in knoepfe.size():
		stufen.append(balken.grau(i))
	stufen.sort()
	stufen.reverse()
	var ziffern: bool = Einstellungen.wert("farbenblind")
	for i in knoepfe.size():
		var g := balken.grau(i)
		knoepfe[i].text = str(stufen.find(g) + 1) if ziffern else ""
		var schrift := Color.BLACK if g > 0.5 else Color.WHITE
		for f in ["font_color", "font_hover_color", "font_focus_color", "font_pressed_color"]:
			knoepfe[i].add_theme_color_override(f, schrift)
		var farbe := Color(g, g, g)
		var rand := STIL.GELB if i == _gewaehlt else STIL.RAND
		knoepfe[i].add_theme_stylebox_override("normal", STIL.flaeche(farbe, rand, 2))
		knoepfe[i].add_theme_stylebox_override("hover", STIL.flaeche(farbe, STIL.GELB, 2))
		knoepfe[i].add_theme_stylebox_override("focus", STIL.flaeche(farbe, STIL.GELB, 2))
		knoepfe[i].add_theme_stylebox_override("pressed", STIL.flaeche(farbe, STIL.ORANGE, 2))
