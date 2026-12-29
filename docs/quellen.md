# Externe Quellen und Wissen

Links, die uns weitergebracht haben, jeweils mit dem, was wir daraus übernommen haben. Damit gute Fundstücke nicht in einem Thread verloren gehen: Jeder neue Link, der eine Arbeitsweise ändert, kommt hier hinein (Link, Datum, Kernaussage, was wir daraus machen).

Projektübergreifendes Wissen (gilt für alle Spiele, nicht nur Max) liegt auf dem Spiele-PC unter `E:\Claude\Spiele-Basis\werkzeuge\wissen\`. Hier stehen nur Quellen mit Bezug zu Max; was allgemein gilt, kommt dorthin.

## Animation und Pixel-Art

### Slynyrd: Pixelblog 8, Intro to Animation
https://www.slynyrd.com/blog/2018/8/19/pixelblog-8-intro-to-animation (von Sebastian am 15.11.2026 geteilt)

Kernaussagen, die wir übernommen haben:
- **Lauf mit 8 Bildern** zu je etwa 80 ms: Aufsetzen, Abfedern, Durchschwung, Hochpunkt, dann dasselbe mit der anderen Seite.
- **Durchschwung-Bild nicht vergessen:** Arme und Beine nah am Körper verbinden die beiden Schrittstellungen. Ohne dieses Bild springt der Lauf zwischen „Bein vorn“ und „anderes Bein vorn“ (Toadi-Problem).
- **Wippen:** Körper beim Abfedern unten, beim Hochpunkt oben.
- **Starke Schlüsselbilder statt vieler Zwischenbilder.** Zu viele Zwischenbilder machen einen Lauf zäh. Langsame Gänge (Minka) dürfen mehr haben.
- **Sauberkeit:** Einzelne verirrte Pixel fallen in einer Schleife sofort auf. Jedes Bild prüfen.

Umgesetzt in: Teile-Rig-Läufe aller Menschen (PR #28), `docs/lessons-learned.md` Abschnitt 1.

### Quaternius: Universal Animation Library 1 und 2 (gesichtet 2.12.2026, AP-03)
https://quaternius.com/packs/universalanimationlibrary.html, https://quaternius.com/packs/universalanimationlibrary2.html (auch auf itch.io und im Godot-Asset-Store)

- CC0, auch kommerziell. Teil 1 (März 2025) hat über 120 Bewegungen, Teil 2 (Januar 2026) über 130. Die freie Fassung „Standard“ enthält einen Teil davon, wie viele steht nicht auf der Seite. Formate FBX, GLB und Blend, ein „universelles“ Menschen-Rig, das laut Seite für Retargeting taugt.
- Teil 1: Gehen und Joggen in 8 Richtungen, Sprint, Schieben, Kriechen, Sitzen, Emotes. Teil 2: Nahkampf, Parkour, Farmarbeit, Angeln, Zombie-Gang.
- **Für uns:** zweite freie Winkelquelle für Menschen neben Meshy. Ein GLB-Clip geht wie ein Meshy-Clip durch `tools/lauf_rig/winkel_aus_clip.py`, kostet aber keine Credits. Kandidaten sind Schieben (Max schiebt), Sitzen, Kriechen, Farmarbeit (Melken in Welt 1) und Angeln. Noch nichts eingebaut. Vor dem ersten Einsatz die Knochennamen gegen `winkel_aus_clip.py` prüfen und im Viewer der Seite nachsehen, welche Clips in der freien Fassung stecken.

### ozz-animation (geprüft 2.12.2026, AP-03)
https://guillaumeblanc.github.io/ozz-animation/

Nicht passend: eine 3D-Laufzeit für Skelett-Animation in C++, wir zeichnen 2D-Sprites. **Übernommen ist die Idee „Root Motion“:** Ein Gang weiß, wie weit er je Zyklus kommt. `tools/schritt.py` misst diese Schrittweite (`schritt_px`) in jedem Gang-Sheet, und `CQFigur` lässt die Beine so schnell laufen, wie die Figur sich bewegt.

## Werkzeuge und Dienste

### Meshy
- MCP-Server: https://github.com/meshy-dev/meshy-mcp-server
- Rigging und Bewegungsbibliothek: https://docs.meshy.ai/api/rigging.md

Bild zu 3D, automatisches Rig für Zweibeiner, über 500 Bewegungen. Kosten bei uns: Modell mit Rig etwa 20 Credits, Bibliotheks-Clip 3, Bewegung nach Text 13, Bild mit Nano Banana 2.1 4 Credits. Vierbeiner: 127 Clips und Rig über `animation_type: quadruped` (R5-EXT-03), mit dem Gepard in Welt 4 ausprobiert. Bild zu Bild mit `nano-banana-2` (image-to-image) kostete am 04.12. 6 Credits je Bild; damit sind die Gangposen der XXL-Ziege entstanden.

### Blender-MCP
https://github.com/ahujasid/blender-mcp (Paket heißt inzwischen `mcp-for-blender`)

Damit steuert Claude Blender: Clips abspielen, Knochenwinkel auslesen, rendern. Das MCP braucht Blender auf dem PC; Rohbau und Winkel gehen auch in der Cloud mit `pip install bpy` (Lessons, Abschnitt 14). Kann selbst Bild zu 3D über Hunyuan3D oder Hyper3D, aber ohne Rig und Bewegungen.

### Mixamo
Inoffizielles MCP: https://glama.ai/mcp/servers/V1xel/mixamo-mcp

Kostenlose Bewegungsbibliothek. Das MCP fernsteuert nur die Webseite, deshalb nicht genutzt. Meshy deckt dasselbe ab.

### Higgsfield, PixelLab (Vergleich)
- Techsy-Vergleich Meshy, Higgsfield, PixelLab: https://techsy.io/en/blog/meshy-vs-higgsfield-vs-pixellab
- Higgsfield-MCP-Anleitung: https://mcp.directory/blog/higgsfield-mcp-guide
- Higgsfield-Test mit Preisen: https://justbeingresourceful.com/2026/09/28/higgsfield-ai-review-one-subscription-for-15-video-models-a-production-stack-and-a-valuation-that-says-its-not-messing-around/

Higgsfield bündelt Bild- und Videomodelle, macht aber keine 3D-Modelle, Rigs oder Sprite-Sheets. Lohnt sich erst für Intro, Outro oder Trailer. PixelLab liefert laut Test Sprites zu etwa 80 % fertig (von uns nicht getestet).

## Gemini (Nano Banana)

- Preisliste: https://ai.google.dev/gemini-api/docs/pricing (war im November 2026 veraltet, Preise im AI Studio gegenprüfen)
- Nano Banana 2.1: https://felloai.com/nano-banana-2-1/ und https://www.toolcolumn.com/learn/nano-banana-2-1-vs-nano-banana-pro
- Bekannter Fehler im Stapelmodus (zu viele abgerechnete Bilder): https://discuss.ai.google.dev/t/gemini-3-pro-image-batch-api-returns-up-to-35-billed-images-for-single-image-requests-since-8-oct-2026/196940

Eigene Erfahrungen mit Gemini (Magenta statt transparent, „the tomcat“ statt „Pixel“, PNG statt JPEG, höchstens vier Posen) stehen in `docs/lessons-learned.md` und `docs/grafik/00-stil-und-werkzeuge.md`.

## Agenten-Sammlungen

### agency-agents (msitarzewski)
https://github.com/msitarzewski/agency-agents (von Sebastian am 15.11.2026 geteilt)

Über 100 fertige Rollenbeschreibungen für Claude-Code-Subagenten (Markdown-Dateien für `.claude/agents/`), unter anderem Game Designer, Narrative Designer, Level Designer, Technical Artist, Godot Gameplay Scripter, Game Audio Engineer, Image Prompt Engineer, Reality Checker und Persona Walkthrough. Allgemein gehalten, ohne Wissen über unser Projekt.

Unsere Einschätzung: nicht alles installieren. Brauchbar als zusätzliche Prüf-Blickwinkel (Reality Checker oder Persona Walkthrough vor einem Playtest, Narrative Designer für Dialoge, Game Audio Engineer für die Audio-Phase). Mehr bringen eigene, projektbezogene Agenten oder Skills, die auf `docs/lessons-learned.md` aufbauen (zum Beispiel „Sprite- und Animationsprüfer“, „Raum-Einbau prüfen“). Subagenten kosten zusätzliche Tokens und nur auf Wunsch einsetzen.

Übernommen haben wir die Arbeitsstruktur aus `strategy/nexus-strategy.md` und `strategy/coordination/handoff-templates.md`: Phasen mit Prüftor, Bauen-Prüfen-Schleife mit höchstens drei Versuchen und Nachweis, feste Übergabe-Vorlage zwischen Threads. Unsere Fassung steht in `docs/lessons-learned.md`, Abschnitt 9.

### Nachgetragen im Review vom 17. November 2026

- **Codixel** (MIT): Vorlage für das Sprite-Werkzeug `tools/figur.py` (Freistellen, Raster, Pakete).
- **Endesga 32**: Standardpalette in `tools/figur.py --palette endesga` und Zusatzpalette in `tools/ambiente.py` für Farben, die ein Raum nicht hat.
- **Popochiu 2.2.1** (Godot-Addon, Commit `7c5eb869`): Grundlage für Räume, Figuren, Dialoge; für den Web-Export an fünf Stellen gepatcht (PR #38, Kommentar „Couch Quest:“).
- **Godot-Doku zum Web-Export ohne Threads**: Grundlage für `web.yml` (GitHub Pages ohne besondere Server-Header).

### Nachgetragen aus dem Review vom 21. November 2026 (Kapitel 12, übernommen 03.12.)

**Vierbeiner-Gänge**
- Slynyrd, Pixelblog 25 „Motion Cycles“: https://slynyrd.com/blog/2020/1/23/pixelblog-25-motion-cycles. Vierbeiner-Gang in 8 Bildern, je Seite ein Beinpaar wie ein Zweibeiner, das Hinterbein folgt dem Vorderbein.
- Cathy Feraday Miller, „Animating Four-Legged Beasts“: https://gamedeveloper.com/art/animating-four-legged-beasts. Fußfolge hinten links, vorn links, hinten rechts, vorn rechts. Grundlage für eine spätere Prüfung der Schrittfolge.
- Powerhoof, Gang für „The Drifter“: https://www.powerhoof.com/?p=975. Becken, Brust und Schädel auf eigenen Ebenen; Zwischenbilder nur an den langsamen Stellen.
- Slynyrd, Pixelblog 50 „Human Walk Cycle“: https://slynyrd.com/blog/2024/5/24/pixelblog-50-human-walk-cycle (gefunden, noch nicht gelesen).
- Meshy: riggt inzwischen Vierbeiner (`animation_type: quadruped`, 127 Clips), siehe oben; in Welt 4 mit dem Gepard genutzt.

**CC0-Vorlagen (nur als Vorlage, nicht eingebaut)**
- Pet Cats Pack, LuizMelo (CC0): https://luizmelo.itch.io/pet-cat-pack. Strecken und Aufwachen.
- Fire Smoke Animations, Reactorcore (CC0): https://opengameart.org/content/fire-smoke-animations. Erste Wahl für Feuer und Rauch, über `ambiente.py` auf die Raum-Palette bringen.
- Cat sprites, Shepardskin (CC0): https://opengameart.org/content/cat-sprites. Schrittfolge und Rennen.

**Mund und Lippen (für später, Entscheidung „Mund nach Lautstärke erst mit der Vertonung“)**
- Rhubarb Lip Sync 1.14.0 (MIT): https://github.com/DanielSWolf/rhubarb-lip-sync. Mundformen A bis F und X aus Tonaufnahmen; `phonetic` für Deutsch.
- Baked Lipsync (Godot-Addon, MIT): https://godotengine.org/asset-library/asset/3629. Backt Rhubarb-Daten in Ressourcen.
- ElevenLabs „convert with timestamps“: https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps.md. Zeitmarken je Buchstabe, daraus ließe sich die Mundstufe ableiten.

**Musik**
- ACE-Step 1.5 (MIT, Ausgaben kommerziell nutzbar): https://huggingface.co/ACE-Step/acestep-v15-base. Prompt-Regeln in `04-audio.md`.
- Stable Audio 3 (Stability AI Community License, über 1 Mio. $ Jahresumsatz Enterprise): https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models. Alternative, nicht genutzt.
- ElevenLabs Music Terms (09.10.2026): https://elevenlabs.io/eleven-music-model-specific-terms. Indie-Grenze, siehe `04-audio.md`.

**Veröffentlichung**
- Steam-Inhaltsumfrage: https://partner.steamgames.com/doc/gettingstarted/contentsurvey. Wortlaut der KI-Offenlegung („Pre-Generated“), gelesen am 5. Dezember 2026 (Fassung seit 16. Januar 2026: Entwicklungswerkzeuge sind „nicht der Fokus“, Store-Seite und Marketing zählen mit); übernommen in `steam-seite.md`.
- Steamworks Accessibility Features: https://partner.steamgames.com/doc/accessibility_features. Die 22 Barrierefreiheits-Felder mit Anforderungen (zum Beispiel Textgröße mindestens 38 Pixel bei 1080p); abgeglichen in `steam-seite.md`.
- Steamworks Steam Tags: https://partner.steamgames.com/doc/store/tags. Höchstens 20 sichtbare Tags, Reihenfolge ist Gewicht, die ersten 5 zählen am meisten.
- Steamworks Achievements: https://partner.steamgames.com/doc/features/achievements/ach_guide. Symbole 256×256 PNG, „Spoiler“ statt „Hidden“, Lokalisierung per CSV.
- Steamworks Next Fest: https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest. Nur ein Next Fest je Spiel, nur unveröffentlichte Spiele; Februar 2027 abgesagt, Juni 2027 mit Anmeldung bis 25. April.
- GameDiscoverCo zu Wunschlisten-Quoten (über GameDev Reports): https://gamedevreports.substack.com/p/gamediscoverco-the-state-of-steam. Mittelwert erste Woche, Preis-Effekt über 10 $; Zahlen in `steam-seite.md` (Markt).

**Entwicklerwerkzeuge** (04.12.2026, Einsatz in `entwicklerwerkzeuge.md`)
- gdtoolkit 4.8.0 (MIT): https://github.com/Scony/godot-gdscript-toolkit. `gdlint` mit eigener `gdlintrc` und Grundlinie, `gdformat` nur als Bericht.
- GdUnit4 6.2.3 (MIT): https://github.com/godot-gdunit-labs/gdUnit4. Einheitstests, Godot 4.5 bis 4.7; kopflos nur mit `--ignoreHeadlessMode`.
- Aseprite Wizard 9.8.0 (MIT): https://github.com/viniciusgerevini/godot-aseprite-wizard. `.aseprite`-Import für Effekte und Objekte.
- aseprite-mcp (MIT): https://github.com/diivi/aseprite-mcp und godot-ai (MIT, ab Godot 4.7): https://github.com/hi-godot/godot-ai. Nur am PC, noch nicht installiert.

**Katzengang und Testprobe** (29.12.2026)
- cayden970207/nb3-pixel-craft, Commit `1da0fe1`, Code MIT (Figuren CC0, Spielbilder des Autors ausgenommen): https://github.com/cayden970207/nb3-pixel-craft. Aus `tools/build_quad_mannequins.py` die Idee des Viertakt-Gangs (Beine je eine Viertelperiode versetzt, Pfote in der Standphase gleichmäßig nach hinten, Körper wippt zweimal je Zyklus) und des Trabs mit diagonalen Paaren; neu geschrieben in `tools/nacharbeit/katzen_gang_probe.py`, nichts ausgeführt.
- cranebeaker/coop-anything, Commit `0d47b39`, MIT: https://github.com/cranebeaker/coop-anything. Aus `tools/mutants` die Tabelle Mutant → Test mit Lauf ohne Mutant vorab; neu geschrieben in `tools/mutanten.py`, ohne Schalter im ausgelieferten Code.

**Animationsprüfung** (29.12.2026, Messung in `entwicklerwerkzeuge.md`)
- sprite-check 0.1.1 (MIT): https://github.com/zengzizhao/sprite-check und spriteproof 0.1.0 (MIT): https://github.com/cacawaca/spriteproof. Unverändert in `tools/fremd/`, Aufruf über `tools/sprite_pruefung.py`.
- Pixelmatch (ISC): https://github.com/mapbox/pixelmatch. Nur die Idee, geänderte Pixel rot zu zeigen; in Python für den Prüfbogen neu geschrieben.
- Vision Language Models are Biased: https://vlmsarebiased.github.io/. Bildmodelle zählen veränderte Gliedmaßen schlecht, deshalb kein automatisches Urteil eines Modells.

**Geprüft und verworfen**
- deepghs/anime_hand_detection (OpenRAIL): https://huggingface.co/deepghs/anime_hand_detection. Findet bei unseren Figuren zu viele Hände nicht.
- Synfig Studio: bringt gegenüber dem eigenen Teile-Rig nichts und erzeugt Zwischenfarben außerhalb der Palette.
- NVIDIA Audio2Face: für 3D-Gesichter, läuft nicht auf der Radeon im PC; für einen Mund von 2 bis 3 Pixeln reicht eine Lautstärke-Kurve.
