@tool
extends CQFigur
# Figur „Zeldina“ (zeldina). Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen kommt aus dem Bauplan; Reden, Benutzen und Gegenstände hier überschreiben.

const Data := preload("character_zeldina_state.gd")
var state: Data = load("res://game/characters/zeldina/character_zeldina.tres")


## R5-W1-12: Unterwegs (folgt Max, nicht im Luftschloss) eigene Zeilen statt der Ersatzzeile und
## statt „Ich muss packen“ (ABS 0012, 0015).
func _unterwegs() -> bool:
	return (
		Zustand.ist("W1_ZELDINA_FOLGT")
		and is_instance_valid(R.current)
		and R.current.script_name != "Luftschloss"
	)


func ansehen() -> String:
	if (
		_unterwegs()
		and not Spiel.ist_pixel()
		and not bauplan().get("ansehen", []).any(func(e): return Spiel.eintrag_passt(e))
	):
		Hinweise.objekt_beruehrt(objekt_id())
		await Spiel.sagen("MAX", "W1_ABS_MAX_0012")
		return "W1_ABS_MAX_0012"
	return await super()


func reden() -> void:
	var d: PopochiuDialog = D.get_instance(script_name)
	if _unterwegs() and d is CQDialog and (d as CQDialog).erschoepft():
		await Spiel.hingehen(self)
		await Spiel.sagen("ZEL", "W1_ABS_ZEL_0015")
		return
	await super()
