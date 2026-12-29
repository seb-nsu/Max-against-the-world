class_name CQW3Kehren
extends Object
## Orakel-Oma kehrt die Scherben des Sparschweins zusammen (W3_KUCH_ORA_0220, Regie „kehrt zusammen“; Sebastian
## 29.12.2026). Während Max noch redet (0210), stellt sie das Backblech auf den Herd, holt Handfeger und Kehrblech
## neben dem Ofen und geht zu den Scherben. Den Satz sagt sie beim Kehren. Danach geht sie zurück, das Häufchen
## bleibt liegen („Sie hat sie noch nicht weggefegt“, 0740), die Herzscherbe daneben (0745).
## Das Häufchen steht nach R4 im Raumbild (w3_bg_kueche_orakel_haufen_v01.png, Layout hintergrund_nach).

const SAUBER := preload("res://grafik/hintergruende/w3_bg_kueche_orakel_v02.png")
const BLECH := preload("res://grafik/props/w3_backblech.png")
const WAND := preload("res://grafik/props/w3_kehrblech_weg.png")
const TEILE := preload("res://grafik/props/w3_scherben_einzeln.png")
## Boden unter den Scherben, die sie zusammenkehrt (ohne Herz und die Scherbe ganz rechts)
const BODEN := [Rect2(370, 326, 58, 23), Rect2(370, 349, 52, 9)]
const WAND_ORT := Vector2(175, 251)
const TEIL := Vector2(19, 11)
## [Ort nach dem Sturz, Ort im Häufchen, Besenstrich]; Reihenfolge wie in w3_scherben_einzeln.png (hinten zuerst)
const WEGE := [
	[Vector2(405, 328), Vector2(396, 337), 5],
	[Vector2(387, 332), Vector2(386, 339), 1],
	[Vector2(403, 342), Vector2(408, 343), 4],
	[Vector2(391, 348), Vector2(395, 344), 3],
	[Vector2(376, 336), Vector2(387, 346), 0],
	[Vector2(413, 344), Vector2(394, 348), 2],
]
## Blech in ihren Händen, linke obere Ecke in der Zelle des Blatts (blech_ab, Bild 4)
const BLECH_ZELLE := Vector2(121, 72)
const AM_OFEN := Vector2(146, 306)  # das Kehrblech in ihrer Hand liegt hier genau auf dem gemalten
const AN_DEN_SCHERBEN := Vector2(353, 353)
const MAX_BEISEITE := Vector2(472, 336)
const TEMPO := 78.0

static var _unterwegs := false  # seit sie den Herd verlassen hat, bis sie wieder dort steht
static var _bereit := false  # bückt sich über die Scherben
static var _hin := false
static var _max_geht := false
static var _heim := Vector2.ZERO
static var _ruhe := "idle"
static var _bilder: Array = []


static func _oma() -> CQFigur:
	var o := C.get_character("OrakelOma") as CQFigur
	return o if o and o.is_inside_tree() and o.hat_animation("kehren") else null


static func _bild(tex: Texture2D, ort: Vector2, ausschnitt := Rect2()) -> Sprite2D:
	var props := R.current.get_node("Props")
	var hg := props.get_node("Background") as Node2D
	var s := Sprite2D.new()
	s.texture = tex
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	s.centered = false
	if ausschnitt.has_area():
		s.region_enabled = true
		s.region_rect = ausschnitt
	# Knapp unter der Bildmitte verankert: über dem Raumbild, unter allen Figuren (wie _scherben_sofort)
	s.position = Vector2(ort.x, 181.0)
	s.offset.y = ort.y - 181.0
	s.z_index = hg.z_index
	props.add_child(s)
	_bilder.append(s)
	return s


## Mit W3_KUCH_MAX_0210, neben seinem Satz her
static func hingehen() -> void:
	var o := _oma()
	if CQFigur.gesten_aus() or o == null or _unterwegs:
		return
	_unterwegs = true
	_hin = true
	_bereit = false
	_heim = o.position
	_ruhe = String(o.idle_animation)
	o.schauen_zu(o.position.x + 50.0)
	o.geste("blech_ab", false, "steht_leer")
	await _zeit(o.bild_zeit("blech_ab", 5))
	if _da(o):
		var sp := o.get_node("Sprite2D") as Sprite2D
		var ecke := BLECH_ZELLE + sp.offset
		if sp.centered:
			ecke -= sp.get_rect().size / 2.0
		var b := _bild(BLECH, (R.current as Node2D).to_local(sp.to_global(ecke)))
		b.scale = sp.global_scale.abs()
		b.offset.y /= b.scale.y
	await _fertig(o)
	await o.laufen_zu(AM_OFEN, TEMPO, "gehen_leer")
	o.geste("feger_holen", false, "steht_feger")
	await _zeit(o.bild_zeit("feger_holen", 3))
	if _da(o):
		_bild(WAND, WAND_ORT).name = "KehrblechWeg"
	await _fertig(o)
	await o.laufen_zu(AN_DEN_SCHERBEN, TEMPO, "gehen")
	await o.geste("feger_runter", true, "feger_unten")
	_hin = false
	_bereit = true


## Max weicht den Scherben aus, hinter ihnen herum nach rechts: Von links kommt gleich die Oma mit dem Feger.
static func platz_machen() -> void:
	var mx := C.get_character("Max") as CQFigur
	if CQFigur.gesten_aus() or mx == null or not mx.is_inside_tree():
		return
	_max_geht = true
	await _fertig(mx)
	await mx.laufen_zu(Vector2(415, 319), 110.0)
	await mx.laufen_zu(MAX_BEISEITE, 110.0)
	mx.schauen_zu(MAX_BEISEITE.x - 100.0)
	_max_geht = false


## CQGestenEinsatz, Art „regel“
static func vor_zeile(id: String) -> void:
	if id == "W3_KUCH_MAX_0210":
		while _max_geht and not CQFigur.gesten_aus():
			await Spiel.get_tree().process_frame
		var mx := C.get_character("Max") as CQFigur
		if mx:
			mx.rede_geste("talk_hand")
	elif id == "W3_KUCH_ORA_0220":
		await kehren()


## Vor W3_KUCH_ORA_0220: Sie redet erst, wenn sie kehrt. Wer schnell weiterklickt, sieht sie eilen.
static func kehren() -> void:
	while _hin and not CQFigur.gesten_aus():
		await Spiel.get_tree().process_frame
		var o := _oma()
		if o == null:
			return
		if o._lauf_tween and o._lauf_tween.is_running():
			o._lauf_tween.set_speed_scale(1.6)
	var oma := _oma()
	if not _bereit or oma == null or CQFigur.gesten_aus():
		return
	oma.rede_geste("kehren")
	_zusammen(oma)


static func _zusammen(o: CQFigur) -> void:
	for b: Rect2 in BODEN:
		_bild(SAUBER, b.position, b)
	var strich: float = o.get_node("AnimationPlayer").get_animation("kehren").length / 3.0
	for i in WEGE.size():
		var s := _bild(TEILE, WEGE[i][0], Rect2(Vector2(i * TEIL.x, 0), TEIL))
		var t := s.create_tween()
		t.tween_interval(0.25 + strich * float(WEGE[i][2]))
		t.tween_property(s, "position:x", WEGE[i][1].x, 0.3)
		t.parallel().tween_property(s, "offset:y", WEGE[i][1].y - 181.0, 0.3)


## Mit der Zeile danach (Radio), neben dem Gespräch her
static func zurueckgehen() -> void:
	var o := _oma()
	if o == null or not _bereit:
		return
	_bereit = false
	if not CQFigur.gesten_aus():
		await o.geste("feger_hoch", true, "steht_feger")
		await o.laufen_zu(AM_OFEN, TEMPO, "gehen")
		o.schauen_zu(o.position.x + 50.0)
		o.geste("feger_weg", false, "steht_leer")
		await _zeit(o.bild_zeit("feger_weg", 2))
		for b in _bilder:
			if is_instance_valid(b) and b.name == "KehrblechWeg":
				b.queue_free()
		await _fertig(o)
		await o.laufen_zu(_heim, TEMPO, "gehen_leer")
		o.schauen_zu(o.position.x + 50.0)
		o.geste("blech_auf", false, _ruhe)
		await _zeit(o.bild_zeit("blech_auf", 4))
		for b in _bilder:
			if is_instance_valid(b) and b.texture == BLECH:
				b.queue_free()
		await _fertig(o)
	_aufraeumen(o)


## Vor dem Ende von Rätsel 4: Sie steht wieder am Herd, erst dann geht das Gespräch weiter.
static func abwarten() -> void:
	while _unterwegs and not CQFigur.gesten_aus() and _oma() != null:
		if _bereit:
			zurueckgehen()
		await Spiel.get_tree().process_frame
	if _unterwegs:
		_aufraeumen(_oma())


## Nach R4 zeigt das Raumbild das Häufchen; die Einzelbilder gehen, wenn es übergeblendet ist.
static func bilder_weg(sekunden := 1.0) -> void:
	var alte := _bilder
	_bilder = []
	if alte.is_empty():
		return
	await Spiel.get_tree().create_timer(sekunden).timeout
	for b in alte:
		if is_instance_valid(b):
			b.queue_free()


static func _aufraeumen(o: CQFigur) -> void:
	_unterwegs = false
	_hin = false
	_bereit = false
	for b in _bilder:
		if is_instance_valid(b) and (b.texture == BLECH or b.texture == WAND):
			b.queue_free()
	_bilder = _bilder.filter(
		func(b): return is_instance_valid(b) and not b.is_queued_for_deletion()
	)
	if o:
		o.idle_animation = _ruhe
		o.hinstellen(_heim)
		o.schauen_zu(_heim.x + 50.0)
		o.geste_ende()
		if not o.is_talking:
			o._play_idle()


static func _da(o: CQFigur) -> bool:
	return is_instance_valid(o) and o.is_inside_tree() and not CQFigur.gesten_aus()


static func _zeit(sekunden: float) -> void:
	if not CQFigur.gesten_aus():
		await Spiel.get_tree().create_timer(sekunden).timeout


static func _fertig(o: CQFigur) -> void:
	while _da(o) and o.geste_laeuft:
		await o.get_tree().process_frame
