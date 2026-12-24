extends CanvasLayer
## Genre-Tür (Welt 4, Rätsel 6): Bild-in-Bild mit der Sitcom-Küche links und dem Spukhaus-Keller
## rechts, getrennt durch einen dünnen weißen Rahmen (W4_KELL_NAR_0220). Max schiebt die Küchentür
## selbst über den Rand: Tür mit der Maus greifen und nach rechts ziehen, oder erst die Tür und dann
## die rechte Hälfte anklicken (Controller, Touchpad). Vorher lief nur eine feste Szene
## (ChatGPT-Prüfung 19.12., Entscheidung D3).
##
## Die Tür ist kein eigenes Bild: Sie ist der Unterschied zwischen der Küche mit und ohne Tür, so passt
## sie immer zu den Raumbildern. Ebene 9 wie die Reisetasche: unter den Sprechblasen (Popochiu, 10).

## „geschoben“, „zurueck“ (Knopf oder Esc) oder „pfote“. Vorher kam man nur durch Lösen heraus: kein Esc,
## kein Pausemenü, keine Hilfe (Review 23.12., R6-W4-201).
signal antwort(art: String)

const STIL := preload("res://oberflaeche/menue_stil.gd")
const PFOTE := "res://grafik/platzhalter/ui_pfote.png"

const KUECHE := "res://grafik/hintergruende/w4_bg_sitcom_kueche_v01.png"
const KUECHE_OHNE := "res://grafik/hintergruende/w4_bg_sitcom_kueche_tuer_weg_v01.png"
const KELLER := "res://grafik/hintergruende/w4_bg_spukhaus_keller_v01.png"
## Linke Hälfte: rechter Rand der Küche, dort steht die Tür direkt am Bildrand (W4_KELL_MAX_0230)
const KUECHE_AB := 960
const HAELFTE := 320.0
## Fußpunkt der verketteten Tür im Keller (rechte Hälfte zeigt den Keller ab x 0)
const ZIEL_FUSS := Vector2(HAELFTE + 63.0, 216.0)
const ZIEL_MASSSTAB := 1.0
const RAND := Color(1, 1, 1)

var _tuer: Sprite2D
var _leiste: Panel
var _pfote: TextureButton
var _tuer_start := Vector2.ZERO
var _greif_versatz := Vector2.ZERO
var _zieht := false
var _gewaehlt := false
var _druck_ort := Vector2.ZERO
var _fertig := false
## Solange der Zug erwartet wird, gilt der Oberflächenzeiger statt der Sanduhr (wie minispiel.gd, Prüffund 796)
var wartet := false


func _ready() -> void:
	layer = 9
	var flaeche := Control.new()
	flaeche.set_anchors_preset(Control.PRESET_FULL_RECT)
	flaeche.mouse_filter = Control.MOUSE_FILTER_STOP  # Klicks gehen nicht an den Raum
	flaeche.gui_input.connect(_eingabe)
	add_child(flaeche)
	var kueche_ohne: Texture2D = load(KUECHE_OHNE)
	_haelfte(flaeche, kueche_ohne, KUECHE_AB, 0.0)
	_haelfte(flaeche, load(KELLER), 0, HAELFTE)
	var trenner := ColorRect.new()
	trenner.color = RAND
	trenner.position = Vector2(HAELFTE - 1.0, 0.0)
	trenner.size = Vector2(2.0, 360.0)
	trenner.mouse_filter = Control.MOUSE_FILTER_IGNORE
	flaeche.add_child(trenner)
	_tuer = Sprite2D.new()
	_tuer.centered = false
	var r := _tuer_ausschneiden(load(KUECHE), kueche_ohne)
	_tuer.position = Vector2(r.position) - Vector2(KUECHE_AB, 0)
	_tuer_start = _tuer.position
	add_child(_tuer)
	_bedienung()


func _bedienung() -> void:
	_leiste = STIL.panel(Vector2(0, 332), Vector2(640, 28))
	_leiste.add_theme_stylebox_override("panel", STIL.flaeche(STIL.DUNKEL, STIL.DUNKEL, 0))
	_leiste.visible = false
	add_child(_leiste)
	var hilfe := STIL.label(tr("UI_GENRE_TUER_HILFE"), 8)
	hilfe.position = Vector2(12, 7)
	hilfe.size = Vector2(500, 16)
	_leiste.add_child(hilfe)
	var ab := STIL.knopf(tr("UI_MENUE_ZURUECK"), 9)
	ab.focus_mode = Control.FOCUS_NONE
	ab.position = Vector2(530, 1)
	ab.size = Vector2(100, 25)
	ab.pressed.connect(_melden.bind("zurueck"))
	_leiste.add_child(ab)
	_pfote = TextureButton.new()
	if ResourceLoader.exists(PFOTE):
		_pfote.texture_normal = load(PFOTE)
	_pfote.position = Vector2(588, 4)
	_pfote.focus_mode = Control.FOCUS_NONE
	_pfote.tooltip_text = tr("UI_PFOTE")
	_pfote.visible = false
	_pfote.pressed.connect(_melden.bind("pfote"))
	add_child(_pfote)


## Der Spieler ist am Zug: Knöpfe zeigen und auf „geschoben“, „zurueck“ oder „pfote“ warten.
func zug() -> String:
	wartet = true
	_leiste.visible = true
	_pfote.visible = true
	var art: String = await antwort
	wartet = false
	_leiste.visible = false
	_pfote.visible = false
	return art


func _melden(art: String) -> void:
	if wartet and not _fertig and not _zieht:
		antwort.emit(art)


func _unhandled_input(event: InputEvent) -> void:
	if wartet and event.is_action_pressed("ui_cancel"):
		get_viewport().set_input_as_handled()
		_melden("zurueck")


func _process(_delta: float) -> void:
	var z: Node = PopochiuUtils.cursor
	if not is_instance_valid(z) or not z.main_cursor.visible:
		return
	var soll := &"gui" if wartet and not _fertig else &"wait"
	if z.main_cursor.animation != soll:
		z.show_cursor(soll, true)


func _haelfte(eltern: Control, bild: Texture2D, ab: int, x: float) -> void:
	var t := TextureRect.new()
	var at := AtlasTexture.new()
	at.atlas = bild
	at.region = Rect2(ab, 0, HAELFTE, 360)
	t.texture = at
	t.position = Vector2(x, 0)
	t.size = Vector2(HAELFTE, 360)
	t.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	t.mouse_filter = Control.MOUSE_FILTER_IGNORE
	eltern.add_child(t)


## Schneidet die Tür aus dem Küchenbild: die Bildpunkte, die sich vom Bild ohne Tür unterscheiden. Nur
## lange senkrechte Läufe zählen, so bleibt der schräge Schatten des Türsturzes (2 bis 3 Punkte hoch) im Bild.
const MIN_LAUF := 12


func _tuer_ausschneiden(mit: Texture2D, ohne: Texture2D) -> Rect2i:
	var a := mit.get_image()
	var b := ohne.get_image()
	if a.is_compressed():
		a.decompress()
	if b.is_compressed():
		b.decompress()
	var maske := Image.create(a.get_width(), a.get_height(), false, Image.FORMAT_RGBA8)
	var lo := Vector2i(a.get_width(), a.get_height())
	var hi := Vector2i(-1, -1)
	for x in range(KUECHE_AB, a.get_width()):
		var lauf_ab := -1
		for y in a.get_height() + 1:
			var anders := false
			if y < a.get_height():
				var p := a.get_pixel(x, y)
				var q := b.get_pixel(x, y)
				anders = absf(p.r - q.r) + absf(p.g - q.g) + absf(p.b - q.b) > 0.1
			if anders and lauf_ab < 0:
				lauf_ab = y
			elif not anders and lauf_ab >= 0:
				if y - lauf_ab >= MIN_LAUF:
					for yy in range(lauf_ab, y):
						maske.set_pixel(x, yy, Color(a.get_pixel(x, yy), 1.0))
					lo = Vector2i(mini(lo.x, x), mini(lo.y, lauf_ab))
					hi = Vector2i(maxi(hi.x, x), maxi(hi.y, y - 1))
				lauf_ab = -1
	if hi.x < 0:
		return Rect2i()
	var r := Rect2i(lo, hi - lo + Vector2i.ONE)
	_tuer.texture = ImageTexture.create_from_image(maske.get_region(r))
	return r


func _tuer_rechteck() -> Rect2:
	if _tuer.texture == null:
		return Rect2()
	return Rect2(_tuer.position, _tuer.texture.get_size() * _tuer.scale)


func _eingabe(event: InputEvent) -> void:
	if _fertig or not wartet:
		return
	if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT:
		var p: Vector2 = event.position
		if event.pressed:
			_druck_ort = p
			if _tuer_rechteck().has_point(p):
				_zieht = true
				_greif_versatz = p - _tuer.position
			elif _gewaehlt and p.x > HAELFTE:
				_schieben()
		elif _zieht:
			_zieht = false
			if _tuer_rechteck().get_center().x > HAELFTE + 16.0:
				_schieben()
			elif p.distance_to(_druck_ort) < 4.0:
				_gewaehlt = true  # angeklickt statt gezogen: der nächste Klick rechts schiebt sie hinüber
				_tuer.modulate = Color(1.25, 1.2, 1.0)
			else:
				_zurueck()
	elif event is InputEventMouseMotion:
		if _zieht:
			# Nur waagerecht: Die Tür rutscht über den Boden, nicht durch die Luft
			_tuer.position.x = clampf(event.position.x - _greif_versatz.x, -20.0, 640.0 - 60.0)
		var ueber: bool = (
			_tuer_rechteck().has_point(event.position) or (_gewaehlt and event.position.x > HAELFTE)
		)
		get_child(0).mouse_default_cursor_shape = (
			Control.CURSOR_POINTING_HAND if ueber or _zieht else Control.CURSOR_ARROW
		)


func _zurueck() -> void:
	var t := create_tween()
	t.tween_property(_tuer, "position", _tuer_start, 0.25).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_OUT
	)


## Die Tür rutscht über den Rand und stellt sich vor die verkettete Kellertür.
func _schieben() -> void:
	_fertig = true
	_tuer.modulate = Color.WHITE
	Klang.geraeusch("stein_schleifen", 1.25)  # „Es knirscht.“ (W4_KELL_MAX_0260)
	var groesse := _tuer.texture.get_size() * ZIEL_MASSSTAB
	var ziel := ZIEL_FUSS - Vector2(groesse.x / 2.0, groesse.y)
	var t := create_tween().set_parallel()
	t.tween_property(_tuer, "position", ziel, 0.45).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_OUT
	)
	t.tween_property(_tuer, "scale", Vector2(ZIEL_MASSSTAB, ZIEL_MASSSTAB), 0.45)
	await t.finished
	antwort.emit("geschoben")


## Für Tests und den Testmodus: wie ein gelungener Zug.
func sofort_schieben() -> void:
	if not _fertig:
		_schieben()
