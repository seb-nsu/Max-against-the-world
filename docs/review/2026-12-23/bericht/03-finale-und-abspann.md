# Kapitel 3: Finale und Abspann je Raum

Stand `main` f5429588. Gespielt mit der Fernsteuerung (echte Klicks und Tasten, kein Testmodus) in vier Läufen; die kritischen und wichtigen Funde hat der Hauptprüfer danach selbst nachgestellt (Spalte „Nachgeprüft“). Zeilenangaben ohne Dateinamen meinen `game/skripte/finale.gd`. Belege: `belege/fi/`, `belege/nachpruefung/`. „gesehen“ heißt im laufenden Spiel unter Linux, „gelesen“ nur im Code.

**Funde im Finale:** 27 (2 kritisch, 14 wichtig, 11 kosmetisch). R6-FI-01 hat der Hauptprüfer von wichtig auf kritisch gehoben: Das Spiel endet für jeden Spieler mit einem Programmabbruch, und „Hauptmenü“ beendet es in jedem Raum.

## Durchspielbarkeit je Variante

| Variante | Ergebnis | Lauf |
| --- | --- | --- |
| (a) ohne Modell 08/15, Kekse im Inventar | bis zum letzten Satz durchgespielt; frisch von `welt4_ende` im Lesetempo noch einmal bis zum Abspann | fi-1, fi-4 |
| (b) mit Modell 08/15 | durchgespielt; Stand hergestellt (`W3_FREUND_0815` gesetzt, nicht erspielt) | fi-2 |
| (c) Kekse aus der Fundkiste, und ganz ohne Kekse | beide durchgespielt; mit Keksen vier Zeilen mehr in der Auflösung | fi-2, fi-3 |
| (d) Goblin-Foto | Foto 4 in allen drei Fassungen gesehen (4a hergestellter Stand), Bild und Erzählzeile passen | fi-1, fi-2, fi-3 |
| Reihenfolge | D vor A und B: Teigschwall, nichts verloren. D ohne A: geht. Jede Zeile der Fehlversuch-Tabelle kommt. | fi-2, fi-3 |
| als Pixel | alles Ersatzzeilen oder Max spricht; nichts auslösbar, was nicht soll | fi-2, fi-3 |

## Lade-Proben

| Probe | Ergebnis |
| --- | --- |
| F6/F9 in Stufe 1, im Rätsel, als Pixel mit Zelle im Maul | Stand stimmt, Figuren am Platz. F5 tut nichts. |
| „Fortsetzen“ am Autospeicher der Übergabe | in Ordnung |
| „Fortsetzen“ nach dem Ende der Auflösung (aus dem Wohnzimmer oder vor dem Supermarkt beendet) | Dachboden ohne Oma, Luke zu gezeichnet, Opa verdeckt Zeldina, Opa öffnet sein Prolog-Gespräch; Weg hinunter geht (R6-FI-16) |
| Autospeicher beim Betreten des Wohnzimmers | Ankunftsszene entfällt nach dem Laden (R6-FI-18) |
| F6 im Oma-Gespräch, dann „Fortsetzen“ | **Sackgasse** (R6-FI-02) |
| Speichern bei offenem Fragenmenü der Auflösung, neu laden | Geständnis und Omas Auftritt fehlen, Spiel bleibt beendbar (R6-FI-04) |
| Laden bei offenem Auswahlmenü | Menü bleibt, alte Szene läuft im geladenen Stand weiter, Rätsel übersprungen (R6-FI-03) |
| „Fortsetzen“ nach dem Abspann | Max und Pixel stehen wieder vor der Tür (R6-FI-26) |

## Funde je Raum

### Dachboden bei Nacht (Übergabe, Rätsel, Auflösung)

Das Rätsel verzeiht jede Reihenfolge, jede Zeile der Fehlversuch-Tabelle kommt im Spiel. Größen stimmen (Max 175 px, Zeldina 183, Roboter 183, Opa 195 weiter vorn; die Maschine ist 1,2-mal so hoch wie Max). Schlecht ist, wo die Gäste erscheinen: vor dem Zapp-O-Mat, auf Max und auf Opas Wanderplatz.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-FI-03 | wichtig | Spielstand | Dachboden, Kanalwahl und Fragen der Auflösung; `spielstand.gd:60–68`, Z. 572–580, 957–997 | Bei offenem Auswahlmenü kann geladen werden. Das Menü bleibt über dem geladenen Stand offen, die alte Szene läuft darin weiter. Nachgestellt: Stand aus Stufe 1 geladen, danach Geständnis, Oma und Wohnzimmer, ohne dass das Rätsel gespielt wurde (offene Schritte F1, F2). Im Fall der Kanalwahl schreibt die alte Szene `FI_KANAELE` mit doppeltem Eintrag, und bei offenem Menü sind Klicks im Raum möglich. | `laden_bei_offenem_fragenmenue_raetsel_uebersprungen.png`, `laden_bei_offener_kanalwahl_menue_bleibt.png` | Offenes Auswahlmenü (`Spiel.auswahl`) in `beschaeftigt()` aufnehmen und Laden wie Speichern sperren, oder beim Laden Menü und laufende Regel abbrechen. | bestätigt |
| R6-FI-04 | wichtig | Spielstand | Dachboden, Fragen der Auflösung; Z. 957–997 | Speichern (F6 oder Pausemenü) bei offenem Fragenmenü. Nach dem Laden läuft die Auflösung nicht mehr an: Opas Geständnis und Omas Auftritt, also der Höhepunkt, fehlen. Max steht frei, die Luke ist ein normaler Ausgang, das Notizbuch zeigt weiter „Den Riegel der Luke aufbekommen“. Spiel bleibt beendbar. | `h_robo_laden_mitten_in_aufloesung_max_frei.png` | Wie R6-FI-03. Zusätzlich beim Betreten des Dachbodens mit gelöstem F1d und ohne `FI_WOHN_ANKUNFT` die Auflösung neu starten. | bestätigt |
| R6-FI-13 | wichtig | Einbau, Überlappung | Dachboden; Z. 25, 715, 748; Opas Wanderplätze in `room_dachboden.gd` (`_opa_umhergehen`) | Zeldina erscheint bei (240,307) vor dem Zapp-O-Mat und verdeckt Bildschirm und Drehknopf, während der Spieler Kanäle wählt. Der Roboter erscheint bei (293,307) auf Max (283,300), Max ist fast ganz verdeckt. Nach Schritt A steht Zeldina (452,318) auf Opas Wanderplatz (459,322): Opa verdeckt sie und ist nicht anklickbar. | `dach_kanalwahl_zeldina_vor_bildschirm.png`, `h_robo_dach_roboter_auf_max.png`, `dach_nach_A_zeldina_in_opa.png` | Ankunftsplätze links und rechts neben den Zapp-O-Mat statt davor; Max vor der Kanalwahl auf einen festen Platz. Opas Wanderplatz bei der Luke sperren, solange Zeldina am Riegel steht. | teilweise: Max vor der Maschine gesehen, Zeldina und Roboter in diesem Stand nicht |
| R6-FI-16 | wichtig | Spielstand | Dachboden nach der Auflösung; Z. 995–996, 1196, `game/skripte/objekte/cq_raum.gd:318–322` | Der letzte Autospeicher vor dem Schluss liegt am Ende der Auflösung noch auf dem Dachboden; Wohnzimmer und Supermarkt speichern nicht. Wer dort beendet, landet mit „Fortsetzen“ auf dem Dachboden ohne Oma, mit zu gezeichneter Luke, Pfote „Die Luke geht gleich auf“, und muss hinunterlaufen und die 203 Sekunden im Wohnzimmer noch einmal sehen. | `dach_fortsetzen_nach_aufloesung_zeldina_hinter_opa.png`; Ladeseite fi-4 (Plätze 14 Dachboden, 15 Treppenhaus, 16 Wohnzimmer) | Autospeicher nach der Ankunftsszene im Wohnzimmer und beim Betreten des Supermarkts. | bestätigt (am Code) |
| R6-FI-17 | kosmetisch | Bedienung | Dachboden; Z. 580, 910–943, 966 | Rechtsklick bei offenem Auswahlmenü wählt die erste Option: ersten Kanal, erste Frage. Im Tastenmenü drückt er die rote Taste und löst damit den letzten Schritt. | Verlauf fi-2 (`rklick 500 150` → `FI_RAET_OPA_0270`), fi-3 | Rechtsklick ohne Wirkung oder als „Zurück“; im Tastenmenü nie die rote Taste. | nein (Beleg des Teilprüfers) |
| R6-FI-23 | kosmetisch | Bedienung | Dachboden, Zeldinas Gespräch | Nach Schritt A schiebt die lange Option `FI_RAET_MAX_0095` „Zurück“ aus dem sichtbaren Bereich (erst nach Rollen zu sehen, auch im Englischen). Die beiden Plauderfragen schließen das Menü jedes Mal und bleiben stehen. | `dach_zeldina_menue_zurueck_nicht_sichtbar.png` | Option mit `//` teilen oder kürzen; gestellte Fragen ausblenden und im Menü bleiben. | nein (Beleg des Teilprüfers) |
| R6-FI-24 | kosmetisch | Einbau | Dachboden, Figurenwechsel | Beim Wechsel zu Pixel springt Max ohne Lauf vom Sessel (480,265) nach (245,252) hinter den Zapp-O-Mat und steht dort bis zur Hüfte verdeckt. | `dach_vor_wechsel_max_am_sessel.png`, `dach_wechsel_max_springt_hinter_fernseher.png` | Max stehen lassen, wo er ist, oder hinlaufen lassen; Warteplatz neben dem Gerät. | nein (Beleg des Teilprüfers) |

### Treppenhaus

Kein Fund. Max kommt oben mit Skala 0,85 an und ist unten bei 0,91, die Stufen passen dazu.

### Wohnzimmer (Geburtstag)

Die Figuren sind als Familie glaubhaft groß (Max 170 px, Oma 171, Mutter 176, Zeldina 177, Opa 181), aber der Raum ist zu voll: fünf bis sechs Figuren auf 260 px Breite. Hier liegt die eine Sackgasse des Finales (R6-FI-02).

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-FI-02 | **kritisch** | Spielstand, Sackgasse | Wohnzimmer; Z. 1063 und 1073, `game/skripte/spielstand.gd:60–68` | F6 während Omas Geschichte: Das Speichern wird in der Lücke vor der Szene der Mutter nachgeholt, `FI_MUTTER_DA` ist da schon gesetzt. Nach „Fortsetzen“ reagiert Oma nicht mehr, Opa und Mutter geben nur Ersatzzeilen; Supermarkt und Abspann sind nicht mehr erreichbar, auch nicht über eine zweite Auflösung. Rettung nur über einen älteren Autospeicher. Über Oma gesehen; der Weg über Opa nutzt denselben Code (gelesen). | `wohn_sackgasse_nach_f6_im_oma_gespraech.png`; Verlauf fi-3 `[37.7] ZUSTAND FI_MUTTER_DA` / `GESPEICHERT Platz 13` | Schalter erst am Ende der Szene setzen und die ganze Folge bis zum Raumwechsel als eine Sperre führen (`Spiel.in_szene`). Zur Reparatur vorhandener Stände: bei `FI_MUTTER_DA` ohne `FI_SUPERMARKT` die Szene beim Ansprechen von Oma nachholen. | bestätigt |
| R6-FI-09 | wichtig | Einbau, Text | Wohnzimmer; Z. 1183–1195, `FI_ABSP_NAR_0010` | Toadis Senderbild erscheint als etwa 250×190 Pixel großes Bild links über Opa und Zeldina, nicht auf dem Fernseher rechts, und verdeckt den Anfang seiner Zeile (zu lesen: „x, aber deine Milch ist in einem / deren Supermarkt.“). Der Erzähler sagt dazu „Max geht am Zapp-O-Mat vorbei“; der steht auf dem Dachboden, Max bewegt sich nicht. | `wohn_toadi_einblendung_verdeckt_text_und_figuren.png` | Bild auf den Fernseher legen oder mittig mit Text darunter. Erzählzeile auf den Fernseher im Wohnzimmer umschreiben. | bestätigt |
| R6-FI-12 | wichtig | Einbau, Überlappung | Wohnzimmer; Z. 28 (`MUTTER_PLATZ` 399,307) | Die Mutter läuft zu ihrem Platz und steht dann in Max (426,306): Kopf an Kopf, Max halb verdeckt. Opa (187), Zeldina (240), Roboter (293), Oma (346) stehen im 53-Pixel-Raster ineinander; mit Roboter sind Kuchen und Tisch verdeckt. Opas Gesicht liegt hinter Zeldinas Kopf. | `wohn_mutter_steht_in_max.png`, `h_robo_wohn_vier_figuren_in_reihe.png`, `wohn_ankunft.png` | Max vor der Szene auf einen festen Platz führen (etwa x 480) oder den Platz der Mutter danach richten. Abstände auf rund 75 Pixel, Roboter an den Rand (neben den Schrank), Kuchen frei lassen. | bestätigt |
| R6-FI-15 | wichtig | Ablauf, Zustand | Wohnzimmer, Ausgang Treppenhaus; Z. 446, 519–521, 910–943 | Während des Geburtstags kann Max hinaus und auf den Dachboden. Dort stehen Opa, Zeldina und Pixel noch einmal, der Kuchen ist im Ofen, die Luke zu. Zündkapsel auf Empfänger und rote Taste: Die ganze Auflösung samt Omas Auftritt läuft ein zweites Mal. Keine Sackgasse. | `dach_waehrend_geburtstag_alle_doppelt.png` | Den Ausgang im Wohnzimmer mit einer Zeile sperren („Jetzt nicht, Oma schneidet an“), oder den Dachboden nach `FI_WOHN_ANKUNFT` leer zeigen und den Empfänger sperren. | bestätigt bis auf die zweite Auflösung (nicht neu gespielt) |
| R6-FI-18 | kosmetisch | Spielstand | Wohnzimmer; `cq_raum.gd:318–322`, Z. 1000 | Der Autospeicher beim Betreten (nur über das Treppenhaus) wird vor `FI_WOHN_ANKUNFT` geschrieben. Nach dem Laden läuft die Ankunftsszene mit „Kuchen ohne Milch? Konrad.“ nicht an, der Auftrag für den Supermarkt fehlt dem Spieler. | Lauf fi-4 | Entfällt mit R6-FI-16, sonst Szene nach dem Laden nachholen. | nein (Beleg des Teilprüfers) |
| R6-FI-22 | kosmetisch | Text, Klickflächen | Wohnzimmer | Ansehen von Opa, Oma, Pixel, Mutter, Roboter gibt allgemeine Ersatzzeilen (bei Oma „Mein Handy hätte das gewusst“). Schrank, Stehlampe, Zeitung tragen Prolog-Zeilen, der Hotspot „Zeitung“ liegt unter dem Kuchen. | Verläufe fi-1, fi-2 (`SYS_ERS_MAX_0070`, `0090`, `0170`, `0200`, `0240`, `0140`) | Je Figur eine Zeile für den Geburtstag; „Zeitung“ im Finale abschalten. | nein (Beleg des Teilprüfers) |
| R6-FI-27 | kosmetisch | Größenverhältnis | Wohnzimmer, Türöffnung rechts (auch Prolog); `tools/layout/prolog.yaml` (Wohnzimmer, `tiefe 0.85`) | Die Türöffnung zum Treppenhaus ist rund 258 Pixel hoch, Max darin 170. Die Tür ist damit gut 1,5-mal so hoch wie er, er wirkt beim Hereinkommen klein. Zu Möbeln und anderen Figuren passt seine Größe. | `wohn_ankunft.png`, `h_robo_wohn_vier_figuren_in_reihe.png` | Kein Umbau nötig; wenn der Raum ohnehin angefasst wird, Max' Platz an der Tür 20 Pixel weiter in den Raum legen. | nein (Beleg des Teilprüfers) |

### Supermarkt

Das letzte Bild des Spiels hat den deutlichsten Größenfehler: Max ist höher als die Tür, durch die er gehen soll. Er geht auch nicht hinein.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-FI-05 | wichtig | Ablauf | Supermarkt; Z. 1216–1219, 1285 | Klick auf die Tür, während die Erzählzeile „Die Tür gleitet auf. Max geht hinein.“ steht (rund 8,5 s): Der Abspann läuft doppelt, Texte liegen übereinander, Fotos fallen aus, der Autospeicher am Ende fehlt. Der Zeiger steht nach dem ersten Klick ohnehin auf der Tür, wer Text wegklickt, löst es aus. | `abspann_doppelt_texte_uebereinander.png`; Verlauf fi-4 `[22.9] SAGT FI_SUPM_MAX_0080` (zweites Mal) | Am Anfang von `benutzen_automatische_tuer` einen Schalter setzen und beim zweiten Aufruf sofort zurückkehren; `FI_SUPM_NAR_0090` in die `_szene` ziehen. | bestätigt |
| R6-FI-07 | wichtig | Abspann, Inszenierung | Supermarkt; Z. 1285, 1311–1317; `docs/raetsel/finale.md` Z. 37 | Der Erzähler sagt „Max geht hinein“ und „Schwarzblende“. Im Bild bleibt Max vor der Tür stehen, es wird nicht schwarz. Pixels letzter Satz („Er hat die Milch geholt.“) kommt vor dem Supermarkt, Max steht daneben, Porträts und Pfote sind eingeblendet. Laut Rätseldokument sollte der Satz auf dem Sofa fallen. Danach endet das Programm ohne Schlusstafel. | `abspann_schlusssatz_max_steht_noch_vor_der_tuer.png` | Max durch die Tür gehen lassen und ausblenden, Schwarzblende, Bedienelemente aus. Pixels Satz über Foto 5 (Pixel liegt dort auf dem Sofa) oder über Schwarz, danach eine kurze „Ende“-Tafel. | bestätigt |
| R6-FI-08 | wichtig | Größenverhältnis | Supermarkt; `tools/layout/finale.yaml:10 ff.` (keine `tiefe`) | Max misst 189 Pixel, die Türöffnung 130, ein Einkaufswagen rund 55. Max ist damit 1,45-mal so hoch wie die Tür, vor der er steht; sein Kopf ragt über den Türsturz. Pixel ist bis zu den Ohren rund 53 Pixel hoch (mit Schwanz 63), also so hoch wie ein Einkaufswagen. In den anderen Räumen des Finales liegt die Skala bei 0,85 bis 0,97, auf dem Dorfplatz bei 0,59. | `supermarkt_max_vor_tuer_groesse.png`, `supermarkt_max_und_pixel_zu_gross.png` | `tiefe` eintragen, sodass Max an der Tür (y 300) rund 100 bis 110 Pixel misst (Skala etwa 0,55 bis 0,6) und vorn am Gehweg höchstens 0,7. Danach im Raum mit Pixel ansehen. | bestätigt |

### Abspann und Schluss

Die fünf Fotos laufen ohne Klick in gutem Tempo (55 s). Danach steht das Bild beim Lied still, und nach dem letzten Satz ist das Fenster weg.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-FI-01 | **kritisch** | Absturz | Supermarkt (Abspann-Ende) und Pausemenü in jedem Raum; `game/skripte/spiel.gd:242` (Aufrufer `finale.gd:1317`, `pausemenue.gd:114`, `demo.gd:63`) | Nach dem letzten Satz und bei „Hauptmenü“ beendet sich das Programm und startet nicht neu: `Unknown display driver 'X11', aborting.` Der Neustart hängt `--display-driver` mit `DisplayServer.get_name()` an, das liefert „X11“, gültig ist „x11“. Gesehen unter Linux in jedem Lauf, auch ohne Fernsteuerung von Hand. Windows nur gelesen (Godot-Quelltext 4.7: „Windows“ gegen „windows“, Vergleich genau), dort ist dasselbe zu erwarten. Kein Fortschritt verloren. | `abspann_ende_neustart_scheitert.txt`; `godot.log` fi-1 Z. 302, 532, 566 | `DisplayServer.get_name().to_lower()` oder den Schalter weglassen. Test in `game/tests/menues.gd` Z. 164–174 um den Anzeigetreiber ergänzen. Auf dem Spiele-PC einmal von Hand „Hauptmenü“ drücken. | bestätigt, vom Hauptprüfer auf kritisch gehoben |
| R6-FI-06 | wichtig | Abspann, Text | Abspann über Foto 5; Z. 1305–1309, 1222–1228, `klang_einsatz.gd:13` und `:83` | Die acht Liedblasen `FI_ABSP_WAL_0160` bis `0190_2` sind nicht zu sehen (das Foto liegt darüber), jede wartet auf einen Klick. Der Spieler sieht ein Standbild und weiß nicht, dass er klicken muss; ohne Klick geht es nicht weiter (45 s gewartet). Die Optionen versprechen, dass Liedtext immer erscheint. Das Lied selbst ist die Fassung aus dem Zauberwald mit anderem Text (bekannt, Altfund 346). | `abspann_foto5_liedzeile_unsichtbar.png` | Liedtext über der Foto-Ebene zeigen und im Takt von selbst weiterlaufen lassen. Eigenen Gesang für die Abspann-Zeilen erzeugen. | bestätigt |
| R6-FI-10 | wichtig | Übersetzung | Abspann, Fotos 1 bis 5; `game/grafik/einblendungen/abspann_foto_*.png`, `tools/grafik_finale/abspann_fotos.py:111–121`, Z. 1228 | Im englischen Spiel stehen auf allen Fotos deutsche Unterschriften („Der Kuchen war keine Lüge.“ …), darüber zeigt der Erzähler „Caption: "The cake was not a lie."“. Die Unterschrift ist ins Bild gebrannt, eine englische Fassung gibt es nicht. Neu; Altfund 475 nennt nur die Silbenschilder in Foto 4a. | `abspann_en_deutsche_bildunterschriften.png` | Unterschrift als Text aus `texte.csv` über das Foto legen, oder je Foto eine `_en`-Datei erzeugen und nach Sprache laden. Dann kann „Unterschrift: …“ aus der Erzählzeile (R6-TX-02). | bestätigt |
| R6-FI-25 | kosmetisch | Bedienung | Abspann und Erzählzeilen | Über den Fotos steht der Wartezeiger (Sanduhr) mitten im Bild. Während Erzählzeilen bleibt der Raum anklickbar: Ein Klick zum Weiterschalten löste vor dem Supermarkt die Ersatzzeile `SYS_ERS_MAX_0170` aus (gleiche Ursache wie R6-FI-05). | `abspann_en_deutsche_bildunterschriften.png` | Zeiger im Abspann ausblenden; Klicks während Erzählzeilen nur zum Weiterschalten werten. | nein (Beleg des Teilprüfers) |
| R6-FI-26 | kosmetisch | Spielstand | Hauptmenü nach dem Ende; Z. 1315–1316 | „Fortsetzen“ nach dem Abspann lädt den Autospeicher vom Ende: Max und Pixel stehen wieder vor der Tür, als wäre nichts gewesen, die Tür spielt den Abspann noch einmal. `FI_ENDE_GESEHEN` hat keine sichtbare Wirkung. | Lauf fi-1 | Nach dem Ende „Fortsetzen“ ausblenden oder einen Stand „Ende gesehen“ mit kurzem Hinweis zeigen. | nein (Beleg des Teilprüfers) |

### Ganzes Finale

Timing, Hinweise und Zeilen, die mehrere Räume treffen.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |
|---|---|---|---|---|---|---|---|
| R6-FI-11 | wichtig | Timing | Dachboden und Wohnzimmer; Z. 475, 957–997, 1000, 1023–1100 | Strecken ohne Eingabe im Lesetempo: Heimkehr 100 s und nach einem Klick noch einmal 136 s; von der letzten Frage der Auflösung bis frei im Wohnzimmer 362 s (Geständnis 222, Oma 97, Ankunft 38); vom Klick auf Oma bis vor den Supermarkt 203 s. Von der letzten Frage bis zum Ende des Abspanns hat der Spieler in rund elf Minuten drei Eingaben. | Zeittabelle in den Rohnotizen (fi-4) | Das Geständnis in Fragen teilen, die der Spieler stellt, oder straffen; in der langen Strecke mindestens ein bis zwei Klicks mit Bedeutung (Luke öffnen, Kuchen anschneiden). | bestätigt |
| R6-FI-14 | wichtig | Text, Zustand | Wohnzimmer und Dachboden; Z. 509–514, 241–244, `spiel.gd:1841` | Gespräche aus anderen Abschnitten laufen im Finale: Zeldina im Wohnzimmer öffnet ihr Welt-1-Gespräch („Was willst du mit dem Turm?“ `W1_LUFT_MAX_0730`, Schluss „Gehen wir.“). Opa auf dem Dachboden nach der Auflösung öffnet sein Prolog-Gespräch (`P0_DACH_MAX_1310`). Pixels Prolog-Zuruf `P0_DACH_PIX_1230` erscheint während der Tastenwahl. | Verläufe fi-2, fi-4 | Für Zeldina und Opa im Finale je zwei kurze eigene Zeilen oder eine Ersatzzeile. `P0_`-Zurufe auch im Finale sperren (Z. 241–244 gilt nur für Zwischenspiele). | bestätigt |
| R6-FI-19 | kosmetisch | Hinweise | Wohnzimmer und Dachboden; Hinweistexte `FI_HINT_PIX_0190`, `0120`–`0140` | Pfote im Wohnzimmer: „Die Luke geht gleich auf.“ F1a und F2 bleiben bis zum Abspann als offene Schritte stehen. F1c hat je Stufe einen festen Text, auch wenn Teile erledigt sind; als Pixel mit Zelle im Maul: „Wo ist es jetzt?“ | Verläufe fi-2, fi-4 | Im Wohnzimmer einen eigenen Hinweis („Sprich mit Oma“); F1a mit der Auflösung schließen; F1c nach Teilschritt wählen. | nein (Beleg des Teilprüfers) |
| R6-FI-20 | kosmetisch | Inventar, Text | Dachboden, Wohnzimmer; Z. 191 (`FI_WOHN_MAX_0130`) | Der Kochlöffel bleibt im Inventar, obwohl er laut Text am Boden klebt. Die Zündkapsel heißt bis zum Schluss „Goldene Fernbedienung“ und bleibt nach der roten Taste im Inventar; am „Leeren Platz auf dem Couchtisch“ sagt Max „jetzt liegt sie wieder da“, der Platz bleibt leer. | Verlauf fi-1, `wohn_ankunft.png` | Kochlöffel nach Schritt B und Fernbedienung nach der roten Taste entfernen; Fernbedienung im Wohnzimmer auf den Tisch legen oder die Zeile ändern. | nein (Beleg des Teilprüfers) |
| R6-FI-21 | kosmetisch | Bild gegen Text | Dachboden, Wohnzimmer; `FI_WOHN_NAR_0300`, `FI_WOHN_NAR_0250`, Übergabe | Der Erzähler beschreibt, was nicht zu sehen ist: „Dann steht er auf“ (Max steht die ganze Szene), „neben der Fernbedienung“ (liegt nicht da), Opa „schiebt die Zelle von der Werkbank hinein“ (er steht an der Luke). Pixel holt die Zelle, ohne die Werkbank zu verlassen. Riegel und Lampe der Luke sind schon vor „Ein eiserner Riegel fährt über die Bodenluke“ im Bild. | Fotobogen fi-4 (46 Bilder), Verlauf fi-1 | Max zu Beginn der Szene aufs Sofa setzen (in Foto 1 sitzt er dort) oder die Zeilen anpassen; Pixel zum Sessel laufen lassen; Riegel erst mit der Zeile einblenden. | nein (Beleg des Teilprüfers) |

## Größen und Einbau je Raum

Zahlen stehen in der Tabelle „Größen im Bild“ am Ende der Rohnotizen.

- **Dachboden bei Nacht: Größen stimmen, Aufstellung nicht.** Max (175), Zeldina (183), Roboter (183) und Opa (195, weiter vorn) passen zueinander und zum Raum: Die Maschine ist 1,2-mal so hoch wie Max, der Ohrensessel reicht Opa bis über die Hüfte, die Luke ist breiter als eine Figur. Füße stehen auf dem Boden, das warme Nachtlicht passt zu den Figuren. Schlecht ist, wo die Gäste erscheinen: vor dem Zapp-O-Mat, auf Max und auf Opas Wanderplatz (R6-FI-13), und Max' Sprung hinter das Gerät (R6-FI-24).
- **Treppenhaus: in Ordnung.** Max kommt oben mit Skala 0,85 an und ist unten bei 0,91, die Stufen passen dazu. Kein Fund.
- **Wohnzimmer: Größen der Figuren stimmen, der Raum ist zu voll.** Max 170, Oma 171, Mutter 176, Zeldina 177, Opa 181: als Familie glaubhaft, die Tischkante liegt auf Hüfthöhe, die Sofalehne auf Schulterhöhe. Mit fünf bis sechs Figuren auf 260 Pixeln Breite stehen sie ineinander (R6-FI-12). Die Türöffnung rechts ist hoch gegen Max (R6-FI-27). Toadis Bild sitzt falsch (R6-FI-09).
- **Supermarkt: Figuren klar zu groß.** Max ist höher als die Tür, durch die er gehen soll, Pixel so hoch wie ein Einkaufswagen (R6-FI-08). Das ist das letzte Bild des Spiels und der deutlichste Größenfehler im Finale.
- **Vergleich mit dem Prolog:** Dachboden, Treppenhaus und Wohnzimmer sind dieselben Raumdateien mit derselben Skala (`tools/layout/prolog.yaml`, `tiefe 0.85`), Max ist am Schluss so groß wie am Anfang. Nur gelesen, den Prolog habe ich nicht daneben gespielt.
- **Stil und Palette:** In dreifacher Vergrößerung nebeneinander angesehen (Dachboden, Wohnzimmer, Supermarkt): alle Figuren haben dieselbe dunkle Kontur, dieselbe Art Schattierung und dieselbe Pixeldichte; Mutter und Oma fallen gegen Max, Opa und Zeldina nicht ab. Die krumme Skala (0,85 bis 0,97) hinterlässt keine sichtbaren Treppen oder Löcher. Keine Nähte, keine Schein-Schrift (das Schild am Supermarkt zeigt nur ein Symbol). Die Abspann-Fotos im Einzelnen habe ich nicht nachgeprüft (Altfunde 57, 58, 183, 193, 474).

## Wirkung des Schlusses

Was erzählt wird, trägt: Opas Geständnis, Omas trockener Auftritt, der Kuchen, und dass Max am Ende von selbst zur Milch geht. So, wie es jetzt gespielt wird, kommt davon weniger an, als im Text steht. Nach der roten Taste schaut der Spieler sechs Minuten zu, klickt einmal auf Oma und schaut noch einmal gut drei Minuten zu. Im Wohnzimmer stehen die Figuren ineinander, Toadis Bild deckt seine eigene Pointe zu. Vor dem Supermarkt steht ein Max, der größer ist als die Tür; er sagt seinen schönsten Satz („Zum ersten Mal heute will niemand was von mir“), der Erzähler meldet „Max geht hinein“ und „Schwarzblende“, und im Bild passiert nichts davon. Die Fotos sind hübsch und laufen im richtigen Tempo, werden aber vorgelesen wie ein Drehbuch („Foto 1: … Unterschrift: …“). Beim Lied steht das Bild still, kein Text ist zu sehen, und nur wer zufällig klickt, kommt weiter. Pixels letzter Satz fällt dann wieder vor dem Laden, neben einem Max, der angeblich schon drin war, und eine Sekunde später ist das Fenster weg. Der letzte Eindruck ist deshalb nicht „er hat die Milch geholt“, sondern „das Spiel ist abgestürzt“. Mit dem Gang durch die Tür, einer echten Schwarzblende, sichtbarem Liedtext und einer Rückkehr ins Hauptmenü wäre es ein runder Schluss; das sind vier überschaubare Reparaturen (R6-FI-01, 06, 07, 08).

## Gut gelöst

- Das Rätsel verzeiht jede Reihenfolge. D vor B gibt den Teigschwall mit eigenem Text, nichts geht verloren.
- Jede Zeile der Fehlversuch-Tabelle kommt im Spiel, auch die mit Roboter und alle vier Tasten.
- Während der Übergabe führt jeder Klick zu zwei abwechselnden Drängelzeilen, die Pfote hat dafür einen eigenen Hinweis.
- Die Pfote hat für die Schritte 0 und A bis D je drei Stufen, die wirklich weiterhelfen (bis auf R6-FI-19).
- Drei Fassungen von Foto 4, jede mit passender Erzählzeile; Kekse mit und ohne ergeben beide einen runden Ablauf.
- Englisch: Menüs, Notizbuch und Einkaufsliste ohne Überlauf und ohne deutschen Rest (Ausnahme R6-FI-10).
- Alle Figurenzeilen des Finales haben eine Stimmdatei in beiden Sprachen (349 geprüfte IDs).
- Esc überspringt jede lange Szene sauber, der Zustand danach stimmt.
- Max steht vor dem Supermarkt aufrecht, das Schild hat sein Symbol: zwei alte Funde sind sichtbar erledigt.
- Die Abspann-Fotos laufen ohne Klick in gutem Tempo (55 s für fünf Fotos).

## Nicht geprüft

- Windows: R6-FI-01 ist dort nur aus dem Godot-Quelltext gelesen, nicht ausgeführt.
- Ton: nichts gehört (Läufe ohne Tonausgabe). Geprüft sind nur Dateien und Verdrahtung.
- Animationen in Spieltempo (Lauf, Gesten, Mundbewegung, Pixels Sturz vom Schrank) und die Frage, ob Animationen fehlen, über die genannten Stellen hinaus.
- Prolog-Vergleich im Spiel (nur Layout gelesen).
- Pfote: F1a Stufe 3, F1b mit Roboter, Hinweise zu F2 nicht abgerufen.
- Varianten (b) und (d, Foto 4a) nur über hergestellte Stände, nicht aus Welt 1 und 3 erspielt.
- Englisch: Menüs, Notizbuch, Abspann und Stichproben, nicht jede Zeile; Sprachwechsel über die Einstellungsdatei, nicht über das Optionsmenü.
- Speichern und Laden nicht in jeder einzelnen Zeile; Laden bei offenem Gesprächsmenü von Zeldina nur gelesen.
- Abspann-Fotos im Detail (Altfunde 57, 58, 183, 193, 474, 475) nicht nachgeprüft.
- Tastatur- und Controller-Bedienung, Vollbild, andere Fenstergrößen.

---
