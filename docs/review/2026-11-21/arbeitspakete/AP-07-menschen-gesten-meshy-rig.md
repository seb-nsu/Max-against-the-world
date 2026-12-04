[← Übersicht](00-uebersicht.md)

# AP-07 Gesten und Bewegungen der Menschen nacharbeiten (Meshy-Clip plus Teile-Rig)

| | |
| --- | --- |
| **Status** | erledigt (PR #52, PR #55, 4.12.): hinsetzen, diskus, Halbposen, Katapult, Fächerwedler (alte drei Posen nach Sebastian), Waldemar, Hinknien, Goblin-Pickel, Gänge für Kommissar, Sitcom-Vater, Dr. Werbepause, Oma, Mutter, Modell 08/15. Leonidas tritt rückwärts aus der Wurfbahn (pc-arbeitsliste Zeile 24), Haltungsvorlagen für die Welt-4-Posenbögen unter `docs/grafik/skizzen/welt-4/haltungen/` (Zeile 21; die Reserve aus Zeile 22 war nicht nötig) |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 2 |
| **Aufwand** | groß, in Teilen (je Animation 1 bis 3 h) |
| **Kosten** | Meshy-Clips 3 Credits je Clip, Bewegung nach Text 13 Credits (Laute, Zeigen, Überreichen); grob 60 bis 150 Credits für die Liste. Vorher mit realem Stückpreis und Kontostand nennen. |
| **Funde** | 6 (0 kritisch, 3 wichtig, 3 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-07 aus `docs/review/2026-11-21/arbeitspakete/AP-07-menschen-gesten-meshy-rig.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

145 von 192 Gesten „schalten um“ (Stand, Pose, Stand ohne Übergang). Die Rangliste nennt die Stellen, an denen bessere Bilder am meisten bringen. Weg wie bei den Läufen: Bewegung aus dem Meshy-Clip, Aussehen aus dem gemalten Sprite, Zwischenbilder per Teile-Rig.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-04 | wichtig | Beim Hinsetzen wechselt Max die Zeichnung, und eine Kiste taucht auf. | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-08 | wichtig | Die Ruhe-Schleife wechselt zwischen zwei Zeichnungen, die beide nicht der Stand sind. | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-61 | wichtig | Dauerschleife aus drei Bildern zu 120 ms. Der Fächer legt zwischen zwei Bildern jeweils etwa ein Drittel des Wegs von Kopfhöhe bis zum Boden zurück; das Auge sieht drei … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-05 | kosmetisch | Vom Stand in die Hocke ohne Zwischenbild: Der Schritt Bild 1 → 2 ist 5,9-mal so groß wie der mittlere (11 Bilder, 20 Schritte × 100 ms). Am Bogen ein zweiter, kleinerer … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-06 | kosmetisch | Fünf Folgen beginnen nicht mit dem Stand, sondern mit einer eigenen Zeichnung (Dreiviertel-Ansicht, größerer Kopf): Einstieg 69 bis 172 (Gesten aus dem Stand: 0). … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-65 | kosmetisch | Der Hausmeister verlässt den Raum ohne Gang-Animation: Er gleitet in der Standpose nach links und fährt dabei durch Max hindurch. | [06-animationen](../bericht/06-animationen.md) |

## Was zu tun ist

1. Max `hinsetzen`: Kiste aus dem Streifen nehmen und als Prop (oder Hebel) in den Raum, zwei Zwischenbilder Stand → Dreiviertel-Ansicht; Clip `Stand_to_Sit_Transition_M` (R5-AN-04, Rang 9). Hängt mit R5-W2-22 und der Trainings-Szene (R5-AN-67, [AP-11](AP-11-regie-welt-2.md)) zusammen.
2. Max `diskus` zwei Zwischenbilder (R5-AN-05); `bohne`, `fallen`, `melken`, `katapult`, `kochloeffel` im Spiel ansehen und erstes/letztes Bild aus dem Stand nehmen, wo der Wechsel auffällt (R5-AN-06).
3. Goblin 1 `pickel`: Hack-Schleife 4 bis 6 Bilder aus dem Stand, Clip „Hacken“ (R5-AN-08, Rang 8).
4. Fächerwedler `faecheln`: 6 bis 8 Bilder, Körper ruhig, kleinerer Ausschlag (R5-AN-61, Rang 11; alt A-03/A-04).
5. Hausmeister (Modell 08/15) Abgang: Gang 6 bis 8 Bilder (schwere Roboterschritte) oder sichtbares Rollen (R5-AN-65). Den Weg hinter Max legt [AP-12](AP-12-regie-welt-3.md).
6. Ohne eigene ID aus der Rangliste: Max `gehen_vorn`/`gehen_hinten` 8 Bilder (Rang 12, alt A-05), 13 Welt-3-Gesten mit 2 bis 3 Bildern je 1 bis 2 Zwischenbilder (Rang 15), Waldemar `musical` 8 bis 12 Bilder aus einem Tanzclip (Rang 10) und `fussbad` (Rang 16), Max Hinknien zur Katze (Clip `Kneel_on_One_Knee_and_Stand`, Bedarf B9), Opa Zeige-Geste und `geben` (Kandidaten Prolog).
7. Zuerst eine Liste mit Reihenfolge und Credits je Zeile machen und Sebastian freigeben lassen; dann in kleinen PRs (je drei bis fünf Animationen).

## Umsetzung Teil 1 (Nacht 02./03.12., PR #52)

- **Goblin 1 `pickel` (Punkt 3, R5-AN-08):** neu aus einem Gemini-Posenbogen (im Chat aus Stand-Bild und alter
  Pickel-Pose, Magenta, vier Posen; `E:/Game Engine/Grafiken/assets/bewegungen/goblin_1_pickel_posen_v01.png`).
  Drei Posen eingebaut: Pickel auf der Schulter, Ausholen, Schlag in die Hocke; Folge 4× Schulter, Ausholen,
  4× Schlag, Ausholen bei 120 ms. Die vierte Pose (über dem Kopf) ist verzeichnet und bleibt draußen.
  Gleicher Maßstab wie der Stand (115 px), Stiefel auf der Linie des Stands. Werkzeug:
  `tools/grafik_w1/goblin_1_pickel.py`; die zwei alten Bilder sind aus dem Sheet entfernt.
  Kosten: 1 Gemini-Bild (etwa 0,04 $), keine Meshy-Credits. Belege: `prio1/ap07_goblin1_pickel.gif`,
  `prio1/ap07_goblin1_pickel_raum.gif`.
- **Hausmeister-Abgang (Punkt 5):** Weg hinter Max ist in AP-12 gelegt; eigener Gang fehlt noch.

Offen: Punkte 1, 2, 4, 6 und der Hausmeister-Gang. Sie brauchen Meshy-Clips und das Lauf-Rig auf dem PC
(Blender), das in der Cloud nicht läuft. Goblin 1: Die neuen Bilder sind etwas schmaler als der Stand und die
Stiefel dunkler; beim Aseprite-Durchgang angleichen.

## Zulieferungen

**Von Sebastian**

- Kostenfreigabe als wörtlicher Satz für die Liste.
- Posenbögen, wo ein Clip nicht reicht (über Meshy-Bild 4 Credits oder Sebastians Gemini-Chat; höchstens vier Posen, Konzeptblatt als Vorlage, Magenta).
- Abnahme je PR: Kontaktbogen vergrößert, GIF in Spieltempo, Bild im Raum mit allen Figuren.

**Aus anderen Paketen**

- [AP-00](AP-00-werkzeuge-vom-pc.md) (Rig-Werkzeug, Zwei-Beine-Prüfung).
- [AP-03](AP-03-gangtempo-und-bewegung-im-code.md) (Schrittweite für neue Gänge).
- Liefert an [AP-09](AP-09-regie-prolog-und-zwischenspiele.md) bis [AP-12](AP-12-regie-welt-3.md) die Bilder; der Einbau an der richtigen Zeile passiert dort.

**Von außen (Werkzeuge, Quellen, Kosten)**

- Meshy-Clips laut Kapitel 1.1: `Stand_to_Sit_Transition_M`, `Kneel_on_One_Knee_and_Stand`, `Male_Bend_Over_Pick_Up`, `FunnyDancing_01`–`03`, `Injured_Walk`; Quaternius (CC0) als zweite Quelle, sobald AP-03 sie gesichtet hat.

## Dateien, die dieses Paket ändert

`game/grafik/figuren/`, `game/daten/figuren/*.json` (erzeugt), `tools/figur.py`, `tools/grafik_w3/folgen_mit_zwischenbildern.py`, `docs/grafik/status-alle-shots.md`

## Fertig, wenn

- Je Animation: Prüfung grün, kein Größensprung über 5 % (alt A-04), erstes und letztes Bild aus dem Stand, abgenommen.
- Shot-IDs in `status-alle-shots.md` nachgeführt.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Läufe nie direkt aus Gemini.
- Höchstens drei Versuche auf demselben Weg, dann Weg wechseln oder Sebastian fragen.
- PRs mit großen Quellbögen per Squash mergen, Quellbögen nicht nach `main`.

## Belege und Quellen

- [Animationen, Rangliste und Funde zu Max](../bericht/06-animationen.md)
- [Externe Quellen 1.1](../bericht/12-externe-quellen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
