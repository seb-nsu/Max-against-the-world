// Comic-Kanal (Welt 4, W4-G7): Max, Pixel und Käsemann bekommen eine dicke schwarze Kontur und
// Rasterpunkte in den dunklen Flächen. Gesetzt von welt_4.gd (_comic_look) je Raum, nicht als zweiter Bildsatz.
shader_type canvas_item;

uniform float kontur : hint_range(0.0, 4.0) = 1.6;    // Breite in Bildschirmpunkten (unabhängig von der Größe der Figur)
uniform float raster : hint_range(2.0, 12.0) = 4.0;   // Abstand der Rasterpunkte in Bildschirmpunkten
uniform float staerke : hint_range(0.0, 1.0) = 1.0;   // 0 = aus (für das Einblenden)

float alpha_bei(sampler2D tex, vec2 uv) {
	if (uv.x < 0.0 || uv.y < 0.0 || uv.x > 1.0 || uv.y > 1.0) return 0.0;
	return texture(tex, uv).a;
}

void fragment() {
	vec4 farbe = texture(TEXTURE, UV);
	vec2 px = max(fwidth(UV), TEXTURE_PIXEL_SIZE) * kontur;
	if (farbe.a < 0.5) {
		float nachbar = 0.0;
		for (int i = 0; i < 8; i++) {
			float w = float(i) * 0.785398;
			nachbar = max(nachbar, alpha_bei(TEXTURE, UV + vec2(cos(w), sin(w)) * px));
		}
		COLOR = mix(farbe, vec4(0.07, 0.06, 0.1, 1.0), step(0.5, nachbar) * staerke);
	} else {
		// kräftigere Farben, dunkle Stellen mit Rasterpunkten (im Bildschirm ausgerichtet)
		vec3 c = mix(farbe.rgb, smoothstep(0.08, 0.92, farbe.rgb), 0.6 * staerke);
		float hell = dot(c, vec3(0.299, 0.587, 0.114));
		vec2 zelle = mod(FRAGCOORD.xy, raster) - raster * 0.5;
		float radius = (1.0 - hell) * raster * 0.62;
		float punkt = step(length(zelle), radius) * step(hell, 0.68);
		c = mix(c, c * 0.45, punkt * staerke);
		COLOR = vec4(c, farbe.a);
	}
}
