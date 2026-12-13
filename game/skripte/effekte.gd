class_name CQEffekte
extends RefCounted
## Effekte, die die Barrierefreiheits-Optionen beachten (05-spielsysteme.md, Optionen). Wer im
## Spiel wackeln, flackern oder mit Farben codieren will, geht über diese Funktionen, damit die
## Schalter überall gleich wirken:
## - wackeln(): Bildschirmwackeln, entfällt bei „Bildschirmwackeln aus“
## - zeilen_wackeln(): Wackeln, das an einer Skriptzeile hängt (Tabelle WACKELN; Spiel.sagen)
## - wackeln_ebene(): dasselbe für eine Überlagerung (Minispiele liegen über der Kamera)
## - flackern_erlaubt(): false bei „Flackern reduzieren“; dann die weiche Variante zeigen
##   (Lampe dimmt langsam statt zu flackern, Umschalt-Störung als kurze Blende)
## - weich_blinken(): Helligkeit für eine flackernde Lichtquelle, mit der Option als sanftes Pulsieren
## - farbsymbol(): Kennbuchstabe einer Farbe für die Farbenblind-Hilfe (Welt 3, Rätsel 7: Buchsen
##   Rot, Grün, Gelb), leer, solange die Hilfe aus ist
## - mit_sprecher(): setzt mit der Farbenblind-Hilfe den Namen der Figur vor ihre Sprechblase.
##   Wer spricht, zeigt sonst nur die Farbe der Schrift.
## - lied_text(): Liedzeilen kursiv mit einer Note davor (Untertitel, die immer erscheinen)
## - schriften_einrichten(): hängt die Zeichen an, die den beiden Schriften fehlen, und gibt dem
##   Thema eine kursive Schrift

## Wie im Kabelrätsel von Welt 3 (raetsel/welt-3.md, R7); Blau hat dort keine Buchse.
## Kennbuchstabe je Farbe (UI_FARBZEICHEN_*, DE „Gr“/„Ge“, EN „G“/„Y“). Bewusst keine Formen: Die
## Kabel tragen Kreis, Dreieck und Quadrat, gleiche Zeichen an den Buchsen nähmen Rätsel 7 den
## Farbcode der Wand ab (Prüffund 391).
const SYMBOLE := {
	rot = "UI_FARBZEICHEN_ROT",
	gruen = "UI_FARBZEICHEN_GRUEN",
	gelb = "UI_FARBZEICHEN_GELB",
	blau = "UI_FARBZEICHEN_BLAU"
}

## Wackeln, das an einer Skriptzeile hängt: Zeilen-ID → [Stärke, Dauer in Sekunden]. Es beginnt
## mit der Zeile. tools/audio_liste.py prüft die IDs gegen das Skript.
const WACKELN := {
	"W4_KAPI_NAR_0050": [2.0, 0.4],  # der Amboss trifft Pixel
	"W4_WERB_NAR_0230": [2.0, 0.4],  # der Amboss schlägt neben Werbepause ein
	"W4_FABR_NAR_0190": [1.5, 0.3],  # Max kracht auf den Deckel
	"W4_ARCH_MAX_0060": [1.0, 0.6],  # die Wände der Müllpresse rücken vor
	"FI_DACH_NAR_0190": [1.0, 0.8],  # die Maschine brummt an
	"FI_RAET_NAR_0290": [1.5, 0.8],  # die Maschine wird viel lauter
	"FI_RAET_NAR_0350": [1.5, 0.4],  # die Ofentür fliegt auf
}

## Einmal-Effekte, die an einer Skriptzeile hängen (Spiel.sagen): Zeilen-ID → [Streifen unter
## grafik/ambiente, Bilder, Ort, Bilder je Sekunde]. Ort ist die Mitte im Raum (Vector2) oder
## [Kürzel, dx, dy] vom Fußpunkt dieser Figur aus. Bögen: tools/ambiente.yaml (W4-B…).
const BILDER := {
	"W3_KAM3_MUT_0130": ["w3_lautsprecher_schmollt", 4, Vector2(344, 166), 2.0],  # W3-B36 Lautsprecher schmollt
	"W3_KERN_NAR_0210": ["w3_dampfseufzer", 4, ["MUT", 48, -137], 4.0],  # W3-B47 Dampfseufzer beim Herunterfahren
	"W1_BRUE_WAL_0960": ["w1_fussbad", 4, ["WAL", -26, -40], 2.5],  # W1-B91 Blasen im Fußbad
	"W4_SIT_MAX_0030": ["w4_lachkonserve_wackelt", 6, Vector2(60, 274), 8.0],  # W4-B19: Lachkonserve über dem Prop
	"W4_SIT_NAR_0580": ["w4_keksdose", 4, ["VAT", 24, -43], 6.0],  # W4-B20: die Keksdose zerspringt
	"W4_KELL_NAR_0270": ["w4_ketten", 6, Vector2(62, 115), 7.0],  # W4-B28: die Ketten fallen
	"W4_KAPI_NAR_0050": ["w4_amboss", 7, ["PIX", 0, -75], 10.0],  # W4-B29: Amboss auf Pixel
	"W4_WERB_NAR_0230": ["w4_amboss", 7, ["WER", 34, -75], 10.0],  # W4-B29: neben Werbepause
	"W4_KAPI_MAX_0060": ["w4_sternchen", 16, ["PIX", -4, -78], 6.0],  # W4-B15: Sternchen nach dem Amboss
	"W4_KAPI_PIX_0070": ["w4_sternchen", 16, ["PIX", -4, -78], 6.0],  # W4-B15: wackelt, Sternchen
	"W4_WERB_NAR_0200": ["w4_stinkwolke", 6, ["WER", 0, -60], 6.0],  # W4-B35: grüne Schwaden
	"W4_FABR_NAR_0270": ["w4_deckel", 6, Vector2(261, 148), 7.0],  # W4-B32: SPLASH im Bottich
	"W4_FABR_MAX_0280": ["w4_kaese_platsch", 6, Vector2(268, 125), 10.0],  # W4-B33: Käse-Platsch, Max steigt heraus
	"W4_STUD_NAR_0280": ["w4_stumm", 4, Vector2(320, 80), 5.0],  # W4-B44: Stille
	"W4_STUD_NAR_0330": ["w4_quote", 6, Vector2(532, 238), 2.5],  # W4-B39: die Quote fällt
	"W4_STUD_NAR_0360": ["w4_wrrumm", 4, Vector2(320, 140), 6.0],  # W4-B48: WRRUMM
}

## Schriften des Spiels und die Zeichen, die ihnen fehlen (tools/symbolschrift.py baut die Datei)
const SCHRIFTEN := ["res://schriften/nunito-extrabold.ttf", "res://schriften/pixelify-sans.ttf"]
const SYMBOLSCHRIFT := "res://schriften/symbole.ttf"
const SYMBOL_ZEICHEN := "✓✗♪●▲■◆↔"
const NOTE := "♪"
const THEMA := "res://game/gui/resources/gui_theme.tres"

## Zeilen, bei denen es gewackelt hat (für Tests), neueste zuletzt
static var gewackelt: Array[String] = []
## Die Schriften mit angehängter Symbolschrift. Die Liste hält sie im Speicher: Eine Schrift, die
## gerade niemand braucht (Pixelify Sans, solange kein Titel sie setzt), würde sonst entladen und
## käme beim nächsten Laden ohne die Symbole zurück.
static var _schriften: Array[Font] = []


## Liefert false, wenn die Option das Wackeln abgeschaltet hat oder es keine Kamera gibt.
static func wackeln(staerke := 1.0, dauer := 0.5) -> bool:
	if Einstellungen.wert("wackeln_aus") or not is_instance_valid(E) or not E.camera:
		return false
	E.camera.shake_bg(staerke, dauer)
	return true


## Einmal-Effekt zu einer Skriptzeile (Tabelle BILDER; Spiel.sagen ruft das zu Beginn jeder Zeile).
static func zeilen_bild(zeile: String) -> void:
	if not BILDER.has(zeile):
		return
	var e: Array = BILDER[zeile]
	var ort = e[2]
	if ort is Array:
		var c = Spiel.figur(ort[0])
		if not is_instance_valid(c) or not c.is_inside_tree():
			return
		ort = c.position + Vector2(ort[1], ort[2])
	Spiel.effekt_einmal(e[0], e[1], ort, e[3])


## Wackeln zu einer Skriptzeile (Spiel.sagen ruft das zu Beginn jeder Zeile).
static func zeilen_wackeln(zeile: String) -> bool:
	if not WACKELN.has(zeile):
		return false
	var w: Array = WACKELN[zeile]
	if not wackeln(w[0], w[1]):
		return false
	gewackelt.append(zeile)
	return true


## Eine Überlagerung (CanvasLayer) wackeln lassen: Die Kamera des Raums erreicht sie nicht.
## Liefert false, wenn die Option das Wackeln abgeschaltet hat.
static func wackeln_ebene(ebene: CanvasLayer, staerke := 3.0, dauer := 0.4) -> bool:
	if (
		Einstellungen.wert("wackeln_aus")
		or not is_instance_valid(ebene)
		or not ebene.is_inside_tree()
	):
		return false
	var t := ebene.create_tween()
	var schritte := maxi(2, int(dauer / 0.04))
	for i in schritte:
		var rest := 1.0 - float(i) / schritte
		t.tween_property(
			ebene,
			"offset",
			Vector2(randf_range(-1.0, 1.0), randf_range(-1.0, 1.0)) * staerke * rest,
			0.04
		)
	t.tween_property(ebene, "offset", Vector2.ZERO, 0.04)
	return true


static func flackern_erlaubt() -> bool:
	return not Einstellungen.wert("flackern_reduzieren")


## Helligkeit 0 bis 1 zur Zeit t (Sekunden): hartes Flackern oder, mit „Flackern reduzieren“,
## ein langsames Pulsieren unter einmal je Sekunde (weit unter den kritischen 3 Hz).
static func weich_blinken(t: float, takt := 8.0) -> float:
	if flackern_erlaubt():
		return 1.0 if fmod(t * takt, 1.0) < 0.5 else 0.3
	return 0.65 + 0.35 * cos(t * TAU * 0.6)


static func farbsymbol(farbe: String) -> String:
	if not Einstellungen.wert("farbenblind") or not SYMBOLE.has(farbe):
		return ""
	return TranslationServer.translate(SYMBOLE[farbe])


## Auswahl mit dem Zeichen der Farbe davor („[R] Buchse Rot“), solange die Farbenblind-Hilfe
## an ist: dann der fertige Text, sonst der Schlüssel unverändert (Spiel.auswahl übersetzt ihn).
static func mit_farbsymbol(farbe: String, schluessel: String) -> String:
	var z := farbsymbol(farbe)
	if z.is_empty():
		return schluessel
	return "%s %s" % [z, TranslationServer.translate(schluessel)]


## Sprechblase mit dem Namen der Figur davor („Opa: …“), solange die Farbenblind-Hilfe oder der
## eigene Schalter „Sprechername“ an ist (Prüffund 1418).
static func mit_sprecher(name: String, text: String) -> String:
	if (
		name.is_empty()
		or not (Einstellungen.wert("farbenblind") or Einstellungen.wert("sprechername"))
	):
		return text
	return "%s: %s" % [name, text]


## Eine Liedzeile als Untertitel: kursiv mit einer Note davor (04-audio.md, gesungene Stücke).
static func lied_text(text: String) -> String:
	return "[i]%s %s[/i]" % [NOTE, text]


## Hängt die Symbolschrift als Ersatz an beide Schriften: Haken, Kreuz, Note, die Formen der
## Farbenblind-Hilfe und der Tauschpfeil fehlen in Nunito und Pixelify Sans. Am Rechner springt
## dafür eine Schrift des Systems ein, im Browser-Build gibt es keine.
static func symbolschrift_anhaengen() -> void:
	if not ResourceLoader.exists(SYMBOLSCHRIFT):
		return
	var symbole: Font = load(SYMBOLSCHRIFT)
	for pfad in SCHRIFTEN:
		if not ResourceLoader.exists(pfad):
			continue
		var schrift: Font = load(pfad)
		if not symbole in schrift.fallbacks:
			var ersatz: Array[Font] = schrift.fallbacks.duplicate()
			ersatz.append(symbole)
			schrift.fallbacks = ersatz
		if not schrift in _schriften:
			_schriften.append(schrift)


## Beim Start (Einstellungen._ready): Symbolschrift anhängen und dem Thema eine kursive Schrift
## für Liedzeilen geben.
static func schriften_einrichten() -> void:
	symbolschrift_anhaengen()
	if ResourceLoader.exists(THEMA) and ResourceLoader.exists(SCHRIFTEN[0]):
		var thema: Theme = load(THEMA)
		thema.set_font("italics_font", "RichTextLabel", kursiv(load(SCHRIFTEN[0])))


## Kursive Fassung einer Schrift (schräg gestellt): Nunito hat keinen eigenen kursiven Schnitt.
static func kursiv(schrift: Font) -> FontVariation:
	var k := FontVariation.new()
	k.base_font = schrift
	k.variation_transform = Transform2D(Vector2(1.0, 0.2), Vector2(0.0, 1.0), Vector2.ZERO)
	return k


## Rauchwolke an einer Stelle im Raum (Verwandlung, Fluch), Review Fund 18: fünf weiche Kreise,
## die aufquellen und verblassen. Wartet, bis die Wolke am dichtesten ist (dann tauscht man das
## Bild darunter), und räumt danach selbst auf.
static func rauchwolke(raum: Node, ort: Vector2, groesse := 34.0) -> void:
	if not is_instance_valid(raum) or PopochiuUtils.e.cutscene_skipped or Spiel.testmodus:
		return
	var wolke := Node2D.new()
	wolke.position = ort
	wolke.z_index = 50
	raum.add_child(wolke)
	var t := wolke.create_tween().set_parallel()
	for i in 5:
		var kreis := Polygon2D.new()
		var punkte := PackedVector2Array()
		for k in 14:
			var w := TAU * k / 14.0
			punkte.append(Vector2(cos(w), sin(w) * 0.85) * groesse * 0.5)
		kreis.polygon = punkte
		kreis.color = Color("c0cbdc") if i % 2 == 0 else Color("8b9bb4")
		kreis.position = Vector2(
			cos(i * 1.3) * groesse * 0.45, -groesse * 0.4 + sin(i * 1.7) * groesse * 0.35
		)
		kreis.scale = Vector2(0.3, 0.3)
		wolke.add_child(kreis)
		t.tween_property(kreis, "scale", Vector2(1.2, 1.2), 0.35).set_ease(Tween.EASE_OUT)
		t.tween_property(kreis, "position", kreis.position + Vector2(0, -10), 0.9)
	await wolke.get_tree().create_timer(0.35).timeout
	var aus := wolke.create_tween()
	aus.tween_property(wolke, "modulate:a", 0.0, 0.55)
	aus.tween_callback(wolke.queue_free)


## Gemalte Bildfolge einmal abspielen (Effekte aus grafik/ambiente, Streifen von tools/ambiente.py):
## ort ist der Fußpunkt unten in der Mitte. Wartet bis zum letzten Bild, blendet dann aus und räumt
## selbst auf. Im Testmodus und beim Überspringen nichts. Gibt false zurück, wenn das Bild fehlt (dann
## kann der Aufrufer auf den alten Effekt zurückfallen).
static func bildfolge(
	raum: Node,
	pfad: String,
	bilder: int,
	ort: Vector2,
	fps := 10.0,
	z := 50,
	ausblenden := 0.25,
	skala := 1.0
) -> bool:
	if not ResourceLoader.exists(pfad):
		return false
	if not is_instance_valid(raum) or PopochiuUtils.e.cutscene_skipped or Spiel.testmodus:
		return true
	var sp := Sprite2D.new()
	sp.texture = load(pfad)
	sp.hframes = maxi(1, bilder)
	sp.centered = false
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.offset = Vector2(
		-roundf(sp.texture.get_width() / float(bilder) / 2.0), -sp.texture.get_height()
	)
	sp.position = ort.round()
	sp.scale = Vector2(skala, skala)
	sp.z_index = z
	raum.add_child(sp)
	var t := sp.create_tween()
	t.tween_method(
		func(f: float) -> void: sp.frame = mini(int(f), bilder - 1),
		0.0,
		float(bilder),
		bilder / fps
	)
	if ausblenden > 0.0:
		t.tween_property(sp, "modulate:a", 0.0, ausblenden)
	t.tween_callback(sp.queue_free)
	await t.finished
	return true
