extends "hover_text.gd"
## Objektname unter dem Zeiger, gelb mit dunklem Rand (05-spielsysteme.md, Bildschirmaufbau).
## Bleibt am Bildrand, damit lange Namen nicht abgeschnitten werden.

const GELB := Color("fee761")
const ABSTAND := Vector2(0, 14)        # unter der Zeigerspitze, in Spielpixeln
const BREITE := 200.0


func _ready() -> void:
	super()
	label.set_anchors_preset(Control.PRESET_TOP_LEFT)
	label.size = Vector2(BREITE, 14)
	label.add_theme_color_override(&"default_color", GELB)
	_schrift()
	Einstellungen.geaendert.connect(func(k): if k == "grosse_schrift": _schrift())


func _schrift() -> void:
	label.add_theme_font_size_override(&"normal_font_size", Einstellungen.schrift(10))


func _process(_delta: float) -> void:
	if not visible or label.text.is_empty():
		return
	var flaeche := get_viewport_rect().size
	var p := get_viewport().get_mouse_position() + ABSTAND
	p.x = clampf(p.x - BREITE / 2.0, 0.0, flaeche.x - BREITE)
	p.y = minf(p.y, flaeche.y - label.size.y - 2.0)
	label.position = p


# Review 21.11., GD-P-02 / R5-W1-35: Popochius Zeigertext mit Gegenstand in der Hand ist ein fest
# englischer Satz „Use A with B“ aus zwei Textschlüsseln, den die Übersetzung nicht findet. Hier
# werden beide Namen einzeln übersetzt und in den Satz UI_BENUTZEN_MIT gesetzt.
func _show_text(txt := "") -> void:
	super(zeigertext(txt))


static func zeigertext(txt: String) -> String:
	if not txt.begins_with("Use ") or not txt.contains(" with "):
		return txt
	var teile := txt.substr(4).split(" with ", false, 1)
	if teile.size() != 2:
		return txt
	# Ganzer Satz aus der Texttabelle (Sebastian, 03.12.2026): UI_BENUTZEN_MIT mit {a} und {b}
	var muster := String(TranslationServer.translate("UI_BENUTZEN_MIT"))
	if muster == "UI_BENUTZEN_MIT":
		muster = "{a} » {b}"
	return muster.format({a = String(TranslationServer.translate(teile[0])),
		b = String(TranslationServer.translate(teile[1]))})
