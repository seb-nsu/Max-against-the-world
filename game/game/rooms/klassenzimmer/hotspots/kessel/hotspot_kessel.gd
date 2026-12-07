@tool
extends CQHotspot
# Hotspot „Kessel“ (kessel) im Raum Klassenzimmer. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Ansehen (Rechtsklick) kommt aus dem Bauplan res://daten/raeume/.
# Rätsellogik: _on_click() und _on_item_used(item) überschreiben.

## Rätsel 6: Ei, Ziegenmilch und Leuchtpilz in beliebiger Reihenfolge (0510–0540, nach der
## dritten 0580), dann eine Flasche aus dem Regal: Flasche 3 ist richtig (0770–0850), jede
## andere macht Max kurz zum Pilz (0710–0760) und steht danach wieder im Regal.
const ZUTATEN := {
	"Ei": ["W1_KESSEL_EI", "W1_HOGG_MAX_0510"],
	"Krug": ["W1_KESSEL_MILCH", "W1_HOGG_MAX_0520"],
	"Leuchtpilz": ["W1_KESSEL_PILZ", "W1_HOGG_MAX_0540"],
}
const RICHTIGE_FLASCHE := 3


func zutaten_drin() -> bool:
	return ZUTATEN.values().all(func(z): return Zustand.ist(z[0]))


func _on_item_used(item: PopochiuInventoryItem) -> void:
	var sn := item.script_name
	if sn == "Krug" and item.call("zustand") != "mit_ziegenmilch":
		await Spiel.hingehen(self)
		await Spiel.sagen("MAX", "W1_HOGG_MAX_0525")  # R5-W1-20: leer, kein falscher Erfolg
		return
	if ZUTATEN.has(sn):
		await Spiel.hingehen(self)
		await zutat(sn)
		return
	if sn == "Flasche" and not Zustand.geloest("R6"):
		await Spiel.hingehen(self)
		if not zutaten_drin():
			await Spiel.sagen("MAX", "W1_HOGG_MAX_0590")
		elif int(Zustand.wert("W1_FLASCHE", 0)) == RICHTIGE_FLASCHE:
			await bestanden()
		else:
			await falsche_flasche()
		return
	await super(item)


func zutat(sn: String) -> void:
	var z: Array = ZUTATEN[sn]
	var e := Spiel.gegenstand_zeile(bauplan().get("gegenstand_auf", []), Bauplan.gegenstand(sn).id)
	await Spiel.max_geste("benutzen", true, e.get("zeile", z[1]))  # Zutat in den Kessel
	await Spiel.sagen_eintrag(e if not e.is_empty() else {sprecher = "MAX", zeile = z[1]})
	await Spiel.abgeben(sn)
	Zustand.setze(z[0])
	if zutaten_drin():
		Zustand.loese("R6a")
		await Spiel.sagen("ALW", "W1_HOGG_ALW_0580")


func falsche_flasche() -> void:
	var vier := int(Zustand.wert("W1_FLASCHE", 0)) == 4
	var schritte := [
		Spiel.z("MAX", "W1_HOGG_MAX_0710"),
		_max_als_pilz.bind(true),
		Spiel.z("MAX", "W1_HOGG_MAX_0720"),
		Spiel.z("TOA", "W1_HOGG_TOA_0730"),
		Spiel.z("PIX", "W1_HOGG_PIX_0740"),
		Spiel.z("ALW", "W1_HOGG_ALW_0750"),
		_max_als_pilz.bind(false),
	]
	if vier and Zustand.ist("W1_FLASCHE4_GESCHNUPPERT"):  # „Ich sagte Trank“ nur nach dem Schnuppern
		schritte.append(Spiel.z("PIX", "W1_HOGG_PIX_0760"))
	await Spiel.szene(schritte)
	await flasche_zurueck()


const PILZ_EFFEKT := "res://grafik/ambiente/effekt_pilz.png"


## Pilz-Verwandlung: eigenes Bild „max_pilz“ (grafik/figuren), danach wieder das normale Max-Bild.
func _max_als_pilz(an: bool) -> void:
	if is_instance_valid(C.Max) and C.Max.has_method("grafik_laden"):
		if an and not ResourceLoader.exists("res://grafik/figuren/max_pilz.png"):
			return
		# Rauchwolke, und in ihrem dichtesten Moment der Bildtausch (Review Fund 18). Zum Pilz hin die
		# gemalte grüne Wolke mit Pilzkappe (W1-B23), zurück die graue Rauchwolke.
		if (
			an
			and ResourceLoader.exists(PILZ_EFFEKT)
			and not Spiel.testmodus
			and not E.cutscene_skipped
		):
			CQEffekte.bildfolge(
				C.Max.get_parent(), PILZ_EFFEKT, 6, C.Max.position + Vector2(0, -20), 8.0
			)
			await get_tree().create_timer(0.3).timeout
		else:
			await CQEffekte.rauchwolke(C.Max.get_parent(), C.Max.position + Vector2(0, -40), 70.0)
		C.Max.grafik_laden("max_pilz" if an else "")


func flasche_zurueck() -> void:
	await Spiel.abgeben("Flasche")
	Zustand.setze_wert("W1_FLASCHE", 0)


func bestanden() -> void:
	# „Pixel, du hast gelogen“ (0770/0780) nur, wenn Pixel an Flasche 4 geschnuppert hat; sonst 0772
	var loesung: Array = (
		[Spiel.z("MAX", "W1_HOGG_MAX_0770"), Spiel.z("PIX", "W1_HOGG_PIX_0780")]
		if Zustand.ist("W1_FLASCHE4_GESCHNUPPERT")
		else [Spiel.z("MAX", "W1_HOGG_MAX_0772")]
	)
	await (
		Spiel
		. szene(
			(
				loesung
				+ [
					Spiel.z("NAR", "W1_HOGG_NAR_0790"),
					Spiel.z("ALW", "W1_HOGG_ALW_0800"),
					_r6b_setzen,
					Spiel.z("MAX", "W1_HOGG_MAX_0810"),
					Spiel.z("ALW", "W1_HOGG_ALW_0820"),
					_zeugnis_geben,  # R5-W1-22: erst nachdem Alwin sagt, dass er es holt
					Spiel.nahansicht_zeigen.bind("zeugnis"),
					Spiel.z("MAX", "W1_HOGG_MAX_0830"),
					Spiel.z("PIX", "W1_HOGG_PIX_0840"),
					Spiel.z("ALW", "W1_HOGG_ALW_0850"),
				]
			)
		)
	)
	await _r6b_setzen()
	await _zeugnis_geben()


func _r6b_setzen() -> void:
	if Zustand.geloest("R6b"):
		return
	await flasche_zurueck()
	await Spiel.geben("Leuchttrank")
	await Spiel.abgeben("Hinweiszettel")  # verbraucht, reist nicht mit (Review Fund 34)
	Zustand.loese("R6b")


## Nur aus bestanden(): einmal in der Szene, einmal danach, falls sie übersprungen wurde.
func _zeugnis_geben() -> void:
	if not I.is_item_in_inventory("Zeugnis", C.Max):
		await Spiel.geben("Zeugnis")
