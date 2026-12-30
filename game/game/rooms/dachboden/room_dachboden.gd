@tool
extends CQRaum
# Raum „Dachboden“ (dachboden). Angelegt vom Godot-Bau nach dem Bauplan; ab hier handgeschrieben.
# CQRaum stellt Spieler und Figuren auf, wendet den Zustand an und speichert automatisch.
# Eigene Szenen: _raum_betreten() und _nach_uebergang() überschreiben.

const Data := preload("room_dachboden_state.gd")

var state: Data = load("res://game/rooms/dachboden/room_dachboden.tres")

## Zapp-O-Mat-Bilder (Platzhalter-Sheet aus tools/godot_raeume.py)
enum Bild { AUS, SCHNEE, ANTENNE, BUNT, WIRBEL }
## Pixel nach P1: auf der Werkbank (skript/prolog.md, 0360)
const PIXEL_WERKBANK := Vector2(175, 195)
const PIXEL_KABEL := Vector2(262, 272)
## Hintergrund je Zwischenspiel: Prolog Nachmittag, dann später Nachmittag, früher Abend (Lampe aus),
## Abendrot (Lampe an). Abgeleitet mit tools/stimmung.py aus dem Grundbild.
const LICHT := [
	"res://grafik/hintergruende/w0_bg_dachboden_v03.png",
	"res://grafik/hintergruende/w0_bg_dachboden_rueckkehr1_v03.png",
	"res://grafik/hintergruende/w0_bg_dachboden_rueckkehr2_v03.png",
	"res://grafik/hintergruende/w0_bg_dachboden_rueckkehr3_v03.png",
]
## Finale: Nacht, Lampe an, Opas Maschine an der Stelle des Zapp-O-Mat; nach dem letzten Rätsel (F1d)
## steht sie still, die Ofentür ist offen (Gemini aus dem Grundbild, gemeinsame Palette).
const FINALE_BILD := [
	"res://grafik/hintergruende/w0_bg_dachboden_finale_v01.png",
	"res://grafik/hintergruende/w0_bg_dachboden_finale2_v01.png",
]
const FINALE_TOENUNG := Color(0.86, 0.84, 0.92)
## Im Finale steht die Maschine, wo der Zapp-O-Mat stand: er rollt nach links vor die Werkbank
## („Empty floor space left of the machine beside the workbench“, grafik/02-prolog-und-finale.md).
## Etwas nach vorn, damit sein Kabel auf der gemalten Kabelschlaufe am Boden endet (Sebastian, 03.12.).
const ZAPP_FINALE_VERSATZ := Vector2(-118, 27)
var _zapp_grund := Vector2.INF
var _knopf_grund := Vector2.INF
## Figuren machen die Lichtstimmung mit (R5-P-25): Verhältnis Boden Stimmung/Grundbild aus den vier Bildern,
## gemessen über y 200–360, hoch 0,6 genommen (Figuren stehen vorn und bleiben lesbar).
const FIGUREN_TOENUNG := [
	Color(1.0, 1.0, 1.0),
	Color(0.92, 0.91, 0.88),
	Color(0.76, 0.73, 0.68),
	Color(0.62, 0.58, 0.53),
]

var _erster_besuch := false
## Während der P2-Szene zeigt der Zapp-O-Mat kurz die Antenne
var _p2_laeuft := false


func _ready() -> void:
	super()
	if not Engine.is_editor_hint():
		Zustand.geaendert.connect(_on_zustand_geaendert)


## Opa steht nicht wie angewurzelt (Sebastian, 14. November 2026): Ist nichts los, geht er alle
## 12 bis 24 Sekunden zu einem anderen Platz vorn im Raum und schaut wieder zu Max. Die Plätze
## verdecken weder Drehknopf, Kalender noch Pixel. Im Testmodus bleibt er stehen (feste Bilder).
## Plätze näher als 70 Pixel an Max lässt er aus (sonst stellt er sich auf ihn, Review Fund 2); er
## geht langsam (walk_speed 55) und wartet beim ersten Mal 25 Sekunden.
const OPA_PLAETZE := [Vector2(460, 322), Vector2(520, 332), Vector2(325, 332)]
## Vor P1 (Pixel liegt noch auf dem Kabel, die Werkbank ist frei) geht Opa auch zur Werkbank und
## tüftelt dort 4 bis 8 Sekunden (Bewegung „werkbank“, gesten-regie.md, Vorschlag).
const OPA_WERKBANK := Vector2(200, 300)
const OPA_PAUSE_MIN := 12.0
const OPA_PAUSE_MAX := 24.0

var _opa_ruhe := 0.0
var _opa_pause := 25.0
var _opa_geht := false


func _process(delta: float) -> void:
	super(delta)
	if not Engine.is_editor_hint():
		_opa_umhergehen(delta)


var _opa_umgeleitet := false


func _opa_umhergehen(delta: float) -> void:
	if Spiel.testmodus or not has_character("Opa") or not is_instance_valid(C.Opa):
		return
	var los: bool = not E.in_room or E.playing_queue or Spiel.in_szene > 0
	los = los or is_instance_valid(D.current_dialog) or C.Opa.is_talking
	los = los or (is_instance_valid(C.player) and C.player.is_talking)
	if los:
		_opa_ruhe = 0.0
		if _opa_geht and not _opa_umgeleitet:
			# R5-P-11: Nicht mitten im Weg anhalten (Opa stand sonst vor Pixel und Max), sondern den
			# nächsten festen Platz fertig ansteuern.
			_opa_umgeleitet = true
			var naechster: Vector2 = OPA_PLAETZE[0]
			for p: Vector2 in OPA_PLAETZE:
				if p.distance_to(C.Opa.position) < naechster.distance_to(C.Opa.position):
					naechster = p
			C.Opa.walk_to(naechster)
		return
	_opa_umgeleitet = false
	if _opa_geht:
		return
	_opa_ruhe += delta
	if _opa_ruhe < _opa_pause:
		return
	_opa_ruhe = 0.0
	_opa_pause = randf_range(OPA_PAUSE_MIN, OPA_PAUSE_MAX)
	var alle: Array = OPA_PLAETZE.duplicate()
	if (
		not Zustand.geloest("P1", "prolog")
		and zwischenspiel() == 0
		and C.Opa.hat_animation("werkbank")
	):
		alle.append(OPA_WERKBANK)
	var plaetze := alle.filter(
		func(p: Vector2):
			return (
				p.distance_to(C.Opa.position) > 30.0
				and (not is_instance_valid(C.player) or absf(p.x - C.player.position.x) > 70.0)
				and _platz_frei(p)
			)
	)
	if plaetze.is_empty():
		return
	_opa_geht = true
	var ziel: Vector2 = plaetze.pick_random()
	await C.Opa.walk_to(ziel)
	_opa_geht = false
	if is_instance_valid(C.Opa) and ziel == OPA_WERKBANK and C.Opa.position.distance_to(ziel) < 4.0:
		C.Opa.schauen_zu(ziel.x - 40.0)  # zur Werkbank
		C.Opa.warte_geste("werkbank", randf_range(4.0, 8.0))
		return
	if is_instance_valid(C.Opa) and is_instance_valid(C.player) and C.Opa.has_method("schauen_zu"):
		C.Opa.schauen_zu(C.player.global_position.x)


## Im Finale stehen Zeldina und Modell 08/15 mit im Raum: Opa stellt sich nicht in sie hinein (R6-FI-13).
func _platz_frei(p: Vector2) -> bool:
	for c in get_characters():
		if c.script_name in ["Zeldina", "Modell0815"] and absf(c.position.x - p.x) < 60.0:
			return false
	return true


func _on_zustand_geaendert(_name: String) -> void:
	if is_inside_tree():
		_zustand_anwenden()


func _raum_betreten(erster_besuch: bool) -> void:
	_erster_besuch = erster_besuch
	# Nicht beim Laden: Max steht dann schon an seinem gespeicherten Platz (Klick-Durchspieltest AP-24)
	if zwischenspiel() > 0 and has_marker("Fernseher") and E.loaded_game.is_empty():
		Spiel.hinstellen(C.player, get_marker_position("Fernseher"))  # aus dem Bildschirm gepurzelt
		partner_aufstellen(true)


## Laufendes Zwischenspiel (1 bis 3), 0 im Prolog und im Finale.
func zwischenspiel() -> int:
	return int(Zustand.wert("ZWISCHENSPIEL", 0)) if Zustand.abschnitt == "finale" else 0


## Bild des Zapp-O-Mat und Pixels Platz folgen aus P1–P3 (nie gespeichert).
func _zustand_anwenden() -> void:
	super()
	var zapp := get_prop("ZappOMat")
	if is_instance_valid(zapp) and not _p2_laeuft:
		zapp.current_frame = bild()
	var grund := get_prop("Background")
	if is_instance_valid(grund):
		if Zustand.ist("FINALE"):
			grund.texture = load(FINALE_BILD[1 if Zustand.geloest("F1d") else 0])
		else:
			grund.texture = load(LICHT[zwischenspiel()])  # Lichtstimmung je Rückkehr (grafik/02-prolog-und-finale.md)
	_figuren_toenen(FINALE_TOENUNG if Zustand.ist("FINALE") else FIGUREN_TOENUNG[zwischenspiel()])
	_zapp_finale(Zustand.ist("FINALE"))
	# Nach dem Prolog längst benutzt: der Kleiderbügel ist die Antenne (P2)
	_prop_zeigen("Drahtkleiderbuegel", not prolog_vorbei())
	var fisch := get_hotspot("AusgestopfterFisch")
	if is_instance_valid(fisch):
		fisch.visible = not Zustand.ist("FINALE")  # hinter der Maschine
	var fundkiste := get_hotspot("Fundkiste")
	if is_instance_valid(fundkiste):
		fundkiste.visible = zwischenspiel() > 0 or Zustand.ist("FINALE")  # Opas Archiv gibt es erst ab der ersten Rückkehr
	_fundkiste_obenauf()
	_werkbank_ablage()
	var lampe := get_hotspot("Lampe")
	if is_instance_valid(lampe):
		lampe.visible = zwischenspiel() >= 3 or Zustand.ist("FINALE")  # Opa knipst sie in Zwischenspiel 3 an
	for sn in ["Maschine", "Ofentuer", "Druckmesser", "Fassungen", "Empfaenger"]:
		var h := get_hotspot(sn)  # Opas Maschine: nur im Finale (skripte/finale.gd)
		if is_instance_valid(h):
			h.visible = Zustand.ist("FINALE")
	if is_instance_valid(C.Pixel) and has_character("Pixel") and zwischenspiel() == 0:
		# Im Finale immer auf der Werkbank: Am Kabel steht dann der Zapp-O-Mat vor ihm
		var oben := Zustand.geloest("P1", "prolog") or Zustand.ist("FINALE")
		Spiel.hinstellen(C.Pixel, PIXEL_WERKBANK if oben else PIXEL_KABEL)
	_pixel_ruhe()


func _zapp_finale(an: bool) -> void:
	var zapp := get_prop("ZappOMat")
	var knopf := get_hotspot("Drehknopf")
	if not is_instance_valid(zapp):
		return
	if _zapp_grund == Vector2.INF:
		_zapp_grund = zapp.position
		if is_instance_valid(knopf):
			_knopf_grund = knopf.position
	var dx := ZAPP_FINALE_VERSATZ if an else Vector2.ZERO
	zapp.position = _zapp_grund + dx
	if is_instance_valid(knopf):
		knopf.position = _knopf_grund + dx


## Bis P1 liegt Pixel eingerollt auf dem Kabel (Bewegung „schlafen“ aus grafik/figuren/pixel.png).
## Nur in den Szenen, in denen er aufwacht (p1_wecken, p1_loesen), steht er; danach legt er sich
## wieder hin, solange er nichts aus der Tasse bekommen hat. Ohne echte Grafik gibt es „schlafen“
## nicht, dann bleibt es bei „idle“. Der Wechsel wird kurz überblendet (keine Aufsteh-Bewegung).
var _pixel_wach := false


func _pixel_ruhe() -> void:
	if not is_instance_valid(C.Pixel) or not has_character("Pixel"):
		return
	var schlaeft := zwischenspiel() == 0 and not Zustand.geloest("P1", "prolog") and not _pixel_wach
	var player: AnimationPlayer = C.Pixel.get_node_or_null("AnimationPlayer")
	var hat := player != null and player.has_animation("schlafen")
	var neu := "schlafen" if schlaeft and hat else "idle"
	if neu == C.Pixel.idle_animation:
		if not C.Pixel.is_talking:
			C.Pixel._play_idle()
		return
	var alt: Sprite2D = null
	var bild: Sprite2D = C.Pixel.get_node_or_null("Sprite2D")
	if (
		is_inside_tree()
		and visible
		and is_instance_valid(bild)
		and bild.texture
		and not E.cutscene_skipped
	):
		alt = bild.duplicate(0) as Sprite2D
		C.Pixel.add_child(alt)
	C.Pixel.idle_animation = neu
	C.Pixel._play_idle()
	if alt:
		bild.modulate.a = 0.0
		var t := create_tween().set_parallel()
		t.tween_property(alt, "modulate:a", 0.0, 0.35)
		t.tween_property(bild, "modulate:a", 1.0, 0.35)
		t.chain().tween_callback(alt.queue_free)


func _pixel_aufwecken(wach: bool) -> void:
	_pixel_wach = wach
	_pixel_ruhe()


## P1, P0_DACH_NAR_0290: Pixel wacht mit der Bewegung „aufwachen“ auf und steht danach auf allen
## vieren („stehen“). Ohne die Bewegung (oder übersprungen) wie bisher überblendet.
func _pixel_wacht_auf(warten := true) -> void:
	if _pixel_wach:
		return
	_pixel_wach = true
	if (
		has_character("Pixel")
		and C.Pixel is CQFigur
		and C.Pixel.hat_animation("aufwachen")
		and not CQFigur.gesten_aus()
	):
		await C.Pixel.geste("aufwachen", warten, "stehen")
		return
	_pixel_ruhe()


## P0_DACH_PIX_0364 („legt den Kopf wieder ab“): Pixel legt sich mit „hinlegen“ hin und schläft.
func _pixel_legt_sich_hin() -> void:
	_pixel_wach = false
	if (
		has_character("Pixel")
		and C.Pixel is CQFigur
		and C.Pixel.hat_animation("hinlegen")
		and not CQFigur.gesten_aus()
		and C.Pixel.hat_animation("schlafen")
	):
		await C.Pixel.geste("hinlegen", true, "schlafen")
		return
	_pixel_ruhe()


## Pixel ist eine Figur für alle Räume: beim Gehen wieder stehend, sonst schläft er im nächsten Raum weiter.
func _on_room_exited() -> void:
	super()
	_figuren_toenen(Color.WHITE)
	if is_instance_valid(C.Pixel) and C.Pixel.idle_animation != "idle":
		C.Pixel.idle_animation = "idle"


## Tönung auf das Sprite, nicht auf die Figur: Ein- und Ausblenden der Figur (modulate.a) bleibt unberührt.
func _figuren_toenen(farbe: Color) -> void:
	for c in get_characters():
		var spr := c.get_node_or_null("Sprite2D") as Sprite2D
		if spr:
			spr.modulate = farbe
	for c in [C.player, C.Pixel]:
		if is_instance_valid(c) and c.get_node_or_null("Sprite2D"):
			(c.get_node("Sprite2D") as Sprite2D).modulate = farbe


func bild() -> int:
	if Zustand.geloest("P3", "prolog"):
		return Bild.WIRBEL
	if Zustand.geloest("P2", "prolog"):
		return Bild.BUNT
	if Zustand.geloest("P1", "prolog"):
		return Bild.SCHNEE
	return Bild.AUS


## Szene beim ersten Betreten: Opas Auftrag (skript/prolog.md, Abschnitt 2)
func _nach_uebergang() -> void:
	if zwischenspiel() > 0:
		if braucht_ankunft(zwischenspiel()):
			await zs_ankunft(zwischenspiel())
		return
	if not _erster_besuch:
		return
	_erster_besuch = false
	# AP-05 (R5-AN-51, R5-P-12): Max stellt sich mit Abstand zu Opa und schaut ihn an, Opa schaut zurück
	if is_instance_valid(C.Opa) and has_character("Opa"):
		await Spiel.hingehen(C.Opa)
		if C.player.has_method("schauen_zu"):
			C.player.schauen_zu(C.Opa.global_position.x)
		C.Opa.schauen_zu(C.player.global_position.x)
	await _zeilen(AUFTRAG[0])


## Opas Auftrag in drei Teilen (Sebastian, 02.12.2026, AP-09): beim Hochkommen nur Begrüßung,
## Zapp-O-Mat und „erst muss der Kater vom Kabel“; die vier Dinge nach P1 (p1_loesen); die normale
## Fernbedienung, wenn Max Opa danach anspricht (figur_benutzt). Kein Satz fällt weg.
const AUFTRAG := [
	[
		"P0_DACH_OPA_0010",
		"P0_DACH_MAX_0020",
		"P0_DACH_OPA_0030",
		"P0_DACH_OPA_0040",
		"P0_DACH_MAX_0050",
		"P0_DACH_OPA_0060",
		"P0_DACH_OPA_0160"
	],
	[
		"P0_DACH_OPA_0070",
		"P0_DACH_OPA_0080",
		"P0_DACH_MAX_0085",
		"P0_DACH_OPA_0090",
		"P0_DACH_MAX_0100",
		"P0_DACH_OPA_0110",
		"P0_DACH_MAX_0120",
		"P0_DACH_OPA_0130"
	],
	["P0_DACH_OPA_0140", "P0_DACH_MAX_0150", "P0_DACH_OPA_0155"],
]


## Teil 2 nach P1: Opa geht zur Werkbank, werkelt kurz, dreht sich zu Max und zählt die vier Dinge auf.
func _auftrag_teil2() -> void:
	if Zustand.ist("P0_AUFTRAG_2"):
		return
	await Spiel.szene(
		[_opa_zur_werkbank] + AUFTRAG[1].map(func(z): return Spiel.z(z.split("_")[2], z))
	)
	Zustand.setze("P0_AUFTRAG_2")


func _opa_zur_werkbank() -> void:
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not has_character("Opa")
		or not is_instance_valid(C.Opa)
	):
		return
	await C.Opa.walk_to(OPA_WERKBANK)
	C.Opa.schauen_zu(OPA_WERKBANK.x - 40.0)
	if C.Opa.hat_animation("werkbank"):
		await C.Opa.geste_halten("werkbank", 1.6)
	if is_instance_valid(C.player):
		C.Opa.schauen_zu(C.player.position.x)
		if C.player.has_method("schauen_zu"):
			C.player.schauen_zu(C.Opa.position.x)


## Klick oder Gegenstand auf Opa: Teil 3 des Auftrags, im Zwischenspiel Übergabe und Rest der Ankunft.
func figur_benutzt(figur: PopochiuCharacter, item: PopochiuInventoryItem) -> bool:
	if figur.script_name != "Opa" or Spiel.ist_pixel():
		return false
	var nr := zwischenspiel()
	if nr == 0:
		if (
			item != null
			or Zustand.abschnitt != "prolog"
			or not Zustand.ist("P0_AUFTRAG_2")
			or Zustand.ist("P0_AUFTRAG_3")
		):
			return false
		await Spiel.hingehen(figur)
		await _zeilen(AUFTRAG[2])
		Zustand.setze("P0_AUFTRAG_3")
		return true
	if not angekommen(nr):
		if item != null and item.script_name != Bauplan.gegenstand_script_name(MITBRINGSEL[nr]):
			return false
		await Spiel.hingehen(figur)
		if item == null:
			await Spiel.sagen("OPA", ZS_TEILE[nr].mahnung)  # erst das Mitbringsel
		else:
			await zs_uebergabe(nr)
		return true
	if item == null and rest_offen(nr):
		await Spiel.hingehen(figur)
		await zs_rest(nr)
		return true
	return false


## Geladener Stand nach dem Ende des Prologs: wieder den Abschluss zeigen.
func _nach_laden() -> void:
	if zwischenspiel() > 0 and braucht_ankunft(zwischenspiel()):
		await zs_ankunft(zwischenspiel())
	elif Zustand.abschnitt == "prolog" and Zustand.geloest("P3"):
		await Spiel.prolog_beenden()


#region Rätsel P1–P3 ###############################################################################
## P1, erster Teil: offene Thunfischdose auf Pixel (0285–0366). Er wacht auf, Opa schaltet den
## Lautsprecher ein, aber aus dem Blech frisst Pixel nicht. Er bleibt auf dem Kabel liegen.
## Aufgerufen von Pixel (character_pixel.gd). Das Öffnen selbst (0280, 0282) macht die Dose im
## Inventar.
func p1_wecken() -> void:
	await Spiel.szene([Spiel.z("MAX", "P0_DACH_MAX_0285")])
	Zustand.setze("P0_PIXEL_GEWECKT")
	await (
		Spiel
		. szene(
			[
				_pixel_wacht_auf.bind(false),  # wacht auf, während der Erzähler es beschreibt (Runde 9, B56)
				Spiel.z("NAR", "P0_DACH_NAR_0290"),
				Spiel.z("OPA", "P0_DACH_OPA_0300"),
				Spiel.z("PIX", "P0_DACH_PIX_0310"),
				Spiel.z("PIX", "P0_DACH_PIX_0320"),
				Spiel.z("MAX", "P0_DACH_MAX_0330"),
				Spiel.z("PIX", "P0_DACH_PIX_0340"),
				Spiel.z("MAX", "P0_DACH_MAX_0350"),
				Spiel.z("PIX", "P0_DACH_PIX_0360"),
				Spiel.z("MAX", "P0_DACH_MAX_0362"),
				Spiel.z("PIX", "P0_DACH_PIX_0364"),
				_pixel_legt_sich_hin,
				Spiel.z("OPA", "P0_DACH_OPA_0366"),
			]
		)
	)
	_pixel_aufwecken(false)  # nichts aus dem Blech: er rollt sich wieder ein


## P1, zweiter Teil: Opas Teetasse mit Thunfisch auf Pixel (0367–0390). Die Tasse bleibt als
## Napf auf der Werkbank. War Pixel noch nicht wach, wacht er vorher auf (0285–0340).
func p1_loesen() -> void:
	await I.get_item_instance("Teetasse").remove()
	var schritte := []
	if not Zustand.ist("P0_PIXEL_GEWECKT"):
		# Tasse schon gefüllt, bevor Pixel wach war: er wacht vom Duft auf und frisst gleich
		Zustand.setze("P0_PIXEL_GEWECKT")
		schritte = [
			Spiel.z("MAX", "P0_DACH_MAX_0285"),
			_pixel_wacht_auf.bind(false),
			Spiel.z("NAR", "P0_DACH_NAR_0290"),
			Spiel.z("OPA", "P0_DACH_OPA_0300"),
			Spiel.z("PIX", "P0_DACH_PIX_0310"),
			Spiel.z("PIX", "P0_DACH_PIX_0320"),
			Spiel.z("MAX", "P0_DACH_MAX_0330"),
			Spiel.z_erste("PIX", "P0_DACH_PIX_0340"),  # ohne 0340_2: es gibt keine Dose (Prüffund 19)
		]
	if schritte.is_empty():
		schritte = [_pixel_wacht_auf]  # schlief nach dem Blech wieder: hebt den Kopf zur Tasse
	await (
		Spiel
		. szene(
			(
				schritte
				+ [
					Spiel.z("MAX", "P0_DACH_MAX_0367"),
					Spiel.z("PIX", "P0_DACH_PIX_0368"),
					Spiel.z("OPA", "P0_DACH_OPA_0369"),  # Opa trauert seiner Teetasse nach
					# Pixel frisst und wechselt auf die Werkbank, Opa schaltet den Zapp-O-Mat ein
					_pixel_auf_die_werkbank,
					Zustand.loese.bind("P1"),
					Spiel.z("OPA", "P0_DACH_OPA_0370"),
					Spiel.z("PIX", "P0_DACH_PIX_0380"),
					Spiel.z("MAX", "P0_DACH_MAX_0390"),
				]
			)
		)
	)
	# Falls die Szene übersprungen wurde
	Zustand.loese("P1")
	await _auftrag_teil2()
	# Pixel ist wach: das Pixel-Feld erscheint in der Inventarleiste (05-spielsysteme.md, UI)
	await Spiel.pixel_feld_pruefen()


## Pixel springt in zwei Sätzen vom Kabel auf die Werkbank, statt dort einfach zu erscheinen
## (Sebastian, 14. November 2026). Beim Überspringen steht er gleich oben.
func _pixel_auf_die_werkbank() -> void:
	if not has_character("Pixel") or Spiel.testmodus or E.cutscene_skipped:
		return
	C.Pixel.idle_animation = (
		"stehen" if C.Pixel.get_node("AnimationPlayer").has_animation("stehen") else "idle"
	)
	C.Pixel._play_idle()
	var bild := C.Pixel.get_node_or_null("Sprite2D") as Sprite2D
	if bild:
		bild.flip_h = true  # Blick nach links, in Sprungrichtung
	await C.Pixel.springen_zu(Vector2(228, 250), 12.0, 0.32)
	await C.Pixel.springen_zu(PIXEL_WERKBANK, 34.0, 0.45)
	C.Pixel.idle_animation = "idle"
	C.Pixel._play_idle()
	if bild:
		bild.flip_h = false  # oben wieder zu Max und Opa


## P2: Antenne auf den Zapp-O-Mat (0480–0500, dann 0610).
func p2_loesen(gerade: bool) -> void:
	var schritte := []
	if gerade:
		schritte.append(Spiel.z("MAX", "P0_DACH_MAX_0470"))
	(
		schritte
		. append_array(
			[
				_antenne_zeigen,
				Spiel.z("MAX", "P0_DACH_MAX_0480"),
				Spiel.z("PIX", "P0_DACH_PIX_0490"),
				_p2_setzen,  # Rauschen wird bunter
				Spiel.z("OPA", "P0_DACH_OPA_0500"),
				Spiel.z("OPA", "P0_DACH_OPA_0610"),
			]
		)
	)
	await I.get_item_instance("Drahtkleiderbuegel").remove()
	await Spiel.szene(schritte)
	_p2_setzen()


func _antenne_zeigen() -> void:
	_p2_laeuft = true
	get_prop("ZappOMat").current_frame = Bild.ANTENNE


func _p2_setzen() -> void:
	_p2_laeuft = false
	Zustand.loese("P2")
	_zustand_anwenden()


## P3: Kanal 3 am Drehknopf (0670, 0690), dann die Reisetasche (0810–0880) und das Ende.
func p3_loesen() -> void:
	await (
		Spiel
		. szene(
			[
				Spiel.z("MAX", "P0_DACH_MAX_0670"),
				Zustand.loese.bind("P3"),
				Spiel.z("OPA", "P0_DACH_OPA_0690"),
				Spiel.z("OPA", "P0_DACH_OPA_0810"),
				_bekommen.bind("Reisetasche"),
				_bekommen.bind("Notizbuch"),
				Spiel.z("PIX", "P0_DACH_PIX_0820"),
				Spiel.z("OPA", "P0_DACH_OPA_0830"),
				_bekommen.bind("OpasZettel"),
				Spiel.z("MAX", "P0_DACH_MAX_0840"),
				Spiel.z("OPA", "P0_DACH_OPA_0845"),
				Spiel.z("PIX", "P0_DACH_PIX_0850"),
				Spiel.z("OPA", "P0_DACH_OPA_0860"),
				Spiel.z("MAX", "P0_DACH_MAX_0870"),
				Spiel.z("PIX", "P0_DACH_PIX_0880"),
			]
		)
	)
	# Übersprungen? Ergebnis trotzdem herstellen.
	Zustand.loese("P3")
	for sn in ["Reisetasche", "Notizbuch", "OpasZettel"]:
		await _bekommen(sn)
	# Autospeicher „Ende Welt“, dann das Einsaugen
	Spielstand.autospeichern()
	await Spiel.prolog_beenden()


func _bekommen(sn: String) -> void:
	if not I.is_item_in_inventory(sn):
		await I.get_item_instance(sn).add()


#endregion


#region Zwischenspiel 1 ############################################################################
## Drehknopf im Zwischenspiel 1: Beim ersten Mal hält Opa Max auf und öffnet die Reisetasche
## (0510–0514), nach dem Packen verabschiedet er sich (0630–0650). Der zweite Dreh wählt Kanal 7
## (0660, 0670) und schickt Max nach Welt 2.
func zs1_drehknopf() -> void:
	if not await _vor_dem_drehknopf(1):
		return
	if CQDemo.aktiv():
		CQDemo.ende_zeigen(self)  # Welt 2 gehört nicht zur Demo
		return
	if not Zustand.ist("ZS1_GEPACKT"):
		await (
			Spiel
			. szene(
				[
					Spiel.z("OPA", "ZS1_DACH_OPA_0510"),
					Spiel.z("MAX", "ZS1_DACH_MAX_0512"),
					Spiel.z("OPA", "ZS1_DACH_OPA_0514"),
				]
			)
		)
		await _reste_in_die_fundkiste()
		await Spiel.reisetasche_packen(1)
		Zustand.setze("ZS1_GEPACKT")
		await (
			Spiel
			. szene(
				[
					Spiel.z("OPA", "ZS1_DACH_OPA_0630"),
					Spiel.z("MAX", "ZS1_DACH_MAX_0640"),
					Spiel.z("OPA", "ZS1_DACH_OPA_0650"),
				]
			)
		)
		Spielstand.autospeichern()
		return
	await (
		Spiel
		. szene(
			[
				Spiel.z("MAX", "ZS1_DACH_MAX_0660"),
				Spiel.z("PIX", "ZS1_DACH_PIX_0670"),
			]
		)
	)
	if Spiel.abschnitt_gebaut("welt-2"):
		await Spiel.welt_beginnen("welt-2")
	else:
		Spiel.ausbau_ende("UI_WELT_1_ENDE")


## Ansehen im Zwischenspiel 1 (0310–0375, Fundkiste 0420/0425): nur, was sich verändert hat;
## sonst gelten die Prolog-Zeilen. Die Werkbank-Ablage mit dem Ei ist die Werkbank (G26).
const ZS1_ANSEHEN := {
	werkbank =
	[
		["MAX", "ZS1_DACH_MAX_0310", 1],
		["MAX", "ZS1_DACH_MAX_0315", 2, "ZS1_DACH_PIX_0320"],
		["MAX", "ZS1_DACH_MAX_0322", 3, "ZS1_DACH_PIX_0324"]
	],
	dachfenster = [["MAX", "ZS1_DACH_MAX_0330", 1], ["MAX", "ZS1_DACH_MAX_0335", 2]],
	kalender = [["MAX", "ZS1_DACH_MAX_0340", 1], ["MAX", "ZS1_DACH_MAX_0345", 2]],
	zapp_o_mat = [["MAX", "ZS1_DACH_MAX_0350", 1], ["PIX", "ZS1_DACH_PIX_0355", 2]],
	kiste_mit_fernbedienungen = [["PIX", "ZS1_DACH_PIX_0360", 1], ["PIX", "ZS1_DACH_PIX_0365", 2]],
	ohrensessel = [["MAX", "ZS1_DACH_MAX_0370", 1], ["MAX", "ZS1_DACH_MAX_0375", 2]],
	fundkiste = [["MAX", "ZS1_DACH_MAX_0420", 1], ["MAX", "ZS1_DACH_MAX_0425", 2]],
}


## Was der Zapp-O-Mat zeigt (grafik/02-prolog-und-finale.md, Bildschirm-Einblendungen): Rückkehr 1
## Kanal 3, Rückkehr 2 Kanal 7, Rückkehr 3 Kanal 42 (mit oder ohne Modell 08/15), im Finale vor dem
## Hilferuf das leere Studio von Kanal 999, im Prolog nach P2 der falsche Kanal 4.
func senderbild_beim_ansehen(objekt: String) -> Array:
	if objekt != "zapp_o_mat":
		return []
	if Zustand.ist("FINALE"):
		return [] if Zustand.ist("FI_HILFERUF") else ["kanal999_sofa"]
	match zwischenspiel():
		1:
			return ["kanal3_rueckkehr"]
		2:
			return ["kanal7_rueckkehr_1", "kanal7_rueckkehr_2"]
		3:
			var f := "mit" if Zustand.ist("W3_FREUND_0815") else "ohne"
			return ["kanal42_%s_freund_1" % f, "kanal42_%s_freund_2" % f]
	if Zustand.geloest("P2", "prolog") and not Zustand.geloest("P3", "prolog"):
		return ["kanal4_testbild"]
	return []


func ansehen_zusatz(objekt: String) -> Array:
	var tabelle: Dictionary = {1: ZS1_ANSEHEN, 2: ZS2_ANSEHEN, 3: ZS3_ANSEHEN}.get(
		zwischenspiel(), {}
	)
	if zwischenspiel() == 3 and objekt == "zapp_o_mat":
		tabelle = {zapp_o_mat = ZS3_ZAPP_FREUND if Zustand.ist("W3_FREUND_0815") else ZS3_ZAPP_OHNE}
	if not tabelle.has(objekt) or (objekt == "werkbank" and not angekommen(zwischenspiel())):
		return []  # die Werkbank-Zeilen handeln vom Mitbringsel, das erst noch kommt
	var out := []
	for z in tabelle[objekt]:
		var e := {sprecher = z[0], zeile = z[1], mal = z[2]}
		if z.size() > 3:
			e.folge = [{sprecher = "PIX", zeile = z[3]}]
		out.append(e)
	return out


#endregion

#region Zwischenspiele 2 und 3 #####################################################################
## Ankunft, freie Phase und Packen wie in Zwischenspiel 1 (skript/zwischenspiele-und-finale.md,
## Abschnitte 2 und 3). Opa nimmt das Mitbringsel der Welt an der markierten Stelle der Szene.
const MITBRINGSEL := {1: "drachenei", 2: "goldener_sack", 3: "energiezelle"}
## Das Inventarbild des Dracheneis ist so groß wie Opas Kopf; auf der Werkbank kleiner.
const MITBRINGSEL_SKALA := {1: 0.55}
## Ankunft in drei Teilen (Sebastian, 02.12.2026, AP-09, R5-W2-34), damit niemand fünf Minuten
## zusieht: „ankunft“ bis Opa das Mitbringsel haben will; dann gibt Max es ihm selbst (Gegenstand auf
## Opa, „uebergabe“, „@“ = Opa trägt es zur Werkbank); „rest“ läuft, wenn Max Opa wieder anspricht
## oder am Drehknopf dreht. Kein Satz fällt weg. Glitzer und Staub hängen an den Erzählzeilen
## (_zs_schritte). „mahnung“: Opa, solange er das Mitbringsel noch nicht hat.
const ZS_TEILE := {
	1:
	{
		ankunft =
		[
			"ZS1_DACH_NAR_0010",
			"ZS1_DACH_PIX_0020",
			"ZS1_DACH_MAX_0030",
			"ZS1_DACH_PIX_0040",
			"ZS1_DACH_OPA_0050",
			"ZS1_DACH_MAX_0060",
			"ZS1_DACH_OPA_0070",
			"ZS1_DACH_MAX_0072",
			"ZS1_DACH_OPA_0074"
		],
		uebergabe =
		[
			"@",
			"ZS1_DACH_OPA_0080",
			"ZS1_DACH_MAX_0090",
			"ZS1_DACH_OPA_0100",
			"ZS1_DACH_NAR_0110",
			"ZS1_DACH_MAX_0120",
			"ZS1_DACH_OPA_0130",
			"ZS1_DACH_MAX_0132",
			"ZS1_DACH_PIX_0140",
			"ZS1_DACH_MAX_0142"
		],
		rest =
		[
			"ZS1_DACH_MAX_0150",
			"ZS1_DACH_OPA_0160",
			"ZS1_DACH_OPA_0170",
			"ZS1_DACH_MAX_0180",
			"ZS1_DACH_PIX_0190",
			"ZS1_DACH_MAX_0192",
			"ZS1_DACH_OPA_0194",
			"ZS1_DACH_OPA_0200",
			"ZS1_DACH_MAX_0202",
			"ZS1_DACH_OPA_0204",
			"ZS1_DACH_PIX_0210",
			"ZS1_DACH_PIX_0220",
			"ZS1_DACH_MAX_0230",
			"ZS1_DACH_PIX_0240"
		],
		mahnung = "ZS1_DACH_OPA_0074",
	},
	2:
	{
		ankunft =
		[
			"ZS2_DACH_NAR_0010",
			"ZS2_DACH_PIX_0020",
			"ZS2_DACH_MAX_0030",
			"ZS2_DACH_OPA_0040",
			"ZS2_DACH_MAX_0050",
			"ZS2_DACH_OPA_0060"
		],
		uebergabe =
		[
			"@",
			"ZS2_DACH_NAR_0070",
			"ZS2_DACH_OPA_0080",
			"ZS2_DACH_NAR_0090",
			"ZS2_DACH_PIX_0100",
			"ZS2_DACH_MAX_0110",
			"ZS2_DACH_PIX_0120",
			"ZS2_DACH_OPA_0130"
		],
		rest =
		[
			"ZS2_DACH_MAX_0140",
			"ZS2_DACH_OPA_0150",
			"ZS2_DACH_MAX_0160",
			"ZS2_DACH_NAR_0170",
			"ZS2_DACH_PIX_0180",
			"ZS2_DACH_OPA_0190",
			"ZS2_DACH_MAX_0200",
			"ZS2_DACH_OPA_0210",
			"ZS2_DACH_MAX_0220",
			"ZS2_DACH_PIX_0230",
			"ZS2_DACH_MAX_0240",
			"ZS2_DACH_PIX_0250"
		],
		mahnung = "ZS2_DACH_OPA_0040",
	},
	3:
	{
		ankunft =
		[
			"ZS3_DACH_NAR_0010",
			"ZS3_DACH_PIX_0020",
			"ZS3_DACH_MAX_0030",
			"ZS3_DACH_OPA_0040",
			"ZS3_DACH_MAX_0050"
		],
		uebergabe =
		[
			"@",
			"ZS3_DACH_NAR_0060",
			"ZS3_DACH_OPA_0070",
			"ZS3_DACH_MAX_0080",
			"ZS3_DACH_NAR_0090",
			"ZS3_DACH_MAX_0100",
			"ZS3_DACH_OPA_0110",
			"ZS3_DACH_MAX_0112",
			"ZS3_DACH_PIX_0120",
			"ZS3_DACH_NAR_0130",
			"ZS3_DACH_PIX_0140",
			"ZS3_DACH_OPA_0150"
		],
		rest =
		[
			"ZS3_DACH_MAX_0160",
			"ZS3_DACH_NAR_0170",
			"ZS3_DACH_OPA_0180",
			"ZS3_DACH_MAX_0190",
			"ZS3_DACH_OPA_0200",
			"ZS3_DACH_PIX_0210",
			"ZS3_DACH_MAX_0220",
			"ZS3_DACH_PIX_0230"
		],
		mahnung = "ZS3_DACH_OPA_0040",
	},
}
## Drehknopf: Opa öffnet die Tasche, verabschiedet sich nach dem Packen; der zweite Dreh wählt
## den nächsten Kanal.
const ZS_DREHKNOPF := {
	2:
	{
		tasche = ["ZS2_DACH_OPA_0510"],
		abschied =
		["ZS2_DACH_OPA_0620", "ZS2_DACH_MAX_0630", "ZS2_DACH_OPA_0640", "ZS2_DACH_PIX_0650"],
		kanal = ["ZS2_DACH_MAX_0660", "ZS2_DACH_PIX_0670"],
		welt = "welt-3",
		ende = "UI_WELT_2_ENDE"
	},
	3:
	{
		tasche = ["ZS3_DACH_OPA_0510"],
		abschied =
		["ZS3_DACH_OPA_0620", "ZS3_DACH_MAX_0630", "ZS3_DACH_OPA_0640", "ZS3_DACH_PIX_0650"],
		kanal = ["ZS3_DACH_MAX_0660", "ZS3_DACH_PIX_0670"],
		welt = "welt-4",
		ende = "UI_WELT_3_ENDE"
	},
}
const ZS2_ANSEHEN := {
	werkbank =
	[
		["MAX", "ZS2_DACH_MAX_0380", 1],
		["PIX", "ZS2_DACH_PIX_0385", 2],
		["MAX", "ZS2_DACH_MAX_0310", 3],
		["MAX", "ZS2_DACH_MAX_0315", 4, "ZS2_DACH_PIX_0320"]
	],
	kalender = [["MAX", "ZS2_DACH_MAX_0330", 1], ["MAX", "ZS2_DACH_MAX_0335", 2]],
	dachfenster = [["MAX", "ZS2_DACH_MAX_0360", 1], ["MAX", "ZS2_DACH_MAX_0365", 2]],
	zapp_o_mat = [["MAX", "ZS2_DACH_MAX_0370", 1], ["MAX", "ZS2_DACH_MAX_0375", 2]],
	kiste_mit_fernbedienungen = [["PIX", "ZS2_DACH_PIX_0390", 1], ["PIX", "ZS2_DACH_PIX_0395", 2]],
	ohrensessel = [["MAX", "ZS2_DACH_MAX_0400", 1], ["MAX", "ZS2_DACH_MAX_0405", 2]],
	fundkiste = [["MAX", "ZS1_DACH_MAX_0420", 1], ["MAX", "ZS1_DACH_MAX_0425", 2]],  # gilt in allen drei Zwischenspielen (R5-P-21)
}
const ZS3_ANSEHEN := {
	werkbank =
	[["MAX", "ZS3_DACH_MAX_0310", 1], ["MAX", "ZS3_DACH_MAX_0315", 2, "ZS3_DACH_PIX_0320"]],
	kiste_mit_fernbedienungen =
	[["MAX", "ZS3_DACH_MAX_0330", 1], ["MAX", "ZS3_DACH_MAX_0335", 2, "ZS3_DACH_PIX_0340"]],
	dachfenster = [["MAX", "ZS3_DACH_MAX_0350", 1], ["MAX", "ZS3_DACH_MAX_0355", 2]],
	kalender = [["MAX", "ZS3_DACH_MAX_0360", 1], ["MAX", "ZS3_DACH_MAX_0365", 2]],
	ohrensessel = [["MAX", "ZS3_DACH_MAX_0420", 1], ["MAX", "ZS3_DACH_MAX_0425", 2]],
	kochbuch =
	[["MAX", "ZS3_DACH_MAX_0430", 1], ["MAX", "ZS3_DACH_MAX_0435", 2, "ZS3_DACH_PIX_0440"]],
	lampe = [["MAX", "ZS3_DACH_MAX_0410", 1], ["PIX", "ZS3_DACH_PIX_0415", 2]],
	fundkiste = [["MAX", "ZS1_DACH_MAX_0420", 1], ["MAX", "ZS1_DACH_MAX_0425", 2]],
}
## Zapp-O-Mat in Zwischenspiel 3: Kanal 42 zeigt Modell 08/15, je nachdem, ob Max ihm geholfen hat
const ZS3_ZAPP_FREUND := [["MAX", "ZS3_DACH_MAX_0390", 1], ["MAX", "ZS3_DACH_MAX_0395", 2]]
const ZS3_ZAPP_OHNE := [["MAX", "ZS3_DACH_MAX_0400", 1], ["MAX", "ZS3_DACH_MAX_0405", 2]]


func angekommen(nr: int) -> bool:
	return (
		Zustand.ist("ZS%d_MITBRINGSEL_ABGEGEBEN" % nr)
		or (nr == 1 and Zustand.ist("ZS1_EI_ABGEGEBEN"))
	)


func braucht_ankunft(nr: int) -> bool:
	return not Zustand.ist("ZS%d_ANKUNFT" % nr) and not angekommen(nr)


## Ältere Spielstände (Ankunft am Stück) haben kein ZS…_ANKUNFT: dort ist nichts mehr offen.
func rest_offen(nr: int) -> bool:
	return Zustand.ist("ZS%d_ANKUNFT" % nr) and angekommen(nr) and not Zustand.ist("ZS%d_REST" % nr)


func zs_ankunft(nr: int) -> void:
	await _vom_bildschirm_weg()
	await Spiel.szene([_mitbringsel_halten.bind(nr)] + _zs_schritte(nr, ZS_TEILE[nr].ankunft))
	Zustand.setze("ZS%d_ANKUNFT" % nr)
	ruhe_anwenden()  # Zwischenspiel 3: Pixel legt sich jetzt aufs Handtuch (CQGestenEinsatz.RUHE)
	Spielstand.autospeichern()


## PF-F08 bis F10: Max landet mit dem Mitbringsel im Arm („landet auf dem Boden, Ei im Arm“) und hält es,
## bis die Ankunft vorbei ist; danach gibt er es Opa selbst (Gegenstand auf Opa).
const MITBRINGSEL_GESTE := {1: "mit_drachenei", 2: "mit_kornsack", 3: "mit_energiezelle"}


func _mitbringsel_halten(nr: int) -> void:
	var sn := Bauplan.gegenstand_script_name(MITBRINGSEL.get(nr, ""))
	if not (C.Max is CQFigur) or sn.is_empty() or not I.is_item_in_inventory(sn, C.Max):
		return
	C.Max.geste(MITBRINGSEL_GESTE[nr], false, CQFigur.GESTE_HALTEN)


func zs_uebergabe(nr: int) -> void:
	await Spiel.szene(_zs_schritte(nr, ZS_TEILE[nr].uebergabe))
	await _mitbringsel_abgeben(nr)  # falls übersprungen
	Spielstand.autospeichern()


func zs_rest(nr: int) -> void:
	await Spiel.szene(_zs_schritte(nr, ZS_TEILE[nr].rest))
	Zustand.setze("ZS%d_REST" % nr)
	wunsch_eintragen(nr)
	Spielstand.autospeichern()
	if nr == 1 and CQDemo.aktiv():
		CQDemo.ende_zeigen(self)  # Prüffund 1440: die Demo endet hier


## Vor Tasche und Kanal: erst das Mitbringsel, dann der Rest der Ankunft (wer gleich zum Knopf geht,
## hört ihn vorher, sonst fehlt „Erst wird gepackt“). true: weiter am Drehknopf.
func _vor_dem_drehknopf(nr: int) -> bool:
	if not angekommen(nr):
		await Spiel.sagen("OPA", ZS_TEILE[nr].mahnung)
		return false
	if rest_offen(nr):
		await zs_rest(nr)
	return true


func _zs_schritte(nr: int, zeilen: Array) -> Array:
	var schritte := []
	for z in zeilen:
		if z == "@":
			schritte.append(_mitbringsel_abgeben.bind(nr))
			continue
		if z in ["ZS1_DACH_NAR_0110", "ZS2_DACH_NAR_0070", "ZS3_DACH_NAR_0060"]:
			schritte.append(_verwandlung_zeigen)  # Glitzer und Plopp beim Ablegen
		elif z == "ZS2_DACH_NAR_0090":
			schritte.append(_staubwolke_zeigen)  # Opa klopft den Mehlsack ab
		elif z == "ZS3_DACH_NAR_0090":
			schritte.append(_zelle_in_die_kiste)  # R5-W3-25: Opa trägt die Zelle zur Kiste
		elif z == "ZS3_DACH_NAR_0130":
			schritte.append(_pixel_holt_die_zelle)  # R5-W3-25: Pixels Kisten-Sprung als Bewegung
		schritte.append(Spiel.z(z.split("_")[2], z))
	return schritte


## R5-P-23: Nach dem Herauspurzeln steht Max nicht mitten vor dem Zapp-O-Mat, sondern geht rechts
## neben Opa (mit Abstand), beide schauen sich an.
func _vom_bildschirm_weg() -> void:
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not has_character("Opa")
		or not is_instance_valid(C.player)
	):
		return
	var ziel := C.Opa.position + Vector2(90.0 * absf(C.Opa.scale.x), 0.0)
	var weg := get_navigation_path(C.player.position, ziel)
	if weg.is_empty() or weg[-1].distance_to(ziel) > 4.0:
		return
	await C.player.walk_to(ziel)
	if C.player.has_method("schauen_zu"):
		C.player.schauen_zu(C.Opa.position.x)
	C.Opa.schauen_zu(C.player.position.x)


## Pixels Einkaufsliste (Notizbuch Seite 3): ein Wunsch je Rückkehr, der vierte (Milch) in Welt 4.
## Wert EINKAUFSLISTE zählt die Wünsche (Errungenschaft „Einkaufsliste komplett“).
static func wunsch_eintragen(n: int) -> void:
	Zustand.setze_wert("EINKAUFSLISTE", maxi(int(Zustand.wert("EINKAUFSLISTE", 0)), n))


## Gemalte Effekte auf der Werkbank (PF-B08 Verwandlung, PF-B11 Staubwolke): Sie laufen neben der
## Erzählzeile her, die Szene wartet nicht auf sie.
const WERKBANK_ABLAGE := Vector2(118, 180)  # auf der Werkbankplatte vorn (vorher 152: schwebte vor der Wand)


## R5-AN-69: Glitzer und Plopp doppelt so groß direkt am Mitbringsel; danach wirkt es papieren.
func _verwandlung_zeigen() -> void:
	CQEffekte.bildfolge(
		self, "res://grafik/ambiente/effekt_verwandlung.png", 3, WERKBANK_ABLAGE, 5.0, 50, 0.25, 2.0
	)
	if is_instance_valid(_mitbringsel_bild):
		var t := _mitbringsel_bild.create_tween()
		t.tween_interval(0.4)
		t.tween_property(_mitbringsel_bild, "modulate", Color(1.3, 1.25, 1.1, 1.0), 0.2)
		t.parallel().tween_property(_mitbringsel_bild, "scale", _mitbringsel_bild.scale * 0.75, 0.2)
		# PF-G02: Mit dem Plopp wird das Mitbringsel zur Gegenwart-Fassung (Hühnerei, Mehlsack, Batterie)
		var neu: String = GEGENWART.get(zwischenspiel(), "")
		if not neu.is_empty() and ResourceLoader.exists(neu):
			t.tween_callback(func(): _gegenwart_bild(load(neu)))
			t.tween_property(_mitbringsel_bild, "modulate", Color.WHITE, 0.25)


const GEGENWART := {
	1: "res://grafik/gegenstaende/ei.png",
	2: "res://grafik/gegenstaende/mehlsack.png",
	3: "res://grafik/gegenstaende/energiezelle_batterie.png"
}


func _gegenwart_bild(bild: Texture2D) -> void:
	if not is_instance_valid(_mitbringsel_bild):
		return
	_mitbringsel_bild.texture = bild
	_mitbringsel_bild.offset = Vector2(0, -bild.get_height() / 2.0)
	# Die Gegenwart-Fassung ist kleiner als das Mitbringsel: in Inventargröße, ohne die Drachenei-Skala
	_mitbringsel_bild.scale = Vector2.ONE * 0.6


func _staubwolke_zeigen() -> void:
	CQEffekte.bildfolge(
		self, "res://grafik/ambiente/effekt_staubwolke.png", 5, WERKBANK_ABLAGE, 6.0, 50, 0.25, 2.0
	)


## Zwischenspiel 3 (R5-W3-25): Opa trägt die Zelle in die Kiste mit den Fernbedienungen, Pixel springt
## hinein, wühlt und legt sie zurück auf die Werkbank. Beides läuft neben den Erzählerzeilen her.
const KISTE_FERNBEDIENUNGEN := Vector2(104, 296)  # Öffnung der Kiste (Hotspot kiste_mit_fernbedienungen)
const VOR_DER_KISTE := Vector2(168, 324)
var _getragen_von: Node2D


func _zelle_in_die_kiste() -> void:
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not has_character("Opa")
		or not is_instance_valid(_mitbringsel_bild)
	):
		return
	_zelle_tragen()


func _zelle_tragen() -> void:
	var opa: PopochiuCharacter = C.Opa
	var start := opa.position
	_traegt(opa, Vector2(16, -84))  # in Brusthöhe
	await opa.walk_to(VOR_DER_KISTE)
	if not is_instance_valid(_mitbringsel_bild):
		return
	opa.schauen_zu(KISTE_FERNBEDIENUNGEN.x)
	_getragen_von = null
	var t := _mitbringsel_bild.create_tween()
	t.tween_property(_mitbringsel_bild, "position", KISTE_FERNBEDIENUNGEN, 0.5).set_trans(
		Tween.TRANS_QUAD
	)
	t.tween_callback(func(): _mitbringsel_bild.visible = false)
	await t.finished
	await opa.walk_to(start)
	opa.schauen_zu(VOR_DER_KISTE.x)


func _pixel_holt_die_zelle() -> void:
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or not has_character("Pixel")
		or not is_instance_valid(_mitbringsel_bild)
	):
		return
	_pixel_wuehlt()


func _pixel_wuehlt() -> void:
	var pix := C.get_character("Pixel") as CQFigur
	if pix == null:
		return
	var start := pix.position
	await pix.laufen_zu(VOR_DER_KISTE + Vector2(4, 2), 120.0)
	pix.schauen_zu(KISTE_FERNBEDIENUNGEN.x)
	if pix.hat_animation("springen"):
		await pix.geste("springen")
	pix.visible = false  # in der Kiste: er wühlt
	await get_tree().create_timer(1.3).timeout
	if not is_instance_valid(pix):
		return
	pix.visible = true
	if is_instance_valid(_mitbringsel_bild):
		_mitbringsel_bild.visible = true
		_traegt(pix, Vector2(-14, -14))  # im Maul
	await pix.laufen_zu(Vector2(OPA_WERKBANK.x - 50.0, OPA_WERKBANK.y + 6.0), 110.0)
	pix.schauen_zu(WERKBANK_ABLAGE.x)
	_getragen_von = null
	if is_instance_valid(_mitbringsel_bild):
		var t := _mitbringsel_bild.create_tween()
		t.tween_property(_mitbringsel_bild, "position", WERKBANK_ABLAGE, 0.5).set_trans(
			Tween.TRANS_QUAD
		)
	await get_tree().create_timer(0.6).timeout
	await pix.laufen_zu(start, 110.0)


## Das Mitbringsel-Bild folgt der Figur (Hand oder Maul), bis _getragen_von wechselt.
func _traegt(figur: Node2D, versatz: Vector2) -> void:
	_getragen_von = figur
	while (
		_getragen_von == figur and is_instance_valid(figur) and is_instance_valid(_mitbringsel_bild)
	):
		var spr := figur.get_node_or_null("Sprite2D") as Sprite2D
		var v := (
			Vector2(-versatz.x if spr and spr.flip_h else versatz.x, versatz.y)
			* absf(figur.scale.y)
		)
		_mitbringsel_bild.position = figur.position + v
		await get_tree().process_frame


## Opa trägt das Mitbringsel zur Werkbank und stellt es neben den Eierkarton (R5-AN-69, R5-W2-34).
var _mitbringsel_bild: Sprite2D


func _mitbringsel_abgeben(nr: int) -> void:
	if angekommen(nr):
		return
	var sn := Bauplan.gegenstand_script_name(MITBRINGSEL[nr])
	var item = I.get_item_instance(sn)
	var bild: Texture2D = item.texture if is_instance_valid(item) else null
	await Spiel.abgeben(sn)
	Zustand.setze("ZS%d_MITBRINGSEL_ABGEGEBEN" % nr)
	if nr == 1:
		Zustand.setze("ZS1_EI_ABGEGEBEN")  # älterer Name, steht in Spielständen und Tests
	if Spiel.testmodus or E.cutscene_skipped or not has_character("Opa") or bild == null:
		return
	await C.Opa.walk_to(OPA_WERKBANK)
	C.Opa.schauen_zu(WERKBANK_ABLAGE.x)
	# Opas Bogen hat kein „benutzen“; seine Werkbank-Bewegung legt das Mitbringsel ab
	# (Codex-Tiefenreview 05.12., vorher fiel die Geste still weg).
	if C.Opa.hat_animation("werkbank"):
		await C.Opa.geste_halten("werkbank", 1.2)  # Schleife: kurz werkeln, dann liegt es da
	_mitbringsel_bild = Sprite2D.new()
	_mitbringsel_bild.texture = bild
	_mitbringsel_bild.centered = true
	_mitbringsel_bild.offset = Vector2(0, -bild.get_height() / 2.0)
	_mitbringsel_bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_mitbringsel_bild.position = WERKBANK_ABLAGE
	_mitbringsel_bild.z_index = 40
	_mitbringsel_bild.scale = Vector2.ONE * float(MITBRINGSEL_SKALA.get(nr, 1.0))
	add_child(_mitbringsel_bild)


func zs_drehknopf(nr: int) -> void:
	if not await _vor_dem_drehknopf(nr):
		return
	var d: Dictionary = ZS_DREHKNOPF[nr]
	if not Zustand.ist("ZS%d_GEPACKT" % nr):
		await _zeilen(d.tasche)
		await _reste_in_die_fundkiste()
		await Spiel.reisetasche_packen(nr)
		Zustand.setze("ZS%d_GEPACKT" % nr)
		await _zeilen(d.abschied)
		Spielstand.autospeichern()
		return
	await _zeilen(d.kanal)
	if Spiel.abschnitt_gebaut(d.welt):
		await Spiel.welt_beginnen(d.welt)
	else:
		Spiel.ausbau_ende(d.ende)


## R5-W2-36, R5-W1-26 (Sebastian, 03.12.2026): Reste der Welt, die nicht mitreisen (Startpass,
## Messbecher, leerer Tarifvertrag …), verschwinden nicht still. Zu Opas Satz „Was nicht mitkommt,
## kommt in die Fundkiste“ legt Max sie sichtbar hinein; ein paar liegen danach obenauf.
func _reste_in_die_fundkiste() -> void:
	var reste: Array[String] = []
	for sn: String in C.Max.inventory.keys():
		if (
			sn in CQReisetasche.PFLICHT
			or sn == CQReisetasche.TASCHE_SELBST
			or sn == Spiel.PIXEL_FELD
			or Bauplan.gegenstand(sn).get("reist_mit", false)
		):
			continue
		reste.append(sn)
	if reste.is_empty():
		return
	var kiste := get_hotspot("Fundkiste")
	if not Spiel.testmodus and C.player == C.Max and is_instance_valid(kiste):
		await C.Max.laufen_zu(FUNDKISTE_GEHE)
		C.Max.schauen_zu(kiste.global_position.x)
		await Spiel.max_geste("benutzen")
	for sn in reste:
		await Spiel.abgeben(sn)
	Klang.geraeusch("inventar")
	var oben: Array = Zustand.wert("FUNDKISTE_OBENAUF", [])
	oben = (reste + oben).slice(0, 3)
	Zustand.setze_wert("FUNDKISTE_OBENAUF", oben)
	_fundkiste_obenauf()


## PF-G06: Was Max aus den Welten mitgebracht hat, bleibt auf der Werkbank liegen und ist in jedem späteren
## Zwischenspiel zu sehen (kleine Sprites aus tools/nacharbeit/werkbank_ablage.py). Das Mitbringsel der laufenden
## Übergabe zeigt bis zum nächsten Betreten des Raums das große Bild (_mitbringsel_bild), nicht doppelt.
const ABLAGE_PLAETZE := {1: Vector2(90, 190), 2: Vector2(103, 190), 3: Vector2(133, 190)}


func _werkbank_ablage() -> void:
	var alt := get_node_or_null("WerkbankAblage")
	if alt:
		alt.free()
	var nr_jetzt := zwischenspiel()
	if nr_jetzt == 0:
		return
	var knoten := Node2D.new()
	knoten.name = "WerkbankAblage"
	add_child(knoten)
	for nr in ABLAGE_PLAETZE:
		if (
			nr > nr_jetzt
			or not angekommen(nr)
			or (nr == nr_jetzt and is_instance_valid(_mitbringsel_bild))
		):
			continue
		var bild := Sprite2D.new()
		bild.texture = load("res://grafik/props/werkbank_%s.png" % MITBRINGSEL[nr])
		bild.centered = true
		bild.offset = Vector2(0, -bild.texture.get_height() / 2.0)
		bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		bild.position = ABLAGE_PLAETZE[nr]
		knoten.add_child(bild)


## Gehe-Punkt der Fundkiste (tools/layout/prolog.yaml, dachboden.hotspots.fundkiste)
const FUNDKISTE_GEHE := Vector2(255, 258)
## Oberkante der Kiste im Bild (Rechteck 152, 207, 70 × 48)
const FUNDKISTE_OBEN: Array[Vector2] = [Vector2(166, 206), Vector2(187, 204), Vector2(208, 206)]


func _fundkiste_obenauf() -> void:
	var alt := get_node_or_null("FundkisteObenauf")
	if alt:
		alt.free()
	var oben: Array = Zustand.wert("FUNDKISTE_OBENAUF", [])
	if oben.is_empty() or not (zwischenspiel() > 0 or Zustand.ist("FINALE")):
		return
	var knoten := Node2D.new()
	knoten.name = "FundkisteObenauf"
	add_child(knoten)
	for i in oben.size():
		var gegenstand: PopochiuInventoryItem = I.get_item_instance(str(oben[i]))
		if not is_instance_valid(gegenstand):
			continue
		if gegenstand.has_method("aussehen_anpassen"):
			gegenstand.aussehen_anpassen()  # Bild wie in der Leiste (Prüffund 1420)
		if gegenstand.texture == null:
			continue
		var bild := Sprite2D.new()
		bild.texture = gegenstand.texture
		bild.scale = Vector2(0.5, 0.5)
		bild.offset = Vector2(0, -bild.texture.get_height() / 2.0)
		bild.position = FUNDKISTE_OBEN[i]
		bild.rotation_degrees = [-12.0, 6.0, 15.0][i]
		bild.z_index = 1
		knoten.add_child(bild)


func _zeilen(zeilen: Array) -> void:
	await Spiel.szene(zeilen.map(func(z): return Spiel.z(z.split("_")[2], z)))

#endregion
