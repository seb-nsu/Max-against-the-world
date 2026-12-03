@tool
extends CQFigur
# Figur „XxlZiege“ (xxl_ziege). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload('character_xxl_ziege_state.gd')
var state: Data = load("res://game/characters/xxl_ziege/character_xxl_ziege.tres")


## GD-W1-08: Max spricht die Ziege an (0102 statt der allgemeinen Tierzeile).
func _on_click() -> void:
	if C.player == self or Spiel.ist_pixel():
		await super()
		return
	await Spiel.sagen("MAX", "W1_WECH_MAX_0102")


## GD-W1-15: Das Fell ist für die kleine Ziege (Pixel), nicht für diese (0467).
func _on_item_used(item: PopochiuInventoryItem) -> void:
	if item.script_name == "ZiegenfellVorleger":
		await Spiel.sagen("MAX", "W1_BRUE_MAX_0467")
		return
	await super(item)
