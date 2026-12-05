[← Übersicht](00-uebersicht.md)

# AP-06 Vierbeiner über Meshy-Clips: Pixel, Minka, Ziegen, Hofkater

| | |
| --- | --- |
| **Status** | erledigt (PR #55, 4.12.): Pixel aufstehen, hinlegen, aufwachen, schnuppern; Minka-Gang mit allen vier Beinen und Putzen; XXL-Ziege mit gebogenen gezeichneten Beinen; Hofkater Schwanzzucken; Doku R5-EXT-03. Offen bleibt nur der Kandidat Pixel `fressen` (keine Szene verlangt ihn) |
| **Thread / PR** | – (Stand 03.12.) |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 2 (Versuch in Welle 1 möglich) |
| **Aufwand** | Versuch 3 bis 4 h, danach 1 bis 2 h je Tier |
| **Kosten** | Versuch 10 bis 25 Meshy-Credits aus dem Bestand (0 €); je weiteres Tier etwa 3 Credits je Clip plus Rig etwa 20, falls kein vorhandenes Vierbeiner-Rig passt |
| **Funde** | 3 (0 kritisch, 3 wichtig, 0 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-06 aus `docs/review/2026-11-21/arbeitspakete/AP-06-vierbeiner-ueber-meshy.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Meshy hat inzwischen 127 Vierbeiner-Clips (Katze, Kuh, Hirsch u. a.) und riggt Vierbeiner (`animation_type: quadruped`). Damit geht der bewährte Weg „Clip als Winkelquelle plus Teile-Rig aus dem gemalten Sprite“ auch für Tiere. Die schwächsten Tier-Animationen: Pixels Sitzen ↔ Stehen (bis 43 % Größensprung, keine Zwischenposen), Pixels Gang (kurze Beine, gleitet), Minka (Randpixel, zwei Blickrichtungen), Ziegen.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| R5-AN-02 | wichtig | Der Kater wechselt in diesen Folgen von Bild zu Bild Größe und Zeichnung. | [06-animationen](../bericht/06-animationen.md) |
| R5-AN-07 | wichtig | Minkas Gang hat Reste, und sie blickt in zwei Richtungen. | [06-animationen](../bericht/06-animationen.md) |
| R5-EXT-03 | wichtig | Doku überholt: „Meshy riggt keine Vierbeiner“ (`docs/lessons-learned.md` Abschnitt 1, Tabelle „Tiere“) und „Keine Vierbeiner“ (`docs/quellen.md`, Meshy). Meshy hat heute … | [12-externe-quellen](../bericht/12-externe-quellen.md) |

## Was zu tun ist

1. Versuch „Pixel-Gang aus dem Meshy-Katzenclip“: Clip ansehen, Fußfolge, Hoch-Tief von Schulter und Becken und Schwanz auslesen; bei Pixels kurzen Beinen (etwa 15 px) eher die acht Posen danach neu ordnen oder malen als zwei Glieder je Bein drehen. GIF alt/neu an Sebastian.
2. Bei Erfolg: Sitzen ↔ Stehen einmal sauber (5 bis 6 Bilder, ein Maßstab, Hinterteil bleibt am Ort) und in `aufstehen`, `hinlegen`, `schnuppern`, `aufwachen` wiederverwenden (R5-AN-02, Rang 3). `aufwachen` 6 bis 8 Bilder wie im Erzählertext `P0_DACH_NAR_0290`; `springen` mit Anlauf, Abdruck, Flug, Landung und Flugkurve aus [AP-03](AP-03-gangtempo-und-bewegung-im-code.md) (Rang 13); `fressen` 4 Bilder (Kandidat Prolog).
3. Minka: Stand spiegeln, Gang säubern (8 Bilder, Randpixel weg), Putzen 5 bis 6 Bilder (R5-AN-07, Rang 4).
4. Ziegen (Kuh- oder Hirsch-Clip): saubere Fußlinie, XXL-Ziege schwankt heute 9 % (Bedarf B2). Hofkater und Pixel im Ziegenfell danach.
5. Prüfung für Vierbeiner (genau vier Beine, Fußfolge, eine Fußlinie, keine Löcher) aus [AP-00](AP-00-werkzeuge-vom-pc.md) vor dem ersten Zeigen laufen lassen.
6. Doku berichtigen (R5-EXT-03): `docs/lessons-learned.md` Abschnitt 1, Tabelle „Tiere“, und `docs/quellen.md`. PR #48 hat beide Stellen schon mit einem Hinweis versehen; nach dessen Merge nur das Ergebnis des Versuchs nachtragen.

## Zulieferungen

**Von Sebastian**

- Kostenfreigabe als wörtlicher Satz vor dem ersten Meshy-Aufruf, mit Kontostand (Regel aus `CLAUDE.md`).
- Abnahme des Versuchs (GIF in Spieltempo, Kontaktbogen vergrößert), bevor weitere Tiere folgen.
- Falls Posen neu gemalt werden: Posenbögen über Meshy/Gemini (höchstens vier Posen, Magenta, „the tomcat“).

**Aus anderen Paketen**

- [AP-00](AP-00-werkzeuge-vom-pc.md) (Rig-Werkzeug und Vierbeiner-Prüfung im Repo).
- [AP-01](AP-01-pixel-ein-kater.md) (Pixels eine Zeichnung) vorher, damit der Gang zur neuen Ruhe passt.
- [AP-03](AP-03-gangtempo-und-bewegung-im-code.md) (Flugkurve) für `springen`.
- Welt-4-Thread: macht laut Regel 5 in PR #48 zuerst den Gepard als Probelauf. Wer zuerst fertig ist, gibt Werkzeug und Erfahrung weiter; nicht zweimal dasselbe Vierbeiner-Rig bauen.

**Von außen (Werkzeuge, Quellen, Kosten)**

- Meshy-Animationsbibliothek (Katzen-, Kuh-, Hirschclips). Preise laut Projekt: Clip 3 Credits, Rig etwa 20, Bild 4.
- Als Vorlage, nicht zum Einbau: LuizMelo Pet Cats (CC0), Slynyrd 25 und Feraday Miller für die Schrittfolge (Kapitel 1.7).

## Dateien, die dieses Paket ändert

`game/grafik/figuren/` (Pixel, Minka, Ziegen, Hofkater), `game/daten/figuren/*.json` (erzeugt), `tools/figur.py` (`vierbeiner`), `docs/lessons-learned.md`, `docs/quellen.md`

## Fertig, wenn

- Versuch: GIF alt/neu von Pixels Gang, von Sebastian beurteilt; Entscheidung „weiter“ oder „anderer Weg“ festgehalten (höchstens drei Versuche auf demselben Weg).
- Je fertiges Tier: Vierbeiner-Prüfung grün, Kontaktbogen vergrößert, GIF in Spieltempo im Raum mit allen Figuren.
- Doku berichtigt.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Nur die Winkel aus dem Clip übernehmen, nie den gerenderten 3D-Körper (früherer Versuch „sah nach anderer Katze aus“).
- Bei 70 % des freigegebenen Budgets melden.

## Belege und Quellen

- [Externe Quellen 1.1 (Meshy) und 1.7 (Empfehlung)](../bericht/12-externe-quellen.md)
- [Animationen, Rangliste Rang 3, 4, 7, 13](../bericht/06-animationen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
