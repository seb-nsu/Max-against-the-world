extends CQMinispiel
## Sortier-Bildschirm der Comic-Panels (raetsel/welt-4.md, Rätsel 11d; Bilder W4-G05 aus
## tools/nacharbeit/comic_panels.py). Oben liegen die vier Panels gemischt, unten vier leere Plätze.
## Ein Klick auf ein Panel legt es auf den nächsten freien Platz; ein Klick auf einen belegten Platz
## nimmt dieses Panel und alle dahinter zurück. Liegen alle vier, prüft das Spiel die Folge
## (welt_4.gd, ansehen_comic_panels). „Zurück“ bricht ab. Bedienung mit Maus, Tastatur oder
## Controller (Panels und Plätze sind Knöpfe).
##
## Im Testmodus wählt reihe() wie früher über Spiel.auswahl() aus den noch liegenden Panels, damit
## die Vorgaben der Tests (Index in der Restliste) gleich bleiben.

const BILDER := preload("res://grafik/ambiente/w4_comic_panels.png")
const FENSTER := Rect2(80, 30, 480, 300)
const GROESSE := Vector2(100, 96)
const ABSTAND := 12.0
const OBEN := 24.0
const UNTEN := 140.0

var _fenster: Panel
var _namen: Array = []
var _stapel: Array[Button] = []     # oben, Index = Panel (Ausgangsreihenfolge)
var _plaetze: Array[Button] = []    # unten, Index = Platz
var _gelegt: Array = []             # Panel-Indizes in der gelegten Folge


## namen: die Panels in richtiger Reihenfolge (ihre Bilder stehen so im Streifen).
func zeigen(namen: Array) -> void:
	_namen = namen
	_fenster = STIL.panel(FENSTER.position, FENSTER.size)
	add_child(_fenster)
	var titel := STIL.label(tr("UI_OBJ_COMIC_PANELS"), 9, STIL.GELB)
	titel.position = Vector2(8, 1)
	_fenster.add_child(titel)
	var links := (FENSTER.size.x - 4 * GROESSE.x - 3 * ABSTAND) / 2.0
	var misch: Array = Spiel.mischreihe(namen)
	for i in namen.size():
		var k := _knopf()
		k.icon = _bild(i)
		k.tooltip_text = tr("UI_OBJ_" + str(namen[i]).to_upper())
		k.position = Vector2(links + misch.find(i) * (GROESSE.x + ABSTAND), OBEN)
		k.pressed.connect(_panel_geklickt.bind(i))
		_stapel.append(k)
	for p in namen.size():
		var k := _knopf()
		k.text = str(p + 1)
		k.position = Vector2(links + p * (GROESSE.x + ABSTAND), UNTEN)
		k.pressed.connect(_platz_geklickt.bind(p))
		_plaetze.append(k)
	var ab := STIL.knopf(tr("UI_MENUE_ZURUECK"), 9)
	ab.pressed.connect(zug_melden.bind(["ab"]))
	ab.position = Vector2(185, 256)
	ab.size = Vector2(110, 22)
	_fenster.add_child(ab)
	_auffrischen()
	var erster := _stapel[misch[0]] if not misch.is_empty() else null
	if erster:
		erster.grab_focus.call_deferred()


## Die gelegte Folge als Indizes in namen, oder [] bei „Zurück“.
func reihe() -> Array:
	if automatik():
		var rest: Array = range(_namen.size())
		var folge := []
		while not rest.is_empty():
			var w := await Spiel.auswahl(rest.map(func(i): return "UI_OBJ_" + str(_namen[i]).to_upper()))
			if w < 0:
				return []
			folge.append(rest[w])
			rest.remove_at(w)
		return folge
	while _gelegt.size() < _namen.size():
		var z := await zug()
		match z[0]:
			"ab":
				return []
			"legen":
				_gelegt.append(int(z[1]))
				Klang.geraeusch("ui_klick")
				_auffrischen()
				_einrasten(_plaetze[_gelegt.size() - 1])
			"zurueck":
				_gelegt.resize(int(z[1]))
				Klang.geraeusch("ui_klick")
				_auffrischen()
	await pause(0.5)
	return _gelegt.duplicate()


func _knopf() -> Button:
	var k := Button.new()
	k.focus_mode = Control.FOCUS_ALL
	k.size = GROESSE
	k.expand_icon = true
	k.icon_alignment = HORIZONTAL_ALIGNMENT_CENTER
	k.add_theme_constant_override("icon_max_width", int(GROESSE.x))
	_fenster.add_child(k)
	return k


func _bild(i: int) -> AtlasTexture:
	var t := AtlasTexture.new()
	t.atlas = BILDER
	t.region = Rect2(i * GROESSE.x, 0, GROESSE.x, GROESSE.y)
	return t


func _panel_geklickt(i: int) -> void:
	if i in _gelegt:
		return
	zug_melden(["legen", i])


func _platz_geklickt(p: int) -> void:
	if p < _gelegt.size():
		zug_melden(["zurueck", p])


## Ein gelegtes Panel federt auf seinen Platz (wie die Balken, W4-B49).
func _einrasten(k: Button) -> void:
	var ziel := k.position
	k.position = ziel + Vector2(0, -10)
	var t := k.create_tween()
	t.tween_property(k, "position", ziel, 0.3).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


func _auffrischen() -> void:
	for i in _stapel.size():
		var weg: bool = i in _gelegt
		_stapel[i].icon = null if weg else _bild(i)
		_stapel[i].disabled = weg
		_stil(_stapel[i], STIL.DUNKEL)
	for p in _plaetze.size():
		var belegt := p < _gelegt.size()
		_plaetze[p].icon = _bild(int(_gelegt[p])) if belegt else null
		_plaetze[p].text = "" if belegt else str(p + 1)
		_stil(_plaetze[p], STIL.DUNKEL if belegt else STIL.DUNKEL.darkened(0.3))


func _stil(k: Button, farbe: Color) -> void:
	k.add_theme_stylebox_override("normal", STIL.flaeche(farbe, STIL.RAND, 2))
	k.add_theme_stylebox_override("hover", STIL.flaeche(farbe, STIL.GELB, 2))
	k.add_theme_stylebox_override("focus", STIL.flaeche(farbe, STIL.GELB, 2))
	k.add_theme_stylebox_override("pressed", STIL.flaeche(farbe, STIL.ORANGE, 2))
	k.add_theme_stylebox_override("disabled", STIL.flaeche(farbe.darkened(0.3), STIL.RAND, 2))
