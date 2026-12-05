# GdUnit4: Spielstände alter Versionen umwandeln und Vektoren JSON-fest machen (CQSaveLoad).
extends GdUnitTestSuite


func _stand(version: int, schalter: Dictionary) -> Dictionary:
	return {
		version = version,
		aufloesung_hoehe = 270.0,
		popochiu = {globals = {custom_data = {schalter = schalter}}},
	}


func _schalter(d: Dictionary) -> Dictionary:
	return d.popochiu.globals.custom_data.schalter


func test_alte_schalter_bekommen_ihr_praefix() -> void:
	var d := CQSaveLoad.umwandeln(_stand(2, {"MUTTI_AUS": true, "KEKSE_DABEI": false}))
	assert_bool(_schalter(d).has("W3_MUTTI_AUS")).is_true()
	assert_bool(_schalter(d).has("FI_KEKSE_DABEI")).is_true()
	assert_bool(_schalter(d).has("MUTTI_AUS")).is_false()
	assert_bool(_schalter(d)["W3_MUTTI_AUS"]).is_true()
	assert_int(d.version).is_equal(CQSaveLoad.VERSION)


func test_unbekannte_schalter_bleiben_unveraendert() -> void:
	var d := CQSaveLoad.umwandeln(_stand(2, {"ETWAS_ANDERES": true}))
	assert_bool(_schalter(d)["ETWAS_ANDERES"]).is_true()


func test_aktuelle_version_wird_nicht_umbenannt() -> void:
	var d := CQSaveLoad.umwandeln(_stand(CQSaveLoad.VERSION, {"MUTTI_AUS": true}))
	assert_bool(_schalter(d).has("MUTTI_AUS")).is_true()
	assert_bool(_schalter(d).has("W3_MUTTI_AUS")).is_false()


func test_alter_und_neuer_name_zusammen_behalten_einen_gesetzten_schalter() -> void:
	var d := CQSaveLoad.umwandeln(_stand(2, {"MUTTI_AUS": true, "W3_MUTTI_AUS": false}))
	assert_bool(_schalter(d)["W3_MUTTI_AUS"]).is_true()


func test_stand_ohne_schalter_bricht_nicht() -> void:
	var d := CQSaveLoad.umwandeln({version = 1, popochiu = {}})
	assert_int(d.version).is_equal(CQSaveLoad.VERSION)


func test_alte_aufloesung_wird_umgerechnet() -> void:
	var hoehe := float(ProjectSettings.get_setting("display/window/size/viewport_height", 270))
	var f := hoehe / 270.0
	var d := (
		CQSaveLoad
		. umwandeln(
			{
				version = CQSaveLoad.VERSION,
				aufloesung_hoehe = 270.0,
				popochiu = {figur = {x = 10.0, y = 20.0}, punkt = {__v2 = [4.0, 8.0]}},
			}
		)
	)
	assert_float(d.popochiu.figur.x).is_equal_approx(10.0 * f, 0.001)
	assert_float(d.popochiu.figur.y).is_equal_approx(20.0 * f, 0.001)
	assert_float(d.popochiu.punkt.__v2[0]).is_equal_approx(4.0 * f, 0.001)
	assert_float(d.aufloesung_hoehe).is_equal_approx(hoehe, 0.001)


func test_vektoren_ueberleben_json() -> void:
	var original := {
		punkt = Vector2(3, 4),
		flaeche = PackedVector2Array([Vector2(0, 0), Vector2(5, 6)]),
		liste = [Vector2(1, 2)],
	}
	var text := JSON.stringify(CQSaveLoad.json_fest(original))
	var zurueck: Dictionary = CQSaveLoad.aus_json(JSON.parse_string(text))
	assert_vector(zurueck.punkt).is_equal(Vector2(3, 4))
	assert_array(zurueck.flaeche).contains_exactly([Vector2(0, 0), Vector2(5, 6)])
	assert_vector(zurueck.liste[0]).is_equal(Vector2(1, 2))


func test_platznamen() -> void:
	assert_str(CQSaveLoad.platz_name(1)).is_equal("manuell_01")
	assert_str(CQSaveLoad.platz_name(CQSaveLoad.SCHNELL)).is_equal("schnell")
	assert_str(CQSaveLoad.platz_name(CQSaveLoad.AUTO[1])).is_equal("auto_2")
