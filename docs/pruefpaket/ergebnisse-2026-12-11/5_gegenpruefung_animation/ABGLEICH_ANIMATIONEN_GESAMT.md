# Abgleich von Gemini 4 Neons Gegenprüfung der Animationen (Auftrag 8)

---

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

---

# Abgleich CD: Geminis Gegenprüfung der Animationsbefunde, Welt 2 (C) und Welt 3 (D)

## Kurzfazit

Gemini liegt bei den 47 Abweichungen meist richtig, vor allem bei falsch gelesenen Bildern (Nudeln statt Tränen, Fächer statt dritter Hand, Stäbchenenden, Karte) und bei zu strengen Prioritäten. Seine größte Schwäche ist, dass es nicht geprüft hat, was das Spiel wirklich abspielt. Die Hochstufungen für reden_pose bei Archimedes im Handtuch, beim gelben Fächerwedler und beim Hausmeister greifen nicht, weil diese Reihen nie aufgerufen werden. Bei Kalle und Schmidt waren seine Vermutungen zum Auslösezustand falsch. Alle fünf Lücken habe ich am Bild verworfen, weil Gemini dort Schwanz, Hut, Mappe und Schild falsch gelesen hat.

## Zählung

| | C (welt-2) | D (welt-3) | gesamt |
| :--- | ---: | ---: | ---: |
| Gemini hat recht | 14 | 17 | 31 |
| teilweise | 4 | 4 | 8 |
| Tabelle bleibt | 3 | 5 | 8 |
| Lücken übernommen | 0 | 0 | 0 |
| Lücken verworfen | 2 | 3 | 5 |

Geänderte Zellen in `aenderungen_CD.csv`: 122, keine neuen Zeilen. Alle Alt-Werte sind per Skript gegen ALLE_FUNDE.csv geprüft (122 von 122 gleich).

Was das Spiel abspielt, habe ich in `game/skripte/gesten_welt_2.gd`, `gesten_welt_3.gd`, `welt_2.gd`, `welt_3.gd`, `objekte/cq_figur.gd` und `daten/figuren/*.json` nachgesehen. Folgende Reihen ruft das Spiel nie auf: `ruhe_gemalt` (überall), `reden_pose` in Welt 3 sowie für Archimedes, Fächerwedler und Philosoph in Welt 2, `cicero · redegesten`, `morphaeus · fangen` und die ganze Variante `kalle_ohne_laptop`.

## Durchgang C (welt-2)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1001 | Keine dritte Hand, dort hängt der geschlossene Fächer; nicht umsetzen, höchstens C | Gemini hat recht | touristin.png, brille_putzen 1 und 2 (7x vergrößert): Das Teil hängt an einem dunklen Band unter dem Ärmel, einen dritten Arm gibt es nicht. Es hat dieselben Töne wie der Fächer in S (#e8b796, #c28569) und dunkle Rippenlinien. Sonst fehlt der Fächer in diesen Bildern. Im Spiel kann man ihn für eine Hand halten. | Urteil teilweise, Prio B→C, Befund neu, Änderung: Fächer kontrastreicher zeichnen statt löschen |
| 1060 | Aktiver Riss im Gesicht, B | Tabelle bleibt | faecherwedler_gelb.png, reden_pose 3: Den grauen Schnitt gibt es wirklich. gesten_welt_2.gd hat aber keine reden_pose-Zeile für FAW, die Reihe läuft also nie. | Urteil berechtigt, sonst nichts |
| 1059 | Aktiver Riss alle 0,60 s, B | Tabelle bleibt | archimedes_handtuch.png, reden_pose 1 und 3: Spalt und Fehlkante sind da. Für ARC gibt es keine reden_pose-Zeile, Archimedes redet mit der eigenen talk-Schleife. | Urteil berechtigt, Befund korrigiert (läuft derzeit nicht) |
| 1020 | 49-px-Schwanzsprung beim Kriechen, B, Aufwand M | Gemini hat recht | sobek_land_1.png, kriechen S gegen 0 und 1: Beim Losgehen schrumpft der ganze Körper und der lange Schwanz rollt sich ein. kriechen läuft bei jedem Folgen (welt_2.gd, `laufen_zu(..., "kriechen")`). | Prio C→B, Aufwand M, Änderung mit Nr 1005 |
| 1015 | redegesten ist in rede_hintergrund 20 bis 22 verbaut, direkte Nutzung unklar; nicht umsetzen | Gemini hat recht | Keine Skriptzeile ruft `redegesten` auf. Cicero spielt nur `rede_hintergrund` (RUHE), dort laufen die Posen 20, 21 und 22 mit 16, 14 und 12 Takten. | Urteil falsch, nicht umsetzen |
| 1010 | Leonidas' Gang gut lesbar, höchstens C | teilweise | leonidas_2.png, walk 0 bis 7: In allen Bildern sind zwei Beine klar getrennt, die Fäuste an der Taille passen zu S. Die keilförmigen Schuhe weichen aber sichtbar von den Sandalen in S ab. | Prio B→C, Aufwand M |
| 1012 | Keine geneigte Laufhaltung mit Zirkel vorhanden, Aufwand M, mit 1007 abstimmen | Gemini hat recht | archimedes_handtuch.png: heureka_posen 2 und 3 laufen ohne Zirkel, heureka 0 bis 7 behält die starre Zeichnerhaltung. | Aufwand M, Änderung angepasst |
| 1007 | Rücksprung nach S nur vermutet | Tabelle bleibt | welt_2.gd `_heureka()`: Nach `geste("heureka_posen")` steht Archimedes während W2_KRON_ARC_0130 im idle (S mit Zirkel), erst danach läuft heureka. Der Sprung aus der Luftpose 3 nach S findet also statt. | Urteil berechtigt |
| 1011 | Korrektur zu kurz, Armwechsel springt, Kontakt 0 und 4, Aufwand M | teilweise | hermes.png, joggen 0 bis 7: Fäuste und Tasche stehen in allen Bildern still. 0 und 4 sind die Kontaktbilder, 1 und 5 die Belastung. Codex' Bildwahl war also nicht falsch, ein Armwechsel nur ab der Zyklushälfte würde aber springen. | Aufwand M, Änderung angepasst |
| 1018 | Fasswechsel auch in schimpfen und laterne_putzen, Aufwand M | teilweise | philosoph.png: Gemessen hat schimpfen 0 bis 4 dieselben Fasstöne wie S (#b86f50, #733e39), bart_kratzen 1 dagegen das helle #e4a672. laterne_putzen ist schon Nr 1003. reden_pose wird für PHI nicht aufgerufen. Aufwand M und das Bündeln stimmen. | Aufwand M, Änderung mit Nr 1003/1055 |
| 1009 | Subtile Bewegung, kein Fehler, C | Gemini hat recht | hieron.png, finger_trommeln 0 bis 2: Die Figur bewegt sich kaum, aber es gibt keinen Bildfehler. | Urteil teilweise, Prio B→C |
| 1017 | Liest sich als Hutabnehmen, C | Gemini hat recht | tourist.png, hut_faecheln 1: Der Hut wird sauber abgenommen, ohne Bildfehler. Er sitzt aber neben dem Kopf und nicht vor der Brust, wie Gemini schreibt. | Urteil teilweise, Prio B→C |
| 1035 | Korrektur erzeugt Sprung idle→ruhe_gemalt, Aufwand M | teilweise | hermes.png: Der Sprung zwischen Laufhaltung (idle, talk) und Stand in reden_pose 0 bis 2 ist echt, denn reden_pose läuft bei HER-Zeilen. ruhe_gemalt spielt das Spiel nie ab, deshalb nützt Codex' Korrektur nichts. | Aufwand M, Änderung: Beine in reden_pose angleichen |
| 1053 | reden_pose hält den Stab immer rechts, überbrückt nichts | Gemini hat recht | zeremonienmeister.png: In reden_pose 0 bis 2 bleibt der Stab rechts, in ankuendigen 2 steht er links. reden_pose 2 passt an ankuendigen 1 und 3 an. | Änderung: reden_pose 2 in ankuendigen 2 |
| 1045 | Mit 1046 zusammenfassen, Standbilder an den glatten Panzer angleichen | Gemini hat recht | schildkroete.png: Nur S, idle, talk und kopf_einziehen 0 haben den gesprenkelten Panzer, alle anderen Bewegungsbilder den glatten. | Aufwand M, Änderung umgekehrt (9 statt 22 Bilder) |
| 1046 | Doppelt mit 1045 | Gemini hat recht | wie Nr 1045 | nicht umsetzen, Verweis auf Nr 1045 |
| 1036 | Joggen am Platz ist Absicht | Gemini hat recht | gesten_welt_2.gd, RUHE hermes: `joggen_posen` ist die Ruhegeste am Platz (Kommentar R5-AN-14). Über Strecke läuft joggen. | Urteil falsch, nicht umsetzen |
| 1031 | Beabsichtigte Comic-Abfolge | Gemini hat recht | brian.png, abwehren 1 bis 3: lesbare Steigerung von Abwehren über Zeigen bis Gesicht in der Hand | Geschmack, nicht umsetzen |
| 1056 | 2-Bild-Geste gewollt | Gemini hat recht | ramses.png, kopftuch 1: Haken und Stab stecken sichtbar im Gürtel. | Geschmack, nicht umsetzen |
| 1058 | Cartoon-Hüpfer gewollt | Gemini hat recht | schildkroete.png, rennen: 2 Originalpixel Unterschied bei 100 ms je Bild | Geschmack, nicht umsetzen |
| 1066 | 750-ms-Wechsel ist Systemmuster | Gemini hat recht | Gleiche Folge bei allen 2-Bild-reden_pose. Für ARC ruft das Spiel reden_pose außerdem nicht auf. | Geschmack, nicht umsetzen |

## Durchgang D (welt-3)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1159 | Nudeln, keine Tränen | Gemini hat recht | weinender_mann.png, weinen 3 (5x): Ein dunkles Nudelbündel hängt vom Mund in die Schale, die Stäbchen stehen rechts daneben. | Urteil falsch, nicht umsetzen |
| 1153 | 29-px-Riss in der einzigen Sprechschleife, B | Gemini hat recht | weinender_mann.png, talk 1: Ein heller Schnitt läuft quer durch die Schulter. talk (0 1 0 2) läuft bei jeder Zeile. | Prio C→B |
| 1154 | 29-px-Riss in reden_pose, B | Tabelle bleibt | In Welt 3 ruft kein Skript reden_pose auf, der Hausmeister redet mit talk und rede_geste. | Urteil berechtigt |
| 1127 | Vertauschte Wischfolge fällt sofort auf, B | Gemini hat recht | hausmeister_1.png, wischen: Der Mopp liegt in 0 rechts, in 1 links und in 2 in der Mitte. Mit 0 1 2 1 springt er bei jeder Schleife über die ganze Figur. wischen ist die Ruhegeste im Laboreingang. | Prio C→B |
| 1123 | Standbild größer und ohne Auge, walk 3 als idle 0, B | Gemini hat recht | schwarze_katze.png: S hat rund 780 dunkle Originalpixel, die Gehbilder 557 bis 645. Ein Augenpixel hat S nicht, die Gehbilder je 9 gelbe Bildschirmpixel. | Prio C→B, Befund ergänzt, Änderung: walk 3 als idle 0 |
| 1108 | Bild 3 ist Durchgang, Korrektur zerstört Abfolge, C | Gemini hat recht | max_ente.png, watscheln: Schrittposen sind 0 und 2, die Bilder 1, 3 und 4 sind Durchgänge. Mit 3 als Gegenkontakt kämen bei 0 3 2 drei Schrittposen hintereinander. Die Ente läuft nur im Einblendfenster (welt_3.gd `_ente_an`). | Urteil teilweise, Prio B→C, Änderung nur Bild 2 |
| 1114 | Korrektur erzeugt zwei Bisse, Stäbchen fehlen in 1 | Tabelle bleibt | rebell.png, essen 1: Der Karton geht ohne Stäbchen hoch. Codex' Korrektur (Stäbchen in 1 an die Lippen) behebt genau das. Zwei Bissen je Durchlauf sind beim Essen kein Fehler. | Urteil berechtigt |
| 1103 | Bild 0 = brillenloser Schmidt; erst Auslösezustand prüfen | teilweise | schmidt_1.png, akte 0 entspricht schmidt_ohne_brille S. Ausgelöst wird akte nur bei W3_TURM_SCH_0450 nach `_schmidt_ohne_brille`, aber die Variante hat keine Animation `akte` (daten/figuren/schmidt_ohne_brille.json). `_geste_spielen` bricht dann still ab. Es gibt also keinen Sprung, die Geste fehlt aber. | Urteil teilweise, Prio B→C, Änderung: akte in die Variante übernehmen |
| 1104 | Vermutlich Bogenartefakt, nur falls mit Laptop gespielt; Aufwand M | teilweise | kalle_ohne_laptop wird in keinem Skript geladen. entsetzt, jubel, kabel und tabelle laufen also immer aus S mit Laptop (kalle_1.png: Bild 0 jeweils ohne Laptop). Der Sprung ist echt, Aufwand M für die Ablegepose stimmt. | Aufwand M, Änderung präzisiert, B bleibt |
| 1160 | Gestenbild in talk würde zucken | Gemini hat recht | aus anderem Grund: Die Variante kalle_ohne_laptop wird nie geladen. | Urteil falsch, nicht umsetzen |
| 1161 | Wie 1160 | Tabelle bleibt | Codex schlägt eine eigene Redegeste vor und will die talk-Hände ruhig lassen. Geminis Einwand trifft das nicht. Die Variante ist nach R6b dauerhaft aktiv (welt_3.gd:750). | Urteil berechtigt |
| 1106 | 3 px an dunklen Schuhen, C | Gemini hat recht | deckert_1.png, walk 1 und 5: Die hintere Spitze liegt nur knapp tiefer als die Sohle, je 100 ms. | Urteil teilweise, Prio B→C |
| 1112 | 2-px-Spalt, C | Gemini hat recht | deckert_1.png, stempeln 2: schmaler Spalt, Geste lesbar | Urteil teilweise, Prio B→C |
| 1113 | Langer Halt ist Stil, C | Gemini hat recht | kalle_1.png, tippen 2: kein Bildfehler, läuft als Wartegeste | Urteil teilweise, Prio B→C |
| 1158 | Griffenden der Stäbchen, Bissen am Mund | Gemini hat recht | rebellin.png, essen 2 (4x): Nudeln hängen vom Mund zum Karton, die Stäbchenenden zeigen nach rechts oben. | Urteil falsch, nicht umsetzen |
| 1131 | Karte schon in Bild 1, ragt in 2 in den Grund | Gemini hat recht | herr_vier_1.png, karte_reichen 1 und 2 (4x): In 1 ist eine umrandete Karte an der vorderen Hand vor der Schürze. In 2 ragt die Karte über den Körperrand hinaus. | Urteil falsch, nicht umsetzen |
| 1137 | Mappenarm nimmt die Brille ab, Korrektur widerspricht der Anatomie | Tabelle bleibt | schmidt_1.png, brille_ab 0 und 1 (3x): Der Arm, der in 0 die Mappe hält, hängt in 1 leer an der Hüfte. Der andere Arm hebt die Brille. Die Mappe verschwindet also, und Bild 4 hält die Brille, die in der Variante fehlt. | Urteil berechtigt |
| 1145 | Kein werkzeugloser Zustand, Verkürzung | Gemini hat recht | aus anderem Grund: `fangen` wird nie aufgerufen. Dieselben Bilder laufen in `kater_halten` (welt_3.gd:1603), dazu gibt es schon Nr 1107. | Urteil falsch, nicht umsetzen, Verweis auf 1107 |
| 1125 | Bild 3 ist die Zwischenpose, nicht umsetzen; neues Bild wäre M | teilweise | frau_regenschirm.png, schimpfen: Von 0 nach 3 schwingt der Schirm in 140 ms von oben an den Boden, dabei dreht sich der Körper und der Stiefel steht anders. Bild 3 ist kein Zwischenbild. Aufwand M stimmt. | Aufwand M, C bleibt |
| 1139 | Verkürzung, nicht umsetzen, M bis L | teilweise | orakel_oma_1.png: Das große Blech fällt in vier Reihen weg, haende_falten läuft als Wartegeste immer wieder. Bei den einhändigen Gesten stirn und zum_regal kann die zweite Hand das Blech behalten. | Aufwand M, C bleibt |
| 1138 | Kurze Gags, Verkürzung | Gemini hat recht | klon.png, hausschuh 1 bis 2 (Hände in die Hüften) und werfen 1 bis 5: kurze Gag-Posen | Geschmack, nicht umsetzen |
| 1133 | Leere Hände gewollt, Kelle am Band springt auch | Gemini hat recht | herr_vier_1.png, haende_zeigen 1 und 2 | Geschmack, nicht umsetzen |
| 1134 | Zettel lesbar, wie 1133 | Gemini hat recht | herr_vier_2.png, zettel_lesen 1: Der umrandete Zettel ist an den Händen zu erkennen. | Geschmack, nicht umsetzen |
| 1146 | Tüte liest sich als Kekse | Gemini hat recht | morphaeus_1.png, kekse_reichen 2 | Geschmack, nicht umsetzen |
| 1151 | Druck endet sinnvoll vor Übergabe | Tabelle bleibt | welt_3.gd: drucken ist eine vor-Geste zu PIEP_PIE_0170. Danach steht Piepsi sofort ohne Blatt da, zwei weitere Zeilen laufen, erst dann kommt die Morsetabelle ins Inventar. Das Blatt verschwindet also sichtbar. | Urteil berechtigt |
| 1148 | Aufwand M statt S | Gemini hat recht | mutti.png: vier große Bilder, Palette und Blütenmuster müssen abgeglichen werden | Aufwand M |

## Lücken

| Durchgang | Lücke laut Gemini | Verbleib | Beleg |
| :--- | :--- | :--- | :--- |
| C | hofkater · schwanz_zucken 1 bis 3: zwei Schwänze | verworfen | hofkater.png (3x): Es gibt nur einen Schwanz. Die Spitze des Schwanzes, der um die Pfoten liegt, zuckt rechts vor den Pfoten hoch und ist mit dem Bogen am Boden verbunden. Hinter dem Rücken richtet sich kein Schwanz auf. |
| C | faehrmann · gaehnen 2: Hut verschwindet | verworfen | faehrmann_1.png, gaehnen 1 und 2 (4x): In 2 hängt der Hut nach hinten über Nacken und Rücken, als helle Form hinter dem Kopf. |
| D | schmidt · rede_geste 1 bis 2: Mappe schwebt ohne Hand | verworfen | schmidt_1.png, rede_geste (3x): Die Hand an der Hüfte hält die Mappe in allen Bildern, gezeigt wird mit dem anderen Arm. |
| D | schmidt · fliege 2: Mappe verschwindet | verworfen | schmidt_1.png, fliege 1 und 2 (3x): Die Mappe klemmt in 1 und 2 unter dem Arm vor der Brust und ist in beiden Bildern zu sehen. |
| D | morphaeus · schulterzucken 1: Schild schwebt | verworfen | morphaeus_2.png, schulterzucken 1 (3x): Eine Hand hält das Schild am Rand, die andere Hand zeigt die offene Handfläche. |

---

# Abgleich EF: Geminis Gegenprüfung der Animationsbefunde, Welt 4 (E1, E2) und Finale (F)

Geprüft am 12.12.2026 an den Spielblättern in `game/grafik/figuren` (seit den Bögen vom 11.12. unverändert, letzter Grafik-Commit 10.12.) und im Code von `max-against-the-world` (nur gelesen). Messungen mit Pillow im Scratchpad.

## Kurzfazit

Gemini liegt in E und F überwiegend richtig: 80 von 93 Abweichungen halten der Prüfung stand, vor allem bei den zu hohen B-Prioritäten im Finale und bei den gehaltenen 2-Bild-Gesten. Geminis Vermutung zu den geerbten `max_kaesemann`-Reihen stimmt und reicht weiter, als Gemini annahm. Der Käsemann ist nur im Comic-Kanal ab R10 aktiv (`welt_4.gd:792–800`), und 44 der 73 Käsemann-Zeilen standen zur Umsetzung, obwohl ihre Bewegungen dort nie laufen. Gemini irrt bei der Hühnerdose des Sitcom-Vaters (es gibt kein eigenes Flugobjekt), beim Moppausschnitt (der Bogen schneidet ab, das Spielblatt hat Platz) und bei zwei Lücken (Zombie verbeugt sich doch, Zeldinas Bild 0 ist mit S identisch). Den Fehler im Jackett von Gerd Glück hat Gemini unterschätzt: Auch die Bilder 2 haben viele kleine Löcher.

## Zählung

| | Anzahl |
| :--- | ---: |
| Abweichungen Geminis gesamt (E1 31, E2 37, F 25) | 93 |
| Gemini hat recht | 80 |
| teilweise | 11 |
| Tabelle bleibt | 2 |
| Lücken übernommen (3 neue Zeilen, 1 in Nr 1194 ergänzt) | 4 |
| Lücken verworfen | 3 |
| Zusätzlich aus der Repo-Prüfung: Zeilen ohne Gemini-Abweichung auf „nicht umsetzen“ | 17 |
| Zusätzlich ergänzt (Zusammenfassungen, Hinweise): 1194, 1216, 1272, 1275, 1380 | 5 |

`aenderungen_EF.csv`: 360 Zellenänderungen an 115 Nr und 3 neue Zeilen. Alle Alt-Werte sind per Skript gegen ALLE_FUNDE.csv geprüft (360 von 360 stimmen).

## Spiel-Repo: Welche Käsemann-Reihen laufen?

`max_kaesemann` ist kein eigenes Blatt. `tools/grafik_w4/kaesemann.py` legt Maske und Umhang über jedes Bild von `max.png`, deshalb hat der Käsemann alle Bewegungen von Max. Er wird nur über `_bildvarianten` gesetzt, wenn der Raum in `COMIC_KANAL` (kapitolis, fondue_fabrik, werbespot_set) liegt, R10 gelöst ist und `W4_KAESEMANN_ABGELEGT` fehlt.

- **Laufen als Käsemann:** idle, talk (Mundstufen), talk_hand (Comic-Zeilen in `gesten_einsatz.gd:531–535`), walk, gehen_hinten/gehen_vorn (als walk_u/walk_d, `cq_figur.gd:635`), aufheben/benutzen (`spiel.gd:1223`), gaehnen und kopf_kratzen (Wartegesten ohne Abschnittsfilter, `gesten_einsatz.gd:594`), heldenpose, erklaeren, werfen, maske_ab (`gesten_welt_4.gd:81–85`), erstarren (Werbespot), lichtroehre_schwingen (Kapitolis), fernbedienung_druecken.
- **Laufen nie als Käsemann:** walk_alt (kein Aufruf), voran (kein Aufruf), ruhe_gemalt (nur Werkzeugquelle), treppe_walk und treppe_ab_walk (nur Räume mit `stufen`, das hat nur der Prolog), fallen, melken, barfuss, speer, heisser_sand, diskus, katapult, wackeln, bohne, wenden, kochloeffel, kapsel_*, zeitlupe, tippen, gezogen, aufrappeln, landung, sneaker, pfuetze*, hexenschuss*, gedankentrick, code_sicht, handy, stempel_ansehen, portalgeraet, mit_*, vom_boden_aufstehen, vom_sofa_aufstehen, hinsetzen, hinknien_*, kopf_schuetteln, fernbedienung_schuetteln, suchlauf, lichtroehre_heben und die übrigen Gesten aus Prolog bis Welt 3 und Finale.
- **Weitere Platzhalter in E/F:** `wonder_wilma · joggen` läuft nie. Wilma hat keinen `laufen_zu`, joggen ist nur ihr Ersatzgang (`cq_figur.gd:584`). Alle anderen Gänge in E/F laufen wirklich: Kommissar, Hyäne, Sitcom-Vater, Gepard (rennen), Dr. Werbepause (rennen), Zeldina, Oma, Mutter und Modell 0815.

Folge: 27 Gemini-Abweichungen und 17 Zeilen, denen Gemini zustimmt, gehen auf „nicht umsetzen“, mit Verweis auf die Code-Stelle. Körperfehler, die auch in `max.png` stecken, gehören zur max-Zeile; ein neu erzeugter Käsemann übernimmt die Korrektur.

## Schlussurteil-Top-10: Was davon E und F betrifft

| Top-10 (Release) | Ergebnis hier |
| :--- | :--- |
| 1 · Nr 1258 Cape in gehen_hinten | bestätigt, B, M. Die Füße stimmen. Der Umhang fehlt in allen acht Rückenbildern; die Korrektur gehört in den Generator. |
| 2 · Nr 1291 mit 1292 | bestätigt, beide B. In erklaeren 1 sitzt zusätzlich die Maske auf der Stirn; voran wird nie aufgerufen. |
| 3 · Nr 1199 Kommissar walk | bestätigt, B, M |
| 4 · Nr 1196 mit 1194 Gerd Glück | bestätigt und erweitert: in 1194 zusammengefasst, dazu preisschild; auch die Bilder 2 haben 73 bis 82 Löcher |
| 5 · Nr 1217 mit 1298 Sitcom-Vater walk | 1217 bestätigt, M. 1298 bleibt eigene Zeile (anderer Fehler), wird aber im selben Arbeitsgang erledigt |
| 6 · Nr 1236 Fledermann kopfüber | bestätigt, C → B, M |
| 10 · Nr 1348 mit 1349 Modell 0815 wischen | 1348 bleibt wie in der Tabelle (der Mopp passt nach dem Verschieben ins Spielblatt), 1349 mit Geminis Korrektur |

## Abweichungen E1 (welt-4, Bögen dr_werbepause_1 bis max_kaesemann_1)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1236 | sofort, B, M | recht | reden_finger 1 und laken_werfen 1: Kopf rund 40 px höher, Gesicht rötlich ohne Monokel, Körper kürzer, 550 ms | Urteil berechtigt, Prio B, Aufwand M, Korrektur ergänzt |
| 1223 | Megafon fehlt in 1, 2 um 180° gedreht, 2 spiegeln | recht | handy_nehmen 1 ohne Megafon, 2 nach rechts mit Megafon an der Hüfte; die Tabellenkorrektur verschiebt den Bruch nur | Urteil teilweise, Prio B, Korrektur ersetzt |
| 1201 | Kapuzen-Korrektur erzeugt Sprung 5→6, M | teilweise | fallen läuft nie als Käsemann (Dorfplatz, `welt_2.gd:1747`) | nicht umsetzen, Urteil teilweise |
| 1202 | Schleife auf 5–7 begrenzen | teilweise | melken nur an der Schmiede-Ziege in Welt 1 | nicht umsetzen |
| 1230 | Manuskript sichtbar | recht | fluestern 1: weiße Mappe unter dem Arm | Urteil falsch, nicht umsetzen |
| 1252 | roter Fleck ist der Mund | recht | talk 1–3 vergrößert: rote Öffnung ersetzt den linken Mundstrich aus 0; keine eigenen Mundbilder (`mund/figuren.json`: nur „zu“) | Urteil falsch, nicht umsetzen |
| 1228 | Abfolge 1, 0, 2, 3 | recht | 0 kleine Blase, 1 keine, 2 große, 3 Hand | Urteil teilweise, neue Abfolge 1×8, 0×6, 2×4, 3×6 |
| 1227 | nicht einzeln, mit 1187 | recht | rennen 0–7: Oberkörper starrer Block | nicht umsetzen, Verweis auf 1187 |
| 1190 | 2-Bild-Halten normal | teilweise | Laken verschwindet bei 1→0. Kein Flugobjekt, das Prop erscheint über `W4_LAKEN_GEWORFEN` (`welt_4.gd:2139`) | Urteil teilweise, Prio C, mit 1236 |
| 1200 | Cartoon-Sprung, C, M | recht | sprung_krone 1–3 gleiche Silhouette, 3 nur 100 ms | Prio C, Aufwand M |
| 1203 | walk_alt nicht umsetzen | recht | kein Aufruf in game/ | nicht umsetzen |
| 1196 | mit 1194 zusammenführen | recht | praesentieren 1: 23 eingeschlossene Löcher | nicht umsetzen → 1194; 1194 erweitert, M |
| 1242 | blister falsch, praesentieren springt | teilweise | blister: Etikett bleibt an der Hüfte. praesentieren 1/2: **zwei** Etiketten zugleich | Urteil teilweise, Ort und Korrektur angepasst |
| 1256 | Profil verdeckt den Arm | recht | gaehnen 2–5 | Urteil falsch, nicht umsetzen |
| 1316 | Befund falsch | teilweise | kichern 7 = S; ploppen 7 mit leicht kleineren Augen | Urteil teilweise (bleibt nicht umsetzen) |
| 1224, 1225, 1246, 1247 | gewollte 2-Bild-Gesten | recht | jeweils 1 gehalten, lesbar | Geschmack, nicht umsetzen |
| 1255 | Hocke genügt | recht | aufheben 3: Hand knapp über den Schuhspitzen | Geschmack, nicht umsetzen (Umhang als neue Zeile) |
| 1249 | keine Ortsbewegung | recht | abfuehren ist „mit“, der Weg läuft mit walk (`welt_4.gd:1781–1796`) | Urteil falsch, nicht umsetzen |
| 1250 | Unterschied gering | recht | walk 3/7 wenige px | nicht umsetzen, nach 1199 prüfen |
| 1187, 1199, 1198, 1193, 1188 | Aufwand M | recht | 8-Bild-Zyklen bzw. drei Ganzkörperposen | Aufwand M, Verweise ergänzt |
| 1245 | seufzen 2 auch, M | recht | seufzen 2 = 1 (langer Mantel, braune Schuhe) | Aufwand M, Korrektur ergänzt |
| 1253 | Aufwand M, mit 1254 | teilweise | barfuss läuft nur in `welt_2.gd:1820` | nicht umsetzen |
| 1254 | nicht umsetzen | recht | wie 1253 | nicht umsetzen |
| 1244 | Comic-Schnitt | recht | lachen 2→3 | Geschmack, nicht umsetzen |

## Abweichungen E2 (welt-4, Bögen max_kaesemann_10 bis zombie)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1258 | Füße richtig, Cape fehlt, B | recht | gehen_hinten 3/7 sind gespiegelte Durchgänge; der Umhang ist nur ein Streifen links am Bein | Urteil teilweise, Prio B, M, Korrektur im Generator |
| 1291 | Kostümbruch S→Aktion, B | recht | heldenpose 1, erklaeren 1–2, maske_ab, werfen sind Dreiviertelzeichnungen mit Kragen; erklaeren 1 mit Maske auf der Stirn | Prio B, M, Befund und Korrektur ergänzt |
| 1292 | B, kein Rückwechsel zu S | recht | maske_ab ist „bleibt“, danach Kanalwechsel (`gesten_welt_4.gd:85`) | Urteil teilweise, Prio B |
| 1340 | wie 1216, B | recht | reden_huefte 1 mit großen Flecken | in 1216 aufgenommen |
| 1297 | in 1216 | recht | gleiches Bild augen_verdrehen 2 | nicht umsetzen → 1216 |
| 1218 | Szenenübergabe an Huhn-Sprite | **Tabelle bleibt** | Kein Flugobjekt, keine Variante ohne Dose; nach „mit“ steht der Vater wieder mit Dose da, obwohl sie zerspringt (`welt_4.gd:1624–1643`) | Urteil berechtigt, M, Korrektur: Variante ohne Dose ab R3 |
| 1222 | ganze Pose verschieben | recht | gebückte Pose 25–30 px rechts vom Sitzpunkt | Korrektur ersetzt |
| 1220 | Aufwand M | teilweise | joggen läuft nie (Wilma ohne `laufen_zu`) | nicht umsetzen |
| 1217 | M, mit 1298 | recht | Querkante und Pantoffelreste in allen 8 Bildern | Aufwand M |
| 1298 | doppelt zu 1217 | teilweise | anderer Fehler (Gleiten, Huhn) in derselben Reihe | bleibt C, im selben Arbeitsgang |
| 1206, 1211, 1212, 1267, 1268, 1281, 1285, 1286, 1266, 1269, 1270 | geerbt oder falsch, nicht umsetzen | recht | laufen nie als Käsemann (Code-Stellen in der CSV) | nicht umsetzen |
| 1204, 1205, 1208, 1209, 1213 | erst Nutzung prüfen, sonst B, M | recht | Nutzung geprüft: läuft nie als Käsemann | nicht umsetzen |
| 1257, 1271, 1278, 1283, 1290 | mit der Hauptzeile zusammenfassen | recht | Hauptzeilen fallen weg, diese ebenso | nicht umsetzen |
| 1215 | M, mit 1290 | teilweise | Treppengang nur im Prolog (`prolog.yaml:74`) | nicht umsetzen |
| 1302 | 2-Bild-Comicstruktur | recht | zurueckschweben wie gaehnen und salutieren | Geschmack, nicht umsetzen |
| 1262 | 4→0 kein Sprung, Bild 1 einfügen | teilweise | Die Abfolge ohne Bild 1 ist Absicht (`tools/nacharbeit/folgen_animationspruefung.py`); talk ist die Mundreihe | Urteil falsch, nicht umsetzen |
| 1288 | mit 1293, M | recht | gleiche Schuhe und Bündchen | Aufwand M |
| 1293 | in 1288 | recht | doppelt | nicht umsetzen → 1288 |
| 1311 | mit 1222 abstimmen | recht | nur der Sitzsprung überschneidet sich | Hinweis ergänzt |

## Abweichungen F (finale)

| Nr | Gemini sagt | Mein Urteil | Beleg | Änderung an der Tabelle |
| :--- | :--- | :--- | :--- | :--- |
| 1371 | sofort, B | recht | rede_geste 1: beiger Fleck auf der Kopffront, 600 ms | Prio B |
| 1357 | Rücksprung auf 1 erzeugt Fehler | recht | 1 zeigt Zielgesicht und Querstrich (Nr 1409) | Urteil teilweise, Abfolge ersetzt |
| 1348 | Verschieben schneidet Mopp ab | **Tabelle bleibt** | Zelle 166 px, Mopp in wischen 0 endet bei x 137, nach +25 px bei 162; der Rand liegt nur im Bogen | Urteil berechtigt, sonst unverändert |
| 1349 | Stielrichtung falsch | recht | wischen 0: Klaue rechts oberhalb des Stiels, Verlängerung nach links oben liefe in den Körper | Urteil teilweise, Korrektur ersetzt |
| 1360 | Vergleich mit Oma falsch, C | recht | oma walk: Arm und Tasche ebenfalls starr | teilweise, Prio C, M |
| 1352 | Aufwand M | recht | Stiefel in 6–8 Bildern | M, Prüfpunkt aus 1367 |
| 1364 | 2 px reichen nicht, M | recht | Dutt im ganzen Gang 4–5 px tiefer als S | teilweise, M, Korrektur ersetzt |
| 1356, 1353, 1370, 1358, 1359, 1361, 1362, 1363, 1365, 1366, 1373, 1374, 1392 | B zu streng, C | recht | kurze Haltezeiten (95–240 ms), 2-Bild-Posen, ruhiger Oberkörper wie bei allen Menschen im Finale | teilweise, Prio C, wo nötig M |
| 1391 | nicht umsetzen | teilweise | Naht glättet sich in 160 ms; bleibt als Feinschliff | teilweise, Prio C |
| 1367 | in 1352 | recht | Codex selbst ungesichert | nicht umsetzen → 1352 |
| 1378, 1379 | gewollte 2-Bild-Gesten | recht | zettel_hinhalten 1, durchatmen 1 lesbar | Geschmack, nicht umsetzen |
| 1381 | doppelt zu 1380 | recht | gleicher Saumsprung auf oma_2 | nicht umsetzen → 1380, 1380 um gabel erweitert |

## Lücken

| Durchgang | Lücke | Verbleib | Beleg |
| :--- | :--- | :--- | :--- |
| E1 | dr_werbepause ausrutschen, Positionssprung | **neue Zeile**, B, teilweise bestätigt | Weiter Sprung nach rechts stimmt nicht. Tatsächlich kehrt sich die Fallrichtung um: in 1 Kopf rechts oben, in 2 Kopf links unten. Korrektur: 2 spiegeln, mit Nr 1185 |
| E1 | max_kaesemann aufheben 3, Cape verschwindet | **neue Zeile**, B | Umhang in 3 nur ein schmaler Rest unter dem Gesäß; aufheben läuft bei jedem Bodenfund (`spiel.gd:1223`) |
| E1 | gerd_glueck preisschild, Textur und Mikrofon | **in Nr 1194 ergänzt** | Textur: transparente Löcher (75 in Bild 2). Mikrofon: falsch, es bleibt in 1 und 2 unten in der Hand |
| E2 | zombie verbeugen, keine Verbeugung | verworfen | Kopf und Schultern sinken bis Bild 4 um 20 px nach vorn; die Verbeugung ist lesbar, Nr 1347 deckt die Handdetails |
| E2 | wonder_wilma seil_schwingen, zwei Seile | **neue Zeile**, B | Aufgerolltes Seil bleibt in 1–4 in der linken Hand, während rechts das Lasso kreist; Nr 1305 nennt nur die Schlaufenbahn |
| E2 | max_kaesemann_7, Kostüm fehlt in landung bis pfuetze_sprung | verworfen | Diese Reihen laufen nie als Käsemann (Welt 2 und 3) |
| F | zeldina_finale zauberstab_einsetzen, Bild 0 versetzt | verworfen | Bild 0 ist pixelgleich mit S (gleiche Bounding Box 13–113, gleiche Pixelzahl 8447); der Versatz liegt nur im Bogen |
