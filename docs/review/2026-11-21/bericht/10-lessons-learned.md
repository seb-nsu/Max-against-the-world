[← Übersicht](../bericht.md)

# Lessons Learned – Vorschläge

`docs/lessons-learned.md` ist nicht geändert. Hier stehen die Vorschläge aller Prüfer, erst die Auswahl, dann vollständig je Prüfer.

## Auswahl: zwölf Regeln, die dieses Review nahelegt

1. **Eine Figur wird nie mit `position =` hingestellt.** Immer über eine Funktion, die Popochius gepufferte Position mit abgleicht. Dazu ein Prüflauf ohne Testmodus, der nach jeder Szene Figuren außerhalb der Raumbreite meldet. (M-01)
2. **Alles, was man im Raum sieht, hängt an gespeicherten Schaltern**, nie an Merkmalen der Engine, die das Laden nicht überleben. (R5-P-01, R5-P-19)
3. **Zwei Lade-Proben je Abschnitt:** speichern, Programm neu starten, laden; und in laufender Sitzung einen älteren Stand laden. Verglichen wird der Raum (sichtbare Objekte, Figurenplätze, Gesprächsoptionen), nicht nur der Zustand. (M-02)
4. **Kein Autospeicher zwischen einem gelösten Rätsel und der Szene, die daraus folgt.** Schluss-Szenen hängen am Zustand und starten nach dem Laden neu. (R5-W3-22)
5. **Ein Durchspieltest muss klicken.** Tests im Testmodus prüfen Regeln, nicht das Spiel. Je Abschnitt ein Lösungsweg mit echten Eingaben, gepflegt wie Code. (WF-02)
6. **Auswahlmenüs für Rätsel mischen** und benutzte Zeilen entfernen; die Lösung darf nie „von oben nach unten“ sein. (M-03)
7. **Jede Enthüllung bekommt einen Schalter.** Optionen, Figurenwechsel und Zurufe, die sie voraussetzen, hängen daran. (R5-P-10, R5-W3-19, ND-D-02)
8. **Szenen in Tempo 1 und Lesetempo messen und ansehen.** Ab 60 s mindestens ein Ortswechsel einer Figur, ab 120 s kürzen oder mit einem Klick teilen. (M-04)
9. **Ein Satz, der eine Bildänderung behauptet, legt sofort eine Shot-ID oder eine Bewegung an.** Regieanweisungen im Erzählertext zählen dazu. (M-05, R5-P-24, R5-W4-14)
10. **Feste Standpunkte.** Je ansprechbarer Figur ein Gehe-Punkt mit Abstand und Blickrichtung; „Gegenstand auf Figur“ läuft denselben Weg wie das Ansprechen. (M-06, M-07)
11. **Ersatzzeilen zählen.** Ein Abtast-Lauf je Raum und Zustand; Rätselobjekte, Figuren und gesperrte Türen dürfen nie in den Ersatzpool fallen. (M-08)
12. **Review in Wellen von höchstens sechs Prüfern, jeder mit eigener Notiz, die nach jedem Abschnitt gesichert wird.** Kontrollpunkte und Lösungswege gehören ins Repo, nicht auf einen Rechner. (WF-01, WF-19)

Zwei Stellen im bestehenden Dokument sind überholt: „Meshy riggt keine Vierbeiner“ (R5-EXT-03) und Blender als „muss auf dem PC laufen“ für das Auslesen der Winkel (Kapitel Externe Quellen, Abschnitt 5).

## Abgleich mit dem bestehenden Dokument (Workflow-Prüfer)

Abgeglichen mit `docs/lessons-learned.md` (Stand `04c5a79f`, Abschnitte 1 bis 13). Das Dokument wurde nicht geändert.

### Fehlt

| Nr. | Vorschlag | Begründung | Beleg |
| --- | --- | --- | --- |
| L-01 | **Viele Prüfer nur in Wellen von höchstens sechs; die Notiz als erste Handlung anlegen und nach jedem Block speichern.** | 17 gleichzeitige Prüfer liefen ins Nutzungslimit; fast nichts war gespeichert. Abschnitt 3 begrenzt Arbeits-Threads auf drei, sagt aber nichts zu Prüf-Agenten. | WF-01 |
| L-02 | **„Echter Klickweg“ hat drei Stufen, und nur die dritte ist ein Durchspieltest:** (1) Regel direkt (`S.regel`), (2) Funktion hinter dem Klick (`on_click()`, Menü-Funktion), (3) Mausereignis an einer Bildstelle ohne Testmodus. Stufe 2 findet falsch verdrahtete Regeln und fehlende Optionen, aber keine überdeckten Klickflächen, keine Hänger, keine Ladefehler. | Die Lessons nennen Stufe 2 „den echten Weg“ (Abschnitt 11, Nachtrag 20.11.). Dieses Review hat mit Stufe 3 wieder Funde gebracht, die Stufe 2 nicht sehen kann. | Block A; GD-P-05, GD-W2-03 |
| L-03 | **`d.waehlen()` ist kein Gesprächstest.** Gespräche im Test immer über Start, Menü und sichtbare Optionen führen und über die Abschiedsoption verlassen. | Der Nachtrag in Abschnitt 11 empfiehlt wörtlich „`on_click()` mit der richtigen Spielfigur, `d.waehlen()`“. `waehlen()` prüft keine Sichtbarkeit; die Sackgasse W3-R01-01, auf die sich derselbe Absatz beruft, wäre damit grün geblieben. | `cq_dialog.gd:132-142`; WF-04 |
| L-04 | **Der Testmodus ist ein anderes Spiel.** Er schaltet an 64 Stellen Wege, Sprechblasen, Sperren, Überlagerungen, Uhr und Effekte ab. Jede Aussage „getestet“ nennt dazu, ob mit oder ohne Testmodus. | Die Lessons erwähnen den Testmodus nur bei Ambiente-Effekten (Abschnitt 11) und beim Wecker. | `grep testmodus` im Spielcode (64 Treffer); Block A2 |
| L-05 | **Speichern und Laden gehört in jeden Abschnittstest, mit Blick in den Raum** (genommene Dinge, Figuren, Varianten), nicht nur auf den gespeicherten Zustand. | Nur Prolog und Welt 1 laden im Test; der Vergleich umfasst keine Raumobjekte. Heute kritischer Fund in Welt 2. | `prolog_durchlauf.gd:1009-1027`; `notizen/gd-w2.md` GD-W2-03 |
| L-06 | **Godot bindet Zeigerabfragen an den Zeiger des Betriebssystems.** Ohne Mausereignis erzeugt jede Physik-Runde eines am echten Zeiger; `hovered` gilt also nur für die Runde direkt nach dem eigenen Ereignis. Werkzeuge senden entweder in jeder Runde ein Ereignis oder lesen sofort (höchstens eine Physik-Runde je Bild). Nie `warp_mouse`. | In den Lessons steht dazu nichts; ein Review-Skript vom 20.11. hat nach vier Runden gelesen. | Block B, Messungen A bis C; `_review_ev_w3_belege.gd:321-331` |
| L-07 | **Das Spiel stellt sein Fenster beim Start selbst mitten auf den Bildschirm; `--position` reicht nicht.** Werkzeuge halten es in `_process` fern (Vorlage `_r5_raumaufnahme.gd`). | Das Liesmich der Werkzeuge behauptet das Gegenteil. | `einstellungen.gd:177`; WF-09 |
| L-08 | **Schnell-Einstellungen (unbegrenzte Bildrate, 1000 Physik-Runden) nur um die Messung herum, nie beim Laden von Welt oder Raum.** | Erklärt den offenen Punkt W3-4; die Lessons führen nur das Symptom („mit unbegrenzten FPS hängt es“, Abschnitt 4). | [`belege/wf/zeiger_w3_schnell.txt`](../belege/wf/zeiger_w3_schnell.txt) gegen `zeiger_w3_normal.txt` |
| L-09 | **Review-Belege klein halten und nicht alles einchecken:** Erzeugbare Grundaufnahmen bleiben draußen, nur Belege mit Verweis aus dem Bericht kommen mit, GIFs als Ausschnitt. | Belege sind 71 % des Repo-Stands. Abschnitt 2 regelt nur Quellbögen. | WF-07 |
| L-10 | **Review und Umsetzung sind getrennte PRs; Umsetzung je Arbeitspaket.** Squash nur, wenn Quellmaterial im Zweig lag. | PR #46: 944 Dateien, 44 Commits, ein Commit auf main; der bewusst eigene Textcommit ging im Squash auf. | WF-06 |
| L-11 | **Die Lösungswege eines Klick-Reviews sind Testmaterial:** als Befehlsdatei der Fernsteuerung ablegen und als Regressionstest weiterverwenden. | Die Durchspieler schreiben sie heute ohnehin auf ([`belege/pr-p/loesungsweg.txt`](../belege/pr-p/loesungsweg.txt)); bisher verfiel dieses Wissen nach jedem Review. | A4, Stufe S3 |
| L-12 | **Vor dem Grafikeinbau einer Welt deckt ihr Anspieltest alle Rätselschritte ab.** | Welt 4: 4 von 28 Schritten im Test, Finale 4 von 6. In Welt 2 und 3 kam der vollständige Klick-Blick erst im Review nach dem Einbau. | `belege/wf/testwege.tsv` |

| L-13 | **Ein fester Anfangsstand je Abschnitt, auf dem Klickweg erzeugt**, für Tests, Werkzeuge und Reviews. `welt_beginnen()` allein ist kein Weltanfang. | Zwei Durchspieler mussten den Prolog vorspielen, die Tests legen Gegenstände von Hand ins Inventar. Die Lessons erwähnen nur den Sonderfall „Prüfskripte, die im Wohnzimmer starten“ (Abschnitt 4). | WF-19 |
| L-14 | **Ein Test auf dem Idealweg beweist nur, dass es einen Weg gibt.** Kennt der Test die einzige funktionierende Bedienung, ist er grün, auch wenn kein Spieler sie findet. Deshalb zu jedem Rätselschritt die naheliegenden anderen Wege mitprüfen (Gegenstand auf Figur, auf Objekt, auf sich selbst) und den Stufe-3-Hinweis wörtlich nachspielen. | Abschnitt 11 verlangt das Nachspielen der Hinweise schon; es fehlt die Begründung am Test selbst. | `welt_3_anspiel.gd:108` gegen `notizen/gd-w3.md` GD-W3-04 |
| L-15 | **Speicher-Rundreisen im Test brauchen eine Aktion zwischen Speichern und Laden** (etwas nehmen, etwas lösen, Raum wechseln), sonst prüfen sie nur, dass der Stand sich selbst gleicht. | 43 Rundreisen ohne eine einzige Aktion dazwischen; der Ladefehler bei genommenen Gegenständen blieb unsichtbar. | `prolog_durchlauf.gd:984-1007`; `notizen/gd-w2.md` GD-W2-03 |

### Steht dort, wurde aber nachweislich nicht befolgt

| Lesson (Stelle) | Befund | Beleg |
| --- | --- | --- |
| „Jede Welt bekommt einen Klick-Durchlauf im echten Spiel … Welt 1 und 2 stehen in `offene-punkte.md`“ (Abschnitt 11) | Für Welt 2 weiter Regeltest, für Welt 1 Gespräche direkt; W3-13 offen. Der Klick-Durchlauf kam wieder erst durch ein Review. | WF-03, WF-04 |
| „Das KI-Protokoll erfasst jede Erzeugung (Chat, API, Meshy, leere Antworten) mit Status und Kosten“ (Abschnitt 8, Regel 8) | Als Regel formuliert, im Werkzeug nicht gebaut; nur API, fünf Spalten. | WF-12 |
| „Kontostand vorher und nachher abfragen … Ist-Kosten je Welt festhalten“ (Abschnitt 8, Regel 4) | Für Welt 3 steht weiter „Kontostand nicht abgefragt“. | `lessons-learned.md:293`; W3-14 |
| „Originale … immer als PNG“ (Abschnitte 4, 6, 11) | JPEG-Originale von 184 auf 364 gestiegen. | WF-14 |
| „Werkzeuge gehören ins Repo … eine gültige Fassung statt `_2`, `_3`“ (Abschnitt 11) | 117 Skripte außerhalb, Lauf-Rig in sieben Fassungen; im Repo `effekte_raum.py`, `…2`, `…3`, `…4`, `…_v02`. | WF-15; `ls tools/grafik_w3` |
| „Statusliste … nach jeder Runde aktualisieren“ / „Den Status setzt der Einbau-PR“ (Regel 1, Abschnitt 2) | Zeilen nachgeführt, Kopf und Zusammenfassung nicht (Stand 15.11., 233 IDs). | WF-13 |
| „Große Quellbögen bleiben außerhalb von main“ (Abschnitt 2), dem Sinn nach | Für Belege nicht angewandt: 217,5 MiB auf main. | WF-07 |
| „Fertiges schnell nach main“ / „Fertige PRs nicht stapeln“ (Abschnitte 2, 11) | Ein Sammel-PR nach rund einem Tag statt elf kleiner. | WF-06 |
| „Schalter und Aufrufe einzelner Werkzeuge gehören in deren `liesmich.md`, nicht hierher“ (Kopf) | Abschnitt 13 enthält weiter Schalterwerte und Aufrufe. | `lessons-learned.md:453, 456, 476` |

### Widersprüchlich oder veraltet

| Stelle | Befund |
| --- | --- |
| Z. 170 gegen Z. 402 | „Neue strenge Prüfungen erst für den bearbeiteten Abschnitt“ gegen „Prüfregeln gelten für alle Abschnitte, die schon gebaut sind“ (WF-18). |
| Z. 394 (Nachtrag 20.11.) | nennt `d.waehlen()` als Teil des „echten Wegs“; der Welt-3-Test selbst geht über das Menü, und nur das hätte die zitierte Sackgasse gezeigt (L-03). |
| Z. 174 | „mit unbegrenzten FPS hängt es“ ohne Ursache; Ursache jetzt eingegrenzt (L-08). Der dort genannte Ersatz (Abdeckung aus den Aufnahme-JSONs) kennt keine Überdeckung durch die Oberfläche. |
| Z. 129 (Abschnitt 4, Punkt 8) | „lokal reichen Bildschirmfoto und Welt-Test“: Der Welt-Test ist für Welt 2 ein Regeltest und sagt über einen Grafikeinbau (Klickflächen, Plätze) nichts. Der Satz stammt vom 13.11., vor den beiden Reviews. |
| Z. 99–113 (Abschnitt 3) | „höchstens drei Threads“ passt nicht mehr zur Praxis der Reviews (7, 11 und heute 17 Prüfer) und zur neuen Regel 7 (Arbeitspakete parallel im selben Checkout). Ergänzen: Die Grenze gilt für Arbeits-Threads mit Schreibrecht auf dieselben Dateien; Prüfer mit festen Schreibzielen in Wellen (L-01). |
| Z. 377–386 (Checkliste) | Punkt 1 „für Welt 3 und 4 gibt es bisher nur automatische Raster“ ist für Welt 3 überholt (Rohbau seit 20./21.11.); die Checkliste nennt weder Rohbau noch Klick-Durchlauf noch Anspieltest. |
| Z. 7–18 (zehn Regeln) | Keine der zehn Regeln betrifft Testen oder Durchspielen, obwohl alle kritischen Funde der Reviews dort lagen. Vorschlag: Regel 8 erweitern („… und jede Welt vor dem Melden mit echten Klicks durchspielen, mit Speichern und Laden“). |
| Z. 3 | „Das Dokument soll Welt 3, Welt 4 und das Finale schneller machen“: Welt 3 ist gebaut. |

### Aus den Notizen der anderen Prüfer

Siehe „Abgleich“ unten.

## Vorschläge je Prüfer

### Prolog, Menüs, Zwischenspiele

- **Sichtbarkeit nie aus flüchtigen Merkmalen der Engine ableiten.** R5-P-01 und R5-P-19 haben dieselbe Wurzel (`ever_collected` wird nicht gespeichert und nie zurückgesetzt). Regel: Alles, was man im Raum sieht, hängt an gespeicherten Schaltern. Dazu zwei feste Tests je Abschnitt: (a) speichern, Programm neu starten, laden, Liste der sichtbaren Props vergleichen; (b) in laufender Sitzung einen älteren Stand laden, dieselbe Liste vergleichen.
- **Ersatzzeilen zählen.** Die Fernsteuerung meldet jede `ERSATZZEILE`. Ein Lauf „jedes Objekt in jedem Zustand einmal ansehen und benutzen“ mit der Auswertung „welche Rätselobjekte und Figuren fallen in den Ersatzpool“ hätte GD-P-03, GD-P-07, R5-P-21 und R5-P-26 automatisch gefunden.
- **Texte, die eine Bildänderung behaupten, brauchen einen Eintrag in der Shot-Liste.** Eierkarton, Mehlsack, Batterie und die Kalender-Zustände stehen im Skript und im Grafikplan, aber nicht im Spiel (R5-P-24). Beim Schreiben einer Zeile wie „Der Kreis ist jetzt doppelt umrandet“ sofort die Shot-ID anlegen.
- **Szenen über 60 s in Tempo 1 und Lesetempo messen und ansehen.** Die Auftrag-Szene (138 s) fällt in Tempo 4 mit Durchklicken nicht auf. Regel: ab 60 s mindestens ein Ortswechsel einer Figur, ab 120 s kürzen oder teilen.
- **Feste Standpunkte für Gespräche und Übergaben.** Wo Max sich hinstellt, hängt heute davon ab, woher er kommt (R5-P-12, R5-P-23, R5-P-28). Je ansprechbarer Figur einen Standpunkt mit Abstand und Blickrichtung im Bauplan festlegen.
- **Eingaben, die „nichts tun“, sind Fehler.** Esc ohne sichtbare Wirkung (R5-P-15), ein Klick, den ein Zuruf schluckt (R5-P-08), ein Menü außerhalb des Bildes (R5-P-09): Der Spieler hält das Spiel für kaputt. Jede Eingabe braucht innerhalb von 0,2 s eine sichtbare Antwort.

### Welt 1

- **Speichern und Laden immer über einen Programmneustart prüfen.** Alle bisherigen Tests laden im selben Programmlauf; dort sind Gesprächsoptionen, aufgehobene Props und Ähnliches noch im Speicher. Der Fehler R5-W1-34 (Gespräche ohne Optionen nach Neustart) und R5-P-01 (Props nach Rücksprung) fallen nur auf, wenn man speichert, das Programm beendet, neu startet, lädt und dann **jede schon benutzte Figur anspricht**. Vorschlag für die CI: ein Test, der genau das mit einem Stand je Welt tut. Beleg: R5-W1-34.
- **Popochiu speichert alle Skript-Variablen einer Ressource, auch interne** (`_has_done_init`). Neue Variablen an Gesprächen, Räumen und Figuren deshalb daraufhin prüfen, ob sie in den Spielstand gehören; sonst in `cq_save_load.gd` beim Laden überspringen. Beleg: Speicherstand [`kontrollpunkte/welt-1/w33_bergwerk_vor_R10.json`](../kontrollpunkte/welt-1/w33_bergwerk_vor_R10.json), Schlüssel `popochiu.dialogs.*`.
- **Szenen brauchen eine Kamera-Regie.** In breiten Räumen spielt eine Szene dort, wo die Figuren stehen, die Kamera bleibt aber bei Max. Jede Szene, die beim Betreten eines Breitraums startet, vor dem Zeigen in Tempo 1 filmen und prüfen, ob alle Sprecher im Bild sind. Beleg: R5-W1-17 (Waldemars Lied), R5-W1-05.
- **Folgende und wartende Figuren im Raum mit allen anderen Figuren prüfen** (Regel steht schon in CLAUDE.md, „im Raum mit allen Figuren prüfen“), und zwar je Zustand: Abnehmer in den Abstellkammern, Zeldina an der Brücke, XXL-Ziege vor Schild und Schmiede. Beleg: R5-W1-30, GD-W1-10, R5-W1-12.
- **Hinweis-Schritte mit zwei Lösungswegen als ein Schritt führen.** R10a blieb nach Weg B offen und hat die Pfote für den Rest der Welt blockiert. Beleg: R5-W1-01.
- **Auswahlmenüs mit Reihenfolge-Rätseln nie in Lösungsreihenfolge anlegen.** Beleg: R5-W1-29.
- **Jede Szene mit Begleitern in Tempo 1 filmen, solange die Begleiter dabei sind.** Die XXL-Ziege ist größer als jede andere Figur und folgt Max durch zwei Räume; sie verdeckt die Lieferszene (Rotkäppchen) und das Fußbad (Waldemar, Max) vollständig. Standbilder der Räume zeigen das nicht, weil die Ziege nur in zwei Zuständen dort steht. Beleg: GD-W1-10, R5-W1-40.
- **Rücksprung-Test als fester Schritt:** Gegenstand nehmen, älteren Stand laden, prüfen, ob der Gegenstand wieder im Raum liegt; und: späteren Stand laden, dann einen früheren. Beides in der CI, je Welt mit einem Prop. Beleg: GD-W2-03.
- **Schlussszenen mit festen Plätzen bauen.** Im Thronsaal bleibt Max dort stehen, wo ihn der letzte Klick hingeführt hat (in Moderwort), und Figuren, die laut Skript hereinkommen (Toadi), sprechen ohne Bild. Für jede Szene mit mehr als zwei Sprechern vorher Plätze als Marker anlegen und die Figuren hinstellen. Beleg: R5-W1-36.

### Welt 2

1. **Nach jeder Szene prüfen, ob alle Figuren im Raum stehen.** Zwei der drei Blocker sind Figuren, die mit `laufen_zu` aus dem Bild gelaufen und nie zurückgekommen sind. Ein Prüflauf sollte nach jeder Szene und jedem Raumwechsel melden, wenn eine anklickbare Figur außerhalb der Raumgrenzen steht.
2. **Durchlauf-Tests mit dem echten Endstand der Vorwelt fahren, nicht mit dem Schnellstart.** `start welt-2` gibt vier Teile, der echte Stand neun. Der Überlauf der Leiste (ab 15 Teilen) fällt im Schnellstart nie auf. Umgekehrt fehlt dem Schnellstart die Thunfischdose, ohne die R2b nicht geht.
3. **Eine Behebung aus einem Review braucht einen Folgetest der ganzen Kette.** Die Bewegung für W2-38 (Leonidas rennt) wurde eingebaut; niemand hat danach R7 gespielt.
4. **Jede Text-ID, die die Oberfläche anzeigt, automatisch gegen die Texttabelle prüfen** (`UI_ZIEL_W2_R7`, `UI_OPT_W2_AGOR_GRI_0420`, „Use … with UI_OBJ_…“).
5. **Erzählerzeilen, die Bewegung beschreiben, je Welt zählen und entscheiden: Bild oder streichen.** In Welt 2 sind es mindestens neun Stellen (Lauf, drei Flüge, Säule, Sack, Staubwolke, Stempeln, Verbeugung).
6. **Oberflächen-Elemente nie übereinanderlegen lassen.** Leiste, Porträts und Pfote teilen sich eine Zeile ohne feste Grenzen; ein Klick auf ein verdecktes Teil löst eine andere Funktion aus (Hinweis verbraucht, Figur gewechselt).
7. **Kontrollpunkte je Zeitlinie benennen.** Wegen R5-W1-34 und R5-W2-06 taugt ein Stand nur in der Sitzung, in der er entstand, oder wenn seither kein Gespräch geöffnet war; in `liste.md` steht deshalb zu jedem Stand der Lauf (A oder B).

### Welt 3

- **Jede Szene, die nach einem Rätsel „von selbst“ weiterläuft, braucht einen Zustand, an dem sie beim Laden wieder anspringt.** Das erste Aufwachen hängt an `W3_ERSTES_AUFWACHEN` und wird nachgeholt; das Welt-Ende hängt am Ablauf und ist nach „Fortsetzen“ weg (R5-W3-22). Prüfregel für jede Welt: bei jedem Autospeicher einmal das Programm beenden, „Fortsetzen“, und schauen, ob das Spiel weitergeht.
- **Kein Autospeicher zwischen Rätsellösung und Folgeszene.** Erst speichern, wenn der Spieler wieder dran ist.
- **Anspieltests in mehreren Reihenfolgen.** Der gerade Weg nach der Rätseldoku war sauber; die Schwächen lagen im naheliegenden anderen Weg (Turm zuerst, Kammer ohne Portalgerät, Bernd vor der Tür). Je Welt zwei, drei „falsche“ Reihenfolgen als feste Klick-Tests.
- **Texte an Zustände hängen, nicht an Wortpaare oder Objekte.** „Die Tür redet“, „Er liegt da und sabbert“, „Bin da!“ und Bernds Vorstellung kamen in Zuständen, in denen sie nicht stimmen. Beim Schreiben je Zeile die Bedingung dazuschreiben und in `pruefen.py` abfragen (Zeile ohne Bedingung an einem Objekt mit mehreren Zuständen = Warnung).
- **Pflichtgegenstände nie als winziges Prop in einem größeren Hotspot.** Telefonbuchseite (18 × 12 px im Telefonbuch) und Portalgerät (unsichtbar in der Halterung): Der Klick auf das große Ding muss dasselbe tun.
- **Gesperrte Rätsel-Türen bekommen eine eigene Zeile**, die Ersatzzeilen sind für Unsinn da. Prüfung: Ausgang mit Bedingung, aber ohne eigene Absage = Fehler.
- **„Gegenstand auf Figur“ und Fern-Aktionen brauchen den Gehe-Punkt.** Übergaben und Code-Sicht aus 200 bis 300 px Entfernung sehen wie ein Fehler aus und machen Folgeschritte (Bodenschalter) unsichtbar.
- **Zurufe:** ein Zuruf darf den nächsten Klick nicht schlucken und muss von selbst verschwinden; sonst trifft er genau die Wartezeit der dritten Hinweisstufe.
- **Fernsteuerung:** Die Ereignisse stehen erst nach dem nächsten Befehl im Verlauf; auf eine Szene warten heißt `warte`, nicht die Datei beobachten. `LAGE frei` zwischen zwei Teilen einer Kette kann eine halbe Sekunde Lücke sein, vor einem Fund mit `stand sichern` prüfen (wird abgelehnt, wenn das Spiel beschäftigt ist).

### Welt 4

1. **Ausnahmelisten in Prüfskripten brauchen einen Grund und einen Test.** `GESPRAECHE_OHNE_ABSCHIED` nimmt sechs Gespräche aus der Abschieds-Prüfung, und genau dort sitzt die Falle (R5-W4-11). Regel: Jede Ausnahme bekommt eine Zeile Begründung und einen Testfall, der zeigt, wie man aus dem Gespräch herauskommt.
2. **Gruppengespräche im Datenformat abbilden.** Wenn mehrere Figuren ein Menü teilen (Sitcom-Familie, Helden), braucht das Format einen gemeinsamen Abschied statt drei Einzelgesprächen mit Ausnahmen.
3. **Offene Welten brauchen eine Rangfolge für die Hilfe.** Sobald mehr als drei Schritte gleichzeitig offen sind, muss die Pfote den Schritt wählen, der zum Ort passt (`hinweis_rang` wie in Welt 3, R5-W4-06).
4. **Was ein späteres Rätsel abfragt, darf nicht an einer Figur hängen, die verschwindet.** „Fräulein Pokerface“ hängt an der Hyäne (R5-W4-03). Beim Entwurf jede Quizfrage gegen den spätesten möglichen Zeitpunkt prüfen.
5. **Hinweistexte erst schreiben, wenn die Bedienung feststeht.** Drei Hinweise beschreiben Bedienungen, die der Entwurf anders löst (R5-W4-08, R5-W4-05).
6. **Rätsel-Dokument und Code nach jedem Umbau gegeneinander lesen**, mit einer festen Tabelle „Bedingung laut Dokument / Bedingung im Code“ (Block C4 als Vorlage).
7. **Die Shot-Liste aus der Regie-Spalte ableiten.** Jede Regieanweisung mit einem Verb der Bewegung (fällt, springt, wirft, rollt, friert ein) ist ein Kandidat für eine Shot-ID. In Welt 3 wuchs die Liste von 111 auf 133; für Welt 4 stehen 23 gegen rund 100 Handlungen (R5-W4-14).
8. **Wo der Begleiter steht, gehört in den Skriptkopf.** Eine Zeile je Raum: Sprite, nur Stimme oder gar nicht (R5-W4-17).
9. **Baupläne zählen, bevor ein Skript als fertig gilt.** Ein kleines Zählskript (siehe Werkzeug) über Superlativ-Bilanz, „kein X, das ist Y“, „entweder … oder“, „Sogar/Selbst …“ und „trotzdem“ zeigt in Sekunden, wo ein Muster über 1 % der Zeilen liegt.
10. **Ein Dauerwitz braucht ein geplantes Ende.** Welt 4 zeigt, wie es geht (`BONU_GER_0230`); das als Regel für neue Gags festhalten.

### Texte Prolog bis Welt 1

1. **KI-Klang sitzt hier im Bauplan, nicht im Satz.** Die Zeilen sind einzeln gut; auffällig werden sie, wenn derselbe Zeilentyp in jedem Raum gleich gebaut ist. Deshalb Texte nicht nur raumweise gegenlesen, sondern je Zeilentyp quer über alle Räume: alle Schnupper-Zeilen untereinander, alle Zurufe, alle zweiten Blicke. `tx-a_auszug.py` liefert die Regie-Angabe je Zeile, damit geht das in Minuten.
2. **Formeln je Welt zählen, nicht nur je Raum.** „Höchstens einmal pro Raum“ hat bei Pixels Dreierreihe nicht gegriffen, weil sie in jedem Raum genau einmal steht. Ergänzung für die Dialogregeln: Ein Öffner-Bau (Reihe aus drei Hauptwörtern, „Entweder … oder … beides“, „kein X mehr, das ist Y“) höchstens dreimal je Welt und nur bei einer Figur.
3. **Nachgetragene Zeilen brauchen dieselbe Englisch-Prüfung wie der Rest.** Die Fehler in R5-TX-33 stehen alle in später ergänzten Zeilen. Vier Prüfungen lassen sich in `tools/pruefen.py` einbauen: deutscher Eigenname in der englischen Spalte (Liste Moderwort, Schwurbelstein, Grimmzahn, Zapp-O-Mat …), Kurzform in englischen Pixel-Zeilen, englische Blase über 140 Zeichen, Blasen in Deutsch und Englisch stark ungleich geteilt.
4. **Wortspiele beim Schreiben markieren.** „Aufgehen“, „hoch hinaus“, „trägt“ sind im Englischen wörtlich übersetzt worden und haben Pointe oder Hinweis verloren. Eine Anmerkung im Skript („Doppelsinn: Teig und Plan“) reicht.
5. **Zitate in der Fassung nachschlagen, die das Publikum kennt.** „You shall not pass“ heißt im deutschen Film „Du kannst nicht vorbei!“.
6. **Englische Objektnamen als Glossar führen.** `UI_OBJ_` ist die Quelle; Dialog und Hinweise benutzen dasselbe Wort (R5-TX-42).

### Texte Welt 2 und 3

- **Pointen-Liste über die Welten führen.** Sechs Pointen aus Welt 2 stehen fast wörtlich in Welt 3 („Das ist das Traurigste …“, „Das ist kein Widerspruch. Das ist …“, „… der es zu etwas gebracht hat“, „Wir sind quitt.“, „erzähl ich niemandem / erzählt es allen“, der Drei-Dinge-Zuruf). Eine Liste der Schlusssätze je Figur, die beim Schreiben einer neuen Welt durchsucht wird, fängt das ab.
- **Baupläne zählen, nicht nur Wörter.** Der KI-Klang-Durchgang für Welt 3 hat Formeln entfernt, aber „entweder … oder“ steht in Welt 2 und 3 je siebenmal bei Max. Die Suche in `tx-b_zaehlen.py muster` zeigt das in Sekunden; sie gehört vor jeden Textdurchgang.
- **Die 140-Zeichen-Prüfung auch für Englisch.** Elf englische Zeilen in Welt 2 liegen darüber, im Deutschen keine. Dazu eine Prüfung, ob Folgeblasen (`_2`, `_3`) in beiden Sprachen etwa gleich lang sind; das hätte `W2_RING_MAX_0030` (69 gegen 171 Zeichen) gefunden.
- **Rätselwörter gegen ihre Quelle prüfen.** Bausteine, Konter und Hotspot-Namen in Hinweisen der Stufe 3 sollten wörtlich in der Zeile vorkommen, aus der der Spieler sie kennt (R5-TX-54, R5-TX-80). Eine Tabelle „Baustein, Quellzeile, Notizbuchtext, Hinweiszeile“ je Rätsel reicht.
- **Pixel englisch ohne Kurzformen als automatische Prüfung** (Apostroph in `_PIX_`-Zeilen außerhalb von Zitaten); vier Treffer in 856 Zeilen.
- **Welt 2 braucht den KI-Klang-Durchgang noch** (W3-2). Er ist kleiner als der für Welt 3: R5-TX-46 bis R5-TX-73 nennen rund 30 Zeilen.

### Externe Quellen

1. **Aussagen über Dienste mit Datum versehen und vor jeder neuen Welt nachprüfen.** „Meshy riggt keine Vierbeiner“ war bei der Niederschrift richtig und ist es nicht mehr; deshalb wurden Tiergänge weiter von Hand gemalt. Beleg: R5-EXT-03.
2. **Lizenz und Bedienregeln eines Modells von der Modellkarte und dem Tutorial abschreiben, nicht aus Berichten Dritter.** Im Audio-Plan standen für ACE-Step eine falsche Lizenz und eine Funktion (Melodie über Referenz-Audio), die es nicht gibt. Beleg: R5-EXT-04, -05.
3. **Fremde Assets: zuerst Größe und Lizenz gegen den eigenen Bestand halten.** Die Figuren sind 100–290 px hoch und gemalt; Pakete mit 20–64 px scheiden aus, bevor man sie ansieht. Und: Weitergabeverbot plus öffentliches Repo schließen sich aus. Beleg: Kapitel 1.2, 1.6.
4. **Mundbewegung an die Tonquelle des Spiels binden, nicht an die der Engine.** Der Fehler R5-EXT-01 entstand, weil das Spiel ein eigenes Stimmen-System bekam und die Mundlogik beim Popochiu-Weg blieb; ein Test mit `probe_stimmen` hätte es gezeigt.

### Animationen aus den Dateien

- **Jede neue Animation gegen den Stand derselben Figur messen, nicht nur ansehen.** Drei Zahlen reichen als Prüfung im Bau: Einstieg (erstes Bild gegen Stand), Größe, Farbabstand. Pixels zwei Zeichenstile, Goblin 1 ohne Jacke und das Fass des Philosophen wären damit beim Einbau aufgefallen.
- **Die Regel „Mund-Schleife behalten, Posen als `rede_geste`“ gilt für alle Welten.** Sie wurde nach W3-09 nur in Welt 3 nachgezogen. Solche Regeln gleich als Prüfung über alle Figuren laufen lassen (Reden: höchstens 30 % der Fläche ändern sich).
- **Zu jedem Gang gehört eine Strecke je Folge.** Im JSON festhalten und Tempo oder `ms` daraus ableiten; sonst passt jeder zweite `laufen_zu`-Aufruf nicht zur Schrittfolge.
- **Mitgemalte Gegenstände (Kiste, Ziege, Kessel, zweite Figur) gehören nicht in den Figuren-Streifen**, sondern als Prop in den Raum. Sonst stehen sie doppelt da oder tauchen mit der Geste auf.
- **Blickrichtung prüfen:** jeder Bogen blickt nach rechts. Ein Spiegel-Vergleich des ersten Bilds jeder Folge gegen den Stand findet Ausreißer (Minka).
- **Ein Streifen, der über einen Weg läuft, darf nur den Laufzyklus enthalten.** Posen-Szenen (Ratte) als eigene, einmalige Folge.
- **Abgelöste Fassungen und Altfassungen aus dem Spielordner nehmen**, sobald die neue Fassung im Spiel ist; die Fundstellen-Prüfung für alle Welten laufen lassen.
- **Kontaktbogen je Figur mit allen Animationen** (`an-a_boegen.py figuren`) ist die schnellste Sichtprüfung: Stilbrüche zwischen den Zeilen einer Figur sieht man dort sofort.

### Animationen im Spiel

1. **Flüssigkeit nur in Zeitlupe prüfen.** Eine Aufnahme in Tempo 1 zeigt auf einem langsamen Rechner das Ruckeln der Aufnahme. Mit `film an NAME 30` und danach `tempo 0.25` wird jedes Animationsbild erfasst; vorher die Bildabstände prüfen (`an-b_film.py`).
2. **Jede Geste braucht einen Standpunkt.** Sechs der schwachen Stellen sind gute Bilder am falschen Ort (Toadi, Gollo, Morphäus, Fährmann, Pixel auf Minka, Piepsi). Vor dem Einbau einer Geste festlegen, wo beide Figuren stehen, und im Raum mit allen Figuren ansehen.
3. **Eine Bewegung gehört an die Zeile, die sie beschreibt.** „vor“ nur für kurze Gesten der sprechenden Figur; wenn der Erzähler die Bewegung schildert, Geste „mit“ dieser Zeile (M.U.T.T.I., Leonidas, Portal, Ranke).
4. **Erzählertext ohne Bild zuerst mit vorhandenen Animationen füllen.** Stadionlauf, Ziegen, Déjà-vu, Humbert brauchen kein neues Bild, nur `laufen_zu` mit dem vorhandenen Gang.
5. **Ruheschleifen versetzen.** Jeder Figur einen zufälligen Startversatz oder eine leicht andere Bilddauer geben, sonst atmet der Raum im Takt.
6. **Reden und Ruhe einer Figur müssen dieselbe Grundhaltung haben** (Pixel sitzt/steht, Posen-Reden in Welt 2).
7. **Eine Abgangs- oder Auftritts-Regel:** Figuren kommen und gehen mit Gang, nie durch Erscheinen (Humbert, Ziegen) und nie durch Gleiten (Hausmeister).
8. **Jede Rätsel-Auflösung einmal mit allen Begleitern im Raum filmen.** Fußbad, Lieferszene und Waldemars Gespräch sind fertig gebaut und spielen hinter der XXL-Ziege; im leeren Raum fällt das nicht auf (Teil 2).
9. **Nach einer Geste, die mit „Figur ist weg“ endet, nicht in den Stand zurückschalten.** Sonst steht die Figur für einen Moment wieder da (Humbert, Minka). Regel: letztes Bild halten, dann wegnehmen.
10. **Gesten mit gemalter Zweitfigur brauchen das Ausblenden der Raumfigur** (`minka_umgarnen` als Vorbild, `melken` als Gegenbeispiel).
11. **Blenden auf Richtung prüfen:** Am Welt-Ende öffnet der Kreis, statt zu schließen. Ein Einzelbild-Bogen der Blende zeigt das sofort, im laufenden Bild liest man es leicht falsch (ist mir in Teil 2 selbst zweimal passiert).
