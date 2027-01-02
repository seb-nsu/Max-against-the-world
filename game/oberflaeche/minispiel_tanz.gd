extends CQMinispiel
## Spielfläche des Zombie-Tanzes (raetsel/welt-4.md, Rätsel 5: Das Zombie-Video; Regeln in
## skripte/minispiele/zombie_tanz.gd). Oben der Friedhof: sechs Zombies treten auf jeden Schlag,
## die Leuchtfliesen blinken mit. Darunter der Taktbalken: Ein Zeiger läuft von Schlag zu Schlag,
## das markierte Mittelstück ist „gegen den Takt“. Max tritt mit Klick, Leertaste, Enter oder A
## auf. Jeder Gegenschritt füllt die Anzeige „Durcheinander“, jeder Schritt im Takt leert sie.
##
## Barrierefreiheit: Treffer und Fehler haben Zeichen und Text, nicht nur Farben. Mit „Flackern
## reduzieren“ pulsieren die Fliesen weich statt hart zu blinken (unter 2 Hz). Mit
## „Bildschirmwackeln aus“ entfällt das Wackeln beim Zusammenstoß. Nach zwei Fehlversuchen bietet
## Flimmer an, die Zombies abzuschalten (skripte/welt_4.gd).

signal runde_vorbei(gewonnen: bool)

## Bedienleiste unten über dem bildfüllenden Friedhof
const FENSTER := Rect2(0, 286, 640, 74)
const BILD := Rect2(0, 0, 640, 360)
## Taktbalken in der Leiste
const BALKEN := Rect2(80, 18, 480, 16)
const NACHT := Color("3a2a50")
const FLIESE := Color("5a4a80")
const FLIESE_AN := Color("f6d743")
const ZOMBIE := Color("6f8f6a")
const GUT := Color("63c74d")
const SCHLECHT := Color("e43b44")
const ZOMBIES := 6
const BODEN := 280.0
## Tanzfläche im Hintergrundbild: Ecken oben links, oben rechts, unten rechts, unten links
const TANZFLAECHE := [Vector2(238, 230), Vector2(405, 230), Vector2(432, 272), Vector2(212, 272)]
## Plätze der Zombies auf der Tanzfläche (hintere Reihe etwas kleiner) und Max am Rand
const PLAETZE := [
	Vector3(270, 240, 0.94),
	Vector3(322, 240, 0.94),
	Vector3(374, 240, 0.94),
	Vector3(244, 266, 1.0),
	Vector3(322, 266, 1.0),
	Vector3(400, 266, 1.0)
]
const MAX_PLATZ := Vector2(150, 282)
## Hintergrund: Ausschnitt aus dem Musikvideo-Friedhof, Maßstab der gemalten Figuren
const FRIEDHOF := preload("res://grafik/hintergruende/w4_bg_friedhof_v01.png")
## Maßstab wie im Friedhofsraum an der Tanzfläche (Skala 0,85, Tiefe 0,8)
const MASS := 0.68
## Der Haufen am Ende, an derselben Stelle wie danach im Raum (Layout Friedhof, zombie_haufen)
const HAUFEN := preload("res://grafik/ambiente/w4_zombie_haufen.png")
const STAUB := preload("res://grafik/ambiente/effekt_staubwolke.png")
const STAUB_BILDER := 5
const HAUFEN_PLATZ := Vector2(350, 268)

var tanz: CQZombieTanz

var _fenster: Panel
var _bild: Control
var _leiste: Control
var _rueckmeldung: Label
var _laeuft := false
## Sekunden seit dem ersten Schlag der Runde; negativ beim Einzählen
var _t := 0.0
var _schlag := -99
## Kurzes Aufleuchten nach einem Schritt: 1 bis 0
var _schritt_blitz := 0.0
var _schritt_gut := false
var _haufen := 0.0
## Ablauf der Staubwolke über dem Haufen: 0 bis 1
var _staub := 0.0
## „Ohne Rhythmus spielen“ gedrückt (Prüffund 395): dieselbe Wirkung wie die Option
## „Rhythmus-Minispiel überspringen“, direkt an der Tanzfläche angeboten
var ohne_rhythmus := false
var _ohne_knopf: Button


func zeigen(t: CQZombieTanz) -> void:
	tanz = t
	_bild = szene_anlegen(_bild_zeichnen)
	_fenster = leiste(FENSTER.position, FENSTER.size)
	add_child(_fenster)
	var titel := STIL.label(tr("UI_MS_TANZ_TITEL"), 9, STIL.GELB)
	titel.position = Vector2(8, 1)
	_fenster.add_child(titel)
	_leiste = Control.new()
	_leiste.position = Vector2.ZERO
	_leiste.size = FENSTER.size
	_leiste.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_leiste.draw.connect(_leiste_zeichnen)
	_fenster.add_child(_leiste)
	# Rückmeldung groß über der Tanzfläche, im Bild
	_rueckmeldung = STIL.label("", 10)
	_rueckmeldung.position = Vector2(80, 56)
	_rueckmeldung.size = Vector2(480, 18)
	_rueckmeldung.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_rueckmeldung.add_theme_constant_override("outline_size", 4)
	_rueckmeldung.add_theme_color_override("font_outline_color", Color("1b1430"))
	add_child(_rueckmeldung)
	var hilfe := STIL.label(tr("UI_MS_TANZ_HILFE"), 7, STIL.GRAU)
	hilfe.position = Vector2(8, 58)
	hilfe.size = Vector2(FENSTER.size.x - 16, 14)
	hilfe.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_fenster.add_child(hilfe)
	var ohne := textknopf(tr("UI_MS_TANZ_OHNE_RHYTHMUS"), 8)
	ohne.focus_mode = Control.FOCUS_NONE  # Leertaste und Enter bleiben fürs Auftreten
	ohne.pressed.connect(_ohne_rhythmus)
	_fenster.add_child(ohne)
	_ohne_knopf = ohne
	# Bündig mit dem Ende des Taktbalkens statt am Fensterrand (Prüffund 1423)
	ohne.size = Vector2(ohne.get_combined_minimum_size().x, 16)
	ohne.position = Vector2(BALKEN.end.x - ohne.size.x, 0)
	blase("Max", MAX_PLATZ + Vector2(0, -190 * MASS))
	blase("Zombie", Vector2(322, 240 - 190 * MASS))


## Eine Runde tanzen: true, wenn die Zombies übereinander liegen. Im Testmodus kommt der Ausgang
## aus Spiel.vorgabe_auswahl (1 = gegen den Takt, 0 = im Takt) und wird über die Regeln
## durchgespielt: je Schlag ein Schritt genau dazwischen oder genau darauf.
func runde() -> bool:
	if automatik():
		var w := (
			int(Spiel.vorgabe_auswahl.pop_front()) if not Spiel.vorgabe_auswahl.is_empty() else 1
		)
		Telemetrie.auswahl("UI_W4_TANZ_GEGEN" if w == 1 else "UI_W4_TANZ_TAKT", w)
		for s in CQZombieTanz.SCHLAEGE:
			tanz.schritt((s + (0.5 if w == 1 else 0.0)) * tanz.abstand)
		return tanz.fertig()
	_t = -CQZombieTanz.EINZAEHLEN * tanz.abstand
	_schlag = -99
	_haufen = 0.0
	_rueckmeldung.text = tr("UI_MS_TANZ_EINZAEHLEN")
	_rueckmeldung.add_theme_color_override("font_color", Color.WHITE)
	Klang.musik_von_vorn(CQZombieTanz.VERSATZ)  # erster Schlag des Einzählens = erster Schlag des Stücks
	_laeuft = true
	var gewonnen: bool = await runde_vorbei
	_laeuft = false
	if gewonnen:
		# Zusammenstoß: Die Zombies laufen ineinander und bleiben als Haufen liegen
		Klang.geraeusch("zombie")
		CQEffekte.wackeln_ebene(self, 4.0, 0.5)
		if not Spiel.testmodus:
			var t := create_tween()
			t.tween_property(self, "_haufen", 1.0, 0.8)
			# Staub über dem Wechsel zum Haufen (Fund B70)
			create_tween().tween_property(self, "_staub", 1.0, 0.75).from(0.0).set_delay(0.55)
			await t.finished
		_haufen = 1.0
	return gewonnen


func _ohne_rhythmus() -> void:
	if not _laeuft:
		return
	ohne_rhythmus = true
	_laeuft = false
	runde_vorbei.emit(false)


## Max tritt auf (Klick, Leertaste, Enter oder A).
func auftreten() -> void:
	if not _laeuft or _t < 0.0:
		return
	var e := tanz.schritt(_t)
	if e == "doppelt" or e == "vorbei":
		return
	_schritt_gut = e == "gegen"
	_schritt_blitz = 1.0
	_rueckmeldung.text = (
		("✓ " if _schritt_gut else "✗ ")
		+ tr("UI_W4_TANZ_GEGEN" if _schritt_gut else "UI_W4_TANZ_TAKT")
	)
	_rueckmeldung.add_theme_color_override("font_color", GUT if _schritt_gut else SCHLECHT)
	Klang.geraeusch("tanz_schritt" if _schritt_gut else "fehler")
	_pruefen()


func _pruefen() -> void:
	if not _laeuft:
		return
	if tanz.fertig():
		_laeuft = false
		runde_vorbei.emit(true)
	elif tanz.vorbei(_t):
		_laeuft = false
		runde_vorbei.emit(false)


func _input(event: InputEvent) -> void:
	if not _laeuft:
		return
	var klick: bool = (
		event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT
	)
	# Der Knopf „Ohne Rhythmus spielen“ bekommt seinen Klick selbst; vorher zählte er als Schritt im
	# Takt (Review 23.12., R6-W4-105)
	if klick and _ohne_knopf.get_global_rect().grow(2.0).has_point(event.position):
		return
	var taste: bool = event.is_action_pressed("ui_accept") and not event.is_echo()
	if klick or taste:
		get_viewport().set_input_as_handled()
		auftreten()


func _process(delta: float) -> void:
	_schritt_blitz = maxf(0.0, _schritt_blitz - delta * 3.0)
	if _laeuft:
		_t += delta
		var schlag := floori(_t / tanz.abstand)
		if schlag != _schlag:
			_schlag = schlag
			Klang.geraeusch("takt")
			if _t >= 0.0 and _rueckmeldung.text == tr("UI_MS_TANZ_EINZAEHLEN"):
				_rueckmeldung.text = ""
		_pruefen()
	if is_instance_valid(_bild):
		_bild.queue_redraw()
		_leiste.queue_redraw()


## Wie stark der letzte Schlag noch nachwirkt (1 direkt auf dem Schlag, 0 kurz vor dem nächsten)
func _puls() -> float:
	if not _laeuft:
		return 0.0
	var ph := fposmod(_t / tanz.abstand, 1.0)
	if CQEffekte.flackern_erlaubt():
		return maxf(0.0, 1.0 - ph * 2.5)
	return 0.5 + 0.5 * cos(ph * TAU)  # weiches Pulsieren


## Bild der Tanzschleife (zwölf Bilder): vier Bilder je Schlag, im Takt der Musik; ohne Musik im Raumtempo.
func _tanzbild() -> int:
	if not _laeuft:
		return takt("zombie", "idle")
	return floori(_t / tanz.abstand * 4.0)


func _bild_zeichnen() -> void:
	var b := _bild
	var puls := _puls()
	b.draw_texture(FRIEDHOF, Vector2.ZERO)
	# Die Fliesen der Tanzfläche im Bild leuchten auf jeden Schlag, schachbrettartig im Wechsel
	var e: Array = TANZFLAECHE
	for zy in 3:
		for zx in 4:
			var ecken := PackedVector2Array()
			for q in [
				Vector2(zx, zy), Vector2(zx + 1, zy), Vector2(zx + 1, zy + 1), Vector2(zx, zy + 1)
			]:
				var oben: Vector2 = e[0].lerp(e[1], q.x / 4.0)
				var unten: Vector2 = e[3].lerp(e[2], q.x / 4.0)
				ecken.append(oben.lerp(unten, q.y / 3.0))
			var an := (zx + zy) % 2 == (_schlag & 1)
			b.draw_colored_polygon(ecken, Color(FLIESE_AN, puls * (0.45 if an else 0.12)))
	# Zombies: tanzen im Gleichschritt auf den Schlag (Tanzschleife, hüpfen, wiegen sich);
	# je Punkt gerät einer mehr aus dem Tritt
	var wirr := int(floor(float(tanz.punkte) * ZOMBIES / CQZombieTanz.ZIEL))
	var bild_nr := _tanzbild()
	var reihenfolge := [0, 1, 2, 3, 4, 5]  # hintere Reihe zuerst
	if _haufen >= 1.0:
		reihenfolge = []
		b.draw_texture(
			HAUFEN, HAUFEN_PLATZ - Vector2(HAUFEN.get_width() / 2.0, HAUFEN.get_height())
		)
	for i in reihenfolge:
		var p: Vector3 = PLAETZE[i]
		var x := p.x
		var y := p.y
		var takt_seite := 1.0 if _schlag % 2 == 0 else -1.0
		var hoch := puls * 7.0
		var dreh := 0.07 * takt_seite
		var x_wiegen := 3.0 * takt_seite
		if i < wirr:
			dreh = 0.28 * (1.0 if i % 2 == 0 else -1.0)
			hoch = (1.0 - puls) * 7.0  # tritt jetzt auch daneben
			x_wiegen = -x_wiegen
			if _haufen <= 0.0:
				b.draw_string(
					schrift(),
					Vector2(x - 6, y - 196 * MASS * p.z - 4),
					"?!",
					HORIZONTAL_ALIGNMENT_LEFT,
					-1,
					12,
					FLIESE_AN
				)
		if _haufen > 0.0:
			# umkippen und dabei aufeinander zu purzeln
			x = lerpf(x, HAUFEN_PLATZ.x + (x - 322.0) * 0.35, clampf(_haufen * 1.8 - 0.6, 0.0, 1.0))
			dreh = 0.0
			hoch = 0.0
			x_wiegen = 0.0
		schatten(b, Vector2(x, y), 50.0 * p.z, 0.4 - hoch * 0.02)
		figur_bild(
			b,
			Vector2(x + x_wiegen, y - hoch),
			"zombie",
			"umfallen" if _haufen > 0.0 else "idle",
			(
				mini(int(_haufen * 10.0), 9)
				if _haufen > 0.0
				else bild_nr + (3 * (i + 1) if i < wirr else 0)
			),
			198.0 * MASS * p.z,
			false,
			dreh
		)
	if _staub > 0.0 and _staub < 1.0:
		var bild := int(_staub * STAUB_BILDER)
		var zelle := Vector2(STAUB.get_width() / float(STAUB_BILDER), STAUB.get_height())
		var gross := zelle * 2.6
		for dx in [-50.0, 0.0, 50.0]:
			b.draw_texture_rect_region(
				STAUB,
				Rect2(HAUFEN_PLATZ + Vector2(dx, -22.0) - gross / 2.0, gross),
				Rect2(Vector2(bild * zelle.x, 0), zelle)
			)
	# Max am Rand der Tanzfläche: springt bei jedem eigenen Schritt
	schatten(b, MAX_PLATZ, 50.0)
	figur_bild(
		b,
		MAX_PLATZ - Vector2(0, _schritt_blitz * 10.0),
		"max",
		"idle",
		takt("max", "idle"),
		200.0 * MASS
	)


func _leiste_zeichnen() -> void:
	var l := _leiste
	var r := Rect2(BALKEN.position - _leiste.position, BALKEN.size)
	# Taktbalken: links und rechts ein Schlag, dazwischen das Feld „gegen den Takt“
	l.draw_rect(r, STIL.FELD)
	var mitte := Rect2(
		r.position.x + r.size.x * (0.5 - CQZombieTanz.FENSTER),
		r.position.y,
		r.size.x * CQZombieTanz.FENSTER * 2.0,
		r.size.y
	)
	l.draw_rect(mitte, Color(GUT, 0.35 + 0.4 * (_schritt_blitz if _schritt_gut else 0.0)))
	l.draw_rect(mitte, GUT, false, 1.0)
	l.draw_string(
		schrift(),
		Vector2(mitte.get_center().x - 4, r.position.y + 12),
		"◆",
		HORIZONTAL_ALIGNMENT_LEFT,
		-1,
		10,
		Color.WHITE
	)
	for x in [r.position.x, r.end.x]:
		l.draw_line(Vector2(x, r.position.y - 4), Vector2(x, r.end.y + 4), FLIESE_AN, 3.0)
	l.draw_rect(r, STIL.AKTIV, false, 1.0)
	if _laeuft:
		var ph := fposmod(_t / tanz.abstand, 1.0)
		var x := r.position.x + r.size.x * ph
		l.draw_line(Vector2(x, r.position.y - 6), Vector2(x, r.end.y + 6), Color.WHITE, 3.0)
	# Anzeige „Durcheinander“ und verbleibende Schläge
	l.draw_string(
		schrift(),
		Vector2(r.position.x, r.end.y + 15),
		tr("UI_MS_TANZ_ZAEHLER"),
		HORIZONTAL_ALIGNMENT_LEFT,
		-1,
		Einstellungen.schrift(8),
		Color.WHITE
	)
	for i in CQZombieTanz.ZIEL:
		var p := Vector2(r.position.x + 150 + i * 16, r.end.y + 11)
		if i < tanz.punkte:
			l.draw_circle(p, 5, FLIESE_AN)
		l.draw_arc(p, 5, 0, TAU, 16, Color.WHITE, 1.0)
	var rest := 1.0
	if _laeuft and _t > 0.0:
		rest = clampf(1.0 - _t / tanz.dauer(), 0.0, 1.0)
	var zeit := Rect2(r.position.x + 300, r.end.y + 7, 180, 7)
	l.draw_rect(Rect2(zeit.position, Vector2(zeit.size.x * rest, zeit.size.y)), STIL.GRAU)
	l.draw_rect(zeit, STIL.AKTIV, false, 1.0)
