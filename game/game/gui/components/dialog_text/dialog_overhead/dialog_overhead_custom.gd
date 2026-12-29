extends "dialog_overhead.gd"
## Sprechblase über der Figur. Mit der Farbenblind-Hilfe (Optionen, Barrierefreiheit) steht der
## Name der Figur vor dem Text: Wer spricht, zeigt sonst nur die Farbe der Schrift. Der Verlauf
## nennt den Namen ohnehin und bekommt den Text deshalb unverändert (Popochiu.add_history).


func _show_dialogue(chr: PopochiuCharacter, msg := "") -> void:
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
	var frei := links >= PORTRAETS_BIS and links + rich_text_label.size.x <= PFOTE_AB
	frei = frei and target_position.y >= KOPF_FREI
	var oben := OBEN_FREI if frei else OBEN_MIN
	if rich_text_label.position.y < oben:
		rich_text_label.position.y = minf(
			oben, maxf(limit_margin, _y_limit - limit_margin - rich_text_label.size.y)
		)
	hintergrund_anwenden()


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
