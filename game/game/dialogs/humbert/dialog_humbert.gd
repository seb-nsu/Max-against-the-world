@tool
extends CQDialog
# Gespräch „Humbert“. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Optionen und Antworten kommen aus dem Bauplan (Abschnitt „Gespräche“ im Skript).
# Sonderfälle (Hinweisstufen, Bedingungen ohne Rätsel) hier überschreiben.


## 0590 löst R1b: Humbert geht in den Keller (die Antwort 0600 spricht der Raum).
func antworten(id: String) -> Array:
	if id == "0590":
		return []
	return super(id)


func _nach_option(id: String) -> bool:
	if id == "0590":
		await R.current.call("r1b_loesen")
		return true
	return false


## Review 21.11., GD-W1-02: Nach R1b hat Humbert gesagt, den Wein habe es nie gegeben; die Frage
## nach dem Schicksalsberg-Wein (0570) passt dann nicht mehr.
func option_sichtbar(id: String) -> bool:
	if id == "0570" and Zustand.geloest("R1b"):
		return false
	return super(id)
