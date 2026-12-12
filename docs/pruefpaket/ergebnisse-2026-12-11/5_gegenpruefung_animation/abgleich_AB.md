# Abgleich AB: Gemini 4 Neon zu den Animationsbefunden, Durchgang A (prolog) und B (welt-1)

## Kurzfazit

Gemini hat bei 36 von 58 Abweichungen recht, vor allem dort, wo es Code-Logik vermutet (gehaltene Posen, `_alt`-Fassungen, `walk` durch `gehen` ersetzt); das habe ich jeweils im Spiel nachgegrept. Bei Messungen am Bild liegt Gemini oft daneben (Smaugi, Schmied, Moderwort, Max-Pilz, Eimer bei `bohne` und `abschrecken`), dort habe ich am Spielblatt nachgemessen. Der wichtigste Befund kommt aus der eigenen Prüfung: Der Abschnitt einer Zeile ist der erste Auftritt der Figur (`boegen/LISTE.md`), nicht der Einsatzort, darum standen viele Prolog-Zeilen auf Prio A, die nur in Welt 2 bis Finale laufen oder gar nicht aufgerufen werden. Nach dem Abgleich bleiben in Nr 797 bis 1000 nur noch Zeilen auf A, die in Prolog oder Welt 1 tatsächlich zu sehen sind. Eine Lücke (Pixel im Ziegenfell verliert beim Gehen den Schwanz) ist neu auf A.

## Zählung

| | A (prolog) | B (welt-1) | gesamt |
| :--- | ---: | ---: | ---: |
| Gemini hat recht | 18 | 18 | 36 |
| teilweise | 10 | 4 | 14 |
| Tabelle bleibt (Gemini falsch) | 4 | 4 | 8 |
| Lücken übernommen | 0 | 1 | 1 |
| Lücken verworfen | 2 | 3 | 5 |

Bei 871 und 940 liegt Gemini falsch, die Zeile ändert sich trotzdem (Animation wird nicht abgespielt). Dazu kommen 14 Zeilen, denen Gemini zugestimmt hat, deren Prio A ich bei der eigenen Prüfung korrigiert habe (eigener Abschnitt unten, ohne Urteil).

Prüfweg: Bögen mit dem Read-Werkzeug angesehen, Einzelbilder aus den Spielblättern (`game/grafik/figuren/*.png` mit `game/daten/figuren/*.json`) ausgeschnitten, vergrößert und mit Pillow vermessen (Begrenzungsrahmen, Verschiebung mit dem kleinsten Pixelunterschied, Bodenkontakt), Aufrufe per Grep in `game/**/*.gd`, `.tscn` und den Raumdaten.

## Durchgang A (prolog)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 825 | `pixel walk` viel zu schnell, Prio A, `ms_je_bild` auf 50 bis 60 | teilweise | Befund stimmt (8 × 30 ms, 24 px). Die Kadenz hängt aber nicht an ms: `CQFigur._bein_faktor` rechnet walk_speed (Pixel 110 px/s) gegen schritt_px je Zyklusdauer, gekappt bei 0,6 bis 1,6. Mit 55 ms würde der Faktor gekappt und die Pfoten rutschen. | Urteil berechtigt, Prio C → B, Aufwand M, Änderung: erst im Spieltempo ansehen; wenn nötig längeren Schritt bauen oder walk_speed senken |
| 871 | `ruhe_gemalt` blinzelt zu oft, Prio A | Tabelle bleibt (Gemini falsch) | `ruhe_gemalt` wird nie abgespielt: `tools/grafik_fundstellen.py` führt es als QUELLEN („Quelle, wird nie abgespielt“) für `tools/mund_hand.py`; kein Aufruf in `game/**/*.gd`. | Urteil teilweise, nicht umsetzen |
| 815, 848, 849, 850 | Serienfehler Sohle, ein Gang, Prio A, inkl. 801 | teilweise | `opa_2.png` Bild 1 vergrößert: abgelöster roter Sohlenstreifen in ei_einsetzen, batterie_einlegen, fernbedienung_zielen (plus Strich rechts), klein, zettel_reichen, mehl_lachen, dirigieren bestätigt. In zuendkapsel_hoch Bild 1 sind beide Schuhe geschlossen, 801 gehört nicht dazu. Alle Gesten laufen nur im Finale (`gesten_finale.gd`), A ist falsch. | 815 Prio A → B mit Sammelgang-Text; 848 bis 850 Prio C → B, Verweis auf 815; Urteil berechtigt |
| 845, 846 | Zweite Aktionsphase ist gewollter Stil, nur Sohle | Gemini hat recht | 2-Bild-Gesten mit gehaltener Pose (Abfolge 0 0 1 1 1 1 1 0 0), Sohle in Bild 1 bestätigt; nur Finale. | Urteil teilweise, Prio C → B, Änderung nur Sohle, Sammelgang 815 |
| 847 | wie 845 | Gemini hat recht | wie 845; zusätzlich: `dirigieren` hat keinen Aufruf (Grep ohne Treffer außer Figurendatei). | Urteil teilweise, nicht umsetzen |
| 813, 814 | doppelt, Aufwand M | Gemini hat recht | Pixelvergleich im Spielblatt `pixel.png`: aufwachen Bild i = hinlegen Bild 10 − i, 0 abweichende Pixel. Beide im Dachboden (`room_dachboden.gd`). | 813 Urteil berechtigt, Aufwand M, Hinweis auf 814; 814 nicht umsetzen, Verweis 813 |
| 800, 851 | zusammen, Aufwand M, Prio A | teilweise | Pixelreste unter Händen und Knien in suchen Bild 1 bestätigt; gemeinsamer Gang und M sind richtig. suchen läuft nur im Finale (FI_RAET_OPA_0080). | 800 Prio A → B, Aufwand M; 851 Prio C → B; gegenseitige Verweise; Urteil berechtigt |
| 808 | Übergabe an kapsel_aussteigen, nicht umsetzen | teilweise | Begründung falsch, Ergebnis richtig: `kapsel_aufstehen` ist abgelöst und wird nicht abgespielt (`welt_3.gd` _kapsel_aussteigen zeigt `w3_kapsel_max_v02.png`; `grafik_fundstellen.py`). Ohnehin Welt 3. | Urteil falsch, nicht umsetzen |
| 810 | Codex' Korrektur zerstört das Ausschütteln, Prio C | teilweise | `max_7.png` sneaker 3 und 4 zeigen das Schütteln mit Tropfen; Geminis Korrektur (Bild 2 vor 5) stimmt. Das fehlende Anziehen sieht man aber, darum B; A entfällt, nur Welt 2 (`welt_2.gd` _sneaker). | Urteil teilweise, Prio A → B, Änderung nach Gemini |
| 816 | Sprite-Umbau falsch, im Code ausgleichen | Gemini hat recht | Der Ausgleich steht schon im Code: `room_dorfplatz.gd` _max_setzt_sich verschiebt das Bild um `bild_versatz` (letztes fallen-Bild gegen vom_boden_aufstehen 0), _max_steht_auf gleitet zurück auf 0. | Urteil falsch, nicht umsetzen |
| 807 | Bild 6 erhöht ist gewollt, nur Pfoten, Prio C | Gemini hat recht | Im Dachboden springt Pixel mit springen in die Kiste und wird unsichtbar (_pixel_wuehlt); bei `springen_zu` rechnet `_springen_mit_bildern` die eingemalte Höhe heraus. Pfoten in 0 bis 3 an der unteren Zellkante abgeschnitten (Spielblatt). | Urteil teilweise, Prio A → C, Änderung nur Pfoten |
| 823 | schritt_px auf rund 54 statt Umzeichnen | Gemini hat recht | Eigene Messung `opa.png` walk: Kontaktpunkt wandert rund 4 px je Bild, rund 50 px je Zyklus statt 79. Die Zahl liegt aber in `game/daten/figuren/opa.json` (erzeugt von `tools/schritt.py`), nicht in `animationen_tabelle.csv`. Opa läuft im Dachboden. | Urteil berechtigt, Prio C → B, Änderung: schritt_px über das Werkzeug korrigieren |
| 809 | kein Demo-Blocker, nicht umsetzen | teilweise | A falsch (nur Welt 2). Problem echt: Flug dauert 0,58 bis 0,82 s (`_katapult_flug`), die Animation 2,64 s. Bei Wurf 3 (match: pass) zappelt die Flugpose nach der Landung noch rund 1,8 s am Boden. | Urteil berechtigt, Prio A → B, Änderung: Schlussfolge kürzen, Wurf 3 mit geste_ende |
| 864, 895 | Timing kein Fehler, Pixelreste schon | Gemini hat recht | `room_dachboden.gd` MITBRINGSEL_GESTE spielt mit GESTE_HALTEN; drei lose Gruppen hinter der Ferse in mit_kornsack Bild 1 vergrößert bestätigt. | 864 Urteil falsch, nicht umsetzen; 895 Urteil berechtigt, umsetzen C |
| 865 | gehaltene Pose, kein Fehler | Gemini hat recht | wie 864 (GESTE_HALTEN). | Urteil falsch, nicht umsetzen |
| 861 | gehaltenes Standbild | Gemini hat recht | `welt_3.gd` _aus_der_pfuetze hält pfuetze_sprung 0,45 s, dann geste_ende und Pixel springt als Figur. | Urteil falsch, nicht umsetzen |
| 874 | Türkis ist das Morselicht | Tabelle bleibt | Gemorst wird mit Miauen (W3_TERM_PIX_0130), ein Licht kommt nicht vor; Anhänger wechselt Größe und Farbe (Spielblatt). Welt 3, C passt. | Urteil berechtigt |
| 853, 854 | talk ist neutrale Grundschleife | Gemini hat recht | Max: 447 Zeilen talk_hand statt_talk in `gesten_einsatz.gd`; Opa: erklaeren, panik, kopf_kratzen über die Tabelle. | Urteil Geschmack, nicht umsetzen |
| 862 | Eimer fällt zwischen 2 und 3 um 13 px | Tabelle bleibt (Gemini falsch) | Messung `max.png` bohne: Eimerunterkante in Bild 0, 1, 2, 3 und 7 gleich bei y 185 bis 186, Sohle bei 198. Kein Fall; ob Tiefe oder Fehler, zeigt die Szene. bohne läuft in Welt 1 (W1_DORF_MAX_1140). | Urteil teilweise, sonst unverändert |
| 817, 824 | `_alt` nicht reparieren | Gemini hat recht | `walk_alt` ohne Aufruf in `game/**/*.gd`. | Urteil teilweise, nicht umsetzen |
| 818 | ruhiger Oberkörper gewollt | Gemini hat recht | max walk 0 bis 7: Hände in den Taschen, stimmig. | Urteil Geschmack, nicht umsetzen |
| 858 | 1 px Daumen unsichtbar | Gemini hat recht | Welt 4, 1 px bei 640 × 360. | Urteil Geschmack, nicht umsetzen |
| 889 | Befund falsch, es ist die Vorderpfote | Tabelle bleibt (Gemini falsch) | putzen Bild 4 vergrößert: beide Vorderpfoten stehen am Boden, das Bein hinter dem Ohr wächst aus der Rückenlinie. | Urteil berechtigt |

## Durchgang B (welt-1)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 944 | 20 px Sprung, Prio A; Bild 1 bis 5 nach links auf 0 | teilweise | Prio A richtig (Welt 1, Schleife, Sprung in jedem Umlauf). Messung `smaugi.png`: Unterkörper von 1 bis 5 höchstens 4 px neben S, Bild 0 rund 18 px links von S und 22 px links von 1. Bild 0 ist der Ausreißer; Geminis Korrektur würde alles gegen S versetzen. | Urteil berechtigt, Prio C → A, Änderung: nur Bild 0 an S und 1 angleichen |
| 943 | 160 px extrem, Prio A | Tabelle bleibt (Gemini falsch) | Ziege im Spielblatt rund 120 px breit, nicht 50; `_bein_faktor` passt die Beinfrequenz ans Tempo an. Codex' Nahtbefund bleibt C. | Urteil berechtigt |
| 929 | Bild 4 streichen, Prio A | Gemini hat recht | `humbert.png` keller: 3 links, 4 Rücken mit Griff zum Krug rechts, 5 links, 6 rechts, je 130 ms; Story-Szene in der Taverne (Welt 1). 9 verschwindet mit `geste_und_weg`. | Urteil berechtigt, Prio C → A, Änderung: Bild 4 aus der Abfolge (über die Quelle der Figurendaten) |
| 942 | ganze Figur 4 px hoch, ganze Bilder senken, Prio A | teilweise | Prio A richtig (Warte-Geste in der Schmiede alle 15 bis 30 s). Messung `schmied.png`: Oberkante in allen Bildern y 27 bis 29, nur die Stiefel enden in 1, 2, 4 bis 6 bei 225 statt 229 (in 3 bei 226). Codex' Korrektur (Stiefel aus 0) ist richtig. | Urteil berechtigt, Prio C → A |
| 940 | Eimer fehlt in Bild 0, Prio A | Tabelle bleibt (Gemini falsch) | Eimer steht in Bild 0 (Spielblatt). abschrecken ist laut `gesten_welt_1.gd` bewusst nicht eingebunden. | Urteil teilweise, nicht umsetzen |
| 913, 941 | Werkstattkette gemeinsam abgleichen, Prio C | teilweise | Die Kette läuft so nicht: `gesten_welt_1.gd` bindet ins_feuer, zum_amboss, abschrecken und blasebalg bewusst nicht ein; haemmern ist die Ruhe-Schleife. | Urteil teilweise, nicht umsetzen |
| 914, 915, 962 bis 967 | `talk_alt` veraltet, nicht umsetzen | Gemini hat recht | `talk_alt` ohne Aufruf; Figuren reden mit talk. `tools/reden_mund.py` nutzt talk_alt als Quelle, darum nicht löschen. | Urteil teilweise, nicht umsetzen |
| 899, 900 | walk ist Platzhalter | Gemini hat recht | Smaugi und Huhn haben kein `laufen_zu`/`walk_to`; das Huhn nur `springen_zu`. | Urteil teilweise, nicht umsetzen |
| 903, 905 | gehen ersetzt walk | Gemini hat recht | `cq_figur.gd` grafik_laden ersetzt walk durch gehen bei Figuren mit gehen. | Urteil teilweise, nicht umsetzen |
| 901 | Code bewegt die Höhe, nur Zehen, Prio C | Gemini hat recht | `hotspot_laute_mit_muenzbecher.gd` nutzt `springen_zu`; `_springen_mit_bildern` rechnet eingemalte Höhe heraus. | Urteil teilweise, Prio A → C, Änderung nur Zehen |
| 923 | gaehnen passt nicht als Zwischenbild | Gemini hat recht | gaehnen Bild 2: Becher seitlich über Schulterhöhe, Mund weit offen. | Urteil berechtigt, Änderung angepasst |
| 925 | 5 → 1 → 0 unlogisch | Gemini hat recht | ring_werfen Bild 1 greift den Ring aus der Schachtel, in 5 ist keine Schachtel zu sehen. | Urteil berechtigt, Änderung angepasst |
| 950 | Aufwand M bis L | Gemini hat recht | Zwölf große Bilder; walk läuft auf der Trollbrücke. | Urteil berechtigt, Aufwand S → M |
| 935 | Körper verrutscht nicht | Tabelle bleibt (Gemini falsch) | Messung `moderwort.png` niesen: Bild 8 liegt rund 9 px rechts von 7 (Kopf und Robe gleich), 8 px neben S. | Urteil berechtigt |
| 932 | Sohle gleich breit, normal | Tabelle bleibt (Gemini falsch) | max_pilz gehen_hinten Füße vergrößert: hochgeklappte Sohle in 3, 4, 7 rund 20 px lang, deutlich länger als der Schuh; in 7 ganz ohne Rot. | Urteil berechtigt |
| 978 | doppelt mit 974 | Gemini hat recht | Gleicher abgesetzter Strich aus der Standvorlage. | Urteil berechtigt, Änderung mit Verweis auf 974 (bleibt nicht umsetzen) |

## Eigene Prüfung der Prio-A-Zeilen (Gemini stimmte zu, ohne Urteil)

Jede Zeile mit Prio A in Nr 797 bis 1000 auf ihren Aufruf im Spiel geprüft.

| Nr | Animation | Befund | Änderung |
| :--- | :--- | :--- | :--- |
| 801 | Opa zuendkapsel_hoch | nur Finale | Prio A → B |
| 802 | Pixel entsetzt | nur Finale | Prio A → B |
| 803 | Max hexenschuss_gehen | nur Welt 3 | Prio A → B |
| 804 | Max heisser_sand | nur Welt 2 | Prio A → B |
| 805 | Max tippen | nur Welt 3 | Prio A → B |
| 806 | Max aufrappeln | nur Welt 2 | Prio A → B |
| 811 | Max fernbedienung_schuetteln | nur Welt 4 | Prio A → B |
| 797 | Pixel hebel | kein Aufruf | nicht umsetzen |
| 798 | Pixel schieben | kein Aufruf (`grafik_fundstellen.py`) | nicht umsetzen |
| 897 | XXL-Ziege kauen | bewusst nicht eingebunden (`gesten_welt_1.gd`) | nicht umsetzen |
| 904 | XXL-Ziege walk | durch gehen ersetzt | nicht umsetzen |
| 907 | Grimmzahn talk_geste | nur Standbild in `abspann_fotos.py` | nicht umsetzen |
| 909 | goblin_2 walk | Figur läuft nicht | nicht umsetzen |
| 910 | Schmied blasebalg | bewusst nicht eingebunden | nicht umsetzen |

Bestätigt auf A (in Prolog oder Welt 1 zu sehen): 799, 812, 813, 898, 902, 906, 908, 911, 912. Neu auf A: 929, 942, 944 und die neue Zeile zu Pixel im Ziegenfell.

## Lücken

| Durchgang | Lücke laut Gemini | Verbleib | Beleg |
| :--- | :--- | :--- | :--- |
| A | Max zeitlupe: Bild 1 tiefer als 2, Hände fallen in 7 | verworfen | Spielblatt vergrößert: 1 bis 4 biegen sich fortlaufend tiefer; in 7 geht nur die vordere Hand kurz nach vorn, die andere bleibt am Rücken. Ohnehin Welt 3. |
| A | Max barfuss: schritt_px 104 zu groß | verworfen | Messung `max.png` barfuss: Kontaktpunkt wandert rund 13 px je Bild, passt zu 104 je 8 Bilder. Nur Welt 2. |
| B | Rotkäppchen reden_pose: oberes Paket verschwindet | verworfen | Rotkäppchen hat keine reden_pose-Zeile (`gesten_welt_1.gd` nur ruhe pakete); wird nicht abgespielt. |
| B | Moderwort reden_pose: Stab fehlt in Bild 4 | verworfen | Spielblatt: Stab in allen sechs Bildern in der Hand, auch in 4. |
| B | Stabmacher reden_pose: Maßband fehlt in 6 bis 8 | verworfen | Spielblatt vergrößert: gelbes Band in 6, 7 und 8 sichtbar. |
| B | Pixel im Ziegenfell gehen: Schwanz wird Stummel, violette Linien im Gesicht | übernommen als NEU, Prio A, Aufwand M | idle 0 gegen gehen 0 bis 7 vergrößert: langer geschwungener Schwanz in S, in allen Gehbildern nur ein Stummel; violette Linien über Stirn und Wange in allen acht Gehbildern (nicht nur 1 bis 3), in S keine. gehen ist Pixels Gang in Welt 1. Verweis auf Nr 936 (gleiche Animation). |
