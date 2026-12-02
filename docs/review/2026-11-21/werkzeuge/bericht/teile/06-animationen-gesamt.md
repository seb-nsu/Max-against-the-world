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

1. **R5-AN-01:** Pixel ist beim Reden eine andere Zeichnung als im Sitzen. Bei jedem Satz wechselt der Kater sichtbar den Stil. Das ist die am häufigsten gezeigte Schwäche des Spiels, weil Pixel in jeder Szene redet.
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
- Rutschende Füße bei Sondergängen (Hermes joggt auf der Stelle, R5-W2-27).

Die Tabellen „Kandidaten für bessere Animationen“ am Ende dieses Kapitels nennen je Stelle, was stört und was gebraucht würde.
