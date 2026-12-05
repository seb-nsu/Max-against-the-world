# GdUnit4 (Codex-Review 05.12.2026): Spielstände sicher schreiben und neuere Versionen ablehnen.
extends GdUnitTestSuite

const ORDNER := "user://tests_spielstand_datei/"
var _alt_ordner := ""


func before_test() -> void:
	_alt_ordner = CQSaveLoad.ordner
	CQSaveLoad.ordner = ORDNER
	DirAccess.make_dir_recursive_absolute(ORDNER)


func after_test() -> void:
	for datei in DirAccess.get_files_at(ORDNER):
		DirAccess.remove_absolute(ORDNER + datei)
	DirAccess.remove_absolute(ORDNER)
	CQSaveLoad.ordner = _alt_ordner


func test_schreiben_ersetzt_und_laesst_keine_nachbardatei() -> void:
	var pfad := ORDNER + "probe.json"
	assert_bool(CQSaveLoad.datei_schreiben(pfad, "alt")).is_true()
	assert_bool(CQSaveLoad.datei_schreiben(pfad, "neu")).is_true()
	assert_str(FileAccess.get_file_as_string(pfad)).is_equal("neu")
	assert_bool(FileAccess.file_exists(pfad + ".neu")).is_false()


func test_fehlgeschlagenes_schreiben_behaelt_den_alten_stand() -> void:
	var pfad := ORDNER + "probe.json"
	assert_bool(CQSaveLoad.datei_schreiben(pfad, "alt")).is_true()
	# Ziel in einem Ordner, den es nicht gibt: die Nachbardatei lässt sich nicht anlegen
	assert_bool(CQSaveLoad.datei_schreiben(ORDNER + "fehlt/probe.json", "neu")).is_false()
	assert_str(FileAccess.get_file_as_string(pfad)).is_equal("alt")


func test_neuere_version_wird_nicht_geladen() -> void:
	var sl := CQSaveLoad.new()
	var text := JSON.stringify({version = CQSaveLoad.VERSION + 1, popochiu = {}})
	assert_bool(CQSaveLoad.datei_schreiben(CQSaveLoad.platz_pfad(1), text)).is_true()
	assert_dict(sl.datei_lesen(1)).is_empty()


func test_nutzinhalt_muss_ein_woerterbuch_sein() -> void:
	var sl := CQSaveLoad.new()
	var text := JSON.stringify({version = CQSaveLoad.VERSION, popochiu = "kaputt"})
	assert_bool(CQSaveLoad.datei_schreiben(CQSaveLoad.platz_pfad(1), text)).is_true()
	assert_dict(sl.datei_lesen(1)).is_empty()
