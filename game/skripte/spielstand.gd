extends Node
## Autoload „Spielstand“: Speicherplätze nach 05-spielsysteme.md, Speichern.
##
## | Art             | Wann                                  | Plätze                        |
## | Autospeicher    | jeder Raumwechsel, gelöstes Rätsel    | 3, der älteste wird ersetzt   |
## | Schnellspeicher | F6, Laden mit F9                      | 1                             |
## | Manuell         | Pausemenü                             | 12                            |
##
## Während einer Zwischensequenz, eines Gesprächs oder eines Minispiels wird der Wunsch gemerkt
## und direkt danach gespeichert. Die Dateien schreibt CQSaveLoad (user://saves/*.json).

signal gespeichert(slot: int)
signal geladen(slot: int)
signal geloescht(slot: int)

var saveload := CQSaveLoad.new()
## Gemerkte Speicherwünsche während einer Szene: Platz → Beschreibung. Jeder ausdrückliche Wunsch
## bleibt erhalten; von den Autospeicher-Plätzen zählt nur der letzte (Codex-Review 05.12.).
var _ausstehend := {}
## Vorschaubild für das nächste Speichern; das Pausemenü merkt es sich beim Öffnen, damit das
## Menü selbst nicht im Bild ist. Ohne gemerktes Bild wird der Bildschirm direkt aufgenommen.
var vorschau: Image
const VORSCHAU_GROESSE := Vector2i(128, 72)


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_einhaengen.call_deferred()
	Zustand.geaendert.connect(_nach_raetsel)


## Popochius Speicherobjekt ersetzen, damit E.save_game()/E.load_game() unsere Plätze nutzen.
func _einhaengen() -> void:
	E._saveload = saveload


func _process(_delta: float) -> void:
	if not _ausstehend.is_empty() and not beschaeftigt():
		var wuensche := _ausstehend
		_ausstehend = {}
		for slot: int in wuensche:
			_speichern_jetzt(slot, wuensche[slot])


func _unhandled_input(event: InputEvent) -> void:
	# Im Hauptmenü (kein Raum) gibt es nichts zu speichern oder zu laden
	if not is_instance_valid(R.current):
		return
	if event.is_action_pressed("cq_schnellspeichern"):
		get_viewport().set_input_as_handled()
		speichern(CQSaveLoad.SCHNELL)
	elif event.is_action_pressed("cq_schnellladen"):
		get_viewport().set_input_as_handled()
		# Wie beim Speichern: nicht mitten in einer Szene, sonst setzt die laufende Szene
		# danach Schalter im geladenen Stand.
		if beschaeftigt():
			Spiel.melden("UI_LADEN_NACH_SZENE")
		else:
			laden(CQSaveLoad.SCHNELL)


## Läuft gerade etwas, das nicht unterbrochen werden darf?
func beschaeftigt() -> bool:
	return (
		not E.in_room
		or E.playing_queue
		or Spiel.in_szene > 0
		or Spiel.ablauf_offen()
		or is_instance_valid(D.current_dialog)
		or not is_instance_valid(R.current)
	)


func speichern(slot: int, beschreibung := "") -> bool:
	if beschaeftigt():
		if slot in CQSaveLoad.AUTO:
			for a: int in CQSaveLoad.AUTO:
				_ausstehend.erase(a)
		_ausstehend[slot] = beschreibung
		if not slot in CQSaveLoad.AUTO:
			Spiel.melden("UI_SPEICHERN_GLEICH")
		return false
	return _speichern_jetzt(slot, beschreibung)


func _speichern_jetzt(slot: int, beschreibung := "") -> bool:
	if beschreibung.is_empty():
		beschreibung = (
			"%s – %s"
			% [
				tr(Bauplan.raum(R.current.script_name).get("name_key", "")),
				Time.get_datetime_string_from_system(false, true)
			]
		)
	var ok := saveload.save_game(slot, beschreibung)
	if ok:
		_vorschau_schreiben(slot)
		if _still and slot in CQSaveLoad.AUTO:
			_still = false
		else:
			Klang.geraeusch("speichern")
		E.game_saved.emit()
		gespeichert.emit(slot)
		if slot == CQSaveLoad.SCHNELL or slot <= CQSaveLoad.MANUELL_ANZAHL:
			Spiel.melden("UI_GESPEICHERT")
	return ok


## Kurz aufeinander folgende Autospeicher (Raumwechsel, gleich darauf ein Rätsel) teilen sich einen Platz,
## damit die drei Plätze nicht alle dieselbe Minute zeigen.
const AUTO_BUENDELN := 60.0
var _auto_slot := -1
var _auto_seit := -INF
## Nächstes Speichern ohne Geräusch (Autospeicher nach einem Rätsel: kein Jingle beim Lösen)
var _still := false


## Nach jedem gelösten Rätselschritt speichern, sobald nichts mehr läuft (Review 23.12., R6-W4-102: ganz
## Welt 4 blieb ohne Autospeicher).
func _nach_raetsel(name: String) -> void:
	if Spiel.testmodus or laedt or not name.ends_with("_GELOEST") or not Zustand.ist(name):
		return
	if not is_instance_valid(R.current):
		return
	_still = true
	autospeichern.call_deferred()


## Autospeicher: der älteste der drei Plätze wird ersetzt. sofort: ohne auf das Ende der laufenden Szene zu
## warten (Abspann, danach startet das Spiel neu).
func autospeichern(sofort := false) -> void:
	var slot := _auto_platz()
	if sofort:
		for a: int in CQSaveLoad.AUTO:
			_ausstehend.erase(a)
		_speichern_jetzt(slot)
	else:
		speichern(slot)


func _auto_platz() -> int:
	var jetzt := Time.get_unix_time_from_system()
	if _auto_slot in CQSaveLoad.AUTO and jetzt - _auto_seit < AUTO_BUENDELN:
		return _auto_slot
	_auto_slot = _aeltester_auto_platz()
	_auto_seit = jetzt
	return _auto_slot


func _aeltester_auto_platz() -> int:
	var slot: int = CQSaveLoad.AUTO[0]
	var aeltestes := INF
	for s in CQSaveLoad.AUTO:
		var kopf := saveload.kopf_lesen(s)
		if kopf.is_empty():
			slot = s
			break
		if float(kopf.get("zeitstempel", 0.0)) < aeltestes:
			aeltestes = float(kopf.get("zeitstempel", 0.0))
			slot = s
	return slot


## Wahr, solange ein Spielstand geladen wird (der Partner folgt dann nicht).
var laedt := false


func laden(slot: int) -> bool:
	if saveload.datei_lesen(slot).is_empty():
		Spiel.melden("UI_KEIN_SPIELSTAND")
		return false
	# Wer gerade läuft, behält sonst seinen Laufweg und läuft im geladenen Raum weiter, weg vom
	# gespeicherten Platz (Klick-Durchspieltest AP-24: Pixel folgte Max im Zauberwald, nach dem Laden
	# des Stands an der Trollbrücke lief er dort vom Platz weg). `laedt` hält das Folgen an, bis der
	# geladene Raum steht (CQRaum._on_restore_from_savegame).
	laedt = true
	if is_instance_valid(R.current):
		for c in R.current.get_characters():
			if c is PopochiuCharacter:
				if c.is_moving:
					c.stop_walking()
				c.reset_buffered_position()
	# Popochiu leert vor dem Laden alle Inventare Stück für Stück, und die Inventarleiste
	# wartet bei jedem Gegenstand eine Sekunde (Ausblenden). Beim Laden ohne Animation.
	var vorher: bool = I.is_restoring
	I.is_restoring = true
	await E.load_game(slot)
	I.is_restoring = vorher
	geladen.emit(slot)
	return true


## Spielstand samt Vorschaubild löschen (Speichern-/Laden-Seite, mit Sicherheitsabfrage dort).
func loeschen(slot: int) -> bool:
	var ok := saveload.loeschen(slot)
	if FileAccess.file_exists(vorschau_pfad(slot)):
		DirAccess.remove_absolute(vorschau_pfad(slot))
	if ok:
		geloescht.emit(slot)
	return ok


## „Fortsetzen“ im Hauptmenü: neuester Stand, egal welcher Art.
func neuester_platz() -> int:
	var bester := -1
	var zeit := -1.0
	for slot in range(1, CQSaveLoad.AUTO.back() + 1):
		var kopf := saveload.kopf_lesen(slot)
		if not kopf.is_empty() and float(kopf.get("zeitstempel", 0.0)) > zeit:
			zeit = float(kopf.get("zeitstempel", 0.0))
			bester = slot
	return bester


#region Vorschaubild ###############################################################################
## Bildschirm jetzt aufnehmen (Pausemenü beim Öffnen). Ohne Bildschirm (headless) nichts.
func vorschau_merken() -> void:
	vorschau = _aufnahme()


func _aufnahme() -> Image:
	if DisplayServer.get_name() == "headless":
		return null
	var tex := get_viewport().get_texture()
	return tex.get_image() if tex else null


static func vorschau_pfad(slot: int) -> String:
	return CQSaveLoad.platz_pfad(slot).get_basename() + ".png"


func _vorschau_schreiben(slot: int) -> void:
	var bild: Image = vorschau if vorschau else _aufnahme()
	if bild == null or bild.is_empty():
		if FileAccess.file_exists(vorschau_pfad(slot)):
			DirAccess.remove_absolute(vorschau_pfad(slot))
		return
	bild = bild.duplicate()
	bild.resize(VORSCHAU_GROESSE.x, VORSCHAU_GROESSE.y, Image.INTERPOLATE_BILINEAR)
	bild.save_png(vorschau_pfad(slot))


func vorschau_laden(slot: int) -> Texture2D:
	if not FileAccess.file_exists(vorschau_pfad(slot)):
		return null
	var bild := Image.load_from_file(vorschau_pfad(slot))
	return ImageTexture.create_from_image(bild) if bild else null

#endregion
