# Offene Punkte

Hier steht nur, was noch offen ist. Erledigtes steht in der Git-Historie, die gültigen Entscheidungen mit Begründung in `entscheidungen.md`. Ist ein Punkt erledigt, wird er hier gestrichen und, falls er etwas entscheidet, in `entscheidungen.md` und der Besitzer-Datei eingetragen.

Angelegt am 11. November 2026, zuletzt nachgeführt am 5. Dezember 2026 (Durchsicht aller Dokumente; Erledigtes gestrichen). Kennungen: S = zurückgestellte Punkte aus Gutachten 4, A = Automatisierung, P = weitere Punkte, K = Abgleich zwischen Dateien.

## Entscheidungen und Aufgaben von Sebastian

| Nr. | Was offen ist | Wer, was zu tun ist | Besitzer-Datei |
| --- | --- | --- | --- |
| S6 | Feste Termine für Stufen, Steam-Seite und Demo. Das Next Fest im Februar 2027 ist abgesagt; nächstes Fest 14. bis 21. Juni 2027, Anmeldung bis 25. April 2027 mit veröffentlichter Store-Seite (Rückwärtsplan in `steam-seite.md`) | Sebastian legt das Startdatum fest, dann werden die Termine aus der Schätzung (20 Prozent Puffer) fest eingetragen | `03-produktion.md` (Puffer und Termin), `steam-seite.md` (Termine) |
| S7 | Gewerbe und Steuer | Sebastian, vor der Steam-Seite: Gewerbe anmelden, Steuernummer, Steuerberater-Erstgespräch (Kleinunternehmerregelung, Steam-Steuerinterview) | `03-produktion.md` (Rechtliches) |
| S10 | Registersuche zum Titel „Couch Quest“ in DPMAregister und EUIPO eSearch (Klassen 9, 28, 41) | Sebastian sucht und schickt das Ergebnis; danach mit Datum eintragen | `03-produktion.md` (Rechtliches), `01-konzept.md` (Rechtscheck) |
| P1 | Anwaltsstunde für Figurenliste und Titel | Sebastian, vor der Veröffentlichung (Budget 200 bis 350 €) | `03-produktion.md` (Rechtliches, Kosten) |
| P3 | Zwei-Klick-Steuerung bestätigen oder doch eine Verbenleiste | Sebastian nach dem ersten Test | `05-spielsysteme.md` (UI) |
| P4 | Vollvertonung oder Brabbel-Laute | Sebastian, spätestens zu Beginn von Stufe 5 (ab etwa 10.000 Wunschlisten Vollvertonung) | `03-produktion.md`, `04-audio.md` |

## Übergabe an den Klick-Test (PR #55, Prio 1)

Stand 4. Dezember 2026. Diese Notizen gibt der Thread mit den 29 Welt-4-Posenbögen als letzten Schritt an den Klick-Test-Thread (AP-24) weiter. Der Prio-1-Thread ergänzt sie, bis PR #55 gemergt ist. Belege (GIFs) liegen im Projektordner unter `prio1/`.

| Bereich | Was neu ist | Im Klick-Test prüfen |
| --- | --- | --- |
| Gesten aller Abschnitte | Gesten aus den Posenbögen (Finale, Welt 1 bis 4), gehaltene Posen, Redegesten | Keine Figur springt nach einer Geste an einen anderen Platz; gehaltene Posen enden mit der Szene |
| Hingehen (AP-05) | Max stellt sich neben Figuren statt hinein; Gesprächsplätze für Bernd (Kammer 3) und die Sphinx im Layout (`gespraech`) | Reden mit Bernd, Sphinx, M.U.T.T.I., Verhör und Anklage in Welt 2: Max steht frei, schaut zur Figur |
| Effekte an Skriptzeilen | `CQEffekte.BILDER`: Welt 4 (Keksdose, Ketten, Amboss, Deckel, Stinkwolke, Quote, Stumm, WRRUMM), Welt 1 (Fußbad), Welt 3 (Dampfseufzer, schmollender Lautsprecher in Kammer 3) | Effekt erscheint an der richtigen Stelle und verschwindet wieder |
| Welt 3 | Ankunft: Max nass in der Pfütze, Pixel springt vom Kopf (W3-F21); Büroturm: Locher des Klons mit Konfetti in der Zeitlupe (W3-G06) | Ankunft auch mit Esc überspringen: Max und Pixel stehen danach normal |
| Welt 4 | Comic-Kanal: Max, Käsemann und Pixel mit Kontur und Rasterpunkten (Shader), Welle beim ersten Umschalten (W4-G7, W4-B40); Messingschild am Porträt als Nahansicht (W4-N02), Pausentafel vor Mitternacht (W4-N03, zählt nicht für „Neugier“), lebendige Hintergründe | Nahansichten schließen mit Klick; Erfolg „Neugier“ bei 16 Nahansichten; nach dem Verlassen des Comic-Kanals und nach dem Laden eines Spielstands dort stimmt der Look |
| Zwischenspiele und Finale | Pixel schläft im Zwischenspiel 3 nach der Ankunft auf dem Handtuch; Finale mit Oma, Mutter, Robo, Abspann-Fotos, Werbeblock | Pixel wacht beim Figurenwechsel auf und geht normal; Finale bis zum Abspann durchspielen |
| Nahansichten | Schrift Nunito ExtraBold, alle DE und EN neu | Texte passen in ihre Felder (Fährtafel Welt 2) |
| Welt 4, Tag 4.12. | Tasten-Störungen beim Umschalten, Pause, Rückspulen, Suchlauf, Kanal 999; Sortier-Bildschirm der Comic-Panels; Archivband als Bild-in-Bild; Max landet liegend auf dem Testbild, Pixel auf der Brust; Lachkonserve wackelt | Panels mit Maus, Tastatur und Controller legen und zurücknehmen; Ankunft mit Esc überspringen: Pixel steht danach am Boden; Bild-in-Bild verschwindet nach W4_STUD_NAR_0260 |
| Welt 2 und Finale, Tag 4.12. | Pixels Kletterpartie an der Säule; Oma steigt durch die Luke; Modell 08/15 hält die Ofentür bis F1d; Minka und XXL-Ziege mit neuem Gang | Pixel steht nach der Kletterpartie im Heu auf; Roboter verlässt die Tür nach F1d |
| Welt 2, Tag 4.12. (spät) | Leonidas tritt vor Speer und Diskus rückwärts aus der Bahn und schaut dabei weiter zu Max | Finaltag mit Max nah an Leonidas starten: kein Umdrehen, Leonidas steht danach wieder in Ruhe |
| Übergebene Funde | ~~R5-W1-44, R5-W2-18, R5-W2-33 (d)~~ am 04.12. im Klick-Durchspieltest nicht mehr nachzustellen; Nachstellungen bleiben als Tests (`game/tests/klickwege/funde/`) | – |

Nachtrag Welt-4-Posenbögen (PR #61, 4.12. abends): Die Posenbögen W4-P01 bis P29 und die Bewegungen W4-B01 bis B15 sind alle eingebaut (Stand je ID in `docs/grafik/status-alle-shots.md`). Neu dazugekommen und im Klick-Test zu prüfen:

| Bereich | Was neu ist | Worauf achten |
| --- | --- | --- |
| Welt 4, Testbild | Flimmer ist bis zur Ankunft unsichtbar (Schalter W4_FLIMMER_DA), ploppt vor TEST_FLI_0060 herein, kichert bei TEST_FLI_0120 und ploppt nach TEST_PIX_0370 rückwärts weg; Ruhe-Schleife flackert | Flimmer erscheint nur einmal; nach Laden eines Spielstands richtig sichtbar oder unsichtbar; Esc beim Hereinploppen |
| Welt 4, Kapitolis | Sternchen kreisen über Pixel bei KAPI_MAX_0060 und KAPI_PIX_0070, Pixel schwankt benommen | Der Amboss verdeckt Pixel am Standplatz bis auf den Kopf (war vorher schon so); Sternchen verschwinden danach |
| Welt 4, Keller und Halle | Außerhalb von Szenen zieht alle 16 bis 30 s ein halb durchsichtiger Geist quer durch den Raum, ohne Klickfläche | Geist stört keine Szene und keinen Klick; kein Geist während Dialogen |
| Welt 4, Werbespot-Set und Fabrik | Käsemann hat Gesten: `erklaeren` (WERB_MAX_0180), `werfen` mit Stinkbombe (WERB_MAX_0190), `heldenpose` (FABR_MAX_0340, WERB_MAX_0370), `maske_ab` (FERN_MAX_0280); Variante ab FABR_PIX_0290 | Max wechselt danach sauber zurück in die normale Haltung |

## Vor der Steam-Seite auffrischen

| Nr. | Was offen ist | Wer, was zu tun ist | Besitzer-Datei |
| --- | --- | --- | --- |
| S9 | Store-Text zur KI-Offenlegung freigeben (Entwurf vom 5. Dezember 2026) und vor dem Einreichen gegen den Stand prüfen: Hauptfiguren wirklich von Hand nachgezeichnet (der Plan S16 entfällt), P4 Stimmen oder Brabbel, Muttersprachler, Retro Diffusion in ausgelieferten Bildern | Sebastian liest den Entwurf, Claude passt ihn vor dem Einreichen an | `steam-seite.md` (KI-Offenlegung) |
| S12 | Abspann mit Toadi vor dem Trailer-Schnitt prüfen; Trailer, Kapselbilder und erste Screenshots ohne Toadi und Zeldina | Sebastian beim Trailer-Schnitt | `03-produktion.md` (Parodien), `01-konzept.md` (Rechtscheck) |
| P6 | Errungenschaften in Steamworks: 13 Symbole 256×256 (Gemini, Freigabe nötig), GodotSteam einbinden, Demo-App und Errungenschaften klären, Steam Cloud auf `user://` | Claude, vor der Steam-Seite; Symbole im Grafik-Thread | `steam-seite.md` (Errungenschaften in Steamworks) |
| P16 | Zwei Barrierefreiheits-Felder fehlen knapp: „Subtitle Options“ (Hintergrund mit Deckkraft und eigene Größe für Blasen) und „Playable without Quick Time Events“ (Schalter zum Überspringen des Zombie-Tanzes). Beides braucht neue Zeilen in `ui.csv` | Sebastian entscheidet, ob es kommt; dann Claude | `05-spielsysteme.md` (Optionen), `steam-seite.md` (Barrierefreiheit) |
| P17 | Tag „Parody“ nach Anwaltsstunde und Anspielungsregister neu entscheiden | Sebastian nach P1 und CT-2 | `steam-seite.md` (Tags) |

## Grafik, Audio und UI erzeugen und testen

| Nr. | Was offen ist | Wer, was zu tun ist | Besitzer-Datei |
| --- | --- | --- | --- |
| S18 | Hörtest des Goblin-Lieds | Sobald das Lied erzeugt ist: Ist der Passwort-Teil verständlich? Untertitel sind schon fest eingeplant | `04-audio.md` |
| P8 | Bildschirm-Einblendungen des Zapp-O-Mat (80×60, im Spiel etwa 40×30): Sind Gesichter lesbar? | Test in Godot; sonst die 80×60-Fassung auch beim Ansehen nutzen | `grafik/02-prolog-und-finale.md` |
| P9 | Wartezeiten der Hinweise (30 und 60 Sekunden) | Nach dem ersten Test mit Fremden anpassen | `05-spielsysteme.md` (Hinweissystem) |
| P15 | Gesamtprüfung nach dem Aseprite-Durchgang | Der Aseprite-Durchgang ist erledigt (PR #70, 5. Dezember 2026). Offen ist nur die Gesamtprüfung über Grafik, Spielbarkeit, Optimierungen und Animationen mit einem anderen Modell; Sebastian startet sie nach dem Merge aller laufenden Threads | `grafik/00-stil-und-werkzeuge.md` (Ablauf) |
| P16 | Lebendige Hintergründe (Sebastian, 13. November 2026): kleine Bewegungen im Bild, damit Räume nicht wie Standbilder wirken | Stand 13. November 2026: Ebene gebaut (`skripte/objekte/cq_ambiente.gd`, angelegt von `CQRaum.ambiente_starten()`, Eintrag `ambiente:` im Layout mit `bereich` je Baustein; im Testmodus nur auf Abruf). Erster Raum Dorfplatz mit Vogelschwarm (3 bis 6 Vögel, zwei Flügelbilder) und Windstoß mit 10 bis 16 Blättern (drei Drehstufen, fünf Herbst- und Grüntöne), gezeichnet aus Punkten der Palette. Offen: weitere Bausteine und Räume, Windgeräusch. ~~In Aseprite echte Vogel- und Blatt-Sprites~~ erledigt 5.12.: `grafik/ambiente/vogel_sprite.png` (4 Flügelbilder, 7 × 5) und `blatt_sprite.png` (4 Drehstufen, 5 × 5), weiß und grau gezeichnet und mit der Farbe des Teils eingefärbt; Quellen `assets/max/quelle/aseprite/ambiente_*.aseprite`. **Nachgerüstet 5.12. (Sebastian: „mache alle räume die dir aufgefallen sind“):** Die fünf Räume ohne Bewegung und die fünf mit nur einer haben jetzt Effekte ohne neue Bilder, alles im Layout unter `effekte`/`ambiente`: Treppenhaus (Staub im Fensterlicht, Deckenlampe pendelt), Zauberstab-Laden (Staub vom Rundfenster), Sphinx (Sand weht, Nil glitzert), Grabhügel (Pollen, Vögel, Blätter), Werkstatt (Staub, Meer und Wanne glitzern), Startbüro (Staub in den Sonnenstrahlen), Testbild (Rauschwände stören), Kapitolis (Vögel), Zappmanns Studio (einzelne Monitore stören, Glanz auf dem Sofa), Supermarkt (Laterne flackert, Motten, Staub im Türlicht). Neue Bausteine in `CQRaum`: `partikel`, `motten`, `wackeln` mit `frequenz`. Dazu im Studio das jubelnde Publikum (Silhouetten rechts der Quotensäule, solange der Applaus an ist): ein Gemini-Bild für 0,07 $ (Freigabe `lebendig-gemini`), nur die dunklen Silhouetten übernommen (`assets/max/quelle/welt4/lebendig/jubel.py`). Vorgemerkt (Sebastian, 13. November 2026): Thronsaal mit Mondlicht, also bläulicher Lichtkegel durchs Buntglasfenster mit Staub darin, ab und zu von Wolken gedämpft, Figuren im Strahl leicht bläulich; Gemini malt den Raum schon nachts. Klassenzimmer: Kessel leuchtet nach Rätsel 6 gelb (Lichteffekt). Claude: eine allgemeine Ambiente-Ebene in `CQRaum`, je Raum im Layout eingetragen (`ambiente: [...]`), Auslöser zufällig alle 15 bis 45 Sekunden, nur Optik, kein Einfluss auf Rätsel. Bausteine: Vogelschwarm quer durchs Bild, Windstoß mit Blättern oder Blüten, Glühwürmchen, Staubflocken im Lichtstrahl, flackernde Glut und Fackeln, Glitzern auf Wasser, Dampf und Blasen am Kessel, Rauch. Vorschlag je Raum: Dorfplatz Vögel und Blätter; Troll-Brücke Vögel, Bach-Glitzern, Blüten; Wasserschloss Glitzern, Vögel; Zauberwald Glühwürmchen, Lichtstrahl-Staub, Leuchtpilz-Pulsieren; Taverne und Schmiede Feuerflackern, Funken; Klassenzimmer Kesselblasen, Staub im Fensterlicht; Zauberstab-Laden Staub; Bergwerk Fackeln, rieselnder Staub; Prolog-Räume Staub im Licht, Dachboden-Uhr. Stand 15. November 2026: Plan je Raum für Welt 1 und Welt 2 in `grafik/welt-1.md` und `grafik/welt-2.md` (Abschnitt „Lebendige Hintergründe“): in Godot fließendes Wasser, wiegende Bäume, Schilf und Tücher (Shader auf ausgeschnittenen Teilen), Wolken, schaukelnde Boote, Licht und Partikel; gemalt mit dem Baustein EFFEKT Feuer, Wimpel, Brunnen, Segelboote, Schiffe, Vögel, Tiere und Statisten (W1-B61 bis B76, W2-B11 bis B31). Eingebaut wird erst auf Sebastians Zuruf. Stand 15. November 2026 abends: gemalte Bildfolgen eingebaut (Layout „effekte“ mit `art: bild`, `CQRaum._bildfolge_*`; Streifen aus den Bögen mit `tools/ambiente.py` und `tools/ambiente.yaml` nach `grafik/ambiente/`, auf die Palette des Raums gerechnet) in Taverne, Schmiede, Klassenzimmer, Zauberstab-Laden, Troll-Brücke, Zauberwald, Luftschloss, Bergwerk, Wasserschloss, Dorfplatz, Turmkeller, Abstellkammern, Thronsaal, Hafen Syrakus, Fährsteg, Palastküche, Werkstatt, Startbüro, Grabhügel, Sphinx und Thronsaal Ramses; einmalige Effekte über `CQEffekte.bildfolge()` (Bohnenranke, Niesrosen, Fluch wird Käse, Pilz, Funken, Verwandlung und Staubwolke auf der Werkbank). nach dem Merge von PR #29 auch Nil-Delta (Feluke, Fischer, Ibis, Libelle, Wasserträgerin, Sanduhr), Agora (Menge, Tauben) und Stadion (Wimpel). Offen: Stadion-Zuschauer (W2-B26, wird neu gemalt), Kerze (W1-B88, kein gemalter Kerzenplatz), Maschine und Teig-Schwall (PF-B09, PF-B10, warten auf den Finale-Hintergrund des Dachbodens) | `05-spielsysteme.md`, `grafik/00-stil-und-werkzeuge.md` |
| P13 | Fertige Musik als Ergänzung (Humble-Bundle „The Complete Works“) | Sebastian prüft vor dem Kauf Lizenz (verkauftes Spiel erlaubt?) und Schleifen-Eignung | `04-audio.md` (Werkzeuge) |

## Animationen und Reste aus dem Aseprite-Durchgang (P15)

Die Liste aller Nacharbeiten an den eingebauten Hintergründen (Stand je Raum vom 13. November bis 5. Dezember 2026) ist abgearbeitet und liegt seit 5. Dezember 2026 im Archiv auf dem Spiele-PC (`E:\Claude\Spiele-Basis\archiv\max\docs-alt\offene-punkte-p15-nacharbeiten.md`, in Git bis Commit 001fa2f2). Die Regel daraus steht in `grafik/00-stil-und-werkzeuge.md`: Gegenstände und Deko werden im Raum nachgemalt (Umriss in einer dunklen Raumfarbe, Licht von oben links, Kontaktschatten). Übrig sind drei Kleinigkeiten:

- **Sphinx:** Die Klickfläche „Nase“ (565, 40, 35, 40) liegt nach R13 noch im Gesicht, die abgefallene Nase liegt im Sand bei etwa 505, 243 bis 550, 285 (Layout, `tools/layout/welt-2.yaml`).
- **Dachboden:** Das neue Kabel unter Pixel nach P1 einmal im Spiel ansehen.
- **Flusskarte:** Der Prompt in `grafik/welt-2.md` beschreibt noch den einen Fluss; im Spiel ist seit 5. Dezember die Karte mit Meer (Vorlage `assets/max/quelle/welt-2/flusskarte_meer_v2.png`).

### Animationen (komplett prüfen und überarbeiten)

Sebastian will alle Animationen im Aseprite-Durchgang vollständig prüfen und überarbeiten lassen (13. November 2026). Bisher entstehen sie per Code aus Standbildern (`tools/figur.py`) oder fehlen:

Blickrichtung (13. November 2026): Alle Figurenbilder schauen nach rechts (Minka war nach links gemalt und ist gespiegelt). Beim Betreten eines Raums schauen die Figuren zu Max, beim Reden drehen sie sich zu ihm (`CQRaum.blicke_anpassen()`, `CQFigur.schauen_zu()`). Eine feste Richtung legt das Layout je Raum fest: `blick: {schmied: links}`; die Figur dreht sich dann auch beim Reden nicht. Gesetzt: Humbert hinter dem Tresen nach rechts, Gollo am Tresen zu ihm, Schmied zum Amboss, Alwin zum Kessel. Platzhalter werden nie gespiegelt.

Grundsatz für das Review (Sebastian, 13. November 2026): Gehen bekommen nur Figuren, die im Spiel wirklich laufen. Für jede Figur neu überlegen, welche Bewegungen zu ihr passen, auch kleine Eigenheiten im Stand, zum Beispiel dreht die Schmiede-Ziege ab und zu eine Runde.

Schon vorgemerkt (Sebastian, 13. November 2026): Alwin rührt im Kessel (Kelle im Topf, Kreisbewegung); der Schmied hämmert am Amboss (Hammer heben und schlagen, ein paar Funken). Dafür fehlt noch ein Hammer: entweder in der Hand des Schmieds neu zeichnen oder als eigenes Sprite (Prompt nötig); auf dem Amboss liegt dazu ein glühendes Werkstück.

| Figur oder Objekt | Stand | Überarbeiten |
| --- | --- | --- |
| Max | Stehen: Atmen per Rig (nur Oberkörper und Kopf); Sprechen: Mund auf und Kopfnicken; Gehen: per Code aus dem Standbild (Ober-, Unterschenkel, Fuß, hinteres Bein als Kopie) | Gang flüssiger, Mundbewegung, Wenden |
| Max, Ankunft in Welt 1 | Fällt aus dem Wirbel (Tween von oben) und liegt um 90 Grad gedreht auf dem Rücken, steht nach Pixels Zeile 0020 ruckartig auf; Kamera wackelt kurz (`room_dorfplatz.gd`, `_landung`) | Eigene Bilder: Fallen, Aufprall mit Staubwolke, Hoodie über dem Gesicht, Aufsetzen (0030), Aufstehen (0050) |
| Toadi, Ankunft in Welt 1 | Wartet rechts außerhalb des Bildes und gleitet bei „Hilfe! Hilfe! Ein Held!“ (0100) zu seinem Platz; Max schaut erst nach links und dreht sich bei 0110 zu ihm um (Sebastian, 13. November 2026) | Rennen (8 Bilder, steht in `grafik/welt-1.md`), Keuchen (0120), Zeigen auf Max (fehlt noch in der Animationstabelle) |
| Opa | Ein Standbild für alle Bewegungen, Atmen und Reden per Rig, Gehen per Code | Eigene Posen, Gang |
| Pixel | Sitzen, Schlafpose, Gehen auf vier Beinen per Code (Stand- und Schwungphase); Aufstehen nur als Überblendung, weil eine Aufsteh-Animation fehlt (Sebastian, 12. November 2026) | ~~Aufstehen und Hinlegen als echte Animation~~ erledigt (AP-06, 4.12.: `aufstehen`, `hinlegen`, `aufwachen`, `schnuppern`) |
| Lippen | Mund bewegt sich so lange, wie der Satz geschätzt dauert; mit Aufnahme genau so lange wie die Datei (`Klang.stimme_zu`), auch bei „Untertitel aus“ (AP-02, R5-EXT-01/02, Test in `schalter.gd`) | Stufe 1 (Mund nach Lautstärke je Aufnahme) mit der Vertonung, siehe unten |
| Zapp-O-Mat | Sieben Zustände als Bildreihe | Übergänge prüfen |
| Humbert, Gollo, Zauberstabmacher, Minka, Toadi, Alwin, Schmied, Rotkäppchen, Waldemar, Grimmzahn, Goblin 1 und 2 | Atmen (4 Bilder) und Reden mit Kopfnicken (4 Bilder) per Rig aus dem Standbild; Gehen = Atmen. **Minka (15. November 2026): Gehen aus 16 gemalten Bildern (8 Schlüsselbilder, 8 Zwischenbilder, je von Gemini, nahe/ferne Beine getauscht), 66 ms je Bild; Quelle `E:\Claude\Spiele-Basis\assets\max\quelle\runde2\W1-B42_minka_gehen_g_kombi.png`. Später verbessern: Bild 10 hat graue Hüften, Bewegung noch leicht ruckig.** **Überholt 4.12. (AP-06): neuer Gang mit 12 Bildern und allen vier Beinen, die alte Folge mit Bild 10 gibt es nicht mehr.** | Mund beim Reden, echtes Gehen (Humbert in den Keller), Szenen-Animationen |
| Huhn, Schwan, Schmiede-Ziege, XXL-Ziege, Pixel als Ziege | Atmen per Rig, Reden als Kopfwippen um einen Pixel (Drehen gab bei Tieren Nähte); Gehen = Atmen; Pixel im Ziegenfell lädt jetzt sein eigenes Bild (`welt_1.gd`, `CQFigur.grafik_laden(variante)`) | ~~Gehen auf vier Beinen für die Ziegen und Pixel als Ziege~~ erledigt (AP-06: `gehen` bei Schmiede-Ziege, XXL-Ziege, Pixel als Ziege); das Huhn sitzt mit eigenem Korb, der Korb im Taverne-Hintergrund ist doppelt |
| Übrige Figuren (Welt 1 bis 4) | Noch Platzhalter; jede neue Figur bekommt beim Einbau dasselbe Grundpaket (Atmen, Reden) | Animationen von Grund auf |

### Reste aus AP-05 (Standplätze, 2. Dezember 2026)

- **XXL-Ziege als Begleiterin** (GD-W1-10): verdeckt in Schmiede, an der Brücke und auf dem Dorfplatz Wichtiges. Braucht je Raum einen eigenen Platz (Layout) und eine Regel, wann sie mitläuft. Tiere zählen in der Standplatz-Prüfung bewusst nicht mit.
- **Gehe-Punkte mit Blickrichtung im Layout** (Paket-Auftrag 1): heute gilt die allgemeine Regel aus `Spiel.hinpunkt`; feste Punkte nur bei Sphinx (`walk_to_point`) und Cicero (`figur_skala`).

### Reste aus AP-02 (Reden mit dem Mund, 2. Dezember 2026)

- **Stufe 1 der Lippensynchronisierung** (Review 21.11., Kapitel 3.4 der externen Quellen): Mund nach der Lautstärke-Kurve jeder Aufnahme (`mund: {zu, halb, weit}` je Figur). Vorbereitet ist nur die Länge. Sebastian (2. Dezember 2026): kommt mit der Vertonung, nicht vorher.
- **Erneuter Lauf von `tools/gesten_einbau.py`** für eine Figur aus `tools/mund_hand.py` überschreibt `idle` und `talk`; danach `tools/mund_hand.py <figur>` laufen lassen. `tools/reden_mund.py` nicht mehr auf Sheets anwenden.

### Reste aus AP-15 bis AP-25 (Stand 5. Dezember 2026)

AP-15 bis AP-23 sind erledigt; die drei an den Klick-Durchspieltest übergebenen Funde (R5-W1-44, R5-W2-18, R5-W2-33 d) ließen sich am 4. Dezember nicht mehr nachstellen. Übrig:

- **Grafikwünsche aus den Textrunden:** Ein Zombie verbeugt sich bei `W4_FRIE_MAX_0090` (noch ohne Bewegung); wahlweise eigene Grafik für das Bar-Minispiel. Zeugnis und Sobek als Folger sind erledigt.
- **AP-23:** Brückenzeilen der Pfote (Zombies, Kellertür) und die Balken-Fläche im echten Fenster anspielen (gehört zu den Klickwegen für Welt 4).
- **AP-25:** Die fünf gemergten Zweige sind gelöscht. Offen bei Sebastian: auf GitHub unter Settings → General „Automatically delete head branches“ einschalten (steht am 5. Dezember noch aus).

## Welt 3 nach dem Review (21. November 2026)

Restpunkte aus der Umsetzung der Arbeitspakete AP-01 bis AP-11 (Stand je Paket in `review/2026-11-20/arbeitspakete.md`, seit 4.12. im Archiv `E:\Claude\Spiele-Basis\archiv\max\docs-alt\review`).

| Nr. | Was offen ist | Wer, was zu tun ist | Besitzer-Datei |
| --- | --- | --- | --- |
| W3-6 | Sonne und Mond in der Stadtstraße (Klickfläche y 24 bis 40) liegen auf Höhe der Porträtleiste. Gemessen 04.12.: bei Kamera x 280 ist die Sonne an 36 von 36 Stellen anklickbar, bei Kamera ganz rechts (x 590) nur an 5, sonst liegt Max' Porträt darüber. Der Hotspot „Mond“ fehlte in der Szene und ist nachgebaut | Klickfläche tiefer legen oder Porträts dort ausblenden (AP-17) | `tools/layout/welt-3.yaml` |
| W4-K1 | Klickweg 05.12.: Das Notizbuch (R8, FBI-Agent) lässt sich nicht in die Hand nehmen; der Weg läuft nur mit der Sonnenbrille. Vorschlag: Notizbuch als „Zeigen“-Möglichkeit oder Dialogweg ohne Brille | Sebastian entscheidet; kein Text geändert | `game/skripte/welt_4.gd` |
| W3-15 | Code-Sicht Büro 50: Der Wortknopf „Kopie“ der Kaffeetasse nimmt Klicks in seiner Mitte nicht an, „Hausschuhe“ liegt darüber (Klick-Durchspieltest 04.12., `welt-3.txt` Zeile 194) | Claude: Knöpfe der Code-Sicht entzerren | `game/skripte/` (Code-Sicht) |
| W3-17 | Welt-1-Begleiter, die beim Speichern noch nicht bei Max stehen (Zeldina direkt nach R9 im Luftschloss), springen nach dem Laden an ihren Platz neben Max; nach der Lösungsszene sollten sie gleich hinlaufen (`begleiter_hinlaufen`). Kosmetisch, Klick-Durchspieltest meldet es als Hinweis | Claude: nach R9 `begleiter_hinlaufen` aufrufen | `game/skripte/welt_1.gd` |
| W3-14 | Rest aus AP-11 (Workflow), Stand 03.12.: erledigt sind Statusliste aus den Daten (`shot_status.py`), KI-Protokoll mit Status, Kosten und Freigabe (`tools/ki_protokoll.py`), Lauf-Rig im Repo (`tools/lauf_rig/`, AP-00), CI-Cache und Pfadfilter, Werkzeug-Schalter im `liesmich.md`. Offen: Ist-Kosten Welt 3 mit Kontostand, Originale als PNG | Sebastian: Kontostand AI Studio nennen | `lessons-learned.md` Abschnitt 8 |

## Welt 4, Grafik (26. November 2026)

Aus der Vervollständigung der Prompts (`grafik/welt-4.md`, Zweig `claude/project-thread-pmnx1g`) und den Grafik-Befunden des Reviews vom 21. November 2026. W4-G1 (Käsemann nur im Comic-Kanal) und W4-G2 (Rauschen bleibt Raum) sind am 26. November entschieden, siehe `entscheidungen.md`.

| Nr. | Was offen ist | Wer, was zu tun ist | Besitzer-Datei |
| --- | --- | --- | --- |
| W4-G3 | Sitcom-Küche, Werbespot-Set und Empfang sind jetzt 1280×360 (R5-W4-15); Layout ist verdoppelt, Anspieltest grün. Beim Einbau Laufwege und Startplätze im Spiel nachsehen | Claude beim Einbau | `tools/layout/welt-4.yaml` |
| W4-G4 | Fünf neue Ansehen-Zeilen ohne Skriptzeile (ON-AIR-Lampe, Applaus-Leuchtkasten, Glühbirnenreihen, Zeitungskiosk, Band im Studio) | Sebastian gibt frei; danach Claude: Zeilen ins Skript | `skript/welt-4.md` |

## UX-Review (27. November 2026)

U1 bis U5 sind am 3. Dezember 2026 erledigt (Browser-Link und Abschnitt „Spielen“ in der README, Schreibweise „worlds“, Schnellspeichern auf F6, Steuerungshilfe zu Spielbeginn; Entscheidungen in `entscheidungen.md`). Offen bleibt nur:

| Nr. | Was offen ist | Wer, was zu tun ist | Besitzer-Datei |
| --- | --- | --- | --- |
| U2a | Das GitHub-Repository heißt noch „Max-against-the-world“. Eine Umbenennung auf „worlds“ ändert die Adresse des Web-Builds (GitHub leitet nur das Repository weiter, nicht die Pages-Seite) | Sebastian entscheidet, ob und wann | `README.md` |
| U5a | Steuerungshilfe einmal am Bildschirm ansehen (Maus und Gamepad, große Schrift) | Sebastian beim nächsten Anspielen | `05-spielsysteme.md` (UI) |

## Codex-Review (5. Dezember 2026)

Zweite Meinung von Codex (Technik, Animation, Konzept, Skript), geprüft gegen main. Umgesetzt im selben PR: sicheres Speichern (Nachbardatei, Speicherwünsche während Szenen bleiben erhalten, Stände aus neuerer Version werden abgelehnt), Lizenztexte neben jedem Build (`tools/lizenzen_beilegen.py`), 17 fehlende englische Zeilen in Welt 4 (`skript_export.py` meldet künftige Lücken), Doku auf den echten Grafikweg. Texte nach Sebastians Wahl (05.12.): eigene Wurfscheiben-Zeile `W2_FINA_NAR_0165`, Pixel peilt in `FI_WOHN_NAR_0280` das Sofa erst an, Zappmann sagt „1977 ist verziehen“ statt „der Backofen“, Leonidas bietet den Ersatz schon nach allen acht Aussagen an (löst W2-35 ab). Offen:

| Nr. | Was offen ist | Wer, was zu tun ist | Besitzer-Datei |
| --- | --- | --- | --- |
| CX-2 | Pixel läuft seitlich mit 30 ms, vorn und hinten mit 70 ms je Bild; der Tempoausgleich rechnet für alle Richtungen mit der Schrittweite des Seitengangs | Claude: GIF in Spieltempo ansehen, bei Rutschen `schritt_px` je Richtung messen | `cq_figur.gd` (`_bein_faktor`) |
| CX-4 | Lizenzen auch im Spiel selbst zeigen (Menüpunkt oder Abspann), nicht nur als Ordner neben dem Build | vor der Veröffentlichung, braucht neue UI-Zeilen | `licenses/README.md` |

## Codex-Tiefenreview (5. Dezember 2026)

Skript und Grafik in der Tiefe, geprüft gegen main (Claude Doc „Codex-Tiefenreview vom 5.12. – geprüft“). Umgesetzt: Archimedes-Bedingung, Kalles Antwort nach R13, Welt-Gesten vor Max' Redegeste, Opa an der Werkbank, Landepunkte (Glücksrad, Sitcom-Küche, Startbüro, Treppenhaus, Savanne), Icon der glühenden und ewigen Energiezelle, Abspann-Fotos laufen unter Waldemars Lied, sechs Textvarianten nach dem Zweig mit oder ohne 08/15, Leonidas im Kanal-7-Bild, Niesrosen im Abspann (Foto 5), Sneaker-Animation bei der Nil-Ankunft (W2-P65), Fledermann kopfüber gesäubert, Zustandsbilder in den Farben ihres Grundbilds (`tools/raumfarben.py`), fünf schwächere Gags nach Sebastians Wahl neu (SYS_ERS_MAX_0070, W1_BERG_PIX_0135_2, W3_TURM_MAX_0300, W3_EING_MAX_0490, W2_STOL_MAX_0020). Offen:

| Nr. | Was offen ist | Wer, was zu tun ist | Besitzer-Datei |
| --- | --- | --- | --- |
| CT-2 | Anspielungsregister: 57 Stellen mit Prüfbedarf F oder T | vor der Steam-Seite mit dem Markencheck und der Anwaltsstunde durchgehen | `docs/anspielungsregister.md` |
| CT-3 | FBI-Agent: „Taschenlampe zittert“ hat keine Bewegung | niedrig; Lampenschein im Raum kurz flackern lassen oder so lassen | `game/skripte/welt_4.gd` |

## Automatisierung

Alle sechzehn Ideen sind in `03-produktion.md` (Abschnitt Automatisierung) mit Nutzen, Aufwand und Stufe beschrieben. Hier stehen nur die, an denen noch etwas offen ist. Erledigt und deshalb gestrichen: A1 (`tools/skript_export.py`), A2 und A13 (`tools/pruefen.py`, `tools/alles_pruefen.py`), A3 (Anspieltests je Welt), A4 (Spielstand-Tests, GdUnit4), A7 (GitHub Actions), A11 (`tools/ki_protokoll.py`), A14 (`tools/spieldaten.py`) und A16 (`game/tests/bildschirm_vergleich.gd`). A10 (Grafik-Batch über Retro Diffusion) entfällt, weil die Grafik über Gemini, Meshy und Aseprite entsteht.

| Nr. | Was | Stufe |
| --- | --- | --- |
| A5 | Parallele Claude-Agenten je Raum | 4 |
| A6 | Audio-Pipeline mit ElevenLabs-API und Audacity-Batch | Technik 2, Vollvertonung 5 |
| A8 | Web-Export für Testspieler: gebaut. Vorlage „Web Testbuild“ in `game/export_presets.cfg` (ohne Threads, also ohne SharedArrayBuffer-Header), der Workflow „Testbuild“ liefert ihn als drittes Artefakt, im Browser lädt der Telemetrie-Knopf das Protokoll als Datei herunter. In Chromium geprüft: Zustimmung, Epilepsie-Hinweis, Menü und Prolog-Start laufen; am 11. November 2026 auch Pausemenü und „Hauptmenü“ (die Seite lädt neu, der Spielstand bleibt). Offen: einmal an einem echten Bildschirm mit Ton durchspielen, privat auf itch.io hochladen | gebaut, Rest 2 |
| A9 | Telemetrie im Testbuild: gebaut (Protokoll, Zustimmung, Auswertung, Beobachtungsbogen, Testbuild-Workflow; Stand in `03-produktion.md`). Offen: Testbuild einmal am Bildschirm unter Linux und Windows prüfen (Zustimmungsdialog, Einstellungen, Mauszeiger, da Popochiu im Export Fehler in seinen Editor-Skripten meldet), Upload an einen eigenen Dienst statt Datei per Hand | gebaut, Rest 2 |
| A12 | Englische Fassung per Claude aus der CSV mit Glossar: Werkzeug `tools/en_eintragen.py`, alle Skriptzeilen, Systemzeilen und Menüs sind übersetzt und am 11. November 2026 einmal ganz gelesen und vereinheitlicht (Stand in `05-spielsysteme.md`). Offen: Prüfung der Witze und Wortspiele durch einen Muttersprachler | Text fertig, Prüfung in 5 |
| A15 | Playtest-Auswertung per Claude | 3 |

Dateigrenze für GDScript (Sebastian, 5. Dezember 2026): Die gdlint-Grenze steigt von 2.500 auf 3.500 Zeilen (`gdlintrc`, `max-file-lines`), statt `welt_2.gd` (3.078 Zeilen) und `welt_4.gd` (2.613) aufzuteilen. Danach fallen beide aus der Grundlinie `tools/gd_pruefen_basis.json`; `welt_3.gd` hat 3.912 Zeilen und bleibt auch über der neuen Grenze. Die Klickwege für Welt 4 und Finale kommen als neue Abschnitte in `tools/klick_durchspiel.py` (Anleitung in `docs/entwicklerwerkzeuge.md`, Abschnitt „Tests: was läuft wo“).
