# GdUnit4-Beispieltest (04.12.2026): Regeln von Archimedes' Hebel ohne Oberfläche.
# Läuft im Editor (Reiter GdUnit) oder per Kommandozeile, siehe docs/entwicklerwerkzeuge.md.
extends GdUnitTestSuite

const GEWICHTE := {"pixel": 9, "amphore": 3, "stein": 5}


func test_pixel_allein_trifft_bei_jedem_winkel() -> void:
	for stufe in CQHebel.WINKEL.size():
		var hebel := CQHebel.new(GEWICHTE, ["pixel"], stufe)
		assert_str(hebel.ergebnis()).is_equal("treffer")


func test_zu_leicht_und_zu_schwer() -> void:
	assert_str(CQHebel.new(GEWICHTE, ["amphore"]).ergebnis()).is_equal("leicht")
	assert_str(CQHebel.new(GEWICHTE, ["pixel", "stein"]).ergebnis()).is_equal("schwer")


func test_winkel_verschiebt_die_kraft() -> void:
	var flach := CQHebel.new(GEWICHTE, ["stein", "amphore"], 0)
	var steil := CQHebel.new(GEWICHTE, ["stein", "amphore"], 2)
	assert_int(flach.kraft()).is_equal(7)
	assert_int(steil.kraft()).is_equal(9)
	assert_str(flach.ergebnis()).is_equal("leicht")
	assert_str(steil.ergebnis()).is_equal("treffer")


func test_unbekannte_gegenstaende_wiegen_nichts() -> void:
	assert_int(CQHebel.new(GEWICHTE, ["gibt_es_nicht"]).gewicht()).is_equal(0)
