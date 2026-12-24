#!/usr/bin/env python3
"""Humanizer-Prüfung Welt 1 (Review 2026-12-23, Notiz hz-w1.md).

Liest alle Zeilen mit Schlüssel W1_ aus game/lokalisierung/texte.csv und

1. schreibt sie je Raum in eine Textdatei (zum vollständigen Lesen),
2. lässt den Musterkatalog des Humanizers aus RAG-Pipeline 2.0 darüber laufen
   (ragpipe/profiles/academic/agents.py: STIFF_STARTERS, _AI_TELLS,
   STIFF_STARTERS_EN, _AI_TELLS_EN, AI_TELL_THRESHOLD; hier kopiert, das Paket
   wird nicht importiert),
3. zählt Zeichen aus Regel 8 und 9 (Gedankenstriche, Anführungszeichen) und
   einige Baupläne, die beim Lesen aufgefallen sind (nur als Zählhilfe).
4. prüft Schlüssel und Wortlaut aller Lesebefunde (BEFUNDE, EN_WORTLAUT,
   BAUPLAENE, CLUSTER) gegen die CSV und zählt sie je Regel, Stufe und Raum,
5. prüft die Vorschläge der Notiz (VORSCHLAEGE) auf Länge je Blase und lässt
   Katalog und Zählhilfen darüber laufen.

Aufruf:
    python3 docs/review/2026-12-23/werkzeuge/hz_w1.py                 # Zählung
    python3 docs/review/2026-12-23/werkzeuge/hz_w1.py --lesen /tmp/hz-w1
    python3 docs/review/2026-12-23/werkzeuge/hz_w1.py --ids           # Treffer mit Schlüssel
    python3 docs/review/2026-12-23/werkzeuge/hz_w1.py --suche de 'Sogar'

Ändert nichts am Spiel.
"""
from __future__ import annotations

import argparse
import csv
import re
from collections import Counter, OrderedDict
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
CSV = REPO / "game" / "lokalisierung" / "texte.csv"

# --------------------------------------------------------------------------
# Musterkatalog, wörtlich aus RAG-Pipeline 2.0 (agents.py Z. 863-866, 2080-2128)
# --------------------------------------------------------------------------
STIFF_STARTERS = (
    "Darüber hinaus", "Zudem", "Überdies", "Ferner", "Des Weiteren", "Folglich",
    "Infolgedessen", "Hinsichtlich", "Ergänzend", "Zusammenfassend lässt sich",
)

_AI_TELLS = [
    re.compile(r"\bnicht nur\b[^.!?]{0,120}\bsondern auch\b", re.IGNORECASE),
    re.compile(r"\bnicht (?!nur\b)(?:etwa |bloß |einfach )?\w+(?: \w+)?, sondern\b", re.IGNORECASE),
    re.compile(r"\b(?:hängt|hängen) (?:eng )?(?:zusammen mit|mit \w+ zusammen)|\bin (?:enger )?Verbindung mit\b"
               r"|\bsteh(?:t|en) in (?:einem |engem )?Zusammenhang mit\b", re.IGNORECASE),
    re.compile(r",\s*was (?:unterstreicht|verdeutlicht|zeigt|belegt|betont), dass\b", re.IGNORECASE),
    re.compile(r"(?:^|(?<=[.!?]\s))(?:Hier zeigt sich|Es zeigt sich|Es wird deutlich|Deutlich wird)\b"),
    re.compile(r"(?:^|(?<=[.!?]\s))(?:" + "|".join(STIFF_STARTERS) + r")\b"),
    re.compile(r"\b(?:im Kern|was wirklich zählt|wird zur Falle|Schauen wir uns)\b", re.IGNORECASE),
    re.compile(r"\b(?:fungiert|dient) als\b|\bweist eine [^.!?\n]{1,40} auf\b", re.IGNORECASE),
    re.compile(r"\b(?:bahnbrechend|facettenreich|nahtlos|vielschichtig|ganzheitlich|dynamische Landschaft)\w*\b", re.IGNORECASE),
    # Doppelpunkt-Enthüllung am Satzanfang („Das Ergebnis: …“, „Kurz gesagt: …“).
    re.compile(r"(?:^|(?<=[.!?]\s))(?:(?:Das|Der|Die) (?:Ergebnis|Haken|Folge|Konsequenz|Pointe|Kehrseite|Antwort|Lösung|Botschaft)|Kurz gesagt|Unterm Strich):"),
    # Angehängte Deutung und austauschbare Sätze
    re.compile(r",\s*(?:was|wodurch|womit) (?:die |deren )?(?:Bedeutung|Relevanz|Wichtigkeit)\b[^.!?]{0,60}"
               r"\b(?:unterstreicht|verdeutlicht|hervorhebt)|,\s*wodurch deutlich wird\b", re.IGNORECASE),
    re.compile(r"\b(?:gewinnt|gewinnen) (?:zunehmend |immer mehr )?an (?:Bedeutung|Relevanz)\b"
               r"|\bspricht für sich\b", re.IGNORECASE),
]
_AI_TELLS_NAMEN = [
    "nicht nur … sondern auch", "nicht X, sondern Y", "hängt zusammen mit",
    ", was zeigt, dass", "Hier zeigt sich", "steifer Satzanfang (STIFF_STARTERS)",
    "im Kern / was wirklich zählt", "fungiert/dient als", "KI-Wort",
    "Doppelpunkt-Enthüllung", "angehängte Deutung", "gewinnt an Bedeutung / spricht für sich",
]
AI_TELL_THRESHOLD = 2

STIFF_STARTERS_EN = (
    "Furthermore", "Moreover", "Additionally", "In addition", "Consequently", "Thus",
    "Hence", "Notably", "Overall", "In conclusion", "In this context",
)
_AI_TELLS_EN = [
    re.compile(r"\bnot only\b[^.!?]{0,120}\bbut also\b", re.IGNORECASE),
    re.compile(r"\bnot (?:just |merely |simply )?\w+(?: \w+)?, but\b", re.IGNORECASE),
    re.compile(r"\b(?:is|are) (?:closely )?(?:linked|connected|related) to\b|\bin connection with\b", re.IGNORECASE),
    re.compile(r",\s*which (?:underscores|highlights|demonstrates|shows|illustrates)\b", re.IGNORECASE),
    re.compile(r"\b(?:it is (?:important|worth|crucial) to (?:note|emphasi[sz]e|mention)|it should be (?:noted|emphasi[sz]ed))\b", re.IGNORECASE),
    re.compile(r"(?:^|(?<=[.!?]\s))(?:" + "|".join(STIFF_STARTERS_EN) + r")\b"),
    re.compile(r"\b(?:at its core|what truly matters|in today's (?:world|society)|let us (?:look|examine)|delves? into)\b", re.IGNORECASE),
    re.compile(r"\b(?:serves|acts|functions) as\b|\bplays? an? (?:crucial|pivotal|key|vital|important) role\b", re.IGNORECASE),
    re.compile(r"\b(?:groundbreaking|multifaceted|seamless\w*|holistic|tapestry|dynamic landscape|ever-evolving)\b", re.IGNORECASE),
    re.compile(r"(?:^|(?<=[.!?]\s))(?:The (?:result|catch|upshot|takeaway|answer|bottom line|kicker)|In short|Here's the thing):"),
    re.compile(r",\s*(?:highlighting|underscoring|emphasi[sz]ing|showcasing|reflecting) (?:the |its |their )?"
               r"(?:importance|significance|relevance|need|role)\b", re.IGNORECASE),
    re.compile(r"\b(?:is|are) gaining (?:increasing |growing )?(?:importance|relevance|attention)\b"
               r"|\bspeaks for itself\b", re.IGNORECASE),
]
_AI_TELLS_EN_NAMEN = [
    "not only … but also", "not X, but Y", "is linked to", ", which shows",
    "it is important to note", "steifer Satzanfang (STIFF_STARTERS_EN)",
    "at its core / delve into", "serves as / plays a key role", "KI-Wort",
    "Doppelpunkt-Enthüllung", "angehängte Deutung", "gaining importance / speaks for itself",
]

# --------------------------------------------------------------------------
# Zusätzliche Zählhilfen (nicht aus der Pipeline; aus ihren Regeltexten abgeleitet
# und um das ergänzt, was beim Lesen als Bauplan auffiel)
# --------------------------------------------------------------------------
ZUSATZ_DE = OrderedDict([
    # Regel 5: KI-Wörter der deutschen Regeldatei, die der Katalog nicht führt
    ("R5 KI-Wort (Regeltext)", re.compile(r"\b(?:entscheidend|maßgeblich|beleuchte\w*|adressier\w+|erheblich|wirkungsvoll|signifikant)\w*\b", re.IGNORECASE)),
    # Regel 2: Floskeln der Regeldatei
    ("R2 Floskel (Regeltext)", re.compile(r"\b(?:in der Realität|zahlt sich aus|steht und fällt|bildet das Fundament)\b", re.IGNORECASE)),
    # Regel 8: Gedankenstrich als Satzverbinder
    ("R8 Gedankenstrich", re.compile(r"\s[—–]\s|[—–]")),
    # Regel 9: gerade oder englische Anführungszeichen im deutschen Text
    ("R9 fremde Anführungszeichen", re.compile(r"[\"“”](?<![„“])|\"")),
    # Baupläne (Regel 1 / 3 im Spiel)
    ("Bauplan kein X, das ist Y", re.compile(r"\b(?:ist|sind|war|waren) (?:kein\w*|nicht) [^.!?]{1,40}[,.] (?:[Dd]as|[Ss]ie|[Ee]r|[Ee]s) (?:ist|sind|war|waren) ")),
    ("Bauplan Sogar/Selbst am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))(?:Sogar|Selbst) (?:der|die|das|den|dem|ein\w*|mein\w*|sein\w*|ihr\w*|hier)\b")),
    ("Bauplan Nicht mal am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))Nicht (?:ein)?mal\b")),
    ("Bauplan Sentenz Wer …", re.compile(r"(?:^|(?<=[.!?]\s))Wer [^.!?]{3,80},")),
    ("Bauplan Superlativ-Bilanz", re.compile(r"\b(?:zum ersten Mal|noch nie|die ich je|den ich je|das ich je|der mir je|je gesehen|je gehört)\b", re.IGNORECASE)),
    ("Bauplan Immerhin/Wenigstens am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))(?:Immerhin|Wenigstens)\b")),
    ("Bauplan Doppelpunkt-Enthüllung (weit)", re.compile(r"(?:^|(?<=[.!?]\s))(?:Das|Der|Die|Mein|Meine) \w+:")),
    ("Bauplan Das erklärt / Das heißt", re.compile(r"(?:^|(?<=[.!?]\s))Das (?:erklärt|heißt|bedeutet|wäre dann|ist dann)\b")),
])
ZUSATZ_EN = OrderedDict([
    ("R5 KI-Wort (Regeltext)", re.compile(r"\b(?:crucial|pivotal|delve\w*|landscape|underscore\w*|foster\w*|considerable|substantial|significant)\b", re.IGNORECASE)),
    ("R2 Floskel (Regeltext)", re.compile(r"\b(?:in reality|pays off|stands or falls|lays the foundation|holds up)\b", re.IGNORECASE)),
    ("R8 Gedankenstrich", re.compile(r"[—–]")),
    ("R9 typografische Anführungszeichen (uneinheitlich?)", re.compile(r"[“”„]")),
    ("Füllwort Honestly/frankly/to be honest", re.compile(r"\b(?:honestly|frankly|to be honest)\b", re.IGNORECASE)),
    ("Bauplan not X, it's Y", re.compile(r"\b(?:is|are|was|isn't|aren't|wasn't)(?: not|n't)? (?:a |an |the )?[^.!?]{1,40}[,.] (?:That's|It's|That is|It is|They're|They are) ")),
    ("Bauplan Even … am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))Even (?:the|a|an|my|his|her|their|its)\b")),
    ("Bauplan Not even am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))Not even\b")),
    ("Bauplan At least am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))At least\b")),
    ("Bauplan Superlativ-Bilanz", re.compile(r"\b(?:for the first time|I've ever|I have ever|never (?:seen|heard|met))\b", re.IGNORECASE)),
    ("Bauplan That explains / That means", re.compile(r"(?:^|(?<=[.!?]\s))That (?:explains|means|would be|makes)\b")),
])

# --------------------------------------------------------------------------
# Lesebefunde (Ergebnis des vollständigen Lesens, hier nur zum Zählen und
# damit Schlüssel und Wortlaut gegen die CSV geprüft werden).
# Felder: Schlüssel, Sprache, Regel der RAG-Pipeline, Stufe, Wortlaut-Ausschnitt.
# Stufe A = ändern empfohlen, B = bei ohnehin fälliger Aufnahme, C = vermerkt, lassen.
# --------------------------------------------------------------------------
BEFUNDE = [
    # Regel 1: Schlusssatz erklärt den Gag oder sagt, wie man ihn aufnehmen soll
    ("W1_TAV_MAX_0165", "de", 1, "A", "Da war lange keiner unten."),
    ("W1_HOGG_MAX_0135", "de", 1, "A", "Hier wurde schon mal was anderes gekocht als Zaubertrank."),
    ("W1_BERG_MAX_0040", "de", 1, "A", "Sehr konsequent, muss man sagen."),
    ("W1_TAV_MAX_0205", "de", 1, "B", "Mehr als zwei Teilnehmer hatte das Turnier wohl nicht."),
    ("W1_STAB_MAX_0565", "de", 1, "B", "Für eine Socke ist sie erstaunlich ordentlich."),
    ("W1_BERG_MAX_0125", "de", 1, "B", "Manche Träume muss man einfach laut sagen."),
    ("W1_INV_MAX_0085", "de", 1, "B", "Das ist immerhin ein Anfang."),
    ("W1_INV_MAX_0045", "de", 1, "B", "Ehrlich, aber ganz schön unheimlich."),
    ("W1_DORF_MAX_0265", "de", 1, "C", "Die hatten hier schon Ärger."),
    ("W1_TAV_MAX_0170", "de", 1, "C", "Da ist jemand ziemlich optimistisch, was Drachen angeht."),
    ("W1_TAV_MAX_0210", "de", 1, "C", "Humbert hat eindeutig Lieblinge."),
    ("W1_TAV_MAX_0225", "de", 1, "C", "Er plant voraus."),
    ("W1_TAV_MAX_0245", "de", 1, "C", "Das Publikum hier zahlt mit dem, was es übrig hat."),
    ("W1_SCHM_MAX_0080", "de", 1, "C", "Da war der Schmied wohl noch nicht so weit."),
    ("W1_SCHM_MAX_0085", "de", 1, "C", "Der Krug wartet noch auf seine Aufgabe."),
    ("W1_STAB_MAX_0045", "de", 1, "C", "Der Zahnstocher hat einen Lebenslauf."),
    ("W1_HOGG_MAX_0115", "de", 1, "C", "Der Schulleiter saß hier selbst mal."),
    ("W1_BRUE_MAX_0025", "de", 1, "C", "Kluges Tier."),
    ("W1_BRUE_MAX_0095", "de", 1, "C", "die wurde offensichtlich sehr geliebt"),
    ("W1_BRUE_MAX_0155", "de", 1, "C", "Der Mann ist ein Profi."),
    ("W1_WASS_MAX_0060", "de", 1, "C", "So viel Ehrlichkeit bin ich von Anzeigen gar nicht gewohnt."),
    ("W1_WASS_MAX_0090", "de", 1, "C", "Das sind zwei Gründe, und schon der erste reicht."),
    ("W1_WASS_MAX_0110", "de", 1, "C", "Die Frau denkt mit."),
    ("W1_WALD_MAX_0085", "de", 1, "C", "Dieses Märchen hat ein ernsthaftes Retourenproblem."),
    ("W1_WALD_MAX_0095", "de", 1, "C", "Sehr praktisch. Und ziemlich beunruhigend."),
    ("W1_WALD_MAX_0155", "de", 1, "C", "Da ist eine Bewegung entstanden."),
    ("W1_WALD_MAX_0605", "de", 1, "C", "Diese Socke hat Macht."),
    ("W1_LUFT_MAX_0165", "de", 1, "C", "So packt nur jemand, der schon oft umgezogen ist."),
    ("W1_TURM_MAX_0315", "de", 1, "C", "Der macht hier Karriere."),
    ("W1_SMAU_MAX_0235", "de", 1, "C", "Die Besen haben echt übertrieben."),
    ("W1_THRO_MAX_0115", "de", 1, "C", "Für seinen Mo, also für sich selbst."),
    ("W1_INV_MAX_0160", "de", 1, "C", "Die Goblins haben Prioritäten."),
    ("W1_INV_MAX_0165", "de", 1, "C", "Da wollten sie wohl eine Pause machen."),
    ("W1_DORF_PIX_0230_2", "de", 1, "C", "Daran siehst du, wie ernst es mir ist."),
    ("W1_DORF_PIX_0345_2", "de", 1, "C", "Auch das ist eine Kunst."),
    ("W1_TAV_PIX_0340_2", "de", 1, "C", "Das ist ein feiner Unterschied"),
    ("W1_TAV_PIX_0930_2", "de", 1, "C", "Ein Kater weiß, wann er warten muss."),
    ("W1_SCHM_PIX_0130", "de", 1, "C", "Eine Tragödie in Blech."),
    ("W1_BERG_PIX_0135_2", "de", 1, "C", "Das ist wahre Größe."),
    ("W1_HINT_PIX_0310", "de", 1, "C", "Das ist, wenn ich das anmerken darf, ein schlechter Start."),
    # Regel 2: Floskel (einzeln, vermerkt)
    ("W1_THRO_MAX_0230", "de", 2, "C", "aber das ist eine andere Geschichte"),
    # Regel 3: „kein X, das ist Y“, ohne dass jemand X behauptet hat (alle vermerkt)
    ("W1_ANK_PIX_0020_2", "de", 3, "C", "Ich urteile nicht, ich stelle nur fest."),
    ("W1_DORF_PIX_0340", "de", 3, "C", "Ich klettere nicht. Ich werde getragen."),
    ("W1_DORF_PIX_1120", "de", 3, "C", "Sie wartet auf Wasser, nicht auf Applaus."),
    ("W1_DORF_MAX_1130", "de", 3, "C", "Die soll wachsen, nicht schwimmen."),
    ("W1_TAV_PIX_1620_2", "de", 3, "C", "Das ist eine Taverne, kein Wachsfigurenkabinett."),
    ("W1_SCHM_PIX_0300_2", "de", 3, "C", "Das ist keine Treue, das ist Anbiederung."),
    ("W1_STAB_MAX_0410", "de", 3, "C", "Er wählt mich nicht, er pikst mich nur."),
    ("W1_STAB_MAX_0480", "de", 3, "C", "Thunfisch klebt nicht, Thunfisch stinkt."),
    ("W1_HOGG_PIX_0020", "de", 3, "C", "das ist Fellpflege und keine Einladung"),
    ("W1_HOGG_MAX_0185", "de", 3, "C", "Motten waren das nicht, das war ein Zauber, der danebenging."),
    ("W1_HOGG_MAX_0940", "de", 3, "C", "kommt bestimmt kein Trank raus, sondern Chaos"),
    ("W1_WALD_PIX_0135_2", "de", 3, "C", "Das ist keine Mode, das ist ein Röntgenbild"),
    ("W1_WALD_PIX_0540_2", "de", 3, "C", "Das war nicht ich. Das war die Natur."),
    ("W1_BERG_MAX_0670", "de", 3, "C", "Das ist kein Passwort mehr. Das ist eine ganze Kindheit."),
    ("W1_WECH_PIX_0110", "de", 3, "C", "Ich rede nicht mit Menschen, ich lasse mich von ihnen kommentieren."),
    ("W1_ABS_ZEL_0010", "de", 3, "C", "Eine Prinzessin zieht nicht einfach um. Sie zieht mit Stil um."),
    ("W1_ABS_GRI_0200", "de", 3, "C", "Das ist nicht unhöflich. Das ist Gewerkschaft."),
    ("W1_HINT_PIX_0230", "de", 3, "C", "Ich bin ein Kater, kein Lösungsbuch."),
    # Regel 4: Regie- und Entwurfssprache im angezeigten Text (beide unvertont)
    ("W1_DORF_NAR_0920", "de", 4, "A", "Ein Fahrradhupen-Geräusch."),
    ("W1_TAV_NAR_0040", "de", 4, "C", "Sein Porträt oben links beginnt zu blinken."),
    # Regel 10: Gleichförmigkeit (gleicher Bau oder gleiche Pointe noch einmal)
    ("W1_TURM_PIX_0105_2", "de", 10, "B", "welches von beiden ihm mehr Sorgen machen sollte"),
    ("W1_THRO_PIX_0710_2", "de", 10, "B", "Das ist das Traurigste, was ich heute gesehen habe, und ich habe Toadi gesehen."),
    ("W1_BERG_GRI_0440", "de", 10, "B", "Der Streik bleibt. Der Streik bleibt immer."),
    ("W1_BRUE_MAX_0015", "de", 10, "B", "Da hat wohl jemand die Leute gezählt, die nicht vorbeigekommen sind."),
    ("W1_WALD_MAX_0410", "de", 10, "C", "Keiner will hier den ersten Schritt machen."),
    ("W1_WECH_MAX_0108", "de", 10, "C", "Was genau, sagt er nicht."),
    ("W1_BERG_PIX_0810_2", "de", 10, "C", "Ein Keller mit Haltung."),
    ("W1_BERG_MAX_0050", "de", 10, "C", "Sogar die Kaffeemaschine streikt."),
    ("W1_SMAU_PIX_0826", "de", 10, "C", "Nur so ein Gedanke."),
]

# Englischer Wortlaut der Zeilen mit Stufe A und B (trägt dasselbe Muster wie das Deutsche;
# Ausnahme W1_DORF_NAR_0920, dort ist das Englische schon sauber). Nur zur Wortlautprüfung.
EN_WORTLAUT = OrderedDict([
    ("W1_TAV_MAX_0165", "Nobody's been down there for a long time."),
    ("W1_HOGG_MAX_0135", "Something other than potions has been cooked in here."),
    ("W1_BERG_MAX_0040", "Very consistent, you have to admit."),
    ("W1_TAV_MAX_0205", "I doubt the tournament had more than two entrants."),
    ("W1_STAB_MAX_0565", "For a sock, it's surprisingly tidy."),
    ("W1_BERG_MAX_0125", "Some dreams you just have to say out loud."),
    ("W1_INV_MAX_0085", "That's a start, at least."),
    ("W1_INV_MAX_0045", "Honest, but pretty creepy."),
    ("W1_DORF_NAR_0920", "A bicycle horn honks."),
    ("W1_TURM_PIX_0105_2", "which of the two should worry it more"),
    ("W1_THRO_PIX_0710_2", "That is the saddest thing I have seen today, and I have seen Toadi."),
    ("W1_BERG_GRI_0440", "The strike stays. The strike always stays."),
    ("W1_BRUE_MAX_0015", "Somebody's been counting the people who didn't get past."),
])

# Vorschläge aus Abschnitt 3a der Notiz (de, en). „ // “ ist eine Blasengrenze.
# Das Skript prüft Länge je Blase (höchstens 140 Zeichen) und lässt Katalog und
# Zählhilfen darüber laufen. None = keine Änderung.
VORSCHLAEGE = OrderedDict([
    ("W1_TAV_MAX_0165", (
        "Auf der Schwelle liegt Staub, und darin ist kein einziger Fußabdruck. Nur eine Spinnenspur, und die kehrt auf halbem Weg um.",
        "There's dust on the threshold, and not a single footprint in it. Just a spider's trail, and it turns back halfway.")),
    ("W1_HOGG_MAX_0135", (
        "Ich hab reingeguckt. Am Boden klebt eine Nudel. Die Grundlage gab's wohl schon mal mit Beilage.",
        "I had a look inside. There's a noodle stuck to the bottom. Looks like the base used to come with a side.")),
    ("W1_BERG_MAX_0040", (
        "Loren auf Schienen, und die Schienen enden direkt im Streikposten. Die Loren stehen Schlange, und keine drängelt.",
        "Mine carts on rails, and the rails end right at the picket line. The carts are queueing, and not one is pushing in.")),
    ("W1_DORF_NAR_0920", ("Eine Fahrradhupe hupt.", None)),
    ("W1_TAV_MAX_0205", (
        "Auf dem Sims steht ein Pokal: „Zweiter Platz, Armdrücken gegen Troll.“ Ein Henkel ist verbogen. Der Arm vermutlich auch.",
        "There's a trophy on the mantelpiece: \"Second place, arm wrestling against a troll.\" One handle is bent. So was the arm, probably.")),
    ("W1_STAB_MAX_0565", (
        "Sie hat sich gerade selbst nach Farbe sortiert, rot zu rot und weiß zu weiß. Das schafft meine Sockenschublade seit Jahren nicht.",
        "It just sorted itself by colour, red to red and white to white. My sock drawer hasn't managed that in years.")),
    ("W1_BERG_MAX_0125", (
        "Er hat im Schlaf „mehr Urlaub“ gemurmelt. Und dann, ganz leise: „Antrag angenommen.“",
        "He mumbled \"more holidays\" in his sleep. And then, very quietly: \"Motion carried.\"")),
    ("W1_INV_MAX_0085", (
        "Ich hab „Hallo“ reingesagt, und er hat „Hallo“ zurückgesagt. Viel weiter komm ich bei Gesprächen sonst auch nicht.",
        "I said \"hello\" into it, and it said \"hello\" back. That's about as far as my conversations usually get.")),
    ("W1_INV_MAX_0045", (
        "Kleingedruckt steht da: „Lieferung nur bis zum Waldrand, danach auf eigene Gefahr.“ Und noch kleiner: „Gilt auch für die Oma.“",
        "The small print says: \"Delivery only to the edge of the forest, beyond that at your own risk.\" And even smaller: \"Also applies to Grandma.\"")),
    ("W1_TURM_PIX_0105_2", (
        "Und sehr wütend. Das Fell wächst nach. Der Besen nicht.",
        "And very angry. The fur grows back. The broom will not.")),
    ("W1_THRO_PIX_0710_2", (
        "Ich habe heute schon Toadi gesehen. Das hier ist trauriger.",
        "I have already seen Toadi today. This is sadder.")),
    ("W1_BERG_GRI_0440", (
        "Geh. Wir streiken weiter. Auch nach Feierabend. Außer, jemand bringt Licht.",
        "Go on. We'll keep striking. After hours too. Unless someone brings light.")),
    ("W1_BRUE_MAX_0015", (
        "In den Steinen sind lauter Striche eingeritzt, darüber steht „Abgewiesen“. Unter „Durchgelassen“ ist der Stein noch wie neu.",
        "There are loads of tally marks scratched into the stones, under the word \"Refused\". Under \"Let through\" the stone is as good as new.")),
])

BAUPLAENE = OrderedDict([
    ("Zettel-Zweitzeile in der Taverne (Max findet beim zweiten Ansehen etwas Geschriebenes)", [
        "W1_TAV_MAX_0115", "W1_TAV_MAX_0125", "W1_TAV_MAX_0175", "W1_TAV_MAX_0205", "W1_TAV_MAX_0225",
        "W1_TAV_MAX_0275", "W1_TAV_MAX_0295"]),
    ("X hat [Geschichte, Stil, Macht …] als Schlussurteil", [
        "W1_TAV_MAX_0110", "W1_TAV_MAX_0210", "W1_STAB_MAX_0045", "W1_STAB_PIX_0075_2", "W1_HOGG_PIX_0220",
        "W1_WALD_MAX_0085", "W1_WALD_MAX_0605", "W1_WALD_PIX_0710", "W1_LUFT_PIX_0170", "W1_BERG_PIX_0130",
        "W1_TURM_PIX_0325_2", "W1_THRO_MAX_0125", "W1_THRO_MAX_0310", "W1_INV_MAX_0160"]),
    ("Etikett-Schluss „Das ist [Abstraktum].“", [
        "W1_SCHM_SCH_0220", "W1_STAB_STA_0240_2", "W1_LUFT_TOA_0640", "W1_BERG_PIX_0135_2", "W1_THRO_PIX_0185_2",
        "W1_INV_PIX_0075", "W1_ABS_SCH_0150", "W1_ABS_GRI_0200", "W1_ABS_ALW_0070", "W1_TURM_PIX_0320",
        "W1_WASS_PIX_0080_2"]),
    ("„Da/Hier hat jemand …“", [
        "W1_DORF_MAX_0310", "W1_TAV_MAX_0170", "W1_STAB_MAX_0065", "W1_HOGG_MAX_0135", "W1_BRUE_MAX_0015",
        "W1_BRUE_PIX_0080", "W1_WALD_PIX_0130", "W1_LUFT_PIX_0080", "W1_THRO_MAX_0120"]),
    ("„X ist das/der Einzige …“", [
        "W1_STAB_MAX_0055", "W1_STAB_MAX_0085", "W1_TAV_MAX_0350", "W1_HOGG_PIX_0740_2", "W1_WALD_PIX_0060_2",
        "W1_TURM_PIX_0250_2", "W1_SMAU_SMA_0340", "W1_SMAU_SMA_0620", "W1_THRO_MAX_0165"]),
    ("Entweder-oder-Schluss", [
        "W1_DORF_PIX_0200_2", "W1_TAV_MAX_0220", "W1_HOGG_MAX_0140", "W1_WALD_PIX_0590_2", "W1_BERG_PIX_0820_2",
        "W1_THRO_MAX_0130"]),
    ("„… beides / von beiden“ und „… ist das dasselbe“", [
        "W1_DORF_PIX_0200_2", "W1_DORF_TOA_0620", "W1_HOGG_ALW_0580", "W1_HOGG_PIX_0680", "W1_TURM_PIX_0100_2",
        "W1_TURM_PIX_0105_2", "W1_TURM_PIX_0150_2", "W1_WECH_PIX_0070_2", "W1_ABS_STA_0120", "W1_HINT_PIX_0010_2",
        "W1_STAB_STA_0710", "W1_SMAU_GRI_0570"]),
    ("„Oder …“ als Nachklapp (Max und Pixel)", [
        "W1_ANK_PIX_0090_2", "W1_DORF_MAX_0395", "W1_TAV_MAX_1230", "W1_STAB_MAX_0035", "W1_BRUE_MAX_0470",
        "W1_WALD_MAX_0010", "W1_WALD_MAX_0110", "W1_TURM_MAX_0120", "W1_SMAU_PIX_0160_2", "W1_WECH_MAX_0100"]),
    ("Benennung. Dreierreihe. Urteil. (Max)", [
        "W1_SCHM_MAX_0030", "W1_SCHM_MAX_0070", "W1_HOGG_MAX_0170", "W1_LUFT_MAX_0150", "W1_BERG_MAX_0100",
        "W1_WALD_MAX_0160"]),
    ("Pixels Dreierreihe am Zeilenanfang", [
        "W1_DORF_PIX_0410", "W1_STAB_PIX_0120", "W1_HOGG_PIX_0220", "W1_BRUE_PIX_0160", "W1_SMAU_PIX_0190",
        "W1_THRO_PIX_0720", "W1_WASS_PIX_0170", "W1_BERG_PIX_0810", "W1_WECH_PIX_0020", "W1_TURM_PIX_0290"]),
    ("Wer-Sentenz", [
        "W1_DORF_MAX_0225", "W1_TAV_PIX_0280_2", "W1_HOGG_PIX_0190_2", "W1_HOGG_PIX_0650", "W1_BRUE_PIX_1120_2",
        "W1_WALD_MAX_0730", "W1_WALD_MAX_0600", "W1_SMAU_PIX_0160", "W1_HINT_PIX_0113_2"]),
    ("Superlativ-Bilanz", [
        "W1_DORF_MAX_0275", "W1_LUFT_PIX_0270", "W1_LUFT_PIX_0300_2", "W1_THRO_PIX_0710_2", "W1_WASS_PIX_0085_2",
        "W1_INV_PIX_0035", "W1_TAV_HUM_1270", "W1_LUFT_MAK_0500"]),
    ("„Endlich (mal) ein/jemand …“", [
        "W1_DORF_PIX_0140", "W1_DORF_MAX_0290", "W1_TAV_PIX_0080", "W1_HOGG_ALW_0070", "W1_LUFT_MAX_0110",
        "W1_LUFT_PIX_0130"]),
    ("Riech- und Hör-Beteuerung (Pixel)", [
        "W1_TAV_PIX_0380_2", "W1_TAV_PIX_0390", "W1_TAV_PIX_1610", "W1_WASS_PIX_0050_2", "W1_LUFT_PIX_0170",
        "W1_THRO_PIX_0180"]),
    ("„… nennt man / nenne ich …“", [
        "W1_DORF_PIX_0400", "W1_STAB_STA_0240_2", "W1_STAB_MAX_0550", "W1_THRO_PIX_0185_2", "W1_SCHM_SCH_0760"]),
    ("„Ohne X ist es / wäre ich nur Y“", [
        "W1_STAB_STA_0260", "W1_HOGG_ALW_0342", "W1_BRUE_WAL_1250", "W1_THRO_MOD_0197"]),
    ("Abschied mit „Geh (nur).“", [
        "W1_TAV_GOL_0800", "W1_HOGG_ALW_0440", "W1_SMAU_SMA_0400", "W1_BERG_GRI_0440"]),
    ("Urteil über die Ehrlichkeit eines Zettels", [
        "W1_INV_MAX_0045", "W1_WALD_MAX_0095", "W1_WASS_MAX_0060"]),
    ("Max spricht in ein leeres Gefäß", [
        "W1_SCHM_MAX_0085", "W1_INV_MAX_0060", "W1_INV_MAX_0085"]),
    ("Zwillinge über Räume hinweg (gleicher Wortlaut am Schluss)", [
        "W1_HOGG_MAX_0130", "W1_WECH_MAX_0108", "W1_WASS_PIX_0170", "W1_BERG_PIX_0810_2", "W1_SMAU_PIX_0826",
        "W1_LUFT_ZEL_0760", "W1_TAV_MAX_0265", "W1_BRUE_MAX_0015", "W1_DORF_MAX_0257", "W1_BERG_MAX_0105"]),
    ("Goblin- und Trollparole „Wir sind X, keine Y“ (nicht als Befund gezählt)", [
        "W1_BERG_MAX_0025", "W1_BERG_GO1_0200", "W1_BERG_GRI_0360", "W1_BERG_GRI_0380", "W1_BERG_GRI_0600",
        "W1_SMAU_GRI_0650", "W1_BRUE_WAL_0280", "W1_BRUE_WAL_0940"]),
])

CLUSTER = [
    ("TAV", "sieben Zweitzeilen mit Zettel, Ritzung oder Rückseite", [
        "W1_TAV_MAX_0115", "W1_TAV_MAX_0125", "W1_TAV_MAX_0175", "W1_TAV_MAX_0205", "W1_TAV_MAX_0225",
        "W1_TAV_MAX_0275", "W1_TAV_MAX_0295"]),
    ("TAV", "Kellertür: die zweite Zeile sagt die erste noch einmal", ["W1_TAV_MAX_0160", "W1_TAV_MAX_0165"]),
    ("TAV", "Schwerter und Schilder: drei Zeilen enden auf ein Urteil über Humbert", [
        "W1_TAV_MAX_0210", "W1_TAV_MAX_0220", "W1_TAV_MAX_0225"]),
    ("TAV", "Pixel beteuert dreimal, dass er es riecht oder hört", [
        "W1_TAV_PIX_0380_2", "W1_TAV_PIX_0390", "W1_TAV_PIX_1610"]),
    ("TURM", "dreimal „von beiden/beidem“, zwei davon am selben Besen", [
        "W1_TURM_PIX_0100_2", "W1_TURM_PIX_0105_2", "W1_TURM_PIX_0150_2"]),
    ("BERG", "Loren und Kaffeemaschine: zweimal „streikt auch“", ["W1_BERG_MAX_0045", "W1_BERG_MAX_0050"]),
    ("INV", "Eimer und Krug: Max ruft hinein, es hallt", ["W1_INV_MAX_0060", "W1_INV_MAX_0085"]),
    ("INV", "Tarifvertrag: beide Zeilen enden auf ein Urteil über die Goblins", ["W1_INV_MAX_0160", "W1_INV_MAX_0165"]),
    ("WALD", "Rosen: dieselbe Pointe (keiner fängt an) zweimal", ["W1_WALD_MAX_0050", "W1_WALD_MAX_0410"]),
    ("THRO", "vier Max-Zeilen hintereinander mit Schlussurteil über Moderwort", [
        "W1_THRO_MAX_0115", "W1_THRO_MAX_0120", "W1_THRO_MAX_0125", "W1_THRO_MAX_0130"]),
]


def zusatz_w1(zeilen: list[tuple[str, str, str]]) -> None:
    """Zählungen, die nur Welt 1 braucht, und Prüfung der eigenen Vorschläge."""
    idx = {k: (de, en) for k, de, en in zeilen}
    print()
    print("Zeichen und Längen:")
    print(f"  de „: {sum(de.count('„') for _, de, _ in zeilen)}, de “: {sum(de.count('“') for _, de, _ in zeilen)}, "
          f"en gerade \": {sum(en.count(chr(34)) for _, _, en in zeilen)}, "
          f"en typografisch: {sum(len(re.findall('[“”„]', en)) for _, _, en in zeilen)}")
    print(f"  Gedankenstriche de: {sum(len(re.findall('[—–]', de)) for _, de, _ in zeilen)}, "
          f"en: {sum(len(re.findall('[—–]', en)) for _, _, en in zeilen)}")
    print(f"  Zeilen über 140 Zeichen de: {sum(1 for _, de, _ in zeilen if len(de) > 140)}, "
          f"en: {sum(1 for _, _, en in zeilen if len(en) > 140)}")
    kurz = re.compile(r"\b\w+(?:n't|'ll|'re|'ve|'m|'d)\b|\b(?:it|that|he|she|there|what|who|here|let)'s\b", re.IGNORECASE)
    pix_kurz = [k for k, _, en in zeilen if figur(k) == "PIX" and kurz.search(en)]
    print(f"  Pixel englisch mit Kurzform: {len(pix_kurz)} {pix_kurz[:5]}")

    print()
    print("Max-Zeilen mit Geschriebenem:")
    fundort = re.compile(r"\b(?:steht|Zettel|Schild|geritzt|eingeritzt|Bleistift|Rückseite|Kleingedruckt|kleiner|gekritzelt|"
                         r"geschrieben|Plakat|heißt)\b")
    mx = [(k, de) for k, de, _ in zeilen if figur(k) == "MAX"]
    zit = [(k, de) for k, de in mx if "„" in de]
    fund = [(k, de) for k, de in zit if fundort.search(de)]
    endet = [(k, de) for k, de in fund if de.rstrip().endswith("“")]
    print(f"  Max-Zeilen: {len(mx)}; mit Zitat: {len(zit)}; davon mit Fundort-Wort: {len(fund)}; "
          f"davon endet die Zeile auf dem Zitat: {len(endet)}; mit Satz nach dem Zitat: {len(fund) - len(endet)}")
    je = Counter(raum(k) for k, _ in fund)
    print("  mit Fundort-Wort je Raum: " + ", ".join(f"{r} {n}" for r, n in je.most_common()))

    print()
    print("Figurenwörter (kein Befund, nur gezählt):")
    for name, rx in (("und zwar", r"\bund zwar\b"), ("offenbar", r"\boffenbar\b"), ("immerhin", r"\b[Ii]mmerhin\b"),
                     ("Sogar/Selbst (Wort)", r"\b(?:[Ss]ogar|Selbst (?:der|die|das|den|dem|ein\w*))\b"),
                     ("Doppelpunkt ohne Zitat danach", r":(?! ?[„\"])"),
                     ("Pixel kommentiert die eigene Aussage",
                      r"(?:das meine ich|[Ii]ch meine das|[Ii]ch sage das|sage ich|[Ii]ch erwähne das|wenn ich das anmerken darf|"
                      r"offen gesagt|[Ii]ch gebe zu|[Ii]ch stelle (?:nur |lediglich )?fest|[Gg]enauer gesagt|nur so ein Gedanke)"),
                     ("riechen/hören als Beteuerung", r"(?:rieche ich|riecht man|[Ii]ch rieche so etwas|[Ii]ch höre so etwas|höre ich)")):
        p = re.compile(rx)
        tr = [k for k, de, _ in zeilen if p.search(de)]
        fig = Counter(figur(k) for k in tr)
        print(f"  {name}: {len(tr)} ({', '.join(f'{f} {n}' for f, n in fig.most_common(6))})")

    print()
    fehler = 0
    for k, wort in EN_WORTLAUT.items():
        if k not in idx or wort not in idx[k][1]:
            print(f"FEHLER EN-Wortlaut: {k}: {wort}")
            fehler += 1
    print(f"Englischer Wortlaut der A- und B-Zeilen: {len(EN_WORTLAUT)} geprüft, Prüffehler: {fehler}")

    print()
    print("Vorschläge (Länge je Blase, Katalog, Zählhilfen):")
    fehler = 0
    ab = {b[0] for b in BEFUNDE if b[3] in "AB"}
    if set(VORSCHLAEGE) != ab:
        print(f"FEHLER: Vorschläge und A/B-Befunde decken sich nicht: {sorted(set(VORSCHLAEGE) ^ ab)}")
        fehler += 1
    for k, (vde, ven) in VORSCHLAEGE.items():
        if k not in idx:
            print(f"FEHLER Vorschlag: {k} fehlt")
            fehler += 1
            continue
        for sp, v, zus in (("de", vde, ZUSATZ_DE), ("en", ven, ZUSATZ_EN)):
            if v is None:
                continue
            blasen = v.split(" // ")
            lang = max(len(b) for b in blasen)
            tr = katalog(v, sp)
            zh = [n for n, p in zus.items() if p.search(v) and not n.startswith("R9")]
            if sp == "de" and re.search(r"[\"—–]", v):
                zh.append("Zeichen")
            if sp == "en" and re.search(r"[“”„—–]", v):
                zh.append("Zeichen")
            if figur(k) == "PIX" and sp == "en" and kurz.search(v):
                zh.append("Pixel-Kurzform")
            alt_len = len(idx[k][0 if sp == "de" else 1])
            marke = "" if (lang <= 140 and not tr and not zh) else "  <-- PRÜFEN"
            if marke:
                fehler += 1
            print(f"  {k} {sp}: {len(blasen)} Blase(n), längste {lang} (Original {alt_len}), Katalog {tr or 0}, Zählhilfen {zh or 0}{marke}")
    print(f"Vorschläge: {len(VORSCHLAEGE)} Zeilen, Auffälligkeiten: {fehler}")
    voc = sorted(b[0] for b in BEFUNDE if b[3] in "AB" and figur(b[0]) != "NAR")
    print(f"Vertonte Zeilen mit Stufe A: {sum(1 for b in BEFUNDE if b[3] == 'A' and figur(b[0]) != 'NAR')}, "
          f"mit Stufe B: {sum(1 for b in BEFUNDE if b[3] == 'B' and figur(b[0]) != 'NAR')}, "
          f"unvertont (NAR) mit A oder B: {sum(1 for b in BEFUNDE if b[3] in 'AB' and figur(b[0]) == 'NAR')}; {len(voc)} vertont gesamt")


def lesebefunde(zeilen: list[tuple[str, str, str]], je_raum: "OrderedDict[str, list]") -> None:
    idx = {k: (de, en) for k, de, en in zeilen}
    fehler = 0
    for k, sp, _r, _st, wort in BEFUNDE:
        if k not in idx or wort not in idx[k][0 if sp == "de" else 1]:
            print(f"FEHLER Befund: {k} ({sp}) Wortlaut nicht gefunden: {wort}")
            fehler += 1
    for name, keys in BAUPLAENE.items():
        for k in keys:
            if k not in idx:
                print(f"FEHLER Bauplan {name}: {k} fehlt")
                fehler += 1
    for r, name, keys in CLUSTER:
        for k in keys:
            if k not in idx:
                print(f"FEHLER Cluster {name}: {k} fehlt")
                fehler += 1
    print()
    print(f"Lesebefunde: {len(BEFUNDE)} Zeilen, Prüffehler: {fehler}")
    print("Regel | A | B | C | gesamt | de | en")
    for regel in sorted({b[2] for b in BEFUNDE}):
        bs = [b for b in BEFUNDE if b[2] == regel]
        z = Counter(b[3] for b in bs)
        sp = Counter(b[1] for b in bs)
        print(f"{regel} | {z['A']} | {z['B']} | {z['C']} | {len(bs)} | {sp['de']} | {sp['en']}")
    z = Counter(b[3] for b in BEFUNDE)
    print(f"alle | {z['A']} | {z['B']} | {z['C']} | {len(BEFUNDE)}")
    print()
    print("Raum | Zeilen | stark (Regel 1-4) A+B | stark vermerkt C | Regel 10 | Cluster")
    for r, zs in je_raum.items():
        ab = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] <= 4 and b[3] in "AB")
        c = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] <= 4 and b[3] == "C")
        r10 = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] == 10)
        cl = sum(1 for c_ in CLUSTER if c_[0] == r)
        print(f"{r} | {len(zs)} | {ab} | {c} | {r10} | {cl}")
    print()
    print("Baupläne (Schlüssellisten aus dem Lesen):")
    for name, keys in BAUPLAENE.items():
        je = Counter(raum(k) for k in keys)
        fig = Counter(figur(k) for k in keys)
        print(f"  {name}: {len(keys)} ({', '.join(f'{r} {n}' for r, n in je.items())}; "
              f"{', '.join(f'{f} {n}' for f, n in fig.items())})")
    alle = {k for keys in BAUPLAENE.values() for k in keys} | {b[0] for b in BEFUNDE if b[1] == "de"}
    max_alle = [k for k, _, _ in zeilen if figur(k) == "MAX"]
    max_bau = [k for k in max_alle if k in alle]
    print(f"  Max-Zeilen gesamt: {len(max_alle)}; davon in mindestens einem Bauplan oder Befund: {len(max_bau)} "
          f"({100 * len(max_bau) / len(max_alle):.1f} %)")
    je_fig = Counter(figur(k) for k, _, _ in zeilen)
    print("  Zeilen je Figur: " + ", ".join(f"{f} {n}" for f, n in je_fig.most_common()))


def zeilen_lesen() -> list[tuple[str, str, str]]:
    with CSV.open(encoding="utf-8", newline="") as f:
        return [(r["keys"], r["de"], r["en"]) for r in csv.DictReader(f) if r["keys"].startswith("W1_")]


def raum(schluessel: str) -> str:
    return schluessel.split("_")[1]


def figur(schluessel: str) -> str:
    return schluessel.split("_")[2]


def basis(schluessel: str) -> str:
    """Schlüssel ohne Blasen-Suffix (W1_SAV_MAX_0265_2 -> W1_SAV_MAX_0265)."""
    teile = schluessel.split("_")
    if len(teile) >= 5 and teile[-1].isdigit() and len(teile[-1]) == 1:
        return "_".join(teile[:-1])
    return schluessel


def katalog(text: str, sprache: str) -> list[str]:
    muster = _AI_TELLS_EN if sprache == "en" else _AI_TELLS
    namen = _AI_TELLS_EN_NAMEN if sprache == "en" else _AI_TELLS_NAMEN
    treffer = []
    for p, n in zip(muster, namen):
        treffer += [n] * len(p.findall(text))
    return treffer


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lesen", metavar="ORDNER", help="je Raum eine Textdatei schreiben")
    ap.add_argument("--ids", action="store_true", help="Treffer mit Schlüssel und Wortlaut")
    ap.add_argument("--suche", nargs=2, metavar=("SPRACHE", "REGEX"), help="freie Suche (de|en)")
    a = ap.parse_args()

    zeilen = zeilen_lesen()
    je_raum: OrderedDict[str, list[tuple[str, str, str]]] = OrderedDict()
    for z in zeilen:
        je_raum.setdefault(raum(z[0]), []).append(z)

    if a.suche:
        sp, rx = a.suche
        p = re.compile(rx)
        n = 0
        for k, de, en in zeilen:
            t = de if sp == "de" else en
            if p.search(t):
                n += 1
                print(f"{k}\t{t}")
        print(f"# {n} Zeilen")
        return

    if a.lesen:
        ziel = Path(a.lesen)
        ziel.mkdir(parents=True, exist_ok=True)
        for r, zs in je_raum.items():
            with (ziel / f"{r}.txt").open("w", encoding="utf-8") as f:
                for k, de, en in zs:
                    f.write(f"{k}\n  de: {de}\n  en: {en}\n")
            print(f"{r}: {len(zs)} Zeilen -> {ziel / (r + '.txt')}")
        print(f"gesamt: {len(zeilen)}")
        return

    print(f"W1-Zeilen gesamt: {len(zeilen)}; Räume: {len(je_raum)}")
    print()
    print("Raum | Zeilen | davon NAR | Katalog de | Katalog en | Absätze >= Schwelle de | en")
    ges = Counter()
    funde: list[str] = []
    for r, zs in je_raum.items():
        nar = sum(1 for k, _, _ in zs if figur(k) == "NAR")
        kd = ke = 0
        # Absatz = eine Zeile mit ihren Blasen
        abs_de: Counter[str] = Counter()
        abs_en: Counter[str] = Counter()
        for k, de, en in zs:
            td, te = katalog(de, "de"), katalog(en, "en")
            kd += len(td)
            ke += len(te)
            abs_de[basis(k)] += len(td)
            abs_en[basis(k)] += len(te)
            for n in td:
                funde.append(f"de\t{k}\t{n}\t{de}")
            for n in te:
                funde.append(f"en\t{k}\t{n}\t{en}")
        sd = sum(1 for v in abs_de.values() if v >= AI_TELL_THRESHOLD)
        se = sum(1 for v in abs_en.values() if v >= AI_TELL_THRESHOLD)
        print(f"{r} | {len(zs)} | {nar} | {kd} | {ke} | {sd} | {se}")
        ges.update(zeilen=len(zs), nar=nar, kd=kd, ke=ke, sd=sd, se=se)
    print(f"gesamt | {ges['zeilen']} | {ges['nar']} | {ges['kd']} | {ges['ke']} | {ges['sd']} | {ges['se']}")
    print()
    print("Katalog-Treffer mit Schlüssel:")
    for f in funde:
        print("  " + f)

    for sp, zus in (("de", ZUSATZ_DE), ("en", ZUSATZ_EN)):
        print()
        print(f"Zusätzliche Zählhilfen ({sp}), Zeilen mit Treffer:")
        for name, p in zus.items():
            tr = [(k, de if sp == "de" else en) for k, de, en in zeilen if p.search(de if sp == "de" else en)]
            je = Counter(raum(k) for k, _ in tr)
            vert = ", ".join(f"{r} {n}" for r, n in je.items())
            print(f"  {name}: {len(tr)}" + (f" ({vert})" if tr else ""))
            if a.ids:
                for k, t in tr:
                    print(f"      {k}\t{t}")

    lesebefunde(zeilen, je_raum)
    zusatz_w1(zeilen)


if __name__ == "__main__":
    main()
