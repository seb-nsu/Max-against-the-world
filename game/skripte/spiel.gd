extends Node
## Autoload „Spiel“: gemeinsame Abläufe für alle Räume.
##
## - sagen(): jede Zeile über ihre Zeilen-ID aus texte.csv, Kaskaden (_2, _3) als Folgeblasen
## - szene(): Zwischensequenz (mit Esc überspringbar), merkt Speicherwünsche vor
## - ansehen/hingehen/nehmen/ersatz: Standardverhalten der Basisklassen (CQHotspot …)
## - Figurenwechsel Max ↔ Pixel (Tab oder Porträt), Pixel-Feld in der Inventarleiste
## - Begleiter: Max und Pixel stehen ab Welt 1 immer zusammen im Raum, dazu Folgefiguren
## - Zurufe nach 45 Sekunden ohne Eingabe, Nahansicht, Notizbuch, Meldungen
##
## Testmodus (tests/): Zeilen werden nur protokolliert, Wege nicht gelaufen, Überlagerungen
## nicht gezeigt. So läuft der Lösungspfad headless ohne Mausklicks durch.

signal zeile_gesagt(schluessel: String)
## Kürzel der Figur, die gerade spricht (leer, wenn niemand): Effekte mit „spricht“ im Layout
## laufen nur dann (Sprechanlage der Glastür, W3-B34)
var spricht := ""
signal prolog_beendet
signal figur_gewechselt(neu: PopochiuCharacter)
## Eine Ersatzzeile kam (Telemetrie: Ersatzzeilen und Fehlklicks je Objekt)
signal ersatz_gesagt(kuerzel: String, zeile: String)

## Sprecherkürzel der Welt-Tabellen → Popochiu-Figur
const KUERZEL := {"MAX": "Max", "PIX": "Pixel", "OPA": "Opa"}
## Zurufe nach so vielen Sekunden ohne Eingabe (skript/prolog.md, Zurufe)
const ZURUF_NACH := 45.0
const HUD := preload("res://oberflaeche/hud.tscn")
const NAHANSICHT := preload("res://oberflaeche/nahansicht.tscn")
const NOTIZBUCH := preload("res://oberflaeche/notizbuch.tscn")
const REISETASCHE := preload("res://oberflaeche/reisetasche.tscn")
const PAUSEMENUE := preload("res://oberflaeche/pausemenue.gd")
## Erster Raum eines neuen Spiels (Hauptmenü: Neues Spiel, Fortsetzen, Laden)
const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"

## Oberkante, unter der Sprechblasen bleiben müssen (0 = frei); setzt die Reisetasche, solange sie offen ist
var blase_ab_y := 0.0
var testmodus := false
## Alle gesagten Sprechblasen-Schlüssel in Reihenfolge (für Tests und Telemetrie)
var protokoll: Array[String] = []
## Gesprächsverlauf für das Pausemenü (Prüffund 1441): je Sprechblase {k: Kürzel, z: Zeilen-ID},
## die neuesten VERLAUF_LAENGE; Regie (NAR) zählt nicht.
const VERLAUF_LAENGE := 40
var verlauf: Array[Dictionary] = []
## Zähler laufender Szenen, Gespräche und Überlagerungen (Speichern wartet darauf)
var in_szene := 0
## Gegenstand „Pixel-Feld“: Pixel als Gegenstand ganz links in Max' Inventarleiste
## (05-spielsysteme.md, UI), solange Max aktiv und Pixel wach ist
const PIXEL_FELD := "PixelFeld"
## Raum, aus dem die Figur gerade kommt (für den Ankunfts-Marker „Von<Raum>“)
var herkunft_raum := ""

## Vorgegebene Antworten für auswahl() (Tests): Index je Auswahl, der Reihe nach verbraucht
var vorgabe_auswahl: Array = []
## Tests: Minispiele warten auch im Testmodus auf echte Knöpfe (tests/minispiele.gd)
var minispiel_von_hand := false
## Offene Spielfläche eines Minispiels (oberflaeche/minispiel.gd), sonst null
var minispiel: CQMinispiel
## Vorgaben für das Packen der Reisetasche (Tests): Gegenstände, die der Reihe nach berührt werden
var vorgabe_tasche: Array = []

## Platz, den der Startraum gleich nach dem Betreten lädt (Hauptmenü: Fortsetzen, Laden); -1 = keiner
var start_platz := -1
## Zurück zum Hauptmenü angefragt (im Testmodus statt des Neustarts)
var hauptmenue_angefragt := false

var hud: CanvasLayer
var _pause: CanvasLayer
var _letzte_ersatz := {}
var _letzter_zuruf := ""
## Läuft gerade ein Zuruf (Pixel oder Max nach ZURUF_NACH s ohne Eingabe)? Solange zählt die Ruhe
## nicht weiter, damit sich keine Zurufe stapeln (Review 21.11., R5-W2-21).
var zuruf_laeuft := false
## Höchstzahl Sprechblasen für den nächsten sagen()-Aufruf (0 = alle), gesetzt von z_erste()
var _blasen_grenze := 0
var _blasen_ab := 0  # erste Sprechblase der nächsten Zeile (z_rest)
var _zuruf_zeile := ""
var _zuruf_abbruch := false
var _ruhe := 0.0
var _schritt_in := 0.0


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	TranslationServer.set_locale("de")
	hud = HUD.instantiate()
	add_child(hud)
	# Popochius Kamera bringt aus ihrer Szene Grenzen von 320×180 mit und stellt sie erst beim
	# ersten Raumwechsel auf die Spielauflösung. Das Spiel beginnt aber im Hauptmenü, der erste
	# Raum kommt ohne Raumwechsel: Ohne diese Zeile sitzt er um 160×90 Pixel verschoben.
	E.camera.restore_default_limits()
	# Genommene Gegenstände im Zustand merken (gespeichert), statt Popochius ever_collected (R5-P-01)
	I.item_added.connect(func(item, _figur): Zustand.gegenstand_genommen(String(item.script_name)))


func _input(event: InputEvent) -> void:
	if (
		event is InputEventMouseButton
		or event is InputEventKey
		or event is InputEventJoypadButton
		or (event is InputEventJoypadMotion and absf(event.axis_value) > 0.5)
	):
		_ruhe = 0.0
	# Esc überspringt sofort: die stehende Sprechblase schließen, statt auf den nächsten Klick zu
	# warten (R5-P-15). Popochiu setzt cutscene_skipped und blendet über; die Zeile hielt bisher an.
	if event.is_action_released("popochiu-skip") and in_szene > 0 and not testmodus:
		_zeile_abbrechen.call_deferred()


func _zeile_abbrechen() -> void:
	if E.cutscene_skipped and is_instance_valid(C.player):
		C.character_stopped_talking.emit(C.player)


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("cq_pause") and pause_moeglich():
		get_viewport().set_input_as_handled()
		pause_oeffnen()
	elif event.is_action_pressed("cq_figur_wechseln") and not get_tree().paused:
		get_viewport().set_input_as_handled()
		figur_wechseln()
	elif event.is_action_pressed("cq_notizbuch") and OS.is_debug_build():
		# Nur zum Testen: Im Spiel öffnet sich das Notizbuch aus dem Inventar.
		get_viewport().set_input_as_handled()
		notizbuch_oeffnen()


## Die aktive Figur verdeckt nichts: Klicks gehen durch sie durch. Nur mit gewähltem Gegenstand
## bleibt sie anklickbar (Gegenstand oder Pixel-Feld auf sich selbst, 05-spielsysteme.md).
## Popochiu regelt das beim Start und beim Figurenwechsel, aber nicht nach einem Raumwechsel.
func _eigene_figur_durchlassen() -> void:
	var p: PopochiuCharacter = C.player
	if not is_instance_valid(p):
		return
	var soll: bool = I.active != null and p.clickable and p.visible
	if p.input_pickable != soll:
		p.input_pickable = soll


func _process(delta: float) -> void:
	_eigene_figur_durchlassen()
	_schritte(delta)
	if (
		testmodus
		or not E.in_room
		or E.playing_queue
		or in_szene > 0
		or is_instance_valid(D.current_dialog)
		or zuruf_laeuft
	):
		_ruhe = 0.0
		return
	_ruhe += delta
	if _ruhe >= ZURUF_NACH:
		_ruhe = 0.0
		_zuruf()


## Schritte der aktiven Figur, solange sie läuft (CQKlangEinsatz.SCHRITT_MAX, SCHRITT_PIXEL).
func _schritte(delta: float) -> void:
	if (
		not is_instance_valid(C.player)
		or not C.player.is_inside_tree()
		or not C.player.is_moving
		or not is_instance_valid(R.current)
	):
		_schritt_in = 0.0
		return
	_schritt_in -= delta
	if _schritt_in > 0.0:
		return
	_schritt_in = (
		CQKlangEinsatz.SCHRITT_TAKT_PIXEL if ist_pixel() else CQKlangEinsatz.SCHRITT_TAKT_MAX
	)
	Klang.einsatz(
		CQKlangEinsatz.schritt(
			R.current.raum_id() if R.current.has_method("raum_id") else "", ist_pixel()
		)
	)


#region Pause und Hauptmenü ########################################################################
## Pausemenü nur im Raum und wenn nichts läuft: In Zwischensequenzen, Gesprächen und
## Überlagerungen bleibt Esc beim Überspringen und Schließen (05-spielsysteme.md, Bildschirme).
func pause_moeglich() -> bool:
	return not is_instance_valid(_pause) and not get_tree().paused and not Spielstand.beschaeftigt()


func pause_oeffnen() -> void:
	# Vorschaubild für „Speichern“ vor dem Menü aufnehmen, damit es das Spiel zeigt
	Spielstand.vorschau_merken()
	_pause = PAUSEMENUE.new()
	_pause.geschlossen.connect(pause_schliessen)
	add_child(_pause)
	get_tree().paused = true


func pause_schliessen() -> void:
	if is_instance_valid(_pause):
		_pause.queue_free()
	_pause = null
	Spielstand.vorschau = null  # sonst zeigten spätere Autospeicher weiter das Bild von der Pause
	get_tree().paused = false


func pause_offen() -> bool:
	return is_instance_valid(_pause)


## „Laden“ im Pausemenü: Menü zu, dann laden.
func pause_laden(slot: int) -> void:
	pause_schliessen()
	verlauf.clear()  # Gespräche des alten Stands gehören nicht in den Verlauf
	Spielstand.laden.call_deferred(slot)


## „Hauptmenü“ im Pausemenü. Ein frischer Start ist der einzige sichere Weg zu einem sauberen
## Zustand (Popochiu, Inventare, Schalter): Das Spiel startet neu und zeigt das Hauptmenü.
func zum_hauptmenue() -> void:
	pause_schliessen()
	hauptmenue_angefragt = true
	if testmodus:
		return
	Einstellungen.speichern()
	Telemetrie.sitzung_beenden("hauptmenue")
	# Im Browser gibt es keinen Neustart des Programms: Dort lädt die Seite neu, das ist derselbe
	# frische Start.
	if OS.has_feature("web"):
		JavaScriptBridge.eval("window.location.reload()")
		return
	OS.set_restart_on_exit(true, neustart_argumente())
	get_tree().quit()


## R5-P-07 (Sebastian, 03.12.2026: Möglichkeit b): `OS.get_cmdline_args()` enthält die Startoptionen der
## Engine nicht (Grafik- und Audiotreiber) und auch nicht die eigenen Argumente nach `--`. Ohne sie lief
## der Neustart mit anderen Treibern als der Start (etwa Vulkan statt opengl3). Darum hier mitgeben, was
## gerade wirklich läuft.
## Ohne `--display-driver`: DisplayServer.get_name() liefert „X11“ oder „Windows“, die Startoption kennt
## nur Kleinschreibung („x11“); Godot beendete sich beim Neustart sofort (Review 23.12., R6-FI-01). Den
## Bildschirmtreiber wählt Godot je System selbst.
static func neustart_argumente() -> PackedStringArray:
	var args := OS.get_cmdline_args()
	var treiber := {
		"--rendering-driver": RenderingServer.get_current_rendering_driver_name(),
		"--rendering-method": RenderingServer.get_current_rendering_method(),
		"--audio-driver": AudioServer.get_driver_name(),
	}
	for schalter: String in treiber:
		var wert: String = treiber[schalter]
		if wert.is_empty() or schalter in args:
			continue
		args.append(schalter)
		args.append(wert)
	var eigene := OS.get_cmdline_user_args()
	if not eigene.is_empty():
		args.append("--")
		args.append_array(eigene)
	return args


#endregion


#region Sprechen ###################################################################################
func figur(kuerzel: String) -> PopochiuCharacter:
	var sn: String = KUERZEL.get(kuerzel, Bauplan.figur_zu_kuerzel(kuerzel))
	return C.get_character(sn) if not sn.is_empty() else null


func kuerzel_von(c: PopochiuCharacter) -> String:
	for k in KUERZEL:
		if KUERZEL[k] == c.script_name:
			return k
	var k2 = Bauplan.figur(c.script_name).get("kuerzel")
	return k2 if k2 else "MAX"


func ist_pixel() -> bool:
	return is_instance_valid(C.player) and C.player.script_name == "Pixel"


## Sprechblasen einer Zeile: die ID selbst und Kaskaden-Folgeblasen _2, _3 …
func blasen(zeile: String) -> Array[String]:
	var out: Array[String] = [zeile]
	var i := 2
	while tr("%s_%d" % [zeile, i]) != "%s_%d" % [zeile, i]:
		out.append("%s_%d" % [zeile, i])
		i += 1
	return out


## Lässt die Figur mit dem Kürzel die Zeile sagen (Popochiu übersetzt die ID selbst).
## NAR-Zeilen sind Regie ohne Text: es gibt nur eine kurze Pause für die Animation.
## Mit der Zeile beginnen ihre Geräusche (Klang.zeilen_klang), ihr Wackeln (CQEffekte) und ihre
## Geste (CQGestenEinsatz.ZEILE: vor, mit oder statt der Redebewegung).
func sagen(kuerzel: String, zeile: String, freier_text := false) -> void:
	if tr(zeile) == zeile and not freier_text:
		push_error("Zeile %s fehlt in texte.csv" % zeile)
	G.show_hover_text("")  # Zeigertext („Benutze … mit …“) weg, sobald jemand spricht (R5-P-29)
	Klang.zeilen_klang(kuerzel, zeile)
	CQEffekte.zeilen_wackeln(zeile)
	CQEffekte.zeilen_bild(zeile)
	await CQGestenEinsatz.zeile(zeile)
	var ist_zuruf := zuruf_laeuft and zeile == _zuruf_zeile
	var liste := blasen(zeile)
	if _blasen_ab > 0:
		liste = liste.slice(_blasen_ab)
		_blasen_ab = 0
	if _blasen_grenze > 0:
		liste = liste.slice(0, _blasen_grenze)
		_blasen_grenze = 0
	for b in liste:
		if ist_zuruf and _zuruf_abbruch:
			break  # R5-P-08: Zuruf per Klick beendet, die zweite Hälfte entfällt
		if b != zeile:  # Geste zur Folgeblase („…_0160_2“), Prüfung der Animationen 26.12.
			await CQGestenEinsatz.zeile(b)
		protokoll.append(b)
		if kuerzel != "NAR":
			verlauf.append({k = kuerzel, z = b})
			if verlauf.size() > VERLAUF_LAENGE:
				verlauf.pop_front()
		zeile_gesagt.emit(b)
		_zeile_gesehen(b)
		if testmodus:
			continue
		if kuerzel == "NAR":
			await _erzaehlen(tr(b))
			continue
		spricht = kuerzel
		var c := figur(kuerzel)
		var quelle: PopochiuClickable = null
		if not is_instance_valid(c):
			quelle = _objekt_im_raum(OBJEKTSTIMMEN.get(kuerzel, ""))
			if not is_instance_valid(quelle):
				await G.show_system_text(b)
				continue
		var mit_blase := blase_zeigen(zeile, b)
		# Kamera zuerst zur Figur, dann der Ton (Animationsprüfung 10.12.2026: die Stimme begann
		# vor dem Schwenk, der Mund bewegte sich erst danach)
		var schwenk := (
			mit_blase and not is_instance_valid(quelle) and c.is_inside_tree() and c != C.player
		)
		if schwenk:
			await _sprecher_zeigen(c)
		elif mit_blase and not is_instance_valid(quelle) and c == C.player:
			await kamera_zurueck()
		Klang.zeile(kuerzel, b, tr(b))
		if not mit_blase:
			ohne_text.append(b)
			# Mund bewegt sich auch ohne Sprechblase (Review 21.11., R5-EXT-02)
			var redner: CQFigur = c if c is CQFigur and c.is_inside_tree() else null
			if redner:
				redner.mund_ohne_text()
			await Klang.stimme_abwarten()
			if is_instance_valid(redner):
				redner.mund_ohne_text_ende()
			continue
		if is_instance_valid(quelle):
			await _objekt_sagt(kuerzel, quelle, blasen_text(zeile, b))
			continue
		# Stimme aus einem Lautsprecher im Raum (M.U.T.T.I. und Pixel in den Testkammern)
		if not c.is_inside_tree() and kuerzel in LAUTSPRECHER_STIMMEN:
			for oid: String in LAUTSPRECHER_STIMMEN[kuerzel]:
				if not is_instance_valid(quelle):
					quelle = _objekt_im_raum(oid)
			if is_instance_valid(quelle):
				await _objekt_sagt(kuerzel, quelle, blasen_text(zeile, b), c)
				continue
		var gast := not c.is_inside_tree() and is_instance_valid(R.current)
		if gast:
			_stimme_aus_dem_off(c, true)
		elif c == C.player:
			await kamera_zurueck()
		elif not schwenk:
			await _sprecher_zeigen(c)
		await c.say(blasen_text(zeile, b))
		if gast:
			_stimme_aus_dem_off(c, false)
	spricht = ""
	if in_szene == 0:
		await kamera_zurueck()
	if testmodus:
		await get_tree().process_frame


## R5-W1-05: Spricht eine Figur außerhalb des Bildes (Grimmzahn bei x 960, Kamera bei 0), schwenkt
## die Kamera zu ihr und nach der Szene (oder wenn Max spricht) wieder zurück zu Max.
var _kamera_geliehen := false


func _sprecher_zeigen(c: Node2D) -> void:
	if (
		not is_instance_valid(E.camera)
		or not is_instance_valid(R.current)
		or not c.is_inside_tree()
		or not c.visible
	):
		return
	# Im Minispiel liegen die Blasen fest auf der Spielfläche (CQMinispiel.blase); ein Kameraschwenk
	# verschob sie über die Knöpfe (Prüffund 64, Hebel: Archimedes' Kommentar über „Abschießen“)
	if is_instance_valid(minispiel):
		return
	var breite := float(R.current.width)
	if breite <= 640.0:
		return
	await kamera_zu(c.global_position.x, 290.0)


## Steht die Figur gerade im Kamerabild? Wer dort verschwindet, braucht einen Abgang oder einen Zeitsprung.
func im_bild(figur: Node2D) -> bool:
	if not is_instance_valid(E.camera) or not figur.is_inside_tree():
		return false
	return absf(figur.global_position.x - E.camera.get_screen_center_position().x) < 350.0


## Abgang neben den letzten Sätzen einer Szene: Die Figur geht los, während die anderen noch reden. Vorher waren
## Waldemar, Toadi und die Schmiedeziege nach dem letzten Satz von einem Bild aufs nächste weg (30.12.2026).
## Danach abgaenge_zu_ende() rufen.
var _abgaenge := {}


func geht_ab(sn: String, ziele: Array, tempo: float) -> void:
	var f := C.get_character(sn) as CQFigur
	if CQFigur.gesten_aus() or f == null or not f.is_inside_tree():
		return
	_abgaenge[sn] = true
	f.set_meta("platz_vor_abgang", f.position)
	for ziel: Vector2 in ziele:
		if _abgaenge.has(sn):
			await f.laufen_zu(ziel, tempo)
	_abgaenge.erase(sn)


## Nimmt die Figuren aus dem Raum. Wer nach zwei Sekunden noch im Bild geht (schnell weitergeklickt), blendet aus.
func abgaenge_zu_ende(namen: Array) -> void:
	var zeit := 0.0
	var unterwegs := func(sn: String) -> bool: return _abgaenge.has(sn)
	while zeit < 2.0 and namen.any(unterwegs) and not E.cutscene_skipped:
		await get_tree().process_frame
		zeit += get_process_delta_time()
	for sn: String in namen:
		var f := C.get_character(sn) as CQFigur
		if _abgaenge.erase(sn) and f.is_inside_tree() and im_bild(f):
			await f.ausblenden_und_weg()
		figur_hier(sn, false)
		# Gemerkt bleibt ihr alter Platz, nicht das Ende des Wegs
		if is_instance_valid(f) and f.has_meta("platz_vor_abgang"):
			f.position = f.get_meta("platz_vor_abgang")
			f.remove_meta("platz_vor_abgang")
			f.reset_buffered_position()


## Zwischen zwei Teilen einer Szene vergeht Zeit: kurz ins Schwarze, dort umstellen, wieder auf. Vorher standen im
## Stadion, in der Werkstatt und am Grab mehrere Figuren von einem Bild aufs nächste da oder waren weg (30.12.2026).
func zeitsprung(umstellen: Callable) -> void:
	if CQFigur.gesten_aus():
		umstellen.call()
		return
	var sperren: bool = not E.playing_queue
	if sperren:
		G.block()
	var ebene := CanvasLayer.new()
	ebene.layer = 40
	var schwarz := ColorRect.new()
	schwarz.color = Color.BLACK
	schwarz.size = Vector2(640, 360)
	schwarz.modulate.a = 0.0
	ebene.add_child(schwarz)
	get_tree().root.add_child(ebene)
	var zu := schwarz.create_tween()
	zu.tween_property(schwarz, "modulate:a", 1.0, 0.35)
	await zu.finished
	umstellen.call()
	# So lange blendet der Raum sein Bild über (_hg_ueberblenden); das soll niemand halb sehen
	await get_tree().create_timer(0.65).timeout
	var auf := schwarz.create_tween()
	auf.tween_property(schwarz, "modulate:a", 0.0, 0.45)
	await auf.finished
	ebene.queue_free()
	if sperren:
		G.unblock()


## Schwenkt die Kamera zu Raum-x (Mitte), wenn x weiter als ab_abstand von der Bildmitte liegt; nach der
## Szene oder wenn der Spieler spricht, kehrt sie über kamera_zurueck() zu ihm zurück.
func kamera_zu(x: float, ab_abstand := 0.0) -> void:
	if not is_instance_valid(E.camera) or not is_instance_valid(R.current):
		return
	var breite := float(R.current.width)
	if breite <= 640.0:
		return
	if absf(x - E.camera.get_screen_center_position().x) < maxf(ab_abstand, 1.0):
		return
	C.camera_owner = null
	_kamera_geliehen = true
	var ziel := clampf(x, 320.0, breite - 320.0)
	if E.cutscene_skipped:
		E.camera.position.x = ziel
		return
	var t := create_tween()
	t.tween_property(E.camera, "position:x", ziel, 0.6).set_trans(Tween.TRANS_SINE).set_ease(
		Tween.EASE_IN_OUT
	)
	await t.finished


func kamera_zurueck() -> void:
	if not _kamera_geliehen:
		return
	_kamera_geliehen = false
	if is_instance_valid(C.player) and is_instance_valid(E.camera) and not E.cutscene_skipped:
		var t := create_tween()
		(
			t
			. tween_property(E.camera, "position", C.player.get_buffered_position(), 0.5)
			. set_trans(Tween.TRANS_SINE)
			. set_ease(Tween.EASE_IN_OUT)
		)
		await t.finished
	C.camera_owner = C.player


const ERZAEHL_OBEN := 52
## Oberkante der Erzählzeile; eine Bildszene setzt sie um, wenn sie oben spielt (CQW4Szenen)
var erzaehl_y := ERZAEHL_OBEN


## Regiezeilen (NAR) als kurze Erzählzeile oben im Bild, ohne Klick: Was passiert, erfährt der
## Spieler so auch dort, wo es noch keine Animation gibt (Review Fund 18; vorher eine Sekunde Pause
## ohne Text). Blendet nach der Lesezeit aus.
func _erzaehlen(text: String) -> void:
	await text_ueber_bild("[i]%s[/i]" % text, {"y": erzaehl_y})


## Text über allem, auch über den Abspann-Fotos (Ebene 60): Erzählzeilen, das Lied im Abspann und Zeilen, die über
## einem Bild gesprochen werden. opt: y (Oberkante, sonst 52), farbe, sekunden (feste Dauer, sonst nach Textlänge).
func text_ueber_bild(text: String, opt := {}) -> void:
	if E.cutscene_skipped:
		return
	var ebene := CanvasLayer.new()
	ebene.layer = 60
	var l := RichTextLabel.new()
	l.bbcode_enabled = true
	l.fit_content = true
	l.scroll_active = false
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	l.theme = load("res://game/gui/resources/gui_theme.tres")
	l.add_theme_font_size_override("normal_font_size", 14)
	l.add_theme_font_size_override("italics_font_size", 14)
	l.add_theme_color_override("default_color", opt.get("farbe", Color("ead4aa")))
	l.add_theme_color_override("font_outline_color", Color("181425"))
	l.add_theme_constant_override("outline_size", 3)
	l.text = "[center]%s[/center]" % text
	l.position = Vector2(90, opt.get("y", 52))
	l.size = Vector2(460, 20)
	ebene.add_child(l)
	# Solange die Zeile steht, gehören Klicks ihr und nicht dem Raum dahinter: Ein Klick schaltet weiter
	# (Review 23.12., R6-FI-05 und FI-25: der Klick traf vor dem Supermarkt die Tür ein zweites Mal).
	var weiter := [false]
	if not testmodus and not is_instance_valid(minispiel) and not zuruf_laeuft:
		var sperre := Control.new()
		sperre.set_anchors_preset(Control.PRESET_FULL_RECT)
		sperre.gui_input.connect(
			func(e: InputEvent) -> void:
				if e is InputEventMouseButton and e.pressed and l.modulate.a >= 1.0:
					weiter[0] = true
		)
		ebene.add_child(sperre)
	add_child(ebene)
	l.modulate.a = 0.0
	var t := create_tween()
	t.tween_property(l, "modulate:a", 1.0, 0.2)
	# bis 8 s, damit auch lange Erzählzeilen lesbar bleiben (Review 17.11., X-05; vorher höchstens 5 s)
	var rest: float = opt.get("sekunden", clampf(l.get_parsed_text().length() / 13.0, 1.6, 8.0))
	while rest > 0.0 and not weiter[0] and not E.cutscene_skipped:  # Esc bricht ab (R5-P-15)
		await get_tree().process_frame
		rest -= get_process_delta_time()
	if is_instance_valid(l):
		var t2 := create_tween()
		t2.tween_property(l, "modulate:a", 0.0, 0.2)
		await t2.finished
	ebene.queue_free()


## Sprechblasen, die bei „Untertitel aus“ ohne Text liefen (für Tests), neueste zuletzt
var ohne_text: Array[String] = []


## Erscheint der Text dieser Sprechblase? Bei „Untertitel aus“ bleibt er nur weg, wenn es zur
## Blase eine Aufnahme gibt; Zeilen ohne Stimme und gesungene Zeilen zeigen ihn immer
## (05-spielsysteme.md, Optionen: Untertitel).
func blase_zeigen(zeile: String, blase: String) -> bool:
	if Einstellungen.wert("untertitel") or CQKlangEinsatz.ist_lied(zeile):
		return true
	return not Klang.hat_stimme(blase)


## Was Popochiu als Sprechblase zeigt: der Schlüssel der Blase (Popochiu übersetzt ihn) oder,
## bei gesungenen Zeilen, der fertige Text kursiv mit einer Note davor.
func blasen_text(zeile: String, blase: String) -> String:
	return CQEffekte.lied_text(tr(blase)) if CQKlangEinsatz.ist_lied(zeile) else blase


## Sprechende Objekte ohne Figur (welt-1.yaml: Figuren mit groesse_px 0) → Objekt-ID im Raum.
## Die Sprechblase kommt vom Objekt (G16), nicht als Systemtext.
const OBJEKTSTIMMEN := {
	"BRU": "brunnen", "GRA": "grammophon", "TUE": "geheimtuer", "SPI": "spiegel"
}
## Figuren, die nicht im Raum stehen, aber durch einen Lautsprecher dort sprechen (Welt 3, Labor)
## (Pixel im Büroturm: über das Terminal, W3-B45)
const LAUTSPRECHER_STIMMEN := {"MUT": ["lautsprecher"], "PIX": ["lautsprecher", "terminal"]}
## Farbe der Objektstimmen (wie Figuren ohne eigene Schriftfarbe, 05-spielsysteme.md)
const OBJEKTSTIMME_FARBE := Color.WHITE
## Je Kürzel eine Stimme; sie bleibt bestehen, weil Popochius Verlauf (History) sie festhält.
var _objektstimmen := {}


func _exit_tree() -> void:
	for s in _objektstimmen.values():
		if is_instance_valid(s) and not s.is_inside_tree():
			s.free()


## Hotspot, Prop oder Ausgang im aktuellen Raum mit dieser Objekt-ID (sonst null).
func _objekt_im_raum(oid: String) -> PopochiuClickable:
	if oid.is_empty() or not is_instance_valid(R.current):
		return null
	for o in R.current.get_hotspots() + R.current.get_props():
		if o.has_method("objekt_id") and o.objekt_id() == oid:
			return o
	return null


## Eine Sprechblase über dem Objekt: eine unsichtbare, nicht klickbare Stimme (Popochius
## Vorlagen-Figur) steht für die Dauer der Blase an der Oberkante des Objekts und „spricht“
## über Popochius Signal (Farbe, Position und Verlauf wie bei Figuren).
func _objekt_sagt(
	kuerzel: String, quelle: PopochiuClickable, text: String, figur_selbst: PopochiuCharacter = null
) -> void:
	if E.cutscene_skipped:
		await get_tree().process_frame
		return
	var stimme: PopochiuCharacter = _objektstimmen.get(kuerzel)
	if not is_instance_valid(stimme):
		stimme = (
			load("res://addons/popochiu/engine/objects/character/popochiu_character.tscn")
			. instantiate()
		)
		stimme.script_name = "Objektstimme" + kuerzel.capitalize()
		stimme.description = quelle.description
		stimme.clickable = false
		stimme.modulate.a = 0.0
		stimme.text_color = OBJEKTSTIMME_FARBE
		stimme.dialog_pos = Vector2(0, -8)
		_objektstimmen[kuerzel] = stimme
	if is_instance_valid(figur_selbst):
		# Figur spricht durch den Lautsprecher: ihre Schriftfarbe und ihr Name
		stimme.text_color = figur_selbst.text_color
		stimme.description = figur_selbst.description
	var oben := 0.0
	for p in quelle.interaction_polygon:
		oben = minf(oben, p.y)
	R.current.add_child(stimme)
	stimme.global_position = quelle.global_position + Vector2(0, oben)
	C.character_spoke.emit(stimme, E.translate(text))
	await G.dialog_line_finished
	if stimme.get_parent():
		stimme.get_parent().remove_child(stimme)


## Eine Zeile aus dem Bauplan ({zeile, sprecher, folge?}) samt Folgezeilen („nach 0360“).
func sagen_eintrag(e: Dictionary) -> void:
	await sagen(e.sprecher, e.zeile)
	for f in e.get("folge", []):
		# Die Regeln können eine Folgezeile auslassen, wenn ihr Sprecher nicht da ist (R5-W2-52)
		if regel_wert("folge_ok", f) == false:
			continue
		await sagen(f.sprecher, f.zeile)


## Kurzform für Szenen: Spiel.z("OPA", "P0_DACH_OPA_0010")
func z(kuerzel: String, zeile: String) -> Callable:
	return func(): await sagen(kuerzel, zeile)


## Wie z(), aber nur die erste Sprechblase einer Kaskade (Prüffund 19: Pixel wacht vom Duft der
## Tasse auf, die Frage nach der Dose in 0340_2 passt dann nicht).
func z_erste(kuerzel: String, zeile: String) -> Callable:
	return func():
		_blasen_grenze = 1
		await sagen(kuerzel, zeile)


## Spricht eine Figur, die nicht im Raum steht (Opa „von oben“ im Wohnzimmer), wird sie
## unsichtbar oben in den Raum gestellt, damit die Sprechblase von dort kommt.
func _stimme_aus_dem_off(c: PopochiuCharacter, an: bool) -> void:
	if an:
		R.current.add_character(c)
		hinstellen(c, Vector2(E.width / 2.0, 140))
		c.modulate.a = 0.0
		c.clickable = false
	else:
		c.modulate.a = 1.0
		c.clickable = true
		R.current.remove_character(c)
		# Klick-Durchspieltest (AP-24): Sonst trägt die Figur den Platz der Stimme (Bildmitte, y 140)
		# in den nächsten Raum; Opa schwebte beim ersten Betreten des Dachbodens an der Wand.
		c.reset_buffered_position()
		# Im Treppenhaus hebt stufen_anwenden() das Bild der unsichtbaren Stimme auf eine Stufe; das
		# darf nicht in den nächsten Raum mitwandern (Opa stand sonst im Dachboden 100 px zu tief).
		var bild := c.get_node_or_null("Sprite2D") as Node2D
		if bild:
			bild.position = Vector2.ZERO
		c.animation_prefix = ""


## Zeile über einem Bild sprechen oder singen, das den Raum verdeckt (Abspann-Fotos): Text auf der Ebene der
## Erzählzeilen statt als Sprechblase, die hinter dem Bild läge (Review 23.12., R6-FI-06). Läuft von selbst weiter;
## ein Klick geht schneller. opt wie text_ueber_bild(), dazu takt (Sekunden je Zeichen, für Gesungenes).
func sagen_ueber_bild(kuerzel: String, zeile: String, opt := {}) -> void:
	Klang.zeilen_klang(kuerzel, zeile)
	for b in blasen(zeile):
		if E.cutscene_skipped and not testmodus:
			return
		protokoll.append(b)
		verlauf.append({k = kuerzel, z = b})
		if verlauf.size() > VERLAUF_LAENGE:
			verlauf.pop_front()
		zeile_gesagt.emit(b)
		_zeile_gesehen(b)
		if testmodus:
			continue
		Klang.zeile(kuerzel, b, tr(b))
		if not blase_zeigen(zeile, b):
			ohne_text.append(b)
			await Klang.stimme_abwarten()
			continue
		var o: Dictionary = opt.duplicate()
		var c := figur(kuerzel)
		if not o.has("farbe") and is_instance_valid(c):
			o.farbe = c.text_color
		var stimme := Klang.stimme_zu(b)
		if o.has("takt"):
			o.sekunden = tr(b).length() * float(o.takt)
		elif stimme != null:
			o.sekunden = stimme.get_length() + 0.3
		await text_ueber_bild(tr(blasen_text(zeile, b)), o)
		Klang.stimme_aus()


## Nur die Sprechblasen einer Kaskade ab der zweiten, wenn die erste schon mit z_erste() gefallen ist.
func z_rest(kuerzel: String, zeile: String) -> Callable:
	return func():
		_blasen_ab = 1
		await sagen(kuerzel, zeile)


## Eine Zwischensequenz: Liste von Callables (Spiel.z(...) oder eigene Funktionen).
## Mit Esc überspringbar (Popochiu E.cutscene), Speichern wartet bis zum Ende.
func szene(schritte: Array) -> void:
	in_szene += 1
	if in_szene == 1:
		_szene_erste_zeile = true
	G.show_hover_text("")  # R5-P-29
	if testmodus:
		for s in schritte:
			await s.call()
	else:
		await E.cutscene(schritte)
	in_szene -= 1
	if in_szene == 0:
		_ueberspringen_zeigen(false)
		_gesehen_speichern()
		await kamera_zurueck()
	gesten_loesen()


## Gesehene Szenen überspringen (R5-W3-25, Sebastian 3.12.): Welche Zeilen der Spieler schon gesehen
## hat, steht spielstandübergreifend in user://gesehen.json. Beginnt eine Szene mit einer gesehenen
## Zeile (älteren Stand geladen, zweiter Durchgang), erscheint unten rechts ein Knopf „»»“; er
## überspringt die Szene wie Esc. Ohne neuen Text. Im Testmodus aus.
const GESEHEN_DATEI := "user://gesehen.json"
var _gesehen := {}
var _gesehen_geladen := false
var _gesehen_geaendert := false
var _szene_erste_zeile := false
var _ueberspringen_knopf: Button


func _zeile_gesehen(zeile: String) -> void:
	if testmodus or in_szene == 0:
		return
	if not _gesehen_geladen:
		_gesehen_geladen = true
		var f := FileAccess.open(GESEHEN_DATEI, FileAccess.READ)
		if f:
			var d = JSON.parse_string(f.get_as_text())
			if d is Dictionary:
				_gesehen = d
	if _szene_erste_zeile:
		_szene_erste_zeile = false
		if _gesehen.has(zeile):
			_ueberspringen_zeigen(true)
	if not _gesehen.has(zeile):
		_gesehen[zeile] = 1
		_gesehen_geaendert = true


func _gesehen_speichern() -> void:
	if not _gesehen_geaendert:
		return
	_gesehen_geaendert = false
	var f := FileAccess.open(GESEHEN_DATEI, FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(_gesehen))


func _ueberspringen_zeigen(an: bool) -> void:
	if not an:
		if is_instance_valid(_ueberspringen_knopf):
			_ueberspringen_knopf.visible = false
		return
	if not is_instance_valid(_ueberspringen_knopf):
		_ueberspringen_knopf = Button.new()
		_ueberspringen_knopf.text = "»»"
		_ueberspringen_knopf.focus_mode = Control.FOCUS_NONE
		_ueberspringen_knopf.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
		_ueberspringen_knopf.set_anchors_and_offsets_preset(
			Control.PRESET_BOTTOM_RIGHT, Control.PRESET_MODE_MINSIZE, 6
		)
		_ueberspringen_knopf.grow_horizontal = Control.GROW_DIRECTION_BEGIN
		_ueberspringen_knopf.grow_vertical = Control.GROW_DIRECTION_BEGIN
		_ueberspringen_knopf.pressed.connect(szene_ueberspringen)
		var ebene := CanvasLayer.new()
		ebene.layer = 120
		add_child(ebene)
		ebene.add_child(_ueberspringen_knopf)
	_ueberspringen_knopf.visible = true


## Wie Esc: Popochiu bricht die Szene ab, die stehende Zeile schließt sich (R5-P-15).
func szene_ueberspringen() -> void:
	_ueberspringen_zeigen(false)
	for gedrueckt in [true, false]:
		var ev := InputEventAction.new()
		ev.action = "popochiu-skip"
		ev.pressed = gedrueckt
		Input.parse_input_event(ev)


## Gehaltene Gesten (Max sitzt auf dem Hebel, liegt nach dem Fall) enden spätestens mit der Szene.
func gesten_loesen() -> void:
	if not is_instance_valid(R.current):
		return
	for c in R.current.get_characters():
		if c is CQFigur and c.geste_gehalten and not c.geste_ueber_szene:
			c.geste_ende()


## Max zeigt auf das erste dieser Objekte, das im Raum zu sehen ist (Hinweise der Pfote).
func max_zeigt_auf(objekt_ids: Array) -> void:
	var m := (
		C.get_character("Max")
		if is_instance_valid(R.current) and R.current.has_character("Max")
		else null
	)
	if not m is CQFigur or CQFigur.gesten_aus() or m.is_moving or m.geste_laeuft:
		return
	for oid in objekt_ids:
		var o := _objekt_im_raum(str(oid))
		if is_instance_valid(o) and o.visible:
			m.schauen_zu(o.global_position.x)
			m.geste("zeigen", false)
			return


## Sekunden ohne Eingabe (für Max' Warte-Gesten, CQGestenEinsatz.WARTEN „spieler_ruhe“).
func ruhe_zeit() -> float:
	return _ruhe


## Geste der aktiven Figur, wenn Max spielt (aufheben, benutzen …). Hat die Zeile, die gleich
## kommt, schon eine eigene Geste in CQGestenEinsatz.ZEILE, bleibt es bei der.
func max_geste(anim: String, warten := true, zeile := "") -> void:
	if (
		ist_pixel()
		or not C.player is CQFigur
		or (not zeile.is_empty() and CQGestenEinsatz.hat_zeile(zeile))
	):
		return
	if warten:
		await C.player.geste(anim)
	else:
		C.player.geste(anim, false)


## Zufällige Ersatzzeile der aktiven Figur, nie zweimal hintereinander dieselbe.
## Max zuckt bei jeder zweiten „geht nicht“-Zeile mit den Schultern und kratzt sich bei jeder
## vierten Ersatzzeile zum Ansehen (ansehen = true) am Kopf (Entscheidung 2, abwechselnd statt zufällig).
var _ersatz_gesten := {"benutzen": 0, "ansehen": 0}


func ersatz(kuerzel := "", ansehen := false) -> void:
	if kuerzel.is_empty():
		kuerzel = kuerzel_von(C.player) if is_instance_valid(C.player) else "MAX"
	var pool: Array = Bauplan.ersatz.get(kuerzel, [])
	if pool.is_empty():
		return
	var wahl: String = pool.pick_random()
	while pool.size() > 1 and wahl == _letzte_ersatz.get(kuerzel, ""):
		wahl = pool.pick_random()
	_letzte_ersatz[kuerzel] = wahl
	ersatz_gesagt.emit(kuerzel, wahl)
	if kuerzel == "MAX":
		var art := "ansehen" if ansehen else "benutzen"
		_ersatz_gesten[art] += 1
		var c := figur("MAX")
		if c is CQFigur and c.is_inside_tree():
			if ansehen and _ersatz_gesten[art] % 4 == 0:
				c.geste("kopf_kratzen", false)
			elif not ansehen and _ersatz_gesten[art] % 2 == 0:
				c.geste("schulterzucken", false)
	await sagen(kuerzel, wahl)


#endregion

#region Regeln der Abschnitte #######################################################################
## Regeln eines Abschnitts, die über einzelne Objekte hinausgehen (skripte/welt_2.gd …): ein
## Objekt je Abschnitt, geladen beim ersten Gebrauch. Die Basisklassen der Objekte melden ihre
## Ereignisse an ereignis(art, obj, item) -> bool (true = erledigt, sonst Standardverhalten aus
## dem Bauplan); Werte ohne Warten (Zustand eines Gegenstands, Bedingungen in Worten) liefert
## wert(art, obj) (null = Standard). Welt 1 regelt ihre Rätsel in den Objektskripten.
var _regeln := {}


func regeln() -> Object:
	var ab: String = Zustand.abschnitt
	if not _regeln.has(ab):
		var pfad := "res://skripte/%s.gd" % ab.replace("-", "_")
		_regeln[ab] = load(pfad).new() if ResourceLoader.exists(pfad) else null
	return _regeln[ab]


## Ereignis an die Regeln des Abschnitts melden. Arten: benutzen, ansehen, gegenstand, pixel
## (Hotspots, Props, Figuren), ausgang (true sperrt), kombinieren, benutzen_inventar,
## ansehen_inventar (Gegenstände), raum_betreten, nach_uebergang, nach_laden (Räume),
## nach_option (Gespräche: obj ist der Dialog, item die Options-ID).
func regel(art: String, obj: Variant = null, item: Variant = null) -> bool:
	Klang.einsatz(CQKlangEinsatz.fuer_ereignis(art, klang_id(obj), klang_id(item)))
	var r := regeln()
	if r == null or not r.has_method("ereignis"):
		return false
	if art in ["ansehen", "ansehen_inventar"]:  # reine Beschreibungen halten weder Pause noch Speichern auf
		return bool(await r.ereignis(art, obj, item))
	var nr := ablauf_beginnt()
	var erledigt := bool(await r.ereignis(art, obj, item))
	ablauf_endet(nr)
	return erledigt


## Laufende Abläufe (Regeln, Ankunftsszenen, offene Auswahl) je Nummer mit dem Raum, in dem sie begannen.
## Zwischen zwei Szenen eines Ablaufs zählt in_szene null; ohne diese Liste ließ sich genau dort speichern
## und laden, und der alte Ablauf lief im geladenen Stand weiter (Review 23.12., R6-FI-02 bis 04, W4-103).
## Ein Ablauf aus einem verlassenen Raum zählt nicht mehr, damit nichts das Speichern für immer sperrt.
var _ablaeufe := {}
var _ablauf_nr := 0


func ablauf_beginnt() -> int:
	_ablauf_nr += 1
	_ablaeufe[_ablauf_nr] = R.current.get_instance_id() if is_instance_valid(R.current) else 0
	return _ablauf_nr


func ablauf_endet(nr: int) -> void:
	_ablaeufe.erase(nr)


func ablauf_offen() -> bool:
	if _ablaeufe.is_empty() or not is_instance_valid(R.current):
		return false
	return R.current.get_instance_id() in _ablaeufe.values()


## Kennung eines Objekts oder Gegenstands für die Geräusch-Tabellen (CQKlangEinsatz): die ID aus
## dem Bauplan.
func klang_id(o: Variant) -> String:
	if o is String:
		return o
	if o is PopochiuInventoryItem:
		return str(Bauplan.gegenstand(o.script_name).get("id", o.script_name.to_snake_case()))
	if o is Object and o.has_method("objekt_id"):
		return str(o.objekt_id())
	return ""


## Wert aus den Regeln des Abschnitts ohne Warten; null, wenn die Regeln nichts dazu sagen.
func regel_wert(art: String, obj: Variant = null, item: Variant = null) -> Variant:
	var r := regeln()
	if r == null or not r.has_method("wert"):
		return null
	return r.wert(art, obj, item)


#endregion


#region Standardverhalten ##########################################################################
## Bedingungen aus dem Bauplan: [{art: "nach"/"vor", raetsel: "P1"}], [{art: "hat"/"hat_nicht",
## gegenstand: "goldmuenze"}] (Max' Inventar). „nach_zeile“ prüft das Gespräch selbst (CQDialog).
func bedingung_ok(bedingungen: Array) -> bool:
	for b in bedingungen:
		match b.art:
			"nach", "vor":
				var g: bool = Zustand.geloest(b.raetsel)
				if (b.art == "nach" and not g) or (b.art == "vor" and g):
					return false
			"hat", "hat_nicht":
				var sn := Bauplan.gegenstand_script_name(b.gegenstand)
				var da := is_instance_valid(C.Max) and I.is_item_in_inventory(sn, C.Max)
				if da != (b.art == "hat"):
					return false
	return true


## Ob ein Eintrag gerade gilt: Bedingungen, Bedingung in Worten („nach dem Finaltag“), Raum (bei
## Figuren in mehreren Räumen), Zustand des Gegenstands und aktive Figur („, Pixel“-Zeilen nur,
## wenn Pixel spielt).
func eintrag_passt(e: Dictionary, zustand := "") -> bool:
	if not bedingung_ok(e.get("bedingung", [])):
		return false
	if not zusatz_ok(e.get("bedingung_text", "")):
		return false
	if (
		e.has("raum")
		and is_instance_valid(R.current)
		and e.raum != Bauplan.raum(R.current.script_name).get("id", "")
	):
		return false
	if e.has("zustand") and e.zustand != zustand:
		return false
	return true


## Zusatz in Worten an einer Ansehen-, Benutzen- oder Gegenstand-Zeile („vor dem Finaltag“,
## „nach dem Tausch, Jingle“). Jeder Teil, den das Spiel oder die Regeln des Abschnitts kennen,
## muss gelten. Unbekannte Teile sind Anmerkungen für die Regie und zählen nicht. Dass dabei
## keine Zeile verdrängt wird, prüft tools/godot_raeume.py (verdraengte).
func zusatz_ok(text: String) -> bool:
	if text.is_empty():
		return true
	var ganz = _bedingung_text_wert(text)
	if ganz != null:
		return bool(ganz)
	for teil in text.split(", "):
		var w = _bedingung_text_wert(teil)
		if w != null and not bool(w):
			return false
	return true


## Wählt aus den Ansehen-Zeilen eines Objekts: erfüllte Bedingung, beim n-ten Ansehen die
## Zeile mit dem größten „mal“ ≤ n. Spielt Pixel, zählen seine eigenen Zeilen („, Pixel“,
## „Pixel schnuppert“), sonst die von Max. Leeres Dictionary, wenn keine passt.
func ansehen_waehlen(eintraege: Array, mal: int, zustand := "") -> Dictionary:
	var pixel := ist_pixel()
	if (
		pixel
		and not eintraege.any(func(e): return e.get("figur") == "PIX" and eintrag_passt(e, zustand))
	):
		pixel = false  # keine eigene Zeile für Pixel: Max kommentiert
	var beste := {}
	for e in eintraege:
		if not eintrag_passt(e, zustand) or (e.get("figur") == "PIX") != pixel:
			continue
		var m := int(e.get("mal", 1))
		if m <= mal and (beste.is_empty() or m >= int(beste.get("mal", 1))):
			beste = e
	return beste


## Ansehen (Rechtsklick) nach der Wiederholungsregel (05, „Wiederholung und Erschöpfung“):
## 1. Mal die eigene Zeile, 2. Mal die „zweites Mal“-Zeile, 3. und 4. Mal die „drittes Mal“- und
## „viertes Mal“-Zeile, wenn das Skript eine hat; sonst eine Zeile aus dem Wiederholungs-Pool (SYS_WDH_*) des Sprechers
## der ersten Zeile, nie zweimal dieselbe hintereinander. Fehlt die „zweites Mal“-Zeile, kommt schon beim 2. Mal der Pool; fehlt der
## Pool (noch nicht geschrieben), wiederholen sich die eigenen Zeilen. Gezählt wird je Objekt,
## Zustand, erster Zeile und Figur im Zustand (gespeichert). Ohne eigene Zeile: Ersatzzeile.
## Liefert die gesagte Zeilen-ID ("" bei Ersatzzeile).
func ansehen(eintraege: Array, schluessel: String, zustand := "") -> String:
	if ist_pixel() and regel_wert("pixel_ansehen") == true:
		eintraege = _nur_pixel(eintraege, zustand)
	var erste := ansehen_waehlen(eintraege, 1, zustand)
	if erste.is_empty():
		await ersatz("", true)
		return ""
	# Die erste Zeile gehört zum Schlüssel: Wechselt sie mit dem Spielstand („nach P1“), zählt
	# das als neues Ansehen.
	var n := Zustand.ansehen_zaehlen(
		"%s|%s|%s|%s" % [schluessel, zustand, erste.zeile, kuerzel_von(C.player)]
	)
	var zweite := ansehen_waehlen(eintraege, 2, zustand)
	var hat_zweite: bool = not zweite.is_empty() and zweite.zeile != erste.zeile
	if n == 1:
		await sagen_eintrag(erste)
		return erste.zeile
	if n == 2 and hat_zweite:
		await sagen_eintrag(zweite)
		return zweite.zeile
	var nte := ansehen_waehlen(eintraege, n, zustand)
	if n >= 3 and int(nte.get("mal", 1)) == n:
		await sagen_eintrag(nte)
		return nte.zeile
	var kz: String = erste.sprecher if erste.sprecher in ["MAX", "PIX"] else kuerzel_von(C.player)
	var wahl := pool_zeile(Bauplan.wiederholung.get(kz, []), "WDH_" + kz)
	if wahl.is_empty():
		var e: Dictionary = zweite if hat_zweite and n % 2 == 0 else erste
		await sagen_eintrag(e)
		return e.zeile
	await sagen(kz, wahl)
	return wahl


## Nur Pixels eigene Zeilen, der Reihe nach neu gezählt. Welt 4: Max antwortet dort nicht für Pixel
## (Review 23.12., R6-W4-123); ohne eigene Zeile kommt Pixels Ersatzzeile.
func _nur_pixel(eintraege: Array, zustand: String) -> Array:
	var out := []
	for e in eintraege:
		if e.get("sprecher") == "PIX" and eintrag_passt(e, zustand):
			out.append(e.merged({figur = "PIX", mal = out.size() + 1}, true))
	return out


## Benutzen (Linksklick) aus dem Bauplan: die erste passende Zeile. Gibt es „zweites Mal“-Zeilen
## (mal 2, 3 …), kommen sie beim 2., 3. … Klick der Reihe nach; danach eine davon zufällig, nie
## zweimal dieselbe hintereinander. Gezählt wird je Objekt und erster Zeile (gespeichert).
## Liefert false, wenn keine Zeile passt (dann Ersatzzeile beim Aufrufer).
func benutzen(eintraege: Array, schluessel: String) -> bool:
	var passend := eintraege.filter(func(e): return eintrag_passt(e))
	if passend.is_empty():
		return false
	var kette := []
	for m in range(1, 10):
		var e_m: Array = passend.filter(func(e): return int(e.get("mal", 1)) == m)
		if e_m.is_empty():
			break
		kette.append(e_m[0])
	if kette.size() < 2:
		await sagen_eintrag(passend[0])
		return true
	var n := Zustand.ansehen_zaehlen("benutzen|%s|%s" % [schluessel, kette[0].zeile])
	var e: Dictionary
	if n <= kette.size():
		e = kette[n - 1]
	else:
		var merk := "BEN_" + schluessel
		var auswahl := kette.filter(func(k): return k.zeile != _letzte_ersatz.get(merk, ""))
		e = auswahl.pick_random()
	_letzte_ersatz["BEN_" + schluessel] = e.zeile
	await sagen_eintrag(e)
	return true


## Zufällige Zeile aus einem Pool, nie zweimal dieselbe hintereinander (je Merkname).
func pool_zeile(pool: Array, merk: String) -> String:
	if pool.is_empty():
		return ""
	var wahl: String = pool.pick_random()
	while pool.size() > 1 and wahl == _letzte_ersatz.get(merk, ""):
		wahl = pool.pick_random()
	_letzte_ersatz[merk] = wahl
	return wahl


## Erste passende Zeile für einen Gegenstand auf einem Objekt („Eimer auf Fondue-Topf“).
## Die spätere gewinnt, damit „nach R1“-Varianten die allgemeine Zeile ablösen.
func gegenstand_zeile(eintraege: Array, gegenstand_id: String) -> Dictionary:
	var beste := {}
	for e in eintraege:
		if e.get("gegenstand") == gegenstand_id and eintrag_passt(e):
			beste = e
	return beste


## Mauszeiger über mehreren Objekten: Popochiu entscheidet nach der Reihenfolge im Elternknoten, und
## die sagt zwischen Figuren, Props und Hotspots nichts (Review 17.11., X-01: Humbert war nur an
## 9 % seiner Fläche anklickbar, der Traubensaft gar nicht, die Fischsuppe nur von rechts kommend).
## Regel: Der Stapel unter dem Zeiger wird bei jedem Eintritt neu sortiert, oben liegt das Objekt
## mit dem kleinsten Wert aus Klickfläche geteilt durch Rang (Figur 2,5, Prop 1,5, Hotspot 1,
## Spielfigur 0,5). Kleine Dinge gewinnen also gegen große Flächen, bei ähnlicher Größe gewinnt die
## Figur vor dem Prop vor dem Hotspot, unabhängig davon, aus welcher Richtung die Maus kommt.
## Gibt immer true zurück (die Regel entscheidet).
func zeiger_betritt(obj: PopochiuClickable) -> bool:
	var q: Array = E._hovered_queue
	var vorher: PopochiuClickable = E.hovered
	for i in range(q.size() - 1, -1, -1):
		if not is_instance_valid(q[i]):
			q.remove_at(i)
	if not q.has(obj):
		q.append(obj)
	q.sort_custom(func(a, b) -> bool: return _zeiger_wert(a) > _zeiger_wert(b))
	if E.hovered == obj and vorher != obj:
		G.mouse_entered_clickable.emit(obj)
	return true


## Kleiner Wert liegt oben (siehe zeiger_betritt).
func _zeiger_wert(obj: PopochiuClickable) -> float:
	var rang := 1.0
	if obj is PopochiuCharacter:
		rang = 0.5 if obj == C.player else 2.5
	elif obj is PopochiuProp:
		rang = 1.5
	return _zeiger_flaeche(obj) / rang


## Fläche der Klickfläche in Bildpunkten des Raums (Umriss des Klickpolygons, mit Skalierung).
func _zeiger_flaeche(obj: PopochiuClickable) -> float:
	var pn := obj.get_node_or_null("InteractionPolygon") as CollisionPolygon2D
	if pn == null or pn.polygon.is_empty():
		return 1.0e9
	var r := Rect2(pn.global_transform * pn.polygon[0], Vector2.ZERO)
	for p in pn.polygon:
		r = r.expand(pn.global_transform * p)
	return maxf(r.get_area(), 1.0)


## Wohin der Spieler gerade über hingehen() läuft (Troll-Brücke: keine Sperr-Zeile, wenn Max nur
## zu Waldemar geht, GD-W1-13); null sonst.
var hingehen_ziel: Node = null


func hingehen(ziel: PopochiuClickable) -> void:
	if testmodus or not is_instance_valid(C.player) or not C.player.is_inside_tree():
		return
	var punkt := hinpunkt(ziel, C.player.global_position)
	if R.current.get_navigation_path(C.player.global_position, punkt).is_empty():
		# Ohne Weg bliebe walk_to() hängen (Popochiu 2.2.1 wartet dann ewig): nicht laufen.
		push_warning("Kein Weg von %s nach %s (%s)" % [C.player.global_position, punkt, ziel.name])
		return
	hingehen_ziel = ziel
	await C.player.walk_to(punkt)
	if hingehen_ziel == ziel:
		hingehen_ziel = null
	if (
		ziel is PopochiuCharacter
		and is_instance_valid(C.player)
		and C.player.has_method("schauen_zu")
	):
		C.player.schauen_zu(ziel.global_position.x)
	elif is_instance_valid(C.player) and C.player.has_method("schauen_zu"):
		C.player.schauen_zu(blick_ziel_x(ziel))


## Gehe-Punkte mit Blickrichtung (5.12.): Am Ziel schaut der Spieler zum Gegenstand, nicht in die
## Laufrichtung. Layout „blick: links|rechts“ am Hotspot oder Prop legt die Richtung fest (etwa wenn der
## Gehe-Punkt unter dem Gegenstand liegt); sonst zur Mitte seiner Klickfläche, wenn sie mehr als 16 px
## seitlich liegt. Ausgänge behalten die Laufrichtung.
func blick_ziel_x(ziel: PopochiuClickable) -> float:
	var x := C.player.global_position.x
	if ziel is CQAusgang or not ziel.has_method("bauplan"):
		return x
	var b: Dictionary = ziel.bauplan()
	match String(b.get("blick", "")):
		"links":
			return x - 10.0
		"rechts":
			return x + 10.0
	var r: Array = b.get("rect", [])
	if r.size() == 4:
		var mitte := float(r[0]) + float(r[2]) / 2.0
		if absf(mitte - x) > 16.0:
			return mitte
	return x


## Abstand beim Reden in Punkten des Figurenblatts, wo Stab, Horn oder ausgestreckter Arm weiter reichen als
## üblich (sonst stieß die Stange des Fährmanns in Max; 30.12.2026, tools/nacharbeit/pruefung_3012.py)
const REDE_ABSTAND := {
	"Empfangsdame": 112.0,
	"Faehrmann": 108.0,
	"Hausmeister": 116.0,
	"Moderwort": 104.0,
	"Nashorn": 150.0,
	"OrakelOma": 104.0,
	"SitcomSohn": 102.0,
	"SitcomVater": 106.0,
	"Stabmacher": 98.0,
	"SuperSiegfried": 104.0,
	"Zappmann": 104.0,
}
const REDE_ABSTAND_SONST := 90.0


## Punkt, an den sich der Spieler von „von“ aus zu „ziel“ stellt (auch für den Test figuren_abstand).
## Zu einer Figur geht man nicht hinein, sondern stellt sich seitlich vor sie, auf die Seite, von der
## man kommt (Review Fund 24: Max verdeckte Alwin, Gollo und den Kessel). AP-05 (M-06): Abstand aus
## den Breiten beider Figuren; geht es auf der eigenen Seite nicht (R5-P-28: links von Pixel endet
## der Boden), dann auf der anderen. Plätze in einer dritten Figur fallen weg.
func hinpunkt(ziel: PopochiuClickable, von: Vector2) -> Vector2:
	# Fester Gesprächsplatz aus dem Layout (AP-05: Bernd in Kammer 3, Sphinx)
	if ziel is PopochiuCharacter and ziel != C.player and R.current.has_method("gespraechsplatz"):
		var platz: Vector2 = R.current.gespraechsplatz(ziel)
		if platz != Vector2.INF:
			return platz
	var punkt := ziel.to_global(ziel.walk_to_point)
	if not (ziel is PopochiuCharacter and ziel != C.player and ziel.walk_to_point.length() < 30.0):
		return punkt
	var seite := -1.0 if von.x < ziel.global_position.x else 1.0
	# Schaut die Figur laut Raumplan fest in eine Richtung, stellt er sich dorthin: Sonst redet sie mit dem
	# Rücken zu ihm (30.12.2026, Agora)
	if ziel is CQFigur and not ziel.blick_fest.is_empty():
		seite = -1.0 if ziel.blick_fest == "links" else 1.0
	var s := absf(ziel.scale.x) if ziel.scale.x != 0.0 else 1.0
	var noetig := (_figur_breite(ziel) + _figur_breite(C.player)) / 2.0 + 8.0
	var notfall := Vector2.INF
	for sx in [seite, -seite]:
		var weit: float = REDE_ABSTAND.get(ziel.script_name, REDE_ABSTAND_SONST) * s
		for abstand in [maxf(weit, noetig), maxf(70.0 * s, noetig * 0.85), 50.0 * s]:
			var p: Vector2 = ziel.global_position + Vector2(sx * abstand, 0)
			var weg: PackedVector2Array = R.current.get_navigation_path(von, p)
			if weg.is_empty() or weg[-1].distance_to(p) >= 4.0:
				continue
			if figur_im_weg(p, [ziel, C.player] + mitlaeufer()) == null:
				return p
			if notfall == Vector2.INF:
				notfall = p
	if notfall != Vector2.INF:
		return notfall
	# Kein Platz neben der Figur (sie sitzt hinter einem Tresen, auf dem Sofa, auf einem Podest):
	# walk_to läuft dann bis zum nächsten Punkt des Laufbereichs, und genau der zählt.
	var weg: PackedVector2Array = R.current.get_navigation_path(von, punkt)
	if weg.is_empty():
		return punkt
	# Steht dort schon jemand (R5-AN-70: vor Herrn Vier sitzt der weinende Mann), seitlich ausweichen.
	var ende: Vector2 = weg[-1]
	var ausser := [ziel, C.player] + mitlaeufer()
	if figur_im_weg(ende, ausser) == null:
		return ende
	for dx in [-30.0, 30.0, -45.0, 45.0, -60.0, 60.0, -80.0, 80.0]:
		var q := ende + Vector2(dx, 0)
		var w2: PackedVector2Array = R.current.get_navigation_path(von, q)
		if not w2.is_empty() and w2[-1].distance_to(q) < 4.0 and figur_im_weg(q, ausser) == null:
			return q
	return ende


## Figuren, die mitlaufen und darum kein festes Hindernis sind: der Partner (Max oder Pixel) und
## Tiere (Sobek, Ziegen, Kater).
func mitlaeufer() -> Array:
	if not is_instance_valid(R.current):
		return []
	return R.current.get_characters().filter(
		func(c):
			return (
				c.script_name in ["Max", "Pixel"]
				or (c.has_method("bauplan") and c.bauplan().get("tier", false))
			)
	)


## Steht an „p“ schon eine Figur (außer den genannten)? Gilt als belegt, wenn die Füße weniger als
## 60 Prozent der gemeinsamen halben Breite und weniger als 16 Pixel in der Tiefe auseinander sind.
func figur_im_weg(p: Vector2, ausser: Array) -> PopochiuCharacter:
	if not is_instance_valid(R.current):
		return null
	var breite := _figur_breite(C.player) if is_instance_valid(C.player) else 50.0
	for c in R.current.get_characters():
		if c in ausser or not c.visible:
			continue
		var d: Vector2 = c.global_position - p
		if absf(d.y) < 16.0 and absf(d.x) < (breite + _figur_breite(c)) * 0.3:
			return c
	return null


## Stünde „wer“ an „p“ sichtbar vor oder hinter einer anderen Figur (außer der gesteuerten)? Strenger als
## figur_im_weg(): Schon ein Viertel Überdeckung zählt, damit Pixel niemandem auf den Füßen sitzt.
func verdeckt_figur(p: Vector2, wer: PopochiuCharacter) -> bool:
	if not is_instance_valid(R.current):
		return false
	for c in R.current.get_characters():
		if c == wer or c == C.player or not c.visible:
			continue
		var d: Vector2 = c.global_position - p
		if absf(d.y) < 24.0 and absf(d.x) < (_figur_breite(wer) + _figur_breite(c)) * 0.42:
			return true
	return false


## Breite der Klickfläche einer Figur im Raum (mit Skalierung); ohne Klickfläche 50 Pixel.
func _figur_breite(c: PopochiuCharacter) -> float:
	var pn := c.get_node_or_null("InteractionPolygon") as CollisionPolygon2D
	if pn == null or pn.polygon.is_empty():
		return 50.0
	var x0 := INF
	var x1 := -INF
	for p in pn.polygon:
		var g: Vector2 = pn.global_transform * p
		x0 = minf(x0, g.x)
		x1 = maxf(x1, g.x)
	return clampf(x1 - x0, 20.0, 160.0)


## Nehmen eines Props (Bauplan: „nehmen“, „gegenstand“). Ohne Gegenstand bleibt es bei der
## Zeile (Zahnstocher: „Er wählt mich nicht“). Pixel nimmt in der Graubox nichts (WECH 0070).
func nehmen(prop: PopochiuProp, daten: Dictionary) -> void:
	if ist_pixel():
		if not await regel("pixel_nehmen", prop):
			await wechsel_regel("pixel_nehmen")
		return
	await hingehen(prop)
	if not kann_aufnehmen(C.player):
		await ersatz()
		return
	if daten.get("gegenstand"):
		await _aufheben_geste(prop, daten)
	if daten.get("nehmen"):
		await sagen_eintrag(daten.nehmen)
	if not daten.get("gegenstand"):
		return
	prop.hide()
	await geben(Bauplan.gegenstand_script_name(daten.gegenstand))
	Hinweise.objekt_beruehrt(daten.gegenstand)


## Max greift nach dem Prop (Entscheidung 2): vom Boden mit „aufheben“, aus Brusthöhe (Tresen,
## Regal, Werkbank) mit „benutzen“. Der Bauplan kennt keine Höhe; maßgeblich ist, wie hoch die
## Unterkante des Props über Max' Füßen liegt. Das Prop verschwindet, wenn die Hand es erreicht.
const AUFHEBEN_BIS := 45.0


func _aufheben_geste(prop: PopochiuProp, daten: Dictionary) -> void:
	var m = C.player
	if not m is CQFigur or CQFigur.gesten_aus() or ist_pixel():
		return
	var zeile: String = daten.nehmen.get("zeile", "") if daten.get("nehmen") else ""
	# Bringt die Zeile selbst eine Greif-Geste mit, verschwindet das Prop, wenn die Hand dort ist, nicht
	# erst nach dem Text (R5-AN-54, die Dose lag sonst 8 s weiter im Karton). Eine reine Redegeste
	# (talk_hand) ersetzt das Greifen nicht.
	var e: Array = CQGestenEinsatz.zeilen_eintrag(zeile) if not zeile.is_empty() else []
	if e.size() >= 2 and String(e[1]) in ["aufheben", "benutzen"]:
		if m.hat_animation(String(e[1])):
			var halb: float = (
				(
					(m.get_node("AnimationPlayer") as AnimationPlayer)
					. get_animation(String(e[1]))
					. length
				)
				* 0.5
			)
			get_tree().create_timer(halb + 0.05).timeout.connect(
				func():
					if is_instance_valid(prop):
						prop.hide()
			)
		return
	if e.size() >= 2 and not String(e[1]).begins_with("talk") and String(e[0]) == "MAX":
		return  # eine andere eigene Geste der Zeile (zeigen, hochhalten): nicht doppelt
	var r: Array = prop.bauplan().get("rect", []) if prop.has_method("bauplan") else []
	# Das Prop liegt mit seiner Mitte auf position (Größe aus dem Bauplan)
	var unten := prop.global_position.y + (float(r[3]) / 2.0 if r.size() == 4 else 0.0)
	var boden: bool = unten >= m.global_position.y - AUFHEBEN_BIS * absf(m.scale.y)
	var anim := "aufheben" if boden else "benutzen"
	if not m.hat_animation(anim):
		return
	m.schauen_zu(prop.global_position.x)
	var dauer: float = (m.get_node("AnimationPlayer") as AnimationPlayer).get_animation(anim).length
	m.geste(anim, false)
	await get_tree().create_timer(dauer * 0.5).timeout
	if m.geste_laeuft:
		prop.hide()
	while is_instance_valid(m) and m.geste_laeuft:
		await get_tree().process_frame


## Gegenstand in Max' Inventar legen (auch wenn gerade Pixel spielt).
func geben(sn: String) -> void:
	if not I.is_item_in_inventory(sn, C.Max):
		if not I.is_restoring:
			Klang.geraeusch("ins_inventar")
		var leise := _leise_an()
		await I.add_item(I.get_item_instance(sn), 1, C.Max)
		I.is_restoring = leise


## Zwei Gegenstände auf einmal: Die Leiste geht einmal auf und zeigt beide. Vorher ging sie zweimal nacheinander auf,
## und alle standen über fünf Sekunden stumm da (30.12.2026).
func geben_beide(sn: String, sn2: String) -> void:
	if I.is_item_in_inventory(sn2, C.Max):
		await geben(sn)
		return
	if not I.is_item_in_inventory(sn, C.Max):
		var vorher: bool = I.is_restoring
		I.is_restoring = true
		await I.add_item(I.get_item_instance(sn), 1, C.Max)
		I.is_restoring = vorher
	await geben(sn2)


## Gegenstand aus Max' Inventar nehmen.
func abgeben(sn: String) -> void:
	if I.is_item_in_inventory(sn, C.Max):
		if I.active and I.active.script_name == sn:
			I.active = null
		var leise := _leise_an()
		# Klick-Durchspieltest (AP-24): Während der Gegenstand die Leiste verlässt (1 s), darf nicht
		# gespeichert werden. Sonst fehlt er im Stand, aber das Rätsel dahinter ist noch offen
		# (Welt 3: beide Pastillen weg, R3b offen, Max steckt ohne Pastille in der Gasse fest).
		in_szene += 1
		await I.remove_item(I.get_item_instance(sn), 0, C.Max)
		in_szene -= 1
		I.is_restoring = leise


## Im Testmodus ohne die Wartezeiten der Inventarleiste (2,5 s beim Hinzufügen, 1 s beim
## Entfernen): Popochius Schalter is_restoring. Liefert den alten Wert zum Zurücksetzen.
func _leise_an() -> bool:
	var vorher: bool = I.is_restoring
	if testmodus:
		I.is_restoring = true
	return vorher


## Raumwechsel über einen Ausgang. Die Ankunft steht im Marker „Von<Herkunft>“.
## Raumwechsel, der erst zurückkehrt, wenn der Zielraum steht. Popochiu ignoriert ein goto_room,
## solange der vorige Wechsel noch läuft (E.in_room false); Szenen mit mehreren Räumen
## hintereinander (Welt-3-Abschluss) brauchen deshalb diese Variante.
func raum_wechseln_und_warten(sn: String) -> void:
	while not E.in_room:
		await get_tree().process_frame
	await R.goto_room(sn)
	while not (E.in_room and is_instance_valid(R.current) and R.current.script_name == sn):
		await get_tree().process_frame


## Zählt die Raumwechsel; ein Klick, der vor dem Wechsel losging, erkennt daran, dass er veraltet ist.
var raum_wechsel_nr := 0


func raum_wechseln(ziel_raum_id: String) -> void:
	var sn := Bauplan.raum_script_name(ziel_raum_id)
	if sn.is_empty():
		push_error("Raum %s fehlt im Bauplan" % ziel_raum_id)
		return
	raum_wechsel_nr += 1
	# Ein angefangener Weg (Doppelklick auf einen Ausgang während des Hingehens) liefe sonst im
	# neuen Raum zum alten Ziel weiter, meist an den rechten Rand (Sebastian, 14. November 2026).
	if is_instance_valid(C.player) and C.player.is_moving:
		C.player.stop_walking()
	herkunft_raum = R.current.script_name if is_instance_valid(R.current) else ""
	await R.goto_room(sn)


#endregion


#region Figuren ####################################################################################
## Wechsel ist erlaubt, wenn Pixel im Abschnitt spielbar ist (Welt-Tabelle), der Wechsel
## freigeschaltet ist und beide im Raum stehen. Im Prolog nie (raetsel/prolog-und-welt-1.md:
## Wechsel erst ab Welt 1).
func wechsel_moeglich() -> bool:
	if not Bauplan.figur_spielbar(Zustand.abschnitt, "pixel"):
		return false
	if not wechsel_frei():
		return false
	var regel_w = regel_wert("wechsel_moeglich")  # Welt 3: Wechsel über die Ebenen hinweg
	if regel_w != null:
		return bool(regel_w)
	return (
		is_instance_valid(C.Pixel)
		and C.Pixel.is_inside_tree()
		and is_instance_valid(C.Max)
		and C.Max.is_inside_tree()
	)


## Ob der Wechsel im Abschnitt freigeschaltet ist. Die Welten setzen dafür bei der Ankunft den
## Schalter <Präfix>_WECHSEL_FREI (Welt 1: erstes Betreten der Taverne). Abschnitte ohne eigenen
## Schalter antworten über ihre Regeln (wert "wechsel_frei"): Der Abschnitt „finale“ hat vier
## Präfixe (ZS1 bis FI), dort ist der Wechsel nur im letzten Rätsel frei (skripte/finale.gd).
func wechsel_frei() -> bool:
	var regel_f = regel_wert("wechsel_frei")
	if regel_f != null:
		return bool(regel_f)
	return Zustand.ist(praefix() + "_WECHSEL_FREI")


func praefix() -> String:
	return Bauplan.plaene.get(Zustand.abschnitt, {}).get("praefix", "")


## Wechsel Max ↔ Pixel. Danach sagt die neue Figur eine Wechselzeile (zufällig, nie zweimal
## hintereinander), außer der Raum übernimmt (Taverne: erste Wechsel, TAV 0080/0090).
func figur_wechseln(mit_zeile := true) -> bool:
	if not wechsel_moeglich() or in_szene > 0 or E.playing_queue:
		if in_szene == 0 and not E.playing_queue:
			Klang.geraeusch("fehler")  # Wechsel geht hier nicht
			# Die Regeln dürfen sagen, warum (Welt 3: vor dem ersten Aufwachen, R5-W3-19)
			var grund = regel_wert("wechsel_gesperrt")
			if grund is String and not grund.is_empty():
				sagen.call_deferred(grund.split("_")[2], grund)
		return false
	if regel_wert("wechsel_getrennt") == true:
		regel("figur_wechseln")  # Raumwechsel zur anderen Figur, läuft für sich weiter
		return true
	I.active = null
	Klang.geraeusch("wechsel")
	C.player = C.get_character("Pixel") if C.player.script_name == "Max" else C.get_character("Max")
	figur_gewechselt.emit(C.player)
	if is_instance_valid(R.current) and R.current.has_method("ruhe_anwenden"):
		R.current.ruhe_anwenden()  # wer jetzt gesteuert wird, steht auf (Pixel auf dem Handtuch)
	if mit_zeile:
		_wechsel_sagen.call_deferred()
	return true


func _wechsel_sagen() -> void:
	if (
		is_instance_valid(R.current)
		and R.current.has_method("_figur_gewechselt")
		and await R.current.call("_figur_gewechselt", C.player)
	):
		return
	var pool: Array = Bauplan.figurenwechsel(Zustand.abschnitt).get(
		"zu_pixel" if ist_pixel() else "zu_max", []
	)
	if pool.is_empty():
		return
	var wahl: String = pool.pick_random()
	while pool.size() > 1 and wahl == _letzte_ersatz.get("WECHSEL", ""):
		wahl = pool.pick_random()
	_letzte_ersatz["WECHSEL"] = wahl
	await sagen(kuerzel_von(C.player), wahl)


## Feste Zeile aus dem Abschnitt „Figurenwechsel“ (pixel_tuer, max_tier …), sonst Ersatzzeile.
func wechsel_regel(schluessel: String) -> void:
	if schluessel.begins_with("pixel_"):
		Klang.geraeusch("pixel_miau")  # Pixel kann oder will das nicht
	var zeile: String = Bauplan.figurenwechsel(Zustand.abschnitt).get(schluessel, "")
	if zeile.is_empty():
		await ersatz()
		return
	await sagen(zeile.split("_")[2], zeile)


## Pixel trägt nur einen kleinen Gegenstand im Maul.
func kann_aufnehmen(c: PopochiuCharacter) -> bool:
	if is_instance_valid(c) and c.script_name == "Pixel":
		return c.inventory.size() < 1
	return true


## Klick auf Pixels Porträt: immer der Figurenwechsel (im Prolog ohne Wirkung). Pixel als
## Gegenstand geht über das Pixel-Feld der Inventarleiste.
func pixel_portraet_geklickt() -> void:
	figur_wechseln()


## Pixel ist wach: im Prolog ab P1, danach immer.
func pixel_wach() -> bool:
	return Zustand.abschnitt != "prolog" or Zustand.geloest("P1")


## Das Pixel-Feld liegt in Max' Inventar, sobald Pixel wach ist (abgeleitet, nie gesetzt).
func pixel_feld_pruefen() -> void:
	if (
		not is_instance_valid(C.Max)
		or not ResourceLoader.exists(
			"res://game/inventory_items/pixel_feld/inventory_item_pixel_feld.tscn"
		)
	):
		return
	if pixel_wach() and not I.is_item_in_inventory(PIXEL_FELD, C.Max):
		await I.add_item(I.get_item_instance(PIXEL_FELD), 1, C.Max)


## Figur in den aktuellen Raum holen (an) oder aus ihm nehmen; pos nur beim Hinzufügen.
func figur_hier(sn: String, an: bool, pos := Vector2.INF) -> void:
	if not is_instance_valid(R.current):
		return
	var c := C.get_character(sn)
	if not is_instance_valid(c):
		return
	var da := R.current.has_character(sn)
	# AP-04: Popochiu setzt die Figur bei jedem Bildwechsel auf ihre gemerkte Position zurück. Beim
	# Herausnehmen die Merkung löschen, beim Hinstellen neu setzen, sonst springt die Figur zurück.
	if an and not da:
		if c.is_inside_tree():
			c.get_parent().remove_child(c)
		c.reset_buffered_position()
		R.current.add_character(c)
		if pos != Vector2.INF:
			hinstellen(c, pos)
	elif an and pos != Vector2.INF:
		hinstellen(c, pos)
	elif not an and da:
		# Einen laufenden Weg vorher beenden: Außerhalb des Baums steht sein Tween nur still und liefe beim
		# nächsten Auftritt weiter (die Schmiedeziege ging so in der Schmiede aus dem Bild, 30.12.2026)
		if c is CQFigur:
			(c as CQFigur).weg_beenden()
		R.current.remove_character(c)
		c.reset_buffered_position()


## Figur an pos stellen, ohne dass Popochiu sie zurücksetzt (AP-04).
func hinstellen(c: PopochiuCharacter, pos: Vector2) -> void:
	if c is CQFigur:
		c.hinstellen(pos)
	else:
		c.position = pos
		c.sync_buffered_position()


## Figuren im aktuellen Raum, die außerhalb des Raums stehen (AP-04, Prüfung in den Anspiel-Tests).
func figuren_ausserhalb() -> Array[String]:
	var out: Array[String] = []
	if not is_instance_valid(R.current):
		return out
	var breite := float(R.current.width) if R.current.width > 0 else 640.0
	for c in R.current.get_characters():
		# nur seitlich und unten: über dem Bild hängen Figuren gewollt, bevor sie hereinfallen (Dorfplatz)
		if (
			c.visible
			and (c.position.x < -20.0 or c.position.x > breite + 20.0 or c.position.y > 380.0)
		):
			out.append("%s bei %s (Raum %s)" % [c.script_name, c.position, R.current.script_name])
	return out


## AP-05 (M-06): Standplätze im aktuellen Raum. Meldet zwei Figuren am selben Platz und Plätze, an die
## sich der Spieler beim Ansprechen in eine andere Figur stellen würde (von links und von rechts).
func standplatz_probleme() -> Array[String]:
	var out: Array[String] = []
	if (
		not is_instance_valid(R.current)
		or not is_instance_valid(C.player)
		or not C.player.is_inside_tree()
	):
		return out
	var figuren: Array = R.current.get_characters().filter(
		func(c): return c.visible and c != C.player
	)
	for i in figuren.size():
		for k in range(i + 1, figuren.size()):
			var a: PopochiuCharacter = figuren[i]
			var b: PopochiuCharacter = figuren[k]
			if a.global_position.distance_to(b.global_position) < 6.0:
				out.append(
					(
						"%s und %s am selben Platz %s (Raum %s)"
						% [a.script_name, b.script_name, a.global_position, R.current.script_name]
					)
				)
	var mit := mitlaeufer()
	for c in figuren:
		if not c.clickable or c in mit:
			continue
		for sx in [-1.0, 1.0]:
			var von: Vector2 = c.global_position + Vector2(sx * 400.0, 0)
			var p := hinpunkt(c, von)
			var andere := figur_im_weg(p, [c, C.player] + mit)
			if andere != null:
				out.append(
					(
						"Zu %s von %s: Spieler stünde in %s bei %s (Raum %s)"
						% [
							c.script_name,
							"links" if sx < 0 else "rechts",
							andere.script_name,
							p,
							R.current.script_name
						]
					)
				)
	return out


#endregion

#region Überlagerungen und Meldungen ###############################################################
## Bildschirm-Einblendung zeigen (CQSenderbild), bis senderbild_weg() kommt. Ein neues Bild ersetzt das alte.
## Gibt es keins der Bilder, passiert nichts.
var _senderbild: CQSenderbild = null


func senderbild(namen: Array, takt_ms := 600.0, gross := false) -> void:
	senderbild_weg()
	var s := CQSenderbild.new(namen, takt_ms, gross)
	if s.leer():
		s.free()
		return
	_senderbild = s
	add_child(s)


func senderbild_weg() -> void:
	if is_instance_valid(_senderbild):
		_senderbild.queue_free()
	_senderbild = null


## Für Szenenlisten: Callable, das das Senderbild zeigt (Spiel.szene nimmt Callables als Schritte).
func senderbild_schritt(namen: Array, gross := false) -> Callable:
	return func() -> void: senderbild(namen, 600.0, gross)


func nahansicht_zeigen(id: String) -> void:
	Zustand.nahansicht_gesehen(id)
	# Beim Überspringen keine Nahansicht mitten in die übersprungene Szene (Review Fund 23); was
	# man darin lesen kann, bleibt im Inventar oder Notizbuch erreichbar.
	if testmodus or E.cutscene_skipped:
		return
	in_szene += 1
	var n := NAHANSICHT.instantiate()
	add_child(n)
	var daten := Bauplan.nahansicht(id)
	if daten.is_empty():  # Einblendung ohne Eintrag in den Welt-Tabellen (Pausentafel W4-N03), zählt nicht
		daten = {"id": id, "bild": "res://grafik/nahansichten/%s.png" % id}
	n.zeigen(daten)
	await n.geschlossen
	n.queue_free()
	in_szene -= 1


func notizbuch_oeffnen() -> void:
	if testmodus or has_node("Notizbuch"):
		return
	Klang.geraeusch("seite")
	in_szene += 1
	var n := NOTIZBUCH.instantiate()
	n.name = "Notizbuch"
	add_child(n)
	await n.geschlossen
	n.queue_free()
	in_szene -= 1


## Reisetasche packen (Zwischenspiele): Überlagerung, bis „Fertig gepackt“ gedrückt ist, dann
## übernimmt CQReisetasche die Auswahl. Mit Vorgaben (Tests) oder im Testmodus werden die
## Vorgaben ohne Überlagerung der Reihe nach berührt.
func reisetasche_packen(nr: int) -> void:
	var t := CQReisetasche.new(nr)
	in_szene += 1
	if testmodus or not vorgabe_tasche.is_empty():
		for sn in vorgabe_tasche:
			await t.beruehren(sn)
		vorgabe_tasche.clear()
	else:
		G.block()
		Klang.geraeusch("inventar")
		hud.visible = false  # Porträts und Pfote lägen über dem Fenster
		var n := REISETASCHE.instantiate()
		add_child(n)
		n.zeigen(t)
		await n.geschlossen
		n.queue_free()
		hud.visible = true
		G.unblock()
	await t.bestaetigen()
	in_szene -= 1


## Spielfläche eines Minispiels öffnen (oberflaeche/minispiel_*.gd). Minispiele zählen wie
## Zwischensequenzen: Speichern und Pausemenü warten, bis sie zu sind (05-spielsysteme.md,
## Speichern). Popochius Leiste bleibt gesperrt, auch wenn eine Szene im Minispiel sie freigibt.
func minispiel_oeffnen(skript: Script) -> CQMinispiel:
	in_szene += 1
	I.active = null
	minispiel = skript.new()
	minispiel.name = "Minispiel"
	add_child(minispiel)
	hud.visible = false  # Porträts und Pfote lägen über dem Fenster
	G.show_hover_text()  # der Name des Hotspots unter dem Zeiger bliebe sonst stehen
	if not testmodus:
		if not G.unblocked.is_connected(_minispiel_sperren):
			G.unblocked.connect(_minispiel_sperren)
		G.block()
	return minispiel


func minispiel_schliessen() -> void:
	if not is_instance_valid(minispiel):
		return
	minispiel.blasen_zurueck()
	minispiel.queue_free()
	minispiel = null
	in_szene -= 1
	hud.visible = true
	if not testmodus:
		if G.unblocked.is_connected(_minispiel_sperren):
			G.unblocked.disconnect(_minispiel_sperren)
		if not E.playing_queue:
			G.unblock()


func _minispiel_sperren() -> void:
	if is_instance_valid(minispiel) and not G.is_blocked:
		G.block.call_deferred()


## Kurze Meldung unten im Bild (Schlüssel aus ui.csv).
func melden(schluessel: String) -> void:
	if is_instance_valid(hud):
		hud.melden(tr(schluessel))


func _zuruf() -> void:
	var raum := Bauplan.raum(R.current.script_name)
	var moeglich := []
	var liste: Array = raum.get("zurufe", [])
	var zusatz = regel_wert("zurufe_zusatz", R.current)  # Zurufe, die nur die Regeln kennen (Zwischenspiele)
	if zusatz is Array:
		liste = liste + zusatz
	for zr in liste:
		if (
			bedingung_ok(zr.get("bedingung", []))
			and _bedingung_text_ok(zr.get("bedingung_text", ""))
			and regel_wert("zuruf_ok", zr) != false
		):
			moeglich.append(zr)
	if moeglich.size() > 1:
		moeglich = moeglich.filter(func(zr): return zr.zeile != _letzter_zuruf)
	if moeglich.is_empty():
		return
	var zr: Dictionary = moeglich.pick_random()
	_letzter_zuruf = zr.zeile
	zuruf_laeuft = true
	_zuruf_zeile = zr.zeile
	_zuruf_abbruch = false
	await sagen(zr.sprecher, zr.zeile)
	if _zuruf_zeile == zr.zeile:
		zuruf_laeuft = false
		_zuruf_zeile = ""


## Beim Laden (R5-W1-39): laufenden Zuruf beenden, Ruhe-Zeitgeber auf null.
func zurufe_zuruecksetzen() -> void:
	_ruhe = 0.0
	if not zuruf_laeuft:
		return
	var sprecher := figur(spricht) if not spricht.is_empty() else null
	zuruf_abbrechen()
	if is_instance_valid(sprecher):
		C.character_stopped_talking.emit(sprecher)


## Ein Klick während eines Zurufs (Review 21.11., R5-P-08): Der Zuruf endet sofort (auch eine
## zweite Hälfte kommt nicht mehr), und der Klick geht an den Raum weiter, statt nur den Text
## weiterzuschalten. Die Sprechblase ruft das auf (dialog_overhead_custom.gd).
func zuruf_abbrechen() -> void:
	if not zuruf_laeuft:
		return
	_zuruf_abbruch = true
	zuruf_laeuft = false


## Bedingungen, die das Skript in Worten nennt (nicht „vor/nach Rätsel“). Gesprächsoptionen und
## Zurufe mit unbekanntem Text bleiben aus: Dann entscheidet der Rätselcode.
func _bedingung_text_ok(text: String) -> bool:
	return text.is_empty() or _bedingung_text_wert(text) == true


## Wert einer Bedingung in Worten; null, wenn weder das Spiel noch die Regeln sie kennen.
func _bedingung_text_wert(text: String) -> Variant:
	match text:
		"vor dem Dachboden":
			return not Zustand.war_in("dachboden")
		"nach der Nahansicht Kalender":
			return "kalender" in Zustand.nahansichten
		"solange Toadi im Raum ist":
			return is_instance_valid(R.current) and R.current.has_character("Toadi")
		"Zauberwald betreten":
			return Zustand.war_in("zauberwald")
		"Pixel auf dem Balken":
			# Taverne: Pixel sitzt auf dem Dachbalken, solange Max spielt (G17)
			return (
				is_instance_valid(R.current)
				and R.current.script_name == "Taverne"
				and R.current.has_character("Pixel")
				and C.player != C.Pixel
				and C.Pixel.position.distance_to(R.current.get_marker_position("Balken")) < 4.0
			)
		"nur mit Zeldina im Team":
			return Zustand.ist("W1_ZELDINA_FOLGT")
		"vor dem Duell":
			return not Zustand.geloest("R13")  # Welt 1, Thronsaal: Lord Moderwort
		"Feilschen", "Haustier", "richtig":
			return true  # Beschreibung der Option, keine Bedingung (Maklerin, LUFT 0410–0470)
		"wenn Ziegen dabei sind":
			return (
				is_instance_valid(R.current)
				and (
					R.current.has_character("SchmiedeZiege") or R.current.has_character("XxlZiege")
				)
			)
	var w = regel_wert("bedingung_text", text)
	if w != null:
		return bool(w)
	return null


## Öffentlicher Zugang für Gespräche und Tests.
func bedingung_text_ok(text: String) -> bool:
	return _bedingung_text_ok(text)


#endregion


## Einmaliger Effekt: Bildfolge aus grafik/ambiente/<name>.png (Bilder nebeneinander) mittig über einem Punkt des
## aktuellen Raums, danach wieder weg (Finale: Sog, Aus dem Bildschirm, Ofenfenster). Im Testmodus nichts.
## bleiben: Sekunden, die das letzte Bild noch liegen bleibt (der Amboss)
func effekt_einmal(name: String, bilder: int, mitte: Vector2, fps := 10.0, bleiben := 0.0) -> void:
	if (
		testmodus
		or not is_instance_valid(R.current)
		or not ResourceLoader.exists("res://grafik/ambiente/%s.png" % name)
	):
		return
	var sp := Sprite2D.new()
	sp.texture = load("res://grafik/ambiente/%s.png" % name)
	sp.hframes = bilder
	sp.position = mitte.round()
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = 50
	R.current.add_child(sp)
	for i in bilder:
		if not is_instance_valid(sp):
			return
		sp.frame = i
		await get_tree().create_timer(1.0 / fps).timeout
	if bleiben > 0.0 and is_instance_valid(sp):
		sp.z_index = 0
		var t := sp.create_tween()
		t.tween_property(sp, "modulate:a", 0.0, 0.4).set_delay(bleiben)
		await t.finished
	if is_instance_valid(sp):
		sp.queue_free()


## Abreise durch den Zapp-O-Mat (AP-08, PF-P10, PF-P11, PF-G05): Max und Pixel stemmen sich gegen den Sog
## (Geste „gezogen“), werden zum Bildschirm hin klein und verschwinden im Wirbel; dann schließt sich der
## Kreis. Größe, Deckkraft und Ruhebild werden hinter der Blende zurückgesetzt.
func _abreise() -> void:
	var ziel := zapp_bildschirm()
	var gesogen: Array = []
	for c in [C.Max, C.get_character("Pixel")]:
		if c is CQFigur and c.is_inside_tree() and c.visible:
			gesogen.append([c, c.scale, c.modulate])
			c.schauen_zu(ziel.x)
			if c.hat_animation("gezogen"):
				c.geste("gezogen", false, CQFigur.GESTE_HALTEN)
	effekt_einmal("finale_einsaugen", 8, ziel, 11.0)  # PF-G05: Sog in den Bildschirm (läuft 0,7 s neben dem Sog)
	await get_tree().create_timer(0.55).timeout
	if not gesogen.is_empty():
		var tw := create_tween().set_parallel()
		for g in gesogen:
			tw.tween_property(g[0], "position", ziel + Vector2(0, 30), 0.35).set_ease(Tween.EASE_IN)
			tw.tween_property(g[0], "scale", g[1] * 0.15, 0.35).set_ease(Tween.EASE_IN)
			tw.tween_property(g[0], "modulate:a", 0.0, 0.35).set_ease(Tween.EASE_IN)
		await tw.finished
	# Platzhalter fürs Einsaugen: Popochius Übergang „tunnel“ zieht ins Bild hinein
	await T.play_transition("tunnel", 1.5, T.PLAY_MODE.OUT)  # R5-AN-78: Kreis schließt sich (OUT deckt zu, IN öffnet)
	_nach_blende = true
	for g in gesogen:
		if is_instance_valid(g[0]):
			g[0].geste_ende()
			g[0].scale = g[1]
			g[0].modulate = g[2]


## Mitte des Bildschirms am Zapp-O-Mat im aktuellen Raum (Prop-Mitte plus Versatz des Bildschirms im Bild)
func zapp_bildschirm() -> Vector2:
	if is_instance_valid(R.current) and R.current.has_method("get_prop"):
		var z = R.current.get_prop("ZappOMat")
		if is_instance_valid(z):
			return z.position + Vector2(5, -1)
	return Vector2(320, 180)


#region Abschnitte #################################################################################
## Ende des Prologs: Max wird in den Fernseher gesaugt (Platzhalter-Übergang) und landet in
## Welt 1 auf dem Dorfplatz (Ankunft, skript/welt-1.md Abschnitt 1).
func prolog_beenden() -> void:
	# Prüffund 86: W1_THRO_MAX_0600 („zurück holt uns der Werbeblock“) braucht Opas Erklärung; wer
	# weder die Opa-Option 1310 noch den Drehknopf vor P2 hatte, hört sie vor der Abreise.
	if not Zustand.ist("P0_WERBEBLOCK_GEHOERT"):
		Zustand.setze("P0_WERBEBLOCK_GEHOERT")
		await szene([z("MAX", "P0_DACH_MAX_1310"), z("OPA", "P0_DACH_OPA_1320")])
	Klang.geraeusch("zappomat_sog")
	if not testmodus:
		await _abreise()
	prolog_beendet.emit()
	await welt_beginnen("welt-1")


## Wechsel in einen neuen Abschnitt. Mit reist nur, was die Welt-Tabelle des Ziels als
## mitgebracht führt (herkunft = früherer Abschnitt), dazu die Reisetasche selbst, das Pflichtfach
## und die Wahlfächer aus dem letzten Zwischenspiel (Wert TASCHE); der
## Dosenöffner bleibt auf dem Dachboden (raetsel/prolog-und-welt-1.md, Was auf dem Dachboden
## bleibt). Der erste Raum ist der erste Raum der Welt-Tabelle.
## Nach der Kreisblende (R5-AN-78) ist das Bild schon schwarz: der Raumwechsel blendet dann nicht noch
## einmal aus, sonst blitzt die alte Szene kurz wieder auf.
var _nach_blende := false


func welt_beginnen(ab: String) -> void:
	# Abreise aus dem Zwischenspiel: derselbe Sog wie am Ende des Prologs (AP-08)
	if (
		not testmodus
		and not _nach_blende
		and is_instance_valid(R.current)
		and R.current.script_name == Bauplan.raum_script_name("dachboden")
	):
		Klang.geraeusch("zappomat_sog")
		await _abreise()
	var mit := ["Reisetasche", PIXEL_FELD]
	mit.append_array(CQReisetasche.PFLICHT)
	mit.append_array(Zustand.wert("TASCHE", []))
	for g in Bauplan.welten.get(ab, {}).get("gegenstaende", []):
		if g.get("herkunft", "") in Bauplan.welten.keys():
			mit.append(Bauplan.gegenstand_script_name(g.id))
	for sn in C.Max.inventory.keys():
		if not sn in mit:
			await abgeben(sn)
	Zustand.abschnitt = ab
	# Dinge aus Max' eigenen Taschen (Welt-Tabelle: herkunft „max“, Welt 2: Handy, Kaugummi,
	# Kugelschreiber) hat er zu Beginn der Welt dabei.
	for g in Bauplan.welten.get(ab, {}).get("gegenstaende", []):
		if g.get("herkunft", "") == "max":
			await geben(Bauplan.gegenstand_script_name(g.id))
	herkunft_raum = ""
	var erster: Dictionary = Bauplan.welten.get(ab, {}).get("raeume", [{}])[0]
	await R.goto_room(Bauplan.raum_script_name(erster.get("id", "")), not _nach_blende)
	_nach_blende = false


## Ist der Abschnitt in Godot gebaut? Die Raumdaten (Bauplan) können vor den Szenen da sein;
## erst der Godot-Bau (addons/couch_quest_bau) legt Räume und Gegenstände an. Geprüft wird die
## Szene des ersten Raums der Welt-Tabelle.
func abschnitt_gebaut(ab: String) -> bool:
	var erster: Dictionary = Bauplan.welten.get(ab, {}).get("raeume", [{}])[0]
	var rid: String = str(erster.get("id", ""))
	return (
		not rid.is_empty()
		and ResourceLoader.exists("res://game/rooms/%s/room_%s.tscn" % [rid, rid])
	)


## Zwischenspiel nach einer Welt (skript/zwischenspiele-und-finale.md): zurück auf den
## Dachboden, Abschnitt „finale“ (der Dachboden gehört dort zur Welt-Tabelle), Wert
## ZWISCHENSPIEL = nr. Anders als welt_beginnen() bleibt das Inventar, wie es ist: Opa nimmt
## das Mitbringsel in der Ankunftsszene, das Packen der Reisetasche entscheidet später.
func zwischenspiel_beginnen(nr: int) -> void:
	Klang.jingle("welt_geschafft")
	Klang.musik("werbeblock")
	if not testmodus:
		await T.play_transition("tunnel", 1.5, T.PLAY_MODE.OUT)  # R5-AN-78: Kreis schließt sich (OUT deckt zu, IN öffnet)
		_nach_blende = true
		await werbeblock_zeigen()
	I.active = null
	if is_instance_valid(C.Max) and C.player != C.Max:
		C.player = C.Max
	Zustand.abschnitt = "finale"
	Zustand.setze_wert("ZWISCHENSPIEL", nr)
	herkunft_raum = ""
	while not E.in_room:  # ein laufender Raumwechsel würde goto_room verschlucken
		await get_tree().process_frame
	await R.goto_room(Bauplan.raum_script_name("dachboden"), not _nach_blende)
	_nach_blende = false


## Werbeblock (PF-G10): „Fünf Sekunden Werbung, und schon bist du wieder hier“ (P0_DACH_OPA_1140).
## Milchglas, Kuh, Preisschild bildschirmfüllend hinter der geschlossenen Blende, dazwischen ein kurzer
## Bildsprung mit Weiß (bei „Flackern reduzieren“ als weiche Blende). Bilder: tools/grafik_finale/werbeblock.sh.
const WERBEBLOCK := [
	"res://grafik/werbeblock/pf_g10_milch.png",
	"res://grafik/werbeblock/pf_g10_kuh.png",
	"res://grafik/werbeblock/pf_g10_preisschild.png"
]


func werbeblock_zeigen() -> void:
	var ebene := CanvasLayer.new()
	ebene.layer = 200
	get_tree().root.add_child(ebene)
	var bild := TextureRect.new()
	bild.size = Vector2(640, 360)
	bild.stretch_mode = TextureRect.STRETCH_SCALE
	bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	ebene.add_child(bild)
	var blitz := ColorRect.new()
	blitz.size = Vector2(640, 360)
	blitz.color = Color(1, 1, 1, 0)
	ebene.add_child(blitz)
	var hart := CQEffekte.flackern_erlaubt()
	for pfad in WERBEBLOCK:
		bild.texture = load(pfad)
		blitz.color.a = 1.0
		var tw := create_tween()
		tw.tween_property(blitz, "color:a", 0.0, 0.08 if hart else 0.3)
		await get_tree().create_timer(1.6).timeout
	var aus := create_tween()
	aus.tween_property(bild, "modulate", Color.BLACK, 0.25)
	await aus.finished
	ebene.queue_free()


## Finale nach Welt 4 (skript/zwischenspiele-und-finale.md, Abschnitt 4): zurück auf den
## Dachboden wie im Zwischenspiel, aber ohne Wert ZWISCHENSPIEL und mit Schalter FINALE; die
## Regeln stehen in skripte/finale.gd. Das Inventar bleibt (die Goldene Fernbedienung gibt Max in
## der Heimkehr-Szene ab).
func finale_beginnen() -> void:
	Klang.jingle("welt_geschafft")
	Klang.musik("werbeblock")
	if not testmodus:
		await T.play_transition("tunnel", 1.5, T.PLAY_MODE.OUT)  # R5-AN-78: Kreis schließt sich (OUT deckt zu, IN öffnet)
		_nach_blende = true
		await werbeblock_zeigen()
	I.active = null
	if is_instance_valid(C.Max) and C.player != C.Max:
		C.player = C.Max
	Zustand.abschnitt = "finale"
	Zustand.setze_wert("ZWISCHENSPIEL", 0)
	Zustand.setze("FINALE")
	herkunft_raum = ""
	while not E.in_room:  # ein laufender Raumwechsel würde goto_room verschlucken
		await get_tree().process_frame
	await R.goto_room(Bauplan.raum_script_name("dachboden"), not _nach_blende)
	_nach_blende = false


## Auswahl ohne Gesprächsfigur (Wünsche am Brunnen, Passwort an der Geheimtür): Popochius
## Inline-Dialog mit den übersetzten Texten, liefert den Index. Tests geben die Antwort über
## vorgabe_auswahl vor.
## kopf: Zeile über den Antworten, bleibt stehen, solange die Auswahl offen ist (Quizfragen).
var auswahl_kopf := ""


func auswahl(texte: Array, kopf := "") -> int:
	var index := -1
	if not vorgabe_auswahl.is_empty():
		index = int(vorgabe_auswahl.pop_front())
	else:
		var nr := ablauf_beginnt()
		auswahl_kopf = kopf
		var opt: PopochiuDialogOption = await D.show_inline_dialog(texte.map(func(t): return tr(t)))
		auswahl_kopf = ""
		ablauf_endet(nr)
		index = int(opt.id) if is_instance_valid(opt) else -1
	Telemetrie.auswahl(str(texte[index]) if index >= 0 and index < texte.size() else "", index)
	return index


## Wie auswahl(), aber die Einträge von [von] bis vor [bis] stehen gemischt (Review 21.11., M-03:
## Lösungen standen im Menü in Lösungsreihenfolge). Die Rückgabe ist der Index in [texte], wie bei
## auswahl(). Dieselbe Liste erscheint in einer Sitzung immer gleich gemischt, damit Max nicht
## bei jedem Schritt neu suchen muss; nie in der Ausgangsreihenfolge. Vorgaben (Tests) beziehen
## und der Testmodus beziehen sich auf die Ausgangsreihenfolge.
func auswahl_gemischt(texte: Array, von := 0, bis := -1) -> int:
	# Tests (Vorgabe oder Testmodus) wählen nach der Ausgangsreihenfolge
	if not vorgabe_auswahl.is_empty() or testmodus:
		return await auswahl(texte)
	var reihe := mischreihe(texte, von, bis)
	var w := await auswahl(reihe.map(func(i): return texte[i]))
	return reihe[w] if w >= 0 and w < reihe.size() else -1


var _misch_salz := randi()


## Reihenfolge der Indizes für auswahl_gemischt(), getrennt für Tests.
func mischreihe(texte: Array, von := 0, bis := -1) -> Array:
	var ende := texte.size() if bis < 0 else mini(bis, texte.size())
	var reihe: Array = range(texte.size())
	var teil: Array = reihe.slice(von, ende)
	if teil.size() < 2:
		return reihe
	var zufall := RandomNumberGenerator.new()
	zufall.seed = hash(str(texte)) ^ _misch_salz
	for i in range(teil.size() - 1, 0, -1):
		var j := zufall.randi_range(0, i)
		var t = teil[i]
		teil[i] = teil[j]
		teil[j] = t
	if teil == reihe.slice(von, ende):
		teil.push_back(teil.pop_front())  # nie die Lösungsreihenfolge
	return reihe.slice(0, von) + teil + reihe.slice(ende)


## Ende des gebauten Teils (Graubox-Ausbaustand): Meldung, das Spiel läuft weiter.
func ausbau_ende(schluessel: String) -> void:
	protokoll.append(schluessel)  # für den Test sichtbar
	if is_instance_valid(hud) and not testmodus:
		hud.melden(tr(schluessel), 4.0)

#endregion
