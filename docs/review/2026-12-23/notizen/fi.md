# Notiz Prüfer `fi`: Finale und Abspann im laufenden Spiel

Stand `main` f5429588, Godot 4.7.2 unter Xvfb, Fernsteuerung mit echten Klicks (`/home/user/werkzeug/fs`), ohne Testmodus.
Läufe unter `/home/user/lauf/fi-<n>`, Belege unter `docs/review/2026-12-23/belege/fi/`.

**Abgeschlossen am 23. Dezember 2026.** Zwei Prüfläufe: fi-1 und fi-2 (erster Prüfer, abgebrochen), fi-3 und fi-4 (Fortsetzung). Kein Eingriff ins Spiel; hergestellte Stände sind als solche bezeichnet.

## Ergebnis

Das Finale ist auf dem geraden Weg in allen vier Varianten bis zum letzten Satz durchspielbar. Es gibt keine Sackgasse im Rätsel selbst: jede falsche Reihenfolge und jeder Fehlversuch der Tabelle hat eine eigene Zeile, als Pixel geht nichts kaputt. Die Schwächen liegen in drei Bereichen:

1. **Spielstände.** Ein Schnellspeichern (F6) während Omas Geschichte im Wohnzimmer ergibt einen Stand, aus dem das Spiel nicht mehr zu beenden ist (R6-FI-02, kritisch). Speichern oder Laden bei offenem Auswahlmenü vermischt Zustände (R6-FI-03, R6-FI-04). „Fortsetzen“ nach dem Geburtstag führt zurück auf einen halb leeren Dachboden (R6-FI-16).
2. **Schluss.** Nach dem letzten Satz und bei jedem „Hauptmenü“ beendet sich das Programm, statt ins Hauptmenü zu gehen (R6-FI-01). Ein Klick auf die Tür während der Erzählzeile startet den Abspann doppelt (R6-FI-05). Waldemars Liedzeilen sind unsichtbar (R6-FI-06), Max geht nicht in den Laden, es gibt keine Schwarzblende (R6-FI-07), im Englischen stehen deutsche Unterschriften auf den Fotos (R6-FI-10).
3. **Einbau der Figuren.** Vor dem Supermarkt sind Max und Pixel klar zu groß (R6-FI-08). Auf dem Dachboden und im Wohnzimmer stimmen die Größen, aber die Figuren stehen ineinander und vor dem Zapp-O-Mat (R6-FI-12, R6-FI-13).

Dazu kommen vier Strecken von 100 bis 362 Sekunden ohne Eingabe (R6-FI-11).

**Funde:** 1 kritisch, 15 wichtig, 11 kosmetisch.

**Durchspielbarkeit je Variante** (echte Klicks, ohne Testmodus):

| Variante | Ergebnis | Lauf |
| --- | --- | --- |
| (a) ohne Modell 08/15, Kekse im Inventar | bis zum letzten Satz durchgespielt; frisch von `welt4_ende` im Lesetempo noch einmal bis zum Abspann | fi-1, fi-4 |
| (b) mit Modell 08/15 | durchgespielt; Stand hergestellt (`W3_FREUND_0815` gesetzt, nicht erspielt) | fi-2 |
| (c) Kekse aus der Fundkiste, und ganz ohne Kekse | beide durchgespielt; mit Keksen vier Zeilen mehr in der Auflösung | fi-2, fi-3 |
| (d) Goblin-Foto | Foto 4 in allen drei Fassungen gesehen (4a hergestellter Stand), Bild und Erzählzeile passen | fi-1, fi-2, fi-3 |
| Reihenfolge | D vor A und B: Teigschwall, nichts verloren. D ohne A: geht. Jede Zeile der Fehlversuch-Tabelle kommt. | fi-2, fi-3 |
| als Pixel | alles Ersatzzeilen oder Max spricht; nichts auslösbar, was nicht soll | fi-2, fi-3 |

**Lade-Proben:**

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

## Tabelle der Funde

Zeilenangaben ohne Dateinamen meinen `game/skripte/finale.gd`. Belege liegen unter `docs/review/2026-12-23/belege/fi/`. „gesehen“ heißt im laufenden Spiel unter Linux, „gelesen“ nur im Code.

| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- |
| R6-FI-01 | wichtig | Absturz | Supermarkt (Abspann-Ende) und Pausemenü in jedem Raum; `game/skripte/spiel.gd:242` (Aufrufer `finale.gd:1317`, `pausemenue.gd:114`, `demo.gd:63`) | Nach dem letzten Satz und bei „Hauptmenü“ beendet sich das Programm und startet nicht neu: `Unknown display driver 'X11', aborting.` Der Neustart hängt `--display-driver` mit `DisplayServer.get_name()` an, das liefert „X11“, gültig ist „x11“. Gesehen unter Linux in jedem Lauf, auch ohne Fernsteuerung von Hand. Windows nur gelesen (Godot-Quelltext 4.7: „Windows“ gegen „windows“, Vergleich genau), dort ist dasselbe zu erwarten. Kein Fortschritt verloren. | `abspann_ende_neustart_scheitert.txt`; `godot.log` fi-1 Z. 302, 532, 566 | `DisplayServer.get_name().to_lower()` oder den Schalter weglassen. Test in `game/tests/menues.gd` Z. 164–174 um den Anzeigetreiber ergänzen. Auf dem Spiele-PC einmal von Hand „Hauptmenü“ drücken. |
| R6-FI-02 | **kritisch** | Spielstand, Sackgasse | Wohnzimmer; Z. 1063 und 1073, `game/skripte/spielstand.gd:60–68` | F6 während Omas Geschichte: Das Speichern wird in der Lücke vor der Szene der Mutter nachgeholt, `FI_MUTTER_DA` ist da schon gesetzt. Nach „Fortsetzen“ reagiert Oma nicht mehr, Opa und Mutter geben nur Ersatzzeilen; Supermarkt und Abspann sind nicht mehr erreichbar, auch nicht über eine zweite Auflösung. Rettung nur über einen älteren Autospeicher. Über Oma gesehen; der Weg über Opa nutzt denselben Code (gelesen). | `wohn_sackgasse_nach_f6_im_oma_gespraech.png`; Verlauf fi-3 `[37.7] ZUSTAND FI_MUTTER_DA` / `GESPEICHERT Platz 13` | Schalter erst am Ende der Szene setzen und die ganze Folge bis zum Raumwechsel als eine Sperre führen (`Spiel.in_szene`). Zur Reparatur vorhandener Stände: bei `FI_MUTTER_DA` ohne `FI_SUPERMARKT` die Szene beim Ansprechen von Oma nachholen. |
| R6-FI-03 | wichtig | Spielstand | Dachboden, Kanalwahl und Fragen der Auflösung; `spielstand.gd:60–68`, Z. 572–580, 957–997 | Bei offenem Auswahlmenü kann geladen werden. Das Menü bleibt über dem geladenen Stand offen, die alte Szene läuft darin weiter. Nachgestellt: Stand aus Stufe 1 geladen, danach Geständnis, Oma und Wohnzimmer, ohne dass das Rätsel gespielt wurde (offene Schritte F1, F2). Im Fall der Kanalwahl schreibt die alte Szene `FI_KANAELE` mit doppeltem Eintrag, und bei offenem Menü sind Klicks im Raum möglich. | `laden_bei_offenem_fragenmenue_raetsel_uebersprungen.png`, `laden_bei_offener_kanalwahl_menue_bleibt.png` | Offenes Auswahlmenü (`Spiel.auswahl`) in `beschaeftigt()` aufnehmen und Laden wie Speichern sperren, oder beim Laden Menü und laufende Regel abbrechen. |
| R6-FI-04 | wichtig | Spielstand | Dachboden, Fragen der Auflösung; Z. 957–997 | Speichern (F6 oder Pausemenü) bei offenem Fragenmenü. Nach dem Laden läuft die Auflösung nicht mehr an: Opas Geständnis und Omas Auftritt, also der Höhepunkt, fehlen. Max steht frei, die Luke ist ein normaler Ausgang, das Notizbuch zeigt weiter „Den Riegel der Luke aufbekommen“. Spiel bleibt beendbar. | `h_robo_laden_mitten_in_aufloesung_max_frei.png` | Wie R6-FI-03. Zusätzlich beim Betreten des Dachbodens mit gelöstem F1d und ohne `FI_WOHN_ANKUNFT` die Auflösung neu starten. |
| R6-FI-05 | wichtig | Ablauf | Supermarkt; Z. 1216–1219, 1285 | Klick auf die Tür, während die Erzählzeile „Die Tür gleitet auf. Max geht hinein.“ steht (rund 8,5 s): Der Abspann läuft doppelt, Texte liegen übereinander, Fotos fallen aus, der Autospeicher am Ende fehlt. Der Zeiger steht nach dem ersten Klick ohnehin auf der Tür, wer Text wegklickt, löst es aus. | `abspann_doppelt_texte_uebereinander.png`; Verlauf fi-4 `[22.9] SAGT FI_SUPM_MAX_0080` (zweites Mal) | Am Anfang von `benutzen_automatische_tuer` einen Schalter setzen und beim zweiten Aufruf sofort zurückkehren; `FI_SUPM_NAR_0090` in die `_szene` ziehen. |
| R6-FI-06 | wichtig | Abspann, Text | Abspann über Foto 5; Z. 1305–1309, 1222–1228, `klang_einsatz.gd:13` und `:83` | Die acht Liedblasen `FI_ABSP_WAL_0160` bis `0190_2` sind nicht zu sehen (das Foto liegt darüber), jede wartet auf einen Klick. Der Spieler sieht ein Standbild und weiß nicht, dass er klicken muss; ohne Klick geht es nicht weiter (45 s gewartet). Die Optionen versprechen, dass Liedtext immer erscheint. Das Lied selbst ist die Fassung aus dem Zauberwald mit anderem Text (bekannt, Altfund 346). | `abspann_foto5_liedzeile_unsichtbar.png` | Liedtext über der Foto-Ebene zeigen und im Takt von selbst weiterlaufen lassen. Eigenen Gesang für die Abspann-Zeilen erzeugen. |
| R6-FI-07 | wichtig | Abspann, Inszenierung | Supermarkt; Z. 1285, 1311–1317; `docs/raetsel/finale.md` Z. 37 | Der Erzähler sagt „Max geht hinein“ und „Schwarzblende“. Im Bild bleibt Max vor der Tür stehen, es wird nicht schwarz. Pixels letzter Satz („Er hat die Milch geholt.“) kommt vor dem Supermarkt, Max steht daneben, Porträts und Pfote sind eingeblendet. Laut Rätseldokument sollte der Satz auf dem Sofa fallen. Danach endet das Programm ohne Schlusstafel. | `abspann_schlusssatz_max_steht_noch_vor_der_tuer.png` | Max durch die Tür gehen lassen und ausblenden, Schwarzblende, Bedienelemente aus. Pixels Satz über Foto 5 (Pixel liegt dort auf dem Sofa) oder über Schwarz, danach eine kurze „Ende“-Tafel. |
| R6-FI-08 | wichtig | Größenverhältnis | Supermarkt; `tools/layout/finale.yaml:10 ff.` (keine `tiefe`) | Max misst 189 Pixel, die Türöffnung 130, ein Einkaufswagen rund 55. Max ist damit 1,45-mal so hoch wie die Tür, vor der er steht; sein Kopf ragt über den Türsturz. Pixel ist bis zu den Ohren rund 53 Pixel hoch (mit Schwanz 63), also so hoch wie ein Einkaufswagen. In den anderen Räumen des Finales liegt die Skala bei 0,85 bis 0,97, auf dem Dorfplatz bei 0,59. | `supermarkt_max_vor_tuer_groesse.png`, `supermarkt_max_und_pixel_zu_gross.png` | `tiefe` eintragen, sodass Max an der Tür (y 300) rund 100 bis 110 Pixel misst (Skala etwa 0,55 bis 0,6) und vorn am Gehweg höchstens 0,7. Danach im Raum mit Pixel ansehen. |
| R6-FI-09 | wichtig | Einbau, Text | Wohnzimmer; Z. 1183–1195, `FI_ABSP_NAR_0010` | Toadis Senderbild erscheint als etwa 250×190 Pixel großes Bild links über Opa und Zeldina, nicht auf dem Fernseher rechts, und verdeckt den Anfang seiner Zeile (zu lesen: „x, aber deine Milch ist in einem / deren Supermarkt.“). Der Erzähler sagt dazu „Max geht am Zapp-O-Mat vorbei“; der steht auf dem Dachboden, Max bewegt sich nicht. | `wohn_toadi_einblendung_verdeckt_text_und_figuren.png` | Bild auf den Fernseher legen oder mittig mit Text darunter. Erzählzeile auf den Fernseher im Wohnzimmer umschreiben. |
| R6-FI-10 | wichtig | Übersetzung | Abspann, Fotos 1 bis 5; `game/grafik/einblendungen/abspann_foto_*.png`, `tools/grafik_finale/abspann_fotos.py:111–121`, Z. 1228 | Im englischen Spiel stehen auf allen Fotos deutsche Unterschriften („Der Kuchen war keine Lüge.“ …), darüber zeigt der Erzähler „Caption: "The cake was not a lie."“. Die Unterschrift ist ins Bild gebrannt, eine englische Fassung gibt es nicht. Neu; Altfund 475 nennt nur die Silbenschilder in Foto 4a. | `abspann_en_deutsche_bildunterschriften.png` | Unterschrift als Text aus `texte.csv` über das Foto legen, oder je Foto eine `_en`-Datei erzeugen und nach Sprache laden. Dann kann „Unterschrift: …“ aus der Erzählzeile (R6-TX-02). |
| R6-FI-11 | wichtig | Timing | Dachboden und Wohnzimmer; Z. 475, 957–997, 1000, 1023–1100 | Strecken ohne Eingabe im Lesetempo: Heimkehr 100 s und nach einem Klick noch einmal 136 s; von der letzten Frage der Auflösung bis frei im Wohnzimmer 362 s (Geständnis 222, Oma 97, Ankunft 38); vom Klick auf Oma bis vor den Supermarkt 203 s. Von der letzten Frage bis zum Ende des Abspanns hat der Spieler in rund elf Minuten drei Eingaben. | Zeittabelle in den Rohnotizen (fi-4) | Das Geständnis in Fragen teilen, die der Spieler stellt, oder straffen; in der langen Strecke mindestens ein bis zwei Klicks mit Bedeutung (Luke öffnen, Kuchen anschneiden). |
| R6-FI-12 | wichtig | Einbau, Überlappung | Wohnzimmer; Z. 28 (`MUTTER_PLATZ` 399,307) | Die Mutter läuft zu ihrem Platz und steht dann in Max (426,306): Kopf an Kopf, Max halb verdeckt. Opa (187), Zeldina (240), Roboter (293), Oma (346) stehen im 53-Pixel-Raster ineinander; mit Roboter sind Kuchen und Tisch verdeckt. Opas Gesicht liegt hinter Zeldinas Kopf. | `wohn_mutter_steht_in_max.png`, `h_robo_wohn_vier_figuren_in_reihe.png`, `wohn_ankunft.png` | Max vor der Szene auf einen festen Platz führen (etwa x 480) oder den Platz der Mutter danach richten. Abstände auf rund 75 Pixel, Roboter an den Rand (neben den Schrank), Kuchen frei lassen. |
| R6-FI-13 | wichtig | Einbau, Überlappung | Dachboden; Z. 25, 715, 748; Opas Wanderplätze in `room_dachboden.gd` (`_opa_umhergehen`) | Zeldina erscheint bei (240,307) vor dem Zapp-O-Mat und verdeckt Bildschirm und Drehknopf, während der Spieler Kanäle wählt. Der Roboter erscheint bei (293,307) auf Max (283,300), Max ist fast ganz verdeckt. Nach Schritt A steht Zeldina (452,318) auf Opas Wanderplatz (459,322): Opa verdeckt sie und ist nicht anklickbar. | `dach_kanalwahl_zeldina_vor_bildschirm.png`, `h_robo_dach_roboter_auf_max.png`, `dach_nach_A_zeldina_in_opa.png` | Ankunftsplätze links und rechts neben den Zapp-O-Mat statt davor; Max vor der Kanalwahl auf einen festen Platz. Opas Wanderplatz bei der Luke sperren, solange Zeldina am Riegel steht. |
| R6-FI-14 | wichtig | Text, Zustand | Wohnzimmer und Dachboden; Z. 509–514, 241–244, `spiel.gd:1841` | Gespräche aus anderen Abschnitten laufen im Finale: Zeldina im Wohnzimmer öffnet ihr Welt-1-Gespräch („Was willst du mit dem Turm?“ `W1_LUFT_MAX_0730`, Schluss „Gehen wir.“). Opa auf dem Dachboden nach der Auflösung öffnet sein Prolog-Gespräch (`P0_DACH_MAX_1310`). Pixels Prolog-Zuruf `P0_DACH_PIX_1230` erscheint während der Tastenwahl. | Verläufe fi-2, fi-4 | Für Zeldina und Opa im Finale je zwei kurze eigene Zeilen oder eine Ersatzzeile. `P0_`-Zurufe auch im Finale sperren (Z. 241–244 gilt nur für Zwischenspiele). |
| R6-FI-15 | wichtig | Ablauf, Zustand | Wohnzimmer, Ausgang Treppenhaus; Z. 446, 519–521, 910–943 | Während des Geburtstags kann Max hinaus und auf den Dachboden. Dort stehen Opa, Zeldina und Pixel noch einmal, der Kuchen ist im Ofen, die Luke zu. Zündkapsel auf Empfänger und rote Taste: Die ganze Auflösung samt Omas Auftritt läuft ein zweites Mal. Keine Sackgasse. | `dach_waehrend_geburtstag_alle_doppelt.png` | Den Ausgang im Wohnzimmer mit einer Zeile sperren („Jetzt nicht, Oma schneidet an“), oder den Dachboden nach `FI_WOHN_ANKUNFT` leer zeigen und den Empfänger sperren. |
| R6-FI-16 | wichtig | Spielstand | Dachboden nach der Auflösung; Z. 995–996, 1196, `game/skripte/objekte/cq_raum.gd:318–322` | Der letzte Autospeicher vor dem Schluss liegt am Ende der Auflösung noch auf dem Dachboden; Wohnzimmer und Supermarkt speichern nicht. Wer dort beendet, landet mit „Fortsetzen“ auf dem Dachboden ohne Oma, mit zu gezeichneter Luke, Pfote „Die Luke geht gleich auf“, und muss hinunterlaufen und die 203 Sekunden im Wohnzimmer noch einmal sehen. | `dach_fortsetzen_nach_aufloesung_zeldina_hinter_opa.png`; Ladeseite fi-4 (Plätze 14 Dachboden, 15 Treppenhaus, 16 Wohnzimmer) | Autospeicher nach der Ankunftsszene im Wohnzimmer und beim Betreten des Supermarkts. |
| R6-FI-17 | kosmetisch | Bedienung | Dachboden; Z. 580, 910–943, 966 | Rechtsklick bei offenem Auswahlmenü wählt die erste Option: ersten Kanal, erste Frage. Im Tastenmenü drückt er die rote Taste und löst damit den letzten Schritt. | Verlauf fi-2 (`rklick 500 150` → `FI_RAET_OPA_0270`), fi-3 | Rechtsklick ohne Wirkung oder als „Zurück“; im Tastenmenü nie die rote Taste. |
| R6-FI-18 | kosmetisch | Spielstand | Wohnzimmer; `cq_raum.gd:318–322`, Z. 1000 | Der Autospeicher beim Betreten (nur über das Treppenhaus) wird vor `FI_WOHN_ANKUNFT` geschrieben. Nach dem Laden läuft die Ankunftsszene mit „Kuchen ohne Milch? Konrad.“ nicht an, der Auftrag für den Supermarkt fehlt dem Spieler. | Lauf fi-4 | Entfällt mit R6-FI-16, sonst Szene nach dem Laden nachholen. |
| R6-FI-19 | kosmetisch | Hinweise | Wohnzimmer und Dachboden; Hinweistexte `FI_HINT_PIX_0190`, `0120`–`0140` | Pfote im Wohnzimmer: „Die Luke geht gleich auf.“ F1a und F2 bleiben bis zum Abspann als offene Schritte stehen. F1c hat je Stufe einen festen Text, auch wenn Teile erledigt sind; als Pixel mit Zelle im Maul: „Wo ist es jetzt?“ | Verläufe fi-2, fi-4 | Im Wohnzimmer einen eigenen Hinweis („Sprich mit Oma“); F1a mit der Auflösung schließen; F1c nach Teilschritt wählen. |
| R6-FI-20 | kosmetisch | Inventar, Text | Dachboden, Wohnzimmer; Z. 191 (`FI_WOHN_MAX_0130`) | Der Kochlöffel bleibt im Inventar, obwohl er laut Text am Boden klebt. Die Zündkapsel heißt bis zum Schluss „Goldene Fernbedienung“ und bleibt nach der roten Taste im Inventar; am „Leeren Platz auf dem Couchtisch“ sagt Max „jetzt liegt sie wieder da“, der Platz bleibt leer. | Verlauf fi-1, `wohn_ankunft.png` | Kochlöffel nach Schritt B und Fernbedienung nach der roten Taste entfernen; Fernbedienung im Wohnzimmer auf den Tisch legen oder die Zeile ändern. |
| R6-FI-21 | kosmetisch | Bild gegen Text | Dachboden, Wohnzimmer; `FI_WOHN_NAR_0300`, `FI_WOHN_NAR_0250`, Übergabe | Der Erzähler beschreibt, was nicht zu sehen ist: „Dann steht er auf“ (Max steht die ganze Szene), „neben der Fernbedienung“ (liegt nicht da), Opa „schiebt die Zelle von der Werkbank hinein“ (er steht an der Luke). Pixel holt die Zelle, ohne die Werkbank zu verlassen. Riegel und Lampe der Luke sind schon vor „Ein eiserner Riegel fährt über die Bodenluke“ im Bild. | Fotobogen fi-4 (46 Bilder), Verlauf fi-1 | Max zu Beginn der Szene aufs Sofa setzen (in Foto 1 sitzt er dort) oder die Zeilen anpassen; Pixel zum Sessel laufen lassen; Riegel erst mit der Zeile einblenden. |
| R6-FI-22 | kosmetisch | Text, Klickflächen | Wohnzimmer | Ansehen von Opa, Oma, Pixel, Mutter, Roboter gibt allgemeine Ersatzzeilen (bei Oma „Mein Handy hätte das gewusst“). Schrank, Stehlampe, Zeitung tragen Prolog-Zeilen, der Hotspot „Zeitung“ liegt unter dem Kuchen. | Verläufe fi-1, fi-2 (`SYS_ERS_MAX_0070`, `0090`, `0170`, `0200`, `0240`, `0140`) | Je Figur eine Zeile für den Geburtstag; „Zeitung“ im Finale abschalten. |
| R6-FI-23 | kosmetisch | Bedienung | Dachboden, Zeldinas Gespräch | Nach Schritt A schiebt die lange Option `FI_RAET_MAX_0095` „Zurück“ aus dem sichtbaren Bereich (erst nach Rollen zu sehen, auch im Englischen). Die beiden Plauderfragen schließen das Menü jedes Mal und bleiben stehen. | `dach_zeldina_menue_zurueck_nicht_sichtbar.png` | Option mit `//` teilen oder kürzen; gestellte Fragen ausblenden und im Menü bleiben. |
| R6-FI-24 | kosmetisch | Einbau | Dachboden, Figurenwechsel | Beim Wechsel zu Pixel springt Max ohne Lauf vom Sessel (480,265) nach (245,252) hinter den Zapp-O-Mat und steht dort bis zur Hüfte verdeckt. | `dach_vor_wechsel_max_am_sessel.png`, `dach_wechsel_max_springt_hinter_fernseher.png` | Max stehen lassen, wo er ist, oder hinlaufen lassen; Warteplatz neben dem Gerät. |
| R6-FI-25 | kosmetisch | Bedienung | Abspann und Erzählzeilen | Über den Fotos steht der Wartezeiger (Sanduhr) mitten im Bild. Während Erzählzeilen bleibt der Raum anklickbar: Ein Klick zum Weiterschalten löste vor dem Supermarkt die Ersatzzeile `SYS_ERS_MAX_0170` aus (gleiche Ursache wie R6-FI-05). | `abspann_en_deutsche_bildunterschriften.png` | Zeiger im Abspann ausblenden; Klicks während Erzählzeilen nur zum Weiterschalten werten. |
| R6-FI-26 | kosmetisch | Spielstand | Hauptmenü nach dem Ende; Z. 1315–1316 | „Fortsetzen“ nach dem Abspann lädt den Autospeicher vom Ende: Max und Pixel stehen wieder vor der Tür, als wäre nichts gewesen, die Tür spielt den Abspann noch einmal. `FI_ENDE_GESEHEN` hat keine sichtbare Wirkung. | Lauf fi-1 | Nach dem Ende „Fortsetzen“ ausblenden oder einen Stand „Ende gesehen“ mit kurzem Hinweis zeigen. |
| R6-FI-27 | kosmetisch | Größenverhältnis | Wohnzimmer, Türöffnung rechts (auch Prolog); `tools/layout/prolog.yaml` (Wohnzimmer, `tiefe 0.85`) | Die Türöffnung zum Treppenhaus ist rund 258 Pixel hoch, Max darin 170. Die Tür ist damit gut 1,5-mal so hoch wie er, er wirkt beim Hereinkommen klein. Zu Möbeln und anderen Figuren passt seine Größe. | `wohn_ankunft.png`, `h_robo_wohn_vier_figuren_in_reihe.png` | Kein Umbau nötig; wenn der Raum ohnehin angefasst wird, Max' Platz an der Tür 20 Pixel weiter in den Raum legen. |

**Abgleich:** Gegen `docs/pruefpaket/ergebnisse-2026-12-11/3_alle_funde/ALLE_FUNDE.csv` und `docs/offene-punkte.md` geprüft. Schon bekannt und hier nur erwähnt: Abspann-Lied ohne eigenen Gesang (346), Silbenschilder in Foto 4a deutsch (475). Erledigt gesehen: Supermarkt-Schild mit Einkaufswagen-Symbol (66, 136), Max aufrecht vor dem Supermarkt (371, 374), „Servus“ im Englischen (131). Regiesprache der Erzählzeilen („Schnitt.“, „Foto 1: … Unterschrift: …“, „Der Spieler wählt.“, „Schwarzblende.“) steht als R6-TX-02 beim Prüfer `tx` und ist hier nicht noch einmal gezählt. Alle 27 Funde oben stehen in keiner der beiden Listen.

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

## Für andere Prüfer

- **Spielstand allgemein:** `Spielstand.beschaeftigt()` kennt weder offene Auswahlmenüs (`Spiel.auswahl`) noch die Lücke zwischen zwei Szenen derselben Regel. Jede Regel in den Welten, die einen Schalter setzt, dann wartet (`laufen_zu`, Raumwechsel) und danach die zugehörige Szene spielt, kann denselben Sackgassen-Stand wie R6-FI-02 ergeben. Ich habe es nur im Finale nachgestellt.
- **Erzählzeilen sperren Klicks im Raum nicht** (R6-FI-05, R6-FI-25). Überall, wo eine Regel mit einer einzelnen Erzählzeile beginnt oder endet, kann ein Klick dieselbe Regel noch einmal starten.
- **Rechtsklick im Auswahlmenü wählt die erste Option** (R6-FI-17): vermutlich in allen Auswahlmenüs des Spiels.
- **R6-FI-01** trifft „Hauptmenü“ im Pausemenü in jedem Raum und das Ende der Demo (`demo.gd:63`).
- **Prolog:** Türöffnung im Wohnzimmer (R6-FI-27) und Opas Wanderplätze auf dem Dachboden gelten dort genauso.
- **Ton:** Im Abspann läuft Waldemars Lied mit dem Text aus dem Zauberwald; bitte anhören, ob das neben den Fotos stört. Gehört habe ich nichts.
- **Texte (`tx`):** R6-TX-02 gilt auch im Englischen („The player chooses.“, „Caption: …“, „Fade to black.“).
- **Animationen:** Ich habe Standbilder im Abstand weniger Sekunden angesehen, keine Filme in Spieltempo. Aufgefallen ist, wo eine Bewegung fehlt: Max geht nicht in den Laden, Max sitzt nie und „steht auf“, Pixel holt die Zelle ohne Weg, Max springt beim Figurenwechsel (R6-FI-07, 21, 24). Ob Gesten und Sprechbewegungen der neuen Posen sauber laufen, ist von mir nicht geprüft.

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

# Rohnotizen

Die folgenden Abschnitte sind die Arbeitsnotizen in der Reihenfolge, in der sie entstanden sind (erster Prüflauf fi-1 und fi-2, dann die Fortsetzung fi-3 und fi-4). Wo eine frühe Beobachtung später berichtigt wurde, steht das dabei; maßgeblich ist die Tabelle oben.

## Läufe und Stände

| Lauf | Zweck | Stände |
| --- | --- | --- |
| fi-1 | gerader Weg ohne Modell 08/15, Kekse im Inventar (Startstand `welt4_ende`) | `fi_00_start` (Zappmanns Studio), `fi_01_uebergabe` (Opa hält die Hand auf) |

Hinweis zum Startstand: `welt4_ende` steht in **Zappmanns Studio** (Raum `zappmanns_studio`), nicht im Empfang.

## 1. Durchspielbarkeit (gerader Weg)

**Variante (a), ohne Modell 08/15, Kekse im Inventar: ja, bis ans Ende des Abspanns durchgespielt (Lauf fi-1, Tempo 4, ohne Nachschlagen in `finale.txt`).** Die Rückkehr ins Hauptmenü scheitert: Das Programm beendet sich und startet nicht neu (siehe R6-FI-01).

Weg: Fernbedienung in der Leiste zweimal anklicken → Heimkehr → Fernbedienung auf Opa → Luke ansehen, benutzen → Kanäle 3, 7, 42, 999 → Zeldina „Die Luke. Kriegst du die auf?“ (A) → Kochlöffel auf Ofentür (B) → Ohrensessel ansehen, benutzen, Porträt Pixel, Ohrensessel, Klick auf Max, Porträt Max, Zelle auf Fernbedienung (C) → Fernbedienung auf Empfänger, „Rote Taste“ (D) → vier Fragen → Wohnzimmer, alles ansehen, Oma ansprechen → Supermarkt, Tür benutzen → Abspann.

Kontrollpunkte (unter `/home/user/lauf/fi-1/staende/`): `fi_00_start`, `fi_01_uebergabe`, `fi_02_stufe1`, `fi_03_kanalwahl`, `fi_04_raetsel`, `fi_05_nach_A`, `fi_06_nach_B`, `fi_07_pixel_vor_sessel`, `fi_08_pixel_hat_zelle`, `fi_09_zelle_und_fb`, `fi_10_vor_D`, `fi_11_aufl_halb`, `fi_12_wohnzimmer`, `fi_13_dach_nach_aufl`, `fi_14_supermarkt`.

**Nach dem Abspann:**
- Der Abspann endet mit `Spiel.zum_hauptmenue()` (`spiel.gd` Z. 216–229): Programm beenden und mit `neustart_argumente()` neu starten. Diese hängen `--display-driver` mit `DisplayServer.get_name()` an. Unter Linux liefert das „X11“, gültig ist nur „x11“: `Unknown display driver 'X11', aborting.` Das Spiel ist danach zu. Beleg `belege/fi/abspann_ende_neustart_scheitert.txt`. Dasselbe über Pause → „Hauptmenü“ (zweimal wählen): Programm zu. Im Godot-Quelltext (4.5-stable, `display_server_windows.cpp` Z. 168 und 7353, `main.cpp` Z. 1198) heißt es unter Windows „Windows“ gegen „windows“ und der Vergleich ist genau: dort ist derselbe Abbruch zu erwarten (**nicht ausgeführt, nur gelesen**). Der Test `game/tests/menues.gd` Z. 164–174 prüft nur Grafik- und Audiotreiber, die CI läuft `--headless` (dort stimmt der Name).
- Neu gestartet (`fs start` ohne `frisch`): Hauptmenü bietet „1 Fortsetzen“, „2 Neues Spiel“, „3 Laden“, „4 Optionen“, „5 Errungenschaften“, „6 Beenden“. „Fortsetzen“ lädt den Autospeicher vom Ende des Abspanns (`FI_ENDE_GESEHEN` gesetzt): Max und Pixel stehen wieder vor dem Supermarkt, als wäre nichts gewesen; Tür benutzen spielt den Abspann erneut. Errungenschaft `WELT_GERETTET` wird geschrieben.
- Wird die Tür während der Schluss-Szene ein zweites Mal angeklickt (Weiterklicken von Text mit dem Zeiger auf der Tür), läuft die Szene doppelt: Texte liegen übereinander, Foto 2 fällt aus, und der Autospeicher am Ende wird nicht geschrieben („Fortsetzen“ lud dann den Stand von vor der Tür). Siehe Fund.

## Rohbeobachtungen (noch nicht als Fund ausformuliert)

- Auslöser des Finales: Goldene Fernbedienung in der Leiste zweimal anklicken (oder auf Max). Auf die Monitorwand: Ersatzzeile `SYS_ERS_MAX_0180`. Max sagt `W4_STUD_MAX_0460` „… Ich drück sie auch nicht. Noch nicht.“ und unmittelbar danach beginnt die Heimreise.
- Zwischen `W4_STUD_MAX_0460` und Raumwechsel meldet das Spiel `frei`; Kuh des Werbeblocks ist zu sehen (Foto 002), obwohl das Skript „kein Werbeblock“ sagt. In Tempo 1 nachmessen.
- Opa geht während der Übergabe und in Stufe 1 gemächlich umher (`room_dachboden.gd` `_opa_umhergehen`, Plätze (460,322), (520,332), (325,332)); er „hält die Hand auf“ und steht dann vor Ohrensessel/auf der Luke. Übergabe-Szene spielte mit Opa an der Luke, Erzähler: „schiebt die Zelle von der Werkbank hinein“.
- Luke mit Riegel und Lampe ist schon vor „Ein eiserner Riegel fährt über die Bodenluke“ im Bild (Foto 004 gegen 006 gleich).
- Autospeichern: bei `FI_UEBERGABE_OFFEN` und nach der Heimkehr; jedes Mal neuer Platz (14, 15, 16)?
- Max trägt das ganze Inventar aus Welt 4 ins Finale (22 Gegenstände, Tasten, Bettlaken, Archivband …).
- Nach Schritt A steht Zeldina bei (452,318), Opas Wanderplatz ist (460,322): beide ineinander (Beleg `dach_nach_A_zeldina_in_opa.png`); Opa ist dann nicht anklickbar (0 von 36).
- Figurenwechsel zu Pixel: Max springt von (480,265) am Sessel nach (245,252) hinter den Zapp-O-Mat (Belege `dach_vor_wechsel_max_am_sessel.png`, `dach_wechsel_max_springt_hinter_fernseher.png`).
- Pixel holt die Zelle, ohne die Werkbank zu verlassen (Pixel bleibt bei (175,195), Sessel bei x 486).
- Pfote als Pixel mit Zelle im Maul: F1c Stufe 1 „Wo ist es jetzt?“ (passt nicht).
- Kochlöffel bleibt nach Schritt B im Inventar (auch im Wohnzimmer noch), obwohl er „klemmt und klebt“ und in der Auflösung „am Boden kleben bleibt“.
- Gegenstand heißt bis zum Schluss „Goldene Fernbedienung“ (nie „Zündkapsel“), bleibt nach der roten Taste im Inventar; im Wohnzimmer sagt Max am „Leeren Platz auf dem Couchtisch“: „jetzt liegt sie wieder da“ (`FI_WOHN_MAX_0130`).
- Tastenwahl ist ein Textmenü (Lauter, Programm, Stumm, Rote Taste), keine Nahansicht; Erzählzeile `FI_RAET_NAR_0260` endet mit „Der Spieler wählt.“ „Nicht die rote Taste!“ kommt erst nach dem Klick, nicht beim Überfahren.
- Prolog-Zuruf `P0_DACH_PIX_1230` („… vorbildlich liegen geblieben,“) erscheint im Finale während der Tastenwahl (Foto 020). `finale.gd` Z. 241–244 sperrt P0-Zurufe nur in den Zwischenspielen.
- Pfote im Wohnzimmer: `FI_HINT_PIX_0190` „Die Luke geht gleich auf.“
- Wohnzimmer: Ansehen von Opa, Oma, Pixel gibt Ersatzzeilen (`SYS_ERS_MAX_0070`, `_0090`, `_0170`); Schrank, Stehlampe, Zeitung mit Prolog-Zeilen; Hotspot „Zeitung“ liegt unter dem Kuchen.
- **Ausgang Treppenhaus im Wohnzimmer ist offen.** Max kann während des Geburtstags ins Treppenhaus und auf den Dachboden: dort stehen Opa, Zeldina, Pixel noch einmal, Kuchen im Ofen, Luke zu (Beleg `dach_waehrend_geburtstag_alle_doppelt.png`). Zündkapsel auf Empfänger, rote Taste: die ganze Auflösung läuft ein zweites Mal samt Omas Auftritt, danach wieder Wohnzimmer. Keine Sackgasse.
- Zeldinas Menü nach A: lange Option `FI_RAET_MAX_0095` schiebt „Zurück“ aus dem sichtbaren Bereich („erst nach Rollen sichtbar“).
- Autospeichern: Übergabe, Ende Heimkehr, Ende Hilferuf, Ende Auflösung (vor dem Wechsel ins Wohnzimmer), bei jedem Raumwechsel.

### Nachtrag Lauf fi-2 (hergestellter Stand `h_robo`: `W3_FREUND_0815` gesetzt, nicht erspielt)

- Variante (b) durchgespielt bis Abspann-Ende: Kanal 42 (`FI_RUF_HAU_0170/0180/0190`), Roboter erscheint bei (293,307) auf Max (283,300) (Beleg `h_robo_dach_roboter_auf_max.png`), Kochlöffel auf Ofentür vor B = `FI_HINT_PIX_0080`, B über `FI_RAET_MAX_0110`/`HAU_0120`/`PIX_0130`, Kochlöffel danach `FI_RAET_MAX_0160`, Wohnzimmer `FI_WOHN_MAX_0150/0155`, `FI_WOHN_HAU_0390`, Abspann-Foto 4 = `4b_0815` (Erzählzeile `FI_ABSP_NAR_0140`).
- **Rechtsklick im Tastenmenü drückt die rote Taste** (`rklick 500 150` → `FI_RAET_OPA_0270`, `FI_RAET_MAX_0280`, F1d gelöst). `finale.gd` Z. 910–943: Rückgabe -1 fällt in den Zweig der roten Taste. In der Kanalwahl wählt Rechtsklick den ersten Kanal (Z. 572 ff. `if wahl < 0: wahl = 0`), in der Auflösung die erste Frage.
- **Speichern mitten in der Auflösung** (Pausemenü, Platz 1, während die drei Fragen offen sind), beenden, neu starten, „Laden“: Die Auflösung läuft nicht wieder an. Max steht frei auf dem Dachboden, Pfote zeigt F1a, Luke ist normaler Ausgang, Wohnzimmer-Szene beginnt ohne Opas Geständnis und Omas Auftritt (Beleg `h_robo_laden_mitten_in_aufloesung_max_frei.png`). Notizbuch im Wohnzimmer zeigt dann weiter das Ziel „Den Riegel der Luke aufbekommen“. Spiel bleibt beendbar.
- Wohnzimmer mit Roboter: Opa (187), Zeldina (240), Roboter (293), Oma (346) stehen in einer Reihe im 53-px-Raster vor Sofa und Couchtisch, Roboter verdeckt Kuchen und Fotowand (Beleg `h_robo_wohn_vier_figuren_in_reihe.png`).
- Wohnzimmer: Zeldina ansprechen öffnet ihr Welt-1-Gespräch („Was willst du mit dem Turm?“ `W1_LUFT_MAX_0730` ff., „Gehen wir.“). Roboter ansprechen: `SYS_ERS_MAX_0140`. Oma ansehen: `SYS_ERS_MAX_0240` („Mein Handy hätte das gewusst“).
- Wohnzimmer zuerst Opa: `FI_WOHN_MAX_0200`/`OPA_0210`, dann läuft ohne weiteren Klick Omas erste Reihe (`0180`–`0430`), Mutter (`0220` mit „einen Roboter beim Spülen“), Schluss. Erzähler: „Pixel peilt vom Schrank aus das Sofa an“, „fällt vom Schrank“, „Max steht auf“: Pixel steht die ganze Zeit neben Max am Boden, Max steht.
- **Abspann, Waldemars Lied:** Die Fotos 1–5 laufen von selbst (Erzählzeilen schalten ohne Klick weiter, zusammen rund 55 s). Danach steht Foto 5, und die Liedzeilen `FI_ABSP_WAL_0160` bis `0190_2` (acht Blasen) sind nicht zu sehen; jede wartet auf einen Klick. 45 s ohne Klick: weiter `FI_ABSP_WAL_0160` (Beleg `abspann_foto5_liedzeile_unsichtbar.png`). Mit Klicks im Lesetempo: 32 s Standbild.
- Abspann gesamt in Tempo 1 mit Lesetempo: rund 114 s vom Klick auf die Tür bis zum Programmende.

## Fortsetzung (zweiter Prüflauf, Läufe fi-3 ff.)

### Zu R6-FI-01 (Rückkehr ins Hauptmenü beendet das Programm)

- Code: `game/skripte/spiel.gd` Z. 216–229 `zum_hauptmenue()` ruft `OS.set_restart_on_exit(true, neustart_argumente())` (Z. 228) und `get_tree().quit()` (Z. 229). `neustart_argumente()` Z. 236–254 hängt jeden Treiber an, der nicht schon in der Kommandozeile steht; Z. 242: `"--display-driver": DisplayServer.get_name()`. Zeile stammt aus Commit 19270494 (06.12.2026, PR 94 „R5-P-07“). Aufrufer: `finale.gd` Z. 1317 (Ende des Abspanns), `pausemenue.gd` Z. 114 (Pause → „Hauptmenü“, zweiter Klick), `demo.gd` Z. 63 (Demo-Ende).
- **Unter Linux im Spiel gesehen:** `godot.log` von fi-1 (Z. 302, 532, 566) und fi-2 (Z. 534, 764, 994, 1224) nach jedem Abspann-Ende und jedem „Hauptmenü“: `Unknown display driver 'X11', aborting. / Valid options are 'x11', 'wayland' and 'headless'.` Danach läuft kein Godot mehr.
- **Liegt nicht an Fernsteuerung oder Xvfb:** Godot von Hand ohne Fernsteuerung gestartet: `godot --path game --rendering-driver opengl3 --audio-driver Dummy --display-driver X11` → sofort dieselbe Meldung, kein Fenster. Mit `--display-driver x11` startet das Spiel normal. Die Fernsteuerung übergibt selbst kein `--display-driver`; ein Spieler, der das Spiel per Doppelklick startet, auch nicht, also wird der Schalter in beiden Fällen angehängt (Z. 245–248). Es trifft jeden Linux-Spieler (X11 wie Wayland: `get_name()` „Wayland“ gegen Treiber „wayland“).
- **Für Windows nur gelesen (Godot-Quelltext 4.7-stable, nicht ausgeführt):** `platform/windows/display_server_windows.cpp` Z. 207–209 `DisplayServerWindows::get_name()` gibt `"Windows"` zurück; Z. 8292 `register_create_function("windows", …)` meldet den Treiber als `"windows"` an. `main/main.cpp` Z. 1282–1310: `--display-driver` wird mit `==` (Groß/Klein genau) gegen die angemeldeten Namen verglichen, sonst „Unknown display driver '%s', aborting.“ und Abbruch. Z. 5367–5370: der Neustart ruft `OS.create_instance(args)` mit genau diesen Argumenten. (Linux zum Vergleich: `display_server_x11.cpp` Z. 244–246 „X11“, Z. 7601 „x11“ – das ist der gesehene Fall.) Erwartung für den Windows-Export: Nach dem Abspann und bei Pause → „Hauptmenü“ schließt sich das Fenster und kommt nicht wieder; ohne Konsole sieht der Spieler keine Meldung.
- Folge für den Spieler: kein Fortschritt verloren (Autospeicher vom Abspann-Ende ist geschrieben, Errungenschaft auch), aber das Spiel „stürzt“ nach dem letzten Satz ab, und „Hauptmenü“ im Pausemenü ist ein zweiter „Beenden“-Knopf.
- Der Test `game/tests/menues.gd` Z. 164–174 prüft nur `--rendering-driver` und `--audio-driver`; die CI läuft `--headless` (Name „headless“ stimmt dort zufällig in beiden Schreibweisen).
- Vorschlag: `DisplayServer.get_name().to_lower()` reicht für X11, Wayland, Windows, macOS, headless (alle angemeldeten Namen sind klein geschrieben; iOS/Android/Web betrifft es nicht). Sicherer: `--display-driver` gar nicht anhängen (der Standardtreiber ist nach einem Neustart derselbe) oder nur, wenn der Name in der Liste gültiger Treiber steht. Test in `menues.gd` um den Anzeigetreiber ergänzen und den Neustart einmal am Windows-Export von Hand prüfen.

### Variante (c) Kekse und (d) Goblin-Foto (Läufe fi-2 `k_*`, fi-3)

- **Kekse in der Fundkiste** (Stand `h_kekse_kiste`, hergestellt): Fundkiste während der Übergabe = Drängelzeile (`FI_DACH_OPA_0102`), in Stufe 1 und im letzten Rätsel: Ansehen `FI_RIEG_MAX_0250`, zweites Ansehen `FI_RIEG_PIX_0255`, Benutzen `FI_RIEG_MAX_0260` + `FI_RIEG_PIX_0270`, Kekse im Inventar, `FI_R02_GELOEST`, `FI_KEKSE_DABEI`. Danach Ansehen `FI_RIEG_MAX_0285`, Benutzen Ersatzzeile. Als Pixel: Ersatzzeile. Während der Kanalwahl ist die Kiste nicht erreichbar (Menü offen); die „Hilferuf-Phase“ ist keine freie Phase.
- **Auflösung mit Keksen** (fi-1): `FI_AUFL_MAX_0510`, `NAR_0520`, `OMA_0530`, `PIX_0540`, `_2`, Tüte danach weg. **Ohne Kekse** (fi-2, `k_11…` → `k_12_wohn_ohne_kekse`): die vier Zeilen fehlen, sonst gleich; F2 bleibt bis zum Abspann als offener Schritt stehen (Pfote im Wohnzimmer „Offene Rätselschritte: F1a, F2“).
- **Abspann-Foto 4**, alle drei Fassungen im Spiel gesehen: Goblin-Weg A (Stand `h_supermarkt_goblin_a`, hergestellt) `FI_ABSP_NAR_0130`, Goblins mit Silbenschildern im Treppenhaus, Opa dirigiert (Beleg `abspann_goblin_a_bogen.png`); Weg B ohne Roboter `4b_pixel` mit `FI_ABSP_NAR_0145` (fi-1); Weg B mit Roboter `4b_0815` mit `FI_ABSP_NAR_0140` (fi-2). Bild und Erzählzeile passen jeweils zusammen.
- Abspann mit schnellem Klicker in Tempo 1: 69 s von der Tür bis zum Programmende (55 s davon die Fotos, die von selbst weiterlaufen).
- **Schlussbild:** `FI_SUPM_NAR_0090` sagt „Max geht hinein … Schwarzblende“. Im Bild bleibt Max vor der Tür stehen, es wird nicht schwarz, und nach dem Lied sprechen Pixel `FI_ABSP_PIX_0200`/`_2` wieder vor dem Supermarkt, Max steht daneben, Porträts und Pfote sind eingeblendet (Beleg `abspann_schlusssatz_max_steht_noch_vor_der_tuer.png`). `docs/raetsel/finale.md` Z. 37 nennt „Pixels letzter Satz auf dem Sofa“.
- Liedzeilen `FI_ABSP_WAL_0160`–`0190_2` nachgestellt: über Foto 5 ist kein Text zu sehen, jede der acht Blasen wartet auf einen Klick. Waldemar steht dafür unsichtbar im Raum Supermarkt bei (320,140).

### Sackgassen-Proben (fi-3)

- **Sackgassen-Spielstand im Wohnzimmer (R6-FI-02).** Stand `k_12_wohn_ohne_kekse`, Tempo 1. Oma anklicken, während `FI_WOHN_MAX_0180` steht `taste f6`, Text weiterklicken. Antwort des Spiels nach `FI_WOHN_OMA_0430`: `[37.7] ZUSTAND FI_MUTTER_DA = true` / `[37.7] GESPEICHERT Platz 13`. Das Schnellspeichern wird also in der Lücke zwischen Omas Geschichte und der Szene der Mutter nachgeholt, nachdem `finale.gd` Z. 1063 den Schalter gesetzt hat. Beenden, neu starten, „Fortsetzen“ lädt Platz 13: Wohnzimmer, Mutter steht an der Tür (600,305), Pixel liegt auf dem Schrank, Max ist frei. Oma anklicken: keine Reaktion. Opa: nur `FI_WOHN_MAX_0200`/`OPA_0210`. Mutter: Ersatzzeile `SYS_ERS_MAX_0200`, Ansehen `SYS_ERS_MAX_0020`. Pfote: F1a Stufe 2. Treppenhaus, Dachboden, Zündkapsel auf Empfänger, rote Taste: Auflösung läuft noch einmal, zurück im Wohnzimmer dasselbe Bild (Max landet auf der Mutter, beide (600,305)). Die Szene der Mutter und damit Supermarkt und Abspann sind von diesem Stand aus nicht mehr erreichbar. Rettung nur über einen älteren Stand („Laden“, Autospeicher vom Ende der Auflösung). Beleg `wohn_sackgasse_nach_f6_im_oma_gespraech.png`. Ursache: `Spielstand.beschaeftigt()` (`spielstand.gd` Z. 60–68) ist zwischen zwei `_szene`-Aufrufen derselben Regel falsch (hier während `m.laufen_zu`, Z. 1073), und `_mutter_kommt()` setzt `FI_MUTTER_DA` vor der Szene.
- Tastenmenü: „Programm“ `FI_RAET_NAR_0310`, `_2`, `PIX_0320`, `_2`; „Stumm“ `FI_RAET_NAR_0330`, `PIX_0340`; „Lauter“ `NAR_0290`, `OPA_0300` (fi-2). Jede Taste hat ihre Zeile.
- Rechtsklick bei offenem Fragenmenü der Auflösung auf eine freie Stelle (100,150): wählt die erste Frage (zweimal nachgestellt).

### Lauf fi-4 (frisch, von `welt4_ende` bis Supermarkt, Lesetempo): Zeiten, Fortsetzen, Pfote

Zeiten in Spielsekunden mit `textmodus lesen` (55 ms je Zeichen nach dem Tippen), also die Dauer für jemanden, der jede Zeile liest und sofort klickt. Tempo 4, Spielsekunden sind tempounabhängig.

| Abschnitt | von – bis | ohne Eingabe |
| --- | --- | --- |
| Heimkehr Teil 1 | Klick auf die Goldene Fernbedienung (`W4_STUD_MAX_0460`) bis Opa die Hand aufhält | **100 s** (davon 17 s im Studio vor dem Raumwechsel; fi-2 in Tempo 1: 94,5 s) |
| Heimkehr Teil 2 | Fernbedienung auf Opa bis Stufe 1 frei | **136 s** |
| Schritt 0 | Luke benutzen bis Kanalwahl | 42,5 s |
| Hilferuf | Kanal 3: 56,7 s; Kanal 7: 31,5 s; Kanal 42 ohne Roboter: 37,2 s; Kanal 999 mit Zeldinas Zusammenfassung: 45 s | je unter 60 s |
| Schritt A | Option „Die Luke“ bis frei | 68 s |
| Schritt D | rote Taste bis zur ersten Frage | 61,7 s |
| Auflösung | Antworten auf die drei Dinge: 6 s, 9,5 s, 11 s | kurz |
| Auflösung Rest | letzte Frage (Fernbedienung) bis frei im Wohnzimmer | **361,6 s** (Geständnis 222 s, Omas Auftritt 97 s, Ankunft im Wohnzimmer 38 s) |
| Wohnzimmer-Schluss | Klick auf Oma bis frei vor dem Supermarkt | **203 s** |
| Abspann | Tür bis Programmende | 114 s im Lesetempo, 69 s mit Sofortklick (55 s Fotos laufen von selbst) |

Vier Strecken liegen über 90 s. Zwischen Heimkehr Teil 1 und Teil 2 liegt ein einziger Klick; von der letzten Frage der Auflösung bis zum Abspann-Ende (rund 11 Minuten Lesetempo) hat der Spieler drei Eingaben (Oma oder Opa ansprechen, Tür, Liedzeilen klicken) plus die freie Phase im Wohnzimmer.

**Fortsetzen an den Autospeicher-Stellen:**
- Übergabe (Platz 14, `FI_UEBERGABE_OFFEN`): beenden, neu starten, „Fortsetzen“: Dachboden, Opa (199,300) hält die Hand auf, Pfote `FI_DACH_PIX_0106`, Übergabe geht. In Ordnung.
- Ende der Auflösung (`finale.gd` Z. 995, vor dem Wechsel ins Wohnzimmer): Im Wohnzimmer in der freien Phase beendet, „Fortsetzen“ lädt diesen Stand, weil der Wechsel ins Wohnzimmer selbst nicht speichert (Z. 996 `herkunft_raum = ""`). Max steht wieder auf dem Dachboden. Oma ist nicht da, die Luke ist zu gezeichnet, Opa (459,322) verdeckt Zeldina (452,318) bis auf den Kleidersaum (Beleg `dach_fortsetzen_nach_aufloesung_zeldina_hinter_opa.png`). Pfote: `FI_HINT_PIX_0190` „Die Luke geht gleich auf. Ich würde mich jetzt hinsetzen“. Luke ansehen: `FI_RIEG_MAX_0080` (Riegel, rote Lampe). Opa ansprechen öffnet sein **Prolog-Gespräch** (`P0_DACH_MAX_1310` „Was genau ist der Zapp-O-Mat?“, `P0_DACH_OPA_1320` „Zurück holt dich der Werbeblock“). Luke benutzen führt ins Treppenhaus, von dort ins Wohnzimmer, die Ankunftsszene läuft. Kein Hänger, aber der Spieler bekommt keinen Hinweis, dass er selbst hinuntergehen muss.
- Vor dem Supermarkt gibt es keinen Autospeicher (Z. 1196 `herkunft_raum = ""`, kein Aufruf in `nach_uebergang_supermarkt`). Wer dort beendet, landet mit „Fortsetzen“ beim letzten Stand davor: Dachboden nach der Auflösung, oder (wenn er durchs Treppenhaus gelaufen ist) Wohnzimmer beim Betreten. Ladeseite im Lauf: Platz 14 Dachboden, 15 Treppenhaus, 16 Wohnzimmer, kein Supermarkt. Der Wohnzimmer-Schluss (203 s) ist dann noch einmal fällig.
- Autospeicher „Wohnzimmer beim Betreten“ (Platz 16, nur wenn Max durchs Treppenhaus kommt) wird **vor** `FI_WOHN_ANKUNFT` geschrieben. Nach dem Laden läuft die Ankunftsszene (`FI_WOHN_NAR_0010` bis `PIX_0060`, darin „Kuchen ohne Milch? Konrad.“) nicht an; Max steht frei, Opa oder Oma ansprechen führt normal zum Schluss.
- F6 als Pixel mit Zelle im Maul, F9: Stand stimmt (`FI_ZELLE_IM_MAUL`), Klick auf Max gibt die Zelle. F6 speichert, F9 lädt; F5 tut nichts.

**Pfote:** F1 Stufe 1–3 (`FI_HINT_PIX_0010`, `0020`, `0030`, fi-2), Übergabe `FI_DACH_PIX_0106`, F1a Stufe 1–2 (`0040`, `0050`), F1b Stufe 1–3 ohne Roboter (`0070`, `0090`, `0110`), F1c Stufe 1–3 (`0120`, `0130`, `0140`), F1d Stufe 1–3 (`0150`, `0160`, `0170`). F1c hat je Stufe einen festen Text, auch wenn Teilschritte erledigt sind: mit Fernbedienung in der Tasche und Zelle bei Pixel sagt Stufe 3 weiter „Die Fernbedienung liegt unter dem Sessel, die Zelle ganz hinten“ (fi-4), Stufe 1 fragt „Wo ist es jetzt?“ (fi-2). Wer A auslässt, behält F1a bis zum Abspann als offenen Schritt: Pfote im Wohnzimmer `FI_HINT_PIX_0040`/`0050` („Hier gibt es eine Tür“). Sind alle Schritte gelöst, sagt die Pfote im Wohnzimmer, im Treppenhaus und auf dem Dachboden nach der Auflösung `FI_HINT_PIX_0190` „Die Luke geht gleich auf“.

**Wohnzimmer-Schluss, Bild für Bild (Bogen aus 46 Fotos):**
- Pixel liegt während der Szene der Mutter auf dem Schrank und fällt auf den Teppich: stimmt mit dem Erzähler überein. (Die Rohbeobachtung aus fi-2 „Pixel steht die ganze Zeit neben Max“ hat sich nicht bestätigt.) Max steht die ganze Szene, der Erzähler sagt „Dann steht er auf“ (`FI_WOHN_NAR_0300`).
- Die Mutter geht zu ihrem Platz und steht dann **in Max** (Max bei (426,306) nach dem Ansprechen von Oma): Kopf an Kopf, die Mutter verdeckt Max zur Hälfte, Oma steht direkt daneben (Beleg `wohn_mutter_steht_in_max.png`).
- **Toadi-Einblendung:** `FI_ABSP_NAR_0010` „Max geht am Zapp-O-Mat vorbei. Seine Hand findet den Drehknopf“. Im Wohnzimmer steht kein Zapp-O-Mat, Max bewegt sich nicht. Das Senderbild erscheint als etwa 250×190 Pixel großes Bild links im Raum über Opa und Zeldina, nicht auf dem Fernseher rechts, und verdeckt den Anfang von Toadis Zeile: zu lesen ist „x, aber deine Milch ist in einem / deren Supermarkt.“ (Beleg `wohn_toadi_einblendung_verdeckt_text_und_figuren.png`).
- Während Erzählzeilen ist der Raum anklickbar: Klicks zum Weiterschalten lösten vor dem Supermarkt zwischen `FI_SUPM_NAR_0050` und `_2` die Ersatzzeile `SYS_ERS_MAX_0170` aus.

**Zeldinas Menü:** „Was war das für ein Zauberstab?“ und „Hat sich der Turm gelohnt?“ bleiben nach dem Fragen stehen und schließen das Menü jedes Mal; „Kannst du die Ofentür aufhebeln?“ → `FI_RAET_ZEL_0400`, `FI_RAET_MAX_0390`. Nach A ist „Zurück“ erst nach Rollen zu sehen (Beleg `dach_zeldina_menue_zurueck_nicht_sichtbar.png`).

### Nachträge (fi-3, fi-4): doppelter Abspann, Laden bei offenem Menü, Esc, Englisch, Ton, Größen

**Doppelter Abspann, Ursache und Fenster (fi-4, Stand `n_supermarkt`, Tempo 1):**
- Klick auf die Tür während Max' eigener Zeilen `FI_SUPM_MAX_0080`/`_2`: schaltet nur den Text weiter.
- Klick auf die Tür, während die Erzählzeile `FI_SUPM_NAR_0090` („Die Tür gleitet auf. Max geht hinein.“) oder `_2` steht: `[22.9] SAGT FI_SUPM_MAX_0080` zum zweiten Mal, danach laufen zwei Abspänne nebeneinander (z. B. `FI_ABSP_NAR_0110_2` direkt nach dem zweiten `NAR_0090`), Texte liegen übereinander, Fotos fallen aus. Fenster rund 8,5 s. Klickfläche der Tür x 216–428, y 115–258, also die Bildmitte, auf der der Zeiger nach dem Klick auf die Tür ohnehin steht.
- Klick auf dieselbe Stelle während Foto 1: nichts (das Foto schluckt den Klick).
- Ursache gelesen: `finale.gd` Z. 1216–1219 `benutzen_automatische_tuer` hat keinen Schutz gegen einen zweiten Aufruf; `FI_SUPM_NAR_0090` läuft als einzelnes `_sag` (Z. 1285) außerhalb von `_szene`, und Erzählzeilen sperren Klicks im Raum nicht.

**Laden bei offenem Auswahlmenü (fi-4):**
- Fragenmenü der Auflösung offen (Stand mit gelöstem F1d), dann `stand holen k_02b_stufe1` (Stufe 1, nur `FI_HEIMKEHR`): Das Menü bleibt über dem geladenen Stand offen. Nach den Fragen läuft die alte Szene weiter: Geständnis, Oma, Raumwechsel ins Wohnzimmer. Dort gesetzt nur `FI_HEIMKEHR, FI_KEKSE_DABEI, FI_KUCHEN_AN, FI_WOHN_ANKUNFT`, offene Schritte F1 und F2, Pfote im Wohnzimmer `FI_HINT_PIX_0010`. Das ganze Rätsel ist übersprungen. Beleg `laden_bei_offenem_fragenmenue_raetsel_uebersprungen.png`.
- Fall des Vorgängers (Kanalwahl, fi-2): Menü bleibt, alte Szene schreibt `FI_KANAELE = ["3","7","999","42","42"]`; bei offenem Menü waren Klicks im Raum möglich (Kochlöffel auf Ofentür löste B). Beleg `laden_bei_offener_kanalwahl_menue_bleibt.png`.
- F6 bei offenem Fragenmenü speichert sofort (Platz 13) mit gelöstem F1d. Dieser Stand ist der Fall „Laden mitten in der Auflösung“: In einer neuen Sitzung läuft die Auflösung nicht an, Geständnis und Oma fehlen, die Luke ist normaler Ausgang, der Abspann bleibt erreichbar. Wer will, kann die Auflösung über Zündkapsel auf Empfänger und rote Taste noch einmal auslösen (zweimal gesehen).
- Gelesen: `Spielstand.beschaeftigt()` (`spielstand.gd` Z. 60–68) prüft `E.playing_queue`, `Spiel.in_szene`, `D.current_dialog`, aber nicht `Spiel.auswahl`. Zeldinas Gesprächsmenü ist ein Popochiu-Dialog und gilt damit als beschäftigt (nur gelesen).

**Esc:**
- In einer `_szene`: ein Esc überspringt den Rest. Auflösungs-Intro → Fragenmenü; Omas Geschichte, Szene der Mutter, Toadi-Szene: je ein Esc, am Ende frei vor dem Supermarkt mit `FI_SUPERMARKT`. Nach dem Überspringen der Szene der Mutter lag Pixel richtig auf dem Teppich (150,338). Zustand danach jeweils wie nach dem Durchklicken.
- Während einer einzelnen Zeile (`_sag`, z. B. `FI_RAET_OPA_0270`, `FI_SUPM_MAX_0080`): Esc öffnet das Pausemenü; F6 speichert dort sofort (bei `OPA_0270` Zustand vor F1d, harmlos).
- Während der Abspann-Fotos (fi-4, 14 s nach `FI_SUPM_NAR_0090`): ein Esc, vier Sekunden später läuft kein Godot mehr (Abspann übersprungen, danach der Neustart-Fehler aus R6-FI-01).

**Fehlversuch mit Roboter:** Roboter auf Luke (Stand `r_04_raetsel`) `FI_RAET_HAU_0410`; „Gelenke“ `FI_RUF_MAX_0360`/`HAU_0370`. EN von `HAU_0410` endet auf „Greetings.“ (Altfund 131 ist damit erledigt).

**Englisch (fi-4, `sprache="en"` in der `settings.cfg` des Laufs, danach zurückgestellt; das Aufklappmenü der Optionen kann die Fernsteuerung nicht bedienen):**
- Kanalwahl: „Channel 3 – Waffleton“, „Channel 7 – Antikodonien“, „Channel 42 – Neo-Neustadt 2099“, „Channel 999“. Die Weltnamen sind laut `docs/05-spielsysteme.md` Z. 79 so entschieden.
- Tastenmenü: „Volume up“, „Channel“, „Mute“, „Red button“. Vier Fragen, Zeldinas Menü („Back“ wie im Deutschen erst nach Rollen), Notizbuch (Goals „No outstanding goals at the moment.“, „Rules and password pieces“, „Pixel's shopping list“ mit fünf Zeilen, „Next year: sofa for two.“): kein Überlauf, kein deutscher Rest.
- `FI_RAET_NAR_0260` „The player chooses.“, `FI_SUPM_NAR_0090_2` „Fade to black.“, Fotos „Photo 1: … Caption: …“: Regiesprache wie im Deutschen (R6-TX-02).
- **Abspann-Fotos tragen deutsche Bildunterschriften** („Der Kuchen war keine Lüge.“, „Der Dachboden wäre frei.“, „Heureka. Schon wieder.“, „Hausmeister unter sich.“, „Er holt sie.“), während der Erzähler darüber „Caption: "The cake was not a lie."“ zeigt. Die Unterschrift ist ins Bild gebrannt (`tools/grafik_finale/abspann_fotos.py` Z. 111–121), es gibt nur `game/grafik/einblendungen/abspann_foto_{1,2,3,4a,4b_0815,4b_pixel,5,5_rosen}.png`, keine englische Fassung. Beleg `abspann_en_deutsche_bildunterschriften.png`.
- WLAN-Zettel: Im Finale gibt es keine `FI_`-Zeile mit „WLAN“ und keine Nahansicht; der Zettel kommt nur im Prolog vor (`P0_WOHN_OPA_0050`). Nichts zu prüfen.

**Ton (nur Dateien und Verdrahtung, nichts gehört; die Läufe hatten `--audio-driver Dummy`):**
- 423 im Finale gesprochene Zeilen-IDs aus den Verläufen fi-1 bis fi-4 gegen `game/audio/stimmen/de/` und `en/` geprüft. Alle Figurenzeilen (FI 291, P0 15, SYS 33, W1 6, W4 4) liegen in beiden Sprachen vor. Ohne Datei in beiden Sprachen: alle Erzählzeilen (`*_NAR_*`) und die acht Liedblasen `FI_ABSP_WAL_0160` bis `0190_2`, zusammen 73 IDs.
- Erzähler stumm ist Absicht (`docs/04-audio.md` Z. 38 „NAR bleibt stumm“). Kein Fund.
- Abspann-Musik: `game/audio/musik/abspann.ogg` (822 kB), verdrahtet in `klang_einsatz.gd` Z. 82 (`FI_ABSP_NAR_0100`). Titelthema ab `FI_SUPM_NAR_0090` (Z. 81, Kommentar „Schwarzblende“), Türgong Z. 25/26.
- Waldemars Lied: `game/audio/musik/lied_waldemar.ogg` (532 kB), Z. 83 (`FI_ABSP_WAL_0160`). Es ist dieselbe Datei wie im Zauberwald, also mit dem Wald-Text; die Abspann-Zeilen haben keinen eigenen Gesang (`docs/04-audio.md` Z. 59, Altfund 346). Der Spieler hört also ein Lied, dessen Text nicht zu den (unsichtbaren) Blasen passt.

**Größen im Bild (aus `objekte` und Fotos, Pixel im 640×360-Bild):**

| Raum | Skala | Max | andere Figuren | Vergleichsmaße im Hintergrund |
| --- | --- | --- | --- | --- |
| Dachboden | 0,85–0,97 (`prolog.yaml` `tiefe 0.85`) | 175 bei (283,300), Skala 0,92 | Zeldina 183, Roboter 183 (y 124–307), Opa 195 bei y 332 (Skala 0,97), Pixel auf der Werkbank (Klickfläche 34×69) | Maschine 150×205, Zapp-O-Mat 105×112, Ohrensessel 68×100, Luke 173×50, Kleiderschrank y 65–280 |
| Treppenhaus | 0,85–0,91 | 172 unten, kommt oben bei (440,150) mit 0,85 an | – | kein Fund |
| Wohnzimmer | 0,90 | 170 | Opa 181, Zeldina 177, Mutter 176 (y 129–305), Oma 171, Pixel (Klickfläche 36×73) | Sofa x 40–238, y 167–312; Fernseher mit Schrank 105×135; Türöffnung rechts y 42–300 (258) |
| Supermarkt | 1,00 (keine `tiefe` in `finale.yaml`) | 189 laut Klickfläche (y 131–320); an der Tür bei (320,300) im Bild gemessen y 113–300 = 187 | Pixel im Bild rund 53 hoch bis zu den Ohren, 63 mit Schwanz, 66 breit | Türöffnung y 128–255 (rund 130), Einkaufswagen rund 55, Fahrräder rund 65 |

Zum Vergleich: Dorfplatz Skala 0,59 (Max 113), Studio 0,75.
