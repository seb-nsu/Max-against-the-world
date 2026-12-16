# Welt 2 neu zeichnen – Gemini-Aufträge für den PC-Abend (14.12.2026)

Stand: main f3327b31 (PR 132). Vorlagen in `vorlagen/` (Streifen = Stand S plus alle Bilder der Bewegung, 3-fach; `*_x8.png` = einzelne Zellen 8-fach, nächster Nachbar).
Anhängen immer: (A) Konzeptblatt der Figur vom PC (`assets\max\quelle\…`, Pfad abends suchen), (B) Stand-Zelle 8-fach, (C) ggf. Zielbild(er) 8-fach.
Modell: `gemini-nano-banana-2.1`, 2K. Alles im selben Chat je Figur, Rohbilder nach `assets\max\generiert\gemini\welt-2\stufe-c-2026-12-14\`.

## Kosten (konservativ)

- 14 Aufträge, je 1 Bild plus im Mittel 1 Wiederholung: rund 28 Bilder.
- Realpreis bisher etwa 0,07 $ je Bild, mit Vorlagen gerechnet 0,10 $: **etwa 2,80 $, Obergrenze 3,50 $**.
- Freigabe stufe-c-gemini: 10 $ gesamt, verbraucht ~4,85 $, Rest ~5,15 $ (geteilt mit dem W3/W4-Thread). Meldung bei 7 $.
- Ablauf: erst **ein** Probebild (1032 Fächerwedler) messen, dann hochrechnen; harte Grenze im Skript.

## Gemeinsame Bausteine

STYLE (Posenbogen): wie `docs/grafik/fertige-prompts/welt-2.md`, Abschnitt Posenbögen (eine Reihe, eigene Spalten mit mindestens einer Kopfbreite Magenta dazwischen, frozen still pose, solid flat magenta #ff00ff).
Zusatz für jede Pose mit Armwechsel: „Each pose shows exactly TWO arms and TWO hands. Say for each hand what it holds.“ (Lehre 13.12.: jede Hautfläche einem Arm zuordnen.)
Zwischenbild-Rahmen (eine Figur): „Redraw the character from image B in exactly the same style, size, colors and position. Change only <Teil>. Everything else pixel-identical in placement: same feet, same baseline, same head. Solid flat magenta background.“

---

## 1. Fächerwedler – arm_ausschuetteln (1032), ganz neu

Problem: mal ein, mal zwei Arme rechts, dritte Hand. Pixelflicken gescheitert. Stand: Fächer lehnt an der Schulter, **nahe Hand umfasst die Stange vor der Brust, ferne Hand hält sie tiefer an der Hüfte**.
Anhängen: A, B (`faecherwedler_stand_x8.png`).

```text
POSES (left to right), four poses, the fan pole stays leaning against his shoulder in exactly the same angle as on image B in all four poses, held ONLY by his far hand low at the hip:
(1) his near hand has just let go of the pole, the near arm hangs straight down beside his body, fingers loose, tired face;
(2) the near arm hangs down and is shaken: forearm swung slightly forward, the hand dangling limp from the wrist, grimacing;
(3) the near arm hangs down, forearm swung slightly backward, the hand dangling limp the other way, grimacing;
(4) the near shoulder rolled up and back, the near arm still hanging loose, relieved sigh, eyes half closed.
Each pose shows exactly TWO arms and TWO hands: the far hand on the pole at the hip, the near arm hanging free. The near hand never touches the pole or his chest.
END POSE: returns to image B (near hand grips the pole in front of the chest again); do not draw that pose.
```
Einbau: neue Folge S → 1 → 2 ↔ 3 (3×) → 4 → S, Rückweg über 1. Bild 0 = Stand.

## 2. Ägypter – fuss_tippen Bild 2 (1024)

Ziel: vorderer Fuß mit **Ballen/Zehenspitze auf dem Boden, Ferse oben**. Folge wird 0 → 1 (Fuß hoch) → 2 (Spitze tippt) → 1 → 2 …
Anhängen: B (`aegypter_stand_x8.png`), C (`aegypter_fuss_tippen_1_x8.png`).

```text
Redraw the man from image B in exactly the same style, size, colors and position. Change only the FRONT (near, right-pointing) foot and its lower leg: the front foot rests on the floor only with the ball and toes, the heel lifted about two toe-lengths off the floor, the knee slightly bent forward. Keep the toe shape, toe outline and skin colors exactly as the front foot in image B. The back foot stays flat exactly as in image B. Arms crossed, face, kilt unchanged. One single figure, solid flat magenta background.
```
Einbau: nur Unterschenkel+Fuß unterhalb Zeile ~150 einsetzen (`nr_1024`), Umriss der Figur.

## 3. Schreiber – stift_kauen Zwischenbild (1047)

Im Stand steckt der Stift hinter dem Ohr, beim Kauen hält ihn die **nahe** Hand (Bild 1). Zwischenbild: dieselbe nahe Hand holt den Stift vom Ohr.
Anhängen: B (`schreiber_stand_x8.png`), C (`schreiber_stift_kauen_1_x8.png`).

```text
Draw the seated scribe from image B halfway between image B and image C: the NEAR arm (the one that holds the pen at the mouth in image C) is raised to his ear, fingers pinching the reed pen that still sits behind his ear, about to pull it out. The far arm rests on the knee exactly as in image B. Exactly TWO arms and TWO hands. Same legs, same seat, same head size and face as image B. One single figure, solid flat magenta background.
```
Einbau: Folge 0 → Z → 1 … 1 → Z → 0; Arm + Kopfbereich aus Gemini, Beine aus Stand.

## 4. Tiro – schreiben, Tafel runter und hoch (1050)

Bild 1: Tafel vor dem Bauch, Griffel schreibt. Bild 2: Tafel an der Hüfte, Griffel oben, Umsehen. Fehlt: halber Weg dazwischen.
Anhängen: A, C1 (`tiro_schreiben_1_x8.png`), C2 (`tiro_schreiben_2_x8.png`).

```text
POSES (left to right), two poses of the scribe, feet unchanged, halfway between the two attached poses:
(1) the wax tablet lowered halfway: tilted about 45 degrees, held by his far arm at belly height, the stylus hand lifted off the tablet in front of his chest, his head starting to turn back over his shoulder;
(2) the reverse way up: the tablet coming up from the hip, tilted about 45 degrees, the stylus hand coming down towards it, his eyes back on the tablet.
Each pose shows exactly TWO arms and TWO hands; the far hand always holds the tablet, the near hand always holds the stylus.
```
Einbau: Folge 1 → Z1 → 2 … 2 → Z2 → 1.

## 5. Nebet – Übergang rühren → teig_kneten (1040/1041) und mehl_wischen Bild 1 (1065)

a) Zwischenbild: Löffel wird in den Schürzengurt gesteckt, beide Hände frei, greifen zum Teig.
Anhängen: A, B (`nebet_stand_x8.png`), C (`nebet_teig_kneten_1_x8.png`).

```text
POSES (left to right), two poses of the cook, feet unchanged:
(1) tucking the wooden ladle into her apron belt at the hip with her near hand, the far hand already reaching forward at waist height;
(2) both hands empty and reaching forward at waist height towards a lump of pale dough held in front of her, the ladle handle sticking up from the apron belt.
Each pose shows exactly TWO arms and TWO hands. The apron keeps the same flour stains as image B.
```
Einbau: teig_kneten Folge 0 → Z1 → Z2 → 1 …; in teig_kneten 1–4 Löffel im Gurt einheitlich (1041).

b) mehl_wischen Bild 1 neu (Hand- und Löffelkanten überlagert).
Anhängen: B, C0 (`nebet_mehl_wischen_0_x8.png`), C2 (`nebet_mehl_wischen_2_x8.png`).

```text
Draw the cook halfway between image C0 and image C2: the far hand holds the wooden ladle upright in front of her belly exactly like in image C2, the near hand is rising towards her cheek, back of the hand forward, at shoulder height. Exactly TWO arms and TWO hands, nothing overlapping in front of the chest. Same feet, head and apron as image C0.
```

## 6. Zeremonienmeister – ankuendigen (1053), als Bogen neu

Problem: Stab wechselt die Seite, Rolle ist schon offen. Uneinheitlich gezeichnet, daher nicht flicken, sondern vier Posen aus dem Stand (Stab rechte/vordere Hand, Rolle linke/hintere Hand).
Anhängen: A, B (`zeremonienmeister_stand_x8.png`).

```text
POSES (left to right), four poses, feet unchanged:
(1) the gilded staff raised high in his near hand, arm stretched up, mouth open announcing, the rolled plan still closed in his far hand at the hip;
(2) the staff lowered back to its standing place on the floor in the near hand, the far hand lifting the closed rolled plan to chest height;
(3) the staff leaned into the crook of his near arm, both hands at chest height opening the rolled plan, half unrolled;
(4) the plan fully unrolled held in both hands, reading aloud, the staff still leaning in the crook of the near arm, its foot on the floor at the same place as on the attached standing pose.
Each pose shows exactly TWO arms and TWO hands; the staff is always on the near side of his body.
```
Folge: S → 1 → 2 → 3 → 4 (lange) → 3 → 2 → S.

## 7. Zeremonienmeister – federkrone (1052)

Bild 1: beide Hände am Kopf, Rolle weg, Stab steht frei. Neu: Stab an die Schulter gelehnt, Rolle unter den Arm geklemmt.
Anhängen: A, C (`zeremonienmeister_federkrone_1_x8.png`).

```text
Redraw image C: both hands still adjust the feather headpiece, but the gilded staff leans against his near shoulder (its foot on the floor at the same place as on the standing pose) and the closed rolled plan is clamped under his far armpit. Exactly TWO arms and TWO hands.
```

## 8. Hermes – Stand → Redehaltung (optional, 1035)

Zwischenbild: aus dem federnden Laufschritt auf beide Sohlen, Hand greift zur Tasche. Erst zeigen, wenn Sebastian es will (nr_1035 wurde verworfen).
Anhängen: A, B (`hermes_stand_x8.png`), C (`hermes_reden_pose_0_x8.png`).

```text
Draw the messenger halfway between image B and image C: coming to a stop, the back foot just touching down, both soles almost flat, knees slightly bent; the near hand pulling a rolled letter out of the satchel. Exactly TWO arms and TWO legs.
```

## 9. Fährmann – gaehnen_stab (1034)

Bild 1/2: Stange kippt die Richtung, Fuß springt 18 px. Neu: Stangenfuß bleibt wo im Stand.
Anhängen: A, B (`faehrmann_stand_x8.png`).

```text
POSES (left to right), three poses, feet unchanged, the punting pole stands in exactly the same place and angle as on image B in all poses:
(1) both hands stacked on the pole at chest height, leaning his weight on it, eyes heavy;
(2) a big yawn, head tilted back, the straw hat sliding back onto his neck, both hands still on the pole;
(3) the yawn ends, one hand still on the pole, the other hand rubbing his eye, hat on his neck.
Exactly TWO arms and TWO hands in every pose.
```

## 10. Hieron – finger_trommeln (1009)

Unterarme verschränkt, keine sichtbare Fingerspitze. Neu: obere Hand liegt auf dem blauen Ärmel, Finger abwechselnd hoch und runter.
Anhängen: A, B (`hieron_stand_x8.png`).

```text
POSES (left to right), three poses, arms crossed as on image B, only the fingers of the upper hand (lying on the blue cloak sleeve of the other arm) change:
(1) all four fingers lifted clearly off the sleeve, fingertips visible as a little fan;
(2) index finger down tapping, the others lifted;
(3) all fingers down flat on the sleeve.
Draw the hand larger and clearer than on image B, skin color exactly as on image B.
```

## 11. Beamter 2 – stempel_anhauchen Bild 2 (1029)

Bild 2 hält den Stempel wie ein Fernrohr, freier Arm verschwindet.
Anhängen: A, B, C1 (`beamter_2_stempel_anhauchen_1_x8.png`).

```text
Redraw image C1 with only this change: he turns the wooden stamp so that its flat rubber face points at his own face (handle pointing away from him), inspecting it closely through his spectacles. The free near forearm stays visible in front of his belly exactly as in image C1. Exactly TWO arms and TWO hands.
```

## 12. Schildkröte – halb eingezogen (1045 Teil 2)

Zwischen 2 und 3 verschwinden Kopf und Füße auf einmal.
Anhängen: A, C2 (`schildkroete_kopf_einziehen_2_x8.png`), C3 (`schildkroete_kopf_einziehen_3_x8.png`).

```text
Draw the tortoise halfway between image C2 and image C3: head half pulled into the shell (only the face and headband still showing at the shell opening), the legs half pulled in (short stumps under the shell rim). Same shell shape and the same dark shell pattern as image C2.
```
Panzerzeichnung in 0–6 vereinheitlichen per Code (aus S).

## 13. Hofkater – weggehen Vorderpfoten (1019)

Tier-Gang: nach Lehre Abschnitt 4 Bild für Bild nachmalen, Beinstellung aus Vierbeiner-Clip. Erst EIN Bild zeigen. Kosten: 8 Bilder je ~0,10 $ plus Meshy-Vierbeiner-Clip, falls kein Render vorhanden (vor Start prüfen, Freigabe nötig).

## Danach (ohne Gemini)

- Läufe 1010 (Leonidas walk), 1021 (Fährmann walk, Stange mitführen), 1022/1023 (Leonidas losrennen): Teile-Rig mit vorhandenen Clips (`tools/lauf_rig/clips`), läuft in der Cloud, keine Kosten. Erst ein Bild zeigen.
- Layout W2: 151, 153, 154, 375 u. a. (Figurenplätze, Schatten), 796 (Symbole über Minispielen): Code/YAML.
