# Fertige Prompts: Welt 3, Neo-Neustadt 2099

Erzeugt von `tools/prompts_zusammensetzen.py` aus `../welt-3.md` (dort ändern, nicht hier).

# Grundlagenbilder für Welt 3

Diese Bilder entstehen in Gemini, von oben nach unten. Alles andere (Posenbögen W3-P, Bewegungen und Effekte W3-B, die Code-Sicht W3-R13) macht Claude danach über Meshy oder die Gemini-API, mit dem fertigen Konzeptblatt als Vorlage. Eigene 3D-Vorlagen in T-Pose sind nicht nötig: Die Läufe und Clips kommen von den vorhandenen Meshy-Rigs (alle haben dasselbe Skelett), Aussehen und Gesicht aus dem Konzeptblatt. Braucht eine Figur doch ein eigenes Modell, macht Claude die stehende Vorlage selbst. Der Stand jeder Nummer steht in `../status-alle-shots.md`, Abschnitt Welt 3.

1. **Figuren der Unterstadt** (Max' Konzeptblatt anhängen): W3-F02 Morphäus, W3-F07 Detektiv Deckert, W3-F08 Herr Vier, W3-F17 Straßenmusiker im Regen, W3-F15 Weinender Mann, W3-F16 Frau mit Regenschirm, W3-F21 Max in der Pfütze.
2. **Figuren der Widerstandsbasis und des Labors:** W3-F09 Kabel-Kalle, W3-F11 Rebellin, W3-F12 Rebell, W3-F13 Piepsi (mit zweiter Fassung), W3-F14 Opa als Hologramm, W3-F20 Max in der Kapsel (mit zweiter Fassung), W3-F19 Max als Ente, W3-F06 Roboter-Hausmeister.
3. **Figuren der Simulation:** W3-F03 Orakel-Oma, W3-F04 Agent Schmidt (mit zweiter Fassung), W3-F05 Schmidt-Klon (im selben Chat aus Schmidt), W3-F18 Schwarze Katze, W3-F10 Bernd, W3-F01 M.U.T.T.I. (mit zweiter Fassung).
4. **Gegenstände:** W3-G01 bis W3-G07.
5. **Räume:** W3-R01 Unterstadt-Straße, W3-R02 Apothekengasse, W3-R03 Widerstandsbasis, W3-R04 Kühlung, W3-R05 Laboreingang, W3-R06 Stadtstraße, W3-R07 Küche der Orakel-Oma, W3-R08 Büroturm, W3-R09 bis W3-R11 Testkammern, W3-R12 Kern. Zweite Fassungen jeweils im selben Chat aus dem fertigen Bild.
6. **Nahansichten:** W3-N01 bis W3-N05 (nichts anhängen, Schrift setzt Claude).

Als PNG in voller Größe unter `E:\Claude\Spiele-Basis\assets\max\quelle` ablegen, Name mit der Nummer vorn (etwa `W3-F02_morphaeus.png`).

Räume: je Szene den Block komplett in Gemini kopieren und anhängen: den Rohbau (graues Blender-Bild),
den Rohbau mit Notizen (`…_rohbau_notiz.png`) und die Layout-Skizze, dazu wie immer das
Stil-Referenzbild (Sebastian, 27. November 2026). Grüne Ausgangsmarken und Beschriftungen danach
im Bild prüfen. Danach Prüfliste und Umwandeln wie in `../00-stil-und-werkzeuge.md` (Ablauf pro Szene).

**So wird gearbeitet** (Methode in `../00-stil-und-werkzeuge.md`, „Methode seit 14. November 2026“):
erst die Shotliste eines Abschnitts freigeben, dann die Bilder im Stapel erzeugen. Jeder Block ist
ein Raster mit beschrifteten Zeilen; bei einer Korrektur nur den betroffenen Shot mit dem Baustein
MASKE nachbessern (nur die markierte Stelle ändert sich), die anderen bleiben. Bei Max, Pixel und
Opa steht ihre feste Beschreibung wortgleich in der Zeile CHARACTER LOCK; den Figurenbogen aus
`01-figurenboegen.md` anhängen, sobald er freigegeben ist.

# Shotliste

126 Shots, davon 109 sicher offen („–“: Stand nicht automatisch prüfbar). Kürzel:
R Raum, F Figur, P Posenbogen, B Bewegung, G Gegenstände, N Nahansicht, K Figurenbogen.

| Shot | Bild | Stand |
| --- | --- | --- |
| W3-R01 | Unterstadt, Straße | offen |
| W3-R02 | Apothekengasse mit Pastillenautomat | offen |
| W3-R03 | Widerstandsbasis | offen |
| W3-R04 | Kühlung (Ende des Lüftungsschachts) | offen |
| W3-R05 | Laboreingang | offen |
| W3-R06 | Stadtstraße | offen |
| W3-R07 | Küche der Orakel-Oma | offen |
| W3-R08 | Büroturm, 50. Stock | offen |
| W3-R09 | Testkammer 1 | offen |
| W3-R10 | Testkammer 2 | offen |
| W3-R11 | Testkammer 3 | offen |
| W3-R12 | Kern von M.U.T.T.I. | offen |
| W3-R13 | Code-Sicht | offen |
| W3-F01 | M.U.T.T.I. | offen |
| W3-F02 | Morphäus | im Spiel |
| W3-F03 | Orakel-Oma | im Spiel |
| W3-F04 | Agent Schmidt | im Spiel |
| W3-F05 | Schmidt-Klon | im Spiel |
| W3-F06 | Roboter-Hausmeister | im Spiel |
| W3-F07 | Detektiv Deckert | im Spiel |
| W3-F08 | Herr Vier | im Spiel |
| W3-F09 | Kabel-Kalle | im Spiel |
| W3-F10 | Bernd | im Spiel |
| W3-F11 | Rebellin | im Spiel |
| W3-F12 | Rebell | im Spiel |
| W3-F13 | Piepsi | im Spiel |
| W3-F14 | Opa als Hologramm | im Spiel |
| W3-F15 | Weinender Mann | im Spiel |
| W3-F16 | Frau mit Regenschirm | im Spiel |
| W3-F17 | Straßenmusiker im Regen | offen |
| W3-F18 | Schwarze Katze | im Spiel |
| W3-F19 | Max als Ente | im Spiel |
| W3-F20 | Max in der Kapsel | offen |
| W3-F21 | Max in der Pfütze | offen |
| W3-F22 | Passant der Simulation | offen |
| W3-P01 | Max Unterstadt | offen |
| W3-P02 | Max Büroturm | offen |
| W3-P03 | Max Welt 3 | offen |
| W3-P04 | Max Basis | offen |
| W3-P05 | Max als Ente | offen |
| W3-P06 | Pixel Basis | offen |
| W3-P07 | Pixel Basis 2 | offen |
| W3-P08 | Morphäus | offen |
| W3-P09 | Morphäus 2 | offen |
| W3-P10 | Orakel-Oma | offen |
| W3-P11 | Orakel-Oma Küche | offen |
| W3-P12 | Agent Schmidt | offen |
| W3-P13 | Agent Schmidt 2 | offen |
| W3-P14 | Schmidt-Klon | offen |
| W3-P15 | Roboter-Hausmeister | offen |
| W3-P16 | Detektiv Deckert | offen |
| W3-P17 | Herr Vier | offen |
| W3-P18 | Herr Vier 2 | offen |
| W3-P19 | Kabel-Kalle | offen |
| W3-P20 | Kabel-Kalle 2 | offen |
| W3-P21 | Rebellin | offen |
| W3-P22 | Rebell | offen |
| W3-P23 | Straßenmusiker | offen |
| W3-P24 | Weinender Mann | offen |
| W3-P25 | Frau mit Regenschirm | offen |
| W3-P26 | M.U.T.T.I. | offen |
| W3-P27 | Bernd | offen |
| W3-P28 | Piepsi | offen |
| W3-P29 | Opa als Hologramm | offen |
| W3-P30 | Morphäus 3 | offen |
| W3-P31 | Max Labor | offen |
| W3-P32 | Detektiv Deckert 2 | offen |
| W3-B01 | Schwarze Katze: Zweimal vorbeilaufen | offen |
| W3-B02 | Max als Ente: Watscheln | offen |
| W3-B03 | Pixel: Schacht kriechen | offen |
| W3-B04 | Bernd: Beleidigt davonschweben | offen |
| W3-B05 | Piepsi: Hochfahren | offen |
| W3-B06 | Piepsi: Piepen | offen |
| W3-B07 | M.U.T.T.I.: Sprechen | offen |
| W3-B08 | M.U.T.T.I.: Herunterfahren | offen |
| W3-B09 | Roboter-Hausmeister: Wischen | offen |
| W3-B10 | Agent Schmidt: Kopieren | offen |
| W3-B11 | Verwandlung: Effekt | offen |
| W3-B12 | Portal: Effekt | offen |
| W3-B13 | Regen: Effekt | offen |
| W3-B14 | Schnee: Effekt | offen |
| W3-B15 | Hologramm: Effekt | offen |
| W3-B16 | Unterstadt: Fliegende Autos | offen |
| W3-B17 | Unterstadt: Nudeltopf dampft | offen |
| W3-B18 | Unterstadt: Neonschild mit Wackelkontakt | offen |
| W3-B19 | Straßenmusiker: Spielen | offen |
| W3-B20 | Weinender Mann: Weinen | offen |
| W3-B21 | Frau mit Regenschirm: Schimpfen | offen |
| W3-B22 | Apothekengasse: Ratte huscht | offen |
| W3-B23 | Apothekengasse: Automat scannt | offen |
| W3-B24 | Widerstandsbasis: Großrechner | offen |
| W3-B25 | Kühlung: Ventilator | offen |
| W3-B26 | Stadtstraße: Vogelschwarm im Takt | offen |
| W3-B27 | Küche der Orakel-Oma: Eieruhr | offen |
| W3-B28 | Büroturm, 50. Stock: Klone tippen | offen |
| W3-B29 | Kern von M.U.T.T.I.: Lichtband | offen |
| W3-B30 | Roboter-Hausmeister: Rollen | offen |
| W3-B31 | Roboter-Hausmeister: Arm drehen | offen |
| W3-B32 | Piepsi: Drucken | offen |
| W3-B33 | Pastillenautomat: Fächer öffnen | offen |
| W3-B34 | Glastür Büroturm: Reden | offen |
| W3-B35 | Bürokopierer: Rattern | offen |
| W3-B36 | Testkammer 3: Tür und Lautsprecher | offen |
| W3-B37 | Piepsi: Fahren | offen |
| W3-B38 | Küche der Orakel-Oma: Küchenradio spricht | offen |
| W3-B39 | Küche der Orakel-Oma: Kuckucksuhr ruft | offen |
| W3-B40 | Laboreingang: Kartenleser blinkt | offen |
| W3-B41 | Testkammer 1: Lautsprecher spricht | offen |
| W3-B42 | Testkammer 2: Lautsprecher spricht | offen |
| W3-B43 | Testkammer 3: Lautsprecher spricht | offen |
| W3-B44 | Testkammer 3: Tür redet | offen |
| W3-B45 | Max: Verwandlung in die Ente | offen |
| W3-B46 | Büroturm, 50. Stock: Terminal spricht | offen |
| W3-B47 | M.U.T.T.I.: Dampfseufzer | offen |
| W3-G01 | Verwandlung (2×4) | offen |
| W3-G02 | Kekse-Zustände (1×2) | offen |
| W3-G03 | Unterstadt (2×3) | offen |
| W3-G04 | Labor (1×5) | offen |
| W3-G05 | Omas Sparschwein (1×3, Szenen-Sprites für Rätsel 4, kein Inventar) | offen |
| W3-G06 | Locher (1×2, Szenen-Sprites für das Zeitlupen-Ausweichen im Büroturm, kein Inventar) | offen |
| W3-G07 | Deko Welt 3 (3×3) | offen |
| W3-N01 | Telefonbuchseite (Rätsel 8) | offen |
| W3-N02 | Akte (Regel 1) | offen |
| W3-N03 | Kochbuch (Regel 2) | offen |
| W3-N04 | Kritzelei (Regel 3) | offen |
| W3-N05 | Morse-Tabelle (Rätsel 13) | offen |

# Räume

## Unterstadt, Straße

**Shot W3-R01**

**Zustände:** 1280×360 als ein Panorama in einem Bild (Seitenverhältnis 32:9)

**Rohbau:** [Unterstadt, Straße](../skizzen/welt-3/rohbau/unterstadt_strasse_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, outdoor scene seen straight on like a wide stage, camera at the eye level of a standing person, horizon at about 40 percent of the image height, open walkable ground with gentle depth across the lower third kept free of objects except at the left and right edges, wide shot: a standing adult at the front edge would be about 52 percent of the image height, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, signs and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical.
SCENE: Wide panoramic 1280x360 scene in one continuous image. Left part: Narrow rainy street of a future megacity at night, front view with gentle depth. Left edge: a tiny noodle stall with a counter, four round stools, a big steaming pot and a red paper lantern, a concrete pillar beside it. Center: an old-fashioned glass phone booth glowing pale cyan, a corded phone and a thick phone book on a small shelf inside. Right: an empty patch of wet sidewalk for a street musician; behind it in the back wall a low riveted steel hatch standing half open, the rusty tail fin of a crashed hovercraft wedged between the buildings above it. A tiny white paper origami unicorn, no bigger than a hand, lying in a puddle at the front edge. Background: stacked skyscrapers with blank neon signs, flying cars as tiny lights. Right part: Left: a dripping shop awning over a dry strip of sidewalk, a giant blank neon billboard shaped like a pizza slice above it. Center: a narrow dark alley entrance between two buildings with a faint green pharmacy glow at its far end. Right edge: the street sloping down into a low concrete underpass toward a round steel door far in the back. A steaming street grate in the floor, puddles reflecting magenta and cyan neon.
PALETTE: rainy night cyberpunk palette of deep navy and wet asphalt grey, bright accents only in two neon magenta and two neon cyan tones, wet reflective streets, neon reflections in puddles, rising steam. Color anchors, approximate: deep navy #181425, wet asphalt #262b44, concrete grey #3a4466, neon magenta #ff4fd8 and #b0207a, neon cyan #3ff7ff and #0099db.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

## Apothekengasse mit Pastillenautomat

**Shot W3-R02**

**Zustände:** Fächer zu und offen (je eine Dose rot und blau). 1280×360 als ein Panorama in einem Bild (Seitenverhältnis 32:9)

**Rohbau:** [Apothekengasse mit Pastillenautomat](../skizzen/welt-3/rohbau/apothekengasse_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, outdoor scene seen straight on like a wide stage, camera at the eye level of a standing person, horizon at about 40 percent of the image height, open walkable ground with gentle depth across the lower third kept free of objects except at the left and right edges, wide shot: a standing adult at the front edge would be about 52 percent of the image height, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, signs and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical.
SCENE: Wide panoramic 1280x360 scene in one continuous image. Dark narrow alley behind a pharmacy at night, front view with gentle depth. Center: a tall glowing pharmacy vending machine with a big round scanner lens at head height, a glowing green pharmacy cross on top and two small output trays side by side at waist height, one framed in red light, one in blue, both closed. Left: stacked wooden crates and a dripping pipe on the wall; exit back to the street at the left edge. Right: a flickering wall lamp over a wet brick wall, then a dented green dumpster with a small dark rat hole in the wall beside it, dead end at the right edge. Walkway: a clear strip of wet cobblestones in front of the machine. Rain, puddles reflecting the machine's light.
PALETTE: rainy night cyberpunk palette of deep navy and wet asphalt grey, bright accents only in two neon magenta and two neon cyan tones, wet reflective streets, neon reflections in puddles, rising steam. Color anchors, approximate: deep navy #181425, wet asphalt #262b44, concrete grey #3a4466, neon magenta #ff4fd8 and #b0207a, neon cyan #3ff7ff and #0099db.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: Both trays open, in each a small flat round tin with a green cross on the lid, one red, one blue.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Widerstandsbasis

**Shot W3-R03**

**Zustände:** Fenster zu und offen; Tasse auf dem Tisch und Kaffee am Boden. 1280×360 als ein Panorama in einem Bild (Seitenverhältnis 32:9)

**Rohbau:** [Widerstandsbasis](../skizzen/welt-3/rohbau/widerstandsbasis_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: Wide panoramic 1280x360 scene in one continuous image. Left part: Inside the rusty hull of a crashed hovercraft turned into a hideout, front view with gentle depth, curved riveted hull plates as back wall. Far left edge: an open riveted hull hatch with neon light outside, the exit to the street. Left: a row of four sleeping pods with glass lids, a round hatch window in the ceiling directly above the first pod; beside them a patch panel with three sockets, red with a circle, green with a triangle, yellow with a square, three loose cable plugs hanging below with small tags showing a circle, a triangle and a square, cables running to the pods. Center: an old bulky computer terminal with a green screen and a tiny keyboard on a metal desk. Right: a fuse box with three big switches and blank sticker labels; above it a faded advertising poster of a white stand mixer wearing a floral apron, blank text area. Right part: Left: the ship's old cockpit console with a hundred small switches and no screen, next to a tall mainframe cabinet with two tape reels and a round yellow lamp. Center: a small metal table with a dirty white coffee mug standing right at its edge, a stack of greasy pizza boxes up to the ceiling, a towel on a wall hook. Right: an open square ventilation shaft at floor height, cat-sized, and an empty cluttered corner with oil stains on the floor. Dim blue light, neon leaking through cracks.
PALETTE: dim cyberpunk interior palette of deep navy and concrete grey, bright accents only in neon magenta and neon cyan from screens and tubes, damp walls, a few drips, no street, no sky. Color anchors, approximate: deep navy #181425, concrete grey #3a4466, damp blue-grey #5a6988, neon magenta #ff4fd8, neon cyan #3ff7ff.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The ceiling window open, snow drifting onto the first pod.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Dritte Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: No mug on the table, a trail of thick black coffee on the floor running into the corner.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Kühlung (Ende des Lüftungsschachts)

**Shot W3-R04**

**Zustände:** Eimer voll und ausgekippt

**Rohbau:** [Kühlung](../skizzen/welt-3/rohbau/kuehlung_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: A cramped cooling room behind the hideout's ventilation shaft, front view with gentle depth, low ceiling. Left: the square vent opening at floor height where the shaft ends. Center: a large humming cooling unit with frosted pipes, valves and a blinking status light. Right: a metal bucket full of water next to the unit and a forgotten mop leaning on the wall. Floor clear for a cat. Dim blue light, condensation dripping from the pipes.
PALETTE: dim cyberpunk interior palette of deep navy and concrete grey, bright accents only in neon magenta and neon cyan from screens and tubes, damp walls, a few drips, no street, no sky. Color anchors, approximate: deep navy #181425, concrete grey #3a4466, damp blue-grey #5a6988, neon magenta #ff4fd8, neon cyan #3ff7ff.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The bucket tipped over, water running down the cooling unit, small clouds of steam rising.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Laboreingang

**Shot W3-R05**

**Zustände:** Tür zu und offen

**Rohbau:** [Laboreingang](../skizzen/welt-3/rohbau/laboreingang_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: Underground concrete passage below the city, front view with gentle depth. Center: a heavy round steel blast door set into the back wall, closed. Right of the door: a wall-mounted card reader with a small red light. Left: a mop bucket full of clean water and a corkboard covered in pinned charts and blank result sheets; exit back up to the street at the left edge. Yellow-black warning stripes along the back of the floor, the front kept clear and wet. A single ceiling lamp, water dripping beside it.
PALETTE: dim cyberpunk interior palette of deep navy and concrete grey, bright accents only in neon magenta and neon cyan from screens and tubes, damp walls, a few drips, no street, no sky. Color anchors, approximate: deep navy #181425, concrete grey #3a4466, damp blue-grey #5a6988, neon magenta #ff4fd8, neon cyan #3ff7ff.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The blast door rolled aside, revealing a small room with a wall of glowing cyan data ports and one thick cable plugged in.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Stadtstraße

**Shot W3-R06**

**Zustände:** Tag und Nacht (Strom der Kapsel aus). 1280×360 als ein Panorama in einem Bild (Seitenverhältnis 32:9)

**Rohbau:** [Stadtstraße](../skizzen/welt-3/rohbau/stadtstrasse_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, outdoor scene seen straight on like a wide stage, camera at the eye level of a standing person, horizon at about 40 percent of the image height, open walkable ground with gentle depth across the lower third kept free of objects except at the left and right edges, wide shot: a standing adult at the front edge would be about 52 percent of the image height, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, signs and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical.
SCENE: ONE single continuous panoramic image, extra wide 32:9 (1280x360), seen through one fixed camera from the front with gentle depth: a single uninterrupted city street that runs from the left edge to the right edge without any seam, split, border, divider or second panel. The horizon line, the sidewalk, the curb and the road stay at exactly the same height across the whole width. A suspiciously perfect city street on a sunny day. From left to right: at the far left, close to the viewer at the front edge of the sidewalk, a small wooden bedside table standing alone with a 1980s clock radio on it, red digits on its display; behind it a narrow, too-clean alley entrance. Behind the front sidewalk a clean empty asphalt road runs across the whole width, no cars on it and no cars parked anywhere. Across the road a second narrow sidewalk, then identical round trees and identical street lamps in a perfect evenly spaced row, then identical white houses with small front lawns; one house near the middle has lace curtains, a large front door and a small blank sign beside it, its door clearly big enough for an adult. At the far right, on the near side of the road, the ground floor of a tall glass office tower that is cut off by the top edge, with a closed glass entrance door and a small grey intercom plate beside it. One long clean sidewalk across the whole lower part of the image, no cracks, no gum, wide enough to walk on. Perfect blue sky with a small round sun and the same small cloud appearing exactly three times at even distances.
PALETTE: overly clean daytime city palette with a faint green tint, flat perfect blue sky, even shadowless-looking light, no dirt anywhere, slightly too symmetrical. Color anchors, approximate: clean grey #c0cbdc, white #ffffff, flat sky blue #0099db, faint green tint #63c74d, soft green shadow #3e8948.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The same street at night, dark blue sky, street lamps on, windows dark.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Küche der Orakel-Oma

**Shot W3-R07**

**Zustände:** Sparschwein auf dem Regal; Sparschwein weg, Scherben am Boden

**Rohbau:** [Küche der Orakel-Oma](../skizzen/welt-3/rohbau/kueche_orakel_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: A homely retro kitchen seen from a few steps back, front view with gentle depth, furniture in normal adult size. Left: an old cream enamel oven with a window, a tray of round golden cookies inside, warm glow; a dustpan and broom leaning beside it, the broom turned toward the room. Center: a wooden kitchen table at the hip height of an adult, a chair beside it, on the table an empty plate, a teapot, a single straight silver fork and a thick open appliance manual showing a drawing of a stand mixer. Right: a high wall shelf with a blue ceramic piggy bank, a small radio and three jars with blank labels; below it a small side shelf with a wind-up kitchen timer shaped like a white hen, next to the front door at the right edge. Back wall: floral wallpaper, a window with lace curtains, a cuckoo clock. Warm light.
PALETTE: overly clean interior palette with a faint green tint, even shadowless-looking light, no dirt anywhere, slightly too symmetrical, no sky. Color anchors, approximate: clean grey #c0cbdc, white #ffffff, faint green tint #63c74d, pale wood #e4a672.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The shelf without the piggy bank, blue shards on the floor below it.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Büroturm, 50. Stock

**Shot W3-R08**

**Zustände:** 1280×360 als ein Panorama in einem Bild (Seitenverhältnis 32:9; Entscheidung 20.11.: breiter, damit Türreihe und Klon-Menge Platz haben)

**Rohbau:** [Büroturm, 50. Stock](../skizzen/welt-3/rohbau/buero_50_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: Wide panoramic 1280x360 scene in one continuous image, front view with gentle depth, one central vanishing point. The 50th floor of an office tower: a wide plain office lobby across the front, and in the middle of its back wall a long straight corridor that runs away into the distance and never seems to end, its two side walls lined with identical grey office doors in perfect rhythm, identical small potted plants between some of them, a row of identical ceiling lights shrinking toward the far end. Left part of the lobby back wall: a metal elevator with two sliding doors and a small call button (the exit), then a window that shows only another identical corridor outside, a grey office photocopier with an output tray standing in front of the window. Right part of the lobby back wall: three separate square colour fields side by side at eye height, each with exactly one large black symbol inside it: a circle on the red field, a triangle on the green field, a square on the yellow field; below them a small side table with an old computer terminal with a green screen; next to it ONE single water cooler with a big bubble bottle; at the right edge a narrow open staircase with single steps and a thin handrail, climbing diagonally along the wall, its top step running straight into the ceiling with no opening. Lobby floor clear and wide, the corridor floor clear for a crowd of identical clones. No columns, no second water cooler. Cold flat fluorescent light.
PALETTE: overly clean interior palette with a faint green tint, even shadowless-looking light, no dirt anywhere, slightly too symmetrical, no sky. Color anchors, approximate: clean grey #c0cbdc, white #ffffff, faint green tint #63c74d, pale wood #e4a672.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

## Testkammer 1

**Shot W3-R09**

**Zustände:** Ausgangstür zu und offen (das Portalgerät hängt als eigenes Sprite aus dem Labor-Sammelbild in der Halterung)

**Rohbau:** [Testkammer 1](../skizzen/welt-3/rohbau/testkammer_1_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: A bright white test chamber built from identical square wall panels, front view with gentle depth. Left: the entrance and an empty white wall mount for a handheld device. Center: a large round red floor button set flush into the floor. Right: a closed sliding exit door. A small round speaker in the ceiling. Right corner: a cardboard cake with a painted candle.
PALETTE: sterile palette of white panels, light grey and soft orange warning stripes, cold even light, only short soft shadows to the lower right. Color anchors, approximate: white panels #ffffff, light grey #c0cbdc, cold grey #8b9bb4, warning orange #f77622.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The exit door slid open.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Testkammer 2

**Shot W3-R10**

**Zustände:** Laser tödlich (rot) und harmlos (blassrosa); das Gummihuhn steht als eigenes Sprite aus dem Labor-Sammelbild auf dem Sockel

**Rohbau:** [Testkammer 2](../skizzen/welt-3/rohbau/testkammer_2_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: The same white test chamber, same framing and panels. Right: the closed exit door, and directly in front of it two short emitter posts with three horizontal red laser beams between them, blocking the door. Left: a small empty white pedestal. Center, low on one wall panel near the floor: hasty black marker scribbles, unreadable, with one small neat block of print beside them. A large round loudspeaker on the wall.
PALETTE: sterile palette of white panels, light grey and soft orange warning stripes, cold even light, only short soft shadows to the lower right. Color anchors, approximate: white panels #ffffff, light grey #c0cbdc, cold grey #8b9bb4, warning orange #f77622.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The laser beam pale pink and wobbly.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Testkammer 3

**Shot W3-R11**

**Zustände:** Tür zu und offen

**Rohbau:** [Testkammer 3](../skizzen/welt-3/rohbau/testkammer_3_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: The same white test chamber, same framing. Right: a large exit door with a big padlock symbol; directly in front of the door, touching it, a narrow slot in the floor exactly one small cube wide, so a cube standing in it blocks the door. Next to the door: a large round loudspeaker with a perforated grille, the size of a window. Left: entrance and an empty spot on the floor for the rubber chicken.
PALETTE: sterile palette of white panels, light grey and soft orange warning stripes, cold even light, only short soft shadows to the lower right. Color anchors, approximate: white panels #ffffff, light grey #c0cbdc, cold grey #8b9bb4, warning orange #f77622.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The exit door wide open.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Kern von M.U.T.T.I.

**Shot W3-R12**

**Zustände:** Zelle glühend; Zelle vereist (bei Lösung B dazu der Effekt Schnee); Sockel leer

**Rohbau:** [Kern von M.U.T.T.I.](../skizzen/welt-3/rohbau/kern_rohbau.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: A round white server hall, front view with gentle depth, curved wall with soft orange warning stripes. Center: a white pedestal with an elongated orange energy cell glowing in a socket, heat shimmer above it. Thick cables run along the back of the floor to the pedestal. Upper right of the image kept empty for a huge machine hanging from the ceiling. Keep floor space around the pedestal. Left: the entrance door.
PALETTE: sterile palette of white panels, light grey and soft orange warning stripes, cold even light, only short soft shadows to the lower right. Color anchors, approximate: white panels #ffffff, light grey #c0cbdc, cold grey #8b9bb4, warning orange #f77622.
LAYOUT: Use the attached grey blockout only for layout, perspective, horizon height and the size of every object relative to the 1.75 m person; paint in the style of the reference image, do not copy the grey colours, do not paint any people or animals. If a labelled blockout or a layout sketch is attached as well, its labels, boxes, dashed outlines, green exit markers and grey person are notes only: never paint them.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The cell dark grey with hard white frost edges and a few pixel ice flakes around the pedestal, no soft clouds, no heat shimmer.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Dritte Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The pedestal empty, cables ending at an empty socket.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Code-Sicht

**Shot W3-R13**

**Zustände:** Als Überlagerung je Szene; die Wörter auf den Etiketten von Hand

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: Effect overlay: the same scene redrawn only as glowing green wireframe outlines on pure black, same framing, every hotspot outlined and tagged with a small blank rectangular label, faint scanlines, the labels stay blank, no letters.
PALETTE: overly clean daytime city palette with a faint green tint, flat perfect blue sky, even shadowless-looking light, no dirt anywhere, slightly too symmetrical. Color anchors, approximate: clean grey #c0cbdc, white #ffffff, flat sky blue #0099db, faint green tint #63c74d, soft green shadow #3e8948.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

# Figuren

Je Figur den Block in Gemini kopieren und anhängen, was beim Block steht. Gebraucht wird nur die
Seitenansicht nach rechts. Läufe entstehen aus einem Meshy-Clip mit Teile-Rig aus diesem Bild, Reden
über Mund und Kopf (`tools/figur.py`), Gesten über Posenbögen. Zweite Fassungen entstehen mit Maske
aus dem fertigen Bild.

## M.U.T.T.I.

**Shot W3-F01**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: M.U.T.T.I., a huge AI machine about 180 percent of the boy Max's height hanging from the ceiling: a giant white kitchen stand mixer mounted upside down on a thick ceiling arm. One round lens eye glowing soft orange in the mixer head, two pink hair-curler-shaped antennas on top, a floral apron pattern painted on the white casing, a steel whisk attachment as a chin. Strict but caring look, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: Eye dark, antennas drooping, sunk a little lower. No robotic arm body, no yellow eye, no human face.
KEEP: everything outside that area stays pixel-identical: same character, pose, proportions, face, colors, line weight and the flat magenta background. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Morphäus

**Shot W3-F02**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Morphäus, a calm tall man about 106 percent of the boy Max's height, short red hair, neat red beard, reading glasses pushed up on his forehead. Chunky oatmeal knitted cardigan over a dark green turtleneck, brown corduroy trousers, brown shoes. A small cardboard sign with blank lines in his right hand. Calm neutral standing pose, wise slight smile, facing right. No leather coat, no small dark sunglasses, not bald.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Orakel-Oma

**Shot W3-F03**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Orakel-Oma, a cheerful plump short old lady about as tall as the boy Max, grey curls, rosy cheeks, knowing smile. Flowery light blue dress, white apron, fluffy pink slippers, red checkered oven mitts on both hands. Holding a baking tray of round golden cookies in front of her. Neutral standing pose, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Agent Schmidt

**Shot W3-F04**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Agent Schmidt, a stiff upright man about 106 percent of the boy Max's height, neat blond flat-top haircut, rectangular black sunglasses, thin pressed lips. Brown corduroy suit, white shirt, red bow tie, fuzzy pink slippers instead of shoes, both feet flat side by side, the slipper tips pointing forward. A softly glowing green translucent file folder under his left arm. Neutral standing pose, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The same man without sunglasses and without the folder, small uncertain eyes, shoulders sunk. No black suit, no earpiece, no necktie.
KEEP: everything outside that area stays pixel-identical: same character, pose, proportions, face, colors, line weight and the flat magenta background. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Schmidt-Klon

**Shot W3-F05**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: The same stiff man about 106 percent of the boy Max's height, blond flat-top, rectangular black sunglasses, brown corduroy suit, red bow tie and fuzzy pink slippers, both slippers straight, holding a plain white coffee mug instead of a folder, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Roboter-Hausmeister

**Shot W3-F06**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Hausmeister Modell 08/15, a bulky boxy retro robot about 104 percent of the boy Max's height, dented light grey metal body, square head with one round yellow eye light and a small speaker grille mouth. Faded blue janitor overalls over the metal body, a small empty oil can in the chest pocket, a blank name plate on the chest. A mop held upright in its right hand, the mop head resting on the floor. The round yellow eye light clearly visible. Short stubby legs that end in small black rubber wheels instead of feet. Polite slight bow, facing right. No red eye, no metal skull face, no leather jacket, no sunglasses.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Detektiv Deckert

**Shot W3-F07**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Detektiv Deckert, a weary middle-aged detective about 106 percent of the boy Max's height, stubbly chin, tired droopy eyes. Long beige trench coat, grey wide-brimmed hat with rain dripping from the brim, dark trousers. A small notepad in his left hand, a pencil-sized flashlight in his right. Neutral standing pose, testing stare, facing right. No gun, no dark long coat with high collar, not a likeness of any actor.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Herr Vier

**Shot W3-F08**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Herr Vier, a short stocky serious noodle cook about as tall as the boy Max, black hair under a white cook's cap, small black moustache. White cook's jacket, white apron, white gloves with exactly four fingers each, clearly visible. A big ladle in his right hand. Standing upright, serious face, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Kabel-Kalle

**Shot W3-F09**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Kabel-Kalle, a skinny cheerful tech nerd about 104 percent of the boy Max's height, thick round glasses, messy black hair, a headset with a microphone. Mustard-yellow work vest over a striped shirt, several colorful cables wrapped around his neck like scarves, grey cargo trousers, sneakers. A screwdriver clamped in his mouth, a battered laptop under his left arm. Grinning, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Bernd

**Shot W3-F10**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Bernd, a grey metal cube about 29 percent of the boy Max's height with simple panel seams, a pair of big googly eyes and a yellow smiley face sticker on the front, floating two pixels above the ground with a small shadow below, slightly sulky look, facing right. No hearts, no pink, no round panels.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Rebellin

**Shot W3-F11**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: A scruffy resistance woman about 104 percent of the boy Max's height, short spiky purple hair, black sunglasses. Black leather jacket with colorful square patches, grey cargo trousers, heavy boots. Eating noodles from a paper carton with chopsticks. Neutral standing pose, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Rebell

**Shot W3-F12**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: A scruffy resistance man about 106 percent of the boy Max's height, red knitted beanie, black sunglasses, short brown beard. Black leather jacket with colorful square patches, a toolbelt with wrenches, dark jeans, boots. Holding a noodle carton. Neutral standing pose, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Piepsi

**Shot W3-F13**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Piepsi, a small round cleaning robot about 32 percent of the boy Max's height shaped like a dented white bucket on three little wheels, one big round blue lens eye, a tiny antenna with a red tip, a crumpled black bowler hat on top, cheeky look, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: Rusty brown all over, eye dark, hat squashed, slumped to one side.
KEEP: everything outside that area stays pixel-identical: same character, pose, proportions, face, colors, line weight and the flat magenta background. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Opa als Hologramm

**Shot W3-F14**

**Anhängen:** Opas Figurenbogen (sonst das Opa-Sprite) und Max' Blatt als Maßstab

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
SUBJECT: A tiny translucent blue hologram about 43 percent of the boy Max's height of Grandpa Konrad: tall thin old man, wild white hair standing up, round goggles pushed up on his forehead, knitted cardigan with bulging pockets, slippers. Kneeling and pleading with raised hands, horizontal scanlines, slight flicker, on top of a cone of light, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Weinender Mann

**Shot W3-F15**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: A middle-aged man about 104 percent of the boy Max's height (standing size), thinning hair, rumpled grey raincoat, sitting on a round stool, holding a bowl of noodles and crying loudly into it, tears streaming, mouth wide open, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Frau mit Regenschirm

**Shot W3-F16**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: A woman about as tall as the boy Max, black bob haircut, bright yellow raincoat, red rubber boots, holding an inside-out umbrella up and glaring at it with her mouth closed, lips pressed together in annoyance, rain dripping, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The same pose, mouth open, shouting at the umbrella.
KEEP: everything outside that area stays pixel-identical: same character, pose, proportions, face, colors, line weight and the flat magenta background. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Straßenmusiker im Regen

**Shot W3-F17**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: A lonely street musician about 104 percent of the boy Max's height, long grey ponytail, eyes closed, a transparent plastic rain poncho over a dark blue jacket, playing a small synthesizer keyboard on a folding stand in front of him, rain dripping from the poncho, calm devoted face, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Schwarze Katze

**Shot W3-F18**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: A sleek pure black cat about 25 percent of the boy Max's height, slim body, yellow-green eyes, no collar, walking calmly in profile with its tail straight up, facing right. Clearly different from the tomcat: smaller, slim, all black, no stripes, no collar (bleibt schwarz).
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Max als Ente

**Shot W3-F19**

**Anhängen:** Max' Figurenbogen (sonst sein Konzeptblatt)

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. This is the boy Max himself: keep him exactly as on the attached sheet.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
SUBJECT: Max as a duck: a yellow duck about 53 percent of the boy Max's height wearing a tiny oversized slate blue-grey hoodie (#3a4466) with a turquoise TV print, a tuft of messy dark brown hair over one eye, tiny red sneakers on its webbed feet, confused look, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Max in der Kapsel

**Shot W3-F20**

**Anhängen:** Max' Figurenbogen (sonst sein Konzeptblatt)

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. This is the boy Max himself: keep him exactly as on the attached sheet.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
SUBJECT: Max lying asleep on his back inside a sleeping pod with a glass lid, about 125 percent as wide as the boy Max is tall, hoodie and sneakers exactly as in the CHARACTER LOCK, slightly drooling smile, three colored cables plugged into the side of the pod, side view, head to the left.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The glass lid lifted, Max sitting up and blinking.
KEEP: everything outside that area stays pixel-identical: same character, pose, proportions, face, colors, line weight and the flat magenta background. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Max in der Pfütze

**Shot W3-F21**

**Anhängen:** Max' Figurenbogen (sonst sein Konzeptblatt)

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. This is the boy Max himself: keep him exactly as on the attached sheet.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
SUBJECT: Max sitting on the wet ground in a puddle, legs stretched out, soaked hoodie, rain dripping from his hair, annoyed face; the tomcat sits on top of his head, soaking wet, tail hanging down over Max's face, side view facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

**Zweite Fassung mit Maske (Bild der vorigen Fassung anhängen oder im selben Chat bleiben):**

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The same, the tomcat jumping down off the head.
KEEP: everything outside that area stays pixel-identical: same character, pose, proportions, face, colors, line weight and the flat magenta background. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

## Passant der Simulation

**Shot W3-F22**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: A generic, suspiciously perfect simulation city pedestrian about 104 percent of the boy Max's height, neat short side-parted dark blond hair, blank pleasant smile, light beige trench coat buttoned up, grey trousers, polished brown shoes, a plain brown briefcase in his far hand, perfectly upright. Neutral standing pose, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

# Posenbögen

Je Bogen das angegebene Blatt anhängen (das fertige Konzeptbild der Figur aus Gemini, bei Max sein
Figurenbogen) und den Block kopieren. Einzelne misslungene Posen mit Maske nachbessern, nicht neu
erzeugen. Zwischenbilder baut Claude in Aseprite; Timing und Beine kommen aus dem 3D-Clip.

## Max Unterstadt

**Shot W3-P01**

**Anhängen:** Max' Figurenblatt · **Posen:** 4 · **Wofür:** Ankunft, Rätsel 1, Hexenschuss

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
POSES (left to right): Four poses of the boy Max, feet planted: (1) wiping rain off his face with his forearm, eyes squeezed shut; (2) holding his phone in front of him, looking at the screen, then disappointed; (3) looking down at the back of his own raised hand with a stamp on it, puzzled; (4) slightly hunched, one hand pressed to his lower back, pained face.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Max Büroturm

**Shot W3-P02**

**Anhängen:** Max' Figurenblatt · **Posen:** 4 · **Wofür:** Zeitlupen-Ausweichen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
POSES (left to right): Four poses of the boy Max, feet planted: (1) leaning far backwards, arms circling out to the sides; (2) at the lowest point, back almost horizontal, arms spread, face strained; (3) halfway up again, one hand pressed to his lower back; (4) frozen upright, both hands on his lower back, pained face.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Max Welt 3

**Shot W3-P03**

**Anhängen:** Max' Figurenblatt · **Posen:** 4 · **Wofür:** Pastille, Code-Sicht, Gedankentrick

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
POSES (left to right): Four poses of the boy Max, legs unchanged: (1) holding a tiny red lozenge up between two fingers, looking at it doubtfully; (2) mouth closed, eyes wide after swallowing; (3) squinting hard with two fingers pressed to his temple; (4) one open hand held out sideways at chest height, serious mystical face.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Max Basis

**Shot W3-P04**

**Anhängen:** Max' Figurenblatt · **Posen:** 4 · **Wofür:** Tasche, Nudeln, Terminal, Tasse und Zelle

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
POSES (left to right): Four poses of the boy Max, feet planted: (1) one hand deep in his hoodie pocket, searching, frowning; (2) holding a small noodle bowl and chopsticks, eating, eyes closed; (3) both hands forward at chest height typing on a keyboard, leaning in; (4) one arm raised high, holding up a small object triumphantly.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Max als Ente

**Shot W3-P05**

**Anhängen:** Konzeptblatt Max als Ente · **Posen:** 4 · **Wofür:** Watscheln

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
POSES (left to right): Four poses of the duck in the hoodie: (1) leaning on the left foot, right foot lifted; (2) both feet down, beak open quacking; (3) leaning on the right foot, left foot lifted; (4) both feet down, confused blink.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Pixel Basis

**Shot W3-P06**

**Anhängen:** Pixels Figurenblatt · **Posen:** 4 · **Wofür:** Kabel umstecken, Miau-Morse

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the tomcat exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
POSES (left to right): Four poses of the tomcat: (1) holding a cable plug in his teeth, pulling backwards; (2) carrying the plug, one step to the side; (3) sitting on a desk, one front paw raised over a keyboard, mouth open meowing; (4) the same, paw pressed down, collar light lit.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Pixel Basis 2

**Shot W3-P07**

**Anhängen:** Pixels Figurenblatt · **Posen:** 4 · **Wofür:** Tasse, Fenster, Eimer, Stromkasten

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the tomcat exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
POSES (left to right): Four poses of the tomcat: (1) sitting, staring at the viewer, one front paw resting on a mug beside him; (2) the same, the paw pushed through, the mug gone, smug face; (3) standing on his hind legs, both front paws pulling down a lever above him; (4) pushing sideways with his head and shoulder against something heavy, legs braced.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Morphäus

**Shot W3-P08**

**Anhängen:** Konzeptblatt Morphäus · **Posen:** 4 · **Wofür:** Reden und Warten, Schild

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Morphäus, a calm tall man about 106 percent of the boy Max's height, short red hair, neat red beard, reading glasses pushed up on his forehead. Chunky oatmeal knitted cardigan over a dark green turtleneck, brown corduroy trousers, brown shoes. A small cardboard sign with blank lines in his right hand. Calm neutral standing pose, wise slight smile, facing right. No leather coat, no small dark sunglasses, not bald.
POSES (left to right): Four poses of the calm tall man: (1) talking, holding up the small cardboard sign; (2) talking, shrugging apologetically, palms up; (3) idle: pushing the reading glasses up on his forehead; (4) idle: hands folded in front of the cardigan, patient smile.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Morphäus 2

**Shot W3-P09**

**Anhängen:** Konzeptblatt Morphäus · **Posen:** 4 · **Wofür:** Schild umdrehen, leere Hand, Kekse, Pixel fangen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Morphäus, a calm tall man about 106 percent of the boy Max's height, short red hair, neat red beard, reading glasses pushed up on his forehead. Chunky oatmeal knitted cardigan over a dark green turtleneck, brown corduroy trousers, brown shoes. A small cardboard sign with blank lines in his right hand. Calm neutral standing pose, wise slight smile, facing right. No leather coat, no small dark sunglasses, not bald.
POSES (left to right): Four poses of the calm tall man: (1) turning the cardboard sign around with both hands; (2) one hand held out, opening it slowly, palm empty; (3) holding out a small brown paper cookie bag; (4) both arms forward and low, hands cupped as if catching a falling cat.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Orakel-Oma

**Shot W3-P10**

**Anhängen:** Konzeptblatt Orakel-Oma · **Posen:** 4 · **Wofür:** Reden, Regal, Sparschwein

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Orakel-Oma, a cheerful plump short old lady about as tall as the boy Max, grey curls, rosy cheeks, knowing smile. Flowery light blue dress, white apron, fluffy pink slippers, red checkered oven mitts on both hands. Holding a baking tray of round golden cookies in front of her. Neutral standing pose, facing right.
POSES (left to right): Four poses of the cheerful old lady: (1) talking, holding the baking tray with oven mitts in front of her; (2) nodding sideways toward a shelf, pointing with an oven mitt; (3) a long pause, one oven mitt pressed to her forehead, eyes closed; (4) sighing, holding out a small piggy bank with both hands.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Orakel-Oma Küche

**Shot W3-P11**

**Anhängen:** Konzeptblatt Orakel-Oma · **Posen:** 3 · **Wofür:** Kehren, Warten

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Orakel-Oma, a cheerful plump short old lady about as tall as the boy Max, grey curls, rosy cheeks, knowing smile. Flowery light blue dress, white apron, fluffy pink slippers, red checkered oven mitts on both hands. Holding a baking tray of round golden cookies in front of her. Neutral standing pose, facing right.
POSES (left to right): Three poses of the cheerful old lady: (1) bent forward, sweeping shards on the floor with a small hand brush and dustpan; (2) idle: bending to peek into the oven; (3) idle: warm smile, hands folded on her apron.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Agent Schmidt

**Shot W3-P12**

**Anhängen:** Konzeptblatt Agent Schmidt · **Posen:** 4 · **Wofür:** Reden, stumm, Kopierer

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Agent Schmidt, a stiff upright man about 106 percent of the boy Max's height, neat blond flat-top haircut, rectangular black sunglasses, thin pressed lips. Brown corduroy suit, white shirt, red bow tie, fuzzy pink slippers instead of shoes, both feet flat side by side, the slipper tips pointing forward. A softly glowing green translucent file folder under his left arm. Neutral standing pose, facing right.
POSES (left to right): Four poses of the stiff agent: (1) talking, one finger raised, chin up; (2) mouth open with no sound, pointing at his own throat, alarmed; (3) one flat hand stretched forward at waist height as if laid on a copier lid; (4) idle: straightening his bow tie.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Agent Schmidt 2

**Shot W3-P13**

**Anhängen:** Konzeptblatt Agent Schmidt · **Posen:** 4 · **Wofür:** Hausschuh, Brille, Akte

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Agent Schmidt, a stiff upright man about 106 percent of the boy Max's height, neat blond flat-top haircut, rectangular black sunglasses, thin pressed lips. Brown corduroy suit, white shirt, red bow tie, fuzzy pink slippers instead of shoes, both feet flat side by side, the slipper tips pointing forward. A softly glowing green translucent file folder under his left arm. Neutral standing pose, facing right.
POSES (left to right): Four poses of the stiff agent: (1) lifting one knee to show the fuzzy pink slipper, proud; (2) taking off the sunglasses with one hand, uncertain eyes; (3) laying the sunglasses down to his side at hip height; (4) holding out the glowing green file folder with both hands.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Schmidt-Klon

**Shot W3-P14**

**Anhängen:** Konzeptblatt Schmidt-Klon · **Posen:** 4 · **Wofür:** Locher werfen, umsehen, Hausschuh

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): The same stiff man about 106 percent of the boy Max's height, blond flat-top, rectangular black sunglasses, brown corduroy suit, red bow tie and fuzzy pink slippers, both slippers straight, holding a plain white coffee mug instead of a folder, facing right.
POSES (left to right): Four poses of the clone: (1) winding up to throw, a small office hole punch in his raised hand; (2) arm fully extended after the throw, hand open; (3) looking around over his shoulder, confused; (4) lifting one knee to show the fuzzy pink slipper.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Roboter-Hausmeister

**Shot W3-P15**

**Anhängen:** Konzeptblatt Roboter-Hausmeister · **Posen:** 4 · **Wofür:** Reden, Seite, Verbeugen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Hausmeister Modell 08/15, a bulky boxy retro robot about 104 percent of the boy Max's height, dented light grey metal body, square head with one round yellow eye light and a small speaker grille mouth. Faded blue janitor overalls over the metal body, a small empty oil can in the chest pocket, a blank name plate on the chest. A mop held upright in its right hand, the mop head resting on the floor. The round yellow eye light clearly visible. Short stubby legs that end in small black rubber wheels instead of feet. Polite slight bow, facing right. No red eye, no metal skull face, no leather jacket, no sunglasses.
POSES (left to right): Four poses of the boxy janitor robot, wheels planted: (1) talking, the speaker grille lit, mop held upright; (2) holding a torn paper page with both hands close to his round eye, reading; (3) a polite bow from the hips; (4) idle: leaning on the mop, eye dimmed.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Detektiv Deckert

**Shot W3-P16**

**Anhängen:** Konzeptblatt Detektiv Deckert · **Posen:** 4 · **Wofür:** Reden, Notizblock, Stempel

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Detektiv Deckert, a weary middle-aged detective about 106 percent of the boy Max's height, stubbly chin, tired droopy eyes. Long beige trench coat, grey wide-brimmed hat with rain dripping from the brim, dark trousers. A small notepad in his left hand, a pencil-sized flashlight in his right. Neutral standing pose, testing stare, facing right. No gun, no dark long coat with high collar, not a likeness of any actor.
POSES (left to right): Four poses of the weary detective: (1) talking, testing stare, notepad raised; (2) writing in the notepad; (3) snapping the notepad shut with one hand; (4) pressing a rubber stamp down onto something at waist height in front of him.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Herr Vier

**Shot W3-P17**

**Anhängen:** Konzeptblatt Herr Vier · **Posen:** 4 · **Wofür:** Reden, Bestellung

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Herr Vier, a short stocky serious noodle cook about as tall as the boy Max, black hair under a white cook's cap, small black moustache. White cook's jacket, white apron, white gloves with exactly four fingers each, clearly visible. A big ladle in his right hand. Standing upright, serious face, facing right.
POSES (left to right): Four poses of the noodle cook, upper body only matters, legs unchanged: (1) talking, holding up four fingers; (2) showing both open hands, serious; (3) beaming, stirring the pot with the ladle; (4) setting a noodle bowl down in front of him with both hands.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Herr Vier 2

**Shot W3-P18**

**Anhängen:** Konzeptblatt Herr Vier · **Posen:** 4 · **Wofür:** Glückskeks, weinend kochen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Herr Vier, a short stocky serious noodle cook about as tall as the boy Max, black hair under a white cook's cap, small black moustache. White cook's jacket, white apron, white gloves with exactly four fingers each, clearly visible. A big ladle in his right hand. Standing upright, serious face, facing right.
POSES (left to right): Four poses of the noodle cook, legs unchanged: (1) breaking a fortune cookie in half; (2) reading a tiny paper slip, lip trembling; (3) stirring the pot with the ladle, tears running; (4) holding out a small card with one hand, looking away.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Kabel-Kalle

**Shot W3-P19**

**Anhängen:** Konzeptblatt Kabel-Kalle · **Posen:** 4 · **Wofür:** Reden und Warten

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Kabel-Kalle, a skinny cheerful tech nerd about 104 percent of the boy Max's height, thick round glasses, messy black hair, a headset with a microphone. Mustard-yellow work vest over a striped shirt, several colorful cables wrapped around his neck like scarves, grey cargo trousers, sneakers. A screwdriver clamped in his mouth, a battered laptop under his left arm. Grinning, facing right.
POSES (left to right): Four poses of the tech nerd: (1) whispering, screwdriver in his mouth, one hand cupped beside it; (2) laughing at his own joke, eyes shut; (3) pointing sideways toward a terminal; (4) idle: typing on the laptop held on his forearm.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Kabel-Kalle 2

**Shot W3-P20**

**Anhängen:** Konzeptblatt Kabel-Kalle · **Posen:** 4 · **Wofür:** Kabel, Pfütze, Tabelle, Jubel

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Kabel-Kalle, a skinny cheerful tech nerd about 104 percent of the boy Max's height, thick round glasses, messy black hair, a headset with a microphone. Mustard-yellow work vest over a striped shirt, several colorful cables wrapped around his neck like scarves, grey cargo trousers, sneakers. A screwdriver clamped in his mouth, a battered laptop under his left arm. Grinning, facing right.
POSES (left to right): Four poses of the tech nerd: (1) crouching, plugging a cable into something at knee height; (2) staring down at the floor, horrified, hands on his head; (3) shuffling a laminated sheet back and forth in both hands; (4) excited, both fists raised.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Rebellin

**Shot W3-P21**

**Anhängen:** Konzeptblatt Rebellin · **Posen:** 3 · **Wofür:** Karton, Nudeln

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A scruffy resistance woman about 104 percent of the boy Max's height, short spiky purple hair, black sunglasses. Black leather jacket with colorful square patches, grey cargo trousers, heavy boots. Eating noodles from a paper carton with chopsticks. Neutral standing pose, facing right.
POSES (left to right): Three poses of the resistance woman: (1) holding a pizza carton out with one hand, sunglasses on, bored; (2) lifting noodles with chopsticks; (3) slurping, eyes closed.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Rebell

**Shot W3-P22**

**Anhängen:** Konzeptblatt Rebell · **Posen:** 2 · **Wofür:** Nudeln essen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A scruffy resistance man about 106 percent of the boy Max's height, red knitted beanie, black sunglasses, short brown beard. Black leather jacket with colorful square patches, a toolbelt with wrenches, dark jeans, boots. Holding a noodle carton. Neutral standing pose, facing right.
POSES (left to right): Two poses of the resistance man: (1) holding the carton up, looking into it; (2) eating from it, cheeks full.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Straßenmusiker

**Shot W3-P23**

**Anhängen:** Konzeptblatt Straßenmusiker im Regen · **Posen:** 3 · **Wofür:** Spielen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A lonely street musician about 104 percent of the boy Max's height, long grey ponytail, eyes closed, a transparent plastic rain poncho over a dark blue jacket, playing a small synthesizer keyboard on a folding stand in front of him, rain dripping from the poncho, calm devoted face, facing right.
POSES (left to right): Three poses of the street musician, feet planted: (1) both hands on the keys, eyes closed; (2) head tilted back, one hand lifted off the keys; (3) swaying to the side, playing.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Weinender Mann

**Shot W3-P24**

**Anhängen:** Konzeptblatt Weinender Mann · **Posen:** 2 · **Wofür:** Weinen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A middle-aged man about 104 percent of the boy Max's height (standing size), thinning hair, rumpled grey raincoat, sitting on a round stool, holding a bowl of noodles and crying loudly into it, tears streaming, mouth wide open, facing right.
POSES (left to right): Two poses of the crying man on his stool: (1) mouth wide open, crying into the bowl; (2) slurping noodles between sobs.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Frau mit Regenschirm

**Shot W3-P25**

**Anhängen:** Konzeptblatt Frau mit Regenschirm · **Posen:** 2 · **Wofür:** Schimpfen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A woman about as tall as the boy Max, black bob haircut, bright yellow raincoat, red rubber boots, holding an inside-out umbrella up and glaring at it with her mouth closed, lips pressed together in annoyance, rain dripping, facing right.
POSES (left to right): Two poses of the woman: (1) shaking the inside-out umbrella high, shouting; (2) stamping one boot, umbrella lowered.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## M.U.T.T.I.

**Shot W3-P26**

**Anhängen:** Konzeptblatt M.U.T.T.I. · **Posen:** 4 · **Wofür:** Reden, Herunterfahren

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): M.U.T.T.I., a huge AI machine about 180 percent of the boy Max's height hanging from the ceiling: a giant white kitchen stand mixer mounted upside down on a thick ceiling arm. One round lens eye glowing soft orange in the mixer head, two pink hair-curler-shaped antennas on top, a floral apron pattern painted on the white casing, a steel whisk attachment as a chin. Strict but caring look, facing right.
POSES (left to right): Four poses of the upside-down stand mixer machine: (1) eye bright, whisk chin lowered as if speaking; (2) eye narrowed to a slit, offended; (3) eye flickering half dark, antennas half drooped; (4) eye dark, antennas drooped, sunk lower.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Bernd

**Shot W3-P27**

**Anhängen:** Konzeptblatt Bernd · **Posen:** 3 · **Wofür:** Beleidigt

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Bernd, a grey metal cube about 29 percent of the boy Max's height with simple panel seams, a pair of big googly eyes and a yellow smiley face sticker on the front, floating two pixels above the ground with a small shadow below, slightly sulky look, facing right. No hearts, no pink, no round panels.
POSES (left to right): Three poses of the floating cube: (1) googly eyes rolled up; (2) face turned away to the side; (3) tilted, floating a bit higher.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Piepsi

**Shot W3-P28**

**Anhängen:** Konzeptblatt Piepsi · **Posen:** 4 · **Wofür:** Hochfahren, Piepen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Piepsi, a small round cleaning robot about 32 percent of the boy Max's height shaped like a dented white bucket on three little wheels, one big round blue lens eye, a tiny antenna with a red tip, a crumpled black bowler hat on top, cheeky look, facing right.
POSES (left to right): Four poses of the small cleaning robot: (1) slumped and rusty, eye dark; (2) straightening up, rust flakes falling; (3) upright, eye lit blue, hat popped up; (4) tilted to one side, antenna blinking, angry eye.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Opa als Hologramm

**Shot W3-P29**

**Anhängen:** Konzeptblatt Opa als Hologramm · **Posen:** 2 · **Wofür:** Flehen

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
POSES (left to right): Two poses of the tiny hologram grandpa: (1) kneeling, both hands raised pleading; (2) hands clasped, looking up.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Morphäus 3

**Shot W3-P30**

**Anhängen:** Konzeptblatt Morphäus, Pixels Figurenblatt · **Posen:** 1 · **Wofür:** Pixel auffangen und halten

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Morphäus, a calm tall man about 106 percent of the boy Max's height, short red hair, neat red beard, reading glasses pushed up on his forehead. Chunky oatmeal knitted cardigan over a dark green turtleneck, brown corduroy trousers, brown shoes. A small cardboard sign with blank lines in his right hand. Calm neutral standing pose, wise slight smile, facing right. No leather coat, no small dark sunglasses, not bald.
POSES (left to right): One pose of the calm tall man holding the soaking wet tomcat in both arms against his chest, the cat smug and annoyed.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Max Labor

**Shot W3-P31**

**Anhängen:** Max' Figurenblatt, Portalgerät · **Posen:** 2 · **Wofür:** Portalgerät abfeuern

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
POSES (left to right): Two poses of the boy Max: (1) aiming the white handheld gadget with both hands, one eye squinted; (2) a spark at the tip, leaning back from the recoil, surprised.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Detektiv Deckert 2

**Shot W3-P32**

**Anhängen:** Konzeptblatt Detektiv Deckert · **Posen:** 3 · **Wofür:** Regen zählen (Ruhe-Schleife unter dem Vordach)

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Detektiv Deckert, a weary middle-aged detective about 106 percent of the boy Max's height, stubbly chin, tired droopy eyes. Long beige trench coat, grey wide-brimmed hat with rain dripping from the brim, dark trousers. A small notepad in his left hand, a pencil-sized flashlight in his right. Neutral standing pose, testing stare, facing right. No gun, no dark long coat with high collar, not a likeness of any actor.
POSES (left to right): Three poses of the weary detective under the awning: (1) looking up at the rain, counting, one finger raised; (2) two fingers raised, lips moving; (3) writing a tally mark in the notepad.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

# Bewegungen

Schlüsselposen für Animationen, die im Spiel noch fehlen. Das Blatt anhängen, das beim Block steht.
Die Zeitmarken gelten für etwa 10 Bilder pro Sekunde; Zwischenbilder, Timing und Schleife baut Claude
in Aseprite oder aus dem 3D-Clip. Eine misslungene Pose wird mit Maske nachgebessert.

## Schwarze Katze: Zweimal vorbeilaufen

**Shot W3-B01**

**Anhängen:** das fertige Konzeptblatt von Schwarze Katze · **Bilder:** 8 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A sleek pure black cat about 25 percent of the boy Max's height, slim body, yellow-green eyes, no collar, walking calmly in profile with its tail straight up, facing right. Clearly different from the tomcat: smaller, slim, all black, no stripes, no collar (bleibt schwarz).
START: From the neutral pose on the attached concept sheet of Schwarze Katze. Keep the clean concept-art style of that sheet, not pixel art.
MANNER (applies to every frame): calm walk with the tail straight up, same paw first in every cycle.
FRAMES: exactly 8 frames side by side, left to right, one complete cycle of about 0.8 s at 10 frames per second: (1) contact: near leg forward and straight, only its heel touching the ground, toes up; far leg stretched back, only its toes touching; far arm swung forward, near arm swung back; body at middle height; (2) down: near foot flat on the ground, near knee bent and carrying the weight, body at its lowest; far foot lifted just off the ground behind, far knee bent; (3) passing: near leg straight and vertical under the hips; far leg bent, its foot lifted to ankle height and swinging forward right beside the near leg; both arms close to the body; body high; (4) up: near foot pushing off on its toes behind the body; far leg swinging forward, almost straight, its foot just above the ground; body at its highest; (5) contact: far leg forward and straight, only its heel touching the ground; near leg stretched back, only its toes touching; near arm swung forward, far arm swung back; body at middle height; (6) down: far foot flat, far knee bent and carrying the weight, body at its lowest; near foot lifted just off the ground behind; (7) passing: far leg straight under the hips; near leg bent, its foot lifted to ankle height and swinging forward beside the far leg; body high; (8) up: far foot pushing off on its toes; near leg swinging forward, foot just above the ground; body at its highest, leading back into frame 1.
LEGS: 'near' means the leg or arm closer to the viewer, 'far' the one on the other side of the body. Draw the far legs and the far arm one shade darker and partly behind the body, so the two sides can never be confused. Every frame must differ visibly from its neighbours; frames 5 to 8 repeat frames 1 to 4 with the sides swapped, they are never copies of them.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: frame 8 leads straight back into frame 1, so the loop closes seamlessly; do not draw frame 1 twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

**Zweiter Durchgang**, wenn die Bilder 5 bis 8 nur Kopien von 1 bis 4 sind (Toadi, Minka, 15. November 2026): das erzeugte Bild anhängen und nur die hintere Hälfte neu zeichnen lassen.

```text
FIX: The attached sheet shows one walking cycle in 8 frames, but frames 5 to 8 are copies of frames 1 to 4 with the same legs in front. Keep frames 1 to 4 exactly as they are, pixel for pixel. Redraw only frames 5 to 8: each one is the frame four places earlier with the legs on the two sides swapped. Wherever a near leg (lighter, in front of the body) was reaching forward in frame 1, the far leg (one shade darker, partly behind the body) reaches forward in frame 5, and the near leg is the one stretched back; the same for frames 6, 7 and 8. Arms or front legs swap the same way. Body, head, tail, clothes and props stay exactly as in frames 1 to 4.
CHECK: compare frame 1 and frame 5: the darker leg must be in front in one and behind in the other. If they look the same, the frame is wrong.
SPACING: the same 8 equal columns with clear magenta gaps as in the attached sheet, nothing overlaps the next frame.
NEGATIVE: no new poses for frames 1 to 4, no change of style, size, colors or baseline, no pixel art, no checkerboard, no text
```

## Max als Ente: Watscheln

**Shot W3-B02**

**Anhängen:** Max' Figurenbogen (bis dahin sein Konzeptblatt) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
START: From the neutral pose on the attached concept sheet of Max als Ente. Keep the clean concept-art style of that sheet, not pixel art.
MANNER (applies to every frame): the duck in the slate blue-grey hoodie waddles in place, rocking from side to side, beak opening for a quack.
FRAMES: exactly 8 frames side by side, left to right, one complete cycle of about 0.8 s at 10 frames per second: (1) contact: near leg forward and straight, only its heel touching the ground, toes up; far leg stretched back, only its toes touching; far arm swung forward, near arm swung back; body at middle height; (2) down: near foot flat on the ground, near knee bent and carrying the weight, body at its lowest; far foot lifted just off the ground behind, far knee bent; (3) passing: near leg straight and vertical under the hips; far leg bent, its foot lifted to ankle height and swinging forward right beside the near leg; both arms close to the body; body high; (4) up: near foot pushing off on its toes behind the body; far leg swinging forward, almost straight, its foot just above the ground; body at its highest; (5) contact: far leg forward and straight, only its heel touching the ground; near leg stretched back, only its toes touching; near arm swung forward, far arm swung back; body at middle height; (6) down: far foot flat, far knee bent and carrying the weight, body at its lowest; near foot lifted just off the ground behind; (7) passing: far leg straight under the hips; near leg bent, its foot lifted to ankle height and swinging forward beside the far leg; body high; (8) up: far foot pushing off on its toes; near leg swinging forward, foot just above the ground; body at its highest, leading back into frame 1.
LEGS: 'near' means the leg or arm closer to the viewer, 'far' the one on the other side of the body. Draw the far legs and the far arm one shade darker and partly behind the body, so the two sides can never be confused. Every frame must differ visibly from its neighbours; frames 5 to 8 repeat frames 1 to 4 with the sides swapped, they are never copies of them.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: frame 8 leads straight back into frame 1, so the loop closes seamlessly; do not draw frame 1 twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

**Zweiter Durchgang**, wenn die Bilder 5 bis 8 nur Kopien von 1 bis 4 sind (Toadi, Minka, 15. November 2026): das erzeugte Bild anhängen und nur die hintere Hälfte neu zeichnen lassen.

```text
FIX: The attached sheet shows one walking cycle in 8 frames, but frames 5 to 8 are copies of frames 1 to 4 with the same legs in front. Keep frames 1 to 4 exactly as they are, pixel for pixel. Redraw only frames 5 to 8: each one is the frame four places earlier with the legs on the two sides swapped. Wherever a near leg (lighter, in front of the body) was reaching forward in frame 1, the far leg (one shade darker, partly behind the body) reaches forward in frame 5, and the near leg is the one stretched back; the same for frames 6, 7 and 8. Arms or front legs swap the same way. Body, head, tail, clothes and props stay exactly as in frames 1 to 4.
CHECK: compare frame 1 and frame 5: the darker leg must be in front in one and behind in the other. If they look the same, the frame is wrong.
SPACING: the same 8 equal columns with clear magenta gaps as in the attached sheet, nothing overlaps the next frame.
NEGATIVE: no new poses for frames 1 to 4, no change of style, size, colors or baseline, no pixel art, no checkerboard, no text
```

## Pixel: Schacht kriechen

**Shot W3-B03**

**Anhängen:** Pixels Figurenbogen (bis dahin sein Konzeptblatt) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the tomcat exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
MANNER (applies to every frame): From the tomcat's reference sheet: the tomcat crawls flat on his belly through a narrow metal vent, front paws pulling, hind legs pushing, ears flat.
FRAMES: exactly 8 frames side by side, left to right, one complete cycle of about 0.8 s at 10 frames per second: (1) near front leg and far hind leg reaching forward and just touching the ground; near hind leg and far front leg stretched back on their toes; body level; (2) near front and far hind legs carrying the weight, body at its lowest; near hind and far front paws lifted just off the ground; (3) near front and far hind legs straight under the body; near hind and far front legs bent and swinging forward past them; body high; (4) near front and far hind legs pushing off behind; near hind and far front legs reaching forward; body at its highest; (5) far front leg and near hind leg reaching forward and just touching the ground; far hind leg and near front leg stretched back on their toes; body level; (6) far front and near hind legs carrying the weight, body at its lowest; the other two paws lifted; (7) far front and near hind legs straight under the body; near front and far hind legs swinging forward past them; body high; (8) far front and near hind legs pushing off behind; near front and far hind legs reaching forward; leads back into frame 1.
LEGS: 'near' means the leg or arm closer to the viewer, 'far' the one on the other side of the body. Draw the far legs and the far arm one shade darker and partly behind the body, so the two sides can never be confused. Every frame must differ visibly from its neighbours; frames 5 to 8 repeat frames 1 to 4 with the sides swapped, they are never copies of them.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: frame 8 leads straight back into frame 1, so the loop closes seamlessly; do not draw frame 1 twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

**Zweiter Durchgang**, wenn die Bilder 5 bis 8 nur Kopien von 1 bis 4 sind (Toadi, Minka, 15. November 2026): das erzeugte Bild anhängen und nur die hintere Hälfte neu zeichnen lassen.

```text
FIX: The attached sheet shows one walking cycle in 8 frames, but frames 5 to 8 are copies of frames 1 to 4 with the same legs in front. Keep frames 1 to 4 exactly as they are, pixel for pixel. Redraw only frames 5 to 8: each one is the frame four places earlier with the legs on the two sides swapped. Wherever a near leg (lighter, in front of the body) was reaching forward in frame 1, the far leg (one shade darker, partly behind the body) reaches forward in frame 5, and the near leg is the one stretched back; the same for frames 6, 7 and 8. Arms or front legs swap the same way. Body, head, tail, clothes and props stay exactly as in frames 1 to 4.
CHECK: compare frame 1 and frame 5: the darker leg must be in front in one and behind in the other. If they look the same, the frame is wrong.
SPACING: the same 8 equal columns with clear magenta gaps as in the attached sheet, nothing overlaps the next frame.
NEGATIVE: no new poses for frames 1 to 4, no change of style, size, colors or baseline, no pixel art, no checkerboard, no text
```

## Bernd: Beleidigt davonschweben

**Shot W3-B04**

**Anhängen:** das fertige Konzeptblatt von Bernd · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Bernd, a grey metal cube about 29 percent of the boy Max's height with simple panel seams, a pair of big googly eyes and a yellow smiley face sticker on the front, floating two pixels above the ground with a small shadow below, slightly sulky look, facing right. No hearts, no pink, no round panels.
START: From the neutral pose on the attached concept sheet of Bernd. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: the cube rolls his googly eyes upward; (2) 0.6 s: turns his face away and floats slowly up and off to the right.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: pose 2 is the final frame and is held; it must read as a calm, complete pose.
CAMERA: static, strict side view, starts facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Piepsi: Hochfahren

**Shot W3-B05**

**Anhängen:** das fertige Konzeptblatt von Piepsi · **Bilder:** 8 · **Ablauf:** einmalig

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Piepsi, a small round cleaning robot about 32 percent of the boy Max's height shaped like a dented white bucket on three little wheels, one big round blue lens eye, a tiny antenna with a red tip, a crumpled black bowler hat on top, cheeky look, facing right.
START: From the neutral pose on the attached concept sheet of Piepsi, starting from the rusty version. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (3 key poses of a 8-frame animation of about 0.8 s): (1) 0.0 s: he shakes off rust flakes; (2) 0.4 s: straightens up on his three wheels; (3) 0.8 s: his blue eye lights up and his bowler hat pops up.
FRAMES: draw all 8 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: pose 3 is the final frame and is held; it must read as a calm, complete pose.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Piepsi: Piepen

**Shot W3-B06**

**Anhängen:** das fertige Konzeptblatt von Piepsi · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Piepsi, a small round cleaning robot about 32 percent of the boy Max's height shaped like a dented white bucket on three little wheels, one big round blue lens eye, a tiny antenna with a red tip, a crumpled black bowler hat on top, cheeky look, facing right.
START: From the neutral pose on the attached concept sheet of Piepsi. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 4-frame animation of about 0.4 s): (1) 0.0 s: he wobbles from side to side on his wheels, antenna tip blinking red, blue eye flashing angrily, at one end of the movement; (2) 0.2 s: the same action at the opposite end of the movement.
FRAMES: draw all 4 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## M.U.T.T.I.: Sprechen

**Shot W3-B07**

**Anhängen:** das fertige Konzeptblatt von M.U.T.T.I. · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): M.U.T.T.I., a huge AI machine about 180 percent of the boy Max's height hanging from the ceiling: a giant white kitchen stand mixer mounted upside down on a thick ceiling arm. One round lens eye glowing soft orange in the mixer head, two pink hair-curler-shaped antennas on top, a floral apron pattern painted on the white casing, a steel whisk attachment as a chin. Strict but caring look, facing right.
START: From the neutral pose on the attached concept sheet of M.U.T.T.I.. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 4-frame animation of about 0.4 s): (1) 0.0 s: the orange lens eye pulses brighter and dimmer; (2) 0.2 s: the whisk chin wobbles up and down.
FRAMES: draw all 4 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
HOLD STILL: casing and antennas stay still.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## M.U.T.T.I.: Herunterfahren

**Shot W3-B08**

**Anhängen:** das fertige Konzeptblatt von M.U.T.T.I. · **Bilder:** 8 · **Ablauf:** einmalig

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): M.U.T.T.I., a huge AI machine about 180 percent of the boy Max's height hanging from the ceiling: a giant white kitchen stand mixer mounted upside down on a thick ceiling arm. One round lens eye glowing soft orange in the mixer head, two pink hair-curler-shaped antennas on top, a floral apron pattern painted on the white casing, a steel whisk attachment as a chin. Strict but caring look, facing right.
START: From the neutral pose on the attached concept sheet of M.U.T.T.I.. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (4 key poses of a 8-frame animation of about 0.8 s): (1) 0.0 s: the orange eye flickers and dims to dark; (2) 0.3 s: the curler antennas droop; (3) 0.5 s: the machine sinks a few pixels on its ceiling arm; (4) 0.8 s: a small puff of steam escapes.
FRAMES: draw all 8 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: pose 4 is the final frame and is held; it must read as a calm, complete pose (ends on the dark version).
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Roboter-Hausmeister: Wischen

**Shot W3-B09**

**Anhängen:** das fertige Konzeptblatt von Roboter-Hausmeister · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Hausmeister Modell 08/15, a bulky boxy retro robot about 104 percent of the boy Max's height, dented light grey metal body, square head with one round yellow eye light and a small speaker grille mouth. Faded blue janitor overalls over the metal body, a small empty oil can in the chest pocket, a blank name plate on the chest. A mop held upright in its right hand, the mop head resting on the floor. The round yellow eye light clearly visible. Short stubby legs that end in small black rubber wheels instead of feet. Polite slight bow, facing right. No red eye, no metal skull face, no leather jacket, no sunglasses.
START: From the neutral pose on the attached concept sheet of Roboter-Hausmeister. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: he mops the floor in slow circles; (2) 0.3 s: the mop head moving in a round path in front of him, upper body swaying slightly, yellow eye blinking once.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
HOLD STILL: feet stay planted.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Agent Schmidt: Kopieren

**Shot W3-B10**

**Anhängen:** nichts (Effekt) · **Bilder:** 8 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Agent Schmidt in brown corduroy suit, red bow tie and pink slippers lays one hand on a grey office photocopier, a white flash runs under the lid, an identical copy of him slides out of the output tray and stands up, 192x128, 8 frames, plays once, over the office corridor.
FRAMES: 8 frames side by side, about 0.8 s at 10 frames per second, plays once, each frame 192x128 pixels in the game.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Verwandlung: Effekt

**Shot W3-B11**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A short green digital glitch of square pixels flickering around an inventory item and dissolving, 64x64, 6 frames, plays once, over the inventory slot.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, plays once, each frame 64x64 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Portal: Effekt

**Shot W3-B12**

**Anhängen:** nichts (Effekt) · **Bilder:** 8 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A round shimmering white-green hole opens in a white wall, shows a cozy living room with an old man on a brown sofa holding a teacup, then shrinks shut, 96x128, 8 frames, plays once, over Testkammer 1.
FRAMES: 8 frames side by side, about 0.8 s at 10 frames per second, plays once, each frame 96x128 pixels in the game.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Regen: Effekt

**Shot W3-B13**

**Anhängen:** nichts (Effekt) · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Thin pale cyan rain streaks falling diagonally from upper left to lower right, small splashes on the floor, 640x360 tileable, 4 frames, loops, over the Unterstadt and over simulation rooms when the tomcat floods the cooling.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 640x360 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Schnee: Effekt

**Shot W3-B14**

**Anhängen:** nichts (Effekt) · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Soft white snowflakes of one or two pixels drifting slowly down, 640x360 tileable, 4 frames, loops, over the Kern and simulation rooms while the window is open, and below the open window in the base.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 640x360 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Hologramm: Effekt

**Shot W3-B15**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A cone of flickering blue light with horizontal scanlines projected upward from a small lens on top of Piepsi, 64x96, 6 frames, loops, in the base below Grandpa's hologram.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 64x96 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Unterstadt: Fliegende Autos

**Shot W3-B16**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A small boxy flying car seen from the side, flying to the right, two cyan headlights and a magenta tail light, a short glowing exhaust flicker, a tiny wobble up and down.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 48x16 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Unterstadt: Nudeltopf dampft

**Shot W3-B17**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Unterstadt); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the steam rising from the big pot on the noodle stall counter, matching the attached background crop: white wisps curl up and drift apart in the rain.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 40x48 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Unterstadt: Neonschild mit Wackelkontakt

**Shot W3-B18**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Unterstadt); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A blank neon sign in magenta and cyan tubes, matching the attached background crop: one tube flickers off and on twice, a small spark at its end, the other tube stays lit.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 64x32 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Straßenmusiker: Spielen

**Shot W3-B19**

**Anhängen:** das fertige Konzeptblatt von Straßenmusiker · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A lonely street musician about 104 percent of the boy Max's height, long grey ponytail, eyes closed, a transparent plastic rain poncho over a dark blue jacket, playing a small synthesizer keyboard on a folding stand in front of him, rain dripping from the poncho, calm devoted face, facing right.
START: From the neutral pose on the attached concept sheet of Straßenmusiker. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: he plays the small synthesizer with eyes closed, swaying slowly; (2) 0.3 s: fingers moving over the keys, rain dripping from the poncho.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
HOLD STILL: feet stay planted.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Weinender Mann: Weinen

**Shot W3-B20**

**Anhängen:** das fertige Konzeptblatt von Weinender Mann · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A middle-aged man about 104 percent of the boy Max's height (standing size), thinning hair, rumpled grey raincoat, sitting on a round stool, holding a bowl of noodles and crying loudly into it, tears streaming, mouth wide open, facing right.
START: From the neutral pose on the attached concept sheet of Weinender Mann. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (3 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: he sobs into his noodle bowl on the stool; (2) 0.2 s: shoulders shaking, tears dripping into the bowl; (3) 0.4 s: slurps once.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
HOLD STILL: the stool stays in place.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Frau mit Regenschirm: Schimpfen

**Shot W3-B21**

**Anhängen:** das fertige Konzeptblatt von Frau mit Regenschirm · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): A woman about as tall as the boy Max, black bob haircut, bright yellow raincoat, red rubber boots, holding an inside-out umbrella up and glaring at it with her mouth closed, lips pressed together in annoyance, rain dripping, facing right.
START: From the neutral pose on the attached concept sheet of Frau mit Regenschirm. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: she shakes the inside-out umbrella at the sky and shouts; (2) 0.3 s: stamps one red boot, rain splashing.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Apothekengasse: Ratte huscht

**Shot W3-B22**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A small grey rat with a long tail scurrying to the right along the wet bottom of a wall, stopping once to sniff, then running on.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, plays once, each frame 24x12 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is empty.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Apothekengasse: Automat scannt

**Shot W3-B23**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Apothekengasse); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the big round scanner lens of the pharmacy vending machine, matching the attached background crop: a green light ring sweeps around the lens and pulses once.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 32x32 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Widerstandsbasis: Großrechner

**Shot W3-B24**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Widerstandsbasis); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the two tape reels and the round yellow lamp of the old mainframe cabinet, matching the attached background crop: the reels turn in small steps in opposite directions, the lamp blinks.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 40x56 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Kühlung: Ventilator

**Shot W3-B25**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Kühlung); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the round fan behind the grille of the cooling unit, matching the attached background crop: the blades turn, frost glints on the grille, the status light blinks.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 32x32 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Stadtstraße: Vogelschwarm im Takt

**Shot W3-B26**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Five identical small black birds flying to the right in a perfect V, all flapping in exact sync like a copied animation.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 64x24 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Küche der Orakel-Oma: Eieruhr

**Shot W3-B27**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Küche der Orakel-Oma); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the wind-up kitchen timer shaped like a white hen, matching the attached background crop: it wobbles a little left and right with each tick.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 16x20 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Büroturm, 50. Stock: Klone tippen

**Shot W3-B28**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Büroturm, 50. Stock); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A strip of identical blond men in brown corduroy suits and sunglasses at desks far back in the corridor, matching the attached background crop: they type in exact sync, every head turns at the same moment.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 120x60 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Kern von M.U.T.T.I.: Lichtband

**Shot W3-B29**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Kern von M.U.T.T.I.); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A soft orange light band running around the curved white wall of the server hall, matching the attached background crop: a brighter segment travels from left to right.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 200x12 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Roboter-Hausmeister: Rollen

**Shot W3-B30**

**Anhängen:** das fertige Konzeptblatt von Roboter-Hausmeister · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Hausmeister Modell 08/15, a bulky boxy retro robot about 104 percent of the boy Max's height, dented light grey metal body, square head with one round yellow eye light and a small speaker grille mouth. Faded blue janitor overalls over the metal body, a small empty oil can in the chest pocket, a blank name plate on the chest. A mop held upright in its right hand, the mop head resting on the floor. The round yellow eye light clearly visible. Short stubby legs that end in small black rubber wheels instead of feet. Polite slight bow, facing right. No red eye, no metal skull face, no leather jacket, no sunglasses.
START: From the neutral pose on the attached concept sheet of Roboter-Hausmeister. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: he rolls forward on the small rubber wheels under his stubby legs, body bobbing slightly, mop held upright; (2) 0.3 s: the page held in the other hand.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
HOLD STILL: in place.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Roboter-Hausmeister: Arm drehen

**Shot W3-B31**

**Anhängen:** das fertige Konzeptblatt von Roboter-Hausmeister · **Bilder:** 4 · **Ablauf:** einmalig

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Hausmeister Modell 08/15, a bulky boxy retro robot about 104 percent of the boy Max's height, dented light grey metal body, square head with one round yellow eye light and a small speaker grille mouth. Faded blue janitor overalls over the metal body, a small empty oil can in the chest pocket, a blank name plate on the chest. A mop held upright in its right hand, the mop head resting on the floor. The round yellow eye light clearly visible. Short stubby legs that end in small black rubber wheels instead of feet. Polite slight bow, facing right. No red eye, no metal skull face, no leather jacket, no sunglasses.
START: From the neutral pose on the attached concept sheet of Roboter-Hausmeister. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 4-frame animation of about 0.4 s): (1) 0.0 s: just starting: he slowly rotates his freshly oiled left arm in a full circle at the shoulder, yellow eye brightening happily; (2) 0.4 s: the same action completed.
FRAMES: draw all 4 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: pose 2 is the final frame and is held; it must read as a calm, complete pose.
HOLD STILL: feet stay planted.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Piepsi: Drucken

**Shot W3-B32**

**Anhängen:** das fertige Konzeptblatt von Piepsi · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Piepsi, a small round cleaning robot about 32 percent of the boy Max's height shaped like a dented white bucket on three little wheels, one big round blue lens eye, a tiny antenna with a red tip, a crumpled black bowler hat on top, cheeky look, facing right.
START: From the neutral pose on the attached concept sheet of Piepsi. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: a thin slot opens in his bucket body and a small laminated sheet slides out with a rattle; (2) 0.6 s: his eye blinking with effort.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: pose 2 is the final frame and is held; it must read as a calm, complete pose (ends with the sheet hanging out).
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Pastillenautomat: Fächer öffnen

**Shot W3-B33**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Pastillenautomat); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the two dispensing compartments and the round scanner lens of the pharmacy vending machine, matching the attached background crop: the lens lights up green, then both little flaps slide open, one showing a blue tin, the other a red tin.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, plays once, each frame 96x64 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Glastür Büroturm: Reden

**Shot W3-B34**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Glastür Büroturm); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the small grey intercom plate beside the glass entrance door, matching the attached background crop: its speaker holes light up green in rhythm as if talking, a small LED blinks.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 32x24 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Bürokopierer: Rattern

**Shot W3-B35**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Bürokopierer); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the grey office photocopier, matching the attached background crop: it shakes a little, a white light bar runs under the lid, a sheet flutters in the output tray.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 64x56 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Testkammer 3: Tür und Lautsprecher

**Shot W3-B36**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Testkammer 3); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the round wall speaker of the white test chamber, matching the attached background crop: the grille snaps shut like a closed mouth, a small spark, then it sits sulking.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, plays once, each frame 48x48 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Piepsi: Fahren

**Shot W3-B37**

**Anhängen:** das fertige Konzeptblatt von Piepsi · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Piepsi, a small round cleaning robot about 32 percent of the boy Max's height shaped like a dented white bucket on three little wheels, one big round blue lens eye, a tiny antenna with a red tip, a crumpled black bowler hat on top, cheeky look, facing right.
START: From the neutral pose on the attached concept sheet of Piepsi. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (2 key poses of a 4-frame animation of about 0.4 s): (1) 0.0 s: he drives forward on his three little wheels; (2) 0.2 s: the bucket body bobbing and tilting slightly from side to side, bowler hat wobbling.
FRAMES: draw all 4 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
HOLD STILL: in place.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Küche der Orakel-Oma: Küchenradio spricht

**Shot W3-B38**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Küche der Orakel-Oma); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the small kitchen radio on the shelf, matching the attached background crop: its speaker grille glows warm in rhythm and a small green dial light blinks, as if a voice speaks from it.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 56x28 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Küche der Orakel-Oma: Kuckucksuhr ruft

**Shot W3-B39**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Küche der Orakel-Oma); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 8 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the wooden cuckoo clock, matching the attached background crop: the little door opens, a tiny yellow bird slides out, opens its beak twice and slides back, the door closes.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 8 frames side by side, about 0.8 s at 10 frames per second, plays once, each frame 36x30 pixels in the game.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Laboreingang: Kartenleser blinkt

**Shot W3-B40**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Laboreingang); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the wall-mounted card reader, matching the attached background crop: its small red light blinks slowly.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 28x38 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Testkammer 1: Lautsprecher spricht

**Shot W3-B41**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Testkammer 1); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the round ceiling speaker, matching the attached background crop: the grille glows soft orange and trembles in rhythm while M.U.T.T.I. speaks.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 39x23 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Testkammer 2: Lautsprecher spricht

**Shot W3-B42**

**Anhängen:** nichts (Effekt) · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: The same ceiling speaker in chamber 2: the grille glows soft orange and trembles in rhythm.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 39x23 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Testkammer 3: Lautsprecher spricht

**Shot W3-B43**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Testkammer 3); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the big round wall speaker, matching the attached background crop: the grille glows soft orange and trembles in rhythm.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 29x49 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Testkammer 3: Tür redet

**Shot W3-B44**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Testkammer 3); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the small control panel beside the exit door, matching the attached background crop: three tiny green lights blink in a speaking rhythm.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 20x36 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Max: Verwandlung in die Ente

**Shot W3-B45**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A green digital glitch of square pixels flickering around a standing figure and dissolving, horizontal scan streaks.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, plays once, each frame 96x200 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Büroturm, 50. Stock: Terminal spricht

**Shot W3-B46**

**Anhängen:** den passenden Ausschnitt aus dem fertigen Hintergrund (Büroturm, 50. Stock); das Ergebnis danach mit `tools/pixelieren.py` auf die Farben des Raums bringen · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Only the small green-screen terminal on the side table, matching the attached background crop: short green text lines scroll up and a cursor blinks while the tomcat's hints appear.
OVERLAY: the crop only shows where the effect sits, its size, light and colors; draw only the moving part named above on the magenta background, not the walls, furniture or anything else from the crop, so it can be laid exactly over the painted spot.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 30x24 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## M.U.T.T.I.: Dampfseufzer

**Shot W3-B47**

**Anhängen:** nichts (Effekt) · **Bilder:** 4 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A long soft puff of white steam escaping sideways from a machine joint, curling and fading, transparent background.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, plays once, each frame 48x32 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

# Gegenstände

Je Sammelbild den Block komplett in Gemini kopieren und Max' Konzeptblatt als Stilvorlage
anhängen, keine Skizze. Umrechnen mit `tools/figur.py` (Endesga-Palette), Ausschneiden je Zelle.

## Verwandlung (2×4)

**Shot W3-G01**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 2x4 grid, each simulation item directly left of its reality form, same scale: a cream recipe card with neat blank handwriting lines \| a golden fortune cookie with a white paper slip sticking out; a glowing green digital file icon \| a thick brown paper folder with a metal clip and a blank red round stamp mark; a glowing green key built from code symbols \| a white plastic key card with a magnetic stripe; a small brown paper cookie bag, open at the top, full of round pale cinnamon cookies \| the same paper bag full of bone-shaped dog biscuits.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Kekse-Zustände (1×2)

**Shot W3-G02**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x2 grid, same small brown paper cookie bag both times: the bag with round cookies, pale, dull and dry; the same bag with golden oven-warm cookies and a little steam.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Unterstadt (2×3)

**Shot W3-G03**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 2x3 grid, same scale: a small flat round red pharmacy tin with a green cross on the lid, open, one shiny red lozenge inside; the same tin in blue with one blue lozenge; a plain white office coffee mug; a torn phone book page with blank columns; a small paper slip with three stripes, red with circle, green with triangle, yellow with square; a laminated sheet with a table of cat paw symbols.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Labor (1×5)

**Shot W3-G04**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x5 grid, same scale: a white handheld science gadget with an orange tip and a small red empty-battery light; a yellow rubber chicken; the same yellow rubber chicken with a faint red glow around it; an elongated orange energy cell shaped like an oversized battery, glowing; the same cell dark grey and covered in frost.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Omas Sparschwein (1×3, Szenen-Sprites für Rätsel 4, kein Inventar)

**Shot W3-G05**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x3 grid: a blue ceramic piggy bank with a white flower pattern and a coin slot; a small rolled recipe slip tied with string; a small heap of blue ceramic shards.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Locher (1×2, Szenen-Sprites für das Zeitlupen-Ausweichen im Büroturm, kein Inventar)

**Shot W3-G06**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x2 grid: a grey metal office hole punch, side view; a small puff of round white paper confetti dots.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Deko Welt 3 (3×3)

**Shot W3-G07**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 3x3 grid, same scale: a perfectly straight silver fork; a stack of greasy pizza boxes; a cardboard cake with a painted candle; a corkboard with pinned charts; a white paper origami unicorn; a towel on a wall hook; a small synthesizer keyboard on a folding stand; a bulky old mainframe cabinet with two tape reels and a round yellow lamp; a wooden cuckoo clock with its little door open and a small bird.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

# Nahansichten und Tafeln

Nichts anhängen. Die Schrift setzt Claude danach als Pixelschrift ein.

## Telefonbuchseite (Rätsel 8)

**Shot W3-N01**

```text
STYLE: Close-up illustration for a 2D point-and-click adventure game in the style of classic 1990s adventure games, warm hand-painted look, 16:9, 640x360, the object fills the whole frame, no floor, no characters, light from upper left. No text, no letters, no numbers, all lines and fields left blank.
SUBJECT: Close-up of a single phone book page torn out along its left edge, lying slightly crooked on a wet metal shelf inside a phone booth, filling the frame; thin paper printed in four narrow columns, each column a dense stack of blank ruled entry lines with a small blank header bar on top; the third column is one long unbroken run of identical blank entries from top to bottom, faintly highlighted with a smudged pencil bracket; a few water drops on the paper, cyan light from the phone booth.
PALETTE: dim cyberpunk interior palette of deep navy and concrete grey, bright accents only in neon magenta and neon cyan from screens and tubes, damp walls, a few drips, no street, no sky. Color anchors, approximate: deep navy #181425, concrete grey #3a4466, damp blue-grey #5a6988, neon magenta #ff4fd8, neon cyan #3ff7ff.
NEGATIVE: no text, letters, numbers or symbols that could be read, no characters, no hands unless described, no floor, no frame, no photorealism, no watermark
```

## Akte (Regel 1)

**Shot W3-N02**

```text
STYLE: Close-up illustration for a 2D point-and-click adventure game in the style of classic 1990s adventure games, warm hand-painted look, 16:9, 640x360, the object fills the whole frame, no floor, no characters, light from upper left. No text, no letters, no numbers, all lines and fields left blank.
SUBJECT: Close-up of an opened file folder lying on a tidy office desk, filling the frame; the folder glows softly white-green at its edges like a computer file; left page: a blank title bar at the top, below it four empty ruled lines, at the bottom right a large round red stamp with an empty center; right page: a stack of report sheets held by a paper clip, two short empty ruled lines with wide spacing, the rest of the page empty; plenty of clean empty paper for writing.
PALETTE: overly clean interior palette with a faint green tint, even shadowless-looking light, no dirt anywhere, slightly too symmetrical, no sky. Color anchors, approximate: clean grey #c0cbdc, white #ffffff, faint green tint #63c74d, pale wood #e4a672.
NEGATIVE: no text, letters, numbers or symbols that could be read, no characters, no hands unless described, no floor, no frame, no photorealism, no watermark
```

## Kochbuch (Regel 2)

**Shot W3-N03**

```text
STYLE: Close-up illustration for a 2D point-and-click adventure game in the style of classic 1990s adventure games, warm hand-painted look, 16:9, 640x360, the object fills the whole frame, no floor, no characters, light from upper left. No text, no letters, no numbers, all lines and fields left blank.
SUBJECT: Close-up of a thick old kitchen appliance manual lying open on a wooden kitchen table with a checked tablecloth edge, filling the frame; left page: a neat line drawing of a stand mixer with arrows to its parts; right page: a short blank heading bar at the top, below it two empty lines underlined twice in red pen, and further down a small pale yellow boxed warning note with three empty lines; a little flour dust and a cookie crumb on the table.
PALETTE: overly clean interior palette with a faint green tint, even shadowless-looking light, no dirt anywhere, slightly too symmetrical, no sky. Color anchors, approximate: clean grey #c0cbdc, white #ffffff, faint green tint #63c74d, pale wood #e4a672.
NEGATIVE: no text, letters, numbers or symbols that could be read, no characters, no hands unless described, no floor, no frame, no photorealism, no watermark
```

## Kritzelei (Regel 3)

**Shot W3-N04**

```text
STYLE: Close-up illustration for a 2D point-and-click adventure game in the style of classic 1990s adventure games, warm hand-painted look, 16:9, 640x360, the object fills the whole frame, no floor, no characters, light from upper left. No text, no letters, no numbers, all lines and fields left blank.
SUBJECT: Close-up of a white wall panel near the floor of a clean test chamber, part of an orange warning stripe along the bottom edge, filling the frame; on the left two thirds a large clean empty area of white panel with three long shaky black felt-tip underlines beneath it, and below them a small childlike felt-tip drawing of a cake with a candle, crossed out twice; on the right a small neat light grey notice plate screwed to the wall with four empty lines; a black felt-tip pen lying on the floor edge.
PALETTE: sterile palette of white panels, light grey and soft orange warning stripes, cold even light, only short soft shadows to the lower right. Color anchors, approximate: white panels #ffffff, light grey #c0cbdc, cold grey #8b9bb4, warning orange #f77622.
NEGATIVE: no text, letters, numbers or symbols that could be read, no characters, no hands unless described, no floor, no frame, no photorealism, no watermark
```

## Morse-Tabelle (Rätsel 13)

**Shot W3-N05**

```text
STYLE: Close-up illustration for a 2D point-and-click adventure game in the style of classic 1990s adventure games, warm hand-painted look, 16:9, 640x360, the object fills the whole frame, no floor, no characters, light from upper left. No text, no letters, no numbers, all lines and fields left blank.
SUBJECT: Close-up of a single laminated sheet, freshly printed by a small robot printer, lying flat on a plain neutral surface, filling the frame (an inventory item, not pinned to a wall); a printed table with two columns and eight rows: a blank header row, then seven rows where the left cell holds clear cat paw prints in groups (a short sign is one paw print with pad and three toes, a long sign is a paw print with a smear behind it) and the right cell is empty; below the table one short empty line in small print; a brown coffee ring stain on one corner, the laminate reflecting a little dim light.
PALETTE: dim cyberpunk interior palette of deep navy and concrete grey, bright accents only in neon magenta and neon cyan from screens and tubes, damp walls, a few drips, no street, no sky. Color anchors, approximate: deep navy #181425, concrete grey #3a4466, damp blue-grey #5a6988, neon magenta #ff4fd8, neon cyan #3ff7ff.
NEGATIVE: no text, letters, numbers or symbols that could be read, no characters, no hands unless described, no floor, no frame, no photorealism, no watermark
```
