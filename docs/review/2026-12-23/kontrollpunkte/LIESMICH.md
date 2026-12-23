# Kontrollpunkte des Reviews vom 23.12.2026

Echte Spielstände aus den Prüfläufen, alle mit Klicks erspielt (Ausnahme unten). Sie dienen dazu, Funde nachzustellen und Korrekturen zu prüfen. Stand des Spiels: `main` f5429588.

**Benutzen:** Datei in den Ordner `staende/` des Laufordners der Fernsteuerung legen und im Hauptmenü mit `stand holen NAME` laden (Anleitung: `werkzeuge/pruefer-anleitung.md`). Die Startstände `welt3_ende` und `welt4_ende` liegen in `game/tests/klickwege/anfang/`.

**Fallen:** Es gelten die Hinweise aus `docs/review/2026-11-21/kontrollpunkte/ACHTUNG-stand-holen.md`. Neu dazu: Jeder Stand trägt die Laufflächen aller Räume vom Tag der Aufnahme (Fund R6-W4-104). Nach einer Layout-Änderung an einem Raum sind diese Stände dort nicht mehr verlässlich.

| Datei | Raum | Wo im Spiel, wofür |
|---|---|---|
| `welt-4/w4_02_nach_R2.json` | Gluecksrad | Glücksrad nach dem Quiz; Ausgang für R6-W4-101, 102, 113 |
| `welt-4/w4_06_nach_R4.json` | Savanne | Savanne, Hyäne überführt |
| `welt-4/w4_08_nach_R5.json` | Friedhof | Friedhof nach dem Tanz |
| `welt-4/w4_10_nach_R9.json` | Gluecksrad | Glücksrad nach der Bonusrunde, Adapter im Inventar |
| `welt-4/w4_12_nach_R6.json` | SpukhausKeller | Keller, Genre-Tür offen (R6-W4-202, 203) |
| `welt-4/w4_14_nach_R7.json` | SpukhausHalle | Halle nach der Lichterkette |
| `welt-4/w4_16_nach_R10.json` | FondueFabrik | Fabrik, Max ist Käsemann |
| `welt-4/w4_18_nach_R11.json` | WerbespotSet | Werbespot-Set, R11 gelöst |
| `welt-4/w4_22_nach_R12.json` | Empfang | Empfang, R12 gelöst |
| `welt-4/w4a_07_kueche_kommissar_gast.json` | SitcomKueche | Küche, Kommissar als Gast (R6-W4-106) |
| `welt-4/w4a_16_glueck_vor_R9.json` | Gluecksrad | Glücksrad vor der Bonusrunde, alle Antworten bekannt |
| `welt-4/w4b_empf_vor_r12b.json` | Empfang | Empfang vor den Schränken; Wache atmet (R6-AN-304, R6-PR-201, R6-W4-211, 212) |
| `welt-4/w4b_halle_vor_r7.json` | SpukhausHalle | Halle vor der Lichterkette |
| `welt-4/w4b_kampf3.json` | ZappmannsStudio | Studio, Kampf Stufe 3 (R6-W4-213, 229) |
| `welt-4/w4b_keller_vor_r6.json` | SpukhausKeller | Keller vor der Genre-Tür (R6-W4-201) |
| `welt-4/w4b_nach_r13.json` | ZappmannsStudio | Studio nach dem Sieg, vor dem Welt-Ende (R6-W4-214) |
| `welt-4/w4b_stud_ankunft.json` | ZappmannsStudio | Zappmanns Studio, Ankunft |
| `welt-4/w4b_werb_vor_r11d.json` | WerbespotSet | Werbespot-Set vor dem Sortierbildschirm (R6-W4-208) |
| `finale/fi_00_start.json` | ZappmannsStudio | Finale beginnt (Kanal 999, vor der Heimkehr) |
| `finale/fi_02_stufe1.json` | Dachboden | Dachboden, Stufe 1; von hier R6-FI-03 nachgestellt |
| `finale/fi_04_raetsel.json` | Dachboden | Rätsel am Empfänger beginnt |
| `finale/fi_10_vor_D.json` | Dachboden | alle Schritte bis auf die rote Taste erledigt |
| `finale/fi_11_aufl_halb.json` | Dachboden | mitten in der Auflösung |
| `finale/fi_12_wohnzimmer.json` | Wohnzimmer | Wohnzimmer, Geburtstag, frei; Ausgang für R6-FI-02, 12, 13, 15 |
| `finale/fi_13_dach_nach_aufl.json` | Dachboden | Dachboden nach der Auflösung (R6-FI-14, 15) |
| `finale/fi_14_supermarkt.json` | Supermarkt | vor dem Supermarkt, frei; Ausgang für R6-FI-05, 07, 08 |
| `finale/h_robo.json` | ZappmannsStudio | hergestellt, siehe unten |
| `finale/k_12_wohn_ohne_kekse.json` | Wohnzimmer | Wohnzimmer in der Fassung ohne Kekse |

`finale/h_robo.json` ist hergestellt, nicht erspielt: `welt4_ende` mit gesetztem Schalter `W3_FREUND_0815`, um die Fassung des Finales mit Roboter zu prüfen (`werkzeuge/fi_stand_herstellen.py`). Alle anderen Stände sind mit Klicks erspielt.
