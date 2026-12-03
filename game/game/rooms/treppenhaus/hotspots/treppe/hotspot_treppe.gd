@tool
extends CQHotspot
# Hotspot „Treppe“ (treppe) im Raum Treppenhaus. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


## Linksklick auf die Treppe steigt hinauf wie der Ausgang „Dachboden“; Sprüche bleiben auf dem
## Rechtsklick (Review 21.11., GD-P-05). Sperren und Wechsel macht der Ausgang selbst.
func _on_click() -> void:
	var ausgang := _ausgang()
	if ausgang == null:
		await super()
		return
	await ausgang._on_click()


func _on_double_click() -> void:
	var ausgang := _ausgang()
	if ausgang == null:
		await super()
		return
	await ausgang._on_double_click()


func _ausgang() -> CQAusgang:
	if not is_instance_valid(room):
		return null
	return room.get_hotspot("AusgangDachboden") as CQAusgang
