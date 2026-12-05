# GdUnit4: Regeln des Zombie-Tanzes (Welt 4, Rätsel 5) ohne Oberfläche.
extends GdUnitTestSuite


func _tanz() -> CQZombieTanz:
	return CQZombieTanz.new()


## Zeit mitten zwischen zwei Schlägen (gegen den Takt) bzw. genau auf dem Schlag
func _gegen(t: CQZombieTanz, nr: int) -> float:
	return (nr + 0.5) * t.abstand


func _takt(t: CQZombieTanz, nr: int) -> float:
	return nr * t.abstand


func test_abstand_folgt_dem_tempo() -> void:
	assert_float(_tanz().abstand).is_equal_approx(60.0 / CQZombieTanz.BPM, 0.0001)


func test_phase_und_gegentakt_fenster() -> void:
	var t := _tanz()
	assert_float(t.phase(0.0)).is_equal_approx(0.0, 0.0001)
	assert_float(t.phase(t.abstand * 2.5)).is_equal_approx(0.5, 0.0001)
	assert_bool(t.ist_gegen(_gegen(t, 3))).is_true()
	assert_bool(t.ist_gegen(_takt(t, 3))).is_false()
	# Rand des Fensters zählt noch, knapp davor nicht
	assert_bool(t.ist_gegen((3.0 + 0.25) * t.abstand)).is_true()
	assert_bool(t.ist_gegen((3.0 + 0.24) * t.abstand)).is_false()


func test_schritt_gegen_den_takt_gibt_einen_punkt() -> void:
	var t := _tanz()
	assert_str(t.schritt(_gegen(t, 0))).is_equal("gegen")
	assert_int(t.punkte).is_equal(1)
	assert_int(t.gegen).is_equal(1)


func test_schritt_im_takt_nimmt_einen_punkt_nie_unter_null() -> void:
	var t := _tanz()
	assert_str(t.schritt(_takt(t, 0))).is_equal("takt")
	assert_int(t.punkte).is_equal(0)
	t.schritt(_gegen(t, 1))
	t.schritt(_gegen(t, 2))
	assert_str(t.schritt(_takt(t, 3))).is_equal("takt")
	assert_int(t.punkte).is_equal(1)
	assert_int(t.im_takt).is_equal(2)


func test_zweiter_schritt_im_selben_schlagabstand_zaehlt_nicht() -> void:
	var t := _tanz()
	assert_str(t.schritt(_gegen(t, 4))).is_equal("gegen")
	assert_str(t.schritt(_gegen(t, 4) + 0.01)).is_equal("doppelt")
	assert_int(t.punkte).is_equal(1)


func test_wildes_klicken_bringt_nichts() -> void:
	var t := _tanz()
	var zeit := 0.0
	while zeit < 2.0:
		t.schritt(zeit)
		zeit += 0.01
	assert_int(t.punkte).is_less(CQZombieTanz.ZIEL)


func test_ziel_nach_acht_gegenschritten() -> void:
	var t := _tanz()
	for nr in CQZombieTanz.ZIEL - 1:
		t.schritt(_gegen(t, nr))
	assert_bool(t.fertig()).is_false()
	t.schritt(_gegen(t, CQZombieTanz.ZIEL - 1))
	assert_bool(t.fertig()).is_true()
	assert_str(t.schritt(_gegen(t, CQZombieTanz.ZIEL))).is_equal("vorbei")
	assert_int(t.punkte).is_equal(CQZombieTanz.ZIEL)


func test_ziel_ist_in_der_runde_erreichbar() -> void:
	# Mit einem Gegenschritt je Schlag reicht die Runde für das Ziel mit Luft.
	assert_int(CQZombieTanz.SCHLAEGE).is_greater(CQZombieTanz.ZIEL)


func test_nach_rundenende_und_vor_dem_start_zaehlt_nichts() -> void:
	var t := _tanz()
	assert_bool(t.vorbei(t.dauer())).is_true()
	assert_str(t.schritt(t.dauer() + 0.1)).is_equal("vorbei")
	assert_str(t.schritt(-0.5)).is_equal("vorbei")
	assert_int(t.punkte).is_equal(0)


func test_dauer_ist_schlaege_mal_abstand() -> void:
	var t := _tanz()
	assert_float(t.dauer()).is_equal_approx(CQZombieTanz.SCHLAEGE * t.abstand, 0.0001)
