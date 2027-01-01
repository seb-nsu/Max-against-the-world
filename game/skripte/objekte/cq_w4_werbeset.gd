class_name CQW4Werbeset
extends Object
## Werbeset (Welt 4): was zwischen Max und Dr. Werbepause hin und her geht (31.12.2026, Sebastian: „die Bananenschale
## erscheint einfach“, „das Springen wirkt gekünstelt“, „das Handy erscheint irgendwann einfach in der Hand“).
## Max wirft die Schale vor das Podest, Werbepause geht hinunter, rutscht durch die Kulisse und kommt mit den Füßen
## voran wieder hindurch. Das Handy fliegt in einem Bogen hin und zurück. Alles läuft neben den Sätzen her; im
## Testmodus und beim Überspringen bleibt es aus.

## Werbepause steht auf dem Podest. Ausrutschen soll er auf dem freien Boden davor, damit er und die Schale nicht über
## Sessel und Max liegen; danach steht er wieder oben (Sebastian 27.12.2026).
const PODEST := Vector2(693, 271)
const BODEN_Y := 306.0
const RUTSCHPLATZ := Vector2(750, BODEN_Y)  # so liegt die Schale vor Siegfried, nicht auf seinen Schuhen
const KANTE := Vector2(722, 742)  # zwischen diesen beiden x steigt er vom Podest auf den Boden
const HINTER_DER_KULISSE := 330.0  # so weit rutscht er nach rechts, dann ist er ganz aus dem Bild
const ZURUECK := Vector2(782, BODEN_Y)  # hier bleibt er nach der Rutschpartie liegen
const DRAUSSEN_X := 1090.0  # erst einmal aus dem Bild; hier dreht er sich um und ruft seinen letzten Satz
const TASTE_FAELLT_X := 752.0
const TASTE_BODEN := Vector2(790, 312)
const TASTE_ZIEL := Vector2(985, 331)  # Prop „TasteSendersuchlauf“ am rechten Ende der Comic-Panels
const SCHALE_BILD := "res://grafik/props/w4_bananenschale.png"
const HANDY_BILD := "res://grafik/props/w4_handy.png"
const SCHRITT := 155.0 / 1.2  # Schrittlänge im Blatt je Sekunde („gehen“, 25 Bilder zu 48 ms)
## Lage im Blatt, gemessen vom Fußpunkt (Blickrichtung rechts)
const SCHALE_LIEGT := Vector2(91, -17)  # „ausrutschen“, Bild 0
const SCHALE_FLIEGT := Vector2(158, -68)  # Bild 7, danach ist sie aus dem Blatt
const MAX_HAND := Vector2(72, -115)  # „benutzen“, Bild 4
## Wurf (1.1.2027, Sebastian: „max wirft nicht“, „das Fangen und Werfen sieht noch nicht passend aus“): Lage der Schale
## in Max' Hand je Bild von „werfen“, danach ist sie los. Der Käsemann hat sie im Blatt selbst in der Hand.
const WURF_HAND: Array[Vector2] = [
	Vector2(7, -92), Vector2(-25, -139), Vector2(-56, -162), Vector2(-76, -169), Vector2(-82, -160)
]
const WURF_LOS := Vector2(96, -128)  # Bild 5; Käsemann ab Bild 11
const WURF_LOS_KAESEMANN := Vector2(122, -140)
## „fangen“: Hände offen vor der Brust ab Bild 2, dann zur Tasche; mit dem letzten Bild steckt sie ein
const FANG_HAND: Array[Vector2] = [
	Vector2(36, -124),
	Vector2(34, -122),
	Vector2(29, -117),
	Vector2(27, -112),
	Vector2(26, -108),
	Vector2(25, -103),
	Vector2(25, -97),
	Vector2(24, -86)
]
const BOMBE_BILD := "res://grafik/gegenstaende/bananenschale_stinkbombe.png"
const BOMBE_PLATZT := Vector2(0, -78)  # vor Werbepauses Bauch, dort steht danach die Stinkwolke
const MAX_HAND_FLACH := Vector2(49, -106)  # „hand_hinhalten“, Bild 5
const WER_HAND := Vector2(17, -136)  # „handy_nehmen“, Bild 6
const WER_ANFLUG := Vector2(87, -150)  # Bild 10: Ab hier fliegt das Handy im Blatt selbst bis in die Hand

static var _schale: Sprite2D = null
static var _weg: Tween = null
static var _flieht := false
static var _taste: Sprite2D = null
static var _teil := 0  # zählt die Abschnitte der Rutschpartie: Wer schnell weiterklickt, bricht den alten ab


static func werbepause() -> CQFigur:
	var w = C.get_character("DrWerbepause")
	if CQFigur.gesten_aus() or not w is CQFigur or not w.is_inside_tree():
		return null
	return w


static func _richtung(f: CQFigur) -> float:
	return -1.0 if (f.get_node("Sprite2D") as Sprite2D).flip_h else 1.0


## Punkt an der Figur (Lage im Blatt) in Raumkoordinaten
static func _punkt(f: CQFigur, lage: Vector2) -> Vector2:
	return f.position + Vector2(lage.x * _richtung(f), lage.y) * f.scale.abs()


static func _ding(pfad: String, groesse: float) -> Sprite2D:
	var sp := Sprite2D.new()
	sp.texture = load(pfad)
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.scale = Vector2(groesse, groesse)
	sp.z_index = 40
	R.current.add_child(sp)
	return sp


static func _warten(sekunden: float) -> void:
	await E.get_tree().create_timer(maxf(0.0, sekunden)).timeout


## Fliegt im Bogen von a nach b; drehung in ganzen Umdrehungen.
static func _bogen(
	ding: Node2D, a: Vector2, b: Vector2, hoehe: float, dauer: float, drehung := 0.0
) -> void:
	var t := ding.create_tween()
	t.tween_method(
		func(k: float):
			ding.position = a.lerp(b, k) + Vector2(0, -sin(k * PI) * hoehe)
			ding.rotation = k * TAU * drehung,
		0.0,
		1.0,
		dauer
	)
	await t.finished


## Höhe des Bodens unter Werbepause: oben Podest, dazwischen die Stufe
static func _boden(x: float) -> float:
	return lerpf(PODEST.y, BODEN_Y, clampf((x - KANTE.x) / (KANTE.y - KANTE.x), 0.0, 1.0))


## Geht waagrecht nach x und steigt dabei vom Podest oder hinauf.
static func gehen(w: CQFigur, x: float) -> void:
	if not is_instance_valid(w) or absf(w.position.x - x) < 2.0 or not w.hat_animation("gehen"):
		return
	w.schauen_zu(w.position.x + (100.0 if x > w.position.x else -100.0))
	var dauer := absf(x - w.position.x) / (SCHRITT * w.scale.abs().x)
	w.geste_halten("gehen", dauer, false)
	_weg = w.create_tween()
	_weg.tween_method(
		func(px: float):
			w.position = Vector2(px, _boden(px))
			w.sync_buffered_position(),
		w.position.x,
		x,
		dauer
	)
	await _weg.finished


static func _weg_beenden() -> void:
	_teil += 1
	if _weg != null and _weg.is_valid():
		_weg.kill()
	_weg = null


## Max holt aus und wirft; das Ding liegt ihm bis zum Loslassen in der Hand und fliegt dann im Bogen ins Ziel.
## Beim Käsemann steckt es schon im Blatt und wird erst beim Loslassen sichtbar.
static func _max_wirft(
	ding: Node2D, ziel: Vector2, hoehe: float, dauer: float, drehung: float, anim: String
) -> void:
	var mx := C.Max as CQFigur
	var im_blatt := mx.hat_animation("maske_ab")  # nur der Käsemann hat sie
	var los := 11 if im_blatt else WURF_HAND.size()
	ding.visible = not im_blatt
	mx.geste(anim, false)
	var erst := mx.sheet_bild(anim, 0)
	var sp := mx.get_node("Sprite2D") as Sprite2D
	var mitgehen := _in_der_hand.bind(mx, sp, ding, erst, [] if im_blatt else WURF_HAND)
	mitgehen.call()
	sp.frame_changed.connect(mitgehen)
	while is_instance_valid(ding) and not CQFigur.gesten_aus() and mx.geste_laeuft:
		if sp.frame - erst >= los:
			break
		await sp.frame_changed
	sp.frame_changed.disconnect(mitgehen)
	if CQFigur.gesten_aus() or not is_instance_valid(ding):
		return
	ding.visible = true
	ding.position = _punkt(mx, WURF_LOS_KAESEMANN if im_blatt else WURF_LOS)
	await _bogen(ding, ding.position, ziel, hoehe, dauer, drehung)


## Das Ding liegt zu jedem Bild der Bewegung dort, wo die Hand gerade ist.
static func _in_der_hand(mx: CQFigur, sp: Sprite2D, ding: Node2D, erst: int, lage: Array) -> void:
	var nr := sp.frame - erst
	if nr >= 0 and nr < lage.size() and is_instance_valid(ding) and is_instance_valid(mx):
		ding.position = _punkt(mx, lage[nr])


## Vor „Die gelbe Schale liegt.“: Max wirft sie über den Sessel, sie landet vor dem Podest.
static func schale_werfen() -> void:
	var w := werbepause()
	var mx := C.Max as CQFigur
	if w == null or mx == null:
		return
	if not Spiel.zeile_gesagt.is_connected(_zur_schale):
		Spiel.zeile_gesagt.connect(_zur_schale)
	var gross: float = R.current.skala_bei(BODEN_Y)
	mx.schauen_zu(w.position.x)
	_schale = _ding(SCHALE_BILD, gross)
	_schale.position = _punkt(mx, WURF_HAND[0])
	var platz := RUTSCHPLATZ + SCHALE_LIEGT * gross
	var anim := "werfen_gelb" if mx.hat_animation("werfen_gelb") else "werfen"
	await _max_wirft(_schale, platz, 70.0, 0.75, 1.0, anim)


## Die Stinkbombe fliegt zu Werbepause und platzt vor ihm („PFFFT“ kommt gleich danach).
static func bombe_werfen() -> void:
	var w := werbepause()
	var mx := C.Max as CQFigur
	if w == null or mx == null:
		return
	mx.schauen_zu(w.position.x)
	var bombe := _ding(BOMBE_BILD, mx.scale.abs().x * 1.3)
	bombe.position = _punkt(mx, WURF_HAND[0])
	await _max_wirft(bombe, _punkt(w, BOMBE_PLATZT), 34.0, 0.45, 1.0, "werfen")
	if is_instance_valid(bombe):
		bombe.queue_free()


## Zu den drei Blasen des Erzählers: hingehen, ausrutschen, wieder aufs Podest.
static func _zur_schale(blase: String) -> void:
	var w := werbepause()
	match blase:
		"W4_WERB_NAR_0160":
			if w != null:
				await gehen(w, RUTSCHPLATZ.x)
		"W4_WERB_NAR_0160_2":
			_weg_beenden()
			_schale_weg()
			if w != null:
				_rutschen(w)
		"W4_WERB_NAR_0160_3":
			Spiel.zeile_gesagt.disconnect(_zur_schale)
			if w != null:
				_weg_beenden()
				w.hinstellen(ZURUECK)
				w.schauen_zu(w.position.x - 100.0)
				await w.geste("aufrappeln")
				if is_instance_valid(w) and not CQFigur.gesten_aus():
					await gehen(w, PODEST.x)


static func _schale_weg() -> void:
	if is_instance_valid(_schale):
		_schale.queue_free()
	_schale = null


## „rutscht quer durchs Set, durch die Kulisse, zurück durch die Kulisse“: Er gleitet rechts aus dem Bild, es kracht,
## und er kommt umgedreht mit den Füßen voran wieder herein. Vorher glitt er rückwärts an seinen Platz zurück.
static func _rutschen(w: CQFigur) -> void:
	w.schauen_zu(w.position.x + 100.0)
	w.hinstellen(RUTSCHPLATZ)
	var gross: float = w.scale.abs().x
	var teil := _teil
	await _warten(w.bild_zeit("ausrutschen", 8) - w.bild_zeit("ausrutschen", 1))
	if teil != _teil or not is_instance_valid(w) or CQFigur.gesten_aus():
		return
	_schale_zurueck(_punkt(w, SCHALE_FLIEGT), gross)
	await _warten(w.bild_zeit("ausrutschen", 12) - w.bild_zeit("ausrutschen", 8))
	if teil != _teil or not is_instance_valid(w) or CQFigur.gesten_aus():
		return
	var gleiten := func(x: float):
		w.position.x = x
		w.sync_buffered_position()
	_weg = w.create_tween()
	_weg.tween_method(gleiten, RUTSCHPLATZ.x, RUTSCHPLATZ.x + HINTER_DER_KULISSE, 0.75)
	_weg.tween_callback(_krach)
	_weg.tween_interval(0.55)
	_weg.tween_callback(func(): w.schauen_zu(w.position.x - 100.0))
	_weg.tween_callback(_krach)
	(
		_weg
		. tween_method(gleiten, RUTSCHPLATZ.x + HINTER_DER_KULISSE, ZURUECK.x, 1.0)
		. set_trans(Tween.TRANS_QUAD)
		. set_ease(Tween.EASE_OUT)
	)


static func _krach() -> void:
	if CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return
	Klang.geraeusch("comic_schlag")
	CQEffekte.wackeln(1.6, 0.25)


## Dieselbe Schale fliegt in einem Bogen über Werbepause zurück zu Max, der sie fängt (1.1.2027: Vorher verschwand sie
## oben aus dem Bild und fiel Sekunden später wieder herein, das sah nach einer zweiten Schale aus).
static func _schale_zurueck(von: Vector2, gross: float) -> void:
	var mx := C.Max as CQFigur
	if CQFigur.gesten_aus() or mx == null:
		return
	_schale_weg()
	var schale := _ding(SCHALE_BILD, gross)
	_schale = schale
	const FLUG := 1.15
	var greifen := mx.bild_zeit("fangen", 2)
	_bogen(schale, von, _punkt(mx, FANG_HAND[0]), 130.0, FLUG, -2.0)
	await _warten(FLUG - greifen)
	if CQFigur.gesten_aus() or not is_instance_valid(schale):
		return
	mx.schauen_zu(von.x)
	mx.geste("fangen", false)
	var erst := mx.sheet_bild("fangen", 2)
	var sp := mx.get_node("Sprite2D") as Sprite2D
	await _warten(greifen)
	if is_instance_valid(schale):
		schale.rotation = 0.0
	var mitgehen := _in_der_hand.bind(mx, sp, schale, erst, FANG_HAND)
	sp.frame_changed.connect(mitgehen)
	while is_instance_valid(schale) and not CQFigur.gesten_aus() and mx.geste_laeuft:
		if sp.frame - erst >= FANG_HAND.size():
			break
		await sp.frame_changed
	sp.frame_changed.disconnect(mitgehen)
	if is_instance_valid(schale):
		_schale_weg()


## Danach: warten, bis alles ausgespielt ist, und in jedem Fall wieder oben stehen.
static func aufs_podest() -> void:
	if Spiel.zeile_gesagt.is_connected(_zur_schale):
		Spiel.zeile_gesagt.disconnect(_zur_schale)
	var w = C.get_character("DrWerbepause")
	if not w is CQFigur or not w.is_inside_tree():
		_schale_weg()
		return
	while (
		not CQFigur.gesten_aus()
		and is_instance_valid(w)
		and (w.geste_laeuft or is_instance_valid(_schale))
	):
		await Spiel.get_tree().process_frame
	if is_instance_valid(w) and not CQFigur.gesten_aus() and w.position.distance_to(PODEST) > 2.0:
		await gehen(w, PODEST.x)
	_weg_beenden()
	_schale_weg()
	if is_instance_valid(w):
		w.hinstellen(PODEST)
		w.schauen_zu(C.Max.position.x)


## Der Ton ist weg: Er steigt vom Podest und dreht sich zu Max (vorher ein Sprung auf der Stelle nach hinten).
static func vom_podest() -> void:
	var w := werbepause()
	if w == null:
		return
	await gehen(w, PODEST.x + 62.0)
	if is_instance_valid(w):
		w.schauen_zu(C.Max.position.x)


## Nach dem Wurf der Stinkbombe. Vorher hielt er sich die Nase vor dem Satz, stand dann drei Blasen lang lächelnd da und
## rannte erst danach weg. Jetzt passiert alles zu seiner Blase.
static func stinkbombe() -> void:
	_flieht = false
	_taste = null
	if werbepause() != null and not Spiel.zeile_gesagt.is_connected(_zur_bombe):
		Spiel.zeile_gesagt.connect(_zur_bombe)


static func _zur_bombe(blase: String) -> void:
	var w := werbepause()
	if w == null:
		return
	match blase:
		"W4_WERB_NAR_0200":  # „PFFFT. Grüne Schwaden.“
			w.geste("gestank_flucht", false)
		"W4_WERB_NAR_0200_2":  # „… hält sich die Nase, springt vom Podest und rennt nach rechts aus dem Bild.“
			while w.geste_laeuft and not CQFigur.gesten_aus():
				await Spiel.get_tree().process_frame
			_flucht(w)
		"W4_WERB_NAR_0200_3":  # „Eine Taste fällt aus seiner Tasche und rutscht unter die Comic-Panels am Boden.“
			if not _flieht:
				_flucht(w)


## Rennt los, mit einem Satz über die Kante des Podests; unterwegs fällt ihm die Taste aus der Tasche.
static func _flucht(w: CQFigur) -> void:
	if _flieht or not is_instance_valid(w):
		return
	_flieht = true
	w.laufen_zu(Vector2(DRAUSSEN_X, PODEST.y), 330.0, "rennen")
	var bild := w.get_node("Sprite2D") as Sprite2D
	var hoehe := bild.position.y
	var tiefe := (BODEN_Y + 2.0 - PODEST.y) / w.scale.abs().y
	var t := w.create_tween()
	t.tween_interval(0.05)
	t.tween_property(bild, "position:y", hoehe - 16.0, 0.12).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_OUT
	)
	t.tween_property(bild, "position:y", hoehe + tiefe, 0.22).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_IN
	)
	while is_instance_valid(w) and w.laeuft_gerade() and not CQFigur.gesten_aus():
		if _taste == null and w.position.x > TASTE_FAELLT_X:
			_taste_faellt(w)
		await Spiel.get_tree().process_frame
	if t.is_valid():
		t.kill()
	if is_instance_valid(bild):
		bild.position.y = hoehe
	if is_instance_valid(w) and w.is_inside_tree() and not CQFigur.gesten_aus():
		w.hinstellen(Vector2(DRAUSSEN_X, BODEN_Y + 2.0))
		w.schauen_zu(w.position.x - 100.0)


static func _taste_faellt(w: CQFigur) -> void:
	_taste = _ding("res://grafik/props/taste_sendersuchlauf.png", 1.0)
	_taste.z_index = 0  # rutscht hinter den Schuhen von Siegfried und Wilma durch
	_taste.reparent(R.current.get_node("Props"))
	var hose := Vector2(w.position.x, BODEN_Y - 78.0)
	_taste.position = hose
	# Fallen und Wegrutschen in einem Zug (1.1.2027: Vorher blieb sie liegen und rollte erst beim nächsten Satz weiter)
	var t := _taste.create_tween()
	t.tween_property(_taste, "position", TASTE_BODEN, 0.3).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_IN
	)
	t.tween_property(_taste, "position", TASTE_ZIEL, 1.1).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_OUT
	)
	(
		t
		. parallel()
		. tween_property(_taste, "rotation", TAU * 2.0, 1.1)
		. set_trans(Tween.TRANS_QUAD)
		. set_ease(Tween.EASE_OUT)
	)


## Am Ende der Szene: Er ist weg, die Taste liegt als richtiger Gegenstand bei den Panels.
static func flucht_zu_ende() -> void:
	if Spiel.zeile_gesagt.is_connected(_zur_bombe):
		Spiel.zeile_gesagt.disconnect(_zur_bombe)
	var w = C.get_character("DrWerbepause")
	while w is CQFigur and _flieht and w.laeuft_gerade() and not CQFigur.gesten_aus():
		await Spiel.get_tree().process_frame
	if w is CQFigur and w.is_inside_tree() and not CQFigur.gesten_aus():
		await w.laufen_zu(Vector2(1160, 346), 330.0, "rennen")  # vor der Palme vorbei
		await w.laufen_zu(Vector2(1440, 346), 330.0, "rennen")
	if is_instance_valid(_taste):
		_taste.queue_free()
	_taste = null
	_flieht = false


## „Geben Sie mir Ihr Handy! … oh. Akku leer.“ (WERB_WER_0060): hin im Bogen in seine Hand, am Ende zurück.
static func handy(blase: String) -> void:
	if blase != "W4_WERB_WER_0060":
		return
	Spiel.zeile_gesagt.disconnect(handy)
	var w := werbepause()
	var mx := C.Max as CQFigur
	if w == null or mx == null:
		return
	var flach := mx.hat_animation("hand_hinhalten")
	var geste := "hand_hinhalten" if flach else "benutzen"
	var lage := MAX_HAND_FLACH if flach else MAX_HAND
	var da := w.bild_zeit("handy_nehmen", 10)  # ab hier zeigt sein Blatt das Handy im Anflug
	const FLUG := 0.6
	await _warten(0.45)
	mx.schauen_zu(w.position.x)
	mx.geste(geste, false)
	var bereit := mx.bild_zeit(geste, 5 if flach else 2)
	await _warten(bereit)
	if CQFigur.gesten_aus() or not is_instance_valid(w):
		return
	var ding := _ding(HANDY_BILD, mx.scale.abs().x)
	ding.position = _punkt(mx, lage)
	await _warten(da - FLUG - 0.45 - bereit)
	if CQFigur.gesten_aus() or not is_instance_valid(w):
		ding.queue_free()
		return
	await _bogen(ding, ding.position, _punkt(w, WER_ANFLUG), 30.0, FLUG, 1.0)
	ding.visible = false
	# zurück: Bild 10 (Handy verlässt das Blatt) kommt nach dem Lesen ein zweites Mal
	var los := _letzte_zeit(w, "handy_nehmen", 10)
	await _warten(los - da)
	if CQFigur.gesten_aus() or not is_instance_valid(w) or not w.geste_laeuft:
		ding.queue_free()
		return
	mx.geste(geste, false)
	ding.visible = true
	await _bogen(ding, _punkt(w, WER_ANFLUG), _punkt(mx, lage), 30.0, FLUG, -1.0)
	await _warten(0.45)
	ding.queue_free()
	if is_instance_valid(mx) and mx.geste_laeuft and not mx.is_talking:
		mx.geste_ende()


## Ende des letzten Schritts, der Bild nr zeigt (Sekunden seit Beginn der Bewegung)
static func _letzte_zeit(f: CQFigur, anim: String, nr: int) -> float:
	return f._bild_zeit(
		(f.get_node("AnimationPlayer") as AnimationPlayer).get_animation(anim), nr, false
	)
