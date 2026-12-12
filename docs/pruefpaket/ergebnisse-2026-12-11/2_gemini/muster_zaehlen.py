"""Nachzaehlung der Gemini-Muster-Listen (Abschnitt 3, KI-Klang).
Aufruf: py -I muster_zaehlen.py [abschnitt] [--zeigen MUSTERNAME]
Liest die Sprach-CSVs und die Gemini-Rohfassung, zaehlt jede Bauform selbst
und vergleicht mit Geminis ID-Listen."""
import csv, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASIS = Path(r"E:\Codex\2026-12-11\pruefpaket-max")
SPR = BASIS / "pruefpaket" / "4_sprache"
RAW = (BASIS / "gemini" / "g4_raw.txt").read_text(encoding="utf-8").split("\n")

ABSCHNITTE = {
    "P0": (["1_P0_de_en.csv"], (638, 711)),
    "W1": (["2_W1_de_en.csv"], (1516, 1557)),
    "W2": (["3_W2_de_en.csv"], (2117, 2162)),
    "W3": (["4_W3_de_en.csv"], (2605, 2641)),
    "W4": (["5_W4_de_en.csv"], (3164, 3205)),
    "REST": (["6_ZS_de_en.csv", "7_FI_de_en.csv", "8_SYS_de_en.csv"], (3882, 3917)),
}

def lade(dateien):
    z = []
    for d in dateien:
        for r in csv.DictReader(open(SPR / d, encoding="utf-8")):
            z.append((r["id"], r["sprecher"], r["de"], r["en"]))
    return z

ID_RE = re.compile(r"\b(?:P0|W[1-4]|ZS[1-3]|FI|SYS)_[A-Z0-9]+_[A-Z0-9]+_\d{3,4}(?:_\d)?\b")

def gemini_listen(von, bis):
    """Liefert [(sprache, bullet-text, set(ids))] fuer jede Aufzaehlung."""
    erg, spr, akt = [], None, None
    for zeile in RAW[von - 1:bis]:
        s = zeile.strip()
        if s == "Deutsch":
            spr = "DE"; continue
        if s == "Englisch":
            spr = "EN"; continue
        if s.startswith("Firefox") or re.match(r"^\d+ von 28", s):
            continue
        if s.startswith("•") or s.startswith("◦"):
            akt = [spr, s[:90], set()]
            erg.append(akt)
        if akt is not None:
            for m in ID_RE.findall(s):
                akt[2].add(m)
            # "W3_SIM_PIX_0250 + _2"
            for m in re.finditer(r"((?:P0|W[1-4]|ZS[1-3]|FI|SYS)_[A-Z0-9]+_[A-Z0-9]+_\d{3,4}) \+ _(\d)", s):
                akt[2].add(m.group(1) + "_" + m.group(2))
    return erg

# ---------- Satz-Hilfen ----------
def saetze(t):
    t = t.strip().strip('"„“”')
    teile = re.split(r"(?<=[.!?…])\s+", t)
    return [x for x in teile if x]

def woerter(s):
    return re.findall(r"[\wÄÖÜäöüß'’-]+", s)

VERB_DE = set("""ist sind war waren bin bist hat hab habe hast haben hatte hatten wird werden wurde
kann kannst können konnte muss musst müssen darf soll sollte will willst wollen würde würden wäre
gibt geht gehen ging kommt kommen kam steht stehen stand liegt liegen lag sieht sehen sah sag sagt
sagen weiß weißt wissen macht machen mach tut tun funktioniert passt riecht klingt glaub glaube
heißt hängt hängen hilft fehlt bleibt lass lässt brauch brauche braucht mag möchte schau guck
klebt läuft fällt hält zeigt dreht spielt nimmt passiert gehört""".split())
VERB_EN = set("""is are was were am be been 's 're 'm has have had 've 'd do does did can can't could
will won't would should must may might shall says say said know knows think get gets got go goes went
come comes looks look smells sounds works work need needs want wants let see sees seen keep keeps
hangs hang tastes feels fits stands lies sits isn't aren't wasn't doesn't don't didn't""".split())

def verblos_de(s):
    w = woerter(s)
    return all(x.lower() not in VERB_DE for x in w)

def verblos_en(s):
    w = re.findall(r"[A-Za-z]+(?:'[a-z]+)?", s)
    for x in w:
        xl = x.lower()
        if xl in VERB_EN:
            return False
        if "'" in xl and xl.split("'")[1] in ("s", "re", "m", "ve", "d", "ll", "t"):
            # Grandpa's als Genitiv zulassen, it's/that's als Verb werten
            if xl.split("'")[0] in ("it", "that", "there", "he", "she", "what", "who", "here", "i", "you", "we", "they", "this", "don", "isn", "can", "won", "doesn", "didn", "wasn", "aren"):
                return False
    return True

def etikett_de(t):
    s = saetze(t)
    if len(s) < 2:
        return False
    w = woerter(s[0])
    if not (1 <= len(w) <= 5) or not s[0].endswith("."):
        return False
    if w[0].lower() in ("ich", "du", "er", "sie", "es", "wir", "ihr", "das", "da", "hier", "nein", "ja", "okay", "gut", "na", "oh", "hm", "hallo", "danke", "und", "aber"):
        return False
    return verblos_de(s[0]) and w[-1][:1].isupper()

def etikett_en(t):
    s = saetze(t)
    if len(s) < 2:
        return False
    w = woerter(s[0])
    if not (1 <= len(w) <= 6) or not s[0].endswith("."):
        return False
    if w[0].lower() in ("i", "you", "he", "she", "it", "we", "they", "that", "this", "there", "here", "no", "yes", "okay", "ok", "fine", "oh", "hm", "hello", "thanks", "and", "but", "well", "right"):
        return False
    return verblos_en(s[0])

def nachtrag_de(t):
    s = saetze(t)
    if len(s) < 2:
        return False
    w = woerter(s[-1])
    return 1 <= len(w) <= 5 and s[-1].endswith(".") and verblos_de(s[-1])

def nachtrag_en(t):
    s = saetze(t)
    if len(s) < 2:
        return False
    w = woerter(s[-1])
    return 1 <= len(w) <= 5 and s[-1].endswith(".") and verblos_en(s[-1])

def rx(muster, flags=re.I):
    r = re.compile(muster, flags)
    return lambda t: bool(r.search(t))

def satzanfang(muster, flags=0):
    r = re.compile(r"(?:^|[.!?…]\s+|^[\"„“]\s*)" + muster, flags)
    return lambda t: bool(r.search(t.strip().strip('"„“”')))

GEGENSATZ_DE = re.compile(
    r"\b(?:das|dies|dieser|diese|ich|wir|es|er|sie|kopfschmerzen)\s+(?:ist|bin|sind|war|wird)\s+(?:doch\s+)?(?:kein\w*|nicht)\b[^.!?;]{0,60}[,.;]\s*(?:das|ich|wir|es|er|sie|dies\w*|kopfschmerzen)\s+(?:ist|bin|sind|war|wird)\b"
    r"|\b(?:ich bin|wir sind|das ist|das hier ist)\s+[^.!?,]{1,40},\s*kein\w*\b", re.I)
GEGENSATZ_EN = re.compile(
    r"\b(?:that|this|it|i|a headache)(?:'s|'m| is| am| was| will be)\s+(?:not|no)\b[^.!?;]{0,60}[,.;]\s*(?:that|it|this|i|a headache)(?:'s|'m| is| am| was| will be)\b"
    r"|\b(?:i'm|i am|we're|we are|this is an?|that's an?|that is an?)\s+[^.!?,]{1,40},\s*not\b", re.I)

M = {}
def reg(name, de=None, en=None):
    M[name] = (de, en)

reg("etikett", etikett_de, etikett_en)
reg("nachtrag", nachtrag_de, nachtrag_en)
reg("doppelpunkt", rx(r"(?<!\d):(?!\d)"), rx(r"(?<!\d):(?!\d)"))
reg("ich_hab", satzanfang(r"Ich hab\b(?!e)"), None)
reg("ich_habe", satzanfang(r"Ich habe\b"), None)
reg("ich_hab_doch", rx(r"\bich hab doch\b"), rx(r"\bI did (?!not|n't)\w+"))
reg("als_vergleich", rx(r"\bals (?:hätte|wäre|wollte|würde|ob)\b"), rx(r"\bas (?:if|though)\b"))
reg("glaube", rx(r"\b(?:ich glaub(?:e)?|glaub(?:e)? ich)\b"), rx(r"\bI (?:think|believe)\b", 0))
reg("bei_opa", satzanfang(r"Bei Opa\b"), satzanfang(r"(?:At Grandpa's|With Grandpa)\b"))
reg("okay_start", satzanfang(r"(?:Okay|Na gut)\b"), satzanfang(r"(?:Okay|Fine|All right)\b"))
reg("abwehr", rx(r"will (?:das |es )?(?:gar |echt )?nicht (?:wissen|hören)|(?:gar|lieber) nicht (?:wissen|hören)"), rx(r"(?:don't|do not) (?:really )?want to (?:know|hear)"))
reg("sondern", rx(r"\b(?:nicht|kein\w*)\b[^.!?]*,\s*sondern\b"), rx(r"\bnot\b[^.!?]*,\s*but\b"))
reg("gegensatz", lambda t: bool(GEGENSATZ_DE.search(t)), lambda t: bool(GEGENSATZ_EN.search(t)))
for w in ["irgendwie", "praktisch", "im Grunde", "tatsächlich", "eindeutig", "offenbar", "vermutlich",
          "eigentlich", "offensichtlich", "sozusagen", "gewissermaßen", "quasi", "na ja", "legendär", "echt"]:
    reg("de:" + w, rx(r"\b" + w), None)
for w in ["simply", "sadly", "merely", "evidently", "indeed", "basically", "practically", "somehow",
          "definitely", "actually", "apparently", "unfortunately", "presumably", "obviously",
          "so to speak", "kind of", "sort of", "honestly", "legendary", "journey"]:
    reg("en:" + w, None, rx(r"\b" + w + r"\b"))

def zaehle(zeilen, name):
    de, en = M[name]
    sde = {i for i, sp, d, e in zeilen if de and de(d)}
    sen = {i for i, sp, d, e in zeilen if en and en(e)}
    return sde, sen

def main():
    ab = sys.argv[1] if len(sys.argv) > 1 else "P0"
    zeilen = lade(ABSCHNITTE[ab][0])
    ids = {z[0] for z in zeilen}
    print(f"# {ab}: {len(zeilen)} Zeilen")
    if "--zeigen" in sys.argv:
        name = sys.argv[sys.argv.index("--zeigen") + 1]
        sde, sen = zaehle(zeilen, name)
        for i, sp, d, e in zeilen:
            if i in sde or i in sen:
                print(f"{i} [{sp}] {'DE' if i in sde else '  '}{'EN' if i in sen else '  '} | {d} | {e}")
        return
    if "--ids" in sys.argv:
        for i, sp, d, e in zeilen:
            if i in sys.argv:
                print(f"{i} [{sp}] | {d} | {e}")
        return
    for name in M:
        sde, sen = zaehle(zeilen, name)
        print(f"{name:22s} DE {len(sde):4d}  EN {len(sen):4d}")
    print("\n## Abgleich mit Gemini-Listen")
    alle_g = {"DE": set(), "EN": set()}
    for spr, text, gids in gemini_listen(*ABSCHNITTE[ab][1]):
        fehlt = sorted(g for g in gids if g not in ids)
        alle_g[spr or "?"] = alle_g.get(spr or "?", set()) | gids
        print(f"[{spr}] {len(gids):3d} IDs | {text}")
        if fehlt:
            print("    nicht in CSV:", fehlt)
    for spr in ("DE", "EN"):
        print(f"Vereinigung Gemini {spr}: {len(alle_g[spr])} von {len(zeilen)} = {100*len(alle_g[spr])/len(zeilen):.1f} %")

if __name__ == "__main__":
    main()

# ---------- Vergleich je Gemini-Aufzaehlung ----------
ZUORDNUNG = [  # (Schluesselwort im Bullet, Sprache, Mustername)
    ("Etikett", None, "etikett"), ("Pointen-Nachtrag", None, "nachtrag"),
    ("Doppelpunkt", None, "doppelpunkt"), ("„Ich hab", "DE", "ich_hab"), ("Vergleichsschablone", "DE", "als_vergleich"),
    ("Ich glaub", "DE", "glaube"), ("I think", "EN", "glaube"), ("Bei Opa", "DE", "bei_opa"), ("At Grandpa", "EN", "bei_opa"),
    ("„Okay“", None, "okay_start"), ("Abwehr", None, "abwehr"), ("I did", "EN", "ich_hab_doch"),
    ("sondern", "DE", "sondern"), ("Gegensatz-Pointe", None, "gegensatz"),
]
def vergleich(ab):
    zeilen = lade(ABSCHNITTE[ab][0])
    text = {z[0]: z for z in zeilen}
    for spr, bul, gids in gemini_listen(*ABSCHNITTE[ab][1]):
        name = None
        for k, s, n in ZUORDNUNG:
            if k in bul and (s is None or s == spr):
                name = n; break
        if bul.startswith("◦"):
            m = re.match(r"◦ ([^(]+?) \(", bul)
            w = m.group(1).split("/")[0].strip().lower() if m else ""
            name = ("de:" if spr == "DE" else "en:") + w if (("de:" if spr == "DE" else "en:") + w) in M else None
            # Sammelzeilen mit mehreren Woertern: jedes Wort einzeln pruefen
            if ";" in bul or name is None:
                print(f"[{spr}] Sammelzeile: {bul[:70]}")
                for g in sorted(gids):
                    z = text.get(g)
                    print("    ", g, "|", (z[2] if spr == "DE" else z[3]) if z else "FEHLT")
                continue
        if name is None:
            continue
        sde, sen = zaehle(zeilen, name)
        meine = sde if spr == "DE" else sen
        nur_g = sorted(gids - meine); nur_ich = sorted(meine - gids)
        print(f"[{spr}] {name}: Gemini {len(gids)} | ich {len(meine)} | gemeinsam {len(gids & meine)}")
        for g in nur_g[:12]:
            z = text.get(g)
            print("   nur Gemini:", g, "|", (z[2] if spr == "DE" else z[3]) if z else "FEHLT IN CSV")
        if len(nur_g) > 12: print("   ... weitere nur Gemini:", len(nur_g) - 12)
        for g in nur_ich[:8]:
            z = text[g]
            print("   nur ich:", g, "|", z[2] if spr == "DE" else z[3])
        if len(nur_ich) > 8: print("   ... weitere nur ich:", len(nur_ich) - 8)

if "--vergleich" in sys.argv:
    vergleich(sys.argv[1])
