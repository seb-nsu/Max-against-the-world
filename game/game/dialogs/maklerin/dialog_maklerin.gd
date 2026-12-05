@tool
extends CQDialog
# Gespräch „Maklerin“. Angelegt vom Godot-Bau; ab hier handgeschrieben.
# Optionen und Antworten kommen aus dem Bauplan (Abschnitt „Gespräche“ im Skript).
# Sonderfälle (Hinweisstufen, Bedingungen ohne Rätsel) hier überschreiben.


## Drei Optionen nach Max' Entwicklungsmoment (W1_MAKLERIN_FREI); eine falsche beendet das
## Gespräch (die Maklerin wendet sich ab), die richtige (0470, mit Steckbrief) löst Rätsel 9.
func _nach_option(id: String) -> bool:
	if id == "0470":
		Zustand.loese("R9")
		await Spiel.abgeben("Steckbrief")  # die Maklerin nimmt das Exposé mit (Review Fund 34)
		Spiel.figur_hier("Maklerin", false)
		# Zeldina folgt ab jetzt: gleich zu ihrem Platz bei Max laufen, sonst springt sie beim
		# nächsten Raumzustand oder nach dem Laden dorthin (Klick-Durchspieltest, W3-17)
		if is_instance_valid(R.current):
			await preload("res://skripte/welt_1.gd").begleiter_hinlaufen(R.current)
		# Pixels Hinweis auf die Kreidekritzelei (W1_LUFT_PIX_0485, Review Fund 14) steht schon als
		# letzte Antwort der Option im Bauplan; der zweite Aufruf hier ließ ihn doppelt sagen
		# (Review 21.11., R5-W1-23).
		return true
	return false  # R5-W1-25: nach einer falschen Antwort bleibt das Menü offen


## Bei 0470 springt die Maklerin direkt nach ihrer Zeile 0500 mit dem Schirm von der Wolke, nicht
## erst am Ende des Gesprächs (Review Fund 18).
func antworten(id: String) -> Array:
	var liste: Array = super(id)
	if id != "0470":
		return liste
	var out: Array = []
	for a in liste:
		out.append(a)
		if a.zeile == "W1_LUFT_MAK_0500":
			out.append({"sprecher": "_SPRUNG", "zeile": ""})
		# AP-10: Toadi rennt über die Ranke herein, bevor er spricht („Du bist mir nachgerannt“),
		# statt aus dem Off zu reden
		if out.size() >= 2 and out[-1].zeile == "W1_LUFT_TOA_0600":
			out.insert(out.size() - 1, {"sprecher": "_TOADI", "zeile": ""})
	return out


func waehlen(id: String) -> bool:
	if id != "0470":
		return await super(id)
	var opt := get_option(id)
	if is_instance_valid(opt):
		opt.used = true
	Telemetrie.dialog_option(script_name, id)
	await Spiel.sagen("MAX", _plan_option(id).get("frage", id))
	for a in await antworten(id):
		if a.sprecher == "_SPRUNG":
			await _sprung()
		elif a.sprecher == "_TOADI":
			await _toadi_kommt()
		else:
			await Spiel.sagen(a.sprecher, a.zeile)
	_toadi_geht()
	return not await _nach_option(id)


func _sprung() -> void:
	var mak := C.get_character("Maklerin")
	if is_instance_valid(mak) and mak.is_inside_tree() and mak.has_method("springen_zu"):
		await mak.springen_zu(mak.position + Vector2(70, 40), 30.0, 0.5)
		await mak.ausblenden_und_weg(0.3)


## AP-10 (R5-AN-10): Toadi kommt vom Rankenende links ins Bild gerannt, keucht und bleibt links neben
## Max stehen. Er startet knapp außerhalb des Bildausschnitts, damit der Lauf nicht Sekunden dauert.
func _toadi_kommt() -> void:
	if CQFigur.gesten_aus() or not is_instance_valid(R.current) or not is_instance_valid(C.player):
		return
	var mx := C.player.position
	var von := Vector2(maxf(155.0, mx.x - 340.0), clampf(mx.y, 266.0, 320.0))
	Spiel.figur_hier("Toadi", true, von)
	if not R.current.has_character("Toadi"):
		return
	var t := C.get_character("Toadi") as CQFigur
	var ziel := Vector2(mx.x - 90.0, mx.y + 4.0)
	for dx in [90.0, 130.0, 170.0]:
		var p := Vector2(mx.x - dx, mx.y + 4.0)
		if Spiel.figur_im_weg(p, [t]) == null:
			ziel = p
			break
	await t.laufen_zu(ziel, 150.0)
	t.schauen_zu(mx.x)
	if t.hat_animation("keuchen"):
		await t.geste("keuchen")


## Nach dem Gespräch läuft Toadi wieder zur Ranke hinab (er gehört auf den Dorfplatz); am Bildrand
## blendet er aus. Läuft nebenher, damit Max sofort wieder spielbar ist.
func _toadi_geht() -> void:
	if not is_instance_valid(R.current) or not R.current.has_character("Toadi"):
		return
	var t := C.get_character("Toadi") as CQFigur
	if CQFigur.gesten_aus():
		Spiel.figur_hier("Toadi", false)
		return
	await t.laufen_zu(Vector2(maxf(155.0, t.position.x - 260.0), t.position.y), 120.0)
	if is_instance_valid(t) and t.is_inside_tree():
		await t.ausblenden_und_weg(0.3)
