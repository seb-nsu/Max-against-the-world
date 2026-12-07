# Test mit Fremden (F1): Ablauf und Anleitung

Für den offenen Punkt F1 in `offene-punkte.md`: fünf Menschen, die das Spiel nicht kennen, spielen Prolog und Welt 1 bis R4. Davon hängen P3 (Zwei-Klick-Steuerung) und P9 (Wartezeiten der Hinweise) ab.

## Vorbereitung (Sebastian, einmal)

1. Auf GitHub unter Actions den Workflow „Testbuild“ starten („Run workflow“ auf `main`). Nach etwa 15 Minuten liegen unten im Lauf drei Pakete: Windows, Linux, Web.
2. Das Windows-Paket herunterladen und entpacken. Es enthält `couch_quest.exe` und den Ordner `lizenzen`.
3. Je Tester einen Beobachtungsbogen ausdrucken (`beobachtungsbogen.md`).
4. Kopfhörer bereitlegen: Das Spiel ist voll vertont.

## Was der Tester hört (vorlesen, nicht mehr)

> Du spielst gleich den Anfang eines Spiels, das noch nicht fertig ist. Es gibt kein Richtig oder Falsch: Wir testen das Spiel, nicht dich. Bitte denk laut, sag also, was du gerade vorhast oder was dich wundert. Ich helfe nicht, auch wenn du festhängst; im Spiel gibt es oben rechts eine Pfote, die hilft. Beim ersten Start fragt das Spiel, ob es ein anonymes Protokoll schreiben darf. Entscheide selbst.

## Während des Spiels (Beobachter)

- Nicht helfen, nicht erklären, nicht auf den Bildschirm zeigen.
- Uhrzeit bei jedem Rätselbeginn und jeder Lösung in den Bogen, dazu Lacher und falsche Ideen.
- Nach 40 Minuten oder nach R4 beenden, je nachdem, was zuerst kommt.

## Danach

1. Drei Fragen stellen und die Antworten in „Freie Beobachtungen“ notieren: Was war am lustigsten? Wo warst du genervt? Würdest du weiterspielen wollen?
2. Im Spiel Einstellungen öffnen (Knopf in der Inventarleiste oben), „Telemetrie-Ordner öffnen“, die neueste `.jsonl`-Datei kopieren.
3. Bogen und Datei in einen Ordner `playtest/<datum>/tester-<nr>/` legen (auf dem PC, nicht im Repo).
4. Nach dem fünften Tester Claude Bescheid geben: Claude wertet mit `tools/telemetrie_auswertung.py` aus und schlägt Änderungen zu P3 und P9 vor.
