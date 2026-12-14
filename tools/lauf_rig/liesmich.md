# Lauf-Rig und Bein-Prüfung

Seit 2. Dezember 2026 (AP-00, Review 21.11., WF-15) im Repo. Vorher lagen die Skripte nur auf Sebastians PC unter `E:\Claude\Spiele-Basis\assets\max\quelle\3d\skripte` (Lauf-Rig in sieben Fassungen). Gültig ist laut `bein_rig_anleitung.md` vom 15.11. die **Fassung 2** (`bein_rig2.py`). Sie ist hier mit den Erweiterungen der sieben Figuren-Kopien (`bein_rig2_<id>.py`) zu einem Skript zusammengeführt. Die Erweiterungen sind Schalter in der Konfiguration.

| Datei | Zweck |
| --- | --- |
| `bein_rig.py` | baut aus Stand-Sprite und Clip-Winkeln einen Gang (8 Bilder), schreibt Streifen, GIF, Kontaktbogen und `pruefung.txt` |
| `beine_pruefen.py` | Pflichtprüfung auf einem **fertigen Sheet im Spiel** (zwei Beine, keine Löcher, keine Streupixel, Fußlinie); `--beine 4` für Vierbeiner |
| `alle_bauen.py` | alle Gänge neu bauen und mit dem Spiel-Sheet vergleichen (ersetzt `alle_v2.sh`) |
| `seitengang.py` | Seitengang nach fester Fußbahn (Bewegungsvorlage aus einem KI-GIF): IK-Knie, Hose aus dem Querprofil, Stand-Schuh per RotSprite, beliebig viele Bilder; seit 14.12. für Max und Opa (`figuren/<fid>/seitengang.json`; Opa mit eigenem Pantoffel-Muster, runden Hosenbeinen, ausgestelltem Saum und mitschwingender Hand) |
| `winkel_aus_clip.py` | Blender-Skript: Bein- und Armwinkel aus einem Meshy-GLB in eine Winkeldatei (`clips/`) |
| `clips/*.json` | Winkeldateien der vorhandenen Clips (kosten nichts, auf jedes Sprite anwendbar) |
| `figuren/<id>/` | `konfig.json` und Stand-Sprite je Figur (Stand vom 15.11.) |

## Aufrufe

```
python3 tools/lauf_rig/bein_rig.py tools/lauf_rig/figuren/max/konfig.json gehen2
python3 tools/lauf_rig/beine_pruefen.py max walk
python3 tools/lauf_rig/beine_pruefen.py --alle
python3 tools/lauf_rig/alle_bauen.py
blender -b --python tools/lauf_rig/winkel_aus_clip.py -- figur.glb <aktion> 1 tools/lauf_rig/clips/<name>.json
```

Braucht `numpy`, `pillow`, `scipy` (`pip install scipy`). Blender nur für neue Winkeldateien.

## Stand der Vorführung (2.12.2026)

`alle_bauen.py` baut in der Cloud alle 19 Gänge pixelgleich zu den Ergebnissen auf dem PC. 16 davon stehen pixelgleich im Spiel: Max (Gang und barfuß), Opa, Humbert, Rotkäppchen, Alwin, Schmied, Stabmacher, Goblin 1 und 2, Grimmzahn, Gollo, Waldemar, Fährmann, Hermes (Joggen), Archimedes (Heureka). Zeldina, Maklerin und Moderwort sind im Spiel eine spätere Fassung, deren Konfiguration nicht im Skript-Ordner lag.

## Neuer Gang, Schritt für Schritt

Die ausführliche Anleitung mit Fehlerbildern steht in `docs/lessons-learned.md` (Abschnitt 1, „Der Weg für einen Lauf“). Kurz:

1. Stand-Sprite aus dem Spiel-Sheet (erstes Bild von `idle`) nach `figuren/<id>/stand.png`.
2. Winkeldatei wählen: vorhandene aus `clips/` (normaler Gang `max_gang`, schwer `humbert_gang`, Frauengang `walking_woman`, Opa `opa_gang`, `walking_2_inplace`) oder neuen Meshy-Clip (3 Credits) mit `winkel_aus_clip.py` auslesen.
3. `konfig.json` aus einer ähnlichen Figur kopieren und Hüfte, Teile und Farben anpassen.
4. `bein_rig.py` laufen lassen; `pruefung.txt` muss in jedem Bild „sichtbare Beine 2“ zeigen, Fußwechsel „symmetrisch“, Schnittkante nicht „ZU LANG“.
5. Nach dem Einbau `beine_pruefen.py <id> walk` auf dem Spiel-Sheet.

## Grenzen der Sheet-Prüfung

`beine_pruefen.py --alle` meldet am 2.12. zwölf Befunde. Echte Fehler sind darunter: Minka und die Ziegen haben ein fünftes Beinstück (R5-AN-07, AP-06), Huhn, Schwan und Pixel haben Streupixel. Die Fußlinie springt bei `losrennen`, `joggen` und Toadi; bei Läufen mit Flugphase ist das richtig, die Prüfung nimmt Namen mit `rennen`, `joggen`, `sprint` und `springen` aus. Bei Robe, Mantel oder Rock sind die Beine selten getrennt zu sehen; dann kommt nur ein Hinweis.
