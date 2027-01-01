@tool
extends CQRaum
# Raum „Testkammer1“ (testkammer_1). Angelegt vom Godot-Bau nach dem Bauplan; ab hier handgeschrieben.
# CQRaum stellt Spieler und Figuren auf, wendet den Zustand an und speichert automatisch.
# Eigene Szenen: _raum_betreten() und _nach_uebergang() überschreiben.

const Data := preload("room_testkammer_1_state.gd")

var state: Data = load("res://game/rooms/testkammer_1/room_testkammer_1.tres")

const MAX_X := 138.0  # von hier reicht die Hand unter die Halterung
const HAND := Vector2(98, -119)  # Griff liegt in der offenen Hand von „benutzen“
const LAENGE := 66.0  # Länge des Geräts in „portalgeraet“; in der Halterung sind es 36

var _geraet: Sprite2D


# Das Portalgerät hängt in der Halterung, bis Max es nimmt.
func _zustand_anwenden() -> void:
	super()
	geraet_zeigen(not Zustand.ist("W3_PORTAL_GENOMMEN"))


func geraet_zeigen(an: bool) -> void:
	if not is_instance_valid(_geraet):
		_geraet = Sprite2D.new()
		_geraet.texture = load("res://grafik/props/w3_portalgeraet.png")
		_geraet.position = Vector2(213, 160)
		get_node("Props").add_child(_geraet)
	_geraet.visible = an


## Max greift danach, das Gerät gleitet aus der Halterung und dreht sich in seine Hand. Dort zeigt es das Ende von
## „portalgeraet“: Er hält es richtig, nimmt den Arm herunter und steckt es ein (Runde 4, 1.1.2027).
func geraet_nehmen() -> void:
	var mx := C.Max as CQFigur
	if CQFigur.gesten_aus() or not is_instance_valid(_geraet) or not mx.is_inside_tree():
		geraet_zeigen(false)
		return
	await mx.walk_to(Vector2(MAX_X, mx.position.y))
	mx.schauen_zu(_geraet.position.x)
	mx.geste("benutzen", false)
	var t := _geraet.create_tween()
	t.tween_interval(mx.bild_zeit("benutzen", 2))
	t.tween_property(_geraet, "position", mx.position + HAND * mx.scale.abs(), 0.35).set_trans(
		Tween.TRANS_SINE
	)
	t.parallel().tween_property(_geraet, "rotation", PI / 2.0, 0.35)
	t.parallel().tween_property(_geraet, "scale", mx.scale.abs() * LAENGE / 36.0, 0.35)
	await t.finished
	geraet_zeigen(false)
	if mx.is_inside_tree() and not E.cutscene_skipped:
		await mx.geste("portalgeraet", true, "", 16)
