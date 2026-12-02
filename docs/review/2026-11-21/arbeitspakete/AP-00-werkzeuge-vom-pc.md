[← Übersicht](00-uebersicht.md)

# AP-00 Animations-Werkzeuge vom PC ins Repo, Originale sichern

| | |
| --- | --- |
| **Status** | in Arbeit (Teil 1 Lauf-Rig und Prüfung: PR offen; Teil 2 Sicherung und Shot-Liste offen) |
| **Thread / PR** | Thread „Prio-1-Animationen und Grafik umsetzen“ |
| **Priorität** | Prio 1 (Animationen und Grafik) |
| **Welle** | 1 |
| **Aufwand** | klein bis mittel (2 bis 4 h, davon 1 h mit Sebastian am PC) |
| **Kosten** | 0 € |
| **Funde** | 3 (0 kritisch, 1 wichtig, 2 kosmetisch) |

## Auftrag zum Einfügen in einen neuen Thread

> Setze Arbeitspaket AP-00 aus `docs/review/2026-11-21/arbeitspakete/AP-00-werkzeuge-vom-pc.md` um. Lies vorher `CLAUDE.md` und die dort genannten Dokumente, dann diese Datei ganz und die verlinkten Kapitel des Reviews vom 21.11. Prüfe zuerst unter „Zulieferungen“, ob alles da ist, und nenne mir, was fehlt. Arbeite auf einem neuen Branch, ein PR je abgeschlossenem Teil. Trage Status, Thread und PR oben in dieser Datei und in `00-uebersicht.md` nach.

## Ziel

Die Animations-Pakete [AP-06](AP-06-vierbeiner-ueber-meshy.md) bis [AP-08](AP-08-effekte-und-fehlende-bewegungen.md) brauchen das Lauf-Rig und die Pflichtprüfung „zwei Beine, keine Löcher“. Beides liegt laut Review nur auf dem PC (117 Python-Skripte, das Lauf-Rig in sieben Fassungen). Dieses Paket holt die gültige Fassung ins Repo, damit jeder Thread in der Cloud damit arbeiten kann, und sichert die Originale.

## Funde

| ID | Priorität | Kurz | Kapitel |
| --- | --- | --- | --- |
| WF-15 | wichtig | weiterhin offen (WF-01 vom 17.11., WF-08/WF-09 vom 20.11.): | [11-workflow](../bericht/11-workflow.md) |
| WF-14 | kosmetisch | weiterhin offen (WF-13 vom 17.11., WF-12 vom 20.11.): | [11-workflow](../bericht/11-workflow.md) |
| WF-13 | kosmetisch | weiterhin offen (WF-09/WF-16 vom 17.11., WF-04 vom 20.11.): | [11-workflow](../bericht/11-workflow.md) |

## Was zu tun ist

1. Mit Sebastian am PC (Ordner `E:\Game Engine\Grafiken` und `E:\Claude`) die 117 Skripte sichten: welche Fassung des Lauf-Rigs gilt, welche Prüfskripte (zwei Beine, keine Löcher, Silhouette gegen Stand) laufen. Nur die gültigen nach `tools/` übernehmen, mit kurzem Kopfkommentar (Zweck, Aufruf, Eingaben). Nichts im Ordner `E:\Claude\Couch Quest` verschieben oder löschen.
2. Prüfen, was davon schon in `tools/figur.py` (`gehen`, `vierbeiner`, Klasse für Teile-Rigs) und `tools/grafik_w3/` steckt, und Dopplungen zusammenführen statt eine achte Fassung anzulegen.
3. Die Prüfung „zwei Beine, keine Löcher“ als Befehl, der auf einem fertigen Sheet läuft (`python3 tools/... <figur> <animation>`), und für Vierbeiner vorbereiten (vier Beine, Fußfolge, eine Fußlinie), weil [AP-06](AP-06-vierbeiner-ueber-meshy.md) sie braucht.
4. Eingangsprüfung gegen JPEG in `pixelieren.py` und `figur.py`: Warnung, wenn ein Original kein PNG ist (WF-14).
5. Sicherung der Originale (4,7 GB) mit Sebastian festlegen: wohin, wie oft. Ergebnis als Regel in `docs/03-produktion.md`.
6. WF-13: `status-alle-shots.md` je Welt aus den Daten erzeugen oder wenigstens Kopf und Zusammenfassung je Welt nachführen. Das ist die Gesamtliste aller Shot-IDs aus `CLAUDE.md`; die Animations- und Grafik-Pakete tragen dort ihre IDs nach.

## Zulieferungen

**Von Sebastian**

- Eine Sitzung am PC (Remote Control oder Ordnerzugriff), etwa eine Stunde: welche Rig-Fassung gilt, wo die Sicherung hin soll.
- Freigabe als wörtlicher Satz, falls Skripte aus dem PC-Ordner ins Repo kopiert werden.

**Aus anderen Paketen**

- keine

**Von außen (Werkzeuge, Quellen, Kosten)**

- keine

## Dateien, die dieses Paket ändert

`tools/` (neue Skripte, `figur.py`, `pixelieren.py`), `docs/03-produktion.md`, `docs/grafik/status-alle-shots.md`

## Fertig, wenn

- Ein Thread in der Cloud kann ohne PC einen Gang aus Clip-Winkeln und gemaltem Sprite bauen und die Zwei-Beine-Prüfung laufen lassen (vorgeführt an einem vorhandenen Gang, Ergebnis pixelgleich zum Sheet im Spiel).
- JPEG-Eingang wird gemeldet.
- Sicherung ist eingerichtet und in `03-produktion.md` beschrieben.
- `status-alle-shots.md` hat Kopf und Zahlen je Welt auf heutigem Stand.
- `python3 tools/alles_pruefen.py` grün, Lessons-Erkenntnisse in `docs/lessons-learned.md`, Status hier und in der Übersicht nachgetragen.

## Achtung

- Im gemeinsamen Ordner `E:\Claude\Couch Quest` nichts verwerfen oder zurücksetzen (Sebastians ungesicherte Godot-Änderungen).
- Keine großen Quellbilder nach `main` (WF-07).

## Belege und Quellen

- [Workflow, WF-15](../bericht/11-workflow.md)
- [Externe Quellen 5.3 Punkt 3 (Winkel ohne PC auslesen)](../bericht/12-externe-quellen.md)
- Belege, Kontrollpunkte und Fernsteuerung: `docs/review/2026-11-21/belege/`, `kontrollpunkte/`, `werkzeuge/`
