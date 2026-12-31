extends RefCounted
## Regeln von Welt 1, die mehrere Räume betreffen (aufgerufen von CQRaum._zustand_anwenden):
## - Begleiter: Schmiede-Ziege (W1_ZIEGE_FOLGT) und XXL-Ziege (W1_XXL_GELIEFERT) folgen Max bis
##   Rätsel 4; danach steht die Schmiede-Ziege in der Schmiede, die XXL-Ziege an der Brücke.
##   Zeldina folgt ab Rätsel 9 (W1_ZELDINA_FOLGT), Grimmzahn auf Goblin-Weg B ab Rätsel 10b
##   (W1_GRIMMZAHN_FOLGT) bis Rätsel 12.
## - Smaugis Abstellkammern: nach Rätsel 11b stehen dort die drei Abnehmer Humbert, Grimmzahn
##   und Zeldina (Ankunftsszene W1_SMAU 0040–0070).
## - Pixel im Ziegenfell (W1_PIXEL_IM_FELL) bekommt eine Fellfarbe statt eigener Grafik.

const ZIEGE := "SchmiedeZiege"
const XXL := "XxlZiege"
const ZELDINA := "Zeldina"
const GRIMMZAHN := "Grimmzahn"
const HUMBERT := "Humbert"
const ABNEHMER := [HUMBERT, GRIMMZAHN, ZELDINA]
const FELL_FARBE := Color(0.85, 0.72, 0.5)


static func ziege_folgt() -> bool:
	return Zustand.ist("W1_ZIEGE_FOLGT") and not Zustand.geloest("R4c")


static func xxl_folgt() -> bool:
	return Zustand.ist("W1_XXL_GELIEFERT") and not Zustand.geloest("R4c")


static func folgt(sn: String) -> bool:
	match sn:
		ZIEGE:
			return ziege_folgt()
		XXL:
			return xxl_folgt()
		ZELDINA:
			return Zustand.ist("W1_ZELDINA_FOLGT")
		GRIMMZAHN:
			return Zustand.ist("W1_GRIMMZAHN_FOLGT") and not Zustand.geloest("R12")
	return false


## Die XXL-Ziege kommt nur mit in Räume mit eigenem Platz (Marker „Xxl“: Dorfplatz, Troll-Brücke). In
## Taverne, Schmiede, Zauberstab-Laden und Hoggelwarz verdeckte sie überall Klickflächen (bis 330 px breit)
## und wartet deshalb draußen; dort hat sie nichts zu tun (Thread „Offene Grafik“, 5.12.).
static func folgt_hier(sn: String, raum: PopochiuRoom) -> bool:
	if sn == XXL and not (raum.has_method("has_marker") and raum.has_marker("Xxl")):
		return false
	return folgt(sn)


## Räume, in denen die Figur steht, wenn sie nicht folgt.
static func heimat(sn: String) -> Array:
	var abnehmer := ["Abstellkammern"] if Zustand.geloest("R11b") else []
	match sn:
		ZIEGE:
			return ["Schmiede"]
		XXL:
			return ["Trollbruecke"] if Zustand.geloest("R4c") else []
		ZELDINA:
			return ["Luftschloss"] if not Zustand.geloest("R9") else abnehmer
		GRIMMZAHN:
			return ["Bergwerk"] + abnehmer
		HUMBERT:
			return ["Taverne"] + abnehmer
	return []


static func figuren_anwenden(raum: PopochiuRoom) -> void:
	# GD-W1-11: Die Pfote zählt ab der ersten Ziege nicht mehr „null“ (auch für alte Spielstände)
	if (
		(Zustand.ist("W1_ZIEGE_FOLGT") or Zustand.ist("W1_XXL_GELIEFERT"))
		and not Zustand.ist("W1_ERSTE_ZIEGE")
	):
		Zustand.setze("W1_ERSTE_ZIEGE")
	var i := 0
	for sn in [ZIEGE, XXL, ZELDINA, GRIMMZAHN, HUMBERT]:
		var f := folgt_hier(sn, raum)
		var da: bool = f or raum.script_name in heimat(sn)
		if sn == HUMBERT and raum.script_name == "Taverne":
			continue  # in der Taverne entscheidet der Raum (Keller, R1b)
		var pos := _platz(raum, i, sn)
		if da and not raum.has_character(sn):
			Spiel.figur_hier(sn, true, pos)
		elif (
			da
			and (f or (sn in ABNEHMER and raum.has_marker("Abnehmer")))
			and not (f and raum.get("wird_geladen") == true)
		):
			Spiel.hinstellen(C.get_character(sn), pos)
		elif not da:
			Spiel.figur_hier(sn, false)
		# Jede anwesende Figur bekommt einen eigenen Platz (Review 17.11., W1-10: Zeldina und die
		# XXL-Ziege standen beide auf Platz 0 an der Brücke)
		if da:
			i += 1
	# R5-W1-12 (Sebastian, 03.12.2026): Nach R9 hält Toadi auf dem Dorfplatz die Stellung, im
	# Klassenzimmer steht er dann nicht mehr (keine vierte Figur hinter Max)
	if (
		Zustand.geloest("R9")
		and raum.script_name == "Klassenzimmer"
		and raum.has_character("Toadi")
	):
		Spiel.figur_hier("Toadi", false)
	if is_instance_valid(C.Pixel):
		# Pixel im Ziegenfell: eigenes Bild, wenn es eins gibt (grafik/figuren/pixel_ziege.png), sonst Fellfarbe
		var fell := Zustand.ist("W1_PIXEL_IM_FELL")
		var soll := "pixel_ziege" if fell else ""
		if (
			C.Pixel.has_method("grafik_laden")
			and C.Pixel.grafik_variante != soll
			and (soll.is_empty() or ResourceLoader.exists("res://grafik/figuren/pixel_ziege.png"))
		):
			C.Pixel.grafik_laden(soll)
		var eigenes_bild: bool = C.Pixel.grafik_variante == "pixel_ziege"
		# Prüffund 1410 (Sebastian 12.12.): im Fell wirkte Pixel auf dem Dorfplatz zu schnell
		C.Pixel.set_meta("tempo_variante", 0.55 if eigenes_bild else 1.0)
		C.Pixel.modulate = FELL_FARBE if fell and not eigenes_bild else Color.WHITE


## R5-W1-30: Die Abnehmer stehen nicht in einer Reihe vor Smaugi, sondern verteilt: Humbert
## vorn links (nicht am Eingang, dort steht Max), Grimmzahn und Zeldina rechts gestaffelt. Smaugi,
## Schwert und Goldhaufen bleiben frei.
const ABNEHMER_PLAETZE := [Vector2(245, 342), Vector2(520, 300), Vector2(600, 338)]


## R5-AN-77 (c), R5-AN-75 (d): Begleiter gehen nach einer Szene zu ihrem Platz bei Max, statt beim
## nächsten _zustand_anwenden() dorthin zu springen. Wartet höchstens 5 Sekunden.
static func begleiter_hinlaufen(raum: PopochiuRoom) -> void:
	if Spiel.testmodus or PopochiuUtils.e.cutscene_skipped:
		return
	var i := 0
	var laufen: Array = []
	for sn in [ZIEGE, XXL, ZELDINA, GRIMMZAHN, HUMBERT]:
		if sn == HUMBERT and raum.script_name == "Taverne":
			continue
		var f := folgt_hier(sn, raum)
		var da: bool = f or raum.script_name in heimat(sn)
		if f and raum.has_character(sn):
			var c := C.get_character(sn) as CQFigur
			var ziel := _platz(raum, i, sn)
			if is_instance_valid(c) and c.position.distance_to(ziel) > 4.0:
				# Kurze Beine (Grimmzahn, kleine Ziege) höchstens gut im Takt, nicht im Zeitraffer
				var natuerlich := c.gang_tempo_natuerlich()
				c.laufen_zu(ziel, 90.0 if natuerlich <= 0.0 else minf(90.0, natuerlich * 1.2))
				laufen.append(c)
		if da:
			i += 1
	var zeit := 0.0
	while zeit < 5.0 and laufen.any(func(c): return is_instance_valid(c) and c.is_moving):
		await raum.get_tree().process_frame
		zeit += raum.get_process_delta_time()


static func _platz(raum: PopochiuRoom, i: int, sn := "") -> Vector2:
	if sn in ABNEHMER and raum.has_method("has_marker") and raum.has_marker("Abnehmer"):
		return ABNEHMER_PLAETZE[ABNEHMER.find(sn)]
	# Die XXL-Ziege ist zu groß für den Wartplatz am Schild: eigener Platz, wo der Raum einen hat (GD-W1-10)
	if sn == XXL and raum.has_method("has_marker") and raum.has_marker("Xxl"):
		return raum.get_marker_position("Xxl")
	if raum.has_method("has_marker") and raum.has_marker("Ziegen"):
		return raum.get_marker_position("Ziegen") + Vector2(48 * i, 0)
	var basis: Vector2 = C.Max.position if is_instance_valid(C.Max) else Vector2(320, 320)
	var richtung := -1.0 if basis.x > raum.width / 2.0 else 1.0
	return basis + Vector2(richtung * (88 + 44 * i), 8)


## Werte für Spiel.regel_wert. „hinweis_vorher“: Die Pfote gibt für das Passwort (R11a) erst die
## Lösungsstufen, wenn alle vier Teile im Notizbuch stehen; vorher sagt Pixel, welcher Teil fehlt
## und wo er steckt (Review Fund 14).
func wert(art: String, obj: Variant, _item: Variant) -> Variant:
	# Pixel steht als kleine Ziege auf der Brücke und bleibt dort, bis Waldemar badet (vorher lief er Max gleich
	# wieder nach und stand neben der Brücke, 31.12.2026)
	if art == "partner_bleibt" and is_instance_valid(R.current):
		return (
			true
			if (
				R.current.script_name == "Trollbruecke"
				and int(Zustand.wert("W1_R4A_REIHE", 0)) > 0
				and not Zustand.geloest("R4c")
			)
			else null
		)
	if art == "hinweis_vorher" and obj == "R11a":
		return passwort_fehlt()
	if art == "hinweis_wegweiser":
		return _hinweis_wegweiser()
	if art == "notizbuch_zusatz":
		return passwort_teile()
	if art == "bedingung_text":
		return _bedingung_text(str(obj))
	return null


## Bedingungen in Worten aus dem Skript (Ansehen-Zeilen, AP-19); null, wenn unbekannt.
func _bedingung_text(text: String) -> Variant:
	match text:
		"solange Berta draufsitzt":
			return not Zustand.ist("W1_BERTA_WEG")
		"Berta auf dem Dachbalken":
			return Zustand.ist("W1_BERTA_WEG")
		"mit Zeldina":
			return Zustand.ist("W1_ZELDINA_FOLGT")
		"ohne Zeldina":
			return not Zustand.ist("W1_ZELDINA_FOLGT")
	return null


## [gelöst, Raum noch nie betreten, Zeile]; „start“ gilt immer (R5-W1-02, Sebastian 03.12.2026)
const WEGWEISER := [
	["start", "taverne", "W1_HINT_PIX_0020"],
	["R4", "zauberwald", "W1_HINT_PIX_0030"],
	["R8", "luftschloss", "W1_HINT_PIX_0040"],
	["R9", "bergwerk", "W1_HINT_PIX_0050"],
	["R10", "turmkeller", "W1_HINT_PIX_0060"]
]


## „Nichts offen“, weil der nächste Schritt in einem noch nie betretenen Raum liegt: ein Satz, der den
## Ort nennt. Sonst null (dann W1_HINT_PIX_0010).
static func _hinweis_wegweiser() -> Variant:
	for w in WEGWEISER:
		if (w[0] == "start" or Zustand.geloest(w[0])) and not Zustand.war_in(w[1]):
			return w[2]
	return null


## Notizbuch, Seite 2: gefundene Passwort-Teile unter eigener Überschrift (GD-W1-06, Sebastian
## 03.12.2026). Gleiche Bedingungen wie passwort_fehlt; zusammengesetzt wird nichts.
static func passwort_teile() -> Array:
	var teile := []
	if Zustand.ist("W1_PASSWORT_MO"):
		teile.append("·UI_NB_PW_MO")
	if "zeugnis" in Zustand.nahansichten:
		teile.append("·UI_NB_PW_KNUDDEL")
	if Zustand.geloest("R10"):
		teile.append("·UI_NB_PW_PUDDI")
	if "luftschloss_kritzelei" in Zustand.nahansichten:
		teile.append("·UI_NB_PW_BAERCHEN")
	return ["UI_NB_PASSWORT"] + teile if not teile.is_empty() else []


## Zeile zum ersten fehlenden Passwort-Teil (Reihenfolge des Passworts), "" wenn alle da sind.
static func passwort_fehlt() -> String:
	if not Zustand.ist("W1_PASSWORT_MO"):
		return "W1_SMAU_PIX_0721"
	if not "zeugnis" in Zustand.nahansichten:
		return "W1_SMAU_PIX_0722"
	if not Zustand.geloest("R10"):
		return "W1_SMAU_PIX_0723"
	if not "luftschloss_kritzelei" in Zustand.nahansichten:
		return "W1_SMAU_PIX_0724"
	return ""


## Treppe im Turmkeller, solange sie gesperrt ist: Ohne Zeldina (Weg A vor Rätsel 9) kommt die
## Besen-Zeile 0115 statt 0110, die Zeldina nennt (Prüffund 787). Sonst wie im Bauplan.
func ereignis(art: String, obj: Variant, _item: Variant) -> bool:
	if (
		art in ["ausgang", "ansehen"]
		and obj is Object
		and obj.has_method("objekt_id")
		and obj.objekt_id() == "treppe_nach_oben"
		and obj.has_method("offen")
		and not obj.offen()
		and not Zustand.ist("W1_ZELDINA_FOLGT")
	):
		await Spiel.hingehen(obj)
		await Spiel.sagen("MAX", "W1_TURM_MAX_0115")
		return true
	return false
