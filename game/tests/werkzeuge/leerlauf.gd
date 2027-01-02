extends Node
## Leerlauf-Messer für den Klick-Durchspieltest (`tools/klick_durchspiel.py --leerlauf`): druckt jede Stelle einer
## Szene, an der länger als GRENZE Sekunden (Spielzeit) niemand spricht. Spalten: Dauer, davon ohne sichtbare
## Bewegung einer Figur, Raum, Zeile davor, Zeile danach, was sich bewegt hat.
## So fielen am 30.12.2026 die 7 Sekunden nach der XXL-Ziege und die 14 beim Abführen der Hyäne auf.
## Minispiele, Reisetasche und Abspann stehen mit in der Liste; Effekte ohne Figur zählen als „ohne Bewegung“.

const GRENZE := 2.5

var _zeit := 0.0
var _still := 0.0
var _davor := "-"
var _tut := {}
var _links := INF


func _process(delta: float) -> void:
	var s: Node = get_node("/root/Spiel")
	var raum: Node = get_node("/root/R").current
	if not is_instance_valid(raum) or s.testmodus or get_tree().paused:
		return
	var letzte: String = s.protokoll[-1] if not s.protokoll.is_empty() else "-"
	var redet: bool = s.spricht != "" or is_instance_valid(s.minispiel) or _erzaehler(s)
	var figuren: Array = raum.get_characters()
	redet = redet or figuren.any(func(c): return c.is_talking)
	if s.in_szene > 0 and not redet:
		_messen(delta, raum, figuren)
		return
	if _zeit > GRENZE:
		var danach := letzte if redet else "(frei)"
		print(
			(
				"LEERLAUF\t%.1f\t%.1f\t%s\t%s\t%s\t%s"
				% [_zeit, _still, raum.script_name, _davor, danach, _tut]
			)
		)
	_zeit = 0.0
	_still = 0.0
	_tut = {}
	_davor = letzte


func _messen(delta: float, raum: Node, figuren: Array) -> void:
	_zeit += delta
	var links: float = (
		(raum.get_viewport().get_canvas_transform().affine_inverse() * Vector2.ZERO).x
	)
	var bewegt := absf(links - _links) > 0.5  # Kameraschwenk
	_links = links
	var blende: Node = get_node("/root/T").tl
	if is_instance_valid(blende) and blende.visible:
		bewegt = _merken("Blende", delta)
	for c: Node2D in figuren:
		if (
			not c.visible
			or c.global_position.x < links - 70.0
			or c.global_position.x > links + 710.0
		):
			continue
		if c.is_moving or (c.has_method("laeuft_gerade") and c.laeuft_gerade()):
			bewegt = _merken("%s geht" % c.script_name, delta)
		elif c.get("geste_laeuft") == true and c.get("geste_gehalten") != true:
			var ap := c.get_node("AnimationPlayer") as AnimationPlayer
			bewegt = _merken("%s %s" % [c.script_name, ap.current_animation], delta)
	if not bewegt:
		_still += delta


func _merken(was: String, delta: float) -> bool:
	_tut[was] = snappedf(float(_tut.get(was, 0.0)) + delta, 0.01)
	return true


## Erzählzeilen und Text über einem Bild: Spiel.text_ueber_bild() legt dafür eine Ebene 60 an
func _erzaehler(s: Node) -> bool:
	return (s.get_children() + get_tree().root.get_children()).any(
		func(n): return n is CanvasLayer and n.layer == 60
	)
