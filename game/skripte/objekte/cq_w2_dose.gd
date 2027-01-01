class_name CQW2Dose
extends Object
## Die leere Thunfischdose beim Fährmann im Nil-Delta (W2_NIL_FAE_0490, PIX_0500; Sebastian 31.12.2026: „dose
## schwebt in der luft, das geben und nehmen von max passt noch nicht“). Max stellt sich so hin, dass die Dose auf
## seiner und auf der Hand des Fährmanns an derselben Stelle liegt: Beim Wechsel der Bilder geht sie von Hand zu Hand.

## Mitte der Dose vom Fußpunkt aus im Maß der Blätter (faehrmann/dose_beissen Bild 0, max/dose_geben letztes Bild)
const DOSE_FAEHRMANN := Vector2(41, -119)
const DOSE_MAX := Vector2(64, -107)

static var _ruhe := ""  # Ruhe-Bewegung des Fährmanns, solange er die Dose in der Hand hält


## CQGestenEinsatz, Art „regel“
static func vor_zeile(id: String) -> void:
	if id == "W2_NIL_FAE_0490":
		await geben()
	elif id == "W2_NIL_PIX_0500":
		_nehmen()


static func _figur(kuerzel: String) -> CQFigur:
	var f := C.get_character(kuerzel) as CQFigur
	return f if f and f.is_inside_tree() else null


## Max holt die Dose aus der Tasche, der Fährmann beißt darauf und redet dann mit ihr in der Hand.
static func geben() -> void:
	var mx := _figur("Max")
	var f := _figur("Faehrmann")
	if CQFigur.gesten_aus() or mx == null or f == null:
		return
	var raum := R.current as CQRaum
	var sf := raum.skala_bei(f.position.y)
	var hoehe := f.position.y + DOSE_FAEHRMANN.y * sf
	var y := hoehe - DOSE_MAX.y * sf
	y = hoehe - DOSE_MAX.y * raum.skala_bei(y)
	var platz := Vector2(f.position.x + DOSE_FAEHRMANN.x * sf + DOSE_MAX.x * raum.skala_bei(y), y)
	if mx.position.distance_to(platz) > 2.0:
		await mx.laufen_zu(platz, 110.0)
	mx.schauen_zu(f.position.x)
	await mx.geste("dose_geben", true, CQFigur.GESTE_HALTEN)
	if not CQFigur.gesten_aus():
		_ruhe = String(f.idle_animation)
		mx.geste("dose_los", false)
		await f.geste("dose_beissen", true, "dose_halten")
		f.rede_geste("dose_reden")


## Neben Pixels Satz her: Max hält die Hand hin, nimmt die Dose zurück und steckt sie ein.
static func _nehmen() -> void:
	var mx := _figur("Max")
	var f := _figur("Faehrmann")
	if f == null or _ruhe.is_empty():
		return
	if mx and not CQFigur.gesten_aus():
		mx.geste("dose_nehmen", false)
		await mx.auf_bild("dose_nehmen", 4)
	if is_instance_valid(f) and f.is_inside_tree():
		f.idle_animation = _ruhe
		if not f.is_talking and not f.is_moving:
			f._play_idle()
			(f.get_node("AnimationPlayer") as AnimationPlayer).advance(0.0)
	_ruhe = ""
