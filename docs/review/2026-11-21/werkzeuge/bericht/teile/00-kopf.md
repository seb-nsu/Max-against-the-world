**Auftrag:** Sebastian, 21.11.2026. Senior-Review des ganzen Spiels: Prolog und Welt 1 bis 3 im laufenden Spiel mit echten Klicks, Welt 4 als Text, dazu Dialoge, Animationen, Workflow und externe Werkzeuge. Nur prüfen und dokumentieren.

**Geprüfter Stand:** `main` auf Commit `04c5a79f` (nach PR #46). An Code, Grafik, Texten und an `docs/lessons-learned.md` ist nichts geändert. Neu im Repo sind nur dieser Bericht, die Notizen der Prüfer, Belege, Kontrollpunkte und die Prüfwerkzeuge unter `docs/review/2026-11-21/`.

**Wie geprüft:** Godot 4.7.2 in einem Linux-Container, Bild über Software-Rendering, ohne Ton. Gespielt wurde über eine Fernsteuerung, die dem Spiel echte Maus- und Tastenereignisse schickt, ohne Testmodus. Kein Rätsel wurde im Code ausgelöst. Jeder Abschnitt hat einen Lösungsweg als Befehlsdatei und Kontrollpunkte als echte Spielstände (`kontrollpunkte/`), damit sich jeder Fund nachstellen lässt.

**Wer geprüft hat:** ein Prüfer je Abschnitt (Prolog mit Menüs und Zwischenspielen, Welt 1, Welt 2, Welt 3), zwei Text-Prüfer, je einer für Welt 4, Workflow und externe Quellen, zwei für die Animationen. Die Rollen stammen aus `msitarzewski/agency-agents`; je Welt sind Durchspieler, Level-Designer, Game-Designer, Technical Artist und Gameplay-Scripter in einem Durchgang zusammengelegt. Der Reality-Check am Schluss hat den fertigen Bericht gegen die Belege gelesen.

**Was dieser Bericht nicht abdeckt:** Ton, Musik und Sprachausgabe, Controller, die Windows-Fassung auf dem PC, Vollbild und Skalierung. Welt 2 ist hinter Wettkampftag 1 nur mit drei benannten Umgehungen geprüft (zwei Figuren von Hand an ihren Soll-Platz gestellt, die Inventarleiste für wenige Klicks verschoben); diese Funde sind im Kapitel Welt 2 gekennzeichnet. Was sonst je Abschnitt offen blieb, steht dort unter „Nicht geprüft“.

**Aufbau:** Diese Datei enthält die Zusammenfassung, alle kritischen Funde und die Zahlen. Die Kapitel liegen als eigene Dateien in `bericht/`, weil der ganze Bericht in einer Datei zu groß für die Anzeige auf GitHub wäre. Jeder Fund hat Priorität, Kategorie, Beschreibung, Beleg und Vorschlag. Belegpfade gelten ab `docs/review/2026-11-21/`.

**Kennungen:** `R5-…` sind neue Funde dieses Reviews (`P` Prolog, `W1` bis `W4` Welten, `TX` Texte, `EXT` externe Quellen, `AN` Animationen). `GD-…`, `ND-…` und `WF-…` stammen aus dem ersten Anlauf vom 21.11. und sind neu nachgestellt. Kennungen ohne Vorsatz (`W1-13`, `P-03`, `X-08`, `AP-…`) sind Funde früherer Reviews, die weiterhin offen sind.
