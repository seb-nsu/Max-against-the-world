# Prüfauftrag: Animationen von „Couch Quest“ (28.12.2026)

Couch Quest ist ein Point-and-Click-Adventure in Pixel-Art (640×360, Figuren etwa 90×190 Bildpunkte). Die unten genannten Animationen sollen als Nächstes abgenommen werden. Bei den meisten wurde zuletzt nur das Tempo geändert, andere wurden nachgebessert. Deine Aufgabe: prüfen, ob sie gut genug sind, ob die beschriebene Änderung im Bild stimmt und ob Bewegung, Text und Raum zusammenpassen. Nur prüfen, nichts ändern, keine Dateien schreiben.

## Die Tafeln (Ordner `tafeln`)

Jede Tafel zeigt eine Animation: zuerst `STAND` (das Ruhebild der Figur, die Vorlage), dann jedes Einzelbild in der Reihenfolge, in der es im Spiel zum ersten Mal erscheint. Über jedem Bild stehen Zellnummer, Startzeit und Haltezeit. Die gelbe Kopfzeile nennt Tempo und die vollständige Abspielfolge. Kommt eine Zelle in der Folge mehrmals vor, ist sie nur einmal gezeigt. Alle Bilder einer Tafel haben denselben Ausschnitt, Verschiebungen sind also echt. Der blaugraue Grund ist im Spiel durchsichtig.

## Die Raumtafeln (Ordner `raum`)

Dieselbe Bewegung im echten Raum, aufgenommen in Spielgeschwindigkeit. Oben in Gelb der Ablauf in Millisekunden: welcher Satz wann beginnt (mit Wortlaut), welche Bewegung wann läuft, wann der Text verschwindet. Darunter Einzelbilder mit Zeitstempel. Der Raum steht im Grundzustand: Dass Gegenstände oder Figuren aus der Geschichte noch fehlen oder noch da sind, dass Max nur daneben steht oder Pixel vorbeiläuft, ist kein Fund. Pfotensymbol, Porträts oben links, Mauszeiger und die Pfeile unten rechts gehören zur Oberfläche.

Sieh jede genannte Tafel wirklich an, in voller Auflösung. Ist etwas zu klein, schneide den Ausschnitt mit Python (`py -3.12`, Pillow) aus und vergrößere ihn, nur im Arbeitsspeicher oder im Temp-Ordner.

## Worauf achten

1. Größe und Umfang der Figur bleiben gleich (Kopf, Körper, Füße), kein Wachsen oder Schrumpfen gegen den Stand.
2. Anatomie: genau zwei Arme, zwei Hände, zwei Beine (Tiere: vier Beine, ein Schwanz), keine dritte Hand, kein fehlender oder abgetrennter Arm, Kopf ganz.
3. Hände, Schuhe, Gesicht: Form und Zeichnung wie im Stand, nichts zerlaufen.
4. Farben und Kleidung wie im Stand: gleiche Hose, gleiches Hemd, gleiche Muster, keine Flecken.
5. Löcher, durch die man den Grund sieht, und Reste vom Freistellen: lose Punkte, Striche, halbdurchsichtige Ränder, abgeschnittene Kanten.
6. Gegenstände: bleiben derselbe Gegenstand, in derselben Hand, verschwinden oder entstehen nicht aus dem Nichts.
7. Übergänge: Sprung vom Stand ins erste Bild, vom letzten Bild zurück in den Stand (oder in die Schleife), einzelne Bilder, die aus der Reihe springen.
8. Tempo: weder hektisch noch eingefroren, lange genug, dass man die Handlung versteht. Bei Gängen: Beine wechseln sich ab, Füße rutschen nicht, kein Hüpfen, Lauftempo passt zu den Schritten.
9. Blickrichtung: Figuren schauen auf den Tafeln nach rechts, außer bei Bewegungen nach vorn oder hinten.
10. Raumtafel: Zeigt die Bewegung das, was der Satz sagt, und zwar dann, wenn er es sagt? Läuft sie stumm vor oder nach dem Satz, obwohl sie zu einem Wort gehört? Stimmt die Reihenfolge von Bewegung, Gegenstand und Satz? Schaut, greift oder zeigt die Figur in die richtige Richtung? Verdeckt etwas die Handlung?
11. Die Zeile „Zuletzt geändert, so soll es sein“: Zeigt die Tafel das wirklich?

## Was kein Fund ist

- Weiche Atembewegung im Stand (macht das Spiel per Shader), ein Schatten fehlt auf den Tafeln immer.
- Dass der Mund während einer Geste stillsteht, obwohl die Stimme spricht. Das betrifft viele Gesten und wird gesammelt behandelt. Ausnahme: Der Mund ist zu, obwohl die Figur ruft, brüllt oder lacht.
- Reine Geschmacksfragen und Vorschläge für schönere Posen.
- Große Endposen, wenn die Animation gehalten wird oder in eine andere übergeht (steht beim Einsatz oder in der Kopfzeile).

## Schwere

- A: fällt im Spiel in normaler Größe sofort auf.
- B: fällt beim Hinsehen auf.
- C: nur vergrößert zu sehen.

## Ausgabe

Nur eine CSV-Tabelle mit Semikolon, ohne Einleitung und ohne Codeblock. Erste Zeile genau:

animation;zelle;schwere;sicher;befund

- `animation` wie in der Überschrift (zum Beispiel `opa/klein`), `zelle` die Zellnummern mit Komma (bei Funden auf der Raumtafel die Zeit, zum Beispiel `1200 ms`), `schwere` A, B oder C, `sicher` ja oder unsicher, `befund` ein bis zwei Sätze auf Deutsch ohne Semikolon: was genau, wo im Bild, im Vergleich wozu.
- Je Fund eine Zeile. Für jede Animation ohne Fund eine Zeile mit `ok` als schwere und leerem Befund. Jede Animation aus dem Lauf muss vorkommen.
- Nur melden, was auf der Tafel wirklich zu sehen ist. Lieber fünf echte Funde als zwanzig vermutete.
