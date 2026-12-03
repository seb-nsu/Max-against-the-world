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
	fertig.position = Vector2(120, 236)
	fertig.size = Vector2(110, 22)
	var ab := STIL.knopf(tr("UI_MENUE_ZURUECK"), 9)
	ab.pressed.connect(zug_melden.bind(["ab"]))
	_fenster.add_child(ab)
	ab_knopf = ab
	ab.position = Vector2(250, 236)
	ab.size = Vector2(110, 22)
	var hilfe := STIL.label(tr("UI_MS_BALKEN_HILFE"), 8, STIL.GRAU)
	hilfe.position = Vector2(12, 266)
	hilfe.size = Vector2(456, 20)
	hilfe.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_fenster.add_child(hilfe)
	_auffrischen()
	blase("Pixel", FENSTER.position + Vector2(240, 30))
	if not knoepfe.is_empty():
		knoepfe[0].grab_focus.call_deferred()


## Bis „Fertig“ oder „Doch nicht“: "fertig" (sortiert), "falsch" (Fertig, aber noch nicht
## sortiert) oder "ab". Im Testmodus kommt der Ausgang aus Spiel.vorgabe_auswahl (0 = sortieren,
## sonst „falsch“), wie früher die Auswahl aus drei Reihenfolgen.
func runde() -> String:
	if automatik():
		var w := int(Spiel.vorgabe_auswahl.pop_front()) if not Spiel.vorgabe_auswahl.is_empty() else 0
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
				return "fertig" if balken.fertig() else "falsch"
			"tausch":
				balken.tauschen(int(z[1]), int(z[2]))
				Klang.geraeusch("ui_klick")
				_auffrischen()
	return "ab"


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
	if not (event is InputEventMouseButton and not event.pressed and event.button_index == MOUSE_BUTTON_LEFT):
		return
	var von := _gezogen
	_gezogen = -1
	if von < 0 or not wartet:
		return
	for j in knoepfe.size():
		if j != von and knoepfe[j].get_global_rect().has_point(knoepfe[j].get_global_mouse_position()):
			_gewaehlt = -1
			zug_melden(["tausch", von, j])
			get_viewport().set_input_as_handled()
			return


func _auffrischen() -> void:
	for i in knoepfe.size():
		var g := balken.grau(i)
		var farbe := Color(g, g, g)
		var rand := STIL.GELB if i == _gewaehlt else STIL.RAND
		knoepfe[i].add_theme_stylebox_override("normal", STIL.flaeche(farbe, rand, 2))
		knoepfe[i].add_theme_stylebox_override("hover", STIL.flaeche(farbe, STIL.GELB, 2))
		knoepfe[i].add_theme_stylebox_override("focus", STIL.flaeche(farbe, STIL.GELB, 2))
		knoepfe[i].add_theme_stylebox_override("pressed", STIL.flaeche(farbe, STIL.ORANGE, 2))
