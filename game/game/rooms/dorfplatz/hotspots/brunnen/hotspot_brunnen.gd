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
	await _muenze_werfen()  # erst der Wurf, dann „Pling“ und „Gold erkannt“
	await Spiel.sagen("MAX", "W1_DORF_MAX_0720")
	await Spiel.sagen("BRU", "W1_DORF_BRU_0730")
	var wahl := await Spiel.auswahl(WUENSCHE)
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


## Max stellt sich links neben den Brunnen, holt die Münze hervor und schnippt sie im Bogen hinein; sie dreht sich,
## verschwindet hinter dem Rand, es platscht (R6-FA-02, Wurf aus der Hand: Sebastian 24.12.).
const MUENZE_ZIEL := Vector2(867, 212)  # Öffnung hinter dem Brunnenrand
const WURF_PLATZ := Vector2(806, 274)
const WURF_HAND := Vector2(68, -141)  # Hand im Bild, in dem die Münze sie verlässt, vom Fußpunkt (Blattpixel)
const WURF_ZEIT := 0.9  # bis zu diesem Bild


func _muenze_werfen() -> void:
	var mx = C.get_character("Max")
	var pfad := "res://grafik/gegenstaende/goldmuenze.png"
	if CQFigur.gesten_aus() or not mx is CQFigur or not ResourceLoader.exists(pfad):
		return
	if not mx.hat_animation("muenze_werfen"):
		return
	Spiel.in_szene += 1  # der Weg gehört zum Wurf, niemand ruft dazwischen
	await mx.walk_to(WURF_PLATZ)
	Spiel.in_szene -= 1
	mx.schauen_zu(MUENZE_ZIEL.x)
	mx.geste("muenze_werfen", false)
	await get_tree().create_timer(WURF_ZEIT).timeout
	if not is_instance_valid(mx) or not is_instance_valid(R.current):
		return
	var tex: Texture2D = load(pfad)
	var sp := Sprite2D.new()
	sp.texture = tex
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var gross := clampf(8.0 / maxf(tex.get_width(), 1.0), 0.1, 1.0)
	sp.scale = Vector2.ONE * gross
	sp.z_index = 60
	var start: Vector2 = mx.position + WURF_HAND * absf(mx.scale.y)
	sp.position = start
	R.current.add_child(sp)
	var flug := func(k: float) -> void:
		sp.position = start.lerp(MUENZE_ZIEL, k) + Vector2(0, -46.0 * 4.0 * k * (1.0 - k))
		sp.scale.x = gross * maxf(absf(cos(k * TAU * 2.0)), 0.25)  # dreht sich
	var t := sp.create_tween()
	t.tween_method(flug, 0.0, 1.0, 0.6)
	await t.finished
	sp.queue_free()
	Klang.geraeusch("krokodil_platschen")
	while is_instance_valid(mx) and mx.geste_laeuft:
		await get_tree().process_frame
