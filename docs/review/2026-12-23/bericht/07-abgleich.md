# Kapitel 7: Abgleich mit dem Review vom 21.11.2026

Am 21.11. war Welt 4 nur als Text geprüft (`docs/review/2026-11-21/bericht/05-welt-4.md`, dazu die Zeilen zu Welt 4 in den Kapiteln Humor und KI-Klang). Hier steht zu jedem Fund von damals der Stand auf `main` f5429588. Geprüft ist im laufenden Spiel, wo es um Ablauf geht, und am heutigen Wortlaut in `game/lokalisierung/texte.csv`, wo es um Text geht.

**Stände:** erledigt, teilweise (Rest ist benannt), offen, überholt (durch eine Entscheidung ersetzt).

**Ergebnis:** 35 Funde. 21 erledigt, 11 teilweise, 2 offen, 1 überholt. Kein Fund von damals ist heute kritisch. Der einzige kritische Fund vom 21.11. (R5-W4-11, Gespräche ohne Ausstieg) ist erledigt.

## Funde zu Handlung und Naht zum Finale

| Fund vom 21.11. | Priorität damals | Stand | Beleg heute | Rest |
| --- | --- | --- | --- | --- |
| ND-D-01 Der Auftrag der Welt wird nie ausgesprochen | wichtig | **erledigt** | Ankunft im Testbild gespielt: `W4_TEST_MAX_0092` „Wir suchen Kanal 999.“, `W4_TEST_FLI_0094` nennt Chef, Sender und „was Goldenes, das ihm nicht gehört“ | keiner |
| ND-D-02 Der Name Zappmann fällt als Frage, bevor ihn jemand nennt | wichtig | **erledigt** | `W4_TEST_FLI_0094` steht vor `W4_RAU_PIX_0260` und `W4_GLUE_MAX_0380` | keiner |
| ND-D-03 Die Enthüllung der Goldenen ist keine mehr | wichtig | **teilweise** | Neu: `W4_STUD_MAX_0430_2`, `W4_FERN_MAX_0125`, `FI_DACH_MAX_0150`, `FI_AUFL_MAX_0170` mit `FI_AUFL_OPA_0180` | `W4_STUD_MAX_0020` sagt weiter „Sie haben Opas Fernbedienung, die goldene“, `W4_STUD_ZAP_0390_2` „Sie gehört einem alten Mann …“ (im Spiel gehört). Damit weiß Max im Studio, was er im Finale erst erfährt |
| ND-D-04 Zappmanns Vorgeschichte passt nicht zu seinem Auftritt | wichtig | **erledigt** | `W4_STUD_ZAP_0240` „Seit dem Samstag mit dem Teig“, `FI_AUFL_OPA_0290` | keiner |
| ND-D-05 Pixel „kommt drauf“, obwohl er es weiß | kosmetisch | **teilweise** | Kapitolis wie vorgeschlagen (`W4_KAPI_PIX_0030`, `0040`); die Aufzählung `W4_STUD_PIX_0420` steht nicht mehr in der Siegszene | `W4_HALL_PIX_0250` hat weiter drei Blasen |

## Funde zu Rätseln und Ablauf

| Fund vom 21.11. | Priorität damals | Stand | Beleg heute | Rest |
| --- | --- | --- | --- | --- |
| R5-W4-01 R3 löst sich meist von selbst | wichtig | **teilweise** | Der Kommissar folgt nur noch, wenn Max vom Besuch weiß (`W4_BESUCH_BEKANNT`), gespielt in beiden Reihenfolgen | Mit dem Wissen löst sich R3 weiter beim nächsten Umschalten; ohne es bleibt der Kommissar wortlos (R6-W4-115, Prüfpaket Nr. 394 weiterhin offen) |
| R5-W4-02 Krawatte an der Dose, Mantel im Hinweis | wichtig | **erledigt** | `W4_SIT_VAT_0160` „Mit Mantel und Krawatte.“ | keiner |
| R5-W4-03 „Fräulein Pokerface“ nur einmal an der Hyäne | wichtig | **teilweise** | Der Name fällt beim Ansehen der Hyäne und in der Überführung; die Bonusrunde hat „Moment …“ mit der Zeitschrift | Der Hinweis verweist auf einen Notizbuch-Eintrag, den es nicht gibt (R6-W4-121) |
| R5-W4-04 Alibi-Fragen vor dem Fall | kosmetisch | **erledigt** | Mutter `0320`, `0350` und Gerd `0330` erscheinen erst nach den Aussagen (gespielt) | keiner |
| R5-W4-05 Genre-Kette: Pausentafel zählt laut Dokument, im Code nicht | wichtig | **erledigt** | Umschalten auf den Friedhof außerhalb von Mitternacht führt über die Pausentafel; danach `W4_KAESE=leuchtend`, `W4_BANANE=faulig` (Stand `w4_06_nach_R4`) | keiner |
| R5-W4-06 Hilfe-Pfote ohne Rangfolge nach Ort | wichtig | **teilweise** | Die Pfote richtet sich nach dem Raum und hat Brückenzeilen (`W4_HINT_PIX_0910`) | Direkt nach R2 redet sie vom Geier (R6-W4-113); sie sagt „Nichts mehr offen“, solange der Raum des nächsten Schritts nie betreten wurde (R6-W4-204, Prüfpaket Nr. 79 weiterhin offen) |
| R5-W4-07 Nachsehen in der Bonusrunde | kosmetisch | **erledigt** | „Moment …“ öffnet die Zeitschrift | keiner. Neu und kritisch an derselben Stelle: R6-W4-101 |
| R5-W4-08 Hinweise zu R1, R6, R12b | kosmetisch | **erledigt** | Balken lassen sich tauschen; `W4_HINT_PIX_0280` schickt nicht mehr zur Bonusrunde; `W4_HINT_PIX_0480_2` nennt die Schränke | „zwei“ Wachen im Text gegen eine im Bild (R6-W4-211). Ziehen der Balken nur gelesen |
| R5-W4-09 Abschied an der Lichterkette von Anfang an wählbar | kosmetisch | **teilweise** | Der Abschied erscheint erst nach „Woher weißt du das“ | er steht damit weiter vor den letzten zwei Nachrichten |
| R5-W4-10 Die Schwierigkeit liegt vorn | kosmetisch | **offen, wie beschrieben** | Die Savanne bleibt das erste große Rätsel und sperrt R5 und R9 | Der Vorschlag von damals war „kein Umbau nötig“; kein Handlungsbedarf |
| R5-W4-11 Gespräche ohne Ausstieg (Vater, Sohn, Wilma, Fledermann, Agent) | **kritisch** | **erledigt** | Alle fünf Gespräche haben einen Abschied (`0780`, `0800`, `0790`, `0770`, `0610`) und enden auch per Rechtsklick und nach Neustart (gespielt) | keiner |
| „R5 Zombies“ (Tanz, Fehlzähler) | Hinweis | **teilweise** | Tanz lösbar, Flimmers Angebot nach zwei Fehlversuchen greift | Der Knopf „Ohne Rhythmus spielen“ tut nichts (R6-W4-105) |

## Funde zur Umsetzbarkeit

| Fund vom 21.11. | Priorität damals | Stand | Beleg heute | Rest |
| --- | --- | --- | --- | --- |
| R5-W4-12 Rückmeldung der Genre-Kette hängt an Schein-Hotspots | wichtig | **teilweise** | Käse, Banane und Laken haben zustandsabhängige Ansehen-Zeilen im Inventar (`W4_KAPI_MAX_0630`, `0620`, `W4_INV_MAX_0020`) | Die Schein-Hotspots bleiben (R6-W4-225) |
| R5-W4-13 Käsemann nur als Pose geplant | wichtig | **erledigt** | Käsemann gilt nur im Comic-Kanal und hat eigenes Blatt mit Stand, Gang und Gesten | Das Blatt selbst ist schwach (R6-AN-201, 202; R6-W4-228) |
| R5-W4-14 Bewegungsliste vier- bis sechsmal zu kurz (23 Einträge) | wichtig | **teilweise** | `game/skripte/gesten_welt_4.gd` hat heute 93 Einträge. Von den sieben Beispielen von damals haben sechs eine Geste (`dose_umklammern`, `aufspringen`, `reden_finger`, `zurueckschweben`, `seil_werfen`, `laken_werfen`) | Die fallende Keksdose (`W4_SIT_NAR_0580`) und mehrere Schlüsselmomente bleiben Erzähltext ohne Bild (R6-W4-215, Kapitel 4.2) |
| R5-W4-15 Fünf 640er-Räume mit fünf bis sieben großen Figuren | wichtig | **offen** | Fabrik, Empfang und Studio gemessen: Max verschwindet hinter der Wache (R6-W4-212), verdeckt Zappmann (R6-W4-213), dazu R6-W4-219; Küche: Kommissar vor dem Vater (R6-W4-106) | wie beschrieben. Der Friedhof ist das Gegenteil geworden: ein Zombie statt sechs (R6-W4-109) |
| R5-W4-16 Rauschen: ein Raum für einen Weg, den kaum jemand findet | kosmetisch | **überholt** | Entscheidung vom 26.11. (`docs/entscheidungen.md` Z. 265): bleibt Raum | keiner |
| R5-W4-17 Wo Pixel steht, regeln Skript, Daten und Code verschieden | wichtig | **erledigt** | Pixel geht überall mit (`docs/entscheidungen.md` Z. 278), `W4_TEST_PIX_0370` neu gefasst | In der Regie-Spalte des Skripts steht weiter „springt ins Rauschen“ und „aus dem Schnee“ (R6-TX-15) |

## Funde zu einzelnen Zeilen

Alle am heutigen Wortlaut nachgelesen. „Übernommen“ heißt: Der Vorschlag vom 21.11. steht wörtlich oder sinngleich im Spiel.

| Fund vom 21.11. | Zeile | Stand | Heutiger Wortlaut |
| --- | --- | --- | --- |
| R5-W4-18 Superlativ-Bilanz, 16 Zeilen | `W4_HALL_MAX_0040` und fünfzehn weitere | **teilweise** | Die Leitzeile ist neu („Opa sieht jetzt bestimmt drei Pünktchen.“); in Welt 4 zähle ich heute 12 Schlusssätze nach dem Bauplan statt 16 (Kapitel 6) |
| R5-W4-19 Kontrast-Formel | `W4_SAV_MAX_0220` | **erledigt** | „Rein dienstlich. Der Kommissar steht ja auch nur rum.“ (übernommen) |
| R5-W4-20 entweder-oder | `W4_GLUE_MAX_0480` | **erledigt** | „… und ist sehr leise. Ich glaub, Gerd klatscht selbst.“ (übernommen) |
| R5-W4-21 Vier Sentenzen im Empfang | `W4_EMPF_MAX_0250` | **erledigt** | Der Kalenderspruch ist gestrichen, die Zeile endet am Messingschild. Im Empfang bleibt als Sentenz `W4_EMPF_PIX_0340`, wie vorgeschlagen |
| R5-W4-22 Drittes „Ich sage nichts“ | `W4_STUD_PIX_0420_2` | **erledigt** | „Ich spoilere nicht. Kater wissen Dinge und schweigen dekorativ.“ |
| R5-W4-23 „Endlich jemand …“ | `W4_SIT_PIX_0130_2`, `W4_PIXM_PIX_0190_2` | **erledigt** | „Ein Publikum auf meinem Niveau. …“ / „Sie hat Haltung, ich habe Haltung, mehr braucht ein Gespräch nicht.“ |
| R5-W4-24 Pause zweimal | `W4_STUD_MAX_0580` | **erledigt** | „Zweimal anhalten bringt nichts, ich brauch was anderes.“ |
| R5-W4-25 Max zählt Leistungen auf | `W4_STUD_MAX_0160`, `0380` | **erledigt** | „in letzter Zeit“, „gerade erst gelernt“ |
| R5-W4-26 „ehrlicher als …“ zweimal im Raum | `W4_GLUE_MAX_0470` | **erledigt** | „Immerhin hängt man so nicht in der Warteschleife.“ (übernommen) |
| R5-W4-27 Pixel erklärt das Thema | `W4_RAU_PIX_0280` | **erledigt** | „Max, ihr werdet euch blendend verstehen.“ (übernommen) |
| R5-W4-28 Akte-X-Zitat englisch, Kurzform | `W4_HALL_AGE_0350`, `W4_HINT_PIX_0450` | **erledigt** | „The truth is out there. Somewhere.“ / „while he is still clean“ (nur gelesen) |
| R5-W4-29 Kommentar-Schwanz „Sogar/Selbst …“, „trotzdem“ | `W4_FRIE_MAX_0075`, `W4_EMPF_MAX_0255`, `W4_FABR_MAX_0410`, `W4_STUD_MAX_0665` | **teilweise** | Alle vier Zeilen sind neu gefasst („Auf zwei und vier.“, „Der Maler hat den Scheinwerfer gleich mitgemalt.“, „Reinfallen muss schon ich.“, „Er grinst weiter.“). Der Bauplan selbst steht an anderen Zeilen weiter und führt heute die Liste der schwächsten Zeilen an (`W4_VERH_MAX_0275`, `W4_SAV_MAX_0265`, Kapitel 6) |

## Stimmen und Lokalisierung

| Punkt vom 21.11. | Stand | Beleg |
| --- | --- | --- |
| Stimmprofile | **gehalten** | Max 6,8 Wörter je Satz (damals 6,6), Pixel 7,2 (7,1); „junger Mann“ viermal |
| Lokalisierung: Namen | **stimmt** | Gerald, Mouldword, Grimtooth, Zap-O-Matic, M.O.T.H.E.R. durchgehend. Neu: Granny gegen Grandma (R6-TX-13), „Gerd Lucky“ und „Capitolis“ in der englischen Zeitschrift (R6-W4-119) |
| Lokalisierung: Länge über 140 Zeichen | **überholt** | Heute nur noch drei Blasen in Welt 4 und zwei im Finale, alles unvertonte Erzählzeilen |
| Konzept | **neu veraltet** | `docs/01-konzept.md` Z. 77 zitiert `W4_STUD_MAX_0040` noch im alten Wortlaut (R6-TX-15) |

## Bekannte Funde aus späteren Prüfungen, die als behoben galten oder noch offen sind

Aus `ALLE_FUNDE.csv` (11.12.) und den Übergaben vom 5.12. sind diese beim Spielen wieder aufgefallen. Sie zählen nicht als neue Funde.

| Fund | Stand | Gesehen |
| --- | --- | --- |
| W4-K1 (5.12.): Notizbuch lässt sich nicht in die Hand nehmen | **behoben** | Notizbuch öffnen, „Zeigen“, Agent anklicken löst R8; der Weg über die Sonnenbrille geht ebenfalls |
| Prüfpaket Nr. 39: Zappmann im Kampf verdeckt | **weiterhin offen** | Studio, im Kampf und nach dem Sieg (R6-W4-213) |
| Nr. 79: Brückenzeile der Pfote fehlt | **weiterhin offen** | nach R5 auf dem Friedhof und im Keller kam `W4_HINT_PIX_0920` nicht (R6-W4-204) |
| Nr. 181: Testbild-Feld in der Zeitschrift leer | **weiterhin offen** | Zeitschrift deutsch und englisch |
| Nr. 394: R3 löst sich von selbst | **weiterhin offen** | siehe R5-W4-01 |
| Nr. 91: „1977 ist verziehen“ ohne Antwort | **weiterhin offen** (damals halb umgesetzt) | `FI_AUFL_MAX_0295`, danach spricht wieder Max (R6-TX-01) |
| Nr. 339 | **weiterhin offen** | R6-TX-14 |
| Nr. 1229, 1194, 1316, 1319, 798, 1259, 799 (Animation) | **weiterhin offen** | Kapitel 4.1, Abschnitt „Stand der früher gemeldeten Animationsfehler“ |
| Übrige als „umsetzen“ markierte Sprach- und Skriptfunde zu Welt 4 und Finale (Nr. 89, 125 bis 127, 129 bis 131, 260 bis 265, 320, 322 bis 324, 326 bis 337, 344, 348 bis 350, 368, 457) | **umgesetzt** | am heutigen Wortlaut nachgelesen |

Nicht nachgelesen: Nr. 359 (Benennung des Bands).
