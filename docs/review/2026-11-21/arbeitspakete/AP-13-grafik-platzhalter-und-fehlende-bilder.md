[← Übersicht](00-uebersicht.md)

# AP-13 Grafik: Platzhalter ersetzen, fehlende Bilder malen

| | |
| --- | --- |
| **Status** | Teil erledigt (PR #52; Dorfplatz-Schilder, Kerze und Ring in PR #55); Rest am PC: pc-arbeitsliste.md, Zeilen 17 und 18 |
| **Thread / PR** | PR #52 (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 1 bis 2 (Sebastian liefert Bilder) |
| **Aufwand** | mittel; Engpass sind die Bilder |
| **Kosten** | Sebastians Gemini-Chat ohne Kosten je Bild; über Meshy 4 Credits je Bild oder Gemini-API etwa 0,07 $ je Bild |
| **Funde** | 12 (0 kritisch, 8 wichtig, 4 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-13 aus `docs/review/2026-11-21/arbeitspakete/AP-13-grafik-platzhalter-und-fehlende-bilder.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Platzhalter im Spiel (Pack-Fenster mit „Dos“-Feld, Hebel-Minispiel, Rede-Ringen als graue Fläche, Flusskarte als Textliste) und Dinge, die der Text beschreibt, die im Bild fehlen (Besen in Abstellkammer 1, Schilder ohne Schrift, Werkbank in den Zwischenspielen, Portalgerät in der Halterung).

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| W1-20 | wichtig | Weiterhin offen (W1-20 vom 17.11.). | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-21 | wichtig | Im Raum stehen zwei Kessel: einer gemalt im Hintergrund (grüner Sud, Feuer) und einer in Alwins Figurenbild, den er rührt. Max stellt sich zum Benutzen bei (195, 249) … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-32 | wichtig | Der Dosenöffner hat im Pack-Fenster ein Platzhalterbild: grünes Feld mit „Dos“. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-26 | wichtig | Das Hebel-Minispiel ist noch Platzhalter-Grafik. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-35 | wichtig | Vier Platzhalterbilder im Pack-Fenster: | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W2-43 | wichtig | Das Rede-Ringen ist eine Platzhalter-Fläche, und die Beleidigung steht beim Wählen nicht da. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-20 | wichtig | Das Portalgerät ist in der Halterung nicht zu sehen. | [04-welt-3](../bericht/04-welt-3.md) |
| R5-P-24 | wichtig | Was die Texte beschreiben, ist im Bild nicht zu sehen. Die Werkbank sieht in allen Zwischenspielen aus wie im Prolog: kein Eierkarton mit Ei (ZS1: „Ein Ei in einem … | [01-prolog](../bericht/01-prolog.md) |
| R5-W1-09 | kosmetisch | Tavernenschild und Aufsteller vor dem Ring-Laden sind leer (leere Holzfläche). Nach R1a sagt Pixel, Minka sitze im Stall; im Stall ist nur Stroh und ein Huhn. | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W1-24 | kosmetisch | Pixel sagt „Wo die Maklerin stand, hat jemand an die Wand gekritzelt“. Die Kritzelei ist von Anfang an links neben der Maklerin zu sehen und hat ihre Klickfläche (Raum-x … | [02-welt-1](../bericht/02-welt-1.md) |
| R5-W2-02 | kosmetisch | Die „Flusskarte“ ist eine Textliste. | [03-welt-2](../bericht/03-welt-2.md) |
| R5-W3-21 | kosmetisch | Das Symbol „Agent Schmidts Sonnenbrille“ ist schwarz auf dem dunkelblauen Grund von Leiste und Reisetasche kaum zu erkennen. | [04-welt-3](../bericht/04-welt-3.md) |

## Was zu tun ist

1. Zuerst eine Shotliste mit fester Nummer je Bild in `docs/grafik/fertige-prompts/` über den Generator (`tools/prompts_zusammensetzen.py`) anlegen; nicht von Hand in die erzeugte Datei schreiben. IDs in `status-alle-shots.md`.
2. Pack-Fenster: Bilder für Dosenöffner und die vier Welt-2-Teile (R5-W1-32, R5-W2-35). Sonnenbrillen-Symbol hell genug für den dunkelblauen Grund (R5-W3-21).
3. Hebel-Minispiel und Rede-Ringen als richtige Grafik (R5-W2-26, R5-W2-43); Flusskarte als Bild (R5-W2-02).
4. Abstellkammer 1: drei Besen als Props, Schrift aufs Schild (W1-20). Tavernenschild und Aufsteller (R5-W1-09). Ein Kessel statt zwei im Klassenzimmer (R5-W1-21). Kritzelei erst nach der Maklerin sichtbar (R5-W1-24). Portalgerät in der Halterung (R5-W3-20).
5. Werkbank in den Zwischenspielen so, wie die Texte sie beschreiben (R5-P-24): Varianten im selben Gemini-Chat aus dem Grundbild, beim Einbau nur die geänderte Stelle einsetzen.

## Umsetzung Teil 1 (Nacht 02./03.12., PR #52)

- **Sonnenbrillen-Symbol (R5-W3-21):** heller Rand um das Gestell und ein Glanzlicht je Glas,
  `tools/grafik_w3/sonnenbrille_rand.py`. Beleg: `prio1/ap13_sonnenbrille.png` (links alt, rechts neu).
- **Kritzelei (R5-W1-24):** Die Maklerin steht jetzt vor der Kritzelei (x 900 statt 965, Layout und Raum-Szene)
  und verdeckt sie bis Rätsel 9. Zeile und Nahansicht unverändert (Nahansicht spiegeln hieße die Schrift im
  Bild spiegeln). Beleg: `prio1/ap13_maklerin_vor_kritzelei.png`.

Damals offen (überholt, gültig ist der Status oben): Punkte 1 bis 3 und 5 sowie Besen, Schilder, Kessel und Portalgerät aus Punkt 4 (brauchen neue Bilder
aus Sebastians Gemini-Chat).

## Zulieferungen

**Von Sebastian**

- Bilder aus dem Gemini-Chat als PNG in voller Größe in den Grafikordner (nicht Screenshot, nicht JPEG).
- Abnahme je Bild im Raum mit allen Figuren.

**Aus anderen Paketen**

- [AP-00](AP-00-werkzeuge-vom-pc.md) (JPEG-Prüfung) hilft, ist aber nicht Voraussetzung.
- Rede-Ringen und Hebel: mit [AP-20](AP-20-raetsel-fairness.md) (Rätsel) abstimmen, falls die Darstellung des Rätsels sich ändert.

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`game/grafik/` (Props, Räume, Minispiele), `tools/layout/*.yaml` (nur neue Props), Prompt-Generator, `docs/grafik/status-alle-shots.md`

## Fertig, wenn

- Kein Platzhalter mehr im Spiel (Suche nach den Platzhalterbildern ergibt nichts).
- Je Bild Raumaufnahme mit allen Figuren, Screenshot-Referenzen unter Linux neu.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Gelungene Originale nicht ungefragt „verbessern“.
- Breite Räume als ein Panorama.

## Belege und Quellen

- [Weltübergreifend M-11](../bericht/09-weltuebergreifend.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
