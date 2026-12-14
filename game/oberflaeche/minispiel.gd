class_name CQMinispiel
extends CanvasLayer
## Gemeinsamer Rahmen der Minispiele (05-spielsysteme.md, Nachsicht bei Minispielen). Die Regeln
## stehen ohne Oberfläche in skripte/minispiele/, die Spielflächen erben von hier:
## minispiel_ringen.gd, minispiel_hebel.gd, minispiel_tanz.gd.
##
## Eigene Überlagerung auf Ebene 9 wie die Reisetasche: Popochius Sprechblasen (Ebene 10) bleiben
## darüber sichtbar. Die Regeln des Abschnitts führen den Ablauf und fragen die Spielfläche mit
## zug() nach dem nächsten Zug des Spielers; Knöpfe melden ihn mit zug_melden(). Bedient wird mit
## Maus, Tastatur oder Controller (Knöpfe sind Ziele des Zeigers, skripte/controller.gd).
##
## Tests: Im Testmodus kommen die Züge aus Spiel.vorgabe_auswahl (automatik()). Mit
## Spiel.minispiel_von_hand wartet die Spielfläche auch im Testmodus auf echte Knöpfe
## (tests/minispiele.gd drückt sie).

signal zug_gemacht(zug: Array)

const STIL := preload("res://oberflaeche/menue_stil.gd")
## Platzhalter-Figuren wie in den Graubox-Räumen (tools/godot_raeume.py)
const FIGUR := Color("8b8b8b")
const FIGUR_RAND := Color("262b44")
const PIXEL_FARBE := Color("3a7d74")

## Wartet die Spielfläche gerade auf einen Zug?
var wartet := false
var _blasen := {}


func _ready() -> void:
	layer = 9
	# Fängt Klicks neben den Knöpfen ab, damit Max im Raum dahinter nicht losläuft
	var sperre := Control.new()
	sperre.set_anchors_preset(Control.PRESET_FULL_RECT)
	sperre.mouse_filter = Control.MOUSE_FILTER_STOP
	add_child(sperre)
	get_tree().process_frame.connect(_zeiger_halten)


## Prüffund 796: Über der Spielfläche zeigte der Zeiger die Symbole der Raum-Hotspots dahinter
## (Auge und Sprechblase über der Fahne) oder die Sanduhr, während das Spiel auf einen Zug wartete.
## Solange ein Zug erwartet wird, gilt der Oberflächenzeiger, während einer Zeile die Sanduhr.
func _zeiger_halten() -> void:
	var z: Node = PopochiuUtils.cursor
	if not is_instance_valid(z) or not z.main_cursor.visible:
		return
	var soll := &"gui" if wartet else &"wait"
	if z.main_cursor.animation != soll:
		z.show_cursor(soll, true)


func _exit_tree() -> void:
	if get_tree().process_frame.is_connected(_zeiger_halten):
		get_tree().process_frame.disconnect(_zeiger_halten)
	blasen_zurueck()


## Züge aus den Vorgaben statt von Knöpfen (Testmodus ohne Spiel.minispiel_von_hand).
func automatik() -> bool:
	return Spiel.testmodus and not Spiel.minispiel_von_hand


## Wartet auf den nächsten Zug des Spielers (ein Knopf meldet ihn mit zug_melden()).
func zug() -> Array:
	wartet = true
	_wartet_geaendert()
	var z: Array = await zug_gemacht
	wartet = false
	_wartet_geaendert()
	return z


## Ein Knopf wurde gedrückt. Zählt nur, solange das Spiel auf einen Zug wartet (nicht während
## eine Zeile läuft).
func zug_melden(z: Array) -> void:
	if wartet:
		zug_gemacht.emit(z)


## Für die Spielflächen: Knöpfe an- oder ausgrauen, wenn sich wartet ändert.
func _wartet_geaendert() -> void:
	pass


## Kurze Pause für eine Bewegung; im Testmodus sofort weiter.
func pause(sekunden: float) -> void:
	if Spiel.testmodus:
		return
	await get_tree().create_timer(sekunden, true).timeout


## Sprechblase einer Figur an einen Punkt des Bildes legen, solange das Minispiel offen ist: Die
## Figur steht im Raum dahinter, gezeichnet wird sie auf der Spielfläche.
func blase(script_name: String, bildpunkt: Vector2) -> void:
	var c: PopochiuCharacter = C.get_character(script_name)
	if not is_instance_valid(c) or not c.is_inside_tree():
		return
	var welt: Vector2 = c.get_viewport().get_canvas_transform().affine_inverse() * bildpunkt
	c.dialog_pos_override = (welt - c.global_position) / c.scale
	_blasen[script_name] = c


func blasen_zurueck() -> void:
	for c in _blasen.values():
		if is_instance_valid(c):
			c.reset_dialog_pos_override()
	_blasen.clear()


## Schrift für gezeichneten Text (Namen der Platzhalter-Figuren)
static func schrift() -> Font:
	var thema := STIL.thema()
	if thema != null and thema.default_font != null:
		return thema.default_font
	return ThemeDB.fallback_font


## Platzhalter-Figur zeichnen: Kasten mit Kürzel, Füße bei fuss (Mitte unten).
static func figur_zeichnen(
	auf: CanvasItem,
	fuss: Vector2,
	groesse: Vector2,
	kuerzel: String,
	farbe := FIGUR,
	drehung := 0.0
) -> void:
	auf.draw_set_transform(fuss, drehung, Vector2.ONE)
	var r := Rect2(Vector2(-groesse.x / 2.0, -groesse.y), groesse)
	auf.draw_rect(r, farbe)
	auf.draw_rect(r, FIGUR_RAND, false, 1.0)
	auf.draw_string(
		schrift(),
		r.position + Vector2(2, 10),
		kuerzel,
		HORIZONTAL_ALIGNMENT_LEFT,
		-1,
		8,
		Color.WHITE
	)
	auf.draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)


## Gemalte Figuren statt Platzhalter-Kästen (Prüffund 794, Sebastian 12.12.): Bogen und Bewegungen
## aus grafik/figuren/<id>.png und daten/figuren/<id>.json, Bild für Bild wie im Raum.
static var _figuren := {}


static func _figur_daten(id: String) -> Dictionary:
	if _figuren.has(id):
		return _figuren[id]
	var d := {}
	var bild := "res://grafik/figuren/%s.png" % id
	var daten := "res://daten/figuren/%s.json" % id
	if ResourceLoader.exists(bild) and FileAccess.file_exists(daten):
		var j = JSON.parse_string(FileAccess.get_file_as_string(daten))
		if j is Dictionary:
			var tex: Texture2D = load(bild)
			var w := int(j.bild[0])
			d = {
				"tex": tex,
				"w": w,
				"h": int(j.bild[1]),
				"spalten": int(j.get("spalten", tex.get_width() / w)),
				"anim": j.animationen,
				"unten": {},
			}
	_figuren[id] = d
	return d


## Abstand der Füße zur Unterkante und Mitte der Figur in Bild k (aus den gemalten Pixeln)
static func _figur_lage(d: Dictionary, k: int) -> Vector2:
	if d.unten.has(k):
		return d.unten[k]
	var lage := Vector2(0, 0)
	if not d.has("img"):
		var img: Image = d.tex.get_image()
		if img and img.is_compressed():
			img.decompress()
		d["img"] = img
	var img: Image = d.img
	if img:
		var x0: int = (k % d.spalten) * d.w
		var y0: int = (k / d.spalten) * d.h
		var r := img.get_region(Rect2i(x0, y0, d.w, d.h)).get_used_rect()
		if r.size.x > 0:
			lage = Vector2(r.position.x + r.size.x / 2.0 - d.w / 2.0, d.h - r.end.y)
	d.unten[k] = lage
	return lage


## Figur zeichnen: Füße bei fuss, Höhe des Bildes hoehe Pixel. nr zählt durch die Bilder der
## Bewegung (wird umgebrochen). Ohne Bogen fällt sie auf den Platzhalter-Kasten zurück.
static func figur_bild(
	auf: CanvasItem,
	fuss: Vector2,
	id: String,
	bewegung: String,
	nr: int,
	hoehe: float,
	spiegeln := false,
	drehung := 0.0,
	farbe := Color.WHITE
) -> void:
	var d := _figur_daten(id)
	if d.is_empty():
		figur_zeichnen(auf, fuss, Vector2(hoehe * 0.45, hoehe), id.left(3).to_upper())
		return
	var a: Dictionary = d.anim.get(bewegung, d.anim.get("idle", {}))
	var n := int(a.get("bilder", 1))
	var i := posmod(nr, n)
	if a.has("folge"):
		var f: Array = a.folge
		i = int(f[posmod(nr, f.size())])
	var k := int(a.get("von", 0)) + i
	var s := hoehe / float(d.h)
	var lage := _figur_lage(d, k)
	var quelle := Rect2((k % d.spalten) * d.w, (k / d.spalten) * d.h, d.w, d.h)
	auf.draw_set_transform(fuss, drehung, Vector2(-s if spiegeln else s, s))
	auf.draw_texture_rect_region(
		d.tex, Rect2(Vector2(-d.w / 2.0 - lage.x, -d.h + lage.y), Vector2(d.w, d.h)), quelle, farbe
	)
	auf.draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)


## Laufendes Bild einer Bewegung nach der Uhr (für Figuren, die im Minispiel stehen und atmen)
static func takt(id: String, bewegung: String) -> int:
	var d := _figur_daten(id)
	var ms := 160.0
	if not d.is_empty():
		ms = float(d.anim.get(bewegung, d.anim.get("idle", {})).get("ms", 160))
	return int(Time.get_ticks_msec() / maxf(ms, 40.0))


## Ausschnitt eines Raumbildes als Hintergrund der Spielfläche
static func hintergrund(auf: CanvasItem, bild: Texture2D, quelle: Rect2, ziel: Rect2) -> void:
	if bild:
		auf.draw_texture_rect_region(bild, ziel, quelle)


## Weicher Schatten unter einer Figur (sie steht auf dem Boden statt darüber zu schweben)
static func schatten(auf: CanvasItem, fuss: Vector2, breite: float, staerke := 0.35) -> void:
	auf.draw_set_transform(fuss, 0.0, Vector2(1.0, 0.28))
	auf.draw_circle(Vector2.ZERO, breite / 2.0, Color(0.05, 0.03, 0.1, staerke))
	auf.draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)


## Bildfüllende Szene hinter der Bedienleiste (Sebastian 12.12.: kein kleines Fenster, sondern
## das normale Bild). Liegt unter allen Knöpfen und fängt keine Klicks.
func szene_anlegen(zeichnen: Callable) -> Control:
	var s := Control.new()
	s.position = Vector2.ZERO
	s.size = Vector2(640, 360)
	s.clip_contents = true
	s.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	s.mouse_filter = Control.MOUSE_FILTER_IGNORE
	s.draw.connect(zeichnen)
	add_child(s)
	return s


## Leiste wie die Gesprächsauswahl des Spiels: dunkles Band ohne Rahmen über die ganze Breite
## (Sebastian 12.12.: die Menüs der Minispiele wirkten wie ein eigenes Programm).
static func leiste(pos: Vector2, groesse: Vector2) -> Panel:
	var p := STIL.panel(pos, groesse)
	var s := STIL.flaeche(STIL.DUNKEL, STIL.DUNKEL, 0)
	p.add_theme_stylebox_override("panel", s)
	return p


## Knopf als Textzeile wie eine Gesprächsoption: weiße Schrift ohne Kasten, gelb unter dem Zeiger
## oder mit Fokus, eingerastet orange (Winkel), gesperrt grau.
static func textknopf(text: String, groesse := 10) -> Button:
	var k := STIL.knopf(text, groesse)
	var leer := StyleBoxEmpty.new()
	leer.content_margin_left = 2
	leer.content_margin_right = 2
	for zustand in ["normal", "hover", "focus", "pressed", "disabled", "hover_pressed"]:
		k.add_theme_stylebox_override(zustand, leer)
	k.add_theme_color_override("font_color", Color.WHITE)
	k.add_theme_color_override("font_pressed_color", STIL.ORANGE)
	k.add_theme_color_override("font_hover_pressed_color", STIL.ORANGE)
	k.add_theme_color_override("font_disabled_color", STIL.HOVER)
	return k
