class_name CQW2Blitz
extends Object
## Brennspiegel im Thronsaal (W2_DUEL_NAR_0260; Sebastian 01.01.2027, GIF „Hofkater fällt vom Kissen“): Mit dem
## ersten Satz schießt der Lichtstrahl über die Säulen und endet in einem weißen Blitz, mit dem zweiten fällt
## der Hofkater vom Kissen. Der Strahl startet so, dass er genau zum zweiten Satz einschlägt, und der Kater fällt mit
## dem Blitz (Sebastian: „Zeitversatz zwischen Blitz treffen und Kater-Animation“).

const ZEILE := "W2_DUEL_NAR_0260"
## Punkte auf den Säulen, an denen der Strahl abprallt
const SAEULEN: Array[Vector2] = [
	Vector2(383, 96), Vector2(563, 150), Vector2(757, 88), Vector2(1122, 120)
]
const SPIEGEL := Vector2(30, -112)  # Hand mit dem Spiegel vor Max' Fußpunkt
const TEMPO := 1500.0  # Pixel je Sekunde
const SCHRECK := 0.08  # Sekunden vom Einschlag bis zum ersten Bild des Sturzes

static var _geschossen := false


static func _kater() -> CQFigur:
	if CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return null
	return C.get_character("Hofkater") as CQFigur if R.current.has_character("Hofkater") else null


## Vor dem Satz: Ab jetzt hängen Strahl und Sturz an den beiden Blasen.
static func bereit() -> void:
	var kater := _kater()
	if kater == null:
		return
	if not Spiel.zeile_gesagt.is_connected(_zeile):
		Spiel.zeile_gesagt.connect(_zeile)
	await Spiel.kamera_zu(kater.global_position.x - 110.0, 60.0)


static func _zeile(id: String) -> void:
	if not id.begins_with(ZEILE):
		Spiel.zeile_gesagt.disconnect(_zeile)
		return
	var kater := _kater()
	if kater == null:
		return
	if id == ZEILE:
		_geschossen = false
		# Der Satz steht so lange wie in Spiel.text_ueber_bild()
		var steht := clampf(TranslationServer.translate(id).length() / 13.0, 1.6, 8.0)
		var warten := kater.create_tween()
		warten.tween_interval(maxf(steht - _dauer(kater), 0.3))
		warten.tween_callback(_schiessen.bind(kater))
		return
	if not _geschossen:  # erster Satz weggeklickt: erst der Blitz, dann der Sturz
		_schiessen(kater)


static func _schiessen(kater: CQFigur) -> void:
	if _geschossen or not kater.is_inside_tree():
		return
	_geschossen = true
	_strahl(kater)


static func _faellt(kater: CQFigur) -> void:
	if CQFigur.gesten_aus() or not is_instance_valid(kater) or not kater.hat_animation("faellt"):
		return
	kater.geste("faellt", false)


static func _punkte(kater: CQFigur) -> PackedVector2Array:
	var mx := C.Max as CQFigur
	var links: bool = (mx.get_node("Sprite2D") as Sprite2D).flip_h
	var von := mx.position + Vector2(-SPIEGEL.x if links else SPIEGEL.x, SPIEGEL.y) * mx.scale.y
	return weg(von, kater.position + Vector2(0, -74.0) * absf(kater.scale.y))


static func _laenge(punkte: PackedVector2Array) -> float:
	var laenge := 0.0
	for i in range(1, punkte.size()):
		laenge += punkte[i].distance_to(punkte[i - 1])
	return laenge


## Sekunden, die der Strahl bis zum Kater braucht
static func _dauer(kater: CQFigur) -> float:
	return _laenge(_punkte(kater)) / TEMPO


## Weg des Lichts: Spiegel, jede Säule zwischen Max und Kater, dann knapp über den Kater.
static func weg(von: Vector2, bis: Vector2) -> PackedVector2Array:
	var punkte := PackedVector2Array([von])
	var nach_rechts := bis.x > von.x
	var saeulen := SAEULEN.filter(
		func(s: Vector2) -> bool:
			return s.x > minf(von.x, bis.x) + 20.0 and s.x < maxf(von.x, bis.x) - 8.0
	)
	if not nach_rechts:
		saeulen.reverse()
	if saeulen.is_empty():
		saeulen.append(Vector2(563, 40) if nach_rechts else Vector2(1122, 60))
	punkte.append_array(PackedVector2Array(saeulen))
	punkte.append(bis)
	return punkte


static func _linie(breite: float, farbe: Color) -> Line2D:
	var l := Line2D.new()
	l.width = breite
	l.default_color = farbe
	l.antialiased = false
	l.joint_mode = Line2D.LINE_JOINT_ROUND
	return l


static func _strahl(kater: CQFigur) -> void:
	var punkte := _punkte(kater)
	var laenge := _laenge(punkte)
	var halter := Node2D.new()
	halter.z_index = 60
	var schein := _linie(7.0, Color(1.0, 0.92, 0.55, 0.35))
	var kern := _linie(2.0, Color(1.0, 1.0, 0.9, 0.95))
	halter.add_child(schein)
	halter.add_child(kern)
	R.current.add_child(halter)
	Klang.geraeusch("zauberfunken")
	var t := halter.create_tween()
	t.tween_method(
		func(strecke: float) -> void:
			var teil := _bis(punkte, strecke)
			schein.points = teil
			kern.points = teil,
		0.0,
		laenge,
		laenge / TEMPO
	)
	t.tween_callback(_blitz.bind(punkte[-1]))
	t.parallel().tween_callback(_faellt.bind(kater)).set_delay(SCHRECK)
	t.tween_interval(0.25)
	t.tween_property(halter, "modulate:a", 0.0, 0.45)
	t.tween_callback(halter.queue_free)


static func _bis(punkte: PackedVector2Array, strecke: float) -> PackedVector2Array:
	var teil := PackedVector2Array([punkte[0]])
	for i in range(1, punkte.size()):
		var d := punkte[i].distance_to(punkte[i - 1])
		if strecke <= d:
			teil.append(punkte[i - 1].lerp(punkte[i], strecke / d))
			return teil
		teil.append(punkte[i])
		strecke -= d
	return teil


## Weißer Stern am Ende des Strahls, das ganze Bild wird kurz heller.
static func _blitz(ort: Vector2) -> void:
	if not is_instance_valid(R.current):
		return
	var stern := Polygon2D.new()
	var ecken := PackedVector2Array()
	for i in 16:
		var r := 46.0 if i % 4 == 0 else (30.0 if i % 2 == 0 else 13.0)
		ecken.append(Vector2.from_angle(TAU * i / 16.0) * r)
	stern.polygon = ecken
	stern.color = Color(1, 1, 1, 0.95)
	stern.position = ort
	stern.scale = Vector2.ONE * 0.3
	stern.z_index = 61
	R.current.add_child(stern)
	var t := stern.create_tween()
	t.tween_property(stern, "scale", Vector2.ONE * 1.25, 0.12)
	t.tween_property(stern, "modulate:a", 0.0, 0.5)
	t.tween_callback(stern.queue_free)
	var hell := ColorRect.new()
	hell.size = Vector2(R.current.width, R.current.height)
	hell.color = Color(1, 1, 1, 0.0)
	hell.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hell.z_index = 59
	R.current.add_child(hell)
	var h := hell.create_tween()
	h.tween_property(hell, "color:a", 0.45, 0.08)
	h.tween_property(hell, "color:a", 0.0, 0.5)
	h.tween_callback(hell.queue_free)
