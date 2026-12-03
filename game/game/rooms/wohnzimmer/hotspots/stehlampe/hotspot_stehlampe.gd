@tool
extends CQHotspot
# Hotspot „Stehlampe“ (stehlampe) im Raum Wohnzimmer. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


## GD-P-04 (Sebastian, 03.12.2026): Die Benutzen-Zeile nennt den Zettel am Fuß. Hat Max ihn beim
## Ansehen noch nicht gelesen (0335 kommt erst beim zweiten Mal), liest er ihn jetzt zuerst.
func _on_click() -> void:
	if Zustand.ist("P0_LAMPENZETTEL") or _zettel_angesehen():
		await super()
		return
	Zustand.setze("P0_LAMPENZETTEL")
	await Spiel.hingehen(self)
	await Spiel.sagen("MAX", "P0_WOHN_MAX_0335")
	await benutzen_standard()


func _zettel_angesehen() -> bool:
	for k: String in Zustand.angesehen:
		if k.begins_with("Wohnzimmer/Stehlampe|") and int(Zustand.angesehen[k]) >= 2:
			return true
	return false
