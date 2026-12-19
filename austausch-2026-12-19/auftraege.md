# Welt 3, Welt 4, Finale: Gemini-Aufträge für den PC-Abend (14.12.2026)

Stand: Zweig claude/project-thread-7tgghg (PR 135, auf main f3327b31). Vorlagen in `vorlagen/`:
`<figur>_<bewegung>_streifen.png` = Stand S plus alle Bilder der Bewegung (3-fach), `<figur>_<bewegung>_<i>_x8.png` = einzelne Zelle 8-fach, `<figur>_stand_x8.png` = Stand 8-fach.
Anhängen: (A) Konzeptblatt der Figur vom PC (`assets\max\quelle\…`), (B) Stand 8-fach, (C) genannte Zielbilder 8-fach.
Modell wie Welt 2 (`gemini-nano-banana-2.1`, 2K), je Figur ein Chat, Rohbilder nach `assets\max\generiert\gemini\welt-3|welt-4|finale\stufe-c-2026-12-19\`.
Einbau: neue Module `tools/nacharbeit/stufe_c_welt3.py`, `_welt4.py`, `_finale.py` (Funktion `nr_<n>`), nur die geänderte Stelle einsetzen, Umriss der Figur.

## Kosten und Reihenfolge (Stand 19.12.)

- Freigabe Sebastian 14.12. ~10:45: Gemini Stufe C Welt 3/4/Finale bis 7 $ ZUSÄTZLICH zu stufe-c-gemini, für Priorität A und B. Läufe ohne Gemini.
- Harte Grenze im Skript 7,00 $, Meldung bei 4,90 $ (70 %). Erst EIN Probebild (A1), Preis aus dem Protokoll messen, hochrechnen.
- Reihenfolge: A1–A18, dann B1–B21 (B17 Hauptmenü zuletzt).
- Vorlagen in `vorlagen/` sind am 19.12. aus main 6d2683d3 neu erzeugt.

## Gemeinsame Bausteine

- STYLE Posenbogen: wie `docs/grafik/fertige-prompts/welt-N.md`, Abschnitt Posenbögen (eine Reihe, höchstens vier Posen, eigene Spalten mit Magenta dazwischen, frozen still pose, solid flat magenta #ff00ff).
- Bei jedem Armwechsel: „Each pose shows exactly TWO arms and TWO hands. Say for each hand what it holds.“
- Zwischenbild-Rahmen: „Redraw the character from image B in exactly the same style, size, colors and position. Change only <Teil>. Everything else identical in placement: same feet, same baseline, same head. Solid flat magenta background.“

---

## Priorität A (im Spiel gut sichtbar)

### A1. Schmidt brille_ab: Mappe in 1 bis 3 (1137)
Anhängen: B (`schmidt_stand_x8.png`), C (`schmidt_brille_ab_1_x8.png`, `_3_x8.png`).
```text
Redraw image C in exactly the same style, size and position. Add the green folder from image B back under his far arm, pressed against his side exactly as in image B. His near hand stays at the glasses as in image C. Exactly TWO arms and TWO hands: the far hand holds the folder, the near hand holds the glasses. Solid flat magenta background.
```
Je ein Bild für 1, 2, 3 (gleicher Chat). Einbau: nur Fernarm + Mappe einsetzen.

### A2. Kommissar: Bilder wie Stand (1245, 1248)
Problem: reden_finger 1, seufzen 1/2, notieren, notizbuch_zu, taste_geben sind eine andere Zeichnung (Mantel länger, Hosen breiter, braune Schuhe). Pixel-Übernahme passt nicht, weil Mantel und Arme anders sitzen.
Anhängen: A, B (`kommissar_stand_x8.png`), Streifen `kommissar_reden_finger_streifen.png`, `kommissar_taste_geben_streifen.png`.
```text
POSES (left to right), four poses of the detective from image B, drawn exactly like image B from the waist down (same coat hem length, same trousers, same black shoes, same feet position) and with the same dark moustache outline:
(1) raising his near index finger to chest height while talking;
(2) shoulders sunk, sighing, both arms hanging, notebook in the far hand;
(3) reaching out with the near arm, a small dark button between thumb and index finger, the notebook held at the hip by the far hand;
(4) the near arm reaching out with the hand open and empty, palm up, notebook at the hip.
Each pose shows exactly TWO arms and TWO hands.
```
Einbau: reden_finger 1 = P1, seufzen 1/2 = P2 (2 aus P2 mit 1 px tieferen Schultern), taste_geben: 2 → P3 halten → P4 zurück (1248).

### A3. Zappmann aufstehen / halb_aufstehen / fernbedienung (1310, 1311)
Anhängen: A, B (`zappmann_stand_x8.png`), Streifen `zappmann_halb_aufstehen_streifen.png`, `zappmann_aufstehen_streifen.png`.
```text
POSES (left to right), three poses of the talk show host on the purple sofa edge, the NEAR shoe stays planted on the floor under his knee in all three poses at exactly the same spot:
(1) leaning back, the remote control in his near hand on the thigh;
(2) pushing himself up halfway, knees strongly bent, the remote control already at the hip pocket, half tucked in;
(3) sitting down again with strongly bent knees, buttocks just touching the sofa edge, hands on knees.
Each pose shows exactly TWO arms and TWO hands.
```
Einbau: halb_aufstehen 2 = P2-Füße, Sitzpose 3 vorher P3; aufstehen 2 = P2 (Fernbedienung an der Tasche).

### A4. Wonder Wilma seil_werfen und seil_schwingen (1305, 1306)
Anhängen: A, B, Streifen `wonder_wilma_seil_schwingen_streifen.png`, `wonder_wilma_seil_werfen_streifen.png`.
```text
POSES (left to right), four poses, feet unchanged as in image B, the lasso loop spinning above her head held by her raised near hand: the rope's connecting piece from the hand to the loop sits at (1) the front edge of the loop, (2) the right edge, (3) the back edge, (4) the left edge, the wrist turning along a few pixels each time. The rope never crosses the loop diagonally. Exactly TWO arms and TWO hands; the far hand holds the coiled rope end at the hip.
```
Zweiter Bogen (werfen): „(1) the thrown loop flying in front of her hand at head height, the free end trailing to her hand; (2) the rope hanging loose in a low slack curve in front of her, being pulled back.“ Einbau: werfen 2 = P1, Rücklauf mit P2 vor 0.

### A5. Morphaeus Schild in der Hand (1144, 1147) und Kinn/Bart (1143)
Anhängen: A, B, Streifen `morphaeus_leere_hand_streifen.png`, `morphaeus_nicken_streifen.png`.
```text
Redraw image C (leere_hand 2) in exactly the same style and position, but his hanging far hand still holds the small sign by its edge, the sign hanging down beside his leg. The other open hand unchanged. Exactly TWO arms and TWO hands.
```
Nicken: „Redraw image C (nicken 3) with the head tilted forward and down around the neck: chin and beard drawn lower and in front, the collar closed under the chin, beard full length as in image B.“

### A6. Orakel-Oma Blech (1139)
Anhängen: A, B, Streifen `orakel_oma_ofen_streifen.png`, `_stirn_`, `_haende_falten_`, `_zum_regal_`.
```text
POSES (left to right), four poses, feet unchanged as in image B:
(1) the dark baking tray just put down: it now rests on a small side table at her hip, her red oven gloves empty, hands folded in front of the apron;
(2) wiping her forehead with the near gloved hand, the tray still held in the far hand at the hip;
(3) pointing to the side with the near hand, the tray still in the far hand;
(4) reaching towards the oven with both hands, the tray already put down (not visible).
Each pose shows exactly TWO arms and TWO hands.
```
Einbau: einhändige Gesten (stirn, zum_regal) mit Blech in der freien Hand, beidhändige (haende_falten, ofen) starten aus P1.

### A7. Kalle lachen mit Brille (1136)
Anhängen: B, C (`kalle_lachen_2_x8.png`, `kalle_lachen_1_x8.png`).
```text
Redraw image C (lachen 2, eyes closed laughing) in exactly the same style, size and position, but keep the round glasses on his nose exactly as in image D (lachen 1): same rims, same bridge, the closed eyes visible behind the lenses. Headset unchanged. Solid flat magenta background.
```

### A8. Gepard hinlegen und rennen (1239, 1240)
Anhängen: A, B, Streifen `gepard_hinlegen_streifen.png`, `gepard_rennen_streifen.png`.
```text
POSES (left to right), three poses of the cheetah lying down from the sitting pose in image B, hips stay where they are in image B:
(1) front paws sliding forward a little, tail tip low near the floor, the medal on its ribbon still under the throat;
(2) chest lowering, front legs half folded, tongue just visible;
(3) lying, head up, tongue tip still visible.
```
Rennen 5: nur das Band am Hals wie 4 und 6 (Zwischenbild-Rahmen „Change only the ribbon and medal“).

### A9. Sitcom-Vater aufspringen Landung (1299) und Huhn (1300)
Anhängen: B, Streifen `sitcom_vater_aufspringen_streifen.png`, `sitcom_vater_dose_streicheln_streifen.png`.
```text
POSES (left to right): (1) landing from the jump, knees bent, legs already apart, slippers angled to land flat; (2) clutching the white chicken tightly, fingers pushed under its wing; (3) stroking the chicken, the near hand flat on the chicken's back.
Each pose shows exactly TWO arms and TWO hands. The chicken stays under his far arm.
```

### A10. Zombie ins_grab / aufstehen (1312)
Anhängen: B, Streifen `zombie_ins_grab_streifen.png`.
```text
Redraw image C (ins_grab 3) in exactly the same style: the zombie already sunk a little lower, the earth mound in FRONT of his lower shins, both feet hidden behind the mound, no leg sticking out to the side.
```
Einbau: ins_grab 3 und aufstehen 4 (gespiegelte Reihenfolge).

### A11. Hausmeister ofentuer_halten (1128) und arm_drehen 3 (1126)
Anhängen: B, Streifen `hausmeister_ofentuer_halten_streifen.png`, `hausmeister_arm_drehen_3_x8.png`.
```text
POSES (left to right): (1)(2)(3) as the attached ofentuer_halten poses, but drawn with exactly the colors and eye of image B, the mop leaning against his hip in all three poses; (4) arm_drehen 3 with the near hand clearly drawn at the end of the forearm, overlapping the mop handle by two fingers.
```

### A12. FBI-Agent Gerät und Taste (1232, 1233)
Anhängen: B, Streifen `fbi_agent_geraet_streifen.png`, `fbi_agent_taste_geben_streifen.png`.
```text
POSES (left to right): (1) holding the small dark device in front of his chest with both hands; (2) the near arm stretched out offering the device, far hand at the hip; (3) the near arm coming back with the hand open and empty.
Each pose shows exactly TWO arms and TWO hands.
```

### A13. Oma kuchen_schneiden (1356), keks_beissen (1383), gabel (1384)
Anhängen: B (`oma_stand_x8.png`), C (`oma_kuchen_schneiden_1_x8.png`, `oma_keks_beissen_1_x8.png`, `oma_gabel_1_x8.png`).
```text
Redraw image C in exactly the same style and position; change only the near hand and forearm: (a) cake: the knife tip tilted down and lowered by a few pixels into the cake; (b) cookie: a whole round cookie with a darker baked edge held just in front of the mouth, not touching yet; (c) fork: a short light metal neck and two separate tine tips between fist and bite.
```
Je ein Bild (a, b, c). Unterkörper bleibt aus dem Stand (nr_1380).

### A14. Zeldina Finale decke_ansehen, kuchenteller, abstauben (1385–1387)
Anhängen: B (`zeldina_finale_stand_x8.png`), C (jeweils Bild 1 8-fach).
```text
Redraw image C in exactly the same style and position; change only the arm and held object: (a) decke_ansehen: the wand stays in the SAME hand as in image B, tilted outwards, the other hand at the chin; (b) kuchenteller: the plate a little in front of her body with a light rim sticking out left and right of the cake slice; (c) abstauben: the open hand a few pixels lower and further out on the skirt fold.
```
Unterkörper bleibt aus dem Stand (nr_1390). 1388 massband entfällt (läuft im Spiel nie).

### A15. Mutter erschrocken Füße (1353)
Anhängen: B (`mutter_stand_x8.png`), C (`mutter_erschrocken_1_x8.png`).
```text
Redraw image C in exactly the same style and position; the far shoe stays exactly where it is in image B, only the near foot steps back a little; knees bent, the raised hand unchanged.
```

### A16. Deckert seitschritt Landung (1117), rede_geste (1142), notieren Stift (1141)
Anhängen: B, Streifen `deckert_seitschritt_streifen.png`, `deckert_rede_geste_streifen.png`, `deckert_notieren_streifen.png`.
```text
POSES (left to right): (1) the stepped-out shoe set down flat on the floor, hips moving over it; (2) the pen arm lifted with the elbow at chest height; (3) the pen arm higher, pen pointing up while talking; (4) the pen tip on the notepad, moved two pixels to the right as if writing.
Each pose shows exactly TWO arms and TWO hands: notepad in the far hand, pen in the near hand.
```
Runde 3 (Sebastian): in notieren wechselt der Stift von der hängenden in die vordere Hand (Bild 3→4) und der Block die Hand; die ganze Folge braucht dieselbe Handverteilung. Wenn die vier Posen das nicht abdecken, notieren 3 und 4 zusätzlich als Bogen 2 neu (Block in der fernen Hand, Stift in der nahen).

### A17. Orakel-Oma sparschwein: Blech weg, Schwein holen (1140, Runde 3)
Im Spiel bei W3_KUCH_ORA_0170 („seufzt, reicht das Sparschwein“). Bisher wird das Blech von Bild 0 auf 1 zum Schwein. Anhängen: A, B (`orakel_oma_stand_x8.png`), Streifen `orakel_oma_sparschwein_streifen.png`, C (`orakel_oma_sparschwein_1_x8.png`).
```text
POSES (left to right), feet unchanged as in image B, same head as image B:
(1) she lowers the dark baking tray and puts it down out of view to the side, the near red oven glove now empty and open;
(2) the near gloved hand reaches into the apron pocket;
(3) she pulls the small blue piggy bank out of the apron pocket, held in the near glove;
(4) both gloves hold the piggy bank in front of her chest as in image C.
Each pose shows exactly TWO arms and TWO hands.
```
Einbau: sparschwein 0 → P1 → P2 → P3 → (1)=P4/C → 2, Kopf aus Stand (in 1/2 weicht das Gesicht ab).

### A18. Moderwort ohne Stab / mit Kochlöffel, Zeldina mit Stab (Phase 3, Sebastian 14.12. 13:08 „Empfehlung umsetzen“)
Ablauf im Thronsaal: Niesen (W1_THRO_MOD_0250) → Stab fliegt zu Zeldina (stab_fangen) → bis zum Kochlöffel (0280) hat Moderwort KEINEN Stab, Zeldina hält ihn → ab 0280 zaubert Moderwort mit dem Kochlöffel. Heute springt der Stab im Stand zurück zu ihm.
Bogen 1, anhängen: A, B (`moderwort_stand_x8.png`), Streifen `moderwort_niesen_streifen.png`, `moderwort_zaubern_streifen.png`.
```text
POSES (left to right), body, robe, face and feet exactly as in image B:
(1) standing, the near hand empty and relaxed at the robe, NO staff anywhere;
(2) standing, holding a plain wooden cooking spoon in the near hand exactly where the staff was held in image B;
(3) the casting pose of the zaubern strip (arm stretched forward) but holding the wooden cooking spoon instead of the staff.
Each pose shows exactly TWO arms and TWO hands; the far hand still holds the handkerchief.
```
Bogen 2, anhängen: A, B (`zeldina_stand_x8.png`), C (`zeldina_stab_fangen_2_x8.png`), Streifen `zeldina_stab_fangen_streifen.png`.
```text
POSES: (1) standing exactly as in image B, but holding the dark twisted wizard staff from image C upright in the near hand at chest height; (2) same, the mouth slightly open for talking.
Each pose shows exactly TWO arms and TWO hands.
```
Einbau: neue Bewegungen idle_ohne_stab / idle_kochloeffel (Moderwort) und idle_stab (Zeldina) plus Mund aus dem Stand; Raum schaltet nach W1_MOD_GENIEST bzw. nach 0280 um (room_thronsaal.gd). zaubern nach 0280 mit Löffel-Pose 3.

## Priorität B (Feinschliff, wenn Budget da)

- B1 1108 Max-Ente watscheln 2: anderer Schuh vorn und tiefer (Zwischenbild-Rahmen, C = `max_ente_watscheln_2_x8.png`).
- B2 1125 Frau mit Regenschirm schimpfen: Zwischenpose Schirm schräg auf Hüfthöhe, Knie halb (C = `_0_` und `_3_`).
- B3 1130 Herr Vier schale_hinstellen: Schale bleibt stehen, Finger ziehen weg (C = `_2_`).
- B4 1150 Opa-Hologramm flehen: Hände auf Kinnhöhe (C = `_1_`).
- B5 1151 Piepsi drucken: Blatt gelöst, tiefer (C = `_3_`).
- B6 1157 Rebellin karton: Übergabepose, Essenskarton abgestellt (C = `_0_`, `_1_`).
- B7 1161 Schmidt ohne Brille: freier Gestenarm wie Schmidts rede_geste (B = `schmidt_ohne_brille_stand_x8.png`).
- B8 1190 Fledermann kopfüber laken_werfen: Finger geöffnet, Tuch löst sich seitlich (C = `_1_`).
- B9 1200 Löwe sprung_krone: Hinterläufe angewinkelt in 1, Landung mit Vorderpfoten in 3.
- B10 1226 Dr. Werbepause gestank_flucht: Kopf in Breite wie 0, Fußaufsatz.
- B11 1229 Erzähler drehbuch_suchen/zurueck: freier Arm ohne Buch.
- B12 1237 Geier eincremen: Spiegelrand neben dem Flügel, Cremestrich.
- B13 1241/1242 Gerd Glück winken, Etikett an festem Ärmel.
- B14 1304 Wettkandidat buntstift: Stift in 2 sichtbar lang.
- B15 1307–1309 Zappmann arme_ausbreiten (Arme näher am Rumpf vorher), sofa_klopfen (Handgelenk hoch), starren (Brille fest).
- B16 1370 Modell 08/15 arm_drehen: Pose 1 bis Schulterhöhe nach hinten.
- B18 1132 Herr Vier glueckskeks 2: Hände getrennt, zwei Kekshälften mit ockerfarbener Kante (C = `herr_vier_glueckskeks_2_x8.png`).
- B19 1135 Kalle kabel 4: Schuhe wie im Stand (Bild 4 ist barfuß!), Kabelende bleibt am Boden liegen (C = `kalle_kabel_4_x8.png`, `_2_`).
- B20 1251 Löwe schnauben 1: Körper, Bauch und Ellenbogen wie Bild 0, nur Kopf, Nasenstoß und Schwanz neu (C = `loewe_schnauben_1_x8.png`).
- B21 1231 Fabrikarbeiter hebel und 1296 Sicherheitsmann seitschritt: belasteter Schuh in allen Bildern deckungsgleich (Zwischenbild-Rahmen „Change only the legs“).
- B17 1438 Hauptmenü: Zapp-O-Mat aus dem Dachboden-Fernseher (Hintergrundbild, eigener Prompt nach `docs/grafik/00-stil-und-werkzeuge.md`).

## Läufe (PC: Meshy-Clip + Teile-Rig, keine Gemini-Kosten)

1106 Deckert walk, 1119 Klon walk, 1120 Klon treppe, 1121/1122 Schuhe Schmidt/Morphaeus, 1298 Sitcom-Vater walk, 1358–1361 Mutter walk, 1362/1363 Oma walk, 1365/1366 Zeldina Finale walk. Dazu 1243 Hyäne walk (Runde 3, Sebastian): das ferne Hinterbein ist im Grundbogen in allen 8 Bildern fast gleich gezeichnet, es braucht einen echten Vierbeiner-Gang (Hinterbeine gegenphasig). Clips in `tools/lauf_rig/clips` prüfen; wo einer passt, geht das Teile-Rig auch in der Cloud.

## In der Cloud per Pixel erledigt (PR 135, Runde 2)

1113 Kalle tippen (Anschläge im Halt), 1116 Bernd (Drehung ohne Größenstoß, steigt), 1243 Hyäne (Kopf, Rücken, Schwanz aus Bild 7), 1295 Nashorn (Atmen aus Bild 0), 1369 Modell 08/15 Rad (fest, Nabe dreht).
