@tool
extends CQRaum
# Raum „Turmkeller“ (turmkeller). Angelegt vom Godot-Bau nach dem Bauplan; ab hier handgeschrieben.
# CQRaum stellt Spieler und Figuren auf, wendet den Zustand an und speichert automatisch.
# Eigene Szenen: _raum_betreten() und _nach_uebergang() überschreiben.

const Data := preload("room_turmkeller_state.gd")

var state: Data = load("res://game/rooms/turmkeller/room_turmkeller.tres")

var _erster_besuch := false

## Pixels Haarspuren an den Kreuzungen: Zeile nach der Anzahl der Spuren (0200, 0210, 0220)
const SPUR_ZEILEN := ["W1_TURM_PIX_0200", "W1_TURM_PIX_0210", "W1_TURM_PIX_0220"]


func _raum_betreten(erster_besuch: bool) -> void:
	_erster_besuch = erster_besuch


## Die Besen patrouillieren bis Rätsel 11b, danach fegen sie in Abstellkammer 1.
func _zustand_anwenden() -> void:
	super()
	var besen := get_hotspot("Besen")
	if is_instance_valid(besen):
		besen.visible = not Zustand.geloest("R11b")
	_patrouille_anpassen()


## Drei Zauberbesen fegen sichtbar ihre Routen ab (Review Fund 17; vorher lehnten nur gemalte
## Besen an der Wand): gerade Route hin und her, Zickzack, Schleife. Eigene Sprites aus
## grafik/figuren/zauberbesen.png (Gehbilder), Fußpunkt auf der Route, Größe wie Figuren dort.
const BESEN_BILD := "res://grafik/figuren/zauberbesen.png"
const BESEN_DATEN := "res://daten/figuren/zauberbesen.json"
## Zellgröße und Gehbilder kommen aus der JSON-Datei des Sheets (das Sheet wächst mit neuen Bewegungen)
var _besen_zelle := Vector2(52, 104)
var _besen_gehen: Array = [8, 9, 10, 11]
var _besen_spur: Array = []
var _besen_takt := {}
var _besen_spalten := 0
var _besen_zeit := 0.0
## Route → Zeitpunkt, ab dem ihr Besen zur Kammertür abbiegt (nach Pixels Haarspur, Review Fund 17)
var _abbiegen := {}
const KAMMERTUER := Vector2(556, 236)
## Die Besen waren mit 66 bis 78 px halb so groß wie Max, obwohl einer ihn wegfegen soll (R6-GR-04)
const BESEN_GROESSE := 1.4


func _besen_ort(n: int, t: float) -> Vector2:
	match n:
		0:  # gerade Route: hin und her
			var k := absf(fposmod(t * 0.18, 2.0) - 1.0)
			return Vector2(150, 342).lerp(Vector2(228, 286), k)
		1:  # Zickzack
			var punkte := [
				Vector2(286, 352),
				Vector2(356, 326),
				Vector2(288, 298),
				Vector2(356, 270),
				Vector2(300, 252)
			]
			var weg := fposmod(t * 0.25, 2.0 * (punkte.size() - 1))
			var i := int(weg)
			if i >= punkte.size() - 1:
				i = 2 * (punkte.size() - 1) - i - 1
				return punkte[i + 1].lerp(punkte[i], weg - floor(weg))
			return punkte[i].lerp(punkte[i + 1], weg - i)
		_:  # Schleife
			var w := t * 0.55
			return Vector2(478 + cos(w) * 80.0, 278 + sin(w) * 26.0)


func _besen_daten_lesen() -> void:
	if not FileAccess.file_exists(BESEN_DATEN):
		return
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string(BESEN_DATEN))
	if typeof(d) != TYPE_DICTIONARY:
		return
	_besen_zelle = Vector2(float(d.bild[0]), float(d.bild[1]))
	_besen_spalten = int(d.get("spalten", 0))
	# Patrouille fegt (Bewegung „fegen“), ein Besen auf Pixels Haarspur jagt („haarspur“); ältere
	# Pakete ohne diese Bewegungen nehmen walk (gesten-regie.md, Welt 1)
	_besen_gehen = _bildfolge(d, "fegen" if d.animationen.has("fegen") else "walk")
	_besen_spur = _bildfolge(d, "haarspur")
	if _besen_spur.is_empty():
		_besen_spur = _besen_gehen


## Sheet-Bildnummern einer Bewegung in der Reihenfolge ihrer „folge“, dazu die Zeit je Bild.
func _bildfolge(d: Dictionary, name: String) -> Array:
	var a: Dictionary = d.animationen.get(name, {})
	if a.is_empty():
		return []
	_besen_takt[name] = float(a.ms) / 1000.0
	return Array(a.get("folge", range(int(a.bilder)))).map(func(i): return int(a.von) + int(i))


func _patrouille_anpassen() -> void:
	if Engine.is_editor_hint() or not has_node("Props"):
		return
	var an := not Zustand.geloest("R11b") and ResourceLoader.exists(BESEN_BILD)
	for n in 3:
		var name := "Patrouille_%d" % n
		var sp := get_node("Props").get_node_or_null(name) as Sprite2D
		if not an:
			if sp:
				sp.queue_free()
			continue
		if sp:
			continue
		_besen_daten_lesen()
		sp = Sprite2D.new()
		sp.name = name
		sp.texture = load(BESEN_BILD)
		sp.hframes = (
			_besen_spalten if _besen_spalten > 0 else int(sp.texture.get_width() / _besen_zelle.x)
		)
		sp.vframes = maxi(1, int(sp.texture.get_height() / _besen_zelle.y))
		sp.centered = false
		sp.offset = Vector2(-_besen_zelle.x / 2.0, -_besen_zelle.y)
		sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		get_node("Props").add_child(sp)
		_schatten_unter(sp, 42.0, 0.0)  # Breite des Besens selbst, nicht der Zelle


func _process(delta: float) -> void:
	super(delta)
	if Engine.is_editor_hint() or not has_node("Props"):
		return
	if not Spiel.testmodus:  # Bildvergleich und Tests: Besen stehen fest
		_besen_zeit += delta
	for n in 3:
		var sp := get_node("Props").get_node_or_null("Patrouille_%d" % n) as Sprite2D
		if not sp:
			continue
		var t := _besen_zeit + n * 3.1
		var ort := _besen_ort(n, t)
		var vorher := _besen_ort(n, t - 0.05)
		if _abbiegen.has(n):
			# R5-W1-27: der Besen folgt der Haarspur zur Kammertür (2 s) und fegt hinein
			var k := _besen_zeit - float(_abbiegen[n])
			var f := clampf(k / 2.0, 0.0, 1.0)
			vorher = ort.lerp(KAMMERTUER, clampf(f - 0.03, 0.0, 1.0))
			ort = ort.lerp(KAMMERTUER, f)
			sp.modulate.a = 1.0 - clampf((k - 2.0) / 0.4, 0.0, 1.0)  # in der Tür ausblenden
			sp.visible = k < 2.4
		elif Zustand.ist("W1_KREUZUNG_%d" % (n + 1)):
			sp.visible = false  # ist schon in der Kammer
			continue
		sp.position = ort
		var s := (0.55 + 0.3 * clampf((ort.y - 222.0) / 137.0, 0.0, 1.0)) * BESEN_GROESSE
		sp.scale = Vector2(s, s)
		if absf(ort.x - vorher.x) > 0.01:
			sp.flip_h = ort.x < vorher.x
		var folge: Array = _besen_spur if _abbiegen.has(n) else _besen_gehen
		var takt: float = _besen_takt.get("haarspur" if _abbiegen.has(n) else "fegen", 1.0 / 6.0)
		if not folge.is_empty():
			sp.frame = folge[int(_besen_zeit / takt + n) % folge.size()]


## Ankunft durch die Rune-Tür (TURM 0010–0040)
func _nach_uebergang() -> void:
	if not _erster_besuch:
		return
	_erster_besuch = false
	var schritte := [Spiel.z("MAX", "W1_TURM_MAX_0010"), Spiel.z("PIX", "W1_TURM_PIX_0020")]
	if has_character("Zeldina"):
		schritte.append(Spiel.z("ZEL", "W1_TURM_ZEL_0030"))
	if Zustand.geloest("R10b") and has_character("Grimmzahn"):
		schritte.append(Spiel.z("GRI", "W1_TURM_GRI_0040"))
	await Spiel.szene(schritte)


func spuren() -> int:
	return [1, 2, 3].filter(func(n): return Zustand.ist("W1_KREUZUNG_%d" % n)).size()


## Pixel schüttelt sich an einer Kreuzung (Rätsel 11b): jede Kreuzung einmal.
func kreuzung_pixel(n: int) -> void:
	if Zustand.ist("W1_KREUZUNG_%d" % n) or Zustand.geloest("R11b"):
		await Spiel.ersatz("PIX")
		return
	var zeile: String = SPUR_ZEILEN[spuren()]
	Zustand.setze("W1_KREUZUNG_%d" % n)
	if not Spiel.testmodus:
		_abbiegen[n - 1] = _besen_zeit  # der Besen dieser Route folgt sichtbar der Spur zur Kammertür
	await Spiel.sagen("PIX", zeile)


## Max auf einer Kreuzung: keine Haare (0140, Hinweis 0150).
func kreuzung_max() -> void:
	await Spiel.sagen("MAX", "W1_TURM_MAX_0140")
	await Spiel.sagen("PIX", "W1_TURM_PIX_0150")


## Ein Besen erwischt Max und fegt ihn zur Treppe (0160, dann 0170 bzw. 0180).
func gefegt() -> void:
	var n := Zustand.ansehen_zaehlen("Turmkeller/gefegt")
	await _besen_fegt_max()
	await Spiel.sagen("NAR", "W1_TURM_NAR_0160")
	await Spiel.sagen("PIX", "W1_TURM_PIX_0170" if n == 1 else "W1_TURM_PIX_0180")
	if has_marker("VonBergwerk"):
		Spiel.hinstellen(C.Max, get_marker_position("VonBergwerk"))


## Bewegung „max_wegfegen“ (W1-B29): Max ist mit dem Besen im Bild gemalt. Für die Dauer der Bewegung
## stehen Max und der nächste Patrouillen-Besen nicht da, das Bild liegt mit der Bildmitte auf Max'
## Fußpunkt (dort steht Max auch im Sheet). Danach steht Max wie bisher an der Treppe.
func _besen_fegt_max() -> void:
	if CQFigur.gesten_aus() or not FileAccess.file_exists(BESEN_DATEN):
		return
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string(BESEN_DATEN))
	if typeof(d) != TYPE_DICTIONARY or not d.animationen.has("max_wegfegen"):
		return
	var folge := _bildfolge(d, "max_wegfegen")
	var takt: float = _besen_takt.get("max_wegfegen", 0.1)
	var sp := Sprite2D.new()
	sp.texture = load(BESEN_BILD)
	var spalten := int(d.get("spalten", 0))
	sp.hframes = spalten if spalten > 0 else int(sp.texture.get_width() / float(d.bild[0]))
	sp.vframes = maxi(1, int(sp.texture.get_height() / float(d.bild[1])))
	sp.centered = false
	sp.offset = Vector2(-float(d.bild[0]) / 2.0, -float(d.bild[1]))
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.position = C.Max.position
	sp.scale = C.Max.scale
	sp.flip_h = C.Max.get_node("Sprite2D").flip_h
	sp.z_index = C.Max.z_index
	sp.y_sort_enabled = false
	get_node("Props").add_child(sp)
	var naechster: Sprite2D = null
	for i in 3:
		var b := get_node("Props").get_node_or_null("Patrouille_%d" % i) as Sprite2D
		if (
			b
			and (
				naechster == null
				or (
					b.position.distance_to(C.Max.position)
					< naechster.position.distance_to(C.Max.position)
				)
			)
		):
			naechster = b
	if naechster:
		naechster.visible = false
	C.Max.visible = false
	for f in folge:
		sp.frame = f
		await get_tree().create_timer(takt).timeout
	sp.queue_free()
	C.Max.visible = true
	if naechster:
		naechster.visible = true
