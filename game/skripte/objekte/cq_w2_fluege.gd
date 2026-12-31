class_name CQW2Fluege
extends Object
## Was in Welt 2 durch die Luft fliegt: die ungeölten Sandalen am Start, Speer und Diskus am Finaltag
## (Runde 9, 28.12.2026, aus welt_2.gd herausgezogen), Socke und Formulare im Amt, das Gewand des Archimedes und der
## Feigensetzling in Max' Hand (seit 30.12.2026 auch hier).
## Alles läuft neben dem Satz her.

## Eingang des Kampfrichterzelts im Raum „stadion“
const ZELT := Vector2(482, 178)
const BERG := Vector2(588, 168)  # Mitte des Formularbergs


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
	"speer": [11, -142.0, 84.0]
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


## „Die Socke wirbelt durch den Berg“: Max wirft sie, sie fliegt aus seiner Hand hinein, dreht ihre Runden und
## kommt zurück; so lange hält er den Arm ausgestreckt und fängt sie wieder.
static func socke_wirbelt() -> void:
	if CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return
	var sp := Sprite2D.new()
	sp.texture = load("res://grafik/gegenstaende/socke.png")
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.scale = Vector2(0.8, 0.8)
	sp.z_index = 40
	R.current.add_child(sp)
	var seite := signf(BERG.x - C.Max.position.x)
	var hand: Vector2 = C.Max.position + Vector2(20.0 * seite, -78)
	var wurf := 0.0
	if C.Max is CQFigur and C.Max.hat_animation("benutzen"):
		C.Max.schauen_zu(BERG.x)
		C.Max.geste("benutzen", false, CQFigur.GESTE_HALTEN, 1, 2)
		hand = C.Max.position + Vector2(47.0 * seite, -104.0) * absf(C.Max.scale.y)
		wurf = 0.35  # bis der Arm vorn ist
		sp.visible = false
	var runde := func(k: float) -> Vector2:
		return (
			BERG
			+ Vector2(cos(k * TAU * 3.0 + PI) * 44.0, sin(k * TAU * 3.0) * 30.0 + 56.0 - 110.0 * k)
		)
	var flug := func(t: float) -> void:
		var ort: Vector2 = runde.call(clampf((t - 0.12) / 0.74, 0.0, 1.0))
		if t < 0.12:
			ort = hand.lerp(ort, t / 0.12)
		elif t > 0.86:
			ort = ort.lerp(hand, (t - 0.86) / 0.14)
		sp.position = ort.round()
		sp.rotation = snappedf(t * TAU * 7.0, PI / 4.0)
	var tw := sp.create_tween()
	tw.tween_interval(wurf)
	tw.tween_callback(sp.show)
	tw.tween_method(flug, 0.0, 1.0, 3.4)
	for i in 4:  # Staub, solange sie im Berg ihre Runden dreht
		(
			tw
			. parallel()
			. tween_callback(berg_staub.bind(Vector2(560 + 24 * (i % 3), 210 - 30 * i)))
			. set_delay(0.6 + 0.6 * i)
		)
	if wurf > 0.0:
		tw.tween_callback(C.Max.geste_ende)
	tw.tween_callback(sp.queue_free)


static func berg_staub(ort: Vector2) -> void:
	if is_instance_valid(R.current) and not CQFigur.gesten_aus():
		CQEffekte.bildfolge(
			R.current, "res://grafik/ambiente/effekt_staubwolke.png", 5, ort, 8.0, 39, 0.2, 1.0
		)


## „Rollen fliegen“: lose Formulare und Rollen springen im Bogen aus dem Berg und bleiben an seinem Fuß liegen.
## Blatt props/w2_formulare_lose.png (tools/nacharbeit/raeume_2712.py): vier Flugbilder, eins am Boden, die Rolle.
static func rollen_fliegen() -> void:
	if CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return
	# Start am Berg, Landung am Boden, Verzögerung, Rolle
	for r in [
		[Vector2(560, 150), Vector2(452, 286), 0.0, false],
		[Vector2(600, 130), Vector2(622, 292), 0.15, false],
		[Vector2(570, 170), Vector2(478, 306), 0.3, true],
		[Vector2(585, 120), Vector2(498, 280), 0.45, false],
		[Vector2(610, 160), Vector2(590, 304), 0.6, true],
		[Vector2(575, 140), Vector2(430, 300), 0.8, false],
		[Vector2(595, 150), Vector2(562, 318), 1.0, false]
	]:
		var sp := Sprite2D.new()
		sp.texture = load("res://grafik/props/w2_formulare_lose.png")
		sp.hframes = 6
		sp.frame = 5 if r[3] else 0
		sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		sp.z_index = 40
		sp.visible = false
		sp.position = r[0]
		R.current.add_child(sp)
		var flug := func(k: float) -> void:
			sp.visible = true
			sp.position = (r[0].lerp(r[1], k) + Vector2(0, -260.0 * k * (1.0 - k))).round()
			if r[3]:
				sp.rotation = snappedf(k * TAU * 1.5, PI / 4.0)
			else:
				sp.frame = int(k * 11.0) % 4
		var t := sp.create_tween()
		t.tween_interval(r[2])
		t.tween_method(flug, 0.0, 1.0, 1.1)
		t.tween_callback(
			func():
				sp.z_index = 0
				sp.rotation = 0.0
				sp.frame = 5 if r[3] else 4
		)


## Archimedes wirft sein Gewand ab: Es fliegt hinter ihn und bleibt liegen, bis er es wieder anzieht. Vorher stand
## er von einem Bild aufs nächste im Handtuch da (30.12.2026).
static func gewand(arc: CQFigur) -> void:
	if CQFigur.gesten_aus():
		return
	var g := Sprite2D.new()
	g.name = "Gewand"
	g.texture = load("res://grafik/props/w2_chiton.png")
	g.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	g.scale = arc.scale.abs()
	g.modulate = R.current.aktuelles_licht()
	g.position = arc.position + Vector2(-12, -96)
	R.current.get_node("Props").add_child(g)
	g.z_index = arc.z_index + 1
	await CQFigur.flugbahn(g, arc.position + Vector2(-96, 6), 46.0, 0.75)
	if is_instance_valid(g):
		g.texture = load("res://grafik/props/w2_chiton_liegt.png")
		g.position.y += 10.0
		g.z_index = 0


## „den ein Kind Max in die Hand drückt“: Max hält die Hand auf, der Topf steht darin, bis er ihn einsteckt
## (30.12.2026: vorher stand er nur da). Die Hand liegt im Blatt 46 px vor und 103 px über dem Fußpunkt.
static func setzling_in_der_hand() -> void:
	var m := C.get_character("Max") as CQFigur
	if CQFigur.gesten_aus() or m == null or not m.is_inside_tree():
		return
	var sp := m.get_node("Sprite2D") as Sprite2D
	var topf := Sprite2D.new()
	topf.texture = load("res://grafik/gegenstaende/feigensetzling_feigensetzling.png")
	topf.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	topf.scale = m.scale.abs()
	topf.modulate = R.current.aktuelles_licht()
	var vor := -1.0 if sp.flip_h else 1.0
	topf.position = Vector2(roundf(m.position.x + vor * 46.0 * topf.scale.x), m.position.y + 0.5)
	topf.offset = Vector2(0, -103.0 - topf.texture.get_height() / 2.0)
	topf.visible = false
	R.current.get_node("Props").add_child(topf)
	var offen := m.sheet_bild("hand_hinhalten", 4)  # gezählt ab dem ersten benutzten Bild
	sp.frame_changed.connect(
		func():
			if not is_instance_valid(topf):
				return
			if topf.visible and sp.frame != offen:
				topf.queue_free()
			else:
				topf.visible = sp.frame == offen
	)
