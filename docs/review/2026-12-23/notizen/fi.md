# Notiz Prüfer `fi`: Finale und Abspann im laufenden Spiel

Stand `main` f5429588, Godot 4.7.2 unter Xvfb, Fernsteuerung mit echten Klicks (`/home/user/werkzeug/fs`), ohne Testmodus.
Läufe unter `/home/user/lauf/fi-<n>`, Belege unter `docs/review/2026-12-23/belege/fi/`.

**Zwischenstand, wird laufend fortgeschrieben.**

## Läufe und Stände

| Lauf | Zweck | Stände |
| --- | --- | --- |
| fi-1 | gerader Weg ohne Modell 08/15, Kekse im Inventar (Startstand `welt4_ende`) | `fi_00_start` (Zappmanns Studio), `fi_01_uebergabe` (Opa hält die Hand auf) |

Hinweis zum Startstand: `welt4_ende` steht in **Zappmanns Studio** (Raum `zappmanns_studio`), nicht im Empfang.

## 1. Durchspielbarkeit (gerader Weg)

**Variante (a), ohne Modell 08/15, Kekse im Inventar: ja, bis ans Ende des Abspanns durchgespielt (Lauf fi-1, Tempo 4, ohne Nachschlagen in `finale.txt`).** Die Rückkehr ins Hauptmenü scheitert: Das Programm beendet sich und startet nicht neu (siehe R6-FI-01).

Weg: Fernbedienung in der Leiste zweimal anklicken → Heimkehr → Fernbedienung auf Opa → Luke ansehen, benutzen → Kanäle 3, 7, 42, 999 → Zeldina „Die Luke. Kriegst du die auf?“ (A) → Kochlöffel auf Ofentür (B) → Ohrensessel ansehen, benutzen, Porträt Pixel, Ohrensessel, Klick auf Max, Porträt Max, Zelle auf Fernbedienung (C) → Fernbedienung auf Empfänger, „Rote Taste“ (D) → vier Fragen → Wohnzimmer, alles ansehen, Oma ansprechen → Supermarkt, Tür benutzen → Abspann.

Kontrollpunkte (unter `/home/user/lauf/fi-1/staende/`): `fi_00_start`, `fi_01_uebergabe`, `fi_02_stufe1`, `fi_03_kanalwahl`, `fi_04_raetsel`, `fi_05_nach_A`, `fi_06_nach_B`, `fi_07_pixel_vor_sessel`, `fi_08_pixel_hat_zelle`, `fi_09_zelle_und_fb`, `fi_10_vor_D`, `fi_11_aufl_halb`, `fi_12_wohnzimmer`, `fi_13_dach_nach_aufl`, `fi_14_supermarkt`.

**Nach dem Abspann:**
- Der Abspann endet mit `Spiel.zum_hauptmenue()` (`spiel.gd` Z. 216–229): Programm beenden und mit `neustart_argumente()` neu starten. Diese hängen `--display-driver` mit `DisplayServer.get_name()` an. Unter Linux liefert das „X11“, gültig ist nur „x11“: `Unknown display driver 'X11', aborting.` Das Spiel ist danach zu. Beleg `belege/fi/abspann_ende_neustart_scheitert.txt`. Dasselbe über Pause → „Hauptmenü“ (zweimal wählen): Programm zu. Im Godot-Quelltext (4.5-stable, `display_server_windows.cpp` Z. 168 und 7353, `main.cpp` Z. 1198) heißt es unter Windows „Windows“ gegen „windows“ und der Vergleich ist genau: dort ist derselbe Abbruch zu erwarten (**nicht ausgeführt, nur gelesen**). Der Test `game/tests/menues.gd` Z. 164–174 prüft nur Grafik- und Audiotreiber, die CI läuft `--headless` (dort stimmt der Name).
- Neu gestartet (`fs start` ohne `frisch`): Hauptmenü bietet „1 Fortsetzen“, „2 Neues Spiel“, „3 Laden“, „4 Optionen“, „5 Errungenschaften“, „6 Beenden“. „Fortsetzen“ lädt den Autospeicher vom Ende des Abspanns (`FI_ENDE_GESEHEN` gesetzt): Max und Pixel stehen wieder vor dem Supermarkt, als wäre nichts gewesen; Tür benutzen spielt den Abspann erneut. Errungenschaft `WELT_GERETTET` wird geschrieben.
- Wird die Tür während der Schluss-Szene ein zweites Mal angeklickt (Weiterklicken von Text mit dem Zeiger auf der Tür), läuft die Szene doppelt: Texte liegen übereinander, Foto 2 fällt aus, und der Autospeicher am Ende wird nicht geschrieben („Fortsetzen“ lud dann den Stand von vor der Tür). Siehe Fund.

## Rohbeobachtungen (noch nicht als Fund ausformuliert)

- Auslöser des Finales: Goldene Fernbedienung in der Leiste zweimal anklicken (oder auf Max). Auf die Monitorwand: Ersatzzeile `SYS_ERS_MAX_0180`. Max sagt `W4_STUD_MAX_0460` „… Ich drück sie auch nicht. Noch nicht.“ und unmittelbar danach beginnt die Heimreise.
- Zwischen `W4_STUD_MAX_0460` und Raumwechsel meldet das Spiel `frei`; Kuh des Werbeblocks ist zu sehen (Foto 002), obwohl das Skript „kein Werbeblock“ sagt. In Tempo 1 nachmessen.
- Opa geht während der Übergabe und in Stufe 1 gemächlich umher (`room_dachboden.gd` `_opa_umhergehen`, Plätze (460,322), (520,332), (325,332)); er „hält die Hand auf“ und steht dann vor Ohrensessel/auf der Luke. Übergabe-Szene spielte mit Opa an der Luke, Erzähler: „schiebt die Zelle von der Werkbank hinein“.
- Luke mit Riegel und Lampe ist schon vor „Ein eiserner Riegel fährt über die Bodenluke“ im Bild (Foto 004 gegen 006 gleich).
- Autospeichern: bei `FI_UEBERGABE_OFFEN` und nach der Heimkehr; jedes Mal neuer Platz (14, 15, 16)?
- Max trägt das ganze Inventar aus Welt 4 ins Finale (22 Gegenstände, Tasten, Bettlaken, Archivband …).
- Nach Schritt A steht Zeldina bei (452,318), Opas Wanderplatz ist (460,322): beide ineinander (Beleg `dach_nach_A_zeldina_in_opa.png`); Opa ist dann nicht anklickbar (0 von 36).
- Figurenwechsel zu Pixel: Max springt von (480,265) am Sessel nach (245,252) hinter den Zapp-O-Mat (Belege `dach_vor_wechsel_max_am_sessel.png`, `dach_wechsel_max_springt_hinter_fernseher.png`).
- Pixel holt die Zelle, ohne die Werkbank zu verlassen (Pixel bleibt bei (175,195), Sessel bei x 486).
- Pfote als Pixel mit Zelle im Maul: F1c Stufe 1 „Wo ist es jetzt?“ (passt nicht).
- Kochlöffel bleibt nach Schritt B im Inventar (auch im Wohnzimmer noch), obwohl er „klemmt und klebt“ und in der Auflösung „am Boden kleben bleibt“.
- Gegenstand heißt bis zum Schluss „Goldene Fernbedienung“ (nie „Zündkapsel“), bleibt nach der roten Taste im Inventar; im Wohnzimmer sagt Max am „Leeren Platz auf dem Couchtisch“: „jetzt liegt sie wieder da“ (`FI_WOHN_MAX_0130`).
- Tastenwahl ist ein Textmenü (Lauter, Programm, Stumm, Rote Taste), keine Nahansicht; Erzählzeile `FI_RAET_NAR_0260` endet mit „Der Spieler wählt.“ „Nicht die rote Taste!“ kommt erst nach dem Klick, nicht beim Überfahren.
- Prolog-Zuruf `P0_DACH_PIX_1230` („… vorbildlich liegen geblieben,“) erscheint im Finale während der Tastenwahl (Foto 020). `finale.gd` Z. 241–244 sperrt P0-Zurufe nur in den Zwischenspielen.
- Pfote im Wohnzimmer: `FI_HINT_PIX_0190` „Die Luke geht gleich auf.“
- Wohnzimmer: Ansehen von Opa, Oma, Pixel gibt Ersatzzeilen (`SYS_ERS_MAX_0070`, `_0090`, `_0170`); Schrank, Stehlampe, Zeitung mit Prolog-Zeilen; Hotspot „Zeitung“ liegt unter dem Kuchen.
- **Ausgang Treppenhaus im Wohnzimmer ist offen.** Max kann während des Geburtstags ins Treppenhaus und auf den Dachboden: dort stehen Opa, Zeldina, Pixel noch einmal, Kuchen im Ofen, Luke zu (Beleg `dach_waehrend_geburtstag_alle_doppelt.png`). Zündkapsel auf Empfänger, rote Taste: die ganze Auflösung läuft ein zweites Mal samt Omas Auftritt, danach wieder Wohnzimmer. Keine Sackgasse.
- Zeldinas Menü nach A: lange Option `FI_RAET_MAX_0095` schiebt „Zurück“ aus dem sichtbaren Bereich („erst nach Rollen sichtbar“).
- Autospeichern: Übergabe, Ende Heimkehr, Ende Hilferuf, Ende Auflösung (vor dem Wechsel ins Wohnzimmer), bei jedem Raumwechsel.

### Nachtrag Lauf fi-2 (hergestellter Stand `h_robo`: `W3_FREUND_0815` gesetzt, nicht erspielt)

- Variante (b) durchgespielt bis Abspann-Ende: Kanal 42 (`FI_RUF_HAU_0170/0180/0190`), Roboter erscheint bei (293,307) auf Max (283,300) (Beleg `h_robo_dach_roboter_auf_max.png`), Kochlöffel auf Ofentür vor B = `FI_HINT_PIX_0080`, B über `FI_RAET_MAX_0110`/`HAU_0120`/`PIX_0130`, Kochlöffel danach `FI_RAET_MAX_0160`, Wohnzimmer `FI_WOHN_MAX_0150/0155`, `FI_WOHN_HAU_0390`, Abspann-Foto 4 = `4b_0815` (Erzählzeile `FI_ABSP_NAR_0140`).
- **Rechtsklick im Tastenmenü drückt die rote Taste** (`rklick 500 150` → `FI_RAET_OPA_0270`, `FI_RAET_MAX_0280`, F1d gelöst). `finale.gd` Z. 910–943: Rückgabe -1 fällt in den Zweig der roten Taste. In der Kanalwahl wählt Rechtsklick den ersten Kanal (Z. 572 ff. `if wahl < 0: wahl = 0`), in der Auflösung die erste Frage.
- **Speichern mitten in der Auflösung** (Pausemenü, Platz 1, während die drei Fragen offen sind), beenden, neu starten, „Laden“: Die Auflösung läuft nicht wieder an. Max steht frei auf dem Dachboden, Pfote zeigt F1a, Luke ist normaler Ausgang, Wohnzimmer-Szene beginnt ohne Opas Geständnis und Omas Auftritt (Beleg `h_robo_laden_mitten_in_aufloesung_max_frei.png`). Notizbuch im Wohnzimmer zeigt dann weiter das Ziel „Den Riegel der Luke aufbekommen“. Spiel bleibt beendbar.
- Wohnzimmer mit Roboter: Opa (187), Zeldina (240), Roboter (293), Oma (346) stehen in einer Reihe im 53-px-Raster vor Sofa und Couchtisch, Roboter verdeckt Kuchen und Fotowand (Beleg `h_robo_wohn_vier_figuren_in_reihe.png`).
- Wohnzimmer: Zeldina ansprechen öffnet ihr Welt-1-Gespräch („Was willst du mit dem Turm?“ `W1_LUFT_MAX_0730` ff., „Gehen wir.“). Roboter ansprechen: `SYS_ERS_MAX_0140`. Oma ansehen: `SYS_ERS_MAX_0240` („Mein Handy hätte das gewusst“).
- Wohnzimmer zuerst Opa: `FI_WOHN_MAX_0200`/`OPA_0210`, dann läuft ohne weiteren Klick Omas erste Reihe (`0180`–`0430`), Mutter (`0220` mit „einen Roboter beim Spülen“), Schluss. Erzähler: „Pixel peilt vom Schrank aus das Sofa an“, „fällt vom Schrank“, „Max steht auf“: Pixel steht die ganze Zeit neben Max am Boden, Max steht.
- **Abspann, Waldemars Lied:** Die Fotos 1–5 laufen von selbst (Erzählzeilen schalten ohne Klick weiter, zusammen rund 55 s). Danach steht Foto 5, und die Liedzeilen `FI_ABSP_WAL_0160` bis `0190_2` (acht Blasen) sind nicht zu sehen; jede wartet auf einen Klick. 45 s ohne Klick: weiter `FI_ABSP_WAL_0160` (Beleg `abspann_foto5_liedzeile_unsichtbar.png`). Mit Klicks im Lesetempo: 32 s Standbild.
- Abspann gesamt in Tempo 1 mit Lesetempo: rund 114 s vom Klick auf die Tür bis zum Programmende.
