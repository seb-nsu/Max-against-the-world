# Fertige Prompts: Prolog und Finale

Erzeugt von `tools/prompts_zusammensetzen.py` aus `../02-prolog-und-finale.md` (dort ändern, nicht hier).

**Stand:** Der Prolog und die Zwischenspiele sind im Spiel. Fürs Finale fehlt noch fast alles (Abgleich mit dem Spiel am 3. Dezember 2026): die Räume Dachboden bei Nacht, Treppenhaus am Abend, Wohnzimmer zum Geburtstag und der Supermarkt, die Figuren Oma, Mutter und Zeldina (Finale), alle Bildschirm-Einblendungen, die Finale-Requisiten, die Posenbögen und die Abspann-Fotos. Reihenfolge im nächsten Abschnitt.

# Grundlagenbilder fürs Finale

Von oben nach unten, in Gemini (Chat oder API). Was Claude danach selbst macht: Posenbögen (PF-P) über die Gemini-API mit dem fertigen Blatt als Vorlage, Gänge über Meshy und das Lauf-Rig (Tabelle „Bewegung im Finale“ in `../02-prolog-und-finale.md`), Effekte, Einbau und Abspann-Fotos. Der Stand jeder Nummer steht in `../status-alle-shots.md`, Abschnitt Prolog und Finale.

1. **Figurenblätter, weil Meshy darauf wartet:** PF-F06 Oma, PF-F07 Mutter, PF-F14 Zeldina (Finale; Zeldina-Sprite aus Welt 1 anhängen). Gleich danach Zeile 23 der PC-Arbeitsliste (Oma, Mutter, Zeldina gehen).
2. **Räume per Bild-zu-Bild aus den Bildern im Spiel** (Abschnitt „Fassungen per Bild-zu-Bild“): Dachboden Finale „Maschine läuft“, im selben Chat „Maschine steht“; Treppenhaus am späten Abend; Wohnzimmer am Abend, im selben Chat Geburtstag. Danach PF-R06 Supermarkt als neues Konzeptbild.
3. **Figuren mit Gegenstand, je im Chat des Grundblatts:** PF-F11 Max mit Goldener Fernbedienung, PF-F12 Opa mit Zündkapsel, PF-F13 Oma mit Gabel, PF-F15 Pixel auf dem Schrank.
4. **Gegenstände:** PF-G07 Kalenderkreis, PF-G08 Dachlampe, PF-G09 Fundkiste, PF-G10 Werbeblock (die drei Einzelbilder), PF-G11 bis PF-G15 Lukenriegel, Lukenklappe, Kochlöffel im Ofen, Kuchen angeschnitten, Abspann-Requisiten.
5. **Bildschirm-Einblendungen:** erst die vier Hilferufe des Finales und die Sofa-Szene auf Kanal 999, dann die Rückkehr-Kanäle 3, 7 und 42 und der Wohnzimmer-Fernseher.

Als PNG in voller Größe unter `E:\Claude\Spiele-Basis\assets\max\quelle\finale\` ablegen, Name mit der Nummer vorn (etwa `PF-F06_oma.png`; Einblendungen `PF-E_kanal3_finale_1.png`).

Räume: je Szene den Block komplett in ChatGPT oder Gemini kopieren und die Layout-Skizze als
Bild anhängen. Danach Prüfliste und Umwandeln wie in `../00-stil-und-werkzeuge.md` (Ablauf pro Szene).

**So wird gearbeitet** (Methode in `../00-stil-und-werkzeuge.md`, „Methode seit 14. November 2026“):
erst die Shotliste eines Abschnitts freigeben, dann die Bilder im Stapel erzeugen. Jeder Block ist
ein Raster mit beschrifteten Zeilen; bei einer Korrektur nur den betroffenen Shot mit dem Baustein
MASKE nachbessern (nur die markierte Stelle ändert sich), die anderen bleiben. Bei Max, Pixel und
Opa steht ihre feste Beschreibung wortgleich in der Zeile CHARACTER LOCK; den Figurenbogen aus
`01-figurenboegen.md` anhängen, sobald er freigegeben ist.

# Shotliste

67 Shots, davon 11 sicher offen („–“: Stand nicht automatisch prüfbar). Kürzel:
R Raum, F Figur, P Posenbogen, B Bewegung, G Gegenstände, N Nahansicht, K Figurenbogen.

| Shot | Bild | Stand |
| --- | --- | --- |
| PF-R01 | Dachboden | im Spiel |
| PF-R02 | Dachboden, Finale | offen |
| PF-R03 | Wohnzimmer | im Spiel |
| PF-R04 | Wohnzimmer, Geburtstag | offen |
| PF-R05 | Treppenhaus | im Spiel |
| PF-R06 | Supermarkt | im Spiel |
| PF-F01 | Max | im Spiel |
| PF-F02 | Pixel | im Spiel |
| PF-F03 | Pixel, schlafend | offen |
| PF-F04 | Opa Konrad | im Spiel |
| PF-F05 | Opa auf dem Sofa | offen |
| PF-F06 | Oma | im Spiel |
| PF-F07 | Mutter | im Spiel |
| PF-F08 | Max mit Drachenei | offen |
| PF-F09 | Max mit Pharaonenkorn | offen |
| PF-F10 | Max mit Energiezelle | offen |
| PF-F11 | Max mit Goldener Fernbedienung | offen |
| PF-F12 | Opa mit Zündkapsel | offen |
| PF-F13 | Oma mit Gabel | offen |
| PF-F14 | Zeldina, Finale | im Spiel |
| PF-F15 | Pixel auf dem Schrank | offen |
| PF-P01 | Oma | – |
| PF-P02 | Oma 2 | – |
| PF-P03 | Mutter | – |
| PF-P04 | Opa Finale | – |
| PF-P05 | Opa Finale 2 | – |
| PF-P06 | Zeldina Finale | – |
| PF-P07 | Roboter-Hausmeister | – |
| PF-P08 | Max Finale | – |
| PF-P09 | Pixel Finale | – |
| PF-P10 | Max wird gezogen | – |
| PF-P11 | Pixel wird gezogen | – |
| PF-B01 | Pixel: Aufwachen vom Thunfisch | – |
| PF-B02 | Opa: Erklären | – |
| PF-B03 | Opa: Panik | – |
| PF-B04 | Oma: Treppe steigen | – |
| PF-B05 | Mutter: Liste lesen | – |
| PF-B06 | Zeldina: Zauberstab einsetzen | – |
| PF-B07 | Roboter-Hausmeister: Ofentür halten | – |
| PF-B08 | Gegenwart-Effekt: Verwandlung | – |
| PF-B09 | Effekt: Maschine läuft | – |
| PF-B10 | Effekt: Teig-Schwall | – |
| PF-B11 | Effekt: Staubwolke | – |
| PF-B12 | Opa: Gehen | – |
| PF-B13 | Opa: Reden | – |
| PF-B14 | Opa: An der Werkbank schrauben | – |
| PF-B15 | Opa: Kopf kratzen | – |
| PF-B16 | Effekt: Aus dem Bildschirm | – |
| PF-B17 | Effekt: Ofenfenster zappt | – |
| PF-B18 | Effekt: Kuchenduft | – |
| PF-B19 | Effekt: Zündkapsel glimmt | – |
| PF-B20 | Effekt: Kerzen | – |
| PF-G01 | Prolog (1×7) | – |
| PF-G02 | Gegenwart (2×4) | – |
| PF-G03 | Deko Opas Haus (3×4) | – |
| PF-G04 | Zapp-O-Mat 3000 | – |
| PF-G05 | Einsaug-Effekt | – |
| PF-G06 | Werkbank-Ablage | – |
| PF-G07 | Kalenderkreis | – |
| PF-G08 | Dachlampe | – |
| PF-G09 | Fundkiste | – |
| PF-G10 | Werbeblock | – |
| PF-G11 | Lukenriegel | – |
| PF-G12 | Lukenklappe offen | – |
| PF-G13 | Kochlöffel im Ofen | – |
| PF-G14 | Kuchen angeschnitten | – |
| PF-G15 | Abspann-Requisiten | – |

# Räume

## Dachboden

**Shot PF-R01**

**Zustände:** Ein Grundbild, vier Lichtstimmungen: Nachmittag (Prolog); später Nachmittag, Licht steht noch hoch (Rückkehr 1); früher Abend, Licht flacher und wärmer, Lampe aus (Rückkehr 2); Abendrot, Lampe an (Rückkehr 3). Die Nacht steht in der Zeile Finale. Die drei Rückkehr-Stimmungen entstehen per Umfärben aus dem Grundbild mit `tools/stimmung.py` (erledigt 10. November 2026, im Spiel je Zwischenspiel); nur was neu ins Bild kommt (Mond, Maschine), braucht Gemini Bild-zu-Bild. Kalenderkreis: Der einfache Kreis ist ins Bild gemalt. Ab Rückkehr 2 doppelt, ab Rückkehr 3 mit Ausrufezeichen, beides als Sprite über dem Kalender (Objekt Kalenderkreis unten). Die Lampe ist im Grundbild aus und geht ab Rückkehr 3 als Sprite an (Objekt Dachlampe unten); im Grundbild ist sie seit dem 14. November 2026 ausgemalt, Rückkehr 3 rechnet sie mit `tools/stimmung.py --lampe 326,56` wieder an. Der Sonnenstrahl wird je Stimmung flacher (Prompts unten); die gerechneten Stimmungen aus `tools/stimmung.py` ändern nur die Farbe, nicht den Winkel. Auf der Werkbank wächst die Reihe der Artefakte (Objekt Werkbank-Ablage)

**Layout-Skizze:** [Dachboden](../skizzen/prolog/dachboden.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: Attic of an eccentric inventor grandfather on a sunny afternoon, plank gable wall seen straight on, sloping roof sides leaning in from the upper corners to a ridge beam at the top center. Left: stacked cardboard boxes at the edge, a workbench with tools, copper wire and gadgets, a free spot at its right end, an open red metal toolbox on the floor below, a shelf above holding a record player, a toaster and an old cookbook, a small square window high at upper left with a dusty sunbeam falling to the lower right. Center: empty floor space against the back wall for a TV cart, a black extension cord running left across the floor to a wall socket, a bare bulb lamp with an enamel shade hanging from the ridge beam, switched off. Right: a blank paper wall calendar with one day circled in thick red, a worn green wingback armchair against the wall below it, a tall wooden wardrobe with one door ajar at the right edge. Painted into the background: a pinned travel poster, a stuffed fish on a plaque, a homemade vacuum cleaner prototype, a cardboard box of old TV remotes and a second box for found things at the stack of boxes. Wide plank floor receding gently toward the back wall, kept clear, a square floor hatch with an iron ring handle near the front right.
PALETTE: warm palette of dusty browns, orange lamp light and pale yellow, cozy and cluttered. Color anchors, approximate: dusty brown #733e39, warm wood #b86f50, lamp orange #f77622, pale yellow #ead4aa, warm shadow #3e2731.
LAYOUT: Use the attached sketch only for the position and size of objects and exits, not for style, colors or text. Leave the orange marked spots empty.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

## Dachboden, Finale

**Shot PF-R02**

**Zustände:** Nacht, Lampe an, Mond im Dachfenster; zwei Zustände im selben Prompt: Maschine läuft (Luke verriegelt; nach Zeldinas Hebeln ist der Riegel als Sprite-Wechsel zurückgeschoben, die Luke bleibt durch den Teig-Überdruck trotzdem zu, Druckmesser im Roten) und Maschine steht (Ofentür offen, Riegel zurück). Blinken und Dampf als Effekt Maschine läuft

**Layout-Skizze:** [Dachboden](../skizzen/prolog/dachboden.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: The same attic at night, same framing and layout, bulb lamp switched on, a full moon in the small window at upper left. Center, where the TV cart stood: a huge homemade baking machine of copper pipes and riveted metal, about 80 percent of the image height, taller than a standing adult, with two round empty sockets side by side at chest height (left for an egg, right for flour), a small antenna dish on top that receives a remote control, a pressure gauge with the needle in the red, rows of small lamps, and a small oven door with a round window at hip height showing rising chocolate dough. Steam and smoke curl upward. Empty floor space left of the machine beside the workbench. Front right: the floor hatch closed by a heavy iron bolt with a red lamp. Strong orange glow from the machine, cold blue moonlight from the window. Second image, same framing: the machine switched off, lamps dark, gauge needle in the green, oven door swung open showing a lopsided chocolate cake, the bolt pulled back, red lamp off, last wisps of steam.
PALETTE: warm palette of dusty browns, orange lamp light and pale yellow, cozy and cluttered. Color anchors, approximate: dusty brown #733e39, warm wood #b86f50, lamp orange #f77622, pale yellow #ead4aa, warm shadow #3e2731.
LAYOUT: Use the attached sketch only for the position and size of objects and exits, not for style, colors or text. Leave the orange marked spots empty.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

## Wohnzimmer

**Shot PF-R03**

**Zustände:** Nachmittag (Prolog Szene 1; Welt 3 Sofa-Szene mit weichem Filter und Portal-Gag) und Abend (Welt 4 Lichterkette). Das Grundbild ist der Nachmittag, der Abend entsteht per Bild-zu-Bild (unten). Das vorhandene Bild `w0_bg_wohnzimmer_v01.png` zeigt Abend, hat keinen Staubrand, einen schrägen Fernseher und zu große Möbel: mit diesem Motiv neu erzeugen

**Layout-Skizze:** [Wohnzimmer](../skizzen/prolog/wohnzimmer.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: Old-fashioned cozy living room on a bright lazy afternoon, back wall seen straight on. Warm daylight falls in from a window outside the frame at the upper left and lies as a soft bright patch on the carpet, the standing lamp is switched off, no dark corners. Left: a dark wooden cupboard at the edge, only about half the image height, beside it a saggy brown corduroy sofa facing right with a knitted orange blanket. Center: a low wooden coffee table with newspapers, a cold cup of tea, and clearly visible on the table top an empty spot with a pale rectangular dust outline the size of a remote control. Right: an old tube television on a low wooden cabinet, screen facing the viewer straight on, dark. Back wall: floral green wallpaper in a light, friendly tone, framed family photos with one empty space for a larger frame, a standing lamp with a yellow fabric shade. Exit: open door to the hallway at the far right. Patterned carpet across the lower third kept clear. Furniture at the same scale as the attic scene: a standing adult would be about 52 percent of the image height.
PALETTE: warm palette of dusty browns, orange lamp light and pale yellow, cozy and cluttered. Color anchors, approximate: dusty brown #733e39, warm wood #b86f50, lamp orange #f77622, pale yellow #ead4aa, warm shadow #3e2731.
LAYOUT: Use the attached sketch only for the position and size of objects and exits, not for style, colors or text. Leave the orange marked spots empty.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

## Wohnzimmer, Geburtstag

**Shot PF-R04**

**Zustände:** Variante

**Layout-Skizze:** [Wohnzimmer](../skizzen/prolog/wohnzimmer.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: The same living room in the evening, same framing, decorated for a birthday party: colorful paper garlands pinned across the back wall, balloons tied to the sofa armrest, a lopsided steaming chocolate birthday cake with lit candles on the coffee table, a small pile of wrapped presents next to it, confetti on the carpet, free floor space beside the television for a second TV on a wheeled cart. Warm golden lamp light.
PALETTE: warm palette of dusty browns, orange lamp light and pale yellow, cozy and cluttered. Color anchors, approximate: dusty brown #733e39, warm wood #b86f50, lamp orange #f77622, pale yellow #ead4aa, warm shadow #3e2731.
LAYOUT: Use the attached sketch only for the position and size of objects and exits, not for style, colors or text. Leave the orange marked spots empty.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

## Treppenhaus

**Shot PF-R05**

**Zustände:** Nachmittag (Prolog) und später Abend (Finale, Abspann-Foto 4); nur Fenster und Licht wechseln. Das Grundbild ist der Nachmittag, der Abend entsteht per Bild-zu-Bild (unten). Das vorhandene Bild `w0_bg_treppenhaus_v01.png` zeigt die Nacht und ist damit die Finale-Fassung: die Nachmittags-Fassung mit diesem Motiv neu erzeugen; im Finale liegt über der Lukenöffnung oben die geschlossene Klappe als Sprite

**Layout-Skizze:** [Treppenhaus](../skizzen/prolog/treppenhaus.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, front view of the room with gentle one-point perspective, camera at the eye level of a standing person looking straight at the back wall, back wall parallel to the picture plane, vanishing point in the center at about 40 percent of the image height, side walls at most as narrow angled strips at the image edges, open walkable floor with gentle depth across the lower third to half of the image kept free of objects except at the left and right edges, wide shot from further back so the room feels spacious: a standing adult at the front edge would be about 52 percent of the image height, so doors and tall cupboards reach only about 50 percent of the image height, chairs about 25 percent and tables about 22 percent, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, no faces or robot features on objects, small loose objects that can be picked up left out, book spines, calendars, posters and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical, warm hand-painted look, 16:9, no text, no letters, no logos.
SCENE: Narrow wooden staircase in an old house on a sunny afternoon, seen strictly from the side like a stage. The stairs rise from a small landing at the lower left to an open attic hatch at the top right, steps drawn as an even sawtooth line. Left edge: a doorway down to the living room, coats and an umbrella on wall hooks with one free hook. Center wall: a small window with bright pale-yellow afternoon light and a soft sunbeam falling onto the steps, ceiling lamp switched off. A few cardboard boxes under the stairs. Creaky dark wooden steps, faded striped wallpaper in a warm light tone, no night sky, no stars.
PALETTE: warm palette of dusty browns, orange lamp light and pale yellow, cozy and cluttered. Color anchors, approximate: dusty brown #733e39, warm wood #b86f50, lamp orange #f77622, pale yellow #ead4aa, warm shadow #3e2731.
LAYOUT: Use the attached sketch only for the position and size of objects and exits, not for style, colors or text. Leave the orange marked spots empty.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

## Supermarkt

**Shot PF-R06**

**Zustände:** Später Abend

**Layout-Skizze:** [Supermarkt](../skizzen/finale/supermarkt.png)

```text
STYLE: Concept art for a 2D point-and-click adventure game in the style of classic 1990s adventure games, outdoor scene seen straight on like a wide stage, camera at the eye level of a standing person, horizon at about 40 percent of the image height, open walkable ground with gentle depth across the lower third kept free of objects except at the left and right edges, wide shot: a standing adult at the front edge would be about 52 percent of the image height, no top-down, bird's-eye or strong three-quarter view, no fisheye, every object drawn exactly as described and nothing added, signs and labels without any letters or numbers, light from the upper left with soft shadows to the lower right, humorous and whimsical.
SCENE: Front of a small neighborhood supermarket late in the evening, shopfront seen straight on and parallel to the picture plane, the sidewalk as open floor with gentle depth in the lower third. Left: a row of red shopping carts. Center: automatic glass sliding doors, behind them a brightly lit aisle leading to a glowing milk fridge at the back. Right: a bicycle rack and a flower stand with buckets of tulips. Free sidewalk space left of the door for a store display. Blank sign above the door. Dark blue night sky with a few stars above the roof, a street lamp, warm light spilling out onto the sidewalk.
PALETTE: warm palette of dusty browns, orange lamp light and pale yellow, cozy and cluttered. Color anchors, approximate: dusty brown #733e39, warm wood #b86f50, lamp orange #f77622, pale yellow #ead4aa, warm shadow #3e2731.
LAYOUT: Use the attached sketch only for the position and size of objects and exits, not for style, colors or text. Leave the orange marked spots empty.
NEGATIVE: no characters, people or animals in the walkable area, no text, letters, numbers or logos, no faces or robot features on objects, no loose objects that can be picked up, no objects that are not described, no top-down, bird's-eye or fisheye view, no tilted floor, no photorealism, no 3D render, no blur, no watermark
```

# Fassungen per Bild-zu-Bild

Das genannte Bild in Gemini hochladen (das große Original, nicht die 640er Pixel-Fassung), den Block dazu schicken, danach mit `tools/pixelieren.py` umwandeln. Bei einem Fehler im selben Chat mit einem kurzen Satz nachbessern. Prüfen: Alles steht noch an derselben Stelle, sonst passen die Klickflächen nicht mehr.

**Dachboden, Rückkehr 1 (später Nachmittag):** Originalbild Dachboden hochladen, Ergebnis als `w0_bg_dachboden_rueckkehr1_v01.png`

```text
Edit this image. Keep the exact same room: same camera position, framing, perspective and crop, every piece of furniture and every object in exactly the same place, size and shape, same painted style and level of detail. Do not add, remove, move or resize anything unless told below. No people, no animals, no text. Change only the following: late afternoon. The sun is still fairly high, the sunbeam through the small roof window is a little longer and a warmer golden yellow than before, dust glitters in it. The whole attic is slightly warmer and a touch darker, shadows soft and brownish. The bulb lamp stays switched off.
```

**Dachboden, Rückkehr 2 (früher Abend):** Originalbild Dachboden hochladen, Ergebnis als `w0_bg_dachboden_rueckkehr2_v01.png`

```text
Edit this image. Keep the exact same room: same camera position, framing, perspective and crop, every piece of furniture and every object in exactly the same place, size and shape, same painted style and level of detail. Do not add, remove, move or resize anything unless told below. No people, no animals, no text. Change only the following: early evening. A low warm orange sun, the sunbeam through the roof window falls flatter and reaches further across the floor. The room is clearly darker, corners and the area under the roof slopes sink into cool blue-grey shadow, so the warm beam stands out. Greens and reds keep their colour, nothing turns pink. The bulb lamp stays switched off.
```

**Dachboden, Rückkehr 3 (Abendrot, Lampe an):** Originalbild Dachboden hochladen, Ergebnis als `w0_bg_dachboden_rueckkehr3_v01.png`

```text
Edit this image. Keep the exact same room: same camera position, framing, perspective and crop, every piece of furniture and every object in exactly the same place, size and shape, same painted style and level of detail. Do not add, remove, move or resize anything unless told below. No people, no animals, no text. Change only the following: dusk. The roof window shows a deep orange sky fading to violet, only a faint last reddish beam reaches the floor. The bare bulb lamp hanging from the ridge beam is switched on: a warm yellow bulb and a soft cone of yellow light on the back wall, the poster, the calendar and the floor below it, fading out towards the edges. The rest of the attic lies in dim blue-brown shadow. No pink or magenta cast.
```

**Dachboden, Finale (Nacht, Maschine läuft):** Originalbild Dachboden hochladen, Ergebnis als `w0_bg_dachboden_finale_v01.png`

```text
Edit this image. Keep the exact same room: same camera position, framing, perspective and crop, every piece of furniture and every object in exactly the same place, size and shape, same painted style and level of detail. Do not add, remove, move or resize anything unless told below. No people, no animals, no text. Change only the following: night. The roof window shows a dark blue night sky with a full moon and a cold pale blue moonbeam. The bulb lamp is switched on with warm yellow light. Add one new object: in the center of the floor in front of the back wall, a huge homemade baking machine of copper pipes and riveted metal, about 80 percent of the image height, taller than a standing adult, with two round empty sockets side by side at chest height (left for an egg, right for flour), a small antenna dish on top, a pressure gauge with the needle in the red, rows of small glowing lamps, and a small oven door with a round window at hip height showing rising chocolate dough. Steam curls upward from it and it casts a strong orange glow. The floor hatch at the front right is closed by a heavy iron bolt with a small red lamp. Keep the floor in front of the machine free.
```

**Dachboden, Finale (Maschine steht):** Bild „Dachboden, Finale (Nacht, Maschine läuft)“ hochladen, Ergebnis als `w0_bg_dachboden_finale2_v01.png`

```text
Edit this image. Keep the exact same room: same camera position, framing, perspective and crop, every piece of furniture and every object in exactly the same place, size and shape, same painted style and level of detail. Do not add, remove, move or resize anything unless told below. No people, no animals, no text. Change only the following: the baking machine is switched off: lamps dark, pressure gauge needle in the green, no orange glow, only a last thin wisp of steam. Its oven door is swung open and shows a lopsided chocolate cake. The iron bolt on the floor hatch is pulled back and its red lamp is off. Night, moon and bulb lamp stay the same.
```

**Wohnzimmer, Abend (Welt 4):** Originalbild Wohnzimmer hochladen, Ergebnis als `w0_bg_wohnzimmer_abend_v01.png`

```text
Edit this image. Keep the exact same room: same camera position, framing, perspective and crop, every piece of furniture and every object in exactly the same place, size and shape, same painted style and level of detail. Do not add, remove, move or resize anything unless told below. No people, no animals, no text. Change only the following: evening. Outside it is dark, the room is lit only by the standing lamp with the yellow fabric shade, which is switched on and casts a warm, slightly dim pool of light around it, plus a string of small warm fairy lights hanging in loose loops along the top of the back wall. Corners in soft dark brown shadow, the television screen stays dark. No pink or magenta cast.
```

**Wohnzimmer, Geburtstag (Finale):** Bild „Wohnzimmer, Abend“ hochladen, Ergebnis als `w0_bg_wohnzimmer_geburtstag_v01.png`

```text
Edit this image. Keep the exact same room: same camera position, framing, perspective and crop, every piece of furniture and every object in exactly the same place, size and shape, same painted style and level of detail. Do not add, remove, move or resize anything unless told below. No people, no animals, no text. Change only the following: the room is decorated for a birthday party: colorful paper garlands pinned across the back wall, a few balloons tied to the sofa armrest, a lopsided steaming chocolate birthday cake with lit candles on the coffee table, a small pile of wrapped presents next to it, some confetti on the carpet. Keep the spot with the dust outline on the coffee table visible, and keep free floor space beside the television for a second TV on a wheeled cart. Warm golden lamp light.
```

**Treppenhaus, später Abend (Finale):** Originalbild Treppenhaus hochladen, Ergebnis als `w0_bg_treppenhaus_abend_v01.png`

```text
Edit this image. Keep the exact same room: same camera position, framing, perspective and crop, every piece of furniture and every object in exactly the same place, size and shape, same painted style and level of detail. Do not add, remove, move or resize anything unless told below. No people, no animals, no text. Change only the following: late evening. The small window shows a dark blue night sky with a few stars, no daylight comes in. The round ceiling lamp is switched on and gives warm yellow light, brightest on the ceiling, the coats and the lower steps; the area under the stairs and the open attic hatch at the top lie in deep shadow. No pink or magenta cast.
```

# Bildschirm-Einblendungen

Je Bild den Block in Gemini kopieren und anhängen, was dabei steht. Umwandeln mit `python3 tools/pixelieren.py original.png ziel.png 160 120`. Bei zwei Bildern das zweite im selben Chat aus dem ersten (Block „Zweites Bild“).

**Wohnzimmer-Fernseher, Welt 3 Sofa-Szene (Tierdoku ohne Ton); im Prolog seit 12.12.2026 aus (Prüffund 373)** · **Bilder:** 2, Schleife · **Anhängen:** –

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: A calm nature documentary: a giraffe slowly chewing leaves from an acacia tree on a sunny savanna, wide shot.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The jaw moved.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Falscher Kanal, Prolog P3, Drehknopf auf Kanal 4** · **Bilder:** 1 · **Anhängen:** –

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: A dull test pattern of seven flat colored vertical bars with a blank grey circle in the middle.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Kanal 3, Rückkehr 1, Ansehen** · **Bilder:** 1 · **Anhängen:** Zeldinas Konzeptblatt

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: A dark stone wizard tower on a green hill under a friendly blue sky; in a top window a young princess with a short brown bob and a small golden tiara tied on with string, in a deep teal gown, hangs up flowered curtains.
PALETTE: storybook fairy tale palette of lush greens, warm gold and sky blue, soft magical glow, cheerful and slightly crooked.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Kanal 3, Finale, Hilferuf** · **Bilder:** 2, Schleife · **Anhängen:** Zeldinas Finale-Blatt (PF-F14), Toadis Konzeptblatt

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: Zeldina close to the screen: a young princess with a short brown bob, freckles, a small golden tiara tied on with string and a deep teal gown with puffed sleeves, holding a black crooked wand, determined grin; behind her a tiny nervous servant with a big blue-and-white striped mushroom hat with a floppy brim.
PALETTE: storybook fairy tale palette of lush greens, warm gold and sky blue, soft magical glow, cheerful and slightly crooked.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: Zeldina leaning closer, the wand raised.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Kanal 7, Rückkehr 2, Ansehen** · **Bilder:** 2, Schleife · **Anhängen:** Hermes' Konzeptblatt

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: A quick young messenger with curly blond hair, a small cap with two white wings and a short sky-blue tunic waving cheerfully in front of white marble columns under a blazing sky.
PALETTE: bright Mediterranean palette of white marble, olive green and deep blue sky, sunny and airy.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The arm on the other side.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Kanal 7, Finale, Hilferuf** · **Bilder:** 2, Schleife · **Anhängen:** Archimedes (Handtuch-Fassung), Ramses, Fächerwedler und Hermes

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: An excited old Greek mathematician with a wild white beard and dripping wet hair, a towel around his shoulders, close to the screen; behind him an indecisive young pharaoh with a blue-and-gold striped headdress askew between two servants with huge palm-leaf fans, one on each side; the blond messenger with the winged cap running across the background.
PALETTE: bright Mediterranean palette of white marble, olive green and deep blue sky, sunny and airy.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The fans and the runner moved.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Kanal 42, Rückkehr 3, Ansehen, mit W3\_FREUND\_0815** · **Bilder:** 2, Schleife · **Anhängen:** Kabel-Kalle, Roboter-Hausmeister

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: A rainy neon city street at night; a skinny tech nerd with a headset, thick round glasses, a mustard-yellow vest and cables around his neck waving; behind him a boxy light grey robot with a square head, one round yellow eye light and faded blue janitor overalls wiping raindrops off a shop window with a mop.
PALETTE: rainy night cyberpunk palette of deep navy and wet asphalt grey, bright accents only in two neon magenta and two neon cyan tones, wet reflective streets, neon reflections in puddles, rising steam.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The mop moved, raindrops changed.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Kanal 42, Rückkehr 3, Ansehen, ohne W3\_FREUND\_0815** · **Bilder:** 2, Schleife · **Anhängen:** Kabel-Kalle, Roboter-Hausmeister

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: The same rainy neon street; the skinny tech nerd waving; in the background the boxy robot holding a long phone book page close to his yellow eye light, searching.
PALETTE: rainy night cyberpunk palette of deep navy and wet asphalt grey, bright accents only in two neon magenta and two neon cyan tones, wet reflective streets, neon reflections in puddles, rising steam.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The page lowered a little, the nerd's arm on the other side.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Kanal 42, Finale, Hilferuf, mit W3\_FREUND\_0815** · **Bilder:** 2, Schleife · **Anhängen:** Roboter-Hausmeister

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: The boxy light grey robot close to the screen: square head with one round yellow eye light, faded blue janitor overalls, a small oil can in the chest pocket, bowing politely, rainy neon street behind him.
PALETTE: rainy night cyberpunk palette of deep navy and wet asphalt grey, bright accents only in two neon magenta and two neon cyan tones, wet reflective streets, neon reflections in puddles, rising steam.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: Upright again, the eye light brighter.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Kanal 42, Finale, Hilferuf, ohne W3\_FREUND\_0815** · **Bilder:** 2, Schleife · **Anhängen:** Kabel-Kalle

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: The skinny tech nerd with headset, thick round glasses, a mustard-yellow vest and cables around his neck close to the screen, waving a screwdriver, rainy neon street behind him.
PALETTE: rainy night cyberpunk palette of deep navy and wet asphalt grey, bright accents only in two neon magenta and two neon cyan tones, wet reflective streets, neon reflections in puddles, rising steam.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The screwdriver on the other side.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Kanal 999, Finale, Ansehen und Hilferuf** · **Bilder:** 1 · **Anhängen:** –

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: An empty TV talk show stage in dim spotlights, a golden sofa in the center with a small blank note lying on the cushion.
PALETTE: flashy 1990s game show look: gold, hot pink and spotlight white, rows of light bulbs, glitter sparkles, hard spotlights from above.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Kanal 999, Finale, Hilferuf** · **Bilder:** 2, Schleife · **Anhängen:** Flimmer, Gerd Glück

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: A small round creature made of flickering grey TV static with two big bright white eyes and a wobbly outline close to the screen; behind it a slick game show host with a glossy black pompadour, huge white teeth and a shiny sequined purple jacket with a blank price tag on his sleeve, sequins sparkling.
PALETTE: flashy 1990s game show look: gold, hot pink and spotlight white, rows of light bulbs, glitter sparkles, hard spotlights from above.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

**Zweites Bild** (im selben Chat):

```text
Edit the attached image. Change only the area that this change touches; if your tool can select or mask an area, mark exactly that area.
CHANGE: The static creature shifted, the host's smile wider.
KEEP: everything outside that area stays pixel-identical: same camera, framing, perspective, composition, colors, light, line weight and style. Do not redraw, recolor, move, crop or add anything else.
NEGATIVE: no new objects, no changed camera or framing, no style change, no text
```

**Kanal 3, Abspann-Szene im Wohnzimmer** · **Bilder:** 1 · **Anhängen:** Toadis Konzeptblatt

```text
STYLE: Picture shown on an old tube TV screen, 4:3, filling the frame edge to edge, slight curved-glass vignette and faint horizontal scanlines, warm hand-painted look like classic 1990s point-and-click adventure games, simple readable shapes with large flat color areas so it still reads at 160x120 pixels, characters shown only from the chest up and exactly as on the attached character sheets, light from upper left, no text, no letters, no logos.
SUBJECT: A tiny nervous servant with a big blue-and-white striped mushroom hat with a floppy brim, shrugging apologetically in front of a supermarket shelf with empty milk spaces.
PALETTE: storybook fairy tale palette of lush greens, warm gold and sky blue, soft magical glow, cheerful and slightly crooked.
NEGATIVE: no text, letters, numbers or logos, no TV set or frame around the picture, no full-body characters, no photorealism, no 3D render
```

# Figuren

Je Figur den Block in Gemini kopieren und anhängen, was beim Block steht. Gebraucht wird nur die
Seitenansicht nach rechts. Läufe entstehen aus einem Meshy-Clip mit Teile-Rig aus diesem Bild, Reden
über Mund und Kopf (`tools/figur.py`), Gesten über Posenbögen. Zweite Fassungen entstehen mit Maske
aus dem fertigen Bild.

## Max

**Shot PF-F01**

**Anhängen:** Max' Figurenbogen (sonst sein Konzeptblatt)

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. This is the boy Max himself: keep him exactly as on the attached sheet.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
SUBJECT: Standing relaxed with both hands in his hoodie pocket, weight on one leg, bored half-smile, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Pixel

**Shot PF-F02**

**Anhängen:** Pixels Figurenbogen (sonst sein Konzeptblatt) und Max' Blatt als Maßstab

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
SUBJECT: Sitting upright, chin raised, tail wrapped around his paws, looking bored to the right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Pixel, schlafend

**Shot PF-F03**

**Anhängen:** Pixels Figurenbogen (sonst sein Konzeptblatt) und Max' Blatt als Maßstab

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
SUBJECT: Curled up asleep in side view facing right, about 25 pixels high and 48 long, one paw over his nose, collar light off, flat underside so he can be placed on the extension cord of the background, no cord in the sprite.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Opa Konrad

**Shot PF-F04**

**Anhängen:** Opas Figurenbogen (sonst das Opa-Sprite) und Max' Blatt als Maßstab

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
SUBJECT: Grandpa Konrad, about 106 percent of the boy Max's height, tall, thin and slightly stooped. Wild white hair (#ffffff) standing up, bushy white eyebrows, round brass goggles (#feae34) pushed up on his forehead, a screwdriver behind his ear. Brown knitted cardigan (#733e39) with many bulging tool pockets, beige trousers (#ead4aa), red-and-white checkered slippers (#e43b44). No lab coat. Standing with one finger raised, enthusiastic grin, facing left.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Opa auf dem Sofa

**Shot PF-F05**

**Anhängen:** Opas Figurenbogen (sonst das Opa-Sprite) und Max' Blatt als Maßstab

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
SUBJECT: Grandpa Konrad, wild white hair, round brass goggles on his forehead, brown knitted cardigan with tool pockets, beige trousers, red-and-white checkered slippers, slumped on a brown corduroy sofa in side view facing right, watching TV, a cup of tea in his right hand, slippers up on the coffee table, surprised raised eyebrows.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Oma

**Shot PF-F06**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Grandma, about as tall as the boy Max, the shortest adult, small and sturdy. Grey hair (#8b9bb4) in a tight bun, round glasses, rosy cheeks. Purple cardigan (#68386c) over a dark green dress (#265c42), black handbag on her left arm, sensible brown shoes (#733e39). Standing straight, eyebrows raised, a stern but loving look, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Mutter

**Shot PF-F07**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Max's mother, about 104 percent of the boy Max's height, slim, brown ponytail, tired but friendly eyes. Open dark blue jacket (#262b44) over a green sweater (#3e8948), blue jeans (#124e89), white sneakers. Just home from a late shift, house keys in her right hand, neutral standing pose, facing left.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Max mit Drachenei

**Shot PF-F08**

**Anhängen:** Max' Figurenbogen (sonst sein Konzeptblatt)

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. This is the boy Max himself: keep him exactly as on the attached sheet.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
SUBJECT: Standing slightly slouched, holding a large golden scaly dragon egg about 29 percent of the boy Max's height in both arms against his chest, tired but a little proud look, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Max mit Pharaonenkorn

**Shot PF-F09**

**Anhängen:** Max' Figurenbogen (sonst sein Konzeptblatt)

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. This is the boy Max himself: keep him exactly as on the attached sheet.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
SUBJECT: Standing, a bulging golden grain sack with a blank round seal slung over his right shoulder, held with both hands, a little sand trickling from his sneakers, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Max mit Energiezelle

**Shot PF-F10**

**Anhängen:** Max' Figurenbogen (sonst sein Konzeptblatt)

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. This is the boy Max himself: keep him exactly as on the attached sheet.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
SUBJECT: Standing more upright, hoodie and hair still wet with a few drips, holding a glowing orange energy cell the size of a thermos flask in both hands at chest height, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Max mit Goldener Fernbedienung

**Shot PF-F11**

**Anhängen:** Max' Figurenbogen (sonst sein Konzeptblatt)

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. This is the boy Max himself: keep him exactly as on the attached sheet.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
SUBJECT: Max standing upright, shoulders back, a gleaming golden remote with jewel buttons in his right hand held at hip height, left hand loose, calm look, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Opa mit Zündkapsel

**Shot PF-F12**

**Anhängen:** Opas Figurenbogen (sonst das Opa-Sprite) und Max' Blatt als Maßstab

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
SUBJECT: Grandpa Konrad holding a worn grey TV remote high above his head in his right hand like a sword, left fist clenched, triumphant wide grin, goggles on his forehead, facing left.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Oma mit Gabel

**Shot PF-F13**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Grandma standing straight, a small cake fork raised in her right hand with a bite of chocolate cake on it, handbag still on her left arm, one eyebrow raised, tasting with a doubtful look, facing right.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Zeldina, Finale

**Shot PF-F14**

**Anhängen:** Max' Konzeptblatt als Stil- und Größenvorlage

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
SUBJECT: Zeldina: young athletic princess, short brown bob with freckles, a polished small golden tiara with a tiny red gem tied on under her chin with a piece of string, a deep teal princess gown with puffed sleeves and a fitted bodice with gold trim, the long skirt hitched up and knotted at one side above the knee, sturdy brown lace-up boots, white gloves; no moving box and no sword; a black crooked wand in her right hand, standing upright, facing right, determined grin.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

## Pixel auf dem Schrank

**Shot PF-F15**

**Anhängen:** Pixels Figurenbogen (sonst sein Konzeptblatt) und Max' Blatt als Maßstab

```text
STYLE: Character concept sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, same light from upper left, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow. Exactly one character, full body, strict side view facing right, standing on a flat baseline, legs clearly visible. Draw only this new character: do not copy any heads, legs, shoes or other parts of the boy Max from the attached sheet into the image.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
SUBJECT: Lying stretched out on his belly in side view facing right, chin on his front paws, one front paw and the fluffy tail dangling down over an edge, smug half-lidded eyes, flat underside so he can be placed on top of the living room cupboard.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark
```

# Posenbögen

Je Bogen das angegebene Blatt anhängen (das fertige Konzeptbild der Figur aus Gemini, bei Max sein
Figurenbogen) und den Block kopieren. Einzelne misslungene Posen mit Maske nachbessern, nicht neu
erzeugen. Zwischenbilder baut Claude in Aseprite; Timing und Beine kommen aus dem 3D-Clip.

## Oma

**Shot PF-P01**

**Anhängen:** Omas Konzeptblatt (PF-F06) · **Posen:** 4 · **Wofür:** Reden und Warten, Auftritt in der Luke (FI\_AUFL\_NAR\_0390), Kuchen anschneiden (FI\_WOHN\_NAR\_0010)

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Grandma, about as tall as the boy Max, the shortest adult, small and sturdy. Grey hair (#8b9bb4) in a tight bun, round glasses, rosy cheeks. Purple cardigan (#68386c) over a dark green dress (#265c42), black handbag on her left arm, sensible brown shoes (#733e39). Standing straight, eyebrows raised, a stern but loving look, facing right.
POSES (left to right): Four poses of the grandmother, feet planted: (1) arms crossed over her chest, the black handbag hanging from her forearm, one eyebrow raised, waiting; (2) right index finger raised in a stern scolding gesture, mouth open; (3) both hands on her hips, looking around in disbelief, mouth slightly open; (4) leaning slightly forward, a cake knife held point down in her right hand at hip height in a slicing motion, left hand steadying an invisible plate.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Oma 2

**Shot PF-P02**

**Anhängen:** Omas Konzeptblatt, im selben Chat wie „Oma“ · **Posen:** 3 · **Wofür:** Hundekuchen (FI\_AUFL\_NAR\_0520), Abspann-Fotos 1 und 2

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Grandma, about as tall as the boy Max, the shortest adult, small and sturdy. Grey hair (#8b9bb4) in a tight bun, round glasses, rosy cheeks. Purple cardigan (#68386c) over a dark green dress (#265c42), black handbag on her left arm, sensible brown shoes (#733e39). Standing straight, eyebrows raised, a stern but loving look, facing right.
POSES (left to right): Three poses of the grandmother, feet planted: (1) biting into a small bone-shaped dog biscuit held in her right hand, eyes half closed; (2) chewing with closed mouth, thoughtful, the half biscuit lowered to chest height; (3) smiling warmly, holding the loose end of a yellow tape measure out to the right at shoulder height.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Mutter

**Shot PF-P03**

**Anhängen:** Mutters Konzeptblatt (PF-F07) · **Posen:** 4 · **Wofür:** Auftritt im Wohnzimmer (FI\_WOHN\_NAR\_0220 bis MUT\_0260), Reden und Warten

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Max's mother, about 104 percent of the boy Max's height, slim, brown ponytail, tired but friendly eyes. Open dark blue jacket (#262b44) over a green sweater (#3e8948), blue jeans (#124e89), white sneakers. Just home from a late shift, house keys in her right hand, neutral standing pose, facing left.
POSES (left to right): Four poses of the mother, jacket on, feet planted, facing left: (1) stopped short, house keys raised in her right hand, eyes wide; (2) taking one deep breath, eyes closed, shoulders raised; (3) bending forward to pick a small crumpled paper note up from a low table at knee height; (4) holding the crumpled note out in her right hand toward someone, left hand on her hip, eyebrows raised.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Opa Finale

**Shot PF-P04**

**Anhängen:** Opas Figurenbogen (sonst das Opa-Sprite) · **Posen:** 4 · **Wofür:** Heimkehr und Maschine (FI\_DACH\_NAR\_0080, 0110, 0190), sucht die Zündkapsel (FI\_RAET\_OPA\_0080)

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
POSES (left to right): Four poses of Grandpa Konrad: (1) holding a white egg in both hands and placing it into a round socket at his chest height in front of him, solemn face; (2) holding a worn grey TV remote with its back lid open, pushing a small glowing orange battery into it with his thumb; (3) aiming the grey remote forward at arm's length, thumb pressed down, eager grin; (4) down on his hands and knees, searching the floor, looking under something, goggles slipped down over his eyes.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Opa Finale 2

**Shot PF-P05**

**Anhängen:** Opas Figurenbogen, im selben Chat wie „Opa Finale“ · **Posen:** 4 · **Wofür:** Auflösung (FI\_AUFL: „Opa wird klein“), WLAN-Zettel (FI\_WOHN\_NAR\_0280), Abspann-Fotos 1 und 4

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
POSES (left to right): Four poses of Grandpa Konrad: (1) shrunk and guilty, shoulders hunched, hands clasped in front of him, looking at the floor; (2) holding a small folded paper note out at arm's length toward the right, hopeful smile; (3) conducting with a wooden spoon raised in his right hand like a baton, left hand raised, eyes closed in delight; (4) laughing, white flour dust in his wild hair and on his cardigan.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Zeldina Finale

**Shot PF-P06**

**Anhängen:** Zeldinas Finale-Blatt (PF-F14) · **Posen:** 4 · **Wofür:** Hilferuf (FI\_RUF\_NAR\_0060), Auflösung (FI\_AUFL\_NAR\_0190), Wohnzimmer, Abspann-Foto 2

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Zeldina: young athletic princess, short brown bob with freckles, a polished small golden tiara with a tiny red gem tied on under her chin with a piece of string, a deep teal princess gown with puffed sleeves and a fitted bodice with gold trim, the long skirt hitched up and knotted at one side above the knee, sturdy brown lace-up boots, white gloves; no moving box and no sword; a black crooked wand in her right hand, standing upright, facing right, determined grin.
POSES (left to right): Four poses of the princess, feet planted: (1) brushing dust off her gown with her free hand, looking around curiously, wand in the other hand; (2) looking up at the ceiling, one hand on her chin, inspecting; (3) holding a small plate with a slice of chocolate cake and a fork, cheerful; (4) pulling out a yellow tape measure with both hands at shoulder height, the case in her left hand.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Roboter-Hausmeister

**Shot PF-P07**

**Anhängen:** Konzeptblatt Roboter-Hausmeister (W3-F06) · **Posen:** 2 · **Wofür:** Auflösung: öffnet die Ofentür (FI\_AUFL), Wohnzimmer: spült (FI\_WOHN\_NAR\_0220)

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
POSES (left to right): Two poses of the boxy robot, wheels on the ground, no mop: (1) pulling a small round-windowed oven door open toward himself with one hand at hip height, the door drawn half open; (2) scrubbing a plate with a dish brush, the plate held in his other hand at chest height, a few soap bubbles.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Max Finale

**Shot PF-P08**

**Anhängen:** Max' Figurenbogen, aufrechte Fassung · **Posen:** 2 · **Wofür:** Rote Taste zu früh (FI\_RAET\_NAR\_0350), lehnt den Zettel ab (FI\_WOHN\_NAR\_0300)

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
POSES (left to right): Two poses of the boy Max standing upright, hands out of his pockets: (1) face and hoodie front splattered with thick brown chocolate dough, drips running down, eyes squeezed shut, arms held slightly away from his body; (2) calmly shaking his head with a small smile, one hand raised palm out in a polite no.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Pixel Finale

**Shot PF-P09**

**Anhängen:** Pixels Figurenbogen (the tomcat) · **Posen:** 2 · **Wofür:** Entsetzt (FI\_AUFL\_NAR\_0520), Abspann-Foto 5

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the tomcat exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
POSES (left to right): Two poses of the tomcat: (1) sitting, horrified, ears flat, fur bristling, eyes wide, mouth open; (2) lying stretched out on his side on a flat surface, one eye open and looking to the right, tail hanging down.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Max wird gezogen

**Shot PF-P10**

**Anhängen:** Max' Figurenbogen · **Posen:** 2 · **Wofür:** Abreise durch den Zapp-O-Mat, viermal (AP-08, Rang 1)

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: Max exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Max, a lanky 16-year-old boy, the reference height for every other character, head about a quarter of his height, slight slouch with hanging shoulders. Messy dark brown hair (#733e39, shadow #3e2731, highlight #b86f50) with shaggy strands falling over his forehead and eyes. Fair skin (#e8b796, shadow #c28569), sleepy half-closed eyes, lopsided smirk, a few freckles. Oversized dark slate blue-grey hoodie (#3a4466, shadow #262b44, highlight #5a6988), hood down, sleeves partly over his hands, uneven drawstrings, a tiny retro TV print with a turquoise screen (#2ce8f5) on the chest. Dark blue jeans (#124e89) slightly too long and rolled up at the hem. Worn red sneakers (#e43b44, shadow #a22633) with white soles (#ffffff), one lace untied. Dark outline #262b44, never pure black.
POSES (left to right): Two poses of the boy Max being pulled toward the right by a strong invisible force: (1) leaning hard back to resist, heels sliding, arms flailing, hair and hoodie strings pulled toward the right; (2) lifted off the floor, body stretched out horizontally toward the right, arms reaching forward, surprised face.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Pixel wird gezogen

**Shot PF-P11**

**Anhängen:** Pixels Figurenbogen · **Posen:** 2 · **Wofür:** Abreise durch den Zapp-O-Mat (AP-08, Rang 1)

```text
STYLE: Pose sheet in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The poses side by side in one row, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose, no motion blur, no ghosting, no speed lines, no duplicated limbs. Solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no text, no ground shadow, no frames or panels.
SUBJECT: the tomcat exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
POSES (left to right): Two poses of the tomcat being pulled toward the right by a strong invisible force: (1) claws dug into the floor, body leaning back, fur blown toward the right; (2) lifted off the floor, body stretched out horizontally toward the right, legs splayed, eyes wide.
END POSE: the motion starts and ends in the neutral pose of the attached sheet; do not draw that pose again, but every pose must be able to return to it with the feet in the same place unless a pose says the feet move.
CAMERA: static, strict side view as on the attached sheet, same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

# Bewegungen

Schlüsselposen für Animationen, die im Spiel noch fehlen. Das Blatt anhängen, das beim Block steht.
Die Zeitmarken gelten für etwa 10 Bilder pro Sekunde; Zwischenbilder, Timing und Schleife baut Claude
in Aseprite oder aus dem 3D-Clip. Eine misslungene Pose wird mit Maske nachgebessert.

## Pixel: Aufwachen vom Thunfisch

**Shot PF-B01**

**Anhängen:** Pixels Figurenbogen (bis dahin sein Konzeptblatt) · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the tomcat exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): The tomcat, a chubby round cat about a third of Max's height when sitting, short legs, light silver-grey fur (#c0cbdc, shadow #8b9bb4, highlight #ffffff) with three darker blue-grey stripes on his back (#5a6988), white chest and four white paws (#ffffff), a very fluffy tail, a clearly visible notch torn out of his left ear, smug half-closed amber eyes (#feae34), pink nose and inner ears (#f6757a), a red collar (#e43b44, shadow #a22633) with a small round silver speaker on the front and a clearly visible turquoise light (#2ce8f5). Not orange, no tabby markings on the face, plain unmarked forehead, no heavy eyelids. Dark outline #262b44, never pure black.
START: From the tomcat, sleeping, as on the attached concept sheet. Keep the clean concept-art style of that sheet, not pixel art.
ACTION (3 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: asleep on the cord, nose twitches; (2) 0.3 s: eyes snap open, he jumps up onto all fours with fur standing up; (3) 0.6 s: collar light still off.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: pose 3 is the final frame and is held; it must read as a calm, complete pose.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Opa: Erklären

**Shot PF-B02**

**Anhängen:** Opas Figurenbogen (bis dahin das Opa-Sprite) · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
ACTION (2 key poses of a 4-frame animation of about 0.4 s): (1) 0.0 s: Grandpa talks excitedly, both hands waving; (2) 0.2 s: goggles bouncing on his forehead, feet stay still.
FRAMES: draw all 4 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view; the game shows it facing left, so draw the character facing right and the game mirrors it. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Opa: Panik

**Shot PF-B03**

**Anhängen:** Opas Figurenbogen (bis dahin das Opa-Sprite) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
ACTION (3 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: Grandpa flails both arms; (2) 0.2 s: hair stands up even more, sweat drops fly; (3) 0.4 s: he hops from foot to foot.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view; the game shows it facing left, so draw the character facing right and the game mirrors it. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Oma: Treppe steigen

**Shot PF-B04**

**Anhängen:** das fertige Konzeptblatt von Oma · **Bilder:** 8 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Grandma, about as tall as the boy Max, the shortest adult, small and sturdy. Grey hair (#8b9bb4) in a tight bun, round glasses, rosy cheeks. Purple cardigan (#68386c) over a dark green dress (#265c42), black handbag on her left arm, sensible brown shoes (#733e39). Standing straight, eyebrows raised, a stern but loving look, facing right.
ACTION (2 key poses of a 8-frame animation of about 0.8 s): (1) 0.0 s: Grandma climbs stairs diagonally up to the right in side view; (2) 0.4 s: one hand on her handbag, steady determined steps, same size as her standing sprite.
FRAMES: draw all 8 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 8 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Mutter: Liste lesen

**Shot PF-B05**

**Anhängen:** das fertige Konzeptblatt von Mutter · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Max's mother, about 104 percent of the boy Max's height, slim, brown ponytail, tired but friendly eyes. Open dark blue jacket (#262b44) over a green sweater (#3e8948), blue jeans (#124e89), white sneakers. Just home from a late shift, house keys in her right hand, neutral standing pose, facing left.
ACTION (2 key poses of a 4-frame animation of about 0.4 s): (1) 0.0 s: Max's mother, jacket still on, holds a crumpled small note in both hands and scans it; (2) 0.2 s: eyes moving down, note lowers slightly, rises again, legs stay still.
FRAMES: draw all 4 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view; the game shows it facing left, so draw the character facing right and the game mirrors it. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Zeldina: Zauberstab einsetzen

**Shot PF-B06**

**Anhängen:** das fertige Konzeptblatt von Zeldina · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
CHARACTER (appearance only, word for word from its sheet; ignore the pose in it): Zeldina: young athletic princess, short brown bob with freckles, a polished small golden tiara with a tiny red gem tied on under her chin with a piece of string, a deep teal princess gown with puffed sleeves and a fitted bodice with gold trim, the long skirt hitched up and knotted at one side above the knee, sturdy brown lace-up boots, white gloves; no moving box and no sword; a black crooked wand in her right hand, standing upright, facing right, determined grin.
ACTION (3 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: Zeldina jams a black crooked wand into a door bolt and twists it; (2) 0.3 s: sparks fly; (3) 0.6 s: the bolt springs open.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: pose 3 is the final frame and is held; it must read as a calm, complete pose.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Roboter-Hausmeister: Ofentür halten

**Shot PF-B07**

**Anhängen:** das fertige Konzeptblatt von Roboter-Hausmeister · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: the character exactly as on the attached character sheet: same face, head size, proportions, costume and colors, nothing redesigned.
ACTION (2 key poses of a 4-frame animation of about 0.4 s): (1) 0.0 s: The boxy robot presses both hands against an oven door at hip height, leaning in; (2) 0.2 s: small sparks from his joints, steam escaping at the edges, feet stay planted.
FRAMES: draw all 4 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Gegenwart-Effekt: Verwandlung

**Shot PF-B08**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: A puff of glitter and a soft pop, 64x64, when a legendary artifact turns into an everyday object.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, plays once, each frame 64x64 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Effekt: Maschine läuft

**Shot PF-B09**

**Anhängen:** nichts (Effekt) · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: Overlay for the finale machine, 4 frames at the size of the machine: rows of small lamps blinking red, yellow and green in turn, puffs of steam and grey smoke rising from the copper pipes, transparent background.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Effekt: Teig-Schwall

**Shot PF-B10**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: 6 frames of 96x96, a gush of brown chocolate dough bursting sideways out of a small oven door, splattering and ending in a few drips.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, plays once, each frame 96x96 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Effekt: Staubwolke

**Shot PF-B11**

**Anhängen:** nichts (Effekt) · **Bilder:** 5 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: 5 frames of 64x64, a small puff of pale flour dust rising from a paper sack and fading.
FRAMES: 5 frames side by side, about 0.5 s at 10 frames per second, plays once, each frame 64x64 pixels in the game.
SPACING: divide the image into 5 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Opa: Gehen

**Shot PF-B12**

**Anhängen:** Opas Figurenbogen (bis dahin das Opa-Sprite) · **Bilder:** 8 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
MANNER (applies to every frame): Grandpa walking with brisk small steps, slightly bent forward, hands swinging, goggles bouncing on his forehead, checkered slippers flat on the ground.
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

## Opa: Reden

**Shot PF-B13**

**Anhängen:** Opas Figurenbogen (bis dahin das Opa-Sprite) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
ACTION (3 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: Grandpa talks enthusiastically, one finger raised; (2) 0.2 s: both hands drawing an invention in the air; (3) 0.4 s: goggles bouncing on his forehead, mouth opening and closing, feet stay planted.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Opa: An der Werkbank schrauben

**Shot PF-B14**

**Anhängen:** Opas Figurenbogen (bis dahin das Opa-Sprite) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
ACTION (3 key poses of a 6-frame animation of about 0.6 s): (1) 0.0 s: Grandpa stands at his workbench and turns a screwdriver in a small brass gadget with quick twists; (2) 0.2 s: pulls the goggles down over his eyes, peers closely; (3) 0.4 s: pushes them back up, feet stay planted.
FRAMES: draw all 6 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: the same as pose 1, so the loop closes seamlessly; do not draw it twice.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Opa: Kopf kratzen

**Shot PF-B15**

**Anhängen:** Opas Figurenbogen (bis dahin das Opa-Sprite) · **Bilder:** 4 · **Ablauf:** einmalig

```text
STYLE: Key pose sheet for a 2D game animation in exactly the same style, colors and proportions as the attached character sheet: same character, same head size, same hair and clothing colors, same line weight and flat cel shading, light from upper left. The key poses side by side in one row from left to right in the order of the action, evenly spaced with clear empty space between them, all at the same scale on one flat baseline, each a frozen still pose. Solid flat magenta (#ff00ff) background filling the whole image.
SUBJECT: Grandpa Konrad exactly as on the attached character sheet, unchanged.
CHARACTER LOCK (word for word; where SUBJECT or POSES say otherwise, they win): Grandpa Konrad, a tall thin old inventor about 106 percent of Max's height, stooped forward from the shoulders, knees slightly bent, long thin legs. Wild white hair (#ffffff, shadow #8b9bb4) standing up in tufts, bushy white eyebrows, long nose, big enthusiastic grin, fair wrinkled skin (#e8b796, shadow #c28569). Round brass goggles (#feae34) on a dark strap (#3e2731) pushed up on his forehead. A rust-brown knitted cardigan (#b86f50, shadow #8b5f4b) hanging to the hips, with two rows of bulging pockets stuffed with screwdrivers and pliers (#262b44). Loose light beige trousers (#e8b796, shadow #c28569). Dark red slippers (#e43b44, shadow #a22633). No lab coat, no tie, no beard. Dark outline #181425.
ACTION (2 key poses of a 4-frame animation of about 0.4 s): (1) 0.0 s: Grandpa scratches his wild white hair with one hand, frowns thoughtfully; (2) 0.4 s: raises the index finger as an idea strikes him, feet stay planted.
FRAMES: draw all 4 frames side by side, left to right, in the order they play: the key poses above at their times and evenly spaced in-between frames, so the motion reads smoothly; every frame differs visibly from its neighbours, no two frames identical.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END POSE: pose 2 is the final frame and is held; it must read as a calm, complete pose.
CAMERA: static, strict side view, facing right. Same scale and the same flat baseline in every pose, no zoom, no pan.
NEGATIVE: no second character, no parts of the boy Max from the reference unless this is Max, no props that are not described, no environment, no floor, no ground shadow, no checkerboard, no frames, panels or cell borders, no text, labels or numbers, no motion blur, no ghosting, no duplicated or extra limbs, no change to face, proportions, clothing or colors, no photorealism, no 3D render, no watermark, no in-between blur, no speed lines, no smear frames, no sliding feet, no change of scale or baseline between poses, no camera movement, no zoom, no perspective change, no morphing, no extra poses beyond the ones listed
```

## Effekt: Aus dem Bildschirm

**Shot PF-B16**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: 6 frames of 192x192, the reverse of the suction swirl: a white flash on a TV screen at the center, then colorful light streaks spiraling outward and fading, the last frame empty.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, plays once, each frame 192x192 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Effekt: Ofenfenster zappt

**Shot PF-B17**

**Anhängen:** nichts (Effekt) · **Bilder:** 3 · **Ablauf:** einmalig

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: 3 frames of 32x32, a small round oven window with rising brown chocolate dough; in the middle frame the dough forms the tiny face and shoulders of a TV newsreader with a tie, then plain dough again.
FRAMES: 3 frames side by side, about 0.3 s at 10 frames per second, plays once, each frame 32x32 pixels in the game.
SPACING: divide the image into 3 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: the last frame is the calm end state of the effect.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Effekt: Kuchenduft

**Shot PF-B18**

**Anhängen:** nichts (Effekt) · **Bilder:** 6 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: 6 frames of 96x96, soft warm golden-brown steam wisps curling upward from an open oven door and slowly fading, transparent background.
FRAMES: 6 frames side by side, about 0.6 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 96x96 pixels in the game.
SPACING: divide the image into 6 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Effekt: Zündkapsel glimmt

**Shot PF-B19**

**Anhängen:** nichts (Effekt) · **Bilder:** 4 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: 4 frames of 32x16, a small soft orange glow pulsing in darkness on a wooden floor, as if from a battery hidden under furniture.
FRAMES: 4 frames side by side, about 0.4 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 32x16 pixels in the game.
SPACING: divide the image into 4 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

## Effekt: Kerzen

**Shot PF-B20**

**Anhängen:** nichts (Effekt) · **Bilder:** 3 · **Ablauf:** Schleife

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
EFFECT: 3 frames of 48x24, five tiny candle flames flickering on top of a cake, transparent background.
FRAMES: 3 frames side by side, about 0.3 s at 10 frames per second, loops seamlessly: the last frame leads back into the first, each frame 48x24 pixels in the game.
SPACING: divide the image into 3 equal columns, one frame per column, with a clear strip of empty magenta between neighbouring frames, at least as wide as the character's head; every part of a frame, including raised arms, tools, tongs, tails, capes and effects, stays completely inside its own column and never reaches into or overlaps the next frame. Draw the character smaller if needed to keep the gaps, the same size in every frame.
END: no separate end frame, the loop closes.
CAMERA: static, no zoom, no pan, the effect stays centered in every frame.
NEGATIVE: no characters unless named, no background scene, no text, no frames or panels, no checkerboard, no motion blur, no speed lines
```

# Gegenstände

Je Sammelbild den Block komplett in Gemini kopieren und Max' Konzeptblatt als Stilvorlage
anhängen, keine Skizze. Umrechnen mit `tools/figur.py` (Endesga-Palette), Ausschneiden je Zelle.

## Prolog (1×7)

**Shot PF-G01**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x7 grid: a manual crank can opener with red plastic handles; a plain silver wire coat hanger; the same coat hanger bent into a V-shaped TV antenna like rabbit ears; a vintage brown leather travel bag with three front pockets and brass buckles; a small folded paper note with blank lines; a wide, low white porcelain teacup with a small blue flower pattern on a matching saucer, half full of cold tea; the same teacup on its saucer, empty of tea and filled with pink tuna like a cat bowl.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Gegenwart (2×4)

**Shot PF-G02**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 2x4 grid: a plain white hen's egg; a small paper flour sack tied at the top with a blank round seal; a single finger-sized AA battery glowing soft orange; a crumpled handwritten note with blank lines; a small folded note with one long blank line; a glass milk bottle with a red cap; a slice of chocolate birthday cake with a candle; a small brown paper cookie bag, folded over at the top, with bone-shaped dog biscuits peeking out.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Deko Opas Haus (3×4)

**Shot PF-G03**

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 3x4 grid, scene props at the same scale as a 189-pixel tall adult character, not inventory icons: a stuffed fish wearing round diving goggles; a cardboard box with half-closed flaps and a few broken TV remotes poking out; the same box with flaps wide open and many remotes sticking up like hungry chicks; a pinned travel poster showing a pyramid on the left half and a neon city skyline on the right half, blank caption strip; a chrome toaster with a small propeller on top; a thick old cookbook lying closed with a folded page corner and a blank cover; the same cookbook lying open at the dog-eared page, one blank line underlined in pencil; a small record player with a vinyl record and a blank sleeve; a framed photo of a stern old woman with grey hair in a bun and a purple cardigan; a beanie hat with a tiny propeller hanging on a wall hook; a cardboard store display with a milk bottle picture and a blank price tag; a bulky 1950s vacuum cleaner prototype with a cracked glass dome, a bent nozzle and a tuft of grey cat fur stuck in it.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Zapp-O-Mat 3000

**Shot PF-G04**

**Hinweis:** GEGENSTÄNDE als Zustandsreihe, 1×7, je 128×128 (Fernseher samt Rolltisch)

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x7 grid, same object and position in every cell: an old wooden tube television, screen facing the viewer, a big round channel dial right of the screen, two empty antenna sockets on top, standing on a small wheeled wooden cart, black power cord hanging down to the left. States: screen dark; screen full of grey static snow; grey static with a bent wire coat hanger as antenna on top; the same with colorful static; a swirling colorful vortex on the screen pulling inward; two more frames of grey static with a different noise pattern for a flicker loop.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Einsaug-Effekt

**Shot PF-G05**

**Hinweis:** EFFEKT, 8 Bilder, je 192×192, mittig über dem Bildschirm

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
SUBJECT: 8 frames of 192x192: swirl of colorful light streaks spiraling into a TV screen at the center, growing stronger frame by frame, the last two frames a white flash filling most of the frame.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Werkbank-Ablage

**Shot PF-G06**

**Hinweis:** GEGENSTÄNDE, 3 Zustände, je etwa 96×48

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x3 grid, the same right end of a wooden workbench top in three states side by side, same scale: a folded grey cloth with a cardboard egg carton holding one white egg, a blank strip on the carton lid; the same with a small paper flour sack tied at the top with a blank round seal next to the carton; the same with egg carton, flour sack and a finger-sized battery cell glowing soft orange.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Kalenderkreis

**Shot PF-G07**

**Hinweis:** GEGENSTÄNDE, 2 Zustände, je etwa 32×32, liegt als Sprite über dem gemalten Kreis im Kalender und deckt ihn ganz ab

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x2 grid, the same small square of a paper wall calendar page with blank day cells in two states side by side, same scale: one day circled twice in thick red marker; the same day circled twice with a thick red exclamation mark next to it, pressed so hard that the paper is dented.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Dachlampe

**Shot PF-G08**

**Hinweis:** GEGENSTÄNDE, 2 Zustände, je etwa 48×64, liegt als Sprite über der Lampe am Firstbalken

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x2 grid, the same bare light bulb with an enamel shade hanging on a short cord, same scale: switched off, grey glass; switched on, warm yellow bulb with a soft glow around it.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Fundkiste

**Shot PF-G09**

**Hinweis:** GEGENSTÄNDE, 2 Zustände, je etwa 80×64; steht ab Rückkehr 1 auf dem freien Platz am Kistenstapel links, Aufschrift „Fundkiste“ von Hand in Aseprite; im Finale anklickbar (Omas Kekse, falls nicht eingepackt)

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x2 grid, the same open cardboard box with flaps folded outward and a blank paper label taped on the front, seen from the front at eye level, same scale: first almost empty with a single odd item at the bottom; second piled high with a jumble of small odd objects, a wooden bucket handle and a rolled paper sticking out over the rim.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Werbeblock

**Shot PF-G10**

**Hinweis:** EFFEKT, 3 Bilder, 640×360, ohne Farb-Baustein

```text
STYLE: Visual effect frames for a 2D game, frames side by side in one row, evenly spaced, frame count as given in the motif, every frame the same size with the effect centered, flat cel shading, solid flat magenta (#ff00ff) background filling the whole image, no checkerboard, no frames or panels, no text.
SUBJECT: Full-screen TV commercial frames, cheap 1990s studio look, flat bright colors, no text, three pictures side by side on the same plain bright blue studio backdrop: a tall glass of milk with one big white sparkle at the rim; a smiling black-and-white cartoon cow (not purple), front view from the chest up, one hoof raised as if presenting something; a big blank bright yellow price tag with a red border and a string at the top.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Lukenriegel

**Shot PF-G11**

**Hinweis:** GEGENSTÄNDE, 3 Zustände, je etwa 96×40, liegt als Sprite über der Bodenluke im Dachboden (Finale)

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x3 grid, the same heavy iron bolt across the edge of a square wooden floor hatch, seen from the front at eye level in gentle perspective, a small round lamp on the bolt housing, same scale: bolt shut, lamp glowing red; bolt shut, lamp dark (both for blinking); bolt pulled back, lamp dark.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Lukenklappe offen

**Shot PF-G12**

**Hinweis:** GEGENSTÄNDE, 1 Bild, etwa 72×96

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: A square wooden floor hatch flap swung open and standing upright, iron ring handle, seen from the front at eye level, a dark square opening in the floor below it with the top of a wooden ladder.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Kochlöffel im Ofen

**Shot PF-G13**

**Hinweis:** GEGENSTÄNDE, 2 Zustände, je etwa 48×48

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x2 grid, the same long wooden cooking spoon with a slightly charred bowl, same scale: wedged diagonally in the gap of a small oven door, handle sticking out; lying flat on wooden floorboards, stuck in a small puddle of brown chocolate dough.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Kuchen angeschnitten

**Shot PF-G14**

**Hinweis:** GEGENSTÄNDE, 2 Zustände, je etwa 80×56, liegt im Wohnzimmer über dem gemalten Kuchen

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x2 grid, the same lopsided chocolate birthday cake on a round plate, seen from the front at eye level, same scale: whole, five candles burning; one slice cut out and missing, candles blown out, a cake knife lying on the plate.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```

## Abspann-Requisiten

**Shot PF-G15**

**Hinweis:** GEGENSTÄNDE, 4 Teile, in Szenengröße

```text
STYLE: Item sheet in exactly the same style as the attached character sheet of the boy Max: same line weight, same flat cel shading, light from upper left. Grid exactly as given in the motif, items in reading order left to right and top to bottom, each item complete and centered in its own invisible cell at the same scale, generous empty space between items, slight front-side view, items floating freely on a solid flat magenta (#ff00ff) background filling the whole image, no tiles, boxes, frames, panels or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item. Do not draw the boy Max.
SUBJECT: 1x4 grid, scene props at the same scale as a 189-pixel tall adult character, not inventory icons: an old white clawfoot bathtub seen from the side, full of foam bubbles; two small plates each holding one slice of chocolate cake; three small blank cardboard signs on wooden sticks; a yellow tape measure stretched out straight, about as long as an adult is tall, with its case at the left end.
NEGATIVE: no characters, no boy Max, no boxes, tiles, frames or cell borders, no checkerboard, no ground shadow, no text, letters or numbers on any item, no extra items, no photorealism
```
