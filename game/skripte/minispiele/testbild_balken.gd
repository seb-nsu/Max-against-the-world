class_name CQTestbildBalken
extends RefCounted
## Regeln der Testbild-Balken (raetsel/welt-4.md, Rätsel 1), ohne Oberfläche: Sieben Balken
## stehen durcheinander. Pixel sieht sie in Graustufen und tauscht je zwei, bis sie von hell
## nach dunkel stehen. Die Oberfläche steht in oberflaeche/minispiel_balken.gd.

## Helligkeit der sieben Balken des Testbilds (Weiß, Gelb, Cyan, Grün, Magenta, Rot, Blau),
## richtig sortiert von hell nach dunkel
const GRAU := [0.95, 0.82, 0.69, 0.56, 0.43, 0.31, 0.19]
## Durcheinander am Anfang (Index in GRAU je Platz); kein Balken steht schon richtig
const START := [3, 0, 5, 1, 6, 2, 4]

var reihe: Array


func _init(start: Array = START) -> void:
	reihe = start.duplicate()


func anzahl() -> int:
	return reihe.size()


## Grauwert des Balkens auf Platz i
func grau(i: int) -> float:
	return GRAU[reihe[i]]


func tauschen(a: int, b: int) -> void:
	if a == b or a < 0 or b < 0 or a >= reihe.size() or b >= reihe.size():
		return
	var x = reihe[a]
	reihe[a] = reihe[b]
	reihe[b] = x


## Von hell nach dunkel sortiert?
func fertig() -> bool:
	for i in reihe.size():
		if reihe[i] != i:
			return false
	return true


## Sortiert alles (Testmodus): je Platz den richtigen Balken hertauschen.
func loesen() -> void:
	for i in reihe.size():
		tauschen(i, reihe.find(i))
