# Lessons Learned

Gesammelt aus der Arbeit an Prolog, Welt 1 und Welt 2 (6. bis 17. November 2026, Abschnitt 11 aus dem Review vom 17. November), ergänzt um Welt 3 und die Umsetzung des Reviews vom 20. November (bis 21. November 2026). Welt 3 und Welt 4 sind gebaut, ergänzt bis zum Review vom 21. November (Umsetzung 3. Dezember 2026). Das Dokument soll das Finale und spätere Arbeiten schneller machen: Was hat funktioniert, wo hat es mehrere Runden gebraucht, und wie sparen wir uns die beim nächsten Mal.

Die verbindlichen Regeln für Stil, Bausteine und Prompts stehen weiterhin in `grafik/00-stil-und-werkzeuge.md`, Entscheidungen in `entscheidungen.md`. Hier steht das Warum und die Arbeitsweise. Schalter und Aufrufe einzelner Werkzeuge gehören in deren `liesmich.md` (zum Beispiel `tools/grafik_w3/liesmich.md`, `game/tests/werkzeuge/liesmich.md`), nicht hierher.

## Die zehn wichtigsten Regeln

1. **Erst eine vollständige Liste, dann arbeiten.** Für jede Welt zuerst eine ID-genaue Statusliste aller Shots anlegen (Figuren, Posen, Bewegungen, Gegenstände, Räume, Effekte) und nach jeder Runde nachführen. Sonst fällt erst auf Nachfrage auf, dass „doch noch 27 fehlen“.
2. **Eine Stelle für jede Wahrheit.** Eine Gesamtliste statt mehrerer Offen-Listen, Prompts nur in `grafik/fertige-prompts/` auf main, alles Fertige schnell nach main.
3. **Ein Thread je Zuständigkeit.** Ein Thread für Prompts, Posen und Animationen, einer für den Welt-Einbau. Wer was macht, steht am Anfang fest.
4. **Läufe nie direkt von Gemini.** Bewegung aus dem Meshy-Clip, Aussehen aus dem gemalten Sprite (Teile-Rig), 8 Bilder nach Slynyrd-Schema, automatische Prüfung auf genau zwei Beine und keine Löcher.
5. **Posenbögen mit festen Spalten.** Höchstens vier Posen, jede in eigener Spalte, mindestens eine Kopfbreite Magenta dazwischen, Vorlage ist immer das saubere Konzeptblatt.
6. **Varianten im selben Chat aus dem Grundbild.** Zweite Fassungen (Tür offen, Nase ab) und Korrekturen per Maske, und beim Einbau nur die geänderte Stelle ins Grundbild setzen. **Vor jedem Einbau in einen bestehenden Raum dessen aktuellen Zustand und die Perspektive des Gegenstands prüfen** (feste Regel, Sebastian 21.11., Abschnitt 4).
7. **Breite Räume als ein Panorama.** Ein fertiges Bild im selben Chat auf 32:9 verbreitern lassen statt zwei Hälften einzeln zu erzeugen.
8. **Vor der Abgabe selbst so schauen wie Sebastian.** Figuren über den Hintergrund legen, Einzelbilder vergrößert prüfen, GIF in Spieltempo ansehen, und jede Welt vor dem Melden mit echten Klicks durchspielen, mit Speichern und Laden (Abschnitt 4, „Testen und Durchspielen“).
9. **Kosten vorher nennen und ehrlich zählen.** Budgetgrenze vor jedem Stapel, echte Kosten inklusive Wiederholungen und Vorlagen.
10. **Screenshot-Referenzen nur unter Linux aufnehmen**, vor jedem Push pullen, große Quellbögen nie nach main.

---

## 1. Wie werden Animationen gemacht?

### Was sich durchgesetzt hat

Wir haben fünf Wege ausprobiert. Geblieben ist eine Aufteilung nach Art der Bewegung:

| Bewegung | Weg | Warum |
| --- | --- | --- |
| Gehen und Rennen von Menschen | **Teile-Rig:** gemaltes Sprite in Teile zerlegt (Kopf, Rumpf, Arme, Ober-/Unterschenkel, Füße), Winkel aus einem Meshy-Clip, 8 Bilder | Figur sieht in jedem Bild aus wie im Stand, Bewegung ist echt und flüssig |
| Ganzkörper-Bewegungen von Menschen (Aufstehen, Fallen, Hinsetzen, Würfe) | Meshy-Clip als Vorlage, Teile-Rig oder gemalte Schlüsselposen | Bibliothek hat fertige Bewegungen, Timing stimmt |
| Gesten mit Gegenstand (Hämmern, Rühren, Stempeln, Reden mit Kelle) | **Posenbogen** aus Gemini/Meshy mit 2 bis 4 Schlüsselposen, Timing aus 3D-Clip, Zwischenbilder | Armhaltungen, die im Sprite nicht vorkommen, lassen sich nicht aus einem Bild herausdrehen |
| Tiere (Pixel, Minka, Ziegen, Sobek, Hofkater, Schildkröte) | Gemalte Posen Bild für Bild, Zwischenbilder gemalt oder per Code | Meshy riggt keine Vierbeiner, ein eigenes Blender-Rig für Pixel sah nach „anderer Katze“ aus. Überholt (R5-EXT-03): Meshy riggt Vierbeiner (`animation_type: quadruped`, 127 Clips), in Welt 4 für den Gepard genutzt. Für die vorhandenen Tiere (AP-06, 04.12.) ging es schneller ohne Rig: Posen als Meshy-Bild (image-to-image, Stand als Vorlage, 6 Credits je Bild) oder Gemini-Posenbogen, mit `tools/grafik_w4/bew_w4.py` auf den Stand ausgerichtet, Werkzeuge in `tools/nacharbeit/` |
| Atmen, Blinzeln, Mund, Schwanz, Ohren | Per Code aus dem vorhandenen Sprite | Kostet nichts, reicht bei 60 bis 190 Pixeln völlig |
| Effekte und lebendige Hintergründe (Wasser, Feuer, Wind, Wolken) | Godot-Ambiente-Ebene (`cq_ambiente.gd`, `ambiente:` in `tools/layout/*.yaml`), gemalte Einzelanimationen nur wo nötig | Ohne neue Bilder, wirkt sofort lebendiger |

### Was nicht funktioniert hat

- **Gemini malt Läufe in Seitenansicht schlecht.** „Vorderer Fuß“ und „anderer Fuß“ kann es nicht unterscheiden. Ergebnis: viermal dasselbe Bild (Toadi, Zeldina, Ziegen, Hermes), oder die untere Reihe ist eine Kopie der oberen (Minka). Auch mit acht einzeln beschriebenen Bildern, dunklerem fernen Bein und Spiegel-Prüfpunkt wurde es nicht zuverlässig. Den Durchschwung (Beine dicht beieinander) hat Gemini bei keinem Versuch übernommen.
- **Direkt gerendertes 3D-Modell** (Variante „b“ bei Toadi): Bewegung top, aber es wirkt technisch, Konturen und Farben passen nicht, Gesicht geht verloren. Mit viel Nachputzen besser, aber nicht für alle Figuren machbar.
- **3D-Körper mit aufgesetztem gemaltem Kopf** (erster „Mischweg“ bei Max und Opa): Körper und Kopf haben andere Linien, Opa wirkt kerzengerade statt gebückt. Verworfen.
- **Meshy-Modell aus drei Ansichten** statt einer: nicht näher am gemalten Max, eher erwachsener. 3D-Modelle sehen nie ganz aus wie die gezeichnete Figur.
- **Zu viele Zwischenbilder** (16 statt 8) machen Läufe zäh. Slynyrd: lieber starke Schlüsselbilder.
- **Arm aus dem Sprite herausdrehen** für Gesten (erster Alwin, erster Schmied): Vorbeugen und Hand an der Zange gehen so nicht. Sebastian hat beide sofort abgelehnt.

### Der Weg für einen Lauf, Schritt für Schritt

1. Meshy-Rig der Figur (oder ein vorhandenes Rig mit passender Gangart wiederverwenden; die Beinbewegung hängt nur am Clip, nicht am Körper).
2. Passenden Bibliotheks-Clip wählen: normales Gehen, schweres Gehen, Frauengang, Kiste tragen, Joggen. Ein Clip kostet 3 Credits und lässt sich auf jedes Rig legen.
3. Winkel je Knochen in Blender auslesen.
4. Sprite in Teile zerlegen, **Original-Beine aus dem Rumpf entfernen** und die Kleidung darunter schließen. Jedes Bein ein eigenes, geschlossenes Teil mit Kontur. Röcke und Roben: Saum schwingt, Füße laufen gegenläufig darunter.
5. 8 Bilder nach dem Schema Aufsetzen, Abfedern, Durchschwung, Hochpunkt und dasselbe mit der anderen Seite, etwa 60 bis 100 ms je Bild. Körper wippt mit.
6. Automatische Prüfung jedes Bildes: genau zwei Beine, lückenloser Umriss, keine Einzelpixel. Werkzeug seit 2.12. im Repo: `tools/lauf_rig/` (Rig `bein_rig.py`, Prüfung auf dem Spiel-Sheet `beine_pruefen.py`, Liesmich dort).
7. Lauftempo an die Schrittlänge anpassen, sonst rutschen die Füße (Max: 150 px/s war der Kompromiss).
8. Kontaktbogen mit allen Einzelbildern plus GIF alt/neu an Sebastian, erst nach OK einbauen.

### Seitengang nach Bewegungsvorlage (14.12., Max)

Nach sieben gescheiterten Runden mit Clip-Winkeln, Render und Pixelflicken hat Sebastian den neuen Max-Gang in drei Runden abgenommen. Werkzeug: `tools/lauf_rig/seitengang.py`, Einbau über `seitengang(fid)` in `tools/nacharbeit/stufe_c.py`.
- **Bewegung aus einem KI-GIF, Pixel aus dem Stand.** Sebastian lässt Gemini aus dem Stand-Sprite (6-fach, weiß) ein GIF „auf der Stelle“ machen. Daraus kommen nur Schrittmuster, Wippen und Takt, nie Pixel.
- **Fußbahn statt Winkel:** Der Standfuß wandert gleichmäßig nach hinten. Er setzt mit der Ferse auf, rollt ab und kippt beim Abrollen um einen festen Punkt an Ferse oder Spitze. Knie per IK. Dann rutscht nichts, und der Bodenkontakt lässt sich je Bild nachmessen.
- **Hose je Pixel aus dem Querprofil** (Umriss, Naht, Linie, Umschlag), Schuh = Stand-Schuh mit RotSprite gekippt. Den Umschlag 2 px in den Schuh ziehen, sonst sieht man die gerade Oberkante des gekippten Schuhs.
- **Tempo:** Im Spiel bewegt sich die Figur laufend, das Bild steht aber je Takt still. 100 ms je Bild bei 12 px je Bild wirkte „schwebend“. Lösung: 16 Bilder aus derselben Bahn (44 ms, 6 px je Bild). Max geht jetzt 135 px/s, 96 px je Doppelschritt (Sebastians Wahl).
- **Vorschau-Ausschnitte breit genug wählen.** Ein zu schmaler Ausschnitt hat Fußspitzen abgeschnitten, und Sebastian hielt das für einen Fehler im Gang.
- **Vergleich immer im echten Spieltempo** mit laufender Figur im Raum (20-ms-Takt) zeigen, alt und neu übereinander.
- **Opa (7 Entwürfe):** Hand nie verbiegen (Scherung wirkte „gummiartig“, „wie ein Pendel“) und nie ohne Handrücken (dann „schwebt“ sie). Gelungen: Maske Pixel für Pixel je Zeile (`arm.zeilen`), Finger als festes Stück, Handrücken oben fest am Jackensaum und nach unten mitgezogen (`starr_ab`). Pantoffel nicht frei erfinden („Farbpansche“), sondern aus den Stand-Pixeln schneiden und nur kürzen; kaum kippen. Beine nicht vor die Jacke ragen lassen (Hüfte gegen den alten Gang messen). Saum hinten tiefer und leicht ausgestellt wie im Stand. `schritt_px` bei überlappenden Schuhen fest eintragen (Band-Messung 64 statt gebauter 72).

### Posenbögen richtig bestellen

- **Vorlage ist immer das saubere Konzeptblatt**, nie das Spiel-Sprite. Mit Sprite-Vorlage malt Gemini Pixel-Art nach, die beim Verkleinern verschwimmt.
- Höchstens vier Posen. Jede Pose in einer eigenen, gleich breiten Spalte mit mindestens einer Kopfbreite freiem Magenta dazwischen, nichts ragt in die Nachbarspalte. Lieber kleiner zeichnen lassen.
- „Frozen still pose“ statt Bewegungswörtern („mid-leap“, „getting up“ erzeugen Bewegungsunschärfe und Geisterfiguren).
- Hintergrund `solid flat magenta (#ff00ff)`, nie „transparent“ (Gemini malt ein Schachbrett und löscht dann weißes Haar mit).
- Gegenstände, mit denen die Figur arbeitet, **im Bild mitzeichnen** und festlegen, wo sie bleiben: Ohne Kessel sah Alwins Rühren wie Zeigen aus, Humberts Krug „verschwand“, das Hufeisen muss in jedem Bild auf Amboss-Höhe liegen.
- Wortgleiche Figurbeschreibung mit Hex-Farben (CHARACTER LOCK) und das Raster STYLE, SUBJECT, PALETTE, ACTION, END POSE, CAMERA, NEGATIVE.
- Endpose und Anzahl Bilder ausdrücklich nennen, Gemini liefert sonst eine mehr oder weniger.
- Nur eine Reihe. Bei zwei Reihen kopiert Gemini die obere nach unten.
- Den Kater in Prompts „the tomcat“ nennen. „Pixel“ blockiert Gemini als Google-Marke.

### Nach dem Bauen prüfen (sonst findet Sebastian es)

Diese Fehler hat Sebastian gefunden, nicht wir. Sie gehören in die automatische und visuelle Prüfung vor jeder Abgabe:

- halbe Hände, fehlende Pfoten, ein Bein zu viel, „vier Beine“ durch Reste im Rumpf
- abgeschnittener Po hinter Schürze (Humbert, Schmied), Lücke zwischen den Beinen mit Hintergrundfarbe gefüllt (Zauberstabmacher)
- Lücke zwischen Arm und Kiste fälschlich geschlossen (Rotkäppchen, Zeldina)
- Farbsprünge (Stempel grün statt braun, Hammerkopf rot), Eimer wechselt die Seite
- Figur in Gesten kräftiger als im Stand: alle Bilder automatisch auf höchstens 5 % Größenabweichung zum Stand prüfen
- Gesten springen von Pose zu Pose: Zwischenbilder und weicheres Timing gleich mitbauen

---

### Nachtrag 2.12. (AP-01): eine Figur, eine Zeichnung

- **Ruhe, Reden und Gesten aus demselben Bild.** Pixel hatte eine alte Ruhe (schräg von hinten) und ein neues Reden (seitlich): 91,6 % der Fläche wechselten bei jedem Satz. Billigster Weg war kein neues Bild, sondern das erste Redebild zur Ruhe zu machen und daraus per Code Atmen, Blinzeln, Ohr und Mund zu bauen (`tools/figuren/pixel/ein_kater.py`). Jetzt 0,2 %.
- **Gesten auf die Ruhe schieben.** Gesten im selben Stil lagen 2 bis 9 px versetzt zur Ruhe, weil sie beim Einbau am alten Ruhebild ausgerichtet wurden. Waagrecht verschieben (Fußlinie fest) und erstes und letztes Bild = Ruhebild.
- **Reden in der Haltung, in der die Figur gerade ist.** Steht Pixel, redet er mit `talk_stehen`; vorher sprang er für jeden Satz ins Sitzen (7 Wechsel in 90 s, im Film nachher keiner mehr).
- Umbauten eines fertigen Sheets immer aus einer eingefrorenen Kopie (`sheet_vor_ap01.png`) rechnen, damit das Skript beliebig oft laufen kann.

### Nachtrag 2.12. (AP-02): Mund statt Pose

- **Abgelehnt, und warum:** Der Mund-Umbau aus `talk_alt` hat die Zahlen verbessert (bewegte Fläche 0,1 bis 18 % statt bis 107 %), Sebastian gefiel er aber nicht besser, und der Mund passte nicht. Bei vielen Figuren ist der Mund schon im Standbild offen, und `talk_alt` ist eine neu gezeichnete Kopfreihe ohne geschlossenen Mund. **Erst das Ruhebild prüfen: Ist der Mund zu?** Wenn nicht, hilft kein Umsetzen, dann braucht es gezeichnete Mundstellungen. Und eine kleine Messzahl ist kein Ersatz für das vergrößerte Bild und das GIF im Raum, bevor es Sebastian sieht.
- **Mund von Hand: erst die Stelle finden.** Bei Tiro lag der vermutete Mund in Wahrheit unter der Nase; der echte Mundstrich saß vier Zeilen tiefer. Vor dem Setzen die Gesichtspixel als Raster ausgeben und das Gesicht zehnfach vergrößert ansehen. Mundstufen sind bei 200 px Figurenhöhe 2 bis 4 Pixel; im Bart braucht „offen“ Zähne (Weiß), sonst sieht man es nicht.
- **Mundstufen aus dem alten talk ablesen (8.12.).** Bei den meisten Gemini-Figuren ist ein talk-Bild das Ruhebild mit gemaltem Sprechmund; der Unterschied (6 bis 40 Pixel) ist der Mund. Daraus baut `mund_hand.py` (`AUS_TALK`) zu, halb und offen ohne Handarbeit. 41 von 50 Figuren gingen so; von Hand blieben Max, Opa (Grinsen mit Zähnen) und Köpfe, deren talk nur ein neu gezeichneter Kopf ist. Max' Käsemann-Blatt danach neu erzeugen (`tools/grafik_w4/kaesemann.py`).
- **„Mir fehlen die Bewegungen beim Reden“ betrifft alle Figuren.** Ein ruhiger Mund allein wirkt steif. Deshalb kommen Gesten jetzt an jede dritte Zeile aller Menschen in Welt 1 und 2, im Wechsel aus einer kurzen Liste je Figur.

- **Mund-Schleifen lagen schon im Sheet.** 32 Figuren der Welten 1 und 2 redeten mit Ganzkörper-Posen (46 bis 107 % der Fläche bewegt), obwohl `talk_alt` eine Mund-Schleife hatte. `tools/reden_mund.py` setzt nur die Stelle, an der sich die `talk_alt`-Bilder unterscheiden, auf das Ruhebild: jetzt 0,1 bis 18 %. Das alte Reden bleibt als `reden_pose` und kommt über `tools/reden_gesten.py` an jede fünfte Zeile (Ausrufe zuerst), wie Max' Regel vom 17.11.
- **„Wo sich die Bilder unterscheiden“ reicht nicht, wenn die Quelle Bild für Bild neu gezeichnet ist.** Bei Philosoph (Fass wackelt), Smaugi (Naht im zweiten Bild), Archimedes, Waldemar und Fächerwedler war die Fläche fast die ganze Figur. Dort ein festes Mundfeld setzen und jedes Bild für sich ausrichten. Vorher immer die erkannte Fläche je Figur ausgeben lassen und die großen ansehen.
- **Flache Bilder sehen „heller“ aus, ohne andere Farben zu haben.** Smaugis `schniefen` nutzte nur Farben des Stands, aber ohne Schatten und dunkle Kontur. Abhilfe: Schattenfarbe des Stands dorthin übertragen, wo die Pose gleich ist; wo sie abweicht (Kopf), entstehen sonst Geisterbilder.
- **Mundlänge aus derselben Datei, die spielt.** Popochius Sprach-Cues waren nie belegt, der Mund richtete sich darum nie nach der Aufnahme. Jetzt fragt `_mund_schliessen` `Klang.stimme_zu()`; ein Test mit einer stillen WAV-Datei bekannter Länge prüft das (Achtung: `AudioStreamWAV` ist ohne Angabe 8 Bit, die Länge verdoppelt sich sonst).

### Nachtrag 2.12. (AP-04): Figuren springen zurück

- **Nie `position =` auf eine Figur.** Popochiu merkt sich jede Figur zusätzlich in `_buffered_position` und setzt sie bei jedem Bildwechsel dorthin zurück. Immer `Spiel.hinstellen(figur, pos)` (oder `CQFigur.hinstellen`). Ein Tween auf `position` ist während des Laufs sicher, weil er jedes Bild neu schreibt; danach braucht es den Abgleich, sonst springt die Figur beim nächsten Bild an den Start.
- **Testmodus darf den Fehler nicht verstecken.** `laufen_zu` sprang im Test nur auf das Ziel und ließ den Puffer leer; darum sah kein Test die Blocker. Jetzt nutzt auch der Testmodus `hinstellen`, und jeder Anspieltest meldet Figuren außerhalb des Raums.

### Nachtrag 2.12. (AP-05): Standplätze

- **Ein Ausschnitt aus dem Hintergrund als Vordergrund muss genau freigestellt sein.** Im Pult vor Cicero steckten Himmel, Bäume und Menge; über der Figur sahen die wie Löcher aus („blinde Flecken“). Nach jedem Vordergrund-Teil die Figur dahinter vergrößert ansehen, besonders an den Rändern.
- **Standplätze per Test prüfen, nicht per Auge.** `Spiel.standplatz_probleme` simuliert das Ansprechen jeder Figur von links und rechts. Die Liste der Funde war kurz und genau (Nudelbude, Turmkeller, Agora), die anderen Fälle (Figuren hinter Tresen) waren gewollt.
- **Neues Hingehen bricht Sonderfälle.** Pixel sprang auf den Balken nur, solange er nicht erst zum Hotspot lief; der Test im echten Modus (`--echt`) hat das gefunden, der Testmodus nicht. Sonderziele (`Balken`) überschreiben `_pixel_benutzt`.

### Nachtrag 2.12. (AP-09): Blenden und Belohnungen

- **Popochius `PLAY_MODE` heißt vom Bild aus gedacht:** `IN` öffnet die Szene, `OUT` deckt sie zu. Am Welt-Ende stand `IN`, darum öffnete sich der Kreis auf die alte Szene. Nach einer eigenen Blende `R.goto_room(raum, false)`, sonst blendet der Raumwechsel die alte Szene erst wieder ein.
- **Szenen mit automatisch weiterlaufendem Text aufnehmen:** `E.settings.auto_continue_text = true` im Probe-Skript, Bild alle 0,5 s; so sieht man in einer Minute, ob die beschriebene Handlung im Bild passiert.
- **Lange Szenen teilen statt kürzen:** Ein Gegenstand, den der Spieler selbst übergibt (Mitbringsel auf Opa), ist die natürliche Pause. Der Rest kommt beim nächsten Ansprechen oder vor der nächsten Rätselhandlung (Drehknopf), sonst fehlt ein Hinweis. Für ältere Spielstände braucht jeder Teil einen eigenen Schalter, und „Rest offen“ gilt nur, wenn der neue Teil-1-Schalter gesetzt ist. So spielt ein alter Stand nichts doppelt.
- **Inventarbilder sind für die Welt zu groß.** Das Drachenei als Inventarbild war auf der Werkbank so groß wie Opas Kopf. Wer ein Inventarbild in den Raum stellt, braucht eine Skala je Gegenstand (`MITBRINGSEL_SKALA`).
- **Gesten, die eine zweite Figur mitmalen** (Max melkt mit gemalter Ziege), brauchen dasselbe wie `minka_umgarnen`: Die Raumfigur ist für die Dauer unsichtbar. Sonst stehen zwei Ziegen übereinander.
- **Kamera zum Sprecher statt Stimme aus dem Off:** In breiten Räumen spricht eine Figur oft außerhalb des Bildes. `Spiel.sagen` schwenkt die Kamera hin und zurück, und `CQFigur.walk` gibt sie Max zurück, sobald er losgeht. Das braucht keine Änderung je Raum.
- **Begleiter nach einer Szene hinlaufen lassen, nicht hinstellen:** `_zustand_anwenden()` stellt Begleiter an ihren Platz bei Max. Nach einer Szene, in der Max weit gegangen ist, springen sie sonst. `Welt1.begleiter_hinlaufen()` vorher aufrufen.
- **Der Partner darf nicht hinter einem hohen Prop stehen** (Sebastian, 4.12.: in Kapitolis verdeckte der Amboss Pixel bis auf den Kopf, gerade in der Szene, in der er auf Pixel fällt). `CQRaum.partner_platz()` überspringt Plätze hinter sichtbaren Props über 30 Pixel Höhe (`hinter_prop()`) und nimmt dann die andere Seite. Beim Betreten ist die Navigation manchmal noch nicht bereit; dann gilt der freie Platz ohne Laufweg statt des ersten Vorschlags. Probe: `tests/werkzeuge/kapitolis_amboss_aufnahme.gd`.

### Nachtrag 2.12. (AP-03): Schrittweite statt Augenmaß

- **Die Schrittweite gehört zum Gang, nicht zum Aufruf.** `tools/schritt.py` misst je Gang-Sheet, wie weit der Standfuß in einem Zyklus wandert, und schreibt `schritt_px` in die Figurendaten. `CQFigur` lässt die Beine dann so schnell laufen, wie die Figur sich bewegt, begrenzt auf das 0,6- bis 1,6-fache. Ein falsches Tempo in einem `laufen_zu` rutscht deshalb weniger, und eine ungenaue Messung verzerrt die Bewegung nicht.
- **Eine Geschwindigkeit für den ganzen Zyklus suchen, nicht je Bildwechsel.** Die Messung je Bildwechsel lag bei Max 20 % daneben, weil Fußwechsel und Ausreißer mitzählten. Die beste gemeinsame Verschiebung des Bodenbands über alle Bildwechsel traf Max (150 px/s) und den Hexenschuss-Gang (59 px/s) so, wie der Review sie im Spiel bestätigt hatte. Wo die Messung nicht greift (Opa mit 12 Bildern, Rennen mit Flugphase, Tiere), steht ein fester Wert mit Grund in `FEST`.
- **Gemalte Vierbeiner-Gänge laufen oft auf der Stelle.** Bei Minka wandern die Pfoten im Bild nicht nach hinten, deshalb rutscht sie bei jedem Tempo. Das lässt sich nicht mit Zahlen beheben, nur mit einem neuen Gang (AP-06).
- **Werkzeuge, die Figurendaten neu schreiben** (`ein_kater.py`, `figur.py`, `gesten_einbau.py`), lassen `schritt_px` weg. Danach `python3 tools/alles_pruefen.py --erzeugen`, dann schreibt `schritt.py` den Wert wieder.
- **Ruhe-Schleifen nicht im Gleichtakt:** Der Startpunkt kommt aus dem Namen der Figur. Er ist fest, also bleiben Bildvergleiche reproduzierbar, und keine zwei Figuren wechseln gleichzeitig.

### Nachtrag 4.12. (Leonidas tritt zurück)

- **Rückwärtsgehen = eigener Gang in umgekehrter Bildfolge.** Der Clip „step back“ als Schleife sah falsch aus (Sebastian, 4.12.: „das Drehen und der Rückwärtslauf passen nicht“): ein einzelner Schritt wiederholt sich, die Füße rutschen, der Rumpf springt beim Wechsel. Der umgekehrte Gang hat dieselbe Schrittweite (`FEST` in `tools/schritt.py`), also stehen die Füße bei jedem Tempo fest. Im Spiel `laufen_zu(ziel, tempo, "rueckwaerts", true)`: die Figur behält die Blickrichtung. Muss sie sich erst umdrehen, kurz innehalten, dann losgehen.
- **Hüfte mittig unter den Rumpf, nicht auf das nahe Bein im Stand.** Bei Leonidas' breitbeiniger 3/4-Pose stand die Hüfte erst über dem rechten Bein (x 117) mit 14 px Abstand zur fernen Hüfte; die Beine kreuzten sich zu einem X (Sebastian, 4.12.). Mitte des Bunds und wenige Pixel Abstand ergeben ein sauberes A. Danach die Beindicke am Stand messen (bei Leonidas 26 und 23 px statt 20 und 18), sonst stehen dünne Röhren unter einem breiten Oberkörper (Sebastian: „die Beine passen noch nicht zum Oberkörper“).
- **Breitbeiniger Stand:** Das Rig baut beide Beine aus dem nahen Bein. Fehlt dem nahen Bein ein Merkmal (bei Leonidas der Hosenstreifen), malt man es in ein `bein_bild` und lässt das Stand-Sprite unverändert. Liegt die Fußlinie danach zu hoch, die Bein-`laenge` in Schritten von 1 px erhöhen, bis `animation_einbau.py` weder „Fußlinie … statt …“ noch „unter der Fußlinie abgeschnitten“ meldet.

### Nachtrag 4.12. (Haltungsvorlagen Welt 4)

- **Text zu Bewegung ist in Sekunden fertig** (Swift 3 Credits, Prime 10 Credits; beide liefern nur ein Skelett, Prime als FBX). Elf Clips für die Welt-4-Posenbögen kosteten 40 Credits statt der geschätzten 43.
- **Rendern mit Licht geht in der Cloud nicht** (kein EGL für Blender). Strichfiguren aus den Gelenken reichen als Haltungsvorlage und brauchen kein Grafiksystem.
- **FBX-Knochen zeigen nicht zum Kind.** Bei Prime- und Bibliotheks-Clips Linien von Gelenk zu Gelenk ziehen; sonst zerfällt die Figur in lose Striche.
- **Clips mit Weg** (Anlauf, Ausrutschen) je Bild am Becken zentrieren, sonst wird die Figur winzig.
- **Gesten quer zur Kamera** (Winken, Schulterzucken) zeigt die Seitenansicht kaum. Dort trägt der Prompt die Pose, die Vorlage nur Stand und Rumpf.

## 2. Wie wird eine saubere Struktur gehalten?

- **Besitzerregel aus `00-aufbau.md` gilt auch für Grafik-Listen.** Es gab zeitweise `welt-2-offen.md`, `welt-1-offen.md`, `00-offen-prolog-welt-1-welt-2.md`, eine ältere Kopie auf Sebastians Rechner und ein Artifact mit „benötigten Bildern“. Sebastian: „ein reines Chaos, wo welche Prompts stehen.“ Künftig: **eine** Gesamtliste je Abschnitt (Vorbild `grafik/status-alle-shots.md`), andere Listen verweisen nur darauf.
- **Statusliste mit IDs von Anfang an.** Jede Zeile: ID, Titel, Art, Quelldatei oder „fehlt“, gebaut ja/nein, im Spiel (main / Branch / nein), Grund und Zuständigkeit, wenn offen. Effekte und lebendige Hintergründe gehören mit hinein. Nach jeder Runde aktualisieren und die Zahlen je Status melden.
- **Den Status setzt der Einbau-PR** (20.11.): „wartet auf Abnahme“ und „im Spiel“ nicht im selben PR mischen. In Welt 3 standen 113 von 133 Zeilen auf „nein“, obwohl sie eingebaut waren; nachgeführt am 21.11., mit `tools/grafik_fundstellen.py` als Gegenprobe.
- **Übergabe PC → Cloud-Thread über einen Übergabezweig** `claude/<welt>-transfer` (20.11.): nie mergen, nach dem Einbau löschen.
- **Erzeugte Dateien nie von Hand mergen.** Alles in `grafik/fertige-prompts/` erzeugt `tools/prompts_zusammensetzen.py` aus den Grafik-Dateien. Bei Konflikten die Quellen mergen und das Werkzeug neu laufen lassen. Gleiches gilt für `game/daten/` und `texte.csv`.
- **Abweichungen dokumentieren.** Wenn das fertige Bild von Skizze oder Motiv abweicht (Klassenzimmer neu aufgeteilt, Brücke mit Rampen), steht das je Raum in „Umgesetzt und Abweichungen“ der Grafik-Datei. Ab dem fertigen Bild gilt das Bild, nicht mehr die Skizze. Motive vor dem Malen mit dem Spiel abgleichen (Welt 2: fünf Motive beschrieben die Dinge in anderer Reihenfolge als das Spiel).
- **Nacharbeiten als Liste führen.** Jede Nachfärbung, jedes eingesetzte Objekt, jede übermalte Stelle in `offene-punkte.md` (P15) mit Raum, Stelle und Grund. Das hat das spätere Review und den Aseprite-Durchgang stark vereinfacht.
- **Originale aufheben.** Gemini-Bilder in voller Größe unter `E:\Claude\Spiele-Basis\assets\max\quelle\…`, 3D-Modelle und Rigs unter `…\Grafiken\3d\<figur>`, Aufgaben-IDs in einer Textdatei. Nie aus Screenshots arbeiten.
- **Große Quellbögen bleiben außerhalb von main.** PRs mit Quellmaterial (Nacht-Einbau: 330 MB) per Squash mergen.
- **Fertiges schnell nach main.** Lange liegende Branches haben mehrfach zu Doppelarbeit und „welche Prompts gelten?“ geführt. Sobald etwas geprüft ist: PR, CI grün, merge, lokalen Ordner nachziehen.
- **Ein PR je Arbeitspaket, lange Arbeiten zwischendurch pushen** (WF-01, WF-06, 03.12.). Das Review vom 21.11. lief ins Nutzungslimit, als fast nichts gesichert war, und die Umsetzung landete als Sammel-PR mit 944 Dateien. Review und Umsetzung kommen in getrennte PRs. Squash nur, wenn Quellmaterial im Zweig lag.
- **Review-Belege bleiben klein und außerhalb von main** (WF-07, 03.12.). Belege machten 71 % des Repos aus. Künftig liegen sie auf dem Zweig `belege`; auf main kommen nur Belege, auf die der Bericht verweist, GIFs als Ausschnitt, keine erzeugbaren Grundaufnahmen. `alles_pruefen.py` meldet neue Dateien über 2 MB unter `docs/review/`.
- **Gemergte Zweige löschen.** In den Repository-Einstellungen „Automatically delete head branches“ einschalten; Zweige mit offenem PR bleiben.

---

## 3. Wie viele Threads gleichzeitig?

**Empfehlung: zwei Arbeits-Threads plus die Sitzung auf dem PC, höchstens drei.**

Am 14. und 15. November liefen meist zwei Threads parallel („Offene Grafik-Prompts optimieren“ und „Welt 2 grafisch ins Spiel bringen“), dazu die Remote-Control-Sitzung auf dem Rechner und zeitweise ein Review- oder Fix-Thread. Das hat gut funktioniert, wenn die Zuständigkeit klar war, und schlecht, wenn nicht:

- **Gut:** Welt 2 baut Räume ein, der andere Thread macht Posen, Animationen und Merges. Ein Review-Thread, der nur prüft und nichts ändert, parallel zu einem Fix-Thread.
- **Schlecht:** Beide Threads führten Posenbögen für Welt 2, bis Sebastian klarstellte, wer zuständig ist. Prolog- und Welt-1-Thread arbeiteten im selben lokalen Ordner, deshalb konnte einer die neuen Gänge nicht im Spiel prüfen. Screenshot-Referenzen wurden von zwei Threads auf unterschiedlichen Rechnern aufgenommen und fielen wechselseitig durch.

Regeln für parallele Threads:

1. **Zuständigkeit beim Start festlegen** und in den Thread-Auftrag schreiben: welche Dateien, welche IDs, wer merged. Grafik-Notiz und Prompts einer Welt haben genau einen Besitzer-Thread, und jeder PR bekommt einen neuen Zweig (20.11.: Stadtstraßen-Prompt lief in zwei PRs).
2. **Ein Thread übernimmt die Merges nach main** (bisher der Prompt-/Animations-Thread, weil dort `gh` verfügbar war). Andere Threads melden „Branch X ist fertig, main schon eingemischt, Test grün“.
3. **Gemeinsamer Code wird angekündigt** (Beispiel: `CQFigur.laufen_zu` bekam einen dritten Parameter). Dateien, die beide anfassen (Figuren-JSON, `cq_raum.gd`, Screenshot-Referenzen), haben einen Besitzer.
4. **Jeder Thread arbeitet in eigenem Checkout oder Worktree**, nie im gemeinsamen Ordner `E:\Claude\Spiele-Basis\projekte\max-against-the-world`, in dem Sebastians Godot-Änderungen liegen.
5. **Vor jedem Push pullen** und main einmischen.
6. Ein dritter Thread lohnt sich nur für klar abgegrenzte Arbeit (Review, Audio, ein Fehler). Mehr als drei bringt nichts, weil Sebastian die Bilder liefert und abnimmt und damit der Engpass ist.
7. **Arbeitspakete parallel im selben Checkout** (Welt-3-Review, 21.11.): Jedes Paket ändert nur seine eigenen Dateien und committet nicht selbst; was eine Datei eines anderen Pakets bräuchte, wird gemeldet statt geändert.
8. **Die Grenze von drei gilt für Threads, die dieselben Dateien schreiben**, nicht für Prüfer. Prüfer laufen in Wellen von höchstens sechs (17 gleichzeitige Prüfer liefen am 21.11. ins Nutzungslimit). Jeder Prüfer legt seine Notiz als erste Handlung an und sichert sie nach jedem Block; Kontrollpunkte und Lösungswege kommen ins Repo, nicht auf einen Rechner.
9. **Lange Läufe** (voller Testlauf, Klick-Durchlauf, Builds über 10 Minuten) laufen auf Sebastians PC, wenn er an ist (abends, Wochenende), sonst in der Cloud. Die GitHub-Actions-Minuten sind aufgebraucht (03.12.), ein grüner Check auf GitHub ist dann kein Beleg.

---

## 4. Wie läuft der Einbau?

### Hintergrund

1. Sebastian (oder Claude) erzeugt das Bild mit Prompt plus Layout-Skizze. Bei schwierigen Räumen Positionsangaben in Prozent dazuschreiben.
2. Claude prüft gegen Skizze, Motiv und Rätsel **bevor** gemalt wird, was danach kommt (Varianten). Typische Funde: doppelte Pyramide an der Naht, orange Fläche, Ausgänge zu nah beieinander, Turm zu klein für den späteren Gag.
3. Original in voller Größe ablegen (PNG, „Bild speichern unter“), nicht als Screenshot und nicht als ZIP über den Chat (kam einmal leer an).
4. `tools/pixelieren.py` auf 640×360 (Breitbild 1280×360), 32 Farben; Räume mit kleinen, kräftigen Farben (Sparschwein, Laser) brauchen 40 Farben oder Nachfärben (21.11.). Kleine Dinge, die dabei untergehen (Grammophon, rosa Schloss, Kesselfeuer, Pilzhüte), gezielt nachfärben und in P15 eintragen.
5. Gegenstände, die Max mitnimmt, als eigene Sprites ausschneiden und die Stelle übermalen (Aseprite-Skript im Batch-Modus).
6. Laufbereich, Klickflächen, Ausgänge und Figurenplätze **am fertigen Bild** vermessen, nicht an der Skizze. Klickflächen, die einen Zustand zeigen (Pfütze, Scherben, Datenanschluss, Brille), bekommen dieselbe Bedingung wie das Bild (20.11.). Größen auch gegen Möbel messen: Max ist etwa 1,75 m, Tischplatte etwa Hüfthöhe, Tür etwa 1,2 × Max; `skala` 1,0 vorn und die Tiefe aus dem Rohbau (Welt 3, 21.11.).
7. Figuren über das Bild legen und je Raum prüfen: Steht jemand vor dem Pult oder im Weg? Stimmt die Blickrichtung? Verdeckt eine Figur einen Gegenstand? Passt die Größe zum gemalten Publikum?
8. Bildschirmfoto des Raums, Test der Welt, pushen. Den vollen Durchspieltest und `pruefen.py` lässt die CI beim PR laufen; lokal reichen Bildschirmfoto und Welt-Test, solange keine Spiellogik geändert wird (Sebastians Entscheidung vom 13. November). Über Klickflächen und Figurenplätze sagt nur ein Test etwas, der klickt (Stufe 3, siehe „Testen und Durchspielen“); ein Regeltest wie `welt_2_anspiel` reicht dafür nicht.

### Bild in einen bestehenden Raum einsetzen (feste Regel, Sebastian 21. November 2026)

**Vor jedem Einbau eines Bildes in einen bestehenden Raum zuerst den aktuellen Zustand des Raums (welcher Hintergrund, welche Variante gilt gerade) und die Perspektive des Gegenstands prüfen.** Anlass: Gemini malte den Kapsel-Kasten gerade von vorn, Sebastians Kasten ist schräg von oben gemalt (Hinterkante 35 px nach rechts versetzt), der Deckel saß daneben.

1. Aktuellen Hintergrund und Variante aus dem Layout nehmen, nicht aus Erinnerung oder der ersten Fassung.
2. Fluchtkanten und Ecken des Gegenstands im Hintergrund vermessen (Raster-Zoom).
3. Die Vorlage für Gemini aus dem aktuellen Hintergrund ausschneiden und die Schrägsicht im Prompt nennen.
4. Beim Einsetzen nur die geänderten Teile übernehmen (bei der Kapsel Deckel, Öffnung und Max; die Vorderseite bleibt aus dem Hintergrund) und auf die gemessenen Kanten umrechnen (`tools/grafik_w3/kapsel_v02.py`). Ein Gemini-Bild (0,07 $) reichte.
5. Erst dann vergrößert im Raum ansehen und zeigen.

Dasselbe gilt für Effekte, die eine Figur zeigen: immer aus Bild 0 des aktuellen Spiel-Blatts bauen. Der Hausmeister rollte zuerst aus dem alten Stand, mit dem Mopp oben und in falscher Größe (`tools/grafik_w3/hausmeister_rollen.py`). Bildfolgen mit Möbel (Kapsel) hängen am Hintergrund: Wird der Raum neu gemalt, müssen sie mit.

### Figuren und Animationen

1. Bogen freistellen (Magenta), auf Spielgröße und Palette der Figur bringen.
2. Bewegung bauen (siehe Abschnitt 1), Kontaktbogen und GIF zeigen.
3. Nach Freigabe auf eigenem Branch einbauen, Figuren-JSON (`von`, Anzahl, `ms`) und Szene anpassen.
4. Godot importiert geänderte Bilder neu. Werden Sprite-Blätter breiter, schneidet ein alter Import-Cache die Figuren halb ab: neu importieren und den Editor neu starten.

### Zustände und Varianten

Varianten entstehen im selben Chat aus dem Grundbild. Gemini verändert dabei trotzdem Kleinigkeiten (Menge, Pflaster, Verschiebung). Deshalb **nur die geänderte Stelle nach ihrem Umriss** ins Grundbild setzen, nie als Rechteck (sonst Kante an der Agora-Statue). Dann springt beim Wechsel nichts.

Welt 3 (20. November 2026): Die Farbdifferenz allein findet auch Geminis Verschiebungen im ganzen Bild. **Die Suche auf grobe Rechtecke beschränken** (`BEREICHE` in `tools/grafik_w3/raeume_pixelieren.py`) und innerhalb davon nach Umriss übernehmen; wo der Umriss zerfällt (gekippter Eimer), das ganze Rechteck nehmen. **Eine gemeinsame Palette für Grundbild und Varianten**, sonst verfärbt sich beim Wechsel der ganze Raum. Zustände, die unabhängig voneinander kommen (Schnee, Kaffee), als eigene Varianten plus Kombination; `hintergrund_nach` nimmt dafür auch Schalter und „A+B“.

Effekte und Varianten (21. November 2026):

- **Ausschnitt-Effekte gegen jede Hintergrund-Variante bauen** (die Küche hat ab R4 andere Farbwerte) und im Layout mit `wenn`/`sonst` trennen.
- **Effektstreifen gegen den Hintergrund vergleichen**, nicht nur zwischen den Bildern; sonst verschwinden feste Teile wie die Weckerziffern.
- **Einmalige Effekte, die einen neuen Hintergrund vorwegnehmen** (Fächer des Automaten): letztes Bild halten und erst ein paar Frames nach dem Hintergrundwechsel entfernen.
- **Effekt-Sheets auf leere Zeilen prüfen**: Das „Federn“ der Autos ließ eine Zeile durchsichtig, im Spiel ein waagrechter Strich.

### Tests und CI

- Screenshot-Referenzen weichen zwischen Windows und dem Mesa-Renderer der CI um mehr als 0,5 % ab. **Referenzen nur unter Linux oder aus dem CI-Render aufnehmen.** Der Welt-Einbau pusht nur die Raumgrafik, die Referenzen nimmt ein Thread unter Linux auf.
- Wer Raumgehalt verschiebt (Minka auf den Tresen), muss die Referenz dieses Raums mit erneuern, sonst ist main rot.
- Eine rote CI auf main zuerst auf fremde Änderungen prüfen: Die Taverne-Abweichung in PR #21 kam aus main, nicht aus Welt 2.
- `.import`-Dateien und `game/project.godot` aus Sebastians Arbeitskopie nie mitcommitten.
- **Referenzen im selben Grafik-PR erneuern** (Workflow auf dem PR-Zweig, Übersicht alt/neu ansehen, gewollt geänderte Räume im PR nennen). Ein über einen Tag roter main ist ein Stopp-Signal (Welt 3: 66 Stunden rot, 20.11.).
- **Eine Warnung in `pruefen.py` bricht `alles_pruefen.py` ab.** Neue Prüfungen gelten für alle gebauten Abschnitte (Abschnitt 11). In fremden Abschnitten melden sie zuerst als Hinweis (`H`, mit `--hinweise` ansehen), bis die Funde dort behoben sind; dann werden sie streng. Längen sind seit 03.12. in allen Abschnitten streng; Zeilen ohne natürliche Pause stehen mit Grund in `LAENGE_AUSNAHMEN` (Entscheidung 192: teilen, nie kürzen).
- **Ausnahmelisten in Prüfskripten brauchen einen Grund und einen Test** (Review 21.11., R5-W4-11). Jede Ausnahme bekommt eine Zeile Begründung im Skript und einen Testfall, der zeigt, dass es trotzdem geht (zum Beispiel wie man aus einem Gespräch ohne Abschied herauskommt).
- **Nach `--erzeugen` Godot neu starten**: Ein laufendes Godot liest erzeugte Daten nur beim Start. Neue Effekt-PNGs vorher headless importieren (`--headless --path game --import`), sonst lädt es die alte Fassung.
- **Python `write_text` schreibt unter Windows CRLF**; für erzeugte Dateien `newline="\n"` setzen.
- **Eigene Prüfskripte, die im Wohnzimmer starten:** Die Prolog-Szene bricht beim `welt_beginnen` ab und lässt `Spiel.in_szene` hochgezählt, und Max' Sofa-Pose bleibt hängen (Hauptbild aus). `Spiel.in_szene` auf 0 setzen, Kinder „Pose*“ entfernen, Sprite sichtbar und Alpha 1 (in `raumaufnahme.gd` seit 21.11.).
- **Das Zeigerraster kam in Welt 3 nicht über das Wohnzimmer hinaus.** Ursache: Schnell-Einstellungen (unbegrenzte Bildrate, 1000 Physik-Runden) beim Laden von Welt oder Raum. Sie gelten nur rund um die Messung (siehe „Testen und Durchspielen“). Die Abdeckung aus den Aufnahme-JSONs (`review-belege\2026-11-20\umsetzung\ap04_abdeckung.tsv` in `assets\max\referenzen`) kennt keine Überdeckung durch die Oberfläche und ist kein Ersatz.

### Testen und Durchspielen (Review 21.11., umgesetzt 03.12.)

Alle kritischen Funde der Reviews lagen beim Durchspielen, nicht in der Grafik. Deshalb gilt:

- **Ein Durchspieltest klickt.** „Echter Klickweg“ hat drei Stufen: (1) Regel direkt (`S.regel`), (2) Funktion hinter dem Klick (`on_click()`, Menü-Funktion), (3) Mausereignis an einer Bildstelle ohne Testmodus. Stufe 2 findet falsch verdrahtete Regeln und fehlende Optionen. Überdeckte Klickflächen, Hänger und Ladefehler findet nur Stufe 3.
- **`d.waehlen()` testet kein Gespräch**, weil es die Sichtbarkeit nicht prüft. Gespräche im Test über Start, Menü und sichtbare Optionen führen und über den Abschied verlassen. `pruefen.py` meldet `d.waehlen(` in Durchspieltests als Hinweis.
- **Der Testmodus ist ein anderes Spiel.** Er schaltet Wege, Sprechblasen, Sperren, Überlagerungen, Uhr und Effekte ab (64 Stellen am 21.11.). Jede Aussage „getestet“ nennt, ob mit oder ohne Testmodus.
- **Speichern und Laden gehört in jeden Abschnittstest**, mit einer Aktion zwischen Speichern und Laden (etwas nehmen, lösen, Raum wechseln) und mit Blick in den Raum: genommene Dinge, Figuren, Varianten, Gesprächsoptionen. 43 Rundreisen ohne Aktion dazwischen haben den Ladefehler bei genommenen Gegenständen nicht gesehen. Zwei Proben je Abschnitt: speichern, neu starten, laden; und in laufender Sitzung einen älteren Stand laden.
- **Fester Anfangsstand je Abschnitt, auf dem Klickweg erzeugt**, für Tests, Werkzeuge und Reviews. `welt_beginnen()` allein ist kein Weltanfang, und Gegenstände legt kein Test von Hand ins Inventar.
- **Ein Test auf dem Idealweg beweist nur, dass es einen Weg gibt.** Zu jedem Rätselschritt die naheliegenden anderen Wege mitprüfen (Gegenstand auf Figur, auf Objekt, auf sich selbst) und den Stufe-3-Hinweis wörtlich nachspielen.
- **Vor dem Grafikeinbau einer Welt deckt ihr Anspieltest alle Rätselschritte ab** (Welt 4 hatte 4 von 28). Die Lösungswege eines Klick-Reviews werden als Befehlsdatei abgelegt und als Regressionstest weiterverwendet.
- **Figuren nie mit `position =` setzen**, sondern über `Spiel.hinstellen` oder mit `sync_buffered_position()` danach (siehe Abschnitt 10). `pruefen.py` meldet `position =` an Figuren in Szenen-Skripten als Hinweis.
- **Was man im Raum sieht, hängt an gespeicherten Schaltern**, nie an Merkern der Engine, die das Laden nicht überleben. Zwischen einem gelösten Rätsel und seiner Szene wird nicht automatisch gespeichert; Schluss-Szenen hängen am Zustand und starten nach dem Laden neu.
- **Auswahlmenüs mischen** (die Lösung ist nie „von oben nach unten“), und **jede Enthüllung bekommt einen Schalter**, an dem Optionen, Figurenwechsel und Zurufe hängen.
- **Zeiger:** Godot bindet Zeigerabfragen an den Zeiger des Betriebssystems; `hovered` gilt nur für die Physik-Runde direkt nach dem eigenen Ereignis. Werkzeuge senden in jeder Runde ein Ereignis oder lesen sofort. Nie `warp_mouse` (`pruefen.py` lässt es nur in `controller.gd` für die Gamepad-Steuerung zu). Schnell-Einstellungen (unbegrenzte Bildrate, viele Physik-Runden) nur rund um die Messung, nie beim Laden von Welt oder Raum.
- **Das Spiel stellt sein Fenster beim Start selbst in die Bildschirmmitte**, `--position` reicht nicht. Werkzeuge setzen `CQ_FENSTER=aus`.
- Test-Hilfen dürfen kein unsichtbares Objekt als Treffer liefern. Der Rückfall in `_objekt()` (Welt-3-Test) hat eine falsche Prüfung grün gehalten: Sie erwartete das Sparschwein nach R4, das dort längst ausgeblendet ist (AP-24, WF-05).

### Klick-Durchspieltest (AP-24, 04.12.)

- **Ohne Bildschirm geht es.** `--headless` reicht für Stufe 3 (Mausereignisse über `push_input`); nur Fotos brauchen `xvfb-run` und `--bild`. Bei Tempo 4 dauert der Prolog gut 1 Minute, Welt 1 etwa 7, Welt 2 etwa 9, Welt 3 etwa 5; die ganze Kette mit Ladeproben 44 Minuten (Cloud, 05.12.). Läufer: `tools/klick_durchspiel.py`, Befehlsdateien in `game/tests/klickwege/`.
- **Der Klickweg fand vier Spielfehler, die alle Regeltests übersehen hatten:** (1) Nach einer Stimme aus dem Off trug die Figur deren Platz (Bildmitte) in den nächsten Raum, Opa schwebte auf dem Dachboden an der Wand (`reset_buffered_position()` nach dem Entfernen). (2) Ein Raumwechsel-Speichern mitten in `abgeben()` sicherte den Stand ohne den abgegebenen Gegenstand, aber vor dem Rätsel; nach dem Laden saß Max fest (Abgabe zählt jetzt als Szene). (3) Die Inventarleiste blätterte nie: Sie rechnete den Platz aus ihrer eigenen Breite, die mit dem Inhalt wächst (bis 861 px), und behielt danach ihre Überbreite. Platz kommt jetzt aus der Bildbreite, die Ränder gehen auf die Bildbreite zurück. (4) Ein Hotspot aus dem Layout fehlte in der Szene, weil nach der Layout-Änderung nicht gebaut wurde (`--cq-bauen`).
- **Die Ladeprobe in laufender Sitzung fand zwei Ladefehler, die der frische Prozess nicht zeigt:** Beim Betreten durch Laden stellte `partner_aufstellen(true)` Pixel neben Max' alte Lage statt an seinen gespeicherten Platz, und ein Begleiter, der beim Laden gerade lief, behielt seinen Laufweg und lief im geladenen Raum weiter (`Spielstand.laden` hält jetzt alle laufenden Figuren an). Dazu hielt der Partner während des Ladens nicht an (`Spielstand.laedt` sperrt das Folgen bis zum geladenen Raum), und Hermes stand nach R7 im Stadion, bis Max den Raum verließ, fehlte aber nach dem Laden (er joggt jetzt gleich hinaus). Regel daraus: Was eine Lösung im Raum ändert, muss sofort sichtbar werden, nicht erst beim nächsten Betreten. Im zweiten Durchgang einer Ladeprobe stehen Max und Pixel je nach Folge-Lauf anders; dort vergleicht der Test nur die übrigen Figuren. Kontrollpunkte sichert der Test erst, wenn niemand mehr läuft. Auch Abläufe mit Timern ohne Text (Aussteigen aus der Kapsel) zählen als Szene (`Spiel.in_szene`), sonst lässt das Spiel mittendrin speichern.
- **Nach „Neues Spiel“ kommt die Steuerungshilfe** als Überlagerung; ohne Klick auf „Los geht's“ trifft jeder Klick die Hilfe. Werkzeuge müssen Überlagerungen erkennen, sonst sieht es aus wie ein hängender Zeiger.
- **Ein Kontrollpunkt darf nicht mitten in einer Szene speichern.** `stand sichern` wartet, bis `Spiel.beschaeftigt()` frei ist.
- **Klickwege altern mit dem Spiel.** Nach Layout-, Kamera- oder Gesprächsänderungen bricht der Weg; zuerst klären, ob das Spiel falsch ist (Fund) oder nur der Weg. Die mechanische Nachpflege ging gut mit kleinen Unteragenten (ein Abschnitt je Agent, höchstens 40 Läufe), Planung und Prüfung im Thread.

### Speichern und Laden (AP-15, 03.12.)

- Popochius `ever_collected` wird nicht gespeichert und nie zurückgesetzt. Alles, was nach dem Laden stimmen muss, gehört in den eigenen `Zustand` (dort jetzt `genommen`).
- Popochiu speichert `_has_done_init` der Gespräche mit. Im frischen Prozess baut `build_options()` dann nichts auf, das Gespräch hängt. Gespräche deshalb selbst laden (`CQSaveLoad._gespraeche_laden`) und vorher alle auf Anfang setzen, sonst bleiben Optionen aus der laufenden Sitzung gewählt.
- JSON liefert Zahlen als float, auch in Listen: `5 in [5.0]` ist in GDScript falsch. Beim Laden rekursiv umwandeln.
- Szenen, die über mehrere Räume laufen, brauchen einen Wiedereinstieg über `nach_laden_<raum>`, weil beim Raumwechsel automatisch gespeichert wird.
- `alles_pruefen.py` lädt die GDScript-Dateien nicht: Ein Parse-Fehler (z. B. `const X := PackedVector2Array([...])`, kein konstanter Ausdruck) fällt erst im Godot-Test auf. Nach Änderungen an `skripte/welt_*.gd` den Anspiel-Test der Welt laufen lassen.

### Sebastians lokaler Ordner

Nach jedem Merge den lokalen Ordner (`E:\Claude\Spiele-Basis\projekte\max-against-the-world`) per `git pull --ff-only` nachziehen. Nie resetten oder stashen-und-verwerfen, ohne `git status` anzusehen. Blockiert eine lokale Änderung den Pull, melden und stoppen. Am 4.12. war der Ordner sauber; alte Editor-Stashes und gemergte Zweige wurden mit Freigabe gelöscht.

---

## 5. Zusammenspiel Gemini, Meshy, Aseprite, Blender und Claude

| Werkzeug | Aufgabe | Wer bedient |
| --- | --- | --- |
| **Gemini-Chat** | Hintergründe, Konzeptblätter, Panoramen, Varianten. Viele Runden und Korrekturen im selben Chat | Sebastian, Prompts von Claude |
| **Gemini-API** (`gemini-bild`-MCP auf dem PC) | Stapel ohne Tageslimit, Nano Banana 2.1, etwa 0,05 $ je Bild in 2K, real eher 0,07 $ mit Vorlagen und Wiederholungen | Claude, nur mit Budget |
| **Meshy** (MCP) | 3D-Modell und Rig für Menschen (etwa 20 Credits), Bibliotheks-Clips (3 Credits), Bewegung nach Text (13 Credits), **Bilder mit Nano Banana 2.1 für 4 Credits** | Claude, Freigabe per Text |
| **Blender** (MCP) | Clips abspielen, Knochenwinkel auslesen, Seitenansicht rendern. Auf dem PC über MCP, für Rohbau und Winkel auch in der Cloud (`pip install bpy`, Abschnitt 14) | Claude |
| **Aseprite** (MCP, Lua im Batch) | Ausschneiden, Übermalen, Nachfärben, Paletten, Nachpixeln einzelner Bilder | Claude, Sebastian bei Bedarf |
| **Python-Werkzeuge** (`tools/figur.py`, `pixelieren.py`, `prompts_zusammensetzen.py`) | Freistellen, Umrechnen, Teile-Rig, Prompt-Dateien erzeugen | Claude |
| **Godot** | Einbau, Ambiente-Ebene, Tests, Bildschirmfotos | Claude, Feinjustage (z. B. Kleiderbügel) auch Sebastian |
| **Claude** | Prompts, Prüfung gegen Skizze und Rätsel, Umrechnen, Einbau, Animation, Tests, PRs | – |

### Was wir gelernt haben

- **Seit 15. November laufen Posenbögen und Bilder über Meshy statt über das Gemini-Konto.** Gleiches Modell, 4 Credits je Bild, Credits waren reichlich da (Stand am 15.11.: etwa 1.700 nach allen Läufen und Gesten).
- **Hintergründe malt Sebastian im Gemini-Chat besser selbst.** Bei der Trollbrücke war seine Fassung nach 4 Runden besser als Claudes nach 6. Der Chat ist flexibler und ohne Kosten pro Bild, hat aber ein Tageskontingent. Das Kontingent ist der Engpass des Projekts, nicht der Einbau.
- **Nahansichten malt Sebastian im Chat, Claude setzt nur die Schrift** (Welt 3, 20.11.).
- **Meshy ersetzt kein Malen.** Es liefert Bewegung, Timing und Beinwinkel. Aussehen und Gesicht kommen immer aus dem gemalten Sprite.
- **Rigs wiederverwenden.** Alle Meshy-Rigs haben dasselbe Skelett. Ein Clip lässt sich auf jedes Rig legen, das spart neue Figuren-Rigs (Läufe aller Welt-1-Leute für 15 statt etwa 350 Credits).
- **Für Figuren, die nur sitzen oder in etwas stecken** (Beamter 1 auf dem Hocker, Philosoph in der Tonne), braucht Meshy eine stehende Vorlage in T-Pose auf Weiß (Baustein 3D-VORLAGE).
- **Higgsfield** lohnt sich erst für Intro, Outro oder Trailer (Video). Für Sprites bringt es nichts gegenüber Meshy. PixelLab wäre für direkte Sprites einen Test wert (nicht geprüft).
- **Neue MCP-Server** lädt Claude Code erst nach einem Neustart.

### Freigaben

- **Die Sitzung auf dem PC akzeptiert keine Auswahl auf einer Entscheidungskarte.** Sie braucht Sebastians Freigabe als eigenen, wörtlichen Text im Thread, zum Beispiel „ja, alle 27 bis 480 Credits“. Deshalb Kosten-Freigaben gleich als Satz zum Abtippen anbieten statt als Karte, sonst gibt es eine Runde mehr.
- Direkte Pushes nach main blockt die Rechte-Prüfung. Der Weg ist ein PR von dem Thread, der `gh` hat.
- Ohne GitHub-Anmeldung im Browser kann die PC-Sitzung keine CI-Artefakte laden.

---

## 6. Wo es mehrere Runden gebraucht hat und wie wir sie künftig sparen

| Thema | Was passiert ist | Runden | Künftig |
| --- | --- | --- | --- |
| Läufe aus Gemini | Gleiches Bein vorn, Kopie der oberen Reihe, kein Durchschwung | 6 bis 8 Fassungen je Lauf (Minka a bis g, Toadi a bis b6), etwa 20 € | Läufe gleich über Meshy-Clip und Teile-Rig. Gemini nur für Tiere, und dort Bild für Bild |
| Toadi-Lauf | a, b, c verglichen, b poliert, dann doch a „richtig“ (a3 bis a5) | etwa 8 | Teile-Rig ist der Standard, nicht erneut vergleichen. Bei kleinen Figuren (Beine unter 15 px) Beine im Teile-Rig verlängern |
| Teile-Rig aufräumen | Vier Beine, Löcher, fehlender Po, gefüllte Lücken | 3 | Prüfskript (zwei Beine, keine Löcher, Silhouette gegen Stand) läuft vor dem ersten Zeigen, Kontaktbogen statt nur GIF |
| Posenbögen | Posen ineinander, Kelle im Nachbarbild, Kessel fehlte, Sprite statt Konzeptblatt als Vorlage | 3 | Spaltenregel, Konzeptblatt, Gegenstände mitzeichnen von Anfang an (steht jetzt in den Bausteinen) |
| Alwin und Schmied | Erst Arm gedreht, dann Posen, dann mehr Bilder, dann mit Kessel und Amboss | 5 | Gesten mit Gegenstand nie per Teile-Drehung. Sofort Posenbogen mit Gegenstand, 8 Bilder |
| Vollständigkeit | „Sind das wirklich alle?“, dann 22, dann 27, dann 69 fehlende | 4 Nachfragen | Statusliste aller IDs zuerst, Lücken selbst melden, bevor Sebastian fragt |
| Breite Räume | Zwei Hälften mit anderer Perspektive und Maßstab, Naht durch eine Fries-Figur | 2 bis 3 je Raum | Ein Bild erzeugen, dann im selben Chat auf 32:9 verbreitern. Nähte und Fries prüfen |
| Varianten | Gemini verschiebt das Bild leicht | 1 Nacharbeit je Raum | Nur geänderte Stelle nach Umriss einsetzen |
| Figurenpositionen | Cicero vor dem Pult, Beamte vor dem Schalter, Nebet verdeckt Brot, Hermes im Schilf | 2 Runden durch Sebastian | Vor Abgabe jeden Raum mit allen Figuren aufnehmen und auf Pult, Weg, Verdeckung, Blickrichtung prüfen |
| Grammophon | Neu gezeichnet, Sebastian wollte das Original | 2 | Gelungenes Gemini-Original nicht „verbessern“ ohne Rückfrage. Vorher-nachher zeigen, bevor es ersetzt wird |
| Kleiderbügel, Zapp-O-Mat, Kabel | Größe, Farbe, Perspektive, Rollen im Boden, Kabel doppelt | 4 bis 5 | Props an der Perspektive des Möbels messen (Winkel der Schranktür, Dielen), Kontaktpunkte am Boden prüfen. Sebastian kann im Editor selbst justieren |
| Max' Gang | Schnell und rutschend, dann stapfend, dann C mit 150 px/s | 3 | Tempo immer aus Schrittlänge und Bildrate rechnen und mit Dielen-GIF zeigen, mehrere Fassungen auf einmal anbieten |
| Gemini-Eigenheiten | „Pixel“ blockiert, Korrekturen ignoriert (Flaschen), Regal verdoppelt statt verschoben | 2 bis 4 | „the tomcat“, Gleiches (Flaschen) selbst als exakte Kopien einsetzen, Leerräumen statt Verschieben verlangen |
| Bildübergabe | Screenshots (1024 px), JPEG, leere ZIP | 1 Runde je Fall | Immer Original als PNG in den Grafikordner, Claude prüft Größe vor dem Einbau |
| Budget | Eigene Zählung zu niedrig (20 von 31 € statt erwartet weniger) | – | Realen Stückpreis mit Vorlagen und Wiederholungen ansetzen, Kontostand regelmäßig abfragen, bei 70 % melden |
| Freigaben | Karte gewählt, PC-Sitzung erkennt sie nicht | 1 je Freigabe | Satz zum Abtippen anbieten |
| Screenshot-CI | Windows-Referenzen fallen auf Linux durch | mehrere Pushes | Nur Linux-Referenzen, ein zuständiger Thread |
| Doppelte Arbeit | Zwei Threads führten Welt-2-Posen und Offen-Listen | – | Zuständigkeit beim Start festlegen |
| Kapsel-Deckel (Welt 3, 21.11.) | Gemini malte den Kasten gerade von vorn, der Hintergrund zeigt ihn schräg von oben; Deckel 35 px daneben | 2 | Feste Regel aus Abschnitt 4: Zustand und Perspektive vor dem Einbau prüfen |
| Hausmeister rollt (Welt 3, 21.11.) | Streifen aus dem alten Stand: Mopp oben, falsche Größe | 2 | Effekte mit Figur aus Bild 0 des aktuellen Spiel-Blatts |
| Code-Sicht (Welt 3, 20./21.11.) | Liste fertiger Tauschsätze verriet die Lösung, Tutorial und Hinweise sagten „anklicken“ | Review plus Umbau | Bedienung und Texte zusammen entwerfen; Lösungen nie als Auswahl anbieten, freie Versuche kosten etwas |
| Pixels Trab (alle Welten, 21.11.) | Pfoten wanderten 11 px je Zyklus bei 160 px/s, 86 % Rutschen, seit Welt 1 unbemerkt | 1 | Schrittweite und Tempo zusammen rechnen; jede neue Gangart bekommt ihr eigenes Tempo (Hinken 85 ms, 90 px/s) |

---

## 7. Nachbesserungen: wo Sebastian mehrmals nachhaken musste

Viele Ergebnisse waren beim ersten Zeigen nicht fertig. Die folgenden Stellen hat Sebastian beim Ansehen gefunden, oft mehrmals hintereinander. Jede Runde kostet ihn eine Prüfung und uns einen Durchlauf.

| Stelle | Runden | Was jedes Mal noch nicht stimmte | Was vorher hätte geprüft werden müssen |
| --- | --- | --- | --- |
| Kleiderbügel (Prolog) | 5 | zu klein, zu hell, falsche Lage, keine Perspektive zur schrägen Schranktür; einmal sollte Sebastian ihn selbst stellen, dann doch wieder Claude | Größe an Möbeln messen, Winkel der Fläche übernehmen, auf der der Gegenstand hängt, Ausschnitt vergrößert zeigen |
| Zapp-O-Mat und Kabel | 4 | schwebt an der Wand, Rolle im Boden, nur eine Rolle sichtbar, Kabel doppelt | Kontaktpunkte am Boden und Übergänge zwischen Sprite und Hintergrund vergrößert prüfen |
| Max auf dem Sofa | 3 | Liegen aus gedrehtem Steh-Sprite „amateurhaft“, dann in der Armlehne, dann richtig | Keine Pose aus einem gedrehten Sprite bauen, gleich eine gemalte Pose bestellen |
| Max auf der Treppe | 3 | sinkt ein, kein echtes Steigen, erste Stufen übersprungen | Trittflächen pixelgenau messen, Laufband ab der ersten Stufe, von beiden Seiten testen |
| Max' Gang und Tempo | 3 | rutscht, dann stapft, dann zu langsam auf dem Dachboden | Tempo aus Schrittlänge rechnen und in allen Räumen mit Tiefenskalierung ansehen |
| Grammophon | 2 | „verbessert“, Sebastian wollte das Original | Gelungenes nicht ungefragt ersetzen |
| Opa | 3 | wechselt beim Reden den Körper, Posen in anderer Jacke, 3D-Körper zu gerade | Eine Quelle für das Aussehen (Figurenbogen), jede neue Fassung neben das Stand-Sprite legen |
| Pixel | 4 | landet sitzend, erscheint plötzlich auf Werkbank und Balken, Trab mit zu dünnen Beinen, wirkt hell und fremd | Übergänge statt Erscheinen, neue Bilder immer neben den Stand und neben Max legen |
| Minka (Platz in der Taverne) | 3 | auf dem Tresen, dann am Bildrand im Tresen, dann vor dem Tresen | Platz mit allen Figuren und Requisiten im Raum prüfen, nicht nur die Figur |
| Minka (Lauf) | 7 | Fassungen a bis g | siehe Abschnitt 6: Lauf-Weg festlegen statt Fassungen zu sammeln |
| Toadi (Lauf und Aussehen) | 8 | a, b, b2, b5, b6, a3, a4, a5: Gesicht, Farbe, Hände, Beinposition, Unterschenkel, Hutstreifen | Vor dem Zeigen gegen das Stand-Sprite prüfen: Hände da, Farben gleich, Beine unter der Kleidung |
| Alwin und Schmied | 5 | Arm gedreht, Hand nicht an der Zange, Hufeisen liegt herum, Kessel fehlt, zu wenig Platz zwischen Posen | Gesten mit Gegenstand immer als Posenbogen mit Gegenstand |
| Teile-Rig aller Menschen | 3 | vier Beine, fehlende Teile, Po fehlt, Waldemars hinteres Bein schwingt nicht | Automatische Prüfung vor dem ersten Zeigen, Kontaktbogen aller Einzelbilder |
| Sobek und Papyrus | 2 | Sobek schlechter als vorher, gezeichnete Linie statt echter Halme | Mit Material aus dem Bild selbst arbeiten, nicht übermalen |
| Thronsaal, Agora, Startbüro, Küche | 2 | Figuren vor Pult und Schalter, falsche Blickrichtung, halbierte Fries-Figur, Kante neben der Statue | Jeden Raum mit allen Figuren aus dem Spiel aufnehmen und Punkt für Punkt prüfen |
| Taverne | 2 | Max versinkt hinter dem Fell, Boden darunter falsch | Flache Objekte als flach markieren, übermalte Stellen an die Umgebung angleichen |

**Was daraus folgt**

- **Vor jedem Zeigen eine feste Prüfliste abarbeiten:** gegen Stand-Sprite (Größe, Farben, Hände, Füße), im Raum mit allen Figuren (Verdeckung, Pult, Weg, Blickrichtung), Kontaktpunkte am Boden, Perspektive, Einzelbilder vergrößert, GIF in Spieltempo.
- **Lieber zwei bis vier Fassungen auf einmal zeigen** (wie beim Gang A bis D) als eine nach der anderen. Sebastian wählt dann einmal.
- **Wenn ein Weg zweimal scheitert, den Weg wechseln** statt eine dritte Fassung zu bauen (Liegen aus gedrehtem Sprite, Läufe aus Gemini, Arm-Drehung für Gesten).
- **Was Sebastian selbst schnell im Editor stellen kann** (Position, Skalierung eines Props), ihm mit Szene und Knoten nennen, statt mehrere Runden zu raten. Danach aber die Zuständigkeit klar halten.

---

## 8. Kostenschätzungen: wo wir danebenlagen

Mehrere Schätzungen waren zu niedrig oder zu hoch. Beides schadet: Zu niedrig verbraucht unbemerkt das Budget, zu hoch führt zu unnötigen Freigaben und Rückfragen.

| Schätzung | Gesagt | Tatsächlich | Ursache |
| --- | --- | --- | --- |
| Nachtlauf Gemini-API (112 Bilder ohne Hintergründe) | 5 bis 10 $, Grenze 25 $ | danach „6 bis 8 $“ gemeldet, am Morgen waren laut Sebastian 20 von 31 € weg | Eigene Zählung ohne Wiederholungen, verworfene Fassungen, Einzelbild-Aufrufe und Vorlagen |
| Preis je Gemini-Bild (Nano Banana 2.1, 2K) | 0,05 $ | real etwa 0,07 $ | Angehängte Vorlagen und Masken-Runden nicht eingerechnet |
| Erste Schätzung für die ganze Liste | 23 bis 31 $ mit Nano Banana Pro | Modell war falsch angenommen, mit 2.1 rund 9 bis 13 $ | Werkzeug-Einstellung statt Sebastians tatsächliches Modell, Googles Preisseite veraltet |
| Läufe aus Gemini Bild für Bild | „etwa 0,40 $“ bzw. 0,55 € je Lauf | Minka allein 0,60 €, ein voller Lauf etwa 1,10 € | Zwischenbilder und Nachbesserungen nicht mitgerechnet |
| Toadi-Test über Meshy | 25 bis 30 Credits | 20 Credits plus 0,85 € bei Gemini | Gemini-Anteil vorher nicht genannt |
| Meshy für alle Menschen-Animationen | etwa 550 Credits (240 für Rigs, 300 für Bewegungen) | Läufe aller Welt-1-Menschen 15 Credits, weil Clips auf vorhandene Rigs passen | Wiederverwendung der Rigs erst später erkannt |
| Welt-1-Menschen | erst 135, dann 350 Credits | 15 Credits | wie oben |
| Welt-2-Menschen in 3D | etwa 450 Credits | 357 Credits | Bibliotheks-Clips statt Text-Bewegungen |
| Meshy-Bild | „3 bis 9“ bzw. „6 Credits pro Bild“ | 4 Credits | Preis nicht nachgeschaut |
| Gesten-Runde | Grenze 120, dann 250, 350, 480 Credits | 139 bei 114 Bewegungen, 243 nach Nachhol-Runde | Umfang war unbekannt, weil die vollständige Liste fehlte |
| Gemini-Bilder bis Spielende | etwa 290 Bilder | noch offen | Schätzung ohne ID-Liste je Welt |
| Welt 3 Meshy (Stand 20.11.) | 150 bis 200 Credits | 54 Credits | Gänge aus Bibliotheks-Clips, Swift-Clips (3 Credits) als Haltungsvorlage, Max' Winkel wiederverwendet |
| Welt 3 Gemini (Stand 20.11.) | 15 bis 20 € | nach KI-Protokoll etwa 8 bis 9 $, Kontostand nicht abgefragt | geschätzt aus dem Protokoll; Chat-Bilder fehlen darin |
| Nacharbeit AP-06 (21.11.) | grob unter 1 $ | 3 Bilder, etwa 0,21 $ | gezielte Varianten aus dem Grundbild statt neuer Bögen |
| Kapsel zweite Fassung (21.11.) | – | 1 Bild, 0,07 $ | nur die geänderten Teile aus Gemini |

Dauer: Der Einbau der 24 neuen Welt-3-Hintergründe (AP-09) brauchte rund 2,6 Stunden, davon viel Prüfen und das hängende Zeigerraster.

**Regeln für künftige Schätzungen**

1. **Erst die vollständige Liste, dann die Zahl.** Ohne ID-Liste wird jede Schätzung mehrfach nach oben korrigiert.
2. **Realen Stückpreis ansetzen:** Bildpreis plus Vorlagen plus durchschnittlich 1,5 Wiederholungen. Für Läufe und Gesten eher Faktor 2.
3. **Preise vor der Schätzung nachsehen** (Meshy-Preisliste, AI Studio) und das Modell prüfen, das wirklich läuft.
4. **Kontostand vorher und nachher abfragen** und die echte Differenz melden, nicht die eigene Zählung; die Ist-Kosten je Welt unter der Schätzung festhalten. Bei Gemini zeigt nur AI Studio den echten Betrag, deshalb Sebastian früh um einen Blick bitten.
5. **Bei 70 % der Grenze anhalten und melden**, nicht erst am Ende.
6. **Wiederverwendung zuerst prüfen** (vorhandene Rigs, Clips, Modelle). Das hat bei Meshy mehrere hundert Credits gespart und hätte die hohen Schätzungen erspart.
7. **Jede Schätzung mit Bandbreite und Annahmen nennen** („bei zwei Versuchen je Bild“), damit Sebastian sieht, woran sie hängt.
8. **Das KI-Protokoll erfasst jede Erzeugung** (Chat, API, Meshy, leere Antworten) mit Status und Kosten (20.11.). Seit 03.12. als Werkzeug gebaut: `tools/ki_protokoll.py eintragen` für Chat und Meshy, `summe` für den Stand je Freigabe; jede neue Freigabe kommt mit Wortlaut in `docs/ki-freigaben.csv`.
9. **Werkzeuge, die Geld kosten, nehmen ohne Angabe das günstige Modell** (Gemini-MCP seit 20.11. `gemini-nano-banana-2.1`).

---

## 9. Ablauf mit Prüftoren

Angelehnt an die Arbeitsstruktur aus der Agenten-Sammlung agency-agents (NEXUS, siehe `docs/quellen.md`), auf unser Projekt heruntergebrochen. Drei Ideen daraus passen genau zu unseren Problemen: feste Phasen mit einem Prüftor dazwischen, eine Bauen-Prüfen-Schleife mit Obergrenze und eine feste Übergabe-Vorlage zwischen Threads.

### Phasen je Welt, mit Prüftor

| Phase | Was passiert | Prüftor: erst weiter, wenn … |
| --- | --- | --- |
| 0. Bestand | Statusliste aller IDs, Skizzen, Motive mit Spiel abgeglichen, Zuständigkeit je Zeile | jede ID hat eine Zeile, Breitbild-Räume sind entschieden, Kosten sind geschätzt und freigegeben |
| 1. Vorlagen | Konzeptblätter aller Figuren, 3D-Vorlagen, Meshy-Rigs | jede Figur hat ein freigegebenes Konzeptblatt und, wenn Mensch, ein Rig |
| 2. Bilder | Hintergründe (Sebastian), Gegenstände, Posenbögen | Bilder als PNG in voller Größe abgelegt, gegen Skizze und Rätsel geprüft |
| 3. Bauen | Einbau, Läufe, Gesten, Ambiente | jede Lieferung hat die Bauen-Prüfen-Schleife bestanden |
| 4. Härten | Detailprüfung aller Einzelbilder, Review mit frischem Blick, Fix-Runde | Review-Funde der Stufe A erledigt, CI grün, Statusliste ohne offene Zeilen |
| 5. Abnahme | Sebastian spielt, Playtest | Sebastian gibt frei |

Das Prüftor 0 (Handskizze) gilt auch unter Zeitdruck: Welt 3 entstand ohne Skizze, und vier Räume passten nicht zu ihrem Rätsel (Laser, Spalt, Farbcode, Straße); die zweite Fassung entstand mit Blender-Rohbau als Vorlage und brauchte nur noch kleine Nacharbeit (20./21.11.). Die Häkchenliste steht in `.github/pull_request_template.md`.

### Bauen-Prüfen-Schleife

1. Bauen.
2. Selbst prüfen mit der Prüfliste aus Abschnitt 7, mit **Nachweis** (Kontaktbogen, Raumaufnahme mit allen Figuren, GIF, Testergebnis). Ohne Nachweis gilt etwas nicht als fertig.
3. Bestanden: Sebastian zeigen. Nicht bestanden: nachbessern.
4. **Höchstens drei Versuche auf demselben Weg.** Danach nicht weiterprobieren, sondern den Weg wechseln oder Sebastian mit zwei bis drei Optionen fragen. Das hätte bei Minkas Lauf (7 Fassungen) und Toadi (8) mehrere Runden gespart.

### Übergabe zwischen Threads

Wenn ein Thread Arbeit an einen anderen gibt (zum Beispiel Posenbögen an den Animations-Thread oder einen Branch zum Mergen), immer mit diesen Angaben:

- **Stand:** was fertig ist, Branch und Commit, main eingemischt ja/nein, Testergebnis
- **Dateien:** welche Dateien betroffen sind und welche gemeinsam genutzt werden
- **Auftrag:** was der andere tun soll, mit IDs
- **Abnahme:** woran man erkennt, dass es fertig ist
- **Achtung:** Besonderheiten (Screenshot-Referenzen neu nötig, gemeinsamer Code geändert, Dateien nicht anfassen)

So mussten Übergaben bisher oft nachgefragt oder korrigiert werden (Posen-Zuständigkeit Welt 2, Taverne-Referenz, „keep main's versions“).

---

## 10. Weitere Punkte

### Godot-Fallen, die schon einmal Zeit gekostet haben

- Breitere Sprite-Blätter brauchen einen neuen Import, sonst sind Figuren „halb“.
- Flache Objekte am Boden (Ziegenfell) als flach markieren, sonst behandelt Godot sie wie aufrechte Objekte und Max versinkt dahinter.
- Doppelklick auf einen Ausgang wechselt sofort den Raum; das alte Laufziel muss beim Raumwechsel verworfen werden.
- Treppen: Laufband muss an der ersten Stufe beginnen, Trittflächen pixelgenau messen.
- Figuren hinter Fenstern brauchen Rahmen und Sprossen als Ebene davor.
- Pixel folgt Max ab Welt 1 (ab 110 px Abstand), sitzt erst nach etwa 12 Sekunden Leerlauf, und auf erhöhten Plätzen bleibt er oben. Neue Räume mit erhöhten Plätzen dort eintragen.
- Gegenstände nie einfach erscheinen lassen: Pixel springt sichtbar auf Werkbank und Dachbalken. Die Sprungfunktion wiederverwenden.
- Überlagerungen am Sprite des Hintergrunds ausrichten, nicht am Prop-Knoten: Popochiu setzt den Knoten auf y 0 und das Sprite auf y 180 (Code-Sicht lag 180 px zu hoch, 20.11.).
- Nach dem Versetzen einer Figur `sync_buffered_position()` aufrufen oder gleich `Spiel.hinstellen`, sonst springt sie ans Ende des vorigen Laufs zurück (Lauftests, Kapsel). Popochiu merkt sich die Position in `_buffered_position` und setzt sie beim nächsten Bildwechsel zurück; nach einem Tween (Pixel schwebt auf dem Kissen) springt die Figur Sekunden später an den alten Platz (AP-11, 03.12.).
- Die Kamera folgt derselben gepufferten Position (`get_buffered_position()`), nicht `position`. Wer für eine Aufnahme den Ausschnitt verschieben will, setzt `C.camera_owner = null` und dann `E.camera.position` direkt; eine versetzte Figur zieht die Kamera nicht mit (Panorama der Raumaufnahme, 5.12.).
- Neue PNGs unter `game/grafik/` brauchen vor der Probe `godot --headless --import`, sonst meldet `ResourceLoader.exists` sie als fehlend und Vordergrund-Teile fehlen still (AP-11).
- Figur in ein Überlagerungsbild übernehmen (Pixel im Traumbild der blauen Pastille): `scaling_region` leeren, `default_scale` setzen, nach jeder Position `sync_buffered_position()`, danach alles zurücksetzen (21.11.).
- Figuren, die in mehreren Welten vorkommen (Opa als Hologramm): Varianten und Endlos-Tweens selbst beenden (21.11.).
- `HBoxContainer` ordnet Knöpfe erst ein Bild später; Lage danach lesen. Etiketten, die kurz verschwinden sollen (Pfeile der Code-Sicht), per Alpha ausblenden statt `visible`, sonst springt die Anordnung.
- Gesten, die einen Zustand ändern (Brille ab, Herunterfahren), laden danach eine Folgevariante (`schmidt_ohne_brille`, `mutti_aus`), sonst springt die Figur zurück.
- `tools/alles_pruefen.py` findet keine GDScript-Fehler in `game/skripte/welt_*.gd`. Nach Änderungen dort mindestens `tests/regeln_laden.gd` laufen lassen (wenige Sekunden). Typische Falle: `var x := liste.all(...)` hat keinen festen Typ, also `var x: bool =` schreiben (03.12.).
- Skripttabelle: Ein Auslöser ohne Doppelpunkt in einem „Ansehen“-Abschnitt wird zum Hotspot-Namen (aus „Max sieht eine der sechs Flaschen an“ wurde ein neuer Hotspot). Für Zeilen, die nur der Code spricht, einen Doppelpunkt setzen („Flaschen 1 bis 6: …“) und keine Klammern verwenden (03.12.).

**Oberfläche und Zurufe (Nacht 03.12.)**

- **Popochius fest englische Sätze abfangen, nicht im Addon ändern:** „Use A with B“ entsteht in `simple_click_gui.gd`. Die eigene Zeigertext-Komponente (`hover_text_custom.gd`) zerlegt den Satz und übersetzt beide Namen einzeln.
- **Ein Zuruf darf keinen Klick schlucken.** Popochius Sprechblase nimmt jeden Klick (`accept_event`). Für Zurufe lässt `dialog_overhead_custom.gd` den Klick durch und beendet den Zuruf; die zweite Hälfte entfällt. Solange ein Zuruf läuft, zählt die Ruhe nicht weiter, sonst stapeln sie sich.
- **Klassen, die Testskripte laden, nicht über Autoload-Namen gehen lassen.** `CQSaveLoad` mit `Spiel.…` brach in `-s`-Skripten mit „Identifier not found: Spiel“; über `root.get_node_or_null("Spiel")` geht es.
- **Auswahllisten mit Lösung:** `Spiel.auswahl_gemischt()` mischt je Sitzung fest (nie in Ausgangsreihenfolge) und gibt den Index der Ausgangsliste zurück; Tests mit `vorgabe_auswahl` bleiben gültig.
- **Godot läuft auch in der Cloud:** Godot 4.7.2 von GitHub laden, `--import`, dann Tests headless und Bildschirmfotos mit `xvfb-run … --rendering-driver opengl3`. `CQ_FENSTER=aus` hält Werkzeug-Fenster vom Bildschirm fern.

### Was Sebastian sich wünscht (wiederkehrend)

- Vorher-nachher-Bilder und GIFs in Spieltempo, bevor etwas eingebaut wird.
- Lieber mehr Animationen als zu wenig: jede Figur mindestens Reden mit Gesten und eine Eigenheit im Stand, Tiere eigene Bewegungen, Hintergründe lebendig (Wasser, Wind, Segel, Rauch).
- Alles auf main und lokal verfügbar, damit er selbst testen kann.
- Klare Aussage, was noch offen ist, ohne Nachfragen.
- Kurze Antworten mit dem Ergebnis zuerst.

### Checkliste für das Finale und neue Abschnitte

1. Handskizze oder Blender-Rohbau je Raum (Welt 3 und 4 haben Rohbauten, siehe Abschnitt 14), Motive mit dem Spiel abgleichen, Räume mit vielen Figuren gleich als Breitbild planen.
2. Statusliste aller IDs der Welt anlegen, mit Zuständigkeit je Zeile.
3. Konzeptblätter aller Figuren (Gemini), für sitzende Figuren zusätzlich eine 3D-Vorlage.
4. Meshy-Rigs für alle Menschen in einem Stapel, Läufe sofort per Teile-Rig.
5. Posenbögen für Gesten mit Gegenstand und alle Tiere, über Meshy, mit Budgetgrenze.
6. Hintergründe malt Sebastian im Chat, Varianten im selben Chat, breite Räume als Panorama.
7. Einbau mit Figuren-Prüfung je Raum, Ambiente-Ebene gleich mitplanen.
8. Anspieltest, der alle Rätselschritte abdeckt, schon vor dem Grafikeinbau; danach Klick-Durchlauf (Stufe 3) mit Speichern und Laden.
9. Detailprüfung aller Einzelbilder, dann ein Review mit frischem Blick (wie das Fable-Review für Prolog und Welt 1 mit 36 Funden), dann Fix-Runde.

**Entwicklerwerkzeuge (4. Dezember 2026)**, Einrichtung in `entwicklerwerkzeuge.md`:

- **Fremde GitHub-Repos in der Cloud**: Direkte Downloads von github.com werden je Repo gesperrt. `git clone --depth 1 --branch <tag>` geht für öffentliche Repos trotzdem, Godot-Releases von `godotengine/godot` laden ebenfalls.
- **gdtoolkit auf altem Code nur mit Grundlinie**: Ohne Grundlinie meldete gdlint 2550 Funde, die meisten durch Popochiu-Namen. Mit angepasster `gdlintrc` waren es 386; die stehen in `tools/gd_pruefen_basis.json`, gemeldet wird nur Neues. `gdformat` hätte 733 Dateien geändert und alle offenen Zweige in Konflikte geschickt, deshalb nur `--check`.
- **GdUnit4 kopflos** bricht ohne `--ignoreHeadlessMode` mit Code 103 ab. `tools/einheitstests.py` setzt das und `--remote-debug` wie `runtest.sh`, damit Godot bei Skriptfehlern nicht im Debugger hängt.
- **Popochiu hat schon einen Aseprite-Import** für Figuren. Aseprite Wizard nur für Effekte, Objekte und UI nehmen, sonst gibt es zwei Wege für dieselbe Figur.

## 11. Aus dem Review vom 17. November 2026

Komplett-Review von Prolog, Welt 1 und Welt 2 mit sieben Prüfrollen (Bericht und Arbeitspakete unter `review/2026-11-17/`, seit 4.12. im Archiv `E:\Claude\Spiele-Basis\archiv\max\docs-alt\review`). Welt 2 war grafisch fertig gemeldet und wurde dabei zum ersten Mal im Spiel durchgeklickt; dort lagen die meisten Funde.

**Prüfen, bevor eine Welt als fertig gilt**

- Jede Welt bekommt einen Klick-Durchlauf im echten Spiel: jedes Gespräch bis zum Ende, jeden Hotspot links und rechts, jede Ankunftsstelle ansehen. Der Regeltest (`welt_2_anspiel`) umgeht Räume und Klickflächen; der einzige Hänger des Spiels (Hermes-Gespräch ohne Abschied) fiel nur beim Klicken auf. **Nachtrag 20.11., korrigiert 03.12.:** Auch der automatische Anspieltest löst die Schritte über den Klickweg aus, nicht über `S.regel(...)`; beide Sackgassen von Welt 3 waren im grünen Regeltest unsichtbar. `on_click()` ist dabei nur Stufe 2, und Gespräche laufen über Menü und sichtbare Optionen, nicht über `d.waehlen()` (siehe Abschnitt 4, „Testen und Durchspielen“). Jeden Stufe-3-Hinweis wörtlich als Schritt nachspielen. `welt_3_anspiel` ist umgestellt, Welt 1 und 2 stehen in `offene-punkte.md`.
- Jedes Gespräch braucht eine Option, die es beendet. `pruefen.py` prüft das jetzt; `CQDialog` beendet ein Gespräch zusätzlich selbst, wenn keine Option mehr sichtbar ist.
- Optionen, die ein Rätsel starten, das man nicht beim ersten Mal lösen muss, brauchen „(bleibt)“; eine Sichtbarkeitsregel reicht nicht, weil `option_sichtbar()` zuerst `used` prüft (Mensch-Test, 20.11.).
- Pflichträtsel gegen allgemeine Rückwege prüfen: Ein Rückweg wie „Kapsel schütteln“ machte Rätsel 7 und 13 still freiwillig (20.11., jetzt gesperrt).
- Nach dem Grafikeinbau jede Ansehen-Zeile gegen das fertige Bild lesen (Anzahl, Material, wer hält was). Die Texte entstehen vor den Bildern; in Welt 2 passten Säulen, Thron, Wedler, Pult, Bart, Bauplan und Wurfhebel nicht. Tutorial- und Hinweistexte zusätzlich gegen die gebaute Bedienung lesen (Code-Sicht, 20.11.).
- Figuren im Raum vergrößert ansehen, nicht nur im Sheet: Fußlinie gegen die gemalte Kante (Waldemar stand auf der Brüstung), Mund beim Reden auch in Posen, jede Figur redend und stehend.
- Startstellen und Figurenplätze prüfen: kein Ankunftsmarker näher als eine Figurbreite an einer Figur, keine zwei Figuren am selben Platz, keine Figur außerhalb des Bildes. Achtung: Das Aufnahmeskript betritt Räume über `start`, das Spiel über `von_<raum>`; beide Marker setzen.
- Überdeckung von Klickflächen messen statt schätzen (Zeigerraster aus beiden Mausrichtungen). Seit dem Review entscheidet `Spiel.zeiger_betritt` nach Fläche und Rang; Figuren unter 70 % ihrer Fläche gelten trotzdem als Fehler.
- Prüfregeln gelten für alle Abschnitte, die schon gebaut sind, nicht nur für die gerade bearbeiteten (die 140-Zeichen-Regel galt nur für Prolog und Welt 1).
- Gebaute Animationen gelten erst als fertig, wenn ein Skript oder eine Tabelle sie aufruft (Melken, Pixels Haare und das Rennen an Tag 1 waren gebaut und nie zu sehen). In Welt 3 waren es trotzdem 35 Bewegungen und 14 Effekte; seit 21.11. prüft `tools/grafik_fundstellen.py` das in der CI, bewusst Zurückgestelltes steht dort mit Grund.
- Reden und Ruhe aus der Standpose bauen; die 5-%-Regel gilt auch für `talk` und Ruhe-Schleifen (Opa, Gollo, Grimmzahn, XXL-Ziege). Wird „reden“ aus dem Posenbogen zu `talk`, die Mund-Schleife behalten und die Armgeste als `rede_geste` führen (vier Welt-3-Figuren redeten ohne Mund).

**Code und Daten**

- Fixes an Klickflächen gehören ins Layout (`tools/layout/*.yaml`), nicht nur in die `.tscn`; der nächste `--cq-layout`-Bau setzt sie sonst zurück.
- Neue Welt, neue Sonderzeilen im Hinweissystem: eigene „nichts offen“-Zeile, freiwillige Rätsel nachrangig und nach ihrer Gelegenheit geschlossen.
- Hinweise ortsbezogen wählen, wenn Räume Einbahnstraßen sind: erst Schritte im Raum der aktiven Figur, bei unbesuchten Räumen den Ort nennen (Pfote schickte aus dem Büroturm zur Oma, 20.11.).
- Abläufe mit Läufen gehören in eine Szene oder sperren die Oberfläche; sonst nimmt das Spiel Klicks an und Esc überspringt nur Teile.
- Lauftempo und Tiefe getrennt sehen: Popochiu multipliziert das Tempo mit der Größe; die Raum-„skala“ wird seit dem Review ausgeglichen.
- Bei Effekten im Testmodus daran denken: Ambiente-Bildfolgen laufen dort nicht. Wer ein Ambiente prüft, schaltet den Testmodus vor dem Betreten des Raums aus und sieht die Effekt-Bahnen gegen die gemalten Gegenstände an (Autos fuhren durch geparkte Autos und den Nachttisch, 20.11.).

**Werkzeuge, Tests und Abläufe (aus Git-Historie und PRs)**

- Lokal dieselben Prüfungen wie die CI: `python3 tools/alles_pruefen.py` (drei rote Läufe kamen nur von veralteten erzeugten Dateien).
- main bleibt grün; nie direkt auf main. Die Webseite wird seit dem Review erst nach grünem „Prüfen“ gebaut. Erst mergen, wenn der Lauf auf dem Endstand fertig und grün ist (#42 bis #44 wurden vorher gemergt, 20.11.); dafür Branch-Schutz.
- Der Web-Export ist eine eigene Plattform: grüne Desktop-Tests heißen nicht, dass die Seite läuft (PR #38). Popochiu ist für den Web-Export an fünf Stellen gepatcht (Kommentar „Couch Quest:“); vor einem Popochiu-Update diese Stellen sichern.
- Screenshot-Referenzen: Der Workflow „Screenshot-Referenzen erneuern“ nimmt sie unter Linux neu auf und committet sie auf den PR-Zweig. Der Test sieht bei breiten Räumen nur den Kameraausschnitt.
- Werkzeuge gehören ins Repo, nicht nur die Ergebnisse: eine gültige Fassung statt `_2`, `_3`, Pfade über eine Umgebungsvariable. Die Teile-Rig-Skripte und die Prüfung „zwei Beine, keine Löcher“ liegen bisher nur unter `E:\Claude\Spiele-Basis\assets\max`. Prüfskripte brauchen Grenzwerte und einen Rückgabewert, sonst melden sie nur (20.11.).
- Originale nur als PNG mit festem Namensschema; 3 GB Originale brauchen eine Sicherung.
- Statuslisten und Regie-Dauern aus den Daten erzeugen statt von Hand führen; nur „in main“ zählt als eingebaut.
- Schrift und Ziffern in Nahansichten per Werkzeug setzen und in Spielgröße auf Verwechslung prüfen (Fährtafel: 112 sah aus wie 118).
- Fertige PRs nicht stapeln, gemergte Zweige löschen, festhalten, welche Sitzung `gh` und welche Werkzeuge hat (die PC-Sitzung hat kein `gh`).
- `.import`-Dateien: Eingecheckt werden sie mit dem Asset; was ein lokaler Import an bestehenden `.import`-Dateien ändert, wird nicht mitcommittet.

## 12. Texte und Skript-Reviews

### Externe Skript-Reviews (19. November 2026)

- Ein prüfendes Modell ohne `01-konzept.md` hält etwa die Hälfte der Absichten für Fehler (Running Gags, Milch-Spots, Verwandlungen zwischen den Ebenen). Jeden Befund deshalb erst gegen den echten Skripttext und das Konzept prüfen, dann sortieren: übernehmen, anders lösen, verwerfen. Die IDs im Review stimmen nicht immer (BRUE statt WALD).
- Die Ersatzzeilen des Modells sind oft schwächer und streichen eine Pointe, einen Rückruf oder die Regel, die ein Rätsel braucht. Eigene Zeilen schreiben und jede Änderung im Zusammenhang gegenlesen.
- Ein zweites Review mit anderem Blickwinkel lohnt sich: Es fand die harten Zustandsfehler (Zeile gilt immer, obwohl es zwei Lösungswege gibt; Gegenstand kann verbraucht sein).
- Zählen statt schätzen: `grep` über die Pixel-Zeilen zeigte „junger Mann“ 76-mal. Wiederkehrende Formeln gehören ins Konzept mit einer Obergrenze.
- Bei jeder Zeile, die einen Zustand behauptet („ich habe das Fenster“, „nimmt Max' Handy“), prüfen, ob der Zustand auf allen Wegen gilt; sonst eine zweite Fassung mit Bedingung und einen Test dazu.

### Textrunden: Humanizer wirklich laufen lassen und Verluste vorher nennen (AP-21, 03.12.)

- Textvorschläge nur „nach den Humanizer-Regeln“ zu schreiben reicht nicht. Sebastian will den Skill tatsächlich aufgerufen sehen, auch zum Erzeugen von Varianten, nicht nur zum Prüfen.
- Jede neue Zeile gegen die alte lesen und vor dem Zeigen nennen, was dünner wird. Beim Ausdünnen von Bauplänen gehen sonst kleine Pointen mit: Selbstironie („Oder gerade erfunden“), Wortspiele, die an einem gestrichenen Wort hängen („Schweinsleder“ zu „im Griff“), Seitenhiebe („hat nichts zu sagen“).
- Vor jeder Textrunde die Fundzeilen aus `game/lokalisierung/texte.csv` ziehen, nicht aus dem Review. Seit dem Review waren einzelne Zeilen schon geändert (`W1_BRUE_WAL_1230`, `W1_TAV_PIX_0390`, „Mouldword“).
- Bei Rätseltexten gegen den Bildauftrag prüfen (`docs/grafik/welt-N.md`). So ließ sich die Etiketten-Frage aus dem 14.11. sofort klären: Die Flaschen haben laut Auftrag keine Etiketten.
- Die vielen Änderungen am besten als Liste „Schlüssel je Blase → DE, EN“ in einem Skript eintragen. Beim Zurückschreiben von `ui.csv` mit `csv.writer` ändert sich sonst die Anführung einzelner Zeilen; das vor dem Commit im Diff prüfen.
- Review-Vorschläge nicht blind übernehmen: In AP-22 hätten sechs der Review-Fassungen eine Anspielung oder einen Rückruf gekostet (Pisa, Matrix, Hundekuchen …) und eine den Rätselhinweis verraten. Je Vorschlag eine Zeile „Erhalten:“ zu schreiben macht das sichtbar, und Sebastian kann mit „Empfehlungen mit Erhalten“ antworten.
- Auch Rätsel-Vorschläge auf „wird es leichter?“ lesen: In AP-23 hätten zwei Review-Fassungen den Kommissar als Lösung vorgesagt (eine „Kommen Sie mit?“-Option, eine Zeile über jemanden, „der gleich wieder gehen will“). Die eigene Fassung behält Flimmers Regel als einzigen Weg und schaltet nur die Voraussetzung (Besuch bekannt) davor.
- Wenn eine Welt nach dem Review gebaut wird: vor dem Entscheidungsblock in `docs/entscheidungen.md` und `docs/grafik/welt-N.md` nachsehen, was der Grafik-Thread schon entschieden hat (R5-W4-13 bis -17 waren seit 26.11. erledigt), und nur die Folgen für Text und Code abfragen.

## 13. Welt 3, Phase 1 (20. November 2026)

Die Schalter und Werte zu diesen Punkten stehen in `tools/grafik_w3/liesmich.md` (Abschnitt „Schalter aus den Lessons“).

- **Konzeptblätter mit breiten Figuren** (Schild, Mantel, Schirm über die halbe Bildbreite) schneidet `tools/figur.py sprite` falsch zu: Die Bodenlinien-Erkennung hält den Oberkörper für eine Linie. Vorher mit `tools/grafik_w3/magenta_frei.py` freistellen und seitlich polstern.
- **Endesga-Zwang macht dunkelgraue Hosen grün.** Figuren ohne feste Palette umrechnen, die Farben bleiben nah am Konzept.
- **Durchscheinendes auf Magenta** (Poncho, Tropfen, Dampf, Hologramm) hat einen Rosastich; vor dem Umrechnen entfärben, aber nur bei solchen Figuren: Die Entfärbung trifft auch echtes Rosa und Lila (Lockenwickler, Plüschpantoffeln, lila Haare). Die Entfärbung lässt sich je Figur abschalten.
- **Posen und Stand gleich umrechnen.** Posen brauchen dieselbe Linienverstärkung wie das Stand-Sprite, sonst zerfallen Innenlinien in Striche oder werden zu dick.
- **Max-Posenbögen nicht mit dem alten Max-Konzept (`docs/grafik/konzepte/w0_concept_max.png`) bestellen**: dunkle Haare, anderer Strich. Besser das saubere Welt-2-Blatt `3d\max\bewegungen\_kopf_kratzen_bogen_sauber.png` anhängen und „never black hair“ dazuschreiben.
- **Gemini malt bei kleinen Figuren gern mehr Posen als bestellt** (sechs statt vier, Zwischenpose doppelt). Die richtigen auswählen statt neu zu bestellen.
- **Läufe brauchen keine neuen Meshy-Credits**: Max' Gang-Winkel (`gang2_arme.json`) passten für Morphäus und Deckert besser als `walking_2_inplace` (dort schwingt das hintere Bein weit, das vordere kaum nach vorn).
- **Gerenderte Tiere wirken steif** (Sebastian zur schwarzen Katze). Besser: Blender liefert nur die Beinstellung je Bild, Gemini malt jedes Bild einzeln im Stil des Konzeptblatts nach („redraw the cat from the first image in exactly the pose of the second“). Nur Konzeptblatt und Posenvorlage anhängen: Mit einem fertigen Laufbild als dritter Vorlage kopiert Gemini dieses fünfmal. Danach alle Bilder an der Rumpflänge auf einen Maßstab bringen (`tools/grafik_w3/katze_gemalt.py`).
- **Gesten brauchen Halbposen.** Stand direkt neben Zielpose springt. Je Posenbogen ein Zwischenbogen „halfway between the neutral pose and the target pose, clearly less extreme“ mit Konzeptblatt und Posenbogen als Vorlage; etwa drei von vier Halbposen taugen, die übrigen liegen nahe an der Zielpose. Folge Stand, Halbpose ×2, Pose, Halbpose ×2, Stand (`tools/grafik_w3/folgen_mit_zwischenbildern.py`).
- **Blender im Hintergrundmodus**: beim Umhängen an Gelenk-Empties vorher `view_layer.update()`, sonst geht die Skalierung verloren. Workbench mit flachem Licht und ohne Kantenglättung gibt saubere Farbflächen zum Pixelieren.
- **Größenprüfung**: Rumpfbreite taugt nicht, wenn Arme vor dem Körper sind. Kopf- und Beinbreite sind die besseren Messstellen (`tools/grafik_w3/groesse_pruefen.py`).

### Phase 2 (20. November 2026)

- **12 Farben sind zu wenig** für Figuren mit kleinen bunten Details (M.U.T.T.I.s Auge und Blumen, Pixels Augen, rosa Pantoffeln): Sie gehen in Weiß und Grau auf. Für Welt 3 24 Farben.
- **Helligkeitsangleich bei Max färbt die roten Schuhe braun.** Farben nur im Fußbereich zurücktauschen.
- **Halbposen-Bögen lohnen sich nur bei großen Bewegungen.** Bei Gesten nahe am Stand (Kalle 1, Hausmeister, Max Basis) hat Gemini meist die Zielposen kopiert. Max-Bögen liefern oft von selbst Zwischenposen (5 bis 6 Figuren statt 4), die man direkt nutzen kann.
- **Gemini verweigert manche harmlosen Bögen** (Hausmeister-Arm im Kreis: zweimal leere Antwort). Dasselbe Modell über Meshy (4 Credits) hat es sofort gemalt.
- **Pixel-Posen am Spiel-Sprite ausrichten**: Mit der Median-Höhe wurden die Posen 25 % zu groß. Eine Sitzpose als Bezug nehmen; rot gewordene Augen auf Bernstein zurücksetzen.
- **Parallele Gemini-Aufrufe** brachen bei Netzschwankungen ab (Zeitüberschreitung, DNS). Eine Zeitüberschreitung kann trotzdem ein Bild speichern: vor dem Wiederholen Datei und `ki_protokoll.csv` prüfen.
- **Raumabhängige Effekte erst nach dem Hintergrund**: 13 Bewegungen (Nudeltopf, Kopierer, Automat …) brauchen den fertigen Raumausschnitt und bleiben bis dahin offen.
- **Gegenstände ausschneiden:** `figur.py gegenstaende` setzt ein gleichmäßiges Raster voraus. Gemini verteilt die Dinge aber frei, und lose Teile (Dampf, Scherben, Konfetti, Uhrgewichte) zerfallen. `tools/grafik_w3/gegenstaende_schneiden.py` trennt Zeilen und Spalten über Lücken in der Projektion; dicht stehende Dinge brauchen eine kleinere Spaltenlücke (Labor: 4).
- **Schrift auf Nahansichten:** Überschriften nicht in Pixelify 16 setzen (2 sieht aus wie 8). (Pixelify 12 mit Doppeldruck ist seit 21.11. überholt, siehe „Umsetzung nach dem Review“.) Zu kleine gemalte Schilder lieber durch ein eigenes ersetzen; Tabellen erst ausmessen, dann füllen.
- **Halbposen einzeln bestellen.** Ein Bogen mit vier Halbposen kopiert oft die Zielposen. Besser je Geste ein Bild: Neutralpose (Konzeptblatt) und die ausgeschnittene Zielpose als zwei Vorlagen, „ONE single figure exactly halfway … clearly different from both images“. 15 von 15 waren brauchbar.
- **Kopfgröße nachträglich angleichen** (`tools/grafik_w3/kopf_angleichen.py`): nur bei stehenden Posen; Hocke und erhobene Arme verfälschen die Messung und werden übersprungen.
- **Gegenstand wechselt zwischen Posen** (Kalles Laptop): eigenes Standbild ohne Gegenstand im selben Gemini-Chat bearbeiten lassen und als „R“ der betroffenen Gesten nehmen.
- **Meshy lohnt sich für Gangarten, nicht für Gesten.** Vier Bibliotheks-Clips (12 Credits) geben fünf Figuren einen eigenen Gang und Max einen Hinke-Gang; als Oberkörper dient beim Hinken eine gemalte Pose (Hand am Rücken). Würfe, Ausweichen und Gesten mit Gegenstand bleiben gemalte Posen mit Halbposen. Treppen gehen kostenlos mit Max' vorhandenen Treppen-Winkeln.
- **Text-zu-Bewegung als Vorlage für Zwischenposen** (Max' Zeitlupen-Ausweichen, Klon wirft den Locher; je 10 Credits): Der Clip wird nicht ins Teile-Rig gespielt, sondern mit `tools/grafik_w3/t2m_seite_rendern.py` als graue Seitenansicht gerendert. Ein passendes Renderbild geht zusammen mit dem Posenbogen an Gemini („in the mannequin's pose … halfway between pose X and Y“). So entstehen Zwischenposen mit glaubwürdiger Körperhaltung, das Aussehen bleibt gemalt. Einzelne Halbposen mit `--hoehe` umrechnen (geschätzt zwischen den Nachbarposen), sonst wird eine gebeugte Figur auf volle Höhe gestreckt. Blonde Haare kippen beim Umrechnen in Hautfarbe; dann die Hautpixel oberhalb der Brille auf die Haarfarbe setzen. Gegenstände, die die Figur loslässt, aus der Pose entfernen, Godot zeigt sie als eigenes Sprite.
- **Swift-Clips (3 Credits) reichen als Haltungsvorlage.** Sie liefern nur ein Skelett (BVH); `tools/grafik_w3/t2m_bvh_strich.py` zeichnet daraus Strichmännchen in der Seitenansicht (naher Arm dunkel, ferner hell, gespiegelt auf Blick nach rechts). Prime (10 Credits, FBX mit Puppe) lohnt nur, wenn die Puppe selbst gebraucht wird.
- **Breite Einzelposen vor `bew_w3.py` auf dreifache Breite polstern.** `figur.blatt_lesen` hält jede Zeile, die über die halbe Bildbreite durchgehend gefüllt ist, für eine Bodenlinie und schneidet die Figur dort in Streifen (gebückte Oma, hockender Kalle); die Höhe stimmt dann nicht mehr.
- **Figur mit Möbel (Kapsel):** Varianten als Bearbeitung des Konzeptbilds bestellen („keep the pod … EXACTLY identical, change only the boy“), dann nur Max einsetzen: Unterschied zur leeren Kapsel als Maske, auf die Kapsel aus dem vorhandenen Sprite kleben (`kapsel_folgen.py`). Aussteigen, sobald Max höher als die Kapsel wird, als freie Figur davor.
- **Raumzustände, die Gemini im Ganzen neu malt** (andere Farben, grauer Sockel), lassen sich nicht nur an der Stelle einsetzen: `zustand_einsetzen.py` findet dann überall Unterschiede. Besser den Zustand als Bearbeitung des Grundbilds bestellen („change only the energy cell … everything else exactly identical“), dann pixeln und nur die Zelle einsetzen. Sebastians Fassung bleibt als Alternative liegen.
- **Sprites, die breiter als das halbe Vorlagenbild sind** (Auto in Seitenansicht), trifft dieselbe Bodenlinien-Falle wie breite Posen: vorher auf dreifache Breite polstern.
- **Schrift auf schräg liegendem Papier** (Nahansichten): Gemini malt trotz „blank“ oft Schein-Schrift und legt die Seiten schräg. (Überholt am 21.11.: Schrift nicht mehr perspektivisch verzerren, siehe „Umsetzung nach dem Review“.) Ziffern weiter aus der eigenen Tabelle (4 wurde schräg zur 9). Schein-Kritzelei an Fliesenwänden: Wand aus sauberen Paneelen mit gleicher Fugenlage nachbauen statt ausmalen. Schein-Inhalt auf schrägen Formularen nur in den Feldern entfernen und mit dem nächsten echten Papierpixel derselben Seite füllen (sonst ziehen Ränder, Schatten und Glanz hinein); übrig gebliebene kurze Linienstücke danach mit weg. Gemalte Tabellenlinien, die man beim Leeren trifft, an den gemessenen Stellen der Nachbarspalte neu ziehen.

### Einbau (20. November 2026)

- **Reihenfolge bei neuen Figuren-IDs:** erst `tools/spieldaten.py`, dann den `UI_OBJ_`-Schlüssel in `uebersetzung/ui.csv`, dann `tools/skript_export.py` (schreibt `texte.csv`), erst danach `godot_raeume.py`. Sonst meldet es den Schlüssel als fehlend, obwohl er in `ui.csv` steht.
- **Raum nach Layout bauen:** `godot --headless --editor --path game -- --cq-bauen --cq-layout=<raum,…>` legt neue Figuren und Klickflächen an; eine ersetzte Figur (Straßenmusiker) bleibt als alter Knoten in der Szene und muss von Hand raus.
- **Klickflächen ohne `name:`** und ohne Bezug im Skript landen nicht im Bauplan (Lautsprecher in Kammer 2).
- `godot_raeume.py` schreibt auch unter Linux alle Platzhalter neu; nur die betroffenen behalten.
- **Läufe aus dem Teile-Rig auf die Standhöhe bringen:** Max' Hinken war 8 % größer als sein Stand-Sprite. `figuren_einbau.py` verkleinert Gangarten, die größer sind; Kriechen und Tiergänge sind zu Recht flacher und bleiben. Gangarten stehen auf der Fußlinie, statt nach Umriss ausgerichtet zu werden.
- **Effekt-Ausschnitte aus einer anderen Pixelfassung:** Nur die Pixel zeigen, die sich zwischen den Bildern ändern, und diese auf die Palette des eingebauten Hintergrunds bringen (`effekte_einbau.py`). Die „lage“ aus Sebastians Probe passte bei allen 17 Ausschnitten ohne Versatz.
- **Raum-Skala aus einer Zielgröße rechnen:** Max' Stand-Sprite ist 185 px hoch; an der hinteren Laufkante gilt Skala mal Tiefe. Für „gut 100 px an der Glastür“ ergab 0,8 × 0,69 = 0,55 genau 104 px; im Spiel per `c.scale` nachgemessen statt geschätzt.
- **Im Hintergrund gemalte Gegenstände:** Das Prop bekommt ein durchsichtiges Bild in Platzhaltergröße (`gegenstaende_einbau.py`, `GEMALT`), sonst liegt der orange Platzhalter über der gemalten Zelle. Die Varianten des Hintergrunds zeigen dann den richtigen Zustand.
- **figuren_einbau.py erneut laufen lassen:** Vorher `max` und `pixel` (Bild und JSON) aus Git zurückholen, weil das Skript deren bestehende Sheets erweitert.
- **Effekte, die mitsprechen** (Sprechanlage, Lautsprecher): `spricht: <Kürzel>` im Layout zeigt die Bildfolge nur, solange `Spiel.sagen` diese Figur sprechen lässt. Bedingungen kennen jetzt auch „A|B“ (eins von beiden), für Tag- und Nachtfassungen derselben Anzeige.
- **Gesten-Tabellen:** `REDE_MAX` in `gesten_einsatz.gd` hat Vorrang vor den Welt-Tabellen; eine Zeile, die eine eigene Max-Geste bekommt, muss dort raus. Bei `WARTEN` gilt der erste passende Eintrag, darum steht Max' Rücken-Geste vor seinem allgemeinen Eintrag.

### Umsetzung nach dem Review (21. November 2026)

Elf Arbeitspakete aus dem Review vom 20.11. (`review/2026-11-20/arbeitspakete.md`, seit 4.12. im Archiv `E:\Claude\Spiele-Basis\archiv\max\docs-alt\review`).

- **Schrift auf Nahansichten mit eigenen Glyphen.** Pixelify 12 hat mehrdeutige Versalien (B, C, E, T, R, Z) und abstehendes a und t. Auf schrägen Flächen nicht verzerren, sondern die Zeilen kursiv verschieben und die Buchstaben treppen (`tools/nahansichten_welt3_schrift.py`).
- **Gesten-Streifen enthalten den Stand.** Eine Korrektur am Stand (Schmidts Fuß, der Mund der Frau) mit `tools/grafik_w3/stelle_uebertragen.py` in alle Streifen übernehmen, mit gemeinsamer Lage je Bild. Gehaltene Gegenstände (Mopp, Kelle) in allen Posen gleich herum.
- **Erstes Bild jeder Geste gegen den Stand prüfen.** `beste_lage()` suchte ±6 px um die Zellunterkante statt um die Fußlinie; 62 Bewegungen standen 2 px versetzt. Jetzt prüft `erstes_bild_pruefen()` in `figuren_einbau.py`. Die Quellen-Überlagerung (`korrektur_20-11/quelle`) beim Einbau immer mitgeben.
- **Neue Hintergründe mit Blender-Rohbau als Vorlage:** Laser, Spalt, Farbfelder und Fahrbahn stehen jetzt dort, wo das Rätsel sie braucht; übrig blieb kleine Nacharbeit (Türrahmen in der Basis, Tasse an der Tischkante, Einhorn). Die Raumgröße für Figuren über `skala` 1,0 vorn und die Tiefe aus dem Rohbau, Max an der Glastür nachgemessen.
- **Code-Sicht zweistufig:** Jedes Paar aus zwei Dingen kostet einen Versuch, auch ohne Pointe; kostenlos sind nur Wörter am selben Ding und das Zurücktauschen. So bleibt die Lösung ein Rätsel und ist nicht durchprobierbar.
- **Texte in zwei Stufen:** erst Bild-Texte, Längen und fehlende Zeilen, dann KI-Klang in einem eigenen Commit mit Vorher/Nachher-Liste und den Spalten „erhalten?“ und „leichter?“. Vier Vorschläge mussten abgeschwächt werden, weil sie Hinweise deutlicher gemacht hätten.

## 14. Welt 4, Vorbereitung (26. November 2026)

- **Rohbau geht auch in der Cloud-Sitzung unter Linux:** `pip install bpy` (Python 3.13) in eine eigene Umgebung, dazu `apt-get install libegl1 libgl1-mesa-dri libgles2 libgl1`, sonst bricht Workbench mit „Couldn't open libEGL.so.1“ ab; die EGL_BAD_MATCH-Warnungen sind harmlos. `rohbau_notiz.py` nimmt unter Linux DejaVuSans statt Arial. Fertige PNGs auf 256 Farben ohne Dithering reduzieren (31 auf 14 MB für 15 Räume).
- **Rohbau gleich nach dem ersten Rendern gegen die Liste „Muss sichtbar sein“ lesen:** In der ersten Runde waren das Glücksrad zu groß (deckte den Ausgang), Villa und Mond auf dem Friedhof zu nah, die Wolkenkratzer in Kapitolis zu nah und die Bottiche der Fabrik zu weit vorn. Eine zweite Runde mit geänderten Koordinaten reichte.
- **Türen, die im Bild-in-Bild zusammenkommen, an die Naht legen:** Küchentür am rechten Rand der Küche, Kellertür am linken Rand des Kellers; die zusammengesetzte Skizze (`tools/grafik_w4/bild_in_bild_skizze.py`) zeigt das vor dem ersten Konzeptbild.
- **Bewegungsliste gegen jede Regie-Angabe abgleichen, bevor die Prompts als vollständig gelten:** Welt 4 hatte 23 Animationen gegen rund 100 Regie-Angaben (Review R5-W4-14). Mit den Zeilen-IDs in der Spalte „Moment“ ist der Abgleich nachprüfbar.
- **Erste Hintergründe Welt 4 (27.11.):** Gemini hat bei fünf Räumen die grünen Ausgangsmarken der automatischen Layout-Skizze als grün gerahmte Tür mitgemalt. Sebastian hängt bewusst Rohbau, Rohbau mit Notizen und Layout-Skizze an (27.11.); der Raum-Prompt sagt deshalb ausdrücklich, dass Beschriftungen, Kästen und grüne Ausgangsmarken nur Notizen sind, und die Prüfung achtet auf mitgemalte Marken. Graustufen-Fassungen für Rätsel (Testbild) nicht malen lassen: Gemini gibt mehreren Balken denselben Grauton; per Werkzeug aus dem bunten Bild rechnen (`tools/grafik_w4/hintergruende_korrigieren.py`). Dort auch Regiestuhl-Reparatur im Werbespot-Set und Rahmen-Umfärben.
- **Einbau Welt 4 (27.11.):** Zustände eines Raums (Scherben, offene Tür, Applaus aus) als eigene Gemini-Fassung im selben Chat, beim Pixeln aber nur in festen Rechtecken (`BEREICHE` in `raeume_pixelieren.py`) auf das Grundbild setzen; ganze Unterschiedsmasken waren zu breit, weil Gemini jedes Mal Kleinigkeiten verschiebt. Mit gemeinsamer Palette für alle Zustände eines Raums bleiben die Farben gleich. Zustände, die schon in einer anderen Fassung stecken (offenes Tor zeigt offene Gräber), brauchen keine Kombination.
- **Gegenstände, die im Hintergrund liegen und später fehlen** (Amboss, Archivband), aus dem Raum ausschneiden und als Prop setzen; das Loch mit Pixeln aus der Nachbarschaft füllen. So passt der Gegenstand pixelgenau, und der Raum braucht keine zweite Fassung.
- **raumaufnahme.gd im Modus `varianten`** setzt die Schalter nacheinander, ohne zurückzusetzen: die Aufnahme „R6“ zeigt deshalb auch die Scherben aus „R3“. Zum Prüfen eines einzelnen Zustands die Bilddatei selbst ansehen.
- **Nahansichten mit kleiner Schrift:** In Zeitleisten-Zellen von 47 px passt Pixelify 10 ohne Kantenglättung noch lesbar; 12 nur für Titel. Die Umrechnung auf 40 Farben macht kräftige Reiterfarben matt (Rot wird braun), deshalb Reiter nach dem Pixeln in ihrer Farbe neu füllen. Das Werkzeug prüft, dass jede Zeile in ihren Kasten passt.
- **Figuren Welt 4 freistellen (27.11.):** `magenta_frei.py` hält helles Rosa und Lila für Hintergrund (Wonder-Wilmas Trikot verschwand, Flamingos wurden grau-lila). Für solche Figuren nur reines Magenta (Grün unter 70) als Hintergrund nehmen, nicht entfärben, und eingeschlossenes Magenta (Lasso, unter dem Stuhl) trotzdem frei lassen (`figuren_stand.py`, `frei_streng`). Liegende Tiere über die Länge skalieren („201 pixels long“), die stehende Fassung derselben Figur dann nach Augenmaß im selben Maßstab (Löwe mit Krone 175 hoch).
- **Zweite Posen als Bildvariante:** Hängt eine Figur im Bild an einem eigenen Gegenstand (Fledermann am Laternenarm), den Gegenstand aus dem Sprite schneiden und die Figur an den gemalten Gegenstand des Raums hängen. Die Raum-Skala gilt auch für hängende Figuren: Position aus Kniehöhe, Skala am oberen Laufrand und Sprite-Höhe rechnen.
- **Reden und Ruhe für Welt 4 (27.11.):** `tools/grafik_w4/reden_ruhe.py` nach dem Welt-3-Muster. Neu: Besitz der Knochen nur über Flächen (Körper, Beine, Kopf als Rechtecke), sonst reißt beim Kopfdrehen eine Lücke quer durch große Tiere (Löwe, Nashorn); Drehwinkel so begrenzt, dass die Kopfspitze höchstens 1,6 Pixel wandert; kleine Lücken an den Kanten werden mit dem Stand-Pixel gefüllt (Lochprüfung gegen das Stand-Sprite). Figuren mit offen gezeichnetem Mund (Siegfried gähnt) bekommen eine Auflage, die den Mund schließt, statt eine zweite Mundlinie. Mundpositionen aus 8-fach vergrößerten Kopfausschnitten mit Raster ablesen und an den Rede-Bildern nachprüfen: zwei von 21 lagen beim ersten Versuch daneben (Vater, junger Zappmann).
- **Gesten Welt 4 aus Posenbögen (2.12.):** Gemini zeichnet Köpfe auf Posenbögen größer als auf dem Konzeptblatt (bis 22 %), Skalieren über die Höhe allein reicht deshalb nicht. Kopfbreite je Pose gegen den Stand messen (Band 3 bis 10 % der Standhöhe ab Oberkante, Median über alle Posen, Ausreißer durch erhobene Arme ignorieren) und mit `bew_w4.py --oben S` nur Kopf und Schultern verkleinern; Gesamthöhe und Füße bleiben. Für Sitzposen ohne Bezugshöhe die Haarbreite nehmen. Halbposen-Bögen: Bei kleinen Bewegungen kopiert Gemini oft einfach die Zielpose (vier von elf Bögen), dann ohne Zwischenbild bauen. Bodenlinien unter den Füßen vor dem Ausschneiden entfernen, sonst verbinden sie die Posen oder ein Podest gilt als Pose.
- **Tiere aus Meshy-Vierbeiner-Clips (2.12.):** Den Render nicht direkt verpixeln: Der Gepard wirkte wie eine Gazelle, weil das 3D-Modell aus einer stehenden Gemini-Vorlage mit langem Hals stammt. Meshy liefert nur die Beinstellung, Gemini malt jedes Bild mit dem Konzeptblatt nach (wie bei der Katze in Welt 3), Körperbau im Prompt beschreiben. Laufweg und Tiefe im echten Raum aufnehmen (`tierlauf_aufnahme.gd`), nicht im zusammengesetzten GIF: Erst dort fiel auf, dass der Gepard auf dem Felsfuß saß, die Hyäne über ihn lief und das Liegebild kleiner war als das Laufbild. Erster Versuch: Der verpixelte Render sieht erst nach dem Farbangleich wie die gemalte Figur aus: je Kanal Histogramm an die Sprite-Pixel angleichen, dann auf die Sprite-Palette runden (`tools/grafik_w4/tier_meshy.py`). Ohne Angleich wurde der Gepard rotbraun und matt. Alle Bilder eines Clips mit einem gemeinsamen Ausschnitt verkleinern, sonst geht das Auf und Ab des Körpers verloren. Meshy-Aufgaben (Rigs, Modelle) verfallen nach 3 Tagen; gleich nach dem Riggen alle Clips laden, die man brauchen könnte. Der Vierbeiner-Rig läuft nur über die API, und die PC-Sitzung startet kostenpflichtige Schritte nur mit Sebastians wörtlicher Freigabe im Thread, nicht mit einer weitergeleiteten.
- **Tier-Gesten aus Posenbögen (2.12.):** Bei Tieren reichen zwei bis vier Posen je Bogen, Konzeptblatt als Vorlage im selben Chat. Gruppen-Sprites (drei Flamingos) nicht als Gruppe malen lassen: eine Figur malen und beim vorderen Tier der Gruppe einsetzen (`flamingo_gruppe.py`), das hinterste lässt sich nicht freilegen. `geste()` spielt im Testmodus nichts ab; für Aufnahmen `testmodus` nach dem Raumwechsel ausschalten. Zweite Posen einer Figur (liegend und stehend) über die Kopfgröße abgleichen, nicht über Höhe oder Breite des ganzen Körpers: Der Löwe lag mit 201 Pixel Breite und stand mit 175 Pixel Höhe, sein Kopf war liegend anderthalbmal so groß. Gegenstandsfarben (Krone) gegen das Konzeptblatt prüfen, Gemini malt Kronen gern golden.
- Kostümvarianten einer Figur (Käsemann) lassen sich ohne neue Bögen als Überlagerung auf den fertigen Bildsatz legen (`tools/grafik_w4/kaesemann.py`). Vorteil: Lauf, Gesten und Mund bleiben deckungsgleich. Nachteil: neue Posen des Kostüms brauchen trotzdem einen eigenen Bogen.
- Kleine Farbflächen (Augen, Halsband) gehen beim Farbabgleich eines Posenbogens leicht auf eine Nachbarfarbe über, und `--zusatzfarben` hilft nicht, wenn die Farbe schon in der Sprite-Palette ist. Verlässlich war: im Bogen vorher auf die reinen Zielfarben setzen und nach dem Abgleich nach Lage nachordnen (Pixel W4-P05).

### Aus dem Review vom 21. November 2026 (Welt 4)

- **Offene Welten brauchen eine Rangfolge für die Pfote.** Sind mehr als drei Schritte gleichzeitig offen, wählt die Hilfe den Schritt, der zum Ort passt (`hinweis_rang` wie in Welt 3 und 4).
- **Was ein späteres Rätsel abfragt, hängt nicht an einer Figur, die verschwindet** („Fräulein Pokerface“ hing an der Hyäne). Beim Entwurf jede Quizfrage gegen den spätesten möglichen Zeitpunkt prüfen.
- **Hinweistexte erst schreiben, wenn die Bedienung feststeht.** Drei Welt-4-Hinweise beschrieben eine Bedienung, die der Entwurf anders löst.
- **Rätsel-Dokument und Code nach jedem Umbau gegeneinander lesen**, mit einer Tabelle „Bedingung laut Dokument / Bedingung im Code“.
- **Wo der Begleiter steht, gehört in den Skriptkopf:** eine Zeile je Raum, Sprite, nur Stimme oder gar nicht.
- **Baupläne zählen, bevor ein Skript fertig ist.** Ein Zählskript über wiederkehrende Satzbaupläne („kein X, das ist Y“, „entweder … oder“, „Sogar …“, „trotzdem“) zeigt in Sekunden, wo ein Muster über 1 % der Zeilen liegt; es gehört vor jeden Textdurchgang.
- **Ein Dauerwitz braucht ein geplantes Ende** (Vorbild `BONU_GER_0230` in Welt 4).
- Gruppengespräche bleiben einzelne Gespräche mit je eigenem Abschied (AP-23), kein gemeinsames Datenformat.

## 15. Prio 1, Einbau in der Cloud (3. und 4. Dezember 2026)

- **Posenbögen über `tools/grafik_finale/gesten_finale.py` statt eigener Skripte je Welt:** Ein Eintrag in `BOEGEN` (auch mit absolutem Pfad, etwa für die Nacharbeit-Bögen) und eine Zeile in `gesten_folgen.txt` genügen; mit Quellfilter (`… w1p01 w2p62`) baut der Lauf nur diese Bögen um. Nach dem Umbau eines Blatts immer `alles_pruefen.py --erzeugen`, sonst schlägt `schritt.py` fehl.
- **`figur.py` färbt beim Umrechnen um:** weiße Turnschuhe werden Haut, braune Schuhe lila, Jeans auf Max' Bögen so dunkel wie der Hoodie, rosa Kaugummi rot. Nach dem Umrechnen gezielt nachfärben (`schuhe_nachziehen`, `jeans_und_blase`: nur in den Zeilen, wo die Fläche sein kann).
- **`bew_w4.py` schneidet große weiße Flächen als Karo-Reste heraus** (Pixels Fell, Badewanne). Weiß vorher auf das Hellgrau des Sprites tönen (`weiss_toenen`).
- **Breite liegende Figuren** (Pixel auf dem Schrank, auf dem Handtuch) hält `figur.blatt_lesen` für Bodenlinien, wenn sie breiter als das halbe Blatt sind: vorher seitlich Magenta anfügen.
- **Gemalte Gegenstände neben der Figur** (Riegelblech, Stab in der Luft, Säule) vor dem Umrechnen auf Magenta setzen (`OHNE`) oder danach nur den größten Teil behalten (`nur_groesster_teil`). Ein frei schwebender Gegenstand aus einer Pose lässt sich als Requisit ausschneiden (Zeldinas Stab) und im Spiel fliegen lassen. Eine Säule, die sich mit dem Fell überdeckt, geht so nicht: neu ohne Säule malen lassen.
- **Überlappende Bilder im Bogen** (Gemini rückt Posen zusammen) zerschneiden sich gegenseitig; der Prompt verlangt deshalb eigene Spalten mit Abstand.
- **Hände, die mehr als etwa 3 Pixel gegen den Arm verschoben sind, wirken schwebend** (Sebastian, 3.12.). Scheren der Hand klein halten oder die Pose weglassen.
- **Schalter im Aufnahme-Werkzeug:** `X=1` setzt einen Zustand, ohne „=“ wird eine Rätsel-ID gelöst. Begleiter, die Max folgen (Pixel), laufen in der Aufnahme sonst weg: nah an Max hinstellen.
- **Der Testmodus blendet Raumeffekte aus.** Wer Effekte aufnimmt, ruft nach dem Abschalten `_effekte_setzen()` (macht `figurlauf_aufnahme.gd`). Effekte mit `ablauf: einmalig` und Pause zeigen sich erst nach Sekunden: zum Prüfen kurz als Schleife setzen.
- **Zeichenreihenfolge der Raumeffekte:** Ein Vordergrund (Tresen, Baseline 245) liegt über jedem Effekt mit kleinerer Fußlinie; `baseline` im Effekt hebt ihn darüber. `z: -1` legt Wasserringe hinter den Schwan.
- **`-s`-Skripte können `CQEffekte` nicht kompilieren** (Autoloads fehlen beim Übersetzen); zur Laufzeit `load("res://skripte/effekte.gd")` nehmen.
- **Popochius gepufferte Lage:** Nach einem Tween der Position springt die Figur zurück, wenn nicht danach `Spiel.hinstellen()` die Lage übernimmt.
- **Gemini-Bildbearbeitungen kommen mit anderem Ausschnitt zurück** (Dorfplatz-Schilder): nicht das ganze Bild einsetzen, sondern nur den geänderten Gegenstand ausschneiden und in den Farben des Raums einsetzen (`tools/nacharbeit/dorfplatz_schilder.py`).
- **Bildschirm-Referenzen nur für den geänderten Raum erneuern:** `--aktualisieren` schreibt alle 55 neu, die meisten nur mit Rauschen; danach alle anderen mit `git checkout` zurücknehmen und den Vergleich ohne Schalter laufen lassen.
- **Kleine Requisiten ohne Gemini:** Kerze und Ring sind wenige Pixel groß; von Hand als Zeichenraster gesetzt (`tools/nacharbeit/kerze_ring.py`) passen sie besser als ein verkleinertes Bild und kosten nichts.
- **Abspann-Fotos zusammensetzen statt malen** (`tools/grafik_finale/abspann_fotos.py`): Bei Gesten das Bild aus der Mitte der Folge nehmen, das letzte ist meist wieder der Stand. Requisiten, die eine Pose schon zeigt (Maßband), nicht doppelt setzen.
- **Meshy zeichnet bei Vierbeinern die ferne Seite in jeder Pose gleich** (Ziege, Minka, 4.12.): Schlüsselposen liefern dann zwei stehende Beine. Nachgemalte Meshy-Beine wirkten fotorealistisch und am Fellrand „abgeschnitten“, gedrehte Beine „addiert“. Was trägt: die gezeichneten Beine des Standbilds behalten und nach unten weich scheren (oben unter dem Fell keine Verschiebung, Knie knickt beim Vorschwingen, Huf hebt sich), 16 Bilder mit halb linearer, halb weicher Standphase (`tools/nacharbeit/xxl_ziege_beine.py`).
- **Neue Animationen außerhalb der Gänge brauchen `fest={…}` in `figuren_einbau.zusammensetzen`**, sonst nimmt der Einbau die alte Fassung; danach immer `tools/schritt.py`.
- **Modell 08/15 lädt das Hausmeister-Blatt** (`character_modell_0815.gd`): neue Posen dort einbauen, nicht in `modell_0815.png`.
- **Viele Welt-4-Effekte gehen ohne Bild:** Ausschnitt des Raumbilds als eigenes Sprite (`ausschnitt` mit `wackeln`, `brummen`, `drehen`, `stoerung`), Regen und Blinzeln als Effekt-Art, Tasten-Störungen als Shader. In Sprites mit Region ist UV die ganze Textur: Größe und Mitte als Uniform mitgeben.
- **Props mit leeren Zeilen unten schweben** über ihrem Kontaktschatten: beim Freistellen mit `unten:` so weit kürzen, dass die unterste Zeile Pixel hat.
- **Gemini malt Brücken zwischen Panels** (Comic-Panels, W4-G05): Rahmen fest ausschneiden und Magenta-Reste mit der nächsten Panelfarbe füllen (`tools/nacharbeit/comic_panels.py`), statt `ambiente.py` an den Lücken trennen zu lassen.
- **Nach neuen oder geänderten PNGs erst `godot --headless --path game --import`** (für ganz neue Dateien zweimal), sonst zeigt eine Aufnahme die alte Textur: Flimmer erschien als schmaler Streifen, weil die Textur noch 512 Pixel breit war, das Blatt aber 35 Bilder hatte. Der Import schreibt unter Windows fast alle `.import`-Dateien mit CRLF neu; vor dem Commit nur die neuen behalten (W4-Reste, 4.12.).
- **`kaesemann.py` baut `max_kaesemann` neu aus `max.png`** und wirft dabei die Gesten aus W4-P04 weg: danach `gesten_w4.py` für `max_kaesemann` erneut laufen lassen.
- **Ein Gemini-Bogen mit einer Spielfigur passt nicht zwingend zu ihrem Sprite** (W4-B15: Pixel schlanker und gestreift). Dann nur das Zusatzelement nehmen (Sterne, `sternchen_frei.py`) und als Effekt über die echte Figur legen.
- **Aufgemalte Masken gehören aufs Gesicht, nicht als Balken über den Kopf** (Käsemann, Sebastian 4.12. abends): Der erste Wurf von `kaesemann.py` zog drei gelbe Zeilen vom Hinterkopf bis zur Gesichtskante und las sich als Visier. Auch eine flache Augenmaske von der Braue bis zum Wangenknochen wirkte noch „wie eine Linie“; jetzt ist sie eine Ellipse ums Auge (vorn von der Gesichtskontur abgeschnitten) mit Kontur rundum, Augenloch und Käseloch, und nur ein dünnes dunkles Band läuft durchs Haar zum Knoten. Die Lage des Auges nie über das ganze Bild suchen: die Durchsicht aller 361 Bilder zeigte die Maske auf Kater, Ziege, Hand, Kaugummiblase, Hoodie und Mund, weil Augenweiß im oberen Bilddrittel auch Tieraugen, Zähne und Gegenstände trifft und eine Lage „relativ zum Scheitel“ bei gebeugten Posen danebenliegt. Jetzt: Kopf = oberste große Haarfläche (733e39), Auge = kleines Augenweiß an Haut darin, sonst kleine dunkle Fläche in der oberen Gesichtshälfte; Stoff bekommt nie Maskenfarbe; die rund 25 Bilder, in denen das nicht eindeutig ist, stehen in `AUGE_FEST` (Lage oder „keine“). `tools/kaesemann_pruefen.py` (in `alles_pruefen.py`) meldet Maskenteile ohne Haut oder Haar daneben, Masken außerhalb des Kopfs und Masken im Haar; der alte Stand hatte 78 Meldungen. Pixelgenaues Wiederfinden aus dem Nachbarbild taugt hier nicht, weil jedes Bild neu gezeichnet ist. Danach `posen_quellen.txt` für `max_kaesemann` und `gesten_w4.py` neu, sonst tragen die Stand-Bilder der Gesten noch die alte Maske.

## 16. Zweite Meinung durch Codex (5. Dezember 2026)

- **Ein fremdes Modell findet andere Dinge:** Codex hat in einem Lauf vier Berichte geliefert, fast alle Aussagen stimmten. Neu waren vor allem Randfälle, die unsere Durchläufe nicht berühren: Schreibabbruch beim Speichern, Texturgrenzen im Browser, Lizenztexte im ausgelieferten Paket. Jede Aussage trotzdem gegen main prüfen und gegen `offene-punkte.md` und das Review vom 21.11. abgleichen, ein Teil war schon bekannt oder bewusst entschieden.
- **Nachgetragene Zeilen brauchen Englisch:** 17 später ergänzte Welt-4-Zeilen hatten keine englische Fassung, ohne dass eine Prüfung anschlug. `tools/skript_export.py` meldet solche Lücken jetzt als Hinweis.
- **Zweites Codex-Review (Skript und Grafik in der Tiefe):** 20 von 23 harten Befunden stimmten, keiner war vorher bekannt. Codex' „Sackgassen“ ohne Aufrufer im Spiel (Zeldinas Maßband, alte v01-Räume) waren Quellen für Werkzeuge: vor dem Löschen immer auch `tools/` durchsuchen. Die „schwächeren Gags“ sind Geschmack; nur fünf von 33 waren eine Nacharbeit wert, Codex' Ersatzideen hätten oft die Pointe gestrichen.
- **Max' Spielblatt umbauen verschiebt die Bildnummern:** `gesten_w4.py` sortiert das Blatt neu, wenn eine Geste dazukommt (Sneaker, W2-P65). Danach in dieser Reihenfolge: `tools/nacharbeit/max_halbposen.py`, die Bildnummern in `AUGE_FEST` von `tools/grafik_w4/kaesemann.py` über die alten und neuen `von`-Werte umrechnen, `kaesemann.py`, die `max_kaesemann`-Zeilen aus `posen_quellen.txt` (Bögen W4-P04/P04b unter `assets\max\quelle\welt4\posen`), `gesten_w4.py <arbeit> max_kaesemann`, dann `alles_pruefen.py --erzeugen`. Zur Kontrolle jede alte Animation nach Name mit dem Stand vorher vergleichen (pixelgleich bis auf `von`).
- **Gesten, die im Sitzen beginnen** (Landung, Sneaker), gehören in `NICHT_AUS_DEM_STAND` in `gesten_w4.py`, sonst bricht der Einbau mit „Fußlinie … statt …“ ab. `--haar` in `bew_w4.py` darf jetzt mehrfach stehen: Bei W2-P65 landete Max' Haar teils in der Hoodie-Schattenfarbe 262b44 und brauchte eine zweite Regel mit kleinerem Anteil (0,4), damit der Hoodie unberührt bleibt.
- **Raumfarben:** Grundbilder mit etwas mehr als 40 Farben nicht pauschal reduzieren; die Probe hat im Turmkeller den weichen Schein einer Bodenplatte geglättet. Nur Zustandsbilder auf die Farben ihres Grundbilds rechnen (höchstens acht eigene dazu) und Ausreißer wie die Taverne (649) auf 40: `tools/raumfarben.py`, geprüft in `alles_pruefen.py`. Neue Zustandsbilder dort in `GRUND` eintragen.
- **Fertige Blätter säubern per Skript, nicht von Hand:** Lose Reste nach dem Umrechnen (Kragen unter Fledermanns Kinn, abgerissene Stiefel) entfernt `tools/nacharbeit/fledermann_kopfueber.py` wiederholbar auf dem Spielblatt. Arbeitsstände mit Ebenen aus Aseprite kommen ab jetzt nach `assets\max\quelle\aseprite\`; bisher gab es keine einzige `.aseprite`-Datei.

## 17. Aufräumen und Teststruktur (5. Dezember 2026)

- **Klickwege Welt 4 und Finale (5.12.).** Der echte Klickweg fand vier Fehler, die kein Direktaufruf in den Tests sah: Taste Stumm blieb unsichtbar (Prop-Sichtbarkeit ignorierte genommene Gegenstände, `welt_4.gd`), das Notizbuch lässt sich nicht in die Hand nehmen (R8 ist ohne Sonnenbrille so nicht lösbar, offen), der Welt-3-Weg packte falsche Gegenstände, und die Bodenluke im Finale war nie verriegelt, weil `hotspot_bodenluke.gd` `_darf_gehen` überschrieb und die Finale-Regeln übersprang. Lehre: Regeln, die nur über `Spiel.regel("ausgang", …)` greifen, brauchen einen echten Klick im Test. Raumwechsel in Szenen mit `ankunft` abwarten, nicht mit `warte`.

- **Prüflisten nur einmal führen.** Die CI hatte eine eigene Kopie der Dokument-Prüfungen; drei neuere Prüfungen (`kaesemann_pruefen`, `raumfarben`, `ki_protokoll`) liefen deshalb nur lokal. Jetzt ruft der Job `dokumente` `tools/alles_pruefen.py` auf und die Godot-Jobs `tools/godot_tests.py`; neue Prüfungen kommen nur dort hinein.
- **Lange Godot-Läufe nebeneinander statt hintereinander.** Der Job `godot` lief 19 Minuten am Stück, davon 9 für den echten Prolog. Drei Gruppen als Matrix plus ein Sammel-Job mit dem alten Namen `godot` halten die Pflichtprüfung für main gültig und brauchen etwa 10 Minuten. Jede Gruppe importiert einmal selbst (~25 s), das lohnt sich ab etwa zwei Minuten Testzeit.
- **Klick-Durchspieltest je Abschnitt als eigener Job.** Weil jeder Abschnitt einen festen Anfangsstand in `game/tests/klickwege/anfang/` hat, müssen die Abschnitte nicht nacheinander laufen. Die Matrix liest die Abschnitte aus dem Skript (`--liste`), neue Welten brauchen keine Workflow-Änderung.
- **Projektordner ist kein Lager.** Bis 5.12. lagen dort 1,1 GB Vorschauen, Prio-1-Quellen, alte Git-Bundles und Kopien von Repo-Dokumenten. Gesichert als ZIP unter `archiv\max\claude-arbeit\projektordner-claude-2026-12-05`, Ordner geleert, Regeln in `LIESMICH.md` dort. Gemini-Ausgaben landen in `Spiele-Basis\eingang\gemini` (Vorgabe des gemeinsamen Servers) und werden danach nach `assets\max\generiert\gemini\welt-N` einsortiert; Hilfsskripte und Logs gehören nicht lose nach `Spiele-Basis\projekte`.

## 18. Dokumente pflegen (5. Dezember 2026)

- **Erledigtes streichen, nicht durchstreichen.** `offene-punkte.md` war auf 73 KB gewachsen, weil Punkte mit `~~…~~ erledigt` und langen Umsetzungsnotizen stehen blieben (P15 allein über 70 Tabellenzeilen). Erledigt heißt: Zeile löschen, Entscheidung nach `entscheidungen.md`, Historie liegt in Git. Längere Protokolle, die noch als Nachschlag taugen, kommen ins Archiv auf dem Spiele-PC (`archiv\max\docs-alt`).
- **Pläne aus der Anfangszeit aktiv beenden.** S16, P7, P12 und A10 (Retro Diffusion, erstes Sprite-Paar) standen drei Wochen als offen da, obwohl der Weg längst ein anderer war. Wenn sich ein Werkzeug oder Ablauf ändert, im selben PR die alten Punkte als entfallen eintragen.
- **Ein Review ist fertig, wenn alle Paket-Status stimmen.** Die Übersicht der Arbeitspakete zeigte noch „Teil erledigt“, als alles gemergt war. Beim Abschluss einer Prio die Status-Zeilen in Übersicht und Paket-Dateien mitziehen.

## 19. Grafik-Reste (5. Dezember 2026)

- **Erst den Bestand prüfen, dann Gemini.** Von zwölf „offenen“ Shots brauchten nur zwei neue KI-Bilder (Mitbringsel-Bogen, Wenden). PF-F05 und W4-P10 waren durch andere Grafik abgedeckt, W4-F30 längst im Spiel, W2-P17 hatte einen fertigen Streifen auf E:. Gemini kostete 0,28 $ von 3,50 $.
- **Gemini liefert manche Bögen gar nicht.** Der Spül-Bogen des Roboters kam fünfmal leer zurück (andere Wörter, andere Vorlage). Schneller war: eine vorhandene Pose des eigenen Blatts umbauen (Lesepose ohne Zettel, Teller und Schwamm per Code). Nach zwei leeren Antworten den Code-Weg prüfen.
- **Unbrauchbare Effekt-Bögen durch Code-Effekte ersetzen.** Podest (Preise wechseln je Bild) und Tor (Pfeiler doppelt) bleiben gemalt; ein Lichtband im Shader (`glanz`) und eine weiche Hintergrund-Überblendung erzählen dasselbe ohne Sprünge. Die Band hinter der Quotensäule klatscht mit zwei Armen in Silhouettenfarbe statt eines Bilds, das alles verdeckt.
- **Bildnummern sind kein Schlüssel.** `kaesemann.py` führte Augen-Ausnahmen nach Bildnummer in max.png; jede neue Geste verschob sie. Jetzt nach (Bewegung, Bild), und die eigenen Gesten des Käsemanns bleiben bei einem neuen Lauf erhalten. Wer ein Figurenblatt umbaut, von dem andere Blätter abgeleitet sind, danach `alles_pruefen.py` laufen lassen (dort fiel es auf).
- **Requisiten aus Gemini-Gesten bekommen Hautfarbe.** `bew_w4.py` rechnet auf die Figurenpalette; Ei, Sack und Zelle wurden hautfarben. `--zusatzfarben` mit den Goldtönen hält sie; rote Pixel am Hals (Schuhfarbe) räumt `hals_ohne_rot` weg.
- **Einzelbilder vergrößert ansehen, nicht nur das GIF.** Wilmas Lasso, Käsemanns Wurfhand und Toadis Lauf (drei Bilder mit einem Bein) waren erst in der Vergrößerung je Bild eindeutig. `beine_pruefen.py` hatte Toadi schon als Fehler gemeldet.
- **Sehr große Begleiter passen nicht in kleine Innenräume.** Die XXL-Ziege ist bis 330 px breit; in Taverne, Schmiede, Laden und Klassenzimmer gibt es keinen Platz, der nichts verdeckt. Sie wartet dort draußen; mit kommt sie nur in Räume mit Marker `xxl`.

## 20. Sprachprüfung vor der Vertonung (6. Dezember 2026)

- **Zwei Prüfer finden Verschiedenes.** Claude fand vor allem Sprech-Probleme (225 Zeilen mit Ziffern, Kürzeln und Großbuchstaben, „dry“ als Dauerton, Hinweisstufen ohne Anweisung). Codex fand sieben echte Handlungsfehler (Amboss auf dem falschen Kanal, Sphinx kennt das Handy, Kruste zu früh). Bei großen Textprüfungen beide laufen lassen und danach vergleichen.
- **Ein Wort für die Betonung braucht Wortgrenzen.** Der erste Treffer von „Ei“ lag in „Einzige“, „wen“ in „wenn“. Betont trifft jetzt nur ganze Wörter, `Wort#N` wählt das N-te Vorkommen, die Prüfung warnt bei Mehrfachtreffern.
- **Bildschirmtext und Sprechtext trennen.** „1988“, „K3“, „Dr.“, „M.U.T.T.I.“ oder WÖRTER IN GROSSBUCHSTABEN liest das Modell unberechenbar (Jahreszahl oder Ziffern, buchstabiert oder gebrüllt). Die Spalte Sprechtext schreibt aus, was gemeint ist; Lautstärke kommt aus der Anweisung, nicht aus der Schreibung.
- **Erzähler-Zeilen werden nie vertont.** Die rufende Kuckucksuhr stand als NAR im Skript und wäre stumm geblieben. Alles, was im Spiel hörbar sprechen soll, braucht einen Sprecher mit Kürzel.

## 21. Leben in Figuren und Räumen ohne neue Bilder (9. Dezember 2026)

- **Popochiu schaltet `_process` der Figuren ab** (`PopochiuCharacter`, nur beim Hinschauen an). Eigene Takte in
  `CQFigur` laufen über einen `Timer` am Sprite, nicht über `_process`.
- **Popochiu räumt beim Raumwechsel alle direkten Kinder einer Figur ab, deren `owner` nicht die Figur ist**
  (`exit_room`). Ein Kind, das bleiben soll (Schatten), bekommt `owner = self`; Kinder des Sprites bleiben ohnehin.
- **Effekte erst nach ihrer Startpause prüfen.** Partikel, Glitzern, Regen und Flackern beginnen 4 bis 10 s nach dem
  Betreten. Wer nach 1 s aufnimmt, sieht nichts und sucht einen Fehler, den es nicht gibt (`CQ_VORLAUF=11`).
- **Eine Linie mit 1 px Breite (`Line2D`) zeichnet der Renderer nicht zuverlässig.** Der Regen-Effekt war seit P16
  unsichtbar; der gemalte Regen im Wolkenbild hat es verdeckt. Kleine Formen als `Polygon2D`, und im Spiel nachmessen
  (Pixel an der Stelle des Knotens), nicht nur prüfen, ob der Knoten existiert.
- **`glanz` auf fast weißen Stellen sieht man nicht.** Ein Lichtband, das zu Weiß mischt, ändert weiße Glühbirnen
  kaum. Für ein Lauflicht die Birnen außerhalb des Bands abdunkeln (bernsteinfarben, `dunkel`), nicht grau: grau
  wirkt wie kaputte Birnen.

- **Treppen nach dem Weg takten, nicht nach der Zeit, und die Füße rechnen statt schätzen.** Mit Zeittakt passte
  die Phase der Beine nie zu den Stufen. Bewährt: Bild aus der Position auf der Stufe wählen (ein Schritt je Stufe,
  Aufsetz-Bild an der Kante), den Körper schon vor dem Aufsetzen auf die neue Stufe heben, und zum Prüfen je Bild
  die Schuhposition aus dem Sheet gegen die Trittfläche rechnen (Protokoll x, Bild, Sprite-Versatz). Vorher prüfen,
  ob das Knie im Sheet überhaupt eine Stufenhöhe schafft (Max: 14 px Hub gegen 18 bis 29 px Stufe).
- **Treppen-Sheet aus der Stufengeometrie rechnen, nicht aus einem Gang-Clip.** Ein Gang-Rig stellt beide Füße
  auf eine Fußlinie; auf Stufen muss der aufsetzende Fuß eine Stufe höher stehen. `tools/lauf_rig/treppe_rig.py`
  setzt die Knöchel per IK auf Stufen (Schwungfuß über Stützpunkte, die Spitze und Ferse frei von den Kanten
  halten), und der Raum hängt den Körper je Bild an den Standfuß (Tabelle aus dem fertigen Blatt). Abwärts braucht
  einen eigenen Gang. Bei Max ist die Stufe halb so hoch wie das Bein: hohe Knie sind dort richtig.

## 22. Animationsprüfung und Umsetzung (9. und 10. Dezember 2026)

- **Werte, die ein Takt jedes Bild neu setzt, gehören in den Takt.** Der Kontaktschatten stand richtig auf `boden`,
  `_stand_takt` überschrieb ihn aber alle 50 ms. Bei neuen Feldern aus `figuren_stand.json` prüfen, wer die Stelle
  später noch schreibt.
- **Ganze Figurenbögen als Raumeffekt: `bilder` muss die Breite glatt teilen.** Der Fächerwedler lief mit 8 statt 18
  Bildern und zeigte zwei Figuren mit gestrichelten Konturen. Eine Rechnung über alle `art: bild` (Breite / bilder
  = Zellbreite aus dem Figuren-JSON) findet so etwas in Sekunden.
- **Rig-Tabellen nachmessen, nicht nur nachrechnen.** Die Treppentabelle stimmte mit dem Plan, aber nicht mit dem
  Bild: Die Spitze lag in der Rechnung auf Knöchelhöhe (die Sohle 15 px tiefer fehlte), das Bein war beim Aufsetzen
  länger als erlaubt (IK streckt nur bis L1 + L2), und `bob: huefte` schiebt den ganzen Streifen um einen festen
  Betrag. Prüfen: je Bild die sichtbare Schuhkante gegen die Tabelle (Abweichung jetzt höchstens 3 Sheet-px).
- **Bogen mit fester Scheitelhöhe nicht als quadratische Bézierkurve rechnen.** Der Mittelpunkt traf die Höhe nur
  bei k = 0,5; bei ungleich hohen Stellen flog die Figur höher. `CQFigur.bogen_y` legt den Scheitel genau auf die
  Höhe.
- **Codex als Zweitprüfer lohnt bei Code-Logik.** Gefunden hat Codex vor allem Laufzeitfehler (Mund überschreibt
  Redegesten, Schleifen ignorieren `start`, Ambiente lost `_hintergrund` aus, Ton vor dem Kameraschwenk), die eine
  Bildanalyse nicht sieht. Umgekehrt fand die Bildanalyse Sheet-Fehler, die Codex ohne Spieltest nicht sehen kann.
- **Gänge nach vorn/hinten aus dem vorhandenen 3D-Modell rendern, nicht neu kaufen.** Max' Rückengang hatte vier
  gemalte Posen doppelt, die Kontaktposen breit wie ein V. Das Meshy-Modell mit Gang lag schon vor; von hinten
  gerendert (`tools/lauf_rig/hinten_rendern.py`, `pip install bpy` reicht in der Cloud, Workbench braucht
  `libegl1` und xvfb-run) gibt es acht echte Bilder für 0 Credits. Ein zweiter Pass mit Seitenfarben aus den
  Bein-Gewichten trennt linkes und rechtes Bein; jedes Bein für sich pixeln und umranden, das näher an der Kamera
  liegt vorn (`tools/nacharbeit/max_rueckengang.py`). Den Standfuß an der Sohlenzeile ausrichten, nicht am
  theoretischen Boden des Renders, sonst schwebt die Figur 2 bis 4 px. Meshy setzt die Füße 35 bis 50 Grad nach
  außen: vor dem Rendern die Unterschenkel um ihre Längsachse eindrehen (am Oberschenkel kippt das Knie). Der
  Meshy-Schuh ist von hinten schmal und hoch; den stehenden Fuß als gemalten Schuh einsetzen, sonst „passt der
  Schuh nicht“ (Sebastian), und das Weiß der Sohle zeigen. Flache Jeans wirken glatt: dunkle Stellen der
  Textur als kurze Faltenstriche übernehmen.

## 23. Parallax-Ebenen mit Nano Banana 3 (10. Dezember 2026)

- **NB3 zerlegt fertige Pixel-Hintergründe pixelgenau.** Ausschnitt 640×360 doppelt vergrößert, zwei Aufrufe über
  `gemini-bild` (Modell `gemini-nano-banana-3`, 2K): einmal „nur Vordergrund, echtes Alpha, exact original position
  and size“, einmal „nur Hintergrund, verdeckte Stelle aufgefüllt“. Versatz 0 px, Farbfehler unter 2/255. Der MCP
  speichert nur das erste Bild, also je Ebene ein Aufruf. Kosten etwa 0,05 $ je Bild (2K), das Protokoll schreibt 0
  (kein Stückpreis im MCP für NB3).
- **Vom Modell nur Maske und Füllung nehmen.** Sichtbare Pixel bleiben Original; nur die verdeckten Stellen kommen
  aus dem aufgefüllten Bild, auf die Farben des Raums gerechnet (`tools/parallax_ebenen.py`). Die Originale liegen
  unter `assets\max\quelle\ebenen`, damit ein zweiter Lauf nicht vom schon aufgefüllten Bild ausgeht.
- **Was hinter dem Vordergrund wächst, gehört in den Hintergrund.** Im Zauberwald hatte NB3 einen Farn hinter dem
  Stamm mit in die Ebene gelegt; beim Scrollen wirkte er abgeschnitten (Sebastian). Im Prompt ausdrücklich nennen,
  was nicht dazugehört, und Halbes per NB3-Edit ergänzen, nur die geänderte Stelle einsetzen.
- **Am Bildrand abgeschnittene Ebenen am eigenen Rand verankern.** Liegt eine Ebene an beiden Rändern (Felsen,
  Wolken), in Gruppen teilen (`teile`, `anker: links/rechts`): an ihrer Kamera-Endstellung liegt sie wie gemalt,
  es entsteht keine Kante. Gras am rechten Rand wanderte sonst über die Kiste.
- **Klickbares in der Ebene mitnehmen.** Alter Baum, Rankenende und Filmkamera sind Props oder Hotspots: `mitnehmen`
  schiebt ihre Klickfläche mit, `effekte` (Eichhörnchen, Aufnahmelicht) ebenso.
- **Publikum und Gras mit `baseline` sortieren.** Ohne Baseline lag die Ebene vor allen Figuren und verdeckte Max am
  Startpunkt der Sitcom-Küche (y 314). Baseline 300 lässt Figuren auf der Bühne davor stehen.
- **Himmel als ferne Ebene braucht keinen Überstand.** Mit negativem Faktor (läuft mit der Kamera mit) und Anker
  links bleibt der sichtbare Ausschnitt immer innerhalb des Bilds. Der Hintergrund bekommt dort Alpha 0, auch alle
  Varianten aus `hintergrund_nach`.
- **Prüfen im Spiel:** `game/tests/werkzeuge/parallax_aufnahme.gd` fährt die Kamera über den Raum (mit allen Figuren)
  und speichert jedes Bild; bei 640 breiten Räumen 12 s Zeitraffer (Nebel).
  `stand=X` nimmt einen Zeitraffer an einer Stelle auf, `leben` schaltet die Ruhe-Schleifen der Figuren ein.
- **Nur den Himmel wandern lassen, nicht Hügel und Wege (Sebastian, 2. Runde).** Am Dorfplatz rutschten die Wege
  von ihren Anschlüssen weg und die Anschlagtafel schwebte, weil NB3 die Hügel zur fernen Ebene zählte. Jetzt
  (`nur_himmel`) gilt als fern nur, was vom oberen Rand aus zusammenhängend Himmel ist, dazu ausdrücklich das
  Luftschloss samt Wolke (`himmel_zusatz`, `himmel_kalt`: dort alles Kühle, das Spitzdach davor bleibt vorn).
  Aufgefüllt wird die ferne Ebene nur aus hellem Himmel, sonst ziehen graue Wolkenränder Streifen.
- **Treibender Nebel nur aus Nebelpixeln.** Im Spukhaus lagen Treppenpfosten und Türunterkante mit in der
  NB3-Nebelebene und flimmerten beim Treiben. `nur_gruen` lässt nur grüne Pixel treiben, `ohne` hält den Nebel an
  der Treppe ganz fest.
- **Figuren in Popochiu-Szenen verschieben.** Die Figurenplätze im Layout (`figuren:`) gelten nur beim ersten
  Anlegen; danach stehen sie in `game/game/rooms/<raum>/room_<raum>.tscn` und müssen dort mitgeändert werden.
- **Hintergrund-Rede aus vorhandenen Bildern.** Cicero redet auf der Agora ständig (Mund und Arme): eine
  Ruhe-Schleife aus talk, rede und reden_pose (`tools/hintergrund_rede.py`, RUHE in `gesten_welt_2.gd`).
  Nur aus vorhandenen Bildern wirkte es nach einer halben Minute gleichförmig (immer derselbe Arm); drei
  Redegesten aus einem NB3-Posenbogen (`tools/nacharbeit/quellen/cicero_redegesten.png`, Einbau über
  `tools/animation_einbau.py`) brachten die Abwechslung. Achtung: `animation_einbau.py` legt das Blatt neu
  an; danach `alles_pruefen.py --erzeugen`, sonst zeigen die Mundstufen auf alte Bildnummern.
- **3. Runde Dorfplatz (Sebastian markierte Stellen im Screenshot):** Ein Weg, der hinter einem Haus endet,
  „verschwindet“; ein Pfosten, der im Gras hinter dem Platz endet, „schwebt“; ein Schloss knapp über den
  Dächern wirkt nah, auch wenn es mitwandert. Behoben mit NB3-Flicken (`flicken`, nur geänderte Pixel) und
  `fern_klein` (Schloss kleiner, höher, im Himmelsdunst; leerer Himmel per NB3 für Maske und Füllung).
  Schneller wäre gewesen, gleich nach einem markierten Screenshot zu fragen.
- **Gegenstände im Posenbogen an eine Hand binden.** Im ersten Cicero-Bogen wanderte die Rolle in die erhobene
  Hand und „erschien einfach“ (Sebastian). Im Prompt festlegen, welche Hand den Gegenstand hält, und das im
  Prüfbild gegen den Stand ansehen.
- **Atmen und Raumlicht:** Die Atem-Kopie hatte kein Material und wurde in getönten Räumen (Spukhaus,
  Dorfplatz) heller gezeichnet als die Figur, die Figuren „wechselten die Farbe“. Jetzt läuft sie durch
  denselben Shader (`cq_figur.gd`).
- **Nach Bildänderungen vor der Aufnahme importieren** (`godot --headless --import --path game`): sonst zeigt
  `parallax_aufnahme.gd` noch die alte Textur.
- **Merge nach dem Referenzen-Lauf:** Der Bot-Commit aus `referenzen.yml` sperrt den Merge („required status
  checks are expected“). Ein eigener Commit danach lässt die Pflicht-Checks neu laufen, dann geht der Merge.

## 24. Englische Vertonung vorbereiten (10. Dezember 2026)

- Fish Drama 3 rechnet nach UTF-8-Bytes der ganzen Anfrage, also mit `[Anweisung]`, `<emphasis>` und jedem Versuch. Gemessen: genau 10 $ je Mio. Bytes im Aktionspreis. Die alte Schätzung nach Zeichen lag deshalb um die Hälfte zu niedrig; `vertonung.py` rechnet jetzt in Bytes (`preis_je_mio` in `stimmen.yaml`).
- Eine Stimmprobe geht am billigsten über den Fish-MCP (`text_to_speech`, ein paar Cent für acht Figuren). Die Audio-Links (`platform.r2.fish.audio`) sind in der Cloud und in der PC-VM gesperrt, also nur als Link an Sebastian schicken.
- Die deutsch entworfenen Stimmen tragen auch Englisch; neue Entwürfe waren nicht nötig.
- Betonung in mehrblasigen Zeilen: Die Wortwahl braucht den Text aller Blasen, nicht nur der ersten. Eine Liste nur mit der ersten Blase führte bei 371 Zeilen zu falschen Wörtern.
- Fehler gefunden: Ein Sprechtext mit `//` auf der Zeilen-ID wurde für die erste Blase ganz gesprochen (beide Teile). Behoben in `sprechtext()`; betroffen war im Deutschen nur W3_HINT_PIX_1020.


## 25. Grafik- und Animationsfunde der Prüfung umsetzen (12. und 13. Dezember 2026)

- **Gang einer Figur mit langem Mantel oder weiter Hose:** Ein Teile-Rig mit neu gezeichneten Beinen passte nie zum Stand-Bild (Hose anders, Bund schloss nicht ab). Gut ging erst `tools/lauf_rig/scher_gang.py`: Das nahe Bein kommt pixelgenau aus dem Stand, das ferne ist eine abgedunkelte Kopie, beide werden um die Hüfte geschert. Eine Trennlinie zwischen den Beinen ist nötig, sonst wirkt es wie vier Beine. Runder wurde der Gang mit Knieknick, leichtem Wippen und 12 statt 8 Bildern bei gleicher Schrittdauer.
- **`prueffunde_animation.py` setzt jeden berührten Bogen auf den Grundstand zurück.** Spätere Läufe deshalb als Zellenstreifen in `tools/nacharbeit/quellen/rig_zellen/` ablegen und im `nr_<n>` wieder einsetzen; danach immer `tools/schritt.py`.
- **Gemini-Nachmalungen:** Nur den geänderten Ausschnitt mit der Palette des Bogens einsetzen. Der Maskenkasten darf keinen negativen Index bekommen, sonst bleibt die Maske leer und nichts ändert sich.

## 26. Offene Funde, Phase 1 (13. Dezember 2026)

- **Neue UI-Schlüssel:** Nach Änderungen an `docs/uebersetzung/ui.csv` erst `godot --headless --path game --import`, sonst zeigen Bildschirmfotos und Tests den rohen Schlüssel (`UI_OPT_SPRECHERNAME`).
- **Symbole in Überlagerungen:** Wer `item.texture` direkt zeigt (Reisetasche, Hebel, Fundkiste), muss vorher `aussehen_anpassen()` rufen, sonst erscheint das Platzhalter-Symbol aus der Szene.
- **Optionale Vorstufen im Gespräch:** Zeilen, die auf eine freiwillige Handlung anspielen (Tonne, Schnuppern), brauchen einen Schalter; die Prüfung fand zwei solche Stellen erst über das Gesamtskript.
- **Referenzen-Bot und Pflichtchecks:** Der Commit des Workflows „Screenshot-Referenzen erneuern“ löst die drei Pflichtchecks nicht als eigene Läufe aus; GitHub lehnt den Merge dann mit „3 of 3 required status checks are expected“ ab. Danach braucht der Zweig noch einen eigenen Commit mit echtem Inhalt.
- **Stufe C, Augen und Zwischenbilder:** Augen je Bewegung einmal wählen und mit dem Kopfversatz in alle Bilder stempeln, sonst flackern sie. Gemini-Zwischenbilder mit neuem Gesicht nur mit dem Kopf aus dem Nachbarbild übernehmen. Neue Max-Bilder können lose Käsemaskenteile erzeugen: `kaesemann_pruefen.py` nach jedem Lauf.
- **Schuhe in Gängen (Fund 862, vier Runden):** Pixelweise Umfärben (Umschlag kürzen, Sohle beige) hat die Form der Gangschuhe nicht an den Stand angeglichen; Sebastian sah in jeder Runde „andere Schuhe“. Was half: Gemini auf dem Bildstreifen der ganzen Bewegung, Stand-Schuh vergrößert als zweite Vorlage, nur die Schuhe neu. Beim Zurückrechnen Mittelpunkt-Abtastung statt BOX-Verkleinerung (sauberere Pixel), dann nahes Bein hell und fernes dunkel nach den Jeans des Originals, Rand zur Luft als Kontur. Gegenstände vor dem Fuß (Eimer) ganz mit Umriss darüberlegen, nicht nur die unverdeckten Pixel. Die Schrittmessung reagiert auf neue Sohlen: Wert in `schritt.py` FEST halten.
- **„Mehrere Beine“ im Gang (Runde 6 zu 862/1288):** Der Eindruck kam nicht von der Beinstellung, sondern von langen senkrechten Konturlinien im Inneren jedes Hosenbeins, 1-px-Splittern der fernen Hose außen am nahen Bein und Häkchen am Rand. `_beine_klar()` in `stufe_c.py` lässt je Bein nur den Umriss, die Naht zwischen nah und fern und kurze Falten bis 3 px stehen. Prüfen in 8–10facher Vergrößerung mit Pixelkarte, nicht nur im GIF.
- **Gemini malt Muster nicht treu nach (Opa-Hausschuhe):** Das Karomuster der Stand-Schuhe wurde im Gemini-Gang zu „Texturmatsch“. Besser den Stand-Schuh selbst als Stempel nehmen und je Bild per Deckungssuche (Lage, Neigung als Spaltenversatz) einsetzen. Statische Teile wie eine hängende Hand an das Bein binden, das sich darunter bewegt, sonst schwebt sie.
- **Seitengänge nicht in Stufe-C-Runden flicken (862/1288/852, sieben Runden):** Pixelkorrektur am Teile-Rig-Gang (Umschlag kürzen, Innenlinien weg, Gemini-Schuhe, Stand-Schuh als Stempel) und danach ein Neuaufbau aus dem Seiten-Render der 3D-Modelle (Beinlage aus der Klassenmaske, Stand-Schuh per RotSprite nach Fußneigung gedreht, Opa-Hand mit Ärmelende) haben Sebastian nicht überzeugt: Fuß und Bein passten nicht zueinander, Opas Hand hing weiter ohne Arm, Beine und Oberkörper passten nicht. Direkt aus dem Render gefärbte Schuhe waren bei Spielgröße zu klein und grob. Ergebnis: Gänge auf den Stand vor Stufe C zurück (Sebastian 13.12. 18:50), eigener Punkt mit neuem Verfahren, das zuerst an EINEM Bild überzeugen muss. Werkzeuge und Zwischenstand liegen im Projektordner `offene-funde-2026-12-13/stufe-c/runde7/werkzeug/` (seite_rendern.py für bpy-Seitenrender, render_gang.py, Klassenmasken). Lehre: Nach zwei Runden ohne Fortschritt an einem Gang das Verfahren wechseln oder die Entscheidung vorlegen, statt weiter zu flicken.

## 27. Stufe C, Welt 1 und Anfang Welt 2 (13. Dezember 2026)

- **Erst prüfen, ob eine Bewegung im Spiel läuft.** Bei der Maklerin gingen zwei Runden in `reden_pose`, die im Spiel nie vorkommt (ihre Redegeste ist `notieren`, siehe `tools/reden_gesten.py` und `game/skripte/gesten_welt_N.gd`). Vor dem Zeigen die Liste der tatsächlich genutzten Bewegungen nennen.
- **„Dritte Hand“:** Jede Hautfläche einem Arm zuordnen, bevor man ändert. Im Stand der Maklerin halten zwei Hände den Block (nahe von unten, Finger der fernen am Rand). Hebt sie den fernen Arm, bleiben dessen Finger als dritte Hand stehen. Teile aus dem Stand umzukopieren half nicht, erst das Entfernen der fernen Finger (`_brett_eine_hand`).
- **Gemini-Sprechmund mit Zahnreihe wirkt wie Lachen.** Ein kleiner offener Mund mit geradem Mundwinkel, von Hand aus dem geschlossenen Kopf gezeichnet, liest sich als Sprechen.
- **Redegesten mit Satz („mit“) stehen ohne Mundbewegung.** Wer beim Reden eine Geste macht, braucht eine eigene Fassung mit wechselndem Mund (`notieren_reden`); die stille Warte-Geste behält den geschlossenen Mund.
- **Arm-Wechsel bei Zwischenbildern:** Gemini lässt beim Umbau eines Arms gern den alten stehen (drei Arme). Zweiter Schritt im selben Bild: „exactly TWO arms“, den überzähligen ausdrücklich benennen. Vorher prüfen, welche Bilder überhaupt falsch sind (bei Archimedes war es nur eines).
- **Umrissfarbe je Figur verschieden** (Toadi (36,33,61), Goblin (24,20,37)): Gemini-Einsätze am Rand mit der Umrissfarbe der Figur schließen, nicht mit einer festen.
- **Gegenstand wechselt die Hand oder kommt aus dem Nichts:** Beim Prüfen jeder Geste fragen, wo ein gehaltener Gegenstand im Stand ist (Buch des Touristen, Stift hinter dem Ohr des Schreibers). Springt er beim Übergang, braucht es ein Zwischenbild (Gemini aus Stand und Zielbild, nur die Arme einsetzen).
- **Teilweise neu gezeichnete Gesten:** Bei Nebet war in den Gestenbildern nur der Unterkörper eine andere Zeichnung als im Stand (breiterer Rock, Schürze ohne Flecken). Vor dem Zeigen Stand und Gestenbild übereinanderlegen und alles, was sich nicht bewegen soll, aus dem Stand übernehmen.
- **Füße nicht als Polygon nachzeichnen.** Ein gezeichneter Spitzfuß las sich nicht als Fuß. Besser den vorhandenen Fuß ums Sprunggelenk drehen (8-fach vergrößert, Mitte abtasten), Innenlinien durch Haut ersetzen und den Umriss neu ziehen (`_drehen` in `stufe_c_welt2.py`). Gemini änderte den Fuß bei „nur den Fuß ändern“ gar nicht.

## 28. Stufe C, Welt 3, 4, Finale und übergreifend, Cloud-Teil (14. Dezember 2026)

- **Erst sortieren, dann flicken.** Von rund 150 Funden in Welt 3, 4 und Finale war nur gut ein Drittel per Pixel lösbar (Bildfolge, Teile aus dem Stand, Farben, Startpunkte). Wo ein Gegenstand die Hand wechselt, eine Zwischenpose fehlt oder ein Bild ganz anders gezeichnet ist (Kommissar, Zappmann), gleich auf die Gemini-Liste setzen statt zu flicken.
- **Unterkörper aus dem Stand** ist bei Gesten, in denen nur Arme und Kopf arbeiten, der schnellste saubere Fix (Oma, Zeldina, Mutter, Modell 08/15): Zeile festlegen, ab der alles aus dem Standbild kommt, und am GIF prüfen, dass die Naht nicht springt.
- **Startpunkte zusammen mit den Szenen ändern.** `tools/godot_raeume.py` schreibt nur `game/daten/raeume/*.json`; der Startmarker steht zusätzlich in `room_<id>.tscn`. Der Bau mit `--cq-bauen` schreibt dabei viele Standard-Eigenschaften in die Szene, darum nur die `position` des Markers `Start` ändern. Danach Raumbild im Spiel ansehen: Die Kamera folgt Max, der Ausschnitt verschiebt sich mit.
- **GDScript-Fehler fängt `alles_pruefen.py` nicht.** gdformat und gdlint waren grün, Godot brach trotzdem ab („Cannot infer the type of x“ bei `for dx in [...]`, und `Props/Background` ist ein PopochiuProp, kein Sprite2D). Nach jeder .gd-Änderung `tools/godot_tests.py` oder den Bildschirmtest laufen lassen.
- **Ein Icon mit heller Kontur ist nicht immer ein Fehler.** Die Sonnenbrille mit dunkler Außenkontur verschmolz zu einem Fleck; vorher in Inventargröße ansehen, dann entscheiden.
- **Gewachsene Bögen brauchen „spalten“.** `anhaengen()` hängt bei vollem Bogen eine Zeile an, schrieb aber `spalten` nicht in die JSON. `cq_figur.gd` rechnete dann alle Bilder in eine Zeile und zeigte 14 Figuren doppelt übereinander (Nebet, Schreiber, Schwan, Klon u. a., seit PR 131/132 auf main). `Bogen.speichern()` setzt `spalten` jetzt selbst. Beim Prüfen im Raum nach jedem neuen Bild auf doppelte Figuren achten; lokal nach Bildänderungen `godot --headless --path game --import`, sonst zeigt Godot die alte Textur.

## 29. Stufe C, Welt 3, 4 und Finale mit Gemini-Bögen (19. Dezember 2026)

- **Einpassen statt von Hand ausschneiden.** `tools/nacharbeit/gemini_einpassen.py` stellt den Magenta-Hintergrund frei, teilt Posenbögen in Spalten, sucht den Maßstab über die Deckung mit einer Bezugszelle und setzt die Figurenpalette. Die Aufträge stehen als Tabelle in `stufe_c_w34_quellen.py`; so lässt sich jede Pose mit anderem Maßstab oder anderer Fußlage neu rechnen, ohne am Bild zu malen.
- **Kopf aus dem Stand.** Gemini zeichnet Gesichter jedes Mal etwas anders. Bei fast allen Gesten springt der Kopf nicht mehr, wenn die Kopfzeilen aus Stand oder altem Bild übernommen werden (`_kopf_rein`, `_kopf_auf`); Mund und Kinn mitnehmen, sonst fehlt der Mund (Orakel-Oma).
- **Zustandswechsel als eigene Figurfassung.** Moderwort ohne Stab, mit Kochlöffel und Zeldina mit Stab sind eigene Figuren-JSON/PNG, der Raum schaltet mit `grafik_laden(variante)` um. Danach `mund_kurve.py` (Mundstufen) und `stand_masse.py` neu laufen lassen.
- **Gemini legt gern Dinge dazu oder weg** (Krone auf dem Löwen, Mikrofon beim Erzähler fehlt, Box auf dem Boden statt gereicht). Solche Posen nicht einbauen, sondern mit Grund zurückstellen; ein Drittel der B-Posen passte nicht.
- **PixelLab (Paket 4, 21.12.2026).** Skelett aus dem GIF (Weg A) hält Größe, Gesicht und Kontur des Stands; Requisiten in der Hand (Drehbuch, Stempel) werden dabei matschig oder schweben. Für solche Gesten besser Weg C: Anfang und Ende als echte Spielbilder festhalten (z. B. Ende = erstes Bild des folgenden Gangs), 8 Bilder kosten 1 Generierung. Vorher nachsehen, aus welcher Pose die Geste im Spiel startet (`folge`, vorige Geste): Erzähler `drehbuch_zurueck` beginnt am Boden, nicht im Stand. Verwischte Hände kommen von der Aktionsbeschreibung („Rad drehen“ malt einen Griff); „bare hand, holding nothing“ in die Beschreibung schreiben.


## 30. GIF-Überarbeitung, Block 1 (20. Dezember 2026)

- **Palette je Animation wählen.** `tools/nacharbeit/g1_quellen.py` kann die Farben des Figurenbogens nehmen oder eine eigene Palette aus dem GIF. Wo Gemini die Figur in anderen Tönen malt (Archimedes' Haar weiß statt blaugrau), springt der Wechsel Stand → Animation ohne Stand-Palette sichtbar; beim Schmidt-Gang dagegen gab die Stand-Palette Kritzel in Hose und Pantoffeln. Gezieltes Umfärben einzelner Teile (Beamten-Sandalen braun → blaugrau) machte geschlossene Gemini-Schuhe zu Klumpen; dann die GIF-Farbe lassen.
- **Maske ohne Öffnen.** Das übliche Öffnen der Magenta-Maske frisst 2-px-Linien (Zirkelbeine, Stiele). Stattdessen Magenta-Kanten über den Farbton ausschließen und nur das größte Teil behalten; Gegenstände in anderen Farben (Bananenschale) gezielt dazunehmen.
- **Fußlinie fest, kein Bild darunter.** Das Bezugsbild steht auf der Fußzeile des Stands; liegende Figuren zeichnet Gemini tiefer, die werden bis auf die Fußlinie angehoben.
- **Folge statt Schnitt.** Wenn Gemini anders beginnt als der Stand (Archimedes erst aufrecht, am Ende gebeugt), die Folge rückwärts ab dem stand-ähnlichen Bild laufen lassen. Schleifen (Rennen, Wischen, Pickel) über die Deckung der Masken suchen (Bild n+L ≈ Bild n) und Rückwege rückwärts abspielen.
- **Struktur kommt aus den Linien, nicht aus der Palette** (Sebastian: Bewegungen gut, Gesichter und Haare verwaschen). Zeichenlinien des GIFs per Black-Hat vor dem Verkleinern finden und als Linie setzen, Helligkeit leicht nachschärfen, nicht glätten. Linien auf weißem Haar oder Stoff in einem mittleren Blaugrau wie im Stand, sonst wird weißes Haar zu Krümeln. Kleine, weiche GIF-Figuren (Heureka) brauchen eine niedrigere Linienschwelle. Ein Histogramm-Abgleich je Kanal färbte alles graublau und fiel weg.
- **Kopf aus dem Stand, der GIF-Bewegung folgend.** Wo das Gesicht im Profil bleibt (Dr. Werbepause), den Stand-Kopf je Bild an der besten Lage und Neigung (Suche über ±30°, beim Sturz ±45°) einsetzen und abstehende GIF-Strähnen im Ring darum entfernen. Nicht bei Gesichtern von vorn (Sturz ab Aufprall) und nicht, wo ein Arm vor dem Kopf liegt (Archimedes kratzt sich): dort fehlt der Arm danach.
- **Füße aus dem Stand**, wenn sie im GIF stillstehen, Gemini aber die Schuhe umfärbt (Beamter); Gegenstände des GIFs (Schriftrolle) darüber legen, Löcher unter der alten Rolle mit der nächsten Fußfarbe füllen.
- **Schwarze Linien nur, wo der Stand schwarze hat.** Bei Archimedes waren schwarze Black-Hat-Linien „viel zu viel Schwarz“; Linien in einer dunkleren Stufe des Untergrunds (Haut → Braun, Stoff → Blaugrau) passen zum Stand. Beim eingesetzten Stand-Kopf Gesichtsreste des GIFs unter dem Kinn zu Haut machen (sonst zwei Gesichter). Augenweiß in die Palette nehmen, wenn das GIF große Augen hat; verwischte Einzelbilder aus der Folge nehmen.
- **Wenn Gemini das Gesicht anders zeichnet als der Stand (Archimedes), hilft kein Umfärben:** drei Runden Linien/Haarfarbe brachten nichts. Den Stand-Kopf je Bild mit Lage und Neigung einsetzen; Arme vor dem Kopf aus dem GIF zurückholen (Haut, die im Vergleichsbild mit gesenktem Arm keine Haut ist), Arme neben dem Kopf über Hautflächen, die weit über den Ring hinausreichen. Bei Gesichtern von vorn (erschrockener Werbepause im Sturz) den GIF-Kopf lassen, sonst bleiben Reste eines zweiten Gesichts am Hals.

## 31. GIF-Block 1 mit PixelLab (21. Dezember 2026)

- **PixelLab bewegt den gezeichneten Sprite, statt ihn neu zu malen.** Mit `animate_with_skeleton_v3` (Stand als erstes Bild, Skelett je Bild) bleiben Gesicht, Haar und Konturen wie gezeichnet. So springt beim Wechsel Stand → Animation nichts mehr (Archimedes). Kosten: 4–14 Bilder = 3 Generierungen, Skelettschätzung 1 je 8 Bilder.
- **Skelette aus dem GIF sind ein Anfang, keine Pflicht.** Beim Gepard trug die Schätzung auf GIF-Bildern, bei Archimedes nicht (Kratzarm falsch zugeordnet). Dort Körper = Stand-Skelett und nur Arm und Kopf von Hand setzen; die Skelette vor dem Erzeugen über das Standbild zeichnen. Liegt die Hand vor dem Gesicht, verdeckt sie es: Ellbogen über Augenhöhe, Hand auf den Scheitel.
- **Ein Zielskelett allein reicht nicht für eine ganz andere Pose** (Gepard: Liegeskelett als letztes Bild gab wieder einen sitzenden Gepard). Dafür `animate_image_pixminimax` mit festem ersten und letzten Bild (4 Bilder = 1 Generierung); ohne festes Ende flattert Kleinkram (Stirnband).
- **Übergänge statt neuer Animation**, wo die GIF-Bewegung gut ist, aber Stand und erstes Bild auseinanderliegen (Hofkater, Goblin): 3 PixelLab-Bilder davor und rückwärts dahinter (`_uebergang`). Farben danach auf die Stand-Palette setzen (Goblin-Stiel wurde braun).
- **Weiche Bezugssprites bleiben weich.** Der Gepard-Rennbogen war schon unscharf, PixelLab übernahm das; dort blieb die GIF-Fassung (Sebastian: Konturen und Flecken klarer).
- **Größe zwischen Figurfassungen prüfen.** `gepard_liegt` war rund 20 % größer als der sitzende Gepard (Stirnband 23 statt 19 px). Ein Liegebild in Sitzgröße aus dem Hinlegen (geduckt) lehnte Sebastian ab („liegt nicht mehr richtig“); das alte entspannte Liegebild, nächster Nachbar auf 83 % verkleinert, passt.
- **Nachbesserung nach dem Fable-Review (23. Dezember 2026).** Bei GIF-Fassungen fielen Gegenstandsdetails (Stern auf dem Karton) und Muster an dünnen Gliedern (Unterschenkel im Flug) weg. Kleine Details aus dem Stand je Bild einsetzen geht (Stern an der Kartonmitte); fehlen ganze Glieder mit Muster, ist PixelLab mit Skeletten aus den GIF-Bildern die bessere Wahl (Sprung: 8 Generierungen). Landung und Aufrichten kosten dabei nichts extra: die Hockbilder des Absprungs rückwärts abspielen und mit dem Stand enden. Liegende Figuren gegen die Standhöhe messen (Werbepause liegend 20 % länger); ein Schnitt mitten im geraden Unterschenkel kürzt ohne Verzerrung, schräge Beine besser stauchen. Schrumpft im GIF der Kopf (Goblin-Ausholen: Helm 83–206 statt 258 px), hilft Nachskalieren nicht; PixelLab-Skelett auf dem Stand-Sprite hält die Kopfgröße (231–289 px, 6 Generierungen mit neuem Übergang). PixelLab liefert dabei einzelne verschmierte Bilder (Arm als Schleier, Hacke ohne Kopf) und pixminimax gern Wischbögen: jedes Bild vergrößert ansehen und aussortieren.
- **Nachbesserung nach der Animationsprüfung (24. Dezember 2026).** Ein Oberarm über dem Kopf erscheint nur, wenn der Ellbogen im Skelett über und hinter dem Kopf liegt (Archimedes: Ellbogen bei y 0,09–0,10 links vom Scheitel, Hand auf dem Scheitel). Ein zweiter Skelettlauf mit gleichem Seed und kürzerem Arm plus „brauner Holzstiel, grauer Eisenkopf“ in der Beschreibung hielt den Pickelkopf; danach je Bild das bessere aus beiden Läufen nehmen. Passt der GIF-Körper nicht zum Stand (Beamter: Hocker, Gesicht, Hemd), helfen Übergänge nicht: pixminimax mit Stand als erstem und letztem Bild und 24 Bildern (1 Generierung bei 94×153) gab eine ganze Gähnbewegung im Stand-Körper; Farben danach auf die Stand-Palette ziehen.
## 30. Gänge aus Meshy-Clips mit PixelLab, Paket P5 (21. Dezember 2026)

- **Weg B kostet keine Meshy-Credits.** Die Winkel der vorhandenen Meshy-Clips (`tools/lauf_rig/figuren/<fid>/konfig.json`) werden in 12 COCO-Skelette umgerechnet; PixelLab `animate_with_skeleton_v3` zeichnet den Stand hinein (3 Generierungen je Gang, 1 Minute). Kleidung, Requisiten und Stil bleiben; 10 Gänge mit 4 Nachbesserungen 43 Generierungen.
- **Requisit in der Hand: Handgelenk im Skelett nachmessen.** `estimate_skeleton` setzte Alwins Handgelenk 20 px zu weit hinten, PixelLab zog die Kelle an die Brust. Handgelenk und Ellbogen von Hand auf die Hand im Stand gesetzt, dann blieb der Arm.
- **Ausschlag nach der Ferse begrenzen, nicht nach dem Knöchel.** Bei Kommissar, Rotkäppchen und Fährmann lag der Knöchel 3 px vor dem Zellrand, die Ferse wurde abgeschnitten. Hinterster Knöchel mindestens 10 px vom Rand.
- **PixelLab lässt den Standfuß 1–3 px schweben und streut einzelne Farbpixel** (Schrift auf Grimmzahns Schild, Sohlenkante beim Goblin). Starre Requisiten pixelgenau aus dem Stand einsetzen, jedes Bild auf die Bodenzeile des Stands setzen.
- **Schrittweite je Bildwechsel am Knöchel messen.** Die Band-Messung in `tools/schritt.py` lag bei Kutte, Stab und breiten Stiefeln weit daneben (Gollo 12 statt 62, Fährmann 24 statt 104). Das Fenster um den geplanten Knöchel liefert den Weg des Standfußes; Werte mit Grund in `FEST`. Ein Zeit-Weg-Bild der untersten Zeilen (Zeit nach unten, Weg nach rechts) zeigt Rutschen als Schräge, z. B. den am Boden schleifenden Stab.
- **Meshy-Winkel können den Standfuß festhalten (23.12.).** Sebastian: Grimmzahn und der Wirt (Humbert) rutschen, Grimmzahn zieht einen Fuß nach, bei Goblin und Alwin ist die Schrittfolge unklar. Gemessen: Standfuß 3–4 Bilder fest, dann Sprung, der zweite Fuß setzte kaum auf. Abhilfe: gleichmäßiges Skelett aus `tools/nacharbeit/gang_skelett.py` (Standfuß 60 % des Zyklus gleichmäßig nach hinten, Spielbein im Bogen, beide Beine um einen halben Zyklus versetzt). Vor dem Zeigen je Bildwechsel die Verschiebung der untersten 2 Zeilen messen; Nullen außerhalb des Aufsetzens heißen Rutschen. Bei kurzen Beinen unter weiter Hose (Goblin) hielt PixelLab den Fuß trotzdem fest, ein zweiter Lauf mit längerem Schritt (S 30 statt 24) und höherem Hub half. Bei langen Beinen (Humbert) die Hüfte nicht zu tief setzen (`streck` 0,995), sonst sackt der Körper beim Loslaufen 10 px ab. 17 Generierungen.
- **Gang gegen Stand messen, nicht nur ansehen (Fable-Review 23.12.).** Drei Funde in PR 152, die beim Einzelblick auf den Gang nicht auffielen: (1) Das gleichmäßige Skelett senkt die Hüfte, der Gang war 2–6 px kleiner als der Stand, beim Anhalten springt die Größe. Vor dem Zeigen die oberste Zeile aller Gangbilder gegen den Stand messen; Abhilfe ohne Generierung: Zeilen im Oberschenkel doppeln (`strecken`). (2) PixelLab verschmiert starre Teile (Kopf, Hände mit Requisit) in einzelnen Bildern: alle 12 Bilder vergrößert nebeneinander ansehen, starre Teile aus dem Stand. (3) PixelLab kann den Strich ändern (braune statt fast schwarze Kontur, kürzerer Kittel): Umrissfarbe auf dem Bogen mit dem Stand vergleichen. Steht der Oberkörper im Skelett still, alles bis zum Rocksaum aus dem Stand nehmen; das passt nur, wenn die Gangbeine zum Saum passen (Fährmann: alte Meshy-Beine ergaben flache Hautblöcke unter dem Saum, erst ein neuer Lauf aus dem Stand passte). 3 Generierungen.
## 31. Gänge aus Meshy-Clips mit PixelLab, Paket P6 (21. Dezember 2026)

Zehn Gänge (Maklerin, Moderwort, Mutter, Stabmacher, Waldemar, Zeldina, Sitcom-Vater mit und ohne Huhn, Hermes joggen, Dr. Werbepause rennen) wie Paket P5 über Weg B, `tools/nacharbeit/gaenge6_pixellab.py`, 34 Generierungen (eine Nachbesserung).
- **Beinlänge aus dem Skelett strecken.** Die geschätzten Ober- und Unterschenkel waren kürzer als Hüfte bis Boden, der Körper wippte 8 px. Beine so strecken, dass Hüfte bis Boden etwa 0,97 der Beinlänge ist; Knöchel im Mittel dort, wo sie im Stand stehen (sonst lief der Zyklus nach hinten versetzt).
- **Zellen über 256 px als Ausschnitt schicken.** Waldemar (270 × 310) ging als 256er-Ausschnitt hin, die Kopfspitze darüber kommt je Bild aus dem Stand, verschoben um das Wippen (Abgleich der 24 Kopfzeilen unter der Schnittkante). Dr. Werbepause (394 breit) passte als Ausschnitt ganz hinein.
- **PixelLab übernimmt Bodenlinien und färbt Faltenschatten flächig.** Die Bodenlinie unter Stabmachers Stand wurde zum Strich zwischen den Füßen; Moderworts 1-px-Faltenfarbe wurde zu dunkelroten Flecken auf der Robe. Beides lässt sich nach Farbe und Form im Skript entfernen, ohne neu zu erzeugen.
- **Schmale Zellen: hinterer Fuß kann verschwinden.** Maklerin (98 px breit) hatte im ersten Lauf in einem Bild ein spitzes Bein ohne Schuh. Neuer Lauf mit kleinerem Ausschlag (0,45) und „pumps on both feet“ in der Beschreibung war sauber.
- **Armschwung über Winkel, nicht über Punkte mischen.** Für Hermes' Joggen wurden die Arme zwischen Stand und getauschten Armen gemischt; lineares Mischen der Punkte zog die Arme durch den Körper, Mischen der Winkel nicht.
- **GIF- oder Meshy-Weg vergleichen.** Dr. Werbepause rennen gab es auch aus dem Gemini-GIF (PR 148, 11 Bilder); dort verschmierte das Punktemuster des Anzugs. Der Meshy-Weg behält das Muster und wurde genommen.
- **Rückmeldung Sebastian (22.12.) und Nachbesserung, 6 Generierungen.**
  - Stabmacher wirkte mit dem Opa-Clip stelzig (hoch gerissenes, gestrecktes Vorderbein). Mit dem ruhigeren Clip casual_walk und Ausschlag 0,8 sah der Gang natürlich aus.
  - Waldemar hatte einen Sprung in der Mitte. Im Meshy-Clip rutscht der Fuß beim Aufsetzen noch nach vorn, und die Standphase ist ungleichmäßig. Jetzt wird das Skelett vor dem Senden geglättet: Ein Bild mit Bodenkontakt, nach dem der Fuß noch vorgeht, wird angehoben. Der Standfuß wandert gleichmäßig, das Knie wird per Winkelrechnung nachgesetzt.
  - Dr. Werbepause hatte Schuhe in Anzugblau statt Schwarz wie im Stand. Das ist im Skript nach Farbe und Skelett umgefärbt.
  - Lehre: Vor dem Senden den Weg beider Knöchel über den Zyklus ansehen. Der Standfuß muss gleichmäßig nach hinten wandern, sonst springt der Gang. Schuh- und Sohlenfarbe gegen den Stand prüfen.

## 33. Kurze Gesten mit Zwischenbildern aus PixelLab, Paket P8 (21. Dezember 2026)

Zehn Gesten (Deckert stempeln, Werbepause Aufkleber polieren und Megafon, Empfangsdame Kaugummi, Erzähler flüstern, Fächerwedler Arm ausschütteln und Bauch, Fährmann Bart kratzen, gähnen und Münze) über Weg C, `tools/nacharbeit/gesten8_pixellab.py`, 18 Generierungen (drei zweite Läufe). Werbepause „amboss“ bleibt ein harter Schnitt: Der Amboss trifft in einem Bild, Zwischenbilder würden den Gag bremsen.
- **Zellen über 256 px als Ausschnitt.** PixelLab nimmt höchstens 256×256. Werbepause (394×263) und Fächerwedler (326×233) gingen als Ausschnitt um beide Posen hinaus, das Skript setzt die Bilder an derselben Stelle zurück.
- **Höchstens vier Zwischenbilder je Wechsel.** Mit allen acht wird eine 1-Sekunden-Geste träge; vier gleichmäßig gewählte reichen für einen weichen Wechsel.
- **PixelLab erfindet gern Requisiten-Bewegung.** Bei der Empfangsdame blies es eine große Kaugummiblase auf, die es in keiner Pose gibt; beim Aufkleber schwang das Megafon in zwei Bildern bis zum Boden. Der zweite Lauf mit „the gum stays small“ bzw. „megaphone stays close to the body“, `initial_pose` und neuem Seed war sauber.
- **Rückweg lieber über den Hinweg rückwärts.** Der eigene Lauf Fährmann Münze 2 → 0 krümmte ihn erst tiefer und richtete ihn im letzten Bild auf; der Hinweg 1 → 2 rückwärts (Pose 1 ≈ Pose 0) läuft glatt.
- **Spätere Bilder auf Zusätze prüfen.** Beim Bart kratzen malte PixelLab in Bild 6–8 Funken neben das Gewand; nur Bilder 1–5 genommen.
- **Rückmeldung Sebastian 22.12.: Was eine Geste tut, muss man sehen.** Eine gehaltene Einzelpose (Aufkleber polieren, Bart kratzen) liest sich nicht als Tätigkeit; eine kurze Schleife aus PixelLab mit Anfang = Ende = Pose (`SCHLEIFE`) zeigt die Bewegung. Beim Kratzen schob PixelLab die Hand zweimal über Kinn und Mund; genommen wurden nur die Bilder, in denen die Hand an der Bartspitze bleibt.
- **Gezeichnete Requisiten prüfen, bevor man sie länger zeigt.** Die Münze des Fährmanns war ein bartfarbener Klumpen; im harten Wechsel fiel das kaum auf, mit Zwischenbildern sah sie aus wie ein Bartbüschel in der Hand. Lösung: Pose weglassen, Hand direkt zum Mund mit kleiner dunkler Münze.
- **Profil und Nase im Stand.** Bei Fächerwedler und Fährmann war die Nase im Stand nicht zu lesen (Profillinie unterbrochen bzw. im Schatten). PixelLabs Zwischenbilder zeichneten sie klar; die Korrektur gilt für alle Zellen mit demselben Kopf (`NASE`), damit sie beim Wechsel Stand → Geste nicht springt.
- **Fable-Review 23.12.: auch gezeichnete Posen prüfen, nicht nur Zwischenbilder.** Fährmann `gaehnen_stab` sprang ohne Zwischenbild (Hut in den Nacken): vier Läufe 0→1, 1→2, 2→3, 1→3 (Rückweg rückwärts). Münze: Pose 3 drehte den Kopf nach vorn und die Münze war ein dunkler Klumpen. Neue Pose 3 aus dem Profilkopf von Pose 1 plus Hand der alten Pose, den Mund mit Münze hat `inpaint_image` nachgemalt (10 Generierungen für die ganze Zelle, die Maske zählt nicht). Eine kleine gemalte Goldmünze (8×5) in der offenen Hand liest sich sofort; Münzfarben, die PixelLab als Streupunkte auf Arm und Kittel verteilt, setzt das Skript zurück (`gold_streu_weg`). Werbepause Megafon: der gezeichnete erhobene Karton war größer und ohne Stern; der Karton aus Pose 1 wird am Daumen ausgerichtet eingesetzt (`KARTON`).
- **Ein Stand für alle Folgen einer Figur.** Gang (PR 152) und Staken (PR 151) waren in anderem Strich gezeichnet als der Stand. Vor dem Einbau mit den anderen Paketen festlegen, welcher Stand gilt (hier main plus Nase aus PR 155), und alle Folgen daran angleichen.
- **Animationsprüfung 24.12.: vieles geht ohne neue Bilder.** Zu große gezeichnete Pose (Werbepause polieren, 214 statt 200 px): Zeilen aus Rumpf und Beinen gleichmäßig herausnehmen, das Muster merkt man nicht. Graue Anzugpunkte (Megafonfarbe) als kleine Flächen fern von Megafon und Hand wieder hellblau. Kaugummiblase ohne Umriss: Rand zur Haut in Umrissfarbe. Schwarz verklumpte Finger: dunkle Innenpixel neben Haut auf Haut setzen, Umriss nach außen bleibt. Hand am Zellrand: Spalten ab dem Arm stauchen statt die Zelle zu verbreitern. Schleifen mit dem Stand beginnen lassen.

## 32. Kurze Gesten mit Zwischenbildern aus PixelLab, Paket P7 (21. Dezember 2026)

Elf Gesten (Archimedes grübeln, Beamter 1 eindösen, Beamter 2 Brille putzen und Haare richten, Bernd davonschweben, Brian abwehren, Schild richten und seufzen, Cicero Armreif, räuspern und Toga zupfen) über Weg C, `tools/nacharbeit/gesten7_pixellab.py`, 22 Generierungen (zwei zweite Läufe).
- **Alle elf sprangen.** Die Gestenposen sind oft in anderer Haltung gezeichnet als der Stand (Cicero frontal statt seitlich, Archimedes aufgerichtet). Ein Wechsel je Posenpaar mit `animate_image_pixminimax`, Anfang und Ende festgehalten, reicht; der Rückweg läuft über dieselben Bilder rückwärts, wenn die Geste zur Ausgangspose zurückkehrt.
- **Die gezeichneten Posen bleiben, nur die Zwischenbilder kommen dazu.** So ändert sich am Stand und an der gehaltenen Pose kein Pixel; die gehaltene Pose wird um die Zahl der Zwischenbilder kürzer.
- **PixelLab erreicht das Ende oft schon nach drei bis fünf von acht Bildern** und hält es dann mit leicht anders gezeichneten Flächen. Diese Bilder nach dem Umriss (nicht nach Farbe) aussortieren, sonst flimmert die Figur vor der Endpose.
- **Springt der erste Lauf gleich ins Ende**, hilft ein zweiter mit „slow continuous motion over all frames“, einer genaueren Bahn der Hand und `initial_pose` (Cicero Toga, Bernd-Würfel).
- **Vorhandene Zeichenfehler werden sichtbar.** Beamter 2 trägt in „haare_richten“ und „brille_putzen“ keine Brille und hat einen braunen Ärmel; vorher fiel das im harten Wechsel kaum auf, mit Zwischenbildern sieht man die Brille verschwinden.
- **Leere Bogenzeile verdoppelt die Figur.** Ein zweiter Skriptlauf mit weniger Zwischenbildern ließ unten eine leere Zeile im Cicero-Bogen stehen; `cq_figur.gd` rechnet die Bildhöhe aus der höchsten Bildnummer, Cicero stand in der Agora doppelt hoch. Erst die Screenshot-Referenz zeigte es. Jetzt schneidet das Skript leere Zeilen ab, und `tools/gesten_pruefen.py` prüft die Bogenhöhe aller Figuren.
- **Fehlende Requisiten aus dem Stand einsetzen statt neu erzeugen.** Beamter 2 verlor beim Haare-Richten die Brille (Pose ohne Brille gezeichnet, PixelLab ließ sie rutschen). Die Brillenpixel aus dem Stand, versetzt wie Ohr und Auge, kommen in Pose und Zwischenbilder; im Bild mit der rutschenden Brille stammt der Kopf aus dem Nachbarbild. Vorsicht: `sitzt is False` greift bei numpy-Wahrheitswerten nie, immer `bool()`.
- **Falsch gemalte Endpose erst reparieren, dann den Übergang neu erzeugen** (Review 23.12., R6-PR-202). Der Arm in der gezeichneten Haare-richten-Pose war ganz im Schattenbraun, der Ärmel braun, die Hand eine Klaue; die Brille von Hand nachzusetzen half nur dem Kopf. Besser: Ärmel, Arm und Hand maskieren, mit `inpaint_image_pro_flash` (96×96, 5 Gen., zwei Seeds) neu malen, auf die Farben von Stand und Pose setzen, die Pose als eigene Quelle ablegen (`POSE_QUELLE`) und den Übergang mit pixminimax neu laufen lassen. Beide Enden stimmen dann, und die Zwischenbilder brauchen keine Kopf- und Brillennacharbeit mehr. 12 Generierungen.
- **Prüfbefunde ohne neue Bilder lösen, wo es geht** (Animationsprüfung 24.12.): Schild und Haar mit falscher Farbe im Skript auf die Standfarben umsetzen (Schild per Kasten plus Startpunkt, nach Umriss begrenzt; Umrisse haben Lücken, deshalb ist eine automatische Suche ohne Kasten ausgelaufen). Kopf an der Zellkante: Zellhöhe nicht im Alleingang ändern, wenn ein anderer PR denselben Bogen baut (PR 148 blieb bei 150), sondern das angeschnittene Zwischenbild weglassen. Pose 0 mit offenem Mund durch den Stand ersetzen. Augen und Gesicht einer anders gezeichneten Pose lassen sich so nicht angleichen, das braucht inpaint.
- **Requisit, das in der Endpose plötzlich da ist, im Übergang „anlegen“ lassen** (Cicero Armreif, 24.12.): Augen der Pose per inpaint an den Stil angleichen (5 Gen.), dann pixminimax Stand → Pose mit der Handlung im Text („holt den Armreif aus der Toga und schiebt ihn auf“, 1 Gen.). So taucht der Armreif nicht mehr aus dem Nichts auf. Der Palettenabgleich dunkelt das Orange im Griff ab, lesbar bleibt er trotzdem.

## 34. Kurze Gesten mit Zwischenbildern aus PixelLab, Paket P9 (21. Dezember 2026)

Neun Gesten (FBI-Agent Gerät, lesen und Taste geben, Geier eincremen, Gerd Eigenwerbung und Preisschild, Hausmeister lesen, Ofentür halten und verbeugen) über Weg C, `tools/nacharbeit/gesten9_pixellab.py`, 16 Generierungen (zwei zweite Läufe, ein Fehlaufruf). Ausgelassen: Flimmer flackern (Blinzeln), Geist erschrecken (der Schreck soll schlagartig kommen), Geist Flucht (Lauf ohne Posenwechsel), Hausmeister spülen (kein Sprung).
- **Erst die Umrissabstände messen.** Pixel, die nur in einer von zwei Posen deckend sind, zeigen schnell, welche Wechsel springen (FBI-Agent Gerät 1 → 2: 1.211 px) und welche nur Kleinigkeiten ändern (Hausmeister spülen: unter 260 px).
- **Fremdfarben in Zwischenbildern gezielt entfernen.** Beim FBI-Agenten malte PixelLab in allen Zwischenbildern einen hellbraunen Fleck (Westen- und Hautfarben) auf den Ärmel. Weil der Bereich in der Endpose frei von diesen Farben ist, füllt `fleck_weg` sie im Kasten mit der Farbe des nächsten Nachbarn.
- **Ein Schreck braucht keine Zwischenbilder.** Beim Geist blieb PixelLab vier Bilder beim Stand und zeichnete dann ein fremdes Gesicht; der harte Wechsel ist hier ohnehin gewollt.
- **Gesichter und Requisiten aus den Posen nehmen (Rückmeldung 22.12.).** PixelLab zeichnet Nase, Augen und kleine Requisiten in Zwischenbildern anders (FBI-Agent ohne Nase, Geier-Creme schwebte und verschwand, Spiegel fehlte). Abhilfe im Skript: Kopf der nächsten Pose an die von PixelLab gewählte Stelle setzen (`kopf_einsetzen`, Fugen danach füllen), Hand mit Requisit aus Pose A bzw. B schrittweise von der einen zur anderen Stelle schieben (`requisit_einsetzen`). Beim Hausmeister half ein zweiter Lauf mit „only the head tilts, body stays still“; das Einsetzen über Rechtecke erzeugte dort Streifen.
- **Ein Fehlaufruf kostet auch abgebrochen.** Ein versehentlich abgeschickter Lauf wurde sofort abgebrochen und trotzdem mit 1 Generierung berechnet. Aufrufe vor dem Abschicken vollständig prüfen.
- **Auch die gezeichneten Gestenposen gegen den Stand prüfen (Fable-Review 23.12.).** Beim FBI-Agenten waren schon die alten Posen von lesen und taste_geben in anderem Strich gezeichnet (weiches Gesicht, grauer Fleck statt Krawatte, dunkle Taste statt Gerät). Kopf, Brust und Requisit aus dem Stand in alle Bilder der Geste zu setzen (`STAND_KOPF`, `GERAET`) macht sie einheitlich, ohne neue Generierung. Ein Rückweg, der zum Bauch führt und dann in den Stand springt, ist schlechter als der Hinweg rückwärts (`ERSATZ`).
- **Prüfung 24.12.: Stilfehler in gezeichneten Posen ohne neue Bilder beheben.** Nackte Brust statt Hemd (Haut im Brustkasten ab einer Zeile durch die Hemdfarben einer anderen Geste ersetzen, `hemd_anziehen`), flackerndes Stoffmuster (`stoff_glaetten`), gebrochener Stiel (`stiel_gerade`: Stück über der Hand auf die Linie unter der Hand setzen), doppelter Umriss (`umriss_duennen`). Gleiche Kleidung mit dem anderen Thread abstimmen, der dieselbe Figur bearbeitet (Gerd: Hemd aus preisschild).
- **Unlesbare Geste: neu aus dem Stand statt Posen flicken (Prüfung 24.12.).** Bei FBI lesen/taste_geben und Geier eincremen lag der Fehler in den gezeichneten Posen. Ein Lauf nur mit dem Stand als erstem Bild und einer genauen Handlung („raises the small device up in front of his face“, „holds the grey button out on his open palm“, „dabs cream onto its head, mirror stays“) gab mit je 1 Generierung eine lesbare Geste im Stil des Stands; die alten Posen fallen weg (`NEU`). Kleine Requisiten (Taste) danach selbst setzen. Ein Einstieg in eine Ruheschleife wird eine eigene Geste, die das Skript vor der Schleife spielt (`EINSTIEG`, `ofentuer_start`).

## 35. Kurze Gesten mit Zwischenbildern aus PixelLab, Paket P10 (21. Dezember 2026)

Acht Gesten (Hieron Bart streichen, Huhn plustern, Kalle flüstern, lachen und tippen, Klon umsehen, Kommissar seufzen und Taste geben) über Weg C, `tools/nacharbeit/gesten10_pixellab.py`, 15 Generierungen (zwei verworfene Läufe für Kalles Lachen). Ausgelassen: Herr Vier Kopfschütteln, Hieron Fingertrommeln, Hofkater Schwanzzucken (gewollt harte Wechsel).
- **Löcher nur dort füllen, wo beide Posen deckend sind.** PixelLab ließ bei Kalle durchsichtige Stellen in der Hose. Ein reines Füllen eingeschlossener Löcher schloss beim Flüstern auch die Lücke zwischen Arm, Hand und Gesicht zu einem dunklen Klumpen; die Maske „in beiden Posen deckend“ trifft nur Beine und Rumpf.
- **Zwischenbilder nach Bewegungsfortschritt wählen.** PixelLab macht die Bewegung oft in zwei, drei Bildern und zeichnet danach fast die Endpose. Gleichmäßig nach Bildnummer ausgedünnt fiel das wichtige Mittelbild weg (Kommissar seufzen); die Auswahl nach Umrissabstand zu Anfang und Ende hält es.
- **Lage aus Bild 0 statt fester Zelle.** Die Rohstreifen beginnen mit der hochgeladenen Pose; das Skript richtet die Zwischenbilder daran aus. So passen sie auch, wenn ein anderer PR die Zelle verbreitert (Kalle in PR 149: 139 → 219 px).
- **Die Beschreibung muss zur Endpose passen.** „Bends over laughing“ ließ Kalle sich vorbeugen, obwohl die gezeichnete Lachpose aufrecht ist; PixelLab sprang dann im letzten Bild zurück. Ein Lachausbruch darf ohnehin hart kommen.
- **Hände und Requisiten über alle Posen einer Geste abgleichen** (Nachtrag 22.12.). Beim Kommissar hielt in „Taste geben“ Pose 1 die hintere Hand das Notizbuch, in Pose 0 und 2 die vordere; dazu war das Buch in Pose 1 hell gezeichnet. Zwischenbilder machen solche Wechsel erst sichtbar. Abhilfe ohne neues Gemini-Bild: Pose 1 aus Pose 2 zusammengesetzt (Buch vorn), der erhobene Unterarm aus Pose 1 hinter den Mantel gelegt, Übergänge neu erzeugt.
- **Farben einzelner Requisiten auf ihren Ort beschränken.** PixelLab malte das Notizbuch in den Zwischenbildern im Braun der Zigarre; die Palette der Posen enthält es, also blieb es nach dem Abbilden. Das Skript erlaubt solche Farben nur im Kasten der Zigarre (`NUR_IM_KASTEN`), außerhalb landet das Braun beim dunklen Buchton.
- **Kopf aus dem Stand, wenn die gezeichneten Gestenposen ihn verloren haben** (Fable-Review 23.12., R6-PR-203). Kommissar seufzen/taste_geben hatten schon auf `main` keine Zigarre und einen dunklen Schnurrbart. Den Kopf des Stands an Schädeldach und Hinterkopf ausrichten und in jede Zelle setzen, danach alte Kopfreste vor dem Hals und lose Zigarrenstücke wegräumen (`KOPF_AUS_STAND` in `gesten10_pixellab.py`). Vor einem „fehlt“-Befund am Stand nachzählen, was wirklich da ist: der „Stift“ war der erhobene Zeigefinger.

## 39. Gesten mit Zwischenbildern aus PixelLab, Paket P14 (21. Dezember 2026)

Zehn Gesten (Käsemann tasche, Modell 08/15 lesen und verbeugen, Moderwort zaubern, Morphäus Brille hochschieben, Hände falten, Schulterzucken, Mutter erschrocken, Nebet abschmecken und probieren) über Weg C, `tools/nacharbeit/gesten14_pixellab.py`, 21 Generierungen (vier zweite Läufe, zwei davon nicht besser und verworfen). Nashorn schnarchen und Nebet rühren ruckeln nicht und bleiben.
- **Käsemann-Geste ohne Max-Gegenstück:** Die Zwischenbilder aus Max' Posen rechnen, Umhang und Maske nur auf die neuen Käsemann-Zellen setzen, max.png nicht anfassen. Die Augensuche über die Nasenspitze lag bei PixelLab-Köpfen bis 10 px daneben (Maske am Kinn, einmal gar keine); wenn der Kopf in der Geste fast stillsteht, die Augenstellen von Hand aus den Posen übernehmen.
- **Gehaltene Stangen verdoppeln sich:** Beim Verbeugen mit Mopp zeichnete PixelLab einen zweiten, schrägen Stiel. Der zweite Lauf mit „only the head tilts, the fist and the single straight vertical mop handle do not move“ und seed 4711 war sauber.
- **Kritzel auf ruhenden Flächen:** Nebets Schürze bekam dunkle Striche. Unterkörper ab einer Zeile aus der näheren Pose übernehmen und Bilder mit Flecken über der Zeile weglassen.
- **Zweiter Lauf nicht immer besser:** „motion spread evenly“ ließ die Mutter drei Bilder stillstehen und dann springen. Erst ansehen, dann den besseren Lauf nehmen.

Nachtrag P14 nach Sebastians Rückmeldung (22. Dezember 2026):

- Käsemann aus Max-Posen: Kopf mit Maske und Füße nicht neu aufsetzen, sondern aus der nächsten gezeichneten Käsemann-Pose bzw. dem Stand übernehmen. Sonst springt die Maske und die Schuhfarbe wechselt von Bild zu Bild.
- Lange gerade Requisiten (Moppstiel) über alle Zellen gegen Pose 0 begradigen; kleine Versätze über und unter der Faust wirken wie Schnitte.
- Brille oder kleine Kopfteile, die PixelLab verliert, aus Pose 0 nach der Kopfvorderkante ausgerichtet zurückkopieren, auch ins Schlussbild.
- Gewand mit Kritzelfarben: wo die Pose Stofffarbe hat, die Posenfarbe nehmen, danach Einzelpixel glätten.
- Fable-Review R6-PR-207 (23. Dezember 2026): Auch gezeichnete Posen können einen anderen Kopfstrich haben (Morphäus beim Schulterzucken, Pose 1 ohne Brille, Pose 2 mit kräftigerer Linie). PixelLab übernimmt das in die Zwischenbilder. Bei Gesten ohne Kopfbewegung den Kopf aller Bilder aus dem Stand einsetzen (KOPF_AUS_STAND in gesten14_pixellab.py), nach der Gesichtsvorderkante ausgerichtet.

## 30. GIFs direkt ins Spielraster rechnen (22. Dezember 2026, Paket P23)

- **Vorlage aus dem Sprite, dann passt das GIF aufs Raster.** Ist die GIF-Vorlage das vergrößerte Spiel-Sprite, lässt sich jedes GIF-Bild direkt zurückrechnen (`tools/nacharbeit/gif23_pixel.py`): 16 Proben je Spielpixel, Figurenpalette, Rand in Umrissfarbe. Das kostet keine Generierung und behält genau die Bewegung aus dem GIF.
- **Wo sich nichts ändert, die gezeichneten Pixel nehmen.** Bereiche, die wie das Anfangs- oder Endbild aussehen, kommen aus der Spielpose. Sonst flimmern Jacke und Gesicht. Gesichter verschmieren im GIF fast immer: Kopf aus der Spielpose an die Kopfstelle setzen, Augenpartie notfalls aus dem saubersten Bild.
- **Bildwechsel im GIF aussortieren.** Gemini hängt Taschen um, lässt Messer durch Hände laufen oder beginnt mit der Endpose. Bilder einzeln wählen, fehlende Übergänge vom Stand mit PixelLab (ein Lauf je Lücke).
- **PixelLab ändert unterwegs den Ausdruck** (Oma lacht beim Armeverschränken). Kopf aus der Endpose einsetzen.
- **Sprung mit mehr Bildern:** `flug` in den Figurdaten nennt die Flugbilder, `mitte_x` die Rumpfmitte je Bild. Ohne `mitte_x` verschiebt der schwingende Schwanz den ganzen Körper.
- **Grenze des direkten Rechnens (Rückmeldung Sebastian):** Bei Oma, Opa und Orakel-Oma wirkten Gesicht, Brille und Strickjacke verwaschen, und ein eingesetzter Kopf auf unbewegtem Körper sah am Hals wie ein Schnitt aus. Figuren mit feinen Gesichtern und gemusterter Kleidung daher nicht aus dem GIF rechnen. Besser: Zielpose sauber zeichnen (Kopf aus dem Stand samt Hals), dann PixelLab von Pose zu Pose. Das GIF gibt nur den Ablauf vor. Für Moderwort und Pixel reicht das direkte Rechnen.
- **Alte Zielposen vorher vergrößert ansehen.** Schon die gezeichneten Posen hatten Klumpen statt Brillengläsern und rote Sprenkel in der Jacke. PixelLab übernimmt solche Fehler in jedes Zwischenbild.
- **Springt PixelLab im ersten Bild,** das Zwischenbild als neues Ende nehmen und die Lücke mit vier Bildern noch einmal erzeugen. Die Download-Adresse eines Laufs (`…/download?index=1`) geht direkt als Anfangs- oder Endbild.
- **Socken, Brille und Hände gleich mitprüfen.** PixelLab lässt Brillengläser durchsichtig werden und Hände ohne Finger stehen. Feste Teile nach dem Lauf in jedes Bild einsetzen: Omas Brille samt Auge aus dem Stand (`_brille` in `gif23_pixel.py`), Opas Füße aus einer Vorlage (`opa_socken.py`). Eine Socke braucht Hosensaum, Weiß und Schuhkante direkt untereinander; sitzt der Schuh vor dem Bein, hilft kein Umfärben, dann muss der Schuh unter das Bein.
- **Feste Teile im Gang mitbewegen.** Opas Gang hatte nur hinten einen Sockenstreifen, vorn saß der Schuh neben dem Bein. Lösung ohne neue Erzeugung: je Bild die Hosenbeine vermessen (Tabelle `GANG` in `opa_socken.py`), Saum, Socke und Schuh aus dem Stand mit der Neigung des Saums scheren, erst das hintere, dann das vordere Bein zeichnen.
- **Gegenstände brauchen einen Weg in die Hand (Fable-Fund R6-PR-312).** Vom Stand zum ersten Bild mit Gegenstand PixelLab mit fester Anfangs- und Endpose laufen lassen und den Weg nennen („far hand comes from behind her body and passes the knife“). Der Griff in eine Tasche am selben Arm misslang (zwei Taschen), der Weg hinter den Körper klappte. Für den Rückweg dieselben Bilder rückwärts nehmen.
- P23 (24.12., Animationsprüfung): Kleine Bildfehler (Löcher in Auge und Maul, schwebender Gegenstand, zweite Schnauze, wechselndes Halsbandrot, fehlende Marke) ohne neue Bilder behoben: `tools/nacharbeit/pixel_maul.py` setzt je Bild an der Augenecke Auge, Schnauze und Gegenstand aus festen Mustern, `_katze_sauber` und `_kehren_kopf` in `gif23_pixel.py` gleichen Farben an den Stand an. Farbregeln immer örtlich begrenzen: Ohr, Maul und Halsband haben fast dasselbe Rot, eine Regel fürs Auge färbte zuerst die Ohren orange. Graue Mischpixel am Umriss (Opas Gang) auf die Farben des ersten Bilds ziehen (`_kontur`). Reihenfolge: `gif23_pixel.py`, dann `pixel_maul.py`.
- P23 (24.12., Opa kopf_kratzen und panik): Redebewegungen, die weit vom Stand weg sind, brauchen eine Einleitung `<name>_ein` und einen Ausklang `<name>_aus` (`cq_figur.gd`, `_play_talk()` und `_play_idle()`); beide können sich dieselben Bilder mit umgekehrter `folge` teilen. Übergänge im Spiel mehrmals gleichzeitig laufen lassen: Popochiu ruft nach jeder fertigen Bewegung die Ruhe, dadurch brach die Einleitung nur in jedem zweiten Lauf ab (Test in `schalter.gd`). Übergang Stand zu Panik sprang in einem Lauf, über eine Zwischenpose in zwei Läufen nicht.

## Gesten mit Zwischenbildern aus PixelLab, Paket P15 (21. Dezember 2026)

Zehn Gesten (Oma Gabel, Hände in die Hüfte, Keks beißen; Opa Batterie einlegen, dirigieren, Ei einsetzen, Mehl-Lachen, Zettel reichen, Zündkapsel hoch; Orakel-Oma Hände falten) über Weg C, `tools/nacharbeit/gesten15_pixellab.py`, 18 Generierungen (sieben weitere Läufe, vier erste Läufe verworfen).
- **PixelLab springt bei großen Posenwechseln im ersten Bild.** Bei Opa (Batterie, Ei, Zündkapsel) stand schon Bild 1 in der Endpose. Mit `initial_pose` („arms hanging, hands empty“), „very slowly and gradually … each frame changes only a little“ und einem Seed lief es gleichmäßig. Reicht das nicht, über ein Mittelbild aus dem ersten Lauf in zwei Läufe teilen (dirigieren, Streifen mit 17 Bildern, `STREIFEN`).
- **PixelLab erfindet Dinge:** ein Kabel vom Boden zum Gerät, Mehlwolke und eiförmige Mehlklumpen, dunkle Flecken auf der Hose. Kabel und Flecken unter dem Saum: Unterkörper aus der näheren Pose bzw. `hose_flecken_weg` (flächige Nicht-Stoff-Farben, Farbe aus der näheren Pose an derselben Stelle, sonst wird die Hose scheckig). Lose Teile (fallendes Blech, fliegender Zettel): nur die größte Fläche behalten (`NUR_RUMPF`).
- **Drehung zur Kamera:** Oma bekam ab Bild 3 Profil und Vorderansicht übereinander. Kopf bis zum Kinn, nur in Kopfbreite, aus der Endpose (`KOPF`).
- **Gezeichnete Pose schwebt:** Opas Mehl-Pose steht 6 px höher als der Stand. Zwischenbilder nach Fortschritt zwischen beiden Unterkanten stellen, sonst springt er im letzten Schritt.
- **Neuer Stand → Gesten-Pose 0 mitziehen (22.12.):** Omas Stand bekam in PR 150 die Tasche in der Armbeuge, die Gesten fingen aber beim alten Stand an. Pose 0 der Gesten durch den neuen Stand ersetzen (`STAND_ALS_POSE0`) und die Übergänge ab dort neu erzeugen; der neue Lauf brauchte keinen Kopf-Ersatz mehr.
- **Posen aus offenem PR hochladen:** Opa-Posen kamen aus PR 150 (Zelle 228 px, angeglichene Farben). Vor dessen Merge rechnet das Skript auf die alten Farben und die 184-px-Zelle um; danach neu laufen lassen.
- P15 (23.12.): Gesten laufen meist „mit“ einer Sprechzeile von 2–4 s. Die Gestenpose nur 5 Schritte (0,6 s) zu halten wirkte zu kurz; jetzt mindestens 12 Schritte (`HALT_MIN`), wenige Zwischenbilder doppelt (`SCHRITTE_JE_BILD`). Opas Stand hatte nur am hinteren Bein eine Socke, PixelLab-Posen zeigen beide weiß: Socke am vorderen Bein in alle Bilder mit Stand-Füßen übertragen (`opa_socken_stand`, Vergleich mit der aktuellen Zelle, Gänge ausgenommen).
- P15 (23.12., Runde 2): Opas Socken nicht als weißen Streifen auf die unterste Hosenzeile malen: Im Stand stand der vordere Hausschuh vor dem Bein, die Socke hing in der Luft. Gemeinsame Vorlage `tools/nacharbeit/opa_socken.py` (aus P23) für alle Pakete; Gestenposen und Zwischenbilder mit `fuesse()`, wo PixelLab ein Bein anhebt, Unterschenkel aus der gezeichneten Pose (`FUESSE_AUS_POSE`). Omas Brille: Gestenposen hatten nur Rahmen; Profilköpfe bekommen das Brillenband aus dem Stand, auch in den Zwischenbildern (`brille_aus_stand`). PixelLab-Inpaint (10 Gen.) malte Gläser ohne Auge, die Übernahme aus dem Stand war besser. Hautfarbe ist auch Hausschuhmuster-Farbe: Socken nie nur über die Farbe suchen.
- P15 (23.12., Fable-Review R6): Gesten, die ein anderes Paket schon mit PixelLab gemacht hat (Opa fernbedienung_zielen, klein aus PR 172), per Commit-Stand übernehmen statt doppelt erzeugen (`opa_aus_pr172`). Gezeichnete Gestenpose im alten Strich: Oberkörper bis unter den Kragen aus dem Stand (`KOPF_AUS_STAND`, Zeile 74), Hände bleiben. Werkbank: Tempo über `ms` 60 und eine lange Folge statt neuer Bilder.
- 24.12. (P15, Animationsprüfung): Viele Gestenfunde ließen sich ohne neue Bilder lösen: Requisit aus der Endpose ins Zwischenbild kopieren (Zündkapsel), Requisit hinter die Figur schieben statt verschwinden lassen (Backblech), Beine/Unterkörper je PixelLab-Bild fest vorgeben, wenn der Umriss es nicht entscheidet (Batterie), lange Zwischenbilder weglassen, damit der Arm schrittweise zurückgeht (Zettel), Mehlflecken nur dort, wo die Endpose sie hat.

## Gesten mit Zwischenbildern aus PixelLab, Paket P16 (21. Dezember 2026)

Neun Gesten (Philosoph Bart kratzen, Laterne spähen; Pixel benommen, entsetzt, Heldenpose, Kabel, kerzengerade, Morsen, Tasse) über Weg C, `tools/nacharbeit/gesten16_pixellab.py`, 19 Generierungen (zwei Läufe verworfen). Ausgelassen: Piepsi piepen (Blinken gewollt), Pixel auf dem Schrank und Handtuch-Schlafen (nur eine Pose), Pixel schlafen (Atemschleife ohne Sprung).
- **Posen vor dem Hochladen vergrößert ansehen, nicht nach der Folge raten.** Beim Philosophen war Pose 1 schon die Hand am Kinn (kleiner gezeichnet), der Lauf 1→2 war umsonst. Unpassende Zwischenposen (zerstückelte Laterne, kleinerer Philosoph) mit `WEGLASSEN` aus der Folge nehmen und direkt 0→2 laufen lassen.
- **Bewegung innerhalb des Umrisses** (Hand vor dem Fass, Kopfdrehung der Katze): Der Umrissabstand ist dann ab Bild 2 null und das Skript verwirft alle Zwischenbilder. Dafür `FARBMASS` (zählt auch deutlich andersfarbige Pixel).
- **Lose Teile vor dem Löcherfüllen entfernen.** Schwindelstriche über Pixels Kopf wuchsen sonst durch das Schließen an den Kopf an. PixelLab erfindet auch Requisiten in der Gegenrichtung (umgefallene Tasse, die in der Endpose schon weg ist): `NUR_RUMPF`.
- **Fehlender Rückweg:** Kabel ablegen (Pose 2 → Stand) spielt das Aufheben rückwärts (`ERSATZ`), kostet keine eigene Generierung.
- **Runde 2 (Sebastian 22.12.): erst die gezeichneten Posen prüfen.** Die alten Pixel-Gestenposen hatten einen grauen statt cyanfarbenen Anhänger, ein dunkles Halsband und verwaschene Augen; Zwischenbilder von PixelLab übernehmen solche Fehler. Besser: die ganze Geste mit `animate_image_pixminimax` nur aus dem Stand-Sprite zeichnen lassen (Bewegung als Text, 8 oder 16 Bilder, Palette des Stands). Das sah bei Pixel durchweg sauber aus (`NEU_AUS_STAND`).
- **Feste Kulisse in der Figur (Fass des Philosophen):** PixelLab und die alten Posen zeichnen das Fass leicht anders, es zuckt beim Start und Ende. Alles, was in keinem der Bilder zur Figur gehört, aus Pose 0 nehmen (`FASS_FEST`), außer dort, wo sich wirklich etwas ändert (Laterne vom Boden, `FASS_FREI`).
- **Requisiten mit dem Raum abgleichen:** Pixels Tasse-Geste malte eine zweite Tasse auf den Boden, während Kalles Tasse im Raum auf dem Tisch steht. Vor dem Einbau einer Geste mit Gegenstand im Raum zusammensetzen.
- **Gegenstand muss über die ganze Geste dieselbe Form behalten (Fable-Review R6-PR-206, 23.12.):** Beim Philosophen lag im Stand eine kleine Tonöllampe am Boden, die gezeichnete Endpose hielt eine Hängelaterne. Die Geste wurde neu nur aus Pose 0 gezeichnet (`NEU_AUS_STAND`, Lampe als „small clay oil lamp“ benannt, Seed 19; Seed 7 lieferte einen gestreiften Klumpen). Bei Gesten mit Requisit die Form im Stand mit der Endpose vergleichen. `FASS_FREI` nimmt dafür mehrere Kästen (Boden, wo die Lampe verschwindet, und Schein neben dem Gesicht).
- **Animationsprüfung 24.12. ohne neue Bilder gelöst:** Verdeckte Kulisse (rechter Fassrand hinter dem Zeigearm des Stands) fehlt in allen späteren Bildern; Rand aus den freien Nachbarzeilen ergänzen und über Fass und Lichtschein legen (`FASS_RAND`). Lose Reste der gezeichneten Pose vor `fass_fest` entfernen, sonst schützen sie die Fasspixel um sich herum (`FLECKEN`). Farbfehler alter Posen (dunkles Fell, graue Marke) per Farbtausch auf die Stand-Palette heben (`NACHFARBEN`); einen zu groß gemalten Gegenstand (Stecker als Klotz vor dem Gesicht) auf ein kleines Stück im Maul kürzen und Fell nachziehen; Kabel nicht bis an den Zellrand laufen lassen. Das Nachziehen wirkte schlicht; besser war ein neuer Lauf, in dem der Text die Größe ausdrücklich nennt („thin cable“, „tiny plug in the side of its mouth“, „face, muzzle and chin stay fully visible“), 1 Generierung.

## Gesten mit Zwischenbildern aus PixelLab, Paket P17 (21. Dezember 2026)

Zehn Gesten (Ramses Kopftuch, Zepter wiegen; Rebell essen; Schreiber schreiben, Stift kauen; Sitcom-Mutter Augen verdrehen, lachen; Sitcom-Sohn Arme verschränken, Schulterzucken, zeigen) über Weg C, `tools/nacharbeit/gesten17_pixellab.py`, 23 Generierungen (fünf erste Läufe verworfen). Alle zehn sprangen im Spieltempo; kleine Wechsel innerhalb einer Geste (Wiegen, Schreiben, Augen, Hände) bleiben ohne Zwischenbilder.
- **Kleine Endbewegungen springen trotz „slow“ im ersten Bild** (Arm strecken, Stift zum Mund, Hand zur Brust): PixelLab zeichnet dann Bild 1 schon fast als Endpose. Abhilfe ohne Mittelbild: die Bewegung in Teilschritten beschreiben („the elbow opens a little more in every frame … fully straight only in the very last frame“) plus `subject_description`.
- **Mimik zwischen den Posen festlegen.** Beim Lachen öffnete PixelLab den Mund schon im Übergang zur Pose mit geschlossenem Lächeln; im Spiel hätte der Mund auf-zu-auf geflackert. Im Prompt „mouth stays closed in every frame“ hilft.
- **Runde 2 (Sebastians Abnahme 22.12.): Fehler stecken oft schon in den gezeichneten Gestenposen.** Bei Sitcom-Mutter (andere Nase, Mund, Lidfarbe, dunklere Haut) und Sitcom-Sohn (Körper breiter, Kopf gleich groß) passten die Gemini-Posen nicht zum Stand; Zwischenbilder dazwischen erben das. Abhilfe: PixelLab zeichnet die ganze Geste aus dem Stand weiter (`animate_image_pixminimax` ohne Endbild, mehrstufig über das letzte Bild des vorigen Laufs), die gezeichneten Posen fallen weg (`AUS_STAND`). Springt ein Lauf ohne Endbild im ersten Bild, dessen letztes Bild als Endbild nehmen und langsam neu laufen lassen. Vor dem Einbau Haut, Gesicht und Proportionen der Posen gegen den Stand prüfen, nicht nur die Übergänge.
- **Requisiten auf dem Rückweg:** Ramses' Zepter flogen beim Rückwärtsspielen des Hinwegs in die Hände. Eigener Lauf für den Rückweg („hands reach the belt, grab them, then lift“).
- **Mundinneres:** PixelLab malte Zähne in der Haarbandfarbe (mintgrün). Kleine Flecken dieser Farbe vor dem Gesicht bekommen das Augenweiß (`ZAEHNE`).

## GIF-Liste mit PixelLab, Paket P25 (22. Dezember 2026)

- **Sprünge brauchen Platz in der Zelle.** Beim Sitcom-Vater (Nr. 95, `tools/nacharbeit/gifs25_pixellab.py`) füllte der Stand die Zelle fast ganz aus; im Sprung zog er nur die Knie an, der Kopf blieb auf Stehhöhe. Abhilfe: Bogen mit `_hoeher` oben erweitern (Fußpunkt bleibt unten) und die Luftbilder im Skript entlang einer Flugkurve anheben.
- **Sprung ohne GIF in drei Läufen:** Stand→Hocke, Hocke→Luft, Luft→Hocke, jeweils mit festem Anfang und Ende und der Reihenfolge im Prompt („first the legs stretch while the toes still touch the ground, then both slippers leave the ground“). Alle drei passten im ersten Lauf (3 Generierungen); das Aufrichten ist der erste Lauf rückwärts.
- **GIF aus dem Spiel-Sprite: umrechnen statt neu zeichnen.** Bekommt Gemini das vergrößerte Spiel-Sprite als Vorlage, trägt das GIF schon die richtige Figur. `tools/nacharbeit/gif_umzeichnen.py` rechnet es auf die Zelle um; drei Schritte machen den Unterschied zu `gif_einpassen.py`: nur Farben der gezeichneten Posen, Außenrand in der Umrissfarbe, dünne dunkle Striche in der Linienfarbe des Sprites. Neun Animationen (Nr. 94, 96–103) brauchten so nur zwei PixelLab-Generierungen. Farben, die Gemini verschiebt (Hammer), vor der Palette umfärben.
- **Verwischte GIF-Bilder weglassen** und die Lücke mit den Nachbarbildern schließen; nur wo ein Bild fehlt (Wurf bei Nr. 96), mit PixelLab zwischen zwei sauberen Posen füllen.
- **Dünne und starre Teile einzeln nachziehen:** Seil in einer Farbe mit Umriss, Lupenglas als geschlossene Fläche, Dose aus der gezeichneten Pose. Fliegt etwas aus der Hand, ist es ein eigenes Bild mit Tween (`welt_4.gd _dose_fliegt`, `room_thronsaal.gd _stab_fliegt`); der Bogen muss dann nicht wachsen.
- **Gemini lässt Figuren im GIF wandern oder schrumpfen** (Wilma, Schwan, Zeldina). Schuhe bzw. Wasserlinie je Bild ausrichten, Größe mit `dehnen` ausgleichen.
- **Godot läuft auch in der Cloud:** Release-Zip von GitHub laden, einmal `--import`, dann mit `xvfb-run` und `--rendering-driver opengl3` Räume aufnehmen. Dabei fiel auf, dass Zeldinas Geste 0,1 s vor dem Bildwechsel endete und der Stab kurz verschwand; im GIF-Vergleich war das nicht zu sehen.
- **Nach jeder Änderung an einem Bogen vor der Raumaufnahme noch einmal `--import`.** Sonst zeigt Godot die alten Bilder mit den neuen Bildnummern.
- **Nachbesserung nach dem Fable-Review (23.12.2026, R6-PR-309, 310, 312):** Die Palette des Sprites reicht bei Händen nicht, weil Schatten zwischen den Fingern in Jackenfarbe fallen; Hände je Bild einzeln auf Hautfarbe setzen. Seile nach dem Umrechnen auf einen Bildpunkt ausdünnen und Umriss neu ziehen, sonst frisst der Umriss Lücken. Eine Seilrolle muss dünner werden, solange das Seil draußen ist.
- **Übergabe von eigenem Bild zu Geste** (Stab, Dose) an die Position der Geste binden, nicht nur an eine gleich lange Zeit; bei Rucklern fehlt der Gegenstand sonst für ein Bild.
- **Zwischenbild ohne neue Generierung (24.12.2026, Sitcom-Vater `arme_hoch`):** Ausholen aus einer anderen Geste derselben Figur nehmen (`aufspringen`), Arme spaltenweise senken statt drehen (Hände und Gegenstand starr mitführen), so bleiben die Linien sauber. Vor dem Zeigen je Bild prüfen: Pupillen da, Gegenstand liegt auf den Händen, nichts berührt den Zellrand.

## Gesten mit Zwischenbildern aus PixelLab, Paket P18 (21. Dezember 2026)

Neun Gesten (Smaugi schniefen; Sobek an Land gähnen; Stabmacher mustern; Steinmetz Staub pusten, Stirn wischen; Straßenmusiker stimmen; Super-Siegfried gähnen; Tiro Tafel glätten, umsehen) über Weg C, `tools/nacharbeit/gesten18_pixellab.py`, 15 Generierungen (drei Läufe verworfen). Toadi keuchen bleibt: Atemschleife mit Wechseln unter 200 px, springt nicht.
- **Figuren breiter als 256 px** (Smaugi 310 px): PixelLab nimmt höchstens 256×256. Den rechten 256-px-Ausschnitt hochladen und im Rohstreifen die Spalten links davon (Schwanzspitze, bewegt sich nicht) aus Pose A einsetzen; Bild 0 bleibt so die volle Pose A, die Lage stimmt.
- **Posen vor dem Lauf richtig zuordnen.** Smaugi 0→2 war nur Mund und Atemwölkchen; PixelLab hat dazwischen das ganze Wischen erfunden. Der harte Wechsel war 0→1. Erst Posen vergrößert nebeneinander ansehen, dann die Wechsel festlegen.
- **Rückweg aus dem Hinweg.** Bei Sobek ist Pose 2 fast Pose 0; der eigene Lauf 1→2 hielt das Maul bis Bild 7 offen. `ERSATZ` spielt 0→1 rückwärts und spart den Lauf.
- **Erfundene Effekte auslassen.** Tränen, Staubwolken und lose Brillen sind in den Spielposen nicht da und würden ein Bild lang aufblitzen; diese PixelLab-Bilder über `AUSLASSEN` weglassen, lose Punkte mit `NUR_RUMPF`.
- P18 Nachtrag 23.12.: Werkzeugfarbe getrennt von der Haut (Steinmetz-Meißel war hautbraun). Automatisches Finden kleiner Hautflächen trifft Finger und Zehen; zuverlässig sind von Hand bestimmte Kästen je Bild (`MEISSEL` in gesten18_pixellab.py), nur Hauttöne darin umfärben und auf alle Animationen der Figur anwenden, sonst springt die Farbe zwischen den Bewegungen. Kästen nahe dem Lendenschurz meiden: das helle Tuch hat denselben Ton wie das Glanzlicht.
- P18 Nachtrag Fable-Review 23.12.: Gezeichnete Gemini-Posen mit fremdem Gesicht (Steinmetz frontal, Tiro mit Augen am Rand) lassen sich ohne Neuerzeugung retten: Kopf aus dem Stand als zusammenhängende Fläche (Labeling ab einem Saatpunkt im Gesicht, so bleibt der Hammer draußen) einsetzen, in den Zwischenbildern anteilig versetzt; für einen Blick zurück den Stand-Kopf spiegeln. Vorher prüfen, ob ein anderer offener PR den Bogen vergrößert (PR 167: Steinmetz-Zelle 168 × 222, Figur um 10/14 px versetzt): Kästen im Skript über den gemessenen Versatz führen, dann läuft es auf beiden Ständen. Raumaufnahme mit Geste: `Spiel.testmodus` schaltet Gesten aus, für die Aufnahme kurz auf false.
- P18 Nachtrag Animationsprüfung 24.12.: Doppelte Fassungen (Steinmetz-Meißeln aus PR 167, Stabmacher-Gang aus PR 153) als Bogen samt JSON aus dem fremden PR übernehmen und das eigene Skript darauf laufen lassen; Bogenweite Umfärbungen müssen fremde Animationen auslassen (`FREMD`), danach Zelle für Zelle gegen den fremden PR vergleichen. Gezeichnete Gemini-Posen mit anderer Linienfarbe innen (Blau statt Dunkelrot) und cremefarbenen statt weißen Tupfen lassen sich über Farbtausch angleichen; fehlende Schatten an unbewegten Teilen (Flügel) aus Pose 0 übernehmen.

## Gesten mit Zwischenbildern aus PixelLab, Paket P19 (21. Dezember 2026)

Zehn Gesten (Tourist Stirn wischen; Touristin Amphore, Fächeln und Mustern; Weinender Mann weinen; Wonder Wilma zeigen; Zappmann Arme ausbreiten, Monitorwand, Publikum; Zauberbesen fegen, Haarspur) über Weg C, `tools/nacharbeit/gesten19_pixellab.py`, 19 Generierungen (zwei Läufe verworfen). Zappmann sitzen bleibt: spielt nur das Sitzbild, springt nicht.
- **Erfundene Körperteile.** Beim Zauberbesen hat PixelLab unter den Borsten Beinchen gezeichnet. „The broom has NO legs“ plus `subject_description` mit „no legs“ half größtenteils; die Reste entfernt `DUENN` (dunkle Pixel ohne hellen 4er-Nachbarn ab einer Zeile, in drei Schritten von außen), die Bilder mit deutlichen Beinen fallen über `AUSLASSEN`.
- **Requisit rollt sich auf.** Wilmas Lassorolle wurde bei PixelLab zum fliegenden Seil. Hüfte abwärts aus der näheren Pose (`UNTERKOERPER`) und die ersten zwei Bilder auslassen; der Arm hebt sich dann in vier Stufen.
- **Weiße Sprenkel** (Schweißtropfen beim Tourist) übersteht `krumen_weg`, weil sie am Umriss hängen. `HELL_WEG` nimmt fast weiße Gruppen unter 8 px am Rand weg und füllt sie innen mit der Nachbarfarbe; ein Bild mit Sprenkeln in Hut- und Hautfarbe fällt ganz.
- **Schleifen nicht zu träge machen.** Bei Schleifen (Fegen, Haarspur, Weinen) höchstens zwei bis drei Zwischenbilder je Wechsel (`ZWISCHEN`), sonst wird die Bewegung doppelt so lang.
- **Wilmas Sprung Stand→Joggen** (Rückmeldung zu P3) zeigt sich nur im Vergleichs-GIF: Kein Skript lässt Wilma laufen, „joggen“ ist bei ihr nur Ersatzgang. Ein Anlauf bräuchte eine eigene Start-Animation im Gang-Code (`laufen_zu`); das lohnt erst, wenn sie im Spiel läuft.
- **Rückmeldung Sebastian 22.12., ohne Neuerzeugung gelöst.** Die gezeichnete Gemini-Pose war die Ursache, nicht PixelLab: Wilmas Lassorolle hing unter der Faust (`lasso_in_hand` schiebt sie nach oben), Zappmanns Haar in Publikum/Monitorwand war flach bläulich (`haar_aus` setzt das Haar aus Pose 0 ein), die Besen hatten braune Augen auf braunem Grund (`besen_struktur`: Augen/Mund dunkelblau, Strähnen in den Borsten, auf alle Bilder). Vor dem Einbau Requisit in der Hand, Haarfarbe und Gesichtskontrast der Posen gegen den Stand prüfen.
- **Fable-Review 23.12. (R6-PR-301/310/313).** Touristin: Fächer und Amphore wechselten schon in den gezeichneten Posen die Hand. Zwei Posen mit PixelLab `edit_image_pro_flash` neu (Höhe auf ein Vielfaches von 4 auffüllen, sonst Fehler; „the arm in FRONT, nearest to the viewer“ statt links/rechts, sonst nimmt es die falsche Hand; Haar wird bei der Palettenkorrektur schwarz, deshalb Kopfpixel aus der alten Pose zurück), dann die Übergänge neu (7 Generierungen, 6 je Edit). Wilma: Zeigepose 9 px größer als der Stand, die Zwischenbilder wachsen jetzt stufenweise mit fester Fußlinie (`groesse_angleichen`). Lose Punkte: feste Pixelstellen je Pose plus `lose_punkte_weg` (Gruppen bis 4 Punkte).
- **Animationsprüfung 24.12. ohne neue Bilder gelöst.** Weinender Mann: Hosenfarbe über eine Maske aus Pose 0 angleichen (die Beine stehen still); Stäbchen, die erst im PixelLab-Übergang auftauchen, als feste Pixel in die Schale von Stand, Reden und Pose 0/1 setzen. Zauberbesen: eine gezeichnete Pose, die aus dem Rahmen fällt, nur aus der Folge nehmen (`FOLGE_OHNE`), die Zwischenbilder links und rechts davon schließen den Bogen.

## GIF-Liste mit PixelLab, Paket P20 (22. Dezember 2026)

Zehn Animationen (Goblin gähnen; Hermes Tasche; Hyäne lachen; Kalle Tabelle, zeigen, Jubel; Klon Hausschuh; Kommissar umsehen, abführen; Leonidas dehnen) nach Sebastians GIFs 44–53, `tools/nacharbeit/gifs20_pixellab.py`, 43 Generierungen.
- **Bewegung aus dem GIF in Worte fassen** und PixelLab zwischen zwei gezeichneten Posen laufen lassen (`animate_image_pixminimax` mit festem Anfang und Ende). Das hält Zeichnung und Farben des Spiels, ohne Skelett. Gibt es die Endpose im Spiel nicht (Becher über dem Kopf, Knie hoch), dient das verkleinerte GIF-Bild als Ende; eingebaut werden nur die Bilder davor.
- **Graue Flächen werden durchsichtig.** PixelLab hielt Kalles graue Hose für Hintergrund. Auf grauem Vorschaugrund war das nicht zu sehen. Bögen deshalb immer auf kräftigem Magenta oder Grün ansehen. Abhilfe: Startbild auf deckendem Magenta, `no_background=false`, danach selbst freistellen (der Hintergrund wechselt von Bild zu Bild die Farbe).
- **Fußhöhe aus dem Stand nehmen.** Kalle und Klon stehen in der Zelle 8 Zeilen über dem Rand. Auf den Zellenrand gesetzt, sacken sie beim Start der Geste ab. `fussreihe()` misst die Figur ohne lose Bodenstriche.
- **Farbwechsel in der Endpose vorher ausgleichen.** Leonidas’ Haut und Kalles Laptop hatten in den alten Posen andere Farben als im Stand. Bei zwei harten Bildern fällt das kaum auf, in einer fließenden Bewegung sofort. Erst die Endpose umfärben, dann animieren lassen.
- **Requisiten vor dem Animieren prüfen** (Sebastian 22.12.): Der Kommissar hielt in der alten Umsehen-Pose das Buch in der anderen Hand und die Zigarre in der Hand statt im Mund. Je Endpose fragen: welche Hand, welcher Gegenstand, was ist im Mund? Auch angeschnittene Finger (Kalle) und fehlende Sohlen (Leonidas, im Stand) stammen aus den alten Bögen und fallen erst in Vergrößerung auf.
- **Zellen können zwei Animationen gehören** (Prüfbericht 23.12., R6-PR-302): Hermes’ `tasche` und `reden_pose_ein` zeigen auf dieselben Zellen; beim Ersetzen der einen war die andere leer. Alte Zellen nur leeren, wenn keine andere Animation darauf zeigt, und vor dem Speichern prüfen, dass keine Animation eine leere Zelle hat (`bauen()` bricht sonst ab).
- **Gesicht aus dem Stand einsetzen**, wenn sich der Kopf nicht dreht: PixelLab und alte Endposen zeichnen das Gesicht leicht anders (Kommissar, Leonidas). Lage über die Schädelform suchen, Kopf des Stands samt Zigarre einsetzen, Hals schließen. Dasselbe gilt für Schuhe, die stehen bleiben.
- **Gegenstände brauchen eine Herkunft:** Kalles Blatt lag plötzlich am Boden. Jetzt rutscht es beim Hocken aus der Weste und wird am Ende wieder eingesteckt.
- **Beine im Schnitt des Stands** (Animationsprüfung 24.12., Leonidas): Das Lauf-Rig zeichnete weite Hosen mit schwarzen Kanten. `tools/lauf_rig/leonidas_beine.py` nimmt nur die Gelenkwinkel und zeichnet das Bein neu: weiche Mittellinie, Breite von der Hüfte zum Bündchen verjüngt, Streifen, Schuh aus dem Stand in voller Größe. Gut übertragbar auf andere Figuren mit schlichter Hose.
- **Gespiegelte Pose prüfen, bevor man neu zeichnet:** Leonidas drehte sich beim Schrei nach links weg, weil die gemalte Pose falsch herum war. Gespiegelt passt der Oberkörper genau auf die Beine des Stands.

## 30. GIFs 84–93 direkt vom Raster (22. Dezember 2026)

- **Vergrößerter Spiel-Sprite als Gemini-Vorlage macht PixelLab überflüssig.** Das GIF behält Maßstab und Lage der Vorlage. Jedes Bild lässt sich darum genau auf das Spielraster abtasten (4×4 Proben je Spielpixel, mittlere Farbe), mit Farbabgleich über GIF-Bild 0 gegen den Stand und der Palette der Figur. Zehn Animationen, 0 Generierungen (`tools/nacharbeit/gifs24.py`). Der Maßstab liegt 2 bis 2,5 % über dem rechnerischen, also immer an Bild 0 einmessen.
- **Magenta-Ränder** werden beim Abtasten zu roten und lila Punkten: Randpixel mit Magenta-Anteil gleich als Umriss zählen.
- **Bei großen Figuren (Maßstab unter 1,6) gehen Innenlinien verloren.** Was sich nicht oder nur geneigt bewegt, aus dem Stand übernehmen: ganzer Körper von Schmidt am Kopierer. Bei der Rebellin wirkte das Gemisch aus scharfer Jacke und weichem Kopf im Wechsel zum Stand falsch: Jetzt sind Kopf, Jacke, Karton und Hände Ebenen aus dem Stand, das GIF gibt nur Lage und Drehung je Bild vor.
- **Kleine Merkmale (Auge, Marke, Schnauze) wechseln beim Abtasten von Bild zu Bild Farbe und Form.** Auf einem Bogen mit allen Bildern vergrößert vergleichen und aus dem Stand einsetzen.
- **Gemini dreht Gegenstände im Maul nicht mit.** Das Schwert der Ziege blieb von vorn gleich lang und sprang dann auf die andere Seite. Abhilfe: Klinge je Bild verkürzen, bis sie zum Betrachter zeigt, dann auf der anderen Seite wieder wachsen lassen.
- **GIF-Rand prüfen:** Beim vollen Strecken schnitt er die Hand des Schreibers ab. In der Vorlage über der Figur mehr Platz lassen; sonst die ganze Hand aus dem Nachbarbild ans Handgelenk setzen.
- **Erst die alten gezeichneten Posen ansehen (23.12.2026).** Die Max-Nummern 13 und 18 wurden mit einem Umrechnen des GIFs dreimal bemängelt (Hose ohne Struktur, Kopf sitzt nicht, Farben). Die alten Posen im Bogen waren sauber gezeichnet: Jeans, Aufschläge, Sohlen und Zeichen auf Stand-Töne setzen, dann PixelLab-Übergänge (pixminimax) zwischen ihnen, letztes Bild gleich dem Stand. Übergänge an einem erzeugten Bild fortsetzen, wenn dessen Füße besser stehen als die gezeichnete Pose. Schwunglinien fallen weg, wenn nur das größte zusammenhängende Stück bleibt.
- **Kopf in Gängen von vorn und hinten:** ein Kopf für alle Bilder, von Hand nachgezeichnetes Gesicht, Lage aus dem geglätteten Kapuzenversatz. PixelLab zeichnet Nase und Mund je Bild anders und schiebt den Kopf bis 5 Pixel zur Seite.
- **Breitere Zellen können die Texturgrenze sprengen (23.12.2026):** Morphäus' Bogen war nach dem Verbreitern 18.480 px breit, im Raum war er ein schwarzer Kasten; die GIFs aus dem Bogen zeigen das nicht. `breiter()` bricht jetzt auf mehr Zeilen um, `pruefen.py` meldet Bögen über 16.384 px und Bögen, deren Größe nicht zur JSON passt. Neue Animationen vor der Abnahme immer einmal in Godot im Raum aufnehmen.
- **Neue Max-Bilder immer auch für den Käsemann (24.12.2026):** Der Fable-Bericht fand den Käsemann in Kapitolis mit der alten Lichtröhre, weil fünf Bewegungen von `kaesemann_nachziehen()` ausgenommen waren. Die Ausnahmeliste ist weg; `tools/nacharbeit/kaesemann_gifs2.py` lässt den Umhang dem Rücken folgen und passt auch bei Sitzen, Ausfallschritt und Flug. Bewegungen beginnen und enden mit dem Stand-Bild, sonst ruckt es beim Wechsel.
- **Bögen auf Magenta ansehen, nicht auf Grau (24.12.2026):** Kalles graue Hose war in elf Bildern durchsichtig und fiel auf der grauen Vorschau nicht auf. `tools/nacharbeit/max_putz.py` bringt GIF-Bilder von Max auf die Machart des Stands (dünne Falten statt breiter Schatten, Schuhkappen hautfarben, Zeichen türkis).

## 47. Vier GIFs mit PixelLab, Paket P22 (22. Dezember 2026)

Max Tasche, Sneaker, Wenden und Käsemann Werfen, `tools/nacharbeit/gif22_pixellab.py`, 24 Generierungen (davon 12 verworfen).
- **Das GIF gibt Ablauf und Takt vor, die Bilder kommen aus gezeichneten Posen.** Der Weg über das Skelett (Weg A) brachte bei Tasche und Werfen die richtige Bewegung, blähte aber Ärmel und Pulli auf und ließ die Falten weg. Übergänge zwischen gezeichneten Posen (Weg C) sahen deutlich besser aus und kosteten nur 1 statt 5 Generierungen je Bewegung. Weg A nur noch nehmen, wenn es keine passenden Posen gibt.
- **Posen vor dem Hochladen auf das Standbild bringen:** Schuhe, Aufschläge und Jeansfarbe aus dem Stand, helle Falten als dunkle Innenlinien. Fehler in der Pose stehen sonst in jedem Zwischenbild.
- **Gegenstand in die Pose einsetzen** (grüne Bananenschale statt gelber Kugel). PixelLab holt ihn dann von selbst hervor. Beim Wurf malt es einen langen Farbbogen; den entfernt das Skript und setzt die fliegende Schale aus dem Inventarbild.
- **Ohne festes Endbild** kam die leere, offene Hand sauber heraus. Das lohnt sich, wenn es nur eine Pose gibt.
- Käsemann behält bei Tasche, Sneaker und Wenden die alten Bilder (in Welt 4 nicht gespielt), `kaesemann_pruefen.py` überspringt sie (`NUR_MAX`).
- **Geste auf ein Wort am Satzende** (Wurf auf „Ich werfe.“): nicht nach festen Sekunden starten, sondern nach der Restzeit der Aufnahme (`Klang.stimme_rest`), dann stimmt es auf Deutsch und Englisch. Für Klicks und fehlende Stimme gibt es nach dem Satz einen zweiten Auslöser (`welt_4.gd`, `_wurf_vorbereiten`/`_wurf_abschliessen`). Godot läuft auch in der Cloud (Release-Zip, `--import`, `xvfb-run`), so fiel auf, dass Max nach der Geste stumm weiterredete.
- **Nachbesserung am 23. Dezember (6 weitere Generierungen, 2 verworfen):** Zwischenbilder verändern Gesicht, Käsemaske und Schuhe schleichend, in Spieltempo fällt es trotzdem auf. Abhilfe ohne neue Erzeugung: Kopf und Schuhe des Standbilds geneigt auf jedes Bild setzen (`gif22_kopf_schuhe.py`, Drehen mit Scale2x, damit die Kanten einfarbig bleiben). Vor dem Zeigen jedes Bild mit dem Kopf und den Schuhen im Stand vergleichen.
- **Bei Paaren (Schuhe, Hände) Bild für Bild prüfen, welche Seite gemeint ist.** Beim Sneaker griff Max am Ende zum anderen Fuß. Hin- und Rückweg sollen dieselben Bilder benutzen. Ausnahme ist alles, was nur einmal passiert: Beim Anziehen rieselte wieder Sand, weil das Bild mit Sandstrahl rückwärts mitlief.
- **Gesichter bei jeder Pose vergrößert ansehen:** PixelLab ließ beim Sneaker in zwölf Bildern Nase und Mund weg und mischte Hautton in Auge und Ohr der Katze. Das Gesicht aus einer gut gezeichneten Pose derselben Bewegung passt mit einem festen Versatz je Bild (`gesicht_setzen`).
- **Requisiten im Raum an der Figur messen:** Regiestuhl und Sessel im Werbe-Set waren so hoch wie Max. Verkleinert mit `werbe_set.py`; danach Klickflächen in `tools/layout`, in der `.tscn` und die Bildschirm-Referenz nachziehen.

## 30. GIF-Paket P21 mit PixelLab (22. Dezember 2026)

Löwe Sprung und Krone ohne GIF (Gemini lehnt den Löwen wegen Drittrechten ab), `tools/nacharbeit/gif21_pixellab.py`, 6 Generierungen, kein Lauf verworfen.
- **Erst die Schlüsselposen richten, dann Übergänge erzeugen.** Absprung und Landung waren kleiner als der Stand, ohne Auge und ohne Schwanz. PixelLab übernimmt solche Fehler in jedes Zwischenbild. Aus dem großen Gemini-Bild neu verkleinert (Kopf so groß wie im Stand) stimmten alle sechs Übergänge im ersten Lauf.
- **Fehlt ein Zustand, eine Pose dazwischensetzen.** „Steht ohne Krone“ (Endpose, Krone wegretuschiert) trennt Landung und Griff zur Krone, so erscheint die Krone erst in der Pfote.
- **Flughöhe messen.** Der Schwerpunkt je Bild zeigte zwei Hüpfer, weil die gestreckte Pose tiefer in der Zelle lag als der Absprung. Verschieben je Bild macht daraus einen Bogen.
- **Erst den Ablauf im Raum klären, dann zeichnen.** Der erste Einbau war sauber, passte aber nicht zur Szene: Der Löwe hüpfte auf der Stelle, und die Krone kam aus dem Nichts. Neu (Sebastian, 22.12.): aufstehen, brüllen, Krone ins Maul, auf den Felsen, aufsetzen. Weitere 12 Generierungen, wieder keine verworfen.
- **Gegenstand schon ins Anfangs- und Endbild malen.** Die Krone lag bzw. steckte gezeichnet in beiden festgehaltenen Bildern; PixelLab führte sie dann in allen Zwischenbildern richtig mit.
- **Weg im Spiel, Pose im Bild.** Flugbilder stehen mit den Pfoten auf der Fußlinie, `welt_4.gd` bewegt die Figur zwischen Absprung- und Landebild (`bild_zeit`). Die rollende Krone ist ein eigenes kleines Bild und braucht keine Animation.
- **Sprungrichtung muss zum Ziel passen.** Vom Platz direkt vor dem Felsen ging der Sprung fast senkrecht hoch, die Pose zeigt aber schräg nach vorn. Mit Anlauf von links (drehen, ein Doppelschritt, wenden) stimmt beides. Eine Drehung über den Rücken gelang PixelLab im ersten Lauf, wenn das Endbild die gespiegelte Pose auf denselben Füßen ist.
- **Bewegung zur Aufnahme stellen.** Lautstärke der Stimmdatei ansehen und die Folge danach legen: Die Hyäne kippt jetzt beim „HAHAHAHA!“, und dabei fällt die Krone.

Max barfuss, aufheben, zeigen, schulterzucken, Hexenschuss-Gang (GIF-Bewegung auf das Spiel-Sprite, 30 Generierungen, davon 3 verworfen).
- **Gänge von Max aus dem Seitengang-Bauplan, nicht aus Beinen plus fremdem Oberkörper.** Die PixelLab-Beine unter dem Stand-Oberkörper fielen bei Sebastian durch (22.12.): Knie neben dem Saum, kein Hüftansatz, Ärmel wie ein Umhang. Neu mit `tools/lauf_rig/seitengang.py` wie `walk`, je eine eigene JSON: `barfuss` mit gezeichnetem Fuß, dessen Zehen beim Abrollen flach bleiben („ballen“, „zehen_ab“), `hexenschuss_gehen` mit dem Rumpf der Pose, kurzem Schritt und Hinken (acht „bob“-Werte). 0 Generierungen, Füße rutschen nicht.
- **Pulli-Gesten von Max nicht mit PixelLab.** `aufheben`, `zeigen` und `schulterzucken` blähten sich auf (Rumpf bis 63 statt 49 px, R6-PR-306), auch nachgezeichnete Linien halfen nicht. Vor dem Einbau Rumpfbreite je Bild gegen den Stand messen. Ersatz kommt aus dem Max-Baukasten.
- **Stand nach einer Geste aus deren letztem Bild ableiten.** `loewe_krone` war anders gezeichnet als `krone_aufsetzen`, der Wechsel fiel auf (R6-PR-305). Ruhe und Reden sind jetzt PixelLab-Schleifen mit dem letzten Gestenbild als Anfang und Ende, in derselben Zelle; dadurch entfällt auch der Versatz im Code.
- **Haltende Schleifen brauchen mehr als zwei Bilder.** Die liegende Hyäne wechselte nur zwischen zwei Bildern (R6-PR-313); eine Schleife mit 12 Bildern kostete eine Generierung.
- **Geschätzte Gelenke gegenprüfen.** Nah und fern waren in zwei von fünf Schätzungen vertauscht.
- **Aufheben: tiefster Griff in die Mitte der Folge** (gilt auch für den Ersatz)**.** `spiel.gd` lässt das Ding bei der Hälfte der Geste verschwinden.
- **Käsemann mitziehen.** Ändert sich eine Max-Bewegung, braucht das Käsemann-Blatt dieselben Bilder mit Maske und Umhang, sonst meldet `kaesemann_pruefen.py` Fehler.

## 30. Bild nach Text, Welt 4 (Fable-Review Paket E, 24. Dezember 2026)

- **Mehr Figuren ohne neue Figuren:** `CQFigurKopien` (game/skripte/objekte/cq_figur_kopien.gd) stellt stumme Kopien einer Figur in den Raum, die in jedem Bild ihr Bild zeigen (Gleichschritt, gemeinsam ins Grab, Einfrieren bei angehaltenem AnimationPlayer). `folgt` legt fest, welche Animationen die Kopien mitmachen; sonst bleiben sie in der Ruhe-Schleife (eine Wache redet, ein Zombie verbeugt sich allein). Größe nach Tiefe über `CQRaum.skala_bei(y)`.
- **Unter `Characters` nur echte Figuren.** Popochius `has_character` liest von jedem Kind `script_name`; ein fremder Knoten dort bricht `_figuren_anwenden`. Kopien und Deko gehören unter `Props` (sortiert trotzdem mit den Figuren).
- **Figurenplätze stehen zweimal:** im Layout und in `room_<id>.tscn` (Position der Figur, Props mit Polygon). Beim Umstellen beides ändern, sonst steht die Figur im Spiel am alten Platz.
- **Bilder mit Schrift im Raum** bekommen eine englische Fassung `<name>_en.png`; `CQRaum.bild_in_sprache` nimmt sie für `vordergrund`. Leuchtfliesen und ähnliche Effekte liegen über allem auf ihrer Fläche: Figuren dahinter stellen, nicht darauf.
- **Raumaufnahme mit Effekten:** Effekte entstehen nur ohne Testmodus. Für Aufnahmen den Testmodus nach dem Raumwechsel ausschalten und `_effekte_setzen()` aufrufen.

## 48. Speichern und Abläufe (24. Dezember 2026, Review R6 Paket A)

- **`in_szene` allein sagt nicht, ob gerade etwas läuft.** Zwischen zwei Szenen eines Ablaufs und in offenen Auswahlmenüs ist es null. Speichern und Laden fragen darum zusätzlich `Spiel.ablauf_offen()`. Wer außerhalb der Regeln eine Szenenfolge startet, umschließt sie mit `ablauf_beginnt()` und `ablauf_endet()`.
- **Spielstände tragen Laufflächen aller Räume.** Nach einer Änderung am Raumbild galten in alten Ständen die alten Flächen. Beim Laden kommt deshalb nur noch „an/aus“ aus dem Stand, die Form immer aus dem Raum.
- **Neustart mit den Argumenten von `OS.get_cmdline_args()`:** Godot liefert den Bildschirmtreiber mit anderer Schreibweise zurück, als es ihn annimmt. Solche Argumente vor dem Neustart entfernen.

## 49. Führung und Bedienung (24. Dezember 2026, Review R6 Paket B)

- **„Nichts mehr offen“ darf nur kommen, wenn wirklich nichts offen ist.** In Welt 4 ist jeder Sender per Taste erreichbar, die Raumsperre in `Zustand.status()` hielt Schritte trotzdem zu. Ausnahmen stehen in `ERREICHBAR_AB`, `ERST_NACH_RAUM` und `VERPASST`. Liegt nur noch ein Gegenstand herum, zeigt die Regel `hinweis_liegt` darauf (geschriebener Text ohne Stimme).
- **Auswahlmenüs mit „A, B, C“ oder „Bild 1 bis 4“ brauchen den Inhalt im Menü.** Die Quizantworten werden aus Gerds vertonter Zeile gelesen (`_quizkarte`), die Einzelbilder aus Raumbild und Figur gezeichnet. So bleibt der Ton unverändert.
- **Jede Überlagerung braucht einen Rückweg und die Pfote.** Das Bild-in-Bild war der letzte Bildschirm ohne Esc.
- **Klickflächen von Minispielen, die auf jeden Klick hören** (Tanz), müssen ihre eigenen Knöpfe ausnehmen, sonst zählt der Knopfdruck als Spielzug.

## 50. Einbau, Plätze, Klickflächen (24. Dezember 2026, Review R6 Paket C)

- **Klickflächen ohne Bild fallen erst beim Hinsehen auf.** Skriptzeilen mit „Ansehen: …“ erzeugen in `godot_raeume.py` automatisch einen Hotspot. Gibt es das Ding im Raum nicht (Gegenstand aus dem Inventar), gehört es unter `ohne:` im Layout, und die Zeile hängt am Inventar.
- **Plätze von Figuren immer mit allen Gästen prüfen** (mit und ohne Modell 08/15). Gehpunkte zum Reden dürfen in keiner anderen Figur liegen; `finale_anspiel` und `welt_4_anspiel` prüfen das (`standplatz_probleme`).
- **Eine Figur, die nicht mehr nachläuft, kann etwas verdecken.** Seit der Partner auf seinem Platz neben der Lauffläche bleibt, stand Max vor dem Ohrensessel und Pixel kam nicht mehr daran. Nach „Wechsle zu mir“ macht Max darum Platz.
- **Größere Tiere brauchen eigene Klickflächen** (`KLICKFLAECHEN` in `cq_figur.gd`). Klickwege, die am Bildrand auf den Boden klicken, danach neu laufen lassen.

## 51. Schluss inszenieren (24. Dezember 2026, Review R6 Paket D)

- **Über den Abspann-Fotos keine Sprechblasen.** Popochius Blasen liegen unter der Foto-Ebene und warten auf einen Klick, den niemand erwartet. `Spiel.sagen_ueber_bild()` zeigt den Text auf der Ebene der Erzählzeilen und läuft von selbst weiter; mit `takt` im Tempo eines Lieds.
- **Kein Text in Bildern.** Unterschriften stehen als Text aus `ui.csv` über dem Foto, damit sie in jeder Sprache stimmen.
- **Was die Erzählzeile ankündigt, darf nicht schon im Hintergrundbild zu sehen sein.** Der gemalte Riegel wird bis zur Zeile durch ein Deckbild verdeckt (`tools/grafik_finale/luke_ohne_riegel.py`: Ausschnitt aus dem Grundbild, Farben linear an das neue Licht angepasst).
- **Lange Szenen teilen heißt: eine Handlung, die nur der Spieler auslösen kann** (Luke öffnen, Kuchen, Gerd ansprechen). Danach braucht jeder andere Klick eine Antwort und die Pfote einen Hinweis. Spielstände von mittendrin und Klickwege mitziehen.
- **`film an NAME 3` in den Klickwegen** (`--bild`) nimmt eine ganze Szene als Bildfolge auf. Damit fallen verdeckte Figuren auf, die Einzelfotos am Ende nicht zeigen (Oma kam in Opa aus der Luke).

## 52. Nachzügler (24. Dezember 2026, Review R6)

- **Eine Layout-Änderung ist erst im Spiel, wenn auch die Szene stimmt.** Rechtecke in `tools/layout/*.yaml` sind für schon angelegte Objekte nur Startwerte. Neue Objekte legt `--cq-bauen` an, verschobene müssen in der `room_*.tscn` nachgezogen werden. Nach `--cq-bauen` immer `git diff` ansehen: Der Lauf hat im Rauschen die Lauffläche `Boden` gelöscht und `project.godot` umgeschrieben, beides zurückgenommen.
- **Schritte aus einer Szenenliste nach der Szene wiederholen, wenn das Bild daran hängt.** Mit Esc fielen die Scherben der Keksdose aus. Die Funktion muss dafür mehrfach laufen dürfen.
- **Zwei Funde, die sich im Raum ähneln, mit einer Probe je Fund prüfen** (`funde/…txt`, Stand holen, klicken, Foto). Das volle Durchspiel war grün, obwohl das zweite Tor im Rauschen noch fehlte.
- **Kostümvarianten nur mit den Bewegungen bauen, die im Kostüm laufen können.** Der Käsemann war eine Kopie aller 80 Bewegungen von Max, 20 davon kommen vor. Jede Änderung an Max musste umsonst nachgezogen werden. Ermitteln: Räume und Schalter der Variante, dann die Gesten-Tabellen und `max_geste`, zuletzt ein Probelauf, der fehlende Bewegungen meldet.
- **Klickwege nach Minispielen mit `bis` auf das Ergebnis warten lassen, nicht mit `warte 2`.** Ciceros neuer Abgang (R6-FA-11) machte das Ringen etwas länger, und der Klicktest Welt 2 brach im Hauptstand ab, obwohl das Spiel in Ordnung war. Jetzt wartet er, bis der Paraden-Plan in der Reisetasche liegt.


## 53. Gesten mit PixelLab: Prüfen und Nachzeichnen (24. Dezember 2026)

- **Kontaktbogen reicht nicht.** Geteilter Kopf (Waldemar), schwebendes Buch und dritter Arm (Klon) waren im kleinen Bogen nicht zu sehen. Jedes Bild mindestens dreifach vergrößert ansehen und je Bild fragen: Ist der Kopf ganz? Wie viele Arme und Hände? Welche Hand hält den Gegenstand, und ist es dieselbe wie im Bild davor? Ist der Gegenstand derselbe wie im Stand?
- **Ausschnitt nie durch den Kopf legen.** Animiert wird höchstens 256 x 256. Bei größeren Figuren muss der ganze bewegte Kopf im Ausschnitt liegen, sonst bleibt die obere Hälfte stehen.
- **Schlüsselpose mit kleiner Maske.** Erst mit `inpaint_image_pro_flash` nur Arm und Gegenstand in die Endpose setzen, dann mit `animate_image_pixminimax` Stand → Schlüsselpose. Ohne Schlüsselpose kamen drei Hände oder Gegenstände aus dem Nichts.
- **Gegenstand im Stand zuerst.** Humberts Krug war schon im Stand falsch gezeichnet; jede Geste übernahm oder änderte ihn. Erst den Stand richten (`stufe_b_feinheiten.py`), dann Gesten daraus erzeugen.
- **Palette mit Farbton-Gewicht angleichen.** Reiner RGB-Abstand macht aus grauen Rändern grüne oder braune Punkte.

## 54. Nacharbeit nach den Urteilen auf der Übersichtsseite (24. Dezember 2026)

- **Neue Zellen an die Stelle der alten setzen** (`tools/nacharbeit/nacharbeit_2412.py`), nicht hinten anhängen: Das Blatt wächst sonst mit jeder Runde. Danach die Zellnummern in `game/daten/mund/figuren.json` (`stufen`, `zu`) mitschieben.
- **Gemeinsame Merkmale zuerst am Stand festlegen.** Mutters Schuhe waren je Geste anders; geholfen hat ein Paar Schuhe für alle Bewegungen. Bei Max gelten Saum, Hosenlänge und Sohle des Stands.
- **Gruppen tanzen im Gleichschritt, in eine Richtung und auf der Fläche.** Gespiegelte Kopien daneben wirkten wie Einzelne. Der Haufen danach entsteht aus den Bildern des Umfallens, dann passt er in Größe und Farbe.
- **Wer hinter einem Tisch steht, braucht auch die Gegenstände auf dem Tisch im Vordergrund**, nicht nur die Tischfront.
- **Ein Wurf beginnt in der Hand.** Den Startpunkt am Bild messen, in dem die Hand sich öffnet, und die Figur vorher neben das Ziel stellen.
- **`--cq-bauen` hat im Friedhof den Laufbereich aus der Szene gelöscht.** Nach dem Bau `git diff game/game/rooms` ansehen.
## 54. Bildszenen statt Erzählsatz (24. Dezember 2026, Review R6-W4-215)

- Sturz in den Bottich und Albtraum: Schlüsselbild mit PixelLab `edit_image_pro_flash` aus dem vorhandenen Bild ändern, dann `animate_image_pixminimax` zwischen erstem und letztem Bild. Bis 256 × 256 klappt das auch mit einem Ausschnitt des Raums.
- Solange eine Bildszene Max und Pixel selbst zeichnet, die echten Figuren ganz ausblenden (`visible`), sonst stehen sie doppelt da. Ein Raumbild als Kulisse gehört auf z −1, sonst verdeckt es die Nebenfiguren.
- Die Erzählzeile steht oben bei y = 52. Spielt die Szene dort, `Spiel.erzaehl_y` für ihre Dauer umsetzen.
- Bilder derselben Figur aus verschiedenen Gesten haben verschiedene Fußhöhen in der Zelle: vor dem Einbau die Unterkanten messen.

## 55. Zweite Nacharbeit: Tempo, Übergänge und Verdecktes (25. Dezember 2026)

- **Tempo am Satz messen, nicht am Bild.** Viele Gesten dauerten unter einer Sekunde, der Satz dazu 4 bis 15. Ziel: etwa 45 % der Satzlänge, 2,2 bis 3,6 s, gehalten wird die Schlüsselpose (`folge`), schnelle Bewegungen wie Wurf und Sprung bleiben schnell. Redebewegungen brauchen eine unregelmäßige `folge`, sonst nicken sie im Takt.
- **Jede Geste im Raum ansehen, nicht nur auf der Seite.** Herr Viers Schale war von Topf, Gast und Kasten ganz verdeckt, Humberts Krug schwebte vor dem Fonduetopf.
- **Hineingehen mit Maske:** Tonne, Bottich und Kellertür zeigen die Figur als Kopie in einem `Polygon2D` mit `clip_children`. So verdeckt der Rand die Figur, statt dass sie davor oder dahinter springt.
- **Hingestelltes bleibt stehen.** Liegt der Gegenstand nur im Gestenbild, ist er mit dem nächsten Bild weg. Ab dem Bild des Loslassens ein eigenes Ding zeigen.
- **Leere Hände brauchen einen eigenen Gang.** Humbert trug den Krug im Gang; PixelLab macht aus einem Standbild mit gleichem ersten und letzten Bild (`animate_image_pixminimax`, 8 Bilder, 1 Gen.) eine saubere Schleife.

## 56. Dritte Nacharbeit: Gänge am Stück und Paare im Bild (25. Dezember 2026)

- **Gang aus der ganzen Figur statt aus Teilen.** `animate_image_pixminimax` mit demselben Bild als Anfang und Ende gibt einen geschlossenen Gang, bei dem Hose, Schuhe und Unterrock in jedem Bild gleich bleiben. Danach Schrittlänge messen (`tools/schritt.py`), sonst rutschen die Füße.
- **Zwei Figuren in einer Zelle: die zweite aus ihrem eigenen Bogen einsetzen.** Minka war beim Umgarnen größer als sonst und sprang beim Wechsel. Startbild deshalb aus beiden Stand-Sprites im Maßstab des Raums zusammensetzen und danach animieren.
- **Kopfbedeckung aus dem Kopf der Grundfigur ableiten.** Der Pilzhut war aufgemalt. Jetzt: normaler Max, Haare oben weg, Hut je Bild am Kopf ausgerichtet, für Seite, vorn und hinten.
- **Gegenstand im Raum bestimmt die Hand.** Gerds Hand am Glücksrad lässt sich nur in der Raumaufnahme beurteilen; Rad und Zug brauchen denselben Zeitpunkt (`RAD_ZUG_VERZUG`).
- **`game/.godot` nie per Hardlink in einen zweiten Arbeitsordner legen.** Der Import schreibt an Ort und Stelle und verdirbt den Zwischenspeicher beider Ordner. Lieber neu importieren.

## 57. Fünfte Nacharbeit: Blickrichtung und Gegenstände (25. Dezember 2026)

- **Alle Figurenblätter schauen nach rechts.** Dr. Werbepause war nach links gezeichnet: Er sah von Max weg und rannte rückwärts aus dem Bild. Auf der Übersichtsseite fällt so etwas nicht auf, nur im Raum. Nach neuen Blättern einmal alle Standbilder nebeneinander ansehen.
- **Ein Gesicht ändern heißt: in jeder Bewegung ändern.** Die neue Nase des Sitcom-Vaters steht in allen Zellen, auch im Sprung und auf der Kiste; die Lage kommt aus dem Vergleich von Auge und Ohr mit dem Grundbild.
- **Getragene Gegenstände vom Inventarbild ableiten** (Farbe, Rand, Merkmal wie der Kaffeering), nicht neu erfinden lassen.
- **Erstarren wirkt mitten im Schritt.** Eine angehaltene Pose mit gehobenem Bein und wandernden Augen liest sich sofort, hochgezogene Schultern nicht.

## 58. Sechste Nacharbeit: Größe halten, Mund und Reste (26. Dezember 2026)

- **Anfang und Ende dasselbe Stand-Sprite hält die Größe.** Archimedes, Fährmann und 08/15 wurden in alten Gesten größer oder kleiner. Mit demselben Bild als erstem und letztem (`animate_image_pixminimax`) bleibt die Figur gleich groß; danach je Bild den vorderen Fuß auf dieselbe Stelle schieben. Im Prompt sagen, was still bleibt („still hunched, never straightens up“).
- **Gang neu:** erst ein Schrittbild aus dem Stand-Sprite ändern lassen, Oberkörper aus dem Stand behalten, dann 12 Bilder mit diesem Bild als Anfang und Ende. Schrittlänge neu messen.
- **Reden sichtbar machen heißt: den Kiefer bewegen, nicht nur Pixel im Mund tauschen.** Kinn oder Bart 2 und 4 Bildpunkte nach unten schieben, Lücke dunkel füllen. Eine Maschine ohne Mund (Mutti) bekommt ein Bauteil, das aufklappt.
- **Hocken und Aufstehen mit Gegenstand:** Beim Freistellen bleiben Reste zwischen Beinen und Gegenstand stehen. Diese Zone bei jeder Hocke fünffach vergrößert ansehen.
- **Dieselbe Pose in zwei Bewegungen** (hier Ofentür `start` und `halten`) muss aus demselben Bild kommen, sonst springen Farbe und Linien beim Wechsel.

## 59. Siebte Nacharbeit: Gegenprüfung mit 187 Funden (26. Dezember 2026)

- **Erst handeln, dann reden.** Mehrere Bewegungen waren für sich gut, liefen aber vor oder nach dem Satz, zu dem sie gehören (Münze, Teig, Kekse, Bananenschale). Geste und Text zusammen im Raum ansehen, nicht nur auf dem Kontaktbogen.
- **Gesten mit dem Zeitpunkt „mit“ überschreiben eine gehaltene Pose.** Max richtete sich in der Zeitlupe auf, bevor er „Ich komm nicht mehr hoch“ sagte. Bei gehaltenen Posen keine zweite Geste auf dieselbe Zeile legen; Aufrichten gehört hinter den Satz.
- **Figuren nur mit `hinstellen()` versetzen.** Ein bloßes `position =` setzt Popochiu im nächsten Schritt zurück; die Zombies sprangen dadurch an ihren alten Platz.
- **Schalter vor dem Satz setzen, der ihn beschreibt.** Die Testbild-Balken waren erst nach dem Kommentar sortiert.
- **Gleicher Fehler, anderes Blatt.** Max und Käsemann, Hausmeister und Modell 08/15 teilen sich Bewegungen. Wird eine Fassung korrigiert, die Geschwister im selben Zug prüfen.
- **Kleine Farbreste in Gesicht und Brille** sieht man erst ab dreifacher Vergrößerung: Gläser und Mund jeder Zelle gegen das Stand-Sprite halten.

## 60. Achte Nacharbeit: zweite Gegenprüfung mit 306 Funden (27. Dezember 2026)

- **Szenenfilme nur über den echten Spielweg aufnehmen.** Drei Filme zeigten einen Zustand, den es im Spiel nicht gibt (Moderworts Stab ohne Zeldina, Hofkater im falschen Raum, Deckert nicht da). Raum, Figuren und Schalter setzen, die Funktion aus dem Spiel aufrufen und die Aufnahme danach wirklich öffnen: „lief ohne Fehler“ sagt nichts über den Inhalt.
- **Zellraster nach jedem neuen Blatt prüfen.** Bei der Mutter war die Zelle breiter als im Datenblatt; jede Bewegung zeigte Stücke vom Nachbarbild. Auch bei Effektbögen zählt der Abstand der Zeichnungen, nicht nur die Zellbreite. Prüfung: `tools/nacharbeit/blattraster.py`.
- **Schrittweite im Blatt messen, nicht schätzen.** Der Fährmann rutschte, weil 72 statt 138 Bildpunkte je Durchlauf eingetragen waren (`FEST` in `tools/schritt.py`).
- **Raumeffekte fehlen im Testmodus.** Rauch, Blubbern und Lampen vor der Aufnahme außerhalb des Testmodus einschalten.
- **Beide Beine wechseln:** Wirkt ein Gang wie Hinken, die zweite Hälfte aus der ersten ableiten und die Farben von vorderem und hinterem Bein tauschen.
- **Eine Reparatur per Skript kann neue Fehler malen.** Die erste Fassung des Speerschafts lief quer über die Hose. Jede geänderte Zelle mindestens dreifach vergrößert ansehen, auch nach dem Entfernen von Farbresten (fliegende Haare und Tropfen sind keine Reste).
- **Bricht Godot in der Cloud beim Zeichnen ab,** hilft `GALLIUM_OVERRIDE_CPU_CAPS=avx`.

## 61. Neunte Nacharbeit: Tempo aller 802 Animationen (28. Dezember 2026)

- **Geste zum Satz, nicht davor.** Die meisten Tempo-Funde waren keine zu schnellen Bilder, sondern stumme Gesten vor dem Satz („vor“). Erst den Zeitpunkt prüfen (mit, am_ende, vorlauf, halten_mit), dann die Länge.
- **Ruhe-Atmen über 2,5 Sekunden je Atemzug.** Mit 320 ms je Bild wirkten 97 Figuren, als wären sie gerannt; jetzt rund 740 ms. Figuren, deren `idle` sich selbst hebt, bekommen kein zweites Heben aus `stand_masse.py`.
- **Redegesten in Welt 1 und 2 kommen aus `tools/reden_gesten.py`.** Änderungen von Hand im Block `<reden_pose>` überschreibt der nächste Lauf mit `--erzeugen`. Ausnahmen gehören dort in `FEST`, `SEKUNDEN` oder `ART`.
- **Vor „alles eingebaut“ die Fundliste gegen den Stand abgleichen.** Fünf von 85 Punkten hatte der Erzeuger wieder zurückgesetzt; gefunden hat es erst ein Abgleich jeder Zeilen-ID mit den Tabellen.
- **Lange Gesten brauchen einen bewegten Mund.** Ist die Geste so lang wie der Satz, den Mund aus `talk` in die gehaltenen Bilder setzen (Kopf suchen, nur die Mundpunkte einsetzen) und alle zwei Takte wechseln. Läuft dieselbe Geste auch stumm, eine zweite Fassung anlegen (`zeigen_sprechen`).
- **Laufwege begründen.** „Warum rennt er dahin?“ war eine berechtigte Frage: Wer ausrutscht, tritt auf eine Schale, die auf seinem Weg liegt.

### Zweiter Teil: 163 Funde zu Welt 2, Welt 3 und Tempo

- **Nichts blockieren, was neben dem Satz laufen soll.** `_szene` wartet auf jede Funktion in der Liste. Flug, Lauf und Fallen darum aus einer Funktion starten, die selbst nicht wartet, und mit einer zweiten (`_katapult_zu_ende`) vor dem nächsten Schritt einsammeln.
- **Gegenstände lösen sich im Bild der Bewegung, nicht nach einer Wartezeit.** Speer und Diskus hängen am Start der Wurfanimation und an `bild_zeit()`. So stimmt es auch beim zweiten und dritten Wurf. Vorher prüfen, ob es bis zum Bildrand überhaupt Platz zum Fliegen gibt.
- **Eine Figur schaut beim Reden immer zu Max.** Redet sie mit jemand anderem, für die Szene `blick_fest` setzen und danach leeren.
- **Ursache und Wirkung zusammen zeigen.** Pixels Pfotenhieb und die fallende Tasse lagen zwei Sätze auseinander. Beides gehört in dieselbe Funktion.
- **Kleidung zwischen Bewegungen vergleichen.** Max flog barfuß vom Hebel, saß darauf aber mit Schuhen. Das sieht man nur in der Aufnahme im Raum, nicht im Blatt.
- **Auszüge statt Budget erhöhen.** `welt_2.gd` war über 3.500 Zeilen; alles, was fliegt, liegt jetzt in `objekte/cq_w2_fluege.gd`.

### Dritter Teil: 58 Funde von Astra

- **Ein Bild aus einer Menge lösen statt eine neue Figur zu bauen.** Der Zombie, der Max schiebt, ist eine der sechs Kopien (`CQFigurKopien.ausgenommen`). Er verlässt seinen Platz, und der Tanz der anderen läuft weiter.
- **Der Klick auf eine Figur geht über `on_click()` und `_klick()`.** Nur dort greifen die Regeln `benutzen_<figur>`. Eine Probe über `_on_click()` direkt zeigt sie nicht und täuscht einen Fehler vor.
- **Eine zu frühe Geste auf das Satzende legen.** Zeigt jemand auf ein bestimmtes Wort, passt die Art `am_ende` mit Sekunden vor dem Ende besser als ein fester Vorlauf, weil sie auch auf Englisch stimmt.
- **Übergabe zwischen den Händen braucht ein eigenes Bild.** Tauschen Hammer und Meißel von einem Bild zum nächsten die Hände, sieht man das sofort, auch in kleiner Größe.
- **Sitzende Figuren nicht umdrehen lassen.** Zappmann sitzt nicht in der Mitte seines Bildes. Dreht er sich zu Max, springt er auf dem Sofa zur Seite. Wer etwas übergeben bekommt, stellt sich deshalb auf die Seite, zu der die Figur schon schaut.
- **Unbewegliche Requisiten in zwei Teile schneiden.** Der Wurfhebel ist jetzt Gestell und Balken. Der Balken dreht sich um die Achse, und in Ruhe sieht es genau aus wie das alte Bild.

## 62. Katzengang und Testprobe (29. Dezember 2026)

- **Gemalte Beine drehen, nicht scheren.** In der ersten Katzen-Probe wurden Minkas Beine bei großem Ausschlag geschert und dabei lang und dünn („Nudelbeine“). Gedreht mit gleicher Breite quer zum Bein bleibt die Form, die Pfote bleibt auf der Bodenlinie (`tools/nacharbeit/katzen_gang_probe.py`).
- **Die Beinlänge begrenzt die Schrittweite.** Ohne Rutschen schafft ein Bein in der Standphase etwa die eigene Länge mal tan(30 bis 40 Grad) nach jeder Seite. Bei Pixel (Beine ~14 px) sind das 24 bis 32 px je Zyklus, bei Minka (~20 px) 32 bis 40 px. Größere `schritt_px` (PR 184: 42 bzw. 52) gehen nur, wenn die gemalten Beine weiter ausgreifen.
- **Beim Trab `schritt_px` messen, nicht rechnen.** Der gerechnete Wert lag in der Probe um ein Fünftel über dem gemessenen (gedrehte Pfoten verschieben die unterste Pixelreihe).
- **Ein Test schützt eine Regel erst, wenn er bei kaputtem Code anschlägt.** `tools/mutanten.py` zeigte, dass die Grenzen des Beinfaktors ungeprüft waren, obwohl alle Tests grün waren.
- **Nach einem Wechsel des Zweigs vor den Godot-Tests importieren.** Mit veraltetem Klassen-Cache meldete `godot_tests.py --nur einheit` „Identifier CQDemo not declared“, obwohl der Code stimmte. `godot --headless --path game --import` behebt es.

## 63. Zehnte Nacharbeit: Sebastians Urteile zu Tempo, Welt 2 und Welt 3 (29. Dezember 2026)

- **Der Ruhemund muss zu sein.** Bei Leonidas und dem Steinmetz stand der Mund schon im Stand offen, beim Reden bewegten sich nur Zahnpunkte. Vor dem Mundbild für `talk` immer zuerst das Stand-Bild ansehen: geschlossen, halb, offen muss man auch in Spielgröße unterscheiden.
- **Ein Gegenstand, der die Hände verlässt, braucht einen Ablageort.** Das Blech der Orakel-Oma verschwand hinter ihrem Rücken. Jetzt stellt sie es sichtbar auf den Herd und nimmt es wieder. Der Ort muss zu dem Platz im Raum passen, an dem die Figur bei der Szene steht.
- **Farben je Körperteil über alle Bilder vergleichen.** Erzeugte Zwischenbilder füllen Hände, Schuhspitzen, Haar und Hosenumschlag gern mit der Pulloverfarbe. Beim Durchlauf sieht man das als Farbwechsel.
- **Vor dem Neuzeichnen prüfen, ob die Bewegung noch läuft** (`tools/grafik_fundstellen.py`). `orakel_oma/kehren` und `max/hexenschuss` kommen im Spiel nicht mehr vor. Den Fehler dann in den Bewegungen suchen, die stattdessen laufen (hier das Ende von `zeitlupe`).
- **Abgeleitete Schleifen vor dem Umbau entfernen.** `rede_hintergrund` hielt bei Cicero alte Zellen fest, das Blatt wuchs von 206 auf 252 Zellen. Erst entfernen, bauen, dann `tools/hintergrund_rede.py`: 78 Zellen.

## 64. Elfte Nacharbeit: keine zweite Wahl (29. Dezember 2026)

Sebastian: „Wichtig ist, dass die neuen Animationen zur Szene passen und nicht nur nach 2. Wahl aussehen.“

- **Die Geste kommt aus dem Satz, nicht aus dem Vorrat.** Erst den Satz lesen (Was hat die Figur in der Hand? Warnt sie, zeigt sie, prahlt sie?), dann die Bewegung suchen oder bauen. `tools/reden_gesten.py` verteilt der Reihe nach; für Warnungen, Ausrufe und Zeigesätze gehört ein Eintrag in `FEST`.
- **Eine gute Bewegung mit falschem Gegenstand umbauen statt streichen.** Der Fährmann hatte nie eine Goldmünze, aber eine leere Dose. In denselben 20 Bildern ist jetzt die Dose zu sehen.
- **Gegenstand beim Satz in der Hand lassen.** Neue Art `vor_rede` in den Gestentabellen: erst die Geste, dann eine Redebewegung mit dem Gegenstand (`dose_reden`), bis Max ihn zurücknimmt.
- **Lange Sätze haben mehrere Teile.** Die Bewegung an der Tonspur ausrichten (`ffmpeg silencedetect`): Cicero zeigt 7 s, dann „Ich!“ mit der Hand auf der Brust. Als `statt_talk`, damit sie mit dem Satz endet.
- **Was Max nimmt, muss im Raum fehlen.** Solange er telefoniert, hängt kein Hörer am Apparat (`w3_telefon_ohne_hoerer.png`).
- **Bevor eine Bewegung herausgenommen oder ausgetauscht wird: Sebastian fragen.**

## 65. Orakel-Oma kehrt: eine Geste mit Weg (29. Dezember 2026)

Sebastian fragte, was von Story und Charakter her besser ist. Die Zeilen davor („Ich hab Kehrblech und Besen schon rausgestellt“) und die Regie („kehrt zusammen“) entscheiden, nicht der Aufwand.

- **Fehlt der Weg, den Weg bauen, nicht die Geste streichen.** Vier PixelLab-Läufe (7 Generierungen) reichten für zwei Gänge (leere Hände, mit Feger und Schaufel) und das Bücken.
- **Gang aus dem bereinigten Standbild:** Ein aufrechtes Bild nehmen, Gegenstände vorher sauber hinein- oder herausmalen, 20 Bilder „walking in place“ bestellen. Nach 11 Bildern schließt sich der Kreis von selbst (Bild 11 gleich Bild 0).
- **Gegenstände haben im Raum einen Ort.** Das Blech steht so lange auf dem Herd, das Kehrblech fehlt an der Wand, solange sie es hat (`w3_backblech.png`, `w3_kehrblech_weg.png`). Der Standpunkt ist so gewählt, dass die Hand genau auf dem gemalten Gegenstand liegt.
- **Texte danach mitlesen.** Max sagt später „Sie hat sie noch nicht weggefegt“ und „Eine Scherbe sieht aus wie ein Herz. Die lässt sie bestimmt liegen“. Darum bleibt ein Häufchen, und eine Scherbe ist jetzt wirklich ein Herz.
- **Lichteffekte vor den Figuren fallen erst auf, wenn jemand vorbeigeht.** `flackern` kennt jetzt `z: 0` (hinter den Figuren).
- **Regie über mehrere Zeilen** steht in einer eigenen Klasse (`cq_w3_kehren.gd`), die Gestentabelle ruft sie mit der Art `regel`. Dreimal prüfen: normal, schnell geklickt, übersprungen.

## 66. Alle Bewegungen noch einmal geprüft (29. Dezember 2026)

Alle 1.034 Bewegungen einzeln und vergrößert angesehen, dazu `tools/sprite_pruefung.py`. Auffällige Fehler an 35 Figuren sind behoben, ohne neue Bilder zu erzeugen.

- **Die automatischen Prüfungen finden wenig von dem, was auffällt.** Von den reparierten Fehlern hatten sie nur Opas abgeschnittene Haare gemeldet. Dritte Hände, wechselnde Farben und verschwindende Teile findet nur, wer jeden Arm und jeden Gegenstand durch alle Bilder verfolgt.
- **Der Ersatz liegt meistens schon im Blatt.** Kopf, Haar, Hand oder Gegenstand aus dem Stand oder dem besten Nachbarbild nehmen und an dieselbe Stelle setzen. Nur ganze Teile mit ihrer Kontur übernehmen, sonst bleibt ein Saum.
- **Gegenstände am Boden dürfen nicht ruckeln.** Waldemars Bottich sprang um 1 bis 3 Pixel, weil jedes Bild ihn neu gemalt hatte. Vorderseite aus einem Bild nehmen und in alle einsetzen.
- **Das Gesicht in Spielgröße ansehen.** Der Fabrikarbeiter bekam beim Ziehen scheinbar einen Schnurrbart: Es war die dunkle Mundhöhle über den Zähnen. Vergrößert sah das richtig aus, im Raum nicht.
- **Durchsichtige Löcher auf bunten Hintergründen prüfen.** Vor Grau sieht man sie nicht, vor der roten Fabrikwand flackern sie.
- **Schlechte Bilder lieber überspringen.** Der Ausholbogen des Goblins mit der Spitzhacke war in fünf Bildern verzerrt; mit den sauberen Bildern sind es jetzt zwei Schläge hintereinander (`folge`).
- **Reparieren an Ort und Stelle.** `tools/nacharbeit/pruefung_2912.py` setzt nur geänderte Zellen ein und vergleicht vorher die Prüfsumme. Zellnummern, Mundbilder und geteilte Zellen bleiben gültig, und was inzwischen jemand anderes geändert hat, bleibt stehen und wird genannt.
- **Nach dem Säubern den Übergang ansehen, nicht nur das Bild.** Mit den Farbresten zwischen Waldemars Beinen verschwand auch der halb eingeblendete Hocker, er tauchte dann schlagartig auf.
- **Text über Figuren, die bis an den oberen Bildrand ragen:** Seit Runde 9 durfte der Text höher stehen und lag damit bei Waldemar auf dem Gesicht. Reicht der Kopf bis an den Rand, gilt wieder `OBEN_MIN`; wo auch das stört, steht im Layout `text_unter: {waldemar: 245}` (untere Textkante unter der Figur).

## 67. Zweite Runde: jede Geste mit ihrem Satz im Raum (30. Dezember 2026)

Sebastian wollte alle Animationen noch einmal durchgesehen haben, auch die Kleinigkeiten, dazu Tempo, Platz der Figur und Ablauf der Szene. Angesehen wurden alle 451 Gesten mit ihrem Satz im echten Raum, alle 58 Räume und 77 Szenen. Danach wurden 75 Szenen für die Animationsseite aufgenommen und Bild für Bild angesehen. 108 Figuren sind geändert, mit 227 PixelLab-Generierungen.

**Bilder**
- **Zwischenbilder kosten wenig.** `animate_image_pixminimax` mit festem ersten und letzten Bild liefert für eine Generierung acht Bilder; mit „slow motion“ im Text liegen sie gleichmäßig verteilt. Zwei oder drei davon machen aus einem Sprung eine Bewegung. Zehn Aufträge laufen gleichzeitig.
- **Ausholen ganz erzeugen lassen.** Bild davor und Bild danach festlegen, die Bewegung mit Händen am Griff beschreiben, 16 Bilder, eine Generierung. Das ergab für Goblin 1 saubere Hände, wo das Flicken einzelner Bilder dreimal nicht reichte.
- **Hände im Paket neu malen.** Vier Hände passen in ein Bild von 96 × 96, eine Generierung für alle vier.
- **Eigene Umfärbungen nachprüfen.** Beim Angleichen an die Palette rutschen Hautpixel in fremde Farben. Der Käsemann bekam so goldene Fingerränder, weil die Maskenfarbe die nächste war.
- **Wächst ein Blatt um eine Zeile, braucht die JSON-Datei `spalten`.** Sonst zählt das Spiel die Zellen falsch.
- **Füße messen.** Der stehende Fuß darf im Blatt nicht wandern. Bildversatz je Zelle ausgleichen, nicht den Fuß allein verschieben.
- **Gang mit 16 Bildern in einem Auftrag.** Ein Schrittbild als erstes und letztes Bild ergibt einen vollen Kreis (Leonidas, 2 Generierungen). Danach zwei Dinge richten: Das hintere Bein bekommt in allen Bildern dieselbe Schattenfarbe, und Rumpf und Standfuß werden mit einem Versatz je Bild ausgeglichen.
- **Helle Flächen am Kinn lesen sich wie ein zweites Gesicht.** Bei einem bärtigen Kopf unter der Unterlippe schwarz lassen.
- **Hält eine Figur etwas in der Hand, muss es in jeder Bewegung zu sehen sein,** auch wenn die andere Hand handelt. Sind beide Hände beschäftigt, steckt es sichtbar in der Tasche.
- **Ein Gegenstand bleibt über den ganzen Wortwechsel in der Hand.** Die Mutter ließ die Einkaufsliste zwischen zwei Sätzen verschwinden und las mit geschlossenem Mund vor. Für solche Stellen Ruhe und Reden umstellen (`idle_animation`, `talk_animation`: `liste_halten`, `liste_reden`), nicht nur eine Geste abspielen.
- **Ein Gegenstand bleibt in derselben Hand.** Die Schlüssel der Mutter wechselten beim Erschrecken die Seite. Hand und Gegenstand aus dem Stand übernehmen, die andere Hand handelt leer.
- **Merkmale gelten für das ganze Blatt.** Die Hyäne hatte die dunkle Nackenmähne nur im Gehen, der Zettel der Maklerin war im Stand leer. Nach jeder neuen Bewegung Stand, Reden und Gehen nebeneinander legen.
- **Ein Gesicht mit mehr Konturen in alle Bilder übertragen:** die Lage des Kopfs am Tuchmuster suchen, das neue Gesicht einsetzen, die Mundbilder des Redens behalten.

**Szene**
- **Was der Satz sagt, muss im Bild passieren.** Max beschrieb beim Drücken der Pause einen Geparden im Sprung, der Gepard saß. Seitdem macht der Raum mit (`cq_w4_tasten.gd`).
- **Der Effekt kommt, wenn die Taste gedrückt ist,** nicht wenn der Satz anfängt. Der neue Sender erscheint aus dem vollen Rauschen, und der Satz darüber fällt erst im neuen Raum.
- **Gegenstände verschwinden von dort, wo sie standen.** Sonst gibt es sie doppelt: in der Hand und auf dem Tisch.
- **Niemand steht vor dem, wovon er redet.** Max verdeckte den Grabstein, auf den Cicero zeigte.
- **Gesprächsplätze stehen im Layout (`gespraech`).** Max darf den anderen nicht verdecken, muss ihn bei einer Übergabe erreichen und steht auf der Seite, zu der die Figur schaut. Für die anderen Figuren gilt `REDE_ABSTAND`.
- **Erzählersätze schwenken die Kamera nicht.** Redet der Erzähler über eine Figur außerhalb des Bilds, vorher hinfahren.
- **Zeigen und übergeben mit der näheren Hand,** und zu Stempel oder Übergabe gehört auch die Hand des Partners.
- **Der Schnitt kommt mit dem Messer, der Krater mit dem Amboss.** Wechselt ein Hintergrund den Zustand, den genauen Augenblick der Geste nehmen, nicht das Ende des Satzes und nicht den Raumeintritt.
- **Was fällt oder geworfen wird, landet sichtbar.** Tasse: kippt, fällt, liegt. Laken: sinkt zu einem Häufchen in der Größe zusammen, die es im Flug hatte.
- **Wer etwas reicht, geht hin.** Opa hielt Max den Zettel aus vier Metern Entfernung quer vor Zeldina hin. Jetzt geht er zu ihm, und die Erzählzeile davor deckt den Weg ab (`z_erste`, warten, `z_rest`).
- **Szenen bis zum Schluss aufnehmen.** Genau dieser Fehler lag hinter der 26. Sekunde, und die Aufnahme war dort zu Ende.
- **Den Weg nach der Handlung mit ansehen.** Max stand nach dem Melken in der Ziege, und die Ziege klappte beim Drehen um. Aufnahmen erst enden lassen, wenn alle wieder ruhig stehen.
- **Was auf den Tisch gelegt wird, bleibt liegen, bis es jemand nimmt.** Die weiße Karte von Herrn Vier war nach drei Sekunden weg, und Max sprach über eine Karte, die nicht da war.
- **Kleidung wechseln, solange die Kamera woanders ist.** Max' Schuhe erschienen in Olympia mitten im Bild.
- **Ist etwas angehalten, bleibt es angehalten, solange darüber geredet wird.** Die Show spielte schon weiter, während Zappmann sich über die Pause beschwerte.
- **Der Begleiter setzt sich nie zwischen Max und den, mit dem er spricht.** `partner_platz(…, streng)` nimmt beim Nachlaufen Max' freie Seite.
- **Ein Lichtschein gehört hinter die Figuren.** `flackern` hat dafür `baseline`: über dem gemalten Feuer, aber hinter jedem, der davor steht.
- **Niemand ist von einem Bild aufs nächste da oder weg.** Er kommt herein, geht neben den letzten Sätzen ab (`Spiel.geht_ab` und `abgaenge_zu_ende`), oder eine kurze Schwarzblende sagt „Zeit vergeht“ (`Spiel.zeitsprung`). In den alten Aufnahmen fiel es nicht auf, weil sie kurz davor endeten.
- **Wer beim Laufen spricht, läuft weiter.** `say()` startete die Redebewegung und drehte die Figur zu Max: Leonidas glitt bei „MARATHON!“ mit den Händen in den Hüften rückwärts aus dem Stadion. Seitdem gilt `laeuft_gerade()`.
- **Kleidung zieht jemand an oder aus.** Max bückt sich für Pixels Ziegenfell, Archimedes wirft sein Gewand ab, und es liegt da, bis er wiederkommt.
- **Die Regieanweisung neben dem Satz lesen** (`docs/skript/`, rechte Spalte). „Springt mit Schirm von der Wolke“ stand dort seit Monaten, zu sehen war ein Hüpfer, der verblasst.
- **Eine Pose hält so lange, wie noch jemand von ihr redet.** Waldemar stand nach seinem Satz schon wieder, der Zuber war weg, und danach hieß es „Die Füße im Eimer“ und „Der Troll badet“. Vor dem Einbau die nächsten Sätze und die Ansehen-Zeilen der Szene lesen. Jetzt hat er eine eigene Ruhe- und Redebewegung im Bad (`bad_ruhe`, `bad_ruhe_reden`), und `baden()` setzt sie auch beim nächsten Betreten.
- **Braucht eine Geste Platz, rücken die anderen vorher.** Pixel und Max standen genau dort, wo der Zuber hinkommt. Plätze der Reihe (`BRUECKE_VERSATZ`) und Gesprächsplatz nach der breitesten Pose wählen, nicht nach dem Stand.
- **Wer an einer großen Figur vorbeigeht, braucht einen Weg vor ihr.** Waldemar verschwand hinter der XXL-Ziege und sprang dann vor sie. Der Weg muss ihre Höhe kreuzen, bevor sich die Bilder überdecken.
- **Wird etwas hingehalten, bleibt es draußen, bis es jemand nimmt oder wegsteckt.** Rotkäppchens Klemmbrett und Grimmzahns Vertrag standen in der Regie, zu sehen war nichts. Muster: `vor_dann` mit eigener Ruhe- und Redebewegung, danach `ablegen()`, auch für die übersprungene Szene.
- **Ein langer Weg braucht ein Ende im Bild, nicht am Ziel.** Die XXL-Ziege lief 1.100 Pixel, Max stand davon sieben Sekunden stumm vor leerem Platz. Jetzt redet er, sobald sie an ihm vorbei ist, und die Szene endet, wenn sie aus dem Bild ist (`_ziege_aus_dem_bild`).
- **Wege neben den Sätzen laufen lassen.** Der Kommissar ging erst zur Hyäne, als alle fertig geredet hatten: fast 14 Sekunden stumm, und er stand dabei hinter Max. Jetzt kommt er während ihres Satzes, Max macht ihm Platz, und seine Geste (Griff in den Nacken) sitzt an der Stelle, wo er neben ihr steht. Vorher lief sie außerhalb des Bildes.
- **Zwei Gegenstände nacheinander:** `Spiel.geben_beide()`, sonst geht die Leiste zweimal auf und alle warten fünf Sekunden.
- **Wer mit Werkzeug ausholt, braucht vorn und hinten Platz.** Goblin 1 schlug beim Arbeitslied auf Max' Füße; nach links gedreht, traf er Pixel. Reichweite aus dem Blatt messen (hier 53 Pixel nach vorn), dann Figur, Gesprächsplatz und Kulisse danach stellen und die Richtung im Layout festlegen (`blick`).
- **Zu „Hier. …“ gehört eine Hand.** Bei 13 Übergaben blieben Max' Hände in den Taschen, weil Regeln aus `welt_N.gd` das allgemeine Reichen überspringen.

**Technik**
- **Urteile auf der Seite vor dem Abschluss noch einmal holen.** Sieben Anmerkungen kamen wenige Minuten vor dem Auftrag und standen in keiner Liste.
- **Plätze aus dem Layout stehen erst nach `--cq-bauen` in den Räumen.** Vorher sieht das Spiel die alten. Layout und `.tscn` vergleichen.
- **`--cq-bauen` überschreibt Werte, die von Hand in der Szene stehen.** Der Fellvorleger der Taverne verlor so seine Baseline -60, und Max wäre wieder darin versunken. Nach jedem Bauen `git diff` über `game/game/rooms` lesen.
- **Fällt etwas Gemaltes weg, braucht der Hintergrund eine Abdeckung oder ein zweites Bild.** Der Krater in Kapitolis ist fest gemalt; bis der Amboss fällt, liegt ein Stück ganzer Gehweg darüber.
- **Plätze auf dem Boden messen:** Steht Max beim Reden mehr als etwa 20 Pixel höher oder tiefer als die andere Figur, wirkt er in der Luft oder weit weg. So fielen Hausmeister und Archimedes auf.
- **Der Raum setzt den Ort eines Props beim Start auf seine Unterkante.** Für die Bildmitte `position + offset` des Sprite2D nehmen, sonst springt ein Effekt.
- **Die Uhr einer Geste läuft weiter, auch wenn das Bild angehalten ist.** Zum Einfrieren `geste_halten(anim, 60)` und danach `geste_ende()`.
- **Automatisches Weiterschalten muss auf die Stimme warten,** sonst schneidet es Satz und Geste ab. Im Zeitraffer der Tests (`Engine.time_scale` 10) aber nicht: Die Stimme läuft in echter Zeit, und der lange Prolog-Test wurde nicht mehr fertig.
- **Figur auf einer Treppe:** `ignore_region_scaling` setzen, sonst schrumpft sie beim Steigen, und je Stufe einen Schritt machen statt gleichmäßig zu gleiten (Klon im Büro).
- **Nach einer Blende das erste sichtbare Bild ansehen,** Bild für Bild: Bedingte Effekte und Größen setzte erst `_process`, also stand einen Moment lang Lichtkreuz und Rauch aus dem Finale im Dachboden. `_vor_dem_ersten_bild()` wendet alles vorher an.
- **Eine Überblendung muss alle Werte des Shaders selbst setzen.** „tunnel“ ließ `smoothing_window` von der vorigen Blende stehen, und der Vorhang deckte nur halb: Max schwebte einen Moment in der Raummitte.
- **Testaufnahmen brauchen den echten Spielstand.** Ohne gelösten Prolog saß Pixel im Finale unsichtbar hinter dem Zapp-O-Mat; seitdem steht der Platz auf der Werkbank im Finale fest.
- **Auftauchen und Verschwinden messen statt suchen:** `Spiel.figur_hier` in einer Kopie des Spiels eine Zeile drucken lassen (Figur, Raum, letzter Satz) und die Anspiel-Tests laufen lassen. Jede Zeile, die nicht beim Raumwechsel kommt, im Raum ansehen. Die Kameralage aus dem Testmodus gilt dabei nicht.
- **Wer mitten im Laufen aus dem Raum genommen wird, läuft beim nächsten Auftritt weiter.** Sein Tween steht nur still, solange die Figur nicht im Baum ist: Die Schmiedeziege ging später in der Schmiede aus dem Bild. `figur_hier(…, false)` beendet den Weg jetzt vorher (`weg_beenden`). Gefunden hat es nur der Klicktest.
- **Leerlauf messen statt suchen:** `python3 tools/klick_durchspiel.py welt-4 --leerlauf` listet je Abschnitt jede Strecke in einer Szene, in der länger als 2,5 Sekunden niemand spricht, mit Raum, Zeilen und dem, was sich dabei bewegt. Der Test klickt Sätze schnell weg, ein Gang neben einem Satz sieht dort also länger aus als im Spiel. Reisetasche und Abspann stehen mit in der Liste.
- **Lose Pixel findet man am schnellsten mit einer Inselsuche:** alle zusammenhängenden Flächen bis 40 Pixel je Zelle auflisten, dreifach vergrößert auf Tafeln ansehen und Tropfen, Funken und Seifenblasen stehen lassen. So kamen 200 Reste in 28 Blättern heraus, einer davon rot und 14 Pixel groß.
- **`--import` meldet nicht jeden Skriptfehler.** Vor einer Aufnahme die Hauptskripte einmal laden (`tests/regeln_laden.gd`).
- **Ein `if` in einer einzeiligen Funktion ohne Namen macht die ganze Datei für `gdlint` unlesbar.** Dann prüft es dort nichts mehr. Eigene Funktion schreiben.

## 68. Dritte Runde: 105 Urteile von der Animationsseite (31. Dezember 2026)

Sebastian hat 105 Bewegungen mit „passt nicht“ bewertet, dazu drei Fragen gestellt. Zu Max schrieb er: „die hände sehen oftmals noch nicht passend aus“, „die maske sitzt nicht richtig“, „der Pilzhut sitzt nicht auf dem kopf sondern ist wie davor oder daneben gesetzt“. Verbrauch: 242 von 400 freigegebenen PixelLab-Generierungen.

**Figuren**
- **Wirkt eine Geste geflickt, die ganze Figur neu zeichnen.** Angesetzte Arme und Hände fielen in jeder Runde wieder auf. PixelLab bekommt das Standbild als erstes und letztes Bild und den Satz als Beschreibung. So passen Anfang und Ende genau an den Stand, und es kommen keine zweiten Hände dazu.
- **Farben danach auf die eigene Palette ziehen und seltene Farben aufräumen.** Haar und Konturen wurden bei Cicero in jeder Geste dunkler, weil die Zwischenbilder eigene Töne mitbrachten.
- **Bewegt sich nur der Kopf, kommt der Körper aus dem Stand.** Bei Tiros Umsehen flackerten Konturen und Täfelchen, weil jedes Bild einen eigenen Körper hatte.
- **Münder nicht mit Code malen.** Ein vergrößerter Kopfausschnitt mit „redet“ als Beschreibung, daraus drei Mundstellungen, wieder an die Stelle im Blatt gesetzt. Dieselben drei Münder kommen über die Suche nach dem Kopf auch in die Gesten.
- **Wer in einer Geste redet, bewegt den Mund nach der Stimme.** Die Bildfolge entsteht aus der Lautstärkekurve (`daten/mund/de.json`), nicht aus einem festen Muster.
- **Maske und Hut sind eine gemalte Vorlage, die am Kopf ausgerichtet wird.** Je Kopfhaltung eine Vorlage, der Platz kommt aus dem Vergleich mit dem Kopf im Bild. Der Hut braucht eine Krempe hinter dem Haar und eine davor, sonst klebt er vor dem Gesicht.
- **Gang: das nahe Bein noch einmal als fernes Bein nehmen.** Dieselbe Hose, derselbe Schuh, einen halben Schritt versetzt und einen Ton dunkler. Auf Treppen nur Hüfte und Knie anders beugen, die Schuhe bleiben die aus dem Gang.
- **Größe messen, nicht schätzen.** Fächerwedler und Löwe wurden in der Bewegung größer. Kopfhöhe und Fußlinie jedes Bilds mit dem Stand vergleichen.

**Szenen**
- **Gegenstände kommen von irgendwo und gehen irgendwohin.** Bananenschale, Handy, Löffel, Kelle und Dose erschienen einfach. Jetzt holt sie jemand aus der Tasche, von unter der Theke oder steckt sie weg.
- **Übergabe: beide Figuren so stellen, dass der Gegenstand in beiden Händen am selben Fleck liegt,** und die Bilder im selben Augenblick wechseln. Dann schwebt nichts dazwischen.
- **Lose Teile wie Scherben mit in die Bewegung zeichnen lassen.** Erstes Bild mit Scherben am Boden, letztes mit Scherben im Blech. Die Flicken im Hintergrund dürfen dabei keine anderen losen Dinge verdecken (hier lag ein Zettelchen daneben).
- **Leine, Halsband und ähnliche dünne Dinge darf Code zeichnen,** wenn für jedes Bild die Punkte an Hand und Hals in einer Tabelle stehen.
- **Kein Sprung, wenn ein Schritt reicht.** Dr. Werbepause sprang vom Podest und wirkte gekünstelt, jetzt steigt er herunter. Und wer ausrutscht, bleibt am Fleck, statt durch das Bild zu gleiten.
- **Füße an die Bodenlinie des Bilds stellen, nicht an die Zahl im Layout.** Waldemar, Hocker, Zuber und die XXL-Ziege standen neben oder über der Brücke.
- **Menschen im Hintergrund brauchen eine kleine eigene Bewegung,** sonst wirken sie wie Standbilder. Drei Streifen mit vier bis acht Bildern reichen.
- **Zeigt eine Handlung nicht von selbst, was passiert, fehlt ein Zeichen.** „Das packen passt nicht“: Erst Halsband und Leine machen klar, dass die Hyäne abgeführt wird.

**Technik**
- **Nach neuen Bildern alle Bildnummern im Code prüfen.** `bild_zeit`, `sheet_bild` und `geste(…, ab, bis)` zählen Zellen. Beim Sparschwein und bei der wirbelnden Socke zeigten sie nach dem Tausch auf ein anderes Bild.
- **Verschieben sich Redebilder im Blatt, gleich `alles_pruefen.py --erzeugen` laufen lassen, noch vor dem Filmen.** `daten/mund/figuren.json` nennt feste Zellen. Bei acht Figuren zeigte der Mund zum Ton noch auf alte Bilder, in den Filmen sah es wie ein Zeichenfehler aus.
- **Nach jeder neuen Aufstellung auch die Rückkehr in den Raum ansehen.** Die XXL-Ziege stand an der Brücke richtig, beim Zurückkommen aus dem Dorf aber auf demselben Platz wie Pixel. Gefunden hat das erst der Prolog-Durchlauf (`standplatz_probleme`).
- **Neue Zellen so sortieren, dass sich wiederholen lässt, was gebaut wurde:** je Figur ein Bauskript von einem festen Stand aus, danach `tools/nacharbeit/pruefung_3112.py --sammeln`.
- **Für die Ansicht jeden geänderten Satz im Raum aufnehmen** (71 Gesten, 31 Redebilder in acht Minuten bei vier Läufen gleichzeitig) und nur das Auffällige vergrößern.
- **Der Klicktest wartet jetzt, bis ein Ablauf ganz zu Ende ist (`Spiel.ablauf_offen()`).** Nach dem Umschalten zählte `in_szene` zwischen dem Satz des Erzählers und der Ankunftsszene null, und der Test klickte auf langsamen Rechnern in diese Lücke. Das war auch der Grund für das gelegentliche Scheitern bei „klick @kommissar“.

## 69. Vierte Runde: 59 Urteile, ein Gesicht für Max (1. Januar 2027)

Sebastian: „machmal glaube ich, dass sich das gesicht zu arg ändert“ und „Die Maske sieht besser aus, passt aber in den Bewegungen immer noch nicht, heißt sie bewegt sich nicht korrekt mit.“ Dazu 59 Kommentare. Verbrauch: rund 97 von 400 freigegebenen PixelLab-Generierungen.

**Figuren**
- **Ein Kopf für alle Bewegungen.** Bilder aus PixelLab bringen jedes Mal ein leicht anderes Gesicht mit. Den Kopf aus dem Stand nehmen, an der Lage des alten Kopfs ausrichten und den ganzen Kopf ersetzen, nicht nur Auge oder Mund. Reste alter Umrisse verraten sonst den Tausch.
- **Maske und Hut zusammen mit dem Kopf einsetzen,** nie einzeln über ein fertiges Bild legen. Dann geht die Maske von selbst mit. Was schon richtig saß (Ruhe, Gang, Gähnen), bleibt unangetastet, sonst gehen Blinzeln und Gähnen verloren.
- **Gegenstände in der Hand aus dem Inventarbild ableiten.** Scheibe, Platte, Teller und goldene Fernbedienung haben dann in jedem Bild dieselben Farben.
- **Gruppen reden reihum.** Die drei Flamingos haben je Sprecher einen Block aus sechs Redebildern. `tools/mund_kurve.py` schreibt daraus sechs Atemlagen, und das Spiel wechselt zur Stimme durch.

**Szenen**
- **Läuft eine Figur noch, darf keine Geste beginnen.** Sobek glitt über den Boden, weil die Verbeugung mitten in seinem Gang startete. Erst ankommen lassen (`_sobek_kommt_an`).
- **Ein Shader nur für die Hauptfiguren fällt auf.** Im Comic-Kanal hatten Max und Pixel dicke Konturen und Rasterpunkte, alle anderen nicht. Sie wirkten zu dunkel, und die Augen verschwanden.
- **Beim Anhalten nicht auf dem Blinzelbild stehen bleiben.** In der Studiopause stand Max die ganze Zeit mit geschlossenen Augen da. `CQRaum.einfrieren` springt jetzt vorher auf das erste Ruhebild.
- **Wechselt eine Figur mitten im Satz ihre Redebewegung, muss die neue sofort starten.** Der Erzähler hielt das Heft noch, als Pixel schon damit weglief (`_erzaehler_heft`).
- **Silhouetten im Hintergrund vergrößert und aufgehellt prüfen.** Die klatschenden Arme der Band hingen 40 Pixel zu hoch und sahen wie fliegende Trommelstöcke aus.

**Technik**
- **Prüffilme in 1280×720 aufnehmen, nicht in 640×360.** Im Spiel stehen Figuren oft auf 85 Prozent. In 640×360 fallen dann ganze Pixelzeilen weg, und zwar je nach Atembild andere: Mund und Augenweiß verschwanden und kamen wieder. Im Spielfenster (doppelte Größe) passiert das nicht. Ein Teil des Eindrucks „das Gesicht ändert sich“ kam aus diesen Filmen.
- **Auch Minispiele zählen Bilder aus den Figurenblättern** (`POSE` in `minispiel_einzelbild.gd`). Nach neuen Zellen alle `figur_bild(` und `bild_zeit(` durchsehen.
- **Zweimal derselbe Funktionsname legt die ganze Weltdatei lahm,** und `--import` meldet es nicht. Nach jeder Änderung an `welt_N.gd` zuerst `tests/regeln_laden.gd`.

## 70. Fünfte Runde: 100 Urteile und der Prüfablauf über alles Geänderte (1. Januar 2027)

Sebastian: „prüfst du die animationen mit dem prompt, den ich dir mal gesendet habe“ und „mache diese prüfung auch bei den restlichen offenen animationen“. Von 1.078 Bewegungen waren 727 seit der letzten vollen Prüfung (30. Dezember, `99886f8b`) Bild für Bild gleich geblieben. Die übrigen 351 wurden Seite für Seite angesehen. Verbrauch: 131 von 400 freigegebenen PixelLab-Generierungen, die Funde aus dem Prüfablauf kosteten nichts.

**Prüfen**
- **Jede geänderte Bewegung erst durch den Prüfablauf (`docs/entwicklerwerkzeuge.md`), dann zeigen.** Der Ablauf fand noch in rund 50 schon „fertigen“ Bewegungen Fehler: abgeschnittene Schuhe, falsche Schwerter, lose Punkte, Gegenstände, die nur in einem Bild anders aussehen.
- **Nur prüfen, was sich geändert hat.** Ein Bildvergleich der Zellen gegen den letzten voll geprüften Commit sagt das in Sekunden. Der nächste Vergleich geht gegen den Commit dieser Runde.
- **Wiederkehrende Fehler per Skript suchen:** durchsichtige Zeilen mitten in der Figur (Atmen, Skalieren), beim Freistellen verschwundene graue und violette Flächen, kleine Inseln neben der Figur.

**Zeichnen**
- **Kein Kleinstflecken-Filter über ganze Blätter.** Er löscht Pupillen, Finger und Nieten. Nur gezielt je Zelle, mit Farbklasse und Ausschnitt.
- **Ein GIF nicht Pixel für Pixel auf die Palette legen.** Das rauscht. Besser in drei Schritten: Linien aus dem Helligkeitsunterschied zur Umgebung holen, Flächen aus dem geglätteten Bild einfärben, zuletzt den Umriss neu ziehen (Smaugi `ei_vorschieben`).
- **Ist der Körper in allen Bildern gleich dem Stand, nur das übrige Bild neu zeichnen.** Wilmas Seil ist jetzt eine gezeichnete Kurve mit festem Rand, alles hinter ihrem Körper bleibt verdeckt.
- **Gegenstände aus dem Stand in jedes Bild einsetzen** (Zeldinas Schwert, Stab, Papyrus, Fernbedienung). Jede Neuzeichnung sieht sonst etwas anders aus.
- **PixelLab mit erstem und letztem Bild aus dem Spielblatt** hält die Figur am besten. Danach Palette angleichen und jedes Bild auf eine dritte Hand prüfen.

**Szenen**
- **Hat eine Figur etwas aufgenommen, trägt sie es sichtbar weiter,** bis es abgelegt ist. Die Orakel-Oma kehrt die Scherben auf und ging bisher mit leerer Schaufel zurück.
- **Platz für Gegenstände am Boden einplanen.** Das Ei rollte zuerst hinter Pixel. Den Endpunkt immer mit allen Figuren im Raum ansehen.
- **Effekte an das Satzende hängen, nicht an eine feste Zeit** (Blitz im Thronsaal, Werbepause und die Stinkbombe).
- **In breiten Räumen prüfen, ob die Kamera die Geste überhaupt zeigt.** Der Fächerwedler verneigte sich seit Runde 9 außerhalb des Bildes. Das fiel erst im Szenenfilm auf, nicht im Einzelbild. Erst die Kamera hinfahren, dann die Geste starten (`CQW2Hofstaat`).
- **Nach einem neuen Skript mit `class_name` das Projekt einmal einlesen** (`godot --headless --path game --import`), sonst scheitern Klick- und Spieltests mit „Identifier not declared“.

## 71. Sechste Runde: 71 Urteile, Hände und der Saum vom Pulli (1. Januar 2027)

Sebastian: „hände sehen noch schlimmer aus“, „warum ist das so schwer eine/zwei hände zu malen?“ und „bei max bitte noch prüfen: der übergang von Pulli zu den beinen“. Verbrauch: 103 von 400 freigegebenen PixelLab-Generierungen. Nächster Vergleich im Prüfablauf gegen den Commit dieser Runde.

**Hände**
- **Eine schlechte Hand nicht ausbessern, sondern ersetzen.** Eine Hand hat hier rund 12 × 14 Pixel, jeder Finger ist ein bis zwei Pixel breit. Jede Korrektur daran verschiebt einen anderen Finger. Sauber wird es mit einer fertigen Hand aus einem guten Bild (Handrücken, Griff, offen), die an das Ärmelende gesetzt und mit der Gliedmaße gedreht wird.
- **Zuerst festlegen, welche Hand zu sehen ist.** Max schaut nach rechts, der nahe Arm ist der rechte. Die nahe Hand zeigt den Handrücken. Zeigt ein Bild den Daumen auf der falschen Seite, ist es die falsche Hand, egal wie sauber sie gezeichnet ist.
- **Nach dem Einsetzen nach losen Hautpunkten suchen.** In neun Zellen lag neben der neuen Hand noch ein Rest der alten (Diskus, Treppe, Speer).

**Kleidung**
- **Der Saum ist ein Maß, das über alle Bewegungen gleich sein muss:** Bund in derselben Höhe über der Hüfte, darunter eine dunkle Linie, dann die Hose. Ein Skript fand 428 Zellen, in denen Pulli und Hose ohne Linie aneinanderstießen.
- **Trägt eine Variante dieselbe Bewegung, aus dem neuen Blatt ableiten.** Der Käsemann bekommt Maske und Umhang auf die neuen Max-Bilder gesetzt. Der Umhang reicht dabei hinter dem Körper bis ans Bein, sonst bleibt zwischen Stoff und Hose ein Loch.

**Reden**
- **Ein Mund, der „sich nicht bewegt“, hat meist nur zwei Stufen oder steht am falschen Ort.** Erst die Lage am Stand messen, dann drei Stufen zeichnen und den Kiefer mitnehmen.

**Szenen**
- **Wirft oder fängt eine Figur etwas, braucht sie dafür eine eigene Bewegung, und der Gegenstand ist ein eigenes Ding.** Losfliegen und Ankommen hängen am Bild der Bewegung (`frame_changed`), nicht an einer Zeit.
- **Der Gegenstand am Boden braucht dieselbe Raumtönung wie das Figurenblatt,** das ihn danach zeigt. Der Mehlsack wurde beim Aufheben einen Ton dunkler.
- **Jede Szene mit allen Varianten der Spielfigur aufnehmen** (mit und ohne Käsemaske). „Max wirft nicht“ galt nur für den Käsemann, dem die Bewegung fehlte.
- **Die Richtung einer Geste im Raum ansehen, nicht im Blatt.** Die Orakel-Oma beugte sich mit dem Backblech sauber gezeichnet nach links, der Ofen steht aber rechts von ihr. Auf der Karte sah das richtig aus, erst der Szenenfilm zeigte sie an der Wand.

## 72. Siebte Runde: Grundhand überall, halb gemalter Pulli (1. Januar 2027, abends)

Sebastian: „Kannst du nicht hier die Grundhand nehmen Max: Werfen und bei max einsetzen, wo es noch nicht passt?“ und „Ich kann kaum glauben, dass es durch die prüfung gekommen ist.“ Er hatte recht: In 719 von 1.071 Bildern von Max fehlte irgendwo der dunkle Umriss. Verbrauch: rund 158 von 400 freigegebenen PixelLab-Generierungen. Nächster Vergleich im Prüfablauf gegen den Commit dieser Runde.

**Warum die Prüfung es nicht gesehen hat**
- **Angesehen wurde auf hellem Grund und zu klein.** Ein Pulli ohne Umriss wirkt dort heil, im dunklen Raum endet er plötzlich. Immer mindestens vierfach ansehen, und die Ränder zählen statt schätzen.
- **`tools/umriss_pruefen.py` zählt jetzt in jedem Bild die Pixel ohne Umriss** und läuft in `alles_pruefen.py` mit. Ursache waren Freistellen und Farbangleich: Beide hatten die dunkle Außenlinie mit weggenommen.

**Hände** (überholt, siehe Kapitel 73)
- **Der Versuch:** Faust, offene Hand, Zeigefinger und Griff aus „werfen“ wurden je Blickwinkel gedreht oder gespiegelt in die Bilder gesetzt. Umriss und Farbe stimmten, die Hände schwebten trotzdem oder sahen beim Greifen wie Brocken aus. Nicht wiederholen.

**Pulli, Symbol, Gegenstand**
- **Das Symbol auf der Brust ist ein festes Teil mit fester Größe.** Es fehlt nur, wenn ein Arm oder Gegenstand davor ist.
- **Ein Gegenstand wird einmal ganz gezeichnet und dann in jedes Bild gesetzt.** Halb gemalte Speere und Dosen entstanden, weil jedes Bild einzeln erzeugt war.
- **Fliegt der Gegenstand danach weiter, muss das Flugbild genauso aussehen** (`gegenstaende/speer.png`).

**PixelLab**
- **Es ändert keine Stelle, die es nicht als falsch erkennt.** Zwei Versuche an der Schulter des Schmieds kamen unverändert zurück. Kleine Lücken gleich von Hand schließen.
- **Ein Ablauf mit Gegenstand gelingt besser als einzelne Bilder:** Herr Vier steckt die Kelle weg, hebt die Schale mit beiden Händen und holt die Kelle zurück.

**Zweiter Blick**
- **Nach dem eigenen Abhaken noch einmal alle Bilder einer Figur nebeneinander ansehen.** Der zweite Durchgang über alle 828 Bilder von Max fand noch orange Schuhe, ausgefranste Ärmel beim Benutzen und auf der Treppe, eine Faust ohne Handgelenk am Speer und fleckige Hände beim Gang nach vorn.
- **Ein Farbfilter bekommt immer einen Bereich.** „Rot wird Orange“ für die goldene Fernbedienung färbte die Schuhe mit.
- **Zwei halbe Schritte dürfen gleich aussehen.** Auf der Treppe trägt jetzt derselbe Oberkörper wie im Gang beide Schritthälften. Das ist ruhiger als 14 einzeln gezeichnete Pullis.

**Was erst die Szenenfilme gezeigt haben**
- **Eine allgemeine Bewegung braucht eine allgemeine Hand.** „benutzen“ hatte kurz einen Zeigefinger. In der Einzelansicht sah er gut aus, im Spiel hing das Portalgerät hinter dem ausgestreckten Finger. Jetzt greift die offene Grundhand.
- **Übergaben auf das Bild legen, nicht auf die Zeit** (`CQFigur.auf_bild()`). Mit einem Timer hielten Max und Zappmann rund 70 ms lang beide eine goldene Fernbedienung.
- **Zwischen zwei Bewegungen mit demselben Gegenstand darf er nicht verschwinden.** Der Milchkrug war nach dem Melken eine halbe Sekunde weg. Jetzt steht er am Boden, und Max hebt ihn auf (`cq_w1_krug.gd`).
- **Ein Gegenstand sieht in jeder Bewegung gleich aus.** Der Krug war beim Melken dunkelbraun und danach hell.

## 73. Achte Runde: Hände nie einsetzen, immer die ganze Figur (2. Januar 2027)

Sebastian: „Sie sehen immer noch nicht gut aus, sind oftmals unpassend positioniert, schweben immer noch in der luft, sehen beim greifen noch aus wie brocken... Unter zum Überfliegen sieht das besser aus, warum?“ Verbrauch: 219 von 300 freigegebenen PixelLab-Generierungen. Nächster Vergleich im Prüfablauf gegen den Commit dieser Runde.

**Warum es dort besser aussah**
- **Die Bewegungen zum Überfliegen waren am Stück gezeichnet, die anderen zusammengesetzt.** In den Runden vom 1. Januar wurden fertige Hände per Skript in fremde Arme gesetzt. Eine Hand passt aber nur zu dem Unterarm, mit dem sie gezeichnet wurde: Winkel, Größe und Handgelenk gehören zusammen.
- **Regel: Hände nie per Skript zeichnen oder einsetzen.** Erst schauen, ob eine ältere Fassung im Git die Hand schon richtig hat (18 Bewegungen kamen so zurück, ohne Kosten). Sonst die ganze Figur neu zeichnen lassen.

**So gelingen neue Posen mit PixelLab**
- **`edit_image_pro_flash` mit einer guten Pose derselben Figur als Ausgangsbild.** Ein Satz zur Änderung („naher Arm nach vorn, offene Hand“), alles andere bleibt stehen. Zwischenbilder macht `animate_image_pixminimax`.
- **Nur der nahe Arm bewegt sich.** Gesten mit beiden Armen von der Seite verwirren bei dieser Bildgröße.
- **Gesicht, Saum, Kordel und Umriss danach aus dem Stand übernehmen.** Das ist erlaubt, weil diese Teile in jeder Pose an derselben Stelle sitzen. Hände sitzen das nie.
- **Der Übergang aus dem Stand ist immer derselbe:** das erste Bild von „Zeigen“. So springt am Anfang und am Ende nichts.

**Bewegung und Gegenstand**
- **Ein Gegenstand kommt irgendwo her.** Lichtröhre und Fernbedienung holt Max sichtbar aus der Bauchtasche, statt dass sie in der Hand erscheinen.
- **Greifen sind zwei Bilder: offene Hand, dann schließt sie sich.** Der Gegenstand verschwindet erst im zweiten Bild (`sheet_bild("benutzen", 5)`).
- **Was die Bewegung bedeutet, muss man ohne Text sehen.** Der Turnschuh wird umgedreht, der Sand fällt aus der Öffnung. Die Fernbedienung wird aus dem Ellbogen geschüttelt, nicht nur gewackelt.
- **Nach jedem Einbau `umriss_pruefen.py`.** Neu gezeichnete Bilder kommen mit offenen Rändern zurück.
- **Gelingt eine Hand nach drei Versuchen an derselben Stelle nicht, die Haltung ändern.** Der Erzähler ohne Heft hatte viermal eine unklare Hand auf dem Knie. Mit der Hand in der Hüfte sieht man fünf Finger, schon die erste Zeichnung war brauchbar. `use_color_palette_correction` dabei weglassen, sonst bekommt das Hemd hautfarbene Flecken.
