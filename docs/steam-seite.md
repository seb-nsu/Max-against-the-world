# Steam-Seite: KI-Offenlegung, Markt, Tags, Errungenschaften

Stand 5. Dezember 2026, Termine, Altersfreigabe, Markt und Barrierefreiheit nachgezogen am 13. Dezember 2026 (Prüffunde 1425 bis 1430). Diese Datei besitzt alles, was auf der Steam-Seite und in Steamworks eingetragen wird: KI-Offenlegung, Marktzahlen und Preis, Tags, Barrierefreiheits-Angaben, die Einrichtung der Errungenschaften in Steamworks und die Termine der Steam-Feste. Die Bedingungen der Errungenschaften im Spiel gehören weiter `05-spielsysteme.md`, Kosten, Meilensteine und Recht `03-produktion.md`. Trailer, Kapselbilder und Screenshots macht Sebastian; dafür gilt die Parodien-Regel aus `03-produktion.md` (Toadi und Zeldina erscheinen in keinem Marketing-Material).

## Was sich seit November geändert hat

| Was | Folge für uns | Quelle |
| --- | --- | --- |
| Steam Next Fest im Februar 2027 ist abgesagt (Valve, 30. November 2026: zu viele Anmeldungen, Rückstau bei der Prüfung) | Der Plan „Demo zum Next Fest im Februar 2027“ (`03-produktion.md`) fällt weg. Nächstes Fest: 14. bis 21. Juni 2027, Anmeldung bis 25. April 2027, Store-Seite muss veröffentlicht sein, Demo spielbar zum Start. Jedes Spiel darf nur an einem einzigen Next Fest teilnehmen, nur unveröffentlichte Spiele | [Shacknews 30.11.2026](https://shacknews.com/article/151510/steam-next-fest-feb-2027-canceled), [Steamworks: Next Fest Juni 2027](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/june_2027), [Steamworks: Next Fest](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest) |
| KI-Formular neu gefasst (seit 16. Januar 2026): Es fragt nach Inhalten, die mit dem Spiel ausgeliefert und von Spielern wahrgenommen werden, ausdrücklich auch Store-Seite und Marketing-Material. Werkzeuge, die nur die Entwicklung beschleunigen (Code-Assistenten, MCP), sind „nicht der Fokus“ | Code mit Claude Code muss nicht angegeben werden; wir nennen ihn freiwillig (Strategie offen und konkret). Kapselbilder und Key-Art aus Gemini müssen angegeben werden | [Steamworks: Inhaltsumfrage](https://partner.steamgames.com/doc/gettingstarted/contentsurvey), [StraySpark](https://www.strayspark.studio/blog/steam-ai-disclosure-rules-2026-indie-developer-guide), [GameGeniusLab](https://www.gamegeniuslab.com/steam-ai-disclosure/) |
| Barrierefreiheit als eigene Felder auf der Store-Seite (seit Juni 2025), mit Suchfilter | Unsere Liste aus `05-spielsysteme.md` ist unten gegen die echten Felder abgeglichen | [Steamworks: Accessibility Features](https://partner.steamgames.com/doc/accessibility_features?l=english) |
| Tag-Überarbeitung Mai 2026: 17 neu, 28 entfernt, „Conversation“ heißt jetzt „Dialogue Heavy“ | Keiner unserer Tags ist entfallen; „Dialogue Heavy“ passt neu | [GameGrin 23.05.2026](https://www.gamegrin.com/news/steam-changes-store-tags-all-new-removed-and-changed-tags/) |
| Errungenschaften: Symbole jetzt 256×256 PNG (mindestens 64×64), „Hidden“ heißt „Spoiler“ | 13 Symbole fehlen noch (unten) | [Steamworks: Achievements](https://partner.steamgames.com/doc/features/achievements/ach_guide?language=english) |

## Termine

Die Store-Seite braucht für jedes Fest die Prüfung durch Valve, und die dauert gerade länger. Rückwärts vom Next Fest im Juni 2027 gerechnet:

| Was | Spätestens |
| --- | --- |
| Gewerbe, Steuernummer, Steuerinterview, 100 $ Steam-Direct-Gebühr (S7 in `offene-punkte.md`) | Februar 2027, weil Valve die Einrichtung neuer Partner gerade langsamer abwickelt |
| Store-Seite zur Prüfung einreichen und veröffentlichen | März 2027; je früher, desto mehr Wunschlisten vor dem Fest |
| Anwaltsstunde (P1) und Fremdtest der Demo erledigt | vor dem Einreichen der Store-Seite; beide sind Schranken, keine Kür (Prüffund 1426) |
| Anmeldung zum Next Fest, öffentlicher Trailer auf der Seite | 25. April 2027, 8:59 Uhr deutscher Zeit am 26. April |
| Valve holt Trailer für den offiziellen Fest-Trailer | 3. Mai 2027 |
| Demo und Store-Seite zur Prüfung eingereicht, damit die Demo zur Pressevorschau läuft | 10. Mai 2027 |
| Alles Nötige zur Prüfung eingereicht (letzter Termin) | 24. Mai 2027 |
| Pressevorschau beginnt (bis dahin Trailer-Freigabe zurückziehbar) | 3. Juni 2027, 19 Uhr deutscher Zeit |
| Demo (Prolog und Welt 1) als eigene Demo-Seite geprüft und live | vor dem 14. Juni 2027, 19 Uhr deutscher Zeit; Fest bis 21. Juni |

Die Prüftermine sind uneinheitlich veröffentlicht: Eine ältere Fassung der Steamworks-Seite nannte 17. und 31. Mai, die Fest-Kalender von Next Wishlist und Market Your Indie nennen 10. und 24. Mai (abgerufen 13.12.2026). Wir planen mit den früheren Tagen und prüfen die Steamworks-Seite vor der Anmeldung noch einmal ([Next Wishlist](https://nextwishlist.com/guides/steam-next-fest-dates), [Market Your Indie](https://marketyourindie.com/learn/steam-next-fest-dates-and-deadlines)).

Demo-Ende (Sebastian 19.12.2026, Prüffund 1440): Die Demo endet nach dem Übergang ins Zwischenspiel 1 mit einer eigenen Seite „Auf die Wunschliste“ und „Hauptmenü“ (`game/skripte/demo.gd`). Gebaut wird sie mit den Export-Vorlagen „Windows Demo“ und „Linux Demo“ (Feature `cq_demo`); die Steam-Adresse der Wunschliste kommt hinein, sobald die App-ID feststeht.

Die Demo darf laut Valve kein „Prolog oder Kapitel 1“ sein, das schon verkauft wird. Unsere Demo ist kostenlos und wird nicht getrennt verkauft, sie passt also. GameDiscoverCo fand bei den Spielen, die über den Erwartungen starteten, im Mittel 214 Tage zwischen Seite und Veröffentlichung, bei den schwachen 411 Tage. Das ist ein Zusammenhang, keine Regel; ein Start im Herbst 2027 nach einer Seite ab März 2027 läge im guten Bereich.

## Altersfreigabe für Deutschland

Für Steam in Deutschland gilt nicht IARC (Prüffund 1425). Es gibt zwei Wege: eine echte USK-Prüfung oder Steams eigene Einstufung über den Inhaltsfragebogen in Steamworks, den man vollständig und wahrheitsgemäß ausfüllt; Steam vergibt die Freigabe dann selbst. Eine USK-Einstufung, die über IARC in einem anderen Shop entstanden ist, darf auf Steam nicht eingetragen werden ([Steamworks: Alterseinstufung Deutschland](https://partner.steamgames.com/doc/gettingstarted/contentsurvey/germany?l=english)). Wir nehmen den Steam-Weg: kostenlos, ohne eigene Prüfung. Ziel bleibt eine Einstufung ab 6, ab 12 ist akzeptiert.

Für den Fragebogen ehrlich angeben (Stichpunkte aus der Bewertung vom 13.12.2026):

- Alkohol: Ramses verlangt Wein (W2_PARA_RAM_0160), Wein ist Rätselgegenstand; Max trinkt nicht (W2_INV_MAX_0400).
- Tabak: der Kommissar kaut eine Zigarre (W4_SAV_KOM_0050).
- Arzneimittel: Pastillen aus der Apothekendose in Welt 3, keine Pillen.
- Gewalt und Grusel: Slapstick ohne Blut; Grimmzahns „Blut“-Unterschrift ist Ketchup (W1_BERG_MAX_0570, W1_BERG_PIX_0590); Grusel-Kanal mit Zombies und Vampir.

Ob sich die Antworten später ändern lassen, sagt die Steamworks-Seite nicht; beim Ausfüllen in der Hilfe nachlesen (Prüffund 1435).

## KI-Offenlegung

Strategie wie am 9. November 2026 entschieden (`entscheidungen.md`): offen und konkret, weder versteckt noch entschuldigend. Das Spiel hat nur vorab erzeugte Inhalte. Steam zeigt den Text des Formulars öffentlich unter „About This Game“ als „AI Generated Content Disclosure“. Der Abspann nennt die Werkzeuge.

**Was laut KI-Protokoll tatsächlich benutzt wurde** (`docs/ki-protokoll.csv`, 13. November bis 5. Dezember 2026, 768 Einträge):

| Werkzeug | Einträge | Wofür |
| --- | --- | --- |
| Gemini (nano-banana 2.1, 3 Pro Image) | 752 | Hintergründe, Figurenblätter, Posenbögen, Gegenstände, Nahansichten |
| Meshy | 16 | Bewegungen aus Text (Vorlage für Gänge und Ganzkörper-Bewegungen), Posen als Bild aus dem Stand-Sprite |
| Retro Diffusion | 0 | Nur vor dem 13. November für die Farbreduktion einiger früher Hintergründe; seit dem 10. November ersetzt durch `tools/pixelieren.py` |
| Stimmen, Geräusche, Musik | 6.610 DE / 6.359 EN Sprachaufnahmen | Alle Stimmen mit Fish Audio (Drama 3, beschriebene Stimmen; `docs/audio/vertont.csv`, `vertont-en.csv`). Geräusche und Musik: Entwürfe mit ACE-Step; vor dem Einreichen nur nennen, was ausgeliefert wird (Prüffund 788) (`04-audio.md`, `audio/stimmen.yaml`) |

Text (Dialoge mit Claude als Schreibpartner, englische Fassung von Claude übersetzt) steht nicht im Protokoll, gehört aber ins Formular: Steam nennt „narrative“ und „localization“ ausdrücklich.

**Angaben im Steam-Formular (vorab erzeugt):**

- Grafik: Hintergründe, Figuren, Posen und Gegenstände mit Gemini erzeugt, Hintergründe mit einem eigenen Werkzeug auf Pixel-Art verkleinert, in Aseprite von Hand nachgearbeitet. Bewegungen der Figuren aus Meshy-3D-Clips auf die gemalten Figuren übertragen. Kapselbilder und Key-Art ebenfalls mit Gemini (sobald sie entstehen).
- Audio: alle Stimmen mit Fish Audio aus beschriebenen Stimmen, keine geklonte Stimme einer echten Person; Geräusche und Musik mit ACE-Step, Nacharbeit in Audacity; Liedtexte von Sebastian.
- Text: Geschichte, Welten, Figuren und Rätsel von Sebastian; Dialoge mit einem KI-Schreibassistenten entworfen und von Sebastian überarbeitet; englische Fassung mit KI übersetzt (Satz zur Muttersprachler-Prüfung erst einsetzen, wenn sie erfolgt ist).
- Code: keine Angabe. Steam fragt nur nach Inhalten, die Spieler sehen oder hören.
- Entscheidung Sebastian 19.12.2026 (Prüffund 1431): Im öffentlichen Text keine Werkzeugnamen und Claude nicht nennen. Die Werkzeuge stehen nur hier und im KI-Protokoll.
- Live erzeugt: nein.
- Nachweis: KI-Protokoll mit Datum, Werkzeug, Prompt und Datei für jedes Bild.

Vor dem Einreichen gegen den Stand prüfen: Stammen ausgelieferte Geräusche und Musik wirklich aus ACE-Step (Stimmen: nur Fish Audio)? Hat ein Muttersprachler die englische Fassung geprüft? Steckt Retro Diffusion noch in einem ausgelieferten Bild? Was nicht stimmt, fliegt aus dem Text.

**Store-Text, deutsch (Entwurf, mit /humanizer geprüft):**

> Couch Quest mache ich allein. Geschichte, Welten, Figuren und Rätsel habe ich mir ausgedacht. Die Grafik ist mit KI-Bildwerkzeugen entstanden: Ich beschreibe jedes Bild genau, wähle aus, verkleinere es auf Pixel-Art und überarbeite es, wo nötig, von Hand. Auch Stimmen, Geräusche und Musik sind mit KI erzeugt; keine Stimme gehört einer echten Person. Die Dialoge habe ich mit einem KI-Schreibassistenten entworfen und selbst überarbeitet, die englische Fassung ist mit KI übersetzt. Beim Spielen erzeugt das Spiel nichts mit KI.

**Store-Text, englisch (Entwurf):**

> I'm making Couch Quest on my own. The story, worlds, characters and puzzles are mine. The art was made with AI image tools: I describe every picture in detail, pick the results, scale them down to pixel art and touch them up by hand where needed. Voices, sound effects and music were also made with AI; none of the voices belongs to a real person. I drafted the dialogue with an AI writing assistant and edited it myself, and the English version was translated with AI. The game generates nothing with AI while you play.

Stand 19.12.2026: Werkzeugnamen und Claude aus dem öffentlichen Text genommen (Prüffund 1431). Gegenüber dem Entwurf vom 9. November: Retro Diffusion raus, Meshy und Fish Audio rein, „von Hand nachgezeichnet und animiert“ für Max, Pixel und Opa raus (S16 ist entfallen, `entscheidungen.md`). Den Satz „KI ist ein Werkzeug und nicht der Autor“ habe ich gestrichen, weil er gegen die Leser argumentiert, statt zu sagen, wer was gemacht hat.

## Markt

Stand 5. Dezember 2026. Verkaufszahlen sind Schätzungen von Analyse-Seiten (games-stats.com, meist nach Rezensionen hochgerechnet), keine offiziellen Zahlen. Umsatz ist die Schätzung der Seite, netto nach Steam-Anteil.

| Vergleichstitel | Was passt | Preis | Rezensionen | Geschätzter Umsatz |
| --- | --- | --- | --- | --- |
| Loco Motive (Nov. 2024, Chucklefish) | Comedy, Pixel-Art, klassisches Point-and-Click; bester Vergleich | 17,99 $ | 1.282, 9/10 | etwa 440.000 $ |
| Kathy Rain 2 (Mai 2025) | Pixel-Art-Adventure, kleines Studio, ernster Ton | 19,99 $ | 1.307, 10/10 | etwa 500.000 $ |
| Lucy Dreaming (Okt. 2022, Tall Story Games) | Pixel-Art, Comedy, Zwei-Personen-Studio; erste kommerzielle Veröffentlichung nach dem kostenlosen Jam-Spiel „Hair of the Dog“ (2020) | 18,99 $ | 278, 9/10 | etwa 100.000 $ |
| Heir of the Dog (29. Okt. 2026, Tall Story Games) | Comedy-Point-and-Click desselben Studios, voll vertont; zu neu für belastbare Zahlen, ab Frühjahr 2027 nachsehen | 18,99 $ / 17,99 € | – | – |
| Sam & Max: Beyond Time and Space (Remaster, Dez. 2021) | Comedy-Adventure mit Popkultur-Humor | 19,99 $ | 511, 10/10 | etwa 200.000 $ |
| Frog Detective 3 (Okt. 2022) | kurzes Comedy-Adventure | 4,99 $ | 1.890, 10/10 | etwa 180.000 $ |
| Unforeseen Incidents (2018) | deutsches Studio mit Publisher | – | – | keine öffentlichen Zahlen; Metacritic 80, später auf Switch |

Loco Motive und Kathy Rain 2 zeigen, was ein gut bewertetes Pixel-Adventure mit Publisher oder bekanntem Vorgänger erreicht. Lucy Dreaming zeigt, wo ein kleines Studio ohne Publisher mit der ersten kommerziellen Veröffentlichung landet, obwohl es mit dem Jam-Spiel schon Spieler hatte. Für Couch Quest ist Lucy Dreaming der ehrlichere Vergleich als Loco Motive.

Die Liste ist zu freundlich (Prüffund 1430): Sie enthält nur Spiele, die man kennt, weil sie sich verkauft haben. Viele Pixel-Adventures von Einzelentwicklern verkaufen nur wenige hundert Stück, und günstige Solo-Titel zu 9,99 bis 14,99 € fehlen hier. Vor der Preisentscheidung zwei bis drei solche Titel mit Zahlen ergänzen (Quelle wie oben, games-stats.com, Filter Point & Click, Preis unter 15 $).

**Wunschlisten und Verkäufe:**

- GameDiscoverCo (Spiele aus August bis Oktober 2024): In der ersten Woche verkaufen Spiele im Mittel 10,5 Prozent ihrer Wunschlisten, mit sehr großer Spanne (10. Perzentil 1,9 Prozent, 75. Perzentil 26 Prozent). Bei Spielen über 10 $ liegt der Mittelwert bei 0,10 Verkäufen je Wunschliste (Studie 2025). Für den ersten Monat rechnet GameDiscoverCo inzwischen mit 13 bis 14 Prozent statt früher 20.
- Chris Zukowski (Umfrage Oktober 2026): Spiele aus 2023 bis 2025 verkaufen im ersten Monat 0,22 je Wunschliste, Spiele aus 2020 bis 2022 noch 0,45. Er nennt das Wunschlisten-Inflation; die Stichprobe ist klein.
- Untergrenze für einen ernsthaften Start: 5.000 Wunschlisten, empfohlen 7.000. Die oft genannte Faustregel, ab etwa 7.000 erscheine ein Spiel in „Beliebte kommende Spiele“, ist nicht von Valve bestätigt und hängt von der Woche ab; vor dem Start mit aktuellen Zahlen prüfen.
- Die Spiele, die über den Erwartungen starteten, hatten nach sieben Tagen im Mittel 91 Prozent positive Rezensionen, die schwachen 67 Prozent. Für uns heißt das: Politur und Fremdtests vor dem Start zahlen sich direkt in Verkäufen aus.

**Preis:** 17,99 € bzw. 17,99 $ zum Start, Demo kostenlos, 10 bis 15 Prozent Startrabatt (Entscheidung vom 9. November 2026). Loco Motive startete zum selben Preis, die anderen Vergleichstitel liegen bei 19 bis 20 $.

**Zielgruppe:** Adventure-Fans zwischen 25 und 50 (Entscheidung Sebastian 19.12.2026, Prüffund 1433) mit Erinnerungen an die LucasArts- und Daedalic-Zeit, auf Deutsch und Englisch; dazu Popkultur-Fans und Steam-Deck-Spieler. Nebenzielgruppe Jugendliche ab 12 (Freigabe-Ziel ab 6 über Steams eigenen Fragebogen, siehe Altersfreigabe). Kurztext und Tags sind darauf ausgerichtet: kein „Cute“ und „Family Friendly“ mehr, dafür „Retro“ und „1990's“ weiter vorn. Den Hinweis „Empfohlen ab 10“ (über 6.000 Sprechblasen Lesestoff) nennt nur die lange Beschreibung, nicht der Kurztext.

**Wunschlisten-Ziel:** 10.000 zum Start, mindestens 7.000 (unverändert). Bei 10.000 Wunschlisten sind nach den neuen Zahlen etwa 1.000 bis 2.200 Verkäufe im ersten Monat realistisch (vorher 1.200 bis 2.500) und 3.000 bis 6.000 im ersten Jahr.

**Rechnung:** 5.000 Kopien zu durchschnittlich 14 $ nach Rabatten ergeben 70.000 $ Ladenpreis. Darin steckt in der EU und vielen anderen Ländern die Umsatzsteuer, die Valve abführt (bei 19 Prozent ein Sechstel des Preises, über alle Länder gemischt grob 10 bis 15 Prozent), dazu kommen Rückgaben (grob 5 bis 10 Prozent). Nach dem Steam-Anteil von 30 Prozent bleiben damit rund 38.000 bis 42.000 $, vor der Einkommensteuer (Prüffund 1430; vorher stand hier 49.000 $ ohne Steuer und Rückgaben). Die Kosten von 5.000 bis 9.000 $ (`03-produktion.md`, Kosten) sind nach etwa 600 bis 1.150 Kopien gedeckt.

**Folgen für offene Entscheidungen:** Die englische Fassung lohnt sich weiter klar. P4 (Vollvertonung erst ab 10.000 Wunschlisten) ist erledigt: Das Spiel ist seit Dezember 2026 auf Deutsch und Englisch voll vertont (6.610 und 6.359 Aufnahmen).

Quellen: [games-stats.com Point & Click](https://games-stats.com/steam/?tag=point-click), [Loco Motive](https://games-stats.com/steam/game/loco-motive/), [Kathy Rain 2](https://games-stats.com/steam/game/kathy-rain-2-soothsayer/), [Lucy Dreaming](https://games-stats.com/steam/game/lucy-dreaming/), [Sam & Max: Beyond Time and Space](https://games-stats.com/steam/game/sam-max-beyond-time-and-space/), [Frog Detective 3](https://games-stats.com/steam/game/frog-detective-3-corruption-at-cowboy-county/), [GameDiscoverCo via GameDev Reports](https://gamedevreports.substack.com/p/gamediscoverco-the-state-of-steam), [Steam Page Analyzer: Conversion](https://www.steampageanalyzer.com/blog/steam-wishlist-conversion-rates), [Steam Page Analyzer: Wishlists vor dem Start](https://www.steampageanalyzer.com/blog/how-many-wishlists-before-launch), [Wikipedia: Unforeseen Incidents](https://en.wikipedia.org/wiki/Unforeseen_Incidents).

### Store-Kurztext, Trailer, Anwaltsstunde (Prüffunde 437, 21, 22, 12.12.2026)

Kurztext (Sebastian 19.12.2026, Prüffund 1432: Mischung der Fassungen B und C, Pixel erzählt; DE 300, EN 294 Zeichen):

> Ich bin Pixel, Kater mit Lautsprecher am Halsband und einer Meinung zu allem. Opas Deal: kein WLAN, bis die Welt gerettet ist. Also steigen der Junge und ich durch Opas Fernseher ins Märchenreich, in die Antike, ins Jahr 2099 und ins Fernsehprogramm. Point & Click in Pixel-Art, du spielst uns beide.

> I'm Pixel, a cat with a speaker on my collar and an opinion on everything. Grandpa's deal: no Wi-Fi until the world is saved. So the boy and I climb through his old TV into a fairy-tale realm, antiquity, the year 2099 and the evening schedule. Pixel-art point & click where you play both of us.

Die alte Fassung („Max will Opas WLAN-Passwort …“) las sich laut Sebastian wie eine Zeitungsnachricht.

Kapselbild (Prüffund 1431): Ein Konzept aus Spielgrafiken liegt im Projektordner `steam-kapselbild-konzept-2026-12-19/` (vier Welt-Streifen, Max mit Fernbedienung, Pixel im Sprung, Titel in Pixelify Sans; Bau mit `kapsel_bau.py`). Ob ein gezeichnetes oder erzeugtes Kapselbild kommt, entscheidet Sebastian nach dem Fremdtest.

Trailer: mit einem echten Ursache-Wirkung-Moment beginnen (Drehknopf, Pixel am Stromkasten, Ergebnis im Bild), vorhandene Stimmen. Ein Teaser am Demo-Ende (Welt 1) wird getrennt geprüft.

Für die Anwaltsstunde (P1) ein Deckblatt mitnehmen, begrenzt auf diese drei Punkte (Sebastian 19.12.2026, Prüffund 1434):

- Titel „Couch Quest – Max against the Worlds“ gegen den Steam-Titel „Kid on Couch Quest“ (App 5581770, EU-Markenanmeldung 019443667 laut Anbieter), mit Logos; vorher DPMA- und EUIPO-Recherche.
- Drei Spielsituationen mit Bild und DE/EN-Wortlaut: Toadis Schlossmeldung, Labor mit Bernd und Kuchen, FI\_RIEG\_MAX\_0155.
- Ausdrücklich fragen: US-Markenrecht, DMCA-Meldungen und Fair Use für die F- und T-Reihen im Anspielungsregister (Steam ist ein US-Marktplatz; die bisherige Prüfung stützt sich auf § 51a UrhG).

## Tags

Steam verlangt mindestens 5 Tags und zeigt die ersten 20. Die Reihenfolge ist das Gewicht: Die ersten 5 sollen das Spiel klar beschreiben, manche Filter nutzen die ersten 15. Der Assistent „Suggest Prioritization“ ist nur ein Startpunkt. Spieler-Tags verschieben die Gewichte später. Quelle: [Steamworks: Steam Tags](https://partner.steamgames.com/doc/store/tags?l=english).

| Nr. | Tag | Warum |
| --- | --- | --- |
| 1 | Point & Click | Kern des Spiels |
| 2 | Adventure | Obergenre |
| 3 | Comedy | Ton |
| 4 | Pixel Graphics | Stil, 640×360 |
| 5 | Puzzle | 53 Rätsel |
| 6 | Cats | Pixel, der Kater, ist spielbar und erzählt den Kurztext |
| 7 | Funny | Stimmung |
| 8 | Dialogue Heavy | über 6.000 Sprechblasen; seit Mai 2026 der Name für „Conversation“ |
| 9 | 2D | Darstellung |
| 10 | Story Rich | durchgehende Geschichte mit Max' Entwicklung |
| 11 | Retro | Anlehnung an klassische Adventures |
| 12 | 1990's | Zielgruppe 25 bis 50 mit Erinnerungen an LucasArts |
| 13 | Cartoony | Figurenstil |
| 14 | Singleplayer | |
| 15 | Fantasy | Welt 1 |
| 16 | Sci-fi | Welt 3 (Neo-Neustadt 2099) |
| 17 | Mythology | Welt 2 (Hermes, Antikodonien) |
| 18 | Colorful | |
| 19 | Indie | allgemein, deshalb ans Ende |
| 20 | (frei für „Parody“ nach der Anwaltsstunde) | |

Stand 19.12.2026 (Prüffund 1433): „Cute“ und „Family Friendly“ raus, weil sie Kinder als Kern ansprechen; „1990's“ neu, „Cats“ und „Dialogue Heavy“ nach vorn.

Nicht genommen: „Parody“ und „Satire“. Der Tag selbst nennt keine Vorlage, lenkt den Blick aber auf die Parodien. Erst nach der Anwaltsstunde (P1) und dem Anspielungsregister (CT-2) neu entscheiden; dann kommt „Parody“ auf Platz 20.

## Funktionen und Barrierefreiheit

**Funktionen (Basic Info in Steamworks):** Einzelspieler, Steam-Errungenschaften, volle Controller-Unterstützung, Steam Cloud (erst wenn eingerichtet, siehe unten), Familienbibliothek. Sprachen: Deutsch und Englisch für Oberfläche, Untertitel und Sprachausgabe (voll vertont). Steam Deck: Valve prüft selbst, sobald ein Build hochgeladen ist.

**Barrierefreiheit:** abgeglichen mit den Feldern von Steam (19 im Oktober 2026) ([Steamworks: Accessibility Features](https://partner.steamgames.com/doc/accessibility_features?l=english)) und dem, was in `05-spielsysteme.md` (Optionen) gebaut ist.

| Feld | Ankreuzen? | Begründung |
| --- | --- | --- |
| Save Anytime | ja, nach Prüfung | zwölf Plätze, Schnellspeicher und Autospeicher in eigenem Platz; gesperrt während Zwischensequenzen und Gesprächen. Steam empfiehlt, Speichern überall zu erlauben außer beim Laden oder wo es das Spiel kaputt machen würde. Ob unsere Sperre in Gesprächen dazu passt, beim Ausfüllen an der Steam-Beschreibung prüfen; im Zweifel nicht ankreuzen (Prüffund 1427) |
| Custom Volume Controls | ja | Gesamt, Musik, Geräusche, Stimmen. Steam empfiehlt zusätzlich einen eigenen Regler für Atmosphäre; die läuft bei uns unter Musik |
| Adjustable Text Size | ja | „Große Schrift“ vergrößert alle Texte um ein Viertel (`einstellungen.gd`, GROSS_FAKTOR 1,25). Steam empfiehlt, auf mindestens 38 Pixel Höhe bei 1080p skalieren zu können. Gemessene Werte stehen in `05-spielsysteme.md` (Schrift, Prüffund 1443) |
| Color Alternatives | ja | Farbenblind-Hilfe mit Namen vor jeder Blase und Kennbuchstaben an farbigen Buchsen ([R], [G], [Y]); der Name vor der Blase geht auch allein (Schalter „Sprechername vor der Blase“, Prüffund 1418) |
| Camera Comfort | ja | Bildschirmwackeln aus; die Kamera folgt sonst ruhig |
| Mouse Only Option | ja | alles mit der Maus |
| Playable at Your Own Pace | ja | keine Zeitgrenzen bei Rätseln und Gesprächen, Text weiter per Klick; der Zombie-Tanz verlangt Rhythmus, lässt sich nach zwei Fehlversuchen überspringen |
| Subtitle Options | ja | Sprecher an Farbe oder Namen (Farbenblind-Hilfe), Nunito als gut lesbare Schrift, dunkler Hintergrund mit einstellbarer Deckkraft (Optionen, Barrierefreiheit, seit 5. Dezember 2026). Eine eigene Größe nur für Blasen gibt es nicht; „Große Schrift“ wirkt auf allen Text |
| Playable without Quick Time Events | ja | Schalter „Rhythmus-Minispiel überspringen“ (seit 5. Dezember 2026): Der Zombie-Tanz gilt sofort als geschafft, sonst nach zwei Fehlversuchen. Hebel und Rede-Ringen haben keinen Zeitdruck |
| Keyboard Only Option | nein | Der Zeiger geht mit Maus oder Gamepad, nicht mit Tasten |
| Stereo Sound | prüfen | erst, wenn Ton da ist und Geräusche nach Lage im Raum klingen |
| Captions | nein | Geräusche haben keine Untertitel, nur Lieder |
| Adjustable Difficulty, Narrated Game Menus, Surround Sound, Contrast Controls, Playable without Vision, Touch Only, Chat-Felder | nein | trifft nicht zu |

Damit sind 9 Felder angekreuzt. Gegenüber der Liste vom 11. November fallen „Tastenbelegung anpassbar“ und „volle Controller-Unterstützung“ als Barrierefreiheits-Tag weg: Steam führt beides nicht in diesen Feldern. Controller-Unterstützung steht unter Funktionen.

## Errungenschaften in Steamworks

Die 13 Errungenschaften und ihre Bedingungen besitzt `05-spielsysteme.md`; die IDs sind die API-Namen, Name und Beschreibung (deutsch und englisch) stehen in `uebersetzung/ui.csv`. Geprüft gegen die aktuellen Felder in Steamworks:

| API-Name | Sichtbarkeit | Grund |
| --- | --- | --- |
| EMPFANG | sichtbar | |
| ZIEGENFLUESTERER | sichtbar | |
| OHNE\_PFOTE\_1 bis \_4 | sichtbar | Spieler sollen vorher wissen, dass die Pfote zählt. Die Beschreibung sagt „ohne Lösungs-Hinweis der Hilfe-Pfote“, Stufe 1 und 2 sind also erlaubt; der Titel „Ohne Pfote“ bleibt kurz (Prüffund 1428) |
| FUENFKAMPF | sichtbar | Bestleistung muss man vorher kennen |
| DEJA\_VU | Spoiler | verrät, dass man die Simulation mehrfach betritt |
| FREUND\_0815 | Spoiler | verrät eine Figur aus Welt 3 |
| ZAPP\_MEISTER | sichtbar | |
| EINKAUFSLISTE | Spoiler | Name verrät die Einkaufsliste der Auflösung (Prüffund 1428) |
| NEUGIER | sichtbar | |
| WELT\_GERETTET | sichtbar | |

Was für die Einrichtung noch fehlt:

1. 13 Symbole, 256×256 PNG, farbig. Die grauen Fassungen erzeugt Steam selbst. Dateinamen für den Sammel-Upload: `<API-Name>_ACHIEVED.png`. Entsteht im Grafik-Thread (Gemini, nach Kostenfreigabe; 13 Bilder kosten über die API grob 0,50 bis 1 $).
2. GodotSteam einbinden. `errungenschaften.gd` meldet schon an Steam, sobald das Singleton `Steam` da ist; bis dahin passiert nichts.
3. In Steamworks Deutsch und Englisch als Sprachen anlegen und Namen und Beschreibungen aus `ui.csv` per Lokalisierungs-CSV einspielen. Die Freigabe-Checkliste verlangt einen Namen je Sprache und ein Symbol je Errungenschaft.
4. Unter Basic Info „Steam Achievements“ ankreuzen.
5. Demo: Sie ist bei Steam eine eigene App. Entschieden nach Valves Empfehlung (Prüffund 1428): Die Demo bekommt keine eigenen Errungenschaften, `errungenschaften.gd` meldet in der Demo nichts an Steam. Wer mit dem Demo-Spielstand im Hauptspiel weiterspielt, bekommt die bis dahin verdienten Errungenschaften beim ersten Start nachgetragen. Beides wird mit GodotSteam gebaut.
6. Steam Cloud: Auto-Cloud auf `user://` einrichten (Spielstände und `errungenschaften.cfg`), dann unter Funktionen ankreuzen.

Neue Errungenschaften schlage ich nicht vor: Jede braucht neue UI-Zeilen, und 13 passen zu einem Spiel dieser Länge.
