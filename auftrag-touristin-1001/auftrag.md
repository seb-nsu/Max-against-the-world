# Touristin – brille_putzen, Griff zur Brille (Fund 1001), 16.12.2026

Sebastian 16.12.: Der Fächer verschwindet einfach, und es fehlt die Armbewegung, mit der sie zur Brille greift.
Neue Folge: B (Stand, Fächer offen) → Z (Fächer in der Hand zugeklappt, schon in der Cloud gepixelt) → **P1 → P2 → P3 (Gemini)** → C (Brille abgenommen, vorhandenes Bild 1) → Bild 2 (putzen) → Rückweg.

Anhängen: (A) Konzeptblatt der Touristin vom PC (`assets\max\quelle\…`, suchen), (B) `B_touristin_stand_x8.png`, (Z) `Z_touristin_faecher_zu_x8.png`, (C) `C_touristin_brille_ab_x8.png`.
Modell wie bisher (`gemini-nano-banana-2.1`, 2K), alles in einem Chat. Rohbilder nach `assets\max\generiert\gemini\welt-2\stufe-c-2026-12-16d\`.

Kosten: 1 Posenbogen + höchstens 2 Wiederholungen, ~0,10–0,25 $ je Bild → **harte Grenze 0,80 $**. stufe-c-gemini steht bei ~8,5/10 $.

```text
Pose sheet in exactly the pixel-art style, size, colors and proportions of image B (the tourist woman in the purple wrap, white dress, dark sunglasses, small brown amphora tucked under her far arm). One row, THREE poses, each in its own column with at least one head-width of solid flat magenta #ff00ff between them, frozen still poses, same feet, same baseline, same head size in all three. She stands facing right exactly as in image B.
The poses go from image Z to image C:
(1) Like image Z, but the folded fan now hangs on its thin dark cord at her right side, exactly where it hangs in image C (a narrow closed fan, darker brown wood). The hand that held the fan is now empty and still in front of her chest. Sunglasses on her face.
(2) Her near hand rises toward her face, elbow lifting, fingers open reaching for the sunglasses; her far hand lifts from the amphora toward her face as well. Sunglasses still on her face.
(3) Both hands at the sunglasses, fingertips on the two temple arms at the sides of her face, about to pull them off. Sunglasses still on her face.
Each pose shows exactly TWO arms and TWO hands. The amphora stays tucked under her far arm in all poses as in image C. The folded fan hangs on its cord in all three poses and is never held.
END POSE: image C (sunglasses off, held in front of her face); do not draw that pose.
```

Rückgabe: Rohbild(er) + kurze Notiz nach `rueckgabe-touristin-1001/` auf diesem Zweig, Kosten in `docs/ki-protokoll.csv` im PC-Klon (uncommittet lassen wie bisher).

## Nachtrag 2: Übergabe des Fächers (eine Pose)

Problem in Bogen 3: In Z hält die quer über der Brust liegende Hand den zugeklappten Fächer, in P1 hängt er plötzlich an der ANDEREN Hand an der Hüfte. Es fehlt die Übergabe.
Anhängen: A (Konzeptblatt wie vorhin), `Z_x8.png` (Bild Z), `P1_x8.png` (Bild P1, eingebaute Fassung). Im selben Chat wie Bogen 3, falls noch offen, sonst neu.

```text
Draw ONE single pose of the tourist woman, exactly halfway between image Z and image P1, same pixel-art style, size, colors, feet, baseline and head as image Z. The arm that lies across her chest in image Z (holding the folded fan) has moved down to her right hip, still holding the folded closed fan by its thin dark cord. Her other hand has come out of the purple wrap at her right side, at hip height, and grabs the same cord just below it, so both hands touch the cord at the hip. The amphora stays tucked under her arm exactly as in image P1. Sunglasses on her face. Exactly TWO arms and TWO hands. Solid flat magenta #ff00ff background.
```
Kosten: 1 Bild + höchstens 1 Wiederholung, Grenze 0,25 $. Rückgabe nach `rueckgabe-touristin-1001/` (`touristin_uebergabe_<n>.png`, notiz.md ergänzen).
