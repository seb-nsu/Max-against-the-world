[← Übersicht](00-uebersicht.md)

# AP-11 Szenen-Regie Welt 2

| | |
| --- | --- |
| **Status** | Teil erledigt (Teil 1 und 2: Abschied, Training, gelber Wedler, Hermes, Schreiber; Sobek kriecht als Gefolge, 3.12.); Rest am PC: Pixels Kletterpartie (W2-P63 ohne Säule neu) |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 3 |
| **Aufwand** | groß (3 bis 4 Tage) |
| **Kosten** | 0 € für den Einbau; Bilder aus AP-07/AP-08 |
| **Funde** | 11 (0 kritisch, 8 wichtig, 3 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-11 aus `docs/review/2026-11-21/arbeitspakete/AP-11-regie-welt-2.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Welt 2 hat die meisten Szenen, die nur als Erzählertext vor einem Standbild laufen: Stadionlauf, Kletterpartie, Speerwurf und Diskus, Parade und Abschied (98 s). Die einzige gute Bewegung (Leonidas rennt los) läuft 50 s zu spät.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-63 | wichtig | Die beiden Bewegungen laufen erst nach der ganzen Lauf-Erzählung: `_rennen_der_anderen()` wird nach `W2_TAG1_MAX_0090` gerufen. Laut Skript rennt Leonidas bei … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-67 | wichtig | Die Trainings-Szene zeigt dreimal dasselbe: Max wechselt am Standplatz neben der Wanne in eine Dreiviertel-Figur, unter ihm erscheint eine rote Kiste (gehört zum … | [06-animationen](../bericht/06-animationen.md) |
| GD-W2-06 | wichtig | Bestätigt: Beim ersten Betreten bleibt die Kamera bei x 0; Ramses (Raum-x 955) und der Hofkater (770) sprechen von außerhalb des Bildes, Pixel empört sich über ein … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-25 | wichtig | Der Stadionlauf ist ein Standbild. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-29 | wichtig | Pixels Kletterpartie zur Sandale ist ein Standbild. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-41 | wichtig | Beim Finaltag stehen Ramses, die Fächerwedler, Cicero und Archimedes nicht im Stadion. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-42 | wichtig | Speerwurf, drei Probewürfe und Diskuswurf sind reiner Erzählertext vor einem Standbild. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-51 | wichtig | Parade und Abschied sind 98 s Erzählertext vor der stehenden Gruppe. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-AN-14 | kosmetisch | Drei Warte-Gesten des Schreibers sind gebaut (Status W2-P31, W2-P16) und nicht gerufen. `joggen_posen` ist inhaltlich doppelt zu `joggen`. Die Variante … | [06-animationen](../bericht/06-animationen.md) |
| R5-W2-03 | kosmetisch | Der Steinmetz holt mit Hammer und Meißel aus, vor ihm steht kein Stein: Er meißelt in die Luft (gleiche Art wie W2-18 bei Nebet, dort inzwischen behoben). | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-09 | kosmetisch | Pixel holt Sobek als Gefolge (Pixel klickt Sobek): Es kommt nur die Ansehen-Pointe („Das erste vernünftige Reptil …“, `W2_INV_PIX_0080`), kein Wort und keine Bewegung … | [03-welt-2](../bericht/03-welt-2.md) |

## Was zu tun ist

1. Stadionlauf: Max mit `walk`/`barfuss` die Bahn entlang (Kamera folgt), Schildkröte gleichzeitig, Leonidas bei „MARATHON!“, Sandalen fliegen weg (R5-W2-25, R5-AN-63).
2. Trainings-Szene ohne dreimal dieselbe Kiste (R5-AN-67, mit Max `hinsetzen` aus [AP-07](AP-07-menschen-gesten-meshy-rig.md)).
3. Pixels Kletterpartie an der Säule mit Sandale als Prop (R5-W2-29). Finaltag: Würfe sichtbar, Ramses, Fächerwedler, Cicero, Archimedes im Stadion (R5-W2-41, R5-W2-42). Parade und Abschied bewegt (R5-W2-51).
4. Steinmetz meißelt an einem Stein (R5-W2-03), Sobek kriecht sichtbar als Gefolge mit (R5-W2-09), Kamera beim ersten Betreten des Thronsaals (GD-W2-06).
5. Die fertigen, nie gerufenen Bewegungen einsetzen: Schreiber-Gesten, Hermes `joggen_posen`, gelber Fächerwedler (R5-AN-14), Sobeks `verbeugen` und `faehre_ziehen` (AN-17/W2-04).
6. Kaugummiblase und Fähre aus [AP-08](AP-08-effekte-und-fehlende-bewegungen.md) einhängen.

## Umsetzung Teil 2 (3.12. Tag, PR folgt)

- **Abschied (R5-W2-51, Rest):** Max geht zu Ramses (Hingehen vor Gegenstand, AP-05), gibt Wein und Handy mit
  der Geste `benutzen` und hält den Goldenen Sack hoch (`hochhalten`), Blick zu Ramses.
- **Training (R5-AN-67):** Max geht vor jedem Wurf an den Wurfhebel und fliegt im Bogen (Tween mit `katapult`)
  zu drei verschiedenen Landeplätzen: Wurf 1 kurz mit `fallen`, Wurf 2 weit mit `wackeln`, Wurf 3 steht
  (`welt_2.gd` `_zum_hebel`, `_katapult_flug`). Beleg: `prio1/ap11_training_flug.gif`. Die rote Kiste und die
  fehlenden Schuhe im Streifen `katapult`/`hinsetzen` bleiben für AP-07 (PC).
- **Ungenutzte Gesten (R5-AN-14, Sebastian 3.12.):** Die Warte-Gesten des Schreibers (`einnicken`,
  `stift_kauen`, `strecken_gaehnen`) laufen im Thronsaal. Der gelbe Fächerwedler steht als zweiter Wedler links
  neben Ramses (Layout-Effekt mit dem Idle-Teil seines Bogens, Raumlicht wie die Figuren, ohne Text), der blaue
  bleibt rechts. Beleg: `prio1/ap11_gelber_faecherwedler.png`. Hermes: auf der Stelle `joggen_posen`, über
  Strecke `joggen` („Beide: Stelle und Strecke“).
- Damals offen (überholt, gültig ist der Status oben): Pixels Kletterpartie (R5-W2-29, braucht Posen und ein Sandalen-Bild, siehe `pc-arbeitsliste.md`),
  Sobek als Gefolge (Text im anderen Thread), Speer-Bild.

## Zulieferungen

**Von Sebastian**

- Abnahme: GIF der Szenen in Spieltempo.

**Aus anderen Paketen**

- **[AP-04](AP-04-figurenposition-abgleichen.md) zwingend vorher** (Leonidas und Archimedes stehen sonst außerhalb des Raums, Welt 2 ist dann nicht prüfbar).
- [AP-16](AP-16-inventar-und-oberflaeche.md) (Inventarleiste) für die Prüfung im Spiel nach Tag 1; bis dahin mit den Umgehungen aus dem Kapitel Welt 2 prüfen.
- [AP-05](AP-05-standpunkte-und-hingehen.md), Bilder aus [AP-07](AP-07-menschen-gesten-meshy-rig.md)/[AP-08](AP-08-effekte-und-fehlende-bewegungen.md).

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/skripte/welt_2.gd`, Raum-Skripte Welt 2, `gesten_welt_2.gd`

## Fertig, wenn

- Welt 2 mit echten Klicks bis Welt 3 gespielt (nach AP-04 und AP-16 ohne Umgehung), Kontrollpunkte `kontrollpunkte/welt-2/`.
- GIFs Stadionlauf, Kletterpartie, Finaltag, Parade abgenommen.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- `welt_2.gd` ändern auch [AP-04](AP-04-figurenposition-abgleichen.md), [AP-15](AP-15-speichern-und-laden.md) (R5-RC-01) und [AP-19](AP-19-zeilen-passend-zum-zustand.md); Reihenfolge absprechen.

## Umsetzung Teil 1 (Nacht 02./03.12., ohne Textänderung)

- **Stadionlauf (R5-W2-25, R5-AN-63):** `_tag_1()` läuft als eine Szene. Leonidas rennt bei „MARATHON!“ los (vor `W2_TAG1_LEO_0020`, nicht erst nach der Erzählung), Max und die Schildkröte laufen gleichzeitig die Bahn entlang; die Schildkröte bekommt ihr Tempo so, dass beide zugleich ankommen. Leonidas kommt am Ende zurück.
- **Finaltag (R5-W2-41):** neuer Schalter `W2_FINALTAG`; Ramses, Fächerwedler, Archimedes und Cicero stehen ab Beginn im Stadion (`_wettkampf()`, Cicero-Plan). Steht Max auf dem Platz einer dazukommenden Figur, rückt sie zur Seite.
- **Würfe (R5-W2-42):** `_mit_wuerfen()` setzt vor die Wurfzeilen einen Flug des Gegenstands (Bogen mit Drehung, Bild aus `grafik/gegenstaende/`, Richtung nach Max' Blick). Der Speer hat noch kein Bild und bleibt bei der Wurfgeste.
- **Kamera (GD-W2-06):** über die Sprecher-Kamera aus AP-10 Teil 2 (`Spiel._sprecher_zeigen`, unsichtbare Sprecher werden übergangen).
- **Steinmetz (R5-W2-03):** Steinblock als Vordergrund-Teil vor ihm (`grafik/props/steinblock_steinmetz.png`, Layout `nil_delta.vordergrund.steinblock`); der Meißel trifft die obere Ecke. Quelle: ein Gemini-Bild (Nano Banana 2.1, 1K, etwa 0,04 $) mit dem Raum-Ausschnitt als Stilvorlage, Original `E:\Game Engine\Grafiken\assets\props\steinblock_steinmetz_v01.png`; Magenta freigestellt, auf 58×104 verkleinert, 24 Farben.
- **Parade (R5-W2-51, Teil):** Während `W2_PARA_NAR_0220` rennt Hermes einmal über die Bahn (`joggen`), Pixel schwebt auf einem Kissen (`grafik/props/pixel_kissen.png`, Gemini wie oben, 46×24) vorn an Max heran und landet nach der Szene; zu `W2_PARA_NAR_0250` streift ein weicher Lichtkegel vom Handy über die Ränge. Abschied (PIX 0300 bis MAX 0360) bleibt Standbild.
- Tests: `welt_2_anspiel.gd` 108/0, `alles_pruefen` grün.
- GIFs in Spieltempo: `ap11_stadionlauf.gif`, `ap11_finaltag.gif`, `ap11_parade.gif` (Projektordner `prio1/`).

**Damals offen für Teil 2 (überholt, gültig ist der Status oben):** Abschied (R5-W2-51, Rest), Pixels Kletterpartie (R5-W2-29), Trainings-Kiste (R5-AN-67), Sobek als Gefolge (R5-W2-09; die vorgeschlagene Zeile „Komm mit …“ ist eine Textänderung und wartet auf Sebastian), ungenutzte Gesten (R5-AN-14), Speer-Bild.

## Belege und Quellen

- [Welt 2, Animationen und Kandidaten](../bericht/03-welt-2.md)
- [Weltübergreifend M-05](../bericht/09-weltuebergreifend.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
