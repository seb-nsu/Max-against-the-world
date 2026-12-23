# Nachprüfung der kritischen und wichtigen Funde (Hauptprüfer, 23.12.2026)

Stand `main` f5429588. Jeder Fund unten ist nach den Notizen der Teilprüfer noch einmal selbst im Spiel nachgestellt (Fernsteuerung, echte Klicks und Tasten, kein Testmodus), wo nicht anders vermerkt. Lauf `/home/user/lauf/ich` (nicht im Repo), Belege in `belege/nachpruefung/`.

| Fund | Ergebnis | Wie nachgestellt |
|---|---|---|
| R6-W4-101 Bonusrunde | bestätigt, kritisch | Stand nach R2, Gerd, Option 0010: abgewiesen. Danach den Klickweg R3, R4, R11a auf diesem Stand gespielt (`Z.geloest` für alle drei wahr, Zeitschrift da): Option 0010 fehlt, nur 0310, 0360, 0400. `ich_r9_option_fehlt.png` |
| R6-W4-102 Autospeicher | bestätigt | Im selben Lauf neun Senderwechsel und R3, R4, R5a, R11a: kein einziges „GESPEICHERT“ im Protokoll. Code: `welt_4.gd` setzt vor jedem `goto_room` `herkunft_raum = ""`, `cq_raum.gd` Z. 319–322 speichert nur sonst. In `welt_4.gd` steht kein Aufruf von `autospeichern()` |
| R6-W4-103 / R6-FI-03 Laden bei offener Auswahl | bestätigt | F6 in der Küche, Stand Glücksrad geladen, Senderliste offen, F9: „GELADEN Platz 13“, Raum Küche, Senderliste bleibt offen. `n103_laden_bei_auswahl.png` |
| R6-W4-104 Laufflächen im Spielstand | bestätigt | Kopie eines Stands mit schmalerer Fläche der Küche geladen: `get_navigation_path` endet bei x 632, Max bleibt dort stehen. Der Stand trägt die Flächen aller 55 Räume |
| R6-W4-105 Tanzknopf | bestätigt | Knopf „Ohne Rhythmus spielen“ geklickt: zählt als Schritt (`W4_FRIE_MAX_0280`), `ohne_rhythmus` bleibt falsch |
| R6-W4-106, 107, 109 | bestätigt | `w4_kueche_gast_kaese_friedhof.png`; Käse 15 × 12 px zwischen Topf und Hand, Topf gibt Ersatzzeile |
| R6-W4-108 Abführung | bestätigt | Film in Lesetempo, `w4_abfuehrung_hyaene_alle_5s.png`: rund 30 s rechts beim Erzähler, davon etwa 15 s ohne Text und ohne Bewegung |
| R6-W4-110, 111, 112 | bestätigt | `w4_savanne_nashorn_quizauswahl.png`; Klickflächen Löwe 35 px, Nashorn 39 px breit |
| R6-W4-113, 204, 214 Pfote | bestätigt | Pfote nach R2: `HINT_PIX_0190` (Geier). Nach R9 und nach R13: `HINT_PIX_9990` „Nichts mehr offen“. Goldene Fernbedienung benutzen: `STUD_MAX_0460`, dann `FINALE = true` |
| R6-W4-201 Bild-in-Bild | bestätigt | Esc, Rechtsklick, Klick daneben, Pfote, F5: Lage bleibt `ueberlagerung:genre_tuer`, kein Knopf sichtbar |
| R6-W4-202, 206, 207, 211 | bestätigt | `w4_keller_werbespot_empfang.png`; Klick auf die offene Tür: `KELL_MAX_0200` |
| R6-W4-203 Taste Stumm | Größe bestätigt (10 × 10 px), Auffindbarkeit nicht neu gespielt | `objekte` |
| R6-W4-205 | bestätigt | Vor der Sonnenbrille offen R7, R8, R11b; danach nur R11b |
| R6-W4-208 | bestätigt | „Comic-Panels“ gewinnt an 7 von 36 Probestellen |
| R6-W4-209 | bestätigt (Lage) | Hotspot „Einzelbild 1“ x 4–30, y 20–46 liegt auf dem Porträt |
| R6-W4-210 | bestätigt | Bettlaken auf Pixel im Raum: Ersatzzeile |
| R6-W4-212, 213 | bestätigt | `w4_genretuer_wache_studio_tanz.png` |
| R6-W4-215 | nicht neu gespielt | Einschätzung des Teilprüfers, Belege in `w4b.md` |
| R6-FI-01 Hauptmenü beendet das Spiel | bestätigt, kritisch | Nach der letzten Zeile des Abspanns endet Godot; `godot.log`: „Unknown display driver 'X11', aborting.“ Direkt: `godot --display-driver X11` bricht ab. Windows nicht gestartet; Godot 4.7-Quelle: `DisplayServerWindows::get_name()` gibt „Windows“, angemeldet ist der Treiber als „windows“, `main.cpp` vergleicht genau |
| R6-FI-02 F6 bei Omas Geschichte | bestätigt, kritisch | F6 während `WOHN_MAX_0180`: „ZUSTAND FI_MUTTER_DA“ und „GESPEICHERT Platz 13“ im selben Augenblick. Nach F9: Oma reagiert nicht, Opa eine Zeile, Mutter Ersatzzeile; der Supermarkt hängt nur an `finale.gd` Z. 1197 |
| R6-FI-04 | bestätigt | F6 bei offenem Fragenmenü, Neustart, „Fortsetzen“: Max frei, kein Menü, keine offenen Schritte, Opa im normalen Gespräch |
| R6-FI-05 | bestätigt | Zweiter Klick auf die Tür während `SUPM_NAR_0090`: `SUPM_MAX_0080` läuft ein zweites Mal an |
| R6-FI-06, 07, 10, 11 | bestätigt | `fi_abspann_alle_6s.png`: rund 36 s Foto 5 ohne Liedzeile; Schlusszeile mit Max vor der Tür und Bedienleiste; deutsche Unterschriften im Foto, keine `_en`-Fassungen der Abspann-Fotos; Wohnzimmer-Szene 187 s, Abspann 121 s ohne Eingabe (Lesetempo) |
| R6-FI-08 | bestätigt | Max 189 px hoch, Türöffnung 143 px. `fi_supermarkt_dachboden.png` |
| R6-FI-09, 12 | bestätigt | `fi_wohnzimmer_szene_alle_8s.png`: Toadis Einblendung über Text und Figuren; Mutter steht in Max |
| R6-FI-13 | teilweise | Max steht bei der Kanalwahl vor der Maschine; Zeldina und Roboter in diesem Stand nicht dabei |
| R6-FI-14, 15 | bestätigt | Zeldina im Wohnzimmer: Gespräch aus Welt 1 („Was willst du mit dem Turm?“). Während des Geburtstags auf den Dachboden: Opa und Zeldina stehen auch dort, Opa mit dem Gespräch aus dem Prolog. Die zweite Auflösung selbst nicht neu gespielt |
| R6-FI-16 | bestätigt (Code) | `finale.gd` Z. 995–997 und 1196: Speichern vor dem Wechsel, danach `herkunft_raum = ""` |
| R6-TX-01 | bestätigt (Text) | `FI_AUFL_MAX_0295`, danach `MAX_0300`, `PIX_0310`; keine Zeile von Opa dazu |
| R6-TX-02 | bestätigt | „Schnitt. Supermarkt-Eingang …“, „Foto 1: … Unterschrift: …“ stehen so im Bild |
| R6-PR-201 Atmende Nebenfiguren zu dunkel | bestätigt, gilt für `main` | Foto aus dem Durchspiel im Empfang (`ich/fotos/n211_empfang.png`): Sicherheitsmann und Empfangsdame haben 0 Bildpunkte in den Farben ihres Blatts, 105 und 22 in der quadrierten Farbe (je Kanal c²/255); Max im selben Foto 1313 in Blattfarbe. Im Wohnzimmer des Finales Max, Opa, Zeldina in Blattfarbe (Opa und Max atmen nicht). `atem_schnitt.gdshader`: `COLOR = farbe * COLOR;`. `belege/nachpruefung/atem_shader_sicherheitsmann_blatt_gegen_spiel.png` |
| R6-AN-304 Naht beim Atmen | bestätigt | Stand im Empfang geladen, Tempo 1, acht Fotos im Abstand von 0,4 s: In zwei davon geht eine helle Zeile quer durch die Brust des Sicherheitsmanns. `belege/nachpruefung/atem_naht_sicherheitsmann_vier_fotos.png` |
| R6-PR-302 Hermes in PR 168 | bestätigt (nachgezählt, nicht gespielt) | Zellen 23 bis 25 von `hermes.png`: auf `main` 6622, 6520, 5851 deckende Bildpunkte, in `pr/168` (96a0fb7d) 0, 0, 0; `hermes.json` dort weiter `reden_pose_ein` mit `von: 23`, 3 Bilder, Folge 0,0,1,1,1,2 zu 120 ms |
| R6-PR-401, 402, 404, R6-PR-306, R6-AN-202 | an den Belegen angesehen | `belege/prd/pulli_stand_gegen_geste_pr158_pr160.png`, `haende_gesicht_pr158.png`, `gegenstaende_pr158_pr159_pr160.png`, `belege/prc/max__aufheben_pr170_blatt.png`, `belege/an2/max_kaesemann__gehen_vorn_blatt.png`: die Beschreibungen der Teilprüfer treffen zu |
