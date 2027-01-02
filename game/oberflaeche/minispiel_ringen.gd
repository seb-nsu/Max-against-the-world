extends CQMinispiel
## Spielfläche des Rede-Ringens (raetsel/welt-2.md, Rede-Ringen in der Sandgrube; Regeln in
## skripte/minispiele/rede_ringen.gd). Oben die Sandgrube von der Seite: fünf Schrittlinien, Max
## links, Cicero auf der Linie seiner Beleidigung, rechts die niedrige Mauer. Unten das
## Konter-Panel mit allen gesammelten Kontern; ein falscher Konter bleibt für die Beleidigung, bei
## der er danebenging, ausgegraut. Kein Zeitdruck.
##
## Graubox: Figuren und Grube sind gezeichnete Platzhalter, bis es die Grafik gibt
## (grafik/welt-2.md, Sandgrube).

## Bildfüllend: das Stadion als Szene, unten das Konter-Panel (Sebastian 12.12.)
const ARENA := Rect2(0, 0, 640, 360)
const PANEL := Rect2(0, 194, 640, 166)
## In der Szene: Boden, erste Linie, Abstand der Linien, Mauer (Steinkante der Bahn), Max, Pixel
const BODEN := 182.0
const LINIE_X := 126.0
const LINIE_AB := 40.0
const MAUER_X := 320.0
const MAX_X := 76.0
const PIXEL_X := 24.0
const FIGUR_GROESSE := Vector2(28, 58)
## Maßstab der gemalten Figuren (Bogenhöhe 200 -> 64 Pixel)
## Maßstab der Figuren: etwas kleiner als im Raum, damit Zelt und Grube dazu passen (Sebastian 12.12.)
const MASS := 0.64
## Steinrand am Ende der Grube: so hoch steht Cicero beim Hinübersteigen
const MAUER_HOCH := 9.0
## Weg je Bild in Ciceros Gang (92 px Schrittweite, 12 Bilder)
const CICERO_SCHRITT := 92.0 * MASS / 12.0
const GOLD := Color("fee761")
const HIMMEL := Color("9fd3e8")
const SAND := Color("d6b46a")
const GRUBE := Color("c49a52")
const RAENGE := Color("fff08a")
const KOEPFE := 28
## W2-P17: drei Zuschauer auf der Bank nicken im Zeitraffer ein (tools/nacharbeit/publikum_ringen.py)
const PUBLIKUM := preload("res://grafik/ambiente/w2_publikum_einschlafen.png")
## Hintergrund: Ausschnitt aus dem Stadion (Ränge mit Publikum und Sand)
const STADION := preload("res://grafik/hintergruende/w2_bg_stadion_v01.png")
## Die Sandgrube des Stadions (Rede-Ringen in der Sandgrube), Bild 1:1 wie im Raum
## 50 Pixel Himmel oben weggelassen, damit die Grube über dem Konter-Panel liegt
const STADION_AUSSCHNITT := Rect2(130, 50, 640, 310)
const KREIDE := Color(1, 1, 1, 0.75)
const PUBLIKUM_BILD := Vector2(90, 81)
const PUBLIKUM_POS := Vector2(520, 100)

var ringen: CQRedeRingen
## Konter-Nummer → Zeilen-ID des Konters
var texte := {}

var _arena: Control
var _knoepfe := {}
var _cicero_x := LINIE_X
## Höhe über dem Boden beim Abgang über die Mauer (R6-FA-11)
var _cicero_hoch := 0.0
## Startpunkt des laufenden Gangs; NAN, solange er steht
var _cicero_von := NAN
## Linie (1 bis 5, 6 = Mauer) → Stärke des goldenen Leuchtens (1 bis 0)
var _gold := {}
## Stand der Sonne im Zeitraffer (0 bis 1), -1 = normaler Tag
var _sonne := -1.0
var _schlaf := false
var _jubel := 0.0


func zeigen(r: CQRedeRingen, konter_texte: Dictionary) -> void:
	ringen = r
	texte = konter_texte
	_cicero_x = _x_der_linie(r.linie)
	_arena = szene_anlegen(_zeichnen)
	_arena.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var p := leiste(PANEL.position, PANEL.size)
	add_child(p)
	var titel := STIL.label(tr("UI_MS_RINGEN_TITEL"), 9, STIL.GELB)
	titel.position = Vector2(8, 1)
	p.add_child(titel)
	var hilfe := STIL.label(tr("UI_MS_RINGEN_HILFE"), 7, STIL.GRAU)
	hilfe.position = Vector2(120, 4)
	p.add_child(hilfe)
	var hoehe := minf(25.0, (PANEL.size.y - 21.0) / maxf(1.0, r.konter.size()))
	for i in r.konter.size():
		var k: int = r.konter[i]
		var knopf := textknopf(tr(texte.get(k, "")), 9)
		knopf.alignment = HORIZONTAL_ALIGNMENT_LEFT
		knopf.clip_text = true
		knopf.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		knopf.pressed.connect(zug_melden.bind([k]))
		p.add_child(knopf)  # erst im Baum gilt die Schrift des Themas, sonst wird der Knopf zu hoch
		knopf.position = Vector2(8, 21 + i * hoehe)
		knopf.size = Vector2(PANEL.size.x - 16, hoehe - 2)
		_knoepfe[k] = knopf
	_knoepfe_setzen()
	blasen_setzen()


## Sprechblasen von Max und Cicero über ihre Figuren in der Grube legen.
func blasen_setzen() -> void:
	var kopf := ARENA.position.y + BODEN - 190.0 * MASS
	blase("Max", Vector2(ARENA.position.x + MAX_X, kopf))
	blase("Cicero", Vector2(ARENA.position.x + _cicero_x, kopf))


## Wartet auf den Konter des Spielers und liefert seine Nummer. Im Testmodus kommt die Antwort
## aus Spiel.vorgabe_auswahl: der Index in den wählbaren (nicht ausgegrauten) Kontern.
func konter_wahl() -> int:
	var frei := ringen.angebot()
	_knoepfe_setzen()
	if automatik():
		var w := (
			int(Spiel.vorgabe_auswahl.pop_front()) if not Spiel.vorgabe_auswahl.is_empty() else 0
		)
		var k: int = frei[clampi(w, 0, frei.size() - 1)]
		Telemetrie.auswahl(str(texte.get(k, "")), w)
		return k
	if not Spiel.testmodus and not _knoepfe.is_empty():
		for k in frei:
			if _knoepfe.has(k):
				_knoepfe[k].grab_focus.call_deferred()
				break
	var wahl := -1
	while not wahl in frei:  # ein ausgegrauter Konter zählt nicht
		var z: Array = await zug()
		wahl = int(z[0])
	Telemetrie.auswahl(str(texte.get(wahl, "")), frei.find(wahl))
	return wahl


## Treffer: Cicero stolpert auf die nächste Linie (oder über die Mauer), die Linie leuchtet
## golden, das Publikum jubelt. ringen.linie ist schon weitergezählt.
func treffer() -> void:
	Klang.geraeusch("stadion_jubel")
	_gold[ringen.linie] = 1.0
	_jubel = 1.0
	_knoepfe_setzen()
	# Der letzte Treffer drückt ihn nur an die Mauer; hinüber geht es mit abgang() zum Erzählsatz
	var ziel := MAUER_X - 16.0 if ringen.gewonnen() else _x_der_linie(ringen.linie)
	await _cicero_nach(ziel, 0.45)


## Ciceros Abgang (W2_RING_NAR_0230): mit dem Rücken an der Mauer, dann auf der Mauer, dann dahinter.
func abgang() -> void:
	if Spiel.testmodus:
		_cicero_x = _x_der_linie(ringen.linie)
		return
	await get_tree().create_timer(0.6).timeout
	# Rückwärts Schritt für Schritt: bis an den Steinrand, hinauf, kurz oben stehen, dahinter wieder hinunter
	await _cicero_nach(MAUER_X - 10.0, 0.3)
	await get_tree().create_timer(0.35).timeout
	await _cicero_nach(MAUER_X + 2.0, 0.4, MAUER_HOCH)
	await get_tree().create_timer(0.7).timeout
	await _cicero_nach(MAUER_X + 34.0, 0.65, 0.0)


## Fehlversuch: Ciceros dreistündige Rede im Zeitraffer. Die Sonne wandert, alle schlafen ein.
func zeitraffer() -> void:
	_schlaf = true
	_sonne = 0.0
	if not Spiel.testmodus:
		var t := create_tween()
		t.tween_property(self, "_sonne", 1.0, 2.6)
		await t.finished
	_sonne = -1.0


## Nach dem Zeitraffer: alle wachen auf, Cicero rückt eine Linie zurück (nie hinter Linie 1).
func zurueck() -> void:
	_schlaf = false
	_knoepfe_setzen()
	await _cicero_nach(_x_der_linie(ringen.linie), 0.6)


## Cicero geht zu x (und auf die Höhe hoch): nach rechts rückwärts, den Blick auf Max, nach links vorwärts
func _cicero_nach(x: float, dauer: float, hoch := 0.0) -> void:
	if Spiel.testmodus:
		_cicero_x = x
		_cicero_hoch = hoch
	else:
		_cicero_von = _cicero_x
		var t := create_tween().set_parallel()
		t.tween_property(self, "_cicero_x", x, dauer).set_trans(Tween.TRANS_SINE)
		t.tween_property(self, "_cicero_hoch", hoch, dauer).set_trans(Tween.TRANS_SINE)
		await t.finished
		_cicero_von = NAN
	blasen_setzen()


func _x_der_linie(l: int) -> float:
	if l > CQRedeRingen.LINIEN:
		return MAUER_X + 34.0  # hinter der Mauer
	return LINIE_X + (l - 1) * LINIE_AB


func _wartet_geaendert() -> void:
	_knoepfe_setzen()


## Ausgegraut ist, was bei der aktuellen Beleidigung schon danebenging.
func _knoepfe_setzen() -> void:
	if ringen == null:
		return
	for k in _knoepfe:
		_knoepfe[k].disabled = ringen.ist_gesperrt(k) and not ringen.gewonnen()


func _process(delta: float) -> void:
	for l in _gold.keys():
		# Mit „Flackern reduzieren“ klingt das Leuchten langsamer ab
		_gold[l] -= delta * (1.2 if CQEffekte.flackern_erlaubt() else 0.6)
		if _gold[l] <= 0.0:
			_gold.erase(l)
	_jubel = maxf(0.0, _jubel - delta)
	if is_instance_valid(_arena):
		_arena.queue_redraw()


## Vorn links die Bank mit drei Zuschauern: im Zeitraffer schlafen sie ein, danach bleiben sie schlafend.
func publikum_zeichnen(a: Control) -> void:
	var n := int(PUBLIKUM.get_width() / PUBLIKUM_BILD.x)
	var nr := n - 1
	if _sonne >= 0.0:
		nr = clampi(int(_sonne * 1.6 * n), 0, n - 1)
	var quelle := Rect2(Vector2(nr * PUBLIKUM_BILD.x, 0), PUBLIKUM_BILD)
	a.draw_texture_rect_region(PUBLIKUM, Rect2(PUBLIKUM_POS, PUBLIKUM_BILD), quelle)


func _zeichnen() -> void:
	var a := _arena
	var breite := ARENA.size.x
	hintergrund(a, STADION, STADION_AUSSCHNITT, Rect2(Vector2.ZERO, STADION_AUSSCHNITT.size))
	# Im Zeitraffer wird es Abend und wieder Tag
	if _sonne >= 0.0:
		a.draw_rect(
			Rect2(Vector2.ZERO, ARENA.size), Color(Color("f08a4b"), 0.45 * sin(_sonne * PI))
		)
	if _jubel > 0.0:  # Jubel: die Ränge leuchten kurz auf
		a.draw_rect(Rect2(0, 0, breite, 180), Color(GOLD, 0.22 * minf(1.0, _jubel)))
	if _schlaf:
		for x in [160.0, 420.0]:
			a.draw_string(
				schrift(), Vector2(x, 24), "z z z", HORIZONTAL_ALIGNMENT_LEFT, -1, 12, Color.WHITE
			)
	# Schrittlinien mit Kreide in den Sand gezogen, schräg wie der Boden; die Nummer davor
	for l in range(1, CQRedeRingen.LINIEN + 1):
		var x := _x_der_linie(l)
		var gold: float = _gold.get(l, 0.0)
		var farbe := KREIDE.lerp(GOLD, minf(1.0, gold * 2.0))
		if gold > 0.0:  # goldener Schein, breiter als die Figur davor
			a.draw_colored_polygon(
				PackedVector2Array(
					[
						Vector2(x - 16, BODEN - 24),
						Vector2(x + 16, BODEN - 24),
						Vector2(x + 12, BODEN + 4),
						Vector2(x - 20, BODEN + 4)
					]
				),
				Color(GOLD, minf(0.6, gold))
			)
		a.draw_line(Vector2(x + 3, BODEN - 24), Vector2(x - 2, BODEN + 4), farbe, 2.0)
		a.draw_string(
			schrift(),
			Vector2(x + 4, BODEN - 22),
			str(l),
			HORIZONTAL_ALIGNMENT_LEFT,
			-1,
			10,
			GOLD if l == ringen.linie else KREIDE
		)
	# Mauer: die Steinkante am Ende der Grube (im Bild); leuchtet golden, wenn Cicero darüber muss
	var glanz := minf(1.0, float(_gold.get(CQRedeRingen.LINIEN + 1, 0.0)) * 2.0)
	if glanz > 0.0:
		a.draw_colored_polygon(
			PackedVector2Array(
				[
					Vector2(MAUER_X - 4, BODEN - 30),
					Vector2(MAUER_X + 8, BODEN - 30),
					Vector2(MAUER_X + 6, BODEN + 12),
					Vector2(MAUER_X - 6, BODEN + 12)
				]
			),
			Color(GOLD, 0.6 * glanz)
		)
	if _schlaf:
		publikum_zeichnen(a)
	# Figuren: Pixel am Rand, Max links, Cicero auf seiner Linie
	var pix := "schlafen" if _schlaf else "idle"
	schatten(a, Vector2(PIXEL_X, BODEN + 6), 48.0)
	figur_bild(a, Vector2(PIXEL_X, BODEN + 6), "pixel", pix, takt("pixel", pix), 103.0 * MASS)
	if _schlaf:
		a.draw_string(
			schrift(),
			Vector2(PIXEL_X - 6, BODEN - 50),
			"z z",
			HORIZONTAL_ALIGNMENT_LEFT,
			-1,
			10,
			Color.WHITE
		)
	schatten(a, Vector2(MAX_X, BODEN), 48.0)
	figur_bild(a, Vector2(MAX_X, BODEN), "max", "idle", takt("max", "idle"), 200.0 * MASS)
	var cic := "rede"
	var nr := takt("cicero", cic)
	if not is_nan(_cicero_von):
		cic = "walk"
		nr = roundi((_cicero_von - _cicero_x) / CICERO_SCHRITT)
	schatten(a, Vector2(_cicero_x, BODEN - _cicero_hoch), 48.0)
	figur_bild(a, Vector2(_cicero_x, BODEN - _cicero_hoch), "cicero", cic, nr, 200.0 * MASS, true)
