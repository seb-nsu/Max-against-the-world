#!/usr/bin/env python3
"""Humanizer-Prüfung Welt 3 (Review 2026-12-23, Notiz hz-w3.md).

Liest alle Zeilen mit Schlüssel W3_ aus game/lokalisierung/texte.csv und

1. schreibt sie je Raum in eine Textdatei (zum vollständigen Lesen),
2. lässt den Musterkatalog des Humanizers aus RAG-Pipeline 2.0 darüber laufen
   (ragpipe/profiles/academic/agents.py: STIFF_STARTERS, _AI_TELLS,
   STIFF_STARTERS_EN, _AI_TELLS_EN, AI_TELL_THRESHOLD; hier kopiert wie in
   hz_w4.py, das Paket wird nicht importiert),
3. zählt Zeichen aus Regel 8 und 9 (Gedankenstriche, Anführungszeichen) und
   einige Baupläne, die beim Lesen aufgefallen sind (nur als Zählhilfe),
4. prüft Schlüssel und Wortlaut aller Lesebefunde, Baupläne, Cluster und des
   Abgleichs mit dem Review vom 21.11. gegen die CSV,
5. prüft die eigenen Vorschläge gegen Katalog, Bauformen und Blasenlänge.
6. prüft, dass jedes englische Füllwort eine deutsche Entsprechung hat (EN_FUELL),
   und zählt über die Regie-Spalte in docs/skript/welt-3.md, wie viele Zeilen
   mit Vorschlag Zweitblick-Zeilen sind.

Aufruf:
    python3 docs/review/2026-12-23/werkzeuge/hz_w3.py                 # Zählung
    python3 docs/review/2026-12-23/werkzeuge/hz_w3.py --lesen /tmp/hz-w3
    python3 docs/review/2026-12-23/werkzeuge/hz_w3.py --ids           # Treffer mit Schlüssel
    python3 docs/review/2026-12-23/werkzeuge/hz_w3.py --suche de 'sogar'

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
    ("Bauplan kein X, das ist Y (Suchhilfe)", re.compile(
        r"\b(?:kein\w*|nicht|nichts|nie) [^.!?]{1,45}[,.] (?:[Dd]as ist|[Dd]as sind|[Ii]ch bin|[Ss]ie (?:ist|sind|brauchen)"
        r"|[Ee]r (?:ist|wartet)|[Hh]ier (?:wird|ist)|[Mm]an |„\w+“ ist|\w+ sind )")),
    ("Bauplan sogar/selbst (auch im Satz)", re.compile(r"\b[Ss]ogar\b|\b[Ss]elbst (?:er|das|Herr)\b|, selbst ")),
    ("Bauplan Nicht mal am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))Nicht (?:ein)?mal\b")),
    ("Bauplan Sentenz Wer …", re.compile(r"(?:^|(?<=[.!?]\s))Wer [^.!?]{3,80},")),
    ("Bauplan Superlativ-Bilanz (enge Suche)", re.compile(r"\b(?:zum ersten Mal|das erste Mal|noch nie|die ich je|den ich je|das ich je|was ich je|meines Lebens|deinem ganzen Leben)\b", re.IGNORECASE)),
    ("Bauplan wenigstens/zumindest/immerhin", re.compile(r"\b(?:[Ww]enigstens|[Zz]umindest|[Ii]mmerhin)\b")),
    ("Bauplan Endlich", re.compile(r"\b[Ee]ndlich\b")),
    ("Bauplan Zahl als Nachklapp (Zweimal. / Dreimal.)", re.compile(r"(?:(?<=[.!?]\s)|^)(?:Zweimal|Dreimal)\b|[Dd]reimal unterstrichen")),
    ("Bauplan unbekannter Urheber (Satzanfang)", re.compile(r"(?:(?<=[.!?]\s)|^)(?:Jemand|Irgendwer|Irgendjemand|Wer (?:das|so was|die|immer|hier)|Das hat jemand|Man hat)\b")),
    ("Bauplan Oder … als eigener Satz / entweder", re.compile(r"(?<=[.!?…]\s)Oder\b|[Ee]ntweder")),
    ("Bauplan als hätte / als wäre / als würde", re.compile(r"[Aa]ls (?:hätte|hätten|wäre|wär|wärst|würde|könnte|ginge|dürfte|wüsste|wüsstest|warte)")),
    ("Bauplan Doppelpunkt-Enthüllung (weit)", re.compile(r"(?:^|(?<=[.!?]\s))(?:Das|Der|Die|Mein|Meine) \w+:")),
    ("Bauplan Das erklärt / Das heißt", re.compile(r"(?:^|(?<=[.!?]\s))Das (?:erklärt|heißt|bedeutet|wäre dann|ist dann)\b")),
    ("Wort offenbar", re.compile(r"\boffenbar\b")),
    ("Wort trotzdem", re.compile(r"\b[Tt]rotzdem\b")),
    ("Wort Ehrlich gesagt / ehrlich sagen", re.compile(r"[Ee]hrlich (?:gesagt|sagen)")),
    ("Refrain Zu deinem Besten / zu Ihrem Schutz", re.compile(r"[Zz]u (?:deinem|meinem) Besten|[Zz]u (?:Ihrem|seinem) Schutz")),
    ("Refrain Meintest du: / Durchgefallen. / Abgelehnt.", re.compile(r"Meintest du|Durchgefallen|Abgelehnt")),
])
ZUSATZ_EN = OrderedDict([
    ("R5 KI-Wort (Regeltext)", re.compile(r"\b(?:crucial|pivotal|delve\w*|landscape|underscore\w*|foster\w*|considerable|substantial|significant)\b", re.IGNORECASE)),
    ("R2 Floskel (Regeltext)", re.compile(r"\b(?:in reality|pays off|stands or falls|lays the foundation|holds up)\b", re.IGNORECASE)),
    ("R8 Gedankenstrich", re.compile(r"[—–]")),
    ("R9 typografische Anführungszeichen (uneinheitlich?)", re.compile(r"[“”„]")),
    ("Füllwort honestly/frankly/to be honest", re.compile(r"\b(?:honestly|frankly|to be honest)\b", re.IGNORECASE)),
    ("Füllwort actually/basically/literally/in fact/simply", re.compile(r"\b(?:actually|basically|literally|to be fair|in fact|simply)\b", re.IGNORECASE)),
    ("Bauplan not X, it's Y (Suchhilfe)", re.compile(r"\b(?:is|are|was|isn't|aren't|wasn't)(?: not|n't)? (?:a |an |the )?[^.!?]{1,40}[,.] (?:That's|It's|That is|It is|They're|They are) ")),
    ("Bauplan even (auch im Satz)", re.compile(r"\b[Ee]ven (?:the|a|an|my|his|her|their|its|it|me|this|that|Mr|down|\")")),
    ("Bauplan Even … am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))Even (?:the|a|an|my|his|her|their|its|it)\b")),
    ("Bauplan Not even am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))Not even\b")),
    ("Bauplan At least am Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))At least\b")),
    ("Bauplan at least (überall)", re.compile(r"\b[Aa]t least\b")),
    ("Bauplan Whoever …", re.compile(r"(?:^|(?<=[.!?]\s))Whoever\b")),
    ("Bauplan Superlativ-Bilanz (enge Suche)", re.compile(r"\b(?:for the first time|the first time|I've ever|I have ever|never (?:seen|heard|met|stood|ripped|answered|been)|of my life|in your entire life)\b", re.IGNORECASE)),
    ("Bauplan That explains / That means", re.compile(r"(?:^|(?<=[.!?]\s))That (?:explains|means|would be|makes)\b")),
])

# --------------------------------------------------------------------------
# Lesebefunde (Ergebnis des vollständigen Lesens, hier nur zum Zählen und
# damit Schlüssel und Wortlaut gegen die CSV geprüft werden).
# Felder: Schlüssel, Sprache, Regel der RAG-Pipeline, Stufe, Wortlaut-Ausschnitt.
# Stufe A = ändern empfohlen, B = bei ohnehin fälliger Aufnahme, C = vermerkt, lassen.
# Jeder deutsche Befund steht im Englischen an derselben Stelle (siehe BEFUNDE_EN).
# --------------------------------------------------------------------------
BEFUNDE = [
    # Regel 1: Schlusssatz erklärt den Gag oder sagt, wie man ihn aufnehmen soll
    ("W3_KUCH_MAX_0715", "de", 1, "A", "Selbst er hat es hier gemütlich."),
    ("W3_BAS_MAX_0585", "de", 1, "A", "Hier hat sogar der Regen keine Eile."),
    ("W3_KAM2_MAX_0145", "de", 1, "A", "Einmal reicht bei Kuchen offenbar nicht."),
    ("W3_BAS_MAX_0555", "de", 1, "B", "Er hängt an ihnen."),
    ("W3_KUCH_MAX_0645", "de", 1, "B", "Ehrliche Nachrichten."),
    ("W3_APO_MAX_0255", "de", 1, "B", "Diese Gasse hat ein Problem."),
    ("W3_TERM_MAX_0350_2", "de", 1, "B", "Die Simulation übersetzt wirklich alles, sogar Bürokratie."),
    ("W3_SIM_MAX_0320", "de", 1, "B", "Weil hier niemand ist."),
    ("W3_SOFA_NAR_0480_2", "de", 1, "B", "Alles ist ein bisschen zu gemütlich."),
    ("W3_EING_MAX_0377", "de", 1, "B", "Sehr hilfreich."),
    ("W3_BAS_MAX_0900", "de", 1, "B", "Das ergibt sogar Sinn."),
    ("W3_STR_MAX_0105", "de", 1, "C", "In dieser Stadt gilt das wahrscheinlich schon als Luxus."),
    ("W3_STR_MAX_0185", "de", 1, "C", "Der Mann hat ein System."),
    ("W3_STR_MAX_0320", "de", 1, "C", "Ich ahne ein Muster."),
    ("W3_STR_PIX_1100", "de", 1, "C", "Das ist die Zukunft, und sie ist eine Enttäuschung."),
    ("W3_APO_MAX_0290", "de", 1, "C", "Das kann nicht jeder."),
    ("W3_APO_MAX_0410", "de", 1, "C", "Eine echte Wahl."),
    ("W3_SIM_MAX_0328", "de", 1, "C", "Wenigstens ist die Simulation konsequent."),
    ("W3_KUCH_MAX_0560", "de", 1, "C", "Gute Anleitung."),
    ("W3_KUCH_MAX_0590", "de", 1, "C", "Hier hat die Simulation echt gespart."),
    ("W3_KUCH_MAX_0605", "de", 1, "C", "Er hat sich wohl in der Zeit vertan."),
    ("W3_TURM_MAX_0480", "de", 1, "C", "Deckert hat recht behalten."),
    ("W3_TERM_MAX_0035", "de", 1, "C", "Das ist schlimmer."),
    ("W3_TERM_MAX_0355", "de", 1, "C", "Echter wird die echte Welt nicht."),
    ("W3_BAS_MAX_0660", "de", 1, "C", "Kalle hat Prioritäten."),
    ("W3_BAS_MAX_0730", "de", 1, "C", "In diesem Wrack ist das fast schon verdächtig."),
    ("W3_BAS_MAX_0735", "de", 1, "C", "Das ist das Beruhigendste in der ganzen Basis."),
    ("W3_BAS_MAX_0775", "de", 1, "C", "Die Piloten waren vorsichtige Leute."),
    ("W3_EING_MAX_0485", "de", 1, "C", "Ziemlich enttäuschend für so viel Warnung."),
    ("W3_KAM1_MAX_0340", "de", 1, "C", "Bernd hat Prinzipien."),
    ("W3_KAM1_MAX_0360", "de", 1, "C", "Wenigstens ist er ehrlich."),
    ("W3_KAM2_MAX_0100", "de", 1, "C", "Das ist der ungefährlichste Spezialeffekt meines Lebens."),
    ("W3_KAM3_MAX_0085", "de", 1, "C", "Das war ein Fehler."),
    ("W3_INV_MAX_0050", "de", 1, "C", "Bester Backofen der Welt."),
    # Regel 3: „kein X, das ist Y“, ohne dass jemand X behauptet hat
    ("W3_NUD_VIE_0270", "de", 3, "C", "Ich bin kein Taschenrechner, ich bin Koch."),
    ("W3_NUD_VIE_0290", "de", 3, "C", "Hier wird nicht gerechnet. Hier wird gegessen."),
    ("W3_TEST_PIX_0400", "de", 3, "C", "Sie brauchen keinen neuen Verdächtigen, Sie brauchen ein neues Heft."),
    ("W3_APO_AUT_0100", "de", 3, "C", "Ich bin eine Linse, kein Ohr."),
    ("W3_SIM_PIX_0250", "de", 3, "C", "Das ist kein Déjà-vu mehr"),
    ("W3_TUER_MAX_0400", "de", 3, "C", "Da tauscht sich nichts, das ist bloß Umräumen."),
    ("W3_PIEP_KAL_0040", "de", 3, "C", "Das ist kein Kaffee. Das ist Kalle-Kaffee."),
    ("W3_EING_MAX_0550", "de", 3, "C", "Er hat keinen Hund, er hat einen Mopp"),
    ("W3_KAM1_MAX_0590", "de", 3, "C", "Er hat keinen Mund. Er hat einen Aufkleber."),
    ("W3_KERN_MUT_0260", "de", 3, "C", "Einen Widerspruch sehe ich nicht. Ich sehe Ernährung."),
    # Regel 10: derselbe Bau oder dieselbe Pointe am selben Gegenstand
    ("W3_TURM_MAX_0305", "de", 10, "A", "Man hat ihr also wenigstens ein bisschen Stil gegönnt."),
    ("W3_EING_MAX_0515", "de", 10, "A", "Er hat sogar im Gehen noch gewischt."),
    ("W3_TURM_MAX_0285", "de", 10, "B", "Endlich mal jemand in diesem Turm, der zuhört."),
    ("W3_KUCH_MAX_0755", "de", 10, "B", "Ich glaub, das ist gar nicht für mich geschrieben."),
]

# Englischer Wortlaut an den Stellen der Stufen A und B (für Abschnitt 3c:
# die Übersetzung trägt das Muster an derselben Stelle).
BEFUNDE_EN = [
    ("W3_KUCH_MAX_0715", "Even it is comfortable here."),
    ("W3_BAS_MAX_0585", "Here even the rain is in no hurry."),
    ("W3_KAM2_MAX_0145", "Apparently once isn't enough with cake."),
    ("W3_BAS_MAX_0555", "He's attached to them."),
    ("W3_KUCH_MAX_0645", "Honest news."),
    ("W3_APO_MAX_0255", "This alley has a problem."),
    ("W3_TERM_MAX_0350_2", "The simulation really translates everything, even bureaucracy."),
    ("W3_SIM_MAX_0320", "Because nobody's here."),
    ("W3_SOFA_NAR_0480_2", "Everything is a little too cosy."),
    ("W3_EING_MAX_0377", "Very helpful."),
    ("W3_BAS_MAX_0900", "That even makes sense."),
    ("W3_TURM_MAX_0305", "So at least they gave it a bit of style."),
    ("W3_EING_MAX_0515", "He was still mopping on his way out."),
    ("W3_TURM_MAX_0285", "Finally someone in this tower who listens."),
    ("W3_KUCH_MAX_0755", "I don't think it was written for me at all."),
]

# Vorschläge zu den Stufen A und B. „//“ ist eine Blasengrenze.
# Felder: Schlüssel, deutsch, englisch. Bei Blasen-Schlüsseln (_2) nur die Blase.
VORSCHLAEGE = [
    ("W3_KUCH_MAX_0715",
     "Auf der Fensterbank steht ein Kaktus mit Häkelmütze. Bei der Anprobe hätte ich gern zugesehen. Aus sicherer Entfernung.",
     "On the windowsill there's a cactus in a crocheted hat. I'd have liked to watch the fitting. From a safe distance."),
    ("W3_BAS_MAX_0585",
     "Ein Tropfen läuft am Glas runter. Er braucht ewig. Ich feuer ihn an. Mehr Sport mach ich heute nicht.",
     "A drop runs down the glass. It takes forever. I'm cheering it on. That's all the sport I'm doing today."),
    ("W3_KAM2_MAX_0145",
     "Unter dem Satz ist noch ein kleiner Kuchen gemalt. Durchgestrichen. Zweimal. Jetzt hab ich Hunger.",
     "Under the sentence there's a little drawing of a cake. Crossed out. Twice. Now I'm hungry."),
    ("W3_TURM_MAX_0305",
     "„Kopie“ steht auf der Tasse, in Serifenschrift. Abgeschrieben, aber in schön. So geb ich Hausaufgaben ab.",
     "\"Copy\" it says on the cup, in a serif font. Copied, but nicely. That's how I hand in homework."),
    ("W3_EING_MAX_0515",
     "Am Boden ist noch der letzte Kreis vom Wischen zu sehen. Perfekt rund. Ich geh außen rum. Frisch ist frisch.",
     "You can still see the last circle of mopping on the floor. Perfectly round. I walk round it. Fresh is fresh."),
    ("W3_BAS_MAX_0555",
     "Auf der Tastatur sind Pfotenabdrücke. Kalle hat sie nicht weggewischt. Er tippt drum herum.",
     "There are paw prints on the keyboard. Kalle hasn't wiped them off. He types around them."),
    ("W3_KUCH_MAX_0645",
     "Der Nachrichtensprecher sagt: „Nichts Neues.“ Dann Wetter: „Wie gestern.“ Dann Sport: „Unentschieden.“",
     "The newsreader says: \"Nothing new.\" Then the weather: \"Same as yesterday.\" Then sport: \"A draw.\""),
    ("W3_APO_MAX_0255",
     "Eine Kiste ist offen, und da drin ist noch eine Kiste. Die zweite mach ich nicht auf. Ich kenn Lootboxen.",
     "One box is open, and inside it there's another box. I'm not opening the second one. I know loot boxes."),
    ("W3_TERM_MAX_0350_2",
     "Die Klammer zwickt. Das hat die Datei nie gemacht.",
     "The clip pinches. The data file never did that."),
    ("W3_SIM_MAX_0320",
     "Hat noch jemand das Gefühl, dass die Sonne hier nicht wandert? Nein. Niemand. Die Katze hätte ruhig was sagen können.",
     "Does anyone else feel like the sun doesn't move here? No. Nobody. The cat might have said something."),
    ("W3_SOFA_NAR_0480_2",
     "Der Fernseher zeigt eine Tierdoku ohne Ton. Die Fernbedienung liegt da, wo man sie sucht.",
     "The TV is showing a wildlife documentary with no sound. The remote is lying right where you'd look for it."),
    ("W3_EING_MAX_0377",
     "Ein Anschluss, so groß wie ein Kühlschrank. Jede Buchse hat ein Etikett, und auf allen steht: „Labor“. Ich nehm die mit „Labor“.",
     "A port the size of a fridge. Every socket has a label, and every label says \"Lab\". I'll take the one marked \"Lab\"."),
    ("W3_BAS_MAX_0900",
     "Drüben war das eine Rezeptkarte in Schreibschrift, hier ist es ein Glückskeks mit Zettel. Das Rezept hat sich unterwegs selbst gebacken.",
     "Over there it was a recipe card in joined-up writing, here it's a fortune cookie with a slip of paper. // On the way over, the recipe baked itself."),
    ("W3_TURM_MAX_0285",
     "Blubb. Er hat mich bemerkt. Ich sag „Blubb“ zurück und hoffe, das heißt nichts Unhöfliches.",
     "Glug. It noticed me. I say \"glug\" back and hope that doesn't mean anything rude."),
    ("W3_KUCH_MAX_0755",
     "Ich halte die Karte schräg ins Licht. Das Wort bleibt winzig. Mit zwei Fingern aufziehen geht auf Papier nicht. Hab ich probiert.",
     "I tilt the card into the light. The word stays tiny. Pinch-to-zoom doesn't work on paper. I tried."),
]

# Baupläne, die über Räume hinweg wiederkehren (Schlüssellisten aus dem Lesen;
# die Zählhilfen oben dienten nur dazu, nichts zu übersehen).
BAUPLAENE = OrderedDict([
    ("Erklär- oder Urteilssatz am Schluss, Stufe C",
     [b[0] for b in BEFUNDE if b[2] == 1 and b[3] == "C"]),
    ("sogar/selbst als Schlusssatz oder Nachklapp (Max)", [
        "W3_STR_MAX_0255", "W3_SIM_MAX_0170", "W3_KUCH_MAX_0715", "W3_TURM_MAX_0440", "W3_TERM_MAX_0350_2",
        "W3_BAS_MAX_0585", "W3_BAS_MAX_0900", "W3_BAS_MAX_0920", "W3_EING_MAX_0515", "W3_ENDE_MAX_0120"]),
    ("sogar im Satz, trägt die Beobachtung (Max)", [
        "W3_TUER_MAX_0260", "W3_KUCH_MAX_0730", "W3_PIEP_MAX_0225"]),
    ("wenigstens/zumindest als Trost am Schluss", [
        "W3_SIM_MAX_0328", "W3_TURM_MAX_0300", "W3_TURM_MAX_0305", "W3_TURM_MAX_0530_2", "W3_TURM_SCH_0560",
        "W3_BAS_MAX_0950", "W3_BAS_PIX_0970", "W3_KAM1_MAX_0360", "W3_KAM3_MAX_0250"]),
    ("Endlich … als Schlusssatz", [
        "W3_STR_PIX_0090_2", "W3_NUD_VIE_0310", "W3_APO_PIX_1010", "W3_TURM_MAX_0285", "W3_TURM_MAX_0580",
        "W3_BAS_PIX_0170", "W3_EING_PIX_1010", "W3_KAM3_TUR_0170"]),
    ("Zahl als Nachklapp (Zweimal. / Dreimal.)", [
        "W3_APO_PIX_0265", "W3_SIM_MAX_0170", "W3_KUCH_MAX_0550", "W3_KUCH_MAX_0705", "W3_BAS_KAL_0420",
        "W3_BAS_PIX_0830", "W3_BAS_PIX_1330", "W3_KAM2_MAX_0140", "W3_KAM2_MAX_0145", "W3_ABS_KAL_0110"]),
    ("davon: unterstrichen oder durchgestrichen mit Zahl", [
        "W3_KUCH_MAX_0550", "W3_KUCH_MAX_0705", "W3_BAS_PIX_0830", "W3_KAM2_MAX_0140", "W3_KAM2_MAX_0145"]),
    ("unbekannter Urheber (Jemand / Irgendwer / Wer das gebaut hat …)", [
        "W3_STR_MAX_0130", "W3_STR_MAX_0360", "W3_SIM_MAX_0110", "W3_SIM_MAX_0120", "W3_TURM_MAX_0260",
        "W3_TURM_MAX_0305", "W3_BAS_MAX_0515", "W3_BAS_PIX_0640", "W3_BAS_PIX_1070", "W3_KAM1_MAX_0410",
        "W3_KAM1_MAX_0415", "W3_KAM2_MAX_0050", "W3_KAM2_MAX_0140", "W3_KAM3_MAX_0055", "W3_KAM3_MAX_0330",
        "W3_KAM3_MAX_0345", "W3_SIM_MAX_0030", "W3_TURM_MAX_0600"]),
    ("davon: Jemand / Irgendwer war (vor mir) hier", [
        "W3_STR_MAX_0130", "W3_KAM1_MAX_0415", "W3_KAM2_MAX_0140"]),
    ("X ist das/der Einzige (hier), das …", [
        "W3_KUCH_ORA_0430_2", "W3_TURM_MAX_0280", "W3_TERM_MAX_0360", "W3_TERM_PIX_0220_2", "W3_BAS_PIX_0650_2",
        "W3_KAM2_MAX_0080"]),
    ("A. Oder B. / entweder … oder", [
        "W3_STR_MAX_0070", "W3_STR_MAX_0155", "W3_STR_MAX_0260", "W3_STR_PIX_1080", "W3_NUD_MOR_0350",
        "W3_APO_PIX_0280", "W3_SIM_MAX_0300", "W3_TUER_MAX_0310", "W3_BAS_MAX_0580", "W3_BAS_MAX_0695",
        "W3_KAM3_MUT_0310", "W3_ABS_MOR_0020"]),
    ("… ist dasselbe / Beides … als Urteil", [
        "W3_NUD_MOR_0350", "W3_APO_MAX_0010", "W3_KUCH_ORA_0220", "W3_KUCH_ORA_0780", "W3_SUPP_MAX_0200",
        "W3_KAM3_MUT_0010", "W3_HINT_PIX_1210"]),
    ("Superlativ-Bilanz, enge Form (zum ersten Mal, noch nie, das X-ste meines Lebens)", [
        "W3_STR_MAX_0065", "W3_NUD_PIX_0340_2", "W3_TEST_PIX_0030", "W3_SIM_MAX_0050", "W3_SIM_MAX_0140",
        "W3_TURM_MAX_0610", "W3_BAS_MAX_0560", "W3_EING_HAU_0200", "W3_EING_HAU_0250", "W3_KAM2_MAX_0055",
        "W3_KAM2_MAX_0100", "W3_KERN_MAX_0450_2", "W3_INV_MAX_0015"]),
    ("Superlativ im weiteren Sinn (das Sauberste, der Erste, Schlimmeres …)", [
        "W3_STR_MAX_0305", "W3_STR_PIX_1010_2", "W3_KUCH_MAX_0710", "W3_TURM_PIX_0920", "W3_TERM_MAX_0020",
        "W3_TERM_PIX_0240", "W3_TERM_PIX_0250_2", "W3_BAS_MAX_0735", "W3_BAS_PIX_1170", "W3_EING_MAX_0420",
        "W3_EING_PIX_0430_2", "W3_EING_MAX_0440", "W3_KAM1_PIX_0365_2", "W3_KAM3_MUT_0260", "W3_KAM3_MAX_0320",
        "W3_INV_MAX_0050"]),
    ("Zuschreibung als Schluss (X hat Prinzipien / ein System / Prioritäten / Regeln)", [
        "W3_STR_MAX_0185", "W3_STR_PIX_0135_2", "W3_NUD_PIX_0060", "W3_APO_MAX_0255", "W3_BAS_MAX_0660",
        "W3_PIEP_PIX_0260", "W3_KAM1_MAX_0340"]),
    ("Benennung. Reihe. Urteil oder Vergleich. (Max)", [
        "W3_STR_MAX_0350", "W3_TURM_MAX_0440", "W3_BAS_MAX_0920", "W3_BAS_MAX_0930", "W3_PIEP_MAX_0230",
        "W3_KAM1_MAX_0330", "W3_KAM2_MAX_0050", "W3_KERN_MAX_0020", "W3_KERN_MAX_0410", "W3_KERN_MAX_0500",
        "W3_KERN_MAX_0540", "W3_APO_MAX_0290", "W3_KAM1_MAX_0070"]),
    ("kein X, das ist Y (enge Form, niemand hat X behauptet)",
     [b[0] for b in BEFUNDE if b[2] == 3]),
    ("kein X, das ist Y als Widerrede (nicht gewertet)", [
        "W3_ANK_PIX_0090", "W3_NUD_VIE_0330", "W3_NUD_PIX_0570", "W3_TEST_DEC_0390", "W3_APO_AUT_0060",
        "W3_APO_AUT_0080", "W3_APO_AUT_0120", "W3_APO_AUT_0150", "W3_APO_PIX_0170", "W3_KAM1_MUT_0350"]),
    ("vorher auch schon / genauso wie vorher", [
        "W3_APO_MAX_0310", "W3_TERM_MAX_0365", "W3_KAM1_MAX_0550", "W3_KAM2_MAX_0190"]),
    ("Pixel: Makel, dann „Ich mag ihn“", [
        "W3_NUD_PIX_0060", "W3_BAS_PIX_1050", "W3_BAS_PIX_1340", "W3_PIEP_PIX_0180"]),
    ("Pixel: „Ich habe es gesehen.“", ["W3_TERM_PIX_0280", "W3_EING_PIX_0180", "W3_KAM1_PIX_0600"]),
    ("Glaube ich zumindest.", ["W3_NUD_MAX_0090", "W3_TURM_MAX_0215"]),
    ("als hätte er ein Geheimnis (wörtlich doppelt)", ["W3_STR_MAX_0280", "W3_TURM_MAX_0440"]),
    ("In diesem X ist/gilt das schon Y", ["W3_STR_MAX_0105", "W3_BAS_MAX_0730"]),
    ("Drüben war das X, hier ist es Y, dann ein Urteil mit „sogar“", ["W3_TERM_MAX_0350", "W3_BAS_MAX_0900"]),
    ("A. Oder B. … weiß man das nie", ["W3_STR_MAX_0155", "W3_BAS_MAX_0580"]),
    ("Erschöpfte Gespräche: „Ich hab dir alles …“", [
        "W3_ABS_DEC_0030", "W3_ABS_VIE_0050", "W3_ABS_ORA_0070", "W3_ABS_SCH_0090", "W3_ABS_KAL_0110",
        "W3_ABS_HAU_0140"]),
    ("Max oder Pixel erklärt die Bedienung (Meta-Ton, kein Befund)", [
        "W3_TUER_MAX_0180", "W3_TUER_MAX_0180_2", "W3_TUER_MAX_0290", "W3_TURM_MAX_0530_2", "W3_TERM_MAX_0200",
        "W3_KAM1_PIX_0575"]),
])

# Baupläne, die das Skript selbst zählt (zu viele Schlüssel für eine Liste).
BAUPLAN_SUCHE = OrderedDict([
    ("als hätte / als wäre / als würde (alle Figuren)", ("de", ZUSATZ_DE["Bauplan als hätte / als wäre / als würde"])),
    ("tut (so), als …", ("de", re.compile(r"\b(?:tut|tue|tun)(?: so)?, als\b"))),
])

# Cluster: mehrere Signale an derselben Zeile, demselben Gegenstand oder in
# derselben Szene (Arbeitsweise der Regeldatei, Absatz = Zeile bzw. Szene).
CLUSTER = [
    ("STR", "Automat in der Gasse: zwei „als …“-Vergleiche", ["W3_STR_MAX_0280", "W3_STR_MAX_0285"]),
    ("STR", "Max dreimal „A. Oder B.“ in einem Raum (Telefonbuch, Musiker, Gitter)", ["W3_STR_MAX_0070", "W3_STR_MAX_0155", "W3_STR_MAX_0260"]),
    ("NUD", "Herr Vier: dreimal „kein X, Y“ in der Bestellszene", ["W3_NUD_VIE_0270", "W3_NUD_VIE_0290", "W3_NUD_VIE_0330"]),
    ("APO", "Automat: fünfmal dieselbe Abweisformel", ["W3_APO_AUT_0060", "W3_APO_AUT_0080", "W3_APO_AUT_0100", "W3_APO_AUT_0120", "W3_APO_AUT_0150"]),
    ("SIM", "dreimal „hier ist niemand“", ["W3_SIM_MAX_0135", "W3_SIM_MAX_0310", "W3_SIM_MAX_0320"]),
    ("SIM", "Wolke und Baum: zweimal die Kopier-Pointe mit unbekanntem Urheber", ["W3_SIM_MAX_0110", "W3_SIM_MAX_0120"]),
    ("KUCH", "Gardinen und Fenster: zweimal „gemütlich“", ["W3_KUCH_MAX_0710", "W3_KUCH_MAX_0715"]),
    ("KUCH", "zwei Zwei-Wort-Urteile nach einem Zitat", ["W3_KUCH_MAX_0560", "W3_KUCH_MAX_0645"]),
    ("KUCH", "„unterstrichen. Zweimal.“ an Kochbuch und Gläsern", ["W3_KUCH_MAX_0550", "W3_KUCH_MAX_0705"]),
    ("KUCH", "Rezeptkarte: zweimal „nicht für mich“", ["W3_KUCH_MAX_0750_2", "W3_KUCH_MAX_0755"]),
    ("KUCH", "Sparschwein, Eieruhr, Oma: dreimal „als würde / als wüsste“", ["W3_KUCH_MAX_0510", "W3_KUCH_MAX_0670", "W3_KUCH_MAX_0790"]),
    ("TURM", "Kaffeetasse: zweimal „wenigstens“", ["W3_TURM_MAX_0300", "W3_TURM_MAX_0305"]),
    ("TURM", "Wasserspender: zweimal dieselbe Aussage (zeigt Gefühle, hört zu)", ["W3_TURM_MAX_0280", "W3_TURM_MAX_0285"]),
    ("TURM", "Tür und Fenster: zweimal „Ich hör auf …“", ["W3_TURM_MAX_0220", "W3_TURM_MAX_0240"]),
    ("BAS", "Steuerpult: zwei Urteile über früher", ["W3_BAS_MAX_0770", "W3_BAS_MAX_0775"]),
    ("BAS", "Kalles Tasse: dreimal „genau am Rand“ (Rätselhinweis)", ["W3_BAS_MAX_0780", "W3_BAS_MAX_0785", "W3_BAS_MAX_0788"]),
    ("PIEP", "Pixel über Piepsi: zweimal „schlecht gelaunt, ich mag ihn“", ["W3_BAS_PIX_1050", "W3_PIEP_PIX_0180"]),
    ("EING", "Platz des Hausmeisters: zweimal „bis zuletzt gewischt“", ["W3_EING_MAX_0510", "W3_EING_MAX_0515"]),
    ("KAM1", "Bodenschalter: dreimal „ich bin zu leicht“", ["W3_KAM1_MAX_0310", "W3_KAM1_MAX_0315", "W3_KAM1_MAX_0320"]),
    ("KAM2", "Kritzelei: „Dreimal unterstrichen“ und „Durchgestrichen. Zweimal.“", ["W3_KAM2_MAX_0140", "W3_KAM2_MAX_0145"]),
    ("KAM3", "Tür ohne Klinke, zweimal", ["W3_KAM3_MAX_0330", "W3_KAM3_MAX_0345"]),
    ("ABS", "sechs Figuren: „Ich hab dir alles …“, dreimal mit „zweimal“", ["W3_ABS_MOR_0010", "W3_ABS_DEC_0030", "W3_ABS_VIE_0050", "W3_ABS_ORA_0070", "W3_ABS_SCH_0090", "W3_ABS_KAL_0110", "W3_ABS_HAU_0140"]),
]

# Abgleich mit dem Review vom 21.11.2026 (docs/review/2026-11-21/bericht/08-ki-klang.md).
# Felder: Kennung, Schlüssel, Sprache, heutiger Wortlaut-Ausschnitt (muss in der CSV stehen),
# gerügter Ausschnitt von damals (darf nicht mehr in der CSV stehen; None = nicht geprüft), Stand.
ABGLEICH = [
    ("R5-TX-74", "W3_STR_MAX_0035", "de", "einen Handyvertrag andrehen will", "Flatrate", "behoben"),
    ("R5-TX-74", "W3_STR_MAX_0260", "de", "Unter uns kocht jemand. Oder die ganze Stadt schwitzt.", "Entweder", "behoben"),
    ("R5-TX-74", "W3_TUER_MAX_0315", "de", "Und er trägt beides wie eine Uniform. Freiwillig.", "Entweder", "behoben"),
    ("R5-TX-74", "W3_KUCH_MAX_0690", "de", "Wer alles vorher weiß, weiß wohl auch", "Entweder", "behoben"),
    ("R5-TX-74", "W3_STR_MAX_0070", "de", "entweder sehr beliebt oder sehr vorsichtig", None, "bleibt laut Review"),
    ("R5-TX-74", "W3_TUER_MAX_0310", "de", "Entweder Agent oder Lehrer am letzten Schultag.", None, "bleibt laut Review"),
    ("R5-TX-74", "W3_SIM_MAX_0300", "de", "Entweder ist sie wirklich ein Orakel", None, "bleibt laut Review"),
    ("R5-TX-75", "W3_BAS_MAX_0800", "de", "als hätte er früher viel zu sagen gehabt", "Meinungen", "behoben"),
    ("R5-TX-75", "W3_KERN_PIX_0030_2", "de", "Jedenfalls bisher nicht.", "Meinungen", "behoben"),
    ("R5-TX-76", "W3_APO_MAX_0260", "de", "Der hier offenbar auch.", "hat also", "behoben"),
    ("R5-TX-76", "W3_TERM_MAX_0355", "de", "Echter wird die echte Welt nicht.", "hat also", "behoben (anders als vorgeschlagen)"),
    ("R5-TX-76", "W3_STR_MAX_0300", "de", "Die Zukunft hat also immer noch Hausmeister.", None, "bleibt laut Review"),
    ("R5-TX-77", "W3_STR_PIX_0930", "de", "In Vierteln.", "Die Nudeln dampfen", "behoben"),
    ("R5-TX-78", "W3_TURM_MAX_0620", "de", "Ich halt sie lieber nur mit zwei Fingern.", "sollten nicht", "behoben"),
    ("R5-TX-78", "W3_BAS_MAX_0825", "de", "Küchenmaschinen sollten nicht lächeln. Das ist eine Regel.", None, "bleibt laut Review"),
    ("R5-TX-79", "W3_SIM_MAX_0210", "de", "Auf wen, steht nicht dran.", "das Gefühl", "behoben"),
    ("R5-TX-79", "W3_KUCH_MAX_0600", "de", "Das will ich sehen.", "das Gefühl", "behoben"),
    ("R5-TX-80", "W3_HINT_PIX_0730", "de", "Den Farbcode an der Wand ansehen und abschreiben", "Streifen", "behoben"),
    ("R5-TX-80", "W3_HINT_PIX_0730", "en", "Look at the colour code on the wall", "stripes", "behoben"),
    ("R5-TX-81", "W3_HINT_PIX_0630_2", "de", "Dann hören alle auf die Tasse.", "gehört die Tasse allen", "behoben"),
    ("R5-TX-82", "W3_PIEP_MAX_0160", "de", "Weltrettung mit Backanleitung.", "Typisch Opa", "behoben"),
    ("R5-TX-83", "W3_PIEP_MAX_0230", "de", "Wie ein Eimer mit Karriere. Sag ich ihm aber nicht.", "zu etwas gebracht", "behoben (anders als vorgeschlagen)"),
    ("R5-TX-84", "W3_EING_PIX_1030", "de", "Kabel riechen nach warm.", "Geheimnis", "behoben"),
    ("R5-TX-84", "W3_EING_PIX_1040", "de", "Ich rieche die Enttäuschung. Sie riecht wie Papier.", "Angst", "behoben"),
    ("R5-TX-84", "W3_INV_MAX_0020", "de", "Das wär dann schon die erste Lüge.", "Konsequenzen", "behoben"),
    ("R5-TX-85", "W3_KERN_PIX_0330", "de", "Das ist trauriger als ein Hundekuchen in einer Kekstüte", "das Traurigste", "behoben (anders als vorgeschlagen)"),
    ("R5-TX-86", "W3_KERN_MUT_0260", "de", "Einen Widerspruch sehe ich nicht. Ich sehe Ernährung.", "Das ist kein Widerspruch. Das ist Ernährung.", "teils behoben, Stufe C"),
    ("R5-TX-87", "W3_KAM3_MAX_0160", "de", "Und das war alles ich.", "das schönste Chaos", "behoben"),
    ("R5-TX-87", "W3_KAM2_MAX_0100", "de", "Das ist der ungefährlichste Spezialeffekt meines Lebens.", None, "bleibt, Stufe C"),
    ("R5-TX-88", "W3_KAM2_MAX_0130", "de", "Sicher ist sicher.", "Prinzip", "behoben"),
    ("R5-TX-88", "W3_KAM1_PIX_0910", "de", "Ich hasse es hier. Gründlich.", "Prinzip", "behoben"),
    ("R5-TX-88", "W3_KUCH_MAX_0740", "de", "Ich schätze, die liegen da als Beweis.", "Prinzip", "behoben"),
    ("R5-TX-89", "W3_TERM_MAX_0270", "de", "Das war's dann mit meinem Ruf.", "niemandem erzählen", "behoben"),
    ("R5-TX-89", "W3_BAS_MAX_0810", "de", "Er hat nichts gemerkt. Hoffe ich.", "quitt", "behoben"),
    ("R5-TX-90", "W3_BAS_PIX_0970", "en", "at least it is dry back there", "it's dry", "behoben"),
    ("R5-TX-90", "W3_KAM1_PIX_0575", "en", "she will pretend nothing happened", "she'll", "behoben"),
    ("R5-TX-90", "W3_KAM1_PIX_0575", "de", "als wäre nichts gewesen", "als wär nichts", "behoben"),
    ("R5-TX-90", "W3_ENDE_PIX_0022_2", "en", "I will not tell you who", "shan't", "behoben"),
    ("R5-TX-90", "W3_ENDE_PIX_0020", "en", "So we both worked.", "did some work", "behoben"),
    ("R5-TX-90", "W3_ENDE_PIX_0022", "en", "So we both worked.", "did some work", "behoben"),
    ("R5-TX-91", "W3_BAS_KAL_0040", "en", "All with a C.", None, "behoben"),
    ("R5-TX-92", "W3_EING_PIX_0090", "en", "08/15 is an old way of saying standard", "In German", "behoben"),
    ("R5-TX-93", "W3_STR_MAX_0240", "en", "The city looks better from below than from above.", "Honestly", "behoben"),
    ("R5-TX-93", "W3_SIM_MAX_0050", "en", "And it's … too quiet.", "honestly", "behoben"),
    ("R5-TX-93", "W3_KUCH_MAX_0400", "en", "That doesn't sound like me at all.", "Honestly", "behoben"),
    ("R5-TX-94", "W3_ABS_ORA_0070", "de", "Ich hab dir alles erzählt, Kind.", "Junge", "behoben"),
    ("R5-TX-94", "W3_KUCH_ORA_0220", "en", "It's the same thing, dear.", "child", "behoben"),
    ("R5-TX-94", "W3_BAS_PIX_0910", "en", "A cookie with a note inside.", "biscuit", "behoben"),
    ("Kandidat 20.11.", "W3_SIM_PIX_0250", "de", "Das ist kein Déjà-vu mehr", None, "unverändert, Stufe C"),
]

# Englische Füllwörter mit ihrer deutschen Entsprechung (Abschnitt 3c: Die Übersetzung
# fügt keines hinzu). Felder: Schlüssel, englischer Ausschnitt, deutscher Ausschnitt.
# Die Schlüssel müssen genau die Treffer der beiden Füllwort-Zählhilfen sein.
EN_FUELL = [
    ("W3_BAS_KAL_0390", "honestly", "echt jetzt"),
    ("W3_EING_HAU_0080", "I must honestly say", "das muss man ehrlich sagen"),
    ("W3_KERN_MAX_0190", "Honestly", "Ehrlich gesagt"),
    ("W3_INV_MAX_0030", "Honestly", "Ehrlich gesagt"),
    ("W3_ANK_MAX_0020", "someone might actually tell me", "sonst sagt mir das noch einer"),
    ("W3_ANK_PIX_0030_2", "in fact", "und zwar"),
    ("W3_NUD_PIX_0390", "actually means it literally", "tatsächlich wörtlich"),
    ("W3_SIM_MAX_0110", "simply", "einfach"),
    ("W3_SIM_MAX_0170", "Twice, actually.", "Zweimal sogar."),
    ("W3_BAS_MAX_0310", "actually", "eigentlich"),
    ("W3_KERN_MAX_0530", "actually find it", "überhaupt findet"),
    ("W3_ABS_SCH_0090", "in fact", "und zwar"),
    ("W3_STR_PIX_1030_2", "in fact", "sogar"),
]

SKRIPT = REPO / "docs" / "skript" / "welt-3.md"

RAEUME = [
    "ANK", "STR", "NUD", "TEST", "APO", "SOFA", "SIM", "TUER", "KUCH", "TURM", "TERM", "BAS",
    "PIEP", "EING", "SUPP", "KAM1", "KAM2", "KAM3", "KERN", "ENDE", "INV", "ABS", "HINT",
]


def zeilen_lesen() -> list[tuple[str, str, str]]:
    with CSV.open(encoding="utf-8", newline="") as f:
        return [(r["keys"], r["de"], r["en"]) for r in csv.DictReader(f) if r["keys"].startswith("W3_")]


def raum(schluessel: str) -> str:
    return schluessel.split("_")[1]


def figur(schluessel: str) -> str:
    return schluessel.split("_")[2]


def basis(schluessel: str) -> str:
    """Schlüssel ohne Blasen-Suffix (W3_STR_PIX_0230_2 -> W3_STR_PIX_0230)."""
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


def zeichen(zeilen: list[tuple[str, str, str]]) -> None:
    """Regel 8 und 9: Gedankenstriche und Anführungszeichen zählen."""
    de = [z[1] for z in zeilen]
    en = [z[2] for z in zeilen]
    print()
    print("Zeichen (Regel 8 und 9):")
    print(f"  Gedankenstriche (– oder —): de {sum(t.count('–') + t.count('—') for t in de)}, "
          f"en {sum(t.count('–') + t.count('—') for t in en)}")
    print(f"  de: „ {sum(t.count('„') for t in de)}, “ {sum(t.count('“') for t in de)}, "
          f"gerade \" {sum(t.count(chr(34)) for t in de)}")
    print(f"  en: gerade \" {sum(t.count(chr(34)) for t in en)} "
          f"(= {sum(t.count(chr(34)) for t in en) // 2} Paare), typografische {sum(len(re.findall('[“”„]', t)) for t in en)}")
    ungerade = [k for k, d, e in zeilen if d.count("„") != d.count("“") or e.count('"') % 2]
    print(f"  Zeilen mit ungeradem Paar: {len(ungerade)} {ungerade}")
    print(f"  Zeilen über 140 Zeichen: de {sum(1 for t in de if len(t) > 140)}, en {sum(1 for t in en if len(t) > 140)}")
    print(f"  Zeilen mit Doppelpunkt: de {sum(1 for t in de if ':' in t)}, en {sum(1 for t in en if ':' in t)}")


def vorschlaege_pruefen(idx: dict[str, tuple[str, str]]) -> int:
    """Eigene Vorschläge gegen Katalog, Zählhilfen und Blasenlänge prüfen."""
    # Wörter und Bauformen, die ein Ersatz nicht selbst wieder tragen soll.
    verboten_de = re.compile(
        r"\b[Ss]ogar\b|\b[Ss]elbst (?:er|sie|das|der|die)\b|\b[Ww]enigstens\b|\b[Zz]umindest\b|\b[Ii]mmerhin\b"
        r"|\b[Ee]ndlich\b|\boffenbar\b|\b[Tt]rotzdem\b|\b[Ee]ntweder\b|\bkein\w* [^.!?]{1,40}[,.] (?:[Dd]as|[Ss]ie|[Ee]r|[Ee]s) (?:ist|sind)\b"
        r"|(?:(?<=[.!?]\s)|^)(?:Jemand|Irgendwer|Wer )|\bzum ersten Mal\b|\bnoch nie\b|\bEinzige\b|[–—]")
    verboten_en = re.compile(
        r"\b[Ee]ven (?:the|a|an|it|my|his|her)\b|\b[Aa]t least\b|\b[Ff]inally\b|\b[Aa]pparently\b|\b[Hh]onestly\b"
        r"|\b[Ee]ither\b(?! [.,])|(?:(?<=[.!?]\s)|^)(?:Someone|Whoever)\b|\bfor the first time\b|\bthe only\b|[–—]")
    fehler = 0
    print()
    print(f"Vorschläge: {len(VORSCHLAEGE)}")
    for k, vde, ven in VORSCHLAEGE:
        if k not in idx:
            print(f"FEHLER Vorschlag: {k} fehlt in der CSV")
            fehler += 1
            continue
        for sp, text, verboten in (("de", vde, verboten_de), ("en", ven, verboten_en)):
            blasen = [b.strip() for b in text.split("//")]
            lang = [len(b) for b in blasen if len(b) > 140]
            kat = katalog(text, sp)
            zus = [m.group(0) for m in verboten.finditer(text)]
            meldung = []
            if lang:
                meldung.append(f"Blase über 140 Zeichen {lang}")
            if kat:
                meldung.append(f"Katalog {kat}")
            if zus:
                meldung.append(f"Bauform {zus}")
            if sp == "de" and ('"' in text or text.count("„") != text.count("“")):
                meldung.append("Anführungszeichen")
            if meldung:
                fehler += 1
                print(f"FEHLER Vorschlag {k} ({sp}): {'; '.join(meldung)}")
        alt = idx[k][0]
        print(f"  {k}: alt {len(alt)} Zeichen, neu de {[len(b.strip()) for b in vde.split('//')]}, "
              f"en {[len(b.strip()) for b in ven.split('//')]}")
    print(f"Vorschläge mit Meldung: {fehler}")
    return fehler


def lesebefunde(zeilen: list[tuple[str, str, str]], je_raum: "OrderedDict[str, list]") -> None:
    idx = {k: (de, en) for k, de, en in zeilen}
    fehler = 0
    for k, sp, _r, _st, wort in BEFUNDE:
        if k not in idx or wort not in idx[k][0 if sp == "de" else 1]:
            print(f"FEHLER Befund: {k} ({sp}) Wortlaut nicht gefunden: {wort}")
            fehler += 1
    for k, wort in BEFUNDE_EN:
        if k not in idx or wort not in idx[k][1]:
            print(f"FEHLER Befund en: {k} Wortlaut nicht gefunden: {wort}")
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
        if r not in je_raum:
            print(f"FEHLER Cluster {name}: Raum {r} fehlt")
            fehler += 1
        for k in keys:
            if k not in idx:
                print(f"FEHLER Cluster {name}: {k} fehlt")
                fehler += 1
    for kennung, k, sp, neu, alt, _stand in ABGLEICH:
        text = idx.get(k, ("", ""))[0 if sp == "de" else 1]
        if neu not in text:
            print(f"FEHLER Abgleich {kennung} {k} ({sp}): heutiger Wortlaut nicht gefunden: {neu}")
            fehler += 1
        if alt and alt in text:
            print(f"FEHLER Abgleich {kennung} {k} ({sp}): gerügter Wortlaut steht noch da: {alt}")
            fehler += 1
    fuell = {k for k, _de, en in zeilen
             if ZUSATZ_EN["Füllwort honestly/frankly/to be honest"].search(en)
             or ZUSATZ_EN["Füllwort actually/basically/literally/in fact/simply"].search(en)}
    if fuell != {f[0] for f in EN_FUELL}:
        print(f"FEHLER EN_FUELL: Liste weicht von den Treffern ab: {sorted(fuell ^ {f[0] for f in EN_FUELL})}")
        fehler += 1
    for k, wen, wde in EN_FUELL:
        if k not in idx or wen not in idx[k][1] or wde not in idx[k][0]:
            print(f"FEHLER EN_FUELL: {k} Wortlaut nicht gefunden")
            fehler += 1
    print()
    print(f"Englische Füllwörter mit deutscher Entsprechung: {len(EN_FUELL)} von {len(fuell)}")
    # Regie-Spalte des Skripts: Wie viele Zeilen mit Vorschlag sind Zweitblick-Zeilen?
    regie = {}
    for zeile in SKRIPT.read_text(encoding="utf-8").replace("\\_", "_").splitlines():
        teile = [t.strip() for t in zeile.split("|")]
        if len(teile) >= 6 and teile[1].startswith("W3_"):
            regie[teile[1]] = teile[4]
    ab = [b[0] for b in BEFUNDE if b[3] in "AB"]
    zweit = [k for k in ab if "zweites Mal" in regie.get(basis(k), "")]
    ohne = [k for k in ab if basis(k) not in regie]
    print(f"Zeilen mit Stufe A oder B: {len(ab)}; davon laut Regie-Spalte „zweites Mal“: {len(zweit)} "
          f"({', '.join(k[3:] for k in zweit)}); ohne Regie-Eintrag: {ohne}")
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
    for st in "AB":
        vert = [b[0] for b in BEFUNDE if b[3] == st and figur(b[0]) != "NAR"]
        nar = [b[0] for b in BEFUNDE if b[3] == st and figur(b[0]) == "NAR"]
        print(f"Stufe {st}: vertont {len(vert)}, unvertont (NAR) {len(nar)}")
    print()
    print("Raum | Zeilen | stark (Regel 1-4) A+B | stark vermerkt C | Regel 10 | Cluster")
    summe = Counter()
    for r, zs in je_raum.items():
        ab = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] <= 4 and b[3] in "AB")
        c = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] <= 4 and b[3] == "C")
        r10 = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] == 10)
        cl = sum(1 for c_ in CLUSTER if c_[0] == r)
        summe.update(ab=ab, c=c, r10=r10, cl=cl)
        print(f"{r} | {len(zs)} | {ab} | {c} | {r10} | {cl}")
    print(f"gesamt | {len(zeilen)} | {summe['ab']} | {summe['c']} | {summe['r10']} | {summe['cl']}")
    print()
    print("Baupläne (Schlüssellisten aus dem Lesen):")
    for name, keys in BAUPLAENE.items():
        je = Counter(raum(k) for k in keys)
        fig = Counter(figur(k) for k in keys)
        print(f"  {name}: {len(keys)} ({', '.join(f'{r} {n}' for r, n in je.items())}; "
              f"{', '.join(f'{f} {n}' for f, n in fig.items())})")
    print("Baupläne (vom Skript gezählt):")
    for name, (sp, p) in BAUPLAN_SUCHE.items():
        tr = [k for k, de, en in zeilen if p.search(de if sp == "de" else en)]
        je = Counter(raum(k) for k in tr)
        fig = Counter(figur(k) for k in tr)
        print(f"  {name}: {len(tr)} ({', '.join(f'{r} {n}' for r, n in je.items())}; "
              f"{', '.join(f'{f} {n}' for f, n in fig.most_common())})")
    nicht_gewertet = {"kein X, das ist Y als Widerrede (nicht gewertet)",
                      "Max oder Pixel erklärt die Bedienung (Meta-Ton, kein Befund)"}
    alle = {k for name, keys in BAUPLAENE.items() if name not in nicht_gewertet for k in keys}
    alle |= {b[0] for b in BEFUNDE if b[1] == "de"}
    max_alle = [k for k, _, _ in zeilen if figur(k) == "MAX"]
    max_bau = [k for k in max_alle if k in alle]
    print(f"  Max-Zeilen gesamt: {len(max_alle)}; davon in mindestens einem Bauplan oder Befund: {len(max_bau)} "
          f"({100 * len(max_bau) / len(max_alle):.1f} %)")
    je_fig = Counter(figur(k) for k, _, _ in zeilen)
    print("  Zeilen je Figur: " + ", ".join(f"{f} {n}" for f, n in je_fig.most_common()))
    print()
    print("Abgleich 21.11.: " + ", ".join(f"{s} {n}" for s, n in Counter(a[5] for a in ABGLEICH).items()))
    vorschlaege_pruefen(idx)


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

    print(f"W3-Zeilen gesamt: {len(zeilen)}; Räume: {len(je_raum)}")
    if list(je_raum) != RAEUME:
        print(f"FEHLER: Räume weichen ab: {list(je_raum)}")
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

    zeichen(zeilen)

    for sp, zus in (("de", ZUSATZ_DE), ("en", ZUSATZ_EN)):
        print()
        print(f"Zusätzliche Zählhilfen ({sp}), Zeilen mit Treffer:")
        for name, p in zus.items():
            tr = [(k, de if sp == "de" else en) for k, de, en in zeilen if p.search(de if sp == "de" else en)]
            je = Counter(raum(k) for k, _ in tr)
            fig = Counter(figur(k) for k, _ in tr)
            vert = ", ".join(f"{r} {n}" for r, n in je.items())
            figs = ", ".join(f"{f} {n}" for f, n in fig.most_common(4))
            print(f"  {name}: {len(tr)}" + (f" ({vert}; {figs})" if tr else ""))
            if a.ids:
                for k, t in tr:
                    print(f"      {k}\t{t}")

    lesebefunde(zeilen, je_raum)


if __name__ == "__main__":
    main()
