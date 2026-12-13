extends Control
## Gesprächsverlauf im Pausemenü (Prüffund 1441): die letzten Sprechblasen zum Nachlesen, die
## neueste unten. Spiel.verlauf sammelt sie (Kürzel und Zeilen-ID je Blase, höchstens
## Spiel.VERLAUF_LAENGE); hier wird nur angezeigt.

signal zurueck

const S := preload("res://oberflaeche/menue_stil.gd")

var _rolle: ScrollContainer


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_STOP
	var p := S.panel(Vector2(72, 20), Vector2(496, 320))
	add_child(p)
	var titel := S.label(tr("UI_MENUE_VERLAUF"), 12)
	titel.set_meta("schluessel", "UI_MENUE_VERLAUF")
	titel.position = Vector2(16, 5)
	p.add_child(titel)
	_rolle = ScrollContainer.new()
	_rolle.position = Vector2(12, 30)
	_rolle.size = Vector2(472, 246)
	_rolle.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	p.add_child(_rolle)
	var liste := VBoxContainer.new()
	liste.custom_minimum_size.x = 460
	liste.add_theme_constant_override("separation", 4)
	_rolle.add_child(liste)
	var eintraege := eintraege_text()
	if eintraege.is_empty():
		liste.add_child(S.label(tr("UI_VERLAUF_LEER"), 9, S.GRAU))
	for e in eintraege:
		var l := S.label(e, 9)
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		l.custom_minimum_size.x = 456
		liste.add_child(l)
	var zu := S.knopf(tr("UI_MENUE_ZURUECK"))
	zu.set_meta("schluessel", "UI_MENUE_ZURUECK")
	zu.position = Vector2(16, 284)
	zu.size = Vector2(120, 26)
	zu.pressed.connect(func(): zurueck.emit())
	p.add_child(zu)
	zu.grab_focus.call_deferred()
	_ans_ende.call_deferred()


## Fertige Zeilen „Name: Text“ in der Reihenfolge des Spiels (für Anzeige und Tests).
static func eintraege_text() -> Array[String]:
	var out: Array[String] = []
	for e: Dictionary in Spiel.verlauf:
		var c: PopochiuCharacter = Spiel.figur(e.k)
		var name := ""
		if is_instance_valid(c):
			name = TranslationServer.translate(c.description)
		var text: String = TranslationServer.translate(e.z)
		out.append("%s: %s" % [name, text] if not name.is_empty() else text)
	return out


func _ans_ende() -> void:
	await get_tree().process_frame
	_rolle.scroll_vertical = int(_rolle.get_v_scroll_bar().max_value)


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_up") or event.is_action_pressed("ui_down"):
		get_viewport().set_input_as_handled()
		_rolle.scroll_vertical += 24 if event.is_action_pressed("ui_down") else -24
