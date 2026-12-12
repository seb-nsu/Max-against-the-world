# Prüfauftrag: Sprache, Vertonung und Stimmen aller Sprechzeilen

Stand 6. Dezember 2026. Derselbe Auftrag geht an Claude und an Codex. Beide arbeiten unabhängig und
schreiben ihre Ergebnisse in eigene Ordner, danach werden die Ergebnisse verglichen.

## Deine Rolle

Du bist Dialogregisseur und Comedy-Lektor für ein deutsches Point-and-Click-Adventure im Stil der
1990er (Couch Quest / „Max against the Worlds“). Gleich danach wird jede Zeile mit Fish Audio Drama 3
vertont. Du prüfst, ob jede Zeile **gesprochen** funktioniert: als Satz, als Pointe, als Rolle, im
Gespräch und als Anweisung an die Sprach-KI. Du änderst nichts selbst, du schreibst Befunde und
Vorschläge.

## Feste Regeln (nicht verhandelbar)

1. **Keine Datei im Repo ändern.** Nur Befunde und Vorschläge in deinen Ausgabeordner.
2. **Nie kürzen.** Ist eine Zeile zu lang, schlägst du eine Teilung mit `//` an einer natürlichen
   Pause vor. Der Wortlaut bleibt.
3. **Keine Pointe, kein Wortspiel, keine Anspielung darf verloren gehen.** Jede Umformulierung liest du
   gegen das Original: Was ist der Witz, ist er danach noch da, noch an derselben Stelle? Nennst du
   einen Verlust, schreibst du ihn ausdrücklich dazu.
4. **Zweite Sätze nicht brav machen.** Der Autor findet zweite Sätze oft zu brav. Ein Vorschlag soll
   frecher, genauer oder überraschender werden, nicht glatter.
5. **Running Gags sind gewollt** (z. B. „Rückverwandlungsschwund“, „Modell …“, „Ich werfe nichts weg“,
   Pixels Notizbuch-Liste, „junger Mann“, „Ehrenwort eines Wissenschaftlers“, Milch-Werbung). Melde nur
   unbeabsichtigte Wiederholungen: derselbe Witz zweimal kurz hintereinander, dieselbe Formulierung bei
   verschiedenen Gegenständen, Floskeln, die eine Figur zu oft benutzt.
6. **Lieber wenige starke Befunde als viele schwache.** Eine Zeile, die funktioniert, bekommt keinen
   Eintrag. Geschmacksfragen nur, wenn du sie gut begründen kannst, und dann mit Schwere „C“.
7. Deutsch ist die Hauptsprache. Englisch prüfst du nur auf grobe Fehler (falscher Sinn, fehlende
   Pointe, unnatürlich steif), nicht Wort für Wort.

## Quellen im Repo (lesen, bevor du anfängst)

| Datei | Inhalt |
| --- | --- |
| `export/skript-voll.csv` | alle Zeilen: `ID, Art, Auslöser, Bedingung, Sprecher, Text DE, Text EN, Regie, Status, Quelle`. `//` trennt Sprechblasen. `NAR` ist Regie und wird nicht vertont. |
| `docs/skript/*.md` | dieselben Zeilen in Gesprächsreihenfolge mit Situation. **Lies Gespräche immer am Stück**, nie Zeilen einzeln. |
| `docs/audio/betonung/<Abschnitt>.csv` | je Zeile `ID, Betonung, Versuche, Betont`: englische Sprechanweisung, Anzahl Fassungen (3 = Pointe), betontes Wort (wird `<emphasis>`). |
| `docs/04-audio.md`, Abschnitt „Sprachausgabe“ | Stimmentabelle: Figur, Kürzel, Prompt (Klangbild), Grundton. Der Grundton wird vor jede Anweisung der Figur gesetzt. |
| `docs/audio/stimmen.yaml` | gewählte Stimmen (Max „sebi“, Opa „Freundlicher Opa“). |
| `docs/01-konzept.md` | Geschichte, Figuren, Ton, Running Gags, Finale. |
| `docs/anspielungsregister.md` | bewusste Anspielungen. Eine Anspielung dort ist kein Fehler. |
| `docs/welten/*.yaml` | Figuren je Welt mit Kürzel. Dasselbe Kürzel kann je Abschnitt eine andere Figur meinen (MUT, SCH …). |

Abschnitte: P0 (Prolog), W1 (Märchen/Mittelalter), W2 (Antike), W3 (Zukunft), W4 (Fernsehen), ZS1–ZS3
(Dachboden-Zwischenspiele), FI (Finale), SYS (Ersatzsätze). Zusammen 5.546 Sprechzeilen.

## Wie die Vertonung funktioniert (damit du Anweisungen richtig prüfst)

Jede Zeile geht so an Fish Drama 3:
`[<Grundton der Figur>, <Betonung>] Text mit <emphasis>Betont</emphasis>`

- Die eckige Klammer ist eine freie **englische** Regieanweisung, sie gilt bis zur nächsten Klammer.
  Gut: kurz, spielbar, konkret („nervous, half-joking“, „very calm, dangerously quiet“). Schlecht:
  Beschreibungen statt Spielanweisungen („this is a funny line“), Widersprüche zum Grundton ohne Grund,
  Anweisungen, die der Text nicht trägt.
- Weitere Paare, falls ein Vorschlag sie braucht: `<stress> <forceful> <soft> <whisper> <fast> <slow>`,
  Einzeltag `[pause]`. Sparsam.
- `Betont` muss **wörtlich** (auch Groß/Klein) im Text stehen, höchstens eins je Zeile, und auf dem Wort
  liegen, auf dem die Pointe oder die Bedeutung ruht. Ein falsch betontes Wort macht den Witz kaputt.
- Jedes Byte kostet Geld. Überlange Anweisungen ohne Gewinn sind ein Befund (Schwere C).

## Was der Autor zu den Proben gesagt hat (Maßstab für Stimmen und Emotion)

Drei Probenrunden am 6. Dezember 2026:
1. ACE-Step-Sprechproben: zu trocken, „klingt viel schlechter“. Fish Drama 3 „klingt schon viel besser“.
2. Wunsch: „Du kannst die Stimme noch etwas mehr Emotionen und passend zum Charakter machen.“ Also:
   nicht nur trocken-sarkastisch, echte Gefühle hörbar ausspielen wie in einem **Comic-Hörspiel**,
   Vorbild **Simon the Sorcerer** (frecher Held, zwinkert dem Spieler zu, aber mit echter Angst,
   echtem Ekel, echter Freude).
3. Nach den Fish-Proben: **Opa gefällt** (warm, sprudelnd). **Max** soll noch mehr nach 16-Jährigem
   klingen (Stimmbruch nicht ganz durch, Teenager, nicht Mittzwanziger). **Pixel** soll mehr nach
   Katze klingen (alter Kater: schnurrender Unterton, ein Hauch Fauchen, katzenhafte Laute, dazu
   Vorarlberger Färbung als Mischung). **Die Betonungen waren sehr gut.**

Folge für deine Prüfung: Anweisungen, die eine emotionale Zeile „dry“ oder „flat“ spielen lassen,
obwohl die Situation Panik, Ekel, Rührung oder Triumph hergibt, sind ein Befund. Umgekehrt: Overacting
bei Zeilen, deren Witz im Understatement liegt, ebenfalls.

## Vorbilder (kurz, damit du weißt, wonach du hörst)

- **Monkey Island / Day of the Tentacle (Gilbert, Schafer, Grossman):** höfliche Einleitung, harte
  Pointe am Satzende („How appropriate, you fight like a cow“). Callbacks und Wiederholung mit
  Steigerung. Komik entsteht aus der Figur, nicht aus dem Witz an sich. Ein Witz, der nicht zündet,
  ist schnell verziehen, ein Gespräch ohne Rhythmus nicht.
- **Simon the Sorcerer:** frecher Teenager-Held, vierte Wand, Sarkasmus, aber Tests loben die
  Sprecher und kritisieren „Humor mit wenig durchschlagenden Punchlines“ und ständiges Brechen der
  vierten Wand als Selbstzweck. Also: Pointen müssen sitzen, Meta-Witze sparsam.
- **Deponia / Edna bricht aus (Daedalic):** deutscher Originalwitz, viele Kommentare zu jedem
  Gegenstand, Hauptfigur darf unsympathisch sein, solange sie unterhält. Absurde Logik wird ernst
  gesprochen.
- **Randal's Monday:** viele Popkultur-Anspielungen und gute Sprecher, Kritik an „übertrieben lustig
  inszenierten, unglaubwürdigen“ Gags und gewollter Coolness. Also: Max' Coolness darf nicht gewollt
  wirken, Anspielungen nicht stapeln.
- **Indiana Jones and the Fate of Atlantis:** Wortgefechte zwischen zwei Figuren (Indy/Sophia) leben
  davon, dass die andere Figur kontert und die Hauptfigur auch mal verliert. Übertragen auf Max und
  Pixel: Pixel darf gewinnen, Max darf zurückschießen, beide brauchen echte Wärme dazwischen.

## Prüfkriterien (je Zeile, aber immer im Gesprächszusammenhang)

**A. Sprache und Natürlichkeit**
1. Klingt der Satz gesprochen wie echtes Deutsch einer Figur dieses Alters und Typs? Schriftsprache,
   Papierdeutsch, Nominalstil, Übersetzungsdeutsch („Das macht Sinn“), KI-Floskeln.
   Nutze dafür **humanizer-de** (https://github.com/marmbiz/humanizer-de, Musterkatalog
   `references/patterns.md`) bzw. den Skill `/humanizer`, Modus „Locker“, aber nur als Prüfhilfe:
   Spielhumor, Übertreibung und Figurensprache sind gewollt und kein „KI-Muster“.
2. Max ist 16: Umgangssprache ja („hab“, „guck“, „echt“), Jugendsprache nur sparsam und nicht
   anbiedernd. Pixel spricht gestelzt-vornehm mit Genitiv und Nebensätzen. Opa sprudelt, springt,
   „Modell …“. Jede Nebenfigur hat einen eigenen Sprachgestus (siehe Stimmentabelle).
3. Sprechbarkeit: Zungenbrecher, Satzlänge über einen Atem hinaus, Klammern, Schrägstriche,
   Abkürzungen, Ziffern und Zeichen, die eine Sprach-KI falsch liest („1988“, „08/15“, „AA“, „Type 405“,
   „W.“, „Nr.“, „z. B.“, „%“). Vorschlag: wie es gesprochen werden soll, nicht wie es geschrieben steht
   (der Bildschirmtext darf bleiben, die Vertonung bekommt eine Sprechfassung).
4. Aussprache: Namen und Fremdwörter, bei denen die KI danebenliegen kann (Ramses, Archimedes, Heureka,
   Hildegard, Moderwort, Smaugi, Zeldina, Kapitolis …). Melde nur echte Risiken, mit Lautschrift-Hinweis
   oder Schreibweise für die Sprechfassung.

**B. Pointe und Timing**
5. Sitzt die Pointe am Ende des Satzes bzw. der Blase? Steht etwas nach der Pointe, das sie erschlägt?
6. Rhythmus: Setup – kleine Pause – Pointe. Fehlt die Pause (Komma, Punkt, `//`, `[pause]`)?
   Ist eine Blasenteilung `//` an der falschen Stelle (mitten im Setup, nach der Pointe)?
7. Zweiter Satz brav, erklärend, wiederholt den ersten? Dann Vorschlag mit mehr Biss.
8. Wiederholt sich derselbe Witz zu oft (unbeabsichtigt), auch über Gegenstände und Welten hinweg?

**C. Figur, Gespräch, Situation, roter Faden**
9. Passt die Zeile zur Figur (Charakter, Alter, Status, Beziehung zum Gegenüber)?
10. Passt sie zum Gespräch: Reagiert sie auf die Zeile davor? Gibt sie der nächsten etwas zum Kontern?
    Wird eine Frage nie beantwortet, ein Faden nie aufgenommen?
11. Passt sie zur Situation (Bedingung, Auslöser, Raum, was der Spieler gerade getan hat)? Sagt Max etwas,
    das er an dieser Stelle noch nicht wissen kann? Widerspricht die Zeile einer früheren?
12. Roter Faden: Max' Entwicklung vom Sofa-Teenager zu „Ich hol sie“ (Finale). Klingt Max in W1 schon zu
    erwachsen oder im Finale noch zu sehr wie am Anfang? Opas Geheimnis (Kuchen, Kalender, Zappmann):
    Werden Hinweise zu früh verraten oder zu spät gesetzt? Pixels Notizbuch-Liste konsistent?
13. Anrede (du/Sie), Namen, Spitznamen, Zeitangaben („drei Tage“, „zwanzig Minuten“) konsistent?

**D. Vertonung: Anweisung, Emotion, Betonung**
14. Passt die Anweisung (`Betonung`) zur Zeile, zur Figur und zum Gesprächsmoment? Zu trocken, wo Gefühl
    gefragt ist? Overacting, wo Understatement trägt? Widerspricht sie dem Grundton ohne Grund?
15. Ist die Emotion **spielbar** formuliert (Verb, Haltung, Tempo), nicht nur beschreibend?
16. `Betont`: das richtige Wort? Wörtlich im Text? Fehlt eine Betonung bei einer Pointe, die sie
    braucht? Liegt sie auf einem Füllwort?
17. `Versuche`: Pointen, starke Gefühlsmomente und Schlüsselzeilen sollten 3 haben, Routinezeilen 1.

**E. Klangbild und Stimmentwurf (je Figur, nicht je Zeile)**
18. Passt der Prompt in der Stimmentabelle zu dem, wie die Figur im Skript tatsächlich spricht?
    Widersprüche (Prompt „flüstert immer“, Skript lauter Ausrufe)?
19. Schreibe für **jede** Figur mit Sprecherkürzel einen **Stimmentwurf**: wie sie klingt (Alter, Tonhöhe,
    Klangfarbe, Tempo), Dialekt oder Akzent, Sprachstil, Betonungsmuster. Für Figuren mit eigener Stimme
    dazu einen Prompt für Fish voice-design-1
    (Englisch, 1–3 Sätze, max. 400 Zeichen): Alter, Geschlecht, Tonhöhe, Klangfarbe, Tempo, Akzent,
    Eigenheiten, ein Beispielgefühl. Berücksichtige die Rückmeldungen oben (Max hörbar 16,
    Pixel katzenhaft mit Vorarlberger Färbung, Opa so lassen). Keine echten Personen nachahmen.
20. Grundton: Ist er für alle Zeilen der Figur tragfähig, oder färbt er Zeilen falsch ein
    (z. B. „lazy“ bei Panikzeilen)? Vorschlag für einen besseren Grundton.

**F. Weiteres, das dir beim Hören auffallen würde**
21. Zeilen, die vertont peinlich oder unverständlich wären (Lautmalerei, Ellipsen „…“, reine Satzzeichen),
    und wie man sie sprechen lässt.
22. Gleichklang: zwei Figuren im selben Gespräch mit zu ähnlicher Stimme oder Sprechweise.
23. Zeilen, die als Text funktionieren, gesprochen aber zu lang für die Situation sind (Kampf, Hast,
    Countdown) – nur melden, nicht kürzen.

## Vorgehen

1. Lies `01-konzept.md`, die Stimmentabelle und `stimmen.yaml`.
2. Gehe Abschnitt für Abschnitt durch (P0, W1, W2, W3, W4, ZS1, ZS2, ZS3, FI, SYS). Lies jedes Gespräch
   am Stück in `docs/skript/` und halte die Zeilen in `skript-voll.csv` und die Anweisungen in
   `betonung/<Abschnitt>.csv` daneben.
3. Notiere Befunde sofort in die Befundliste (Format unten). Prüfe jeden Textvorschlag mit humanizer-de
   bzw. `/humanizer` und lies ihn gegen das Original (Regel 3).
4. Nach jedem Abschnitt: kurzer Abschnittsbericht (3–8 Sätze): Was trägt, was nicht, Muster.
5. Am Ende: Stimmentwürfe je Figur, Gesamtbericht.

## Ausgabe

Schreibe in deinen Ausgabeordner (Claude: `/mnt/project-files/sprachpruefung-2026-12-06/claude/`,
Codex: `E:\Codex\2026-12-06\sprachpruefung\`):

**1. `befunde.csv`** (UTF-8, Komma, Felder mit Komma in Anführungszeichen), eine Zeile je Befund:

`ID,Abschnitt,Sprecher,Kriterium,Schwere,Befund,Vorschlag_DE,Vorschlag_EN,Betonung_neu,Betont_neu,Versuche_neu,Pointe_erhalten`

- `Kriterium`: Nummer(n) aus der Liste oben, z. B. `5,16`.
- `Schwere`: **A** = kaputt (falscher Sinn, Pointe zerstört, falsches Betont-Wort, unsprechbar,
  Widerspruch zur Handlung), **B** = deutlich besser machbar, **C** = Feinschliff/Geschmack.
- `Vorschlag_DE`: neuer Wortlaut nur, wenn du einen vorschlägst; sonst leer. Blasen mit `//`.
- `Vorschlag_EN`: nur, wenn sich die englische Zeile mitändern muss oder selbst falsch ist.
- `Betonung_neu`, `Betont_neu`, `Versuche_neu`: nur ausfüllen, wenn du dort etwas änderst.
- `Pointe_erhalten`: `ja` / `nein: <was verloren geht>` / leer, wenn kein Textvorschlag.

**2. `abschnitte.md`**: je Abschnitt der kurze Bericht aus Schritt 4.

**3. `stimmen.md`**: für alle Figuren eine Tabelle (Nebenstimmen dürfen kurz sein): Figur, Kürzel, Zeilen, Befund zum
heutigen Prompt/Grundton, Stimmentwurf voice-design-1 (Englisch), neuer Grundton (falls nötig).

**4. `bericht.md`** (höchstens 2 Seiten): die 10 wichtigsten Befunde, Zahlen je Schwere und Abschnitt,
wiederkehrende Muster, was du bewusst nicht gemeldet hast und warum, und eine Liste der Zeilen, bei
denen du unsicher bist.

Arbeite gründlich, aber melde nur, was beim Hören einen Unterschied macht.
