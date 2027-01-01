class_name CQW1Ei
extends Object
## Smaugi schiebt das Drachenei mit dem Federwedel vor („Nimm das Ei. Es war nie meins.“, W1_SMAU_SMA_0620;
## Sebastians GIF vom 01.01.2027). Die Figur hat das Ei nicht im Blatt: Es ist ein eigenes Bild und folgt den
## Bildern der Bewegung, damit es danach liegen bleibt, bis Max es einsteckt. Vorher legt Smaugi den Wedel weg, holt
## das Ei mit der Pfote hinter sich hervor und stellt es auf den Boden („ei_holen“, dort ist es noch im Blatt).

const BILD := "res://grafik/props/w1_smaugi_ei.png"
const GESTE := "ei_vorschieben"
const HOLEN := "ei_holen"
## Ab diesem Bild der Bewegung: [Ausschnitt im Blatt des Eis, Abstand vor Smaugis Fußpunkt]
const WEG := {
	0: [0, 138.0],
	8: [0, 140.0],
	9: [1, 142.0],
	10: [2, 146.0],
	11: [3, 150.0],
	12: [4, 154.0],
	13: [5, 157.0],
	14: [5, 158.0],
	15: [5, 159.0]
}
const BODEN := -5.0
const PLATZ_FUER_MAX := 236.0  # so weit tritt Max zurück, damit das Ei zwischen den beiden Platz hat

static var _ei: Sprite2D = null


static func _smaugi() -> CQFigur:
	var f := C.get_character("Smaugi") as CQFigur
	return f if f and f.is_inside_tree() and f.hat_animation(GESTE) else null


static func _setzen(f: CQFigur, abstand: float) -> void:
	var richtung := -1.0 if (f.get_node("Sprite2D") as Sprite2D).flip_h else 1.0
	_ei.position = f.position + Vector2(richtung * abstand, BODEN) * absf(f.scale.y)


## Vor dem Satz: Das Ei kommt hinter Smaugi hervor.
static func holen() -> void:
	var f := _smaugi()
	weg()
	if CQFigur.gesten_aus() or f == null:
		return
	await _max_macht_platz(f)
	_ei = Sprite2D.new()
	_ei.name = "SmaugiEi"
	_ei.texture = load(BILD)
	_ei.hframes = 6
	_ei.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_ei.offset = Vector2(0, -23)
	_ei.scale = Vector2.ONE * absf(f.scale.y)
	_ei.flip_h = (f.get_node("Sprite2D") as Sprite2D).flip_h
	_ei.modulate = R.current.aktuelles_licht()
	f.get_parent().add_child(_ei)
	f.get_parent().move_child(_ei, f.get_index())
	_ei.z_index = f.z_index
	_setzen(f, WEG[0][1])
	_ei.visible = false
	var ei := _ei
	await f.geste(HOLEN)
	if CQFigur.gesten_aus() or not is_instance_valid(ei) or ei != _ei or not is_instance_valid(f):
		return
	_ei.visible = true  # steht genau dort, wo das Blatt es abgestellt hat
	var sp := f.get_node("Sprite2D") as Sprite2D
	sp.frame_changed.connect(_mitgehen.bind(f, sp, _ei))


static func _max_macht_platz(f: CQFigur) -> void:
	var mx := C.Max as CQFigur
	var richtung := -1.0 if (f.get_node("Sprite2D") as Sprite2D).flip_h else 1.0
	var x := f.position.x + richtung * PLATZ_FUER_MAX * absf(f.scale.y)
	if not mx.is_inside_tree() or (mx.position.x - x) * richtung >= 0.0:
		return
	await mx.walk_to(Vector2(x, mx.position.y))
	mx.schauen_zu(f.position.x)


static func _mitgehen(f: CQFigur, sp: Sprite2D, ei: Sprite2D) -> void:
	if ei != _ei or not is_instance_valid(ei) or not is_instance_valid(f):
		return
	var nr := sp.frame - f.sheet_bild(GESTE, 0)
	if nr < 1 or nr > 15:
		return
	var stand: Array = WEG[0]
	for ab in WEG:
		if nr >= ab:
			stand = WEG[ab]
	if stand[0] < ei.frame:
		return  # Smaugi richtet sich auf, das Ei bleibt liegen
	ei.frame = stand[0]
	_setzen(f, stand[1])


static func weg() -> void:
	if is_instance_valid(_ei):
		_ei.queue_free()
	_ei = null
