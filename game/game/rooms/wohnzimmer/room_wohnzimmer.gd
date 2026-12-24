@tool
extends CQRaum
# Raum „Wohnzimmer“ (wohnzimmer). Angelegt vom Godot-Bau nach dem Bauplan; ab hier handgeschrieben.
# CQRaum stellt Spieler und Figuren auf, wendet den Zustand an und speichert automatisch.
# Eigene Szenen: _raum_betreten() und _nach_uebergang() überschreiben.

const Data := preload("room_wohnzimmer_state.gd")

var state: Data = load("res://game/rooms/wohnzimmer/room_wohnzimmer.tres")

var _intro := false

const STEUERUNG_HINWEIS := preload("res://oberflaeche/steuerung_hinweis.gd")


## Geburtstagsdeko nur im Finale (skripte/finale.gd)
func _zustand_anwenden() -> void:
	super()
	for sn in ["Kuchen", "Girlande", "Geschenke"]:
		var h := get_hotspot(sn)
		if is_instance_valid(h):
			h.visible = Zustand.ist("FINALE")
	var zeitung := get_hotspot("Zeitung")
	if is_instance_valid(zeitung):
		zeitung.visible = not Zustand.ist("FINALE")  # dort steht der Kuchen (R6-FI-22)
	var platz := get_hotspot("LeererPlatzAufDemCouchtisch")
	if is_instance_valid(platz) and Zustand.geloest("F1d"):
		platz.description = "UI_OBJ_GOLDENE_FERNBEDIENUNG"  # sie liegt wieder da (R6-FI-20)
	_prop_zeigen("Teetasse", not prolog_vorbei())  # Opas Tasse ging in P1 an Pixel
	# Prüffund 373 (Sebastian 12.12.2026): Beim Prolog-Einstieg ist der Fernseher aus, wie Regie und
	# P0_WOHN_MAX_0170 („geht wieder aus“) sagen. Die Tierdoku bleibt für später vorbereitet.
	_fernseher_an(false)


## Opas Fernseher (derzeit aus, Prüffund 373) lief im Prolog ohne Ton: Tierdoku als Schleife auf dem gemalten Bildschirm
## (grafik/02-prolog-und-finale.md, Bildschirm-Einblendungen). Die 4:3-Fassung wird mittig auf den
## fast quadratischen Bildschirm (x 450–503, y 153–205) zugeschnitten.
const TV_BILDER := ["tv_tierdoku_1", "tv_tierdoku_2"]
const TV_RECHT := Rect2(450, 153, 53, 52)
var _tv: Sprite2D
var _tv_zeit := 0.0


func _fernseher_an(an: bool) -> void:
	if Engine.is_editor_hint():
		return
	if not an:
		if is_instance_valid(_tv):
			_tv.queue_free()
		_tv = null
		return
	if is_instance_valid(_tv) or not CQSenderbild.vorhanden(TV_BILDER[0]):
		return
	_tv = Sprite2D.new()
	_tv.texture = load(CQSenderbild.ORDNER % TV_BILDER[0])
	_tv.centered = false
	_tv.region_enabled = true
	var breite := 120.0 * TV_RECHT.size.x / TV_RECHT.size.y
	_tv.region_rect = Rect2((160.0 - breite) / 2.0, 0, breite, 120)
	_tv.scale = Vector2(TV_RECHT.size.y / 120.0, TV_RECHT.size.y / 120.0)
	_tv.position = TV_RECHT.position
	_tv.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	_tv.modulate = Color(0.9, 0.9, 0.95)
	_tv.z_index = -1
	get_node("Props/Background").add_sibling(_tv)


func senderbild_beim_ansehen(objekt: String) -> Array:
	return TV_BILDER if objekt == "fernseher" and is_instance_valid(_tv) else []


func _tv_weiter(delta: float) -> void:
	if not is_instance_valid(_tv):
		return
	_tv_zeit += delta
	var nr := int(_tv_zeit / 0.9) % TV_BILDER.size()
	_tv.texture = load(CQSenderbild.ORDNER % TV_BILDER[nr])


func _raum_betreten(erster_besuch: bool) -> void:
	# Spielbeginn: Einstieg und Szene „Kein WLAN“ (skript/prolog.md, Abschnitt 1)
	# (nicht, wenn das Hauptmenü gleich einen Spielstand lädt)
	_intro = erster_besuch and not Zustand.war_in("dachboden") and Spiel.start_platz < 0
	if _intro:
		_schwarz_an()


#region Einstieg ###################################################################################
## Einstieg: Das Bild ist schwarz, Max spricht aus dem Off (0002–0006), dann blendet das Wohnzimmer
## ein. Die schwarze Fläche liegt über dem Raum und unter Sprechblasen (Ebene 10) und HUD (11).
const AUFBLENDEN := 1.5
## Wo Max' Sprechblasen stehen, solange das Bild schwarz ist (Bildmitte)
const OFF_PLATZ := Vector2(320, 350)

var _schwarz: CanvasLayer
var _max_platz := Vector2.INF


func einstieg_laeuft() -> bool:
	return is_instance_valid(_schwarz)


func _schwarz_an() -> void:
	_schwarz = CanvasLayer.new()
	_schwarz.layer = 8
	var flaeche := ColorRect.new()
	flaeche.color = Color.BLACK
	flaeche.set_anchors_preset(Control.PRESET_FULL_RECT)
	flaeche.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_schwarz.add_child(flaeche)
	add_child(_schwarz)
	if is_instance_valid(Spiel.hud):
		Spiel.hud.visible = false
	_max_platz = C.player.position
	Spiel.hinstellen(C.player, OFF_PLATZ)
	_liegen_an()


## Max zurück an seinen Platz, HUD wieder an, Schwarz ausblenden. Auch nach dem Überspringen.
func _aufblenden() -> void:
	if not is_instance_valid(_schwarz):
		return
	var ebene := _schwarz
	_schwarz = null
	if _max_platz != Vector2.INF:
		Spiel.hinstellen(C.player, _max_platz)
	if is_instance_valid(Spiel.hud):
		Spiel.hud.visible = true
	if not Spiel.testmodus and not E.cutscene_skipped:
		var t := create_tween()
		t.tween_property(ebene.get_child(0), "color:a", 0.0, AUFBLENDEN)
		await t.finished
	ebene.queue_free()


## Max liegt zu Beginn auf dem Sofa, das Handy über dem Gesicht (skript/prolog.md, Einstieg), und
## steht vor 0070 auf. Solange er liegt, ist sein eigenes Bild unsichtbar; er spricht von seinem
## Platz vor dem Sofa aus, die Sprechblasen stehen damit über dem Liegenden.
const LIEGEN_BILD := "res://grafik/props/max_liegend.png"
const SITZEN_BILD := "res://grafik/props/max_sitzend.png"
## Max liegt in der Sitzmulde, Kopf auf der hinteren (rechten) Armlehne, Knie hoch; die vordere
## Armlehne mit der Decke liegt als Ausschnitt des Hintergrunds vor ihm (Sebastian, 14. November 2026).
const LEHNE_BILD := "res://grafik/props/sofa_lehne_vorn.png"
const LEHNE_PLATZ := Vector2(35, 212)
## Unterkante des Liegenden auf der Sitzfläche, Füße des Sitzenden vor dem Sofa
const LIEGEN_UNTEN := Vector2(72, 240)
const SITZEN_FUESSE := Vector2(205, 310)
## Größe wie Max vor dem Sofa (Tiefe), beide Bilder aus Gemini-Posen (14. November 2026)
const POSE_SKALA := 0.95

var _liegend: Sprite2D
var _lehne: Sprite2D


func _pose(bild: String) -> Sprite2D:
	var sp := Sprite2D.new()
	sp.texture = load(bild)
	sp.centered = false
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.scale = Vector2(POSE_SKALA, POSE_SKALA)
	return sp


func _liegen_an() -> void:
	if not ResourceLoader.exists(LIEGEN_BILD) or not has_node("Props"):
		return
	_liegend = _pose(LIEGEN_BILD)
	_liegend.name = "MaxLiegend"
	_liegend.flip_h = true
	_liegend.position = LIEGEN_UNTEN - Vector2(0, _liegend.texture.get_height() * POSE_SKALA)
	get_node("Props").add_child(_liegend)
	if ResourceLoader.exists(LEHNE_BILD):
		_lehne = Sprite2D.new()
		_lehne.name = "SofaLehneVorn"
		_lehne.texture = load(LEHNE_BILD)
		_lehne.centered = false
		_lehne.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		_lehne.position = LEHNE_PLATZ
		get_node("Props").add_child(_lehne)
	_max_bild_alpha(0.0)


func _max_bild_alpha(a: float) -> void:
	var bild := C.player.get_node_or_null("Sprite2D") as CanvasItem
	if bild:
		bild.modulate.a = a


## Max steht auf: vom Liegen über das Sitzen auf der Sofakante zum Stehen vor dem Sofa, jeweils kurz
## überblendet. Nach dem Überspringen (oder im Testmodus) gleich stehend.
func _aufstehen() -> void:
	if not is_instance_valid(_liegend):
		_max_bild_alpha(1.0)
		return
	var liegend := _liegend
	_liegend = null
	var lehne := _lehne
	_lehne = null
	if Spiel.testmodus or E.cutscene_skipped or not ResourceLoader.exists(SITZEN_BILD):
		if is_instance_valid(lehne):
			lehne.queue_free()
		liegend.queue_free()
		_max_bild_alpha(1.0)
		return
	if C.player is CQFigur and C.player.hat_animation("vom_sofa_aufstehen"):
		await _vom_sofa_aufstehen(liegend, lehne)
		return
	var sitzend := _pose(SITZEN_BILD)
	sitzend.name = "MaxSitzend"
	var groesse := Vector2(sitzend.texture.get_size()) * POSE_SKALA
	sitzend.position = SITZEN_FUESSE - Vector2(groesse.x / 2.0, groesse.y)
	sitzend.modulate.a = 0.0
	sitzend.z_index = 1  # vor der Armlehne, solange die noch da ist
	get_node("Props").add_child(sitzend)
	var t := create_tween()
	t.set_parallel()
	t.tween_property(liegend, "modulate:a", 0.0, 0.3)
	t.tween_property(sitzend, "modulate:a", 1.0, 0.3)
	t.chain().tween_callback(_weg.bind(lehne))  # Armlehne verschwindet mit dem Liegenden
	t.tween_interval(0.45)
	var bild := C.player.get_node_or_null("Sprite2D") as CanvasItem
	t.chain().tween_property(sitzend, "modulate:a", 0.0, 0.3)
	if bild:
		t.parallel().tween_property(bild, "modulate:a", 1.0, 0.3)
	await t.finished
	liegend.queue_free()
	sitzend.queue_free()


## Mit der Bewegung „vom_sofa_aufstehen“ (gesten-regie.md): Das Liegebild blendet in ihr erstes
## Bild über (Max sitzt auf der Sofakante), dann steht er in einem Zug auf. Die Armlehne geht mit
## dem Liegenden.
func _vom_sofa_aufstehen(liegend: Sprite2D, lehne: Sprite2D) -> void:
	var m: CQFigur = C.player
	m.geste("vom_sofa_aufstehen", false, CQFigur.GESTE_HALTEN, 0, 0)  # erstes Bild halten
	var t := create_tween().set_parallel()
	t.tween_property(liegend, "modulate:a", 0.0, 0.35)
	var bild := m.get_node_or_null("Sprite2D") as CanvasItem
	if bild:
		t.tween_property(bild, "modulate:a", 1.0, 0.35)
	if is_instance_valid(lehne):
		t.tween_property(lehne, "modulate:a", 0.0, 0.35)
	await t.finished
	liegend.queue_free()
	_weg(lehne)
	await m.geste("vom_sofa_aufstehen")


func _weg(knoten: Node) -> void:
	if is_instance_valid(knoten):
		knoten.queue_free()


#endregion


func _nach_uebergang() -> void:
	if not _intro:
		return
	_intro = false
	await (
		Spiel
		. szene(
			[
				Spiel.z("MAX", "P0_WOHN_MAX_0002"),
				Spiel.z("MAX", "P0_WOHN_MAX_0004"),
				Spiel.z("MAX", "P0_WOHN_MAX_0006"),
				_aufblenden,
				Spiel.z("MAX", "P0_WOHN_MAX_0010"),
				Spiel.z("MAX", "P0_WOHN_MAX_0020"),
				Spiel.z("OPA", "P0_WOHN_OPA_0030"),
				Spiel.z("MAX", "P0_WOHN_MAX_0040"),
				Spiel.z("OPA", "P0_WOHN_OPA_0042"),
				Spiel.z("MAX", "P0_WOHN_MAX_0044"),
				Spiel.z("OPA", "P0_WOHN_OPA_0050"),
				Spiel.z("MAX", "P0_WOHN_MAX_0060"),
				_aufstehen,
				Spiel.z("MAX", "P0_WOHN_MAX_0070"),
			]
		)
	)
	await _aufblenden()  # falls die Szene übersprungen wurde
	await _aufstehen()
	# Autospeicher „Anfang Welt“ (05-spielsysteme.md, Speichern)
	Spielstand.autospeichern()
	# Steuerungshilfe, sobald Max steht und der Spieler übernimmt (UX-Review U5)
	await STEUERUNG_HINWEIS.zeigen(self)


## Max redet auch im Liegen (Sebastian, 14. November 2026): Solange er spricht, geht der Mund im
## Liegebild auf und zu. Mundpixel in max_liegend.png (vor dem Spiegeln), offen = dunkel.
const LIEGEN_MUND := [Vector2i(35, 28), Vector2i(36, 28), Vector2i(37, 28), Vector2i(36, 27)]
var _mund_zu: Texture2D
var _mund_auf: Texture2D
var _mund_zeit := 0.0


func _process(delta: float) -> void:
	super(delta)
	_tv_weiter(delta)
	if (
		Engine.is_editor_hint()
		or not is_instance_valid(_liegend)
		or not is_instance_valid(C.player)
	):
		return
	if _mund_zu == null:
		_mund_zu = _liegend.texture
		var bild := _mund_zu.get_image()
		for p in LIEGEN_MUND:
			bild.set_pixelv(p, Color8(40, 18, 28))
		_mund_auf = ImageTexture.create_from_image(bild)
	if C.player.is_talking:
		_mund_zeit += delta
		_liegend.texture = _mund_auf if int(_mund_zeit / 0.13) % 2 == 0 else _mund_zu
	elif _liegend.texture != _mund_zu:
		_liegend.texture = _mund_zu
		_mund_zeit = 0.0
