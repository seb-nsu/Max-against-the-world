class_name CQW1Streik
extends Node
## Die drei stummen Streik-Goblins im Bergwerk leben (Sebastian 30.12.2026: „wirken einfach wie Standbilder“).
## Der Alte auf dem Fass strickt immer. Der mit dem Schild hebt es ab und zu, der mit dem Karton grinst herüber.
## Beim Arbeitslied („Schilder hoch!“, W1_BERG_GRI_0610) heben beide ihre Schilder im Takt, bis Max fragt.
## Die Einzelbilder stehen in Zellen, die größer sind als das Standbild; `fuss` = Fußpunkt und linker Rand darin.

const TEILE := {
	"streik_goblin_1":
	{
		"bild": preload("res://grafik/props/streik_goblin_1_lied.png"),
		"bilder": 12,
		"rand": Vector2(12, 92),
		"ruhe": [1, 2, 3, 4, 5, 6, 0],
		"pause": Vector2(4.0, 8.0),
		"auf": [],
		"lied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0],
		"ab": [],
	},
	"streik_goblin_2":
	{
		"bild": preload("res://grafik/props/streik_goblin_2_lied.png"),
		"bilder": 12,
		"rand": Vector2(15, 92),
		"ruhe": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
		"pause": Vector2(5.0, 10.0),
		"auf": [1, 2, 2, 3],
		"lied": [4, 5, 6, 7, 8, 9, 10, 11],
		"ab": [3, 2, 2, 1, 1, 1, 1, 0],
	},
	"streik_goblin_3":
	{
		"bild": preload("res://grafik/props/streik_goblin_3_lied.png"),
		"bilder": 12,
		"rand": Vector2(10, 92),
		"ruhe": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0],
		"pause": Vector2(0.3, 1.4),
		"auf": [],
		"lied": [],
		"ab": [],
	},
}
const BILD_ZEIT := 0.1
const LIED_AB := "W1_BERG_GRI_0610"
const LIED_BIS := "W1_BERG_MAX_0640"

var _singt := false
var _stand := {}


## Einmal je Raumbesuch
static func beleben(raum: Node) -> void:
	if Engine.is_editor_hint() or raum.has_node("Streik"):
		return
	var s := CQW1Streik.new()
	s.name = "Streik"
	raum.add_child(s)


func _ready() -> void:
	Spiel.zeile_gesagt.connect(_zeile)


func _zeile(id: String) -> void:
	if id == LIED_AB:
		_singt = true
	elif id == LIED_BIS:
		_singt = false


func _process(delta: float) -> void:
	if Spiel.testmodus:
		return  # Bildvergleich: Standbilder
	for teil: String in TEILE:
		var sp := get_node_or_null("../Props/Vordergrund_" + teil) as Sprite2D
		if sp == null:
			continue
		if not _stand.has(teil):
			_anlegen(teil, sp)
		_weiter(TEILE[teil], _stand[teil], sp, delta)


func _anlegen(teil: String, sp: Sprite2D) -> void:
	var t: Dictionary = TEILE[teil]
	sp.texture = t.bild
	sp.hframes = t.bilder
	sp.offset = -t.rand
	_stand[teil] = {"folge": [], "zeit": randf_range(0.2, t.pause.y), "singt": false, "dran": false}


func _weiter(t: Dictionary, s: Dictionary, sp: Sprite2D, delta: float) -> void:
	s.zeit -= delta
	if s.singt != _singt and not t.lied.is_empty():
		s.singt = _singt
		if _singt and not t.auf.is_empty():
			s.folge = t.auf.duplicate()  # sofort hoch, nicht erst nach der Pause
		elif not _singt:
			s.folge.append_array(t.ab)  # den Takt zu Ende, dann herunter
		s.dran = true
		s.zeit = minf(s.zeit, BILD_ZEIT)
	if s.zeit > 0.0:
		return
	if s.folge.is_empty():
		if s.singt:
			s.folge = t.lied.duplicate()
		elif s.dran:
			s.dran = false
			s.zeit = randf_range(t.pause.x, t.pause.y)
			return
		else:
			s.dran = true
			s.folge = t.ruhe.duplicate()
	sp.frame = s.folge.pop_front()
	s.zeit = maxf(BILD_ZEIT + s.zeit, 0.02)
