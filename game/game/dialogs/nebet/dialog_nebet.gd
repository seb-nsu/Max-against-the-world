@tool
extends CQDialog
# Gespräch „Nebet“. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Optionen und Antworten kommen aus dem Bauplan (Abschnitt „Gespräche“ im Skript).
# Sonderfälle (Hinweisstufen, Bedingungen ohne Rätsel) hier überschreiben.


## GD-W2-11 (Sebastian, 03.12.2026): Solange Max die Sandalen noch nicht hat (Startpass, R3b),
## weiß er nicht, wofür er Öl braucht. Dann eröffnet er mit 0145 statt 0140.
func einstieg() -> void:
	if Zustand.ist("W2_R03_B_GELOEST") or Zustand.angesehen.get("Einstieg/" + script_name, 0) > 0:
		await super()
		return
	Zustand.ansehen_zaehlen("Einstieg/" + script_name)
	for z in bauplan().get("einstieg", {}).get("zeilen", []):
		await Spiel.sagen(
			z.sprecher, "W2_KUCH_MAX_0145" if z.zeile == "W2_KUCH_MAX_0140" else z.zeile
		)
	await Spiel.regel("nach_einstieg", self)
