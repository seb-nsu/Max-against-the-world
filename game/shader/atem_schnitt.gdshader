// Atmen (CQFigur, 9.12.; überarbeitet 10.12. nach der Codex-Prüfung): Beim Einatmen liegt eine Kopie des
// Oberkörpers einen Pixel höher über der Figur. Damit darunter keine alte Kontur stehen bleibt (Kinn, Hutkrempe,
// Unterarm wurden 1 px dicker), blendet dieser Shader am Hauptbild die Zeilen oberhalb der Brustlinie aus,
// solange die Kopie sichtbar ist. Zeilen zählen ab der Oberkante des Einzelbilds.
// Fable-Review R6-PR-201 (23.12.): In Godot 4 enthält COLOR im Fragment schon die Texturfarbe (mal Modulate).
// Vorher stand hier „COLOR = texture(...) * COLOR“, jede atmende Figur wurde mit dem Quadrat ihrer Farben
// gezeichnet (zu dunkel). Der Shader ändert jetzt nur noch das Alpha.
shader_type canvas_item;

uniform float aktiv = 0.0;        // 1 = Oberkörper ausblenden
uniform float schnitt = 0.0;      // Brustlinie in Pixeln ab Oberkante des Einzelbilds
uniform float bild_hoehe = 1.0;   // Höhe eines Einzelbilds in Pixeln
uniform float blatt_hoehe = 1.0;  // Höhe des ganzen Sheets in Pixeln

void fragment() {
	float zeile = floor(mod(UV.y * blatt_hoehe, bild_hoehe));
	if (aktiv > 0.5 && zeile < schnitt) {
		COLOR.a = 0.0;
	}
}
