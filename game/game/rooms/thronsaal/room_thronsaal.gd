@tool
extends CQRaum
# Raum „Thronsaal“ (thronsaal). Angelegt vom Godot-Bau nach dem Bauplan; ab hier handgeschrieben.
# CQRaum stellt Spieler und Figuren auf, wendet den Zustand an und speichert automatisch.
# Eigene Szenen: _raum_betreten() und _nach_uebergang() überschreiben.

const Data := preload("room_thronsaal_state.gd")

var state: Data = load("res://game/rooms/thronsaal/room_thronsaal.tres")

var _erster_besuch := false


func _raum_betreten(erster_besuch: bool) -> void:
	_erster_besuch = erster_besuch
	_stab_varianten()


## Moderwort-Stab (Phase 3, Sebastian 14.12.): Nach dem Niesen hat Moderwort keinen Stab mehr, Zeldina hält
## ihn. Während der Kochlöffel-Szene (0280–0340) zaubert er mit dem Löffel; danach bekommt Max den Löffel
## zurück (_r13_setzen). Eigene Bild-Varianten (tools/nacharbeit/stufe_c_welt1.py, nr_90018).
func _stab_varianten(loeffel := false) -> void:
	var stab_weg := Zustand.ist("W1_MOD_GENIEST")
	var mit_loeffel := loeffel or (Zustand.ist("W1_MOD_KAESE") and not Zustand.geloest("R13"))
	var mod := ""
	if mit_loeffel:
		mod = "moderwort_kochloeffel"
	elif stab_weg:
		mod = "moderwort_ohne_stab"
	_variante("Moderwort", mod)
	_variante("Zeldina", "zeldina_stab" if stab_weg else "")


func _variante(sn: String, variante: String) -> void:
	if not has_character(sn):
		return
	var c = C.get_character(sn)
	if not c is CQFigur or not c.is_inside_tree():
		return
	if c.grafik_variante != variante:
		c.grafik_laden(variante)


## Ankunft (THRO 0010–0060), das Duell beginnt.
func _nach_uebergang() -> void:
	if not _erster_besuch:
		return
	_erster_besuch = false
	var schritte := [
		Spiel.z("MOD", "W1_THRO_MOD_0010"),
		Spiel.z("MAX", "W1_THRO_MAX_0020"),
		Spiel.z("MOD", "W1_THRO_MOD_0030"),
	]
	if has_character("Zeldina"):
		schritte.append(Spiel.z("ZEL", "W1_THRO_ZEL_0040"))
	schritte.append_array([Spiel.z("MOD", "W1_THRO_MOD_0050"), Spiel.z("MAX", "W1_THRO_MAX_0060")])
	await Spiel.szene(schritte)


## Rätsel 13: Socke voller Pollen (0240–0270), dann der Kochlöffel als Ersatzstab (0280–0340).
func figur_benutzt(figur: PopochiuCharacter, item: PopochiuInventoryItem) -> bool:
	if figur.script_name != "Moderwort" or item == null or Zustand.geloest("R13"):
		return false
	match item.script_name:
		"Socke" when Zustand.geloest("R7") and not Zustand.ist("W1_MOD_GENIEST"):
			await Spiel.hingehen(figur)
			await (
				Spiel
				. szene(
					[
						Spiel.z("MAX", "W1_THRO_MAX_0240"),
						Spiel.z("MOD", "W1_THRO_MOD_0250"),
						Zustand.setze.bind("W1_MOD_GENIEST", true),
						_stab_fliegt,
						Spiel.z("ZEL", "W1_THRO_ZEL_0260"),
						Spiel.z("MOD", "W1_THRO_MOD_0270"),
					]
				)
			)
			Zustand.setze("W1_MOD_GENIEST")
			return true
		"Kochloeffel" when not Zustand.ist("W1_MOD_GENIEST"):
			# Bauplan hat 0210 (vor dem Niesen) und 0280 ohne Bedingung: hier entscheiden
			await Spiel.hingehen(figur)
			await Spiel.sagen("MOD", "W1_THRO_MOD_0210")
			return true
		"Kochloeffel" when not Zustand.ist("W1_MOD_KAESE"):
			await Spiel.hingehen(figur)
			await (
				Spiel
				. szene(
					[
						Spiel.z("MAX", "W1_THRO_MAX_0280"),
						Spiel.abgeben.bind("Kochloeffel"),
						_stab_varianten.bind(true),
						Spiel.z("MOD", "W1_THRO_MOD_0290"),
						_loeffel_zaubern.bind(figur),
						_fluch_wird_kaese.bind(figur),
						Spiel.z("MOD", "W1_THRO_MOD_0300"),
						Spiel.z("MAX", "W1_THRO_MAX_0310"),
						Spiel.z("MOD", "W1_THRO_MOD_0320"),
						Spiel.z("PIX", "W1_THRO_PIX_0330"),
						Spiel.z("MOD", "W1_THRO_MOD_0340"),
					]
				)
			)
			await Spiel.abgeben("Kochloeffel")
			Zustand.setze("W1_MOD_KAESE")
			return true
	return false


## R5-W1-36 (c): Beim Niesen fliegt der Stab im Bogen aus Moderworts Hand, Zeldina fängt ihn (W1-P02,
## Geste „stab_fangen“: Hand hoch, dann den Stab stolz vor der Brust). Der Stab ist aus Pose 1 des Bogens
## geschnitten (props/w1_zauberstab.png) und steht im Maßstab der Figur.
const STAB := "res://grafik/props/w1_zauberstab.png"
const STAB_IN_DER_HAND := Vector2(58, -197)  # Mitte des Stabs in der ersten Faust, vom Fußpunkt aus (Blattpixel)
const STAB_DREHUNG := 0.89  # Neigung des Stabs in dieser Faust gegenüber dem Stab-Bild (Bogenmaß)
const STAB_FLUG := 0.77  # elf Schritte à 70 ms: der Stab landet, wenn sich die Hand schließt


func _stab_fliegt() -> void:
	_variante("Moderwort", "moderwort_ohne_stab")  # der Stab verlässt seine Hand
	if (
		Spiel.testmodus
		or E.cutscene_skipped
		or CQFigur.gesten_aus()
		or not has_character("Moderwort")
	):
		return
	var z = C.get_character("Zeldina") if has_character("Zeldina") else null
	if not (z is CQFigur and z.hat_animation("stab_fangen")) or not ResourceLoader.exists(STAB):
		return
	var mod: Node2D = C.get_character("Moderwort")
	z.schauen_zu(mod.position.x)
	var links: bool = z.get_node("Sprite2D").flip_h
	var hand: Vector2 = (
		z.position
		+ Vector2(STAB_IN_DER_HAND.x * (-1.0 if links else 1.0), STAB_IN_DER_HAND.y) * z.scale.y
	)
	var stab := Sprite2D.new()
	stab.texture = load(STAB)
	stab.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	stab.flip_h = links
	stab.scale = z.scale
	stab.z_index = 50
	stab.position = mod.position + Vector2(0, -110) * mod.scale.y
	add_child(stab)
	z.geste("stab_fangen", false)
	var a: Vector2 = stab.position
	var oben: Vector2 = a.lerp(hand, 0.5) + Vector2(0, -40)
	var tw := stab.create_tween()
	tw.tween_method(
		func(t: float): stab.position = a.lerp(oben, t).lerp(oben.lerp(hand, t), t),
		0.0,
		1.0,
		STAB_FLUG
	)
	tw.parallel().tween_property(
		stab, "rotation", (TAU * 2.0 + STAB_DREHUNG) * (-1.0 if links else 1.0), STAB_FLUG
	)
	await tw.finished
	# Erst weg, wenn die Faust mit dem Stab wirklich zu sehen ist (die Geste läuft bei Rucklern etwas nach)
	var ap: AnimationPlayer = z.get_node("AnimationPlayer")
	var geduld := 0.3
	while (
		geduld > 0.0
		and ap.current_animation == "stab_fangen"
		and ap.current_animation_position < STAB_FLUG
	):
		geduld -= get_process_delta_time()
		await get_tree().process_frame
	stab.queue_free()  # ab hier hält Zeldina ihn in der Geste
	await get_tree().create_timer(1.2).timeout
	_variante("Zeldina", "zeldina_stab")  # stab_fangen endet mit dem Stab vor der Brust


## Moderwort zaubert mit dem Kochlöffel (Löffel-Pose), dann zischt der Fluch.
func _loeffel_zaubern(figur: Node2D) -> void:
	if figur is CQFigur and figur.hat_animation("zaubern"):
		await figur.geste("zaubern")


## Der Fluch zischt zwischen Moderwort und Max und wird zu einer Scheibe Käse (W1-B22, gemalte
## Bildfolge), dann „Käse?“.
func _fluch_wird_kaese(figur: Node2D) -> void:
	var von: Vector2 = figur.position if is_instance_valid(figur) else Vector2(450, 260)
	var zu: Vector2 = C.Max.position if is_instance_valid(C.Max) else von
	await CQEffekte.bildfolge(
		self,
		"res://grafik/ambiente/effekt_fluch_kaese.png",
		5,
		von.lerp(zu, 0.5) + Vector2(0, -50),
		8.0
	)


## Reden mit Moderwort: nach dem Käse die Option 0350 (Spitzname), dann der Abschluss.
func moderwort_reden() -> void:
	if Zustand.geloest("R13"):
		await Spiel.ersatz()  # 0630 gehört seit G25 in den Abschluss
		return
	if not Zustand.ist("W1_MOD_KAESE"):
		# R5-W1-31: je Phase eine Zeile statt der Ersatzzeile (erst der Stab, dann der Löffel)
		if Zustand.ist("W1_MOD_GENIEST"):
			await Spiel.sagen("MOD", "W1_THRO_MOD_0197")
		else:
			await Spiel.sagen("MAX", "W1_THRO_MAX_0195")
		return
	await (
		Spiel
		. szene(
			[
				Spiel.z("MAX", "W1_THRO_MAX_0350"),
				Spiel.z("MOD", "W1_THRO_MOD_0360"),
				Spiel.z("MAX", "W1_THRO_MAX_0370"),
				Spiel.z("MOD", "W1_THRO_MOD_0380"),
				Spiel.z("ZEL", "W1_THRO_ZEL_0390"),
				Spiel.z("MOD", "W1_THRO_MOD_0400"),
				Spiel.z("MOD", "W1_THRO_MOD_0410"),
				_r13_setzen,
				Spiel.z("MAX", "W1_THRO_MAX_0420"),
			]
		)
	)
	await _r13_setzen()
	await abschluss()


func _r13_setzen() -> void:
	if Zustand.geloest("R13"):
		return
	await Spiel.geben("Kochloeffel")
	Zustand.loese("R13")
	_stab_varianten()


## Abschluss der Welt (0510–0550, 0620, 0630, 0560–0610; G25) und Übergang ins Zwischenspiel 1.
func abschluss() -> void:
	var ohne_pfote := int(Zustand.stufe3_zaehler.get("welt-1", 0)) == 0
	await (
		Spiel
		. szene(
			[
				_max_vor_moderwort,
				Spiel.z("ZEL", "W1_THRO_ZEL_0510"),
				Spiel.z("MOD", "W1_THRO_MOD_0520"),
				Spiel.z("ZEL", "W1_THRO_ZEL_0530"),
				_toadi_stuermt_herein,
				Spiel.z("TOA", "W1_THRO_TOA_0540"),
				Spiel.z("ZEL", "W1_THRO_ZEL_0550"),
				Spiel.z("ZEL", "W1_THRO_ZEL_0620"),
				Spiel.z("MOD", "W1_THRO_MOD_0630"),
				Spiel.z("PIX", "W1_THRO_PIX_0560" if ohne_pfote else "W1_THRO_PIX_0570"),
				Spiel.z("MAX", "W1_THRO_MAX_0580"),
				Spiel.z("PIX", "W1_THRO_PIX_0590"),
				Spiel.z("MAX", "W1_THRO_MAX_0600"),
				Spiel.z("PIX", "W1_THRO_PIX_0610"),
			]
		)
	)
	Spielstand.autospeichern()
	await Spiel.zwischenspiel_beginnen(1)


## R5-W1-36 (a): Max steht nicht Nase an Nase in Moderwort, sondern links vor ihm.
const MAX_FINALE := Vector2(290, 300)
## (b): Toadi stürmt durch den Eingang links herein (Skript: „stürmt herein, Keuchen“), statt aus dem
## Off zu sprechen.
const TOADI_VON := Vector2(-40, 300)
const TOADI_HIER := Vector2(180, 306)


func _max_vor_moderwort() -> void:
	if Spiel.testmodus or E.cutscene_skipped or not is_instance_valid(C.Max):
		return
	if C.Max.position.distance_to(MAX_FINALE) > 6.0:
		await C.Max.walk_to(MAX_FINALE)
	if has_character("Moderwort"):
		C.Max.schauen_zu(C.Moderwort.position.x)


func _toadi_stuermt_herein() -> void:
	if Spiel.testmodus or E.cutscene_skipped:
		return
	Spiel.figur_hier("Toadi", true, TOADI_VON)
	if not has_character("Toadi"):
		return
	var t := C.get_character("Toadi") as CQFigur
	await t.laufen_zu(TOADI_HIER, 150.0)
	t.schauen_zu(TOADI_HIER.x + 100.0)
	if t.hat_animation("keuchen"):
		await t.geste("keuchen")


## Geladener Stand nach Rätsel 13 (Autospeicher „Ende Welt“): weiter ins Zwischenspiel.
func _nach_laden() -> void:
	_stab_varianten()
	if Zustand.geloest("R13"):
		await Spiel.zwischenspiel_beginnen(1)
