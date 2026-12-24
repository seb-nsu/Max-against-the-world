extends CanvasLayer
## Hauptmenü (05-spielsysteme.md, Bildschirme): Startszene des Spiels. Links der Zapp-O-Mat als
## Fernseher, rechts sechs Kanäle zum Durchschalten: 1 Fortsetzen, 2 Neues Spiel, 3 Laden,
## 4 Optionen, 5 Errungenschaften, 6 Beenden. Die Zifferntasten schalten direkt, Pfeiltasten,
## Maus und Controller (Steuerkreuz, A, B) gehen auch.
## Beim allerersten Start kommt vorher der Epilepsie-Hinweis.
##
## Hintergrund: der Zapp-O-Mat auf Opas Dachboden (Prüffund 1438, Gemini B17, mit tools/pixelieren.py
## verkleinert); Kanaltext, Rauschen und die Marke am Drehknopf liegen darüber.
## Vom Pausemenü kommt man über einen Neustart des Spiels hierher (Spiel.zum_hauptmenue).

const S := preload("res://oberflaeche/menue_stil.gd")
const SPIELSTAENDE := preload("res://oberflaeche/spielstaende.gd")
const OPTIONEN := preload("res://oberflaeche/optionen.gd")
const ERRUNGENSCHAFTEN := preload("res://oberflaeche/errungenschaften.gd")
## Kanal → [Text-Schlüssel des Knopfs, Text-Schlüssel auf dem Bildschirm]
const KANAELE := [
	["UI_MENUE_FORTSETZEN", "UI_KANAL_FORTSETZEN"],
	["UI_MENUE_NEUES_SPIEL", "UI_KANAL_NEUES_SPIEL"],
	["UI_MENUE_LADEN", "UI_KANAL_LADEN"],
	["UI_MENUE_OPTIONEN", "UI_KANAL_OPTIONEN"],
	["UI_MENUE_ERRUNGENSCHAFTEN", "UI_KANAL_ERRUNGENSCHAFTEN"],
	["UI_MENUE_BEENDEN", "UI_KANAL_BEENDEN"],
]
const BILDSCHIRM := Rect2(110, 102, 138, 146)  # innerer Bildschirm im Hintergrundbild
const KNOPF := Vector2(62, 129)  # Mitte des großen Drehknopfs im Hintergrundbild
const HINTERGRUND := "res://grafik/oberflaeche/hauptmenue_dachboden.png"
const TITELSCHRIFT := "res://schriften/pixelify-sans.ttf"

var _haupt: Control
var _unter: Control
var _hinweis: Control
var _knoepfe: Array[Button] = []
var _kanal_nr: Label
var _kanal_text: Label
var _kanal_info: Label
var _rauschen: Control
var _knopf_dreh: Control
var _kanal := 0
var _neuester := -1
## „Neues Spiel“ bei vorhandenem Spielstand: erst beim zweiten Auslösen (wie „Hauptmenü“ im Pausemenü)
var _neu_sicher := false
var _zeit := 0.0


func _ready() -> void:
	layer = 30
	process_mode = Node.PROCESS_MODE_ALWAYS
	get_tree().paused = false
	_spiel_ebenen_zeigen(false)
	_neuester = Spielstand.neuester_platz()
	_aufbauen()
	Klang.musik("titel")
	if Einstellungen.erster_start():
		_epilepsie_hinweis()
	else:
		_kanal_waehlen(0 if _neuester >= 0 else 1, true)


func _exit_tree() -> void:
	_spiel_ebenen_zeigen(true)


## HUD und Popochiu-Oberfläche gehören nicht ins Menü.
func _spiel_ebenen_zeigen(an: bool) -> void:
	if is_instance_valid(Spiel.hud):
		Spiel.hud.visible = an
	var gui_ebene := E.get_node_or_null("GraphicInterfaceLayer") as CanvasLayer
	if gui_ebene:
		gui_ebene.visible = an


func _aufbauen() -> void:
	var grund := ColorRect.new()
	grund.color = S.DUNKEL
	grund.set_anchors_preset(Control.PRESET_FULL_RECT)
	grund.mouse_filter = Control.MOUSE_FILTER_STOP
	add_child(grund)
	if ResourceLoader.exists(HINTERGRUND):
		var bild := TextureRect.new()
		bild.texture = load(HINTERGRUND)
		bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		bild.set_anchors_preset(Control.PRESET_FULL_RECT)
		bild.mouse_filter = Control.MOUSE_FILTER_IGNORE
		add_child(bild)
	_haupt = Control.new()
	_haupt.set_anchors_preset(Control.PRESET_FULL_RECT)
	_haupt.mouse_filter = Control.MOUSE_FILTER_IGNORE
	# Schriften wie festgelegt (05-spielsysteme.md, Schrift): Nunito aus dem GUI-Thema für die
	# Menüpunkte, Pixelify Sans für Titel und Untertitel. Ohne Thema nähme Godot seine eigene Schrift.
	_haupt.theme = S.thema()
	add_child(_haupt)

	var titelschrift: Font = load(TITELSCHRIFT) if ResourceLoader.exists(TITELSCHRIFT) else null
	var titel := S.label(tr("UI_SPIELTITEL"), 24, S.GELB)
	titel.set_meta("schluessel", "UI_SPIELTITEL")
	titel.position = Vector2(0, 19)
	titel.size = Vector2(640, 43)
	titel.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	titel.name = "Titel"
	_haupt.add_child(titel)
	var unter := S.label(tr("UI_SPIELUNTERTITEL"), 10, S.ORANGE)
	unter.set_meta("schluessel", "UI_SPIELUNTERTITEL")
	if titelschrift:
		titel.add_theme_font_override("font", titelschrift)
		unter.add_theme_font_override("font", titelschrift)
	for l: Label in [titel, unter]:   # lesbar vor dem Dachgebälk
		l.add_theme_color_override("font_outline_color", Color("1a1422"))
		l.add_theme_constant_override("outline_size", 6)
	unter.position = Vector2(0, 61)
	unter.size = Vector2(640, 19)
	unter.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_haupt.add_child(unter)

	_fernseher()

	var tafel := Panel.new()   # dunkle Fläche hinter den Kanälen, damit sie vor der Holzwand lesbar sind
	tafel.position = Vector2(371, 113)
	tafel.size = Vector2(220, 174)
	tafel.add_theme_stylebox_override("panel", S.flaeche(Color(0.07, 0.05, 0.1, 0.72), Color("3e2731"), 2))
	tafel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_haupt.add_child(tafel)
	var liste := VBoxContainer.new()
	liste.position = Vector2(381, 123)
	liste.size = Vector2(200, 187)
	liste.add_theme_constant_override("separation", 4)
	_haupt.add_child(liste)
	for i in KANAELE.size():
		var k := S.knopf("%d   %s" % [i + 1, tr(KANAELE[i][0])])
		k.set_meta("schluessel", KANAELE[i][0])
		k.set_meta("vorsatz", "%d   " % (i + 1))
		k.alignment = HORIZONTAL_ALIGNMENT_LEFT
		k.pressed.connect(_ausloesen.bind(i))
		k.focus_entered.connect(_kanal_waehlen.bind(i))
		k.mouse_entered.connect(func(): if not k.disabled: k.grab_focus())
		liste.add_child(k)
		_knoepfe.append(k)
	_knoepfe[0].disabled = _neuester < 0

	var version := S.label(str(ProjectSettings.get_setting("application/config/version", "")), 7, S.GRAU)
	version.position = Vector2(587, 341)
	_haupt.add_child(version)


## Bildschirm des Zapp-O-Mat im Hintergrundbild: halb durchsichtiges Blau über dem gemalten Rauschen,
## darauf Kanalnummer, Kanalname und Beschreibung; eine Marke am Drehknopf zeigt den Kanal.
func _fernseher() -> void:
	var schirm := ColorRect.new()
	schirm.position = BILDSCHIRM.position
	schirm.size = BILDSCHIRM.size
	schirm.color = Color(0.07, 0.3, 0.54, 0.78)
	schirm.mouse_filter = Control.MOUSE_FILTER_IGNORE
	schirm.clip_contents = true
	_haupt.add_child(schirm)
	_rauschen = Control.new()
	_rauschen.size = BILDSCHIRM.size
	_rauschen.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_rauschen.draw.connect(_rauschen_zeichnen)
	schirm.add_child(_rauschen)
	_kanal_nr = S.label("", 10, S.GELB)
	_kanal_nr.position = Vector2(7, 4)
	schirm.add_child(_kanal_nr)
	_kanal_text = S.label("", 12)
	_kanal_text.position = Vector2(4, 34)
	_kanal_text.size = Vector2(BILDSCHIRM.size.x - 8, 34)
	_kanal_text.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_kanal_text.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_kanal_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	schirm.add_child(_kanal_text)
	_kanal_info = S.label("", 8, Color("dfe6f2"))
	_kanal_info.position = Vector2(7, 72)
	_kanal_info.size = Vector2(BILDSCHIRM.size.x - 14, 70)
	_kanal_info.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_kanal_info.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	schirm.add_child(_kanal_info)
	_knopf_dreh = Control.new()
	_knopf_dreh.position = KNOPF
	_knopf_dreh.size = Vector2(1, 1)
	_knopf_dreh.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_knopf_dreh.draw.connect(func():
		_knopf_dreh.draw_circle(Vector2(0, -12), 2.5, Color("3e2731"))
		_knopf_dreh.draw_circle(Vector2(0, -12), 1.5, S.GELB))
	_haupt.add_child(_knopf_dreh)


func _rauschen_zeichnen() -> void:
	# Leichtes Bildrauschen: ein paar helle Zeilen. Bei „Flackern reduzieren“ steht das Bild still.
	var zufall := RandomNumberGenerator.new()
	zufall.seed = 7 if Einstellungen.wert("flackern_reduzieren") else int(_zeit * 12.0)
	for i in 14:
		var y := zufall.randf_range(0, BILDSCHIRM.size.y)
		var b := zufall.randf_range(10, BILDSCHIRM.size.x)
		_rauschen.draw_rect(Rect2(zufall.randf_range(0, BILDSCHIRM.size.x - b), y, b, 1),
			Color(1, 1, 1, zufall.randf_range(0.03, 0.12)))


func _process(delta: float) -> void:
	_zeit += delta
	if is_instance_valid(_rauschen) and not Einstellungen.wert("flackern_reduzieren"):
		_rauschen.queue_redraw()


func _kanal_waehlen(i: int, still := false) -> void:
	if i != _kanal and not still:
		Klang.geraeusch("wechsel")
	_kanal = i
	_neu_sicher = false
	_kanal_nr.text = "%s %d" % [tr("UI_KANAL"), i + 1]
	_kanal_text.text = tr(KANAELE[i][0])
	_kanal_info.text = tr(KANAELE[i][1])
	if i == 0 and _neuester >= 0:
		var kopf: Dictionary = Spielstand.saveload.kopf_lesen(_neuester)
		_kanal_info.text = "%s\n%s · %s" % [SPIELSTAENDE.ort(kopf), SPIELSTAENDE.spielzeit(kopf),
			str(kopf.get("datum", "")).left(16)]
		if kopf.get("ende_gesehen", false):  # R6-FI-26: der Stand liegt vor der Supermarkttür
			_kanal_info.text += "\n" + tr("UI_MENUE_ENDE_GESEHEN")
	_knopf_dreh.rotation = TAU * float(i) / KANAELE.size()
	if not _knoepfe[i].has_focus() and _haupt.visible:
		_knoepfe[i].grab_focus()


func _ausloesen(i: int) -> void:
	match i:
		0:
			if _neuester >= 0:
				starten(_neuester)
		1:
			if _neuester >= 0 and not _neu_sicher:
				_neu_sicher = true
				_kanal_info.text = tr("UI_MENUE_NEUES_SPIEL_SICHER")
				return
			starten(-1)
		2:
			_unter_zeigen("laden")
		3:
			_unter_zeigen("optionen")
		4:
			_unter_zeigen("errungenschaften")
		5:
			get_tree().quit()


## Spiel beginnen: -1 = neues Spiel, sonst diesen Platz laden (der Startraum lädt ihn gleich).
func starten(platz: int) -> void:
	Spiel.start_platz = platz
	Telemetrie.ereignis("hauptmenue_start", {platz = platz})
	get_tree().change_scene_to_file(Spiel.STARTRAUM)


#region Unterseiten ################################################################################
func _unter_zeigen(art: String) -> void:
	_haupt.hide()
	if art == "optionen":
		_unter = OPTIONEN.new()
	elif art == "errungenschaften":
		_unter = ERRUNGENSCHAFTEN.new()
	else:
		_unter = SPIELSTAENDE.new()
		_unter.modus = art
		_unter.geladen_werden.connect(starten)
	_unter.zurueck.connect(_unter_schliessen)
	add_child(_unter)


func _unter_schliessen() -> void:
	if is_instance_valid(_unter):
		_unter.queue_free()
	_unter = null
	_haupt.show()
	texte_auffrischen(_haupt)   # Sprache kann in den Optionen gewechselt sein (R5-P-02)
	# Auf der Laden-Seite können Spielstände gelöscht worden sein: Fortsetzen neu bestimmen
	_neuester = Spielstand.neuester_platz()
	_knoepfe[0].disabled = _neuester < 0
	if _kanal == 0 and _neuester < 0:
		_kanal = 1
	_kanal_waehlen(_kanal, true)
	_knoepfe[_kanal].grab_focus.call_deferred()


func unter_offen() -> Control:
	return _unter if is_instance_valid(_unter) else null


#endregion

#region Epilepsie-Hinweis ##########################################################################
func _epilepsie_hinweis() -> void:
	_haupt.hide()
	_hinweis = Control.new()
	_hinweis.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(_hinweis)
	var p := S.panel(Vector2(80, 67), Vector2(480, 227))
	_hinweis.add_child(p)
	var titel := S.label(tr("UI_EPILEPSIE_TITEL"), 12, S.GELB)
	titel.position = Vector2(16, 8)
	p.add_child(titel)
	var text := S.label(tr("UI_EPILEPSIE"), 9)
	text.position = Vector2(16, 40)
	text.custom_minimum_size = Vector2(448, 0)
	text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	p.add_child(text)
	var ok := S.knopf(tr("UI_VERSTANDEN"))
	ok.position = Vector2(341, 181)
	ok.custom_minimum_size = Vector2(123, 0)
	ok.pressed.connect(_hinweis_schliessen)
	p.add_child(ok)
	ok.grab_focus.call_deferred()


func _hinweis_schliessen() -> void:
	Einstellungen.speichern()
	if is_instance_valid(_hinweis):
		_hinweis.queue_free()
	_hinweis = null
	_haupt.show()
	# Unter „Verstanden“ liegt „Beenden“: ein Doppelklick beendete das Spiel (GD-P-01). Kurz sperren.
	var sperre := Control.new()
	sperre.set_anchors_preset(Control.PRESET_FULL_RECT)
	sperre.mouse_filter = Control.MOUSE_FILTER_STOP
	add_child(sperre)
	get_tree().create_timer(0.6, true).timeout.connect(sperre.queue_free)
	_kanal_waehlen(0 if _neuester >= 0 else 1, true)


func hinweis_offen() -> bool:
	return is_instance_valid(_hinweis)


#endregion

func _unhandled_input(event: InputEvent) -> void:
	if is_instance_valid(_hinweis):
		return
	if is_instance_valid(_unter):
		if event.is_action_pressed("ui_cancel") or event.is_action_pressed("cq_pause"):
			get_viewport().set_input_as_handled()
			_unter_schliessen()
		return
	if event is InputEventKey and event.pressed and not event.echo:
		var i: int = event.keycode - KEY_1
		if i >= 0 and i < KANAELE.size() and not _knoepfe[i].disabled:
			get_viewport().set_input_as_handled()
			_knoepfe[i].grab_focus()
			_ausloesen(i)


## Texte mit gemerktem Schlüssel (Meta „schluessel“, davor „vorsatz“) neu übersetzen.
static func texte_auffrischen(wurzel: Node) -> void:
	for n in wurzel.find_children("*", "", true, false):
		if n.has_meta("schluessel") and "text" in n:
			n.text = str(n.get_meta("vorsatz", "")) + TranslationServer.translate(str(n.get_meta("schluessel")))
