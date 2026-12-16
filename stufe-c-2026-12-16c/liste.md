# Stufe C 16.12.2026 (c): Leonidas „losrennen“ als echter Laufzyklus

Auftrag: 8 Bilder (100 ms, 260 px/s), Arme und Beine gegengleich, Bild 4–7 mit dem anderen Bein und Arm vorn.
Freigabe `stufe-c-gemini`, Grenze für diesen Auftrag 2 $. Verbraucht: **1,96 $** (7 × Nano Banana 2.1 à 0,07 $,
11 × Gemini 3 Pro Image à 0,134 $; der MCP schreibt für Pro 0 $ ins eingang-Protokoll, im Repo-Protokoll steht der
geschätzte Listenpreis).

Farbcode: hell mit weißen Doppelstreifen = naher Arm/nahes Bein, dunkelblau = ferner Arm/fernes Bein.

## Ergebnis: die 8 Bilder

| Bild | Phase | Bein vorn / Standbein | Arm vorn | Quelle |
|---|---|---|---|---|
| 0 | Kontakt | hell vorn, Ferse auf | dunkel | `A_5_pro.png` Pose 1 |
| 1 | Abfedern | hell steht, dunkel hinten auf Zehen | dunkel (tief) | `B_1_pro.png` Pose 2 (= `B_2_pro.png` Pose 2) |
| 2 | Abdruck | hell streckt nach hinten, dunkles Knie hoch | hell | `A_5_pro.png` Pose 3 |
| 3 | Flug/Landung | dunkel vorn, hell hinten | hell | `A_5_pro.png` Pose 4 |
| 4 | Kontakt | dunkel vorn, Ferse auf | hell | `B1_einzel_pro_2.png` |
| 5 | Abfedern | dunkel steht, helles Bein hinten hochgeklappt | hell | `B2_einzel_pro.png` |
| 6 | Abdruck | dunkel streckt nach hinten, helles Knie hoch | dunkel | `B3_einzel_pro_3.png` |
| 7 | Flug | hell vorn in der Luft, dunkel hinten | dunkel | `B4_einzel_pro.png` |

Zusammengesetzt in `hilfen/losrennen_8_bogen.png` (8 Zellen 198×223, transparent, wie im Spielbogen),
Vorschau `hilfen/losrennen_8_vorschau.gif` (100 ms, 2×) und `hilfen/losrennen_8_streifen.png`.
Skalierung über die Breite des Helmbuschs (0,9 × Vorlage), Füße auf eine Bodenlinie, Bild 3 und 7 6 px höher.
Skripte: `hilfen/montage.py` (Zusammensetzen), `hilfen/spalten.py` (Bögen in Einzelposen), `hilfen/mannequin.py` (Posen-Puppe).

Bekannte Schwächen:
- Bild 3 und 4 sind sich ähnlich (beide dunkles Bein vorn nahe am Boden); Bild 3 ist kein richtiger Flug.
- Bild 7 ist etwas breiter gezeichnet (Jacke offener) als die anderen; Bild 1 etwas schmaler.
- Die Einzelposen (1K) sind weicher als die Bögen (2K); beim Einbau Palette angleichen und Kanten härten.
- `B1_einzel_pro_2.png` hat eine gezeichnete Bodenlinie, die `montage.py` entfernt.

## Alle Rohbilder

| Datei | Modell | Inhalt | Bewertung |
|---|---|---|---|
| `leonidas_losrennen_gegen_1.png` | NB 2.1 | frühere Sitzung (15:25): 4 Gegenbilder | verworfen, weiter dasselbe Bein vorn |
| `A_1.png` | NB 2.1, 2K | Bogen A, 4 Posen nach Text | Posen 3–4: helles Bein bleibt vorn |
| `A_2.png` | NB 2.1, 2K | A_1 mit Korrektur Posen 3–4 | Beine in 3 richtig, Arme nicht getauscht |
| `E3_1.png`, `E4_1.png` | NB 2.1, 1K | Einzelposen Abdruck/Flug | Arme bzw. Beine falsch |
| `E3_2.png` | NB 2.1, 1K | E3_1, Arme tauschen | nur umgefärbt |
| (leer) | NB 2.1 | Bogen A nach Posen-Puppe | keine Antwort |
| `A_3.png` | NB 2.1, 2K | Bogen A nach Posen-Puppe | Beine gut, Arme in 3–4 falsch, Figur zu schmal |
| `A_4_pro.png` | Pro, 2K | Bogen A nach Posen-Puppe | Posen 1 und 3 richtig |
| `A_5_pro.png` | Pro, 2K | A_4 mit Korrektur Posen 2, 4 | **bester Bogen A** |
| `B_1_pro.png` | Pro, 2K | Bogen B aus A abgeleitet | Wechsel nicht umgesetzt; Pose 2 = Bild 1 |
| `B_2_pro.png` | Pro, 2K | B_1 korrigiert | kaum verändert; Pose 3 Beine als Vorlage |
| `B1_einzel_pro.png` | Pro, 1K | B Kontakt | falsches Bein |
| `B1_einzel_pro_2.png` | Pro, 1K | A_5 Pose 4, Beine auf Kontakt | **Bild 4** |
| `B2_einzel_pro.png` | Pro, 1K | B Abfedern | **Bild 5** |
| `B3_einzel_pro.png` | Pro, 1K | B Abdruck | Beine falsch |
| `B3_einzel_pro_2.png` | Pro, 1K | Arme getauscht | Beine dabei verändert |
| `B3_einzel_pro_3.png` | Pro, 1K | B3_einzel_pro_2, Beine auf Abdruck | **Bild 6** |
| `B4_einzel_pro.png` | Pro, 1K | B Flug | **Bild 7** |

Hilfen: `hilfen/vorlage_0-3_x2.png` (Stilvorlage, Spielbilder 17–20 ×2), `hilfen/mannequin_A.png` und
`mannequin_B.png` (Posen-Puppe, hell = nah, dunkel = fern).

## Was geholfen hat

Nano Banana 2.1 zeichnet den nahen (gestreiften) Arm immer hinten, egal wie der Prompt lautet. Erst Gemini 3 Pro
mit der selbst gezeichneten Posen-Puppe als zweitem Bild hat den gestreiften Arm nach vorn genommen. Mehrposen-Bögen
ließ Pro beim Korrigieren fast unverändert; Einzelposen mit „nur die Beine ändern“ bzw. „nur die Arme ändern“
haben funktioniert.

## Prompts (gekürzt; vollständig im eingang-Protokoll `Spiele-Basis\eingang\gemini\ki_protokoll.csv`)

- Bogen A (A_3, A_4_pro): „Draw a new pixel-art sprite sheet: the character from image 1 … posed EXACTLY like each of
  the 4 mannequins in image 2 … LIGHT blue limbs with a white line = his NEAR arm and NEAR leg … DARK navy limbs = his
  FAR arm and FAR leg … Arms are always opposite to the legs.“
- Korrektur (A_5_pro): „Keep poses 1 and 3 exactly … Redraw only poses 2 and 4 so that they match poses 2 and 4 of the
  mannequin …“
- Bogen B (B_1_pro): „Draw the SECOND half of the cycle … the same four phases in the same order, but with the OTHER arm
  and the OTHER leg forward …“
- Einzelbearbeitung (B1_einzel_pro_2, B3_einzel_pro_3): „Keep the head, torso, jacket, both ARMS … Change only the legs
  into the CONTACT/PUSH-OFF pose: …“

## Nachbesserung v2 (16.12., 15:45, ohne neue KI-Kosten)

Sebastian: „die weggehen animation ist irgendwie noch nicht richtig“. Nachgemessen:

1. **Füße rutschen.** Das Standbein wandert in den Bildern 0→2 (und 4→6) im Bild um ~104 px nach hinten, also in 0,2 s.
   Damit der Fuß am Boden stehen bleibt, braucht die Figur ~520 px/s. Bei den eingestellten 260 px/s (schritt_px 208)
   gleitet jeder Fuß pro Schritt ~50 px nach hinten weg – wirkt wie Laufband. Vergleich: `hilfen/lauf_260.gif` und
   `hilfen/lauf_520.gif`. Empfehlung: `schritt_px` ≈ 416 (520 px/s) oder die Schrittweite der Bilder halbieren.
2. **Kopf springt seitlich** um bis zu 23 px zwischen den Bildern (v1). v2 setzt den Helmbusch in jedem Bild auf dieselbe x-Stelle.
3. **Größe und Wippen unregelmäßig** (v1: Bild 7 um 15 px größer, Bild 5 = Abfedern höher als Kontakt).
   v2 skaliert auf feste Höhen: Kontakt/Abdruck 202, Abfedern 194/196, Flug 202 und 5 px angehoben →
   Kopf-Oberkante 17, 25, 17, 12, 17, 23, 17, 12 (gleichmäßiges Auf und Ab).
4. Bleibt: Bild 3 und 4 ähneln sich (kurzes Stocken), Bild 5 hat einen etwas kleineren Kopf.

Neue Dateien: `hilfen/losrennen_8_bogen_v2.png` (zum Einbau), `hilfen/lauf_260.gif`, `hilfen/lauf_520.gif`, `hilfen/montage2.py`.

## Aus Sebastians Gemini-Chat (16.12., 15:39, kostenlos) – derzeit beste Fassung

`aus-gemini-chat/Gemini_Generated_Gif_d3d63dca68bc4e19.gif`: 30 Bilder, 640×360, 100 ms, Lauf auf der Stelle,
Kopf steht fest. Ein Zyklus dauert 10 Bilder (Bild 10–19, Bild 20 ≈ Bild 10). Arme und Beine wechseln richtig;
der Oberkörper dreht dabei leicht zwischen Profil und Dreiviertel.

Daraus `aus-gemini-chat/gemini_chat_10_bogen.png`: 10 Zellen 198×223, Faktor 0,64, Magenta entfernt, Farben auf die
Palette der bisherigen Laufbilder (17–20) gesetzt. Das Standbein wandert ~27 px je Bild → **passt zu ~265 px/s bei
100 ms**, die Füße rutschen also bei den eingestellten 260 px/s kaum. Für den Einbau: `losrennen` auf 10 Bilder,
100 ms, `schritt_px` ≈ 260 (ein Zyklus = 1,0 s). Vorschau: `gemini_chat_10_stand.gif` (auf der Stelle, 2×),
`gemini_chat_lauf_100ms.gif` (über Boden, 265 px/s), `gemini_chat_lauf_260.gif`. Skript: `gifbau.py`.
