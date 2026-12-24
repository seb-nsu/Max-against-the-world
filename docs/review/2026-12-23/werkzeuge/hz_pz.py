#!/usr/bin/env python3
"""Humanizer-Prüfung Prolog, Zwischenspiele 1 bis 3, System- und Menütexte
(Review 2026-12-23, Notiz hz-pz.md).

Liest alle Zeilen mit Schlüssel P0_, ZS1_, ZS2_, ZS3_, SYS_ und UI_ aus
game/lokalisierung/texte.csv und

1. schreibt sie je Bereich in eine Textdatei (zum vollständigen Lesen),
2. lässt den Musterkatalog des Humanizers aus RAG-Pipeline 2.0 darüber laufen
   (ragpipe/profiles/academic/agents.py: STIFF_STARTERS, _AI_TELLS,
   STIFF_STARTERS_EN, _AI_TELLS_EN, AI_TELL_THRESHOLD; hier kopiert, das Paket
   wird nicht importiert),
3. zählt Zeichen aus Regel 8 und 9 (Gedankenstriche, Anführungszeichen) und
   einige Baupläne, die beim Lesen aufgefallen sind (nur als Zählhilfe),
4. teilt UI_ und SYS_ in ganze Sätze (bewertet) und reine Namen oder
   Beschriftungen (nur gezählt),
5. prüft Schlüssel und Wortlaut aller Lesebefunde (BEFUNDE, EN_WORTLAUT,
   BAUPLAENE, CLUSTER) gegen die CSV und die Vorschläge der Notiz
   (VORSCHLAEGE) auf Länge je Blase und Muster.

Aufruf:
    python3 docs/review/2026-12-23/werkzeuge/hz_pz.py                 # Zählung
    python3 docs/review/2026-12-23/werkzeuge/hz_pz.py --lesen /tmp/hz-pz
    python3 docs/review/2026-12-23/werkzeuge/hz_pz.py --ids           # Treffer mit Schlüssel
    python3 docs/review/2026-12-23/werkzeuge/hz_pz.py --suche de 'Sogar'
    python3 docs/review/2026-12-23/werkzeuge/hz_pz.py --wortlaut P0_WOHN_MAX_0365
    python3 docs/review/2026-12-23/werkzeuge/hz_pz.py --notiz docs/review/2026-12-23/notizen/hz-pz.md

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
# Umfang und Gliederung
# --------------------------------------------------------------------------
PRAEFIXE = ("P0_", "ZS1_", "ZS2_", "ZS3_", "SYS_", "UI_")
TEILE = OrderedDict([
    ("P0", "Prolog"), ("ZS1", "Zwischenspiel 1"), ("ZS2", "Zwischenspiel 2"), ("ZS3", "Zwischenspiel 3"),
    ("SYS", "Systemtexte"), ("UI", "Menütexte"),
])
# UI-Schlüssel haben keine Figur; die zweite Stelle ist die Art des Textes.
UI_GRUPPE = {
    "OBJ": "UI_OBJ", "RAUM": "UI_RAUM", "ZIEL": "UI_ZIEL",
    "NOTIZBUCH": "UI_NB", "NB": "UI_NB", "EINKAUF": "UI_NB",
    "ERR": "UI_ERR", "ERRUNGENSCHAFT": "UI_ERR", "ERRUNGENSCHAFTEN": "UI_ERR",
    "OPT": "UI_OPT", "TELEMETRIE": "UI_OPT", "EPILEPSIE": "UI_OPT", "VERSTANDEN": "UI_OPT",
    "W2": "UI_RAETSEL", "W3": "UI_RAETSEL", "W4": "UI_RAETSEL", "FI": "UI_RAETSEL", "MS": "UI_RAETSEL",
    "KANAL": "UI_RAETSEL", "FARBZEICHEN": "UI_RAETSEL", "PASSWORT": "UI_RAETSEL", "TASCHE": "UI_RAETSEL",
    "STEUERHILFE": "UI_STEUER", "PAD": "UI_STEUER", "TASTE": "UI_STEUER", "TASTENAME": "UI_STEUER",
    "BENUTZEN": "UI_STEUER",
}
BEREICH_NAMEN = OrderedDict([
    ("P0_WOHN", "Prolog, Wohnzimmer"), ("P0_TREP", "Prolog, Treppenhaus"), ("P0_DACH", "Prolog, Dachboden"),
    ("P0_INV", "Prolog, Inventar"), ("P0_ABS", "Prolog, Abschied"), ("P0_HINT", "Prolog, Hinweise"),
    ("ZS1_DACH", "Zwischenspiel 1, Dachboden"), ("ZS1_HINT", "Zwischenspiel 1, Hinweise"),
    ("ZS2_DACH", "Zwischenspiel 2, Dachboden"), ("ZS3_DACH", "Zwischenspiel 3, Dachboden"),
    ("SYS_ERS", "System, Ersatzzeilen"), ("SYS_WDH", "System, Wiederholungszeilen"), ("SYS_PLA", "System, Plauderzeilen"),
    ("UI_RAUM", "Menü, Raumnamen"), ("UI_OBJ", "Menü, Gegenstände und Klickflächen"), ("UI_ZIEL", "Menü, Ziele"),
    ("UI_NB", "Menü, Notizbuch und Einkaufszettel"), ("UI_ERR", "Menü, Errungenschaften"),
    ("UI_OPT", "Menü, Optionen und Hinweistafeln"), ("UI_RAETSEL", "Menü, Rätseltexte der Welten"),
    ("UI_STEUER", "Menü, Steuerhilfe und Tasten"), ("UI_SONST", "Menü, übrige Beschriftungen"),
])

# UI: ganze Sätze (Beschreibungen, Meldungen, Notizbuch-Einträge, Hilfetexte,
# Gesprächsoptionen) werden bewertet, reine Namen und Beschriftungen nur gezählt.
# Die Liste ist nach dem Lesen aller 1141 UI-Zeilen von Hand gesetzt; eine
# Regel über Satzzeichen trifft es nicht („Dr. Werbepause“, „M.U.T.T.I.“).
# Alle 104 Ziele (UI_ZIEL_) zählen als Notizbuch-Einträge und sind bewertet.
UI_SAETZE: set[str] = {
    # Notizbuch und Einkaufszettel
    "UI_NOTIZBUCH_LEER", "UI_NOTIZBUCH_LEER_REGELN", "UI_NOTIZBUCH_LEER_EINKAUF",
    "UI_NB_SATZUNG_1", "UI_NB_SATZUNG_2", "UI_NB_SATZUNG_3",
    "UI_NB_FAEHRE_1", "UI_NB_FAEHRE_2", "UI_NB_FAEHRE_3",
    "UI_EINKAUF_1", "UI_EINKAUF_2", "UI_EINKAUF_3", "UI_EINKAUF_4", "UI_EINKAUF_SOFA",
    "UI_W2_NB_DISKUS", "UI_W4_NB_COUCHMAGNET", "UI_W4_NB_GENREKETTE",
    # Errungenschaften (Beschreibung)
    "UI_ERR_EMPFANG_TEXT", "UI_ERR_ZIEGENFLUESTERER_TEXT", "UI_ERR_OHNE_PFOTE_1_TEXT",
    "UI_ERR_FUENFKAMPF_TEXT", "UI_ERR_OHNE_PFOTE_2_TEXT", "UI_ERR_DEJA_VU_TEXT",
    "UI_ERR_FREUND_0815_TEXT", "UI_ERR_OHNE_PFOTE_3_TEXT", "UI_ERR_ZAPP_MEISTER_TEXT",
    "UI_ERR_OHNE_PFOTE_4_TEXT", "UI_ERR_EINKAUFSLISTE_TEXT", "UI_ERR_NEUGIER_TEXT",
    "UI_ERR_WELT_GERETTET_TEXT",
    # Optionen, Hinweistafeln, Gesprächsoptionen
    "UI_TELEMETRIE_TITEL", "UI_TELEMETRIE_FRAGE", "UI_TELEMETRIE_DANKE", "UI_TELEMETRIE_AUS",
    "UI_EPILEPSIE", "UI_OPT_LIZENZEN_HILFE", "UI_OPT_UNTERTITEL_HILFE", "UI_OPT_FARBENBLIND_HILFE",
    "UI_OPT_RHYTHMUS_UEBERSPRINGEN_HILFE", "UI_OPT_HINWEISE_SOFORT_HILFE", "UI_OPT_MAUS_GEHT_IMMER",
    "UI_OPT_W2_BUER_HER_0650", "UI_OPT_W2_AGOR_GRI_0420",
    # Rätseltexte, Hauptmenü-Kanäle
    "UI_TASCHE_HILFE", "UI_KANAL_FORTSETZEN", "UI_KANAL_NEUES_SPIEL", "UI_KANAL_LADEN",
    "UI_KANAL_OPTIONEN", "UI_KANAL_BEENDEN", "UI_KANAL_ERRUNGENSCHAFTEN",
    "UI_W2_FLUSSKARTE_HILFE", "UI_W2_BAUSTEIN_KLINGELT", "UI_W2_BAUSTEIN_LEUCHTET",
    "UI_W2_BAUSTEIN_STIRBT", "UI_W2_BAUSTEIN_NIE_ALLE", "UI_W2_BAUSTEIN_KLEBT",
    "UI_W2_BAUSTEIN_SONNE", "UI_W2_BAUSTEIN_SCHREIBT", "UI_W2_BAUSTEIN_KLICKT", "UI_W2_BAUSTEIN_BLAU",
    "UI_W2_ANKLAGEN", "UI_W2_NOCHMAL", "UI_MS_HEBEL_HILFE", "UI_MS_RINGEN_HILFE",
    "UI_W3_CODE_WAHL_1", "UI_W3_CODE_WAHL_2", "UI_W4_GAST_MITNEHMEN", "UI_W4_FLIMMER_HUNGER",
    "UI_MS_BALKEN_HILFE", "UI_MS_TANZ_HILFE", "UI_MS_TANZ_EINZAEHLEN",
    "UI_FI_ZELDINA_OFEN", "UI_FI_ROBOTER_LUKE",
    # Steuerhilfe (Beschreibung in der Tabelle)
    "UI_STEUERHILFE_ZIEL", "UI_STEUERHILFE_HOTSPOTS", "UI_STEUERHILFE_HILFE", "UI_STEUERHILFE_AUSGANG",
    # Meldungen
    "UI_PFOTE_SCHLAEFT", "UI_AUSGANG_ANSEHEN", "UI_KEIN_SPIELSTAND", "UI_SPEICHERN_GLEICH",
    "UI_LADEN_NACH_SZENE", "UI_WELT_1_ENDE", "UI_WELT_2_ENDE", "UI_WELT_3_ENDE", "UI_DEMO_ENDE_TEXT",
    "UI_VERLAUF_LEER", "UI_MENUE_NEUES_SPIEL_SICHER", "UI_MENUE_HAUPTMENUE_SICHER",
    "UI_UEBERSCHREIBEN", "UI_LOESCHEN_WAEHLEN", "UI_LOESCHEN_SICHER",
}

# --------------------------------------------------------------------------
# Lesebefunde (Ergebnis des vollständigen Lesens). Felder: Schlüssel, Sprache,
# Regel der RAG-Pipeline, Stufe, Wortlaut-Ausschnitt.
# Stufe A = ändern empfohlen, B = bei ohnehin fälliger Aufnahme, C = vermerkt, lassen.
# --------------------------------------------------------------------------
BEFUNDE: list[tuple[str, str, int, str, str]] = [
    # Regel 4, unvertonter Erzähltext: Regie-Etikett mit Doppelpunkt und Stichwortliste
    ("ZS1_DACH_NAR_0010", "de", 4, "A", "Werbeblock: Milchglas, Kuh, leeres Preisschild, Blitz."),
    ("ZS2_DACH_NAR_0010", "de", 4, "A", "Werbeblock: Milchglas, Kuh, Preisschild, Blitz. Fünf Sekunden."),
    ("ZS3_DACH_NAR_0010", "de", 4, "A", "Werbeblock: Milchglas, Kuh, Preisschild, Blitz. Fünf Sekunden."),
    # Regel 1, Schlusssatz erklärt oder bewertet den Witz davor
    ("P0_WOHN_MAX_0365", "de", 1, "B", "Das erklärt einiges über den Empfang in diesem Haus."),
    ("P0_INV_MAX_0016", "de", 1, "B", "Das war es hoffentlich wert."),
    ("P0_DACH_MAX_1720", "de", 1, "B", "Bei Opa bleibt alles halb fertig, das ist sein Stil."),
    ("P0_DACH_MAX_0910", "de", 1, "B", "Ich will die Geschichte dazu gar nicht hören."),
    ("P0_DACH_MAX_0240", "de", 1, "C", "Opa hat ein ganz eigenes System."),
    ("P0_DACH_MAX_0210", "de", 1, "C", "Respekt."),
    ("P0_DACH_MAX_1635", "de", 1, "C", "Immerhin plant hier jemand voraus."),
    ("P0_DACH_MAX_1820", "de", 1, "C", "Das ist praktisch ein Gesetz."),
    ("P0_INV_MAX_0045", "de", 1, "C", "Er hat noch seinen Stolz."),
    ("P0_HINT_PIX_0330", "de", 1, "C", "So einfach ist das, und trotzdem musste ich es sagen."),
    ("ZS1_DACH_MAX_0315", "de", 1, "C", "Opa hat ein Talent für Ehrfurcht."),
    ("ZS1_DACH_MAX_0350", "de", 1, "C", "Sieht aus, als wär sie angekommen."),
    ("ZS3_DACH_PIX_0594_2", "de", 1, "C", "Sieben wären dort Verschwendung."),
    ("ZS3_DACH_PIX_0596_2", "de", 1, "C", "Du würdest also nichts Neues beitragen."),
    # Regel 2, Ankündigung oder Enthüllung nach Doppelpunkt
    ("SYS_WDH_MAX_0060", "de", 2, "C", "Spoiler: Es ist immer noch dasselbe."),
    ("ZS1_DACH_PIX_0550_2", "de", 2, "C", "Nur so viel:"),
    ("ZS3_DACH_PIX_0560_2", "de", 2, "C", "Ich sage nur: Sitcom-Familien."),
    ("P0_TREP_MAX_0115", "de", 2, "C", "Bei Opa heißt das: Lauf."),
    # Regel 3, „nicht X, sondern Y“ ohne dass jemand X behauptet hat
    ("ZS1_DACH_OPA_0160", "de", 3, "C", "nicht nach Laune, sondern nach Frequenz"),
    ("ZS1_DACH_PIX_0324", "de", 3, "C", "Ich sage das nicht als Drohung. Ich sage das als Vision."),
    ("ZS2_DACH_OPA_0130", "de", 3, "C", "Den riecht man nicht einfach, den atmet man ehrfürchtig ein!"),
    ("ZS2_DACH_PIX_0320", "de", 3, "C", "Ich zähle nicht laut mit, ich zähle leise, in mich hinein."),
    ("SYS_ERS_PIX_0240", "de", 3, "C", "Ich bin ein Kater, kein Schraubenzieher."),
    ("SYS_ERS_PIX_0150", "de", 3, "C", "Ich sage das nicht aus Eigennutz,"),
    # Regel 10, derselbe Bau am selben Gegenstand oder Zwilling in der Nähe
    ("P0_WOHN_MAX_0335", "de", 10, "B", "Seit wann, steht da leider nicht."),
    ("ZS1_DACH_MAX_0375", "de", 10, "B", "Ich setz mich da nicht rein."),
    ("SYS_PLA_MAX_0040", "de", 10, "B", "Ich hab alle lustigen Fragen gestellt."),
    ("P0_DACH_MAX_1835", "de", 10, "C", "Ich will nicht wissen, für wen das gedacht war."),
    ("P0_DACH_MAX_1730", "de", 10, "C", "Da komm ich nicht ran. Und"),
    ("P0_DACH_MAX_1705", "de", 10, "C", "Nadel angetippt,"),
    ("P0_INV_MAX_0090", "de", 10, "C", "Thunfisch in kaltem Tee."),
    ("ZS1_DACH_MAX_0478", "de", 10, "C", "ich will nicht schuld sein"),
    ("ZS2_DACH_MAX_0380", "de", 10, "C", "würde ich sagen: Küche."),
    ("ZS2_DACH_PIX_0590_2", "de", 10, "C", "Wo du hinfährst,"),
    ("ZS3_DACH_PIX_0598_2", "de", 10, "C", "Im Fernsehen fliegen nur Torten"),
    # Menütext, vager Oberbegriff (Regel 6, Einzelsignal)
    ("UI_W4_NB_GENREKETTE", "de", 6, "C", "Das verändert Dinge."),
    # nur englisch: Begriff und Ton (Regel 5 und 6, Einzelsignale)
    ("ZS1_DACH_PIX_0590", "en", 6, "C", "The glowing potion."),
    ("ZS3_DACH_MAX_0050", "en", 6, "C", "inside the telly"),
    ("UI_NOTIZBUCH_LEER", "en", 5, "C", "No outstanding goals at the moment."),
]

# Englischer Wortlaut an den Stellen mit Stufe A und B (Prüfung für 3c).
EN_WORTLAUT: OrderedDict[str, str] = OrderedDict([
    ("ZS1_DACH_NAR_0010", "Ad break: glass of milk, cow, blank price tag, flash. Five seconds, then static."),
    ("ZS2_DACH_NAR_0010", "Ad break: glass of milk, cow, price tag, flash. Five seconds."),
    ("ZS3_DACH_NAR_0010", "Ad break: glass of milk, cow, price tag, flash. Five seconds."),
    ("P0_WOHN_MAX_0365", "That explains a lot about the reception in this house."),
    ("P0_INV_MAX_0016", "I hope it was worth it."),
    ("P0_DACH_MAX_1720", "Everything stays half done at Grandpa's. It's his style."),
    ("P0_DACH_MAX_0910", "I really don't want to hear the story behind that."),
    ("P0_WOHN_MAX_0335", "Doesn't say since when, though."),
    ("ZS1_DACH_MAX_0375", "I'm not sitting in that."),
    ("SYS_PLA_MAX_0040", "I've asked all the fun questions."),
])

# Vorschläge der Notiz: Schlüssel -> (de, en); None = keine Änderung in dieser Sprache.
VORSCHLAEGE: OrderedDict[str, tuple[str | None, str | None]] = OrderedDict([
    ("ZS1_DACH_NAR_0010", (
        "Ein Milchglas erscheint, eine Kuh setzt an, das Preisschild ist leer. // Ein Blitz. Fünf Sekunden später ist nur noch Rauschen da.",
        "A glass of milk appears, a cow takes a breath, the price tag is blank. // A flash. Five seconds later there is only static.")),
    ("ZS2_DACH_NAR_0010", (
        "Wieder das Milchglas, die Kuh, das Preisschild, der Blitz. Fünf Sekunden.",
        "The glass of milk again, the cow, the price tag, the flash. Five seconds.")),
    ("ZS3_DACH_NAR_0010", (
        "Das Milchglas, die Kuh, das Preisschild, der Blitz. Fünf Sekunden, wie jedes Mal.",
        "The glass of milk, the cow, the price tag, the flash. Five seconds, same as every time.")),
    ("P0_WOHN_MAX_0365", (
        "Senkrecht drei: „Funknetz, vier Buchstaben“. Opa hat „NEIN“ eingetragen. Mit Kugelschreiber.",
        "Three down: \"Wireless network, four letters\". Grandpa wrote \"NOPE\". In pen.")),
    ("P0_INV_MAX_0016", (
        "Die Dose ist offen, und meine Bauchtasche riecht jetzt für immer nach Fisch. Ab heute laufen mir alle Katzen der Straße nach.",
        "The tin is open, and my hoodie pocket is going to smell of fish forever. From now on every cat in the street will follow me home.")),
    ("P0_DACH_MAX_1720", (
        "Hier was fertig bauen wäre respektlos. Wenn es danach funktioniert, erkennt Opa es nicht wieder.",
        "Finishing something here would be disrespectful. If it worked afterwards, Grandpa wouldn't recognise it.")),
    ("P0_DACH_MAX_0910", (
        "Ein ausgestopfter Fisch, und auf dem Schild darunter steht „Testpilot“. Die Landung muss hart gewesen sein.",
        "A stuffed fish, and the sign underneath says \"Test pilot\". The landing must have been rough.")),
    ("P0_WOHN_MAX_0335", (
        "Am Fuß klebt ein Zettel: „Nicht ausschalten. Wackelkontakt.“ Der Zettel ist schon ganz vergilbt. Die brennt seit vor meiner Geburt.",
        "There's a note stuck to the base: \"Don't switch off. Loose connection.\" The paper's gone yellow. It's been on since before I was born.")),
    ("ZS1_DACH_MAX_0375", (
        "Wer sich da reinsetzt, wacht in drei Jahren mit Bart auf und hat drei Staffeln verpasst.",
        "Anyone who sits in that wakes up three years later with a beard and three seasons missed.")),
    ("SYS_PLA_MAX_0040", (
        "Ich hab alle Fragen gestellt, die mir eingefallen sind. Die guten fallen mir immer erst unter der Dusche ein.",
        "I've asked every question I could think of. The good ones only ever come to me in the shower.")),
])

# Zählhilfen, die an einem Vorschlag anschlagen und nach Prüfung stehen bleiben.
# (Schlüssel, Sprache, Zählhilfe) -> Grund. Alles andere gilt als Auffälligkeit.
ERLAUBT: dict[tuple[str, str, str], str] = {
    ("ZS1_DACH_MAX_0375", "de", "Bauplan Sentenz Wer …"):
        "Satz des Originals; eine konkrete Vorhersage mit Pointe, keine Lebensweisheit",
}

BAUPLAENE: OrderedDict[str, list[str]] = OrderedDict([
    ("Erklär- oder Urteilssatz am Schluss", [
        "P0_WOHN_MAX_0365", "P0_INV_MAX_0016", "P0_DACH_MAX_1720", "P0_DACH_MAX_0910",
        "P0_DACH_MAX_0240", "P0_DACH_MAX_0210", "P0_DACH_MAX_1635", "P0_DACH_MAX_1820", "P0_INV_MAX_0045",
        "P0_HINT_PIX_0330", "ZS1_DACH_MAX_0315", "ZS1_DACH_MAX_0350", "ZS3_DACH_PIX_0594_2", "ZS3_DACH_PIX_0596_2"]),
    ("kein X, das ist Y / nicht X, sondern Y (enge Form)", [
        "ZS1_DACH_OPA_0160", "ZS1_DACH_PIX_0324", "ZS2_DACH_OPA_0130", "ZS2_DACH_PIX_0320",
        "SYS_ERS_PIX_0240", "SYS_ERS_PIX_0150"]),
    ("Benutzen-Erstzeile „Ich X nicht“, „Ich lass …“, „Da komm ich nicht ran“ (R5-TX-01)", [
        "P0_WOHN_MAX_0190", "P0_WOHN_MAX_0200", "P0_WOHN_MAX_0340", "P0_TREP_MAX_0160",
        "P0_DACH_MAX_0220", "P0_DACH_MAX_1630", "P0_DACH_MAX_1660", "P0_DACH_MAX_1690", "P0_DACH_MAX_1710",
        "P0_DACH_MAX_1730", "P0_DACH_MAX_1840", "ZS1_DACH_MAX_0478", "ZS1_DACH_MAX_0480"]),
    ("Benutzen-Zweitzeile „Ich hab (doch) …“ (R5-TX-01)", [
        "P0_WOHN_MAX_0195", "P0_WOHN_MAX_0205", "P0_WOHN_MAX_0345", "P0_TREP_MAX_0045", "P0_TREP_MAX_0055",
        "P0_TREP_MAX_0165", "P0_TREP_MAX_0185", "P0_DACH_MAX_1005", "P0_DACH_MAX_1625", "P0_DACH_MAX_1635",
        "P0_DACH_MAX_1645", "P0_DACH_MAX_1695", "P0_DACH_MAX_1715", "P0_DACH_MAX_1745"]),
    ("Zweitzeile als Partizip-Telegramm „X angetippt, und Y“", [
        "P0_DACH_MAX_1655", "P0_DACH_MAX_1675", "P0_DACH_MAX_1705", "P0_DACH_MAX_1725", "P0_DACH_MAX_1755"]),
    ("„Ich will (gar) nicht wissen/hören“", [
        "P0_DACH_MAX_0910", "P0_DACH_MAX_1630", "P0_DACH_MAX_1835"]),
    ("„Ich glaube, …“ als Schlusssatz", [
        "P0_WOHN_MAX_0175", "P0_WOHN_MAX_0315", "P0_TREP_MAX_0025", "P0_DACH_MAX_0222", "P0_DACH_MAX_0245",
        "P0_INV_MAX_0060", "ZS1_DACH_MAX_0180", "ZS3_DACH_MAX_0315", "SYS_WDH_MAX_0110"]),
    ("„Opa nennt das X“, „Pixel nennt es Y“ (Kleinere Formeln: nennen)", [
        "P0_TREP_MAX_0030", "P0_DACH_MAX_1755", "P0_INV_MAX_0030", "P0_HINT_PIX_0220", "P0_HINT_PIX_0220_2",
        "ZS1_DACH_MAX_0420"]),
    ("„Bei Opa …“ als Rahmen", [
        "P0_WOHN_MAX_0320", "P0_TREP_MAX_0115", "P0_TREP_MAX_0190_2", "P0_DACH_MAX_1720", "P0_INV_MAX_0040",
        "P0_INV_MAX_0055", "SYS_ERS_MAX_0130"]),
    ("„A oder B, und bei X ist das dasselbe / beides“ (Entweder-oder-Schluss, R5-TX-02)", [
        "P0_DACH_MAX_0620", "P0_INV_MAX_0072", "P0_INV_MAX_0055", "P0_DACH_MAX_0245", "P0_DACH_MAX_0213",
        "P0_DACH_MAX_1845", "P0_DACH_OPA_0440", "ZS1_DACH_PIX_0600_2"]),
    ("Superlativ-Bilanz", [
        "P0_DACH_MAX_0680", "P0_DACH_MAX_0840", "P0_DACH_PIX_0820", "P0_DACH_MAX_1665", "ZS1_DACH_MAX_0310"]),
    ("„Da/Hier hat jemand …“", [
        "P0_DACH_MAX_1635", "ZS2_DACH_MAX_0330", "ZS3_DACH_PIX_0340_2", "ZS3_DACH_PIX_0020_2"]),
    ("„X ist das/der Einzige …“", [
        "P0_DACH_OPA_1460", "P0_DACH_OPA_1340", "SYS_WDH_MAX_0160", "ZS3_DACH_MAX_0335"]),
    ("Pack-Kommentar mit Ortsrahmen (R5-TX-11)", [
        "ZS1_DACH_PIX_0590",
        "ZS2_DACH_PIX_0520_2", "ZS2_DACH_PIX_0560_2", "ZS2_DACH_PIX_0590_2", "ZS2_DACH_PIX_0570",
        "ZS2_DACH_PIX_0592", "ZS2_DACH_PIX_0594_2", "ZS2_DACH_PIX_0596",
        "ZS3_DACH_PIX_0520_2", "ZS3_DACH_PIX_0580_2", "ZS3_DACH_PIX_0560_2", "ZS3_DACH_PIX_0570_2",
        "ZS3_DACH_PIX_0591", "ZS3_DACH_PIX_0593", "ZS3_DACH_PIX_0598_2", "ZS3_DACH_PIX_0594", "ZS3_DACH_PIX_0597"]),
    ("„Ich sage nichts“ (Pixel, R5-TX-12)", [
        "ZS1_DACH_PIX_0140_2", "ZS1_DACH_PIX_0550", "ZS2_DACH_PIX_0390_2", "ZS3_DACH_PIX_0140_3",
        "ZS3_DACH_PIX_0210_2", "ZS3_DACH_PIX_0480_2"]),
    ("„Ein Kater …“ als Selbstauskunft (Pixel)", [
        "P0_DACH_PIX_0950", "ZS1_DACH_PIX_0140_2", "ZS1_DACH_PIX_0140_3", "ZS2_DACH_PIX_0395_2",
        "ZS3_DACH_PIX_0210_2", "ZS3_DACH_PIX_0320_2", "SYS_ERS_PIX_0240", "SYS_WDH_PIX_0060"]),
    ("„Ich kenne das von …“ (Pixel)", [
        "P0_DACH_PIX_1240", "ZS1_DACH_PIX_0355_2", "ZS1_DACH_PIX_0540_2"]),
    ("Das Ding macht es zurück", [
        "P0_TREP_MAX_0055", "P0_DACH_MAX_1685", "P0_INV_MAX_0045", "SYS_WDH_MAX_0030", "SYS_WDH_MAX_0180"]),
    ("Nachklapp „Adjektiv, aber X“ (Kleinere Formeln)", [
        "P0_DACH_MAX_1620", "SYS_WDH_MAX_0070", "SYS_PLA_MAX_0010", "ZS3_DACH_PIX_0550_2"]),
    ("Zwillinge über Räume hinweg", [
        "P0_TREP_MAX_0160", "P0_DACH_MAX_1730",
        "P0_DACH_MAX_1710", "ZS1_DACH_MAX_0375",
        "P0_DACH_MAX_1670", "ZS1_DACH_MAX_0478",
        "P0_DACH_MAX_1620", "P0_HINT_PIX_0230_2", "ZS2_DACH_PIX_0395_2",
        "P0_WOHN_MAX_0115", "P0_TREP_MAX_0050",
        "P0_DACH_MAX_0390", "P0_INV_MAX_0090",
        "ZS1_DACH_OPA_0462", "ZS1_DACH_MAX_0610",
        "P0_WOHN_MAX_0365", "P0_DACH_MAX_1690", "SYS_ERS_PIX_0240"]),
])

CLUSTER: list[tuple[str, str, list[str]]] = [
    ("P0_WOHN", "Stehlampe: zweimal „steht da leider nicht“", ["P0_WOHN_MAX_0335", "P0_WOHN_MAX_0340"]),
    ("P0_DACH", "Werkbank: dreimal „halb fertig“", ["P0_DACH_MAX_0980", "P0_DACH_MAX_0985", "P0_DACH_MAX_1720"]),
    ("P0_DACH", "„Ich will (gar) nicht wissen/hören“ an drei Gegenständen",
     ["P0_DACH_MAX_0910", "P0_DACH_MAX_1630", "P0_DACH_MAX_1835"]),
    ("P0_DACH", "fünf Zweitzeilen als Partizip-Telegramm",
     ["P0_DACH_MAX_1655", "P0_DACH_MAX_1675", "P0_DACH_MAX_1705", "P0_DACH_MAX_1725", "P0_DACH_MAX_1755"]),
    ("P0_INV", "Thunfisch im Tee: zweimal „schlimm“", ["P0_INV_MAX_0072", "P0_INV_MAX_0090"]),
    ("ZS1_DACH", "drei Zeilen mit „Ich X nicht“ als Anfang",
     ["ZS1_DACH_MAX_0375", "ZS1_DACH_MAX_0478", "ZS1_DACH_MAX_0480"]),
    ("ZS2_DACH", "Ei und Mehl: fünf Zeilen an zwei Klickflächen, eine Pointe",
     ["ZS2_DACH_MAX_0310", "ZS2_DACH_MAX_0315", "ZS2_DACH_PIX_0320", "ZS2_DACH_MAX_0380", "ZS2_DACH_PIX_0385"]),
    ("ZS2_DACH", "Pack-Kommentare mit Ortsrahmen",
     ["ZS2_DACH_PIX_0520_2", "ZS2_DACH_PIX_0560_2", "ZS2_DACH_PIX_0590_2", "ZS2_DACH_PIX_0570",
      "ZS2_DACH_PIX_0592", "ZS2_DACH_PIX_0594_2", "ZS2_DACH_PIX_0596"]),
    ("ZS3_DACH", "Pack-Kommentare mit Ortsrahmen",
     ["ZS3_DACH_PIX_0520_2", "ZS3_DACH_PIX_0580_2", "ZS3_DACH_PIX_0560_2", "ZS3_DACH_PIX_0570_2",
      "ZS3_DACH_PIX_0591", "ZS3_DACH_PIX_0593", "ZS3_DACH_PIX_0598_2", "ZS3_DACH_PIX_0594", "ZS3_DACH_PIX_0597"]),
    ("SYS_PLA", "Plauderzeilen: zweimal lustig gegen ernst", ["SYS_PLA_MAX_0010", "SYS_PLA_MAX_0040"]),
]


def zeilen_lesen() -> list[tuple[str, str, str]]:
    with CSV.open(encoding="utf-8", newline="") as f:
        return [(r["keys"], r["de"], r["en"]) for r in csv.DictReader(f) if r["keys"].startswith(PRAEFIXE)]


def teil(schluessel: str) -> str:
    return schluessel.split("_")[0]


def raum(schluessel: str) -> str:
    t = schluessel.split("_")
    if t[0] == "UI":
        return UI_GRUPPE.get(t[1], "UI_SONST")
    return f"{t[0]}_{t[1]}"


def figur(schluessel: str) -> str:
    t = schluessel.split("_")
    return "-" if t[0] == "UI" else t[2]


def vertont(schluessel: str) -> bool:
    """Alles außer Erzähltext (NAR) und Menütext (UI_) wird gesprochen."""
    return teil(schluessel) != "UI" and figur(schluessel) != "NAR"


def basis(schluessel: str) -> str:
    """Schlüssel ohne Blasen-Suffix (P0_DACH_PIX_0215_2 -> P0_DACH_PIX_0215)."""
    t = schluessel.split("_")
    if t[0] != "UI" and len(t) >= 5 and t[-1].isdigit() and len(t[-1]) == 1:
        return "_".join(t[:-1])
    return schluessel


def ist_satz(schluessel: str, de: str = "", en: str = "") -> bool:
    """Für UI_: ganzer Satz oder Notizbuch-Eintrag (bewertet) oder Name/Beschriftung (nur gezählt)."""
    if teil(schluessel) != "UI":
        return True
    return schluessel in UI_SAETZE or raum(schluessel) == "UI_ZIEL"


def katalog(text: str, sprache: str) -> list[str]:
    muster = _AI_TELLS_EN if sprache == "en" else _AI_TELLS
    namen = _AI_TELLS_EN_NAMEN if sprache == "en" else _AI_TELLS_NAMEN
    treffer = []
    for p, n in zip(muster, namen):
        treffer += [n] * len(p.findall(text))
    return treffer


_KURZ = re.compile(r"\b\w+(?:n't|'ll|'re|'ve|'m|'d)\b|\b(?:it|that|he|she|there|what|who|here|let)'s\b", re.IGNORECASE)


def zusatz_pz(zeilen: list[tuple[str, str, str]]) -> None:
    """Zeichen, Längen, Figurenwörter und Prüfung der eigenen Vorschläge."""
    idx = {k: (de, en) for k, de, en in zeilen}
    print()
    print("Zeichen und Längen je Teil:")
    for t in TEILE:
        zs = [z for z in zeilen if teil(z[0]) == t]
        print(f"  {t}: de „ {sum(de.count('„') for _, de, _ in zs)}, de “ {sum(de.count('“') for _, de, _ in zs)}, "
              f"de gerade \" {sum(de.count(chr(34)) for _, de, _ in zs)}, "
              f"en gerade \" {sum(en.count(chr(34)) for _, _, en in zs)}, "
              f"en typografisch {sum(len(re.findall('[“”„]', en)) for _, _, en in zs)}; "
              f"Gedankenstriche de {sum(len(re.findall('[—–]', de)) for _, de, _ in zs)}, "
              f"en {sum(len(re.findall('[—–]', en)) for _, _, en in zs)}; "
              f"über 140 Zeichen de {sum(1 for _, de, _ in zs if len(de) > 140)}, "
              f"en {sum(1 for _, _, en in zs if len(en) > 140)}; "
              f"leer de {sum(1 for _, de, _ in zs if not de.strip())}, en {sum(1 for _, _, en in zs if not en.strip())}")
    pix = [k for k, _, _ in zeilen if figur(k) == "PIX"]
    pix_kurz = [k for k, _, en in zeilen if figur(k) == "PIX" and _KURZ.search(en)]
    print(f"  Pixel-Zeilen: {len(pix)}; englisch mit Kurzform: {len(pix_kurz)} {pix_kurz}")

    print()
    print("Figurenwörter und Satzanfänge (kein Befund, nur gezählt), je Teil:")
    for name, rx in (
        ("und zwar", r"\bund zwar\b"),
        ("offenbar", r"\boffenbar\b"),
        ("immerhin", r"\b[Ii]mmerhin\b"),
        ("ziemlich sicher", r"\bziemlich sicher\b"),
        ("seit ich denken kann", r"\bseit ich denken kann\b"),
        ("Sogar/Selbst (Wort)", r"\b(?:[Ss]ogar|Selbst (?:der|die|das|den|dem|ein\w*))\b"),
        ("Zeile beginnt mit „Ich … nicht/kein“ (erster Satz)", r"^Ich [^.!?]{0,60}\b(?:nicht|kein\w*|nie)\b[^.!?]*[.!?]"),
        ("Zeile beginnt mit „Ich hab“", r"^Ich hab\b"),
        ("entweder", r"\b[Ee]ntweder\b"),
        ("beides / dasselbe", r"\b(?:beides|dasselbe|von beiden|von beidem)\b"),
        ("Wo du hinfährst", r"\bWo du hinfährst\b"),
        ("Im Fernsehen", r"\bIm Fernsehen\b"),
        ("Ich sage nicht(s)", r"\b[Ii]ch sage nichts?\b|\b[Ii]ch schweige\b"),
        ("nennen", r"\bnenn(?:e|t|en) (?:das|ich|man|es|ihn|sie)\b|\bnennt man\b|\bnenne ich\b"),
        ("Bei Opa / Bei deinem Großvater", r"\b[Bb]ei (?:Opa|deinem Großvater)\b"),
        ("Doppelpunkt ohne Zitat danach", r":(?! ?[„\"])"),
    ):
        p = re.compile(rx)
        teile_z = []
        for t in TEILE:
            tr = [k for k, de, en in zeilen if teil(k) == t and ist_satz(k, de, en) and p.search(de)]
            if tr:
                fig = Counter(figur(k) for k in tr)
                teile_z.append(f"{t} {len(tr)} ({', '.join(f'{f} {n}' for f, n in fig.most_common(4))})")
        print(f"  {name}: " + ("; ".join(teile_z) if teile_z else "0"))

    print()
    fehler = 0
    for k, wort in EN_WORTLAUT.items():
        if k not in idx or wort not in idx[k][1]:
            print(f"FEHLER EN-Wortlaut: {k}: {wort}")
            fehler += 1
    print(f"Englischer Wortlaut: {len(EN_WORTLAUT)} geprüft, Prüffehler: {fehler}")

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
            if figur(k) == "PIX" and sp == "en" and _KURZ.search(v):
                zh.append("Pixel-Kurzform")
            alt = idx[k][0 if sp == "de" else 1]
            grenze = 140 if teil(k) != "UI" else max(140, len(alt))
            erl = [n for n in zh if (k, sp, n) in ERLAUBT]
            zh = [n for n in zh if (k, sp, n) not in ERLAUBT]
            marke = "" if (lang <= grenze and not tr and not zh) else "  <-- PRÜFEN"
            if erl:
                marke += "  (geprüft, bleibt: " + "; ".join(f"{n}: {ERLAUBT[(k, sp, n)]}" for n in erl) + ")"
            if "PRÜFEN" in marke:
                fehler += 1
            print(f"  {k} {sp}: {len(blasen)} Blase(n), längste {lang} (Original {len(alt)}), Katalog {tr or 0}, Zählhilfen {zh or 0}{marke}")
    print(f"Vorschläge: {len(VORSCHLAEGE)} Zeilen, Auffälligkeiten: {fehler}")


def lesebefunde(zeilen: list[tuple[str, str, str]], je_raum: OrderedDict[str, list]) -> None:
    idx = {k: (de, en) for k, de, en in zeilen}
    fehler = 0
    doppelt = [k for k, n in Counter((b[0], b[1], b[2]) for b in BEFUNDE).items() if n > 1]
    if doppelt:
        print(f"FEHLER: Befund doppelt: {doppelt}")
        fehler += 1
    for k, sp, _r, _st, wort in BEFUNDE:
        if k not in idx or wort not in idx[k][0 if sp == "de" else 1]:
            print(f"FEHLER Befund: {k} ({sp}) Wortlaut nicht gefunden: {wort}")
            fehler += 1
    for name, keys in BAUPLAENE.items():
        for k in keys:
            if k not in idx:
                print(f"FEHLER Bauplan {name}: {k} fehlt")
                fehler += 1
        if len(set(keys)) != len(keys):
            print(f"FEHLER Bauplan {name}: Schlüssel doppelt")
            fehler += 1
    for r, name, keys in CLUSTER:
        for k in keys:
            if k not in idx:
                print(f"FEHLER Cluster {name}: {k} fehlt")
                fehler += 1
    for k in sorted(UI_SAETZE):
        if k not in idx:
            print(f"FEHLER UI_SAETZE: {k} fehlt")
            fehler += 1
    print()
    print(f"Lesebefunde: {len(BEFUNDE)} Einträge, {len({b[0] for b in BEFUNDE})} Zeilen, Prüffehler: {fehler}")
    print("Regel | A | B | C | gesamt | de | en")
    for regel in sorted({b[2] for b in BEFUNDE}):
        bs = [b for b in BEFUNDE if b[2] == regel]
        z = Counter(b[3] for b in bs)
        sp = Counter(b[1] for b in bs)
        print(f"{regel} | {z['A']} | {z['B']} | {z['C']} | {len(bs)} | {sp['de']} | {sp['en']}")
    z = Counter(b[3] for b in BEFUNDE)
    print(f"alle | {z['A']} | {z['B']} | {z['C']} | {len(BEFUNDE)}")
    print()
    print("Je Teil: Regel x Stufe (Einträge)")
    for t in TEILE:
        bs = [b for b in BEFUNDE if teil(b[0]) == t]
        z = Counter((b[2], b[3]) for b in bs)
        print(f"  {t}: " + (", ".join(f"R{r}{s} {n}" for (r, s), n in sorted(z.items())) or "0")
              + f"; nur en: {sum(1 for b in bs if b[1] == 'en')}")
    print()
    va = sorted({b[0] for b in BEFUNDE if b[3] == "A" and vertont(b[0])})
    vb = sorted({b[0] for b in BEFUNDE if b[3] == "B" and vertont(b[0])} - set(va))
    ua = sorted({b[0] for b in BEFUNDE if b[3] in "AB" and not vertont(b[0])})
    print(f"Vertonte Zeilen mit Stufe A: {len(va)}; mit Stufe B: {len(vb)}; unvertont (NAR, UI) mit A oder B: {len(ua)}")
    for t in TEILE:
        print(f"  {t}: A {sum(1 for k in va if teil(k) == t)}, B {sum(1 for k in vb if teil(k) == t)}, "
              f"unvertont {sum(1 for k in ua if teil(k) == t)}")
    nur_en_a = sorted({b[0] for b in BEFUNDE if b[3] == "A" and b[1] == "en" and vertont(b[0])}
                      - {b[0] for b in BEFUNDE if b[1] == "de" and b[3] in "AB"})
    nur_en_b = sorted({b[0] for b in BEFUNDE if b[3] == "B" and b[1] == "en" and vertont(b[0])}
                      - {b[0] for b in BEFUNDE if b[1] == "de" and b[3] in "AB"})
    print(f"  davon nur englisch neu aufzunehmen: A {len(nur_en_a)}, B {len(nur_en_b)}")
    print()
    print("Bereich | Zeilen | stark (Regel 1-4) A+B | stark vermerkt C | Regel 10 | Cluster")
    ges = Counter()
    for r, zs in je_raum.items():
        ab = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] <= 4 and b[3] in "AB")
        c = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] <= 4 and b[3] == "C")
        r10 = sum(1 for b in BEFUNDE if raum(b[0]) == r and b[2] == 10)
        cl = sum(1 for c_ in CLUSTER if c_[0] == r)
        ges.update(ab=ab, c=c, r10=r10, cl=cl)
        print(f"{r} | {len(zs)} | {ab} | {c} | {r10} | {cl}")
    print(f"gesamt | {sum(len(v) for v in je_raum.values())} | {ges['ab']} | {ges['c']} | {ges['r10']} | {ges['cl']}")
    print()
    print("Baupläne (Schlüssellisten aus dem Lesen):")
    for name, keys in BAUPLAENE.items():
        je = Counter(teil(k) for k in keys)
        fig = Counter(figur(k) for k in keys)
        print(f"  {name}: {len(keys)} ({', '.join(f'{r} {n}' for r, n in je.items())}; "
              f"{', '.join(f'{f} {n}' for f, n in fig.items())})")
    alle = {k for keys in BAUPLAENE.values() for k in keys} | {b[0] for b in BEFUNDE if b[1] == "de"}
    for fg in ("MAX", "PIX", "OPA", "OMA"):
        f_alle = [k for k, _, _ in zeilen if figur(k) == fg]
        f_bau = [k for k in f_alle if k in alle]
        if f_alle:
            print(f"  {fg}-Zeilen gesamt: {len(f_alle)}; davon in mindestens einem Bauplan oder Befund: {len(f_bau)} "
                  f"({100 * len(f_bau) / len(f_alle):.1f} %)")
    for t in TEILE:
        je_fig = Counter(figur(k) for k, _, _ in zeilen if teil(k) == t)
        print(f"  Zeilen je Figur {t}: " + ", ".join(f"{f} {n}" for f, n in je_fig.most_common()))


# Anführungen in der Notiz, die kein Spieltext sind: Namen von Bauplänen, Urteilswörter,
# Wörter aus den Regeln, Zitate aus älteren Berichten und zwei Vorschläge im Fließtext.
KEINE_SPIELZITATE = {
    "nicht X, sondern Y", "not X, but Y", "gering", "gering bis mittel", "Ich X nicht", "Ich hab (doch)",
    "die zehn schwächsten", "Stark", "seit wann", "X angetippt, und Y", "Ich will (gar) nicht wissen/hören",
    "Opa nennt das X", "Pixel nennt es Y", "A nennt es X, B nennt es Y",
    "A oder B, und bei X ist das dasselbe / beides", "Da/Hier hat jemand", "X ist das/der Einzige",
    "Ein Kater hat / muss / hält", "Adjektiv, aber X", "Entschieden", "Etikett mit Doppelpunkt",
    "Erklärung nach dem Witz",
    "Dagegen kommt er nicht an.", "screw itself",          # Wortlaut vom 21.11., heute nicht mehr im Spiel
    "Das verwandelt Gegenstände.", "Nothing open right now.",  # eigene Vorschläge im Fließtext
}


def notiz_pruefen(pfad: str) -> None:
    """Schlüssel und Zitate der Notiz gegen die ganze CSV prüfen (auch Schlüssel anderer Teile)."""
    with CSV.open(encoding="utf-8", newline="") as f:
        alle = {r["keys"]: (r["de"], r["en"]) for r in csv.DictReader(f)}
    text = Path(pfad).read_text(encoding="utf-8")
    de_alles = "\n".join(v[0] for v in alle.values())
    en_alles = "\n".join(v[1] for v in alle.values())
    eigene = "\n".join(x for v in VORSCHLAEGE.values() for x in v if x).replace(" // ", "\n")
    fehler = 0
    schluessel = set(re.findall(r"`((?:P0|ZS[123]|SYS|UI|FI|W[1-4])_[A-Z0-9_]+)`", text))
    for k in sorted(schluessel):
        if k not in alle and k not in BEREICH_NAMEN:
            print(f"FEHLER Notiz: Schlüssel fehlt in der CSV: {k}")
            fehler += 1
    zitate = 0
    for z in re.findall(r"„([^„“]+)“", text):
        stueck = [t.strip() for t in re.split(r"\s*(?:…|\.\.\.)\s*", z) if t.strip()]
        zitate += 1
        for t in stueck:
            if t not in de_alles and t not in eigene and t not in text.split("## 1.")[0] and t not in KEINE_SPIELZITATE:
                print(f"HINWEIS Notiz: deutsches Zitat nicht wörtlich in der CSV: {t}")
                fehler += 1
    for z in re.findall(r"\"([^\"\n]+)\"", text):
        stueck = [t.strip() for t in re.split(r"\s*(?:…|\.\.\.)\s*", z) if t.strip()]
        zitate += 1
        for t in stueck:
            if t not in en_alles and t not in eigene and t not in KEINE_SPIELZITATE:
                print(f"HINWEIS Notiz: englisches Zitat nicht wörtlich in der CSV: {t}")
                fehler += 1
    print(f"Notiz: {len(schluessel)} Schlüssel, {zitate} Zitate geprüft, offene Hinweise: {fehler}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--notiz", metavar="DATEI", help="Schlüssel und Zitate der Notiz gegen die CSV prüfen")
    ap.add_argument("--lesen", metavar="ORDNER", help="je Bereich eine Textdatei schreiben")
    ap.add_argument("--ids", action="store_true", help="Treffer mit Schlüssel und Wortlaut")
    ap.add_argument("--suche", nargs=2, metavar=("SPRACHE", "REGEX"), help="freie Suche (de|en)")
    ap.add_argument("--wortlaut", nargs="+", metavar="SCHLUESSEL", help="Zeilen wörtlich ausgeben")
    a = ap.parse_args()

    if a.notiz:
        notiz_pruefen(a.notiz)
        return

    zeilen = zeilen_lesen()
    je_raum: OrderedDict[str, list[tuple[str, str, str]]] = OrderedDict((r, []) for r in BEREICH_NAMEN)
    for z in zeilen:
        je_raum.setdefault(raum(z[0]), []).append(z)

    if a.wortlaut:
        idx = {k: (de, en) for k, de, en in zeilen}
        for k in a.wortlaut:
            de, en = idx.get(k, ("FEHLT", "FEHLT"))
            print(f"{k}\n  de: {de}\n  en: {en}")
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
                    marke = "" if teil(k) != "UI" else ("  [Satz]" if ist_satz(k, de, en) else "  [Name]")
                    f.write(f"{k}{marke}\n  de: {de}\n  en: {en}\n")
            print(f"{r}: {len(zs)} Zeilen -> {ziel / (r + '.txt')}")
        print(f"gesamt: {len(zeilen)}")
        return

    print(f"Zeilen gesamt: {len(zeilen)}; Bereiche: {len(je_raum)}")
    print("Je Teil: " + ", ".join(f"{t} {sum(1 for z in zeilen if teil(z[0]) == t)}" for t in TEILE))
    print()
    print("Bereich | Zeilen | davon NAR | bewertet (Sätze) | nur gezählt (Namen) | Katalog de | Katalog en | Absätze >= Schwelle de | en")
    ges = Counter()
    funde: list[str] = []
    for r, zs in je_raum.items():
        nar = sum(1 for k, _, _ in zs if figur(k) == "NAR")
        saetze = sum(1 for k, de, en in zs if ist_satz(k, de, en))
        kd = ke = 0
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
        print(f"{r} | {len(zs)} | {nar} | {saetze} | {len(zs) - saetze} | {kd} | {ke} | {sd} | {se}")
        ges.update(zeilen=len(zs), nar=nar, saetze=saetze, kd=kd, ke=ke, sd=sd, se=se)
    print(f"gesamt | {ges['zeilen']} | {ges['nar']} | {ges['saetze']} | {ges['zeilen'] - ges['saetze']} | "
          f"{ges['kd']} | {ges['ke']} | {ges['sd']} | {ges['se']}")
    print()
    print("Katalog-Treffer mit Schlüssel:")
    for f in funde:
        print("  " + f)

    for sp, zus in (("de", ZUSATZ_DE), ("en", ZUSATZ_EN)):
        print()
        print(f"Zusätzliche Zählhilfen ({sp}), Zeilen mit Treffer (nur bewertete Zeilen):")
        for name, p in zus.items():
            tr = [(k, de if sp == "de" else en) for k, de, en in zeilen
                  if ist_satz(k, de, en) and p.search(de if sp == "de" else en)]
            je = Counter(teil(k) for k, _ in tr)
            vert = ", ".join(f"{r} {n}" for r, n in je.items())
            print(f"  {name}: {len(tr)}" + (f" ({vert})" if tr else ""))
            if a.ids:
                for k, t in tr:
                    print(f"      {k}\t{t}")

    zusatz_pz(zeilen)
    lesebefunde(zeilen, je_raum)


if __name__ == "__main__":
    main()
