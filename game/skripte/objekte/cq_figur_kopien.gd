class_name CQFigurKopien
extends Node
## Stumme Kopien einer Figur im Raum (Fable-Review R6-W4-109 und 211, 24.12.2026): Der Text spricht von sechs
## Zombies und zwei Wachen, gezeichnet ist je eine Figur. Die Kopien sind keine Figuren (nicht klickbar, kein
## Reden), sondern Bilder aus dem Blatt der Figur. Sie zeigen in jedem Bild dasselbe Bild wie die Figur (tanzen im
## Gleichschritt, frieren mit ihr ein, steigen mit ihr ins Grab), gespiegelt, wenn der Platz es sagt, und stehen
## in der Tiefe des Raums richtig groß (CQRaum.skala_bei).
##
## plaetze: [{pos = Vector2(Fußpunkt), spiegeln = bool, versatz = int}] – versatz verschiebt nur die
## Ruhe-Schleife um so viele Bilder (versetzte Wachen); Gesten laufen gleichzeitig.
## folgt: Animationen, die die Kopien mitmachen (leer: alle). Bei allen anderen (die Wache redet, ein Zombie
## verbeugt sich allein) bleiben sie in ihrer Ruhe-Schleife.
## Liegt unter „Props“ (wie die Deko-Figuren aus dem Layout), damit die Kopien mit Max nach der Fußhöhe sortiert
## werden; unter „Characters“ dürfen nur echte Figuren hängen.

var figur: CQFigur = null
var _kopien: Array[Sprite2D] = []
var _plaetze: Array = []
var _folgt: Array = []
## Diese Kopie macht gerade etwas Eigenes (Zombie, der Max schiebt) und folgt der Figur so lange nicht
var ausgenommen := -1


static func setzen(raum: CQRaum, fig: CQFigur, plaetze: Array, folgt: Array = []) -> CQFigurKopien:
	var knoten_name := "Kopien_" + String(fig.script_name)
	var alt := raum.get_node_or_null("Props/" + knoten_name)
	if alt:
		alt.free()
	if plaetze.is_empty() or not fig.has_node("Sprite2D"):
		return null
	var k := CQFigurKopien.new()
	k.name = knoten_name
	k.figur = fig
	k._plaetze = plaetze
	k._folgt = folgt
	raum.get_node("Props").add_child(k)
	k._anlegen(raum)
	return k


func _anlegen(raum: CQRaum) -> void:
	var sp := figur.get_node("Sprite2D") as Sprite2D
	var halter := get_parent() as Node2D
	for p: Dictionary in _plaetze:
		var knoten := Node2D.new()
		knoten.position = p.pos
		var s := raum.skala_bei(float(p.pos.y))
		knoten.scale = Vector2(s, s)
		var bild := Sprite2D.new()
		bild.texture = sp.texture
		bild.hframes = sp.hframes
		bild.vframes = sp.vframes
		bild.centered = sp.centered
		bild.offset = sp.offset
		bild.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		# Gleiches Material wie die Figur (Atem-Schnitt ohne Atmen), sonst wäre die Kopie heller getönt
		if sp.material is ShaderMaterial:
			var m := (sp.material as ShaderMaterial).duplicate() as ShaderMaterial
			m.set_shader_parameter("aktiv", 0.0)
			bild.material = m
		var schatten := figur.get_node_or_null("Schatten") as Polygon2D
		if schatten:
			var sh := schatten.duplicate() as Polygon2D
			knoten.add_child(sh)
		knoten.add_child(bild)
		halter.add_child(knoten)
		bild.set_meta("knoten", knoten)
		_kopien.append(bild)
	_folgen()


## Die Knoten der Kopien im Raum (um sie wie die Figur zu verschieben).
func knoten() -> Array[Node2D]:
	var liste: Array[Node2D] = []
	for b in _kopien:
		if is_instance_valid(b):
			liste.append(b.get_meta("knoten") as Node2D)
	return liste


## Das Bild einer Kopie (für Bewegungen, die nur sie macht, siehe ausgenommen).
func bild(nr: int) -> Sprite2D:
	return _kopien[nr] if nr >= 0 and nr < _kopien.size() else null


func _process(_delta: float) -> void:
	_folgen()


func _folgen() -> void:
	if not is_instance_valid(figur) or not figur.is_inside_tree():
		for b in _kopien:
			if is_instance_valid(b):
				(b.get_meta("knoten") as Node2D).visible = false
		return
	var sp := figur.get_node("Sprite2D") as Sprite2D
	var ap := figur.get_node_or_null("AnimationPlayer") as AnimationPlayer
	var ruhe := figur.ruhe_bilder()
	var anim := ap.current_animation if ap else &""
	# Angehalten (Pause am Aufzug): die Kopien frieren im selben Bild ein
	var steht := ap == null or not ap.is_playing()
	var in_ruhe: bool = (anim == &"idle" or steht) and ruhe.y > 0
	var eigene: bool = (
		not steht and not _folgt.is_empty() and not _folgt.has(String(anim)) and ruhe.y > 0
	)
	var ruhe_bild := 0
	if eigene and ap.has_animation("idle"):
		var takt := maxf(ap.get_animation("idle").length / ruhe.y, 0.05)
		ruhe_bild = int(Time.get_ticks_msec() / 1000.0 / takt)
	for i in _kopien.size():
		var b := _kopien[i]
		if not is_instance_valid(b) or i == ausgenommen:
			continue
		var p: Dictionary = _plaetze[i]
		var knoten := b.get_meta("knoten") as Node2D
		knoten.visible = figur.visible
		knoten.modulate = figur.modulate
		b.flip_h = sp.flip_h != bool(p.get("spiegeln", false))
		var f := sp.frame
		if eigene:
			f = ruhe.x + posmod(ruhe_bild + int(p.get("versatz", 0)), ruhe.y)
		elif in_ruhe and int(p.get("versatz", 0)) != 0 and f >= ruhe.x and f < ruhe.x + ruhe.y:
			f = ruhe.x + posmod(f - ruhe.x + int(p.versatz), ruhe.y)
		b.frame = f


func _exit_tree() -> void:
	for b in _kopien:
		if is_instance_valid(b):
			(b.get_meta("knoten") as Node2D).queue_free()
	_kopien.clear()
