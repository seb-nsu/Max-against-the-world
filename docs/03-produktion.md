# Produktion: Was noch fehlt und wie du mit KI baust

Diese Datei sammelt alle Absprachen zu Technik, Grafik und Audio an einer Stelle; die Details stehen in den Grafik-Dateien (`grafik/`) und in `04-audio.md`.

## Absprachen auf einen Blick

| Bereich | Entscheidung | Warum |
| --- | --- | --- |
| Spielart | 2D-Point-and-Click, Räume frontal mit leichter Tiefe (Figuren werden nach hinten kleiner), zwei spielbare Figuren (Max und Pixel) | Klassische Adventure-Ansicht, wenig Zeichenarbeit, passt zu KI-Hintergründen |
| Engine | Godot 4 mit dem Plugin Popochiu | Kostenlos, Popochiu bringt Räume, Hotspots, Inventar, Dialoge und Speichern für Point-and-Click mit |
| Auflösung | 640×360 Pixel, ganzzahlig skaliert: 3-fach auf 1920×1080, 4-fach auf 2560×1440, 6-fach auf 3840×2160; breite Räume bis 1280×360. Festgelegt am 10. November 2026 nach dem ersten Anspielen (vorher 480×270, das in WQHD nicht ganzzahlig aufgeht); die Zahl steht zentral in `tools/aufloesung.py` | Gespielt wird vor allem am Laptop und Rechner; 640×360 skaliert glatt auf Full HD, WQHD und 4K und zeigt mehr Details |
| Palette | Endesga 32 von Lospec als gemeinsame Grundpalette für Figuren, Gegenstände und Oberfläche, mit festgelegten Zusatzfarben je Welt und Figur; Hintergründe je Raum 32 eigene Farben. Die gültige Regel steht in `grafik/00-stil-und-werkzeuge.md` (Palette) | Bilder aus verschiedenen Quellen passen zusammen. Stand 5. Dezember 2026 (Codex-Review): Figurenbögen mit Kostümen, Requisiten und Sonderposen haben mehr Farben als die Grundpalette; geprüft wird die unverkleidete Figur im Raum |
| Programmierung | Claude schreibt alle Skripte (GDScript) | Du konzentrierst dich auf Grafik, Laufbereiche und Testen |
| Grafik | KI-gestützt: Hintergründe mit Gemini und `tools/pixelieren.py`, Figuren, Posen und Gegenstände mit Gemini (auch über Meshy), Gänge von Menschen aus Meshy-Bewegungen mit dem Teile-Rig (`tools/lauf_rig/`), Nacharbeit in Aseprite (Ablauf in `grafik/00-stil-und-werkzeuge.md`; Retro Diffusion ist seit 14. November 2026 nur Ersatzweg) | Schnell und einheitlich; Nacharbeit hält die Qualität |
| Audio | KI-gestützt: ElevenLabs für Stimmen, Geräusche und Musik, ACE-Step lokal für Musik-Experimente, Audacity für Nacharbeit | Ein Abo deckt fast alles ab, lizenzrechtlich sauberer als Suno |
| Parodien | Keine geschützten Namen, Logos oder Figurendesigns; bekannte Zitate erlaubt, wenn sie als Anspielung erkennbar sind; Parodienamen nie im Titel, Store-Text, Tags, Trailer oder Screenshots; Toadi und Zeldina erscheinen in keinem Marketing-Material (auch nicht in Kapselbildern und Social Media), der Abspann-Pilz wird vor dem Trailer-Schnitt geprüft; Rechtscheck der Namen in `01-konzept.md` | Rechtliche Sicherheit, eigene Witze statt Kopien |
| KI-Offenlegung | Steam-Formular für KI-Inhalte ausfüllen (Grafik, Musik, Stimmen); jede Erzeugung im KI-Protokoll festhalten; Strategie, Formularangaben und Store-Text unter „KI-Offenlegung“ weiter unten | Pflicht auf Steam, Nachweis bei Rückfragen |
| Vorgehen | Erst ein Vertical Slice (Prolog und Rätsel 1 bis 4 aus Welt 1: 12 Räume, 13 Figuren, etwa 450 Zeilen), dann die Demo mit ganz Welt 1 für die Steam-Seite, dann Serienproduktion; Stufen unter Meilensteine | Früh testen, ob Rätsel und Witz funktionieren |
| Veröffentlichung | Ein Spiel mit kostenloser Demo (Prolog und Welt 1) statt verkaufter Episoden; die frühere Idee, Prolog und Welt 1 vorab als eigene Episode zu verkaufen, ist damit verworfen (8. November 2026) | Eine Demo sammelt Wunschlisten ohne Bruch; vier Episoden wären vier Veröffentlichungen mit je eigener Steam-Seite |
| Hauptfiguren | Max, Pixel und Opa entstehen als KI-Entwurf und werden in Aseprite Pixel für Pixel von Hand nachgezogen; alle anderen Figuren KI mit Nacharbeit | Mittelweg zwischen „Hauptfiguren ganz von Hand“ und der freigegebenen KI-Pipeline; die drei Figuren sind in jedem Screenshot und tragen die Store-Seite. Für Pixels Posen darf ein freies Katzen-Asset (CC0) nur als Anschauung neben dem Bild liegen; seine Pixel werden nicht übernommen |
| Umfang | Etwa 8 Stunden Spielzeit, 53 Rätsel, 3 Zwischenspiele (Rückkehren nach Welt 1 bis 3, das Packen ist jeweils eingebaut; laut Skript 229 Zeilen, Budget 200) und ein Finale in acht Abschnitten (328 Zeilen, Budget 320; Stand 11. November 2026; Budgets in `05-spielsysteme.md`, Umfang); der Vertical Slice dauert etwa 40 Minuten | Richtwert für Zeitplan, Zeilenbudget und Steam-Seite; 8 bis 12 Minuten je Rätsel sind klassisch |

## System 1: Godot und Popochiu

| Thema | Absprache |
| --- | --- |
| Version | Godot 4.7.2 (stabil, 18. August 2026) mit Popochiu 2.2.1 (18. Oktober 2026), geprüft am 9. November 2026. Popochiu 2.2 hat Godot 4.7 als Standardziel; Godot 4.8 ist noch Beta und kommt nicht in Frage. Während des Projekts nicht wechseln; nur Fehlerkorrekturen innerhalb von 4.7.x und 2.2.x, jeweils erst in einem eigenen Git-Zweig testen; Popochiu hat zwischen Minor-Versionen das GUI-Vorlagensystem geändert |
| Pixel-Einstellungen | Viewport 640×360, Stretch-Modus „canvas_items“ mit Pixel-Einrasten (Text in voller Auflösung, `05-spielsysteme.md`), ganzzahlige Skalierung, Texturfilter „Nearest“; richte ich beim Projektstart ein |
| Aufbau | Ein Popochiu-Raum pro Szene; Hintergrund, Laufbereich, Hotspots, Props mit Zuständen, Regionen für Größenwechsel |
| Mechaniken | Figurenwechsel (alle Welten), Zeitfähre (Welt 2), Code-Sicht und Ebenenwechsel (Welt 3), Fernbedienung und Genre-Zustände (Welt 4); alle auf einem gemeinsamen Zustandssystem (Objektzustände per Overlay umschalten, Code-Sicht und Fernbedienung auf derselben Grundlage), gebaut in Stufe 1 |
| KI-Anbindung | Claude Code auf deinem PC plus Godot-MCP-Server: Coding-Solo (kostenlos) für den Anfang, GDAI MCP (19 $ einmalig) sobald Claude Screenshots braucht |
| Arbeitsteilung | Claude legt Räume an, importiert Bilder, schreibt Skripte und behebt Fehler; du ziehst Laufbereiche und Hotspot-Umrisse mit der Maus nach und spielst |
| Sicherung | Git mit GitHub ab dem ersten Tag, Git LFS für die Ordner audio/ und concepts/ (GitHub-LFS-Kontingent prüfen); nach jedem fertigen Raum ein Stand |
| Lernen | Godot-Dokumentation „Dein erstes 2D-Spiel“, die Popochiu-Dokumentation und deren Beispielprojekt, Einsteigervideos von Brackeys und GDQuest auf YouTube; Ziel ist, den Editor zu verstehen, nicht selbst zu programmieren |

## System 2: Grafik mit KI

| Schritt | Werkzeug | Absprache |
| --- | --- | --- |
| Konzeptbild | ChatGPT oder Gemini | Baustein KONZEPT voranstellen, 16:9; bei Hintergründen ist es die Vorlage für das Spielbild (nächste Zeile), bei Figuren nur Anschauung |
| Hintergründe | Gemini, dann `tools/pixelieren.py` (seit 10. November 2026); Ersatzweg Retro Diffusion, Modell `rd_plus__environment` | Konzeptbild in voller Größe mit `tools/pixelieren.py` auf 640×360 und 32 Farben umwandeln, danach Nacharbeit von Hand (`grafik/00-stil-und-werkzeuge.md`) |
| Figuren | Gemini (Chat, `gemini-bild` oder über Meshy), dann `tools/figur.py sprite` | Erst eine Seitenansicht festlegen, dann als Referenz für alles Weitere |
| Animationen | Gänge von Menschen: Meshy-Bewegung plus Teile-Rig aus dem gemalten Sprite (`tools/lauf_rig/`); Posen: Posenbögen aus Gemini; Zwischenbilder, Reden und kleine Bewegungen in Aseprite und per Code | Nie direkt aus Gemini (CLAUDE.md); 8 Bilder, automatische Prüfung |
| Gegenstände | Gemini, dann `tools/figur.py gegenstaende` | Sammelbilder, dann ausschneiden und auf 48×48 bringen |
| Oberfläche | Claude in Aseprite | Rahmen und Knöpfe; Schrift immer von Hand |
| Nacharbeit | Aseprite (auch über den Aseprite-MCP) | Palette anwenden, Freistellen, Laufbereich frei lassen, Text von Hand setzen |

**Lokal oder Cloud:** Die lokale Retro-Diffusion-Erweiterung für Aseprite kostet einmalig 65 $ (Lite 20 $) und braucht keine Credits. Sie enthält aber nicht das große Standardmodell der Website und keine Animationen. Die Website rechnet mit Credits ab und ist für Figuren und Animationen nötig. Die Bilder darfst du kommerziell nutzen. Deine Radeon 7900 XT: Laut deiner Info läuft die lokale Version inzwischen auch unter Windows auf AMD; auf der Produktseite steht in einem Entwickler-Kommentar noch „nur Linux“. Vor dem Kauf die Demo testen. Empfehlung: Cloud für Figuren und Animationen, lokal für Hintergründe, Umfärben und Freistellen.

**Regeln:** Prompts nach den Bausteinen in `grafik/00-stil-und-werkzeuge.md`; keine Schrift im Bild erzeugen; jedes Asset auf die gemeinsame Palette bringen; Dateinamen wie `w1_bg_taverne.png`; jede Erzeugung mit Prompt und Datum im KI-Protokoll. Das KI-Protokoll hat die Spalten Datum, Werkzeug und Modell, Prompt, Referenzen, Datei, Status (ok, leer, verworfen), Kosten, Freigabe, Nacharbeit und „Ähnlichkeitsprüfung ok“ (`tools/ki_protokoll.py`, seit 03.12.; der Gemini-MCP schreibt seine Zeilen selbst, Chat- und Meshy-Erzeugungen werden damit eingetragen, `summe` zeigt den Verbrauch je Freigabe aus `docs/ki-freigaben.csv` und meldet ab 70 %). Die letzte Spalte ist Pflicht bei allen Parodiefiguren und -orten (zum Beispiel Morphäus, Agent Schmidt, Toadi, Zeldina, Hausmeister 08/15): Das Bild neben das Original legen; wirkt es wie eine Kopie statt wie eine Anspielung, neu erzeugen oder von Hand umzeichnen und das im Protokoll vermerken.

**Sicherung der Originale (seit 2. Dezember 2026, AP-00, WF-15):** `E:\Claude\Spiele-Basis\assets\max` (bis 4.12.2026 `E:\Game Engine\Grafiken`, 4,7 GB) wird täglich nach `E:\Claude\Backup\Grafiken` kopiert (Ziel von Sebastian). Das Skript `tools/sicherung/originale_sichern.ps1` übernimmt neue und geänderte Dateien und löscht im Ziel nie etwas; Protokoll in `E:\Claude\Backup\sicherung.log`. Eingerichtet als geplante Aufgabe „Couch Quest Sicherung“ (Befehl im Kopf des Skripts). Quelle und Ziel liegen auf derselben Platte: Das schützt gegen versehentliches Löschen, nicht gegen einen Plattenausfall. Für den Fall das Ziel später auf eine zweite Platte stellen oder den Drive-Spiegel aus `Spiele-Basis\werkzeuge` nutzen (nur auf Sebastians Anweisung). Nach dem Umzug die geplante Aufgabe mit dem neuen Skriptpfad neu anlegen. Lauf-Rig und Bein-Prüfung liegen seit demselben Tag im Repo (`tools/lauf_rig/`), nicht mehr nur auf dem PC.

**Umfang der Grafik** (gezählt aus den Grafik-Dateien unter `grafik/`, Stand 8. November 2026; nach jeder Welt neu zählen):

Die Welt-Tabellen führen am 11. November 2026 58 Räume, 131 Figuren, 111 Gegenstände und 14 Nahansichten. Die Tabelle unten ist damit noch nicht neu gerechnet; bei den Figuren liegt sie zu niedrig.

| Asset | Stückzahl | Werkzeug | Zeit je Stück | Summe |
| --- | --- | --- | --- | --- |
| Hintergründe | etwa 80 (58 Räume in den Welt-Tabellen plus etwa 20 Zustandsvarianten) | Konzeptbild, `tools/pixelieren.py`, Aseprite | 3 bis 6 h | 240 bis 480 h |
| Figurensprites mit Gehen, Stehen, Sprechen | etwa 105 (Prolog 7, W1 22, W2 26, W3 22, W4 27) | Retro Diffusion Cloud, Aseprite | 3 bis 4,5 h | 315 bis 473 h |
| Sonderanimationen | etwa 60 | `rd_advanced_animation__custom_action` | 1 h | 60 h |
| Effekte | etwa 25 | Baustein EFFEKT | 0,5 h | 13 h |
| Inventar-Icons | etwa 150 | Sammelbilder, Aseprite | 20 Minuten | 50 h |
| Nahansichten | 15 (Prolog 2, W1 4, W2 3, W3 5, W4 1 Programmzeitschrift; Liste in `welten/*.yaml`) | Baustein HINTERGRUND, Schrift von Hand | 3 h | 42 h |
| UI-Panels | etwa 12 | `rd_pro__ui_panel` | 2 h | 24 h |
| Summe Grafik |  |  |  | rund 800 bis 1.150 h (bei 320×180 waren es 600 bis 800 h; die Zeiten je Stück sind für 480×270 um etwa die Hälfte erhöht geschätzt, weil die Nacharbeit mit der Fläche wächst, das Erzeugen aber nicht; für 640×360 ist die Summe noch nicht neu geschätzt) |

**Stand 5. Dezember 2026 (Codex-Review):** Die Schätzung oben stammt aus der Planung vor dem Bau und rechnet mit Retro Diffusion. Inzwischen sind alle Welten mit Grafik gebaut (Gemini, Meshy, Aseprite); als verbleibende Arbeit taugt die Summe nicht, sonst zählt Gebautes doppelt. Den Restaufwand besser an einem fertigen Abschnitt nach dem ersten Fremdtest messen (`offene-punkte.md`, S6).

## System 3: Audio mit KI

| Aufgabe | Werkzeug | Absprache |
| --- | --- | --- |
| Stimmen | ElevenLabs, Voice Design | Stimmen per Beschreibung erfinden, keine echten Stimmen klonen; erst erzeugen, wenn das Skript fertig ist |
| Geräusche | ElevenLabs Sound Effects, CC0-Sammlungen | Mehrere Varianten pro Geräusch, die beste behalten |
| Musik | ElevenLabs Music, ACE-Step 1.5 lokal in ComfyUI (eingerichtet 05.12.2026) | Leitmotiv pro Welt abwandeln; drei gesungene Stücke mit Rätselfunktion; kein Suno |
| Nacharbeit | Audacity | Loops schneiden, Lautstärke angleichen, Funk- und Radio-Filter |
| Umfang Stimmen | Entscheidung spätestens zu Beginn von Stufe 5 | Ab etwa 10.000 Wunschlisten Vollvertonung, darunter Hauptfiguren vertont und der Rest als Brabbel-Laute (siehe Markt); alle Zeilen bekommen trotzdem von Anfang an IDs |

## Kosten

| Posten | Kosten | Wann |
| --- | --- | --- |
| Godot, Popochiu, Git, Audacity, ACE-Step | kostenlos | sofort |
| Aseprite | etwa 20 $ einmalig | sofort |
| Meshy | Credits nach Verbrauch (Bilder 3 bis 9 Credits, Rig und Bewegungen je Figur etwa 20); jede Ausgabe nach Freigabe in `ki-freigaben.csv` | laufend |
| Gemini-API (`gemini-bild`) | je Bild; nach Freigabe in `ki-freigaben.csv` | laufend |
| Retro Diffusion | nicht mehr geplant (seit 14. November 2026 nur Ersatzweg, nichts gekauft) | – |
| GDAI MCP | 19 $ einmalig, optional | wenn Claude Screenshots braucht |
| ElevenLabs | ab 6 $ im Monat; für die Vollvertonung etwa vier Monate Pro (rund 400 $ nach der alten Schätzung, eher mehr; Rechnung in `04-audio.md`, Sprachausgabe) | Geräusche und Musik laufend, Stimmen am Ende |
| Steam-Veröffentlichung | 100 $ Gebühr pro Spiel | vor der Steam-Seite |
| Claude-Abo | 100 bis 200 $ im Monat; über 30 Monate 3.000 bis 6.000 $ | laufend, größter Posten |
| ChatGPT oder Gemini | etwa 20 $ im Monat in den Grafikphasen | Konzeptbilder je Welt |
| Muttersprachler für die englische Fassung | 300 bis 800 € freiberuflich | Stufe Finale und Politur |
| Anwaltsstunde für Figurenliste, Titel und die F- und T-Stellen im [Anspielungsregister](anspielungsregister.md) | 200 bis 350 € | vor der Steam-Seite |
| Gesamt über die Laufzeit | etwa 5.000 bis 9.000 $ | Grundlage für die Entscheidung Demo statt Episode |

Preise Stand November 2026, laut [Retro Diffusion auf itch.io](https://astropulse.itch.io/retrodiffusion) und den Quellen in `04-audio.md`.

## Meilensteine und Stundenbudget

**Stand 11. November 2026:** Der Bau ist dem Plan voraus. Prolog, Welt 1 bis 4, die drei Zwischenspiele und das Finale sind als Graubox durchspielbar, mit Hilfe-Pfote, Speichern, Menüs, englischer Fassung und automatischen Tests (Stand-Absätze unten). Die Stufen 1 und 2 sind bis auf den Test mit fünf Fremden erledigt, aus den Stufen 3 bis 5 der Bau aller Welten. Die drei Minispiele (Hebel, Rede-Ringen, Zombie-Tanz) haben eigene Spielflächen mit Platzhaltergrafik. Offen sind je Abschnitt Grafik, Audio und der Test mit Fremden, dazu die Steam-Seite.

**Was je Abschnitt noch offen ist** (Stückzahlen aus `welten/*.yaml` und `04-audio.md`; Zustandsvarianten, Animationen und Stimmen kommen dazu). Dauer und Stunden je Zeile sind noch nicht neu geschätzt; das legt Sebastian fest.

| Abschnitt | Grafik | Audio | Danach |
| --- | --- | --- | --- |
| Prolog und Gegenwart | 3 Räume, 3 Figuren, 6 Gegenstände, 2 Nahansichten; Hauptmenü und Oberfläche | Titelthema, `gegenwart`, `zappomat`; 16 Geräusche der Bedienung, 13 für Max, Pixel und die Gegenwart | Test mit fünf Fremden (Prolog und Welt 1 bis Rätsel 4) |
| Welt 1 | 14 Räume, 29 Figuren, 25 Gegenstände, 4 Nahansichten | 7 Musikstücke, 8 Geräusche, Goblin-Arbeitslied und Waldemars Nummer | Demo und Steam-Seite |
| Welt 2 | 11 Räume, 29 Figuren, 43 Gegenstände, 3 Nahansichten | 4 Musikstücke, 8 Geräusche | Grafik für Hebel und Sandgrube (Minispiele), Test |
| Welt 3 | 12 Räume, 24 Figuren, 14 Gegenstände, 4 Nahansichten | 5 Musikstücke, 12 Geräusche | Test |
| Welt 4 | 14 Räume, 31 Figuren, 17 Gegenstände, 1 Nahansicht (Programmzeitschrift) | 9 Musikstücke, 14 Geräusche, Dr. Werbepauses Jingle | Tempo der Musik ins Rhythmus-Minispiel eintragen, Test |
| Zwischenspiele und Finale | 4 Räume, 15 Figuren, 6 Gegenstände | `finale_maschine`, `finale_geburtstag`, `werbeblock`, Abspann | Sprachausgabe oder Brabbel entscheiden, Steam-Einreichung |

**Neu gerechnet am 14. November 2026 (Engpass: Bildkontingent in Gemini).** Gebaut ist alles als Graubox; Prolog und Welt 1 haben echte Grafik, Welt 2 ist spielerisch fertig mit 13 eingebauten Figuren. Der Einbau eines Bildes dauert Minuten bis eine Stunde und läuft parallel; die Dauer bestimmt fast nur, wie viele Bilder Sebastian am Tag in Gemini erzeugen kann. Gerechnet wird mit 30 Prozent Wiederholungen (misslungene Posen, Korrekturrunden) und einem Tag Einbau und Prüfung je Abschnitt nach dem letzten Bild.

| Abschnitt | Bilder aus Gemini (mit Wiederholungen) | Inhalt |
| --- | --- | --- |
| Prolog und Welt 1 | etwa 30 | 22 Posenbögen (`fertige-prompts` im Dokument „benötigte Bilder“) |
| Welt 2 | etwa 65 | rund 20 Hintergründe, 12 Figurenblätter, 17 Posenbögen |
| Welt 3 | etwa 75 | 12 Räume mit Varianten, 24 Figuren, Posenbögen |
| Welt 4 | etwa 90 | 14 Räume mit Varianten, 31 Figuren, Posenbögen |
| Zwischenspiele, Finale, Steam | etwa 30 | Varianten des Dachbodens, Finale-Figuren, Kapselbild und Key-Art |
| **Gesamt** | **etwa 290** | |

| Bilder je Tag | Grafik fertig (alle Welten) | Steam-Seite möglich | Demo (Prolog und Welt 1 mit Audio) |
| --- | --- | --- | --- |
| 10 | Ende Dezember 2026 | Anfang Dezember 2026 | Januar 2027 |
| 20 | Mitte Dezember 2026 | Ende November 2026 | Dezember 2026 |
| 30 | Anfang Dezember 2026 | Ende November 2026 | Dezember 2026 |

Annahmen: Start der Bildarbeit am 15. November 2026, Reihenfolge Welt 1, 2, 3, 4, Finale. Die Steam-Seite braucht den bestandenen Test mit fünf Fremden (Prolog und Welt 1) und fünf echte Screenshots; der Test ist eine Woche nach den Welt-1-Posen möglich. Audio (Musik mit ACE-Step, Geräusche, Stimmen oder Brabbel) braucht kein Gemini und läuft parallel, geschätzt zwei Wochen für Prolog und Welt 1, danach je Welt eine Woche. Die Veröffentlichung hängt nicht mehr am Bau, sondern an Wunschlisten: Demo zum Steam Next Fest im Februar 2027, Veröffentlichung frühestens im Frühjahr 2027 nach Politur, Fremdtests je Welt und Prüfung der englischen Fassung.

Ausweichen, wenn das Kontingent bremst: Bilder über das Gemini-Tool (`gemini-bild`, API, kostet je Bild, ohne Tageslimit des Chats) oder Meshy (3 bis 9 Credits je Bild, Stand 2.571 Credits) für Posenbögen; Varianten eines Raums als Umfärbung mit `tools/stimmung.py` statt neuer Bilder; Tiere und kleine Figuren aus vorhandenen Bögen zusammensetzen.

**Plan vom 9. November 2026 (vor dem Bau der Graubox):** Die Tabelle unten bleibt als Messlatte stehen. Ihre Dauern und Stundenbudgets enthalten den Bau der Welten, der schon erledigt ist; für Grafik und Audio allein sind sie zu hoch und müssen neu geschätzt werden. Fünf Stufen mit Dauer, Stundenbudget und einer Regel, wann umgesteuert wird. Nach jeder Stufe Ist und Plan vergleichen und die nächste Stufe neu schätzen. Der Umfang des Spiels bleibt dabei fest; umgesteuert wird am Ablauf, nicht an den Rätseln.

| Stufe | Dauer | Ergebnis | Stundenbudget | Umsteuern, wenn |
| --- | --- | --- | --- | --- |
| 1 Grundgerüst | 4 Wochen | Godot und Popochiu eingerichtet, Git mit LFS, gemeinsames Zustandssystem, Figurenwechsel, Speichern, Nahansicht, Notizbuch, tr() in allen Texten, Dachboden mit Platzhaltergrafik; Prüfskript für die Skript-Tabellen (Zeilenlänge, doppelte IDs, Zehnerschritte, Sprecherliste; A1, A2) und Konsistenz-Check der Rätsel-Dateien (Benötigt und Belohnung, Sackgassen, falsche Verweise; A13) laufen bei jedem Push in GitHub Actions (A7); dazu ein automatischer Speichern/Laden-Test und ein Rundreise-Test (A4): Spielstand an jeder Stelle speichern, laden und vergleichen | 60 h | Der Figurenwechsel läuft nach vier Wochen nicht: Popochiu-Version prüfen, dann Hilfe im Popochiu-Discord holen |
| 2 Vertical Slice | 8 Wochen | Prolog und Welt 1 Rätsel 1 bis 4: 12 Räume, 13 Figuren, etwa 450 Zeilen, Platzhalter erlaubt; fünf Fremde testen mit Telemetrie-Log; die Hinweis-Datei der Hilfe-Pfote wird automatisch aus Skript und Rätseltabelle erzeugt (A14) | 120 h | Tester lösen Rätsel 1 bis 4 mit Hinweisen nicht in 40 Minuten: Hinweise und Hotspots nachbessern, bevor Grafik in Serie geht |
| 3 Demo Welt 1 | 6 Monate | Prolog und Welt 1 komplett mit fertiger Grafik und Audio, Zwischenspiel 1, Steam-Seite mit Demo online | 350 h | Mehr als 9 Monate: Zeitplan der Welten 2 bis 4 neu rechnen und Prompt-Vorlagen verbessern |
| 4 Welten 2 bis 4 | je 5 bis 7 Monate | Eine Welt je Stufe mit Rückkehr, Packszene und Test; Reihenfolge 2, 3, 4 | je 300 h | Eine Welt dauert mehr als 9 Monate: Ablauf prüfen (Automatisierung, Sammelbilder, Wiederverwendung), nicht die Rätselzahl |
| 5 Finale und Politur | 3 Monate | Finale, Abspann, Übersetzung, Sprachausgabe oder Brabbel, Errungenschaften, Barrierefreiheit, Steam-Einreichung | 180 h | Die Entscheidung Vollvertonung oder Brabbel fällt spätestens am Anfang dieser Stufe |

Welche Automatisierung in welche Stufe gehört, steht unter Automatisierung.

**Stand Stufe 1 (9. November 2026):** Godot 4.7.2 mit Popochiu 2.2.1 eingerichtet (`game/`, Anleitung in `game/README.md`). Der Prolog ist als Graubox mit Platzhaltergrafik durchspielbar: drei Räume, P1 bis P3, alle Zeilen über Zeilen-IDs und tr(), Hilfe-Pfote mit Stufen und Wartezeiten, Notizbuch-Ziele, Nahansicht Kalender, Speichern (Autospeicher, F5/F9, 12 Plätze, JSON mit Versionsnummer). Räume, Hotspots und Ansehen-Zeilen entstehen aus Welt-Tabelle und Skript (`tools/godot_raeume.py`, A5 als Vorlage), die Popochiu-Objekte legt ein Editor-Plugin headless an. Ein Headless-Test spielt den Lösungspfad mit Speichern/Laden-Rundreise nach jedem Schritt (A3 für den Prolog, A4) und läuft in GitHub Actions (A7, ohne Export-Build). Offen: Git LFS, Hauptmenü und Optionen, Prüfung „Zeilen im Code ohne Skripteintrag“ (A2, Code-Hälfte), KI-Protokoll (A11, seit 03.12.2026 gebaut: `tools/ki_protokoll.py`).

**Stand Vertical Slice (9. November 2026):** Welt 1 bis Rätsel 4 ist als Graubox im Stil des Prologs durchspielbar: Das Ende des Prologs führt mit Reisetasche, Notizbuch, Opas Zettel und Thunfischdose auf den Dorfplatz (Ankunft). Gebaut sind neun Räume (Dorfplatz, Taverne, Schmiede, Zauberstab-Laden, Hoggelwarz, Troll-Brücke, Wasserschloss, Zauberwald, Bergwerk), R1a bis R4c mit echtem Figurenwechsel (Minka), Ziegen als Begleiter, Ziegisch-Übersetzung, Pixel-Feld in der Inventarleiste, Ansehen-Wiederholung und erschöpfte Gespräche nach `05-spielsysteme.md`. Rätsel ab R5 bleiben gesperrt (Pfote und Notizbuch schweigen dazu), spätere Räume erscheinen nur als gesperrter Ausgang. Der Headless-Test spielt Prolog und Welt 1 bis R4 in beiden Varianten mit Rundreise nach jedem Schritt, auch mit Pixel als aktiver Figur. Offen: echte Grafik und Audio, der Test mit Fremden, die Lücken G9 bis G18 in `offene-punkte.md`.

**Stand Graubox Welt 1 (9. November 2026):** Ganz Welt 1 ist als Graubox durchspielbar, R5 bis R13 mit den fünf neuen Räumen Luftschloss, Turmkeller, Abstellkammer 1, Smaugis Abstellkammern und Thronsaal. Rätsel 10 geht über Weg A (Leuchttrank, Ketchup-Unterschrift) oder Weg B (Zeldina bietet Grimmzahn den Hausmeister-Posten an, Grimmzahn folgt). Zeldina folgt ab R9. Nach R13 und dem Abschluss landet Max in Zwischenspiel 1 auf dem Dachboden und gibt Opa das Drachenei. Zwischenspiel 1 ist ganz gebaut: freie Phase mit Fundkiste und Opas Gesprächsbaum, Reisetasche am Drehknopf, Opas Abschied und Kanal 7; danach endet der Ausbaustand mit einer Meldung, weil Welt 2 noch nicht gebaut ist. Der Headless-Test spielt Prolog, Welt 1 mit beiden Wegen (über einen Zwischenstand vor R10) und Zwischenspiel 1 bis Kanal 7, mit Rundreise nach jedem Schritt. Die Funde G9 bis G26 sind gegen Spielablauf, Ton und Bedienung geprüft und eingetragen; offen sind noch G17, G18 und G21 (`offene-punkte.md`); G26 ist mit dem Bau von Zwischenspiel 1 entschieden. Sprechende Dinge (Brunnen, Grammophon, Geheimtür, Spiegel) sprechen mit Blase über dem Objekt, das Passwort entsteht Teil für Teil in der Dialogauswahl. Test: 666 Prüfungen im Testmodus, 665 mit echtem Ablauf, 0 Fehler.

**Stand Testbuild und Telemetrie (9. November 2026, A9):** Der Testbuild für Linux und Windows entsteht aus `game/export_presets.cfg` (Feature-Tag `cq_testbuild`), lokal oder über den Workflow „Testbuild“ in GitHub Actions (von Hand gestartet, Builds als Artefakte); der lokale Export mit den Vorlagen 4.7.2 lief für beide Plattformen. Im Testbuild fragt das Spiel beim ersten Start, ob es ein anonymes Protokoll schreiben darf; mit Zustimmung schreibt es je Sitzung eine JSON-Lines-Datei (Räume mit Zeit, Rätselschritt offen und gelöst, Hinweisstufen mit Wartezeile, Fehlklicks je Objekt, Ersatzzeilen, Klicks ins Leere, Gesprächsoptionen, Speichern und Laden). Tester öffnen den Ordner über die Einstellungen und schicken die Datei; einen Upload gibt es noch nicht. `tools/telemetrie_auswertung.py` macht daraus einen Bericht je Schritt und Rätsel mit den Zielwerten, `test/beobachtungsbogen.md` ist der Bogen je Tester. Der Headless-Test prüft das Protokoll mit: 710 Prüfungen im Testmodus, 709 mit echtem Ablauf, 0 Fehler. Offen: der Test mit fünf Fremden, ein Blick auf den Build am Bildschirm (Popochiu meldet beim Start Fehler in seinen Editor-Skripten, das Spiel läuft headless trotzdem), Upload und Web-Export (A8).

**Stand Menüs und Audio-Gerüst (10. November 2026):** Das Spiel startet im Hauptmenü (Fernseher mit fünf Kanälen, seit den Errungenschaften sechs, Epilepsie-Hinweis beim ersten Start). Esc öffnet das Pausemenü, sofern nichts läuft; Speichern und Laden zeigen zwölf Plätze mit Vorschaubild, Ort, Welt, Spielzeit und Datum, beim Laden dazu Schnell- und Autospeicher. Die Optionen haben fünf Reiter (Audio, Anzeige, Spiel, Steuerung, Barrierefreiheit) und gelten sofort; große Schrift und dauerhafte Hotspots wirken schon. Das Audio-Gerüst ruft Musik je Raum, Jingles, Geräusche und Stimmen über IDs auf; Dateien muss man nur in die Ordner legen (`04-audio.md`, Im Spiel), `tools/audio_liste.py` zeigt den Stand. Ein eigener Headless-Test prüft Optionen, Klang, Hauptmenü, Pausemenü und Fortsetzen. Offen: Grafik für Menü und Fernseher, Musik und Geräusche selbst, die Wirkung von Wackeln, Flackern und Farbenblind-Hilfe (kommt mit den Effekten).

**Stand Ton (11. November 2026):** Jeder Klang aus `04-audio.md` hat seinen Einsatz im Spiel: 70 Geräusche (mit Schritten, Lauten statt Stimme und den Schleifen der Atmosphäre), 6 Jingles und 35 Musikstücke. Je Raum läuft eine leise Atmosphäre unter der Musik (`atmo:` in der Welt-Tabelle). Das Finale hat seine zwei Stücke, am Supermarkt läuft kein Stück. Die Einsätze stehen als Tabellen in `game/skripte/klang_einsatz.gd`. Bis die Dateien da sind, spielen Platzhalter-Töne; die echten Dateien kommen nur noch in die Ordner unter `game/audio/`. `tools/audio_liste.py --pruefen` meldet jede Kennung, die im Dokument steht und im Spiel fehlt, und umgekehrt.

**Stand Errungenschaften, Barrierefreiheit und Controller (10. November 2026):** Die 13 Errungenschaften schalten sich aus dem Zustand frei, bleiben über alle Spielstände und gehen an Steam, sobald GodotSteam eingebunden ist; das Hauptmenü zeigt sie als fünften von sechs Kanälen. Das ganze Spiel geht mit Gamepad und Steam Deck: Zeiger mit Einrasten, Steuerkreuz springt zwischen Hotspots, Menüs über den Fokus. Beim Zeigen der Hotspots stehen ihre Namen dabei. Wackeln, Flackern und Farbsymbole laufen über `CQEffekte` und beachten die Optionen. Offen: vier Schalter, die Welt 3, Welt 4 und das Finale setzen müssen (`05-spielsysteme.md`, Errungenschaften), Errungenschaften in Steamworks anlegen, GodotSteam einbinden, Steam-Input-Glyphen.

**Stand Durchsicht aller Welten (10. November 2026):** Prolog bis Finale laufen im Testmodus ohne Fehler durch; Welt 2 und Welt 3 haben jetzt eigene Headless-Tests, die auch in GitHub Actions laufen. Ein Abgleich zwischen Skript und Spiel fand viele Zeilen, die nie vorkamen; sie sind eingebaut, übrig sind nur markierte Reservezeilen. Behoben sind außerdem der hängende Übergang von Welt 3 zum Dachboden, die vier Nahansichten in Welt 3, die sich nie öffneten, und die Reihenfolge von Vorstellung und Einstieg bei mehreren Figuren. 151 neue Zeilen geben einzeiligen Dialogoptionen in Welt 2 bis 4 einen Nachsatz. Die Funde G27 bis G30 sind am selben Tag erledigt; `tools/abdeckung.py` prüft seitdem in GitHub Actions, dass jede Skriptzeile im Spiel vorkommt.

**Stand zweite Runde (10. November 2026):** Welt 1, Prolog, Zwischenspiele und Finale haben dieselbe Rundung bekommen wie Welt 2 bis 4 (52 neue Nachsätze für einzeilige Optionen). Das Spiel ist nicht mehr stumm: Ohne Dateien brabbeln die Figuren, und Geräusche und Jingles kommen als erzeugte Platzhalter-Töne (`04-audio.md`). Der Web-Testbuild (A8) entsteht über den Workflow „Testbuild“ und läuft im Browser ohne Installation; in Chromium sind Start, Menü und Prolog geprüft. Dabei fielen zwei Fehler auf und sind behoben: Beim ersten Start schien der Epilepsie-Hinweis durch die Telemetrie-Frage, und das Platzhalterbild des Wohnzimmers zeigte schon im Prolog „Kuchen“, „Girlande“ und „Geschenke“ (verriet das Ende; Hotspots mit `versteckt: true` im Layout werden nicht mehr ins Bild gemalt). Danach (zweiter Teil des Tages): Die Wettkampftage in Welt 2 und der Kekse-Bonus im Finale haben Hinweise, vorher blieb die Pfote dort stumm; G17, G18 und G21 sind abgeschlossen; der Screenshot-Regressionstest (A16) läuft über alle 55 Räume; die englische Fassung ist im echten Spiel durchgesehen (Glossar vereinheitlicht: Gerald, Zappi's Dollhouse, M.O.T.H.E.R., Paw and Order; Weltnamen im Spielstand übersetzt; Controller-Hilfe und Spielstand-Kacheln passen jetzt auch auf Englisch). Die englische Fassung (A12) ist vollständig: alle 5.284 Skriptzeilen, Systemzeilen und Menüs sind übersetzt, im Optionsmenü umschaltbar. Offen ist nur noch, dass ein Muttersprachler die Witze prüft.

**Stand dritter Nachtrag (11. November 2026):** Die englische Fassung ist einmal ganz gelesen und vereinheitlicht; feste Begriffe und Tonfall stehen in `05-spielsysteme.md`. Alle Schalter tragen das Präfix ihres Abschnitts. Die Spielstände haben dafür Version 3, ältere werden beim Laden umgewandelt (`game/skripte/cq_save_load.gd`, Test in `welt_3_anspiel`). Der Web-Testbuild ist in Chromium bis ins Pausemenü gespielt: „Hauptmenü“ lädt die Seite neu, das Spiel steht wieder im Hauptmenü, und der Spielstand ist noch da. Der Test fand zwei Fehler, die auch am Rechner galten und behoben sind. Der erste Raum nach dem Hauptmenü saß um 160×90 Pixel verschoben, weil Popochius Kamera noch die Grenzen aus ihrer Szene hatte. Und das Hauptmenü zeigte Godots eigene Schrift statt Pixelify Sans und Nunito. Die Tests liefen bisher am Hauptmenü vorbei oder prüften das Bild nicht; `menues` prüft jetzt beides. Popochiu meldet im Export weiter rund hundert Fehler in seinen Editor-Skripten; das Spiel läuft trotzdem. Für Grafik und Ton sind am selben Tag zusätzliche Werkzeuge geprüft, entschieden ist davon nichts (`grafik/00-stil-und-werkzeuge.md`, `04-audio.md`, `offene-punkte.md` P12 und P13).

Bei 10 bis 15 Stunden pro Woche sind das rund drei Jahre, bei 20 Stunden gut zwei. Die Stundenbudgets sind Messlatten, keine Versprechen; die Grafikstunden aus der Zähltabelle stecken darin.

**Puffer und Termin für die Steam-Seite (Schätzung vom 9. November 2026, wird später festgelegt):** Auf jede Stufe kommen 20 Prozent Puffer: Grundgerüst 5 statt 4 Wochen, Vertical Slice 10 statt 8 Wochen, Demo Welt 1 gut 7 statt 6 Monate, Welten 2 bis 4 je 6 bis 8,5 statt 5 bis 7 Monate, Finale und Politur knapp 4 statt 3 Monate. Ohne Puffer ergibt das 27 bis 33 Monate, mit Puffer 32 bis 40 Monate.

Die Steam-Seite geht online, sobald der Vertical Slice bestanden ist und ein fertiges Kapselbild und fünf echte Screenshots aus Welt 1 vorliegen, geschätzt im Monat 7 bis 9 nach Projektstart. Die Demo folgt am Ende von Stufe 3 (etwa Monat 10 bis 11) und zielt auf das nächste Steam Next Fest (Februar, Juni oder Oktober). Beispiel bei Projektstart im Januar 2027: Steam-Seite im Herbst 2027, Demo zum Next Fest im Februar 2028, Veröffentlichung zwischen Herbst 2029 und Frühjahr 2030. Die Seite hätte damit gut zwei Jahre, um Wunschlisten zu sammeln. Dieses Beispiel rechnet noch mit dem Bau der Welten ab Januar 2027; neu gerechnet am 14. November 2026 oben unter „Neu gerechnet“.

## Automatisierung

Sechzehn Ideen aus dem Gutachten vom 8. November 2026 (A1 bis A16), mit Nutzen, Aufwand (Tage für Claude und Sebastian), Risiko und Stufe. Die Pflichtteile stehen zusätzlich in den Meilensteinen. Schon vorhanden (Stand 9. November 2026): `tools/pruefen.py` prüft die Dokumente selbst, also Welt-Tabellen, Lösbarkeit, Verweise, Zeilen-IDs, Sprecher und Zeilenlänge im Skript. Das deckt A13 und die Dokument-Hälfte von A2 ab; die Prüfung der Export-CSV und des Godot-Codes kommt in Stufe 1 dazu.

| Nr. | Was | Nutzen | Aufwand | Risiko | Stufe | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Skript-Pipeline: Skript-Tabelle → Prüfskript → Godot-Übersetzungs-CSV (ID, de, en) → Zeilen-ID-Liste für Audio | hoch | 1 bis 2 | niedrig | 1 | Pflicht; ohne sie keine Übersetzung und keine Vertonung. Zuerst bauen, mit dem Prolog als Testdaten |
| A2 | Prüfregeln: Zeilen über 120 Zeichen, doppelte IDs, IDs ohne Zehnerschritt, Sprecher nicht in der Liste, Pixel-Zeile vor P1 ohne Bedingung, Zeilen im Code ohne Skripteintrag und umgekehrt | hoch | 0,5 | niedrig | 1 | Dokument-Teil läuft schon in `tools/pruefen.py`; Code-Abgleich folgt |
| A3 | Godot headless: automatischer Rätsel-Durchlauf (Lösungspfad als Skript, danach Prüfung aller Schalter) | hoch | 3 bis 5, dann 0,5 je Welt | mittel (Popochiu ist nicht für Headless gebaut, Zwischensequenzen) | Machbarkeit in 1 an P1, vollständig in 2 | Die Logik des Entwurfs prüft schon `tools/pruefen.py` außerhalb von Godot (Lösbarkeit aus den Welt-Tabellen); A3 prüft zusätzlich, ob der gebaute Code dieselbe Logik hat. Lösungspfad aus den „benötigt“-Feldern ableiten. Zeigt die Machbarkeit an P1 zu viel Aufwand, bleibt es beim Schalter-Test ohne Zwischensequenzen |
| A4 | Speichern/Laden-Test nach jedem gelösten Schritt plus Rundreise-Test (speichern, laden, vergleichen) | hoch | 1 | niedrig | 1 | Pflicht; der Test enthält auch den Fall „Tausch-Budget in Welt 3 verbraucht“ |
| A5 | Parallele Claude-Agenten je Raum (Rätsel, Grafikliste und Skript des Raums → Hotspots, Props, Dialoge) | hoch | 1 für die Vorlage | mittel (Stil-Drift, Konflikte an Inventar und Schalterliste) | 4 | Zuerst ein Generator, der aus Welt-Tabelle und Skript-CSV (A1) die `.gd`-Grundgerüste je Raum mit Hotspots und den Popochiu-Aufrufen (`await C.Max.say()` usw.) erzeugt; Agenten ergänzen danach nur Rätselbedingungen und Sonderfälle. Ein Agent je Raum, gemeinsame Dateien nur in einem Integrations-Durchgang, jeder Agent liefert seinen A3-Test mit; Welt 1 noch der Reihe nach bauen |
| A6 | Audio-Pipeline: Skript-CSV → ElevenLabs-API (Stimme je Sprecher, Regie als Stil-Hinweis) → Dateiname = Zeilen-ID → Audacity-Batch (normalisieren, Stille trimmen) → Import | hoch | 2 | mittel (Kosten bei versehentlichem Mehrfachlauf) | Technik in 2 mit 20 Zeilen, Vollvertonung in 5 | Erzeugt nur Zeilen mit Status „final“, für die es noch keine Datei gibt |
| A7 | GitHub Actions bei jedem Push: Prüfskript, Godot-Export headless, Rätsel-Test, spielbarer Build als Artefakt | hoch | 1 bis 2 | niedrig | 1 | Pflicht, sobald A2 und A3 laufen |
| A8 | Web-Export (HTML5) für Testspieler per Link, privat auf itch.io | hoch | 0,5 | mittel (SharedArrayBuffer-Header, Audio-Autoplay im Browser, Popochiu im Web-Export erst prüfen) | 2 | Kein Download, kein Installer |
| A9 | Telemetrie im Testbuild: Zeit je Rätselschritt, Hinweisstufen, Fehlklicks je Hotspot, Ersatzzeilen; Upload als JSON, Auswertung per Skript | hoch | 2 | niedrig (nur anonym und mit Zustimmung im Testbuild) | 2 | Ziel: kein Schritt über 10 Minuten im Median, Stufe 3 bei unter 20 Prozent der Tester. Gebaut (Stand oben): Protokoll als JSON-Lines-Datei, die Tester selbst schicken; Upload später |
| A10 | Grafik-Batch: Prompt-Tabelle → Retro-Diffusion-API → Palettize auf die Welt-Palette → Zuschnitt → Dateiname nach Schema → Eintrag ins KI-Protokoll | mittel | 2 bis 3 | mittel (API-Kosten bei Fehlläufen, Nacharbeit bleibt Handarbeit) | 3, sobald der Stil mit dem ersten Sprite-Paar steht | Lohnt für Gegenstände und Deko-Sammelbilder; bei Hintergründen und Figuren nur Protokoll und Palettize automatisieren |
| A11 | KI-Protokoll automatisch: jedes Werkzeug-Skript (A6, A10) schreibt seine Zeile in eine CSV, Export für das Steam-Formular | hoch | 0,5 | niedrig | 1 | Spalten wie unter System 2; Nacharbeit und Ähnlichkeitsprüfung bleiben Handeinträge |
| A12 | Englische Fassung: EN-Spalte per Claude aus der CSV mit Kontext (Art, Auslöser, Regie), Längenprüfung in EN, Eigennamen-Glossar (Spielsysteme) | hoch | 1 plus Übersetzungsläufe | mittel (Wortspiele) | Technik früh, Inhalt in 5 | Englische Fassung fest beschlossen; Muttersprachler prüft die Witze |
| A13 | Konsistenz-Check der Dokumente: Abhängigkeiten, Sackgassen, Verweise | mittel | 1 | niedrig | 1 | Läuft als `tools/pruefen.py` (siehe oben) |
| A14 | Hinweis-Datei (`game/daten/hinweise/<abschnitt>.json`, erzeugt von `tools/spieldaten.py`) aus Skript und Rätseltabelle erzeugen statt von Hand pflegen | mittel | 1 | niedrig | 2 | Hält Hinweise, Notizbuch-Ziele und Schalter gleich |
| A15 | Playtest-Auswertung per Claude: Telemetrie-JSON plus Beobachtungsbogen → Bericht je Rätsel mit Vorschlag | mittel | 0,5 | niedrig | 3 | Erst sinnvoll, wenn A9 Daten liefert |
| A16 | Screenshot-Regressionstest: rendert jeden Raum beim ersten Betreten und vergleicht mit einer Referenz | niedrig bis mittel | 1 | niedrig | 4 | Gebaut (10. November 2026): `game/tests/bildschirm_vergleich.gd`, 55 Räume, Referenzen in `tests/bildschirm/referenz/`, eigener Job in GitHub Actions (Anleitung in `game/README.md`) |

Nicht automatisieren: Laufbereiche, Hotspot-Umrisse, Freigabe der Pointen und die Nacharbeit der Hintergründe.

## Was noch fehlt

| Baustein | Was zu tun ist | Wer |
| --- | --- | --- |
| Dialog-Skript | Alle Zeilen von Max, Pixel und den Figuren, jede mit fester ID für Übersetzung und Sprachausgabe; dazu Kommentare für „Benutze X mit Y“, die nicht gehen. Geschrieben für alle Abschnitte (`skript/*.md`) | erledigt; du kürzt und prüfst den Ton |
| Schrift | Nunito (OFL) für Text im Spiel, Pixelify Sans (OFL) für Titel; festgelegt am 9. November 2026, Lizenzen in `licenses/` (`05-spielsysteme.md`, Schrift) | erledigt |
| Menüs und UI | Hauptmenü, Pausemenü, Speichern und Laden mit Vorschaubild, Optionen in fünf Reitern, Hotspot-Anzeige; gebaut am 10. November 2026 (`05-spielsysteme.md`, Bildschirme), Grafik fehlt noch | erledigt (Platzhaltergrafik) |
| Hinweis-System | Der Pfoten-Hilfeknopf aus dem Prolog: drei Stufen pro Rätsel, vom Wink bis zur Lösung. Für alle Abschnitte gebaut, die Hinweis-Dateien entstehen aus Skript und Rätseltabelle | erledigt |
| Speichern | Spielstand mit Inventar, Rätsel-Fortschritt und aktueller Figur. Gebaut: Autospeicher, F5/F9, zwölf Plätze | erledigt |
| Übersetzung | Englisch verdoppelt den Markt auf Steam; alle Texte ab Tag 1 über tr() und Zeilen-IDs, keine festen Strings im Skript; Eigennamen-Glossar in `05-spielsysteme.md` | Englische Fassung fest beschlossen (9. November 2026); Claude übersetzt aus der Skript-CSV mit Glossar (A12), Muttersprachler prüft Witze |
| Testen | Ab dem Vertical Slice Fremde spielen lassen. Der Build schreibt ein Telemetrie-Log (Raum, Rätsel, Zeit, Hinweisstufe, Klicks ins Leere); dazu ein Beobachtungsbogen je Tester mit Zielwerten: Rätsel unter 12 Minuten, höchstens eine Hinweisstufe 3 je Welt, jeder Witz mindestens einmal gelacht | du und Testspieler |
| Steam-Seite | Kapselbilder in mehreren Formaten, 5+ Screenshots, Trailer, Beschreibung, KI-Offenlegung; Seite früh online stellen, um Wunschlisten zu sammeln | du, Claude hilft bei Texten |
| Rechtliches | Rechtscheck der Namen (`01-konzept.md`) vor jeder Welt durchgehen; Markencheck des Titels „Couch Quest – Max against the worlds“ in DPMAregister, EUIPO eSearch und der Steam-Suche vor der Steam-Seite, Ergebnis mit Datum hier eintragen (Stand 9. November 2026: Websuche erledigt, Registersuche offen. Kein Videospiel namens „Couch Quest“ auf Steam gefunden; der Name ist aber belegt durch eine Live-Gameshow „Couch Quests“ auf Twitch und YouTube, Social-Media-Konten „Couch Quest“ und „Couch Quest Gaming“ sowie einen Möbelhändler in den USA. Die Suche in DPMAregister und EUIPO eSearch nach „Couch Quest“ in den Klassen 9, 28 und 41 fehlt noch); eine Anwaltsstunde für Figurenliste und Titel vor der Veröffentlichung; Gewerbe und Steuer vor der Steam-Seite: Gewerbe anmelden (oder Kleinunternehmerregelung klären), Steuernummer für das Steam-Steuerinterview, Erstgespräch beim Steuerberater (Umsatzsteuer auf Steam-Umsätze führt Valve ab, Einkommensteuer bleibt), Impressum mit Anschrift auch auf der Steam-Seite; Lizenznachweise für Schrift, Musik und Geräusche sammeln; Impressum für die Seite. Altersfreigabe: Ziel USK 6 und PEGI 7 über den IARC-Fragebogen auf Steam (Wein in Welt 1 und 2 nur als Bestellung oder Rätselgegenstand, Max trinkt keinen Alkohol, Pastillen statt Pillen in Welt 3, Slapstick ohne Blut); fällt die Einstufung höher aus, ist USK 12 akzeptiert. Das Dokument ersetzt keine Rechtsberatung | du |
| Versionierung | Git mit GitHub und Git LFS für audio/ und concepts/; wichtig, sobald eine KI Dateien im Projekt ändert, damit jeder Schritt rückgängig gemacht werden kann | einmal einrichten |

**Reihenfolge:** Erst das Grundgerüst, dann der Vertical Slice (Prolog und Welt 1 Rätsel 1 bis 4: 12 Räume, 13 Figuren, etwa 450 Zeilen, Platzhaltergrafik erlaubt), dann testen, dann Grafik und Audio in Serie. Die Stufen stehen unter Meilensteine.

## KI-Offenlegung

Steam fragt im Fragebogen zu den Inhalten zwei Arten ab: vorab erzeugte KI-Inhalte (mit KI erstellt und mit dem Spiel ausgeliefert) und live erzeugte (KI erzeugt während des Spielens Inhalte). Dieses Spiel hat nur vorab erzeugte Inhalte. Strategie: offen und konkret, weder versteckt noch entschuldigend. Der Absatz steht unten in der Store-Beschreibung, die Angaben im Steam-Formular, und der Abspann nennt die Werkzeuge. Der Text wird vor der Steam-Seite an den tatsächlichen Ablauf angepasst.

**Angaben im Steam-Formular (vorab erzeugt):**

- Grafik: Hintergründe sind mit einem Bildgenerator erzeugt (Gemini), verkleinert (`tools/pixelieren.py`) und von Hand überarbeitet. Figuren, Posen und Gegenstände mit Gemini erzeugt (auch über Meshy), Gänge aus Meshy-3D-Bewegungen auf die gemalten Figuren übertragen und in Aseprite von Hand nachbearbeitet; Max, Pixel und Opa als KI-Entwurf von Hand nachgezeichnet und animiert.
- Audio: Stimmen, Geräusche und Musik mit ElevenLabs (Voice Design, keine geklonten Stimmen echter Personen) und ACE-Step, Nacharbeit in Audacity; Liedtexte von Hand.
- Text: Geschichte, Welten, Figuren und Rätsel von Sebastian; Dialoge mit Claude als Schreibpartner entworfen und von Sebastian überarbeitet; englische Fassung mit Claude übersetzt und von einem Muttersprachler geprüft.
- Code: mit Claude Code geschrieben.
- Live erzeugt: nein. Das Spiel erzeugt beim Spielen keine Inhalte mit KI.
- Nachweis: KI-Protokoll mit Prompt, Datum und Ähnlichkeitsprüfung für jedes Asset.

**Store-Text, deutsch (Entwurf):** „Couch Quest ist ein kleines Indie-Projekt, bei dem KI ein Werkzeug ist und nicht der Autor. Geschichte, Figuren und Rätsel stammen von mir. Grafik und Audio sind mit KI-Werkzeugen entstanden (Gemini, Retro Diffusion, ElevenLabs); die Hintergründe sind mit einem Bildgenerator erzeugt, verkleinert und von Hand überarbeitet, und Max, Pixel und Opa sind von Hand nachgezeichnet und animiert. Die Dialoge habe ich mit Claude als Schreibpartner entworfen und selbst überarbeitet, der Code ist mit Claude Code entstanden. Keine Stimme einer echten Person wurde geklont, und das Spiel erzeugt beim Spielen keine Inhalte mit KI.“

**Store-Text, englisch (Entwurf):** „Couch Quest is a small indie project where AI is a tool, not the author. The story, characters and puzzles are mine. Art and audio were made with AI tools (Gemini, Retro Diffusion, ElevenLabs); the backgrounds were generated with an image generator, scaled down and reworked by hand, and Max, Pixel and Grandpa were redrawn and animated by hand. I drafted the dialogue with Claude as a writing partner and edited it myself, and the code was written with Claude Code. No real person’s voice was cloned, and the game generates no AI content while you play.“

## Markt

Stand 9. November 2026. Alle Verkaufszahlen sind Schätzungen von Analyse-Seiten (meist nach der Boxleiter-Methode, 20 bis 60 Verkäufe je Steam-Rezension), keine offiziellen Zahlen.

| Vergleichstitel | Was passt | Zahlen |
| --- | --- | --- |
| Lucy Dreaming (2022) | Pixel-Art, Comedy, klassisches Point-and-Click, kleines Studio | 18,99 $, rund 280 Rezensionen, Metacritic 87; geschätzt 4.000 bis 6.000 Kopien, 90.000 bis 105.000 $ brutto, rund 30.000 $ netto für das Studio |
| Sam & Max: Beyond Time and Space (Remaster) | Comedy-Adventure mit Popkultur-Humor | 19,99 $, rund 520 Rezensionen; geschätzt etwa 18.000 Kopien |
| Frog Detective 3 | kurzes Comedy-Adventure, sehr gute Bewertungen | 4,99 $, rund 1.900 Rezensionen; geschätzt etwa 58.000 Kopien; zeigt, wie weit Humor trägt, ist aber viel kürzer und billiger |
| Unforeseen Incidents (2018) | deutsches Studio, Publisher Application Systems Heidelberg, englische Fassung | keine öffentlichen Zahlen; Metacritic 80, später auf Switch |

**Richtwerte:** Das mittlere bezahlte Steam-Spiel nimmt in seiner ganzen Laufzeit nur 1.100 bis 3.500 $ brutto ein; Spiele mit mehr als 100 Rezensionen verkaufen meist 3.000 bis 10.000 Kopien. Im ersten Monat verkauft ein Spiel im Mittel etwa 12 Prozent seiner Wunschlisten zum Start (andere Quellen: 15 bis 25 Prozent); gemütliche Point-and-Click-Spiele mit Pixel-Art liegen eher darüber. Der erste Monat bringt 30 bis 50 Prozent des ersten Jahres.

**Preis:** 17,99 € bzw. 17,99 $ zum Start, Demo kostenlos, 10 bis 15 Prozent Startrabatt. Acht Stunden Spielzeit tragen diesen Preis; Lucy Dreaming und Sam & Max liegen bei 19 bis 20 $.

**Zielgruppe:** Adventure-Fans zwischen 25 und 45 mit Erinnerungen an die LucasArts- und Daedalic-Zeit, auf Deutsch und Englisch; dazu Popkultur-Fans, die Parodien mögen, und Steam-Deck-Spieler. Nebenzielgruppe Jugendliche ab 12 (Freigabe-Ziel USK 6 und PEGI 7, siehe Was noch fehlt, Rechtliches). Die Freigabe ist eine Unbedenklichkeit, keine Empfehlung: Bei über 6.000 Sprechblasen Lesestoff nennt der Store-Text „Empfohlen ab 10“.

**Wunschlisten-Ziel:** 10.000 zum Start, mindestens 7.000. Bei 10.000 Wunschlisten sind 1.200 bis 2.500 Verkäufe im ersten Monat und 3.000 bis 6.000 im ersten Jahr realistisch.

**Rechnung:** 5.000 Kopien zu durchschnittlich 14 $ nach Rabatten ergeben 70.000 $ brutto, nach dem Steam-Anteil von 30 Prozent rund 49.000 $ vor Steuern. Die Kosten von 5.000 bis 9.000 $ sind nach etwa 500 bis 950 Kopien gedeckt.

**Folgen für offene Entscheidungen:** Die englische Fassung lohnt sich klar, weil sie den Markt etwa verdoppelt und nur 300 bis 800 € kostet. Die Vollvertonung lohnt sich ab etwa 10.000 Wunschlisten zu Beginn von Stufe 5; darunter Hauptfiguren vertont und der Rest als Brabbel-Laute.

Quellen: [games-stats.com zu Lucy Dreaming](https://games-stats.com/steam/game/lucy-dreaming/), [steam-revenue-calculator.com](https://steam-revenue-calculator.com/app/1532710/lucy-dreaming), [steamdata.ai Point-and-Click](https://steamdata.ai/best/point-and-click), [Game Oracle: Wishlist to Sales 2025](https://www.game-oracle.com/blog/wishlist-to-sales-2025), [Steam Page Analyzer: Indie Game Revenue](https://www.steampageanalyzer.com/blog/indie-game-revenue-data), [Wikipedia: Unforeseen Incidents](https://en.wikipedia.org/wiki/Unforeseen_Incidents).

## Brauchst du einen Level-Editor?

Nein. Bei einem 2D-Point-and-Click ist jeder Raum ein Hintergrundbild mit unsichtbaren Flächen darüber. Das erledigt der Godot-Editor mit Popochiu bereits:

- **Räume:** Hintergrund, Laufbereich (Polygon, auf dem die Figur gehen darf), Hotspots (anklickbare Flächen), Props (Objekte mit Zuständen), Regionen (z. B. Figur wird kleiner, wenn sie nach hinten geht).
- **Figuren, Inventar und Dialoge:** eigene Fenster im Popochiu-Panel.
- Ein Kachel-Editor wie Tiled ist nur für Spiele aus Kacheln nötig, nicht für gemalte Hintergründe.

## Godot mit KI steuern

Statt eines KI-Editors verbindest du Claude direkt mit Godot. Dafür gibt es MCP-Server: kleine Programme, über die Claude Szenen anlegen, Skripte schreiben, das Spiel starten und Fehlermeldungen lesen kann.

| Werkzeug | Kosten | Kann | Für dich |
| --- | --- | --- | --- |
| Claude Code | läuft mit deinem Claude-Abo | Liest und schreibt das ganze Projekt, führt Befehle aus | Die Grundlage: arbeitet direkt in deinem Projektordner |
| Godot MCP (Coding-Solo) | kostenlos, Open Source | Szenen bearbeiten, Spiel starten, Konsole und Fehler lesen | Reicht für den Anfang |
| GDAI MCP | 19 $ einmalig | Zusätzlich Screenshots vom Editor und vom laufenden Spiel, Tastatureingaben | Lohnt sich, sobald Claude selbst nachsehen soll, ob ein Raum richtig aussieht |

**Arbeitsteilung pro Raum:**

1. Du erzeugst den Hintergrund mit Retro Diffusion und räumst ihn in Aseprite auf.
2. Claude legt per MCP den Popochiu-Raum an, importiert Bild und Props, legt Hotspots grob an und schreibt die Skripte für alle Kommentare und Rätsel.
3. Du ziehst Laufbereich und Hotspot-Umrisse mit der Maus nach. Das geht von Hand in einer Minute schneller und genauer als per KI.
4. Claude startet das Spiel, liest Fehler aus und behebt sie.
5. Du spielst den Raum und sagst, was nicht stimmt.

Wichtig: vorher Git mit LFS einrichten und nach jedem fertigen Raum einen Stand sichern. Popochiu-Version und Godot-Version vor Projektbeginn festlegen (System 1) und nicht mitten im Projekt wechseln.
