#!/usr/bin/env python3
"""Humanizer-Prüfung Welt 2 (Review 2026-12-23, Notiz hz-w2.md).

Liest alle Zeilen mit Schlüssel W2_ aus game/lokalisierung/texte.csv und

1. schreibt sie je Raum in eine Textdatei (zum vollständigen Lesen),
2. lässt den Musterkatalog des Humanizers aus RAG-Pipeline 2.0 darüber laufen
   (ragpipe/profiles/academic/agents.py: STIFF_STARTERS, _AI_TELLS,
   STIFF_STARTERS_EN, _AI_TELLS_EN, AI_TELL_THRESHOLD; hier kopiert, das Paket
   wird nicht importiert),
3. zählt Zeichen aus Regel 8 und 9 (Gedankenstriche, Anführungszeichen) und
   einige Baupläne, die beim Lesen aufgefallen sind (nur als Zählhilfe),
4. prüft Schlüssel und Wortlaut aller Lesebefunde gegen die CSV, zählt sie je
   Regel, Stufe und Raum und prüft die eigenen Vorschläge gegen Katalog,
   Zeichen und Länge je Blase (140 Zeichen).

Aufruf:
    python3 docs/review/2026-12-23/werkzeuge/hz_w2.py                 # Zählung
    python3 docs/review/2026-12-23/werkzeuge/hz_w2.py --lesen /tmp/hz-w2
    python3 docs/review/2026-12-23/werkzeuge/hz_w2.py --ids           # Treffer mit Schlüssel
    python3 docs/review/2026-12-23/werkzeuge/hz_w2.py --suche de 'Sogar'
    python3 docs/review/2026-12-23/werkzeuge/hz_w2.py --katalog-pruefen PFAD/agents.py
    python3 docs/review/2026-12-23/werkzeuge/hz_w2.py --anhang        # Wortlaute für die Notiz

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
    # Welt 2: beim Lesen aufgefallen
    ("Bauplan …, und zwar", re.compile(r"\bund zwar\b", re.IGNORECASE)),
    ("Bauplan Ein-Wort-Satz am Zeilenende", re.compile(r"(?<=[.!?] )(?:Noch|Fast|Leider|Hoffentlich|Vermutlich|Glaub ich|Glaube ich|Irgendwann|Super|Zu Recht|Noch nicht|Rückwärts|Angebissen|Nackt|Nass|Dreimal|Immer)\.$")),
    ("Bauplan …, und das ist/kann/zählt (angehängtes Urteil)", re.compile(r", und (?:genau )?(?:das|die|der) (?:ist|sind|kann|zählt|meine|war)\b")),
    ("Bauplan X, also Y (Benennen)", re.compile(r", also (?!ist|kann|trinkt|gehört|steckt|brauch|fass)")),
    ("Bauplan Also: / Heißt:", re.compile(r"(?:^|(?<=[.!?] ))(?:Also|Heißt|Doch|Nein): ")),
    ("Bauplan Also am Satzanfang (Selbstkorrektur und Folgerung)", re.compile(r"(?:^|(?<=[.!?] ))Also[,:]? (?!ist|kann|gut,|los|dann)")),
    ("Bauplan Bei uns …", re.compile(r"\bBei uns\b")),
    ("Wort einzig", re.compile(r"[Ee]inzig")),
    ("R4 Entwurfswort (Raum, Inventar, Symbol, Klick, Ziffer)", re.compile(r"\b(?:Raum|Inventar|\w*Symbol|Klick ihn)\b|(?:Beamter|[Tt]ag) \d")),
    ("Bauplan [Handlung]? Dann …", re.compile(r"\? Dann ")),
    ("Wort trotzdem", re.compile(r"\btrotzdem\b", re.IGNORECASE)),
    ("Wort offenbar/eindeutig/quasi/im Grunde/sozusagen", re.compile(r"\b(?:offenbar|eindeutig|quasi|im Grunde|sozusagen)\b")),
    ("Wort Endlich am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))Endlich\b")),
    ("Wort sogar", re.compile(r"\bsogar\b", re.IGNORECASE)),
    ("Wort nennen (nennt/nenne/nennen)", re.compile(r"\bnenn(?:t|e|en)?\b")),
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
    ("Wort actually", re.compile(r"\bactually\b", re.IGNORECASE)),
    ("Wort namely", re.compile(r"\bnamely\b", re.IGNORECASE)),
    ("Bauplan Well, / Well: (Selbstkorrektur)", re.compile(r"(?:^|(?<=[.!?] ))Well[,:] ")),
    ("Bauplan X, so Y (für „also“)", re.compile(r", so (?:a |an |the |like |paper |something )")),
    ("Wort basically/literally/simply", re.compile(r"\b(?:basically|literally|simply)\b", re.IGNORECASE)),
    ("Länge über 140 Zeichen", re.compile(r"^.{141,}$")),
])

# --------------------------------------------------------------------------
# Lesebefunde (Ergebnis des vollständigen Lesens aller 1515 Zeilen, de und en).
# Stehen hier, damit Schlüssel und Wortlaut gegen die CSV geprüft und die
# Zahlen der Notiz gezählt statt geschätzt werden.
# Felder: Schlüssel, Sprache, Regel der RAG-Pipeline, Stufe, Wortlaut-Ausschnitt.
# Stufe A = ändern empfohlen, B = bei ohnehin fälliger Aufnahme, C = vermerkt, lassen.
# --------------------------------------------------------------------------
BEFUNDE = [
    # Regel 1: Schlusssatz erklärt den Gag, bilanziert oder sagt, wie man ihn aufnehmen soll
    ("W2_THRO_MAX_0060", "de", 1, "A", "Das wird ein langer Nachmittag."),
    ("W2_WERK_MAX_0145", "de", 1, "A", "Die zwei passen gut zusammen."),
    ("W2_AGOR_MAX_0130", "de", 1, "A", "Manche Dinge ändern sich in zweitausend Jahren einfach nicht."),
    ("W2_STOL_MAX_0055_2", "de", 1, "B", "Typisch Götter."),
    ("W2_HIER_MAX_0035", "de", 1, "B", "Die Antike hatte offenbar keine Likes."),
    ("W2_SPHX_MAX_0045", "de", 1, "B", "Da hat sie aufgegeben, bevor das Rätsel überhaupt angefangen hat."),
    ("W2_SPHX_MAX_0560", "de", 1, "B", "Regeln sind Regeln."),
    ("W2_WERK_MAX_0095", "de", 1, "B", "und das ist ziemlich selten."),
    ("W2_BUER_MAX_0055", "de", 1, "B", "Erledigt ist hier nichts."),
    ("W2_BUER_MAX_0075", "de", 1, "B", "Da hat es wohl jemand benutzt."),
    ("W2_GRAB_MAX_0125", "de", 1, "B", "Kürzer kann man ein Leben echt nicht zusammenfassen."),
    ("W2_GRAB_PIX_0200_2", "de", 1, "B", "Das ist das Traurigste, was ich je gesehen habe."),
    ("W2_INV_MAX_0510", "de", 1, "B", "und das ist eine gefährliche Mischung."),
    ("W2_NIL_MAX_0470", "de", 1, "C", "Der Fluss ist ziemlich wählerisch."),
    ("W2_NIL_MAX_1005", "de", 1, "C", "Ich hätte ehrlich nicht gedacht, dass das geht."),
    ("W2_STOL_MAX_0045", "de", 1, "C", "Griechischer Sand hat offenbar keine Termine."),
    ("W2_STOL_MAX_0050", "de", 1, "C", "Der Fluss wiederholt sich gern."),
    ("W2_HAFS_MAX_0075", "de", 1, "C", "Hier erfindet sogar das Türschild was."),
    ("W2_FAHR_MAX_0120", "de", 1, "C", "Zurückspulen funktioniert also auch bei Getränken, gut zu wissen."),
    ("W2_THRO_MAX_0130", "de", 1, "C", "Das ist echtes Talent."),
    ("W2_THRO_MAX_0320", "de", 1, "C", "Das ist quasi ein Napf für Götter."),
    ("W2_THRO_MAX_0355", "de", 1, "C", "Hier ist die Sonne das modernere Licht."),
    ("W2_HIER_MAX_0030", "de", 1, "C", "Das ist im Grunde ein Emoji-Menü aus Stein."),
    ("W2_SPHX_PIX_0440", "de", 1, "C", "Das ist das Schlimmste daran."),
    ("W2_WERK_MAX_0050", "de", 1, "C", "und das kann ich verstehen."),
    ("W2_KRON_MAX_0010", "de", 1, "C", "und genau das ist ja das Problem."),
    ("W2_BUER_MAX_0525", "de", 1, "C", "Jetzt ist der falsche Name amtlich."),
    ("W2_AGOR_MAX_0210", "de", 1, "C", "und das ist eigentlich unmöglich."),
    ("W2_AGOR_MAX_0520", "de", 1, "C", "Ich wusste nicht, dass das überhaupt geht."),
    ("W2_SAND_MAX_0240", "de", 1, "C", "Brian hatte mal Humor. Irgendwann."),
    ("W2_STAD_MAX_0120", "de", 1, "C", "Einfach so vor sich hin."),
    ("W2_STAD_MAX_0265", "de", 1, "C", "Das ist sozusagen sein politisches Programm."),
    ("W2_STAD_MAX_0280", "de", 1, "C", "In Olympia ist das Amt stärker als jeder Athlet."),
    ("W2_FINA_PIX_0090_2", "de", 1, "C", "Ich finde, das passt zu dir."),
    ("W2_INV_MAX_0040", "de", 1, "C", "Das ist sein Schicksal, auch hier."),
    ("W2_INV_MAX_0435", "de", 1, "C", "Wein macht offenbar milde."),
    ("W2_INV_MAX_0505", "de", 1, "C", "So funktioniert Verwaltung."),
    ("W2_INV_MAX_0530", "de", 1, "C", "und genau das ist vermutlich der Sinn."),
    # Regel 3: „kein X, das ist Y“, ohne dass jemand X behauptet hat
    ("W2_KUCH_MAX_0030", "de", 3, "B", "Hier gibt's keinen Timer, hier gibt's nur Erfahrung und Geduld."),
    ("W2_NIL_PIX_0240_2", "de", 3, "C", "Dieser Hut ist kein Kleidungsstück. Dieser Hut ist ein Hilfeschrei."),
    ("W2_THRO_PIX_0140_3", "de", 3, "C", "Das hier wird kein Gespräch. Das wird ein Krieg."),
    ("W2_DUEL_PIX_0320_3", "de", 3, "C", "Das ist kein Widerspruch. Das ist Theologie."),
    ("W2_DUEL_MAX_0340", "de", 3, "C", "kein Wunder, sondern ein Zauberstein mit drei Prozent"),
    ("W2_WERK_MAX_0135", "de", 3, "C", "Er hat keinen Papierkorb, er hat Schichten."),
    ("W2_SAND_MAX_0390", "de", 3, "C", "Ich hab keine hundert Jahre, ich hab eine Fähre."),
    ("W2_STAD_MAX_0300", "de", 3, "C", "kein Finale, sondern bloß dummes Rumstehen in Sandalen"),
    ("W2_HEBL_MAX_0220", "de", 3, "C", "Das war kein Sprung, das war Umfallen mit Anlauf."),
    ("W2_GRAB_MAX_0050", "de", 3, "C", "Das ist kein Grabstein, das ist Grabschotter."),
    # Regel 4: Regie- und Entwurfssprache im angezeigten Text, doppelte Vorschau
    ("W2_BUER_NAR_0420_2", "de", 4, "A", "Beamter 1 wacht kurz auf"),
    ("W2_BUER_NAR_0500", "de", 4, "A", "Beamter 2 stempelt."),
    ("W2_HINT_PIX_0010_2", "de", 4, "B", "hat jeder Raum jemanden mit einer Aufgabe"),
    ("W2_HINT_PIX_1230", "de", 4, "C", "Dann beginnt Wettkampftag 1."),
    ("W2_HINT_PIX_1320", "de", 4, "C", "wo Tag 1 begonnen hat"),
    ("W2_HINT_PIX_0232", "de", 4, "C", "Klick ihn dafür in der Tasche zweimal an."),
    ("W2_SPHX_MAX_0105", "de", 4, "C", "Ich hab das Gefühl, die hält nicht mehr lange"),
    ("W2_BUER_MAX_0620", "de", 4, "C", "Sie zappeln im Inventar"),
    ("W2_SAND_MAX_0295", "de", 4, "C", "Ein ganzer Baum in meinem Inventar."),
    ("W2_FAHR_MAX_0270", "de", 4, "C", "Kein Sanduhr-Symbol."),
    ("W2_INV_MAX_0390", "de", 4, "C", "mit Sanduhr-Symbol"),
    # Regel 5, nur Englisch: Wortstellung und Partikel aus dem Deutschen
    ("W2_WERK_MAX_0140", "en", 5, "B", "so like ancient vinegar"),
    ("W2_SPHX_MAX_0570", "en", 5, "B", "namely with running"),
    ("W2_FAHR_FAE_0280", "en", 5, "B", "Everyone off who likes sport."),
    ("W2_BUER_PIX_0360_2", "en", 5, "B", "No feathers help against that."),
    ("W2_NIL_MAX_0670", "en", 5, "C", "so paper before there was paper"),
    ("W2_WERK_MAX_0110", "en", 5, "C", "so a measuring cup"),
    ("W2_WERK_MAX_0230", "en", 5, "C", "so a steam engine"),
    ("W2_HINT_PIX_0420", "en", 5, "C", "so something that does not exist here"),
    ("W2_NIL_MAX_0220", "en", 5, "C", "He holds the hand the way"),
    ("W2_AUDI_MAX_0230", "en", 5, "C", "What actually is pharaoh's grain?"),
    ("W2_STAD_MAX_0200", "en", 5, "C", "Where do you actually eat lunch?"),
    ("W2_AGOR_MAX_0210", "en", 5, "C", "and that's actually impossible"),
    ("W2_HEBL_ARC_0310", "en", 5, "C", "Well: well done."),
    # Regel 10: Gleichförmigkeit, derselbe Bau oder dieselbe Pointe am selben Gegenstand
    ("W2_AGOR_MAX_0085", "de", 10, "A", "Die Sonnenhüte haben sich echt gelohnt."),
    ("W2_FAHR_MAX_0230", "de", 10, "B", "Zurückspulen geht auch bei Stein."),
    ("W2_STAD_MAX_0075", "de", 10, "B", "Der Turm steht kerzengerade. Noch."),
    ("W2_PARA_MAX_0058", "de", 10, "B", "Flügel an den Schuhen und trotzdem immer zu spät."),
    ("W2_THRO_PIX_0325", "de", 10, "C", "Ein goldener Napf, und er ist leer."),
    ("W2_INV_MAX_0360", "de", 10, "C", "ganz eindeutig ein Fehler"),
    ("W2_INV_MAX_0470", "de", 10, "C", "so grau wie ein Foto am Kühlschrank"),
    ("W2_INV_MAX_0480", "de", 10, "C", "Risse, Moos und ein Käfer."),
    ("W2_INV_MAX_0520", "de", 10, "C", "Jemand hatte dieselbe Idee wie ich"),
]

# Vorschläge zu Stufe A und B (deutsch, englisch). None = in dieser Sprache keine
# Änderung. Werden unten gegen Katalog, Zeichen und Länge je Blase geprüft.
VORSCHLAEGE = OrderedDict([
    ("W2_THRO_MAX_0060", (
        "Ein Pharao, der nur Bilder liest, und ein Kater, der Eintritt verlangt. Und ich hab einen Kuli und einen Kaugummi.",
        "A pharaoh who only reads pictures and a cat who charges admission. And I've got a biro and a piece of gum.")),
    ("W2_WERK_MAX_0145", (
        "Der Krug guckt sauer, und der Inhalt ist es auch. Wer von beiden angefangen hat, weiß keiner mehr.",
        "The jug looks sour, and so is what's in it. Nobody remembers which of them started it.")),
    ("W2_AGOR_MAX_0130", (
        "Ein Tourist mit Sonnenhut, Sandalen und weißen Socken. Den hab ich schon mal gesehen, bloß zweitausend Jahre später.",
        "A tourist with a sun hat, sandals and white socks. I've seen him before, just two thousand years later.")),
    ("W2_AGOR_MAX_0085", (
        "Er redet immer noch. Unter den Sonnenhüten schläft die Hälfte.",
        "He's still talking. Half of them are asleep under their sun hats.")),
    ("W2_BUER_NAR_0420_2", (
        "Rollen fliegen, Staub steigt, der Beamte an Schalter eins wacht kurz auf und schläft wieder ein.",
        None)),
    ("W2_BUER_NAR_0500", (
        "Der Beamte an Schalter zwei stempelt. Tische, Rollen, die Bank, den Mann mit dem Bart.",
        None)),
    ("W2_STOL_MAX_0055_2", (
        "Schneller als du.“ Darunter, in anderer Schrift: „Seit wann?“",
        "Faster than you.\" Underneath, in different handwriting: \"Since when?\"")),
    ("W2_HIER_MAX_0035", (
        "Ich such die Kachel mit dem Daumen hoch. Gibt's nicht. Nur eine Hand, und die will Gold.",
        "I'm looking for the thumbs-up tile. There isn't one. Just a hand, and that one wants gold.")),
    ("W2_SPHX_MAX_0045", (
        "Ich hab einen glattgestrichen. „Was hat …“ Der ist von einem schlechten Tag.",
        "I smoothed one out. \"What has …\" That one's from a bad day.")),
    ("W2_SPHX_MAX_0560", (
        "Ich kann der Sphinx die Lösung nicht einfach unter die Nase halten. Sie muss raten, sonst zählt es nicht. Und zum Vorsagen ist sie zu groß.",
        "I can't just hold the answer under the Sphinx's nose. She has to guess, otherwise it doesn't count. And she's too tall to whisper to.")),
    ("W2_WERK_MAX_0095", (
        "Beide Schalen leer, beide gleich hoch. Die Waage ist zufrieden. Ich atme lieber nicht drauf.",
        "Both pans empty, both at the same height. The scales are content. I'd better not breathe on them.")),
    ("W2_BUER_MAX_0055", (
        "Ganz unten liegt ein Antrag auf einen Antrag, und daneben einer für ein Formular, das es gar nicht gibt. Der zweite ist schon gestempelt.",
        "Right at the bottom there's an application for an application, and one for a form that doesn't exist. The second one's already stamped.")),
    ("W2_BUER_MAX_0075", (
        "Auf einer steht „Rückgängig“, und sonst ist sie leer. Die mit „Speichern“ such ich noch.",
        "One of them says \"Undo\", and otherwise it's empty. I'm still looking for the one that says \"Save\".")),
    ("W2_GRAB_MAX_0125", (
        "Auf einem steht nur „War nett“. Auf dem daneben „Ging so“.",
        "One just says \"Was nice\". The one next to it, \"So-so\".")),
    ("W2_GRAB_PIX_0200_2", (
        "Ich könnte es ihm verraten. Ich will aber sehen, wie lange er braucht.",
        "I could tell him. But I want to see how long it takes him.")),
    ("W2_INV_MAX_0510", (
        "Das Rundschreiben in Tintenfisch-Tinte. Es riecht nach Meer und Amtsstube. Wie ein Fischstäbchen mit Aktenzeichen.",
        "The circular in squid ink. It smells of sea and office. Like a fish finger with a reference number.")),
    ("W2_KUCH_MAX_0030", (
        "Zwei runde Lehmöfen, innen Feuer, außen heiß. Wann das Brot fertig ist, weiß nur die Köchin. Hier piept nichts.",
        "Two round clay ovens, fire inside, hot outside. Only the cook knows when the bread's done. Nothing beeps here.")),
    ("W2_HINT_PIX_0010_2", (
        "In diesem Land hat jeder Ort jemanden mit einer Aufgabe. Meistens eine, die er selbst nicht machen will.",
        "In this country every place has someone with a job. Usually one they do not want to do themselves.")),
    ("W2_FAHR_MAX_0230", (
        "Der Grabstein wird wieder glatter, die Risse gehen zu, das Moos verschwindet. Der Käfer zieht aus.",
        "The gravestone is getting smoother again, the cracks close, the moss disappears. The beetle moves out.")),
    ("W2_STAD_MAX_0075", (
        "Der Turm steht immer noch gerade. Berühmt wird er später, aus den falschen Gründen.",
        "The tower's still standing straight. It'll be famous later, for all the wrong reasons.")),
    ("W2_PARA_MAX_0058", (
        "Hermes. Er hat es eilig und weiß noch nicht, wohin.",
        "Hermes. He's in a hurry and doesn't know where to yet.")),
    # nur Englisch
    ("W2_WERK_MAX_0140", (
        None,
        "A big clay jug with a sour face on it. Smells like a chip shop, which means ancient vinegar.")),
    ("W2_SPHX_MAX_0570", (
        None,
        "Give the ball a push? Nope. I know how that ends. With running.")),
    ("W2_FAHR_FAE_0280", (
        None,
        "Olympia. Off you get if you like sport. I'm staying put.")),
    ("W2_BUER_PIX_0360_2", (
        None,
        "That is character. Feathers are no help against that.")),
])

# Baupläne, die über Räume hinweg wiederkehren (Schlüssellisten aus dem Lesen;
# Namen wie in hz_w4.py, damit die Welten vergleichbar bleiben).
BAUPLAENE = OrderedDict([
    ("…, und das ist [Urteil] (angehängtes Urteil, Max)", [
        "W2_WERK_MAX_0050", "W2_WERK_MAX_0095", "W2_KRON_MAX_0010", "W2_AGOR_MAX_0210", "W2_INV_MAX_0480",
        "W2_INV_MAX_0510", "W2_INV_MAX_0530"]),
    ("…, und das ist/zählt/meine ich … (andere Figuren, nicht gezählt)", [
        "W2_NIL_PIX_0060", "W2_NIL_FAE_0300", "W2_SPHX_SPH_0330", "W2_SPHX_SPH_0400", "W2_SAND_BRI_0230"]),
    ("Sogar/Selbst X … als eigener Satz", ["W2_GRAB_MAX_0260"]),
    ("… sogar X im Satz als Schlusspointe (Max)", [
        "W2_HAFS_MAX_0075", "W2_KUCH_MAX_0085", "W2_WERK_MAX_0010", "W2_AGOR_MAX_0215", "W2_INV_MAX_0460"]),
    ("kein X, das ist Y / nicht X, sondern Y (enge Form)", [
        "W2_NIL_PIX_0240_2", "W2_THRO_PIX_0140_3", "W2_DUEL_PIX_0320_3", "W2_DUEL_MAX_0340", "W2_KUCH_MAX_0030",
        "W2_WERK_MAX_0135", "W2_SAND_MAX_0390", "W2_STAD_MAX_0300", "W2_HEBL_MAX_0220", "W2_GRAB_MAX_0050"]),
    ("kein X, das ist Y als Widerrede oder Stimme einer Nebenfigur (nicht gezählt)", [
        "W2_STOL_PIX_0015_2", "W2_HIER_SCH_0200", "W2_DUEL_PIX_0300_3", "W2_KUCH_NEB_0070", "W2_SPHX_SPH_0410",
        "W2_SPHX_SPH_0420", "W2_BUER_BE2_0730", "W2_HEBL_PIX_0200", "W2_RING_CIC_0010", "W2_ABS_BRI_0220",
        "W2_ABS_LEO_0280"]),
    ("Benennung. Dreierreihe. Urteil. (Max)", [
        "W2_FAHR_MAX_0210", "W2_STOL_MAX_0010", "W2_THRO_MAX_0010", "W2_THRO_MAX_0110", "W2_THRO_MAX_0170",
        "W2_DUEL_MAX_0100", "W2_KUCH_MAX_0040", "W2_KUCH_MAX_0330", "W2_KUCH_MAX_0340", "W2_WERK_MAX_0010",
        "W2_WERK_MAX_0130", "W2_WERK_MAX_0180", "W2_BUER_MAX_0010", "W2_BUER_MAX_0040", "W2_AGOR_MAX_0020",
        "W2_AGOR_MAX_0090", "W2_AGOR_MAX_0130", "W2_STAD_MAX_0120", "W2_STAD_MAX_0300", "W2_GRAB_MAX_0100",
        "W2_FINA_MAX_0020", "W2_PARA_MAX_0050", "W2_INV_MAX_0340", "W2_INV_MAX_0480"]),
    ("Dreierreihe. Wertung. (Pixel)", [
        "W2_NIL_PIX_0040", "W2_FAHR_PIX_0220", "W2_THRO_PIX_0310", "W2_WERK_PIX_0020", "W2_KRON_PIX_0220",
        "W2_BUER_PIX_0020", "W2_AGOR_PIX_0050", "W2_STAD_PIX_0060", "W2_DISK_PIX_0110", "W2_DISK_PIX_0200",
        "W2_INV_PIX_0190", "W2_INV_PIX_0325"]),
    ("A oder B, und bei X ist das dasselbe / beides", [
        "W2_NIL_MAX_0640", "W2_NIL_PIX_0960_2", "W2_STOL_MAX_0065", "W2_WERK_MAX_0040", "W2_BUER_MAX_0050",
        "W2_BUER_BE2_0710"]),
    ("Da/Hier hat jemand … (Schlusssatz mit unbekanntem Urheber)", [
        "W2_NIL_MAX_0610", "W2_THRO_MAX_0270", "W2_THRO_MAX_0275", "W2_KUCH_MAX_0085", "W2_SPHX_MAX_0035",
        "W2_WERK_MAX_0130", "W2_BUER_MAX_0075", "W2_BUER_MAX_0430", "W2_STAD_MAX_0115", "W2_PARA_MAX_0055",
        "W2_INV_MAX_0520"]),
    ("X ist das/der Einzige (hier), das …", [
        "W2_NIL_FAE_1040", "W2_THRO_MAX_0240", "W2_KUCH_PIX_0095_2", "W2_KUCH_MAX_0350", "W2_BUER_MAX_0060",
        "W2_DISK_SPH_0260", "W2_INV_PIX_0080_2", "W2_INV_MAX_0490"]),
    ("Superlativ-Bilanz als Schlusssatz (das X-ste, zum ersten Mal, noch nie)", [
        "W2_NIL_PIX_0620", "W2_NIL_MAX_0680", "W2_FAHR_MAX_0150", "W2_FAHR_PIX_0180", "W2_KUCH_PIX_0390_2",
        "W2_SPHX_PIX_0440", "W2_KRON_PIX_0030_2", "W2_BUER_MAX_0125", "W2_BUER_MAX_0520", "W2_TAG1_MAX_0050",
        "W2_GRAB_PIX_0200_2", "W2_FINA_PIX_0090_2", "W2_RING_PIX_0200_2", "W2_RING_PIX_0290_2", "W2_INV_PIX_0080",
        "W2_PARA_RAM_0270_2"]),
    ("Superlativ, gleich nach/seit [Futter] (Pixel)", ["W2_KUCH_PIX_0390_2", "W2_RING_PIX_0200_2"]),
    ("…, und zwar [Nachtrag]", [
        "W2_NIL_PIX_0020", "W2_NIL_PIX_0225", "W2_NIL_FAE_0280", "W2_NIL_MAX_0610", "W2_NIL_PIX_1070",
        "W2_HAFS_MAX_0030", "W2_THRO_PIX_0125_2", "W2_HIER_SCH_0110", "W2_DUEL_PIX_0320_2", "W2_DUEL_MAX_0360",
        "W2_KUCH_PIX_0050_2", "W2_KUCH_PIX_0095", "W2_KUCH_MAX_0470", "W2_WERK_MAX_0115", "W2_BUER_MAX_0410",
        "W2_TRAI_PIX_0180", "W2_AGOR_MAX_0150", "W2_SAND_PIX_0220", "W2_SAND_MAX_0360", "W2_STAD_MAX_0120",
        "W2_INV_PIX_0110_2"]),
    ("Ein-Wort-Satz als Schluss (Noch. Fast. Leider. Glaub ich. Nass.)", [
        "W2_NIL_MAX_0010", "W2_HIER_MAX_0250", "W2_DUEL_RAM_0270", "W2_DUEL_NAR_0280_2", "W2_DUEL_MAX_0340",
        "W2_AUDI_RAM_0070", "W2_AUDI_RAM_0330", "W2_SPHX_MAX_0060", "W2_SPHX_MAX_0100", "W2_SPHX_MAX_0620",
        "W2_SPHX_SPH_0360", "W2_TRAI_NAR_0090", "W2_BUER_NAR_0500_2", "W2_AGOR_MAX_0160", "W2_AGOR_MAX_0270",
        "W2_SAND_MAX_0240", "W2_STAD_MAX_0070", "W2_STAD_MAX_0275", "W2_TAG1_MAX_0130", "W2_HEBL_MAX_0240",
        "W2_HEBL_NAR_0300_3", "W2_PARA_RAM_0270_2", "W2_INV_MAX_0425", "W2_INV_PIX_0485", "W2_HINT_PIX_0332",
        "W2_HINT_PIX_0530_2", "W2_HINT_PIX_0632_2"]),
    ("Vorausdeutung „Noch.“ / „Noch nicht.“", [
        "W2_DUEL_MAX_0340", "W2_SPHX_MAX_0100", "W2_STAD_MAX_0070", "W2_STAD_MAX_0075", "W2_INV_PIX_0485"]),
    ("[Handlung]? Dann [Folge]. (Fehlversuch)", [
        "W2_HIER_MAX_0300", "W2_DUEL_MAX_0360", "W2_AUDI_MAX_0340", "W2_KUCH_MAX_0460", "W2_KRON_MAX_0190",
        "W2_KRON_MAX_0210", "W2_KRON_MAX_0260", "W2_KRON_MAX_0270", "W2_BUER_MAX_0570", "W2_AGOR_MAX_0540",
        "W2_AGOR_MAX_0580", "W2_AGOR_MAX_0590", "W2_SAND_MAX_0380", "W2_SAND_MAX_0390", "W2_GRAB_MAX_0250",
        "W2_WERK_HIE_0500", "W2_PARA_HER_0070"]),
    ("Aufschrift, und darunter / dann nichts", [
        "W2_THRO_MAX_0175", "W2_SPHX_MAX_0040", "W2_SPHX_MAX_0050", "W2_BUER_MAX_0075", "W2_INV_MAX_0495"]),
    ("Endlich ein X, das …", [
        "W2_NIL_PIX_0215", "W2_FAHR_MAX_0190", "W2_THRO_PIX_0290_2", "W2_HIER_PIX_0160", "W2_AGOR_PHI_0490",
        "W2_HEBL_ARC_0190"]),
    ("Das nennt man X / Bei uns nennt man das X", [
        "W2_AUDI_PIX_0400", "W2_AUDI_RAM_0410", "W2_KUCH_PIX_0320_3", "W2_KUCH_MAX_0460", "W2_BUER_PIX_0640_2",
        "W2_AGOR_MAX_0010", "W2_STAD_MAX_0010", "W2_DISK_PIX_0290_2", "W2_INV_MAX_0380", "W2_ZURU_PIX_0080_2"]),
    ("Bei uns … (Vergleich mit zu Hause)", [
        "W2_THRO_MAX_0350", "W2_AUDI_PIX_0400", "W2_AUDI_RAM_0410", "W2_KUCH_MAX_0490", "W2_BUER_PIX_0680",
        "W2_AGOR_MAX_0010"]),
    ("X, also Y (Benennen mit Übersetzung)", [
        "W2_NIL_MAX_0670", "W2_WERK_MAX_0110", "W2_WERK_MAX_0140", "W2_WERK_ARC_0190", "W2_WERK_MAX_0230",
        "W2_HINT_PIX_0420"]),
    ("Behauptung. Also, [Berichtigung]. (Selbstkorrektur)", [
        "W2_HIER_PIX_0270_2", "W2_HIER_SCH_0280", "W2_AUDI_PIX_0250_2", "W2_SPHX_SPH_0310", "W2_WERK_MAX_0240",
        "W2_WERK_ARC_0420_3", "W2_WERK_ARC_0440", "W2_KRON_HIE_0170", "W2_TRAI_ARC_0160", "W2_SAND_MAX_0010",
        "W2_HEBL_ARC_0310", "W2_GRAB_STM_0020", "W2_GRAB_MAX_0130", "W2_PARA_CIC_0100", "W2_PARA_RAM_0180",
        "W2_PARA_RAM_0270", "W2_INV_PIX_0150_2"]),
    ("Also: / Heißt: als Schlussfolgerung mit Doppelpunkt", [
        "W2_KRON_MAX_0110_2", "W2_KRON_MAX_0160", "W2_ABS_NEB_0120"]),
    ("Pixels Ankündigung mit Doppelpunkt (Ich stelle fest: …)", [
        "W2_HAFS_PIX_0065_2", "W2_DUEL_PIX_0320", "W2_AGOR_PIX_0125_2", "W2_HINT_PIX_0720_2"]),
    ("Nehmen: Ich nehm X mit. Falls …", ["W2_THRO_MAX_0330", "W2_KUCH_MAX_0110"]),
    ("Ich hätte nicht gedacht / wusste nicht, dass das geht", ["W2_NIL_MAX_1005", "W2_AGOR_MAX_0520"]),
    ("Hermes: Flügel und (trotzdem) zu spät", ["W2_BUER_PIX_0360", "W2_PARA_MAX_0058", "W2_INV_PIX_0140"]),
    ("Zuruf: X tut etwas, du nicht", [
        "W2_ZURU_PIX_0010", "W2_ZURU_PIX_0020", "W2_ZURU_PIX_0030", "W2_ZURU_PIX_0050", "W2_ZURU_PIX_0080",
        "W2_ZURU_PIX_0090"]),
    ("Abschied: Ich habe alles gesagt", [
        "W2_ABS_STM_0030", "W2_ABS_HER_0050", "W2_ABS_NEB_0110", "W2_ABS_SPH_0140", "W2_ABS_HIE_0170",
        "W2_ABS_CIC_0200", "W2_ABS_BE1_0230", "W2_ABS_LEO_0270"]),
])

# Cluster: mehrere Signale an derselben Zeile, demselben Gegenstand oder in
# derselben Szene (Arbeitsweise der Regeldatei, Absatz = Zeile bzw. Szene).
# Der erste Eintrag ist der Raum, dem der Cluster in der Tabelle zugerechnet wird.
CLUSTER = [
    ("STOL", "Sanduhr und Tafel: drei Ansehen-Zeilen hintereinander enden auf ein Urteil",
     ["W2_STOL_MAX_0045", "W2_STOL_MAX_0050", "W2_STOL_MAX_0055_2"]),
    ("FAHR", "dreimal „Zurückspulen“ als Erklärung",
     ["W2_FAHR_MAX_0060", "W2_FAHR_MAX_0120", "W2_FAHR_MAX_0230"]),
    ("THRO", "Pharaonenteller: Max und Pixel sagen nacheinander „Napf“, beide mit „Das ist …“",
     ["W2_THRO_MAX_0320", "W2_THRO_PIX_0325"]),
    ("THRO", "zwei Zepter, keine Entscheidung: derselbe Witz von Max, von Pixel und noch einmal von Pixel",
     ["W2_THRO_MAX_0010", "W2_THRO_PIX_0125", "W2_INV_PIX_0070"]),
    ("HIER", "Bildtafel: Vergleich mit „im Grunde“, danach Erklärsatz mit „offenbar“",
     ["W2_HIER_MAX_0030", "W2_HIER_MAX_0035"]),
    ("SPHX", "Papyri und Notizblock: dreimal „… und dann nichts“",
     ["W2_SPHX_MAX_0040", "W2_SPHX_MAX_0045", "W2_SPHX_MAX_0050"]),
    ("SPHX", "Nase: zwei Vorausdeutungen nacheinander",
     ["W2_SPHX_MAX_0100", "W2_SPHX_MAX_0105"]),
    ("WERK", "dreimal „X, also Y“ beim Benennen, am Krug gleich danach der Urteilssatz",
     ["W2_WERK_MAX_0110", "W2_WERK_MAX_0140", "W2_WERK_MAX_0145", "W2_WERK_MAX_0230"]),
    ("WERK", "Waage: zweimal Gleichgewicht, zweites Mal mit angehängtem Urteil",
     ["W2_WERK_MAX_0090", "W2_WERK_MAX_0095"]),
    ("KRON", "Fehlversuche: alle sieben mit Frage vorn, vier davon „X? Dann …“",
     ["W2_KRON_MAX_0180", "W2_KRON_MAX_0190", "W2_KRON_MAX_0210", "W2_KRON_MAX_0230", "W2_KRON_MAX_0240",
      "W2_KRON_MAX_0260", "W2_KRON_MAX_0270"]),
    ("BUER", "Formularberg und Wachstafeln: drei Schlusssätze, die bilanzieren oder erklären",
     ["W2_BUER_MAX_0055", "W2_BUER_MAX_0060", "W2_BUER_MAX_0075"]),
    ("AGOR", "Sonnenhut in vier Zeilen, am Rednerpult zweimal dieselbe Pointe",
     ["W2_AGOR_MAX_0080", "W2_AGOR_MAX_0085", "W2_AGOR_MAX_0120", "W2_AGOR_MAX_0130"]),
    ("STAD", "Glockenturm: zweimal „kerzengerade. Noch.“",
     ["W2_STAD_MAX_0070", "W2_STAD_MAX_0075"]),
    ("PARA", "Hermes-Witz zum dritten Mal, diesmal von Max",
     ["W2_BUER_PIX_0360", "W2_INV_PIX_0140", "W2_PARA_MAX_0058"]),
    ("INV", "Rundschreiben und Empfehlung: drei Urteilsschlüsse",
     ["W2_INV_MAX_0505", "W2_INV_MAX_0510", "W2_INV_MAX_0530"]),
    ("INV", "Grabstein: Foto-Vergleich und Aufzählung der Fährzeilen noch einmal",
     ["W2_FAHR_MAX_0200", "W2_INV_MAX_0470", "W2_FAHR_MAX_0210", "W2_INV_MAX_0480"]),
    ("INV", "Küche und Tasche: „Fehler“ am Dattelfladen, „dieselbe Idee“ am Rundschreiben",
     ["W2_KUCH_MAX_0360", "W2_INV_MAX_0360", "W2_BUER_MAX_0430", "W2_INV_MAX_0520"]),
]


def blasen(text: str) -> list[str]:
    return [b.strip() for b in text.split("//")]


def vorschlaege_pruefen(idx: dict[str, tuple[str, str]]) -> int:
    """Eigene Vorschläge gegen Katalog, Zeichen und Länge prüfen."""
    fehler = 0
    ab = {b[0] for b in BEFUNDE if b[3] in "AB"}
    for k in ab:
        if k not in VORSCHLAEGE:
            print(f"FEHLER Vorschlag fehlt: {k}")
            fehler += 1
    for k, (de, en) in VORSCHLAEGE.items():
        if k not in idx:
            print(f"FEHLER Vorschlag: {k} fehlt in der CSV")
            fehler += 1
            continue
        if k not in ab:
            print(f"FEHLER Vorschlag ohne Befund A/B: {k}")
            fehler += 1
        for sp, text in (("de", de), ("en", en)):
            if text is None:
                continue
            if text == idx[k][0 if sp == "de" else 1]:
                print(f"FEHLER Vorschlag {k} ({sp}) gleicht dem Original")
                fehler += 1
            tr = katalog(text, sp)
            if tr:
                print(f"FEHLER Vorschlag {k} ({sp}) trifft Katalog: {tr}")
                fehler += 1
            zus = ZUSATZ_EN if sp == "en" else ZUSATZ_DE
            for name, p in zus.items():
                if name.startswith(("R5", "R2", "R8", "R9", "Füllwort", "Bauplan kein X", "Bauplan not X",
                                    "Bauplan Sogar", "Bauplan Even")) and p.search(text):
                    print(f"FEHLER Vorschlag {k} ({sp}) trifft Zählhilfe: {name}")
                    fehler += 1
            for b in blasen(text):
                if len(b) > 140:
                    print(f"HINWEIS Vorschlag {k} ({sp}) Blase {len(b)} Zeichen, mit // teilen: {b}")
                    fehler += 1
            orig = idx[k][0 if sp == "de" else 1]
            if len(text) < len(orig) - 60:
                print(f"HINWEIS Vorschlag {k} ({sp}) deutlich kürzer als das Original ({len(text)} statt {len(orig)})")
    return fehler


def katalog_pruefen(pfad: str) -> None:
    """Kopierten Katalog gegen agents.py der Pipeline vergleichen.

    Die Datei wird als Text gelesen und mit ast zerlegt, das Paket wird nicht
    importiert. Ausgewertet werden nur die Zuweisungen der fünf Katalognamen.
    """
    import ast

    quelle = Path(pfad).read_text(encoding="utf-8")
    baum = ast.parse(quelle)
    namen = ("STIFF_STARTERS", "_AI_TELLS", "AI_TELL_THRESHOLD", "STIFF_STARTERS_EN", "_AI_TELLS_EN")
    werte: dict[str, object] = {}
    raum_ns: dict[str, object] = {"re": re}
    for knoten in ast.walk(baum):
        ziel = None
        if isinstance(knoten, ast.Assign) and len(knoten.targets) == 1 and isinstance(knoten.targets[0], ast.Name):
            ziel, wert = knoten.targets[0].id, knoten.value
        elif isinstance(knoten, ast.AnnAssign) and isinstance(knoten.target, ast.Name) and knoten.value is not None:
            ziel, wert = knoten.target.id, knoten.value
        if ziel in namen and ziel not in werte:
            werte[ziel] = (knoten.lineno, wert)
    for n in namen:  # in dieser Reihenfolge, weil die Listen die Satzanfänge einsetzen
        if n not in werte:
            print(f"Katalogvergleich: {n} in {pfad} nicht gefunden")
            continue
        zeile, wert = werte[n]
        raum_ns[n] = eval(compile(ast.Expression(wert), pfad, "eval"), raum_ns)
        hier = globals()[n]
        dort = raum_ns[n]
        if n.startswith("_AI_TELLS"):
            gleich = [(p.pattern, p.flags) for p in hier] == [(p.pattern, p.flags) for p in dort]
            groesse = f"{len(dort)} Muster"
        else:
            gleich = hier == dort
            groesse = f"{len(dort)} Einträge" if isinstance(dort, tuple) else str(dort)
        print(f"Katalogvergleich {n} (agents.py Z. {zeile}, {groesse}): {'gleich' if gleich else 'ABWEICHUNG'}")


def lesebefunde(zeilen: list[tuple[str, str, str]], je_raum: "OrderedDict[str, list]") -> None:
    idx = {k: (de, en) for k, de, en in zeilen}
    fehler = 0
    gesehen = set()
    for k, sp, _r, _st, wort in BEFUNDE:
        if (k, sp) in gesehen:
            print(f"FEHLER Befund doppelt: {k} ({sp})")
            fehler += 1
        gesehen.add((k, sp))
        if k not in idx or wort not in idx[k][0 if sp == "de" else 1]:
            print(f"FEHLER Befund: {k} ({sp}) Wortlaut nicht gefunden: {wort}")
            fehler += 1
    for name, keys in BAUPLAENE.items():
        if len(keys) != len(set(keys)):
            print(f"FEHLER Bauplan {name}: Schlüssel doppelt")
            fehler += 1
        for k in keys:
            if k not in idx:
                print(f"FEHLER Bauplan {name}: {k} fehlt")
                fehler += 1
    for r, name, keys in CLUSTER:
        for k in keys:
            if k not in idx:
                print(f"FEHLER Cluster {name}: {k} fehlt")
                fehler += 1
    fehler += vorschlaege_pruefen(idx)
    print()
    print(f"Lesebefunde: {len(BEFUNDE)} Zeilen, Vorschläge: {len(VORSCHLAEGE)}, Prüffehler: {fehler}")
    print("Regel | A | B | C | gesamt | de | en")
    for regel in sorted({b[2] for b in BEFUNDE}):
        bs = [b for b in BEFUNDE if b[2] == regel]
        z = Counter(b[3] for b in bs)
        sp = Counter(b[1] for b in bs)
        print(f"{regel} | {z['A']} | {z['B']} | {z['C']} | {len(bs)} | {sp['de']} | {sp['en']}")
    z = Counter(b[3] for b in BEFUNDE)
    print(f"alle | {z['A']} | {z['B']} | {z['C']} | {len(BEFUNDE)}")
    print()
    print("Neuaufnahme (alles außer NAR ist vertont):")
    for st in "AB":
        bs = [b for b in BEFUNDE if b[3] == st]
        vert = [b for b in bs if figur(b[0]) != "NAR"]
        beide = [b for b in vert if b[1] == "de" and VORSCHLAEGE.get(b[0], (None, None))[1] is not None]
        nur_de = [b for b in vert if b[1] == "de" and VORSCHLAEGE.get(b[0], (None, None))[1] is None]
        nur_en = [b for b in vert if b[1] == "en"]
        print(f"  Stufe {st}: {len(bs)} Zeilen, davon vertont {len(vert)} "
              f"(de und en {len(beide)}, nur de {len(nur_de)}, nur en {len(nur_en)}), unvertont {len(bs) - len(vert)}")
        print(f"    je Figur: {dict(Counter(figur(b[0]) for b in bs))}")
    print()
    print("Raum | Zeilen | stark (Regel 1-4) A+B | stark vermerkt C | Regel 10 (A+B/C) | Regel 5 en (B/C) | Cluster")
    summe = Counter()
    for r, zs in je_raum.items():
        hier = [b for b in BEFUNDE if raum(b[0]) == r]
        ab = sum(1 for b in hier if b[2] <= 4 and b[3] in "AB")
        c = sum(1 for b in hier if b[2] <= 4 and b[3] == "C")
        r10ab = sum(1 for b in hier if b[2] == 10 and b[3] in "AB")
        r10c = sum(1 for b in hier if b[2] == 10 and b[3] == "C")
        r5b = sum(1 for b in hier if b[2] == 5 and b[3] == "B")
        r5c = sum(1 for b in hier if b[2] == 5 and b[3] == "C")
        cl = sum(1 for c_ in CLUSTER if c_[0] == r)
        summe.update(ab=ab, c=c, r10ab=r10ab, r10c=r10c, r5b=r5b, r5c=r5c, cl=cl)
        print(f"{r} | {len(zs)} | {ab} | {c} | {r10ab}/{r10c} | {r5b}/{r5c} | {cl}")
    print(f"gesamt | {len(zeilen)} | {summe['ab']} | {summe['c']} | {summe['r10ab']}/{summe['r10c']} | "
          f"{summe['r5b']}/{summe['r5c']} | {summe['cl']}")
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
    max_r1 = [b for b in BEFUNDE if b[2] == 1 and figur(b[0]) == "MAX"]
    print(f"  Max-Zeilen gesamt: {len(max_alle)}; davon in mindestens einem Bauplan oder Befund: {len(max_bau)} "
          f"({100 * len(max_bau) / len(max_alle):.1f} %); mit Regel-1-Befund: {len(max_r1)} "
          f"({100 * len(max_r1) / len(max_alle):.1f} %)")
    r1 = [b for b in BEFUNDE if b[2] == 1]
    print(f"  Regel 1 je Figur: {dict(Counter(figur(b[0]) for b in r1))}; je Raum: {dict(Counter(raum(b[0]) for b in r1))}")
    je_fig = Counter(figur(k) for k, _, _ in zeilen)
    print("  Zeilen je Figur: " + ", ".join(f"{f} {n}" for f, n in je_fig.most_common()))
    for wort in ("und zwar", "trotzdem", "sogar"):
        p = re.compile(r"\b" + wort + r"\b", re.IGNORECASE)
        je = Counter(figur(k) for k, de, _ in zeilen if p.search(de))
        print(f"  „{wort}“ je Figur: {sum(je.values())} ({', '.join(f'{f} {n}' for f, n in je.most_common())})")
    de_auf = sum(de.count("„") for _, de, _ in zeilen)
    de_zu = sum(de.count("“") for _, de, _ in zeilen)
    en_g = sum(en.count('"') for _, _, en in zeilen)
    print(f"  Anführungszeichen: de „ {de_auf}, “ {de_zu}; en gerade {en_g} (Paare {en_g // 2}, Rest {en_g % 2})")


def anhang(zeilen: list[tuple[str, str, str]]) -> None:
    """Wortlaut aller vermerkten Zeilen und Bauplan-Zeilen als Markdown (für die Notiz)."""
    idx = {k: (de, en) for k, de, en in zeilen}

    def zelle(text: str) -> str:
        return text.replace("|", "\\|")

    print("### Stufe C: vermerkt, bleibt (Wortlaut der ganzen Zeile)")
    print()
    print("| Schlüssel | Regel | Sprache | Wortlaut |")
    print("| --- | --- | --- | --- |")
    for k, sp, regel, st, _wort in BEFUNDE:
        if st == "C":
            print(f"| `{k}` | {regel} | {sp} | {zelle(idx[k][0 if sp == 'de' else 1])} |")
    print()
    print("### Baupläne: alle Schlüssel mit Wortlaut")
    for name, keys in BAUPLAENE.items():
        print()
        print(f"**{name}** ({len(keys)})")
        print()
        for k in keys:
            print(f"- `{k}`: {idx[k][0]}")
    print()
    print("### Cluster: alle Schlüssel mit Wortlaut")
    for r, name, keys in CLUSTER:
        print()
        print(f"**{r}: {name}** ({len(keys)})")
        print()
        for k in keys:
            print(f"- `{k}`: {idx[k][0]}")


def zeilen_lesen() -> list[tuple[str, str, str]]:
    with CSV.open(encoding="utf-8", newline="") as f:
        return [(r["keys"], r["de"], r["en"]) for r in csv.DictReader(f) if r["keys"].startswith("W2_")]


def raum(schluessel: str) -> str:
    return schluessel.split("_")[1]


def figur(schluessel: str) -> str:
    return schluessel.split("_")[2]


def basis(schluessel: str) -> str:
    """Schlüssel ohne Blasen-Suffix (W2_NIL_PIX_0040_2 -> W2_NIL_PIX_0040)."""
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
    ap.add_argument("--anhang", action="store_true", help="Wortlaut der Stufe C, der Baupläne und Cluster als Markdown")
    ap.add_argument("--katalog-pruefen", metavar="AGENTS_PY",
                    help="kopierten Katalog gegen agents.py der RAG-Pipeline vergleichen (nur Text, kein Import)")
    a = ap.parse_args()

    if a.katalog_pruefen:
        katalog_pruefen(a.katalog_pruefen)
        return

    zeilen = zeilen_lesen()
    je_raum: OrderedDict[str, list[tuple[str, str, str]]] = OrderedDict()
    for z in zeilen:
        je_raum.setdefault(raum(z[0]), []).append(z)

    if a.anhang:
        anhang(zeilen)
        return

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

    print(f"W2-Zeilen gesamt: {len(zeilen)}; Räume: {len(je_raum)}")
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


if __name__ == "__main__":
    main()
