@tool
class_name CQRaum
extends PopochiuRoom
## Basisklasse der Räume.
##
## Beim Betreten: Raum als besucht merken, Spieler an den Ankunfts-Marker „Von<Herkunft>“
## stellen, ab Welt 1 die zweite Spielfigur danebenstellen, den Zustand anwenden
## (_zustand_anwenden(): Props, Ausgänge, Figuren), nach dem Übergang automatisch speichern
## und die eigene Szene des Raums starten (_nach_uebergang()). Nach dem Laden eines Spielstands
## wird nur der Zustand angewendet.

## Regeln eines Abschnitts, die mehrere Räume betreffen (Begleiter). Siehe skripte/welt_1.gd.
const ABSCHNITT_REGELN := {"welt-1": preload("res://skripte/welt_1.gd")}


func bauplan() -> Dictionary:
	return Bauplan.raum(script_name)


func raum_id() -> String:
	return bauplan().get("id", script_name.to_snake_case())


## Breite Räume (Dorfplatz, Zauberwald): Popochiu setzt die Kameragrenzen so, als läge der Raum
## mittig um den Bildschirm (von -(Breite-640)/2 bis 640+(Breite-640)/2). Unsere Hintergründe
## liegen aber von 0 bis Breite. Ohne diese Korrektur zeigte die Kamera links graue Fläche und
## erreichte das rechte Drittel nie (gefunden 13. November 2026 beim breiten Zauberwald).
func setup_camera() -> void:
	var vp_w: int = ProjectSettings.get_setting(PopochiuResources.DISPLAY_WIDTH)
	var vp_h: int = ProjectSettings.get_setting(PopochiuResources.DISPLAY_HEIGHT)
	if width > vp_w:
		PopochiuUtils.e.camera.limit_left = 0
		PopochiuUtils.e.camera.limit_right = width
	if height > vp_h:
		PopochiuUtils.e.camera.limit_top = 0
		PopochiuUtils.e.camera.limit_bottom = height


## Leichte Tiefe (Entscheidung vom 10. November 2026, Mittelweg): Steht im Layout des Raums
## „tiefe: 0.85“, werden alle Figuren von 100 Prozent am unteren Rand des Laufbereichs auf diesen
## Wert an seiner Hinterkante verkleinert, laufen dort auch entsprechend langsamer (Popochius
## Skalierung über scaling_region). Ohne Eintrag bleibt alles in Originalgröße.
func tiefe_aktiv() -> bool:
	return bauplan().has("tiefe") and not Engine.is_editor_hint()


## Höhen des Laufbereichs, einmal je Raum gelesen: tiefe_anwenden läuft in jedem Bild (Codex 10.12.2026).
var _tiefe_ys: Array = []
var _tiefe_ys_da := false


## Größe einer Figur mit dem Fußpunkt auf Höhe y (wie tiefe_anwenden; für Bilder, die keine Figuren sind)
func skala_bei(y: float) -> float:
	var vorn := float(bauplan().get("skala", 1.0))
	var ys: Array = bauplan().get("laufbereich", []).map(func(p): return float(p[1]))
	if not tiefe_aktiv() or ys.is_empty():
		return vorn
	var oben := float(bauplan().tiefe) * vorn
	var y0 := float(bauplan().get("tiefe_oben_y", ys.min()))
	var y1: float = ys.max()
	if y1 <= y0:
		return vorn
	return lerpf(oben, vorn, clampf((y - y0) / (y1 - y0), 0.0, 1.0))


func tiefe_anwenden() -> void:
	if Engine.is_editor_hint():
		return
	if not _tiefe_ys_da:
		_tiefe_ys = bauplan().get("laufbereich", []).map(func(p): return float(p[1]))
		_tiefe_ys_da = true
	var ys: Array = _tiefe_ys
	var eigene: Dictionary = bauplan().get("figur_skala", {})
	for c in get_characters():
		var chr := c as PopochiuCharacter
		if chr == null:
			continue
		# Layout „figur_skala: {cicero: 0.8}“: feste Größe für eine Figur abseits des Laufbereichs
		# (Cicero hinten auf der Tribüne). Popochiu setzt bei jedem Bild default_scale.
		var eigen = eigene.get(String(chr.script_name).to_snake_case(), null)
		if eigen != null:
			chr.ignore_region_scaling = true
			chr.default_scale = Vector2(float(eigen), float(eigen))
			chr.set_meta("figur_skala", true)
			chr.update_scale()
			continue
		if chr.has_meta("figur_skala"):
			chr.remove_meta("figur_skala")
			chr.ignore_region_scaling = false
			chr.default_scale = Vector2.ONE
		if not tiefe_aktiv() or ys.is_empty():
			if not chr.scaling_region.is_empty():
				chr.scaling_region = {}
				chr.update_scale()
			if chr.has_meta("gang_tempo"):
				chr.remove_meta("gang_tempo")
				chr.walk_speed_override = 0.0
			continue
		# „skala“ im Layout verkleinert alle Figuren im Raum zusätzlich (weite Außenräume wie der Dorfplatz)
		var vorn := float(bauplan().get("skala", 1.0))
		var oben := float(bauplan().tiefe) * vorn
		chr.scaling_region = {
			region_description = "Tiefe",
			scale_top = oben,
			scale_bottom = vorn,
			scale_max = maxf(oben, vorn),
			scale_min = minf(oben, vorn),
			polygon_top_y = float(bauplan().get("tiefe_oben_y", ys.min())),
			polygon_bottom_y = ys.max(),
			target_scale = 1.0,
		}
		chr.update_scale()
		# Die Raum-„skala“ verkleinert die Figuren, soll sie aber nicht verlangsamen: Popochiu
		# multipliziert das Tempo mit der Größe, auf dem Dorfplatz lief Max deshalb hinten 43 und
		# vorn 108 px/s (Review 17.11., X-03). Ausgleich um 1/Wurzel(skala), die Beine laufen im selben
		# Maß schneller (CQFigur._gang_tempo), die Tiefe hinten bleibt spürbar. Mit vollem Ausgleich
		# liefen sie 40 % schneller als sonst (Tempo-Prüfung 28.12.2026).
		if vorn < 1.0 and chr.walk_speed > 0.0:
			chr.walk_speed_override = chr.walk_speed / sqrt(vorn)
			chr.set_meta("gang_tempo", 1.0 / sqrt(vorn))
		elif chr.has_meta("gang_tempo"):
			chr.remove_meta("gang_tempo")
			chr.walk_speed_override = 0.0


## Raumlicht (Layout „licht: "#b9b4d0"“): Figuren nehmen die Tönung dunkler Räume an und leuchten
## nicht mehr gegen den Hintergrund (Review Fund 20). Nur die Farbe, die Deckkraft bleibt.
## Licht je Zustand (Review 20.11., W3-06/W3-7): „licht_nach: {W3_NACHT: "#…"}“ wie hintergrund_nach,
## die letzte zutreffende Fassung gilt. Mit getönt werden Bildfolgen mit „licht: true“ (Autos ohne
## eigene Nachtfassung) und der lebendige Hintergrund (Vögel).
func aktuelles_licht() -> Color:
	var b := bauplan()
	var l := Color(String(b.get("licht", "#ffffff")))
	var nach: Dictionary = b.get("licht_nach", {})
	for r: String in nach:
		if _bedingung_erfuellt(r):
			l = Color(String(nach[r]))
	return l


func licht_anwenden() -> void:
	var l := aktuelles_licht()
	for c in get_characters():
		var chr := c as Node2D
		if chr:
			chr.modulate = Color(l.r, l.g, l.b, chr.modulate.a)
	for e in _effekte:
		if e[0].get("licht", false) and is_instance_valid(e[1]):
			e[1].modulate = Color(l.r, l.g, l.b, e[1].modulate.a)
	var amb := get_node_or_null("Ambiente") as CanvasItem
	if amb:
		amb.modulate = Color(l.r, l.g, l.b, amb.modulate.a)


## Bildfolgen und Ausschnitte im Hintergrund stehen (einfrieren)
var _effekte_halten := false


## Alles hält an (Fernbedienung „Pause“ im Studio, R6-FA-15): Bildfolgen und Ausschnitte im
## Hintergrund und die Animationen aller Figuren außer den genannten (script_name).
func einfrieren(an: bool, ausser: Array = []) -> void:
	_effekte_halten = an
	if not has_node("Characters"):
		return
	for c in get_node("Characters").get_children():
		if String(c.get("script_name")) in ausser:
			continue
		var ap := c.get_node_or_null("AnimationPlayer") as AnimationPlayer
		if ap == null:
			continue
		if an and ap.is_playing():
			# nicht mitten im Blinzeln anhalten: Max stand die ganze Pause mit geschlossenen Augen da (1.1.2027)
			if ap.current_animation == c.get("idle_animation"):
				ap.seek(0.0, true)
			ap.pause()
		elif not an and not ap.is_playing() and ap.assigned_animation != "":
			ap.play()


func _process(_delta: float) -> void:
	# Auch Figuren, die ohne Laufen versetzt werden (Marker, Szenen), bekommen ihre Größe
	if tiefe_aktiv():
		tiefe_anwenden()
	if (bauplan().has("licht") or bauplan().has("licht_nach")) and not Engine.is_editor_hint():
		licht_anwenden()
	if not _effekte.is_empty() and not _effekte_halten:
		_effekte_bewegen(_delta)
	if not _ebenen.is_empty():
		_ebenen_bewegen()
	if not Engine.is_editor_hint():
		_partner_folgen(_delta)
		_warte_gesten(_delta)
	if bauplan().has("stufen") and not Engine.is_editor_hint():
		stufen_anwenden()
	if (
		not _bedingte_teile.is_empty()
		or not _hg_wechsel.is_empty()
		or not _bedingte_hotspots.is_empty()
	):
		_bedingte_anpassen()


## Treppe in Seitenansicht (Layout „stufen: [[x, y], …]“, vordere Oberkanten der Trittflächen von
## unten nach oben): Der Laufweg ist eine glatte Schräge, die Füße sollen aber auf den Stufen stehen.
## Steht die Figur, kommt ihr Bild auf die Trittfläche unter ihr. Hat sie einen Treppengang (Max:
## „treppe_walk“ aufwärts, „treppe_ab_walk“ abwärts, gebaut mit tools/lauf_rig/treppe_rig.py), laufen die Beine
## nach dem Weg statt nach der Zeit, und der Körper hängt am Standfuß: Für jedes Bild steht in
## daten/figuren_treppe.json, wo Knöchel und Sohle des Standfußes liegen; das Bild wird so versetzt, dass diese
## Sohle genau auf ihrer Stufe steht (Sebastian 9.12.: „Schritte passen nicht zu den Stufen“).
## Ein Schritt je Stufe: Bild 0 und 8 setzen einen Fuß auf, und zwar „knoechel_in“ Sheet-px hinter der Kante.
## Auf der Treppe geht man langsamer und bedächtiger als auf ebenem Boden.
const STUFE_TEMPO := 0.5  # 9.12.: vorher 0,7
static var _treppe_daten := {}


func stufen_anwenden() -> void:
	var st: Array = bauplan().stufen
	for c in get_characters():
		var bild := c.get_node_or_null("Sprite2D") as Sprite2D
		if bild == null:
			continue
		var p: Vector2 = c.position
		var s := maxf(absf(c.scale.y), 0.01)
		var auf_treppe := p.y < float(st[0][1]) and p.x >= float(st[0][0])
		var runter := bild.flip_h
		var praefix := ""
		if auf_treppe:
			if runter and _hat_animation(c, "treppe_ab_walk"):
				praefix = "treppe_ab_"
			elif _hat_animation(c, "treppe_walk"):
				praefix = "treppe_"
		if c.animation_prefix != praefix:
			c.animation_prefix = praefix
			if c.is_moving:
				c._play_walk(c.position)
		var gestellt := false
		if auf_treppe and praefix != "" and c.is_moving:
			gestellt = _treppe_takt(c, st, praefix + "walk", runter, s)
		if not gestellt:
			bild.position = Vector2(0.0, (_stufe_bei(st, p.x) - p.y) / s if auf_treppe else 0.0)
		if "walk_speed_override" in c:
			c.walk_speed_override = c.walk_speed * STUFE_TEMPO if auf_treppe else 0.0


## Höhe der Trittfläche bei x (vor der ersten Stufe der Flur auf deren Höhe).
func _stufe_bei(st: Array, x: float) -> float:
	var k := 0
	while k + 1 < st.size() and x >= float(st[k + 1][0]):
		k += 1
	return float(st[k][1])


static func treppe_daten(id: String, anim: String) -> Dictionary:
	if _treppe_daten.is_empty():
		var t: Variant = JSON.parse_string(
			FileAccess.get_file_as_string("res://daten/figuren_treppe.json")
		)
		_treppe_daten = t if t is Dictionary else {"": {}}
	return _treppe_daten.get(id, {}).get(anim, {})


## Bild nach dem Weg wählen und den Körper an den Standfuß hängen. false, wenn die Figur keine Tabelle hat.
func _treppe_takt(c: Node, st: Array, anim: String, runter: bool, s: float) -> bool:
	var ap := c.get_node_or_null("AnimationPlayer") as AnimationPlayer
	if ap == null or ap.current_animation != anim:
		return false
	# Varianten aus Max' Blatt (Käsemann) haben dieselben Bilder wie Max
	var gid := str(c.get("_grafik_id"))
	var td := treppe_daten(gid, anim)
	if td.is_empty() and gid.begins_with("max_"):
		td = treppe_daten("max", anim)
	if td.is_empty():
		return false
	var bilder: Array = td.bilder
	var landung: Array = td.landung
	var d := -1.0 if runter else 1.0
	var x: float = c.position.x
	# Wo die Figur steht, wenn an Kante j der vordere Fuß aufsetzt (Knöchel knoechel_in hinter der Kante)
	var e: Array = []
	for j in st.size():
		var fx: float = bilder[landung[j % 2]][0]
		e.append(float(st[j][0]) + d * (float(td.knoechel_in) - fx) * s)
	var k := 0
	while k + 1 < e.size() and x >= e[k + 1]:
		k += 1
	var breite: float = (e[k + 1] - e[k]) if k + 1 < e.size() else 29.0
	var u := clampf((x - e[k]) / breite, 0.0, 0.999) if breite > 0.0 else 0.0
	# aufwärts: von der Landung an Kante k zur Landung an Kante k+1; abwärts umgekehrt
	var von: int = landung[(k + 1) % 2] if runter else landung[k % 2]
	if runter:
		u = 1.0 - u
	var n := bilder.size()
	var bild_nr := (von + int(u * (n / 2.0))) % n
	var a := ap.get_animation(anim)
	ap.speed_scale = 0.0
	ap.seek((bild_nr + 0.5) * a.length / a.track_get_key_count(0), true)
	# Körper am Standfuß: Knöchel genau dort, wo er an seiner Kante aufgesetzt hat (kein Rutschen, auch wenn die
	# Stufe schmaler oder breiter ist als der Schritt im Sheet), Sohle auf der Stufe
	var fuss: Array = bilder[bild_nr]
	var kante: int = k + 1 if runter else k
	if (bild_nr - von + n) % n >= n / 2:
		kante = k if runter else k + 1  # Bild gehört schon zur nächsten Landung (Rundung)
	kante = clampi(kante, 0, st.size() - 1)
	var kx: float = float(st[kante][0]) + d * float(td.knoechel_in) * s
	var sprite := c.get_node("Sprite2D") as Sprite2D
	sprite.position = Vector2(
		(kx - x) / s - d * float(fuss[0]), (_stufe_bei(st, kx) - c.position.y) / s - float(fuss[1])
	)
	return true


func _hat_animation(c: Node, name: String) -> bool:
	var player := c.get_node_or_null("AnimationPlayer") as AnimationPlayer
	return player != null and player.has_animation(name)


## Klicks auf den Boden, die die Regeln abfangen (Fable-Review R6-W4-206: Im Werbespot-Set steht Max bis zum
## Stummschalten still, „Ich kann mich nicht bewegen, wegen dem Countdown“). Regel „boden_gesperrt“ gibt die
## Zeile zurück (oder nichts). Klicks auf Objekte und Gegenstände laufen weiter wie sonst.
var _boden_zeile_laeuft := false


func _unhandled_input(event: InputEvent) -> void:
	if not Engine.is_editor_hint() and _boden_gesperrt(event):
		get_viewport().set_input_as_handled()
		return
	super(event)


func _boden_gesperrt(event: InputEvent) -> bool:
	if (
		PopochiuUtils.get_click_button_index(event) != MOUSE_BUTTON_LEFT
		or PopochiuUtils.e.hovered
		or PopochiuUtils.i.active
	):
		return false
	var zeile = Spiel.regel_wert("boden_gesperrt", self)
	if not zeile is String or String(zeile).is_empty():
		return false
	if not _boden_zeile_laeuft and not Spielstand.beschaeftigt():
		_boden_sagen(String(zeile))
	return true


func _boden_sagen(zeile: String) -> void:
	_boden_zeile_laeuft = true
	await Spiel.sagen(zeile.split("_")[2], zeile)
	_boden_zeile_laeuft = false


func _on_room_entered() -> void:
	# Der Raum bestimmt den Abschnitt, außer er gehört auch zum aktuellen (Dachboden im
	# Zwischenspiel: Bauplan aus dem Prolog, Welt-Tabelle „finale“).
	var ab := Bauplan.raum_abschnitt(script_name)
	if not ab.is_empty() and not _im_abschnitt(Zustand.abschnitt):
		Zustand.abschnitt = ab
	Klang.raum_musik(raum_id())
	Klang.raum_atmo(raum_id())
	var erster_besuch := not Zustand.war_in(raum_id())
	Telemetrie.raum_betreten(raum_id())
	Zustand.besuche(raum_id())
	var gestellt := false
	if not Spiel.herkunft_raum.is_empty() and has_marker("Von" + Spiel.herkunft_raum):
		Spiel.hinstellen(C.player, get_marker_position("Von" + Spiel.herkunft_raum))
		gestellt = true
	elif erster_besuch and has_marker("Start"):
		Spiel.hinstellen(C.player, get_marker_position("Start"))
		gestellt = true
	# Beim Laden steht der Begleiter schon an seinem gespeicherten Platz; neben Max' alte Lage gestellt,
	# stand Pixel nach dem Laden woanders als beim Speichern (Klick-Durchspieltest AP-24, Ladeprobe Welt 1).
	partner_aufstellen(E.loaded_game.is_empty())
	_zustand_anwenden()
	tiefe_anwenden()
	if gestellt:
		max_in_den_raum_drehen()
	blicke_anpassen()
	texte_anpassen()
	ambiente_starten()
	vordergrund_setzen()
	props_schatten()
	await _raum_betreten(erster_besuch)
	await Spiel.regel("raum_betreten", self, erster_besuch)
	Spiel.pixel_feld_pruefen()
	_vor_dem_ersten_bild()


## Gleich fällt der Vorhang: Licht, Größen und bedingte Effekte einmal anwenden, sonst stand im ersten
## sichtbaren Bild, was erst _process ausblendet (Dachboden: Lichtkreuz und Rauch aus dem Finale).
func _vor_dem_ersten_bild() -> void:
	if Engine.is_editor_hint():
		return
	if tiefe_aktiv():
		tiefe_anwenden()
	if bauplan().has("licht") or bauplan().has("licht_nach"):
		licht_anwenden()
	if not _effekte.is_empty() and not _effekte_halten:
		_effekte_bewegen(0.0)
	_bedingte_anpassen()


func _on_room_transition_finished() -> void:
	# Start aus dem Hauptmenü mit „Fortsetzen“ oder „Laden“: gleich den Spielstand laden
	if Spiel.start_platz >= 0:
		var platz := Spiel.start_platz
		Spiel.start_platz = -1
		await Spielstand.laden(platz)
		return
	Spiel.herkunft_raum = ""
	# Ankunftsszene und Autospeicher (Review 23.12., R6-W4-102): Gespeichert wird nach jedem Betreten, auch
	# beim Umschalten und zu Beginn einer Welt, und erst wenn die Ankunftsszene durch ist. Vorher
	# geschrieben, fehlte sie nach dem Laden (R6-FI-18).
	var nr := Spiel.ablauf_beginnt()
	if not (Zustand.abschnitt == "prolog" and Zustand.besucht.size() <= 1):  # nicht vor dem Einstieg
		Spielstand.autospeichern()
	if not await Spiel.regel("nach_uebergang", self):
		await _nach_uebergang()
	Spiel.ablauf_endet(nr)


func _on_restore_from_savegame() -> void:
	Spielstand.laedt = false
	Spiel.herkunft_raum = ""
	Telemetrie.raum_betreten(raum_id())
	Klang.raum_musik(raum_id())
	Klang.raum_atmo(raum_id())
	partner_aufstellen()
	# Begleiter (Welt 1) bleiben beim Laden, wo sie beim Speichern standen, statt an ihren Platz
	# neben Max zu springen (Klick-Durchspieltest, W3-17)
	wird_geladen = true
	_zustand_anwenden()
	wird_geladen = false
	tiefe_anwenden()
	blicke_anpassen()
	texte_anpassen()
	ambiente_starten()
	vordergrund_setzen()
	props_schatten()
	Spiel.pixel_feld_pruefen()
	var nr := Spiel.ablauf_beginnt()
	await Spiel.regel("nach_laden", self)
	await _nach_laden()
	Spiel.ablauf_endet(nr)


## Prüffund Nr 6 (12.12.): Beim Betreten schaut Max in den Raum, nicht zurück in die Tür. Ziel sind die
## sichtbaren Figuren (Mittel ihrer x-Werte), sonst die Raummitte. Raumskripte, die danach eine eigene
## Richtung setzen (_raum_betreten, Regeln), gewinnen weiterhin.
func max_in_den_raum_drehen() -> void:
	if not is_instance_valid(C.player) or not C.player is CQFigur:
		return
	var summe := 0.0
	var n := 0
	for c in get_characters():
		if c == C.player or c.script_name in ["Max", "Pixel"] or not c.visible:
			continue
		summe += c.global_position.x
		n += 1
	var breite := float(width) if width > 0 else 640.0
	var ziel := summe / n if n > 0 else breite / 2.0
	C.player.schauen_zu(ziel)


## Blickrichtung der Figuren: fest aus dem Layout („blick:“), sonst zu Max hin. Die Begleiter
## (Max, Pixel) bleiben, wie sie sind. Beim Reden drehen sich Figuren ohne feste Richtung zu Max.
func blicke_anpassen() -> void:
	var fest := {}
	for f: Dictionary in bauplan().get("figuren", []):
		if f.get("blick"):
			fest[f.script_name] = f.blick
	for c in get_characters():
		if not c is CQFigur or c == C.player or c.script_name in ["Max", "Pixel"]:
			continue
		c.blick_fest = fest.get(c.script_name, "")
		if not c.blick_fest.is_empty():
			c.blick_setzen(c.blick_fest)
		elif is_instance_valid(C.player):
			c.schauen_zu(C.player.global_position.x)


## Layout „text_unter: {waldemar: 245}“: Der Text dieser Figur endet auf dieser Höhe, statt über dem Kopf zu
## stehen. Für Figuren, die so weit oben stehen, dass über ihnen kein Platz ist.
func texte_anpassen() -> void:
	var unter: Dictionary = bauplan().get("text_unter", {})
	for c in get_characters():
		if not c is CQFigur:
			continue
		var y = unter.get(String(c.script_name).to_snake_case(), null)
		if y != null:
			var s := maxf(absf(c.scale.y), 0.01)
			c.dialog_pos_offset = Vector2(0, (float(y) - c.position.y) / s - c.dialog_pos.y)
			c.set_meta("text_unter", true)
		elif c.has_meta("text_unter"):
			c.remove_meta("text_unter")
			c.dialog_pos_offset = Vector2.ZERO


## Ausgeschnittene Teile des Hintergrunds, hinter denen Figuren stehen können (Tresen, Baum):
## Layout „vordergrund: {name: {bild, rect: [x, y, w, h], baseline: y}}“. Wer weiter oben steht als
## die Baseline, wird verdeckt. Nicht klickbar; die Hotspots darunter bleiben. Stumme Deko-Figuren
## und kleine Deko-Sprites: „{bild, pos: [x, y], skala, blick}“ mit dem Fußpunkt als pos. Dazu „nach: R8“ oder „vor: R7“.
func vordergrund_setzen() -> void:
	_hg_wechsel = bauplan().get("hintergrund_nach", {})
	_hg_grund = ""
	_bedingte_hotspots = []
	for h in get_hotspots():
		if h is CQHotspot and not h is CQAusgang and h.has_method("bauplan"):
			var hb: Dictionary = h.bauplan()
			if hb.has("nach") or hb.has("vor"):
				_bedingte_hotspots.append(
					[h, String(hb.get("nach", "")), String(hb.get("vor", ""))]
				)
	if has_node("Props/Background"):
		var bg = get_node("Props/Background")
		if bg.get("texture"):
			_hg_grund = bg.texture.resource_path
	_bedingte_anpassen()
	_leuchten_setzen()
	_effekte_setzen()
	_ebenen_setzen()
	var teile: Dictionary = bauplan().get("vordergrund", {})
	if teile.is_empty() or Engine.is_editor_hint():
		return
	for teil_name: String in teile:
		var knoten := "Vordergrund_" + teil_name
		if get_node("Props").has_node(knoten):
			continue
		var t: Dictionary = teile[teil_name]
		if not ResourceLoader.exists(t.bild):
			continue
		var sp := Sprite2D.new()
		sp.name = knoten
		sp.texture = load(bild_in_sprache(t.bild))
		sp.centered = false
		sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		if t.has("pos"):
			# Deko-Figur: Fußpunkt unten in der Mitte, Größe wie Figuren an dieser Stelle (skala)
			var s: float = t.get("skala", 1.0)
			sp.scale = Vector2(s, s)
			sp.position = Vector2(t.pos[0] - sp.texture.get_width() * s / 2.0, t.pos[1])
			sp.offset = Vector2(0, -sp.texture.get_height())
			sp.flip_h = t.get("blick", "rechts") == "links"
			if t.has("baseline"):
				# Zeichenreihenfolge nach einer eigenen Baseline (Hufeisen auf dem Amboss vor dem Schmied)
				sp.position.y = float(t.baseline)
				sp.offset.y -= (float(t.baseline) - float(t.pos[1])) / s
		else:
			sp.position = Vector2(t.rect[0], t.baseline)
			sp.offset = Vector2(0, float(t.rect[1]) - float(t.baseline))
		get_node("Props").add_child(sp)
		if t.has("wandschatten"):
			# Schlagschatten an der Wand dahinter (Flaschen im Regal, Review P15): dunkle Kopie, versetzt
			var ws := Sprite2D.new()
			ws.texture = sp.texture
			ws.centered = false
			ws.offset = sp.offset + Vector2(float(t.wandschatten[0]), float(t.wandschatten[1]))
			ws.modulate = Color(0.08, 0.06, 0.12, 0.45)
			ws.show_behind_parent = true
			ws.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
			sp.add_child(ws)
		if t.has("pos") and t.get("schatten", true):
			_schatten_unter(sp, sp.texture.get_width(), 0.0)
		if t.has("nach") or t.has("vor"):
			_bedingte_teile.append([sp, t.get("nach", ""), t.get("vor", "")])
	_bedingte_anpassen()


## Bilder mit Schrift gibt es auch englisch (<name>_en.png, etwa der Applaus-Kasten der Sitcom, R6-W4-121); wie
## bei den Nahansichten (oberflaeche/nahansicht.gd).
static func bild_in_sprache(pfad: String) -> String:
	if TranslationServer.get_locale().begins_with("en") and pfad.ends_with(".png"):
		var en := pfad.trim_suffix(".png") + "_en.png"
		if ResourceLoader.exists(en):
			return en
	return pfad


## Parallax-Vordergrund (10.12.2026, tools/parallax_ebenen.py): Layout „ebenen: [{bild, pos: [x, y], faktor,
## anker, baseline, mitnehmen, effekte}]“. Die Ebene wird wie ein Verdecker nach ihrer Baseline mit den Figuren
## sortiert (ohne Angabe: Unterkante, also vor allen Figuren); „hinten: true“ legt sie hinter den Hintergrund
## (Himmel, negativer Faktor: läuft mit der Kamera mit). Sie verschiebt sich beim Scrollen um
## faktor × Kameraweg gegen die Kamera, wirkt also näher. Bei „anker: links/rechts“ liegt sie an diesem
## Kamera-Endpunkt genau wie im Bild, sonst in der Raummitte. „mitnehmen“ (Props oder Hotspots, z. B. der
## klickbare Baumstamm) und „effekte“ (Effekte an diesen pos, z. B. das Eichhörnchen am Stamm) wandern mit.
## „treiben: [weite, dauer]“ lässt die Ebene zusätzlich langsam hin und her ziehen (Nebel), „deckung“ < 1
## macht sie durchscheinend.
var _ebenen: Array = []


func _ebenen_setzen() -> void:
	if Engine.is_editor_hint() or not has_node("Props") or not _ebenen.is_empty():
		return
	for e: Dictionary in bauplan().get("ebenen", []):
		if not ResourceLoader.exists(String(e.get("bild", ""))):
			continue
		var sp := Sprite2D.new()
		sp.name = "Ebene_" + String(e.bild).get_file().get_basename()
		sp.texture = load(e.bild)
		sp.centered = false
		sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var oben := float(e.pos[1])
		var basis := float(e.get("baseline", oben + sp.texture.get_height()))
		sp.position = Vector2(float(e.pos[0]), basis)
		sp.offset = Vector2(0, oben - basis)
		if e.get("hinten", false):
			# Himmel und Horizont hinter dem Hintergrund (der dort durchsichtig ist)
			sp.z_index = -2
			sp.position.y = oben
			sp.offset = Vector2.ZERO
		get_node("Props").add_child(sp)
		var mit: Array = [[sp, sp.position.x, sp.position.x]]
		for n in e.get("mitnehmen", []):
			for ort in ["Props/", "Hotspots/"]:
				var k := get_node_or_null(ort + String(n)) as Node2D
				if k:
					mit.append([k, k.position.x, k.position.x])
		for p in e.get("effekte", []):
			for eff: Array in _effekte:
				var d: Dictionary = eff[0]
				if d.has("pos") and int(d.pos[0]) == int(p[0]) and int(d.pos[1]) == int(p[1]):
					var k := eff[1] as Node2D
					k.z_index = maxi(k.z_index, 1)
					mit.append([k, k.position.x, k.position.x])
		var ref := width / 2.0
		match String(e.get("anker", "mitte")):
			"links":
				ref = 320.0
			"rechts":
				ref = width - 320.0
		sp.modulate.a = float(e.get("deckung", 1.0))
		_ebenen.append([float(e.get("faktor", 0.3)), ref, mit, e.get("treiben", [])])
	_ebenen_bewegen()


func _ebenen_bewegen() -> void:
	var cam: Camera2D = PopochiuUtils.e.camera if PopochiuUtils.e else null
	if cam == null:
		return
	var cx := cam.get_screen_center_position().x
	var t := Time.get_ticks_msec() / 1000.0
	for eb: Array in _ebenen:
		var dx := -float(eb[0]) * (cx - float(eb[1]))
		var tr: Array = eb[3]
		if tr.size() >= 2 and not Spiel.testmodus:  # Testmodus: stehen lassen (Screenshot-Vergleich)
			# Treibender Nebel: langsam hin und her (Weite in px, Dauer einer Schwingung in s)
			dx += float(tr[0]) * sin(t * TAU / float(tr[1]))
		dx = roundf(dx)
		for m: Array in eb[2]:
			var k := m[0] as Node2D
			if not is_instance_valid(k):
				continue
			# Setzt ein Effekt seinen Ort selbst neu (Bildfolge an anderer Stelle), gilt der neue als Grundort
			if absf(k.position.x - float(m[2])) > 0.5:
				m[1] = k.position.x
			k.position.x = float(m[1]) + dx
			m[2] = k.position.x


## Pulsierendes Leuchten (Layout „leuchten: [{pos: [x, y], r: [rx, ry], farbe: "#7fffd4", takt: 2.0}]“):
## weiche, addierte Lichtflecken über leuchtenden Dingen im Bild (Leuchtpilze, Review P15).
func _leuchten_setzen() -> void:
	if Engine.is_editor_hint() or not has_node("Props"):
		return
	var liste: Array = bauplan().get("leuchten", [])
	for i in liste.size():
		var name := "Leuchten_%d" % i
		if get_node("Props").has_node(name):
			continue
		var l: Dictionary = liste[i]
		var wurzel := Node2D.new()
		wurzel.name = name
		wurzel.position = Vector2(l.pos[0], l.pos[1])
		var farbe := Color(String(l.get("farbe", "#7fffd4")))
		for k in 3:
			var p := Polygon2D.new()
			var punkte := PackedVector2Array()
			var f := 1.0 - k * 0.3
			for j in 20:
				var w := TAU * j / 20.0
				punkte.append(Vector2(cos(w) * float(l.r[0]) * f, sin(w) * float(l.r[1]) * f))
			p.polygon = punkte
			p.color = Color(farbe.r, farbe.g, farbe.b, 0.14 + k * 0.08)
			var mat := CanvasItemMaterial.new()
			mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
			p.material = mat
			wurzel.add_child(p)
		wurzel.z_index = 1
		get_node("Props").add_child(wurzel)
		var takt := float(l.get("takt", 2.0))
		if Spiel.testmodus:
			continue  # Bildvergleich: ohne Pulsieren
		var t := wurzel.create_tween().set_loops()
		t.tween_property(wurzel, "modulate:a", 0.35, takt / 2.0).set_trans(Tween.TRANS_SINE)
		t.tween_property(wurzel, "modulate:a", 1.0, takt / 2.0).set_trans(Tween.TRANS_SINE)


## Während _zustand_anwenden() nach dem Laden eines Spielstands: Figuren stehen schon an ihrem
## gespeicherten Platz (welt_1.gd stellt Begleiter dann nicht um).
var wird_geladen := false

## Der nicht gesteuerte Partner (Pixel, wenn Max spielt, und umgekehrt) läuft hinterher, sobald die
## aktive Figur mehr als FOLGEN_AB Pixel entfernt ist, und stellt sich FOLGEN_ABSTAND neben sie
## (Sebastian, 14. November 2026). Nicht in Szenen und Gesprächen, nicht im Testmodus, und nicht,
## wenn der Partner außerhalb des Laufbereichs sitzt (Pixel auf dem Dachbalken oder der Werkbank).
const FOLGEN_AB := 110.0
const FOLGEN_ABSTAND := 45.0
var _folgen_takt := 0.0


func _partner_folgen(delta: float) -> void:
	_folgen_takt -= delta
	if _folgen_takt > 0.0:
		return
	_folgen_takt = 0.35
	if (
		Spiel.testmodus
		or Spiel.in_szene > 0
		or not is_instance_valid(C.player)
		or not E.in_room
		or Spielstand.laedt
	):
		return
	if (
		is_instance_valid(D.current_dialog)
		or not Bauplan.figur_spielbar(Zustand.abschnitt, "pixel")
	):
		return
	if Spiel.regel_wert("partner_getrennt", self) == true:
		return
	if Spiel.regel_wert("partner_bleibt", self) == true:
		return  # steht mit Absicht an seinem Platz (Pixel als Ziege auf der Troll-Brücke)
	var sn := "Max" if C.player.script_name == "Pixel" else "Pixel"
	if not has_character(sn):
		return
	var partner: PopochiuCharacter = C.get_character(sn)
	if (
		not is_instance_valid(partner)
		or partner.is_moving
		or partner.is_talking
		or C.player.is_talking
	):
		return
	if partner is CQFigur and partner.geste_laeuft:
		return  # erst zu Ende gestikulieren (Pixel steht auf)
	var abstand := partner.position.distance_to(C.player.position)
	if abstand <= FOLGEN_AB:
		return
	# Sitzt der Partner abseits des Laufbereichs (Balken, Werkbank), bleibt er dort
	var weg := get_navigation_path(partner.position, C.player.position)
	if weg.is_empty() or weg[0].distance_to(partner.position) > 4.0:
		return
	# Sitzt die aktive Figur abseits (Pixel auf der Werkbank), kommt der Partner nicht hin: er bleibt stehen,
	# statt sich an den Rand der Lauffläche zu stellen (Review 23.12., R6-FI-24)
	if weg[-1].distance_to(C.player.position) > 12.0:
		return
	# Läuft die aktive Figur gerade zu etwas neben dem Partner, kommt sie ohnehin zu ihm
	if is_instance_valid(Spiel.hingehen_ziel) and Spiel.hingehen_ziel is PopochiuClickable:
		var z: PopochiuClickable = Spiel.hingehen_ziel
		if z.to_global(z.walk_to_point).distance_to(partner.position) <= FOLGEN_AB:
			return
	var seite := -1.0 if partner.position.x < C.player.position.x else 1.0
	var ziel := partner_platz(partner, seite, partner.position, true)
	var hin := get_navigation_path(partner.position, ziel)
	if hin.is_empty() or hin[-1].distance_to(partner.position) < 6.0:
		return
	partner.walk_to(hin[-1])


## Platz neben der aktiven Figur für den Partner: zuerst auf der bevorzugten Seite, dann weiter weg
## oder auf der anderen Seite, wenn dort schon eine Figur steht (Review 21.11., GD-W2-10: Pixel stand
## im Hofkater) oder ein hohes Prop davor liegt (4.12.: in Kapitolis verdeckte der Amboss Pixel bis
## auf den Kopf). Ohne freien Platz der erste Vorschlag.
## streng (beim Nachlaufen, 30.12.2026): Der Partner bleibt nah bei der aktiven Figur und geht lieber auf
## ihre freie Seite, statt sich vor die Figur zu setzen, mit der sie gerade spricht (Ziege, Philosoph im Fass).
func partner_platz(
	partner: PopochiuCharacter, seite: float, von: Vector2, streng := false
) -> Vector2:
	var basis := C.player.position
	var erster := basis + Vector2(seite * FOLGEN_ABSTAND, 0)
	var ohne_weg := Vector2.INF  # frei, aber ohne Laufweg (Navigation beim Betreten noch nicht bereit)
	var plaetze: Array = []  # [Seite, Abstand]
	for sx in [seite, -seite]:
		for n in [1.0, 2.0, 3.0]:
			plaetze.append([sx, FOLGEN_ABSTAND * n])
	if streng:
		plaetze.sort_custom(func(a, b): return a[1] < b[1] or (a[1] == b[1] and a[0] == seite))
	for platz: Array in plaetze:
		var p := basis + Vector2(platz[0] * platz[1], 0)
		if Spiel.figur_im_weg(p, [C.player, partner]) != null or hinter_prop(p) != null:
			continue
		if streng and Spiel.verdeckt_figur(p, partner):
			continue
		var weg := get_navigation_path(von, p)
		if not weg.is_empty() and weg[-1].distance_to(p) <= 4.0:
			return p
		if ohne_weg == Vector2.INF and platz[1] == FOLGEN_ABSTAND:
			ohne_weg = p
	return ohne_weg if ohne_weg != Vector2.INF and hinter_prop(erster) != null else erster


## Sichtbares Prop, hinter dem eine Figur mit dem Fußpunkt p stünde: p liegt über der Grundlinie des
## Props und in seiner Breite (mit Rand für die halbe Figur). Flache Dinge am Boden (Bettlaken,
## Pfützen, unter 30 Pixel hoch) zählen nicht, sie verdecken höchstens die Pfoten.
func hinter_prop(p: Vector2) -> CQProp:
	for prop in get_props():
		if not prop is CQProp or not prop.visible or prop.texture == null:
			continue
		var r = prop.bauplan().get("rect")
		if not r is Array or r.size() < 4 or float(r[3]) < 30.0:
			continue
		var grund: float = prop.position.y + prop.baseline
		var breit: bool = p.x > float(r[0]) - 15.0 and p.x < float(r[0]) + float(r[2]) + 15.0
		if breit and p.y < grund and p.y > float(r[1]) + float(r[3]) * 0.3:
			return prop
	return null


## Lebendige Hintergründe (P16, Review): kleine Schleifen über gemalten Stellen. Layout „effekte“:
## {art: flackern, pos, r: [rx, ry]} Feuer, Glut, Fackeln (warmes, unruhiges Licht; mit baseline hinter
## Figuren, die davor stehen);
## {art: blasen, pos, breite} Blasen steigen und platzen (Kessel); {art: dampf, pos, breite} Dampf
## steigt auf (Fondue, Kessel); {art: glitzern, bereich: [x, y, w, h]} Lichtpunkte auf Wasser.
## {art: bild, bild, bilder, pos} gemalte Bildfolge (grafik/ambiente, Streifen aus tools/ambiente.py),
## pos ist der Fußpunkt unten in der Mitte; dazu fps (8), ablauf (schleife oder einmalig), pause
## [min, max] zwischen zwei einmaligen Läufen, orte [[x, y], …] oder bereich [x, y, w, h] für einen
## zufälligen Ort je Lauf, weg [[x, y], …] mit tempo (Pixel je Sekunde) für Tiere, Boote und Leute, die
## durchs Bild ziehen (nach links gespiegelt, hin und zurück im Wechsel mit „zurueck: true“), kreis
## [mx, my, rx, ry, sekunden] für kreisende Vögel, baseline (y für die Zeichenreihenfolge mit den
## Figuren, sonst der Fußpunkt), spiegeln, z, deckung (0 bis 1), an (nur solange das Prop
## Props/<an> zu sehen ist), wenn/sonst (nur solange die Bedingung gilt bzw. nicht gilt; Rätsel-ID,
## Schalter, „A+B“ wie bei hintergrund_nach oder „A|B“ für eins von beiden), spricht (nur solange
## die Figur mit diesem Kürzel spricht, zum Beispiel TUR), skala (Größe wie Figuren an dieser Stelle),
## start (Sekunden bis zum ersten Lauf statt zufällig; gleiche Werte laufen im Gleichschritt),
## nur (nur die ersten n Bilder des Streifens, zum Beispiel „idle“ aus einem Figurenbogen) und figur
## (nimmt das Raumlicht der Figuren an, für Figuren als Kulisse).
## Ohne eigenes Bild (Welt 4, 4.12.): „ausschnitt“ nimmt rect [x, y, w, h] aus dem Hintergrund und bewegt
## es (bewegung: wackeln, brummen, stoerung (Zeilen springen, Rauschen) oder drehen um mitte [x, y]; drehen mit radius schneidet einen Kreis aus;
## winkel in Grad, dauer je Anfall, pause [min, max] dazwischen, tempo in Umdrehungen je Sekunde),
## „regen“ lässt Tropfen im bereich fallen (farbe, dichte je Sekunde), „blinzeln“ schließt kurz ein rundes Auge
## der groesse [w, h] mit Oberkante Mitte pos in der Lidfarbe farbe, pause [min, max]. wenn/sonst/spricht gelten auch hier.
## „partikel“ (5.12.) lässt einzelne Pixel im bereich [x, y, w, h] treiben: Staub im Lichtstrahl, Sandwehen,
## Pollen. farbe, dichte (neue je Sekunde, 6), tempo [vx, vy] in Pixel je Sekunde ([3, -2]), leben [min, max]
## in Sekunden ([2, 4]), groesse (1), deckung (0.7), schwanken (Pixel seitlich, 2); Ein- und Ausblenden weich.
## „motten“ (5.12.): anzahl Pixel schwirren um pos im Radius r [rx, ry] (Lampen), farbe.
## „ausschnitt“ mit bewegung „wackeln“ nimmt frequenz (18) für langsames Pendeln (Lampe: 1,5).
## „lichtkegel“ (5.12., Thronsaal): Lichtstrahl als Vieleck punkte [[x, y], …] (die ersten zwei Punkte oben am
## Fenster), farbe, deckung (0.08), über den Figuren; alle pause [min, max] Sekunden dämpft eine Wolke ihn für
## dauer Sekunden auf wolke (0.3).
## bewegung „glanz“ (5.12., W4-B17): ein Lichtband wandert schräg über die hellen Stellen des Ausschnitts
## (tempo in Durchläufen je Sekunde mit Pause, breite in Pixeln, schwelle der Helligkeit 0 bis 1;
## dunkel 0 bis 1 färbt die hellen Stellen außerhalb des Bands bernsteinfarben: Lauflicht der Glühbirnen, 9.12.).
## Im Testmodus ohne Bewegung (Bildvergleich).
var _effekte: Array = []
var _effekt_zeit := 0.0


func _effekte_setzen() -> void:
	if (
		Engine.is_editor_hint()
		or Spiel.testmodus
		or not has_node("Props")
		or not _effekte.is_empty()
	):
		return
	for e: Dictionary in bauplan().get("effekte", []):
		if e.art == "bild":
			var sp := _bildfolge_anlegen(e)
			if sp:
				var gleich_an: bool = e.get("ablauf", "schleife") == "schleife" and not e.has("weg")
				var beginn := float(e.get("start", randf_range(0.5, 4.0)))
				# Schleifen laufen sofort; „start“ ist bei ihnen der Versatz im Takt (Sekunden), damit
				# gleiche Schleifen nebeneinander nicht im Gleichtakt winken (Friedhofshände,
				# Animationsprüfung 10.12.2026)
				var bild_anfang := beginn * float(e.get("fps", 8.0)) if gleich_an else 0.0
				_effekte.append(
					[e, sp, beginn, {bild = bild_anfang, lauf = gleich_an, t = 0.0, hin = true}]
				)
			continue
		if e.art == "ausschnitt":
			var a := _ausschnitt_anlegen(e)
			if a:
				_effekte.append([e, a, float(e.get("start", randf_range(0.5, 3.0))), {an = 0.0}])
			continue
		var n := Node2D.new()
		n.z_index = 2
		get_node("Props").add_child(n)
		if e.art == "blinzeln":
			# Das Lid ist der Augenausschnitt aus dem Hintergrund: innerhalb des runden Umrisses färbt sich
			# das Auge von oben her in der Lidfarbe, der Umriss bleibt (das Auge bleibt rund)
			var bg = get_node_or_null("Props/Background")
			if bg == null or bg.get("texture") == null:
				continue
			var lid := Sprite2D.new()
			lid.texture = bg.texture
			lid.region_enabled = true
			var x0: float = e.pos[0] - e.groesse[0] / 2.0
			lid.region_rect = Rect2(x0, e.pos[1], e.groesse[0], e.groesse[1])
			lid.centered = false
			lid.position = Vector2(x0, e.pos[1])
			lid.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
			var mat := ShaderMaterial.new()
			var sh := Shader.new()
			sh.code = (
				"shader_type canvas_item;\nuniform vec4 lid : source_color; uniform float zu = 0.0;\n"
				+ "uniform float y0; uniform float h; uniform vec2 tex; uniform vec2 mitte; uniform float radius;\n"
				+ "void fragment() { COLOR = texture(TEXTURE, UV); vec2 p = UV * tex; float y = (p.y - y0) / h;\n"
				+ "if (length(p - mitte) < radius && y < zu) { COLOR.rgb = lid.rgb; } }"
			)
			mat.shader = sh
			mat.set_shader_parameter("lid", Color(String(e.get("farbe", "#a39684"))))
			mat.set_shader_parameter("y0", float(e.pos[1]))
			mat.set_shader_parameter("h", float(e.groesse[1]))
			mat.set_shader_parameter("tex", Vector2(bg.texture.get_size()))
			mat.set_shader_parameter("mitte", Vector2(e.pos[0], e.pos[1] + e.groesse[1] / 2.0))
			mat.set_shader_parameter("radius", minf(e.groesse[0], e.groesse[1]) / 2.0 - 1.5)
			lid.material = mat
			n.add_child(lid)
		if e.art == "motten":
			n.position = Vector2(e.pos[0], e.pos[1])
			for k in int(e.get("anzahl", 3)):
				var m := Polygon2D.new()
				m.polygon = PackedVector2Array(
					[Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 1)]
				)
				m.color = Color(String(e.get("farbe", "#f2ece4")), 0.9)
				m.set_meta(
					"phase", Vector3(randf() * TAU, randf_range(1.3, 2.6), randf_range(1.7, 3.1))
				)
				n.add_child(m)
		if e.art == "flackern":
			n.position = Vector2(e.pos[0], e.pos[1])
			n.z_index = int(e.get("z", 2))  # z 0: hinter den Figuren (Ofenfenster der Orakel-Küche)
			if e.has("baseline"):
				# liegt über dem gemalten Feuer, aber hinter Figuren, die davor stehen (sonst leuchtet das Oval auf Max)
				var h := Node2D.new()
				h.position.y = float(e.baseline)
				get_node("Props").add_child(h)
				n.reparent(h, false)
				n.position.y -= h.position.y
				n.z_index = 0
			for k in 2:
				var p := Polygon2D.new()
				var punkte := PackedVector2Array()
				var f := 1.0 - k * 0.45
				for j in 18:
					var w := TAU * j / 18.0
					punkte.append(Vector2(cos(w) * float(e.r[0]) * f, sin(w) * float(e.r[1]) * f))
				p.polygon = punkte
				p.color = Color(String(e.get("farbe", "#ffb347")), 0.16 + k * 0.12)
				var mat := CanvasItemMaterial.new()
				mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
				p.material = mat
				n.add_child(p)
		if e.art == "lichtkegel":
			# Mondlicht durchs Fenster (Thronsaal, P16): zwei Lagen, innen heller, additiv; liegt über den
			# Figuren (z 60), wer im Strahl steht, wird leicht bläulich
			n.z_index = int(e.get("z", 60))
			var aussen: Array = e.punkte
			var oben := Vector2(
				(aussen[0][0] + aussen[1][0]) / 2.0, (aussen[0][1] + aussen[1][1]) / 2.0
			)
			for k in 2:
				var p := Polygon2D.new()
				var punkte := PackedVector2Array()
				for q in aussen:
					var v := Vector2(float(q[0]), float(q[1]))
					punkte.append(v if k == 0 else oben + (v - oben) * Vector2(0.6, 1.0))
				p.polygon = punkte
				p.color = Color(
					String(e.get("farbe", "#8fb4ff")), float(e.get("deckung", 0.08)) * (1.0 + k)
				)
				var mat := CanvasItemMaterial.new()
				mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
				p.material = mat
				n.add_child(p)
		_effekte.append([e, n, float(e.get("start", randf_range(4.0, 10.0)))])


func _effekte_bewegen(delta: float) -> void:
	_effekt_zeit += delta
	for eintrag in _effekte:
		var e: Dictionary = eintrag[0]
		var n: Node2D = eintrag[1]
		if not is_instance_valid(n):
			continue
		eintrag[2] -= delta
		if (
			(e.has("wenn") and not _bedingung_erfuellt(String(e.wenn)))
			or (e.has("sonst") and _bedingung_erfuellt(String(e.sonst)))
		):
			if e.art != "bild":
				n.visible = false
				continue
		elif e.art != "bild":
			n.visible = true
		match e.art:
			"bild":
				_bildfolge_bewegen(e, n as Sprite2D, eintrag, delta)
			"ausschnitt":
				_ausschnitt_bewegen(e, n as Sprite2D, eintrag, delta)
			"regen":
				# Rest der Zeit mitnehmen: bei hoher Dichte fallen mehrere Tropfen je Bild, sonst
				# gab es höchstens einen Tropfen je Bild (60 je Sekunde), egal wie dicht (10.12.2026)
				var abstand := 1.0 / maxf(float(e.get("dichte", 30.0)), 0.1)
				var b: Array = e.bereich
				var neue := 0
				while eintrag[2] <= 0.0 and neue < 20:
					eintrag[2] += abstand
					neue += 1
				if eintrag[2] <= 0.0:
					eintrag[2] = abstand  # nach einer langen Pause nicht nachholen
				for _i in neue:
					# Polygon2D statt Line2D: die Linie mit 1 px Breite zeichnete der Renderer nicht (9.12.:
					# im Spiel nachgemessen, auch der Regen in der Savanne war nie zu sehen)
					var tropfen := Polygon2D.new()
					tropfen.polygon = PackedVector2Array(
						[
							Vector2(0, 0),
							Vector2(1, 0),
							Vector2(1, 2),
							Vector2(0, 4),
							Vector2(-1, 4),
							Vector2(-1, 2)
						]
					)
					tropfen.color = Color(String(e.get("farbe", "#c8d4e8")), 0.8)
					tropfen.position = Vector2(randf_range(b[0], b[0] + b[2]), b[1])
					n.add_child(tropfen)
					var t := tropfen.create_tween()
					var fall: float = randf_range(0.8, 1.0) * float(b[3])
					t.tween_property(
						tropfen,
						"position",
						tropfen.position + Vector2(-fall * 0.12, fall),
						fall / 160.0
					)
					t.tween_callback(tropfen.queue_free)
			"blinzeln":
				if eintrag[2] <= 0.0:
					var pz: Array = e.get("pause", [2.5, 6.0])
					eintrag[2] = randf_range(pz[0], pz[1])
					if n.get_child_count() == 0:
						continue
					var mat := (n.get_child(0) as Sprite2D).material as ShaderMaterial
					var setzen := func(f: float) -> void: mat.set_shader_parameter("zu", f)
					var t := n.create_tween()
					t.tween_method(setzen, 0.0, 1.05, 0.08)
					t.tween_interval(0.08)
					t.tween_method(setzen, 1.05, 0.0, 0.1)
			"flackern":
				if eintrag[2] <= 0.0:
					eintrag[2] = randf_range(0.06, 0.16)
					n.modulate.a = randf_range(0.45, 1.0)
					n.scale = Vector2.ONE * randf_range(0.9, 1.1)
			"blasen", "dampf":
				if eintrag[2] <= 0.0:
					var blase: bool = e.art == "blasen"
					eintrag[2] = randf_range(0.25, 0.6) if blase else randf_range(0.5, 0.9)
					var p := Polygon2D.new()
					var r := randf_range(1.0, 2.0) if blase else randf_range(4.0, 7.0)
					var punkte := PackedVector2Array()
					for j in 10:
						var w := TAU * j / 10.0
						punkte.append(Vector2(cos(w) * r, sin(w) * r * 0.8))
					p.polygon = punkte
					p.color = Color(
						String(e.get("farbe", "#b6f2a0" if blase else "#f2ece4")),
						0.85 if blase else 0.28
					)
					p.position = Vector2(
						e.pos[0] + randf_range(-0.5, 0.5) * float(e.get("breite", 20)), e.pos[1]
					)
					n.add_child(p)
					var t := p.create_tween().set_parallel()
					var hoch := 8.0 if blase else 26.0
					t.tween_property(p, "position:y", p.position.y - hoch, 0.7 if blase else 1.8)
					t.tween_property(p, "modulate:a", 0.0, 0.7 if blase else 1.8).set_ease(
						Tween.EASE_IN
					)
					if not blase:
						t.tween_property(p, "scale", Vector2(1.8, 1.8), 1.8)
					t.chain().tween_callback(p.queue_free)
			"partikel":
				if eintrag[2] <= 0.0:
					eintrag[2] = 1.0 / float(e.get("dichte", 6.0))
					var b: Array = e.bereich
					var g := float(e.get("groesse", 1))
					var p := Polygon2D.new()
					p.polygon = PackedVector2Array(
						[Vector2(0, 0), Vector2(g, 0), Vector2(g, g), Vector2(0, g)]
					)
					p.color = Color(String(e.get("farbe", "#fff4d6")), float(e.get("deckung", 0.7)))
					p.position = (
						Vector2(randf_range(b[0], b[0] + b[2]), randf_range(b[1], b[1] + b[3]))
						. round()
					)
					p.modulate.a = 0.0
					n.add_child(p)
					var lz: Array = e.get("leben", [2.0, 4.0])
					var leben := randf_range(lz[0], lz[1])
					var v: Array = e.get("tempo", [3.0, -2.0])
					var ziel := (
						p.position
						+ Vector2(v[0], v[1]) * leben
						+ Vector2(randf_range(-1.0, 1.0) * float(e.get("schwanken", 2.0)), 0.0)
					)
					var t := p.create_tween()
					t.tween_property(p, "position", ziel, leben)
					t.parallel().tween_property(p, "modulate:a", 1.0, leben * 0.3)
					t.parallel().tween_property(p, "modulate:a", 0.0, leben * 0.4).set_delay(
						leben * 0.6
					)
					t.tween_callback(p.queue_free)
			"lichtkegel":
				# Ab und zu zieht eine Wolke vor den Mond: der Strahl wird schwächer und kommt wieder
				if eintrag[2] <= 0.0:
					var pz: Array = e.get("pause", [8.0, 20.0])
					var dauer := float(e.get("dauer", 3.0))
					eintrag[2] = randf_range(pz[0], pz[1]) + dauer
					var t := n.create_tween()
					t.tween_property(n, "modulate:a", float(e.get("wolke", 0.3)), dauer * 0.35)
					t.tween_interval(dauer * 0.3)
					t.tween_property(n, "modulate:a", 1.0, dauer * 0.35)
			"motten":
				var r: Array = e.get("r", [6, 4])
				for m in n.get_children():
					var ph: Vector3 = m.get_meta("phase")
					m.position = (
						Vector2(
							cos(_effekt_zeit * ph.y + ph.x) * float(r[0]),
							sin(_effekt_zeit * ph.z + ph.x * 1.7) * float(r[1])
						)
						. round()
					)
			"glitzern":
				if eintrag[2] <= 0.0:
					eintrag[2] = randf_range(0.08, 0.2)
					var b: Array = e.bereich
					var p := Polygon2D.new()
					p.polygon = PackedVector2Array(
						[Vector2(0, 0), Vector2(2, 0), Vector2(2, 1), Vector2(0, 1)]
					)
					p.color = Color(1, 1, 1, 0.75)
					p.position = Vector2(
						randf_range(b[0], b[0] + b[2]), randf_range(b[1], b[1] + b[3])
					)
					n.add_child(p)
					var t := p.create_tween()
					t.tween_property(p, "position:x", p.position.x + 3.0, 0.5)
					t.parallel().tween_property(p, "modulate:a", 0.0, 0.5)
					t.tween_callback(p.queue_free)


## Teil des Hintergrunds als eigenes Bild, das sich bewegt (Kiste wackelt, Rad dreht, Presse brummt).
func _ausschnitt_anlegen(e: Dictionary) -> Sprite2D:
	var bg = get_node_or_null("Props/Background")
	if bg == null or bg.get("texture") == null:
		return null
	var r: Array = e.rect
	var mitte: Array = e.get("mitte", [r[0] + r[2] / 2.0, r[1] + r[3] / 2.0])
	var sp := Sprite2D.new()
	sp.texture = bg.texture
	sp.region_enabled = true
	sp.region_rect = Rect2(r[0], r[1], r[2], r[3])
	sp.centered = false
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.position = Vector2(mitte[0], mitte[1])
	sp.offset = Vector2(r[0] - mitte[0], r[1] - mitte[1])
	sp.z_index = int(e.get("z", 0))
	if e.has("radius"):
		var mat := ShaderMaterial.new()
		var sh := Shader.new()
		# UV läuft über das ganze Hintergrundbild, nicht nur über den Ausschnitt
		sh.code = (
			"shader_type canvas_item;\nuniform vec2 groesse; uniform vec2 mitte; uniform float radius;\n"
			+ "void fragment() { COLOR = texture(TEXTURE, UV); "
			+ "if (length(UV * groesse - mitte) > radius) { COLOR.a = 0.0; } }"
		)
		mat.shader = sh
		mat.set_shader_parameter(
			"groesse", Vector2(bg.texture.get_width(), bg.texture.get_height())
		)
		mat.set_shader_parameter("mitte", Vector2(mitte[0], mitte[1]))
		mat.set_shader_parameter("radius", float(e.radius))
		sp.material = mat
	elif e.get("bewegung", "") == "stoerung":
		# Bildstörung im Ausschnitt: Zeilen springen seitlich, Rauschen darüber (Geisterbilder im Rauschen)
		var mat := ShaderMaterial.new()
		var sh := Shader.new()
		sh.code = (
			"shader_type canvas_item;\nuniform vec2 tex; uniform vec4 rect; uniform float staerke = 0.0;\n"
			+ "float z(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }\n"
			+ "void fragment() { vec2 p = UV * tex; float t = floor(TIME * 15.0);\n"
			+ "float ruck = (z(vec2(floor(p.y / 2.0), t)) - 0.5) * 8.0 * staerke;\n"
			+ "COLOR = texture(TEXTURE, (p + vec2(ruck, 0.0)) / tex);\n"
			+ "COLOR.rgb = mix(COLOR.rgb, vec3(z(floor(p) + t)), 0.15 * staerke);\n"
			+ "float rand = min(min(p.x - rect.x, rect.x + rect.z - p.x), min(p.y - rect.y, rect.y + rect.w - p.y));\n"
			+ "COLOR.a *= staerke * clamp(rand / 10.0, 0.0, 1.0); }"
		)
		mat.shader = sh
		mat.set_shader_parameter("tex", Vector2(bg.texture.get_size()))
		mat.set_shader_parameter("rect", Vector4(r[0], r[1], r[2], r[3]))
		sp.material = mat
	elif e.get("bewegung", "") == "glanz":
		# Lichtband wandert schräg über die hellen Stellen (Podest dreht, W4-B17); Stufen statt weicher Kante
		var mat := ShaderMaterial.new()
		var sh := Shader.new()
		sh.code = (
			"shader_type canvas_item;\nuniform vec2 tex; uniform vec4 rect; uniform float tempo = 0.25;\n"
			+ "uniform float breite = 8.0; uniform float schwelle = 0.45; uniform float dunkel = 0.0;\n"
			+ "void fragment() { vec2 p = floor(UV * tex); COLOR = texture(TEXTURE, UV);\n"
			+ "float s = fract(TIME * tempo) * 2.5; float bx = rect.x - breite + s * (rect.z + 2.0 * breite);\n"
			+ "float d = abs(p.x - bx + (p.y - rect.y) * 0.5);\n"
			+ "float band = d < breite * 0.4 ? 1.0 : (d < breite ? 0.45 : 0.0);\n"
			+ "float hell = step(schwelle, dot(COLOR.rgb, vec3(0.3, 0.59, 0.11)));\n"
			+ "COLOR.rgb = mix(COLOR.rgb, vec3(1.0, 0.97, 0.85), band * hell * 0.45);\n"
			+ "COLOR.rgb *= mix(vec3(1.0), vec3(1.0, 0.78, 0.42), dunkel * hell * (1.0 - band)); }"
		)
		mat.shader = sh
		mat.set_shader_parameter("tex", Vector2(bg.texture.get_size()))
		mat.set_shader_parameter("rect", Vector4(r[0], r[1], r[2], r[3]))
		mat.set_shader_parameter("tempo", float(e.get("tempo", 0.25)))
		mat.set_shader_parameter("breite", float(e.get("breite", 8.0)))
		mat.set_shader_parameter("schwelle", float(e.get("schwelle", 0.45)))
		mat.set_shader_parameter("dunkel", float(e.get("dunkel", 0.0)))
		sp.material = mat
	get_node("Props").add_child(sp)
	return sp


func _ausschnitt_bewegen(e: Dictionary, sp: Sprite2D, eintrag: Array, delta: float) -> void:
	var z: Dictionary = eintrag[3]
	var mitte: Array = e.get("mitte", [e.rect[0] + e.rect[2] / 2.0, e.rect[1] + e.rect[3] / 2.0])
	var ruhe := Vector2(mitte[0], mitte[1])
	var laeuft := true
	if e.has("spricht"):
		laeuft = Spiel.spricht == String(e.spricht)
	elif e.has("pause"):
		if z.an <= 0.0:
			if sp.material and e.get("bewegung", "") == "stoerung":
				(sp.material as ShaderMaterial).set_shader_parameter("staerke", 0.0)
			sp.position = ruhe
			sp.rotation = 0.0 if e.get("bewegung", "") != "drehen" else sp.rotation
			if eintrag[2] > 0.0:
				return
			var pz: Array = e.pause
			eintrag[2] = randf_range(pz[0], pz[1])
			z.an = float(e.get("dauer", 1.0))
		z.an -= delta
	if not laeuft:
		sp.position = ruhe
		if e.get("bewegung", "") != "drehen":
			sp.rotation = 0.0
		return
	var w := deg_to_rad(float(e.get("winkel", 3.0)))
	match String(e.get("bewegung", "wackeln")):
		"wackeln":
			sp.rotation = sin(_effekt_zeit * float(e.get("frequenz", 18.0))) * w
			sp.position = ruhe
		"brummen":
			sp.position = (
				ruhe
				+ Vector2(randi_range(-1, 1), randi_range(-1, 1) if e.get("senkrecht", true) else 0)
			)
		"drehen":
			sp.rotation += TAU * float(e.get("tempo", 0.5)) * delta
		"glanz":
			pass  # läuft im Shader über TIME
		"stoerung":
			var st := 1.0 if CQEffekte.flackern_erlaubt() else 0.4
			(sp.material as ShaderMaterial).set_shader_parameter(
				"staerke", st * clampf(z.an * 3.0, 0.0, 1.0)
			)


func _bildfolge_anlegen(e: Dictionary) -> Sprite2D:
	if not ResourceLoader.exists(String(e.get("bild", ""))):
		return null
	var sp := Sprite2D.new()
	sp.texture = load(e.bild)
	sp.hframes = maxi(1, int(e.get("bilder", 1)))
	sp.centered = false
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = int(e.get("z", 0))
	sp.modulate.a = float(e.get("deckung", 1.0))
	if e.get("figur", false) and bauplan().has("licht"):
		var l := Color(String(bauplan().licht))
		sp.modulate = Color(l.r, l.g, l.b, sp.modulate.a)
	sp.flip_h = e.get("spiegeln", false)
	sp.scale = Vector2.ONE * float(e.get("skala", 1.0))  # Figuren als Kulisse in Raumgröße
	get_node("Props").add_child(sp)
	var start: Array = e.get("pos", [0, 0])
	if e.has("weg"):
		start = e.weg[0]
	elif e.has("kreis"):
		start = [e.kreis[0] + e.kreis[2], e.kreis[1]]
	_bildfolge_setzen(e, sp, Vector2(start[0], start[1]))
	# Einmalige Abläufe und Wege zeigen sich erst beim ersten Lauf
	sp.visible = (
		(e.get("ablauf", "schleife") == "schleife" or e.get("ruhe_sichtbar", false))
		and not e.has("weg")
	)
	return sp


## Fußpunkt setzen; die Zeichenreihenfolge (y-Sortierung in Props) folgt der Baseline.
func _bildfolge_setzen(e: Dictionary, sp: Sprite2D, fuss: Vector2) -> void:
	var w := sp.texture.get_width() / float(sp.hframes)
	var h := float(sp.texture.get_height())
	var basis := float(e.get("baseline", fuss.y))
	sp.position = Vector2(roundf(fuss.x), basis)
	sp.offset = Vector2(-roundf(w / 2.0), roundf(fuss.y - basis) - h)


func _bildfolge_bewegen(e: Dictionary, sp: Sprite2D, eintrag: Array, delta: float) -> void:
	if not is_instance_valid(sp):
		return
	var z: Dictionary = eintrag[3]
	var fps := float(e.get("fps", 8.0))
	var schleife: bool = e.get("ablauf", "schleife") == "schleife"
	if e.has("wenn") or e.has("sonst"):
		# Nur solange eine Bedingung gilt („wenn“) oder nicht gilt („sonst“): Rätsel-ID, Schalter
		# oder „A+B“ wie bei hintergrund_nach (Radiowecker klingelt erst nach dem Tausch)
		var gilt := (
			(not e.has("wenn") or _bedingung_erfuellt(String(e.wenn)))
			and (not e.has("sonst") or not _bedingung_erfuellt(String(e.sonst)))
		)
		if not gilt:
			sp.visible = false
			return
		if schleife and not e.has("weg") and not e.has("kreis"):
			sp.visible = true
	if e.has("spricht"):
		# Nur solange diese Figur spricht (Sprechanlage der Glastür redet mit, W3-B34)
		if Spiel.spricht != String(e.spricht):
			sp.visible = false
			return
		if schleife and not e.has("weg") and not e.has("kreis"):
			sp.visible = true
	if e.has("an"):
		# Nur solange ein Prop im Raum zu sehen ist (Tintenfisch im Netz, bis Max ihn nimmt)
		var ziel := get_node_or_null("Props/" + String(e.an)) as CanvasItem
		if ziel == null or not ziel.visible:
			sp.visible = false
			return
		if schleife and not e.has("weg") and not e.has("kreis"):
			sp.visible = true
	if not z.lauf:
		# Pause zwischen zwei Läufen
		if eintrag[2] > 0.0:
			return
		z.lauf = true
		z.bild = 0.0
		z.t = 0.0
		var ort = null
		if e.has("orte"):
			ort = e.orte[randi() % e.orte.size()]
		elif e.has("bereich"):
			var b: Array = e.bereich
			ort = [randf_range(b[0], b[0] + b[2]), randf_range(b[1], b[1] + b[3])]
		if ort != null:
			_bildfolge_setzen(e, sp, Vector2(ort[0], ort[1]))
		sp.visible = true
	z.bild += delta * fps
	z.t += delta
	var n: int = sp.hframes
	var fertig := false
	if e.has("weg"):
		# Weg abfahren, dabei die Bildfolge als Schleife
		var punkte: Array = e.weg if z.hin else e.weg.duplicate()
		if not z.hin:
			punkte.reverse()
		var laenge := 0.0
		for i in punkte.size() - 1:
			laenge += Vector2(punkte[i][0], punkte[i][1]).distance_to(
				Vector2(punkte[i + 1][0], punkte[i + 1][1])
			)
		var s: float = z.t * float(e.get("tempo", 20.0))
		var p := Vector2(punkte[-1][0], punkte[-1][1])
		var richtung := 1.0
		for i in punkte.size() - 1:
			var a := Vector2(punkte[i][0], punkte[i][1])
			var b := Vector2(punkte[i + 1][0], punkte[i + 1][1])
			var l := a.distance_to(b)
			if s <= l:
				p = a.lerp(b, s / maxf(l, 0.001))
				richtung = signf(b.x - a.x) if b.x != a.x else 1.0
				break
			s -= l
		_bildfolge_setzen(e, sp, p)
		sp.flip_h = (richtung < 0.0) != e.get("spiegeln", false)
		var rand := float(e.get("ausblenden", 0.0))
		var deck := float(e.get("deckung", 1.0))
		var gefahren: float = z.t * float(e.get("tempo", 20.0))
		if rand > 0.0:
			sp.modulate.a = deck * clampf(minf(gefahren, laenge - gefahren) / rand, 0.0, 1.0)
		sp.frame = int(z.bild) % n
		fertig = gefahren >= laenge
	elif e.has("kreis"):
		var k: Array = e.kreis
		var w: float = TAU * z.t / float(k[4])
		_bildfolge_setzen(e, sp, Vector2(k[0] + cos(w) * float(k[2]), k[1] + sin(w) * float(k[3])))
		sp.flip_h = sin(w) > 0.0  # Vorderseite in Flugrichtung
		sp.frame = int(z.bild) % n
	elif schleife:
		sp.frame = int(z.bild) % mini(n, int(e.get("nur", n)))
	else:
		sp.frame = mini(int(z.bild), n - 1)
		fertig = z.bild >= n
	if fertig:
		z.lauf = false
		if e.get("zurueck", false):
			z.hin = not z.hin
		if e.has("weg") or not e.get("ruhe_sichtbar", false):
			sp.visible = false
		else:
			sp.frame = 0
		var pause: Array = e.get("pause", [8, 20])
		eintrag[2] = randf_range(float(pause[0]), float(pause[1]))


## Kleiner weicher Schatten unter einem Sprite oder Prop, damit es auf dem Boden oder Tisch steht
## statt zu schweben (Sebastian, 13. November 2026). y_unten: Unterkante in lokalen Koordinaten.
func _schatten_unter(knoten: Node2D, breite: float, y_unten: float) -> void:
	if knoten.has_node("Schatten"):
		return
	var sh := Polygon2D.new()
	sh.name = "Schatten"
	var punkte := PackedVector2Array()
	var rx := maxf(breite * 0.45, 3.0)
	var ry := maxf(breite * 0.08, 1.5)
	var mx := breite / 2.0 if knoten is Sprite2D and not (knoten as Sprite2D).centered else 0.0
	for i in 16:
		var w := TAU * i / 16.0
		punkte.append(Vector2(mx + cos(w) * rx, y_unten - 1.0 + sin(w) * ry))
	sh.polygon = punkte
	sh.color = Color(0.08, 0.06, 0.1, 0.35)
	sh.show_behind_parent = true
	knoten.add_child(sh)
	knoten.move_child(sh, 0)


## Prop ein- oder ausblenden, ohne ihn zu löschen (Gegenstände, die in einem späteren Abschnitt
## längst benutzt sind, etwa Thunfischdose und Teetasse im Finale).
## Nur ausblenden: ob ein Prop sonst zu sehen ist (schon genommen?), entscheidet der übrige Zustand.
func _prop_zeigen(name: String, an: bool) -> void:
	var p := get_prop(name)
	if is_instance_valid(p) and not an:
		p.visible = false
		if "clickable" in p:
			p.clickable = false


## Was ein Bildschirm im Raum beim Ansehen zeigt (Namen aus grafik/einblendungen/, zwei = Schleife).
func senderbild_beim_ansehen(_objekt: String) -> Array:
	return []


## Nach dem Prolog sind Thunfischdose, Teetasse und Kleiderbügel benutzt (P1, P2 brauchen sie).
func prolog_vorbei() -> bool:
	return Zustand.abschnitt != "prolog" or Zustand.ist("FINALE")


## Props mit „schatten: true“ im Layout bekommen einen Kontaktschatten unter ihr Bild.
func props_schatten() -> void:
	for p in get_props():
		if not p is CQProp or not p.bauplan().get("schatten", false):
			continue
		var r: Array = p.bauplan().get("rect", [0, 0, 16, 16])
		_schatten_unter(p, float(r[2]), float(r[3]) / 2.0)


## Teile, die erst nach (oder nur vor) einem Rätsel zu sehen sind („nach: R8“, „vor: R7“).
var _bedingte_teile: Array = []
## Klickflächen mit demselben Zustand wie das Bild (Layout „nach:“/„vor:“ am Hotspot, Review 20.11.,
## W3-R03-01): Kaffeepfütze erst mit Kaffee am Boden, Datenanschluss erst bei offener Panzertür.
## Rätsel-ID oder Schalter, auch „A+B“ und „A|B“ wie bei hintergrund_nach.
var _bedingte_hotspots: Array = []
## Zweite Fassung des Hintergrunds nach einem Rätsel: Layout „hintergrund_nach: {R12: res://…}“
## (Smaugis Kammer aufgeräumt, Turmkeller mit geschlossener Tür). Statt einer Rätsel-ID geht auch
## ein Schalter (W3_SCHNEE) und mit „+“ mehreres zugleich (R13+W3_SCHNEE); die letzte zutreffende
## Fassung gilt, auch wenn sich der Schalter erst im Raum ändert.
var _hg_wechsel: Dictionary = {}
var _hg_grund := ""
## Erster Abgleich beim Betreten ohne Blende; ein späterer Wechsel blendet weich über (Tor geht auf, W4-B26)
var _hg_gesetzt := false


## „A+B“: beides gilt; „A|B“: eins von beiden (+ bindet stärker als |).
func _bedingung_erfuellt(bedingung: String) -> bool:
	for zweig in bedingung.split("|"):
		var alle := true
		for teil in zweig.split("+"):
			var erfuellt := Zustand.ist(teil) if teil.contains("_") else Zustand.geloest(teil)
			if not erfuellt:
				alle = false
				break
		if alle:
			return true
	return false


func _bedingte_anpassen() -> void:
	if not _hg_wechsel.is_empty() and has_node("Props/Background") and not _hg_grund.is_empty():
		var soll := _hg_grund
		for r: String in _hg_wechsel:
			if _bedingung_erfuellt(r):
				soll = _hg_wechsel[r]
		var bg = get_node("Props/Background")
		if bg.texture == null or bg.texture.resource_path != soll:
			if _hg_gesetzt and bg.texture != null and is_inside_tree() and not Spiel.testmodus:
				_hg_ueberblenden(bg)
			bg.texture = load(soll)
		_hg_gesetzt = true
	for b in _bedingte_hotspots:
		if is_instance_valid(b[0]):
			var sichtbar: bool = (
				(b[1].is_empty() or _bedingung_erfuellt(b[1]))
				and (b[2].is_empty() or not _bedingung_erfuellt(b[2]))
			)
			if b[0].visible != sichtbar:
				b[0].visible = sichtbar
	for b in _bedingte_teile:
		if is_instance_valid(b[0]):
			# Rätsel-ID oder Schalter wie bei den Klickflächen (Nachttisch bei Tag und Nacht, W3_NACHT)
			b[0].visible = (
				(b[1].is_empty() or _bedingung_erfuellt(b[1]))
				and (b[2].is_empty() or not _bedingung_erfuellt(b[2]))
			)


## Das alte Bild liegt kurz über dem neuen und blendet aus (0,6 s), statt hart zu springen.
func _hg_ueberblenden(bg: Node2D) -> void:
	var alt := Sprite2D.new()
	alt.texture = bg.texture
	# Genau über das neue Bild: Der Prop zeichnet es mit seinem eigenen Sprite, der Mitte und Versatz festlegt
	var vorlage := bg.get_node_or_null("Sprite2D") as Sprite2D
	alt.position = bg.position + (vorlage.position if vorlage else Vector2.ZERO)
	if vorlage:
		alt.centered = vorlage.centered
		alt.offset = vorlage.offset
	alt.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	alt.z_index = bg.z_index
	var props := get_node("Props")
	props.add_child(alt)
	props.move_child(alt, bg.get_index() + 1)
	var t := alt.create_tween()
	t.tween_property(alt, "modulate:a", 0.0, 0.6)
	t.tween_callback(alt.queue_free)


## Lebendiger Hintergrund (P16): Vögel, Windstöße usw., wenn der Bauplan „ambiente“ hat.
## Liegt über den Figuren (Vögel am Himmel, Blätter im Vordergrund).
func ambiente_starten() -> CQAmbiente:
	var da := get_node_or_null("Ambiente") as CQAmbiente
	var cfg: Dictionary = bauplan().get("ambiente", {})
	if da or cfg.is_empty() or Engine.is_editor_hint():
		return da
	cfg = cfg.duplicate()
	cfg["_hintergrund"] = bauplan().get("hintergrund", "")
	da = CQAmbiente.new(cfg)
	add_child(da)
	return da


func _im_abschnitt(ab: String) -> bool:
	return Bauplan.welten.get(ab, {}).get("raeume", []).any(func(r): return r.id == raum_id())


## Zusätzliche Ansehen-Zeilen eines Objekts (Zwischenspiel auf dem Dachboden); Räume
## überschreiben das. Die Einträge haben die Form des Bauplans ({zeile, sprecher, mal …}) und
## gewinnen bei gleichem „mal“ gegen die Zeilen des Bauplans.
func ansehen_zusatz(_objekt: String) -> Array:
	return []


func has_marker(name: String) -> bool:
	return $Markers.has_node(name)


## Ab Welt 1 (Pixel spielbar) stehen Max und Pixel immer zusammen im Raum: die nicht aktive
## Figur kommt neben die aktive, wenn sie noch nicht hier ist.
## neben_spieler: auch eine schon vorhandene Figur neben die aktive stellen (beim Betreten).
func partner_aufstellen(neben_spieler := false) -> void:
	if not Bauplan.figur_spielbar(Zustand.abschnitt, "pixel") or not is_instance_valid(C.player):
		return
	# get_character legt die Figur an, falls sie in diesem Lauf noch in keinem Raum stand
	# (Spielstand mitten in einer Welt geladen)
	var partner: PopochiuCharacter = C.get_character(
		"Max" if C.player.script_name == "Pixel" else "Pixel"
	)
	if not is_instance_valid(partner):
		return
	# Welt 3: Max in der Simulation, Pixel in der Realität (skripte/welt_3.gd)
	if Spiel.regel_wert("partner_getrennt", self) == true:
		if has_character(partner.script_name):
			Spiel.figur_hier(partner.script_name, false)
		return
	# 45 statt 20: Pixel stand Max auf den Beinen (Review Fund 24); frei von anderen Figuren (GD-W2-10)
	var seite := -1.0 if C.player.position.x > width / 2.0 else 1.0
	var pos := partner_platz(partner, seite, C.player.position)
	if not has_character(partner.script_name):
		Spiel.figur_hier(partner.script_name, true, pos)
	elif neben_spieler:
		Spiel.hinstellen(partner, pos)


## Bild, Sichtbarkeit und Positionen aus Schaltern und Werten ableiten (nie speichern).
func _zustand_anwenden() -> void:
	for h in get_hotspots():
		if h is CQAusgang:
			h.sichtbar_anpassen()
	for p in get_props():
		if p is CQProp:
			var g: String = (
				p.bauplan().get("gegenstand", "") if p.bauplan().get("gegenstand") else ""
			)
			if not g.is_empty():
				var sn := Bauplan.gegenstand_script_name(g)
				p.visible = not Zustand.ist_genommen(sn)
	var regeln = ABSCHNITT_REGELN.get(Zustand.abschnitt)
	if regeln:
		regeln.figuren_anwenden(self)
	Spiel.regel_wert("zustand_anwenden", self)  # Welt 2 ff.: Begleiter, Figuren, Props
	figuren_einrenken()
	ruhe_anwenden()


## Platz einer Figur laut Raumplan (daten/raeume/*.json, figuren[].pos), sonst Vector2.INF.
func layout_platz(sn: String) -> Vector2:
	for f in bauplan().get("figuren", []):
		if (
			f is Dictionary
			and str(f.get("script_name", "")) == sn
			and f.get("pos") is Array
			and (f.pos as Array).size() >= 2
		):
			return Vector2(float(f.pos[0]), float(f.pos[1]))
	return Vector2.INF


## AP-05: Gesprächsplatz einer Figur laut Raumplan (Layout „gespraech: {figur: [x, y]}“), solange sie
## auf ihrem Platz steht; sonst Vector2.INF (dann sucht Spiel.hinpunkt einen Platz neben ihr).
func gespraechsplatz(c: Node2D) -> Vector2:
	for f in bauplan().get("figuren", []):
		if (
			f is Dictionary
			and str(f.get("script_name", "")) == c.script_name
			and f.get("gehe") is Array
			and f.get("pos") is Array
		):
			if c.position.distance_to(Vector2(float(f.pos[0]), float(f.pos[1]))) > 12.0:
				return Vector2.INF
			return Vector2(float(f.gehe[0]), float(f.gehe[1]))
	return Vector2.INF


## AP-04: Steht eine Figur außerhalb des Raums (alter Spielstand, Lauf aus dem Bild ohne Rückweg),
## kommt sie an ihren Platz laut Raumplan; der Begleiter neben die Spielfigur.
func figuren_einrenken() -> void:
	var breite := float(width) if width > 0 else 640.0
	for c in get_characters():
		if not c is PopochiuCharacter or c == C.player:
			continue
		var p: Vector2 = c.position
		if p.x >= 0.0 and p.x <= breite and p.y >= 0.0 and p.y <= 380.0:
			continue
		var platz := layout_platz(c.script_name)
		if (
			platz == Vector2.INF
			and is_instance_valid(C.player)
			and c.script_name in ["Max", "Pixel"]
		):
			var x := C.player.position.x + (-45.0 if C.player.position.x > breite / 2.0 else 45.0)
			platz = Vector2(x, C.player.position.y)
		if platz != Vector2.INF:
			Spiel.hinstellen(c, platz)


## Ruhe-Schleifen aus CQGestenEinsatz.RUHE (Humbert poliert, Grimmzahn protestiert, solange R10
## offen ist): idle_animation der Figur, solange die Bedingung gilt; danach wieder „idle“. Nur
## Figuren mit Eintrag; was ein Raum selbst setzt (Pixel schläft), bleibt unberührt. Im Testmodus
## nicht (feste Bilder für den Bildvergleich).
func ruhe_anwenden() -> void:
	if Engine.is_editor_hint() or Spiel.testmodus:
		return
	for c in get_characters():
		if not c is CQFigur or not c.has_method("objekt_id"):
			continue
		var soll := CQGestenEinsatz.ruhe_fuer(c.objekt_id(), raum_id())
		if soll.is_empty() or not c.hat_animation(soll) or c == C.player:  # die gesteuerte Figur ruht nicht
			soll = ""
		var vorher: String = c.get_meta("ruhe_geste", "")
		if soll == vorher:
			continue
		if not soll.is_empty():
			c.idle_animation = soll
			c.set_meta("ruhe_geste", soll)
		else:
			if c.idle_animation == vorher:
				c.idle_animation = "idle"
			c.remove_meta("ruhe_geste")
		if not c.is_talking and not c.is_moving:
			c._play_idle()


## Zufällige Warte-Gesten aus CQGestenEinsatz.WARTEN. Je Figur ein eigener Abstand; gezählt wird nur,
## solange nichts los ist: keine Szene, kein Gespräch, niemand redet, und frühestens
## CQGestenEinsatz.NACH_SATZ Sekunden nach dem letzten Satz (dieselben Sperren wie Opas Umhergehen
## im Dachboden). Höchstens eine Figur im Raum gestikuliert gleichzeitig. Im Testmodus nie.
var _warte_rest := {}
var _seit_satz := 0.0


func _warte_gesten(delta: float) -> void:
	if Spiel.testmodus or not is_instance_valid(C.player):
		return
	var redet := false
	var laeuft := false
	for c in get_characters():
		if c.is_talking:
			redet = true
		if c is CQFigur and c.geste_laeuft:
			laeuft = true
	_seit_satz = 0.0 if redet else _seit_satz + delta
	if (
		redet
		or laeuft
		or not E.in_room
		or E.playing_queue
		or Spiel.in_szene > 0
		or is_instance_valid(D.current_dialog)
		or E.cutscene_skipped
		or _seit_satz < CQGestenEinsatz.NACH_SATZ
	):
		return
	for c in get_characters():
		if (
			not c is CQFigur
			or not c.visible
			or not c.is_inside_tree()
			or not c.has_method("objekt_id")
		):
			continue
		var e := CQGestenEinsatz.warten_fuer(c.objekt_id(), raum_id())
		if e.is_empty():
			_warte_rest.erase(c.script_name)
			continue
		var abstand: Array = e.get("abstand", CQGestenEinsatz.ABSTAND)
		if not _warte_rest.has(c.script_name):
			_warte_rest[c.script_name] = randf_range(abstand[0], abstand[1])
			continue
		_warte_rest[c.script_name] -= delta
		if _warte_rest[c.script_name] > 0.0:
			continue
		if c.is_moving or c.is_talking:
			continue
		if c == C.player and Spiel.ruhe_zeit() < float(e.get("spieler_ruhe", 0.0)):
			continue  # die Spielfigur wartet, bis der Spieler eine Weile nichts tut
		if c.has_method("warte_geste_erlaubt") and not c.warte_geste_erlaubt():
			continue
		if c.idle_animation == "sitzen":
			continue  # eine sitzende Figur macht keine Stehgesten (Zappmann auf dem Sofa, 9.12.)
		_warte_rest[c.script_name] = randf_range(abstand[0], abstand[1])
		# Einträge sind Namen oder Folgen (Array: mehrere Gesten nacheinander, CQFigur.warte_folge)
		var namen: Array = e.gesten.filter(func(g): return CQGestenEinsatz.folge_da(c, g))
		if namen.is_empty():
			continue
		var g = namen.pick_random()
		if g is Array:
			c.warte_folge(g)
		else:
			c.warte_geste(g, randf_range(e.halten[0], e.halten[1]) if e.has("halten") else -1.0)
		return


## Vor dem Einblenden (Figuren stellen). erster_besuch: Raum zum ersten Mal betreten.
func _raum_betreten(_erster_besuch: bool) -> void:
	pass


## Nach dem Einblenden: Szenen beim Betreten.
func _nach_uebergang() -> void:
	pass


## Nach dem Laden eines Spielstands.
func _nach_laden() -> void:
	pass
