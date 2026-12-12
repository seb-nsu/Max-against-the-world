# Abgleich CD: Geminis Gegenprüfung der Animationsbefunde, Welt 2 (C) und Welt 3 (D)

## Kurzfazit

Gemini liegt bei den 47 Abweichungen meist richtig, vor allem bei falsch gelesenen Bildern (Nudeln statt Tränen, Fächer statt dritter Hand, Stäbchenenden, Karte) und bei zu strengen Prioritäten. Seine größte Schwäche ist, dass es nicht geprüft hat, was das Spiel wirklich abspielt. Die Hochstufungen für reden_pose bei Archimedes im Handtuch, beim gelben Fächerwedler und beim Hausmeister greifen nicht, weil diese Reihen nie aufgerufen werden. Bei Kalle und Schmidt waren seine Vermutungen zum Auslösezustand falsch. Alle fünf Lücken habe ich am Bild verworfen, weil Gemini dort Schwanz, Hut, Mappe und Schild falsch gelesen hat.

## Zählung

| | C (welt-2) | D (welt-3) | gesamt |
| :--- | ---: | ---: | ---: |
| Gemini hat recht | 14 | 17 | 31 |
| teilweise | 4 | 4 | 8 |
| Tabelle bleibt | 3 | 5 | 8 |
| Lücken übernommen | 0 | 0 | 0 |
| Lücken verworfen | 2 | 3 | 5 |

Geänderte Zellen in `aenderungen_CD.csv`: 122, keine neuen Zeilen. Alle Alt-Werte sind per Skript gegen ALLE_FUNDE.csv geprüft (122 von 122 gleich).

Was das Spiel abspielt, habe ich in `game/skripte/gesten_welt_2.gd`, `gesten_welt_3.gd`, `welt_2.gd`, `welt_3.gd`, `objekte/cq_figur.gd` und `daten/figuren/*.json` nachgesehen. Folgende Reihen ruft das Spiel nie auf: `ruhe_gemalt` (überall), `reden_pose` in Welt 3 sowie für Archimedes, Fächerwedler und Philosoph in Welt 2, `cicero · redegesten`, `morphaeus · fangen` und die ganze Variante `kalle_ohne_laptop`.

## Durchgang C (welt-2)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1001 | Keine dritte Hand, dort hängt der geschlossene Fächer; nicht umsetzen, höchstens C | Gemini hat recht | touristin.png, brille_putzen 1 und 2 (7x vergrößert): Das Teil hängt an einem dunklen Band unter dem Ärmel, einen dritten Arm gibt es nicht. Es hat dieselben Töne wie der Fächer in S (#e8b796, #c28569) und dunkle Rippenlinien. Sonst fehlt der Fächer in diesen Bildern. Im Spiel kann man ihn für eine Hand halten. | Urteil teilweise, Prio B→C, Befund neu, Änderung: Fächer kontrastreicher zeichnen statt löschen |
| 1060 | Aktiver Riss im Gesicht, B | Tabelle bleibt | faecherwedler_gelb.png, reden_pose 3: Den grauen Schnitt gibt es wirklich. gesten_welt_2.gd hat aber keine reden_pose-Zeile für FAW, die Reihe läuft also nie. | Urteil berechtigt, sonst nichts |
| 1059 | Aktiver Riss alle 0,60 s, B | Tabelle bleibt | archimedes_handtuch.png, reden_pose 1 und 3: Spalt und Fehlkante sind da. Für ARC gibt es keine reden_pose-Zeile, Archimedes redet mit der eigenen talk-Schleife. | Urteil berechtigt, Befund korrigiert (läuft derzeit nicht) |
| 1020 | 49-px-Schwanzsprung beim Kriechen, B, Aufwand M | Gemini hat recht | sobek_land_1.png, kriechen S gegen 0 und 1: Beim Losgehen schrumpft der ganze Körper und der lange Schwanz rollt sich ein. kriechen läuft bei jedem Folgen (welt_2.gd, `laufen_zu(..., "kriechen")`). | Prio C→B, Aufwand M, Änderung mit Nr 1005 |
| 1015 | redegesten ist in rede_hintergrund 20 bis 22 verbaut, direkte Nutzung unklar; nicht umsetzen | Gemini hat recht | Keine Skriptzeile ruft `redegesten` auf. Cicero spielt nur `rede_hintergrund` (RUHE), dort laufen die Posen 20, 21 und 22 mit 16, 14 und 12 Takten. | Urteil falsch, nicht umsetzen |
| 1010 | Leonidas' Gang gut lesbar, höchstens C | teilweise | leonidas_2.png, walk 0 bis 7: In allen Bildern sind zwei Beine klar getrennt, die Fäuste an der Taille passen zu S. Die keilförmigen Schuhe weichen aber sichtbar von den Sandalen in S ab. | Prio B→C, Aufwand M |
| 1012 | Keine geneigte Laufhaltung mit Zirkel vorhanden, Aufwand M, mit 1007 abstimmen | Gemini hat recht | archimedes_handtuch.png: heureka_posen 2 und 3 laufen ohne Zirkel, heureka 0 bis 7 behält die starre Zeichnerhaltung. | Aufwand M, Änderung angepasst |
| 1007 | Rücksprung nach S nur vermutet | Tabelle bleibt | welt_2.gd `_heureka()`: Nach `geste("heureka_posen")` steht Archimedes während W2_KRON_ARC_0130 im idle (S mit Zirkel), erst danach läuft heureka. Der Sprung aus der Luftpose 3 nach S findet also statt. | Urteil berechtigt |
| 1011 | Korrektur zu kurz, Armwechsel springt, Kontakt 0 und 4, Aufwand M | teilweise | hermes.png, joggen 0 bis 7: Fäuste und Tasche stehen in allen Bildern still. 0 und 4 sind die Kontaktbilder, 1 und 5 die Belastung. Codex' Bildwahl war also nicht falsch, ein Armwechsel nur ab der Zyklushälfte würde aber springen. | Aufwand M, Änderung angepasst |
| 1018 | Fasswechsel auch in schimpfen und laterne_putzen, Aufwand M | teilweise | philosoph.png: Gemessen hat schimpfen 0 bis 4 dieselben Fasstöne wie S (#b86f50, #733e39), bart_kratzen 1 dagegen das helle #e4a672. laterne_putzen ist schon Nr 1003. reden_pose wird für PHI nicht aufgerufen. Aufwand M und das Bündeln stimmen. | Aufwand M, Änderung mit Nr 1003/1055 |
| 1009 | Subtile Bewegung, kein Fehler, C | Gemini hat recht | hieron.png, finger_trommeln 0 bis 2: Die Figur bewegt sich kaum, aber es gibt keinen Bildfehler. | Urteil teilweise, Prio B→C |
| 1017 | Liest sich als Hutabnehmen, C | Gemini hat recht | tourist.png, hut_faecheln 1: Der Hut wird sauber abgenommen, ohne Bildfehler. Er sitzt aber neben dem Kopf und nicht vor der Brust, wie Gemini schreibt. | Urteil teilweise, Prio B→C |
| 1035 | Korrektur erzeugt Sprung idle→ruhe_gemalt, Aufwand M | teilweise | hermes.png: Der Sprung zwischen Laufhaltung (idle, talk) und Stand in reden_pose 0 bis 2 ist echt, denn reden_pose läuft bei HER-Zeilen. ruhe_gemalt spielt das Spiel nie ab, deshalb nützt Codex' Korrektur nichts. | Aufwand M, Änderung: Beine in reden_pose angleichen |
| 1053 | reden_pose hält den Stab immer rechts, überbrückt nichts | Gemini hat recht | zeremonienmeister.png: In reden_pose 0 bis 2 bleibt der Stab rechts, in ankuendigen 2 steht er links. reden_pose 2 passt an ankuendigen 1 und 3 an. | Änderung: reden_pose 2 in ankuendigen 2 |
| 1045 | Mit 1046 zusammenfassen, Standbilder an den glatten Panzer angleichen | Gemini hat recht | schildkroete.png: Nur S, idle, talk und kopf_einziehen 0 haben den gesprenkelten Panzer, alle anderen Bewegungsbilder den glatten. | Aufwand M, Änderung umgekehrt (9 statt 22 Bilder) |
| 1046 | Doppelt mit 1045 | Gemini hat recht | wie Nr 1045 | nicht umsetzen, Verweis auf Nr 1045 |
| 1036 | Joggen am Platz ist Absicht | Gemini hat recht | gesten_welt_2.gd, RUHE hermes: `joggen_posen` ist die Ruhegeste am Platz (Kommentar R5-AN-14). Über Strecke läuft joggen. | Urteil falsch, nicht umsetzen |
| 1031 | Beabsichtigte Comic-Abfolge | Gemini hat recht | brian.png, abwehren 1 bis 3: lesbare Steigerung von Abwehren über Zeigen bis Gesicht in der Hand | Geschmack, nicht umsetzen |
| 1056 | 2-Bild-Geste gewollt | Gemini hat recht | ramses.png, kopftuch 1: Haken und Stab stecken sichtbar im Gürtel. | Geschmack, nicht umsetzen |
| 1058 | Cartoon-Hüpfer gewollt | Gemini hat recht | schildkroete.png, rennen: 2 Originalpixel Unterschied bei 100 ms je Bild | Geschmack, nicht umsetzen |
| 1066 | 750-ms-Wechsel ist Systemmuster | Gemini hat recht | Gleiche Folge bei allen 2-Bild-reden_pose. Für ARC ruft das Spiel reden_pose außerdem nicht auf. | Geschmack, nicht umsetzen |

## Durchgang D (welt-3)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1159 | Nudeln, keine Tränen | Gemini hat recht | weinender_mann.png, weinen 3 (5x): Ein dunkles Nudelbündel hängt vom Mund in die Schale, die Stäbchen stehen rechts daneben. | Urteil falsch, nicht umsetzen |
| 1153 | 29-px-Riss in der einzigen Sprechschleife, B | Gemini hat recht | weinender_mann.png, talk 1: Ein heller Schnitt läuft quer durch die Schulter. talk (0 1 0 2) läuft bei jeder Zeile. | Prio C→B |
| 1154 | 29-px-Riss in reden_pose, B | Tabelle bleibt | In Welt 3 ruft kein Skript reden_pose auf, der Hausmeister redet mit talk und rede_geste. | Urteil berechtigt |
| 1127 | Vertauschte Wischfolge fällt sofort auf, B | Gemini hat recht | hausmeister_1.png, wischen: Der Mopp liegt in 0 rechts, in 1 links und in 2 in der Mitte. Mit 0 1 2 1 springt er bei jeder Schleife über die ganze Figur. wischen ist die Ruhegeste im Laboreingang. | Prio C→B |
| 1123 | Standbild größer und ohne Auge, walk 3 als idle 0, B | Gemini hat recht | schwarze_katze.png: S hat rund 780 dunkle Originalpixel, die Gehbilder 557 bis 645. Ein Augenpixel hat S nicht, die Gehbilder je 9 gelbe Bildschirmpixel. | Prio C→B, Befund ergänzt, Änderung: walk 3 als idle 0 |
| 1108 | Bild 3 ist Durchgang, Korrektur zerstört Abfolge, C | Gemini hat recht | max_ente.png, watscheln: Schrittposen sind 0 und 2, die Bilder 1, 3 und 4 sind Durchgänge. Mit 3 als Gegenkontakt kämen bei 0 3 2 drei Schrittposen hintereinander. Die Ente läuft nur im Einblendfenster (welt_3.gd `_ente_an`). | Urteil teilweise, Prio B→C, Änderung nur Bild 2 |
| 1114 | Korrektur erzeugt zwei Bisse, Stäbchen fehlen in 1 | Tabelle bleibt | rebell.png, essen 1: Der Karton geht ohne Stäbchen hoch. Codex' Korrektur (Stäbchen in 1 an die Lippen) behebt genau das. Zwei Bissen je Durchlauf sind beim Essen kein Fehler. | Urteil berechtigt |
| 1103 | Bild 0 = brillenloser Schmidt; erst Auslösezustand prüfen | teilweise | schmidt_1.png, akte 0 entspricht schmidt_ohne_brille S. Ausgelöst wird akte nur bei W3_TURM_SCH_0450 nach `_schmidt_ohne_brille`, aber die Variante hat keine Animation `akte` (daten/figuren/schmidt_ohne_brille.json). `_geste_spielen` bricht dann still ab. Es gibt also keinen Sprung, die Geste fehlt aber. | Urteil teilweise, Prio B→C, Änderung: akte in die Variante übernehmen |
| 1104 | Vermutlich Bogenartefakt, nur falls mit Laptop gespielt; Aufwand M | teilweise | kalle_ohne_laptop wird in keinem Skript geladen. entsetzt, jubel, kabel und tabelle laufen also immer aus S mit Laptop (kalle_1.png: Bild 0 jeweils ohne Laptop). Der Sprung ist echt, Aufwand M für die Ablegepose stimmt. | Aufwand M, Änderung präzisiert, B bleibt |
| 1160 | Gestenbild in talk würde zucken | Gemini hat recht | aus anderem Grund: Die Variante kalle_ohne_laptop wird nie geladen. | Urteil falsch, nicht umsetzen |
| 1161 | Wie 1160 | Tabelle bleibt | Codex schlägt eine eigene Redegeste vor und will die talk-Hände ruhig lassen. Geminis Einwand trifft das nicht. Die Variante ist nach R6b dauerhaft aktiv (welt_3.gd:750). | Urteil berechtigt |
| 1106 | 3 px an dunklen Schuhen, C | Gemini hat recht | deckert_1.png, walk 1 und 5: Die hintere Spitze liegt nur knapp tiefer als die Sohle, je 100 ms. | Urteil teilweise, Prio B→C |
| 1112 | 2-px-Spalt, C | Gemini hat recht | deckert_1.png, stempeln 2: schmaler Spalt, Geste lesbar | Urteil teilweise, Prio B→C |
| 1113 | Langer Halt ist Stil, C | Gemini hat recht | kalle_1.png, tippen 2: kein Bildfehler, läuft als Wartegeste | Urteil teilweise, Prio B→C |
| 1158 | Griffenden der Stäbchen, Bissen am Mund | Gemini hat recht | rebellin.png, essen 2 (4x): Nudeln hängen vom Mund zum Karton, die Stäbchenenden zeigen nach rechts oben. | Urteil falsch, nicht umsetzen |
| 1131 | Karte schon in Bild 1, ragt in 2 in den Grund | Gemini hat recht | herr_vier_1.png, karte_reichen 1 und 2 (4x): In 1 ist eine umrandete Karte an der vorderen Hand vor der Schürze. In 2 ragt die Karte über den Körperrand hinaus. | Urteil falsch, nicht umsetzen |
| 1137 | Mappenarm nimmt die Brille ab, Korrektur widerspricht der Anatomie | Tabelle bleibt | schmidt_1.png, brille_ab 0 und 1 (3x): Der Arm, der in 0 die Mappe hält, hängt in 1 leer an der Hüfte. Der andere Arm hebt die Brille. Die Mappe verschwindet also, und Bild 4 hält die Brille, die in der Variante fehlt. | Urteil berechtigt |
| 1145 | Kein werkzeugloser Zustand, Verkürzung | Gemini hat recht | aus anderem Grund: `fangen` wird nie aufgerufen. Dieselben Bilder laufen in `kater_halten` (welt_3.gd:1603), dazu gibt es schon Nr 1107. | Urteil falsch, nicht umsetzen, Verweis auf 1107 |
| 1125 | Bild 3 ist die Zwischenpose, nicht umsetzen; neues Bild wäre M | teilweise | frau_regenschirm.png, schimpfen: Von 0 nach 3 schwingt der Schirm in 140 ms von oben an den Boden, dabei dreht sich der Körper und der Stiefel steht anders. Bild 3 ist kein Zwischenbild. Aufwand M stimmt. | Aufwand M, C bleibt |
| 1139 | Verkürzung, nicht umsetzen, M bis L | teilweise | orakel_oma_1.png: Das große Blech fällt in vier Reihen weg, haende_falten läuft als Wartegeste immer wieder. Bei den einhändigen Gesten stirn und zum_regal kann die zweite Hand das Blech behalten. | Aufwand M, C bleibt |
| 1138 | Kurze Gags, Verkürzung | Gemini hat recht | klon.png, hausschuh 1 bis 2 (Hände in die Hüften) und werfen 1 bis 5: kurze Gag-Posen | Geschmack, nicht umsetzen |
| 1133 | Leere Hände gewollt, Kelle am Band springt auch | Gemini hat recht | herr_vier_1.png, haende_zeigen 1 und 2 | Geschmack, nicht umsetzen |
| 1134 | Zettel lesbar, wie 1133 | Gemini hat recht | herr_vier_2.png, zettel_lesen 1: Der umrandete Zettel ist an den Händen zu erkennen. | Geschmack, nicht umsetzen |
| 1146 | Tüte liest sich als Kekse | Gemini hat recht | morphaeus_1.png, kekse_reichen 2 | Geschmack, nicht umsetzen |
| 1151 | Druck endet sinnvoll vor Übergabe | Tabelle bleibt | welt_3.gd: drucken ist eine vor-Geste zu PIEP_PIE_0170. Danach steht Piepsi sofort ohne Blatt da, zwei weitere Zeilen laufen, erst dann kommt die Morsetabelle ins Inventar. Das Blatt verschwindet also sichtbar. | Urteil berechtigt |
| 1148 | Aufwand M statt S | Gemini hat recht | mutti.png: vier große Bilder, Palette und Blütenmuster müssen abgeglichen werden | Aufwand M |

## Lücken

| Durchgang | Lücke laut Gemini | Verbleib | Beleg |
| :--- | :--- | :--- | :--- |
| C | hofkater · schwanz_zucken 1 bis 3: zwei Schwänze | verworfen | hofkater.png (3x): Es gibt nur einen Schwanz. Die Spitze des Schwanzes, der um die Pfoten liegt, zuckt rechts vor den Pfoten hoch und ist mit dem Bogen am Boden verbunden. Hinter dem Rücken richtet sich kein Schwanz auf. |
| C | faehrmann · gaehnen 2: Hut verschwindet | verworfen | faehrmann_1.png, gaehnen 1 und 2 (4x): In 2 hängt der Hut nach hinten über Nacken und Rücken, als helle Form hinter dem Kopf. |
| D | schmidt · rede_geste 1 bis 2: Mappe schwebt ohne Hand | verworfen | schmidt_1.png, rede_geste (3x): Die Hand an der Hüfte hält die Mappe in allen Bildern, gezeigt wird mit dem anderen Arm. |
| D | schmidt · fliege 2: Mappe verschwindet | verworfen | schmidt_1.png, fliege 1 und 2 (3x): Die Mappe klemmt in 1 und 2 unter dem Arm vor der Brust und ist in beiden Bildern zu sehen. |
| D | morphaeus · schulterzucken 1: Schild schwebt | verworfen | morphaeus_2.png, schulterzucken 1 (3x): Eine Hand hält das Schild am Rand, die andere Hand zeigt die offene Handfläche. |
