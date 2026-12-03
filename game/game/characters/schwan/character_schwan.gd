@tool
extends CQFigur
# Figur „Schwan“ (schwan). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload('character_schwan_state.gd')
var state: Data = load("res://game/characters/schwan/character_schwan.tres")


## GD-W1-08: Max spricht den Schwan an (0104 statt der allgemeinen Tierzeile).
func _on_click() -> void:
	if C.player == self or Spiel.ist_pixel():
		await super()
		return
	await Spiel.sagen("MAX", "W1_WECH_MAX_0104")
