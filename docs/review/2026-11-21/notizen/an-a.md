# an-a: Animationen, Bestand und Ablauf aus den Dateien (Review 21.11.2026, Fortsetzung Cloud 25.11. und 2.12.)

- **Rolle:** Technical Artist, Animations-Prüfer `an-a`.
- **Umfang:** alle spielbaren Abschnitte (Prolog, Welt 1, Welt 2, Welt 3, Zwischenspiele), alle Figuren (`game/daten/figuren/*.json`, Bögen `game/grafik/figuren/`), alle Ambiente-Streifen und Effekte (`game/grafik/ambiente/`).
- **Wie geprüft:** nur aus den Dateien, ohne das Spiel zu starten. Bestand und Abgleich per Skript (JSON gegen Code, Gesten-Regie, Statusliste, Skript), Ablauf per Messung an den Bögen (Pillow), Sichtprüfung über Kontaktbögen. Einbau und Wirkung im laufenden Spiel prüft `an-b` (`notizen/an-b.md`).
- **Geprüfter Stand:** Branch `claude/project-thread-me923s` (= `main` auf `04c5a79f` plus Review-Dateien).
- **Belege:** `belege/an-a/`. **Werkzeuge:** `werkzeuge/an-a_*.py` (Liste am Ende). Fund-IDs `R5-AN-01` bis `R5-AN-17`.
- **Grenze dieser Prüfung:** Ich kann GIFs nicht als Bewegung sehen, nur Einzelbilder. Jedes Urteil stützt sich auf die Bildfolge im Kontaktbogen und auf Messwerte. Ob etwas im Spieltempo wirklich ruckelt oder rutscht, entscheidet `an-b` am laufenden Spiel; die Liste dafür steht am Ende.

## Kurzfassung

- **Bestand:** 81 Figurenbögen mit 508 Animationen (2247 Einzelbilder) und 125 Ambiente-Streifen, zusammen 633. Von den Figuren-Animationen sind 423 im Spiel gerufen, 44 gebaut und nie gerufen, 41 Altfassungen. Von den Streifen sind 93 genutzt, 26 durch eine `_v02`-Fassung abgelöst, 5 ungenutzt, 1 ist ein Ausschnitt fürs Layout.
- **Kein Aufruf läuft ins Leere:** Alle 658 Zeilen-IDs der Gesten-Tabellen, alle 83 Warte-Einträge und alle Läufer im Code finden ihre Animation. Alle Bogenmaße passen zum JSON, kein Bild ist leer (außer den fünf Stimmen-Bögen, gewollt).
- **Urteil über alle 467 Animationen im Spiel:** 178 laufen rund, 251 sind brauchbar, 28 schwach (22 davon im Spiel gerufen), 10 entfallen (Stimmen ohne Bild). Ambiente (93 genutzte): 79 rund, 12 brauchbar, 1 schwach, 1 Standbild.
- **Funde:** 0 kritisch, 8 wichtig, 9 kosmetisch. Die wichtigsten:
  1. `R5-AN-01`: Pixel wechselt bei jedem Satz die Zeichnung (Stand und Reden sind zwei verschiedene Kater).
  2. `R5-AN-11`: In Welt 2 reden alle 21 Menschen über einen Wechsel ganzer Posen statt über den Mund, fünf davon nur zwischen zwei Bildern. Die alte Mund-Schleife liegt noch als `talk_alt` im Bogen.
  3. `R5-AN-07`: Minka: Gang mit rosa Randpixeln und wechselnder Beinfarbe, Stand blickt in die andere Richtung als Gang und Putzen.
  4. `R5-AN-09`: Bei sechs Figuren passt die Schrittfolge rechnerisch nicht zum Lauftempo im Code (Humbert, Waldemar, Rotkäppchen, XXL-Ziege, Fährmann zu schnelle Beine; Minka zu langsame).
  5. `R5-AN-12`: Beim Philosophen wechselt beim Reden das ganze Fass Farbe und Form.

## Für an-b: im Spiel ansehen

Verdachtsfälle aus den Bögen, die nur im laufenden Spiel zu entscheiden sind. Stand 2.12., endgültig.

**Gang gegen Tempo (rutschen oder trippeln die Füße?)** Schätzung „Tempo ohne Rutschen“ aus der Schrittweite am Bogen, zwei Verfahren, grob (`belege/an-a/gaenge.csv`); Raster-GIFs mit dem Code-Tempo unter `belege/an-a/gang/`.

| Figur, Gang | Bogen (Schätzung px/s) | Code (px/s) | Wo | Verdacht |
| --- | --- | --- | --- | --- |
| Humbert `walk` (8 × 60 ms) | 102–217 | 60 | Taverne, Gang zur Kellertür (`room_taverne.gd:145`) | Beine 2- bis 3-mal schneller als der Weg: Tritt auf der Stelle |
| Waldemar `walk` (12 × 45 ms = 0,54 s) | 100–319 | 90 | Trollbrücke (`dialog_waldemar.gd:32`) | wie oben |
| Rotkäppchen `walk` (8 × 60 ms) | 146–221 | 90 / 110 | Dorfplatz (`room_dorfplatz.gd:277/279`) | wie oben |
| XXL-Ziege `gehen` (8 × 110 ms) | 148–220 | 90 | Dorfplatz (`room_dorfplatz.gd:275`) | wie oben |
| Fährmann `walk` (8 × 95 ms) | 64–137 | 45 | Nil, Steg (`welt_2.gd:550`) | wie oben, schwächer |
| Minka `walk` (16 × 66 ms) | 35–43 | 80 / 110 | Taverne (`room_taverne.gd:134/135`) | umgekehrt: gleitet schneller, als die Beine greifen |
| Schwarze Katze `walk` | 33–43 | 55 | Welt 3 (`welt_3.gd:516`) | leichtes Gleiten |
| Opa `walk` (12 × 120 ms) | 6–42 | 55 | Dachboden (`room_dachboden.gd:85`) | kleine Schritte; gleitet er? |
| Pixel `walk` (8 × 30 ms = 0,24 s) | 92 | 110 (Taverne 60) | überall | sehr schnelle Beinfolge mit kurzen Beinen: Flimmern? In der Taverne auf der Stelle? (alt W3-NS-02) |
| Max `hexenschuss_gehen` (8 × 85 ms) | 16–138 (unsicher) | 90 | Welt 3 nach dem Hexenschuss | alt W3-R08-04: gleitet er noch? |

**Zeichnung springt (anderes Bild als der Stand)**

- Pixel `talk` gegen `idle` (`R5-AN-01`): fällt der Wechsel bei jedem Satz auf? Beleg `folgen/pixel_talk.png`.
- Pixel `aufstehen`, `hinlegen`, `schnuppern` (`R5-AN-02`): pumpt der Kater?
- Max `hinsetzen` in der Werkstatt, Training (`W2_TRAI_MAX_0040`, `0130`): mitgemalte Kiste; steht dort eine Kiste, ein Hebel, oder taucht die Kiste mit dem zweiten Bild auf? (`R5-AN-04`)
- Max `melken`: gemalte Ziege im Bild. Wird die Raum-Ziege ausgeblendet oder stehen zwei da? Ebenso Alwin `ruehren` (Kessel, `R5-W1-21`) und Pixel `minka_umgarnen` (Minka).
- Max `bohne`, `fallen`, `katapult`, `kochloeffel`: Einstieg nicht aus dem Stand (`R5-AN-06`); `diskus`: Sprung vom Stand in die Hocke (`R5-AN-05`).
- Goblin 1 `pickel` (Ruhe-Schleife im Bergwerk): zuckt die Figur zwischen zwei Zeichnungen? (`R5-AN-08`)
- Philosoph `talk`: flackert das Fass? (`R5-AN-12`)
- Die 21 Menschen der Welt 2 beim Reden: wirkt der Posenwechsel als Reden oder als Zucken? Am deutlichsten bei Archimedes, Beamter 2, Cicero, Leonidas, Ramses (je zwei Bilder im 0,75-s-Wechsel) (`R5-AN-11`).

**Blickrichtung**

- Minka: Stand und Reden sind nach links gezeichnet, Gang und zwei von drei Putz-Bildern nach rechts. Schaut sie beim Reden vom Gesprächspartner weg, läuft sie rückwärts? (`R5-AN-07`)

**Sonstiges**

- Max `gehen_vorn` / `gehen_hinten`: Beine bewegen sich kaum; `gehen_hinten` hat einmal je Folge einen 4,3-fachen Schritt (Ruck?).
- Max `katapult`: Bilder 4–13 fast gleiche Flugpose; trägt die Bewegung der Tween?
- Welt-3-Gesten von Max mit 2–3 Bildern (`handy`, `pastille`, `tasche`, `hochhalten` und neun weitere): reicht die Haltezeit von 0,6 s, damit man die Pose liest?
- Ratte in der Apothekengasse (`w3_ratte`, `R5-AN-15`): wechselt sie beim Laufen die Pose und blinkt sie?
- Zwischenspiel 2: `effekt_verwandlung` und `effekt_staubwolke` stehen im Code (`room_dachboden.gd:601`, `605`); `pr-w2` hat in der Szene keine Bewegung gesehen. Spielen sie?
- Smaugi, Huhn, Schwan: `walk` ist der Stand (alt A-06). Im Code läuft keine der drei Figuren; nur prüfen, falls doch eine bewegt wird.

## A. Bestand

Vollständige Tabelle: `belege/an-a/bestand.csv` (508 Zeilen; Spalten Abschnitt, Figur, Animation, Art, erstes Bild, Bildzahl, Schritte, ms, Dauer, Schleife, Aufruf-Status, Aufruf-Art, Fundstellen, Vorgabe, **Urteil**, **Schwäche**, Herkunft des Urteils). Ambiente: `belege/an-a/ambiente.csv` (125 Zeilen, mit Bildzahl, Bildern je Sekunde, Ablauf, Räumen, Messwerten, Urteil, Schwäche). Zusammenfassungen: `bestand_zusammenfassung.md`, `bestand_je_figur.md`, `urteile_zaehlung.md`.

### Die drei Abgleiche

1. **Im Code gerufen?** Gesucht über die Tabellen `ZEILE`, `RUHE`, `WARTEN` (`gesten_einsatz.gd`, `gesten_welt_1.gd` bis `gesten_welt_3.gd`; Kürzel je Welt aufgelöst), direkte Aufrufe (`geste`, `rede_geste`, `laufen_zu`, `_figur_laeuft`, `_figur_bild`, `springen_zu`), Namensmuster (`gehen_vorn` → `walk_d`, `gehen` ersetzt `walk`, Ersatzgänge `joggen`, `losrennen`, `heureka` …) und Varianten (`grafik_laden`). Ergebnis: 423 genutzt, 44 ungenutzt, 41 Altfassung (`*_alt`).
2. **In Gesten-Regie, Statusliste oder Skript verlangt?** 4 genutzte Animationen haben keine Vorgabe: Max `hexenschuss_gehen`, `nudeln`, `tippen`; Huhn `springen`.
3. **Verlangt, aber nicht vorhanden?** Kein Tabellen-Eintrag ohne Animation, kein Läufer ohne Gang. 12 Shot-IDs der Statusliste sind nicht im Spiel (`status_offen.csv`): PF-B04, PF-B05, PF-B06, PF-B07, PF-B09, PF-B10, W1-B88, W2-P17, W3-F21, W3-P30, W3-B36, W3-G06. 128 Skriptzeilen haben in der Regie-Spalte ein Bewegungswort, aber keinen Eintrag in `ZEILE` (`regie_ohne_geste.csv`: Prolog 4, Welt 1 53, Welt 2 36, Welt 3 22, Zwischenspiele 13). Das ist eine Hinweisliste, kein Fund je Zeile: Viele dieser Bewegungen spielt der Raumcode direkt, die großen Lücken stehen schon in den Kandidaten-Tabellen von `pr-p`, `pr-w1`, `pr-w2`, `pr-w3`.

| Abschnitt | Animationen | genutzt | ungenutzt | Altfassung |
| --- | --- | --- | --- | --- |
| übergreifend (Max, Pixel, Opa) | 84 | 73 | 7 | 4 |
| Welt 1 | 133 | 98 | 22 | 13 |
| Welt 2 | 166 | 134 | 8 | 24 |
| Welt 3 | 125 | 118 | 7 | 0 |
| **gesamt** | **508** | **423** | **44** | **41** |

Prolog und Zwischenspiele haben keine eigenen Figuren; dort spielen Max, Pixel und Opa. In den Tabellen stehen für den Prolog 64 Gesten-Einträge (Max `talk_hand` 49, `benutzen` 2, `gaehnen` 1; Opa `erklaeren` 7, `panik` 3, `kopf_kratzen` 2), für die Zwischenspiele 10 (Max `talk_hand` 9, Opa `erklaeren` 1). Dazu im Raumcode `vom_sofa_aufstehen`, Pixel `schlafen`, `aufwachen`, `hinlegen`, `stehen`, Opa `werkbank`.

### Je Figur

| Abschnitt | Figur | Animationen | Bilder | genutzt | ungenutzt | Altfassung | rund | brauchbar | schwach |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| übergreifend | max | 48 | 305 | 45 | 2 | 1 | 15 | 30 | 2 |
| übergreifend | opa | 9 | 72 | 7 | 0 | 2 | 6 | 1 | 0 |
| übergreifend | pixel | 27 | 137 | 21 | 5 | 1 | 4 | 16 | 6 |
| welt-1 | alwin | 6 | 38 | 4 | 1 | 1 | 3 | 2 | 0 |
| welt-1 | goblin_1 | 5 | 20 | 3 | 1 | 1 | 2 | 0 | 2 |
| welt-1 | goblin_2 | 5 | 24 | 3 | 1 | 1 | 2 | 2 | 0 |
| welt-1 | gollo | 6 | 32 | 4 | 2 | 0 | 4 | 2 | 0 |
| welt-1 | grimmzahn | 5 | 24 | 3 | 2 | 0 | 3 | 2 | 0 |
| welt-1 | huhn | 5 | 22 | 4 | 1 | 0 | 2 | 2 | 1 |
| welt-1 | humbert | 6 | 39 | 5 | 0 | 1 | 4 | 1 | 0 |
| welt-1 | maklerin | 5 | 23 | 3 | 1 | 1 | 2 | 2 | 0 |
| welt-1 | max_pilz | 5 | 38 | 5 | 0 | 0 | 3 | 2 | 0 |
| welt-1 | minka | 4 | 27 | 4 | 0 | 0 | 0 | 2 | 2 |
| welt-1 | moderwort | 7 | 40 | 5 | 1 | 1 | 4 | 2 | 0 |
| welt-1 | pixel_ziege | 4 | 20 | 4 | 0 | 0 | 3 | 1 | 0 |
| welt-1 | rotkaeppchen | 5 | 26 | 4 | 0 | 1 | 2 | 2 | 0 |
| welt-1 | schmied | 10 | 66 | 4 | 5 | 1 | 8 | 1 | 0 |
| welt-1 | schmiede_ziege | 5 | 32 | 5 | 0 | 0 | 3 | 2 | 0 |
| welt-1 | schwan | 4 | 15 | 3 | 1 | 0 | 2 | 1 | 1 |
| welt-1 | smaugi | 7 | 31 | 5 | 1 | 1 | 3 | 2 | 1 |
| welt-1 | stabmacher | 5 | 28 | 3 | 1 | 1 | 2 | 2 | 0 |
| welt-1 | toadi | 7 | 40 | 6 | 0 | 1 | 4 | 2 | 0 |
| welt-1 | uebungsbesen | 4 | 17 | 3 | 1 | 0 | 2 | 1 | 1 |
| welt-1 | waldemar | 7 | 36 | 6 | 0 | 1 | 3 | 1 | 2 |
| welt-1 | xxl_ziege | 5 | 30 | 4 | 1 | 0 | 2 | 2 | 1 |
| welt-1 | zauberbesen | 6 | 26 | 5 | 1 | 0 | 3 | 2 | 1 |
| welt-1 | zeldina | 5 | 32 | 3 | 1 | 1 | 3 | 1 | 0 |
| welt-2 | aegypter | 6 | 19 | 5 | 0 | 1 | 1 | 4 | 0 |
| welt-2 | archimedes | 6 | 18 | 5 | 0 | 1 | 1 | 3 | 1 |
| welt-2 | archimedes_handtuch | 4 | 20 | 4 | 0 | 0 | 3 | 1 | 0 |
| welt-2 | beamter_1 | 5 | 16 | 4 | 0 | 1 | 1 | 3 | 0 |
| welt-2 | beamter_2 | 7 | 22 | 6 | 0 | 1 | 2 | 3 | 1 |
| welt-2 | brian | 6 | 19 | 5 | 0 | 1 | 1 | 4 | 0 |
| welt-2 | cicero | 7 | 22 | 6 | 0 | 1 | 2 | 3 | 1 |
| welt-2 | faecherwedler | 6 | 22 | 5 | 0 | 1 | 2 | 2 | 1 |
| welt-2 | faecherwedler_gelb | 2 | 8 | 0 | 2 | 0 | 2 | 0 | 0 |
| welt-2 | faehrmann | 9 | 35 | 8 | 0 | 1 | 2 | 6 | 0 |
| welt-2 | hermes | 6 | 26 | 4 | 1 | 1 | 2 | 3 | 0 |
| welt-2 | hieron | 6 | 23 | 5 | 0 | 1 | 2 | 3 | 0 |
| welt-2 | hofkater | 7 | 35 | 6 | 0 | 1 | 3 | 3 | 0 |
| welt-2 | leonidas | 7 | 30 | 6 | 0 | 1 | 2 | 3 | 1 |
| welt-2 | nebet | 8 | 27 | 7 | 0 | 1 | 2 | 5 | 0 |
| welt-2 | philosoph | 7 | 27 | 6 | 0 | 1 | 2 | 3 | 1 |
| welt-2 | ramses | 7 | 24 | 6 | 0 | 1 | 3 | 2 | 1 |
| welt-2 | schildkroete | 5 | 31 | 5 | 0 | 0 | 3 | 2 | 0 |
| welt-2 | schreiber | 7 | 20 | 3 | 3 | 1 | 1 | 5 | 0 |
| welt-2 | sobek | 5 | 24 | 2 | 1 | 2 | 2 | 1 | 0 |
| welt-2 | sobek_land | 7 | 34 | 6 | 1 | 0 | 5 | 2 | 0 |
| welt-2 | sphinx_figur | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-2 | steinmetz | 6 | 17 | 5 | 0 | 1 | 1 | 4 | 0 |
| welt-2 | strassenmusiker | 5 | 17 | 4 | 0 | 1 | 1 | 3 | 0 |
| welt-2 | tiro | 7 | 22 | 6 | 0 | 1 | 1 | 4 | 1 |
| welt-2 | tourist | 5 | 15 | 4 | 0 | 1 | 1 | 3 | 0 |
| welt-2 | touristin | 6 | 20 | 5 | 0 | 1 | 1 | 4 | 0 |
| welt-2 | zeremonienmeister | 5 | 17 | 4 | 0 | 1 | 1 | 3 | 0 |
| welt-3 | bernd | 3 | 10 | 3 | 0 | 0 | 1 | 2 | 0 |
| welt-3 | deckert | 8 | 33 | 7 | 1 | 0 | 3 | 5 | 0 |
| welt-3 | frau_regenschirm | 3 | 11 | 3 | 0 | 0 | 1 | 2 | 0 |
| welt-3 | hausmeister | 8 | 25 | 8 | 0 | 0 | 2 | 6 | 0 |
| welt-3 | herr_vier | 11 | 34 | 11 | 0 | 0 | 1 | 10 | 0 |
| welt-3 | kalle | 10 | 32 | 10 | 0 | 0 | 2 | 8 | 0 |
| welt-3 | kalle_ohne_laptop | 2 | 6 | 0 | 2 | 0 | 1 | 1 | 0 |
| welt-3 | klon | 7 | 33 | 7 | 0 | 0 | 4 | 3 | 0 |
| welt-3 | max_ente | 3 | 10 | 1 | 2 | 0 | 1 | 2 | 0 |
| welt-3 | morphaeus | 13 | 48 | 12 | 1 | 0 | 3 | 10 | 0 |
| welt-3 | mutti | 4 | 11 | 4 | 0 | 0 | 1 | 3 | 0 |
| welt-3 | mutti_aus | 1 | 2 | 1 | 0 | 0 | 0 | 1 | 0 |
| welt-3 | opa_hologramm | 3 | 9 | 3 | 0 | 0 | 1 | 2 | 0 |
| welt-3 | orakel_oma | 9 | 27 | 9 | 0 | 0 | 2 | 7 | 0 |
| welt-3 | pastillenautomat | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-3 | piepsi | 5 | 14 | 5 | 0 | 0 | 1 | 4 | 0 |
| welt-3 | portalgeraet_stimme | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-3 | radio | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-3 | rebell | 3 | 9 | 3 | 0 | 0 | 1 | 2 | 0 |
| welt-3 | rebellin | 4 | 11 | 4 | 0 | 0 | 1 | 3 | 0 |
| welt-3 | schmidt | 10 | 36 | 9 | 1 | 0 | 3 | 7 | 0 |
| welt-3 | schmidt_ohne_brille | 2 | 6 | 2 | 0 | 0 | 1 | 1 | 0 |
| welt-3 | schwarze_katze | 2 | 9 | 2 | 0 | 0 | 0 | 2 | 0 |
| welt-3 | strassenmusiker_w3 | 3 | 12 | 3 | 0 | 0 | 2 | 1 | 0 |
| welt-3 | tuer | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-3 | weinender_mann | 3 | 9 | 3 | 0 | 0 | 1 | 2 | 0 |

### Zählung der Urteile je Art

Figuren (467 Animationen im Spiel, ohne die 41 Altfassungen):

| Art | Animationen | läuft rund | brauchbar | schwach | entfällt |
| --- | --- | --- | --- | --- | --- |
| Gang/Fortbewegung | 59 | 34 | 19 | 6 | 0 |
| Geste (einmalig) | 192 | 40 | 145 | 7 | 0 |
| Reden | 85 | 32 | 39 | 9 | 5 |
| Schleife (Ruhe, Arbeit) | 50 | 18 | 26 | 6 | 0 |
| Stehen | 81 | 54 | 22 | 0 | 5 |
| **Summe** | **467** | **178** | **251** | **28** | **10** |

Ambiente (93 genutzte Streifen):

| Art | Animationen | läuft rund | brauchbar | schwach | entfällt |
| --- | --- | --- | --- | --- | --- |
| Ambiente-Schleife | 68 | 56 | 11 | 1 | 0 |
| Ambiente/Effekt einmalig | 25 | 23 | 1 | 0 | 1 |
| **Summe** | **93** | **79** | **12** | **1** | **1** |

Von den 28 schwachen Figuren-Animationen werden 22 im Spiel gerufen; sechs sind ungenutzt (fünf Gänge aus Stand-Bildern, XXL-Ziege `kauen`). „Entfällt“: fünf Stimmen-Bögen ohne Bild (je Stand und Reden) und das Standbild Sofa-Traum.

Das Urteil kommt bei 411 Animationen aus der Regel (Messwerte, siehe B) und bei 97 aus der Sichtprüfung am Kontaktbogen, die die Regel überschreibt. „Brauchbar“ ist bei den Gesten die große Gruppe, weil 145 von 192 Gesten aus zwei bis vier Posenbildern bestehen (Stand, Zwischenpose, Pose): Das ist ein Posenwechsel mit Haltezeit, kein Ruckeln, aber auch keine flüssige Bewegung.

## B. Ablauf, gemessen an den Bögen

Skript `an-a_messen.py`, Ergebnis `messwerte.csv` (je Animation), `messwerte_bilder.csv` (je Bild), `reden.csv`, `gaenge.csv`, `dubletten.csv`. Gemessen je Animation: leere Bilder, Randberührung, Magenta, halbdurchsichtige Pixel; Schritt zwischen aufeinanderfolgenden Bildern der Abspielfolge (mittlere Farbabweichung auf der gemeinsamen Fläche), **Ruck** (größter durch mittleren Schritt), **Schleifennaht** (letztes → erstes Bild gegen den mittleren Schritt), längste Haltezeit; Fußlinie und Höhe je Bild und gegen den Stand; Einstieg und Ausstieg (Abstand des ersten und letzten Bilds zum Stand); Farbabstand zum Stand (ΔRGB), neue Farben; Spiegel-Verdacht.

**Schwellen, ab denen etwas sichtbar wird** (für die Regel in `an-a_urteil.py`): Fußlinie ab 2 px Versatz zum Stand (Hüpfer beim Wechsel); Größe ab 5 % (Projektregel), sicher sichtbar ab 10 %; Farbe ab ΔRGB 15 (Tonwechsel der ganzen Figur); Schleifennaht ab dem 2-Fachen des mittleren Schritts; Ruck ab dem 2,5-Fachen bei mindestens fünf Bildern; Reden gilt als „Mund am Stand“, wenn sich unter 30 % der Fläche ändern und das erste Redebild dem Stand gleicht.

### Vollständigkeit und Sauberkeit

- Leere Bilder: keine, außer den fünf Stimmen-Bögen (Pastillenautomat, Portalgerät, Radio, Sphinx, Tür; je ein leeres Bild für `idle` und `talk`, gewollt).
- Halbdurchsichtige Pixel: keine. Magenta-Reste: keine. Rosa Randpixel nur bei Minka `walk` (22–91 je Bild, `R5-AN-07`).
- Randberührung (Figur stößt an die Zelle, Verdacht auf Beschnitt) in 2 bis 4 Bildern: Mutti `idle` (4, Kabel nach oben, gewollt), Opa `panik` (4), je 2 bei Archimedes `zirkel` und `heureka_posen`, Beamter 2 `stempeln`, Frau mit Regenschirm `schimpfen`, Goblin 2 `gaehnen`, Hofkater `weggehen`, Leonidas `losrennen`, Pixel `vom_schrank_fallen`, Schildkröte `rennen`, Schmied `blasebalg`, Sobek `idle`, Steinmetz `meisseln`, Straßenmusiker `talk`, Waldemar `fussbad` und `talk`, Weinender Mann `weinen`, Zauberbesen `max_wegfegen`. Am Kontaktbogen ist nirgends ein abgeschnittenes Glied zu sehen; die Zellen sind eng.

### Schleifennaht

Über dem 2-Fachen des mittleren Schritts: Max `gehen_hinten` 4,28 (alt A-05: 3,6), Max als Pilz `gehen_hinten` 2,68, Minka `putzen` 2,61, Hofkater `schwanz_zucken` 2,58, Pixel `gehen_hinten` 2,30, Philosoph `talk` 2,24, Smaugi `kram_hergeben` 2,15, Pixel `talk` 2,02. Alle anderen Schleifen liegen darunter. Max `idle` und Opa `idle` laufen jetzt als Hin-und-zurück-Folge (Naht 0); der alte Fund A-05 ist für diese beiden behoben.

### Fußlinie und Größe

- Fußlinie gegen den Stand: Der 2-px-Versatz der Welt-3-Figuren (alt W3-16, 62 Bewegungen) ist weg. Übrig: Max `katapult` −6 (laut Regie gewollt), XXL-Ziege `kauen` −6 (ungenutzt), je −2 bei Alwin `talk` und `ruehren`, Goblin 1 `pickel` und `talk`, Humbert `talk`, Toadi `keuchen`, Pixel `aufwachen` und `gehen_hinten`.
- Fußlinie innerhalb der Folge: Leonidas `losrennen` 14 px, Hermes `joggen` 8, Toadi `walk` 6, Schildkröte `rennen` 4 (alles Läufe mit Flugphase, plausibel); Schmied `schweiss_abwischen` 4, Mutti `talk` 4, Bernd `idle` 2 (schwebt).
- Höhe springt innerhalb der Folge, ohne dass die Pose es verlangt: Pixel `aufstehen` 42,6 %, `hinlegen` 41,0 %, `schnuppern` 26,2 %, `putzen` 24,2 %; Fächerwedler `faecheln` 27,8 %; Kalle `kabel` 24,5 % (Hocke, plausibel); Gollo `ringschachtel` 23,4 % (Hocke).

### Farbe gegen den Stand

ΔRGB über 15: Zauberbesen `max_wegfegen` 76,7 und Max `melken` 26,3 (Max bzw. Ziege mitgemalt), Max `kapsel_aufstehen` / `kapsel_hinlegen` 65 / 62 (alte Kapsel mitgemalt, ungenutzt), Piepsi `hochfahren` 44 (Rost → Weiß, gewollt), Alwin `ruehren` 37,9 (Kessel mitgemalt), Pixel `haare` 24,1, Schildkröte `laufen` 23, **Philosoph `talk` 22,7**, Schmiede-Ziege `gehen` 21, Pixel `minka_umgarnen` 19,1, Max `gehen_hinten` / `gehen_vorn` 18 / 16 (andere Ansicht), Kalle `entsetzt`, `jubel`, `tabelle`, `kabel` 17–18 (hellere Weste, alt W3-15), **Tiro `talk` 17,0**, Pixel `walk` 16,0.

### Reden (`reden.csv`)

- **Mund am Stand** (unter 30 % der Fläche, Einstieg gleich Stand): Max 4,5 %, alle Menschen der Welt 3 (3–14 %), Gollo 7,8 %, Grimmzahn 11,2 %, Toadi 7,3 %, Minka, Huhn, Schwan, Ziegen, Besen, Sobek an Land, Archimedes im Handtuch, gelber Fächerwedler. Bernd (Würfel) und M.U.T.T.I. bewegen sich beim Reden als Ganzes (53–55 %, aus dem Stand).
- **Posen-Reden** (ganze Figur wechselt, erstes Redebild ist nicht der Stand): 13 Figuren in Welt 1, die 21 Menschen in Welt 2, dazu Opa (9 Bilder, 19,7 % im Rumpf, läuft rund) und Pixel (91,6 %, `R5-AN-01`). Einzelheiten unter „ohne Mund“.
- Mundbewegung als solche (liest sich das als Mund?) ist an den Bögen nicht zu entscheiden; gemessen ist nur, wo und wie viel sich ändert.

### Gänge (`gaenge.csv`)

59 Folgen der Art Gang. 34 laufen rund: mindestens acht Bilder, Ruck unter 2, Naht unter 2,2. Alle 47 Gänge mit acht oder mehr Bildern sind gleichmäßig (Ruck 1,04 bis 1,66). Schwach sind Minka `walk` und die fünf Gänge, die aus den vier Stand-Bildern bestehen (Huhn, Schwan, Smaugi, Zauberbesen, Übungsbesen; alt A-06). Die Schätzung „Tempo ohne Rutschen“ ist grob: Das Verfolgen des Standfußes liefert je nach Verfahren stark verschiedene Werte, bei Vierbeinern und Läufen mit Flugphase (Leonidas, Schildkröte `rennen`) ist sie nicht brauchbar. Deshalb steht sie als Spanne in der Liste für `an-b` und nicht als Messwert im Fund.

## C. Sichtprüfung

- **Kontaktbögen je Figur** (`belege/an-a/boegen/<figur>.png`, 88 Bögen): jede Animation eine Zeile in Bogen-Reihenfolge, rote Linie = Fußlinie des Stands, Beschriftung mit Bildzahl, Schritten, ms, Dauer, Schleife. **Angesehen: 79 Bögen mit 491 Animationen.** Nicht angesehen: siehe „Nicht geprüft“.
- **Ambiente-Bögen** (`boegen/ambiente_01.png` bis `_09.png`): alle 125 Streifen, alle neun Bögen angesehen.
- **Vergrößerte Abspielfolgen** (`belege/an-a/folgen/`, 2- bis 3-fach, mit Stand daneben): 25 Folgen gebaut, davon 11 angesehen (Minka `walk`, `putzen`; Goblin 1 `pickel`; Philosoph `talk`; Pixel `aufstehen`, `putzen`, `schnuppern`, `talk`; Fährmann `gaehnen_stab`; Max `hinsetzen`; Sobek an Land `hut_zurechtruecken`). Die übrigen 14 sind Belege zu Funden, deren Bild ich am Kontaktbogen gesehen habe.
- **GIFs in Spieltempo** (`belege/an-a/gif/`, 142 Stück, zusammen 2,2 MB, größtes 65 KB): alle Animationen von Max, Pixel und Opa, alle Gänge, jede „schwache“ Animation, die Ratte. Als Beleg für Menschen gebaut; von mir nicht als Bewegung beurteilbar.
- **Gang auf laufendem Bodenraster** (`belege/an-a/gang/`, 15 GIFs): der Gang mit dem Tempo aus dem Code über einem 20-px-Raster. Bleibt der Standfuß am Rasterstrich, passt das Tempo.

Was die Sichtprüfung über die Messung hinaus gezeigt hat: Pixels zwei Zeichenstile, Minkas Blickrichtung und Randpixel, Goblin 1 ohne Jacke in `pickel`, das wechselnde Fass des Philosophen, die mitgemalte Kiste in Max `hinsetzen`, Tiros Ansichtswechsel, die Posenfolge der Ratte. Drei Verdachte vom Kontaktbogen sind entkräftet: Toadis Hut beim Reden (Messung: Schritt nur 3,2, kein Musterwechsel), Orakel-Oma `kehren` (Messung: Höhe nur 2,6 % anders) und Fährmann `gaehnen_stab` (Vergrößerung: Gewand gleich, der Blauton kam von der Farbreduktion des Bogens).

## D. Ergebnis je Abschnitt

Spalten: ID, Figur/Objekt, Animation, Priorität, Kategorie, Beschreibung mit Messwert, Beleg, Vorschlag.

### Übergreifend: Max, Pixel, Opa (gilt für Prolog, alle Welten, Zwischenspiele)

| ID | Figur/Objekt | Animation | Priorität | Kategorie | Beschreibung mit Messwert | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R5-AN-01 | Pixel | `talk` gegen `idle` | wichtig | Übergang, Zeichnung | **Pixel ist beim Reden ein anderer Kater als im Sitzen.** Der Stand zeigt ihn schräg von hinten mit kleinem Kopf, ohne sichtbaren Schweif und ohne Marke; `talk` zeigt ihn von der Seite mit großem Kopf, buschigem Schweif und türkiser Marke. 91,6 % der Fläche ändern sich (Max: 4,5 %), der Einstieg (Stand → erstes Redebild) misst 66,7 (bei Reden aus dem Stand 0), die Schleifennaht liegt beim 2,0-Fachen. Dasselbe gilt für alle Gesten im neuen Stil (`putzen` 23 % höher als der Stand, `schwanz_zucken`, `fauchen`, `kabel`, `morse`, `tasse`). Pixel spricht in jedem Abschnitt. Gleiches Muster wie früher Gollo (W1-05) und Grimmzahn (W1-16), dort behoben. | `folgen/pixel_talk.png`, `folgen/pixel_putzen.png`, `gif/pixel_talk.gif`, `boegen/pixel_1.png` | Eine der beiden Zeichnungen aufgeben. Billiger Weg: `idle` durch das Sitzbild des neuen Stils ersetzen (Bild 0 von `talk`) und daraus Stand, Mund und Schweif bauen; dann passen alle Gesten. |
| R5-AN-02 | Pixel | `aufstehen`, `hinlegen`, `schnuppern` | wichtig | Größe, Ablauf | **Der Kater wechselt in diesen Folgen von Bild zu Bild Größe und Zeichnung.** `aufstehen`: sieben Bilder, sieben Zeichnungen (sitzend groß, stehend klein, gehend dick, gestreckt, gähnend, geduckt, stehend), Höhe schwankt 42,6 %. `hinlegen`: 41,0 %. `schnuppern`: sitzt, steht (zwei Bilder), sitzt, ohne Zwischenpose; die Höhe springt in einem Schritt um 26,2 %. `aufwachen` und `springen` stehen schon bei `pr-p` (Kandidaten) und in `ext` B10. | `folgen/pixel_aufstehen.png`, `folgen/pixel_schnuppern.png`, `folgen/pixel_hinlegen.png`, `gif/pixel_aufstehen.gif`, `gif/pixel_hinlegen.gif`, `gif/pixel_schnuppern.gif` | Sitzen ↔ Stehen einmal sauber bauen (5 bis 6 Bilder, ein Maßstab, Hinterteil bleibt am Ort) und in `aufstehen`, `hinlegen`, `schnuppern`, `aufwachen` wiederverwenden. |
| R5-AN-03 | Pixel | `idle` | kosmetisch | Ablauf | Der Stand ist ein Standbild: fünf der sechs Bilder sind pixelgleich, das sechste weicht in 2 Pixeln ab (6 × 450 ms). Leben kommt nur über die Warte-Gesten. | `boegen/pixel_1.png`, `gif/pixel_idle.gif` | Atmen und Ohrzucken per Code aus dem Sitzbild (4 bis 6 Bilder), zusammen mit `R5-AN-01`. |
| R5-AN-04 | Max | `hinsetzen` | wichtig | Übergang, Sinn | **Beim Hinsetzen wechselt Max die Zeichnung, und eine Kiste taucht auf.** Bild 0 ist der Stand (Seitenansicht), ab Bild 1 steht eine größere Dreiviertel-Figur vor einer mitgemalten Kiste; der Schritt 0 → 1 ist 3,2-mal so groß wie der mittlere. Gerufen wird die Folge im Training (`W2_TRAI_MAX_0040`, `0130`, „setzt sich auf den Hebel“): Das Bild zeigt eine Kiste, das Skript einen Hebel. | `folgen/max_hinsetzen.png`, `gif/max_hinsetzen.gif` | Kiste aus dem Streifen nehmen und als Prop in den Raum stellen (oder den Hebel malen); zwei Zwischenbilder vom Stand in die Dreiviertel-Ansicht. Im Spiel prüfen (`an-b`), siehe auch `R5-W2-22`. |
| R5-AN-05 | Max | `diskus` | kosmetisch | Ablauf | Vom Stand in die Hocke ohne Zwischenbild: Der Schritt Bild 1 → 2 ist 5,9-mal so groß wie der mittlere (11 Bilder, 20 Schritte × 100 ms). Am Bogen ein zweiter, kleinerer Sprung von der Hocke (Bild 2–4) in den Ausfallschritt (ab Bild 5). | `folgen/max_diskus.png`, `gif/max_diskus.gif` | Je ein Zwischenbild beim Absenken und beim Aufrichten. |
| R5-AN-06 | Max | `bohne`, `fallen`, `melken`, `katapult`, `kochloeffel` | kosmetisch | Übergang | Fünf Folgen beginnen nicht mit dem Stand, sondern mit einer eigenen Zeichnung (Dreiviertel-Ansicht, größerer Kopf): Einstieg 69 bis 172 (Gesten aus dem Stand: 0). `melken` ist 26,5 % kleiner als der Stand und enthält die Ziege, `katapult` zeigt zehn fast gleiche Flugbilder. Ob der Wechsel auffällt, hängt von der Szene ab. | `boegen/max_2.png`, `boegen/max_3.png`, `gif/max_bohne.gif`, `gif/max_melken.gif`, `gif/max_katapult.gif` | Im Spiel ansehen (`an-b`). Bei neuen Gesten das erste und letzte Bild aus dem Stand nehmen. |

- **fehlt:** nichts, was der Code ruft. Laut Regie fehlende Bewegungen (Hinknien, Laute spielen, Fressen, Einsaugen) stehen bei `pr-p` und `pr-w1`.
- **ungenutzt:** Max `kapsel_aufstehen`, `kapsel_hinlegen` (durch den Kapsel-Streifen `w3_kapsel_max_v02` ersetzt; alt W3-10 laut `pr-w3` behoben); Pixel `tragen`, `vom_schrank_fallen`, `kriechen` (Status W3-B03), `schieben`, `hebel` (beide ohne Vorgabe).
- **doppelt:** Max `hexenschuss` und `ruecken_halten` sind dieselben drei Bilder unter zwei Namen (120 und 130 ms). Altfassungen: Max `walk_alt`, Opa `walk_alt`, `talk_alt`, Pixel `talk_alt`.
- **ohne Mund:** Pixel (siehe `R5-AN-01`: Mund vorhanden, aber andere Zeichnung). Max und Opa in Ordnung.
- **Gang passt nicht zum Tempo:** Pixel und Opa als Verdacht in der Liste für `an-b`; Max `walk` 150 px/s liegt in der geschätzten Spanne 106–181.

### Prolog

Keine eigenen Figuren, keine eigenen Streifen. Die Animationen von Max, Pixel und Opa stehen oben; im Prolog treffen `R5-AN-01`, `R5-AN-02` (Pixel `aufwachen`, `hinlegen` am Dachboden) und `R5-AN-03` zu. Opas sieben Animationen im Spiel laufen rund (`erklaeren`, `panik`, `kopf_kratzen`, `werkbank`, `walk` mit 12 Bildern, `talk` mit 9). Max' Prolog-Folgen (`vom_sofa_aufstehen` 9 Bilder, `treppe_walk` 17, `aufheben`, `benutzen`, `kopf_kratzen`, `zeigen`, `talk`, `talk_hand`) laufen rund oder sind brauchbar (`benutzen`: ein Schritt 2,7-fach).

- **fehlt / ungenutzt / doppelt / ohne Mund / Gang:** nichts über das Übergreifende hinaus.

### Welt 1

| ID | Figur/Objekt | Animation | Priorität | Kategorie | Beschreibung mit Messwert | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R5-AN-07 | Minka | `walk`, `putzen`, `idle`, `talk` | wichtig | Sauberkeit, Blickrichtung | **Minkas Gang hat Reste, und sie blickt in zwei Richtungen.** `walk` (16 Bilder × 66 ms): je Bild 22 bis 91 rosa Randpixel (Farbe der Schleife, 246/117/122) an Pfoten, Schweif und Kopf, die Zahl springt von Bild zu Bild; die hinteren Beine wechseln je Bild zwischen drei Grautönen; die Schleife am Hals ist dunkel statt rosa. Stand und `talk` sind nach links gezeichnet, `walk` und Bild 1–2 von `putzen` nach rechts (alle anderen Bögen blicken nach rechts). `putzen` hat drei Bilder, die Ansicht kippt zwischen Bild 0 und 1, die Schleifennaht liegt beim 2,6-Fachen. | `folgen/minka_walk.png`, `folgen/minka_putzen.png`, `folgen/minka_idle.png`, `gif/minka_walk.gif`, `gif/minka_putzen.gif` | Stand und Reden spiegeln; Gang neu ausschneiden (Randpixel, Schleife rosa, Beine in zwei festen Tönen) auf 8 Bilder; `putzen` aus dem gespiegelten Stand mit 5 bis 6 Bildern. Passt zu `ext` B1 (Katzen-Gang). |
| R5-AN-08 | Goblin 1 | `pickel` (Ruhe-Schleife), `talk` | wichtig | Zeichnung, Ablauf | **Die Ruhe-Schleife wechselt zwischen zwei Zeichnungen, die beide nicht der Stand sind.** Stand: grüne Jacke, Hacke geschultert. `pickel` Bild 0: ohne Jacke, ganz in Blau; Bild 1: gebückt, 11,5 % kleiner, Fußlinie −2 px. Zwei Bilder in sechs Schritten × 140 ms. `talk` ist ein Wechsel zwischen zwei Ganzkörper-Posen (43 % der Fläche, Fußlinie −2 px). | `folgen/goblin_1_pickel.png`, `gif/goblin_1_pickel.gif`, `gif/goblin_1_talk.gif` | Hack-Schleife mit 4 bis 6 Bildern aus der Stand-Zeichnung (mit Jacke): Ausholen, Schlag, Abprall, zurück. `talk` siehe `R5-AN-11`. |
| R5-AN-09 | Humbert, Waldemar, Rotkäppchen, XXL-Ziege, Minka (Welt 2: Fährmann) | `walk`, `gehen` | wichtig (Verdacht) | Gang gegen Tempo | **Die Schrittfolge passt rechnerisch nicht zum Lauftempo im Code.** Schätzung aus der Schrittweite am Bogen gegen `laufen_zu`: Humbert 102–217 gegen 60 px/s, Waldemar 100–319 gegen 90 (Folge 0,54 s), Rotkäppchen 146–221 gegen 90/110, XXL-Ziege 148–220 gegen 90, Fährmann 64–137 gegen 45: Die Beine laufen dem Weg davon. Minka 35–43 gegen 80/110: Sie gleitet. Die Schätzung ist grob (zwei Verfahren, Spanne angegeben); der Befund gilt erst, wenn `an-b` ihn im Spiel sieht. | `gaenge.csv`, `gang/humbert_walk_tempo60.gif`, `gang/waldemar_walk_tempo90.gif`, `gang/rotkaeppchen_walk_tempo100.gif`, `gang/xxl_ziege_gehen_tempo90.gif`, `gang/faehrmann_walk_tempo45.gif`, `gang/minka_walk_tempo95.gif` | Je Gang die Strecke je Folge im JSON festhalten und daraus das Tempo oder die Bilddauer ableiten (für langsame Gänge `ms` anheben statt die Figur schneller zu schicken). Kein neues Bild nötig. |
| R5-AN-10 | 15 Figuren Welt 1, 2 Figuren Welt 3 | `walk` | kosmetisch | Workflow | 17 Gänge sind gebaut, aber die Figur läuft im Code nie: Alwin, Goblin 1, Goblin 2, Gollo, Grimmzahn, Maklerin, Moderwort, Schmied, Stabmacher, Zeldina (je 8 Bilder, rund oder brauchbar), Huhn, Schwan, Smaugi, Zauberbesen, Übungsbesen (Stand-Bilder), dazu Deckert und Schmidt (alt W3-17). | `bestand.csv` (Status „ungenutzt (Figur läuft im Code nie)“) | Kein Handlungsbedarf, solange niemand läuft. Für Auftritte und Abgänge liegen zehn fertige Gänge bereit (Kandidaten der Welt-Prüfer). |

- **fehlt:** nichts, was der Code ruft. Regie-Hinweise: 53 Zeilen (`regie_ohne_geste.csv`), Kandidaten bei `pr-w1`.
- **ungenutzt (22):** die 15 Gänge aus `R5-AN-10`; Schmied `abschrecken`, `blasebalg`, `ins_feuer`, `zum_amboss` (laut Regie bewusst); Gollo `talk_geste`, Grimmzahn `talk_geste` (die alten Rede-Posen, seit W1-05/W1-16 ohne Aufruf); XXL-Ziege `kauen` (alt A-01, jetzt ohne Aufruf).
- **doppelt:** Huhn, Schwan, Smaugi, Zauberbesen, Übungsbesen und Pixel im Ziegenfell: `walk` ist pixelgleich mit `idle` (alt A-06). 13 Altfassungen (`talk_alt`).
- **ohne Mund (Mund nur in Posen):** Posen-Reden bei Alwin (8 Bilder), Goblin 1 (2), Goblin 2 (4), Humbert (6), Maklerin (4), Max als Pilz (6), Moderwort (6), Rotkäppchen (6), Schmied (8), Smaugi (4), Stabmacher (9), Waldemar (6), Zeldina (6). Mit vier und mehr Bildern lesen sie sich am Bogen als Gesten-Schleife und sind brauchbar; Goblin 1 ist schwach. Siehe `R5-AN-11`.
- **Gang passt nicht zum Tempo:** `R5-AN-09`.
- **schwach, schon bekannt:** Waldemar `musical` (3 Bilder) und `fussbad` (2 Bilder): `pr-w1` Kandidaten, `ext` B12.

### Welt 2

| ID | Figur/Objekt | Animation | Priorität | Kategorie | Beschreibung mit Messwert | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R5-AN-11 | alle 21 Menschen der Welt 2 (und 12 Figuren in Welt 1) | `talk` | wichtig | Reden, Mund | **In Welt 2 redet kein Mensch mit Mund am Stand.** `talk` ist bei allen 21 ein Wechsel ganzer Posen in der Folge Stand – Zwischenpose – Pose – Zwischenpose, je Schritt 0,15 s, Posen 0,45 bis 0,75 s gehalten; 24 bis 107 % der Fläche ändern sich, und schon das erste Redebild ist nicht der Stand (Einstieg 16 bis 76; Mund am Stand: 0). Bei fünf Figuren sind es nur zwei Bilder im 0,75-s-Wechsel: Archimedes, Beamter 2, Cicero, Leonidas, Ramses (dazu Goblin 1 in Welt 1). Ausnahme ist nur Archimedes im Handtuch (Mund am Stand). Die Regel aus den Lessons Learned („Mund-Schleife behalten, Armgeste als `rede_geste`“, nach W3-09) ist nur in Welt 3 und bei Gollo und Grimmzahn umgesetzt. Die alte Mund-Schleife liegt bei allen 21 noch als `talk_alt` im Bogen (4 Bilder; bei 20 ändert sich nur der Kopfbereich, 6 bis 29 % der Fläche; beim Philosophen 46 %). | `reden.csv`, `folgen/archimedes_talk.png`, `gif/archimedes_talk.gif`, `gif/cicero_talk.gif`, `gif/ramses_talk.gif`, `gif/leonidas_talk.gif`, `gif/beamter_2_talk.gif`, `boegen/<figur>.png` | `talk_alt` wieder als `talk` einsetzen und die Posen als `rede_geste` für ausgewählte Zeilen führen (wie in Welt 3). Kein neues Bild nötig, nur `figuren_einbau` und die Tabelle `gesten_welt_2.gd`. Vorher im Spiel ansehen (`an-b`). |
| R5-AN-12 | Philosoph | `talk` | wichtig | Farbe, Zeichnung | **Beim Reden wechselt das Fass.** Die drei Redebilder sind drei eigene Zeichnungen samt Fass: heller, andere Dauben, andere Form (ΔRGB 22,7 zum Stand; Höhe gleich). Im Stand steht eine Öllampe am Boden, in Bild 0 hält er eine Laterne, in Bild 1 fehlt beides. Schleifennaht 2,2-fach. Das Fass ist die größte Fläche der Figur. | `folgen/philosoph_talk.png`, `gif/philosoph_talk.gif` | Fass aus dem Stand übernehmen und nur den Ausschnitt mit der Figur wechseln (`stelle_uebertragen.py` umgekehrt), oder Mund-Schleife wie `R5-AN-11`. |
| R5-AN-13 | Tiro, Zeremonienmeister | `talk` | kosmetisch | Zeichnung | Tiro: Die Redebilder zeigen ihn von vorn mit Tafel vor der Brust, der Stand von der Seite (ΔRGB 17,0; 107 % der Fläche ändern sich). Zeremonienmeister: beim Reden erscheint ein Papyrus in der Hand, den der Stand nicht hat. | `folgen/tiro_talk.png`, `gif/tiro_talk.gif`, `boegen/zeremonienmeister.png` | Mit `R5-AN-11` erledigt, wenn die Posen nur noch gezielt spielen. |
| R5-AN-14 | Schreiber, Hermes, gelber Fächerwedler | `einnicken`, `stift_kauen`, `strecken_gaehnen`; `joggen_posen`; Variante `faecherwedler_gelb` | kosmetisch | ungenutzt | Drei Warte-Gesten des Schreibers sind gebaut (Status W2-P31, W2-P16) und nicht gerufen. `joggen_posen` ist inhaltlich doppelt zu `joggen`. Die Variante `faecherwedler_gelb` (Stand, Reden) lädt kein Skript. Sobek `faehre_ziehen` und Sobek an Land `verbeugen`: weiterhin offen (alt AN-17). | `bestand.csv` | Schreiber-Gesten in `WARTEN` eintragen (eine Zeile); Rest entscheiden oder entfernen. |

- **fehlt:** nichts, was der Code ruft. Regie-Hinweise: 36 Zeilen; Kandidaten bei `pr-w2` (Stadionlauf, Klettern, Rückkehr von Archimedes und Leonidas).
- **ungenutzt (8):** siehe `R5-AN-14`.
- **doppelt:** 24 Altfassungen (`talk_alt`, bei Sobek auch `idle_alt`); `joggen_posen`.
- **ohne Mund:** die 21 Menschen (`R5-AN-11`). Bei den Tieren ist der Wechsel Teil der Figur: Sobek klappt das Maul (55 % der Fläche, aus dem Stand), die Schildkröte bewegt Kopf und Hals (39 %, aus dem Stand), der Hofkater wechselt die Pose (alt A-04). Stimmen-Bogen Sphinx ohne Bild (gewollt); Sprecher ohne Bogen: Grieche (10 Zeilen, steht in der Menge), Brunnen (7), Geheimtür (5), Grammophon (1), Spiegel (2) über alle Welten.
- **Gang passt nicht zum Tempo:** Fährmann (`R5-AN-09`). Hermes `joggen` 115–145 gegen 125, Hofkater `weggehen` 54–58 gegen 55 und Archimedes `heureka` 100–186 gegen 170 passen. Leonidas `losrennen` (260 px/s) und Schildkröte `rennen` (70) sind am Bogen nicht messbar.
- **schwach, schon bekannt:** Fächerwedler `faecheln`: drei Bilder für den ganzen Wedelbogen, Höhe schwankt 27,8 %, 21,7 % größer als der Stand: weiterhin offen (alt A-03/A-04). Steinmetz `meisseln` (2 Bilder): `R5-W2-03`.

### Welt 3

| ID | Figur/Objekt | Animation | Priorität | Kategorie | Beschreibung mit Messwert | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R5-AN-15 | Ratte (Apothekengasse) | `w3_ratte` | kosmetisch | Ambiente, Ablauf | Der Streifen ist eine kleine Szene (rennt, sitzt, rennt, macht Männchen, sitzt, leeres Bild), wird aber als Schleife mit 11 Bildern/s über einen Weg von 143 px bei 60 px/s gespielt: In 2,4 s läuft die Folge gut viermal durch; die Ratte wechselt im Lauf die Pose und ist je Durchgang ein Bild lang (0,09 s) weg. | `boegen/ambiente_08.png`, `gif/ambiente_w3_ratte.gif`, `tools/layout/welt-3.yaml:88` | Für den Weg nur die zwei Renn-Bilder als Schleife (`bilder: 2` aus einem eigenen Streifen), Männchen als einmaliges Bild am Ziel. |
| R5-AN-16 | Ambiente, Varianten | 26 abgelöste und 5 ungenutzte Streifen; `kalle_ohne_laptop`, `faecherwedler_gelb` | kosmetisch | Workflow | Im Spielordner liegen 26 Streifen, die durch `_v02` ersetzt sind, und 5 ohne Aufruf (`effekt_maschine`, `effekt_teig`, `kerze`, `w3_neonschild`, `w3_schwarze_katze_gehen`; die ersten drei warten laut Statusliste auf das Finale, die letzten zwei sind in `grafik_fundstellen.py` als ersetzt geführt). Zwei Figuren-Varianten lädt kein Skript. | `ambiente.csv` (Spalte `status`) | Abgelöste Fassungen aus `game/grafik/ambiente/` ins Archiv verschieben; eine Prüfung „Streifen ohne Fundstelle“ für alle Welten, nicht nur Welt 3. |
| R5-AN-17 | Schwarze Katze, Piepsi | `idle`, `walk`; kein `talk` | kosmetisch | Zeichnung, Mund | Schwarze Katze: Der Stand ist ein einzelnes Bild in Schrittpose, der Gang ist grauer als der Stand (56 % der Farben kommen im Stand nicht vor). Sie ist nur im Lauf zu sehen, deshalb wenig sichtbar. Piepsi hat vier Textzeilen und keine Rede-Folge; zwei Zeilen tragen `piepen` und `drucken`, bei den anderen beiden bleibt er starr. | `boegen/schwarze_katze.png`, `boegen/piepsi.png` | Katze: Gang-Farben an den Stand angleichen. Piepsi: `piepen` als `talk` eintragen. |

- **fehlt:** nichts, was der Code ruft. Nicht im Spiel laut Statusliste: W3-F21, W3-P30, W3-B36, W3-G06.
- **ungenutzt (7):** Deckert `walk`, Schmidt `walk` (alt W3-17), `kalle_ohne_laptop` (Stand, Reden), `max_ente` (Stand, Reden; die Variante dient nur als Bildquelle für `watscheln`), Morphäus `kater_halten` (W3-P30, zurückgestellt).
- **doppelt:** `w3_schwarze_katze_gehen` (Streifen) zur Figur `schwarze_katze`.
- **ohne Mund:** niemand; alle Welt-3-Figuren reden mit Mund am Stand (3 bis 14 % der Fläche, alt W3-09 behoben). Vier Stimmen-Bögen ohne Bild (gewollt), Piepsi siehe oben.
- **Gang passt nicht zum Tempo:** Klon 68–108 gegen 72 und Morphäus 91–95 gegen 80 passen; Schwarze Katze als Verdacht bei `an-b`.
- **Allgemein:** 17 Bögen haben einen Stand aus zwei Bildern (Folge 0-1-1-0 × 320 ms) und Gesten aus drei Bildern (Stand, Zwischenpose, Pose). Das ist einheitlich und sauber auf einer Fußlinie, aber durchweg „brauchbar“, nicht „rund“: 84 von 125 Animationen. Die hellere Weste in Kalles Gesten (ΔRGB 17–18) ist weiterhin offen (alt W3-15).

### Zwischenspiele

Keine eigenen Figuren. Zwei Effekte gehören hierher: `effekt_verwandlung` (3 Bilder, 5 Bilder/s) und `effekt_staubwolke` (5 Bilder, davon 2 leer am Ende, 6 Bilder/s), beide brauchbar bzw. rund und im Code gerufen (`room_dachboden.gd:601`, `605`). `pr-w2` hat im Zwischenspiel 2 keine Bewegung gesehen; ob sie spielen, steht in der Liste für `an-b`. Für Max, Pixel, Opa gilt das Übergreifende; die Tabellen tragen hier nur 10 Gesten (Max `talk_hand` 9, Opa `erklaeren` 1).

- **fehlt:** laut Regie 13 Zeilen mit Bewegungswort ohne Geste (`regie_ohne_geste.csv`); die Szenen stehen bei `pr-w1`, `pr-w2`, `pr-w3` als Standbilder.
- **ungenutzt / doppelt / ohne Mund / Gang:** nichts Eigenes.

### Ambiente über alle Welten

125 Streifen, 93 genutzt (68 Schleifen, 25 einmalige Effekte). 79 laufen rund: gleichmäßige Schritte (Ruck unter 2), Naht unter 1,6, keine leeren Bilder in Schleifen. Brauchbar (12): Streifen mit zwei oder drei Bildern (Radiowecker 5:59, Effekt Verwandlung), Ruderboot (Naht 1,7), Zuschauer im Stadion (Naht 2,0 bei 4 Bildern/s), Menge auf der Agora (4 Bilder bei 2 Bildern/s), Feluke (Naht 1,6), Fliegendes Auto (Naht 1,7), Hologramm und Hausmeister-Rollen (zwei bis drei gleiche Nachbarbilder), Kartenleser und Automat (Blinken und Scan-Blitz, gewollt). Schwach: die Ratte (`R5-AN-15`). Der waagrechte Strich im Auto (alt W3-NS-01) ist weg: keine leere Zeile mehr in den vier Bildern.

## Rangliste: die zwanzig Animationen, deren Verbesserung am meisten bringt

Geordnet nach Sichtbarkeit (wie oft und wie groß im Bild) mal Schwere, mit dem, was genau gebraucht wird. Spalte „Quelle“: wo ein Vergleich mit externen Vorlagen lohnt (`ext`-Bedarfsnummer) oder wo nur Umbau nötig ist.

| Rang | Figur, Animation | Heute | Gebraucht | Quelle / Aufwand |
| --- | --- | --- | --- | --- |
| 1 | Pixel `talk` und `idle` (`R5-AN-01`, `R5-AN-03`) | zwei Zeichenstile, Stand ist Standbild | ein Sitzbild im Stil der Gesten; daraus Stand (Atmen, Ohr, 4–6 Bilder) und Mund (4 Bilder, nur Kopf) | Umbau per Code aus vorhandenem Bild; klein |
| 2 | Reden in Welt 2, 24 Figuren (`R5-AN-11`) | Posenwechsel statt Mund | `talk_alt` als `talk`, Posen als `rede_geste` für ausgewählte Zeilen | nur Daten und Tabelle; klein bis mittel |
| 3 | Pixel Sitzen ↔ Stehen (`aufstehen`, `hinlegen`, `schnuppern`, `aufwachen`; `R5-AN-02`) | bis 43 % Größensprung, keine Zwischenposen | 5–6 Bilder in einem Maßstab, wiederverwendbar | `ext` B10 (Katzen-Vorlagen), Malen; mittel |
| 4 | Minka Gang, Stand, Putzen (`R5-AN-07`) | Randpixel, zwei Blickrichtungen | Stand spiegeln, Gang säubern (8 Bilder), Putzen 5–6 Bilder | `ext` B1; mittel |
| 5 | Philosoph `talk` (`R5-AN-12`) | Fass wechselt | Fass fest, nur Figur wechselt | Umbau; klein |
| 6 | Gang-Tempo Humbert, Waldemar, Rotkäppchen, XXL-Ziege, Fährmann, Minka (`R5-AN-09`) | Schrittfolge passt nicht zum Weg | Tempo oder `ms` je Gang abstimmen | nur Zahlen, `ext` B3; klein |
| 7 | Pixel `walk` (alt W3-NS-02, `ext` B1) | 0,24 s je Folge, kurze Beine, gleitet | Katzen-Gang 8 Bilder mit lesbarem Schritt | `ext` B1; mittel |
| 8 | Goblin 1 `pickel` (`R5-AN-08`) | 2 Bilder, andere Zeichnung | Hack-Schleife 4–6 Bilder aus dem Stand | Meshy-Clip (Hacken) plus Teile-Rig; mittel |
| 9 | Max `hinsetzen` (`R5-AN-04`) | Zeichnungswechsel, Kiste gemalt | Prop getrennt, zwei Zwischenbilder | Meshy `Stand_to_Sit` (`ext` 1.1); klein bis mittel |
| 10 | Waldemar `musical` (pr-w1, `ext` B12) | 3 Bilder | Tanz- oder Gesangsschleife 8–12 Bilder | Meshy-Tanzclip; groß |
| 11 | Fächerwedler `faecheln` (alt A-03/A-04) | 3 Bilder, 27,8 % Höhenschwankung | Wedeln 6–8 Bilder aus dem Stand, Körper ruhig, nur Arme und Wedel | Teile-Rig; mittel |
| 12 | Max `gehen_vorn`, `gehen_hinten` (alt A-05) | Beine kaum bewegt, Naht 4,3-fach | Gang von vorn und hinten, 8 Bilder | Meshy-Clip von vorn/hinten; mittel |
| 13 | Pixel `springen` (pr-p, `ext` B10) | Flugbahn springt | Anlauf, Abdruck, Flug, Landung; Bahn im Code | Malen; mittel |
| 14 | Max `diskus` (`R5-AN-05`) | Sprung Hocke → Ausfallschritt | zwei Zwischenbilder | Teile-Rig; klein |
| 15 | Max, 13 Welt-3-Gesten mit 2–3 Bildern (`handy`, `pastille`, `tasche`, `hochhalten`, `nudeln`, `schlucken` …) | Posenwechsel | je ein bis zwei Zwischenbilder per Rig | Teile-Rig, kein Malen; mittel (viele kleine) |
| 16 | Waldemar `fussbad` (pr-w1, `ext` B12, B7) | 2 Bilder | Hinsetzen 4–6 Bilder, Planschen 4 Bilder, Spritzer als Effekt | Malen plus Effekt; mittel |
| 17 | Zauberbesen `fegen`, Übungsbesen `jagen`, Huhn (pr-w1, `ext` B11) | 3 und 5 Bilder; Gang = Stand | Fege-Lauf 6–8 Bilder, Flattern 4–6 | Malen; mittel |
| 18 | Tiro `talk`, Zeremonienmeister `talk` (`R5-AN-13`) | Ansicht springt, Papyrus erscheint | mit Rang 2 erledigt | – |
| 19 | Smaugi Stand und Reden (pr-w1, `ext` B6) | 4 Bilder bei 250 px Höhe | Atem 8 Bilder, Rauch als Effekt | Code plus Effekt; mittel |
| 20 | Ratte `w3_ratte` (`R5-AN-15`) | Posen-Szene als Schleife | Renn-Schleife 2 Bilder, Männchen einmalig | Umbau; klein |

Außer Konkurrenz, weil es keine Grafik braucht: die fertigen, nie gerufenen Bewegungen einsetzen (Schreiber-Gesten, Sobeks Verbeugung, zehn Gänge der Welt-1-Figuren, `kater_halten`).

## Frühere Funde, Stand heute

| Alte ID | Inhalt | Stand heute (aus den Dateien) |
| --- | --- | --- |
| W1-05 (17.11.) | Gollo redet in anderem Körper | **behoben**: `talk` aus dem Stand, 7,8 % der Fläche; alte Posen als `talk_geste` ungenutzt |
| W1-16 | Grimmzahn ebenso | **behoben**: 11,2 % |
| A-01 | XXL-Ziege `kauen` andere Zeichnung | **entschärft**: `kauen` wird nicht mehr gerufen; Bilder unverändert (−6 px) |
| W1-06 | Max melkt nicht | **behoben**: `melken` an `W1_SCHM_MAX_0440`; Fußlinie jetzt 0 |
| W1-09 | Max als Pilz gleitet | **behoben**: eigener Gang, 8 Bilder, Ruck 1,27 |
| W1-19 | Pixels Haare nicht gerufen | **behoben**: `haare` an `W1_TURM_PIX_0200`, `0210` |
| W2-38 | Rennen an Tag 1 steht | **im Code behoben** (`welt_2.gd:1252`, `1255`); Folgefehler siehe `R5-W2-24` |
| AN-17 / W2-04 | Sobek `verbeugen`, `faehre_ziehen` ungenutzt | **weiterhin offen** |
| P-04 | Mund am liegenden Max | laut `pr-p` und `an-b` behoben; aus den Bögen nicht prüfbar |
| A-03 | Bewegungen über der Fußlinie | **teils behoben**: `faecheln`, `regelbuch`, `melken` jetzt 0 px; Sobek `kriechen` 1 px; `kauen` −6 (ungenutzt), `katapult` −6 (gewollt) |
| A-04 | Größenabweichung über 5 % | **weiterhin offen**: `faecheln` 21,7 %, Zeldina `kiste_schwert` 21,9 %, Goblin 2 `gaehnen` 20,0 %, Schmied `haemmern` 12,9 %, Toadi `walk` 12,0 %, Hofkater `talk` 11,6 % |
| A-05 | Atem-Schleifen zucken am Ende | **behoben** für Max und Opa `idle` (Naht 0); **weiterhin offen** für Max `gehen_hinten` (4,28; damals 3,6) |
| A-06 | Gang aus Stand-Bildern | **weiterhin offen** (Huhn, Schwan, Smaugi, zwei Besen); keine der Figuren läuft im Code |
| A-07 | 44 Altfassungen, 327 gleiche Einzelbilder, Max-Bogen 16 240 px | **weiterhin offen**: 41 Altfassungen, 451 pixelgleiche Einzelbilder in 78 Bögen, Max-Bogen unverändert 16 240 × 1158 |
| A-08 | Doku hinkt hinterher | nicht neu geprüft; `status-alle-shots.md` enthält noch 110-mal „auf Zweig“ |
| AN-10 (17.11.) | Hermes `joggen` rutscht | Schätzung 115–145 gegen 125 px/s: passt rechnerisch |
| W3-07 (20.11.) | Bild-Pointen nicht geladen | **behoben**, soweit prüfbar: `opa_hologramm`, `w3_hologramm`, `ohrfeige`, Sofa-Traum gerufen; `kater_halten` weiter zurückgestellt |
| W3-08 | Lautsprecher, Radio, Tür reglos | **behoben**: Streifen in den Raumdaten |
| W3-09 | vier Figuren reden ohne Mund | **behoben**: Mund am Stand, Armgeste als `rede_geste` |
| W3-10 | Kapsel-Bewegungen laufen nie | **behoben** über `kapsel_aussteigen`, `kapsel_einsteigen` und den Streifen `w3_kapsel_max_v02`; `kapsel_aufstehen`, `kapsel_hinlegen` bleiben ungenutzt |
| W3-15 | Gegenstände und Ansicht springen | **teils offen**: Kalles Weste in vier Gesten heller (ΔRGB 17–18); Rest am Bogen unauffällig |
| W3-16 | 2 px unter der Fußlinie | **behoben**: keine Welt-3-Bewegung mit 2 px oder mehr |
| W3-17 | keine Nebenfigur geht | **teils behoben**: Klon und Morphäus laufen; Deckert und Schmidt nicht |
| W3-18 | 47 Gesten „vor“ | nicht neu gezählt (Timing, `an-b`) |
| W3-R08-04 | hinkender Max gleitet | Tempo jetzt 90, Folge 8 × 85 ms; am Bogen nicht sicher messbar → `an-b` |
| W3-R09-02 | Bernd „schwebt heran“ mit `davonschweben` | Folge unverändert (4 Bilder) → `an-b` |
| W3-R12-01 | M.U.T.T.I. geht nicht aus | Variante `mutti_aus` vorhanden und gerufen |
| W3-NS-01 | Strich im Auto | **behoben** |
| W3-NS-02 | Pixel gleitet | Folge jetzt 8 × 30 ms; Schätzung 92 gegen 110 px/s → `an-b` |
| W3-NS-04 | Frau mit Regenschirm, Mund offen | `talk` ändert jetzt 14 % der Fläche im Kopfbereich; am Bogen nicht weiter prüfbar |
| R5-W1-21, R5-W2-03, R5-W2-22, pr-p/pr-w1/pr-w2/pr-w3 Kandidaten, ext B1–B12 | | hier nur zitiert, nicht neu gemeldet |

## Gut gelöst

- **Die Daten stimmen:** 658 Zeilen-IDs, 83 Warte-Einträge und alle Läufer finden ihre Animation; alle 81 Bogenmaße passen zum JSON; kein leeres Bild, kein halbdurchsichtiges Pixel, kein Magenta.
- **Gänge:** Alle 47 Gänge mit acht oder mehr Bildern haben gleichmäßige Schritte (Ruck 1,04 bis 1,66); die Geh-Gänge der Menschen aus Meshy-Clip und Teile-Rig halten die Fußlinie auf 0 bis 1 px. Max `walk`, `barfuss`, `treppe_walk` (17 Bilder), `hexenschuss_gehen` laufen rund.
- **Welt 3 ist die sauberste Welt:** Mund am Stand, keine Fußlinien-Versätze, keine schwache Figuren-Animation, einheitlicher Aufbau der Gesten.
- **Opa:** alle sieben Animationen im Spiel aus einer Zeichnung, `walk` mit 12 Bildern, Stand als Hin-und-zurück-Folge ohne Naht.
- **Mehrbild-Gesten, die am Bogen flüssig sind:** Max `zeitlupe` (10 Bilder), `vom_sofa_aufstehen` (9), `kopf_kratzen`, `zeigen`, `aufheben`; Hofkater `putzen` (7), Schildkröte `kopf_einziehen` (7), Sobek an Land `hut_zurechtruecken` (7), Deckert `notieren` (7), Klon `werfen` (6), Zauberbesen `max_wegfegen` (8), Archimedes `heureka` (8).
- **Ambiente:** 79 von 93 genutzten Streifen rund; die Feuer (Kamin, Esse, Fackeln, Kessel) haben Nähte unter 1,2; die `_v02`-Streifen der Welt 3 sind durchweg sauber.
- **Maß bei Max' Gesten:** 19 bis 25 % seiner Zeilen tragen eine Geste (Regel „grob jede fünfte“), in den Zwischenspielen 3 bis 17 %.

## Nicht geprüft

- **Bewegung als Bewegung.** Kein GIF wurde von mir als Film gesehen (technisch nicht möglich). Ruckeln durch das Spieltempo, Fußrutschen, Wirkung der Haltezeiten: `an-b`.
- **Nur gemessen, nicht am Kontaktbogen angesehen (17 Animationen in 9 Bögen):** `faecherwedler_gelb` (2), `kalle_ohne_laptop` (2), `schmidt_ohne_brille` (2), `mutti_aus` (1), dazu die fünf Stimmen-Bögen `sphinx_figur`, `pastillenautomat`, `portalgeraet_stimme`, `radio`, `tuer` (je 2, leer).
- **Am Kontaktbogen angesehen, aber nicht vergrößert:** 480 der 491 angesehenen Animationen. Der Bogen zeigt die Figuren verkleinert (Zielhöhe 104 px, 96 Farben); Fehler von ein bis zwei Pixeln (Mund, Augen, einzelne Randpixel) sind dort nicht zu sehen. Vergrößert angesehen sind nur die 11 Folgen aus Abschnitt C.
- **Mund-Bögen** (`boegen/mund_01.png` bis `mund_13.png`, Ausschnitt der geänderten Stelle je Redebild): gebaut, aber nicht angesehen (zu breit geraten). Ob sich die Änderung im Kopfbereich als Mund liest, ist nicht beurteilt.
- **Ambiente:** alle 125 Streifen am Bogen angesehen, verkleinert; die 26 abgelösten und 6 nicht genutzten Streifen sind gemessen, aber nicht bewertet. Code-Effekte (`cq_ambiente.gd`: Flackern, Regen als Shader und Ähnliches) haben keine Bilder und sind nicht geprüft.
- **Props:** 93 Dateien unter `game/grafik/props/` sind Standbilder; `zapp_o_mat.png` (735 × 112) sieht nach einem Zustands-Streifen aus und ist nicht gemessen. Bewegte Props über Tweens (Kapseldeckel, Türen) sind Code, nicht Bogen.
- **Tempo-Schätzung der Gänge:** grob, zwei Verfahren, nicht für Vierbeiner und Läufe mit Flugphase. Kein Fund stützt sich allein darauf.
- **Flimmer-Messwert** (`flimmer_pct` in `messwerte.csv`): schlägt bei jeder periodischen Bewegung an und ist für kein Urteil verwendet.
- **Welt 4, Finale:** nicht im Auftrag. PF-Shots nur über die Statusliste.

## Vorschläge für die Lessons Learned

- **Jede neue Animation gegen den Stand derselben Figur messen, nicht nur ansehen.** Drei Zahlen reichen als Prüfung im Bau: Einstieg (erstes Bild gegen Stand), Größe, Farbabstand. Pixels zwei Zeichenstile, Goblin 1 ohne Jacke und das Fass des Philosophen wären damit beim Einbau aufgefallen.
- **Die Regel „Mund-Schleife behalten, Posen als `rede_geste`“ gilt für alle Welten.** Sie wurde nach W3-09 nur in Welt 3 nachgezogen. Solche Regeln gleich als Prüfung über alle Figuren laufen lassen (Reden: höchstens 30 % der Fläche ändern sich).
- **Zu jedem Gang gehört eine Strecke je Folge.** Im JSON festhalten und Tempo oder `ms` daraus ableiten; sonst passt jeder zweite `laufen_zu`-Aufruf nicht zur Schrittfolge.
- **Mitgemalte Gegenstände (Kiste, Ziege, Kessel, zweite Figur) gehören nicht in den Figuren-Streifen**, sondern als Prop in den Raum. Sonst stehen sie doppelt da oder tauchen mit der Geste auf.
- **Blickrichtung prüfen:** jeder Bogen blickt nach rechts. Ein Spiegel-Vergleich des ersten Bilds jeder Folge gegen den Stand findet Ausreißer (Minka).
- **Ein Streifen, der über einen Weg läuft, darf nur den Laufzyklus enthalten.** Posen-Szenen (Ratte) als eigene, einmalige Folge.
- **Abgelöste Fassungen und Altfassungen aus dem Spielordner nehmen**, sobald die neue Fassung im Spiel ist; die Fundstellen-Prüfung für alle Welten laufen lassen.
- **Kontaktbogen je Figur mit allen Animationen** (`an-a_boegen.py figuren`) ist die schnellste Sichtprüfung: Stilbrüche zwischen den Zeilen einer Figur sieht man dort sofort.

## Werkzeug

Alle unter `docs/review/2026-11-21/werkzeuge/`, nur lesend gegenüber dem Spiel, Ausgabe nach `belege/an-a/`. Reihenfolge: Bestand, Messen, Ambiente, Urteil.

| Skript | Zweck | Wiederverwendbar als |
| --- | --- | --- |
| `an-a_gemeinsam.py` | Pfade, Figuren laden, Abschnitt und Art je Animation, Bilder aus dem Bogen schneiden | Bibliothek für die anderen |
| `an-a_bestand.py` | Bestand aus den JSON, Abgleich mit Code (Tabellen, Aufrufe, Namensmuster, Varianten), Gesten-Regie, Statusliste, Skript; schreibt `bestand.csv`, `regie_ohne_geste.csv`, `status_offen.csv`, `bestand_zusammenfassung.md` | Prüfung „ungenutzt / fehlt“ vor jedem Meilenstein |
| `an-a_messen.py` | Messwerte je Animation und je Bild, Reden, Gänge, Dubletten (`messwerte.csv`, `messwerte_bilder.csv`, `reden.csv`, `gaenge.csv`, `dubletten.csv`); Laufzeit rund 3 Minuten | Bauprüfung: Fußlinie, Größe, Farbe, Naht, Einstieg |
| `an-a_ambiente.py` | Bestand, Messung, Kontaktbögen und GIFs der Ambiente-Streifen (`ambiente.csv`, `boegen/ambiente_NN.png`) | Prüfung „Streifen ohne Fundstelle“, leere Bilder in Schleifen |
| `an-a_boegen.py` | `figuren`: Kontaktbogen je Figur; `mund`: Ausschnitt der Redebilder; `gif`: Folge in Spieltempo; `gang`: Gang auf laufendem Bodenraster; `folge`: vergrößerte Abspielfolge mit Stand | Sichtprüfung vor dem Zeigen |
| `an-a_urteil.py` | Urteil und Schwäche je Animation aus Regel plus Sichtprüfung (Tabelle `SICHT` im Skript), Zählung je Art (`urteile_zaehlung.md`), ergänzt `bestand.csv` und `ambiente.csv` | Regelteil als Prüfung; `SICHT` ist der Stand dieser Review |

Hinweis: `an-a_bestand.py` schreibt `bestand.csv` neu; danach `an-a_urteil.py` laufen lassen, sonst fehlen die Spalten Urteil und Schwäche.

FERTIG
