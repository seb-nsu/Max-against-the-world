[← Übersicht](00-uebersicht.md)

# AP-08 Effekte und fehlende Bewegungen (Malen, Code, freie Effekt-Quellen)

| | |
| --- | --- |
| **Status** | Teil erledigt (PR #55: Landung mit Pixel auf dem Kopf, Kaugummiblase, Dampfseufzer, Smaugis Rauchringe, Schwan, Fußbad, Gollos Ring); Rest am PC (pc-arbeitsliste.md, Zeilen 11 bis 13) |
| **Thread / PR** | – (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 2 |
| **Aufwand** | mittel bis groß |
| **Kosten** | Bilder über Meshy 4 Credits je Bild oder Gemini-API etwa 0,07 $ je Bild; freie Effekte 0 €; Kann-Kauf höchstens etwa 12 € (kiddolink VFX, Tweencel), nur nach R5-EXT-07 |
| **Funde** | 3 (0 kritisch, 1 wichtig, 2 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-08 aus `docs/review/2026-11-21/arbeitspakete/AP-08-effekte-und-fehlende-bewegungen.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Die Liste „Fehlende Animationen mit der größten Wirkung“: Stellen, an denen die Handlung nur im Text steht, weil ein Effekt oder eine Sonderbewegung fehlt. Sieben der dreizehn brauchen kein neues Bild (die macht das Regie-Paket der Welt); dieses Paket baut die Bilder und Effekte für die übrigen.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-66 | wichtig | Das Abschalten der Gegenspielerin dauert eine halbe Sekunde und läuft vor dem Erzählertext. Was der Text beschreibt (Auge wird dunkel, Antennen sinken, langer … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-15 | kosmetisch | Der Streifen ist eine kleine Szene (rennt, sitzt, rennt, macht Männchen, sitzt, leeres Bild), wird aber als Schleife mit 11 Bildern/s über einen Weg von 143 px bei 60 … | [06-animationen](../bericht/06-animationen.md) |
| R5-EXT-07 | kosmetisch | Gekaufte Asset-Pakete (itch.io) verbieten durchweg die Weitergabe; das Repo ist öffentlich und der Web-Export baut daraus. Eine Regel, wie Fremd-Assets mit … | [12-externe-quellen](../bericht/12-externe-quellen.md) |

## Was zu tun ist

1. Zuerst R5-EXT-07: Regel in `docs/03-produktion.md`, wie Fremd-Assets abgelegt werden (nur CC0/CC-BY ins Repo, Liste mit Quelle, Lizenz, Kaufbeleg). Ohne diese Regel nichts Fremdes einbauen.
2. Einsaugen in den Zapp-O-Mat (viermal im Spiel, Rang 1): 6 Bilder Wirbel am Gerät, Figur per Tween strecken und verkleinern (Hilfsfunktion aus [AP-03](AP-03-gangtempo-und-bewegung-im-code.md)), 2 Bilder „wird gezogen“ je Figur.
3. Landung Welt 2 und 3 (Rang 2): Pose Max sitzend mit Pixel auf dem Kopf, 3 Bilder Aufstehen.
4. Kaugummiblase (Rang 5): 6 Bilder Blase, 3 Bilder Kauen. M.U.T.T.I. abschalten (R5-AN-66, Rang 6): 8 bis 10 Bilder über etwa 2,5 s plus 4 Bilder Dampf. Opas Hologramm (Rang 10): 4 Bilder. Sandalen für den Stadionlauf (2 Bilder), Ring als Prop (Gollo), Fähre als Prop.
5. Ratte (R5-AN-15): Renn-Schleife 2 Bilder, Männchen einmalig statt Posen-Szene als Schleife.
6. Feuer und Rauch: CC0-Schleifen von OpenGameArt (Reactorcore) ansehen und über `tools/ambiente.py` auf die Raum-Palette bringen (Fackeln „blass“, Bedarf B5); Smaugi Rauch und Atem (Rang 19, B6), Wasser für Schwan, Brunnen, Fußbad (B7), Besen und Huhn Berta (Rang 17, B11).
7. Effekte als Streifen unter `game/grafik/ambiente/`, Einbau-Aufruf an der Zeile macht das Regie-Paket der Welt; hier je Effekt die Shot-ID und die Zeile nennen, an die er gehört.

## Zulieferungen

**Von Sebastian**

- Kostenfreigabe als wörtlicher Satz.
- Entscheidung, ob ein Kann-Kauf (kiddolink VFX 7,99 $) nötig ist, erst wenn die freien Schleifen nicht reichen.
- Abnahme je Effekt als GIF in Spieltempo im Raum.

**Aus anderen Paketen**

- [AP-03](AP-03-gangtempo-und-bewegung-im-code.md) (Strecken/Stauchen, Flugkurve).
- Liefert an [AP-09](AP-09-regie-prolog-und-zwischenspiele.md) bis [AP-12](AP-12-regie-welt-3.md).

**Von außen (Werkzeuge, Quellen, Kosten)**

- OpenGameArt Reactorcore (CC0), LuizMelo Pet Cats (CC0) als Vorlage; Lizenzen laut Kapitel 1.2 und 1.6.

## Dateien, die dieses Paket ändert

`game/grafik/ambiente/`, `tools/ambiente.py`, `tools/ambiente.yaml`, `game/grafik/figuren/` (M.U.T.T.I., Ratte), `docs/03-produktion.md`, `docs/quellen.md`

## Fertig, wenn

- Lizenzregel steht.
- Je Effekt: Streifen, Prüfung der Naht (unter 1,6), GIF abgenommen, Shot-ID und Ziel-Zeile notiert.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Keine Pakete ohne Lizenztext und keine Figuren-Sprites von außen (zu klein, anderer Stil).
- Das Repo ist öffentlich.

## Belege und Quellen

- [Animationen, „Fehlende Animationen mit der größten Wirkung“](../bericht/06-animationen.md)
- [Externe Quellen 1.2 bis 1.7](../bericht/12-externe-quellen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
