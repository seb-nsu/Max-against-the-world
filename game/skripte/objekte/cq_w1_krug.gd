class_name CQW1Krug
extends Sprite2D
## Der Milchkrug nach dem Melken (W1_SCHM_ZIE_0450 bis W1_SCHM_MAX_0460). In „melken“ und „hochhalten_krug“ ist er
## gezeichnet, dazwischen fehlte er (Runde 4, 1.1.2027). Jetzt bleibt er stehen, Max hebt ihn mit „aufheben“ auf, und
## er hängt an seiner Hand, bis „hochhalten_krug“ ihn selbst zeigt.

const BILD := preload("res://grafik/ambiente/w1_milchkrug.png")
const BODEN := Vector2(19, -14)  # Mitte des Krugs in „melken“, vom Fußpunkt aus im Maß des Blatts
const HAND := {7: Vector2(59, -15), 8: Vector2(50, -33), 9: Vector2(38, -46), 10: Vector2(29, -47)}  # in „aufheben“

var _boden := Vector2.ZERO
var _genommen := false
var _zeit := 0.0


## Noch während „melken“ läuft: Der Krug steht danach genau dort, wo er im Blatt stand.
static func hinstellen(m: CQFigur) -> CQW1Krug:
	var krug := CQW1Krug.new()
	krug.texture = BILD
	krug.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	krug._boden = m.to_global(BODEN)
	m.add_child(krug)  # als Kind von Max: gleiche Größe und gleiches Licht
	krug.global_position = krug._boden
	return krug


func _process(delta: float) -> void:
	var m := get_parent() as CQFigur
	_zeit += delta
	if m == null or E.cutscene_skipped or CQFigur.gesten_aus() or _zeit > 8.0:
		queue_free()
		return
	var bild := (m.get_node("Sprite2D") as Sprite2D).frame
	var auf := bild - _erstes(m, "aufheben")
	var hoch := bild - _erstes(m, "hochhalten_krug")
	if hoch > 0 and hoch < 9:
		queue_free()
	elif auf in HAND:
		_genommen = true
		position = HAND[auf]
	elif not _genommen:
		global_position = _boden


func _erstes(m: CQFigur, anim: String) -> int:
	var a := (m.get_node("AnimationPlayer") as AnimationPlayer).get_animation(anim)
	return int(a.track_get_key_value(0, 0))
