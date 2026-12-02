# an-a: Animationen, Bestand und Ablauf aus den Dateien (Review 21.11.2026, Fortsetzung Cloud 25.11.)

- **Rolle:** Technical Artist, Animations-Prüfer `an-a`.
- **Umfang:** alle spielbaren Abschnitte (Prolog, Welt 1, Welt 2, Welt 3, Zwischenspiele), alle Figuren (`game/daten/figuren/*.json`, Bögen `game/grafik/figuren/`), alle Ambiente-Schleifen und Effekte (`game/grafik/ambiente/`, `tools/ambiente.yaml`), bewegte Props.
- **Wie geprüft:** nur aus den Dateien, ohne das Spiel zu starten. Bestand und Abgleich per Skript (JSON gegen Code, Gesten-Regie, Statusliste, Skript), Ablauf per Messung an den Bögen (Pillow), Sichtprüfung über Kontaktbögen und GIFs in Spieltempo. Einbau und Sinn im laufenden Spiel prüft `an-b`.
- **Geprüfter Stand:** Branch `claude/project-thread-me923s` (= `main` auf `04c5a79f` plus Review-Dateien).
- **Belege:** `belege/an-a/`. **Werkzeuge:** `werkzeuge/an-a_*.py` (Liste am Ende).

Stand der Notiz: in Arbeit (Blöcke werden nach und nach ergänzt).

## Für an-b: im Spiel ansehen

Vorläufige Liste (Stand 2.12., nach Bestand, Messung und der ersten Hälfte der Kontaktbögen; wird ergänzt). Es sind Verdachtsfälle aus den Bögen, die nur im laufenden Spiel zu entscheiden sind. Zahlen: Schätzung „Tempo ohne Rutschen“ aus Schrittweite am Bogen (`belege/an-a/gaenge.csv`, grob, zwei Verfahren) gegen das Tempo im Code.

**Gang gegen Tempo (rutschen oder trippeln die Füße?)**

| Figur, Gang | Bogen (Schätzung px/s) | Code (px/s) | Wo | Verdacht |
| --- | --- | --- | --- | --- |
| Humbert `walk` | 102–217 | 60 | Taverne, Gang zum Keller | Beine laufen 2- bis 3-mal schneller als der Weg: Tritt auf der Stelle |
| Waldemar `walk` (12 × 45 ms = 0,54 s je Folge) | 100–319 | 90 | Waldlichtung | wie oben, schnelle Schrittfolge bei langsamem Weg |
| Rotkäppchen `walk` | 146–221 | 90 / 110 | Waldweg | wie oben |
| XXL-Ziege `gehen` | 148–220 | 90 | Dorfplatz/Weide | wie oben |
| Fährmann `walk` | 64–137 | 45 | Nilufer | wie oben, schwächer |
| Minka `walk` | 35–43 | 80 / 110 | Hexenhaus | umgekehrt: Katze gleitet schneller, als die Beine greifen |
| Schwarze Katze `walk` | 33–43 | 55 | Welt 3 | leichtes Gleiten |
| Opa `walk` | 6–42 | 55 | Werkstatt | kleine Schritte; gleitet er? |
| Pixel `walk` (8 × 30 ms = 0,24 s je Folge) | 92 | 110 (Taverne 60) | überall | sehr schnelle Beinfolge mit kurzen Beinen: wirkt es wie Flimmern? In der Taverne (60) auf der Stelle? |
| Goblins, Schmied, Alwin, Grimmzahn `walk` | – | – | – | im Code nie gerufen (Bestand „ungenutzt“), nichts zu prüfen |

**Zeichnung springt beim Einstieg (anderes Bild als der Stand)**

- Max `bohne`, `hinsetzen`, `melken`, `fallen`, `heisser_sand`, `katapult`, `diskus`, `schulterzucken` (Bild 3): eigene Zeichnung in Dreiviertel-Ansicht mit größerem Kopf, der Stand ist Seitenansicht. Fällt der Wechsel im Spiel auf?
- Max `hinsetzen`: die Kiste ist ab dem ersten Bild mitgemalt. Steht im Raum schon eine Kiste (doppelt) oder taucht sie mit dem ersten Bild auf?
- Max `melken`: die Ziege ist mitgemalt. Wird die Raum-Ziege für die Dauer ausgeblendet, oder stehen zwei da?
- Alwin `ruehren` (Kessel mitgemalt, `R5-W1-21`), Pixel `minka_umgarnen` (Minka mitgemalt): dieselbe Frage.
- Pixel `aufstehen`, `hinlegen`, `fauchen`, `schnuppern`, `putzen`, `tragen`: der Kater wechselt von Bild zu Bild Größe und Zeichnung (Höhe schwankt 24–43 %, auch dort, wo die Pose es nicht verlangt). Wirkt es als Pumpen?
- Goblin 1 `pickel` (Ruhe-Schleife, 2 Bilder): Bild 1 ist eine andere, kleinere Zeichnung. Zuckt die Figur?
- Huhn `plustern`, `springen`: andere, feinere Zeichnung als der Stand.

**Blickrichtung**

- Minka: Stand und Reden sind nach links gezeichnet, Gang und `putzen` nach rechts (alle anderen Bögen blicken nach rechts). Läuft sie im Spiel rückwärts oder schaut sie beim Reden vom Gesprächspartner weg?

**Sonstiges**

- Max `gehen_vorn` / `gehen_hinten`: Beine bewegen sich kaum, Schleifennaht bei `gehen_hinten` 4,3-fach über dem mittleren Schritt (Ruck einmal je Folge?).
- Max `katapult`: Bilder 4–13 fast gleiche Flugpose; trägt die Bewegung der Tween?
- Toadi `talk`: Bilder 4–7 mit anderem Hutmuster als 0–3 (flackert der Hut beim Reden?).
- Smaugi und Huhn: `walk` ist dasselbe Bild wie der Stand (alter Fund A-06); laufen sie im Spiel überhaupt?
- Welt-3-Gesten von Max mit 2–3 Bildern (`handy`, `pastille`, `tasche`, `hochhalten` …): Posenwechsel ohne Zwischenbild; reicht die Haltezeit, damit man sie liest?

