# Audio: Musik, Geräusche, Sprachausgabe

Aufgebaut wie die Grafik-Dateien: erst die Werkzeuge, dann Regeln für Prompts, dann pro Welt die Stücke und Geräusche mit fertigen Prompts. Prompts auf Englisch, weil die Modelle damit am verlässlichsten arbeiten.

## Werkzeuge

| Aufgabe | Empfehlung | Kosten | Warum |
| --- | --- | --- | --- |
| Sprachausgabe (Dialoge) | ElevenLabs, Voice Design | Nutzung nach Bedarf ohne Abo, 80 $ je Million Zeichen: das ganze Spiel 41–124 $ je nach Zahl der Versuche (Rechnung unter „Vertonung mit dem Werkzeug“, Stand 24.11.2026) | Beste deutsche Betonung, Stimmen per Beschreibung erfinden, kommerzielle Rechte ab Starter |
| Geräusche (SFX) | ElevenLabs Sound Effects | im selben Abo | Geräusch per Satz beschreiben, mehrere Varianten pro Klick |
| Musik, Cloud | ElevenLabs Music | im selben Abo | Mit lizenzierter Musik trainiert; verbietet Künstlernamen im Prompt, passt also zur Parodie-Regel. Spiele nur als „Indie Game“ (siehe unten, Music Terms vom 09.10.2026) |
| Musik, lokal | ACE-Step 1.5 in ComfyUI (portable, in der Spiele-Basis eingerichtet, siehe `entwicklerwerkzeuge.md`) | kostenlos | Code unter MIT; für die Gewichte fehlt am 6.12.2026 noch die LICENSE-Datei, das Team sagt MIT und kommerzielle Nutzung zu, schriftlich offen (Abschnitt „ACE-Step-Entwürfe“); am Tag der Erzeugung Lizenztext und Modellkarte neben die Musik legen und so in die Credits eintragen, läuft auf Sebastians Radeon über ComfyUI mit ROCm (Vorlage „Text to Audio (ACE-Step 1.5)“, eingerichtet 05.12.2026); ideal zum Ausprobieren vieler Varianten |
| Nachbearbeitung | Audacity | kostenlos | Loops schneiden, Lautstärke angleichen, Stille entfernen, Effekte wie Telefon- oder Radio-Klang |
| Ergänzung | CC0-Sammlungen (z. B. Kenney, freesound.org mit CC0-Filter) | kostenlos | Klicks, Schritte und UI-Geräusche gibt es fertig und in guter Qualität |

**Mein Vorschlag:** Ein ElevenLabs-Abo deckt Stimmen, Geräusche und Musik ab. ACE-Step lokal nimmst du für Musik-Experimente, die viele Versuche brauchen. Suno nicht verwenden: Dort laufen noch Klagen der Plattenfirmen, und Udio erlaubt keine Downloads mehr (Stand November 2026; vor der Steam-Seite neu prüfen und das Datum hier nachtragen).

**ElevenLabs Music: Grenze für Spiele (Music Terms vom 09.10.2026, geprüft 03.12.2026):** Alle Self-Serve-Pläne nehmen „Studio Games“ aus. Erlaubt ist ein „Indie Game“: weniger als 500.000 $ Umsatz mit dem Spiel seit dem ersten Release, und der Entwickler hat im letzten Geschäftsjahr weniger als 1 Mio. $ Umsatz mit allen Spielen zusammen. Wird ein Spiel größer, bleiben 60 Tage für den Enterprise-Plan, sonst muss die Musik aus dem Spiel; vorher verkaufte Kopien bleiben unberührt. Es gilt der Plan zum Zeitpunkt der Erzeugung, eine spätere Kündigung nimmt die Rechte an fertigen Stücken nicht zurück. Der kostenlose Plan erlaubt keine Downloads und verlangt Namensnennung, deshalb Musik nur mit bezahltem Plan erzeugen (Starter reicht, 30 Minuten Download im Monat). Für Couch Quest ändert das heute nichts. Bedingungen vom Erzeugungstag neben die Musik legen.

**Fertige Musik als Ergänzung (geprüft am 11. November 2026):** Lizenzfreie Sammlungen wie das Humble-Bundle „The Complete Works“ enthalten nur Musik, keine Geräusche und keine Stimmen. Sie können Stücke liefern, für die sich ein eigenes Erzeugen nicht lohnt. Vor dem Kauf prüfen: Erlaubt die Lizenz ein verkauftes Spiel? Lassen sich die Stücke als Schleife schneiden? Jedes übernommene Stück kommt mit Quelle und Lizenz in die Credits. Die Leitmotive je Welt und die drei gesungenen Stücke mit Rätselfunktion bleiben eigene Stücke. Entschieden ist der Kauf nicht (`offene-punkte.md`, P13).

**Regeln:**

- Nur bezahlte Tarife verwenden; die kostenlosen Stufen erlauben keine kommerzielle Nutzung. Rechnungen aus der Zeit der Erzeugung aufheben.
- Keine echten Stimmen klonen, auch nicht „klingt wie“ ein bekannter Sprecher. Alle Stimmen per Voice Design neu erfinden.
- Steam verlangt die Offenlegung von KI-Stimmen und KI-Musik im selben Formular wie bei der Grafik.
- Sprachausgabe erst erzeugen, wenn das Skript fertig ist. Jede Änderung danach kostet erneut.

## Im Spiel: Dateien und IDs

Das Audio-Gerüst steht (`game/skripte/klang.gd`, Autoload „Klang“): Jede Stelle, an der später ein Klang kommt, ruft ihn schon über eine ID auf. Liegt die Datei im Ordner, spielt sie; fehlt sie, bleibt es still. So wird Audio einfach in die Ordner gelegt, ohne Code anzufassen.

| Art | Ordner (unter `game/`) | ID | Woher |
| --- | --- | --- | --- |
| Musik | `audio/musik/<id>.ogg` | `titel`, `werbeblock` und die Raum-Stücke | Raum-Stücke aus der Welt-Tabelle (`musik: <ID>`, `stille` = kein Stück); Stücke, die mitten in einer Szene einsetzen, stehen in `game/skripte/klang_einsatz.gd` (Tabelle `MUSIK`: Skriptzeile → Stück). Wechselt mit einer Sekunde Überblendung, dasselbe Stück läuft weiter |
| Jingles | `audio/jingles/<id>.ogg` | `welt_geschafft`, `lachkonserve`, `gluecksrad` | Welt geschafft (kein Jingle für aufgehobene Gegenstände, gelöste Rätsel und falsche Versuche, Sebastian 06.12.) |
| Geräusche | `audio/geraeusche/<id>.ogg` | `ui_klick`, `inventar`, `ins_inventar`, `seite`, `kombinieren`, `fehler`, `wechsel`, `hinweis`, `speichern`, `notiz`, `zappomat_sog`, `umschalten` (Fernbedienung), `gong` (Welt 4, Rauschen um acht) | Bedienung und Spielsysteme; dazu alle Kennungen der Tabellen unter „Geräusche“ (Welten, Atmosphäre, Schritte, Laute). Der Code ruft jede davon auf, `tools/audio_liste.py --pruefen` gleicht das ab |
| Stimmen | `audio/stimmen/<sprache>/<ZEILEN_ID>.ogg` | Zeilen-ID der Sprechblase, Kaskaden mit `_2`, `_3` | `export/audio-zeilen.csv` aus `tools/skript_export.py`; NAR bleibt stumm |

`.wav` und `.mp3` gehen auch. `python3 tools/audio_liste.py` schreibt `export/audio-stand.csv` (welche ID gebraucht wird, wo, und ob die Datei schon da ist); mit `--pruefen` meldet es Dateien, deren Name zu keiner ID passt (läuft in GitHub Actions). Lautstärken kommen aus den Optionen über die Busse Musik, Geraeusche und Stimmen.

**Brabbel-Laute und Platzhalter-Töne (bis die echten Dateien da sind):** Ohne Stimmdatei brabbelt jede Figur: je Silbe des angezeigten Textes ein kurzer Ton, Tonhöhe und Tempo je Figur aus `game/skripte/klang.gd` (rund 30 Hauptfiguren eingestellt, alle übrigen bekommen Werte aus ihrem Kürzel, damit jede anders klingt; Erzähler, Toilette, Schrank und Berater bleiben stumm). Fehlt eine Datei für ein Geräusch oder einen Jingle, erzeugt `game/skripte/platzhalter_klang.gd` einen kurzen Ton aus Sinus, Rechteck, Rauschen oder Glocke (eigenes Rezept für jede ID der Tabelle oben, unbekannte IDs bekommen einen Ton, dessen Höhe aus der ID folgt). Die Schleifen der Atmosphäre bekommen als Platzhalter ein sehr leises Rauschen, Brummen oder Ticken von zwei Sekunden Länge, Schritte ein kurzes leises Rauschen. Beides steht in den Optionen („Brabbel-Laute“, „Platzhalter-Töne“) und ist standardmäßig an; eine echte Datei hat immer Vorrang. Im Headless-Test bleibt beides aus. Die Entscheidung über die Sprachausgabe (Tabelle unten) bleibt offen; Brabbel ist bis dahin der Platzhalter.

## ACE-Step-Entwürfe (6. Dezember 2026)

Seit dem 6. Dezember 2026 liegt für jede Kennung eine Datei in `game/audio/`: 35 Musikstücke (Raum-Schleifen 60 Sekunden statt 90, damit das Repo klein bleibt; die drei Lieder mit Gesang), 6 Jingles und 70 Geräusche, alle mit ACE-Step 1.5 (Turbo, ComfyUI auf dem Spiele-PC) aus den Prompts dieser Datei. Es sind **Entwürfe**: keine Datei ist angehört und ausgewählt, jede Kennung hat genau einen Versuch (stumme Ausgaben wurden mit neuem Prompt und drei Seeds nacherzeugt). Damit klingt das Spiel nicht mehr nach Platzhaltern; die Auswahl und das Schneiden der Schleifen auf den Takt kommen noch.

- **Werkzeug:** `tools/ton_ace_step.py` (`auftraege` schreibt die Liste aus dieser Datei und dem Skript, `erzeugen` ruft auf dem PC `werkzeuge/skripte/ace_step.py` je Auftrag auf, `nachbearbeiten` schneidet die Rohdateien zu: Musik auf Länge mit Lautheit −18 LUFS und Ausblende, einzelne Geräusche ab dem ersten Ton auf die Länge aus der Tabelle `LAENGE`, Schleifen 20 Sekunden ab dem ersten Ton). Auf dem PC `py` statt `python`.
- **Rohdateien:** `E:\Claude\Spiele-Basis\assets\max\generiert\ace-step\2026-12-06\` (FLAC, daneben je eine `.json` mit Prompt, Seed, Modell und Datum), KI-Protokoll in `docs/ki-protokoll.csv`.
- **Sprechproben:** 16 Proben (Max, Pixel, Opa, Zeldina, Toadi, Waldemar, Gerd Glück, M.U.T.T.I., je zwei Seeds) mit echten Skriptzeilen, nur zum Anhören, nicht im Spiel. ACE-Step ist ein Musikmodell; ob es verständliche deutsche Sprache liefert, entscheidet das Anhören. Für die Vertonung bleibt der Weg über `tools/vertonung.py` (P4).
- **Bekannte Grenzen:** Kurze Bediengeräusche (Klick, Seite, Rimshot) kann ein Musikmodell schlecht; sieben Geräusche kamen beim ersten Versuch stumm heraus. Für solche Laute sind CC0-Sammlungen (Kenney) die bessere Quelle. Die fünf Leitmotiv-Töne stecken in keinem Stück (Text-Prompts können keine Melodie vorgeben, siehe „Leitmotiv“). `w4_mitternacht` hält das Tempo nicht taktgenau; die Taktmarken für das Rhythmus-Minispiel sind noch nicht nachgemessen. Das Goblin-Lied muss den Passwort-Teil verständlich singen (S18, Hörtest offen). Raummusik (Titel, Gegenwart, Welt 1–4, Finale-Maschine) ist 60 s lang und in der `.import` auf `loop=true` gestellt; weil die Entwürfe am Ende ausblenden, entsteht beim Neustart eine kleine Lücke. Für die finale Fassung echte Schleifen erzeugen.
- **Lizenz (Stand 6. Dezember 2026, offen):** Der Code von ACE-Step 1.5 steht unter MIT. Für die Gewichte gibt es noch keine LICENSE-Datei im Hugging-Face-Repository; das Team hat in der Diskussion 27 geantwortet, es werde eine MIT-Lizenz ergänzen und das Modell dürfe kommerziell genutzt werden, schriftlich bestätigt ist das nicht, Fragen zu Trainingsdaten und VAE sind unbeantwortet ([Diskussion 27](https://huggingface.co/ACE-Step/Ace-Step1.5/discussions/27)). Bis das geklärt ist, gehen diese Dateien nicht in eine Veröffentlichung (Demo, Steam). Vor der finalen Nutzung: LICENSE-Datei und Modellkarte vom Erzeugungstag neben die Musik legen, in die Credits eintragen und im Steam-Formular als KI-Musik offenlegen.

### Runde 4 (8. Dezember 2026)

Nach Sebastians Bewertung auf der ersten Hörseite (23 gut, 86 nachbessern) gab es für jede „nachbessern“-Spur neue Fassungen auf einer zweiten Hörseite (https://claude.ai/artifact/V2zpyfuGjkSA6PnVYRjtVR, Wahl im Dokument `auswahl/runde4` der Seite). Alle Spuren sind gewählt und übernommen.

- **Musik:** drei Seeds je Stück mit genaueren Prompts, 72 Sekunden erzeugt und daraus eine Schleife auf ganze Takte geschnitten (rund 58 Sekunden, Naht mit 1,5 Sekunden Überblendung), damit beim Neustart keine Lücke entsteht. `w4_mitternacht` misst nach dem Schnitt 118 BPM, erster Schlag 0,02 Sekunden nach Dateianfang (eingetragen in `zombie_tanz.gd`).
- **Lieder mit Figurenstimmen:** Die Liedzeilen singen jetzt die Fish-Stimmen der Figuren (Drama 3, zusammen 0,05 $): die Goblins mit Gollos Stimme, tiefer gestellt (GO1 0,90, GO2 0,80, dazu eine hellere Stimme im Chor), Waldemar mit seiner eigenen. Die Zeilen sind auf ganze Takte gedehnt und im Takt über ein Instrumental gelegt: `w1_bergwerk` bei den Goblins, ein neu erzeugtes Walzer-Instrumental (92 BPM, 3/4) bei Waldemar. Im Abspann läuft dieselbe Datei wie im Zauberwald, also mit dem Text aus dem Wald; die Abspann-Zeilen (FI_ABSP_WAL_0160 bis 0190) haben noch keinen eigenen Gesang.
- **Geräusche:** ACE-Step lieferte für Geräusche oft Musik oder Stille, Fish-Geräusche gehen nur über das Abo-Guthaben (5.000 Credits je Geräusch). Deshalb sind alle Geräusche und die Lachkonserve mit **Stable Audio 3 Small SFX** erzeugt (lokal in ComfyUI, `stable_audio_3_small_sfx.safetensors` mit Textencoder `t5gemma_b_b_ul2.safetensors` aus Comfy-Org/stable-audio-3; 8 Schritte, cfg 1, Sampler lcm; Prompt endet auf „Length: N seconds“; Stability AI Community License, Ergebnisse kommerziell nutzbar unter 1 Mio. $ Jahresumsatz). Kostenlos, rund eine Sekunde für vier Fassungen. Prompts wie in der Geräusch-Tabelle; Stille vorn und hinten abgeschnitten, Dauergeräusche als Schleife mit 2 Sekunden Überblendung. **Schritte:** echte Gehgeräusche auf dem jeweiligen Boden erzeugt (Kind in Turnschuhen auf Wollteppich, auf Steinplatten mit kurzem Hall, in losem Wüstensand, auf einer Erdbahn mit Kies; Katze auf alten Dachbodendielen; Turnschuh-Quietschen auf der Disco-Tanzfläche), daraus der kräftigste Einzelschritt geschnitten (höchstens 0,3 Sekunden, Pfoten 0,18). Das Stadion hat jetzt einen eigenen Boden `schritt_erde` statt Stein.
- **Ablage:** Skripte und Rohdateien in `E:\Claude\Spiele-Basis\assets\max\generiert\ace-step\2026-12-08\` (`_auftrag\runde4_*.py`, `_auftrag\sfx_sa3*.py`, `_auftrag\sfx_schritte.py`), die zugeschnittenen OGG aller Fassungen in `arbeit/ton-runde4/ogg/` (nicht im Repo).
- **w4_savanne:** auf Sebastians Wunsch („mehr Naturdoku-Thema“) in einer fünften Runde neu erzeugt: Orchester im Stil einer Tierdokumentation mit Hörnern, afrikanischer Perkussion, Marimba und Kalimba, 85 BPM, D-Dur, als Schleife geschnitten.
- **Gestrichen (8. Dezember 2026, Sebastians Entscheidung):** `zappomat` (Musik; das Sog-Geräusch `zappomat_sog` reicht), `werbeblock_start` (lief mit Jingle und Werbespot gleichzeitig), `hologramm` (Opas Stimme hat schon den Funk-Filter), `kanal_rauschen` (der Drehknopf spielt `umschalten`), `pfoten_holz` (Pixel läuft auf Holz still), `frosch` (Tupfer am Wasserschloss), `nahansicht`, `w3_atmo` und `w4_atmo` (Räume ohne eigene Schleife sind dort still), `w2_fuenfkampf` (in den Minispielen läuft weiter `w2_olympia`).
- **Offen:** Sebastians Notizen zu den Schritten; nachgebessert wird nach dem Anspielen.

## Prompt-Regeln

| Art | Aufbau | Länge |
| --- | --- | --- |
| Musik | Genre, Instrumente, Tempo in BPM, Stimmung, Einsatz im Spiel, dahinter der Musik-Baustein (Ausnahmen unten) | 25–45 Wörter |
| Geräusch | Was, woraus, wie nah, wie lang, Nachhall | 8–20 Wörter |
| Stimme (Voice Design) | Alter, Geschlecht, Stimmfarbe, Tempo, Haltung, Akzent | 20–40 Wörter |

**Musik-Baustein (an jedes Raum-Stück anhängen):** `instrumental, no vocals, seamless loop, retro game soundtrack, warm and clean mix, 90 seconds`

**Bei ACE-Step anders (Review 21.11., R5-EXT-05):** Der Baustein gilt für ElevenLabs. Bei ACE-Step steht im Prompt `[Instrumental]`, BPM und Tonart kommen in die eigenen Felder (nicht „in C major“ in den Text, Abweichung etwa ±2 BPM), und „seamless loop“ bewirkt keine Schleife: Die Naht wird von Hand geschnitten (auf den Takt, Überblendung oder Repaint).

**Ausnahmen:** Nicht anhängen bei Stücken, die kein Loop sind: `werbeblock` (5 Sekunden), `abspann` (endet auf einer Kadenz) und alle Jingles. Dort steht die Dauer im Prompt, dahinter nur `instrumental, no vocals, retro game soundtrack, warm and clean mix`.

**Leitmotiv:** Das Titelthema ist eine kurze, pfeifbare Melodie. Jede Welt spielt sie in ihrem Stil an, damit alles zusammengehört. Ein Text-Prompt kann eine Melodie nicht weitergeben: Jedes Stück würde fünf andere Töne erfinden. Deshalb sind die fünf Töne hier festgelegt und kommen nachträglich in jedes Stück.

- **Die fünf Töne (Vorschlag, bitte prüfen):** g′ – c″ – e″ – d″ – c″ in C-Dur, also Quinte von unten, Grundton, Terz, Sekunde, Grundton. Rhythmus: kurz, kurz, lang, kurz, lang (zwei Achtel, Viertel, Achtel, Halbe). Bei 110 BPM dauert das rund zwei Sekunden.
- **Ablegen:** einmal als Pfeif-Aufnahme und einmal als MIDI-Datei speichern, beide neben den Musikdateien.
- **Einsetzen:** Das Titelthema wird um diese Töne gebaut (bei ACE-Step die Aufnahme über die Cover-Aufgabe in den Stil setzen, sonst so lange erzeugen, bis ein Stück die Töne trägt, oder sie in Audacity darüberlegen; Referenz-Audio überträgt bei ACE-Step nur Klangfarbe und Stimmung, keine Melodie). In jedes Welt-Stück kommen die fünf Töne einmal nachträglich in Audacity, an einer ruhigen Stelle und im Instrument der Welt (MIDI mit passendem Klang oder neu eingespielt).
- **Tonart:** Damit das ohne Umstimmen passt, bekommt jedes Welt-Stück hinter dem Prompt den Zusatz „in C major“, die düsteren Stücke „in A minor“. Der Zusatz steht vor dem Musik-Baustein. Der frühere Zusatz „quotes the short cheerful five-note whistled motif of the main theme once“ entfällt.

## Musik

Welcher Raum welches Stück spielt, steht beim Raum in der Welt-Tabelle (`musik: <ID>` in `welten/*.yaml`); hier stehen nur ID, Beschreibung und Prompt. Die IDs sind klein und ohne Umlaute, Welt-Stücke beginnen mit dem Abschnitt (`w1_`, `w2_` …). Ein gesungenes Stück (Tabelle unten) darf ebenfalls Raum-Stück sein, wenn es im Raum durchgehend läuft (Dr. Werbepauses Spot).

| ID | Stück | Einsatz | Prompt |
| --- | --- | --- | --- |
| titel | Titelthema | Hauptmenü; im Finale ab der Schwarzblende am Supermarkt (FI_SUPM_NAR_0090); kein Raum-Stück | Playful adventure main theme, whistled melody over plucked guitar, upright bass and light brushed drums, 110 BPM, curious and mischievous, a short cheerful five-note motif repeated |
| gegenwart | Opas Wohnzimmer | Prolog, Rückkehr in die Gegenwart (Zwischenspiele); im Finale nur die Heimkehr auf den Dachboden, bis die Maschine anläuft | Cozy lo-fi living room music, warm electric piano, soft vinyl crackle, slow bass, 80 BPM, lazy Sunday afternoon, slightly sleepy |
| w1_dorf | Schwurbelstein Dorf | Welt 1 | Medieval village tune, lute, recorder and tambourine, 100 BPM, cheerful and slightly silly, like a bard who knows only one song |
| w1_schule | Zauberschule | Welt 1 | Whimsical magical school music, celesta, pizzicato strings and bassoon, 95 BPM, mysterious but funny, sparkling |
| w1_taverne | Taverne | Welt 1 | Rowdy tavern jig, fiddle, accordion and stomping feet, 125 BPM, crowded and drunk |
| w1_turm | Turm und Prinzessin | Welt 1 | Heroic but clumsy fantasy theme, brass, timpani and harp, 90 BPM, epic that keeps tripping over itself |
| w1_wald | Zauberwald | Welt 1 | Enchanted forest music, soft harp, wooden flute and bird calls, 85 BPM, dreamy with a mischievous undertone, something is watching from the bushes |
| w1_luftschloss | Luftschloss | Welt 1 | Airy cloud castle music, glass harmonica, soft choir pads and gentle wind chimes, 75 BPM, weightless and slightly absurd, like an estate agent humming |
| w1_bergwerk | Goblin-Bergwerk | Welt 1 (Instrumentalfassung des Goblin-Arbeitslieds) | Instrumental version of the goblin work song, deep tuba, anvil hits on every beat, bass drum and a grumpy bassoon, 96 BPM, same melody, no vocals |
| w2_aegypten | Ägypten | Welt 2 | Ancient Egyptian court music, oud, ney flute, frame drum and sistrum, 95 BPM, sunny and pompous with a comic undertone |
| w2_olympia | Olympia | Welt 2 | Ancient Greek sports festival music, lyre, aulos double flute and marching drums, 115 BPM, proud and energetic |
| w2_syrakus | Syrakus | Welt 2 | Calm Mediterranean harbor music, lyre, soft hand drums and seagull ambience, 85 BPM, thoughtful, an inventor at work |
| w3_unterstadt | Unterstadt | Welt 3, Realität | Melancholic synthwave in the rain, warm analog pads, slow arpeggio, deep bass, 80 BPM, lonely neon night |
| w3_basis | Widerstandsbasis | Welt 3, Realität (Variante von Unterstadt) | Tense but hopeful underground hideout music, muted synth bass, dripping water, soft radio static and a hesitant piano, 90 BPM, same key as the rain theme |
| w3_simulation | Simulation | Welt 3 | Cheerful too-perfect elevator muzak, bright electric piano and soft bossa nova drums, 105 BPM, slightly unsettling in its perfection |
| w3_labor | Labor | Welt 3 | Sterile minimal electronic music, soft bleeps, glassy pads and a ticking pulse, 90 BPM, polite and passive-aggressive |
| w3_kern | M.U.T.T.I. Kern | Welt 3 | Ominous lullaby, music box melody over deep synth drones, 70 BPM, caring and threatening at the same time |
| w4_testbild | Testbild und Rauschen | Welt 4 | Ambient TV static drone with a faint sine test tone and distant fragments of melodies, eerie and empty |
| w4_gluecksrad | Glücksrad-Shopping | Welt 4 | Flashy 1980s game show music, brass fanfares, funky bass and synth stabs, 120 BPM, over the top |
| w4_sitcom | Küchen-Sitcom | Welt 4 | 1990s sitcom theme, slap bass, saxophone and bright drums, 110 BPM, upbeat and cheesy |
| w4_savanne | Tiertort Savanne | Welt 4 | Nature documentary meets crime drama, warm strings, marimba and a suspicious bass clarinet, 85 BPM |
| w4_mitternacht | Mitternachts-TV | Welt 4, Mitternachtssendung mit dem Rhythmus-Minispiel | Spooky 1980s disco funk, synth bass, gated snare, creepy organ and wolf howls, 118 BPM, steady beat for a rhythm game |
| w4_comic | Comic-Kanal | Welt 4 | Retro superhero cartoon theme, big brass, snare rolls and choir „aah“ pads, 130 BPM, heroic and silly |
| w4_spukhaus | Spukhaus | Welt 4, Spukhaus; das Rhythmus-Minispiel behält Mitternachts-TV | Creaky haunted house music, detuned harpsichord, theremin, slow heartbeat drum and a distant music box, 72 BPM, spooky but cozy, a ghost who enjoys company |
| w4_zentrale | Senderzentrale, Empfang | Welt 4, Senderzentrale auf Kanal 999 bis vor das Studio; die Zappmann-Show beginnt erst im Studio | Smooth corporate lobby jazz, muted trumpet, vibraphone and brushed drums, 92 BPM, polished and slightly sinister, elevator music that watches you |
| w4_zappmann | Zappmann-Show | Welt 4, Begegnung mit Zappmann | Glitzy late-night talk show band, big band brass, piano and drums, 120 BPM, smug and shiny |
| finale_maschine | Finale, Maschine läuft | Finale auf dem Dachboden, vom Start der Maschine (FI_DACH_NAR_0190) bis zur roten Taste; auch der Schnitt ins Treppenhaus (siehe unten) | The main theme played faster and tighter, ticking percussion like a kitchen timer, low brass pulses, a steam whistle rising every eight bars, 126 BPM, tense but comic, never scary |
| finale_geburtstag | Finale, Geburtstag | Finale ab der Auflösung (FI_AUFL_NAR_0010) und im Wohnzimmer (siehe unten) | A warm, slightly clumsy living-room version of the main theme on upright piano, accordion and brushed drums, 92 BPM, like a family playing it themselves |
| werbeblock | Werbeblock-Spot | Zwischenspiele (Rückkehr auf den Dachboden), 5 Sekunden, kein Loop; kein Raum-Stück | Overly cheerful 1990s milk commercial sting, bright synth brass, cowbell and a sparkle, 5 seconds, not a loop, cut off by TV static at the end |
| abspann | Abspann | Ende, ab dem ersten Abspann-Foto (FI_ABSP_NAR_0100); kein Raum-Stück | Warm variation of the main theme, acoustic guitar, piano and strings, 95 BPM, heartfelt with a wink, ends on a cheerful cadence |

**Finale (Prüfbericht, Fund 36):** Das Finale spielte früher überall `gegenwart`, das schläfrige Wohnzimmer-Stück, obwohl eine Maschine heiß läuft und Oma vor der Luke steht. Jetzt ist es so verdrahtet: Auf dem Dachboden läuft `gegenwart` nur während der Heimkehr. Mit der Zeile, in der die Maschine anbrummt (FI_DACH_NAR_0190), setzt `finale_maschine` ein und bleibt bis zur roten Taste, auch nach dem Laden eines Spielstands (Regel „musik“ in `game/skripte/finale.gd`, weil der Dachboden derselbe Raum ist wie in den Zwischenspielen). Mit der Auflösung (FI_AUFL_NAR_0010) wechselt es zu `finale_geburtstag`, das auch im Wohnzimmer läuft. Am Supermarkt steht in `welten/finale.yaml` `musik: stille`: Die Musik blendet aus, es bleiben das Kühlregal als Schleife und der Türgong. Mit der Schwarzblende setzt das Titelthema ein, mit dem ersten Abspann-Foto `abspann`, und Waldemar singt seine Nummer (`lied_waldemar`). Die gesungenen Stücke setzen ebenfalls mit ihrer Skriptzeile ein (Goblin-Arbeitslied im Bergwerk, Waldemar im Zauberwald), danach läuft wieder das Stück des Raums. In den Minispielen des Fünfkampfs (Hebel, Rede-Ringen) läuft `w2_fuenfkampf`.

**Tempo im Rhythmus-Minispiel:** Erzeugte Musik hält ein Tempo nicht taktgenau. Bei `w4_mitternacht` deshalb das Tempo nach dem Erzeugen messen (Audacity, „Beat Finder“ oder von Hand) und die Taktmarken für das Minispiel von Hand setzen. Die 118 BPM im Prompt sind nur der Zielwert.

**Jingles (je 2–5 Sekunden, kein Loop):** Welt geschafft, Lachkonserve, Glücksrad-Gewinn. Gegenstand aufgehoben, Rätsel gelöst und falscher Versuch bekommen keinen Jingle (Sebastian 06.12.). Prompt-Schema: `short [Stimmung] sting, [Instrument], [Dauer] seconds, not a loop`.

**Gesungene Stücke mit Rätselfunktion:** Diese drei brauchen Gesang und weichen deshalb vom Musik-Baustein ab. Die Spalte Rätsel nennt Abschnitt und Rätsel-IDs aus der Welt-Tabelle (`tools/pruefen.py` prüft sie). Am besten mit ElevenLabs Music oder ACE-Step (beide können Gesang), Text von mir, auf Deutsch. Jedes Lied im Spiel bekommt Untertitel, nicht nur diese drei: Liedzeilen erscheinen kursiv mit einem Notenzeichen davor und laufen synchron zum Gesang. Sie stehen mit gewöhnlichen Zeilen-IDs im Skript (zum Beispiel W1\_BERG\_GO1\_0620) und werden mit übersetzt; welche Zeilen gesungen sind, sagt die Liste `LIED` in `game/skripte/klang_einsatz.gd` (acht Zeilen: das Arbeitslied der Goblins, Waldemars Nummer im Zauberwald und im Abspann). Gesungene Zeilen zeigen ihren Text immer, auch wenn der Spieler Untertitel ausgeschaltet hat, damit kein Rätsel daran hängt, ob die KI-Stimme eine Silbe verschluckt. Der Werbejingle hat im Skript keine gesungene Zeile; bekommt er eine, gehört sie in dieselbe Liste.

| ID | Stück | Rätsel | Muss hörbar sein | Prompt |
| --- | --- | --- | --- | --- |
| lied_goblin | Goblin-Arbeitslied | welt-1 R10, R11 (Passwort-Teil R11a) | Der Passwort-Teil, klar artikuliert und als Untertitel eingeblendet; die Reihenfolge der vier Teile zeigen die Goblins mit Schildern, der Rhythmus trägt sie nur zusätzlich. Gesang früh testen, bevor das Rätsel darauf gebaut wird | Comic fantasy goblin work song deep inside a mine, a choir of small grumpy goblins with high nasal croaky raspy voices, cackling and grumbling, sung out of tune on purpose, pickaxe clangs and clinking chains on every beat, dripping cave echo, tuba, bassoon and hand drums, call and response, mischievous, 4/4 at 96 BPM, 30 seconds, loopable, German vocals (Stil von Runde 2, Fassung 2, gewählt 06.12.) |
| lied_waldemar | Waldemars Musical-Nummer | welt-1 R7; Abspann im Finale | Großer Schlusston, bei dem die Niesrosen aufgehen | Comic fairy-tale musical number sung by a huge troll in an enchanted forest, very deep growling rumbling bass voice, clumsy but pompous, over-the-top theatrical, slow oom-pah waltz with tuba, contrabassoon, harp and pizzicato strings, birds and forest ambience, grows into a big comic finale with brass, dramatic key change before the long final note, 92 BPM, 60 seconds, German vocals (Stil von Runde 2, Fassung 1, gewählt 06.12.) |
| lied_werbepause | Dr. Werbepauses Jingle | welt-4 R11, R11b (Stumm bricht ihn ab) | Eingängige Hook, die beim Stummschalten abrupt abbricht | Catchy hypnotic 1980s German TV commercial jingle, sugary over-cheerful backing choir and a smooth smiling announcer voice, bright cheap synths and drum machine, a slightly sinister brainwashing undertone under the cheer, 120 BPM, 12 seconds, repeating hook that can stop dead at any beat, German vocals |

## Geräusche

Alle mit ElevenLabs Sound Effects oder aus CC0-Sammlungen. Immer mehrere Varianten erzeugen und die beste behalten.

Jedes Geräusch hat eine Kennung; die Datei heißt `audio/geraeusche/<Kennung>.ogg`. Alle Kennungen sind verdrahtet: Die Spalte Einsatz sagt, wann der Code sie aufruft. Die meisten Einsätze stehen als Tabelle in `game/skripte/klang_einsatz.gd`: Geräusch zu einer Skriptzeile, zu einem Objekt, zu einem Gegenstand, als Laut einer Figur oder als Schritt je Raum. Einzelne Ereignisse (Abfahrt der Fähre, Code-Sicht, Tausch) rufen `Klang.geraeusch()` direkt in den Regeln auf. Wer einen Einsatz ändern will, ändert die Tabelle und diese Spalte. `tools/audio_liste.py --pruefen` (läuft in GitHub Actions) meldet jede Kennung, die hier steht und im Spiel fehlt, und umgekehrt. Fehlt die Datei, spielt ein Platzhalter-Ton.

**Bedienung und Spielsysteme**

| Kennung | Geräusch (Prompt) | Einsatz |
| --- | --- | --- |
| ui_klick | Single soft wooden click of a small toggle, dry and close, very short, 0.2 seconds | Menüs und Knöpfe |
| inventar | Small object pulled out of a canvas shoulder bag, short fabric rustle and a soft grab, 0.6 seconds | ein Gegenstand kommt aus der Inventarleiste in die Hand; die Reisetasche geht auf |
| ins_inventar | Small object dropped into a canvas bag, quick swish and soft muffled thud, 0.5 seconds | ein Gegenstand kommt neu ins Inventar (ersetzt den Jingle „aufgehoben“, Sebastian 06.12.) |
| seite | Single page of a thick paper notebook turned by hand, crisp but soft, 0.7 seconds | Notizbuch blättern |
| kombinieren | Two small objects snapped together, soft plastic click followed by a tiny bright sparkle, cartoon style, 0.8 seconds | ein Gegenstand wird auf einen anderen gezogen |
| fehler | Short comical wrong-answer sound, soft low double buzz like a toy, friendly not harsh, 0.5 seconds | Aktion geht nicht: Wechsel zu Pixel gerade unmöglich, Schritt im Takt beim Rhythmus-Minispiel |
| wechsel | Quick soft whoosh ending in a single tiny cat collar bell jingle, 0.7 seconds | Wechsel zwischen Max und Pixel |
| hinweis | Soft cat paw tapping on wood twice, then a gentle light bulb ping, 1 second | Hilfe-Pfote hat einen Hinweis |
| speichern | Single soft click of a small button followed by a short bright two-note chime rising upward, clean and friendly, cozy video game save confirmation, no paper, no pencil, 0.8 seconds | Spielstand gespeichert |
| notiz | Pencil quickly writing two short words on paper, scratchy, close, 1.2 seconds | neuer Eintrag im Notizbuch |
| zappomat_sog | Old television powering up with a rising electric hum, then a big cartoon suction whoosh as someone is pulled into the screen, ending in a soft pop, 3 seconds | Zapp-O-Mat, Übergang in jede Welt |
| umschalten | Chunky 1990s TV remote button press, heavy plastic click followed by a short burst of TV static, 0.8 seconds | Welt 4, Fernbedienung, jeder Kanalwechsel |
| zeitfaehre | Large wooden hourglass turned over with a hollow wooden thunk, then one deep resonant wooden ship bell, 3 seconds | Welt 2, Abfahrt der Zeitfähre an den drei Fährstegen (Nil-Delta, Olympia, Syrakus) |
| code_sicht | Sci-fi interface activating, digital shimmer sweep rising then falling, soft glitchy sparkle, 1.2 seconds | Welt 3, Code-Sicht an (die Wort-Etiketten im Raum erscheinen zur zweistufigen Wahl) und wieder aus, wenn Max ohne Tausch schließt (Esc oder Rechtsklick); nach einem Tausch klingt stattdessen `glitch` |
| portalgeraet | Handheld sci-fi gadget charging, three quick rising electronic beeps, 1.2 seconds | Welt 3, Portalgerät: jede Benutzung und der erste Schuss in Testkammer 1 |

**Max und Pixel, Gegenwart**

| Kennung | Geräusch (Prompt) | Einsatz |
| --- | --- | --- |
| schritt_teppich | Light footsteps of a child wearing sneakers walking slowly across a thick soft wool carpet in a quiet living room, muffled soft thuds, no echo, close perspective; one step cut out, at most 0.3 seconds | Max läuft, Wohnzimmer |
| schritt_stein | Light footsteps of a child wearing rubber-soled sneakers walking on large stone floor tiles in an old castle hall, soft scuffing taps with a short stone room echo; one step cut out, at most 0.3 seconds | Max läuft, Räume mit Steinboden (Welt 1: Turmkeller, Abstellkammern, Thronsaal; Welt 2: alle außer Nil-Delta, Sphinx, Grabhügel und Stadion) |
| schritt_erde | Light footsteps of a child wearing sneakers walking on a packed dirt running track with a little loose gravel, dry crunchy scuffs, outdoors in a large open stadium, no echo; one step cut out, at most 0.3 seconds | Max läuft im Stadion (Welt 2) |
| pixel_miau | cat meow annoyed | Pixel kann oder will etwas nicht (nehmen, Tür, Figur); Minkas „Miau“ (Welt 1) |
| pixel_schnurren | cat purr close | Prolog, Pixel schläft („Er schnurrt im Schlaf“); Minkas „Mrrr“ (Welt 1) |
| pixel_fauchen | cat hiss short | Minkas „Chhh!“ und der Schwan (Welt 1), das „Fsssch“ des Hofkaters (Welt 2) |
| dosenoeffner | manual can opener cranking around a tin lid, then a soft hiss | Prolog, Max öffnet die Thunfischdose („Und … Zisch.“) |
| fernseher_an | old CRT television turning on with a high whine | Prolog: Fernseher im Wohnzimmer benutzen; auf dem Dachboden, wenn das Bild da ist |
| uhr_ticken | clock ticking in a quiet living room | Grundatmosphäre der Gegenwart: Wohnzimmer, Treppenhaus, Dachboden (Schleife) |
| schnarchen | soft comical snoring, slow and steady | Welt 1, die schnarchende Beule im Teppich (Wasserschloss); Welt 2, Ciceros Rede im Zeitraffer; Welt 4, das Nashorn (NAS). Hieß `opa_schnarchen`; Opa schläft im Spiel aber nie |
| kuehlregal | supermarket refrigerated shelf hum, low and steady, loop | Finale, Supermarkt-Eingang (statt Musik, Schleife) |
| tuergong | supermarket entrance door chime, two soft electronic notes | Finale, Supermarkt-Eingang: beim Schnitt vor die Tür und wenn sie aufgleitet |

**Welt 1**

| Kennung | Geräusch (Prompt) | Einsatz |
| --- | --- | --- |
| zauberfunken | Magic wand sparkle, bright twinkling shimmer with tiny chimes, cartoon fantasy, 1.2 seconds | Zauberstab-Laden (Max schwingt den Löffel), Klassenzimmer (der Kessel leuchtet auf), Finale (Zeldina am Riegel) |
| korken | Cork pulled out of a small glass potion bottle, hollow pop and a faint bubbling fizz, 1 second | Klassenzimmer, die Flaschen im Regal: Max nimmt eine, Pixel riecht an einer |
| ziege | Comical goat bleat, loud and silly, 1.5 seconds | Laut der Schmiede-Ziege und der XXL-Ziege statt einer Stimme; für die XXL-Ziege spielt dieselbe Datei tiefer und länger |
| huhn | Chicken clucking, short indignant cluck phrase, 1.5 seconds | Laut des Huhns in der Taverne statt einer Stimme |
| amboss | Blacksmith hammer striking an anvil once, bright metallic clang with ringing tail, 1.5 seconds | Schmiede (Max haut auf den Amboss; vom Dorfplatz aus hört man das Hämmern); Welt 4, der Amboss schlägt neben Dr. Werbepause ein |
| taverne_stimmen | Busy medieval tavern interior, crowd murmur and indistinct chatter, mugs clinking, occasional laughter, no music, seamless loop | Taverne, Raum-Atmosphäre (Schleife) |
| w1_atmo | Quiet fantasy village outdoors, distant birdsong, light breeze, far-off cart wheels, very soft, seamless loop | Grundatmosphäre Welt 1, alle Außenräume (Schleife) |

**Welt 2**

| Kennung | Geräusch (Prompt) | Einsatz |
| --- | --- | --- |
| sand_schritte | Light footsteps walking slowly through dry loose desert sand, soft grainy crunch and shifting sand under each step, outdoors, no wind; one step cut out, at most 0.3 seconds | Max und Pixel laufen, Ägypten, Außenräume (Nil-Delta, Sphinx) |
| krokodil_platschen | Large crocodile head rising out of a river, heavy water splash and dripping, 2 seconds | Nil-Delta, Sobek hebt den Kopf aus dem Wasser |
| sanduhr | Fine sand trickling steadily through a large hourglass, soft continuous hiss, 3 seconds | Zeitfähre, während der Überfahrt; die Sanduhren an den drei Stegen benutzen |
| stein_schleifen | Stonemason chiseling and grinding a stone slab, scraping and tapping, 3 seconds | Grabhügel, der Steinmetz macht den Grabstein |
| diskus | Heavy bronze discus flying past, fast spinning whoosh, 1.2 seconds | Stadion, Diskuswurf im Finale des Fünfkampfs (auch Teller und Schallplatte) |
| hebel | Wooden catapult lever pulled back with a creak, then released with a springy wooden thwack, 1.5 seconds | Werkstatt, Katapult-Training: jeder Wurf am Hebel (AP-11) |
| stadion_jubel | Ancient stadium crowd cheering and applauding, large open-air crowd, seamless loop | Stadion, Raum-Atmosphäre (Schleife); als einzelner Jubel bei Treffern im Rede-Ringen, beim Treffer am Hebel und an der Ziellinie |
| badewanne | Metal crown dropped into a full bathtub, splash and water sloshing over the edge, 1.5 seconds | Archimedes' Werkstatt: Badewanne benutzen, Krone und Barren tauchen ein |
| w2_atmo | Quiet Mediterranean harbor outdoors, soft wind, gentle waves, distant gulls and cicadas, very soft, seamless loop | Grundatmosphäre Welt 2, alle Außenräume (Schleife) |

**Welt 3**

| Kennung | Geräusch (Prompt) | Einsatz |
| --- | --- | --- |
| regen_strasse | Heavy rain on a neon-lit city street at night, rain on pavement and puddles, distant traffic hiss, seamless loop | Unterstadt, Straße und Apothekengasse, Raum-Atmosphäre (Schleife) |
| telefonzelle | Old public phone booth telephone ringing with a mechanical bell, two rings, 3 seconds | Unterstadt (Realität), Telefonzelle: benutzen, und wenn sie klingelt |
| radiowecker | 1980s clock radio alarm beeping, then a tinny cheerful pop tune from a small speaker, 4 seconds | Stadtstraße (Simulation), Radiowecker benutzen |
| eieruhr | Mechanical wind-up kitchen egg timer ticking fast, then ringing its little bell, 4 seconds | Küche der Orakel-Oma, Eieruhr benutzen |
| schleusentor | Heavy hydraulic blast door opening, pneumatic hiss, metal clank and low rumble, 3 seconds | Laboreingang, die Panzertür rollt auf |
| terminal | Retro computer terminal, short series of keyboard taps and data beeps, 1.2 seconds | Terminals benutzen (Automat in der Apothekengasse, Widerstandsbasis, Kartenleser und Datenanschluss am Laboreingang, Büroturm) |
| laser | Laser security barrier humming, steady electric buzz with slight pulsing, seamless loop | Testkammer 2: Raum-Atmosphäre (Schleife) und Laser benutzen |
| gummihuhn | Rubber chicken toy squeezed, loud squeaky honk, 1 second | Gummihuhn: jede Benutzung und die beiden Tausche mit dem Huhn (Testkammern 2 und 3) |
| glitch | Short digital glitch, stuttering bitcrushed data burst, 0.8 seconds | Welt 3, jeder Tausch in der Code-Sicht |
| piepsi | Tiny cute robot speaking in fast rude beeps, chirps and whistles, 1.5 seconds | Laut von Piepsi statt einer Stimme |

**Welt 4**

| Kennung | Geräusch (Prompt) | Einsatz |
| --- | --- | --- |
| rauschen | Old analog TV static between channels, white noise hiss with faint crackle, seamless loop | Rauschen zwischen den Sendern, Raum-Atmosphäre (Schleife) |
| rueckspulen | VHS tape rewinding fast, high squealing whirr of the tape transport, 2 seconds | Fernbedienung, Taste Zurückspulen: jede Benutzung |
| pause | Cassette deck pause button clunk and the tape slowing down with a pitch drop, 1 second | Fernbedienung, Taste Pause: jede Benutzung |
| gluecksrad_ticken | Big game show prize wheel spinning, plastic flapper clicking fast then slowing down to a stop, 4 seconds | Glücksrad-Studio, das Rad benutzen |
| lachkonserve | 1990s sitcom studio audience laughing out loud, warm crowd laugh track, 3 seconds | Sitcom-Küche: „Jemand lacht“ bei der Ankunft, Lachkonserven-Maschine benutzen; ist der Jingle `lachkonserve` aus `audio/jingles/` |
| zombie | Cartoon zombie groan, low drawn-out moan, comedic not scary, 2 seconds | Musikvideo-Friedhof: Laut der Zombies statt einer Stimme, Zusammenstoß am Ende des Rhythmus-Minispiels |
| loewe | Lion roar, short and theatrical, slightly comic, 2 seconds | Tiertort Savanne, Laut des Löwen statt einer Stimme |
| takt | Single dry rimshot click, one hit, very short, 0.2 seconds | Rhythmus-Minispiel, jeder Schlag; entfällt, sobald `w4_mitternacht` den Takt selbst trägt |
| tanz_schritt | A child in rubber sneakers dancing on a shiny glossy disco dance floor, short sharp sneaker squeaks and light stomps on the smooth floor, indoor club, close; one squeak cut out, at most 0.4 seconds | Rhythmus-Minispiel, Max tritt gegen den Takt auf |
| comic_schlag | Cartoon anvil landing on someone, heavy metallic bonk with a springy boing, 1 second | Kapitolis, der Amboss trifft Pixel |
| lichtroehre | Fluorescent tube flickering on with a buzz, then swung through the air like a sword with a humming whoosh, 2 seconds | Lichtröhre Deluxe: jede Benutzung, auch der Röhren im Glücksrad-Studio, in der Savanne und in Kapitolis |
| muellpresse | Rusty trash compactor walls grinding together, metal creaking and plastic video cassettes crunching, 4 seconds | Kellerarchiv, Müllpresse: benutzen, und wenn die Wände sich bewegen |
| gong | One deep evening news gong hit ringing out, with faint TV static underneath, 3 seconds | Rauschen zwischen den Sendern, um acht |

**Grundatmosphäre:** Je Raum läuft eine leise Schleife unter der Musik, damit kein Raum tot klingt. Welche, steht beim Raum in der Welt-Tabelle (`atmo: <Kennung>` in `welten/*.yaml`, wie `musik`): `w1_atmo` und `w2_atmo`, in der Gegenwart `uhr_ticken`, am Supermarkt `kuehlregal`. Räume mit eigener Atmosphäre nehmen ihre statt der Grundatmosphäre (Taverne, Regen, Stadion, Rauschen, der Laser in Testkammer 2). `atmo: keine` heißt: nur Musik. Das gilt für die Innenräume von Welt 1 und 2 und für alle Räume von Welt 3 und 4 ohne eigene Schleife (das Brummen unter Synth- und TV-Musik wurde am 8. Dezember 2026 gestrichen). `tupfer: <Kennung>` setzt einen einzelnen Laut dazu, der alle 14 bis 32 Sekunden kommt (zurzeit nutzt kein Raum das; der Frosch am Wasserschloss wurde am 8. Dezember 2026 gestrichen). Die Schleife spielt `game/skripte/klang.gd` auf einem eigenen Abspieler, 14 dB leiser als Geräusche; die Datei muss nicht nahtlos sein, sie beginnt am Ende von vorn. `tools/pruefen.py` prüft, dass jedes `atmo` und `tupfer` in einer Tabelle oben steht.

## Sprachausgabe

**Umfang (grob geschätzt):** Das Skript hat 5.690 Zeilen, daraus werden 6.655 Audiodateien mit zusammen rund 527.000 Zeichen, im Schnitt 79 Zeichen je Datei (Stand 5. Dezember 2026; die aktuellen Zahlen druckt `python3 tools/skript_export.py`, die Liste steht in `export/audio-zeilen.csv`). Es sind so viele, weil Max und Pixel fast jeden Gegenstand zweimal kommentieren, dazu Pixel-auf-Mensch-Zeilen, Pools und Zwischenspiele. Bei drei bis fünf Versuchen pro Pointe sind das 1,5 bis 2,5 Millionen Zeichen, Voice-Design-Vorschauen nicht eingerechnet. Die Kosten nach Bedarf stehen im Abschnitt „Kosten“ unten (Stand 24. November 2026, gerechnet mit 516.000 Zeichen je Durchgang, also nah am heutigen Umfang). Neu gerechnet wird, wenn der echte Faktor mit den 450 Zeilen des Vertical Slice gemessen ist.

**Drei Möglichkeiten:**

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Vollvertonung | Wirkt wie ein großes Adventure, wichtig für Humor und Timing | Teuer bei Änderungen, viel Arbeit beim Anhören |
| Nur Zwischenszenen und Hauptfiguren | Ein Viertel der Kosten, Kommentare bleiben Text | Bruch zwischen vertonten und stummen Zeilen |
| Keine Stimmen, nur „Brabbel“-Laute pro Figur | Billig, charmant, keine KI-Offenlegung für Stimmen. Technik: je Silbe der Zeile ein kurzer Blip, zur Laufzeit aus dem angezeigten Text der gewählten Sprache erzeugt (keine fertigen Audiodateien, daher passt die Länge auch in der englischen Fassung), Grundtonhöhe und Tempo je Figur aus der Stimmen-Tabelle (Max tief und langsam, Toadi hoch und schnell); das Grundgerüst sieht den Haken dafür von Anfang an vor | Weniger Witz bei Pointen |

Empfehlung: erst ohne Stimmen entwickeln. Entschieden wird spätestens zu Beginn von Stufe 5 (Produktion, Meilensteine): ab etwa 10.000 Wunschlisten Vollvertonung, darunter Variante 2 mit Brabbel-Lauten für den Rest. Popochiu kann zu jeder Zeile eine Audiodatei abspielen; die Zeilen-IDs plane ich beim Skript von Anfang an mit ein.

**Stimmen (Voice Design, Sprache Deutsch):** Die Spalte „Figur“ nennt den Namen aus der Welt-Tabelle (in Klammern nur eine Erläuterung), „Kürzel“ das Sprecherkürzel der Zeilen-IDs. Dasselbe Kürzel kann in verschiedenen Abschnitten verschiedene Figuren meinen (MUT, SCH, GRI, MUS); dann entscheidet der Name. `NAR` steht für Regie- und Animationszeilen ohne Sprecher und wird nicht vertont.

| Figur | Kürzel | Prompt | Grundton |
| --- | --- | --- | --- |
| Max | MAX | German boy, 16, voice just broken, slightly hoarse mid-low pitch, standard German without dialect. Lazy, unhurried tempo, words a little slurred at the ends as if he just got off the sofa. Dry, deadpan teenage sarcasm in the style of a 1990s German comedy adventure dub: never shouts unless forced, punchlines delivered flat with a tiny pause before them, but real feelings break through clearly: panic, disgust, surprise, joy, embarrassment are played out audibly, like a comic radio play. Underneath, a warm, decent kid who cares about his grandpa | sixteen, snarky and insolent, cocky smirk in every line, talks back, mocking, never polite or well-behaved, lazy, big teenage reactions |
| Pixel | PIX | Big old tomcat talking through a cheap collar speaker: mature male voice, deep, smooth, slightly nasal, with a soft cat purr in rolled r's and stretched vowels. Standard German with a light Vorarlberg lilt. Aristocratic butler diction, slow and theatrical, treats everyone as staff, sighs at human stupidity, little hiss when offended, purrs when pleased. Vain and condescending, but a rare dry warmth slips through | aristocratic tomcat, purring vowels, theatrical sighs, wounded vanity |
| Opa (Konrad) | OPA | German man, about 75, warm raspy voice with a cheerful crack, standard German with a slight homely northern softness. Enthusiastic inventor who jumps from excitement to absent-minded pauses mid-sentence; laughs at his own ideas. Loving grandfather, a bit scatterbrained, quietly sad when his late-forgotten birthday promise comes up | warm, bubbly, scatterbrained, big emotional swings |
| Ramses | RAM | Regal god-king voice of an ancient pharaoh: deep, warm, sonorous, imperial and theatrical, slow stately pace, rolling vowels, speaks of himself with royal pride like an emperor addressing his people. Yet a nervous, indecisive man inside: occasional hesitations and a small wobble before he regains his royal composure | majestic pharaoh, stately, royal pride, nervous and indecisive underneath |
| Archimedes | ARC | Old Greek inventor, about 70, thin high voice, fast breathless speech, gets squeaky when an idea hits him. Constantly distracted by his own thoughts, mutters calculations | excited, breathless, distracted |
| Cicero | CIC | Pompous Roman orator, man around 50, big booming resonant voice, rolls his words, enjoys long sentences and dramatic pauses. Vain, theatrical, applauds himself | pompous, booming, oratorical |
| Leonidas | LEO | Young Spartan warrior, man in his 20s, loud rough voice, shouts almost everything like a drill sergeant, very short clipped sentences, chest voice, no subtlety at all. Comic because he is sincere | shouting drill sergeant, sincere, clipped |
| M.U.T.T.I. | MUT | Female computer voice, calm and synthetic, slightly metallic, perfectly even pitch. Speaks like a strict caring mother: sweet, patient, passive-aggressive, the friendlier she sounds the more dangerous | sweet synthetic mother, passive-aggressive, one crack of hurt |
| Schmidt (Agent) | SCH | Male agent, 40s, flat monotone voice, precise and emotionless, every word clipped, speaks in endless run-on sentences without taking a breath, a faint echo like in a concrete room | flat monotone, endless run-on, never breathes |
| Orakel-Oma | ORA | Old woman, about 80, soft crackling voice, cheerful and knowing, giggles quietly, speaks as if she already knows how the sentence ends | knowing, amused, crackling |
| Gerd Glück | GER | Game show host, man in his 50s, overexcited bright radio voice, big grin audible in every word, stretches vowels on prizes, fast patter | overexcited, showman, grinning |
| Erzähler (Tiertort Savanne) | ERZ | Elderly man, soft hushed nature-documentary narrator, calm, very slow and gentle, close to the microphone, admiration in every word | hushed documentary, slow, gentle |
| Zappmann | ZAP | Smooth TV showman, man in his 40s, velvety charming baritone, polished and cold underneath; later small, tired and lonely | velvety, charming, cold |
| Zeldina | ZEL | Young woman, about 20, bright clear voice, quick practical speech, a little bossy, confident fantasy heroine who laughs easily and teases Max | bright, practical, teasing, hands-on |
| Toadi | TOA | Small nervous man, squeaky high voice, out of breath, talks too fast, always on the edge of panic, little gasps between phrases | squeaky, panicky, breathless |
| Alwin (Grauwald) | ALW | Very old wizard, warm wobbly voice, slow and distracted, mixes up words, kind grandfatherly humming between thoughts | wobbly, slow, kindly confused |
| Gollo | GOL | Thin raspy creature voice, whispering, hisses on s sounds, switches between sly flattery and whiny self-pity | raspy hissing creature, sly salesman, then whiny |
| Moderwort (Lord) | MOD | Would-be dark lord, man in his 40s, nasal stuffed-up voice from hay fever, tries hard to sound menacing and deep, cracks into whining when embarrassed, sniffs | fake menacing, nasal, sniffly |
| Smaugi | SMA | Huge dragon, very deep soft voice, gentle and sentimental, slow, sniffles when moved, more teddy bear than monster | deep, gentle, sentimental |
| Humbert (Wirt) | HUM | Jolly heavyset innkeeper, loud warm voice, hearty laugh, talks about his swords like about his children | jolly, loud, hearty |
| Waldemar (Troll) | WAL | Huge bridge troll, very deep rumbling bass with chest resonance like a cave, slow, pedantic like a civil servant, quotes rules and paragraphs; secretly theatrical, bursts into musical pathos | huge troll bass, pedantic clerk, secret opera singer |
| Nachrichtensprecher (im Rauschen) | NSP | Calm formal news anchor, neutral male voice, very even, sounds far away through a radio (Funk-Filter in Audacity) | formal, neutral, distant |
| Oma | OMA | German woman about 75, firm clear voice, warm but strict, short sentences, never needs to raise her voice, a hint of amusement | firm, calm, quietly powerful, dry amusement |
| Mutter | MUT | Tired woman in her 40s after a late shift, soft warm voice, speaks quickly, affectionate sigh at the end of sentences | tired, warm, quick |
| Modell 08/15 (Roboter-Hausmeister) | HAU | Tinny old service robot, male, exaggeratedly polite, gentle Viennese accent and melody (the text is Viennese: Servus, Bursche), cosy and servile, flat clipped robotic rhythm with small mechanical stutters and hiccups between words, warm Viennese charm underneath; heavy robot filter | polite Viennese robot, servile, cosy, stuttering mechanical hiccups |
| Kalle | KAL | Nervous young resistance fighter, man about 20, quick cheeky voice, whispers as if always hiding, laughs at his own jokes | cheeky whispering rebel, giggles at own jokes |
| Herr Vier | VIE | Precise friendly man, sing-song counting rhythm, small pause before every number, delighted by order | sing-song, precise, delighted |
| Morphäus | MOR | Calm deep male voice speaking in riddles, long pauses, slightly amused, soft like a man in a cardigan | calm, deep, cryptic |
| Deckert | DEC | Gravelly tired detective, slow, narrates his own life in noir style, sounds like rain on a window | gravelly, noir, weary |
| Kommissar (Tiertort) | KOM | Gruff middle-aged German police inspector, dry and nasal, sighs between sentences, chews on every word | gruff, dry, sighing |
| Dr. Werbepause | WER | Hyperactive TV salesman, fast and loud, every sentence an exclamation, slightly hoarse from shouting prices | hyperactive, loud salesman |
| Hyäne | HYA | A female voice held unnaturally flat and serious, lips pressed, tiny suppressed squeaks between words; bursts into wild cackling only in the marked lines | suppressed giggles, forced serious |
| Hermes | HER | Smooth fast-talking young messenger, breathless from running, salesman charm, always in a hurry | fast, breathless, charming |
| Sphinx | SPH | Deep ancient female voice, very slow, bored and mysterious, sighs audibly at wrong answers, enjoys wordplay; the echo comes from the filter (stimmen.yaml), not from the voice | ancient, bored, mysterious, sly wordplay |
| Flimmer | FLI | Small cheerful voice made of TV static, crackly and bright, short bursts, pitch jumps like a bad signal, glitchy stutter added in Audacity | crackly, bright, jumpy |
| Nebet (Köchin) | NEB | Busy middle-aged cook, warm husky voice, talks fast while chopping, proud of every dish, tastes words like food | busy, warm, proud |
| Sobek (Fährkrokodil) | SOB | No words, only sounds: low contented crocodile rumbles, a happy snort and a slow yawn, like a big friendly dog; generated as sound effects, not speech | |
| Tiro | TIR | Quiet overworked scribe, thin precise voice, mumbles abbreviations, speeds up when nervous, clears his throat before lying | thin, mumbling, overworked |
| Hofkater | HOF | Proud Egyptian temple cat with a voice: lean male voice, cool and sharp, slightly hissing on s, formal and haughty like a priest, clearly brighter and snappier than Pixel; deflates into small and unsure when outdone. Hisses stay sound effects | haughty temple cat, cool, deflates when outdone |
| Brian | BRI | Exhausted ordinary young man, flat tired voice, relieved sighs, every sentence sounds like the end of a very long day | exhausted, flat |

**Nebenstimmen:** Alle übrigen Figuren mit Sprecherkürzel bekommen keinen eigenen Voice-Design-Prompt, sondern eine Variante einer Stimme oben (Tonhöhe und Tempo verändert, Filter in Audacity), Laute als Geräusch oder Brabbel-Laute. Abschnitt wie in den Welt-Tabellen.

| Kürzel | Figur | Abschnitt | Lösung |
| --- | --- | --- | --- |
| SCH | Schmied | welt-1 | Variante von Humbert (HUM), tiefer und langsamer |
| STA | Stabmacher | welt-1 | Variante von Alwin (ALW), schneller und weniger zittrig |
| ROT | Rotkäppchen | welt-1 | Variante von Zeldina (ZEL), höher und schneller |
| MAK | Maklerin | welt-1 | Variante von Zeldina (ZEL), tiefer, im Verkaufston |
| GRI | Grimmzahn | welt-1 | Variante von Gollo (GOL), tiefer und grimmiger, ohne Zischen |
| GO1 | Goblin 1 | welt-1 | Variante von Gollo (GOL), tiefer |
| GO2 | Goblin 2 | welt-1 | Variante von Gollo (GOL), tiefer und langsamer |
| MIN | Minka | welt-1 | Laute als Geräusch (Katzenfauchen und Schnurren wie bei Pixel), keine Worte |
| HUH | Huhn | welt-1 | Laute als Geräusch (Gackern, siehe Geräusche Welt 1) |
| ZIE | Schmiede-Ziege | welt-1 | Laute als Geräusch (Meckern, siehe Geräusche Welt 1) |
| XXL | XXL-Ziege | welt-1 | Laute als Geräusch (tieferes, langes Meckern) |
| SWA | Schwan | welt-1 | Laute als Geräusch (Fauchen) |
| BRU | Brunnen | welt-1 | Variante von M.U.T.T.I. (MUT), Ansagestimme, Schacht-Filter |
| GRA | Grammophon | welt-1 | Variante von Humbert (HUM), mit Trichter-Filter in Audacity |
| SPI | Spiegel | welt-1 | Variante von Moderwort (MOD), ohne Schnupfen, mit Glas-Hall |
| TUE | Geheimtür | welt-1 | Variante von Toadi (TOA), höher |
| FAE | Fährmann | welt-2 | Variante von Tiro (TIR), tiefer und langsamer |
| STM | Steinmetz | welt-2 | Variante von Leonidas (LEO), ruhiger |
| SCH | Schreiber | welt-2 | Variante von Tiro (TIR), höher |
| FAW | Fächerwedler | welt-2 | Variante von Ramses (RAM), tiefer |
| HIE | Hieron | welt-2 | Variante von Cicero (CIC), langsamer und königlich |
| GRI | Grieche | welt-2 | Variante von Leonidas (LEO), leiser |
| TOU | Tourist | welt-2 | Variante von Cicero (CIC), höher und schneller |
| TOI | Römische Touristin | welt-2 | stumm (spricht nicht), keine Stimme |
| PHI | Philosoph | welt-2 | Variante von Kommissar (KOM), lauter |
| MUS | Straßenmusiker | welt-2 | stumm (spricht nicht), keine Stimme |
| BE1 | Beamter 1 | welt-2 | Variante von Tiro (TIR), monoton |
| BE2 | Beamter 2 | welt-2 | Variante von Tiro (TIR), tiefer und monoton |
| SKR | Schildkröte | welt-2 | stumm (spricht nicht), keine Stimme |
| ZER | Zeremonienmeister | welt-2 | Variante von Cicero (CIC), feierlich |
| VOL | Ägypter | welt-2 | Variante von Ramses (RAM), tiefer; als Menge: zweite Fassung mit anderer Tonhöhe darunterlegen (von Hand) |
| WEI | Weinender Mann | welt-3 | Variante von Deckert (DEC), schluchzend |
| FRA | Frau mit Regenschirm | welt-3 | Variante von Orakel-Oma (ORA), jünger und schneller |
| MUS | Straßenmusiker | welt-3 | Variante von Morphäus (MOR), heller |
| AUT | Pastillenautomat | welt-3 | Variante von M.U.T.T.I. (MUT), blechern und kühler |
| REB | Rebellin | welt-3 | Variante von Kalle (KAL), weiblich und tiefer |
| REL | Rebell | welt-3 | Variante von Kalle (KAL), tiefer |
| PIE | Piepsi | welt-3 | keine Stimme, nur Pieptöne (siehe Geräusche Welt 3) |
| RAD | Radio | welt-3 | Variante von Nachrichtensprecher (NSP), mit Radio-Filter |
| KLO | Klon | welt-3 | Variante von Schmidt (SCH), etwas höher |
| TUR | Die Tür | welt-3 | Variante von Herr Vier (VIE), aufgeregt |
| BER | Bernd | welt-3 | Variante von Morphäus (MOR), tiefer |
| KUC | Kuckucksuhr | welt-3 | Variante von Orakel-Oma (ORA), höher, blechern |
| POR | Portalgerät | welt-3 | Variante von M.U.T.T.I. (MUT), Ansagestimme mit Elektronik-Filter |
| EXP | Trödel-Experte | welt-4 | Variante von Deckert (DEC), freundlicher |
| VAT | Sitcom-Vater | welt-4 | Variante von Humbert (HUM), mit Lachkonserve |
| SMU | Sitcom-Mutter | welt-4 | Variante von Mutter (MUT im Finale), lauter und fröhlicher |
| SOH | Sitcom-Sohn | welt-4 | Variante von Max (MAX), höher und frecher |
| LOE | Löwe | welt-4 | Laute als Geräusch (Brüllen), keine Worte |
| GEP | Gepard | welt-4 | Variante von Hermes (HER), noch schneller |
| GEI | Geier | welt-4 | Variante von Hyäne (HYA), eitel und langsamer |
| NAS | Nashorn | welt-4 | Laute als Geräusch (Schnarchen), keine Worte |
| FLA | Flamingos | welt-4 | Variante von Hyäne (HYA), höher, als Tratsch |
| ZOM | Zombie | welt-4 | Laute als Geräusch (Stöhnen, siehe Geräusche Welt 4) |
| GST | Geist | welt-4 | Brabbel-Laute („Buuh“), hoch und ängstlich |
| AGE | FBI-Agent | welt-4 | Variante von Kalle (KAL), paranoid und flüsternd |
| SIE | Super-Siegfried | welt-4 | Variante von Leonidas (LEO), schläfrig |
| FLE | Fledermann | welt-4 | Variante von Alwin (ALW), vornehm |
| WIL | Wonder-Wilma | welt-4 | Variante von Oma (OMA), energischer |
| EMP | Empfangsdame | welt-4 | Variante von M.U.T.T.I. (MUT), gelangweilt |
| SIC | Sicherheitsmann | welt-4 | Variante von Waldemar (WAL), knapp |
| WET | Wettkandidat | welt-4 | Variante von Toadi (TOA), etwas tiefer |

Opas Hologramm in Welt 3 ist Opas Stimme mit Funk-Filter und leichtem Rauschen in Audacity; Piepsi bekommt keine Stimme, nur Pieptöne. Pixels Kaskaden (zwei kurze Sprechblasen hintereinander, `05-spielsysteme.md`) werden als zwei Dateien erzeugt, damit die Pause dazwischen sitzt. Die Hyäne lacht nur in `W4_VERH_HYA_0350` und `W4_VERH_HYA_0400` (das sind die „marked lines“ ihres Prompts); alle anderen Zeilen bleiben flach und ernst, sonst verrät die Stimme das Rätsel.

## Vertonung mit dem Werkzeug

`tools/vertonung.py` erzeugt Stimmen, Sprechblasen und Geräusche über die API des Anbieters. Sebastian wählt nur noch aus: je Figur eine von drei Stimmen, bei Pointen eine von mehreren Fassungen, bei Geräuschen eine Variante. Es läuft auf dem PC mit dem eigenen API-Schlüssel als Umgebungsvariable (`ELEVENLABS_API_KEY`, `FISH_API_KEY`, `GEMINI_API_KEY`) und braucht `ffmpeg` (Windows: `winget install ffmpeg`).

| Datei | Inhalt | Wer schreibt |
| --- | --- | --- |
| `docs/04-audio.md` | Voice-Design-Prompts, Nebenstimmen als „Variante von …“, Geräusch-Prompts | von Hand (Besitzer) |
| `docs/audio/stimmen.yaml` | gewählte Stimme je Figur und Anbieter, Anbieter je Figur, Modelle, eigene Stimmen für Nebenfiguren, Filter je Abschnitt | Block `stimmen` das Werkzeug, Rest von Hand |
| `docs/audio/betonung/<Abschnitt>.csv` | Sprechanweisung und Zahl der Versuche je Zeilen-ID (Format in der `README.md` daneben) | Claude je Abschnitt nach dessen Review, Sebastian liest gegen |
| `docs/audio/vertont.csv` (entsteht mit der ersten Aufnahme, noch nicht vorhanden) | je fertiger Aufnahme Prüfsumme des Textes, Anbieter, Stimme, Anweisung | das Werkzeug |
| `arbeit/vertonung/` | Entwürfe, Versuche, Hörseite, Kostenprotokoll (nicht im Repo) | das Werkzeug |

**Ablauf:**

1. `python3 tools/vertonung.py vorschlagen --los` erzeugt je Figur ohne Stimme drei Vorschläge mit eigenen Zeilen als Probetext und schreibt `arbeit/vertonung/hoerseite.html`.
2. Hörseite im Browser öffnen, je Figur eine Nummer wählen, „Auswahl speichern“. Dann `python3 tools/vertonung.py uebernehmen` (nimmt die neueste `auswahl.json` aus Downloads). Die Stimme wird beim Anbieter gespeichert, ihre ID kommt nach `stimmen.yaml`.
3. `python3 tools/vertonung.py erzeugen --abschnitt P0` zeigt Zeichen und geschätzte Kosten; mit `--los` wird erzeugt. Zeilen mit einem Versuch kommen gleich nach `game/audio/stimmen/de/`, Zeilen mit mehreren auf die Hörseite. `--figur`, `--zeilen` und `--grenze` (Dollar) begrenzen einen Lauf.
4. `python3 tools/vertonung.py geraeusche --los` erzeugt alle fehlenden Geräusche aus den Tabellen oben in drei Varianten (ElevenLabs), Auswahl wieder über die Hörseite.
5. `python3 tools/vertonung.py` (läuft auch in der CI) prüft: jede Sprechblase hat eine Figur in den Stimmen-Tabellen, jede Sprechanweisung eine Zeile im Skript. Es meldet Aufnahmen, deren Text sich seither geändert hat; `erzeugen` macht genau diese neu.

**Englische Fassung (10.12.2026):** `python3 tools/vertonung.py --sprache en …` vertont den Text aus der Spalte „Text EN“ mit denselben Stimmen (Sebastian hat die Probe mit den deutsch entworfenen Fish-Stimmen am 10.12. abgenommen), Sprache `en` bei Fish, eigene Spalten „Betont EN“ und „Sprechtext EN“ in `docs/audio/betonung/`. Ablage: `game/audio/stimmen/en/`, `docs/audio/vertont-en.csv`, Arbeitsordner `arbeit/vertonung-en/`, Meister unter `assets/max/quelle/stimmen/en/`; danach `tools/mund_kurve.py --sprache en`. Die Fassungswahl gilt wie im Deutschen (Max Versuch 3, Pixel 2, Modell 08/15 1, Oma 2, Opa 1).

**Nachvertonung der Prüffunde (12.12.2026):** Nach den Textänderungen aus PR #120 sind alle betroffenen Gespräche als Ganzes neu vertont (DE 14, EN 50 Gespräche, 1.312 Blasen), damit Ton und Lautheit im Gespräch aus einem Guss sind, dazu 303 Einzelsätze. Bei Blasen, deren Stimme in allen Versuchen abwich, gab es bis zu zwei Nachbesserungsrunden mit Klangvorlage (Fish `references`, eine passende Blase derselben Figur aus demselben Gespräch, per MessagePack; kostet nichts extra) und teils milderer Anweisung nur für diese Versuche. Sebastian hat die Fassungen auf der Hörseite gewählt (Reiter „Prüffunde 12.12.“); danach sind die Übergänge geprüft (gleiche Figur höchstens 3 Halbtöne, Lautheit höchstens 2 LU zur Nachbarblase): 49 Blasen bekamen einen besser passenden vorhandenen Versuch, 13 wurden neu aufgenommen, bei 65 ist die Lautheit beim Übernehmen angeglichen. Kosten Fish gesamt 9,42 $. Arbeitsdateien und Skripte liegen lokal unter `arbeit/prueffunde-2026-12-12/`.

**Englische Nebenfiguren vom 10.12. (12.12.2026):** Die übrigen 191 Zeilen aus dem ersten Reiter der Hörseite, die im Spiel noch fehlten, sind nach Messung übernommen (Sebastian: „die Vorschläge passen soweit“). Jeder Versuch ist gegen die vorige und nächste Blase im Spiel (Lautheit höchstens 2 LU), die nächste Blase derselben Figur (höchstens 3 Halbtöne) und den Maßstab der Figur gemessen (Tonhöhe höchstens 4 Halbtöne, Tempo höchstens 40 %, Klangfarbe höchstens 4,5); der am besten passende Versuch wurde übernommen. 70 Zeilen mit abweichender Tonhöhe oder Klangfarbe bekamen je 4 Versuche mit Klangvorlage (nächste Blase derselben Figur), 15 davon noch einmal 6 Versuche mit der typischsten Aufnahme der Figur als Vorlage und milderer Anweisung. 118 der 191 Zeilen passen voll, bei 27 ist die Lautheit beim Übernehmen angeglichen. Kosten Fish 0,54 $.

**Anbieter je Figur:** `anbieter` in `stimmen.yaml` ist der Standard, `anbieter_je_figur` nennt Ausnahmen. Eingestellt (Sebastian, 6.12.2026): Alle Figuren sprechen mit Fish Drama 3, nachdem dessen Proben deutlich besser klangen (vorher, 24.11.: Max, Pixel und Opa mit ElevenLabs). Gewählt: Max „sebi“, Opa „Freundlicher Opa“ (Bibliotheksstimmen); Pixel soll eine Mischung aus „Stoische Gewohnheiten“ und dem Kater „Lauser“ mit Vorarlberger Färbung werden, das geht nur als eigene Stimme (Stimmentwurf). Varianten folgen ihrer Hauptfigur (der Sitcom-Sohn als Variante von Max spricht also mit „sebi“). `vorschlagen` und `erzeugen` wählen den Anbieter je Figur selbst; `--anbieter` überschreibt das für einen Lauf, etwa für den Blindtest. Beide Anbieter laufen durch dieselbe Lautheitsangleichung, ein Unterschied im Klang bleibt trotzdem möglich und gehört in den Blindtest.

**Nebenfiguren:** Eine „Variante von …“ spricht mit der gewählten Stimme der Hauptfigur. Tonhöhe, Tempo und Filter (Hall, Funk, Blech, Trichter) setzt ffmpeg danach, Wörter wie „schläfrig“ oder „flüsternd“ werden zur Sprechanweisung. Was das Werkzeug nicht kann (Flimmers Stottern), meldet die Prüfung zum Nacharbeiten in Audacity. Trägt eine Variante nicht, kommt die Figur unter `eigene_stimme` in `stimmen.yaml` und bekommt eigene Vorschläge (Rebellin ist schon eingetragen). Laute, Brabbel-Laute und stumme Figuren werden nicht gesprochen.

**Zwei Fassungen (Sebastian, 6.12.2026):** Ins Repo und ins Spiel kommt eine kleine Fassung (Ogg Vorbis, mono, 24 kHz, q2; `vertonung.py verkleinern` bringt schon übernommene Dateien darauf). Die beste Qualität liegt außerhalb des Repos als FLAC-Meister (verlustfrei, mit allen Filtern) unter `assets/max/quelle/stimmen/de/<ID>.flac`; `uebernehmen` legt ihn mit an, `vertonung.py meister` holt ihn für ältere Läufe nach. Fish liefert dafür WAV; der Prolog wurde noch als MP3 (128 kbit/s) geholt, seine Meister kommen aus diesen MP3s. Für die Veröffentlichung werden die Spieldateien aus den Meistern hochwertig neu kodiert.

**Pausen und Tempo:** „…“ im Satz geht bei Fish (Drama 3) als `[pause]` raus, am Anfang oder Ende einer Zeile fällt es weg. Ein Grundtempo je Figur steht unter `tempo` in `docs/audio/stimmen.yaml` (ffmpeg `atempo`, Tonhöhe bleibt, Varianten erben es); Archimedes spricht mit 0,85 langsamer; Ramses braucht mit seiner neuen Stimme keine Verlangsamung.

**Sprechanweisungen:** Englische Stichworte je Zeile in `docs/audio/betonung/`. Ohne Eintrag nimmt das Werkzeug, was die Regie-Spalte hergibt (flüstert, ruft, seufzt …). ElevenLabs bekommt sie als Audio-Tags (`[bored] [sighs]`), Fish in eckigen Klammern, Gemini als Stil zusammen mit dem Figuren-Prompt. Geschrieben werden sie je Abschnitt erst nach dessen Review, weil jede Textänderung eine bezahlte Aufnahme wertlos macht.

**Kosten (API-Preise nach Bedarf, Stand 24. November 2026):** Grundlage sind 516.000 Zeichen Sprache je Durchgang (bei Fish 531.000 UTF-8-Bytes), 71 Geräusche mit je 3 Varianten (etwa 10 Minuten) und rund 48 Minuten Musik (30 Raum-Schleifen zu 90 Sekunden, 3 Lieder, Stings und Jingles). „Günstig“ heißt jede Zeile und jedes Stück einmal, „realistisch“ jede Zeile im Schnitt zweimal und jedes Stück dreimal, „hoch“ jede Zeile dreimal.

| Preis | Einheit |
| --- | --- |
| ElevenLabs TTS v4 | 80 $ je Mio. Zeichen |
| ElevenLabs Soundeffekte | etwa 0,12 $ je Minute |
| ElevenLabs Musik | etwa 0,14 $ je Minute |
| Fish S2.1 Pro / Drama 3 | 15 $ / 50 $ je Mio. UTF-8-Bytes (Drama 3 bis 14.12.2026 für 10 $); Stimmentwurf 0,01 $; Abo-Credits gelten nicht für die API |
| Gemini 3.8 Flash TTS | 0,50 $ je Mio. Text-Tokens und 9 $ je Mio. Audio-Tokens (25 je Sekunde), ab 1.1.2027 das Doppelte; nur 30 feste Stimmen |
| VoxCPM2, Stable Audio Open, ACE-Step (lokal) | 0 $, nur Strom und Zeit |

| Mischung (Stimmen + Geräusche und Musik) | Günstig | Realistisch | Hoch |
| --- | --- | --- | --- |
| Alles ElevenLabs | 49 $ | 104 $ | 145 $ |
| **Eingestellt:** Max, Pixel, Opa mit ElevenLabs, alle anderen mit Fish Drama 3, Geräusche und Musik ElevenLabs | 47 $ | 99 $ | 137 $ |
| Fish Drama 3 + ElevenLabs | 36 $ | 76 $ | 102 $ |
| Fish S2.1 Pro + ElevenLabs | 17 $ | 39 $ | 47 $ |
| Gemini (Preis ab 2027) + ElevenLabs | 25 $ | 54 $ | 71 $ |
| Fish Drama 3 + lokal | 28 $ | 54 $ | 81 $ |
| Alles lokal | 0 $ | 0 $ | 0 $ |

Entschieden wird nach dem Klang in einem Blindtest mit 20 Zeilen von Max, Pixel und Opa aus dem Vertical Slice (unter 10 $), nicht nach dem Preis; der Unterschied zwischen den Cloud-Mischungen liegt für das ganze Spiel unter 100 $. Der Anbieter `test` erzeugt ohne Kosten einen Ton, um den Ablauf zu prüfen.

### Lokale Modelle (geprüft am 24. November 2026)

| Anbieter im Werkzeug | Modell | Lizenz | Kann | Grenzen |
| --- | --- | --- | --- | --- |
| `voxcpm` | VoxCPM2 von OpenBMB, 2 Mrd. Parameter, etwa 8 GB Grafikspeicher | Apache-2.0, kommerziell frei | Deutsch, Stimme per Beschreibung, dann Klonen mit Regie in Klammern je Zeile, 48 kHz | Ergebnisse schwanken zwischen Läufen (Karte empfiehlt 1–3 Versuche); deutsche Qualität gegenüber ElevenLabs ungeprüft |
| `stableaudio` | Stable Audio Open 1.0 über `diffusers`, bis 47 Sekunden | Stability AI Community License: frei bis 1 Mio. $ Jahresumsatz, vorher bei Stability registrieren, „Powered by Stability AI“ in die Credits | Geräusche, Atmosphären, Einzeltöne | Schwächer als ElevenLabs; Modell auf Hugging Face freischalten und `huggingface-cli login` |

Bei VoxCPM2 ist die gewählte Stimme eine kurze Aufnahme: `docs/audio/stimmproben/<Figur>.flac` mit ihrem Text daneben (`.txt`). Jede Zeile wird aus ihr geklont, die Sprechanweisung steht in Klammern davor, zum Beispiel `(bored, sighs)Und ich bin ziemlich sicher …`. Die Stimmproben kommen ins Repo, damit die Stimme bei jedem Lauf gleich bleibt.

Nicht kommerziell nutzbar und deshalb nicht eingebaut: F5-TTS (auch die deutschen Feintunings), XTTS-v2, MiraToffel, Fish S2 lokal, Higgs Audio, VibeVoice; für Geräusche AudioGen, TangoFlux, MMAudio, AudioLDM2 und Tango 2. Weitere deutsche Kandidaten mit freier Lizenz, falls VoxCPM2 nicht trägt: Qwen3-TTS (Apache-2.0) und Kartoffelbox (deutsches Chatterbox, MIT, Laut-Tags wie `<chuckle>`).

**Einrichtung auf dem PC (Radeon, Windows):** Keins der Modelle nennt AMD ausdrücklich; PyTorch mit ROCm läuft aber unter Windows (dieselbe Grundlage wie ComfyUI Desktop). Ablauf:

1. Python 3.12 und eine eigene Umgebung: `py -3.12 -m venv C:\cq-audio`, dann `C:\cq-audio\Scripts\activate`.
2. PyTorch mit ROCm nach der Anleitung von AMD installieren ([ROCm: PyTorch und ComfyUI](https://rocm.docs.amd.com/en/docs-7.9.0/install/pytorch-comfyui.html)).
3. `pip install voxcpm diffusers soundfile pyyaml`. Danach prüfen, dass pip PyTorch nicht durch die CUDA-Fassung ersetzt hat: `python -c "import torch; print(torch.cuda.is_available(), torch.version.hip)"` muss `True` und eine HIP-Version zeigen. Sonst Schritt 2 wiederholen.
4. Erster Lauf mit einer Figur: `python tools/vertonung.py vorschlagen --anbieter voxcpm --figur Max --los`. Beim ersten Mal lädt das Modell (einige GB).

Geräusche ergänzen sich mit CC0-Sammlungen: Klicks, Schritte und UI-Töne sind dort oft besser als jede KI.
