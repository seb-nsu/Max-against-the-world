[← Übersicht](../bericht.md)

# Animationen gesamt

## Einordnung

Sebastians Vorgabe: nicht nur Einbau und Sinn prüfen, sondern auch, ob eine Animation ruckelt, rund läuft oder sonstige Schwächen hat, und zwar bei allen Arten, nicht nur beim Gehen. Dafür gab es zwei eigene Durchgänge neben den Welt-Prüfern:

- **Durchgang A** liest den Bestand aus den Dateien: jede Animation jeder Figur mit Bildzahl, Dauer, Schleifennaht (letztes gegen erstes Bild), Sprüngen zwischen den Bildern und Größenwechseln.
- **Durchgang B** sieht jede Animation im laufenden Spiel in Spieltempo an: Einbau, Tempo gegen Schrittweite, Übergänge, Blickrichtung, und ob sie an der richtigen Stelle der Handlung läuft.

Was die Welt-Prüfer zu den Animationen ihrer Welt notiert haben, steht in den Kapiteln der Welten im Abschnitt „Animationen“. Was fertige Pakete und Werkzeuge von außen bringen könnten, steht im Kapitel [Externe Quellen und Werkzeuge](12-externe-quellen.md).

## Ergebnis in Kürze

**Bestand:** 81 Figurenbögen mit 508 Animationen (2247 Einzelbilder) und 125 Ambiente-Streifen. Im Spiel gerufen werden 423 Figuren-Animationen und 93 Streifen; 44 Figuren-Animationen sind gebaut und werden nie gerufen. Kein Aufruf im Code läuft ins Leere.

**Urteil aus den Dateien (Durchgang A), 467 Figuren-Animationen ohne Altfassungen:**

| Art | Animationen | läuft rund | brauchbar | schwach | entfällt |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gang und Fortbewegung | 59 | 34 | 19 | 6 | 0 |
| Geste (einmalig) | 192 | 40 | 145 | 7 | 0 |
| Reden | 85 | 32 | 39 | 9 | 5 |
| Schleife (Ruhe, Arbeit) | 50 | 18 | 26 | 6 | 0 |
| Stehen | 81 | 54 | 22 | 0 | 5 |
| **Summe** | **467** | **178** | **251** | **28** | **10** |

Ambiente, 93 genutzte Streifen: 79 laufen rund, 12 sind brauchbar, einer ist schwach, einer ein Standbild.

**Wie das zu lesen ist:** „Brauchbar“ heißt bei den Gesten meist: zwei bis vier Posenbilder (Stand, Zwischenpose, Pose) ohne weiche Übergänge. Das trifft 145 von 192 Gesten. Sie ruckeln nicht im engen Sinn, sie schalten um. Die Gänge der Menschen aus Meshy-Clip und Teile-Rig laufen rund; schwach sind die Gänge, die aus Stand-Bildern gebaut sind, und die der Tiere. Durchgang A sieht nur Einzelbilder und Messwerte; ob etwas im Spieltempo wirklich ruckelt oder rutscht, hat Durchgang B am laufenden Spiel entschieden.

**Die wichtigsten Funde aus den Dateien:**

1. **R5-AN-01:** Pixel ist beim Reden eine andere Zeichnung als im Sitzen. Bei jedem Satz wechselt der Kater sichtbar den Stil. Das betrifft eine Figur, die in jedem Abschnitt spricht; gemessen ist es an den Dateien.
2. **R5-AN-11:** In Welt 2 reden alle 21 Menschen über den Wechsel ganzer Posen statt über den Mund, fünf davon zwischen nur zwei Bildern. Die Mund-Schleife liegt noch als `talk_alt` im Bogen; die Behebung ist reine Datenarbeit.
3. **R5-AN-02:** Pixels Übergänge zwischen Sitzen und Stehen haben bis zu 43 % Größensprung und keine Zwischenposen.
4. **R5-AN-07:** Minkas Gang hat rosa Randpixel, und Stand und Gang blicken in verschiedene Richtungen.
5. **R5-AN-09:** Bei sechs Figuren passt die Schrittfolge rechnerisch nicht zum Lauftempo (Humbert, Waldemar, Rotkäppchen, XXL-Ziege, Fährmann zu schnelle Beine, Minka zu langsame). Das ist eine grobe Rechnung und als Verdacht zu lesen.
6. **R5-AN-12:** Beim Philosophen wechselt beim Reden das ganze Fass Farbe und Form.

Die Rangliste weiter unten nennt die zwanzig Animationen, deren Verbesserung am meisten bringt, mit dem, was jeweils gebraucht wird. Mehrere der vorderen Plätze brauchen keine neue Grafik: Pixels Reden und Stehen aus einem Bild, das Reden in Welt 2 über die vorhandene Mund-Schleife, die Gang-Tempi über Zahlen im Code, und die fertigen, nie gerufenen Bewegungen einsetzen.

## Das Gesamtbild aus den Welt-Durchgängen

**Die größte Schwäche ist nicht die Qualität der vorhandenen Animationen, sondern dass an den Schlüsselstellen keine läuft.** Das Muster M-05 im Kapitel Weltübergreifend zählt dreizehn Stellen, an denen die Handlung nur im Text steht: die Gesangsnummer am Zauberwald, die Besen im Turmkeller, das Finale im Thronsaal, Stadionlauf, Speerwurf und Parade in Welt 2, Opas Nachricht und das Déjà-vu in Welt 3. An mehreren davon liegt die passende Animation vor und wird in der Szene nicht benutzt.

**Wiederkehrende Mängel an vorhandenen Animationen**, soweit die Welt-Prüfer sie gefilmt haben:

- Sprünge ohne Zwischenpose und wechselnde Größe zwischen den Bildern (Pixels `aufwachen` mit drei Bildern, sein Sprung auf die Werkbank mit zwei verschiedenen Flugbahnen).
- Figuren, die ins Leere arbeiten (der Steinmetz meißelt ohne Stein, R5-W2-03).
- Abreise und Ankunft zwischen den Welten als bloße Kreisblende; niemand wird eingesaugt.
- Übergaben ohne Bewegung: Gegenstände wechseln nur im Text den Besitzer.

Die Tabellen „Kandidaten für bessere Animationen“ am Ende dieses Kapitels nennen je Stelle, was stört und was gebraucht würde.

## Durchgang A: Bestand und Ablauf aus den Dateien

### Kurzfassung

- **Bestand:** 81 Figurenbögen mit 508 Animationen (2247 Einzelbilder) und 125 Ambiente-Streifen, zusammen 633. Von den Figuren-Animationen sind 423 im Spiel gerufen, 44 gebaut und nie gerufen, 41 Altfassungen. Von den Streifen sind 93 genutzt, 26 durch eine `_v02`-Fassung abgelöst, 5 ungenutzt, 1 ist ein Ausschnitt fürs Layout.
- **Kein Aufruf läuft ins Leere:** Alle 658 Zeilen-IDs der Gesten-Tabellen, alle 83 Warte-Einträge und alle Läufer im Code finden ihre Animation. Alle Bogenmaße passen zum JSON, kein Bild ist leer (außer den fünf Stimmen-Bögen, gewollt).
- **Urteil über alle 467 Animationen im Spiel:** 178 laufen rund, 251 sind brauchbar, 28 schwach (22 davon im Spiel gerufen), 10 entfallen (Stimmen ohne Bild). Ambiente (93 genutzte): 79 rund, 12 brauchbar, 1 schwach, 1 Standbild.
- **Funde:** 0 kritisch, 8 wichtig, 9 kosmetisch. Die wichtigsten:
  1. `R5-AN-01`: Pixel wechselt bei jedem Satz die Zeichnung (Stand und Reden sind zwei verschiedene Kater).
  2. `R5-AN-11`: In Welt 2 reden alle 21 Menschen über einen Wechsel ganzer Posen statt über den Mund, fünf davon nur zwischen zwei Bildern. Die alte Mund-Schleife liegt noch als `talk_alt` im Bogen.
  3. `R5-AN-07`: Minka: Gang mit rosa Randpixeln und wechselnder Beinfarbe, Stand blickt in die andere Richtung als Gang und Putzen.
  4. `R5-AN-09`: Bei sechs Figuren passt die Schrittfolge rechnerisch nicht zum Lauftempo im Code (Humbert, Waldemar, Rotkäppchen, XXL-Ziege, Fährmann zu schnelle Beine; Minka zu langsame).
  5. `R5-AN-12`: Beim Philosophen wechselt beim Reden das ganze Fass Farbe und Form.

### Bestand

Vollständige Tabelle: `belege/an-a/bestand.csv` (508 Zeilen; Spalten Abschnitt, Figur, Animation, Art, erstes Bild, Bildzahl, Schritte, ms, Dauer, Schleife, Aufruf-Status, Aufruf-Art, Fundstellen, Vorgabe, **Urteil**, **Schwäche**, Herkunft des Urteils). Ambiente: `belege/an-a/ambiente.csv` (125 Zeilen, mit Bildzahl, Bildern je Sekunde, Ablauf, Räumen, Messwerten, Urteil, Schwäche). Zusammenfassungen: `bestand_zusammenfassung.md`, `bestand_je_figur.md`, `urteile_zaehlung.md`.

#### Die drei Abgleiche

1. **Im Code gerufen?** Gesucht über die Tabellen `ZEILE`, `RUHE`, `WARTEN` (`gesten_einsatz.gd`, `gesten_welt_1.gd` bis `gesten_welt_3.gd`; Kürzel je Welt aufgelöst), direkte Aufrufe (`geste`, `rede_geste`, `laufen_zu`, `_figur_laeuft`, `_figur_bild`, `springen_zu`), Namensmuster (`gehen_vorn` → `walk_d`, `gehen` ersetzt `walk`, Ersatzgänge `joggen`, `losrennen`, `heureka` …) und Varianten (`grafik_laden`). Ergebnis: 423 genutzt, 44 ungenutzt, 41 Altfassung (`*_alt`).
2. **In Gesten-Regie, Statusliste oder Skript verlangt?** 4 genutzte Animationen haben keine Vorgabe: Max `hexenschuss_gehen`, `nudeln`, `tippen`; Huhn `springen`.
3. **Verlangt, aber nicht vorhanden?** Kein Tabellen-Eintrag ohne Animation, kein Läufer ohne Gang. 12 Shot-IDs der Statusliste sind nicht im Spiel (`status_offen.csv`): PF-B04, PF-B05, PF-B06, PF-B07, PF-B09, PF-B10, W1-B88, W2-P17, W3-F21, W3-P30, W3-B36, W3-G06. 128 Skriptzeilen haben in der Regie-Spalte ein Bewegungswort, aber keinen Eintrag in `ZEILE` (`regie_ohne_geste.csv`: Prolog 4, Welt 1 53, Welt 2 36, Welt 3 22, Zwischenspiele 13). Das ist eine Hinweisliste, kein Fund je Zeile: Viele dieser Bewegungen spielt der Raumcode direkt, die großen Lücken stehen schon in den Kandidaten-Tabellen von `pr-p`, `pr-w1`, `pr-w2`, `pr-w3`.

| Abschnitt | Animationen | genutzt | ungenutzt | Altfassung |
| --- | --- | --- | --- | --- |
| übergreifend (Max, Pixel, Opa) | 84 | 73 | 7 | 4 |
| Welt 1 | 133 | 98 | 22 | 13 |
| Welt 2 | 166 | 134 | 8 | 24 |
| Welt 3 | 125 | 118 | 7 | 0 |
| **gesamt** | **508** | **423** | **44** | **41** |

Prolog und Zwischenspiele haben keine eigenen Figuren; dort spielen Max, Pixel und Opa. In den Tabellen stehen für den Prolog 64 Gesten-Einträge (Max `talk_hand` 49, `benutzen` 2, `gaehnen` 1; Opa `erklaeren` 7, `panik` 3, `kopf_kratzen` 2), für die Zwischenspiele 10 (Max `talk_hand` 9, Opa `erklaeren` 1). Dazu im Raumcode `vom_sofa_aufstehen`, Pixel `schlafen`, `aufwachen`, `hinlegen`, `stehen`, Opa `werkbank`.

#### Je Figur

| Abschnitt | Figur | Animationen | Bilder | genutzt | ungenutzt | Altfassung | rund | brauchbar | schwach |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| übergreifend | max | 48 | 305 | 45 | 2 | 1 | 15 | 30 | 2 |
| übergreifend | opa | 9 | 72 | 7 | 0 | 2 | 6 | 1 | 0 |
| übergreifend | pixel | 27 | 137 | 21 | 5 | 1 | 4 | 16 | 6 |
| welt-1 | alwin | 6 | 38 | 4 | 1 | 1 | 3 | 2 | 0 |
| welt-1 | goblin_1 | 5 | 20 | 3 | 1 | 1 | 2 | 0 | 2 |
| welt-1 | goblin_2 | 5 | 24 | 3 | 1 | 1 | 2 | 2 | 0 |
| welt-1 | gollo | 6 | 32 | 4 | 2 | 0 | 4 | 2 | 0 |
| welt-1 | grimmzahn | 5 | 24 | 3 | 2 | 0 | 3 | 2 | 0 |
| welt-1 | huhn | 5 | 22 | 4 | 1 | 0 | 2 | 2 | 1 |
| welt-1 | humbert | 6 | 39 | 5 | 0 | 1 | 4 | 1 | 0 |
| welt-1 | maklerin | 5 | 23 | 3 | 1 | 1 | 2 | 2 | 0 |
| welt-1 | max_pilz | 5 | 38 | 5 | 0 | 0 | 3 | 2 | 0 |
| welt-1 | minka | 4 | 27 | 4 | 0 | 0 | 0 | 2 | 2 |
| welt-1 | moderwort | 7 | 40 | 5 | 1 | 1 | 4 | 2 | 0 |
| welt-1 | pixel_ziege | 4 | 20 | 4 | 0 | 0 | 3 | 1 | 0 |
| welt-1 | rotkaeppchen | 5 | 26 | 4 | 0 | 1 | 2 | 2 | 0 |
| welt-1 | schmied | 10 | 66 | 4 | 5 | 1 | 8 | 1 | 0 |
| welt-1 | schmiede_ziege | 5 | 32 | 5 | 0 | 0 | 3 | 2 | 0 |
| welt-1 | schwan | 4 | 15 | 3 | 1 | 0 | 2 | 1 | 1 |
| welt-1 | smaugi | 7 | 31 | 5 | 1 | 1 | 3 | 2 | 1 |
| welt-1 | stabmacher | 5 | 28 | 3 | 1 | 1 | 2 | 2 | 0 |
| welt-1 | toadi | 7 | 40 | 6 | 0 | 1 | 4 | 2 | 0 |
| welt-1 | uebungsbesen | 4 | 17 | 3 | 1 | 0 | 2 | 1 | 1 |
| welt-1 | waldemar | 7 | 36 | 6 | 0 | 1 | 3 | 1 | 2 |
| welt-1 | xxl_ziege | 5 | 30 | 4 | 1 | 0 | 2 | 2 | 1 |
| welt-1 | zauberbesen | 6 | 26 | 5 | 1 | 0 | 3 | 2 | 1 |
| welt-1 | zeldina | 5 | 32 | 3 | 1 | 1 | 3 | 1 | 0 |
| welt-2 | aegypter | 6 | 19 | 5 | 0 | 1 | 1 | 4 | 0 |
| welt-2 | archimedes | 6 | 18 | 5 | 0 | 1 | 1 | 3 | 1 |
| welt-2 | archimedes_handtuch | 4 | 20 | 4 | 0 | 0 | 3 | 1 | 0 |
| welt-2 | beamter_1 | 5 | 16 | 4 | 0 | 1 | 1 | 3 | 0 |
| welt-2 | beamter_2 | 7 | 22 | 6 | 0 | 1 | 2 | 3 | 1 |
| welt-2 | brian | 6 | 19 | 5 | 0 | 1 | 1 | 4 | 0 |
| welt-2 | cicero | 7 | 22 | 6 | 0 | 1 | 2 | 3 | 1 |
| welt-2 | faecherwedler | 6 | 22 | 5 | 0 | 1 | 2 | 2 | 1 |
| welt-2 | faecherwedler_gelb | 2 | 8 | 0 | 2 | 0 | 2 | 0 | 0 |
| welt-2 | faehrmann | 9 | 35 | 8 | 0 | 1 | 2 | 6 | 0 |
| welt-2 | hermes | 6 | 26 | 4 | 1 | 1 | 2 | 3 | 0 |
| welt-2 | hieron | 6 | 23 | 5 | 0 | 1 | 2 | 3 | 0 |
| welt-2 | hofkater | 7 | 35 | 6 | 0 | 1 | 3 | 3 | 0 |
| welt-2 | leonidas | 7 | 30 | 6 | 0 | 1 | 2 | 3 | 1 |
| welt-2 | nebet | 8 | 27 | 7 | 0 | 1 | 2 | 5 | 0 |
| welt-2 | philosoph | 7 | 27 | 6 | 0 | 1 | 2 | 3 | 1 |
| welt-2 | ramses | 7 | 24 | 6 | 0 | 1 | 3 | 2 | 1 |
| welt-2 | schildkroete | 5 | 31 | 5 | 0 | 0 | 3 | 2 | 0 |
| welt-2 | schreiber | 7 | 20 | 3 | 3 | 1 | 1 | 5 | 0 |
| welt-2 | sobek | 5 | 24 | 2 | 1 | 2 | 2 | 1 | 0 |
| welt-2 | sobek_land | 7 | 34 | 6 | 1 | 0 | 5 | 2 | 0 |
| welt-2 | sphinx_figur | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-2 | steinmetz | 6 | 17 | 5 | 0 | 1 | 1 | 4 | 0 |
| welt-2 | strassenmusiker | 5 | 17 | 4 | 0 | 1 | 1 | 3 | 0 |
| welt-2 | tiro | 7 | 22 | 6 | 0 | 1 | 1 | 4 | 1 |
| welt-2 | tourist | 5 | 15 | 4 | 0 | 1 | 1 | 3 | 0 |
| welt-2 | touristin | 6 | 20 | 5 | 0 | 1 | 1 | 4 | 0 |
| welt-2 | zeremonienmeister | 5 | 17 | 4 | 0 | 1 | 1 | 3 | 0 |
| welt-3 | bernd | 3 | 10 | 3 | 0 | 0 | 1 | 2 | 0 |
| welt-3 | deckert | 8 | 33 | 7 | 1 | 0 | 3 | 5 | 0 |
| welt-3 | frau_regenschirm | 3 | 11 | 3 | 0 | 0 | 1 | 2 | 0 |
| welt-3 | hausmeister | 8 | 25 | 8 | 0 | 0 | 2 | 6 | 0 |
| welt-3 | herr_vier | 11 | 34 | 11 | 0 | 0 | 1 | 10 | 0 |
| welt-3 | kalle | 10 | 32 | 10 | 0 | 0 | 2 | 8 | 0 |
| welt-3 | kalle_ohne_laptop | 2 | 6 | 0 | 2 | 0 | 1 | 1 | 0 |
| welt-3 | klon | 7 | 33 | 7 | 0 | 0 | 4 | 3 | 0 |
| welt-3 | max_ente | 3 | 10 | 1 | 2 | 0 | 1 | 2 | 0 |
| welt-3 | morphaeus | 13 | 48 | 12 | 1 | 0 | 3 | 10 | 0 |
| welt-3 | mutti | 4 | 11 | 4 | 0 | 0 | 1 | 3 | 0 |
| welt-3 | mutti_aus | 1 | 2 | 1 | 0 | 0 | 0 | 1 | 0 |
| welt-3 | opa_hologramm | 3 | 9 | 3 | 0 | 0 | 1 | 2 | 0 |
| welt-3 | orakel_oma | 9 | 27 | 9 | 0 | 0 | 2 | 7 | 0 |
| welt-3 | pastillenautomat | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-3 | piepsi | 5 | 14 | 5 | 0 | 0 | 1 | 4 | 0 |
| welt-3 | portalgeraet_stimme | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-3 | radio | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-3 | rebell | 3 | 9 | 3 | 0 | 0 | 1 | 2 | 0 |
| welt-3 | rebellin | 4 | 11 | 4 | 0 | 0 | 1 | 3 | 0 |
| welt-3 | schmidt | 10 | 36 | 9 | 1 | 0 | 3 | 7 | 0 |
| welt-3 | schmidt_ohne_brille | 2 | 6 | 2 | 0 | 0 | 1 | 1 | 0 |
| welt-3 | schwarze_katze | 2 | 9 | 2 | 0 | 0 | 0 | 2 | 0 |
| welt-3 | strassenmusiker_w3 | 3 | 12 | 3 | 0 | 0 | 2 | 1 | 0 |
| welt-3 | tuer | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| welt-3 | weinender_mann | 3 | 9 | 3 | 0 | 0 | 1 | 2 | 0 |

#### Zählung der Urteile je Art

Figuren (467 Animationen im Spiel, ohne die 41 Altfassungen):

| Art | Animationen | läuft rund | brauchbar | schwach | entfällt |
| --- | --- | --- | --- | --- | --- |
| Gang/Fortbewegung | 59 | 34 | 19 | 6 | 0 |
| Geste (einmalig) | 192 | 40 | 145 | 7 | 0 |
| Reden | 85 | 32 | 39 | 9 | 5 |
| Schleife (Ruhe, Arbeit) | 50 | 18 | 26 | 6 | 0 |
| Stehen | 81 | 54 | 22 | 0 | 5 |
| **Summe** | **467** | **178** | **251** | **28** | **10** |

Ambiente (93 genutzte Streifen):

| Art | Animationen | läuft rund | brauchbar | schwach | entfällt |
| --- | --- | --- | --- | --- | --- |
| Ambiente-Schleife | 68 | 56 | 11 | 1 | 0 |
| Ambiente/Effekt einmalig | 25 | 23 | 1 | 0 | 1 |
| **Summe** | **93** | **79** | **12** | **1** | **1** |

Von den 28 schwachen Figuren-Animationen werden 22 im Spiel gerufen; sechs sind ungenutzt (fünf Gänge aus Stand-Bildern, XXL-Ziege `kauen`). „Entfällt“: fünf Stimmen-Bögen ohne Bild (je Stand und Reden) und das Standbild Sofa-Traum.

Das Urteil kommt bei 411 Animationen aus der Regel (Messwerte, siehe B) und bei 97 aus der Sichtprüfung am Kontaktbogen, die die Regel überschreibt. „Brauchbar“ ist bei den Gesten die große Gruppe, weil 145 von 192 Gesten aus zwei bis vier Posenbildern bestehen (Stand, Zwischenpose, Pose): Das ist ein Posenwechsel mit Haltezeit, kein Ruckeln, aber auch keine flüssige Bewegung.

### Ablauf, gemessen an den Bögen

Skript `an-a_messen.py`, Ergebnis `messwerte.csv` (je Animation), `messwerte_bilder.csv` (je Bild), `reden.csv`, `gaenge.csv`, `dubletten.csv`. Gemessen je Animation: leere Bilder, Randberührung, Magenta, halbdurchsichtige Pixel; Schritt zwischen aufeinanderfolgenden Bildern der Abspielfolge (mittlere Farbabweichung auf der gemeinsamen Fläche), **Ruck** (größter durch mittleren Schritt), **Schleifennaht** (letztes → erstes Bild gegen den mittleren Schritt), längste Haltezeit; Fußlinie und Höhe je Bild und gegen den Stand; Einstieg und Ausstieg (Abstand des ersten und letzten Bilds zum Stand); Farbabstand zum Stand (ΔRGB), neue Farben; Spiegel-Verdacht.

**Schwellen, ab denen etwas sichtbar wird** (für die Regel in `an-a_urteil.py`): Fußlinie ab 2 px Versatz zum Stand (Hüpfer beim Wechsel); Größe ab 5 % (Projektregel), sicher sichtbar ab 10 %; Farbe ab ΔRGB 15 (Tonwechsel der ganzen Figur); Schleifennaht ab dem 2-Fachen des mittleren Schritts; Ruck ab dem 2,5-Fachen bei mindestens fünf Bildern; Reden gilt als „Mund am Stand“, wenn sich unter 30 % der Fläche ändern und das erste Redebild dem Stand gleicht.

#### Vollständigkeit und Sauberkeit

- Leere Bilder: keine, außer den fünf Stimmen-Bögen (Pastillenautomat, Portalgerät, Radio, Sphinx, Tür; je ein leeres Bild für `idle` und `talk`, gewollt).
- Halbdurchsichtige Pixel: keine. Magenta-Reste: keine. Rosa Randpixel nur bei Minka `walk` (22–91 je Bild, `R5-AN-07`).
- Randberührung (Figur stößt an die Zelle, Verdacht auf Beschnitt) in 2 bis 4 Bildern: Mutti `idle` (4, Kabel nach oben, gewollt), Opa `panik` (4), je 2 bei Archimedes `zirkel` und `heureka_posen`, Beamter 2 `stempeln`, Frau mit Regenschirm `schimpfen`, Goblin 2 `gaehnen`, Hofkater `weggehen`, Leonidas `losrennen`, Pixel `vom_schrank_fallen`, Schildkröte `rennen`, Schmied `blasebalg`, Sobek `idle`, Steinmetz `meisseln`, Straßenmusiker `talk`, Waldemar `fussbad` und `talk`, Weinender Mann `weinen`, Zauberbesen `max_wegfegen`. Am Kontaktbogen ist nirgends ein abgeschnittenes Glied zu sehen; die Zellen sind eng.

#### Schleifennaht

Über dem 2-Fachen des mittleren Schritts: Max `gehen_hinten` 4,28 (alt A-05: 3,6), Max als Pilz `gehen_hinten` 2,68, Minka `putzen` 2,61, Hofkater `schwanz_zucken` 2,58, Pixel `gehen_hinten` 2,30, Philosoph `talk` 2,24, Smaugi `kram_hergeben` 2,15, Pixel `talk` 2,02. Alle anderen Schleifen liegen darunter. Max `idle` und Opa `idle` laufen jetzt als Hin-und-zurück-Folge (Naht 0); der alte Fund A-05 ist für diese beiden behoben.

#### Fußlinie und Größe

- Fußlinie gegen den Stand: Der 2-px-Versatz der Welt-3-Figuren (alt W3-16, 62 Bewegungen) ist weg. Übrig: Max `katapult` −6 (laut Regie gewollt), XXL-Ziege `kauen` −6 (ungenutzt), je −2 bei Alwin `talk` und `ruehren`, Goblin 1 `pickel` und `talk`, Humbert `talk`, Toadi `keuchen`, Pixel `aufwachen` und `gehen_hinten`.
- Fußlinie innerhalb der Folge: Leonidas `losrennen` 14 px, Hermes `joggen` 8, Toadi `walk` 6, Schildkröte `rennen` 4 (alles Läufe mit Flugphase, plausibel); Schmied `schweiss_abwischen` 4, Mutti `talk` 4, Bernd `idle` 2 (schwebt).
- Höhe springt innerhalb der Folge, ohne dass die Pose es verlangt: Pixel `aufstehen` 42,6 %, `hinlegen` 41,0 %, `schnuppern` 26,2 %, `putzen` 24,2 %; Fächerwedler `faecheln` 27,8 %; Kalle `kabel` 24,5 % (Hocke, plausibel); Gollo `ringschachtel` 23,4 % (Hocke).

#### Farbe gegen den Stand

ΔRGB über 15: Zauberbesen `max_wegfegen` 76,7 und Max `melken` 26,3 (Max bzw. Ziege mitgemalt), Max `kapsel_aufstehen` / `kapsel_hinlegen` 65 / 62 (alte Kapsel mitgemalt, ungenutzt), Piepsi `hochfahren` 44 (Rost → Weiß, gewollt), Alwin `ruehren` 37,9 (Kessel mitgemalt), Pixel `haare` 24,1, Schildkröte `laufen` 23, **Philosoph `talk` 22,7**, Schmiede-Ziege `gehen` 21, Pixel `minka_umgarnen` 19,1, Max `gehen_hinten` / `gehen_vorn` 18 / 16 (andere Ansicht), Kalle `entsetzt`, `jubel`, `tabelle`, `kabel` 17–18 (hellere Weste, alt W3-15), **Tiro `talk` 17,0**, Pixel `walk` 16,0.

#### Reden (`reden.csv`)

- **Mund am Stand** (unter 30 % der Fläche, Einstieg gleich Stand): Max 4,5 %, alle Menschen der Welt 3 (3–14 %), Gollo 7,8 %, Grimmzahn 11,2 %, Toadi 7,3 %, Minka, Huhn, Schwan, Ziegen, Besen, Sobek an Land, Archimedes im Handtuch, gelber Fächerwedler. Bernd (Würfel) und M.U.T.T.I. bewegen sich beim Reden als Ganzes (53–55 %, aus dem Stand).
- **Posen-Reden** (ganze Figur wechselt, erstes Redebild ist nicht der Stand): 13 Figuren in Welt 1, die 21 Menschen in Welt 2, dazu Opa (9 Bilder, 19,7 % im Rumpf, läuft rund) und Pixel (91,6 %, `R5-AN-01`). Einzelheiten unter „ohne Mund“.
- Mundbewegung als solche (liest sich das als Mund?) ist an den Bögen nicht zu entscheiden; gemessen ist nur, wo und wie viel sich ändert.

#### Gänge (`gaenge.csv`)

59 Folgen der Art Gang. 34 laufen rund: mindestens acht Bilder, Ruck unter 2, Naht unter 2,2. Alle 47 Gänge mit acht oder mehr Bildern sind gleichmäßig (Ruck 1,04 bis 1,66). Schwach sind Minka `walk` und die fünf Gänge, die aus den vier Stand-Bildern bestehen (Huhn, Schwan, Smaugi, Zauberbesen, Übungsbesen; alt A-06). Die Schätzung „Tempo ohne Rutschen“ ist grob: Das Verfolgen des Standfußes liefert je nach Verfahren stark verschiedene Werte, bei Vierbeinern und Läufen mit Flugphase (Leonidas, Schildkröte `rennen`) ist sie nicht brauchbar. Deshalb steht sie als Spanne in der Liste für `an-b` und nicht als Messwert im Fund.

### Sichtprüfung

- **Kontaktbögen je Figur** (`belege/an-a/boegen/<figur>.png`, 88 Bögen): jede Animation eine Zeile in Bogen-Reihenfolge, rote Linie = Fußlinie des Stands, Beschriftung mit Bildzahl, Schritten, ms, Dauer, Schleife. **Angesehen: 79 Bögen mit 491 Animationen.** Nicht angesehen: siehe „Nicht geprüft“.
- **Ambiente-Bögen** (`boegen/ambiente_01.png` bis `_09.png`): alle 125 Streifen, alle neun Bögen angesehen.
- **Vergrößerte Abspielfolgen** (`belege/an-a/folgen/`, 2- bis 3-fach, mit Stand daneben): 25 Folgen gebaut, davon 11 angesehen (Minka `walk`, `putzen`; Goblin 1 `pickel`; Philosoph `talk`; Pixel `aufstehen`, `putzen`, `schnuppern`, `talk`; Fährmann `gaehnen_stab`; Max `hinsetzen`; Sobek an Land `hut_zurechtruecken`). Die übrigen 14 sind Belege zu Funden, deren Bild ich am Kontaktbogen gesehen habe.
- **GIFs in Spieltempo** (`belege/an-a/gif/`, 142 Stück, zusammen 2,2 MB, größtes 65 KB): alle Animationen von Max, Pixel und Opa, alle Gänge, jede „schwache“ Animation, die Ratte. Als Beleg für Menschen gebaut; von mir nicht als Bewegung beurteilbar.
- **Gang auf laufendem Bodenraster** (`belege/an-a/gang/`, 15 GIFs): der Gang mit dem Tempo aus dem Code über einem 20-px-Raster. Bleibt der Standfuß am Rasterstrich, passt das Tempo.

Was die Sichtprüfung über die Messung hinaus gezeigt hat: Pixels zwei Zeichenstile, Minkas Blickrichtung und Randpixel, Goblin 1 ohne Jacke in `pickel`, das wechselnde Fass des Philosophen, die mitgemalte Kiste in Max `hinsetzen`, Tiros Ansichtswechsel, die Posenfolge der Ratte. Drei Verdachte vom Kontaktbogen sind entkräftet: Toadis Hut beim Reden (Messung: Schritt nur 3,2, kein Musterwechsel), Orakel-Oma `kehren` (Messung: Höhe nur 2,6 % anders) und Fährmann `gaehnen_stab` (Vergrößerung: Gewand gleich, der Blauton kam von der Farbreduktion des Bogens).

### Funde zu Max, Pixel und Opa (gelten für alle Abschnitte)

| ID | Figur/Objekt | Animation | Priorität | Kategorie | Beschreibung mit Messwert | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R5-AN-01 | Pixel | `talk` gegen `idle` | wichtig | Übergang, Zeichnung | **Pixel ist beim Reden ein anderer Kater als im Sitzen.** Der Stand zeigt ihn schräg von hinten mit kleinem Kopf, ohne sichtbaren Schweif und ohne Marke; `talk` zeigt ihn von der Seite mit großem Kopf, buschigem Schweif und türkiser Marke. 91,6 % der Fläche ändern sich (Max: 4,5 %), der Einstieg (Stand → erstes Redebild) misst 66,7 (bei Reden aus dem Stand 0), die Schleifennaht liegt beim 2,0-Fachen. Dasselbe gilt für alle Gesten im neuen Stil (`putzen` 23 % höher als der Stand, `schwanz_zucken`, `fauchen`, `kabel`, `morse`, `tasse`). Pixel spricht in jedem Abschnitt. Gleiches Muster wie früher Gollo (W1-05) und Grimmzahn (W1-16), dort behoben. | `folgen/pixel_talk.png`, `folgen/pixel_putzen.png`, `gif/pixel_talk.gif`, `boegen/pixel_1.png` | Eine der beiden Zeichnungen aufgeben. Billiger Weg: `idle` durch das Sitzbild des neuen Stils ersetzen (Bild 0 von `talk`) und daraus Stand, Mund und Schweif bauen; dann passen alle Gesten. |
| R5-AN-02 | Pixel | `aufstehen`, `hinlegen`, `schnuppern` | wichtig | Größe, Ablauf | **Der Kater wechselt in diesen Folgen von Bild zu Bild Größe und Zeichnung.** `aufstehen`: sieben Bilder, sieben Zeichnungen (sitzend groß, stehend klein, gehend dick, gestreckt, gähnend, geduckt, stehend), Höhe schwankt 42,6 %. `hinlegen`: 41,0 %. `schnuppern`: sitzt, steht (zwei Bilder), sitzt, ohne Zwischenpose; die Höhe springt in einem Schritt um 26,2 %. `aufwachen` und `springen` stehen schon bei `pr-p` (Kandidaten) und in `ext` B10. | `folgen/pixel_aufstehen.png`, `folgen/pixel_schnuppern.png`, `folgen/pixel_hinlegen.png`, `gif/pixel_aufstehen.gif`, `gif/pixel_hinlegen.gif`, `gif/pixel_schnuppern.gif` | Sitzen ↔ Stehen einmal sauber bauen (5 bis 6 Bilder, ein Maßstab, Hinterteil bleibt am Ort) und in `aufstehen`, `hinlegen`, `schnuppern`, `aufwachen` wiederverwenden. |
| R5-AN-03 | Pixel | `idle` | kosmetisch | Ablauf | Der Stand ist ein Standbild: fünf der sechs Bilder sind pixelgleich, das sechste weicht in 2 Pixeln ab (6 × 450 ms). Leben kommt nur über die Warte-Gesten. | `boegen/pixel_1.png`, `gif/pixel_idle.gif` | Atmen und Ohrzucken per Code aus dem Sitzbild (4 bis 6 Bilder), zusammen mit `R5-AN-01`. |
| R5-AN-04 | Max | `hinsetzen` | wichtig | Übergang, Sinn | **Beim Hinsetzen wechselt Max die Zeichnung, und eine Kiste taucht auf.** Bild 0 ist der Stand (Seitenansicht), ab Bild 1 steht eine größere Dreiviertel-Figur vor einer mitgemalten Kiste; der Schritt 0 → 1 ist 3,2-mal so groß wie der mittlere. Gerufen wird die Folge im Training (`W2_TRAI_MAX_0040`, `0130`, „setzt sich auf den Hebel“): Das Bild zeigt eine Kiste, das Skript einen Hebel. | `folgen/max_hinsetzen.png`, `gif/max_hinsetzen.gif` | Kiste aus dem Streifen nehmen und als Prop in den Raum stellen (oder den Hebel malen); zwei Zwischenbilder vom Stand in die Dreiviertel-Ansicht. Im Spiel prüfen (`an-b`), siehe auch `R5-W2-22`. |
| R5-AN-05 | Max | `diskus` | kosmetisch | Ablauf | Vom Stand in die Hocke ohne Zwischenbild: Der Schritt Bild 1 → 2 ist 5,9-mal so groß wie der mittlere (11 Bilder, 20 Schritte × 100 ms). Am Bogen ein zweiter, kleinerer Sprung von der Hocke (Bild 2–4) in den Ausfallschritt (ab Bild 5). | `folgen/max_diskus.png`, `gif/max_diskus.gif` | Je ein Zwischenbild beim Absenken und beim Aufrichten. |
| R5-AN-06 | Max | `bohne`, `fallen`, `melken`, `katapult`, `kochloeffel` | kosmetisch | Übergang | Fünf Folgen beginnen nicht mit dem Stand, sondern mit einer eigenen Zeichnung (Dreiviertel-Ansicht, größerer Kopf): Einstieg 69 bis 172 (Gesten aus dem Stand: 0). `melken` ist 26,5 % kleiner als der Stand und enthält die Ziege, `katapult` zeigt zehn fast gleiche Flugbilder. Ob der Wechsel auffällt, hängt von der Szene ab. | `boegen/max_2.png`, `boegen/max_3.png`, `gif/max_bohne.gif`, `gif/max_melken.gif`, `gif/max_katapult.gif` | Im Spiel ansehen (`an-b`). Bei neuen Gesten das erste und letzte Bild aus dem Stand nehmen. |

- **fehlt:** nichts, was der Code ruft. Laut Regie fehlende Bewegungen (Hinknien, Laute spielen, Fressen, Einsaugen) stehen bei `pr-p` und `pr-w1`.
- **ungenutzt:** Max `kapsel_aufstehen`, `kapsel_hinlegen` (durch den Kapsel-Streifen `w3_kapsel_max_v02` ersetzt; alt W3-10 laut `pr-w3` behoben); Pixel `tragen`, `vom_schrank_fallen`, `kriechen` (Status W3-B03), `schieben`, `hebel` (beide ohne Vorgabe).
- **doppelt:** Max `hexenschuss` und `ruecken_halten` sind dieselben drei Bilder unter zwei Namen (120 und 130 ms). Altfassungen: Max `walk_alt`, Opa `walk_alt`, `talk_alt`, Pixel `talk_alt`.
- **ohne Mund:** Pixel (siehe `R5-AN-01`: Mund vorhanden, aber andere Zeichnung). Max und Opa in Ordnung.
- **Gang passt nicht zum Tempo:** Pixel und Opa als Verdacht in der Liste für `an-b`; Max `walk` 150 px/s liegt in der geschätzten Spanne 106–181.

Die Funde je Welt stehen in den Kapiteln der Welten im Abschnitt „Animationen“.

### Ambiente über alle Welten

125 Streifen, 93 genutzt (68 Schleifen, 25 einmalige Effekte). 79 laufen rund: gleichmäßige Schritte (Ruck unter 2), Naht unter 1,6, keine leeren Bilder in Schleifen. Brauchbar (12): Streifen mit zwei oder drei Bildern (Radiowecker 5:59, Effekt Verwandlung), Ruderboot (Naht 1,7), Zuschauer im Stadion (Naht 2,0 bei 4 Bildern/s), Menge auf der Agora (4 Bilder bei 2 Bildern/s), Feluke (Naht 1,6), Fliegendes Auto (Naht 1,7), Hologramm und Hausmeister-Rollen (zwei bis drei gleiche Nachbarbilder), Kartenleser und Automat (Blinken und Scan-Blitz, gewollt). Schwach: die Ratte (`R5-AN-15`). Der waagrechte Strich im Auto (alt W3-NS-01) ist weg: keine leere Zeile mehr in den vier Bildern.

### Rangliste: die zwanzig Animationen, deren Verbesserung am meisten bringt

Geordnet nach Sichtbarkeit (wie oft und wie groß im Bild) mal Schwere, mit dem, was genau gebraucht wird. Spalte „Quelle“: wo ein Vergleich mit externen Vorlagen lohnt (`ext`-Bedarfsnummer) oder wo nur Umbau nötig ist.

| Rang | Figur, Animation | Heute | Gebraucht | Quelle / Aufwand |
| --- | --- | --- | --- | --- |
| 1 | Pixel `talk` und `idle` (`R5-AN-01`, `R5-AN-03`) | zwei Zeichenstile, Stand ist Standbild | ein Sitzbild im Stil der Gesten; daraus Stand (Atmen, Ohr, 4–6 Bilder) und Mund (4 Bilder, nur Kopf) | Umbau per Code aus vorhandenem Bild; klein |
| 2 | Reden in Welt 2, 24 Figuren (`R5-AN-11`) | Posenwechsel statt Mund | `talk_alt` als `talk`, Posen als `rede_geste` für ausgewählte Zeilen | nur Daten und Tabelle; klein bis mittel |
| 3 | Pixel Sitzen ↔ Stehen (`aufstehen`, `hinlegen`, `schnuppern`, `aufwachen`; `R5-AN-02`) | bis 43 % Größensprung, keine Zwischenposen | 5–6 Bilder in einem Maßstab, wiederverwendbar | `ext` B10 (Katzen-Vorlagen), Malen; mittel |
| 4 | Minka Gang, Stand, Putzen (`R5-AN-07`) | Randpixel, zwei Blickrichtungen | Stand spiegeln, Gang säubern (8 Bilder), Putzen 5–6 Bilder | `ext` B1; mittel |
| 5 | Philosoph `talk` (`R5-AN-12`) | Fass wechselt | Fass fest, nur Figur wechselt | Umbau; klein |
| 6 | Gang-Tempo Humbert, Waldemar, Rotkäppchen, XXL-Ziege, Fährmann, Minka (`R5-AN-09`) | Schrittfolge passt nicht zum Weg | Tempo oder `ms` je Gang abstimmen | nur Zahlen, `ext` B3; klein |
| 7 | Pixel `walk` (alt W3-NS-02, `ext` B1) | 0,24 s je Folge, kurze Beine, gleitet | Katzen-Gang 8 Bilder mit lesbarem Schritt | `ext` B1; mittel |
| 8 | Goblin 1 `pickel` (`R5-AN-08`) | 2 Bilder, andere Zeichnung | Hack-Schleife 4–6 Bilder aus dem Stand | Meshy-Clip (Hacken) plus Teile-Rig; mittel |
| 9 | Max `hinsetzen` (`R5-AN-04`) | Zeichnungswechsel, Kiste gemalt | Prop getrennt, zwei Zwischenbilder | Meshy `Stand_to_Sit` (`ext` 1.1); klein bis mittel |
| 10 | Waldemar `musical` (pr-w1, `ext` B12) | 3 Bilder | Tanz- oder Gesangsschleife 8–12 Bilder | Meshy-Tanzclip; groß |
| 11 | Fächerwedler `faecheln` (alt A-03/A-04) | 3 Bilder, 27,8 % Höhenschwankung | Wedeln 6–8 Bilder aus dem Stand, Körper ruhig, nur Arme und Wedel | Teile-Rig; mittel |
| 12 | Max `gehen_vorn`, `gehen_hinten` (alt A-05) | Beine kaum bewegt, Naht 4,3-fach | Gang von vorn und hinten, 8 Bilder | Meshy-Clip von vorn/hinten; mittel |
| 13 | Pixel `springen` (pr-p, `ext` B10) | Flugbahn springt | Anlauf, Abdruck, Flug, Landung; Bahn im Code | Malen; mittel |
| 14 | Max `diskus` (`R5-AN-05`) | Sprung Hocke → Ausfallschritt | zwei Zwischenbilder | Teile-Rig; klein |
| 15 | Max, 13 Welt-3-Gesten mit 2–3 Bildern (`handy`, `pastille`, `tasche`, `hochhalten`, `nudeln`, `schlucken` …) | Posenwechsel | je ein bis zwei Zwischenbilder per Rig | Teile-Rig, kein Malen; mittel (viele kleine) |
| 16 | Waldemar `fussbad` (pr-w1, `ext` B12, B7) | 2 Bilder | Hinsetzen 4–6 Bilder, Planschen 4 Bilder, Spritzer als Effekt | Malen plus Effekt; mittel |
| 17 | Zauberbesen `fegen`, Übungsbesen `jagen`, Huhn (pr-w1, `ext` B11) | 3 und 5 Bilder; Gang = Stand | Fege-Lauf 6–8 Bilder, Flattern 4–6 | Malen; mittel |
| 18 | Tiro `talk`, Zeremonienmeister `talk` (`R5-AN-13`) | Ansicht springt, Papyrus erscheint | mit Rang 2 erledigt | – |
| 19 | Smaugi Stand und Reden (pr-w1, `ext` B6) | 4 Bilder bei 250 px Höhe | Atem 8 Bilder, Rauch als Effekt | Code plus Effekt; mittel |
| 20 | Ratte `w3_ratte` (`R5-AN-15`) | Posen-Szene als Schleife | Renn-Schleife 2 Bilder, Männchen einmalig | Umbau; klein |

Außer Konkurrenz, weil es keine Grafik braucht: die fertigen, nie gerufenen Bewegungen einsetzen (Schreiber-Gesten, Sobeks Verbeugung, zehn Gänge der Welt-1-Figuren, `kater_halten`).

### Frühere Animations-Funde, Stand heute

| Alte ID | Inhalt | Stand heute (aus den Dateien) |
| --- | --- | --- |
| W1-05 (17.11.) | Gollo redet in anderem Körper | **behoben**: `talk` aus dem Stand, 7,8 % der Fläche; alte Posen als `talk_geste` ungenutzt |
| W1-16 | Grimmzahn ebenso | **behoben**: 11,2 % |
| A-01 | XXL-Ziege `kauen` andere Zeichnung | **entschärft**: `kauen` wird nicht mehr gerufen; Bilder unverändert (−6 px) |
| W1-06 | Max melkt nicht | **behoben**: `melken` an `W1_SCHM_MAX_0440`; Fußlinie jetzt 0 |
| W1-09 | Max als Pilz gleitet | **behoben**: eigener Gang, 8 Bilder, Ruck 1,27 |
| W1-19 | Pixels Haare nicht gerufen | **behoben**: `haare` an `W1_TURM_PIX_0200`, `0210` |
| W2-38 | Rennen an Tag 1 steht | **im Code behoben** (`welt_2.gd:1252`, `1255`); Folgefehler siehe `R5-W2-24` |
| AN-17 / W2-04 | Sobek `verbeugen`, `faehre_ziehen` ungenutzt | **weiterhin offen** |
| P-04 | Mund am liegenden Max | laut `pr-p` und `an-b` behoben; aus den Bögen nicht prüfbar |
| A-03 | Bewegungen über der Fußlinie | **teils behoben**: `faecheln`, `regelbuch`, `melken` jetzt 0 px; Sobek `kriechen` 1 px; `kauen` −6 (ungenutzt), `katapult` −6 (gewollt) |
| A-04 | Größenabweichung über 5 % | **weiterhin offen**: `faecheln` 21,7 %, Zeldina `kiste_schwert` 21,9 %, Goblin 2 `gaehnen` 20,0 %, Schmied `haemmern` 12,9 %, Toadi `walk` 12,0 %, Hofkater `talk` 11,6 % |
| A-05 | Atem-Schleifen zucken am Ende | **behoben** für Max und Opa `idle` (Naht 0); **weiterhin offen** für Max `gehen_hinten` (4,28; damals 3,6) |
| A-06 | Gang aus Stand-Bildern | **weiterhin offen** (Huhn, Schwan, Smaugi, zwei Besen); keine der Figuren läuft im Code |
| A-07 | 44 Altfassungen, 327 gleiche Einzelbilder, Max-Bogen 16 240 px | **weiterhin offen**: 41 Altfassungen, 451 pixelgleiche Einzelbilder in 78 Bögen, Max-Bogen unverändert 16 240 × 1158 |
| A-08 | Doku hinkt hinterher | nicht neu geprüft; `status-alle-shots.md` enthält noch 110-mal „auf Zweig“ |
| AN-10 (17.11.) | Hermes `joggen` rutscht | Schätzung 115–145 gegen 125 px/s: passt rechnerisch |
| W3-07 (20.11.) | Bild-Pointen nicht geladen | **behoben**, soweit prüfbar: `opa_hologramm`, `w3_hologramm`, `ohrfeige`, Sofa-Traum gerufen; `kater_halten` weiter zurückgestellt |
| W3-08 | Lautsprecher, Radio, Tür reglos | **behoben**: Streifen in den Raumdaten |
| W3-09 | vier Figuren reden ohne Mund | **behoben**: Mund am Stand, Armgeste als `rede_geste` |
| W3-10 | Kapsel-Bewegungen laufen nie | **behoben** über `kapsel_aussteigen`, `kapsel_einsteigen` und den Streifen `w3_kapsel_max_v02`; `kapsel_aufstehen`, `kapsel_hinlegen` bleiben ungenutzt |
| W3-15 | Gegenstände und Ansicht springen | **teils offen**: Kalles Weste in vier Gesten heller (ΔRGB 17–18); Rest am Bogen unauffällig |
| W3-16 | 2 px unter der Fußlinie | **behoben**: keine Welt-3-Bewegung mit 2 px oder mehr |
| W3-17 | keine Nebenfigur geht | **teils behoben**: Klon und Morphäus laufen; Deckert und Schmidt nicht |
| W3-18 | 47 Gesten „vor“ | nicht neu gezählt (Timing, `an-b`) |
| W3-R08-04 | hinkender Max gleitet | Tempo jetzt 90, Folge 8 × 85 ms; am Bogen nicht sicher messbar → `an-b` |
| W3-R09-02 | Bernd „schwebt heran“ mit `davonschweben` | Folge unverändert (4 Bilder) → `an-b` |
| W3-R12-01 | M.U.T.T.I. geht nicht aus | Variante `mutti_aus` vorhanden und gerufen |
| W3-NS-01 | Strich im Auto | **behoben** |
| W3-NS-02 | Pixel gleitet | Folge jetzt 8 × 30 ms; Schätzung 92 gegen 110 px/s → `an-b` |
| W3-NS-04 | Frau mit Regenschirm, Mund offen | `talk` ändert jetzt 14 % der Fläche im Kopfbereich; am Bogen nicht weiter prüfbar |
| R5-W1-21, R5-W2-03, R5-W2-22, pr-p/pr-w1/pr-w2/pr-w3 Kandidaten, ext B1–B12 | | hier nur zitiert, nicht neu gemeldet |

### Gut gelöst

- **Die Daten stimmen:** 658 Zeilen-IDs, 83 Warte-Einträge und alle Läufer finden ihre Animation; alle 81 Bogenmaße passen zum JSON; kein leeres Bild, kein halbdurchsichtiges Pixel, kein Magenta.
- **Gänge:** Alle 47 Gänge mit acht oder mehr Bildern haben gleichmäßige Schritte (Ruck 1,04 bis 1,66); die Geh-Gänge der Menschen aus Meshy-Clip und Teile-Rig halten die Fußlinie auf 0 bis 1 px. Max `walk`, `barfuss`, `treppe_walk` (17 Bilder), `hexenschuss_gehen` laufen rund.
- **Welt 3 ist die sauberste Welt:** Mund am Stand, keine Fußlinien-Versätze, keine schwache Figuren-Animation, einheitlicher Aufbau der Gesten.
- **Opa:** alle sieben Animationen im Spiel aus einer Zeichnung, `walk` mit 12 Bildern, Stand als Hin-und-zurück-Folge ohne Naht.
- **Mehrbild-Gesten, die am Bogen flüssig sind:** Max `zeitlupe` (10 Bilder), `vom_sofa_aufstehen` (9), `kopf_kratzen`, `zeigen`, `aufheben`; Hofkater `putzen` (7), Schildkröte `kopf_einziehen` (7), Sobek an Land `hut_zurechtruecken` (7), Deckert `notieren` (7), Klon `werfen` (6), Zauberbesen `max_wegfegen` (8), Archimedes `heureka` (8).
- **Ambiente:** 79 von 93 genutzten Streifen rund; die Feuer (Kamin, Esse, Fackeln, Kessel) haben Nähte unter 1,2; die `_v02`-Streifen der Welt 3 sind durchweg sauber.
- **Maß bei Max' Gesten:** 19 bis 25 % seiner Zeilen tragen eine Geste (Regel „grob jede fünfte“), in den Zwischenspielen 3 bis 17 %.

### Nicht geprüft

- **Bewegung als Bewegung.** Kein GIF wurde von mir als Film gesehen (technisch nicht möglich). Ruckeln durch das Spieltempo, Fußrutschen, Wirkung der Haltezeiten: `an-b`.
- **Nur gemessen, nicht am Kontaktbogen angesehen (17 Animationen in 9 Bögen):** `faecherwedler_gelb` (2), `kalle_ohne_laptop` (2), `schmidt_ohne_brille` (2), `mutti_aus` (1), dazu die fünf Stimmen-Bögen `sphinx_figur`, `pastillenautomat`, `portalgeraet_stimme`, `radio`, `tuer` (je 2, leer).
- **Am Kontaktbogen angesehen, aber nicht vergrößert:** 480 der 491 angesehenen Animationen. Der Bogen zeigt die Figuren verkleinert (Zielhöhe 104 px, 96 Farben); Fehler von ein bis zwei Pixeln (Mund, Augen, einzelne Randpixel) sind dort nicht zu sehen. Vergrößert angesehen sind nur die 11 Folgen aus Abschnitt C.
- **Mund-Bögen** (`boegen/mund_01.png` bis `mund_13.png`, Ausschnitt der geänderten Stelle je Redebild): gebaut, aber nicht angesehen (zu breit geraten). Ob sich die Änderung im Kopfbereich als Mund liest, ist nicht beurteilt.
- **Ambiente:** alle 125 Streifen am Bogen angesehen, verkleinert; die 26 abgelösten und 6 nicht genutzten Streifen sind gemessen, aber nicht bewertet. Code-Effekte (`cq_ambiente.gd`: Flackern, Regen als Shader und Ähnliches) haben keine Bilder und sind nicht geprüft.
- **Props:** 93 Dateien unter `game/grafik/props/` sind Standbilder; `zapp_o_mat.png` (735 × 112) sieht nach einem Zustands-Streifen aus und ist nicht gemessen. Bewegte Props über Tweens (Kapseldeckel, Türen) sind Code, nicht Bogen.
- **Tempo-Schätzung der Gänge:** grob, zwei Verfahren, nicht für Vierbeiner und Läufe mit Flugphase. Kein Fund stützt sich allein darauf.
- **Flimmer-Messwert** (`flimmer_pct` in `messwerte.csv`): schlägt bei jeder periodischen Bewegung an und ist für kein Urteil verwendet.
- **Welt 4, Finale:** nicht im Auftrag. PF-Shots nur über die Statusliste.

## Durchgang B: Alle Animationen im laufenden Spiel

## Animationen im laufenden Spiel: Einbau, Sinn und flüssiger Ablauf (`an-b`)

Rolle: Technical Artist mit Blick auf Regie. Umfang: Prolog, Welt 1, Welt 2, Welt 3, drei Zwischenspiele. Geprüft wird, wie die Animationen **im laufenden Spiel** sitzen (Moment, Stelle, Größe, Tempo, Abbruch, Wirkung) und ob sie dort rund laufen (Ruckeln, Schleifennaht, Fußrutschen, Übergänge, sonstige Schwächen). Bestand und Messwerte aus den Bögen liefert `an-a` (`notizen/an-a.md`, `belege/an-a/`); hier steht, wie es im Spiel wirkt.

Geprüfter Commit: `main` `04c5a79f` plus Review-Dateien (Branch `claude/project-thread-me923s`).

Stand: **in Arbeit** (angelegt 25.11.2026, fortgesetzt 02.12.2026). Fund-IDs: `R5-AN-51` und weiter (1 bis 50 gehören `an-a`). Funde der Welt-Prüfer werden mit ihrer ID bestätigt oder ergänzt, nicht neu nummeriert.

### Wie geprüft wurde

- Fernsteuerung (`werkzeuge/cloud/fs`, echte Klicks, kein Testmodus), Lauf-Ordner `/home/user/lauf/an-b/…` (am 25.11. `/home/user/lauf/an-b-p1`). Ausgangslagen: „Neues Spiel“ für den Prolog, sonst die Kontrollpunkte der Welt-Prüfer aus `kontrollpunkte/<abschnitt>/` (je Sprung ein frischer Prozess, Stand im Hauptmenü geholt). Nichts im Code ausgelöst.
- **Aufnahme und ihre Grenze.** Der Container rendert mit Software-Grafik neben zwei weiteren Godot-Prozessen nur rund 6 bis 10 Bilder je Echtsekunde. Ein Film in Tempo 1 mit 12 Bildern/s hat deshalb ungleiche Abstände (Eröffnung: Median 0,105 s statt 0,083 s, 114 von 708 Abständen über dem 1,6-fachen Soll, größter 0,34 s). **Solche Filme zeigen, ob und wann etwas läuft, aber nicht, ob es ruckelt.** Für das Urteil „rund / brauchbar / schwach“ wird deshalb in **Zeitlupe** gefilmt: `film an NAME 30`, danach `tempo 0.25` (oder `film an NAME 20` und `tempo 0.5`). Das Spiel rechnet dann je gerendertem Bild nur 0,04 Spielsekunden weiter; jedes Animationsbild ab 40 ms Dauer wird erfasst, die Abstände in Spielzeit sind gleichmäßig. Die GIFs laufen in Spieltempo (Bildrate aus `fps.txt`). Prüfung der Abstände über die Änderungszeit der Bilddateien: `werkzeuge/an-b_film.py FILMORDNER` (ohne weitere Angaben nur die Zeitprüfung).
- Je Szene ein Kontaktbogen aus Einzelbildern (angesehen) und, wo es etwas zu zeigen gibt, ein GIF als Ausschnitt unter `belege/an-b/`.
- Urteil je Animation: **rund** (gleichmäßig, keine Sprünge, Übergänge sauber), **brauchbar** (läuft, kleine Schwäche, fällt beim Spielen kaum auf), **schwach** (fällt auf; mit GIF belegt).

### Prolog

#### Szenenliste Prolog

| Nr. | Raum | Auslöser | Figur, Animation | Art | Kommt sie, sitzt sie? | Ablauf im Spiel | Urteil / Fund |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-01 | Wohnzimmer | Eröffnung nach „Neues Spiel“ | Max liegt auf dem Sofa (`pose` liegen), redet im Liegen | Pose, Reden | ja; Mund bewegt sich am liegenden Kopf, Handy über dem Gesicht | – | in Ordnung (wie `pr-p`) |
| P-02 | Wohnzimmer | Zeile `P0_WOHN_MAX_0060` „…“ und `0070` | Max setzt sich auf, steht auf (`vom_sofa_aufstehen`, 9 Bilder), streckt sich | Posenfolge | ja, zur Zeile; Decke bleibt auf dem Sofa liegen | Liegen → Sitzen ist eine **Überblendung** (zwei halb durchsichtige Max für rund 0,2 s), danach gleichmäßig über Sitzen, Vorbeugen, Stehen; kurze Streck-Pose mit den Händen am Kopf, dann Reden | brauchbar (Überblendung statt Zwischenbild; Film `eroeffnung`, Bilder 631–650) |
| P-03 | Wohnzimmer | Bodenklick | Max `walk` seitlich, schräg nach vorn | Gang | Start ohne Verzögerung, Halt ohne Nachrutschen | Zeitlupe 30 Bilder/s: Beine wechseln gleichmäßig, rund 133 px/s bei Skala 0,95, Schrittfolge 8 Bilder je 0,48 s passt zur Strecke (kein sichtbares Rutschen), Kopf und Rumpf ruhig | rund (Film `gang_wohn`, Bilder 33–68) |
| P-04 | Wohnzimmer | Rechtsklick Fernseher | Max `talk` beim Ansehen | Reden | Mund bewegt sich, Hände bleiben in der Tasche (so gewollt) | gleichmäßig, kein Sprung zurück in den Stand | rund |
| P-05 | Treppenhaus | Klick Thunfischdose | Max greift (`benutzen`/`aufheben`) | Geste | kommt **vor** der Zeile; Arm geht waagerecht auf Brusthöhe nach vorn, die Dose liegt auf Hüfthöhe im Karton; die Dose verschwindet erst nach beiden Textzeilen (im Lesetempo rund 8 s nach dem Griff) | Geste selbst gleichmäßig: Arm vor, Hand an die Brust, Hand in die Tasche | brauchbar; **R5-AN-54** |
| P-06 | Treppenhaus | Klick Ausgang Dachboden | Max `treppe_walk` (17 Bilder) | Sonderbewegung | geht erst nach links zum Treppenfuß, steigt dann; Füße stehen auf den Stufen, das Geländer liegt richtig **vor** ihm; Aufstieg 4,6 s | gleichmäßig, kein Rutschen, kein Sprung am Antritt | rund; [`belege/an-b/p_treppe_max_steigt.gif`](../belege/an-b/p_treppe_max_steigt.gif), `p_treppe_gelaender_vor_max_gut.png` |
| P-07 | Dachboden | Szene „Opas Auftrag“ (130 s) | Opa `erklaeren` statt `talk` (7 Zeilen), `talk`; Max `talk`, `talk_hand` | Reden, Redegeste | Gesten kommen zu den Zeilen. **Max steht die ganze Szene mit dem Rücken zu Opa** (Blick nach rechts zur Wand, Opa spricht in seinen Hinterkopf, Opas Hände liegen auf Max' Rücken). Opa „zeigt auf den Fernseher“ nur als Handbewegung in Max' Richtung; der Fernseher steht hinter ihm | Opas Hände wechseln gleichmäßig zwischen drei Stellungen, Mund deutlich; kein Zucken | Ablauf rund, Einbau schwach; **R5-AN-51**, bestätigt R5-P-27, R5-P-12 |
| P-08 | Dachboden | 40 s nichts tun (vor P1) | Opa `idle`, `walk` (12 Bilder), `werkbank`, `kopf_kratzen`; Max Warte-Geste (`kopf_kratzen`) nach rund 25 s; Pixel `schlafen` | Stehen, Gang, Warte-Gesten | Opa geht vom Gerät zur Werkbank und hantiert; Max kratzt sich nach 25 s den Kopf | Opas Gang: gleichmäßig, gebeugt, Schrittweite passt (kein Rutschen); er dreht ohne Zwischenbild um und läuft über den schlafenden Pixel hinweg (verdeckt ihn ganz). `werkbank` spielt frei im Raum, 100 px vor der Werkbank, mit Blick zum Spieler. Pixels Schlaf-Schleife: Flanke hebt und senkt sich, keine Naht zu sehen | rund (Gang, Schlafen), brauchbar (Werkbank ohne Werkbank); [`belege/an-b/p_dach_opa_gang_und_werkbank.gif`](../belege/an-b/p_dach_opa_gang_und_werkbank.gif) |
| P-09 | Dachboden | Klick Dosenöffner | Max geht zur Werkbank, greift | Gang in die Tiefe, Geste | Max wird beim Gehen nach hinten stufenlos kleiner (0,94 → 0,86), kein Sprung | gleichmäßig | rund |
| P-10 | Dachboden | offene Dose auf Pixel (Weck-Szene, 90 s) | Max `benutzen`; Pixel `aufwachen` (3 Bilder), `stehen`, `talk` (sitzend), `hinlegen` (6 Bilder); Opa geht heran | Geste, Posenfolge, Reden | Max hält die Dose auf Brusthöhe nach rechts, Pixel liegt zu seinen Füßen (bestätigt R5-P-28). Opa „drückt aufs Halsband“ ohne Bewegung. Zeigertext bleibt stehen (R5-P-29) | `aufwachen`: eingerollt → Sprungpose → klein → groß, „pumpt“ (bestätigt den Kandidaten von `pr-p`). **Beim Reden wechselt Pixel bei jeder neuen Zeile für rund eine Sekunde vom Sitzen ins Stehen und zurück** (7 Wechsel in 90 s). `hinlegen`: Stehen, Sitzen, flach, einrollen, Schwanz legt sich an: gleichmäßig | `aufwachen` schwach, Reden schwach (**R5-AN-52**), `hinlegen` rund; [`belege/an-b/p_dach_wecken_pixel_aufwachen_max_ueber_pixel.gif`](../belege/an-b/p_dach_wecken_pixel_aufwachen_max_ueber_pixel.gif), `p_dach_pixel_reden_wechsel_sitzen_stehen.gif`, `p_dach_pixel_hinlegen.gif` |
| P-11 | Dachboden | gefüllte Tasse auf Pixel (Ende P1) | Pixel `springen` auf die Werkbank, sitzt dort, redet; Max `handy` | Sprung, Reden | Sprung kommt nach Opas „Die spül ich dreimal“; Tasse und Fressen haben kein Bild (Kandidat von `pr-p`) | Sprung in zwei Teilen: kleiner Hüpfer nach vorn, zurück auf den Boden, ein Bild aufrecht sitzend, dann mit einem Satz hoch über die Werkbank und herunter auf die Platte (1,3 s). Liest sich als zwei verschiedene Sprünge | schwach (bestätigt `pr-p`); [`belege/an-b/p_dach_pixel_sprung_werkbank.gif`](../belege/an-b/p_dach_pixel_sprung_werkbank.gif) |
| P-12 | Dachboden | Bügel nehmen, Bügel auf Zapp-O-Mat (P2) | Max greift am Schrank, `benutzen` am Gerät; Bildschirm: Rauschen wird bunt | Geste, Effekt | Greifen am rechten Bildrand halb verdeckt; `benutzen` zur Zeile `0480`; Rauschen läuft als Schleife ohne sichtbare Naht | gleichmäßig | rund |
| P-13 | Dachboden | Drehknopf (P3) | Max `benutzen` am Knopf; Bildschirm: Wirbel; Opa `panik` (Arm hoch, 12 Bilder) | Geste, Effekt, Redegeste | `benutzen` vor „Kanal 3“; der Wirbel erscheint mit Opas „Halt!“; `panik` genau auf der Zeile, danach zurück in den Stand ohne Sprung. Hier schaut Max zu Opa | gleichmäßig; Wirbel dreht ruhig | rund, gut gesetzt |
| P-14 | Dachboden | Reisetasche, Zettel (P3) | Opa „reicht die Tasche“, „steckt einen Zettel ein“ | – | **keine Bewegung**: beide stehen, die Gegenstände wechseln nur im Text (bestätigt `pr-p`, Kandidat „Übergabe“) | – | fehlt (Liste unten) |
| P-15 | Dachboden → Dorfplatz | Abreise | Kreisblende, Schwarzblende | Übergang | Kreisblende schließt sich auf den Fernseher, **öffnet sich wieder auf die unveränderte Szene** (Max, Opa, Pixel stehen da), 1,5 s später Schwarzblende. Niemand wird eingesaugt (bestätigt `pr-p`) | Blenden selbst gleichmäßig | schwach als Höhepunkt (Liste unten) |
| P-16 | Dorfplatz | Ankunft | Max liegt (`fallen`-Endbild), steht auf; Pixel sitzt, `talk`, `schnuppern` | Pose, Reden | Max liegt beim Aufblenden schon; Aufstehen fällt unter die Nahansicht des Zettels (nach dem Schließen steht er) | – | brauchbar |
| P-17 | Dorfplatz | Toadi kommt (Zeile `W1_ANK_TOA_0100`) | Toadi `walk`, `auf_max_zeigen` (vor `0120`), `talk` | Gang, Geste, Reden | Toadi erscheint am rechten Bildrand, geht drei Bilder weit und bleibt bei Bild-x 610 stehen, 290 px von Max entfernt; das ganze Gespräch (100 s) läuft zwischen Bildmitte und Bildrand. Die Zeige-Geste kommt zur richtigen Zeit, ist bei Skala 0,53 (Figur rund 60 px hoch) aber nur ein Armzucken | Gang zu kurz für ein Urteil; Geste gleichmäßig, aber nicht lesbar | schwach im Einbau; **R5-AN-53**; [`belege/an-b/w1_dorf_ankunft_toadi_am_bildrand.gif`](../belege/an-b/w1_dorf_ankunft_toadi_am_bildrand.gif) |

#### Funde Prolog

| ID | Raum | Figur/Objekt, Animation | Priorität | Kategorie | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R5-AN-51 | Dachboden | Max, Blickrichtung in der Szene „Opas Auftrag“ | wichtig | Animation / Positionierung | Max kommt von der Bodenluke und bleibt die ganze Szene (130 s, Tempo 1) nach rechts gewandt stehen, mit dem Rücken zu Opa. Opa steht 67 px links hinter ihm und redet in seinen Hinterkopf, Opas Hände überdecken Max' Rücken; Max' Redegesten gehen zur Schrankwand. In P3 schaut Max dagegen zu Opa. Ergänzt R5-P-27 (Standbild) und R5-P-12/-23 (Figuren ineinander). | [`belege/an-b/p_dach_auftrag_max_steht_mit_dem_ruecken_zu_opa.png`](../belege/an-b/p_dach_auftrag_max_steht_mit_dem_ruecken_zu_opa.png) (Bilder 20, 70, 112, 330 des Films `auftrag`); Lauf `an-b-pa`: „Neues Spiel“, `klick @teetasse`, `@ausgang_treppenhaus`, `@thunfischdose`, `@ausgang_dachboden` | Vor der ersten Zeile `C.player.schauen_zu(opa.x)` und einen Standpunkt mit 90 bis 100 px Abstand; Opa bei der Zeile „Darf ich vorstellen“ zum Gerät drehen. |
| R5-AN-52 | Dachboden (Weck-Szene, Ende P1) | Pixel, Wechsel `talk` (sitzend) ↔ Ruhe `stehen` | wichtig | Animation | Nach dem Aufwachen ist Pixels Ruhebild das Stehen auf vier Beinen mit erhobenem Schwanz, sein Redebild das Sitzen. Bei jedem Zeilenwechsel einer Kaskade und bei jeder Zwischenzeile von Max fällt er für 0,6 bis 1 s ins Stehen und setzt sich mit der nächsten Zeile wieder: 7 Wechsel in 90 s, jedes Mal ändern sich Umriss und Höhe der Figur auf einen Schlag. | [`belege/an-b/p_dach_pixel_reden_wechsel_sitzen_stehen.gif`](../belege/an-b/p_dach_pixel_reden_wechsel_sitzen_stehen.gif); Film `wecken`, Wechsel bei den Bildern 328/333, 469/487, 627/645, 712/753, 888/906, 978/1019, 1172/1191 | Solange eine Szene läuft, Ruhe = Sitzen (dasselbe Grundbild wie `talk`); `stehen` nur direkt nach dem Aufwachen und vor dem Hinlegen. |
| R5-AN-53 | Dorfplatz (Ankunft Welt 1) | Toadi, Auftritt, `auf_max_zeigen`, Gespräch | wichtig | Positionierung / Animation | Toadi bleibt nach drei Schritten am rechten Bildrand stehen (Raum-x 720, Bild-x 610 bei Kamera 110) und führt von dort die ganze Ankunftsszene (rund 100 s). „Hilfe! Ein Held!“ und die Zeige-Geste „Du!“ gehen über 290 px Leerraum; die Geste ist bei Skala 0,53 nicht zu erkennen. Der Auftritt selbst ist kein Rennen (Regie: „rennt heran“), sondern ein Erscheinen am Rand. | [`belege/an-b/w1_dorf_ankunft_toadi_am_bildrand.gif`](../belege/an-b/w1_dorf_ankunft_toadi_am_bildrand.gif) (Film `ankunft`, Bilder 196–290) | Toadi mit `laufen_zu` bis auf 60 bis 80 px an Max heranrennen lassen (Ziel etwa Raum-x 500), danach `keuchen`; Kamera so setzen, dass beide im mittleren Drittel stehen. |
| R5-AN-54 | Treppenhaus, Wohnzimmer, Dachboden | Max, Greifen (`aufheben`/`benutzen`) beim Nehmen | kosmetisch | Animation / Timing | Die Greif-Geste läuft vor dem Text; der Gegenstand verschwindet erst nach dem Text (`INVENTAR +` kommt nach der letzten Zeile). Im Lesetempo liegt die Dose noch rund 8 s im Karton, nachdem Max sie „eingesteckt“ hat. Außerdem greift Max auf Brusthöhe nach vorn, auch wenn der Gegenstand tiefer liegt (Karton auf Hüfthöhe, Tasse auf dem Couchtisch). | Film `trep`, Bilder 238–262 (Lauf `an-b-pa`); Verlauf: `[58.1] SAGT P0_TREP_MAX_0190`, `[58.8] INVENTAR + thunfischdose` | Prop auf dem Bild der Geste ausblenden, in dem die Hand am Gegenstand ist; für tiefe Gegenstände die vorhandene Bewegung `aufheben` (vom Boden) nehmen. |

### Welt 1

#### Szenenliste Welt 1

| Nr. | Raum | Auslöser (Stand) | Figur, Animation | Art | Kommt sie, sitzt sie? | Ablauf im Spiel | Urteil / Fund |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W1-01 | Dorfplatz | Bodenklicks quer über den Platz (Lauf `an-b-pa`, direkt nach der Ankunft) | Max `walk` bei Skala 0,53 bis 0,68, Kamera fährt mit | Gang, Kamera | Kamera setzt ohne Anlauf ein und hält ohne Auslauf, bleibt aber gleichmäßig (4 bis 5 px je Bild bei 25 Bildern/s über 65 Bilder, kein Ausreißer) | Schritt und Strecke passen; Max wird nach vorn stufenlos größer | rund (Film `dorf_gang`, Bilder 1468–1557) |
| W1-02 | Taverne | 30 s nichts tun (`w01_taverne_anfang`) | Humbert `polieren` (Ruhe), Gollo `ringschachtel` (Ruhe), Minka, Huhn `idle`, Fondue-Dampf, Kaminfeuer | Ruhe-Schleifen, Ambiente | Humbert wischt, hebt den Krug, prüft: klar lesbar, Takt 150 ms, keine Naht. Gollo duckt sich über die Schachtel und richtet sich wieder auf, rund alle 1,2 s: der ganze Körper pumpt auf und ab. Minka und Huhn atmen **im selben Takt** (Bildwechsel beider in denselben Filmbildern 5, 16, 28, 40 …). Minkas `putzen` und Bertas `plustern` kamen in 30 s nicht | Humbert rund, Gollo brauchbar, Stand-Schleifen brauchbar; **R5-AN-57**; [`belege/an-b/w1_tav_humbert_polieren_gollo_ringschachtel.gif`](../belege/an-b/w1_tav_humbert_polieren_gollo_ringschachtel.gif) |
| W1-03 | Taverne | Wechsel zu Pixel, Klick auf Minka (R1a) | Pixel `walk` quer durch den Raum, `minka_umgarnen` (8 Bilder), `talk`; Minka `talk`, Abgang; Max läuft mit | Gang Vierbeiner, Geste, Reden | Pixel trabt 365 px in 3,4 s, Max folgt im eigenen Tempo dahinter. Umgarnen kommt nach „Miau?“: Pixel streicht mit erhobenem Schwanz um Minka. **Danach setzt sich Pixel genau auf Minkas Platz und verdeckt sie rund 25 s lang ganz** (seine vier Schmeichel-Zeilen gehen an eine unsichtbare Katze); erst bei ihrem Abgang läuft sie hinter ihm hervor | Trab gleichmäßig, Pfoten wechseln, kein Gleiten; Umgarnen flüssig | Gang rund, Geste rund, Platzierung schwach; **R5-AN-55**; [`belege/an-b/w1_tav_pixel_gang_quer.gif`](../belege/an-b/w1_tav_pixel_gang_quer.gif), `w1_tav_r1a_pixel_umgarnt_dann_sitzt_er_auf_minka.gif` |
| W1-04 | Taverne | Thunfischdose auf Gollo (R1c, `w05_vor_R1c`) | Gollo `talk`, `ring_werfen` (mit `W1_TAV_GOL_1210`); Humbert kommt zurück | Reden, Geste, Auftritt | Max steht vor Gollo und dem Fondue-Topf und verdeckt Gollos linke Hälfte (bestätigt R5-W1-04). Der Wurf: Gollo duckt sich, dreht sich zum Topf; ein fliegender Ring ist nicht zu sehen, die Bewegung verschwindet hinter Max. Humbert „kommt staubig aus dem Keller“: er **steht von einem Bild aufs nächste hinter der Theke** (kein Gang, keine rückwärts gespielte Keller-Bewegung, wie Entscheidung 6 der Gesten-Regie sie vorsieht) | Gollos Reden ohne Größensprung (W1-05 behoben bestätigt); Wurf selbst gleichmäßig | Reden rund, Wurf schwach im Einbau, Auftritt fehlt; **R5-AN-56** |
| W1-05 | Zauberstab-Laden | Käsefondue auf Kochlöffel (R2, `w08_vor_R2`) | Max `kochloeffel` (vor `W1_STAB_STA_0510`), Stabmacher `talk` mit Zeigearm | Geste, Reden | Geste kommt vor der Zeile des Stabmachers (Max reißt die Arme hoch, der Löffel klebt); Pixel sitzt deckungsgleich vor Max' Beinen (bestätigt R5-W1-04) | Geste kurz, ohne Sprung zurück in den Stand; Stabmacher zeigt beim Reden gleichmäßig | brauchbar |
| W1-06 | Dorfplatz | voller Eimer auf den Erdfleck (R8, `w11_bohne_gepflanzt`) | Max `bohne` (11 Bilder): kniet, pflanzt, steht auf, gießt mit Wasserstrahl; Bohnenranke | Posenfolge, Effekt | Geste vor „Gießen.“, an der richtigen Stelle. **Die Ranke steht von einem Bild aufs nächste in voller Höhe da** und wackelt dann 1,5 s nach; der Erzählersatz „Die Ranke schießt aus dem Boden, schraubt sich am Brunnen vorbei“ kommt erst danach. Max steht bei Skala 0,40 (rund 75 px hoch) im Fuß der Ranke | `bohne` gleichmäßig und gut lesbar, Wasserstrahl in zwei Bildern; Ranke: kein Wachsen | Geste rund ([`belege/an-b/w1_dorf_r8_max_pflanzt_und_giesst_gut.gif`](../belege/an-b/w1_dorf_r8_max_pflanzt_und_giesst_gut.gif)), Ranke schwach (**R5-AN-59**, `w1_dorf_r8_giessen_ranke_steht_schlagartig.gif`) |
| W1-07 | Troll-Brücke | Fell auf Pixel (R3), danach Pixel, Schmiede-Ziege, XXL-Ziege anklicken (R4a, `w16_vor_R3_fell`) | Pixel im Fell (`pixel_ziege`), Ziegen `gehen`, Waldemar `regelbuch`, `talk` | Verwandlung, Gang Vierbeiner | Pixel wird ohne Übergang weiß (Fell), bleibt bei Max sitzen und redet. **Keine der drei „Ziegen“ geht über die Brücke:** Pixel bleibt sitzen (Zeile „Ich gehe. Auf allen vieren.“), die Schmiede-Ziege steht von einem Bild aufs nächste mitten auf der Brücke, die XXL-Ziege springt genauso dorthin und verdeckt dann Schmiede-Ziege und Waldemar; für fünf Bilder steht dabei ein zweiter weißer Pixel auf der Brücke | Gangarten `gehen` nicht zu sehen | schwach; **R5-AN-58**; [`belege/an-b/w1_bruecke_r4a_ziegen_springen_auf_die_bruecke.gif`](../belege/an-b/w1_bruecke_r4a_ziegen_springen_auf_die_bruecke.gif) |
| W1-08 | Schmiede | 14 s nichts tun (`w13_vor_bestellung`, Schmiede betreten) | Schmied `haemmern` (Ruhe, 7 Bilder) mit Funken, Esse | Ruhe-Schleife, Effekt | Zyklus 0,97 s: stehen, ausholen, schlagen; die Funken sitzen genau auf dem Schlagbild am Amboss | gleichmäßig, Takt über 14 Zyklen ohne Abweichung (Bildwechsel alle 18 Filmbilder), keine Naht | rund; [`belege/an-b/w1_schmied_haemmern_mit_funken_gut.gif`](../belege/an-b/w1_schmied_haemmern_mit_funken_gut.gif) |
| W1-09 | Schmiede | Krug auf die Ziege ohne Rezept (`w13`) | Max `talk` | – | nur die Ablehnzeile `W1_SCHM_MAX_0430`; das Melken selbst (`melken`) setzt den Stand `w27` voraus und wurde von `pr-w1` gefilmt (gut, aber nach 1 s vorbei) | – | nicht erneut geprüft |
| W1-10 | Abstellkammern | Schwerter-Bündel nehmen, auf Humbert (R12, `w36_kammern_anfang`) | Smaugi `staubwedel` (Ruhe), `kram_hergeben` (vor den Zeilen), `schniefen` statt `talk`; Humbert `talk` | Ruhe-Schleife, Geste, Redegeste | Alle Gesten kommen zur richtigen Zeile. Humbert, Grimmzahn, Zeldina und Smaugi stehen als Traube in der Raummitte, Max dahinter halb verdeckt. **`schniefen` ist heller und blasser gezeichnet als Stand und Reden:** Smaugi wechselt beim Schniefen sichtbar die Farbe | Wedeln und Hergeben gleichmäßig; Schniefen: Farbsprung bei jedem Wechsel | Gesten rund, `schniefen` schwach; **R5-AN-60**; [`belege/an-b/w1_kammern_smaugi_schniefen_heller.gif`](../belege/an-b/w1_kammern_smaugi_schniefen_heller.gif) |
| W1-11 | Thronsaal | Socke, dann Kochlöffel auf Moderwort (R13, `w40_thronsaal_anfang`) | Moderwort `niesen` (vor `W1_THRO_MOD_0250`), `talk`; Max `benutzen` | Geste, Reden | `niesen` sitzt auf der Zeile (Arm vors Gesicht, Kopf zurück). Max steht dabei Nase an Nase in Moderwort; der Stab fliegt nicht, Zeldina fängt nichts, Pixel „wechselt die Seite“ nur im Text (bestätigt R5-W1-36) | Niesen gleichmäßig, Rückkehr in den Stand ohne Sprung | Geste rund, Szene schwach (R5-W1-36) |
| W1-12 | Dachboden → Nil-Delta | zweiter Dreh am Knopf (`w44_zs1_gepackt`) | Abreise, Ankunft Welt 2 | Übergang | Abreise: nur Schwarzblende, Max steht am Gerät (keine Kreisblende, kein Einsaugen); die Inventarleiste klappt während der Szene dreimal auf. Ankunft: Max und Pixel stehen beim Aufblenden schon am Steg („Ich bin auf dem Kopf gelandet, und zwar auf deinem“ ohne Bild) | Blende gleichmäßig | schwach als Übergang (Liste „Fehlende Animationen“) |

Nicht erneut gefilmt, weil `pr-w1` sie in Tempo 1 belegt hat und sich nichts anderes ergab: R7 Waldemars Lied (außerhalb des Bildes, R5-W1-17), R11b Besen und Haare (gut; Auflösung fehlt, R5-W1-27), Klassenzimmer Alwin `ruehren` (R5-W1-21), R4c Fußbad (GD-W1-10), R3 Lieferszene (R5-W1-40), Welt-Ende und Werbeblock (R5-W1-37).

#### Funde Welt 1

| ID | Raum | Figur/Objekt, Animation | Priorität | Kategorie | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R5-AN-55 | Taverne | Pixel und Minka, R1a | wichtig | Positionierung / Animation | Nach dem Umgarnen sitzt Pixel bei (185, 292) deckungsgleich vor Minka (sie ist kleiner und liegt eine Ebene dahinter). Während seiner Zeilen `W1_TAV_PIX_0950` bis `0970_2` ist sie nicht zu sehen; ihr „Mrrr.“ und „Miau.“ kommen aus Pixel heraus. | [`belege/an-b/w1_tav_r1a_pixel_umgarnt_dann_sitzt_er_auf_minka.gif`](../belege/an-b/w1_tav_r1a_pixel_umgarnt_dann_sitzt_er_auf_minka.gif) (Film `r1a_text`, Bilder 57–225); `stand holen w01_taverne_anfang`, `taste tab`, `klick @minka` | Pixel nach dem Umgarnen 40 px rechts neben Minka absetzen, Blick zu ihr. |
| R5-AN-56 | Taverne | Gollo `ring_werfen`; Humbert, Rückkehr nach R1c | wichtig | Animation / Positionierung | (a) Der Ringwurf, die Pointe von R1c, spielt hinter Max: Max' Gehe-Punkt (247, 264) liegt 35 px vor Gollo (282, 264) und genau zwischen Kamera und Topf. Ein Ring als Gegenstand fliegt nicht. (b) Humbert erscheint zur Erzählzeile `W1_TAV_NAR_1240` ohne Bewegung hinter der Theke (ein Bildwechsel bei Filmbild 1173). Ergänzt R5-W1-04. | Film `r1c` (Lauf `an-b-pa`), Bilder 535–640 und 1172–1176; `stand holen w05_vor_R1c`, `klick inv:thunfischdose`, `klick @gollo` | Max für die Szene links neben den Topf stellen (etwa x 215), Ring als kleines Prop im Bogen in den Topf (4 Bilder, wie Bertas Sprung); Humbert mit `geste("keller")` rückwärts oder mit `laufen_zu` von der Kellertür hereinholen. |
| R5-AN-57 | alle Räume mit Nebenfiguren (gesehen: Taverne) | Stand-Schleifen `idle` (4 Bilder, 320 ms) | kosmetisch | Animation | Alle Nebenfiguren mit der Standard-Stand-Schleife beginnen sie beim Betreten des Raums gleichzeitig und bleiben im Gleichtakt: Minka und Berta wechseln ihre Bilder in denselben Filmbildern. Mit mehreren Figuren im Bild liest sich das als gemeinsames Pumpen. | Messung an Film `tav_ruhe` (Ausschnitte Minka und Huhn: Wechsel jeweils bei Bild 5, 16, 28, 40, … 550) | Beim Start jeder Figur einen zufälligen Versatz in die Schleife geben (`seek` um 0 bis 1,28 s) oder die Dauer je Figur leicht streuen (300 bis 360 ms). |
| R5-AN-58 | Troll-Brücke | Pixel im Fell, Schmiede-Ziege, XXL-Ziege, R4a | wichtig | Animation | Das Rätsel „in der richtigen Reihenfolge über die Brücke“ zeigt kein Gehen. Pixel bleibt bei (222, 296) sitzen; die Schmiede-Ziege erscheint zwischen zwei Filmbildern (0,05 s) auf der Brückenmitte, die XXL-Ziege ebenso; kurz steht ein zweiter Pixel im Fell auf der Brücke. Die Gangfolgen `gehen` (je 8 Bilder) der drei Figuren kommen hier nicht vor. Die XXL-Ziege verdeckt danach Waldemar und die kleine Ziege (vgl. GD-W1-10). | [`belege/an-b/w1_bruecke_r4a_ziegen_springen_auf_die_bruecke.gif`](../belege/an-b/w1_bruecke_r4a_ziegen_springen_auf_die_bruecke.gif) (Film `r3`, Bilder 1038/1039 und 1122/1123); `stand holen w16_vor_R3_fell`, `klick inv:ziegenfell_vorleger`, `klick @pixel`, `klick @pixel`, `klick @schmiede_ziege`, `klick @xxl_ziege` | Jede Figur mit `laufen_zu(…, anim "gehen")` vom linken Ufer bis vor Waldemar führen (je 2 bis 3 s), Endplätze nebeneinander statt hintereinander; XXL-Ziege am linken Brückenkopf anhalten. |
| R5-AN-59 | Dorfplatz | Bohnenranke, R8 | wichtig | Animation / Timing | Die Ranke wächst nicht: Sie ist 0,3 s nach Max' „oder –“ vollständig da (Filmbild 135), wackelt 1,5 s und steht. Der Erzählersatz, der das Wachsen beschreibt, erscheint erst 1,6 s später über der fertigen Ranke. Max steht dabei im Rankenfuß. | [`belege/an-b/w1_dorf_r8_giessen_ranke_steht_schlagartig.gif`](../belege/an-b/w1_dorf_r8_giessen_ranke_steht_schlagartig.gif) (Film `r8`, Bilder 129–168); `stand holen w11_bohne_gepflanzt`, `klick inv:eimer`, `klick @erdfleck` | Ranke von unten nach oben aufdecken (Ausschnitt im Code über 0,8 bis 1 s, kein neues Bild nötig), Erzählzeile gleichzeitig starten, Max vorher zwei Schritte zurück. |
| R5-AN-60 | Abstellkammern | Smaugi `schniefen` | kosmetisch | Animation / Grafik | Die drei Bilder von `schniefen` (Redebewegung der Zeilen `W1_SMAU_SMA_0380`, `0540`, `0610`) sind deutlich heller und weniger gesättigt als `idle` und `talk`. Bei jedem Wechsel in die Geste und zurück springt die Farbe der ganzen, 250 px hohen Figur. | [`belege/an-b/w1_kammern_smaugi_schniefen_heller.gif`](../belege/an-b/w1_kammern_smaugi_schniefen_heller.gif) (Film `smaugi`, Bilder 604–656); `stand holen w36_kammern_anfang`, `klick @schwerter_buendel`, `klick inv:schwerter_buendel`, `klick @humbert` | Die drei Bilder auf die Palette des Stands umrechnen (gleiche Farbtabelle wie `idle`). |

### Welt 2

#### Szenenliste Welt 2

| Nr. | Raum | Auslöser (Stand) | Figur, Animation | Art | Kommt sie, sitzt sie? | Ablauf im Spiel | Urteil / Fund |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W2-01 | Nil-Delta | Ankunft aus Zwischenspiel 1 (echter Übergang), dann 20 s nichts tun und Bodenklicks quer | Max `walk`, Pixel `walk`, Fährmann `idle` (stützt sich auf die Stake), Sobek im Wasser | Gang, Ruhe-Schleifen | Ankunft ohne Lande-Animation (wie W1-12). Fährmann wippt im 4×320-ms-Takt, Sobek hebt und senkt sich mit etwa 2 s Periode | Max-Gang mit Kamera gleichmäßig, Pixel trabt hinterher und setzt sich; keine Naht in den Schleifen | Gang rund, Fährmann rund, Sobek rund (Filme `nil_ruhe`, `nil_gang`) |
| W2-02 | Thronsaal Ramses | 16 s nichts tun bei Kamera 0 und am rechten Ende (`w2_02_thron_anfang`) | Schreiber `idle`, Ramses `idle`, Hofkater `schwanz_zucken`, Fächerwedler `faecheln` | Ruhe-Schleifen | Schreiber senkt in 16 s nur leicht den Kopf, geschrieben wird nicht. Ramses atmet im 4×320-ms-Takt. Der Schwanz des Hofkaters zuckt regelmäßig. Der Fächerwedler schwingt den Fächer in drei Bildern zu 120 ms von Kopfhöhe bis zum Boden, also rund 100 px Weg je Bild | Fächer springt statt zu schwingen, er steht außerdem etwa 100 px neben Ramses und fächelt ins Leere | Schreiber brauchbar, Ramses rund, Hofkater rund, Fächerwedler **schwach: R5-AN-61**; [`belege/an-b/w2_thron_faecherwedler_drei_bilder_ruckt.gif`](../belege/an-b/w2_thron_faecherwedler_drei_bilder_ruckt.gif) |

#### Funde Welt 2

| ID | Raum | Figur/Objekt, Animation | Priorität | Kategorie | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R5-AN-61 | Thronsaal Ramses | Fächerwedler `faecheln` | wichtig | Animation ruckt | Dauerschleife aus drei Bildern zu 120 ms. Der Fächer legt zwischen zwei Bildern jeweils etwa ein Drittel des Wegs von Kopfhöhe bis zum Boden zurück; das Auge sieht drei Standbilder im Wechsel, kein Schwingen. Die Schleife läuft die ganze Zeit im Bild und ist die auffälligste Bewegung im Raum. | [`belege/an-b/w2_thron_faecherwedler_drei_bilder_ruckt.gif`](../belege/an-b/w2_thron_faecherwedler_drei_bilder_ruckt.gif) (Film `thron_rechts`); `stand holen w2_02_thron_anfang`, nach rechts laufen, zusehen | Sechs bis acht Bilder mit Zwischenstellungen und kleinerem Ausschlag (Fächer zwischen Kopf- und Schulterhöhe), an den Umkehrpunkten je ein Bild länger halten; den Fächerwedler näher an den Thron stellen. |

### Werkzeug

- [`werkzeuge/an-b_film.py`](../werkzeuge/an-b_film.py): Zeitprüfung eines Films (Bildabstände aus den Änderungszeiten), Kontaktbogen mit Bildnummern (`--bogen`, `--alle`, `--box`), GIF-Ausschnitt mit Größengrenze (`--gif`, `--max-kb`).
- Regieanweisungen aller Skripte als Auszug (nur Arbeitsdatei, nicht im Repo); die Liste „Regie ohne Geste“ von `an-a` (`belege/an-a/regie_ohne_geste.csv`, 128 Zeilen) dient als Hinweisliste für fehlende Animationen.
- `film an` stellt Tempo 1 ein; ein `tempo 0.25` **nach** `film an` gilt bis `film aus`. Die Bildrate in `fps.txt` ist dann Spielzeit, nicht Echtzeit.

## Kandidaten für bessere Animationen (aus den Welt-Durchgängen)

### Prolog

| Figur | Animation | Wo | Was stört | Beleg | Was gebraucht wird |
| --- | --- | --- | --- | --- | --- |
| Pixel | `aufwachen` (3 Bilder) | Dachboden, Weck-Szene | Sprung von eingerollt zu stehend ohne Zwischenpose; die Posen sind verschieden groß (die geduckte Pose ist sichtbar kleiner als die stehende), der Kater „pumpt“. | [`belege/pr-p/anim_pixel_aufwachen.gif`](../belege/pr-p/anim_pixel_aufwachen.gif), `anim_pixel_aufwachen_bogen.png` | 6 bis 8 Bilder: Ohr zuckt, Nase hebt sich, ein Auge, zweites Auge (so steht es im Erzählertext `P0_DACH_NAR_0290`), strecken, aufstehen; gleiche Größe wie `stehen`. |
| Pixel | `springen` (7 Bilder) | Dachboden, Ende P1, Sprung auf die Werkbank | Flugbahn springt: Luftpose am Boden, dann zwei Bilder Lauf am Boden, dann ein hoher Bogen bis über das Regal und Landung in Streckpose. Wirkt wie zwei verschiedene Sprünge. | [`belege/pr-p/anim_pixel_sprung_werkbank.gif`](../belege/pr-p/anim_pixel_sprung_werkbank.gif), `anim_pixel_sprung_werkbank_bogen.png` | Anlauf (2), Abdrücken (1), Flug in flachem Bogen zur Tischkante (3), Landen und Setzen (2); Weg als Kurve im Code, nicht höher als die Tischplatte plus eine Katzenlänge. |
| Opa | Szenenspiel | Dachboden, Auftrag-Szene (137 s) | Opa steht die ganze Szene auf einem Fleck; `walk`, `werkbank`, `panik`, `kopf_kratzen` kommen nicht vor. | [`belege/pr-p/dach_auftrag_szene_137s_zwei_figuren_am_rand.png`](../belege/pr-p/dach_auftrag_szene_137s_zwei_figuren_am_rand.png) | Keine neue Grafik nötig: vorhandene Animationen in die Szene einbauen; zusätzlich eine Zeige-Geste für Opa (4 bis 5 Bilder). |
| Max | Hinknien zur Katze | Dachboden, Weck-Szene und Servieren | Max steht aufrecht über Pixel; „unter die Nase halten“ und „servieren“ haben kein eigenes Bild. | [`belege/pr-p/dach_wecken_max_steht_auf_pixel.png`](../belege/pr-p/dach_wecken_max_steht_auf_pixel.png) | 5 bis 6 Bilder: in die Hocke gehen, Arm mit Dose bzw. Tasse nach unten, halten, aufstehen. |
| Pixel | Fressen | Dachboden, Servieren | Pixel bekommt die Tasse und steht nur da; gefressen wird im Text. | [`belege/pr-p/anim_pixel_sprung_werkbank.gif`](../belege/pr-p/anim_pixel_sprung_werkbank.gif) (Anfang) | 4 Bilder Kopf in der Tasse als Schleife; Tasse als kleines Prop vor ihm. |
| Max, Pixel | Einsaugen in den Zapp-O-Mat | Dachboden, Ende P3 (und jede Abreise) | Der Höhepunkt des Prologs ist eine Blende: Ein Kreis schließt sich auf den Fernseher und geht gleich wieder auf, Max und Opa stehen unverändert da, zwei Sekunden später wird das Bild schwarz. Niemand wird eingesaugt, Opas `panik` ist nicht zu sehen. Die Landung am Dorfplatz (Max fällt ins Bild und liegt auf dem Gesicht) ist dagegen gut. | [`belege/pr-p/anim_abreise_nach_welt_1.gif`](../belege/pr-p/anim_abreise_nach_welt_1.gif), `anim_abreise_irisblende_max_bleibt_stehen.png` | Max und Pixel als gestreckte, kleiner werdende Sprites zum Bildschirm ziehen (6 bis 8 Bilder oder Verformung im Code), Bildschirm blitzt, erst dann die Kreisblende; Opa mit `panik` daneben. |
| Opa, Max | Übergabe Reisetasche und Zettel | Dachboden, P3 | Tasche und Zettel wechseln nur im Text den Besitzer; Opa steht mit dem Gesicht an Max' Rücken. | [`belege/pr-p/dach_p3_szene_standbild.png`](../belege/pr-p/dach_p3_szene_standbild.png) | Tasche als Prop in Opas Hand, Geste „überreichen“ (4 bis 5 Bilder), Max `aufheben`; Standpunkte mit Abstand. |
| Max, Opa | Reden im Gespräch | Dachboden | Die Figuren stehen beim Gespräch ineinander (R5-P-12, R5-P-23); die Sprechanimation ist dadurch kaum zu sehen. | [`belege/pr-p/dach_max_opa_gesichter_ueberlappen_vierte_option_abgeschnitten.png`](../belege/pr-p/dach_max_opa_gesichter_ueberlappen_vierte_option_abgeschnitten.png) | Keine neue Grafik; Abstand herstellen. |

### Welt 1

| Figur oder Objekt | Bewegung | Datei | Bildzahl und Größe | Was daran schwach ist | Was man bräuchte |
| --- | --- | --- | --- | --- | --- |
| Zauberbesen (Turmkeller) | Lauf auf der Route, Abgang in die Kammer | `game/grafik/figuren/zauberbesen.png` | `fegen` 3 Bilder, 100 px hoch; `walk` = Standbilder | gleitet beim Fahren; Abgang in die Kammer wird nicht gespielt | Fege-Lauf von der Seite, 6–8 Bilder, etwa 48 × 100; kurzer „hinterherjagen“-Zyklus |
| Übungsbesen (Klassenzimmer) | jagt Pixels Haaren nach | `…/uebungsbesen.png` | `jagen` 5 Bilder, 74 px; `walk` = Standbilder | nur einmalige Geste, kein Laufzyklus | derselbe Besen-Lauf wie oben |
| Smaugi | Sitzen, Atmen, Reden | `…/smaugi.png` | `idle` 4, `talk` 4 Bilder, 250 px hoch | große Figur mit wenig Bewegung; `walk` = Standbilder | Atem-Schleife 8 Bilder (Bauch, Flügel), Blinzeln, Rauch aus den Nüstern |
| Huhn Berta | Flattern auf den Balken | `…/huhn.png` | `springen` 7 Bilder, 34–47 px; `walk` = Standbilder | Flucht ist ein Sprungbogen ohne Flügelschlag | Flattern 4–6 Bilder, etwa 40 × 40, Seitenansicht |
| Schwan (Wasserschloss) | Schwimmen | `…/schwan.png` | `idle` 4 Bilder, 79 px; `walk` = Standbilder | steht im Wasser | Schwimm-Schleife 4–6 Bilder mit Wasserring |
| Schmiede-Ziege, XXL-Ziege | Gehen von der Seite | `…/schmiede_ziege.png`, `…/xxl_ziege.png` | `gehen` 8 Bilder; 93 und 236 px hoch | XXL-Ziege schwankt in der Höhe 223–244 px (9 %) | Gehzyklus Vierbeiner von der Seite, 8 Bilder, sauber auf einer Fußlinie |
| Pixel im Ziegenfell | Gehen | `…/pixel_ziege.png` | `gehen` 8 Bilder, 56–61 px | Höhe schwankt, `walk` = Standbilder als Rückfall | Gehzyklus Katze mit Fell, 8 Bilder, etwa 64 × 60 |
| Waldemar | Musical-Nummer | `…/waldemar.png` | `musical` 3 Bilder in 16 Schritten, 270 px | drei Bilder für die größte Nummer der Welt | Tanz- oder Gesangsschleife 8–12 Bilder (Arme, Schritt), dazu Notenblasen als Effekt |
| Waldemar | Fußbad | `…/waldemar.png` | `fussbad` 2 Bilder | zwei Bilder | Hinsetzen 4–6 Bilder plus Planschen-Schleife 4 Bilder, Wasserspritzer als Effekt |
| Max | Laute spielen | `…/max.png` | fehlt | Max steht beim Spielen still | Zupfen 4–6 Bilder, 185 px hoch, Seitenansicht |
| Max | Melken | `…/max.png` | `melken` 8 Bilder × 140 ms, 136–141 px | im Spiel gesehen: gut lesbar, aber nach einer Sekunde vorbei und nur ein Durchgang | zwei bis drei Durchgänge oder eine Schleife „Armzug“ 4 Bilder, Milchstrahl in den Krug als Effekt |
| Niesrosen (Zauberwald) | Aufgehen, Pollenwolke | Hintergrund, kein eigenes Bild gefunden | fehlt | Rosen „öffnen sich“ nur im Text | Blüten-Schleife 4–6 Bilder (zu, halb, offen) und Wolken-Effekt |
| Fackeln (Bergwerk, Turm) | Flamme | Ambiente | nicht geprüft | laut `offene-punkte.md` Flammen nach dem Umrechnen blass | Feuer-Schleife 4–6 Bilder, 16 × 24 |
| Gollo, Grimmzahn, Minka | Reden | jeweilige Sheets | `talk` 4 Bilder | nur Mund, keine Geste (die Gesten-Fassungen sind zu groß und deshalb ungenutzt) | Rede-Geste in Standhöhe, 6–8 Bilder |

### Welt 2

| Figur | Animation | Wo | Was stört | Beleg | Was gebraucht wird |
| --- | --- | --- | --- | --- | --- |
| Max | Stadionlauf (fehlt; `barfuss` gibt es nur für den Lauf ohne Öl) | Stadion, Tag 1 | Max steht 100 s an der Startlinie, der Erzähler läuft für ihn. | [`belege/pr-w2/stadion_tag1_lauf_max_steht_leonidas_rennt_hinaus.png`](../belege/pr-w2/stadion_tag1_lauf_max_steht_leonidas_rennt_hinaus.png) | Lauf über die Bahn mit dem vorhandenen 8-Bilder-Lauf (Meshy-Clip plus Teile-Rig), geflügelte Sandalen als Zusatz am Fuß, zwei wegfliegende Sandalen als Effekt, Kamerafahrt. |
| Max | `katapult` (2 Bilder) | Werkstatt (Training), Hebel-Minispiel | Flug ohne Ortswechsel neben der Badewanne; im Minispiel ein graues Rechteck. | [`belege/pr-w2/werk_heureka_und_training_ohne_archimedes_max_fliegt_neben_der_wanne.png`](../belege/pr-w2/werk_heureka_und_training_ohne_archimedes_max_fliegt_neben_der_wanne.png), [`belege/pr-w2/hebel_minispiel_platzhalter_auswahl_verdeckt_korb.png`](../belege/pr-w2/hebel_minispiel_platzhalter_auswahl_verdeckt_korb.png) | 5 bis 6 Bilder (Hocken, Abheben, Streckung, Scheitel, Landung in der Hocke), als Bogen über dem Hebel bewegt; drei Weiten. |
| Pixel | Klettern und Sprung (fehlt) | Agora, R6a | „Klettert, springt, hängt kurz am Adler“ ist nur Text; Pixel sitzt. | [`belege/pr-w2/agora_r6a_pixel_klettert_nur_im_text.png`](../belege/pr-w2/agora_r6a_pixel_klettert_nur_im_text.png) | Sprung-Zyklus (Katzen-Sprung, 6 Bilder) an drei Stationen der Säule, Hänge-Pose, Fall; Sandale als Prop. |
| Archimedes | Rückkehr nach `heureka` (fehlt) | Werkstatt | Er bleibt draußen und spricht elf Zeilen von außerhalb. | wie oben | Normaler Gang zurück durch die Tür, eine Pose „zieht den Gürtel zu“. |
| Leonidas | Rückkehr nach `losrennen` (fehlt) | Stadion | „Zurück, außer Atem“ hat kein Bild; die Figur fehlt danach. | [`belege/pr-w2/stadion_nach_tag1_leonidas_fehlt_hermes_joggt_auf_pixel.png`](../belege/pr-w2/stadion_nach_tag1_leonidas_fehlt_hermes_joggt_auf_pixel.png) | Rücklauf mit demselben Zyklus gespiegelt, Keuch-Pose (2 Bilder). |
| Steinmetz | `meisseln` (2 Bilder, Schleife) | Nil-Delta | meißelt in die Luft, kein Werkstück. | [`belege/pr-w2/nil_steinmetz_meisselt_in_die_luft.png`](../belege/pr-w2/nil_steinmetz_meisselt_in_die_luft.png) | Steinblock als Prop vor der Figur; drittes Bild (Ausholen). |
| Sobek | Verbeugen im Wasser, Kriechen an Land | Nil-Delta | Verbeugung gibt es nur für das Land-Bild; im Wasser nichts, nach dem Duell liegt er im Sand. | [`belege/pr-w2/nil_sobek_nach_duell_im_sand_unter_faehrmann.png`](../belege/pr-w2/nil_sobek_nach_duell_im_sand_unter_faehrmann.png) | Kopf-Nicken im Wasser (3 Bilder), Aus-dem-Wasser-Kriechen (4 Bilder). |
| Opa, Sack | Übergabe, Verwandlung, Staubwolke; Pixel niest | Dachboden, Zwischenspiel 2 | 3 Minuten ohne Bewegung. | [`belege/pr-w2/zs2_ankunft_drei_minuten_standbild.png`](../belege/pr-w2/zs2_ankunft_drei_minuten_standbild.png) | Sack als Prop in zwei Fassungen mit Glitzer-Effekt, Staubwolke (4 Bilder), Nies-Geste für Pixel (3 Bilder). |
| Fährmann, Sobek | `staken`, `faehre_ziehen` | alle drei Stege | Die Fahrt hat kein Bild; der Raum wechselt hart. | – | Zwei Sekunden Abfahrt: Fähre als Prop gleitet aus dem Bild, Sobek zieht. |
| Hermes | `joggen` (Schleife) | Stadion, Büro | Dauerlauf ohne Pause wirkt nach Minuten mechanisch; steht in Pixel. | [`belege/pr-w2/stadion_nach_tag1_leonidas_fehlt_hermes_joggt_auf_pixel.png`](../belege/pr-w2/stadion_nach_tag1_leonidas_fehlt_hermes_joggt_auf_pixel.png) | Zwei Pausen-Gesten (auf die Sonnenuhr sehen, Beutel prüfen). |
| Ramses, Fächerwedler | Auftritt im Stadion (fehlt) | Stadion, Tag 1 | stehen plötzlich links im Sand. | [`belege/pr-w2/stadion_tag1_lauf_max_steht_leonidas_rennt_hinaus.png`](../belege/pr-w2/stadion_tag1_lauf_max_steht_leonidas_rennt_hinaus.png) (Bild 60) | Einblenden reicht; besser Sänfte oder Loge im Hintergrund. |

### Welt 3

| Rang | Stelle | Heute | Vorschlag | Aufwand |
| --- | --- | --- | --- | --- |
| 1 | R3a: Pixel geht zweimal am Automaten vorbei | sitzt still (R5-W3-26) | zwei gleiche Läufe mit dem vorhandenen Trab | klein |
| 1 | R13: Tasse, Piepsi, Opas Nachricht | nichts davon im Bild (R5-W3-24) | Pixel läuft zum Tisch, Tasse kippt (zwei Zustandsbilder), Piepsi ins Bild rücken, blaues Flackerbild für die Nachricht | mittel; Hologramm-Bilder gibt es laut W3-07 schon |
| 2 | Kammer 3: Tür springt auf, Bernd schwebt weg | Zustand wechselt nach dem Text | Zustandswechsel an den Anfang der jeweiligen Erzählzeile ziehen | klein (Reihenfolge im Skript) |
| 3 | Kammer 1: Portal | 8 s nach dem Erzähler | Portal mit der Zeile „Max drückt ab“ öffnen | klein |
| 4 | Übergaben und Tausche aus der Ferne (R12, Büro, Kammer 1 und 3, Kern, Eimer) | Max bleibt 200 bis 300 px weg | Gehe-Punkt vor der Aktion | klein je Stelle |
| 5 | Kammer 1: Bodenschalter | Max betritt ihn nie (R5-W3-07) | nach dem Tausch auf den Schalter laufen, Schalter-Zustand „gedrückt“ | klein bis mittel |
| 6 | Dachboden-Ankunft | 200 s Standbild | Opa hebt die Zelle (eine Pose), Pixel springt in die Kiste (vorhandener Sprung), Zelle auf die Werkbank | mittel |
| 7 | rote Pastille | harte Blende | Morphäus fängt den Kater (P30) oder wenigstens eine Schluck-Geste von Max | mittel (Grafik offen) |
| 8 | Ankunft Unterstadt | Max steht einfach da | F21 (Max in der Pfütze) | Grafik offen |
| 9 | erstes Aufwachen | Pixel sitzt am Boden statt auf Max' Brust; Tüte ohne Geste | Pixel springt von der Kapsel; vorhandene „gibt“-Geste für die Tüte | klein |
| 10 | R9a | Kalle spricht aus dem Off | Kalle mit Trommel kurz ins Bild oder die Zeile als Funkspruch kennzeichnen | klein |
| 11 | Turm: Locher, Konfetti | nur Text | G06 | Grafik offen |
