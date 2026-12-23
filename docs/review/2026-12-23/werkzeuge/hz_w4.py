#!/usr/bin/env python3
"""Humanizer-Prüfung Welt 4 (Review 2026-12-23, Notiz hz-w4.md).

Liest alle Zeilen mit Schlüssel W4_ aus game/lokalisierung/texte.csv und

1. schreibt sie je Raum in eine Textdatei (zum vollständigen Lesen),
2. lässt den Musterkatalog des Humanizers aus RAG-Pipeline 2.0 darüber laufen
   (ragpipe/profiles/academic/agents.py: STIFF_STARTERS, _AI_TELLS,
   STIFF_STARTERS_EN, _AI_TELLS_EN, AI_TELL_THRESHOLD; hier kopiert, das Paket
   wird nicht importiert),
3. zählt Zeichen aus Regel 8 und 9 (Gedankenstriche, Anführungszeichen) und
   einige Baupläne, die beim Lesen aufgefallen sind (nur als Zählhilfe).

Aufruf:
    python3 docs/review/2026-12-23/werkzeuge/hz_w4.py                 # Zählung
    python3 docs/review/2026-12-23/werkzeuge/hz_w4.py --lesen /tmp/hz-w4
    python3 docs/review/2026-12-23/werkzeuge/hz_w4.py --ids           # Treffer mit Schlüssel
    python3 docs/review/2026-12-23/werkzeuge/hz_w4.py --suche de 'Sogar'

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
    ("W4_SAV_MAX_0265", "de", 1, "A", "Selbst das Wetter macht hier Pointen."),
    ("W4_FRIE_MAX_0125", "de", 1, "A", "Selbst Zombies wollen offenbar bequem liegen."),
    ("W4_FABR_MAX_0080", "de", 1, "A", "Das fehlende Geländer ist hier quasi schon der Unfall."),
    ("W4_FERN_MAX_0210", "de", 1, "A", "Das erklärt einiges."),
    ("W4_TAST_MAX_0220", "de", 1, "A", "Das Testbild ist im Grunde eine einzige Pause."),
    ("W4_GLUE_MAX_0455_2", "de", 1, "A", "Ich weiß jetzt, was hier öfter gewonnen wird."),
    ("W4_KAPI_MAX_0505", "de", 1, "B", "Er gibt sich viel Mühe, jemand anders zu sein."),
    ("W4_SAV_MAX_0240", "de", 1, "B", "Hier ist nichts echt, nicht mal die Natur."),
    ("W4_TAST_MAX_0040", "de", 1, "B", "Er ist ein einfacher Mann."),
    ("W4_SAV_MAX_0185", "de", 1, "B", "Das sieht sehr einstudiert aus."),
    ("W4_FERN_MAX_0200", "de", 1, "B", "Krimis hören offenbar einfach nie auf."),
    ("W4_HINT_PIX_0010", "de", 1, "B", "und es ist ein großer."),
    ("W4_FRIE_MAX_0010", "de", 1, "C", "Sogar die Toten haben hier Feierabend."),
    ("W4_VERH_MAX_0255", "de", 1, "C", "Sogar das Drehbuch flüstert."),
    ("W4_TAST_MAX_0130", "de", 1, "C", "Sogar seine Gedanken rauschen."),
    ("W4_SIT_MAX_0200", "de", 1, "C", "Das ist auf jeder Party so."),
    ("W4_SIT_MAX_0590", "de", 1, "C", "das ist im Grunde dasselbe Prinzip."),
    ("W4_GLUE_MAX_0565", "de", 1, "C", "So sieht Hoffnung aus."),
    ("W4_GLUE_MAX_0440", "de", 1, "C", "Alles, was ein Moderator zum Überleben braucht."),
    ("W4_TAST_MAX_0170", "de", 1, "C", "Das ist schon fast Kunst."),
    ("W4_FRIE_MAX_0165", "de", 1, "C", "Hier ist beides möglich."),
    ("W4_KELL_MAX_0360", "de", 1, "C", "Das ist fast enttäuschend."),
    ("W4_KELL_MAX_0110", "de", 1, "C", "Die hat echt Timing."),
    ("W4_KAPI_PIX_0510_2", "de", 1, "C", "Eine traurige Kombination."),
    ("W4_HALL_MAX_0480", "de", 1, "C", "Das Fernsehen ist echt einfach gestrickt."),
    ("W4_WERB_MAX_0410", "de", 1, "C", "So wie heute einfach alles."),
    # Regel 2: Floskel ohne Aussage (nur Englisch, von der Übersetzung hinzugefügt)
    ("W4_TEST_MAX_0265", "en", 2, "B", "Honestly, with him you never know."),
    ("W4_SIT_MAX_0760", "en", 2, "B", "to be honest"),
    ("W4_HALL_MAX_0340", "en", 2, "B", "Honestly, I don't get much more alien than that."),
    ("W4_PIXM_PIX_0270_2", "en", 2, "B", "frankly"),
    # Regel 3: „kein X, das ist Y“, ohne dass jemand X behauptet hat
    ("W4_SIT_MAX_0210", "de", 3, "A", "das ist kein Essen, das ist ein Ereignis."),
    ("W4_KELL_MAX_0410", "de", 3, "B", "Die Zeit ist nicht das Problem, das Genre ist es."),
    ("W4_SIT_MAX_0240", "de", 3, "C", "Das ist keine Schale, das ist ein Stichwort."),
    ("W4_RAU_FLI_0050_3", "de", 3, "C", "Das ist kein Fehler. Das ist Dramaturgie."),
    ("W4_WERB_MAX_0020", "de", 3, "C", "Das ist kein Angebot, das ist mein Lebenslauf."),
    ("W4_KELL_PIX_0160", "de", 3, "C", "keine Frage von Schlüsseln, sondern von Genre"),
    ("W4_HINT_PIX_0260", "de", 3, "C", "Die Tür ist das Problem, nicht das Schloss."),
    ("W4_KAPI_MAX_0520", "de", 3, "C", "Da drin sind keine Büros, da drin ist nur Tusche."),
    ("W4_KAPI_MAX_0615", "de", 3, "C", "Hier rutscht man nicht aus, hier hebt man ab."),
    ("W4_TAST_MAX_0010_2", "de", 3, "C", "gehört nicht zur Szene, die gehört zum Universum."),
    # Regel 4: Regie- und Entwurfssprache im angezeigten Erzähltext (unvertont)
    ("W4_STUD_NAR_0130", "de", 4, "A", "Die Optionen erscheinen erneut."),
    ("W4_WERB_NAR_0320", "de", 4, "A", "Falsche Folge: Der Mini-Comic spielt ab."),
    ("W4_WERB_NAR_0360", "de", 4, "A", "Richtige Folge:"),
    ("W4_STUD_NAR_0100", "de", 4, "A", "Albtraum:"),
    ("W4_STUD_NAR_0230", "de", 4, "A", "Bild-in-Bild:"),
    ("W4_KELL_NAR_0220", "de", 4, "A", "Bild-in-Bild:"),
    ("W4_FABR_NAR_0020", "de", 4, "A", "Schleife:"),
    ("W4_EMPF_NAR_0010", "de", 4, "A", "Sendersuchlauf:"),
    # Regel 10: Gleichförmigkeit, derselbe Bau oder dieselbe Pointe am selben Gegenstand
    ("W4_VERH_MAX_0275", "de", 10, "A", "Sogar die Seitenzahlen sind hier fett gedruckt."),
    ("W4_SAV_MAX_0155", "de", 10, "A", "Echter Profi."),
    ("W4_WERB_MAX_0405", "de", 10, "A", "Sogar sein Staub wirkt verkaufsfördernd."),
    ("W4_BONU_MAX_0290", "de", 10, "A", "Es klingt genauso glaubwürdig wie vorher."),
    ("W4_FABR_MAX_0200", "de", 10, "B", "Niemand ist je durch einen Deckel zum Helden geworden."),
]

# Baupläne, die über Räume hinweg wiederkehren (Schlüssellisten aus dem Lesen;
# die Suchmuster dazu stehen in der Notiz, Abschnitt 3b).
BAUPLAENE = OrderedDict([
    ("Sogar/Selbst X … als eigener Satz", [
        "W4_SIT_MAX_0110", "W4_SAV_MAX_0150", "W4_SAV_MAX_0265", "W4_VERH_MAX_0255", "W4_VERH_MAX_0270",
        "W4_VERH_MAX_0275", "W4_FRIE_MAX_0010", "W4_FRIE_MAX_0125", "W4_WERB_MAX_0405", "W4_EMPF_MAX_0325",
        "W4_ARCH_MAX_0050", "W4_TAST_MAX_0130"]),
    ("… sogar/selbst X im Satz oder am Satzende (Max)", [
        "W4_SAV_MAX_0325", "W4_SAV_MAX_0430", "W4_FRIE_MAX_0185", "W4_WERB_MAX_0400_2"]),
    ("Benennung. Dreierreihe. Urteil.", [
        "W4_GLUE_MAX_0440", "W4_FERN_MAX_0130", "W4_FERN_MAX_0150", "W4_SIT_MAX_0180", "W4_SIT_MAX_0290",
        "W4_SIT_MAX_0300", "W4_SIT_MAX_0310", "W4_SAV_MAX_0120", "W4_SAV_MAX_0340", "W4_SAV_MAX_0350",
        "W4_SAV_MAX_0360", "W4_KELL_MAX_0010", "W4_WERB_MAX_0190", "W4_WERB_MAX_0460", "W4_EMPF_MAX_0020",
        "W4_STUD_MAX_0430", "W4_STUD_MAX_0660"]),
    ("Pause oder Rückspulen ändert nichts, weil vorher schon alles so war", [
        "W4_BONU_MAX_0280", "W4_BONU_MAX_0290", "W4_KAPI_MAX_0650", "W4_EMPF_MAX_0210", "W4_TAST_MAX_0150",
        "W4_TAST_MAX_0220", "W4_KELL_MAX_0420"]),
    ("A oder B, und bei X ist das dasselbe / beides", [
        "W4_SIT_MAX_0250", "W4_SAV_MAX_0140", "W4_FRIE_MAX_0165", "W4_HALL_MAX_0210", "W4_KAPI_PIX_0600",
        "W4_FABR_PIX_0040_2", "W4_EMPF_MAX_0315", "W4_PIXM_PIX_0060_2"]),
    ("Da/Hier hat jemand … (Schlusssatz mit unbekanntem Urheber)", [
        "W4_GLUE_MAX_0530", "W4_FERN_MAX_0010", "W4_SAV_MAX_0260", "W4_FRIE_MAX_0170", "W4_HALL_MAX_0010",
        "W4_KAPI_MAX_0535", "W4_FABR_MAX_0115", "W4_EMPF_MAX_0325", "W4_KELL_PIX_0075"]),
    ("X ist das/der Einzige (hier), das …", [
        "W4_RAU_PIX_0220", "W4_FERN_MAX_0050", "W4_SIT_MAX_0285", "W4_SAV_KOM_0170", "W4_SAV_MAX_0370",
        "W4_FRIE_MAX_0135", "W4_PIXM_PIX_0220_2"]),
    ("Superlativ-Bilanz als Schlusssatz (zum ersten Mal, Niemand … je, das Netteste)", [
        "W4_GLUE_PIX_0260_2", "W4_VERH_MAX_0230", "W4_KELL_MAX_0030", "W4_HALL_MAX_0070", "W4_FABR_PIX_0045",
        "W4_FABR_MAX_0200", "W4_FABR_MAX_0340", "W4_WERB_MAX_0070", "W4_WERB_MAX_0072", "W4_BONU_PIX_0240",
        "W4_KAPI_PIX_0020", "W4_STUD_MAX_0290"]),
    ("Untertitel im Takt A. A. B. A.", [
        "W4_TAST_MAX_0040", "W4_TAST_MAX_0050", "W4_TAST_MAX_0090", "W4_WERB_MAX_0150", "W4_KAPI_MAX_0660",
        "W4_BONU_MAX_0310"]),
    ("Genre-Regel als Sentenz (Im Comic …, Im Horrorfilm …, Jeder Held braucht …)", [
        "W4_FRIE_MAX_0190", "W4_FRIE_MAX_0350", "W4_KELL_PIX_0075_2", "W4_KELL_MAX_0150", "W4_KAPI_WIL_0130",
        "W4_KAPI_PIX_0370", "W4_FABR_MAX_0110", "W4_WERB_MAX_0240", "W4_WERB_MAX_0275_2", "W4_WERB_MAX_0285_2",
        "W4_WERB_MAX_0490", "W4_INV_MAX_0025", "W4_HINT_PIX_0360"]),
    ("Das ist mehr, als …", ["W4_BONU_MAX_0030", "W4_PIXM_PIX_0120_2", "W4_ZURF_PIX_0250"]),
    ("kein X, das ist Y / nicht X, sondern Y (enge Form)", [
        "W4_RAU_FLI_0050_3", "W4_SIT_MAX_0210", "W4_SIT_MAX_0240", "W4_KELL_PIX_0160", "W4_KELL_MAX_0410",
        "W4_WERB_MAX_0020", "W4_HINT_PIX_0260", "W4_KAPI_MAX_0520", "W4_KAPI_MAX_0615", "W4_TAST_MAX_0010_2",
        "W4_FABR_MAX_0360"]),
])

# Cluster: mehrere Signale an derselben Zeile, demselben Gegenstand oder in
# derselben Szene (Arbeitsweise der Regeldatei, Absatz = Zeile bzw. Szene).
CLUSTER = [
    ("VERH", "Drehbuch: dreimal „Sogar …“", ["W4_VERH_MAX_0255", "W4_VERH_MAX_0270", "W4_VERH_MAX_0275"]),
    ("SAV", "Mikro und Erzähler: dreimal „Profi“", ["W4_SAV_MAX_0150", "W4_SAV_MAX_0155", "W4_SAV_MAX_0325"]),
    ("SAV", "Himmel: beide Zeilen enden auf den Geier", ["W4_SAV_MAX_0430", "W4_SAV_MAX_0435"]),
    ("SAV", "vier Figuren im selben Rahmen", ["W4_SAV_MAX_0120", "W4_SAV_MAX_0340", "W4_SAV_MAX_0350", "W4_SAV_MAX_0360"]),
    ("SIT", "zweimal „kein X, das ist Y“ auf drei Zeilen", ["W4_SIT_MAX_0210", "W4_SIT_MAX_0240"]),
    ("SIT", "Mutter, Vater, Sohn im selben Rahmen", ["W4_SIT_MAX_0290", "W4_SIT_MAX_0300", "W4_SIT_MAX_0310"]),
    ("WERB", "Podest: zweimal dieselbe Pointe", ["W4_WERB_MAX_0400_2", "W4_WERB_MAX_0405"]),
    ("BONU", "Pause und Rückspulen: „genauso … wie vorher“", ["W4_BONU_MAX_0280", "W4_BONU_MAX_0290"]),
    ("FABR", "zweimal „Niemand … je“", ["W4_FABR_MAX_0200", "W4_FABR_MAX_0340"]),
    ("KELL", "Tür: dreimal „nicht X, sondern Genre“ (mit Hinweis)", ["W4_KELL_PIX_0160", "W4_KELL_MAX_0410", "W4_HINT_PIX_0260"]),
    ("KELL", "Glühbirne: zwei Erklär-Schlusssätze", ["W4_KELL_MAX_0110", "W4_KELL_MAX_0115"]),
    ("FRIE", "„Sogar/Selbst“ zweimal, „offenbar“ dreimal", ["W4_FRIE_MAX_0010", "W4_FRIE_MAX_0125", "W4_FRIE_MAX_0180", "W4_FRIE_MAX_0190"]),
    ("FERN", "Programmzeitschrift: zwei Bilanzsätze und eine Sentenz hintereinander", ["W4_FERN_MAX_0200", "W4_FERN_MAX_0210", "W4_FERN_MAX_0220"]),
    ("TAST", "Pause ändert nichts, zweimal im selben Abschnitt", ["W4_TAST_MAX_0150", "W4_TAST_MAX_0220"]),
    ("TAST", "Küche: Vater und Sohn im Takt A. A. B. A.", ["W4_TAST_MAX_0040", "W4_TAST_MAX_0050"]),
]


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


RAEUME = [
    "TEST", "RAU", "GLUE", "BONU", "SAV", "FRIE", "KELL", "ARCH", "SIT", "VERH",
    "KAPI", "FABR", "WERB", "FERN", "EMPF", "HALL", "STUD", "ABS", "PIXM", "TAST",
    "ZURF", "HINT", "INV",
]


def zeilen_lesen() -> list[tuple[str, str, str]]:
    with CSV.open(encoding="utf-8", newline="") as f:
        return [(r["keys"], r["de"], r["en"]) for r in csv.DictReader(f) if r["keys"].startswith("W4_")]


def raum(schluessel: str) -> str:
    return schluessel.split("_")[1]


def figur(schluessel: str) -> str:
    return schluessel.split("_")[2]


def basis(schluessel: str) -> str:
    """Schlüssel ohne Blasen-Suffix (W4_SAV_MAX_0265_2 -> W4_SAV_MAX_0265)."""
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

    print(f"W4-Zeilen gesamt: {len(zeilen)}; Räume: {len(je_raum)}")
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
