class_name CQW4Szenen
extends Node2D
## Zwei Bildszenen in Welt 4, die vorher nur der Erzähler sagte (Review R6, W4-215, 24.12.2026):
## der Sturz vom Laufsteg in den Käsebottich (FABR_NAR_0270) und der Albtraum auf Opas Sofa
## (STUD_NAR_0100 bis STUD_PIX_0120). Bilder: tools/nacharbeit/albtraum_sturz.py.
##
## Beide laufen neben den Sätzen her und legen nichts im Spielstand ab. Beim Überspringen und im
## Testmodus bleiben sie aus; aufräumen stellt Max und Pixel in jedem Fall wieder hin.

const AMBIENTE := "res://grafik/ambiente/"

# Sturz: der Bottich steht wie im Hintergrund, der Laufsteg liegt bei y = 114
const BOTTICH_ORT := Vector2(208, 30)
const BOTTICH_MITTE := 270.0
const STEG_Y := 114.0
const MAX_ORT := Vector2(237, -11)
const MAX_TIEFE := 143.0  # so weit ist Max im letzten Flugbild gefallen, danach taucht er ein
const PIXEL_START := Vector2(345, STEG_Y)
const PIXEL_AUFRECHT := 21.0  # diese beiden Bilder liegen in der Zelle höher
const OFFEN_BILD := "res://grafik/hintergruende/w4_bg_fondue_fabrik_offen_v01.png"
const KAESE_BILD := "res://grafik/gegenstaende/fondue_kaese_wunderkaese.png"
const ERZAEHL_UNTEN := 300  # der Sturz spielt oben im Bild, wo sonst die Erzählzeile steht
## Vorderer Rand des offenen Bottichs: Was darunter liegt, steckt noch im Käse
const RAND_Y := 184.0
const RAND_BREIT := 38.0
## Knie hoch über den Rand (Pose zu Einzelbild drei)
const HERAUS_POSE := "res://grafik/figuren/max_posen/fabrik_4.png"
## So groß ist eine Figur am Bottich, gemessen am Platz vorn
const FERN := 0.72
## Hierhin springen Max und Pixel danach aus dem Bottich
const DANACH_MAX := Vector2(196, 318)
const DANACH_PIXEL := Vector2(118, 330)

# Albtraum: Lage der Ausschnitte im Wohnzimmerbild (640 × 360)
const ALB_MAX := Vector2(156, 160)
const ALB_TV := Vector2(454, 152)
const ALB_BILDER := 22
const ALB_TAKT := 0.24  # 1.1.2027: vorher 0,34, das Zuwachsen zog sich
const ALB_MAX_PLATZ := Vector2(206, 316)  # für die Sprechblase über dem Sitzenden
const ALB_PIXEL_PLATZ := Vector2(297, 318)  # der Stoff im Maul reicht bis ins Polster
const ALB_PIXEL_VON := Vector2(700, 334)  # rechts außerhalb des Bilds, von dort kommt er gelaufen
const ALB_PIXEL_WARTET := 1.6  # so lange hört man Max zuerst allein zu
const ALB_NACHT := Color(0.74, 0.63, 0.78)  # Pixel im Licht des Albtraums

var _fertig := false
var _eile := false
var _pixel_da := false
var _vorher := {}
var _max_bild: Sprite2D
var _tv: Sprite2D
var _hinten: Sprite2D
var _vorn: Sprite2D
var _spritzer: Sprite2D
var _leuchten: Sprite2D


static func _neu() -> CQW4Szenen:
	if CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return null
	var n := CQW4Szenen.new()
	n.z_index = 100
	n.position = (
		(R.current.get_viewport().get_canvas_transform().affine_inverse() * Vector2.ZERO).round()
	)
	R.current.add_child(n)
	return n


func _sprite(bild: String, bilder := 1, ort := Vector2.ZERO, eltern: Node = self) -> Sprite2D:
	var sp := Sprite2D.new()
	sp.texture = load(bild)
	sp.hframes = bilder
	sp.centered = false
	sp.position = ort
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	eltern.add_child(sp)
	return sp


## Wartet in Spielzeit; false, sobald die Szene übersprungen oder weggeräumt ist.
func _warte(sek: float) -> bool:
	var rest := sek
	while rest > 0.0:
		if CQFigur.gesten_aus() or not is_inside_tree():
			return false
		await get_tree().process_frame
		rest -= get_process_delta_time()
	return not CQFigur.gesten_aus() and is_inside_tree()


## Ruft bild(k) mit k von 0 bis 1; false wie bei _warte.
func _verlauf(sek: float, bild: Callable) -> bool:
	var t := 0.0
	while t < sek:
		bild.call(t / sek)
		if not await _warte(0.001):
			return false
		t += get_process_delta_time()
	bild.call(1.0)
	return true


func _merken(figur, name_neu: String, ort: Vector2) -> void:
	if not (figur is PopochiuCharacter) or not figur.is_inside_tree():
		return
	_vorher[name_neu] = [figur, figur.position, figur.z_index, figur.modulate]
	Spiel.hinstellen(figur, ort)


func _sichtbar(figur, an: bool) -> void:
	if figur is PopochiuCharacter and is_instance_valid(figur):
		figur.visible = an


#region Sturz in den Bottich ########################################################################
## Startet den Sturz und kehrt gleich zurück; der Erzähler spricht dazu.
static func sturz_an() -> CQW4Szenen:
	var n := _neu()
	if n:
		Spiel.erzaehl_y = ERZAEHL_UNTEN
		n._sturz()
	return n


## Wartet das Ende des Sturzes ab. Max und Pixel stehen danach vor dem Bottich, der offen bleibt, bis
## der Raum sein Bild wechselt (R10c).
static func sturz_aus(n: CQW4Szenen) -> void:
	while is_instance_valid(n) and not n._fertig and not CQFigur.gesten_aus():
		await n.get_tree().process_frame
	Spiel.erzaehl_y = Spiel.ERZAEHL_OBEN
	var pixel = C.get_character("Pixel")
	if is_instance_valid(C.Max):
		Spiel.hinstellen(C.Max, DANACH_MAX)
	if pixel is PopochiuCharacter and pixel.is_inside_tree():
		Spiel.hinstellen(pixel, DANACH_PIXEL)
	for f in [C.Max, pixel]:
		if f is CQFigur and is_instance_valid(f):
			f.schauen_zu(f.position.x + 50.0)
	if is_instance_valid(n) and not CQFigur.gesten_aus():
		await n._heraus(C.Max, DANACH_MAX, 0.62, HERAUS_POSE)
	if is_instance_valid(n) and not CQFigur.gesten_aus():
		await n._heraus(pixel, DANACH_PIXEL, 0.8)
	if is_instance_valid(n):
		n._sichtbar(C.Max, true)
		n._sichtbar(pixel, true)
		n._nur_kulisse()


## Eine Figur taucht aus dem Käse auf und springt über den Rand nach vorn an ihren Platz. hoch: Anteil der Höhe,
## der zuerst über den Rand kommt; pose: eigenes Bild für den Sprung.
func _heraus(figur, ziel: Vector2, hoch: float, pose := "") -> void:
	var vorlage: Sprite2D = null
	if figur is CQFigur and figur.is_inside_tree():
		vorlage = figur.get_node_or_null("Sprite2D") as Sprite2D
	if vorlage == null:
		return
	# Sichtbar ist nur, was über dem vorderen Rand liegt
	var maske := Polygon2D.new()
	var rand := PackedVector2Array([Vector2(640, 0), Vector2(0, 0), Vector2(0, RAND_Y - 6.0)])
	for i in 9:
		var w := PI * i / 8.0
		rand.append(Vector2(BOTTICH_MITTE - cos(w) * RAND_BREIT, RAND_Y - 6.0 + sin(w) * 8.0))
	rand.append(Vector2(640, RAND_Y - 6.0))
	maske.polygon = rand
	maske.clip_children = CanvasItem.CLIP_CHILDREN_ONLY
	add_child(maske)
	var bild := vorlage.duplicate() as Sprite2D
	var gross: float = absf(figur.scale.x)
	bild.frame = figur.sheet_bild("idle", 0)
	bild.flip_h = true  # der Platz liegt links vom Bottich
	bild.scale = Vector2.ONE * gross * FERN
	maske.add_child(bild)
	var hoehe := (200.0 if pose != "" else 108.0) * gross * FERN
	var tief := RAND_Y + hoehe
	var oben := RAND_Y + hoehe * (1.0 - hoch)
	if not await _verlauf(
		0.45,
		func(k: float): bild.position = Vector2(BOTTICH_MITTE, lerpf(tief, oben, ease(k, 0.5)))
	):
		return
	if not await _warte(0.3):
		return
	bild.reparent(self)
	maske.queue_free()
	if pose != "":
		var tex := load(pose) as Texture2D
		bild.texture = tex
		bild.hframes = 1
		bild.vframes = 1
		bild.frame = 0
	elif figur.hat_animation("springen"):
		bild.frame = figur.sheet_bild("springen", 9)
	if not await _verlauf(
		0.55,
		func(k: float):
			bild.scale = Vector2.ONE * gross * lerpf(FERN, 1.0, k)
			bild.position.x = lerpf(BOTTICH_MITTE, ziel.x, k)
			bild.position.y = CQFigur.bogen_y(oben, ziel.y, 172.0, k)
	):
		return
	bild.queue_free()
	figur.z_index = z_index + 1
	_sichtbar(figur, true)
	await figur.strecken(Vector2(1.1, 0.88), 0.18)
	figur.z_index = 0


## Nach dem Sturz bleibt nur der offene Bottich mit dem Suchscheinwerfer, hinter allen Figuren.
func _nur_kulisse() -> void:
	for k in get_children():
		k.queue_free()
	_sprite(OFFEN_BILD)
	z_index = -1


var _leuchten_dran := false


func _leuchten_ruf(blase: String) -> void:
	if blase == "W4_FABR_NAR_0270_2":
		_leuchten_dran = true


func _sturz() -> void:
	Spiel.zeile_gesagt.connect(_leuchten_ruf)
	var pixel = C.get_character("Pixel")
	var mat: Material = null
	if C.Max is CQFigur and C.Max.get_node_or_null("Sprite2D"):
		mat = (C.Max.get_node("Sprite2D") as Sprite2D).material  # Rasterpunkte im Comic-Kanal
	_sichtbar(C.Max, false)
	_sichtbar(pixel, false)
	_hinten = _sprite(AMBIENTE + "w4_bottich.png", 7, BOTTICH_ORT)
	var kaese := _sprite(KAESE_BILD)
	kaese.scale = Vector2(0.6, 0.6)
	kaese.visible = false
	var kater := _sprite(AMBIENTE + "w4_sturz_pixel.png", 6)
	kater.flip_h = true
	kater.position = PIXEL_START - Vector2(48, 64)
	_max_bild = _sprite(AMBIENTE + "w4_sturz_max.png", 17, MAX_ORT)
	_max_bild.material = mat
	kater.material = mat
	_vorn = _sprite(AMBIENTE + "w4_bottich.png", 7, BOTTICH_ORT)
	_vorn.frame = 6
	_vorn.visible = false  # erst wenn der Deckel offen ist
	_spritzer = _sprite(AMBIENTE + "w4_bottich.png", 7, BOTTICH_ORT)
	_spritzer.visible = false
	await _sturz_ablauf(kaese, kater)
	_fertig = true


func _sturz_ablauf(kaese: Sprite2D, kater: Sprite2D) -> void:
	if not await _warte(0.55):
		return
	for b in [1, 2, 3, 2, 3]:  # rutscht, fängt sich fast
		_max_bild.frame = b
		if not await _warte(0.12):
			return
	kater.frame = 1
	kater.position.y += PIXEL_AUFRECHT  # stellt sich auf die Hinterpfoten
	# Der Käse fliegt zuerst und schlägt den Deckel auf
	kaese.visible = true
	_kaese_faellt(kaese)
	for b in [4, 5, 6, 5, 6]:  # rudert mit den Armen
		_max_bild.frame = b
		if not await _warte(0.12):
			return
	kater.frame = 2
	# Max kippt nach hinten vom Steg, kopfüber in den Bottich; der Mann am Hebel fährt zusammen
	var bob = C.get_character("Fabrikarbeiter")
	if bob is CQFigur and bob.is_inside_tree() and bob.hat_animation("erschrocken"):
		bob.geste("erschrocken", false)
	if not await _verlauf(
		0.75,
		func(k: float):
			_max_bild.frame = 7 + mini(int(k * 9.0), 8)
			_max_bild.position.y = MAX_ORT.y + MAX_TIEFE * k * k
	):
		return
	_max_bild.frame = 16
	if not await _verlauf(
		0.12, func(k: float): _max_bild.position.y = MAX_ORT.y + MAX_TIEFE + 48.0 * k
	):
		return
	_max_bild.visible = false
	CQEffekte.wackeln(2.0, 0.35)
	if not await _platsch([2, 3, 3, 4]):
		return
	# Pixel springt hinterher
	kater.position.y -= PIXEL_AUFRECHT
	var von := kater.position
	var nach := Vector2(BOTTICH_MITTE - 40, 189)
	if not await _verlauf(
		0.55,
		func(k: float):
			kater.frame = 3 if k < 0.35 else (4 if k < 0.6 else 5)
			kater.position = von.lerp(nach, k)
			kater.position.y = lerpf(von.y, nach.y, k * k) - 60.0 * k * (1.0 - k)
	):
		return
	kater.visible = false
	if not await _platsch([2, 4]):
		return
	# Das Leuchten kommt mit „SPLASH. Grüngelbes Leuchten.“, nicht davor
	while not _leuchten_dran:
		if not await _warte(0.05):
			return
	await _leuchtet()


func _kaese_faellt(kaese: Sprite2D) -> void:
	var von := Vector2(300, 58)
	var nach := Vector2(BOTTICH_MITTE - 12, 159)
	if not await _verlauf(
		0.36,
		func(k: float):
			kaese.position = Vector2(lerpf(von.x, nach.x, k), lerpf(von.y, nach.y, k * k))
	):
		return
	_hinten.frame = 1  # der Deckel springt auf
	if not await _warte(0.09):
		return
	_hinten.frame = 5
	_vorn.visible = true
	await _verlauf(0.12, func(k: float): kaese.position.y = lerpf(nach.y, 195.0, k))
	if is_instance_valid(kaese):
		kaese.visible = false


## Der Spritzer liegt vor allem anderen (ganze Bilder von W4-B32).
func _platsch(bilder: Array) -> bool:
	_spritzer.visible = true
	for b in bilder:
		_spritzer.frame = b
		if not await _warte(0.13):
			return false
	_spritzer.visible = false
	return true


## Grüngelbes Leuchten aus dem Bottich, dazu geht oben der Suchscheinwerfer an.
func _leuchtet() -> void:
	var offen := _sprite(OFFEN_BILD)
	offen.z_index = -1 - z_index  # hinter allen Figuren, der Techniker bleibt davor stehen
	_hinten.visible = false
	_vorn.visible = false
	_leuchten = Sprite2D.new()
	var verlauf := Gradient.new()
	verlauf.set_color(0, Color(0.75, 1.0, 0.25, 0.85))
	verlauf.set_color(1, Color(0.55, 1.0, 0.1, 0.0))
	var tex := GradientTexture2D.new()
	tex.gradient = verlauf
	tex.fill = GradientTexture2D.FILL_RADIAL
	tex.fill_from = Vector2(0.5, 0.5)
	tex.fill_to = Vector2(1.0, 0.5)
	tex.width = 260
	tex.height = 200
	_leuchten.texture = tex
	_leuchten.position = Vector2(BOTTICH_MITTE, 150)
	var mat := CanvasItemMaterial.new()
	mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_leuchten.material = mat
	add_child(_leuchten)
	await _verlauf(2.6, func(k: float): _leuchten.modulate.a = absf(sin(k * PI * 2.0)) * 0.9)


#endregion


#region Albtraum auf Opas Sofa ######################################################################
## Blendet das Wohnzimmer ein; die Polster wachsen, während der Erzähler spricht.
static func albtraum_an() -> CQW4Szenen:
	var n := _neu()
	if n == null:
		return null
	n._sprite(AMBIENTE + "w4_albtraum_raum.png")
	n._max_bild = n._sprite(AMBIENTE + "w4_albtraum_max.png", ALB_BILDER, ALB_MAX)
	n._tv = n._sprite(AMBIENTE + "w4_albtraum_tv.png", ALB_BILDER, ALB_TV)
	await n._verlauf(0.5, func(k: float): n.modulate.a = k)
	if is_instance_valid(n):
		n._merken(C.Max, "max", n.position + ALB_MAX_PLATZ)
		n._wachsen()
	return n


func _wachsen() -> void:
	if not await _warte(0.5):
		return
	for i in ALB_BILDER:
		_max_bild.frame = i
		_tv.frame = maxi(0, i - 1)  # der Max im Fernseher hinkt ein Bild hinterher
		if not await _warte(0.08 if _eile else ALB_TAKT):
			return
	_tv.frame = ALB_BILDER - 1
	_fertig = true


## Zu Max' Satz („Ich kann nicht aufstehen.“): Pixel läuft von rechts ins Bild, statt danach mitten im Zimmer zu
## erscheinen (Sebastian 1.1.2027).
static func albtraum_pixel_kommt(n: CQW4Szenen) -> void:
	if is_instance_valid(n) and not CQFigur.gesten_aus() and await n._warte(ALB_PIXEL_WARTET):
		n._pixel_laeuft()


func _pixel_laeuft() -> void:
	var pixel = C.get_character("Pixel")
	if _vorher.has("pixel") or not (pixel is CQFigur) or not pixel.is_inside_tree():
		return
	_merken(pixel, "pixel", position + ALB_PIXEL_VON)
	pixel.z_index = z_index + 1
	pixel.modulate = ALB_NACHT
	pixel.schauen_zu(pixel.position.x - 50.0)
	await pixel.laufen_zu(position + ALB_PIXEL_PLATZ, 165.0)
	_pixel_da = true


## Vor Pixels Satz: warten, bis er am Sofa ist; er zieht mit der Geste zu STUD_PIX_0120.
static func albtraum_pixel(n: CQW4Szenen) -> void:
	if not is_instance_valid(n) or CQFigur.gesten_aus():
		return
	n._eile = true
	n._pixel_laeuft()
	while (
		is_instance_valid(n)
		and not (n._fertig and (n._pixel_da or not n._vorher.has("pixel")))
		and not CQFigur.gesten_aus()
	):
		await n.get_tree().process_frame


## „Schnitt.“: harter Schnitt zurück ins Studio, alle stehen wieder an ihrem Platz.
static func albtraum_aus(n: CQW4Szenen) -> void:
	if not is_instance_valid(n):
		return
	for e: Array in n._vorher.values():
		if is_instance_valid(e[0]):
			Spiel.hinstellen(e[0], e[1])
			e[0].z_index = e[2]
			e[0].modulate = e[3]
	n._vorher.clear()
	n.queue_free()
#endregion
