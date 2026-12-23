# Anleitung Animationsprüfung (Review 23.12.2026)

Ergänzt `pruefer-anleitung.md`; deren Regeln gelten weiter: nichts am Spiel ändern, nichts committen, nur eigene Dateien unter `docs/review/2026-12-23/notizen/<kürzel>.md` und `belege/<kürzel>/` schreiben, Deutsch, schlicht, keine Gedankenstriche als Satzzeichen.

## Worum es geht

Sebastian will zu **jeder** Animation ein Urteil, und zwar zu zwei Dingen getrennt:

1. **Der Sprite selbst**, Bild für Bild: Hände (Fingerzahl, Fäustlinge, Klauen, verschmolzene Finger), Gesicht und Mimik (Augen, Mund, zerlaufene Züge), Gegenstände (wechseln die Hand, ändern Form oder Farbe, tauchen auf oder verschwinden), Proportionen (Kopfgröße, Armlänge, Körperbreite ändern sich), Kleidung und Muster (Pulli, Karos, Streifen wechseln den Stil), Kontur (Dicke, ausgefranst, heller Saum), Farben (driften gegen den Stand, neue Töne), Löcher und durchsichtige Stellen (auf den Prüfblättern scheint dann Grün durch die Figur), abgeschnittene Teile am Zellenrand, Reste und lose Bildpunkte.
2. **Die Bewegung**: lesbar, was passiert? Anfang und Ende passen zum Stand (kein Sprung)? Füße bleiben stehen, wo sie stehen sollen? Zittern, Rutschen, Bilder, die aus der Reihe fallen? Tempo und Dauer plausibel (Zahlen in `messwerte.md`)?

Dazu der **Einbau**: Stimmt die Größe im Raum gegen Max und gegen den Hintergrund (Türen, Möbel)? Steht die Figur auf dem Boden? Wird etwas verdeckt oder ragt aus dem Bild? Wird die Animation im Code überhaupt abgespielt („Aufrufe im Code“ in `messwerte.md`; `idle`, `talk`, `walk` und ihre Varianten ruft die Engine selbst auf)?

Sebastian ist bei den neuen Animationen besonders mit **Händen, Gegenständen und Mimik** unzufrieden gewesen. Dort genau hinsehen und nichts durchwinken. Ebenso ehrlich sagen, wenn etwas gut ist.

## Material (fertig erzeugt, nicht neu erzeugen)

- `/home/user/pr-pruef/<PR-Nummer>/<blatt>__<animation>.png`: ein Prüfblatt je Animation.
  - Zeile „main“: Stand auf `main` (fehlt bei neuen Animationen), bis zu 16 gleichmäßig gewählte Bilder der Folge, auf Grün.
  - Zeile „PR“: dasselbe aus dem PR-Zweig.
  - Zeile „Raum“: Aufnahme aus Godot im echten Raum, echte Skala, Max daneben, bis zu 12 Bilder.
  - „Raum ganz“: ein ganzes Bild 640×360 aus der Mitte der Aufnahme.
  - Die Raumaufnahme stellt den Anfangszustand des Abschnitts her und spielt die Animation dort, wo die Figur dann steht (oder neben Max, wenn sie zu Beginn fehlt). Das ist nicht die Szene aus dem Spiel. Steht eine Figur deshalb sichtbar am falschen Ort (etwa mitten im Raum statt am Tresen), ist das kein Fund am Spiel.
- `/home/user/pr-pruef/<PR-Nummer>/messwerte.md`: Zahlen je Animation (Bilder, Dauer, Zelle, Fußlinie, Höhe gegen den Stand, Unterschied von Anfang und Ende zum Stand, größter Sprung der Mitte, halbtransparente Bildpunkte, neue Farben), die Aufrufstellen im Code und Position, Skala und Bildschirmmaß im Raum.
- `/home/user/pr-pruef/main-welt-4/` und `/home/user/pr-pruef/main-finale/`: dasselbe für den Bestand auf `main` (nur Zeile „main“ und Raum), ohne die Animationen, die ein offener PR ersetzt.
- `docs/review/2026-12-23/notizen/pr-animationen-gruppen.txt`: je Animation, in welchen PRs sie geändert ist. PRs mit „=“ haben dieselben Bilder: nur einmal bewerten (beim kleinsten PR der Gruppe) und bei den anderen darauf verweisen. „|“ trennt verschiedene Fassungen: jede bewerten und sagen, welche besser ist.
- Mehr sehen, wenn ein Blatt nicht reicht:
  - alle Bilder der Folge 2-fach, main oben, PR unten: `python3 docs/review/2026-12-23/werkzeuge/anim_vergleich.py bogen pr/<NR> <blatt> <animation> /tmp/<kürzel>_x.png`
  - GIF in Spieltempo, main links, PR rechts, 3-fach: `python3 docs/review/2026-12-23/werkzeuge/anim_vergleich.py gif pr/<NR> <blatt> <animation> ZIEL.gif`
  - Einzelne Bilder stark vergrößern: mit PIL aus dem Bogen ausschneiden und 3- bis 4-fach mit `Image.NEAREST` vergrößern.
  - Raumaufnahme wiederholen oder an anderer Stelle machen (nur wenn eine Aufnahme fehlt oder die Stelle offensichtlich nicht taugt): Kopf von `docs/review/2026-12-23/werkzeuge/_r6_animraum.gd` lesen. Arbeitskopie nur die, die dir im Auftrag genannt ist.

## Vorgehen

1. `messwerte.md` des PRs lesen. Auffällige Zahlen merken: Fuß wandert, Höhe weicht stark vom Stand ab, „Anfang zu Ruhe“ oder „Ende zu Ruhe“ groß (über etwa 300 Bildpunkte bei Gesten, die im Stand beginnen und enden sollen), Mitte-Sprung groß, halbtransparent über 0, viele neue Farben, „KEINE gefunden“ bei den Aufrufen, fehlende Raumaufnahme.
2. Jedes Prüfblatt einmal ansehen (Read). Urteil sofort in die Notiz schreiben, nicht sammeln. Nur bei Verdacht oder wenn Hände, Gesicht oder Gegenstand im Blatt zu klein sind, den 2-fach-Bogen oder eine Vergrößerung dazunehmen. Das spart Kontingent: Sebastians Kontingent ist knapp, also keine Bilder doppelt ansehen und keine langen Zwischentexte.
3. Bei Urteil „schwach“ (Sprite oder Bewegung): GIF in Spieltempo nach `belege/<kürzel>/<blatt>__<animation>_pr<NR>.gif` (höchstens rund 400 KB; sonst mit `/home/user/werkzeug/gif_bauen.py`-Optionen oder PIL verkleinern) und das Prüfblatt verkleinert auf 96 Farben daneben als PNG.
4. Am Ende jeder PR-Nummer die Notiz speichern, damit bei einem Abbruch nichts verloren ist.

## Urteile

- **Sprite:** sauber / brauchbar / schwach. „schwach“ heißt: Ein Spieler sieht den Fehler ohne Suchen (falsche Hand, zerlaufenes Gesicht, Gegenstand springt, Loch im Körper, Stilbruch zum Stand).
- **Bewegung:** rund / brauchbar / schwach (Maßstab wie im Review vom 21.11., `docs/review/2026-11-21/bericht/06-animationen.md`).
- **Gegen main:** besser / gleich / schlechter (bei neuen Animationen: neu).
- **Raum:** in Ordnung oder der Befund (zu groß, zu klein, schwebt, versinkt, abgeschnitten, verdeckt …) mit Zahl, wenn möglich.

## Notiz

`docs/review/2026-12-23/notizen/<kürzel>.md`:

- Kopf: geprüfte PRs mit Commit, Zahl der Animationen, Zählung der Urteile, was nicht geprüft ist.
- Je PR eine Tabelle, eine Zeile je Animation:
  `| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz (was genau, in welchem Bild) |`
- Darunter die **Funde** mit Nummer aus deinem Nummernkreis, Priorität (wichtig = fällt jedem Spieler auf; kosmetisch = Rest; kritisch gibt es bei Animationen nur, wenn das Spiel hängt), Kategorie, Fundstelle (PR, Blatt, Animation, Raum, dazu Datei:Zeile des Aufrufs aus `messwerte.md`), Beleg (Datei), Vorschlag. Kein Fund ohne Beleg. Gleiche Ursache über mehrere Animationen als ein Sammelfund mit Liste.
- Eine kurze Liste „Die schwächsten zehn“ und „Die besten zehn“ je Prüfer.
- Was die Aufnahme nicht zeigen kann (Szene, Zeitpunkt), als „nicht geprüft“ nennen, nicht raten.
