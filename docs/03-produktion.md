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
| KI-Offenlegung | Steam-Formular für KI-Inhalte ausfüllen (Grafik, Musik, Stimmen); jede Erzeugung im KI-Protokoll festhalten; Strategie, Formularangaben und Store-Text in `steam-seite.md` | Pflicht auf Steam, Nachweis bei Rückfragen |
| Vorgehen | Erst ein Vertical Slice (Prolog und Rätsel 1 bis 4 aus Welt 1: 12 Räume, 13 Figuren, etwa 450 Zeilen), dann die Demo mit ganz Welt 1 für die Steam-Seite, dann Serienproduktion; Stufen unter Meilensteine | Früh testen, ob Rätsel und Witz funktionieren |
| Veröffentlichung | Ein Spiel mit kostenloser Demo (Prolog und Welt 1) statt verkaufter Episoden; die frühere Idee, Prolog und Welt 1 vorab als eigene Episode zu verkaufen, ist damit verworfen (8. November 2026) | Eine Demo sammelt Wunschlisten ohne Bruch; vier Episoden wären vier Veröffentlichungen mit je eigener Steam-Seite |
| Hauptfiguren | Max, Pixel und Opa entstehen als KI-Entwurf und werden in Aseprite Pixel für Pixel von Hand nachgezogen; alle anderen Figuren KI mit Nacharbeit | Mittelweg zwischen „Hauptfiguren ganz von Hand“ und der freigegebenen KI-Pipeline; die drei Figuren sind in jedem Screenshot und tragen die Store-Seite. Für Pixels Posen darf ein freies Katzen-Asset (CC0) nur als Anschauung neben dem Bild liegen; seine Pixel werden nicht übernommen |
| Umfang | Etwa 8 Stunden Spielzeit, 53 Rätsel, 3 Zwischenspiele (Rückkehren nach Welt 1 bis 3, das Packen ist jeweils eingebaut; laut Skript 236 Zeilen, Budget 240) und ein Finale in acht Abschnitten (332 Zeilen, Budget 340; Stand 5. Dezember 2026; Budgets in `05-spielsysteme.md`, Umfang); der Vertical Slice dauert etwa 40 Minuten | Richtwert für Zeitplan, Zeilenbudget und Steam-Seite; 8 bis 12 Minuten je Rätsel sind klassisch |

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
| Hintergründe | Gemini, dann `tools/pixelieren.py` (seit 10. November 2026) | Konzeptbild in voller Größe mit `tools/pixelieren.py` auf 640×360 und 32 Farben umwandeln, danach Nacharbeit von Hand (`grafik/00-stil-und-werkzeuge.md`) |
| Figuren | Gemini (Chat, `gemini-bild` oder über Meshy), dann `tools/figur.py sprite` | Erst eine Seitenansicht festlegen, dann als Referenz für alles Weitere |
| Animationen | Gänge von Menschen: Meshy-Bewegung plus Teile-Rig aus dem gemalten Sprite (`tools/lauf_rig/`); Posen: Posenbögen aus Gemini; Zwischenbilder, Reden und kleine Bewegungen in Aseprite und per Code | Nie direkt aus Gemini (CLAUDE.md); 8 Bilder, automatische Prüfung |
| Gegenstände | Gemini, dann `tools/figur.py gegenstaende` | Sammelbilder, dann ausschneiden und auf 48×48 bringen |
| Oberfläche | Claude in Aseprite | Rahmen und Knöpfe; Schrift immer von Hand |
| Nacharbeit | Aseprite (auch über den Aseprite-MCP) | Palette anwenden, Freistellen, Laufbereich frei lassen, Text von Hand setzen |

**Retro Diffusion:** war bis 14. November 2026 der geplante Weg für Figuren und Animationen und ist nie gekauft worden; seit 5. Dezember 2026 auch als Ersatzweg gestrichen (`entscheidungen.md`).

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

**Stand 6. Dezember 2026:** Prolog, Welt 1 bis 4, die drei Zwischenspiele und das Finale sind mit echter Grafik gebaut und durchspielbar: alle 568 Shot-IDs sind im Spiel (557) oder durch andere Grafik abgedeckt (11), keine offen (`grafik/status-alle-shots.md`). Das Review vom 21. November (384 Funde, AP-00 bis AP-25) ist umgesetzt. Der Klick-Durchspieltest spielt Prolog bis Finale mit echten Klicks und Ladeproben (nachts in GitHub Actions). Der Web-Build von `main` liegt auf GitHub Pages. **Nicht gebaut ist der gesamte Ton:** Es gibt keine einzige Audiodatei (keine Stimmen, Geräusche, Jingles, Musik). Das Gerüst (`klang.gd`, IDs, Platzhalter-Töne, Brabbel-Laute) und das Vertonungswerkzeug (`tools/vertonung.py`) stehen. Als Nächstes: der Test mit fünf Fremden (P3, P9), die Entscheidung über die Vertonung (P4), danach Steam-Seite (S6, S7, S10, P1, S9, P6; Plan in `steam-seite.md`). Die Tabelle „Neu gerechnet am 14. November“ ist mit der fertigen Grafik überholt.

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

Annahmen: Start der Bildarbeit am 15. November 2026, Reihenfolge Welt 1, 2, 3, 4, Finale. Die Steam-Seite braucht den bestandenen Test mit fünf Fremden (Prolog und Welt 1) und fünf echte Screenshots; der Test ist eine Woche nach den Welt-1-Posen möglich. Audio (Musik mit ACE-Step, Geräusche, Stimmen oder Brabbel) braucht kein Gemini und läuft parallel, geschätzt zwei Wochen für Prolog und Welt 1, danach je Welt eine Woche. Die Veröffentlichung hängt nicht mehr am Bau, sondern an Wunschlisten: Demo zum Steam Next Fest im Juni 2027 (das Fest im Februar 2027 hat Valve am 30. November 2026 abgesagt; Termine in `steam-seite.md`), Veröffentlichung danach nach Politur, Fremdtests je Welt und Prüfung der englischen Fassung.

Ausweichen, wenn das Kontingent bremst: Bilder über das Gemini-Tool (`gemini-bild`, API, kostet je Bild, ohne Tageslimit des Chats) oder Meshy (3 bis 9 Credits je Bild; Kontostand vor jedem Lauf mit `meshy_check_balance` abfragen) für Posenbögen; Varianten eines Raums als Umfärbung mit `tools/stimmung.py` statt neuer Bilder; Tiere und kleine Figuren aus vorhandenen Bögen zusammensetzen.

**Plan vom 9. November 2026 (vor dem Bau der Graubox):** Die Tabelle unten bleibt als Messlatte stehen. Ihre Dauern und Stundenbudgets enthalten den Bau der Welten, der schon erledigt ist; für Grafik und Audio allein sind sie zu hoch und müssen neu geschätzt werden. Fünf Stufen mit Dauer, Stundenbudget und einer Regel, wann umgesteuert wird. Nach jeder Stufe Ist und Plan vergleichen und die nächste Stufe neu schätzen. Der Umfang des Spiels bleibt dabei fest; umgesteuert wird am Ablauf, nicht an den Rätseln.

| Stufe | Dauer | Ergebnis | Stundenbudget | Umsteuern, wenn |
| --- | --- | --- | --- | --- |
| 1 Grundgerüst | 4 Wochen | Godot und Popochiu eingerichtet, Git mit LFS, gemeinsames Zustandssystem, Figurenwechsel, Speichern, Nahansicht, Notizbuch, tr() in allen Texten, Dachboden mit Platzhaltergrafik; Prüfskript für die Skript-Tabellen (Zeilenlänge, doppelte IDs, Zehnerschritte, Sprecherliste; A1, A2) und Konsistenz-Check der Rätsel-Dateien (Benötigt und Belohnung, Sackgassen, falsche Verweise; A13) laufen bei jedem Push in GitHub Actions (A7); dazu ein automatischer Speichern/Laden-Test und ein Rundreise-Test (A4): Spielstand an jeder Stelle speichern, laden und vergleichen | 60 h | Der Figurenwechsel läuft nach vier Wochen nicht: Popochiu-Version prüfen, dann Hilfe im Popochiu-Discord holen |
| 2 Vertical Slice | 8 Wochen | Prolog und Welt 1 Rätsel 1 bis 4: 12 Räume, 13 Figuren, etwa 450 Zeilen, Platzhalter erlaubt; fünf Fremde testen mit Telemetrie-Log; die Hinweis-Datei der Hilfe-Pfote wird automatisch aus Skript und Rätseltabelle erzeugt (A14) | 120 h | Tester lösen Rätsel 1 bis 4 mit Hinweisen nicht in 40 Minuten: Hinweise und Hotspots nachbessern, bevor Grafik in Serie geht |
| 3 Demo Welt 1 | 6 Monate | Prolog und Welt 1 komplett mit fertiger Grafik und Audio, Zwischenspiel 1, Steam-Seite mit Demo online | 350 h | Mehr als 9 Monate: Zeitplan der Welten 2 bis 4 neu rechnen und Prompt-Vorlagen verbessern |
| 4 Welten 2 bis 4 | je 5 bis 7 Monate | Eine Welt je Stufe mit Rückkehr, Packszene und Test; Reihenfolge 2, 3, 4 | je 300 h | Eine Welt dauert mehr als 9 Monate: Ablauf prüfen (Automatisierung, Sammelbilder, Wiederverwendung), nicht die Rätselzahl |
| 5 Finale und Politur | 3 Monate | Finale, Abspann, Übersetzung, Sprachausgabe oder Brabbel, Errungenschaften, Barrierefreiheit, Steam-Einreichung | 180 h | Die Entscheidung Vollvertonung oder Brabbel fällt spätestens am Anfang dieser Stufe |

Welche Automatisierung in welche Stufe gehört, steht unter Automatisierung.

**Gebaute Systeme (Kurzfassung, Stand 6. Dezember 2026).** Die Tagesstände vom 9. bis 11. November 2026 (Graubox, Testbuild, Menüs, Ton, Englisch) sind gestrichen; die Historie steht in Git, die gültigen Beschreibungen bei ihren Besitzern. Godot 4.7.2 mit Popochiu 2.2.1 (`game/README.md`); Räume, Hotspots und Ansehen-Zeilen entstehen aus Welt-Tabelle und Skript (`tools/godot_raeume.py`, `tools/spieldaten.py`). Menüs, Optionen, Speichern, Hilfe-Pfote, Controller und Errungenschaften: `05-spielsysteme.md`. Ton-Gerüst und Platzhalter: `04-audio.md`. Tests und CI: `entwicklerwerkzeuge.md`. Testbuild (Linux, Windows, Web) mit anonymer Telemetrie (A9): Feature-Tag `cq_testbuild`, Workflow „Testbuild“, Auswertung `tools/telemetrie_auswertung.py`, Bogen `test/beobachtungsbogen.md`; einen Upload gibt es nicht, die Datei schickt der Tester. Popochiu meldet im Export rund hundert Fehler in seinen Editor-Skripten, das Spiel läuft trotzdem. Englisch: alle Skriptzeilen, Systemzeilen und Menüs sind übersetzt und einmal ganz gelesen; offen ist die Prüfung der Witze durch einen Muttersprachler (A12).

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
| A10 | ~~Grafik-Batch über die Retro-Diffusion-API~~ entfällt (5. Dezember 2026): Bilder kommen aus Gemini (`gemini-bild`, protokolliert), Umrechnen und Zuschnitt über `tools/pixelieren.py` und `tools/figur.py` | – | – | – | – | – |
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
| Speichern | Spielstand mit Inventar, Rätsel-Fortschritt und aktueller Figur. Gebaut: Autospeicher, F6/F9, zwölf Plätze | erledigt |
| Übersetzung | Englisch verdoppelt den Markt auf Steam; alle Texte ab Tag 1 über tr() und Zeilen-IDs, keine festen Strings im Skript; Eigennamen-Glossar in `05-spielsysteme.md` | Englische Fassung fest beschlossen (9. November 2026); Claude übersetzt aus der Skript-CSV mit Glossar (A12), Muttersprachler prüft Witze |
| Testen | Ab dem Vertical Slice Fremde spielen lassen. Der Build schreibt ein Telemetrie-Log (Raum, Rätsel, Zeit, Hinweisstufe, Klicks ins Leere); dazu ein Beobachtungsbogen je Tester mit Zielwerten: Rätsel unter 12 Minuten, höchstens eine Hinweisstufe 3 je Welt, jeder Witz mindestens einmal gelacht | du und Testspieler |
| Steam-Seite | Kapselbilder in mehreren Formaten, 5+ Screenshots, Trailer, Beschreibung, KI-Offenlegung; Seite früh online stellen, um Wunschlisten zu sammeln | du, Claude hilft bei Texten |
| Rechtliches | Rechtscheck der Namen (`01-konzept.md`) vor jeder Welt durchgehen; Markencheck des Titels „Couch Quest – Max against the Worlds“ in DPMAregister, EUIPO eSearch und der Steam-Suche vor der Steam-Seite, Ergebnis mit Datum hier eintragen (Stand 9. November 2026: Websuche erledigt, Registersuche offen. Kein Videospiel namens „Couch Quest“ auf Steam gefunden; der Name ist aber belegt durch eine Live-Gameshow „Couch Quests“ auf Twitch und YouTube, Social-Media-Konten „Couch Quest“ und „Couch Quest Gaming“ sowie einen Möbelhändler in den USA. Die Suche in DPMAregister und EUIPO eSearch nach „Couch Quest“ in den Klassen 9, 28 und 41 fehlt noch); eine Anwaltsstunde für Figurenliste und Titel vor der Veröffentlichung; Gewerbe und Steuer vor der Steam-Seite: Gewerbe anmelden (oder Kleinunternehmerregelung klären), Steuernummer für das Steam-Steuerinterview, Erstgespräch beim Steuerberater (Umsatzsteuer auf Steam-Umsätze führt Valve ab, Einkommensteuer bleibt), Impressum mit Anschrift auch auf der Steam-Seite; Lizenznachweise für Schrift, Musik und Geräusche sammeln; Impressum für die Seite. Altersfreigabe: Ziel ab 6 über Steams eigenen Inhaltsfragebogen für Deutschland (nicht IARC, `steam-seite.md`, Altersfreigabe) (Wein in Welt 1 und 2 nur als Bestellung oder Rätselgegenstand, Max trinkt keinen Alkohol, Pastillen statt Pillen in Welt 3, Slapstick ohne Blut); fällt die Einstufung höher aus, ist USK 12 akzeptiert. Das Dokument ersetzt keine Rechtsberatung | du |
| Versionierung | Git mit GitHub und Git LFS für audio/ und concepts/; wichtig, sobald eine KI Dateien im Projekt ändert, damit jeder Schritt rückgängig gemacht werden kann | einmal einrichten |

**Reihenfolge:** Erst das Grundgerüst, dann der Vertical Slice (Prolog und Welt 1 Rätsel 1 bis 4: 12 Räume, 13 Figuren, etwa 450 Zeilen, Platzhaltergrafik erlaubt), dann testen, dann Grafik und Audio in Serie. Die Stufen stehen unter Meilensteine.

## KI-Offenlegung und Markt

Beides steht seit dem 5. Dezember 2026 in [`steam-seite.md`](steam-seite.md): Formularangaben und Store-Text zur KI-Offenlegung, Vergleichstitel, Wunschlisten-Quoten, Preis, Zielgruppe und Rechnung.

## Brauchst du einen Level-Editor?

Nein. Bei einem 2D-Point-and-Click ist jeder Raum ein Hintergrundbild mit unsichtbaren Flächen darüber. Das erledigt der Godot-Editor mit Popochiu bereits:

- **Räume:** Hintergrund, Laufbereich (Polygon, auf dem die Figur gehen darf), Hotspots (anklickbare Flächen), Props (Objekte mit Zuständen), Regionen (z. B. Figur wird kleiner, wenn sie nach hinten geht).
- **Figuren, Inventar und Dialoge:** eigene Fenster im Popochiu-Panel.
- Ein Kachel-Editor wie Tiled ist nur für Spiele aus Kacheln nötig, nicht für gemalte Hintergründe.

## Godot mit KI steuern

Stand 5. Dezember 2026. Claude arbeitet im Repo (Cloud) oder über die globalen MCP-Server auf dem Spiele-PC: `godot-ai` steuert den Editor und das laufende Spiel, `gemini-bild` erzeugt Bilder, dazu `aseprite`, `meshy` und `blender`. Was wo läuft und wie es eingerichtet ist, steht in `entwicklerwerkzeuge.md`.

**Arbeitsteilung pro Raum:**

1. Sebastian erzeugt das Konzeptbild in Gemini (oder Claude über `gemini-bild` nach Freigabe); Claude rechnet es mit `tools/pixelieren.py` um.
2. Claude trägt Klickflächen, Laufbereich und Figuren ins Layout (`tools/layout/<welt>.yaml`), baut daraus den Popochiu-Raum (`tools/godot_raeume.py`) und schreibt die Rätselregeln im Welt-Skript.
3. Claude prüft mit den Tests (`tools/godot_tests.py`, Bildschirmtests, Klick-Durchspieltest) und schaut den Raum mit allen Figuren an.
4. Sebastian spielt den Raum im Browser-Build und sagt, was nicht stimmt.
