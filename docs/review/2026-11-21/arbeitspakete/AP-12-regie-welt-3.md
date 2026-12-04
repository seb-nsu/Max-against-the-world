[← Übersicht](00-uebersicht.md)

# AP-12 Szenen-Regie Welt 3

| | |
| --- | --- |
| **Status** | erledigt im Code (Teil 1 und 2: R13-Positionen, Welt-Ende geteilt, gesehene Szenen überspringen); Bilder M.U.T.T.I. und Hausmeister über AP-07/08 (PC) |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 3 |
| **Aufwand** | mittel (1 bis 2 Tage) |
| **Kosten** | 0 € für den Einbau; Bilder aus AP-07/AP-08 |
| **Funde** | 6 (0 kritisch, 6 wichtig, 0 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-12 aus `docs/review/2026-11-21/arbeitspakete/AP-12-regie-welt-3.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Welt 3 ist die sauberste Welt, aber zwei Wendepunkte sind nicht zu sehen: das Déjà-vu, um das sich Rätsel 3a dreht, und Opas Nachricht. Vom Klick auf die Energiezelle bis zum nächsten eigenen Klick vergehen 6:40 Minuten.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-64 | wichtig | Die Geste „fängt Pixel auf“ läuft an Morphäus' Standplatz, 200 px links von Pixel. Pixel bleibt neben Max sitzen, wird weder gefangen noch getragen, kommentiert aber, … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-71 | wichtig | In beiden Kammern kommt die Wirkung des Tauschs als harter Bildwechsel nach dem ganzen Text. Kammer 2: Der Laser ist noch rot, als Max sagt, er gehe hindurch; Max geht … | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-72 | wichtig | Die Zeitlupen-Pose ist vorbei, bevor der Text sie beschreibt. Die Geste läuft als „vor“ in 3 s ab und endet im aufrechten Stand; danach liest man 12 s lang, dass Max … | [06-animationen](../bericht/06-animationen.md) |
| R5-W3-24 | wichtig | Opas Nachricht, der Wendepunkt der Welt, spielt am Bildrand und ohne Bild. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-25 | wichtig | Vom Klick auf die Energiezelle bis zum nächsten eigenen Klick vergehen 6 min 40 s. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-26 | wichtig | Das Déjà-vu, um das sich Rätsel 3a dreht, ist nicht zu sehen. | [04-welt-3](../bericht/04-welt-3.md) |

## Was zu tun ist

1. Déjà-vu: Pixel geht mit `walk` zweimal auf gleichem Weg am Automaten vorbei (R5-W3-26, 0 neue Bilder).
2. Morphäus geht zu Pixel, fängt ihn dort, hält ihn (eine Pose „hält Kater“) (R5-AN-64).
3. Opas Nachricht: Piepsi in die Bildmitte, Opa als Hologramm aus [AP-08](AP-08-effekte-und-fehlende-bewegungen.md) (R5-W3-24).
4. Testkammern 2 und 3: Wirkung des Tauschs mit dem Text statt als harter Bildwechsel danach, Max geht durch den Laser, Bernd mit `davonschweben` (R5-AN-71). Zeitlupe im Büro: Pose hält, solange der Text sie beschreibt (Geste nicht als „vor“) (R5-AN-72).
5. Schluss-Strecke (R5-W3-25) teilen oder mit Bewegung füllen; M.U.T.T.I. Abschalten während der Erzählerzeile (Bilder aus [AP-08](AP-08-effekte-und-fehlende-bewegungen.md)), Hausmeister-Abgang hinter Max entlang (Gang aus [AP-07](AP-07-menschen-gesten-meshy-rig.md)).

## Umsetzung Teil 2 (3.12. Tag, PR folgt)

- **R13-Szene (Positionen):** Pixel geht seit Teil 1 an den Tisch; Max stellt sich beim Hingehen zu Kalle oder
  zum Rebellen nicht mehr in sie (nachgemessen von links und rechts). Der Partner meidet beim Folgen andere
  Figuren (AP-05 Teil 4).
- **Welt-Ende geteilt statt gekürzt (R5-W3-25, Sebastian 3.12.):** Nach dem Abschied in der Basis (0010 bis
  0080) ist man frei, der Stand wird gespeichert. Auf der Straße sagt der Erzähler 0090, die Telefonzelle klingelt
  alle sechs Sekunden, die Pfote schickt hin (`W3_ENDE_PIX_0110`), und erst Benutzen der Zelle spielt 0100 bis 0140.
  Kein Satz fällt weg. Ältere Stände, die in der Basis oder auf der Straße mitten im Ende gespeichert sind,
  laufen weiter (`nach_laden_*`). Geprüft in `welt_3_anspiel.gd`.
- **Gesehene Szenen überspringen (R5-W3-25):** Welche Zeilen schon einmal liefen, steht spielstandübergreifend in
  `user://gesehen.json`. Beginnt eine Szene mit einer gesehenen Zeile, erscheint unten rechts ein Knopf „»»“, der
  wie Esc die ganze Szene überspringt (`Spiel.szene_ueberspringen`). Ohne neuen Text.

## Zulieferungen

**Von Sebastian**

- Abnahme: GIF der Szenen.
- Zustimmung, falls Zeilen der Schluss-Strecke gekürzt werden.

**Aus anderen Paketen**

- [AP-04](AP-04-figurenposition-abgleichen.md), [AP-05](AP-05-standpunkte-und-hingehen.md), Bilder aus [AP-07](AP-07-menschen-gesten-meshy-rig.md) und [AP-08](AP-08-effekte-und-fehlende-bewegungen.md).
- [AP-15](AP-15-speichern-und-laden.md) behebt R5-W3-22 (Schluss-Szene nach dem Laden); beide ändern die Schluss-Szene, deshalb nacheinander.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/skripte/welt_3.gd`, Raum-Skripte Welt 3, `gesten_welt_3.gd`

## Fertig, wenn

- Welt 3 mit echten Klicks bis Welt 4 gespielt.
- GIFs Déjà-vu, Morphäus, Opas Nachricht abgenommen.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- keine

## Umsetzung Teil 1 (Nacht 02./03.12., ohne Textänderung)

- **Déjà-vu (R5-W3-26):** Pixel läuft zu `W3_APO_PIX_0180` und `0190` je einmal auf demselben Weg am Automaten vorbei (`DEJAVU_WEG` in `welt_3.gd`), die Kamera fährt dafür zum Automaten (`Spiel.kamera_zu`, neu), beim zweiten Gang flackert die Linse; danach geht Pixel zu Max zurück. Auch der Einzelgang (Pixel klickt den Automaten) ist zu sehen. GIF `ap12_dejavu.gif`.
- **Zeitlupe (R5-AN-72):** Max biegt sich zurück (Bild 0 bis 4) und hält die Pose während der ganzen Erzählerzeile; erst zu „Ich komm nicht mehr hoch“ richtet er sich mit der Hand im Kreuz auf (Bild 5 bis 9). Der Eintrag „vor“ in `gesten_welt_3.gd` ist dafür entfallen. GIF `ap12_zeitlupe.gif`.
- **Morphäus fängt Pixel (R5-AN-64):** Morphäus geht von der Seite, auf der Max nicht steht, zu Pixel, spielt dort `kater_halten` (der fertige, bisher zurückgestellte Bogen W3-P30) und hält den Kater bis zur Blende; Pixel ist dafür ausgeblendet und spricht aus Morphäus' Armen. Nach dem Ebenenwechsel ist Pixel wieder sichtbar. `fangen` ist damit zurückgestellt. GIF `ap12_morphaeus_faengt_pixel.gif`.
- **Opas Nachricht (R5-W3-24):** Piepsi steht bei x 1170 statt 1245 und ist damit ganz im Bild (Layout und Raumszene); Pixel geht vor seinem Satz an den Tisch; mit „Die Tasse kippt“ blendet der Hintergrund weich auf „Kaffee am Boden“ (neuer Schalter `W3_KAFFEE`, gleiche Bilder wie nach R13). Das Hologramm war schon gebaut (AP-08) und steht jetzt im Bild. GIF `ap12_opas_nachricht.gif`.
- **Kammern 2 und 3 (R5-AN-71):** Der Laser wird mit `W3_KAM2_NAR_0090` matt (weiche Blende, Schalter `W3_LASER_MATT`), Max geht mit seinem Satz durch das Lasertor. In Kammer 3 springt die Tür mit `W3_KAM3_NAR_0100` auf (`W3_KAM3_TUER`, das Schlüsselloch redet dann nicht mehr), Bernd steigt mit `davonschweben` auf und blendet aus, das Huhn plumpst zu Boden und bleibt als Vordergrund liegen (`W3_KAM3_HUHN`). Ältere Spielstände mit R9d bekommen beide Schalter beim Betreten. GIFs `ap12_kammer2.gif`, `ap12_kammer3.gif`.
- **Schluss-Strecke (R5-W3-25, Teil):** Die Dachboden-Ankunft ist seit AP-09 Teil 2 in Ankunft, Übergabe (eigener Klick mit der Zelle) und Rest geteilt. Neu: Mit `ZS3_DACH_NAR_0090` trägt Opa die Zelle zur Kiste mit den Fernbedienungen und legt sie hinein; mit `ZS3_DACH_NAR_0130` läuft Pixel hin, springt hinein, wühlt, kommt mit der Zelle im Maul zurück und legt sie auf die Werkbank (`room_dachboden.gd`, `_zelle_tragen`, `_pixel_wuehlt`). GIF `ap12_zs3_zelle_kiste.gif`.
- **Hausmeister-Abgang (R5-AN-65, Weg):** Steht Max auf dem Weg, rollt der Hausmeister mit seiner Roll-Bildfolge hinter ihm vorbei (18 px weiter hinten) statt durch ihn hindurch. GIF `ap12_hausmeister_hinter_max.gif`.
- Tests: `welt_3_anspiel.gd` 201/0, `prolog_durchlauf.gd` 989/0, `alles_pruefen` grün.

**Damals offen für Teil 2 (überholt, gültig ist der Status oben):** Max, Kalle und Rebell stehen in der R13-Szene eng (R5-P-12, Positionen); Abschied in der Basis kürzen und ein Überspringen gesehener Szenen (R5-W3-25, Rest: Kürzen ist eine Textänderung und wartet auf Sebastian).

## Belege und Quellen

- [Welt 3, Animationen und Kandidaten](../bericht/04-welt-3.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
