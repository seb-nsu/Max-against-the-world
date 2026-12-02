[← Übersicht](../bericht.md)

# Animationen gesamt

## Einordnung

Sebastians Vorgabe: nicht nur Einbau und Sinn prüfen, sondern auch, ob eine Animation ruckelt, rund läuft oder sonstige Schwächen hat, und zwar bei allen Arten, nicht nur beim Gehen. Dafür gab es zwei eigene Durchgänge neben den Welt-Prüfern:

- **Durchgang A** liest den Bestand aus den Dateien: jede Animation jeder Figur mit Bildzahl, Dauer, Schleifennaht (letztes gegen erstes Bild), Sprüngen zwischen den Bildern und Größenwechseln.
- **Durchgang B** sieht Animationen im laufenden Spiel in Spieltempo an, als Film und in Zeitlupe: Einbau, Tempo gegen Schrittweite, Übergänge, Blickrichtung, und ob sie an der richtigen Stelle der Handlung läuft. In zwei Teilen hat er 79 Szenen mit 129 Animationen aller Arten gesehen, darunter die Schlüsselszenen jeder Welt (Ankunft, Rätsel-Handlungen, Welt-Ende, Zwischenspiele). Der kleine Rest steht unter „Nicht geprüft (Durchgang B)“.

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

**Wie das zu lesen ist:** „Brauchbar“ heißt bei den Gesten meist: zwei bis vier Posenbilder (Stand, Zwischenpose, Pose) ohne weiche Übergänge. Das trifft 145 von 192 Gesten. Sie ruckeln nicht im engen Sinn, sie schalten um. Die Gänge der Menschen aus Meshy-Clip und Teile-Rig laufen rund; schwach sind die Gänge, die aus Stand-Bildern gebaut sind, und die der Tiere. Durchgang A sieht nur Einzelbilder und Messwerte; ob etwas im Spieltempo wirklich ruckelt oder rutscht, hat Durchgang B für 129 Animationen am laufenden Spiel entschieden.

**Die wichtigsten Funde aus den Dateien:**

1. **R5-AN-01:** Pixel ist beim Reden eine andere Zeichnung als im Sitzen. Bei jedem Satz wechselt der Kater sichtbar den Stil. Im Spiel bestätigt (R5-AN-52): Pixel sitzt beim Reden und steht in der Ruhe, bei jedem Zeilenwechsel springt die Figur, in der Weck-Szene siebenmal in 90 Sekunden.
2. **R5-AN-11:** In Welt 2 reden alle 21 Menschen über den Wechsel ganzer Posen statt über den Mund, fünf davon zwischen nur zwei Bildern. Die Mund-Schleife liegt noch als `talk_alt` im Bogen; die Behebung ist reine Datenarbeit.
3. **R5-AN-02:** Pixels Übergänge zwischen Sitzen und Stehen haben bis zu 43 % Größensprung und keine Zwischenposen.
4. **R5-AN-07:** Minkas Gang hat rosa Randpixel, und Stand und Gang blicken in verschiedene Richtungen.
5. **R5-AN-09:** Bei sechs Figuren passt die Schrittfolge rechnerisch nicht zum Lauftempo (Humbert, Waldemar, Rotkäppchen, XXL-Ziege, Fährmann zu schnelle Beine, Minka zu langsame). Das ist eine grobe Rechnung und als Verdacht zu lesen.
6. **R5-AN-12:** Beim Philosophen wechselt beim Reden das ganze Fass Farbe und Form.

Die Rangliste weiter unten nennt die zwanzig Animationen, deren Verbesserung am meisten bringt, mit dem, was jeweils gebraucht wird. Mehrere der vorderen Plätze brauchen keine neue Grafik: Pixels Reden und Stehen aus einem Bild, das Reden in Welt 2 über die vorhandene Mund-Schleife, die Gang-Tempi über Zahlen im Code, und die fertigen, nie gerufenen Bewegungen einsetzen.

**Urteil im laufenden Spiel (Durchgang B), 129 Animationen in 79 Szenen:**

| Art | geprüft | läuft rund | brauchbar | schwach |
| --- | ---: | ---: | ---: | ---: |
| Gang und Lauf | 22 | 13 | 6 | 3 |
| Stehen, Ruhe-Schleifen | 26 | 19 | 5 | 2 |
| Reden | 11 | 4 | 2 | 5 |
| Gesten, Posenfolgen | 37 | 17 | 8 | 12 |
| Sonderbewegungen (Sprung, Fall, Abschalten) | 6 | 1 | 2 | 3 |
| Verwandlungen, Effekte | 14 | 8 | 0 | 6 |
| Bewegte Requisiten | 4 | 3 | 1 | 0 |
| Zwischensequenzen, Übergänge | 9 | 1 | 3 | 5 |
| **Summe** | **129** | **66** | **27** | **36** |

„Schwach“ heißt hier: fällt beim Spielen auf. Bei 25 der 36 liegt es am Einbau (Ort, Zeitpunkt, Verdeckung) und nicht an den Bildern.

**Was Durchgang B zu Sebastians Fragen sagt:**

- **Ruckeln:** Das Spiel selbst ruckelt nicht; Gänge, Kamerafahrten und Tweens laufen in Zeitlupe gleichmäßig, auch in den nachgeholten Szenen. Ruck entsteht an zwei Stellen: bei zu wenigen Bildern (Fächerwedler mit drei Bildern, R5-AN-61; Pixels Aufwachen und Sprung; das Abschalten von M.U.T.T.I. in einer halben Sekunde, R5-AN-66; der Goblin mit der Spitzhacke) und bei hartem Zustandswechsel (Ziegen und Bohnenranke stehen von einem Bild zum nächsten da, R5-AN-58, R5-AN-59; Bernd und das Schloss in Kammer 3, R5-AN-71).
- **Rundlauf:** Keine Schleife mit sichtbarer Naht. Die Ruhe-Schleifen aller Nebenfiguren laufen aber im selben Takt, in vollen Räumen atmet der ganze Raum gleichzeitig (R5-AN-57).
- **Rutschende Füße:** Bei Max, Opa, Pixel, Hofkater, Leonidas, dem Klon und Rotkäppchen passen Schritt und Weg. Minka gleitet sichtbar (R5-AN-74, bestätigt R5-AN-07 und R5-AN-09), Waldemar trippelt und geht beim Abgang frei in der Luft (R5-AN-79), der Fährmann gleitet leicht (R5-AN-62), der Hausmeister in Welt 3 gleitet ganz ohne Schritte durch Max hindurch (R5-AN-65). Der Verdacht aus Durchgang A gegen die XXL-Ziege hat sich im Spiel nicht bestätigt, bei Humbert ist der Weg zu kurz für ein Urteil.
- **Übergänge:** Stand, Geste, Stand ist bei Max sauber. Die auffälligste Schwäche im Spiel ist Pixels Wechsel zwischen Reden und Ruhe (R5-AN-52). In Welt 2 wirkt das Reden über Posenwechsel als Umschalten, nicht als Sprechen (bestätigt R5-AN-11). Humbert und Minka springen vor dem Verschwinden für einen Moment in die Ruhepose zurück (R5-AN-73, R5-AN-74).
- **Zeitpunkt:** Das häufigste Muster der nachgeholten Szenen: Die Geste läuft vor der Zeile ab, und während der Text die Bewegung beschreibt, steht die Figur schon wieder (Melken, R5-AN-76; Zeitlupe im Turm, R5-AN-72; Pixels Haare, R5-AN-77). Umgekehrt wechselt in den Kammern 2 und 3 und im Kern das Bild erst nach dem ganzen Text (R5-AN-71).
- **Ort und Verdeckung:** Max steht in „Opas Auftrag“ 130 Sekunden mit dem Rücken zu Opa (R5-AN-51), Leonidas und die Schildkröte rennen erst los, wenn der Stadionlauf vorbei ist (R5-AN-63), der Ringwurf spielt hinter Max (R5-AN-56), Speer und Diskus am Finaltag gehen in Leonidas hinein, ein Geschoss fliegt nicht (R5-AN-68), beim Melken stehen zwei Ziegen übereinander (R5-AN-76), und die Effekte der Belohnungsszene im Zwischenspiel laufen 30 px groß am Bildrand, wo niemand hinsieht (R5-AN-69).
- **Übergänge zwischen den Welten:** Die Kreisblende am Welt-Ende öffnet sich auf die Szene, die man gerade verlässt, statt sich zu schließen (R5-AN-78, in allen drei Welten).

R5-AN-52, R5-AN-62 und R5-AN-74 bestätigen im Spiel, was Durchgang A an den Dateien gemessen hat (R5-AN-01, R5-AN-07, R5-AN-09); sie sind als eigene Kennungen geführt, weil sie den Einbau beschreiben.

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

## Durchgang B: Animationen im laufenden Spiel

### Wie geprüft wurde

- Fernsteuerung (`werkzeuge/cloud/fs`, echte Klicks, kein Testmodus), Lauf-Ordner `/home/user/lauf/an-b/…` (am 25.11. `/home/user/lauf/an-b-p1`). Ausgangslagen: „Neues Spiel“ für den Prolog, sonst die Kontrollpunkte der Welt-Prüfer aus `kontrollpunkte/<abschnitt>/` (je Sprung ein frischer Prozess, Stand im Hauptmenü geholt). Nichts im Code ausgelöst.
- **Aufnahme und ihre Grenze.** Der Container rendert mit Software-Grafik neben zwei weiteren Godot-Prozessen nur rund 6 bis 10 Bilder je Echtsekunde. Ein Film in Tempo 1 mit 12 Bildern/s hat deshalb ungleiche Abstände (Eröffnung: Median 0,105 s statt 0,083 s, 114 von 708 Abständen über dem 1,6-fachen Soll, größter 0,34 s). **Solche Filme zeigen, ob und wann etwas läuft, aber nicht, ob es ruckelt.** Für das Urteil „rund / brauchbar / schwach“ wird deshalb in **Zeitlupe** gefilmt: `film an NAME 30`, danach `tempo 0.25` (oder `film an NAME 20` und `tempo 0.5`). Das Spiel rechnet dann je gerendertem Bild nur 0,04 Spielsekunden weiter; jedes Animationsbild ab 40 ms Dauer wird erfasst, die Abstände in Spielzeit sind gleichmäßig. Die GIFs laufen in Spieltempo (Bildrate aus `fps.txt`). Prüfung der Abstände über die Änderungszeit der Bilddateien: `werkzeuge/an-b_film.py FILMORDNER` (ohne weitere Angaben nur die Zeitprüfung).
- Ab der Agora (Welt 2) war der Container schneller: Filme in Tempo 1 mit 12 Bildern/s hatten dort gleichmäßige Abstände (Median 0,093 bis 0,095 s, höchstens zwei Ausreißer je Film). Gesprächs- und Rätselszenen sind ab da in Tempo 1 gefilmt, Gänge weiter in Zeitlupe.
- Je Szene ein Kontaktbogen aus Einzelbildern (angesehen) und, wo es etwas zu zeigen gibt, ein GIF als Ausschnitt unter `belege/an-b/`.
- Urteil je Animation: **rund** (gleichmäßig, keine Sprünge, Übergänge sauber), **brauchbar** (läuft, kleine Schwäche, fällt beim Spielen kaum auf), **schwach** (fällt auf; mit GIF belegt).
- **Teil 2:** Gesprächs- und Rätselszenen in Tempo 1 mit 12 Bildern/s, Gänge in Zeitlupe (0,25 oder 0,5). Ausgangslagen sind die Kontrollpunkte der Welt-Prüfer; wo ein Gespräch nach dem Laden hängt (R5-W1-34), wurde vom letzten Stand davor mit echten Klicks hingespielt (Taverne ab `w01`, Brücke ab `w15`/`w23`). Im Code ausgelöst wurde nichts außer der dritten Umgehung von `pr-w2` (Inventarleiste verschieben, damit ein Gegenstand außerhalb der Leiste anklickbar wird): zweimal für den Messbecher (W2-11), einmal für den Essigkrug (W2-13). Die Stände `c_…u` von `pr-w2` enthalten dessen Umgehungen 1 und 2 (Archimedes und Leonidas versetzt) bereits.
- In den Zeilen von Teil 2 steht getrennt, wie die Bilder laufen und wie der Einbau wirkt (zum Beispiel „Geste brauchbar; Einbau schwach“). In die Zählung je Art geht wie in Teil 1 die Wirkung im Spiel ein.

### Ergebnis über alle Welten

79 Szenen im laufenden Spiel angesehen (Prolog 17, Welt 1 25, Welt 2 17, Welt 3 20; davon 30 in Teil 2), darin 129 einzelne Animationen mit Urteil.

#### Zählung je Art

| Art | geprüft | rund | brauchbar | schwach | Schwach sind |
| --- | --- | --- | --- | --- | --- |
| Gang und Lauf | 22 | 13 | 6 | 3 | Ziegen über die Brücke (springen statt gehen), Abgang des Hausmeisters (gleitet), Minka (läuft unter dem Fell durch, Pfoten rutschen) |
| Stehen, Ruhe-Schleifen | 26 | 19 | 5 | 2 | Fächerwedler `faecheln`, Goblin 1 `pickel` (zwei Posen) |
| Reden | 11 | 4 | 2 | 5 | Pixel (sitzt/steht im Wechsel), Smaugi `schniefen` (Farbe), Ramses (zwei Posen, kein Mund), Philosoph (Fass flackert), Sphinx (redet ohne Bewegung) |
| Gesten, Posenfolgen | 37 | 17 | 8 | 12 | Pixel `aufwachen`, Toadi `auf_max_zeigen` (zu klein, am Rand), Gollo `ring_werfen` (verdeckt), Morphäus `fangen` (ins Leere); Teil 2: Max `speer` und `diskus` (in Leonidas hinein, kein Geschoss), Beamter `stempeln` (verdeckt), Waldemar `fussbad` (verdeckt), Waldemar `musical` (außerhalb des Bildes), Max `melken` (zwei Ziegen), Pixel `haare` (fern der Kreuzung), Minka `putzen` (andere Zeichnung) |
| Sonderbewegungen (Sprung, Fall, Schweben, Abschalten) | 6 | 1 | 2 | 3 | Pixel `springen` auf die Werkbank, Max `katapult` (Flug auf der Stelle), Max `zeitlupe` (vorbei vor dem Text) |
| Verwandlungen, Effekte | 14 | 8 | 0 | 6 | Bohnenranke (steht schlagartig), Ziegen-Verwandlung, `effekt_verwandlung` und `effekt_staubwolke` im Zwischenspiel (30 px, abseits), Bernd und Schloss in Kammer 3 (weg in einem Bild), Energiezelle (glüht, während der Text sie kalt nennt) |
| Bewegte Requisiten | 4 | 3 | 1 | 0 | – |
| Zwischensequenzen, Übergänge | 9 | 1 | 3 | 5 | die drei Abreisen durch den Zapp-O-Mat, Kreisblende am Welt-Ende (öffnet statt zu schließen), Humberts Abgang (Geisterbild) |
| **Summe** | **129** | **66** | **27** | **36** | |

Gezählt ist je Figur und Animation einmal, auch wenn sie in mehreren Räumen lief (Max `walk` zählt einmal). „Schwach“ heißt hier: fällt beim Spielen auf. Bei 25 der 36 liegt es am Einbau (Ort, Zeitpunkt, Verdeckung) und nicht an den Bildern; in Teil 2 sind es 16 von 19. Teil 1 allein: 86 geprüft, 49 rund, 20 brauchbar, 17 schwach. Teil 2 allein: 43 geprüft, 17 rund, 7 brauchbar, 19 schwach. Teil 2 fällt schlechter aus, weil er die Rätsel-Auflösungen und Welt-Enden enthält, also die Stellen mit dem meisten Erzähltext.

Jedes „schwach“ hat ein GIF unter `belege/an-b/`, mit einer Ausnahme: Die Sphinx hat keine Redebewegung, dort gibt es nichts Bewegtes zu zeigen (Film `sphinx2` im Lauf-Ordner).

#### Ruckeln

- **Das Spiel selbst ruckelt nicht.** In Zeitlupe gefilmt laufen Gänge, Kamerafahrten und Tweens gleichmäßig (Kamera am Dorfplatz 4 bis 5 px je Bild bei 25 Bildern/s, ohne Ausreißer). Wo ein Film stockte, lag es an der Aufnahme (Abschnitt „Wie geprüft wurde“).
- **Ruck kommt aus zu wenigen Bildern.** Fächerwedler (3 Bilder für einen Weg von Kopf bis Boden), Pixel `aufwachen` (3 Bilder, Körper pumpt), Pixel `springen` (zwei Hopser), M.U.T.T.I. `herunterfahren` (3 Bilder in 0,5 s).
- **Ruck kommt aus hartem Zustandswechsel.** Ziegen und Bohnenranke stehen von einem Bild zum nächsten da; Humbert taucht hinter der Theke auf. Teil 2: Bernd und das Schloss in Kammer 3, die Trainingskiste, Rotkäppchens XXL-Ziege (springt 110 px und zurück), die Begleiter im Turmkeller (330 px in einem Bild), `melken` und `pastille` (Schnitt in die Pose und zurück).
- **Teil 2 bestätigt:** Auch in den nachgeholten Szenen ruckelt kein Gang und keine Schleife von sich aus. Goblin 1 `pickel` ist die einzige neue Schleife, die als Zucken wirkt (zwei Haltungen ohne Zwischenbild).

#### Rundlauf der Schleifen

- Keine Schleife mit sichtbarer Naht gefunden. Gut sind die Schleifen mit eigener Tätigkeit: Humbert poliert, der Schmied hämmert, der Hausmeister wischt, der Straßenmusiker spielt.
- Die Standard-Ruheschleife der Nebenfiguren (4 Bilder × 320 ms) läuft bei allen im selben Takt und ohne Versatz (R5-AN-57). In Räumen mit drei und mehr Figuren atmet der ganze Raum gleichzeitig.

#### Rutschende Füße

- Max, Opa, Pixel, Hofkater, Leonidas, Klon: Schritt und Weg passen.
- Leichtes Gleiten: Fährmann vor der Abfahrt (R5-AN-62, bestätigt `R5-AN-09` für ihn), Max mit Hexenschuss (kleine Schritte bei 72 px/s).
- Gar keine Schritte: Hausmeister beim Abgang (R5-AN-65).
- **Liste von `an-a` im Spiel (Teil 2, Zeitlupe):** Die Rechnung dort gilt für Skala 1. Dorfplatz und Brücke zeichnen die Figuren mit 0,4 bis 0,5, dadurch schrumpft der Schritt mit und der Fehler wird kleiner. Rotkäppchen (90 und 110 px/s): Füße halten. XXL-Ziege: kein Rutschen zu erkennen, Beine kurz und dunkel. Waldemar: Beine etwa anderthalbmal zu schnell, liest sich als Trippeln (R5-AN-79). Humbert: Der Weg ist 20 px lang, zwei Bilder Rückenansicht, kein Urteil möglich. Minka: gleitet sichtbar, die Pfoten rutschen je Schritt um etwa eine halbe Körperlänge, dazu rosa Randpixel (bestätigt `R5-AN-07`, `R5-AN-09`).
- Besen im Turmkeller: Weg und Wiegen passen, die beste bewegte Schleife der Welt 1.

#### Übergänge zwischen Animationen

- **Stand → Geste → Stand** bei Max ist sauber: Gesten beginnen und enden im Stand, kein Sprung (greifen, geben, Portalgerät, Bohne).
- **Stand ↔ Reden bei Pixel** ist die auffälligste Schwäche im ganzen Spiel, weil sie in jeder Szene vorkommt: Er sitzt beim Reden und steht in der Ruhe, bei jedem Zeilenwechsel springt die Figur (R5-AN-52, bestätigt `R5-AN-01`).
- **Reden als Posenwechsel** in Welt 2 (Ramses, Philosoph; laut `an-a` alle 21 Menschen): wirkt als Umschalten, nicht als Sprechen (bestätigt `R5-AN-11`, `R5-AN-12`).
- **Geste vor der Zeile:** Gesten der Art „vor“ laufen ab, dann kommt der Text. Bei kurzen Gesten gut (Niesen, Schuss-Pose). Wo der Text die Bewegung beschreibt, ist die Bewegung schon vorbei (M.U.T.T.I., Greifen: R5-AN-54, -66).
- **Geste vor der Zeile, Teil 2:** Dasselbe Muster bei `melken` (1 s, danach 19 s Text im Stand, R5-AN-76), `haare` (R5-AN-77), `zeitlupe` (R5-AN-72), `pastille` (W3-20) und bei den Zustandswechseln in den Kammern 2 und 3 und im Kern (erst der Text, dann das Bild, R5-AN-71). Umgekehrt beschreibt der Erzähler in der Lieferszene die Ankunft 10 s, bevor sie beginnt (R5-AN-75).
- **Geste endet, Figur kehrt in den Stand zurück, dann erst verschwindet sie:** Humbert nach `keller` und Minka an der Tür stehen für einen Moment wieder in der Ruhepose und werden so ausgeblendet (R5-AN-73, -74).
- **Gemalte Zweitfigur in der Geste:** `minka_umgarnen` blendet die Raum-Minka aus (richtig), `melken` lässt die Raum-Ziege stehen (zwei Ziegen, R5-AN-76), Alwins `ruehren` bringt einen zweiten Kessel mit (`R5-W1-21`).
- **Abbruch durch Klick:** In Kammer 1 mit schnellem Wegklicken geprüft: Die Schuss-Pose läuft trotzdem ganz, das Portal öffnet und schließt in 1,2 s, alle Figuren stehen danach im Stand, nichts bleibt hängen. Die Taste Esc bricht eine laufende Szene nicht ab (keine Wirkung, auch kein Menü).

#### Blickrichtung und Platz

- Max steht in „Opas Auftrag“ 130 s mit dem Rücken zu Opa (R5-AN-51).
- Figuren stehen ineinander oder verdecken einander: Pixel auf Minka (R5-AN-55), Fährmann in Max (R5-AN-62), drei Figuren in der Basis (W3-06), Gollo hinter Max (R5-AN-56).
- Bewegung am Bildrand oder außerhalb: Toadi (R5-AN-53), Piepsi (`R5-W3-24`), Ramses beim ersten Betreten (`GD-W2-06`).

- **Teil 2, das häufigste Muster: Die Szene spielt hinter einer anderen Figur oder außerhalb des Bildes.** Max' Gesprächsplatz hinter Vordergrundfiguren (Nudelbude, Mensch-Test, R5-AN-70); Fußbad, Waldemars Gespräch und Rotkäppchen hinter der XXL-Ziege (GD-W1-10, R5-AN-75); Minka unter dem Fell (R5-AN-74); Goblin 1 hinter Max und Pixel; Waldemars Lied 800 px rechts außerhalb (R5-W1-17); Speer und Diskus in Leonidas hinein (R5-AN-68).
- **Wirkung nicht dort, wo geklickt wurde:** Pixel schüttelt sich 150 bis 260 px neben der Kreuzung (R5-AN-77), die Verwandlung im Zwischenspiel spielt 250 px neben den Figuren (R5-AN-69).

#### Was gut ist

- Der Gang von Max in allen Räumen und Größen, auch mit Kamerafahrt und auf der Treppe.
- Tätigkeits-Schleifen und kurze Rätsel-Gesten: Sie kommen zur richtigen Zeile, sind auf den ersten Blick lesbar und enden im Stand.
- Effekte mit Tween: Portal, Bernd, Code-Sicht, Fernseh-Wirbel.
- Welt 3 hat die lebendigsten Räume (Regen, Dampf, Autos, Musiker).
- Teil 2: Archimedes' Heureka-Sprung, Max steigt aus der Kapsel, Morphäus tritt hinter der Säule hervor, `minka_umgarnen`, Humberts `keller` (bis auf das Ende), die fegenden Besen, Max `gaehnen`.

### Alle Funde aus Durchgang B

Alle eigenen Funde in einer Tabelle. Priorität: kein kritischer, 24 wichtige, 5 kosmetische (Teil 1: R5-AN-51 bis 66; Teil 2: R5-AN-67 bis 79).

| ID | Raum | Priorität | Kategorie | Beschreibung | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- | --- |
| R5-AN-51 | Dachboden | wichtig | Animation / Positionierung | **Max, Blickrichtung in der Szene „Opas Auftrag“:** Max kommt von der Bodenluke und bleibt die ganze Szene (130 s, Tempo 1) nach rechts gewandt stehen, mit dem Rücken zu Opa. Opa steht 67 px links hinter ihm und redet in seinen Hinterkopf, Opas Hände überdecken Max' Rücken; Max' Redegesten gehen zur Schrankwand. In P3 schaut Max dagegen zu Opa. Ergänzt R5-P-27 (Standbild) und R5-P-12/-23 (Figuren ineinander). | [`belege/an-b/p_dach_auftrag_max_steht_mit_dem_ruecken_zu_opa.png`](../belege/an-b/p_dach_auftrag_max_steht_mit_dem_ruecken_zu_opa.png) (Bilder 20, 70, 112, 330 des Films `auftrag`); Lauf `an-b-pa`: „Neues Spiel“, `klick @teetasse`, `@ausgang_treppenhaus`, `@thunfischdose`, `@ausgang_dachboden` | Vor der ersten Zeile `C.player.schauen_zu(opa.x)` und einen Standpunkt mit 90 bis 100 px Abstand; Opa bei der Zeile „Darf ich vorstellen“ zum Gerät drehen. |
| R5-AN-52 | Dachboden (Weck-Szene, Ende P1) | wichtig | Animation | **Pixel, Wechsel `talk` (sitzend) ↔ Ruhe `stehen`:** Nach dem Aufwachen ist Pixels Ruhebild das Stehen auf vier Beinen mit erhobenem Schwanz, sein Redebild das Sitzen. Bei jedem Zeilenwechsel einer Kaskade und bei jeder Zwischenzeile von Max fällt er für 0,6 bis 1 s ins Stehen und setzt sich mit der nächsten Zeile wieder: 7 Wechsel in 90 s, jedes Mal ändern sich Umriss und Höhe der Figur auf einen Schlag. | [`belege/an-b/p_dach_pixel_reden_wechsel_sitzen_stehen.gif`](../belege/an-b/p_dach_pixel_reden_wechsel_sitzen_stehen.gif); Film `wecken`, Wechsel bei den Bildern 328/333, 469/487, 627/645, 712/753, 888/906, 978/1019, 1172/1191 | Solange eine Szene läuft, Ruhe = Sitzen (dasselbe Grundbild wie `talk`); `stehen` nur direkt nach dem Aufwachen und vor dem Hinlegen. |
| R5-AN-53 | Dorfplatz (Ankunft Welt 1) | wichtig | Positionierung / Animation | **Toadi, Auftritt, `auf_max_zeigen`, Gespräch:** Toadi bleibt nach drei Schritten am rechten Bildrand stehen (Raum-x 720, Bild-x 610 bei Kamera 110) und führt von dort die ganze Ankunftsszene (rund 100 s). „Hilfe! Ein Held!“ und die Zeige-Geste „Du!“ gehen über 290 px Leerraum; die Geste ist bei Skala 0,53 nicht zu erkennen. Der Auftritt selbst ist kein Rennen (Regie: „rennt heran“), sondern ein Erscheinen am Rand. | [`belege/an-b/w1_dorf_ankunft_toadi_am_bildrand.gif`](../belege/an-b/w1_dorf_ankunft_toadi_am_bildrand.gif) (Film `ankunft`, Bilder 196–290) | Toadi mit `laufen_zu` bis auf 60 bis 80 px an Max heranrennen lassen (Ziel etwa Raum-x 500), danach `keuchen`; Kamera so setzen, dass beide im mittleren Drittel stehen. |
| R5-AN-54 | Treppenhaus, Wohnzimmer, Dachboden | kosmetisch | Animation / Timing | **Max, Greifen (`aufheben`/`benutzen`) beim Nehmen:** Die Greif-Geste läuft vor dem Text; der Gegenstand verschwindet erst nach dem Text (`INVENTAR +` kommt nach der letzten Zeile). Im Lesetempo liegt die Dose noch rund 8 s im Karton, nachdem Max sie „eingesteckt“ hat. Außerdem greift Max auf Brusthöhe nach vorn, auch wenn der Gegenstand tiefer liegt (Karton auf Hüfthöhe, Tasse auf dem Couchtisch). | Film `trep`, Bilder 238–262 (Lauf `an-b-pa`); Verlauf: `[58.1] SAGT P0_TREP_MAX_0190`, `[58.8] INVENTAR + thunfischdose` | Prop auf dem Bild der Geste ausblenden, in dem die Hand am Gegenstand ist; für tiefe Gegenstände die vorhandene Bewegung `aufheben` (vom Boden) nehmen. |
| R5-AN-55 | Taverne | wichtig | Positionierung / Animation | **Pixel und Minka, R1a:** Nach dem Umgarnen sitzt Pixel bei (185, 292) deckungsgleich vor Minka (sie ist kleiner und liegt eine Ebene dahinter). Während seiner Zeilen `W1_TAV_PIX_0950` bis `0970_2` ist sie nicht zu sehen; ihr „Mrrr.“ und „Miau.“ kommen aus Pixel heraus. | [`belege/an-b/w1_tav_r1a_pixel_umgarnt_dann_sitzt_er_auf_minka.gif`](../belege/an-b/w1_tav_r1a_pixel_umgarnt_dann_sitzt_er_auf_minka.gif) (Film `r1a_text`, Bilder 57–225); `stand holen w01_taverne_anfang`, `taste tab`, `klick @minka` | Pixel nach dem Umgarnen 40 px rechts neben Minka absetzen, Blick zu ihr. |
| R5-AN-56 | Taverne | wichtig | Animation / Positionierung | **Gollo `ring_werfen`; Humbert, Rückkehr nach R1c:** (a) Der Ringwurf, die Pointe von R1c, spielt hinter Max: Max' Gehe-Punkt (247, 264) liegt 35 px vor Gollo (282, 264) und genau zwischen Kamera und Topf. Ein Ring als Gegenstand fliegt nicht. (b) Humbert erscheint zur Erzählzeile `W1_TAV_NAR_1240` ohne Bewegung hinter der Theke (ein Bildwechsel bei Filmbild 1173). Ergänzt R5-W1-04. | Film `r1c` (Lauf `an-b-pa`), Bilder 535–640 und 1172–1176; `stand holen w05_vor_R1c`, `klick inv:thunfischdose`, `klick @gollo` | Max für die Szene links neben den Topf stellen (etwa x 215), Ring als kleines Prop im Bogen in den Topf (4 Bilder, wie Bertas Sprung); Humbert mit `geste("keller")` rückwärts oder mit `laufen_zu` von der Kellertür hereinholen. |
| R5-AN-57 | alle Räume mit Nebenfiguren (gesehen: Taverne) | kosmetisch | Animation | **Stand-Schleifen `idle` (4 Bilder, 320 ms):** Alle Nebenfiguren mit der Standard-Stand-Schleife beginnen sie beim Betreten des Raums gleichzeitig und bleiben im Gleichtakt: Minka und Berta wechseln ihre Bilder in denselben Filmbildern. Mit mehreren Figuren im Bild liest sich das als gemeinsames Pumpen. | Messung an Film `tav_ruhe` (Ausschnitte Minka und Huhn: Wechsel jeweils bei Bild 5, 16, 28, 40, … 550) | Beim Start jeder Figur einen zufälligen Versatz in die Schleife geben (`seek` um 0 bis 1,28 s) oder die Dauer je Figur leicht streuen (300 bis 360 ms). |
| R5-AN-58 | Troll-Brücke | wichtig | Animation | **Pixel im Fell, Schmiede-Ziege, XXL-Ziege, R4a:** Das Rätsel „in der richtigen Reihenfolge über die Brücke“ zeigt kein Gehen. Pixel bleibt bei (222, 296) sitzen; die Schmiede-Ziege erscheint zwischen zwei Filmbildern (0,05 s) auf der Brückenmitte, die XXL-Ziege ebenso; kurz steht ein zweiter Pixel im Fell auf der Brücke. Die Gangfolgen `gehen` (je 8 Bilder) der drei Figuren kommen hier nicht vor. Die XXL-Ziege verdeckt danach Waldemar und die kleine Ziege (vgl. GD-W1-10). | [`belege/an-b/w1_bruecke_r4a_ziegen_springen_auf_die_bruecke.gif`](../belege/an-b/w1_bruecke_r4a_ziegen_springen_auf_die_bruecke.gif) (Film `r3`, Bilder 1038/1039 und 1122/1123); `stand holen w16_vor_R3_fell`, `klick inv:ziegenfell_vorleger`, `klick @pixel`, `klick @pixel`, `klick @schmiede_ziege`, `klick @xxl_ziege` | Jede Figur mit `laufen_zu(…, anim "gehen")` vom linken Ufer bis vor Waldemar führen (je 2 bis 3 s), Endplätze nebeneinander statt hintereinander; XXL-Ziege am linken Brückenkopf anhalten. |
| R5-AN-59 | Dorfplatz | wichtig | Animation / Timing | **Bohnenranke, R8:** Die Ranke wächst nicht: Sie ist 0,3 s nach Max' „oder –“ vollständig da (Filmbild 135), wackelt 1,5 s und steht. Der Erzählersatz, der das Wachsen beschreibt, erscheint erst 1,6 s später über der fertigen Ranke. Max steht dabei im Rankenfuß. | [`belege/an-b/w1_dorf_r8_giessen_ranke_steht_schlagartig.gif`](../belege/an-b/w1_dorf_r8_giessen_ranke_steht_schlagartig.gif) (Film `r8`, Bilder 129–168); `stand holen w11_bohne_gepflanzt`, `klick inv:eimer`, `klick @erdfleck` | Ranke von unten nach oben aufdecken (Ausschnitt im Code über 0,8 bis 1 s, kein neues Bild nötig), Erzählzeile gleichzeitig starten, Max vorher zwei Schritte zurück. |
| R5-AN-60 | Abstellkammern | kosmetisch | Animation / Grafik | **Smaugi `schniefen`:** Die drei Bilder von `schniefen` (Redebewegung der Zeilen `W1_SMAU_SMA_0380`, `0540`, `0610`) sind deutlich heller und weniger gesättigt als `idle` und `talk`. Bei jedem Wechsel in die Geste und zurück springt die Farbe der ganzen, 250 px hohen Figur. | [`belege/an-b/w1_kammern_smaugi_schniefen_heller.gif`](../belege/an-b/w1_kammern_smaugi_schniefen_heller.gif) (Film `smaugi`, Bilder 604–656); `stand holen w36_kammern_anfang`, `klick @schwerter_buendel`, `klick inv:schwerter_buendel`, `klick @humbert` | Die drei Bilder auf die Palette des Stands umrechnen (gleiche Farbtabelle wie `idle`). |
| R5-AN-61 | Thronsaal Ramses | wichtig | Animation ruckt | **Fächerwedler `faecheln`:** Dauerschleife aus drei Bildern zu 120 ms. Der Fächer legt zwischen zwei Bildern jeweils etwa ein Drittel des Wegs von Kopfhöhe bis zum Boden zurück; das Auge sieht drei Standbilder im Wechsel, kein Schwingen. Die Schleife läuft die ganze Zeit im Bild und ist die auffälligste Bewegung im Raum. | [`belege/an-b/w2_thron_faecherwedler_drei_bilder_ruckt.gif`](../belege/an-b/w2_thron_faecherwedler_drei_bilder_ruckt.gif) (Film `thron_rechts`); `stand holen w2_02_thron_anfang`, nach rechts laufen, zusehen | Sechs bis acht Bilder mit Zwischenstellungen und kleinerem Ausschlag (Fächer zwischen Kopf- und Schulterhöhe), an den Umkehrpunkten je ein Bild länger halten; den Fächerwedler näher an den Thron stellen. |
| R5-AN-62 | Nil-Delta (jede Abfahrt, alle drei Stege) | wichtig | Positionierung / Gang | **Fährmann `walk` vor der Abfahrt:** Vor der Abfahrt geht der Fährmann 50 px nach links (`welt_2.gd`, `fahren()`). Steht Max dort, wo man die Fähre anklickt, endet der Fährmann deckungsgleich in Max; das ganze Fahrt-Gespräch (bei der ersten Fahrt 70 s) führen zwei ineinander stehende Figuren. Dazu rutschen die Füße: zwei weite Schritte für 50 px. Ergänzt `R5-W2-40` (er bleibt dort stehen) und `R5-AN-09`. | [`belege/an-b/w2_nil_faehrmann_laeuft_in_max_hinein.gif`](../belege/an-b/w2_nil_faehrmann_laeuft_in_max_hinein.gif) (Film `faehre`, Bilder 1–75); `stand holen w2_15_vor_erster_fahrt`, `klick @faehre`, „Fährsteg Olympia“ | Den Gang weglassen oder auf einen festen Punkt am Stegende legen, der frei ist; Max vorher auf einen Standpunkt neben der Tafel schicken. Wenn der Gang bleibt: Bilddauer von 95 auf etwa 160 ms anheben, dann passt die Schrittweite zu 45 px/s. |
| R5-AN-63 | Stadion | wichtig | Timing | **Leonidas `losrennen`, Schildkröte `rennen`:** Die beiden Bewegungen laufen erst nach der ganzen Lauf-Erzählung: `_rennen_der_anderen()` wird nach `W2_TAG1_MAX_0090` gerufen. Laut Skript rennt Leonidas bei „MARATHON!“ (`LEO_0020`) los und ruft das zweite Mal „von weit weg“; die Schildkröte läuft zur Erzählerzeile `NAR_0060`. Im Spiel steht Leonidas beim zweiten Ruf noch neben Max und rennt los, nachdem das Rennen vorbei ist. Die einzige gute Bewegung der Szene verpufft. | [`belege/an-b/w2_stadion_leonidas_rennt_los_gut_aber_zu_spaet.gif`](../belege/an-b/w2_stadion_leonidas_rennt_los_gut_aber_zu_spaet.gif) (Film `stadion`, Bilder 658–700; Lauf beginnt bei Bild 665, etwa 62 s nach dem Klick); `stand holen w2b_05_vor_tag1`, `klick @startlinie` | Leonidas' Lauf an `LEO_0020` hängen (Geste „mit“), die Schildkröte an `NAR_0060`; dazu gehört der Lauf von Max selbst (R5-W2-25). |
| R5-AN-64 | Apothekengasse | wichtig | Positionierung / Animation | **Morphäus `fangen`:** Die Geste „fängt Pixel auf“ läuft an Morphäus' Standplatz, 200 px links von Pixel. Pixel bleibt neben Max sitzen, wird weder gefangen noch getragen, kommentiert aber, dass er getragen wird. Die Geste wirkt wie ein Stolpern. | [`belege/an-b/w3_gasse_morphaeus_faengt_ins_leere.gif`](../belege/an-b/w3_gasse_morphaeus_faengt_ins_leere.gif) (Film `gasse`, Bilder 1684–1740); `stand holen w3_05_gasse_anfang`, Déjà-vu lösen, rote Pastille auf sich selbst | Morphäus vorher mit `walk` zu Pixel schicken, Geste dort spielen, Pixel danach ausblenden und Morphäus in einer Pose „hält den Kater“ (1 Bild) stehen lassen, bis die Blende kommt. |
| R5-AN-65 | Laboreingang | kosmetisch | Animation | **Modell 08/15, Abgang:** Der Hausmeister verlässt den Raum ohne Gang-Animation: Er gleitet in der Standpose nach links und fährt dabei durch Max hindurch. | [`belege/an-b/w3_eingang_hausmeister_gleitet_durch_max.gif`](../belege/an-b/w3_eingang_hausmeister_gleitet_durch_max.gif) (Film `hausm`, Bilder 390–428) | Gang mit 6 bis 8 Bildern (schwere Roboterschritte) oder sichtbar Rollen statt Stiefel; Weg hinter Max entlang legen. |
| R5-AN-66 | Kern | wichtig | Animation, Timing | **M.U.T.T.I. `herunterfahren`:** Das Abschalten der Gegenspielerin dauert eine halbe Sekunde und läuft vor dem Erzählertext. Was der Text beschreibt (Auge wird dunkel, Antennen sinken, langer Dampfseufzer, sinkt in sich zusammen), ist in drei schnellen Bildern vorbei, Dampf gibt es nicht. | [`belege/an-b/w3_kern_mutti_faehrt_herunter_sehr_kurz.gif`](../belege/an-b/w3_kern_mutti_faehrt_herunter_sehr_kurz.gif) (Film `kern`, Bilder 735–800; Bewegung in den Bildern 757–763) | 8 bis 10 Bilder über etwa 2,5 s: Auge flackert und erlischt, Antennen sinken nacheinander, Kopf sackt, Dampf als eigener Effekt (4 Bilder). Geste „mit“ der Erzählerzeile `W3_KERN_NAR_0210` statt davor. |
| R5-AN-67 | Werkstatt | wichtig | Animation, Positionierung | **Max `hinsetzen`, `katapult` im Training:** Die Trainings-Szene zeigt dreimal dasselbe: Max wechselt am Standplatz neben der Wanne in eine Dreiviertel-Figur, unter ihm erscheint eine rote Kiste (gehört zum Streifen `hinsetzen`), dann zappelt er zehn Bilder barfuß auf der Stelle und springt zurück in den Stand mit Schuhen. Kein Hebel unter ihm, kein Flugbogen, keine Landung; die drei Würfe unterscheiden sich im Text (Gesicht im Sand, fast auf den Füßen, steht), im Bild nicht. | [`belege/an-b/w2_werkstatt_training_kiste_taucht_auf_flug_auf_der_stelle.gif`](../belege/an-b/w2_werkstatt_training_kiste_taucht_auf_flug_auf_der_stelle.gif) (Film `heureka`, Bilder 1664–1742; Wiederholungen bei 1934 und 2421); `stand holen w2_26_vor_R5_21_teile`, vier Gegenstände auf die Badewanne | Max vorher zum Wurfhebel schicken und dort sitzen lassen (Kiste aus dem Streifen nehmen). Den Flug als Tween im Bogen bis in den Sand führen, `katapult` nur als Flugpose; Schuhe in den Flugbildern ergänzen. Drei Landungen: liegend (vorhandenes `fallen`), stolpernd, stehend. |
| R5-AN-68 | Stadion, Finaltag | wichtig | Positionierung, Animation | **Max `speer`, `diskus`:** Die beiden einzigen Bewegungen des Finaltags laufen in Leonidas hinein: Max steht an der Startlinie 90 px vor ihm und wirft nach links, Speer und Arm überdecken die Brust von Leonidas. Kein Geschoss verlässt die Hand, der Speer ist nach der Pose einfach weg. Die Diskus-Folge beginnt mit einem Sprung in eine andere Zeichnung (Hocke von vorn). Ergänzt `R5-W2-42`. | [`belege/an-b/w2_final_speerwurf_in_leonidas_kein_speer_fliegt.gif`](../belege/an-b/w2_final_speerwurf_in_leonidas_kein_speer_fliegt.gif) (Film `final`, Bilder 282–314), [`belege/an-b/w2_final_diskus_pose_springt_in_die_hocke.gif`](../belege/an-b/w2_final_diskus_pose_springt_in_die_hocke.gif) (Bilder 668–696); `stand holen w2c_17u_vor_finaltag`, `klick @startlinie` | Leonidas für die Würfe zwei Schritte zurück oder Max an einen Wurfplatz mit freier Bahn stellen. Speer und Diskus als Prop mit Tween im Bogen aus dem Bild (je 1 Bild). Für `diskus` ein Übergangsbild aus dem Stand. |
| R5-AN-69 | Dachboden (Zwischenspiel 2; derselbe Code für alle Zwischenspiele) | wichtig | Positionierung, Animation | **`effekt_verwandlung`, `effekt_staubwolke`:** Die Belohnungsszene „Opa stellt den Sack neben den Eierkarton. Glitzer, Plopp“ hat zwei gemalte Effekte, die niemand sieht: Sie laufen bei (120, 152) auf der Werkbank am linken Rand, sind rund 30 px groß und dauern unter einer Sekunde. Opa, Max und Pixel stehen 250 px rechts davon und rühren sich nicht; kein Sack wird getragen oder abgestellt. `pr-w2` hat in 3 Minuten keine Bewegung bemerkt. | [`belege/an-b/zs2_dach_verwandlung_klein_in_der_ecke.gif`](../belege/an-b/zs2_dach_verwandlung_klein_in_der_ecke.gif) (Film `parade`, Bilder 1600–1660; Funkenring 1631–1639, Staubwolke 1794–1799); `stand holen w2e_02u_nach_R11a`, Wein auf Ramses, Szene abwarten | Opa mit `walk` zur Werkbank schicken, den Sack als Prop abstellen (zwei Fassungen: golden, Papier), Effekt doppelt so groß direkt am Prop, Pixel mit Nies-Geste (2 Bilder). Die Bausteine sind da, es fehlen Gang und Prop. |
| R5-AN-70 | Unterstadt, Straße | wichtig | Positionierung | **Max, Gesprächsplätze an Nudelbude und Vordach:** An den beiden ersten Pflicht-Stationen der Welt läuft Max an einen Platz hinter einer Vordergrundfigur. Nudelbude (R2): Er steht bei (246, 302) hinter dem weinenden Mann und vor Herrn Vier, man sieht nur Kopf und Schuhe, der Koch ist verdeckt. Mensch-Test (R1b): Er steht bei (862, 292) vollständig hinter der Frau mit Regenschirm; Deckerts `stempeln` und Max' `stempel_ansehen` spielen unsichtbar. Zusammen rund vier Minuten Gespräch ohne sichtbare Hauptfigur. | [`belege/an-b/w3_nudelbude_max_verschwindet_hinter_dem_weinenden_mann.gif`](../belege/an-b/w3_nudelbude_max_verschwindet_hinter_dem_weinenden_mann.gif) (Film `w3a`, Bilder 624–700), [`belege/an-b/w3_strasse_menschtest_max_hinter_der_frau_im_regenmantel.gif`](../belege/an-b/w3_strasse_menschtest_max_hinter_der_frau_im_regenmantel.gif) (Film `deckert`, Bilder 1000–1112); `stand holen w3_00_anfang`, `klick @herr_vier`, später `klick @deckert` | Gesprächsplätze vor die Vordergrundfiguren legen: an der Bude rechts neben den weinenden Mann (etwa x 300, y 318), bei Deckert links vor ihn (etwa x 790, y 310), mit Blick zur Figur. Danach `stempeln` im Raum ansehen. |
| R5-AN-71 | Testkammern 2 und 3 | wichtig | Timing, Animation | **Laser, Tür, Bernd:** In beiden Kammern kommt die Wirkung des Tauschs als harter Bildwechsel nach dem ganzen Text. Kammer 2: Der Laser ist noch rot, als Max sagt, er gehe hindurch; Max geht nicht hindurch. Kammer 3: Schloss, Türflügel und Bernd wechseln im selben Bild, Bernd verschwindet ohne das `davonschweben`, das er in Kammer 1 hat, das Huhn fällt nicht. `pr-w3` hat den späten Wechsel in Kammer 3 gemeldet (Liste Nr. 17); neu sind Kammer 2 und das fehlende Schweben. | [`belege/an-b/w3_kammer3_bernd_und_schloss_verschwinden_in_einem_bild.gif`](../belege/an-b/w3_kammer3_bernd_und_schloss_verschwinden_in_einem_bild.gif) (Film `kam2`, Bilder 1996–2030; Laserwechsel bei Bild 739); `stand holen w3_28_kammer2_anfang`, Lösungsweg Block 11 | Wechsel an die Erzählerzeile hängen: Laser bei `W3_KAM2_NAR_0090`, dann Max mit `walk` durch den Laser; Tür bei `W3_KAM3_NAR_0100`, Bernd mit `davonschweben` bei `W3_KAM3_NAR_0150`. Kein neues Bild nötig. |
| R5-AN-72 | Büro im 50. Stock | wichtig | Timing | **Max `zeitlupe`:** Die Zeitlupen-Pose ist vorbei, bevor der Text sie beschreibt. Die Geste läuft als „vor“ in 3 s ab und endet im aufrechten Stand; danach liest man 12 s lang, dass Max sich in Zeitlupe nach hinten biegt und in der Pose hängen bleibt, und sieht ihn gerade stehen. Die Pointe „Ich komm nicht mehr hoch“ sagt ein aufrecht stehender Max. Der Locher fehlt weiter (bei `pr-w3` als G06 offen). | [`belege/an-b/w3_turm_zeitlupe_pose_vorbei_bevor_der_text_kommt.gif`](../belege/an-b/w3_turm_zeitlupe_pose_vorbei_bevor_der_text_kommt.gif) (Film `zeitlupe`, Bilder 474–600; Pose 482–514, Erzähler ab etwa 540); `stand holen w3_19_vor_turm`, `klick @ausgang_buero_50` | Geste „mit“ der Erzählerzeile, Bilddauer verdreifachen (das ist die Zeitlupe) und das tiefste Bild mit `geste_halten` stehen lassen, bis `W3_TURM_MAX_0100` vorbei ist; dann erst in die Hexenschuss-Haltung. Locher als Prop mit Tween über Max hinweg. Kein neues Figurenbild nötig. |
| R5-AN-73 | Taverne | wichtig | Animation / Ablauf | **Humbert, Abgang in den Keller (R1b):** Nach der Geste `keller` (Humbert sinkt hinter der Theke weg, letztes Bild leer) schaltet die Figur zurück auf die Ruhepose und wird erst dann ausgeblendet (`room_taverne.gd` Z. 146 f.: `geste("keller")`, danach `ausblenden_und_weg()`). Im Spiel: Humbert ist 0,25 s verschwunden, steht dann in voller Größe mit Krug und Tuch wieder hinter der Theke und löst sich 0,35 s lang auf. Der sauber gemalte Abgang wird durch ein Geisterbild entwertet. Dasselbe Muster bei Minka (R5-AN-74). | [`belege/an-b/w1_tav_humbert_keller_taucht_wieder_auf_und_blendet_aus.gif`](../belege/an-b/w1_tav_humbert_keller_taucht_wieder_auf_und_blendet_aus.gif) (Film `humbert`, Bilder 300–364, Spieltempo) | Nach `keller` nicht ausblenden, sondern die Figur sofort wegnehmen (`Spiel.figur_hier("Humbert", false)`), oder das letzte Bild der Geste halten, bis die Figur weg ist. |
| R5-AN-74 | Taverne | wichtig | Positionierung / Animation | **Minka `walk`, Abgang (R1a):** (a) Minka läuft hinter Pixel hervor, der auf ihrem Platz sitzt (R5-AN-55). (b) Der zweite Wegabschnitt zur Tür (`_minka_geht_hinaus`, Z. 135) führt hinter dem Ziegenfell-Vorleger (Prop, x 424–596, y 231–280) durch: 1,2 s lang ragen nur Schwanzspitze und Ohren über das Fell. (c) An der Tür springt sie vom Gang nach rechts in die Sitzpose nach links und blendet so aus. (d) Im Gang rutschen die Pfoten (R5-AN-09), rosa Randpixel (R5-AN-07). | [`belege/an-b/w1_tav_minka_laeuft_unter_dem_fell_durch.gif`](../belege/an-b/w1_tav_minka_laeuft_unter_dem_fell_durch.gif) (Film `minka2`, Zeitlupe 0,25) | (a) siehe R5-AN-55. (b) Weg vor dem Fell führen (y 300 bis zur Tür) oder Minka auf dem Weg über das Fell zeichnen (Fell als Bodenfläche, Grundlinie oben). (c) Im Gang ausblenden, nicht in der Sitzpose. |
| R5-AN-75 | Dorfplatz | wichtig | Positionierung / Animation | **Rotkäppchen, XXL-Ziege, Lieferszene R3:** Ergänzt R5-W1-40 um den Ablauf. (a) Die Ziege läuft herein (Gang vorhanden, 2,4 s), aber 48 px hinter und eine Ebene vor Rotkäppchen: die 150 px breite Ziege deckt sie vom ersten Bild an zu. (b) Die Erzählzeile `W1_DORF_NAR_0920` beschreibt die Ankunft, bevor sich etwas bewegt (10 s Standbild). (c) Beim Abgang läuft Rotkäppchen hinter der Ziege durch und erscheint erst an deren Hinterteil. (d) Sobald sie weg ist, springt die XXL-Ziege für 0,25 s rund 110 px nach rechts und wieder zurück (nach `_zustand_anwenden()`, `room_dorfplatz.gd` Z. 281). | [`belege/an-b/w1_dorf_lieferung_ziege_laeuft_ueber_rotkaeppchen.gif`](../belege/an-b/w1_dorf_lieferung_ziege_laeuft_ueber_rotkaeppchen.gif), [`belege/an-b/w1_dorf_lieferung_abgang_hinter_der_ziege_ziege_springt.gif`](../belege/an-b/w1_dorf_lieferung_abgang_hinter_der_ziege_ziege_springt.gif) (Film `liefer`, Bilder 280–345 und 1138–1180, Spieltempo); `stand holen w13_vor_bestellung`, `klick inv:bestellzettel`, `klick @dorfbrett` | Ziege 150 px rechts von Rotkäppchen und eine Ebene dahinter anhalten lassen; Ankunft mit der Erzählzeile starten; Rotkäppchen vor der Ziege (y größer) abgehen lassen; den Platzwechsel der Ziege nach der Szene mit `laufen_zu` oder gar nicht ausführen. |
| R5-AN-76 | Schmiede | wichtig | Animation / Timing | **Max `melken` (R6):** (a) Die Geste enthält eine gemalte Ziege, die Schmiede-Ziege im Raum wird nicht ausgeblendet: Während der Geste stehen zwei Ziegen 12 px versetzt übereinander, mit zwei Köpfen. Bei `minka_umgarnen` ist dasselbe richtig gelöst (Raumfigur für die Dauer unsichtbar). (b) Die Geste ist als „vor“ eingetragen (`gesten_einsatz.gd` Z. 88) und nach 1,0 s vorbei; Max' zwei Zeilen über das Melken und das „MÄÄÄH“ laufen danach 19 s im Stand. (c) Harter Schnitt vom Gehen in die Hocke und zurück; am Ende steht Max in der Ziege. | [`belege/an-b/w1_schmiede_melken_zwei_ziegen_harter_schnitt.gif`](../belege/an-b/w1_schmiede_melken_zwei_ziegen_harter_schnitt.gif) (Film `melken`, Bilder 34–80, Tempo 1); `stand holen w27_kessel_ei_pilz`, zur Schmiede, `klick inv:krug`, `klick @schmiede_ziege` | Schmiede-Ziege für die Dauer der Geste ausblenden (wie Minka in `room_taverne.gd` Z. 123–125); Geste mit der Zeile 0440 spielen und bis nach dem „MÄÄÄH“ wiederholen; Max' Platz 20 px rechts der Ziege. |
| R5-AN-77 | Turmkeller | wichtig | Animation / Positionierung | **Pixel `haare`, Besen, Auflösung R11b:** Ergänzt R5-W1-27. (a) Pixel legt die Haarspur nicht an der Kreuzung: `_pixel_benutzt()` der Kreuzungen ruft `kreuzung_pixel` ohne Hingehen (`hotspot_kreuzung_1.gd` Z. 13 f.), Pixel schüttelt sich an seinem Stehplatz 150 bis 260 px entfernt, und auf der Kreuzung bleibt kein Büschel. Der Spieler klickt eine Stelle an und sieht dort keine Wirkung. (b) Die Geste läuft vor der Zeile „Schüttel.“ und ist dreimal gleich. (c) Kein Besen biegt sichtbar ab; nach „Tür zu“ fegen alle drei weiter, dann verschwinden sie in einem Bild, im selben Bild springen Zeldina, Grimmzahn und Pixel 330 px zur Tür. | [`belege/an-b/w1_turmkeller_pixel_schuettelt_sich_fern_der_kreuzung.gif`](../belege/an-b/w1_turmkeller_pixel_schuettelt_sich_fern_der_kreuzung.gif) (Film `besen`, Bilder 540–600), [`belege/an-b/w1_turmkeller_tuer_zu_besen_fegen_weiter.gif`](../belege/an-b/w1_turmkeller_tuer_zu_besen_fegen_weiter.gif) (Bilder 1225–1300); `stand holen w34_nach_R10b`, `klick @rune_tuer`, `portraet pixel`, `klick @kreuzung_1` | Pixel mit `laufen_zu` auf die Kreuzung schicken, dort `haare`, Büschel als Prop liegen lassen; den Besen der Route mit dem vorhandenen `haarspur` zur Kammer abbiegen und hineinlaufen lassen, bevor Max die Tür schließt; Begleiter zur Tür gehen lassen. |
| R5-AN-78 | Thronsaal, Stadion, Straße (Welt-Ende 1 bis 3) | wichtig | Animation / Übergang | **Blende `tunnel` am Welt-Ende:** Am Ende jeder Welt ruft `Spiel.zwischenspiel_beginnen()` `T.play_transition("tunnel", 1.5, T.PLAY_MODE.IN)` (`spiel.gd` Z. 1228). Im Spiel: harter Schnitt auf Schwarz, dann öffnet sich der Kreis 1 s lang auf die Szene, die man gerade verlässt (alle stehen unverändert da), 0,7 s später Schwarzblende und Raumwechsel. Der Moment, der die Welt abschließt, wirkt wie ein Flackern. Gemessen in Welt 1 (Film `ende1`, Bilder 1143–1170), Welt 2 (Film `parade`, Bilder 1071–1100) und Welt 3 (Film `ende3c`, Bilder 964–993): dreimal dieselbe Helligkeitskurve 0 → voll → 0. | [`belege/an-b/w1_ende_kreisblende_oeffnet_sich_auf_die_alte_szene.gif`](../belege/an-b/w1_ende_kreisblende_oeffnet_sich_auf_die_alte_szene.gif); `stand holen w42_R13_kaese`, `klick @moderwort` | Blende in Schließrichtung spielen (`PLAY_MODE.OUT`) und schwarz bleiben, bis der Dachboden geladen ist; dort mit dem Kreis öffnen. Gilt auch für `finale_beginnen()` (Z. 1247). |
| R5-AN-79 | Troll-Brücke | kosmetisch | Animation / Positionierung | **Waldemar `walk`, Abgang zum Wald (R7):** `_waldemar_geht()` (`dialog_waldemar.gd`) schickt ihn nach `Vector2(700, w.position.y)`: gleiche Höhe wie auf der Brücke. Rechts der Brücke liegt der Weg tiefer (Ausgang Waldweg y 170–250), Waldemar geht deshalb 2,6 s frei in der Luft, die Füße vor Wiese und Baumkronen. Der Abgang startet erst nach der letzten Gesprächszeile, obwohl er zwei Zeilen vorher „Komm.“ sagt, und die Beine trippeln (R5-AN-09). | [`belege/an-b/w1_bruecke_waldemar_geht_durch_die_luft_ab.gif`](../belege/an-b/w1_bruecke_waldemar_geht_durch_die_luft_ab.gif) (Film `waldemar`, Bilder 368–428, Spieltempo); Option 0290 an der Brücke | Zwei Wegpunkte: erst zum Brückenende, dann den Weg hinunter zum Ausgang Waldweg (615, 228); Abgang mit der Zeile `W1_BRUE_WAL_0300_2` starten; Bilddauer des Gangs auf 70 ms. |

Die Szenenlisten je Welt stehen in den Kapiteln der Welten im Abschnitt „Animationen“.

### Fehlende Animationen mit der größten Wirkung

Rang nach Wirkung: wie oft die Stelle kommt und wie sehr die Szene davon lebt.

| Rang | Stelle | Was heute zu sehen ist | Vorschlag | Aufwand an Bildern |
| --- | --- | --- | --- | --- |
| 1 | **Abreise durch den Zapp-O-Mat** (Prolog, Zwischenspiele 1 bis 3: viermal) | Prolog und Zwischenspiel 1: Kreisblende, Szene unverändert, Schwarzblende. Zwischenspiel 2: 12 s Stillstand, Abblende | Max und Pixel werden zum Bildschirm gezogen: Figur mit Tween strecken und verkleinern, dazu ein Wirbel am Gerät. Einmal bauen, viermal verwenden | 6 Bilder Wirbel am Gerät, 2 Bilder „wird gezogen“ je Figur |
| 2 | **Landung in der Welt** (Welt 2, Welt 3) | Aufblende auf zwei stehende Figuren; Erzähler: „Max sitzt in einer Pfütze, Pixel auf seinem Kopf“ | Welt 1 hat es schon (Max liegt, steht auf). Für Welt 3: Max sitzend mit Pixel auf dem Kopf, dann aufstehen | 1 Pose sitzend mit Kater, 3 Bilder Aufstehen (oder `fallen` rückwärts) |
| 3 | **Stadionlauf** (Welt 2, `R5-W2-25`, R5-AN-63) | Max steht 50 s an der Startlinie | Max mit `walk` (oder `barfuss`) die Bahn entlang, Schildkröte gleichzeitig, Leonidas bei seinem Ruf; Sandalen als Prop nach oben | 0 neue Figurenbilder, 2 Bilder Sandalen |
| 4 | **Drei Ziegen über die Brücke** (Welt 1, R5-AN-58) | Ziegen stehen schlagartig auf der Brücke | Vorhandenes `gehen` über die Brücke, je 3 s; Pixel im Fell als Dritter | 0 |
| 5 | **Kaugummiblase** (Welt 2, Duell) | Max steht 8 s still, der Erzähler beschreibt das Wunder | Blase als Prop: wächst, löst sich, steigt mit Tween, leuchtet; Max kaut | 6 Bilder Blase, 3 Bilder Kauen |
| 6 | **M.U.T.T.I. schaltet ab** (Welt 3, R5-AN-66) | 0,5 s, drei Bilder | lange Fassung mit Dampf, während der Erzählerzeile | 8 bis 10 Bilder, 4 Bilder Dampf |
| 7 | **Bohnenranke wächst** (Welt 1, R5-AN-59) | Ranke steht sofort in voller Höhe | Ranke von unten aufdecken (Maske über 1,5 s) oder 5 Wachstumsbilder; Erzählerzeile gleichzeitig | 0 bis 5 |
| 8 | **Déjà-vu** (Welt 3, `R5-W3-26`) | Pixel bleibt sitzen | Pixel geht mit `walk` zweimal auf gleichem Weg am Automaten vorbei | 0 |
| 9 | **Morphäus trägt Pixel** (Welt 3, R5-AN-64) | Griff ins Leere | hingehen, fangen, halten | 1 Pose „hält Kater“ |
| 10 | **Opas Nachricht** (Welt 3, `R5-W3-24`) | Text vor stehender Gruppe, Piepsi am Rand | Piepsi in die Bildmitte, Opa als blaues Flimmerbild | 4 Bilder Hologramm |
| 11 | **Übergaben** (Reisetasche und Zettel im Prolog, Ring bei Gollo, Verneigen des Gefolges) | nur Text | Opa `geben`; Ring als Prop im Bogen; Verneigen je Figur | 3 Bilder Opa, 1 Prop, je 2 Bilder Verneigen |
| 12 | **Fahrt der Fähre** (Welt 2, jede Fahrt) | Gespräch am Ufer, harter Raumwechsel | Fähre als Prop gleitet 2 s aus dem Bild | 1 Prop |
| 13 | **Humberts Rückkehr** (Welt 1, R5-AN-56) | taucht hinter der Theke auf | `keller` rückwärts, wie in Entscheidung 6 vorgesehen | 0 |
| 14 | **Waldemars Lied** (Welt 1, R7, `R5-W1-17`; Teil 2) | 89 s Text am Waldeingang, Waldemar, Rosen und Publikum außerhalb des Bildes | Max zu den Niesrosen gehen lassen oder die Kamera dorthin fahren; `musical` ist vorhanden | 0; Rosen und Pollenwolke 4 bis 6 Bilder |
| 15 | **Auflösung der Besen** (Welt 1, R11b, R5-AN-77; Teil 2) | Pixel schüttelt sich am Stehplatz, Besen fegen nach „Tür zu“ weiter | Pixel zur Kreuzung, Büschel als Prop, Besen mit `haarspur` in die Kammer | 1 Prop Haarbüschel |
| 16 | **Speer und Diskus fliegen** (Welt 2, R5-AN-68; Teil 2) | Wurf-Pose in Leonidas hinein, nichts fliegt | Speer und Diskus als Prop im Bogen, Max 150 px von Leonidas | 2 Props |
| 17 | **Training am Katapult** (Welt 2, R5-AN-67; Teil 2) | Kiste taucht auf, Max fliegt auf der Stelle, dreimal gleich | Flugbahn mit Tween über das Becken, drei Weiten | 0 |
| 18 | **Welt-Ende** (alle Welten; Teil 2) | Parade, Abschied in der Basis, Telefonzelle, Werbeblock: nur Text; Kreisblende öffnet auf die alte Szene (R5-AN-78) | Blende in Schließrichtung; je Welt ein Bild für den Schluss (Werbeblock als Standbild, Max in der Telefonzelle) | 1 bis 3 Bilder je Welt |
| 19 | **Ankunft im Zwischenspiel** (dreimal; Teil 2) | Standbild, 5 min Gespräch; Ei, Mehlsack, Batterie werden nur genannt (`R5-P-24`) | Max landet (vorhandenes `fallen`), Opa nimmt das Ding entgegen (`geben`), Ding als Prop auf der Werkbank | 3 Props |

Zehn der neunzehn brauchen kein oder fast kein neues Bild, nur den Aufruf vorhandener Animationen an der richtigen Zeile und am richtigen Ort.

### Frühere Animations-Funde im Spiel, Stand heute

| Fund | Stand heute | Gesehen in |
| --- | --- | --- |
| P-04 Mund am liegenden Max | behoben | P-01 |
| W1-05 Gollo springt beim Reden in der Größe | behoben | W1-04 |
| W2-18 Nebet rührt in der Luft | behoben, Kessel steht vor ihr | W2-04 |
| W2-38 Lauf von Leonidas und Schildkröte nie aufgerufen | aufgerufen, aber 50 s zu spät (R5-AN-63) | W2-09 |
| W2-04 Erzähler statt Bild | offen: Blase, Verneigen, Stadionlauf | W2-03, W2-09 |
| W3-R09-02 Bernd „schwebt heran“ | behoben: Bernd rückt am Boden heran, schwebt erst am Ende weg | W3-09 |
| W3-R08-04 hinkender Max gleitet | besser, leichtes Gleiten bleibt | W3-08 |
| W3-NS-02 Pixel gleitet | nicht mehr zu sehen, Trab passt zum Weg | W1-03, W2-06 |
| W3-09 Mund-Schleife mit Redegeste | laut `an-a` in Welt 3 umgesetzt; in Welt 2 im Spiel als Posenwechsel gesehen (`R5-AN-11`) | W2-03, W2-07 |
| A-06 Gänge aus vier Stand-Bildern (Huhn, Schwan, Smaugi, Besen) | im Spiel nicht nachgeprüft | – |
| 17.11. W1-06 Max melkt nicht | Geste wird gespielt, aber mit zwei Ziegen und vor dem Text (R5-AN-76) | W1-19 |
| 17.11. W1-19 Pixel legt keine Haare | Geste wird gespielt, aber am Stehplatz statt an der Kreuzung (R5-AN-77) | W1-20 |
| Fund 18 (17.11.) Humbert und Minka gehen sichtbar ab | gebaut; beide Abgänge enden mit einem Sprung in die Ruhepose (R5-AN-73, -74) | W1-13, W1-14 |

### Gut gelöst (im Spiel gesehen)

| Was | Warum | Beleg |
| --- | --- | --- |
| Max steigt die Treppe | eigene Folge mit 17 Bildern, Geländer liegt richtig davor | [`belege/an-b/p_treppe_max_steigt.gif`](../belege/an-b/p_treppe_max_steigt.gif) |
| Pixel legt sich hin | sechs Bilder, dreht sich ein, endet in der Schlafpose | [`belege/an-b/p_dach_pixel_hinlegen.gif`](../belege/an-b/p_dach_pixel_hinlegen.gif) |
| Pixel trabt durch die Taverne | Schritt passt zum Weg, kein Gleiten | [`belege/an-b/w1_tav_pixel_gang_quer.gif`](../belege/an-b/w1_tav_pixel_gang_quer.gif) |
| Humbert poliert | Tätigkeit statt Atmen, klarer Takt | [`belege/an-b/w1_tav_humbert_polieren_gollo_ringschachtel.gif`](../belege/an-b/w1_tav_humbert_polieren_gollo_ringschachtel.gif) |
| Max pflanzt und gießt | 11 Bilder, jede Phase lesbar, Wasserstrahl dabei | [`belege/an-b/w1_dorf_r8_max_pflanzt_und_giesst_gut.gif`](../belege/an-b/w1_dorf_r8_max_pflanzt_und_giesst_gut.gif) |
| Schmied hämmert mit Funken | Schlag und Funke fallen zusammen | [`belege/an-b/w1_schmied_haemmern_mit_funken_gut.gif`](../belege/an-b/w1_schmied_haemmern_mit_funken_gut.gif) |
| Hofkater geht beleidigt vom Kissen | eigener Gang, passt zur Zeile | [`belege/an-b/w2_thron_hofkater_geht_vom_kissen_gut.gif`](../belege/an-b/w2_thron_hofkater_geht_vom_kissen_gut.gif) |
| Beamter 2 stempelt | holt aus, stempelt dreimal, genau zur Erzählerzeile | [`belege/an-b/w2_buero_beamter_stempelt_gut.gif`](../belege/an-b/w2_buero_beamter_stempelt_gut.gif) |
| Leonidas rennt los | kraftvoller Lauf (nur der Zeitpunkt stimmt nicht) | [`belege/an-b/w2_stadion_leonidas_rennt_los_gut_aber_zu_spaet.gif`](../belege/an-b/w2_stadion_leonidas_rennt_los_gut_aber_zu_spaet.gif) |
| Straße in der Unterstadt | Musiker, Deckert, Regen, Dampf: lebendig ohne Unruhe | [`belege/an-b/w3_strasse_vordach_musiker_deckert_regen_gut.gif`](../belege/an-b/w3_strasse_vordach_musiker_deckert_regen_gut.gif) |
| Portal in Kammer 1 | wächst und schrumpft weich | [`belege/an-b/w3_kammer1_portal_oeffnet_und_schliesst_gut.gif`](../belege/an-b/w3_kammer1_portal_oeffnet_und_schliesst_gut.gif) |
| Bernd schwebt weg | dreht sich, wird durchscheinend, steigt | [`belege/an-b/w3_kammer1_bernd_schwebt_weg_gut.gif`](../belege/an-b/w3_kammer1_bernd_schwebt_weg_gut.gif) |
| Archimedes ruft Heureka (Teil 2) | Sprung aus der Wanne und Lauf in einem Zug | [`belege/an-b/w2_werkstatt_heureka_sprung_und_lauf_gut.gif`](../belege/an-b/w2_werkstatt_heureka_sprung_und_lauf_gut.gif) |
| Morphäus tritt hinter der Säule hervor (Teil 2) | Auftritt mit Gang, zur richtigen Zeile | [`belege/an-b/w3_nudelbude_morphaeus_tritt_hinter_der_saeule_hervor_gut.gif`](../belege/an-b/w3_nudelbude_morphaeus_tritt_hinter_der_saeule_hervor_gut.gif) |
| Max steigt aus der Kapsel (Teil 2) | fünf Posen in 3 s, genau zur Erzählerzeile | [`belege/an-b/w3_basis_max_steigt_aus_der_kapsel_gut.gif`](../belege/an-b/w3_basis_max_steigt_aus_der_kapsel_gut.gif) |
| Max gähnt (Teil 2) | Warte-Geste mit Zwischenbildern, sauber zurück in den Stand | [`belege/an-b/w1_tav_max_gaehnen_gut.gif`](../belege/an-b/w1_tav_max_gaehnen_gut.gif) |

### Kandidaten für bessere Animationen (Durchgang B)

Für `ext` und `an-x`: vorhandene Animationen, die mit mehr oder anderen Bildern deutlich gewinnen.

| Figur, Animation | Heute | Was gebraucht wird |
| --- | --- | --- |
| Pixel `talk` gegen `idle` | sitzt beim Reden, steht in der Ruhe | Rede-Schleife im Stehen oder Ruhe im Sitzen; die häufigste Animation im Spiel |
| Pixel `aufwachen`, `springen` | 3 Bilder, Körper pumpt; Sprung in zwei Hopsern | je 6 bis 8 Bilder mit Anlauf, Flug, Landung |
| Fächerwedler `faecheln` | 3 Bilder, Fächer springt | 6 bis 8 Bilder, kleinerer Ausschlag |
| Menschen der Welt 2, `talk` | Wechsel ganzer Posen ohne Mund | `talk_alt` (Mund-Schleife) wieder einsetzen, Posen als Redegeste (`an-a`, `R5-AN-11`) |
| Philosoph `talk` | Fass wechselt Farbe und Umriss | Fass aus den Redebildern nehmen oder angleichen |
| Smaugi `schniefen` | blasser als die übrigen Bilder | Farben an `idle` angleichen |
| Gollo `ringschachtel` | ganzer Körper pumpt | nur Kopf und Arme bewegen |
| Toadi, Auftritt | läuft zum Bildrand, zeigt dort | bis vor Max laufen, dann zeigen |
| Hausmeister, Abgang | gleitet | Gang mit 6 bis 8 Bildern |
| M.U.T.T.I. `herunterfahren` | 3 Bilder in 0,5 s | 8 bis 10 Bilder und Dampf |
| Max `hexenschuss_gehen` | leichtes Gleiten | Tempo auf etwa 55 px/s senken oder Schritt weiter zeichnen |
| Fährmann `walk` | Füße rutschen bei 45 px/s | Bilddauer von 95 auf etwa 160 ms |
| Goblin 1 `pickel` (Teil 2) | zwei Haltungen im Wechsel | 6 Bilder: ausholen, Schlag, Rückfedern |
| Minka `walk`, `putzen` (Teil 2) | Gang gleitet, rosa Rand; Putz-Bilder zeigen eine andere Katze | Gang auf 8 Bilder × 90 ms, Rand säubern; `putzen` in Blickrichtung und Farbe des Stands |
| Max `melken` (Teil 2) | 1 s, ein Durchgang | Schleife „Armzug“ 4 Bilder, ohne gemalte Ziege oder mit ausgeblendeter Raum-Ziege |
| Max `speer`, `diskus` (Teil 2) | Pose endet in der Hocke, nichts fliegt | je 2 Bilder Ausschwung, Geschoss als Prop |
| Max `pastille`, `zeitlupe` (Teil 2) | gehaltene Einzelpose, Schnitt rein und raus | je 2 Übergangsbilder, mit der Zeile spielen |
| `effekt_verwandlung`, `effekt_staubwolke` (Teil 2) | 30 px groß | auf Figurengröße (80 bis 100 px) und an den Ort des Dings |

### Nicht geprüft (Durchgang B)

Stand nach Teil 2. Was in Teil 1 hier stand und jetzt geprüft ist, steht in den Szenenlisten (W1-13 bis W1-25, W2-11 bis W2-17, W3-11 bis W3-20).

- **Welt 1:** Humberts Gang als Gang (der Weg ist nur 20 px lang), Bertas `plustern` (in 70 s nicht erkennbar), Toadis Warte-Geste `haende_ringen`. Waldemars `musical` und `fussbad` sind im Spiel nicht zu sehen (außerhalb des Bildes, hinter der Ziege) und deshalb nur als Einbau beurteilt, nicht als Bildfolge.
- **Welt 2:** Rede-Ringen und Hebel-Minispiel bestehen aus Platzhaltern, Pixels Kletterpartie und die Parade haben kein Bild: bestätigt, aber ohne Urteil über eine Animation. Hafen Syrakus nicht gefilmt. Nebets `probieren` zweimal verfehlt (Aufnahmefehler). Ciceros, Leonidas' und Archimedes' Reden nicht einzeln gefilmt.
- **Welt 3:** Die Ente am Terminal kam auf dem Lösungsweg nicht vor. Max `handy` in der Ankunft der Welt 3 nicht gefilmt (im Prolog gesehen). Max `tasche` (vor `W3_BAS_MAX_0060`): im Film `wecker` ist zwischen den beiden Zeilen kein Posenwechsel zu sehen; ob die Geste dort ausfällt oder der Film sie verfehlt hat, ist offen.
- **Weitere Punkte von `an-a`:** Max `gehen_vorn`/`gehen_hinten` nicht eigens geprüft. Gänge aus Stand-Bildern (Huhn, Schwan, Smaugi, alt A-06) nicht gesehen.
- **Abbruch:** nur eine Szene mit schnellem Wegklicken und Esc geprüft (Kammer 1). Ein Klick mitten im Gang (Richtungswechsel) ließ sich mit der Fernsteuerung nicht setzen, weil `klick` erst nach dem Gang zurückkehrt.
- **Seltene Warte-Gesten:** gesehen sind Max `kopf_kratzen` und `gaehnen`, Opa, Pixel `putzen`, Minka `putzen`. Nicht abgewartet: Max `ruecken_halten` (Welt 3), Pixel `schwanz_zucken` einzeln, die Warte-Gesten der Nebenfiguren in Welt 2 und 3.
- **Stände:** Szenen hinter einem schon geführten Gespräch lassen sich nach einem Neustart nicht direkt laden (R5-W1-34); sie wurden von einem früheren Stand aus hingespielt. Nach dem Laden in derselben Sitzung kann die Lage der Figuren vom geraden Durchlauf abweichen (zum Beispiel wo Max nach einem Gespräch steht).
- **Ton:** Der Container läuft ohne Ton; ob Bewegung und Geräusch zusammenfallen, ist nicht geprüft.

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
