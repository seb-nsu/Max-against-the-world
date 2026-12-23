# Prüfer an1: Bestand der Animationen Welt 4 auf main (Teil 1, 20 Blätter)

Stand 23.12.2026, main f5429588. Geprüft: dr_werbepause, empfangsdame, erzaehler, fbi_agent, flamingos, fledermann, fledermann_kopfueber, flimmer, geier, geist, gepard, gerd_glueck, hyaene, kommissar, loewe, nashorn, opa (nur `werkbank`), opa_hologramm, pixel, pixel_ziege. Zusammen 105 Animationen, ohne die, die ein offener PR ersetzt.

Methode: Prüfblätter unter `/home/user/pr-pruef/main-welt-4/` und `messwerte.md`; weil Hände und Gesichter dort zu klein sind, je Figur ein eigenes Blatt mit jeder verschiedenen Zelle 2- bis 3-fach auf Grün, dazu der Pixelunterschied jeder Zelle zum Standbild (`werkzeuge/an1_blatt.py`). Raum: „Raum ganz“ und zwei Bilder der Raumzeile je Animation. Nichts am Spiel geändert, kein Godot gestartet.

KOPF_ZAEHLUNG

Spalte „Stelle im Spiel“: „Engine“ = Stand, Reden oder Gang ruft `cq_figur.gd` selbst. Zeilen ohne Pfad meinen `game/skripte/`.

## dr_werbepause (Werbespot-Set, Skala 0,81)

| Animation | Sprite | Bewegung | Raum | Stelle im Spiel | Befund |
|---|---|---|---|---|---|
| idle | sauber | brauchbar | in Ordnung (162 px, gut einen Kopf größer als Max, schlaksige Karikatur) | Engine | Zwei verschiedene Bilder (Zellen 1 und 2 gleich, 0 und 3 gleich): Oberkörper mit Megafon und Schild hebt sich 1 px, 0,6 s oben, 0,6 s unten. Kein Blinzeln. Megafonhand mit vier Fingern, Schildhand lesbar, Tupfenmuster bleibt stehen. Schild leer bis auf Stern (bekannt Nr 216). |
| talk | sauber | brauchbar | in Ordnung | Engine | Mund ändert sich nur in 8 bis 10 Bildpunkten unter dem Schnurrbart (Zellen 1, 2), dazu der 1-px-Hub aus dem Stand (Zellen 4, 5). Im Raum bei Skala 0,81 liest man das Wippen, den Mund kaum. |
| amboss | sauber | brauchbar | in Ordnung | gesten_welt_4.gd:109 (W4_WERB_NAR_0230, „vor“) | Zwei Zellen: Stand, dann 1,4 s die gestauchte Frontalfigur mit Sternen. Witzig und sofort lesbar, Megafon und Schild bleiben in den Händen, Zähne und Augen klar. Harter Schnitt ohne Zwischenbild, die Sterne stehen still, Ende in der Stauchung (Ende zu Ruhe 10 073 px), der Rücksprung in den Stand ist ein zweiter Schnitt. |
| ruhe_gemalt | sauber | (Werkzeugquelle) | – | nie aufgerufen (Quelle) | Bildgleich mit idle. |
| reden_pose | sauber | brauchbar | in Ordnung | nie aufgerufen | Kopf nickt (Zelle 1: 310 px am Kopf), Zelle 3 mit offenem rotem Mund, deutlicher als `talk`. Liegt ungenutzt im Blatt (R6-AN-101). |

