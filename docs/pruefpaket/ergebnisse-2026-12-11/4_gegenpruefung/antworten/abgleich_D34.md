# Abgleich D34: Geminis Gegenprüfung, Durchgang 3 (Sprache P0, W1, W2) und Durchgang 4 (Sprache W3, W4, ZS, FI, SYS, UI)

Quelle: `gemini_re3.txt` (zwei Antwortblöcke mit Inhalt, dazwischen eine Rückfrage ohne Funde). Geprüft an `ALLE_FUNDE.csv`, den Paket-CSVs in `4_sprache`, `2_raetsel`, `3_skript`, dem Glossar in `1_spiel/3_spielsysteme_bedienung.md`, `vertont.csv` / `vertont-en.csv` und dem Live-Code (nur gelesen). Änderungen stehen zellengenau in `aenderungen_D34.csv` (144 Zeilen).

Grundsatz für die Prio, den ich durchgehend angewandt habe: Die Demo besteht laut `5_steam_seite.md` und `4_entscheidungen.md` aus Prolog **und Welt 1**, und die Tabelle setzt Welt-1-Grafik schon auf A. Für Sprache hat sie Welt 1 dagegen nie auf A gesetzt. Echte Sprachfehler (ungrammatisch, Sinnfehler, Glossar- oder Namensbruch) in Prolog und Welt 1 gehören deshalb auf A. Kostenlose UI-Texte: in der Demo und irreführend oder Glossarbruch A, in der Demo kosmetisch B, außerhalb der Demo sachlich falsch B, sonst C.

## Durchgang 3: Abweichungen

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 103 | „Charming distracting.“ ist kaputtes Englisch in der Demo, A statt B | W1_HINT_PIX_0111_2 EN „Charming distracting. I name no names, …“ bestätigt; Welt 1 ist Demo | Gemini hat recht | Prio B → A |
| 104 | Socke heißt bei Max „it“, bei Pixel „she“; Demo, A | W1_STAB_MAX_0565 „It just sorted itself …“, W1_STAB_PIX_0570 „She has just sorted me …“, 0570_2 „I like her.“ bestätigt | Gemini hat recht | Prio B → A |
| 102 | 0415 ungrammatisch, 0414 „paragraph“ statt „Clause“; Demo, A | W1_HINT_PIX_0415 EN „Which ones is on the sign“, 0414 „You've read paragraph 1“ bestätigt; alle acht Zeilen Welt 1 | Gemini hat recht | Prio B → A |
| 95 | „hiss“ kann man nicht stundenlang ansehen; Prolog, A | P0_DACH_PIX_0420_2 EN „Then came the hiss … I watched it instead. For hours.“ bestätigt | Gemini hat recht | Prio B → A |
| 105 | deutsche Satzbauweise im Brunnenwunsch, A | W1_DORF_MAX_0790 DE „Dass Pixel mal still ist.“ / EN „That Pixel shuts up for once.“ bestätigt | Gemini hat recht | Prio B → A |
| 101 | „castle in the clouds“ bricht UI-Raumnamen und Alwins Pointe, A | W1_ANK_TOA_0200 „castle in the clouds“ gegen UI_RAUM_LUFTSCHLOSS „Castle in the air“ und W1_HOGG_ALW_0960 „In a castle in the air. So, nowhere.“ | Gemini hat recht | Prio B → A |
| 107 | „charter“ statt „Fairy Tale Statutes“, Glossarbruch, A | W1_BRUE_WAL_1230 „as the charter says“ gegen UI_OBJ_MAERCHEN_SATZUNG „Fairy tale statutes“ bestätigt. Im Glossar steht der Begriff aber nicht; es ist ein Namensbruch zum sichtbaren Objekt | teilweise | Prio B → A (Begründung Demo und Objektname, nicht Glossar) |
| 277 | EN noch unvertont, vor die Demo-Erstvertonung, A | W1_BRUE_WAL_0222 fehlt in `vertont-en.csv`, DE vertont | Gemini hat recht | Prio C → A |
| 281 | wie 277, „fetch my breath“ | W1_DORF_TOA_0880 fehlt in `vertont-en.csv` | Gemini hat recht | Prio C → A |
| 284 | wie 277, „With a stomach ache“ | W1_BRUE_WAL_0460_2 fehlt in `vertont-en.csv` | Gemini hat recht | Prio C → A |
| 292 | unvertont und Folgezeile von Nr 93 (B) | W1_BRUE_WAL_0260 fehlt in `vertont-en.csv`; Nr 93 führt sie als Folge („Cheesy“) | Gemini hat recht | Prio C → A |
| 109 | 0197 sagt schon „wand“, achoo/atchoo klingt gleich, also V_EN 2; Wortlaut für 1320 fehlt; 0270 unvertont, A | 0197 EN „Give me back my wand! … achoo …“, 0210 „real staff“, 0270 „My staff!“ (nicht in `vertont-en.csv`), 1320 „the staff flies“ | Gemini hat recht | Prio A, V_EN 3 → 2, Zeichen 251 → 179, Wortlaut für 0210, 0270, 1320; 0197 nur Untertitel |
| 113 | Tabellenfassung („man sich … unter die Zunge“) lässt 0225_2 in der Luft hängen | W2_NIL_PIX_0225_2 DE „Ich lege niemandem etwas unter die Zunge.“ schließt an beide Fassungen an; Geminis Fassung „den Leuten … wenn sie tot waren“ ist aber historisch richtig, behält „meistens“ und führt glatter hinein | teilweise | Aenderung auf Geminis DE/EN-Wortlaut, Zeichen 202 → 216 |
| 300 | „Nichts. Fahr.“ ist auch im Deutschen falsch, beide Sprachen ändern, B | Pixel schwebt auf dem Kissen, Max geht (W2_PARA_NAR_0220). „Fahr.“ ist der Herrschaftsbefehl an den Chauffeur („Fahr, James“) und passt zu Pixels Adelston; DE ist kein Fehler | Tabelle bleibt | keine |
| 717 | „expressed itself“ zerreißt den Rückbezug auf „commented“, berechtigt, B | W1_STAB_STA_0222 EN „The spoon hasn't commented yet.“, W1_STAB_MAX_0224 „And how will I know when it's expressed itself?“; DE greift „geäußert/äußert“ auf. Echter Verlust, aber Stil, kein Grammatikfehler | teilweise | Urteil teilweise, umsetzen C, Geminis Wortlaut, V_EN 1 |
| 718 | „Because of an egg / the flat“ sind Interferenz, B, V_EN 2 | W1_THRO_MAX_0020 nach „Who dares … enter“ bestätigt. W1_THRO_ZEL_0040 ist auf „why are you here?“ grammatisch, „About the flat.“ glatter; 0040 fehlt in `vertont-en.csv` | teilweise | Urteil teilweise, umsetzen B, V_EN 1 statt 2 (0040 kostenlos) |
| 441 | „plug out“ gibt es nicht, umsetzen B | P0_DACH_MAX_1840 „I'm not plugging anything in or out.“ ist ein verbreitetes Zeugma, sofort verständlich; die Tabelle hat das als „prüfen“ richtig eingeordnet | Tabelle bleibt | keine |
| 295 | Nr 110 (B) nimmt SPH_0300 schon neu auf, ohne „squelches“ | Nr 110 Text_IDs enthält W2_SPHX_SPH_0300, Aenderung erwähnt „squelches“ nicht | Gemini hat recht | 295 Prio C → B; Nr 110 Aenderung um „It squelches.“ ergänzt |
| 442 | „bag“ in 0225 widerspricht Nr 96 („pocket“ in 0235), beide zusammen, B | Ablauf `2_raetsel/1_prolog_und_welt_1.md`: P2 (Kleiderbügel, Schritt 3) vor der Reisetasche (Schritt 5); „bag“ ist sachlich falsch | Gemini hat recht | Urteil berechtigt, umsetzen B, Verweis auf Nr 96 |
| 308 | Prio muss zu Nr 100 (B, „closedown“) passen | W2_HAFS_PIX_0020 „This is where the broadcast ends, and you do not even know what that is.“; Nr 100 führt sie als Folge | Gemini hat recht | Prio C → B |
| 282 | Vorschlag macht die Regel zur Tautologie und reiht vier -ear-Reime | Regel 2 laut Rätsel „Flasche 2 und 5 haben denselben Inhalt“; das trägt im Vorschlag schon „twins“, „as full as they appear“ ist nur Reimfüller | Tabelle bleibt | keine |
| 305 | „written a whole lot of nothing“ heißt leeres Zeug geschrieben, gemeint ist Schreibblockade | W2_SPHX_MAX_0035 DE „sehr viel nicht geschrieben“, W2_SPHX_PIX_0534 „Schreibblockade“ | Gemini hat recht | Aenderung „Someone's done a whole lot of not writing here.“, Zeichen 88 → 89 |
| 24 | überpriorisiert, B statt A | P0_DACH_OPA_0010 ist die erste Zeile des Spiels, 1 Take; mit den Welt-1-Fehlern auf A gibt es keinen Grund, sie herabzustufen | Tabelle bleibt | keine |
| 708 | Tabelle nennt die betroffene Stelle nicht; DE P0_DACH_OPA_0080 schreibt „ewige“ klein | P0_DACH_OPA_0080 DE „eine ewige Energiezelle“ gegen W3_ANK_MAX_0060 „Ewige Energiezelle“ und UI „Ewige Energiezelle“; UI_OBJ_ENERGIEZELLE EN „Eternal energy cell“ | teilweise | Aenderung verweist auf Nr 361; DE-Untertitel dort mitgenommen (0 Aufnahmen) |
| 273 | keine Zeile beginnt mit „Bei Opa“, EN ohnehin verschieden | P0_TREP_MAX_0115/0120: „Bei Opa“ jeweils im zweiten Satz; EN „With Grandpa“ / „At Grandpa's“ | teilweise | Befund berichtigt, nur DE ändern, V_EN 1 → 0, Zeichen 176 → 92 |
| 271 | „moving box“ verständlich, 6 Takes widersprechen Nr 704, 741 | Unterschied zu 704/741: Zeldina sagt in derselben Geschichte „Removal firms“, W2_HEBL_ARC_0190 spielt auf P0 an; C ist ohnehin Feinschliff | Tabelle bleibt | keine |
| 94 | reiner Geschmack, „got comfy“ funktioniert | P0_WOHN_MAX_0040 EN „Can't science come down? I've only just got comfy.“ klingt für 16 jugendlich und knapp | Gemini hat recht | Geschmack, nicht umsetzen, V_EN 0 |
| 272 | 4 Takes für ein Muster nicht wert; Passiv schwächt 1665 | Muster „Ich hab …“ siebenmal auf dem Dachboden ist nachgezählt; „Das ist … mein größter Beitrag“ trägt auch nach dem Passiv. C ist Feinschliff | Tabelle bleibt | keine |
| 309 | Geschmack; Wortlaut fehlt in der Zelle | Wortlaut steht nur in `gemini/urteil_muster.md` Z. 51, nicht in der Tabelle | teilweise | Aenderung mit konkretem DE/EN-Wortlaut; Empfehlung C bleibt |
| 279 | EN „sucking up“ zu salopp, DE sitzt, nur EN | W1_SCHM_PIX_0300_2 DE „Das ist keine Treue, das ist Anbiederung.“ trägt; die DE-Umformulierung glättet | Gemini hat recht | nur EN „toadying“, V_DE 1 → 0, Zeichen 179 → 66 |
| 293 | Vorschlag schwächt die Pointe und unterstellt frühere Mode | W1_WALD_PIX_0135_2; Vorschlag „hat nichts mehr mit Mode zu tun“ | Gemini hat recht | Geschmack, nicht umsetzen, 0 Takes |
| 294 | „definitely“-Tausch reiner Geschmack | zehn „definitely“ in W1 sind ein echter Übersetzer-Tic; C ist Feinschliff | Tabelle bleibt | keine |
| 287 | widerspricht der Linie zu 704 und 740 | Nr 704 („sunscreen“), 740 („grosses you out“), 741 („guy“) als Geschmack abgelehnt; „rooster“ ist gleich harmlos | Gemini hat recht | Geschmack, nicht umsetzen, V_EN 0 |
| 288 | „to go“ auch britisch geläufig | W1_TAV_MAX_1290; dieselbe Linie wie 704/740/741 | Gemini hat recht | Geschmack, nicht umsetzen, V_EN 0 |

## Durchgang 4: Abweichungen

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 345 | Widerspruch zu Nr 728: Küchen-Rückruf „I call that a bond“ würde zerrissen | FI_RAET_MAX_0140 und W1_STAB_MAX_0550 sagen beide „I call that a bond.“; Nr 728 behält das bewusst, Nr 345 ändert nur die Finalzeile | Gemini hat recht | nicht umsetzen (nur beide zusammen), V_EN 0 |
| 132 | Ersatzpool läuft in der Demo; gleiche Lesart wie Nr 26 (A) | `game/daten/raeume/prolog.json` und `welt-1.json` enthalten SYS_ERS_PIX_0180 im Pool PIX (25 Zeilen) | Gemini hat recht | Prio B → A |
| 133 | „I do not feel addressed“ im Demo-Kernpool | SYS_ERS_PIX_0280 im selben Pool in Prolog und Welt 1 | Gemini hat recht | Prio B → A |
| 461 | Untertitel nicht ohne Prio lassen | UI_SPIELUNTERTITEL steht auf Steam-Seite und Titelbild; „prüfen“ hat in der Tabelle nie eine Prio | teilweise | Aenderung: „vor der Steam-Seite entscheiden“ |
| 134 | Taschen-Überlagerung ist Teil der Demo, A | `spiel.gd` Z. 1567: Reisetasche packen nur in den Zwischenspielen; Wahlfächer öffnen erst nach Welt 1 (Rätseldatei Schritt 5). In der Demo nicht zu sehen | Tabelle bleibt | keine |
| 135 | „Click again“ sehen Controller-Spieler in der Demo | UI_MENUE_HAUPTMENUE_SICHER EN „Click again: …“ in `pausemenue.gd`; Nachbarabfrage sagt „Select“ | Gemini hat recht | Prio B → A |
| 357 | „Help paw“ ist Glossarbruch in der Demo-Oberfläche | Glossar Z. 61: „Pfote (Hilfe) = Paw“; UI_PFOTE „Help paw“, UI_STEUERHILFE_PFOTE „Paw at the top right“ | Gemini hat recht | Prio C → A |
| 354 | „Licenses“ im Demo-Menü, A | bestätigt, aber reine Schreibung | teilweise | Prio C → B |
| 356 | Barrierefreiheits-Option falsch beschrieben, A | UI_OPT_FARBENBLIND_HILFE „Speaker names in speech bubbles“ gegen DE „vor jeder Sprechblase“: ungenau, nicht irreführend | teilweise | Prio C → B |
| 360 | „CapsLock“, „PageUp“ in der Demo, A | bestätigt, kosmetisch | teilweise | Prio C → B |
| 332 | „Wheel of Fortune“ ist geschützter Titel, Glossar schließt ihn aus, B | Glossar Z. 69 ausdrücklich; W4_GLUE_MAX_0420 „The wheel of fortune.“ gesprochen nicht von Großschreibung zu unterscheiden | Gemini hat recht | Prio C → B |
| 457 | DE „das Drehbuch beim Erzähler“ ist klar, nur EN irreführend, B | W4_HINT_PIX_0180 DE nennt den Ort; EN „use the script on the narrator“ klingt nach Inventar-Kombination. Hilfe-Pfote muss eindeutig sein | Gemini hat recht | berechtigt, umsetzen B, nur EN, V_DE 0 |
| 329 | „I was not the biscuit tin“ ist Sinnfehler, B | W4_PIXM_PIX_0050_2 EN bestätigt | Gemini hat recht | Urteil berechtigt, Prio B |
| 330 | Hinweis „from the front“ leitet räumlich fehl, B | W4_HINT_PIX_0910 EN „from the front. Meaning from before. You need a button …“: der zweite und dritte Satz stellen die Richtung klar, Wortspiel geht verloren, Hinweis bleibt brauchbar | Tabelle bleibt | keine |
| 370 | Dachbalken in Welt 1 auf A, Rest B; „Noticeboard“ weicht von UI_OBJ_DORFBRETT ab | UI_OBJ_DORFBRETT EN „Notice board“, Vorschlag für Pinnwand „Noticeboard“; „Lectern“ gegen W2_AGOR_MAX_0080 „speaker's platform“ bestätigt | teilweise | Prio C → B (nicht A), DORFBRETT auf „Noticeboard“ angleichen |
| 362 | „Glasses“ benennt Vorratsgläser falsch, B | UI_OBJ_GLAESER_AUF_DEM_REGAL „Glasses on the shelf“ gegen W3_KUCH_MAX_0700 „Jars with labels“ | Gemini hat recht | Prio C → B |
| 363 | „Rival contestant“ erfindet einen Gegner, B | UI_OBJ_WETTKANDIDAT bestätigt | Gemini hat recht | Prio C → B |
| 364 | Duplikat zu Nr 114 (B) | Nr 114 Text_IDs: „W2_NIL_HER_0975; UI_ZIEL_W2_R3B“, gleiche Änderung | Gemini hat recht | Prio C → B, Aenderung „Duplikat, mit Nr 114 erledigt“ |
| 785 | widerspricht Nr 271 | Nr 785 sagt „nur zusammen mit den Sprechzeilen, sonst keine Änderung“; genau das tut Nr 271. Kein Widerspruch, keine doppelten Kosten (785 hat 0 Takes) | Tabelle bleibt | keine |
| 784 | Doppelzählung mit Nr 451 | 784 lehnt Geminis „Rewire“ ab, 451 behandelt Codex' „switch“; zwei Vorschläge zur selben ID, keine doppelten Kosten | Tabelle bleibt | keine |
| 758 | Begründung „Pixel sagt auch sonst TV“ falsch | Alle Pixel-EN-Zeilen durchsucht: „TV“ außer in Eigennamen (TV guide, Midnight TV) nur P0_HINT_PIX_0235 und W1_THRO_PIX_0590, die Nr 96 und Nr 286 ändern | Gemini hat recht | Urteil falsch → Geschmack, Begründung berichtigt; nicht umsetzen bleibt |
| 361 | mit DE-Großschreibung in P0_DACH_OPA_0080 zusammen, B | siehe Nr 708 | Gemini hat recht | Prio C → B, P0_DACH_OPA_0080 (DE, nur Untertitel) ergänzt |
| 317 | Zielsatz in W3_HINT_PIX_1410_2 wortgleich vertont, Audio wiederverwenden | 1410_2 EN „… He just needs a reason to wake up.“ ist Pixel, vertont; 1415_2 nach Änderung identisch | teilweise | V_EN 1 → 0 (Audio und Mundkurve kopieren); Prio C bleibt, Geminis B ist für „it/he“ zu hoch |
| 333 | Vorschlag bleibt holprig und übernimmt den Zeitfehler | W4_STUD_MAX_0270 EN „nobody hears it, probably for years now“: mit „for years now“ verlangt Englisch Perfekt | Gemini hat recht | Aenderung auf Geminis Fassung, Zeichen 105 → 113 |
| 321 | „L-A-T-E-R“ ist Geschmack | W4_HALL_MAX_0220 EN „L-A-T-E-R.“; „Later.“ ist ein natürlicher Abschied; 0120 „H-O-W D-O Y-O-U K-N-O-W.“ lässt ebenfalls „that“ weg. 1 Take plus Animationsprüfung | Gemini hat recht | Geschmack, nicht umsetzen |
| 338 | W4_FERN_MAX_0200 gehört nicht zum Friedhof; 4 Takes für „offenbar“ | FERN_0200 steht in der Fernsehzeitschrift; im Friedhof sind es zwei „offenbar“ (FRIE_0180, 0190), nicht drei hintereinander | Gemini hat recht | Geschmack, nicht umsetzen, 0 Takes |
| 339 | „Honestly“ Geschmack, inkonsequent zu Nr 759 | Max hat in W4 viermal ein frei eingefügtes „Honestly“ (FERN_0210, SAV_0140, FRIE_0200_2, HALL_0340); Nr 759 ist eine einzelne Pixel-Zeile. Echter Tic, C | Tabelle bleibt | keine |
| 340 | Befund überzeichnet, Geschmack | ZS2_DACH_PIX_0570, 0580, 0596, 0670 sagen alle „vermutlich“ über die Zukunft im selben Pack-Bildschirm; dass 0580 „dort“ statt „In der Zukunft“ sagt, ändert das Muster nicht | Tabelle bleibt | keine |
| 347 | Vorschlag glättet Pixels Zeile | FI_RUF_PIX_0230_2 „Ich sage es fürs Protokoll, und das Protokoll vergisst nichts.“; ZS1_DACH_PIX_0324 liegt weit weg, der Rahmen ist Pixels Stimme | Gemini hat recht | Geschmack, nicht umsetzen, 0 Takes |
| 452 | drei „glaub ich“ normal; Vorschlag „Ich wette“ dupliziert 0745 | Die Tabelle warnt in der Aenderung schon vor „wetten?“ in W3_KUCH_MAX_0745; „prüfen“ lässt die Entscheidung beim Entwickler | Tabelle bleibt | keine |
| 453 | konsistente Figurenstimme | W4_FABR_PIX_0250_2 und W4_HINT_PIX_0140_2 nutzen beide „ungern so deutlich“; Geschmack, bereits „prüfen“ | Tabelle bleibt | keine |
| 459 | Pointe funktioniert | SYS_ERS_PIX_0210_2; Geschmack, bereits „prüfen“ | Tabelle bleibt | keine |
| 460 | Original besser als Vorschlag | SYS_WDH_MAX_0120 und 0160 (Ungeduld/Geduld); Geschmack, bereits „prüfen“ | Tabelle bleibt | keine |
| 325 | 1 Take für ein „of“ lohnt nicht | W4_STUD_PIX_0440_2; „admitting of it“ hieße obendrein „zulassen“ (admit of), der Vorschlag ist selbst schief | Gemini hat recht | Geschmack, nicht umsetzen, 0 Takes |

## Lücken

| Nr | Gemini sagt (kurz) | Prüfung am Material (Beleg) | Urteil | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| NEU (D3) | W1_LUFT_MAX_0160 „Kidnapped looks different.“ ist Lehnübersetzung, Demo | EN „… moving box under her arm. Kidnapped looks different.“ / DE „Entführt sieht anders aus.“ Verständlich, deutsche Bauweise, kein schwerer Fehler. Die Zeile steckt schon in Nr 271 | teilweise | neue Zeile: umsetzen C, nur zusammen mit Nr 271 (0 zusätzliche Takes) |
| keine (D3) | „four fields“ im Paradeplan weckt Spielfeld-Assoziation | W2_PARA_ZER_0040_2 „Here is the plan, four fields. Fill them.“: „fields“ ist der übliche Begriff für Formularfelder, „Fill them“ macht das eindeutig | Tabelle bleibt | keine |
| keine (D3) | „I saw you seeing it.“ ungrammatisch | W2_PARA_PIX_0210_2 DE „Ich habe gesehen, wie du sie gesehen hast.“: Wahrnehmungsverb mit -ing ist korrekt, die Doppelung ist die Pointe; Geminis „notice“ zerstört sie | Tabelle bleibt | keine |
| NEU (D4) | ZS2_DACH_OPA_0620 „who knows everything better“ ist Lehnenglisch | EN „There's a … lady there who knows everything better.“ bestätigt; keine Tabellenzeile nennt die ID; vertont (1 Take) | Gemini hat recht | neue Zeile: berechtigt, umsetzen B, EN „… who thinks she knows best …“, V_EN 1 |
| keine (D4) | W4_HALL_AGE_0470 „Don't report to me.“ falscher Freund | FBI-Agent: „Don't report to me. I'm not here.“ liest sich im Agenten-Klamauk als „ich bin nicht Ihr Vorgesetzter, ich bin gar nicht da“; trägt | Tabelle bleibt | keine |

## Zählung

Durchgang 3, 34 Abweichungen: Gemini hat recht 20, teilweise 7, Tabelle bleibt 7.
Durchgang 4, 34 Abweichungen: Gemini hat recht 18, teilweise 6, Tabelle bleibt 10.
Zusammen 68: Gemini hat recht 38, teilweise 13, Tabelle bleibt 17.
Lücken: 5 genannt, 2 übernommen (1 berechtigt, 1 teilweise), 3 abgelehnt.

Wirkung auf die Tabelle (umsetzen, vorher → nachher): Prio A 28 → 44 Zeilen, Aufnahmen A DE 1 → 2, EN 3 → 23, Zeichen 377 → 2.041. A und B: 135 → 155 Zeilen, DE 18 → 18, EN 98 → 103. Alles „umsetzen“: 370 → 367 Zeilen (zwei neue), DE 66 → 61, EN 215 → 206, Zeichen 23.440 → 22.059. „prüfen“ 91 → 89, „nicht umsetzen“ 325 → 332.

## Fazit

Geminis stärkster Punkt hält: Die Tabelle behandelt bei Sprache nur den Prolog als Demo, obwohl Welt 1 dazugehört und sie bei Grafik selbst so rechnet; dazu kommen vier noch unvertonte Welt-1-Zeilen, die vor der Erstvertonung kostenlos zu korrigieren sind. Ebenso richtig sind die Abgleichfehler (Küchen-Rückruf Nr 345 gegen Nr 728, Duplikat Nr 364, Nr 295 neben Nr 110, „bag“ in Nr 442 neben Nr 96) und ein Teil der überflüssigen Takes für Geschmacksfunde. Daneben liegt Gemini dort, wo es Demo-Bezug oder Fehler behauptet, die das Material nicht trägt (Taschenhilfe nur in Zwischenspielen, „Fahr.“, „fields“, „seeing“, „report to“), und bei Prio-Forderungen für reine Kosmetik in der Oberfläche.
