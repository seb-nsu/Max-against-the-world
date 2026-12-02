# Kontrollpunkte Welt 2 (pr-w2, Cloud-Lauf ab 25.11.2026)

Alle Stände stammen aus dem Lauf `pr-w2-haupt`: Anfang ist `kontrollpunkte/welt-1/welt1_ende.json` (echter Endstand von Welt 1), danach nur echte Klicks (Fernsteuerung ohne Testmodus). Befehlsfolge: `belege/pr-w2/loesungsweg.txt`. Benutzen: Datei nach `ORDNER/staende/` kopieren, `stand holen NAME`. Beim Zurückspringen die Fernsteuerung neu starten (siehe `../ACHTUNG-stand-holen.md`).

| Name | Raum | Gelöst / Zustand | Inventar Max | Entstanden |
| --- | --- | --- | --- | --- |
| `w2_00_anfang` | nil_delta | = `welt1_ende`, nichts gelöst | thunfischdose, PixelFeld, notizbuch, socke, kochloeffel, dosenoeffner, handy, kaugummi, kugelschreiber | `stand holen welt1_ende` |
| `w2_01_nach_R1` | nil_delta | R1 (Fähre frei), Fährmann ganz befragt (Baustein „stirbt“) | wie oben | Pixel: Klick Fähre |
| `w2_02_thron_anfang` | thronsaal_ramses | R1; alle 7 Bausteine aus dem Ansehen; Papyrusblatt; Steinmetz befragt; Thronsaal erstmals betreten | + papyrusblatt | Klickweg |
| `w2_03_vor_R2a` | thronsaal_ramses | Schreiber befragt, Inschrift gelesen, zwei falsche Sätze gelegt | + bildtafel | Klickweg |
| `w2_04_nach_R2a` | thronsaal_ramses | R1, R2a | – bildtafel | Mann, Katze, Pharao, Ohr |
| `w2_05_vor_duell` | thronsaal_ramses | R1, R2a, Sobek folgt (`W2_SOBEK_FOLGT`) | wie oben | Pixel: Klick Sobek im Nil-Delta |
| `w2_06_duell_gefolge` | thronsaal_ramses | Duell läuft, Gefolge gezeigt | wie oben | Pixel: Klick Hofkater |
| `w2_07_duell_vor_wunder` | thronsaal_ramses | Duell: Opfergabe und Gefolge | wie oben | Thunfischdose auf Hofkater |
| `w2_08_nach_audienz` | thronsaal_ramses | R1, R2a, R2b, Audienz; Baustein „sonne“ | – kaugummi | Kaugummi auf Kaugummi |
| `w2_09_kueche_anfang` | palastkueche | wie oben, Küche erstmals betreten | wie oben | Klickweg |
| `w2_10_kueche_zutaten` | palastkueche | Nebet befragt; Brot, Datteln, Zwiebel, Traubensaft genommen | + brot, datteln, zwiebel, traubensaft | Klickweg |
| `w2_11_fladen_fertig` | palastkueche | Fladen mit Kruste | – brot, datteln, zwiebel; + fladen | Datteln auf Brot, Zwiebel auf Fladen, Fladen in den Ofen |
| `w2_12_nach_R4` | palastkueche | R1, R2a, R2b, R4 | – fladen; + olivenoel | Fladen auf Nebet |
| `w2_13_sphinx_anfang` | sphinx | wie oben, Pharaonenteller genommen, Sphinx erstmals betreten | + pharaonenteller | Klickweg |
| `w2_14_nach_R8` | sphinx | + R8 (Wort Handy), Konter 1 bis 3 | + schriftrolle | Sphinx Option 0250 |
| `w2_15_vor_erster_fahrt` | nil_delta | wie oben, am Steg | wie oben | Klickweg |
| `w2_16_olympia_steg` | faehrsteg_olympia | erste Fahrt gemacht, Traubensaft ist Essig | wie oben | Flusskarte „Fährsteg Olympia“ |
| `w2_17_agora_anfang` | agora | Agora erstmals betreten, mit niemandem geredet | wie oben | Klickweg |
| `w2_18_nach_R9` | agora | + R9 (Konter 4, 5) | wie oben | Menge, Option 0420 |
| `w2_19_buero_anfang` | startbuero | + Cicero befragt (`W2_CICERO_FORDERUNG`), Baustein „blau“, Konter 6 und 7 (Tonne), Brian befragt; Büro erstmals betreten | wie oben | Klickweg |
| `w2_20_buero_formular` | startbuero | Beamte befragt, Hermes im Büro, leeres Formular | + leeres_formular | Klickweg |
| `w2_21_rundschreiben` | startbuero | + R3a (Weg A) | – kugelschreiber, leeres_formular; + rundschreiben | Kugelschreiber auf Formular |
| `w2_22_nach_R3` | startbuero | + R3b, Sandalen | – rundschreiben; + startpass, sandalen | Rundschreiben auf Beamter 1 |
| `w2_23_oel_sandalen_aegypten` | palastkueche | **Nachspiel-Sitzung** (frischer Prozess, Lösungsweg von `welt1_ende`): R1, R2a, R2b, R3a, R3b, R4, R8, R9; Sandalen geölt; Opas Papyrus. Weniger Bausteine (stirbt, klingelt, leuchtet, sonne, schreibt), Konter 1–7. Nie angesprochen: Steinmetz, Brian, Leonidas, Hieron, Archimedes | 15 Teile | Lösungsweg Blöcke 1–4 |
| `w2_24_hafen_anfang` | hafen_syrakus | erste Ankunft in Syrakus (`W2_FAHRTEN = 3`) | wie oben | Flusskarte „Hafen Syrakus“ |
| `w2_25_werkstatt_anfang` | werkstatt | Werkstatt erstmals betreten, vor dem Gespräch mit Hieron | wie oben | Klickweg |
| `w2_26_vor_R5_21_teile` | werkstatt | Krone und Goldbarren von Hieron; Waage, Messbecher, Brennspiegel, Essigkrug genommen. **21 Teile: Messbecher, Brennspiegel, Essigkrug liegen rechts außerhalb des Bildes (R5-W2-17)** | + krone, goldbarren, waage, messbecher, brennspiegel, essigkrug | Hieron Option 0470 |
| `w2_27_nach_R5` | werkstatt | + R5, Trainings-Szene gelaufen | – krone, goldbarren (19 Teile) | Krone, Messbecher, Barren, Messbecher auf die Badewanne |
| `w2_28_stadion_vor_tag1` | stadion | Lauf A (21 Teile gesammelt): R5 gelöst, Stadion erstmals betreten, vor der Startlinie | 19 Teile | Klickweg |
| `w2_29_nach_tag1` | stadion | Lauf A: Tag 1 gelaufen (R12). **Leonidas steht bei x −80 außerhalb des Raums (R5-W2-24); Wurfscheibe und Schallplatte rechts außerhalb der Leiste** | + schallplatte, wurfscheibe; – sandalen | Startlinie, Hebel mit Pixel im Korb |
| `w2b_07_nach_tag1_leonidas_weg` | stadion | **Lauf B** (Lösungsweg Blöcke 1–6 von `welt1_ende`, nur Pflicht-Gegenstände, 13 Teile): R1–R5, R8, R9, R12 gelöst, Hermes verhört. Leonidas bei x −80: R7 nicht lösbar | 13 Teile | Lösungsweg |
| `w2b_05_vor_tag1` | stadion | Lauf B: R1–R5, R8, R9 gelöst, Sandalen geölt, vor der Startlinie (Leonidas noch da) | 12 Teile | Lösungsweg Blöcke 1–6 ohne die letzten drei Zeilen |
| `w2b_09_nach_R6a_16_teile` | agora | Lauf B: Tag 1 mit großzügiger Wertung, Hermes befragt, R6a gelöst. **16 Teile, Feigensetzling unter der Pfote** | + sandale, brians_schild, feigensetzling | Pixel: Säule mit Adler; Max: Sandale auf sich selbst |
| `w2b_10_werkstatt_archimedes_weg` | werkstatt | Lauf B: + Tiro befragt, Feigen gepflückt (Fahrt nach Syrakus). **Archimedes steht bei x 720 außerhalb der Werkstatt (R5-W2-28)** | + feigen (17 Teile) | Klickweg |
| `w2b_12_drei_befragt_haufen` | sphinx | Lauf B, weitester erreichbarer Stand: + R6b (Feigen beim Fächerwedler), Opas Papyrus, Tiro und Sphinx befragt, „Haufen“ vom Steinmetz (ohne Entwurf). Offen und nicht lösbar: R7 (Leonidas fehlt), R10a (Archimedes fehlt) | 18 Teile | Klickweg |
| `w2b_zs2_gepackt` | dachboden | Zwischenspiel 2 (über `start zs 2` aus `w2b_12…` begonnen): Ankunftsszene gelaufen, Tasche gepackt (Olivenöl, Sandale), vor dem Drehknopf | thunfischdose, notizbuch, kochloeffel, olivenoel, sandale + Reste aus Welt 2 (startpass, messbecher, brians_schild, feigensetzling, opas_papyrus, haufen), die erst beim Drehen verschwinden | „Fertig gepackt“ |
| **`welt2_ende`** | unterstadt_strasse | **Erster freier Moment in Welt 3. ACHTUNG, kein voller Endstand:** Welt 2 ist mit echten Klicks nicht zu beenden (R5-W2-17, -24, -28). Dieser Stand ist echt gespielt bis nach Tag 1 (R1–R6b, R8, R9, R12 gelöst; R7, R10, R11, R13 offen), dann `start zs 2`, Zwischenspiel 2 mit echten Klicks (Tasche: Olivenöl und Sandale), Drehknopf. Für Welt 3 stimmt das Inventar (thunfischdose, PixelFeld, notizbuch, kochloeffel, olivenoel, sandale; Fundkiste: Reisetasche, Eimer, Ziegenfell-Vorleger, Zeugnis, Socke, Dosenöffner, Handy, Schriftrolle, Schallplatte, Wurfscheibe), die Schalter von Welt 2 nicht (kein goldener Sack, `W2_R07`, `W2_R10`, `W2_R11`, `W2_R13` nicht gelöst) | 6 Teile | `start zs 2`, Reisetasche, Drehknopf |

## Lauf c (Teil 2, ab 25.11. abends): hinter umgangenem Blocker (R5-W2-24/-28)

Lauf `pr-w2-c`: frischer Prozess, `stand holen welt1_ende`, Lösungsweg Blöcke 1 bis 6 mit echten Klicks. **Umgehung, sonst nichts:** Archimedes und Leonidas je einmal mit `lies` an ihren Soll-Platz gestellt (Befehle in `notizen/pr-w2.md`, Teil 2 B). Alle Stände mit `u` im Namen tragen diese Umgehung; die richtige Position ist im Raumzustand gespeichert und bleibt nach Laden und Neustart. Wegen R5-W1-34 hängen nach Neustart und Laden die Gespräche mit Figuren, mit denen schon geredet wurde (hier: Fährmann, Schreiber, Nebet, Sphinx, Cicero, Grieche, Hieron, Leonidas; ab `w2c_13u` auch Archimedes).

| Name | Raum | Gelöst / Zustand | Inventar Max | Entstanden |
| --- | --- | --- | --- | --- |
| `w2c_05u_archimedes_zurueckgestellt` | werkstatt | R1–R5, R8, R9 gelöst; Archimedes steht wieder bei (300, 300) | 12 Teile | nach der Trainingsszene, Umgehung Archimedes |
| `w2c_07u_leonidas_zurueckgestellt` | stadion | + R12 (Tag 1, alle Bestleistungen, Schallplatte und Wurfscheibe); Leonidas wieder bei (960, 300) | 13 Teile | Umgehung Leonidas |
| `w2c_08u_leonidas_hermes_befragt` | stadion | + Leonidas und Hermes befragt | 13 Teile | Klickweg |
| `w2c_13u_alle_vier_befragt_R6b` | sphinx | + R6a, R6b, R10a (Grabstein im Inventar), alle vier befragt | 18 Teile (Grabstein nur über x 636–639 anklickbar) | Klickweg |
| `w2c_17u_vor_finaltag` | stadion | + R10b, R7 (Tiro angeklagt, Diskus); einmal falsch angeklagt (Sphinx) | 18 Teile | Klickweg |
| `w2c_18u_nach_R13_plan_ausserhalb` | stadion | + R13 (Finaltag, Fünfkampf). **Paraden-Plan bei x 702 außerhalb des Bildes, R11a mit echten Klicks nicht startbar (R5-W2-17)**; Hermes steht falsch bei (865, 305) | 20 Teile | Klickweg |

## Endstand hinter den Blockern (Lauf e, 2.12.2026)

Lauf `pr-w2-e`: frischer Prozess, `stand holen c_18u_nach_R13_plan_ausserhalb` (= `w2c_18u…`), dann echte Klicks bis Welt 3.

| Name | Raum | Gelöst / Zustand | Inventar Max | Entstanden |
| --- | --- | --- | --- | --- |
| `w2e_02u_nach_R11a` | stadion | + R11a (Parade geplant, Brennspiegel dabei), Essigkrug ist Wein | 22 Teile | Klickweg, Leiste verschoben (siehe unten) |
| `w2e_03u_zs2_ankunft_im_spielfluss` | dachboden | Welt 2 ganz gelöst (R11b, `W2_GESCHAFFT`), Zwischenspiel 2: Ankunftsszene gelaufen, Goldener Sack abgegeben, vor dem Packen | 20 Teile | Wein auf Ramses, Szene im Lesetempo |
| **`welt2_ende_umgangen`** | unterstadt_strasse | **Erster freier Moment in Welt 3, im Spielfluss erreicht.** Alle Rätsel von Welt 2 gelöst (R1 bis R13, R6a/R6b, alle fünf Bestleistungen, Wunderdinge: Handy abgegeben). Gepackt: Olivenöl, Sandale | thunfischdose, PixelFeld, notizbuch, kochloeffel, olivenoel, sandale | „Fertig gepackt“, Drehknopf |

**Unterschied zu `welt2_ende`:** Gleicher Raum und gleiches Inventar. `welt2_ende` kam über `start zs 2` aus einem Stand, in dem R7, R10, R11 und R13 offen waren. `welt2_ende_umgangen` ist ein durchgespielter Stand: Die Schalter `W2_R07`, `W2_R10_A/B`, `W2_R11_A/B`, `W2_FINALTAG_GELOEST`, `W2_GESCHAFFT`, die Bestleistungen Speer, Diskus und Ringen und `ZS2_MITBRINGSEL_ABGEGEBEN` sind gesetzt; der Olivenkranz liegt in der Fundkiste.

**Umgehungen in diesem Stand (genau diese drei, sonst nur echte Klicks):**
1. Archimedes zurückgestellt (R5-W2-28): `lies [C.get_character("Archimedes").set("position", Vector2(300,300)), C.get_character("Archimedes").sync_buffered_position()]`, einmal.
2. Leonidas zurückgestellt (R5-W2-24): `lies [C.get_character("Leonidas").set("position", Vector2(960,300)), C.get_character("Leonidas").sync_buffered_position()]`, einmal.
3. Inventarleiste verschoben (R5-W2-17), nur für die Klicks auf Paraden-Plan und Essigkrug, die sonst außerhalb des Bildes liegen: `lies T._leiste_finden().box.set_position(Vector2(-200, 0))` bei aufgeklappter Leiste, danach echter Klick auf den Gegenstand. Hält nur bis zum nächsten Zuklappen. Nichts am Spielzustand gesetzt.
