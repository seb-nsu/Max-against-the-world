@tool
extends CQHotspot
# Hotspot „Kreuzung1“ (kreuzung_1) im Raum Turmkeller. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


func _on_click() -> void:
	await Spiel.hingehen(self)
	await room.call("kreuzung_max")


func _pixel_benutzt() -> void:
	await Spiel.hingehen(self)   # R5-AN-77: Pixel legt die Haarspur an der Kreuzung, nicht aus der Ferne
	await room.call("kreuzung_pixel", 1)
