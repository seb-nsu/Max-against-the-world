# Skript Prolog: Opas Dachboden

Das ganze Prolog-Skript als Entwurf und Muster für alle Welten, Spielzeit etwa zehn Minuten. Die Tabellen nutzen die Kurzform aus `05-spielsysteme.md`: ID, Sprecher, Text und Regie oder Auslöser; eine Bedingung steht im Auslöser nach Semikolon. Eine Sprechblase fasst bis zu drei Zeilen (etwa 120 Zeichen); „//“ trennt Pixels Kaskaden in Folgeblasen. Die Nummern laufen pro Szene in Zehnerschritten durch, egal wer spricht, damit die Reihenfolge an der ID ablesbar ist. Die Kanäle sind festgelegt: 3 für Welt 1, 7 für Welt 2, 42 für Welt 3, 999 für Welt 4. Ton nach den Dialogregeln in `01-konzept.md` (Humor-Durchgang 10. November 2026).

## 1. Wohnzimmer: Kein WLAN

Szene. Einstieg: Das Bild ist schwarz, Max spricht drei Zeilen aus dem Off (0002 bis 0006). Dann blendet das Wohnzimmer ein. Max liegt auf Opas Sofa, das Handy über dem Gesicht. Der Fernseher ist aus.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| P0\_WOHN\_MAX\_0002 | Max | Ich bin Max, und ich bin gerade zu Besuch bei Opa. Opa ist Erfinder. // Bei ihm zu Hause funktioniert deshalb alles ein bisschen anders, und das meiste funktioniert gar nicht. | aus dem Off, Bild schwarz |
| P0\_WOHN\_MAX\_0004 | Max | Mir ist das egal, solange das Sofa hält und das WLAN läuft. | aus dem Off |
| P0\_WOHN\_MAX\_0006 | Max | Das Sofa hält. | aus dem Off; danach blendet das Wohnzimmer ein |
| P0\_WOHN\_MAX\_0010 | Max | Ein Balken. Ich hab das Handy schon ans Fenster gehalten, über den Kopf und unters Kissen. Ein einziger Balken. | liegt, starrt aufs Handy |
| P0\_WOHN\_MAX\_0020 | Max | Und ich bin ziemlich sicher, dass der auch bloß zur Deko da ist. |  |
| P0\_WOHN\_OPA\_0030 | Opa (von oben) | Maaax! Komm mal rauf! Ich brauch dich für die Wissenschaft! | gedämpft durch die Decke |
| P0\_WOHN\_MAX\_0040 | Max | Kann die Wissenschaft nicht runterkommen? Ich hab gerade die perfekte Liegeposition gefunden. | ruft zurück, bewegt sich nicht |
| P0\_WOHN\_OPA\_0042 | Opa (von oben) | Die Wissenschaft hat Knie, Junge! Alte Knie! |  |
| P0\_WOHN\_MAX\_0044 | Max | Und ich hab einen Balken. Wir leiden beide. |  |
| P0\_WOHN\_OPA\_0050 | Opa (von oben) | Apropos Balken: Das neue WLAN-Passwort liegt hier oben. Auf einem Zettel. Direkt neben mir. |  |
| P0\_WOHN\_MAX\_0060 | Max | … | setzt sich langsam auf |
| P0\_WOHN\_MAX\_0070 | Max | Okay. Das ist Erpressung. Ziemlich gute Erpressung, muss ich zugeben. | steht auf, Handy in die Bauchtasche |

**Ansehen im Wohnzimmer:**

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_WOHN\_MAX\_0110 | Max | Opas Fernseher. Der hat tatsächlich einen eigenen Knopf für „Farbe“, als hätte man sich das früher aussuchen müssen. | Ansehen: Fernseher |
| P0\_WOHN\_MAX\_0115 | Max | Opa hat die Farbe auf halb gedreht. Er sagt, sonst sehen die Nachrichten zu fröhlich aus. | Ansehen: Fernseher, zweites Mal |
| P0\_WOHN\_MAX\_0120 | Max | Opa hält eine Torte hoch, die eindeutig verbrannt ist, und Oma lacht sich daneben kaputt. Sie hat das Foto eingerahmt. Nicht die Torte. | Ansehen: Familienfoto |
| P0\_WOHN\_MAX\_0125 | Max | Auf allen anderen Fotos guckt Oma, als hätte jemand was vergessen. Ich hab da so einen Verdacht, wer das sein könnte. | Ansehen: Familienfoto, zweites Mal |
| P0\_WOHN\_MAX\_0130 | Max | Kalter Tee. Opa kocht sich jeden Tag einen und vergisst ihn jeden Tag. | Ansehen: Teetasse |
| P0\_WOHN\_MAX\_0135 | Max | Unten in der Tasse liegt ein halber Keks. Beim Tunken abgebrochen und nie wieder aufgetaucht. Ruhe in Frieden, Keks. | Ansehen: Teetasse, zweites Mal |
| P0\_WOHN\_MAX\_0140 | Max | Ein sauberes Rechteck im Staub. Da lag Opas Fernbedienung. Ziemlich lange, so wie das aussieht. | Ansehen: Leerer Platz auf dem Couchtisch |
| P0\_WOHN\_MAX\_0145 | Max | Die Umrisse sind so genau, dass man fast eine Kreidelinie drumziehen will. Hier ist etwas Schlimmes passiert. | Ansehen: Leerer Platz auf dem Couchtisch, zweites Mal |
| P0\_WOHN\_MAX\_0150 | Max | Das Sofa. Auf dem hab ich letzten Sommer drei Staffeln am Stück geguckt. // Opa hat mir zwischendurch eine Decke gebracht und gefragt, ob ich noch lebe. | Ansehen: Sofa |
| P0\_WOHN\_MAX\_0155 | Max | Da ist eine Kuhle, die genau meine Form hat. Ich steh direkt daneben, und das Sofa vermisst mich trotzdem schon. | Ansehen: Sofa, zweites Mal |

**Benutzen im Wohnzimmer:** Eigene Zeilen statt Ersatzzeilen, ohne Fehler-Jingle.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_WOHN\_MAX\_0160 | Max | Nicht hinlegen. Wenn ich mich jetzt hinlege, steh ich erst nächstes Jahr wieder auf, und dann ist das Passwort schon wieder alt. | Benutzen: Sofa |
| P0\_WOHN\_MAX\_0165 | Max | Nur kurz draufsetzen? Das sagt jeder. Und plötzlich ist es Dienstag, und man weiß nicht, wie. | Benutzen: Sofa, zweites Mal |
| P0\_WOHN\_MAX\_0170 | Max | Ich drück auf „An“. Er brummt, denkt kurz darüber nach und geht wieder aus. | Benutzen: Fernseher |
| P0\_WOHN\_MAX\_0175 | Max | Noch mal „An“. Diesmal brummt er lauter. Ich glaube, er will mir etwas sagen, und ich glaube, es ist „Nein“. | Benutzen: Fernseher, zweites Mal |
| P0\_WOHN\_MAX\_0180 | Max | Kalten Tee trinke ich nicht, das ist eins meiner wenigen Prinzipien. Aber die Tasse nehm ich mit, Opa hat sie sowieso längst vergessen. | Nehmen: Teetasse |
| P0\_WOHN\_MAX\_0190 | Max | Ich lass das Bild lieber hängen. Oma merkt, wenn eins schief hängt. Sogar aus dem Urlaub. | Benutzen: Familienfoto |
| P0\_WOHN\_MAX\_0195 | Max | Ich hab es gerade gerückt. Jetzt hängen alle anderen schief. Ich lass das ab sofort. | Benutzen: Familienfoto, zweites Mal |
| P0\_WOHN\_MAX\_0200 | Max | Ich wisch den Staub nicht weg. Falls die Fernbedienung entführt wurde, ist das ein Beweisstück. | Benutzen: Leerer Platz auf dem Couchtisch |
| P0\_WOHN\_MAX\_0205 | Max | Ich hab aus Versehen draufgepustet. Eine Ecke vom Tatort ist verwischt, und ich bin jetzt der Hauptverdächtige. | Benutzen: Leerer Platz auf dem Couchtisch, zweites Mal |

**Weitere Dinge im Wohnzimmer:**

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_WOHN\_MAX\_0310 | Max | Opas Schrank. Der knarrt schon, wenn man ihn bloß anguckt. Das hat er mit der Treppe gemeinsam. Und mit Opa. | Ansehen: Schrank |
| P0\_WOHN\_MAX\_0315 | Max | Der Schlüssel steckt. Opa schließt nie ab, weil Diebe angeblich keinen Geschmack haben. Ich glaube, er hat recht. | Ansehen: Schrank, zweites Mal |
| P0\_WOHN\_MAX\_0320 | Max | Bei Opa fällt einem beim Aufmachen immer was entgegen, meistens eine Erfindung. Heute lieber nicht. | Benutzen: Schrank |
| P0\_WOHN\_MAX\_0325 | Max | Okay, einen Spalt. Ein Bügelbrett kippt mir entgegen, ganz langsam, als wollte es reden. Ich mach wieder zu. | Benutzen: Schrank, zweites Mal |
| P0\_WOHN\_MAX\_0330 | Max | Eine Stehlampe mit Fransen. Sie macht genau so viel Licht, dass man den Staub sieht, aber nicht genug zum Lesen. | Ansehen: Stehlampe |
| P0\_WOHN\_MAX\_0335 | Max | Am Fuß klebt ein Zettel: „Nicht ausschalten. Wackelkontakt.“ Seit wann, steht da leider nicht. | Ansehen: Stehlampe, zweites Mal |
| P0\_WOHN\_MAX\_0340 | Max | Ich lass sie an. Am Fuß steht „Nicht ausschalten“. Was dann passiert, steht da leider nicht, und ich will nicht der sein, der es rausfindet. | Benutzen: Stehlampe |
| P0\_WOHN\_MAX\_0345 | Max | Ich hab doch kurz gewackelt. Im Keller ist was angegangen. | Benutzen: Stehlampe, zweites Mal |
| P0\_WOHN\_MAX\_0350 | Max | Opas Zeitung. Er löst das Kreuzworträtsel immer mit Kugelschreiber, auch die Kästchen, bei denen er falschliegt. | Ansehen: Zeitung |
| P0\_WOHN\_MAX\_0355 | Max | „Gerät mit Bildschirm, sieben Buchstaben“: Opa hat „ZAPPOMAT“ eingetragen und für den achten einfach ein Kästchen dazugemalt. | Ansehen: Zeitung, zweites Mal |
| P0\_WOHN\_MAX\_0360 | Max | Zeitung lesen? Da kann man nicht mal drunter kommentieren, dass alles falsch ist. | Benutzen: Zeitung |
| P0\_WOHN\_MAX\_0365 | Max | Senkrecht drei: „Funknetz, vier Buchstaben“. Opa hat „NEIN“ eingetragen. Das erklärt einiges über den Empfang in diesem Haus. | Benutzen: Zeitung, zweites Mal |

## 1b. Treppenhaus: Durchgang

Durchgang zwischen Wohnzimmer und Dachboden, mehrere Ansehen-Objekte und die Treppe. Kein Rätsel, im Finale dieselbe Szene am Abend.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_TREP\_MAX\_0010 | Max | Opas Hut. Am Band steckt eine Feder. Fasan, sagt Opa. Das Kopfkissen im Gästezimmer hat seitdem ein Loch. | Ansehen: Hut am Haken |
| P0\_TREP\_MAX\_0015 | Max | Der Hut riecht nach Lötzinn und Pfefferminz, genau wie Opa, wenn man ihn umarmt. | Ansehen: Hut am Haken, zweites Mal |
| P0\_TREP\_MAX\_0020 | Max | Draußen ist bestes Wetter. Drinnen ist es, wenn man sich die Tapete ansieht, ungefähr 1987. | Ansehen: Fenster |
| P0\_TREP\_MAX\_0025 | Max | Auf der Fensterbank stand mal ein Kaktus. Opa hat ihn jeden Tag gegossen. Ich glaube, daran ist er gestorben. | Ansehen: Fenster, zweites Mal |
| P0\_TREP\_MAX\_0030 | Max | Jede Stufe knarrt in einer anderen Tonart. Opa nennt das seine Alarmanlage, und sie funktioniert. | Ansehen: Treppe |
| P0\_TREP\_MAX\_0035 | Max | Die siebte Stufe knarrt in Moll. Über die steig ich immer drüber. Ohne WLAN bin ich schon traurig genug. | Ansehen: Treppe, zweites Mal |
| P0\_TREP\_MAX\_0040 | Max | Am Ende passt er mir noch, und dann muss ich auch Opas Hobbys übernehmen. Der Hut bleibt am Haken. | Benutzen: Hut am Haken |
| P0\_TREP\_MAX\_0045 | Max | Ich hab ihn kurz aufgesetzt. Er rutscht mir bis über die Augen. Opa hat einen großen Kopf. Oma sagt das auch, meint aber was anderes. | Benutzen: Hut am Haken, zweites Mal |
| P0\_TREP\_MAX\_0050 | Max | Das Fenster geht nicht auf, seit ich denken kann. Opa sagt, sonst kommt die Gegenwart rein. | Benutzen: Fenster |
| P0\_TREP\_MAX\_0055 | Max | Ich hab am Griff gerüttelt, und der Griff hat zurückgerüttelt. Das Fenster und ich, wir lassen uns jetzt in Ruhe. | Benutzen: Fenster, zweites Mal |
| P0\_TREP\_MAX\_0060 | Max | Ich geh ja schon. Die Treppe petzt sowieso. | Benutzen: Treppe |
| P0\_TREP\_MAX\_0065 | Max | Zweite Stufe. Opa ruft von oben: „Das war die dritte!“ Es war die zweite. | Benutzen: Treppe, zweites Mal |

**Weitere Dinge im Treppenhaus:**

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_TREP\_MAX\_0110 | Max | Ein Regenschirm. Der lehnt hier schon immer, und draußen war er, glaub ich, noch nie. | Ansehen: Regenschirm |
| P0\_TREP\_MAX\_0115 | Max | Am Griff hängt ein Schild: „Prototyp 2. Nicht öffnen.“ Bei Opa heißt das: Lauf. | Ansehen: Regenschirm, zweites Mal |
| P0\_TREP\_MAX\_0120 | Max | Im Haus aufspannen bringt Unglück. Opas Modell hat wahrscheinlich noch einen Propeller dazu. | Benutzen: Regenschirm |
| P0\_TREP\_MAX\_0125 | Max | Na gut, ein kleines Stück. Es fängt an zu surren. Ich mach ihn sofort wieder zu. | Benutzen: Regenschirm, zweites Mal |
| P0\_TREP\_OPA\_0126 | Opa (von oben) | Finger weg vom Schirm! | nach 0125 |
| P0\_TREP\_MAX\_0130 | Max | Opas Mäntel. Einer für Regen, einer für Sonne und einer für „man weiß ja nie“. Den trägt er am häufigsten. | Ansehen: Mäntel |
| P0\_TREP\_MAX\_0135 | Max | In jeder Manteltasche steckt ein Schraubenzieher. Opa verlässt das Haus grundsätzlich nicht unbewaffnet. | Ansehen: Mäntel, zweites Mal |
| P0\_TREP\_MAX\_0140 | Max | Mäntel sind für Leute, die freiwillig rausgehen. Ich bleib im Hoodie. | Benutzen: Mäntel |
| P0\_TREP\_MAX\_0145 | Max | In der Manteltasche war ein Bonbon, ungefähr so alt wie ich. Ich leg es zurück, es wohnt hier. | Benutzen: Mäntel, zweites Mal |
| P0\_TREP\_MAX\_0150 | Max | Eine Deckenlampe mit drei toten Fliegen drin. Die liegen da so ordentlich, als wäre das eine Ausstellung. | Ansehen: Deckenlampe |
| P0\_TREP\_MAX\_0155 | Max | Ich hab noch mal gezählt, jetzt sind es vier. Eine ist neu. Die Lampe sammelt. | Ansehen: Deckenlampe, zweites Mal |
| P0\_TREP\_MAX\_0160 | Max | Da komm ich nicht ran. Und ich will die Fliegen auch nicht stören. | Benutzen: Deckenlampe |
| P0\_TREP\_MAX\_0165 | Max | Ich hab kurz überlegt zu springen. Dann ist mir eingefallen, dass ich ein Sofa-Mensch bin und kein Sprung-Mensch. | Benutzen: Deckenlampe, zweites Mal |
| P0\_TREP\_MAX\_0170 | Max | Kisten unter der Treppe. Auf einer steht „Erfindungen, fertig“, und die ist komplett leer. | Ansehen: Kisten |
| P0\_TREP\_MAX\_0175 | Max | Auf der größten steht „Erfindungen, halb“. Die ist so voll, dass der Deckel nicht mehr zugeht. | Ansehen: Kisten, zweites Mal |
| P0\_TREP\_MAX\_0180 | Max | Was Opa unter die Treppe stellt, soll da bleiben. Meistens aus gutem Grund. Manchmal mit Zähnen. | Benutzen: Kisten |
| P0\_TREP\_MAX\_0185 | Max | Ich hab gegen eine gestupst, und drinnen hat etwas „Hallo“ gesagt. Ich geh jetzt einfach ganz normal weiter. | Benutzen: Kisten, zweites Mal |
| P0\_TREP\_MAX\_0190 | Max | Aus dem offenen Karton guckt eine Dose Thunfisch, und sie ist nicht mal abgelaufen. // Opa hortet Notproviant für den Weltuntergang. Bei Opa ist der ungefähr jeden Dienstag. | Nehmen: Thunfischdose |
| P0\_TREP\_MAX\_0195 | Max | Opas Notproviant. Der nächste Weltuntergang muss ohne Thunfisch auskommen. | statt 0190, wenn die Dose schon angesehen ist (prop_thunfischdose.gd) |

## 2. Dachboden: Opas Auftrag

Szene beim ersten Betreten. Opa steht vor dem Zapp-O-Mat, Pixel schläft auf dem Kabel.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| P0\_DACH\_OPA\_0010 | Opa | Max! Da bist du ja endlich! Die Menschheit steht am Abgrund, und du kommst in Socken! | Finger erhoben |
| P0\_DACH\_MAX\_0020 | Max | Hi, Opa. Ich bin wegen des Passworts hier, nur damit das von Anfang an klar ist. |  |
| P0\_DACH\_OPA\_0030 | Opa | Passwörter sind was für Leute, die eine Zukunft haben. Und so, wie es gerade aussieht, haben wir vielleicht keine mehr. | dramatisch |
| P0\_DACH\_OPA\_0040 | Opa | Darf ich vorstellen: der Zapp-O-Mat 3000! Jeder Kanal ist eine eigene Welt. Einmal drehen, und du bist drüben. | zeigt auf den Fernseher |
| P0\_DACH\_MAX\_0050 | Max | Opa. Das ist ein Fernseher. |  |
| P0\_DACH\_OPA\_0060 | Opa | Das ist ein Fernseher, durch den man durchgehen kann. Zu einem Flugzeug sagst du ja auch nicht Bus. |  |
| P0\_DACH\_OPA\_0070 | Opa | Ich brauche vier Dinge. Erstens ein Drachenei. Zweitens einen goldenen Sack Pharaonenkorn. | zählt an den Fingern |
| P0\_DACH\_OPA\_0080 | Opa | Drittens eine Ewige Energiezelle. Und viertens die Goldene Fernbedienung. Genau in der Reihenfolge. |  |
| P0\_DACH\_MAX\_0085 | Max | Und wofür genau braucht man das alles zusammen? |  |
| P0\_DACH\_OPA\_0090 | Opa | Damit heute Abend nicht die Welt untergeht. Zumindest nicht meine. | leiser, Blick zum Kalender |
| P0\_DACH\_MAX\_0100 | Max | Das klingt nach einer Serie, die nach der dritten Staffel hätte aufhören sollen. |  |
| P0\_DACH\_OPA\_0110 | Opa | Vier Dinge, dann kriegst du das Passwort. Ehrenwort eines Wissenschaftlers. Ich unterschreib's dir auch. |  |
| P0\_DACH\_MAX\_0120 | Max | Gegenvorschlag: Für jedes Ding krieg ich ein Viertel vom Passwort. Dann hab ich zwischendurch wenigstens was davon. |  |
| P0\_DACH\_OPA\_0130 | Opa | Mit einem Viertel Passwort kommst du genauso weit ins Internet wie mit gar keinem. Erst die vier Dinge, dann alles. |  |
| P0\_DACH\_OPA\_0140 | Opa | Ach, übrigens, hast du irgendwo meine Fernbedienung gesehen? Die normale, nicht die goldene. | beiläufig |
| P0\_DACH\_MAX\_0150 | Max | Nein. Seit wann ist die denn weg? |  |
| P0\_DACH\_OPA\_0155 | Opa | Seit heute Morgen. Oder seit Dienstag. Wenn man erfindet, vergeht die Zeit hier oben irgendwie anders. |  |
| P0\_DACH\_OPA\_0160 | Opa | Egal! Erst mal muss der Kater vom Kabel. Der Kater, Modell Pixel, Baujahr unbekannt. Er liegt auf meinem Strom. |  |

## 2b. Gespräche: Opa und Pixel

Reden mit Opa und Pixel auf dem Dachboden. Max stellt die Frage, die Antwort folgt als eigene Zeile; gelesene Optionen werden grau. Pixels Baum gilt ab P1. Die Frage nach dem roten Kreis (1362 bis 1366, gehört zu Rätsel P3) erscheint erst, wenn Max die Nahansicht Kalender gesehen hat, und verschwindet mit P3.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| P0\_DACH\_MAX\_1310 | Max | Was genau ist der Zapp-O-Mat? | Option Opa |
| P0\_DACH\_OPA\_1320 | Opa | Ein Fernseher, der dich dahin schickt, wo die Sendung spielt. Zurück holt dich der Werbeblock, und frag mich bitte nicht, warum. | stolz, dann unsicher |
| P0\_DACH\_MAX\_1450 | Max | Und was ist, wenn der Werbeblock einfach nicht kommt? |  |
| P0\_DACH\_OPA\_1460 | Opa | Werbung kommt immer, Max. Das ist das Einzige im Fernsehen, auf das man sich seit fünfzig Jahren verlassen kann. |  |
| P0\_DACH\_MAX\_1462 | Max | Toll. Mein Rückweg ist ein Joghurt-Spot. |  |
| P0\_DACH\_MAX\_1322 | Max | Wie krieg ich Pixel vom Kabel? | Option Opa (bleibt); nur vor P1 (Hinweise zu P1 laut Spielsysteme, Wer hilft wann) |
| P0\_DACH\_OPA\_1324 | Opa | Mit Argumenten. Er versteht genau eins, und davon hab ich für Notfälle immer was im Haus. // Notproviant, Junge. In den Kisten unter der Treppe, wo auch sonst. | Hinweis P1, Stufe 1 (Thunfischdose); Kaskade |
| P0\_DACH\_OPA\_1326 | Opa | Und die Dose ist natürlich zu. Da hilft kein gutes Zureden, da hilft nur Kurbeln. // Der Dosenöffner liegt hier oben auf der Werkbank, gleich neben dem halben Regenschirm. | Hinweis P1, Stufe 2 (Dosenöffner); ersetzt 1324 beim nächsten Klick auf die Option, frühestens 30 Sekunden nach 1324; Kaskade |
| P0\_DACH\_OPA\_1328 | Opa | Hol die Thunfischdose aus den Kisten unter der Treppe und mach sie mit dem Dosenöffner von der Werkbank auf. // Dann hältst du sie dem Kater unter die Nase. Er ist schneller wach, als du „Lachs“ sagen kannst. | Hinweis P1, Stufe 3; ersetzt 1326 beim nächsten Klick auf die Option, frühestens 60 Sekunden nach 1326; vorher wiederholt Opa die letzte Stufe; Kaskade |
| P0\_DACH\_OPA\_1520 | Opa | Der Herr wünscht Porzellan. Ich wüsste da genau ein Stück im Haus, aber an dem hängt mein Herz. Und mein Nachmittag. | Hinweis P1, zweiter Teil (Napf), Stufe 1; dieselbe Option, sobald Pixel die Dose abgelehnt hat (Schalter P0\_PIXEL\_GEWECKT) |
| P0\_DACH\_OPA\_1524 | Opa | Meine Teetasse steht unten im Wohnzimmer auf dem Couchtisch. Der Tee darin ist kalt, den vermisst keiner. | Hinweis P1, zweiter Teil, Stufe 2; frühestens 30 Sekunden nach 1520 |
| P0\_DACH\_OPA\_1528 | Opa | Hol meine Teetasse aus dem Wohnzimmer und füll den Thunfisch aus der Dose hinein. // Dann stellst du sie dem Kater hin. Mit Untertasse wäre es stilvoller, aber die hab ich verbaut. | Hinweis P1, zweiter Teil, Stufe 3; frühestens 60 Sekunden nach 1524; Kaskade |
| P0\_DACH\_MAX\_1330 | Max | Warum eigentlich ich? | Option Opa |
| P0\_DACH\_OPA\_1340 | Opa | Weil du gerade der Einzige im Haus bist, der nichts zu tun hat. Und weil ich dir vertraue, Junge. Das auch. | zwinkert |
| P0\_DACH\_MAX\_1470 | Max | Danke. Glaube ich zumindest. |  |
| P0\_DACH\_OPA\_1480 | Opa | Gern geschehen. Und guck nicht so. Ich hatte in deinem Alter auch nichts zu tun, und sieh dir an, was aus mir geworden ist. |  |
| P0\_DACH\_MAX\_1350 | Max | Was ist drüben gefährlich? | Option Opa (bleibt) |
| P0\_DACH\_OPA\_1360 | Opa | Alles, was du anfasst, ohne es dir vorher anzusehen. Ansehen kostet nichts, Junge. Anfassen manchmal die Augenbrauen. | Hinweis auf den Rechtsklick |
| P0\_DACH\_MAX\_1362 | Max | Opa, was hat es mit dem roten Kreis auf sich? | Option Opa (bleibt); nach der Nahansicht Kalender, nur vor P3 |
| P0\_DACH\_OPA\_1364 | Opa | Der Kreis? Ach, der. Das ist … ein Kreis. Kreise sind wichtig. Sie sind rund. Ja. Genau. | weicht aus, schaut weg |
| P0\_DACH\_PIX\_1366 | Pixel | Er lügt, und ich rieche es. Lügen riechen bei Menschen immer ein wenig nach Angst. // Die Lüge deines Großvaters riecht außerdem nach Kalender. Ich wusste nicht, dass Kalender riechen. | Hinweis auf Omas Geburtstag, Kaskade |
| P0\_DACH\_MAX\_1370 | Max | Ich muss noch was anderes machen. | Option Opa, beendet das Gespräch |
| P0\_DACH\_OPA\_1380 | Opa | Dann mach. Der Fernseher läuft nicht weg. Hoffe ich jedenfalls. | sieht den Zapp-O-Mat prüfend an |
| P0\_DACH\_MAX\_1390 | Max | Kommst du mit? | Option Pixel; nach P1 |
| P0\_DACH\_PIX\_1400 | Pixel | Ich komme nirgendwo mit. Ich werde mitgenommen, und zwar, wenn möglich, getragen. // Selbst gelaufen bin ich zuletzt, als die Nachbarin Lachs gegrillt hat, und das war ein Ausnahmefall. | Kaskade |
| P0\_DACH\_MAX\_1402 | Max | Also ja. |  |
| P0\_DACH\_PIX\_1404 | Pixel | Also ja. Aber unter Protest. |  |
| P0\_DACH\_MAX\_1410 | Max | Was weißt du über Opas Erfindungen? | Option Pixel (bleibt); nach P1 |
| P0\_DACH\_PIX\_1420 | Pixel | Ich habe auf jeder einzelnen geschlafen, eine nach der anderen, und kann dir daher Folgendes sagen: // Alle halten wunderbar warm. Keine einzige funktioniert. Und eine davon fliegt. | Hinweis auf den Toaster, Kaskade |
| P0\_DACH\_MAX\_1490 | Max | Welche fliegt? |  |
| P0\_DACH\_PIX\_1500 | Pixel | Der Toaster dort drüben. Er steht da und tut, als wäre er bloß ein Toaster. // Glaub ihm kein Wort. Ich habe ihn einmal fliegen sehen, und seitdem frühstücke ich nicht mehr in seiner Nähe. |  |
| P0\_DACH\_MAX\_1430 | Max | Schlaf ruhig weiter. | Option Pixel, beendet das Gespräch |
| P0\_DACH\_PIX\_1440 | Pixel | Endlich ein vernünftiger Vorschlag. Weck mich, wenn es Fisch gibt. Wenn es brennt, reicht ein Zettel. | rollt sich ein |

## 3. Rätsel P1: Der schlafende Kater

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_DACH\_MAX\_0210 | Max | Pixel liegt auf dem Stromkabel. Er hat sich zielsicher den wärmsten Platz im ganzen Haus ausgesucht. Respekt. | Ansehen: Pixel; vor P1 |
| P0\_DACH\_MAX\_0212 | Max | Pixel sitzt auf der Werkbank und verdaut. Er macht das mit erstaunlich viel Würde. | Ansehen: Pixel; nach P1 |
| P0\_DACH\_MAX\_0213 | Max | Er schnurrt im Schlaf. Oder er knurrt. Bei Pixel hab ich den Unterschied noch nie gehört. | Ansehen: Pixel, zweites Mal; vor P1 |
| P0\_DACH\_PIX\_0215 | Pixel | Wenn du mich noch einmal so ansiehst, fange ich an zu schnurren. // Das ist eine Drohung. | Ansehen: Pixel, zweites Mal; nach P1 |
| P0\_DACH\_MAX\_0220 | Max | Ich krieg ihn nicht hoch. Er wiegt ungefähr so viel wie ein voller Umzugskarton, und er hält sich am Kabel fest. | Benutzen: Pixel |
| P0\_DACH\_MAX\_0222 | Max | Ich zieh noch mal. Er wird dabei schwerer. Ich glaube, das macht er absichtlich. | Pixel wecken, zweiter Versuch (character_pixel.gd) |
| P0\_DACH\_MAX\_0224 | Max | Mit Ziehen wird das nichts. Pixel steht nur für eine Sache auf, und die riecht nach Fisch. | Pixel wecken, dritter Versuch (character_pixel.gd) |
| P0\_DACH\_OPA\_0230 | Opa | Den kriegst du so nicht weg. Der Kater schläft wie ein Stein. Wie ein sehr beleidigter Stein. | nach zwei Versuchen |
| P0\_DACH\_MAX\_0240 | Max | Opas Werkzeugkiste: Schraubenzieher, Draht und eine Rolle Pfefferminz. Opa hat ein ganz eigenes System. | Ansehen: Werkzeugkiste |
| P0\_DACH\_MAX\_0245 | Max | Unter dem Draht liegt ein Zettel: „Werkzeug für Notfälle. Und für Pixel.“ Ich glaube, das meint dasselbe. | Ansehen: Werkzeugkiste, zweites Mal |
| P0\_DACH\_MAX\_0260 | Max | Auf der Werkbank liegt ein Dosenöffner zum Kurbeln, zwischen einer halben Zahnbürste und einem halben Regenschirm. // Der Dosenöffner ist wenigstens ganz. | Nehmen: Dosenöffner |
| P0\_DACH\_MAX\_0270 | Max | Die Dose ist zu, und ich hab ehrlich keine Lust, sie mit den Zähnen aufzumachen. | Thunfischdose auf Pixel (noch zu) |
| P0\_DACH\_MAX\_0280 | Max | Und … Zisch. | Dosenöffner mit Thunfischdose; die Dose ist jetzt offen (Schalter P0\_DOSE\_OFFEN), Pixel schläft weiter |
| P0\_DACH\_MAX\_0282 | Max | Puh, das riecht man bestimmt durchs ganze Haus. Wenn Pixel davon nicht wach wird, muss ich ihm die Dose wohl unter die Nase halten. | nach 0280 |
| P0\_DACH\_MAX\_0285 | Max | Hey, Pixel. Riech mal, was ich hier hab. | Offene Thunfischdose auf Pixel; weckt ihn (Schalter P0\_PIXEL\_GEWECKT), weiter mit 0290 bis 0366 |
| P0\_DACH\_NAR\_0290 | – | Pixel hebt die Nase. Ein Auge geht auf. Dann das zweite. | Szene, ohne Text, nur Animation |
| P0\_DACH\_OPA\_0300 | Opa | Ah, er lebt! Warte, ich schalte ihm den Lautsprecher ein. | drückt aufs Halsband |
| P0\_DACH\_PIX\_0310 | Pixel | Wer. Hat. Mich. Geweckt. | Halsband leuchtet türkis |
| P0\_DACH\_PIX\_0320 | Pixel | Ich lag auf dem einzigen warmen Kabel dieses Dachbodens, einem Platz, den ich mir über Jahre erarbeitet habe. // Und ich war mitten in einem Traum von einem Lachs, der größer war als ich und sich trotzdem nicht gewehrt hat. // So einen Traum bekommt man nicht zweimal, junger Mann. |  |
| P0\_DACH\_MAX\_0330 | Max | Moment mal. Der redet? |  |
| P0\_DACH\_PIX\_0340 | Pixel | Der redet seit Jahren. Es hat ihm bisher bloß niemand zugehört, und das trage ich keinem nach. Fast keinem. // Aber genug von mir. Ist das Thunfisch in Lake oder in Öl? |  |
| P0\_DACH\_MAX\_0350 | Max | In Lake. Steht drauf. |  |
| P0\_DACH\_PIX\_0360 | Pixel | In Lake. Natürlich. Man serviert einem Kater meines Ranges Fisch in Salzwasser, als wäre er ein gewöhnlicher Hafenkater. // Und dann auch noch aus der Dose. Aus dem Blech esse ich nicht, das liegt unter meinem Niveau. | rührt die Dose nicht an |
| P0\_DACH\_MAX\_0362 | Max | Du hast eben noch auf einem Stromkabel geschlafen. |  |
| P0\_DACH\_PIX\_0364 | Pixel | Auf einem warmen Stromkabel, das ist ein Unterschied. Ich esse von Porzellan oder gar nicht. // Weck mich wieder, wenn angerichtet ist. | legt den Kopf wieder ab, bleibt auf dem Kabel |
| P0\_DACH\_OPA\_0366 | Opa | Porzellan? Das gute Geschirr hab ich vor Jahren zu Isolatoren umgebaut. Bis auf ein einziges Stück, und das rück ich nicht raus. | brummt |
| P0\_DACH\_MAX\_0367 | Max | Bitte sehr: Thunfisch an kaltem Tee, serviert in Opas Teetasse. | Gefüllte Teetasse auf Pixel; löst P1, weiter mit 0368 bis 0390 |
| P0\_DACH\_PIX\_0368 | Pixel | Fisch an kaltem Tee, in Porzellan mit Goldrand. So bewirtet man einen Kater von Welt. Den Tee lasse ich selbstverständlich stehen. // Gib her, bevor ich es mir anders überlege. | frisst, wechselt vom Kabel auf die Werkbank |
| P0\_DACH\_OPA\_0369 | Opa | Meine Teetasse! Die mit dem Goldrand, aus der trinke ich seit dreißig Jahren meinen Nachmittagstee! // Die spül ich dreimal. Mindestens. | sieht Pixel aus der Tasse fressen |
| P0\_DACH\_OPA\_0370 | Opa | Er ist wach! Wunderbar. Pixel kommt mit dir, Max. Er kennt jede Sendung, die je gelaufen ist, und er kennt alle Antworten. | schaltet nebenbei den Zapp-O-Mat ein, der Bildschirm rauscht |
| P0\_DACH\_PIX\_0380 | Pixel | Ich kenne tatsächlich alle Antworten. Ich gebe sie nur ungern heraus, denn Wissen sollte man, genau wie Thunfisch, nicht verschwenden. // Wer also festhängt, darf meine Pfote drücken. Höflich, bitte. Und nicht zu oft. | Hilfe-Pfote leuchtet zum ersten Mal auf, Kaskade |
| P0\_DACH\_MAX\_0390 | Max | Ein Kater mit eingebauter Hilfefunktion. Ich hab schon Schlimmeres heruntergeladen. |  |

## 4. Rätsel P2: Nur Rauschen

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_DACH\_MAX\_0400 | Max | Der Zapp-O-Mat ist aus. Solange Pixel auf dem Kabel liegt, traut sich Opa nicht, ihn einzuschalten. | Ansehen: Zapp-O-Mat; vor P1 |
| P0\_DACH\_MAX\_0405 | Max | Der Bildschirm ist schwarz, und ich sehe mein Spiegelbild. Es hat auch keinen Empfang. | Ansehen: Zapp-O-Mat, zweites Mal; vor P1 |
| P0\_DACH\_MAX\_0410 | Max | Er ist an, aber er zeigt nichts. Es sieht aus, als hätte ein Ladebildschirm irgendwann einfach aufgegeben. | Ansehen: Zapp-O-Mat (rauschend); nach P1, vor P2 |
| P0\_DACH\_MAX\_0415 | Max | Ohne Antenne gibt's nur Schnee. Opa sagt was von „Modell Kleiderbügel“. Ich hoffe sehr, das war bildlich gemeint. | Ansehen: Zapp-O-Mat (rauschend), zweites Mal; nach P1, vor P2 |
| P0\_DACH\_MAX\_0418 | Max | Antenne drauf, Bild da. Ein Fortschritt. Leider läuft gerade nichts, wofür sich das Aufstehen gelohnt hätte. | Ansehen: Zapp-O-Mat; nach P2 |
| P0\_DACH\_PIX\_0420 | Pixel | Das nennt man Schnee, junger Mann. Früher, als das Fernsehen noch Anstand hatte, war nachts irgendwann Sendeschluss. // Dann kam das Rauschen, und anständige Leute gingen schlafen. Ich habe stattdessen zugesehen. Stundenlang. |  |
| P0\_DACH\_MAX\_0430 | Max | Moment. Das Programm war einfach … vorbei? Und dann kam nichts mehr? Mit Absicht? |  |
| P0\_DACH\_OPA\_0440 | Opa | Die Antenne fehlt! Mein Empfangsorgan, Modell Kleiderbügel. Ich hab sie verliehen. Oder irgendwo eingebaut. Eins von beiden. |  |
| P0\_DACH\_MAX\_0450 | Max | Opas Kleiderschrank. Drei Strickjacken, alle braun, und in allen Taschen steckt Werkzeug. | Ansehen: Kleiderschrank |
| P0\_DACH\_MAX\_0455 | Max | Ganz hinten hängt noch eine vierte, eine grüne. Die trägt er nur zu besonderen Anlässen, und bisher gab es keinen. | Ansehen: Kleiderschrank, zweites Mal |
| P0\_DACH\_MAX\_0460 | Max | Ein Kleiderbügel aus Draht, ganz ohne Hemd. Er sieht ein bisschen traurig aus. | Nehmen: Drahtkleiderbügel |
| P0\_DACH\_MAX\_0470 | Max | Wenn ich den hier knicke und da biege … Jetzt sieht er aus wie ein Hase, der Empfang hat. Mehr muss eine Antenne ja nicht können. | Ungebogener Bügel auf Zapp-O-Mat nach P1 (Max biegt ihn, dann folgt 0480 direkt); optional auch beim Anwenden des Bügels auf sich selbst im Inventar |
| P0\_DACH\_MAX\_0480 | Max | So, die Antenne sitzt. Damit bin ich ab heute Techniker. | Antenne auf Zapp-O-Mat; nach P1, löst P2 |
| P0\_DACH\_PIX\_0490 | Pixel | Früher war das ein ehrbarer Beruf. Techniker kamen mit Koffer und Krawatte ins Haus, und man bot ihnen Kekse an. // Ich biete dir nichts an. Nur damit du Bescheid weißt. |  |
| P0\_DACH\_OPA\_0500 | Opa | Das Bild ist da! Jetzt brauchen wir bloß noch den richtigen Kanal. Welcher war das noch gleich? | Rauschen wird bunter |

## 5. Rätsel P3: Der richtige Kanal

Opas Ausrede zum roten Kreis (1362 bis 1366) steht als Option im Gesprächsbaum, Abschnitt 2b.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_DACH\_OPA\_0610 | Opa | Ich hab ihn mir aufgeschrieben, ganz bestimmt. Irgendwo, wo ich jeden Tag hingucke. | nach P2 |
| P0\_DACH\_MAX\_0620 | Max | Ein Kalender, und ein Tag ist dick rot eingekreist. Entweder ein Geburtstag oder ein Zahnarzttermin. Bei beiden würde Opa so gucken. | Ansehen: Kalender |
| P0\_DACH\_MAX\_0630 | Max | Und daneben, ganz klein mit Bleistift: „K3 – Schwurbelstein“. | nach 0620; öffnet die Nahansicht Kalender, Max kennt ab jetzt die Nummer |
| P0\_DACH\_MAX\_0670 | Max | Kanal 3. Da wären wir. | Benutzen: Drehknopf; nach P2 und nach 0630, löst P3 |
| P0\_DACH\_MAX\_0680 | Max | Kanal 4. Bunte Streifen und ein Pfeifton. Das Langweiligste, was ich heute gesehen hab. Und ich hab Opas Zeitung gesehen. | Benutzen: Drehknopf nach P2, bevor Max die Nummer kennt (Testbild Kanal 4) |
| P0\_DACH\_MAX\_0692 | Max | Ein großer Drehknopf am Zapp-O-Mat. Solange der Kasten nichts zeigt, ist er nur Deko mit Rillen. | Ansehen: Drehknopf; vor P2 |
| P0\_DACH\_MAX\_0694 | Max | Der Kanalknopf. Jetzt, wo Bild da ist, könnte ich was einstellen. // Ich könnte durch alle Kanäle drehen. Oder ich finde raus, welcher gemeint ist. | Ansehen: Drehknopf; nach P2 |
| P0\_DACH\_OPA\_0690 | Opa | Halt! Halt, halt! Erst die Tasche! | Bildschirm zeigt den Wirbel |

## 6. Die Reisetasche

Kurze Szene, führt die Reisetasche ein. Im Prolog gibt es nur das Pflichtfach; die Wahlfächer öffnen sich ab der Rückkehr aus Welt 1.

| ID | Sprecher | Text | Regie |
| --- | --- | --- | --- |
| P0\_DACH\_OPA\_0810 | Opa | Meine Reisetasche. Notizbuch und Thunfisch reisen immer mit, das ist das Pflichtfach. Alles andere entscheidest du. | reicht die Tasche |
| P0\_DACH\_PIX\_0820 | Pixel | Der Thunfisch ist die erste vernünftige Entscheidung, die heute in diesem Haus getroffen wurde. |  |
| P0\_DACH\_OPA\_0830 | Opa | Und das hier liest du erst, wenn du drüben bist. Versprochen? | steckt einen Zettel ein |
| P0\_DACH\_MAX\_0840 | Max | Ein Zettel, den ich nicht lesen darf. Opa, das ist der fieseste Spoiler, den es gibt. | Ansehen: Opas Zettel |
| P0\_DACH\_MAX\_0842 | Max | Ich halte ihn gegen das Licht. Opa ruft: „Ich seh das!“ Er sieht es nicht. | Ansehen: Opas Zettel, zweites Mal |
| P0\_DACH\_MAX\_0846 | Max | Opa. Er strahlt, als hätte er gerade das Rad erfunden. Daneben liegt schon der Bauplan für ein eckiges. | Ansehen: Opa |
| P0\_DACH\_OPA\_0845 | Opa | Drüben vergeht die Zeit anders als hier. Hier vergeht sie normal. Also beeil dich trotzdem. | ernst, dann grinst er |
| P0\_DACH\_PIX\_0850 | Pixel | Ich möchte zu Protokoll geben, dass ich Reisen hasse. // Zeitreisen hasse ich noch mehr, weil man danach nie weiß, wann es Frühstück gibt. // Und Fernsehreisen hasse ich, glaube ich, am allermeisten. Ich habe nur noch keine gemacht. |  |
| P0\_DACH\_OPA\_0860 | Opa | Viel Glück! Und bring das Ei heil zurück! Und lies den Zettel erst drüben, hörst du? | Max berührt den Bildschirm |
| P0\_DACH\_MAX\_0870 | Max | Moment, hab ich jetzt eigentlich zugestimmt? Ich glaub nicht, dass ich zugestimmt hab … | wird eingesaugt |
| P0\_DACH\_PIX\_0880 | Pixel | Miiiaaau! | hinterher; Lautsprecher: „Übersetzung nicht verfügbar“ |

## 7. Nur zum Ansehen auf dem Dachboden

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_DACH\_MAX\_0910 | Max | Ein ausgestopfter Fisch, und auf dem Schild darunter steht „Testpilot“. Ich will die Geschichte dazu gar nicht hören. | Ansehen: Ausgestopfter Fisch |
| P0\_DACH\_MAX\_0915 | Max | Er trägt einen winzigen Schnorchel. Opa hat wirklich an alles gedacht, bloß nicht daran, was der Fisch davon hält. | Ansehen: Ausgestopfter Fisch, zweites Mal |
| P0\_DACH\_MAX\_0918 | Max | Eine Kiste voller Fernbedienungen. Opa wirft keine weg, auch wenn das Gerät dazu längst beim Sperrmüll ist. | Ansehen: Kiste mit Fernbedienungen; vor P1 |
| P0\_DACH\_PIX\_0920 | Pixel | Siebzehn Fernbedienungen liegen in dieser Kiste. Siebzehn. // Und wie es das Schicksal so will, ist die eine, die man braucht, nie darunter. | Ansehen: Kiste mit Fernbedienungen; nach P1 |
| P0\_DACH\_PIX\_0925 | Pixel | Ich habe nachgezählt, es sind immer noch siebzehn. Eine fehlt, und ich weiß sehr genau, welche. // Ich sage es nur nicht, weil mich bisher niemand höflich danach gefragt hat. | Ansehen: Kiste mit Fernbedienungen, zweites Mal; nach P1 |
| P0\_DACH\_MAX\_0930 | Max | Ein Poster mit einer Pyramide und eins mit einer Neonstadt. Opa fährt nie in den Urlaub. Der plant was. | Ansehen: Poster |
| P0\_DACH\_MAX\_0935 | Max | Am Rand hat Opa notiert: „Sonnencreme. Thunfisch. Max?“ Ich stehe also auf einer Packliste. Mit Fragezeichen. | Ansehen: Poster, zweites Mal |
| P0\_DACH\_MAX\_0940 | Max | Ein Toaster mit Propeller. Opa wollte das Frühstück ans Bett fliegen lassen. Es ist nie angekommen. | Ansehen: Toaster |
| P0\_DACH\_MAX\_0942 | Max | Am Propeller klebt noch ein Krümel. Der Toaster hat den Flug überlebt, der Toast leider nicht. | Ansehen: Toaster, zweites Mal |
| P0\_DACH\_MAX\_0943 | Max | Opas Staubsauger-Prototyp. Er sieht aus, als würde er lieber Möbel einsaugen als Staub. | Ansehen: Opas Staubsauger-Prototyp; vor P1 |
| P0\_DACH\_PIX\_0945 | Pixel | Das ist der Staubsauger deines Großvaters. Er hat einmal mein Ohr angesaugt, ohne Vorwarnung und ohne sich danach zu entschuldigen. // Seitdem gilt zwischen uns eine klare Abmachung: Er bleibt aus, und ich bleibe weg. | Ansehen: Opas Staubsauger-Prototyp; nach P1 |
| P0\_DACH\_PIX\_0946 | Pixel | Er hat geblinzelt. Mit dem Schalter. Ich habe es genau gesehen. // Wir werden darüber nicht weiter sprechen, und du wirst ihn auch nicht anfassen. | Ansehen: Opas Staubsauger-Prototyp, zweites Mal; nach P1 |
| P0\_DACH\_MAX\_0948 | Max | Opas Kochbuch. Fast jede Seite hat einen Fettfleck, eine hat ein Eselsohr. | Ansehen: Kochbuch; vor P1 |
| P0\_DACH\_PIX\_0950 | Pixel | Ein Eselsohr auf einer Seite voller Fettflecken. Ein Kater merkt sich so etwas, weil es meistens mit Sahne zu tun hat. // Dein Großvater merkt es sich offenbar nicht, sonst bräuchte er kein Eselsohr. | Ansehen: Kochbuch; nach P1 |
| P0\_DACH\_PIX\_0955 | Pixel | Neben dem Rezept stehen ein Datum und ein Herz, mit Bleistift gemalt. // Und darunter, sehr klein und sehr zittrig: „Nicht wieder vergessen.“ Ich finde das rührend. Und verdächtig. | Ansehen: Kochbuch, zweites Mal; nach P1 |
| P0\_DACH\_MAX\_0960 | Max | Eine Platte: „Schlager für Erfinder, Folge 3“. Das heißt, irgendwo gibt es noch zwei, die schlimmer sind. | Ansehen: Plattenspieler |
| P0\_DACH\_MAX\_0965 | Max | Opa hat auf der Hülle ein Lied angekreuzt: „Mein Herz ist ein Lötkolben“. Ich hab jetzt schon Angst vor der Melodie. | Ansehen: Plattenspieler, zweites Mal |
| P0\_DACH\_MAX\_0970 | Max | Der Ohrensessel. Er hat Opas Form. Wenn ich mich reinsetze, will ich plötzlich was erfinden. | Ansehen: Ohrensessel |
| P0\_DACH\_MAX\_0975 | Max | In der Ritze steckt was Schwarzes mit Knöpfen. Kurz hab ich auf die Fernbedienung gehofft. Es ist ein Brillenetui. | Ansehen: Ohrensessel, zweites Mal |
| P0\_DACH\_MAX\_0980 | Max | Eine Werkbank voller halb fertiger Erfindungen. Das kommt mir aus meinem Hausaufgaben-Ordner bekannt vor. | Ansehen: Werkbank |
| P0\_DACH\_MAX\_0985 | Max | Eine halbe Zahnbürste mit Motor, ein halber Regenschirm mit Lampe. Opa erfindet immer nur die erste Hälfte. | Ansehen: Werkbank, zweites Mal |
| P0\_DACH\_MAX\_0990 | Max | Das Dachfenster. Draußen ist die Welt. Die wird, wenn du mich fragst, sowieso überbewertet. | Ansehen: Dachfenster |
| P0\_DACH\_MAX\_0995 | Max | Auf dem Glas sitzt eine Taube und guckt rein. Sie findet uns genauso komisch wie wir sie. | Ansehen: Dachfenster, zweites Mal |
| P0\_DACH\_MAX\_1000 | Max | Da geht's runter zum Sofa. Aber Pixel ist wach, und das Passwort liegt hier oben, also bleib ich. | Benutzen: Bodenluke; nach P1, vor P3 |
| P0\_DACH\_MAX\_1005 | Max | Ich hatte mich schon an die Luke gekniet. Dann hab ich an das Passwort gedacht und bin wieder aufgestanden. | Benutzen: Bodenluke, zweites Mal; nach P1, vor P3 |
| P0\_DACH\_MAX\_1020 | Max | Na gut, noch mal runter. Aber am Sofa geh ich vorbei, ohne hinzugucken. | Benutzen: Bodenluke; vor P1; Max steigt hinunter |
| P0\_DACH\_MAX\_1025 | Max | Und wieder runter. Die Treppe erkennt mich inzwischen am Schritt. | Benutzen: Bodenluke, zweites Mal; vor P1; Max steigt hinunter |
| P0\_DACH\_MAX\_1010 | Max | Die Bodenluke. Da unten wartet das Sofa. Ich sehe es nicht, aber ich spüre, dass es an mich denkt. | Ansehen: Bodenluke |
| P0\_DACH\_MAX\_1015 | Max | Ich hab kurz runtergehorcht. Das Sofa schweigt. Es hat Zeit. | Ansehen: Bodenluke, zweites Mal |

## 7b. Benutzen auf dem Dachboden

Linksklick auf Deko-Objekte: eigene Zeilen statt Ersatzzeilen, ohne Fehler-Jingle. Beim zweiten Klick die „zweites Mal“-Zeile, danach abwechselnd eine von beiden (Spiel.benutzen). Gelten auch in den Zwischenspielen, solange dort nichts Eigenes steht.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_DACH\_MAX\_1610 | Max | Da drin beißt garantiert irgendwas. Meine Finger bleiben draußen, die brauch ich noch zum Zocken. | Benutzen: Werkzeugkiste |
| P0\_DACH\_MAX\_1615 | Max | Unterm Deckel hat ein Maßband nach mir geschnappt. Der Deckel ist wieder zu, das Maßband ist sauer. | Benutzen: Werkzeugkiste, zweites Mal |
| P0\_DACH\_MAX\_1620 | Max | Opas Strickjacke anziehen? Ich hab noch einen Ruf zu verlieren. Klein, aber meiner. | Benutzen: Kleiderschrank |
| P0\_DACH\_MAX\_1625 | Max | Ich hab die grüne Strickjacke angefasst. Sie ist viel weicher, als sie aussieht. Das erzähl ich niemandem. | Benutzen: Kleiderschrank, zweites Mal |
| P0\_DACH\_MAX\_1630 | Max | Ich blätter nicht weiter. Ich will nicht wissen, was Opa im Dezember vorhat. | Benutzen: Kalender |
| P0\_DACH\_MAX\_1635 | Max | Okay, ich hab doch geblättert. Im Dezember steht bloß „Pixel: Lachs“. Immerhin plant hier jemand voraus. | Benutzen: Kalender, zweites Mal |
| P0\_DACH\_MAX\_1640 | Max | Der guckt so vorwurfsvoll, als hätte ich ihn ausgestopft. Den lass ich lieber in Ruhe. | Benutzen: Ausgestopfter Fisch |
| P0\_DACH\_MAX\_1645 | Max | Ich hab ihn doch angetippt, und der Schnorchel ist abgefallen. Ich steck ihn ganz schnell wieder dran. | Benutzen: Ausgestopfter Fisch, zweites Mal |
| P0\_DACH\_MAX\_1650 | Max | Ich drück auf allen rum. Irgendwo in der Nachbarschaft geht ein Garagentor auf. Wir haben keine Garage. | Benutzen: Kiste mit Fernbedienungen |
| P0\_DACH\_MAX\_1655 | Max | Noch mal gedrückt, und im Haus gegenüber geht das Licht aus. Ich hör jetzt besser auf. | Benutzen: Kiste mit Fernbedienungen, zweites Mal |
| P0\_DACH\_MAX\_1660 | Max | Ich lass das Poster hängen. Die Kreuze darauf hat Opa gemacht, und die sollen bleiben, wo sie sind. | Benutzen: Poster |
| P0\_DACH\_MAX\_1665 | Max | Die Ecke ist wieder festgedrückt. Das ist bis jetzt mein größter Beitrag zur Rettung der Welt. | Benutzen: Poster, zweites Mal |
| P0\_DACH\_MAX\_1670 | Max | Brot hab ich eh keins dabei. Und wenn das Ding abhebt, will ich nicht schuld sein. | Benutzen: Toaster |
| P0\_DACH\_MAX\_1675 | Max | Hebel angetippt, und der Propeller hat sich einmal gedreht. Ganz langsam. Wie eine Drohung. | Benutzen: Toaster, zweites Mal |
| P0\_DACH\_OPA\_1676 | Opa | Nicht den Hebel! Der hat noch Startfreigabe! | nach 1675 |
| P0\_DACH\_MAX\_1680 | Max | Wenn ich den einschalte, hält Pixel mir das bis an sein Lebensende vor. Und Kater werden alt. | Benutzen: Opas Staubsauger-Prototyp |
| P0\_DACH\_MAX\_1685 | Max | Der Schalter hat zurückgeguckt. Ich schwör's. | Benutzen: Opas Staubsauger-Prototyp, zweites Mal |
| P0\_DACH\_MAX\_1690 | Max | Ich koche nicht, ich bestelle. Das ist auch eine Kunst, sie wird bloß nicht anerkannt. | Benutzen: Kochbuch |
| P0\_DACH\_MAX\_1695 | Max | Ich hab doch reingeschaut. Die Seite mit dem Eselsohr ist voller Fettflecken und kleiner Herzchen. | Benutzen: Kochbuch, zweites Mal |
| P0\_DACH\_MAX\_1700 | Max | „Schlager für Erfinder“. Der Titel ist Warnung genug, die Platte bleibt in der Hülle. | Benutzen: Plattenspieler |
| P0\_DACH\_MAX\_1705 | Max | Nadel angetippt, ein einziger Ton. Und selbst der war schon Schlager. | Benutzen: Plattenspieler, zweites Mal |
| P0\_DACH\_OPA\_1706 | Opa | Lauter! | nach 1705 |
| P0\_DACH\_MAX\_1710 | Max | Ich setz mich da nicht rein. Ich kenne meine Schwächen, und dieser Sessel ist eine davon. | Benutzen: Ohrensessel |
| P0\_DACH\_MAX\_1715 | Max | Ich hab mich nur auf die Lehne gesetzt, und trotzdem zieht der Sessel an mir. Ich bleib lieber stehen. | Benutzen: Ohrensessel, zweites Mal |
| P0\_DACH\_MAX\_1720 | Max | Hier was fertig bauen wäre respektlos. Bei Opa bleibt alles halb fertig, das ist sein Stil. | Benutzen: Werkbank |
| P0\_DACH\_MAX\_1725 | Max | Eine Schraube angezogen, und hinten ist was umgefallen. Reiner Zufall, ganz bestimmt. | Benutzen: Werkbank, zweites Mal |
| P0\_DACH\_MAX\_1730 | Max | Da komm ich nicht ran. Und draußen ist sowieso nur Wetter. | Benutzen: Dachfenster |
| P0\_DACH\_MAX\_1735 | Max | Auf Zehenspitzen seh ich ein Stück Himmel. Keine Balken. Da oben gibt's also auch kein WLAN. | Benutzen: Dachfenster, zweites Mal |
| P0\_DACH\_MAX\_1740 | Max | Kein Strom. Pixel liegt auf dem Kabel und hält es warm. Mit seinem ganzen Gewicht. | Benutzen: Zapp-O-Mat; vor P1 |
| P0\_DACH\_MAX\_1745 | Max | Ich hab gegen das Gehäuse geklopft. Pixel hat ein Auge aufgemacht und es wieder zugemacht. Er gewinnt. | Benutzen: Zapp-O-Mat, zweites Mal; vor P1 |
| P0\_DACH\_MAX\_1750 | Max | Ich klopf drauf. Opa schwört, dass das hilft. Es hilft nicht. | Benutzen: Zapp-O-Mat; nach P1 |
| P0\_DACH\_MAX\_1755 | Max | Noch mal geklopft. Opa nennt das Fernsehtechnik von früher. Pixel nennt es Gewalt. | Benutzen: Zapp-O-Mat, zweites Mal; nach P1 |

## 7c. Weitere Dinge auf dem Dachboden

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_DACH\_MAX\_1810 | Max | Kartons bis unters Dach, und auf allen steht „Später“. | Ansehen: Umzugskartons |
| P0\_DACH\_MAX\_1815 | Max | Auf dem untersten steht „Später, wirklich“. Der ist von 1979. | Ansehen: Umzugskartons, zweites Mal |
| P0\_DACH\_MAX\_1820 | Max | Aufräumen? Ich bin zu Besuch, und Besuch räumt nicht auf. Das ist praktisch ein Gesetz. | Benutzen: Umzugskartons |
| P0\_DACH\_MAX\_1825 | Max | Einen hab ich hochgehoben, und der war leer. Opa hebt leere Kartons auf, falls er mal Kartons braucht. | Benutzen: Umzugskartons, zweites Mal |
| P0\_DACH\_MAX\_1830 | Max | Eine Steckdose. Da hängt der ganze Zapp-O-Mat dran, also im Grunde auch die Rettung der Welt. | Ansehen: Steckdose |
| P0\_DACH\_MAX\_1835 | Max | Daneben hat Opa geschrieben: „230 Volt. Nicht lecken.“ Ich will nicht wissen, für wen das gedacht war. | Ansehen: Steckdose, zweites Mal |
| P0\_DACH\_MAX\_1840 | Max | Ich steck da nichts ein und nichts aus. Ich hab Respekt vor Strom, und noch mehr vor Opa. | Benutzen: Steckdose |
| P0\_DACH\_MAX\_1845 | Max | Ich halte die Hand davor, und es kribbelt. Oder ich bilde mir das ein. Für mich reicht beides. | Benutzen: Steckdose, zweites Mal |

## 8. Fehlversuche mit eigener Zeile

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_DACH\_MAX\_1110 | Max | Pixel will keinen Draht. Pixel will Fisch. Ich hab das Gefühl, Pixel will immer Fisch. | Kleiderbügel auf Pixel |
| P0\_DACH\_PIX\_1120 | Pixel | Steck mich bitte nicht in den Fernseher. Ich habe als Antenne keinerlei Ausbildung. // Und der letzte Draht, den dein Großvater an mir befestigen wollte, liegt bis heute unter dem Ohrensessel. | Pixel-Feld der Inventarleiste auf Zapp-O-Mat; nach P1 |
| P0\_DACH\_MAX\_1130 | Max | Der Dosenöffner passt nicht in den Fernseher. Ich hab's ausprobiert, damit du es nicht musst. | Dosenöffner auf Zapp-O-Mat |
| P0\_DACH\_OPA\_1140 | Opa | Nicht am Knopf drehen, bevor das Bild da ist! Der Werbeblock ist für den Rückweg. // Fünf Sekunden Werbung, und schon bist du wieder hier. Keiner weiß, warum. | Drehknopf vor P2 |
| P0\_DACH\_MAX\_1150 | Max | Erst Strom, dann Empfang. Und für Strom muss der Kater vom Kabel. | Drahtkleiderbügel oder Antenne auf Zapp-O-Mat vor P1 |
| P0\_DACH\_OPA\_1160 | Opa | Für mich nicht, danke. Ich hatte schon Tee. Irgendwann diese Woche. | Teetasse auf Opa |
| P0\_DACH\_OPA\_1165 | Opa | Die ist für Pixel. Wenn ich ihm das Futter wegesse, schläft er nächste Woche auf meinem Gesicht. | Offene Thunfischdose auf Opa, vor P1 |
| P0\_DACH\_PIX\_1170 | Pixel | Ich schlafe, und zwar genau so lange, bis angerichtet ist. In Porzellan. | Offene Thunfischdose auf Pixel; nach dem Wecken |
| P0\_DACH\_MAX\_1180 | Max | Eine Tasse kalter Tee macht auf Pixel keinen Eindruck. Auf mich ehrlich gesagt auch nicht. | Teetasse mit kaltem Tee auf Pixel |

## 8b. Zurufe

Pixel und Opa kommentieren ungefragt, wenn der Spieler 45 Sekunden nichts tut. Zufällig gezogen, nie zweimal hintereinander.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_WOHN\_OPA\_1210 | Opa | Max! Bist du noch da, oder bist du schon eingeschlafen? | Wohnzimmer, aus dem Off; vor dem Dachboden |
| P0\_WOHN\_MAX\_1220 | Max | Ohne WLAN vergeht die Zeit langsamer. Ich bin ziemlich sicher, dass das Physik ist. | Wohnzimmer |
| P0\_DACH\_PIX\_1230 | Pixel | Ich würde ja helfen, wirklich. Aber ich bin gerade so vorbildlich liegen geblieben, // und es wäre eine Sünde, diese Haltung für etwas so Gewöhnliches wie Hilfe aufzugeben. | Dachboden; nach P1 |
| P0\_DACH\_PIX\_1240 | Pixel | Der Fernseher starrt dich an, und du starrst zurück. Ich kenne solche Duelle von der Fensterbank. // Einer von euch muss irgendwann nachgeben, und ich wette meinen Thunfisch, dass du es bist. | Dachboden; nach P1, vor P3 |

## 8c. Hinweise der Hilfe-Pfote (P0\_HINT)

Ab P1 gibt Pixel die Hinweise über die Pfote (P1 selbst über Opa, Abschnitt 2b). Schema wie in Welt 1: P0\_HINT\_PIX\_RRSK, RR Rätselnummer, S Stufe, K Teilschritt (0). Datei game/daten/hinweise/prolog.json. Stufe 3 bleibt eindeutig, darf aber in Pixels Ton verpackt sein.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_HINT\_PIX\_0210 | Pixel | Ein Fernseher ohne Antenne ist ungefähr so nützlich wie ein Napf ohne Futter. // Man kann ihn ansehen, man kann ihn bedauern, aber satt wird davon niemand. | P2, Stufe 1 |
| P0\_HINT\_PIX\_0220 | Pixel | Im Schrank deines Großvaters hängt allerlei gebogener Draht. Er nennt das Garderobe. // Ich nenne es Material. | P2, Stufe 2; ohne HAT\_DRAHTKLEIDERBUEGEL |
| P0\_HINT\_PIX\_0225 | Pixel | Der Draht in deiner Tasche hängt sonst Hemden auf. Für Fernseher taugt er auch, vor allem oben drauf. | P2, Stufe 2; nur HAT\_DRAHTKLEIDERBUEGEL |
| P0\_HINT\_PIX\_0230 | Pixel | Nimm den Kleiderbügel aus dem Schrank und steck ihn oben auf den Fernseher. // Ich würde es selbst tun, aber ich habe Pfoten und einen Ruf. | P2, Stufe 3; ohne HAT\_DRAHTKLEIDERBUEGEL |
| P0\_HINT\_PIX\_0235 | Pixel | Steck den Kleiderbügel aus deiner Tasche oben auf den Fernseher. // Ich würde es selbst tun, aber ich habe Pfoten und einen Ruf. | P2, Stufe 3; nur HAT\_DRAHTKLEIDERBUEGEL |
| P0\_HINT\_PIX\_0310 | Pixel | Dein Großvater schreibt sich alles irgendwohin, weil er sonst alles vergisst. // Meistens an die Wand, gelegentlich auf mich. | P3, Stufe 1 |
| P0\_HINT\_PIX\_0320 | Pixel | Sieh dir den Kalender genauer an, und zwar nicht nur den roten Kreis. // Der Kreis ist ein anderes Problem. Seins. | P3, Stufe 2 |
| P0\_HINT\_PIX\_0330 | Pixel | Auf dem Kalender steht die Kanalnummer. Stell sie am Drehknopf ein. So einfach ist das, und trotzdem musste ich es sagen. | P3, Stufe 3 |
| P0\_HINT\_PIX\_0010 | Pixel | Es ist alles erledigt. Jetzt fehlt nur noch, dass du in den Fernseher steigst. // Ich warte so lange. Katzen sind hervorragend im Warten, wir haben es jahrhundertelang geübt. | nichts offen (nur nach P3, bis der Wirbel Max einsaugt) |
| P0\_HINT\_PIX\_9995 | Pixel | Ich denke noch nach. Von außen sieht das aus wie Schlafen, ich weiß. // Es ist trotzdem Denken, nur eben mit geschlossenen Augen und gelegentlichem Schnarchen. | Wartezeile, nächste Stufe noch gesperrt |

## 8d. Inventar ansehen (INV)

Rechtsklick auf einen Gegenstand in der Inventarleiste. Das Notizbuch öffnet sich beim Ansehen selbst und braucht keine Zeile; Opas Zettel hat seine Zeile schon in Abschnitt 6 (0840); lesen darf Max ihn erst drüben.

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_INV\_MAX\_0010 | Max | Thunfisch in Lake. Für so eine Dose hat Pixel sogar schon mal freiwillig den Ohrensessel geräumt. | Ansehen: Thunfischdose, zu |
| P0\_INV\_MAX\_0012 | Max | Hinten steht: „Nach dem Öffnen rasch verbrauchen.“ Bei Pixel mach ich mir da keine Sorgen. | Ansehen: Thunfischdose, zu, zweites Mal |
| P0\_INV\_MAX\_0016 | Max | Die Dose ist offen, und meine Bauchtasche riecht jetzt für immer nach Fisch. Das war es hoffentlich wert. | Ansehen: Thunfischdose, offen |
| P0\_INV\_MAX\_0018 | Max | Ich halt sie lieber gerade. Lake in der Bauchtasche hatte ich noch nie, und das soll auch so bleiben. | Ansehen: Thunfischdose, offen, zweites Mal |
| P0\_INV\_MAX\_0020 | Max | Leer. Ich hab jeden Krümel in Opas Tasse gekratzt. Die Dose ist jetzt sauberer als die Tasse. | Ansehen: Thunfischdose, leer |
| P0\_INV\_MAX\_0025 | Max | Ich hab reingeschaut und sehe mich im Boden spiegeln. Ich sehe hungrig aus. Pixel übrigens auch. | Ansehen: Thunfischdose, leer, zweites Mal |
| P0\_INV\_MAX\_0030 | Max | Ein Dosenöffner. Opa nennt ihn Notfallwerkzeug, Pixel betet ihn vermutlich an. | Ansehen: Dosenöffner |
| P0\_INV\_MAX\_0035 | Max | Eine Kurbel und ein Zahn. Opa sagt, mehr braucht man nicht im Leben. Opa hat außerdem einen Akkuschrauber. | Ansehen: Dosenöffner, zweites Mal |
| P0\_INV\_MAX\_0040 | Max | Ein Bügel ohne Hemd. Bei Opa hat alles einen Zweitberuf, der hier wartet noch. | Ansehen: Drahtkleiderbügel, gerade |
| P0\_INV\_MAX\_0045 | Max | Ich bieg ihn, und er biegt sich zurück. Er hat noch seinen Stolz. | Ansehen: Drahtkleiderbügel, gerade, zweites Mal |
| P0\_INV\_MAX\_0050 | Max | Jetzt ist er eine Antenne. Oder moderne Kunst. Hauptsache, er hat Empfang. | Ansehen: Drahtkleiderbügel, antenne |
| P0\_INV\_MAX\_0055 | Max | Wenn ich ihn hochhalte, empfange ich vielleicht Radio, Außerirdische oder Opas Lieblingssender. Bei Opa ist das alles dasselbe. | Ansehen: Drahtkleiderbügel, antenne, zweites Mal |
| P0\_INV\_MAX\_0060 | Max | Opas Reisetasche. Sie riecht nach altem Leder und ganz leicht nach Thunfisch. Ich glaube, Pixel hat schon mal drin geschlafen. | Ansehen: Reisetasche |
| P0\_INV\_MAX\_0065 | Max | Innen klebt ein Zettel: „Max. Nicht verlieren.“ Ich weiß nicht genau, ob die Tasche gemeint ist oder ich. | Ansehen: Reisetasche, zweites Mal |
| P0\_INV\_MAX\_0070 | Max | Thunfisch in Opas Teetasse? So tief bin ich noch nicht gesunken. | Geschlossene Thunfischdose mit Teetasse |
| P0\_INV\_MAX\_0072 | Max | Thunfisch zum kalten Tee. Das ist jetzt entweder ein Napf oder das schlimmste Getränk der Welt. | Offene Thunfischdose mit Teetasse, jederzeit; die Tasse ist danach gefüllt |
| P0\_INV\_MAX\_0080 | Max | Opas Teetasse, mit kaltem Tee und einem halben Keks am Grund. Ich trag sie so vorsichtig wie ein rohes Ei. | Ansehen: Teetasse, kalt |
| P0\_INV\_MAX\_0085 | Max | Innen hat die Tasse braune Ränder wie die Jahresringe von einem Baum. Oma sagt, Opa spült sie nur zu Weihnachten. | Ansehen: Teetasse, kalt, zweites Mal |
| P0\_INV\_MAX\_0090 | Max | Thunfisch in kaltem Tee. In der Schulmensa hab ich schon Schlimmeres gesehen, aber nicht oft. | Ansehen: Teetasse, gefuellt |
| P0\_INV\_MAX\_0095 | Max | Der halbe Keks schwimmt jetzt oben. Pixel bekommt also sogar Nachtisch. | Ansehen: Teetasse, gefuellt, zweites Mal |

## 8e. Gespräch erschöpft (ABS)

Ein Klick auf die Figur, wenn im Gesprächsmenü nur noch „Tschüss“ übrig wäre: Das Menü öffnet sich nicht, die Figur sagt abwechselnd eine dieser beiden Zeilen. Kommt ein neues Thema dazu, öffnet sich das Menü wieder (Regel in `05-spielsysteme.md`).

| ID | Sprecher | Text | Auslöser |
| --- | --- | --- | --- |
| P0\_ABS\_OPA\_0010 | Opa | Junge, ich hab dir alles erklärt, was ich weiß. Jetzt muss ich weiterschrauben, die Zukunft schraubt sich nicht von allein. | Reden: Opa, Gespräch erschöpft |
| P0\_ABS\_OPA\_0020 | Opa | Später, Max. Ich hab gerade eine Idee, und sie ist schon halb fertig. Wie alle meine Ideen. | Reden: Opa, Gespräch erschöpft |

## 9. Ersatz-Zeilen (Auszug aus dem Pool)

Zufällig gezogen, wenn nichts Spezielles passt; gelten für das ganze Spiel. Max bleibt hier kurz, weil diese Zeilen oft kommen; Pixel darf ausholen.

| ID | Sprecher | Text |
| --- | --- | --- |
| SYS\_ERS\_MAX\_0010 | Max | Nein. |
| SYS\_ERS\_MAX\_0020 | Max | Das ergibt nicht mal in einer Serie Sinn, und da ergibt wenig Sinn. |
| SYS\_ERS\_MAX\_0030 | Max | Funktioniert nicht. |
| SYS\_ERS\_MAX\_0040 | Max | Ich könnte. Aber warum sollte ich? |
| SYS\_ERS\_MAX\_0050 | Max | Netter Versuch, Max. Nein, eigentlich gar nicht. |
| SYS\_ERS\_MAX\_0060 | Max | Das lass ich lieber. Sonst steht's morgen in den Kommentaren. |
| SYS\_ERS\_PIX\_0110 | Pixel | Interessant. Nein, Moment, ich habe es mir genauer angesehen. // Doch nicht interessant. Entschuldige die Aufregung. |
| SYS\_ERS\_PIX\_0120 | Pixel | Ich bin viel zu wichtig für so etwas. // Frag mich wieder, wenn es um Fisch geht oder um ein Kissen. |
| SYS\_ERS\_PIX\_0130 | Pixel | Das ist weder essbar noch zum Draufschlafen geeignet. // Damit fällt es in die große Kategorie der Dinge, die mich nichts angehen. |
| SYS\_ERS\_PIX\_0140 | Pixel | Meine Pfoten sind für Größeres bestimmt. // Für Thunfisch zum Beispiel, oder für das gelegentliche Umwerfen einer Vase. |
| SYS\_ERS\_MAX\_0070 | Max | Das ist eine Idee, die ich nicht mal Pixel erzählen würde, und der hält eh schon nichts von mir. |
| SYS\_ERS\_MAX\_0080 | Max | Hab ich mal in einer Serie gesehen. Die wurde danach abgesetzt. |
| SYS\_ERS\_MAX\_0090 | Max | Dafür gibt es bestimmt eine App. Nur hier halt nicht. |
| SYS\_ERS\_MAX\_0100 | Max | Das lade ich lieber nicht herunter. |
| SYS\_ERS\_MAX\_0110 | Max | Nö. Nächster Vorschlag, bitte. |
| SYS\_ERS\_MAX\_0120 | Max | Das wäre ein Cliffhanger, und zwar einer ohne Fortsetzung. |
| SYS\_ERS\_MAX\_0130 | Max | Opa würde jetzt sagen: Früher ging das. Bei Opa ging früher alles. |
| SYS\_ERS\_MAX\_0140 | Max | Lädt. Lädt immer noch. Ich nehm das als Nein. |
| SYS\_ERS\_MAX\_0150 | Max | Ich spür richtig, wie mein Akku sinkt. |
| SYS\_ERS\_MAX\_0160 | Max | Nicht mal mit Cheatcode. |
| SYS\_ERS\_MAX\_0170 | Max | Das passt so wenig zusammen wie Pixel und Höflichkeit. |
| SYS\_ERS\_MAX\_0180 | Max | Das überspring ich. So wie jedes Intro. |
| SYS\_ERS\_MAX\_0190 | Max | Dafür bin ich nicht ausgeschlafen genug. Ich bin selten ausgeschlafen genug. |
| SYS\_ERS\_MAX\_0200 | Max | Das steht in keiner Komplettlösung, und das hat bestimmt einen Grund. |
| SYS\_ERS\_MAX\_0210 | Max | Hm. Nein. Hm. Immer noch nein. |
| SYS\_ERS\_MAX\_0220 | Max | Das wäre eine Folge, die sich niemand zweimal anguckt. |
| SYS\_ERS\_MAX\_0230 | Max | Ich lass die Finger davon. Zumindest die meisten. |
| SYS\_ERS\_MAX\_0240 | Max | Mein Handy hätte das gewusst. Wenn es Empfang hätte. |
| SYS\_ERS\_MAX\_0250 | Max | Fast. Also, gar nicht. |
| SYS\_ERS\_PIX\_0150 | Pixel | Versuch es mit Thunfisch. Ich sage das nicht aus Eigennutz, // sondern weil die Erfahrung lehrt, dass sich fast jedes Problem mit Thunfisch lösen lässt. |
| SYS\_ERS\_PIX\_0160 | Pixel | Ich habe das gesehen, und ich werde es leider nie wieder vergessen. // Dabei vergesse ich sonst alles, was man nicht essen kann. |
| SYS\_ERS\_PIX\_0170 | Pixel | Nein. Und ich sage das als jemand, der seit Jahren beruflich Nein sagt. |
| SYS\_ERS\_PIX\_0180 | Pixel | Darauf kann man nicht schlafen. Ich habe es nicht ausprobiert, aber ich sehe so etwas. // Und worauf man nicht schlafen kann, hat in meinen Augen keinen Zweck. |
| SYS\_ERS\_PIX\_0190 | Pixel | Ich kannte einmal eine Katze, die genau das versucht hat. // Sie spricht bis heute nicht darüber, und wir respektieren das alle. |
| SYS\_ERS\_PIX\_0200 | Pixel | Das riecht nach einem Fehler. Und bevor du fragst: Ja, Fehler haben einen Geruch, // und meine Nase gehört zu den besten dieses Landkreises. |
| SYS\_ERS\_PIX\_0210 | Pixel | Ich könnte dir helfen. Ich könnte aber auch schlafen. // Du darfst raten, wofür ich mich entscheide. Weck mich bitte erst, wenn du die Antwort hast. |
| SYS\_ERS\_PIX\_0220 | Pixel | In meiner Jugend hat man so etwas einfach vom Tisch gestoßen. // Das war keine Lösung, aber es hat ungemein entspannt. |
| SYS\_ERS\_PIX\_0230 | Pixel | Meine Vorfahren wurden am Nil als Götter verehrt. // Ich glaube kaum, dass sie dafür so etwas getan haben. |
| SYS\_ERS\_PIX\_0240 | Pixel | Ich bin ein Kater, kein Schraubenzieher. Diese Verwechslung passiert dir in meiner Gegenwart erstaunlich oft. |
| SYS\_ERS\_PIX\_0250 | Pixel | Das ist eine Frage für Menschen. Ich bin nur wegen des Fisches dabei. |
| SYS\_ERS\_PIX\_0260 | Pixel | Miau. Das war übrigens ein Nein. Ein höfliches, aber ein sehr bestimmtes. |
| SYS\_ERS\_PIX\_0270 | Pixel | Dafür müsste ich aufstehen, mich strecken und meine Haltung aufgeben. // Also nein. |
| SYS\_ERS\_PIX\_0280 | Pixel | Ich fühle mich davon nicht angesprochen. Ich fühle mich grundsätzlich selten angesprochen, // es sei denn, jemand öffnet eine Dose. |
| SYS\_ERS\_PIX\_0290 | Pixel | Sehr kreativ. Und sehr, sehr falsch. |
| SYS\_ERS\_PIX\_0300 | Pixel | Wenn das klappt, fresse ich einen Besen. // Du kannst beruhigt sein, der Besen ist nicht in Gefahr. |
| SYS\_ERS\_PIX\_0310 | Pixel | Das funktioniert nur in Filmen. // Und selbst in Filmen würde man es mich machen lassen, weil ich besser aussehe. |
| SYS\_ERS\_PIX\_0320 | Pixel | Ich hatte einmal einen Traum, in dem genau das funktioniert hat. // Ich bin schreiend aufgewacht und habe danach zwei Stunden lang meine Pfote geleckt. |
| SYS\_ERS\_PIX\_0330 | Pixel | Das liegt weit unter meinem Niveau. Mein Niveau liegt, grob gesagt, auf Höhe der Futterdosen. |
| SYS\_ERS\_PIX\_0340 | Pixel | Ich rate selten von etwas ab, weil ich mich selten genug interessiere. // Jetzt rate ich ab. Mit Nachdruck. |
| SYS\_ERS\_PIX\_0350 | Pixel | Nein. Aber ich muss sagen, es war hübsch anzusehen, wie du es versucht hast. |

## 9b. Wiederholungs-Pool fürs Ansehen (WDH)

Ab dem dritten Ansehen desselben Objekts im selben Zustand zufällig gezogen, nie zweimal dieselbe hintereinander; es spricht, wer die erste Zeile gesprochen hat (Regel in `05-spielsysteme.md`). Gilt für das ganze Spiel.

| ID | Sprecher | Text |
| --- | --- | --- |
| SYS\_WDH\_MAX\_0010 | Max | Hab ich mir schon angesehen. Es hat sich nicht verändert, und ich mich auch nicht. |
| SYS\_WDH\_MAX\_0020 | Max | Immer noch da. Sehr zuverlässig, auf jeden Fall zuverlässiger als mein WLAN. |
| SYS\_WDH\_MAX\_0030 | Max | Wenn ich das noch länger anstarre, starrt es irgendwann zurück. |
| SYS\_WDH\_MAX\_0040 | Max | Neue Folge, gleiche Handlung. |
| SYS\_WDH\_MAX\_0050 | Max | Das kenne ich inzwischen besser als meine Hausaufgaben. Was zugegeben nicht schwer ist. |
| SYS\_WDH\_MAX\_0060 | Max | Spoiler: Es ist immer noch dasselbe. |
| SYS\_WDH\_MAX\_0070 | Max | Ich könnte das jetzt aus dem Kopf malen. Schlecht, aber aus dem Kopf. |
| SYS\_WDH\_MAX\_0080 | Max | Opa sagt, beim dritten Hinsehen entdeckt man was Neues. Opa sagt viel, wenn der Tag lang ist. |
| SYS\_WDH\_MAX\_0090 | Max | Nichts Neues. Das ist die Wiederholung vom Sonntagnachmittag. |
| SYS\_WDH\_MAX\_0100 | Max | Ich guck es mir noch mal an. Nur für die Statistik. |
| SYS\_WDH\_MAX\_0110 | Max | Ich glaube, wir zwei haben uns alles gesagt. |
| SYS\_WDH\_MAX\_0120 | Max | Immer noch nichts zu entdecken. Mein Klickfinger zuckt schon, wenn ich das Ding nur sehe. |
| SYS\_WDH\_MAX\_0130 | Max | Wenn ich noch öfter hingucke, muss ich dem Ding einen Namen geben. |
| SYS\_WDH\_MAX\_0140 | Max | Gesehen, verstanden, abgehakt. Na ja, fast. |
| SYS\_WDH\_MAX\_0150 | Max | Ich hab mir das gemerkt, ehrlich. Ich guck nur, ob es sich auch gemerkt hat, dass ich es mir gemerkt hab. |
| SYS\_WDH\_MAX\_0160 | Max | Das Einzige, was sich hier verändert hat, ist meine Geduld. |
| SYS\_WDH\_MAX\_0170 | Max | Wenn es wenigstens blinken würde. Dann wüsste ich, dass es mich mag. |
| SYS\_WDH\_MAX\_0180 | Max | Ich klick noch mal drauf. Das Universum klickt nicht zurück. |
| SYS\_WDH\_MAX\_0190 | Max | Manche Dinge muss man dreimal ansehen. Das hier gehört nicht dazu. |
| SYS\_WDH\_MAX\_0200 | Max | Okay. Ich hab's. Ich hab's wirklich. |
| SYS\_WDH\_PIX\_0010 | Pixel | Du hast es dir schon wieder angesehen. Ich zähle mit, // weil ich sonst, wie du vielleicht bemerkt hast, nichts zu tun habe. |
| SYS\_WDH\_PIX\_0020 | Pixel | Es ist immer noch langweilig. Ich habe dafür eigens ein Auge aufgemacht, und es hat sich nicht gelohnt. |
| SYS\_WDH\_PIX\_0030 | Pixel | Wenn du es noch einmal ansiehst, schlafe ich ein. // Aus Protest. |
| SYS\_WDH\_PIX\_0040 | Pixel | Ich habe es mir angesehen, und es hat nicht geschnurrt. Für mich ist der Fall damit erledigt. |
| SYS\_WDH\_PIX\_0050 | Pixel | Unverändert. Genau wie mein Futterplan, über den wir bei Gelegenheit noch reden müssen. |
| SYS\_WDH\_PIX\_0060 | Pixel | Ich kenne das schon. Ich kenne alles schon. Das bringt es mit sich, wenn man ein Kater ist. |
| SYS\_WDH\_PIX\_0070 | Pixel | Starr nicht so. Starren ist meine Disziplin, // und ich mache das seit Jahren auf einem Niveau, das du nicht erreichen wirst. |
| SYS\_WDH\_PIX\_0080 | Pixel | Nichts Neues. Wenn sich etwas ändert, sage ich Bescheid. // Das ist gelogen, ich sage nie Bescheid. Aber es klingt nett. |
| SYS\_WDH\_PIX\_0090 | Pixel | Schon wieder. Beim nächsten Mal lege ich mich drauf, und dann gehört es mir. |
| SYS\_WDH\_PIX\_0100 | Pixel | Hinsehen wird überschätzt. Riechen ist die Zukunft. |

## 9c. Plauderoptionen erschöpft (PLA)

Einmal je Figur, beim ersten Klick auf sie, nachdem alle ihre Plauderoptionen verbraucht sind; zufällig gezogen. Gilt für das ganze Spiel.

| ID | Sprecher | Text |
| --- | --- | --- |
| SYS\_PLA\_MAX\_0010 | Max | Über alles Lustige haben wir geredet. Jetzt bleibt nur noch das Wichtige übrig. Langweilig, aber wichtig. |
| SYS\_PLA\_MAX\_0020 | Max | Mir gehen die Themen aus. Das passiert mir sonst nur beim Elternabend. |
| SYS\_PLA\_MAX\_0030 | Max | Smalltalk aufgebraucht. Für einen Teenager war das ziemlich viel. |
| SYS\_PLA\_MAX\_0040 | Max | Ich hab alle lustigen Fragen gestellt. Die ernsten heb ich mir für den Notfall auf. |
| SYS\_PLA\_MAX\_0050 | Max | Mehr Witz hab ich gerade nicht im Inventar. |
| SYS\_PLA\_MAX\_0060 | Max | Okay, ich hab wirklich alles gefragt, was man fragen kann. Das war ein Quiz, bei dem es nichts zu gewinnen gab. |
