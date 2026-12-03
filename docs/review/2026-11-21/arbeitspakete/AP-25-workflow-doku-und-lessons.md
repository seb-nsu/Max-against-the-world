[← Übersicht](00-uebersicht.md)

# AP-25 Workflow, Doku, Lessons Learned, Audio-Doku

| | |
| --- | --- |
| **Status** | Teil erledigt (PR #54 offen); Rest braucht Freigaben (Audio-Doku, Lessons, alte Zweige) |
| **Thread / PR** | PR #54 (Stand 03.12.) |
| **Priorität** | Prio 2 (alle weiteren Punkte) |
| **Welle** | laufend |
| **Aufwand** | klein je Punkt |
| **Kosten** | 0 € |
| **Funde** | 11 (0 kritisch, 6 wichtig, 5 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-25 aus `docs/review/2026-11-21/arbeitspakete/AP-25-workflow-doku-und-lessons.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Was die Arbeit selbst langsamer oder riskanter macht: Review am Nutzungslimit, Sammel-PRs, Belege mit 71 % des Repos, Fenster der Werkzeuge mitten auf dem Bildschirm, KI-Protokoll unvollständig, alte Zweige, CI ohne Cache. Dazu die Lessons-Vorschläge aus Kapitel 10 und drei Fehler in der Audio-Doku.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| WF-01 | wichtig | Dieses Review ist selbst am Nutzungslimit gescheitert. | [11-workflow](../bericht/11-workflow.md) |
| WF-06 | wichtig | Review und Umsetzung in einem Sammel-PR. | [11-workflow](../bericht/11-workflow.md) |
| WF-07 | wichtig | Review-Belege machen 71 % des Repository-Stands aus | [11-workflow](../bericht/11-workflow.md) |
| WF-09 | wichtig | Die Werkzeuge im Repo öffnen ihr Fenster mitten auf dem Bildschirm | [11-workflow](../bericht/11-workflow.md) |
| WF-12 | wichtig | weiterhin offen (WF-05 vom 20.11., W3-14): | [11-workflow](../bericht/11-workflow.md) |
| R5-EXT-05 | wichtig | Der Leitmotiv-Plan („bei ACE-Step die Aufnahme als Referenz-Audio mitgeben“) geht technisch nicht auf: Referenz-Audio überträgt laut Tutorial Klangfarbe und Stimmung, … | [12-externe-quellen](../bericht/12-externe-quellen.md) |
| WF-16 | kosmetisch | weiterhin offen (WF-12 vom 17.11., WF-14 vom 20.11.): | [11-workflow](../bericht/11-workflow.md) |
| WF-17 | kosmetisch | weiterhin offen (WF-11 vom 17.11., WF-13 vom 20.11.): | [11-workflow](../bericht/11-workflow.md) |
| R5-AN-16 | kosmetisch | Im Spielordner liegen 26 Streifen, die durch `_v02` ersetzt sind, und 5 ohne Aufruf (`effekt_maschine`, `effekt_teig`, `kerze`, `w3_neonschild`, … | [06-animationen](../bericht/06-animationen.md) |
| R5-EXT-04 | kosmetisch | `docs/04-audio.md` (auch die neuere Fassung auf `origin/claude/project-thread-hfwol7`) nennt für ACE-Step 1.5 „Apache-2.0-Lizenz … so in die Credits eintragen“. Code und … | [12-externe-quellen](../bericht/12-externe-quellen.md) |
| R5-EXT-06 | kosmetisch | `docs/04-audio.md`: ElevenLabs Music, „Spiele ausdrücklich erlaubt“. Die Musik-Bedingungen (09.10.2026) nehmen „Studio Games“ aus; erlaubt sind nur „Indie Games“ (Spiel … | [12-externe-quellen](../bericht/12-externe-quellen.md) |

## Was zu tun ist

1. Lessons-Vorschläge aus Kapitel 10 mit Sebastian durchgehen und eintragen (Sebastian gibt frei).
2. Belege künftig außerhalb von `main` (WF-07); Review und Umsetzung getrennte PRs (WF-06).
3. Werkzeug-Fenster außerhalb des Bildschirms (WF-09), KI-Protokoll mit Status und Kosten (WF-12), alte Zweige löschen und „Automatically delete head branches“ (WF-16), CI-Cache und Pfadfilter (WF-17), Arbeit in kleinen Schritten speichern (WF-01).
4. Altfassungen und abgelöste Streifen aufräumen (R5-AN-16, alt A-07).
5. `docs/04-audio.md`: ACE-Step-Lizenz MIT (R5-EXT-04), Leitmotiv-Plan (R5-EXT-05), ElevenLabs-Grenze (R5-EXT-06); ACE-Step-Versuch mit zwei Stücken als eigenes späteres Paket.
6. Vorschläge für `docs/quellen.md` aus Kapitel 12 übernehmen.

## Umsetzung Teil 1 (Nacht 03.12., PR #54, nur Software und Grafik)

- **WF-09:** `CQ_FENSTER=aus` (siehe AP-24), Liesmich der Werkzeuge nachgetragen.
- **WF-17:** Godot im Cache, Godot-Jobs übersprungen, wenn ein PR nur `docs/` oder `*.md` ändert (Job `aenderungen`).
- **R5-AN-16, Teil:** 25 durch `_v02` ersetzte Streifen nach `archiv/grafik/ambiente/` (außerhalb des Spiels).
- Offen: Audio-Doku, Lessons-Vorschläge, alte Zweige (Freigabe Sebastian), die 5 Streifen ohne Aufruf (warten aufs Finale).

## Zulieferungen

**Von Sebastian**

- Freigabe der Lessons.
- In den GitHub-Einstellungen „Automatically delete head branches“ einschalten.

**Aus anderen Paketen**

- keine

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`docs/lessons-learned.md`, `docs/quellen.md`, `docs/04-audio.md`, `docs/03-produktion.md`, `.github/workflows/`, Werkzeuge mit Fenster

## Fertig, wenn

- Jeder Punkt erledigt oder bewusst verworfen und notiert.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Neue Erkenntnisse nach `docs/lessons-learned.md`, nicht in `CLAUDE.md`.

## Belege und Quellen

- [Workflow](../bericht/11-workflow.md)
- [Lessons Learned – Vorschläge](../bericht/10-lessons-learned.md)
- [Externe Quellen 4](../bericht/12-externe-quellen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
