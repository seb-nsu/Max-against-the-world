extends Node
## Autoload „Hinweise“: die Hilfe-Pfote (05-spielsysteme.md, Hinweissystem).
##
## Daten: res://daten/hinweise/<abschnitt>.json (tools/spieldaten.py). Je Schritt drei
## Hinweiszeilen; die erreichte Stufe und die Zeit des letzten Hinweises stehen im Zustand
## und werden mitgespeichert.

## Die Pfote leuchtet, wenn für den gewählten Schritt die nächste Stufe bereitliegt.
signal leuchten_geaendert(leuchtet: bool)
## Ein Hinweis wurde angefordert (Telemetrie): Schritt, gezeigte Stufe, ob die Stufe neu ist, ob
## die Wartezeile kam, Quelle „pfote“ oder „gespraech“ (Opa im Prolog). Schritt "" = nichts offen.
signal hinweis_gegeben(schritt: String, stufe: int, neu: bool, wartezeile: bool, quelle: String)

## Wartezeit bis zur Stufe (Sekunden Spielzeit seit dem letzten Hinweis). Offene Entscheidung
## in 05-spielsysteme.md: nach dem ersten Test mit Fremden anpassen.
var wartezeit := {2: 30.0, 3: 60.0}

var _leuchtet := false
var _pruef_takt := 0.0


func _process(delta: float) -> void:
	_pruef_takt += delta
	if _pruef_takt < 0.5:
		return
	_pruef_takt = 0.0
	var neu := pfote_aktiv() and naechste_stufe_bereit(schritt_waehlen())
	if neu != _leuchtet:
		_leuchtet = neu
		leuchten_geaendert.emit(neu)


func leuchtet() -> bool:
	return _leuchtet


## Im Prolog schläft Pixel bis P1; die Pfote ist bis dahin ausgegraut (Wer hilft wann).
func pfote_aktiv() -> bool:
	if Zustand.abschnitt == "prolog":
		return Zustand.geloest("P1")
	return true


## Welcher Schritt drankommt (Regeln 2 bis 4; Regel 5 „nichts offen“ liefert ""). Geliefert
## wird der Schritt, dessen Zeilen gelten (zeilen_schritt); offene Schritte ohne Zeilen zählen
## nicht, damit die Pfote nie leuchtet, ohne dass Pixel etwas zu sagen hat.
func schritt_waehlen() -> String:
	var offen: Array = Zustand.offene_schritte()
	var mit_zeilen: Array = []
	for s in offen:
		var z := zeilen_schritt(s)
		if not z.is_empty() and not z in mit_zeilen:
			mit_zeilen.append(z)
	if mit_zeilen.is_empty():
		return ""
	# Freiwillige Schritte (Welt 2: Öl, Sandale, Feigen) erst, wenn kein Pflichtschritt mit Zeilen
	# offen ist; sonst nach Nummer (Review 17.11., W2-02). Abschnitte mit Einbahnräumen (Welt 3)
	# ordnen vorher nach dem Ort: erst der Raum der aktiven Figur (Review 20.11., W3-04).
	mit_zeilen.sort_custom(
		func(a, b):
			var fa := bool(_schritt(a).get("optional", false))
			var fb := bool(_schritt(b).get("optional", false))
			if fa != fb:
				return fb
			var ra := rang(a)
			var rb := rang(b)
			if ra != rb:
				return ra < rb
			return a.naturalnocasecmp_to(b) < 0
	)
	# Zuletzt berührt oder im Notizbuch gewählt (Regel 3) gilt, wenn er nicht weiter weg liegt
	for bevorzugt in [Zustand.notizbuch_ziel, Zustand.letzter_schritt]:
		if (
			bevorzugt in offen
			and not zeilen_schritt(bevorzugt).is_empty()
			and rang(zeilen_schritt(bevorzugt)) <= rang(mit_zeilen[0])
		):
			return zeilen_schritt(bevorzugt)
	return mit_zeilen[0]


## Wie nah ein Schritt liegt (0 = hier); die Regeln des Abschnitts entscheiden („hinweis_rang“),
## ohne Antwort zählt der Ort nicht (alle 0).
func rang(schritt: String) -> int:
	var r = Spiel.regel_wert("hinweis_rang", schritt, str(_schritt(schritt).get("raum", "")))
	return int(r) if r != null else 0


## Der Schritt, dessen Hinweiszeilen für einen offenen Schritt gelten: er selbst oder, wenn er
## keine eigenen hat, der Sammelschritt aus „hinweise_von“ (Welt 1: die beiden Wege R10a und
## R10b teilen sich die drei Zeilen von R10). "" = keine Zeilen.
func zeilen_schritt(schritt: String) -> String:
	var daten := _schritt(schritt)
	if not daten.get("hinweise", []).is_empty():
		return schritt
	var von: String = daten.get("hinweise_von", "")
	if not von.is_empty() and not _schritt(von).get("hinweise", []).is_empty():
		return von
	return ""


## Stufe und Zeit hängen am Schritt des Abschnitts („welt-2/R5“): Die Rätselnummern wiederholen
## sich von Welt zu Welt, eine Stufe 3 bei R5 in Welt 1 darf in Welt 2 nichts verraten.
func schluessel(schritt: String, ab := "") -> String:
	return "%s/%s" % [ab if ab else Zustand.abschnitt, schritt]


func stufe(schritt: String, ab := "") -> int:
	return int(Zustand.hinweis_stufe.get(schluessel(schritt, ab), 0))


func naechste_stufe_bereit(schritt: String) -> bool:
	if schritt.is_empty():
		return false
	var s := stufe(schritt)
	if s >= 3:
		return false
	# Optionen, Barrierefreiheit: „Hinweise ohne Wartezeit“ (ChatGPT-Prüfung 19.12., D1)
	if s == 0 or Einstellungen.wert("hinweise_sofort"):
		return true
	var seit: float = Zustand.spielzeit - float(Zustand.hinweis_zeit.get(schluessel(schritt), 0.0))
	return seit >= wartezeit[s + 1]


## Merkt sich, mit welchem Schritt der Spieler zuletzt etwas gemacht hat (Regel 3).
## objekt_id ist eine ID aus der Hinweis-Datei („objekte“), also Gegenstand- oder Objekt-ID.
func objekt_beruehrt(objekt_id: String) -> void:
	for s in _schritte():
		if objekt_id in s.get("objekte", []) and Zustand.status(s.schritt) == "offen":
			Zustand.letzter_schritt = s.schritt
			return


## Die Zeilen für den nächsten Klick auf die Pfote (oder auf Opas Hinweis-Option, mit
## mit_wartezeile = false: Opa wiederholt dann nur die letzte Stufe). Erhöht die Stufe.
func naechste_zeilen(schritt: String, mit_wartezeile := true) -> Array:
	var daten := _schritt(schritt)
	if daten.is_empty():
		return []
	var s := stufe(schritt)
	if naechste_stufe_bereit(schritt):
		s += 1
		Zustand.hinweis_stufe[schluessel(schritt)] = s
		Zustand.hinweis_zeit[schluessel(schritt)] = Zustand.spielzeit
		if s == 3:
			Zustand.stufe3_zaehler[Zustand.abschnitt] = (
				int(Zustand.stufe3_zaehler.get(Zustand.abschnitt, 0)) + 1
			)
		Zustand.geaendert.emit("HINWEIS_" + schritt)
		hinweis_gegeben.emit(schritt, s, true, false, "pfote" if mit_wartezeile else "gespraech")
		return [_zeile(daten, s)]
	# Nächste Stufe noch gesperrt: Wartezeile, dann die letzte Stufe noch einmal
	var out := []
	if mit_wartezeile and s < 3:
		var warte := _sonderzeile("wartezeile")
		if not warte.is_empty():
			out.append(warte)
	out.append(_zeile(daten, s))
	hinweis_gegeben.emit(
		schritt, s, false, out.size() > 1, "pfote" if mit_wartezeile else "gespraech"
	)
	return out


## Klick auf die Pfote.
func pfote_geklickt() -> void:
	Klang.geraeusch("hinweis")
	if not pfote_aktiv():
		return
	var schritt := schritt_waehlen()
	# Fehlt nur noch etwas, das irgendwo liegt, zeigt die Pfote dorthin: {text = Schlüssel, objekt = ID}.
	# Geschriebener Hinweis ohne Stimme (Review 23.12., R6-W4-203, 222, 214, FI-19)
	var liegt = Spiel.regel_wert("hinweis_liegt", schritt)
	if liegt is Dictionary:
		hinweis_gegeben.emit(schritt, stufe(schritt) if schritt else 0, false, false, "pfote")
		Spiel.max_zeigt_auf([liegt.get("objekt", "")])
		Spiel.hud.melden(tr(liegt.text), 5.0)
		return
	if schritt.is_empty():
		# Regel 5: „nichts offen“-Zeile (0010 bzw. 9990), falls der Abschnitt eine hat
		hinweis_gegeben.emit("", 0, false, false, "pfote")
		# Liegt der nächste Schritt in einem noch nie betretenen Raum, nennt Pixel den Ort (Welt 3, W3-05)
		var weg = Spiel.regel_wert("hinweis_wegweiser")
		var nichts: String = weg if weg is String and not weg.is_empty() else _nichts_offen_zeile()
		if not nichts.is_empty():
			await Spiel.sagen("PIX", nichts)
		return
	# Die Regeln des Abschnitts können vor den Stufen einen Wegweiser einschieben (Welt 1: fehlender
	# Passwort-Teil vor R11a, Review Fund 14)
	var vorher = Spiel.regel_wert("hinweis_vorher", schritt)
	if vorher is String and not vorher.is_empty():
		hinweis_gegeben.emit(schritt, stufe(schritt), false, false, "pfote")
		await Spiel.sagen("PIX", vorher)
		_pruef_takt = 1.0
		return
	# Verweist der Hinweis auf etwas in diesem Raum, zeigt Max darauf (Entscheidung 2)
	Spiel.max_zeigt_auf(_schritt(schritt).get("objekte", []))
	for z in naechste_zeilen(schritt):
		await Spiel.sagen("PIX", z)
	_pruef_takt = 1.0


## Die Zeile einer Stufe. Gibt es zwei Fassungen (Finale, Schritt B: mit und ohne Modell
## 08/15), gilt die, deren Bedingung stimmt.
func _zeile(daten: Dictionary, s: int) -> String:
	for h in daten.hinweise:
		if int(h.stufe) == s and _bedingung_ok(h.get("bedingung", "")):
			return h.zeile
	return ""


## Bedingung einer Hinweiszeile aus dem Skript: „nur <Schalter>“ oder „ohne <Schalter>“ (auch HAT_<Gegenstand>)
## (tools/spieldaten.py lässt nichts anderes durch).
func _bedingung_ok(text: String) -> bool:
	if text.begins_with("nur "):
		return _gilt(text.trim_prefix("nur "))
	if text.begins_with("ohne "):
		return not _gilt(text.trim_prefix("ohne "))
	return true


## Schalter, oder „HAT_<Gegenstand-ID>“: Max hat den Gegenstand im Inventar (R5-P-16).
func _gilt(name: String) -> bool:
	if name.begins_with("HAT_"):
		return I.is_item_in_inventory(
			Bauplan.gegenstand_script_name(name.trim_prefix("HAT_").to_lower())
		)
	return Zustand.ist(name)


func _schritte() -> Array:
	return Bauplan.hinweise.get(Zustand.abschnitt, {}).get("schritte", [])


func _schritt(schritt: String) -> Dictionary:
	for s in _schritte():
		if s.schritt == schritt:
			return s
	return {}


func _nichts_offen_zeile() -> String:
	if Zustand.abschnitt == "finale" and int(Zustand.wert("ZWISCHENSPIEL", 0)) > 0:
		return _sonderzeile("zwischenspiel")  # ZS1_HINT_PIX_0010: Tasche packen, Knopf drehen
	return _sonderzeile("nichts_offen")


## Sonderzeile der Hinweis-Datei (nichts_offen, wartezeile). Fehlt sie im Abschnitt, gilt die
## des Prologs (Welt 1 hat seit G9 eine eigene, W1_HINT_PIX_9995).
func _sonderzeile(art: String) -> String:
	var z: String = Bauplan.hinweise.get(Zustand.abschnitt, {}).get("sonderzeilen", {}).get(art, "")
	if z.is_empty():
		z = Bauplan.hinweise.get("prolog", {}).get("sonderzeilen", {}).get(art, "")
	return z
