# GdUnit4: Regeln der Testbild-Balken (Welt 4, Rätsel 1) ohne Oberfläche.
extends GdUnitTestSuite


func test_grau_ist_von_hell_nach_dunkel_geordnet() -> void:
	for i in CQTestbildBalken.GRAU.size() - 1:
		assert_float(CQTestbildBalken.GRAU[i]).is_greater(CQTestbildBalken.GRAU[i + 1])


func test_start_ist_durcheinander_und_ohne_treffer() -> void:
	var b := CQTestbildBalken.new()
	assert_int(b.anzahl()).is_equal(7)
	assert_bool(b.fertig()).is_false()
	for i in b.anzahl():
		assert_int(CQTestbildBalken.START[i]).is_not_equal(i)


func test_start_ist_eine_permutation() -> void:
	var sortiert := CQTestbildBalken.START.duplicate()
	sortiert.sort()
	assert_array(sortiert).contains_exactly([0, 1, 2, 3, 4, 5, 6])


func test_tauschen_vertauscht_zwei_plaetze() -> void:
	var b := CQTestbildBalken.new([2, 0, 1])
	b.tauschen(0, 2)
	assert_array(b.reihe).contains_exactly([1, 0, 2])


func test_tauschen_veraendert_den_startwert_nicht() -> void:
	var b := CQTestbildBalken.new()
	b.tauschen(0, 1)
	assert_array(CQTestbildBalken.START).contains_exactly([4, 0, 6, 1, 5, 2, 3])


func test_ungueltiges_tauschen_wird_ignoriert() -> void:
	var b := CQTestbildBalken.new()
	var vorher := b.reihe.duplicate()
	b.tauschen(2, 2)
	b.tauschen(-1, 2)
	b.tauschen(0, 7)
	assert_array(b.reihe).contains_exactly(vorher)


func test_grau_folgt_dem_balken_auf_dem_platz() -> void:
	var b := CQTestbildBalken.new()
	assert_float(b.grau(0)).is_equal(CQTestbildBalken.GRAU[4])
	b.tauschen(0, 1)
	assert_float(b.grau(0)).is_equal(CQTestbildBalken.GRAU[0])


func test_fertig_wenn_sortiert() -> void:
	assert_bool(CQTestbildBalken.new([0, 1, 2, 3, 4, 5, 6]).fertig()).is_true()
	assert_bool(CQTestbildBalken.new([1, 0, 2, 3, 4, 5, 6]).fertig()).is_false()


func test_loesen_sortiert_alles() -> void:
	var b := CQTestbildBalken.new()
	b.loesen()
	assert_bool(b.fertig()).is_true()
	for i in b.anzahl() - 1:
		assert_float(b.grau(i)).is_greater(b.grau(i + 1))


func test_hoechstens_sechs_tauschungen_genuegen() -> void:
	# Eine Permutation aus sieben Plätzen ist mit höchstens sechs Tauschen sortiert.
	var b := CQTestbildBalken.new()
	var tausche := 0
	for i in b.anzahl():
		var j := b.reihe.find(i)
		if j != i:
			b.tauschen(i, j)
			tausche += 1
	assert_bool(b.fertig()).is_true()
	assert_int(tausche).is_less_equal(6)
