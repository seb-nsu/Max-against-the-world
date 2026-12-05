@tool
extends CQGegenstand
# Gegenstand „PixelFeld“ (pixel_feld). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Kombinieren und Benutzen: _on_item_used(item) und _on_click() überschreiben.

const Data := preload("inventory_item_pixel_feld_state.gd")
var state: Data = load("res://game/inventory_items/pixel_feld/inventory_item_pixel_feld.tres")


## GD-P-07 (Sebastian, 03.12.2026): Ansehen des Pixel-Felds in der Leiste sagt dasselbe wie Ansehen
## von Pixel im Raum (keine Ersatzzeile).
func _ansehen() -> void:
	var pixel: Node = C.get_character("Pixel")
	if (
		pixel is CQFigur
		and (
			Zustand.abschnitt == "welt-1"
			or not (pixel as CQFigur).bauplan().get("ansehen", []).is_empty()
		)
	):
		await (pixel as CQFigur)._on_right_click()
		return
	await super()


## Ein Gegenstand auf das Pixel-Feld (oder das Feld auf einen Gegenstand) zählt wie der Gegenstand
## auf Pixel im Raum, wo es dafür eine eigene Reaktion gibt (GD-W1-15: Ziegenfell-Vorleger).
const WIE_AUF_PIXEL := ["ZiegenfellVorleger", "Kaugummi"]  # Kaugummi: GD-W2-08 (Duell)


func _kombinieren(item: PopochiuInventoryItem) -> bool:
	var pixel: Node = C.get_character("Pixel")
	if (
		not item.script_name in WIE_AUF_PIXEL
		or not pixel is CQFigur
		or not is_instance_valid(R.current)
		or not R.current.has_character("Pixel")
	):
		return false
	I.active = null
	await (pixel as CQFigur).on_item_used(item)
	return true
