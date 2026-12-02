# Animationen im laufenden Spiel: Einbau, Sinn und flüssiger Ablauf (`an-b`)

Rolle: Technical Artist mit Blick auf Regie. Umfang: Prolog, Welt 1, Welt 2, Welt 3, drei Zwischenspiele. Geprüft wird, wie die Animationen **im laufenden Spiel** sitzen (Moment, Stelle, Größe, Tempo, Abbruch, Wirkung) und ob sie dort rund laufen (Ruckeln, Schleifennaht, Fußrutschen, Übergänge, sonstige Schwächen). Bestand und Messwerte aus den Bögen liefert `an-a` (`notizen/an-a.md`, `belege/an-a/`); hier steht, wie es im Spiel wirkt.

Geprüfter Commit: `main` `04c5a79f` plus Review-Dateien (Branch `claude/project-thread-me923s`).

Stand: **in Arbeit** (angelegt 25.11.2026, fortgesetzt 02.12.2026). Fund-IDs: `R5-AN-51` und weiter (1 bis 50 gehören `an-a`). Funde der Welt-Prüfer werden mit ihrer ID bestätigt oder ergänzt, nicht neu nummeriert.

## Wie geprüft wurde

- Fernsteuerung (`werkzeuge/cloud/fs`, echte Klicks, kein Testmodus), Lauf-Ordner `/home/user/lauf/an-b/…` (am 25.11. `/home/user/lauf/an-b-p1`). Ausgangslagen: „Neues Spiel“ für den Prolog, sonst die Kontrollpunkte der Welt-Prüfer aus `kontrollpunkte/<abschnitt>/` (je Sprung ein frischer Prozess, Stand im Hauptmenü geholt). Nichts im Code ausgelöst.
- **Aufnahme und ihre Grenze.** Der Container rendert mit Software-Grafik neben zwei weiteren Godot-Prozessen nur rund 6 bis 10 Bilder je Echtsekunde. Ein Film in Tempo 1 mit 12 Bildern/s hat deshalb ungleiche Abstände (Eröffnung: Median 0,105 s statt 0,083 s, 114 von 708 Abständen über dem 1,6-fachen Soll, größter 0,34 s). **Solche Filme zeigen, ob und wann etwas läuft, aber nicht, ob es ruckelt.** Für das Urteil „rund / brauchbar / schwach“ wird deshalb in **Zeitlupe** gefilmt: `film an NAME 30`, danach `tempo 0.25` (oder `film an NAME 20` und `tempo 0.5`). Das Spiel rechnet dann je gerendertem Bild nur 0,04 Spielsekunden weiter; jedes Animationsbild ab 40 ms Dauer wird erfasst, die Abstände in Spielzeit sind gleichmäßig. Die GIFs laufen in Spieltempo (Bildrate aus `fps.txt`). Prüfung der Abstände über die Änderungszeit der Bilddateien: `werkzeuge/an-b_film.py FILMORDNER` (ohne weitere Angaben nur die Zeitprüfung).
- Je Szene ein Kontaktbogen aus Einzelbildern (angesehen) und, wo es etwas zu zeigen gibt, ein GIF als Ausschnitt unter `belege/an-b/`.
- Urteil je Animation: **rund** (gleichmäßig, keine Sprünge, Übergänge sauber), **brauchbar** (läuft, kleine Schwäche, fällt beim Spielen kaum auf), **schwach** (fällt auf; mit GIF belegt).

## Prolog

### Szenenliste Prolog

| Nr. | Raum | Auslöser | Figur, Animation | Art | Kommt sie, sitzt sie? | Ablauf im Spiel | Urteil / Fund |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-01 | Wohnzimmer | Eröffnung nach „Neues Spiel“ | Max liegt auf dem Sofa (`pose` liegen), redet im Liegen | Pose, Reden | ja; Mund bewegt sich am liegenden Kopf, Handy über dem Gesicht | – | in Ordnung (wie `pr-p`) |
| P-02 | Wohnzimmer | Zeile `P0_WOHN_MAX_0060` „…“ und `0070` | Max setzt sich auf, steht auf (`vom_sofa_aufstehen`, 9 Bilder), streckt sich | Posenfolge | ja, zur Zeile; Decke bleibt auf dem Sofa liegen | Liegen → Sitzen ist eine **Überblendung** (zwei halb durchsichtige Max für rund 0,2 s), danach gleichmäßig über Sitzen, Vorbeugen, Stehen; kurze Streck-Pose mit den Händen am Kopf, dann Reden | brauchbar (Überblendung statt Zwischenbild; Film `eroeffnung`, Bilder 631–650) |
| P-03 | Wohnzimmer | Bodenklick | Max `walk` seitlich, schräg nach vorn | Gang | Start ohne Verzögerung, Halt ohne Nachrutschen | Zeitlupe 30 Bilder/s: Beine wechseln gleichmäßig, rund 133 px/s bei Skala 0,95, Schrittfolge 8 Bilder je 0,48 s passt zur Strecke (kein sichtbares Rutschen), Kopf und Rumpf ruhig | rund (Film `gang_wohn`, Bilder 33–68) |

(Tabelle wird fortgesetzt.)

## Funde

(folgt je Abschnitt)

## Werkzeug

- `werkzeuge/an-b_film.py`: Zeitprüfung eines Films (Bildabstände aus den Änderungszeiten), Kontaktbogen mit Bildnummern (`--bogen`, `--alle`, `--box`), GIF-Ausschnitt mit Größengrenze (`--gif`, `--max-kb`).
- Regieanweisungen aller Skripte als Auszug (nur Arbeitsdatei, nicht im Repo); die Liste „Regie ohne Geste“ von `an-a` (`belege/an-a/regie_ohne_geste.csv`, 128 Zeilen) dient als Hinweisliste für fehlende Animationen.
- `film an` stellt Tempo 1 ein; ein `tempo 0.25` **nach** `film an` gilt bis `film aus`. Die Bildrate in `fps.txt` ist dann Spielzeit, nicht Echtzeit.
