extends "dialog_menu.gd"
## Dialogauswahl unten (05-spielsysteme.md, Bildschirmaufbau): dunkle Fläche über die ganze
## Breite, bis zu sechs Zeilen (Review Fund 11: bei vier lag „Tschüss“ hinter dem Rollbalken); neue Optionen weiß, gelesene grau, die unter der Maus gelb.


func _ready() -> void:
	normal_font_color = Color.WHITE
	normal_used_font_color = Color("5a6988")
	hover_font_color = Color("fee761")
	hover_used_font_color = Color("fee761")
	pressed_font_color = Color("feae34")
	pressed_used_font_color = Color("feae34")
	max_height = 112
	var stil := StyleBoxFlat.new()
	stil.bg_color = Color("181425")
	stil.border_color = Color("262b44")
	stil.border_width_top = 1
	stil.content_margin_left = 12
	stil.content_margin_right = 12
	stil.content_margin_top = 4
	stil.content_margin_bottom = 4
	panel_container.add_theme_stylebox_override(&"panel", stil)
	dialog_options_container.add_theme_constant_override(&"separation", 0)
	super()


## Wie im Original, aber (R5-P-09, R5-P-13, R5-W2-07):
## - erst leeren und einen Frame warten, dann füllen; Höhe und Lage erst rechnen, wenn die Zeilen
##   gelegt sind (statt nach festen 0,1 s: bei einem langsamen Frame lag das Menü über dem Bildrand)
## - Feldhöhe = Zeilen + Ränder, erst über max_height wird gerollt (die letzte Zeile war halb weg)
## - jedes Menü beginnt oben (Rollstand blieb vom vorigen Menü stehen)
func _create_options(options := [], autoshow := false) -> void:
	await remove_options()
	if options.is_empty():
		if not current_options.is_empty():
			show_options()
		return
	current_options = options.duplicate(true)
	_kopfzeile_setzen()
	for dialog_option: PopochiuDialogOption in options:
		var dialog_menu_option := option_scene.instantiate()
		dialog_menu_option.normal_color = normal_font_color
		dialog_menu_option.normal_used_color = normal_used_font_color
		dialog_menu_option.hover_color = hover_font_color
		dialog_menu_option.hover_used_color = hover_used_font_color
		dialog_menu_option.pressed_color = pressed_font_color
		dialog_menu_option.pressed_used_color = pressed_used_font_color
		dialog_options_container.add_child(dialog_menu_option)
		dialog_menu_option.option = dialog_option
		dialog_menu_option.pressed.connect(_on_option_clicked)
		dialog_menu_option.visible = not dialog_option.disabled and dialog_option.visible
	var rollen := dialog_options_container.get_parent() as ScrollContainer
	if rollen:
		rollen.scroll_vertical = 0
	if autoshow:
		show_options()
	# zwei Frames: Container legen die Zeilen erst im nächsten Frame
	await get_tree().process_frame
	await get_tree().process_frame
	_hoehe_anpassen()
	if rollen:
		rollen.scroll_vertical = 0


## Frage über den Antworten (Spiel.auswahl_kopf): Im Quiz stand sie nur in der Sprechblase davor und war
## weg, sobald die Auswahl kam (Review 23.12., R6-W4-110).
func _kopfzeile_setzen() -> void:
	if Spiel.auswahl_kopf.is_empty():
		return
	var l := Label.new()
	l.text = Spiel.auswahl_kopf
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	l.add_theme_color_override("font_color", Color("ead4aa"))
	dialog_options_container.add_child(l)


func _hoehe_anpassen() -> void:
	var hoehe := 0.0
	var zeilen := 0
	for opt in dialog_options_container.get_children():
		if opt.visible and not opt.is_queued_for_deletion():
			hoehe += maxf(opt.size.y, opt.get_combined_minimum_size().y)
			zeilen += 1
	hoehe += dialog_options_container.get_theme_constant("separation") * maxi(zeilen - 1, 0)
	var stil := panel_container.get_theme_stylebox(&"panel")
	var rand := stil.get_margin(SIDE_TOP) + stil.get_margin(SIDE_BOTTOM) + 1.0 if stil else 0.0
	# Mit „Große Schrift“ mitwachsen (112 → 140), sonst rollte schon die fünfte Zeile (Prüffund 64)
	max_height = Einstellungen.schrift(84)
	panel_container.size.y = minf(hoehe + rand, float(max_height))
	panel_container.position.y = PopochiuUtils.e.height - panel_container.size.y


## Sicherheitsnetz (Review 21.11., R5-W4-11, wirkt auf alle Welten): Ein Rechtsklick, solange die
## Auswahl offen ist, beendet das Gespräch, auch wenn es keine „Tschüss“-Option (mehr) gibt. Bei
## einer Auswahl ohne Gespräch (Spiel.auswahl: Kacheln, Buchsen, Paraden …) bricht er sie ab, wie
## „Doch nicht“ (Rückgabe -1). Kein neuer Text: das Gespräch endet ohne Abschiedszeile.
var _inline := false


func _create_inline_options(opts: Array) -> void:
	_inline = true
	super(opts)


func _input(event: InputEvent) -> void:
	if not visible or PopochiuUtils.get_click_button_index(event) != MOUSE_BUTTON_RIGHT:
		return
	get_viewport().set_input_as_handled()
	var inline := _inline
	_inline = false
	PopochiuUtils.g.unblock()
	hide()
	if inline:
		PopochiuUtils.d.option_selected.emit(null)
	elif is_instance_valid(PopochiuUtils.d.current_dialog):
		PopochiuUtils.d.current_dialog.stop()


func _on_option_clicked(opt: PopochiuDialogOption) -> void:
	_inline = false
	super(opt)
