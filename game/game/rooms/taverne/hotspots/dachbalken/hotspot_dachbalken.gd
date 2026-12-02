@tool
extends CQHotspot
# Hotspot „Dachbalken“ (dachbalken) im Raum Taverne. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


## Spielt Pixel, springt er zurück auf den Balken; Max bekommt die Zeile aus dem Bauplan.
func _on_click() -> void:
	if C.player != C.Pixel:
		await super()
		return
	Spiel.hinstellen(C.Pixel, R.current.get_marker_position("Balken"))


## Pixel klickt den Balken an: er springt hinauf, statt erst zum Gehe-Punkt darunter zu laufen
## (AP-05 lässt Pixel sonst zu jedem Hotspot hingehen).
func _pixel_benutzt() -> void:
	await _on_click()
