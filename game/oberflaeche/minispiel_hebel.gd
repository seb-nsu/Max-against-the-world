extends CQMinispiel
## Spielfläche von Archimedes' Hebel (raetsel/welt-2.md, Wettkampftage, Disziplin 2; Regeln in
## skripte/minispiele/hebel.gd). Oben links der Hebel von der Seite: hinten der Korb, vorne Max,
## dazwischen der Winkel. Rechts die Knöpfe für Winkel, Absprung, Ausräumen und Später. Unten
## Max' Taschen und der Korb: Ein Klick legt etwas hinein oder holt es wieder heraus, Archimedes
## kommentiert jedes Gewicht. Kein Zeitdruck.
##
## Züge an die Regeln des Abschnitts (skripte/welt_2.gd): ["rein", id], ["raus", id],
## ["winkel", stufe], ["sprung"], ["leeren"], ["zu"].

## Bedienleiste unten über dem bildfüllenden Stadion (Sebastian 12.12.: kein kleines Fenster)
const FENSTER := Rect2(0, 254, 640, 106)
const BILD := Rect2(0, 0, 640, 360)
## Hebel in der Szene: links vor der Sprunggrube des Stadions
const DREHPUNKT := Vector2(148, 210)
const ARM := 62.0
## Sprunggrube im Hintergrundbild (innen) und die Fahne, hinter der Max landen soll
const GRUBE_X := 196.0
const GRUBE_BREITE := 236.0
const BODEN_Y := 236.0
## Archimedes steht links hinter dem Korb und grübelt mit dem Zirkel (Blick zum Hebel und zur Grube)
const ARCHIMEDES_X := 36.0
## Neigung des Balkens je Winkelstufe (Grad): Der Korb hinten steht höher, je steiler
const NEIGUNG := [10.0, 22.0, 34.0]
const FELD := 30
const ABSTAND := 32
const JE_ZEILE := 12
const SAND := Color("d6b46a")
const GRUBE := Color("c49a52")
const HOLZ := Color("8b5a2b")
## Hintergrund: Ausschnitt aus dem Stadion, Maßstab der gemalten Figuren
const STADION := preload("res://grafik/hintergruende/w2_bg_stadion_v01.png")
## Maßstab der Figuren: etwas kleiner als im Raum, damit Zelt und Grube dazu passen (Sebastian 12.12.)
const MASS := 0.64
const KORB_FARBE := Color("b0895a")
const KORB_DUNKEL := Color("6e5134")

var hebel: CQHebel
## Gegenstand-IDs, die in Max' Taschen liegen und ein Gewicht haben (ohne den Korb)
var taschen: Array = []

var _fenster: Panel
var _bild: Control
var _name: Label
var _felder: Array[Control] = []
## Gegenstand-ID → Feld (Taschen und Korb)
var _feld_je_id := {}
## Gegenstand-ID → Bild (für den Korb in der Szene)
var _bild_je_id := {}
var _winkel_knoepfe: Array[Button] = []
var _knoepfe := {}
## Flug nach dem Absprung: 0 bis 1, -1 = Max steht noch auf dem Hebel
var _flug := -1.0
var _flug_ziel := 0.0


func zeigen(h: CQHebel, in_taschen: Array) -> void:
	hebel = h
	taschen = in_taschen.duplicate()
	_bild = szene_anlegen(_zeichnen)
	_bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_fenster = leiste(FENSTER.position, FENSTER.size)
	add_child(_fenster)
	var titel := STIL.label(tr("UI_MS_HEBEL_TITEL"), 9, STIL.GELB)
	titel.position = Vector2(8, 1)
	_fenster.add_child(titel)
	var hilfe := STIL.label(tr("UI_MS_HEBEL_HILFE"), 7, STIL.GRAU)
	hilfe.position = Vector2(140, 4)
	_fenster.add_child(hilfe)
	# Knöpfe rechts: Winkel in drei Stufen, darunter Absprung, Ausräumen, Später
	var wl := STIL.label(tr("UI_MS_HEBEL_WINKEL"), 8)
	wl.position = Vector2(412, 2)
	_fenster.add_child(wl)
	for i in CQHebel.WINKEL.size():
		var w := textknopf(tr("UI_MS_WINKEL_" + str(CQHebel.WINKEL_NAMEN[i]).to_upper()), 8)
		w.toggle_mode = true
		w.pressed.connect(zug_melden.bind(["winkel", i]))
		_fenster.add_child(w)  # erst im Baum gilt die Schrift des Themas
		w.position = Vector2(460 + i * 58, 2)
		w.size = Vector2(54, 18)
		_winkel_knoepfe.append(w)
	_knopf("sprung", "UI_W2_HEBEL_ZIEHEN", Vector2(412, 24), Vector2(220, 30), 10)
	_knopf("leeren", "UI_W2_KORB_LEEREN", Vector2(412, 58), Vector2(220, 20), 8)
	_knopf("zu", "UI_MS_SPAETER", Vector2(412, 82), Vector2(220, 20), 8)
	var tl := STIL.label(tr("UI_MS_HEBEL_TASCHEN"), 8)
	tl.position = Vector2(8, 16)
	_fenster.add_child(tl)
	var kl := STIL.label(tr("UI_MS_HEBEL_KORB"), 8)
	kl.position = Vector2(8, 62)
	_fenster.add_child(kl)
	_name = STIL.label("", 8, STIL.GELB)
	_name.position = Vector2(80, 16)
	_fenster.add_child(_name)
	aktualisieren()
	if not Spiel.testmodus:
		_knoepfe["sprung"].grab_focus.call_deferred()
	# Archimedes steht im Raum dahinter; seine Kommentare kommen in die freie Fläche zwischen Taschen und
	# Korb (über dem Hebel liefen zwei Zeilen aus dem Bild und über die Knöpfe, Prüffund 64)
	blase("Archimedes", Vector2(ARCHIMEDES_X, BODEN_Y - 180 * MASS))
	blase("Max", Vector2(DREHPUNKT.x + ARM, BODEN_Y - 200 * MASS))


func _knopf(
	zug_name: String, text_key: String, pos: Vector2, groesse: Vector2, schrift_groesse: int
) -> void:
	var k := textknopf(tr(text_key), schrift_groesse)
	k.pressed.connect(zug_melden.bind([zug_name]))
	_fenster.add_child(k)
	k.position = pos
	k.size = groesse
	_knoepfe[zug_name] = k


## Nächster Zug. Im Testmodus aus Spiel.vorgabe_auswahl: 0 = abspringen, 1 = Korb ausräumen;
## ohne Vorgabe wird abgesprungen.
func naechster_zug() -> Array:
	if automatik():
		var w := (
			int(Spiel.vorgabe_auswahl.pop_front()) if not Spiel.vorgabe_auswahl.is_empty() else 0
		)
		Telemetrie.auswahl("UI_W2_HEBEL_ZIEHEN" if w == 0 else "UI_W2_KORB_LEEREN", w)
		return ["sprung"] if w == 0 else (["leeren"] if w == 1 else ["zu"])
	return await zug()


## Taschen, Korb und Winkel neu zeichnen (nach jedem Zug).
func aktualisieren() -> void:
	for f in _felder:
		f.queue_free()
	_felder.clear()
	_feld_je_id.clear()
	var i := 0
	for id in taschen:
		if id in hebel.korb:
			continue
		_feld(id, Vector2(8 + (i % JE_ZEILE) * ABSTAND, 28 + (i / JE_ZEILE) * ABSTAND), "rein")
		i += 1
	for j in hebel.korb.size():
		_feld(hebel.korb[j], Vector2(8 + j * ABSTAND, 74), "raus")
	for w in _winkel_knoepfe.size():
		_winkel_knoepfe[w].set_pressed_no_signal(w == hebel.winkel)
	if _knoepfe.has("leeren"):
		_knoepfe["leeren"].disabled = hebel.korb.is_empty()
	if is_instance_valid(_bild):
		_bild.queue_redraw()


## Feld eines Gegenstands in den Taschen oder im Korb (für Tests), sonst null.
func feld_knopf(id: String) -> Button:
	return _feld_je_id.get(id)


## Knopf "sprung", "leeren", "zu" oder "winkel_0" bis "winkel_2" (für Tests).
func knopf(name: String) -> Button:
	if name.begins_with("winkel_"):
		return _winkel_knoepfe[int(name.trim_prefix("winkel_"))]
	return _knoepfe.get(name)


## Lage der Felder (für Tests: Kein Feld liegt auf einem anderen, alle im Fenster).
func felder() -> Array:
	var out := []
	for f in _felder:
		if not f.is_queued_for_deletion():
			out.append(Rect2(f.position, f.size))
	return out


func _feld(id: String, pos: Vector2, zug_name: String) -> void:
	var f := Button.new()
	f.position = pos
	f.size = Vector2(FELD, FELD)
	f.focus_mode = Control.FOCUS_ALL
	f.add_theme_stylebox_override("normal", STIL.flaeche(STIL.FELD, STIL.AKTIV, 1))
	f.add_theme_stylebox_override("hover", STIL.flaeche(STIL.AKTIV, STIL.GELB, 1))
	f.add_theme_stylebox_override("focus", STIL.flaeche(STIL.AKTIV, STIL.GELB, 1))
	f.add_theme_stylebox_override("pressed", STIL.flaeche(STIL.HOVER, STIL.ORANGE, 1))
	_fenster.add_child(f)
	_felder.append(f)
	_feld_je_id[id] = f
	var sn := Spiel.PIXEL_FELD if id == "pixel" else Bauplan.gegenstand_script_name(id)
	var name_key := (
		"UI_OBJ_PIXEL" if id == "pixel" else str(Bauplan.gegenstand(sn).get("name_key", sn))
	)
	var bild := TextureRect.new()
	bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var item := I.get_item_instance(sn) if not sn.is_empty() else null
	if is_instance_valid(item):
		# Gegenstände außerhalb der Leiste haben ihr Bild noch nicht geladen (Prüffund 1420: grüne
		# Platzhalter „Not“, „Thu“, „Dos“), also erst an den Zustand anpassen.
		if item.has_method("aussehen_anpassen"):
			item.aussehen_anpassen()
		bild.texture = item.texture
		_bild_je_id[id] = item.texture
	bild.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	bild.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	bild.position = Vector2(3, 3)
	bild.size = Vector2(FELD - 6, FELD - 6)
	bild.mouse_filter = Control.MOUSE_FILTER_IGNORE
	f.add_child(bild)
	f.tooltip_text = tr(name_key)
	f.mouse_entered.connect(func(): _name.text = tr(name_key))
	f.focus_entered.connect(func(): _name.text = tr(name_key))
	f.mouse_exited.connect(func(): _name.text = "")
	f.pressed.connect(zug_melden.bind([zug_name, id]))


## Der Absprung im Bild: Der Balken schlägt um, Max fliegt. ergebnis wie CQHebel.ergebnis().
func sprung(ergebnis: String) -> void:
	_flug_ziel = {"leicht": 0.3, "treffer": 0.72, "schwer": 1.3}.get(ergebnis, 0.3)
	_flug = 0.0
	if Spiel.testmodus:
		_flug = 1.0
		return
	var t := create_tween()
	t.tween_property(self, "_flug", 1.0, 0.9)
	await t.finished
	if ergebnis != "treffer":
		CQEffekte.wackeln_ebene(self, 3.0, 0.3)
	await pause(0.4)


## Max steht wieder auf dem Hebel (nach einem Fehlversuch).
func neu_aufstellen() -> void:
	_flug = -1.0
	aktualisieren()


func _process(_delta: float) -> void:
	if is_instance_valid(_bild):  # auch im Stand: die Figuren atmen
		_bild.queue_redraw()


func _zeichnen() -> void:
	var b := _bild
	var boden := BODEN_Y
	b.draw_texture(STADION, Vector2.ZERO)
	# Fahne an der Sprunggrube: dahinter soll Max landen
	var fahne := GRUBE_X + GRUBE_BREITE * 0.545
	b.draw_line(Vector2(fahne, boden - 30), Vector2(fahne, boden - 4), Color.WHITE, 2.0)
	b.draw_colored_polygon(
		PackedVector2Array(
			[
				Vector2(fahne, boden - 30),
				Vector2(fahne + 14, boden - 25),
				Vector2(fahne, boden - 20)
			]
		),
		Color("e43b44")
	)
	# Archimedes grübelt links neben dem Hebel
	schatten(b, Vector2(ARCHIMEDES_X, boden), 46.0)
	figur_bild(
		b,
		Vector2(ARCHIMEDES_X, boden),
		"archimedes",
		"gruebeln",
		takt("archimedes", "gruebeln"),
		198.0 * MASS
	)
	# Balken: vor dem Absprung steht der Korb hinten hoch, danach schlägt er um
	var grad: float = NEIGUNG[hebel.winkel]
	if _flug >= 0.0:
		grad = lerpf(grad, -grad, minf(1.0, _flug * 4.0))
	var richtung := Vector2.from_angle(deg_to_rad(grad))  # nach vorne (rechts), vor dem Absprung abwärts
	var hinten := DREHPUNKT - richtung * ARM
	var vorne := DREHPUNKT + richtung * ARM
	# Bock aus Holz unter dem Drehpunkt, Schatten, dann der Balken mit Maserung
	schatten(b, Vector2(DREHPUNKT.x, boden), 46.0)
	b.draw_colored_polygon(
		PackedVector2Array(
			[DREHPUNKT, Vector2(DREHPUNKT.x - 14, boden), Vector2(DREHPUNKT.x + 14, boden)]
		),
		HOLZ.darkened(0.25)
	)
	b.draw_polyline(
		PackedVector2Array(
			[Vector2(DREHPUNKT.x - 14, boden), DREHPUNKT, Vector2(DREHPUNKT.x + 14, boden)]
		),
		FIGUR_RAND,
		1.0
	)
	b.draw_line(hinten, vorne, FIGUR_RAND, 7.0)
	b.draw_line(hinten, vorne, HOLZ, 5.0)
	b.draw_line(hinten + Vector2(0, -1), vorne + Vector2(0, -1), HOLZ.lightened(0.25), 1.0)
	b.draw_circle(DREHPUNKT, 3.0, FIGUR_RAND)
	_korb_zeichnen(b, hinten, grad)
	# Max vorne auf dem Balken oder im Flug
	var max_pos := vorne
	if _flug >= 0.0:
		# oberes Ende nach dem Umschlagen
		var start := DREHPUNKT + Vector2.from_angle(deg_to_rad(-NEIGUNG[hebel.winkel])) * ARM
		var ziel_x := lerpf(start.x, GRUBE_X + GRUBE_BREITE * _flug_ziel, _flug)
		var hoehe := sin(PI * _flug) * (24.0 + 70.0 * _flug_ziel)
		max_pos = Vector2(ziel_x, lerpf(start.y, boden, _flug) - hoehe)
		schatten(b, Vector2(ziel_x, boden), 46.0, 0.2 + 0.2 * _flug)
		var bilder := 17
		figur_bild(
			b, max_pos, "max", "katapult", mini(int(_flug * bilder), bilder - 1), 200.0 * MASS
		)
	else:
		figur_bild(b, max_pos, "max", "idle", takt("max", "idle"), 200.0 * MASS)


## Geflochtener Korb hinten auf dem Balken (steht auf ihm und kippt mit); darin liegen die
## Gegenstände selbst statt einer Zahl
func _korb_zeichnen(b: CanvasItem, hinten: Vector2, grad: float) -> void:
	var breit := 40.0
	var hoch := 24.0
	var dinge: Array = hebel.korb
	var w := deg_to_rad(grad)
	b.draw_set_transform(hinten + Vector2(12, 0).rotated(w), w, Vector2.ONE)
	var boden := -3.0  # Oberkante des Balkens
	# Gegenstände ragen oben aus dem Korb, leicht versetzt übereinander
	for j in dinge.size():
		var tex: Texture2D = _bild_je_id.get(dinge[j])
		if tex == null:
			continue
		var g := 22.0
		var x := -breit / 2.0 + 3.0 + fmod(j * 11.0, breit - g - 4.0)
		var y := boden - hoch - g * 0.5 - floorf(j / 3.0) * 6.0
		b.draw_texture_rect(tex, Rect2(x, y, g, g), false)
	var korb := PackedVector2Array(
		[
			Vector2(-breit / 2.0, boden - hoch),
			Vector2(breit / 2.0, boden - hoch),
			Vector2(breit / 2.0 - 5.0, boden),
			Vector2(-breit / 2.0 + 5.0, boden)
		]
	)
	b.draw_colored_polygon(korb, KORB_FARBE)
	for r in 4:  # Flechtwerk
		var y := boden - hoch + 5.0 + r * 5.0
		b.draw_line(
			Vector2(-breit / 2.0 + 2.0 + r, y), Vector2(breit / 2.0 - 2.0 - r, y), KORB_DUNKEL, 1.0
		)
	for k in 6:
		var x := -breit / 2.0 + 5.0 + k * 6.0
		b.draw_line(Vector2(x, boden - hoch), Vector2(x + (k - 2.5) * 0.6, boden), KORB_DUNKEL, 1.0)
	korb.append(korb[0])
	b.draw_polyline(korb, FIGUR_RAND, 1.0)
	b.draw_line(
		Vector2(-breit / 2.0 - 1, boden - hoch),
		Vector2(breit / 2.0 + 1, boden - hoch),
		KORB_DUNKEL,
		2.0
	)
	b.draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
