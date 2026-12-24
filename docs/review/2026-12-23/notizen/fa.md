# Prüfer fa: fehlende Animationen und Größenverhältnisse (alle Welten)

Stand: `main` f5429588 (Zweig `claude/project-thread-s9mh21`), 23.12.2026. Nur gelesen und gemessen, kein Godot, keine Fernsteuerung. Nichts am Spiel geändert.

## Kopf

**Zählung**

| Teil | Funde | wichtig | kosmetisch |
| --- | --- | --- | --- |
| A, fehlende Animationen (R6-FA-01 bis 22) | 22 | 4 (01, 04, 05, 06) | 18 |
| B, Größen (R6-GR-01 bis 05) | 5 | 0 | 5 |

Dazu in Teil A 7 Tabellenzeilen, die auf Funde aus `w4b.md` und `fi.md` verweisen (R6-W4-215, R6-FI-07, R6-FI-21), 1 Stelle „kommt mit PR 170“, 3 Punkte „weiterhin offen“ vom 21.11. (zwei davon in R6-FA-05 und 06 enthalten, dazu die Fährfahrt). Liste „vorhanden, aber nie abgespielt“: 18 Animationen (ohne 85-mal `ruhe_gemalt`). Teil B: 55 Raumaufnahmen angesehen, 55 Räume gerechnet (47 mit festen Figuren im Layout), 4 bekannte Größenfunde nur verwiesen.

**Wie geprüft wurde**

- Teil A: Alle 234 Erzählerzeilen (`_NAR_`, 149 Grundzeilen, der Rest sind Folgeblasen) aus `game/lokalisierung/texte.csv` mit dem Code um ihre Aufrufstelle aufgelistet (`werkzeuge/fa_nar.py`), dazu die Gesten-Tabellen (`gesten_einsatz.gd`, `gesten_welt_1.gd` bis `4`, `gesten_finale.gd`), die Effekt-Tabellen (`effekte.gd`: `WACKELN`, `BILDER`) und die Klang-Tabelle. Jede Zeile mit sichtbarer Handlung von Hand bewertet: Gibt es in derselben Szene eine Geste, einen Gang, einen Bildwechsel, eine Einblendung?
- Übergaben: alle 128 Aufrufe von `Spiel.geben` und `Spiel.abgeben` (samt Kurzformen) auf eine Bewegung in der Nähe geprüft (`werkzeuge/fa_uebergaben.py`), die auffälligen Stellen mit Wortlaut nachgelesen (`werkzeuge/fa_stelle.py`).
- Bestand: je Figurenblatt jede Animation als Zeichenkette in `game/skripte`, `game/game`, `game/oberflaeche`, `game/daten` gesucht (`werkzeuge/fa_unbenutzt.py`, zweiter Durchgang `--figur` für Namen, die mehrere Blätter teilen).
- Für jede Fundstelle zusätzlich die zustandsabhängigen Bilder des Raums im Layout nachgesehen (`tools/layout/<welt>.yaml`: `hintergrund_nach`, Effekte mit `wenn` und `sonst`, Props mit `nach` und `vor`). Zwei Kandidaten fielen dadurch weg (Schnee im Kern, Kochlöffel im Finale), zwei wurden herabgestuft (Sparschwein, Maschine geht aus).
- Abgleich mit dem Review vom 21.11. (`bericht/06-animationen.md`, Liste der 19 fehlenden Animationen), mit `offene-punkte.md`, `ALLE_FUNDE.csv` und den Notizen `w4a.md`, `w4b.md`, `fi.md` dieser Runde.

**Alles in Teil A ist „nur gelesen“.** Ob eine Bewegung gut aussieht oder im Bild liegt, ist damit nicht gesagt; gemeldet wird nur, wo laut Code gar nichts gespielt wird.

**Nicht geprüft** steht am Ende der Notiz.

---

# Teil A: Wo fehlt eine Animation?

Lesehilfe: „Was man sieht“ nennt, was der Code an dieser Stelle spielt. Dringlichkeit: **wichtig** = Pointe oder Rätselschritt bleibt unsichtbar, **kosmetisch** = wäre schöner. Bilderzahlen sind Schätzungen.

## Stand der 19 Stellen vom 21.11.

Von der Liste „Fehlende Animationen mit der größten Wirkung“ (`06-animationen.md`, Zeile 506 ff.) sind laut Code inzwischen 15 von 19 angelegt: Abreise durch den Zapp-O-Mat (`gezogen`, `spiel.gd:1803`), Landung Welt 3 (`pfuetze`, `pfuetze_sprung`), Stadionlauf (`_bahn_los`), Ziegen über die Brücke, Kaugummiblase (`_kaugummi_sonne`), M.U.T.T.I. mit Dampf (`w3_dampfseufzer`), Bohnenranke (`_ranke_waechst`), Déjà-vu (`DEJAVU_WEG`, `welt_3.gd:1450`), Morphäus fängt Pixel (`kater_halten`), Humberts Rückkehr (`_humbert_kommt_hoch`), Waldemars Lied (`_zur_buehne`, `_rosen_gehen_auf`), Besen (R5-AN-77 im Code vermerkt), Speer und Diskus als Prop (`_wurf_fliegt`), Katapult-Flug (`_katapult_flug`), Welt-Ende und Parade (`_parade_los`, `_lichtkegel`, `werbeblock_zeigen`), Mitbringsel im Zwischenspiel (`zs_uebergabe`, `_verwandlung_zeigen`, `_zelle_in_die_kiste`, `_pixel_holt_die_zelle`).

Weiterhin offen aus dieser Liste: **Verneigen des Gefolges** (Teil von Rang 11, hier R6-FA-05), **Sandalen als Prop** beim Stadionlauf (Teil von Rang 3, hier R6-FA-06) und die **Fahrt der Fähre** (Rang 12; Sobeks `faehre_ziehen` liegt weiter ungenutzt im Blatt). Nicht nachgesehen: Opas Nachricht in Welt 3 (Rang 10).

## Prolog

Eine Erzählerzeile (`P0_DACH_NAR_0290`, Pixel wacht auf): bedient durch `_pixel_wacht_auf` (`room_dachboden.gd:439`). Kein neuer Fund aus den Erzählerzeilen. Die Übergabe von Reisetasche und Zettel (21.11., Rang 11) habe ich nicht neu bewertet; in den Gesten-Tabellen steht für den Prolog keine Geste „reichen“ oder „geben“ bei Opa.

## Welt 1

| Raum | Stelle | Laut Text | Was man sieht (laut Code) | Dringlichkeit | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| Abstellkammern | `W1_SMAU_SMA_0620`, `room_abstellkammern.gd:112-126` | Smaugi: „Nimm das Ei. Es war nie meins.“ Das Ziel der ganzen Welt wechselt den Besitzer | Smaugi spielt `schniefen` als Redebewegung, dann `Spiel.geben("Drachenei")` ohne Geste. Für Schwerter, Fackeln und Kronleuchter gibt es `kram_hergeben`, für das Ei nichts. Max' `mit_drachenei` läuft erst im Zwischenspiel. Danach wechselt der Hintergrund auf „aufgeräumt“ (`tools/layout/welt-1.yaml:581`) | wichtig | Smaugi schiebt das Ei mit der Schnauze vor (6 Bilder, oder `kram_hergeben` wiederverwenden), Max `aufheben`, dann 1,5 s `mit_drachenei` halten. **R6-FA-01** |
| Dorfplatz | Brunnen, `hotspot_brunnen.gd:84-89` | Goldmünze in den Brunnen, der Brunnen gibt die Zauberbohne | `Spiel.hingehen`, dann `abgeben` und `geben` ohne Geste und ohne Prop | kosmetisch | Max `benutzen` (vorhanden), Münze als Prop im Bogen ins Becken (1 Bild, Tween), `effekt`-Platscher. **R6-FA-02** |
| Luftschloss | `W1_LUFT_NAR_0510` (nur Gesprächsdaten, `game/daten/raeume/welt-1.json:12209`) | „Pixel öffnet den Mund. Es kommt nichts. Zum ersten Mal.“ | Kein Tabelleneintrag, keine Geste | kosmetisch | Pixel `entsetzt` (vorhanden) oder 3 Bilder „Maul auf, zu“. **R6-FA-03** |

Bedient (kein Fund): Lieferung (`_lieferung_los`), Ranke, Pixel auf den Balken, Humbert aus dem Keller, Berta flattert, Übungsbesen, Rosen gehen auf, Besen fegt Max.

## Welt 2

| Raum | Stelle | Laut Text | Was man sieht (laut Code) | Dringlichkeit | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| Thronsaal Ramses | `W2_DUEL_NAR_0260`, `welt_2.gd:1257` | Brennspiegel-Wunder: „Ein Lichtstrahl schießt vom Spiegel über die Säulen und endet in einem weißen Blitz. Der Hofkater fällt vom Kissen.“ | `_szene(["W2_DUEL_MAX_0250", "W2_DUEL_NAR_0260"])`, keine Geste, kein Effekt. Das Kaugummi-Wunder daneben hat `_kaugummi_sonne` (Zeile 1241) | wichtig | Lichtstrahl als Linie mit Tween (0,4 s) und weißer Bildblitz (wie `_lichtkegel` der Parade), Hofkater 5 Bilder „kippt vom Kissen, rappelt sich auf“. **R6-FA-04** |
| Thronsaal Ramses | `W2_DUEL_NAR_0280`, `welt_2.gd:1278` | „Schreiber, Fächerwedler, Diener und Sobek verneigen sich vor Pixel.“ Auflösung des Duells | Nur Text; danach `abziehen` des Hofkaters. `sobek_land` hat `verbeugen` im Blatt, es wird nirgends aufgerufen. Schreiber und Fächerwedler haben keine Verneigung | wichtig, weiterhin offen (21.11., Rang 11) | Sobeks `verbeugen` an die Zeile hängen (0 Bilder), Schreiber und Fächerwedler je 3 Bilder Verneigen. **R6-FA-05** |
| Stadion | `W2_TAG1_NAR_0080` und `0100`, `welt_2.gd:1816`, `1821` | „Die Riemen reißen, die Sandalen schießen in den Himmel. Eine fliegt Richtung Agora.“ Das begründet das Sandalen-Rätsel auf der Agora | Lauf ist da (`_bahn_los`), die Sandalen nicht: kein Prop, kein Effekt. Die Folge ist später zu sehen (Sandale auf der Adlersäule, `tools/layout/welt-2.yaml:253`) | wichtig, weiterhin offen (Teil von Rang 3) | Zwei Sandalen als Prop mit `_flug` (gibt es für Speer und Diskus) nach oben links und oben rechts; 0 Figurenbilder, 1 Prop. **R6-FA-06** |
| Startbüro | `W2_BUER_NAR_0420`, `welt_2.gd:1409` | „Die Socke wirbelt durch den Berg. Rollen fliegen, Staub steigt, Beamter 1 wacht kurz auf und schläft wieder ein.“ | Nur Text | kosmetisch | `effekt_staubwolke` am Formularberg, Beamter 1 `eindoesen` (vorhanden). **R6-FA-07** |
| Agora | `W2_AGOR_NAR_0500`, `welt_2.gd:2507-2518` | Pixel steigt zum Philosophen in die Tonne, kommt „mit sehr hoch getragenem Kopf“ heraus | Nur Text, Pixel wird nicht bewegt oder ausgeblendet | kosmetisch | Pixel `springen` zur Tonne, ausblenden, Tonne wackelt (Tween), zurück mit `heldenpose` (vorhanden). **R6-FA-08** |
| Agora | `W2_SAND_NAR_0250`, `welt_2.gd:2190` | „Die Menge drängt heran … ein Kind drückt Max einen Feigensetzling in die Hand.“ | `_sag`, dann `_geben("feigensetzling")` | kosmetisch | Touristen zwei Schritte zu Max (`laufen_zu`), Max `aufheben`. **R6-FA-09** |
| Nil-Delta | `W2_NIL_NAR_0110`, `welt_2.gd:663` | „Im Wasser hebt ein Krokodil den Kopf, sieht Pixel und senkt ihn langsam wieder.“ | Nur Klang (`krokodil_platschen`); `sobek` (im Wasser) hat außer Ruhe nur `faehre_ziehen` | kosmetisch | 4 Bilder „Kopf heben, senken“ für `sobek`. **R6-FA-10** |
| Stadion | `W2_RING_NAR_0230`, `welt_2.gd:2843` | „Cicero steht mit dem Rücken an der Mauer, dann auf der Mauer, dann dahinter.“ | Minispiel ist zu diesem Zeitpunkt geschlossen (`minispiel_schliessen`, Zeile 2839), nur Text | kosmetisch | Vor dem Schließen im Minispiel `_cicero_nach` bis hinter den Rand spielen. **R6-FA-11** |

Bedient (kein Fund): Landung, Kaugummiblase, Training am Hebel, Stempeln (bei der Folgezeile `W2_BUER_BE2_0510`), Kletterpartie zur Sandale, Stadionlauf, Hebelsprung im Minispiel (`feld.sprung`), Speer und Diskus, Zeitraffer bei Cicero, Parade und Lichtkegel.

## Welt 3

| Raum | Stelle | Laut Text | Was man sieht (laut Code) | Dringlichkeit | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| Küche des Orakels | `W3_KUCH_NAR_0200` (Gesprächsdaten, `game/daten/raeume/welt-3.json:9638`, Regie „Sparschwein vom Regal verschwindet“) | „Max schüttelt das Sparschwein … Dann rutscht es ihm aus der Hand. Scherben, und dazwischen ein gerolltes Zettelchen.“ So kommt die Rezeptkarte ins Spiel | Das Ergebnis ist zu sehen: Mit R4 wechselt der Hintergrund auf die Fassung mit Scherben (`tools/layout/welt-3.yaml:307`). Schütteln und Fallen haben keine Geste, `_geben("rezeptkarte")` kommt ohne Bewegung (`welt_3.gd:2159`) | kosmetisch | Max `fernbedienung_schuetteln` als Schüttel-Geste (vorhanden, 0 Bilder) oder 4 eigene Bilder; Hintergrundwechsel mit der Erzählerzeile. **R6-FA-12** |
| Bürotür, Turm, Testkammer 1, Kern | `W3_TUER_NAR_0190` (`welt_3.gd:33`), `W3_TURM_NAR_0350` (`:64`), `W3_KAM1_NAR_0440` (`:90`), `W3_KERN_NAR_0440` (`:187`) | Wirkung eines Tauschs: „Die Tür springt auf“, „Die Tasse leuchtet kurz auf“, „Bernd steigt langsam auf“, „Die Zelle wird matt und frostig“ | `_tauschen` hängt nur an vier Zeilen eine Wirkung (`welt_3.gd:2068-2073`: Kammer 2 und 3). Bei diesen vier Zeilen kommt der Bildwechsel erst nach dem Text über den Zustand | kosmetisch | Dieselbe Liste um die vier Zeilen ergänzen (`_hintergrund_blende`, Bernd 20 px anheben). 0 Bilder. **R6-FA-13** |
| Küche des Orakels | `W3_KUCH_NAR_0610`, `welt_3.gd:2176` | „Die Tür der Uhr klappt auf.“ Dann ruft der Kuckuck | Nur Text und Sprechblase an der Uhr | kosmetisch | 2 Bilder Uhr mit offener Klappe und Kuckuck als Einblendung. **R6-FA-14** |
| Widerstandsbasis | `W3_BAS_NAR_0010`, `welt_3.gd:993`; `W3_ENDE_NAR_0010`, `:3876` | „Auf seiner Brust sitzt ein nasser Kater.“ / „Pixel sitzt auf dem Rand und tut, als hätte er geschlafen.“ | Keine eigene Stellung für Pixel an der Kapsel (im Code an diesen Zeilen kein Schritt für Pixel) | kosmetisch (21.11., Welt-3-Liste Nr. 9, weiterhin offen) | Pixel vor der Zeile auf den Kapselrand setzen (`hinstellen`), `schlafen` halten. 0 Bilder |

Bedient (kein Fund): Schnee im Kern bei Lösung B (`W3_KERN_NAR_0480`: Ambiente `w3_schnee` mit `wenn: W3_ZELLE_SCHNEE`, `tools/layout/welt-3.yaml:500`; das Hitzeflimmern der Zelle endet mit `W3_ZELLE_KALT`), Pfütze, Sofa-Traum, Zeitlupe, Kaffee kippt, Piepsi fährt hoch, Portal, Bernd zur Decke, Kammer 2 und 3, M.U.T.T.I. fährt herunter (mit Dampf), Kapsel.

## Welt 4 (vollständig durchgegangen, Bekanntes nur verwiesen)

| Raum | Stelle | Laut Text | Was man sieht (laut Code) | Dringlichkeit | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| Savanne | `W4_VERH_NAR_0360`, `welt_4.gd:1790` | „Aus dem Fell der Hyäne fällt eine kleine goldene Krone und kullert bis vor den Felsen.“ | Hyäne `lachen` bei der Zeile davor, Löwe `sprung_krone` bei der Zeile danach; die Krone selbst hat kein Bild | **kommt mit PR 170** (`hyaene`: `lachen_umfallen`, `lachen_liegt`, `lachen_auf`; `loewe`: `krone_nehmen`, `krone_sprung`, `krone_aufsetzen`). Zu prüfen im PR: ob die Krone als Prop rollt | entfällt |
| Fondue-Fabrik | `W4_FABR_NAR_0190`, `0210`, `0230`, `welt_4.gd:106-108`, `2241-2251` | Sprung auf den Deckel, kopfüber am Hebel, eingeschweißt | Siehe **R6-W4-215**. Ergänzung aus dem Code: Die Pose (`_max_pose`) kommt erst nach der Erzählerzeile, zu Max' Satz; zur Erzählerzeile selbst gibt es bei 0190 nur das Wackeln | bekannt | Pose vor die Erzählerzeile ziehen (Reihenfolge in Zeile 2244-2246 tauschen) |
| Fondue-Fabrik | `W4_FABR_NAR_0270`, `welt_4.gd:2264` | Sturz in den Bottich | Siehe **R6-W4-215**. Im Code: Einblendung `w4_deckel` und danach `w4_kaese_platsch`, Pose nach der Zeile; kein Fall von Max, Käse, Pixel | bekannt | entfällt |
| Empfang | `W4_EMPF_NAR_0200`, `welt_4.gd:1354` | „Beide Sicherheitsleute frieren mitten im Schritt ein. Max geht zwischen ihnen hindurch.“ | Siehe **R6-W4-215**. Im Code nur zwei Textzeilen, kein `laufen_zu`, kein Anhalten der Ruhe-Schleife | bekannt | entfällt |
| Zappmanns Studio | `W4_STUD_NAR_0100` (Albtraum), `welt_4.gd:2469` | Vier Sätze Albtraum auf Opas Sofa | Siehe **R6-W4-215**. Im Code kein Schritt zwischen den Zeilen | bekannt | entfällt |
| Zappmanns Studio | `W4_STUD_NAR_0200`, `welt_4.gd:2501` | „Pause. Band, Kameras und Publikum frieren ein. Nur Zappmann blinzelt.“ | Nur Text; Ambiente und Ruhe-Schleifen laufen weiter | kosmetisch | Für die Dauer der Zeile Ambiente und Figuren anhalten (`speed_scale = 0`), Zappmann `starren`. 0 Bilder. **R6-FA-15** |
| Friedhof | `W4_FRIE_NAR_0340`, `welt_4.gd:1893-1896` | „Das Gittertor schwingt auf.“ | Text, danach `Zustand.loese("R5b")`: das Tor wechselt hart nach dem Satz | kosmetisch | Zustand vor der Zeile setzen und überblenden (`_hintergrund_blende` aus Welt 3) oder 3 Bilder Torflügel. **R6-FA-16** |
| Testbild | `W4_TEST_NAR_0320`, `welt_4.gd:1456` | „Die Balken rasten ein. … Glitzerlicht fällt durchs Bild.“ | Nach dem Minispiel nur Text, danach `_flimmer_weg` | kosmetisch | Vorhandenes Glitzern (`effekt_verwandlung`) bildfüllend für 1 s. **R6-FA-17** |
| Werbespot-Set | `W4_WERB_NAR_0100`, `welt_4.gd:1364` | „Der Countdown-Ring verliert seine Farbe, die Zahl bleibt bei 2 stehen.“ | Text, dann `Zustand.loese("R11b")` | kosmetisch (in `w4b.md` erwähnt) | entfällt |
| Werbespot-Set | `W4_WERB_NAR_0320`, `0360`, `welt_4.gd:2369`, `2374` | „Der Mini-Comic spielt ab …“ | Nur Text nach der Panel-Auswahl | kosmetisch | Die drei Panels nacheinander groß einblenden (0 neue Bilder). **R6-FA-18** |

Bedient (kein Fund): Umschalten (`_tv_effekt`, `fernbedienung_druecken`), Keksdose, Ketten fallen, Amboss auf Pixel und neben Werbepause (Einblendung, Geste, Wackeln), Bananenschale (`ausrutschen`), Stinkbombe (`gestank_flucht`, `_werbepause_flucht`), Suchlauf, Archivband (`_archivband_bild`), Stille, Quote, WRRUMM, Zappmann setzt sich (`_zappmann_sitzt`, `gesicht_haende`), Übergabe der Goldenen Fernbedienung (`W4_STUD_ZAP_0390`, Geste `fernbedienung`), Arbeiter am Hebel (Dauerschleife). Die Abführung der Hyäne (R6-W4-108), die sechs Zombies (R6-W4-109), die Dose nach Esc (R6-W4-117) und Flimmer als Scheibe (R6-W4-120) stehen in `w4a.md`.

## Zwischenspiele

| Raum | Stelle | Laut Text | Was man sieht (laut Code) | Dringlichkeit | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| Dachboden, Zwischenspiel 2 | `ZS2_DACH_NAR_0090`, `room_dachboden.gd:969-970` | „Eine Staubwolke steigt auf. Pixel niest.“ | `_staubwolke_zeigen`; Pixels `niesen` ist im Blatt und wird nur in Welt 1 (`W1_WALD_PIX_0540`) gespielt | kosmetisch | `"ZS2_DACH_PIX_0100": ["PIX", "niesen", "vor"]` in die Tabelle. 0 Bilder. **R6-FA-19** |
| Dachboden, Zwischenspiel 3 | `ZS3_DACH_NAR_0170`, `room_dachboden.gd:833` | „Opa verschluckt sich.“ | Kein Tabelleneintrag | kosmetisch | Opa `panik` kurz (vorhanden) oder 3 Bilder Husten. **R6-FA-20** |

Bedient: Werbeblock, Mitbringsel abgeben, Verwandlung, Zelle in die Kiste, Pixel holt die Zelle.

## Finale (vollständig durchgegangen, Bekanntes nur verwiesen)

| Raum | Stelle | Laut Text | Was man sieht (laut Code) | Dringlichkeit | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| Dachboden | `FI_AUFL_NAR_0010` und `0030`, `finale.gd:939-960` | „Die Lampen gehen eine nach der anderen aus, die Nadel fällt ins Grüne, der Riegel klackt zurück.“ / „Der Kochlöffel fällt aus der Tür und bleibt am Boden kleben.“ | Der Zustand wechselt hart, bevor der Erzähler spricht: `Zustand.loese("F1d")` (Zeile 939) schaltet Lukenlampe und Dampf ab und zeigt Löffel am Boden und Kuchenduft (`tools/layout/prolog.yaml:104-108`). Einen Ablauf (Lampen nacheinander, Nadel, fallender Löffel) gibt es nicht | kosmetisch | F1d-Bilder erst mit der Erzählerzeile und nacheinander einblenden (Tween), Löffel mit kurzem Fall. 0 Bilder. **R6-FA-21** |
| Dachboden | `FI_AUFL_NAR_0520`, `finale.gd:987` | „Oma … beißt ab, kaut. Pixel macht sein entsetztes Gesicht.“ | Oma `keks_beissen`; Pixels `entsetzt` ist vorhanden und hier nicht eingetragen | kosmetisch | `"FI_AUFL_PIX_0540": ["PIX", "entsetzt", "vor"]`. 0 Bilder. **R6-FA-22** |
| Dachboden | `FI_RAET_NAR_0310`, `finale.gd:122` | „Im Fenster der Ofentür ist der Teig kurz ein Nachrichtensprecher.“ | Nur Text | kosmetisch | Senderbild klein im Ofenfenster (`senderbild_schritt` gibt es) |
| Wohnzimmer | `FI_WOHN_NAR_0250`, `finale.gd:1079` | „Sie hebt einen zerknitterten Zettel vom Couchtisch auf.“ | Keine Geste zur Zeile; die Mutter spielt bei der Folgezeile `zettel_hinhalten`. Zum Rest siehe R6-FI-21 | bekannt | entfällt |
| Supermarkt | `FI_SUPM_NAR_0090`, `finale.gd:1285` | „Die Tür gleitet auf. Max geht hinein.“ | Siehe **R6-FI-07** | bekannt | entfällt |

Bedient: Ei und Mehl einsetzen, Batterie einlegen, Zielen, Zeldina und Roboter aus dem Bildschirm (`_kommt`), Zauberstab im Riegel, Teig-Schwall, Zeldina sieht zur Decke, Oma durch die Luke, Kuchen anschneiden, Mutter kommt, Opas Zettel, Pixel fällt vom Schrank, Fotos des Abspanns.

## Vorhanden, aber nie abgespielt

Aus `fa_unbenutzt.py`: 103 von 668 Animationen (ohne `idle`, `talk`, `walk`) haben keinen Aufruf. 85 davon sind `ruhe_gemalt` (das gemalte Ruhebild, Quelle für `tools/mund_hand.py`; kein Fund). Die übrigen 18:

| Figur | Animation | Bilder | Einordnung |
| --- | --- | --- | --- |
| sobek_land | `verbeugen` (zweiter Durchgang: Name wird nur für Zombie und Modell 08/15 aufgerufen) | 5 (Folge 19) | gehört an `W2_DUEL_NAR_0280` (R6-FA-05) |
| sobek | `faehre_ziehen` | 7 | Fährfahrt hat weiterhin kein Bild (21.11., Rang 12: Fähre gleitet aus dem Bild). Weiterhin offen |
| pixel | `tragen` | 8 | passt zu `ZS3_DACH_NAR_0130` (Zelle im Maul) und zum Finale (Pixel holt die Zelle, R6-FI-21) |
| pixel | `schieben` | 9 | kein Einsatzort gefunden |
| morphaeus | `fangen` | 17 | ersetzt durch `kater_halten` bei Pixel (R5-AN-64)? Im Blatt verblieben |
| oma, zeldina_finale | `massband` | je 9 | laut `status-alle-shots.md` „erst für die Abspann-Fotos“; die Fotos sind Standbilder. Ohne Einsatz |
| max, max_kaesemann | `kapsel_aufstehen`, `kapsel_hinlegen` | je 19 | bewusst ersetzt (`welt_3.gd:3685`: zeigen die Kapsel der ersten Fassung) |
| max_kaesemann | `voran` | 9 | kein Aufruf; Kandidat für den Sprung in den Bottich (`W4_FABR_NAR_0270`) |
| schmied | `abschrecken`, `blasebalg`, `ins_feuer`, `zum_amboss` | 10, 6, 12, 11 | bewusst nicht eingebunden (`gesten_welt_1.gd:176-178`) |
| xxl_ziege | `kauen` | 8 | kein Aufruf; als Ruhe-Geste am Dorfplatz geeignet |
| cicero | `redegesten` | 3 | kein Aufruf (ersetzt durch `rede`, `raeuspern`?) |
| hermes | `reden_pose_ein` | 6 | kein Aufruf |

Zweiter Durchgang (Namen, die mehrere Blätter teilen; nur Kandidaten): `gepard: hinlegen` wird aufgerufen (`welt_4.gd:1719`), `zappmann: hinsetzen, aufstehen` auch (`:821`, `:828`). Ohne Aufruf für die jeweilige Figur bleiben `wonder_wilma: joggen` (sie läuft mit `rennen`, `welt_4.gd:2324`) und `sobek_land: verbeugen`. `reden_pose` steht in 50 Blättern ohne Tabelleneintrag für die Figur; ob die Engine sie als Redebewegung zieht, habe ich nicht verfolgt.


---

# Teil B: Größenverhältnisse

## Wie gemessen wurde

- Sichtbare Höhe und Breite des ersten Ruhebilds je Figur aus dem Blatt (`game/grafik/figuren/<figur>.png`, Zelle aus `game/daten/figuren/<figur>.json`). Max: 185 px (in `docs/welten` stehen 189).
- Skala am Platz wie in `cq_raum.gd`, `tiefe_anwenden()` (Zeile 52 bis 98): unten im Laufbereich `skala`, oben `skala × tiefe`, dazwischen linear; `figur_skala` ersetzt das für einzelne Figuren. Plätze aus `tools/layout/<welt>.yaml` (mit der Raumszene verglichen am Thronsaal Ramses: gleich).
- „Max daneben“ = Max' Höhe an derselben y-Position. Verhältnis = Figur durch Max. Erwachsene liegen im Blatt bei 189 bis 209 px, also 1,02 bis 1,13 gegen Max; das gilt als stimmig.
- Ausgänge: Höhe des Klickrechtecks gegen Max am Gehe-Punkt. Das ist nur ein Anhalt (Klickfläche, nicht die gemalte Tür); vier auffällige Türen und Gegenstände sind im Bild nachgemessen (Belege mit Maßleiste).
- Alle 55 Referenzaufnahmen (`tests/bildschirm/referenz/`, je 640×360) einmal angesehen. Werkzeug: `werkzeuge/fa_groessen.py`.

## Einordnung über alle Räume

- **Menschen untereinander stimmen.** Kein Erwachsener weicht mehr als 15 % vom plausiblen Maß ab. An der oberen Grenze liegen Leonidas (1,17), der Sicherheitsmann (1,17) und Super-Siegfried (1,16); alle drei sind als Hünen gezeichnet.
- **Füße:** In den 55 Aufnahmen (verkleinert angesehen) steht keine Figur sichtbar in der Luft oder im Boden.
- **Pixel** misst sitzend 53 bis 57 px neben einem Max von 160 bis 175 px (0,32 bis 0,34). Für eine Katze ist das rund ein Viertel zu groß, aber in jedem Raum gleich und gut lesbar; kein Fund. Minka (0,33) und der Hofkater (0,37) passen dazu, die schwarze Katze (0,23) ist kleiner.
- **Sitzende Figuren** (Schreiber, Beamter 1, Empfangsdame, Erzähler, Philosoph in der Tonne) passen zu Pult, Tisch und Tonne.
- Bekannt und nur verwiesen: Nashorn zu klein (R6-W4-112; dazu R6-GR-05: die Welt-Tabelle nennt 201 px, das Blatt hat 115; der Löwe mit Krone misst am selben Ort 140 px, das Nashorn 91), Supermarkt (R6-FI-08; der Raum hat als einziger keine `tiefe`), rote Türen der Fondue-Fabrik (R6-W4-219), Wohnzimmertür (R6-FI-27; dieselbe Tür wirkt vom Treppenhaus aus genauso: Klickrechteck 245 px gegen Max 166 px).

## Funde Teil B

| Nr. | Priorität | Fundstelle | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| R6-GR-01 | kosmetisch | Welt 3, stadtstrasse; `tools/layout/welt-3.yaml` (`tiefe 0.565`), Hintergrund | Die Haustüren sind im Bild rund 103 px hoch (y 128 bis 231). Max misst am hinteren Gehweg (y 247) 105 px, Schmidt dort 114 px. Max füllt die Tür ganz, ein Erwachsener passt nicht hindurch. Am Gehe-Punkt der Küche ist Max 153 px gegen ein Rechteck von 118 px | `belege/fa/stadtstrasse_tueren_gegen_max.png` | `tiefe` auf etwa 0,48 senken (Max hinten rund 90 px) oder den hinteren Gehweg aus dem Laufbereich nehmen und den Raumwechsel am Bordstein auslösen |
| R6-GR-02 | kosmetisch | Welt 1, dorfplatz; Haus mit der runden Tür (Zauberstabladen) | Die Tür ist rund 75 px hoch (y 185 bis 260). Max misst davor 73 bis 77 px, der Stabmacher wäre 78 px. Für ein Hexenhäuschen vertretbar, aber Max füllt die Tür | `belege/fa/dorfplatz_runde_tuer_gegen_max.png` | So lassen oder `skala` des Dorfplatzes von 0,72 auf 0,65 |
| R6-GR-03 | kosmetisch | Welt 4, werbespot_set; Hintergrund | Der Regiestuhl ist 151 px hoch (y 167 bis 318), die Sitzfläche liegt 75 px über dem Boden. Max daneben misst 155 px: Die Lehne reicht ihm bis zur Stirn, die Sitzfläche bis zur Hüfte. Auch ein hoher Regiestuhl wäre rund 40 % kleiner | `belege/fa/werbespot_regiestuhl_gegen_max.png` | Stuhl im Hintergrund auf etwa 105 px verkleinern oder als Vordergrund-Prop weiter nach vorn setzen |
| R6-GR-04 | kosmetisch | Welt 1, turmkeller; `zauberbesen` (Blatt 101 px) und gemalte Besen an der Wand | Die fegenden Besen sind im Bild 66 bis 78 px hoch, Max daneben 140 bis 170 px (Verhältnis 0,46). Ein Besen reicht ihm bis zur Hüfte. Der Erzähler lässt einen solchen Besen Max „in einem Schwung zurück zur Treppe“ fegen (`W1_TURM_NAR_0160`) | `belege/fa/turmkeller_besen_gegen_max.png` | Besen auf etwa das 1,4-Fache (Stiel bis Max' Schulter); die gemalte Bewegung `max_wegfegen` dabei gegenprüfen (nicht angesehen) |
| R6-GR-05 | kosmetisch | `docs/welten/welt-1.yaml` bis `welt-4.yaml`, Spalte `groesse_px` | Die Tabelle, die laut `00-aufbau.md` die Größe besitzt, weicht bei neun Einträgen um mehr als 8 % vom Blatt ab: Nashorn 201 gegen 115, Löwe 201 gegen 129 (liegt), Empfangsdame 196 gegen 150 und Erzähler 196 gegen 149 (sitzen), Huhn 47 gegen 34, Sobek 54 gegen 29, schwarze Katze 47 gegen 42, Opa in Welt 3 (81) und Welt 4 (147) gegen 200. Max steht mit 189, das Blatt hat 185 | `python3 docs/review/2026-12-23/werkzeuge/fa_groessen.py`: Spalten „Blatt h×b“ und „groesse_px“ je Figur | Tabelle nachführen oder beim Nashorn das Blatt an die Tabelle anpassen (das löst R6-W4-112) |

## Tabellen je Raum

Höhen in Bildpunkten im Bild. Die Zeile „Ausgänge“ nennt nur Rechtecke ab 100 px Höhe.

## Prolog

**wohnzimmer** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

Keine feste Figur im Layout.

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): treppenhaus 258 px (1.56 × Max).

**treppenhaus** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

Keine feste Figur im Layout.

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): wohnzimmer 245 px (1.48 × Max).

**dachboden** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| pixel | 53 | 164 | 0.32 | groß für eine Katze, überall gleich (so angelegt) |
| opa | 191 | 176 | 1.08 | stimmig |


## Welt 1

**dorfplatz** (tiefe 0.4, skala 0.72; Max im Laufbereich 53 bis 133 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| toadi | 57 | 97 | 0.58 | klein angelegt, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): taverne 120 px (1.23 × Max); zauberstabladen 188 px (2.44 × Max); klassenzimmer 108 px (1.52 × Max); schmiede 171 px (2.41 × Max); luftschloss 220 px (2.95 × Max).

**taverne** (tiefe 0.8; Max im Laufbereich 148 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| humbert | 166 | 152 | 1.09 | stimmig |
| gollo | 125 | 161 | 0.78 | gebückt, stimmig |
| minka | 55 | 168 | 0.33 | stimmig (wie Pixel) |
| huhn | 27 | 148 | 0.18 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): dorfplatz 160 px (1.03 × Max).

**schmiede** (tiefe 0.8; Max im Laufbereich 148 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| schmied | 168 | 155 | 1.09 | stimmig |
| schmiede_ziege | 85 | 170 | 0.50 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): dorfplatz 170 px (1.08 × Max).

**zauberstabladen** (tiefe 0.8; Max im Laufbereich 148 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| stabmacher | 162 | 153 | 1.06 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): dorfplatz 160 px (1.03 × Max).

**klassenzimmer** (tiefe 0.7; Max im Laufbereich 130 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| alwin | 157 | 139 | 1.13 | stimmig |
| toadi | 85 | 146 | 0.58 | klein angelegt, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): dorfplatz 155 px (1.13 × Max).

**trollbruecke** (tiefe 0.58; Max im Laufbereich 107 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| waldemar | 157 | 107 | 1.46 | Troll, so angelegt |

**wasserschloss** (tiefe 0.4, skala 0.85; Max im Laufbereich 63 bis 157 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| schwan | 41 | 96 | 0.43 | stimmig (im Hintergrund) |
| toadi | 78 | 133 | 0.58 | klein angelegt, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): trollbruecke 110 px (0.97 × Max).

**zauberwald** (tiefe 0.5; Max im Laufbereich 92 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| rotkaeppchen | 111 | 126 | 0.88 | Mädchen, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): trollbruecke 110 px (0.91 × Max); bergwerk 125 px (1.18 × Max).

**bergwerk** (tiefe 0.7; Max im Laufbereich 130 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| grimmzahn | 116 | 158 | 0.73 | Goblin, stimmig |
| goblin_1 | 97 | 156 | 0.62 | Goblin, stimmig |
| goblin_2 | 99 | 159 | 0.62 | Goblin, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): zauberwald 150 px (1.05 × Max); turmkeller 150 px (1.05 × Max).

**luftschloss** (tiefe 0.6; Max im Laufbereich 111 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| maklerin | 150 | 138 | 1.09 | stimmig |
| zeldina | 150 | 142 | 1.06 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): dorfplatz 250 px (1.78 × Max).

**turmkeller** (tiefe 0.7; Max im Laufbereich 130 bis 185 px)

Keine feste Figur im Layout.

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): bergwerk 200 px (1.36 × Max); abstellkammer_1 125 px (0.91 × Max); abstellkammern 215 px (1.61 × Max).

**abstellkammer_1** (tiefe 0.75; Max im Laufbereich 139 bis 185 px)

Keine feste Figur im Layout.

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): turmkeller 215 px (1.32 × Max).

**abstellkammern** (tiefe 0.75; Max im Laufbereich 139 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| smaugi | 217 | 161 | 1.35 | kleiner dicker Drache, so angelegt |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): turmkeller 170 px (1.04 × Max); thronsaal 140 px (0.98 × Max).

**thronsaal** (tiefe 0.8; Max im Laufbereich 148 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| moderwort | 176 | 162 | 1.09 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): abstellkammern 175 px (1.11 × Max).


## Welt 2

**nil_delta** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| faehrmann | 179 | 170 | 1.05 | stimmig |
| sobek | 25 | 157 | 0.16 | nur Kopf und Rücken über Wasser; wirkt klein |
| steinmetz | 175 | 161 | 1.09 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): thronsaal_ramses 106 px (0.60 × Max).

**thronsaal_ramses** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| schreiber | 106 | 161 | 0.66 | sitzt, stimmig |
| ramses | 171 | 157 | 1.09 | stimmig |
| hofkater | 60 | 160 | 0.37 | stimmig |
| faecherwedler | 164 | 161 | 1.02 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): nil_delta 190 px (1.15 × Max); palastkueche 220 px (1.32 × Max).

**palastkueche** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| nebet | 157 | 164 | 0.96 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): thronsaal_ramses 160 px (0.98 × Max).

**sphinx** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

Keine feste Figur im Layout.

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): nil_delta 140 px (0.82 × Max).

**faehrsteg_olympia** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| faehrmann | 178 | 169 | 1.05 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): agora 150 px (0.90 × Max).

**agora** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| cicero | 157 | 157 | 1.00 | steht auf dem Sockel, stimmig |
| tiro | 155 | 162 | 0.96 | stimmig |
| tourist | 174 | 164 | 1.06 | stimmig |
| touristin | 169 | 166 | 1.02 | stimmig |
| philosoph | 123 | 169 | 0.73 | sitzt in der Tonne, stimmig |
| brian | 175 | 165 | 1.06 | stimmig |
| strassenmusiker | 170 | 166 | 1.02 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): faehrsteg_olympia 100 px (0.59 × Max); stadion 190 px (1.14 × Max).

**startbuero** (tiefe 0.8; Max im Laufbereich 148 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| beamter_1 | 100 | 148 | 0.68 | sitzt hinter dem Pult, stimmig |
| beamter_2 | 133 | 148 | 0.90 | hinter dem Pult, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): agora 175 px (1.14 × Max).

**stadion** (tiefe 0.8; Max im Laufbereich 148 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| leonidas | 199 | 170 | 1.17 | bulliger Trainer, obere Grenze |
| schildkroete | 37 | 176 | 0.21 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): agora 140 px (0.83 × Max).

**hafen_syrakus** (tiefe 0.75; Max im Laufbereich 139 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| faehrmann | 161 | 153 | 1.05 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): werkstatt 130 px (0.86 × Max).

**werkstatt** (tiefe 0.8; Max im Laufbereich 148 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| archimedes | 164 | 167 | 0.98 | stimmig |
| hieron | 167 | 181 | 0.92 | feste Skala 0,8 ganz vorn: etwas klein, fällt nicht auf |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): hafen_syrakus 240 px (1.44 × Max).

**grabhuegel** (tiefe 0.85; Max im Laufbereich 157 bis 185 px)

Keine feste Figur im Layout.

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): hafen_syrakus 140 px (0.81 × Max).


## Welt 3

**unterstadt_strasse** (tiefe 0.63, skala 1.0; Max im Laufbereich 117 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| herr_vier | 135 | 133 | 1.02 | stimmig |
| weinender_mann | 143 | 146 | 0.98 | stimmig |
| strassenmusiker_w3 | 147 | 138 | 1.06 | stimmig |
| frau_regenschirm | 185 | 172 | 1.08 | stimmig |
| deckert | 149 | 137 | 1.09 | stimmig |
| morphaeus | 153 | 141 | 1.08 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): apothekengasse 230 px (1.88 × Max); laboreingang 196 px (1.32 × Max).

**apothekengasse** (tiefe 0.78, skala 1.0; Max im Laufbereich 144 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| morphaeus | 165 | 153 | 1.08 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): unterstadt_strasse 212 px (1.44 × Max).

**widerstandsbasis** (tiefe 0.8, skala 1.0; Max im Laufbereich 148 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| rebellin | 168 | 159 | 1.06 | stimmig |
| rebell | 185 | 170 | 1.09 | stimmig |
| kalle | 162 | 153 | 1.06 | stimmig |
| hausmeister | 182 | 172 | 1.06 | stimmig |
| piepsi | 56 | 170 | 0.33 | kleiner Roboter, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): unterstadt_strasse 240 px (1.41 × Max).

**kuehlung** (tiefe 0.8, skala 0.8; Max im Laufbereich 118 bis 148 px)

Keine feste Figur im Layout.

**laboreingang** (tiefe 0.74, skala 1.0; Max im Laufbereich 137 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| hausmeister | 164 | 154 | 1.06 | stimmig |
| kalle | 168 | 159 | 1.06 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): unterstadt_strasse 218 px (1.48 × Max).

**stadtstrasse** (tiefe 0.565, skala 1.0; Max im Laufbereich 105 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| schmidt | 175 | 161 | 1.09 | stimmig |
| schwarze_katze | 34 | 148 | 0.23 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): kueche_orakel 118 px (0.77 × Max); buero_50 108 px (1.00 × Max).

**kueche_orakel** (tiefe 0.72, skala 1.0; Max im Laufbereich 133 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| orakel_oma | 164 | 160 | 1.02 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): stadtstrasse 172 px (1.19 × Max).

**buero_50** (tiefe 0.39, skala 1.0; Max im Laufbereich 142 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| klon | 143 | 131 | 1.09 | stimmig |
| schmidt | 104 | 95 | 1.09 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): stadtstrasse 206 px (1.34 × Max).

**testkammer_1** (tiefe 0.74, skala 1.0; Max im Laufbereich 137 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| mutti | 252 | 137 | 1.84 | Maschine, stimmig |
| bernd | 43 | 149 | 0.29 | Würfel, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): testkammer_2 180 px (1.25 × Max).

**testkammer_2** (tiefe 0.74, skala 1.0; Max im Laufbereich 137 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| mutti | 252 | 137 | 1.84 | Maschine, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): testkammer_1 172 px (1.20 × Max); testkammer_3 170 px (1.19 × Max).

**testkammer_3** (tiefe 0.75, skala 1.0; Max im Laufbereich 139 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| mutti | 255 | 139 | 1.84 | Maschine, stimmig |
| bernd | 40 | 139 | 0.29 | Würfel, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): testkammer_2 172 px (1.20 × Max); kern 186 px (1.30 × Max).

**kern** (tiefe 0.77, skala 1.0; Max im Laufbereich 142 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| mutti | 267 | 145 | 1.84 | Maschine, stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): testkammer_3 190 px (1.25 × Max).


## Welt 4

**testbild** (tiefe 0.8, skala 0.9; Max im Laufbereich 133 bis 166 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| flimmer | 43 | 149 | 0.29 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): gluecksrad 152 px (1.11 × Max).

**rauschen** (tiefe 0.85, skala 1.0; Max im Laufbereich 157 bis 185 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| flimmer | 51 | 174 | 0.29 | stimmig |

**gluecksrad** (tiefe 0.95, skala 0.95; Max im Laufbereich 167 bis 176 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| gerd_glueck | 189 | 174 | 1.09 | stimmig |
| troedel_experte | 185 | 174 | 1.06 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): testbild 200 px (1.15 × Max).

**sitcom_kueche** (tiefe 0.9, skala 0.8; Max im Laufbereich 133 bis 148 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| sitcom_vater | 148 | 140 | 1.05 | stimmig |
| sitcom_mutter | 147 | 140 | 1.05 | stimmig |
| sitcom_sohn | 145 | 142 | 1.02 | stimmig |
| kommissar | 151 | 143 | 1.06 | stimmig |

**savanne** (tiefe 0.75, skala 0.9; Max im Laufbereich 125 bis 166 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| kommissar | 152 | 144 | 1.06 | stimmig |
| erzaehler | 120 | 149 | 0.81 | sitzt, stimmig |
| loewe | 89 | 128 | 0.70 | liegt, stimmig |
| hyaene | 95 | 154 | 0.62 | sitzt, stimmig |
| gepard | 84 | 155 | 0.54 | sitzt, stimmig |
| geier | 68 | 125 | 0.55 | auf dem Baum, stimmig |
| nashorn | 91 | 146 | 0.62 | zu klein, siehe R6-W4-112 |
| flamingos | 59 | 129 | 0.45 | eher klein (in w4a.md vermerkt) |

**friedhof** (tiefe 0.8, skala 0.85; Max im Laufbereich 126 bis 157 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| zombie | 144 | 137 | 1.05 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): spukhaus_keller 100 px (0.78 × Max).

**spukhaus_keller** (tiefe 0.85, skala 0.85; Max im Laufbereich 134 bis 157 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| sitcom_vater | 149 | 142 | 1.05 | stimmig |
| geist | 59 | 134 | 0.44 | klein angelegt |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): spukhaus_halle 180 px (1.30 × Max).

**spukhaus_halle** (tiefe 0.85, skala 0.9; Max im Laufbereich 142 bis 166 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| fbi_agent | 166 | 154 | 1.08 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): spukhaus_keller 180 px (1.19 × Max).

**kapitolis** (tiefe 0.8, skala 0.95; Max im Laufbereich 141 bis 176 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| super_siegfried | 193 | 166 | 1.16 | Superheld, obere Grenze |
| fledermann | 148 | 141 | 1.05 | stimmig |
| wonder_wilma | 166 | 166 | 1.00 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): fondue_fabrik 100 px (0.62 × Max).

**fondue_fabrik** (tiefe 0.85, skala 0.9; Max im Laufbereich 142 bis 166 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| super_siegfried | 178 | 153 | 1.16 | Superheld, obere Grenze |
| fledermann | 161 | 152 | 1.05 | stimmig |
| wonder_wilma | 153 | 153 | 1.00 | stimmig |
| fabrikarbeiter | 162 | 153 | 1.05 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): kapitolis 190 px (1.24 × Max).

**werbespot_set** (tiefe 0.85, skala 0.9; Max im Laufbereich 142 bis 166 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| super_siegfried | 183 | 157 | 1.16 | Superheld, obere Grenze |
| fledermann | 166 | 157 | 1.05 | stimmig |
| wonder_wilma | 157 | 157 | 1.00 | stimmig |
| dr_werbepause | 162 | 150 | 1.08 | stimmig |

**empfang** (tiefe 0.85, skala 0.8; Max im Laufbereich 126 bis 148 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| empfangsdame | 105 | 130 | 0.81 | sitzt, stimmig |
| sicherheitsmann | 153 | 131 | 1.17 | Hüne, obere Grenze; passt knapp unter den Aufzugsrahmen (165 px) |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): kellerarchiv 150 px (1.16 × Max); zappmanns_studio 168 px (1.30 × Max).

**kellerarchiv** (tiefe 0.85, skala 0.9; Max im Laufbereich 142 bis 166 px)

Keine feste Figur im Layout.

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): empfang 150 px (1.06 × Max).

**zappmanns_studio** (tiefe 0.85, skala 0.85; Max im Laufbereich 134 bis 157 px)

| Figur | Höhe im Bild | Max daneben | Verhältnis | Urteil |
| --- | --- | --- | --- | --- |
| zappmann | 155 | 138 | 1.12 | stimmig |
| junger_zappmann | 137 | 134 | 1.02 | stimmig |
| wettkandidat | 137 | 134 | 1.02 | stimmig |

Ausgänge (Klickrechteck gegen Max am Gehe-Punkt): empfang 195 px (1.41 × Max).


## Finale

**supermarkt** (tiefe keine; Max im Laufbereich 185 bis 185 px)

Keine feste Figur im Layout.

Nicht in den Tabellen, weil der Code sie hinstellt (Blattmaß Höhe × Breite): XXL-Ziege 236×329 (größer als Max, so angelegt), Pixel im Ziegenfell 61×100, Sobek an Land 60×206, Zauberbesen 101×44, Übungsbesen 74×30, Hermes 189×92, Oma 189×56, Mutter 195×55, Zeldina im Finale 196×101, Modell 08/15 196×113, Löwe mit Krone 203×134, liegender Gepard 45×156, Max als Käsemann 185×61, Max als Pilz 220×70, Max als Ente 100×47, Opa als Hologramm 75×46.

---

# Top 10 fehlende Animationen über alle Welten

Nach Wirkung geordnet. Bekannte Stellen aus dieser Runde sind mit ihrer Nummer genannt.

| Rang | Stelle | Was fehlt | Nummer | Neue Bilder |
| --- | --- | --- | --- | --- |
| 1 | Welt 4, Fondue-Fabrik: Sturz in den Bottich (`W4_FABR_NAR_0270`) | Max, Käse und Pixel fallen nicht; nur Einblendung am Deckel | R6-W4-215 (bekannt) | 4 bis 6; `max_kaesemann: voran` liegt ungenutzt im Blatt |
| 2 | Welt 2, Thronsaal: Brennspiegel-Wunder (`W2_DUEL_NAR_0260`) | Lichtstrahl, Blitz, Hofkater fällt vom Kissen | R6-FA-04 | 5 (Hofkater), Strahl per Tween |
| 3 | Finale, Supermarkt: „Max geht hinein“ (`FI_SUPM_NAR_0090`) | Max bleibt vor der Tür stehen, letzte Handlung des Spiels | R6-FI-07 (bekannt) | 0 |
| 4 | Welt 4, Studio: Albtraum auf dem Sofa (`W4_STUD_NAR_0100`) | vier Sätze ohne Bild | R6-W4-215 (bekannt) | 1 Einblendung |
| 5 | Welt 4, Savanne: Abführung der Hyäne | spielt außerhalb des Bildes | R6-W4-108 (bekannt) | 0 (Kamera) |
| 6 | Welt 1, Abstellkammern: Smaugi gibt das Ei (`W1_SMAU_SMA_0620`) | Übergabe des Weltziels ohne Geste | R6-FA-01 | 0 bis 6 |
| 7 | Welt 2, Thronsaal: Das Gefolge verneigt sich (`W2_DUEL_NAR_0280`) | niemand verneigt sich; Sobeks `verbeugen` liegt ungenutzt im Blatt | R6-FA-05 (weiterhin offen) | 0 bis 6 |
| 8 | Welt 2, Stadion: Die Sandalen schießen in den Himmel (`W2_TAG1_NAR_0080`, `0100`) | kein Prop | R6-FA-06 (weiterhin offen) | 1 Prop |
| 9 | Welt 4, Friedhof: sechs tanzende Zombies | im Raum steht einer | R6-W4-109 (bekannt) | Kopien der vorhandenen Figur |
| 10 | Welt 4, Empfang: Pause, Max geht zwischen den Sicherheitsleuten durch (`W4_EMPF_NAR_0200`) | kein Gang, kein Einfrieren | R6-W4-215 (bekannt) | 0 |

Knapp dahinter: Sparschwein zerbricht (R6-FA-12), Maschine geht aus (R6-FA-21), Pixel in der Tonne (R6-FA-08), Fahrt der Fähre (weiterhin offen vom 21.11.).

Sechs der zehn brauchen kein oder höchstens ein neues Bild.

# Gut gelöst

- Seit dem 21.11. sind 15 der 19 damals fehlenden Animationen im Code angelegt, meist mit vorhandenen Bildern (Liste am Anfang von Teil A; nur gelesen).
- Welt 4 hängt Einblendungen und Wackeln sauber an Erzählerzeilen (`effekte.gd`, Tabellen `BILDER` und `WACKELN`); dieselbe Technik würde die meisten kosmetischen Funde aus Welt 2 und 3 ohne neue Figurenbilder lösen.
- Das Finale ist dicht besetzt: Die meisten Erzählerzeilen mit Handlung haben eine Geste oder einen eigenen Schritt (`gesten_finale.gd`).
- Größen der Menschen sind über alle Welten einheitlich; die Raumskalen (`tiefe`, `skala`) sind in Welt 3 und 4 je Raum gesetzt.

# Nicht geprüft

- **Nichts im laufenden Spiel.** Kein Godot, keine Fernsteuerung (Vorgabe). Ob eine vorhandene Bewegung im Bild liegt, rechtzeitig kommt, nach Esc sauber endet oder gut aussieht, ist nicht geprüft. Jede Aussage in Teil A heißt nur: an dieser Zeile ruft der Code nichts auf.
- **Handlungen außerhalb der Erzählerzeilen** nur über zwei Filter: Übergaben (`geben`, `abgeben`) und Sätze, die mit „Nimm“, „Hier“, „Fang“ beginnen. Sätze, in denen eine Figur ihre eigene Bewegung ansagt („Ich klettere …“), und die Regie-Spalte in `docs/skript/*.md` sind nicht systematisch durchgegangen. Ansehen-Zeilen und Hinweise gar nicht.
- **Prolog:** Übergabe von Reisetasche und Zettel (21.11., Rang 11) nicht neu bewertet.
- **Minispiele** (Hebel, Rede-Ringen, Tanz, Balken, Panels, Einzelbild) nur am Rand gelesen.
- **PR-Zweige 148 bis 172** nicht ausgecheckt. „Kommt mit PR 170“ stützt sich nur auf `pr-animationen-liste.txt`; ob die Krone der Hyäne dort als Bild rollt, ist offen.
- **`reden_pose`:** steht in 50 Blättern ohne Tabelleneintrag für die Figur. Ob die Engine sie von selbst als Redebewegung nimmt, habe ich nicht verfolgt.
- **Teil B:** je Raum nur die eine Referenzaufnahme (640×360). Breite Räume (Dorfplatz, Zauberwald, Bergwerk, Luftschloss, Welt-2-Räume mit 1280 px, Unterstadt, Widerstandsbasis, Savanne, Sitcom-Küche und weitere) sind nur im Startausschnitt gesehen; Figuren außerhalb davon sind nur gerechnet. Figuren, die der Code hinstellt (Gäste im Finale, Hermes, XXL-Ziege, Besen, Rotkäppchens Karren), sind nur als Blattmaß erfasst. Zustandsbilder, Wohnzimmer und Dachboden im Finale, Zwischenspiele, Minispiel-Bilder und Abspann-Fotos nicht angesehen. Türhöhen stammen außer in vier nachgemessenen Fällen aus Klickrechtecken.
- **Gemalte Bewegungen mit eigenem Gegenstand** (etwa `max_wegfegen` mit Besen, `melken` mit Ziege) nicht auf Größe gegen die Raumfiguren geprüft.
