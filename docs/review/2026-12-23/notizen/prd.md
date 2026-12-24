# Prüfer prd: Animationen der PRs 158, 159, 160 (Review 23.12.2026)

- Geprüfte Stände: PR 158 = 528507b5, PR 159 = 1ffc36c5, PR 160 = b4d6789c. Mit `git ls-remote` am 23.12.2026 nachgesehen: alle drei unverändert.
- 53 Animationen: PR 158 21 (leonidas 1, loewe 1, maklerin 1, max 9, max_kaesemann 9), PR 159 10 (max), PR 160 22 (max 10, max_kaesemann 12).
- Urteile Sprite: sauber 4, brauchbar 38, schwach 11. Bewegung: rund 21, brauchbar 29, schwach 3. Gegen main: besser 47, gleich 6, schlechter 0.
  - PR 158: Sprite sauber 3, brauchbar 14, schwach 4; Bewegung rund 9, brauchbar 12; besser 20, gleich 1.
  - PR 159: Sprite sauber 1, brauchbar 6, schwach 3; Bewegung rund 3, brauchbar 7; besser 8, gleich 2.
  - PR 160: Sprite brauchbar 18, schwach 4; Bewegung rund 9, brauchbar 10, schwach 3; besser 19, gleich 3.
- Kurz: Die neuen Gesten sind flüssiger und fast alle besser als main (mehr Zwischenbilder, enden im Stand, Körper im Strich des Stands). Was Sebastian stört, ist im heutigen Stand noch da: Der Pulli wechselt bei fast jeder Geste den Schnitt (auch beim Kopfschütteln in PR 158), Hände sind oft Zacken oder fehlen, Gegenstände sind kaum zu erkennen. Mimik ist dort gut, wo nur das Gesicht sich ändert (kaugummi, hexenschuss, gedankentrick), und schlecht, wo eine Hand davor liegt (code_sicht).
- 9 Funde (R6-PR-401 bis 409): 6 wichtig, 3 kosmetisch.
- Nicht geprüft: siehe Ende der Notiz (kein Godot, Raum nur aus den Aufnahmen, Leonidas ohne Raum).

## Wie geprüft

- Je Animation eine eigene Ansicht aus `werkzeuge/prd_zoom.py`: Stand-Bild (idle auf main) daneben jede verschiedene Zelle der Folge, Oberkörper 3-fach, ganze Figur 1-fach, dazu die Zellen von main und die Zeilen „Raum“ und „Raum ganz“ aus dem Prüfblatt. Bei den Gesten in der Hocke die ganze Figur 2-fach.
- Hände und Gesicht einzelner Bilder 5-fach (`werkzeuge/prd_detail.py`).
- Käsemann gegen Max gerechnet und angesehen (`werkzeuge/prd_kaese.py`): Brille und Umhang sind eine Auflage auf Max' Bildern.
- Pulli gegen den Stand gerechnet (`werkzeuge/prd_pulli.py`: Rückenseite und Saum, 35×80 Bildpunkte).
- Belege unter `belege/prd/`: je Urteil „schwach“ ein GIF in Spieltempo (main links, PR rechts, auf die Figur beschnitten, `werkzeuge/prd_beleg.py`) und das verkleinerte Prüfblatt; für die Käsemann-Fassungen von code_sicht, haende_ansehen, fernbedienung_schuetteln und tippen gelten die Belege von max (gleiche Bilder mit Brille und Umhang).
- „Bild N“ meint in dieser Notiz das N-te Bild der Folge (ab 0), in dem die Zelle zum ersten Mal vorkommt. Bewegung aus Einzelbildern, Ablauf der Folge und Zeiten beurteilt, Raum aus den Aufnahmen der Prüfblätter. Kein Godot gestartet.

## PR 158 (528507b5), Paket 11: 21 Animationen

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz (was genau, in welchem Bild) |
|---|---|---|---|---|---|
| leonidas / pfeife_drehen (andere Fassung in PR 168) | brauchbar | brauchbar | besser | nicht geprüft (Leonidas steht bei x 960 außerhalb der Aufnahme) | 11 statt 3 Zellen: linke Hand löst sich von der Hüfte (Bild 3 bis 5 Faust), greift in Bild 6 die Pfeife (Hand und Band dort ein Knäuel), hält sie ab Bild 8 neben das Gesicht, drei Bilder Drehung (8 bis 10), dann 12 Bilder Standbild (1,4 s) und derselbe Weg zurück; die Sandalen sind die alten, die Korrektur aus PR 168 fehlt. Beste Fassung: diese (PR 168 hat nur ein Standbild, siehe prc R6-PR-304). |
| loewe / schnauben | sauber | rund | besser | in Ordnung (Savanne, Skala 0,69, liegt am Felsen) | 6 statt 2 Zellen: Schwanz rollt sich ein (Bild 3) und stellt sich auf (4 bis 6), Kopf senkt sich um 5 Bildpunkte, Schnaubwolke in Bild 5 und 6; Wolke in Fellfarbe, sonst nichts auszusetzen. |
| maklerin / notieren | brauchbar | brauchbar | besser | Größe passt; steht in der Aufnahme am rechten Bildrand, halb angeschnitten | 11 statt 4 Zellen: Brille richten (0, 14), Stift heben (1, 13), schreiben (6 bis 12); in den Schreibbildern 6 bis 12 schrumpft das Klemmbrett auf etwa zwei Drittel und der Kopf ist anders gezeichnet, in 7, 9, 13, 14 steht die Schulter als Spitze ab; Einstieg aus dem Stand springt direkt in die Brillenpose (755 Bildpunkte). |
| max / code_sicht | **schwach** | brauchbar | besser | in Ordnung (Unterstadt, Skala 0,90) | Hand und Brille am Gesicht sind in Bild 6 bis 20 ein dunkles Knäuel (kein Auge, keine Finger, nur eine Faust an der Nase); Bild 21 zeigt das Gesicht ohne Hand mit zerlaufener Augenpartie (gepunktete Reste statt Auge); in Bild 4, 23 und 24 endet der Ärmel ohne Hand, in 5 und 22 ist die Hand ein Klumpen mit drei Zacken; Pulli ab Bild 3 mit Saumband (R6-PR-401). |
| max / erstarren | brauchbar | brauchbar | besser | in Ordnung (Testbild, Skala 0,84) | Mund auf und Auge groß in Bild 2 und 4, danach 2 s fast still (Bild 6 und 9 wechseln, Unterschied ein paar Bildpunkte), der Schreck ist kaum zu sehen; Pulli ab Bild 5 mit Saumband und gestrecktem Ärmel. |
| max / gedankentrick | brauchbar | rund | besser | in Ordnung (Unterstadt) | Arm streckt sich nach vorn, offene Hand wippt (Bild 11 bis 19), Augen schmal: gut lesbar; Hand in Bild 5 bis 7 mit dünnen Zacken, ab 8 vier Finger erkennbar; Pulli ab Bild 4 mit Saumband, Kapuze kleiner. |
| max / haende_ansehen | **schwach** | brauchbar | besser | in Ordnung (Testbild) | Beide Hände sind in Bild 9 bis 26 Zeigefinger und Daumen als dünne Striche (wie zwei Fingerpistolen), in Bild 5 bis 8 dreizackige Krallen; Handflächen sieht man nie, die Geste liest sich als „zeigt nach vorn“, nicht als „betrachtet seine Hände“; Blick geht nach unten, Blinzeln in Bild 26 ist gut. |
| max / hexenschuss | brauchbar | brauchbar | besser | in Ordnung (Unterstadt) | Arm in die Hüfte, Ellbogen nach hinten, Gesicht verzieht sich (Augen zu ab Bild 6, Zähne in 7 bis 17, böser Blick 27 bis 33): Mimik gut; die Hand sitzt aber vorn an der Hüfte (dreizackige Kralle, Bild 7 bis 32), nicht am Rücken, und der Ellbogen macht den Oberkörper anderthalbmal so breit wie im Stand. |
| max / hinknien_tasse | brauchbar | rund | besser | in Ordnung (Dachboden, Skala 0,94, hockt neben Opa) | 12 statt 4 Zellen, weicher Weg in die Hocke; Bild 3 zeigt die Hand als gestreifte Kralle vor dem Knie; in der Hocke (4 bis 12) ist der Kopf im Halbprofil mit großen Augen gezeichnet, anderer Strich als der Stand; Tasse weiß, klein, bleibt gleich. |
| max / hochhalten | brauchbar | rund | besser | in Ordnung (Nil-Delta, Skala 0,93) | Sauberer Bogen nach oben, 1 s halten, zurück, Mund geht beim Halten auf; der Gegenstand ist ein hautfarbener Klotz mit dunklem Rand (keine eigene Farbe, kein Henkel) und steht im Spiel für Goldsack (`welt_2.gd:3079`), Tasse und Energiezelle (`gesten_welt_3.gd:56`, `:85`); Hand am Klotz in Ordnung. |
| max / kaugummi | sauber | rund | besser | in Ordnung (Nil-Delta) | Körper bleibt Bild für Bild der Stand, nur Mund und Blase ändern sich; Blase wächst in 13 Stufen, 1 s halten, wird wieder eingesogen; endet jetzt im Stand (main: 1488 Bildpunkte Sprung). |
| max / kopf_schuetteln | brauchbar | brauchbar | besser | in Ordnung (Dachboden) | **Pulli wechselt weiterhin den Stil**: ab Bild 3 breiter Saum mit Band, kleinere Kapuze, dünnere Innenlinien, bis Bild 31 (31 von 37 Bildern); Hand in Bild 5 bis 7 ein Knoten, ab 8 offene Hand mit vier Fingern; der Kopf dreht nur um 4 Bildpunkte (Bild 11 bis 15), lesbar ist „winkt ab, Augen zu“. |
| max_kaesemann / code_sicht | **schwach** | brauchbar | besser | in Ordnung | Wie max; die gelbe Brille liegt unter der Hand, Bild 21 ist auch hier zerlaufen. |
| max_kaesemann / erstarren | brauchbar | brauchbar | besser | in Ordnung | Wie max; Brille und Umhang in allen Zellen. |
| max_kaesemann / gedankentrick | brauchbar | rund | besser | in Ordnung | Wie max; Umhang bleibt stehen. |
| max_kaesemann / haende_ansehen | **schwach** | brauchbar | besser | in Ordnung | Wie max (Hände). |
| max_kaesemann / hexenschuss | brauchbar | brauchbar | besser | in Ordnung | Wie max; Ellbogen liegt richtig vor dem Umhang. |
| max_kaesemann / hinknien_tasse | brauchbar | rund | gleich | in Ordnung (Dachboden) | Umhang schrumpft in Bild 3 zu einem Fetzen und fehlt in der Hocke ganz (Bild 4 bis 12, 25 von 33 Bildern); auf main war er auch nur ein Fetzen; die Brille sitzt in Bild 4 bis 8 jedes Mal etwas anders (R6-PR-405). |
| max_kaesemann / hochhalten | brauchbar | rund | besser | in Ordnung | Wie max. |
| max_kaesemann / kaugummi | sauber | rund | besser | in Ordnung | Wie max. |
| max_kaesemann / kopf_schuetteln | brauchbar | brauchbar | besser | in Ordnung | Wie max. |

Abgleich max gegen max_kaesemann in PR 158: dieselben neun Gesten in beiden Blättern, gleiche Folgen und Zeiten, Brille und Umhang in jeder Zelle vorhanden. Keine Geste nur in einem der beiden Blätter geändert.

## PR 159 (1ffc36c5), Paket 12: 10 Animationen (nur Blatt max)

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz (was genau, in welchem Bild) |
|---|---|---|---|---|---|
| max / lichtroehre_heben | brauchbar | brauchbar | besser | in Ordnung (Testbild, Skala 0,84) | Körper jetzt im Stand-Strich (main: fremder Max, Röhre über dem Kopf); die Röhre ist ein 2 Bildpunkte dünner hellblauer Strich ohne Schein, kommt in Bild 1 unter dem Ärmel hervor und liest sich eher als Stab; oben (Bild 5) wird sie nur 3 Bilder gehalten (0,24 s), die ganze Geste dauert 1,04 s. |
| max / mit_drachenei | **schwach** | brauchbar | gleich (Körper besser, Hände schlechter) | gleiche Stelle wie mit_kornsack (Dachboden, Skala 0,94); Aufnahme nicht einzeln angesehen | Endbild 5 wird die ganze Ankunft über gehalten: Die vordere Hand ist eine Gabel aus drei dünnen Strichen unter dem Ei, die hintere Hand hängt rechts vom Ei in der Luft und berührt es nicht; am Ei unten rechts orange Fetzen (Bild 1 bis 5); in Bild 1 und 2 ist das Ei erst halb so groß und wächst aus dem Bauch heraus; main hält das Ei mit beiden Händen sauber, dort ist aber der ganze Max anders gezeichnet. |
| max / mit_energiezelle | **schwach** | brauchbar | gleich (Körper besser, Gegenstand schlechter) | wie mit_kornsack; Aufnahme nicht einzeln angesehen | Die Energiezelle ist ein kleiner orangefarbener Becher (oben breiter, heller Rand) auf einer Gabelhand; auf main ist sie ein Zylinder mit dunklen Kappen und blauem Leuchten; in PR 158 `hochhalten` steht für dieselbe Zelle ein hautfarbener Klotz (R6-PR-404). |
| max / mit_kornsack | brauchbar | brauchbar | besser | in Ordnung (Dachboden, Skala 0,94, neben Opa) | Vier neue Zwischenbilder: Sack hängt an der Hand (Bild 1), vor dem Bauch (2), dann in einem Schritt über der Schulter (3 bis 5); in Bild 3 wird aus einem Sack ein Doppelsack (einer auf der Schulter, einer vorn) und die Beine springen vom Stand in die Schrittstellung; Endbild ist das alte von main. |
| max / nudeln | **schwach** | brauchbar | besser (8 statt 4 Zellen), Stil wie main | in Ordnung (Unterstadt, Skala 0,90) | Als einzige Geste des Pakets noch im alten Strich: Bild 3 bis 11 (21 von 26 Bildern) ohne dunkle Kontur am Pulli (Linien in Dunkelblau statt Schwarz, 706 statt 166 Punkte), Pulli schattiert, Kopf und Auge anders, flache Schuhe; Sprung beim Wechsel vom Stand; Schale ist in Bild 5 bis 8 ein dunkler Klumpen und ab 9 eine helle Schale; in Bild 8 ein roter Punkt an der Schläfe; Gesicht in Bild 9 und 11 breiter. |
| max / pastille | brauchbar | rund | besser | in Ordnung (Unterstadt) | Rote Pastille liegt in Bild 4 bis 8 gut lesbar auf der flachen Hand, geht in 9 bis 11 zum Mund und kommt wieder mit zurück; Hand in Bild 3 ein Klumpen, in 9 bis 16 gespreizte dünne Finger; Kommentar im Code nennt eine blaue und eine rote Pastille, zu sehen ist nur die rote. |
| max / regen_wischen | brauchbar | rund | besser | in Ordnung (Unterstadt) | Unterarm wischt zweimal übers Gesicht, Augen zu in Bild 5 und 20, gut lesbar; in Bild 2, 3, 4 und 21 endet der Ärmel in einem eckigen Stumpf ohne Hand, in Bild 6 bis 10 sitzt die Hand als kleiner Klumpen hinter dem Ohr. |
| max / ruecken_halten | brauchbar | brauchbar | besser | in Ordnung (Dachboden, Skala 0,94) | Dieselben Bilder wie `hexenschuss` aus PR 158 in anderem Ablauf: Mimik gut (Zähne in 4 bis 9, böser Blick 21 bis 26), aber die Hand liegt vorn an der Hüfte (dreizackige Kralle), nicht am Rücken. |
| max / schlucken | sauber | brauchbar | besser | in Ordnung (Unterstadt) | Körper bleibt der Stand; Kopf hebt sich um 1 Bildpunkt, am Hals ein 2 Bildpunkte großer Höcker (Bild 5 und 6), Blinzeln in Bild 14; sauber, aber im Raum kaum zu sehen, der Mund bleibt zu. |
| max / stempel_ansehen | brauchbar | rund | besser | in Ordnung (Unterstadt) | Hand hebt sich vors Gesicht, Blinzeln in Bild 13; der Stempel ist ein blauer Punkt von 2×2 Bildpunkten in der Hand, die Hand vier dünne gespreizte Zacken (Bild 3 bis 19); weil die Hand dicht am Kinn steht, liest es sich im Raum eher als „führt etwas zum Mund“. |

Abgleich max gegen max_kaesemann in PR 159: **Alle zehn Gesten sind nur in max geändert.** Das Blatt max_kaesemann hat in PR 159 weiter die alten Fassungen von main (2 bis 4 Zellen, alter Strich mit schattiertem Pulli und flachen Schuhen); siehe R6-PR-403.

## PR 160 (b4d6789c), Paket 13: 22 Animationen

| Blatt / Animation | Sprite | Bewegung | gegen main | Raum | Befund in einem Satz (was genau, in welchem Bild) |
|---|---|---|---|---|---|
| max / aufrappeln (andere Fassungen in PR 149 und 171) | brauchbar | rund | besser | in Ordnung (Nil-Delta, Skala 0,93); Pixel sitzt in der Aufnahme zusätzlich daneben, weil der Kater im Sprite auf dem Kopf sitzt (Aufnahme, kein Fund) | Neun eigene Bilder vom Sitzen ins Knien, blaue Jeans, Kater mit Halsband; fast dieselben Bilder wie PR 149 (rund 210 Bildpunkte Unterschied je Bild), aber die Schuhkappen sind hier grau statt beige wie im Stand und in PR 149; in Bild 2 bis 4 ein hautfarbener Fleck mit rotem Punkt auf der Brust. Beste Fassung: PR 149, dann diese, PR 171 ist die schwächste (prc R6-PR-307). |
| max / fernbedienung_druecken | brauchbar | brauchbar | besser | in Ordnung (Testbild, Skala 0,84) | Arm streckt sich in drei Stufen waagerecht nach vorn, Fernbedienung ein dunkler Balken mit hellem Punkt, bleibt gleich, Hand als Faust in Ordnung; der Druck selbst (Bild 4 zu 7) ist nur ein Bildpunkt Daumen, im Raum nicht zu sehen; Arm in Bild 2 und 3 sehr lang gestreckt. |
| max / fernbedienung_schuetteln | **schwach** | **schwach** | gleich | Größe passt (Testbild) | Weiterhin der alte Schnitt: Bild 2 ist ein einziges Zwischenbild mit übergroßer Hand vor dem Bauch und einer Kralle, Bild 3 bis 6 zeigen Max von vorn in fremdem Strich (Kopf größer, Schild an der Brust, Gerät am Ohr wie ein Telefon), das Schütteln sind drei fast gleiche Bilder; gegenüber main nur ein Zwischenbild mehr. Weiterhin offen: Fund 811 aus dem Prüfpaket vom 11.12. |
| max / goldene_fernbedienung | brauchbar | brauchbar | besser | in Ordnung (Dachboden, Skala 0,94, hält sie Opa hin) | Arm geht in vier Stufen nach vorn, 0,5 s halten, zurück; die goldene Fernbedienung ist ein braunschwarzer Klumpen in der Hand (wie auf main), weder golden noch als Fernbedienung zu erkennen; Hand darunter in Ordnung. |
| max / handy | brauchbar | rund | besser | in Ordnung (Nil-Delta, Skala 0,93) | Handy kommt aus der Tasche, wird in zwei Stufen vors Gesicht gehoben, Blick geht nach unten: gut lesbar; das Handy ist eine braunschwarze Platte ohne Bildschirm (wie auf main); in Bild 10 ein roter Bildpunkt am Handgelenk. |
| max / hinknien_dose | brauchbar | brauchbar | besser | in Ordnung (Dachboden, Skala 0,94) | 8 statt 4 Zellen, aber Bild 1 bis 7 in anderem Strich als der Stand (Kopf größer, großes Auge, Kordeln am Pulli, flache Schuhe); die Füße springen in Bild 2 in den Ausfallschritt; die Dose ist ein hautfarbenes Stück von 4×5 Bildpunkten; passt nicht zu `hinknien_tasse` aus PR 158 (tiefe Hocke, neuer Strich). |
| max / kapsel_aussteigen | brauchbar | rund | besser | in Ordnung (Unterstadt, Skala 0,90; Kapsel fehlt am Aufnahmeort) | Sieben Stufen von der Hocke in den Stand, flüssig; Bild 0 bis 10 in anderem Strich (Kopf größer, Kordeln, flache Schuhe), beim letzten Schritt in den Stand schrumpft der Kopf sichtbar. |
| max / kapsel_einsteigen | brauchbar | rund | besser | in Ordnung (Unterstadt) | Gegenstück, acht Zellen (vier gemeinsam mit aussteigen); in Bild 3 ist eine Hand dunkelbraun; sonst wie aussteigen. |
| max / portalgeraet | brauchbar | brauchbar | besser | in Ordnung (Unterstadt) | Körper im Stand-Strich, Mund geht beim Rufen auf (Bild 11); das Gerät ist ein weißer Klecks mit dunklem Griff, die rote Spitze von main fehlt, Umriss wechselt zwischen Bild 4, 5 und 6; es taucht in Bild 4 auf, wenn der Arm in einem Schritt von unten in die Waagerechte springt (20 Bildpunkte). |
| max / tippen | **schwach** | brauchbar | besser | in Ordnung (Unterstadt) | Beide Hände sind lange dünne Krallenfinger, in Bild 8 und 9 braun schattiert, als trüge er Handschuhe; getippt wird nicht mit den Fingern, die Hände wippen als Ganzes viermal um rund 15 Bildpunkte auf und ab (Ablauf 6, 8, 9, 11); das lange Halten aus Fund 805 ist weg. |
| max_kaesemann / aufrappeln | brauchbar | rund | besser | wie max | Wie max; Umhang nur als schmaler Streifen hinter dem Rücken. |
| max_kaesemann / erklaeren | brauchbar | rund | besser | in Ordnung (Testbild, Skala 0,84) | Beste Hände der drei PRs: offene Hand mit Daumen (Bild 3 bis 10), dann erhobener Zeigefinger (11 bis 18), Mund spricht mit; ersetzt die alte Frontansicht mit Laufbeinen; Pulli mit Saumband wie überall. |
| max_kaesemann / fernbedienung_druecken | brauchbar | brauchbar | besser | wie max | Wie max. |
| max_kaesemann / fernbedienung_schuetteln | **schwach** | **schwach** | gleich | wie max | Wie max; Brille sitzt auf der Frontansicht, Umhang dahinter. |
| max_kaesemann / goldene_fernbedienung | brauchbar | brauchbar | besser | wie max | Wie max. |
| max_kaesemann / handy | brauchbar | rund | besser | wie max | Wie max. |
| max_kaesemann / heldenpose | brauchbar | **schwach** | gleich (Strich besser, Pose schwächer) | Größe passt (Testbild) | Dieselben Körperbilder wie `hexenschuss`: eine Hand vorn an der Hüfte, Seitenansicht, Gesicht unverändert, Umhang bewegt sich nicht, oben nur 5 Bilder (0,4 s); main zeigt die Pose von vorn mit beiden Fäusten an der Hüfte und wehendem Umhang, das liest sich als Heldenpose, die neue Fassung nicht. |
| max_kaesemann / hinknien_dose | brauchbar | brauchbar | besser | wie max | Wie max; Umhang geht mit in die Hocke. |
| max_kaesemann / kapsel_aussteigen | brauchbar | rund | besser | wie max | Wie max. |
| max_kaesemann / kapsel_einsteigen | brauchbar | rund | besser | wie max | Wie max. |
| max_kaesemann / portalgeraet | brauchbar | brauchbar | besser | wie max | Wie max. |
| max_kaesemann / tippen | **schwach** | brauchbar | besser | wie max | Wie max (Hände). |

Abgleich max gegen max_kaesemann in PR 160: Die zehn Gesten sind in beiden Blättern gleich geändert (gleiche Folgen, Brille und Umhang in jeder Zelle). `erklaeren` und `heldenpose` gibt es nur im Blatt max_kaesemann, auch auf main; das ist kein Fund. Im Standbild von `fernbedienung_schuetteln`, `hinknien_dose` und den beiden Kapsel-Gesten ist die Schuhkontur in 60 Bildpunkten dunkler als im Stand (nicht sichtbar).

## Funde

### R6-PR-401 (wichtig, Sprite, Sammelfund): Max' Pulli wechselt bei fast jeder neuen Geste den Schnitt
- Fundstelle: PR 158, 159, 160, Blätter max und max_kaesemann. Stand: Pulli läuft unten schmal zu, Hand in der Bauchtasche, dicke Falten. Gestenbilder: gerader breiter Saum mit Band, dünner hängender Ärmel, kleinere Kapuze, dünnere Innenlinien. Gemessen an Rückenseite und Saum (35×80 Bildpunkte) weichen rund 550 von 2800 Punkten ab, und das in fast allen Bildern der Folge: `kopf_schuetteln` 31 von 37, `code_sicht` 23 von 29, `gedankentrick` 36 von 42, `hochhalten` 36 von 42, `haende_ansehen` 34 von 40, `erstarren` 27 von 35, `hexenschuss` 32 von 40 (PR 158); `regen_wischen`, `stempel_ansehen`, `pastille`, `lichtroehre_heben`, `ruecken_halten`, `mit_drachenei`, `mit_energiezelle` (PR 159); `handy`, `tippen`, `portalgeraet`, `fernbedienung_druecken`, `goldene_fernbedienung`, `erklaeren`, `heldenpose` (PR 160). Ohne Wechsel sind nur `kaugummi` und `schlucken`: Dort bleibt der Körper der Stand, nur Kopf und Mund ändern sich.
- Der bekannte Stilwechsel beim Kopfschütteln aus PR 158 ist im Stand 528507b5 also **noch da** und kein Einzelfall. Im Spiel sieht man ihn als Ruck am Bauch und am Saum, wenn die Geste beginnt und endet. Gleiche Ursache wie prc R6-PR-306 und prb (max_kaesemann / tasche).
- Aufrufe (Auswahl): `skripte/gesten_finale.gd:45`, `skripte/gesten_welt_3.gd:42`, `:54`, `:56`, `:90`, `skripte/gesten_welt_4.gd:16`, `:23`, `skripte/welt_2.gd:3079`.
- Beleg: `belege/prd/pulli_stand_gegen_geste_pr158_pr160.png` (Stand links, dann fünf Gestenbilder), `max__kopf_schuetteln_pr158.gif`, `max__hexenschuss_pr158.gif`.
- Vorschlag: Entweder den Gesten-Rumpf an den Stand angleichen (Bauchtasche, schmaler Saum, Kapuze) oder, einfacher, das erste und letzte Zwischenbild so malen, dass die Hand sichtbar aus der Tasche kommt; `kaugummi` zeigt, dass der Stand-Körper als Grundlage geht, wenn nur Kopf oder ein Arm sich ändert.

### R6-PR-402 (wichtig, Sprite Hände, Sammelfund): Hände als Zacken, Gabeln und Krallen, in mehreren Bildern ganz ohne Hand
- Fundstelle, je Geste das Bild der Folge:
  - PR 158 `haende_ansehen`: Bild 5 bis 8 dreizackige Krallen, 9 bis 26 je Hand nur Zeigefinger und Daumen als Striche, nie eine Handfläche (`skripte/gesten_welt_4.gd:23`).
  - PR 158 `code_sicht`: Bild 4, 23, 24 Ärmel ohne Hand, 5 und 22 Klumpen mit drei Zacken, 6 bis 20 Faust an der Nase ohne Finger (`skripte/welt_3.gd:1820`, `skripte/gesten_welt_3.gd:42`).
  - PR 158 `hexenschuss`, PR 159 `ruecken_halten`, PR 160 `heldenpose`: dieselbe dreizackige Kralle vorn an der Hüfte.
  - PR 158 `kopf_schuetteln` Bild 5 bis 7 Knoten; `gedankentrick` Bild 5 bis 7 Zacken; `hinknien_tasse` Bild 3 gestreifte Kralle.
  - PR 159 `mit_drachenei`: vordere Hand eine Gabel aus drei Strichen, hintere Hand hängt neben dem Ei in der Luft (Endbild 5, wird lange gehalten; `game/rooms/dachboden/room_dachboden.gd:925`); `mit_energiezelle`: Gabelhand; `regen_wischen` Bild 2, 3, 4, 21 Ärmelstumpf ohne Hand; `stempel_ansehen` vier dünne Zacken.
  - PR 160 `tippen`: lange dünne Krallenfinger, in Bild 8 und 9 braun schattiert (`skripte/gesten_welt_3.gd:60` bis `:62`, `:141`); `kapsel_einsteigen` Bild 3 eine dunkelbraune Hand.
- Gut gelöst und als Vorbild brauchbar: `erklaeren` (offene Hand, Zeigefinger), `pastille` Bild 4 bis 8 (flache Hand), `gedankentrick` ab Bild 8, `hochhalten`, `fernbedienung_druecken` (Faust).
- Beleg: `belege/prd/haende_gesicht_pr158.png`, `max__haende_ansehen_pr158.gif` und `_einzelbilder.png`, `max__tippen_pr160.gif` und `_einzelbilder.png`, `endposen_mit_gegenstand_pr159.png`, `max__mit_drachenei_pr159.gif`.
- Vorschlag: Hände in der Größe des Stands als geschlossene Form mit Handrücken malen (Fäustling mit abgesetztem Daumen, Finger nur andeuten), keine einzelnen Striche von einem Bildpunkt; in den Zwischenbildern eine Hand an jeden Ärmel; bei `haende_ansehen` die Handflächen nach oben drehen.

### R6-PR-403 (kosmetisch, Einbau): PR 159 ändert zehn Gesten nur in max, der Käsemann behält die alten Fassungen
- Fundstelle: PR 159, Blatt max_kaesemann: `lichtroehre_heben`, `mit_drachenei`, `mit_energiezelle`, `mit_kornsack`, `nudeln`, `pastille`, `regen_wischen`, `ruecken_halten`, `schlucken`, `stempel_ansehen` unverändert wie main (2 bis 4 Zellen, alter Strich). PR 158 und 160 führen ihre Gesten in beiden Blättern nach.
- Der Käsemann ist nur im Comic-Kanal von Welt 4 im Bild (`skripte/welt_4.gd:797`, `:2269`). Von den zehn Gesten wird dort nach dem Code nur `lichtroehre_heben` in Welt 4 gebraucht (`skripte/gesten_welt_4.gd:19` bis `:21`, laut Kommentar außerhalb des Comic-Kanals). Ob eine davon je als Käsemann läuft: nur gelesen, nicht gespielt. Darum kosmetisch; wichtig, sobald eine dieser Gesten im Comic-Kanal vorkommt.
- Beleg: `belege/prd/kaesemann_alt_gegen_max_neu_pr159.png`; Liste aus `anim_vergleich.py liste pr/159` (nur Blatt max).
- Vorschlag: Die zehn Gesten wie in PR 158 und 160 mit Brille und Umhang ins Blatt max_kaesemann übernehmen.

### R6-PR-404 (wichtig, Gegenstände, Sammelfund): Gegenstände sind nicht zu erkennen oder sehen je Geste anders aus
- Energiezelle: in PR 159 `mit_energiezelle` ein kleiner orangefarbener Becher, auf main ein Zylinder mit dunklen Kappen und blauem Leuchten, in PR 158 `hochhalten` (`skripte/gesten_welt_3.gd:85`) ein hautfarbener Klotz. Derselbe Klotz steht auch für Goldsack (`skripte/welt_2.gd:3079`) und Tasse (`skripte/gesten_welt_3.gd:56`).
- Goldene Fernbedienung (PR 160 `goldene_fernbedienung`, 17 Aufrufe, darunter `skripte/finale.gd:266`, `:453`, `skripte/welt_4.gd:2611`): braunschwarzer Klumpen, wie auf main. Handy (PR 160): braunschwarze Platte.
- Portalgerät (PR 160): weißer Klecks, die rote Spitze von main fehlt, Umriss wechselt in Bild 4 bis 6.
- Drachenei (PR 159): wächst in Bild 1 bis 5 von halber auf volle Größe, orange Fetzen am unteren Rand. Kornsack: aus einem Sack wird in Bild 3 ein Doppelsack.
- Nudelschale (PR 159 `nudeln`): Bild 5 bis 8 dunkler Klumpen, ab Bild 9 helle Schale. Dose (PR 160 `hinknien_dose`): hautfarben, 4×5 Bildpunkte. Stempel (PR 159): blauer Punkt 2×2. Lichtröhre (PR 159): Strich von 2 Bildpunkten ohne Schein.
- Ursache, soweit sichtbar: Die neuen Bilder benutzen fast nur Max' eigene Farben (Messwert „neue Farben 0“), deshalb sind Gegenstände braun wie das Haar, hautfarben oder weiß.
- Beleg: `belege/prd/gegenstaende_pr158_pr159_pr160.png`, `endposen_mit_gegenstand_pr159.png`, `max__mit_energiezelle_pr159.gif`, `max__mit_drachenei_pr159.gif`, `max__nudeln_pr159_einzelbilder.png`.
- Vorschlag: Jedem Gegenstand zwei bis drei eigene Farben aus seinem Inventarbild geben (Gold, Orange mit dunklen Kappen, Rot an der Portalspitze, Leuchten an der Röhre) und ihn als festes Stück in allen Bildern gleich groß einsetzen; für `hochhalten` je Gegenstand eine eigene Fassung oder die Geste ohne Gegenstand.

### R6-PR-405 (kosmetisch, Sprite): Käsemann verliert beim Hinknien mit der Tasse den Umhang
- Fundstelle: PR 158, max_kaesemann / hinknien_tasse, Bild 3 (Fetzen) und 4 bis 12 (kein Umhang, 25 von 33 Bildern); die Brille sitzt in Bild 4 bis 8 jedes Mal etwas anders. Auf main war der Umhang in der Hocke auch nur ein Fetzen. Aufruf `skripte/gesten_einsatz.gd:78` (Prolog, Dachboden); dort ist Max nicht der Käsemann (nur gelesen).
- Beleg: `belege/prd/max_kaesemann__hinknien_tasse_pr158_umhang.png` (oben PR, Mitte rechts main).
- Vorschlag: Umhang in der Hocke als liegendes Stück hinter den Fersen malen oder die Geste im Käsemann-Blatt weglassen, wenn sie dort nie gespielt wird.

### R6-PR-406 (wichtig, Sprite Stil, Sammelfund): Fünf Gesten bleiben ganz oder in den Zwischenbildern im alten Strich
- `fernbedienung_schuetteln` (PR 160, `skripte/gesten_welt_4.gd:15`): Frontansicht in fremdem Strich, Kopf größer, Brustschild, ein Zwischenbild mit übergroßer Hand; gegenüber main fast unverändert. Weiterhin offen: Fund 811 (Prüfpaket 11.12.).
- `nudeln` (PR 159, `skripte/gesten_welt_3.gd:98`): Bild 3 bis 11 ohne dunkle Kontur, schattierter Pulli, anderer Kopf, flache Schuhe.
- `kapsel_einsteigen`, `kapsel_aussteigen` (PR 160, `skripte/welt_3.gd:674`, `:3717`, `:3740`), `hinknien_dose` (PR 160, `skripte/gesten_einsatz.gd:77`): Zwischenbilder mit größerem Kopf, Kordeln am Pulli, flachen Schuhen; beim Schritt in den Stand schrumpft der Kopf.
- Beleg: `belege/prd/alter_strich_pr160.png`, `max__fernbedienung_schuetteln_pr160.gif`, `max__nudeln_pr159.gif`, `max__nudeln_pr159_einzelbilder.png`.
- Vorschlag: `fernbedienung_schuetteln` und `nudeln` wie die übrigen Gesten neu aus dem Stand aufbauen (Seitenansicht, Fernbedienung am ausgestreckten Arm schütteln); bei den drei Hock-Gesten Kopf und Schuhe aus dem Stand übernehmen, wie es `hinknien_tasse` in PR 158 schon macht.

### R6-PR-407 (wichtig, Sprite Gesicht): `code_sicht` zerläuft am Gesicht
- Fundstelle: PR 158, max und max_kaesemann / code_sicht, Bild 6 bis 20 (Hand und Brille ein dunkles Knäuel, kein Auge) und Bild 21 (Gesicht ohne Hand mit gepunkteten Resten statt Auge). Unterstadt; `skripte/welt_3.gd:1820`, `:1831`, `skripte/gesten_welt_3.gd:42`.
- Beleg: `belege/prd/haende_gesicht_pr158.png`, `max__code_sicht_pr158.gif`, `max__code_sicht_pr158_einzelbilder.png`.
- Vorschlag: Brille als klares Stück (zwei Gläser, ein Bügel) malen, die Hand nur an den Bügel legen, sodass Auge und Nase frei bleiben; Bild 21 streichen oder durch das Standgesicht mit Brille ersetzen.

### R6-PR-408 (wichtig für `heldenpose`, sonst kosmetisch; Bewegung, Sammelfund): Gesten zeigen etwas anderes, als sie sollen
- `heldenpose` (PR 160, `skripte/gesten_welt_4.gd:81`, `:84`, „Ich bin Käsemann“): dieselben Körperbilder wie `hexenschuss`, eine Hand an der Hüfte in Seitenansicht, 0,4 s gehalten, Umhang starr. Die Fassung auf main (von vorn, beide Fäuste, wehender Umhang) liest sich besser.
- `hexenschuss` (PR 158, `skripte/gesten_welt_3.gd:54`, „hält sich den Rücken“) und `ruecken_halten` (PR 159, `skripte/gesten_einsatz.gd:588`): Hand liegt vorn an der Hüfte, nicht am Rücken; beide Gesten sind dieselben Bilder.
- `haende_ansehen` (PR 158): liest sich als „zeigt nach vorn“. `stempel_ansehen` (PR 159): Hand dicht am Kinn, liest sich als „führt etwas zum Mund“. `kopf_schuetteln` (PR 158): Kopf dreht nur 4 Bildpunkte, lesbar ist das Abwinken. `schlucken` (PR 159) und `erstarren` (PR 158): im Raum kaum zu sehen. `lichtroehre_heben` (PR 159): oben nur 0,24 s. `fernbedienung_druecken` (PR 160): der Druck ist ein Bildpunkt.
- Beleg: `belege/prd/max_kaesemann__heldenpose_pr160.gif` und `_einzelbilder.png`, `max__hexenschuss_pr158.gif`, `max__haende_ansehen_pr158.gif`.
- Vorschlag: `heldenpose` von main behalten oder neu von vorn malen und mindestens 1 s halten; bei `hexenschuss` die Hand hinter den Rücken legen; `lichtroehre_heben` oben 8 bis 10 Bilder halten.

### R6-PR-409 (kosmetisch, Sprite): Kleinigkeiten
- `aufrappeln` (PR 160): graue Schuhkappen statt beige wie im Stand und in PR 149, hautfarbener Fleck mit rotem Punkt auf der Brust in Bild 2 bis 4 (in PR 149 nicht nachgesehen). Beim Zusammenführen PR 149 nehmen. Beleg: `belege/prd/max__aufrappeln_pr160_gegen_pr149.png`.
- `handy` (PR 160) Bild 10: roter Bildpunkt am Handgelenk. `nudeln` (PR 159) Bild 8: roter Punkt an der Schläfe. Beleg: `belege/prd/max__nudeln_pr159_einzelbilder.png`.
- `maklerin / notieren` (PR 158): Klemmbrett schrumpft in Bild 6 bis 12, Schulter als Spitze in 7, 9, 13, 14. `leonidas / pfeife_drehen` (PR 158): alte Sandalen, siehe prc R6-PR-304. Beleg: `belege/prd/maklerin__notieren_pr158_blatt.png`, `belege/prd/leonidas__pfeife_drehen_pr158_blatt.png`.

## Die schwächsten zehn

1. max / fernbedienung_schuetteln (PR 160): Frontansicht in fremdem Strich, R6-PR-406.
2. max / nudeln (PR 159): alter Strich ohne Kontur, Schale wechselt, R6-PR-406.
3. max / code_sicht (PR 158): Gesicht zerläuft, R6-PR-407.
4. max / haende_ansehen (PR 158): Hände als Fingerpistolen, R6-PR-402.
5. max_kaesemann / heldenpose (PR 160): keine Heldenpose mehr, R6-PR-408.
6. max / tippen (PR 160): Krallenfinger, R6-PR-402.
7. max / mit_drachenei (PR 159): Gabelhand, freie Hand in der Luft, R6-PR-402.
8. max / mit_energiezelle (PR 159): Zelle ist ein Becher, R6-PR-404.
9. max / hexenschuss (PR 158) und ruecken_halten (PR 159): Hand vorn statt am Rücken, R6-PR-408.
10. max / goldene_fernbedienung (PR 160): brauner Klumpen in 17 Szenen, R6-PR-404.

## Die besten zehn

1. max / kaugummi (PR 158): Körper bleibt der Stand, Blase wächst sauber, endet im Stand.
2. loewe / schnauben (PR 158): Schwanz, Kopf und Wolke, nichts auszusetzen.
3. max_kaesemann / erklaeren (PR 160): beste Hände, Mund spricht mit.
4. max / gedankentrick (PR 158): lesbare Geste, offene Hand, schmale Augen.
5. max / hochhalten (PR 158): sauberer Bogen (der Gegenstand ausgenommen).
6. max / pastille (PR 159): flache Hand mit roter Pastille gut lesbar.
7. max / regen_wischen (PR 159): Wischen und geschlossene Augen lesbar.
8. max / hinknien_tasse (PR 158): weicher Weg in die Hocke, zwölf Zellen.
9. max / handy (PR 160): flüssig, Blick folgt dem Handy.
10. max / aufrappeln (PR 160 und 149): neun eigene Bilder statt zwei.

## Nicht geprüft

- Kein Godot gestartet. Raum nur aus den Aufnahmen der Prüfblätter; die Aufnahme zeigt den Anfangszustand des Abschnitts, nicht die Szene. Ob eine Geste zur gesprochenen Zeile passt und wie lange das Endbild im Spiel steht, ist nicht geprüft.
- leonidas / pfeife_drehen: Raum nicht geprüft, Leonidas steht bei x 960 außerhalb der Aufnahme (Stadion).
- mit_drachenei und mit_energiezelle (PR 159): Raumzeile nicht einzeln angesehen (gleiche Stelle und Skala wie mit_kornsack laut Messwerten).
- Käsemann-Blätter: Raumzeile nur bei hinknien_tasse (PR 158), erklaeren und heldenpose (PR 160) angesehen; bei den übrigen 18 gilt Stelle und Skala von max laut Messwerten. In PR 158 und 160 je Geste eine Auswahl der Zellen angesehen (bis zu 14 je Geste, 1- und 2-fach), dazu für alle Zellen gerechnet, dass Brille und Umhang vorhanden sind.
- Bewegung aus Einzelbildern, Ablauf und Zeiten beurteilt; die GIFs im Belegordner sind erzeugt, aber nicht als Film angesehen.
- Ob eine der zehn Gesten aus PR 159 je als Käsemann gespielt wird (R6-PR-403) und ob der Käsemann `hinknien_tasse` spielt (R6-PR-405): nur im Code gelesen.
- Fassungen in anderen PRs nicht selbst bewertet: aufrappeln PR 149 nur gerechnet und in zwei Ausschnitten angesehen, PR 171 und leonidas PR 168 nach den Urteilen in pra.md und prc.md.
- Inventarbilder der Gegenstände nicht daneben gelegt (R6-PR-404 vergleicht mit main und zwischen den Gesten).
