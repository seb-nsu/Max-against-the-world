@tool
extends CQFigur
# Figur „Maklerin“ (maklerin). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload("character_maklerin_state.gd")
var state: Data = load("res://game/characters/maklerin/character_maklerin.tres")


## Ohne Entwicklungsmoment (Zeldina 0280–0310) hat Max der Maklerin nichts zu sagen.
func _on_click() -> void:
	if not Zustand.ist("W1_MAKLERIN_FREI"):
		await Spiel.hingehen(self)
		await Spiel.sagen("MAK", "W1_LUFT_MAK_0030")
		return
	await super()


## Review 21.11., R5-W1-42: Die Pfote sagt „Zeig der Maklerin Moderworts Steckbrief“. Den
## Steckbrief auf die Maklerin zu ziehen, gab bisher eine Ersatzzeile; gelöst wurde R9 nur über
## die Gesprächsoption 0470. Jetzt löst der Steckbrief dasselbe aus wie 0470 (gleiche Zeilen).
func _on_item_used(item: PopochiuInventoryItem) -> void:
	if (
		item.script_name == "Steckbrief"
		and Zustand.ist("W1_MAKLERIN_FREI")
		and not Zustand.geloest("R9")
	):
		await Spiel.hingehen(self)
		var d = D.get_instance("Maklerin")
		if d is CQDialog:
			d.build_options()
			await Spiel.szene([func(): await d.waehlen("0470")])
			return
	await super(item)
