class_name CQW2Fluege
extends Object
## Was in Welt 2 durch die Luft fliegt: die ungeölten Sandalen am Start, Speer und Diskus am Finaltag
## (Runde 9, 28.12.2026, aus welt_2.gd herausgezogen). Alles läuft neben dem Satz her.

## Eingang des Kampfrichterzelts im Raum „stadion“
const ZELT := Vector2(482, 178)


## Ungeölte Sandalen reißen am Start: beide heben von Max' Füßen ab, eine nach rechts Richtung
## Agora aus dem Bild, eine steil nach oben Richtung Sonne (R6-FA-06). Läuft neben dem Satz her.
static func sandalen() -> void:
	var pfad := "res://grafik/gegenstaende/sandale.png"
	if (
		CQFigur.gesten_aus()
		or not ResourceLoader.exists(pfad)
		or not is_instance_valid(C.Max)
		or not is_instance_valid(R.current)
	):
		return
	var tex: Texture2D = load(pfad)
	var fuss: Vector2 = C.Max.position + Vector2(-6, -6)
	# Sebastian 25.12.2026: „das sieht man nicht richtig … langsamer und deutlicher“. Beide steigen erst flatternd
	# neben Max auf, bleiben kurz in der Luft stehen und fliegen dann davon.
	# Je Sandale: Halt in der Luft, Ziel (Agora rechts, Sonne links oben), Wartezeit davor, Blick
	var wege := [
		[Vector2(56, -112), Vector2(260, -330), 0.0, -1.0],
		[Vector2(-66, -132), Vector2(-330, -400), 0.35, 1.0]
	]
	for w: Array in wege:
		sandale(tex, fuss, w)
	# Der Erzähler setzt ein, wenn beide in der Luft stehen
	await Spiel.get_tree().create_timer(1.6).timeout


## Eine Sandale: weg = Halt in der Luft, Ziel, Wartezeit davor, Blickrichtung
static func sandale(tex: Texture2D, fuss: Vector2, weg: Array) -> void:
	var sp := Sprite2D.new()
	sp.texture = tex
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.scale = Vector2(weg[3], 1.0)  # im Bild zeigt die Spitze nach links
	sp.z_index = 60
	sp.position = fuss
	R.current.add_child(sp)
	var halt: Vector2 = fuss + weg[0]
	var ziel: Vector2 = fuss + weg[1]
	var steigen := func(k: float) -> void:
		sp.position = fuss.lerp(halt, k) + Vector2(sin(k * TAU * 1.5) * 9.0, 0.0)
		sp.rotation = sin(k * TAU * 3.0) * 0.22
	var schweben := func(k: float) -> void:
		sp.position = halt + Vector2(0.0, sin(k * TAU * 2.0) * 5.0)
		sp.rotation = sin(k * TAU * 4.0) * 0.16
	var davon := func(k: float) -> void:
		sp.position = halt.lerp(ziel, k * k) + Vector2(0.0, sin(k * TAU * 3.0) * 6.0)
		sp.rotation = lerpf(0.0, 0.35 * weg[3], k) + sin(k * TAU * 5.0) * 0.14
	var t := sp.create_tween()
	t.tween_interval(maxf(weg[2], 0.01))
	t.tween_method(steigen, 0.0, 1.0, 1.2).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	t.tween_method(schweben, 0.0, 1.0, 1.0)
	t.tween_method(davon, 0.0, 1.0, 2.0)
	t.tween_callback(sp.queue_free)


static func wurf(bild: String) -> void:
	var pfad := "res://grafik/gegenstaende/%s.png" % bild
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not ResourceLoader.exists(pfad)
		or not is_instance_valid(C.Max)
		or not is_instance_valid(R.current)
	):
		return
	_wurf_bild = load(pfad)
	var ap := C.Max.get_node("AnimationPlayer") as AnimationPlayer
	if not ap.animation_started.is_connected(_wurf_beginnt):
		ap.animation_started.connect(_wurf_beginnt)


## Der Flug hängt an der Wurfbewegung selbst: Zu jedem Wurf (auch „Wurf zwei“ und „Wurf drei“ in den Folgeblasen)
## löst sich der Gegenstand genau in dem Bild, in dem Max loslässt (Runde 9, B45 bis B47).
static var _wurf_bild: Texture2D = null
## Wurfbewegung → erstes Bild ohne Gegenstand in der Hand, Höhe der Hand darin über dem Fußpunkt, Hand vor dem Körper
const WURF_LOS := {
	"diskus": [12, -154.0, 100.0],
	"diskus_teller": [12, -154.0, 100.0],
	"diskus_platte": [12, -154.0, 100.0],
	"speer": [9, -160.0, 60.0]
}


static func _wurf_beginnt(anim: StringName) -> void:
	if WURF_LOS.has(String(anim)) and _wurf_bild != null and is_instance_valid(C.Max):
		_flug(_wurf_bild, C.Max, String(anim))


static func _flug(tex: Texture2D, werfer: Node2D, anim: String) -> void:
	var los: Array = WURF_LOS[anim]
	await Spiel.get_tree().create_timer((werfer as CQFigur).bild_zeit(anim, los[0])).timeout
	if not is_instance_valid(werfer) or not is_instance_valid(R.current):
		return
	if anim == "speer":
		_speer_fliegt(tex, werfer, los)
		return
	var sp := Sprite2D.new()
	sp.texture = tex
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.scale = Vector2.ONE * clampf(28.0 / maxf(tex.get_width(), 1.0), 0.2, 1.0)
	sp.z_index = 60
	var spr := werfer.get_node_or_null("Sprite2D") as Sprite2D
	var richtung := -1.0 if (spr and spr.flip_h) else 1.0
	var start: Vector2 = werfer.position + Vector2(los[2] * richtung, los[1])
	sp.position = start
	R.current.add_child(sp)
	var ziel := start + Vector2(420.0 * richtung, -40.0)
	var t := sp.create_tween().set_parallel()
	t.tween_method(
		func(k: float): sp.position = start.lerp(ziel, k) + Vector2(0, -90.0 * sin(PI * k)),
		0.0,
		1.0,
		1.3
	)
	t.tween_property(sp, "rotation", TAU * 2.0 * richtung, 1.3)
	t.tween_property(sp, "scale", sp.scale * 0.5, 1.3)
	await t.finished
	sp.queue_free()


## „Der Speer steigt, der Wind trägt ihn“: steiler Bogen aus dem Bild, die Spitze zeigt immer in Flugrichtung
static func _speer_fliegt(tex: Texture2D, werfer: Node2D, los: Array) -> void:
	var sp := Sprite2D.new()
	sp.texture = tex
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = 60
	var spr := werfer.get_node_or_null("Sprite2D") as Sprite2D
	var richtung := -1.0 if (spr and spr.flip_h) else 1.0
	sp.scale = Vector2(richtung, 1.0)
	var start: Vector2 = werfer.position + Vector2(los[2] * richtung, los[1])
	R.current.add_child(sp)
	# „… und verschwindet im Kampfrichterzelt“: ohne Bestechung endet der Flug im Zelt, sonst weit draußen
	var weg := Vector2(560.0 * richtung, -60.0)
	var bogen := 200.0
	var dauer := 2.4
	if richtung < 0.0 and start.x > ZELT.x + 60.0 and not Zustand.geloest("R6b"):
		weg = ZELT - start
		bogen = 130.0
		dauer = 1.6
	var flug := func(k: float) -> void:
		sp.position = start + weg * k + Vector2(0.0, -bogen * k * (1.0 - k))
		sp.rotation = atan2(weg.y - bogen + 2.0 * bogen * k, absf(weg.x)) * richtung
	flug.call(0.0)
	var t := sp.create_tween()
	t.tween_method(flug, 0.0, 1.0, dauer)
	await t.finished
	sp.queue_free()
