extends "dialog_overhead.gd"
## Sprechblase über der Figur. Mit der Farbenblind-Hilfe (Optionen, Barrierefreiheit) steht der
## Name der Figur vor dem Text: Wer spricht, zeigt sonst nur die Farbe der Schrift. Der Verlauf
## nennt den Namen ohnehin und bekommt den Text deshalb unverändert (Popochiu.add_history).

var _sprecher: PopochiuCharacter = null


func _show_dialogue(chr: PopochiuCharacter, msg := "") -> void:
	_sprecher = chr
	super(chr, CQEffekte.mit_sprecher(tr(chr.description), msg))


## Oben stehen die Porträts von Max und Pixel: Eine Blase beginnt nie höher als OBEN_MIN, sonst
## sind die ersten Wörter verdeckt (Review Prolog und Welt 1, Fund 10). Das gilt nur, wo wirklich etwas
## steht: links die Porträts, rechts die Pfote. In der Mitte darf der Text höher, sonst liegt er
## bei weit oben stehenden Figuren auf dem Gesicht (Runde 9, B41). Ragt die Figur selbst bis an den oberen
## Rand (Smaugi, Fledermann), läge er gerade dort auf dem Gesicht: Dann bleibt es bei OBEN_MIN.
const OBEN_MIN := 48.0
const OBEN_FREI := 4.0
const PORTRAETS_BIS := 110.0
const PFOTE_AB := 590.0
const KOPF_FREI := 20.0  # so weit unter dem oberen Rand muss der Kopf mindestens anfangen


func _modify_size(msg: String, target_position: Vector2) -> void:
	await super(msg, target_position)
	var links := rich_text_label.position.x
	var frei: bool = (
		not Spiel.hud.visible  # im Minispiel sind Porträts und Pfote weg
		or (links >= PORTRAETS_BIS and links + rich_text_label.size.x <= PFOTE_AB)
	)
	frei = frei and target_position.y >= KOPF_FREI
	var oben := OBEN_FREI if frei else OBEN_MIN
	if rich_text_label.position.y < oben:
		rich_text_label.position.y = minf(
			oben, maxf(limit_margin, _y_limit - limit_margin - rich_text_label.size.y)
		)
	_gesichtern_ausweichen(oben)
	hintergrund_anwenden()


## Pixel steht niedrig: Sein Satz lag oft quer über dem Gesicht von Max, der danebensteht (30.12.2026). Deckt
## der Text Köpfe im Raum zu, rückt er dorthin, wo er am wenigsten Gesicht verdeckt: höher, höchstens AUSWEICHEN,
## oder ein Stück zur Seite, höchstens SEITWAERTS; ganz oben auch zur Mitte, damit er zwischen Porträts und Pfote
## passt. Sitzt der Sprecher selbst ganz oben (Pixel auf dem Dachbalken), darf der Satz auch unter ihm stehen.
## Legt der Raum die Höhe selbst fest (text_unter), bleibt er stehen.
const AUSWEICHEN := 140.0
const SEITWAERTS := 70.0
const RAND := 4.0
const SITZT_OBEN := 130.0  # Füße des Sprechers höher als das: Platz unter ihm ist erlaubt


func _gesichtern_ausweichen(oben: float) -> void:
	if R.current == null or not is_instance_valid(_sprecher) or _sprecher.has_meta("text_unter"):
		return
	var koepfe: Array[Rect2] = []
	for c in R.current.get_characters():
		if c is CQFigur:
			var kopf: Rect2 = c.kopf_auf_dem_schirm()
			if kopf.has_area():
				koepfe.append(kopf.grow(-1.0))
	var hier := rich_text_label.position
	var gross := rich_text_label.size
	var hoehen: Array[float] = [hier.y]
	var spalten: Array[float] = [hier.x]
	for kopf in koepfe:
		hoehen.append(clampf(kopf.position.y - gross.y - 1.0, minf(oben, hier.y), hier.y))
		for x: float in [kopf.position.x - gross.x - 1.0, kopf.end.x + 1.0]:
			if absf(x - hier.x) <= SEITWAERTS and x >= RAND and x + gross.x <= 640.0 - RAND:
				spalten.append(x)
	var fuesse := _sprecher.get_global_transform_with_canvas().origin.y
	if fuesse <= SITZT_OBEN:
		hoehen.append(fuesse + 6.0)
	var plaetze: Array[Vector2] = []
	for y in hoehen:
		for x in spalten:
			if y >= OBEN_MIN or x == hier.x or (x >= PORTRAETS_BIS and x + gross.x <= PFOTE_AB):
				plaetze.append(Vector2(x, y))
	if gross.x <= PFOTE_AB - PORTRAETS_BIS:
		var x := clampf(hier.x, PORTRAETS_BIS, PFOTE_AB - gross.x)
		plaetze.append(Vector2(x, minf(OBEN_FREI, hier.y)))
	var beste := INF
	for platz in plaetze:
		if hier.y - platz.y > AUSWEICHEN:
			continue
		var last := hier.distance_to(platz) * 0.6
		for kopf in koepfe:
			last += kopf.intersection(Rect2(platz, gross).grow(-2.0)).get_area()
		if last < beste:
			beste = last
			rich_text_label.position = platz


## Optionen, Barrierefreiheit: „Hintergrund der Sprechblasen“ legt einen dunklen Kasten hinter den
## Text (Deckkraft 0 bis 100, 0 = keiner). Steam zählt das zu „Subtitle Options“
## (docs/steam-seite.md). Der Kasten ragt über den Text hinaus (expand_margin), damit Größe und
## Umbruch der Blase gleich bleiben.
const HINTERGRUND_FARBE := Color("181425")
const HINTERGRUND_RAND := 3.0


func hintergrund_anwenden() -> void:
	var deckkraft := clampf(float(Einstellungen.wert("blasen_hintergrund")) / 100.0, 0.0, 1.0)
	if deckkraft <= 0.0:
		rich_text_label.remove_theme_stylebox_override("normal")
		return
	var kasten := StyleBoxFlat.new()
	kasten.bg_color = Color(HINTERGRUND_FARBE, deckkraft)
	kasten.set_expand_margin_all(HINTERGRUND_RAND)
	kasten.set_corner_radius_all(2)
	rich_text_label.add_theme_stylebox_override("normal", kasten)


## Review 21.11., R5-P-08: Ein Klick während eines Zurufs schaltete nur den Text weiter; der Klick
## auf das Objekt ging verloren. Jetzt schließt der Klick den Zuruf und geht an den Raum weiter.
func _input(event: InputEvent) -> void:
	if (
		Spiel.zuruf_laeuft
		and modulate.a != 0.0
		and PopochiuUtils.get_click_button_index(event) in [MOUSE_BUTTON_LEFT, MOUSE_BUTTON_RIGHT]
	):
		Spiel.zuruf_abbrechen()
		disappear()
		return
	super(event)


## „Text weiter: automatisch“ schloss die Blase 3 s nach dem letzten Buchstaben und schnitt damit jede längere
## Aufnahme ab; Gesten am Satzende („… Moment.“) kamen nie. Jetzt endet erst die Stimme (30.12.2026).
## Im Zeitraffer der Tests nicht: Die Stimme läuft dort in echter Zeit weiter.
func _continue(forced_continue := false) -> void:
	var zeile := Klang.stimme_schluessel
	var warten: bool = E.settings.auto_continue_text and Engine.time_scale <= 1.0
	if not forced_continue and not Spiel.testmodus and warten:
		while not is_inf(Klang.stimme_rest(zeile)) and modulate.a > 0.0:
			await get_tree().process_frame
		if zeile != Klang.stimme_schluessel or modulate.a <= 0.0:
			return  # inzwischen weitergeklickt
	super(forced_continue)
