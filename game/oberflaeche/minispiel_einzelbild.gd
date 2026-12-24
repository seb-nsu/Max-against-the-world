extends CQMinispiel
## Vier Einzelbilder der Fabrik zur Wahl (raetsel/welt-4.md, Rätsel 10c). Vorher stand dort eine
## Liste „Einzelbild 1“ bis „4“ ohne Bilder und ohne „Zurück“ (Review 23.12., R6-W4-227). Die
## Bilder sind aus dem Raumbild und dem Arbeiter gezeichnet, wie die Ansehen-Zeilen sie beschreiben:
## 1 Arbeiter winkt, Bottich zu; 2 Hebel gezogen; 3 Bottich offen; 4 Laufband rast.
##
## Im Testmodus kommt die Wahl aus Spiel.vorgabe_auswahl (Index 0 bis 3), wie früher.

const RAUM_ZU := preload("res://grafik/hintergruende/w4_bg_fondue_fabrik_v01.png")
const RAUM_OFFEN := preload("res://grafik/hintergruende/w4_bg_fondue_fabrik_offen_v01.png")
const FENSTER := Rect2(80, 22, 480, 316)
const GROESSE := Vector2(216, 112)
const ABSTAND := Vector2(16, 20)
const ERSTER := Vector2(16, 22)
## Ausschnitt des Raumbilds: Bottiche, Laufband und Hebel, ohne den Scheinwerfer am Himmel
const AUSSCHNITT := Rect2(66, 76, 520, 270)
const ARBEITER := Vector2(535, 306)
const LAUFBAND := Rect2(345, 170, 145, 76)
## Bewegung und Bild des Arbeiters je Einzelbild
const POSE := [["idle", 0], ["hebel", 14], ["hebel", 24], ["idle", 2]]

var _fenster: Panel


func zeigen() -> void:
	_fenster = STIL.panel(FENSTER.position, FENSTER.size)
	add_child(_fenster)
	var titel := STIL.label(tr("UI_MS_EINZELBILD_TITEL"), 9, STIL.GELB)
	titel.position = Vector2(8, 1)
	_fenster.add_child(titel)
	for i in 4:
		var name_key := "UI_OBJ_EINZELBILD_%d" % (i + 1)
		var k := Button.new()
		k.focus_mode = Control.FOCUS_ALL
		k.tooltip_text = tr(name_key)
		k.position = ERSTER + Vector2(i % 2, i / 2) * (GROESSE + ABSTAND)
		k.size = GROESSE
		k.clip_contents = true
		k.pressed.connect(zug_melden.bind(["bild", i]))
		for zustand in ["normal", "hover", "focus", "pressed"]:
			k.add_theme_stylebox_override(zustand, STIL.flaeche(STIL.DUNKEL, STIL.DUNKEL, 0))
		var bild := Control.new()
		bild.size = GROESSE
		bild.clip_contents = true
		bild.mouse_filter = Control.MOUSE_FILTER_IGNORE
		bild.draw.connect(_zeichnen.bind(bild, k, i))
		for s: Signal in [k.mouse_entered, k.mouse_exited, k.focus_entered, k.focus_exited]:
			s.connect(bild.queue_redraw)
		k.add_child(bild)
		_fenster.add_child(k)
		var unten := STIL.label(tr(name_key), 8)
		unten.position = k.position + Vector2(0, GROESSE.y)
		unten.size = Vector2(GROESSE.x, 14)
		unten.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		_fenster.add_child(unten)
		if i == 0:
			k.grab_focus.call_deferred()
	var ab := STIL.knopf(tr("UI_MENUE_ZURUECK"), 9)
	ab.pressed.connect(zug_melden.bind(["ab"]))
	ab.position = Vector2(185, 284)
	ab.size = Vector2(110, 22)
	_fenster.add_child(ab)


## Index des gewählten Bilds oder -1 bei „Zurück“.
func wahl() -> int:
	if automatik():
		var w := (
			int(Spiel.vorgabe_auswahl.pop_front()) if not Spiel.vorgabe_auswahl.is_empty() else 2
		)
		Telemetrie.auswahl("UI_OBJ_EINZELBILD_%d" % (w + 1), w)
		return w
	var z := await zug()
	return int(z[1]) if z[0] == "bild" else -1


func _zeichnen(auf: Control, k: Button, i: int) -> void:
	var s := GROESSE.x / AUSSCHNITT.size.x
	auf.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	hintergrund(auf, RAUM_OFFEN if i == 2 else RAUM_ZU, AUSSCHNITT, Rect2(Vector2.ZERO, GROESSE))
	if i == 3:
		# Das Band rast: verwischte Käsestücke und Striche dahinter
		for n in 4:
			var ziel := Rect2(
				(LAUFBAND.position - AUSSCHNITT.position + Vector2(-9.0 * (n + 1), 0)) * s,
				LAUFBAND.size * s
			)
			auf.draw_texture_rect_region(RAUM_ZU, ziel, LAUFBAND, Color(1, 1, 1, 0.4 - n * 0.08))
		for n in 5:
			var y := (182.0 + n * 11.0 - AUSSCHNITT.position.y) * s
			var x := (300.0 - (n % 2) * 14.0 - AUSSCHNITT.position.x) * s
			auf.draw_line(Vector2(x, y), Vector2(x + 26.0 + (n % 3) * 9.0, y), Color.WHITE, 1.5)
	figur_bild(
		auf,
		(ARBEITER - AUSSCHNITT.position) * s,
		"fabrikarbeiter",
		POSE[i][0],
		POSE[i][1],
		179.0 * s
	)
	var aktiv := k.is_hovered() or k.has_focus()
	auf.draw_rect(Rect2(Vector2.ZERO, GROESSE), STIL.GELB if aktiv else STIL.RAND, false, 4.0)
