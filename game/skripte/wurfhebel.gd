class_name Wurfhebel
extends RefCounted
## Der Balken senkt sich unter Max und schnellt dann hoch (Runde 9, B71: Vorher stand er beim Wurf still). Das
## Bild ist dafür in Gestell und Balken geteilt, in Ruhe liegen beide genau wie im ganzen Bild.

const GESTELL := preload("res://grafik/props/wurfhebel_gestell.png")
const BALKEN := preload("res://grafik/props/wurfhebel_balken.png")
const ACHSE := Vector2(42, 38)


static func schnellt(mx: CQFigur) -> void:
	var hebel := R.current.get_node_or_null("Props/Vordergrund_wurfhebel") as Sprite2D
	if hebel == null:
		Klang.geraeusch("hebel")
		return
	var balken := hebel.get_node_or_null("Balken") as Sprite2D
	if balken == null:
		hebel.texture = GESTELL
		balken = Sprite2D.new()
		balken.name = "Balken"
		balken.texture = BALKEN
		balken.centered = false
		balken.offset = -ACHSE
		balken.position = hebel.offset + ACHSE
		balken.show_behind_parent = true
		balken.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		hebel.add_child(balken)
	var t := mx.create_tween().set_parallel()
	t.tween_property(balken, "rotation_degrees", 7.0, 0.3).set_trans(Tween.TRANS_SINE)
	t.tween_property(mx, "position:y", mx.position.y + 3.0, 0.3).set_trans(Tween.TRANS_SINE)
	await t.finished
	Klang.geraeusch("hebel")
	var hoch := balken.create_tween()
	hoch.tween_property(balken, "rotation_degrees", -15.0, 0.07)
	hoch.tween_interval(0.12)
	for grad: float in [5.0, -4.0, 2.0, 0.0]:
		hoch.tween_property(balken, "rotation_degrees", grad, 0.14).set_trans(Tween.TRANS_SINE)
