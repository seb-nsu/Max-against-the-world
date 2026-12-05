# GdUnit4: Regeln des Rede-Ringens (Welt 2) ohne Oberfläche.
extends GdUnitTestSuite

## Linie → passende Konter; Konter 1 passt auf Linie 1 und 2, 2 auf 3, 3 auf 4 und 5
const PASSEND := {1: [1], 2: [1], 3: [2], 4: [3], 5: [3]}


func _ringen(konter := [1, 2, 3]) -> CQRedeRingen:
	return CQRedeRingen.new(konter, PASSEND)


func test_start_auf_linie_eins_nicht_gewonnen() -> void:
	var r := _ringen()
	assert_int(r.linie).is_equal(1)
	assert_bool(r.gewonnen()).is_false()


func test_treffer_schiebt_eine_linie_nach_rechts() -> void:
	var r := _ringen()
	assert_bool(r.kontern(1)).is_true()
	assert_int(r.linie).is_equal(2)
	assert_int(r.treffer).is_equal(1)


func test_fuenf_treffer_gewinnen_ueber_die_mauer() -> void:
	var r := _ringen()
	for k in [1, 1, 2, 3, 3]:
		assert_bool(r.kontern(k)).is_true()
	assert_int(r.linie).is_equal(CQRedeRingen.LINIEN + 1)
	assert_bool(r.gewonnen()).is_true()
	assert_int(r.fehler).is_equal(0)


func test_nach_dem_sieg_zaehlt_jeder_konter_als_treffer() -> void:
	var r := _ringen()
	for k in [1, 1, 2, 3, 3]:
		r.kontern(k)
	assert_bool(r.kontern(2)).is_true()
	assert_int(r.linie).is_equal(CQRedeRingen.LINIEN + 1)
	assert_int(r.fehler).is_equal(0)


func test_falscher_konter_kostet_eine_linie_und_wird_gesperrt() -> void:
	var r := _ringen()
	r.kontern(1)
	r.kontern(1)  # jetzt Linie 3, dort passt nur Konter 2
	assert_bool(r.kontern(3)).is_false()
	assert_int(r.linie).is_equal(2)
	assert_int(r.fehler).is_equal(1)
	assert_array(r.gesperrt[3]).contains_exactly([3])


func test_nie_hinter_linie_eins() -> void:
	var r := _ringen()
	assert_bool(r.kontern(2)).is_false()
	assert_int(r.linie).is_equal(1)
	assert_bool(r.kontern(3)).is_false()
	assert_int(r.linie).is_equal(1)
	assert_int(r.fehler).is_equal(2)


func test_sperre_gilt_nur_fuer_die_linie_der_beleidigung() -> void:
	var r := _ringen()
	r.kontern(2)  # daneben auf Linie 1, Konter 2 dort gesperrt
	assert_bool(r.ist_gesperrt(2)).is_true()
	assert_bool(r.ist_gesperrt(1)).is_false()
	r.kontern(1)  # Linie 2: Konter 2 war dort nicht gesperrt
	assert_int(r.linie).is_equal(2)
	assert_bool(r.ist_gesperrt(2)).is_false()


func test_angebot_blendet_gesperrte_aus() -> void:
	var r := _ringen()
	r.kontern(2)
	assert_array(r.angebot()).contains_exactly([1, 3])


func test_angebot_gibt_alles_frei_wenn_nichts_mehr_waehlbar_ist() -> void:
	# Der passende Konter 1 fehlt; nach zwei Fehlversuchen ist nichts mehr frei.
	var r := _ringen([2, 3])
	r.kontern(2)
	r.kontern(3)
	assert_bool(r.ist_gesperrt(2)).is_true()
	assert_bool(r.ist_gesperrt(3)).is_true()
	assert_array(r.angebot()).contains_exactly([2, 3])
	assert_bool(r.ist_gesperrt(2)).is_false()


func test_konter_verbrauchen_sich_nicht() -> void:
	var r := _ringen()
	r.kontern(1)
	r.kontern(1)
	assert_array(r.konter).contains_exactly([1, 2, 3])
	assert_array(r.angebot()).contains_exactly([1, 2, 3])


func test_eingabe_wird_kopiert() -> void:
	var gesammelt := [1, 2]
	var r := CQRedeRingen.new(gesammelt, PASSEND)
	gesammelt.append(3)
	assert_array(r.konter).contains_exactly([1, 2])
