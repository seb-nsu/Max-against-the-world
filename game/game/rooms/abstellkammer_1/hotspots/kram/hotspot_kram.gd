@tool
extends CQHotspot
# Hotspot „Kram“ (kram) im Raum Abstellkammer1. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


## R5-W1-07: Benutzen des Krams (0337 statt der Ersatzzeile).
func _on_click() -> void:
	await Spiel.hingehen(self)
	if await Spiel.regel("benutzen", self):
		return
	await Spiel.sagen("MAX", "W1_TURM_MAX_0337")
