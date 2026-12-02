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
