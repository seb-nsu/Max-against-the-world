class_name CQSenderbild
extends CanvasLayer
## Bildschirm-Einblendung (grafik/02-prolog-und-finale.md, „Bildschirm-Einblendungen“): Was der
## Zapp-O-Mat zeigt, während jemand durch den Bildschirm spricht oder Max hinsieht. Die 160×120-Fassung
## aus grafik/einblendungen/ in 1,5facher Größe in einem dunklen Bildschirmrahmen links oben, unter den
## Porträts. Zwei Bilder laufen als Schleife. Nimmt keine Klicks an. „gross“: Blick auf den Bildschirm in der Bildmitte,
## der Raum dahinter wird dunkel; darunter ist Platz für den Text (Toadi im Abspann, R6-FI-09).

const ORDNER := "res://grafik/einblendungen/%s.png"
const SKALA := 1.5
const LAGE := Vector2(14, 58)
const LAGE_GROSS := Vector2(200, 52)
const RAHMEN := 5

var _bilder: Array[Texture2D] = []
var _bild: TextureRect
var _takt := 0.0
var _nr := 0
var ms := 600.0


static func vorhanden(name: String) -> bool:
	return ResourceLoader.exists(ORDNER % name)


func _init(namen: Array, takt_ms := 600.0, gross := false) -> void:
	layer = 11
	if gross:
		layer = 40
		var dunkel := ColorRect.new()
		dunkel.color = Color(Color("181425"), 0.72)
		dunkel.size = Vector2(640, 360)
		dunkel.mouse_filter = Control.MOUSE_FILTER_IGNORE
		add_child(dunkel)
	var lage := LAGE_GROSS if gross else LAGE
	ms = takt_ms
	for n in namen:
		if vorhanden(String(n)):
			_bilder.append(load(ORDNER % n))
	var groesse := Vector2(160, 120) * SKALA
	var rahmen := ColorRect.new()
	rahmen.color = Color("2a1f1a")
	rahmen.position = lage - Vector2(RAHMEN, RAHMEN)
	rahmen.size = groesse + Vector2(RAHMEN, RAHMEN) * 2
	rahmen.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(rahmen)
	_bild = TextureRect.new()
	_bild.position = lage
	_bild.size = groesse
	_bild.stretch_mode = TextureRect.STRETCH_SCALE
	_bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_bild.mouse_filter = Control.MOUSE_FILTER_IGNORE
	if not _bilder.is_empty():
		_bild.texture = _bilder[0]
	add_child(_bild)


func leer() -> bool:
	return _bilder.is_empty()


func _process(delta: float) -> void:
	if _bilder.size() < 2:
		return
	_takt += delta * 1000.0
	if _takt >= ms:
		_takt = 0.0
		_nr = (_nr + 1) % _bilder.size()
		_bild.texture = _bilder[_nr]
