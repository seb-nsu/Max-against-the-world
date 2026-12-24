# Senior-Review Couch Quest: Welt 4, Finale und Abspann

**Auftrag:** Sebastian, 22.12.2026. Welt 4 und das Finale mit Abspann so tief prüfen wie Prolog bis Welt 3 im Review vom 21.11.2026. Dazu am 22. und 23.12. ergänzt: die neuen Animationen der offenen PRs 148 bis 172 (alle Welten), ihr Einbau, die Größenverhältnisse der Figuren zueinander und zum Hintergrund, und wo Animationen fehlen. Bei Animationen zählt die Zeichnung (Hände, Gesicht, Gegenstände, Proportionen, Kontur, Farben) ebenso wie die Bewegung. Nur prüfen und dokumentieren.

**Nachtrag 24.12.:** Auf Sebastians Auftrag vom 23.12. ist der KI-Klang noch einmal mit dem Humanizer der RAG-Pipeline 2.0 geprüft, diesmal über alle 8.027 Zeilen des Spiels (Prolog bis Abspann, deutsch und englisch). Das Ergebnis steht in Abschnitt 6 und in Kapitel 6, Teil 1. Geändert sind dadurch das Urteil für Welt 4, die Listen der schwächsten Zeilen, zehn meiner Textvorschläge und die Entscheidungen E9 bis E11; neu ist E15.

**Geprüfter Stand:** `main` auf Commit `f5429588` (nach PR 142 und 143, unverändert seit dem 20.12.). Die PRs 148 bis 172 waren bis zum Abschluss am 23.12. um 19:47 Uhr alle offen; geprüft sind ihre Zweigspitzen vom 23.12., die Commits stehen in Kapitel 4.4. An Code, Grafik, Ton, Texten und erzeugten Daten ist nichts geändert. Neu im Repo ist nur der Ordner `docs/review/2026-12-23/`.

**Wie geprüft:** Godot 4.7.2 in einem Linux-Container, Bild über Software-Rendering, ohne Tonausgabe. Gespielt wurde mit der Fernsteuerung, die dem Spiel echte Maus- und Tastenereignisse schickt, ohne Testmodus. Kein Rätsel wurde im Code ausgelöst. Wo ein Stand hergestellt statt erspielt ist, steht es dabei (zwei Varianten des Finales). Animationen sind Bild für Bild am Blatt, als Folge in Spieltempo und in einer Aufnahme im Raum neben den anderen Figuren geprüft.

**Wer geprüft hat:** Fable 5.2 als Hauptprüfer mit Teilprüfern, höchstens drei zugleich: zwei Durchgänge je Hälfte von Welt 4, zwei für das Finale, einer für Texte, vier für die PR-Animationen, einer für fehlende Animationen und Größen, drei für den Bestand der Animationen, im Nachtrag sechs für die Humanizer-Prüfung der Texte. Jede Teilnotiz ist Fund für Fund gelesen. Alle kritischen und die wichtigen Funde zum Spielablauf habe ich danach selbst im Spiel nachgestellt (`notizen/nachpruefung.md`); in den Kapiteln steht das Ergebnis in der Spalte „Nachgeprüft“.

**Aufbau:** Diese Datei enthält die Zusammenfassung, alle kritischen Funde, die Kurzfassung je Abschnitt, die Top-10-Listen und die Entscheidungen. Die Kapitel liegen in `bericht/`, weil alles in einer Datei für die Anzeige auf GitHub zu groß wäre. Belegpfade gelten ab `docs/review/2026-12-23/`. Kontrollpunkte (echte Spielstände zum Nachstellen) liegen in `kontrollpunkte/`, die Prüfwerkzeuge in `werkzeuge/`.

| Abschnitt des Auftrags | Datei |
| --- | --- |
| 1 Zusammenfassung, 8 Top 10, 9 Entscheidungen | diese Datei |
| 2 Welt 4 je Raum | [bericht/02-welt-4.md](bericht/02-welt-4.md) |
| 3 Finale und Abspann je Raum | [bericht/03-finale-und-abspann.md](bericht/03-finale-und-abspann.md) |
| 4 Animationen (Bestand, fehlende, Größen, PRs 148 bis 172 getrennt) | [bericht/04-animationen.md](bericht/04-animationen.md) |
| 5 Humor und Ton | [bericht/05-humor-und-ton.md](bericht/05-humor-und-ton.md) |
| 6 KI-Klang: ganzes Spiel nach dem Humanizer der RAG-Pipeline 2.0 (Teil 1), erste Prüfung Welt 4 und Finale (Teil 2) | [bericht/06-ki-klang.md](bericht/06-ki-klang.md) |
| 7 Abgleich mit dem 21.11. | [bericht/07-abgleich.md](bericht/07-abgleich.md) |

**Kennungen:** `R6-…` sind neue Funde dieses Reviews: `W4` Welt 4 (101 bis 130 erste Hälfte, 201 bis 230 zweite), `FI` Finale, `TX` Texte, `AN` Animationen im Bestand, `FA` fehlende Animationen, `GR` Größen, `PR` Animationen der offenen PRs. `R5-…` und `ND-…` stammen vom 21.11., Nummern ohne Vorsatz aus `ALLE_FUNDE.csv` vom 11.12. Bekannte, zurückgestellte oder entschiedene Punkte zählen nicht als neu. War ein angeblich behobener Fund noch da, steht „weiterhin offen“ dabei.

## 1 Zusammenfassung

### Das Wichtigste in zehn Sätzen

1. **Welt 4 und das Finale lassen sich mit echten Klicks von Anfang bis zum letzten Satz durchspielen**, auch nach Neustart und von älteren Ständen aus. Alle Gespräche haben einen Ausstieg; der kritische Fund vom 21.11. ist behoben.
2. **Es gibt vier kritische Funde.** Das Programm beendet sich nach dem Abspann und bei jedem Klick auf „Hauptmenü“ (R6-FI-01). Welt 4 speichert beim Umschalten nicht von selbst (R6-W4-102). Die Bonusrunde geht mit einem zu frühen Klick für immer verloren (R6-W4-101). Schnellspeichern während Omas Geschichte ergibt einen Stand ohne Ausweg (R6-FI-02).
3. **Fast alle Fehler beim Speichern und Laden haben zwei Ursachen.** Das Spiel hält sich für frei, während ein Auswahlmenü offen ist oder zwischen zwei Szenen eine Lücke liegt; und Raumwechsel aus dem Skript speichern nicht. Beides lässt sich an je einer Stelle beheben.
4. **Jede atmende Nebenfigur wird im Spiel dunkler und satter gezeichnet, als sie gemalt ist** (R6-PR-201). Ein Shader multipliziert die Farbe doppelt. Das betrifft 102 von 116 Figuren in allen Welten und steht seit dem 10.12. auf `main`.
5. **Der Schluss kommt im Bild schwächer an als im Text.** Nach der roten Taste schaut der Spieler sechs Minuten zu; im Wohnzimmer stehen die Figuren ineinander; vor dem Supermarkt ist Max größer als die Tür, geht nicht hinein, und beim Lied steht ein Standbild, das auf Klicks wartet, ohne es zu sagen.
6. **In Welt 4 sagt der Text mehrmals etwas anderes als das Bild:** sechs Zombies und zwei Wachen im Text, je einer im Raum; ein Countdown, den es nicht zu sehen gibt; Schlüsselmomente wie der Sturz in den Bottich laufen nur als Erzählzeile.
7. **Die Hilfe-Pfote führt an drei Stellen in die Irre:** direkt nach dem Quiz, solange der Raum des nächsten Schritts nie betreten wurde, und nach dem Weg über die Sonnenbrille.
8. **Die Animationen im Bestand sind sauber gezeichnet, aber sparsam bewegt.** Von 334 sind 201 im Sprite sauber und 26 schwach; rund ist die Bewegung nur bei 30. Die offenen PRs machen das fast überall besser (287 von 361 Fassungen besser als `main`, 10 schlechter). PR 168 würde Hermes für 0,7 Sekunden unsichtbar machen. Max' Gesten in den PRs 158 bis 160 sind flüssiger, aber im Sprite noch nicht gut.
9. **Die Texte tragen.** KI-Klang nach dem Humanizer der RAG-Pipeline 2.0 im ganzen Spiel gering, deutsch und englisch (Nachtrag 24.12.; die erste Prüfung hatte Welt 4 bei gering bis mittel). Auffällig sind wenige wiederkehrende Schlusssatz-Baupläne und fünfzehn Erzählzeilen in Drehbuch-Sprache („Schnitt.“, „Der Spieler wählt.“). Von den Textfunden des 21.11. sind fast alle übernommen.
10. **Vom 21.11. sind 21 von 35 Funden zu Welt 4 erledigt, 11 teilweise, 2 offen, 1 überholt.**

### Alle kritischen Funde

| Nr. | Kategorie | Ort | Was passiert | Beleg | Vorschlag | Nachgeprüft |
| --- | --- | --- | --- | --- | --- | --- |
| R6-FI-01 | Absturz | Abspann-Ende und Pausemenü in jedem Raum; `game/skripte/spiel.gd:242` (Aufrufer `finale.gd:1317`, `pausemenue.gd:114`, `demo.gd:63`) | Nach dem letzten Satz und bei „Hauptmenü“ beendet sich das Programm und startet nicht neu: `Unknown display driver 'X11', aborting.` Der Neustart übergibt `--display-driver` mit `DisplayServer.get_name()`; das liefert „X11“, gültig ist „x11“. Unter Linux in jedem Lauf gesehen. Für Windows nur am Godot-Quelltext gelesen („Windows“ gegen „windows“), dort ist dasselbe zu erwarten. Kein Fortschritt geht verloren. | `belege/fi/abspann_ende_neustart_scheitert.txt` | `.to_lower()` anhängen oder den Schalter weglassen; Test in `game/tests/menues.gd` Z. 164–174 ergänzen | bestätigt; von wichtig auf kritisch gehoben, weil es jeden Spieler trifft |
| R6-W4-102 | Speichern | ganze Welt 4; `game/skripte/welt_4.gd` Z. 1144, 1227, 1248, 1469; `game/skripte/objekte/cq_raum.gd` Z. 319–322 | Der Autospeicher hängt an `Spiel.herkunft_raum`. Umschalten, Zeitschrift, das Ende von R1 und die Ankunft leeren den Wert. Wer nicht selbst speichert und das Fenster schließt, landet mit „Fortsetzen“ auf dem Dachboden vor der Abreise, im ungünstigen Fall ohne R1 bis R5. `docs/05-spielsysteme.md` Z. 342 verspricht Speichern bei jedem Raumwechsel. | `belege/w4a/autospeicher_fehlt_beim_umschalten.txt` | nach jedem Senderwechsel und jedem gelösten Schritt speichern, sobald das Spiel frei ist | bestätigt: neun Senderwechsel und vier Rätselschritte ohne ein „GESPEICHERT“ |
| R6-W4-101 | Sackgasse | gluecksrad, Gespräch Gerd; `welt_4.gd` Z. 1613–1616; `game/skripte/objekte/cq_dialog.gd` Z. 51–66 | „Ich bin bereit für die Bonusrunde“ steht schon direkt nach dem Quiz zur Wahl. Wer sie vor R3, R4 und R11a wählt, wird abgewiesen, und die Zeile ist danach weg. Ohne Bonusrunde kein Splitscreen-Adapter, ohne ihn weder Genre-Tür noch Kampf. Bleibt nach Speichern und Neustart. | `belege/w4a/R9_bonusrunde_option_verschwindet.txt` | Option auf „bleibt“ stellen oder erst zeigen, wenn die Voraussetzungen da sind | bestätigt: Weg bis R11a gespielt, Option fehlt |
| R6-FI-02 | Sackgasse | Wohnzimmer; `game/skripte/finale.gd` Z. 1063, 1073; `game/skripte/spielstand.gd:60–68` | F6 während Omas Geschichte: Das Speichern wird in der Lücke vor der Szene der Mutter nachgeholt, `FI_MUTTER_DA` ist dann schon gesetzt. Nach „Fortsetzen“ reagiert Oma nicht mehr; Supermarkt und Abspann sind nicht erreichbar. Rettung nur über einen älteren Autospeicher. | `belege/fi/wohn_sackgasse_nach_f6_im_oma_gespraech.png` | Schalter erst am Ende der Szene setzen, die Folge als eine Sperre führen; vorhandene Stände beim Ansprechen von Oma reparieren | bestätigt |

### Gemeinsame Ursachen

| Ursache | Stelle im Code | Funde |
| --- | --- | --- |
| `Spielstand.beschaeftigt()` sieht offene Auswahlmenüs und Lücken zwischen Szenen nicht. Speichern und Laden sind dort erlaubt. | `game/skripte/spielstand.gd:60–68` | R6-FI-02, R6-FI-03, R6-FI-04, R6-W4-103 |
| Raumwechsel aus dem Skript leeren `herkunft_raum`; nur Türen speichern. | `cq_raum.gd` Z. 319–322, `welt_4.gd` Z. 1144 | R6-W4-102; im Finale verwandt R6-FI-16 und 18 (Wohnzimmer und Supermarkt speichern nicht oder zu früh) |
| Erzählzeilen sperren die Klicks im Raum nicht. | `finale.gd` (Supermarkt) | R6-FI-05 |
| Der Spielstand trägt die Laufflächen aller 55 Räume und überschreibt beim Laden die heutigen. Nach jedem Layout-Patch sind alte Stände in dem Raum falsch. | Popochiu-Daten im Stand | R6-W4-104 |
| Der Atem-Shader multipliziert die Texturfarbe ein zweites Mal. | `game/shader/atem_schnitt.gdshader`, letzte Zeile | R6-PR-201 |
| Figuren bekommen feste Plätze im 53-Pixel-Raster, ohne Rücksicht darauf, wer schon da steht. | `finale.gd` (Wohnzimmer), `tools/layout/welt-4.yaml` | R6-FI-12, R6-FI-13, R6-W4-106, 212, 213, 219 |

### Zahlen

| Bereich | Funde | kritisch | wichtig | kosmetisch |
| --- | --- | --- | --- | --- |
| Welt 4 im Spiel (`R6-W4`) | 60 | 2 | 26 | 32 |
| Finale und Abspann (`R6-FI`) | 27 | 2 | 14 | 11 |
| Texte (`R6-TX`) | 16 | 0 | 2 | 14 |
| Animationen im Bestand (`R6-AN`) | 24 | 0 | 10 | 14 |
| Fehlende Animationen, alle Welten (`R6-FA`) | 22 | 0 | 4 | 18 |
| Größen, alle Welten (`R6-GR`) | 5 | 0 | 0 | 5 |
| Animationen der offenen PRs (`R6-PR`, getrennt) | 35 | 0 | 24 | 11 |
| Summe | 189 | 4 | 80 | 105 |

Nicht in dieser Tabelle: die Zeilen aus dem Humanizer-Nachtrag (Abschnitt 6). Sie sind über ihre Schlüssel geführt, nicht als `R6`-Funde.

R6-PR-201 (Shader) steht bei den PR-Funden, weil der PR-Prüfer ihn gefunden hat, gilt aber für `main`.

Bewertete Animationen: 334 im Bestand von Welt 4 und Finale, 361 Fassungen aus den PRs. Belege: 306 Dateien, davon 78 GIFs. Im Repo liegen 194 davon; die 78 GIFs und 34 Bilder über 200 KB liegen seit 24.12. auf dem PC (`belege/LIESMICH.md`). Kontrollpunkte: 28 Spielstände.

### Durchspielbarkeit

| Abschnitt | Mit echten Klicks durchspielbar? | Was im Weg steht |
| --- | --- | --- |
| Übergang aus Welt 3 | ja | leere Reisetasche geht ohne Rückfrage durch (R6-W4-129), Welt 4 bleibt lösbar |
| Welt 4, R1 bis R13 | ja, auch nach Neustart und von älteren Ständen | eine Sackgasse (R6-W4-101); kein Autospeicher (R6-W4-102). 46 Proben auf Sackgassen und Laden, davon drei mit Befund (dazu R6-W4-103, 104). Der Tanz ist nur in Zeitlupe und über Flimmers Angebot gewonnen, weil die Fernsteuerung den Takt nicht trifft |
| Finale, alle vier Varianten | ja, bis zum letzten Satz | eine Sackgasse beim Speichern (R6-FI-02); Rätsel verzeiht jede Reihenfolge |
| Abspann | läuft durch | acht unsichtbare Liedblasen warten auf Klicks (R6-FI-06); danach beendet sich das Programm (R6-FI-01) |

### Empfohlene Reihenfolge für die Behebung

1. R6-FI-01: eine Zeile, vorher am PC nachstellen (Pause, „Hauptmenü“).
2. `Spielstand.beschaeftigt()` um offene Auswahlmenüs und Szenenfolgen erweitern. Behebt R6-FI-02, 03, 04 und R6-W4-103.
3. Autospeicher nach Senderwechsel, gelöstem Schritt und in Wohnzimmer und Supermarkt (R6-W4-102, R6-FI-16).
4. Bonusrunde (R6-W4-101) und Laufflächen im Spielstand (R6-W4-104).
5. Atem-Shader (R6-PR-201) und Naht (R6-AN-304), danach alle Räume ansehen und Screenshot-Referenzen neu aufnehmen. Am besten vor dem Merge der Animations-PRs, damit deren Abnahme mit richtigen Farben geschieht.
6. Animations-PRs nach Kapitel 4.4 mergen; PR 168 erst nach der Korrektur von Hermes.
7. Pfote (R6-W4-113, 204, 205), Klickflächen (R6-W4-111, 202, 208, 209), Text gegen Bild (R6-W4-109, 206, 211).
8. Schluss inszenieren: Plätze im Wohnzimmer, Toadis Bild, Max geht hinein, Lied sichtbar, lange Strecken teilen.
9. Textrunde: Regiesprache aus 31 Erzählblasen im ganzen Spiel (keine Aufnahme), dann die Textfehler aus R6-TX-08 bis 14, dann die 28 vertonten Zeilen der Stufe A aus Kapitel 6. Neuaufnahmen je Raum bündeln.

### Gut gelöst

- Alle Gespräche haben einen Abschied. Esc überspringt jede lange Szene, und der Zustand danach stimmt.
- Der Kampf gegen Zappmann verzeiht alles: Jede falsche Taste hat eine eigene Antwort, nichts wird verbraucht, Speichern mitten im Kampf stimmt.
- Der Kommissar als Gast wandert bei jedem Umweg von selbst zurück und sagt es. Keine Reihenfolge der Sender lässt eine Figur verschwinden, die noch gebraucht wird.
- Das Rätsel des Finales nimmt jede Reihenfolge an; jede Zeile der Fehlversuch-Tabelle kommt im Spiel.
- Englisch ist an allen geprüften Stellen vollständig, die Wortspiele sind ersetzt statt übersetzt. Zwei Ausnahmen: die Zeitschrift (R6-W4-119) und die Fotos im Abspann (R6-FI-10).
- Alle Figurenzeilen des Finales haben eine Stimmdatei in beiden Sprachen.
- Die Auflösung der Handlung sitzt: Opas Geständnis, Omas Auftritt, „Zum ersten Mal heute will niemand was von mir“.
- Bei den Animationen im Bestand: keine Löcher im Stand, stabile Konturen und Farben. In den PRs sind Gänge und die meisten Gesten deutlich besser als auf `main`.

## 2 Welt 4 je Raum

Ausführlich mit allen 60 Funden, 46 Proben und Größen: [bericht/02-welt-4.md](bericht/02-welt-4.md).

| Raum | Urteil | Kritische und wichtige Funde |
| --- | --- | --- |
| testbild | rund, Balken-Rätsel lösbar | keine |
| rauschen | in Ordnung | keine |
| gluecksrad | Quiz und Bonusrunde lösbar, falsche Antworten kosten nichts | **R6-W4-101** (kritisch); 110 Auswahl zeigt nur „Antwort A / B / C“; 113 erster Hinweis nach dem Quiz redet von einem Geier |
| sitcom_kueche | lösbar, Raum voll | 106 Kommissar steht vor dem Vater; 107 Fondue-Käse nicht zu sehen |
| savanne | bestes Rätsel der Welt, Kamera schwenkt zu den Sprechern | 108 Abführung außerhalb des Bildes; 111 schmale Klickflächen an Löwe und Nashorn; 112 Nashorn zu klein |
| friedhof | Tanz lösbar über Flimmers Angebot | 105 Knopf „Ohne Rhythmus spielen“ tut nichts; 109 ein Zombie im Raum, sechs im Text |
| spukhaus_keller | Genre-Tür gut gedacht | 201 aus dem Bild-in-Bild nur durch Lösen heraus; 202 Hotspot „Ketten“ liegt auf der offenen Tür; 203 Taste Stumm kaum zu finden |
| spukhaus_halle | Lichterkette trägt | 205 nach dem Weg über die Sonnenbrille verschwindet R7 aus Pfote und Notizbuch |
| kapitolis | lösbar | 210 Bettlaken auf die Katze gibt eine Ersatzzeile |
| fondue_fabrik | lösbar, eng | 209 unsichtbarer Hotspot über Max' Porträt |
| werbespot_set | lösbar | 206 Countdown im Bild nicht vorhanden; 207 Fledermann steht in der Luft; 208 Sortierbildschirm nur über 2 bis 4 px Rand |
| empfang | Kette am Aufzug fängt jede Reihenfolge ab | 211 eine Wache im Bild, zwei im Text; 212 Max verschwindet hinter der Wache |
| kellerarchiv | in Ordnung | keine |
| zappmanns_studio | Kampf fair und witzig | 213 Max verdeckt den sitzenden Zappmann; 214 Welt-Ende hängt an einem unangekündigten Schritt |
| ganze Welt | | **R6-W4-102** (kritisch); 103 Laden bei offener Auswahl; 104 Laufflächen im Spielstand; 204 Pfote sagt „Nichts mehr offen“; 215 Schlüsselmomente nur als Erzähltext |

## 3 Finale und Abspann je Raum

Ausführlich mit allen 27 Funden, Varianten und Lade-Proben: [bericht/03-finale-und-abspann.md](bericht/03-finale-und-abspann.md).

| Raum | Urteil | Kritische und wichtige Funde |
| --- | --- | --- |
| Dachboden bei Nacht | Rätsel fair, Hinweise gut | R6-FI-03 Laden bei offenem Menü überspringt das Rätsel; 04 Speichern im Fragenmenü lässt Geständnis und Omas Auftritt ausfallen; 13 Zeldina und Roboter verdecken Maschine und Max; 16 letzter Autospeicher liegt vor dem Schluss |
| Treppenhaus | in Ordnung | keine |
| Wohnzimmer | Familie glaubhaft groß, Raum zu voll | **R6-FI-02** (kritisch); 09 Toadis Bild verdeckt seine eigene Zeile; 12 Mutter steht in Max; 15 vom Geburtstag zurück auf den Dachboden, die Auflösung startet neu |
| Supermarkt | schönster Satz des Spiels, Bild trägt ihn nicht | 05 Klick während der Erzählzeile lässt den Abspann doppelt laufen; 07 „Max geht hinein“ und „Schwarzblende“ passieren nicht; 08 Max 1,45-mal so hoch wie die Tür |
| Abspann | Fotos hübsch, gutes Tempo | **R6-FI-01** (kritisch); 06 Lied unsichtbar und wartet auf acht Klicks; 10 deutsche Fotounterschriften im englischen Spiel |
| ganzes Finale | | 11 bis zu 362 Sekunden ohne Eingabe; 14 Gespräche aus Welt 1 und Prolog laufen im Finale |

## 4 Animationen

Ausführlich: [bericht/04-animationen.md](bericht/04-animationen.md). Zu jeder Animation mit Urteil „schwach“ liegt ein GIF im Belegordner.

**4.1 Bestand Welt 4 und Finale auf `main`:** 334 Animationen in 50 Blättern. Sprite: 201 sauber, 107 brauchbar, 26 schwach. Bewegung: 30 rund, 252 brauchbar, 16 schwach, 36 ohne Urteil (werden nicht abgespielt). Die Zeichnung ist gut; schwach ist die Machart: Stand aus zwei Bildern mit 1 px Hub, Reden mit 4 bis 13 geänderten Bildpunkten, Gesten als ein bis drei Posen mit hartem Schnitt. Wichtige Funde: Shader (R6-PR-201) und Naht beim Atmen (R6-AN-304); Zappmann sitzt in seiner Hauptszene als ein einziges Bild (R6-AN-305); Käsemann-Maske flackert und liest sich von vorn als Brille (R6-AN-201, 202); `teig_gesicht` ohne Auge und Mund (R6-AN-206); Opas `werkbank` zappelt in der ersten Szene des Spiels (R6-AN-110); Kommissar `reden_finger` zeigt nur den Zeichnungswechsel (R6-AN-107); Laken des Fledermanns am Zellenrand abgeschnitten (R6-AN-105).

**4.2 Wo fehlt eine Animation (alle Welten):** 15 der 19 Stellen vom 21.11. sind erledigt. Neu 22 Funde, 4 wichtig. Die zehn wichtigsten Lücken stehen in Kapitel 4.2; sechs davon brauchen kein oder höchstens ein neues Bild. Vorn: Sturz in den Bottich (Welt 4), Brennspiegel-Wunder (Welt 2, R6-FA-04), „Max geht hinein“ (Finale), Smaugi gibt das Ei (Welt 1, R6-FA-01).

**4.3 Größenverhältnisse:** Menschen untereinander stimmen in allen Welten (keiner über 15 % neben dem plausiblen Maß), keine Figur steht in der Luft oder im Boden außer dem Fledermann im Werbespot-Set (R6-W4-207). Deutliche Fehler: Max vor dem Supermarkt (R6-FI-08), Nashorn (R6-W4-112). Fünf kosmetische Funde zu Türen und Requisiten (R6-GR-01 bis 05).

**4.4 Animationen der offenen PRs 148 bis 172, getrennt vom Bestand:** 338 Animationen in 382 Fassungen, 361 einzeln bewertet. Sprite: 188 sauber, 145 brauchbar, 28 schwach. Bewegung: 246 rund, 95 brauchbar, 17 schwach. Gegen `main`: 287 besser, 51 gleich, 10 schlechter, 13 neu. Im Raum stimmen Größe und Stand überall, wo es eine Aufnahme gibt.

| PRs | Einschätzung | Vor dem Merge |
| --- | --- | --- |
| 148, 150, 152, 154 bis 157, 161, 163, 164, 169 | gut, keine Fassung schlechter als `main` | nur alte Sprite-Fehler in den Zwischenbildern |
| 149, 151, 162, 165, 166, 167, 171, 172 | gut mit je einer benannten Schwäche | Käsemann nachziehen (R6-PR-101), `stempeln` (104), Touristin (301), `arme_hoch` (309), `aufrappeln` (307), sechs Opa-Gesten aus 162 statt 172 nehmen (308) |
| 170 | geteilt | Hyäne, Löwe, `barfuss` gut; `aufheben`, `schulterzucken`, `zeigen` von Max nicht übernehmen (306) |
| 168 | **so nicht mergen** | Hermes 0,72 s unsichtbar (R6-PR-302, nachgezählt); Kommissar `abfuehren` (303) |
| 158, 159, 160 (Max' Gesten, in Überarbeitung) | flüssiger als `main`, Sprite noch nicht gut | Pulli wechselt den Schnitt (401), Hände als Zacken und Krallen (402), Gegenstände nicht zu erkennen (404), fünf Gesten im alten Strich (406), `code_sicht` (407) |

Wo mehrere PRs dieselbe Animation ändern, nennt die Tabelle „Welche Fassung nehmen“ in Kapitel 4.4 die bessere.

## 5 Humor und Ton

Ausführlich: [bericht/05-humor-und-ton.md](bericht/05-humor-und-ton.md).

- **Handlung:** Der rote Faden von Welt 3 über Welt 4 ins Finale hält. Der Auftrag fällt jetzt in der Ankunft, die Enthüllungen bauen aufeinander auf. Offen bleibt eine Stelle: „Opa. Zappi sagt, 1977 ist verziehen.“ bekommt keine Antwort (R6-TX-01, wichtig). Das ist der emotionale Kern der Nebenhandlung, und die nächste Zeile ist wieder Max. Mein erster Vorschlag dazu hatte einen Sachfehler (Opa trägt keinen Kittel); die berichtigte Fassung steht in Kapitel 6, Teil 1, Abschnitt G.
- **Stimmen:** Die Figuren sind an ihrer Sprechweise zu erkennen. Max 6,8 Wörter je Satz, Pixel 7,2; beide wie am 21.11.
- **Humor:** Die Sender tragen eigene Tonlagen (Sitcom, Krimi, Grusel, Comic, Werbung), die Running Gags werden bezahlt. Schwächer sind Stellen, an denen Max die Pointe erklärt, und der vierte „Endgegner“ im Finale.
- **Ton am Text:** Dateien und Verdrahtung geprüft, nichts gehört. Alle Figurenzeilen sind vertont; unvertont sind nur Erzählzeilen.
- **Anspielungen:** wiedergefunden und unauffällig; keine rechtliche Bewertung.

## 6 KI-Klang

Ausführlich: [bericht/06-ki-klang.md](bericht/06-ki-klang.md). Teil 1 dort ist der Nachtrag vom 24.12. mit dem Humanizer der RAG-Pipeline 2.0 über alle Zeilen des Spiels und gilt. Teil 2 ist die erste Prüfung von Welt 4 und Finale und steht zum Vergleich.

**Urteil:** Das ganze Spiel klingt gering nach KI, deutsch und englisch. Kein Teil liegt höher. Der Musterkatalog der Pipeline findet in 8.027 Zeilen keinen verwertbaren Treffer. Gedankenstriche als Satzverbinder und KI-Wörter: 0.

| Teil | Zeilen | Urteil | Vertont, Stufe A | Vertont, Stufe B | Notiz |
| --- | --- | --- | --- | --- | --- |
| Prolog, Zwischenspiele, System- und Menütexte | 1.912 | gering; Menütexte kein bis gering | 0 | 6 | `notizen/hz-pz.md` |
| Welt 1 | 1.484 | gering (21.11.: gering bis mittel) | 3 | 8 | `notizen/hz-w1.md` |
| Welt 2 | 1.515 | gering | 4 | 14 | `notizen/hz-w2.md` |
| Welt 3 | 1.335 | gering | 4 | 9 | `notizen/hz-w3.md` |
| Welt 4 | 1.365 | gering (erste Prüfung: gering bis mittel) | 10 | 8 | `notizen/hz-w4.md` |
| Finale und Abspann | 416 | gering; Abspann mittel, Auflösung gering bis mittel | 7 | 7 | `notizen/hz-fi.md` |
| Summe | 8.027 | gering | 28 | 52 | |

Stufe A heißt „ändern empfohlen“, Stufe B „nur wenn der Raum ohnehin neu aufgenommen wird“. Die Zahlen stehen nach meiner Nachprüfung der Teilnotizen. Dazu kommen 12 Zeilen, bei denen nur das Englische zu glätten wäre, 3 Zeilen mit einer Entscheidung (E15) und 31 unvertonte Erzählblasen mit Regiesprache. Zu jeder Zeile der Stufen A und B gibt es einen Vorschlag deutsch und englisch.

**Was auffällt:**

- **Der zweite Blick hat oft keine zweite Beobachtung.** Fast alle Zeilen der Stufen A und B sind Max' Ansehen-Zeilen beim zweiten Klick. Sie hängen ein Urteil an den ersten Blick („Das erklärt einiges.“, „Sehr hilfreich.“, „Typisch Götter.“).
- **Regiesprache im Erzähltext** gibt es nicht nur in Welt 4 und im Finale: auch „Werbeblock:“ als erste Zeile jedes Zwischenspiels, „Beamter 1“ in Welt 2, „Ein Fahrradhupen-Geräusch.“ in Welt 1. Welt 3 ist frei davon.
- **Dieselbe Pointe zweimal am selben Gegenstand** (Sonnenhüte am Rednerpult, „wenigstens“ an der Tasse, drei „Sogar“ am Drehbuch, „Profi“ an der Mikrofonangel).
- **„kein X, das ist Y“** steht 58-mal im Spiel und ist fast überall Figurenstimme oder Anspielung. Kein Handlungsbedarf.
- **Englisch** trägt die Muster an denselben Stellen und fügt nur in Welt 4 vier Füllwörter hinzu.

**Die 28 vertonten Zeilen mit Stufe A** (Original, Grund und Vorschlag in Kapitel 6, Teil 1, Abschnitt D):

| Teil | Schlüssel |
| --- | --- |
| Welt 1 | `W1_TAV_MAX_0165`, `W1_HOGG_MAX_0135`, `W1_BERG_MAX_0040` |
| Welt 2 | `W2_AGOR_MAX_0130`, `W2_AGOR_MAX_0085`, `W2_WERK_MAX_0145`, `W2_THRO_MAX_0060` |
| Welt 3 | `W3_KUCH_MAX_0715`, `W3_KAM2_MAX_0145`, `W3_TURM_MAX_0305`, `W3_EING_MAX_0515` |
| Welt 4 | `W4_FERN_MAX_0210`, `W4_FABR_MAX_0080`, `W4_SAV_MAX_0265`, `W4_FRIE_MAX_0125`, `W4_TAST_MAX_0220`, `W4_GLUE_MAX_0455_2`, `W4_VERH_MAX_0275`, `W4_SAV_MAX_0155`, `W4_WERB_MAX_0405`, `W4_BONU_MAX_0290` |
| Finale | `FI_AUFL_MAX_0300`, `FI_AUFL_PIX_0080`, `FI_WOHN_MAX_0070`, `FI_AUFL_PIX_0540_2`, `FI_ABSP_PIX_0040_2`, `FI_RAET_PIX_0320_2`, `FI_RIEG_MAX_0110` |

**Was sich gegenüber der ersten Fassung dieses Abschnitts ändert:**

- Von meinen zehn „schwächsten Zeilen“ in Welt 4 waren sieben kein KI-Klang, sondern Sprachfehler, ein Blasenbruch, Übersetzungsfehler oder Figurenstimme (`W4_FABR_MAX_0050`, `W4_FRIE_PIX_0145_2`, `W4_RAU_NSP_0170`, `W4_VERH_HYA_0440`, `W4_GLUE_GER_0045`, `W4_TEST_FLI_0098`, `W4_HALL_PIX_0150`). Die Funde dazu (R6-TX-08 bis 11) bleiben als Textfehler richtig. Im Finale sind sechs von zehn bestätigt.
- Sechs meiner Ersatzzeilen trugen selbst wieder einen Schlusssatz-Bauplan, eine hatte einen Sachfehler (Opas „Kittel“). Die gültigen Fassungen stehen in Kapitel 6, Teil 1, Abschnitt G.
- In Welt 4 sind Fabrik und Werbespot-Set jetzt „gering“ statt „hoch“. Am dichtesten bleiben die Tasten-Zeilen und die Savanne. Im Finale steigt der Abspann auf „mittel“, weil 15 von 29 Blasen Etiketten wie „Foto 1:“ tragen.

**Zum Werkzeug:** Der Humanizer der RAG-Pipeline ist für Spieltexte nicht besser als der bisherige, aber ein guter zweiter Maßstab. Sein Musterkatalog greift bei Dialog nicht. Seine Arbeitsregeln (Häufungen zählen, saubere Zeilen in Ruhe lassen, Ersatzzeilen gegen dieselben Regeln prüfen) haben das Urteil gemildert und meine eigenen Vorschläge verbessert.

## 7 Abgleich mit dem Review vom 21.11.

Jeder der 35 Funde zu Welt 4 mit Stand und Beleg: [bericht/07-abgleich.md](bericht/07-abgleich.md).

| Stand | Anzahl | Funde |
| --- | --- | --- |
| erledigt | 21 | ND-D-01, 02, 04; R5-W4-02, 04, 05, 07, 08, 11, 13, 17, 19 bis 28 |
| teilweise | 11 | ND-D-03, 05; R5-W4-01, 03, 06, 09, 12, 14, 18, 29; Zombie-Tanz |
| offen | 2 | R5-W4-10 (bewusst, kein Umbau nötig), R5-W4-15 (volle Räume) |
| überholt | 1 | R5-W4-16 (Entscheidung vom 26.11.) |

Aus dem Prüfpaket vom 11.12. sind beim Spielen wieder aufgefallen und **weiterhin offen**: Nr. 39, 79, 91 (halb umgesetzt), 181, 339, 394 und die Animationsnummern in Kapitel 4.1. W4-K1 vom 5.12. ist behoben.

## 8 Top 10

### Welt 4

| Rang | Fund | Priorität | Kurz |
| --- | --- | --- | --- |
| 1 | R6-W4-102 | kritisch | Kein Autospeicher beim Umschalten und bei der Ankunft |
| 2 | R6-W4-101 | kritisch | Bonusrunde geht mit einem zu frühen Klick für immer verloren |
| 3 | R6-W4-104 | wichtig | Spielstand überschreibt die Laufflächen; alte Stände nach Layout-Änderung kaputt |
| 4 | R6-W4-103 | wichtig | Laden bei offener Auswahl lässt die alte Szene im geladenen Stand weiterlaufen |
| 5 | R6-W4-204, 205, 113 | wichtig | Pfote sagt „Nichts mehr offen“, verliert R7 und redet nach dem Quiz vom Geier |
| 6 | R6-W4-214 | wichtig | Das Welt-Ende hängt an einem Schritt, den nichts ankündigt |
| 7 | R6-W4-203, 208, 209, 202, 111 | wichtig | Klickflächen: Taste Stumm 10 × 10 px, Sortierbildschirm 2 bis 4 px, zwei falsch liegende Hotspots |
| 8 | R6-W4-109, 211, 206 | wichtig | Text gegen Bild: sechs Zombies, zwei Wachen, ein Countdown |
| 9 | R6-W4-213, 212, 106 | wichtig | Figuren verdecken einander an den Stellen, auf die es ankommt |
| 10 | R6-W4-215, 108, R6-AN-305 | wichtig | Schlüsselmomente ohne Bild; Zappmann sitzt als Standbild |

Knapp dahinter: R6-W4-105 (Tanzknopf ohne Wirkung), 110 (Antwort A / B / C), 201 (Bild-in-Bild nur durch Lösen zu verlassen), 207 (Fledermann in der Luft), 210 (Laken auf die Katze).

### Finale und Abspann

| Rang | Fund | Priorität | Kurz |
| --- | --- | --- | --- |
| 1 | R6-FI-01 | kritisch | Programm beendet sich nach dem Abspann und bei „Hauptmenü“ |
| 2 | R6-FI-02 | kritisch | Schnellspeichern in Omas Geschichte ergibt einen Stand ohne Ausweg |
| 3 | R6-FI-16, 04, 03 | wichtig | Autospeicher liegt vor dem Schluss; Speichern und Laden im Menü lassen den Höhepunkt ausfallen |
| 4 | R6-FI-05 | wichtig | Ein Klick auf die Tür lässt den Abspann doppelt laufen |
| 5 | R6-FI-15 | wichtig | Vom Geburtstag zurück auf den Dachboden: alle stehen doppelt, die Auflösung beginnt neu |
| 6 | R6-FI-07, 08 | wichtig | Letztes Bild: Max ist größer als die Tür und geht nicht hinein |
| 7 | R6-FI-11 | wichtig | Bis zu 362 Sekunden ohne Eingabe |
| 8 | R6-FI-12, 13, 09 | wichtig | Wohnzimmer: Figuren ineinander, Toadis Bild über seiner Zeile |
| 9 | R6-FI-06, 10 | wichtig | Lied unsichtbar; deutsche Fotounterschriften im englischen Spiel |
| 10 | R6-TX-01, 02 | wichtig | „1977 ist verziehen“ ohne Antwort; Drehbuch-Sprache in den Erzählzeilen |

Knapp dahinter: R6-FI-14 (Gespräche aus anderen Abschnitten), R6-AN-206 (`teig_gesicht`).

### Gesamt

| Rang | Fund | Kurz | Aufwand (Schätzung) |
| --- | --- | --- | --- |
| 1 | R6-FI-01 | Programmabbruch am Ende und bei „Hauptmenü“ | eine Zeile und ein Test |
| 2 | R6-W4-102, R6-FI-16 | Autospeicher in Welt 4 und am Schluss | klein, eine Stelle |
| 3 | R6-FI-02, 03, 04, R6-W4-103 | Speichern und Laden bei offenem Menü und zwischen Szenen | klein bis mittel, eine Stelle, dazu Reparatur alter Stände |
| 4 | R6-W4-101 | Bonusrunde | klein |
| 5 | R6-PR-201, R6-AN-304 | Atem-Shader und Naht, 102 Figuren in allen Welten | eine Zeile, danach alle Räume ansehen und Referenzen neu |
| 6 | R6-W4-104 | Laufflächen im Spielstand | mittel; wichtig für jeden Patch nach der Veröffentlichung |
| 7 | R6-PR-302 und Kapitel 4.4 | PR 168 nicht so mergen; je Animation die bessere Fassung | klein |
| 8 | R6-FI-07, 08, 11, 12, 06 | Der Schluss im Bild | mittel, fast ohne neue Grafik |
| 9 | R6-W4-204, 205, 113, 214 | Pfote und Führung in Welt 4 | klein bis mittel |
| 10 | R6-PR-401, 402, 404 | Max' Gesten in den PRs 158 bis 160: Pulli, Hände, Gegenstände | groß, läuft schon im eigenen Thread |

## 9 Entscheidungen für Sebastian

| Nr. | Frage | Empfehlung |
| --- | --- | --- |
| E1 | R6-FI-01 am PC nachstellen? Im Spiel Pause, „Hauptmenü“: Schließt sich das Fenster, statt ins Menü zu gehen? | Ja, eine Minute. Unter Windows ist der Fehler nur gelesen, nicht gesehen. |
| E2 | Die vier kritischen Funde und die zwei Ursachen beim Speichern sofort in einem Thread beheben? | Ja, vor allem anderen. Es ist wenig Code und betrifft jeden Spieler. |
| E3 | Atem-Shader korrigieren? Alle Nebenfiguren werden heller, so wie gemalt. Getönte Räume (Spukhaus, Dorfplatz) können danach eine Anpassung brauchen. | Ja, und vor dem Merge der Animations-PRs, damit deren Abnahme mit richtigen Farben geschieht. |
| E4 | PR 168 erst nach Korrektur mergen (Hermes, `abfuehren`)? PR 170 ohne die drei Max-Gesten? | Ja zu beidem. Die übrigen PRs nach der Tabelle in Kapitel 4.4. |
| E5 | Max' Gesten (158 bis 160): Maßstab für die Überarbeitung | Erst den Pulli auf den Schnitt des Stands festlegen (R6-PR-401), dann Hände und Gegenstände. Ohne festen Pulli flackert jede neue Geste gegen den Stand. |
| E6 | Käsemann-Blatt: jede Max-Geste nachziehen oder das Blatt verkleinern? | Verkleinern: Stand, Gang, Reden und die Gesten, die im Comic-Kanal wirklich laufen. Den Rest sperren oder als Max ohne Maske nie abspielen. |
| E7 | Friedhof: sechs Zombies ins Bild oder den Text auf einen ändern? | Ins Bild, als Kopien der vorhandenen Figur. Der Text ist vertont und der Tanz lebt von der Gruppe. |
| E8 | Empfang: zweite Wache ins Bild oder sechs Zeilen auf Einzahl? | Zweite Wache als gespiegelte Kopie; die Zeilen sind vertont. |
| E9 | Drehbuch-Sprache im Erzähltext ändern? Mit dem Nachtrag sind es 31 Blasen im ganzen Spiel. | Ja. Die Zeilen sind unvertont, es kostet nichts. Im Abspann die Etiketten streichen, aber die drei Beschreibungen mit eigenem Witz behalten (Kapitel 6, Teil 1, Abschnitt E). |
| E10 | Welche Zeilen neu aufnehmen? | Erst die Textfehler (R6-TX-08 bis 14, erste Prüfung). Dann die 28 Zeilen der Stufe A, je Raum in einem Lauf; die meisten liegen in Welt 4 und im Finale. Die 52 Zeilen der Stufe B nur mitnehmen, wenn ihr Raum ohnehin drankommt. Alles mit Stufe C bleibt. |
| E11 | „1977 ist verziehen“: eine Reaktion von Opa ergänzen? | Ja, als unvertonte Erzählzeile nach `FI_AUFL_MAX_0295`: „Opa nimmt den Schraubenzieher vom Ohr, dreht ihn in der Hand und steckt ihn wieder zurück. Ziemlich langsam.“ (Der erste Vorschlag mit Brille und Kittel war falsch.) |
| E12 | Der Schluss: Max durch die Tür gehen lassen, Tür und Max in ein Verhältnis bringen, Lied sichtbar machen? | Ja. Braucht kein neues Bild außer einer Skala und einem Gang; es ist das letzte, was der Spieler sieht. |
| E13 | Lange Strecken im Finale (bis 362 s) mit freiem Klick teilen? | Ja, nach der Regel vom 2.12. Vorschlag in R6-FI-11: das Geständnis in Fragen teilen, dazu ein bis zwei Klicks mit Bedeutung (Luke öffnen, Kuchen anschneiden). |
| E14 | Belege (34 MB) und Kontrollpunkte (9 MB) im Repo behalten? | Ja, per Squash mergen. Wenn das Repo klein bleiben soll, Kontrollpunkte und GIFs nach `assets\max\referenzen\review-belege\`. |
| E15 | Drei Zeilen, an denen eine Pointe oder eine frühere Entscheidung hängt: `W4_SIT_MAX_0210` (Opas „kein Essen, ein Ereignis“ gegen die Schale zwei Zeilen später), `W1_BERG_GRI_0440` (Echo auf Gollos Abschied), `W2_GRAB_PIX_0200_2` (Superlativ steht allein, seit die Folgeblase fehlt) | Die ersten zwei lassen. Bei der dritten die Blase streichen oder die neue Fassung aus `notizen/hz-w2.md` nehmen. |

**E14 ist entschieden (Sebastian, 24.12.):** Bericht, Notizen, Werkzeuge und Kontrollpunkte bleiben im Repo. Die 78 GIFs und die 34 Belegbilder über 200 KB liegen auf dem PC unter `assets\max\referenzen\review-belege\2026-12-23\`. Welche Dateien das sind, steht in `belege/ausgelagert.sha256`.

## Nicht geprüft

Nichts hiervon ist als geprüft zu lesen.

- **Ton:** nichts gehört, weder Stimmen noch Musik noch Geräusche. Geprüft sind nur Dateien, Zuordnung und Verdrahtung.
- **Windows-Fassung auf dem PC,** Vollbild, andere Fenstergrößen, Controller. R6-FI-01 ist für Windows nur am Godot-Quelltext gelesen.
- **Tanz in Spieltempo:** Die Fernsteuerung trifft den Takt nicht. Wie schwer der Tanz ist, bleibt offen.
- **Englisch:** Menüs, Notizbuch, Zeitschrift, Abspann und Stichproben im Spiel, dazu alle Zeilen als Text. Kein ganzer englischer Durchlauf.
- **Ganzer Durchlauf in Tempo 1:** Gespielt wurde meist beschleunigt; Zeiten sind an den genannten Stellen in Lesetempo gemessen.
- **Ziehen mit der Maus** im Balken-Rätsel. Schnellspeichern mit F6 und F9 ist in der ersten Hälfte von Welt 4 und im Finale geprüft, in der zweiten Hälfte nur Pausemenü, Autospeicher und Kontrollpunkte.
- **Nicht gespielte Reihenfolgen:** R10 vor R6, Empfang und Kellerarchiv vor R7, Aufzug ohne R7 (nur am Code gelesen).
- **Varianten des Finales** mit Roboter und Goblin-Foto 4a nur über hergestellte Stände, nicht aus Welt 1 und 3 erspielt.
- **Animationen in der Szene:** Raumaufnahmen zeigen den Anfangsplatz der Figur, nicht jede Szene. Für 25 Animationen des Bestands und 8 von Max fehlt eine brauchbare Raumaufnahme (Liste in Kapitel 4). 67 bildgleiche PR-Fassungen sind nicht einzeln bewertet. Pfotenrutschen bei Vierbeinern bräuchte einen Film in Zeitlupe.
- **Bestand der Animationen in Welt 1 bis 3** außerhalb der PRs: nicht Teil des Auftrags.
- **Humanizer-Nachtrag:** nur am Text geprüft. Die Vorschläge sind nicht gegen die Bilder gelesen; elf behaupten ein kleines sichtbares Detail (Liste in Kapitel 6, Teil 1, Abschnitt J). Englisch nicht von einem Muttersprachler. Kosten einer Neuaufnahme nicht berechnet.
- **Von mir nicht selbst nachgestellt:** R6-W4-215 und R6-AN-305, 306 (Einschätzung des Teilprüfers, an Code und Text plausibel), die wichtigen Funde zu Sprite und PRs außer R6-PR-201, 302 und den in `notizen/nachpruefung.md` genannten Belegen, sowie alle kosmetischen Funde.
- **Pfote in drei Stufen** nicht für jeden Schritt abgerufen; der Rest ist gegen `hinweise/welt-4.json` gelesen.
- **Prüfpaket Nr. 359** und die Altfunde zu den Abspann-Fotos (57, 58, 183, 193, 474, 475) nicht nachgesehen.
