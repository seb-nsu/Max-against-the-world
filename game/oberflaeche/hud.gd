extends CanvasLayer
## Leiste über dem Spiel (05-spielsysteme.md, Bildschirmaufbau), Graubox-Fassung:
## Porträts von Max und Pixel oben links (aktive Figur hell, andere grau), Hilfe-Pfote oben
## rechts (ausgegraut, normal, leuchtend), Meldungen unten, Hotspot-Punkte bei gehaltener
## Umschalttaste (Controller: X oder linker Trigger), auf Wunsch mit Namen (Barrierefreiheit). Die endgültige Oberfläche entsteht nach dem freigegebenen Mockup.

const PLATZHALTER := "res://grafik/platzhalter/"
## Echte Oberflächengrafik hat Vorrang vor dem Platzhalter (gleicher Dateiname).
const ECHT := "res://grafik/oberflaeche/"
const THEMA := "res://game/gui/resources/gui_theme.tres"

var _max: TextureButton
var _pixel: TextureButton
var _pfote: TextureButton
var _meldung: Label
var _ende: Label
var _punkte: Control
var _meldung_zeit := 0.0
## Zeigerlage aus dem letzten Mausereignis (wie die Inventarleiste, WF-10), damit auch die
## Fernsteuerung ohne echten Mauszeiger die Porträts durchlässig macht (W3-6)
var _zeiger := Vector2(-1, -1)
## Breiter als die Porträtzeile (108 px) ist ein Objekt auch daneben anklickbar (W3-6)
const VERDECKT_BREITE := 108.0


func _ready() -> void:
	layer = 11
	var wurzel := Control.new()
	wurzel.set_anchors_preset(Control.PRESET_FULL_RECT)
	wurzel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	if ResourceLoader.exists(THEMA):
		wurzel.theme = load(THEMA)
	add_child(wurzel)

	_punkte = _HotspotPunkte.new()
	_punkte.set_anchors_preset(Control.PRESET_FULL_RECT)
	_punkte.mouse_filter = Control.MOUSE_FILTER_IGNORE
	wurzel.add_child(_punkte)

	_max = _knopf(wurzel, "portraet_max.png", Vector2(4, 4), "UI_OBJ_MAX")
	_pixel = _knopf(wurzel, "portraet_pixel.png", Vector2(56, 4), "UI_OBJ_PIXEL")
	_pfote = _knopf(wurzel, "ui_pfote.png", Vector2(588, 4), "UI_PFOTE")
	_max.pressed.connect(func(): if C.player != C.Max: Spiel.figur_wechseln())
	_pixel.pressed.connect(Spiel.pixel_portraet_geklickt)
	_pfote.pressed.connect(_pfote_geklickt)

	_meldung = Label.new()
	_meldung.position = Vector2(0, 328)
	_meldung.size = Vector2(640, 28)
	_meldung.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_meldung.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_meldung.visible = false
	wurzel.add_child(_meldung)

	_ende = Label.new()
	_ende.set_anchors_preset(Control.PRESET_FULL_RECT)
	_ende.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_ende.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_ende.autowrap_mode = TextServer.AUTOWRAP_WORD
	_ende.visible = false
	wurzel.add_child(_ende)

	Hinweise.leuchten_geaendert.connect(func(_l): aktualisieren())
	Zustand.geaendert.connect(func(_n): aktualisieren())
	C.player_changed.connect(func(_a, _b): aktualisieren())
	aktualisieren.call_deferred()


func _process(delta: float) -> void:
	if _meldung.visible:
		_meldung_zeit -= delta
		if _meldung_zeit <= 0.0:
			_meldung.visible = false
	# Barrierefreiheit „Hotspots dauerhaft zeigen“: Punkte immer, sonst solange die Taste gedrückt ist
	var zeigen: bool = Input.is_action_pressed("cq_hotspots_zeigen") \
		or (Einstellungen.wert("hotspots_dauerhaft") and E.in_room and not G.is_blocked)
	if zeigen != _punkte.visible:
		_punkte.visible = zeigen
	if zeigen:
		_punkte.queue_redraw()
	# Die Kamera kann sich unter dem stehenden Zeiger bewegen
	_portraet_durchlassen(_max)
	_portraet_durchlassen(_pixel)


## _input läuft vor der Oberfläche, also gilt die neue Durchlässigkeit schon für dieses Ereignis.
func _input(event: InputEvent) -> void:
	if event is InputEventMouse:
		_zeiger = (event as InputEventMouse).position
		_portraet_durchlassen(_max)
		_portraet_durchlassen(_pixel)


## W3-6 (Klick-Durchspieltest 04.12.): Sonne und Mond der Stadtstraße liegen je nach Kamera unter
## den Porträts. Steht der Zeiger auf einem Porträt und darunter auf einem Objekt des Raums, das
## ganz in der Porträtzeile liegt und schmal ist (sonst kaum anklickbar), wird das Porträt
## durchsichtig und lässt den Klick durch. Große Flächen (Wände, der Dachbalken der Taverne über
## die ganze Breite) erreicht man auch neben den Porträts; dort bleibt das Porträt Knopf.
func _portraet_durchlassen(k: TextureButton) -> void:
	if not is_instance_valid(k):
		return
	var r := k.get_global_rect()
	var durch: bool = (
		visible
		and r.has_point(_zeiger)
		and E.in_room
		and verdecktes_objekt_unter(_zeiger, r.end.y + 4.0)
	)
	var filter := Control.MOUSE_FILTER_IGNORE if durch else Control.MOUSE_FILTER_STOP
	if k.mouse_filter != filter:
		k.mouse_filter = filter
		k.self_modulate.a = 0.35 if durch else 1.0


## Liegt am Bildpunkt die Klickfläche eines sichtbaren Raumobjekts, das nicht tiefer als
## unterkante (Bildschirm-y) reicht und höchstens VERDECKT_BREITE breit ist?
func verdecktes_objekt_unter(bild: Vector2, unterkante: float) -> bool:
	var xf := get_viewport().get_canvas_transform()
	var welt := xf.affine_inverse() * bild
	for c in get_tree().get_nodes_in_group("PopochiuClickable"):
		if not (c is PopochiuClickable and c.is_visible_in_tree() and c.clickable):
			continue
		if c == C.player or c.interaction_polygon.is_empty():
			continue
		var ursprung: Vector2 = c.global_position + c.interaction_polygon_position
		if not Geometry2D.is_point_in_polygon(welt - ursprung, c.interaction_polygon):
			continue
		var umriss := Rect2(xf * (ursprung + c.interaction_polygon[0]), Vector2.ZERO)
		for punkt: Vector2 in c.interaction_polygon:
			umriss = umriss.expand(xf * (ursprung + punkt))
		if umriss.end.y <= unterkante and umriss.size.x <= VERDECKT_BREITE:
			return true
	return false


func aktualisieren() -> void:
	if not is_instance_valid(_max):
		return
	var ist_max := not is_instance_valid(C.player) or C.player.script_name == "Max"
	_max.modulate = Color.WHITE if ist_max else Color(0.45, 0.45, 0.45)
	# Pixel als Gegenstand geht über das Pixel-Feld der Inventarleiste (05-spielsysteme.md, UI);
	# das Porträt wechselt nur die Figur.
	_pixel.modulate = Color.WHITE if not ist_max else Color(0.45, 0.45, 0.45)
	_pixel.disabled = not Spiel.pixel_wach()
	var bild := "ui_pfote_aus.png"
	if Hinweise.pfote_aktiv():
		bild = "ui_pfote_leuchtet.png" if Hinweise.leuchtet() else "ui_pfote.png"
	_pfote.texture_normal = _bild(bild)
	# Prüffund 70: Die graue Pfote bleibt klickbar und sagt, warum sie noch nichts weiß
	_pfote.disabled = false


func melden(text: String, sekunden := 2.0) -> void:
	_meldung.text = text
	_meldung.visible = true
	_meldung_zeit = sekunden


func ende_zeigen(text: String) -> void:
	_ende.text = text
	_ende.visible = true


## Hilfe-Pfote ohne Maus (Controller: Y)
func pfote_druecken() -> void:
	if not _pfote.disabled and visible:
		_pfote_geklickt()


func _pfote_geklickt() -> void:
	if Spiel.in_szene > 0 or E.playing_queue:
		return
	if not Hinweise.pfote_aktiv():
		melden(tr("UI_PFOTE_SCHLAEFT"), 3.0)
		return
	await Hinweise.pfote_geklickt()
	aktualisieren()


func _knopf(eltern: Control, bild: String, pos: Vector2, name_key: String) -> TextureButton:
	var k := TextureButton.new()
	k.texture_normal = _bild(bild)
	k.position = pos
	k.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	k.focus_mode = Control.FOCUS_NONE  # Fokus gehört den Menüs (Controller)
	k.mouse_entered.connect(func(): G.show_hover_text(name_key))
	k.mouse_exited.connect(func(): G.show_hover_text())
	eltern.add_child(k)
	return k


## Kleine Punkte auf allen anklickbaren Objekten des Raums (Umschalttaste halten), mitten auf
## der Klickfläche, dort wo auch der Controller-Zeiger einrastet. Mit „Hotspot-Namen zeigen“
## steht der Name darüber.
class _HotspotPunkte extends Control:
	func _draw() -> void:
		if not is_instance_valid(R.current):
			return
		var xf := get_viewport().get_canvas_transform()
		var namen: bool = Einstellungen.wert("hotspot_namen")
		var schrift := get_theme_default_font()
		var groesse := Einstellungen.schrift(7)
		var hoehe := schrift.get_height(groesse) if schrift else 8.0
		# Review 21.11., R5-P-17: Namen überdeckten sich, lagen unter den Porträts oder liefen aus
		# dem Bild. Jetzt: am Rand eingerückt, Porträts und Pfote oben ausgespart, und bei
		# Überschneidung mit einem schon gesetzten Namen eine Zeile tiefer (oder höher) gesetzt.
		var belegt: Array[Rect2] = [Rect2(0, 0, 108, 52), Rect2(584, 0, 56, 52)]
		var ziele: Array = []
		for c in get_tree().get_nodes_in_group("PopochiuClickable"):
			if c is PopochiuClickable and c.is_visible_in_tree() and c.clickable and c != C.player:
				ziele.append(c)
		# ChatGPT-Prüfung 19.12., 8.4: Kein Name liegt auf dem Punkt eines anderen Objekts, sonst
		# sieht man bei dicht stehenden Dingen (Keller-Gerümpel) nicht, welcher Name zu welchem Punkt gehört.
		for c in ziele:
			belegt.append(Rect2(xf * Controller.punkt(c) - Vector2(3, 3), Vector2(6, 6)))
		for c in ziele:
			var p: Vector2 = xf * Controller.punkt(c)
			draw_circle(p, 2.5, Color(0.15, 0.17, 0.27))
			draw_circle(p, 1.5, Color(0.99, 0.9, 0.38))
			if namen and schrift and not c.description.is_empty():
				var text := tr(c.description)
				var breite := schrift.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, groesse).x
				var ort := HotspotNamen.platz(p, Vector2(breite, hoehe), size, belegt)
				belegt.append(Rect2(ort - Vector2(0, hoehe), Vector2(breite, hoehe)).grow(1))
				draw_string_outline(schrift, ort, text, HORIZONTAL_ALIGNMENT_LEFT, -1, groesse, 3,
					Color(0.09, 0.08, 0.15))
				draw_string(schrift, ort, text, HORIZONTAL_ALIGNMENT_LEFT, -1, groesse,
					Color(0.99, 0.9, 0.38))


## Lage eines Hotspot-Namens (Grundlinie links), getrennt, damit ein Test sie prüfen kann.
class HotspotNamen:
	static func platz(punkt: Vector2, groesse: Vector2, bild: Vector2, belegt: Array[Rect2]) -> Vector2:
		var x := clampf(punkt.x - groesse.x / 2.0, 1.0, maxf(1.0, bild.x - groesse.x - 1.0))
		# Kandidaten: über dem Punkt, darunter, dann abwechselnd weiter weg
		var versuche: Array[float] = [punkt.y - 5.0, punkt.y + 4.0 + groesse.y]
		for i in range(1, 6):
			versuche.append(punkt.y - 5.0 - i * groesse.y)
			versuche.append(punkt.y + 4.0 + (i + 1) * groesse.y)
		for y in versuche:
			var y2 := clampf(y, groesse.y + 1.0, bild.y - 2.0)
			var r := Rect2(Vector2(x, y2 - groesse.y), groesse)
			if not belegt.any(func(b: Rect2) -> bool: return b.intersects(r)):
				return Vector2(x, y2)
		return Vector2(x, clampf(punkt.y - 5.0, groesse.y + 1.0, bild.y - 2.0))


func _bild(datei: String) -> Texture2D:
	return load(ECHT + datei) if ResourceLoader.exists(ECHT + datei) else load(PLATZHALTER + datei)
