@tool
extends CQFigur
# Figur „Goblin2“ (goblin_2). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload('character_goblin_2_state.gd')
var state: Data = load("res://game/characters/goblin_2/character_goblin_2.tres")


## R5-W1-07: Max spricht den streikenden Goblin an (0127 statt der Ersatzzeile).
func _on_click() -> void:
	if C.player == self or Spiel.ist_pixel() or not Bauplan.dialog(script_name).is_empty():
		await super()
		return
	await Spiel.sagen("MAX", "W1_BERG_MAX_0127")
