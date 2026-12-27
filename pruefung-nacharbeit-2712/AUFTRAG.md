# Prüfauftrag: nachgebesserte Animationen von „Couch Quest“ (27.12.2026)

Couch Quest ist ein Point-and-Click-Adventure in Pixel-Art (640×360, Figuren etwa 90×190 Bildpunkte). Die unten genannten Animationen wurden in den letzten Tagen neu gezeichnet oder nachgebessert und sollen als Nächstes abgenommen werden. Deine Aufgabe: prüfen, ob sie dafür gut genug sind und ob die beschriebene Änderung im Bild auch stimmt. Nur prüfen, nichts ändern, keine Dateien schreiben.

## Die Tafeln

Jede Tafel zeigt eine Animation: zuerst `STAND` (das Ruhebild der Figur, die Vorlage), dann jedes Einzelbild in der Reihenfolge, in der es im Spiel zum ersten Mal erscheint. Über jedem Bild stehen Zellnummer, Startzeit und Haltezeit. Die gelbe Kopfzeile nennt Tempo und die vollständige Abspielfolge. Kommt eine Zelle in der Folge mehrmals vor, ist sie nur einmal gezeigt. Alle Bilder einer Tafel haben denselben Ausschnitt, Verschiebungen sind also echt. Der blaugraue Grund ist im Spiel durchsichtig.

Sieh jede genannte Tafel wirklich an, in voller Auflösung. Ist etwas zu klein, schneide den Ausschnitt mit Python (`py -3.12`, Pillow) aus und vergrößere ihn, nur im Arbeitsspeicher oder im Temp-Ordner.

## Worauf achten

1. Größe und Umfang der Figur bleiben gleich (Kopf, Körper, Füße), kein Wachsen oder Schrumpfen gegen den Stand.
2. Anatomie: genau zwei Arme, zwei Hände, zwei Beine (Tiere: vier Beine, ein Schwanz), keine dritte Hand, kein fehlender oder abgetrennter Arm, Kopf ganz.
3. Hände, Schuhe, Gesicht: Form und Zeichnung wie im Stand, nichts zerlaufen.
4. Farben und Kleidung wie im Stand: gleiche Hose, gleiches Hemd, gleiche Muster, keine Flecken.
5. Löcher, durch die man den Grund sieht, und Reste vom Freistellen: lose Punkte, Striche, halbdurchsichtige Ränder, abgeschnittene Kanten.
6. Gegenstände: bleiben derselbe Gegenstand, in derselben Hand, verschwinden oder entstehen nicht aus dem Nichts.
7. Übergänge: Sprung vom Stand ins erste Bild, vom letzten Bild zurück in den Stand (oder in die Schleife), einzelne Bilder, die aus der Reihe springen.
8. Bewegung: verständlich, passend zum genannten Einsatz im Spiel, richtige Reihenfolge, Tempo weder hektisch noch eingefroren. Bei Gängen: Beine wechseln sich ab, Füße rutschen nicht, kein Hüpfen.
9. Blickrichtung: Figuren schauen im Blatt nach rechts, außer bei Bewegungen nach vorn oder hinten.

10. Die Zeile „Zuletzt geändert, so soll es sein“: Zeigt die Tafel das wirklich? Passt die Bewegung zu dem Satz, zu dem sie läuft?

## Was kein Fund ist

- Weiche Atembewegung im Stand (macht das Spiel per Shader), ein Schatten fehlt auf den Tafeln immer.
- Reine Geschmacksfragen und Vorschläge für schönere Posen.
- Große Endposen, wenn die Animation gehalten wird oder in eine andere übergeht (steht beim Einsatz oder in der Kopfzeile).

## Schwere

- A: fällt im Spiel in normaler Größe sofort auf.
- B: fällt beim Hinsehen auf.
- C: nur vergrößert zu sehen.

## Ausgabe

Nur eine CSV-Tabelle mit Semikolon, ohne Einleitung und ohne Codeblock. Erste Zeile genau:

animation;zelle;schwere;sicher;befund

- `animation` wie in der Überschrift (zum Beispiel `opa/klein`), `zelle` die Zellnummern mit Komma, `schwere` A, B oder C, `sicher` ja oder unsicher, `befund` ein bis zwei Sätze auf Deutsch ohne Semikolon: was genau, wo im Bild, im Vergleich wozu.
- Je Fund eine Zeile. Für jede Animation ohne Fund eine Zeile mit `ok` als schwere und leerem Befund. Jede Animation aus dem Lauf muss vorkommen.
- Nur melden, was auf der Tafel wirklich zu sehen ist. Lieber fünf echte Funde als zwanzig vermutete.
