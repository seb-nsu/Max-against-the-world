extends CanvasLayer
## Steuerungshilfe zu Spielbeginn (UX-Review 27.11., U5; Sebastian, 03.12.2026): Nach dem Einstieg
## im Wohnzimmer zeigt eine Tafel die wichtigsten Eingaben, mit Maus und Tastatur oder, wenn
## zuletzt ein Controller benutzt wurde, mit dem Gamepad. „Nicht mehr zeigen“ schaltet sie ab; in
## den Optionen (Reiter Spiel) lässt sie sich wieder einschalten (Einstellung „steuerung_hinweis“).
## Texte in docs/uebersetzung/ui.csv, UI_STEUERHILFE_*. Die Tasten für Hotspots und Pausemenü
## kommen aus der aktuellen Belegung.
##
## Aufruf: await STEUERUNG_HINWEIS.zeigen(self) aus dem Raum; kehrt zurück, wenn die Tafel zu ist.

signal geschlossen

const S := preload("res://oberflaeche/menue_stil.gd")
const OPTIONEN := preload("res://oberflaeche/optionen.gd")

## Ebene ab 20: Der Controller bedient die Tafel wie ein Menü über den Fokus (controller.gd)
const EBENE := 20

var gamepad := false
var _nicht_mehr: CheckButton
var _los: Button


## Zeigt die Tafel, wenn die Einstellung an ist und kein Test läuft; wartet, bis sie zu ist.
static func zeigen(eltern: Node) -> void:
	if Spiel.testmodus or not bool(Einstellungen.wert("steuerung_hinweis")):
		return
	var tafel = load("res://oberflaeche/steuerung_hinweis.gd").new()
	tafel.gamepad = Controller.aktiv
	eltern.add_child(tafel)
	await tafel.geschlossen


func _ready() -> void:
	layer = EBENE
	process_mode = Node.PROCESS_MODE_ALWAYS
	var fang := Control.new()
	fang.set_anchors_preset(Control.PRESET_FULL_RECT)
	fang.mouse_filter = Control.MOUSE_FILTER_STOP   # Raum und Leiste bleiben ruhig
	add_child(fang)
	var dunkel := ColorRect.new()
	dunkel.color = Color(0, 0, 0, 0.45)
	dunkel.set_anchors_preset(Control.PRESET_FULL_RECT)
	dunkel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	fang.add_child(dunkel)
	var p := S.panel(Vector2(70, 64), Vector2(500, 232))
	fang.add_child(p)
	var spalte := VBoxContainer.new()
	spalte.position = Vector2(16, 8)
	spalte.size = Vector2(468, 216)
	spalte.add_theme_constant_override("separation", 6)
	p.add_child(spalte)
	spalte.add_child(S.label(tr("UI_STEUERHILFE_TITEL"), 12, S.GELB))
	var tabelle := GridContainer.new()
	tabelle.columns = 2
	tabelle.size_flags_vertical = Control.SIZE_EXPAND_FILL
	tabelle.add_theme_constant_override("h_separation", 14)
	tabelle.add_theme_constant_override("v_separation", 2)
	spalte.add_child(tabelle)
	for zeile in zeilen():
		tabelle.add_child(S.label(zeile[0], 9, S.ORANGE))
		tabelle.add_child(S.label(zeile[1], 9))
	var fuss := HBoxContainer.new()
	spalte.add_child(fuss)
	_nicht_mehr = CheckButton.new()
	_nicht_mehr.text = tr("UI_STEUERHILFE_NICHT_MEHR")
	_nicht_mehr.theme = S.thema()
	_nicht_mehr.add_theme_font_size_override("font_size", Einstellungen.schrift(9))
	_nicht_mehr.add_theme_stylebox_override("normal", StyleBoxEmpty.new())
	_nicht_mehr.add_theme_stylebox_override("hover", StyleBoxEmpty.new())
	_nicht_mehr.add_theme_stylebox_override("pressed", StyleBoxEmpty.new())
	fuss.add_child(_nicht_mehr)
	var luecke := Control.new()
	luecke.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	fuss.add_child(luecke)
	_los = S.knopf(tr("UI_STEUERHILFE_LOS"))
	_los.custom_minimum_size = Vector2(120, 0)
	_los.pressed.connect(schliessen)
	fuss.add_child(_los)
	_los.focus_neighbor_left = _los.get_path_to(_nicht_mehr)
	_nicht_mehr.focus_neighbor_right = _nicht_mehr.get_path_to(_los)
	_los.grab_focus.call_deferred()
	Telemetrie.ereignis("steuerhilfe_gezeigt", {gamepad = gamepad})


## [Eingabe, Wirkung] je Zeile, in der Sprache des Spiels.
func zeilen() -> Array:
	if gamepad:
		return [
			[tr("UI_STEUERHILFE_PAD_STICK"), tr("UI_STEUERHILFE_ZEIGER")],
			[tr("UI_STEUERHILFE_PAD_KREUZ"), tr("UI_STEUERHILFE_SPRINGEN")],
			["A", tr("UI_STEUERHILFE_BENUTZEN")],
			["B", tr("UI_STEUERHILFE_ANSEHEN_PAD")],
			["X", tr("UI_STEUERHILFE_HOTSPOTS")],
			["Y", tr("UI_STEUERHILFE_PFOTE_PAD")],
			["Start", tr("UI_STEUERHILFE_PAUSE")],
		]
	return [
		[tr("UI_STEUERHILFE_LINKSKLICK"), tr("UI_STEUERHILFE_BENUTZEN")],
		[tr("UI_STEUERHILFE_RECHTSKLICK"), tr("UI_STEUERHILFE_ANSEHEN")],
		[tr("UI_STEUERHILFE_DOPPELKLICK"), tr("UI_STEUERHILFE_AUSGANG")],
		[tr("UI_STEUERHILFE_GEGENSTAND"), tr("UI_STEUERHILFE_ZIEL")],
		[_taste("cq_hotspots_zeigen"), tr("UI_STEUERHILFE_HOTSPOTS")],
		[tr("UI_STEUERHILFE_PFOTE"), tr("UI_STEUERHILFE_HILFE")],
		[_taste("cq_pause"), tr("UI_STEUERHILFE_PAUSE")],
	]


func _taste(aktion: String) -> String:
	var t := Einstellungen.taste(aktion)
	return OPTIONEN.tasten_text(OS.get_keycode_string(t)) if t != 0 else "–"


func schliessen() -> void:
	if _nicht_mehr.button_pressed:
		Einstellungen.setze("steuerung_hinweis", false)
	Telemetrie.ereignis("steuerhilfe_zu", {nicht_mehr = _nicht_mehr.button_pressed})
	geschlossen.emit()
	queue_free()


## Esc und „Text weiter“ schließen die Tafel auch (Esc öffnet sonst das Pausemenü darüber).
func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("cq_pause") or event.is_action_pressed("cq_text_weiter"):
		get_viewport().set_input_as_handled()
		schliessen()
