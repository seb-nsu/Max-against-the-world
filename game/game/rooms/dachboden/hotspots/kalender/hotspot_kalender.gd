@tool
extends CQHotspot
# Hotspot „Kalender“ (kalender) im Raum Dachboden. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


## Schon beim ersten Ansehen (0620, gleich danach 0630) öffnet sich die Nahansicht; ab dann
## kennt Max die Nummer. Die Lösung von P3 steht nicht hinter einem zweiten Klick. Auch jedes
## spätere Ansehen öffnet sie, weil die Pfote bei P3 genau dorthin schickt (Review 21.11., GD-P-08).
func _on_right_click() -> void:
	await ansehen()
	await Spiel.nahansicht_zeigen("kalender")
