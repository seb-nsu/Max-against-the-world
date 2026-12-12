# Nachlese D1 bis D4: Geminis Nebenpunkte gegen die Tabelle

Grundlage: `gemini_re1.txt` (drei Response-Blöcke), `gemini_re2.txt` (ein Block), `gemini_re3.txt` (zwei Blöcke mit Inhalt, eine Rückfrage). Gesammelt sind alle Punkte, die einen Fehler nennen und nicht schon als eigene Abweichung oder Lücke abgeglichen wurden: Nebenbemerkungen in Abweichungen, Zusammenfassungen und Nachträgen, weitere betroffene IDs, Widersprüche zwischen zwei Durchgängen. Abgeglichen gegen die aktuelle `ALLE_FUNDE.csv` (790 Zeilen, Spalte Gegenpruefung), `abgleich_D1.md`, `abgleich_D2.md`, `abgleich_D34.md` und `gegenpruefung_einarbeiten.py`.

Wichtig für den Abgleich: Beim Einarbeiten wurden die beiden D2-Lücken als Doppel übersprungen (Zeldina = Nr 787, Büroturm = Nr 75). Was nur in diesen übersprungenen Zeilen stand (W1_TURM_MAX_0110, W1_SMAU_MAX_0110, der Kalle-Punkt), ist damit nicht in der Tabelle. Außerdem haben D1 und D2 für zwei Funde gegensätzliche Lösungen in verschiedene Zeilen geschrieben (243/248, 246/266).

| Antwort | Punkt (kurz, mit Zeilen-IDs) | schon erfasst? (wo) | Prüfung am Material | Urteil | Verbleib |
| :--- | :--- | :--- | :--- | :--- | :--- |
| re1, Nr 69 | W1_HINT_PIX_0930 („Zeig der Maklerin Moderworts Steckbrief“) nach dem Umbau gegenprüfen | nein | hilfe_pfote_2_welt-1.md R9: 0930 ist Stufe 3 und folgt auf Stufe 2; ohne Steckbrief kommt vorher die neue 0925 mit dem Fundort am Dorfbrett. Kein Fehler. | Tabelle bleibt | Prüfvermerk in Nr 69 Aenderung |
| re1, Nr 407 | FI_RIEG_MAX_0155 bei Umsetzung aus dem Deckblatt in Nr 21 nehmen | ja, Nr 407 Aenderung | 0155 ist die Zeile mit „It's dangerous to go alone“ (7_FI_de_en.csv), Nr 21 nennt sie im Deckblatt | erfasst | keine |
| re1, Nr 391 | Formzusätze UI_W3_BUCHSE_*, W3_HINT_PIX_0740, 3_welt_3.md, 5_steam_seite.md mitändern | ja, abgleich_D1 Nr 391 (Folgen ergänzt, Formzusätze als Design verworfen) | | erfasst | keine |
| re1, Nr 234 | 0760 bleibt brauchbar, 0750 nach Maßstab Nr 527 | ja, abgleich_D1 Nr 234 | | erfasst | keine |
| re1, Nr 72 | Alternative: 0302 per Code nach W2_R08_GELOEST verzweigen | ja, abgleich_D1 Nr 72 (allgemeine Fassung gewählt) | | erfasst | keine |
| re1, Nr 92 | Nr 92 in Nr 74 aufgehen lassen, Quelle in Nr 74 auf „beide“, 2_welt_2.md (R11a, Inventar Brennspiegel) als betroffene Doku | teilweise: Code und Aufwand in Nr 92 bereinigt (D1), Quelle und Doku fehlen | Nr 74 Befund sagt selbst „Deckt sich mit Codex Auftrag 1, Änderung 5“, Quelle steht auf Gemini. 2_welt_2.md Z. 87: „den Brennspiegel muss Max dafür aus der Werkstatt mitgebracht haben“, Z. 219 Inventar „Paraden-Plan, Feld 2“; beides widerspricht der Änderung aus Nr 74. | Gemini hat recht | Nr 74: Quelle beide, Aenderung und Code um Doku ergänzt |
| re1, Nr 440 | Quelle in Nr 389 auf „beide“ setzen | nein (D1 hat nur Code und Aufwand in Nr 440 bereinigt) | Nr 389 Quelle „Codex“, Nr 440 (Gemini) nennt denselben Kern | Gemini hat recht | Nr 389 Quelle beide |
| re1, Nr 683 | ElevenLabs aus 5_steam_seite.md streichen | ja, Nr 788 | | erfasst | keine |
| re1, Nr 462 | Opa Konrad (Doc Brown, Bienlein) fehlt im Rechtscheck | ja, Nr 462 (umsetzen A, Register-Nachtrag) | | erfasst | keine |
| re1, Nr 546 | Reine Doku-Korrekturen (Nr 225, 242, 546, **560**) einheitlich einstufen | 225, 242, 546 ja; **560 nein** | Nr 560: Geschmack, nicht umsetzen, Aenderung aber „Wunderding-Tabelle in 2_welt_2.md auf Taschenlampe kürzen“. Der Doku-Teil (Handy: Fotoapparat oder Musik) ist laut Befund echt veraltet; 225, 242, 546 stehen in derselben Lage auf teilweise, umsetzen C, „Nur Doku“. | Gemini hat recht | Nr 560: teilweise, umsetzen, C, Code Nur Doku |
| re1, Nr 390 | Einheitliche Zählregel für alle prüfen-Zeilen mit Textvorschlag | nein (D1 hat nur Nr 390 korrigiert) | Alle prüfen-Zeilen mit Text_IDs und 0 Aufnahmen durchsucht: 408 (Zeile entfällt), 435 (nur verschoben), 445 (gesungen), 461 (UI), 598 (erst Hörtest). Alle begründet, kein weiterer Zählfehler. | Tabelle bleibt | keine |
| re1, Nr 229/233 | Einheitliche Linie ohne Neuvertonung für alle „Stufe 1/2 zu deutlich“-Funde | ja, abgleich_D1 (232, 241, 399, 401, 527 angeglichen) | Rest durchsucht: Nr 231 ändert Stufe 3 (0530_2 verrät die Pointe, 0530 ist unklar), andere Lage | erfasst | keine |
| re1, Nr 224 | Falls umgesetzt: Prio C für Welt 1 (Demo) ist inkonsequent, dann A | nein (D1 hat nur „nicht umsetzen“ abgelehnt) | W1_HINT_PIX_1030 auf Pflichträtsel R10 lässt die Ketchup-Quelle offen; Nr 69 und 70 (Pfote Welt 1 und Prolog) stehen nach dem Abgleich auf A, Nr 238 (Welt 3) auf B. | Gemini hat recht | Nr 224 Prio C → A |
| re1, Nr 230 | Codewege (Entwurf direkt freigeben, Wegweiser zu Cicero) | ja, abgleich_D1 Nr 230 | | erfasst | keine |
| re1, Nr 227 | 0232 behalten, Doppelklick und Ziehen wirken beide | ja, abgleich_D1 Nr 227 | | erfasst | keine |
| re1, Nr 400 | Alternative: per Code ohne R7 auf die Sonnenbrille verweisen | ja, abgleich_D1 Nr 400 (Textfassung gewählt) | | erfasst | keine |
| re1 Nr 243 gegen re2 Nr 248 | Kochlöffel mit W3_FREUND_0815: D1 (Nr 243) lehnt ihn vor dem Hilferuf ab, D2 (Nr 248) lässt ihn als Lösung zu und ändert dafür die Auflösung. Gemini bot zu 248 als erste Variante „erst nach 08/15s Einsatz mit 0160 quittieren, vorher Ersatzzeile“ an. | nein, Widerspruch zwischen den Zeilen | finale.gd `gegenstand_ofentuer` Z. 775 ff.: ein Zweig für beide Zeilen. 5_finale.md Schritt B: „Mit Roboter ist der Kochlöffel auf der Ofentür nur ein Kommentar“; weltdaten_6_finale.md: kochloeffel „nur ohne W3_FREUND_0815“. Der Auflösungsfehler aus Nr 248 entsteht erst, wenn man den Löffel mit Freund zulässt. | Gemini hat recht | Nr 243 Aenderung präzisiert (0160 erst nach gelöstem F1b), Nr 248 auf „siehe Nr 243“, Code und Aufwand dort |
| re1 Nr 246 gegen re2 Nr 266 | Geburtstagsspoiler in F2: D1 (Nr 246, umsetzen C) streicht 0200 und 0220, D2 (Nr 266, prüfen) schreibt dieselben Zeilen neu (3 DE / 3 EN) | nein, Widerspruch zwischen den Zeilen | hilfe_pfote_6_finale.md F2: 0200, 0210, 0220. Gemini selbst nennt im Abschlussnachtrag D1 „F2 allein mit FI_HINT_PIX_0210“ als Ausweg; der kostet nichts. | Gemini hat recht | Nr 266: nicht umsetzen, mit Nr 246 erledigt, Vertonung 0/0, Zeichen 0 |
| re1, Lücken 1, 4, 5 | Fehlende Raum-Voraussetzungen in den Weltdaten (R10/R10b, R13, R9) | ja, abgleich_D1 (verworfen: `status()` verlangt `war_in`) | | erfasst | keine |
| re2, Nr 655 | W3_KUCH_ORA_0270 bei Verlagerung anpassen | ja, abgleich_D2 Nr 655 (Verlagerung verworfen) | | erfasst | keine |
| re2, Nr 19 | Zweitvorschlag: Umfüllen (P0_INV_MAX_0072) erst nach P0_PIXEL_GEWECKT | ja, abgleich_D2 Nr 19 („nicht nötig“) | | erfasst | keine |
| re2, Nr 86 | P0_DACH_OPA_0845 um den Werbeblock-Satz ergänzen (W1_THRO_MAX_0600 setzt ihn voraus) | ja, abgleich_D2 Nr 86 (1310 und 1320 zusammen) | | erfasst | keine |
| re2, Nr 254 | Text steht auch auf der Zeugnis-Nahansicht | ja, abgleich_D2 Nr 254 (zeugnis.png, zeugnis_en.png) | | erfasst | keine |
| re2, Nr 248 | FI_HINT_PIX_0080 bis 0110 brauchen einen eigenen Lösungs-Schalter | über Nr 243 | Bei Löffel nur ohne Freund reicht FI_ROBOTER_DA für 0080/0100 (Nr 243); 0090/0110 gelten ohne Freund | erfasst | über Nr 243 |
| re2, Nr 663 | 0150 auf Milchpreise kürzen | ja, abgleich_D2 Nr 663 (verworfen, FI_RAET_PIX_0320 zitiert 0150) | | erfasst | keine |
| re2, Nr 432 / 83 | Folgezeilen FI_RAET_MAX_0175, W2_HINT_PIX_0232_2 | ja, abgleich_D2 | | erfasst | keine |
| re2, Nr 409 | Echte Entschärfung beträfe fünf Zeilen | ja, abgleich_D2 Nr 409 | | erfasst | keine |
| re2, Lücke 1 | Weitere Zeldina-Zeilen auf Goblin-Weg A vor R9: **W1_TURM_MAX_0110** („nicht mal Zeldina mit ihrem Karton“) und **W1_SMAU_MAX_0110** („Zeldina misst schon die Decke aus“) | nein: stand nur in der übersprungenen D2-Zeile, Nr 787 nennt nur 0040/0050 | welt-1.json: 0110 ist die Sperrzeile der Treppe vor R11b, Kronleuchter-Ansehen 0110 und 0115 (beide mit Zeldina) ohne Bedingung. R11b und Abstellkammern sind vor R9 erreichbar (abgleich_D1 Lücke 2, abgleich_D2 Lücke 1). | Gemini hat recht | Nr 787: IDs, Befund, Aenderung; Treppe mit vorhandener 0115, Kronleuchter mit neuer W1_SMAU_MAX_0108 (1 DE / 1 EN, 165 Zeichen) |
| re2, Lücke 1 | Auch W1_BERG_ZEL_0700, W1_TURM_ZEL_0030, 0260, W1_SMAU_ZEL_0580 bis 0600, W1_SMAU_MAX_0645, W1_SMAU_ZEL_0825 | nein | BERG_0700 (room_bergwerk.gd Z. 137), TURM_0030 (room_turmkeller.gd Z. 166), TURM_0260 (hotspot_kammertuer.gd Z. 27) werden nur angehängt, wenn Zeldina folgt; SMAU_0580 bis 0600 nur beim Kronleuchter an Zeldina (R12, braucht R9), 0645 nach dem Ei, 0825 nach R12. Kein Fehler. | Tabelle bleibt | im Befund von Nr 787 vermerkt |
| re2, Lücke 2 | Sphinx-Softlock, W2_NIL_MAX_0400 überspringt den Fährmann | ja, abgleich_D2 (verworfen) | | erfasst | keine |
| re2, Lücke 3 | FI_KEKSE_DABEI wird laut Welt-3-Skript schon in Welt 3 gesetzt | als Spielfehler verworfen (abgleich_D2); Doku-Rest nicht erfasst | 4_welt_3.md Z. 269: W3_APO_MOR_0420 „Schalter FI_KEKSE_DABEI gesetzt“, Z. 1131: W3_KERN_NAR_0440 „nur bei FI_KEKSE_DABEI … Schalter bleibt gesetzt“. Code: finale.gd Z. 965 ff. setzt den Schalter erst in `_aufloesung` nach `_hat("omas_kekse")`, welt_3.gd Kern-Tausch braucht nur omas_kekse; weltdaten_4_welt-3.md Z. 310 sagt dasselbe. Reiner Doku-Widerspruch wie Nr 225, 242, 546; er hat Gemini auf einen falschen Fehler geführt. | teilweise | NEU: Skript Welt 3 angleichen, C, Nur Doku |
| re2, Lücke 4 | Büroturm vor dem ersten Aufwachen (Softlock) | ja, Nr 75 (D2-Zeile als Doppel übersprungen) | | erfasst | keine |
| re2, Lücke 4 | W3_TERM_MAX_0380 nennt Kalle und Headset, bevor Max ihn kennt | nein: stand nur in der übersprungenen D2-Zeile; Nr 75 löst den Softlock anders (Wechsel im Turm erlauben) und lässt den Weg offen | welt_3.gd `_turm_terminal`: 0380 kommt erst nach dem Terminal-Gespräch, dort stellt sich Kalle mit Namen vor (W3_TERM_KAL_0060 „hier kalle“). Das Headset sieht Max erst in der Basis (W3_BAS_MAX_0030 „ein Typ mit Headset“). Der Name stimmt also, nur das Headset ist vorweggenommen. | teilweise | Nr 75 Aenderung: Folge vermerkt, hinnehmen, keine Aufnahme |
| re2, Zusammenfassung | Vorschläge überschreiten das Blasenlimit von 120 Zeichen | ja, abgleich_D2 (Maßstab 140, `MAX_BLASE`) | | erfasst | keine |
| re3, Nr 109 | Wortlaut für W1_HINT_PIX_1320, 0270 unvertont | ja, abgleich_D34 Nr 109 | | erfasst | keine |
| re3, Nr 718 | W1_THRO_ZEL_0040 mitändern | ja, abgleich_D34 Nr 718 | | erfasst | keine |
| re3, Nr 442 | Kleiderbügel-Kette vor P0_DACH_OPA_0810 | ja, abgleich_D34 Nr 442 | | erfasst | keine |
| re3, Nr 708 / 361 | P0_DACH_OPA_0080 „ewige“ klein, UI_OBJ_GOLDENE_FERNBEDIENUNG „Golden remote“ | ja, Nr 361 (Text_IDs und Aenderung) | 0080 DE schreibt „Goldene Fernbedienung“ schon groß | erfasst | keine |
| re3, Nr 370 | UI_OBJ_DORFBRETT „Notice board“ gegen Vorschlag „Noticeboard“ | ja, abgleich_D34 Nr 370 | | erfasst | keine |
| re3, Nr 357 | UI_STEUERHILFE_PFOTE_PAD „Help paw“ | ja, Nr 357 Text_IDs | | erfasst | keine |
| re3, Nr 360 | UI_TASTENAME_PAGEDOWN | ja, Nr 360 Text_IDs | | erfasst | keine |
| re3, Nr 135 | UI_MENUE_NEUES_SPIEL_SICHER sagt schon „Select“ | ja, abgleich_D34 Nr 135 | | erfasst | keine |
| re3, Nr 758 | Begründung „Pixel sagt auch sonst TV“ ist falsch | teilweise: Urteil und Aenderung berichtigt (D34), der **Befund** trägt den Satz noch | Nr 758 Befund wörtlich „Pixel sagt auch sonst ‚TV‘“; abgleich_D34 hat das nachgezählt und widerlegt | Gemini hat recht | Nr 758 Befund berichtigt |
| re3, Nr 785 / 784 / 364 / 345 | Doppelungen und Widersprüche zu 271, 451, 114, 728 | ja, abgleich_D34 | | erfasst | keine |
| re3, Nr 339 | Weitere „Honestly“, W4_HALL_MAX_0340 | ja, abgleich_D34 Nr 339 | | erfasst | keine |
| re3, Lücken D3/D4 | „fields“ samt UI des Paradeplans, „seeing“, W1_LUFT_MAX_0160, ZS2_DACH_OPA_0620, W4_HALL_AGE_0470 | ja: Nr 790, Nr 789, übrige verworfen (abgleich_D34) | | erfasst | keine |

## Zählung

- Punkte gesammelt: 46.
- Schon erfasst: 33 (davon 7 als begründet verworfene Lücken oder Gemini-Vorschläge).
- Nicht erfasst und geprüft: 13.
  - berechtigt (Gemini hat recht oder teilweise): 10 (Nr 74 Doku/Quelle, Nr 389 Quelle, Nr 560, Nr 224, 243/248, 246/266, Nr 787 Zeldina-Zeilen, FI_KEKSE_DABEI-Doku, Nr 75 Kalle, Nr 758 Befund).
  - kein Fehler: 3 (W1_HINT_PIX_0930, Zählregel prüfen-Zeilen, bedingte Zeldina-Zeilen); 0930 und die Zeldina-Zeilen als Prüfvermerk in Nr 69 und Nr 787.
- `aenderungen_nachlese.csv`: 30 Zellenänderungen in 11 bestehenden Zeilen, 1 neue Zeile (Zeilen 790 → 791).
- Wirkung: Prio A +1 (Nr 224 von C), umsetzen C +2 (Nr 560, neue Doku-Zeile), prüfen −1 (Nr 266 → nicht umsetzen). Vertonung: umsetzen +1 DE / +1 EN (W1_SMAU_MAX_0108 in Nr 787, Prio A); prüfen −3 DE / −3 EN (Nr 266); zusammen −2 je Sprache. Code und Aufwand von Nr 248 wandern in Nr 243.

## Fazit

Die meisten Nebenpunkte hatten die drei Abgleiche schon aufgefangen; neu sind vor allem Folgen der getrennten Bearbeitung. Zwei Fundpaare bekamen in D1 und D2 gegensätzliche Lösungen (Kochlöffel 243/248, Geburtstagsspoiler 246/266), und beim Einarbeiten gingen mit den übersprungenen D2-Lücken drei Details verloren (W1_TURM_MAX_0110, W1_SMAU_MAX_0110, der Headset-Satz). Die übrigen Korrekturen sind klein: zwei Quellen, eine Doku-Zeile mehr, Nr 560 und Nr 224 nach der Linie, die der Abgleich für ähnliche Zeilen schon festgelegt hatte.
