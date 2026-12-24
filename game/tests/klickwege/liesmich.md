# Klickwege: der Klick-Durchspieltest (AP-24)

Hier liegen die Befehlsdateien, mit denen `tools/klick_durchspiel.py` das Spiel **ohne Testmodus** mit echten
Maus- und Tastenereignissen spielt. Jeder Klick ist ein Mausereignis an einer Bildstelle (Stufe 3 aus
`docs/lessons-learned.md`, „Testen und Durchspielen“); nichts wird im Code ausgelöst.

| Datei | Weg | Anfang | Ende |
| --- | --- | --- | --- |
| `prolog.txt` | erster Programmstart, „Neues Spiel“, Prolog | – | `prolog_ende` (Dorfplatz) |
| `welt-1.txt` | Welt 1 und Zwischenspiel 1 | `prolog_ende` | `welt1_ende` (Nil-Delta) |
| `welt-2.txt` | Welt 2 und Zwischenspiel 2 | `welt1_ende` | `welt2_ende` (Unterstadt) |
| `welt-3.txt` | Welt 3 und Zwischenspiel 3 | `welt2_ende` | `welt3_ende` (Dachboden, Zwischenspiel 3 gepackt) |
| `welt-4.txt` | Welt 4 (alle 13 Rätsel; Tanz-Minispiel über Flimmers Angebot ersetzt) | `welt3_ende` | `welt4_ende` (Zappmanns Studio, Goldene Fernbedienung im Inventar) |
| `finale.txt` | Finale: Übergabe, Hilferuf, Schritte 0 bis D (mit Kochlöffel, ohne Modell 08/15), Wohnzimmer, Abspann | `welt4_ende` | Abspann (`FI_ENDE_GESEHEN`), ohne eigenen Endstand |
| `funde/*.txt` | gezielt nachgestellte Funde (Hand, Waldemar, Kühlung und Stadtstraße, R8 über Sonnenbrille und über das zweite Gespräch, Speichern mitten in Auswahl und Szene im Finale) | Kontrollpunkte der Abschnitte | – |
| `anfang/*.json` | feste Anfangsstände je Abschnitt, auf dem Klickweg erzeugt (WF-19) | | |

## Ankunft und Bedingung abwarten

`ankunft RAUM` wartet, bis das Spiel im Raum ist (höchstens 90 Spielsekunden), und lässt Ankunftsszenen ablaufen. Es ersetzt `warte` nach Raumwechseln mit Überblendung (Welt 4, Finale). `bis AUSDRUCK` wartet, bis der Ausdruck wahr ist, und meldet sonst einen Fehler. Werte lesen mit `Z.wert("NAME", 0)`, Schalter mit `Z.ist("NAME")`. Gegenstände, die aus der Leiste geblättert sind, findet `klick inv:id` selbst.

## Aufruf

```
python3 tools/klick_durchspiel.py                    # Prolog bis Welt 3, je Abschnitt ein eigener Godot-Prozess
python3 tools/klick_durchspiel.py --proben           # dazu an jedem Kontrollpunkt: älteren Stand laden, Weg wiederholen
python3 tools/klick_durchspiel.py welt-2             # ein Abschnitt (Anfang aus einem früheren Lauf oder anfang/)
python3 tools/klick_durchspiel.py funde/hand         # einen Fund nachstellen
python3 tools/klick_durchspiel.py --anfang-sichern   # Endstände nach anfang/ legen (nach Änderungen am Weg)
xvfb-run -a python3 tools/klick_durchspiel.py funde/w3-kuehlung-stadtstrasse --bild   # mit Fotos (Linux)
```

Unter Linux läuft es ohne Bildschirm (`--headless`, Fotos werden übersprungen), unter Windows mit Fenster
außerhalb des Bildschirms. Godot über `GODOT_BIN` oder den PATH. Ergebnis im Ordner `<temp>/cq-klicktest/`:
je Abschnitt `verlauf.txt` (jede Antwort des Spiels) und `godot.log`. Laufzeiten in der Cloud bei Tempo 4
(05.12.2026): Prolog gut 1 Minute, Welt 1 etwa 7, Welt 2 etwa 9, Welt 3 etwa 5; mit `--proben` 2, 14, 16 und
12 Minuten, die ganze Kette mit Proben 44 Minuten. Begleiter, die nach dem Laden an ihren Platz neben Max springen,
meldet die Probe als `HINWEIS` (bekannt: Zeldina nach R9, `docs/offene-punkte.md` W3-17).

## Was geprüft wird

- Jeder Befehl muss gehen: `FEHLER` (Objekt nicht anklickbar, verdeckt, außerhalb des Bildes, Option fehlt),
  `STEHT` (20 Spielsekunden ohne Fortschritt) und `ZEITÜBERSCHREITUNG` brechen den Lauf ab.
- `erwarte AUSDRUCK` prüft einen Wert (wie `lies`, Namen S, Z, E, R, C, I, D, G, B, H, T).
- Jeder Abschnitt beginnt in einem frischen Prozess mit dem Laden des Endstands des vorigen (Probe 1:
  speichern, neu starten, laden).
- `--proben`: Nach jedem Kontrollpunkt wird der vorige in laufender Sitzung geladen, mit seinem Abbild
  verglichen (Raum, Schalter, Werte, Inventar, sichtbare Objekte, Figurenplätze auf 24 px) und der Weg bis
  hierher noch einmal gespielt; danach muss das Abbild wieder stimmen (Probe 2: älteren Stand laden, mit
  einer Aktion dazwischen).

## Befehlsdatei pflegen

Befehle wie in `docs/review/2026-11-21/werkzeuge/liesmich.md` (Fernsteuerung), dazu `erwarte` und
`datei NAME` (fügt einen anderen Klickweg ein). Bricht ein Lauf nach einer Spieländerung ab, zuerst prüfen,
ob das Spiel falsch ist (dann ist es ein Fund) oder nur der Weg (Objekt verschoben, Option umbenannt).
Kontrollpunkt-Namen (`stand sichern NAME`) nicht ändern, die Endnamen braucht der nächste Abschnitt.
Funde im Weg als Kommentar `# FUND:` markieren.

Die Engine ist `game/tests/werkzeuge/fernsteuerung.gd` (aus dem Review vom 21.11. übernommen und um den
Stapelbetrieb ergänzt). Sie bedient auch die Steuerungshilfe nach „Neues Spiel“ und blättert die
Inventarleiste mit echten Klicks auf die Pfeile.

Seit PR #71 öffnet die Fähre die Flusskarte als eigenen Bildschirm: Ziele und „Doch nicht“ mit
`knopf "…"` wählen, nicht mit `option`. Der Klick-Durchspieltest läuft nachts in GitHub Actions
(`.github/workflows/durchspielen.yml`, je Abschnitt ein Job); so fällt so eine Änderung am nächsten Tag auf.
