@tool
extends CQDialog
# Gespräch „Toadi“. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Optionen und Antworten kommen aus dem Bauplan (Abschnitt „Gespräche“ im Skript).
# Sonderfälle (Hinweisstufen, Bedingungen ohne Rätsel) hier überschreiben.


## R5-W1-12 (Sebastian, 03.12.2026): Ab R9 bleibt Toadi auf dem Dorfplatz und sagt das einmal.
func einstieg() -> void:
	if Zustand.geloest("R9") and not Zustand.ist("W1_TOADI_STELLUNG"):
		Zustand.setze("W1_TOADI_STELLUNG")
		await Spiel.sagen("TOA", "W1_ABS_TOA_0025")
	await super()
