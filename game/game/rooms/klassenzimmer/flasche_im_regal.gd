@tool
extends CQHotspot
## Gemeinsames Verhalten der sechs Flaschen im Regal (Rätsel 6b). Die Skripte flasche_1 bis
## flasche_6 erben davon; die Nummer steht im Namen des Hotspots.
## - Max nimmt eine Flasche (W1_FLASCHE = Nummer, 0930), immer nur eine. Greift er mit einer
##   Flasche in der Hand zu einer anderen, stellt er die getragene zurück und nimmt die neue
##   (0946); ein Klick auf die leere Stelle stellt sie zurück (0945). Review Fund 13: früher kam
##   nur 0940, und eine falsch genommene Flasche ließ sich nicht mehr loswerden.
## - Pixel schnuppert höchstens zwei Flaschen (0640–0690), beim dritten Versuch 0700
##   (Wert W1_SCHNUPPER: Anzahl).


func nummer() -> int:
	return int(script_name.right(1))


func _on_click() -> void:
	await Spiel.hingehen(self)
	if Zustand.geloest("R6b"):
		await Spiel.ersatz()
		return
	if I.is_item_in_inventory("Flasche", C.Max):
		if int(Zustand.wert("W1_FLASCHE", 0)) == nummer():
			Zustand.setze_wert("W1_FLASCHE", 0)
			await Spiel.abgeben("Flasche")
			await Spiel.sagen("MAX", "W1_HOGG_MAX_0945")
			return
		Zustand.setze_wert("W1_FLASCHE", nummer())
		await Spiel.sagen("MAX", "W1_HOGG_MAX_0946")
		return
	Zustand.setze_wert("W1_FLASCHE", nummer())
	await Spiel.geben("Flasche")
	await Spiel.sagen("MAX", "W1_HOGG_MAX_0930")


func ansehen() -> String:
	if Spiel.ist_pixel():
		await _pixel_benutzt()
		return ""
	return await super()


func _pixel_benutzt() -> void:
	var n := int(Zustand.wert("W1_SCHNUPPER", 0))
	if n >= 2:
		await Spiel.sagen("PIX", "W1_HOGG_PIX_0700")
		return
	Zustand.setze_wert("W1_SCHNUPPER", n + 1)
	if nummer() == 4:
		Zustand.setze("W1_FLASCHE4_GESCHNUPPERT")
	await super()
