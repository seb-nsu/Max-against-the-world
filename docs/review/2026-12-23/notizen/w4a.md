# Notiz w4a: Welt 4, erste Hälfte (Testbild bis Friedhof, R1 bis R5, R9, Übergang Welt 3 → 4)

Prüfer w4a, Review 23.12.2026, Stand `main` f5429588. Fundnummern `R6-W4-101` aufwärts.
Diese Datei wird laufend fortgeschrieben; der Kopf „Ergebnis“ wird am Ende gefüllt.

## Wie geprüft wurde

- Fernsteuerung (`/home/user/werkzeug/fs`), Spiel ohne Testmodus, echte Maus- und Tastenereignisse, Tempo 4 zum Vorankommen, Tempo 1 für Zeit und Bewegung.
- Läufe: `/home/user/lauf/w4a-1` (Hauptlauf). Kontrollpunkte unter `staende/` (Liste am Ende).
- Hilfsskripte: `docs/review/2026-12-23/werkzeuge/w4a_fs.py` (wie `fs.py`, Skript über `CQ_SKRIPT` wählbar) und eine Kopie der Fernsteuerung mit der Taste F6 (`game/tests/_w4a_fernsteuerung.gd`, nicht eingecheckt). Grund: Schnellspeichern liegt auf F6 (`project.godot`, `cq_schnellspeichern`, Keycode 4194337), die Fernsteuerung kennt nur F5 und F9.
- Zwischenspiel 3: `start zs 3` stellt den Dachboden ohne Energiezelle her (Opa wiederholt dann nur `ZS3_DACH_OPA_0040`). Geprüft deshalb vom Kontrollpunkt des Reviews 21.11. `kontrollpunkte/welt-3/w3e_34_zs3_dachboden_frei.json` (echtes Inventar aus Welt 1 bis 3); der alte Stand lädt im heutigen Spiel ohne Fehler.

## Laufprotokoll (Rohnotizen, wird am Ende geordnet)

### Übergang Welt 3 → Welt 4 (Zwischenspiel 3)

- Stand `alt_w3e_34` geladen: Dachboden frei, 12 Gegenstände. Pfote: `ZS1_HINT_PIX_0010` (passt). Opa: zwei Optionen (`zs3_0450`, `zs3_0460`), Abschied vorhanden, Gespräch endet.
- Drehknopf → Reisetasche (DE gelesen, 1920×1080: sauber, nichts abgeschnitten; Sonnenbrille weiterhin dunkel auf dunkel, R5-W3-21). „Fertig gepackt“ mit **leeren** Wahlfächern geht ohne Rückfrage durch (Sonnenbrille bleibt dann zurück; betrifft R8, siehe „Für andere Prüfer“).
- Nach dem Packen Klick auf den Drehknopf: zuerst Pixels Zuruf `ZS1_DACH_PIX_0485` „Die Tasche packt sich nicht von allein …“, obwohl `ZS3_GEPACKT` gesetzt ist (Fund).
- Abreise und Ankunft im Testbild in Lesetempo (`textmodus lesen`): Klick auf den Drehknopf bei 576,7 s, frei im Testbild bei rund 775 s. Ankunftsszene Testbild 600,7 → 766 s = **rund 2 min 45 s ohne Eingabe**, 27 Sprechblasen.
- Auftrag: `W4_TEST_MAX_0092` „Wir suchen Kanal 999.“ / `W4_TEST_FLI_0094` „… Da sendet der Chef. Zappmann. Der hat was Goldenes, das ihm nicht gehört …“ / `0098` „Mit Tasten-Tasten! …“ → ND-D-01 und ND-D-02 erledigt (Name fällt in der Ankunft, vor jeder Frage).

### Testbild (R1)

- Max: Balken ansehen/benutzen (`TEST_MAX_0210`, `0270`), Testkreis ansehen (`0230`), Rauschen ansehen (`0250`), Flimmer ansehen (`0260`): eigene Zeilen.
- Ersatzzeilen: Testkreis benutzen (`SYS_ERS_MAX_0160`), Rauschen am Rand benutzen als Max (`SYS_ERS_MAX_0210`), **Ausgang „Glücksrad-Studio“ vor R1** (`SYS_ERS_MAX_0150` „Ich spür richtig, wie mein Akku sinkt.“; als Pixel `SYS_ERS_PIX_0250`), **Flimmer ansprechen** (dreimal: `SYS_ERS_MAX_0140`, `0240`, `0200`; als Pixel `SYS_ERS_PIX_0310`). Flimmer hat im Testbild kein Gespräch.
- Als Pixel: Ansehen von Flimmer und Testkreis spricht Max (`W4_TEST_MAX_0260`, `0230`), nicht Pixel. Pixel auf Max: Ersatzzeilen (`SYS_ERS_PIX_0330`, `0170`).
- Das Bild bleibt farbig, wenn Pixel aktiv ist; Pixel sagt dazu „Sieben Grautöne, sauber zu unterscheiden“ (`TEST_PIX_0220`). Grau ist nur das Minispiel.
- Pfote R1: Stufe 1 `HINT_PIX_0010`, Stufe 2 `0020` (Wechsle zu mir), Stufe 3 `0030` („Als ich: Balken von hell nach dunkel ziehen …“). Passt zu Zustand und Ort. Zwischen den Stufen Wartezeile `HINT_PIX_9995`.
- Minispiel Balken: 7 Balken, Tausch durch zwei Klicks geht. „Fertig“ mit falscher Folge: `TEST_PIX_0300`, das Minispiel **schließt und die Anordnung ist verworfen** (Graustufen vor/nach gemessen: 143,242,79,209,48,176,110 beide Male); ebenso „Zurück“. Hilfezeile unten läuft aus dem Fenster (Fund, Bild).
- Ziehen nicht prüfbar: `minispiel_balken.gd` Z. 151 fragt `get_global_mouse_position()` ab, das bildet die Fernsteuerung nicht nach.
- Gelöst mit vier Tauschen, Szene `TEST_PIX_0310` bis `0370`, Wechsel ins Glücksrad, Quiz beginnt sofort.

### Glücksrad (R2)

- Quiz: Die Auswahl zeigt nur „Antwort A / Antwort B / Antwort C“. Frage und Antworttexte stehen nur in Gerds Sprechblase davor (`GLUE_GER_0060`), die weggeklickt sein muss, bevor die Auswahl kommt (Fund, Bild `glue_quiz1`).
- Falsche Antworten: Frage 1 B (`0090`, `0100`), Frage 2 A und C (`0140`), Frage 3 A (`0170`): dieselbe Frage neu, kein Verlust. Rechtsklick bei offener Auswahl zählt als falsche Antwort (`0170`), kein Ausstieg.
- Pausemenü mitten im Quiz erreichbar, Speichern auf Platz 1 ging (Stand „mitten im Quiz, Frage 3“, wird unten geladen).
- Gewinn: Fernbedienung, Taste Umschalten, Programmzeitschrift, Lichtröhre. Kontrollpunkt `w4a_02_nach_R2`.
- „Taste Umschalten“ liegt als eigener Gegenstand in der Inventarleiste; Ansehen gibt eine Ersatzzeile (`SYS_ERS_MAX_0100` „Das lade ich lieber nicht herunter.“).
- Programmzeitschrift: Ansehen zeigt die Doppelseite **nur beim ersten Mal** (danach nur `FERN_PIX_0160`), sie ist nicht anklickbar. Benutzen (zweiter Klick in der Leiste) öffnet eine Textauswahl mit 7 Zeilen, davon 5 sichtbar; „(leeres Feld)“ und „Zurück“ erst nach Rollen.
- Pfote im Glücksrad direkt nach R2: Schritt R4d, Stufe 1 `HINT_PIX_0190` („Der Geier war live im Werbeblock. Frag den, der den Werbeblock macht …“), Stufe 2 `0200` („Schalte zu Gerd Glück und frag ihn, wer um Viertel nach acht in seinem Studio stand“). Max war noch nie in der Savanne, kennt keinen Geier, und Gerd hat die Frage `0330` zu dem Zeitpunkt nicht (Optionen: 0310, 0360, 0380, 0400, 0010). Fund.
- Gerd: alle Optionen gewählt, Abschied `0400` da; Bonusrunde ohne Voraussetzung: `BONU_GER_0260` nennt Küche, Savanne, Werbung, Gespräch endet. Trödel-Experte: kein Menü, drei Zeilen (`GLUE_EXP_0500` ff.), wiederholbar.
- Hotspots Glücksrad: Ansehen überall eigene Zeile außer Lichtröhre am Preisstapel (`SYS_ERS_MAX_0090`); die Röhre steht nach der Übergabe weiter im Bild. Benutzen von Leuchtschrift, Pult, Podest, Preisen, Publikum: Ersatzzeilen.
- Zurück ins Testbild: Balken stehen sortiert Weiß, Gelb, Türkis, Grün, Lila, Rot, Blau. Die Graustufen des Minispiels ergeben dagegen Weiß, Gelb, Türkis, Lila, Grün, Blau, Rot (Lila 143 heller als Grün 110, Blau 79 heller als Rot 48). Bild und Minispiel widersprechen sich bei zwei Paaren.

### Rauschen

- Nur als Pixel über „Rauschen am Rand“ im Testbild (als Max dort Ersatzzeile, auch nach R1). Figurenwechsel im Rauschen gesperrt (Klick aufs Max-Porträt ohne Rückmeldung).
- **Flimmer steht im Rauschen als flache Scheibe**: `AnimationPlayer.assigned_animation` = `ploppen_weg`, nicht spielend (letztes Bild der Abgangsgeste aus dem Testbild, `welt_4.gd` Z. 928 `geste_und_weg`). Auch nach dem Laden eines im Rauschen gesicherten Stands in derselben Sitzung. Bild `rauschen_flimmer_als_scheibe.png` (oben vor, unten nach dem Laden).
- Flimmer: Ansehen `RAU_PIX_0220`, Ansprechen vier Optionen, Abschied da (`RAU_PIX_0310`), Gespräch endet. Pixel bleibt beim Ansprechen 120 px entfernt stehen.
- Geisterbilder: Ansehen `RAU_PIX_0030`, Benutzen Ersatzzeile `SYS_ERS_PIX_0320`. Gespäht wird über den „Kriechweg“ links (Auswahl mit 5 Sendern, „Zurück“ erst nach Rollen; „Musikvideo-Friedhof“ steht schon in der Liste). Das leuchtende Tor rechts ist ohne Klickfläche.
- Zweiter Besuch: Gong-Szene (`RAU_NAR_0190` ff.). Verlassen über „Zurück“ oder Rechtsklick in der Auswahl: zurück in Max' Raum, beide Figuren stehen im Raum (Max 515, Pixel 560 im Testbild).
- Entscheidung vom 26.11. (`entscheidungen.md` Z. 265): Rauschen bleibt Raum. R5-W4-16 damit überholt.

### Umschalten, Pausentafel

- Umschalten: zweiter Klick auf Fernbedienung oder „Taste Umschalten“ in der Leiste, Textauswahl der Sender, „Zurück“ erst nach Rollen. Erstes Mal: Flimmers Regel (`RAU_FLI_0050`, drei Blasen, aus dem Off).
- Mitternachts-TV vor R5a: Pausentafel (Nahansicht, gut lesbar: „Mitternachts-TV, Sendebeginn 0:00 Uhr“), danach `FRIE_MAX_0010` „Eine Tafel: ‚Gleich geht's weiter.‘ …“ (dieser Satz steht nicht auf der Tafel) und `FRIE_PIX_0020`. Max bleibt im alten Raum. Kein Hänger.

### Fund außerhalb der Reihe: alter Spielstand überschreibt Laufflächen

Mein erster Lauf stammte vom Kontrollpunkt des Reviews 21.11. In der Sitcom-Küche blieb Max bei x 632 stehen, Banane, Sohn und Tür (x 958 bis 1218) waren unerreichbar. Ursache: Der Spielstand trägt je Raum `walkable_areas.Boden.interaction_polygon`; für `SitcomKueche` stand dort die Graubox-Fläche vom 21.11. (8..632 × 280..356), und sie ersetzt beim Laden die heutige (8..1272). Belege: `staende/alt_w3e_34.json` gegen `welt3_ende.json` (Schlüssel `popochiu/rooms/SitcomKueche/walkable_areas`), im Spiel `lies R.current.get_navigation_path(Vector2(100,310), Vector2(1200,310))` → `[(100,310),(632,310)]` gegen `[(100,310),(1200,310)]` auf dem sauberen Stand. Trifft jeden Spielstand, der vor einer Änderung an einer Lauffläche angelegt wurde (Sebastians eigene Teststände, später jeder Patch). Alles Weitere in dieser Notiz ist auf dem sauberen Stand `welt3_ende` (anfang/) gespielt.

### Sitcom-Küche (vor R3)

- Ankunft 11 Blasen. Offene Schritte laut Spiel: R3, R4a, R4d.
- Keksdose benutzen: `SIT_VAT_0160` „… Mit Mantel und Krawatte.“ (R5-W4-02 erledigt), setzt `W4_BESUCH_BEKANNT`.
- Vater (0390, 0410 bleibt, 0780 Abschied), Sohn (0430, 0450, 0800 Abschied), Mutter (0370, 0470 Abschied): alle Optionen gewählt, jedes Gespräch endet. Alibi-Fragen der Mutter (0320, 0350) sind vor dem Fall nicht da (R5-W4-04 erledigt, Teil Mutter).
- Pfote R3: Stufe 1 `0070`, Stufe 2 `0080`, Stufe 3 `0090` + `0090_2`.
- **Fondue-Käse**: Klickfläche 15 × 12 px bei Raum-x 668–683, y 198–210, liegt hinter Hand und Huhn-Dose des Vaters (steht bei x 700) und ist im Bild nicht zu sehen. Fondue-Topf benutzen: `SYS_ERS_MAX_0030` „Funktioniert nicht.“ Mit Umschalt-Taste erscheint das Etikett „Fondue-Käse“.
- Bananenschale liegt auf dem Esstisch (16 × 11 px), Max sagt „auf dem Boden“ (`SIT_MAX_0240`).
- Applaus-Leuchtkasten zeigt roten Punkt und Kamerasymbol, Max: „Da steht APPLAUS in Großbuchstaben“ (`SIT_MAX_0820`).
- Ansehen im Inventar: Bananenschale und Fondue-Käse (frisch) beide `SYS_ERS_MAX_0050` „Netter Versuch, Max. …“. Banane auf Sohn, Mutter, sich selbst; Käse auf Vater: Ersatzzeilen.

### Savanne: Ankunft, Kommissar; R3; Kommissar als Gast; R4a, R4d

- Ankunft Savanne ohne Eingabe im Lesetempo: 123,5 s. Kommissar: alle Optionen gewählt, Abschied da, Gespräch endet. `W4_KOMMISSAR_FOLGT` wird nach der ersten Option gesetzt.
- **R3 löst sich weiter von selbst**: Weg „Küche (Vater gefragt, `W4_BESUCH_BEKANNT`) → Savanne → Kommissar zur Hyäne befragt (`VERH_MAX_0510` „Dann frag ich mal in der Sitcom nach“) → Umschalten auf Sitcom-Küche“: Besuch-Szene läuft ohne weitere Handlung des Spielers ab (102,6 s im Lesetempo), `W4_R03_GELOEST`, Taste Pause. Der Spieler hat den Kommissar nie ausdrücklich mitgenommen.
- **Kommissar steht in der Küche bei (700,326)**, also auf seinem Savannen-Platz und nicht auf der Marke `kommissar: [330,306]` aus `tools/layout/welt-4.yaml`. Das ist genau vor dem Vater (700,300) und unterhalb des Laufbereichs (y 284–318). Nach F6/F9 und nach Kontrollpunkt-Laden unverändert. Klick auf den sichtbaren Kommissar trifft an 26 von 36 Probestellen den verdeckten Vater; beim Ansprechen stehen Max (700,318), Vater und Kommissar übereinander. Bild `kueche_kommissar_steht_vor_dem_vater.png`, `kueche_gast_dreifach.png`. Ursache nur gelesen: `welt_4.gd` `_besuch_r3` nimmt `k.position`.
- Kommissar in der Küche ansehen: `SYS_ERS_MAX_0210` (Ersatzzeile). Vater bietet nach R3 weiter „Erwarten Sie Besuch?“ (0410).
- F6 bestätigt („GESPEICHERT Platz 13“), F9 lädt in derselben Sitzung: Inventar, Tasten, Gast-Zustand, Scherben wie vorher.
- Mutter-Alibi (0320/0350) jetzt sichtbar → `W4_MUTTER_FONDUE`; Zeitschrift „20:15“ → `W4_R04_A_GELOEST`.
- Gast in andere Sender: Umschalten ins Glücksrad → `W4_SIT_MAX_0660` („… Beim nächsten Umschalten wandert er von selbst zurück …“), `W4_KOMMISSAR_IN_SITCOM = false`; im Glücksrad kein Kommissar; zurück in der Savanne steht er wieder bei (700,326). Kein Hänger.
- R4d: Gerd, Option 0330 jetzt sichtbar → `GLUE_GER_0340` → `W4_R04_D_GELOEST`. Kontrollpunkt `w4a_08_sav_nach_R3_R4a_R4d`.
- Tasten liegen als Gegenstände in der Inventarleiste; eine eigene Tastenleiste gibt es nicht, im Gespräch ist die ganze Leiste weg (Rätseldoku: „Tasten-Leiste ausgegraut“).

### Savanne (R4b, R4c, Überführung)

- Bild selbst angesehen (`sav_links`, `sav_mitte`, `sav_rechts` im Lauf). Kommissar nach dem Gast-Besuch wieder bei (700,326). Ankunft nach Umschalten: Max (319), Pixel (365) und Kommissar (389) stehen eng beieinander, Pixel sitzt vor den Beinen des Kommissars.
- **Max halb aus dem Bild**: Bodenklick bei Bild-x 3 bis 5 führt Max auf Raum-x 3/4, die Figur steht zur Hälfte links außerhalb (`savanne_max_halb_aus_dem_bild.png`). Rechts endet der Laufbereich früher (Max bis x 1200).
- **Klickflächen Löwe und Nashorn** sind schmale Säulen: Löwe x 502–537, y 165–304 bei einem liegenden Tier von x 447–560 (Körper links, Schnauze rechts ohne Fläche, dafür 50 px Fels darüber); Nashorn x 280–319, y 170–330 bei einem Tier von Bild-x 220–375 (`maus 250 285` Kopf und `maus 350 280` Hinterteil: „nichts“; `maus 300 200` über dem Schlagzeug: „Nashorn“). Bild `savanne_klickflaechen_loewe_nashorn.png`.
- Hyäne: Ansehen `SAV_MAX_0350` + `SAV_ERZ_0460` („Fräulein Pokerface“), setzt `W4_POKERFACE`. Ansprechen ohne Menü: 0310, danach immer 0330. Zu früh konfrontiert (Zeitschrift oder Notizbuch über „Zeigen“): `VERH_HYA_0440` „… Solange der Kommissar noch nach Alibis sucht …“, kein Schaden. Käse, Banane, Drehbuch auf Hyäne: Ersatzzeilen.
- Gepard als Max: `VERH_GEP_0120`, Sprint (rund 4,6 s), `VERH_MAX_0130` („liegt er da drüben“: er liegt wieder an seinem Platz direkt neben Max), `W4_GEPARD_LIEGT`, einmalig `VERH_ERZ_0090`. Max kann vorher ohne Reaktion am Geparden vorbeilaufen; der Sprint kommt nur beim Anklicken.
- Als Pixel: Gepard `VERH_PIX_0150` ff. → `W4_GEPARD_VERHOERT`; Flamingos `VERH_FLA_0180` → `W4_R04_B_GELOEST`. Vorher Flamingos als Pixel: `PIXM_PIX_0110` (eigene Zeile), als Max benutzen: `SYS_ERS_MAX_0120` (Ersatzzeile). Verhör lässt sich wiederholen.
- Ansehen mit Rechtsklick als Pixel: es spricht Max (`SAV_MAX_0360`, `0350`, `0310`), wie im Testbild.
- Wasserloch benutzen (`SAV_MAX_0190`, `ERZ_0200`) und Sonnenplatz benutzen (`0220`, `ERZ_0230`) geben die Alibi-Spuren (Flamingos, Drehbuch Seite 14). Sonnenplatz ansehen: `SYS_ERS_MAX_0140` (Ersatzzeile).
- **Drehbuch**: Die Klickfläche (15 × 14 px, Raum 1170–1185/322–336) ist ein weißes Blatt am Boden vor den Füßen des Erzählers. Max sagt „Ein dickes Drehbuch mit Kaffeefleck. Er hält es fest“ (`SAV_MAX_0320`); das dicke Buch mit Fleck steckt sichtbar unter dem Arm des Erzählers, gehört aber zur Figur (Klick dort: Erzähler, als Pixel `SYS_ERS_PIX_0180`, als Max `SYS_ERS_MAX_0230`). Nachdem Pixel das Drehbuch genommen hat, ist das Blatt weg, das Buch steckt weiter unter dem Arm. Bilder `savanne_drehbuch_vorher_…`, `…_nachher_…`. Bekannt als Animationsfund 1229 (Buch bleibt im Arm); die Klickfläche ist neu.
- R4c: Max am Drehbuch `SAV_ERZ_0330`; Pixel `VERH_PIX_0200` ff. → `W4_R04_C_GELOEST`.
- Nashorn (Max): Ansehen 0380, Benutzen 0390/0400/0410. Kiste 0280/0290, 0300. Himmel 0430. Regenwolke 0260. Geier 0370, 0290/0300. Lichtröhre in der Savanne: Benutzen `SAV_MAX_0440`, Ansehen `SYS_ERS_MAX_0070`; der Hotspot liegt über leerem Gras (Schein-Hotspot, R5-W4-12).
- Erzähler ist weder für Max noch für Pixel ansprechbar (Ersatzzeilen).
- Pfote: R4b Stufe 1 `0130`, 2 `0140`, 3 `0150`; R4c Stufe 1 `0160`; R4 Stufe 1 `0700`, 2 `0710`. Wartezeit 30 s / 60 s Spielzeit, dazwischen Wartezeile `9995`.
- **Überführung**: Zeitschrift auf Hyäne → `VERH_MAX_0340` … `VERH_ERZ_0405` („Fräulein Pokerface lacht. Zum ersten Mal seit drei Staffeln.“) … `VERH_ERZ_0430`, Taste Rückspulen, `W4_R04_GELOEST`. Hyäne danach weg. Kontrollpunkt `w4a_12_sav_R4_geloest`.
- Kommissar-Gespräch nach R3 setzt beim Verlassen wieder `W4_KOMMISSAR_FOLGT`; beim Umschalten in die Küche kommt er nicht noch einmal mit (geprüft, Schalter wird zurückgesetzt).
- Notizbuch nach R4: Seite „Ziele“ nur „Opas Auftrag …“ und „Gerade ist nichts offen.“; Seite 2 „Noch keine Regeln notiert.“; Seite 3 Einkaufsliste. Kein Eintrag zu Aussagen, 20:15 oder Pokerface. Pfote: `HINT_PIX_9990` „Nichts mehr offen. … Fernbedienungen sind zum Zappen da.“ Grund (gelesen): `zustand.gd` Z. 174 sperrt Schritte, deren Raum noch nie betreten wurde; R5a, R10a/b, R11a liegen alle in unbetretenen Sendern.
- **Notizbuch sperrt das Spiel nicht**: Bei offenem Notizbuch gehen Klicks auf die Seite durch in den Raum (Hyäne antwortet, `W4_REDEN_HYAENE` zählt hoch), die Inventarleiste lässt sich öffnen, Gegenstände lassen sich nehmen und benutzen, die Sender-Auswahl öffnet sich hinter dem Buch. Bild `notizbuch_offen_spiel_laeuft_dahinter_weiter.png`.
- Rechtsklick auf eine Figur mit Gegenstand in der Hand: nichts passiert, der Gegenstand bleibt in der Hand; der nächste Bodenklick legt nur ab.

### Pausentafel (zweiter Versuch, mit Käse und Banane)

- Umschalten auf Mitternachts-TV nach R4: Tafel, `FRIE_MAX_0010`, `FRIE_PIX_0020`, dann `W4_KAESE = leuchtend`, `W4_BANANE = faulig`, `FRIE_PIX_0400`, `FRIE_MAX_0390`, `FRIE_MAX_0030` („In der Programmzeitschrift steht: Mitternacht. …“, guter Wegweiser). Die Genre-Wirkung tritt also schon an der Tafel ein, obwohl Max den Friedhof nicht betritt (`W4_MAX_RAUM` bleibt savanne).

### Friedhof (R5a, R5b)

- Zeitschrift „Mitternachts-TV“ → `FERN_MAX_0180`, `W4_R05_A_GELOEST`, Ankunft (5 Blasen).
- **Ein Zombie statt sechs**: Erzähler „Sechs Zombies tanzen im Gleichschritt und versperren den Weg zum Gittertor“ (`FRIE_NAR_0040_2`), Max „Sechs Zombies im selben Takt“ (`0100`), „Einer verbeugt sich dabei“ (`0090`). Im Raum steht ein einzelner Zombie rechts neben der Tanzfläche (480,300), das Tor dahinter ist frei zu sehen. Nur im Minispiel stehen sechs auf der Fläche.
- **Rückspulen ohne sichtbare Wirkung**: `FRIE_MAX_0200` „Die Zombies laufen rückwärts in ihre Gräber …“, `0210` „Alle liegen“; der Zombie steht unverändert da (`frie_tanz1` im Lauf).
- **Nach dem Sieg** sagt Pixel „Sie liegen übereinander wie ein Haufen Wäsche, und der Weg ist frei“ (`FRIE_PIX_0270`); das Tor steht offen, der Zombie steht weiter in Tanzpose an seinem Platz. Bild `friedhof_ein_zombie_vor_und_nach_R5.png`.
- Zombie ansehen: `SYS_ERS_MAX_0120` (Ersatzzeile). Zombies (Hotspot) ansehen `0100`. Tor vorher: `0070`, benutzen `ZOM_0080`/`MAX_0090`. Gräber `0120`, Discokugel `PIX_0140`, Fliesen `0110`, Mond `0160`, Scheinwerfer `0180`, Nebel `0170`; Benutzen jeweils Ersatzzeilen.
- Schein-Hotspots „Bananenschale auf Mitternachts-TV“ und „Fondue-Käse auf Mitternachts-TV“ (je 20 × 16 px auf leeren Fliesen, `friedhof_schein_hotspot_bananenschale.png`): Ansehen gibt die Genre-Zeile, Benutzen Ersatzzeile.
- Pfote R5b: Stufe 1 `0230`, 2 `0240`, 3 `0250` (nennt Zeigermitte und Flimmers Angebot).
- Tanz: Start über Fliesen, Zombies oder Zombie. Runde ohne Eingabe verloren: `FRIE_MAX_0280` „Ich war im Takt. Ausgerechnet.“ (obwohl kein Schritt gemacht wurde). Zweite verlorene Runde: `0290`, Flimmer `0300`, Auswahl Ja/Nein. „Nein“ → `0320`, weiter spielbar. Knopf „Ohne Rhythmus spielen“ steht im Minispiel.
- **Fehlzähler nach Laden**: nach zwei Fehlversuchen F6, F9, eine Runde verloren → wieder `0280` (erster Fehlversuch). Wie am 21.11. beschrieben, unkritisch.
- Gewonnen habe ich nur in Zeitlupe (Tempo 0,25, Hilfsskript `werkzeuge/w4a_tanz.py` liest die Phase und klickt in der Mitte): 8 Treffer in Folge, `FRIE_MAX_0260` … `W4_R05_GELOEST`. In Echtzeit kann die Fernsteuerung nicht im Takt klicken; die Schwierigkeit in Spieltempo ist damit nicht beurteilt.
- Größen: Max 151 px (y 330), Zombie 145 px (y 300), Grabsteine rund 60 px. Passt.
- Kontrollpunkte `w4a_13_friedhof_anfang`, `w4a_14_friedhof_zurueckgespult`, `w4a_15_friedhof_R5_geloest`.

### R11a und Bonusrunde (R9)

- Zeitschrift „Dr. Werbepause …“ → `FERN_MAX_0190`, `W4_R11_A_GELOEST`, Ankunft Werbespot-Set (11 Blasen, Countdown, `WERB_PIX_0510` „… Lass ihn umschalten“). Umschalten ins Glücksrad geht sofort.
- Pfote R9 Stufe 1: `HINT_PIX_0330` „Gerd fragt nach Dingen aus anderen Sendern. Du warst überall schon. …“ (neu gefasst).
- Bonusrunde über Gerd, Option 0010. Auswahl wieder nur „Antwort A/B/C“ plus „Moment. Ich muss kurz was nachsehen.“; Frage und Antworttexte sind weg, sobald die Auswahl steht.
- „Moment …“ → `BONU_MAX_0150`, Gerds Eigenwerbung (`0160`), **Nahansicht der Programmzeitschrift geht auf** (schließt mit X oder Esc, nicht mit Klick ins Bild), dann `BONU_GER_0190`, einmalig `BONU_PIX_0200`, Frage neu. Prüffund 240 damit umgesetzt.
- **Frage 1, falsche Antworten vertauscht**: Klick auf „Antwort A“ (Lasagne) → `BONU_GER_0070` „Die Folge fiel nie aus! …“; Klick auf „Antwort C“ (Folge fiel aus) → `BONU_GER_0060` „Lasagne? Das hätte die Hyäne auch gesagt!“. Zweimal nachgestellt. Ursache (gelesen): `welt_4.gd` Z. 83 und Z. 1489 (`falsch[0] if wahl == (f[1] + 1) % 3`); bei richtiger Antwort B ist `(1+1)%3` = C. Frage 3 stimmt (A → `0130`, B → `0140`).
- Frage 2 falsch: `BONU_GER_0100` „… Schalten Sie rüber, hören Sie zu, kommen Sie wieder!“; die Hyäne ist nach R4 weg, zuhören geht nicht mehr. Die Antwort fiel aber in der Überführung (`VERH_ERZ_0405`).
- Während der Auswahl und während der Textzeilen der Runde: F6 und Esc ohne Wirkung, Klick auf den Einstellungsknopf blättert nur den Text weiter. Die Runde lässt sich also nicht mittendrin speichern (kein kaputter Zwischenstand).
- Drei richtig → `BONU_GER_0210` ff., Splitscreen-Adapter, `W4_R09_GELOEST`, Gespräch endet. Danach wieder „Offene Rätselschritte: -“ und Pfote `9990`, weil der Spukhaus-Keller noch nie betreten wurde. Kontrollpunkt `w4a_17_glueck_R9_geloest`.

**Durchspielbarkeit meines Teils: R1, R2, R3, R4a–d, R4, R5a, R5b, R11a, R9 mit echten Klicks gelöst, ohne im Klickweg nachzuschlagen** (einmal nachgeschlagen wegen des Laufweg-Problems am alten Spielstand, siehe oben; der Tanz nur in Zeitlupe).
