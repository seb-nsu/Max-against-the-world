// Comic-Look-Wechsel (Welt 4, W4-B40): eine Welle aus Rasterpunkten und Tuschestrichen läuft beim
// ersten Umschalten in den Comic-Kanal von links nach rechts über das Bild und klingt aus.
shader_type canvas_item;

uniform float fortschritt : hint_range(0.0, 1.0) = 0.0;
uniform float raster = 8.0;

void fragment() {
	vec2 bild = 1.0 / SCREEN_PIXEL_SIZE;
	float x = SCREEN_UV.x;
	float front = fortschritt * 1.6 - 0.3;           // Vorderkante der Welle
	float band = 1.0 - smoothstep(0.0, 0.3, abs(x - front));
	vec2 zelle = mod(FRAGCOORD.xy, raster) - raster * 0.5;
	float punkt = step(length(zelle), band * raster * 0.55);
	// schräge Tuschestriche an der Vorderkante
	float strich = step(0.82, fract((FRAGCOORD.x + FRAGCOORD.y * 0.6) / 22.0)) * step(abs(x - front), 0.06);
	vec3 farbe = mix(vec3(0.9, 0.15, 0.2), vec3(0.2, 0.35, 0.85), step(0.5, fract(FRAGCOORD.y / (raster * 6.0))));
	float a = max(punkt * 0.85, strich);
	COLOR = vec4(mix(farbe, vec3(0.05), strich), a);
}
