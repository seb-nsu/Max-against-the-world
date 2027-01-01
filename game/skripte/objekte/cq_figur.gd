@tool
class_name CQFigur
extends PopochiuCharacter
## Basisklasse der Figuren. Aus dem Bauplan:
## - Rechtsklick: Ansehen-Zeile (Pixel-Variante, wenn Pixel spielt)
## - Linksklick mit Max: das gleichnamige Gespräch; bei Tieren (Layout „_tiere“) versteht Max
##   nur Miau (WECH „max_tier“); sonst Ersatzzeile
## - Linksklick mit Pixel: Tiere reden mit ihm („Pixel redet mit …“ samt Übersetzung), Menschen
##   kommentieren den Kater („Pixel auf …“), sonst WECH „pixel_figur“
## - Pixel-Feld auf die Figur: wie Linksklick mit Pixel
## - Gegenstand auf die Figur: Kombinationszeile („Thunfischdose auf Grimmzahn“), sonst Ersatz
## Rätsellogik in den Skripten der Figuren: _on_click(), _on_item_used(), _pixel_auf(); betrifft
## ein Rätsel mehrere Figuren, im Raum: figur_benutzt(figur, item) -> bool (true = erledigt).

## Ohne Sprachaufnahme bewegt sich der Mund so lange, wie der Satz gesprochen etwa dauert; danach
## steht die Figur still, bis der Text weggeklickt ist. Mit Aufnahme bestimmt deren Länge
## (Klang.stimme_zu, dieselbe Datei, die Klang.zeile abspielt; Review 21.11., R5-EXT-01).
const ZEICHEN_JE_SEKUNDE := 14.0
const REDEN_MINDESTENS := 0.6

## Zählt die Sätze, damit ein alter Zeitgeber keinen neuen Satz beendet.
var _satz_nr := 0
## Lippensynchronisierung Stufe 1: Sprechblase, deren Aufnahme den Mund steuert (Klang.mundstufe),
## und ob die talk-Schleife gerade dafür angehalten ist.
var _mund_schluessel := ""
var _mund_haelt := false
## Sheet, das grafik_laden() zuletzt geladen hat (Figur oder Variante wie max_ente)
var _grafik_id := ""
## Atemlage der Mundbilder (Figuren mit drei Stufen haben zwei Lagen, Wechsel alle ATEM_SEKUNDEN)
const ATEM_SEKUNDEN := 0.5


func _ready() -> void:
	super()
	if not Engine.is_editor_hint():
		grafik_laden()


## Überdeckung mit Hotspots und Props entscheidet Spiel.zeiger_betritt (Größe und Rang).
func _on_mouse_entered() -> void:
	if not Spiel.zeiger_betritt(self):
		super()


func say(dialog: String, params: Variant = null) -> void:
	_satz_nr += 1
	# Wer mit Max (oder Pixel) redet, dreht sich zu ihm, außer der Raum legt die Richtung fest
	if (
		not Engine.is_editor_hint()
		and self != C.player
		and is_instance_valid(C.player)
		and C.player.get_parent() == get_parent()
		and blick_fest.is_empty()
		and not laeuft_gerade()
	):
		schauen_zu(C.player.global_position.x)
	_mund_schluessel = dialog
	_mund_folgen()
	if not Engine.is_editor_hint() and is_inside_tree() and not PopochiuUtils.e.cutscene_skipped:
		_mund_schliessen(_satz_nr, redezeit(PopochiuUtils.e.translate(dialog, params)), dialog)
	# Eine Warte-Geste (Kulisse) bricht ab, sobald die Figur spricht
	if geste_laeuft and _geste_unterbrechbar:
		geste_ende()
	# Redegeste (rede_geste()): eine Bewegung statt talk, nur für diesen Satz
	var talk_vorher := _rede_geste_uebernehmen()
	await super(dialog, params)
	_rede_geste_satz = -1
	if not talk_vorher.is_empty():
		talk_animation = talk_vorher


## Satz, für den eine Redegeste ohne Schleife läuft: Ist sie vor dem Satzende fertig, redet die Figur mit „talk“
## weiter, statt bis zum Ende der Aufnahme starr zu stehen (Codex-Prüfung 10.12.: Kalles „fluestern“ 1,8 s bei
## 7,1 s Aufnahme). -1: keine.
var _rede_geste_satz := -1
var _talk_vorher_ohne_text := ""


## Nimmt die vorgemerkte Redegeste für den jetzt beginnenden Satz (mit oder ohne Sprechblase) und gibt die
## bisherige talk_animation zurück ("" ohne Redegeste). Vorher verbrauchte nur say() sie; ohne Untertitel blieb sie
## für einen späteren Satz liegen.
func _rede_geste_uebernehmen() -> String:
	var talk_vorher := ""
	_rede_geste_satz = -1
	if not _rede_ersatz.is_empty():
		if hat_animation(_rede_ersatz) and not gesten_aus():
			talk_vorher = talk_animation
			talk_animation = _rede_ersatz
			var a := (get_node("AnimationPlayer") as AnimationPlayer).get_animation(_rede_ersatz)
			if a.loop_mode == Animation.LOOP_NONE:
				_rede_geste_satz = _satz_nr
		_rede_ersatz = ""
	return talk_vorher


## Geschätzte Sprechdauer eines Satzes in Sekunden (BBCode zählt nicht mit).
static func redezeit(text: String) -> float:
	var rein := RegEx.create_from_string("\\[[^\\]]*\\]").sub(text, "", true)
	return maxf(REDEN_MINDESTENS, rein.strip_edges().length() / ZEICHEN_JE_SEKUNDE)


## Satz, dessen Aufnahme schon zu Ende ist: Endet danach noch eine Geste, bleibt der Mund zu, bis weitergeklickt wird.
var _ausgeredet := -1


func _mund_schliessen(nr: int, sekunden: float, schluessel := "") -> void:
	var aufnahme: AudioStream = Klang.stimme_zu(schluessel) if not schluessel.is_empty() else null
	if aufnahme != null and aufnahme.get_length() > 0.0:
		sekunden = aufnahme.get_length()  # eingesprochen: so lange wie die Aufnahme
	await get_tree().create_timer(sekunden).timeout
	if nr == _satz_nr and is_talking and is_instance_valid(self):
		_rede_geste_satz = -1
		_ausgeredet = nr
		_play_idle()


## Untertitel aus und Aufnahme vorhanden: Es gibt keine Sprechblase (also kein say()), die Figur
## bewegt trotzdem den Mund, solange die Aufnahme läuft (Review 21.11., R5-EXT-02). Spiel.sagen ruft
## mund_ohne_text() vor Klang.stimme_abwarten() und mund_ohne_text_ende() danach.
var redet_ohne_text := false


func mund_ohne_text() -> void:
	_satz_nr += 1
	if (
		self != C.player
		and is_instance_valid(C.player)
		and C.player.get_parent() == get_parent()
		and blick_fest.is_empty()
		and not laeuft_gerade()
	):
		schauen_zu(C.player.global_position.x)
	if geste_laeuft and _geste_unterbrechbar:
		geste_ende()
	redet_ohne_text = true
	_talk_vorher_ohne_text = _rede_geste_uebernehmen()
	_mund_schluessel = Klang.stimme_schluessel
	_mund_folgen()
	_play_talk()


func mund_ohne_text_ende() -> void:
	redet_ohne_text = false
	_rede_geste_satz = -1
	if not _talk_vorher_ohne_text.is_empty():
		talk_animation = _talk_vorher_ohne_text
		_talk_vorher_ohne_text = ""
	if is_instance_valid(self) and not is_talking and not is_moving and not geste_laeuft:
		_play_idle()


## Lippensynchronisierung Stufe 1 (Review 21.11., Kapitel 3.4): Solange die eigene Aufnahme läuft und
## talk spielt, folgt der Mund der Lautstärke-Kurve. Figuren mit drei gemalten Mundstufen zeigen das
## passende Bild; alle anderen halten in Pausen (Stufe 0) auf dem talk-Bild mit geschlossenem Mund
## und reden sonst mit ihrer Schleife weiter. Ohne Kurve bleibt alles wie bisher.
## Läuft über SceneTree.process_frame, weil Popochiu _process der Figuren meist abschaltet; die
## Verbindung besteht nur, solange die Figur redet.
func _mund_folgen() -> void:
	if Engine.is_editor_hint() or not is_inside_tree():
		return
	if not get_tree().process_frame.is_connected(_mund_takt):
		get_tree().process_frame.connect(_mund_takt)


func _mund_takt() -> void:
	if not is_inside_tree():
		return
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	var sprite := get_node_or_null("Sprite2D") as Sprite2D
	if ap == null or sprite == null:
		return
	var redet := (is_talking or redet_ohne_text) and not geste_laeuft
	var stufe := Klang.mundstufe(_mund_schluessel) if redet else -1
	var bilder := Klang.mund_figur(_grafik_id) if stufe >= 0 else {}
	if not bilder.is_empty() and not _mund_passt(ap, bilder):
		bilder = {}  # Redegeste oder andere Bewegung: nicht eingreifen
	if bilder.is_empty():
		if not redet and get_tree().process_frame.is_connected(_mund_takt):
			get_tree().process_frame.disconnect(_mund_takt)
		if _mund_haelt:
			_mund_haelt = false
			if not ap.assigned_animation.is_empty() and not ap.is_playing():
				ap.play()
		return
	if bilder.has("stufen"):
		var lagen: Array = bilder.stufen
		# je Figur ein eigener Takt (0,4 bis 0,6 s, fest aus dem Namen), sonst wechselten alle Redner im
		# selben Halbsekundentakt die Haltung (Animationsprüfung 10.12.2026)
		var takt := (
			ATEM_SEKUNDEN * (0.8 + 0.4 * float(absi(hash(objekt_id() + "/rede")) % 1000) / 1000.0)
		)
		var lage := int(Time.get_ticks_msec() / (takt * 1000.0)) % lagen.size()
		_mund_halten(ap)
		sprite.frame = int(lagen[lage][stufe])
	elif stufe == 0:
		_mund_halten(ap)
		sprite.frame = int(bilder.zu)
	elif _mund_haelt:
		_mund_haelt = false
		ap.play()


## Die Mundbilder gehören zum Bereich von „talk“. Nur wenn die laufende Bewegung genau diese Bilder zeigt, darf
## die Mundkurve sie setzen; sonst würde sie eine Redegeste (Max „talk_hand“, Pixel „talk_stehen“) mitten im
## Satz durch das normale Redebild ersetzen (Codex-Prüfung 10.12.). Ergebnis je Bewegung zwischengespeichert.
var _mund_bereich := {}


func _mund_passt(ap: AnimationPlayer, bilder: Dictionary) -> bool:
	var anim := ap.assigned_animation
	if anim.is_empty():
		return false
	var schluessel := _grafik_id + "|" + anim
	if not _mund_bereich.has(schluessel):
		var a := ap.get_animation(anim)
		var zeigt := {}
		if a and a.get_track_count() > 0:
			for k in a.track_get_key_count(0):
				zeigt[int(a.track_get_key_value(0, k))] = true
		var noetig: Array = []
		if bilder.has("stufen"):
			for lage: Array in bilder.stufen:
				noetig.append_array(lage)
		elif bilder.has("zu"):
			noetig.append(bilder.zu)
		var passt := not noetig.is_empty()
		for nr in noetig:
			passt = passt and zeigt.has(int(nr))
		_mund_bereich[schluessel] = passt
	return _mund_bereich[schluessel]


func _mund_halten(ap: AnimationPlayer) -> void:
	if ap.is_playing():
		ap.pause()
	_mund_haelt = true


## Einzelne Posen außerhalb des Sprite-Sheets (liegen, sitzen, knien aus Gemini-Posenbögen):
## ein eigenes Bild an Stelle des normalen, Fußpunkt unten in der Mitte, Größe und Blickrichtung wie
## die Figur. Leerer Pfad oder pose_ende() zeigt wieder das normale Bild.
func pose_zeigen(bild: String, blende := 0.0) -> void:
	if bild.is_empty() or not ResourceLoader.exists(bild):
		await pose_ende(blende)
		return
	var haupt := get_node_or_null("Sprite2D") as Sprite2D
	var alt := get_node_or_null("Pose") as Sprite2D
	var sp := Sprite2D.new()
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.texture = load(bild)
	sp.centered = true
	sp.offset = Vector2(0, -sp.texture.get_height() / 2.0)
	if haupt:
		sp.flip_h = haupt.flip_h
		sp.material = haupt.material  # Comic-Shader im Comic-Kanal (Welt 4) gilt auch für Posen
	if alt:
		alt.name = "PoseAlt"
	add_child(sp)
	sp.name = "Pose"
	var ueberblenden := (
		blende > 0.0 and not PopochiuUtils.e.cutscene_skipped and not Spiel.testmodus
	)
	if ueberblenden:
		sp.modulate.a = 0.0
		var t := create_tween().set_parallel()
		t.tween_property(sp, "modulate:a", 1.0, blende)
		if alt:
			t.tween_property(alt, "modulate:a", 0.0, blende)
		elif haupt:
			t.tween_property(haupt, "modulate:a", 0.0, blende)
		await t.finished
	if alt:
		alt.queue_free()
	if haupt:
		haupt.visible = false
		haupt.modulate.a = 1.0


func pose_ende(blende := 0.0) -> void:
	var sp := get_node_or_null("Pose") as Sprite2D
	var haupt := get_node_or_null("Sprite2D") as Sprite2D
	if haupt:
		haupt.visible = true
	if (
		sp
		and haupt
		and blende > 0.0
		and not PopochiuUtils.e.cutscene_skipped
		and not Spiel.testmodus
	):
		haupt.modulate.a = 0.0
		var t := create_tween().set_parallel()
		t.tween_property(sp, "modulate:a", 0.0, blende)
		t.tween_property(haupt, "modulate:a", 1.0, blende)
		await t.finished
	if sp:
		sp.queue_free()
	if haupt:
		haupt.modulate.a = 1.0


## Sprung im Bogen zu ziel (Fußpunkt), mit Ducken, Strecken in der Luft und Abfedern bei der
## Landung (Pixel auf den Dachbalken). bogen: wie hoch über der höheren der beiden Stellen.
func springen_zu(ziel: Vector2, bogen := 30.0, dauer := 0.42) -> void:
	var bild := get_node_or_null("Sprite2D") as Node2D
	if PopochiuUtils.e.cutscene_skipped or Spiel.testmodus:
		position = ziel
		sync_buffered_position()
		return
	if bild:
		schauen_zu(ziel.x)
	if bild is Sprite2D and _echte_grafik and hat_animation("springen"):
		await _springen_mit_bildern(ziel, bogen, dauer)
		return
	var start := position
	var t := create_tween()
	if bild:
		t.tween_property(bild, "scale", Vector2(1.08, 0.82), 0.14)  # ducken
		t.tween_property(bild, "scale", Vector2(0.92, 1.1), 0.06)  # abstoßen
	var spitze := minf(start.y, ziel.y) - bogen
	t.tween_callback(func(): in_der_luft = true)
	t.tween_method(
		func(k: float):
			var x := lerpf(start.x, ziel.x, k)
			# Parabel durch Start und Ziel mit dem Scheitel genau auf spitze
			var y := bogen_y(start.y, ziel.y, spitze, k)
			position = Vector2(x, y)
			sync_buffered_position(),
		0.0,
		1.0,
		dauer
	)  # sonst setzt Popochius Anti-Gleiten die alte Stelle zurück
	t.tween_callback(func(): in_der_luft = false)
	if bild:
		t.tween_property(bild, "scale", Vector2(1.1, 0.85), 0.07)  # abfedern
		t.tween_property(bild, "scale", Vector2.ONE, 0.12)
	await t.finished
	in_der_luft = false


## Flugbahn für Würfe, Katapult und Geschosse (AP-03, für die Regie-Pakete; Review 21.11., Kapitel 1.7):
## knoten fliegt in dauer Sekunden auf einer Parabel nach ziel; hoehe = Scheitel über der höheren der
## beiden Stellen; drehung = ganze Umdrehungen im Flug (0 = ohne Drehen). Leicht beschleunigt am Ende
## (Schwerkraft). Beim Überspringen oder im Testmodus sofort am Ziel. Geht für Figuren und Requisiten.
static func flugbahn(
	knoten: Node2D, ziel: Vector2, hoehe := 40.0, dauer := 0.6, drehung := 0.0
) -> void:
	if not is_instance_valid(knoten):
		return
	if PopochiuUtils.e.cutscene_skipped or Spiel.testmodus:
		knoten.position = ziel
		if knoten is PopochiuCharacter:
			(knoten as PopochiuCharacter).sync_buffered_position()
		return
	var start := knoten.position
	var winkel := knoten.rotation
	var spitze := minf(start.y, ziel.y) - hoehe
	var figur := knoten as CQFigur
	if figur:
		figur.in_der_luft = true
	var t := knoten.create_tween()
	(
		t
		. tween_method(
			func(k: float):
				knoten.position = flugpunkt(start, ziel, spitze, k)
				if drehung != 0.0:
					knoten.rotation = winkel + TAU * drehung * k
				if knoten is PopochiuCharacter:
					(knoten as PopochiuCharacter).sync_buffered_position(),
			0.0,
			1.0,
			dauer
		)
		. set_trans(Tween.TRANS_QUAD)
		. set_ease(Tween.EASE_IN)
	)
	await t.finished
	if is_instance_valid(figur):
		figur.in_der_luft = false
	if drehung != 0.0 and is_instance_valid(knoten):
		knoten.rotation = winkel


## Punkt der Parabel durch start, Scheitelhöhe spitze (y) und ziel bei k (0 bis 1).
static func flugpunkt(start: Vector2, ziel: Vector2, spitze: float, k: float) -> Vector2:
	return Vector2(lerpf(start.x, ziel.x, k), bogen_y(start.y, ziel.y, spitze, k))


## Höhe einer Parabel durch y0 (k = 0) und y1 (k = 1), deren Scheitel genau auf spitze liegt
## (Animationsprüfung 10.12.2026: die alte Formel traf spitze nur bei k = 0,5 und flog bei ungleich
## hohen Stellen darüber hinaus). Bei gleich hohen Stellen liegt der Scheitel in der Mitte, sonst
## näher an der höheren Stelle.
static func bogen_y(y0: float, y1: float, spitze: float, k: float) -> float:
	var a0 := y0 - spitze
	var a1 := y1 - spitze
	if a0 <= 0.0 or a1 <= 0.0:
		return lerpf(y0, y1, k)
	var kv := 1.0 / (1.0 + sqrt(a1 / a0))
	var a := a0 / (kv * kv)
	return spitze + a * (k - kv) * (k - kv)


## Die Figur selbst fliegt (Katapult, Rauswurf): Bild der Bewegung anim, wenn sie es hat.
func fliegen_zu(ziel: Vector2, hoehe := 60.0, dauer := 0.8, drehung := 0.0, anim := "") -> void:
	if not anim.is_empty() and hat_animation(anim) and not gesten_aus():
		play_animation(anim)
	schauen_zu(ziel.x)
	await flugbahn(self, ziel, hoehe, dauer, drehung)
	_play_idle()


## Strecken und Stauchen des Bilds (Squash and Stretch, Kapitel 1.7): faktor ist die Größe am Höhepunkt
## (x, y), danach federt das Bild zurück. Der Fußpunkt bleibt stehen, weil das Bild unten verankert ist.
func strecken(faktor := Vector2(0.85, 1.2), dauer := 0.25) -> void:
	var bild := get_node_or_null("Sprite2D") as Node2D
	if bild == null or gesten_aus():
		return
	var t := create_tween()
	t.tween_property(bild, "scale", faktor, dauer * 0.4).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_OUT
	)
	(
		t
		. tween_property(bild, "scale", Vector2.ONE, dauer * 0.6)
		. set_trans(Tween.TRANS_ELASTIC)
		. set_ease(Tween.EASE_OUT)
	)
	await t.finished


## Einsaugen (Zapp-O-Mat, Portal): Die Figur wird schmal und lang, rutscht zu ziel und verschwindet.
## Danach unsichtbar mit normaler Größe; sichtbar machen ist Sache der Szene.
func einsaugen(ziel: Vector2, dauer := 0.6) -> void:
	var bild := get_node_or_null("Sprite2D") as Node2D
	if gesten_aus() or bild == null:
		position = ziel
		sync_buffered_position()
		visible = false
		return
	var t := create_tween()
	t.tween_property(bild, "scale", Vector2(0.55, 1.35), dauer * 0.35).set_trans(Tween.TRANS_QUAD)
	(
		t
		. parallel()
		. tween_method(
			func(p: Vector2):
				position = p
				sync_buffered_position(),
			position,
			ziel,
			dauer
		)
		. set_trans(Tween.TRANS_QUAD)
		. set_ease(Tween.EASE_IN)
	)
	(
		t
		. parallel()
		. tween_property(bild, "scale", Vector2(0.05, 1.6), dauer)
		. set_delay(dauer * 0.35)
		. set_trans(Tween.TRANS_QUAD)
		. set_ease(Tween.EASE_IN)
	)
	t.parallel().tween_property(bild, "modulate:a", 0.0, dauer * 0.3).set_delay(dauer * 0.7)
	await t.finished
	visible = false
	bild.scale = Vector2.ONE
	bild.modulate.a = 1.0


## Läuft mit Gehzyklus zu ziel, ohne Wegfindung (hinter den Tresen, aus dem Bild, über Stellen
## außerhalb des Laufbereichs). tempo in Pixeln je Sekunde. Beim Überspringen sofort dort.
## Geht Max los, während die Kamera bei einem anderen Sprecher steht (Spiel._sprecher_zeigen), folgt
## sie ihm wieder.
func walk(target_pos: Vector2) -> void:
	if not Engine.is_editor_hint() and self == C.player:
		Spiel.kamera_zurueck()
	await super(target_pos)


## Für Szenen, in denen das Skript eine Bewegung beschreibt (Review Fund 18). anim: eigene Lauf-Animation
## (etwa „joggen“ bei Hermes, „barfuss“ bei Max), sonst „walk“.
## rueckwaerts: die Figur behält ihre Blickrichtung und tritt rückwärts (Leonidas vor dem Wurf, R5-AN-68).
func laufen_zu(ziel: Vector2, tempo := 70.0, anim := "walk", rueckwaerts := false) -> void:
	tempo *= tiefen_faktor(ziel - position) * float(get_meta("tempo_variante", 1.0))  # Prüffunde 799/1410
	if not Engine.is_editor_hint() and self == C.player:
		Spiel.kamera_zurueck()
	if PopochiuUtils.e.cutscene_skipped or Spiel.testmodus or not is_inside_tree():
		hinstellen(ziel)
		return
	# Gangart der Figur (walk_animation: Sondergänge wie „joggen“ oder „gehen“ der Ziegen), mit
	# Richtung (walk_d nach vorn, walk_u nach hinten). Hat die Figur gar keinen Gang, gleitet sie
	# nicht, sondern bleibt stehen (Entscheidung 16, gesten-regie-entscheidungen.md).
	# anim: eigene Lauf-Animation für diesen Weg (Hermes „joggen“), sonst die Gangart der Figur
	var wunsch := anim if anim != "walk" else walk_animation
	var gang := wunsch if hat_animation(wunsch) else ("walk" if hat_animation("walk") else "")
	if gang.is_empty() and _echte_grafik:
		push_warning("%s hat keinen Gang (%s): bleibt stehen" % [script_name, wunsch])
		return
	if not gang.is_empty():
		var vorher := walk_animation
		walk_animation = gang
		face_direction(ziel)
		# fast senkrechte Wege (vorn/hinten) behalten die Blickrichtung von face_direction, sonst
		# dreht schauen_zu die Figur bei wenigen Pixeln Versatz zur Seite (Animationsprüfung 10.12.2026)
		var weg := ziel - position
		if absf(weg.x) > absf(weg.y) * 0.414:
			schauen_zu(ziel.x)
		_play_walk(ziel)
		walk_animation = vorher
		if rueckwaerts:
			schauen_zu(2.0 * global_position.x - ziel.x)
		# Beine im Takt des Wegs (AP-03, R5-AN-09): eigener Faktor statt des Raum-Faktors aus _play_walk
		_gang_tempo(_bein_faktor(_gang_in_richtung(gang, ziel), tempo))
	else:
		schauen_zu(ziel.x)
	var t := create_tween()
	_lauf_tween = t
	_lauf_px = tempo
	# Die gemerkte Position mitführen: Popochiu nimmt sie bei jedem Bildwechsel für die Größe, sonst
	# springt die Figur beim Laufen in die Tiefe auf die Anfangsgröße zurück (Funde A6 und A7, 27.12.2026).
	var schritt := func(pos: Vector2) -> void:
		position = pos
		sync_buffered_position()
	t.tween_method(schritt, position, ziel, maxf(0.2, position.distance_to(ziel) / tempo))
	await t.finished
	if _lauf_tween == t:
		_lauf_tween = null
		sync_buffered_position()
		_zur_ruhe()


## Ein laufendes laufen_zu() auf mindestens dieses Tempo (px/s) bringen, die Beine gehen im Takt mit.
func gang_beschleunigen(tempo: float) -> void:
	if not laeuft_gerade() or _lauf_px >= tempo or _lauf_px <= 0.0:
		return
	_lauf_tween.set_speed_scale(tempo / _lauf_px)
	_gang_tempo((get_node("AnimationPlayer") as AnimationPlayer).speed_scale * tempo / _lauf_px)
	_lauf_px = tempo


## Unterwegs mit laufen_zu()? Dann behält die Figur beim Reden Gang und Blickrichtung. Vorher glitt Leonidas bei
## „MARATHON!“ mit den Händen in den Hüften rückwärts aus dem Stadion (30.12.2026).
func laeuft_gerade() -> bool:
	return is_instance_valid(_lauf_tween) and _lauf_tween.is_running()


## Stellt die Figur sofort an pos (AP-04, R5-W2-37 bis 41). Popochiu merkt sich die Position zusätzlich
## in _buffered_position und setzt sie bei jedem Bildwechsel zurück; ein bloßes position = springt darum
## zurück. Ein laufendes laufen_zu wird beendet (wer darauf wartet, läuft weiter), ein Popochiu-Weg
## angehalten.
func hinstellen(pos: Vector2) -> void:
	if is_instance_valid(_lauf_tween) and _lauf_tween.is_running():
		var t := _lauf_tween
		_lauf_tween = null
		t.custom_step(1e6)
	if is_moving:
		stop_walking()
	position = pos
	sync_buffered_position()


## Beendet laufen_zu() dort, wo die Figur gerade ist. Wer darauf wartet, läuft weiter und beginnt manchmal gleich
## den nächsten Abschnitt, darum bis zu vier Mal.
func weg_beenden() -> void:
	for _i in 4:
		if not laeuft_gerade():
			return
		hinstellen(position)


## Blendet die Figur aus (Abgang durch eine Tür) und nimmt sie aus dem Raum.
func ausblenden_und_weg(dauer := 0.35) -> void:
	if not PopochiuUtils.e.cutscene_skipped and not Spiel.testmodus and is_inside_tree():
		var t := create_tween()
		t.tween_property(self, "modulate:a", 0.0, dauer)
		await t.finished
	Spiel.figur_hier(script_name, false)
	modulate.a = 1.0


## Popochius Laufgeschwindigkeit folgt der Tiefe auch außerhalb der Grenzen (oben auf der Treppe
## im Treppenhaus kröche Max sonst). Hier bleibt sie im selben Rahmen wie die Größe.
func update_scale():
	super()
	if not scaling_region.is_empty() and default_scale.x != 0.0:
		_walk_scale_factor = clampf(
			_walk_scale_factor,
			scaling_region.scale_min / default_scale.x,
			scaling_region.scale_max / default_scale.x
		)


## Blickrichtung aus dem Layout („links“ oder „rechts“); leer: die Figur schaut zu Max.
var blick_fest := ""
var _echte_grafik := false


## Dreht die Figur nach links oder rechts zur Stelle x (die Bilder schauen nach rechts).
func schauen_zu(x: float) -> void:
	# Platzhalter (Kasten mit Namen) nicht spiegeln, sonst steht die Schrift verkehrt
	if not _echte_grafik or absf(x - global_position.x) < 4.0:
		return
	face_direction(Vector2(x, global_position.y))
	if has_node("Sprite2D"):
		$Sprite2D.flip_h = x < global_position.x
	_klickflaeche_setzen()


## Klickfläche breiter, liegender Tiere nach dem gemalten Umriss (Review 23.12., R6-W4-111): links, oben,
## rechts, unten vom Fußpunkt aus, für das nach rechts schauende Bild. Alle anderen behalten ihre Fläche aus
## der Szene (50 px breit), für stehende Menschen passt sie.
const KLICKFLAECHEN := {
	"nashorn": [-145, -174, 152, 0],
	"loewe": [-106, -130, 55, 0],
	"loewe_krone": [-88, -203, 46, 0],
}


func _klickflaeche_setzen() -> void:
	var form := get_node_or_null("InteractionPolygon") as CollisionPolygon2D
	if form == null or not KLICKFLAECHEN.has(_grafik_id):
		return
	var r: Array = KLICKFLAECHEN[_grafik_id]
	var s := -1.0 if ($Sprite2D as Sprite2D).flip_h else 1.0
	var ecken := [[r[0], r[1]], [r[2], r[1]], [r[2], r[3]], [r[0], r[3]]]
	interaction_polygon = PackedVector2Array(ecken.map(func(e): return Vector2(e[0] * s, e[1])))
	form.polygon = interaction_polygon


func blick_setzen(richtung: String) -> void:
	schauen_zu(global_position.x + (-10.0 if richtung == "links" else 10.0))


## Echte Grafik statt Platzhalter: gibt es res://grafik/figuren/<id>.png samt
## res://daten/figuren/<id>.json (beides aus tools/figur.py paket), wird das Sprite-Sheet gesetzt und
## je Bewegung (idle, walk, talk …) eine Animation angelegt. Die Bilder schauen nach rechts; nach
## links spiegelt Popochiu. Der Fußpunkt liegt unten in der Bildmitte.
## variante: anderes Bild derselben Figur (etwa „pixel_ziege“ für Pixel im Ziegenfell).
var grafik_variante := ""
## Sondergänge, die bei Figuren ohne walk als Gang dienen (Hermes, Sobek an Land, Schildkröte,
## Hofkater, Leonidas, Archimedes im Handtuch), in dieser Reihenfolge
const ERSATZ_GAENGE := ["joggen", "kriechen", "laufen", "weggehen", "losrennen", "heureka"]


func grafik_laden(variante := "") -> bool:
	var id := variante if not variante.is_empty() else objekt_id()
	var bild := "res://grafik/figuren/%s.png" % id
	var daten_pfad := "res://daten/figuren/%s.json" % id
	if not ResourceLoader.exists(bild) or not FileAccess.file_exists(daten_pfad):
		return false
	var daten: Variant = JSON.parse_string(FileAccess.get_file_as_string(daten_pfad))
	if typeof(daten) != TYPE_DICTIONARY:
		push_error("Figur %s: %s nicht lesbar" % [id, daten_pfad])
		return false
	var sprite: Sprite2D = get_node("Sprite2D")
	_grafik_id = id
	var anims: Dictionary = daten.animationen
	var gesamt := 0
	for a: Dictionary in anims.values():
		gesamt = maxi(gesamt, int(a.von) + int(a.bilder))
	sprite.texture = load(bild)
	# „spalten“ (optional): große Sheets liegen in mehreren Reihen (Texturgrenze 16384 px);
	# die Bildnummern laufen zeilenweise weiter, die Animationen bleiben gleich
	var spalten := int(daten.get("spalten", gesamt))
	sprite.hframes = spalten
	sprite.vframes = ceili(float(gesamt) / spalten)
	sprite.frame = 0
	sprite.centered = true
	sprite.offset = Vector2(0, -float(daten.bild[1]) / 2.0)
	sprite.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	flips_when = FlipsWhen.LOOKING_LEFT
	var lib := AnimationLibrary.new()
	for name: String in anims:
		var a: Dictionary = anims[name]
		var anim := Animation.new()
		var spur := anim.add_track(Animation.TYPE_VALUE)
		anim.track_set_path(spur, "Sprite2D:frame")
		anim.value_track_set_update_mode(spur, Animation.UPDATE_DISCRETE)
		var dauer := float(a.ms) / 1000.0
		# „folge“ (optional): Reihenfolge der gespeicherten Bilder; Wiederholungen halten eine Pose,
		# ohne dass das Bild mehrfach im Sheet liegt
		var folge: Array = a.get("folge", range(int(a.bilder)))
		for i in folge.size():
			anim.track_insert_key(spur, i * dauer, int(a.von) + int(folge[i]))
		anim.length = folge.size() * dauer
		anim.loop_mode = Animation.LOOP_LINEAR if a.get("schleife", true) else Animation.LOOP_NONE
		lib.add_animation(name, anim)
		if a.has("schritt_px"):
			anim.set_meta("schritt_px", float(a.schritt_px))
		for angabe: String in ["flug", "mitte_x"]:  # Sprung, siehe _springen_mit_bildern
			if a.has(angabe):
				anim.set_meta(angabe, a[angabe])
	# Nach vorn und nach hinten (gesten-regie.md, Gehvarianten): Popochiu sucht die Richtungsendungen
	# vor dem Namen ohne Endung, darum braucht es dann auch walk_r und walk_l, sonst liefe die Figur
	# seitwärts mit walk_d. Vorn und hinten gilt nur bei fast senkrechten Wegen (67,5 bis 112,5 Grad).
	var richtungen := {"gehen_vorn": "walk_d", "gehen_hinten": "walk_u"}
	for quelle: String in richtungen:
		if lib.has_animation(quelle) and lib.has_animation("walk"):
			lib.add_animation(richtungen[quelle], lib.get_animation(quelle))
			for seite in ["walk_r", "walk_l"]:
				if not lib.has_animation(seite):
					lib.add_animation(seite, lib.get_animation("walk"))
	# Hauptgang (Entscheidungen 8 und 16): Die neuen Gänge der Ziegen („gehen“) ersetzen walk; Figuren
	# ohne walk laufen mit ihrer Sondergangart, damit auch Popochius Wegfindung einen Gang hat.
	if (
		lib.has_animation("gehen")
		and lib.has_animation("walk")
		and not lib.has_animation("gehen_vorn")
	):
		lib.remove_animation("walk")
		lib.add_animation("walk", lib.get_animation("gehen"))
	if not lib.has_animation("walk"):
		for ersatz in ERSATZ_GAENGE:
			if lib.has_animation(ersatz):
				# als Gang immer in Schleife (Wonder Wilmas „joggen“ ist als Geste einmalig und stand
				# als Gang nach sieben Bildern still, Animationsprüfung 10.12.2026)
				var gang := lib.get_animation(ersatz).duplicate() as Animation
				gang.loop_mode = Animation.LOOP_LINEAR
				lib.add_animation("walk", gang)
				break
	var ruhe: Dictionary = anims.get("idle", {})
	_ruhe_bilder = Vector2i(int(ruhe.get("von", 0)), int(ruhe.get("bilder", 0)))
	var player: AnimationPlayer = get_node("AnimationPlayer")
	if player.has_animation_library(""):
		player.remove_animation_library("")
	player.add_animation_library("", lib)
	grafik_variante = variante
	_echte_grafik = true
	_klickflaeche_setzen()
	_bild_lagen.clear()
	_koepfe.clear()
	_lage_bild = null
	geste_laeuft = false
	geste_gehalten = false
	_play_idle()
	_stand_einrichten(id)
	return true


## Erstes Bild und Zahl der Bilder der Ruhe-Schleife im Blatt (für stumme Kopien, CQFigurKopien)
var _ruhe_bilder := Vector2i.ZERO


func ruhe_bilder() -> Vector2i:
	return _ruhe_bilder


func bauplan() -> Dictionary:
	return Bauplan.figur(script_name)


func ansehen() -> String:
	Hinweise.objekt_beruehrt(bauplan().get("id", ""))
	return await Spiel.ansehen(bauplan().get("ansehen", []), "Figur/" + script_name)


func objekt_id() -> String:
	return bauplan().get("id", script_name.to_snake_case())


func on_click() -> void:
	Telemetrie.aktion_beginnen(objekt_id(), "benutzen")
	await _klick()
	Telemetrie.aktion_beenden()


func _klick() -> void:
	# Rätsel, die mehrere Figuren betreffen (Ziegen an der Brücke), regelt der Raum.
	if (
		C.player != self
		and is_instance_valid(R.current)
		and R.current.has_method("figur_benutzt")
		and await R.current.call("figur_benutzt", self, null)
	):
		return
	# AP-05 (M-07): erst zur Figur gehen, auch wenn eine Regel das Gespräch übernimmt (Verhör, Anklage)
	if C.player != self and not bauplan().get("tier", false) and not Spiel.ist_pixel():
		await Spiel.hingehen(self)
	if C.player != self and await Spiel.regel("pixel" if Spiel.ist_pixel() else "benutzen", self):
		return
	if Spiel.ist_pixel() and C.player != self:
		await _pixel_auf()
		return
	await super.on_click()


func on_right_click() -> void:
	Telemetrie.aktion_beginnen(objekt_id(), "ansehen")
	await super()
	Telemetrie.aktion_beenden()


func on_item_used(item: PopochiuInventoryItem) -> void:
	Telemetrie.aktion_beginnen(objekt_id(), "gegenstand", Telemetrie.gegenstand_id(item))
	await _gegenstand_benutzt(item)
	Telemetrie.aktion_beenden()


func _gegenstand_benutzt(item: PopochiuInventoryItem) -> void:
	if (
		is_instance_valid(R.current)
		and R.current.has_method("figur_benutzt")
		and await R.current.call("figur_benutzt", self, item)
	):
		I.active = null
		return
	if item.script_name == Spiel.PIXEL_FELD:
		I.active = null
		if await Spiel.regel("pixel", self):
			return
		await _pixel_auf()
		return
	# AP-05 (M-07, R5-W2-16): Übergaben nicht aus der Ferne; erst hingehen, dann die Regel
	if C.player != self:
		await Spiel.hingehen(self)
	if await Spiel.regel("gegenstand", self, item):
		I.active = null
		return
	await super.on_item_used(item)


func _on_click() -> void:
	if C.player == self:
		return
	# Figuren ohne Gespräch haben eigene Benutzen-Zeilen (Weinender Mann, Straßenmusiker, Piepsi; Runde 9, B60)
	var gespraech := not Bauplan.dialog(script_name).is_empty()
	if (
		not gespraech
		and await Spiel.benutzen(bauplan().get("benutzen", []), "Figur/" + script_name)
	):
		return
	if bauplan().get("tier", false):
		await Spiel.wechsel_regel("max_tier")
		return
	if gespraech:
		await reden()
		return
	await Spiel.ersatz()


func _on_double_click() -> void:
	await _on_click()


func _on_right_click() -> void:
	if C.player == self:
		return
	if await Spiel.regel("ansehen", self):
		return
	await ansehen()


func _on_middle_click() -> void:
	pass


func _on_item_used(item: PopochiuInventoryItem) -> void:
	var e := Spiel.gegenstand_zeile(
		bauplan().get("gegenstand_auf", []), Bauplan.gegenstand(item.script_name).get("id", "")
	)
	if e.is_empty():
		await Spiel.ersatz()
	else:
		await Spiel.max_geste("benutzen", true, e.zeile)  # Gegenstand auf etwas (Entscheidung 2)
		await Spiel.sagen_eintrag(e)


## Gespräch mit dieser Figur (Dialog mit gleichem Namen).
func reden() -> void:
	await Spiel.hingehen(self)
	var d: PopochiuDialog = D.get_instance(script_name)
	if not is_instance_valid(d):
		return
	if (
		d is CQDialog
		and d.plauder_erschoepft()
		and Zustand.ansehen_zaehlen("Plauder/" + script_name) == 1
	):
		# Alle Plauderoptionen weg: Max sagt einmalig eine Zeile aus SYS_PLA_MAX_*.
		var pla := Spiel.pool_zeile(Bauplan.plauder.get("MAX", []), "PLA_MAX")
		if not pla.is_empty():
			await Spiel.sagen("MAX", pla)
	if d is CQDialog and d.erschoepft():
		var zeile: String = d.abschied()
		if not zeile.is_empty():
			# Gespräch erschöpft: kein Menü, sondern die Abschiedszeilen im Wechsel
			await Spiel.sagen(zeile.split("_")[2], zeile)
			return
	await d.start()


## Pixel mit dieser Figur: reden (Tiere), kommentieren lassen (Menschen) oder WECH-Zeile.
func _pixel_auf() -> void:
	await Spiel.hingehen(self)
	for art in ["pixel_redet", "pixel_auf"]:
		for e in bauplan().get(art, []):
			if Spiel.eintrag_passt(e):
				await Spiel.sagen_eintrag(e)
				return
	if Zustand.abschnitt == "prolog":
		await Spiel.ersatz("PIX")
	else:
		await Spiel.wechsel_regel("pixel_figur")


#region Gesten ######################################################################################
## Einmalige Bewegungen aus dem Sprite-Sheet (docs/grafik/gesten-regie.md, Gemeinsame Mechanik).
## geste() spielt eine Bewegung genau einen Durchgang und kehrt danach zur Ruhe zurück (oder zur
## Redebewegung, wenn die Figur gerade spricht). Gewartet wird die Länge der Animation, nicht auf
## animation_finished; so laufen auch Schleifen (Melken, Putzen) genau einen Durchgang. Solange eine
## Geste läuft, lassen _play_idle() und _play_talk() sie in Ruhe; Laufen bricht sie ab.
## Im Testmodus und in übersprungenen Szenen passiert nichts (feste Bilder für den Bildvergleich);
## eine Bewegung, die die Figur nicht hat, wird still übergangen.
## danach: "" = zurück zur Ruhe; GESTE_HALTEN = auf dem letzten Bild stehen bleiben, bis
## geste_ende() kommt (Max liegt nach dem Fall); sonst der Name der neuen Ruhe-Bewegung
## (idle_animation), etwa „schlafen“ nach „hinlegen“. Die neue Ruhe gilt auch, wenn die Geste
## übersprungen wird.
## ab_bild, bis_bild: nur ein Teil der Bewegung, gezählt in Bildern der Bewegung (0 = erstes Bild
## im Sheet), etwa Max' Aufstehen vom Boden erst ab dem Sitzen.
const GESTE_HALTEN := "<halten>"

var geste_laeuft := false
## Auf dem letzten Bild gehalten (GESTE_HALTEN); Spiel.szene() löst das am Ende der Szene
var geste_gehalten := false
## Ausnahme davon: gehalten bis zur Blende nach der Szene (Morphäus mit Pixel im Arm)
var geste_ueber_szene := false
var _geste_nr := 0
var _geste_unterbrechbar := false
var _rede_ersatz := ""
var _lauf_tween: Tween
var _lauf_px := 0.0


## Gesten aus: Testmodus (Bildvergleich, Durchspieltests) oder übersprungene Szene.
static func gesten_aus() -> bool:
	return Spiel.testmodus or PopochiuUtils.e.cutscene_skipped


func hat_animation(anim: String) -> bool:
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	return ap != null and not anim.is_empty() and ap.has_animation(anim)


func geste(anim: String, warten := true, danach := "", ab_bild := -1, bis_bild := -1) -> void:
	await _geste_spielen(anim, -1.0, warten, danach, ab_bild, bis_bild)


## Abgang mit einer Geste, deren letztes Bild leer ist (Humbert in den Keller): die Figur verschwindet
## mit dem letzten Bild und schaltet nicht erst zurück auf die Ruhepose (R5-AN-73, Geisterbild).
func geste_und_weg(anim: String) -> void:
	if hat_animation(anim) and not gesten_aus() and is_inside_tree():
		var ap := get_node("AnimationPlayer") as AnimationPlayer
		var dauer := ap.get_animation(anim).length
		geste(anim, false)
		await get_tree().create_timer(maxf(0.0, dauer - 0.02)).timeout
	visible = false
	Spiel.figur_hier(String(script_name), false)
	visible = true  # aus dem Raum genommen; beim nächsten Auftritt wieder sichtbar


## Eine Schleife (Melken, Fußbad, Werkbank) für eine feste Zeit, danach Ruhe (oder danach, wie oben).
func geste_halten(anim: String, sekunden: float, warten := true, danach := "") -> void:
	await _geste_spielen(anim, sekunden, warten, danach)


## Zufällige Warte-Geste (Kulisse, CQRaum): wie geste(), bricht aber ab, sobald die Figur spricht.
## sekunden > 0: Schleife so lange halten.
func warte_geste(anim: String, sekunden := -1.0) -> void:
	await _geste_spielen(anim, sekunden, false, "")
	if geste_laeuft:
		_geste_unterbrechbar = true


## Warte-Folge (Kulisse, CQRaum): mehrere Gesten nacheinander, etwa der Arbeitszyklus des Schmieds
## (ins Feuer, Blasebalg, zum Amboss). Einträge sind Namen oder [Name, Sekunden] für gehaltene
## Schleifen. Spricht die Figur, läuft sie los oder kommt eine andere Geste, bricht die Folge ab.
func warte_folge(folge: Array) -> void:
	for schritt in folge:
		var anim: String = schritt[0] if schritt is Array else schritt
		var sek: float = float(schritt[1]) if schritt is Array else -1.0
		if is_talking or is_moving or not hat_animation(anim):
			return
		var nr := _geste_nr + 1
		await _geste_spielen(anim, sek, false, "")
		if _geste_nr != nr:
			return
		_geste_unterbrechbar = true
		while geste_laeuft and _geste_nr == nr and is_inside_tree():
			await get_tree().process_frame
		if _geste_nr != nr or is_talking or is_moving:
			return


## Statt talk spielt beim nächsten Satz dieser Figur diese Bewegung (Opa „panik“).
func rede_geste(anim: String) -> void:
	# barfuß in Olympia: Die Handbewegungen sind mit Schuhen gezeichnet (Runde 9, B37)
	if String(idle_animation) == "stand_barfuss" or sitzt_im_bad():
		anim = ""
	_rede_ersatz = anim


## Waldemar im Fußbad (bad_fliege, bad_ruhe): keine Gesten, die im Stehen gezeichnet sind
func sitzt_im_bad() -> bool:
	return String(idle_animation).begins_with("bad_")


## Neue Ruhe-Bewegung; gibt es dazu ein eigenes Reden („bad_ruhe_reden“), gilt es mit
func _neue_ruhe(anim: String) -> void:
	var vorher := String(idle_animation) + "_reden"
	idle_animation = anim
	if hat_animation(anim + "_reden"):
		talk_animation = anim + "_reden"
	elif String(talk_animation) == vorher:
		talk_animation = "talk"


## Legt weg, was die Figur seit einer Zeile in der Hand hält (Klemmbrett, Vertrag). Ohne Gesten nur die Ruhe.
func ablegen(anim: String) -> void:
	if String(idle_animation) != "idle":
		await geste(anim, true, "idle")


## Beendet eine gehaltene Geste (GESTE_HALTEN) oder bricht eine laufende ab.
func geste_ende() -> void:
	if not geste_laeuft:
		return
	_geste_nr += 1
	geste_laeuft = false
	geste_gehalten = false
	_zur_ruhe()


func _geste_spielen(
	anim: String, sekunden: float, warten: bool, danach: String, ab_bild := -1, bis_bild := -1
) -> void:
	_gang_tempo(1.0)
	var neue_ruhe := not danach.is_empty() and danach != GESTE_HALTEN and hat_animation(danach)
	if gesten_aus() or not is_inside_tree() or not _echte_grafik or not hat_animation(anim):
		if neue_ruhe:
			_neue_ruhe(danach)
			if not geste_laeuft and not is_talking and not is_moving:
				_play_idle()
		return
	var ap: AnimationPlayer = get_node("AnimationPlayer")
	var a := ap.get_animation(anim)
	var start := _bild_zeit(a, ab_bild, true)
	var ende := a.length if bis_bild < 0 else _bild_zeit(a, bis_bild, false)
	var dauer := sekunden if sekunden > 0.0 else maxf(0.05, ende - start)
	_geste_nr += 1
	var nr := _geste_nr
	geste_laeuft = true
	geste_gehalten = false
	_geste_unterbrechbar = false
	ap.play(anim)
	ap.seek(start, true)
	if warten:
		await _geste_abwarten(nr, dauer, danach, ap)
	else:
		_geste_abwarten(nr, dauer, danach, ap)


## Zeit des ersten (anfang) oder das Ende des letzten Schritts, der Bild nr der Bewegung zeigt.
func _bild_zeit(a: Animation, nr: int, anfang: bool) -> float:
	if nr < 0 or a.get_track_count() == 0 or a.track_get_key_count(0) == 0:
		return 0.0 if anfang else a.length
	var schluessel := a.track_get_key_count(0)
	var erstes := 1 << 30
	for k in schluessel:
		erstes = mini(erstes, int(a.track_get_key_value(0, k)))
	var schritt := a.length / schluessel
	var treffer := -1
	for k in schluessel:
		if int(a.track_get_key_value(0, k)) == erstes + nr:
			treffer = k
			if anfang:
				break
	if treffer < 0:
		return 0.0 if anfang else a.length
	return a.track_get_key_time(0, treffer) + (0.0 if anfang else schritt)


func _geste_abwarten(nr: int, dauer: float, danach: String, ap: AnimationPlayer) -> void:
	var zeit := 0.0
	while zeit < dauer:
		await get_tree().process_frame
		if nr != _geste_nr or not is_inside_tree():
			return
		if PopochiuUtils.e.cutscene_skipped:
			break
		zeit += get_process_delta_time()
	if nr != _geste_nr:
		return
	if danach == GESTE_HALTEN:
		ap.pause()  # letztes Bild bleibt, bis geste_ende() kommt
		geste_gehalten = true
		return
	geste_laeuft = false
	if not danach.is_empty() and hat_animation(danach):
		_neue_ruhe(danach)
	_zur_ruhe()


func _zur_ruhe() -> void:
	if not is_inside_tree() or is_moving:
		return
	if is_talking and _ausgeredet != _satz_nr:
		_play_talk()
	else:
		_play_idle()


## Bild, in dem eine Einleitung (<name>_ein) in ihre Redebewegung überging, siehe _play_idle()
var _einleitung_bild := -1


func _play_idle() -> void:
	if laeuft_gerade():
		return
	_gang_tempo(1.0)
	if geste_laeuft:
		return
	# Redegeste ohne Schleife ist vor dem Satzende fertig: weiterreden statt Ruhe
	if _rede_geste_satz == _satz_nr and (is_talking or redet_ohne_text) and hat_animation("talk"):
		_rede_geste_satz = -1
		var ap := get_node("AnimationPlayer") as AnimationPlayer
		ap.play("talk")
		return
	var vorher := current_animation
	# Ausklang, Gegenstück zur Einleitung in _play_talk(): „<name>_aus“ läuft einmal, bevor die Ruhe beginnt
	# (Opa nimmt nach der Panik die Hände wieder herunter)
	var spieler := get_node_or_null("AnimationPlayer") as AnimationPlayer
	# Einleitung zu Ende, der Satz läuft noch: Popochiu ruft nach jeder fertigen Bewegung die Ruhe, oft mehrmals im
	# selben Bild (jedes play_animation() wartet für sich). Kam das vor dem Zeitgeber in _play_talk() an, stand die
	# Figur für den ganzen Satz still (24.12., Opas Panik in 2 von 4 Läufen)
	if spieler != null and (is_talking or redet_ohne_text):
		var einleitung := String(spieler.assigned_animation)
		if (
			not spieler.is_playing()
			and einleitung.ends_with("_ein")
			and spieler.has_animation(einleitung.trim_suffix("_ein"))
		):
			spieler.play(einleitung.trim_suffix("_ein"))
			_einleitung_bild = Engine.get_process_frames()
		if _einleitung_bild == Engine.get_process_frames():
			return
	if spieler != null and spieler.is_playing() and not Spiel.testmodus:
		var ausklang := spieler.current_animation + "_aus"
		if spieler.current_animation.ends_with("_aus"):
			return
		if spieler.has_animation(ausklang):
			spieler.play(ausklang)
			await get_tree().create_timer(spieler.get_animation(ausklang).length).timeout
			# nur weiter, wenn inzwischen nichts anderes läuft (neuer Satz, Geste, Gang)
			if not is_instance_valid(self) or spieler.current_animation not in [ausklang, ""]:
				return
	super()
	_ruhe_versetzen(vorher)
	_ruhe_tempo()


## Ruhe-Schleifen laufen je Figur leicht verschieden schnell (90 bis 110 %, fest aus dem Namen), damit
## gleich lange Schleifen nebeneinander nicht im Gleichtakt bleiben (Animationsprüfung 10.12.2026).
## Im Testmodus nicht (Bildvergleiche).
func _ruhe_tempo() -> void:
	if Spiel.testmodus:
		return
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	if ap == null or not ap.current_animation.begins_with(idle_animation):
		return
	var anteil := float(absi(hash(objekt_id() + "/takt")) % 1000) / 1000.0
	ap.speed_scale = 0.9 + 0.2 * anteil


## Ruhe nicht im Gleichtakt (AP-03, Review 21.11., R5-AN-57): Beginnt die Ruhe-Schleife neu, startet sie
## an einer Stelle, die aus dem Namen der Figur folgt (fest, damit Bildvergleiche gleich bleiben). So wechseln
## Minka und Berta in der Taverne nicht mehr gleichzeitig ihre Bilder.
func _ruhe_versetzen(vorher: String) -> void:
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	if ap == null or not ap.is_playing() or ap.current_animation == vorher:
		return
	var a := ap.get_animation(ap.current_animation)
	if a == null or a.loop_mode == Animation.LOOP_NONE or a.length <= 0.0:
		return
	if not ap.current_animation.begins_with(idle_animation):
		return
	var anteil := float(absi(hash(objekt_id())) % 1000) / 1000.0
	ap.seek(a.length * anteil, true)


func _play_talk() -> void:
	if laeuft_gerade():
		return
	_gang_tempo(1.0)
	if geste_laeuft:
		return
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	var vorher: String = ap.current_animation if ap != null else ""
	super()
	# Einleitung (Nr 1035, Hermes): Gibt es zur Redebewegung „<name>_ein“, läuft sie einmal, wenn die Figur aus
	# einer anderen Bewegung in diese Redebewegung wechselt (Hermes holt erst die Rolle aus der Tasche)
	if (
		ap != null
		and ap.current_animation != vorher
		and ap.has_animation(ap.current_animation + "_ein")
	):
		var ziel: String = ap.current_animation
		ap.play(ziel + "_ein")
		await get_tree().create_timer(ap.get_animation(ziel + "_ein").length).timeout
		# nur weiter, wenn inzwischen nichts anderes läuft (Satz zu Ende, Geste, Gang)
		if is_instance_valid(self) and ap.current_animation == ziel + "_ein":
			ap.play(ziel)


func _play_walk(target_pos: Vector2) -> void:
	if geste_laeuft:
		_geste_nr += 1
		geste_laeuft = false
		geste_gehalten = false
	super(target_pos)
	# Mit Präfix (Treppe: „treppe_walk“) spielt Popochiu den Gang mit Präfix; der Beinfaktor muss dessen
	# Schrittweite nehmen, nicht die von „walk“ (Prüfung 9.12.: Max glitt mit 0,9 Tritten je Sekunde über die Treppe)
	var gang := walk_animation
	if not animation_prefix.is_empty() and hat_animation(animation_prefix + walk_animation):
		gang = animation_prefix + walk_animation
	_gang_tempo(_bein_faktor(_gang_in_richtung(gang, target_pos), current_walk_speed))


## Schrittweite und Lauftempo (AP-03, Review 21.11., R5-AN-09): tools/schritt.py schreibt je Gang
## „schritt_px“ (Strecke des Standfußes je Zyklus) in die Figurendaten. Bewegt sich die Figur mit tempo
## Pixeln je Sekunde, laufen die Beine mit tempo / (schritt_px × Größe / Zyklusdauer), damit der Standfuß
## am Boden bleibt; begrenzt auf BEINE_MIN bis BEINE_MAX, damit eine ungenaue Messung die Bewegung nicht
## verzerrt. Ohne schritt_px gilt wie bisher der Ausgleich der Raum-„skala“ (CQRaum.tiefe_anwenden).
const BEINE_MIN := 0.6
const BEINE_MAX := 1.6
## Treppe (9.12.): Der Treppengang tritt je Zyklus zweimal, sein gemessenes schritt_px (34) ist aber kürzer als zwei
## Stufen (2 × 28 px). Mit 2,2 tritt Max bei STUFE_TEMPO 0,5 etwa einmal je Stufe.
const BEINE_MAX_TREPPE := 2.2


## Natürliches Tempo eines Gangs in Pixeln je Sekunde bei der aktuellen Größe (0, wenn unbekannt).
func gang_tempo_natuerlich(gang := "walk") -> float:
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	if ap == null or not ap.has_animation(gang):
		return 0.0
	var a := ap.get_animation(gang)
	if not a.has_meta("schritt_px") or a.length <= 0.0:
		return 0.0
	return float(a.get_meta("schritt_px")) * absf(scale.x) / a.length


## CX-2 (Codex-Review 5.12.): Auf fast senkrechten Wegen spielt Popochiu walk_d oder walk_u (gehen_vorn,
## gehen_hinten, bei Pixel 70 ms statt 30 ms je Bild). Der Beinfaktor rechnet dann mit deren schritt_px,
## nicht mit der Schrittweite des Seitengangs. Gleiche Winkelgrenze wie Popochiu (67,5 bis 112,5 Grad).
func _gang_in_richtung(gang: String, ziel: Vector2) -> String:
	if gang != "walk":
		return gang
	var d := ziel - global_position
	if d.length() < 1.0:
		return gang
	var winkel := rad_to_deg(absf(atan2(d.y, d.x)))
	if winkel < 67.5 or winkel > 112.5:
		return gang
	var richtung := "walk_d" if d.y > 0.0 else "walk_u"
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	if ap and ap.has_animation(richtung) and ap.get_animation(richtung).has_meta("schritt_px"):
		return richtung
	return gang


## Tiefe (Prüffund 799, Sebastian 12.12.: „Max läuft gefühlt immer noch zu schnell“): Ein Pixel nach
## vorn oder hinten ist im Raum ein viel längerer Weg als ein Pixel zur Seite. Mit demselben Tempo wie
## seitlich rannte Max den Dachboden in einer halben Sekunde hinunter. Auf senkrechten Wegen gilt deshalb
## TIEFE_TEMPO des Tempos, auf schrägen anteilig (nach dem Quadrat des Höhenanteils). 0,6 wirkte noch wie
## Rutschen (Sebastian 12.12. 16:27): ein Schritt nach vorn ist im Bild nur etwa 30 px lang.
## Meta „tempo_variante“: eigener Faktor für ein anderes Bild der Figur (Pixel im Ziegenfell).
const TIEFE_TEMPO := 0.4


func get_current_walk_speed() -> float:
	var v: float = super() * float(get_meta("tempo_variante", 1.0))
	if _navigation_path.is_empty():
		return v
	return v * tiefen_faktor(_navigation_path[0] - get_buffered_position())


## Anteil des Tempos auf einem Weg in Richtung d (1 seitlich, TIEFE_TEMPO senkrecht); gilt auch für laufen_zu.
static func tiefen_faktor(d: Vector2) -> float:
	var l2 := d.length_squared()
	if l2 < 1.0:
		return 1.0
	return 1.0 - (1.0 - TIEFE_TEMPO) * d.y * d.y / l2


func _bein_faktor(gang: String, tempo: float) -> float:
	var natuerlich := gang_tempo_natuerlich(gang)
	if natuerlich <= 0.0 or tempo <= 0.0:
		return float(get_meta("gang_tempo", 1.0))
	return clampf(
		tempo / natuerlich,
		BEINE_MIN,
		BEINE_MAX_TREPPE if gang.begins_with("treppe_") else BEINE_MAX
	)


## Läuft die Figur im Raum schneller als ihre Größe (CQRaum.tiefe_anwenden, Raum-„skala“), laufen
## die Beine mit, damit die Füße nicht rutschen.
func _gang_tempo(faktor: float) -> void:
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	if ap:
		ap.speed_scale = faktor


## Nummer im Sheet von Bild nr der Bewegung anim (-1, wenn es die Bewegung nicht gibt).
func sheet_bild(anim: String, nr: int) -> int:
	if not hat_animation(anim):
		return -1
	var a := (get_node("AnimationPlayer") as AnimationPlayer).get_animation(anim)
	var von := 1 << 30
	for k in a.track_get_key_count(0):
		von = mini(von, int(a.track_get_key_value(0, k)))
	return von + nr


## Letztes Bild der Bewegung (nach der Abspielfolge).
func letztes_bild(anim: String) -> int:
	if not hat_animation(anim):
		return -1
	var a := (get_node("AnimationPlayer") as AnimationPlayer).get_animation(anim)
	return int(a.track_get_key_value(0, a.track_get_key_count(0) - 1))


## Sekunden bis zum ersten Schritt, der Bild nr der Bewegung zeigt.
func bild_zeit(anim: String, nr: int) -> float:
	if not hat_animation(anim):
		return 0.0
	return _bild_zeit(
		(get_node("AnimationPlayer") as AnimationPlayer).get_animation(anim), nr, true
	)


## Wartet, bis die laufende Geste ihr Bild nr wirklich zeigt (oder endet). Für Übergaben genauer als ein
## Timer mit bild_zeit: Sonst halten kurz beide den Gegenstand in der Hand (Runde 4, 1.1.2027).
func auf_bild(anim: String, nr: int) -> void:
	if not geste_laeuft or not hat_animation(anim):
		return
	var a := (get_node("AnimationPlayer") as AnimationPlayer).get_animation(anim)
	var erstes := 1 << 30
	for k in a.track_get_key_count(0):
		erstes = mini(erstes, int(a.track_get_key_value(0, k)))
	var sp := get_node("Sprite2D") as Sprite2D
	while geste_laeuft and sp.frame != erstes + nr:
		await sp.frame_changed


## Waagrechter Versatz im Bild (nach Blickrichtung), um den die Figur in Sheet-Bild b gegenüber
## Sheet-Bild a liegt: so lassen sich zwei Bewegungen aneinanderfügen, deren Posen im Sheet
## verschieden ausgerichtet sind (Max liegt nach dem Fall anders als beim Aufstehen).
func bild_versatz(a: int, b: int) -> float:
	var sp := get_node("Sprite2D") as Sprite2D
	return (bild_lage(b).x - bild_lage(a).x) * (-1.0 if sp.flip_h else 1.0)


## Lage jedes Bilds im Sheet (Unterkante über dem Fußpunkt, waagrechte Mitte), für Sprünge mit
## eingemalter Höhe. Einmal je Bild gemessen.
var _bild_lagen := {}
## Das Bild des Blatts für _bild_lage, einmal geholt statt je Bild (Animationsprüfung 10.12.2026).
var _lage_bild: Image = null


func bild_lage(bild_nr: int) -> Vector2:
	return _bild_lage(bild_nr)


func _bild_lage(bild_nr: int) -> Vector2:
	if _bild_lagen.has(bild_nr):
		return _bild_lagen[bild_nr]
	var sp := get_node("Sprite2D") as Sprite2D
	var lage := Vector2.ZERO
	if _lage_bild == null and sp.texture:
		_lage_bild = sp.texture.get_image()
		if _lage_bild and _lage_bild.is_compressed():
			_lage_bild.decompress()
	var img := _lage_bild
	if img:
		var w := img.get_width() / sp.hframes
		var h := img.get_height() / sp.vframes
		var x0 := (bild_nr % sp.hframes) * w
		var y0 := (bild_nr / sp.hframes) * h
		var rect := img.get_region(Rect2i(x0, y0, w, h)).get_used_rect()
		if rect.size.x > 0:
			lage = Vector2(rect.position.x + rect.size.x / 2.0 - w / 2.0, h - rect.end.y)
	_bild_lagen[bild_nr] = lage
	return lage


## Kopf im gerade gezeigten Bild (die obersten 40 gemalten Zeilen, bei kleinen Figuren die halbe Höhe) als
## Rechteck auf dem Bildschirm; leer, wenn die Figur nichts zeigt. Das Textfeld weicht damit Gesichtern aus.
var _koepfe := {}
## Figuren, deren oberste Zeilen nicht ihr Kopf sind (Ausschnitt in der Zelle, Blick nach rechts)
const KOPF_FEST := {"philosoph": Rect2i(88, 4, 46, 60)}  # in der Tonne


func kopf_auf_dem_schirm() -> Rect2:
	var sp := get_node_or_null("Sprite2D") as Sprite2D
	if sp == null or sp.texture == null or not _echte_grafik or not is_visible_in_tree():
		return Rect2()
	if not _koepfe.has(sp.frame):
		_bild_lage(sp.frame)  # holt das Blatt
		var kopf: Rect2i = KOPF_FEST.get(_grafik_id, Rect2i())
		if _lage_bild and not kopf.has_area():
			var w := _lage_bild.get_width() / sp.hframes
			var h := _lage_bild.get_height() / sp.vframes
			var ecke := Vector2i((sp.frame % sp.hframes) * w, (sp.frame / sp.hframes) * h)
			var bild := _lage_bild.get_region(Rect2i(ecke, Vector2i(w, h)))
			var umriss := bild.get_used_rect()
			if umriss.size.y > 0:
				var hoch := mini(40, ceili(umriss.size.y * 0.5))
				var oben := Rect2i(umriss.position, Vector2i(umriss.size.x, hoch))
				kopf = bild.get_region(oben).get_used_rect()
				kopf.position += umriss.position
		_koepfe[sp.frame] = kopf
	var k: Rect2i = _koepfe[sp.frame]
	if k.size.x <= 0:
		return Rect2()
	var feld := sp.get_rect()
	var links := float(k.position.x)
	if sp.flip_h:
		links = feld.size.x - k.end.x
	return (
		sp.get_global_transform_with_canvas()
		* Rect2(feld.position + Vector2(links, k.position.y), Vector2(k.size))
	)


## Sprung mit den Bildern der Bewegung „springen“ (Pixel): Ducken und Aufrichten am Platz, in der
## Luft die Flugbilder, Landung. Die Höhe und der Vorschub, die in den Flugbildern schon eingemalt
## sind, werden herausgerechnet; die Flugbahn macht allein der Bogen (Entscheidung 13). „flug“ in den
## Figurdaten nennt das erste und letzte Flugbild (davor Ducken und Abstoßen, danach Landung),
## „mitte_x“ je Bild die Rumpfmitte, damit der schwingende Schwanz den Körper nicht verschiebt.
func _springen_mit_bildern(ziel: Vector2, bogen: float, dauer: float) -> void:
	var sp := get_node("Sprite2D") as Sprite2D
	var ap := get_node("AnimationPlayer") as AnimationPlayer
	var a := ap.get_animation("springen")
	var von := 1 << 30
	var letztes := 0
	for k in a.track_get_key_count(0):
		von = mini(von, int(a.track_get_key_value(0, k)))
		letztes = maxi(letztes, int(a.track_get_key_value(0, k)))
	letztes -= von
	var flug: Array = a.get_meta("flug", [4, 5])
	var flug_von := int(flug[0])
	var flug_bis := int(flug[1])
	var mitte_x: Array = a.get_meta("mitte_x", [])
	_geste_nr += 1
	var nr := _geste_nr
	geste_laeuft = true
	ap.stop()
	var lage_vorher := sp.position
	var bezug := _bild_lage(von)
	var zeige := func(n: int):
		var l := _bild_lage(von + n)
		var weg := l.x - bezug.x if mitte_x.is_empty() else float(mitte_x[n]) - float(mitte_x[0])
		var dx := weg * (-1.0 if not sp.flip_h else 1.0)
		sp.frame = von + n
		sp.position = lage_vorher + Vector2(dx, l.y - bezug.y)
	var start := position
	var spitze := minf(start.y, ziel.y) - bogen
	var t := create_tween()
	for n in range(1, flug_von):  # ducken und abstoßen
		t.tween_callback(zeige.bind(n))
		t.tween_interval(0.22 / (flug_von - 1))
	t.tween_callback(zeige.bind(flug_von))
	t.tween_callback(func(): in_der_luft = true)
	t.tween_method(
		func(k: float):
			var n := mini(flug_von + int(k * (flug_bis - flug_von + 1)), flug_bis)
			if sp.frame != von + n:
				zeige.call(n)
			var x := lerpf(start.x, ziel.x, k)
			var y := bogen_y(start.y, ziel.y, spitze, k)
			position = Vector2(x, y)
			sync_buffered_position(),
		0.0,
		1.0,
		dauer
	)
	t.tween_callback(func(): in_der_luft = false)
	for n in range(flug_bis + 1, letztes + 1):  # Landung
		t.tween_callback(zeige.bind(n))
		t.tween_interval(maxf(0.1 / (letztes - flug_bis), 0.04))
	t.tween_callback(zeige.bind(0))
	t.tween_interval(0.06)
	await t.finished
	in_der_luft = false
	sp.position = lage_vorher
	if nr == _geste_nr:
		geste_laeuft = false
		_zur_ruhe()


#endregion

## Atmen und Kontaktschatten (Prüfung der Werkzeuge, 9.12.2026): ohne neue Bilder, mit den Maßen des
## ersten Ruhebilds aus game/daten/figuren_stand.json (tools/stand_masse.py).
## Atmen: Figuren mit starrer Ruhe-Schleife (höchstens 4 Bilder) heben alle ATEM_TAKT Sekunden den
## Oberkörper um einen Pixel. Eine Kopie des Bildteils oberhalb der Brustlinie liegt dann einen Pixel
## höher über dem Bild; die Zeile an der Brustlinie steht doppelt. Nur in der Ruhe, nicht beim Reden,
## Gehen oder in Gesten; im Testmodus nie (Bildvergleiche). Jede Figur atmet in ihrem eigenen Takt.
## Schatten: flache Pixel-Ellipse unter den Füßen, hinter der Figur; auch im Testmodus (steht still).
const ATEM_TAKT := 3.2
const ATEM_OBEN := 0.42
const SCHATTEN_FARBE := Color(0.05, 0.04, 0.08, 0.3)
## Fund 375 (Stufe C): In Räumen mit deutlich gerichtetem Licht (gemalte Schlagschatten im Hintergrund) zieht
## sich der Kontaktschatten kurz in dieselbe Richtung. Wert: Versatz der Schattenspitze in Pixeln.
const SCHLAGSCHATTEN := {"HafenSyrakus": Vector2(-13, 5)}
const ATEM_SHADER := preload("res://shader/atem_schnitt.gdshader")
static var _stand_masse := {}
var _atem: Sprite2D = null
var _atem_versatz := 0.0
var _atem_takt := ATEM_TAKT
var _atem_material: ShaderMaterial = null
var _schatten_boden := 0.0
## Während eines Sprungs oder Flugs (springen_zu, flugbahn) liegt kein Schatten am Boden der fliegenden Figur.
var in_der_luft := false
var _schatten: Polygon2D = null
var _schatten_x := 0.0
var _schatten_rx := 0.0
var _schatten_raum := ""
## Stelle der letzten Bodenprobe für die Schatten-Deckkraft (Fund 1436)
var _schatten_probe := Vector2(INF, INF)
## Hintergrundbild des aktuellen Raums zum Abtasten der Bodenhelligkeit (nur eines im Speicher)
static var _boden_bild := {}
var _stand_timer: Timer = null


static func stand_mass(id: String) -> Dictionary:
	if _stand_masse.is_empty():
		var t: Variant = JSON.parse_string(
			FileAccess.get_file_as_string("res://daten/figuren_stand.json")
		)
		_stand_masse = t if t is Dictionary else {"": {}}
	return _stand_masse.get(id, {})


func _stand_einrichten(id: String) -> void:
	for n in [_atem, _schatten, _stand_timer]:
		if is_instance_valid(n):
			n.queue_free()
	_stand_timer = null
	_atem = null
	_schatten = null
	var m := stand_mass(id)
	var sp := get_node("Sprite2D") as Sprite2D
	if m.is_empty() or sp == null or sp.texture == null:
		return
	_schatten_boden = float(m.get("boden", 0))
	if m.get("schatten", false):
		var fuss: Array = m.fuss
		_schatten_rx = float(fuss[1]) + 2.0
		_schatten = Polygon2D.new()
		_schatten.name = "Schatten"
		_schatten_raum = ""
		_schatten.polygon = _schatten_form(Vector2.ZERO)
		_schatten.color = SCHATTEN_FARBE
		_schatten_x = float(fuss[0])
		_schatten.position = Vector2(_schatten_x, -float(m.get("boden", 0)))
		add_child(_schatten)
		move_child(_schatten, 0)
		_schatten.owner = self  # Popochiu räumt beim Raumwechsel fremde Kinder ab (exit_room)
		_schatten_probe = Vector2(INF, INF)
	if m.get("atmen", false):
		_atem = Sprite2D.new()
		_atem.name = "Atem"
		_atem.texture = sp.texture
		_atem.centered = false
		_atem.region_enabled = true
		_atem.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		_atem.visible = false
		_atem.set_meta("brust", int(m.brust))
		sp.add_child(_atem)
		var anteil := float(absi(hash(id + String(name))) % 1000) / 1000.0
		# Eigener Takt je Figur (2,7 bis 3,7 s), damit volle Räume nicht im Gleichschritt atmen
		_atem_takt = ATEM_TAKT * (0.85 + 0.3 * anteil)
		_atem_versatz = anteil * _atem_takt
		# Oberkörper des Hauptbilds ausblenden, solange die Kopie darüber liegt (sonst bleibt die alte Kontur
		# an Überhängen stehen). Nur ohne fremdes Material (Comic-Kanal betrifft Max und Pixel, die nicht atmen).
		if sp.material == null or sp.material == _atem_material:
			_atem_material = ShaderMaterial.new()
			_atem_material.shader = ATEM_SHADER
			_atem_material.set_shader_parameter("schnitt", float(m.brust))
			_atem_material.set_shader_parameter(
				"bild_hoehe", float(sp.texture.get_height() / sp.vframes)
			)
			_atem_material.set_shader_parameter("blatt_hoehe", float(sp.texture.get_height()))
			sp.material = _atem_material
			# Die Kopie läuft durch denselben Shader (nie ausgeblendet): ohne Material zeichnete Godot sie
			# heller als das Hauptbild, sobald der Raum die Figuren tönt (Spukhaus, Dorfplatz; Sebastian 10.12.)
			var kopie := _atem_material.duplicate() as ShaderMaterial
			kopie.set_shader_parameter("aktiv", 0.0)
			_atem.material = kopie
		else:
			_atem.use_parent_material = true
		# Fable-Review R6-AN-306: Startet eine Geste, Rede oder ein Gang, die Kopie sofort ausblenden; der Takt
		# unten läuft nur alle 50 ms, so stand der Oberkörper ein Bild lang doppelt über der neuen Bewegung
		var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
		if ap and not ap.current_animation_changed.is_connected(_atem_bei_wechsel):
			ap.current_animation_changed.connect(_atem_bei_wechsel)
	if _atem or _schatten:
		_stand_timer = Timer.new()
		_stand_timer.wait_time = 0.05
		_stand_timer.autostart = true
		_stand_timer.timeout.connect(_stand_takt)
		sp.add_child(_stand_timer)


func _atem_bei_wechsel(anim: StringName) -> void:
	if anim == &"idle" or not is_instance_valid(_atem) or not _atem.visible:
		return
	_atem.visible = false
	var sp := get_node_or_null("Sprite2D") as Sprite2D
	if _atem_material and sp and sp.material == _atem_material:
		_atem_material.set_shader_parameter("aktiv", 0.0)


## Pixel-Ellipse unter den Füßen; mit Versatz die konvexe Hülle aus ihr und einer schmaleren Ellipse an der
## Schattenspitze (kurzer Schlagschatten).
func _schatten_form(versatz: Vector2) -> PackedVector2Array:
	var rx := _schatten_rx
	var ry := clampf(roundf(rx * 0.16), 2.0, 5.0)
	var punkte := PackedVector2Array()
	for j in 20:
		var w := TAU * j / 20.0
		punkte.append(Vector2(roundf(cos(w) * rx), roundf(sin(w) * ry)))
	if versatz == Vector2.ZERO:
		return punkte
	for j in 20:
		var w := TAU * j / 20.0
		punkte.append(
			Vector2(roundf(cos(w) * rx * 0.7 + versatz.x), roundf(sin(w) * ry * 0.7 + versatz.y))
		)
	return Geometry2D.convex_hull(punkte)


## Fund 1436 (Stufe C): Auf hellem Sand und Marmor (Stadion, Agora) war der Schatten mit Deckkraft 0,3 kaum zu
## sehen. Die Deckkraft folgt der Bodenhelligkeit unter den Füßen: 0,3 auf dunklem und mittlerem Boden, bis 0,45
## auf sehr hellem.
func _schatten_deckkraft() -> void:
	if not is_instance_valid(R.current) or not R.current.has_node("Props/Background"):
		return
	if R.current.script_name != _schatten_raum:
		_schatten_raum = R.current.script_name
		_schatten.polygon = _schatten_form(SCHLAGSCHATTEN.get(_schatten_raum, Vector2.ZERO))
	# Background ist ein PopochiuProp (Area2D) mit zentriertem Sprite, kein Sprite2D
	var bg := R.current.get_node("Props/Background") as Node2D
	var tex = bg.get("texture") if bg else null
	if not tex is Texture2D:
		return
	var pfad: String = tex.resource_path
	var bild: Image = _boden_bild.get(pfad)
	if bild == null:
		bild = tex.get_image()
		if bild == null:
			return
		if bild.is_compressed():
			bild.decompress()
		_boden_bild = {pfad: bild}
	var p := global_position - bg.global_position + Vector2(bild.get_size()) / 2.0
	var summe := 0.0
	var n := 0
	for dx: int in [-6, 0, 6]:
		for dy: int in [-1, 2]:
			var x := int(p.x) + dx
			var y := int(p.y) + dy
			if x >= 0 and y >= 0 and x < bild.get_width() and y < bild.get_height():
				summe += bild.get_pixel(x, y).get_luminance()
				n += 1
	if n == 0:
		return
	var hell := clampf((summe / n - 0.55) / 0.35, 0.0, 1.0)
	_schatten.color.a = lerpf(SCHATTEN_FARBE.a, 0.45, hell)


## Popochiu schaltet _process der Figuren ab; darum ein eigener Takt (Timer am Sprite, überlebt den
## Raumwechsel, weil Popochiu nur direkte Kinder der Figur abräumt).
func _stand_takt() -> void:
	var sp := get_node_or_null("Sprite2D") as Sprite2D
	if sp == null:
		return
	if is_instance_valid(_schatten):
		_schatten.position.x = -_schatten_x if sp.flip_h else _schatten_x
		# Auf der Treppe (CQRaum.stufen_anwenden versetzt das Bild auf die Stufe) mit dem Bild mitgehen; beim
		# Steigen stehen die Füße auf zwei Stufen, dort kein Schatten
		# Bodenabstand behalten: Bei 17 Figuren aus Welt 3 enden die Füße 8 px über der Zellunterkante; vorher
		# setzte dieser Takt den Schatten nach 50 ms an die Unterkante (Prüfung 10.12.)
		_schatten.position.y = sp.position.y - _schatten_boden
		_schatten.visible = not animation_prefix.begins_with("treppe") and not in_der_luft
		var raum_neu := is_instance_valid(R.current) and R.current.script_name != _schatten_raum
		if raum_neu or global_position.distance_to(_schatten_probe) > 6.0:
			_schatten_probe = global_position
			_schatten_deckkraft()
	if not is_instance_valid(_atem):
		return
	var ap := get_node_or_null("AnimationPlayer") as AnimationPlayer
	var ruht := (
		not Spiel.testmodus
		and not geste_laeuft
		and not is_talking
		and not is_moving
		and ap != null
		and ap.current_animation == "idle"
		and sp.visible
	)
	# Nur in der echten Ruhe „idle“: Die Brustlinie ist am ersten Ruhebild gemessen; eine ersatzweise gesetzte
	# Ruhe (Goblin „pickel“) hat eine andere Haltung (Codex-Prüfung 10.12.)
	var t := fmod(Time.get_ticks_msec() / 1000.0 + _atem_versatz, _atem_takt)
	_atem.visible = ruht and t < _atem_takt * ATEM_OBEN
	if _atem_material and sp.material == _atem_material:
		_atem_material.set_shader_parameter("aktiv", 1.0 if _atem.visible else 0.0)
	if not _atem.visible:
		return
	var w := sp.texture.get_width() / sp.hframes
	var h := sp.texture.get_height() / sp.vframes
	var brust: int = _atem.get_meta("brust")
	# Drei Zeilen mehr als die Brustlinie: Die Kopie überlappt das Hauptbild um zwei Zeilen. Mit nur einer Zeile
	# trafen Kopie und Schnittkante bei gebrochener Skala nicht dieselbe Bildschirmzeile, und eine 1 px hohe
	# durchsichtige Naht lief quer durch die Brust (Fable-Review R6-AN-304, Sicherheitsmann im Empfang)
	_atem.region_rect = Rect2(
		(sp.frame % sp.hframes) * w, (sp.frame / sp.hframes) * h, w, mini(brust + 3, h)
	)
	_atem.flip_h = sp.flip_h
	_atem.position = Vector2(-w / 2.0, -h - 1.0) + sp.offset + Vector2(0, h / 2.0)
