extends "simple_click_bar.gd"
## Inventarleiste oben (05-spielsysteme.md, Bildschirmaufbau): 48 Pixel hoch, links Platz für die
## Porträts von Max und Pixel, rechts für die Hilfe-Pfote (beide aus oberflaeche/hud.gd). Klappt
## ein, sobald die Maus den oberen Rand verlässt, und bleibt in Gesprächen und Szenen zu.

const HOEHE := 48.0
const LINKS := 108.0  # zwei Porträts zu 48 ab x 4 und 56 (hud.gd) plus Abstand
const RECHTS := 56.0  # Hilfe-Pfote ab x 588
const DUNKEL := Color("181425")
const RAND := Color("262b44")
const PFEIL := 20.0  # Breite der Blätterpfeile
const ABSTAND := 3  # zwischen den Gegenständen

## Blättern (R5-W2-17): Passen nicht alle Gegenstände zwischen Porträts und Pfote, zeigt die Leiste
## einen Ausschnitt mit Pfeilen links und rechts; Mausrad über der Leiste blättert auch. Das
## Pixel-Feld bleibt immer links stehen, ein neuer Gegenstand holt den Ausschnitt ans Ende.
var _start := 0
var _namen_vorher: Array = []
var _links: Button
var _rechts: Button


func _ready() -> void:
	var stil := StyleBoxFlat.new()
	stil.bg_color = DUNKEL
	stil.border_color = RAND
	stil.border_width_bottom = 1
	stil.content_margin_left = LINKS
	stil.content_margin_right = RECHTS
	stil.content_margin_top = 6
	stil.content_margin_bottom = 6
	panel_container.add_theme_stylebox_override(&"panel", stil)
	panel_container.self_modulate = Color.WHITE
	panel_container.offset_bottom = HOEHE
	box.add_theme_constant_override(&"separation", ABSTAND)
	_links = _pfeil(true)
	_rechts = _pfeil(false)
	var reihe := box.get_parent()
	reihe.add_child(_links)
	reihe.move_child(_links, 0)
	reihe.add_child(_rechts)
	reihe.move_child(_rechts, box.get_index() + 1)
	hidden_y = -HOEHE
	hide_when_gui_is_blocked = true
	super()


func _pfeil(links: bool) -> Button:
	var b := Button.new()
	b.custom_minimum_size = Vector2(PFEIL, HOEHE - 12.0)
	b.focus_mode = Control.FOCUS_NONE
	b.flat = true
	b.visible = false
	b.pressed.connect(func(): blaettern(-1 if links else 1))
	b.draw.connect(
		func():
			var m := b.size / 2.0
			var d := -1.0 if links else 1.0
			# Hell auf hellerem Grund: Der graue Pfeil auf Dunkelblau fiel nicht auf, Gegenstände
			# galten als verloren (Review 23.12., R6-W4-128)
			var farbe := Color("ffffff") if not b.disabled else Color("5a6988")
			if b.is_hovered() and not b.disabled:
				farbe = Color("fee761")
			if not b.disabled:
				b.draw_rect(Rect2(Vector2(1, 2), b.size - Vector2(2, 4)), Color("3a4466"))
			b.draw_colored_polygon(
				PackedVector2Array(
					[m + Vector2(6.0 * d, 0), m + Vector2(-4.0 * d, -9), m + Vector2(-4.0 * d, 9)]
				),
				farbe
			)
	)
	return b


func blaettern(schritt: int) -> void:
	_start = maxi(0, _start + schritt)
	_ausschnitt()


func _input(event: InputEvent) -> void:
	if (
		event is InputEventMouseButton
		and event.pressed
		and _links.visible
		and event.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]
		and panel_container.get_global_rect().has_point(get_global_mouse_position())
	):
		blaettern(-1 if event.button_index == MOUSE_BUTTON_WHEEL_UP else 1)
		get_viewport().set_input_as_handled()
		return
	super(event)


func _process(_delta: float) -> void:
	_ausschnitt()


func _gegenstaende() -> Array:
	return box.get_children().filter(func(c): return c is PopochiuInventoryItem)


func _ist_taste(item: Node) -> bool:
	return str(item.script_name).begins_with("Taste")


func _breite(item: Control) -> float:
	if item.size.x > 0.0:
		return item.size.x
	var tex: Texture2D = item.get("texture")
	var h := HOEHE - 12.0
	if tex and tex.get_height() > 0:
		return ceilf(tex.get_width() * h / tex.get_height())
	return item.size.x


## Welche Gegenstände gerade in der Leiste stehen. Läuft jedes Bild, damit auch Aufnehmen, Abgeben
## und Laden ohne eigene Signale stimmen.
func _ausschnitt() -> void:
	var alle := _gegenstaende()
	var fest := alle.filter(func(c): return c.script_name == "PixelFeld")
	var rest := alle.filter(func(c): return c.script_name != "PixelFeld")
	# Die Tasten der Fernbedienung stehen hinten, alles andere davor (Review 23.12., R6-W4-128)
	var sortiert := rest.filter(func(c): return not _ist_taste(c)) + rest.filter(_ist_taste)
	if sortiert != rest:
		rest = sortiert
		for c in rest:
			box.move_child(c, -1)
	var namen := rest.map(func(c): return c.script_name)
	var neu := namen.filter(func(n): return not n in _namen_vorher)
	_namen_vorher = namen
	# Platz aus der Bildbreite, nicht aus der Leiste: Die Leiste wächst mit ihrem Inhalt (bis 861 px
	# bei 16 Gegenständen, mittig verschoben unter Porträts und Pfote) und hätte so nie geblättert
	# (Klick-Durchspieltest AP-24, Welt 2: Entwurf unter der Pfote). Vom Bild ab geht alles, was
	# außer den Gegenständen in der Leiste steht (Ränder, Knopf, Pfeile samt Abständen).
	var reihe_abstand := float((box.get_parent() as Control).get_theme_constant(&"separation"))
	var pfeile := 2.0 * (PFEIL + reihe_abstand)
	var ohne_box := (
		panel_container.get_combined_minimum_size().x - box.get_combined_minimum_size().x
	)
	if _links.visible:
		ohne_box -= pfeile
	var platz := get_viewport_rect().size.x - ohne_box + ABSTAND
	for c in fest:
		platz -= _breite(c) + ABSTAND
	var gesamt := 0.0
	for c in rest:
		gesamt += _breite(c) + ABSTAND
	if gesamt <= platz:
		_start = 0
		for c in rest:
			c.visible = true
		_pfeile(false, false, false)
		return
	platz -= pfeile
	# höchster Start, bei dem das Ende noch ganz zu sehen ist
	var letzter_start := rest.size()
	var w := 0.0
	while letzter_start > 0 and w + _breite(rest[letzter_start - 1]) + ABSTAND <= platz:
		letzter_start -= 1
		w += _breite(rest[letzter_start]) + ABSTAND
	# neuer Gegenstand: so weit blättern, dass er zu sehen ist
	if not neu.is_empty():
		_start = namen.find(neu.back())
	_start = clampi(_start, 0, letzter_start)
	w = 0.0
	var ende := _start
	for i in rest.size():
		var zeigen := false
		if i >= _start and w + _breite(rest[i]) + ABSTAND <= platz:
			w += _breite(rest[i]) + ABSTAND
			zeigen = true
			ende = i + 1
		elif i >= _start:
			w = INF
		rest[i].visible = zeigen
	_pfeile(true, _start > 0, ende < rest.size())


func _pfeile(an: bool, links_frei: bool, rechts_frei: bool) -> void:
	# Ist die Leiste einmal über die Bildbreite gewachsen, behält sie ihre Ränder (-19/19) auch
	# nach dem Blättern; dann lag der linke Pfeil unter den Porträts. Darum auf Bildbreite zurück.
	panel_container.offset_left = 0.0
	panel_container.offset_right = 0.0
	for b in [_links, _rechts]:
		b.visible = an
	_links.disabled = not links_frei
	_rechts.disabled = not rechts_frei
	_links.queue_redraw()
	_rechts.queue_redraw()
