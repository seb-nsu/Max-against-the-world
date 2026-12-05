@tool
extends CQRaum
# Raum „Treppenhaus“ (treppenhaus). Angelegt vom Godot-Bau nach dem Bauplan; ab hier handgeschrieben.
# CQRaum stellt Spieler und Figuren auf, wendet den Zustand an und speichert automatisch.
# Eigene Szenen: _raum_betreten() und _nach_uebergang() überschreiben.

const Data := preload("room_treppenhaus_state.gd")

var state: Data = load("res://game/rooms/treppenhaus/room_treppenhaus.tres")


## Die Thunfischdose ist nach dem Prolog benutzt (P1).
func _zustand_anwenden() -> void:
	super()
	_prop_zeigen("Thunfischdose", not prolog_vorbei())


## Stufen-Versatz (CQRaum.stufen_anwenden) beim Verlassen zurücknehmen, die Figuren gehen mit.
func _on_room_exited() -> void:
	super()
	for c in get_characters():
		var bild := c.get_node_or_null("Sprite2D") as Node2D
		if bild:
			bild.position.y = 0.0
		if "walk_speed_override" in c:
			c.walk_speed_override = 0.0
		c.animation_prefix = ""


## R5-P-22: Wer vom Dachboden herunterkommt, stand unter der Luke und war nur mit den Beinen im
## Bild. Er geht jetzt ein paar Stufen herunter, bis er ganz zu sehen ist.
const UNTER_DER_LUKE := Vector2(440, 150)
var _von_oben := false


func _raum_betreten(_erster_besuch: bool) -> void:
	_von_oben = Spiel.herkunft_raum == "Dachboden"


func _nach_uebergang() -> void:
	if not _von_oben or Spiel.testmodus or not is_instance_valid(C.player):
		return
	_von_oben = false
	if get_navigation_path(C.player.position, UNTER_DER_LUKE).is_empty():
		return
	await C.player.walk_to(UNTER_DER_LUKE)
