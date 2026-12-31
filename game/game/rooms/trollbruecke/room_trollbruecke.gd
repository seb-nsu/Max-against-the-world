@tool
extends CQRaum
# Raum „Trollbruecke“ (trollbruecke). Angelegt vom Godot-Bau nach dem Bauplan; ab hier handgeschrieben.
# CQRaum stellt Spieler und Figuren auf, wendet den Zustand an und speichert automatisch.
# Eigene Szenen: _raum_betreten() und _nach_uebergang() überschreiben.

const Data := preload("room_trollbruecke_state.gd")

var state: Data = load("res://game/rooms/trollbruecke/room_trollbruecke.tres")

var _erster_besuch := false


func _raum_betreten(erster_besuch: bool) -> void:
	_erster_besuch = erster_besuch


## Erstes Betreten (skript/welt-1.md, Troll-Brücke 1210–1230): Waldemar hält Max vorsorglich an.
func _erste_szene() -> void:
	if not _erster_besuch:
		return
	_erster_besuch = false
	await (
		Spiel
		. szene(
			[
				Spiel.z("WAL", "W1_BRUE_WAL_1210"),
				Spiel.z("MAX", "W1_BRUE_MAX_1220"),
				Spiel.z("WAL", "W1_BRUE_WAL_1230"),
			]
		)
	)


func _nach_uebergang() -> void:
	await _erste_szene()


## Reihenfolge auf der Brücke (Paragraf 1): klein (Pixel im Fell), mittel, groß.
const REIHE := ["Pixel", "SchmiedeZiege", "XxlZiege"]


## Wer schon auf der Brücke steht (W1_R4A_REIHE), steht in der Mitte; R3 gilt, sobald Pixel
## im Fell steckt und beide Ziegen da sind.
func _zustand_anwenden() -> void:
	super()
	var n := reihe()
	if Zustand.geloest("R4a") and not Zustand.geloest("R4c"):
		n = 3
	if Zustand.geloest("R4c"):
		n = 0
	for i in n:
		if has_character(REIHE[i]):
			Spiel.hinstellen(C.get_character(REIHE[i]), _brueckenplatz(i))
	if n < 3 and has_character("XxlZiege") and not (C.XxlZiege as CQFigur).is_moving:
		C.XxlZiege.schauen_zu(
			C.XxlZiege.position.x + (-100.0 if C.XxlZiege.position.x > 320.0 else 100.0)
		)
	_xxl_dahinter()
	# Waldemar ist zum Singen im Zauberwald, bis die Rosen offen sind (Review 17.11., Niesrosen)
	if Zustand.ist("W1_WALDEMAR_SINGT") and not Zustand.geloest("R7"):
		Spiel.figur_hier("Waldemar", false)
	# Nach den Rosen (R7) ist er wieder auf seiner Brücke (AP-04, R5-W1-41)
	if (
		Zustand.geloest("R7")
		and not has_character("Waldemar")
		and layout_platz("Waldemar") != Vector2.INF
	):
		Spiel.figur_hier("Waldemar", true, layout_platz("Waldemar"))
	if has_character("Waldemar"):
		C.Waldemar.baden(Zustand.geloest("R4c"))
	if (
		not Zustand.geloest("R3")
		and Zustand.ist("W1_PIXEL_IM_FELL")
		and has_character("SchmiedeZiege")
		and has_character("XxlZiege")
	):
		Zustand.loese("R3")


## R5-AN-58: Plätze auf der Brücke nebeneinander statt übereinander; die XXL-Ziege bleibt am linken
## Brückenkopf, sonst verdeckt sie Waldemar und die kleine Ziege. Rechts von Pixel bleiben gut 40 Pixel frei:
## Dort steht der Zuber, wenn Waldemar badet (vorher stand Pixel davor und verdeckte ihn, 30.12.2026).
## Die XXL-Ziege steht mit allen vier Hufen auf dem Weg vor der Rampe: Ihre Beine sind 120 Pixel weit auseinander,
## auf dem schrägen Stück hingen die hinteren über der Wiese (31.12.2026).
const BRUECKE_VERSATZ := [2.0, -54.0]
const XXL_AM_WEG := Vector2(112, 195)
const DECK := [Vector2(398, 178), Vector2(204, 178)]  # so kommt man über die Brücke, ohne auf der Mauer zu laufen


func _brueckenplatz(i: int) -> Vector2:
	if i >= BRUECKE_VERSATZ.size():
		return XXL_AM_WEG
	return get_marker_position("BrueckeMitte") + Vector2(BRUECKE_VERSATZ[i], 0)


## Die Figur geht sichtbar auf die Brücke (vorher sprang sie zwischen zwei Bildern dorthin).
func _geht_auf_die_bruecke(sn: String, i: int) -> void:
	if Spiel.testmodus or E.cutscene_skipped or not has_character(sn):
		return
	var f := C.get_character(sn)
	if not f is CQFigur:
		return
	var anim := "gehen" if f.hat_animation("gehen") else "walk"
	if i == 2 and C.Max.position.x < 222.0:
		# Wo sie hinwill, steht oft noch Max; sonst verschwindet er hinter ihr
		C.Max.walk_to(get_marker_position("BrueckeMitte") + Vector2(10, -1))
	if f.position.x > DECK[0].x:  # die XXL-Ziege wartet rechts der Brücke
		for ziel: Vector2 in DECK:
			await f.laufen_zu(ziel, 75.0, anim)
	await f.laufen_zu(_brueckenplatz(i), 60.0, anim)
	f.schauen_zu(get_marker_position("BrueckeMitte").x + 200.0)
	_xxl_dahinter()


## Am Weg steht die XXL-Ziege hinter allen anderen: Wer aus dem Dorf kommt oder dorthin geht, läuft vor ihr
## vorbei. Sonst wäre Max bei der Ankunft hinter ihr nicht zu sehen (31.12.2026).
func _xxl_dahinter() -> void:
	if has_character("XxlZiege"):
		var am_weg: bool = C.XxlZiege.position.distance_to(XXL_AM_WEG) < 3.0
		C.XxlZiege.z_index = -1 if am_weg else 0


func _on_room_exited() -> void:
	super()
	if has_character("XxlZiege"):
		C.XxlZiege.z_index = 0


func reihe() -> int:
	return int(Zustand.wert("W1_R4A_REIHE", 0))


## Rätsel 3 und 4 betreffen mehrere Figuren (CQFigur ruft das vor allem anderen auf).
func figur_benutzt(figur: PopochiuCharacter, item: PopochiuInventoryItem) -> bool:
	var sn := figur.script_name
	if item == null:
		if Spiel.ist_pixel():
			if (
				sn in ["SchmiedeZiege", "XxlZiege"]
				and Zustand.geloest("R4a")
				and Zustand.ist("W1_SATZUNG_VORGELESEN")
				and not Zustand.geloest("R4b")
			):
				await Spiel.hingehen(figur)
				await _uebersetzen(sn)
				return true
			# GD-W1-12: Ziege ansprechen, bevor Max ihren Text vorgelesen hat
			if (
				sn in ["SchmiedeZiege", "XxlZiege"]
				and not Zustand.ist("W1_SATZUNG_VORGELESEN")
				and not Zustand.geloest("R4b")
			):
				await Spiel.hingehen(figur)
				await Spiel.sagen("PIX", "W1_BRUE_PIX_0670")
				return true
			return false
		var ziege := (
			sn in ["SchmiedeZiege", "XxlZiege"]
			or (sn == "Pixel" and Zustand.ist("W1_PIXEL_IM_FELL"))
		)
		if ziege and not Zustand.geloest("R4a"):
			await _auf_die_bruecke(sn)
			return true
		return false
	match [sn, item.script_name]:
		["Pixel", "ZiegenfellVorleger"]:
			await _fell_anlegen()
			return true
		["Waldemar", "Eimer"]:
			await Spiel.hingehen(figur)
			await _eimer_auf_waldemar()
			return true
	return false


## R3, dritte Ziege (0410–0460)
func _fell_anlegen() -> void:
	await Spiel.hingehen(C.Pixel)
	await (
		Spiel
		. szene(
			[
				Spiel.abgeben.bind("ZiegenfellVorleger"),
				Spiel.z("PIX", "W1_BRUE_PIX_0410"),
				Spiel.z("MAX", "W1_BRUE_MAX_0420"),
				_fell_wechseln.bind(true),
				Spiel.z("PIX", "W1_BRUE_PIX_0430"),
				Spiel.z("WAL", "W1_BRUE_WAL_0440"),
				Spiel.z("MAX", "W1_BRUE_MAX_0450"),
				Spiel.z("WAL", "W1_BRUE_WAL_0460"),
			]
		)
	)
	await Spiel.abgeben("ZiegenfellVorleger")
	Zustand.setze("W1_PIXEL_IM_FELL")
	_zustand_anwenden()


## R4a: Max schickt eine Ziege auf die Brücke (0470–0530), danach fehlen die Sätze (0610–0640).
func _auf_die_bruecke(sn: String) -> void:
	if not Zustand.geloest("R3"):
		await Spiel.sagen("MAX", "W1_BRUE_MAX_0470")
		return
	var n := reihe()
	if REIHE.find(sn) < n:
		await Spiel.ersatz()  # steht schon auf der Brücke
		return
	if REIHE[n] != sn:
		await Spiel.sagen("WAL", "W1_BRUE_WAL_0480" if n == 0 else "W1_BRUE_WAL_0490")
		Zustand.setze_wert("W1_R4A_REIHE", 0)
		_zustand_anwenden()
		return
	await _geht_auf_die_bruecke(sn, n)
	Zustand.setze_wert("W1_R4A_REIHE", n + 1)
	_zustand_anwenden()
	match n:
		0:
			await Spiel.sagen("PIX", "W1_BRUE_PIX_0500")
			await Spiel.sagen("WAL", "W1_BRUE_WAL_0510")
		1:
			await Spiel.sagen("WAL", "W1_BRUE_WAL_0520")
		2:
			await Spiel.sagen("WAL", "W1_BRUE_WAL_0530")
			await (
				Spiel
				. szene(
					[
						Zustand.loese.bind("R4a"),
						Spiel.z("ZIE", "W1_BRUE_ZIE_0610"),
						Spiel.z("WAL", "W1_BRUE_WAL_0620"),
						Spiel.z("MAX", "W1_BRUE_MAX_0630"),
						Spiel.z("PIX", "W1_BRUE_PIX_0640"),
					]
				)
			)
			Zustand.loese("R4a")


## R4b: Max liest die Sätze vor (0650), Pixel sagt seinen selbst (0660, 0670). Vom Schild.
func vorlesen() -> void:
	await (
		Spiel
		. szene(
			[
				Spiel.z("MAX", "W1_BRUE_MAX_0650"),
				Zustand.setze.bind("W1_SATZUNG_VORGELESEN"),
				Spiel.z("PIX", "W1_BRUE_PIX_0660"),
				Spiel.z("WAL", "W1_BRUE_WAL_0670"),
			]
		)
	)
	Zustand.setze("W1_SATZUNG_VORGELESEN")


## R4b: Pixel übersetzt; der erste Versuch je Ziege geht schief, der zweite folgt direkt (0680–0810).
func _uebersetzen(sn: String) -> void:
	var schluessel := "W1_R4B_ZIE_VERSUCHE" if sn == "SchmiedeZiege" else "W1_R4B_XXL_VERSUCHE"
	var n: int = int(Zustand.wert(schluessel, 0))
	if n >= 2:
		await Spiel.ersatz()
		return
	var zeilen := {
		"SchmiedeZiege":
		[
			[
				["PIX", "W1_BRUE_PIX_0680"],
				["ZIE", "W1_BRUE_ZIE_0690"],
				["WAL", "W1_BRUE_WAL_0700"],
				["PIX", "W1_BRUE_PIX_0710"]
			],
			[["PIX", "W1_BRUE_PIX_0720"], ["ZIE", "W1_BRUE_ZIE_0730"], ["WAL", "W1_BRUE_WAL_0740"]],
		],
		"XxlZiege":
		[
			[
				["PIX", "W1_BRUE_PIX_0750"],
				["XXL", "W1_BRUE_XXL_0760"],
				["WAL", "W1_BRUE_WAL_0770"],
				["PIX", "W1_BRUE_PIX_0780"]
			],
			[["PIX", "W1_BRUE_PIX_0790"], ["XXL", "W1_BRUE_XXL_0800"], ["WAL", "W1_BRUE_WAL_0810"]],
		],
	}
	# Prüffund 223: Nach dem missglückten ersten Versuch (0710 bzw. 0780) folgt der zweite gleich,
	# statt auf einen weiteren Klick zu warten.
	var schritte := []
	for v in range(n, 2):
		for zl in zeilen[sn][v]:
			if zl[1] == "W1_BRUE_ZIE_0690":
				schritte.append(_ziege_stuermt)
			schritte.append(Spiel.z(zl[0], zl[1]))
			if zl[1] == "W1_BRUE_WAL_0700":
				schritte.append(func(): _ziege_trottet_zurueck())
	Zustand.setze_wert(schluessel, 2)
	await Spiel.szene(schritte)
	if (
		int(Zustand.wert("W1_R4B_ZIE_VERSUCHE", 0)) >= 2
		and int(Zustand.wert("W1_R4B_XXL_VERSUCHE", 0)) >= 2
	):
		await (
			Spiel
			. szene(
				[
					Spiel.z("MAX", "W1_BRUE_MAX_0820"),
					Zustand.loese.bind("R4b"),
					Spiel.z("WAL", "W1_BRUE_WAL_0910"),
					Spiel.z("WAL", "W1_BRUE_WAL_0920"),
				]
			)
		)
		Zustand.loese("R4b")


## „MÄH!“: Die Schmiedeziege stürmt auf Waldemar und sein Regelbuch los (Regie W1_BRUE_ZIE_0690) und trottet
## danach zurück auf ihren Platz; vorher rettete er das Buch vor einer Ziege, die sich nicht rührte (30.12.2026).
func _ziege_stuermt() -> void:
	var z := C.get_character("SchmiedeZiege") as CQFigur
	if not CQFigur.gesten_aus() and z != null and has_character("SchmiedeZiege"):
		await z.laufen_zu(Vector2(C.Waldemar.position.x - 84.0, 178.0), 150.0, "gehen")
		z.blick_fest = "rechts"  # sie meckert das Buch an, nicht Pixel hinter ihr


func _ziege_trottet_zurueck() -> void:
	var z := C.get_character("SchmiedeZiege") as CQFigur
	if not CQFigur.gesten_aus() and z != null and has_character("SchmiedeZiege"):
		z.blick_fest = ""
		await z.laufen_zu(_brueckenplatz(REIHE.find("SchmiedeZiege")), 60.0, "gehen")
		z.schauen_zu(C.Waldemar.position.x)


## R4c: Eimer mit Wasser auf Waldemar (0940–1050).
func _eimer_auf_waldemar() -> void:
	if Zustand.wert("W1_EIMER", "leer") != "mit_wasser":
		await Spiel.sagen("WAL", "W1_BRUE_WAL_0940")
		return
	if Zustand.geloest("R4c"):
		await Spiel.sagen("WAL", "W1_BRUE_WAL_1050")
		return
	if not Zustand.geloest("R4b"):
		await Spiel.sagen("WAL", "W1_BRUE_WAL_1060")  # offene-punkte.md G12
		return
	await (
		Spiel
		. szene(
			[
				Spiel.z("MAX", "W1_BRUE_MAX_0950"),
				Spiel.z("WAL", "W1_BRUE_WAL_0960"),
				C.Waldemar.ins_bad,
				Spiel.z("WAL", "W1_BRUE_WAL_0970"),
				Spiel.z("MAX", "W1_BRUE_MAX_0980"),
				Spiel.z("PIX", "W1_BRUE_PIX_0990"),
				Spiel.z("WAL", "W1_BRUE_WAL_1000"),
				_ziege_geht_heim,  # „Leihgaben sind zurückzugeben.“
				Zustand.setze_wert.bind("W1_EIMER", "leer"),
				Spiel.z("PIX", "W1_BRUE_PIX_1010"),
				Spiel.z("MAX", "W1_BRUE_MAX_1020"),
				Spiel.z("PIX", "W1_BRUE_PIX_1030"),
				_fell_wechseln.bind(false),
			]
		)
	)
	await Spiel.abgaenge_zu_ende(["SchmiedeZiege"])
	await _r4c_setzen()


## Die Schmiedeziege trottet vor der großen Ziege den Weg nach links zurück.
func _ziege_geht_heim() -> void:
	Spiel.geht_ab("SchmiedeZiege", [Vector2(120, 196), Vector2(-70, 214)], 55.0)


## Max bückt sich zu Pixel und zieht ihm das Fell an oder aus (vorher wechselte es von selbst).
func _fell_wechseln(an: bool) -> void:
	var mx := C.get_character("Max") as CQFigur
	if CQFigur.gesten_aus() or mx == null or not has_character("Max"):
		Zustand.setze("W1_PIXEL_IM_FELL", an)
		if an:
			_zustand_anwenden()
		return
	mx.schauen_zu(C.Pixel.position.x)
	mx.geste("aufheben", false)
	await get_tree().create_timer(mx.bild_zeit("aufheben", 7)).timeout
	Zustand.setze("W1_PIXEL_IM_FELL", an)
	if an:
		_zustand_anwenden()
	else:
		(C.Pixel as CQFigur).grafik_laden("")
	while mx.geste_laeuft:
		await get_tree().process_frame


func _r4c_setzen() -> void:
	Zustand.setze_wert("W1_EIMER", "leer")
	Zustand.setze("W1_PIXEL_IM_FELL", false)
	await Spiel.geben("ZiegenfellVorleger")
	Zustand.loese("R4c")
	Zustand.setze("W1_ZIEGEN_FOLGEN", false)  # Begleiter-Schalter endet mit R4
	_zustand_anwenden()


## Vor dem Märchen (R4) kommt niemand an Waldemar vorbei: Er steht am rechten Brückenende, und wer
## weiter will, bleibt vor ihm stehen und sagt die Sperrzeile (Sebastian, 14. November 2026: Max lief
## vorher über die Brücke).
const SPERRE_ABSTAND := 40.0
var _sperre_gesagt := 0.0


func _process(delta: float) -> void:
	super(delta)
	if (
		Engine.is_editor_hint()
		or Zustand.geloest("R4")
		or not is_instance_valid(C.player)
		or not has_character("Waldemar")
	):
		return
	_sperre_gesagt = maxf(0.0, _sperre_gesagt - delta)
	var grenze: float = C.Waldemar.position.x - SPERRE_ABSTAND
	var p: Vector2 = C.player.position
	if p.x > grenze and p.y < 250.0:
		C.player.stop_walking()
		C.player.position = Vector2(grenze, clampf(p.y, 173.0, 180.0))
		C.player.sync_buffered_position()
		# GD-W1-13: Wer nur zu Waldemar geht (reden, etwas geben), hört die Sperr-Zeile nicht
		if (
			_sperre_gesagt <= 0.0
			and Spiel.in_szene == 0
			and not Spiel.testmodus
			and Spiel.hingehen_ziel != C.Waldemar
		):
			_sperre_gesagt = 6.0
			Spiel.sagen("MAX", "W1_BRUE_MAX_0190")
