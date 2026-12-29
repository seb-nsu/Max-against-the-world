# Neue Werkzeuge der Spiele-Basis: Bewertung für Max (29.12.2026)

Geprüft am Code der Basis (Stand 29.12.2026) und, wo angegeben, durch einen Lauf auf diesem Rechner (Windows,
Godot 4.7.2). Die Vorbewertung aus dem Auftrag ist bei jedem Werkzeug gegengeprüft. „Aufwand“ heißt: Zeit für den
Einbau in Max, geschätzt.

## Übersicht

| Werkzeug | Urteil | Grund | Aufwand |
| --- | --- | --- | --- |
| `grafik/animation_pruefen.py` | **übernehmen** (eingebaut als `tools/animation_pruefen.py`) | prüft Box-Sprünge, Schleifen-Naht, Fußrutschen gegen `schritt_px`, halbtransparente Pixel, Einzelpixel und Farbanzahl. Max hatte dafür nur Teile (`schritt.py --pruefen`, `lauf_rig/beine_pruefen.py`). Auf beiden Katzen gelaufen, Ergebnis unten | erledigt, 1 h |
| Art-Bible-Vorlage, Abschnitt 10 (Bildbewertung) | **übernehmen** | drei Szenen unten bewertet | erledigt, 1 h |
| `pruefen/bildschirm_vergleich.gd` | passt nicht | ist die verallgemeinerte Fassung von Max' eigenem `game/tests/bildschirm_vergleich.gd`. Max fotografiert alle Räume aller Abschnitte nach ihrer Ankunftsszene, die Basis nur eine feste Liste. Neu wären Masken und `--nur`, aber Max braucht beides heute nicht (Toleranz reicht, die Referenzen sind stabil). Findet nichts Neues | – |
| `pruefen/referenzen.yml` | passt nicht | Max hat `.github/workflows/referenzen.yml` schon (Vorbild der Basis) | – |
| `pruefen/spieltests.py` | passt nicht | erwartet die C#-Bausteine (`Spieltest.Register`). Max hat `tools/godot_tests.py` mit drei Gruppen, die die CI nutzt | – |
| `pruefen/leistung.py` | später | misst Zeit der Grafikkarte, braucht aber `Leistungsmessung.cs` oder dieselben Schalter in GDScript. Lohnt sich, sobald Max einen Leistungsbefund hat. Heute misst niemand die GPU-Zeit von Max (siehe Bildbewertung, Kategorie Leistung) | 0,5 bis 1 Tag (Schalter in GDScript nachbauen) |
| `pruefen/telemetrie_auswertung.py`, `pruefen/pruefpaket.py` | passt nicht | stammen aus Max; die Fassungen in `tools/` sind umfangreicher (367 bzw. 693 Zeilen gegen 193 bzw. 237) | – |
| `grafik/anim_vergleich.py` | später | vergleicht Animationen zweier Git-Stände ohne Auschecken, mit GIF in Spieltempo. Hätte bei der Katzen-Probe geholfen; eine Kopie liegt schon in `docs/review/2026-12-23/werkzeuge/` | 15 min (nach `tools/` kopieren, Pfade) |
| `grafik/bild_bericht.py` | später | Messwerte für neue Hintergründe. Erst bei neuen Räumen | 15 min |
| übrige `grafik/*` (schritt, pixelieren, figur, stimmigkeit, stimmung, angleichen, karo_weg, sheet_verschieben, gif_umzeichnen, gang_skelett, lauf-rig, umfaerben) | passt nicht | stammen aus Max und sind hier schon vorhanden; Abweichungen sind Max-eigene Zusätze | – |
| `bausteine/gdscript/*` (Einstellungen, Barrierefreiheit, Spielstand, Errungenschaften, Gamepad-Zeiger, Klang, Telemetrie) | passt nicht | aus Max verallgemeinert; Max hat die Urfassungen (`game/skripte/`) | – |
| `bausteine/dotnet/*`, `Leistungsmessung.cs`, PS1-Look | passt nicht | C#, Max ist GDScript | – |
| die drei Shader (Kaustik, Regenringe, beschlagene Scheibe) | passt nicht | 3D-Shader (`spatial`), Max ist 2D mit gemaltem Licht | – |
| `wissen/3d-grafik-licht.md` | passt nicht | 3D | – |
| Normal Maps (`wissen/pixel-animation-licht.md`, V7) | passt nicht | erst, wenn es bewegtes Licht gibt; Max hat gemaltes Licht | – |
| pixelfx-godot (V8) | passt nicht | siehe Abschnitt Effekte | – |
| `steam/steam_bilder.py` | später | vor dem Hochladen der Steam-Grafiken (`docs/steam-seite.md`) | 10 min |
| `sprachen/` (Sprachprüfung, Übersetzungen, CJK-Schrift) | später | Max hat eigene Prüfungen (`en_eintragen.py`, `docs/audio/sprachpruefung-prompt.md`); vor einer weiteren Sprache ansehen | offen |
| `plugins/gamedev-godot`, `vorlagen/dokumente` | – | global eingebunden bzw. Vorlagen, nichts einzubauen | – |

Eigenes Werkzeug aus diesem Auftrag: `tools/mutanten.py` (Mutationsprobe, siehe unten) und
`tools/nacharbeit/katzen_gang_probe.py` (Katzen-Probe).

## animation_pruefen auf Kater Pixel und Minka

Gang `walk`, Fußprüfung gegen `schritt_px`. „PR 184“ ist der offene Stand mit der Nacharbeit an beiden Gängen.

| Stand | Bilder | Befunde |
| --- | --- | --- |
| Pixel, main | 8, schritt_px 24 | keine; Fußweg je Bild 3 px, aber zwei Ausreißer (25,5 und −43,5), die das Werkzeug als Fußwechsel wertet |
| Pixel, PR 184 | 12, schritt_px 42 | Fuß rutscht 1,5 px in Bild 2→3 und 3→4 |
| Minka, main | 12, schritt_px 12 | Fuß rutscht in 6 von 12 Wechseln um 1 bis 1,5 px (bekannt: Pfoten wandern kaum) |
| Minka, PR 184 | 8, schritt_px 52 | Box springt in Bild 3→4 um 8 px (Schwanz), Fuß rutscht in 3 Wechseln um 1,5 px |
| Probe Pixel Schritt 24 und 32 | 12 | keine |
| Probe Pixel Trab 32 | 12 | Fuß rutscht in 4 Wechseln um 1,3 px: Der gemessene Weg liegt bei etwa 0,8 des Sollwegs. Beim Einbau `schritt_px` mit `tools/schritt.py` messen statt rechnen |
| Probe Minka Schritt 32 | 12 | Fuß rutscht in 2 Wechseln um 1,2 px |
| Probe Minka Schritt 40 | 12 | keine |
| Probe Minka Trab 40 | 12 | Fuß rutscht in 2 Wechseln um 1,3 px |

Alle Stände: halbtransparente Pixel 0, Farben 6 bis 12. Einzelpixel 3 bis 9,5 % (nur Hinweis; gemalte Figuren liegen
oft darüber).

## Bildschirmvergleich

Die Basis-Datei ist aus Max verallgemeinert (Kopfkommentar dort). Inhaltlich gegenübergestellt:

| | Max `game/tests/bildschirm_vergleich.gd` | Basis `pruefen/bildschirm_vergleich.gd` |
| --- | --- | --- |
| was fotografiert wird | jeder Raum aller sechs Abschnitte, nach der Ankunftsszene, Spielstand frisch | Szenen aus einer JSON-Liste |
| Toleranz | Kanal > 24, höchstens 0,5 % | gleich, je Liste einstellbar |
| Masken, `--nur`, fester Zufall | nein | ja |
| Übersichtsbild | je Abschnitt | eines |

Ergebnis: findet in Max nichts, was die eigene Prüfung nicht findet. Nicht übernommen. Nicht ausgeführt: Referenzen
gelten nur unter Linux, ein Lauf unter Windows hätte nur Treiberunterschiede gezeigt.

## Effekte: reicht `game/skripte/effekte.gd`?

`CQEffekte` bündelt Wackeln (mit Abschalter), Flackern, Farbenblind-Hilfe, Rauchwolke und Bildfolgen. Im Spiel gibt es
keine Partikel (`GPUParticles2D`/`CPUParticles2D`: 0 Stellen außerhalb der Add-ons); Einschläge, Explosionen und
Zauber sind gemalte Bildfolgen. Keine Szene gefunden, die mehr bräuchte. pixelfx-godot wird nicht vorgeschlagen.

## Bildbewertung (Art-Bible, Abschnitt 10)

Bilder: Referenzbilder des Screenshot-Tests (`tests/bildschirm/referenz/`), aufgenommen am 24.12.2026 in der CI unter
Linux aus dem laufenden Spiel, ohne Oberfläche. 0 = Platzhalter oder kein Beleg, 1 = einfach, 2 = gut, 3 = Vorzeigestück.

### Wohnzimmer (Prolog, erster Raum)

| Kategorie | Zahl | Begründung |
| --- | --- | --- |
| Stil | 3 | Tapete, Sofa, Röhrenfernseher und Teppich erzählen Ort und Zeit über Form und Material |
| Hauptfigur | 2 | Max am Umriss klar, hebt sich durch das Blau ab |
| Gegner und Hindernisse (Gegenstück: Rätselhürden) | 2 | Tür, Fernseher und Tisch als Stationen lesbar |
| Belohnung und Bedienbares | 2 | Zeitung und Tisch fallen auf; Rückmeldung nicht im Standbild prüfbar |
| Umgebung | 3 | Vorder-, Mittel- und Hintergrund mit Durchblick ins Treppenhaus |
| Material und Textur | 3 | ein Raster, abgenutzte Oberflächen |
| Licht und Bild | 2 | Lampe und Lichtfleck setzen die Richtung; Max selbst ist flach beleuchtet und steht im Lichtfleck ohne Aufhellung |
| Effekte und Bewegung | – | im Standbild nicht bewertbar |
| Oberfläche | 0 | kein Bild mit Oberfläche |
| Leistung | 0 | nicht gemessen |

### Dorfplatz (Welt 1)

| Kategorie | Zahl | Begründung |
| --- | --- | --- |
| Stil | 3 | Fachwerk, Hügel und Schilder tragen das Fantasy-Thema |
| Hauptfigur | 2 | Max und Pixel am Umriss erkennbar |
| Gegner und Hindernisse | 2 | die Figur mit dem Zauberhut ist klar abgesetzt |
| Belohnung und Bedienbares | 2 | Schilder, Türen, Stall als Ziele lesbar |
| Umgebung | 3 | drei Ebenen, Weg führt in die Tiefe |
| Material und Textur | 3 | Pflaster, Holz und Putz mit Abnutzung |
| Licht und Bild | 2 | klares Tageslicht, Schatten der Figuren fehlen auf dem Pflaster |
| Effekte und Bewegung | – | nicht bewertbar |
| Oberfläche | 0 | kein Bild mit Oberfläche |
| Leistung | 0 | nicht gemessen |

### Supermarkt (Finale)

| Kategorie | Zahl | Begründung |
| --- | --- | --- |
| Stil | 3 | Nacht, Leuchtschild und offene Tür geben dem Schluss eine eigene Stimmung |
| Hauptfigur | 2 | Max und Pixel erkennbar |
| Gegner und Hindernisse | 2 | Eingang als Ziel eindeutig |
| Belohnung und Bedienbares | 2 | Wagen, Blumen, Räder als Gegenstände lesbar |
| Umgebung | 2 | Fassade füllt die Breite, links und oben wenig Tiefe |
| Material und Textur | 2 | sauber, die Fassadenflächen sind recht glatt |
| Licht und Bild | 1 | warmes Licht aus Tür und Laterne, aber Max und Pixel sind kühl und flach beleuchtet und wirken aufgeklebt |
| Effekte und Bewegung | – | nicht bewertbar |
| Oberfläche | 0 | kein Bild mit Oberfläche |
| Leistung | 0 | nicht gemessen |

### Vorschläge (alles unter 2, noch nicht geändert)

1. **Oberfläche (alle drei, 0):** je Szene ein Bild mit Inventar, Sprechblase und großer Schrift aufnehmen
   (`game/tests/bildschirmfoto_menues.gd` als Ausgangspunkt) und dann bewerten.
2. **Leistung (alle drei, 0):** Bildzeit und GPU-Zeit auf dem Zielrechner messen. Max hat dafür kein Werkzeug;
   `pruefen/leistung.py` bräuchte die Schalter `--spieltest=leistung` in GDScript (siehe Tabelle, „später“).
   Durchfaller-Regel „nach großem Umbau nicht gemessen“ trifft streng genommen zu.
3. **Licht im Supermarkt (1):** Figuren im warmen Licht von Tür und Laterne leicht einfärben, zum Beispiel mit einer
   Raumfarbe je Szene (`tools/raumfarben.py` gibt es schon). Gilt abgeschwächt auch für den Lichtfleck im Wohnzimmer.

Bestanden ist nach der Vorlage keine der drei Szenen, weil Oberfläche und Leistung keinen Beleg haben. Ohne diese
beiden Kategorien bestünden Wohnzimmer und Dorfplatz.

## Mutationsprobe: taugen die Tests etwas?

`tools/mutanten.py` schaltet je Regel kaputten Code ein, lässt den zuständigen Test laufen und schreibt die Datei
danach zurück. Ergebnis am 29.12.2026 (GdUnit4, `godot_tests.py --nur einheit`):

| Mutant | Regel | vorher | nachher |
| --- | --- | --- | --- |
| M1 | Spielstand aus neuerer Version wird nicht geladen | gefangen | gefangen |
| M2 | Rede-Ringen: nie hinter Linie eins | gefangen | gefangen |
| M3 | Beinfaktor bleibt zwischen BEINE_MIN und BEINE_MAX | **übersehen** | gefangen (neuer Test `game/tests/einheit/bein_faktor_test.gd`) |

Der Beinfaktor sorgt dafür, dass die Füße beim Gehen nicht rutschen. Keine Prüfung hat ihn geschützt.

## Rückmeldung an die Basis

Siehe PR-Text; die Basis ist nicht geändert.
