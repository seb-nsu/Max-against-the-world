# Kapitel 2: Welt 4 je Raum

Stand `main` f5429588. Gespielt mit der Fernsteuerung (echte Klicks und Tasten, kein Testmodus) in vier Läufen von zwei Prüfern je Hälfte; die kritischen und wichtigen Funde hat der Hauptprüfer danach selbst nachgestellt (Spalte „Nachgeprüft“). Belege: `belege/w4a/` (Funde 101 bis 130), `belege/w4b/` (201 bis 230), `belege/nachpruefung/`. „`verlauf.txt`“ meint das Klickprotokoll des jeweiligen Laufs; die Läufe lagen im Container und sind nicht im Repo, die entscheidenden Abläufe stehen als Text in den Notizen `notizen/w4a.md` und `notizen/w4b.md`.

**Funde in Welt 4:** 60 (2 kritisch, 26 wichtig, 32 kosmetisch). Dazu kommen die Text-Funde (Kapitel 5 und 6) und die Animationen (Kapitel 4).

**Durchspielbar:** ja, auf dem geraden Weg. R1 bis R13 sind mit echten Klicks gelöst, auch nach Neustart und von älteren Ständen aus. Der Tanz (R5b) ist nur in Zeitlupe und über Flimmers Angebot gewonnen.

## Sackgassen-Proben

### Erste Hälfte (Testbild bis Friedhof)

| Probe | Befehlsfolge (gekürzt) | Ausgang |
|---|---|---|
| Bonusrunde zu früh anfragen | frischer Start, `stand holen w4_02_nach_R2`, `klick @gerd_glueck`, `option 0010`; danach R3, R4, R11a lösen (im zweiten Versuch von Platz 8 aus), wieder `klick @gerd_glueck`, `optionen` | **Sackgasse.** Option 0010 fehlt für immer, auch nach Speichern und Neustart. Kein Splitscreen-Adapter, also kein R6 und kein R13 (R6-W4-101) |
| Beenden ohne eigenes Speichern | `stand holen w4_02_nach_R2`, Umschalten Küche, Savanne, Zeitschrift „Mitternachts-TV“ (R5a), `fs stop`, `fs start`, `knopf "1   Fortsetzen"` | **Fortschritt weg:** `GELADEN Platz 14`, Dachboden vor der Abreise. Ebenso nach Abbruch in der ersten Quizfrage (R6-W4-102) |
| Spielstand von vor einer Layout-Änderung | Stand des Reviews vom 21.11. weitergespielt bis in die Küche, `klick 600 310`; `lies R.current.get_navigation_path(Vector2(100,310), Vector2(1200,310))` | **Sackgasse für diesen Stand:** Max bleibt bei x 632 stehen, Banane, Sohn und Tür sind unerreichbar (R6-W4-104) |
| Laden bei offener Auswahl | Flimmers Angebot offen, `taste esc`, Laden Platz 5 (vor dem Rückspulen), `option "Ja"` | Kein Hänger, aber falscher Zustand: R5 gilt als gelöst, ohne zurückzuspulen (R6-W4-103) |
| Spielstand mitten im Quiz | Frage 1 offen, Pausemenü, Speichern Platz 7, später laden | Keine Sackgasse: Quiz beginnt neu, wenn Max ins Testbild geht und zurückkommt. Das sagt aber niemand (R6-W4-114) |
| Savanne vor Sitcom, Kommissar vor dem Wissen um den Besuch | `w4a_02_nach_R2`, Umschalten Savanne, Kommissar alle Fragen, Umschalten Küche | Keine Sackgasse: Kommissar bleibt in der Savanne, R3 bleibt offen und lösbar (R6-W4-115) |
| Kommissar folgt, dann anderer Sender | Kommissar ansprechen, Umschalten Glücksrad bzw. Zeitschrift „Mitternachts-TV“ | Keine Sackgasse: er bleibt, Schalter wird gelöscht |
| Kommissar als Gast, dann Werbespot-Set oder Mitternachts-TV | R3 gelöst, Zeitschrift „Dr. Werbepause“ bzw. „Mitternachts-TV“ | Keine Sackgasse: er wandert zurück (`SIT_MAX_0660`), kein Hänger |
| Friedhof zuerst, Käse und Banane danach | `w4a2_sav_vor_sitcom`, Zeitschrift „Mitternachts-TV“, Umschalten Küche, Käse und Banane nehmen, Umschalten Friedhof | Keine Sackgasse: beide verwandeln sich beim Wiederbetreten |
| Hyäne zu früh überführen | Zeitschrift oder Notizbuch auf die Hyäne vor allen Alibis | `VERH_HYA_0440`, kein Schaden |
| Falsche Antworten, Rechtsklick in Quiz und Bonusrunde | je Frage falsch geantwortet | dieselbe Frage neu, kein Verlust |
| Tanz zweimal verloren | zwei Runden ohne Treffer | Flimmers Angebot, „Ja“ löst R5b |
| Reisetasche leer gepackt | „Fertig gepackt“ ohne Wahl | geht ohne Rückfrage durch (R6-W4-129); Welt 4 bleibt lösbar (R8 laut `w4b.md` auch ohne Sonnenbrille) |
| Älterer Stand in laufender Sitzung, Rätsel von dort | R3 von Platz 1, R4 von Platz 3, R5 von Platz 6, R9 von Platz 9 | alle gelöst |

### Zweite Hälfte (Keller bis Zappmann)

Alle im Spiel, Stände siehe oben. Kein Fall, in dem etwas verloren ging oder es nicht weiterging.

| Probe | Ergebnis |
| --- | --- |
| Zappmann, Angebot: „Klingt gut.“ zweimal, „Für immer?“ | Albtraum-Zeilen, Auswahl kommt wieder; beliebig oft |
| Zappmann, Stufe 1: Stumm, Untertitel, Sendersuchlauf, Adapter, Rückspulen, Archivband, Umschalten | je eine Fehlzeile (`0520`–`0560`, `ZAP_0510`), Umschalten Ersatzzeile; Stufe bleibt |
| Stufe 2: Pause, Stumm, Untertitel, Sendersuchlauf | Fehlzeilen; Archivband statt Adapter löst die Stufe auch (Prüfpaket Nr. 398 erledigt) |
| Stufe 3: Pause, Untertitel, Sendersuchlauf, Archivband, Adapter | Fehlzeilen und Ersatzzeilen |
| Stufe 4: Pause, Stumm, Sendersuchlauf, Adapter | wie oben |
| Stufe 5: Pause, Stumm, Untertitel, Adapter, Archivband | wie oben |
| Panels falsch (Held, Käse … Lacht zuletzt) | Mini-Comic als Text, Pixels Tipp, neuer Versuch; `W4_PANEL_FEHLER = 1` |
| Einzelbilder 1, 2, 4 | je ein Gag, Pixels Tipp, neuer Versuch |
| Zahlenfeld ohne Code und ohne Band | Pixel: „Erst ins Archiv.“ (`W4_EMPF_PIX_0340`) |
| Zahlenfeld mit Code, ohne Band | dieselbe Zeile |
| Aufzug ohne R7 (Sonnenbrillen-Weg) | nur gelesen: `W4_EMPF_PIX_0350` nennt die Lichterkette (`welt_4.gd` Z. 2392) |
| Pause auf die Wache vor dem Code | Ersatzzeile, nichts verbraucht (siehe 212) |
| Stinkbombe vor Stumm | „Der Jingle …“ (`W4_WERB_MAX_0090`), Bombe bleibt |
| Stinkbombe ohne Käsemann (nach Stumm) | „Erst Held werden, dann werfen.“ (`W4_WERB_MAX_0490`), Bombe bleibt |
| Amboss auf Werbepause | Gag (`W4_WERB_NAR_0230`), Amboss bleibt |
| R10 vor R6, Käse und Banane in anderer Folge | nicht gespielt. Gesehen nur: Mit beiden im Inventar gehen beide Ketten beim ersten Betreten von Kapitolis zugleich auf, R10a löst sich dabei von selbst (Prüfpaket Nr. 396 bekannt) |
| R11a früh (Werbespot vor R9, R6, R10) | so im Klickweg bis `w4_10_nach_R9` gelaufen; beim zweiten Betreten keine Szene, kein Festhalten, siehe 206 |
| R8 vor R7 mit Sonnenbrille | geht, siehe 205 |
| Lichterkette in anderer Folge, Abschied früh | Abschied erst nach „Woher weißt du das“; Menü über Rechtsklick zu verlassen; R7 erst nach allen sechs |
| Empfang vor Lichterkette, Kellerarchiv vor R7 | nicht gespielt (Weg dorthin braucht R11); nur gelesen: Band nimmt Max erst nach Nachricht 2 (`_band_bekannt`, Z. 2408) |
| Pixel als Spielfigur (Fabrik, Werbespot-Set) | läuft, eigene Zeilen (`W4_PIXM_PIX_0170`, `0180`), leere Leiste, kann den Raum nicht verlassen (Ersatzzeile); folgt Max beim Wechsel. Siehe 209 |
| Max als Käsemann | eigenes Stand- und Laufbild mit Umhang in Fabrik und Werbespot-Set; nach Laden richtig; Pixel läuft daneben |
| Speichern im Angebot (Pausemenü, Platz 1), sofort laden | Auswahl steht wieder da, „Klingt gut.“ läuft durch |
| Speichern in Kampfstufe 4 (Pausemenü, Platz 2), nach Stufe 5 laden; nach Neustart noch einmal laden und zu Ende spielen | Stufe 4, Zappmann sitzt, Applaus-Schild aus; Kampf bis `W4_R13_GELOEST` |
| Speichern im Panel-Bildschirm | nicht möglich (F5 und Kontrollpunkt gesperrt, Esc tut nichts); „Zurück“ geht |
| Speichern in der Genre-Tür | nicht möglich, siehe 201 |
| Welt-Ende: Programm in der Ankunftsszene auf dem Dachboden beendet, Neustart, „Fortsetzen“ | lädt Platz 16: Studio nach R13, Goldene im Inventar, Zappmann sitzt. Nichts verloren, Übergang wiederholbar. Autospeicher auf dem Dachboden erst am Szenenende (rund 90 s Lesezeit, Überspringen-Knopf vorhanden). Das Muster R5-W3-22 tritt hier nicht auf |
| Ältere Stände laden und weiterspielen | `w4b_halle_vor_r7`, `w4b_keller_vor_r6`, `w4b_kap_nach_r10b`, `w4b_werb_vor_r11b/c`, `w4_06_nach_R4`: Inventar, Figuren, offene Schritte stimmten |
| Vater auf der Kiste nach Laden | sitzt, Gespräch endet (Lauf w4b-1) |
| Gespräche ohne Ende | keins gefunden: Wilma, Fledermann, Siegfried, FBI-Agent, Empfangsdame, Vater im Keller haben einen Abschied; Sicherheitsmann sagt „Mhm.“, Dr. Werbepause hat kein Gespräch |
| Zahlen als Kommazahlen | keine gesehen (Aufzug „▲7“, Speicherplatz „3:11 h“, Einkaufsliste) |
| Volle Leiste | 23 Gegenstände, Leiste blättert beim Zugriff von selbst; alles erreichbar |

## Funde je Raum

### Übergang aus Welt 3 (Zwischenspiel 3)

Packen und Abreise laufen. Wer die Wahlfächer leer lässt, kommt trotzdem durch Welt 4.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-129 | kosmetisch | Bedienung | Zwischenspiel 3, Reisetasche | „Fertig gepackt“ mit zwei leeren Wahlfächern geht ohne Rückfrage durch | `w4a-1/verlauf.txt` | Eine Rückfrage von Pixel („Zwei Fächer leer. Absicht?“) | nein (Beleg des Teilprüfers) |

### testbild

R1 ist lösbar, Größen stimmen (Max 139 bis 155 px, Tür 152, Flimmer 43, Pixel 51). Die Ankunft läuft 2 min 45 s ohne Eingabe. Animationen: Flimmer ist die beste Nebenfigur der Welt; das Einrasten der Balken hat kein Bild (R6-FA-17).

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-124 | kosmetisch | Bedienung | testbild, Balken-Minispiel; `game/oberflaeche/minispiel_balken.gd` | „Fertig“ mit falscher Folge schließt das Minispiel und verwirft die Anordnung. Die deutsche Hilfezeile läuft rechts aus dem Fenster (englisch passt sie). Die Graustufen ergeben eine andere Reihenfolge als die sortierten Farbbalken im Raum (Lila/Grün und Blau/Rot vertauscht) | `testbild_minispiel_hilfezeile_laeuft_aus_dem_fenster.png` | Anordnung behalten und offen bleiben; Zeile umbrechen; Farben oder Grauwerte angleichen | nein (Beleg des Teilprüfers) |

### rauschen

Stimmig (Pixel 57 px, Flimmer 51, Türen 195). Als Pixel spielbar, Speichern und Laden halten.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-120 | kosmetisch | Animation | rauschen; `welt_4.gd` Z. 931 | Kommt Pixel aus dem Testbild ins Rauschen, steht Flimmer dort als flache Scheibe (letztes Bild von `ploppen_weg`). Nach einem Neustart ist er normal | `rauschen_flimmer_als_scheibe.png` | Beim Betreten des Rauschens Flimmers Ruhe-Animation setzen | nein (Beleg des Teilprüfers) |

### gluecksrad

Quiz (R2) und Bonusrunde (R9) sind lösbar, falsche Antworten kosten nichts. Hier liegt die eine Sackgasse der Welt (R6-W4-101). Größen stimmig, die Figuren sind rund ein Fünftel größer als in der Küche (Max 174 px, Gerd 189, Experte 184), das passt zur Bühne.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-101 | **kritisch** | Durchspielbarkeit | gluecksrad, Gespräch Gerd; `game/skripte/welt_4.gd` Z. 1613–1616; `game/skripte/objekte/cq_dialog.gd` Z. 51–66; `docs/skript/welt-4.md` Z. 677 | **Die Bonusrunde geht mit einem Klick für immer verloren.** „Ich bin bereit für die Bonusrunde“ steht schon direkt nach dem Quiz im Gespräch. Wer die Zeile wählt, bevor R3, R4 und R11a gelöst sind, wird abgewiesen (`BONU_GER_0260`); danach ist die Zeile weg, weil gewählte Optionen ohne „bleibt“ verschwinden. Später sagt Gerd nur „Ich habe keine Fragen mehr übrig!“, Rad, Pult und Podest tun nichts, die Pfote nennt nur die Antworten. Ohne R9 kein Splitscreen-Adapter, ohne ihn weder Genre-Tür noch Kampf. Bleibt nach Speichern und Neustart. Am 21.11. stand hier „Option immer sichtbar, keine Sackgasse“ | `R9_bonusrunde_option_verschwindet.txt` (drei Abläufe mit `lies`-Werten) | Option auf „bleibt“ stellen oder im Abweis-Zweig wieder freigeben; besser erst zeigen, wenn die Voraussetzungen da sind, und vorher eine eigene Zeile „Was brauche ich für die Bonusrunde?“ | bestätigt |
| R6-W4-110 | wichtig | Bedienung | gluecksrad, Quiz (R2) und Bonusrunde (R9); `welt_4.gd` Z. 1510–1546 | **Die Auswahl zeigt nur „Antwort A / B / C“.** Frage und Antworten stehen nur in Gerds Sprechblase davor; sobald die Auswahl da ist, sind sie weg. Wer die Blase wegklickt, muss raten oder falsch antworten, um die Frage noch einmal zu hören. Englisch ebenso | `gluecksrad_quiz_auswahl_ohne_frage.png` | Antworttext in die Auswahl schreiben („A: Gerhard“) und die Frage darüber stehen lassen | bestätigt |
| R6-W4-113 | wichtig | Hinweise | gluecksrad direkt nach R2; `game/skripte/zustand.gd` Z. 174; `HINT_PIX_0190`, `0200` | **Der erste Hinweis nach dem Quiz redet von einem Geier.** Offen ist laut Spiel nur R4d, weil alle anderen Schritte in nie betretenen Sendern liegen. Die Pfote sagt „Der Geier war live im Werbeblock …“ und „frag Gerd, wer um Viertel nach acht in seinem Studio stand“; Max kennt keinen Geier, und Gerd hat die Frage noch nicht. Gleiche Ursache wie R6-W4-204 (`w4b.md`); R5-W4-06 damit nur teilweise erledigt | `w4a-1/verlauf.txt` (Pfote nach R2); `w4a-2`: „Offene Rätselschritte: R4d“ | Nach R2 einen Wegweiser geben („Du hast eine Fernbedienung. Schalte um.“); R4d erst öffnen, wenn die Savanne betreten ist | bestätigt |
| R6-W4-114 | kosmetisch | Speichern und Laden | gluecksrad; `welt_4.gd` Z. 974–978 | Wer mitten im Quiz speichert und später lädt, steht ohne Quiz im Studio. Gerd plaudert nur, die Pfote nennt die Antworten, aber nicht, dass das Quiz erst nach einem Gang ins Testbild und zurück wieder beginnt | `w4a-2/verlauf.txt` (Platz 7) | Quiz auch beim Ansprechen von Gerd starten, solange R2 offen ist | nein (Beleg des Teilprüfers) |
| R6-W4-116 | kosmetisch | Logik | gluecksrad, Bonusrunde Frage 1; `welt_4.gd` Z. 83, 1489 | Die beiden falschen Antworten sind vertauscht: „A: Lasagne“ bekommt „Die Folge fiel nie aus!“, „C: fiel aus“ bekommt „Lasagne? Das hätte die Hyäne auch gesagt!“. Deutsch und englisch nachgestellt. Frage 3 stimmt | `w4a-2/verlauf.txt` (`BONU_GER_0070` nach „Antwort A“) | Zuordnung in der Tabelle der falschen Antworten drehen | nein (Beleg des Teilprüfers) |
| R6-W4-118 | kosmetisch | Positionierung | gluecksrad; `tools/layout/welt-4.yaml` Z. 85, 89 | Gerd steht mit Beinen und Schuhen vor seinem Pult, das zum Hintergrund gehört; es sieht aus, als stünde er im Pult. Pixel sitzt halb darin | `gluecksrad_gerd_steht_vor_dem_pult.png` | Pult als eigene Ebene vor Gerd legen oder Gerd neben das Pult stellen | nein (Beleg des Teilprüfers) |

### sitcom_kueche

Familie und Möbel passen (Max 141 bis 148 px, Vater 149, Mutter 147, Sohn 146, Tür 195, Theke 83). R3 löst sich weiter fast von selbst. Zwei Einbaufehler: der Kommissar als Gast und der verdeckte Käse.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-106 | wichtig | Positionierung | sitcom_kueche, Kommissar als Gast; `welt_4.gd` Z. 1651 (`k.position`); `tools/layout/welt-4.yaml` Z. 128 | **Der Kommissar steht in der Küche genau vor dem Vater.** Er behält seinen Savannen-Platz (700,326) statt der Marke (330,306), steht damit unter dem Laufbereich an der Bühnenkante und verdeckt den Vater fast ganz. Ein Klick auf den Kommissar trifft meist den Vater; beim Ansprechen stehen Max, Vater und Kommissar übereinander. Auch nach Laden | `kueche_kommissar_steht_vor_dem_vater.png`, `kueche_gast_dreifach.png` | Beim Besuch auf die Marke aus dem Layout stellen | bestätigt |
| R6-W4-107 | wichtig | Klickflächen | sitcom_kueche; `tools/layout/welt-4.yaml` Z. 141 | **Der Fondue-Käse ist nicht zu sehen.** Die Klickfläche (15 × 12 px) liegt hinter Hand und Dose des Vaters. Der sichtbare Fondue-Topf daneben antwortet „Funktioniert nicht.“ Der Käse wird für R10a gebraucht | `kueche_fondue_kaese_verdeckt_hinter_vater.png` | Käse sichtbar auf die Theke legen oder den Topf zur Klickfläche machen | bestätigt |
| R6-W4-117 | kosmetisch | Animation | sitcom_kueche, Besuch-Szene; `welt_4.gd` Z. 836–857 | Nach Esc in der Besuch-Szene hält der Vater die zersprungene Dose weiter in der Hand (bis zum nächsten Laden). Die Scherben liegen außerdem 250 bis 350 px links von ihm vor dem Kühlschrank | `kueche_vater_haelt_dose_nach_esc_links_ohne_esc_rechts.png` | `_vater_ohne_dose` auch nach dem Überspringen aufrufen; Scherben zum Vater legen | nein (Beleg des Teilprüfers) |

### savanne

Das größte Rätsel der Welt (R4a bis R4d) ist fair und in jeder Reihenfolge lösbar, die Kamera folgt den Sprechern. Links stimmen die Größen (Gepard 85 px, Hyäne 95, Löwe 90 × 111), die Flamingos sind mit 59 px klein (R6-AN-104), das Nashorn rechts ist deutlich zu klein. Die Überführung, der Höhepunkt des Raums, spielt zur Hälfte außerhalb des Bildes.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-108 | wichtig | Animation, Kamera | savanne, Überführung; `welt_4.gd` Z. 1783–1826 | **Die Abführung der Hyäne spielt außerhalb des Bildes.** Nach `VERH_ERZ_0405` bleibt die Kamera rechts beim Erzähler; rund 14 s sieht man nur Nashorn und Erzähler, während der Kommissar links die Hyäne abführt. Die Taste Rückspulen übergibt er an Max, der 525 px außerhalb steht | `savanne_abfuehrung_der_hyaene_ausserhalb_des_bildes.png` (Bildfolge alle 2 s, Lesetempo) | Kamera vor dem Abgang zurück zur Hyäne schwenken und bei Max lassen | bestätigt |
| R6-W4-111 | wichtig | Klickflächen | savanne; `tools/layout/welt-4.yaml` Z. 168, 172 | **Löwe und Nashorn haben nur schmale Säulen als Klickfläche.** Löwe 35 px breit bei einem liegenden Tier von 113 px, Nashorn 39 px bei 155 px. Klick auf Kopf oder Hinterteil: nichts; Klick in die Luft über dem Nashorn: Nashorn | `savanne_klickflaechen_loewe_nashorn.png` | Fläche an den Umriss der Figur anpassen | bestätigt |
| R6-W4-112 | wichtig | Grafik, Größen | savanne; `game/daten/figuren_stand.json` (Nashorn Skala 0,79) | **Das Nashorn ist zu klein.** Rücken auf 91 px, Max daneben 159 px: es reicht ihm bis zur Hüfte und ist so lang, wie Max hoch ist. Aus der Nähe wirkt es wie ein Pony | `savanne_ganze_breite_alle_figuren.png` | Auf etwa das 1,5-Fache vergrößern (Schulter knapp unter Max' Schulter) oder weiter nach hinten stellen | bestätigt |
| R6-W4-115 | kosmetisch | Rätsel, Rückmeldung | savanne, sitcom_kueche; `welt_4.gd` Z. 328, 1125–1131 | Die Kommissar-Regel bleibt unsichtbar. Er sagt „Außer, eine Spur führt hinein. Dann muss ich.“, kommt aber ohne `W4_BESUCH_BEKANNT` nicht mit, und keine Zeile sagt warum. Umgekehrt löst sich R3 beim nächsten Umschalten in die Küche von selbst, wenn Max ihn irgendwann vorher angesprochen hat (R5-W4-01 und Prüffund 394 weiterhin offen) | `w4a-2/verlauf.txt` (Stand `w4a2_sav_vor_sitcom`) | Eine Zeile beim Umschalten („Ohne Spur keine Sitcom.“) oder eine eigene Option „Kommen Sie mit in die Küche“ | nein (Beleg des Teilprüfers) |
| R6-W4-125 | kosmetisch | Klickflächen | savanne, Drehbuch; `tools/layout/welt-4.yaml` Z. 186 | Die Klickfläche „Drehbuch“ ist ein kleines weißes Blatt am Boden; Max beschreibt das dicke Buch unter dem Arm des Erzählers, das zur Figur gehört und dort bleibt (Animationsfund 1229 weiterhin offen) | `savanne_drehbuch_vorher_blatt_am_boden.png`, `savanne_drehbuch_nachher_buch_bleibt_im_arm.png` | Klickfläche auf das Buch legen | nein (Beleg des Teilprüfers) |
| R6-W4-126 | kosmetisch | Positionierung | savanne, linker Rand | Bodenklick am linken Bildrand führt Max auf x 3; er steht halb außerhalb des Bildes | `savanne_max_halb_aus_dem_bild.png` | Lauffläche links um 25 px kürzen | nein (Beleg des Teilprüfers) |

### friedhof

R5a und R5b sind lösbar, das Rückspulen ist zu sehen (der Zombie sinkt ins Grab und steht wieder auf). Größen stimmig (Max 151 px, Zombie 145, Grabsteine rund 60). Der Tanz ist nur über Flimmers Angebot gewonnen; ob er in Spieltempo zu schaffen ist, ist nicht beurteilt.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-105 | wichtig | Bedienung | friedhof, Tanz; `game/oberflaeche/minispiel_tanz.gd` Z. 91–97, 135–140, 172–181 | **Der Knopf „Ohne Rhythmus spielen“ tut nichts.** Ein Klick darauf zählt als Tanzschritt („✗ Im Takt“), die Runde läuft weiter. `_input` fängt jeden Linksklick ab, bevor der Knopf ihn bekommt. Der Knopf ist die Umsetzung von Prüffund 395 | `friedhof_tanz_knopf_ohne_rhythmus_zaehlt_als_schritt.png` | Klicks auf den Knopf in `_input` ausnehmen oder den Knopf vor der Runde anbieten | bestätigt |
| R6-W4-109 | wichtig | Text gegen Bild, Animation | friedhof; `W4_FRIE_NAR_0040_2`, `FRIE_MAX_0100`, `0210`, `FRIE_PIX_0270` | **Im Raum steht ein Zombie, der Text spricht von sechs, die den Weg versperren.** Das Tor ist frei zu sehen. Nach dem Sieg („liegen übereinander wie ein Haufen Wäsche“) steht der eine Zombie unverändert in Tanzpose. Sechs Zombies gibt es nur im Minispiel. Das Rückspulen selbst ist zu sehen (er sinkt ins Grab und steht wieder auf), anders als in der Rohnotiz vermerkt | `friedhof_raum_ein_zombie_minispiel_sechs.png`, `friedhof_ein_zombie_vor_und_nach_R5.png`, `friedhof_rueckspulen_zombie_sinkt_ins_grab_und_steht_auf.png` | Sechs Zombies auf die Fläche stellen (das Blatt ist da) und nach dem Sieg liegen lassen oder ausblenden | bestätigt |

### spukhaus_keller

Ankunft, Tür, Fernseher und Kassetten haben eigene Zeilen, die Pfote passt in allen drei Stufen. Der Geist ist mit 60 px klein gegen Max (141). Die Bild-in-Bild-Szene der Genre-Tür ist die härteste Stelle der zweiten Hälfte: Wer die Lösung nicht findet, kommt nicht mehr heraus.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-201 | wichtig | Bedienung | spukhaus_keller, Bild-in-Bild der Genre-Tür (R6) | **Aus der Bild-in-Bild-Szene kommt man nur durch Lösen heraus.** Esc, Rechtsklick, Klicks neben die Tür, Pfote, F5 und F9 tun nichts; das Pausemenü öffnet sich nicht, also auch kein Speichern, kein Hauptmenü. Im Bild steht kein Knopf, kein Text, keine Pfote. Wer nicht darauf kommt, die Küchentür nach rechts zu schieben, sitzt fest und muss das Programm schließen. | `genre_tuer_ohne_ausstieg.png`; `verlauf.txt` Block „ueberlagerung:genre_tuer“ (rklick 320 200, klick 500 300, taste esc, pfote: Lage unverändert) | Knopf „Zurück“ und Esc wie im Panel-Bildschirm; Pfote in der Szene zulassen (R6 Stufe 3 passt wörtlich); eine Zeile „Tür anklicken, dann drüben ablegen“. | bestätigt |
| R6-W4-202 | wichtig | Klickflächen | spukhaus_keller nach R6; `tools/layout/welt-4.yaml` Z. 256 | **Der Hotspot „Ketten“ liegt auf der offenen Tür zur Halle.** Fläche 25–100 × 135–205, der Ausgang ist 25–105 × 30–210. Ein Klick auf die untere Türhälfte sagt „Die Ketten gehen nicht ab …“ (`W4_KELL_MAX_0200`), obwohl die Tür offen und ohne Ketten gemalt ist. Der Ausgang gewinnt nur an 16 von 36 Probestellen. | `keller_tuer_offen_ketten_hotspot.png`, `keller_nach_r6_hotspots_shift.png` | Hotspot „Ketten“ nach R6 ausblenden (wie „Geister“ in `_figuren_anwenden`). | bestätigt |
| R6-W4-203 | wichtig | Rätsel, Fairness | spukhaus_keller nach R6; `welt-4.yaml` Z. 259; `W4_KELL_VAT_0330`, `W4_HINT_PIX_0400` | **Die Taste Stumm ist kaum zu finden und wird nicht angekündigt.** Sie ist ein dunkler Punkt von 10 × 10 px auf dunklem Boden. Die Szene nach der Genre-Tür endet mit „Ich warte hier, bis jemand lacht.“; keine Zeile sagt, dass die Geister etwas verlieren. Wer den Keller ohne sie verlässt, hört von der Pfote in allen drei Stufen „Drück Stumm auf den Countdown“ (`0400`, `0410`, `0640`), nie, wo die Taste liegt. | `keller_taste_stumm_10px.png` | Eine Erzählerzeile am Szenenende („Etwas klimpert auf den Boden.“), Prop größer und heller, und die Pfote auf die liegende Taste zeigen lassen, solange sie fehlt (laut `hinweise/welt-4.json` hängt R11b an `taste_stumm`; im Spiel kamen die drei Stufen trotzdem ohne die Taste). | Größe bestätigt (10 × 10 px); Auffindbarkeit nicht neu gespielt |
| R6-W4-226 | kosmetisch | Text gegen Bild | spukhaus_keller vor R6; `W4_KELL_MAX_0170`, `0380` | „Drei Laken“ bei einem sichtbaren Geist; „Das Laken bleibt am Sessel“ für ein Laken am Boden; der Geist ist 60 px hoch (Max 141). | `keller_nach_r6_hotspots_shift.png` (Lage des Lakens) | Texte an das Bild anpassen. | nein (Beleg des Teilprüfers) |

### spukhaus_halle

Stimmig (Max 157 px, Agent 167, Tür 180). Die Lichterkette mit Opas Nachrichten trägt, der Agent hat drei Fragen und einen Abschied. Der alte Fund W4-K1 (Notizbuch nicht in die Hand nehmbar) ist behoben.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-205 | wichtig | Hinweise | spukhaus_halle; `zustand.gd` Z. 181–186, `hinweise/welt-4.json` R8 (`offen_wenn_eins_von: R7, sonnenbrille`) | **Nach R8 über die Sonnenbrille verschwindet R7 aus Pfote und Notizbuch, obwohl R7 Pflicht bleibt.** Mit Stand `w4b_halle_vor_r7`: Sonnenbrille auf den Agenten, danach nennt das Spiel als offen nur noch R11b; im Notizbuch fehlt „Mit Opa über die Lichterkette reden“. R7 braucht man aber für Archivband, Aufzug und R13. Auffangen tut es nur Pixels Zeile am Zahlenfeld (`W4_EMPF_PIX_0350`, nur gelesen, `welt_4.gd` Z. 2392). | `verlauf.txt` (Offene Rätselschritte vor und nach `W4_HALL_AGE_0470`) | R7 von der Regel „anderer Weg gelöst“ ausnehmen. | bestätigt |
| R6-W4-216 | kosmetisch | Text, Hinweise | Notizbuch; `W4_HALL_MAX_0420`, `W4_HINT_PIX_0550` | Max sagt „ich hab sogar mitgeschrieben“, die Pfote nennt „die Seite mit Opas Nachrichten“ und „Zieh das Notizbuch“. Im Notizbuch gibt es nach R7 nur „Ziele“, „Regeln und Passwort-Teile“ und „Pixels Einkaufsliste“; Opas Nachrichten, „VORHEIZEN“ und der Code 1988 stehen nirgends. Bedient wird über den Knopf „Zeigen“, nicht durch Ziehen. Vor R7 gibt das gezeigte Notizbuch am Agenten eine Ersatzzeile (`SYS_ERS_MAX_0050`). | `notizbuch_nach_r7_drei_seiten.png` | Seite „Opas Nachrichten“ ergänzen oder Hinweis und Zeile anpassen; vor R7 eine eigene Zeile. | nein (Beleg des Teilprüfers) |
| R6-W4-221 | kosmetisch | Grafik, Lesbarkeit | spukhaus_halle, R7 | Während Opa „schreibt“, erscheint über der gemalten Kette eine zweite Reihe Glühbirnen, links angeschnitten; Opas gelber Text liegt genau darauf. | `halle_lichterkette_doppelt_text.png` | Blink-Ebene auf die gemalte Kette legen, Text darüber oder darunter setzen. | nein (Beleg des Teilprüfers) |

### kapitolis

Ankunft mit Amboss läuft, R10a löst sich beim Betreten, R10b über das Laken. Super-Siegfried ist mit 195 px sehr groß gegen Max (173), als Hüne gezeichnet; sonst stimmig.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-210 | wichtig | Rätsel, Fairness | kapitolis, R10b; `W4_HINT_PIX_0590` | **Bettlaken auf die Katze im Raum gibt eine Ersatzzeile.** Die Pfote sagt „Hol dir … das Bettlaken und zieh mich drauf“. Laken in der Hand, Klick auf Pixel im Raum: „Das wäre eine Folge, die sich niemand zweimal anguckt.“ (`SYS_ERS_MAX_0220`). Es geht nur über Pixels Feld in der Leiste. | `verlauf.txt` (`klick inv:bettlaken`, `klick @pixel`) | Dieselbe Regel für die Figur Pixel im Raum. | bestätigt |
| R6-W4-218 | kosmetisch | Positionierung | kapitolis | Zum Gespräch mit dem Fledermann läuft Max nach (350,218), an das hintere Straßenende, und steht dort mit Skala 0,76 mitten vor dem hängenden Fledermann. | `kapitolis_max_bei_fledermann.png` | Gehpunkt unter die Laterne (etwa 330,300). | nein (Beleg des Teilprüfers) |
| R6-W4-220 | kosmetisch | Logik | kapitolis, fondue_fabrik; `welt_4.gd` Z. 619–637 | Vor R10 stehen die drei Helden in Kapitolis und zugleich in der Fabrik nebenan; man lässt sie zurück und trifft sie zehn Schritte weiter wieder. | `kapitolis_ankunft_groessen.png`, `fabrik_vor_r10_gedraenge.png` | Fabrik vor R10 ohne Helden, oder sie laufen sichtbar mit. | nein (Beleg des Teilprüfers) |

### fondue_fabrik

Die Fabrik-Schleife ist bewegt (Deckel klappt, Käse spritzt). Vier Figuren stehen auf 80 px, die roten Türen links sind mit rund 110 px niedriger als die Figuren davor (157 bis 179).

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-209 | wichtig | Klickflächen | fondue_fabrik; `welt-4.yaml` Z. 358 | **Der unsichtbare Hotspot „Einzelbild 1“ (4–30 × 20–46) liegt über Max' Porträt.** Ist Pixel die Spielfigur, trifft ein Klick mitten auf Max' Porträt den Hotspot: Pixel läuft an den linken Rand und sagt eine Ersatzzeile, die Figur wechselt nicht. Nur der rechte und untere Rand des Porträts schaltet um. Mit dem Zeiger darüber steht „Einzelbild 1“ unter dem Porträt. | `fabrik_portraet_von_einzelbild1_ueberdeckt.png` | Die vier Einzelbild-Hotspots entfernen oder aus der Kopfleiste herausnehmen (siehe auch 225, 227). | bestätigt (Lage der Fläche) |
| R6-W4-219 | kosmetisch | Positionierung, Größen | fondue_fabrik | Max kommt bei (600,300) auf dem Fabrikarbeiter (598,300) an; Wilma, Pixel, Arbeiter und Max stehen auf 80 px. Der Hebel liegt hinter Wilma (gewinnt 15 von 36). Die roten Türen links sind rund 110 px hoch, die Figuren davor 157 bis 179 px. | `fabrik_ankunft_max_auf_fabrikarbeiter.png`, `fabrik_vor_r10_gedraenge.png`, `fabrik_groessen_kaesemann.png` | Ankunft bei etwa 560; Helden weiter nach links (R5-W4-15 weiterhin). | nein (Beleg des Teilprüfers) |
| R6-W4-227 | kosmetisch | Bedienung | fondue_fabrik, R10c | Die Auswahl nach Rückspulen ist eine Textliste „Einzelbild 1“ bis „4“ ohne Bilder und ohne „Zurück“. Welches Bild welche Nummer hat, erfährt man nur über die unsichtbaren Hotspots am linken Rand oder durch Probieren. Pixels Tipp „Such das Bild, auf dem der Bottich offen ist“ hilft bei Nummern nicht. | `fabrik_einzelbild_auswahl_ohne_bilder.png` | Optionen benennen („Bild 3: Bottich klappt auf“) oder vier kleine Bilder zeigen. | nein (Beleg des Teilprüfers) |

### werbespot_set

R11b bis R11d sind lösbar; der Panel-Bildschirm selbst ist klar bedienbar. Drei Dinge passen nicht zum Text: Es gibt keinen Countdown im Bild, Fledermann steht in der Luft, die Taste liegt nicht unter den Panels. Der Regiestuhl ist so hoch wie Max (R6-GR-03).

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-206 | wichtig | Grafik, Rätsel | werbespot_set; `welt-4.yaml` Z. 406; `W4_WERB_MAX_0040`, `W4_WERB_NAR_0100_2`, `W4_HINT_PIX_0410`, `0640` | **Den Countdown gibt es im Bild nicht.** Der Hotspot „Autoplay-Countdown“ liegt oben rechts über Palme und dunkler Wand; dort ist weder Zahl noch Ring. Texte und Pfote sagen „Drück Stumm auf den Countdown“, „Der Ring verliert seine Farbe, die Zahl bleibt bei 2 stehen“, „Wenn die Zahl grau wird“. Dazu: Max sagt „Ich kann mich nicht bewegen“ und nach Stumm „ich kann mich wieder bewegen“, läuft aber vorher frei durch das ganze Set. | `werbespot_kein_countdown_zu_sehen.png` | Countdown-Ring als Ambiente-Bild mit zwei Zuständen einbauen; solange R11b offen ist, Laufklicks mit einer Zeile abfangen oder die Zeilen ändern. | bestätigt |
| R6-W4-207 | wichtig | Positionierung | werbespot_set; `welt_4.gd` Z. 611–660 (`_figuren_anwenden`), `welt-4.yaml` Z. 388–392 | **Fledermann steht aufrecht mitten in der Luft vor der Regenbogenwand.** Die drei Helden stehen im Werbespot-Set auf ihren Kapitolis-Plätzen (170,320), (354,160), (470,320) statt auf den Plätzen des Layouts (Fledermann laut Layout [920,330]). Fledermann hat hier das Standbild, die Füße bei y 160, der Kopf unter der Inventarleiste. So in zwei Zuständen gesehen (vor R11b, nach R11). | `werbespot_fledermann_schwebt.png`, `werbespot_fledermann_schwebt_nach_r11.png` | Marker des Raums auch anwenden, wenn die Figur schon einen Platz aus einem anderen Raum trägt. | bestätigt |
| R6-W4-208 | wichtig | Klickflächen | werbespot_set, R11d; `welt-4.yaml` Z. 395–399 | **Der Sortierbildschirm öffnet sich nur über einen 2 bis 4 px breiten Rand.** Die vier Einzel-Hotspots „Panel …“ decken „Comic-Panels“ fast ganz zu (7 von 36 Probestellen). Ein Linksklick auf ein Panel gibt eine Ersatzzeile („Das lade ich lieber nicht herunter.“, `SYS_ERS_MAX_0100`), obwohl Wilma gerade sagt „Da liegen die Panels. Wer sie richtig legt …“. Keine Pfotenstufe sagt, wo man klickt. | `verlauf.txt` („gewinnt an 7 von 36 Probestellen“, `klick @panel_explosion`) | Linksklick auf jedes Panel öffnet den Bildschirm; Ansehen bleibt die Einzelzeile. | bestätigt |
| R6-W4-222 | kosmetisch | Text gegen Bild | werbespot_set; `welt-4.yaml` Z. 408; `W4_WERB_NAR_0200_3`, `W4_WERB_MAX_0500` | Die Taste Sendersuchlauf liegt als 10-px-Punkt auf dem Podest, rund 100 px links der Panels. Text: „rutscht unter die Comic-Panels“, „Die Taste liegt unter den Panels“. Nach R11d sagt die Pfote „Nichts mehr offen“, obwohl die Taste noch liegt. | `werbespot_taste_auf_podest_statt_unter_panels.png` | Prop an die Panels legen, größer zeichnen. | nein (Beleg des Teilprüfers) |

### empfang

Die Kette am Aufzug (Untertitel, Band, Code, Pause) fängt jede Reihenfolge mit einer Zeile ab. Größen stimmig (Max 142 px, Wache 153, Dame sitzend 138). Im Bild steht eine Wache, die Texte sprechen von zweien; beim Atmen geht eine helle Naht durch ihr Sakko (R6-AN-304).

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-211 | wichtig | Text gegen Bild | empfang; `W4_EMPF_MAX_0090`, `W4_EMPF_MAX_0190`, `W4_EMPF_NAR_0200`, `W4_HINT_PIX_0470_2`, `0480_2`, `0690` | **Im Bild steht ein Sicherheitsmann, alle Texte sprechen von zweien.** „Wer sind die zwei Herren?“, „Zwei Schränke mit Ohrstöpseln“, „Beide Sicherheitsleute frieren mitten im Schritt ein. Max geht zwischen ihnen hindurch.“ Bei Pause bewegt sich nichts, Max bleibt bei (923,306) stehen. | `empfang_vor_r12_ein_sicherheitsmann.png` | Zweite Wache aufstellen (der Grafikplan sagt „zweimal verwenden“) oder die sieben Zeilen auf Einzahl stellen. | bestätigt |
| R6-W4-212 | wichtig | Positionierung, Rückmeldung | empfang; `welt-4.yaml` (Ausgang Studio gehe [860,300], Sicherheitsmann [860,306]) | **Max verschwindet hinter der Wache, und der Aufzug antwortet mit Ersatzzeilen.** Aus dem Studio zurück steht Max bei (860,300) vollständig hinter dem Sicherheitsmann. Vor R12 läuft Max beim Klick auf die Aufzugtür an dieselbe Stelle und sagt eine Ersatzzeile (`SYS_ERS_MAX_0220`, nach dem Code `0070`). Pause auf die Wache vor dem Code: „Nicht mal mit Cheatcode.“ (`SYS_ERS_MAX_0160`), obwohl die Pfote Stufe 1 genau das nahelegt („Die Wachen stehen im Weg. Du hast eine Taste, die Dinge anhält.“). | `empfang_max_hinter_wache_verdeckt.png` | Gehpunkt neben die Wache; eigene Zeilen für Aufzug („Da steht einer davor.“) und für Pause vor dem Code. | bestätigt |

### kellerarchiv

Kein Fund. Das Band liegt als großer Prop gut sichtbar und verschwindet beim Nehmen. Max 145 px, Tür 150.

### zappmanns_studio

Der Kampf (R13) verzeiht alles: jede falsche Taste hat eine Antwort, Speichern und Laden mitten im Kampf stimmt. Applaus-Schild und Quotenanzeige reagieren sichtbar. Im entscheidenden Moment verdeckt Max den sitzenden Zappmann, und das Ende der Welt hängt an einem Schritt, den nichts ankündigt.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-213 | wichtig | Positionierung | zappmanns_studio, R13 ab Stufe 2; `welt_4.gd` Z. 305, 812 | **Im Kampf verdeckt Max den sitzenden Zappmann.** Ab dem Archivband sitzt Zappmann bei (365,288) auf dem Sofa. Jeder Klick auf ihn schickt Max nach (365,294), also genau davor; der Wettkandidat bei (290,280) überlappt von links. Drei Figuren auf 90 px, vom Gegner sieht man im entscheidenden Moment („Und jetzt sitze ich hier allein.“) fast nichts. Nach dem Sieg bleibt es so (Prüfpaket Nr. 39 **weiterhin offen**). | `studio_kampf_max_verdeckt_sitzenden_zappmann.png`, `studio_max_steht_auf_zappmann.png` | Gehpunkt für Zappmann im Sitzen rechts neben das Sofa (etwa 440,306); Wettkandidat an die linke Sofakante. | bestätigt |
| R6-W4-214 | wichtig | Rätsel, Führung | zappmanns_studio nach R13; `welt_4.gd` Z. 2648; `W4_STUD_MAX_0460` | **Das Welt-Ende hängt an einem Schritt, den nichts ankündigt, und die Zeile sagt das Gegenteil.** Nach dem Sieg sagen Pfote („Nichts mehr offen“), Notizbuch („Gerade ist nichts offen.“) und Zappmann (Ersatzzeile) nichts. Weiter geht es nur, wenn man die Goldene Fernbedienung in der Leiste benutzt. Max sagt dann „Ich drück sie auch nicht. Noch nicht.“, und sofort beginnt der Übergang (rund 8 s in Tempo 1), ohne Rückfrage. Opas Nachricht aus R7 („FERNBEDIENUNG HOLEN. DANN WERBEBLOCK.“) ist der einzige Fingerzeig. | `verlauf.txt` (Lauf w4b-1 und w4b-2, `W4_STUD_MAX_0460` → `FINALE = true`) | Zeile ändern („Opa würde sagen: Nicht drücken. Opa ist nicht hier.“), Zappmann oder Pixel nach dem Sieg eine Zeile zum Heimweg geben, Notizbuch-Ziel „Mit der Goldenen nach Hause“. | bestätigt |
| R6-W4-217 | kosmetisch | Text | zappmanns_studio; `W4_STUD_NAR_0130` | Regieanweisung als Erzählertext: „Schnitt. Max steht wieder im Studio, Zappmann lächelt. Die Optionen erscheinen erneut.“ | `verlauf.txt` | Letzten Satz streichen. | nein (Beleg des Teilprüfers) |
| R6-W4-229 | kosmetisch | Logik | zappmanns_studio | Mitten im Kampf („LIVE! Ohne Pause, ohne Ende!“) kann Max durch die Tür in den Empfang gehen und von dort überallhin zappen; beim Zurückkommen steht Zappmann wortlos da. Der Kampfstand bleibt richtig. | `verlauf.txt` (`W4_KAMPF = 1`, `RAUM empfang`) | Tür im Kampf mit einer Zeile sperren oder Zappmann beim Wiedereintritt eine Zeile geben. | nein (Beleg des Teilprüfers) |

### Ganze Welt und mehrere Räume

Speichern, Hinweise, Bedienung und Sammelfunde, die keinen einzelnen Raum treffen.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-W4-102 | **kritisch** | Speichern | ganze Welt 4; `welt_4.gd` Z. 1144 (Umschalten), 1227, 1248 (Rauschen), 1469 (Ende R1); `game/skripte/objekte/cq_raum.gd` Z. 319–322; `docs/05-spielsysteme.md` Z. 342 | **Kein Autospeicher beim Umschalten und beim Betreten von Welt 4.** Der Autospeicher hängt an `Spiel.herkunft_raum`; Umschalten, Zeitschrift, das Ende von R1 und die Ankunft aus dem Zwischenspiel leeren den Wert. Im ganzen ersten Lauf (Testbild bis Bonusrunde) schrieb das Spiel nur zweimal von selbst, beide Male an der Tür Glücksrad → Testbild. Wer nicht selbst speichert und das Fenster schließt, verliert alles seit dem Packen auf dem Dachboden, im ungünstigen Fall R1 bis R5. Der Hinweis im Pausemenü („ungespeicherter Fortschritt“) warnt nur beim Weg über „Hauptmenü“. Die Doku verspricht „bei jedem Raumwechsel und zu Beginn jeder Welt“ | `autospeicher_fehlt_beim_umschalten.txt` | Nach jedem Senderwechsel und nach jedem gelösten Rätselschritt autospeichern, sobald das Spiel frei ist; ebenso bei der Ankunft im Testbild | bestätigt |
| R6-W4-103 | wichtig | Speichern und Laden | alle Auswahlen außerhalb eines Gesprächs (Quiz R2, Flimmers Angebot, Senderliste, Zeitschrift); `game/skripte/spielstand.gd` Z. 62–69; `game/skripte/spiel.gd` Z. 184, 206–209 | **Laden bei offener Auswahl lässt die alte Szene im geladenen Stand weiterlaufen.** Die Auswahl bleibt nach dem Laden stehen. Flimmers „Ja“ löst R5 in einem Stand vor dem Rückspulen; das Quiz läuft samt Gerds Stimme und Preisübergabe in der Savanne weiter. F6 speichert auch bei offener Auswahl. (`w4b.md` hat dasselbe beim Angebot als unauffällig notiert; der Finale-Prüfer hat es an der Kanalwahl gesehen, `belege/fi/laden_bei_offener_kanalwahl_menue_bleibt.png`.) | `savanne_quizauswahl_steht_nach_laden_weiter.png`; `w4a-2/verlauf.txt` | Offene Auswahl als „beschäftigt“ zählen oder beim Laden schließen und die laufende Szene abbrechen | bestätigt |
| R6-W4-104 | wichtig | Speichern und Laden | alle Räume; Spielstand, Schlüssel `popochiu/rooms/<Raum>/walkable_areas` | **Der Spielstand trägt die Laufflächen aller 55 Räume und überschreibt beim Laden die heutigen.** Im Spiel nachgestellt: Stand vom 21.11. bis in die Küche gespielt, Max bleibt bei x 632 stehen (`get_navigation_path` endet dort), die rechte Hälfte ist unerreichbar. Auch heutige Stände enthalten alle Flächen, auch von nie betretenen Räumen; jede spätere Änderung an einer Lauffläche trifft also jeden älteren Spielstand (Sebastians Teststände, nach Veröffentlichung jeder Patch) | Vergleich `staende/alt_w3e_34.json` gegen `welt3_ende.json`; `w4a-2/verlauf.txt` (`lies …` → `[(100,310),(632,310)]`) | Laufflächen nicht aus dem Spielstand übernehmen (nur `enabled`), oder beim Laden gegen den Raum abgleichen | bestätigt |
| R6-W4-204 | wichtig | Hinweise | ganze Welt; `game/skripte/zustand.gd` Z. 174 (`if not war_in(r.raum)`) | **Die Pfote sagt „Nichts mehr offen“, solange der Raum des nächsten Schritts nie betreten wurde.** Gesehen: nach R5 auf dem Friedhof und im Keller (R6, R9, R10, R11 offen; die Brückenzeile `W4_HINT_PIX_0920` kam nicht, Prüfpaket Nr. 79 **weiterhin offen**); nach R9 im Glücksrad; nach R10b in Kapitolis und im Werbespot-Set (Fabrik nie betreten, also R10c gesperrt, die Pfote schickt zum Countdown oder schweigt); nach R11 mit der Taste Sendersuchlauf in der Hand; nach R12 vor dem Aufzug; nach R13. **Die Hinweise zu R12a (`0460`, `0670`, `0680`) können nie erscheinen:** R12a gilt erst als offen, wenn der Empfang betreten ist, und das Betreten löst R12a. `W4_HINT_PIX_9990` sagt nur „Fernbedienungen sind zum Zappen da“. | `verlauf.txt`: „HINWEIS Schritt , Stufe 0“ an den genannten Stellen | Die Raum-Sperre für Schritte aufheben, deren Raum über Umschalten, Zeitschrift oder Sendersuchlauf erreichbar ist (R10b, R10c, R12a), oder je einen Brückenhinweis („Wilma sprach von einer Fabrik“, „Du hast eine neue Taste“). | bestätigt |
| R6-W4-215 | wichtig | Animation (fehlt) | fondue_fabrik, empfang, werbespot_set, zappmanns_studio | **Mehrere Schlüsselmomente erzählt nur der Erzähler, im Bild steht alles still.** Gesehen (Figurenplätze vor und nach der Szene gleich): die drei falschen Einzelbilder (`W4_FABR_NAR_0190`, `0210`, `0230`: Sprung auf den Deckel, kopfüber am Hebel, eingeschweißt; Max bleibt bei (556,300)); der Sturz in den Bottich (`0270`); Pause im Empfang („Max geht zwischen ihnen hindurch“, `W4_EMPF_NAR_0200`); der Amboss auf Werbepause (`W4_WERB_NAR_0230`); der Albtraum (`W4_STUD_NAR_0100`, vier Sätze Beschreibung); Bild-in-Bild im Kampf (`W4_STUD_NAR_0230`). Ob Werbepauses Flucht und Zappmanns Hinsetzen bewegt sind, habe ich nicht in Tempo 1 angesehen. | `verlauf.txt` (LAGE-Zeilen mit unverändertem Platz) | Liste mit dem Animations-Prüfer abgleichen; mindestens Sturz in den Bottich und Albtraum brauchen ein Bild. | nicht neu gespielt, Einschätzung des Teilprüfers |
| R6-W4-119 | kosmetisch | Grafik, Lokalisierung | Programmzeitschrift; `game/grafik/nahansichten/programmzeitschrift.png`, `programmzeitschrift_en.png` | Schrift im Heft: „ck“ liest sich als „dk“ („Glüdksrad“, „Ludky Wheel“), „Docu“ als „Doau“; Reiter „SITCOM“, „GRUSEL“, „ANIMAL“, „SPOOKY“ sind angeschnitten. Nur englisch: „Gerd Lucky“ und „Capitolis“ gegen „Gerd Glück“ und „Kapitolis“ überall sonst. Das Testbild-Feld ist weiter leer (Prüffund 181 weiterhin offen) | `programmzeitschrift_schrift_ck_wie_dk_de_oben_en_unten.png` | Schrift neu setzen (steht schon bei 181), Namen angleichen | nein (Beleg des Teilprüfers) |
| R6-W4-121 | kosmetisch | Text gegen Bild | mehrere | Sammelfund: Applaus-Kasten zeigt ein Symbol, Max liest „APPLAUS in Großbuchstaben“ (`SIT_MAX_0820`, Folge von Prüffund 208). Bananenschale liegt auf dem Tisch, Max sagt „auf dem Boden“ (`SIT_MAX_0240`). Pausentafel: Max zitiert „Gleich geht's weiter“, auf der Tafel steht „Sendebeginn 0:00 Uhr“ (`FRIE_MAX_0010`). Pixel erzählt, der Zombie habe ihn hochgehoben (`PIXM_PIX_0120`), zu sehen war das nie. Vater bietet nach dem Besuch weiter „Erwarten Sie Besuch?“. Bonusrunde Frage 2 falsch: „hören Sie zu“ (`BONU_GER_0100`), die Hyäne ist weg. Der Hinweis `HINT_PIX_0340` verweist aufs Notizbuch, dort steht nichts zu Pokerface | `w4a-1/verlauf.txt`; `w4a-1/fotos/notiz_r4_alle.png` | Zeilen oder Bild angleichen | nein (Beleg des Teilprüfers) |
| R6-W4-122 | kosmetisch | Rückmeldung | testbild, gluecksrad, sitcom_kueche, savanne, friedhof, rauschen | Sammelfund Ersatzzeilen an naheliegenden Zielen: Flimmer im Testbild ansprechen (drei verschiedene Ersatzzeilen, kein Gespräch), Ausgang zum Glücksrad vor R1, Taste Umschalten ansehen, Bananenschale und Käse im Inventar ansehen, Kommissar in der Küche ansehen, Zombie ansehen, Sonnenplatz ansehen, Erzähler ansprechen, Fondue-Topf benutzen, Lichtröhre am Preisstapel (steht nach der Übergabe weiter im Bild), Pixel an jedem Ausgang. Dazu: das leuchtende Tor rechts im Rauschen hat keine Klickfläche; Klick aufs Max-Porträt im Rauschen ohne Rückmeldung; Rechtsklick auf eine Figur mit Gegenstand in der Hand tut nichts | `w4a-1/verlauf.txt` | Je eine eigene Zeile; Flimmer im Testbild eine Wiederholung des Auftrags geben | nein (Beleg des Teilprüfers) |
| R6-W4-123 | kosmetisch | Logik | testbild, savanne | Ist Pixel die Spielfigur, spricht beim Ansehen (Rechtsklick) trotzdem Max (`TEST_MAX_0260`, `0230`, `SAV_MAX_0360`, `0350`, `0310`) | `w4a-1/verlauf.txt` | Eigene Pixel-Zeilen oder Ersatzzeile von Pixel | nein (Beleg des Teilprüfers) |
| R6-W4-127 | kosmetisch | Bedienung | Notizbuch | Bei offenem Notizbuch läuft das Spiel daneben weiter: Figuren rechts und links der Seite lassen sich ansprechen, Max läuft hin, die Inventarleiste bleibt bedienbar, die Senderauswahl öffnet sich hinter dem Buch. Die Seite selbst fängt Klicks ab | `notizbuch_offen_spiel_laeuft_dahinter_weiter.png` | Vollflächige Sperre hinter das Buch legen | nein (Beleg des Teilprüfers) |
| R6-W4-128 | kosmetisch | Oberfläche | Inventarleiste | Die Pfeile zum Blättern sind dunkelgrau auf dunkelblau und 14 px breit; mit 13 Gegenständen sind Kochlöffel, Kekse und Sonnenbrille weggeblättert, ohne dass man es merkt. Tasten liegen als normale Gegenstände dazwischen (die Rätseldoku spricht von einer Tastenleiste) | `w4a-2/fotos/inv_vgl.png` (nicht im Belegordner) | Pfeile heller, Tasten ans Ende oder in eine eigene Reihe | nein (Beleg des Teilprüfers) |
| R6-W4-130 | kosmetisch | Timing | Dachboden bis erste Quizfrage | Lange Strecken ohne Eingabe im Lesetempo: Ankunft Testbild 2 min 45 s (27 Blasen), Ende R1 bis zur ersten Quizfrage knapp 3 min, Ankunft Savanne 2 min, Besuch-Szene 1 min 43 s, Überführung 2 min. Esc überspringt alle; wer überspringt, verpasst im Testbild den Auftrag | Zeiten in den Rohnotizen | Testbild-Ankunft und R1-Ende je um ein Drittel kürzen oder teilen | nein (Beleg des Teilprüfers) |
| R6-W4-223 | kosmetisch | Text | mehrere | **Zeilen, die nach dem gelösten Rätsel nicht mehr passen (Sammelfund).** Empfangsdame bietet nach R12 weiter „Wie komme ich nach oben?“; Vater im Keller hat die Küchen-Fragen; Wilma „Wie werde ich ein Held?“ und „Wer ist Dr. Werbepause?“ nach R10/R11; Fledermann „Warum hängen Sie da oben?“, während er in der Fabrik steht; „Band in der Presse“ sagt nach dem Nehmen „Da ragt ein Band heraus“ (`W4_ARCH_MAX_0070`); „Gerümpel“ nennt „den Geist daneben“ nach der Flucht; Zurufe `W4_ZURF_GST_0130` („Buh?“) und `W4_ZURF_WER_0210` kommen, nachdem Geister und Werbepause weg sind; Rückspulen im Keller nach R6 „die Tür war vorher auch schon zu“ (`W4_KELL_MAX_0420`). Im Kampf: Untertitel in Stufe 2, 3 und 5 „Ich muss ihn erst anhalten“ (`0530`), Sendersuchlauf in Stufe 4 „die Show übertönt alles“ (`0540`) trotz Stille, Stumm in Stufe 2 „während das Puppenbild läuft“ (`0570`) vor dem Band; `W4_STUD_NAR_0360` „setzt sich“, obwohl er seit Stufe 2 sitzt. Pfote: R11c Stufe 1 „Sie muss erst schlimmer werden“ mit fertiger Stinkbombe, R10b Stufe 2 „frag den Fledermann nach einem Anzug“ mit Laken im Inventar. | `verlauf.txt` | Bedingungen an den Optionen und Zurufen; je Kampfstufe eine eigene Fehlzeile für Untertitel. | nein (Beleg des Teilprüfers) |
| R6-W4-224 | kosmetisch | Rückmeldung | mehrere | **Ersatzzeilen an naheliegenden Zielen (Sammelfund).** Dr. Werbepause ansprechen (`SYS_ERS_MAX_0040`); Fabrikarbeiter ansprechen und ansehen; Sicherheitsmann ansehen; Zahlenfeld ansehen; Geist ansehen, Geister-Hotspot benutzen; Ketten ansehen; Amboss im Inventar ansehen („Funktioniert nicht.“); Zappmann und Sofa nach dem Sieg; Adapter ab Stufe 3; Umschalten auf Zappmann. **Samtkordeln im Empfang** (525–720 × 240–325) fangen Bodenklicks auf dem Laufweg ab: zweimal blieb Max mit einer Ersatzzeile stehen, statt weiterzulaufen. | `verlauf.txt` | Je eine Zeile; Samtkordeln-Fläche auf die Kordeln beschränken. | nein (Beleg des Teilprüfers) |
| R6-W4-225 | kosmetisch | Klickflächen | kapitolis, spukhaus_keller, friedhof, fondue_fabrik, zappmanns_studio | **Schein-Hotspots gibt es weiter (R5-W4-12 teilweise).** Unsichtbare Flächen von 20 × 16 px mit Namen wie „Frische Bananenschale im Comic-Kanal“ (sagt dabei „faule Banane … grün, mit Zündschnur“), „Fondue-Käse im Comic-Kanal“, „Lichtröhre im Comic-Kanal“, „Bananenschale im Keller“, „Normaler Käse in der Fabrik“, „Drehbuch in der Senderzentrale“, „Einzelbild 1–4“. Mit der Hotspot-Anzeige stehen die Namen mitten im Raum. | `keller_nach_r6_hotspots_shift.png` | Entfernen; die Zeilen hängen inzwischen am Inventar (siehe Abgleich). | nein (Beleg des Teilprüfers) |
| R6-W4-228 | kosmetisch | Text | Käsemann; `welt_4.gd` Z. 1132–1139 | Beim Wechsel vom Werbespot-Set auf Kanal 999 über den Sendersuchlauf ist der Umhang weg, die Zeile dazu (`W4_FERN_MAX_0280`) kam nicht (der Schalter `W4_KAESEMANN_ABGELEGT` war danach gesetzt). Max' Porträt bleibt als Käsemann das normale. | `verlauf.txt` (kein `0280` im ganzen Lauf) | Zeile auch auf diesem Weg sagen. | nein (Beleg des Teilprüfers) |
| R6-W4-230 | kosmetisch | Dokumentation | Doku | `welt4_ende` liegt in `zappmanns_studio`, nicht im Empfang (`game/tests/klickwege/liesmich.md`, Prüfer-Anleitung). | Lauf w4b-1, erster `status` | Doku nachführen. | nein (Beleg des Teilprüfers) |

## Größen in der zweiten Hälfte (Bildpixel)

| Raum | Max | Andere Figuren | Türen, Möbel | Urteil |
| --- | --- | --- | --- | --- |
| Keller | 141 | Geist 60, Vater sitzend | Tür 180 | Geist zu klein |
| Halle | 157 | Agent 167 | Tür 180 | stimmig |
| Kapitolis | 173 | Siegfried 195, Wilma 177, Fledermann hängend 149 | Kiosk 180 | Siegfried sehr groß, sonst stimmig |
| Fabrik | 157 | Siegfried 179, Fledermann 162, Wilma 163, Arbeiter 163 | Bottiche 130, rote Türen links rund 110 | Türen zu klein |
| Werbespot-Set | 163 | Werbepause 164, Wilma 163 | Sessel auf Podest rund 165 | stimmig (Sessel ist Requisit) |
| Empfang | 142 | Wache 153, Dame sitzend 138 | Aufzug 168, Servicetür 150 | stimmig |
| Kellerarchiv | 145 | – | Tür 150 | stimmig |
| Studio | 142 | Zappmann 157, Wettkandidat 137 | Tür 195, Sofa 195 breit | Tür hoch gegen Max, sonst stimmig |

## Gut gelöst

- Esc überspringt jede lange Szene, und der Zustand danach stimmt (einzige Abweichung: R6-W4-117). Nach Esc in der Quiz-Einleitung wird die Frage trotzdem gesprochen.
- Speichern und Laden halten an allen geprüften Stellen: aktive Figur Pixel, Gast-Zustand des Kommissars, liegender Gepard, Drehbuch als Prop oder im Besitz, Genre-Zustand von Käse und Banane.
- Der Kommissar als Gast wandert bei jedem Umweg von selbst zurück und sagt es (`SIT_MAX_0660`). Keine Reihenfolge hat eine Figur verschwinden lassen, die noch gebraucht wird.
- Die Pfote richtet sich nach dem Raum, die Brückenzeile an den Zombies (`HINT_PIX_0910`) ist gut.
- Käse und Banane verwandeln sich beim Betreten, nicht nur beim ersten Besuch; die Reihenfolge der Sender ist frei.
- Die Kamera schwenkt in der Savanne zu den Sprechern.
- Falsche Quiz-Antworten kosten nichts; „Moment, ich muss was nachsehen“ öffnet die Zeitschrift.
- Englisch ist an allen geprüften Stellen vollständig und sauber gesetzt, bis auf das Heft (R6-W4-119).
- Der Hinweis im Pausemenü vor „Hauptmenü“ („ungespeicherter Fortschritt“).
- Der Kampf verzeiht alles: jede falsche Taste hat eine Antwort, nichts wird verbraucht, Speichern und Laden mitten im Kampf stimmt.
- Die Kette am Aufzug fängt jede Reihenfolge mit einer Zeile ab, die sagt, was fehlt.
- Falsche Einzelbilder und falsche Panel-Folge sind Gags mit Tipp, kein Rückschritt.
- Alle Gespräche haben einen Abschied; R5-W4-11 ist vollständig behoben.
- Lichterkette, Agent, Zappmanns letzter Satz: die Texte tragen.
- Welt-Ende und Neustart: kein Fortschritt geht verloren.

## Nicht geprüft

- Ton: alles stumm gespielt. Ob Stimmen, Lacher vom Band und Musik passen, ist nicht beurteilt.
- Tanz in Spieltempo: Die Fernsteuerung trifft den Takt nicht; die Schwierigkeit ist offen.
- Ziehen mit der Maus im Balken-Minispiel (nur Tauschen per Klick).
- Volle Inventarleiste mit den 22 Gegenständen vom Ende der Welt; in meinem Teil höchstens 16.
- Käse und Banane erst nach gelöstem R5 holen: nur über den Code gedeckt (`_genre_anwenden`, `welt_4.gd` Z. 741–761).
- Englisch: nur die genannten Bildschirme und die mitgelesenen Szenen (Ankunft Testbild, R1-Ende, Quiz, Bonusrunde), kein ganzer Durchlauf.
- Windows, Vollbild, andere Auflösungen.
- Zeit vom Ende R1 bis zur Quizfrage ist auf einem Stand aus dem alten Kontrollpunkt gemessen (alte Laufflächen); die Laufwege können um wenige Sekunden abweichen.
- Pixels Zuruf `ZS1_DACH_PIX_0485` nach dem Packen (Rohnotiz) trat im zweiten Lauf bei drei Versuchen nicht wieder auf; nicht als Fund gezählt.
- Gesten der Familie in der Besuch-Szene einzeln (nur im Ganzen gesehen); Hintergrundbewegung der Räume.
- **F6 und F9:** Die Fernsteuerung kennt die Taste F6 nicht; ohne Schnellspeicherstand sagt F9 nichts aus. Speichern und Laden ist nur über Pausemenü, Autospeicher und Kontrollpunkte geprüft.
- **Englisch im Spiel:** nicht umgestellt. Nur die zwei Zeilen zu R5-W4-28 in `texte.csv` gelesen. Nahansichten auf Englisch (Panels, Notizbuch) fehlen.
- **Ton.**
- **Tempo 1:** nur der Übergang ins Finale (rund 8 s) und die Fabrik-Schleife. Lesemodus für Studio-Ankunft, Absage und Sieg-Szene lief ohne Auffälligkeit; keine GIFs angefertigt.
- **Empfang und Kellerarchiv vor R7** und **Aufzug ohne R7** nur am Code gelesen.
- **Albtraum und Bild-in-Bild im Kampf:** ob es dazu ein Bild gibt, habe ich nicht fotografiert; gezählt sind sie in Fund 215 nach den Erzählerzeilen.
- **Pfote in drei Stufen** vollständig nur für R6, R7, R10c, R12b; für R8, R10b, R11b bis d, R13 je eine oder zwei Stufen, den Rest gegen `hinweise/welt-4.json` gelesen.
- **Figur außerhalb des Raums:** nicht aufgetreten, nicht gezielt provoziert.
