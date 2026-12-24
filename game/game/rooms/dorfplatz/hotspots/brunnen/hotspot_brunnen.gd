@tool
extends CQHotspot
# Hotspot „Brunnen“ (brunnen) im Raum Dorfplatz. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Eimer füllen (0360/0370), Rätsel 5: Goldmünze und drei Wünsche (0720–0880).

## Die drei Wünsche (Max' Zeilen sind zugleich die Auswahltexte)
const WUENSCHE := ["W1_DORF_MAX_0740", "W1_DORF_MAX_0790", "W1_DORF_MAX_0840"]


func _on_click() -> void:
	await Spiel.hingehen(self)
	await Spiel.sagen("BRU", "W1_DORF_BRU_0710")


func _on_item_used(item: PopochiuInventoryItem) -> void:
	match item.script_name:
		"Eimer":
			await Spiel.hingehen(self)
			if Zustand.wert("W1_EIMER", "leer") == "mit_wasser":
				await Spiel.ersatz()
				return
			await Spiel.sagen_eintrag(bauplan().gegenstand_auf[0])
			Zustand.setze_wert("W1_EIMER", "mit_wasser")
		"Goldmuenze":
			await Spiel.hingehen(self)
			await wuenschen()
		"Zauberbohne":
			await Spiel.hingehen(self)
			await Spiel.sagen("MAX", "W1_DORF_MAX_1130")
		_:
			await super(item)


## Münze rein, ein Wunsch. Falsche Wünsche: Münze zurück (0780, 0830), richtig: Zauberbohne.
func wuenschen() -> void:
	await Spiel.sagen("MAX", "W1_DORF_MAX_0720")
	await Spiel.sagen("BRU", "W1_DORF_BRU_0730")
	var wahl := await Spiel.auswahl(WUENSCHE)
	await _muenze_werfen()
	match wahl:
		0:
			await (
				Spiel
				. szene(
					[
						Spiel.z("MAX", "W1_DORF_MAX_0740"),
						Spiel.z("BRU", "W1_DORF_BRU_0750"),
						Spiel.z("MAX", "W1_DORF_MAX_0760"),
						Spiel.z("PIX", "W1_DORF_PIX_0770"),
						Spiel.z("BRU", "W1_DORF_BRU_0780"),
					]
				)
			)
		1:
			await (
				Spiel
				. szene(
					[
						Spiel.z("MAX", "W1_DORF_MAX_0790"),
						Spiel.z("BRU", "W1_DORF_BRU_0800"),
						Spiel.z("PIX", "W1_DORF_PIX_0810"),
						Spiel.z("MAX", "W1_DORF_MAX_0820"),
						Spiel.z("BRU", "W1_DORF_BRU_0830"),
					]
				)
			)
		2:
			await (
				Spiel
				. szene(
					[
						Spiel.z("MAX", "W1_DORF_MAX_0840"),
						Spiel.z("BRU", "W1_DORF_BRU_0850"),
						_r5_setzen,
						Spiel.z("MAX", "W1_DORF_MAX_0860"),
						Spiel.z("PIX", "W1_DORF_PIX_0870"),
						Spiel.z("TOA", "W1_DORF_TOA_0880"),
					]
				)
			)
			await _r5_setzen()


func _r5_setzen() -> void:
	if Zustand.geloest("R5"):
		return
	await Spiel.abgeben("Goldmuenze")
	await Spiel.geben("Zauberbohne")
	Zustand.loese("R5")


## Max wirft die Münze im Bogen in den Brunnen, es platscht (R6-FA-02).
const MUENZE_ZIEL := Vector2(867, 208)  # Öffnung über dem Brunnenrand


func _muenze_werfen() -> void:
	var mx = C.get_character("Max")
	var pfad := "res://grafik/gegenstaende/goldmuenze.png"
	if CQFigur.gesten_aus() or not mx is CQFigur or not ResourceLoader.exists(pfad):
		return
	if mx.hat_animation("benutzen"):
		mx.geste("benutzen", false)
	await get_tree().create_timer(0.3).timeout
	if not is_instance_valid(mx) or not is_instance_valid(R.current):
		return
	var tex: Texture2D = load(pfad)
	var sp := Sprite2D.new()
	sp.texture = tex
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.scale = Vector2.ONE * clampf(10.0 / maxf(tex.get_width(), 1.0), 0.1, 1.0)
	sp.z_index = 60
	var start: Vector2 = mx.position + Vector2(0, -70.0 * absf(mx.scale.y))
	sp.position = start
	R.current.add_child(sp)
	var t := sp.create_tween()
	t.tween_method(
		func(k: float): sp.position = start.lerp(MUENZE_ZIEL, k) + Vector2(0, -50.0 * sin(PI * k)),
		0.0,
		1.0,
		0.6
	)
	await t.finished
	sp.queue_free()
	Klang.geraeusch("krokodil_platschen")
	await get_tree().create_timer(0.2).timeout
