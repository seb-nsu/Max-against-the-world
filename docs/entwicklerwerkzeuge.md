# Entwicklerwerkzeuge: was läuft wo

Stand 4. Dezember 2026. Godot-Version des Projekts: **4.7.2** (`game/project.godot`, CI `GODOT_VERSION`).

Grundsatz: Läuft Sebastians PC, wird dort gearbeitet, sonst in der Cloud. Deshalb gibt es jedes Werkzeug ohne Oberfläche in beiden Umgebungen mit demselben Aufruf. Addons liegen im Repo und brauchen keine Installation.

| Werkzeug | Wofür | Cloud | Windows-PC | Stand |
| --- | --- | --- | --- | --- |
| gdtoolkit 4.5.0 (`gdlint`, `gdformat`) | GDScript-Stil prüfen | `bash tools/einrichten.sh` | `tools\einrichten.ps1` | eingebaut, nur Bericht |
| GdUnit4 6.2.3 (Addon) | Einheitstests unter `game/tests/einheit/` | ja, kopflos | ja, im Editor (Reiter „GdUnit“) oder Kommandozeile | eingebaut, ein Beispieltest |
| Aseprite Wizard 9.8.0 (Addon) | `.aseprite` direkt als Animationen importieren | nein (kein Aseprite unter Linux) | ja, braucht den Aseprite-Pfad | eingebaut, noch nicht eingestellt |
| aseprite-mcp | Claude arbeitet in Sebastians Aseprite | nein | ja | geplant, Installation nach Bestätigung |
| godot-ai | Claude steuert den Godot-Editor | nein | ja (braucht Godot 4.7+, passt zu 4.7.2) | geprüft, nicht installiert |

## Einrichten

**Cloud oder Linux** (mehrfach aufrufbar, dauert etwa eine Minute):

```bash
bash tools/einrichten.sh
```

Installiert die Python-Pakete der Prüfskripte und gdtoolkit (`tools/anforderungen-entwicklung.txt`), lädt Godot 4.7.2 nach `~/.local/bin/godot`, falls keines da ist, und macht den ersten Import.

**Windows-PC** (PowerShell im Repo-Klon):

```powershell
powershell -ExecutionPolicy Bypass -File tools\einrichten.ps1 -GodotPfad "C:\…\Godot_v4.7.2-stable_win64_console.exe"
```

Installiert dieselben Python-Pakete und setzt `GODOT_BIN` dauerhaft für den Benutzer. Die `_console.exe` nehmen, sonst fehlt die Ausgabe der Tests.

## Benutzen

```bash
python3 tools/gd_pruefen.py           # gdlint: neue Funde gegenüber der Grundlinie, gdformat nur --check
python3 tools/gd_pruefen.py --streng  # bricht bei neuen Funden ab
python3 tools/gd_pruefen.py --basis   # Grundlinie tools/gd_pruefen_basis.json neu schreiben
python3 tools/einheitstests.py        # alle GdUnit4-Tests, Rückgabe 1 bei einem Fehler
```

- `tools/alles_pruefen.py` ruft `gd_pruefen.py` am Ende als **Hinweis** auf. Das zählt nicht als Fehler, solange andere Zweige offen sind. Später kommt der Schritt mit `--streng` in die Pflichtliste.
- Die Regeln stehen in `gdlintrc` im Repo-Wurzelverzeichnis. Abweichend vom Standard sind Zeilen bis 120 Zeichen erlaubt. Popochiu-Namen mit Großbuchstaben (`I.Thunfischdose`, `get_Thunfischdose`) gelten als gültig. Reihenfolge der Definitionen, Zahl der `return` und der öffentlichen Methoden werden nicht geprüft.
- Stand beim Einbau: 386 Funde in 1305 Dateien, davon 208 lange Zeilen und 105 Leerzeichen am Zeilenende. Sechs Dateien kann gdtoolkit nicht lesen, obwohl Godot sie versteht (zum Beispiel `set.bind(…)`, einzeilige Lambdas). Sie stehen in der Grundlinie.
- **`gdformat` nicht über den ganzen Code laufen lassen**: Es würde 733 Dateien umformatieren und jeden offenen Zweig in Konflikte schicken. Erst nach einem Abgleich aller Zweige und dann in einem eigenen PR.
- Neue Einheitstests: `game/tests/einheit/<name>_test.gd` mit `extends GdUnitTestSuite`, Vorbild `hebel_test.gd`. Gut geeignet sind Regel-Klassen ohne Oberfläche (`skripte/minispiele/*.gd`, `CQSaveLoad`). Die bestehenden Durchlauf-Tests (`tests/*_anspiel.gd`, `prolog_durchlauf.gd`) bleiben, wie sie sind.

## Aseprite Wizard am PC einstellen

1. Godot öffnen, *Editor > Editoreinstellungen > Aseprite > General > Command Path* auf `aseprite.exe` setzen (bei Steam etwa `C:\Program Files (x86)\Steam\steamapps\common\Aseprite\Aseprite.exe`).
2. Popochiu hat einen eigenen Aseprite-Import für Figuren (*Editor Settings > Popochiu > Import > Command Path*). Beide brauchen denselben Pfad. Für Figuren bleibt der Popochiu-Import, Aseprite Wizard ist für Effekte, Objekte und UI-Animationen gedacht.
3. In der Cloud meldet Popochiu beim Import „Aseprite command failed“. Das ist harmlos, es gibt dort kein Aseprite.

## Nur am PC, nach Sebastians Bestätigung

- **aseprite-mcp** (https://github.com/diivi/aseprite-mcp, MIT): MCP-Server, der Aseprite über die Kommandozeile steuert. Braucht Python mit `uv` und den Aseprite-Pfad. Lohnt sich vor dem Aseprite-Durchgang.
- **godot-ai** (https://github.com/hi-godot/godot-ai, MIT): Addon plus MCP-Server für den Godot-Editor, ab Godot 4.7. Das Projekt hat 4.7.2, es ginge also. Weil es als Addon ins Projekt käme, zuerst nur im PC-Klon ausprobieren, nicht ins Repo.

Nicht übernommen (Bewertung vom 4.12.): Blockbench-MCP, Terrain3D, ShaderAgent, Phantom Camera, LimboAI, Dialog-Systeme (Popochiu reicht), Effekseer, Jolt, Recast, BlendRelay, AnimoFlow, ozz, ProtoMotions, Animation-Magic, voxeltools, gltfpack (kein 3D im Spiel), Hunyuan3D (in der EU ausgeschlossen). Gemini-TTS und Lyria erst mit der Vertonung.
