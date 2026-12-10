# Sprechanweisungen je Zeile

Eine CSV-Datei je Abschnitt (`P0.csv`, `W1.csv` … `FI.csv`, `SYS.csv`) mit den Spalten
`ID,Betonung,Versuche,Betont,Sprechtext,Filter,Betont EN,Sprechtext EN`. `tools/vertonung.py` liest sie beim Erzeugen; die Prüfung meldet IDs,
die es im Skript nicht mehr gibt.

- **ID:** Zeilen-ID aus dem Skript (gilt für alle Blasen einer Kaskade) oder der Dateiname einer
  einzelnen Blase mit `_2`, `_3`. Steht beides da, gilt der Eintrag der Blase; leere Felder kommen
  aus dem Eintrag der Zeilen-ID.
- **Betonung:** kurze englische Anweisungen mit Komma, so wie man sie einem Sprecher sagt:
  `bored, sighs`, `whispering`, `triumphant, fast`, `deadpan`, `cracks up at the end`. Englisch,
  weil die Modelle damit am verlässlichsten arbeiten (Prompt-Regel in `04-audio.md`). Leer heißt:
  neutral, auch wenn die Regie-Spalte etwas sagt.
  Ein `!` am Anfang lässt den Grundton der Figur weg (`!sixteen, quiet, sincere`): für ernste
  Schlüsselzeilen, bei denen der Grundton nicht passt. Die Anweisung muss dann das Alter und den
  Klang selbst nennen. Keine deutschen Arbeitsnotizen in diese Spalte schreiben, sie gehen wörtlich
  an die Sprach-KI; Meta-Wörter wie „punchline“ oder „joke“ und Sichtbares („eye-roll“,
  „tail-flick“) vermeiden, sie sind nicht hörbar.
- **Versuche:** wie viele Fassungen erzeugt werden (leer = Standard 1). Pointen bekommen 3, damit
  auf der Hörseite gewählt werden kann.
- **Betont:** optional ein Wort oder eine Wortgruppe aus der Zeile, auf der die Pointe liegt.
  Bei Fish (Drama 3) wird es als `<emphasis>…</emphasis>` gesendet, bei anderen Anbietern
  ignoriert. Sparsam setzen, höchstens eins je Zeile. Es zählt nur das ganze Wort, nie ein Teil
  eines längeren Wortes („Ei“ trifft nicht „Einzige“). Steht das Wort mehrmals im Satz, gilt das
  erste; `Wort#2` wählt das zweite. Das Wort muss so im Sprechtext stehen (also „neunzehnhundert…“
  statt „1977“). Die Prüfung meldet Wörter, die fehlen, und weist auf Mehrfachtreffer ohne `#N` hin.
- **Sprechtext:** optional, was gesprochen wird, wenn es vom Bildschirmtext abweicht: Zahlen und
  Kürzel ausgeschrieben („Kanal neunhundertneunundneunzig“, „Doktor Werbepause“, „Doppel-A“),
  Großbuchstaben als normale Schreibung (die Lautstärke steht in der Betonung, das Wort in Betont),
  buchstabierte Lichterketten-Sätze als langsam getippte Wörter. `-` heißt: nicht vertonen (reine
  „…“-Zeilen als Pause, Lieder kommen aus dem Lied, Fauchen als Geräusch). Auf der Zeilen-ID einer
  Kaskade mit ` // ` je Blase; ohne `//` gilt er nur für die erste Blase. Die Prüfsumme für „veraltet“
  rechnet mit dem Sprechtext.
- **Betont EN, Sprechtext EN:** dasselbe für die englische Fassung (`vertonung.py --sprache en`).
  Betonung, Versuche und Filter gelten für beide Sprachen. Englische Zahlen ausgeschrieben
  („channel nine-nine-nine“, „nineteen seventy-seven“, „Model oh-eight-fifteen“, „double A“),
  Großbuchstaben als normale Schreibung, Namen wie „Syracuse“ groß. Ein leerer Sprechtext EN
  übernimmt ein `-` aus der deutschen Spalte (Lieder und Geräusche bleiben in beiden Sprachen stumm).
- **Filter:** optional, mit Komma: `dumpf` (durch Decke oder Tür), `funk`, `hall`, `schacht`,
  `blech`, `trichter`, `rauschen`, `tonhoehe`, `tempo`. Kommt zu den Filtern der Figur dazu.

**Grundton und Format für Fish (Drama 3):** Der Grundton einer Figur steht in der Stimmentabelle
in `04-audio.md` (Spalte Grundton) und gilt für jede ihrer Zeilen, damit die Figur im ganzen Spiel
gleich klingt. Die Zeile geht dann als `[Grundton, Betonung] Text` an Drama 3; die Klammer ist
eine freie englische Regieanweisung und gilt bis zur nächsten Klammer. Beispiel:
`[dry, deadpan, lazy teen, deadpan, sighing] Und ich hab einen Balken. Wir leiden <emphasis>beide</emphasis>.`
Die Betonung beachtet die Gesprächslage (Zeilen davor und danach), nicht nur die Zeile selbst.

Zeilen ohne Eintrag bekommen eine Anweisung aus der Regie-Spalte, wenn dort ein bekanntes Wort
steht (flüstert, ruft, seufzt, lacht …, Liste `REGIE_TON` im Werkzeug).

Die Anweisungen entstehen je Abschnitt erst, wenn dessen Review abgeschlossen ist. Ändert sich
eine Zeile danach, meldet `python3 tools/vertonung.py` die Aufnahme als veraltet.
