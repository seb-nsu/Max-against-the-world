# Lizenzen

Lizenztexte aller mitgelieferten Fremd-Assets. Jede Datei hier gehört auch in den Abspann.
`tools/lizenzen_beilegen.py` legt die Texte der Teile, die im Spiel stecken, nach dem Export als
Ordner `lizenzen/` neben jeden Build (Linux, Windows, Web; aufgerufen in `testbuild.yml` und
`web.yml`, seit dem Codex-Review vom 5. Dezember 2026). Im Spiel stehen dieselben Texte im Reiter
„Lizenzen“ der Optionen (CX-4, aus `game/daten/lizenzen.json`, das dasselbe Skript ohne Ordner-Angabe
schreibt). Neue Fremdteile dort in `IM_SPIEL` eintragen, danach `python3 tools/alles_pruefen.py --erzeugen`.

| Asset | Datei im Spiel | Lizenz | Lizenztext |
| --- | --- | --- | --- |
| Godot Engine 4.7.2 | Engine und Export-Vorlagen | MIT, dazu Drittbibliotheken | `godot-LICENSE.txt`, `godot-COPYRIGHT.txt` |
| Popochiu 2.2.1 | `game/addons/popochiu/` | MIT | `popochiu-LICENSE.txt` (Kopie von `addons/popochiu/LICENSE`) |
| Nunito ExtraBold (Latin-Teilmenge, über Fontsource) | `game/schriften/nunito-extrabold.ttf` | SIL Open Font License 1.1 | `nunito-OFL.txt` |
| Pixelify Sans | `game/schriften/pixelify-sans.ttf` | SIL Open Font License 1.1 | `pixelify-sans-OFL.txt` |
| CQ Symbole: acht Zeichen (✓ ✗ ♪ ● ▲ ■ ◆ ↔) aus DejaVu Sans Bold, umbenannt, gebaut von `tools/symbolschrift.py` | `game/schriften/symbole.ttf` | Bitstream-Vera-Lizenz, Änderungen von DejaVu gemeinfrei | `dejavu-LICENSE.txt` |
| KI-Werkzeuge (Gemini, Meshy, Fish Audio, ACE-Step 1.5, Claude) | Grafik, Bewegungen, Stimmen, Musik, Geräusche | Fish Audio: kommerziell erlaubt im bezahlten Abo ([Nutzungsbedingungen](https://fish.audio/terms), Stand 7. Dezember 2026); ACE-Step 1.5: MIT, kommerzielle Nutzung der Musik laut [Modellkarte](https://huggingface.co/ACE-Step/Ace-Step1.5) erlaubt (eine LICENSE-Datei im Gewichte-Repo fehlt noch, [Diskussion 27](https://huggingface.co/ACE-Step/Ace-Step1.5/discussions/27)) | `ki-werkzeuge.txt` (Hinweis, kein Lizenztext) |

Entwicklungswerkzeuge im Repo, die nicht ins Spiel kommen (in `game/export_presets.cfg` ausgeschlossen, also nicht in den Abspann):

| Addon | Ordner | Lizenz | Lizenztext |
| --- | --- | --- | --- |
| GdUnit4 6.2.3 | `game/addons/gdUnit4/` | MIT | `gdUnit4-LICENSE.txt` |
| Aseprite Wizard 9.8.0 | `game/addons/AsepriteWizard/` | MIT | `AsepriteWizard-LICENSE.txt` |
| godot-ai 4.4.2 (nur Editor, nicht im Export) | `game/addons/godot_ai/` | MIT | `godot_ai-LICENSE.txt` |
