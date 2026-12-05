@tool
extends CQFigur
# Figur „StrassenmusikerW3“ (strassenmusiker_w3). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload("character_strassenmusiker_w_3_state.gd")
var state: Data = load(
	"res://game/characters/strassenmusiker_w_3/character_strassenmusiker_w_3.tres"
)
