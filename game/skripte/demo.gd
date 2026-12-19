class_name CQDemo
extends RefCounted
## Demo-Fassung (Prolog und Welt 1). Entscheidung Sebastian 19.12.2026 (Prüffund 1440): Die Demo
## endet nach dem Übergang ins Zwischenspiel 1, wenn der Rest der Ankunft gelaufen ist (Eierkarton,
## Opas „Kanal 7!“, Pixels Liste). Danach kommt eine Abschlussseite mit Wunschlisten-Knopf.
## Erkannt wird die Demo am Feature-Tag „cq_demo“ der Export-Vorlagen „… Demo“ (export_presets.cfg).
## Texte: docs/uebersetzung/ui.csv, UI_DEMO_*.

## Steam-Seite des Vollspiels. Die App-Nummer gibt es erst, wenn die Seite in Steamworks angelegt ist
## (P6 in docs/offene-punkte.md); bis dahin öffnet der Knopf die Steam-Startseite.
const WUNSCHLISTE := "https://store.steampowered.com/"
const THEMA := "res://game/gui/resources/gui_theme.tres"

## Für Tests: Demo ohne Export-Vorlage einschalten.
static var erzwungen := false


static func aktiv() -> bool:
	return erzwungen or OS.has_feature("cq_demo")


## Abschlussseite über dem Spiel. Gibt die Ebene zurück (für Tests); der Knopf „Hauptmenü“ beendet
## die Sitzung wie der Abspann.
static func ende_zeigen(eltern: Node) -> CanvasLayer:
	if eltern.has_node("DemoEnde"):
		return eltern.get_node("DemoEnde") as CanvasLayer
	var ebene := CanvasLayer.new()
	ebene.name = "DemoEnde"
	ebene.layer = 100
	eltern.add_child(ebene)
	var wurzel := ColorRect.new()
	wurzel.color = Color(0.08, 0.09, 0.15, 1.0)
	wurzel.set_anchors_preset(Control.PRESET_FULL_RECT)
	wurzel.mouse_filter = Control.MOUSE_FILTER_STOP
	if ResourceLoader.exists(THEMA):
		wurzel.theme = load(THEMA)
	ebene.add_child(wurzel)
	var spalte := VBoxContainer.new()
	spalte.position = Vector2(48, 56)
	spalte.size = Vector2(544, 248)
	spalte.add_theme_constant_override("separation", 10)
	wurzel.add_child(spalte)
	for schluessel in ["UI_DEMO_ENDE_TITEL", "UI_DEMO_ENDE_TEXT"]:
		var zeile := Label.new()
		zeile.text = TranslationServer.translate(schluessel)
		zeile.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		zeile.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		zeile.custom_minimum_size = Vector2(544, 0)
		spalte.add_child(zeile)
	var knoepfe := HBoxContainer.new()
	knoepfe.alignment = BoxContainer.ALIGNMENT_CENTER
	knoepfe.add_theme_constant_override("separation", 16)
	knoepfe.size_flags_vertical = Control.SIZE_EXPAND_FILL
	spalte.add_child(knoepfe)
	var wunsch := Button.new()
	wunsch.name = "Wunschliste"
	wunsch.text = TranslationServer.translate("UI_DEMO_WUNSCHLISTE")
	wunsch.pressed.connect(func() -> void: OS.shell_open(WUNSCHLISTE))
	knoepfe.add_child(wunsch)
	var menue := Button.new()
	menue.name = "Hauptmenue"
	menue.text = TranslationServer.translate("UI_DEMO_HAUPTMENUE")
	menue.pressed.connect(func() -> void: Spiel.zum_hauptmenue())
	knoepfe.add_child(menue)
	wunsch.grab_focus.call_deferred()  # Controller: erster Knopf hat den Fokus
	return ebene
