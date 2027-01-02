@tool
extends CQFigur
# Figur „SchmiedeZiege“ (schmiede_ziege). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload("character_schmiede_ziege_state.gd")
var state: Data = load("res://game/characters/schmiede_ziege/character_schmiede_ziege.tres")


## Max benutzt die Ziege: wie „Kann ich die Ziege haben?“ beim Schmied (0270–0300), solange sie
## noch in der Schmiede wohnt; sonst kaut sie nur weiter (0102).
func _on_click() -> void:
	if not Zustand.ist("W1_ZIEGE_FOLGT") and room.has_character("Schmied"):
		await Spiel.hingehen(self)
		var d = D.get_instance("Schmied")
		if is_instance_valid(d):
			d.build_options()
		if is_instance_valid(d) and d.get_option("0270"):
			d.get_option("0270").used = true
		await (
			Spiel
			. szene(
				[
					Spiel.z("MAX", "W1_SCHM_MAX_0270"),
					Spiel.z("SCH", "W1_SCHM_SCH_0280"),
					Spiel.z("ZIE", "W1_SCHM_ZIE_0290"),
					Spiel.z("PIX", "W1_SCHM_PIX_0300"),
				]
			)
		)
		Zustand.setze("W1_ZIEGE_FOLGT")
		room._zustand_anwenden()
		return
	if C.player != self and not Spiel.ist_pixel():
		await Spiel.sagen("MAX", "W1_WECH_MAX_0102")  # GD-W1-08: statt „Miau? Miau.“
		return
	await super()


## Krug: Melken (Rätsel 6a), Thunfischdose: 0500.
func _on_item_used(item: PopochiuInventoryItem) -> void:
	match item.script_name:
		"Krug":
			await Spiel.hingehen(self)
			await melken()
		"Thunfischdose":
			await Spiel.hingehen(self)
			await Spiel.sagen("MAX", "W1_SCHM_MAX_0500")
		_:
			await super(item)


## Melken erst nach Alwins Rezept (0430 vorher), einmal und nie wieder (0440–0480, dann 0490).
func melken() -> void:
	if not Zustand.ist("W1_REZEPT_BEKANNT"):
		await Spiel.sagen("MAX", "W1_SCHM_MAX_0430")
		return
	if Zustand.ist("W1_MELK_SCHWUR"):
		await Spiel.sagen("MAX", "W1_SCHM_MAX_0490")
		return
	var schritte := [
		_melken_zeigen.bind(true),
		Spiel.z("MAX", "W1_SCHM_MAX_0440"),
		Spiel.z("ZIE", "W1_SCHM_ZIE_0450"),
		_melken_zeigen.bind(false),
		Zustand.setze.bind("W1_MELK_SCHWUR", true),
		Spiel.z("MAX", "W1_SCHM_MAX_0460"),
		Spiel.z("PIX", "W1_SCHM_PIX_0470"),
	]
	if is_instance_valid(room) and room.has_character("Schmied"):
		schritte.append(Spiel.z("SCH", "W1_SCHM_SCH_0480"))
	await Spiel.szene(schritte)
	_melken_zeigen(false)  # falls übersprungen
	Zustand.setze("W1_MELK_SCHWUR")


## R5-AN-76: Die Geste „melken“ enthält die Ziege. Die Raum-Ziege ist so lange unsichtbar (wie Minka
## bei minka_umgarnen), und Max melkt über 0440 bis nach dem „MÄÄÄH“, statt nach einer Sekunde
## aufzustehen.
const MELKEN_PLATZ := Vector2(-47, 0)  # vom Fußpunkt der Ziege zu Max, Blattpixel
const ABSTAND_DANACH := Vector2(-84, 0)


func _melken_zeigen(an: bool) -> void:
	var m := C.player as CQFigur
	if not an:
		var stand_auf := is_instance_valid(m) and m.geste_laeuft
		if stand_auf:
			if not CQFigur.gesten_aus() and not E.cutscene_skipped:
				CQW1Krug.hinstellen(m)
			m.geste_ende()
		visible = true
		# Sie schaut weiter dorthin, wohin sie beim Melken schaute; er tritt einen Schritt zurück, damit er nicht in
		# ihr steht
		if stand_auf and not CQFigur.gesten_aus():
			schauen_zu(position.x + 100.0)
			await m.laufen_zu(position + ABSTAND_DANACH * scale.y, 90.0, "walk", true)
			m.schauen_zu(position.x)
			await m.geste("aufheben", true, "", -1, 10)  # Er nimmt den Krug mit (CQW1Krug)
		return
	if CQFigur.gesten_aus() or not is_instance_valid(m) or not m.hat_animation("melken"):
		return
	# Im Blatt kniet Max links von der Ziege: Er stellt sich so hin, dass die gezeichnete Ziege genau auf der im Raum
	# liegt (Fund B1 der zweiten Gegenprüfung: sie sprang vorher zur Seite und drehte sich um)
	await m.laufen_zu(position + MELKEN_PLATZ * scale.y, 110.0)
	if CQFigur.gesten_aus():
		return
	m.schauen_zu(position.x + 100.0)
	visible = false
	m.geste_halten("melken", 120.0, false)
