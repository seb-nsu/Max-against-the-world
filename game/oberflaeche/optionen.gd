extends Control
## Optionen (05-spielsysteme.md, Optionen) in sechs Reitern wie in üblichen PC-Spielen: Audio,
## Anzeige, Spiel, Steuerung, Barrierefreiheit, dazu Lizenzen (CX-4: Lizenztexte der Fremdteile,
## erzeugt von tools/lizenzen_beilegen.py nach daten/lizenzen.json). Jede Änderung gilt sofort und wird in
## user://settings.cfg gespeichert (skripte/einstellungen.gd). Aus Haupt- und Pausemenü.
## Controller: LB und RB wechseln den Reiter, der Reiter Steuerung zeigt die Controller-Belegung.

signal zurueck

const S := preload("res://oberflaeche/menue_stil.gd")
const REITER := [
	"UI_OPT_AUDIO", "UI_OPT_ANZEIGE", "UI_OPT_SPIEL", "UI_OPT_STEUERUNG", "UI_OPT_BARRIEREFREI",
	"UI_OPT_LIZENZEN",
]
const LIZENZEN := "res://daten/lizenzen.json"
## Controller-Belegung zum Nachlesen (skripte/controller.gd): Taste, Text-Schlüssel
const CONTROLLER := [
	["A", "UI_PAD_A"], ["B", "UI_PAD_B"], ["X / LT", "UI_TASTE_HOTSPOTS_ZEIGEN"], ["Y", "UI_PFOTE"],
	["LB", "UI_TASTE_FIGUR_WECHSELN"], ["RB", "UI_PAD_RB"], ["Stick", "UI_PAD_STICK"],
	["+", "UI_PAD_KREUZ"], ["Start", "UI_TASTE_PAUSE"],
]
## Schalter, die im Spiel noch nichts bewirken, stehen ausgegraut mit „kommt noch“ da. Zurzeit
## ist die Liste leer: Untertitel (Spiel.blase_zeigen), Bildschirmwackeln aus (CQEffekte.wackeln)
## und Farbenblind-Hilfe (CQEffekte.mit_sprecher, farbsymbol) wirken.
const OHNE_WIRKUNG := []
## Schalter mit einer Erklärung in kleiner Schrift unter dem Namen: Schlüssel → Text
const ERKLAERUNG := {
	"untertitel": "UI_OPT_UNTERTITEL_HILFE",
	"farbenblind": "UI_OPT_FARBENBLIND_HILFE",
	"rhythmus_ueberspringen": "UI_OPT_RHYTHMUS_UEBERSPRINGEN_HILFE",
	"hinweise_sofort": "UI_OPT_HINWEISE_SOFORT_HILFE",
}

var _reiter: TabContainer
## Ausgegraute Schalter und Schalter mit Wirkung (für Tests): Schlüssel → CheckButton
var _schalter_aus := {}
var _schalter_an := {}
## Aktion, die gerade auf eine neue Taste wartet ("" = keine)
var _belegt_wird := ""
var _tasten_knoepfe := {}


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_STOP
	_aufbauen()


func _aufbauen() -> void:
	for k in get_children():
		k.queue_free()
	_tasten_knoepfe.clear()
	_schalter_aus.clear()
	_schalter_an.clear()
	var p := S.panel(Vector2(32, 12), Vector2(576, 336))
	add_child(p)
	var titel := S.label(tr("UI_MENUE_OPTIONEN"), 12)
	titel.position = Vector2(16, 5)
	p.add_child(titel)
	_reiter = TabContainer.new()
	_reiter.position = Vector2(11, 32)
	_reiter.size = Vector2(555, 261)
	_reiter.theme = S.thema()
	_reiter.add_theme_font_size_override("font_size", Einstellungen.schrift(9))
	_reiter.add_theme_stylebox_override("panel", S.flaeche(S.DUNKEL, S.AKTIV, 1))
	_reiter.add_theme_stylebox_override("tab_selected", S.flaeche(S.AKTIV, S.GELB, 1))
	_reiter.add_theme_stylebox_override("tab_unselected", S.flaeche(S.FELD, S.RAND, 1))
	_reiter.add_theme_stylebox_override("tab_hovered", S.flaeche(S.AKTIV, S.RAND, 1))
	p.add_child(_reiter)
	for i in REITER.size():
		if REITER[i] == "UI_OPT_LIZENZEN":
			_reiter.add_child(_lizenzen())
			continue
		# Jede Seite rollt, wenn sie nicht ganz passt (große Schrift, Barrierefreiheit mit acht
		# Zeilen). follow_focus hält den gewählten Schalter bei Controller-Bedienung im Bild.
		var rolle := ScrollContainer.new()
		rolle.name = tr(REITER[i])
		rolle.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
		rolle.follow_focus = true
		_reiter.add_child(rolle)
		var seite := GridContainer.new()
		seite.columns = 2
		seite.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		seite.add_theme_constant_override("h_separation", 12)
		seite.add_theme_constant_override("v_separation", 4)
		rolle.add_child(seite)
		match i:
			0: _audio(seite)
			1: _anzeige(seite)
			2: _spiel(seite)
			3: _steuerung(seite)
			4: _barrierefrei(seite)
	var reset := S.knopf(tr("UI_OPT_ZURUECKSETZEN"))
	reset.position = Vector2(11, 301)
	reset.pressed.connect(func():
		Einstellungen.zuruecksetzen()
		_aufbauen.call_deferred())
	p.add_child(reset)
	var zu := S.knopf(tr("UI_MENUE_ZURUECK"))
	zu.position = Vector2(469, 301)
	zu.custom_minimum_size = Vector2(96, 0)
	zu.pressed.connect(func(): zurueck.emit())
	p.add_child(zu)
	zu.grab_focus.call_deferred()


#region Reiter #####################################################################################
## Reiter Lizenzen: ein Satz Dank, darunter je Fremdteil Name und voller Lizenztext zum Durchrollen
## (Mausrad, Pfeiltasten oder Stick, sobald der Text den Fokus hat).
func _lizenzen() -> RichTextLabel:
	var t := RichTextLabel.new()
	t.name = tr("UI_OPT_LIZENZEN")
	t.bbcode_enabled = true
	t.scroll_active = true
	t.selection_enabled = false
	t.focus_mode = Control.FOCUS_ALL
	t.add_theme_font_size_override("normal_font_size", Einstellungen.schrift(8))
	t.add_theme_font_size_override("bold_font_size", Einstellungen.schrift(9))
	t.add_theme_color_override("default_color", Color.WHITE)
	var zeilen := PackedStringArray([tr("UI_OPT_LIZENZEN_HILFE"), ""])
	var daten = JSON.parse_string(FileAccess.get_file_as_string(LIZENZEN))
	if daten is Dictionary:
		for teil: Dictionary in daten.get("teile", []):
			zeilen.append("[b][color=#%s]%s[/color][/b]" % [S.GELB.to_html(false), _bb(teil.name)])
			zeilen.append(_bb(teil.text))
			zeilen.append("")
	t.text = "\n".join(zeilen)
	return t


## Eckige Klammern in Lizenztexten nicht als BBCode lesen.
static func _bb(text: String) -> String:
	return text.replace("[", "[lb]")


func _audio(g: GridContainer) -> void:
	for k in ["gesamt", "musik", "geraeusche", "stimmen"]:
		_regler(g, "UI_OPT_" + k.to_upper(), k)
	_schalter(g, "UI_OPT_STUMM_HINTERGRUND", "stumm_im_hintergrund")
	_schalter(g, "UI_OPT_PLATZHALTER_KLANG", "platzhalter_klang")


func _anzeige(g: GridContainer) -> void:
	_wahl(g, "UI_OPT_FENSTERMODUS", "fenstermodus",
		Einstellungen.FENSTERMODI.map(func(m): return [m, "UI_OPT_MODUS_" + m.to_upper()]))
	var b := int(ProjectSettings.get_setting("display/window/size/viewport_width"))
	var h := int(ProjectSettings.get_setting("display/window/size/viewport_height"))
	_wahl(g, "UI_OPT_FENSTERGROESSE", "fenster_stufe",
		Einstellungen.FENSTER_STUFEN.map(func(f): return [f, "%d × %d" % [b * f, h * f]]))
	_schalter(g, "UI_OPT_VSYNC", "vsync")
	_wahl(g, "UI_OPT_BILDRATE", "bildrate",
		Einstellungen.BILDRATEN.map(func(r): return [r, str(r) if r > 0 else "UI_OPT_UNBEGRENZT"]))


func _spiel(g: GridContainer) -> void:
	_wahl(g, "UI_OPT_SPRACHE", "sprache", [["de", "Deutsch"], ["en", "English"]])
	_wahl(g, "UI_OPT_TEXTTEMPO", "text_tempo",
		Einstellungen.TEXT_TEMPI.keys().map(func(t): return [t, "UI_OPT_TEMPO_" + t.to_upper()]))
	_wahl(g, "UI_OPT_TEXT_WEITER", "text_auto", [[false, "UI_OPT_PER_KLICK"], [true, "UI_OPT_AUTOMATISCH"]])
	_schalter(g, "UI_OPT_UNTERTITEL", "untertitel")
	_schalter(g, "UI_OPT_BRABBEL", "brabbel")
	_schalter(g, "UI_OPT_STEUERHILFE", "steuerung_hinweis")


func _steuerung(g: GridContainer) -> void:
	for aktion in Einstellungen.BELEGBAR:
		g.add_child(S.label(tr("UI_TASTE_" + aktion.trim_prefix("cq_").to_upper())))
		var k := S.knopf(_tasten_name(aktion), 9)
		k.custom_minimum_size = Vector2(160, 0)
		k.pressed.connect(func(): _belegen_starten(aktion))
		_tasten_knoepfe[aktion] = k
		g.add_child(k)
	g.add_child(S.label(tr("UI_OPT_MAUS_GEHT_IMMER"), 8, S.GRAU))
	# Controller-Belegung als Fließtext unter der Tabelle (der Reiter rollt nicht)
	var pad := S.label(tr("UI_OPT_CONTROLLER") + "  " + "  ·  ".join(PackedStringArray(
		CONTROLLER.map(func(z): return "%s %s" % [z[0], tr(z[1])]))), 7, S.GRAU)
	pad.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	pad.custom_minimum_size = Vector2(533, 0)
	pad.position = Vector2(0, 0)  # klein und ohne Abstand: zwei Zeilen passen auch auf Englisch über die Knöpfe
	var halter := Control.new()
	halter.custom_minimum_size = Vector2(0, 53)
	halter.add_child(pad)
	g.add_child(Control.new())  # Rest der Zeile mit dem Maus-Hinweis
	g.add_child(halter)


func _barrierefrei(g: GridContainer) -> void:
	for k in ["grosse_schrift", "hotspots_dauerhaft", "hotspot_namen", "wackeln_aus",
			"flackern_reduzieren", "farbenblind", "sprechername"]:
		_schalter(g, "UI_OPT_" + k.to_upper(), k)
	_regler(g, "UI_OPT_BLASEN_HINTERGRUND", "blasen_hintergrund")
	_schalter(g, "UI_OPT_RHYTHMUS_UEBERSPRINGEN", "rhythmus_ueberspringen")
	_schalter(g, "UI_OPT_HINWEISE_SOFORT", "hinweise_sofort")


#endregion

#region Bausteine ##################################################################################
func _regler(g: GridContainer, text_key: String, schluessel: String) -> void:
	g.add_child(S.label(tr(text_key)))
	var zeile := HBoxContainer.new()
	var r := HSlider.new()
	r.min_value = 0
	r.max_value = 100
	r.step = 5
	r.value = float(Einstellungen.wert(schluessel))
	r.custom_minimum_size = Vector2(200, 16)
	r.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	var zahl := S.label(str(int(r.value)), 9, S.GRAU)
	zahl.custom_minimum_size = Vector2(32, 0)
	r.value_changed.connect(func(v):
		zahl.text = str(int(v))
		Einstellungen.setze(schluessel, int(v)))
	r.drag_ended.connect(func(_c): if schluessel != "musik": Klang.geraeusch("ui_klick"))
	zeile.add_child(r)
	zeile.add_child(zahl)
	g.add_child(zeile)


func _schalter(g: GridContainer, text_key: String, schluessel: String) -> void:
	var c := CheckButton.new()
	c.button_pressed = bool(Einstellungen.wert(schluessel))
	if schluessel in OHNE_WIRKUNG:
		g.add_child(S.label("%s (%s)" % [tr(text_key), tr("UI_OPT_KOMMT_NOCH")], 10, S.GRAU))
		c.disabled = true
		c.focus_mode = Control.FOCUS_NONE
		g.add_child(c)
		_schalter_aus[schluessel] = c
		return
	if ERKLAERUNG.has(schluessel):
		var spalte := VBoxContainer.new()
		spalte.add_theme_constant_override("separation", -3)
		spalte.add_child(S.label(tr(text_key)))
		# Umbrechen, sonst schob die lange Erklärung die Schalter über den Rahmen (Prüffund 1423)
		var hilfe := S.label(tr(ERKLAERUNG[schluessel]), 7, S.GRAU)
		hilfe.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		hilfe.custom_minimum_size.x = 280
		spalte.add_child(hilfe)
		g.add_child(spalte)
	else:
		g.add_child(S.label(tr(text_key)))
	c.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	_schalter_an[schluessel] = c
	c.toggled.connect(func(an):
		Klang.geraeusch("ui_klick")
		Einstellungen.setze(schluessel, an)
		if schluessel in ["grosse_schrift", "sprache"]:
			_aufbauen.call_deferred())
	g.add_child(c)


func _wahl(g: GridContainer, text_key: String, schluessel: String, eintraege: Array) -> void:
	g.add_child(S.label(tr(text_key)))
	var o := S.auswahl(eintraege, Einstellungen.wert(schluessel), 9)
	o.custom_minimum_size = Vector2(200, 0)
	o.item_selected.connect(func(i):
		Klang.geraeusch("ui_klick")
		Einstellungen.setze(schluessel, o.get_item_metadata(i))
		if schluessel == "sprache":
			_aufbauen.call_deferred())
	g.add_child(o)


func _tasten_name(aktion: String) -> String:
	var t := Einstellungen.taste(aktion)
	return tasten_text(OS.get_keycode_string(t)) if t != 0 else "–"


## R5-P-06 (Sebastian, 03.12.2026): Tastennamen in der Sprache des Spiels („Leertaste“ statt „Space“).
## Je Teil (auch „Shift+S“) ein Schlüssel UI_TASTENAME_<NAME> in ui.csv; ohne Eintrag bleibt der Name.
static func tasten_text(name: String) -> String:
	var teile := name.split("+")
	for i in teile.size():
		var schluessel := "UI_TASTENAME_" + teile[i].to_upper().replace(" ", "_")
		var uebersetzt := String(TranslationServer.translate(schluessel))
		if uebersetzt != schluessel:
			teile[i] = uebersetzt
	return "+".join(teile)


func _belegen_starten(aktion: String) -> void:
	_belegt_wird = aktion
	_tasten_knoepfe[aktion].text = tr("UI_OPT_TASTE_DRUECKEN")


func _unhandled_input(event: InputEvent) -> void:
	# Controller: LB und RB blättern durch die Reiter
	var r := 0
	if event.is_action_pressed("cq_reiter_zurueck"):
		r = -1
	elif event.is_action_pressed("cq_reiter_vor"):
		r = 1
	if r == 0 or not is_instance_valid(_reiter):
		return
	get_viewport().set_input_as_handled()
	_reiter.current_tab = posmod(_reiter.current_tab + r, _reiter.get_tab_count())
	_reiter.get_tab_bar().grab_focus()
	Klang.geraeusch("ui_klick")


func _input(event: InputEvent) -> void:
	if _belegt_wird.is_empty() or not (event is InputEventKey and event.pressed and not event.echo):
		return
	get_viewport().set_input_as_handled()
	var aktion := _belegt_wird
	_belegt_wird = ""
	if event.keycode != KEY_ESCAPE or aktion == "cq_pause":
		Einstellungen.taste_belegen(aktion, event.keycode)
	_tasten_knoepfe[aktion].text = _tasten_name(aktion)


#endregion
