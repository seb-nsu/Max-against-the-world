extends CQMinispiel
## Die Flusskarte am Steg (raetsel/welt-2.md, Fähre): das Kartenbild über den ganzen Bildschirm
## (Nil, Mündung ins Mittelmeer, Olympia, Syrakus auf Sizilien; Sebastian 5.12.),
## an jedem der drei Stege ein Knopf mit dem Namen. Der Steg, an dem die Fähre gerade liegt, ist
## ausgegraut und trägt ein Fähnchen. Unten rechts „Doch nicht“; Esc, Rechtsklick und B am
## Controller wirken genauso. Bedient wird mit Maus, Tastatur (Fokus) oder Controller (Knöpfe sind Ziele des
## Zeigers, skripte/controller.gd).
##
## Die Abfrage selbst steht in skripte/welt_2.gd (flusskarte()); im Testmodus und mit
## Spiel.vorgabe_auswahl bleibt es bei der Textauswahl, damit die Tests unverändert laufen.

const KARTE := preload("res://grafik/oberflaeche/flusskarte.png")
## Stegmitte im Kartenbild (640×360) je Steg-ID aus welt_2.gd (STEGE)
const STEG_PUNKT := {
	"nil_delta": Vector2(167, 118),
	"faehrsteg_olympia": Vector2(543, 128),
	"hafen_syrakus": Vector2(520, 266),
}
## Lage des Knopfs relativ zum Steg (oben links des Knopfs)
const KNOPF_VERSATZ := {
	"nil_delta": Vector2(-40, -40),
	"faehrsteg_olympia": Vector2(-60, 12),
	"hafen_syrakus": Vector2(-20, 18),
}
const KNOPF_GROESSE := Vector2(104, 20)
## Jahre je Abschnitt (Hinweis fürs Altern im Inventar, grafik/welt-2.md: „Jahreszahlen 112 und
## 25“): gestrichelte Route übers Wasser und die Zahl daneben. Nur, solange Max etwas mit Alter bei
## sich trägt (welt_2.gd, ALTERND); Werte aus welt_2.gd (JAHRE).
const ABSCHNITTE := [
	{
		von = "nil_delta",
		nach = "faehrsteg_olympia",
		pos = Vector2(300, 222),
		weg =
		[
			Vector2(162, 126),
			Vector2(132, 160),
			Vector2(122, 210),
			Vector2(150, 258),
			Vector2(225, 270),
			Vector2(300, 240),
			Vector2(370, 180),
			Vector2(460, 150),
			Vector2(536, 134)
		]
	},
	{
		von = "faehrsteg_olympia",
		nach = "hafen_syrakus",
		pos = Vector2(614, 176),
		weg =
		[
			Vector2(552, 134),
			Vector2(600, 158),
			Vector2(618, 215),
			Vector2(612, 268),
			Vector2(580, 296),
			Vector2(538, 292),
			Vector2(524, 274)
		]
	},
]
const STRICH := 4.0
const LUECKE := 3.0

## Gewählter Index in der Liste der Ziele, -1 = doch nicht
signal gewaehlt(index: int)

var _knoepfe: Array[Button] = []
var _zurueck: Button
var _hier := ""
var _zeit := 0.0
var _marke: Control
var _routen: Control
var _wege: Array = []


## Karte aufbauen. stege: alle Stege in Reihenfolge, hier: der aktuelle. Die Ziele sind die Stege
## ohne hier, in derselben Reihenfolge wie in welt_2.gd.
func zeigen(stege: Array, hier: String, jahre := {}) -> void:
	_hier = hier
	var bild := TextureRect.new()
	bild.texture = KARTE
	bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	bild.mouse_filter = Control.MOUSE_FILTER_IGNORE
	bild.position = Vector2.ZERO
	add_child(bild)
	var kopf := STIL.panel(Vector2(4, 4), Vector2(250, 24))
	kopf.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(kopf)
	var titel := STIL.label(tr("UI_W2_FLUSSKARTE_TITEL"), 9, STIL.GELB)
	titel.position = Vector2(6, 2)
	kopf.add_child(titel)
	var hilfe := STIL.label(tr("UI_W2_FLUSSKARTE_HILFE"), 7, STIL.GRAU)
	hilfe.position = Vector2(6, 13)
	kopf.add_child(hilfe)
	# Jahre je Abschnitt: gestrichelte Route, darüber die Zahl
	_routen = Control.new()
	_routen.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_routen.size = Vector2(640, 360)
	_routen.draw.connect(_routen_zeichnen)
	add_child(_routen)
	for a in ABSCHNITTE:
		if not (jahre.has(a.von) and jahre.has(a.nach)):
			continue
		_wege.append(a.weg)
		var j := absi(int(jahre[a.nach]) - int(jahre[a.von]))
		var l := STIL.label(tr("UI_W2_FLUSSKARTE_JAHRE") % j, 8, Color.WHITE)
		l.add_theme_color_override("font_outline_color", STIL.DUNKEL)
		l.add_theme_constant_override("outline_size", 3)
		add_child(l)
		l.reset_size()
		l.position = (a.pos - l.size / 2.0).round()
	# Fähnchen und Rahmen um den Steg, an dem die Fähre liegt
	_marke = Control.new()
	_marke.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_marke.size = Vector2(640, 360)
	_marke.draw.connect(_marke_zeichnen)
	add_child(_marke)
	for s in stege:
		var k := STIL.knopf(tr("UI_RAUM_" + str(s).to_upper()), 8)
		add_child(k)  # erst im Baum gilt die Schrift des Themas
		k.position = STEG_PUNKT[s] + KNOPF_VERSATZ[s]
		k.size = KNOPF_GROESSE
		if s == hier:
			k.disabled = true
			k.focus_mode = Control.FOCUS_NONE
			k.tooltip_text = tr("UI_W2_FLUSSKARTE_HIER")
		else:
			var index := _knoepfe.size()
			k.pressed.connect(func(): gewaehlt.emit(index))
			_knoepfe.append(k)
	_zurueck = STIL.knopf(tr("UI_W2_DOCH_NICHT"), 8)
	add_child(_zurueck)
	_zurueck.position = Vector2(530, 334)
	_zurueck.size = Vector2(104, 20)
	_zurueck.pressed.connect(func(): gewaehlt.emit(-1))
	# Tastatur und Controller: Fokus der Reihe nach durch die Ziele und „Doch nicht“
	var reihe: Array[Button] = _knoepfe.duplicate()
	reihe.append(_zurueck)
	for i in reihe.size():
		var naechster := reihe[(i + 1) % reihe.size()]
		var voriger := reihe[(i - 1 + reihe.size()) % reihe.size()]
		for seite in [SIDE_RIGHT, SIDE_BOTTOM]:
			reihe[i].set_focus_neighbor(seite, reihe[i].get_path_to(naechster))
		for seite in [SIDE_LEFT, SIDE_TOP]:
			reihe[i].set_focus_neighbor(seite, reihe[i].get_path_to(voriger))
		reihe[i].focus_next = reihe[i].get_path_to(naechster)
		reihe[i].focus_previous = reihe[i].get_path_to(voriger)
	if not Spiel.testmodus and not _knoepfe.is_empty():
		_knoepfe[0].grab_focus.call_deferred()


## Wartet auf einen Klick und liefert den Index in den Zielen oder -1.
func wahl() -> int:
	return await gewaehlt


func _process(delta: float) -> void:
	_zeit += delta
	if is_instance_valid(_marke):
		_marke.queue_redraw()
	if is_instance_valid(_routen) and not _wege.is_empty():
		_routen.queue_redraw()


## Rechtsklick und Esc vor allem anderen (sonst öffnete Esc das Pausemenü), wie in
## code_sicht_wahl.gd. B am Controller kommt als Rechtsklick (controller.gd).
func _input(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_RIGHT:
		get_viewport().set_input_as_handled()
		if event.pressed:
			gewaehlt.emit(-1)
	elif (
		event is InputEventKey
		and event.pressed
		and not event.echo
		and (event.is_action("ui_cancel") or event.is_action("cq_pause"))
	):
		get_viewport().set_input_as_handled()
		gewaehlt.emit(-1)


## Gestrichelte Linien entlang der Wege; die Striche wandern langsam flussabwärts.
func _routen_zeichnen() -> void:
	var versatz := fmod(_zeit * 6.0, STRICH + LUECKE)
	for weg: Array in _wege:
		for farbe_breite in [[STIL.DUNKEL, 3.0], [Color.WHITE, 1.0]]:
			var lauf := -versatz
			for i in weg.size() - 1:
				var a: Vector2 = weg[i]
				var b: Vector2 = weg[i + 1]
				var laenge := a.distance_to(b)
				var richtung := (b - a) / laenge
				var t := lauf
				while t < laenge:
					var s0 := maxf(t, 0.0)
					var s1 := minf(t + STRICH, laenge)
					if s1 > s0:
						_routen.draw_line(
							(a + richtung * s0).round(),
							(a + richtung * s1).round(),
							farbe_breite[0],
							farbe_breite[1]
						)
					t += STRICH + LUECKE
				lauf = t - laenge


func _marke_zeichnen() -> void:
	if not STEG_PUNKT.has(_hier):
		return
	var p: Vector2 = STEG_PUNKT[_hier]
	# Fähnchen über dem Steg, wippt leicht
	var wipp := roundf(sin(_zeit * 3.0) * 1.0)
	var fuss := p + Vector2(0, -4)
	_marke.draw_line(fuss, fuss + Vector2(0, -18 + wipp), STIL.DUNKEL, 1.0)
	_marke.draw_colored_polygon(
		PackedVector2Array(
			[
				fuss + Vector2(1, -18 + wipp),
				fuss + Vector2(10, -15 + wipp),
				fuss + Vector2(1, -12 + wipp)
			]
		),
		STIL.ORANGE
	)
	# pulsierender Ring um den Steg
	var r := 9.0 + 2.0 * (0.5 + 0.5 * sin(_zeit * 4.0))
	_marke.draw_arc(p, r, 0.0, TAU, 24, STIL.GELB, 1.0)
