# Notiz w4a: Welt 4, erste Hälfte (Testbild bis Friedhof, R1 bis R5, R9, Übergang Welt 3 → 4)

Prüfer w4a, Review 23.12.2026, Stand `main` f5429588. Fundnummern `R6-W4-101` aufwärts.
Zwei Prüfer nacheinander: Die Rohnotizen des ersten stehen unter „Laufprotokoll“, die des zweiten unter „Fortsetzung“. Wo die Fortsetzung eine Rohnotiz berichtigt, gilt die Fortsetzung und der Kopf.

## Ergebnis

**Stand der Notiz: abgeschlossen.** Gespielt mit der Fernsteuerung (echte Klicks und Tasten, ohne Testmodus) in zwei Läufen: `/home/user/lauf/w4a-1` (erster Prüfer, ganzer Weg) und `/home/user/lauf/w4a-2` (zweiter Prüfer: Speichern und Laden, Reihenfolgen, Größen, Englisch, Timing, Nachprüfung). Belege: `docs/review/2026-12-23/belege/w4a/` (28 Dateien, rund 4,8 MB). Wortlaut aller Klickfolgen: `verlauf.txt` in beiden Laufordnern.

- **Durchspielbar:** ja, auf dem geraden Weg. R1, R2, R3, R4a bis R4d, R4, R5a, R5b, R11a und R9 sind mit echten Klicks gelöst, auch nach Neustart und von älteren Ständen aus. Der Tanz (R5b) ist nur in Zeitlupe und über Flimmers Angebot gewonnen; ob man ihn in Spieltempo schafft, ist nicht beurteilt.
- **Kritisch (2):** Die Bonusrunde lässt sich mit einem einzigen Klick direkt nach dem Quiz für immer verlieren (R6-W4-101). In Welt 4 gibt es beim Umschalten keinen Autospeicher; wer ohne eigenes Speichern beendet, landet wieder auf dem Dachboden vor Welt 4 (R6-W4-102).
- **Wichtig (11):** siehe Tabelle, R6-W4-103 bis 113.
- **Kosmetisch (17):** R6-W4-114 bis 130.
- **Speichern und Laden an den verlangten Stellen** (R3 mit Kommissar als Gast, R4 mit Pixel aktiv, R5 nach dem Rückspulen, R9, Rauschen als Pixel): Neustart und „Fortsetzen“, „Laden“ aus dem Hauptmenü, Laden eines älteren Stands in laufender Sitzung über das Pausemenü, F6 und F9. Inventar, Gegenstände im Raum, Gesprächsoptionen, Figurenplätze, aktive Figur und Gast-Zustand stimmten jedes Mal; kein Gespräch hing; jedes Rätsel ließ sich vom geladenen Stand zu Ende spielen. Die Fehler liegen daneben: R6-W4-101, 102, 103, 104 und 114.

Priorität: kritisch = nicht beendbar oder Fortschritt verloren; wichtig = fällt jedem Spieler auf oder stört deutlich; kosmetisch = Rest.

### Sackgassen-Proben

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

### Funde

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag |
|---|---|---|---|---|---|---|
| R6-W4-101 | **kritisch** | Durchspielbarkeit | gluecksrad, Gespräch Gerd; `game/skripte/welt_4.gd` Z. 1613–1616; `game/skripte/objekte/cq_dialog.gd` Z. 51–66; `docs/skript/welt-4.md` Z. 677 | **Die Bonusrunde geht mit einem Klick für immer verloren.** „Ich bin bereit für die Bonusrunde“ steht schon direkt nach dem Quiz im Gespräch. Wer die Zeile wählt, bevor R3, R4 und R11a gelöst sind, wird abgewiesen (`BONU_GER_0260`); danach ist die Zeile weg, weil gewählte Optionen ohne „bleibt“ verschwinden. Später sagt Gerd nur „Ich habe keine Fragen mehr übrig!“, Rad, Pult und Podest tun nichts, die Pfote nennt nur die Antworten. Ohne R9 kein Splitscreen-Adapter, ohne ihn weder Genre-Tür noch Kampf. Bleibt nach Speichern und Neustart. Am 21.11. stand hier „Option immer sichtbar, keine Sackgasse“ | `R9_bonusrunde_option_verschwindet.txt` (drei Abläufe mit `lies`-Werten) | Option auf „bleibt“ stellen oder im Abweis-Zweig wieder freigeben; besser erst zeigen, wenn die Voraussetzungen da sind, und vorher eine eigene Zeile „Was brauche ich für die Bonusrunde?“ |
| R6-W4-102 | **kritisch** | Speichern | ganze Welt 4; `welt_4.gd` Z. 1144 (Umschalten), 1227, 1248 (Rauschen), 1469 (Ende R1); `game/skripte/objekte/cq_raum.gd` Z. 319–322; `docs/05-spielsysteme.md` Z. 342 | **Kein Autospeicher beim Umschalten und beim Betreten von Welt 4.** Der Autospeicher hängt an `Spiel.herkunft_raum`; Umschalten, Zeitschrift, das Ende von R1 und die Ankunft aus dem Zwischenspiel leeren den Wert. Im ganzen ersten Lauf (Testbild bis Bonusrunde) schrieb das Spiel nur zweimal von selbst, beide Male an der Tür Glücksrad → Testbild. Wer nicht selbst speichert und das Fenster schließt, verliert alles seit dem Packen auf dem Dachboden, im ungünstigen Fall R1 bis R5. Der Hinweis im Pausemenü („ungespeicherter Fortschritt“) warnt nur beim Weg über „Hauptmenü“. Die Doku verspricht „bei jedem Raumwechsel und zu Beginn jeder Welt“ | `autospeicher_fehlt_beim_umschalten.txt` | Nach jedem Senderwechsel und nach jedem gelösten Rätselschritt autospeichern, sobald das Spiel frei ist; ebenso bei der Ankunft im Testbild |
| R6-W4-103 | wichtig | Speichern und Laden | alle Auswahlen außerhalb eines Gesprächs (Quiz R2, Flimmers Angebot, Senderliste, Zeitschrift); `game/skripte/spielstand.gd` Z. 62–69; `game/skripte/spiel.gd` Z. 184, 206–209 | **Laden bei offener Auswahl lässt die alte Szene im geladenen Stand weiterlaufen.** Die Auswahl bleibt nach dem Laden stehen. Flimmers „Ja“ löst R5 in einem Stand vor dem Rückspulen; das Quiz läuft samt Gerds Stimme und Preisübergabe in der Savanne weiter. F6 speichert auch bei offener Auswahl. (`w4b.md` hat dasselbe beim Angebot als unauffällig notiert; der Finale-Prüfer hat es an der Kanalwahl gesehen, `belege/fi/laden_bei_offener_kanalwahl_menue_bleibt.png`.) | `savanne_quizauswahl_steht_nach_laden_weiter.png`; `w4a-2/verlauf.txt` | Offene Auswahl als „beschäftigt“ zählen oder beim Laden schließen und die laufende Szene abbrechen |
| R6-W4-104 | wichtig | Speichern und Laden | alle Räume; Spielstand, Schlüssel `popochiu/rooms/<Raum>/walkable_areas` | **Der Spielstand trägt die Laufflächen aller 55 Räume und überschreibt beim Laden die heutigen.** Im Spiel nachgestellt: Stand vom 21.11. bis in die Küche gespielt, Max bleibt bei x 632 stehen (`get_navigation_path` endet dort), die rechte Hälfte ist unerreichbar. Auch heutige Stände enthalten alle Flächen, auch von nie betretenen Räumen; jede spätere Änderung an einer Lauffläche trifft also jeden älteren Spielstand (Sebastians Teststände, nach Veröffentlichung jeder Patch) | Vergleich `staende/alt_w3e_34.json` gegen `welt3_ende.json`; `w4a-2/verlauf.txt` (`lies …` → `[(100,310),(632,310)]`) | Laufflächen nicht aus dem Spielstand übernehmen (nur `enabled`), oder beim Laden gegen den Raum abgleichen |
| R6-W4-105 | wichtig | Bedienung | friedhof, Tanz; `game/oberflaeche/minispiel_tanz.gd` Z. 91–97, 135–140, 172–181 | **Der Knopf „Ohne Rhythmus spielen“ tut nichts.** Ein Klick darauf zählt als Tanzschritt („✗ Im Takt“), die Runde läuft weiter. `_input` fängt jeden Linksklick ab, bevor der Knopf ihn bekommt. Der Knopf ist die Umsetzung von Prüffund 395 | `friedhof_tanz_knopf_ohne_rhythmus_zaehlt_als_schritt.png` | Klicks auf den Knopf in `_input` ausnehmen oder den Knopf vor der Runde anbieten |
| R6-W4-106 | wichtig | Positionierung | sitcom_kueche, Kommissar als Gast; `welt_4.gd` Z. 1651 (`k.position`); `tools/layout/welt-4.yaml` Z. 128 | **Der Kommissar steht in der Küche genau vor dem Vater.** Er behält seinen Savannen-Platz (700,326) statt der Marke (330,306), steht damit unter dem Laufbereich an der Bühnenkante und verdeckt den Vater fast ganz. Ein Klick auf den Kommissar trifft meist den Vater; beim Ansprechen stehen Max, Vater und Kommissar übereinander. Auch nach Laden | `kueche_kommissar_steht_vor_dem_vater.png`, `kueche_gast_dreifach.png` | Beim Besuch auf die Marke aus dem Layout stellen |
| R6-W4-107 | wichtig | Klickflächen | sitcom_kueche; `tools/layout/welt-4.yaml` Z. 141 | **Der Fondue-Käse ist nicht zu sehen.** Die Klickfläche (15 × 12 px) liegt hinter Hand und Dose des Vaters. Der sichtbare Fondue-Topf daneben antwortet „Funktioniert nicht.“ Der Käse wird für R10a gebraucht | `kueche_fondue_kaese_verdeckt_hinter_vater.png` | Käse sichtbar auf die Theke legen oder den Topf zur Klickfläche machen |
| R6-W4-108 | wichtig | Animation, Kamera | savanne, Überführung; `welt_4.gd` Z. 1783–1826 | **Die Abführung der Hyäne spielt außerhalb des Bildes.** Nach `VERH_ERZ_0405` bleibt die Kamera rechts beim Erzähler; rund 14 s sieht man nur Nashorn und Erzähler, während der Kommissar links die Hyäne abführt. Die Taste Rückspulen übergibt er an Max, der 525 px außerhalb steht | `savanne_abfuehrung_der_hyaene_ausserhalb_des_bildes.png` (Bildfolge alle 2 s, Lesetempo) | Kamera vor dem Abgang zurück zur Hyäne schwenken und bei Max lassen |
| R6-W4-109 | wichtig | Text gegen Bild, Animation | friedhof; `W4_FRIE_NAR_0040_2`, `FRIE_MAX_0100`, `0210`, `FRIE_PIX_0270` | **Im Raum steht ein Zombie, der Text spricht von sechs, die den Weg versperren.** Das Tor ist frei zu sehen. Nach dem Sieg („liegen übereinander wie ein Haufen Wäsche“) steht der eine Zombie unverändert in Tanzpose. Sechs Zombies gibt es nur im Minispiel. Das Rückspulen selbst ist zu sehen (er sinkt ins Grab und steht wieder auf), anders als in der Rohnotiz vermerkt | `friedhof_raum_ein_zombie_minispiel_sechs.png`, `friedhof_ein_zombie_vor_und_nach_R5.png`, `friedhof_rueckspulen_zombie_sinkt_ins_grab_und_steht_auf.png` | Sechs Zombies auf die Fläche stellen (das Blatt ist da) und nach dem Sieg liegen lassen oder ausblenden |
| R6-W4-110 | wichtig | Bedienung | gluecksrad, Quiz (R2) und Bonusrunde (R9); `welt_4.gd` Z. 1510–1546 | **Die Auswahl zeigt nur „Antwort A / B / C“.** Frage und Antworten stehen nur in Gerds Sprechblase davor; sobald die Auswahl da ist, sind sie weg. Wer die Blase wegklickt, muss raten oder falsch antworten, um die Frage noch einmal zu hören. Englisch ebenso | `gluecksrad_quiz_auswahl_ohne_frage.png` | Antworttext in die Auswahl schreiben („A: Gerhard“) und die Frage darüber stehen lassen |
| R6-W4-111 | wichtig | Klickflächen | savanne; `tools/layout/welt-4.yaml` Z. 168, 172 | **Löwe und Nashorn haben nur schmale Säulen als Klickfläche.** Löwe 35 px breit bei einem liegenden Tier von 113 px, Nashorn 39 px bei 155 px. Klick auf Kopf oder Hinterteil: nichts; Klick in die Luft über dem Nashorn: Nashorn | `savanne_klickflaechen_loewe_nashorn.png` | Fläche an den Umriss der Figur anpassen |
| R6-W4-112 | wichtig | Grafik, Größen | savanne; `game/daten/figuren_stand.json` (Nashorn Skala 0,79) | **Das Nashorn ist zu klein.** Rücken auf 91 px, Max daneben 159 px: es reicht ihm bis zur Hüfte und ist so lang, wie Max hoch ist. Aus der Nähe wirkt es wie ein Pony | `savanne_ganze_breite_alle_figuren.png` | Auf etwa das 1,5-Fache vergrößern (Schulter knapp unter Max' Schulter) oder weiter nach hinten stellen |
| R6-W4-113 | wichtig | Hinweise | gluecksrad direkt nach R2; `game/skripte/zustand.gd` Z. 174; `HINT_PIX_0190`, `0200` | **Der erste Hinweis nach dem Quiz redet von einem Geier.** Offen ist laut Spiel nur R4d, weil alle anderen Schritte in nie betretenen Sendern liegen. Die Pfote sagt „Der Geier war live im Werbeblock …“ und „frag Gerd, wer um Viertel nach acht in seinem Studio stand“; Max kennt keinen Geier, und Gerd hat die Frage noch nicht. Gleiche Ursache wie R6-W4-204 (`w4b.md`); R5-W4-06 damit nur teilweise erledigt | `w4a-1/verlauf.txt` (Pfote nach R2); `w4a-2`: „Offene Rätselschritte: R4d“ | Nach R2 einen Wegweiser geben („Du hast eine Fernbedienung. Schalte um.“); R4d erst öffnen, wenn die Savanne betreten ist |
| R6-W4-114 | kosmetisch | Speichern und Laden | gluecksrad; `welt_4.gd` Z. 974–978 | Wer mitten im Quiz speichert und später lädt, steht ohne Quiz im Studio. Gerd plaudert nur, die Pfote nennt die Antworten, aber nicht, dass das Quiz erst nach einem Gang ins Testbild und zurück wieder beginnt | `w4a-2/verlauf.txt` (Platz 7) | Quiz auch beim Ansprechen von Gerd starten, solange R2 offen ist |
| R6-W4-115 | kosmetisch | Rätsel, Rückmeldung | savanne, sitcom_kueche; `welt_4.gd` Z. 328, 1125–1131 | Die Kommissar-Regel bleibt unsichtbar. Er sagt „Außer, eine Spur führt hinein. Dann muss ich.“, kommt aber ohne `W4_BESUCH_BEKANNT` nicht mit, und keine Zeile sagt warum. Umgekehrt löst sich R3 beim nächsten Umschalten in die Küche von selbst, wenn Max ihn irgendwann vorher angesprochen hat (R5-W4-01 und Prüffund 394 weiterhin offen) | `w4a-2/verlauf.txt` (Stand `w4a2_sav_vor_sitcom`) | Eine Zeile beim Umschalten („Ohne Spur keine Sitcom.“) oder eine eigene Option „Kommen Sie mit in die Küche“ |
| R6-W4-116 | kosmetisch | Logik | gluecksrad, Bonusrunde Frage 1; `welt_4.gd` Z. 83, 1489 | Die beiden falschen Antworten sind vertauscht: „A: Lasagne“ bekommt „Die Folge fiel nie aus!“, „C: fiel aus“ bekommt „Lasagne? Das hätte die Hyäne auch gesagt!“. Deutsch und englisch nachgestellt. Frage 3 stimmt | `w4a-2/verlauf.txt` (`BONU_GER_0070` nach „Antwort A“) | Zuordnung in der Tabelle der falschen Antworten drehen |
| R6-W4-117 | kosmetisch | Animation | sitcom_kueche, Besuch-Szene; `welt_4.gd` Z. 836–857 | Nach Esc in der Besuch-Szene hält der Vater die zersprungene Dose weiter in der Hand (bis zum nächsten Laden). Die Scherben liegen außerdem 250 bis 350 px links von ihm vor dem Kühlschrank | `kueche_vater_haelt_dose_nach_esc_links_ohne_esc_rechts.png` | `_vater_ohne_dose` auch nach dem Überspringen aufrufen; Scherben zum Vater legen |
| R6-W4-118 | kosmetisch | Positionierung | gluecksrad; `tools/layout/welt-4.yaml` Z. 85, 89 | Gerd steht mit Beinen und Schuhen vor seinem Pult, das zum Hintergrund gehört; es sieht aus, als stünde er im Pult. Pixel sitzt halb darin | `gluecksrad_gerd_steht_vor_dem_pult.png` | Pult als eigene Ebene vor Gerd legen oder Gerd neben das Pult stellen |
| R6-W4-119 | kosmetisch | Grafik, Lokalisierung | Programmzeitschrift; `game/grafik/nahansichten/programmzeitschrift.png`, `programmzeitschrift_en.png` | Schrift im Heft: „ck“ liest sich als „dk“ („Glüdksrad“, „Ludky Wheel“), „Docu“ als „Doau“; Reiter „SITCOM“, „GRUSEL“, „ANIMAL“, „SPOOKY“ sind angeschnitten. Nur englisch: „Gerd Lucky“ und „Capitolis“ gegen „Gerd Glück“ und „Kapitolis“ überall sonst. Das Testbild-Feld ist weiter leer (Prüffund 181 weiterhin offen) | `programmzeitschrift_schrift_ck_wie_dk_de_oben_en_unten.png` | Schrift neu setzen (steht schon bei 181), Namen angleichen |
| R6-W4-120 | kosmetisch | Animation | rauschen; `welt_4.gd` Z. 931 | Kommt Pixel aus dem Testbild ins Rauschen, steht Flimmer dort als flache Scheibe (letztes Bild von `ploppen_weg`). Nach einem Neustart ist er normal | `rauschen_flimmer_als_scheibe.png` | Beim Betreten des Rauschens Flimmers Ruhe-Animation setzen |
| R6-W4-121 | kosmetisch | Text gegen Bild | mehrere | Sammelfund: Applaus-Kasten zeigt ein Symbol, Max liest „APPLAUS in Großbuchstaben“ (`SIT_MAX_0820`, Folge von Prüffund 208). Bananenschale liegt auf dem Tisch, Max sagt „auf dem Boden“ (`SIT_MAX_0240`). Pausentafel: Max zitiert „Gleich geht's weiter“, auf der Tafel steht „Sendebeginn 0:00 Uhr“ (`FRIE_MAX_0010`). Pixel erzählt, der Zombie habe ihn hochgehoben (`PIXM_PIX_0120`), zu sehen war das nie. Vater bietet nach dem Besuch weiter „Erwarten Sie Besuch?“. Bonusrunde Frage 2 falsch: „hören Sie zu“ (`BONU_GER_0100`), die Hyäne ist weg. Der Hinweis `HINT_PIX_0340` verweist aufs Notizbuch, dort steht nichts zu Pokerface | `w4a-1/verlauf.txt`; `w4a-1/fotos/notiz_r4_alle.png` | Zeilen oder Bild angleichen |
| R6-W4-122 | kosmetisch | Rückmeldung | testbild, gluecksrad, sitcom_kueche, savanne, friedhof, rauschen | Sammelfund Ersatzzeilen an naheliegenden Zielen: Flimmer im Testbild ansprechen (drei verschiedene Ersatzzeilen, kein Gespräch), Ausgang zum Glücksrad vor R1, Taste Umschalten ansehen, Bananenschale und Käse im Inventar ansehen, Kommissar in der Küche ansehen, Zombie ansehen, Sonnenplatz ansehen, Erzähler ansprechen, Fondue-Topf benutzen, Lichtröhre am Preisstapel (steht nach der Übergabe weiter im Bild), Pixel an jedem Ausgang. Dazu: das leuchtende Tor rechts im Rauschen hat keine Klickfläche; Klick aufs Max-Porträt im Rauschen ohne Rückmeldung; Rechtsklick auf eine Figur mit Gegenstand in der Hand tut nichts | `w4a-1/verlauf.txt` | Je eine eigene Zeile; Flimmer im Testbild eine Wiederholung des Auftrags geben |
| R6-W4-123 | kosmetisch | Logik | testbild, savanne | Ist Pixel die Spielfigur, spricht beim Ansehen (Rechtsklick) trotzdem Max (`TEST_MAX_0260`, `0230`, `SAV_MAX_0360`, `0350`, `0310`) | `w4a-1/verlauf.txt` | Eigene Pixel-Zeilen oder Ersatzzeile von Pixel |
| R6-W4-124 | kosmetisch | Bedienung | testbild, Balken-Minispiel; `game/oberflaeche/minispiel_balken.gd` | „Fertig“ mit falscher Folge schließt das Minispiel und verwirft die Anordnung. Die deutsche Hilfezeile läuft rechts aus dem Fenster (englisch passt sie). Die Graustufen ergeben eine andere Reihenfolge als die sortierten Farbbalken im Raum (Lila/Grün und Blau/Rot vertauscht) | `testbild_minispiel_hilfezeile_laeuft_aus_dem_fenster.png` | Anordnung behalten und offen bleiben; Zeile umbrechen; Farben oder Grauwerte angleichen |
| R6-W4-125 | kosmetisch | Klickflächen | savanne, Drehbuch; `tools/layout/welt-4.yaml` Z. 186 | Die Klickfläche „Drehbuch“ ist ein kleines weißes Blatt am Boden; Max beschreibt das dicke Buch unter dem Arm des Erzählers, das zur Figur gehört und dort bleibt (Animationsfund 1229 weiterhin offen) | `savanne_drehbuch_vorher_blatt_am_boden.png`, `savanne_drehbuch_nachher_buch_bleibt_im_arm.png` | Klickfläche auf das Buch legen |
| R6-W4-126 | kosmetisch | Positionierung | savanne, linker Rand | Bodenklick am linken Bildrand führt Max auf x 3; er steht halb außerhalb des Bildes | `savanne_max_halb_aus_dem_bild.png` | Lauffläche links um 25 px kürzen |
| R6-W4-127 | kosmetisch | Bedienung | Notizbuch | Bei offenem Notizbuch läuft das Spiel daneben weiter: Figuren rechts und links der Seite lassen sich ansprechen, Max läuft hin, die Inventarleiste bleibt bedienbar, die Senderauswahl öffnet sich hinter dem Buch. Die Seite selbst fängt Klicks ab | `notizbuch_offen_spiel_laeuft_dahinter_weiter.png` | Vollflächige Sperre hinter das Buch legen |
| R6-W4-128 | kosmetisch | Oberfläche | Inventarleiste | Die Pfeile zum Blättern sind dunkelgrau auf dunkelblau und 14 px breit; mit 13 Gegenständen sind Kochlöffel, Kekse und Sonnenbrille weggeblättert, ohne dass man es merkt. Tasten liegen als normale Gegenstände dazwischen (die Rätseldoku spricht von einer Tastenleiste) | `w4a-2/fotos/inv_vgl.png` (nicht im Belegordner) | Pfeile heller, Tasten ans Ende oder in eine eigene Reihe |
| R6-W4-129 | kosmetisch | Bedienung | Zwischenspiel 3, Reisetasche | „Fertig gepackt“ mit zwei leeren Wahlfächern geht ohne Rückfrage durch | `w4a-1/verlauf.txt` | Eine Rückfrage von Pixel („Zwei Fächer leer. Absicht?“) |
| R6-W4-130 | kosmetisch | Timing | Dachboden bis erste Quizfrage | Lange Strecken ohne Eingabe im Lesetempo: Ankunft Testbild 2 min 45 s (27 Blasen), Ende R1 bis zur ersten Quizfrage knapp 3 min, Ankunft Savanne 2 min, Besuch-Szene 1 min 43 s, Überführung 2 min. Esc überspringt alle; wer überspringt, verpasst im Testbild den Auftrag | Zeiten in den Rohnotizen | Testbild-Ankunft und R1-Ende je um ein Drittel kürzen oder teilen |

Nicht als eigener Fund gezählt, weil schon gemeldet: Pfote und Notizbuch sagen nach R4 und nach R9 „nichts offen“ (R6-W4-204, `w4b.md`); Schein-Hotspots auf dem Friedhof und „Lichtröhre“ in der Savanne (R6-W4-225, R5-W4-12); „Four syllables for the price of three“ (R6-TX-10); Neustart über „Hauptmenü“ scheitert unter Linux (`fi.md`, hier bestätigt); Fehlzähler des Tanzes beginnt nach dem Laden neu (Review 21.11.).

### Abgleich mit dem Review vom 21.11.

| Fund | Stand | Beleg |
|---|---|---|
| ND-D-01 (Auftrag fehlt am Anfang) | erledigt | Ankunft Testbild: `TEST_MAX_0092` „Wir suchen Kanal 999.“ |
| ND-D-02 (Name Zappmann fällt zuerst als Frage) | erledigt | `TEST_FLI_0094` nennt ihn in der Ankunft |
| R5-W4-01 (Kommissar kommt ohne Zutun mit) | teilweise | Er folgt nur noch mit `W4_BESUCH_BEKANNT`; die Lösung geschieht aber weiter ohne bewusste Handlung, und ohne das Wissen bleibt er wortlos (R6-W4-115) |
| R5-W4-02 (Krawatte gegen Mantel) | erledigt | `SIT_VAT_0160` „Mit Mantel und Krawatte.“ |
| R5-W4-03 (Pokerface) | teilweise | Der Name fällt beim Ansehen der Hyäne und in der Überführung; der Hinweis verweist auf einen Notizbuch-Eintrag, den es nicht gibt (R6-W4-121) |
| R5-W4-04 (Alibi-Fragen zu früh) | erledigt | Mutter 0320, 0350 und Gerd 0330 erscheinen erst nach den Aussagen |
| R5-W4-06 (Pfote ohne Ort) | teilweise | Die Pfote richtet sich nach dem Raum und hat Brückenzeilen (`HINT_PIX_0910`); direkt nach R2 und nach R4 führt die Raum-Sperre aber in die Irre (R6-W4-113, R6-W4-204) |
| R5-W4-07 (Nachsehen in der Bonusrunde) | erledigt | „Moment …“ öffnet die Zeitschrift (Prüffund 240) |
| R5-W4-08, Teil R1 (Hinweis „ziehen“) | erledigt | Balken lassen sich tauschen; Ziehen nur gelesen (`minispiel_balken.gd` Z. 151), mit der Fernsteuerung nicht prüfbar |
| R5-W4-10 (Schwierigkeit liegt vorn) | offen, wie beschrieben | Savanne bleibt das erste große Rätsel und sperrt R5 und R9; der damalige Vorschlag war „kein Umbau nötig“ |
| R5-W4-11, Teil Vater und Sohn (Gespräch ohne Ausstieg) | erledigt | Vater hat Abschied 0780, Sohn 0800; alle Gespräche enden, auch nach Neustart |
| R5-W4-16 (Rauschen als Raum) | überholt | Entscheidung vom 26.11. (`entscheidungen.md` Z. 265): bleibt Raum |
| R5-W4-17 (Wo ist Pixel) | erledigt | Pixel geht überall mit (`entscheidungen.md` Z. 278), `TEST_PIX_0370` neu gefasst |
| „R5 Zombies“ (Tanz, Fehlzähler) | teilweise | Tanz lösbar, Flimmers Angebot greift; Fehlzähler beginnt nach Laden neu (unkritisch); neu: Knopf ohne Wirkung (R6-W4-105) |

### Grafik und Größen je Raum (Kurzurteil, Zahlen in den Rohnotizen)

| Raum | Urteil |
|---|---|
| testbild | Stimmig. Max 139 bis 155 px, Tür 152 px, Flimmer 43 px, Pixel 51 px |
| rauschen | Stimmig. Pixel 57 px, Flimmer 51 px, Türen 195 px. Fehler nur Flimmer als Scheibe (R6-W4-120) |
| gluecksrad | Stimmig, Figuren ein Fünftel größer als in der Küche (Max 174 px, Gerd 189, Experte 184); passt zur Bühne. Fehler: Gerd vor dem Pult (R6-W4-118) |
| sitcom_kueche | Familie und Möbel passen (Max 141–148, Vater 149, Mutter 147, Sohn 146, Tür 195, Theke 83). Kommissar als Gast 157 px an der Bühnenkante und vor dem Vater (R6-W4-106); Käse verdeckt (R6-W4-107) |
| savanne | Links stimmig (Gepard 85, Hyäne 95, Löwe 90 × 111, Flamingos 59, eher klein). Rechts Nashorn mit 91 px deutlich zu klein (R6-W4-112) |
| friedhof | Stimmig (Max 151, Zombie 145, Grabsteine rund 60). Fehler: ein Zombie statt sechs (R6-W4-109) |

**Animationen in meinem Teil.** Im Lesetempo gesehen und in Ordnung: Zombie sinkt beim Rückspulen ins Grab und steht wieder auf, Gepard-Sprint, Glücksrad dreht sich, Trödel-Experte mit Lupe, Flimmer flackert. Es fehlt oder ist nicht zu sehen: Abführung der Hyäne (außerhalb des Bildes, R6-W4-108), sechs tanzende und am Ende liegende Zombies im Raum (R6-W4-109), leere Hand des Vaters nach Esc (R6-W4-117), das Buch des Erzählers bleibt nach dem Diebstahl im Arm (1229). Nicht gefilmt: wie der Kommissar die Küche betritt, wie das Drehbuch zu Max kommt.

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

## Für andere Prüfer

- **Optionen mit Abweis-Zweig ohne „bleibt“** (Muster von R6-W4-101): in `welt_4.gd` ist 0010 die einzige. In den anderen Welten und im Finale nachsehen: jede Regel `option_*`, die bei fehlender Voraussetzung nur eine Zeile spricht und `true` liefert.
- **Autospeicher** (R6-W4-102): Überall, wo ein Raumwechsel über ein Skript läuft und `Spiel.herkunft_raum = ""` gesetzt wird, speichert das Spiel nicht (in Welt 3 `welt_3.gd` Z. 634, im Finale Z. 996 und 1196, schon in `fi.md` vermerkt). Auch der Beginn einer Welt speichert nicht (`spiel.gd` Z. 1884).
- **Laden bei offener Auswahl** (R6-W4-103) betrifft jede Auswahl außerhalb eines Popochiu-Gesprächs, in allen Welten.
- **Laufflächen im Spielstand** (R6-W4-104): Wer mit Kontrollpunkten aus dem Review vom 21.11. arbeitet, bekommt alte Laufflächen. `w4a_00_testbild_leeretasche` und `w4a_zs3_gepackt_leer` stammen aus so einem Stand.
- **Textmodus der Fernsteuerung:** Im Modus `klick` laufen Gesten zu kurz, um sie zu sehen. Die Rohnotiz „Rückspulen ohne sichtbare Wirkung“ war deshalb falsch. Animationen nur im Modus `lesen` und mit `film` beurteilen.
- Oberfläche: Nach dem Umstellen der Sprache springt das Optionsmenü auf den Reiter „Audio“. In der Sprachliste hat der gewählte Eintrag einen leeren Kreis, der andere ein gefülltes Quadrat.
- Neustart über „Hauptmenü“ scheitert unter Linux (Fund aus `fi.md`): im Lauf w4a-2 bestätigt.
- `Abschnitt finale` meldet der Status auf dem Dachboden im Zwischenspiel 3 (Stand aus dem alten Kontrollpunkt); nicht weiter verfolgt.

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

## Wie geprüft wurde

- Fernsteuerung (`/home/user/werkzeug/fs`), Spiel ohne Testmodus, echte Maus- und Tastenereignisse, Tempo 4 zum Vorankommen, Tempo 1 für Zeit und Bewegung.
- Läufe: `/home/user/lauf/w4a-1` (Hauptlauf). Kontrollpunkte unter `staende/` (Liste am Ende).
- Hilfsskripte: `docs/review/2026-12-23/werkzeuge/w4a_fs.py` (wie `fs.py`, Skript über `CQ_SKRIPT` wählbar) und eine Kopie der Fernsteuerung mit der Taste F6 (`game/tests/_w4a_fernsteuerung.gd`, nicht eingecheckt). Grund: Schnellspeichern liegt auf F6 (`project.godot`, `cq_schnellspeichern`, Keycode 4194337), die Fernsteuerung kennt nur F5 und F9.
- Zwischenspiel 3: `start zs 3` stellt den Dachboden ohne Energiezelle her (Opa wiederholt dann nur `ZS3_DACH_OPA_0040`). Geprüft deshalb vom Kontrollpunkt des Reviews 21.11. `kontrollpunkte/welt-3/w3e_34_zs3_dachboden_frei.json` (echtes Inventar aus Welt 1 bis 3); der alte Stand lädt im heutigen Spiel ohne Fehler.

## Laufprotokoll (Rohnotizen, wird am Ende geordnet)

### Übergang Welt 3 → Welt 4 (Zwischenspiel 3)

- Stand `alt_w3e_34` geladen: Dachboden frei, 12 Gegenstände. Pfote: `ZS1_HINT_PIX_0010` (passt). Opa: zwei Optionen (`zs3_0450`, `zs3_0460`), Abschied vorhanden, Gespräch endet.
- Drehknopf → Reisetasche (DE gelesen, 1920×1080: sauber, nichts abgeschnitten; Sonnenbrille weiterhin dunkel auf dunkel, R5-W3-21). „Fertig gepackt“ mit **leeren** Wahlfächern geht ohne Rückfrage durch (Sonnenbrille bleibt dann zurück; betrifft R8, siehe „Für andere Prüfer“).
- Nach dem Packen Klick auf den Drehknopf: zuerst Pixels Zuruf `ZS1_DACH_PIX_0485` „Die Tasche packt sich nicht von allein …“, obwohl `ZS3_GEPACKT` gesetzt ist (Fund).
- Abreise und Ankunft im Testbild in Lesetempo (`textmodus lesen`): Klick auf den Drehknopf bei 576,7 s, frei im Testbild bei rund 775 s. Ankunftsszene Testbild 600,7 → 766 s = **rund 2 min 45 s ohne Eingabe**, 27 Sprechblasen.
- Auftrag: `W4_TEST_MAX_0092` „Wir suchen Kanal 999.“ / `W4_TEST_FLI_0094` „… Da sendet der Chef. Zappmann. Der hat was Goldenes, das ihm nicht gehört …“ / `0098` „Mit Tasten-Tasten! …“ → ND-D-01 und ND-D-02 erledigt (Name fällt in der Ankunft, vor jeder Frage).

### Testbild (R1)

- Max: Balken ansehen/benutzen (`TEST_MAX_0210`, `0270`), Testkreis ansehen (`0230`), Rauschen ansehen (`0250`), Flimmer ansehen (`0260`): eigene Zeilen.
- Ersatzzeilen: Testkreis benutzen (`SYS_ERS_MAX_0160`), Rauschen am Rand benutzen als Max (`SYS_ERS_MAX_0210`), **Ausgang „Glücksrad-Studio“ vor R1** (`SYS_ERS_MAX_0150` „Ich spür richtig, wie mein Akku sinkt.“; als Pixel `SYS_ERS_PIX_0250`), **Flimmer ansprechen** (dreimal: `SYS_ERS_MAX_0140`, `0240`, `0200`; als Pixel `SYS_ERS_PIX_0310`). Flimmer hat im Testbild kein Gespräch.
- Als Pixel: Ansehen von Flimmer und Testkreis spricht Max (`W4_TEST_MAX_0260`, `0230`), nicht Pixel. Pixel auf Max: Ersatzzeilen (`SYS_ERS_PIX_0330`, `0170`).
- Das Bild bleibt farbig, wenn Pixel aktiv ist; Pixel sagt dazu „Sieben Grautöne, sauber zu unterscheiden“ (`TEST_PIX_0220`). Grau ist nur das Minispiel.
- Pfote R1: Stufe 1 `HINT_PIX_0010`, Stufe 2 `0020` (Wechsle zu mir), Stufe 3 `0030` („Als ich: Balken von hell nach dunkel ziehen …“). Passt zu Zustand und Ort. Zwischen den Stufen Wartezeile `HINT_PIX_9995`.
- Minispiel Balken: 7 Balken, Tausch durch zwei Klicks geht. „Fertig“ mit falscher Folge: `TEST_PIX_0300`, das Minispiel **schließt und die Anordnung ist verworfen** (Graustufen vor/nach gemessen: 143,242,79,209,48,176,110 beide Male); ebenso „Zurück“. Hilfezeile unten läuft aus dem Fenster (Fund, Bild).
- Ziehen nicht prüfbar: `minispiel_balken.gd` Z. 151 fragt `get_global_mouse_position()` ab, das bildet die Fernsteuerung nicht nach.
- Gelöst mit vier Tauschen, Szene `TEST_PIX_0310` bis `0370`, Wechsel ins Glücksrad, Quiz beginnt sofort.

### Glücksrad (R2)

- Quiz: Die Auswahl zeigt nur „Antwort A / Antwort B / Antwort C“. Frage und Antworttexte stehen nur in Gerds Sprechblase davor (`GLUE_GER_0060`), die weggeklickt sein muss, bevor die Auswahl kommt (Fund, Bild `glue_quiz1`).
- Falsche Antworten: Frage 1 B (`0090`, `0100`), Frage 2 A und C (`0140`), Frage 3 A (`0170`): dieselbe Frage neu, kein Verlust. Rechtsklick bei offener Auswahl zählt als falsche Antwort (`0170`), kein Ausstieg.
- Pausemenü mitten im Quiz erreichbar, Speichern auf Platz 1 ging (Stand „mitten im Quiz, Frage 3“, wird unten geladen).
- Gewinn: Fernbedienung, Taste Umschalten, Programmzeitschrift, Lichtröhre. Kontrollpunkt `w4a_02_nach_R2`.
- „Taste Umschalten“ liegt als eigener Gegenstand in der Inventarleiste; Ansehen gibt eine Ersatzzeile (`SYS_ERS_MAX_0100` „Das lade ich lieber nicht herunter.“).
- Programmzeitschrift: Ansehen zeigt die Doppelseite **nur beim ersten Mal** (danach nur `FERN_PIX_0160`), sie ist nicht anklickbar. Benutzen (zweiter Klick in der Leiste) öffnet eine Textauswahl mit 7 Zeilen, davon 5 sichtbar; „(leeres Feld)“ und „Zurück“ erst nach Rollen.
- Pfote im Glücksrad direkt nach R2: Schritt R4d, Stufe 1 `HINT_PIX_0190` („Der Geier war live im Werbeblock. Frag den, der den Werbeblock macht …“), Stufe 2 `0200` („Schalte zu Gerd Glück und frag ihn, wer um Viertel nach acht in seinem Studio stand“). Max war noch nie in der Savanne, kennt keinen Geier, und Gerd hat die Frage `0330` zu dem Zeitpunkt nicht (Optionen: 0310, 0360, 0380, 0400, 0010). Fund.
- Gerd: alle Optionen gewählt, Abschied `0400` da; Bonusrunde ohne Voraussetzung: `BONU_GER_0260` nennt Küche, Savanne, Werbung, Gespräch endet. Trödel-Experte: kein Menü, drei Zeilen (`GLUE_EXP_0500` ff.), wiederholbar.
- Hotspots Glücksrad: Ansehen überall eigene Zeile außer Lichtröhre am Preisstapel (`SYS_ERS_MAX_0090`); die Röhre steht nach der Übergabe weiter im Bild. Benutzen von Leuchtschrift, Pult, Podest, Preisen, Publikum: Ersatzzeilen.
- Zurück ins Testbild: Balken stehen sortiert Weiß, Gelb, Türkis, Grün, Lila, Rot, Blau. Die Graustufen des Minispiels ergeben dagegen Weiß, Gelb, Türkis, Lila, Grün, Blau, Rot (Lila 143 heller als Grün 110, Blau 79 heller als Rot 48). Bild und Minispiel widersprechen sich bei zwei Paaren.

### Rauschen

- Nur als Pixel über „Rauschen am Rand“ im Testbild (als Max dort Ersatzzeile, auch nach R1). Figurenwechsel im Rauschen gesperrt (Klick aufs Max-Porträt ohne Rückmeldung).
- **Flimmer steht im Rauschen als flache Scheibe**: `AnimationPlayer.assigned_animation` = `ploppen_weg`, nicht spielend (letztes Bild der Abgangsgeste aus dem Testbild, `welt_4.gd` Z. 928 `geste_und_weg`). Auch nach dem Laden eines im Rauschen gesicherten Stands in derselben Sitzung. Bild `rauschen_flimmer_als_scheibe.png` (oben vor, unten nach dem Laden).
- Flimmer: Ansehen `RAU_PIX_0220`, Ansprechen vier Optionen, Abschied da (`RAU_PIX_0310`), Gespräch endet. Pixel bleibt beim Ansprechen 120 px entfernt stehen.
- Geisterbilder: Ansehen `RAU_PIX_0030`, Benutzen Ersatzzeile `SYS_ERS_PIX_0320`. Gespäht wird über den „Kriechweg“ links (Auswahl mit 5 Sendern, „Zurück“ erst nach Rollen; „Musikvideo-Friedhof“ steht schon in der Liste). Das leuchtende Tor rechts ist ohne Klickfläche.
- Zweiter Besuch: Gong-Szene (`RAU_NAR_0190` ff.). Verlassen über „Zurück“ oder Rechtsklick in der Auswahl: zurück in Max' Raum, beide Figuren stehen im Raum (Max 515, Pixel 560 im Testbild).
- Entscheidung vom 26.11. (`entscheidungen.md` Z. 265): Rauschen bleibt Raum. R5-W4-16 damit überholt.

### Umschalten, Pausentafel

- Umschalten: zweiter Klick auf Fernbedienung oder „Taste Umschalten“ in der Leiste, Textauswahl der Sender, „Zurück“ erst nach Rollen. Erstes Mal: Flimmers Regel (`RAU_FLI_0050`, drei Blasen, aus dem Off).
- Mitternachts-TV vor R5a: Pausentafel (Nahansicht, gut lesbar: „Mitternachts-TV, Sendebeginn 0:00 Uhr“), danach `FRIE_MAX_0010` „Eine Tafel: ‚Gleich geht's weiter.‘ …“ (dieser Satz steht nicht auf der Tafel) und `FRIE_PIX_0020`. Max bleibt im alten Raum. Kein Hänger.

### Fund außerhalb der Reihe: alter Spielstand überschreibt Laufflächen

Mein erster Lauf stammte vom Kontrollpunkt des Reviews 21.11. In der Sitcom-Küche blieb Max bei x 632 stehen, Banane, Sohn und Tür (x 958 bis 1218) waren unerreichbar. Ursache: Der Spielstand trägt je Raum `walkable_areas.Boden.interaction_polygon`; für `SitcomKueche` stand dort die Graubox-Fläche vom 21.11. (8..632 × 280..356), und sie ersetzt beim Laden die heutige (8..1272). Belege: `staende/alt_w3e_34.json` gegen `welt3_ende.json` (Schlüssel `popochiu/rooms/SitcomKueche/walkable_areas`), im Spiel `lies R.current.get_navigation_path(Vector2(100,310), Vector2(1200,310))` → `[(100,310),(632,310)]` gegen `[(100,310),(1200,310)]` auf dem sauberen Stand. Trifft jeden Spielstand, der vor einer Änderung an einer Lauffläche angelegt wurde (Sebastians eigene Teststände, später jeder Patch). Alles Weitere in dieser Notiz ist auf dem sauberen Stand `welt3_ende` (anfang/) gespielt.

### Sitcom-Küche (vor R3)

- Ankunft 11 Blasen. Offene Schritte laut Spiel: R3, R4a, R4d.
- Keksdose benutzen: `SIT_VAT_0160` „… Mit Mantel und Krawatte.“ (R5-W4-02 erledigt), setzt `W4_BESUCH_BEKANNT`.
- Vater (0390, 0410 bleibt, 0780 Abschied), Sohn (0430, 0450, 0800 Abschied), Mutter (0370, 0470 Abschied): alle Optionen gewählt, jedes Gespräch endet. Alibi-Fragen der Mutter (0320, 0350) sind vor dem Fall nicht da (R5-W4-04 erledigt, Teil Mutter).
- Pfote R3: Stufe 1 `0070`, Stufe 2 `0080`, Stufe 3 `0090` + `0090_2`.
- **Fondue-Käse**: Klickfläche 15 × 12 px bei Raum-x 668–683, y 198–210, liegt hinter Hand und Huhn-Dose des Vaters (steht bei x 700) und ist im Bild nicht zu sehen. Fondue-Topf benutzen: `SYS_ERS_MAX_0030` „Funktioniert nicht.“ Mit Umschalt-Taste erscheint das Etikett „Fondue-Käse“.
- Bananenschale liegt auf dem Esstisch (16 × 11 px), Max sagt „auf dem Boden“ (`SIT_MAX_0240`).
- Applaus-Leuchtkasten zeigt roten Punkt und Kamerasymbol, Max: „Da steht APPLAUS in Großbuchstaben“ (`SIT_MAX_0820`).
- Ansehen im Inventar: Bananenschale und Fondue-Käse (frisch) beide `SYS_ERS_MAX_0050` „Netter Versuch, Max. …“. Banane auf Sohn, Mutter, sich selbst; Käse auf Vater: Ersatzzeilen.

### Savanne: Ankunft, Kommissar; R3; Kommissar als Gast; R4a, R4d

- Ankunft Savanne ohne Eingabe im Lesetempo: 123,5 s. Kommissar: alle Optionen gewählt, Abschied da, Gespräch endet. `W4_KOMMISSAR_FOLGT` wird nach der ersten Option gesetzt.
- **R3 löst sich weiter von selbst**: Weg „Küche (Vater gefragt, `W4_BESUCH_BEKANNT`) → Savanne → Kommissar zur Hyäne befragt (`VERH_MAX_0510` „Dann frag ich mal in der Sitcom nach“) → Umschalten auf Sitcom-Küche“: Besuch-Szene läuft ohne weitere Handlung des Spielers ab (102,6 s im Lesetempo), `W4_R03_GELOEST`, Taste Pause. Der Spieler hat den Kommissar nie ausdrücklich mitgenommen.
- **Kommissar steht in der Küche bei (700,326)**, also auf seinem Savannen-Platz und nicht auf der Marke `kommissar: [330,306]` aus `tools/layout/welt-4.yaml`. Das ist genau vor dem Vater (700,300) und unterhalb des Laufbereichs (y 284–318). Nach F6/F9 und nach Kontrollpunkt-Laden unverändert. Klick auf den sichtbaren Kommissar trifft an 26 von 36 Probestellen den verdeckten Vater; beim Ansprechen stehen Max (700,318), Vater und Kommissar übereinander. Bild `kueche_kommissar_steht_vor_dem_vater.png`, `kueche_gast_dreifach.png`. Ursache nur gelesen: `welt_4.gd` `_besuch_r3` nimmt `k.position`.
- Kommissar in der Küche ansehen: `SYS_ERS_MAX_0210` (Ersatzzeile). Vater bietet nach R3 weiter „Erwarten Sie Besuch?“ (0410).
- F6 bestätigt („GESPEICHERT Platz 13“), F9 lädt in derselben Sitzung: Inventar, Tasten, Gast-Zustand, Scherben wie vorher.
- Mutter-Alibi (0320/0350) jetzt sichtbar → `W4_MUTTER_FONDUE`; Zeitschrift „20:15“ → `W4_R04_A_GELOEST`.
- Gast in andere Sender: Umschalten ins Glücksrad → `W4_SIT_MAX_0660` („… Beim nächsten Umschalten wandert er von selbst zurück …“), `W4_KOMMISSAR_IN_SITCOM = false`; im Glücksrad kein Kommissar; zurück in der Savanne steht er wieder bei (700,326). Kein Hänger.
- R4d: Gerd, Option 0330 jetzt sichtbar → `GLUE_GER_0340` → `W4_R04_D_GELOEST`. Kontrollpunkt `w4a_08_sav_nach_R3_R4a_R4d`.
- Tasten liegen als Gegenstände in der Inventarleiste; eine eigene Tastenleiste gibt es nicht, im Gespräch ist die ganze Leiste weg (Rätseldoku: „Tasten-Leiste ausgegraut“).

### Savanne (R4b, R4c, Überführung)

- Bild selbst angesehen (`sav_links`, `sav_mitte`, `sav_rechts` im Lauf). Kommissar nach dem Gast-Besuch wieder bei (700,326). Ankunft nach Umschalten: Max (319), Pixel (365) und Kommissar (389) stehen eng beieinander, Pixel sitzt vor den Beinen des Kommissars.
- **Max halb aus dem Bild**: Bodenklick bei Bild-x 3 bis 5 führt Max auf Raum-x 3/4, die Figur steht zur Hälfte links außerhalb (`savanne_max_halb_aus_dem_bild.png`). Rechts endet der Laufbereich früher (Max bis x 1200).
- **Klickflächen Löwe und Nashorn** sind schmale Säulen: Löwe x 502–537, y 165–304 bei einem liegenden Tier von x 447–560 (Körper links, Schnauze rechts ohne Fläche, dafür 50 px Fels darüber); Nashorn x 280–319, y 170–330 bei einem Tier von Bild-x 220–375 (`maus 250 285` Kopf und `maus 350 280` Hinterteil: „nichts“; `maus 300 200` über dem Schlagzeug: „Nashorn“). Bild `savanne_klickflaechen_loewe_nashorn.png`.
- Hyäne: Ansehen `SAV_MAX_0350` + `SAV_ERZ_0460` („Fräulein Pokerface“), setzt `W4_POKERFACE`. Ansprechen ohne Menü: 0310, danach immer 0330. Zu früh konfrontiert (Zeitschrift oder Notizbuch über „Zeigen“): `VERH_HYA_0440` „… Solange der Kommissar noch nach Alibis sucht …“, kein Schaden. Käse, Banane, Drehbuch auf Hyäne: Ersatzzeilen.
- Gepard als Max: `VERH_GEP_0120`, Sprint (rund 4,6 s), `VERH_MAX_0130` („liegt er da drüben“: er liegt wieder an seinem Platz direkt neben Max), `W4_GEPARD_LIEGT`, einmalig `VERH_ERZ_0090`. Max kann vorher ohne Reaktion am Geparden vorbeilaufen; der Sprint kommt nur beim Anklicken.
- Als Pixel: Gepard `VERH_PIX_0150` ff. → `W4_GEPARD_VERHOERT`; Flamingos `VERH_FLA_0180` → `W4_R04_B_GELOEST`. Vorher Flamingos als Pixel: `PIXM_PIX_0110` (eigene Zeile), als Max benutzen: `SYS_ERS_MAX_0120` (Ersatzzeile). Verhör lässt sich wiederholen.
- Ansehen mit Rechtsklick als Pixel: es spricht Max (`SAV_MAX_0360`, `0350`, `0310`), wie im Testbild.
- Wasserloch benutzen (`SAV_MAX_0190`, `ERZ_0200`) und Sonnenplatz benutzen (`0220`, `ERZ_0230`) geben die Alibi-Spuren (Flamingos, Drehbuch Seite 14). Sonnenplatz ansehen: `SYS_ERS_MAX_0140` (Ersatzzeile).
- **Drehbuch**: Die Klickfläche (15 × 14 px, Raum 1170–1185/322–336) ist ein weißes Blatt am Boden vor den Füßen des Erzählers. Max sagt „Ein dickes Drehbuch mit Kaffeefleck. Er hält es fest“ (`SAV_MAX_0320`); das dicke Buch mit Fleck steckt sichtbar unter dem Arm des Erzählers, gehört aber zur Figur (Klick dort: Erzähler, als Pixel `SYS_ERS_PIX_0180`, als Max `SYS_ERS_MAX_0230`). Nachdem Pixel das Drehbuch genommen hat, ist das Blatt weg, das Buch steckt weiter unter dem Arm. Bilder `savanne_drehbuch_vorher_…`, `…_nachher_…`. Bekannt als Animationsfund 1229 (Buch bleibt im Arm); die Klickfläche ist neu.
- R4c: Max am Drehbuch `SAV_ERZ_0330`; Pixel `VERH_PIX_0200` ff. → `W4_R04_C_GELOEST`.
- Nashorn (Max): Ansehen 0380, Benutzen 0390/0400/0410. Kiste 0280/0290, 0300. Himmel 0430. Regenwolke 0260. Geier 0370, 0290/0300. Lichtröhre in der Savanne: Benutzen `SAV_MAX_0440`, Ansehen `SYS_ERS_MAX_0070`; der Hotspot liegt über leerem Gras (Schein-Hotspot, R5-W4-12).
- Erzähler ist weder für Max noch für Pixel ansprechbar (Ersatzzeilen).
- Pfote: R4b Stufe 1 `0130`, 2 `0140`, 3 `0150`; R4c Stufe 1 `0160`; R4 Stufe 1 `0700`, 2 `0710`. Wartezeit 30 s / 60 s Spielzeit, dazwischen Wartezeile `9995`.
- **Überführung**: Zeitschrift auf Hyäne → `VERH_MAX_0340` … `VERH_ERZ_0405` („Fräulein Pokerface lacht. Zum ersten Mal seit drei Staffeln.“) … `VERH_ERZ_0430`, Taste Rückspulen, `W4_R04_GELOEST`. Hyäne danach weg. Kontrollpunkt `w4a_12_sav_R4_geloest`.
- Kommissar-Gespräch nach R3 setzt beim Verlassen wieder `W4_KOMMISSAR_FOLGT`; beim Umschalten in die Küche kommt er nicht noch einmal mit (geprüft, Schalter wird zurückgesetzt).
- Notizbuch nach R4: Seite „Ziele“ nur „Opas Auftrag …“ und „Gerade ist nichts offen.“; Seite 2 „Noch keine Regeln notiert.“; Seite 3 Einkaufsliste. Kein Eintrag zu Aussagen, 20:15 oder Pokerface. Pfote: `HINT_PIX_9990` „Nichts mehr offen. … Fernbedienungen sind zum Zappen da.“ Grund (gelesen): `zustand.gd` Z. 174 sperrt Schritte, deren Raum noch nie betreten wurde; R5a, R10a/b, R11a liegen alle in unbetretenen Sendern.
- **Notizbuch sperrt das Spiel nicht**: Bei offenem Notizbuch gehen Klicks auf die Seite durch in den Raum (Hyäne antwortet, `W4_REDEN_HYAENE` zählt hoch), die Inventarleiste lässt sich öffnen, Gegenstände lassen sich nehmen und benutzen, die Sender-Auswahl öffnet sich hinter dem Buch. Bild `notizbuch_offen_spiel_laeuft_dahinter_weiter.png`.
- Rechtsklick auf eine Figur mit Gegenstand in der Hand: nichts passiert, der Gegenstand bleibt in der Hand; der nächste Bodenklick legt nur ab.

### Pausentafel (zweiter Versuch, mit Käse und Banane)

- Umschalten auf Mitternachts-TV nach R4: Tafel, `FRIE_MAX_0010`, `FRIE_PIX_0020`, dann `W4_KAESE = leuchtend`, `W4_BANANE = faulig`, `FRIE_PIX_0400`, `FRIE_MAX_0390`, `FRIE_MAX_0030` („In der Programmzeitschrift steht: Mitternacht. …“, guter Wegweiser). Die Genre-Wirkung tritt also schon an der Tafel ein, obwohl Max den Friedhof nicht betritt (`W4_MAX_RAUM` bleibt savanne).

### Friedhof (R5a, R5b)

- Zeitschrift „Mitternachts-TV“ → `FERN_MAX_0180`, `W4_R05_A_GELOEST`, Ankunft (5 Blasen).
- **Ein Zombie statt sechs**: Erzähler „Sechs Zombies tanzen im Gleichschritt und versperren den Weg zum Gittertor“ (`FRIE_NAR_0040_2`), Max „Sechs Zombies im selben Takt“ (`0100`), „Einer verbeugt sich dabei“ (`0090`). Im Raum steht ein einzelner Zombie rechts neben der Tanzfläche (480,300), das Tor dahinter ist frei zu sehen. Nur im Minispiel stehen sechs auf der Fläche.
- **Rückspulen ohne sichtbare Wirkung** (berichtigt, siehe „Nachgeprüft“ am Ende: im Lesetempo ist die Geste zu sehen): `FRIE_MAX_0200` „Die Zombies laufen rückwärts in ihre Gräber …“, `0210` „Alle liegen“; der Zombie steht unverändert da (`frie_tanz1` im Lauf).
- **Nach dem Sieg** sagt Pixel „Sie liegen übereinander wie ein Haufen Wäsche, und der Weg ist frei“ (`FRIE_PIX_0270`); das Tor steht offen, der Zombie steht weiter in Tanzpose an seinem Platz. Bild `friedhof_ein_zombie_vor_und_nach_R5.png`.
- Zombie ansehen: `SYS_ERS_MAX_0120` (Ersatzzeile). Zombies (Hotspot) ansehen `0100`. Tor vorher: `0070`, benutzen `ZOM_0080`/`MAX_0090`. Gräber `0120`, Discokugel `PIX_0140`, Fliesen `0110`, Mond `0160`, Scheinwerfer `0180`, Nebel `0170`; Benutzen jeweils Ersatzzeilen.
- Schein-Hotspots „Bananenschale auf Mitternachts-TV“ und „Fondue-Käse auf Mitternachts-TV“ (je 20 × 16 px auf leeren Fliesen, `friedhof_schein_hotspot_bananenschale.png`): Ansehen gibt die Genre-Zeile, Benutzen Ersatzzeile.
- Pfote R5b: Stufe 1 `0230`, 2 `0240`, 3 `0250` (nennt Zeigermitte und Flimmers Angebot).
- Tanz: Start über Fliesen, Zombies oder Zombie. Runde ohne Eingabe verloren: `FRIE_MAX_0280` „Ich war im Takt. Ausgerechnet.“ (obwohl kein Schritt gemacht wurde). Zweite verlorene Runde: `0290`, Flimmer `0300`, Auswahl Ja/Nein. „Nein“ → `0320`, weiter spielbar. Knopf „Ohne Rhythmus spielen“ steht im Minispiel.
- **Fehlzähler nach Laden**: nach zwei Fehlversuchen F6, F9, eine Runde verloren → wieder `0280` (erster Fehlversuch). Wie am 21.11. beschrieben, unkritisch.
- Gewonnen habe ich nur in Zeitlupe (Tempo 0,25, Hilfsskript `werkzeuge/w4a_tanz.py` liest die Phase und klickt in der Mitte): 8 Treffer in Folge, `FRIE_MAX_0260` … `W4_R05_GELOEST`. In Echtzeit kann die Fernsteuerung nicht im Takt klicken; die Schwierigkeit in Spieltempo ist damit nicht beurteilt.
- Größen: Max 151 px (y 330), Zombie 145 px (y 300), Grabsteine rund 60 px. Passt.
- Kontrollpunkte `w4a_13_friedhof_anfang`, `w4a_14_friedhof_zurueckgespult`, `w4a_15_friedhof_R5_geloest`.

### R11a und Bonusrunde (R9)

- Zeitschrift „Dr. Werbepause …“ → `FERN_MAX_0190`, `W4_R11_A_GELOEST`, Ankunft Werbespot-Set (11 Blasen, Countdown, `WERB_PIX_0510` „… Lass ihn umschalten“). Umschalten ins Glücksrad geht sofort.
- Pfote R9 Stufe 1: `HINT_PIX_0330` „Gerd fragt nach Dingen aus anderen Sendern. Du warst überall schon. …“ (neu gefasst).
- Bonusrunde über Gerd, Option 0010. Auswahl wieder nur „Antwort A/B/C“ plus „Moment. Ich muss kurz was nachsehen.“; Frage und Antworttexte sind weg, sobald die Auswahl steht.
- „Moment …“ → `BONU_MAX_0150`, Gerds Eigenwerbung (`0160`), **Nahansicht der Programmzeitschrift geht auf** (schließt mit X oder Esc, nicht mit Klick ins Bild), dann `BONU_GER_0190`, einmalig `BONU_PIX_0200`, Frage neu. Prüffund 240 damit umgesetzt.
- **Frage 1, falsche Antworten vertauscht**: Klick auf „Antwort A“ (Lasagne) → `BONU_GER_0070` „Die Folge fiel nie aus! …“; Klick auf „Antwort C“ (Folge fiel aus) → `BONU_GER_0060` „Lasagne? Das hätte die Hyäne auch gesagt!“. Zweimal nachgestellt. Ursache (gelesen): `welt_4.gd` Z. 83 und Z. 1489 (`falsch[0] if wahl == (f[1] + 1) % 3`); bei richtiger Antwort B ist `(1+1)%3` = C. Frage 3 stimmt (A → `0130`, B → `0140`).
- Frage 2 falsch: `BONU_GER_0100` „… Schalten Sie rüber, hören Sie zu, kommen Sie wieder!“; die Hyäne ist nach R4 weg, zuhören geht nicht mehr. Die Antwort fiel aber in der Überführung (`VERH_ERZ_0405`).
- Während der Auswahl und während der Textzeilen der Runde: F6 und Esc ohne Wirkung, Klick auf den Einstellungsknopf blättert nur den Text weiter. Die Runde lässt sich also nicht mittendrin speichern (kein kaputter Zwischenstand).
- Drei richtig → `BONU_GER_0210` ff., Splitscreen-Adapter, `W4_R09_GELOEST`, Gespräch endet. Danach wieder „Offene Rätselschritte: -“ und Pfote `9990`, weil der Spukhaus-Keller noch nie betreten wurde. Kontrollpunkt `w4a_17_glueck_R9_geloest`.

**Durchspielbarkeit meines Teils: R1, R2, R3, R4a–d, R4, R5a, R5b, R11a, R9 mit echten Klicks gelöst, ohne im Klickweg nachzuschlagen** (einmal nachgeschlagen wegen des Laufweg-Problems am alten Spielstand, siehe oben; der Tanz nur in Zeitlupe).

## Fortsetzung (zweiter Prüfer, Lauf `/home/user/lauf/w4a-2`, Rohnotizen)

### Speichern und Laden

**R3 (Kommissar folgt / Kommissar als Gast).** Ausgang `w4a_06_sav_kommissar_geredet` (Savanne, `W4_KOMMISSAR_FOLGT`, R3 offen).
- Pausemenü → Speichern Platz 1 (Savanne, vor R3). Umschalten in die Küche, Besuch-Szene, R3 gelöst, Kommissar Gast. Pausemenü → Speichern Platz 2.
- `fs stop`, `fs start` ohne `frisch`, „Fortsetzen“: `GELADEN Platz 2`, Küche, Max (619,300), Pixel (664,300), Kommissar (700,326), Vater (700,300), Mutter, Sohn; Scherben-Hotspot da, Keksdose unsichtbar, Bananenschale und Käse im Raum unsichtbar und im Inventar; 14 Gegenstände samt `taste_umschalten`, `taste_pause`; Schalter und offene Schritte (R4a–d) wie vor dem Speichern.
- Danach angesprochen: Vater (0410 „schon gewählt“, Abschied 0780, endet), Mutter (0320, 0350 neu sichtbar, 0470, endet; 0320 gewählt → `W4_MUTTER_FONDUE`), Sohn (keine Option mehr: `SYS_PLA_MAX_0050`, `ABS_SOH_0070`, frei), Kommissar (fünf Optionen, alle „schon gewählt“, Abschied 0100, endet). Kein Hänger.
- Pause → „Hauptmenü“ (zweimal): Godot beendet sich, Neustart scheitert mit `Unknown display driver 'X11'` (Fund des Finale-Prüfers, `fi.md`; hier nur bestätigt, `w4a-2/godot.log`).
- Neu gestartet, Hauptmenü → „Laden“ → Platz 2: derselbe Zustand wie oben.
- In laufender Sitzung Pausemenü → „Laden“ → Platz 1 (älter): Savanne, Kommissar (700,326), `W4_KOMMISSAR_FOLGT` gesetzt, `W4_KOMMISSAR_IN_SITCOM`, `W4_KEKSDOSE_KAPUTT`, `W4_R03_GELOEST` weg, `taste_pause` nicht im Inventar, R3 wieder offen.
- F6 (Platz 13), dann Umschalten auf „Musikvideo-Friedhof“ (Pausentafel, Käse leuchtend, Banane faulig), Umschalten ins Glücksrad, F9: Savanne, `W4_KAESE`/`W4_BANANE`/`W4_GENRE_GEMERKT` wieder weg, `W4_KOMMISSAR_FOLGT` wieder da. Von dort Umschalten in die Küche: Besuch-Szene, `taste_pause`, `W4_R03_GELOEST`. **In Ordnung.**
- Nebenbei: Mit `W4_KOMMISSAR_FOLGT` ins **Glücksrad** umgeschaltet: Schalter wird still gelöscht, kein Kommissar, keine Zeile. Auf „Musikvideo-Friedhof“ (Pausentafel): Schalter bleibt (kein Senderwechsel).
- Beim „Fortsetzen“ und „Laden“ aus dem Hauptmenü meldet das Spiel kurz `RAUM wohnzimmer`, dann den echten Raum (rund 2 s bis frei); nicht als Bild geprüft.

**R4 (Savanne).** Ausgang `w4a_08` (R4a, R4d gelöst). Max klickt den Geparden (Sprint, `W4_GEPARD_LIEGT`), Pixel verhört ihn (`W4_GEPARD_VERHOERT`): Pausemenü → Speichern Platz 3 (zwei von vier, Pixel aktiv bei 134,335, Max bei 167,341). Pixel nimmt das Drehbuch (R4c; das Drehbuch landet in Max' Besitz, Max steht danach bei 1160,335 neben dem Erzähler): Speichern Platz 4.
- `fs stop`, `fs start`, „Fortsetzen“: `GELADEN Platz 4`, Savanne, **Pixel als aktive Figur** bei (1250,335), Max (1160,335), alle acht Tiere und Kommissar an ihren Plätzen, Gepard in der Variante „liegt“, Prop Drehbuch unsichtbar, Drehbuch im Besitz von Max, offene Schritte nur R4b. Als Max den Kommissar angesprochen: Optionen alle „schon gewählt“, Abschied, Gespräch endet.
- In laufender Sitzung Pausemenü → Laden Platz 3 (älter): Pixel (134,335), Max (167,341), Drehbuch wieder als Prop im Raum und nicht im Besitz, R4b und R4c offen, Gepard liegt (Bild `w4a-2/fotos/sav_geladen_p3.png` angesehen). Von dort R4b (Pixel auf Flamingos), R4c (Pixel aufs Drehbuch), Überführung (Zeitschrift auf Hyäne) zu Ende gespielt: `taste_rueckspulen`, `W4_R04_GELOEST`. **In Ordnung.**
- Pfote am Friedhof vor R4 (über die Zeitschrift „Mitternachts-TV“ sofort erreichbar): `HINT_PIX_0910` „Die Zombies kriegst du nur von vorn. Also von vorher. Dafür fehlt dir eine Taste, und die hat jemand, der Beweise sammelt.“ Passt.
- Gast-Proben: Kommissar als Gast, dann über die Zeitschrift ins Werbespot-Set und (zweiter Versuch) auf Mitternachts-TV: jeweils `SIT_MAX_0660`, `W4_KOMMISSAR_IN_SITCOM = false`, kein Kommissar im Zielraum, kein Hänger. Die Zeitschrift bietet alle fünf Sendungen von Anfang an.

### Timing (Fortsetzung)

- **Überführung der Hyäne**: Klick bis frei 120,6 s im Lesetempo (Tempo 1, `filme/ueberf2`), 14 Blasen. Esc überspringt: 5 s, Endzustand gleich (`taste_rueckspulen`, `W4_R04_GELOEST`, Hyäne weg).
- Kamera schwenkt in der Szene zu den Sprechern (Kommissar x=380, Erzähler x=640). **Nach der Erzähler-Zeile `VERH_ERZ_0405` bleibt die Kamera rechts stehen (x=640)**: Der Kommissar läuft links aus dem Bild, rund 14 s lang ist nur Nashorn und Erzähler zu sehen, die Abführung der Hyäne (`_hyaene_abgang`, `welt_4.gd` Z. 1812–1826) findet außerhalb des Bildes statt, dann kommt der Kommissar zurück. Die Tasten-Übergabe (`VERH_KOM_0410`) geht an Max, der 525 px weiter links außerhalb des Bildes steht. Beleg `savanne_abfuehrung_der_hyaene_ausserhalb_des_bildes.png` (Bildfolge alle 2 s).

**R5 (Friedhof).** Ausgang `w4a_13_friedhof_anfang`: Pausemenü → Speichern Platz 5 (vor dem Rückspulen). Rückspulen (`W4_ZOMBIES_START`), Speichern Platz 6.
- `fs stop`, `fs start`, „Fortsetzen“: `GELADEN Platz 6`, Friedhof, Max (320,330), Pixel (365,330), Zombie (480,300), `W4_ZOMBIES_START` gesetzt, `W4_KAESE=leuchtend`, `W4_BANANE=faulig`, 16 Gegenstände samt drei Tasten und Drehbuch, R5b offen. Tanz startet (`FRIE_MAX_0240`).
- Von Platz 6 zu Ende gespielt: zwei Runden verloren (`0280`, `0290`), Flimmers Angebot, „Ja“ → `0330` … `W4_R05_B_GELOEST`, `W4_R05_GELOEST`. In Ordnung.
- **Knopf „Ohne Rhythmus spielen“ ist tot.** `klick 495 294` (auf den Knopf, Fernsteuerung meldet „Oberfläche Knopf ‚Ohne Rhythmus spielen‘“): Rückmeldung „✗ Im Takt“, `S.minispiel.ohne_rhythmus` bleibt `false`, Runde läuft weiter; dreimal nachgestellt, Tempo 1. Ursache (gelesen): `game/oberflaeche/minispiel_tanz.gd` Z. 172–181 `_input` fängt jeden Linksklick ab (`set_input_as_handled()`, `auftreten()`), solange die Runde läuft, der Knopf (Z. 91–97, `FOCUS_NONE`) bekommt den Klick nie; `_ohne_rhythmus` (Z. 135) wirkt außerdem nur bei laufender Runde. Bild `friedhof_tanz_knopf_ohne_rhythmus_zaehlt_als_schritt.png`. Der Knopf war die Umsetzung von Prüffund 395.
- **Laden bei offener Auswahl lässt die alte Szene weiterlaufen.** (1) Flimmers Angebot (Ja/Nein) offen, `taste esc` (Pausemenü geht auf), Laden Platz 5 (vor dem Rückspulen): `GELADEN Platz 5`, LAGE bleibt `menue` mit denselben zwei Optionen, `W4_ZOMBIES_START` = false. „Ja“ → `W4_R05_GELOEST` im geladenen Stand, ohne zurückzuspulen. (2) Quiz R2, Frage 1 offen, Pausemenü → Laden Platz 1 (Savanne, vor R3): Savanne wird geladen, die Auswahl „Antwort A/B/C“ steht weiter im Bild; A, B, C gewählt: Gerd spricht in der Savanne das ganze Quiz samt Preisübergabe (`GLUE_GER_0080` … `0270`), kein Hänger, keine doppelten Gegenstände. Auch F6 speichert bei offener Auswahl (`GESPEICHERT Platz 13` während Flimmers Angebot).
- **Spielstand mitten im Quiz (R2).** Bei offener Frage 1 Pausemenü → Speichern Platz 7. Später geladen (ohne offene Auswahl): Max steht frei im Glücksrad, R2 offen, keine Frage. Gerd ansprechen: normales Gespräch (0310, 0360, 0380, 0400, 0010); „Ich bin bereit für die Bonusrunde“ → `BONU_GER_0260` „… Sehen Sie sich um! In der Küche, in der Savanne, in der Werbung!“ (ohne Fernbedienung unerreichbar). Pfote R2 Stufe 1 `HINT_PIX_0040` nennt den Neustart nicht. Das Quiz beginnt erst wieder, wenn Max ins Testbild geht und zurückkommt (`nach_uebergang_gluecksrad`, `welt_4.gd` Z. 974–978). Keine Sackgasse, aber sie sieht so aus.
- Pfote im Quiz-Stand: Stufe 1 `HINT_PIX_0040`, Stufe 2 `0050`, Stufe 3 `0060` (nur die Antworten); keine Stufe sagt, wie das Quiz wieder anfängt.

**R9 (Bonusrunde).** Ausgang `w4a_16_glueck_vor_R9`; älterer Stand `w4a_15_friedhof_R5_geloest` auf Platz 8, „vor R9“ auf Platz 9.
- `fs stop`, `fs start`, „Fortsetzen“: `GELADEN Platz 9`, Glücksrad, Max (290,298), Pixel (335,298), Gerd, Experte; R9 offen; 16 Gegenstände, in der Leiste 9 plus Pixel sichtbar. Gerd: 0310, 0360, 0380 neu, 0400 „schon gewählt“, 0010. Bonusrunde von dort gelöst (Splitscreen-Adapter, `W4_R09_GELOEST`).
- **Frage 1 vertauscht, nachgestellt:** „Antwort A“ (Lasagne) → `BONU_GER_0070` „Die Folge fiel nie aus! …“, „Antwort C“ (fiel aus) → `BONU_GER_0060` „Lasagne? Das hätte die Hyäne auch gesagt! …“.
- Älterer Stand in laufender Sitzung (Pausemenü → Laden Platz 8, Friedhof nach R5, R11a offen): Umschalten ins Glücksrad, Gerd, „Ich bin bereit für die Bonusrunde“ → `BONU_GER_0260` (Voraussetzungen fehlen), Gespräch endet. Zeitschrift → Werbespot-Set (`W4_R11_A_GELOEST`), zurück ins Glücksrad, Gerd: **die Option 0010 ist weg** (Optionen 0310, 0360, 0380, 0400). Alle gewählt: `SYS_PLA_MAX_0010`, `ABS_GER_0010` „… Ich habe keine Fragen mehr übrig!“. `lies [D.GerdGlueck.get_option("0010").used, D.GerdGlueck.option_sichtbar("0010"), R3, R4, R11a, R9]` → `[true, false, true, true, true, false]`. Glücksrad, Podest, Pult anklicken: nichts. Pfote R9 Stufe 1 bis 3 (`HINT_PIX_0330`, `0340`, `0350`) nennen nur die Antworten.
- **Saubere Nachstellung:** frischer Start, `stand holen w4_02_nach_R2` (Klickweg-Stand direkt nach R2), Gerd ansprechen: fünf Optionen, darunter 0010. `option 0010` → `BONU_GER_0260`, Gespräch endet. Gerd wieder ansprechen: vier Optionen, 0010 fehlt. Pausemenü → Speichern Platz 10, `fs stop`, `fs start`, „Fortsetzen“: 0010 fehlt weiter (`used` = true). Ursache (gelesen): `cq_dialog.gd` Z. 51–66 blendet jede schon gewählte Option aus, die nicht „(bleibt)“ oder „beendet“ ist; im Bauplan hat 0010 `bleibt: false` (`docs/skript/welt-4.md` Z. 677 „Option Gerd; Voraussetzungen erfüllt“); `option_gerd_glueck_0010` (`welt_4.gd` Z. 1613–1616) weist nur ab. Ohne R9 kein Splitscreen-Adapter, ohne ihn weder R6 (Genre-Tür) noch R13. **Sackgasse, mit einem Klick direkt nach R2 erreichbar.** Beleg `R9_bonusrunde_option_verschwindet.txt`. Am 21.11. stand hier „Option immer sichtbar, keine Sackgasse“ (`05-welt-4.md` Z. 117).
- Inventarleiste: 9 Plätze plus Pixel (fest links), Pfeile links (115,24) und rechts (549,24) blättern um je einen Gegenstand; ein neuer Gegenstand ist nach dem Erhalt sichtbar (Leiste springt ans Ende). Mit 13 sichtbaren Gegenständen sind Kochlöffel, Kekse, Sonnenbrille links weggeblättert und mit drei Klicks erreichbar. Pfeile dunkelgrau auf dunkelblau, 14 px breit (`w4a-2/fotos/inv_vgl.png`).

**Rauschen (Pixel aktiv).** `w4a_rauschen`, Pausemenü → Speichern Platz 11, `fs stop`, `fs start`, „Fortsetzen“: Rauschen, Pixel (320,330) aktiv, Flimmer (200,330), „Wechsel möglich: false“, `W4_MAX_RAUM=testbild`, `W4_RAUSCHEN_BESUCHE=1`. Flimmers Animation nach dem Neustart `flackern`, spielend (die „Scheibe“ aus der Rohnotiz tritt also nur in der Sitzung auf, in der Pixel aus dem Testbild kam). Flimmer angesprochen (vier Optionen, Abschied, endet), Kriechweg → „Sitcom-Küche“: `RAU_PIX_0080` (Pixel späht nur, reist nicht). In laufender Sitzung Laden Platz 10 (Glücksrad, Max aktiv) und zurück Platz 11: jeweils richtige Figur aktiv, Flimmer `flackern`. In Ordnung.

**Regel des Spiels (gelesen, `spielstand.gd` Z. 62–69, `spiel.gd` Z. 184, 206–209):** Während eines Popochiu-Gesprächs (`D.current_dialog`) und in Szenen geht das Pausemenü nicht auf, F6 wird aufgeschoben, F9 abgelehnt. Auswahlmenüs außerhalb eines Gesprächs (Quiz R2, Flimmers Angebot, Senderliste, Zeitschrift, Flimmer im Rauschen) zählen nicht als „beschäftigt“: Pausemenü, Speichern, Laden und F6 gehen, `pause_laden` prüft nichts. Im Spiel bestätigt: Bei offenem Gerd-Gespräch öffnet `taste esc` kein Pausemenü; bei offener Quizfrage und bei Flimmers Angebot öffnet es sich.

### Pixel als Spielfigur

- Küche (Rohdaten des Vorgängers, `w4a-1/verlauf.txt` Z. 8489–8635): Pixel kommt überall hin (x 319 bis 1120). Eigene Zeilen an Keksdose (`PIXM_PIX_0230`), Vater (`0020`), Mutter (`0030`), Sohn (`0040`); Käse und Banane „Ich trage nichts. Ich werde getragen.“ (`0290`); Topf, Skateboard, Durchreiche, Tür: Ersatzzeilen.
- Glücksrad: Gerd `PIXM_PIX_0010` (eigen), Experte, Rad: Ersatzzeilen. **Ausgang „Testbild“ als Pixel: Ersatzzeile `SYS_ERS_PIX_0250`**, kein Raumwechsel.
- Friedhof (zurückgespult): Zombie `PIXM_PIX_0120` „Er hat mich hochgehoben und mit mir getanzt …“ (zu sehen ist nichts davon), Fliesen, Zombies, Gräber, Ausgang: Ersatzzeilen; Rechtsklick auf den Zombie: Ersatzzeile. Der Tanz startet als Pixel nicht.
- Als Pixel ist die Inventarleiste leer (alles gehört Max): **Umschalten geht als Pixel nicht**, auch die Zeitschrift nicht. Figurenwechsel über Porträt und Tab geht in allen drei Räumen; beim Zurückwechseln steht Max neben Pixel (Friedhof: Max von 390 nach 178 mitgelaufen).

### Fehlende Proben (Reihenfolgen)

- **Savanne vor Sitcom, Kommissar vor dem Wissen um den Besuch** (`w4a_02_nach_R2` → Umschalten Savanne, Küche nie betreten): Kommissar alle vier Fragen gewählt; nach 0010 `W4_KOMMISSAR_FOLGT = true`, obwohl `W4_BESUCH_BEKANNT` fehlt; `VERH_KOM_0520` „… Ich gehe nicht in Sitcoms. … Außer, eine Spur führt hinein. Dann muss ich.“ Umschalten in die Küche: `W4_KOMMISSAR_FOLGT = false`, **der Kommissar bleibt in der Savanne**, Ankunftsszene der Küche normal, R3 offen. Keine Zeile sagt, warum er nicht mitkam. Kontrollpunkt `w4a2_sav_vor_sitcom`.
- Pfote in dieser Lage in der Küche: R3 Stufe 1 `HINT_PIX_0070`, Stufe 2 `0080`, Stufe 3 `0090` + `0090_2` („Benutz erst die Keksdose … Dann rede in der Savanne mit dem Kommissar und schalte gleich danach zurück in die Küche.“). In der Savanne: R4b Stufe 1 `0130`. Die Pfote richtet sich nach dem Raum.
- **Kommissar folgt, Umschalten in einen anderen Sender**: Glücksrad → Schalter still gelöscht, er bleibt; Mitternachts-TV über die Zeitschrift → ebenso (`W4_KOMMISSAR_FOLGT = false`), Friedhof ohne Kommissar.
- **Kommissar als Gast, dann Zeitschrift „Dr. Werbepause“ bzw. „Mitternachts-TV“**: siehe oben, er wandert zurück, kein Hänger.
- **Friedhof zuerst, Käse und Banane danach**: `w4a2_sav_vor_sitcom` → Zeitschrift „Mitternachts-TV“ (R5a, Ankunft Friedhof ohne Käse und Banane) → Umschalten Küche (erste Ankunft dort) → Käse und Banane genommen → Umschalten „Musikvideo-Friedhof“: `W4_KAESE = leuchtend`, `W4_BANANE = faulig`, `FRIE_PIX_0400`, `FRIE_MAX_0390`. Die Verwandlung hängt am Betreten, nicht am ersten Besuch (`_genre_anwenden`, `welt_4.gd` Z. 741–761, gelesen). Der Fall „erst nach gelöstem R5“ ist damit nur über den Code gedeckt, nicht gespielt.
- **Volle Leiste**: in meinem Teil höchstens 16 Gegenstände (13 in der Leiste); Blättern siehe oben. Die 22 Gegenstände am Ende von Welt 4 nicht nachgestellt.

### Esc bei langen Szenen (Fortsetzung)

- Ankunft in der Savanne (im Lesetempo 123 s): Esc nach der ersten Erzählerzeile überspringt den Rest in rund 3 s. Zustand danach gleich wie ohne Esc (Kommissar am Platz, Erzähler rechts im Gras, `W4_SAVANNE_BESUCHT`, dieselben Gesprächsoptionen).
- Besuch-Szene in der Küche (R3, 103 s): Esc überspringt. Zustand gleich (Scherben am Boden, Fernbedienungstaste im Inventar, R3 gelöst, Kommissar als Gast), **bis auf den Vater**: nach Esc hält er die Dose weiter in der Hand (Animation `idle` statt `idle_leer`). Ohne Esc und nach dem Laden eines Spielstands ist die Hand leer. Beleg `kueche_vater_haelt_dose_nach_esc_links_ohne_esc_rechts.png`. Gelesen: `welt_4.gd` Z. 836–857 (`_dose_zerspringt` setzt `idle_leer` innerhalb der Szene, beim Überspringen fällt der Schritt weg).
- Überführung der Hyäne: siehe oben (120,6 s, Esc 5 s, Endzustand gleich).

### Kommissar folgt (Regel, beobachtet)

- `W4_KOMMISSAR_FOLGT` gilt nur für den direkten Weg Savanne → Sitcom. Wer mit folgendem Kommissar erst in einen anderen Sender schaltet (Werbespot, Mitternachts-TV, Glücksrad), verliert ihn ohne eine Zeile: er steht wieder in der Savanne, das Gespräch „Kommen Sie mit“ muss neu geführt werden. Kein Hänger, aber auch kein Wort dazu.

### Größenverhältnisse Küche (ganze Breite, Bild `kueche_ganze_breite_alle_figuren.png`)

Gemessen im Bild (sichtbare Höhe in Bildschirm-Pixeln, Fuß bis Scheitel):

| Figur | Höhe | zu Max |
|---|---|---|
| Max | 141–148 (je nach Tiefe) | 1,00 |
| Vater | 149 | 1,03 |
| Mutter | 147 | 1,01 |
| Sohn | 146 | 1,00 |
| Kommissar (Gast, y 326) | 157 | 1,08 |
| Pixel | 47 | 0,33 |
| Tür | rund 195 | 1,32 |
| Kühlschrank | rund 145 | 1,0 |
| Theke | rund 83 | 0,57 |
| Esstisch | rund 70 | 0,48 |

Urteil: Die Familie passt zueinander und zum Raum (Theke auf Hüfthöhe, Tisch auf Oberschenkelhöhe, Tür ein Drittel höher als Max). Der Sohn ist als Teenager genauso groß wie Max und die Eltern, das fällt kaum auf. Der Kommissar wirkt als Gast einen halben Kopf größer als alle anderen, weil er als Einziger ganz vorn an der Bühnenkante steht (y 326) und dieselbe Skala 0,80 hat wie Max vorn. Pixel ist mit einem Drittel von Max groß für eine Katze (reicht bis über das Knie), aber in allen Räumen gleich. Stil und Kanten passen zum Hintergrund, keine Lichtkante, keine Löcher gesehen.

### Größenverhältnisse Savanne (ganze Breite, Bild `savanne_ganze_breite_alle_figuren.png`)

| Figur | Höhe im Bild | zu Max in gleicher Tiefe | Eindruck |
|---|---|---|---|
| Max | 144 (hinten) bis 159 (vorn) | 1,00 | |
| Kommissar | 153 | 1,0 | passt |
| Erzähler (hockt) | 122 | 0,77 | passt, hockend |
| Gepard (sitzt) | 85 | 0,59 | passt |
| Hyäne (sitzt) | 95 | 0,66 | eher groß, geht |
| Flamingos | 59 | 0,41 | klein: Kopf auf Höhe von Max' Hüfte, kaum höher als der Rücken der sitzenden Hyäne |
| Löwe (liegt vor dem Felsen) | 90 hoch, 111 breit | 0,6 | passt |
| Nashorn | 91 hoch, 156 breit | 0,57 | **zu klein**: der Rücken reicht Max bis zur Hüfte, das Tier ist so lang wie Max hoch. Ein Nashorn wäre an der Schulter fast so hoch wie Max |
| Geier (auf dem Ast) | 69 | – | passt |
| Pixel | 47–50 | 0,33 | wie überall |

Urteil: Linke Hälfte stimmig (Gepard, Hyäne, Löwe). In der rechten Hälfte ist das Nashorn deutlich zu klein (Wirkung: Pony), wenn Max direkt daneben steht; aus der Entfernung fällt es weniger auf. Die Flamingos sind klein, stehen aber hinten im Wasserloch, das geht als Tiefe durch. Stil einheitlich, die Tiere sitzen sauber auf dem Boden (Schatten vorhanden). Schlagzeug und Kiste hinter dem Nashorn passen in der Größe zu Max.

### Größenverhältnisse Testbild, Rauschen, Glücksrad (Bild `testbild_rauschen_gluecksrad_alle_figuren.png`, von links nach rechts)

| Raum | Figur oder Gegenstand | Höhe im Bild | zu Max |
|---|---|---|---|
| Testbild | Max (y 320, Skala 0,84 / y 268, Skala 0,75) | 155 / 139 | 1,00 |
| Testbild | Pixel | 51 | 0,33 |
| Testbild | Flimmer (560,300), Skala 0,80 | 43 | 0,28 |
| Testbild | Tür zum Glücksrad (x 62–117, y 100–252) | 152 | 1,14 gegen Max an der Rückwand (rund 133) |
| Testbild | Farbbalken | rund 210 hoch, 50 breit | 1,4 |
| Rauschen | Pixel (Spielfigur, Max ist nicht im Raum), Skala 0,94 | 57 | – |
| Rauschen | Flimmer | 51 | 0,9 gegen Pixel |
| Rauschen | Lichttüren links und rechts | rund 195 | 3,4 gegen Pixel (entspricht 1,12 gegen Max bei gleicher Skala) |
| Glücksrad | Max, Skala 0,94 | 174 | 1,00 |
| Glücksrad | Gerd Glück (mit Tolle) | 189 | 1,09 |
| Glücksrad | Trödel-Experte | 184 | 1,06 |
| Glücksrad | Pixel | 57 | 0,33 |
| Glücksrad | Türrahmen zum Testbild (x 30–100, y 105–305) | 200 | 1,15 |
| Glücksrad | Moderationspult | 105 | 0,60 |
| Glücksrad | Glücksrad (Scheibe) | rund 140 Durchmesser | 0,8 |

Urteile:

- **Testbild:** stimmig. Tür und Balken passen zu Max, Flimmer ist so groß wie die Katze, alle stehen sauber auf dem Boden. Nichts zu beanstanden.
- **Rauschen:** stimmig. Der Raum ist nur für Pixel gebaut; Türen so hoch, dass Max hindurchpasste. Flimmer und Pixel fast gleich groß. Die vier Schattenbilder an der Rückwand (Rad, Löwe, Grabstein, Hochhaus) sind gut zu erkennen.
- **Glücksrad:** Figuren sind hier ein Fünftel größer als in der Küche (Max 174 statt 141–148 Pixel, fast die halbe Bildhöhe). Das wirkt wie eine nähere Kamera und passt zur Bühne; Gerd und der Experte sind etwas größer als Max, glaubwürdig. Eine Kleinigkeit: Gerd steht mit den Beinen **vor** seinem Pult (das Pult ist Teil des Hintergrunds, seine Hose und Schuhe liegen darüber), es sieht aus, als stünde er im Pult. Auch Pixel sitzt halb im Pult.

### Englisch (Sprache im Pausemenü umgestellt, Fotos in Fenstergröße angesehen)

Weg: Pausemenü → Optionen → Reiter „Spiel“ → Sprache → English. Nach der Auswahl springt das Menü auf den Reiter „Audio“ zurück (Kleinigkeit, gehört zur Oberfläche).

| Stelle | Ergebnis |
|---|---|
| Programmzeitschrift (Nahansicht) | Eigenes englisches Bild (`grafik/nahansichten/programmzeitschrift_en.png`), vollständig übersetzt. Drei Mängel, alle auch im deutschen Bild: (1) Die Buchstabenfolge „ck“ ist so eng gesetzt, dass man „dk“ liest: „Ludky Wheel“, „Gerd Ludky“, deutsch „Glüdks-rad“, „Gerd Glüdk“; „Docu“ liest sich als „Doau“. (2) Die Reiter „SITCOM“, „ANIMAL“, „SPOOKY“ (deutsch „SITCOM“, „GRUSEL“) stoßen an den Rand oder sind angeschnitten. (3) Das große Feld oben links (Testbild) ist weiter leer (Prüffund 181, weiterhin offen). Nur englisch: im Heft steht „Gerd **Lucky**“ und „**C**api-tolis“, überall sonst im englischen Spiel „Gerd Glück“ und „Kapitolis“ (Senderauswahl, Sprechtexte). Beleg `programmzeitschrift_schrift_ck_wie_dk_de_oben_en_unten.png`. |
| Senderauswahl | „Sitcom kitchen“, „Savannah“, „Music video graveyard“, „Kapitolis“, „Advert set“, „Back“ (bei sechs Zeilen erst nach Rollen sichtbar, wie deutsch). Sauber. |
| Quiz (R2) | Gerd nennt Frage und Antworten, Auswahl „Answer A/B/C“ (wie deutsch). `W4_GLUE_GER_0045` englisch: „Efficient! … Four syllables for the price of three!“ – „efficient“ hat drei Silben, der Witz geht nur deutsch auf (ef-fi-zi-ent). |
| Bonusrunde (R9) | Ganz durchgespielt. „Hang on. I need to check something.“ öffnet die englische Zeitschrift. Frage 1 ist auch englisch vertauscht: „Answer A“ (Lasagne) → `BONU_GER_0070` „The episode was never cancelled!“. |
| Balken-Minispiel | „Test Card Bars“, „Done“, „Back“, Hilfezeile passt englisch ins Fenster (steht aber rechts versetzt statt mittig). |
| Tanz-Minispiel | „Zombie Dance“, „Confusion“, „Play without rhythm“, „Step between two beats: click, space bar or A.“ Sauber, nichts abgeschnitten. |
| Notizbuch | „Goals“, „Rules and password pieces“, „Pixel's shopping list“, Knöpfe „Back / Close / Show / Next“. Sauber. |
| Reisetasche (Zwischenspiel 3) | „Travel bag“, „Always packed“, „Two free pockets“, „Also here“, „Done packing“. Sauber. |
| Pausentafel | „Midnight TV / On air at midnight“. Sauber. |
| Ankunft Testbild, R1-Ende, Quiz, Flimmers Regel | mitgelesen, keine deutschen Reste, keine fehlenden Zeilen. |

### Timing (Rest)

- **Abreise und Ankunft Testbild:** Esc während der Abreise im Dachboden überspringt den Rest der Abreise, Esc auf der ersten Zeile im Testbild („Autsch.“) überspringt die Ankunft (im Lesetempo 2 min 45 s) in rund 5 s. Zustand danach wie ohne Esc: `W4_ANKUNFT`, `W4_FLIMMER_DA`, `W4_WECHSEL_FREI`, Flimmer bei (560,300), offen R1. Wer überspringt, hört den Auftrag (Kanal 999, Zappmann, Balken) nicht; die Pfote fängt das auf.
- **Ende R1 bis zur ersten Quizfrage (Lesetempo, deutsch):** Knopf „Fertig“ bei 0 s, Raumwechsel ins Glücksrad bei 122 s, Auswahl der ersten Antwort bei 176 s. Also **knapp 3 Minuten ohne Eingabe**, davon 54 s Ankunft im Glücksrad. Esc überspringt beides in zwei Schritten (R1-Ende in rund 6 s, Quiz-Einleitung bis vor die Frage); die Frage selbst (`GLUE_GER_0060`) wird nach Esc noch gesprochen. Gut gelöst.
- Zusammen: vom Drehknopf auf dem Dachboden bis zur ersten eigenen Quiz-Antwort liegen, wenn man R1 zügig löst, rund 6 Minuten Zuhören um ein kurzes Rätsel herum.

### Nachgeprüft (Rohbeobachtungen des ersten Prüfers)

- **Notizbuch sperrt das Spiel nicht:** bestätigt, aber eingeschränkt. Die Seite selbst fängt Klicks ab (Klick auf Gerd hinter der Seite: nichts). Neben der Seite läuft das Spiel weiter: Klick auf den sichtbaren Trödel-Experten rechts vom Buch → Max geht hin, drei Zeilen, das Buch bleibt offen; die Inventarleiste über dem Buch bleibt bedienbar.
- **Ein Zombie statt sechs:** bestätigt (Bild `friedhof_raum_ein_zombie_minispiel_sechs.png`: links der Raum mit einem Zombie neben der Tanzfläche und freiem Tor, rechts das Minispiel mit sechs).
- **Bonusrunde Frage 1 vertauscht:** bestätigt, deutsch und englisch.
- **Kommissar vor dem Vater:** bestätigt (siehe oben).
- **Gerd steht vor seinem Pult:** neu, Bild `gluecksrad_gerd_steht_vor_dem_pult.png`.
- **Rückspulen „ohne sichtbare Wirkung“ (Rohnotiz Friedhof): stimmt nicht.** Im Lesetempo gefilmt (`w4a-2/filme/rueck`, 2 Bilder je Sekunde): Bei `FRIE_MAX_0200` sinkt der Zombie bis zur Hüfte in einen Erdhügel und bleibt dort, bei `FRIE_PIX_0220` steht er wieder auf (Gesten `ins_grab`, `aufstehen` in `gesten_welt_4.gd` Z. 74–75). Im Textmodus `klick` der Fernsteuerung sind die Zeilen nach 0,3 s weg, die Geste war deshalb nicht zu sehen. Bild `friedhof_rueckspulen_zombie_sinkt_ins_grab_und_steht_auf.png`. „Alle liegen“ (`FRIE_MAX_0210`) passt dazu nur halb: er steckt hüfttief und hebt den Arm.
- **Alter Spielstand überschreibt Laufflächen:** im Spiel bestätigt (Stand aus dem Kontrollpunkt vom 21.11., Küche: `klick 600 310` → Max bleibt bei (632,310); `get_navigation_path` → `[(100,310),(632,310)]`). Alle heutigen Kontrollpunkte tragen ebenfalls die Laufflächen aller 55 Räume (`welt3_ende.json` enthält `SitcomKueche` mit x bis 1272, obwohl der Raum dort nie betreten war). Eine künftige Änderung trifft sie genauso.
- **Pixels Zuruf `ZS1_DACH_PIX_0485` nach dem Packen:** dreimal versucht (Stand `w4a_zs3_gepackt_leer` und frisch gepackt), der erste Klick auf den Drehknopf startete jedes Mal die Abreise. Vermutlich war es beim ersten Prüfer der Ruhe-Zuruf, der zufällig in den Klick fiel. Kein Fund.

### Autospeicher (neu, R6-W4-102)

- Abbruch in der ersten Quizfrage: `stand holen w4a_00_testbild_leeretasche`, R1 gelöst, Frage 1 offen, `fs stop`, `fs start`, „Fortsetzen“ → `GELADEN Platz 14`, Dachboden nach dem Packen. Ankunft Testbild, R1 und Quiz-Einleitung sind zu wiederholen.
- Sauberer Stand `w4_02_nach_R2`: Umschalten Küche, Umschalten Savanne, Zeitschrift „Mitternachts-TV“ (R5a gelöst, Friedhof): keine Meldung `GESPEICHERT`. `fs stop`, `fs start`, „Fortsetzen“ → wieder Platz 14, Dachboden.
- Im ganzen Lauf w4a-1 schrieb das Spiel in Welt 4 nur an der Tür Glücksrad → Testbild von selbst (Platz 16 bei 3136 s, Platz 14 bei 578 s); alle anderen Meldungen sind F6 (Platz 13) oder von Hand.
- Ursache gelesen: `cq_raum.gd` Z. 319–322 speichert nur, wenn `Spiel.herkunft_raum` gesetzt ist; `welt_4.gd` Z. 1144, 1227, 1248, 1469 und `spiel.gd` Z. 1884 leeren den Wert vor dem Raumwechsel. Beleg `autospeicher_fehlt_beim_umschalten.txt`.
