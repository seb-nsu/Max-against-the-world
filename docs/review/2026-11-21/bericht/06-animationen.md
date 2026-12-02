[← Übersicht](../bericht.md)

# Animationen gesamt

## Einordnung

Sebastians Vorgabe: nicht nur Einbau und Sinn prüfen, sondern auch, ob eine Animation ruckelt, rund läuft oder sonstige Schwächen hat, und zwar bei allen Arten, nicht nur beim Gehen. Dafür gab es zwei eigene Durchgänge neben den Welt-Prüfern:

- **Durchgang A** liest den Bestand aus den Dateien: jede Animation jeder Figur mit Bildzahl, Dauer, Schleifennaht (letztes gegen erstes Bild), Sprüngen zwischen den Bildern und Größenwechseln.
- **Durchgang B** sieht jede Animation im laufenden Spiel in Spieltempo an: Einbau, Tempo gegen Schrittweite, Übergänge, Blickrichtung, und ob sie an der richtigen Stelle der Handlung läuft.

Was die Welt-Prüfer zu den Animationen ihrer Welt notiert haben, steht in den Kapiteln der Welten im Abschnitt „Animationen“. Was fertige Pakete und Werkzeuge von außen bringen könnten, steht im Kapitel [Externe Quellen und Werkzeuge](12-externe-quellen.md).

## Das Gesamtbild aus den Welt-Durchgängen

**Die größte Schwäche ist nicht die Qualität der vorhandenen Animationen, sondern dass an den Schlüsselstellen keine läuft.** Das Muster M-05 im Kapitel Weltübergreifend zählt dreizehn Stellen, an denen die Handlung nur im Text steht: die Gesangsnummer am Zauberwald, die Besen im Turmkeller, das Finale im Thronsaal, Stadionlauf, Speerwurf und Parade in Welt 2, Opas Nachricht und das Déjà-vu in Welt 3. An mehreren davon liegt die passende Animation vor und wird in der Szene nicht benutzt.

**Wiederkehrende Mängel an vorhandenen Animationen**, soweit die Welt-Prüfer sie gefilmt haben:

- Sprünge ohne Zwischenpose und wechselnde Größe zwischen den Bildern (Pixels `aufwachen` mit drei Bildern, sein Sprung auf die Werkbank mit zwei verschiedenen Flugbahnen).
- Figuren, die ins Leere arbeiten (der Steinmetz meißelt ohne Stein, R5-W2-03).
- Abreise und Ankunft zwischen den Welten als bloße Kreisblende; niemand wird eingesaugt.
- Übergaben ohne Bewegung: Gegenstände wechseln nur im Text den Besitzer.
- Rutschende Füße bei Sondergängen (Hermes joggt auf der Stelle, R5-W2-27).

Die Tabellen „Kandidaten für bessere Animationen“ am Ende dieses Kapitels nennen je Stelle, was stört und was gebraucht würde.

## Durchgang A: Bestand und Ablauf aus den Dateien

## an-a: Animationen, Bestand und Ablauf aus den Dateien (Review 21.11.2026, Fortsetzung Cloud 25.11.)

- **Rolle:** Technical Artist, Animations-Prüfer `an-a`.
- **Umfang:** alle spielbaren Abschnitte (Prolog, Welt 1, Welt 2, Welt 3, Zwischenspiele), alle Figuren (`game/daten/figuren/*.json`, Bögen `game/grafik/figuren/`), alle Ambiente-Schleifen und Effekte (`game/grafik/ambiente/`, `tools/ambiente.yaml`), bewegte Props.
- **Wie geprüft:** nur aus den Dateien, ohne das Spiel zu starten. Bestand und Abgleich per Skript (JSON gegen Code, Gesten-Regie, Statusliste, Skript), Ablauf per Messung an den Bögen (Pillow), Sichtprüfung über Kontaktbögen und GIFs in Spieltempo. Einbau und Sinn im laufenden Spiel prüft `an-b`.
- **Geprüfter Stand:** Branch `claude/project-thread-me923s` (= `main` auf `04c5a79f` plus Review-Dateien).
- **Belege:** `belege/an-a/`. **Werkzeuge:** `werkzeuge/an-a_*.py` (Liste am Ende).

Stand der Notiz: in Arbeit (Blöcke werden nach und nach ergänzt).

### Für an-b: im Spiel ansehen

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

## Durchgang B: Alle Animationen im laufenden Spiel

## Animationen im laufenden Spiel: Einbau, Sinn und flüssiger Ablauf (`an-b`)

Rolle: Technical Artist mit Blick auf Regie. Umfang: Prolog, Welt 1, Welt 2, Welt 3, drei Zwischenspiele. Geprüft wird, wie die Animationen **im laufenden Spiel** sitzen (Moment, Stelle, Größe, Tempo, Abbruch, Wirkung) und ob sie dort rund laufen (Ruckeln, Schleifennaht, Fußrutschen, Übergänge, sonstige Schwächen). Bestand und Messwerte aus den Bögen liefert `an-a` (`notizen/an-a.md`, `belege/an-a/`); hier steht, wie es im Spiel wirkt.

Geprüfter Commit: `main` `04c5a79f` plus Review-Dateien (Branch `claude/project-thread-me923s`).

Stand: **in Arbeit** (angelegt 25.11.2026, fortgesetzt 02.12.2026). Fund-IDs: `R5-AN-51` und weiter (1 bis 50 gehören `an-a`). Funde der Welt-Prüfer werden mit ihrer ID bestätigt oder ergänzt, nicht neu nummeriert.

### Wie geprüft wurde

- Fernsteuerung (`werkzeuge/cloud/fs`, echte Klicks, kein Testmodus), Lauf-Ordner `/home/user/lauf/an-b/…` (am 25.11. `/home/user/lauf/an-b-p1`). Ausgangslagen: „Neues Spiel“ für den Prolog, sonst die Kontrollpunkte der Welt-Prüfer aus `kontrollpunkte/<abschnitt>/` (je Sprung ein frischer Prozess, Stand im Hauptmenü geholt). Nichts im Code ausgelöst.
- **Aufnahme und ihre Grenze.** Der Container rendert mit Software-Grafik neben zwei weiteren Godot-Prozessen nur rund 6 bis 10 Bilder je Echtsekunde. Ein Film in Tempo 1 mit 12 Bildern/s hat deshalb ungleiche Abstände (Eröffnung: Median 0,105 s statt 0,083 s, 114 von 708 Abständen über dem 1,6-fachen Soll, größter 0,34 s). **Solche Filme zeigen, ob und wann etwas läuft, aber nicht, ob es ruckelt.** Für das Urteil „rund / brauchbar / schwach“ wird deshalb in **Zeitlupe** gefilmt: `film an NAME 30`, danach `tempo 0.25` (oder `film an NAME 20` und `tempo 0.5`). Das Spiel rechnet dann je gerendertem Bild nur 0,04 Spielsekunden weiter; jedes Animationsbild ab 40 ms Dauer wird erfasst, die Abstände in Spielzeit sind gleichmäßig. Die GIFs laufen in Spieltempo (Bildrate aus `fps.txt`). Prüfung der Abstände über die Änderungszeit der Bilddateien: `werkzeuge/an-b_film.py FILMORDNER` (ohne weitere Angaben nur die Zeitprüfung).
- Je Szene ein Kontaktbogen aus Einzelbildern (angesehen) und, wo es etwas zu zeigen gibt, ein GIF als Ausschnitt unter `belege/an-b/`.
- Urteil je Animation: **rund** (gleichmäßig, keine Sprünge, Übergänge sauber), **brauchbar** (läuft, kleine Schwäche, fällt beim Spielen kaum auf), **schwach** (fällt auf; mit GIF belegt).

### Prolog

#### Szenenliste Prolog

| Nr. | Raum | Auslöser | Figur, Animation | Art | Kommt sie, sitzt sie? | Ablauf im Spiel | Urteil / Fund |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-01 | Wohnzimmer | Eröffnung nach „Neues Spiel“ | Max liegt auf dem Sofa (`pose` liegen), redet im Liegen | Pose, Reden | ja; Mund bewegt sich am liegenden Kopf, Handy über dem Gesicht | – | in Ordnung (wie `pr-p`) |
| P-02 | Wohnzimmer | Zeile `P0_WOHN_MAX_0060` „…“ und `0070` | Max setzt sich auf, steht auf (`vom_sofa_aufstehen`, 9 Bilder), streckt sich | Posenfolge | ja, zur Zeile; Decke bleibt auf dem Sofa liegen | Liegen → Sitzen ist eine **Überblendung** (zwei halb durchsichtige Max für rund 0,2 s), danach gleichmäßig über Sitzen, Vorbeugen, Stehen; kurze Streck-Pose mit den Händen am Kopf, dann Reden | brauchbar (Überblendung statt Zwischenbild; Film `eroeffnung`, Bilder 631–650) |
| P-03 | Wohnzimmer | Bodenklick | Max `walk` seitlich, schräg nach vorn | Gang | Start ohne Verzögerung, Halt ohne Nachrutschen | Zeitlupe 30 Bilder/s: Beine wechseln gleichmäßig, rund 133 px/s bei Skala 0,95, Schrittfolge 8 Bilder je 0,48 s passt zur Strecke (kein sichtbares Rutschen), Kopf und Rumpf ruhig | rund (Film `gang_wohn`, Bilder 33–68) |

(Tabelle wird fortgesetzt.)

### Funde

(folgt je Abschnitt)

### Werkzeug

- [`werkzeuge/an-b_film.py`](../werkzeuge/an-b_film.py): Zeitprüfung eines Films (Bildabstände aus den Änderungszeiten), Kontaktbogen mit Bildnummern (`--bogen`, `--alle`, `--box`), GIF-Ausschnitt mit Größengrenze (`--gif`, `--max-kb`).
- Regieanweisungen aller Skripte als Auszug (nur Arbeitsdatei, nicht im Repo); die Liste „Regie ohne Geste“ von `an-a` (`belege/an-a/regie_ohne_geste.csv`, 128 Zeilen) dient als Hinweisliste für fehlende Animationen.
- `film an` stellt Tempo 1 ein; ein `tempo 0.25` **nach** `film an` gilt bis `film aus`. Die Bildrate in `fps.txt` ist dann Spielzeit, nicht Echtzeit.

## Kandidaten für bessere Animationen (aus den Welt-Durchgängen)

### Prolog

| Figur | Animation | Wo | Was stört | Beleg | Was gebraucht wird |
| --- | --- | --- | --- | --- | --- |
| Pixel | `aufwachen` (3 Bilder) | Dachboden, Weck-Szene | Sprung von eingerollt zu stehend ohne Zwischenpose; die Posen sind verschieden groß (die geduckte Pose ist sichtbar kleiner als die stehende), der Kater „pumpt“. | [`belege/pr-p/anim_pixel_aufwachen.gif`](../belege/pr-p/anim_pixel_aufwachen.gif), `anim_pixel_aufwachen_bogen.png` | 6 bis 8 Bilder: Ohr zuckt, Nase hebt sich, ein Auge, zweites Auge (so steht es im Erzählertext `P0_DACH_NAR_0290`), strecken, aufstehen; gleiche Größe wie `stehen`. |
| Pixel | `springen` (7 Bilder) | Dachboden, Ende P1, Sprung auf die Werkbank | Flugbahn springt: Luftpose am Boden, dann zwei Bilder Lauf am Boden, dann ein hoher Bogen bis über das Regal und Landung in Streckpose. Wirkt wie zwei verschiedene Sprünge. | [`belege/pr-p/anim_pixel_sprung_werkbank.gif`](../belege/pr-p/anim_pixel_sprung_werkbank.gif), `anim_pixel_sprung_werkbank_bogen.png` | Anlauf (2), Abdrücken (1), Flug in flachem Bogen zur Tischkante (3), Landen und Setzen (2); Weg als Kurve im Code, nicht höher als die Tischplatte plus eine Katzenlänge. |
| Opa | Szenenspiel | Dachboden, Auftrag-Szene (137 s) | Opa steht die ganze Szene auf einem Fleck; `walk`, `werkbank`, `panik`, `kopf_kratzen` kommen nicht vor. | [`belege/pr-p/dach_auftrag_szene_137s_zwei_figuren_am_rand.png`](../belege/pr-p/dach_auftrag_szene_137s_zwei_figuren_am_rand.png) | Keine neue Grafik nötig: vorhandene Animationen in die Szene einbauen; zusätzlich eine Zeige-Geste für Opa (4 bis 5 Bilder). |
| Max | Hinknien zur Katze | Dachboden, Weck-Szene und Servieren | Max steht aufrecht über Pixel; „unter die Nase halten“ und „servieren“ haben kein eigenes Bild. | [`belege/pr-p/dach_wecken_max_steht_auf_pixel.png`](../belege/pr-p/dach_wecken_max_steht_auf_pixel.png) | 5 bis 6 Bilder: in die Hocke gehen, Arm mit Dose bzw. Tasse nach unten, halten, aufstehen. |
| Pixel | Fressen | Dachboden, Servieren | Pixel bekommt die Tasse und steht nur da; gefressen wird im Text. | [`belege/pr-p/anim_pixel_sprung_werkbank.gif`](../belege/pr-p/anim_pixel_sprung_werkbank.gif) (Anfang) | 4 Bilder Kopf in der Tasse als Schleife; Tasse als kleines Prop vor ihm. |
| Max, Pixel | Einsaugen in den Zapp-O-Mat | Dachboden, Ende P3 (und jede Abreise) | Der Höhepunkt des Prologs ist eine Blende: Ein Kreis schließt sich auf den Fernseher und geht gleich wieder auf, Max und Opa stehen unverändert da, zwei Sekunden später wird das Bild schwarz. Niemand wird eingesaugt, Opas `panik` ist nicht zu sehen. Die Landung am Dorfplatz (Max fällt ins Bild und liegt auf dem Gesicht) ist dagegen gut. | [`belege/pr-p/anim_abreise_nach_welt_1.gif`](../belege/pr-p/anim_abreise_nach_welt_1.gif), `anim_abreise_irisblende_max_bleibt_stehen.png` | Max und Pixel als gestreckte, kleiner werdende Sprites zum Bildschirm ziehen (6 bis 8 Bilder oder Verformung im Code), Bildschirm blitzt, erst dann die Kreisblende; Opa mit `panik` daneben. |
| Opa, Max | Übergabe Reisetasche und Zettel | Dachboden, P3 | Tasche und Zettel wechseln nur im Text den Besitzer; Opa steht mit dem Gesicht an Max' Rücken. | [`belege/pr-p/dach_p3_szene_standbild.png`](../belege/pr-p/dach_p3_szene_standbild.png) | Tasche als Prop in Opas Hand, Geste „überreichen“ (4 bis 5 Bilder), Max `aufheben`; Standpunkte mit Abstand. |
| Max, Opa | Reden im Gespräch | Dachboden | Die Figuren stehen beim Gespräch ineinander (R5-P-12, R5-P-23); die Sprechanimation ist dadurch kaum zu sehen. | [`belege/pr-p/dach_max_opa_gesichter_ueberlappen_vierte_option_abgeschnitten.png`](../belege/pr-p/dach_max_opa_gesichter_ueberlappen_vierte_option_abgeschnitten.png) | Keine neue Grafik; Abstand herstellen. |

### Welt 1

| Figur oder Objekt | Bewegung | Datei | Bildzahl und Größe | Was daran schwach ist | Was man bräuchte |
| --- | --- | --- | --- | --- | --- |
| Zauberbesen (Turmkeller) | Lauf auf der Route, Abgang in die Kammer | `game/grafik/figuren/zauberbesen.png` | `fegen` 3 Bilder, 100 px hoch; `walk` = Standbilder | gleitet beim Fahren; Abgang in die Kammer wird nicht gespielt | Fege-Lauf von der Seite, 6–8 Bilder, etwa 48 × 100; kurzer „hinterherjagen“-Zyklus |
| Übungsbesen (Klassenzimmer) | jagt Pixels Haaren nach | `…/uebungsbesen.png` | `jagen` 5 Bilder, 74 px; `walk` = Standbilder | nur einmalige Geste, kein Laufzyklus | derselbe Besen-Lauf wie oben |
| Smaugi | Sitzen, Atmen, Reden | `…/smaugi.png` | `idle` 4, `talk` 4 Bilder, 250 px hoch | große Figur mit wenig Bewegung; `walk` = Standbilder | Atem-Schleife 8 Bilder (Bauch, Flügel), Blinzeln, Rauch aus den Nüstern |
| Huhn Berta | Flattern auf den Balken | `…/huhn.png` | `springen` 7 Bilder, 34–47 px; `walk` = Standbilder | Flucht ist ein Sprungbogen ohne Flügelschlag | Flattern 4–6 Bilder, etwa 40 × 40, Seitenansicht |
| Schwan (Wasserschloss) | Schwimmen | `…/schwan.png` | `idle` 4 Bilder, 79 px; `walk` = Standbilder | steht im Wasser | Schwimm-Schleife 4–6 Bilder mit Wasserring |
| Schmiede-Ziege, XXL-Ziege | Gehen von der Seite | `…/schmiede_ziege.png`, `…/xxl_ziege.png` | `gehen` 8 Bilder; 93 und 236 px hoch | XXL-Ziege schwankt in der Höhe 223–244 px (9 %) | Gehzyklus Vierbeiner von der Seite, 8 Bilder, sauber auf einer Fußlinie |
| Pixel im Ziegenfell | Gehen | `…/pixel_ziege.png` | `gehen` 8 Bilder, 56–61 px | Höhe schwankt, `walk` = Standbilder als Rückfall | Gehzyklus Katze mit Fell, 8 Bilder, etwa 64 × 60 |
| Waldemar | Musical-Nummer | `…/waldemar.png` | `musical` 3 Bilder in 16 Schritten, 270 px | drei Bilder für die größte Nummer der Welt | Tanz- oder Gesangsschleife 8–12 Bilder (Arme, Schritt), dazu Notenblasen als Effekt |
| Waldemar | Fußbad | `…/waldemar.png` | `fussbad` 2 Bilder | zwei Bilder | Hinsetzen 4–6 Bilder plus Planschen-Schleife 4 Bilder, Wasserspritzer als Effekt |
| Max | Laute spielen | `…/max.png` | fehlt | Max steht beim Spielen still | Zupfen 4–6 Bilder, 185 px hoch, Seitenansicht |
| Max | Melken | `…/max.png` | `melken` 8 Bilder × 140 ms, 136–141 px | im Spiel gesehen: gut lesbar, aber nach einer Sekunde vorbei und nur ein Durchgang | zwei bis drei Durchgänge oder eine Schleife „Armzug“ 4 Bilder, Milchstrahl in den Krug als Effekt |
| Niesrosen (Zauberwald) | Aufgehen, Pollenwolke | Hintergrund, kein eigenes Bild gefunden | fehlt | Rosen „öffnen sich“ nur im Text | Blüten-Schleife 4–6 Bilder (zu, halb, offen) und Wolken-Effekt |
| Fackeln (Bergwerk, Turm) | Flamme | Ambiente | nicht geprüft | laut `offene-punkte.md` Flammen nach dem Umrechnen blass | Feuer-Schleife 4–6 Bilder, 16 × 24 |
| Gollo, Grimmzahn, Minka | Reden | jeweilige Sheets | `talk` 4 Bilder | nur Mund, keine Geste (die Gesten-Fassungen sind zu groß und deshalb ungenutzt) | Rede-Geste in Standhöhe, 6–8 Bilder |

### Welt 2

| Figur | Animation | Wo | Was stört | Beleg | Was gebraucht wird |
| --- | --- | --- | --- | --- | --- |
| Max | Stadionlauf (fehlt; `barfuss` gibt es nur für den Lauf ohne Öl) | Stadion, Tag 1 | Max steht 100 s an der Startlinie, der Erzähler läuft für ihn. | [`belege/pr-w2/stadion_tag1_lauf_max_steht_leonidas_rennt_hinaus.png`](../belege/pr-w2/stadion_tag1_lauf_max_steht_leonidas_rennt_hinaus.png) | Lauf über die Bahn mit dem vorhandenen 8-Bilder-Lauf (Meshy-Clip plus Teile-Rig), geflügelte Sandalen als Zusatz am Fuß, zwei wegfliegende Sandalen als Effekt, Kamerafahrt. |
| Max | `katapult` (2 Bilder) | Werkstatt (Training), Hebel-Minispiel | Flug ohne Ortswechsel neben der Badewanne; im Minispiel ein graues Rechteck. | [`belege/pr-w2/werk_heureka_und_training_ohne_archimedes_max_fliegt_neben_der_wanne.png`](../belege/pr-w2/werk_heureka_und_training_ohne_archimedes_max_fliegt_neben_der_wanne.png), [`belege/pr-w2/hebel_minispiel_platzhalter_auswahl_verdeckt_korb.png`](../belege/pr-w2/hebel_minispiel_platzhalter_auswahl_verdeckt_korb.png) | 5 bis 6 Bilder (Hocken, Abheben, Streckung, Scheitel, Landung in der Hocke), als Bogen über dem Hebel bewegt; drei Weiten. |
| Pixel | Klettern und Sprung (fehlt) | Agora, R6a | „Klettert, springt, hängt kurz am Adler“ ist nur Text; Pixel sitzt. | [`belege/pr-w2/agora_r6a_pixel_klettert_nur_im_text.png`](../belege/pr-w2/agora_r6a_pixel_klettert_nur_im_text.png) | Sprung-Zyklus (Katzen-Sprung, 6 Bilder) an drei Stationen der Säule, Hänge-Pose, Fall; Sandale als Prop. |
| Archimedes | Rückkehr nach `heureka` (fehlt) | Werkstatt | Er bleibt draußen und spricht elf Zeilen von außerhalb. | wie oben | Normaler Gang zurück durch die Tür, eine Pose „zieht den Gürtel zu“. |
| Leonidas | Rückkehr nach `losrennen` (fehlt) | Stadion | „Zurück, außer Atem“ hat kein Bild; die Figur fehlt danach. | [`belege/pr-w2/stadion_nach_tag1_leonidas_fehlt_hermes_joggt_auf_pixel.png`](../belege/pr-w2/stadion_nach_tag1_leonidas_fehlt_hermes_joggt_auf_pixel.png) | Rücklauf mit demselben Zyklus gespiegelt, Keuch-Pose (2 Bilder). |
| Steinmetz | `meisseln` (2 Bilder, Schleife) | Nil-Delta | meißelt in die Luft, kein Werkstück. | [`belege/pr-w2/nil_steinmetz_meisselt_in_die_luft.png`](../belege/pr-w2/nil_steinmetz_meisselt_in_die_luft.png) | Steinblock als Prop vor der Figur; drittes Bild (Ausholen). |
| Sobek | Verbeugen im Wasser, Kriechen an Land | Nil-Delta | Verbeugung gibt es nur für das Land-Bild; im Wasser nichts, nach dem Duell liegt er im Sand. | [`belege/pr-w2/nil_sobek_nach_duell_im_sand_unter_faehrmann.png`](../belege/pr-w2/nil_sobek_nach_duell_im_sand_unter_faehrmann.png) | Kopf-Nicken im Wasser (3 Bilder), Aus-dem-Wasser-Kriechen (4 Bilder). |
| Opa, Sack | Übergabe, Verwandlung, Staubwolke; Pixel niest | Dachboden, Zwischenspiel 2 | 3 Minuten ohne Bewegung. | [`belege/pr-w2/zs2_ankunft_drei_minuten_standbild.png`](../belege/pr-w2/zs2_ankunft_drei_minuten_standbild.png) | Sack als Prop in zwei Fassungen mit Glitzer-Effekt, Staubwolke (4 Bilder), Nies-Geste für Pixel (3 Bilder). |
| Fährmann, Sobek | `staken`, `faehre_ziehen` | alle drei Stege | Die Fahrt hat kein Bild; der Raum wechselt hart. | – | Zwei Sekunden Abfahrt: Fähre als Prop gleitet aus dem Bild, Sobek zieht. |
| Hermes | `joggen` (Schleife) | Stadion, Büro | Dauerlauf ohne Pause wirkt nach Minuten mechanisch; steht in Pixel. | [`belege/pr-w2/stadion_nach_tag1_leonidas_fehlt_hermes_joggt_auf_pixel.png`](../belege/pr-w2/stadion_nach_tag1_leonidas_fehlt_hermes_joggt_auf_pixel.png) | Zwei Pausen-Gesten (auf die Sonnenuhr sehen, Beutel prüfen). |
| Ramses, Fächerwedler | Auftritt im Stadion (fehlt) | Stadion, Tag 1 | stehen plötzlich links im Sand. | [`belege/pr-w2/stadion_tag1_lauf_max_steht_leonidas_rennt_hinaus.png`](../belege/pr-w2/stadion_tag1_lauf_max_steht_leonidas_rennt_hinaus.png) (Bild 60) | Einblenden reicht; besser Sänfte oder Loge im Hintergrund. |

### Welt 3

| Rang | Stelle | Heute | Vorschlag | Aufwand |
| --- | --- | --- | --- | --- |
| 1 | R3a: Pixel geht zweimal am Automaten vorbei | sitzt still (R5-W3-26) | zwei gleiche Läufe mit dem vorhandenen Trab | klein |
| 1 | R13: Tasse, Piepsi, Opas Nachricht | nichts davon im Bild (R5-W3-24) | Pixel läuft zum Tisch, Tasse kippt (zwei Zustandsbilder), Piepsi ins Bild rücken, blaues Flackerbild für die Nachricht | mittel; Hologramm-Bilder gibt es laut W3-07 schon |
| 2 | Kammer 3: Tür springt auf, Bernd schwebt weg | Zustand wechselt nach dem Text | Zustandswechsel an den Anfang der jeweiligen Erzählzeile ziehen | klein (Reihenfolge im Skript) |
| 3 | Kammer 1: Portal | 8 s nach dem Erzähler | Portal mit der Zeile „Max drückt ab“ öffnen | klein |
| 4 | Übergaben und Tausche aus der Ferne (R12, Büro, Kammer 1 und 3, Kern, Eimer) | Max bleibt 200 bis 300 px weg | Gehe-Punkt vor der Aktion | klein je Stelle |
| 5 | Kammer 1: Bodenschalter | Max betritt ihn nie (R5-W3-07) | nach dem Tausch auf den Schalter laufen, Schalter-Zustand „gedrückt“ | klein bis mittel |
| 6 | Dachboden-Ankunft | 200 s Standbild | Opa hebt die Zelle (eine Pose), Pixel springt in die Kiste (vorhandener Sprung), Zelle auf die Werkbank | mittel |
| 7 | rote Pastille | harte Blende | Morphäus fängt den Kater (P30) oder wenigstens eine Schluck-Geste von Max | mittel (Grafik offen) |
| 8 | Ankunft Unterstadt | Max steht einfach da | F21 (Max in der Pfütze) | Grafik offen |
| 9 | erstes Aufwachen | Pixel sitzt am Boden statt auf Max' Brust; Tüte ohne Geste | Pixel springt von der Kapsel; vorhandene „gibt“-Geste für die Tüte | klein |
| 10 | R9a | Kalle spricht aus dem Off | Kalle mit Trommel kurz ins Bild oder die Zeile als Funkspruch kennzeichnen | klein |
| 11 | Turm: Locher, Konfetti | nur Text | G06 | Grafik offen |
