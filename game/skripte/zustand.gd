extends Node
## Autoload „Zustand“: das gemeinsame Zustandssystem (03-produktion.md, System 1).
##
## Gespeichert werden nur Schalter und Werte (05-spielsysteme.md, Speichern, Regeln für den
## Code). Alles, was daraus folgt, wird abgeleitet und nie gespeichert:
## - Rätselschritt gelöst  = alle „…_GELOEST“-Schalter des Rätsels aus der Welt-Tabelle sind
##                           gesetzt (z. B. P0_P1_GELOEST); Sammelschritte (R1): alle Teile gelöst
## - Rätselschritt offen   = nicht gelöst, sein Raum wurde betreten, und jede Voraussetzung aus
##                           „benoetigt“ ist erfüllt: Rätsel gelöst, Gegenstand erreichbar
##                           (Fundraum erreichbar oder Herkunftsrätsel gelöst)
## - sonst gesperrt
## Code-Sicht (Welt 3) und Fernbedienung (Welt 4) sollen dieselben Schalter nutzen.

signal geaendert(name: String)

## Schalter (Name → true/false), Namen wie in den Welt-Tabellen
var schalter := {}
## Werte, die keine Schalter sind (Name → JSON-fähiger Wert)
var werte := {}
## Aktueller Abschnitt (prolog, welt-1 …)
var abschnitt := "prolog"
## Spielzeit in Sekunden (läuft nur, solange ein Raum aktiv ist)
var spielzeit := 0.0
## Betretene Räume (Raum-IDs der Welt-Tabellen)
var besucht: Array = []
## Geöffnete Nahansichten (für Notizbuch und Errungenschaft „Neugier“)
var nahansichten: Array = []
## Hilfe-Pfote: erreichte Stufe und Spielzeit des letzten Hinweises je Schritt, Schlüssel
## „<abschnitt>/<schritt>“ (Hinweise.schluessel)
var hinweis_stufe := {}
var hinweis_zeit := {}
## Stufe-3-Hinweise je Abschnitt (Errungenschaften „Ohne Pfote“)
var stufe3_zaehler := {}
## Wie oft jedes Objekt (je Zustand) angesehen wurde: „Raum/Objekt|zustand“ → Anzahl
## (Ansehen-Wiederholung, Spiel.ansehen())
var angesehen := {}
## Im Notizbuch gewähltes Ziel und zuletzt berührter Schritt (Hinweis-Regeln 2 und 3)
var notizbuch_ziel := ""
var letzter_schritt := ""
## Gegenstände (script_name), die schon einmal im Inventar waren: Ihr Prop im Raum bleibt weg
## (R5-P-01, R5-P-19). Popochius ever_collected wird nicht gespeichert und nie zurückgesetzt.
## Alte Spielstände ohne diesen Eintrag: genommen_bekannt ist false, dann gilt ever_collected weiter.
var genommen: Array = []
var genommen_bekannt := true


func _process(delta: float) -> void:
	if is_instance_valid(E) and E.in_room:
		spielzeit += delta


#region Schalter und Werte #########################################################################
func ist(name: String) -> bool:
	return bool(schalter.get(name, false))


func setze(name: String, an := true) -> void:
	if ist(name) == an:
		return
	schalter[name] = an
	geaendert.emit(name)


func wert(name: String, standard: Variant = null) -> Variant:
	return werte.get(name, standard)


func setze_wert(name: String, w: Variant) -> void:
	if werte.get(name) == w:
		return
	werte[name] = w
	geaendert.emit(name)


## Zählt ein Ansehen und liefert, das wievielte es war (1, 2 …).
func ansehen_zaehlen(schluessel: String) -> int:
	angesehen[schluessel] = int(angesehen.get(schluessel, 0)) + 1
	return angesehen[schluessel]


func besuche(raum_id: String) -> void:
	if not raum_id in besucht:
		besucht.append(raum_id)
		geaendert.emit("BESUCHT_" + raum_id)


func war_in(raum_id: String) -> bool:
	return raum_id in besucht


func nahansicht_gesehen(id: String) -> void:
	if not id in nahansichten:
		nahansichten.append(id)
		geaendert.emit("NAHANSICHT_" + id)


#endregion


#region Rätsel #####################################################################################
## Ohne ausdrücklichen Abschnitt gilt der aktuelle; fehlt das Rätsel dort, wird in den übrigen
## Abschnitten gesucht (Prolog-Zeilen „nach P3“ auf dem Dachboden im Zwischenspiel).
func raetsel(id: String, ab := "") -> Dictionary:
	for r in Bauplan.welten.get(ab if ab else abschnitt, {}).get("raetsel", []):
		if r.id == id:
			return r
	if ab.is_empty():
		for anderer in Bauplan.welten:
			if anderer == abschnitt:
				continue
			for r in Bauplan.welten[anderer].get("raetsel", []):
				if r.id == id:
					return r
	return {}


func alle_raetsel(ab := "") -> Array:
	return Bauplan.welten.get(ab if ab else abschnitt, {}).get("raetsel", [])


## Setzt alle Schalter des Rätsels (Welt-Tabelle, Feld „schalter“).
func loese(id: String, ab := "") -> void:
	var r := raetsel(id, ab)
	if r.is_empty():
		push_error("Zustand: Rätsel %s unbekannt" % id)
		return
	# Kein Jingle beim Lösen (Sebastian 06.12.): Musik und Max' Sätze tragen den Fortschritt.
	for s in r.schalter:
		setze(s)


## Gelöst = alle „…_GELOEST“-Schalter des Rätsels sind gesetzt. Andere Schalter in der Liste
## (etwa der Begleiter-Schalter W1_ZIEGEN_FOLGEN bei R3) sind Folgen und dürfen später wieder
## aus gehen. Sammelschritte ohne eigenen Schalter (R1, R4) sind gelöst, wenn alle Rätsel
## unter „benoetigt“ gelöst sind.
func geloest(id: String, ab := "") -> bool:
	var r := raetsel(id, ab)
	if r.is_empty():
		return false
	var eigene: Array = r.schalter.filter(func(s): return str(s).ends_with("_GELOEST"))
	if eigene.is_empty():
		var wege: Array = r.get("benoetigt_eins_von", []).filter(
			func(b): return not raetsel(b, ab).is_empty()
		)
		if not wege.is_empty():
			return wege.any(func(b): return geloest(b, ab))  # R10: Weg A oder Weg B
		var teile: Array = r.get("benoetigt", []).filter(
			func(b): return not raetsel(b, ab).is_empty()
		)
		if teile.is_empty():
			return false
		return teile.all(func(b): return geloest(b, ab))
	return eigene.all(func(s): return ist(s))


## Freiwillige Rätsel und das Rätsel, nach dessen Lösung sie nichts mehr bringen
const VERPASST := {
	"welt-2": {"R4": "R12", "R6a": "R13", "R6b": "R13"},
	# Riegel und Hundekuchen blieben bis zum Abspann als offene Ziele stehen (Review 23.12., R6-FI-19)
	"finale": {"F1a": "F1d", "F2": "F1d"},
}

## Schritte, deren Raum per Umschalten, Zeitschrift oder Sendersuchlauf erreichbar ist: Sie zählen auch
## ohne Betreten ihres Raums als offen, sobald der genannte Schritt gelöst ist ("" = sobald ihre
## Voraussetzungen erfüllt sind). Vorher sagte die Pfote „Nichts mehr offen“, bis man den Sender von
## selbst gefunden hatte (Review 23.12., R6-W4-204).
const ERREICHBAR_AB := {
	"welt-4":
	{
		"R4a": "",
		"R5a": "R4",
		"R6": "",
		"R7": "",
		"R10b": "R11a",
		"R10c": "R10b",
		"R11a": "R4",
		"R12a": "",
		"R13": "R12",
	},
}
## Schritte, die erst zählen, wenn dieser Raum betreten ist, obwohl sie in einem anderen spielen: Der
## Hinweis zum Alibi des Geiers kam sonst, bevor Max je von einem Geier gehört hatte (R6-W4-113)
const ERST_NACH_RAUM := {
	"welt-4": {"R4a": "savanne", "R4d": "savanne"},
}


## „gesperrt“, „offen“ oder „geloest“ (05-spielsysteme.md, Hinweissystem, Regel 1)
func status(id: String, ab := "") -> String:
	ab = ab if ab else abschnitt
	if geloest(id, ab):
		return "geloest"
	var r := raetsel(id, ab)
	if r.is_empty():
		return "gesperrt"
	if not Bauplan.gebaut(ab, id):
		return "gesperrt"  # noch nicht gebaut (Graubox-Ausbaustand): Pfote und Notizbuch schweigen
	if ab == "finale" and not ist("FINALE"):
		return "gesperrt"  # Zwischenspiele: die Rätsel F1 ff. gehören erst zum Finale
	if not war_in(r.raum) and not _ohne_betreten_offen(id, ab):
		return "gesperrt"
	var erst: String = ERST_NACH_RAUM.get(ab, {}).get(id, "")
	if not erst.is_empty() and not war_in(erst):
		return "gesperrt"
	# Freiwillige Schritte, deren Gelegenheit vorbei ist: Pfote und Notizbuch schweigen dazu
	# (Review 17.11., W2-02: „Öl gibt es in der Küche“ noch während der Parade)
	var bis: String = VERPASST.get(ab, {}).get(id, "")
	if not bis.is_empty() and geloest(bis, ab):
		return "gesperrt"
	# Weg-Alternativen (R10a/R10b unter „benoetigt_eins_von“): Ist das Ober-Rätsel über einen anderen
	# Weg gelöst, braucht es diesen Weg nicht mehr; sonst bliebe die Pfote darauf stehen (Review 21.11.,
	# R5-W1-01). Braucht ein anderer offener Schritt diesen Weg selbst, bleibt er offen: R7 in Welt 4 ist
	# Pflicht für R13, auch wenn die Sonnenbrille R8 schon gelöst hat (Review 23.12., R6-W4-205).
	for o in alle_raetsel(ab):
		if (
			id in o.get("benoetigt_eins_von", [])
			and geloest(o.id, ab)
			and not _pflicht_fuer_offenen(id, ab)
		):
			return "gesperrt"
	for v in r.get("benoetigt", []):
		if not _voraussetzung(v, ab):
			return "gesperrt"
	var eins: Array = r.get("benoetigt_eins_von", [])
	if not eins.is_empty() and not eins.any(func(v): return _voraussetzung(v, ab)):
		return "gesperrt"
	return "offen"


func _ohne_betreten_offen(id: String, ab: String) -> bool:
	var frei: Dictionary = ERREICHBAR_AB.get(ab, {})
	if not frei.has(id):
		return false
	return str(frei[id]).is_empty() or geloest(frei[id], ab)


## Steht der Schritt bei einem noch ungelösten Rätsel unter „benoetigt“?
func _pflicht_fuer_offenen(id: String, ab: String) -> bool:
	return alle_raetsel(ab).any(
		func(r): return id in r.get("benoetigt", []) and not geloest(r.id, ab)
	)


func offene_schritte(ab := "") -> Array:
	return (
		alle_raetsel(ab)
		. filter(func(r): return status(r.id, ab) == "offen")
		. map(func(r): return r.id)
	)


func _voraussetzung(v: String, ab: String) -> bool:
	if not raetsel(v, ab).is_empty():
		return geloest(v, ab)
	var g := _gegenstand(v, ab)
	if g.is_empty():
		return true  # mitgebracht oder unbekannt: prüft tools/pruefen.py
	var herkunft: String = g.get("herkunft", "")
	if not raetsel(herkunft, ab).is_empty():
		return geloest(herkunft, ab)
	var raum := _raum(herkunft, ab)
	if not raum.is_empty():
		var ab_wann: String = str(raum.get("erreichbar_ab", "start"))
		return ab_wann == "start" or geloest(ab_wann, ab)
	return true


func _gegenstand(id: String, ab: String) -> Dictionary:
	for g in Bauplan.welten.get(ab, {}).get("gegenstaende", []):
		if g.id == id:
			return g
	return {}


func _raum(id: String, ab: String) -> Dictionary:
	for r in Bauplan.welten.get(ab, {}).get("raeume", []):
		if r.id == id:
			return r
	return {}


#endregion


#region Speichern ##################################################################################
## Alles, was dieser Zustand speichert (Teil des Spielstands, über Globals.on_save).
func speichern() -> Dictionary:
	return {
		schalter = schalter.duplicate(true),
		werte = werte.duplicate(true),
		abschnitt = abschnitt,
		spielzeit = spielzeit,
		besucht = besucht.duplicate(),
		angesehen = angesehen.duplicate(),
		nahansichten = nahansichten.duplicate(),
		hinweis_stufe = hinweis_stufe.duplicate(),
		hinweis_zeit = hinweis_zeit.duplicate(),
		stufe3_zaehler = stufe3_zaehler.duplicate(),
		notizbuch_ziel = notizbuch_ziel,
		letzter_schritt = letzter_schritt,
		genommen = genommen.duplicate(),
	}


func laden(d: Dictionary) -> void:
	schalter = d.get("schalter", {}).duplicate(true)
	werte = {}
	for k in d.get("werte", {}):
		werte[k] = _ganzzahl_wenn_moeglich(d.werte[k])
	abschnitt = d.get("abschnitt", "prolog")
	spielzeit = float(d.get("spielzeit", 0.0))
	besucht = d.get("besucht", []).duplicate()
	nahansichten = d.get("nahansichten", []).duplicate()
	angesehen = {}
	for k in d.get("angesehen", {}):
		angesehen[k] = int(d.angesehen[k])
	# Alte Spielstände führten die Stufen nur je Rätselnummer („R5“). Solche Einträge lassen sich
	# keiner Welt mehr zuordnen und verfallen: Die Pfote beginnt dort wieder bei Stufe 1.
	hinweis_stufe = {}
	for k in d.get("hinweis_stufe", {}):
		if "/" in str(k):
			hinweis_stufe[k] = int(d.hinweis_stufe[k])  # JSON liefert float
	hinweis_zeit = {}
	for k in d.get("hinweis_zeit", {}):
		if "/" in str(k):
			hinweis_zeit[k] = float(d.hinweis_zeit[k])
	stufe3_zaehler = {}
	for k in d.get("stufe3_zaehler", {}):
		stufe3_zaehler[k] = int(d.stufe3_zaehler[k])
	notizbuch_ziel = d.get("notizbuch_ziel", "")
	letzter_schritt = d.get("letzter_schritt", "")
	genommen_bekannt = d.is_empty() or d.has("genommen")
	genommen = d.get("genommen", []).duplicate()
	geaendert.emit("*")


## Gegenstand kam ins Inventar (Spiel verbindet I.item_added).
func gegenstand_genommen(script_name: String) -> void:
	if not script_name in genommen:
		genommen.append(script_name)


## Ob das Prop eines Gegenstands im Raum fehlen soll.
func ist_genommen(script_name: String) -> bool:
	if script_name in genommen or I.is_item_in_inventory(script_name):
		return true
	return not genommen_bekannt and I.has_item_been_collected(script_name)


# JSON kennt nur float: ganze Zahlen kommen als ganze Zahlen zurück.
func _ganzzahl_wenn_moeglich(v: Variant) -> Variant:
	if v is float and v == floorf(v) and absf(v) < 1e15:
		return int(v)
	# auch in Listen und Tabellen: W2_KONTER [1.0, 2.0] ließ „5 in liste“ scheitern (R5-RC-01)
	if v is Array:
		return v.map(_ganzzahl_wenn_moeglich)
	if v is Dictionary:
		var out := {}
		for k in v:
			out[k] = _ganzzahl_wenn_moeglich(v[k])
		return out
	return v


func zuruecksetzen() -> void:
	laden({})

#endregion
