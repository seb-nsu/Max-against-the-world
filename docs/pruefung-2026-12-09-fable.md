# Prüfung Werkzeuge und Räume, 9. Dezember 2026 (Fable, unabhängig)

Geprüft in der Linux-Cloud am Repo-Stand mit godot-ai 4.5.3 (Spieldaten wie main). Nichts im Repo geändert (`git status` für `game/daten`, `game/grafik`, `docs`, `tools` am Ende ohne Änderung). Die ältere Datei `docs/pruefung-2026-12-09.md` habe ich nicht gelesen. Eigene Skripte und Bilder liegen nur unter `/tmp/fable/`.

Wichtig zum Lesen: „gemessen“ heißt, ich habe es mit dem Werkzeug oder einem eigenen Skript nachgerechnet. „angesehen“ heißt, ich habe vergrößerte Bilder betrachtet. „aus dem Code“ heißt, ich habe es aus den Skripten abgeleitet und nicht im laufenden Spiel gesehen.

---

## 1. Animationen (`animation_pruefen.py --figur <id> --alle`, Gegenprobe `schritt.py --pruefen`)

### Umfang und Zahlen

- 118 Figuren (alle haben ein Sheet), 956 geprüfte Animationen. 834 ohne Befund, 122 mit Befund.
- 452 Befundzeilen: 224 „box“, 45 „naht“, 183 „fuss“. Kein einziger Befund zu halbtransparenten Pixeln oder leeren Bildern.
- Einzelpixel (nur Hinweis): Median über alle Animationen 3,6 %, bei Max 1,1 bis 2,2 %. Die Grenze 1 % passt zu diesem Stil nicht; als Hinweis lassen, nicht als Befund.

### Kurzurteil

| Gruppe | Befunde | Urteil | Begründung |
|---|---|---|---|
| „box“/„naht“ bei `reden_pose`, `talk_hand`, `talk_geste` und Arbeitsgesten (60 Figuren) | 269 | kein Fehler, Prüfregel passt nicht | Eigene Messung: Die Standbasis (unteres Fünftel der Figur) bewegt sich bei fast allen um 0 bis 1 px, die Box springt nur, weil ein Arm oder Gegenstand ausfährt. Fünf der größten Ausreißer angesehen (Waldemar Fußbad, Frau mit Regenschirm, Moderwort, Smaugi Kram, Fabrikarbeiter Hebel): alles gewollte Posen. |
| „fuss“ bei Gängen mit festem Wert oder Vierbeinern (Opa, Hofkater, Leonidas losrennen/rückwärts, Minka, Schwarze Katze, XXL-Ziege, Pixel, Schmiede-Ziege, Hyäne) | 46 | Messfehler | Für diese Gänge steht in `grafik-werkzeuge.json` selbst „Messung greift nicht“. Das Werkzeug prüft trotzdem die unterste Pixelzeile gegen den festen Wert. Die Hyäne fehlt in der Vierbeiner-Liste. |
| „fuss“ bei Menschen-Gängen | 137 | überwiegend Messfehler, vier echte Kandidaten | siehe unten |

Warum die Fußprüfung zu oft anschlägt: Sie nimmt die Mitte der Bodenpixel in genau einer Zeile. Rollt ein Fuß ab, schrumpft die Kontaktfläche (bei Max barfuß von 20 auf 5 px), und die Mitte wandert, obwohl der Ballen steht. Stehen zwei Füße nah beieinander, verschmelzen sie zu einer Gruppe. Meine Gegenmessung (`/tmp/fable/halt.py`): Bild i um i × Sollweg verschieben und fragen, ob Ferse oder Spitze irgendeines Fußes in den untersten drei Zeilen stehen bleibt.

### Max im Einzelnen

| Animation | Werkzeug | Eigene Messung / Ansicht | Urteil | Im Spiel | Vorschlag |
|---|---|---|---|---|---|
| `walk` (72 px, 8 × 60 ms) | 5 × Rutschen 1 bis 5,5 px | Fußspitzen in Weltlage: 222, 222, 222, 220, 220, dann 260, 259, 260, 259. Abweichung höchstens 2 px bei 187 px Figurenhöhe. Schritte 38 und 34 px. | Messfehler | Hauptgang, 150 px/s = genau das natürliche Tempo, Beinfaktor 1,0 | nichts tun |
| `walk_alt` (8 px, 8 × 110 ms) | 4 × Rutschen 1,5 px | Es sind 4 Bilder doppelt; der echte Schritt ist viel größer als 8 px, `schritt_px` 8 ist falsch gemessen (9 px/s). | Messwert unbrauchbar, aber egal | wird nirgends benutzt (kein Treffer in `game/`, nur im Review vom 21.11. als Altfassung genannt) | aus der Prüfung ausnehmen; beim nächsten Sheet-Umbau entfernen (auch Opa `walk_alt`) |
| `treppe_walk` (34 px, 17 × 95 ms) | 7 × Rutschen 1 px | Erste Standphase (Bilder 1 bis 7) wandert 2,5 statt 2 px je Bild: 3 px Drift. Zweite Standphase (9 bis 15) hält exakt. Schritte 19 und 15 px. | am Sheet klein und echt (3 px), **der eigentliche Fehler liegt im Code** | siehe „Treppe“ unten | siehe unten |
| `barfuss` (104 px, 8 × 73 ms) | 5 × Rutschen 2 bis 6,5 px | Ballen bleibt innerhalb 3 bis 4 px (211 bis 215, dann 262 bis 271), die Kontaktfläche schrumpft beim Abrollen. Schritte 51 und 53 px. | Messfehler | einmal in Welt 2 (`_bahn_los` mit 150 px/s, natürlich 178: Beine 0,84-fach) | nichts tun |
| `hexenschuss_gehen` (40 px, 8 × 85 ms) | 3 × Rutschen 1 bis 1,5 px | Angesehen (Weltstreifen): immer dasselbe Bein führt (Nachstellschritt). Bilder 2 bis 5 hält der vordere Fuß (72, 70, 68, 72). In den Bildern 6 → 7 → 8 → 1 rutscht er etwa 11 bis 13 px zurück (96 → 91 → 82 → 85), dann springt er wieder vor. | **echt und größer als gemeldet** | Max läuft so durch den ganzen Rest von Welt 3 (`_max_gang`, 75 px/s, Beine 1,27-fach). Das Hinken kaschiert viel. | Bilder 7, 8 und 1 im Sheet um etwa +4, +9, +11 px versetzen, sodass der Fuß steht; der Körper ruckt dann vor und zurück, was zum Hexenschuss passt. Vorher im Spiel ansehen, ob es überhaupt stört. |
| `talk_hand` (14 Bilder aus 6 Posen, 130 ms) | 4 × Box springt 7 bis 16 px | Standbasis 0 bis 1 px, Schwerpunkt 2 px. Die Box springt, weil der Arm ausfährt. | kein Fehler | im Prolog bei mindestens 8 Zeilen statt `talk` | Nebenbeobachtung beim Ansehen: In den Posen 3 bis 5 ist der Kapuzenpulli anders gezeichnet (breiterer Saum, anderes Logo) als in 1, 2, 6. Bitte einmal in Spieltempo ansehen, ob der Rumpf „pumpt“. |

`max_kaesemann` ist dieselbe Bildfolge (gleiche Werte). `max_pilz/walk`: ein Befund, Fußwechsel, kein Rutschen.

### Treppe: Beintempo rechnet mit dem falschen Gang (aus dem Code, nicht im Spiel gemessen)

- `cq_raum.gd` setzt auf der Treppe `animation_prefix = "treppe_"` und das Tempo auf 0,7 × 150 = 105 px/s.
- `cq_figur.gd` Zeile 958: `_bein_faktor(_gang_in_richtung(walk_animation, …), current_walk_speed)`. `walk_animation` ist weiter `walk`. Der Faktor wird also aus `walk` gerechnet (150 px/s natürlich): 105 / 150 = 0,7.
- Gespielt wird aber `treppe_walk` (Popochiu sucht zuerst den Namen mit Präfix). Mit Faktor 0,7 dauert der Zyklus 2,3 s, das sind 0,9 Tritte je Sekunde und ein Schritt, der zu 15 px/s passt.
- Der Körper bewegt sich mit rund 105 px/s. Die Stufen im Treppenhaus liegen etwa 29 px auseinander: Max überquert etwa 3,6 Stufen je Sekunde und macht dabei weniger als einen Tritt.
- Selbst mit dem richtigen `schritt_px` (34) käme der Faktor auf 5 und würde bei 1,6 gekappt.

Vorschlag (kleine Änderung, vorher im Spiel ansehen): Im Faktor den Präfix berücksichtigen und `treppe_walk` so einstellen, dass ein Tritt zu einer Stufe passt, also entweder `ms` von 95 auf etwa 35 bis 40 senken oder `STUFE_TEMPO` deutlich senken (0,35 gäbe 52 px/s und 1,8 Stufen je Sekunde). Welche Seite, ist eine Geschmacksfrage: langsamer steigen wirkt bedächtiger, schneller treten wirkt hektisch.

### Andere Figuren: Gänge

Zweitmessung über alle 55 Gänge mit `schritt_px` (Tabelle in `/tmp/fable/halt.txt`).

| Urteil | Figuren |
|---|---|
| sauber, Werkzeugbefund ist Messfehler (haltende Kante innerhalb 2 bis 3 px) | Max `walk`, Goblin 1, Gollo, Klon, Sitcom-Vater, Toadi, Humbert, Moderwort, Schmidt, Grimmzahn, Pixel `walk`, Schwarze Katze, XXL-Ziege `gehen`, Minka |
| einzelne Stelle 4 bis 5 px, vermutlich harmlos | Fährmann, Stabmacher, Kommissar |
| Kandidaten für echtes Rutschen, bitte im Spiel ansehen | Schmied (4 von 8 Wechseln 3 bis 6 px), Zeldina im Finale (3 bis 4 px in drei Wechseln), Oma (Füße liegen in 5 von 8 Bildern 1 bis 2 px über der Bodenzeile, die Figur wippt), Max `hexenschuss_gehen` |
| nicht entscheidbar mit dieser Methode (Fußwechsel ohne gemeinsamen Bodenkontakt, Flugphase, Tier) | Alwin, Deckert, Maklerin, Morphäus, Mutter, Rotkäppchen, Zeldina, Leonidas, Waldemar, Dr. Werbepause, Wonder Wilma, Hermes, Archimedes `heureka`, Hyäne, Schmiede-Ziege |

Schmied, Oma und Zeldina-Finale habe ich als Weltstreifen angesehen: Die Füße stehen jeweils zwei bis drei Bilder ungefähr übereinander und versetzen dann; ein grober Fehler ist nicht zu sehen, die Zahlen sind an der Grenze.

### Wird das im Spiel sichtbar? So gleicht `cq_figur.gd` an

- `grafik_laden` hängt `schritt_px` als Meta an die Animation. `_bein_faktor` = Tempo / (`schritt_px` × Figurgröße / Zyklusdauer), begrenzt auf 0,6 bis 1,6. Die Beine laufen also immer so schnell, dass ein Zyklus genau die Schrittweite zurücklegt. Ein falscher Mittelwert fällt damit nie auf; sichtbar bleibt nur ungleichmäßiges Rutschen innerhalb des Zyklus (wie beim Hexenschuss) und alles außerhalb der Grenzen.
- Popochiu-Wege (Klick) betreffen praktisch nur Max (150 = natürlich) und Pixel (110 gegen 100). Die Hinweise von `schritt.py --pruefen` zu `walk_speed` (19 Stück, zum Beispiel Oma 2,9-fach, Minka 3,8-fach, XXL-Ziege 6,8-fach) betreffen Figuren, die im Spiel über `laufen_zu` mit eigenem Tempo laufen (Oma 55 px/s gegen natürlich 42: Faktor 1,3; Hofkater 55 = 55; Morphäus 80 = 80). Diese Hinweise sind deshalb fast alle ohne Wirkung. Sauberer wäre, `walk_speed` in den Szenen auf das natürliche Tempo zu setzen, dann verschwinden die Hinweise.
- Außerhalb der Grenze liegt nach meiner Durchsicht: Max `laufen_zu(…, 80.0)` in Welt 3 hinter dem Lasertor (80 / 150 = 0,53, gekappt auf 0,6: Beine 12 % zu schnell, kurz) und die Treppe (oben).

### Fehler und Fallen in den Werkzeugen (Spiele-Basis)

1. **`schritt.py` der Spiele-Basis würde Pixel beschädigen.** `--pruefen` meldet „pixel: schritt_px nicht aktuell“ (53 statt 55 Gänge). In `grafik-werkzeuge.json` fehlen die festen Werte `pixel/gehen_vorn` und `pixel/gehen_hinten` (je 40, CX-2 vom 5.12.), die in `tools/schritt.py` im Repo stehen. Ein Lauf ohne `--pruefen` würde beide Werte aus `pixel.json` löschen. `python3 tools/schritt.py --pruefen` im Repo sagt „55 Gänge, aktuell“. Abhilfe: zwei Zeilen in `grafik-werkzeuge.json` nachtragen.
2. **`schritt.py --liste` ohne `--pruefen` schreibt.** Der Kopf des Skripts liest sich, als sei `--liste` nur eine Tabelle. Besser: `--liste` schreibt nie.
3. `animation_pruefen.py` Fußprüfung: auf Ferse/Spitze in Weltlage über drei Zeilen umstellen, Gänge aus `schritt_fest` und Vierbeiner überspringen, Hyäne (und Löwe, Gepard, Nashorn, falls sie je einen Gang bekommen) in `vierbeiner` eintragen.
4. `animation_pruefen.py` Boxprüfung: Bei „üblich 0 px“ gilt jede Geste als Sprung. Besser die Standbasis prüfen (unteres Fünftel: Unterkante und Kanten) und nur bei Gängen und `idle` als Befund werten.
5. Kleinigkeit: Das Werkzeug liest `schleife` mit Vorgabe „nein“, das Spiel mit Vorgabe „ja“. Zurzeit ohne Wirkung, weil alle 979 Animationen den Schlüssel haben.

---

## 2. Hintergründe (`bild_bericht.py`)

### Umfang und Regel

- 125 PNG in `game/grafik/hintergruende`, alle gemessen. 90 davon stehen in `game/daten/raeume/*.json` (56 Räume plus Zustandsvarianten). 35 stehen dort nicht: alte Fassungen `_v01` von Welt 2 und 3, `w0_bg_dachboden_finale*`/`rueckkehr*`, `w4_bg_kindersendung`, `w4_bg_testbild_graustufen` (einige davon lädt vermutlich ein Skript direkt; nicht geprüft).
- Regel für die Schalter, erst gemessen, dann am Bild bestätigt:
  - `--dunkel`, wenn die dunkle Ebene ohne Schalter mindestens 25 % hat **und** das Motiv Nacht, Keller oder dunkles Studio ist: Apothekengasse, Unterstadt-Straße, Kühlung, Laboreingang, Kellerarchiv, Spukhaus-Keller, Glücksrad, Zappmanns Studio, dazu die Varianten Treppenhaus Abend und Stadtstraße Nacht.
  - `--ruhig`, wenn „flach“ ohne Schalter mindestens 30 % hat **und** das Motiv bewusst große ruhige Flächen hat: Labor und Büro in Welt 3 (Testkammern, Büro 50, Kern, Stadtstraße), Fernsehkulissen in Welt 4 (Testbild, Sitcom-Küche, Fondue-Fabrik, Werbespot, Kapitolis, Empfang, Savanne), Himmel/Wüste/Marmor in Welt 2 (Nil-Delta, Sphinx, Stadion, Agora, Fährsteg, Startbüro, Thronsaal Ramses), Luftschloss, Supermarkt.
  - sonst ohne Schalter.
- Alle 16 auffälligsten Bilder und danach alle 56 Raumbilder als Übersicht angesehen.

### Die Bänder passen nur zum Teil zu diesem Spiel

| Zeile | „PRÜFEN“ bei (von 90) | Einschätzung |
|---|---|---|
| vereinzelte Pixel unter 1 % | 89 | Für diesen Stil (gemalte Struktur, Konturen, Raster) nicht brauchbar. Üblich sind hier 3 bis 10 %. Eigene Grenze vorschlagen: Hinweis ab 12 %. |
| echtes Schwarz fast 0 | 54 | Die dunklen Konturen sind Stil. Hinweis erst ab 10 % außerhalb von Nacht. |
| größte einfarbige Fläche bis 2,5 % | 64 | brauchbar, zeigt fast immer den Boden oder den Himmel (siehe Tabelle) |
| flach, lokaler Kontrast | 26 / 15 | brauchbar als Zeiger auf leere Bildhälften |
| heiß | 28 | nur als Zeiger; meist Lampen und gewollte Kulissenfarben |

### Ausreißer (benutzte Hauptbilder)

| Bild | Schalter | Einzelpixel | flach | Kontrast | größte Fläche (wo) | Schwarz | Urteil nach Ansehen |
|---|---|---|---|---|---|---|---|
| `w2_bg_sphinx_v01` | ruhig | 2,9 % | 53 % | 0,034 | **17,7 %**, Sandboden unten über die ganze Breite | 0 | echt: Boden in 2 bis 4 Stufen teilen (Wehen, Schatten der Sphinx, Fußspuren weiterführen) |
| `w3_bg_kueche_orakel_v02` | ohne | 8,2 % | 28 % | 0,237 | **19,3 %**, Tapetengrund | 3,6 % | gewollt (Blümchentapete), nichts tun |
| `w4_bg_fondue_fabrik_v01` | ruhig | 8,6 % | 66 % | 0,026 | **15,6 %**, cremefarbene Wand oben | 7,0 % | Comic-Kulisse, gewollt; Wand und Boden sind aber sehr leer, eine Schattenkante oder ein Rohr würde helfen |
| `w3_bg_kern_v02` | ruhig | 9,5 % | 45 % | 0,125 | 10,4 %, Boden vorn | 3,1 % | steril gewollt; Bodenfläche vorn könnte eine Stufe Abdunklung zum Rand bekommen |
| `w4_bg_testbild_v01` | ruhig | 6,2 % | 57 % | 0,008 | 10,1 %, Boden unten | 0 | gewollt (Testbild) |
| `w4_bg_kapitolis_v01` | ruhig | 5,4 % | 42 % | 0,325 | 9,8 %, Straße rechts | **14,0 %** | Comic-Tusche, gewollt; die graue Straße ist die größte tote Fläche |
| `w2_bg_agora_v01` | ruhig | 4,9 % | 33 % | 0,227 | 8,3 %, Himmel rechts oben | 0 | Himmel in Bänder teilen, wenn das Bild ohnehin angefasst wird |
| `w3_bg_stadtstrasse_v02` | ruhig | 2,9 % | 50 % | 0,145 | 8,1 %, Gehweg-Band | 3,7 % | gewollt steril |
| `w4_bg_friedhof_v01` | ohne | 2,5 % | 15 % | 0,145 | 7,9 %, Boden violett vorn | 1,9 % | echt, aber klein: Boden vorn ist eine Fläche, Nebel deckt einen Teil |
| `w2_bg_werkstatt_v01` | ohne | 5,0 % | 23 % | 0,166 | 7,6 %, Boden rechts | 2,0 % | echt: Boden braucht 2 bis 3 Töne (Lichtfleck vom Fenster liegt nahe) |
| `w1_bg_wasserschloss_v01` | ohne | 2,6 % | 23 % | 0,227 | 6,9 %, Sandweg links unten | 0 | echt, klein |
| `w1_bg_dorfplatz_v03` | ohne | **13,7 %** | 13 % | 0,447 | 6,8 %, Himmel | 9,2 % | Einzelpixel sind feine Struktur (Pflaster, Dächer), kein Rauschen; nur der Himmel ist eine Fläche |
| `w4_bg_sitcom_kueche_v01` | ruhig | 1,4 % | 62 % | 0,010 | 6,4 % | **14,6 %** | flache Studiokulisse gewollt; Schwarz = Bühnentechnik und Publikum; „heiß“ **12,7 %** = gelbe Wand. Prüfen, ob helle Figuren vor Gelb untergehen |
| `w4_bg_empfang_v01` | ruhig | **18,7 %** | **73 %** | 0,020 | 4,8 % | 2,0 % | dunkle Wand mit feinem Raster: daher viele Einzelpixel und trotzdem „flach“. Die Wand ist der schwächste große Bereich im Spiel: 2 bis 3 große weiche Formen statt Raster |
| `w2_bg_nil_delta_v01` | ruhig | 0,9 % | 58 % | 0,022 | 3,8 % | 0 | echt: untere Bildhälfte ist leerer Sand; „heiß“ 3,0 % (Wasser) |
| `w3_bg_testkammer_2_v02` | ruhig | 9,0 % | 54 % | 0,017 | 6,5 % | 0 | steril gewollt |
| `w4_bg_rauschen_v01` | ohne | **33,4 %** | 18 % | 0,218 | 3,9 % | 0 | Rauschen ist das Motiv |
| `w3_bg_buero_50_v02`, `w3_bg_testkammer_1/3_v02` | ruhig | 13 bis 15 % | 42 bis 47 % | 0,05 bis 0,15 | 2,4 bis 5,4 % | 2 bis 3 % | Punktraster auf den Wänden; in v02 deutlich mehr als in v01 (5 bis 10 %). Bei 1:1 ansehen, ob das Raster flimmert, wenn die Kamera scrollt (Büro 50 ist 1280 breit) |
| `w3_bg_laboreingang_v02` | dunkel | 9,2 % | 33 % | 0,079 | 6,2 % | 3,8 % | kahle Betonwände links und rechts; unter `--dunkel` Schwarz unter 5 % |
| `w3_bg_apothekengasse_v02`, `w3_bg_kuehlung_v02` | dunkel | 8 bis 10 % | 13 bis 22 % | 0,11 bis 0,13 | 1,3 bis 5,2 % | 8 bis 9 % | passen unter `--dunkel` (tote Blöcke 17 bis 18 %, Grenze 35) |

Alle Messwerte je Bild: `/tmp/fable/bg.json`, Urteile je Bild: `/tmp/fable/bg_urteil.json` (flüchtig, bei Bedarf neu erzeugen).

Ergebnis in einem Satz: Die großen einfarbigen Flächen sind fast immer **begehbare Böden** (Sphinx, Werkstatt, Kern, Friedhof, Wasserschloss, Kapitolis). Das sind die lohnendsten Stellen, weil dort die Figuren stehen.

---

## 3. Räume gegen „Tiefe und Aufbau“ und „Leben in Szenen“

### Was für alle Räume gilt

- **Vordergrund-Rahmen:** „vordergrund“ im Layout sind Verdecker (Tresen, Amboss, Geländer), kein dunkler Rahmen. Einen gemalten Rahmen haben nur wenige Bilder (Zauberwald: Stämme; Glücksrad und Sitcom-Küche: Publikum; Grabhügel: Gebüsch; Dorfplatz: Scheune). Keine Parallaxe im Code. Ein eigener Rahmen-Layer mit leichtem Versatz beim Scrollen wäre in den 15 breiten Räumen der sichtbarste Tiefengewinn.
- **„Nie eine Statue“ (0,2 s):** Fast alle Nebenfiguren atmen mit 4 Bildern zu 320 ms; jedes Bild steht also 0,32 s. In Welt 3 haben 14 Figuren nur 2 Bilder (0,64 s). Streng nach Regel liegt das überall darüber, sichtbar störend ist es nur bei den 2-Bild-Figuren. Ganz starr (1 Bild) sind Schwarze Katze, liegender Gepard, Piepsi, dazu Dinge (Tür, Radio, Automat, Sphinx). Der Versatz der Ruhe-Schleife je Figur (`_ruhe_versetzen`) ist gut gelöst.
- **Statisten mit Aktion:** Die WARTEN-Tabellen decken die meisten benannten Figuren ab. Ohne Ruhe- oder Warte-Eintrag: Hyäne, Gepard, Erzähler (Savanne), Zombie, Geist, Fledermann, Sicherheitsmann, Zappmann, Bernd, Nachrichtensprecher. Abstände meist 20 bis 40 s; das ist für „eigener Takt“ eher selten.
- **Kontaktschatten unter Figuren** habe ich im Code nicht gefunden (nur für Props). Bitte im Editor ansehen; laut Regel bekommen Figuren einen.
- **Ein Wind für alles:** Es gibt Blätter und Vögel als Ambiente, aber kein Gras, keine Bäume und kein Wasser, das sich bewegt (außer Glitzern). Kein Raum hat etwas, das der Figur ausweicht.

### Je Raum

**Prolog und Finale**

| Raum | Punkte |
|---|---|
| Wohnzimmer | Im Prolog läuft kein einziger Effekt (beide Einträge gelten nur im Finale). Erster Raum des Spiels als Standbild: Fernseher-Flimmern oder Staub im Lampenlicht (`partikel` gibt es schon). |
| Treppenhaus | Geländer als Verdecker und Staubpartikel: gut. Treppengang siehe Aufgabe 1. |
| Dachboden | Gemalter Lichtstrahl vom Dachfenster, aber alle sechs Effekte hängen an Finale-Schaltern. Im Prolog Staub im Strahl ergänzen („Luft nur dort, wo Licht ist“). Pixel und Opa haben Wartegesten. |
| Supermarkt | Gute Tiefe (helle Tür, dunkle Ränder), Flackern, Motten, Partikel. Nichts nötig. |

**Welt 1**

| Raum | Punkte |
|---|---|
| Dorfplatz | Vögel, Blätter, Huhn, Schmetterling: lebendig. Himmel eine Fläche (6,8 %). |
| Taverne | Vorbild: Kaminfeuer, Kerze, Fondue, Tresen vorn, vier Figuren mit Ruhe/Warten. |
| Schmiede | Esse und Flackern, Amboss vorn: gut. Geeigneter Raum für den Licht-Versuch (Aufgabe 4). |
| Zauberstab-Laden | Nur eine Schachtel und Partikel; die Rückwand in der Mitte ist leer. Ein bewegtes Teil hinten (Stab, der in der Schachtel zuckt) würde reichen. |
| Klassenzimmer | Kessel mit Feuer, Schüler-Ambiente, sieben Verdecker: gut. Steinboden etwas flach. |
| Troll-Brücke | Glitzern, Fisch, Schmetterling: gut. Gras und Bäume stehen still. |
| Wasserschloss | Ente, Wimpel, Glitzern, Schwan mit Ringen: gut. Sandweg links eine Fläche. |
| Zauberwald | Bester Tiefenaufbau (dunkle Stämme rahmen, helle Lichtung). Eule und Eichhörnchen. Nur eine Figur. |
| Luftschloss | Wimpel, Brunnen, Glitzern. Die Wolken am unteren Rand stehen; langsames Driften wäre „Bewegung großer Massen“. |
| Bergwerk | Fackeln, Steinchen, Lore: gut. Die drei Streik-Goblins sind starre Props, also Statuen neben atmenden Figuren: als Effekt mit 2 Bildern (Schild wippt) anlegen. |
| Turmkeller, Abstellkammer 1 | Fackeln mit Flackern, keine Figuren: passt. |
| Abstellkammern | Fackel, Goldglitzern, Smaugis Atem: gut. |
| Thronsaal | Fackeln, Lichtkegel mit Wolkendämpfung, Partikel im Licht: Vorbild für „Licht reagiert“. |

**Welt 2**

| Raum | Punkte |
|---|---|
| Nil-Delta | Sechs Effekte (Feluke, Fischer, Ibis, Libelle, Wasserträgerin, Sanduhr): viel Leben. Die untere Bildhälfte ist leerer Sand, das Wasser hat kein Glitzern. |
| Thronsaal Ramses | Fackel, Fächerwedler, vier Figuren mit Warten. Weite leere Wand und Boden (Kontrast 0,07). |
| Palastküche | Zwei Ofenfeuer. Die Rauchsäulen über den Öfen sind ins Bild gemalt und stehen: animieren oder aus dem Bild nehmen. |
| Sphinx | Geier, Sandwehen, Glitzern. Sandboden 17,7 % eine Farbe. |
| Fährsteg Olympia | Sanduhr, grasende Ziege. Wasser und Bäume ohne Bewegung; Baum als Verdecker gut. |
| Agora | Menge, Tauben, sieben Figuren, alle mit Warten: gut. |
| Startbüro | Wartende, Staub im Lichtstrahl: passt zur Lichtgeschichte. |
| Stadion | Wimpel und Zuschauer bewegt. Arena-Sand vorn leer. |
| Hafen Syrakus | Vorbild: sieben Effekte in mehreren Tiefen (Segelschiff, Ruderboot, Möwen, Arbeiter, Tintenfisch). |
| Werkstatt | Wasserorgel, Partikel, Glitzern. Boden rechts eine Fläche; Lichtfleck vom Fenster fehlt. |
| Grabhügel | Eidechse, Partikel, Vögel, Blätter; Gebüsch als Rahmen: gut. |

**Welt 3**

| Raum | Punkte |
|---|---|
| Unterstadt-Straße | Regen in zwei Ebenen, fliegende Autos, Dampf, Flackern: stark. Sechs Figuren mit 2-Bild-Ruhe (0,64 s Stand): hier fällt „Statue“ am meisten auf. |
| Apothekengasse | Regen, Ratte, Dampf, Automat scannt: gut. |
| Widerstandsbasis | Flackern und Großrechner. Sechs Figuren mit 2-Bild-Ruhe; Rebell und Rebellin essen als Ruhe: gut. |
| Kühlung | Ventilator, Flackern, keine Figur: passt. Tropfen vom Eis wären billig (`regen` in kleinem Bereich). |
| Laboreingang | Flackern, Kartenleser. Kahle Betonflächen links und rechts. |
| Stadtstraße | Vorbild für Takt: Autos, Passanten, Vogelschwarm, 15 Effekte. Schwarze Katze starr. |
| Küche Orakel | Eieruhr, Kuckucksuhr, Radio, Flackern: gut. |
| Büro 50 | Terminal, tippende Klone, Kopierer: gut. Punktraster der Wände beim Scrollen prüfen. |
| Testkammern 1 bis 3 | Je nur der Lautsprecher. Steril ist gewollt; die gemalten Laser in Kammer 2 stehen aber starr, 1 px Flimmern würde sie zu Licht machen. |
| Kern | Lichtband, Hitzeflimmern, Kabelpuls: gut. |

**Welt 4**

| Raum | Punkte |
|---|---|
| Testbild, Rauschen | Seitenwände mit Störung (`ausschnitt`): gut gelöst ohne neues Bild. Im Raum „Rauschen“ steht das gemalte Rauschen der Rückwand still; prüfen, ob es wie Tapete wirkt. |
| Glücksrad | Rad dreht, wenn Gerd spricht, Glanz auf dem Podest. Publikum als dunkler Rahmen: gut. Die Glühbirnen-Reihe steht; Lauflicht wäre typisch. |
| Sitcom-Küche | Nur der Fonduetopf. Publikum als Rahmen gut. Gelbe Wand sehr dominant. |
| Savanne | Regen und ein Ausschnitt. Acht Figuren, drei ohne Aktion (Hyäne, Gepard, Erzähler). Gras ohne Wind. |
| Friedhof | Leuchtfliesen, Discokugel, winkende Hände: lebendig. Der grüne Nebel ist gemalt und steht. |
| Spukhaus-Keller | Fernseher, Lampenflackern: gut. |
| Spukhaus-Halle | Nur die Lichterkette. Der grüne Nebel füllt ein Drittel des Bildes und steht: als zwei langsam driftende Ebenen wäre das der größte Einzelgewinn in Welt 4. |
| Kapitolis | Kein Effekt außer Vögeln; Standbild. Ein Effekt genügt (Zeitung am Kiosk flattert, eine Sprechblase poppt). |
| Fondue-Fabrik | Käse blubbert, Laufband: gut. |
| Werbespot-Set | Ein Ausschnitt. Rotes Kameralicht blinken lassen. |
| Empfang | Nur der Monitor; Sicherheitsmann ohne Aktion; große dunkle Wand. Schwächster Raum in beiden Abschnitten. |
| Kellerarchiv | Blinzelndes Auge, Ausschnitt: klein und wirksam. |
| Zappmanns Studio | Drei Monitor-Störungen, Glitzern, Publikum, Band: gut. Zappmann selbst ohne Warte-Eintrag. |

Die zehn billigsten Gewinne (alles mit vorhandenen Effektarten, kein neues Bild): Staub im Dachboden-Strahl und im Wohnzimmer, Laser-Flimmern in Testkammer 2, Lauflicht im Glücksrad, Kameralicht im Werbespot, Tropfen in der Kühlung, Wasser-Glitzern im Nil-Delta und am Fährsteg, Partikel an der Kapitolis-Zeitung, Warte-Einträge für die zehn Figuren ohne Aktion.

---

## 4. `pixelieren.py --licht / --bericht` und Normal-Maps

### `--licht` und `--bericht` in `tools/pixelieren.py`: nicht übernehmen

- `tools/pixelieren.py` ist die ältere Fassung ohne beide Schalter. `alles_pruefen.py` und die CI rufen es nicht auf; es ist ein Erzeuger, kein Prüfschritt.
- Nutzen von `--licht` laut Test in der Spiele-Basis vom 9.12.: Farbverlust in den Lichtbereichen 0,2 → 0,2 (Küche), 2,9 → 2,7 (Spukkeller), 4,0 → 3,6 (Friedhof). Das sind 0,2 bis 0,4 ΔE×100; ab etwa 2 wird ein Unterschied erst sichtbar. Der Gewinn liegt unter der Sichtbarkeit.
- Kosten: Jede neu gefundene Palette verschiebt alle Farben leicht. Neu pixelierte Bilder passen dann nicht mehr pixelgleich zu ihren Zustandsvarianten (Regel „nur die geänderte Stelle einsetzen“) und zu den Screenshot-Referenzen.
- Alle 56 Räume sind fertig. Neue Hintergründe entstehen auf dem PC; dort liegt die neue Fassung ohnehin.
- `--bericht` meldet mit den pixelcore-Bändern bei 89 von 90 Bildern „PRÜFEN“ (Aufgabe 2). In der CI wäre das Rauschen.

Was sich lohnt: `bild_bericht.py` auf dem PC als Handwerkzeug für neue oder überarbeitete Bilder, mit eigenen Grenzen für Max (Einzelpixel-Hinweis ab 12 %, Schwarz ab 10 %, größte Fläche ab 5 %, davon getrennt „auf dem Boden“). Und einmal `bild_bericht.py --original` für zwei Lampenräume (Turmkeller, Spukhaus-Keller), wenn die Konzeptbilder auf dem PC greifbar sind; das konnte ich in der Cloud nicht prüfen, weil die Originale nicht im Repo liegen.

### Normal-Maps aus dem Lauf-Rig plus PointLight2D: nicht versuchen

- Das Lauf-Rig (`tools/lauf_rig/bein_rig.py`) ist ein 2D-Teile-Rig: Es dreht Teile des gemalten Stand-Sprites nach Winkeln aus einem Meshy-Clip. Es rendert kein 3D-Bild, also gibt es keinen Normal-Pass, den man „gleich mit ausgeben“ könnte. Dafür müsste je Figur ein 3D-Modell gerendert werden, das zum gemalten Sprite deckungsgleich ist.
- Selbst dann gäbe es Normalen nur für die Gänge (19 Rig-Gänge). Max hat 73 Animationen, fast alle gemalt. Die Figur würde beim Loslaufen plastisch beleuchtet und beim Stehen flach.
- Das Spiel hat heute kein einziges Licht (`PointLight2D`, `CanvasModulate`, Normal-Maps kommen in `game/skripte` nicht vor). Licht ist gemalt, dazu Tönung je Raum (`licht`, `licht_nach`) und Flacker-Überlagerungen. Ein Punktlicht auf gemaltem Licht beleuchtet doppelt.
- Figuren haben 10 bis 17 flache Farben. Licht über Normalen erzeugt Verläufe und Farben außerhalb der Palette; die Wissensdatei nennt genau das als Problem („Lichtkegel bekommen fremde Farbtöne“).

Wenn ein Licht-Versuch gewünscht ist, dann dieser, klein und ohne neue Grafik: **Lichtzone in der Schmiede**. Die Tönung der Figur hängt vom Abstand zur Esse ab (zum Beispiel von `#f0d0b8` zu einem wärmeren Orange in zwei bis drei festen Stufen, nicht stufenlos), gekoppelt an das vorhandene Flackern. Aufwand etwa eine Stunde Code in `cq_raum.gd` neben `licht_nach`, zu beurteilen im Editor am PC. Dazu ein Kontaktschatten unter den Figuren, falls es ihn wirklich nicht gibt; der bringt mehr Verankerung als jedes Punktlicht.

---

## 5. Godot-AI 4.5.x: was es für Max bringt

Ausgangslage: Das Addon schaltet sich kopflos ab, alles über godot-ai braucht also den **laufenden Editor am PC**. In der Cloud und in der CI gibt es bereits `godot_tests.py`, den Screenshot-Vergleich und den Klick-Durchspieltest; die ersetzt godot-ai nicht. Sein Platz ist das Ansehen und Ausprobieren am PC.

| Werkzeug (Operation) | Wofür bei Max | Aufwand | Wo |
|---|---|---|---|
| `project_run` + `game_manage` (`input_mouse`, `suspend`, `next_frame`) + Spiel-Screenshot | Die offenen Sichtfragen aus diesem Bericht ohne Sebastians Zeit klären: Treppe im Treppenhaus, Hexenschuss-Gang in Welt 3, `talk_hand` im Prolog. Spiel starten, hinklicken, anhalten, Bild für Bild weiter, Bildfolge speichern. Die Mausbedienung hält seit 4.5 Tasten wie eine Hand. | 1 bis 2 Stunden für den ersten Ablauf, danach Minuten je Frage | PC |
| `game_manage` Eval im laufenden Spiel (friert seit 4.5 bei Fehlern nicht mehr ein) | Zustand setzen statt hinspielen: Schalter wie `W3_HEXENSCHUSS`, Raumwechsel, `C.Max.walk_speed`. Auch Werte live drehen (`STUFE_TEMPO`, `ms` eines Gangs über `speed_scale`), bis die Füße halten, und erst dann in die Daten schreiben. | gering | PC |
| `logs_read` | Nach jedem Probelauf Warnungen einsammeln („hat keinen Gang … bleibt stehen“, fehlende Importe nach neuen PNGs, siehe Lessons Learned Zeile 469). | gering | PC |
| `editor_screenshot`, `scene_get_hierarchy`, `node_get_properties` | Einen Raum im Editor ansehen und prüfen, was wirklich im Baum hängt (Effekte, Verdecker, Baselines), ohne dass Sebastian Fotos schickt. | gering | PC |
| `test_run` (findet seit 4.5 Suites in Unterordnern von `res://tests`) | Betrifft Max nur am Rand: Die Einheitstests sind GdUnit4 und laufen über `tools/einheitstests.py`. godot-ais eigenes Testformat würde eine zweite Testwelt aufmachen. **Nicht einführen.** | – | – |
| `game_manage` (`type_text`) | Nur für Texteingabe im Spiel (Spielstand-Namen, falls es ein Eingabefeld gibt). Für Max kaum Nutzen. | – | PC |
| `animation_manage` (Bezier- und Audio-Spuren), `scene_manage` (instantiate), `camera_manage`, `csg_manage`, `material_manage`, `audio_manage` (interaktive Musik) | Die Animationen entstehen aus `game/daten/figuren/*.json`, die Räume aus dem Layout; beides sind erzeugte Daten. Von Hand im Editor gebaute Animationen oder Szenen würden die Regel „erzeugte Dateien nie von Hand bearbeiten“ unterlaufen. 3D-Werkzeuge sind für Max ohne Belang. Interaktive Musik wäre erst ein Thema, wenn die Musik-Lizenzfrage geklärt ist. | – | – |

Empfehlung in Reihenfolge:

1. Addon im lokalen Klon auf 4.5.3 bestätigen (im Repo-Zweig liegt es schon; laut `mcp.md` war der PC-Klon noch 4.4.2). Alte Claude-Sitzungen vorher beenden, sonst hält der alte Server die Ports.
2. Einen kleinen festen Ablauf „Ansehen am PC“ festhalten: Spiel starten, per Eval Zustand setzen, hinlaufen, anhalten, 8 bis 16 Einzelbilder speichern, Logs lesen. Das deckt die Regel „vor dem Zeigen im Raum mit allen Figuren prüfen, GIF in Spieltempo“ ab und spart Runden.
3. Nichts davon in die CI ziehen. Der Klick-Durchspieltest bleibt das Werkzeug für Abläufe, godot-ai das für den Blick.

Einschränkung: Ich habe godot-ai hier nicht ausprobiert (kein Editor in der Cloud). Die Aussagen stützen sich auf `mcp.md`, das Changelog und die Werkzeugliste.

---

## Zusammenfassung: Messwerte, Annahmen, was Sebastian im Editor selbst ansehen soll

### Messwerte

- Animationen: 118 Figuren, 956 Animationen, 122 mit Befund, 452 Befundzeilen (224 box, 45 naht, 183 fuss), 0 halbtransparent. Einzelpixel Median 3,6 %.
- Max `walk`: Fußspitze hält innerhalb 2 px. `barfuss`: 3 bis 4 px. `treppe_walk`: 3 px Drift in einer Standphase. `hexenschuss_gehen`: 11 bis 13 px Rutschen in drei von acht Bildwechseln.
- Treppe: Beinfaktor 0,7 aus `walk` statt aus `treppe_walk`; Körper rund 105 px/s, Stufenabstand rund 29 px, Tritte 0,9 je Sekunde.
- `schritt.py` Spiele-Basis: 53 Gänge, „pixel nicht aktuell“; Repo-Fassung: 55 Gänge, aktuell.
- Hintergründe: 125 gemessen, 90 in Benutzung. „PRÜFEN“ bei Einzelpixeln 89 von 90, Schwarz 54, größte Fläche 64, flach 26, Kontrast 15. Größte einfarbige Flächen: Küche Orakel 19,3 % (Tapete), Sphinx 17,7 % (Boden), Fondue-Fabrik 15,6 % (Wand).
- Leben: Standard-Ruhe 4 Bilder zu 320 ms; 14 Figuren in Welt 3 mit 2 Bildern; 3 Lebewesen mit 1 Bild; 10 Figuren ohne Ruhe- oder Warte-Eintrag; kein Effekt im Wohnzimmer und auf dem Dachboden während des Prologs; Kapitolis ohne Effekt.

### Annahmen und Grenzen

- Nichts wurde im laufenden Spiel angesehen. Der Treppen-Befund und alle Aussagen zum Beintempo stammen aus dem Code.
- Meine Zweitmessung der Füße (Ferse/Spitze in den untersten drei Zeilen) kann Fußwechsel ohne gemeinsamen Bodenkontakt nicht von Rutschen unterscheiden; 15 Gänge sind deshalb „nicht entscheidbar“.
- Figurgröße in Räumen habe ich für die Tempo-Rechnung mit etwa 1 angenommen (Raum-„tiefe“ 0,8 bis 0,95 ändert die Verhältnisse nicht, weil Tempo und Schritt gleich skalieren).
- Die Wahl von `--ruhig`/`--dunkel` ist meine Regel (Messwert plus Motiv), keine Vorgabe aus dem Projekt.
- Die 35 Hintergründe außerhalb der Raumdaten habe ich gemessen, aber nicht bewertet; ob Skripte sie laden, ist nicht geprüft.
- Kontaktschatten unter Figuren: im Code nicht gefunden, nicht bewiesen, dass es keinen gibt.
- godot-ai nicht ausprobiert.

### Bitte selbst im Editor ansehen (in dieser Reihenfolge)

1. **Treppenhaus:** Max die Treppe hoch und runter laufen lassen. Passen die Tritte zu den Stufen oder gleitet er?
2. **Welt 3 nach dem Hexenschuss:** einen langen Weg auf der Unterstadt-Straße. Rutscht der vordere Fuß in der zweiten Hälfte des Zyklus sichtbar zurück?
3. **Prolog, Wohnzimmer:** eine Zeile mit `talk_hand` (zum Beispiel `P0_WOHN_MAX_0002`). Pumpt der Pulli zwischen den Posen?
4. **Wohnzimmer und Dachboden im Prolog:** Wirken sie als Standbild? Danach Taverne zum Vergleich.
5. **Schmied, Oma (Dachboden im Finale), Zeldina im Finale:** je ein Gang quer durch den Raum.
6. **Spukhaus-Halle und Empfang:** stehender Nebel, kahle Wand.
7. **Büro 50:** einmal ganz durchscrollen, flimmert das Punktraster der Wände?
8. **Sphinx und Werkstatt:** Stehen die Figuren auf dem einfarbigen Boden „in der Luft“ (Kontaktschatten)?

### Was ich als Nächstes tun würde

1. Zwei Zeilen `pixel/gehen_vorn` und `pixel/gehen_hinten` in `grafik-werkzeuge.json` nachtragen, bevor jemand `schritt.py` der Spiele-Basis ohne `--pruefen` startet.
2. Treppe: Präfix im Beinfaktor berücksichtigen und Tritt auf Stufe abstimmen (nach Punkt 1 der Ansehliste).
3. Die zehn billigen Lebens-Effekte aus Aufgabe 3.
4. `animation_pruefen.py`: Fußprüfung auf Kanten in Weltlage, Boxprüfung auf Standbasis umstellen; dann fallen von 452 Befundzeilen voraussichtlich über 400 weg, und die Liste wird lesbar.
5. `--licht`, Normal-Maps und godot-ai-Tests nicht weiterverfolgen.
