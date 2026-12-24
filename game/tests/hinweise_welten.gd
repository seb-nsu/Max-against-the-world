extends SceneTree
## Headless-Test der Hilfe-Pfote über zwei Welten, bedient wie im Spiel: Klick auf die Pfote in
## der Leiste. Dazu die Hinweis-Lücken: letzter Schritt von Rätsel 4 in Welt 4, die zwei Wege von
## Rätsel 10 in Welt 1, die zwei Fassungen im Finale (Schritt B). Die Rätselnummern wiederholen sich von Welt zu Welt (R1 gibt es in Welt 2 und in
## Welt 4). Wer in einer Welt alle drei Stufen geholt hat, muss in der nächsten wieder bei
## Stufe 1 anfangen und darf nicht sofort die Komplettlösung hören.
##
## Aufruf: godot --headless --path game -s res://tests/hinweise_welten.gd

const STARTRAUM := "res://game/rooms/wohnzimmer/room_wohnzimmer.tscn"

var fehler: Array[String] = []
var _pruefungen := 0


func _initialize() -> void:
	_lauf.call_deferred()


func _lauf() -> void:
	await process_frame
	_spiel().testmodus = true
	CQSaveLoad.ordner = "user://test_saves/%d/" % OS.get_process_id()
	change_scene_to_file(STARTRAUM)
	await _warte_bis(func(): return _e().in_room, 15.0)
	await _durchlauf()
	print("")
	print("Prüfungen: %d, Fehler: %d" % [_pruefungen, fehler.size()])
	for f in fehler:
		print("  FEHLER: ", f)
	if is_instance_valid(current_scene):
		current_scene.queue_free()
	for i in 3:
		await process_frame
	quit(0 if fehler.is_empty() else 1)


func _durchlauf() -> void:
	var S = _spiel()
	var Z = _zustand()
	var H = root.get_node("Hinweise")
	for sn in ["Notizbuch", "Thunfischdose", "Kochloeffel"]:
		await S.geben(sn)

	# Welt 2, Ankunft: R1 (Fähre) ist offen. Drei Klicks auf die Pfote, dazwischen vergeht Zeit.
	S.welt_beginnen("welt-2")
	await _warte_auf_raum("nil_delta")
	await _warte_bis(func(): return _gesagt("W2_NIL_PIX_0120"), 10.0)
	_pruefe(H.schritt_waehlen() == "R1", "Welt 2: R1 ist der offene Schritt")
	await _pfote()
	_pruefe(_gesagt("W2_HINT_PIX_0110") and H.stufe("R1") == 1, "Welt 2, erster Klick: Stufe 1")
	Z.spielzeit += 100.0
	await _pfote()
	Z.spielzeit += 100.0
	await _pfote()
	_pruefe(_gesagt("W2_HINT_PIX_0130") and H.stufe("R1") == 3, "Welt 2, dritter Klick: Stufe 3")
	_pruefe(int(Z.stufe3_zaehler.get("welt-2", 0)) == 1, "Welt 2: eine Stufe 3 gezählt")
	# GD-W2-11: Vor den Sandalen (R3b) nennt die Pfote beim Öl keine Sandalen.
	var r4: Dictionary = H._schritt("R4")
	_pruefe(
		H._zeile(r4, 1) == "W2_HINT_PIX_0415" and H._zeile(r4, 3) == "W2_HINT_PIX_0435",
		"Welt 2, Öl vor den Sandalen: Stufe 1 und 3 ohne Sandalen"
	)
	Z.setze("W2_R03_B_GELOEST")
	_pruefe(
		H._zeile(r4, 1) == "W2_HINT_PIX_0410" and H._zeile(r4, 3) == "W2_HINT_PIX_0430",
		"Welt 2, Öl mit Sandalen: Stufe 1 und 3 wie bisher"
	)
	Z.setze("W2_R03_B_GELOEST", false)
	# R5-W3-18: Ist die Energiezelle kalt, sagt die Pfote „nimm sie“ statt der Kühlwege.
	var abschnitt_vorher: String = Z.abschnitt
	Z.abschnitt = "welt-3"
	var r11: Dictionary = H._schritt("R11")
	_pruefe(
		H._zeile(r11, 2) == "W3_HINT_PIX_1220", "Welt 3, heiße Zelle: Stufe 2 nennt die Kühlwege"
	)
	Z.setze("W3_ZELLE_KALT")
	_pruefe(
		(
			H._zeile(r11, 1) == "W3_HINT_PIX_1215"
			and H._zeile(r11, 2) == "W3_HINT_PIX_1225"
			and H._zeile(r11, 3) == "W3_HINT_PIX_1235"
		),
		"Welt 3, kalte Zelle: Stufen 1 bis 3 „nimm sie“"
	)
	Z.setze("W3_ZELLE_KALT", false)
	# R5-W3-10: Kalle und seine Tabelle erst nennen, wenn der Spieler davon weiß
	var r13: Dictionary = H._schritt("R13")
	_pruefe(
		H._zeile(r13, 1) == "W3_HINT_PIX_1415",
		"Welt 3, R13 ohne Wissen um die Tabelle: Stufe 1 stellt Kalle vor"
	)
	Z.setze("W3_TABELLE_BEKANNT")
	_pruefe(
		H._zeile(r13, 1) == "W3_HINT_PIX_1410",
		"Welt 3, R13 mit Wissen um die Tabelle: Stufe 1 wie bisher"
	)
	Z.setze("W3_TABELLE_BEKANNT", false)
	# GD-W1-11, R5-W1-03, GD-W1-12: Trollbrücke, Stufe 1 je nach Stand
	Z.abschnitt = "welt-1"
	var paare := [
		["R3", "W1_ERSTE_ZIEGE", "W1_HINT_PIX_0310", "W1_HINT_PIX_0315"],
		["R4a", "W1_SATZUNG_GELESEN", "W1_HINT_PIX_0411", "W1_HINT_PIX_0414"],
		["R4b", "W1_SATZUNG_VORGELESEN", "W1_HINT_PIX_0415", "W1_HINT_PIX_0412"]
	]
	for p in paare:
		var d: Dictionary = H._schritt(p[0])
		var ohne: String = H._zeile(d, 1)
		Z.setze(p[1])
		var mit: String = H._zeile(d, 1)
		Z.setze(p[1], false)
		_pruefe(ohne == p[2] and mit == p[3], "Welt 1, %s Stufe 1: %s / %s" % [p[0], ohne, mit])
	var r6a: Dictionary = H._schritt("R6a")
	var vor_rezept: String = H._zeile(r6a, 1)
	Z.setze("W1_REZEPT_BEKANNT")
	_pruefe(
		vor_rezept == "W1_HINT_PIX_0614" and H._zeile(r6a, 1) == "W1_HINT_PIX_0611",
		"Welt 1, R6a Stufe 1: Zutaten erst nach dem Rezept (R5-W1-03)"
	)
	Z.setze("W1_REZEPT_BEKANNT", false)
	# R5-P-16: Kleiderbügel schon in der Tasche, dann kein Schrank
	Z.abschnitt = "prolog"
	var p2: Dictionary = H._schritt("P2")
	var ohne_buegel := [H._zeile(p2, 2), H._zeile(p2, 3)]
	await S.geben("Drahtkleiderbuegel")
	var mit_buegel := [H._zeile(p2, 2), H._zeile(p2, 3)]
	await S.abgeben("Drahtkleiderbuegel")
	_pruefe(
		(
			ohne_buegel == ["P0_HINT_PIX_0220", "P0_HINT_PIX_0230"]
			and mit_buegel == ["P0_HINT_PIX_0225", "P0_HINT_PIX_0235"]
		),
		"Prolog P2: Stufe 2 und 3 kennen den Bügel in der Tasche %s %s" % [ohne_buegel, mit_buegel]
	)
	Z.abschnitt = "welt-1"
	var w1 := load("res://skripte/welt_1.gd")
	# GD-W1-06: Regeln in Kurzform und gefundene Passwort-Teile auf Seite 2
	var nb := load("res://oberflaeche/notizbuch.gd")
	Z.nahansichten.append("maerchen_satzung")
	Z.setze("W1_PASSWORT_MO")
	var seite_2: Array = nb.regeln()
	_pruefe(
		(
			"·UI_NB_SATZUNG_1" in seite_2
			and "UI_NB_PASSWORT" in seite_2
			and "·UI_NB_PW_MO" in seite_2
			and not "·UI_NB_PW_PUDDI" in seite_2
		),
		"Notizbuch Welt 1: Satzung und Passwort-Teil Mo %s" % [seite_2]
	)
	Z.nahansichten.erase("maerchen_satzung")
	Z.setze("W1_PASSWORT_MO", false)
	_pruefe(
		w1._hinweis_wegweiser() == "W1_HINT_PIX_0020",
		"Welt 1, nichts offen am Anfang: Wegweiser Taverne (R5-W1-02)"
	)
	Z.abschnitt = abschnitt_vorher
	Z.abschnitt = abschnitt_vorher

	# Welt 4, Ankunft: wieder ein R1 (Testbild). Der erste Klick gibt Stufe 1, nicht die Lösung.
	S.welt_beginnen("welt-4")
	await _warte_auf_raum("testbild")
	await _warte_bis(func(): return _gesagt("W4_TEST_PIX_0140"), 10.0)
	_pruefe(H.schritt_waehlen() == "R1", "Welt 4: R1 ist der offene Schritt")
	_pruefe(
		H.stufe("R1") == 0 and H.naechste_stufe_bereit("R1"),
		"Welt 4: R1 beginnt bei Stufe 0, die Pfote leuchtet"
	)
	await _pfote()
	_pruefe(_gesagt("W4_HINT_PIX_0010"), "Welt 4, erster Klick: Stufe 1 (W4_HINT_PIX_0010)")
	_pruefe(not _gesagt("W4_HINT_PIX_0030"), "Welt 4, erster Klick: nicht die Komplettlösung")
	_pruefe(H.stufe("R1") == 1 and H.stufe("R1", "welt-2") == 3, "Stufen je Welt getrennt")
	_pruefe(int(Z.stufe3_zaehler.get("welt-4", 0)) == 0, "Welt 4: keine Stufe 3 gezählt")
	# Optionen „Hinweise ohne Wartezeit“ (ChatGPT-Prüfung 19.12., D1): Stufe 2 sofort, ohne Schalter erst nach 30 s
	_pruefe(not H.naechste_stufe_bereit("R1"), "Welt 4: Stufe 2 wartet ohne Schalter")
	var einst := root.get_node("Einstellungen")
	einst.setze("hinweise_sofort", true)
	_pruefe(H.naechste_stufe_bereit("R1"), "Hinweise ohne Wartezeit: Stufe 2 sofort bereit")
	einst.setze("hinweise_sofort", false)

	# Speichern und Laden behalten die Stufen je Welt; alte Schlüssel ohne Abschnitt verfallen.
	var stand: Dictionary = Z.speichern()
	stand.hinweis_stufe["R1"] = 3
	Z.laden(stand)
	_pruefe(
		H.stufe("R1") == 1 and H.stufe("R1", "welt-2") == 3 and not Z.hinweis_stufe.has("R1"),
		"Laden: Stufen je Welt bleiben, alter Schlüssel „R1“ verfällt"
	)

	# Welt 4, Rätsel 4: Alle vier Alibis sind geprüft, offen ist nur noch der letzte Schritt (der
	# Hyäne die Zeitschrift zeigen). Auch dafür muss Pixel etwas zu sagen haben.
	Z.loese("R1")
	Z.loese("R2")
	# R6-W4-113: direkt nach dem Quiz der Wegweiser zum Zappen, nicht das Alibi des Geiers
	_pruefe(H.schritt_waehlen() == "", "Welt 4 nach R2: kein Schritt (%s)" % H.schritt_waehlen())
	await _pfote()
	_pruefe(_gesagt("W4_HINT_PIX_9990"), "Welt 4 nach R2: Pfote schickt zum Zappen (9990)")
	Z.besucht.append("savanne")
	Z.besucht.append("gluecksrad")
	_pruefe(
		"R4a" in Z.offene_schritte() and "R4d" in Z.offene_schritte(),
		"Welt 4, Savanne besucht: Alibis offen (%s)" % [Z.offene_schritte()]
	)
	for r in ["R3", "R4a", "R4b", "R4c", "R4d"]:
		Z.loese(r)
	_pruefe(
		Z.status("R4") == "offen" and H.schritt_waehlen() == "R4",
		"Welt 4: letzter Schritt von R4 offen und gewählt"
	)
	await _pfote()
	_pruefe(
		_gesagt("W4_HINT_PIX_0700"), "Welt 4, R4 nach den vier Alibis: Stufe 1 (W4_HINT_PIX_0700)"
	)

	# R6-W4-204: Nach R4 zeigt die Pfote auf Sender, die Max noch nicht betreten hat
	Z.loese("R4")
	_pruefe(Z.offene_schritte() == ["R5a", "R11a"], "Welt 4 nach R4: %s" % [Z.offene_schritte()])
	# R6-W4-205: Die Sonnenbrille löst R8, R7 bleibt offen (Pflicht für R13)
	for r in ["R5a", "R5b", "R5", "R6", "R8"]:
		Z.loese(r)
	_pruefe("R7" in Z.offene_schritte(), "Welt 4 nach R8 ohne R7: R7 bleibt offen")

	# Welt 1, Rätsel 10: Offen sind die Wege R10a und R10b, die drei Zeilen stehen beim
	# Sammelschritt R10. Die Pfote muss sie für einen offenen Weg finden.
	Z.abschnitt = "welt-1"
	Z.besucht.append("bergwerk")
	Z.setze("W1_R09_GELOEST")
	Z.notizbuch_ziel = "R10b"
	var offen_w1: bool = Z.status("R10b") == "offen"
	var schritt_w1: String = H.schritt_waehlen()
	var zeilen_w1: Array = H.naechste_zeilen(schritt_w1)
	_pruefe(
		offen_w1 and schritt_w1 == "R10" and zeilen_w1 == ["W1_HINT_PIX_1010"],
		"Welt 1, Weg R10b offen: es gelten die Zeilen von R10 (%s, %s)" % [schritt_w1, zeilen_w1]
	)
	# Nach Weg B ist R10 gelöst; Weg A darf nicht mehr offen sein, sonst bleibt die Pfote auf R10 (R5-W1-01)
	Z.setze("W1_R10_B_GELOEST")
	Z.notizbuch_ziel = ""
	_pruefe(
		Z.geloest("R10") and Z.status("R10a") != "offen" and not ("R10a" in Z.offene_schritte()),
		"Welt 1 nach Weg B: R10a nicht mehr offen (%s)" % [Z.offene_schritte()]
	)
	_pruefe(
		H.schritt_waehlen() not in ["R10", "R10a", "R10b"],
		"Welt 1 nach Weg B: Pfote nicht mehr auf R10 (%s)" % H.schritt_waehlen()
	)
	Z.setze("W1_R10_B_GELOEST", false)

	# Finale, Schritt B: Stufe 2 und 3 gibt es in zwei Fassungen, mit und ohne Modell 08/15.
	Z.abschnitt = "finale"
	Z.setze("FINALE")
	Z.besucht.append("dachboden")
	Z.setze("FI_R01_GELOEST")
	Z.notizbuch_ziel = "F1b"
	var schritt_fi: String = H.schritt_waehlen()
	var stufe_1: Array = H.naechste_zeilen(schritt_fi)
	Z.spielzeit += 100.0
	var stufe_2: Array = H.naechste_zeilen(schritt_fi)
	Z.setze("W3_FREUND_0815")
	Z.spielzeit += 100.0
	var stufe_3: Array = H.naechste_zeilen(schritt_fi)
	Z.abschnitt = "welt-4"
	_pruefe(
		schritt_fi == "F1b" and stufe_1 == ["FI_HINT_PIX_0070"],
		"Finale, Schritt B: Stufe 1 (%s)" % [stufe_1]
	)
	_pruefe(
		stufe_2 == ["FI_HINT_PIX_0090"],
		"Finale, Schritt B ohne Roboter: Stufe 2 nennt den Kochlöffel (%s)" % [stufe_2]
	)
	_pruefe(
		stufe_3 == ["FI_HINT_PIX_0100"],
		"Finale, Schritt B mit Roboter: Stufe 3 nennt Modell 08/15 (%s)" % [stufe_3]
	)
	# R6-FI-19: Nach der roten Taste sind Riegel und Hundekuchen keine offenen Ziele mehr
	Z.abschnitt = "finale"
	Z.loese("F1d")
	_pruefe(
		not "F1a" in Z.offene_schritte() and not "F2" in Z.offene_schritte(),
		"Finale nach F1d: %s" % [Z.offene_schritte()]
	)
	Z.abschnitt = "welt-4"


## Klick auf die Hilfe-Pfote in der Leiste; wartet, bis Pixel ausgeredet hat.
func _pfote() -> void:
	var S = _spiel()
	await _warte_bis(func(): return S.in_szene == 0 and not _e().playing_queue, 10.0)
	var vorher: int = S.protokoll.size()
	S.hud._pfote.pressed.emit()
	await _warte_bis(
		func(): return S.protokoll.size() > vorher and S.in_szene == 0 and not _e().playing_queue,
		5.0
	)
	for i in 3:
		await process_frame


#region Hilfen #####################################################################################
func _pruefe(bedingung: bool, text: String) -> void:
	_pruefungen += 1
	if bedingung:
		print("  ok    ", text)
	else:
		print("  FEHLT ", text)
		fehler.append(text)


func _warte_bis(bed: Callable, max_s: float) -> bool:
	var ende := Time.get_ticks_msec() + int(max_s * 1000)
	while not bed.call():
		if Time.get_ticks_msec() > ende:
			return false
		await process_frame
	return true


func _warte_auf_raum(rid: String) -> void:
	var ok := await _warte_bis(
		func(): return _raum_id() == rid and _e().in_room and _raum().is_current, 15.0
	)
	_pruefe(ok, "Raum %s erreicht" % rid)
	for i in 3:
		await process_frame


func _gesagt(b: String) -> bool:
	return b in _spiel().protokoll


func _sn(id: String) -> String:
	return root.get_node("Bauplan").gegenstand_script_name(id)


func _hat(id: String) -> bool:
	return _i().is_item_in_inventory(_sn(id))


func _spiel():
	return root.get_node("Spiel")


func _zustand():
	return root.get_node("Zustand")


func _e():
	return root.get_node("E")


func C():
	return root.get_node("C")


func _i():
	return root.get_node("I")


func _raum() -> PopochiuRoom:
	return root.get_node("R").current


func _raum_id() -> String:
	var r := _raum()
	return r.raum_id() if is_instance_valid(r) and r.has_method("raum_id") else ""


func _hotspot(id: String) -> PopochiuHotspot:
	for h in _raum().get_hotspots():
		if h.has_method("objekt_id") and h.objekt_id() == id:
			return h
	return _raum().get_hotspot(id.to_pascal_case())
#endregion
