#!/usr/bin/env python3
"""KI-Klang-Prüfung der Finale-Zeilen (FI_) mit dem Musterkatalog der RAG-Pipeline 2.0.

Die regulären Ausdrücke sind wörtlich aus
rag-pipeline-2.0/ragpipe/profiles/academic/agents.py kopiert
(STIFF_STARTERS Z. 863-866, _AI_TELLS / _AI_TELLS_EN Z. 2083-2128).
Das Paket wird nicht importiert.

Aufruf:
  python3 hz_fi.py --auszug /tmp/hz-fi   schreibt je Abschnitt eine Textdatei
  python3 hz_fi.py                       Zählung und Katalogtreffer je Abschnitt
  python3 hz_fi.py --lesemuster          eigene Zählungen zu den Regeln 1 bis 10 (nicht aus dem Katalog)
  python3 hz_fi.py --vorschlaege         Katalog und Lesemuster über die Textvorschläge (Bericht und diese Notiz)
  python3 hz_fi.py --text datei.txt      Katalog über freie Zeilen (eine je Zeile, "de<TAB>…" oder "en<TAB>…")

Der Katalog (Teil 1) ist der Maßstab der Pipeline. Die Lesemuster (Teil 2) sind
Suchhilfen für das, was beim Lesen aufgefallen ist; sie zählen auch harmlose Treffer.
"""
import argparse
import csv
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[4]
CSV = WURZEL / "game" / "lokalisierung" / "texte.csv"

STIFF_STARTERS = (
    "Darüber hinaus", "Zudem", "Überdies", "Ferner", "Des Weiteren", "Folglich",
    "Infolgedessen", "Hinsichtlich", "Ergänzend", "Zusammenfassend lässt sich",
)
_AI_TELLS = [
    ("nicht nur … sondern auch", re.compile(r"\bnicht nur\b[^.!?]{0,120}\bsondern auch\b", re.IGNORECASE)),
    ("nicht X, sondern", re.compile(r"\bnicht (?!nur\b)(?:etwa |bloß |einfach )?\w+(?: \w+)?, sondern\b", re.IGNORECASE)),
    ("hängt zusammen mit", re.compile(r"\b(?:hängt|hängen) (?:eng )?(?:zusammen mit|mit \w+ zusammen)|\bin (?:enger )?Verbindung mit\b"
               r"|\bsteh(?:t|en) in (?:einem |engem )?Zusammenhang mit\b", re.IGNORECASE)),
    (", was zeigt, dass", re.compile(r",\s*was (?:unterstreicht|verdeutlicht|zeigt|belegt|betont), dass\b", re.IGNORECASE)),
    ("Es zeigt sich", re.compile(r"(?:^|(?<=[.!?]\s))(?:Hier zeigt sich|Es zeigt sich|Es wird deutlich|Deutlich wird)\b")),
    ("steifer Satzanfang", re.compile(r"(?:^|(?<=[.!?]\s))(?:" + "|".join(STIFF_STARTERS) + r")\b")),
    ("im Kern / Schauen wir uns", re.compile(r"\b(?:im Kern|was wirklich zählt|wird zur Falle|Schauen wir uns)\b", re.IGNORECASE)),
    ("fungiert/dient als", re.compile(r"\b(?:fungiert|dient) als\b|\bweist eine [^.!?\n]{1,40} auf\b", re.IGNORECASE)),
    ("KI-Wort", re.compile(r"\b(?:bahnbrechend|facettenreich|nahtlos|vielschichtig|ganzheitlich|dynamische Landschaft)\w*\b", re.IGNORECASE)),
    ("Doppelpunkt-Enthüllung", re.compile(r"(?:^|(?<=[.!?]\s))(?:(?:Das|Der|Die) (?:Ergebnis|Haken|Folge|Konsequenz|Pointe|Kehrseite|Antwort|Lösung|Botschaft)|Kurz gesagt|Unterm Strich):")),
    ("angehängte Deutung", re.compile(r",\s*(?:was|wodurch|womit) (?:die |deren )?(?:Bedeutung|Relevanz|Wichtigkeit)\b[^.!?]{0,60}"
               r"\b(?:unterstreicht|verdeutlicht|hervorhebt)|,\s*wodurch deutlich wird\b", re.IGNORECASE)),
    ("gewinnt an Bedeutung / spricht für sich", re.compile(r"\b(?:gewinnt|gewinnen) (?:zunehmend |immer mehr )?an (?:Bedeutung|Relevanz)\b"
               r"|\bspricht für sich\b", re.IGNORECASE)),
]
AI_TELL_THRESHOLD = 2

STIFF_STARTERS_EN = (
    "Furthermore", "Moreover", "Additionally", "In addition", "Consequently", "Thus",
    "Hence", "Notably", "Overall", "In conclusion", "In this context",
)
_AI_TELLS_EN = [
    ("not only … but also", re.compile(r"\bnot only\b[^.!?]{0,120}\bbut also\b", re.IGNORECASE)),
    ("not X, but", re.compile(r"\bnot (?:just |merely |simply )?\w+(?: \w+)?, but\b", re.IGNORECASE)),
    ("is linked to", re.compile(r"\b(?:is|are) (?:closely )?(?:linked|connected|related) to\b|\bin connection with\b", re.IGNORECASE)),
    (", which shows", re.compile(r",\s*which (?:underscores|highlights|demonstrates|shows|illustrates)\b", re.IGNORECASE)),
    ("it is important to note", re.compile(r"\b(?:it is (?:important|worth|crucial) to (?:note|emphasi[sz]e|mention)|it should be (?:noted|emphasi[sz]ed))\b", re.IGNORECASE)),
    ("stiff starter", re.compile(r"(?:^|(?<=[.!?]\s))(?:" + "|".join(STIFF_STARTERS_EN) + r")\b")),
    ("at its core / delve", re.compile(r"\b(?:at its core|what truly matters|in today's (?:world|society)|let us (?:look|examine)|delves? into)\b", re.IGNORECASE)),
    ("serves as / key role", re.compile(r"\b(?:serves|acts|functions) as\b|\bplays? an? (?:crucial|pivotal|key|vital|important) role\b", re.IGNORECASE)),
    ("AI word", re.compile(r"\b(?:groundbreaking|multifaceted|seamless\w*|holistic|tapestry|dynamic landscape|ever-evolving)\b", re.IGNORECASE)),
    ("colon reveal", re.compile(r"(?:^|(?<=[.!?]\s))(?:The (?:result|catch|upshot|takeaway|answer|bottom line|kicker)|In short|Here's the thing):")),
    ("tacked-on interpretation", re.compile(r",\s*(?:highlighting|underscoring|emphasi[sz]ing|showcasing|reflecting) (?:the |its |their )?"
               r"(?:importance|significance|relevance|need|role)\b", re.IGNORECASE)),
    ("gaining importance / speaks for itself", re.compile(r"\b(?:is|are) gaining (?:increasing |growing )?(?:importance|relevance|attention)\b"
               r"|\bspeaks for itself\b", re.IGNORECASE)),
]

# Zusatzzählungen (nicht aus dem Katalog, aber aus den Regeln 8 und 9 der Pipeline):
STRICH = re.compile(r"\s[—–]\s|\w[—–]\w|[—–]")
ANF_DE_FALSCH = re.compile(r'["“”](?![^„]*“)')  # nur grobe Zählung gerader Zeichen
GERADE = re.compile(r'"')


def treffer(text, sprache):
    muster = _AI_TELLS_EN if sprache == "en" else _AI_TELLS
    out = []
    for name, rx in muster:
        for m in rx.finditer(text):
            out.append((name, m.group(0)))
    return out


def lade():
    """Liefert [(schluessel, de, en)] aller FI_-Blasen in Dateireihenfolge."""
    zeilen = []
    with open(CSV, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            k = r["keys"]
            if k.startswith("FI_"):
                zeilen.append((k, r["de"], r["en"]))
    return zeilen


def abschnitt(k):
    return k.split("_")[1]


def figur(k):
    return k.split("_")[2]


def stamm(k):
    """Schlüssel ohne Blasen-Suffix: FI_AUFL_MAX_0295_2 -> FI_AUFL_MAX_0295."""
    t = k.split("_")
    if len(t) >= 5 and t[-1].isdigit() and len(t[-1]) == 1:
        return "_".join(t[:-1])
    return k


# --------------------------------------------------------------------------
# Teil 2: Lesemuster (eigene Suchhilfen zu den Regeln, NICHT aus dem Katalog)
# --------------------------------------------------------------------------
SATZ = re.compile(r"(?<=[.!?…])\s+")

LESE_DE = OrderedDict([
    ("R1 Etikett-Schluss „Das ist/war/zählt/klang …“ (nicht erster Satz)", r"(?<=[.!?…] )Das (?:ist|war|sind|zählt|klang)\b"),
    ("R1/R10 „Fehlt nur (noch) …“", r"\bFehlt nur\b"),
    ("R1 „Freiwillig.“ als Einwortsatz", r"(?<=[.!?] )Freiwillig\."),
    ("R1 Sentenz mit „man“ als letzter Satz", r"(?<=[.!?] )Man [^.!?]{3,80}\.$"),
    ("R2 Floskel-Anhang (will etwas heißen / sei betont / nebenbei bemerkt / genauer gesagt / ehrlich gesagt)", r"will etwas heißen|sei betont|nebenbei bemerkt|genauer gesagt|[Ee]hrlich gesagt"),
    ("R2 Doppelpunkt im Satz (alle, auch Aufzählung und Zitat)", r":\s"),
    ("R3 „kein X, das ist Y“ / „Kein X, kein Y, nur Z“", r"[Dd]as ist kein[^.!?]{2,40}, das ist|\bKein[e]? [^.!?,]{2,30}, kein[e]? [^.!?,]{2,30}, nur\b"),
    ("R3 „Ich sage das nicht als X. Ich sage es …“", r"Ich sage das nicht als"),
    ("R3/Stimme Selbstkorrektur „… nicht. Doch“", r"(?<=[.!?] )Doch[.,]"),
    ("R4 Regiewort im Erzähltext (Schnitt, Schwarzblende, Der Spieler, Foto N:, Unterschrift:)", r"\bSchnitt\b|Schwarzblende|Der Spieler\b|\bFoto \d:|Unterschrift:"),
    ("R4 nummerierte Welt im Sprechtext („Welt 2“)", r"\bWelt [1-4]\b"),
    ("R4 Rückschau Pixel („Ich habe es … gesagt“, „Ich hab's gewusst“, „der Einzige“, „war richtig“, „schon einmal … gesagt“)", r"Ich habe es (?:dir )?[^.!?]{0,40}gesagt|Ich hab's gewusst|der Einzige|war richtig|schon einmal (?:laut )?gesagt"),
    ("R4/R10 Satzanfang „Deshalb“", r"(?:^|(?<=[.!?] ))(?:Und d|D)eshalb\b"),
    ("R10 Spielevergleich (Endgegner, Quest, Dungeon, Lebensleiste, zweite Phase, Tutorial, Bug, Feature, Endkampf, Pause-Taste)", r"Endgegner|\bQuest\b|Dungeon|Lebensleiste|zweite Phase|Tutorial|\bBug\b|Feature|Endkampf|Pause-Taste"),
    ("R10 nachgeschobenes Präpositional-Fragment („… Mit Teig.“, höchstens vier Wörter)", r"(?<=[.!?…] )(?:Mit|Ohne|Auf|Aus|Für|Bei|Nach|Durch|Zum|Im|In|Vor|Von|Seit|Bis|Unter|Über) (?:[^\s.!?]+ ?){1,3}[.!]"),
    ("R10 „Opa sagt … Oma sagt …“", r"Opa sagt[^.!?]*[.!?] Oma sagt"),
    ("R10 „X nennt das/es/so etwas Y“", r"\bnenn(?:e|t|en)? (?:das|es|so (?:et)?was)\b|\bnennt man so etwas\b"),
    ("Wort „freiwillig“", r"[Ff]reiwillig"),
    ("R6 Pixel „dein Opa“", r"\b[Dd]ein(?:en|em|es)? Opas?\b"),
    ("R6 Pixel „dein Großvater“", r"\b[Dd]ein(?:en|em|es)? Großvaters?\b"),
    ("R8 Gedankenstrich (— oder –)", r"[—–]"),
    ("R9 gerades Anführungszeichen im deutschen Text", r'"'),
    ("R9 deutsches Anführungszeichen „", r"„"),
])
LESE_EN = OrderedDict([
    ("R1 label closer “That's/That is/That was …” (not first sentence)", r"(?<=[.!?…] )(?:That's|That is|That was|That counts)\b"),
    ("R1/R10 “All it needs / All that's missing”", r"All it needs|All that's missing"),
    ("R1 “Voluntarily.”", r"(?<=[.!?] )Voluntarily\."),
    ("R2 filler tail (that is saying something / let it be stressed / incidentally / to be exact / honestly)", r"saying something|let it be stressed|incidentally|to be exact|[Hh]onestly|[Ff]rankly|to be honest"),
    ("R3 “not a X, that's a Y” / “No X, no Y, just Z”", r"[Tt]hat's not an? [^.!?]{2,40}, that's|\bNo [^.!?,]{2,30}, no [^.!?,]{2,30}, just\b"),
    ("R3 “I am not saying that as X. I am saying …”", r"not sa(?:y|ying) that as"),
    ("R3/voice self-correction “Actually, …” / “Oh, I just did”", r"(?<=[.!?] )Actually,|Oh, I just did"),
    ("R4 stage word in narrator text (Cut, Fade to black, The player, Photo N:, Caption:)", r"\bCut\b|Fade to black|The player\b|\bPhoto \d:|Caption:"),
    ("R4 numbered world in speech (“World 2”)", r"\bWorld [1-4]\b"),
    ("R4/R10 sentence start “That's why / That is why”", r"(?:^|(?<=[.!?] ))(?:And t|T)hat(?:'s| is) why\b"),
    ("R10 game comparison (final boss, quest, dungeon, health bar, second phase, tutorial, bug, feature, final battle, pause button)", r"final boss|\bquest\b|dungeon|health bar|second phase|tutorial|\bbug\b|feature|final battle|pause button"),
    ("R10 trailing preposition fragment (“… With dough.”, at most four words)", r"(?<=[.!?…] )(?:With|Without|On|From|For|At|After|Through|To|In|Before|Since|Until|Under|Over|All over) (?:[^\s.!?]+ ?){1,3}[.!]"),
    ("R6 Pixel “your grandpa”", r"\b[Yy]our grandpa\b"),
    ("R6 Pixel “your grandfather”", r"\b[Yy]our grandfather\b"),
    ("R6 Granny", r"\bGranny\b"),
    ("R6 Grandma", r"\bGrandma\b"),
    ("R6 your grandmother", r"\b[Yy]our grandmother\b"),
    ("R6 cupboard", r"\bcupboard\b"),
    ("R6 wardrobe", r"\bwardrobe\b"),
    ("R6 detonator", r"\bdetonator\b"),
    ("R6 capsule", r"\bcapsule\b"),
    ("R8 dash (— or –)", r"[—–]"),
    ("R9 curly or German quotation mark in English text", r"[„“”]"),
    ("Pixel contraction (n't, 'm, 's after pronoun, 'll, 've, 'd)", r"\b\w+n't\b|\bI'm\b|\b(?:I|you|we|they|he|she|it)'(?:ll|ve|d|re|s)\b"),
])
NUR_PIX = ("R6 Pixel", "R4 Rückschau Pixel", "Pixel contraction", "R3/Stimme Selbstkorrektur", "R3/voice self-correction")
NUR_NAR = ("R4 Regiewort", "R4 stage word")
NUR_SPRECH = ("R4 nummerierte Welt", "R4 numbered world")


def passt_figur(name, k):
    f = figur(k)
    if name.startswith(NUR_PIX):
        return f == "PIX"
    if name.startswith(NUR_NAR):
        return f == "NAR"
    if name.startswith(NUR_SPRECH):
        return f != "NAR"
    return True


def saetze(text):
    return [s for s in SATZ.split(text.strip()) if s]


def kurzer_schluss(text):
    """Wie tx_zaehlen: letzter Satz höchstens drei Wörter nach mindestens zwei Sätzen."""
    s = saetze(text)
    return len(s) >= 3 and len(s[-1].split()) <= 3


def lesemuster(zeilen, ids=False):
    abschn = list(OrderedDict.fromkeys(abschnitt(k) for k, _, _ in zeilen))
    for spr, muster, idx in (("de", LESE_DE, 1), ("en", LESE_EN, 2)):
        print(f"\n== Lesemuster {spr} (Blasen mit Treffer je Abschnitt) ==")
        print("Muster\t" + "\t".join(abschn) + "\tgesamt")
        for name, rx in muster.items():
            r = re.compile(rx)
            zahl = defaultdict(int)
            fund = []
            for z in zeilen:
                k = z[0]
                if not passt_figur(name, k):
                    continue
                if r.search(z[idx]):
                    zahl[abschnitt(k)] += 1
                    fund.append(k)
            print(name + "\t" + "\t".join(str(zahl[a]) for a in abschn) + f"\t{sum(zahl.values())}")
            if ids and fund:
                print("    " + ", ".join(fund))
    # Kurzer Schlusssatz je Abschnitt und Figur
    print("\n== Kurzer Schlusssatz (höchstens drei Wörter nach mindestens zwei Sätzen), de, gesprochen ==")
    je = defaultdict(lambda: [0, 0])
    je_fig = defaultdict(lambda: [0, 0])
    for k, de, _ in zeilen:
        if figur(k) == "NAR":
            continue
        je[abschnitt(k)][1] += 1
        je_fig[figur(k)][1] += 1
        if kurzer_schluss(de):
            je[abschnitt(k)][0] += 1
            je_fig[figur(k)][0] += 1
    for a in abschn:
        t, n = je[a]
        if n:
            print(f"  {a}\t{t}/{n}\t{100*t/n:.0f} %")
    print("  je Figur: " + ", ".join(f"{f} {t}/{n}" for f, (t, n) in sorted(je_fig.items(), key=lambda x: -x[1][1])))
    # Fragmentkette: mindestens drei Sätze, davon mindestens zwei mit höchstens zwei Wörtern
    print("\n== Fragmentkette (mindestens drei Sätze, davon mindestens zwei mit höchstens zwei Wörtern), de ==")
    fk = defaultdict(lambda: [0, 0])
    for k, de, _ in zeilen:
        s_ = saetze(de)
        fk[figur(k)][1] += 1
        if len(s_) >= 3 and sum(1 for x in s_ if len(x.split()) <= 2) >= 2:
            fk[figur(k)][0] += 1
    print("  " + ", ".join(f"{f} {a}/{b}" for f, (a, b) in sorted(fk.items(), key=lambda x: -x[1][0]) if a)
          + f"; gesamt {sum(a for a, _ in fk.values())}/{sum(b for _, b in fk.values())}")
    # Satzlängen wie style_metrics der Pipeline (Sätze ab drei Wörtern, Mittel und Streuung)
    print("\n== Satzlänge wie style_metrics (Sätze ab drei Wörtern): Mittel / Streuung ==")
    for spr, idx in (("de", 1), ("en", 2)):
        print(f"  {spr}:")
        gesamt = []
        for a in abschn:
            l = [len(s.split()) for z in zeilen if abschnitt(z[0]) == a for s in saetze(z[idx]) if len(s.split()) >= 3]
            gesamt += l
            if l:
                m = sum(l) / len(l)
                sp = (sum((n - m) ** 2 for n in l) / len(l)) ** 0.5
                print(f"    {a}\t{len(l)} Sätze\t{m:.1f}\t{sp:.1f}")
        m = sum(gesamt) / len(gesamt)
        sp = (sum((n - m) ** 2 for n in gesamt) / len(gesamt)) ** 0.5
        print(f"    gesamt\t{len(gesamt)} Sätze\t{m:.1f}\t{sp:.1f}")
        alle = [s for z in zeilen for s in saetze(z[idx])]
        kurz = sum(1 for s in alle if len(s.split()) < 3)
        print(f"    Sätze unter drei Wörtern: {kurz} von {len(alle)} ({100*kurz/len(alle):.0f} %)")


# --------------------------------------------------------------------------
# Teil 3: Textvorschläge (Bericht Kapitel 5 und 6, dazu die Fassungen dieser Notiz)
# --------------------------------------------------------------------------
VORSCHLAEGE = [
    # (Quelle, Schlüssel, Sprache, Text)
    ("Bericht W4-1", "W4_VERH_MAX_0275", "de", "„SEITE DREI!“, fett, mit Knall-Effekt. Hier brüllt einen schon das Inhaltsverzeichnis an."),
    ("Bericht W4-1", "W4_VERH_MAX_0275", "en", '"PAGE THREE!", in bold, with a bang effect. In here the contents page shouts at you.'),
    ("Bericht W4-2", "W4_SAV_MAX_0265", "de", "Ein Tropfen landet auf der Snare. Ba-dum-tss. Danke, Wetter. Ich hatte gar nichts gesagt."),
    ("Bericht W4-3", "W4_SIT_MAX_0210", "de", "Ein Topf geschmolzener Käse, der blubbert und nach zu viel Wein riecht. Opa würde zwei Gabeln nehmen. Eine für jede Hand."),
    ("Bericht W4-4", "W4_FABR_MAX_0050", "de", "Ein Scheinwerfer, der einen Käse an den Himmel wirft. Die Stadt ruft um Hilfe. Nach einem Käse. So schlimm steht es also."),
    ("Bericht W4-5", "W4_FRIE_PIX_0145_2", "de", "Ich frage nicht, wie. Das habe ich auf dem Dachboden deines Großvaters gelernt. Dort dreht sich auch einiges ohne Strom."),
    ("Bericht W4-6", "W4_RAU_NSP_0170", "de", "Eilmeldung: Auf einem Dachboden wurde ein Ofen gesichtet. Der Ofen wollte sich nicht äußern."),
    ("Bericht W4-7", "W4_VERH_HYA_0440", "de", "Ob Fondue oder Lasagne, ist doch egal. // Solange der Kommissar noch nach Alibis sucht, bin ich einfach nur ernst. Sehr ernst. Sogar außerordentlich ernst."),
    ("Bericht W4-8", "W4_GLUE_GER_0045", "en", "Efficient! Thank you! I'm adding that word to the range right now! Three syllables, and today the third one's free!"),
    ("Bericht W4-9", "W4_TEST_FLI_0098", "en", "With buttons-buttons! They're lying around everywhere. Everywhere except where you need them!"),
    ("Bericht W4-10", "W4_HALL_PIX_0150", "de", "Dein Großvater kennt den Hausherrn persönlich und teilt es dir über eine Lichterkette mit. Ein Brief hätte mehr Stil gehabt."),
    ("Bericht FI-1 / R6-TX-01", "nach FI_AUFL_MAX_0295", "de", "Opa sagt nichts. Er nimmt die Brille ab und putzt sie am Kittel. Ziemlich lange."),
    ("Bericht FI-2", "FI_AUFL_MAX_0300", "de", "Deshalb also „Vorheizen“. Und ich dachte, du heizt die Welt vor."),
    ("Bericht FI-3", "FI_RAET_NAR_0260", "de", "Max richtet die Zündkapsel auf den Empfänger. Vier Tasten leuchten."),
    ("Bericht FI-4", "FI_ABSP_NAR_0100 ff.", "de", "„Der Kuchen war keine Lüge.“ / „Der Dachboden wäre frei.“ / „Heureka. Schon wieder.“ / „Knuddel-Puddi, hau den Teig.“ / „Hausmeister unter sich.“ / „Er holt sie.“"),
    ("Bericht FI-5", "FI_SUPM_NAR_0050", "de", "Später Abend. Der Supermarkt hat noch auf."),
    ("Bericht FI-5", "FI_SUPM_NAR_0090_2", "de", "Das Licht aus dem Laden fällt auf den Gehweg."),
    ("Bericht FI-5", "FI_DACH_NAR_0010_2", "de", "Die Goldene Fernbedienung in Max' Hand blinkt einmal."),
    ("Bericht FI-6", "FI_WOHN_NAR_0300", "de", "Max sieht den Zettel an. Dann steht er auf."),
    ("Bericht FI-7", "FI_RIEG_MAX_0090", "de", "Verriegelt. Richtig verriegelt. Opa nennt so was bestimmt Sicherheitsfunktion. Ich nenn es eingesperrt."),
    ("Bericht FI-8", "FI_WOHN_MAX_0070", "de", "Der Kuchen. Schief, braun und warm. Dafür vier Welten. Oma ist schon beim zweiten Stück."),
    ("Bericht FI-9 / R6-TX-12", "FI_HINT_PIX_0080", "en", "There is a robot here who has been holding doors since he was built. Ask him. Politely. He is the formal sort."),
    ("Bericht FI-10 / R6-TX-13", "FI_HINT_PIX_0210", "en", "Your grandmother's biscuit bag is in the lost-and-found box. I would not call those biscuits. I have smelled them."),
    ("Bericht R6-TX-05", "FI_RIEG_MAX_0110", "de", "Opas Werk: Kupferrohre, Nieten, ein Manometer im roten Bereich und ein kleines rundes Fenster. Wie eine Waschmaschine, die was vorhat."),
    ("Bericht R6-TX-02", "W4_KELL_NAR_0220", "de", "Links die Sitcom-Küche mit ihrer Tür, rechts der Keller."),
    ("Bericht R6-TX-02", "W4_FABR_NAR_0020", "de", "Ein Arbeiter winkt, zieht den Hebel … Und wieder von vorn."),
    ("Bericht R6-TX-02", "W4_WERB_NAR_0320", "de", "Der Mini-Comic läuft ab."),
    ("Bericht R6-TX-13", "W4_EMPF_MAX_0320", "en", "Once I'd have pushed to the front."),
    # Fassungen dieser Notiz
    ("Notiz", "FI_AUFL_PIX_0080", "de", "Bäckerei. Ich habe es gesagt, nach Kanal 7, laut und deutlich, mit Niesen."),
    ("Notiz", "FI_AUFL_PIX_0080", "en", "Bakery. I said so, after channel 7, loud and clear, with a sneeze."),
    ("Notiz", "FI_AUFL_MAX_0300", "en", 'So that\'s why "preheat". And I thought you were preheating the world.'),
    ("Notiz", "nach FI_AUFL_MAX_0295", "de", "Opa nimmt den Schraubenzieher vom Ohr, dreht ihn in der Hand und steckt ihn wieder zurück. Ziemlich langsam."),
    ("Notiz", "nach FI_AUFL_MAX_0295", "en", "Grandpa takes the screwdriver from behind his ear, turns it over in his hand and puts it back. Rather slowly."),
    ("Notiz", "FI_WOHN_MAX_0070", "de", "Der Kuchen. Schief, braun und warm. Oma ist schon beim zweiten Stück, und Opa guckt bei jedem Bissen, als käme gleich die Note."),
    ("Notiz", "FI_WOHN_MAX_0070", "en", "The cake. Lopsided, brown and warm. Grandma's already on her second slice, and Grandpa watches every bite as if he's about to be marked on it."),
    ("Notiz", "FI_AUFL_PIX_0540_2", "de", "Ihre Mutter hat so etwas also mit Absicht gebacken, und zwar für Menschen."),
    ("Notiz", "FI_AUFL_PIX_0540_2", "en", "So her mother baked such things on purpose, and for humans at that."),
    ("Notiz", "FI_ABSP_PIX_0040_2", "de", "Ich hasse sie fast so sehr wie Zeitreisen. Bei Zeitreisen weiß man wenigstens vorher, wie es ausgeht."),
    ("Notiz", "FI_ABSP_PIX_0040_2", "en", "I hate them almost as much as time travel. With time travel one at least knows beforehand how it ends."),
    ("Notiz", "FI_RAET_PIX_0320_2", "de", "Das mit der Milch nehme ich persönlich."),
    ("Notiz", "FI_RAET_PIX_0320_2", "en", "The part about the milk I take personally."),
    ("Notiz", "FI_RUF_ZEL_0350", "de", "Sieben Stockwerke, kein Aufzug, ein Drache als Untermieter. Ich liebe ihn. Ich suche trotzdem weiter. Sieben Stockwerke, Max. Mit Einkäufen."),
    ("Notiz", "FI_RUF_ZEL_0350", "en", "Seven floors, no lift, a dragon as a lodger. I love it. I'm still looking. Seven floors, Max. With the shopping."),
    ("Notiz", "FI_RIEG_MAX_0210", "de", "Zu klein für mich, zu hoch für Pixel, und für Oma sowieso viel zu weit oben. Da kommt höchstens der Rauch raus."),
    ("Notiz", "FI_RIEG_MAX_0210", "en", "Too small for me, too high for Pixel, and way too high up for Grandma anyway. The only thing getting out that way is the smoke."),
    ("Notiz", "FI_WOHN_PIX_0170", "de", "Ich hatte die ganze Zeit einen Plan. Schriftlich. Das darfst du gern weitererzählen."),
    ("Notiz", "FI_WOHN_PIX_0170", "en", "I had a plan the whole time. In writing. Feel free to tell people."),
    ("Notiz (nur bei ohnehin fälliger Aufnahme)", "FI_RUF_HAU_0170", "de", "Servus, Bursche. Verriegelt, sagst du? Ordnungsgemäß? Dann komm ich. So was will ich sehen."),
    ("Notiz (nur bei ohnehin fälliger Aufnahme)", "FI_RUF_HAU_0170", "en", "Greetings, lad. Locked, you say? Properly? Then I'm coming. That I want to see."),
    ("Notiz (Ausweichfassung)", "FI_SUPM_MAX_0080", "de", "Die Tür geht von selbst auf. Ich hab nicht mal was gedrückt."),
    ("Notiz (Ausweichfassung)", "FI_SUPM_MAX_0080", "en", "The door opens by itself. I didn't even press anything."),
    ("Notiz (Ausweichfassung)", "FI_RIEG_MAX_0090", "de", "Verriegelt. Richtig verriegelt. Bei Opa klemmt jede Schublade, aber der Riegel läuft wie geschmiert."),
    ("Notiz (Ausweichfassung)", "FI_RIEG_MAX_0090", "en", "Locked. Properly locked. Every drawer of Grandpa's sticks, but the bolt runs like clockwork."),
    ("Notiz", "FI_RAET_OPA_0440", "en", "The cell is nothing without the detonator! Nothing! Power without a purpose!"),
    ("Notiz", "FI_RIEG_PIX_0230_2", "en", "Think about who comes in when there is a way in. Old acquaintances, for example."),
    ("Notiz", "FI_HINT_PIX_0140_2", "en", "I hate it when I have to spell out the steps."),
    ("Notiz", "FI_HINT_PIX_0080", "en", "There is a robot here who has been holding doors since he was built. Ask him. Politely. His manners came factory-fitted."),
    ("Notiz", "W4_VERH_MAX_0275", "de", "„SEITE DREI!“, fett, mit Knall-Effekt. Auf Seite vier kommt dann vermutlich ein Tusch."),
    ("Notiz", "W4_VERH_MAX_0275", "en", '"PAGE THREE!", in bold, with a bang effect. Page four presumably gets a fanfare.'),
    ("Notiz", "W4_SAV_MAX_0265", "en", "A drop lands on the snare. Ba-dum-tss. Thanks, weather. I hadn't even said anything."),
    ("Notiz", "W4_SIT_MAX_0210", "de", "Ein Topf geschmolzener Käse, der blubbert und nach zu viel Wein riecht. Opa würde zwei Gabeln nehmen und es Forschung nennen."),
    ("Notiz", "W4_SIT_MAX_0210", "en", "A pot of melted cheese that bubbles and smells of too much wine. Grandpa would take two forks and call it research."),
    ("Notiz", "W4_FABR_MAX_0050", "de", "Ein Scheinwerfer, der einen Käse an den Himmel wirft. Die Stadt ruft nach jemandem. Nach einem Käse. Ich hoffe, er geht ran."),
    ("Notiz", "W4_FABR_MAX_0050", "en", "A searchlight throwing a cheese into the sky. The city is calling for someone. For a cheese. I hope it picks up."),
    ("Notiz", "FI_RIEG_MAX_0110", "en", "Grandpa's work: copper pipes, rivets, a pressure gauge in the red and a little round window. Like a washing machine that's up to something."),
    ("Notiz", "FI_SUPM_NAR_0050", "en", "Late evening. The supermarket is still open."),
    ("Notiz", "FI_ABSP_NAR_0140_3", "en", '"Caretakers talking shop."'),
    ("Notiz", "FI_ABSP_NAR_0145_2", "de", "Grimmzahn beschwert sich bei Pixel. Pixel beschwert sich zurück. // „Hausmeister unter sich.“"),
    ("Notiz", "W4_FRIE_PIX_0145_2", "de", "Ich frage nicht, wie. Das haben mir meine Vorfahren beigebracht, und der Dachboden deines Großvaters hat es bestätigt."),
    ("Notiz", "W4_HALL_PIX_0150", "de", "Dein Großvater kennt den Hausherrn persönlich und erzählt es dir über eine Lichterkette."),
    ("Notiz", "W4_HALL_PIX_0150", "en", "Your grandfather knows the man in charge personally and tells you via fairy lights."),
]


def vorschlaege():
    print("Quelle\tSchlüssel\tSpr\tKatalog\tLesemuster\tText")
    for quelle, k, spr, text in VORSCHLAEGE:
        kat = treffer(text, spr)
        muster = LESE_EN if spr == "en" else LESE_DE
        lm = []
        for name, rx in muster.items():
            if name.startswith(("R6", "R9 deutsches", "R2 Doppelpunkt", "Pixel contraction", "Wort")):
                continue
            if re.search(rx, text):
                lm.append(name.split(" (")[0])
        print(f"{quelle}\t{k}\t{spr}\t{len(kat)}\t{'; '.join(lm) or '-'}\t{text}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--auszug")
    ap.add_argument("--text")
    ap.add_argument("--ids", action="store_true")
    ap.add_argument("--lesemuster", action="store_true")
    ap.add_argument("--vorschlaege", action="store_true")
    a = ap.parse_args()

    if a.vorschlaege:
        vorschlaege()
        return
    if a.lesemuster:
        lesemuster(lade(), a.ids)
        return

    if a.text:
        for z in Path(a.text).read_text(encoding="utf-8").splitlines():
            if "\t" not in z:
                continue
            spr, t = z.split("\t", 1)
            tr = treffer(t, spr)
            n_strich = len(STRICH.findall(t))
            print(f"{spr}\t{len(tr)}\tStriche {n_strich}\t{t[:80]}\t{tr}")
        return

    zeilen = lade()
    nach = OrderedDict()
    for k, de, en in zeilen:
        nach.setdefault(abschnitt(k), []).append((k, de, en))

    if a.auszug:
        ziel = Path(a.auszug)
        ziel.mkdir(parents=True, exist_ok=True)
        for ab, zz in nach.items():
            with open(ziel / f"{ab}.txt", "w", encoding="utf-8") as f:
                for k, de, en in zz:
                    f.write(f"{k}\n  de: {de}\n  en: {en}\n")
        print("geschrieben:", ", ".join(f"{ab} ({len(zz)})" for ab, zz in nach.items()))
        return

    print(f"FI_-Blasen gesamt: {len(zeilen)}")
    print("Abschnitt\tBlasen\tZeilen(Stamm)\tNAR\tgesprochen\tKatalog de\tKatalog en\tAbsatz>=2 de\tAbsatz>=2 en\tStriche de\tStriche en\tgerade \" de\tgerade \" en")
    ges = defaultdict(int)
    alle_treffer = []
    for ab, zz in nach.items():
        staemme = OrderedDict()
        for k, de, en in zz:
            staemme.setdefault(stamm(k), []).append((k, de, en))
        nar = sum(1 for k, _, _ in zz if figur(k) == "NAR")
        t_de = t_en = 0
        for k, de, en in zz:
            for name, wort in treffer(de, "de"):
                t_de += 1
                alle_treffer.append((k, "de", name, wort, de))
            for name, wort in treffer(en, "en"):
                t_en += 1
                alle_treffer.append((k, "en", name, wort, en))
        # „Absatz“ = Zeile mit ihren Blasen; Schwelle der Pipeline: 2 Treffer
        c_de = sum(1 for s, bl in staemme.items() if len(treffer(" ".join(b[1] for b in bl), "de")) >= AI_TELL_THRESHOLD)
        c_en = sum(1 for s, bl in staemme.items() if len(treffer(" ".join(b[2] for b in bl), "en")) >= AI_TELL_THRESHOLD)
        s_de = sum(len(STRICH.findall(de)) for _, de, _ in zz)
        s_en = sum(len(STRICH.findall(en)) for _, _, en in zz)
        g_de = sum(len(GERADE.findall(de)) for _, de, _ in zz)
        g_en = sum(len(GERADE.findall(en)) for _, _, en in zz)
        werte = [len(zz), len(staemme), nar, len(zz) - nar, t_de, t_en, c_de, c_en, s_de, s_en, g_de, g_en]
        for i, w in enumerate(werte):
            ges[i] += w
        print(ab + "\t" + "\t".join(str(w) for w in werte))
    print("gesamt\t" + "\t".join(str(ges[i]) for i in range(12)))
    print()
    print("Katalogtreffer im Einzelnen:")
    for k, spr, name, wort, text in alle_treffer:
        print(f"  {k} [{spr}] {name}: »{wort}« in: {text}")
    if not alle_treffer:
        print("  keine")


if __name__ == "__main__":
    main()
