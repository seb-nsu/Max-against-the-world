# GdUnit4: Beine laufen so schnell, wie sich die Figur bewegt (CQFigur._bein_faktor, AP-03).
# Ergänzt am 29.12.2026, weil die Mutationsprobe (tools/mutanten.py, M3) zeigte, dass keine Prüfung die
# Grenzen BEINE_MIN und BEINE_MAX schützt. Fällt die Grenze weg, rutschen Füße oder der Gang verzerrt sich.
extends GdUnitTestSuite


## Figur mit einem Gang von schritt_px je Zyklus und der Zyklusdauer dauer (Sekunden), nicht im Baum.
func _figur(schritt_px: float, dauer: float, gang := "walk") -> CQFigur:
	var f: CQFigur = auto_free(CQFigur.new())
	var ap := AnimationPlayer.new()
	ap.name = "AnimationPlayer"
	f.add_child(ap)
	var a := Animation.new()
	a.length = dauer
	a.set_meta("schritt_px", schritt_px)
	var lib := AnimationLibrary.new()
	lib.add_animation(gang, a)
	ap.add_animation_library("", lib)
	return f


func test_natuerliches_tempo_aus_schrittweite_und_dauer() -> void:
	var f := _figur(32.0, 0.4)
	assert_float(f.gang_tempo_natuerlich("walk")).is_equal_approx(80.0, 0.001)
	f.scale = Vector2(0.5, 0.5)
	assert_float(f.gang_tempo_natuerlich("walk")).is_equal_approx(40.0, 0.001)


func test_passendes_tempo_ergibt_faktor_eins() -> void:
	var f := _figur(32.0, 0.4)
	assert_float(f._bein_faktor("walk", 80.0)).is_equal_approx(1.0, 0.001)
	assert_float(f._bein_faktor("walk", 100.0)).is_equal_approx(1.25, 0.001)


func test_faktor_bleibt_in_den_grenzen() -> void:
	var f := _figur(32.0, 0.4)
	assert_float(f._bein_faktor("walk", 1.0)).is_equal_approx(CQFigur.BEINE_MIN, 0.001)
	assert_float(f._bein_faktor("walk", 10000.0)).is_equal_approx(CQFigur.BEINE_MAX, 0.001)


func test_treppe_darf_schneller_treten() -> void:
	var f := _figur(34.0, 0.5, "treppe_hoch")
	assert_float(f._bein_faktor("treppe_hoch", 10000.0)).is_equal_approx(
		CQFigur.BEINE_MAX_TREPPE, 0.001
	)


func test_ohne_schrittweite_gilt_das_gespeicherte_tempo() -> void:
	var f: CQFigur = auto_free(CQFigur.new())
	f.set_meta("gang_tempo", 0.8)
	assert_float(f._bein_faktor("walk", 110.0)).is_equal_approx(0.8, 0.001)
