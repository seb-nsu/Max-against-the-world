# Reality-Check des Berichts (Kürzel `rc`)

Rolle: Reality-Checker. Umfang: der gebaute Bericht `bericht.md` und `bericht/01` bis `13`, die handgeschriebenen Teile unter `werkzeuge/bericht/teile/`, der Plan `werkzeuge/bericht/plan.py` und die Notizen der Prüfer. Ausgenommen: `notizen/an-b.md` und alles, was daraus stammt (noch in Arbeit). Geprüfter Stand des Spiels: Branch `claude/project-thread-me923s` (= `main` auf `04c5a79f` plus Review-Dateien).

Stand dieser Notiz: in Arbeit (Zwischenstand, wird laufend ergänzt).

## Korrekturen

(Zwischenstand als Arbeitsliste; die Tabelle in der verlangten Form folgt am Schluss.)

- K-a `00-zusammenfassung.md` Satz 3 „eine Stelle im Code behebt sie“: übertrieben. `pr-w2.md` Teil 2 A sagt „eine Stelle behebt fast alles“ und nennt zusätzlich `welt_2.gd` Z. 1256 (Leonidas wird mit `leo.position = leo_start` gestellt, nicht über `figur_hier`; im Code gegengelesen). Keine Korrektur wurde ausprobiert; Rotkäppchen ist „nur gelesen“.
- K-b Kritisch-Tabelle R5-W2-24: Zeile endet mit „Warum, ist nicht geklärt.“, die Zusammenfassung und `03-welt2-einordnung.md` sagen, die Ursache sei gefunden und gemessen (stimmt: `pr-w2.md` Z. 362–389, von mir nachgemessen). Die Fundzeile ist veraltet.
- K-c Kritisch-Tabelle R5-W2-06: „Ob ein Programm-Neustart es heilt, wird noch geprüft.“ Laut `pr-w2.md` Z. 255 und 539 ist das nicht geprüft worden. Veralteter Satz.
- K-d Kritisch-Tabelle R5-W2-17: Beschreibung endet mit leerem „**Nachtrag (zweiter Durchgang):**“, Vorschlag enthält das Bruchstück „wie in Teil 1: …“. Zahlen uneinheitlich: Titel „ab 15“, Zusammenfassung „ab etwa 16 … ab 19 außerhalb“; gemessen (pr-w2 Z. 503 und eigene Messung): ab 15 unter der Pfote, ab 18 ganz außerhalb.
- K-e `00-zusammenfassung.md` Satz 4 „zwangsläufig“: übertrieben. `pr-w2.md` Z. 503: „Wer alles löst, bleibt hängen; durch kommt nur, wer Kür auslässt.“
- K-f `00-zusammenfassung.md` Satz 1 „drei voneinander unabhängige Fehler [enden] jeden Durchlauf nach Wettkampftag 1“: Für die Leiste stimmt das nicht; sie blockiert erst R11a (Paraden-Plan) und nur ab 18 Teilen.
- K-g R5-W4-11: Beleg-Spalte in der Kritisch-Tabelle leer, obwohl `belege/pr-w3/w4_sitcom_vater_menue_nur_eine_option_kein_ausstieg.png` und `…wilma…png` existieren (angesehen, tragen). Kapitel 05 widerspricht sich: Fundzeile „nicht gespielt“, „Nicht geprüft“: „nicht am laufenden Spiel bestätigt“, daneben der Abschnitt „im laufenden Spiel nachgestellt“.
- K-h „Welt 4 ist nicht gebaut“ (Zusammenfassung, Tabelle, `05-welt4-einordnung.md`): ungenau. Welt 4 ist als Graubox mit Platzhalter-Grafik im Spiel und nach Welt 3 erreichbar (`pr-w3.md` Z. 291–305: R1 und R2 von Welt 4 mit echten Klicks gelöst; Bilder zeigen die Graubox). R5-W4-11 ist damit ein Fehler im laufenden Spiel, nicht nur im Entwurf.
- K-i `00-kritisch-einleitung.md` „R5-P-01 ist in Welt 1, 2 und 3 unabhängig bestätigt“: Für Welt 2 trägt das nur die Notiz des ersten Anlaufs (`gd-w2.md`, Belege nicht im Repo). `pr-w2.md` Z. 196: „in Welt 2 nicht eigens nachgestellt“, Z. 255 unter „Nicht geprüft“.
- K-j GD-W1-K1 „kritisch“: Grenzfall. Die Zeile selbst sagt „Weg B funktioniert, die Welt ist also durchspielbar“; `pr-w1.md` Z. 225: „keine Sackgasse durch GD-W1-K1“. Nach dem Maßstab „nicht abschließbar oder Fortschritt verloren“ ist das „wichtig“. Die Zusammenfassung zählt Rotkäppchen in Satz 3 zu „drei Blockern“.
- K-k `00-zusammenfassung.md` Reihenfolge Punkt 4 „der Lösungsweg dafür liegt vor“ und `00-kopf.md` „Jeder Abschnitt hat einen Lösungsweg als Befehlsdatei“: `belege/pr-w2/loesungsweg.txt` endet nach Block 6 (Wettkampftag 1, Z. 265 „Ende des spielbaren Wegs“). Für den Teil hinter der Umgehung gibt es Kontrollpunkte und Schritt-Tabellen (`pr-w2.md` B1, B2), keine Befehlsdatei.
- K-l `01-prolog-einordnung.md` und `09-weltuebergreifend.md` „rund siebeneinhalb Minuten“ Szenen bis zum gelösten ersten Rätsel: Die Zeittabelle in `pr-p.md` Z. 208–226 ergibt für die Szenen 74,8 + 137,8 + 104,0 + 70,2 = 386,8 s, also rund 6,5 min. 7,5 min kommen nur heraus, wenn man die Zeilen beim Nehmen und Benutzen (Tasse, Dose, Öffner, Öffnen, Füllen: 79,9 s) mitzählt.
- K-m `02-welt1-einordnung.md` „… stimmt an sechs Stellen, solange man in derselben Sitzung den eben gespeicherten Stand lädt“: falsche Bedingung. `pr-w1.md` T2.4: „solange zwischen Speichern und Laden kein Gegenstand vom Boden aufgehoben wird“. R5-P-01 ist gerade F5, nehmen, F9.
- K-n R5-P-09 „wichtig, unter Vorbehalt“: nur bei Tempo 4 gesehen (pr-p zweimal, pr-w2, pr-w3), in Tempo 1 an sieben Sitzungsanfängen nie. Für einen Spieler im Normaltempo nicht gezeigt; zählt in der Tabelle als „wichtig“.
- K-o R5-W1-44 „wichtig“ gegen R5-W2-06 „kritisch“: gleiche Klasse (älteren Stand in derselben Sitzung laden, danach ein Pflicht-Rätsel unlösbar), beide nur über `stand holen` gesehen. Uneinheitlich eingestuft.

## Bestätigt

(Zwischenstand) Kritisch: R5-P-01, R5-W1-34, R5-W2-24, R5-W2-17 selbst nachgestellt; R5-W2-28, R5-W2-06, R5-W3-22, R5-W4-11 Belegbilder angesehen, tragen die Beschreibung. Wichtig, bisher ohne Beanstandung: GD-P-05, R5-P-10, R5-P-12, R5-P-19, R5-P-27, R5-P-02, R5-P-24, R5-P-15, R5-W1-01, R5-W1-08, R5-W1-17, R5-W1-29, R5-W1-06, R5-W1-43, R5-W1-20.

## Nachgestellt

Alle vier Läufe am 2.12.2026 mit der Fernsteuerung, echte Klicks und Tasten, ohne Testmodus, je ein Godot-Prozess, am Ende `fs stop`. Arbeitsordner `/home/user/lauf/rc-sl`, `rc-fig`, `rc-inv`. Nichts im Code ausgelöst; `lies` nur lesend.

### 1. Speichern und Laden: R5-P-01 (älteren Stand in derselben Sitzung laden) – bestätigt

Befehle: `fs start rc-sl tempo=4 frisch`, `knopf Verstanden`, `knopf "Neues Spiel"`, `warte`, `taste f5`, `klick @teetasse`, `inv`, `taste f9`, `warte`, `objekte`, `inv`.

Ergebnis: Nach dem Nehmen `INVENTAR + teetasse (Max)`. Nach F9 (`GELADEN Platz 13`): `@teetasse Prop „Teetasse“ x 300–318, y 227–240 (unsichtbar)`, `Besitz Max: -`. Die Tasse ist weder im Raum noch im Inventar. Wie im Bericht beschrieben.

Fotos: `belege/rc/R5-P-01_a_tasse_genommen.png`, `belege/rc/R5-P-01_b_nach_f9_tasse_weg.png`. Code gegengelesen: `cq_raum.gd` Z. 765 (`p.visible = not I.has_item_been_collected(sn)`), `popochiu_inventory_item.gd` Z. 331–336 (Setter lässt `ever_collected` nie wieder falsch werden). Die Ursache ist gelesen, nicht durch eine Korrektur bewiesen; so steht es auch im Bericht.

### 2. Speichern und Laden: R5-W1-34 (Gespräch hängt nach Beenden und Laden) – bestätigt, zusätzlich über „Fortsetzen“

Befehle: `fs stop`, `fs start rc-sl tempo=4`, `stand holen w00_anfang` (im Hauptmenü), `klick @toadi` (5 Optionen), `option 0610` („Ich muss weiter.“), `taste f5` (`GESPEICHERT Platz 13`), `fs stop`, `fs start rc-sl tempo=1`, `knopf "1   Fortsetzen"` (`GELADEN Platz 13`, Dorfplatz), `klick @toadi`.

Ergebnis: `GESPRÄCH beginnt: Toadi`, danach `STEHT seit 20 Spielsekunden ohne Fortschritt … G.blocked=true dialog=Toadi`. `lies D.current_dialog._has_done_init` = `true`, `lies D.current_dialog.options.size()` = `0`. `taste esc`, `klick 320 200`, `rklick 320 200` ändern nichts (jeweils wieder `STEHT`). Das Spiel ist nur noch zu beenden.

Neu gegenüber dem Bericht: Der Fehler tritt auch über **„Fortsetzen“** auf (pr-w1 hatte „Laden → Schnellspeicher“ benutzt und „Fortsetzen“ unter „Nicht geprüft“ geführt). Das ist der Weg, den ein normaler Spieler am zweiten Abend nimmt.

Foto: `belege/rc/R5-W1-34_fortsetzen_toadi_gespraech_haengt.png`. Code gegengelesen: `popochiu_dialog.gd` Z. 204–207 (`build_options()` kehrt zurück, wenn `_has_done_init` gesetzt ist).

### 3. Figur außerhalb: R5-W2-24 (Leonidas nach Wettkampftag 1) – bestätigt, Ursache passt zu den Messwerten

Befehle: `fs start rc-fig tempo=4 frisch`, `knopf Verstanden`, `stand holen w2b_05_vor_tag1`, `lies C.get_character("Leonidas").position` → `(960.0, 300.0)`, `…_buffered_position` → `<null>`; `tempo 1`, `klick @startlinie` (Szene `W2_TAG1_…` läuft durch bis `LAGE frei`), `warte 5`, dann `lies …position` → `(-80.0, 300.0)`, `lies …_buffered_position` → `(-80.0, 300.0)`; `status`: „Leonidas bei Raum (-80,300) Bild-x -720“. Viermal `klick 5 320` bis an den linken Raumrand (Kamera x=0), `klick @leonidas` → `FEHLER Objekt leonidas liegt außerhalb des Bildes (Bild-x -104 bis -55 …)`.

Ergebnis: wie im Bericht. Position und Puffer stehen beide auf dem Laufziel, genau wie die Herleitung in `pr-w2.md` Teil 2 A es vorhersagt (`welt_2.gd` Z. 1255/1256: `laufen_zu` setzt den Puffer, `leo.position = leo_start` ohne Abgleich; `popochiu_room.gd` Z. 292 schreibt bei jedem Animationsbild den Puffer zurück). Code gegengelesen: `spiel.gd` Z. 991–1004 (`figur_hier` setzt `c.position = pos` ohne `sync_buffered_position()`), `cq_figur.gd` Z. 164–190, `popochiu_character.gd` Z. 1324–1340 und 1808. Nicht selbst geprüft: dass Leonidas auch nach Raumwechsel und Neustart draußen bleibt, und dass eine Korrektur an `figur_hier` den Fehler behebt.

Fotos: `belege/rc/R5-W2-24_a_vor_tag1_leonidas_da.png`, `belege/rc/R5-W2-24_b_nach_tag1_linker_rand_ohne_leonidas.png`.

### 4. Inventarleiste: R5-W2-17 – bestätigt, auch auf dem Weg nur mit Pflicht-Gegenständen

(a) Stand `w2_26_vor_R5_21_teile` (frischer Prozess, im Hauptmenü geholt): `inv` listet 21 Teile, Pixel-Feld bei x −58, Thunfischdose bei −19, Waage bei 605, **Messbecher bei 644, Brennspiegel bei 683, Essigkrug bei 722** (Bildbreite 640). `rad 400 24 runter 3` ändert nichts. `klick inv:messbecher` → `FEHLER … außerhalb des sichtbaren Teils der Leiste`. `maus 636 24` bis `maus 639 24` → „Gegenstand Messbecher“, `maus 630 24` und `maus 600 24` → Pfote (`TextureButton`). `klick 638 24` nimmt den Messbecher in die Hand. Der Bericht nennt für dieselben drei Teile x 638, 677 und 716; bei mir liegen sie 6 px weiter rechts, die Folge (nur der Streifen x 636–639 trifft den Messbecher, Brennspiegel und Essigkrug sind nicht erreichbar) ist dieselbe.

(b) Stand `w2c_18u_nach_R13_plan_ausserhalb` (Lauf c: nur Pflicht-Gegenstände plus das echte Inventar aus Welt 1, 20 Teile; liegt hinter den zwei Figuren-Umgehungen): `inv` → Diskus bei 624, Olivenkranz bei 663, **Paraden-Plan bei 702**; `klick inv:paraden_plan` → `FEHLER … außerhalb`; `maus 636 24` und `maus 639 24` → Diskus.

Ergebnis: Die Leiste blättert nicht; die Rechnung aus beiden Messungen ist Mitte des letzten Teils ≈ 332 + (Zahl − 1) × 19,5. Daraus: bei 15 Teilen liegt das neueste unter der Pfote, bei 16 und 17 ist es nur über einen wenige Pixel breiten Streifen am rechten Bildrand zu treffen, **ab 18 liegt es ganz außerhalb** (linke Kante ≥ 645). Die Einstufung „kritisch“ hält: Auch der sparsame Weg kommt auf 20 Teile, und der Paraden-Plan (Pflicht für R11a) ist dann nicht anklickbar.

Fotos: `belege/rc/R5-W2-17_a_leiste_21_teile.png`, `belege/rc/R5-W2-17_b_messbecher_nur_ueber_streifen_x636-639.png`, `belege/rc/R5-W2-17_c_leiste_20_teile_plan_ausserhalb.png`.

## Gesamturteil

(folgt)
