@tool
extends CQRaum
# Raum „Taverne“ (taverne). Angelegt vom Godot-Bau nach dem Bauplan; ab hier handgeschrieben.
# CQRaum stellt Spieler und Figuren auf, wendet den Zustand an und speichert automatisch.
# Eigene Szenen: _raum_betreten() und _nach_uebergang() überschreiben.

const Data := preload("room_taverne_state.gd")

var state: Data = load("res://game/rooms/taverne/room_taverne.tres")

var _erster_besuch := false


func _raum_betreten(erster_besuch: bool) -> void:
	_erster_besuch = erster_besuch


## Minka sitzt am Topf bis R1a; Humbert ist im Keller zwischen R1b und R1c; Berta sitzt nach der
## Laute auf dem Dachbalken.
func _zustand_anwenden() -> void:
	super()
	Spiel.figur_hier("Minka", not Zustand.geloest("R1a"))
	Spiel.figur_hier("Humbert", not humbert_im_keller())
	if humbert_im_keller():
		_krug_zeigen(true)
	# Berta flieht vor Max' Lautenspiel auf den Dachbalken (TAV 1590) und bleibt dort
	if Zustand.ist("W1_BERTA_WEG") and has_character("Huhn") and has_marker("HuhnBalken"):
		Spiel.hinstellen(C.Huhn, get_marker_position("HuhnBalken"))


func humbert_im_keller() -> bool:
	return Zustand.geloest("R1b") and not Zustand.geloest("R1c")


## Erstes Betreten (skript/welt-1.md, Abschnitt 3): Pixel springt auf den Balken, und der
## Figurenwechsel wird freigeschaltet (Rätsel 1a lehrt ihn).
func _nach_uebergang() -> void:
	if not _erster_besuch:
		# Spielt Max, sitzt Pixel wieder auf seinem Balken (Zuruf 1630 „Pixel auf dem Balken“)
		if C.player == C.Max and Zustand.ist("W1_WECHSEL_FREI") and has_character("Pixel"):
			Spiel.hinstellen(C.Pixel, get_marker_position("Balken"))
		return
	_erster_besuch = false
	await (
		Spiel
		. szene(
			[
				Spiel.z("HUM", "W1_TAV_HUM_0010"),
				Spiel.z("MAX", "W1_TAV_MAX_0020"),
				Spiel.z("HUM", "W1_TAV_HUM_0030"),
				Spiel.z("NAR", "W1_TAV_NAR_0040"),
				_pixel_auf_den_balken,
				Spiel.z("PIX", "W1_TAV_PIX_0050"),
				Spiel.z("MAX", "W1_TAV_MAX_0060"),
				Spiel.z("GOL", "W1_TAV_GOL_0070"),
			]
		)
	)
	_pixel_auf_den_balken()


## Pixel springt sichtbar hinauf (Sebastian, 14. November 2026): über die Kiste neben dem Korb und
## den Rahmen des Wandbretts auf den Dachbalken. Nach dem Überspringen sitzt er gleich oben.
const BALKEN_WEG := [Vector2(352, 232), Vector2(356, 205), Vector2(300, 67)]  # Zwischenlandung auf der Kistenkante, nicht im Hühnerkorb (Review Fund 27)


func _pixel_auf_den_balken() -> void:
	if not has_character("Pixel"):
		return
	var oben := get_marker_position("Balken")
	if C.Pixel.position.distance_to(oben) > 2.0 and not Spiel.testmodus and not E.cutscene_skipped:
		C.Pixel.idle_animation = (
			"stehen" if C.Pixel.get_node("AnimationPlayer").has_animation("stehen") else "idle"
		)
		await C.Pixel.walk_to(BALKEN_WEG[0])
		await C.Pixel.springen_zu(BALKEN_WEG[1], 18.0, 0.32)
		await C.Pixel.springen_zu(BALKEN_WEG[2], 26.0, 0.5)
		await C.Pixel.springen_zu(oben, 12.0, 0.28)
		C.Pixel.idle_animation = "idle"
		C.Pixel._play_idle()
	Spiel.hinstellen(C.Pixel, oben)
	Zustand.setze("W1_WECHSEL_FREI")


## Die ersten beiden Wechsel haben eigene Zeilen (0080, 0090), danach der Pool (WECH).
func _figur_gewechselt(neu: PopochiuCharacter) -> bool:
	var n: int = int(Zustand.wert("W1_TAVERNE_WECHSEL", 0))
	if n >= 2:
		return false
	Zustand.setze_wert("W1_TAVERNE_WECHSEL", n + 1)
	if neu == C.Pixel:
		await Spiel.sagen("PIX", "W1_TAV_PIX_0080")
	else:
		await Spiel.sagen("MAX", "W1_TAV_MAX_0090")
	return true


## R1a: Pixel umgarnt Minka (0940–1000). Aufgerufen von Minka.
func r1a_loesen() -> void:
	await (
		Spiel
		. szene(
			[
				Spiel.z("MIN", "W1_TAV_MIN_0940"),
				_pixel_umgarnt_minka,
				Spiel.z("PIX", "W1_TAV_PIX_0950"),
				Spiel.z("MIN", "W1_TAV_MIN_0960"),
				Spiel.z("PIX", "W1_TAV_PIX_0970"),
				Spiel.z("MIN", "W1_TAV_MIN_0980"),
				_minka_geht_hinaus,
				Zustand.loese.bind("R1a"),
				_zustand_anwenden,
				Spiel.z("MAX", "W1_TAV_MAX_0990"),
				Spiel.z("PIX", "W1_TAV_PIX_1000"),
			]
		)
	)
	Zustand.loese("R1a")
	_zustand_anwenden()
	await _keiner_guckt()


## Pixel umgarnt Minka (W1-B04, 0950 „Umgarnen-Animation beginnt“). Minka ist in Pixels Bildern
## mitgemalt (rechts neben ihm, 40 Pixel rechts der Bildmitte): Pixel geht so neben Minka, dass die
## gemalte Minka auf der echten steht, und die echte Minka ist für die Dauer der Bewegung weg
## (Entscheidung 7, gesten-regie-entscheidungen.md).
const MINKA_IM_BILD := 40.0


func _pixel_umgarnt_minka() -> void:
	if (
		CQFigur.gesten_aus()
		or not has_character("Minka")
		or not has_character("Pixel")
		or not C.Pixel.hat_animation("minka_umgarnen")
	):
		return
	var m: Vector2 = C.Minka.position
	await C.Pixel.laufen_zu(Vector2(m.x - MINKA_IM_BILD * C.Pixel.scale.x, m.y), 60.0)
	C.Pixel.schauen_zu(m.x + 100.0)
	C.Minka.visible = false
	await C.Pixel.geste("minka_umgarnen")
	C.Minka.visible = true
	# R5-AN-55: Die Bewegung endet neben Minka, dort setzt Pixel sich und schaut sie an
	C.Pixel.schauen_zu(m.x)


## Minka steht auf und geht zur Tür hinaus (0980 „folgt Pixel nach draußen“), Review Fund 18.
func _minka_geht_hinaus() -> void:
	if not has_character("Minka"):
		return
	var tuer := get_marker_position("VonDorfplatz")
	# Minka sitzt vor dem Tresen auf dem Boden: erst schräg in den Raum, dann zur Tür
	await C.Minka.laufen_zu(Vector2(C.Minka.position.x + 120.0, 300.0), 80.0)
	await C.Minka.laufen_zu(tuer, 85.0)  # Beine laufen bis 87 px/s mit (PixelLab-Gang)
	await C.Minka.ausblenden_und_weg()


## R1b: Humbert holt den Schicksalsberg (0600, 0610). Aufgerufen vom Gespräch.
func r1b_loesen() -> void:
	var minka_da := has_character("Minka")
	await Spiel.sagen("HUM", "W1_TAV_HUM_0600")
	# Krug auf den Tresen, dann zur Kellertür dahinter, Riegel auf, hinein (Sebastian, 25. Dezember 2026)
	if has_character("Humbert"):
		await _humbert_in_den_keller()
	Zustand.loese("R1b")
	_zustand_anwenden()
	if minka_da:
		await Spiel.sagen("PIX", "W1_TAV_PIX_0610")
	await _keiner_guckt()


## Sind Minka und Humbert beide weg, sagt Pixel es einmal laut (Review Fund 6): Jetzt ist die
## Gelegenheit für Gollos Rätselspiel.
func _keiner_guckt() -> void:
	if (
		Zustand.geloest("R1a")
		and Zustand.geloest("R1b")
		and not Zustand.geloest("R1c")
		and not Zustand.ist("W1_TAV_KEINER_GUCKT")
	):
		Zustand.setze("W1_TAV_KEINER_GUCKT")
		await Spiel.sagen("PIX", "W1_TAV_PIX_1105")


## R1c: das Rätselspiel mit Gollo, Humbert kommt zurück (1120–1330). Aufgerufen von Gollo.
func r1c_loesen(mit_frage := true) -> void:
	await _max_rechts_von_gollo()
	await (
		Spiel
		. szene(
			(
				([Spiel.z("MAX", "W1_TAV_MAX_1120")] if mit_frage else [])
				+ [
					Spiel.z("GOL", "W1_TAV_GOL_1130"),
					Spiel.z("GOL", "W1_TAV_GOL_1140"),
					Spiel.z("MAX", "W1_TAV_MAX_1150"),
					Spiel.z("GOL", "W1_TAV_GOL_1160"),
					Spiel.z("MAX", "W1_TAV_MAX_1170"),
					Spiel.z("GOL", "W1_TAV_GOL_1180"),
					Spiel.z("MAX", "W1_TAV_MAX_1190"),
					Spiel.z("PIX", "W1_TAV_PIX_1200"),
					Spiel.z("GOL", "W1_TAV_GOL_1210"),
					_ring_fliegt,
					Spiel.z("GOL", "W1_TAV_GOL_1220"),
					Spiel.geben.bind("Goldmuenze"),
					Spiel.z("MAX", "W1_TAV_MAX_1230"),
					Spiel.z("NAR", "W1_TAV_NAR_1240"),
					Zustand.loese.bind("R1c"),
					_zustand_anwenden,
					_humbert_kommt_hoch,
					Spiel.z("HUM", "W1_TAV_HUM_1250"),
					Spiel.z("HUM", "W1_TAV_HUM_1260"),
					Spiel.z("HUM", "W1_TAV_HUM_1270"),
					Spiel.z("HUM", "W1_TAV_HUM_1280"),
					Spiel.geben.bind("Kaesefondue"),
					Spiel.z("MAX", "W1_TAV_MAX_1290"),
					Spiel.z("PIX", "W1_TAV_PIX_1300"),
					Spiel.z("MAX", "W1_TAV_MAX_1310"),
					Spiel.z("PIX", "W1_TAV_PIX_1320"),
					Spiel.z("MAX", "W1_TAV_MAX_1330"),
				]
			)
		)
	)
	# Falls die Szene übersprungen wurde
	await Spiel.geben("Goldmuenze")
	await Spiel.geben("Kaesefondue")
	Zustand.loese("R1c")
	_zustand_anwenden()


## Gollo wirft den Ring im Bogen in den Fondue-Topf; dort zischt eine kleine Dampfwolke
## (Review Fund 18; vorher geschah an dieser Stelle nichts).
## Humbert und der Keller (W1-B05, Sebastian 25. Dezember 2026): Er steht hinter dem Tresen, stellt den
## Krug an der freien Stelle ab, greift den Riegel und verschwindet durch die Tür nach unten.
## Humberts Füße beim Abstellen, Blick nach rechts: Der Krug steht dann mitten auf der Platte zwischen dem Holzkrug
## und dem Topf (vorher links an der Hinterkante, er schwebte vor dem Dunkel darunter; Sebastian, 28. Dezember 2026)
const KRUG_STAND := Vector2(162, 244)
const TUER_STAND := Vector2(127, 226)  # hier liegt seine Hand auf dem Riegel (neues Bild vom 31.12.2026)
const SCHWELLE_Y := 217.0  # auf dieser Höhe geht er durch die Tür
const TUER_ECKE := Vector2(141, 95)
const TUER_MITTE := 171.0
const DUCKEN := 42.0  # so weit bückt er sich, bis der Kopf unter den Türsturz passt
const HOME_HUMBERT := Vector2(150, 232)

var _krug: Sprite2D
var _tuerblatt: Sprite2D


func _ding(bild: String, stelle: Vector2, tiefe: float) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = load("res://grafik/props/%s.png" % bild)
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	s.centered = false
	s.position = Vector2(stelle.x, tiefe)
	s.offset = Vector2(0, stelle.y - tiefe)
	$Props.add_child(s)
	return s


## Der Krug auf dem Tresen, solange Humbert unten ist
func _krug_zeigen(ja: bool) -> void:
	if is_instance_valid(_krug):
		_krug.visible = ja
		return
	if not ja:
		return
	_krug = _ding("w1_krug", Vector2.ZERO, 246.0)
	var k := absf(C.Humbert.scale.x)
	_krug.modulate = aktuelles_licht()
	_krug.scale = Vector2(k, k)
	_krug.position = Vector2(KRUG_STAND.x + (50.0 - _krug.texture.get_width()) * k, 246.0)
	_krug.offset = Vector2(0, (KRUG_STAND.y - 246.0) / k - 71.0 - 27.0)


## Hand und Krug liegen beim Abstellen vor der Tresenkante, der Rest von Humbert bleibt dahinter.
func _krug_in_der_hand(sp: Sprite2D) -> Sprite2D:
	var hand := Sprite2D.new()
	hand.texture = sp.texture
	hand.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	hand.region_enabled = true
	hand.modulate = aktuelles_licht()
	hand.centered = false
	var k := absf(C.Humbert.scale.x)
	hand.scale = Vector2(k, k)
	hand.position = Vector2(KRUG_STAND.x, 246.0)
	hand.offset = Vector2(130.0 - 109.0, (KRUG_STAND.y - 246.0) / k - 206.0)
	$Props.add_child(hand)
	var letztes: int = C.Humbert.sheet_bild("keller", 5)
	var folgen := func():
		hand.region_rect = Rect2(sp.frame * 218 + 130, 0, 27, 136)
		hand.visible = sp.frame != letztes
		_krug_zeigen(sp.frame == letztes)
	sp.frame_changed.connect(folgen)
	hand.tree_exiting.connect(func(): sp.frame_changed.disconnect(folgen))
	folgen.call()
	return hand


func _krug_bewegen(aufnehmen: bool) -> void:
	var hum := C.Humbert as CQFigur
	hum.schauen_zu(400.0)
	var ap := hum.get_node("AnimationPlayer") as AnimationPlayer
	var hand: Sprite2D
	if aufnehmen:
		hum.geste_laeuft = true
		ap.play("keller", -1, -1.0, true)
		ap.advance(0.0)
		hand = _krug_in_der_hand(hum.get_node("Sprite2D"))
		await ap.animation_finished
		hum.geste_laeuft = false
	else:
		hand = _krug_in_der_hand(hum.get_node("Sprite2D"))
		await hum.geste("keller", true, CQFigur.GESTE_HALTEN)
		await get_tree().create_timer(0.15).timeout
		hum.geste_ende()
	hand.queue_free()
	_krug_zeigen(not aufnehmen)


## 0 = zu, 1 = offen: Das Blatt schwenkt an den linken Scharnieren nach vorn und wird dabei schmal.
func _tuer_stellen(auf: float) -> void:
	_tuerblatt.scale.x = roundf(lerpf(59.0, 8.0, auf)) / 59.0
	_tuerblatt.modulate = Color.WHITE.lerp(Color(0.6, 0.55, 0.6), auf)


func _tuer_bewegen(von: float, bis: float, dauer: float) -> void:
	var t := create_tween()
	t.tween_method(_tuer_stellen, von, bis, dauer)
	await t.finished


## Eine Kopie von Humbert, die sich bückt und durch die Öffnung hinabsteigt (oder rückwärts herauf).
func _humbert_durch_die_tuer(hinein: bool) -> void:
	var hum := C.Humbert as CQFigur
	var sp := hum.get_node("Sprite2D") as Sprite2D
	var maske := Polygon2D.new()
	var e := TUER_ECKE - Vector2(0, 157)
	maske.polygon = PackedVector2Array(
		[
			e,
			e + Vector2(59, 0),
			e + Vector2(59, 39),
			e + Vector2(55, 39),
			e + Vector2(55, 93),
			e + Vector2(0, 93)
		]
	)
	maske.position = Vector2(0, 157)
	maske.clip_children = CanvasItem.CLIP_CHILDREN_ONLY
	var kopie := Sprite2D.new()
	kopie.texture = sp.texture
	kopie.hframes = sp.hframes
	kopie.vframes = sp.vframes
	kopie.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	kopie.scale = hum.scale.abs()
	kopie.frame = hum.sheet_bild("gehen_leer", 0)
	kopie.centered = sp.centered
	var licht := aktuelles_licht()
	hum.visible = false
	$Props.add_child(maske)
	$Props.add_child(kopie)
	var stelle := func(k: float):
		# k 0..1 bücken (vor der Wand), 1..2 hinabsteigen (hinter der Öffnung)
		var drin := k > 1.0
		var eltern: Node = maske if drin else $Props
		if kopie.get_parent() != eltern:
			kopie.reparent(eltern, false)
		var tief := DUCKEN * minf(k, 1.0) + 95.0 * maxf(k - 1.0, 0.0)
		var x := lerpf(TUER_STAND.x, TUER_MITTE, minf(k, 1.0))
		kopie.frame = hum.sheet_bild("gehen_leer", int(k * 9.0) % 12)
		var y := lerpf(TUER_STAND.y, SCHWELLE_Y, minf(k, 1.0))
		kopie.position = Vector2(roundf(x), roundf(y))
		if drin:
			kopie.position.y = SCHWELLE_Y - 157.0
		kopie.offset = sp.offset + Vector2(0, roundf(tief / kopie.scale.y))
		kopie.modulate = licht.lerp(Color(0.25, 0.18, 0.22), clampf((k - 0.8) * 1.2, 0.0, 1.0))
	stelle.call(0.0 if hinein else 2.0)
	var t := create_tween()
	t.tween_method(stelle, 0.0 if hinein else 2.0, 2.0 if hinein else 0.0, 2.6)
	await t.finished
	maske.queue_free()
	kopie.queue_free()
	hum.visible = not hinein


func _humbert_in_den_keller() -> void:
	var hum := C.Humbert as CQFigur
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or CQFigur.gesten_aus()
		or not hum.hat_animation("tuer_griff")
	):
		Spiel.figur_hier("Humbert", false)
		return
	await hum.laufen_zu(KRUG_STAND, 90.0)
	await _krug_bewegen(false)
	await hum.laufen_zu(TUER_STAND, 78.0, "gehen_leer")
	hum.schauen_zu(400.0)
	var offen := _ding("w1_kellertuer_offen", TUER_ECKE, 155.0)
	_tuerblatt = _ding("w1_kellertuer_blatt", TUER_ECKE, 156.0)
	await hum.geste("tuer_griff", true, CQFigur.GESTE_HALTEN)
	await _tuer_bewegen(0.0, 1.0, 0.5)
	hum.geste_ende()
	await _humbert_durch_die_tuer(true)
	await _tuer_bewegen(1.0, 0.0, 0.35)
	offen.queue_free()
	_tuerblatt.queue_free()
	Spiel.figur_hier("Humbert", false)
	hum.visible = true  # aus dem Raum genommen; beim nächsten Auftritt wieder sichtbar


## Zurück mit dem Fondue: Tür auf, herauf, Tür zu, Krug nehmen, an seinen Platz.
func _humbert_kommt_hoch() -> void:
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not has_character("Humbert")
		or CQFigur.gesten_aus()
	):
		_krug_zeigen(false)
		return
	var hum := C.Humbert as CQFigur
	if not hum.hat_animation("tuer_griff"):
		return
	hum.visible = false
	hum.position = TUER_STAND
	_krug_zeigen(true)
	var offen := _ding("w1_kellertuer_offen", TUER_ECKE, 155.0)
	_tuerblatt = _ding("w1_kellertuer_blatt", TUER_ECKE, 156.0)
	await _tuer_bewegen(0.0, 1.0, 0.4)
	hum.schauen_zu(400.0)
	await _humbert_durch_die_tuer(false)
	await hum.geste("tuer_griff", true, CQFigur.GESTE_HALTEN)
	await _tuer_bewegen(1.0, 0.0, 0.4)
	hum.geste_ende()
	offen.queue_free()
	_tuerblatt.queue_free()
	await hum.laufen_zu(KRUG_STAND, 78.0, "gehen_leer")
	await _krug_bewegen(true)
	await hum.laufen_zu(HOME_HUMBERT, 90.0)
	hum.schauen_zu(400.0)


## R5-AN-56: Für den Ringwurf steht Max rechts neben Gollo, nicht zwischen Kamera und Topf.
func _max_rechts_von_gollo() -> void:
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not has_character("Gollo")
		or not is_instance_valid(C.player)
	):
		return
	var ziel := C.Gollo.position + Vector2(90.0 * absf(C.Gollo.scale.x), 0.0)
	var weg := get_navigation_path(C.player.position, ziel)
	if weg.is_empty() or weg[-1].distance_to(ziel) > 4.0:
		return
	await C.player.walk_to(ziel)
	if C.player.has_method("schauen_zu"):
		C.player.schauen_zu(C.Gollo.position.x)


func _ring_fliegt() -> void:
	if Spiel.testmodus or E.cutscene_skipped or not has_character("Gollo"):
		return
	var ring := Sprite2D.new()  # W1-G09: goldener Ring (tools/nacharbeit/kerze_ring.py)
	ring.texture = load("res://grafik/props/w1_ring.png")
	ring.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	ring.z_index = 40
	var start: Vector2 = C.Gollo.position + Vector2(0, -60)
	var ziel := Vector2(225, 128)  # Fondue-Topf auf dem Tresen
	ring.position = start
	add_child(ring)
	var t := create_tween()
	t.tween_method(
		func(k: float):
			ring.position = start.lerp(ziel, k) + Vector2(0, -sin(k * PI) * 55.0)
			ring.rotation = k * TAU * 2.0,
		0.0,
		1.0,
		0.8
	)
	await t.finished
	ring.queue_free()
	CQEffekte.rauchwolke(self, ziel + Vector2(0, 6), 26.0)
	await get_tree().create_timer(0.5).timeout
