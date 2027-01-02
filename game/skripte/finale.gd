extends RefCounted
## Regeln des Finales (raetsel/finale.md, skript/zwischenspiele-und-finale.md, Abschnitte 4 bis 10).
##
## Abschnitt „finale“ umfasst auch die Zwischenspiele; deren Ablauf steht im Raumskript des
## Dachbodens. Diese Regeln greifen nur im Finale (Schalter FINALE, Spiel.finale_beginnen()).
##
## Ablauf: Heimkehr (Szene) → Stufe 1, verriegelt (Schritt 0: Bodenluke) → Hilferuf (vier Kanäle
## am Drehknopf, Zeldina und mit W3_FREUND_0815 Modell 08/15 kommen heraus) → letztes Rätsel
## (A Riegel, B Ofentür, C Zündkapsel, D rote Taste) → Auflösung → Wohnzimmer (Geburtstag) →
## Abspann-Szene, Supermarkt, Abspann → Hauptmenü.
##
## Graubox: Die Zeitsteuerung der Zurufe (alle 15 Sekunden, Oma nach 30 und 60 Sekunden, Mutter
## nach 60 Sekunden) ist durch Klicks ersetzt: Opa ruft bei jedem Klick den nächsten Satz, Oma ruft
## nach dem zweiten und dritten, die Mutter kommt nach dem ersten Gespräch mit Oma oder Opa.

#region Konstanten ################################################################################
## Heimkehr bis Opa die Hand aufhält; dann gibt der Spieler ihm die Fernbedienung selbst
## (Fernbedienung auf Opa, Schalter FI_UEBERGABE_OFFEN), danach läuft HEIMKEHR_NACH.
const OMA_LUKE := Vector2(522, 331)  # oberste Stufe in der offenen Luke (PF-G12)
const OMA_DACHBODEN := Vector2(500, 350)  # vor der Luke, nicht im Loch
## Offene Luke (PF-G12, tools/nacharbeit/luke_offen.py): Lage der linken oberen Ecke im Raum
const LUKE_OFFEN_ECKE := Vector2(404, 196)
const LUKE_KANTE_ECKE := Vector2(490, 329)  # Boden vor der Öffnung bis zum Bildrand, liegt beim Steigen über Oma
const OMA_TREPPE_TIEFE := 150.0  # so weit unter der Kante beginnt Oma auf der Treppe
const ZAPP_VORN := Vector2(247, 292)  # vor dem Zapp-O-Mat, der im Finale links vor der Werkbank steht
const OFENFENSTER := Vector2(368, 234)  # Mitte des runden Fensters in der Ofentür (Hintergrund „Maschine läuft“)
const MUTTER_TUER := Vector2(600, 305)
const MUTTER_PLATZ := Vector2(424, 309)
## Plätze im Wohnzimmer: rund 65 px Abstand, der Tisch mit Kuchen und Fernbedienung bleibt frei, der Roboter am Schrank
## (Review 23.12., R6-FI-12)
const WOHN_PLAETZE := {
	"Modell0815": Vector2(56, 332),
	"Opa": Vector2(124, 324),
	"Zeldina": Vector2(190, 320),
	"Oma": Vector2(256, 318),
	"Mutter": MUTTER_PLATZ,
}
## Wer aus dem Zapp-O-Mat kommt, steht danach links und rechts davon, Bildschirm und Drehknopf bleiben frei; Max
## und Opa machen vor der Kanalwahl Platz (R6-FI-13)
const DACH_PLAETZE := {"Zeldina": Vector2(425, 312), "Modell0815": Vector2(178, 322)}
const MAX_KANALWAHL := Vector2(335, 316)
const OPA_KANALWAHL := Vector2(520, 332)
const MAX_OMA := Vector2(272, 336)  # wenn Oma durch die Luke kommt: alle links davon, die Öffnung ist frei
const OPA_OMA := Vector2(350, 318)
const ZELDINA_GESPRAECH := Vector2(322, 322)  # rechts neben Oma: zwischen den vieren ist kein Platz für Max
const LADENTUER := Vector2(323, 262)  # Schwelle der offenen Tür (w0_bg_supermarkt_v01)
const MAX_FERNSEHER := Vector2(536, 312)  # rechts neben dem Zapp-O-Mat, auf dem Weg zur Tür
const MAX_MUTTER := Vector2(537, 326)  # hinter ihm kommt die Mutter herein
## Pixel liegt auf dem Schrank links (PF-F15, Bewegung auf_schrank: Fußpunkt ist die Schwanzspitze,
## die Schrankkante liegt 23 Pixel darüber) und fällt bei FI_WOHN_NAR_0320 vor das Sofa
const PIXEL_SCHRANK := Vector2(34, 108)
const PIXEL_VOR_SOFA := Vector2(206, 316)
const PIXEL_SOFA := Vector2(150, 246)
const PIXEL_TEPPICH := Vector2(150, 338)
const HEIMKEHR := [
	"FI_DACH_NAR_0010",
	"FI_DACH_PIX_0020",
	"FI_DACH_MAX_0030",
	"FI_DACH_OPA_0040",
	"FI_DACH_MAX_0050",
	"FI_DACH_OPA_0060",
	"FI_DACH_OPA_0070",
	"FI_DACH_NAR_0080",
	"FI_DACH_OPA_0090",
	"FI_DACH_OPA_0100"
]
## Opa drängelt bei jedem anderen Klick, solange er die Hand aufhält (abwechselnd)
const UEBERGABE_DRAENGELN := ["FI_DACH_OPA_0102", "FI_DACH_OPA_0104"]
const HEIMKEHR_NACH := [
	"@fernbedienung",
	"FI_DACH_NAR_0110",
	"FI_DACH_OPA_0120",
	"FI_DACH_MAX_0130",
	"FI_DACH_OPA_0140",
	"FI_DACH_MAX_0150",
	"FI_DACH_PIX_0160",
	"@maschine",
	"FI_DACH_NAR_0190",
	"FI_DACH_OPA_0200",
	"FI_DACH_NAR_0210",
	"FI_DACH_OMA_0220",
	"FI_DACH_OPA_0230",
	"@riegel",
	"FI_DACH_NAR_0240",
	"FI_DACH_OPA_0250",
	"FI_DACH_MAX_0260",
	"FI_DACH_OPA_0270",
	"FI_DACH_MAX_0280"
]

## Opas Zurufe in Stufe 1 (in Schleife), Pixels Reaktion nach den ersten beiden
const OPA_RUFE := [
	["FI_RIEG_OPA_0010", "FI_RIEG_PIX_0040"],
	["FI_RIEG_OPA_0020", "FI_RIEG_PIX_0050"],
	["FI_RIEG_OPA_0030"]
]

## Hilferuf: Kanal → Zeilen; „+“-Zeilen nur mit W3_FREUND_0815, „-“-Zeilen nur ohne
const KANAELE := {
	"3":
	[
		"FI_RUF_MAX_0030",
		"FI_RUF_ZEL_0040",
		"FI_RUF_TOA_0050",
		"@zeldina",
		"FI_RUF_NAR_0060",
		"FI_RUF_ZEL_0070",
		"FI_RUF_MAX_0080",
		"FI_RUF_ZEL_0090",
		"FI_RUF_PIX_0100"
	],
	"7":
	["FI_RUF_MAX_0110", "FI_RUF_ARC_0120", "FI_RUF_RAM_0130", "FI_RUF_HER_0140", "FI_RUF_MAX_0150"],
	"42":
	[
		"FI_RUF_MAX_0160",
		"+FI_RUF_HAU_0170",
		"+@roboter",
		"+FI_RUF_NAR_0180",
		"+FI_RUF_HAU_0190",
		"-FI_RUF_KAL_0200",
		"-FI_RUF_MAX_0210",
		"-FI_RUF_KAL_0220",
		"-FI_RUF_PIX_0230"
	],
	"999":
	[
		"FI_RUF_MAX_0240",
		"FI_RUF_FLI_0250",
		"FI_RUF_GER_0260",
		"FI_RUF_MAX_0270",
		"FI_RUF_NAR_0280",
		"FI_RUF_MAX_0290"
	],
}
const KANAL_TEXTE := {
	"3": "UI_FI_KANAL_3", "7": "UI_FI_KANAL_7", "42": "UI_FI_KANAL_42", "999": "UI_FI_KANAL_999"
}

## Tasten der Zündkapsel am Empfänger (Schritt D)
const TASTEN := [
	"UI_FI_TASTE_LAUTER", "UI_FI_TASTE_PROGRAMM", "UI_FI_TASTE_STUMM", "UI_FI_TASTE_ROT"
]
const TASTE_FEHL := [
	["FI_RAET_NAR_0290", "FI_RAET_OPA_0300"],
	["FI_RAET_NAR_0310", "FI_RAET_PIX_0320"],
	["FI_RAET_NAR_0330", "FI_RAET_PIX_0340"]
]

## Auflösung (skript/zwischenspiele-und-finale.md, Abschnitt 6): Maschine, Geständnis, Grund
const AUFLOESUNG_VOR := [
	"FI_AUFL_NAR_0040",
	"FI_AUFL_MAX_0050",
	"FI_AUFL_PIX_0060",
	"FI_AUFL_MAX_0070",
	"FI_AUFL_PIX_0080",
	"FI_AUFL_MAX_0090",
	"FI_AUFL_OPA_0100"
]
## Die Abfrage der vier Dinge spielt der Spieler selbst: Er wählt Ei, Korn und Zelle in beliebiger
## Reihenfolge, Opa gesteht jedes einzeln. Die Fernbedienung kommt als letzte Frage, damit Opas
## „Meine.“ der Schluss bleibt. Die Auswahl zeigt Max' Zeilen als Optionen.
const AUFLOESUNG_DINGE := [
	["FI_AUFL_MAX_0110", "FI_AUFL_OPA_0120"],
	["FI_AUFL_MAX_0130", "FI_AUFL_OPA_0140"],
	["FI_AUFL_MAX_0150", "FI_AUFL_OPA_0160"]
]
const AUFLOESUNG_FERNBEDIENUNG := ["FI_AUFL_MAX_0170", "FI_AUFL_OPA_0180"]
## Das Geständnis: Anfang, dann zwei Fragen in beliebiger Reihenfolge, zuletzt der Grund (R6-FI-11: vorher lief es
## 222 Sekunden ohne eine Eingabe). Die Texte sind unverändert, nur geteilt.
const GESTAENDNIS := [
	"FI_AUFL_NAR_0190",
	"FI_AUFL_MAX_0200",
	"FI_AUFL_OPA_0210",
]
const GESTAENDNIS_FRAGEN := [
	[
		"FI_AUFL_MAX_0220",
		"FI_AUFL_OPA_0230",
		"FI_AUFL_PIX_0240",
		"FI_AUFL_MAX_0250",
		"FI_AUFL_PIX_0260",
	],
	[
		"FI_AUFL_MAX_0270",
		"FI_AUFL_OPA_0280",
		"FI_AUFL_OPA_0290",
		"FI_AUFL_MAX_0295",  # Prüffund 91
		"FI_AUFL_MAX_0300",
		"FI_AUFL_PIX_0310",
	]
]
const GESTAENDNIS_GRUND := [
	"FI_AUFL_MAX_0320",
	"FI_AUFL_OPA_0330",
	"FI_AUFL_MAX_0340",
	"FI_AUFL_OPA_0350",
	"FI_AUFL_MAX_0360",
	"FI_AUFL_OPA_0370",
	"FI_AUFL_MAX_0372",
	"FI_AUFL_OPA_0374",
	"FI_AUFL_MAX_0376",
	"FI_AUFL_PIX_0380",
	"FI_AUFL_NAR_0385"
]

const FINALE_OBJEKTE := ["maschine", "ofentuer", "druckmesser", "fassungen", "empfaenger"]

## Ansehen im Finale: Objekt → [erste Zeile, zweite Zeile]
const ANSEHEN := {
	"bodenluke": ["FI_RIEG_MAX_0080", "FI_RIEG_MAX_0085"],
	"maschine": ["FI_RIEG_MAX_0110", "FI_RIEG_MAX_0115"],
	"ofentuer": ["FI_RIEG_MAX_0120", "FI_RIEG_PIX_0125"],
	"druckmesser": ["FI_RIEG_MAX_0140", "FI_RIEG_MAX_0145"],
	"fassungen": ["FI_RIEG_MAX_0150", "FI_RIEG_MAX_0155"],
	"empfaenger": ["FI_RIEG_MAX_0160", "FI_RIEG_MAX_0165"],
	"opa": ["FI_RIEG_MAX_0170", "FI_RIEG_MAX_0175"],
	"dachfenster": ["FI_RIEG_MAX_0200", "FI_RIEG_MAX_0205"],
	"zapp_o_mat": ["FI_RIEG_MAX_0220", "FI_RIEG_MAX_0225"],
	"kuchen": ["FI_WOHN_MAX_0070", "FI_WOHN_MAX_0075"],
	"girlande": ["FI_WOHN_MAX_0080", "FI_WOHN_MAX_0085"],
	"geschenke": ["FI_WOHN_MAX_0090", "FI_WOHN_MAX_0095"],
	"familienfoto": ["FI_WOHN_MAX_0100", "FI_WOHN_MAX_0105"],
	"sofa": ["FI_WOHN_MAX_0110", "FI_WOHN_PIX_0115"],
	"fernseher": ["FI_WOHN_MAX_0120", "FI_WOHN_MAX_0125"],
	"leerer_platz_auf_dem_couchtisch": ["FI_WOHN_MAX_0130", "FI_WOHN_MAX_0135"],
	"zeldina": ["FI_WOHN_PIX_0140", "FI_WOHN_PIX_0145"],
	"modell_0815": ["FI_WOHN_MAX_0150", "FI_WOHN_MAX_0155"],
	"modell0815": ["FI_WOHN_MAX_0150", "FI_WOHN_MAX_0155"],
}
## Ansehen-Zeilen, die nur in einem Raum gelten
const ANSEHEN_RAUM := {
	"kuchen": "wohnzimmer",
	"girlande": "wohnzimmer",
	"geschenke": "wohnzimmer",
	"familienfoto": "wohnzimmer",
	"sofa": "wohnzimmer",
	"fernseher": "wohnzimmer",
	"leerer_platz_auf_dem_couchtisch": "wohnzimmer",
	"zeldina": "wohnzimmer",
	"modell_0815": "wohnzimmer",
	"modell0815": "wohnzimmer"
}
#endregion


func _init() -> void:
	# Schritt C: Pixel bringt die Zelle im Maul; beim Wechsel zurück zu Max kommt sie ins Inventar
	if not Spiel.figur_gewechselt.is_connected(_figur_gewechselt):
		Spiel.figur_gewechselt.connect(_figur_gewechselt)


#region Verteiler ##################################################################################
func ereignis(art: String, obj: Variant, item: Variant) -> bool:
	if not Zustand.ist("FINALE"):
		return await _zwischenspiel(art, obj, item)  # sonst Raumskript des Dachbodens
	var oid := _id(obj)
	var iid = _id(item) if item is Object else item
	if Zustand.ist("FI_UEBERGABE_OFFEN"):
		return await _uebergabe(art, oid, iid)
	if Zustand.ist("FI_OMA_KLOPFT") and _raum_id() == "dachboden":
		return await _oma_klopft(art, oid)
	if _kuchen_offen() and art in ["ansehen", "benutzen"]:
		if oid == "kuchen" or (art == "benutzen" and oid in ["oma", "opa"]):
			await _kuchen_szene()
			return true
	if art == "kombinieren":
		for m in ["kombi_%s_%s" % [oid, iid], "kombi_%s_%s" % [iid, oid]]:
			if has_method(m):
				return bool(await call(m))
		return false
	if art == "ansehen" and ANSEHEN.has(oid) and ANSEHEN_RAUM.get(oid, "dachboden") == _raum_id():
		await _ansehen(oid)
		return true
	var name := "%s_%s" % [art, oid]
	if has_method(name):
		return bool(await call(name, obj, iid))
	return false


func wert(art: String, obj: Variant, _item: Variant) -> Variant:
	if art == "zuruf_ok" and (_zs_nr() > 0 or Zustand.ist("FINALE")):
		return not str(obj.get("zeile", "")).begins_with("P0_")  # Prolog-Zurufe passen nicht mehr
	if _zs_nr() > 0 and art == "zurufe_zusatz":
		return [ZS_ZURUF] if _zs_packen_offen() else []
	if art == "wechsel_frei":
		# Zwischenspiele: kein Wechsel. Finale: ab dem Hilferuf bis zur roten Taste, Schritt C
		# braucht Pixel unter dem Ohrensessel (raetsel/finale.md, „Lösbarkeit“).
		return Zustand.ist("FINALE") and Zustand.ist("FI_HILFERUF") and not _g("F1d")
	if not Zustand.ist("FINALE"):
		return null
	match art:
		"hinweis_vorher":
			# Solange Opa die Hand aufhält, zeigt die Pfote auf die Übergabe statt auf die Luke
			if Zustand.ist("FI_UEBERGABE_OFFEN"):
				return "FI_DACH_PIX_0106"
			# Hat Max die Fernbedienung schon, fehlt nur noch Pixels Teil (Review 23.12., R6-FI-19)
			if str(obj) == "F1c" and _hat("goldene_fernbedienung"):
				return "FI_HINT_PIX_0130"
		"hinweis_liegt":
			return _hinweis_liegt(str(obj))
		"notizbuch_ziele":
			return ["UI_ZIEL_FI_FEIER"] if _g("F1d") else []
		"musik":
			# Der Dachboden ist derselbe Raum wie in den Zwischenspielen: Im Finale läuft dort
			# das Maschinen-Stück, sobald die Maschine an ist (FI_DACH_NAR_0190 startet es in
			# der Szene), und ab der Auflösung das Geburtstags-Stück.
			if str(obj) == "dachboden" and Zustand.ist("FI_HEIMKEHR"):
				return "finale_geburtstag" if _g("F1d") else "finale_maschine"
		"zustand":
			match _id(obj):
				"goldene_fernbedienung":
					return str(Zustand.wert("FI_FERNBEDIENUNG", "golden"))
				"energiezelle":
					return "batterie"
				"omas_kekse":
					return "hundekuchen"
		"zustand_anwenden":
			_figuren_anwenden(obj, not obj.wird_geladen)
			return true
	return null


## Geschriebene Hinweise für Teilschritte ohne eigene Pixel-Zeile (R6-FI-19): die Zelle in Pixels Maul, beide
## Teile im Inventar, und nach der roten Taste das Fest statt „Die Luke geht gleich auf“.
func _hinweis_liegt(schritt: String) -> Variant:
	if Zustand.ist("FI_OMA_KLOPFT") and _raum_id() == "dachboden":
		return {text = "UI_FI_HINWEIS_LUKE", objekt = "bodenluke"}
	if _kuchen_offen():
		return {text = "UI_FI_HINWEIS_KUCHEN", objekt = "kuchen"}
	if _g("F1d"):
		return (
			{text = "UI_FI_HINWEIS_FEIER", objekt = "oma"} if _raum_id() == "wohnzimmer" else null
		)
	if schritt != "F1c" or Zustand.ist("FI_UEBERGABE_OFFEN"):
		return null
	if Zustand.ist("FI_ZELLE_IM_MAUL"):
		return {text = "UI_FI_HINWEIS_ZELLE"}
	if _hat("goldene_fernbedienung") and _hat("energiezelle"):
		return {text = "UI_FI_HINWEIS_EINSETZEN"}
	return null


func _id(o: Variant) -> String:
	if o == null:
		return ""
	if o is String:
		return o
	if o is PopochiuInventoryItem:
		if o.script_name == Spiel.PIXEL_FELD:
			return "pixel"
		return str(Bauplan.gegenstand(o.script_name).get("id", o.script_name.to_snake_case()))
	if o is CQRaum:
		return o.raum_id()
	if o is Object and o.has_method("objekt_id"):
		return o.objekt_id()
	if o is Object and "script_name" in o:
		return str(o.script_name).to_snake_case()
	return str(o)


#endregion

#region Zwischenspiele ##############################################################################
## Freie Phase, in allen drei Zwischenspielen gleich (skript/zwischenspiele-und-finale.md,
## Abschnitt 1; Review 21.11., R5-P-21 und R5-P-26, Sebastian 03.12.2026): eigene Zeilen statt der
## Prolog-Zeilen („verdaut auf der Werkbank“) oder der Ersatzzeile.
const ZS_FREI := {
	"ansehen_pixel": "ZS1_DACH_MAX_0470",
	"benutzen_pixel": "ZS1_DACH_MAX_0472",
	"ansehen_opa": "ZS1_DACH_MAX_0474",
	"ansehen_drehknopf": "ZS1_DACH_MAX_0476",
	"benutzen_fundkiste": "ZS1_DACH_MAX_0478",
	"benutzen_lampe": "ZS1_DACH_MAX_0480",
}
## Pixels Zuruf, sobald Opa ans Packen erinnert hat (statt P0_DACH_PIX_1230 „liegen geblieben“)
const ZS_ZURUF := {zeile = "ZS1_DACH_PIX_0485", sprecher = "PIX", blasen = ["ZS1_DACH_PIX_0485"]}


## Laufendes Zwischenspiel (1 bis 3), sonst 0.
func _zs_nr() -> int:
	if _raum_id() != "dachboden" or not R.current.has_method("zwischenspiel"):
		return 0
	return int(R.current.call("zwischenspiel"))


## Ankunft durch, nur das Packen fehlt noch.
func _zs_packen_offen() -> bool:
	var nr := _zs_nr()
	return (
		nr > 0
		and bool(R.current.call("angekommen", nr))
		and not bool(R.current.call("rest_offen", nr))
	)


func _zwischenspiel(art: String, obj: Variant, item: Variant) -> bool:
	if _zs_nr() == 0 or item != null or Spiel.ist_pixel():
		return false
	var zeile: String = ZS_FREI.get("%s_%s" % [art, _id(obj)], "")
	if zeile.is_empty():
		return false
	await _sag(zeile)
	return true


#endregion


#region Hilfen #####################################################################################
func _sag(zeile: String) -> void:
	await Spiel.sagen(zeile.split("_")[2], zeile)


func _szene(zeilen: Array) -> void:
	var schritte := []
	for z in zeilen:
		schritte.append(z if z is Callable else Spiel.z(z.split("_")[2], z))
	await Spiel.szene(schritte)


func _hat(id: String) -> bool:
	return (
		is_instance_valid(C.Max)
		and I.is_item_in_inventory(Bauplan.gegenstand_script_name(id), C.Max)
	)


func _geben(id: String) -> void:
	await Spiel.geben(Bauplan.gegenstand_script_name(id))


func _abgeben(id: String) -> void:
	if _hat(id):
		await Spiel.abgeben(Bauplan.gegenstand_script_name(id))


func _raum_id() -> String:
	return R.current.raum_id() if is_instance_valid(R.current) and R.current is CQRaum else ""


func _zaehle(name: String) -> int:
	var n := int(Zustand.wert(name, 0)) + 1
	Zustand.setze_wert(name, n)
	return n


## Wie oft ein Objekt im Finale angesehen wurde (Wert FI_ANSEHEN: Objekt → Zahl), einschließlich jetzt.
func _angesehen(oid: String) -> int:
	var d: Dictionary = (Zustand.wert("FI_ANSEHEN", {}) as Dictionary).duplicate()
	d[oid] = int(d.get(oid, 0)) + 1
	Zustand.setze_wert("FI_ANSEHEN", d)
	return d[oid]


func _g(id: String) -> bool:
	return Zustand.geloest(id)


func _ansehen(oid: String) -> void:
	var n := _angesehen(oid)
	if oid == "ofentuer" and n == 3:
		await _sag("FI_RIEG_PIX_0130")  # beim dritten Blick schnuppert Pixel: kein Schwefel
		return
	await _sag(ANSEHEN[oid][1 if n > 1 else 0])
	# Prüffund 82: Beim zweiten Ansehen hat Max die Luke verstanden, wie beim Benutzen (F1)
	if oid == "bodenluke" and n > 1 and not Zustand.ist("FI_LUKE_ERKANNT"):
		Zustand.loese("F1")
		await _sag("FI_RIEG_PIX_0100")
		await _hilferuf()
		return
	if oid == "zapp_o_mat" and Zustand.ist("FI_LUKE_ERKANNT") and not Zustand.ist("FI_HILFERUF"):
		await _sag("FI_RIEG_PIX_0230")


func _figuren_anwenden(raum: CQRaum, betreten := false) -> void:
	var rid := raum.raum_id()
	var robo := Zustand.ist("W3_FREUND_0815")
	# Während des Geburtstags sitzen alle unten, der Dachboden ist leer (Review 23.12., R6-FI-15)
	var gefeiert := Zustand.ist("FI_WOHN_ANKUNFT")
	var plan := {
		"Opa": rid == "wohnzimmer" or (rid == "dachboden" and not gefeiert),
		"Zeldina":
		(
			rid == "wohnzimmer"
			or (rid == "dachboden" and Zustand.ist("FI_ZELDINA_DA") and not gefeiert)
		),
		"Modell0815":
		(
			robo
			and (
				rid == "wohnzimmer"
				or (rid == "dachboden" and Zustand.ist("FI_ROBOTER_DA") and not gefeiert)
			)
		),
		"Oma": rid == "wohnzimmer",
		"Mutter": rid == "wohnzimmer" and Zustand.ist("FI_MUTTER_DA"),
	}
	for sn in plan:
		if not is_instance_valid(C.get_character(sn)):
			continue
		var pos := Vector2.INF
		var plaetze := WOHN_PLAETZE if rid == "wohnzimmer" else DACH_PLAETZE
		if plan[sn] and (not raum.has_character(sn) or (betreten and rid == "wohnzimmer")):
			pos = plaetze.get(sn, raum.layout_platz(sn))
		Spiel.figur_hier(sn, plan[sn], pos)
	if rid == "dachboden":
		_dachboden_plaetze(raum)
		if plan["Modell0815"]:
			_roboter_haelt_tuer(false)
	if rid == "wohnzimmer" and plan["Modell0815"]:
		_roboter_spuelt()
	# Zeldina trägt im Finale Kleid und Zauberstab, nicht den Umzugskarton aus Welt 1 (PF-F14, Blatt zeldina_finale)
	var zel = C.get_character("Zeldina")
	if zel is CQFigur and zel.is_inside_tree() and rid == "wohnzimmer":
		zel.walk_to_point = zel.to_local(ZELDINA_GESPRAECH)
	if zel is CQFigur and zel.is_inside_tree() and zel.grafik_variante != "zeldina_finale":
		zel.grafik_laden("zeldina_finale")


## Zeldina steht nach dem Riegel dort und nicht mehr vor der Maschine, Opa nicht in ihr. Solange niemand die Ofentür
## hält, zielt Max von links vorn: Dort sieht man, wie ihn der Teig trifft (30.12.2026).
func _dachboden_plaetze(raum: CQRaum) -> void:
	var zel = C.get_character("Zeldina")
	if zel is CQFigur and zel.is_inside_tree() and not zel.is_moving:
		if _g("F1a") and zel.position.distance_to(DACH_PLAETZE.Zeldina) < 6.0:
			Spiel.hinstellen(zel, ZELDINA_RIEGEL)
		var opa = C.get_character("Opa")
		if (
			opa is CQFigur
			and opa.is_inside_tree()
			and not opa.is_moving
			and not Zustand.ist("FI_OMA_KLOPFT")
			and absf(opa.position.x - zel.position.x) < 50.0
		):
			Spiel.hinstellen(opa, OPA_KANALWAHL)
		# Nach dem Laden steht Max an der Luke, dort verdeckt ihn Opa
		var luke: Vector2 = raum.get_marker_position("Start")
		if opa is CQFigur and opa.is_inside_tree() and C.player.position.distance_to(luke) < 6.0:
			if absf(opa.position.x - luke.x) < 45.0:
				Spiel.hinstellen(C.player, MAX_AM_OFEN)
				C.player.schauen_zu(opa.position.x)
	var ziel := raum.get_node_or_null("Hotspots/Empfaenger") as PopochiuClickable
	if ziel:
		ziel.walk_to_point = ziel.to_local(MAX_AM_OFEN)


#endregion


#region Heimkehr und Stufe 1 #######################################################################
func nach_uebergang_dachboden(_raum, _x) -> bool:
	if Zustand.ist("FI_HEIMKEHR"):
		return await _aufloesung_nachholen()
	Zustand.setze("FI_HEIMKEHR")
	if _hat("omas_kekse"):
		Zustand.setze("FI_R02_GELOEST")  # Kekse für Welt 4 eingepackt: der Bonus-Gag ist schon sicher
	var schritte := []
	for z in HEIMKEHR:
		schritte.append_array(_opa_ei_szene() if z == "FI_DACH_NAR_0080" else [z])
	await _szene(schritte)
	if _hat("goldene_fernbedienung"):
		Zustand.setze("FI_UEBERGABE_OFFEN")  # Opa hält die Hand auf, der Spieler gibt sie ihm
		Spielstand.autospeichern()
	else:
		await _heimkehr_nach()
	return true


func nach_laden_dachboden(_raum, _x) -> bool:
	# Stände von vor R6-FI-21 kennen den Schalter für den Riegel nicht
	if Zustand.ist("FI_HEIMKEHR") and not Zustand.ist("FI_UEBERGABE_OFFEN"):
		_riegel_zu()
	return await _aufloesung_nachholen()


## Stände, die mitten in der Auflösung geschrieben wurden (vor der Sperre in Spielstand.beschaeftigt()):
## Die Maschine läuft, aber Max war noch nicht unten. Dann beginnt die Auflösung von vorn, sonst fehlten
## Opas Geständnis und Omas Auftritt (Review 23.12., R6-FI-04).
func _aufloesung_nachholen() -> bool:
	if not _g("F1d") or Zustand.ist("FI_WOHN_ANKUNFT") or Zustand.ist("FI_OMA_KLOPFT"):
		return false
	await _aufloesung()
	return true


## Solange Opa die Hand aufhält: Nur die Fernbedienung auf Opa geht weiter, jeder andere Klick im
## Raum lässt ihn drängeln. Inventar ansehen und kombinieren bleiben frei.
func _uebergabe(art: String, oid: String, iid: Variant) -> bool:
	if art == "gegenstand" and oid == "opa" and iid == "goldene_fernbedienung":
		await _heimkehr_nach()
		return true
	if art not in ["benutzen", "ansehen", "gegenstand", "pixel", "ausgang"]:
		return false
	var n := _zaehle("FI_UEBERGABE_DRAENGELN")
	await _sag(UEBERGABE_DRAENGELN[(n - 1) % UEBERGABE_DRAENGELN.size()])
	return true


## Rest der Heimkehr ab der Übergabe bis „Endgegner“, dann Stufe 1.
func _heimkehr_nach() -> void:
	Zustand.setze("FI_UEBERGABE_OFFEN", false)
	var schritte := []
	for z in HEIMKEHR_NACH:
		schritte.append(
			(
				{
					"@fernbedienung": _fernbedienung_abgeben,
					"@maschine": _opa_zur_maschine,
					"@riegel": _riegel_zu
				}
				. get(z, z)
			)
		)
	await _szene(schritte)
	await _fernbedienung_abgeben()  # falls übersprungen
	_riegel_zu()
	await _opa_ruft()
	Spielstand.autospeichern()


## Opa zielt auf den Empfänger der Maschine, nicht auf Max (Runde 9, B48)
func _opa_zur_maschine() -> void:
	var opa = C.get_character("Opa")
	if opa is CQFigur and opa.is_inside_tree():
		opa.schauen_zu((FASSUNG_LINKS.x + FASSUNG_RECHTS.x) / 2.0)


## „Ein eiserner Riegel fährt über die Bodenluke“ (FI_DACH_NAR_0240): Bis dahin verdeckt ihn das Deckbild
## finale_luke_frei, die Lampe blinkt erst jetzt (R6-FI-21).
func _riegel_zu() -> void:
	Zustand.setze("FI_RIEGEL")


## Max gibt Opa die Goldene Fernbedienung; Opa schiebt die Zelle hinein (Zündkapsel).
func _fernbedienung_abgeben() -> void:
	await _abgeben("goldene_fernbedienung")
	Zustand.setze_wert("FI_FERNBEDIENUNG", "grau_ohne_zelle")


## „Opa nimmt das Ei aus dem Karton und legt es feierlich in die linke Fassung. Dann den Mehlsack in die
## rechte.“ (FI_DACH_NAR_0080): Er holt das Ei vor dem Satz und trägt es während des Satzes zur Maschine
## (Fund B11, 27.12.2026). Vorher hob er es rechts vor der Maschine vom leeren Boden auf.
const OPA_AM_KARTON := Vector2(168, 308)
const OPA_AN_MASCHINE := Vector2(380, 292)
const OPA_DANEBEN := Vector2(434, 300)
const SACK_AM_BODEN := Vector2(389, 300)  # hier greift er in „mehlsack_heben“ hin
## Vorderwand des Kartons im Raumbild: Sie liegt beim Griff vor Hand und Ei, so kommt das Ei aus dem Karton
const KARTON_VORN := [
	Vector2(56, 303),
	Vector2(66, 300),
	Vector2(80, 303),
	Vector2(112, 306),
	Vector2(126, 298),
	Vector2(143, 291),
	Vector2(157, 299),
	Vector2(145, 311),
	Vector2(145, 360),
	Vector2(56, 360)
]
const FASSUNG_LINKS := Vector2(347, 162)
const FASSUNG_RECHTS := Vector2(386, 163)
var _opa_platz := Vector2.INF
var _fassungen := []
var _opa_sack: Sprite2D
var _opa_karton: Polygon2D
var _sack_fertig := true


func _opa_ei_szene() -> Array:
	return [_opa_holt_ei, "FI_DACH_NAR_0080", _opa_ei_fertig]


func _opa_holt_ei() -> void:
	var opa = C.get_character("Opa")
	if not opa is CQFigur or not opa.is_inside_tree() or not opa.hat_animation("ei_gehen"):
		return
	_opa_platz = opa.position
	if CQFigur.gesten_aus():
		return
	_sack_bereitstellen(opa)
	_karton_davor()
	await opa.laufen_zu(OPA_AM_KARTON, 85.0)
	opa.schauen_zu(OPA_AM_KARTON.x - 100.0)
	await opa.geste("ei_einsetzen", true, CQFigur.GESTE_HALTEN)
	_opa_traegt_ei(opa)  # läuft während des Satzes weiter
	Spiel.zeile_gesagt.connect(_mehlsack_dazu)


## Der Mehlsack steht neben der Maschine bereit; er erscheint, während Opa gerade davor vorbeigeht.
func _sack_bereitstellen(opa: CQFigur) -> void:
	while (
		is_instance_valid(opa) and opa.is_inside_tree() and opa.position.x > SACK_AM_BODEN.x + 6.0
	):
		await Spiel.get_tree().process_frame
		if CQFigur.gesten_aus() or _opa_platz == Vector2.INF:
			return
	if not is_instance_valid(R.current) or not is_instance_valid(opa):
		return
	_opa_sack = Sprite2D.new()
	_opa_sack.texture = load("res://grafik/props/f_mehlsack_boden.png")
	_opa_sack.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_opa_sack.scale = Vector2.ONE * absf(opa.scale.x)
	_opa_sack.offset = Vector2(0, -20)
	_opa_sack.modulate = R.current.FINALE_TOENUNG  # wie Opas Blatt, das den Sack danach zeigt
	_opa_sack.position = SACK_AM_BODEN + Vector2(0, -1)
	(R.current.get_node_or_null("Props") as Node).add_child(_opa_sack)


func _karton_davor() -> void:
	var grund = R.current.get_prop("Background")
	if not is_instance_valid(grund) or grund.texture == null:
		return
	_opa_karton = Polygon2D.new()
	_opa_karton.texture = grund.texture
	_opa_karton.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_opa_karton.modulate = grund.modulate
	var ecken := PackedVector2Array(KARTON_VORN)
	_opa_karton.polygon = Transform2D(0.0, Vector2(0, -OPA_AM_KARTON.y - 4.0)) * ecken
	_opa_karton.uv = ecken
	_opa_karton.position = Vector2(0, OPA_AM_KARTON.y + 4.0)
	(R.current.get_node("Props") as Node).add_child(_opa_karton)


func _opa_traegt_ei(opa: CQFigur) -> void:
	opa.geste_ende()
	await opa.laufen_zu(OPA_AN_MASCHINE, 85.0, "ei_gehen")
	if CQFigur.gesten_aus() or not is_instance_valid(opa) or not opa.is_inside_tree():
		return
	opa.schauen_zu(FASSUNG_LINKS.x - 40.0)
	opa.geste("ei_heben", false)
	# Mit dem ersten leeren Bild (Schritt 7 von 13) liegt das Ei in der Fassung
	await Spiel.get_tree().create_timer(7 * 0.17).timeout
	if is_instance_valid(opa) and opa.is_inside_tree() and _opa_platz != Vector2.INF:
		_in_fassung("res://grafik/props/f_drachenei_klein.png", FASSUNG_LINKS)


func _mehlsack_dazu(blase: String) -> void:
	if blase != "FI_DACH_NAR_0080_2":
		return
	Spiel.zeile_gesagt.disconnect(_mehlsack_dazu)
	# Er tritt zur Seite, damit beide Fassungen zu sehen sind, hebt den Sack vom Boden und schiebt ihn hinein. Vorher
	# erschien nur ein brauner Sack auf der braunen Maschine (Sebastian, 28.12.2026).
	var opa = C.get_character("Opa")
	if opa is CQFigur and opa.is_inside_tree() and not CQFigur.gesten_aus():
		_sack_fertig = false
		opa.geste_ende()
		await opa.laufen_zu(OPA_DANEBEN, 90.0, "walk", true)
		if _opa_platz != Vector2.INF and not CQFigur.gesten_aus():
			opa.schauen_zu(FASSUNG_RECHTS.x - 40.0)
			opa.geste("mehlsack_heben", false)
			_sack_weg()  # ab dem ersten Bild zeigt sein Blatt den Sack
			await Spiel.get_tree().create_timer(opa.bild_zeit("mehlsack_heben", 17)).timeout
	_sack_weg()
	if _opa_platz != Vector2.INF:
		_in_fassung("res://grafik/props/f_mehlsack_klein.png", FASSUNG_RECHTS)
		if not CQFigur.gesten_aus():
			await Spiel.get_tree().create_timer(0.7).timeout
	_sack_fertig = true


func _sack_weg() -> void:
	if is_instance_valid(_opa_sack):
		_opa_sack.queue_free()


func _in_fassung(pfad: String, wo: Vector2) -> void:
	if CQFigur.gesten_aus() or not is_instance_valid(R.current):
		return
	var sp := Sprite2D.new()
	sp.texture = load(pfad)
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.position = wo + Vector2(0, -10)
	R.current.add_child(sp)
	_fassungen.append(sp)
	var t := sp.create_tween()
	t.tween_property(sp, "position", wo, 0.25).set_ease(Tween.EASE_IN)


## „Die Maschine schluckt beides mit einem Klack“: Ei und Sack rutschen in die Fassungen, Opa geht zurück.
func _opa_ei_fertig() -> void:
	if Spiel.zeile_gesagt.is_connected(_mehlsack_dazu):
		Spiel.zeile_gesagt.disconnect(_mehlsack_dazu)
	while not _sack_fertig and not CQFigur.gesten_aus():
		await Spiel.get_tree().process_frame
	_sack_fertig = true
	_sack_weg()
	if is_instance_valid(_opa_karton):
		_opa_karton.queue_free()
	var opa = C.get_character("Opa")
	var platz := _opa_platz
	_opa_platz = Vector2.INF
	for sp in _fassungen:
		if is_instance_valid(sp):
			var t: Tween = sp.create_tween()
			t.tween_property(sp, "scale", Vector2(0.6, 0.0), 0.18)
			t.tween_callback(sp.queue_free)
	_fassungen.clear()
	if platz == Vector2.INF or not opa is CQFigur or not opa.is_inside_tree():
		return
	opa.geste_ende()
	await opa.laufen_zu(platz, 85.0)
	opa.hinstellen(platz)
	opa.schauen_zu(C.Max.position.x)


func _opa_ruft() -> void:
	var n := _zaehle("FI_OPA_RUFE")
	var ruf: Array = (
		OPA_RUFE[(n - 1) % OPA_RUFE.size()]
		if n <= OPA_RUFE.size()
		else [OPA_RUFE[(n - 1) % OPA_RUFE.size()][0]]
	)
	# Ab der zweiten Runde startet „Noch zwölf Minuten“ nicht wieder neu (Prüffund 430)
	if n > OPA_RUFE.size() and ruf[0] == "FI_RIEG_OPA_0020":
		ruf = ["FI_RIEG_OPA_0022"]
	await _szene(ruf)
	if n == 2:
		await _sag("FI_RIEG_OMA_0060")
	elif n == 3:
		await _sag("FI_RIEG_OMA_0070")


func benutzen_opa(_obj, _x) -> bool:
	if _raum_id() == "wohnzimmer":
		return await _opa_wohnzimmer()
	if _raum_id() != "dachboden":
		return false
	if _g("F1d"):
		await Spiel.ersatz()  # sonst öffnet sich sein Gespräch aus dem Prolog (R6-FI-14)
	else:
		await _opa_ruft()
	return true


## Schritt 0: Die Luke ist verriegelt; danach der Hilferuf über den Zapp-O-Mat.
func ausgang_bodenluke(_obj, _x) -> bool:
	if _g("F1d"):
		return false
	await _sag("FI_RIEG_MAX_0090")
	if not Zustand.ist("FI_LUKE_ERKANNT"):
		Zustand.loese("F1")
		await _sag("FI_RIEG_PIX_0100")
		await _hilferuf()
	return true


func benutzen_maschine(_obj, _x) -> bool:
	await _szene(["FI_RIEG_MAX_0180", "FI_RIEG_OPA_0190"])
	return true


func benutzen_dachfenster(_obj, _x) -> bool:
	await _sag("FI_RIEG_MAX_0210")
	return true


## Omas Kekse in der Fundkiste (Bonus-Gag F2)
func _kekse_in_fundkiste() -> bool:
	return Bauplan.gegenstand_script_name("omas_kekse") in Zustand.wert("FUNDKISTE", [])


func ansehen_fundkiste(_obj, _x) -> bool:
	var zweites := _angesehen("fundkiste") > 1
	if _kekse_in_fundkiste():
		await _sag("FI_RIEG_PIX_0255" if zweites else "FI_RIEG_MAX_0250")
	else:
		await _sag("FI_RIEG_MAX_0285" if zweites else "FI_RIEG_MAX_0280")
	return true


func benutzen_fundkiste(_obj, _x) -> bool:
	if not _kekse_in_fundkiste():
		return false
	var kiste: Array = (Zustand.wert("FUNDKISTE", []) as Array).duplicate()
	kiste.erase(Bauplan.gegenstand_script_name("omas_kekse"))
	Zustand.setze_wert("FUNDKISTE", kiste)
	await _sag("FI_RIEG_MAX_0260")
	await _geben("omas_kekse")
	Zustand.loese("F2")
	await _sag("FI_RIEG_PIX_0270")
	return true


#endregion


#region Hilferuf ###################################################################################
## Vier Kanäle am Drehknopf, jeder einmal; die Auswahl bleibt offen, bis alle dran waren.
func _hilferuf() -> void:
	await _aufstellen(C.Max, MAX_KANALWAHL)
	await _aufstellen(C.Opa, OPA_KANALWAHL)
	await _szene(["FI_RUF_PIX_0010", "FI_RUF_MAX_0020"])
	var robo := Zustand.ist("W3_FREUND_0815")
	while true:
		var offen := KANAELE.keys().filter(func(k): return not k in _liste("FI_KANAELE"))
		if offen.is_empty():
			break
		var wahl := await _auswahl_fest(offen.map(func(k): return KANAL_TEXTE[k]))
		var k: String = offen[wahl]
		var schritte := []
		for z in KANAELE[k]:
			var zeile: String = z
			if zeile.begins_with("+") or zeile.begins_with("-"):
				if zeile.begins_with("+") != robo:
					continue
				zeile = zeile.substr(1)
			if zeile == "@zeldina":
				schritte.append(_kommt.bind("FI_ZELDINA_DA"))
			elif zeile == "@roboter":
				schritte.append(_kommt.bind("FI_ROBOTER_DA"))
			else:
				schritte.append(zeile)
		# Bildschirm-Einblendung, solange gerufen wird; wer herauskommt, steht danach im Raum
		var bild := (
			{
				"3": "kanal3_hilferuf",
				"7": "kanal7_hilferuf",
				"999": "kanal999_hilferuf",
				"42": "kanal42_hilferuf_mit" if robo else "kanal42_hilferuf_ohne"
			}[k]
			as String
		)
		Spiel.senderbild([bild + "_1", bild + "_2"])
		for i in schritte.size():
			if schritte[i] is Callable:
				schritte.insert(i, Spiel.senderbild_weg)
				break
		await _szene(schritte)
		Spiel.senderbild_weg()
		var l := _liste("FI_KANAELE")
		l.append(k)
		Zustand.setze_wert("FI_KANAELE", l)
	Zustand.setze("FI_ZELDINA_DA")
	if robo:
		Zustand.setze("FI_ROBOTER_DA")
	if is_instance_valid(R.current):
		_figuren_anwenden(R.current)
	await _sag("FI_RUF_ZEL_0310" if robo else "FI_RUF_ZEL_0300")
	Zustand.setze("FI_HILFERUF")
	Spielstand.autospeichern()


## Auswahl ohne Ausweg: Ein Rechtsklick schließt Popochius Menü und liefert -1; hier öffnet es sich dann
## wieder, statt still die erste Antwort zu nehmen (Review 23.12., R6-FI-17).
func _auswahl_fest(texte: Array) -> int:
	while true:
		var wahl := await Spiel.auswahl(texte)
		if wahl >= 0 and wahl < texte.size():
			return wahl
		if Spiel.testmodus:
			return 0
		await Spiel.get_tree().process_frame
	return 0


## Figur vor einer Szene an ihren festen Platz gehen lassen, damit niemand in ihr auftaucht.
func _aufstellen(c: PopochiuCharacter, platz: Vector2) -> void:
	if not (c is CQFigur and c.is_inside_tree()) or c.position.distance_to(platz) < 6.0:
		return
	if Spiel.testmodus or E.cutscene_skipped:
		Spiel.hinstellen(c, platz)
	else:
		# höchstens so schnell, wie die Beine tragen (Opa rutschte mit 110 px/s)
		var natuerlich: float = c.gang_tempo_natuerlich()
		var tempo := 110.0 if natuerlich <= 0.0 else minf(110.0, natuerlich * CQFigur.BEINE_MAX)
		await c.laufen_zu(platz, tempo)


func _kommt(schalter: String) -> void:
	Zustand.setze(schalter)
	if not is_instance_valid(R.current):
		return
	var sn: String = {"FI_ZELDINA_DA": "Zeldina", "FI_ROBOTER_DA": "Modell0815"}.get(schalter, "")
	var neu: bool = sn != "" and _raum_id() == "dachboden" and not R.current.has_character(sn)
	_figuren_anwenden(R.current)
	if not neu:
		return
	# aus dem Zapp-O-Mat heraus: vor dem Bildschirm auftauchen, dann an den eigenen Platz gehen (rollen)
	var c = C.get_character(sn)
	if not c is CQFigur or not c.is_inside_tree():
		return
	var platz: Vector2 = c.position
	c.visible = false
	Spiel.effekt_einmal("finale_aus_dem_bildschirm", 6, Spiel.zapp_bildschirm(), 9.0)  # PF-B16, Figur ab Bild 3
	if not Spiel.testmodus:
		await Spiel.get_tree().create_timer(0.25).timeout
	Spiel.hinstellen(c, ZAPP_VORN)
	c.visible = true
	await c.laufen_zu(platz, 70.0)


func _liste(name: String) -> Array:
	return (Zustand.wert(name, []) as Array).duplicate()


## Drehknopf im Finale: vor dem Hilferuf erst die Luke, danach nur noch ein Kommentar.
func benutzen_drehknopf(_obj, _x) -> bool:
	if not Zustand.ist("FI_LUKE_ERKANNT"):
		await _sag("FI_RIEG_MAX_0240")
	elif not Zustand.ist("FI_HILFERUF"):
		await _hilferuf()
	else:
		await Spiel.ersatz()
	return true


#endregion

#region Letztes Rätsel #############################################################################
## Plauderfragen an Zeldina auf dem Dachboden: Frage und Gesprächszeilen. Gestellte verschwinden.
const ZELDINA_PLAUDERN := [
	["FI_RUF_MAX_0320", "FI_RUF_ZEL_0330", "FI_RUF_MAX_0380", "FI_RUF_ZEL_0390"],
	["FI_RUF_MAX_0340", "FI_RUF_ZEL_0350", "FI_RUF_MAX_0400", "FI_RUF_ZEL_0410"]
]


## Gespräch mit Zeldina: Auswahl aus den Fragen 0320/0340 und der Luke (Schritt A). Nach einer Plauderfrage
## bleibt das Menü offen (Review 23.12., R6-FI-23).
func benutzen_zeldina(_obj, _x) -> bool:
	if _raum_id() == "wohnzimmer":
		await _ansehen("zeldina")  # sie redet mit Oma; sonst öffnet sich ihr Gespräch aus Welt 1 (R6-FI-14)
		return true
	if _raum_id() != "dachboden":
		return false
	while true:
		var gefragt: Array = Zustand.wert("FI_ZELDINA_GEFRAGT", [])
		var plaudern := ZELDINA_PLAUDERN.filter(func(p): return not p[0] in gefragt)
		var fragen := plaudern.map(func(p): return p[0])
		fragen += [
			"UI_FI_ZELDINA_LUKE" if _g("F1a") else "FI_RAET_MAX_0010",
			"UI_FI_ZELDINA_OFEN",
			"UI_MENUE_ZURUECK"
		]
		var wahl := await Spiel.auswahl(fragen)
		if wahl < 0 or fragen[wahl] == "UI_MENUE_ZURUECK":
			return true
		if wahl >= plaudern.size():
			if wahl == plaudern.size():
				await _zeldina_luke()
			else:
				await _szene(["FI_RAET_ZEL_0400", "FI_RAET_MAX_0390"])
			return true
		Zustand.setze_wert("FI_ZELDINA_GEFRAGT", gefragt + [fragen[wahl]])
		await _szene(plaudern[wahl])
	return true


## Zeldina und die Luke: erst der Riegel (Schritt A), danach ihr Hinweis auf die Ofentür (Schritt B).
func _zeldina_luke() -> void:
	if _g("F1a"):
		# Max zählt auf, wer da ist: mit Modell 08/15 die Zeile 0090, ohne ihn 0095
		var wer_da := "FI_RAET_MAX_0090" if Zustand.ist("W3_FREUND_0815") else "FI_RAET_MAX_0095"
		await _szene([wer_da, "FI_RAET_ZEL_0100"])
		return
	var riegel := [
		"FI_RAET_MAX_0010",
		"FI_RAET_ZEL_0020",
		_zeldina_zum_riegel,
		"FI_RAET_NAR_0030",
		"FI_RAET_ZEL_0040",
		"FI_RAET_MAX_0050",
	]
	# Prüffund 244/406: Opas Suche nach der Fernbedienung (0060–0080) nur, solange Max
	# weder sie noch die Zelle hat
	if not (_g("F1c") or _hat("goldene_fernbedienung") or _hat("energiezelle")):
		riegel += ["FI_RAET_PIX_0060", "FI_RAET_MAX_0070", "FI_RAET_OPA_0080"]
	await _szene(riegel)
	Zustand.loese("F1a")


## Schritt A (PF-B06): Zeldina geht links neben den Lukenriegel und sieht zu ihm hin; die Geste
## „zauberstab_einsetzen“ spielt zur Erzählzeile 0030 (gesten_finale.gd).
const ZELDINA_RIEGEL := Vector2(452, 318)


func _zeldina_zum_riegel() -> void:
	var z = Spiel.figur("ZEL")
	if Spiel.testmodus or E.cutscene_skipped or not (z is CQFigur and z.is_inside_tree()):
		return
	if z.position.distance_to(ZELDINA_RIEGEL) > 6.0:
		await z.laufen_zu(ZELDINA_RIEGEL, 90.0)
	z.schauen_zu(ZELDINA_RIEGEL.x + 100.0)


## Modell 08/15 (nur mit W3_FREUND_0815): hält die Ofentür (Schritt B).
func benutzen_modell_0815(_obj, _x) -> bool:
	if _raum_id() != "dachboden":
		return false
	var fragen := ["FI_RUF_MAX_0360", "FI_RAET_MAX_0110", "UI_FI_ROBOTER_LUKE", "UI_MENUE_ZURUECK"]
	match await Spiel.auswahl(fragen):
		0:
			await _szene(["FI_RUF_MAX_0360", "FI_RUF_HAU_0370"])
		1:
			if _g("F1b"):
				await Spiel.ersatz()
			else:
				await _szene(["FI_RAET_MAX_0110", "FI_RAET_HAU_0120", "FI_RAET_PIX_0130"])
				Zustand.loese("F1b")
				await _roboter_haelt_tuer(true)
		2:
			await _sag("FI_RAET_HAU_0410")
	return true


## PF-B07: Nach Schritt B rollt Modell 08/15 an die Ofentür und hält sie auf, bis die Maschine läuft (F1d).
const ROBOTER_OFENTUER := Vector2(298, 296)  # links vom Ofen, die Hand an der runden Tür


func _roboter_haelt_tuer(laufen: bool) -> void:
	var r = C.get_character("Modell0815")
	if not (r is CQFigur) or not r.is_inside_tree():
		return
	var halten := _g("F1b") and not _g("F1d")
	# 08/15 trägt im Finale das Blatt des Hausmeisters (character_modell_0815.gd) und hat dort die Pose
	var pose := "ofentuer_halten" if r.hat_animation("ofentuer_halten") else "idle"
	r.idle_animation = pose if halten else "idle"
	if not halten:
		r._play_idle()
		return
	if laufen:
		await r.laufen_zu(ROBOTER_OFENTUER, 70.0)
	else:
		r.position = ROBOTER_OFENTUER
		r.update_scale()
	r.schauen_zu(ROBOTER_OFENTUER.x + 100.0)
	var ziel := R.current.get_node_or_null("Hotspots/Empfaenger") as PopochiuClickable
	if ziel:  # am Platz links vor dem Ofen steht jetzt 08/15
		ziel.walk_to_point = ziel.to_local(Vector2(400, 270))
	if laufen and r.hat_animation("ofentuer_start"):
		await r.geste("ofentuer_start")  # Prüfung 24.12.: Mopp anlehnen, Hände heben, statt sofort Hände oben
	r._play_idle()


## PF-P07: Im Wohnzimmer spült Modell 08/15 (FI_WOHN_NAR_0220 „Sie sieht einen Roboter beim Spülen“).
func _roboter_spuelt() -> void:
	var r = C.get_character("Modell0815")
	if not (r is CQFigur) or not r.is_inside_tree() or not r.hat_animation("spuelen"):
		return
	r.idle_animation = "spuelen"
	r._play_idle()


func benutzen_modell0815(obj, x) -> bool:
	return await benutzen_modell_0815(obj, x)


func gegenstand_ofentuer(_obj, iid) -> bool:
	match iid:
		"kochloeffel":
			# Prüffund 243/248: Mit 08/15 als Freund hält er die Tür (F1b); der Löffel bleibt ein
			# Kommentar. Vor dem Hilferuf ist er noch nicht da, danach verweist Pixel auf ihn.
			if Zustand.ist("W3_FREUND_0815"):
				if not Zustand.ist("FI_ROBOTER_DA"):
					await Spiel.ersatz()
				elif not _g("F1b"):
					await _sag("FI_HINT_PIX_0080")
				else:
					await _sag("FI_RAET_MAX_0160")
			elif not _g("F1b"):
				await _szene(["FI_RAET_MAX_0140", "FI_RAET_PIX_0150"])
				Zustand.loese("F1b")
				await _abgeben("kochloeffel")  # er klemmt jetzt in der Ofentür (R6-FI-20)
			else:
				await Spiel.ersatz()
			return true
		"thunfischdose":
			await _sag("FI_RAET_PIX_0430")
			return true
	return false


func gegenstand_bodenluke(_obj, iid) -> bool:
	if iid == "kochloeffel":
		await _sag("FI_RAET_MAX_0420")
		return true
	return false


## Schritt C: unter dem Ohrensessel liegt die Fernbedienung; die Zelle holt nur Pixel.
func ansehen_ohrensessel(_obj, _x) -> bool:
	if not Zustand.ist("FI_HILFERUF") or _g("F1c"):
		return false
	await _sag("FI_RAET_MAX_0175" if _angesehen("ohrensessel") > 1 else "FI_RAET_MAX_0170")
	return true


func benutzen_ohrensessel(_obj, _x) -> bool:
	if not Zustand.ist("FI_HILFERUF") or _g("F1c"):
		return false
	if not _hat("goldene_fernbedienung"):
		await _sag("FI_RAET_MAX_0180")
		await _geben("goldene_fernbedienung")
		# Prüffund 81: gleich weiter zur Zelle, die tiefer unter dem Sessel klemmt
		if not _hat("energiezelle") and not Zustand.ist("FI_ZELLE_IM_MAUL"):
			await _zelle_unter_dem_sessel()
	elif not _hat("energiezelle") and not Zustand.ist("FI_ZELLE_IM_MAUL"):
		await _zelle_unter_dem_sessel()
	else:
		await Spiel.ersatz()
	return true


## Danach macht Max Platz, sonst steht er vor dem Sessel und Pixel kommt nicht daran.
func _zelle_unter_dem_sessel() -> void:
	await _szene(["FI_RAET_MAX_0190", "FI_RAET_PIX_0200"])
	await _aufstellen(C.Max, MAX_KANALWAHL)


func pixel_ohrensessel(_obj, _x) -> bool:
	if (
		not _hat("goldene_fernbedienung")
		or _hat("energiezelle")
		or Zustand.ist("FI_ZELLE_IM_MAUL")
		or _g("F1c")
	):
		return false
	await _sag("FI_RAET_PIX_0210")
	Zustand.setze("FI_ZELLE_IM_MAUL")
	return true


## Pixel auf Max oder Wechsel zurück: die Zelle kommt ins Inventar.
func pixel_max(_obj, _x) -> bool:
	if not Zustand.ist("FI_ZELLE_IM_MAUL"):
		return false
	await _zelle_abgeben()
	return true


func _figur_gewechselt(neu: PopochiuCharacter) -> void:
	if (
		Zustand.ist("FINALE")
		and Zustand.ist("FI_ZELLE_IM_MAUL")
		and is_instance_valid(neu)
		and neu.script_name == "Max"
	):
		_zelle_abgeben.call_deferred()


func _zelle_abgeben() -> void:
	if not Zustand.ist("FI_ZELLE_IM_MAUL"):
		return
	Zustand.setze("FI_ZELLE_IM_MAUL", false)
	await _sag("FI_RAET_MAX_0220")
	await _geben("energiezelle")


func kombi_energiezelle_goldene_fernbedienung() -> bool:
	await _sag("FI_RAET_MAX_0230")
	await _abgeben("energiezelle")
	Zustand.setze_wert("FI_FERNBEDIENUNG", "zuendkapsel")
	Zustand.loese("F1c")
	return true


func ansehen_inventar_goldene_fernbedienung(_obj, _x) -> bool:
	if Zustand.wert("FI_FERNBEDIENUNG", "") != "zuendkapsel":
		await _sag("FI_INV_MAX_0075" if _angesehen("fernbedienung_grau") > 1 else "FI_INV_MAX_0070")
		return true
	await _sag("FI_RAET_MAX_0245" if _angesehen("zuendkapsel") > 1 else "FI_RAET_MAX_0240")
	return true


## Die Energiezelle im Finale: vor der Auflösung ewig, danach eine Batterie.
func ansehen_inventar_energiezelle(_obj, _x) -> bool:
	if Zustand.ist("FI_WOHN_ANKUNFT"):  # nach der Auflösung
		await _sag("FI_INV_MAX_0065" if _angesehen("zelle_batterie") > 1 else "FI_INV_MAX_0060")
	else:
		await _sag("FI_INV_MAX_0055" if _angesehen("zelle_ewig") > 1 else "FI_INV_MAX_0050")
	return true


## Max zielt mit der Zündkapsel (gesten_finale.gd, FI_RAET_NAR_0260), solange der Spieler wählt.
func _zuendkapsel_zielen() -> void:
	if C.Max is CQFigur:
		C.Max.geste_ueber_szene = true


## Er drückt (oder lässt es) und steckt sie wieder ein.
func _zuendkapsel_weg(druecken: bool) -> void:
	var m := C.Max as CQFigur
	if m == null:
		return
	m.geste_ueber_szene = false
	if CQFigur.gesten_aus() or not m.geste_laeuft:
		m.geste_ende()
		return
	if druecken:
		await m.geste("fernbedienung_druecken", true, CQFigur.GESTE_HALTEN, 12, 13)
	m.geste("fernbedienung_druecken", false, "", 14)


## PF-B10: Max drückt, die Ofentür fliegt auf, der Teig fliegt aus dem Ofen und trifft ihn ins Gesicht; die Tür
## fällt erst mit der zweiten Blase zu (FI_RAET_NAR_0350). Vorher platzte der Teig ohne Weg vor seinem Gesicht,
## und die Tür blieb zu (30.12.2026).
const OFEN_MITTE := Vector2(366, 232)
const MAX_AM_OFEN := Vector2(296, 312)  # links vor dem Ofen: frei zu sehen, die Tür schlägt nach rechts auf
var _teig_fliegt := false
var _ofentuer: Sprite2D


func _teig_schwall() -> void:
	_teig_flug()  # läuft neben dem Satz her


func _teig_flug() -> void:
	var m := C.Max as CQFigur
	if m == null or not m.is_inside_tree() or CQFigur.gesten_aus():
		if m:
			m.geste_ueber_szene = false
		return
	_teig_fliegt = true
	m.geste_ueber_szene = false
	m.geste("fernbedienung_druecken", false, CQFigur.GESTE_HALTEN, 12, 13)
	await _warten(0.5)
	_ofentuer = _ofen_bild("finale_ofentuer_offen", OFEN_MITTE)
	await _warten(0.12)
	var teig := _ofen_bild("effekt_teig", OFEN_MITTE)
	if teig and is_instance_valid(m):
		var gesicht := (
			m.position + Vector2(signf(OFEN_MITTE.x - m.position.x) * 12.0, -156) * m.scale.abs()
		)
		teig.hframes = 6
		teig.z_index = 50
		teig.flip_h = gesicht.x < OFEN_MITTE.x
		var t := teig.create_tween()
		t.tween_method(
			func(k: float):
				teig.frame = 0 if k < 0.3 else 1
				teig.scale = Vector2.ONE * lerpf(0.5, 0.8, k)
				teig.position = Vector2(
					lerpf(OFEN_MITTE.x, gesicht.x, k),
					CQFigur.bogen_y(OFEN_MITTE.y, gesicht.y, 14.0, k)
				),
			0.0,
			1.0,
			0.3
		)
		await t.finished
		teig.queue_free()
	if is_instance_valid(m) and not CQFigur.gesten_aus():
		m.geste("teig_gesicht", false, CQFigur.GESTE_HALTEN, 1)
	_teig_fliegt = false


func _ofentuer_zu() -> void:
	while _teig_fliegt and not CQFigur.gesten_aus():
		await E.get_tree().process_frame
	if is_instance_valid(_ofentuer):
		_ofentuer.queue_free()


func _ofen_bild(bild: String, mitte: Vector2) -> Sprite2D:
	var props: Node = R.current.get_node_or_null("Props") if is_instance_valid(R.current) else null
	if props == null:
		return null
	var sp := Sprite2D.new()
	sp.texture = load("res://grafik/ambiente/%s.png" % bild)
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.position = mitte
	props.add_child(sp)
	var grund := props.get_node_or_null("Background")
	props.move_child(sp, grund.get_index() + 1 if grund else 0)
	return sp


func _warten(sekunden: float) -> void:
	await E.get_tree().create_timer(sekunden).timeout


## Schritt D: Zündkapsel auf den Empfänger, die rote Taste heißt Stopp.
func gegenstand_empfaenger(_obj, iid) -> bool:
	if _g("F1d"):  # der Kuchen ist fertig, die rote Taste hat ausgedient (R6-FI-15)
		await Spiel.ersatz()
		return true
	match iid:
		"energiezelle":
			await _sag("FI_RAET_OPA_0440")
			return true
		"goldene_fernbedienung":
			if Zustand.wert("FI_FERNBEDIENUNG", "") != "zuendkapsel":
				await _sag("FI_RAET_MAX_0450")
				return true
			await _szene(["FI_RAET_OPA_0250", _zuendkapsel_zielen, "FI_RAET_NAR_0260"])
			var wahl := await Spiel.auswahl(TASTEN)
			if wahl < 0:  # Rechtsklick: keine Taste gedrückt, nie die rote (R6-FI-17)
				_zuendkapsel_weg(false)
				return true
			if wahl < TASTE_FEHL.size():
				await _zuendkapsel_weg(true)
				if wahl == 1:  # Programm: im Ofenfenster erscheint kurz ein Nachrichtensprecher aus Teig (PF-B17)
					Spiel.effekt_einmal("finale_ofenfenster", 3, OFENFENSTER, 2.5)
				await _szene(TASTE_FEHL[wahl])
				return true
			await _sag("FI_RAET_OPA_0270")
			if not _g("F1b"):
				await _szene(
					[
						_teig_schwall,
						Spiel.z_erste("NAR", "FI_RAET_NAR_0350"),
						_ofentuer_zu,
						Spiel.z_rest("NAR", "FI_RAET_NAR_0350"),
						"FI_RAET_MAX_0360",
						"FI_RAET_PIX_0370",
						"FI_RAET_OPA_0380"
					]
				)
				return true
			await _zuendkapsel_weg(true)
			await _sag("FI_RAET_MAX_0280")
			Zustand.loese("F1d")
			_roboter_haelt_tuer(false)
			await _aufloesung()
			return true
	return false


func gegenstand_opa(_obj, iid) -> bool:
	if iid == "goldene_fernbedienung" and Zustand.wert("FI_FERNBEDIENUNG", "") == "zuendkapsel":
		await _szene(["FI_RAET_MAX_0460", "FI_RAET_OPA_0470"])
		return true
	return false


#endregion


#region Auflösung, Wohnzimmer, Abspann #############################################################
func _aufloesung() -> void:
	await _abgeben("goldene_fernbedienung")  # liegt danach wieder auf dem Couchtisch (R6-FI-20)
	var robo := Zustand.ist("W3_FREUND_0815")
	var vor := ["FI_AUFL_NAR_0010", "FI_AUFL_HAU_0020" if robo else "FI_AUFL_NAR_0030"]
	vor.append_array(AUFLOESUNG_VOR)
	await _szene(vor)
	var offen: Array = AUFLOESUNG_DINGE.duplicate()
	while not offen.is_empty():
		var w := await _auswahl_fest(offen.map(func(d): return d[0]))
		await _szene(offen.pop_at(w))
	await _auswahl_fest([AUFLOESUNG_FERNBEDIENUNG[0]])
	await _szene(AUFLOESUNG_FERNBEDIENUNG)
	await _szene(GESTAENDNIS)
	var fragen: Array = GESTAENDNIS_FRAGEN.duplicate()
	while not fragen.is_empty():
		var f := await _auswahl_fest(fragen.map(func(d): return d[0]))
		await _szene(fragen.pop_at(f))
	await _auswahl_fest([GESTAENDNIS_GRUND[0]])
	var grund: Array = GESTAENDNIS_GRUND.duplicate()
	grund.insert(grund.size() - 1, _luke_frei)
	await _szene(grund)
	Zustand.setze("FI_OMA_KLOPFT")  # der Spieler macht ihr die Luke auf
	Spielstand.autospeichern()


## Opa steht sonst auf der Bodenluke, und Oma käme mitten in ihm hoch.
func _luke_frei() -> void:
	await _aufstellen(C.Opa, OPA_OMA)
	await _aufstellen(C.Max, MAX_OMA)
	for c in [C.Opa, C.Max]:
		if c is CQFigur and c.is_inside_tree():
			c.schauen_zu(OMA_LUKE.x)


## Oma steht vor der Luke: Nur die Luke geht weiter, jeder andere Klick im Raum lässt sie noch einmal klopfen.
## Inventar ansehen bleibt frei.
func _oma_klopft(art: String, oid: String) -> bool:
	if oid == "bodenluke" and art in ["ausgang", "benutzen", "ansehen"]:
		await _oma_kommt()
		return true
	if art not in ["benutzen", "ansehen", "gegenstand", "pixel", "ausgang"]:
		return false
	await _sag("FI_AUFL_NAR_0387")
	return true


## Zweiter Teil der Auflösung: Oma auf dem Dachboden, dann alle hinunter.
func _oma_kommt() -> void:
	var robo := Zustand.ist("W3_FREUND_0815")
	var kekse := _hat("omas_kekse") or Zustand.ist("FI_KEKSE_DABEI")
	await _luke_frei()
	var z := [
		"FI_AUFL_NAR_0390",
		_oma_durch_luke,
		"FI_AUFL_OMA_0400",
		"FI_AUFL_OPA_0410",
		"FI_AUFL_OMA_0420",
		"FI_AUFL_OMA_0430",
		"FI_AUFL_ZEL_0440",
		"FI_AUFL_OMA_0450"
	]
	if robo:
		z.append_array(["FI_AUFL_OMA_0460", "FI_AUFL_HAU_0470", "FI_AUFL_OMA_0480"])
	z.append_array(["FI_AUFL_OMA_0490", "FI_AUFL_MAX_0500"])
	if kekse:
		z.append_array(
			["FI_AUFL_MAX_0510", "FI_AUFL_NAR_0520", "FI_AUFL_OMA_0530", "FI_AUFL_PIX_0540"]
		)
		Zustand.setze("FI_KEKSE_DABEI")
	# „der mit dem Blech“ nur, wenn Modell 08/15 dabei ist (Codex-Tiefenreview 05.12.)
	z.append_array(["FI_AUFL_OMA_0550" if robo else "FI_AUFL_OMA_0555", "FI_AUFL_PIX_0560"])
	await _szene(z)
	if kekse:
		await _abgeben("omas_kekse")
	Zustand.setze("FI_OMA_KLOPFT", false)
	# Gespeichert wird nach der Ankunftsszene im Wohnzimmer (CQRaum), nicht hier oben (R6-FI-16)
	Spiel.herkunft_raum = "Dachboden"  # rechts am Tisch (VonDachboden), sonst stand Max vor Zeldina
	await R.goto_room(Bauplan.raum_script_name("wohnzimmer"))


func nach_uebergang_wohnzimmer(_raum, _x) -> bool:
	if Zustand.ist("FI_WOHN_ANKUNFT"):
		return false
	await _wohnzimmer_ankunft()
	return true


## Stände vom Betreten des Wohnzimmers vor der Ankunftsszene: Szene nachholen (Review 23.12., R6-FI-18)
func nach_laden_wohnzimmer(_raum, _x) -> bool:
	_mutter_laeuft = false
	if Zustand.ist("FI_WOHN_ANKUNFT") or not _g("F1d"):
		return false
	await _wohnzimmer_ankunft()
	return true


func _wohnzimmer_ankunft() -> void:
	Zustand.setze("FI_WOHN_ANKUNFT")
	await _szene([Spiel.z_erste("NAR", "FI_WOHN_NAR_0010")])


## Der Kuchen steht da und ist noch ganz: Der Spieler gibt den Startschuss (R6-FI-11).
func _kuchen_offen() -> bool:
	return (
		_raum_id() == "wohnzimmer"
		and Zustand.ist("FI_WOHN_ANKUNFT")
		and not Zustand.ist("FI_KUCHEN_AN")
	)


func _kuchen_szene() -> void:
	await _szene(
		[
			_oma_schneidet,
			Spiel.z_rest("NAR", "FI_WOHN_NAR_0010"),
			_kuchen_anschneiden,
			"FI_WOHN_OMA_0020",
			"FI_WOHN_OPA_0030",
			"FI_WOHN_OMA_0040",
			"FI_WOHN_OPA_0050",
			"FI_WOHN_PIX_0060"
		]
	)
	Zustand.setze("FI_KUCHEN_AN")  # falls übersprungen


## Oma dreht sich zum Couchtisch und schneidet zum Satz „Oma schneidet an“ (Fund B9: vorher schnitt sie mit dem
## Rücken zum Kuchen vor Max in die Luft, und schon bei der Ankunft).
const OMA_AM_KUCHEN := -7.0  # kleiner Schritt zurück: Das Messer liegt über dem Kuchen statt dahinter
const MESSER_GENOMMEN := 0.1  # Sekunden nach Beginn von kuchen_schneiden: Es liegt vorher und nachher auf dem Tisch
const DRITTER_SCHNITT := 2.5
const MESSER_ABGELEGT := 3.0


func _oma_schneidet() -> void:
	var oma = C.get_character("Oma")
	if CQFigur.gesten_aus() or not oma is CQFigur or not oma.is_inside_tree():
		return
	await oma.laufen_zu(oma.position + Vector2(OMA_AM_KUCHEN, 0), 60.0, "walk", true)
	oma.schauen_zu(oma.position.x + 100.0)
	oma.geste("kuchen_schneiden", false)
	_kuchen_ist_angeschnitten()
	_messer_liegt_nicht()


## Angeschnitten ist er, wenn sie das Messer nach dem dritten Schnitt hebt, nicht erst nach dem ganzen Satz
func _kuchen_ist_angeschnitten() -> void:
	await Spiel.get_tree().create_timer(DRITTER_SCHNITT).timeout
	Zustand.setze("FI_KUCHEN_AN")


func _messer_liegt_nicht() -> void:
	await Spiel.get_tree().create_timer(MESSER_GENOMMEN).timeout
	Zustand.setze("FI_MESSER_HAND")
	await Spiel.get_tree().create_timer(MESSER_ABGELEGT - MESSER_GENOMMEN).timeout
	Zustand.setze("FI_MESSER_HAND", false)


## Oma schneidet an (FI_WOHN_NAR_0010): Kerzen aus, angeschnittener Kuchen (Effekte im Layout des Wohnzimmers)
func _kuchen_anschneiden() -> void:
	Zustand.setze("FI_KUCHEN_AN")
	var oma = C.get_character("Oma")
	if CQFigur.gesten_aus() or not oma is CQFigur or not oma.is_inside_tree():
		return
	while oma.geste_laeuft and not E.cutscene_skipped:
		await Spiel.get_tree().process_frame
	await oma.laufen_zu(WOHN_PLAETZE.Oma, 90.0, "walk", true)
	oma.schauen_zu(C.Max.position.x)


func benutzen_oma(_obj, _x) -> bool:
	if _raum_id() != "wohnzimmer":
		return false
	await _oma_erste_reihe()
	await _mutter_kommt()
	return true


## Omas Geschichte von der ersten Reihe; spricht Max zuerst mit Opa, kommt sie direkt danach,
## bevor die Mutter hereinkommt (Prüffund 429).
func _oma_erste_reihe() -> void:
	if Zustand.ist("FI_MUTTER_DA") or Zustand.ist("FI_OMA_ERSTE_REIHE"):
		return
	Zustand.setze("FI_OMA_ERSTE_REIHE")
	await _szene(["FI_WOHN_MAX_0180", "FI_WOHN_OMA_0190", "FI_WOHN_PIX_0420", "FI_WOHN_OMA_0430"])


func _opa_wohnzimmer() -> bool:
	await _szene(["FI_WOHN_MAX_0200", "FI_WOHN_OPA_0210"])
	await _oma_erste_reihe()
	await _mutter_kommt()
	return true


func ansehen_inventar_notizbuch(_obj, _x) -> bool:
	if _raum_id() != "wohnzimmer":
		return false
	await _szene(
		[
			"FI_WOHN_MAX_0165" if _angesehen("notizbuch") > 1 else "FI_WOHN_MAX_0160",
			"FI_WOHN_PIX_0170"
		]
	)
	return true


## Die Mutter liest Opas Einkaufsliste vor; Max holt die Milch.
## Gesperrt ist die Folge, solange sie läuft und sobald der Supermarkt erreicht ist. FI_MUTTER_DA allein sperrt
## nicht: Ein Stand, der mitten in Omas Geschichte entstand, hatte sonst keinen Ausweg mehr (Review 23.12.,
## R6-FI-02); Oma oder Opa ansprechen holt die Szene dann nach.
var _mutter_laeuft := false


func _mutter_kommt() -> void:
	if _mutter_laeuft or Zustand.ist("FI_SUPERMARKT"):
		return
	_mutter_laeuft = true
	Zustand.setze("FI_MUTTER_DA")
	var herein := _raum_id() == "wohnzimmer"
	if herein:
		await _aufstellen(C.Max, MAX_MUTTER)
		await _pixel_auf_schrank()
		Spiel.figur_hier("Mutter", true, MUTTER_TUER)  # kommt durch die Tür rechts herein (FI_WOHN_NAR_0220)
	if is_instance_valid(R.current):
		_figuren_anwenden(R.current)
	if herein:
		var m = C.get_character("Mutter")
		if m is CQFigur and m.is_inside_tree():
			_mutter_tritt_ein(m)  # läuft neben „Max' Mutter kommt herein“ her, statt stumm davor (30.12.2026)
	# Ohne Modell 08/15 sieht die Mutter ungespültes Geschirr statt des Roboters (Codex-Tiefenreview 05.12.)
	var z := [
		"FI_WOHN_NAR_0220" if Zustand.ist("W3_FREUND_0815") else "FI_WOHN_NAR_0225",
		"FI_WOHN_MUT_0230",
		"FI_WOHN_MUT_0240",
		_mutter_zum_tisch,
		"FI_WOHN_NAR_0250",
		_mutter_haelt_liste,
		"FI_WOHN_MUT_0260",
		"FI_WOHN_MUT_0270",
		_mutter_legt_liste_weg,
		_opa_geht_zu_max,
		Spiel.z_erste("NAR", "FI_WOHN_NAR_0280"),
		_opa_ist_da,
		Spiel.z_rest("NAR", "FI_WOHN_NAR_0280"),
		_opa_redet_mit_zettel,
		"FI_WOHN_OPA_0290",
		_max_aufrecht,
		"FI_WOHN_NAR_0300",
		"FI_WOHN_MAX_0310",
		_pixel_faellt,
		"FI_WOHN_NAR_0320",
		"FI_WOHN_PIX_0330",
		"FI_WOHN_OPA_0340",
		_opa_steckt_zettel_ein,
		"FI_WOHN_MAX_0350",
		"FI_WOHN_OMA_0360",
		"FI_WOHN_ZEL_0370",
		"FI_WOHN_MAX_0380"
	]
	if Zustand.ist("W3_FREUND_0815"):
		z.append("FI_WOHN_HAU_0390")
	z.append_array(["FI_WOHN_MAX_0400", "FI_WOHN_PIX_0410"])
	await _szene(z)
	_pixel_faellt()  # falls die Szene übersprungen wurde
	_mutter_legt_liste_weg()
	_opa_steckt_zettel_ein()
	var mutter = C.get_character("Mutter")
	if mutter is CQFigur:
		mutter.blick_fest = ""
	await _abspann_szene()
	_mutter_laeuft = false


## Sie redet mit Oma und Opa, nicht mit Max hinter ihr; und Max sieht ihr nach, statt zur Tür (Runde 9)
func _mutter_tritt_ein(m: CQFigur) -> void:
	await m.laufen_zu(MUTTER_PLATZ, 85.0)
	m.blick_fest = "links"
	if not m.geste_laeuft:
		m.schauen_zu(MUTTER_PLATZ.x - 100.0)
	if C.Max is CQFigur:
		C.Max.schauen_zu(MUTTER_PLATZ.x)


## Der Zettel liegt auf dem Couchtisch: Die Mutter geht hin (Runde 9, B54)
const MUTTER_TISCH := Vector2(394, 304)


func _mutter_zum_tisch() -> void:
	var m = C.get_character("Mutter")
	if m is CQFigur and m.is_inside_tree() and _raum_id() == "wohnzimmer":
		await m.laufen_zu(MUTTER_TISCH, 60.0)
		m.schauen_zu(MUTTER_TISCH.x - 100.0)


## Sie behält die Einkaufsliste in der Hand, auch zwischen den Sätzen, und liest mit bewegtem Mund daraus vor. Erst
## nach „Wo ist die Milch?“ legt sie sie zurück (30.12.2026).
func _mutter_haelt_liste() -> void:
	var m = C.get_character("Mutter")
	if m is CQFigur and m.is_inside_tree() and m.hat_animation("liste_reden"):
		m.idle_animation = "liste_halten"
		m.talk_animation = "liste_reden"


func _mutter_legt_liste_weg() -> void:
	var m = C.get_character("Mutter")
	if not m is CQFigur or m.talk_animation != "liste_reden":
		return
	m.talk_animation = "talk"
	m.idle_animation = "idle"
	if m.is_inside_tree():
		m.geste("liste_weglegen", false)


## Opa geht mit dem Passwort zu Max, während Pixel vom Schrank aus peilt; vorher griff er quer vor Zeldina durch
## den halben Raum (30.12.2026). Er geht vor den anderen vorbei und bleibt zwischen Tisch und Fernseher stehen.
const OPA_BEI_MAX := Vector2(435, 342)
const OPA_NACH_ZETTEL := Vector2(338, 340)


func _opa_geht_zu_max() -> void:
	var opa = C.get_character("Opa")
	if opa is CQFigur and opa.is_inside_tree() and _raum_id() == "wohnzimmer":
		_opa_laufen(opa, OPA_BEI_MAX)


## Wer schnell weiterklickt, sieht den Zettel trotzdem erst, wenn Opa steht
func _opa_ist_da() -> void:
	var opa = C.get_character("Opa")
	while (
		opa is CQFigur
		and opa.is_inside_tree()
		and not E.cutscene_skipped
		and opa.idle_animation != "zettel_halten"
		and opa.position.distance_to(OPA_BEI_MAX) > 2.0
		and _raum_id() == "wohnzimmer"
	):
		await Spiel.get_tree().process_frame


func _opa_laufen(opa: CQFigur, ziel: Vector2) -> void:
	await opa.laufen_zu(ziel, 78.0)
	opa.schauen_zu(ziel.x + 100.0)


## Opa hält Max den Zettel hin (zettel_zeigen, dann zettel_halten als Ruhe) und redet auch so, bis er ihn nach
## „Du hast es ja gar nicht genommen“ wieder einsteckt (Runde 9, B49).
func _opa_redet_mit_zettel() -> void:
	var opa = C.get_character("Opa")
	if opa is CQFigur and opa.is_inside_tree() and opa.hat_animation("zettel_reden"):
		opa.idle_animation = "zettel_halten"
		opa.talk_animation = "zettel_reden"


func _opa_steckt_zettel_ein() -> void:
	var opa = C.get_character("Opa")
	if not opa is CQFigur or opa.talk_animation != "zettel_reden":
		return
	opa.talk_animation = "talk"
	opa.idle_animation = "idle"
	if opa.is_inside_tree():
		_opa_tritt_zurueck(opa)


## Der Bildschirm muss für Toadi frei sein
func _opa_tritt_zurueck(opa: CQFigur) -> void:
	await opa.geste("zettel_weg")
	if is_instance_valid(opa) and opa.is_inside_tree() and _raum_id() == "wohnzimmer":
		await _opa_laufen(opa, OPA_NACH_ZETTEL)


## „Einen Kater auf dem Schrank“ (FI_WOHN_NAR_0220): Pixel liegt oben, Pfote und Schwanz hängen herunter.
func _pixel_auf_schrank() -> void:
	var p = Spiel.figur("PIX")
	if not (p is CQFigur and p.is_inside_tree() and p.hat_animation("auf_schrank")):
		return
	p.geste_ende()
	# Er springt übers Sofa hinauf, statt im nächsten Bild oben zu sitzen (Runde 9, B53)
	if not CQFigur.gesten_aus() and p.visible and p.position.distance_to(PIXEL_SCHRANK) > 60.0:
		await p.laufen_zu(PIXEL_VOR_SOFA, 150.0)
		await p.springen_zu(PIXEL_SOFA, 30.0, 0.5)
		await p.springen_zu(PIXEL_SCHRANK, 36.0, 0.55)
	Spiel.hinstellen(p, PIXEL_SCHRANK)
	p.schauen_zu(PIXEL_SCHRANK.x + 100.0)
	p.geste("auf_schrank", false, CQFigur.GESTE_HALTEN)
	_pixel_oben = true


var _pixel_oben := false


## FI_WOHN_NAR_0320: Pixel verfehlt das Sofa und landet auf dem Teppich.
func _pixel_faellt() -> void:
	if not _pixel_oben:
		return
	_pixel_oben = false
	var p = Spiel.figur("PIX")
	if not (p is CQFigur and p.is_inside_tree()):
		return
	p.geste_ende()
	if CQFigur.gesten_aus() or not p.hat_animation("vom_schrank_fallen"):
		Spiel.hinstellen(p, PIXEL_TEPPICH)
		return
	p.geste("vom_schrank_fallen", false)
	var tw := p.create_tween()
	tw.tween_interval(0.8)  # erste 8 Bilder: Schreck und Rudern noch oben auf dem Schrank
	tw.tween_property(p, "position", PIXEL_TEPPICH, 0.6).set_trans(Tween.TRANS_QUAD).set_ease(
		Tween.EASE_IN
	)
	await tw.finished
	Spiel.hinstellen(p, PIXEL_TEPPICH)  # Popochius gepufferte Lage nachziehen, sonst springt er zurück
	await p.get_tree().create_timer(0.5).timeout


## Die Luke geht auf (PF-G12), Oma steigt die Treppe hoch (PF-B04: Gang beim Steigen, der Boden vor der
## Öffnung liegt so lange über ihr) und geht ein paar Schritte in den Raum (FI_AUFL_NAR_0390).
func _oma_durch_luke() -> void:
	if _raum_id() != "dachboden":
		return
	var luke := _luke_bild("finale_luke_offen", 0, LUKE_OFFEN_ECKE)
	Spiel.figur_hier("Oma", true, OMA_LUKE)
	var o = C.get_character("Oma")
	if not (o is CQFigur and o.is_inside_tree()) or E.cutscene_skipped or Spiel.testmodus:
		return
	var bild := o.get_node_or_null("Sprite2D") as Node2D
	if bild and luke:
		var kante := _luke_bild("finale_luke_vorderkante", 50, LUKE_KANTE_ECKE)
		var grund := bild.position
		bild.position = grund + Vector2(0, OMA_TREPPE_TIEFE)
		o.schauen_zu(OMA_LUKE.x - 50.0)
		o._play_walk(OMA_LUKE + Vector2(-50, 0))
		var t := o.create_tween()
		t.tween_property(bild, "position", grund, 2.2)
		await t.finished
		o._play_idle()
		if is_instance_valid(kante):
			kante.queue_free()
	await o.laufen_zu(OMA_DACHBODEN, 55.0)


func _luke_bild(name: String, z: int, ecke: Vector2) -> Sprite2D:
	var pfad := "res://grafik/ambiente/%s.png" % name
	if not ResourceLoader.exists(pfad) or not is_instance_valid(R.current):
		return null
	var sp := Sprite2D.new()
	sp.texture = load(pfad)
	sp.centered = false
	sp.position = ecke
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	sp.z_index = z  # 0: hinter den Figuren (y-sortiert über den Fußpunkt der Ecke), 50: über ihnen
	var props: Node = R.current.get_node_or_null("Props")
	(props if props else R.current).add_child(sp)
	return sp


## Max steht gerade, die Hände aus den Taschen (Prüffunde 371/374, tools/nacharbeit/max_aufrecht.py): ab Opas zweitem
## Zettel (FI_WOHN_NAR_0300) bis zum Schluss.
func _max_aufrecht() -> void:
	var m := C.Max as CQFigur
	if not is_instance_valid(m) or not m.hat_animation("stand_aufrecht"):
		return
	m.idle_animation = "stand_aufrecht"
	m.talk_animation = "talk_aufrecht"
	if m.is_inside_tree() and not m.is_moving and not m.is_talking:
		m.idle()  # nicht abwarten: die nächste Zeile folgt sofort


## Max dreht im Vorbeigehen am Zapp-O-Mat, der seit dem Fest im Wohnzimmer steht; dann der Supermarkt.
func _abspann_szene() -> void:
	# Toadi meldet sich aus dem Supermarkt: Blick auf den Bildschirm (Kanal 3), der Text steht darunter (R6-FI-09)
	await _szene(
		[
			_max_zum_fernseher,
			"FI_ABSP_NAR_0010",
			Spiel.senderbild_schritt(["toadi_supermarkt"], true),
			Spiel.sagen_ueber_bild.bind("TOA", "FI_ABSP_TOA_0020", {y = 250}),
			Spiel.senderbild_weg,
			"FI_ABSP_MAX_0030",
			"FI_ABSP_PIX_0040",
			_max_zur_tuer
		]
	)
	Spiel.senderbild_weg()
	Spiel.herkunft_raum = ""
	await R.goto_room(Bauplan.raum_script_name("supermarkt"))


func _max_zum_fernseher() -> void:
	await _aufstellen(C.Max, MAX_FERNSEHER)
	if C.Max is CQFigur:
		C.Max.schauen_zu(MAX_FERNSEHER.x - 60.0)
		C.Max.geste("benutzen", false)


func _max_zur_tuer() -> void:
	await _aufstellen(C.Max, MUTTER_TUER)


func nach_uebergang_supermarkt(_raum, _x) -> bool:
	_max_aufrecht()  # gilt bei jedem Betreten, auch nach dem Laden
	_ladentuer_zu()
	if Zustand.ist("FI_SUPERMARKT"):
		return false
	Zustand.setze("FI_SUPERMARKT")
	await _sag("FI_SUPM_NAR_0050")
	return true


## Nur einmal: Ein zweiter Klick auf die Tür startete den Abspann doppelt (Review 23.12., R6-FI-05).
var _abspann_laeuft := false


func benutzen_automatische_tuer(_obj, _x) -> bool:
	if _abspann_laeuft:
		return true
	_abspann_laeuft = true
	await _abspann()
	_abspann_laeuft = false
	return true


## Der Schluss läuft auf einer eigenen Ebene über dem Raum, unter der Erzählzeile (Ebene 60): zuerst Schwarz, darauf
## die Abspann-Fotos (tools/grafik_finale/abspann_fotos.py), zuletzt die Tafel „Ende“. Porträts und Pfote liegen
## darunter.
var _schluss: CanvasLayer
const FOTO_SCHRIFT := preload("res://schriften/pixelify-sans.ttf")
const FOTO_UNTERSCHRIFT := Rect2(32, 317, 576, 34)  # weißer Rand unter dem Bild


func _schluss_ebene() -> CanvasLayer:
	if not is_instance_valid(_schluss):
		_schluss = CanvasLayer.new()
		_schluss.layer = 50
		Spiel.get_tree().root.add_child(_schluss)
	return _schluss


## Blendet den Raum nach Schwarz ab (FI_SUPM_NAR_0090: „Schwarzblende“).
func _schwarzblende(dauer := 1.2) -> void:
	if Spiel.testmodus:
		return
	var ebene := _schluss_ebene()
	if ebene.has_node("Schwarz"):
		return
	var grund := ColorRect.new()
	grund.name = "Schwarz"
	grund.color = Color.BLACK
	grund.size = Vector2(640, 360)
	ebene.add_child(grund)
	ebene.move_child(grund, 0)
	if E.cutscene_skipped:
		return
	grund.modulate.a = 0.0
	var tw := grund.create_tween()
	tw.tween_property(grund, "modulate:a", 1.0, dauer)
	await tw.finished


## Max geht durch die offene Tür in den Laden und verschwindet im Licht (R6-FI-07). Läuft neben der Erzählzeile her.
func _max_geht_hinein() -> void:
	var m := C.Max as CQFigur
	if Spiel.testmodus or E.cutscene_skipped or not is_instance_valid(m) or not m.is_inside_tree():
		return
	await _ladentuer_auf()
	if not is_instance_valid(m) or not m.is_inside_tree():
		return
	# In einem Zug bis hinter die Schwelle: Nach jedem Weg dreht sich die Figur sonst kurz zur Seite (Fund B56)
	m.laufen_zu(LADENTUER - Vector2(0, 26), 45.0)
	while is_instance_valid(m) and m.is_inside_tree() and m.position.y > LADENTUER.y - 6.0:
		await Spiel.get_tree().process_frame
		if E.cutscene_skipped:
			return
	if is_instance_valid(m):
		var tw := m.create_tween()
		tw.tween_property(m, "modulate:a", 0.0, 0.4)


## Zwei Flügel vor dem offenen Eingang des Raumbilds; sie gleiten zum Satz „Die Tür gleitet auf“ zur Seite (Fund B69).
const TUER_ECKE := Vector2(279, 131)
const TUER_MASS := Vector2(42, 126)
var _tuerfluegel := []


func _ladentuer_zu() -> void:
	if not is_instance_valid(R.current) or not _tuerfluegel.filter(is_instance_valid).is_empty():
		return
	_tuerfluegel.clear()
	var props := R.current.get_node("Props")
	for i in 2:
		var sp := Sprite2D.new()
		sp.texture = preload("res://grafik/props/w0_supermarkt_tuer.png")
		sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		sp.centered = false
		sp.region_enabled = true
		props.add_child(sp)
		props.move_child(sp, props.get_node("Background").get_index() + 1)
		_tuerfluegel.append(sp)
	_ladentuer_stellen(0.0)


func _ladentuer_stellen(auf: float) -> void:
	var weg := roundf(TUER_MASS.x * auf)
	for i in _tuerfluegel.size():
		var sp: Sprite2D = _tuerfluegel[i]
		if not is_instance_valid(sp):
			continue
		sp.region_rect = Rect2(weg if i == 0 else TUER_MASS.x, 0, TUER_MASS.x - weg, TUER_MASS.y)
		# Nach y sortiert: gleich hinter dem Hintergrund, vor allen Figuren im Raum
		sp.position = Vector2(TUER_ECKE.x + (0.0 if i == 0 else TUER_MASS.x + weg), 190.0)
		sp.offset = Vector2(0, TUER_ECKE.y - 190.0)


func _ladentuer_auf() -> void:
	if _tuerfluegel.filter(is_instance_valid).is_empty():
		return
	var t := R.current.create_tween()
	t.tween_method(_ladentuer_stellen, 0.0, 1.0, 0.9)
	await t.finished


## Ein Foto über das vorige blenden. Die Unterschrift ist Text aus texte.csv und steht im weißen Rand (R6-FI-10).
func _foto(name: String, dauer := 0.4) -> void:
	var pfad := "res://grafik/einblendungen/abspann_foto_%s.png" % name
	if Spiel.testmodus or E.cutscene_skipped or not ResourceLoader.exists(pfad):
		return
	var foto := TextureRect.new()
	foto.texture = load(pfad)
	foto.size = Vector2(640, 360)
	foto.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	foto.add_child(
		_schrift("UI_FI_FOTO_" + name.get_slice("_", 0).to_upper(), 16, "3a2e3e", FOTO_UNTERSCHRIFT)
	)
	foto.modulate.a = 0.0
	var ebene := _schluss_ebene()
	var alte := ebene.get_children().filter(func(k): return k is TextureRect)
	ebene.add_child(foto)
	var tw := foto.create_tween()
	tw.tween_property(foto, "modulate:a", 1.0, dauer)
	await tw.finished
	for alt in alte:
		if is_instance_valid(alt):
			alt.queue_free()


func _schrift(schluessel: String, groesse: int, farbe: String, lage: Rect2) -> Label:
	var l := Label.new()
	l.text = tr(schluessel)
	l.position = lage.position
	l.size = lage.size
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	l.add_theme_font_override("font", FOTO_SCHRIFT)
	l.add_theme_font_size_override("font_size", groesse)
	l.add_theme_color_override("font_color", Color(farbe))
	return l


## Letztes Foto ausblenden, Schwarz bleibt stehen.
func _foto_weg() -> void:
	if not is_instance_valid(_schluss):
		return
	for k in _schluss.get_children():
		if not k is TextureRect:
			continue
		if not E.cutscene_skipped:
			var tw: Tween = k.create_tween()
			tw.tween_property(k, "modulate:a", 0.0, 0.8)
			await tw.finished
		k.queue_free()


## Tafel „Ende“ auf Schwarz, auch wenn der Abspann übersprungen wurde; ein Klick geht weiter.
func _ende_tafel() -> void:
	if Spiel.testmodus:
		return
	await _schwarzblende(0.3)
	var l := _schrift("UI_FI_ENDE", 48, "ead4aa", Rect2(0, 0, 640, 360))
	l.modulate.a = 0.0
	_schluss_ebene().add_child(l)
	var tw := l.create_tween()
	tw.tween_property(l, "modulate:a", 1.0, 0.6)
	await tw.finished
	var rest := 3.5
	var gedrueckt := true  # der Klick, der die letzte Zeile beendet hat, zählt nicht
	while rest > 0.0:
		await Spiel.get_tree().process_frame
		rest -= Spiel.get_process_delta_time()
		var jetzt := Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT)
		if jetzt and not gedrueckt:
			break
		gedrueckt = jetzt
	tw = l.create_tween()
	tw.tween_property(l, "modulate:a", 0.0, 0.6)
	await tw.finished


## Das Lied läuft im Takt von selbst durch: Die acht Zeilen teilen sich die Tonspur nach ihrer Länge auf (R6-FI-06).
const LIED_ZEILEN := [
	"FI_ABSP_WAL_0160", "FI_ABSP_WAL_0170", "FI_ABSP_WAL_0180", "FI_ABSP_WAL_0190"
]
const LIED_DAUER := 32.6  # lied_waldemar.ogg
const LIED_BLENDEN := 0.4  # Ein- und Ausblenden je Blase (Spiel.text_ueber_bild)


func _lied(zeile: String) -> void:
	var zeichen := 0
	var blasen := 0
	for z in LIED_ZEILEN:
		for b in Spiel.blasen(z):
			zeichen += tr(b).length()
			blasen += 1
	var takt := (LIED_DAUER - blasen * LIED_BLENDEN) / maxf(1.0, zeichen)
	await Spiel.sagen_ueber_bild("WAL", zeile, {takt = takt})


func _abspann() -> void:
	var weg_b := Zustand.ist("W1_R10_B_GELOEST") and not Zustand.ist("W1_R10_A_GELOEST")
	var foto_4 := ("4b_0815" if Zustand.ist("W3_FREUND_0815") else "4b_pixel") if weg_b else "4a"
	var foto_4_text: String = {
		"4a": "FI_ABSP_NAR_0130", "4b_0815": "FI_ABSP_NAR_0140", "4b_pixel": "FI_ABSP_NAR_0145"
	}[foto_4]
	await _szene(
		[
			"FI_SUPM_MAX_0080",
			_bedienung_zeigen.bind(false),  # keine Porträts, keine Sanduhr mehr (R6-FI-07, R6-FI-25)
			func() -> void: _max_geht_hinein(),  # nicht abwarten
			"FI_SUPM_NAR_0090",
			_schwarzblende,
			_foto.bind("1"),
			"FI_ABSP_NAR_0100",
			_foto.bind("2"),
			"FI_ABSP_NAR_0110",
			_foto.bind("3"),
			"FI_ABSP_NAR_0120",
			_foto.bind(foto_4),
			foto_4_text,
			_foto.bind("5"),
			"FI_ABSP_NAR_0150",
			# Waldemar singt über Foto 5 (Max' leerer Platz), nicht über Schwarz; auf dem Schlusston gehen
			# die Niesrosen in Opas Blumenkasten auf (Regie FI_ABSP_WAL_0190, Codex-Tiefenreview 05.12.).
			_lied.bind("FI_ABSP_WAL_0160"),
			_lied.bind("FI_ABSP_WAL_0170"),
			_lied.bind("FI_ABSP_WAL_0180"),
			func() -> void: _foto("5_rosen", 2.5),  # nicht abwarten: läuft unter dem Schlusston
			_lied.bind("FI_ABSP_WAL_0190"),
			# Pixels letzter Satz über Foto 5, auf dem er allein auf dem Sofa liegt (docs/raetsel/finale.md)
			Spiel.sagen_ueber_bild.bind("PIX", "FI_ABSP_PIX_0200"),
			_foto_weg
		]
	)
	_foto_weg()  # übersprungen: kein Foto bleibt stehen
	await _ende_tafel()
	_bedienung_zeigen(true)
	Zustand.setze("FI_ENDE_GESEHEN")
	Spielstand.autospeichern(true)  # sofort: danach startet das Spiel neu
	Spiel.zum_hauptmenue()


func _bedienung_zeigen(an: bool) -> void:
	if is_instance_valid(Spiel.hud):
		Spiel.hud.visible = an
	if is_instance_valid(Cursor):
		Cursor.visible = an
#endregion
