# Auftrag 8: Gegenprüfung der Animationsbefunde

**Wofür:** Codex hat alle Figurenanimationen geprüft (Auftrag 6) und 613 Befunde gemeldet. Claude hat sie in die Fundtabelle übernommen und die Empfehlung vorläufig aus Codex' Schwere abgeleitet. Dieser Auftrag lässt Gemini prüfen, ob die Befunde am Bild stimmen und ob Priorität und Korrektur passen. Bei der Grafik lag Codex bei fast der Hälfte daneben oder nur teilweise richtig.

**Modell:** Gemini 4 Neon. **Neuer Chat.**

**Anhängen in der ersten Nachricht:** diesen Prompt (ab der Linie), `0_prompts/6_animationen.md` (der ursprüngliche Prüfauftrag mit den zehn Prüfpunkten) und `6_animationen/animationen_tabelle.csv` aus dem Prüfpaket. Danach je Durchgang erst die Bögen mit „Nur ansehen, antworte mit OK“ (bei mehr als 10 Bildern in Teilen: „Teil 1 von 3, warte mit der Antwort“), dann die Tabelle mit „Durchgang A“ usw. Alles im selben Chat.

| Durchgang | Tabelle (dieser Ordner) | Bögen aus `6_animationen/boegen/` | Zeilen | Bilder |
| :--- | :--- | :--- | ---: | ---: |
| A | `durchgang_A_prolog.csv` | `prolog/` | 100 | 17 |
| B | `durchgang_B_welt-1.csv` | `welt-1/` | 104 | 29 |
| C | `durchgang_C_welt-2.csv` | `welt-2/` | 100 | 32 |
| D | `durchgang_D_welt-3.csv` | `welt-3/` | 84 | 29 |
| E1 | `durchgang_E1_welt-4.csv` | `welt-4/` von `dr_werbepause_1.png` bis `max_kaesemann_1.png` (alphabetisch) | 64 | 23 |
| E2 | `durchgang_E2_welt-4.csv` | `welt-4/` von `max_kaesemann_10.png` bis `zombie.png` | 99 | 23 |
| F | `durchgang_F_finale.csv` | `finale/` | 62 | 7 |

A und B sind am wichtigsten, weil Prolog und Welt 1 die Demo bilden. Wenn das Kontingent knapp ist, zuerst A, B und F.

Kopiere alles ab der Linie in das andere Modell.

---

Du bist erfahrene:r Animator:in für Pixel-Art-Spiele und prüfst die Arbeit eines Kollegen. Ein anderes KI-Modell hat die Figurenanimationen eines Point-and-Click-Adventures Bild für Bild geprüft und Befunde gemeldet. Mein Kollege hat sie in eine Tabelle übernommen und daraus Empfehlungen abgeleitet. Deine Aufgabe: Finde, wo die Befunde oder die Empfehlungen falsch liegen. Sei streng und konkret. Lob brauche ich nicht. Ich schicke dir je Durchgang die Bögen und die passende Tabelle; prüfe nur, was angehängt ist, und sag am Ende, welcher Durchgang fertig ist.

## Das Spiel

„Couch Quest – Max against the Worlds“, Point-and-Click im Stil der 1990er, Pixel-Art 640 × 360. Max, 16, reist mit Opas sprechendem Kater Pixel durch einen alten Fernseher in vier Welten. Geplant: Steam-Seite und Demo aus Prolog und Welt 1, danach Release. Einzelentwickler mit KI-Werkzeugen. Wie die Bögen zu lesen sind und was die zehn Prüfpunkte bedeuten, steht im angehängten Auftrag 6.

## So liest du die Tabelle

| Spalte | Bedeutung |
| :--- | :--- |
| Nr | laufende Nummer, nenne sie in jeder Antwort |
| Abschnitt | prolog, welt-1 … finale |
| Ort_IDs | Bogen-Datei · Figur · Animation · Bildnummern |
| Codex_Schwere | fällt im Spiel sofort auf, fällt beim Hinsehen auf, Feinschliff |
| Pruefpunkte | welche der zehn Prüfpunkte aus Auftrag 6 betroffen sind |
| Befund | was falsch sein soll |
| Empfehlung, Prio | umsetzen (A = vor Steam-Seite und Demo, B = vor Release, C = Feinschliff), nicht umsetzen. Vorläufig abgeleitet: sofort → A in Prolog und Welt 1, sonst B; Hinsehen → C; Feinschliff → nicht umsetzen |
| Aenderung | vorgeschlagene kleinste Korrektur |
| Aufwand | S unter 15 Minuten, M bis 2 Stunden, L mehr |

## Was du prüfst

1. **Stimmt der Befund am Bild?** Gibt es die genannten Bilder, sieht man dort wirklich, was beschrieben ist (dritte Hand, fehlendes Bein, Sprung um so viele Pixel)? Verwechselt der Befund Bildnummern oder Animationen? Ist es ein Fehler des Bogens (Ausschnitt, Vergrößerung, grauer Hintergrund) statt einer Animation im Spiel?
2. **Ist es Absicht?** Wenige Bilder im Stil der 1990er, gehaltene Posen und überzeichnete Comic-Bewegungen sind gewollt. Die Simulation in Welt 3, die Sitcom und der Comic-Kanal in Welt 4 sind bewusst flach oder künstlich.
3. **Schwere und Priorität:** Würde eine Spielerin den Fehler im laufenden Spiel bei normalem Tempo bemerken (Dauer je Bild aus `animationen_tabelle.csv` beachten)? Gehört er vor die Demo (A, nur Prolog und Welt 1), vor den Release (B) oder ist er Feinschliff (C)? Fehlt bei „nicht umsetzen“ etwas, das stören wird?
4. **Korrektur:** Ist die vorgeschlagene Korrektur die kleinste, die wirkt? Würde sie einen neuen Fehler erzeugen (Anschluss an S, an das nächste Bild, an die Mundbilder beim Sprechen)? Ist der Aufwand realistisch?
5. **Abgleich:** Sind zwei Zeilen derselbe Fehler (doppelt gezählt), oder widersprechen sich zwei Korrekturen an derselben Animation? Fasse zusammen, was zusammengehört.
6. **Lücken:** Siehst du auf den Bögen einen Fehler, der im Spiel sofort auffällt und den keine Zeile nennt? Höchstens fünf je Durchgang.

## Feste Regeln

1. **Jede Abweichung nennt die Nr und belegt sie am Bild:** Datei, Animation, Bildnummer und was genau dort zu sehen ist. Ohne Beleg zählt sie nicht.
2. **Nur abweichen, wenn du es begründen kannst.** Zeilen, bei denen du zustimmst, nennst du nicht einzeln; zähle sie nur.
3. Halte auseinander, was du siehst und was du vermutest. Ist ein Bild zu klein, sag es.
4. Eigene Texte ohne Gedankenstriche als Satzzeichen und ohne Schablonen („nicht X, sondern Y“, Dreierreihen). Schreib auf Deutsch.

## Ausgabe pro Durchgang

1. **Zusammenfassung in höchstens 6 Sätzen:** Wie verlässlich sind die Befunde in diesem Durchgang? Wo liegen sie systematisch daneben (erfundene Fehler, zu streng, zu nachsichtig, falsche Bildnummern)?
2. **Zählung:** Zahl der Zeilen, denen du zustimmst, und Zahl der Abweichungen je Art (1 bis 5).
3. **Abweichungstabelle**, sortiert nach Wichtigkeit:

| Nr | Art (1–5) | Tabelle sagt | Du sagst | Beleg (Datei, Animation, Bild, was zu sehen ist) | Neue Empfehlung und Prio | Bessere Korrektur (falls nötig) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |

4. **Lücken:** höchstens fünf neue Fehler in derselben Form wie die Fundtabelle aus Auftrag 6, mit Empfehlung und Prio.

Nach dem letzten Durchgang zusätzlich ein **Schlussurteil in höchstens 8 Sätzen:** Wie verlässlich sind die Animationsbefunde insgesamt? Welche zehn Korrekturen würdest du vor der Demo, welche vor dem Release machen? Trägt die Animation für einen Steam-Start, wenn A und B umgesetzt sind?

Wenn du nicht alles in einer Antwort schaffst, hör nach einer vollständigen Tabellenzeile auf und schreib, mit welcher Nr du weitermachst.
