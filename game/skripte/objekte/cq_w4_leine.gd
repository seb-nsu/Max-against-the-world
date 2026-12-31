class_name CQW4Leine
extends Node2D
## Der Kommissar führt die Hyäne an der Leine ab (Savanne, Welt 4; Sebastian 30.12.2026: „es wird nicht klar, was da
## passiert, weil sie dann einfach wegläuft“). Bei ihrem letzten Satz kommt er herüber und zieht eine rote Leine aus
## dem Mantel, danach legt er ihr das Halsband an, und beide gehen links aus dem Bild. Während der Erzähler am anderen
## Ende der Savanne spricht, kommt er zu Max zurück. Der Knoten zeichnet nur die Leine zwischen Hand und Halsband.

const TEMPO := 95.0
const ABSTAND := 98.0  # so weit rechts von ihr reicht sein Arm genau an ihren Hals
const PLATZ_MAX := 162.0
const NEBEN_MAX := 68.0
const WEG_Y := 357.0  # vor dem Geparden vorbei
const LAENGE := 118.0
const AM_HALS := 4  # Bild von leine_anlegen, in dem die Hand am Hals liegt
## Faust des Kommissars, Zelle 224 × 198
const HAND := {
	"leine_ziehen": [null, null, Vector2(158, 83)],
	"leine_bereit": [Vector2(158, 83)],
	"leine_anlegen":
	[
		Vector2(169, 85),
		Vector2(195, 95),
		Vector2(187, 102),
		Vector2(203, 109),
		Vector2(211, 109),
		Vector2(207, 111),
		Vector2(202, 113),
		Vector2(193, 114),
		Vector2(185, 117),
		Vector2(178, 109),
		Vector2(166, 101),
		Vector2(163, 101),
		Vector2(155, 94),
		Vector2(147, 88),
		Vector2(140, 83),
		Vector2(136, 80),
		Vector2(136, 81),
		Vector2(136, 80),
		Vector2(133, 91),
		Vector2(117, 103),
		Vector2(135, 82),
	],
	"leine_stand": [Vector2(135, 82)],
	"leine_gehen":
	[
		Vector2(134, 84),
		Vector2(135, 85),
		Vector2(135, 84),
		Vector2(135, 83),
		Vector2(135, 82),
		Vector2(135, 82),
		Vector2(134, 83),
		Vector2(134, 84),
		Vector2(134, 85),
		Vector2(135, 83),
		Vector2(135, 82),
		Vector2(135, 82),
		Vector2(135, 83),
	],
}
## Ring am Halsband der Hyäne, Zelle 200 × 120
const RING := {
	"aufstehen_leine":
	[
		Vector2(92, 47),
		Vector2(102, 43),
		Vector2(123, 34),
		Vector2(123, 34),
		Vector2(130, 28),
		Vector2(128, 27),
		Vector2(128, 29),
	],
	"walk_leine":
	[
		Vector2(128, 29),
		Vector2(128, 31),
		Vector2(129, 33),
		Vector2(130, 35),
		Vector2(130, 35),
		Vector2(130, 34),
		Vector2(130, 32),
		Vector2(129, 31),
		Vector2(128, 30),
		Vector2(128, 31),
		Vector2(129, 33),
		Vector2(130, 34),
		Vector2(130, 33),
		Vector2(130, 32),
		Vector2(129, 30),
	],
}
const RAND := Color8(43, 24, 30)
const ROT := Color8(196, 42, 44)
const GOLD := Color8(236, 190, 72)

static var _leine: CQW4Leine = null

var _k: CQFigur
var _h: CQFigur
var _max_platz := Vector2.ZERO


static func _figur(sn: String) -> CQFigur:
	var f = C.get_character(sn)
	return f if f is CQFigur and f.is_inside_tree() and f.visible else null


## Neben ihrem Satz W4_VERH_HYA_0400: Er kommt, Max macht ihm rückwärts Platz.
static func kommen() -> void:
	var h := _figur("Hyaene")
	var k := _figur("Kommissar")
	if CQFigur.gesten_aus() or h == null or k == null:
		return
	_leine = CQW4Leine.new()
	_leine._h = h
	_leine._k = k
	_leine.z_index = 30
	R.current.get_node("Props").add_child(_leine)
	_leine._max_weicht()
	await k.laufen_zu(h.position + Vector2(ABSTAND, 0), 110.0)
	if CQFigur.gesten_aus():
		return
	k.schauen_zu(h.position.x)
	await k.geste("leine_ziehen", true, "leine_bereit")


func _max_weicht() -> void:
	var m = C.Max
	_max_platz = m.position
	if not m.is_inside_tree() or absf(m.position.x - _h.position.x) > PLATZ_MAX:
		return
	_max_platz = Vector2(_h.position.x + PLATZ_MAX, m.position.y)
	await Spiel.get_tree().create_timer(1.4).timeout  # erst, wenn der Kommissar näher kommt
	if not CQFigur.gesten_aus():
		m.laufen_zu(_max_platz, 60.0, "walk", true)


## Nach ihrem Satz: Halsband an, aufstehen, hinaus. Weiter geht es, sobald sie aus dem Bild ist.
static func abfuehren() -> void:
	var h := _figur("Hyaene")
	var k := _figur("Kommissar")
	if CQFigur.gesten_aus() or h == null or k == null or _leine == null:
		Spiel.figur_hier("Hyaene", false)
		ende()
		return
	while k.laeuft_gerade() or (k.geste_laeuft and not CQFigur.gesten_aus()):
		await Spiel.get_tree().process_frame
	h.set_meta("platz_vor_abgang", h.position)
	k.geste("leine_anlegen", false, "leine_stand")
	await Spiel.get_tree().create_timer(k.bild_zeit("leine_anlegen", AM_HALS + 1)).timeout
	await h.geste("aufstehen_leine", true, CQFigur.GESTE_HALTEN)
	while k.geste_laeuft and not CQFigur.gesten_aus():
		await Spiel.get_tree().process_frame
	h.geste_ende()
	_hinaus(h, 0.0, "walk_leine")
	_hinaus(k, 0.25, "leine_gehen")
	while not CQFigur.gesten_aus() and is_instance_valid(h) and h.position.x > -30.0:
		await Spiel.get_tree().process_frame


## Schräg nach vorn und dann am Bildrand entlang
static func _hinaus(f: CQFigur, warten: float, gang: String) -> void:
	if warten > 0.0:
		await Spiel.get_tree().create_timer(warten).timeout
	for ziel: Vector2 in [Vector2(f.position.x - 60.0, WEG_Y), Vector2(-140.0, WEG_Y)]:
		if not CQFigur.gesten_aus() and is_instance_valid(f) and _leine != null:
			await f.laufen_zu(ziel, TEMPO, gang)


## Vor seinem nächsten Satz, die Kamera ist noch beim Erzähler: Er steht wieder bei Max.
static func ende() -> void:
	var h = C.get_character("Hyaene")
	Spiel.figur_hier("Hyaene", false)
	if h is CQFigur and h.has_meta("platz_vor_abgang"):
		h.weg_beenden()
		h.position = h.get_meta("platz_vor_abgang")
		h.remove_meta("platz_vor_abgang")
		h.reset_buffered_position()
	if _leine == null:
		return
	var k := _figur("Kommissar")
	var platz := _leine._max_platz
	_leine.queue_free()
	_leine = null
	if k == null:
		return
	k.geste_ende()
	k.weg_beenden()
	k.idle_animation = "idle"
	k.hinstellen(platz - Vector2(NEBEN_MAX, 0))
	k.schauen_zu(platz.x)
	C.Max.schauen_zu(k.position.x)
	k._play_idle()


static func _punkt(f: CQFigur, tafel: Dictionary) -> Variant:
	if not is_instance_valid(f) or not f.is_inside_tree():
		return null
	var sp := f.get_node("Sprite2D") as Sprite2D
	# nach dem Bild im Blatt, nicht nach dem Namen der Bewegung (gehaltene und atmende Bilder heißen anders)
	var anim := ""
	var nr := -1
	for name: String in tafel:
		nr = sp.frame - f.sheet_bild(name, 0)
		if nr >= 0 and nr < tafel[name].size():
			anim = name
			break
	if anim.is_empty() or tafel[anim][nr] == null:
		return null
	var zelle := Vector2(sp.texture.get_width() / sp.hframes, sp.texture.get_height() / sp.vframes)
	var lage: Vector2 = tafel[anim][nr] - Vector2(zelle.x / 2.0, zelle.y)
	return f.position + Vector2(-lage.x if sp.flip_h else lage.x, lage.y) * f.scale.abs()


func _process(_delta: float) -> void:
	queue_redraw()


func _draw() -> void:
	var hand = _punkt(_k, HAND)
	var ring = _punkt(_h, RING)
	if hand == null:
		return
	if ring == null:
		# noch in seiner Hand: die Leine hängt, unten das offene Halsband
		var unten: Vector2 = hand + Vector2(1, 24)
		_faden(hand, unten, hand + Vector2(-5, 12))
		for w in 20:
			var p := unten + Vector2(cos(TAU * w / 20.0) * 6.0, 4.0 + sin(TAU * w / 20.0) * 4.0)
			_punkte.append(p.round())
		_malen()
		draw_rect(Rect2(unten.round() - Vector2(1, 1), Vector2(2, 2)), GOLD)
		return
	var durchhang := maxf(0.0, LAENGE - hand.distance_to(ring)) * 0.55
	_faden(hand, ring, (hand + ring) / 2.0 + Vector2(0, durchhang + 4.0))
	_malen()


var _punkte: Array[Vector2] = []


func _faden(von: Vector2, bis: Vector2, mitte: Vector2) -> void:
	for i in 121:
		var t := i / 120.0
		var p := von.lerp(mitte, t).lerp(mitte.lerp(bis, t), t).round()
		if _punkte.is_empty() or _punkte[-1] != p:
			_punkte.append(p)


## Erst der dunkle Rand, dann das Rot darüber, Punkt für Punkt im Raster des Spiels
func _malen() -> void:
	for p in _punkte:
		draw_rect(Rect2(p - Vector2(1, 0), Vector2(3, 1)), RAND)
		draw_rect(Rect2(p - Vector2(0, 1), Vector2(1, 3)), RAND)
	for p in _punkte:
		draw_rect(Rect2(p, Vector2.ONE), ROT)
	_punkte.clear()
