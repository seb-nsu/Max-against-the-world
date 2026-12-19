# GdUnit4: Demo-Ende (Prüffund 1440, 19.12.2026). Die Abschlussseite erscheint einmal, mit
# Wunschlisten- und Hauptmenü-Knopf; ohne Feature-Tag ist die Demo aus.
extends GdUnitTestSuite


func after_test() -> void:
	CQDemo.erzwungen = false


func test_ohne_feature_tag_aus() -> void:
	assert_bool(CQDemo.aktiv()).is_false()


func test_erzwungen_an() -> void:
	CQDemo.erzwungen = true
	assert_bool(CQDemo.aktiv()).is_true()


func test_abschlussseite_einmal_mit_zwei_knoepfen() -> void:
	var eltern: Node = auto_free(Node.new())
	add_child(eltern)
	var ebene := CQDemo.ende_zeigen(eltern)
	assert_object(ebene).is_not_null()
	assert_object(ebene.find_child("Wunschliste", true, false)).is_not_null()
	assert_object(ebene.find_child("Hauptmenue", true, false)).is_not_null()
	assert_object(CQDemo.ende_zeigen(eltern)).is_same(ebene)
	assert_int(eltern.get_child_count()).is_equal(1)
