@tool
extends CQProp
# Prop „Leuchtpilz“ (leuchtpilz) im Raum Zauberwald. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.


## R5-W1-15: Vor Alwins Rezept weiß Max nicht, dass es „ein Leuchtpilz“ sein soll (0032 statt 0030).
func _on_click() -> void:
	if Zustand.ist("W1_REZEPT_BEKANNT") or Spiel.ist_pixel():
		await super()
		return
	if await Spiel.regel("benutzen", self):
		return
	var d := bauplan().duplicate(true)
	if d.get("nehmen"):
		d.nehmen.zeile = "W1_WALD_MAX_0032"
		d.nehmen.blasen = ["W1_WALD_MAX_0032"]
	await Spiel.nehmen(self, d)
