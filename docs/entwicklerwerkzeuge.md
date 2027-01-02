# Entwicklerwerkzeuge: was läuft wo

Stand 5. Dezember 2026. Godot-Version des Projekts: **4.7.2** (`game/project.godot`, CI `GODOT_VERSION`).

Grundsatz: Läuft Sebastians PC, wird dort gearbeitet, sonst in der Cloud. Deshalb gibt es jedes Werkzeug ohne Oberfläche in beiden Umgebungen mit demselben Aufruf. Addons liegen im Repo und brauchen keine Installation.

| Werkzeug | Wofür | Cloud | Windows-PC | Stand |
| --- | --- | --- | --- | --- |
| gdtoolkit 4.8.0 (`gdlint`, `gdformat`) | GDScript-Stil prüfen | `bash tools/einrichten.sh` | `tools\einrichten.ps1` | eingebaut, nur Bericht |
| GdUnit4 6.2.3 (Addon) | Einheitstests unter `game/tests/einheit/` | ja, kopflos | ja, im Editor (Reiter „GdUnit“) oder Kommandozeile | eingebaut, ein Beispieltest |
| Aseprite Wizard 9.8.0 (Addon) | `.aseprite` direkt als Animationen importieren | nein (kein Aseprite unter Linux) | ja, braucht den Aseprite-Pfad | eingebaut, noch nicht eingestellt |
| aseprite-mcp | Claude arbeitet in Sebastians Aseprite | nein | ja, global in Spiele-Basis eingerichtet | kein Projekteintrag nötig |
| godot-ai 4.5.3 (Addon) | Claude steuert den Godot-Editor über den globalen MCP-Server `godot-ai` | nein (Addon schaltet sich kopflos ab) | ja, Plugin aktiv, Server global in Spiele-Basis | eingebaut (4.12.), seit 9.12. 4.5.3, nicht im Export |
| ACE-Step 1.5 (über ComfyUI) | Musik lokal erzeugen (`game/audio/musik/<id>.ogg`) | nein (braucht die Grafikkarte) | ja, global in Spiele-Basis: `werkzeuge\skripte\ace_step.py` | eingerichtet 5.12.; seit 6.12. Entwürfe für alle Musik, Jingles und Geräusche im Spiel (`tools/ton_ace_step.py`), Lizenz offen |

## Einrichten

**Cloud oder Linux** (mehrfach aufrufbar, dauert etwa eine Minute):

```bash
bash tools/einrichten.sh
```

Installiert die Python-Pakete der Prüfskripte und gdtoolkit (`tools/anforderungen-entwicklung.txt`), lädt Godot 4.7.2 nach `~/.local/bin/godot`, falls keines da ist, und macht den ersten Import.

**Windows-PC** (PowerShell im Repo-Klon):

```powershell
powershell -ExecutionPolicy Bypass -File tools\einrichten.ps1
```

Installiert dieselben Python-Pakete und setzt `GODOT_BIN` dauerhaft für den Benutzer. Standard ist `E:\Claude\Spiele-Basis\werkzeuge\godot\4.7.2-stable\Godot_v4.7.2-stable_win64_console.exe` (Version in `.godot-version`); ein anderes Godot mit `-GodotPfad`. Die `_console.exe` nehmen, sonst fehlt die Ausgabe der Tests.

## Benutzen

```bash
python3 tools/gd_pruefen.py           # gdlint: neue Funde gegenüber der Grundlinie, gdformat nur --check
python3 tools/gd_pruefen.py --streng  # bricht bei neuen Funden ab
python3 tools/gd_pruefen.py --basis   # Grundlinie tools/gd_pruefen_basis.json neu schreiben
python3 tools/einheitstests.py        # alle GdUnit4-Tests, Rückgabe 1 bei einem Fehler
python3 tools/godot_tests.py          # alle Godot-Tests wie in der CI (Abschnitt „Tests: was läuft wo“)
```

- `tools/alles_pruefen.py` und die CI (Job „dokumente“) rufen `gd_pruefen.py --streng` als Pflichtschritt auf. Bricht bei neuen gdlint-Funden, bei einer neu unlesbaren Datei oder bei einer Datei ab, die gdformat umformatieren würde.
- Die Regeln stehen in `gdlintrc` im Repo-Wurzelverzeichnis. Abweichend vom Standard sind Zeilen bis 120 Zeichen erlaubt. Popochiu-Namen mit Großbuchstaben (`I.Thunfischdose`, `get_Thunfischdose`) gelten als gültig. Reihenfolge der Definitionen, Zahl der `return` und der öffentlichen Methoden werden nicht geprüft.
- Stand beim Einbau: 386 Funde in 1305 Dateien, davon 208 lange Zeilen und 105 Leerzeichen am Zeilenende. Sechs Dateien kann gdtoolkit nicht lesen, obwohl Godot sie versteht (zum Beispiel `set.bind(…)`, einzeilige Lambdas). Sie stehen in der Grundlinie.
- **`gdformat` ist einmal über den ganzen Code gelaufen** (Stand 5. Dezember 2026, nach dem Merge der offenen Zweige, eigener PR): 738 Dateien umformatiert. Seitdem gilt der Code als formatiert; `gd_pruefen.py --streng` schlägt fehl, wenn eine Datei wieder abweicht. Die Grundlinie wurde danach neu geschrieben (180 Funde, 7 nicht lesbar). Durch das Umformatieren waren `skripte/welt_2.gd` (3078 Zeilen) und `skripte/welt_4.gd` (2613) über die damalige Zeilengrenze von 2500 gewachsen. Sebastian hat am 5. Dezember 2026 die Grenze auf 3500 angehoben statt die Dateien aufzuteilen (`max-file-lines` in `gdlintrc`); `skripte/welt_3.gd` (3912 Zeilen) liegt auch darüber und bleibt in der Grundlinie.
- Neue Einheitstests: `game/tests/einheit/<name>_test.gd` mit `extends GdUnitTestSuite`, Vorbild `hebel_test.gd`. Gut geeignet sind Regel-Klassen ohne Oberfläche (`skripte/minispiele/*.gd`, `CQSaveLoad`). Stand 5.12.: `hebel_test`, `rede_ringen_test`, `testbild_balken_test`, `zombie_tanz_test` (je eine Minispiel-Regelklasse) sowie `spielstand_datei_test` und `spielstand_umwandlung_test` (sicheres Schreiben, Versionen, Schalter-Präfixe, Auflösung, Vektoren). Die bestehenden Durchlauf-Tests (`tests/*_anspiel.gd`, `prolog_durchlauf.gd`) bleiben, wie sie sind.

- `tools/nacharbeit/g1_quellen.py`: Gemini-Chat-GIFs (GIF-Überarbeitung, Block 1) auf Figurenzellen einpassen, wahlweise mit Stand- oder GIF-Palette; Einbau in `stufe_c_gifs1.py`.
- `tools/nacharbeit/gemini_einpassen.py`: Gemini-Posen (Magenta-Hintergrund) auf eine Figurenzelle einpassen (Freistellen, Spalten, Maßstab, Palette); Aufträge für Welt 3/4/Finale in `stufe_c_w34_quellen.py`.
- `game/tests/einheit/demo_test.gd`: Demo-Ende (Feature `cq_demo`, Wunschlisten-Seite nach dem Übergang zu Zwischenspiel 1).

## Tests: was läuft wo

Stand 5. Dezember 2026. Jede Liste steht nur einmal im Repo; Workflows und PC rufen dieselben Skripte auf.

| Was | Skript (eine Liste) | Lokal (PC oder Cloud) | GitHub Actions | Dauer |
| --- | --- | --- | --- | --- |
| Dokument-Prüfungen (Tabellen, erzeugte Dateien, Gesten, Stimmen, Raumfarben, KI-Protokoll, gdtoolkit streng) | `tools/alles_pruefen.py` | vor jedem Commit | Pflicht-Check `dokumente` | ~1 min |
| Godot-Tests: Regeln, GdUnit4, Prolog im Testmodus, Telemetrie | `tools/godot_tests.py schnell` | nach Änderungen an Skripten | Job `godot-tests (schnell)` | ~5 min |
| Godot-Tests: Welt 2–4, Finale, Hilfe-Pfote, Ansehen, Menüs, Minispiele, Ton, Schalter, Speichern | `tools/godot_tests.py welten` | dto. | Job `godot-tests (welten)` | ~6 min |
| Prolog ohne Testmodus (echte Sprechblasen, Wege) | `tools/godot_tests.py echt` | bei Änderungen am Ablauf | Job `godot-tests (echt)` | ~9 min |
| Screenshot-Vergleich aller Räume | `game/tests/bildschirm_vergleich.gd` | nur Linux (`xvfb-run`) | Pflicht-Check `bildschirm` | ~4 min |
| Klick-Durchspieltest (echte Klicks, je Abschnitt ein Job) | `tools/klick_durchspiel.py` | `--proben` für Ladeproben, `--leerlauf` listet stumme Strecken in Szenen (länger als 2,5 s, mit Raum und Zeilen) | `durchspielen.yml`: nachts, von Hand, bei PRs an den Klickwegen | ~10 min (längster Abschnitt; Abschnitte: prolog, welt-1 bis welt-4, finale) |
| Animationen prüfen (Naht, Box-Sprünge, Fußrutschen gegen `schritt_px`, Halbtransparenz, Farben) | `tools/animation_pruefen.py --figur pixel --animation walk` (Kopie aus der Spiele-Basis, 29.12.) | bei neuen oder geänderten Animationen | nein (meldet bei vielen alten Gängen Befunde) | Sekunden |
| Fremde Sprite-Prüfungen (sprite-check, spriteproof) und Prüfbogen mit rot markierten Änderungen | `tools/sprite_pruefung.py --figur waldemar --animation musical --bogen out/` | bei neuen oder geänderten Animationen, Bogen ansehen; Node.js ab 20 für spriteproof | nein (nur Hinweise) | Sekunden je Figur, alle Figuren ~1 min |
| Mutationsprobe: schlagen die Tests bei kaputtem Code an? | `tools/mutanten.py` | nach neuen Regeln oder Tests | nein | ~1 min |
| Einzelne GdUnit4-Tests | `tools/einheitstests.py res://tests/einheit/…` | beim Schreiben neuer Tests | in `schnell` enthalten | Sekunden |

- Der Pflicht-Check `godot` ist nur noch ein Sammelpunkt: Er wird grün, wenn alle drei Gruppen grün sind oder der PR nur Doku ändert. Die drei Gruppen laufen nebeneinander, dadurch braucht `pruefen.yml` etwa 10 statt 19 Minuten.
- Neue Godot-Tests unter `game/tests/<name>.gd` in `TESTS` von `tools/godot_tests.py` eintragen (Gruppe, Höchstdauer). Workflows müssen dafür nicht angefasst werden; `testbuild.yml` fährt `schnell` und `welten` vor dem Export.
- Neue Abschnitte des Klick-Durchspieltests in `ABSCHNITTE` von `tools/klick_durchspiel.py` eintragen und den Endstand mit `--anfang-sichern` nach `game/tests/klickwege/anfang/` legen; die Matrix in `durchspielen.yml` liest die Liste selbst (`--liste`).
- Nach einem Fehler nur den betroffenen Test wiederholen: `python3 tools/godot_tests.py --nur <name>` (der Läufer nennt den Befehl). Die ganze Ausgabe liegt unter `<temp>/cq-godot-tests/<name>.log`.
- Godot wird überall gleich gefunden (`tools/pfade.py`: `GODOT_BIN`, Suchpfad, `~/.local/bin/godot`).
- Lange Läufe (alle Gruppen, Klick-Durchspieltest mit `--proben`) laufen bevorzugt auf dem PC oder in GitHub Actions, nicht in einer Cloud-Sitzung.

## Was die Animationsprüfungen finden und was nicht (29.12.2026)

Gemessen an der Bild-für-Bild-Prüfung vom 24.12. (main f5429588), nur Bewegungen, bei denen sich mehr als der Mund bewegt: 63 mit
Fehlern der Stufe A oder B, 27 ohne Befund.

| Prüfung | mit Fehler gemeldet | ohne Befund gemeldet | Urteil |
| --- | --- | --- | --- |
| sprite-check und spriteproof, die sechs Prüfungen aus `KERN` in `sprite_pruefung.py` | 27 von 63 | 6 von 27 | übernommen, als Hinweis |
| davon: abgeschnittene Teile am Zellrand | 11 von 17 bekannten | | der nützlichste Teil |
| Bildvergleich als Zahl (geänderte Fläche über 35 %) | 53 von 63 | 23 von 27 | trennt nicht: Jede große Bewegung schlägt an |
| Bildvergleich als Bild (rot markiert) | | | übernommen im Prüfbogen: Wechselt der Malstil, ist auch der ruhige Körper rot |
| Vergleich mit dem Stand (Löcher, Farben, Hautflecken, Umriss) | 63 von 63 | 24 von 27 | verworfen, meldet fast jede Geste |
| Hand-Erkenner deepghs/anime_hand_detection | | | verworfen: Bei acht Proben fehlten Hände in Handschuhen, grüne und erhobene Hände |

Die Zahlen wurden vor dem Weglassen des unteren Zellrands gemessen (Füße stehen dort bei Max mit Absicht). Falsche Hände, ein
dritter Arm und schwebende Gegenstände erkennt keine Prüfung.

**SpriteQA** (Paket von Sebastian, 29.12.): Der Prüfkern braucht je Figur eigene Farben oder Masken für linke und rechte Hand.
Unsere Hände haben dieselben Farben wie das Gesicht (bei 76 von 87 Figuren mit Hautton zu über 95 %), und getrennte Ebenen gibt es
nicht. Ohne Marker meldeten seine Pixel- und Farbregeln 3 von 63 Bewegungen mit Fehler. Der Prüfkern ist deshalb nicht übernommen. Die
Regel „jeden Arm einzeln durch alle Bilder verfolgen“ aus dem Prüfauftrag ist übernommen: Sie fand beim ersten Versuch an sechs Redegesten den Fächer der
Touristin, der ohne Übergabe die Hand wechselt, und den herabhängenden Arm des Schmieds, der in einem Bild fehlt.

### Prüfablauf für jede neue oder geänderte Bewegung

1. Prüfbogen erzeugen (`tools/sprite_pruefung.py --figur … --animation … --bogen …`) und jedes Bild mindestens vierfach vergrößert ansehen, auch auf dunklem Grund.
   Bei Max, Käsemann und Pilz-Max vorher `tools/umriss_pruefen.py` laufen lassen: Es zählt Pixel ohne Umriss an Pulli, Hose, Haar und Haut.
2. Den vorderen (nahen) und den hinteren (fernen) Arm getrennt durch alle Bilder verfolgen, von der Schulter bis zur Hand. Je Bild notieren:
   sichtbar, verdeckt (wovon?) oder fehlt. Hing ein Arm eben noch da und ist nicht verdeckt, ist das ein Fehler.
3. Je Gegenstand notieren, welche Hand ihn hält: vordere, hintere, beide, keine. Ein Wechsel ist nur mit einem sichtbaren Bild der
   Übergabe richtig. Dass etwas die Bildmitte kreuzt, ist kein Wechsel.
4. In der Reihenfolge prüfen, in der das Spiel die Bilder zeigt (`folge`): auch Stand → erstes Bild, letztes Bild → Stand und bei Schleifen die Naht.
5. Kopf ganz, Kleidung und Zeichenstil wie im Stand? Rotes am ruhigen Körper im Bogen heißt: Dort wurde neu gezeichnet.
6. Ergebnis trennen in Fehler, Verdacht (mit der harmlosen Erklärung) und nicht erkennbar. Zu jedem Fund das Bild davor, das Bild selbst und das Bild danach zeigen.

## Aseprite Wizard am PC einstellen

1. Godot öffnen, *Editor > Editoreinstellungen > Aseprite > General > Command Path* auf `aseprite.exe` setzen (bei Steam etwa `C:\Program Files (x86)\Steam\steamapps\common\Aseprite\Aseprite.exe`).
2. Popochiu hat einen eigenen Aseprite-Import für Figuren (*Editor Settings > Popochiu > Import > Command Path*). Beide brauchen denselben Pfad. Für Figuren bleibt der Popochiu-Import, Aseprite Wizard ist für Effekte, Objekte und UI-Animationen gedacht.
3. In der Cloud meldet Popochiu beim Import „Aseprite command failed“. Das ist harmlos, es gibt dort kein Aseprite.

## Musik mit ACE-Step am PC (seit 5.12.)

ACE-Step 1.5 ist global in der Spiele-Basis eingerichtet (Anleitung `E:\Claude\Spiele-Basis\werkzeuge\ton.md`). Es läuft über das ComfyUI unter `E:\Comfy\ComfyUI_windows_portable`; das Skript startet ComfyUI selbst, wenn es nicht läuft. Prompt-Regeln für Max stehen in `04-audio.md` (bei ACE-Step `[Instrumental]`, BPM und Tonart als eigene Felder).

```powershell
python E:\Claude\Spiele-Basis\werkzeuge\skripte\ace_step.py --tags "[Instrumental] <Prompt aus 04-audio.md>" --bpm 100 --tonart "C major" --sekunden 90 --aus E:\Claude\Spiele-Basis\assets\max\generiert\ace-step\<id>_v1.ogg
```

- Auf dem Spiele-PC ist `python` nicht im PATH (öffnet nur den Store-Hinweis): dort `py` nehmen (Python 3.12), auch für die Befehle aus `ton.md` (6.12.).
- Erst zu den Rohdaten erzeugen (`assets\max\generiert\ace-step\`), nicht direkt nach `game/`: Neben jede Datei kommt eine `.json`, und meist braucht es mehrere Versuche. Die gewählte Fassung als `game/audio/musik/<id>.ogg` kopieren (`tools/audio_liste.py --pruefen` meldet sonst falsche Namen).
- Gesungene Stücke: `--text-datei <lied>.txt --sprache de`.
- Ganzer Stapel (6.12.): `py tools/ton_ace_step.py auftraege` liest alle Aufträge aus `04-audio.md`, `erzeugen` ruft `ace_step.py` je Auftrag auf (vorhandene `.flac` werden übersprungen), `nachbearbeiten` schneidet, normalisiert und schreibt `game/audio/**/<id>.ogg`. Stumme Läufe erkennt es und nimmt die lauteste Fassung `<id>_vN.flac`. Auf dem PC heißt Python `py`.
- Die `.json` (Prompt, Seed, Modell, Datum) bleibt bei den Rohdaten; den gewählten Lauf mit `python3 tools/ki_protokoll.py eintragen --werkzeug "ACE-Step 1.5 turbo (ComfyUI)" --prompt "…" --kosten 0 --datei …` ins KI-Protokoll schreiben.
- Lizenztext und Modellkarte vom Erzeugungstag neben die Musik legen (Regel aus `04-audio.md`).

## MCP-Server am PC (global, seit 4.12.)

Alle MCP-Server (blender, aseprite, meshy, gemini-bild, blockbench, godot-ai) sind in `E:\Claude\Spiele-Basis\werkzeuge` global eingerichtet. Das Projekt trägt keine eigenen MCP-Einträge ein.

- **godot-ai** (https://github.com/hi-godot/godot-ai, MIT): Das Addon `game/addons/godot_ai` (4.5.3 seit 9.12., passend zum globalen Server) ist im Projekt aktiv. Es setzt das Autoload `_mcp_game_helper`, das nur mit Editor-Debugger etwas tut; sein Export-Plugin nimmt es aus jedem Export heraus, und die Export-Vorlagen schließen `addons/godot_ai/*` aus. Kopflos (CI, Tests) schaltet sich das Plugin selbst ab. Neue Version: aus `werkzeuge\godot-addons` kopieren, nicht von Hand aktualisieren.
- **aseprite-mcp** (https://github.com/diivi/aseprite-mcp, MIT): steuert Sebastians Aseprite, braucht keinen Eintrag im Projekt.

Nicht übernommen (Bewertung vom 4.12.): Blockbench-MCP, Terrain3D, ShaderAgent, Phantom Camera, LimboAI, Dialog-Systeme (Popochiu reicht), Effekseer, Jolt, Recast, BlendRelay, AnimoFlow, ozz, ProtoMotions, Animation-Magic, voxeltools, gltfpack (kein 3D im Spiel), Hunyuan3D (in der EU ausgeschlossen). Gemini-TTS und Lyria erst mit der Vertonung; ACE-Step ist seit 5.12. eingerichtet (oben).

## Prüfpaket für externe KI-Modelle

Stand 11. Dezember 2026. `python3 tools/pruefpaket.py ZIELORDNER [--oberflaeche ORDNER]` baut ein Paket zum Hochladen in Gemini, ChatGPT oder eine frische Claude-Sitzung: sechs Prüfaufträge (Spiel, Rätsel, Skript, Sprache, Grafik, Animation) mit den passenden Texten, Raumfotos, Hintergrund-, Figuren- und Animationsbögen, dazu eine ZIP. Die Prompts liegen in `docs/pruefpaket/` und werden beim Bauen nur kopiert. Raumfotos kommen aus den Screenshot-Referenzen (`tests/bildschirm/referenz/`), Bildschirmfotos der Oberfläche aus `game/tests/bildschirmfoto*.gd` (unter Linux mit `xvfb-run`, Aufruf im Kopf der Skripte). Das Paket gehört in den Projektordner, nicht ins Repo (rund 80 MB).

## Bewertungspaket für externe KI-Modelle

Stand 13. Dezember 2026. `python3 tools/bewertungspaket.py ZIELORDNER --oberflaeche ORDNER` baut ein Paket für eine vergleichbare Gesamtbewertung durch Gemini, ChatGPT und Fable: Gesamturteil, Spaß in 15 Einzelnoten, 12 weitere Kriterien, Verkaufbarkeit, Preis, Steam-Seite, mit festem Antwortformat und CSV-Block zum Vergleichen. Stufe 1 hat genau 10 Dateien (Upload-Grenze im Gemini-Web): zwei Textdateien (Spiel und Rätsel, ganzes Skript), sechs Raumübersichten und zwei Collagen aus Bildschirmfotos. Stufe 1 ist preisblind (Zeilen mit dem geplanten Preis fliegen raus, das Skript bricht ab, wenn welche übrig bleiben); Steam-Seite und Preis kommen in Stufe 2. Prompts und LIESMICH in `docs/bewertungspaket/`, Raumbögen und Schrift aus `tools/pruefpaket.py`. Bildschirmfotos wie beim Prüfpaket aus `game/tests/bildschirmfoto*.gd`.

