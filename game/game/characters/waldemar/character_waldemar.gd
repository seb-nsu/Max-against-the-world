@tool
extends CQFigur
# Figur „Waldemar“ (waldemar). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload("character_waldemar_state.gd")
var state: Data = load("res://game/characters/waldemar/character_waldemar.tres")


## Nach R4c sitzt er auf seiner Brücke im Fußbad und bleibt dort (Regie W1_BRUE_WAL_0960 bis 1045: „Der Troll
## badet“, die Fliege liegt neben dem Zuber). Vorher stand er nach dem ersten Satz schon wieder (30.12.2026).
func baden(an: bool) -> void:
	if CQFigur.gesten_aus() or not hat_animation("bad_ruhe"):
		an = false  # Testmodus: feste Bilder für den Bildvergleich
	var ruhe := "bad_ruhe" if an else "idle"
	if String(idle_animation) == ruhe:
		return
	idle_animation = ruhe
	talk_animation = "bad_ruhe_reden" if an else "talk"
	if is_inside_tree() and not geste_laeuft and not is_moving and not is_talking:
		_play_idle()


## Bis er wirklich sitzt, geht die Szene nicht weiter, auch wenn der Satz weggeklickt wurde.
func ins_bad() -> void:
	if CQFigur.gesten_aus() or not is_inside_tree() or not hat_animation("fussbad"):
		return
	if not geste_laeuft and String(idle_animation) == "idle":
		geste("fussbad", false, "bad_fliege")
	while geste_laeuft and is_inside_tree():
		await get_tree().process_frame


## Zum Singen steht er auf (Option 0290); Zuber und Hocker gehen mit.
func aus_dem_bad() -> void:
	if String(idle_animation).begins_with("bad_") and not CQFigur.gesten_aus() and is_inside_tree():
		await geste("bad_aufstehen")
	baden(false)
