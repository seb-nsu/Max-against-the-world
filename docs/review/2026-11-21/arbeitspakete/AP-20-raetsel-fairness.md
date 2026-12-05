[← Übersicht](00-uebersicht.md)

# AP-20 Rätsel: Lösung nicht im Menü, nichts löst sich von selbst

| | |
| --- | --- |
| **Status** | erledigt; R5-W2-33 (d) ließ sich im Klick-Durchspieltest am 4.12. nicht mehr nachstellen |
| **Thread / PR** | PR #54 (Stand 03.12.) |
| **Priorität** | Prio 2 (alle weiteren Punkte) |
| **Welle** | 5 (Entscheidung Sebastian) |
| **Aufwand** | mittel |
| **Kosten** | 0 € |
| **Funde** | 14 (0 kritisch, 9 wichtig, 5 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-20 aus `docs/review/2026-11-21/arbeitspakete/AP-20-raetsel-fairness.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

An sechs Stellen steht die Lösung im Auswahlmenü, an vier davon in Lösungsreihenfolge (M-03); Testkammer 1 öffnet sich ohne den zweiten Schritt; der leere Krug täuscht Erfolg vor.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-W1-20 | wichtig | Der leere Krug täuscht Erfolg vor. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-29 | wichtig | Die Geheimtür bietet die vier Passwort-Teile schon in der richtigen Reihenfolge an (Mo, Knuddel, Puddi, Bärchen). Viermal die oberste Zeile klicken löst das Rätsel; die … | [02-welt-1](../bericht/02-welt-1.md) |
| GD-W2-07 | wichtig | Bestätigt: Die 16 Kacheln sind eine Textliste, sechs sind sichtbar, die ersten vier sind die Lösung in Lösungsreihenfolge (Mann, Katze, Pharao, Ohr). Kein Abbruch, keine … | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W2-08 | wichtig | Bestätigt: Die Kaugummiblase gibt es nur mit „Kaugummi auf Kaugummi“. Kaugummi auf Hofkater und auf Pixel: Ersatzzeilen. Stufe 3 der Pfote nennt außerdem Dose und Sobek, … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-50 | wichtig | Der Paraden-Plan ist eine nackte Auswahlliste, und sie steht in der Lösungsreihenfolge. | [03-welt-2](../bericht/03-welt-2.md) |
| GD-W3-04 | wichtig | Bestätigt: Die Pastille lässt sich nur schlucken, indem man sie in der Leiste zweimal anklickt. Rote Pastille auf Max: `SYS_ERS_MAX_0230`; auf den Automaten: … | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-04 | wichtig | Das Kabelrätsel ist „drei Zeilen von oben nach unten“. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-07 | wichtig | Kammer 1 löst sich beim Tausch von selbst. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-14 | wichtig | Kammer 1 lässt sich vom Eingang aus lösen, ohne das Portalgerät zu nehmen; Bernds Vorstellung kommt dann nach der Lösung. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W1-25 | kosmetisch | Eine falsche Antwort bei der Maklerin beendet das Gespräch; für jeden Versuch muss man sie neu anklicken. Vor der Freischaltung durch Zeldina sagt die Maklerin bei jedem … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-11 | kosmetisch | Kleinigkeiten bei R8: (a) Die Bausteine stehen in der Reihenfolge, in der man sie gesammelt hat; nach dem normalen Anfang (Fährmann, dann Handy ansehen) sind die ersten … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-33 | kosmetisch | (a) Steinmetz ohne Entwurf: Ein Klick bestellt sofort „irgendwas“ und gibt den „Haufen“ (ein weiterer Platz in der Leiste), ohne Rückfrage; Max nennt dabei „Einen … | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-05 | kosmetisch | Die drei Regeln stehen im Menü in Lösungsreihenfolge obenan („Regel 1 vorhalten“, „Regel 2 …“, „Regel 3 …“). Dreimal die jeweils nächste Zeile löst das schwerste Rätsel … | [04-welt-3](../bericht/04-welt-3.md) |
| R5-W3-13 | kosmetisch | R13 lässt sich lösen, während Max in der Simulation im Turm steht und die Basis noch nie gesehen hat. Max spricht dann trotzdem in der Szene, als stünde er daneben („Das … | [04-welt-3](../bericht/04-welt-3.md) |

## Was zu tun ist

1. Je Rätsel einen Umbau-Vorschlag (Reihenfolge mischen, Fehlversuche mit eigener Zeile, Schritte erzwingen) als Liste an Sebastian.
2. Nach Entscheidung umsetzen, `docs/raetsel/` zuerst, dann Code.

## Umsetzung Teil 1 (Nacht 03.12., PR #54, nur Software und Grafik)

- **Entscheidung nach Empfehlung (Sebastian, 02.12.: „setze nach deinen Empfehlungen um“): mischen.**
  `Spiel.auswahl_gemischt()` zeigt die Einträge je Sitzung fest gemischt, nie in Lösungsreihenfolge, „Doch nicht“
  bleibt unten. Eingesetzt bei Geheimtür (R5-W1-29), Kacheln (GD-W2-07, dazu „Doch nicht“ zum Abbrechen),
  Paraden-Plan (R5-W2-50), Kabel (R5-W3-04) und den drei Regeln (R5-W3-05).
- **Steckbrief auf die Maklerin** löst R9 wie Option 0470 (R5-W1-42, eigentlich AP-18), Test in `prolog_durchlauf.gd`.
- Damals offen (überholt, gültig ist der Status oben): Fehlversuche mit eigener Zeile und erzwungene Schritte (Texte, Rätselabläufe).

## Umsetzung Teil 2 (03.12., Empfehlungen von Sebastian bestätigt)

- Leerer Krug: eigene Zeile W1_HOGG_MAX_0525, kein falscher Erfolg (R5-W1-20).
- Maklerin: nach falscher Antwort bleibt das Menü offen (R5-W1-25).
- Kaugummi wirkt im Duell auch auf Hofkater, Pixel, Max, Ramses und das Pixel-Feld; Pfote Stufe 3 nennt die Bedienung (GD-W2-08).
- Sphinx: Bausteine gemischt mit „Doch nicht“, Zeile 0375 für einen fehlenden Baustein, Pixels Zeile je Lösungswort (0530/0532/0534), Rätsel-Option nach R8 weg (R5-W2-11).
- Steinmetz fragt ohne Entwurf nach (0032/0034), Pfote nimmt Schritte im eigenen Raum zuerst, Max geht zu den Fächerwedlern (R5-W2-33 a–c). Offen: (d) Hand beim Raumwechsel, Ursache unklar.
- Pastille auf Max oder Automat wird geschluckt; Pfote Stufe 3 nennt die Bedienung (GD-W3-04).
- Kammer 1: Code-Sicht erst nach Bernds Vorstellung, der Tausch macht Max nur schwer, gelöst auf dem Schalter, danach Zeile 0325 (R5-W3-07, R5-W3-14).
- Rätsel 13 mit Max in der Simulation: ohne W3_PIEP_MAX_0140 (R5-W3-13).

## Zulieferungen

**Von Sebastian**

- Entscheidung je Rätsel (Karte mit Empfehlung).

**Aus anderen Paketen**

- Vor [AP-18](AP-18-hilfe-pfote-und-notizbuch.md) und [AP-19](AP-19-zeilen-passend-zum-zustand.md).

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`docs/raetsel/`, `welt_1.gd` bis `welt_3.gd`, Dialogdaten (erzeugt)

## Fertig, wenn

- Kein Menü mehr in Lösungsreihenfolge; jedes geänderte Rätsel mit echten Klicks gelöst.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- keine

## Belege und Quellen

- [Weltübergreifend M-03](../bericht/09-weltuebergreifend.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
