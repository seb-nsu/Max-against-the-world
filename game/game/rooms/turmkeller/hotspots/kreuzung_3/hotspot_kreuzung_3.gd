@tool
extends CQHotspot
# Hotspot „Kreuzung3“ (kreuzung_3) im Raum Turmkeller. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


func _on_click() -> void:
	await Spiel.hingehen(self)
	await room.call("kreuzung_max")


func _pixel_benutzt() -> void:
	await Spiel.hingehen(self)   # R5-AN-77: Pixel legt die Haarspur an der Kreuzung, nicht aus der Ferne
	await room.call("kreuzung_pixel", 3)


## Die Ansehen-Zeilen (TURM 0080/0085) gelten für jede der drei Kreuzungen; der Bauplan hängt
## sie nur an Kreuzung 1 (Layout-Alias kreuzung → kreuzung_1), G23.
func ansehen() -> String:
	Hinweise.objekt_beruehrt(objekt_id())
	var k1: Dictionary = Bauplan.objekt(room.script_name, "Kreuzung1")
	return await Spiel.ansehen(k1.get("ansehen", []), "%s/%s" % [room.script_name, script_name])
