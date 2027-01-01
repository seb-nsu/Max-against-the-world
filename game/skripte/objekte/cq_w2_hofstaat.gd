class_name CQW2Hofstaat
extends RefCounted
## Ende des Katzenduells im Thronsaal (W2_DUEL_NAR_0280): Der Hofstaat verneigt sich vor Pixel, der Hofkater zählt nach.
## Sobek verbeugt sich laut Gestentabelle. Erst sind Schreiber und Sobek links zu sehen, dann fährt die Kamera zum
## Thron, und der Fächerwedler verneigt sich dort (1.1.2027, vorher geschah das außerhalb des Bildes).

## Bildmitte, bei der Hofkater (770) und Fächerwedler (1112) beide zu sehen sind
const THRON_BLICK := 870.0
## So lange verneigen sich Sobek und der Schreiber.
const LINKS_DAUER := 3.0

static var _wedler_fertig := false


static func verneigt_sich() -> void:
	if CQFigur.gesten_aus():
		return
	_wedler_fertig = false
	_verneigen("Schreiber")
	await R.get_tree().create_timer(LINKS_DAUER).timeout
	await _wedler()


## „Der Hofkater zählt nach. Dreimal.“: Die Kamera ist schon bei ihm, der Schwanz zuckt (30.12.2026: vorher stand
## der Satz über dem leeren linken Saal).
static func kater_zaehlt() -> void:
	if CQFigur.gesten_aus() or not R.current.has_character("Hofkater"):
		return
	await _wedler()  # wer den ersten Satz schnell wegklickt, sieht die Verbeugung hier
	await Spiel.kamera_zu(THRON_BLICK, 40.0)
	(C.get_character("Hofkater") as CQFigur).geste("schwanz_zucken", false)


static func _wedler() -> void:
	if _wedler_fertig or CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return
	if not R.current.has_character("Faecherwedler"):
		return
	_wedler_fertig = true
	await Spiel.kamera_zu(THRON_BLICK, 40.0)
	_verneigen("Faecherwedler")


static func _verneigen(wer: String) -> void:
	if not is_instance_valid(R.current) or not R.current.has_character(wer):
		return
	var f := C.get_character(wer) as CQFigur
	if f and f.hat_animation("verneigen"):
		f.geste("verneigen", false)
