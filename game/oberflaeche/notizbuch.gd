extends CanvasLayer
## Notizbuch (05-spielsysteme.md, Bildschirme). Öffnet sich immer auf Seite 1.
## Seite 1: aktuelle Ziele (offene Rätselschritte aus der Hinweis-Datei); ein Klick auf ein
##          Ziel macht es zum Schritt, den die Hilfe-Pfote nimmt (Hinweis-Regel 2).
## Seite 2: Regeln und Passwort-Teile (erst nach geöffneter Nahansicht; im Prolog leer;
##          die Graubox zeigt nur den Namen der Nahansicht).
## Seite 3: Pixels Einkaufsliste (je Welt ein Wunsch; im Prolog leer), siehe einkaufsliste().
## Seite 4: Opas Nachrichten von der Lichterkette, sobald es welche gibt (Welt 4 und Finale), siehe
##          nachrichten().

signal geschlossen

const THEMA := "res://game/gui/resources/gui_theme.tres"
## Gemalte Doppelseite (tools/nahansichten_prolog.py, Review Fund 29) und Tinte für die Schrift
const SEITE_BILD := "res://grafik/oberflaeche/notizbuch_seite.png"
const TINTE := Color("34243c")
const TINTE_HELL := Color("7a5c48")
const SEITEN := ["UI_NOTIZBUCH_ZIELE", "UI_NOTIZBUCH_REGELN", "UI_NOTIZBUCH_EINKAUF"]
## Opas Antworten, Reihenfolge wie NACHRICHTEN in skripte/welt_4.gd
const OPA_NACHRICHTEN := [
	"W4_HALL_OPA_0060",
	"W4_HALL_OPA_0100",
	"W4_HALL_OPA_0130",
	"W4_HALL_OPA_0170",
	"W4_HALL_OPA_0200",
	"W4_HALL_OPA_0230"
]
const LEER := ["UI_NOTIZBUCH_LEER", "UI_NOTIZBUCH_LEER_REGELN", "UI_NOTIZBUCH_LEER_EINKAUF"]

var seite := 0
var _inhalt: VBoxContainer
var _rolle: ScrollContainer
var _titel: Label
var _zurueck: Button
var _weiter: Button

## Breite der Schreibfläche; lange Einträge brechen um, statt über den Seitenrand zu laufen, und die
## Fläche rollt, statt über die Knöpfe zu wachsen (Review 21.11., R5-W2-48)
const BREITE := 470.0


func _ready() -> void:
	layer = 12
	# Neben der Seite lief das Spiel weiter: Figuren ansprechbar, Inventar bedienbar (Review 23.12., R6-W4-127)
	var sperre := Control.new()
	sperre.name = "Sperre"
	sperre.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(sperre)
	var wurzel := Panel.new()
	wurzel.position = Vector2(60, 32)
	wurzel.size = Vector2(520, 296)
	if ResourceLoader.exists(THEMA):
		wurzel.theme = load(THEMA)
	add_child(wurzel)
	if ResourceLoader.exists(SEITE_BILD):
		wurzel.add_theme_stylebox_override("panel", StyleBoxEmpty.new())
		var papier := TextureRect.new()
		papier.texture = load(SEITE_BILD)
		papier.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		papier.size = wurzel.size
		papier.mouse_filter = Control.MOUSE_FILTER_IGNORE
		wurzel.add_child(papier)

	_titel = Label.new()
	_titel.position = Vector2(24, 14)
	_titel.add_theme_color_override("font_color", TINTE)
	wurzel.add_child(_titel)
	_rolle = ScrollContainer.new()
	_rolle.position = Vector2(24, 48)
	_rolle.size = Vector2(BREITE + 12, 200)
	_rolle.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	wurzel.add_child(_rolle)
	_inhalt = VBoxContainer.new()
	_inhalt.custom_minimum_size.x = BREITE
	_rolle.add_child(_inhalt)
	_zurueck = _knopf(wurzel, "UI_SEITE_ZURUECK", Vector2(16, 256))
	_zurueck.pressed.connect(func(): blaettern(-1))
	# Schließen, Zeigen, Weiter in einer Reihe mit festem Abstand: Mit großer Schrift liefen die Wörter
	# bei festen Positionen ineinander (Prüffund 64, „SchließenZeigen“)
	var reihe := HBoxContainer.new()
	reihe.position = Vector2(208, 260)
	reihe.size = Vector2(290, 0)
	reihe.alignment = BoxContainer.ALIGNMENT_END
	reihe.add_theme_constant_override("separation", 18)
	wurzel.add_child(reihe)
	var zu := _knopf(reihe, "UI_SCHLIESSEN", Vector2.ZERO)
	zu.pressed.connect(schliessen)
	# „Zeigen“: nimmt das Notizbuch in die Hand, dann das Ziel anklicken (FBI-Agent, Hyäne, Geier)
	var zeigen_knopf := _knopf(reihe, "UI_NOTIZBUCH_ZEIGEN", Vector2.ZERO)
	zeigen_knopf.pressed.connect(_zeigen_in_die_hand)
	_weiter = _knopf(reihe, "UI_SEITE_WEITER", Vector2.ZERO)
	_weiter.pressed.connect(func(): blaettern(1))
	zeigen()


func blaettern(richtung: int) -> void:
	seite = clampi(seite + richtung, 0, seiten().size() - 1)
	zeigen()


## Opas Auftrag je Welt, als feste erste Zeile über den Zielen (ChatGPT-Prüfung 19.12., 8.2): Gerade in
## Welt 4 stehen zu Beginn nur wenige Schritte offen, weil Ziele erst nach dem Betreten ihres Raums erscheinen.
const HAUPTZIEL := {
	"welt-1": "UI_ZIEL_HAUPT_W1",
	"welt-2": "UI_ZIEL_HAUPT_W2",
	"welt-3": "UI_ZIEL_HAUPT_W3",
	"welt-4": "UI_ZIEL_HAUPT_W4",
}

## Welt 3: Ebene, auf der ein Ziel liegt, nach dem Raum des Rätsels (raetsel/welt-3.md, Ebenen-Tabelle;
## ChatGPT-Prüfung 19.12., 4.5)
const EBENE := {
	"unterstadt_strasse": "UI_EBENE_REALITAET",
	"apothekengasse": "UI_EBENE_REALITAET",
	"widerstandsbasis": "UI_EBENE_REALITAET",
	"kuehlung": "UI_EBENE_REALITAET",
	"laboreingang": "UI_EBENE_REALITAET",
	"stadtstrasse": "UI_EBENE_SIMULATION",
	"kueche_orakel": "UI_EBENE_SIMULATION",
	"buero_50": "UI_EBENE_SIMULATION",
	"testkammer_1": "UI_EBENE_LABOR",
	"testkammer_2": "UI_EBENE_LABOR",
	"testkammer_3": "UI_EBENE_LABOR",
	"kern": "UI_EBENE_LABOR",
}


## Die Ziele von Seite 1 als [{schritt, text_key, ebene_key}] (auch für Tests). ebene_key ist nur in Welt 3
## gesetzt, sonst leer.
static func ziele() -> Array:
	var out := []
	var praefix: String = Bauplan.plaene.get(Zustand.abschnitt, {}).get("praefix", "")
	for schritt in Zustand.offene_schritte():
		# Schlüssel-Schema UI_ZIEL_<Abschnitt>_<Rätsel-ID> (05-spielsysteme.md)
		var ebene := ""
		if Zustand.abschnitt == "welt-3":
			ebene = EBENE.get(str(Zustand.raetsel(schritt).get("raum", "")), "")
		out.append(
			{
				schritt = schritt,
				text_key = "UI_ZIEL_%s_%s" % [praefix, schritt.to_upper()],
				ebene_key = ebene
			}
		)
	# Ziele, die an keinem Rätselschritt hängen (Welt 4 nach dem Sieg, Geburtstag im Finale)
	var zusatz: Variant = Spiel.regel_wert("notizbuch_ziele")
	if zusatz is Array:
		for key in zusatz:
			out.append({schritt = "", text_key = key, ebene_key = ""})
	return out


## Text einer Zielzeile, in Welt 3 mit der Ebene davor („Simulation: Ins Büro kommen“)
static func ziel_text(z: Dictionary) -> String:
	var t := TranslationServer.translate(z.text_key)
	if str(z.get("ebene_key", "")) != "":
		t = "%s: %s" % [TranslationServer.translate(z.ebene_key), t]
	return t


## Seite 2: Regeln aus Nahansichten, die im aktuellen Abschnitt angesehen wurden (Satzung …).
## Der Prolog trägt nichts ein (Kalender und Zettel sind keine Regeln).
## Regeln in Kurzform unter ihrer Überschrift (GD-W1-06, R5-W2-01, Sebastian 03.12.2026).
## Einträge mit „·“ vorn sind eingerückte Unterzeilen.
const REGEL_ZEILEN := {
	maerchen_satzung = ["·UI_NB_SATZUNG_1", "·UI_NB_SATZUNG_2", "·UI_NB_SATZUNG_3"],
	faehrtafel = ["·UI_NB_FAEHRE_1", "·UI_NB_FAEHRE_2", "·UI_NB_FAEHRE_3"],
}


static func regeln() -> Array:
	var out := []
	if Zustand.abschnitt == "prolog":
		return out
	for n in Bauplan.plaene.get(Zustand.abschnitt, {}).get("nahansichten", []):
		if n.id in Zustand.nahansichten:
			out.append(n.name_key)
			out.append_array(REGEL_ZEILEN.get(n.id, []))
	# Zusätzliche Einträge der Welt (Welt 2: Aussagen der Diskus-Verdächtigen, Review 17.11.)
	var zusatz: Variant = Spiel.regel_wert("notizbuch_zusatz")
	if zusatz is Array:
		out.append_array(zusatz)
	return out


## Seite 3: Pixels Einkaufsliste. Der Wert EINKAUFSLISTE zählt die Wünsche (einer je Rückkehr,
## der vierte in Welt 4). Im Finale steht ab dem Wohnzimmer der Eintrag darunter, den Max in
## FI_WOHN_MAX_0165 vorliest.
static func einkaufsliste() -> Array:
	var out := []
	for i in clampi(int(Zustand.wert("EINKAUFSLISTE", 0)), 0, 4):
		out.append("UI_EINKAUF_%d" % (i + 1))
	if Zustand.ist("FI_WOHN_ANKUNFT"):
		out.append("UI_EINKAUF_SOFA")
	return out


## Seite 4: Was Opa an der Lichterkette geschrieben hat. Max sagt „ich hab sogar mitgeschrieben“ und die
## Pfote nennt „die Seite mit Opas Nachrichten“, die es nicht gab (Review 23.12., R6-W4-216).
static func nachrichten() -> Array:
	var gehoert: Array = (Zustand.wert("W4_NACHRICHTEN", []) as Array).map(func(n): return int(n))
	return (
		range(OPA_NACHRICHTEN.size())
		. filter(func(n): return n in gehoert)
		. map(func(n): return OPA_NACHRICHTEN[n])
	)


static func seiten() -> Array:
	return SEITEN + ([] if nachrichten().is_empty() else ["UI_NOTIZBUCH_NACHRICHTEN"])


func zeigen() -> void:
	_titel.text = tr(seiten()[seite])
	# erste und letzte Seite: kein Blättern ins Leere (R5-P-05b)
	_zurueck.disabled = seite == 0
	_weiter.disabled = seite == seiten().size() - 1
	_rolle.scroll_vertical = 0
	for k in _inhalt.get_children():
		_inhalt.remove_child(k)
		k.queue_free()
	var eintraege := []
	if seite == 0:
		var auftrag: String = HAUPTZIEL.get(Zustand.abschnitt, "")
		if auftrag != "":
			var a := Label.new()
			a.text = tr(auftrag)
			a.add_theme_color_override("font_color", Color(0.95, 0.8, 0.45))
			eintraege.append(a)
		for z in ziele():
			var b := Button.new()
			b.text = (
				("> " if z.schritt and z.schritt == Zustand.notizbuch_ziel else "") + ziel_text(z)
			)
			b.flat = true
			b.alignment = HORIZONTAL_ALIGNMENT_LEFT
			b.pressed.connect(
				func():
					Zustand.notizbuch_ziel = z.schritt
					zeigen()
			)
			eintraege.append(b)
	elif seite == 1:
		for key in regeln():
			var l := Label.new()
			l.text = ("    " + tr(key.trim_prefix("·"))) if key.begins_with("·") else "- " + tr(key)
			eintraege.append(l)
	elif seite == 3:
		for key in nachrichten():
			var l := Label.new()
			l.text = "- " + tr(key)
			eintraege.append(l)
	else:
		for key in einkaufsliste():
			var l := Label.new()
			l.text = "- " + tr(key)
			eintraege.append(l)
	if eintraege.is_empty() or (seite == 0 and ziele().is_empty()):
		var l := Label.new()
		# R5-P-05b (Sebastian, 03.12.2026): jede Seite hat ihren eigenen Leertext
		l.text = tr(LEER[clampi(seite, 0, LEER.size() - 1)])
		eintraege.append(l)
	for e in eintraege:
		if e is Label:
			e.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
			e.custom_minimum_size.x = BREITE
		elif e is Button:
			e.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
			e.custom_minimum_size.x = BREITE
		_tinte(e)
		_inhalt.add_child(e)


func _tinte(c: Control) -> void:
	if not ResourceLoader.exists(SEITE_BILD):
		return
	c.add_theme_color_override("font_color", TINTE)
	if c is Button:
		c.add_theme_color_override("font_hover_color", Color("b13e53"))
		c.add_theme_color_override("font_pressed_color", Color("b13e53"))
		c.add_theme_color_override("font_focus_color", TINTE)
		c.add_theme_stylebox_override("normal", StyleBoxEmpty.new())
		c.add_theme_stylebox_override("hover", StyleBoxEmpty.new())
		c.add_theme_stylebox_override("pressed", StyleBoxEmpty.new())
		c.add_theme_stylebox_override("focus", StyleBoxEmpty.new())
		# Gesperrt (Zurück auf der ersten Seite) ohne dunklen Kasten, nur blasser (Prüffund 1439)
		c.add_theme_stylebox_override("disabled", StyleBoxEmpty.new())
		c.add_theme_color_override("font_disabled_color", Color(TINTE, 0.35))


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		get_viewport().set_input_as_handled()
		schliessen()


func schliessen() -> void:
	geschlossen.emit()


func _zeigen_in_die_hand() -> void:
	schliessen()
	var item = I.get_item_instance("Notizbuch")
	if item != null:
		item.set_active()


func _knopf(eltern: Control, key: String, pos: Vector2) -> Button:
	var b := Button.new()
	b.text = key
	b.position = pos + Vector2(8, 4)
	_tinte(b)
	eltern.add_child(b)
	return b
