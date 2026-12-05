@tool
extends CQFigur
# Figur „Modell0815“ (modell_0815). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload("character_modell_0815_state.gd")
var state: Data = load("res://game/characters/modell_0815/character_modell_0815.tres")


## Modell 08/15 ist der Roboter-Hausmeister aus Welt 3 (W3_FREUND_0815): dieselbe Grafik statt des
## Platzhalters (Hinweis aus dem Prompt-Thread, 3.12.).
func grafik_laden(variante := "") -> bool:
	return super(variante if not variante.is_empty() else "hausmeister")
