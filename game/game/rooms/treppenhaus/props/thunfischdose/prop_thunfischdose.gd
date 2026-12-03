@tool
extends CQProp
# Prop „Thunfischdose“ (thunfischdose) im Raum Treppenhaus. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


## GD-P-06 (Sebastian, 03.12.2026): Wer die Dose schon angesehen hat (Ansehen zeigt die Nehmen-Zeile
## 0190), hört beim Nehmen nur noch 0195.
func _on_click() -> void:
	if Spiel.ist_pixel() or not _angesehen():
		await super()
		return
	var d := bauplan().duplicate()
	d.nehmen = {zeile = "P0_TREP_MAX_0195", sprecher = "MAX", blasen = ["P0_TREP_MAX_0195"]}
	await Spiel.nehmen(self, d)


func _angesehen() -> bool:
	for k: String in Zustand.angesehen:
		if k.begins_with("Treppenhaus/Thunfischdose|"):
			return true
	return false
