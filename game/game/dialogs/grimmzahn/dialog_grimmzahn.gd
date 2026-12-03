@tool
extends CQDialog
# Gespräch „Grimmzahn“. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Optionen und Antworten kommen aus dem Bauplan (Abschnitt „Gespräche“ im Skript).
# Sonderfälle (Hinweisstufen, Bedingungen ohne Rätsel) hier überschreiben.


## 0390 (Hausmeister-Posten) nur mit Zeldina im Team und vor Rätsel 10: Weg B.
func option_sichtbar(id: String) -> bool:
	if id == "0390" and (not Zustand.ist("W1_ZELDINA_FOLGT") or Zustand.geloest("R10")):
		return false
	return super(id)


func _nach_option(id: String) -> bool:
	if id == "0390":
		Zustand.loese("R10b")
		# R5-W1-26 (Sebastian, 03.12.2026): Wer vorher Weg A angefangen hat, gibt den leeren Vertrag zurück.
		if I.is_item_in_inventory("Tarifvertrag", C.Max):
			await Spiel.sagen("GRI", "W1_BERG_GRI_0425")
			await Spiel.max_geste("benutzen")
			await Spiel.abgeben("Tarifvertrag")
		await R.current.call("lied")
		return true
	return false
