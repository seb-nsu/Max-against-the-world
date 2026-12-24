# Notiz w4b: Welt 4, zweite Hälfte (Keller bis Zappmann, Welt-Ende)

Prüfer `w4b`, Review vom 23.12.2026, Stand `main` f5429588. Fundnummern `R6-W4-201` bis `R6-W4-230`.
Gespielt mit der Fernsteuerung (echte Klicks, ohne Testmodus), Läufe `/home/user/lauf/w4b-1` und `/home/user/lauf/w4b-2`.
Belege: `docs/review/2026-12-23/belege/w4b/` (26 Bilder, 5 MB). Wortlaut der Klickfolgen: `/home/user/lauf/w4b-2/verlauf.txt`.

**Stand der Notiz: abgeschlossen.** Was fehlt, steht unter „Nicht geprüft“.

## Kurzfassung

- **Durchspielbar:** ja. Vom Keller bis zur Ankunft auf dem Dachboden selbst gespielt, keine Sackgasse gefunden.
- **Kritisch:** kein Fund.
- **Wichtig:** 15 Funde. Schwerpunkte: Bedienflächen, die den nächsten Schritt verdecken (Genre-Tür ohne Ausstieg, Ketten auf der offenen Tür, Panels, Porträt in der Fabrik), die Pfote, die mitten in der Welt „Nichts mehr offen“ sagt, und Figurenplätze (Fledermann schwebt im Werbespot-Set, Max verdeckt Zappmann im Kampf, Max hinter der Wache).
- **Kosmetisch:** 15 Funde.
- Speichern und Laden mitten in den Ketten (Angebot, Kampf, Käsemann, Welt-Ende) hat nichts verloren.

## Läufe und Stände

| Lauf | Ausgang | Inhalt |
| --- | --- | --- |
| w4b-1 | `welt4_ende` (aus `klickwege/anfang/`) | Alle Räume im Endzustand, Welt-Ende, Dachboden |
| w4b-2 | frisches Profil; Klickweg `welt-4.txt` Zeilen 1–200 bis `w4_10_nach_R9` (die Stände der leitenden Sitzung lagen nicht vor) | Eigener Durchgang R6 bis Dachboden, alle Proben |

Kontrollpunkte in `/home/user/lauf/w4b-2/staende/`: `w4b_keller_vor_r6`, `w4b_12_nach_R6`, `w4b_halle_vor_r7`, `w4b_nach_r7`, `w4b_kap_nach_r10b`, `w4b_fab_vor_r10c`, `w4b_werb_vor_r11b`, `w4b_werb_vor_r11c`, `w4b_werb_vor_r11d`, `w4b_nach_r11`, `w4b_empf_vor_r12b`, `w4b_empf_mit_band`, `w4b_empf_nach_r12`, `w4b_stud_ankunft`, `w4b_angebot`, `w4b_kampf1` bis `w4b_kampf5`, `w4b_nach_r13`. Dazu die selbst erzeugten `w4_00_anfang` bis `w4_10_nach_R9`.

## Durchspielbarkeit

Ab `w4_10_nach_R9` (Adapter gewonnen) wie ein Spieler gelöst, ohne den Klickweg: R6 (Genre-Tür, Klick auf Küchentür, Klick auf Kellertür), Taste Stumm, R7 (alle sechs Nachrichten), R8 (Notizbuch, Knopf „Zeigen“, auf den Agenten), R10a (verwandelt sich beim Betreten von Kapitolis von selbst), R10b (Fledermann, Laken, Laken auf Pixels Feld), R10c (Bild 3 nach den drei falschen), R11b (Stumm auf Werbepause), R11c (Stinkbombe), R11d (Panels, erst falsch, dann richtig), Taste Sendersuchlauf, R12a (Sendersuchlauf), R12b (Untertitel, Kellerarchiv, Code, Pause), R13 (Zusage, Rückfrage, Absage, fünf Stufen), Goldene Fernbedienung, Ankunftsszene Dachboden bis `FI_UEBERGABE_OFFEN` und Autospeicher.

Nachgeschlagen habe ich zweimal: in `docs/raetsel/welt-4.md`, dass Kapitolis über „Umschalten“ erreichbar ist (die Programmzeitschrift führt ihn nicht), und die Hinweisdaten, um die Pfote zu vergleichen. Beides ist kein Festhängen im Rätsel.

**W4-K1 vom 5.12. (Notizbuch nicht in die Hand nehmbar):** behoben. Notizbuch öffnen, „Zeigen“, Agent anklicken löst R8 (`W4_HALL_MAX_0420` bis `0460`). Der Weg über die Sonnenbrille geht ebenfalls (`W4_HALL_AGE_0470`), auch vor R7.

## Funde

Priorität: kritisch = nicht beendbar oder Fortschritt verloren; wichtig = fällt jedem Spieler auf oder stört deutlich; kosmetisch = Rest.

### Wichtig

| ID | Raum | Kategorie | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| R6-W4-201 | spukhaus_keller, Bild-in-Bild der Genre-Tür (R6) | Bedienung | **Aus der Bild-in-Bild-Szene kommt man nur durch Lösen heraus.** Esc, Rechtsklick, Klicks neben die Tür, Pfote, F5 und F9 tun nichts; das Pausemenü öffnet sich nicht, also auch kein Speichern, kein Hauptmenü. Im Bild steht kein Knopf, kein Text, keine Pfote. Wer nicht darauf kommt, die Küchentür nach rechts zu schieben, sitzt fest und muss das Programm schließen. | `genre_tuer_ohne_ausstieg.png`; `verlauf.txt` Block „ueberlagerung:genre_tuer“ (rklick 320 200, klick 500 300, taste esc, pfote: Lage unverändert) | Knopf „Zurück“ und Esc wie im Panel-Bildschirm; Pfote in der Szene zulassen (R6 Stufe 3 passt wörtlich); eine Zeile „Tür anklicken, dann drüben ablegen“. |
| R6-W4-202 | spukhaus_keller nach R6; `tools/layout/welt-4.yaml` Z. 256 | Klickflächen | **Der Hotspot „Ketten“ liegt auf der offenen Tür zur Halle.** Fläche 25–100 × 135–205, der Ausgang ist 25–105 × 30–210. Ein Klick auf die untere Türhälfte sagt „Die Ketten gehen nicht ab …“ (`W4_KELL_MAX_0200`), obwohl die Tür offen und ohne Ketten gemalt ist. Der Ausgang gewinnt nur an 16 von 36 Probestellen. | `keller_tuer_offen_ketten_hotspot.png`, `keller_nach_r6_hotspots_shift.png` | Hotspot „Ketten“ nach R6 ausblenden (wie „Geister“ in `_figuren_anwenden`). |
| R6-W4-203 | spukhaus_keller nach R6; `welt-4.yaml` Z. 259; `W4_KELL_VAT_0330`, `W4_HINT_PIX_0400` | Rätsel, Fairness | **Die Taste Stumm ist kaum zu finden und wird nicht angekündigt.** Sie ist ein dunkler Punkt von 10 × 10 px auf dunklem Boden. Die Szene nach der Genre-Tür endet mit „Ich warte hier, bis jemand lacht.“; keine Zeile sagt, dass die Geister etwas verlieren. Wer den Keller ohne sie verlässt, hört von der Pfote in allen drei Stufen „Drück Stumm auf den Countdown“ (`0400`, `0410`, `0640`), nie, wo die Taste liegt. | `keller_taste_stumm_10px.png` | Eine Erzählerzeile am Szenenende („Etwas klimpert auf den Boden.“), Prop größer und heller, und die Pfote auf die liegende Taste zeigen lassen, solange sie fehlt (laut `hinweise/welt-4.json` hängt R11b an `taste_stumm`; im Spiel kamen die drei Stufen trotzdem ohne die Taste). |
| R6-W4-204 | ganze Welt; `game/skripte/zustand.gd` Z. 174 (`if not war_in(r.raum)`) | Hinweise | **Die Pfote sagt „Nichts mehr offen“, solange der Raum des nächsten Schritts nie betreten wurde.** Gesehen: nach R5 auf dem Friedhof und im Keller (R6, R9, R10, R11 offen; die Brückenzeile `W4_HINT_PIX_0920` kam nicht, Prüfpaket Nr. 79 **weiterhin offen**); nach R9 im Glücksrad; nach R10b in Kapitolis und im Werbespot-Set (Fabrik nie betreten, also R10c gesperrt, die Pfote schickt zum Countdown oder schweigt); nach R11 mit der Taste Sendersuchlauf in der Hand; nach R12 vor dem Aufzug; nach R13. **Die Hinweise zu R12a (`0460`, `0670`, `0680`) können nie erscheinen:** R12a gilt erst als offen, wenn der Empfang betreten ist, und das Betreten löst R12a. `W4_HINT_PIX_9990` sagt nur „Fernbedienungen sind zum Zappen da“. | `verlauf.txt`: „HINWEIS Schritt , Stufe 0“ an den genannten Stellen | Die Raum-Sperre für Schritte aufheben, deren Raum über Umschalten, Zeitschrift oder Sendersuchlauf erreichbar ist (R10b, R10c, R12a), oder je einen Brückenhinweis („Wilma sprach von einer Fabrik“, „Du hast eine neue Taste“). |
| R6-W4-205 | spukhaus_halle; `zustand.gd` Z. 181–186, `hinweise/welt-4.json` R8 (`offen_wenn_eins_von: R7, sonnenbrille`) | Hinweise | **Nach R8 über die Sonnenbrille verschwindet R7 aus Pfote und Notizbuch, obwohl R7 Pflicht bleibt.** Mit Stand `w4b_halle_vor_r7`: Sonnenbrille auf den Agenten, danach nennt das Spiel als offen nur noch R11b; im Notizbuch fehlt „Mit Opa über die Lichterkette reden“. R7 braucht man aber für Archivband, Aufzug und R13. Auffangen tut es nur Pixels Zeile am Zahlenfeld (`W4_EMPF_PIX_0350`, nur gelesen, `welt_4.gd` Z. 2392). | `verlauf.txt` (Offene Rätselschritte vor und nach `W4_HALL_AGE_0470`) | R7 von der Regel „anderer Weg gelöst“ ausnehmen. |
| R6-W4-206 | werbespot_set; `welt-4.yaml` Z. 406; `W4_WERB_MAX_0040`, `W4_WERB_NAR_0100_2`, `W4_HINT_PIX_0410`, `0640` | Grafik, Rätsel | **Den Countdown gibt es im Bild nicht.** Der Hotspot „Autoplay-Countdown“ liegt oben rechts über Palme und dunkler Wand; dort ist weder Zahl noch Ring. Texte und Pfote sagen „Drück Stumm auf den Countdown“, „Der Ring verliert seine Farbe, die Zahl bleibt bei 2 stehen“, „Wenn die Zahl grau wird“. Dazu: Max sagt „Ich kann mich nicht bewegen“ und nach Stumm „ich kann mich wieder bewegen“, läuft aber vorher frei durch das ganze Set. | `werbespot_kein_countdown_zu_sehen.png` | Countdown-Ring als Ambiente-Bild mit zwei Zuständen einbauen; solange R11b offen ist, Laufklicks mit einer Zeile abfangen oder die Zeilen ändern. |
| R6-W4-207 | werbespot_set; `welt_4.gd` Z. 611–660 (`_figuren_anwenden`), `welt-4.yaml` Z. 388–392 | Positionierung | **Fledermann steht aufrecht mitten in der Luft vor der Regenbogenwand.** Die drei Helden stehen im Werbespot-Set auf ihren Kapitolis-Plätzen (170,320), (354,160), (470,320) statt auf den Plätzen des Layouts (Fledermann laut Layout [920,330]). Fledermann hat hier das Standbild, die Füße bei y 160, der Kopf unter der Inventarleiste. So in zwei Zuständen gesehen (vor R11b, nach R11). | `werbespot_fledermann_schwebt.png`, `werbespot_fledermann_schwebt_nach_r11.png` | Marker des Raums auch anwenden, wenn die Figur schon einen Platz aus einem anderen Raum trägt. |
| R6-W4-208 | werbespot_set, R11d; `welt-4.yaml` Z. 395–399 | Klickflächen | **Der Sortierbildschirm öffnet sich nur über einen 2 bis 4 px breiten Rand.** Die vier Einzel-Hotspots „Panel …“ decken „Comic-Panels“ fast ganz zu (7 von 36 Probestellen). Ein Linksklick auf ein Panel gibt eine Ersatzzeile („Das lade ich lieber nicht herunter.“, `SYS_ERS_MAX_0100`), obwohl Wilma gerade sagt „Da liegen die Panels. Wer sie richtig legt …“. Keine Pfotenstufe sagt, wo man klickt. | `verlauf.txt` („gewinnt an 7 von 36 Probestellen“, `klick @panel_explosion`) | Linksklick auf jedes Panel öffnet den Bildschirm; Ansehen bleibt die Einzelzeile. |
| R6-W4-209 | fondue_fabrik; `welt-4.yaml` Z. 358 | Klickflächen | **Der unsichtbare Hotspot „Einzelbild 1“ (4–30 × 20–46) liegt über Max' Porträt.** Ist Pixel die Spielfigur, trifft ein Klick mitten auf Max' Porträt den Hotspot: Pixel läuft an den linken Rand und sagt eine Ersatzzeile, die Figur wechselt nicht. Nur der rechte und untere Rand des Porträts schaltet um. Mit dem Zeiger darüber steht „Einzelbild 1“ unter dem Porträt. | `fabrik_portraet_von_einzelbild1_ueberdeckt.png` | Die vier Einzelbild-Hotspots entfernen oder aus der Kopfleiste herausnehmen (siehe auch 225, 227). |
| R6-W4-210 | kapitolis, R10b; `W4_HINT_PIX_0590` | Rätsel, Fairness | **Bettlaken auf die Katze im Raum gibt eine Ersatzzeile.** Die Pfote sagt „Hol dir … das Bettlaken und zieh mich drauf“. Laken in der Hand, Klick auf Pixel im Raum: „Das wäre eine Folge, die sich niemand zweimal anguckt.“ (`SYS_ERS_MAX_0220`). Es geht nur über Pixels Feld in der Leiste. | `verlauf.txt` (`klick inv:bettlaken`, `klick @pixel`) | Dieselbe Regel für die Figur Pixel im Raum. |
| R6-W4-211 | empfang; `W4_EMPF_MAX_0090`, `W4_EMPF_MAX_0190`, `W4_EMPF_NAR_0200`, `W4_HINT_PIX_0470_2`, `0480_2`, `0690` | Text gegen Bild | **Im Bild steht ein Sicherheitsmann, alle Texte sprechen von zweien.** „Wer sind die zwei Herren?“, „Zwei Schränke mit Ohrstöpseln“, „Beide Sicherheitsleute frieren mitten im Schritt ein. Max geht zwischen ihnen hindurch.“ Bei Pause bewegt sich nichts, Max bleibt bei (923,306) stehen. | `empfang_vor_r12_ein_sicherheitsmann.png` | Zweite Wache aufstellen (der Grafikplan sagt „zweimal verwenden“) oder die sieben Zeilen auf Einzahl stellen. |
| R6-W4-212 | empfang; `welt-4.yaml` (Ausgang Studio gehe [860,300], Sicherheitsmann [860,306]) | Positionierung, Rückmeldung | **Max verschwindet hinter der Wache, und der Aufzug antwortet mit Ersatzzeilen.** Aus dem Studio zurück steht Max bei (860,300) vollständig hinter dem Sicherheitsmann. Vor R12 läuft Max beim Klick auf die Aufzugtür an dieselbe Stelle und sagt eine Ersatzzeile (`SYS_ERS_MAX_0220`, nach dem Code `0070`). Pause auf die Wache vor dem Code: „Nicht mal mit Cheatcode.“ (`SYS_ERS_MAX_0160`), obwohl die Pfote Stufe 1 genau das nahelegt („Die Wachen stehen im Weg. Du hast eine Taste, die Dinge anhält.“). | `empfang_max_hinter_wache_verdeckt.png` | Gehpunkt neben die Wache; eigene Zeilen für Aufzug („Da steht einer davor.“) und für Pause vor dem Code. |
| R6-W4-213 | zappmanns_studio, R13 ab Stufe 2; `welt_4.gd` Z. 305, 812 | Positionierung | **Im Kampf verdeckt Max den sitzenden Zappmann.** Ab dem Archivband sitzt Zappmann bei (365,288) auf dem Sofa. Jeder Klick auf ihn schickt Max nach (365,294), also genau davor; der Wettkandidat bei (290,280) überlappt von links. Drei Figuren auf 90 px, vom Gegner sieht man im entscheidenden Moment („Und jetzt sitze ich hier allein.“) fast nichts. Nach dem Sieg bleibt es so (Prüfpaket Nr. 39 **weiterhin offen**). | `studio_kampf_max_verdeckt_sitzenden_zappmann.png`, `studio_max_steht_auf_zappmann.png` | Gehpunkt für Zappmann im Sitzen rechts neben das Sofa (etwa 440,306); Wettkandidat an die linke Sofakante. |
| R6-W4-214 | zappmanns_studio nach R13; `welt_4.gd` Z. 2648; `W4_STUD_MAX_0460` | Rätsel, Führung | **Das Welt-Ende hängt an einem Schritt, den nichts ankündigt, und die Zeile sagt das Gegenteil.** Nach dem Sieg sagen Pfote („Nichts mehr offen“), Notizbuch („Gerade ist nichts offen.“) und Zappmann (Ersatzzeile) nichts. Weiter geht es nur, wenn man die Goldene Fernbedienung in der Leiste benutzt. Max sagt dann „Ich drück sie auch nicht. Noch nicht.“, und sofort beginnt der Übergang (rund 8 s in Tempo 1), ohne Rückfrage. Opas Nachricht aus R7 („FERNBEDIENUNG HOLEN. DANN WERBEBLOCK.“) ist der einzige Fingerzeig. | `verlauf.txt` (Lauf w4b-1 und w4b-2, `W4_STUD_MAX_0460` → `FINALE = true`) | Zeile ändern („Opa würde sagen: Nicht drücken. Opa ist nicht hier.“), Zappmann oder Pixel nach dem Sieg eine Zeile zum Heimweg geben, Notizbuch-Ziel „Mit der Goldenen nach Hause“. |
| R6-W4-215 | fondue_fabrik, empfang, werbespot_set, zappmanns_studio | Animation (fehlt) | **Mehrere Schlüsselmomente erzählt nur der Erzähler, im Bild steht alles still.** Gesehen (Figurenplätze vor und nach der Szene gleich): die drei falschen Einzelbilder (`W4_FABR_NAR_0190`, `0210`, `0230`: Sprung auf den Deckel, kopfüber am Hebel, eingeschweißt; Max bleibt bei (556,300)); der Sturz in den Bottich (`0270`); Pause im Empfang („Max geht zwischen ihnen hindurch“, `W4_EMPF_NAR_0200`); der Amboss auf Werbepause (`W4_WERB_NAR_0230`); der Albtraum (`W4_STUD_NAR_0100`, vier Sätze Beschreibung); Bild-in-Bild im Kampf (`W4_STUD_NAR_0230`). Ob Werbepauses Flucht und Zappmanns Hinsetzen bewegt sind, habe ich nicht in Tempo 1 angesehen. | `verlauf.txt` (LAGE-Zeilen mit unverändertem Platz) | Liste mit dem Animations-Prüfer abgleichen; mindestens Sturz in den Bottich und Albtraum brauchen ein Bild. |

### Kosmetisch

| ID | Raum | Kategorie | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| R6-W4-216 | Notizbuch; `W4_HALL_MAX_0420`, `W4_HINT_PIX_0550` | Text, Hinweise | Max sagt „ich hab sogar mitgeschrieben“, die Pfote nennt „die Seite mit Opas Nachrichten“ und „Zieh das Notizbuch“. Im Notizbuch gibt es nach R7 nur „Ziele“, „Regeln und Passwort-Teile“ und „Pixels Einkaufsliste“; Opas Nachrichten, „VORHEIZEN“ und der Code 1988 stehen nirgends. Bedient wird über den Knopf „Zeigen“, nicht durch Ziehen. Vor R7 gibt das gezeigte Notizbuch am Agenten eine Ersatzzeile (`SYS_ERS_MAX_0050`). | `notizbuch_nach_r7_drei_seiten.png` | Seite „Opas Nachrichten“ ergänzen oder Hinweis und Zeile anpassen; vor R7 eine eigene Zeile. |
| R6-W4-217 | zappmanns_studio; `W4_STUD_NAR_0130` | Text | Regieanweisung als Erzählertext: „Schnitt. Max steht wieder im Studio, Zappmann lächelt. Die Optionen erscheinen erneut.“ | `verlauf.txt` | Letzten Satz streichen. |
| R6-W4-218 | kapitolis | Positionierung | Zum Gespräch mit dem Fledermann läuft Max nach (350,218), an das hintere Straßenende, und steht dort mit Skala 0,76 mitten vor dem hängenden Fledermann. | `kapitolis_max_bei_fledermann.png` | Gehpunkt unter die Laterne (etwa 330,300). |
| R6-W4-219 | fondue_fabrik | Positionierung, Größen | Max kommt bei (600,300) auf dem Fabrikarbeiter (598,300) an; Wilma, Pixel, Arbeiter und Max stehen auf 80 px. Der Hebel liegt hinter Wilma (gewinnt 15 von 36). Die roten Türen links sind rund 110 px hoch, die Figuren davor 157 bis 179 px. | `fabrik_ankunft_max_auf_fabrikarbeiter.png`, `fabrik_vor_r10_gedraenge.png`, `fabrik_groessen_kaesemann.png` | Ankunft bei etwa 560; Helden weiter nach links (R5-W4-15 weiterhin). |
| R6-W4-220 | kapitolis, fondue_fabrik; `welt_4.gd` Z. 619–637 | Logik | Vor R10 stehen die drei Helden in Kapitolis und zugleich in der Fabrik nebenan; man lässt sie zurück und trifft sie zehn Schritte weiter wieder. | `kapitolis_ankunft_groessen.png`, `fabrik_vor_r10_gedraenge.png` | Fabrik vor R10 ohne Helden, oder sie laufen sichtbar mit. |
| R6-W4-221 | spukhaus_halle, R7 | Grafik, Lesbarkeit | Während Opa „schreibt“, erscheint über der gemalten Kette eine zweite Reihe Glühbirnen, links angeschnitten; Opas gelber Text liegt genau darauf. | `halle_lichterkette_doppelt_text.png` | Blink-Ebene auf die gemalte Kette legen, Text darüber oder darunter setzen. |
| R6-W4-222 | werbespot_set; `welt-4.yaml` Z. 408; `W4_WERB_NAR_0200_3`, `W4_WERB_MAX_0500` | Text gegen Bild | Die Taste Sendersuchlauf liegt als 10-px-Punkt auf dem Podest, rund 100 px links der Panels. Text: „rutscht unter die Comic-Panels“, „Die Taste liegt unter den Panels“. Nach R11d sagt die Pfote „Nichts mehr offen“, obwohl die Taste noch liegt. | `werbespot_taste_auf_podest_statt_unter_panels.png` | Prop an die Panels legen, größer zeichnen. |
| R6-W4-223 | mehrere | Text | **Zeilen, die nach dem gelösten Rätsel nicht mehr passen (Sammelfund).** Empfangsdame bietet nach R12 weiter „Wie komme ich nach oben?“; Vater im Keller hat die Küchen-Fragen; Wilma „Wie werde ich ein Held?“ und „Wer ist Dr. Werbepause?“ nach R10/R11; Fledermann „Warum hängen Sie da oben?“, während er in der Fabrik steht; „Band in der Presse“ sagt nach dem Nehmen „Da ragt ein Band heraus“ (`W4_ARCH_MAX_0070`); „Gerümpel“ nennt „den Geist daneben“ nach der Flucht; Zurufe `W4_ZURF_GST_0130` („Buh?“) und `W4_ZURF_WER_0210` kommen, nachdem Geister und Werbepause weg sind; Rückspulen im Keller nach R6 „die Tür war vorher auch schon zu“ (`W4_KELL_MAX_0420`). Im Kampf: Untertitel in Stufe 2, 3 und 5 „Ich muss ihn erst anhalten“ (`0530`), Sendersuchlauf in Stufe 4 „die Show übertönt alles“ (`0540`) trotz Stille, Stumm in Stufe 2 „während das Puppenbild läuft“ (`0570`) vor dem Band; `W4_STUD_NAR_0360` „setzt sich“, obwohl er seit Stufe 2 sitzt. Pfote: R11c Stufe 1 „Sie muss erst schlimmer werden“ mit fertiger Stinkbombe, R10b Stufe 2 „frag den Fledermann nach einem Anzug“ mit Laken im Inventar. | `verlauf.txt` | Bedingungen an den Optionen und Zurufen; je Kampfstufe eine eigene Fehlzeile für Untertitel. |
| R6-W4-224 | mehrere | Rückmeldung | **Ersatzzeilen an naheliegenden Zielen (Sammelfund).** Dr. Werbepause ansprechen (`SYS_ERS_MAX_0040`); Fabrikarbeiter ansprechen und ansehen; Sicherheitsmann ansehen; Zahlenfeld ansehen; Geist ansehen, Geister-Hotspot benutzen; Ketten ansehen; Amboss im Inventar ansehen („Funktioniert nicht.“); Zappmann und Sofa nach dem Sieg; Adapter ab Stufe 3; Umschalten auf Zappmann. **Samtkordeln im Empfang** (525–720 × 240–325) fangen Bodenklicks auf dem Laufweg ab: zweimal blieb Max mit einer Ersatzzeile stehen, statt weiterzulaufen. | `verlauf.txt` | Je eine Zeile; Samtkordeln-Fläche auf die Kordeln beschränken. |
| R6-W4-225 | kapitolis, spukhaus_keller, friedhof, fondue_fabrik, zappmanns_studio | Klickflächen | **Schein-Hotspots gibt es weiter (R5-W4-12 teilweise).** Unsichtbare Flächen von 20 × 16 px mit Namen wie „Frische Bananenschale im Comic-Kanal“ (sagt dabei „faule Banane … grün, mit Zündschnur“), „Fondue-Käse im Comic-Kanal“, „Lichtröhre im Comic-Kanal“, „Bananenschale im Keller“, „Normaler Käse in der Fabrik“, „Drehbuch in der Senderzentrale“, „Einzelbild 1–4“. Mit der Hotspot-Anzeige stehen die Namen mitten im Raum. | `keller_nach_r6_hotspots_shift.png` | Entfernen; die Zeilen hängen inzwischen am Inventar (siehe Abgleich). |
| R6-W4-226 | spukhaus_keller vor R6; `W4_KELL_MAX_0170`, `0380` | Text gegen Bild | „Drei Laken“ bei einem sichtbaren Geist; „Das Laken bleibt am Sessel“ für ein Laken am Boden; der Geist ist 60 px hoch (Max 141). | `keller_nach_r6_hotspots_shift.png` (Lage des Lakens) | Texte an das Bild anpassen. |
| R6-W4-227 | fondue_fabrik, R10c | Bedienung | Die Auswahl nach Rückspulen ist eine Textliste „Einzelbild 1“ bis „4“ ohne Bilder und ohne „Zurück“. Welches Bild welche Nummer hat, erfährt man nur über die unsichtbaren Hotspots am linken Rand oder durch Probieren. Pixels Tipp „Such das Bild, auf dem der Bottich offen ist“ hilft bei Nummern nicht. | `fabrik_einzelbild_auswahl_ohne_bilder.png` | Optionen benennen („Bild 3: Bottich klappt auf“) oder vier kleine Bilder zeigen. |
| R6-W4-228 | Käsemann; `welt_4.gd` Z. 1132–1139 | Text | Beim Wechsel vom Werbespot-Set auf Kanal 999 über den Sendersuchlauf ist der Umhang weg, die Zeile dazu (`W4_FERN_MAX_0280`) kam nicht (der Schalter `W4_KAESEMANN_ABGELEGT` war danach gesetzt). Max' Porträt bleibt als Käsemann das normale. | `verlauf.txt` (kein `0280` im ganzen Lauf) | Zeile auch auf diesem Weg sagen. |
| R6-W4-229 | zappmanns_studio | Logik | Mitten im Kampf („LIVE! Ohne Pause, ohne Ende!“) kann Max durch die Tür in den Empfang gehen und von dort überallhin zappen; beim Zurückkommen steht Zappmann wortlos da. Der Kampfstand bleibt richtig. | `verlauf.txt` (`W4_KAMPF = 1`, `RAUM empfang`) | Tür im Kampf mit einer Zeile sperren oder Zappmann beim Wiedereintritt eine Zeile geben. |
| R6-W4-230 | Doku | Dokumentation | `welt4_ende` liegt in `zappmanns_studio`, nicht im Empfang (`game/tests/klickwege/liesmich.md`, Prüfer-Anleitung). | Lauf w4b-1, erster `status` | Doku nachführen. |

## Sackgassen-Proben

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

## Je Raum

- **spukhaus_keller:** Ankunft, Tür, Fernseher, Kassetten haben eigene Zeilen. Pfote R6 Stufe 1 bis 3 passen (`0260`, `0270`, `0280`). Funde 201, 202, 203, 226.
- **spukhaus_halle:** Agent mit drei Fragen und Abschied; Pfote R7 und R8 passen. Tasten auf den Agenten haben eigene Zeilen (Untertitel `0520`, Stumm `0530`). Fund 221.
- **kapitolis:** Ankunftsszene mit Amboss; Amboss nehmbar. Fledermann oben wird an 11 von 36 Stellen von Leiste und Schein-Hotspot überdeckt. Funde 210, 218, 220, 225.
- **fondue_fabrik:** Schleife ist bewegt (Deckel klappt, Käse spritzt). Funde 209, 219, 227.
- **werbespot_set:** Funde 206, 207, 208, 222. Panel-Bildschirm selbst ist klar: Klick legt in das nächste freie Feld, Klick auf ein Feld nimmt zurück, „Zurück“ schließt. Die Uhren in den Panels sind lesbar gestuft.
- **empfang:** Reihenfolge Untertitel, Band, Code, Pause ist fair abgefangen. Erste Zeile von Max liegt weiß auf dem hellen Porträt. Funde 211, 212, 224.
- **kellerarchiv:** Band als großer Prop gut zu sehen, verschwindet beim Nehmen. Neonröhre zu 14 von 36 von der Leiste überdeckt.
- **zappmanns_studio:** Applaus-Schild erlischt bei Stumm, Quotenanzeige fällt bei Untertitel (siehe `studio_kampf_stufe5_quote_rot.png`). Funde 213, 214, 217, 229.

### Größen (Bildpixel, gemessen an den Klickflächen und Fotos)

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

### Animationen nebenbei

- Vorhanden: Fabrik-Schleife (Deckel, Käse), Käsemann-Stand und -Gang, Zappmann sitzend, Applaus-Schild an und aus, Quotenanzeige, zweite Birnenreihe der Lichterkette, Geist schwebt.
- Fehlend oder nur erzählt: siehe Fund 215. Dazu kein Countdown (206) und keine Bewegung der Wachen.

## Abgleich mit dem Review vom 21.11.

| Fund | Stand | Beleg |
| --- | --- | --- |
| ND-D-03 | teilweise | `W4_STUD_MAX_0430` neu („… mit ordentlich viel Bedeutung aufgemotzt“), aber `W4_STUD_MAX_0020` weiter „Sie haben Opas Fernbedienung, die goldene“ und `W4_STUD_ZAP_0390_2` „Sie gehört einem alten Mann …“ (im Spiel gehört). Finale-Seite beim Finale-Prüfer |
| ND-D-04 | Welt-4-Teil erledigt | Anker gesetzt: `W4_STUD_ZAP_0240` „Seit dem Samstag mit dem Teig“ (im Spiel gehört). `W4_STUD_ZAP_0210_2` „Ich habe eine Karriere … Eine goldene“ bleibt |
| ND-D-05 | teilweise | Kapitolis wie vorgeschlagen (`W4_KAPI_PIX_0030`, `0040`); `W4_HALL_PIX_0250` weiter drei Blasen |
| R5-W4-05 | erledigt | Umschalten auf den Friedhof außerhalb von Mitternacht: Pausentafel, dann `W4_FRIE_PIX_0400`, `W4_FRIE_MAX_0390`, `W4_KAESE=leuchtend`, `W4_BANANE=faulig` (Stand `w4_06_nach_R4`) |
| R5-W4-08 (R6) | erledigt | Stufe 3 `W4_HINT_PIX_0280` schickt nicht mehr zur Bonusrunde |
| R5-W4-08 (R12b) | erledigt | Stufe 2 `0480_2` „Für die zwei Schränke danach …“; es bleibt „zwei“ (Fund 211) |
| R5-W4-09 | teilweise | Abschied nicht mehr von Anfang an; er erscheint nach „Woher weißt du das“, also vor den letzten zwei Nachrichten |
| R5-W4-11 (wonder_wilma, fledermann, fbi_agent) | erledigt | Abschiede `0790`, `0770`, `0610` beenden; Rechtsklick auch |
| R5-W4-12 | teilweise | Käse, Banane, Laken haben zustandsabhängige Ansehen-Zeilen im Inventar (`W4_KAPI_MAX_0630`, `0620`, `W4_INV_MAX_0020`); Schein-Hotspots bleiben (Fund 225) |
| R5-W4-13 | erledigt | Käsemann nur im Comic-Kanal, mit eigenem Stand und Gang; Rest siehe Fund 228 |
| R5-W4-15 | offen | Fabrik, Empfang, Studio: Funde 212, 213, 219 mit Bildern |
| R5-W4-24 | erledigt | `W4_STUD_MAX_0580` „Zweimal anhalten bringt nichts, ich brauch was anderes.“ |
| R5-W4-25 | erledigt | `W4_STUD_MAX_0160` „in letzter Zeit“, `0380` „gerade erst gelernt“ |
| R5-W4-28 | erledigt (nur gelesen) | EN `W4_HALL_AGE_0350` „The truth is out there. Somewhere.“; `W4_HINT_PIX_0450` „while he is still clean“ |

## Gut gelöst

- Der Kampf verzeiht alles: jede falsche Taste hat eine Antwort, nichts wird verbraucht, Speichern und Laden mitten im Kampf stimmt.
- Die Kette am Aufzug fängt jede Reihenfolge mit einer Zeile ab, die sagt, was fehlt.
- Falsche Einzelbilder und falsche Panel-Folge sind Gags mit Tipp, kein Rückschritt.
- Alle Gespräche haben einen Abschied; R5-W4-11 ist vollständig behoben.
- Lichterkette, Agent, Zappmanns letzter Satz: die Texte tragen.
- Welt-Ende und Neustart: kein Fortschritt geht verloren.

## Für andere Prüfer

- **Finale:** Auf dem Dachboden bei `FI_UEBERGABE_OFFEN` die Goldene Fernbedienung in der Leiste zweimal angeklickt: keine Zeile, kein Ereignis (einmal gesehen). `FI_DACH_PIX_0020` „Kein Werbeblock. Keine Kuh.“ kommt, nachdem im Übergang ein Werbeblock-Bild zu sehen war. Der Hinweis „Verstanden“ erscheint bei jedem Programmstart.
- **w4a:** Die Pausentafel öffnet sich als Nahansicht und bleibt offen, bis man Esc oder „X“ drückt; Befehle danach laufen ins Leere. Pfote nach R5 und nach R9: siehe Fund 204.

## Nicht geprüft

- **F6 und F9:** Die Fernsteuerung kennt die Taste F6 nicht; ohne Schnellspeicherstand sagt F9 nichts aus. Speichern und Laden ist nur über Pausemenü, Autospeicher und Kontrollpunkte geprüft.
- **Englisch im Spiel:** nicht umgestellt. Nur die zwei Zeilen zu R5-W4-28 in `texte.csv` gelesen. Nahansichten auf Englisch (Panels, Notizbuch) fehlen.
- **Ton.**
- **Tempo 1:** nur der Übergang ins Finale (rund 8 s) und die Fabrik-Schleife. Lesemodus für Studio-Ankunft, Absage und Sieg-Szene lief ohne Auffälligkeit; keine GIFs angefertigt.
- **Empfang und Kellerarchiv vor R7** und **Aufzug ohne R7** nur am Code gelesen.
- **Albtraum und Bild-in-Bild im Kampf:** ob es dazu ein Bild gibt, habe ich nicht fotografiert; gezählt sind sie in Fund 215 nach den Erzählerzeilen.
- **Pfote in drei Stufen** vollständig nur für R6, R7, R10c, R12b; für R8, R10b, R11b bis d, R13 je eine oder zwei Stufen, den Rest gegen `hinweise/welt-4.json` gelesen.
- **Figur außerhalb des Raums:** nicht aufgetreten, nicht gezielt provoziert.
