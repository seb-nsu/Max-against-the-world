# Anleitung für die Prüfer des Reviews vom 23.12.2026

Auftrag von Sebastian (22.12.2026): Welt 4 und das Finale samt Abspann so tief prüfen wie Prolog bis Welt 3 im Review vom 21.11.2026, dazu alle neuen Animationen aus den offenen PRs 148 bis 172, Einbau und Größenverhältnisse der Figuren zueinander und zum Hintergrund, und fehlende Animationen. **Nur prüfen und dokumentieren. Nichts an Code, Grafik, Ton oder Texten ändern.**

Geprüfter Stand: `main` auf Commit `f5429588` (nach PR 143). Die PRs 144 bis 172 sind offen; ihre Zweige liegen lokal als `pr/148` … `pr/172`.

## Regeln für alle Prüfer

- Sprache Deutsch, schlicht. Keine Entschuldigungen, keine Floskeln.
- **Kein Fund ohne Beleg.** Beleg ist ein Bild oder GIF, eine Befehlsfolge mit Antwort des Spiels, oder Datei:Zeile. Bei Text die Zeilen-ID aus `game/lokalisierung/texte.csv`.
- Jeder Fund: Nummer (Vorsatz steht im Auftrag), Priorität (kritisch, wichtig, kosmetisch), Kategorie, Fundstelle (Raum und Datei:Zeile), Beschreibung, Beleg, Vorschlag.
  - kritisch = Spiel nicht beendbar oder Fortschritt verloren. wichtig = fällt jedem Spieler auf oder stört den Ablauf deutlich. kosmetisch = Rest.
- Bekanntes nicht als neu melden. Vor dem Aufschreiben nachsehen in: `docs/offene-punkte.md`, `docs/entscheidungen.md`, `docs/pruefpaket/ergebnisse-2026-12-11/3_alle_funde/ALLE_FUNDE.csv` (790 Funde, Spalten Urteil, Empfehlung, Prio, Aenderung; mit `grep -i` nach Raum, Figur oder Zeilen-ID suchen, nicht ganz lesen). Ist ein als behoben geltender Fund noch da: „weiterhin offen“ mit der alten Nummer.
- Sebastians Entscheidungen, die gelten: Handys sind kein Ziel. Zu lange Zeilen nur mit `//` teilen, nie kürzen. Alles ist auf DE und EN vertont, jede Textänderung kostet neue Aufnahmen: bei Texten nur melden, was falsch ist oder deutlich stört. Pointen und Anspielungen bleiben.
- Aussagen über Spielbarkeit nie aus dem Testmodus oder aus dem Code allein. Was nur gelesen ist, als „nur gelesen“ kennzeichnen.
- Am Ende der Notiz: „Nicht geprüft“ mit allem, was offen blieb. Nichts fertig nennen, was es nicht ist.
- **Git:** nichts committen, nichts auschecken, keinen Zweig wechseln im Hauptklon `/home/user/Max-against-the-world`. Nur Dateien im eigenen Bereich schreiben: `docs/review/2026-12-23/notizen/<kürzel>.md` und `docs/review/2026-12-23/belege/<kürzel>/`. Hilfsskripte nach `docs/review/2026-12-23/werkzeuge/<kürzel>_*.{py,gd}` (Godot-Skripte zum Ausführen nach `game/tests/_<kürzel>_*.gd` kopieren, das Muster `game/tests/_*.gd` ist in `.gitignore`). Nichts lose ins Repo oder nach `/mnt/project-files`.
- Belege klein halten: Bilder als PNG-Ausschnitt, GIF nur wo Bewegung der Beleg ist (Ausschnitt, höchstens etwa 600 kB). Zusammen je Prüfer möglichst unter 8 MB.
- Notiz laufend schreiben (nach jedem Raum oder Block speichern), nicht erst am Schluss. Der Lauf kann abbrechen; was nicht in der Datei steht, ist verloren.
- Keine weiteren Unteragenten starten.

## Spielen mit echten Klicks

`/home/user/werkzeug/fs` bedient die Fernsteuerung (`game/tests/werkzeuge/fernsteuerung.gd`): Spiel ohne Testmodus, echte Maus- und Tastenereignisse, Godot 4.7.2 unter Xvfb. Befehle und ihre Bedeutung: `docs/review/2026-11-21/werkzeuge/liesmich.md` (ganz lesen), dazu `ankunft RAUM`, `bis AUSDRUCK`, `erwarte AUSDRUCK` (`game/tests/klickwege/liesmich.md`).

```bash
mkdir -p /home/user/lauf/<kürzel>-1/staende
cp /home/user/Max-against-the-world/game/tests/klickwege/anfang/*.json /home/user/lauf/<kürzel>-1/staende/
/home/user/werkzeug/fs start /home/user/lauf/<kürzel>-1 tempo=4 frisch     # dauert etwa 20 s
/home/user/werkzeug/fs /home/user/lauf/<kürzel>-1 "stand holen welt3_ende" "warte" "status" "objekte"
/home/user/werkzeug/fs /home/user/lauf/<kürzel>-1 "foto name"               # nach <ordner>/fotos/name.png, dann mit Read ansehen
/home/user/werkzeug/fs stop /home/user/lauf/<kürzel>-1
```

- Der letzte Teil des Ordnernamens ist der Name des Laufs (eigene Spielstände unter `user://r5/<lauf>/`). Jeder Prüfer nimmt eigene Ordner mit seinem Kürzel. Höchstens **ein** Godot je Prüfer gleichzeitig (die Maschine hat 4 Kerne); nicht mehr gebrauchte Läufe sofort mit `fs stop` beenden. Nie `pkill godot` (trifft die anderen Prüfer).
- Startstände: `welt3_ende` (Max im Testbild, Welt 4 beginnt) und `welt4_ende` (Empfang, Goldene Fernbedienung im Inventar, Finale beginnt). Eigene Kontrollpunkte mit `stand sichern NAME` (liegen unter `<ordner>/staende/`, zwischen Läufen kopierbar).
- Die fertigen Klickwege `game/tests/klickwege/welt-4.txt` und `finale.txt` zeigen einen Lösungsweg. Sie sind eine Gegenprobe und eine Hilfe für Koordinaten und Optionsnummern, kein Ersatz für eigenes Probieren: Sie zeigen keine Sackgassen. `fs ORDNER -f datei.txt` spielt eine Befehlsdatei ab (z. B. die ersten Blöcke eines Klickwegs, um schnell an eine Stelle zu kommen).
- **Rätsel nie im Code auslösen.** `lies` nur zum Lesen. `start welt-4` und ähnliche stellen nur einen Anfangszustand her.
- Tempo 4 zum Vorankommen. Alles, was mit Zeit, Bewegung oder Lesbarkeit zu tun hat, in `tempo 1` nachprüfen. Szenenlängen mit `textmodus lesen` und `marke`/`zeit` messen.
- `STEHT` oder `ZEITÜBERSCHREITUNG` ist erst ein Kandidat: `foto`, `status`, dann vom Kontrollpunkt in Tempo 1 nachstellen.
- Speichern und Laden wie ein Spieler: `taste f6` (Schnellspeichern; laut Doku seit 3.12. F6 statt F5, selbst nachprüfen) und `taste f9`, Pausemenü (`taste esc`, `knoepfe`, `knopf "…"`), und der Fall „beenden und neu starten“: `fs stop`, dann `fs start` **ohne** `frisch`, im Hauptmenü `knoepfe` und „Fortsetzen“ oder „Laden“.
- Sprache: im Spiel über die Einstellungen umstellen (Hauptmenü oder Pausemenü, `knoepfe`). Fotos für Schrift mit `foto NAME voll` (1920×1080).
- Filme: `film an NAME 10`, Aktion, `film aus`, dann `python3 /home/user/werkzeug/gif_bauen.py <ordner>/filme/NAME ZIEL.gif --ausschnitt x y w h --skala 2 [--bogen ZIEL.png]`.
- Ton läuft mit `--audio-driver Dummy`: Klang ist nicht hörbar und wird nicht beurteilt. Prüfbar ist nur, ob eine Aufnahme da ist (`game/audio/stimmen/de|en/<ID>.ogg`, Blasen einer Zeile mit Zusatz `_2`, `_3`) und ob der Wortlaut in `docs/audio/vertont.csv` zum heutigen Text passt.

## Wo was steht

- Aufbau der Doku: `docs/00-aufbau.md`. Rätsel: `docs/raetsel/welt-4.md`, `docs/raetsel/finale.md`. Skript: `docs/skript/welt-4.md`, `docs/skript/zwischenspiele-und-finale.md`. Tabellen: `docs/welten/welt-4.yaml`, `finale.yaml`. Layout der Räume: `tools/layout/welt-4.yaml`, `finale.yaml`.
- Code: `game/skripte/welt_4.gd`, `game/skripte/finale.gd`, Räume unter `game/game/rooms/<raum>/`, Daten `game/daten/`, Texte `game/lokalisierung/texte.csv` (Schlüssel;de;en).
- Figurenblätter: `game/grafik/figuren/<figur>.png` mit `game/daten/figuren/<figur>.json` (Zelle `bild`, `spalten`, je Animation `von`, `bilder`, `ms`, `schleife`, `folge`). Standmaße `game/daten/figuren_stand.json`.
- Review vom 21.11.2026 als Maßstab für Aufbau und Tiefe: `docs/review/2026-11-21/bericht.md` und `bericht/` (04-welt-3.md für Spielkapitel, 05-welt-4.md für Welt 4, 06-animationen.md, 08-ki-klang.md).
- Erfahrungen: `docs/lessons-learned.md` (bei Bedarf nach Stichwort durchsuchen).
- Animationen eines PR-Zweigs gegen main: `python3 docs/review/2026-12-23/werkzeuge/anim_vergleich.py` (`liste`, `bogen`, `gif`, `masse`; Hilfe im Kopf der Datei). Die fertige Liste aller geänderten Animationen je PR steht in `docs/review/2026-12-23/notizen/pr-animationen-liste.txt`.

## Ergebnis je Prüfer

Eine Notiz `docs/review/2026-12-23/notizen/<kürzel>.md` mit: was geprüft wurde und wie (Läufe, Stände), Tabelle der Funde, „Gut gelöst“, „Nicht geprüft“. Die Rückmeldung an die leitende Sitzung nennt nur: Pfad der Notiz, Zahl der Funde je Priorität, die kritischen und wichtigen Funde in je einem Satz, und was nicht geprüft ist.
