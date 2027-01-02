@tool
extends CQHotspot
# Hotspot „Erdfleck“ (erdfleck) im Raum Dorfplatz. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsel 8: Zauberbohne pflanzen (1110), mit Wasser gießen (1140–1200), leerer Eimer (1210).


func _on_click() -> void:
	if Zustand.ist("W1_BOHNE_GEPFLANZT") and not Zustand.geloest("R8"):
		await Spiel.hingehen(self)
		await Spiel.sagen("PIX", "W1_DORF_PIX_1120")
		return
	await super()


func _on_item_used(item: PopochiuInventoryItem) -> void:
	match item.script_name:
		"Zauberbohne":
			await Spiel.hingehen(self)
			await Spiel.sagen("MAX", "W1_DORF_MAX_1110")
			await Spiel.abgeben("Zauberbohne")
			Zustand.setze("W1_BOHNE_GEPFLANZT")
		"Eimer" when not Zustand.ist("W1_BOHNE_GEPFLANZT") and not Zustand.geloest("R8"):
			# GD-W1-07: erst die Bohne, dann gießen
			await Spiel.hingehen(self)
			await Spiel.sagen("MAX", "W1_DORF_MAX_1105")
		"Eimer" when Zustand.ist("W1_BOHNE_GEPFLANZT"):
			await Spiel.hingehen(self)
			if Zustand.wert("W1_EIMER", "leer") != "mit_wasser":
				await Spiel.sagen("MAX", "W1_DORF_MAX_1210")
				return
			if Zustand.geloest("R8"):
				await Spiel.ersatz()
				return
			await (
				Spiel
				. szene(
					[
						Spiel.z("MAX", "W1_DORF_MAX_1140"),
						_r8_setzen,
						Spiel.z("NAR", "W1_DORF_NAR_1150"),
						Spiel.z("MAX", "W1_DORF_MAX_1160"),
						Spiel.z("PIX", "W1_DORF_PIX_1170"),
						Spiel.z("TOA", "W1_DORF_TOA_1180"),
						Spiel.z("MAX", "W1_DORF_MAX_1190"),
						Spiel.z("TOA", "W1_DORF_TOA_1200"),
					]
				)
			)
			_r8_setzen()
		_:
			await super(item)


func _r8_setzen() -> void:
	Zustand.setze_wert("W1_EIMER", "leer")
	Zustand.loese("R8")
	# Unsichtbar, bis sie wächst (_ranke_waechst): _zustand_anwenden zeigt sie sonst schon fertig.
	var ranke := room.get_node_or_null("Props/Vordergrund_bohnenranke") as Sprite2D
	if ranke and not ranke.visible and not Spiel.testmodus and not E.cutscene_skipped:
		ranke.modulate.a = 0.0
	room._zustand_anwenden()  # Ausgang Bohnenranke erscheint
	# R5-AN-59: Max tritt zwei Schritte vom Rankenfuß zurück; die Ranke wächst, während der Erzähler
	# davon spricht (nicht abwarten).
	if not Spiel.testmodus and not E.cutscene_skipped and is_instance_valid(C.player):
		var weg := 45.0 if C.player.global_position.x >= global_position.x else -45.0
		await C.player.walk_to(C.player.global_position + Vector2(weg, 6))
		if C.player.has_method("schauen_zu"):
			C.player.schauen_zu(global_position.x)
	_ranke_waechst()


const RANKE_EFFEKT := "res://grafik/ambiente/effekt_bohnenranke.png"


## Die Bohnenranke wächst sichtbar aus dem Erdfleck in den Himmel (Review P15: erschien bisher
## einfach), mit kurzem Wackeln der Kamera.
func _ranke_waechst() -> void:
	var ranke := room.get_node_or_null("Props/Vordergrund_bohnenranke") as Sprite2D
	if not ranke or Spiel.testmodus or E.cutscene_skipped:
		return
	# Gemalte Bildfolge (W1-B10): aus dem Erdfleck wächst die Ranke, das letzte Bild ist die Ranke selbst
	if ResourceLoader.exists(RANKE_EFFEKT):
		var fuss := ranke.position + Vector2(ranke.texture.get_width() * ranke.scale.x / 2.0, 0)
		# Unsichtbar über die Deckkraft: Zustand.loese("R8") wendet den Raumzustand gleich danach noch
		# einmal an und machte eine versteckte Ranke sofort wieder sichtbar (R5-AN-59).
		ranke.modulate.a = 0.0
		CQEffekte.wackeln(0.8, 1.6)
		await CQEffekte.bildfolge(room, RANKE_EFFEKT, 10, fuss, 6.0, 0, 0.0)
		ranke.modulate.a = 1.0
		return
	var unten := ranke.position.y
	var ziel_skala := ranke.scale
	ranke.scale = Vector2(ziel_skala.x, 0.02)  # Ursprung links unten: nur in der Höhe wachsen
	var t := create_tween()
	(
		t
		. tween_property(ranke, "scale", Vector2(ziel_skala.x, ziel_skala.y * 1.06), 1.4)
		. set_trans(Tween.TRANS_BACK)
		. set_ease(Tween.EASE_OUT)
	)
	t.tween_property(ranke, "scale", ziel_skala, 0.25)
	CQEffekte.wackeln(0.8, 1.2)
	await t.finished
	ranke.position.y = unten
