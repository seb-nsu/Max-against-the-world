// Tasten-Effekte der Fernbedienung in Welt 4 (W4-B41 Umschalten, B42 Pause, B43 Rückspulen, B45 Sendersuchlauf):
// eine Videostörung über dem ganzen Bild. art wählt die Störung, fortschritt läuft von 0 bis 1 (an, aus),
// weich = 1 bei „Flackern reduzieren“ (kein Rauschen, nur ruhige Verschiebung).
shader_type canvas_item;

uniform sampler2D bild : hint_screen_texture, filter_nearest;
uniform int art = 0;
uniform float fortschritt : hint_range(0.0, 1.0) = 0.0;
uniform float weich : hint_range(0.0, 1.0) = 0.0;

float zufall(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

void fragment() {
	vec2 uv = SCREEN_UV;
	vec2 px = SCREEN_PIXEL_SIZE * 2.0;               // im Spielraster (640 × 360 auf doppelter Größe)
	float zeile = floor(uv.y / px.y);
	float takt = floor(TIME * 20.0);
	float an = sin(3.14159 * fortschritt);           // weich an und wieder aus
	float rausch = zufall(floor(uv / px) + takt) * (1.0 - weich);
	vec3 farbe;
	if (art == 0) {
		// Umschalten: Zeilen reißen seitlich aus, Rauschen, ein heller Balken rollt durch
		float riss = (zufall(vec2(zeile, takt)) - 0.5) * 0.12 * an * (1.0 - weich * 0.7);
		farbe = texture(bild, uv + vec2(riss, 0.0)).rgb;
		farbe = mix(farbe, vec3(rausch), an * 0.8 * (1.0 - weich));
		float balken = 1.0 - smoothstep(0.0, 0.06, abs(fract(uv.y - fortschritt * 1.5) - 0.5));
		farbe += vec3(0.25) * balken * an;
		farbe = mix(farbe, vec3(0.0), weich * an);  // ohne Flackern: kurz schwarz, darunter wechselt der Raum
	} else if (art == 1) {
		// Pause: unten ein zitterndes Störband, das Bild steht leicht verschoben
		float band = step(0.82, uv.y) * step(uv.y, 0.9);
		float ruck = (zufall(vec2(zeile, takt)) - 0.5) * 0.04 * band;
		farbe = texture(bild, uv + vec2(ruck, 0.0)).rgb;
		farbe = mix(farbe, vec3(rausch), band * 0.6);
	} else if (art == 2) {
		// Rückspulen: drei Spurbänder laufen nach oben, das Bild darin versetzt und heller
		float b = 0.0;
		for (int i = 0; i < 3; i++) {
			float lage = fract(float(i) * 0.37 - TIME * 0.9);
			b = max(b, 1.0 - smoothstep(0.0, 0.035, abs(uv.y - lage)));
		}
		float ruck = (zufall(vec2(zeile, takt)) - 0.5) * 0.06 * b + sin(uv.y * 40.0 + TIME * 12.0) * 0.004;
		farbe = texture(bild, uv + vec2(ruck * an, 0.0)).rgb;
		farbe = mix(farbe, vec3(0.9) * (0.6 + 0.4 * rausch), b * 0.55 * an);
	} else {
		// Sendersuchlauf: das Bild rauscht ab, Bildrollen nach unten, dazwischen Schnee
		float roll = fract(uv.y + fortschritt * 3.0 * (1.0 - weich));
		farbe = texture(bild, vec2(uv.x, roll)).rgb;
		farbe = mix(farbe, vec3(rausch), an * 0.9 * (1.0 - weich));
		farbe = mix(farbe, vec3(0.0), weich * an * 0.5);
	}
	COLOR = vec4(farbe, 1.0);
}
