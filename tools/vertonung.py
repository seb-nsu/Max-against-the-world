#!/usr/bin/env python3
"""Vertonung: Stimmen, Sprechanweisungen und Geräusche automatisch erzeugen.

Ablauf (Einzelheiten in docs/04-audio.md, Abschnitt „Vertonung mit dem Werkzeug“):

  1. Stimmen vorschlagen   je Figur drei Vorschläge aus dem Voice-Design-Prompt in 04-audio.md
  2. Hörseite              arbeit/vertonung/hoerseite.html im Browser öffnen, je Figur wählen,
                           „Auswahl speichern“ lädt auswahl.json herunter
  3. Übernehmen            speichert die gewählte Stimme in docs/audio/stimmen.yaml
  4. Erzeugen              alle Zeilen eines Abschnitts mit Stimme und Sprechanweisung
                           (docs/audio/betonung/<Abschnitt>.csv), mehrere Versuche je Pointe
  5. Hörseite, Übernehmen  wie oben; die gewählte Fassung kommt nach
                           game/audio/stimmen/de/<ID>.ogg, der Text dazu nach docs/audio/vertont.csv
  6. Geräusche             fehlende Geräusche aus den Prompts in 04-audio.md, gleicher Ablauf

Nebenfiguren, die laut 04-audio.md eine „Variante von …“ sind, sprechen mit der Stimme der
Hauptfigur; Tonhöhe, Tempo und Filter setzt ffmpeg danach (tiefer, schneller, Hall, Funk …).
Alles, was Geld kostet, läuft erst mit --los und bricht über --grenze (Dollar) ab.

Aufruf:
  python3 tools/vertonung.py                         Stand und Prüfung aller Sprachen (wie in der CI)
  python3 tools/vertonung.py --sprache en erzeugen …  jeder Befehl auch für Englisch: Text EN, Spalten
                                                     „Betont EN“/„Sprechtext EN“, game/audio/stimmen/en,
                                                     docs/audio/vertont-en.csv, arbeit/vertonung-en
  python3 tools/vertonung.py figuren                 Zuordnung Sprecher → Stimme, Filter, Zeilen
  python3 tools/vertonung.py vorschlagen [--figur Max] [--anbieter elevenlabs] [--los]
  python3 tools/vertonung.py erzeugen --abschnitt P0 [--figur Max] [--versuche 1]
                                      [--anbieter elevenlabs] [--grenze 10] [--los]
  python3 tools/vertonung.py geraeusche [--kennung amboss] [--varianten 3] [--los]
  python3 tools/vertonung.py hoerseite               Hörseite neu schreiben
  python3 tools/vertonung.py uebernehmen [auswahl.json]   ohne Pfad: neueste aus Downloads
  python3 tools/vertonung.py verkleinern                  Spielfassung (mono, 24 kHz, q2)
  python3 tools/vertonung.py meister                      FLAC-Meister nach assets/max/quelle/stimmen
  python3 tools/vertonung.py waehlen Max --id <Stimmen-ID> [--anbieter fish]   von Hand

Anbieter: elevenlabs (ELEVENLABS_API_KEY), fish (FISH_API_KEY), gemini (GEMINI_API_KEY),
voxcpm (lokal, Stimmen) und stableaudio (lokal, Geräusche), beide mit PyTorch auf der eigenen
Grafikkarte, sowie test (ein Ton ohne Kosten, um den Ablauf zu prüfen). Braucht ffmpeg im PATH.
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import html
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
import wave
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pfade  # noqa: E402
DOKU = ROOT / "docs" / "04-audio.md"
AUDIO_DOCS = ROOT / "docs" / "audio"
STIMMEN_YAML = AUDIO_DOCS / "stimmen.yaml"
BETONUNG = AUDIO_DOCS / "betonung"
VERTONT = AUDIO_DOCS / "vertont.csv"
ZEILEN = ROOT / "export" / "audio-zeilen.csv"
GAME_AUDIO = ROOT / "game" / "audio"
ARBEIT = ROOT / "arbeit" / "vertonung"
SPRACHE = "de"
MEISTER = pfade.QUELLE / "stimmen" / SPRACHE   # beste Qualität für die Veröffentlichung
SPRACHEN = ("de", "en")
# Spalten in docs/audio/betonung/<Abschnitt>.csv, die je Sprache gelten. Betonung, Versuche und
# Filter gelten für beide Sprachen; Betont und Sprechtext hängen am Wortlaut.
SPALTE = {"de": {"Betont": "Betont", "Sprechtext": "Sprechtext"},
          "en": {"Betont": "Betont EN", "Sprechtext": "Sprechtext EN"}}


def sprache_setzen(sprache: str):
    """Stellt Pfade und Spalten auf eine Sprache um (--sprache). Deutsch bleibt wie bisher;
    Englisch hat eigene Arbeits-, Meister- und Belegdateien, damit sich nichts überschreibt."""
    global SPRACHE, MEISTER, VERTONT, ARBEIT
    SPRACHE = sprache
    MEISTER = pfade.QUELLE / "stimmen" / sprache
    VERTONT = AUDIO_DOCS / ("vertont.csv" if sprache == "de" else f"vertont-{sprache}.csv")
    ARBEIT = ROOT / "arbeit" / ("vertonung" if sprache == "de" else f"vertonung-{sprache}")

# Abschnitt in 04-audio.md (Nebenstimmen) → Kürzel der Zeilen-IDs
ABSCHNITT = {"prolog": ("P0", "SYS"), "welt-1": ("W1",), "welt-2": ("W2",), "welt-3": ("W3",),
             "welt-4": ("W4",), "finale": ("FI", "ZS1", "ZS2", "ZS3")}

# Grobe Listenpreise in Dollar je 1 Mio. Zeichen (Stand 24.11.2026, vor dem Kauf prüfen).
# Gemini rechnet in Tokens: etwa 14 Zeichen je Sekunde, 25 Audio-Tokens je Sekunde, 9 $ je Mio.
# voxcpm und stableaudio laufen lokal auf der Grafikkarte und kosten nur Strom.
PREIS_JE_MIO = {"elevenlabs": 80.0, "fish": 15.0, "gemini": 17.0, "voxcpm": 0.0, "test": 0.0}
PREIS_STIMMENTWURF = {"elevenlabs": 0.05, "fish": 0.01, "gemini": 0.01, "voxcpm": 0.0, "test": 0.0}
PREIS_GERAEUSCH = {"elevenlabs": 0.10, "stableaudio": 0.0, "test": 0.0}   # je Variante, grob
STIMMPROBEN = AUDIO_DOCS / "stimmproben"   # Referenz-Aufnahmen der lokal entworfenen Stimmen

# ---------------------------------------------------------------------------------------------
# Beschreibungen aus der Spalte „Lösung“ (Nebenstimmen) → ffmpeg-Filter oder Sprechanweisung

FILTER_WORTE = {
    "tiefer": ("tonhoehe", 0.90), "höher": ("tonhoehe", 1.10), "etwas tiefer": ("tonhoehe", 0.95),
    "etwas höher": ("tonhoehe", 1.05), "langsamer": ("tempo", 0.90), "schneller": ("tempo", 1.12),
    "noch schneller": ("tempo", 1.25), "heller": ("tonhoehe", 1.06),
    "jünger": ("tonhoehe", 1.06),
}
FILTER_STICHWORTE = {   # Teilwort → Effekt
    "funk": "funk", "radio": "funk", "telefon": "funk", "hall": "hall", "schacht": "schacht",
    "glas": "hall", "blechern": "blech", "metallic": "blech", "elektronik": "blech",
    "trichter": "trichter", "rauschen": "rauschen", "dumpf": "dumpf", "durch die decke": "dumpf",
}
FILTER_NAMEN = {"tonhoehe", "tempo", "funk", "hall", "schacht", "blech", "roboter", "trichter", "rauschen", "dumpf"}
SPRECHER = {"de": "German speaker.", "en": "Native English speaker."}
SPRACHNAME = {"de": "German", "en": "English"}
NICHT_SPRECHEN = "-"   # Spalte Sprechtext: Blase bleibt stumm (Pause oder Geräusch im Spiel)
TON_WORTE = {   # deutsche Beschreibung → englische Sprechanweisung
    "schläfrig": "sleepy", "flüsternd": "whispering", "schluchzend": "sobbing",
    "monoton": "monotone", "gelangweilt": "bored", "aufgeregt": "excited",
    "paranoid": "paranoid", "vornehm": "posh", "energischer": "energetic",
    "feierlich": "solemn", "königlich": "regal", "freundlicher": "friendly", "ruhiger": "calm",
    "leiser": "quiet", "knapp": "curt", "im verkaufston": "salesy", "eitel": "vain",
    "als tratsch": "gossipy", "grimmiger": "grim", "ohne zischen": "", "frecher": "cheeky",
    "fröhlicher": "cheerful", "lauter": "loud", "weniger zittrig": "steady",
    "ohne schnupfen": "clear-voiced", "lachkonserve": "", "ansagestimme": "announcer",
    "kühler": "cold", "hoch und ängstlich": "",
}
# Regie im Skript → Sprechanweisung, wenn die Betonungs-Datei für die Zeile nichts sagt
REGIE_TON = {
    "flüstert": "whispering", "ruft": "shouting", "schreit": "shouting", "brüllt": "shouting",
    "seufzt": "sighs", "lacht": "laughing", "kichert": "giggles", "gähnt": "yawning",
    "murmelt": "mumbling", "stottert": "stammering", "schluchzt": "sobbing",
    "weint": "crying", "singt": "sing-song", "triumph": "triumphant", "genervt": "annoyed",
    "flehend": "pleading", "erschrocken": "startled", "panisch": "panicked",
    "aus dem off": "narrating, close to the microphone", "gedämpft": "muffled, from far away",
}


@dataclass
class Figur:
    name: str
    kuerzel: str
    art: str                       # stimme, variante, laut, stumm, brabbel
    prompt: str = ""
    eltern: str = ""               # bei Varianten: Name der Hauptfigur
    abschnitt: str = ""            # bei Nebenstimmen: prolog, welt-1 …
    loesung: str = ""
    filter: list = field(default_factory=list)      # [(effekt, wert), …]
    ton: list = field(default_factory=list)         # englische Sprechanweisungen
    unbekannt: list = field(default_factory=list)   # Beschreibungen ohne Zuordnung


# ---------------------------------------------------------------------------------------------
# Lesen

def md_tabellen(pfad: Path) -> list[tuple[list[str], list[list[str]]]]:
    """Alle Markdown-Tabellen: [(Kopf, Zeilen), …]"""
    out, kopf, zeilen = [], None, []
    for z in pfad.read_text(encoding="utf-8").splitlines() + [""]:
        if not z.startswith("|"):
            if kopf:
                out.append((kopf, zeilen))
            kopf, zeilen = None, []
            continue
        zellen = [c.strip() for c in z.strip().strip("|").split("|")]
        if kopf is None:
            kopf = zellen
        elif not set("".join(zellen)) <= set("-: "):
            zellen = [c.replace("\\_", "_").strip("`") for c in zellen]
            zeilen.append(zellen)
    return out


def ohne_klammer(name: str) -> str:
    return re.sub(r"\s*\(.*\)\s*$", "", name).strip()


def beschreibung_zerlegen(fig: Figur, text: str):
    """„tiefer und langsamer, mit Hall“ → Filter, Sprechanweisungen, Rest"""
    for teil in re.split(r",| und |;", text):
        t = teil.strip().lower().removeprefix("mit ").strip()
        if not t:
            continue
        if t in FILTER_WORTE:
            fig.filter.append(FILTER_WORTE[t])
        elif t in TON_WORTE:
            if TON_WORTE[t]:
                fig.ton.append(TON_WORTE[t])
        elif any(s in t for s in FILTER_STICHWORTE):
            fig.filter += [(e, 1.0) for s, e in FILTER_STICHWORTE.items() if s in t][:1]
        else:
            fig.unbekannt.append(teil.strip())


def figuren_lesen() -> tuple[dict, dict, list[str]]:
    """({Name: Figur} Hauptstimmen, {(Name, Abschnitt): Figur} Nebenstimmen, Fehler)"""
    haupt, neben, fehler = {}, {}, []
    for kopf, zeilen in md_tabellen(DOKU):
        if kopf[:3] == ["Figur", "Kürzel", "Prompt"]:
            mit_grundton = len(kopf) > 3 and kopf[3] == "Grundton"
            for z in zeilen:
                name, kz, prompt = z[:3]
                f = Figur(ohne_klammer(name), kz, "stimme", prompt=prompt)
                if mit_grundton and len(z) > 3 and z[3].strip():
                    f.ton.append(z[3].strip())
                if prompt.lower().startswith("no words"):
                    f.art = "laut"
                low = prompt.lower()
                if "funk-filter" in low:
                    f.filter.append(("funk", 1.0))
                if "robot filter" in low:
                    f.filter.append(("roboter", 1.0))
                elif "metallic echo" in low:
                    f.filter.append(("blech", 1.0))
                if "glitch" in low:
                    f.unbekannt.append("glitchy stutter (von Hand in Audacity)")
                haupt[f.name] = f
        elif kopf[:4] == ["Kürzel", "Figur", "Abschnitt", "Lösung"]:
            for kz, name, ab, loesung in (z[:4] for z in zeilen):
                f = Figur(name, kz, "variante", abschnitt=ab, loesung=loesung)
                low = loesung.lower()
                m = re.match(r"variante von (.+?) \(", loesung, re.I)
                if "stumm" in low:
                    f.art = "stumm"
                elif low.startswith("brabbel"):
                    f.art = "brabbel"
                elif low.startswith("laute") or low.startswith("keine stimme"):
                    f.art = "laut"
                elif m:
                    f.eltern = m.group(1).strip()
                    rest = loesung[loesung.find(")", m.end()) + 1:].strip(" ,")
                    beschreibung_zerlegen(f, rest)
                else:
                    fehler.append(f"04-audio.md Nebenstimmen: {kz} {name}: Lösung nicht lesbar")
                neben[(name, ab)] = f
    for f in neben.values():
        if f.art == "variante" and f.eltern not in haupt:
            fehler.append(f"04-audio.md Nebenstimmen: {f.name} ist Variante von „{f.eltern}“, "
                          "die es in der Stimmen-Tabelle nicht gibt")
    if not haupt:
        fehler.append("04-audio.md: Stimmen-Tabelle (Figur | Kürzel | Prompt) nicht gefunden")
    return haupt, neben, fehler


def zeilen_lesen() -> list[dict]:
    if not ZEILEN.exists():
        subprocess.run([sys.executable, str(ROOT / "tools" / "skript_export.py")], cwd=ROOT,
                       stdout=subprocess.DEVNULL, check=False)
    with ZEILEN.open(encoding="utf-8") as f:
        zeilen = list(csv.DictReader(f))
    for z in zeilen:
        z["Text DE"] = z["Text"]
        if SPRACHE != "de":
            z["Text"] = z.get(f"Text {SPRACHE.upper()}") or ""
        z["ID"] = Path(z["Datei"]).stem
        z["Basis"] = re.sub(r"_\d+$", "", z["ID"]) if re.search(r"_\d{4}_\d+$", z["ID"]) else z["ID"]
    return zeilen


def abschnitt_name(code: str) -> str:
    for name, codes in ABSCHNITT.items():
        if code in codes:
            return name
    return ""


def figur_fuer(z: dict, haupt: dict, neben: dict) -> Figur | None:
    ab = abschnitt_name(z["Abschnitt"])
    if (z["Sprecher"], ab) in neben:
        return neben[(z["Sprecher"], ab)]
    return haupt.get(z["Sprecher"])


def stimmen_lesen() -> dict:
    if STIMMEN_YAML.exists():
        daten = yaml.safe_load(STIMMEN_YAML.read_text(encoding="utf-8")) or {}
    else:
        daten = {}
    daten.setdefault("anbieter", "elevenlabs")
    daten.setdefault("modelle", {})
    daten.setdefault("stimmen", {})
    daten.setdefault("eigene_stimme", [])
    daten.setdefault("abschnitt_filter", {})
    daten.setdefault("anbieter_je_figur", {})
    daten.setdefault("tempo", {})
    for k in ("stimmen", "abschnitt_filter", "anbieter_je_figur", "tempo"):
        daten[k] = daten[k] or {}
    return daten


def anbieter_name(figur: str, daten: dict, vorgabe: str | None = None) -> str:
    """--anbieter gilt für alle; sonst der Eintrag in anbieter_je_figur, sonst der Standard."""
    return vorgabe or daten["anbieter_je_figur"].get(figur) or daten["anbieter"]


def preis_je_mio(name: str, daten: dict) -> float:
    """Dollar je 1 Mio. Bytes (Fish rechnet UTF-8-Bytes der ganzen Anfrage samt Anweisung).
    Ein Eintrag „preis_je_mio“ in stimmen.yaml geht vor (zum Beispiel ein Aktionspreis)."""
    eigen = (daten.get("preis_je_mio") or {}).get(name)
    if eigen is not None:
        return float(eigen)
    if name == "fish" and str(daten["modelle"].get("fish", "")).startswith("drama"):
        return 50.0
    return PREIS_JE_MIO.get(name, 0.0)


def stimmen_schreiben(daten: dict):
    """Schreibt nur den Block „stimmen“ neu und lässt Kommentare und den Rest stehen."""
    text = STIMMEN_YAML.read_text(encoding="utf-8")
    block = yaml.safe_dump({"stimmen": daten["stimmen"]}, allow_unicode=True, sort_keys=True,
                           default_flow_style=False)
    neu = re.sub(r"^stimmen:.*?(?=^\S|\Z)", block, text, count=1, flags=re.S | re.M)
    STIMMEN_YAML.write_text(neu, encoding="utf-8")


@dataclass
class Eintrag:
    """Eine Zeile aus docs/audio/betonung/<Abschnitt>.csv."""
    betonung: str = ""
    versuche: int = 0
    betont: str = ""        # Wort oder Wortgruppe, optional mit #N für das N-te Vorkommen
    sprechtext: str = ""    # gesprochene Fassung statt Text DE; „-“ = nicht vertonen
    filter: tuple = ()      # zusätzliche Effekte nur für diese Zeile (dumpf, funk …)


def betonung_lesen() -> tuple[dict, list[str]]:
    """{ID oder Datei-Stamm: Eintrag}"""
    out, fehler = {}, []
    if not BETONUNG.is_dir():
        return out, fehler
    for pfad in sorted(BETONUNG.glob("*.csv")):
        with pfad.open(encoding="utf-8") as f:
            for i, z in enumerate(csv.DictReader(f), start=2):
                id_ = (z.get("ID") or "").strip()
                if not id_:
                    continue
                v = (z.get("Versuche") or "").strip()
                if v and not v.isdigit():
                    fehler.append(f"{pfad.relative_to(ROOT)}:{i}: Versuche „{v}“ ist keine Zahl")
                    v = ""
                if id_ in out:
                    fehler.append(f"{pfad.relative_to(ROOT)}:{i}: {id_} steht doppelt")
                filt = tuple(f.strip() for f in (z.get("Filter") or "").split(",") if f.strip())
                for f_ in filt:
                    if f_ not in FILTER_NAMEN:
                        fehler.append(f"{pfad.relative_to(ROOT)}:{i}: Filter „{f_}“ unbekannt "
                                      f"({', '.join(sorted(FILTER_NAMEN))})")
                spalte = SPALTE[SPRACHE]
                sprech = (z.get(spalte["Sprechtext"]) or "").strip()
                if not sprech and SPRACHE != "de" and (z.get("Sprechtext") or "").strip() == NICHT_SPRECHEN:
                    sprech = NICHT_SPRECHEN   # stumm (Lied, Geräusch) gilt in jeder Sprache
                out[id_] = Eintrag((z.get("Betonung") or "").strip(), int(v) if v else 0,
                                   (z.get(spalte["Betont"]) or "").strip(), sprech,
                                   tuple(f for f in filt if f in FILTER_NAMEN))
    return out, fehler


def eintrag_fuer(z: dict, betonung: dict) -> Eintrag | None:
    """Eintrag der Blase, leere Felder aus dem Eintrag der Grund-ID ergänzt (Kaskaden)."""
    eigen, basis = betonung.get(z["ID"]), betonung.get(z["Basis"])
    if not eigen or eigen is basis or not basis:
        return eigen or basis
    return Eintrag(eigen.betonung or basis.betonung, eigen.versuche or basis.versuche,
                   eigen.betont or basis.betont, eigen.sprechtext, eigen.filter or basis.filter)


def blase_nr(z: dict) -> int:
    """1 für die erste Blase einer Kaskade (ID ohne _N), sonst N."""
    m = re.search(r"_\d{4}_(\d+)$", z["ID"])
    return int(m.group(1)) if m else 1


def sprechtext(z: dict, betonung: dict) -> str | None:
    """Was gesprochen wird: Spalte Sprechtext oder der Text. Ein Eintrag auf genau dieser Blase
    gilt ganz; einer auf der Grund-ID einer Kaskade gilt mit „ // “ je Blase, ohne „//“ nur für
    die erste Blase (ein einzelnes „-“ für alle). None heißt: diese Blase wird nicht vertont."""
    eigen, basis = betonung.get(z["ID"]), betonung.get(z["Basis"])
    if eigen and eigen.sprechtext and (eigen is not basis or "//" not in eigen.sprechtext):
        t = eigen.sprechtext.strip()
    else:
        if not basis or not basis.sprechtext:
            return z["Text"]
        teile = [t.strip() for t in basis.sprechtext.split("//")]
        n = blase_nr(z)
        if len(teile) == 1:
            t = teile[0] if teile[0] == NICHT_SPRECHEN else z["Text"]
        else:
            t = teile[n - 1] if n <= len(teile) else ""
    return None if t in (NICHT_SPRECHEN, "") else t


def wort_muster(wort: str) -> re.Pattern:
    """Ganzes Wort (oder Wortgruppe), nie ein Teil eines längeren Wortes."""
    return re.compile(r"(?<![\w])" + re.escape(wort) + r"(?![\w])")


def betont_teilen(angabe: str) -> tuple[str, int]:
    """„Wort#2“ → („Wort“, 2); ohne #N das erste Vorkommen."""
    m = re.fullmatch(r"(.+?)#(\d+)", angabe)
    return (m.group(1).strip(), int(m.group(2))) if m else (angabe, 1)


def betont_setzen(text: str, angabe: str) -> str | None:
    """Setzt <emphasis> um das N-te ganze Vorkommen; None, wenn es das nicht gibt."""
    wort, n = betont_teilen(angabe)
    treffer = list(wort_muster(wort).finditer(text))
    if len(treffer) < n:
        return None
    m = treffer[n - 1]
    return f"{text[:m.start()]}<emphasis>{m.group(0)}</emphasis>{text[m.end():]}"


def betont_pruefen(zeilen: list[dict], betonung: dict) -> tuple[list[str], list[str]]:
    """Fehler: Betont-Wort steht in keiner Blase als ganzes Wort (nur als Wortteil) oder #N zu groß.
    Hinweis: Wort steht mehrfach in der Blase und #N fehlt (dann gilt das erste Vorkommen)."""
    fehler, hinweise = [], []
    je_id: dict[str, list[str]] = {}
    for z in zeilen:
        e = eintrag_fuer(z, betonung)
        if not e or not e.betont:
            continue
        eigen = betonung.get(z["ID"])
        key = z["ID"] if eigen and eigen.betont else z["Basis"]
        t = sprechtext(z, betonung)
        if t is not None:
            je_id.setdefault(key, []).append(t)
    for key, texte in sorted(je_id.items()):
        angabe = betonung[key].betont
        wort, n = betont_teilen(angabe)
        anzahl = [len(wort_muster(wort).findall(t)) for t in texte]
        if not any(anzahl):
            wo = "nur als Wortteil" if any(wort in t for t in texte) else "nicht"
            fehler.append(f"docs/audio/betonung: {key}: Betont „{angabe}“ steht {wo} im Sprechtext")
        elif max(anzahl) < n:
            fehler.append(f"docs/audio/betonung: {key}: Betont „{angabe}“, das Wort steht nur "
                          f"{max(anzahl)}-mal da")
        elif "#" not in angabe and max(anzahl) > 1:
            hinweise.append(f"{key}: Betont „{wort}“ steht {max(anzahl)}-mal im Satz; "
                            f"das erste bekommt die Betonung (sonst „{wort}#2“)")
    return fehler, hinweise


def vertont_lesen() -> dict:
    if not VERTONT.exists():
        return {}
    with VERTONT.open(encoding="utf-8") as f:
        return {z["ID"]: z for z in csv.DictReader(f)}


def vertont_schreiben(daten: dict):
    AUDIO_DOCS.mkdir(parents=True, exist_ok=True)
    with VERTONT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["ID", "Textprüfsumme", "Anbieter", "Stimme", "Betonung", "Datum"],
                           lineterminator="\n")
        w.writeheader()
        for id_ in sorted(daten):
            w.writerow(daten[id_])


def pruefsumme(text: str) -> str:
    return hashlib.sha1(text.strip().encode("utf-8")).hexdigest()[:12]


# ---------------------------------------------------------------------------------------------
# Auflösen: welche Stimme, welche Anweisung, welche Filter für eine Zeile

def stimm_figur(fig: Figur, daten: dict, haupt: dict) -> Figur:
    """Die Figur, deren gespeicherte Stimme spricht (bei Varianten die Hauptfigur)."""
    if fig.art == "variante" and fig.name not in daten["eigene_stimme"]:
        return haupt[fig.eltern]
    return fig


def anweisung(z: dict, fig: Figur, betonung: dict) -> str:
    teile = list(fig.ton)
    eigen = eintrag_fuer(z, betonung)
    if eigen and eigen.betonung.startswith("!"):
        # „!“ vorn: ohne Grundton der Figur (ernste Schlüsselzeilen, Sebastian 7.12.2026)
        teile = [eigen.betonung[1:].strip()]
    elif eigen and eigen.betonung:
        teile.append(eigen.betonung)
    elif not eigen:
        regie = z.get("Regie", "").lower()
        teile += [t for w, t in REGIE_TON.items() if w in regie]
    return ", ".join(dict.fromkeys(t for t in teile if t))


def betont_text(z: dict, betonung: dict, anbieter) -> str:
    """Sprechtext; das Wort aus Spalte „Betont“ bekommt bei Fish (Drama 3) <emphasis>, und zwar nur
    als ganzes Wort und beim N-ten Vorkommen, wenn „Wort#N“ angegeben ist."""
    text = sprechtext(z, betonung) or ""
    eigen = eintrag_fuer(z, betonung)
    if not eigen or not eigen.betont or anbieter.name != "fish":
        return text
    return betont_setzen(text, eigen.betont) or text


class _FishName:
    name = "fish"


def anfrage_bytes(z: dict, fig: Figur, betonung: dict) -> int:
    """So viele Bytes gehen je Versuch an den Anbieter: Anweisung in Klammern, Text mit
    <emphasis> und [pause]. Grundlage der Kostenschätzung (nur Zeichen zu zählen war ~2× zu wenig)."""
    ton = anweisung(z, fig, betonung)
    text = pausen_setzen(betont_text(z, betonung, _FishName))
    return len((f"[{ton}] {text}" if ton else text).encode("utf-8"))


def versuche_fuer(z: dict, betonung: dict, standard: int) -> int:
    eigen = eintrag_fuer(z, betonung)
    return eigen.versuche if eigen and eigen.versuche else standard


def filter_fuer(z: dict, fig: Figur, daten: dict, betonung: dict | None = None) -> list:
    extra = (daten["abschnitt_filter"].get(fig.name) or {}).get(z["Abschnitt"]) or []
    eigen = eintrag_fuer(z, betonung or {})
    zeile = [f for f in (eigen.filter if eigen else ()) if f not in extra]
    grund = daten["tempo"].get(fig.name) or daten["tempo"].get(fig.eltern or "")
    tempo = [("tempo", float(grund))] if grund else []
    return list(fig.filter) + tempo + [(e, 1.0) for e in list(extra) + zeile]


def pausen_setzen(text: str) -> str:
    """„…“ (oder „...“) im Satz wird bei Fish (Drama 3) zu [pause]; am Anfang und Ende fällt es weg,
    dort schneidet ffmpeg die Stille ohnehin ab."""
    text = text.replace("...", "…").strip()
    text = re.sub(r"^(?:…\s*)+|(?:\s*…)+$", "", text)
    return re.sub(r"\s*…+(?:\s*…+)*\s*", " [pause] ", text).strip()


def ffmpeg_filter(filter_: list) -> str:
    teile, tempo = [], 1.0
    for effekt, wert in filter_:
        if effekt == "tonhoehe":
            teile.append(f"asetrate=44100*{wert},aresample=44100")
            tempo /= wert          # Tonhöhe ändern, Tempo halten
        elif effekt == "tempo":
            tempo *= wert
        elif effekt == "funk":
            teile.append("highpass=f=350,lowpass=f=3200,acrusher=bits=12:mix=0.3")
        elif effekt == "hall":
            teile.append("aecho=0.8:0.6:45|70:0.35|0.2")
        elif effekt == "schacht":
            teile.append("aecho=0.8:0.7:120|240:0.45|0.3")
        elif effekt == "blech":
            teile.append("highpass=f=250,aecho=0.8:0.8:9:0.55")
        elif effekt == "roboter":   # stark metallisch (Modell 08/15, Wahl Sebastian 6.12.)
            teile.append("highpass=f=350,aecho=0.8:0.9:5|9|14:0.6|0.5|0.35,"
                         "flanger=delay=1:depth=3:regen=85:speed=1.2,acrusher=bits=8:mix=0.35,volume=1.3")
        elif effekt == "trichter":
            teile.append("highpass=f=500,lowpass=f=2800,aecho=0.8:0.6:14:0.4")
        elif effekt == "rauschen":
            teile.append("highpass=f=300,lowpass=f=3500")
        elif effekt == "dumpf":   # durch Wand oder Decke: Höhen weg, leiser, etwas Raum
            teile.append("lowpass=f=650,volume=0.6,aecho=0.6:0.4:25:0.25")
    if abs(tempo - 1.0) > 0.01:
        teile.append(f"atempo={tempo:.3f}")
    # Stille am Anfang und Ende weg, Lautheit angleichen
    teile += ["silenceremove=start_periods=1:start_threshold=-50dB",
              "areverse", "silenceremove=start_periods=1:start_threshold=-50dB", "areverse",
              "loudnorm=I=-18:TP=-1.5:LRA=11"]
    return ",".join(teile)


# ---------------------------------------------------------------------------------------------
# Anbieter

class Anbieter:
    name = ""
    schluessel_env = ""

    def __init__(self, daten: dict):
        self.modelle = daten["modelle"]
        self.schluessel = os.environ.get(self.schluessel_env, "") if self.schluessel_env else ""

    def bereit(self):
        if self.schluessel_env and not self.schluessel:
            raise SystemExit(f"{self.schluessel_env} fehlt (Umgebungsvariable mit dem API-Schlüssel)")

    def anfrage(self, url, daten=None, kopf=None, roh=False):
        kopf = dict(kopf or {})
        body = None
        if daten is not None:
            body = json.dumps(daten).encode("utf-8")
            kopf.setdefault("Content-Type", "application/json")
        for versuch in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, body, kopf), timeout=180) as r:
                    inhalt = r.read()
                    return inhalt if roh else json.loads(inhalt)
            except urllib.error.HTTPError as e:
                text = e.read().decode("utf-8", "replace")[:500]
                if e.code in (429, 500, 502, 503) and versuch < 3:
                    time.sleep(5 * (versuch + 1))
                    continue
                raise SystemExit(f"{self.name}: HTTP {e.code}: {text}")
            except urllib.error.URLError as e:
                if versuch < 3:
                    time.sleep(5 * (versuch + 1))
                    continue
                raise SystemExit(f"{self.name}: keine Verbindung: {e}")

    # zu überschreiben
    def text_mit_anweisung(self, text, anweisung, fig: Figur) -> str:
        """Was an den Anbieter geht (für info.json und die Hörseite)."""
        return f"[{anweisung}] {text}" if anweisung else text

    def sprechen(self, stimme: str, text: str, anweisung: str, fig: Figur) -> tuple[bytes, str]:
        raise NotImplementedError

    def entwuerfe(self, fig: Figur, probe: str) -> list[tuple[bytes, str, str]]:
        """[(Audio, Endung, Entwurfs-ID), …]"""
        raise SystemExit(f"{self.name}: Stimmen bitte auf der Website anlegen und mit "
                         f"„waehlen {fig.name} --id …“ eintragen")

    def entwurf_speichern(self, fig: Figur, entwurf_id: str, audio: Path) -> str:
        return entwurf_id


class ElevenLabs(Anbieter):
    name, schluessel_env = "elevenlabs", "ELEVENLABS_API_KEY"
    basis = "https://api.elevenlabs.io/v1"

    def kopf(self):
        return {"xi-api-key": self.schluessel}

    def text_mit_anweisung(self, text, anweisung, fig):
        tags = " ".join(f"[{t.strip()}]" for t in anweisung.split(",") if t.strip())
        return f"{tags} {text}".strip()

    def sprechen(self, stimme, text, anweisung, fig):
        modell = self.modelle.get("elevenlabs", "eleven_v4")
        audio = self.anfrage(f"{self.basis}/text-to-speech/{stimme}?output_format=mp3_44100_128",
                             {"text": self.text_mit_anweisung(text, anweisung, fig),
                              "model_id": modell, "language_code": SPRACHE},
                             self.kopf(), roh=True)
        return audio, "mp3"

    def entwuerfe(self, fig, probe):
        modell = self.modelle.get("elevenlabs_entwurf", "eleven_ttv_v3")
        antwort = self.anfrage(f"{self.basis}/text-to-voice/design",
                               {"voice_description": f"{fig.prompt}. Speaks {SPRACHNAME[SPRACHE]}.",
                                "model_id": modell, "text": probe},
                               self.kopf())
        return [(base64.b64decode(p["audio_base_64"]), "mp3", p["generated_voice_id"])
                for p in antwort.get("previews", [])]

    def entwurf_speichern(self, fig, entwurf_id, audio):
        antwort = self.anfrage(f"{self.basis}/text-to-voice",
                               {"voice_name": f"Couch Quest {fig.name}",
                                "voice_description": fig.prompt[:1000],
                                "generated_voice_id": entwurf_id}, self.kopf())
        return antwort["voice_id"]

    def geraeusch(self, prompt: str, sekunden: float | None, schleife: bool) -> tuple[bytes, str]:
        daten = {"text": prompt, "prompt_influence": 0.5,
                 "model_id": self.modelle.get("elevenlabs_geraeusch", "eleven_text_to_sound_v3")}
        if sekunden:
            daten["duration_seconds"] = min(30.0, max(0.5, sekunden))
        if schleife:
            daten["loop"] = True
        return self.anfrage(f"{self.basis}/sound-generation?output_format=mp3_44100_128", daten,
                            self.kopf(), roh=True), "mp3"


class Fish(Anbieter):
    """TTS über /v1/tts; Stimmen per /v1/voice-design (0,01 $ je Anfrage, bis zu 4 Kandidaten),
    die gewählte wird mit POST /model (multipart, train_mode=fast) zur festen Stimme."""
    name, schluessel_env = "fish", "FISH_API_KEY"

    def entwuerfe(self, fig, probe):
        antwort = self.anfrage("https://api.fish.audio/v1/voice-design",
                               {"instruction": f"{fig.prompt}. {SPRECHER[SPRACHE]}"[:2000],
                                "reference_text": probe[:150], "language": SPRACHE, "n": 3},
                               {"Authorization": f"Bearer {self.schluessel}",
                                "model": "voice-design-1"})
        return [(base64.b64decode(k["audio_base64"]), "wav", k["id"])
                for k in antwort.get("candidates", [])]

    def entwurf_speichern(self, fig, entwurf_id, audio):
        grenze = "----couchquest" + hashlib.sha1(os.urandom(8)).hexdigest()
        teile = []
        for feld, wert in (("type", "tts"), ("title", f"Couch Quest {fig.name}"),
                           ("train_mode", "fast"), ("visibility", "private")):
            teile.append(f'--{grenze}\r\nContent-Disposition: form-data; name="{feld}"\r\n\r\n'
                         f"{wert}\r\n".encode())
        teile.append(f'--{grenze}\r\nContent-Disposition: form-data; name="voices"; '
                     f'filename="{audio.name}"\r\nContent-Type: audio/wav\r\n\r\n'.encode()
                     + audio.read_bytes() + b"\r\n")
        teile.append(f"--{grenze}--\r\n".encode())
        anfrage = urllib.request.Request(
            "https://api.fish.audio/model", b"".join(teile),
            {"Authorization": f"Bearer {self.schluessel}",
             "Content-Type": f"multipart/form-data; boundary={grenze}"})
        try:
            with urllib.request.urlopen(anfrage, timeout=180) as antwort:
                return json.loads(antwort.read())["_id"]
        except urllib.error.HTTPError as e:
            raise SystemExit(f"fish: HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:400]}")

    def text_mit_anweisung(self, text, anweisung, fig):
        text = pausen_setzen(text)
        return f"[{anweisung}] {text}" if anweisung else text

    def sprechen(self, stimme, text, anweisung, fig):
        modell = self.modelle.get("fish", "s2.1-pro")
        audio = self.anfrage("https://api.fish.audio/v1/tts",
                             {"text": self.text_mit_anweisung(text, anweisung, fig),
                              "reference_id": stimme, "format": "wav", "sample_rate": 44100,
                              "language": SPRACHE},
                             {"Authorization": f"Bearer {self.schluessel}", "model": modell},
                             roh=True)
        return audio, "wav"    # verlustfrei als Quelle für die Veröffentlichung (bleibt lokal)


GEMINI_STIMMEN = {
    "m": ["Charon", "Puck", "Fenrir", "Orus", "Enceladus", "Iapetus", "Umbriel", "Algieba",
          "Algenib", "Rasalgethi", "Alnilam", "Schedar", "Achird", "Zubenelgenubi",
          "Sadachbia", "Sadaltager"],
    "w": ["Kore", "Zephyr", "Leda", "Aoede", "Callirrhoe", "Autonoe", "Despina", "Erinome",
          "Laomedeia", "Achernar", "Gacrux", "Pulcherrima", "Vindemiatrix", "Sulafat"],
}


class Gemini(Anbieter):
    """Interactions-API (Stand 24.11.2026). Der Text wird wörtlich gesprochen; Figur und
    Sprechanweisung gehen als „style“ mit, kurze Laute als <sigh>, <laugh> in den Text."""
    name, schluessel_env = "gemini", "GEMINI_API_KEY"

    def text_mit_anweisung(self, text, anweisung, fig):
        return f"{text}   (Stil: {self.stil(anweisung, fig)})"

    @staticmethod
    def stil(anweisung, fig):
        return ". ".join(t for t in (fig.prompt, anweisung) if t) + f". {SPRECHER[SPRACHE]}"

    def sprechen(self, stimme, text, anweisung, fig):
        antwort = self.anfrage(
            "https://generativelanguage.googleapis.com/v1beta/interactions",
            {"model": self.modelle.get("gemini", "gemini-3.8-flash-tts"),
             "input": [{"type": "user_input", "content": [{
                 "type": "text", "text": text,
                 "annotations": [{"type": "speech_metadata", "style": self.stil(anweisung, fig)}]}]}],
             "response_format": {"type": "audio"},
             "generation_config": {"speech_config": [{"voice": stimme}]}},
            {"x-goog-api-key": self.schluessel})
        daten = audio_suchen(antwort)
        if not daten:
            raise SystemExit(f"gemini: keine Audiodaten in der Antwort: {str(antwort)[:300]}")
        audio = base64.b64decode(daten)
        return (audio, "wav") if audio[:4] == b"RIFF" else (pcm_zu_wav(audio, 24000), "wav")

    def entwuerfe(self, fig, probe):
        weiblich = re.search(r"\b(woman|female|girl|lady|mother)\b", fig.prompt, re.I)
        liste = GEMINI_STIMMEN["w" if weiblich else "m"]
        start = int(hashlib.sha1(fig.name.encode()).hexdigest(), 16) % len(liste)
        namen = [liste[(start + i) % len(liste)] for i in range(3)]
        return [(*self.sprechen(n, probe, "", fig), n) for n in namen]


def audio_suchen(obj):
    """Erstes base64-Feld „data“ in einer verschachtelten Antwort."""
    if isinstance(obj, dict):
        if isinstance(obj.get("data"), str) and len(obj["data"]) > 100:
            return obj["data"]
        obj = list(obj.values())
    if isinstance(obj, list):
        for x in obj:
            d = audio_suchen(x)
            if d:
                return d
    return None


class Test(Anbieter):
    """Kein Netz, keine Kosten: ein Ton, dessen Länge zur Textlänge passt."""
    name = "test"

    def sprechen(self, stimme, text, anweisung=None, fig=None):
        import math
        rate, dauer = 24000, min(8.0, 0.5 + len(text) / 14)
        hoehe = 200 + int(hashlib.sha1(stimme.encode()).hexdigest(), 16) % 200
        werte = bytearray()
        for i in range(int(rate * dauer)):
            v = int(6000 * math.sin(2 * math.pi * hoehe * i / rate))
            werte += v.to_bytes(2, "little", signed=True)
        return pcm_zu_wav(bytes(werte), rate), "wav"

    def entwuerfe(self, fig, probe):
        return [(*self.sprechen(f"{fig.name}{i}", probe), f"test-{fig.kuerzel}-{i}")
                for i in range(1, 4)]

    def geraeusch(self, prompt, sekunden, schleife):
        return self.sprechen(prompt, "x" * int((sekunden or 2) * 14))


class Lokal(Anbieter):
    """Gemeinsames für Modelle, die mit PyTorch auf der eigenen Grafikkarte laufen
    (NVIDIA mit CUDA, Radeon mit ROCm; torch.cuda meint bei ROCm ebenfalls die Radeon)."""
    _modell = None

    @staticmethod
    def geraet() -> str:
        try:
            import torch
        except ImportError:
            raise SystemExit("PyTorch fehlt. Einrichtung: docs/04-audio.md, „Lokale Modelle“")
        if torch.cuda.is_available():
            return "cuda"
        print("Hinweis: keine Grafikkarte gefunden, es läuft auf dem Prozessor (sehr langsam).")
        return "cpu"

    @staticmethod
    def als_wav(werte, rate: int) -> bytes:
        import numpy as np
        werte = np.asarray(werte, dtype="float32")
        if werte.ndim == 2:                       # (Kanäle, Samples) oder (Samples, Kanäle)
            werte = werte.mean(axis=0 if werte.shape[0] < werte.shape[1] else 1)
        pcm = (np.clip(werte, -1, 1) * 32767).astype("<i2").tobytes()
        return pcm_zu_wav(pcm, rate)


class VoxCPM(Lokal):
    """VoxCPM2 (openbmb, Apache-2.0): Stimme per Beschreibung, dann Klonen mit Regie je Zeile.
    Die Beschreibung bzw. Anweisung steht in Klammern vor dem Text. Die gewählte Stimme ist
    eine Referenz-Aufnahme in docs/audio/stimmproben/<Figur>.flac mit ihrem Text daneben."""
    name = "voxcpm"

    def lade(self):
        if VoxCPM._modell is None:
            self.geraet()
            try:
                from voxcpm import VoxCPM as Modell
            except ImportError:
                raise SystemExit("voxcpm fehlt. Einrichtung: docs/04-audio.md, „Lokale Modelle“")
            print("Lade VoxCPM2 (beim ersten Mal Download, etwa 5 GB) …")
            VoxCPM._modell = Modell.from_pretrained(self.modelle.get("voxcpm", "openbmb/VoxCPM2"),
                                                    load_denoiser=False)
        return VoxCPM._modell

    def text_mit_anweisung(self, text, anweisung, fig):
        return f"({anweisung}){text}" if anweisung else text

    def erzeugen(self, seed: int | None = None, **kw) -> tuple[bytes, str]:
        """generate() von voxcpm 2.x: text, prompt_wav_path, prompt_text, reference_wav_path,
        cfg_value, inference_timesteps …; liefert ein float32-Array. Einen Seed kennt es nicht,
        deshalb über torch."""
        import torch
        m = self.lade()
        if seed is not None:
            torch.manual_seed(seed)
        kw.setdefault("cfg_value", 2.0)
        kw.setdefault("inference_timesteps", 10)
        werte = m.generate(**kw)
        rate = getattr(getattr(m, "tts_model", None), "sample_rate", 48000)
        return self.als_wav(werte, rate), "wav"

    def entwuerfe(self, fig, probe):
        beschreibung = f"{fig.prompt}. {SPRECHER[SPRACHE]} Speaks {SPRACHNAME[SPRACHE]}"
        return [(*self.erzeugen(text=f"({beschreibung}){probe}", seed=s), str(s)) for s in (11, 22, 33)]

    def entwurf_speichern(self, fig, entwurf_id, audio):
        ffmpeg_pruefen()
        STIMMPROBEN.mkdir(parents=True, exist_ok=True)
        ziel = STIMMPROBEN / f"{fig.name}.flac"
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(audio), "-ac", "1",
                            "-ar", "48000", str(ziel)], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(f"ffmpeg: {r.stderr.strip()[:300]}")
        probe = (audio.parent / "probe.txt").read_text(encoding="utf-8")
        ziel.with_suffix(".txt").write_text(probe, encoding="utf-8")
        return ziel.relative_to(ROOT).as_posix()

    def sprechen(self, stimme, text, anweisung, fig):
        ref = ROOT / stimme
        if not ref.exists():
            raise SystemExit(f"voxcpm: Stimmprobe {stimme} fehlt")
        probe = ref.with_suffix(".txt").read_text(encoding="utf-8").strip()
        return self.erzeugen(text=self.text_mit_anweisung(text, anweisung, fig),
                             reference_wav_path=str(ref), prompt_wav_path=str(ref),
                             prompt_text=probe)


class StableAudio(Lokal):
    """Stable Audio Open 1.0 über diffusers, für Geräusche. Lizenz: Stability AI Community
    License, kostenlos bis 1 Mio. $ Jahresumsatz, vorher bei Stability registrieren, Hinweis
    „Powered by Stability AI“ in die Credits. Das Modell ist auf Hugging Face freizuschalten
    (Bedingungen annehmen, danach `huggingface-cli login`)."""
    name = "stableaudio"

    def lade(self):
        if StableAudio._modell is None:
            geraet = self.geraet()
            try:
                import torch
                from diffusers import StableAudioPipeline
            except ImportError:
                raise SystemExit("diffusers fehlt. Einrichtung: docs/04-audio.md, „Lokale Modelle“")
            print("Lade Stable Audio Open (beim ersten Mal Download) …")
            pipe = StableAudioPipeline.from_pretrained(
                self.modelle.get("stableaudio", "stabilityai/stable-audio-open-1.0"),
                torch_dtype=torch.float16 if geraet == "cuda" else torch.float32)
            StableAudio._modell = pipe.to(geraet)
        return StableAudio._modell

    def geraeusch(self, prompt, sekunden, schleife):
        import torch
        pipe = self.lade()
        erzeuger = torch.Generator(pipe.device).manual_seed(int.from_bytes(os.urandom(4), "little"))
        audio = pipe(prompt, negative_prompt="low quality, music, speech", num_inference_steps=100,
                     audio_end_in_s=min(47.0, sekunden or 3.0), num_waveforms_per_prompt=1,
                     generator=erzeuger).audios[0]
        return self.als_wav(audio.float().cpu().numpy(), pipe.vae.sampling_rate), "wav"


ANBIETER = {"elevenlabs": ElevenLabs, "fish": Fish, "gemini": Gemini, "voxcpm": VoxCPM,
            "stableaudio": StableAudio, "test": Test}


def pcm_zu_wav(pcm: bytes, rate: int) -> bytes:
    puffer = io.BytesIO()
    with wave.open(puffer, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm)
    return puffer.getvalue()


def ffmpeg_pruefen():
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg fehlt. Unter Windows: winget install ffmpeg (danach neues Terminal)")


def nach_ogg(quelle: Path, ziel: Path, filter_: str):
    ziel.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(quelle), "-af", filter_,
                        "-ar", "44100", "-ac", "1", "-c:a", "libvorbis", "-q:a", "5", str(ziel)],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"ffmpeg: {r.stderr.strip()[:400]}")


# Fassung fürs Spiel und Repo: mono, 24 kHz, Vorbis q2 (etwa ein Drittel von q5 bei 44,1 kHz).
# Die vollen Dateien (Rohdatei, bei Fish WAV, und q5-Ogg je Versuch) bleiben lokal in
# arbeit/vertonung/zeilen/<ID>/ und sind die Quelle für die Veröffentlichung (nicht löschen).
SPIEL_RATE, SPIEL_QUALITAET = 24000, 2


def spiel_ogg(quelle: Path, ziel: Path):
    ziel.parent.mkdir(parents=True, exist_ok=True)
    tmp = ziel.with_suffix(".tmp.ogg")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(quelle), "-ar", str(SPIEL_RATE),
                        "-ac", "1", "-c:a", "libvorbis", "-q:a", str(SPIEL_QUALITAET), str(tmp)],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"ffmpeg: {r.stderr.strip()[:400]}")
    tmp.replace(ziel)


def abtastrate(datei: Path) -> int:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                        "stream=sample_rate", "-of", "csv=p=0", str(datei)], capture_output=True, text=True)
    return int(r.stdout.strip() or 0)


def nach_flac(quelle: Path, ziel: Path, filter_: str):
    # areverse (Stille am Ende schneiden) gibt alles als einen Block aus; FLAC verträgt höchstens
    # 65535 Samples je Block, daher wieder in kleine Blöcke teilen.
    filter_ = ",".join(f for f in (filter_, "asetnsamples=n=4096:p=0") if f)
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(quelle), "-af", filter_,
                        "-ar", "44100", "-ac", "1", "-c:a", "flac", str(ziel)], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"ffmpeg: {r.stderr.strip()[:400]}")


_ZEILEN_CACHE: dict = {}


def _filter_fuer_id(id_: str) -> str:
    """Filterkette einer Zeile (für Meister aus älteren Läufen ohne FLAC)."""
    if not _ZEILEN_CACHE:
        haupt, neben, _ = figuren_lesen()
        _ZEILEN_CACHE.update(daten=stimmen_lesen(), betonung=betonung_lesen()[0], haupt=haupt, neben=neben,
                             zeilen={z["ID"]: z for z in zeilen_lesen()})
    c = _ZEILEN_CACHE
    z = c["zeilen"][id_]
    fig = figur_fuer(z, c["haupt"], c["neben"])
    return ffmpeg_filter(filter_fuer(z, fig, c["daten"], c["betonung"]))


def meister_ablegen(id_: str, wahl: int):
    """Beste Fassung (FLAC, verlustfrei, mit Filtern) für die Veröffentlichung nach
    assets/max/quelle/stimmen/<Sprache>/ (außerhalb des Repos)."""
    ordner = ARBEIT / "zeilen" / id_
    ziel = MEISTER / f"{id_}.flac"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    flac = ordner / f"{wahl}.flac"
    if not flac.exists():
        roh = next(ordner.glob(f"{wahl}_roh.*"), None)
        if roh is None:
            print(f"  {id_}: keine Rohdatei für Versuch {wahl}, kein Meister")
            return
        nach_flac(roh, flac, _filter_fuer_id(id_))
    shutil.copyfile(flac, ziel)


def befehl_meister(args) -> int:
    """Legt für alle übernommenen Zeilen die Meister-FLACs an (auch für ältere Läufe)."""
    ffmpeg_pruefen()
    n = 0
    for gew in sorted((ARBEIT / "zeilen").glob("*/gewaehlt")):
        id_ = gew.parent.name
        if (MEISTER / f"{id_}.flac").exists():
            continue
        meister_ablegen(id_, int(gew.read_text(encoding="utf-8").strip()))
        n += 1
    print(f"{n} Meister nach {MEISTER}")
    return 0


def befehl_verkleinern(args) -> int:
    """Bringt schon übernommene Sprachdateien im Spiel auf die kleine Spielfassung (einmalig;
    Dateien, die schon 24 kHz haben, bleiben unangetastet)."""
    ffmpeg_pruefen()
    ordner = GAME_AUDIO / "stimmen" / SPRACHE
    vorher = nachher = n = 0
    for datei in sorted(ordner.glob("*.ogg")):
        if abtastrate(datei) == SPIEL_RATE:
            continue
        vorher += datei.stat().st_size
        spiel_ogg(datei, datei)
        nachher += datei.stat().st_size
        n += 1
    print(f"{n} Dateien verkleinert: {vorher / 1e6:.1f} MB → {nachher / 1e6:.1f} MB")
    return 0


# ---------------------------------------------------------------------------------------------
# Kosten

def kosten_merken(anbieter: str, art: str, zeichen: int, dollar: float):
    ARBEIT.mkdir(parents=True, exist_ok=True)
    pfad = ARBEIT / "kosten.csv"
    neu = not pfad.exists()
    with pfad.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if neu:
            w.writerow(["Datum", "Anbieter", "Art", "Zeichen", "Dollar (geschätzt)"])
        w.writerow([date.today().isoformat(), anbieter, art, zeichen, f"{dollar:.2f}"])


def freigabe(beschreibung: str, dollar: float, grenze: float, los: bool) -> bool:
    print(f"\n{beschreibung}\nGeschätzte Kosten: {dollar:.2f} $ (Grenze {grenze:.2f} $)")
    if dollar > grenze:
        print("Über der Grenze. Mit --grenze höher setzen oder weniger auswählen (--figur, --abschnitt).")
        return False
    if not los:
        print("Probelauf. Erst mit --los wird erzeugt und bezahlt.")
        return False
    return True


# ---------------------------------------------------------------------------------------------
# Befehle

def befehl_pruefen(args) -> int:
    haupt, neben, fehler = figuren_lesen()
    daten = stimmen_lesen()
    betonung, f2 = betonung_lesen()
    fehler += f2
    zeilen = zeilen_lesen()
    ids = {z["ID"] for z in zeilen} | {z["Basis"] for z in zeilen}
    hinweise = []

    arten, zeichen, ohne_stimme, mit_betonung, kosten_je, stumm = {}, 0, set(), 0, 0.0, 0
    bytes_gesamt = 0
    for z in zeilen:
        fig = figur_fuer(z, haupt, neben)
        if not fig:
            fehler.append(f"{z['ID']}: Sprecher „{z['Sprecher']}“ ({z['Kürzel']}) hat in 04-audio.md "
                          "weder eine Stimme noch eine Nebenstimme")
            continue
        arten[fig.art] = arten.get(fig.art, 0) + 1
        if fig.art not in ("stimme", "variante"):
            continue
        gesprochen = sprechtext(z, betonung)
        if gesprochen is None:
            stumm += 1
            continue
        zeichen += len(gesprochen)
        sf = stimm_figur(fig, daten, haupt)
        anb = anbieter_name(sf.name, daten)
        byte_mit_versuchen = anfrage_bytes(z, fig, betonung) * versuche_fuer(z, betonung, 1)
        bytes_gesamt += byte_mit_versuchen
        kosten_je += byte_mit_versuchen / 1e6 * preis_je_mio(anb, daten)
        if not (daten["stimmen"].get(sf.name) or {}).get(anb):
            ohne_stimme.add(sf.name)
        if z["ID"] in betonung or z["Basis"] in betonung:
            mit_betonung += 1
    for id_ in sorted(set(betonung) - ids):
        fehler.append(f"docs/audio/betonung: {id_} gibt es im Skript nicht (mehr)")
    f3, h3 = betont_pruefen(zeilen, betonung)
    fehler += f3
    hinweise += h3
    blasen = {}
    for z in zeilen:
        blasen[z["Basis"]] = blasen.get(z["Basis"], 0) + 1
    for id_, e in sorted(betonung.items()):
        if e.sprechtext and id_ in blasen and blasen[id_] > 1:
            n = len(e.sprechtext.split("//"))
            if n > 1 and n != blasen[id_]:
                fehler.append(f"docs/audio/betonung: {id_}: Sprechtext hat {n} Teile, die Zeile "
                              f"{blasen[id_]} Blasen (mit // trennen)")
    for z in zeilen:
        t = sprechtext(z, betonung)
        if t and not re.search(r"\w", t):
            hinweise.append(f"{z['ID']}: nur Satzzeichen („{t}“); Sprechtext „-“ setzen "
                            "(stumm) oder Laute ausschreiben")
    namen = set(haupt) | {f.name for f in neben.values()}
    for name, anb in daten["anbieter_je_figur"].items():
        if anb not in ANBIETER:
            fehler.append(f"docs/audio/stimmen.yaml: anbieter_je_figur {name}: „{anb}“ unbekannt")
    for name in sorted(set(daten["stimmen"]) | set(daten["eigene_stimme"]) | set(daten["abschnitt_filter"])
                       | set(daten["anbieter_je_figur"]) | set(daten["tempo"])):
        if name not in namen:
            fehler.append(f"docs/audio/stimmen.yaml: Figur „{name}“ gibt es in 04-audio.md nicht")
    for name, je in daten["stimmen"].items():
        probe = (je or {}).get("voxcpm")
        if probe and not ((ROOT / probe).exists() and (ROOT / probe).with_suffix(".txt").exists()):
            fehler.append(f"docs/audio/stimmen.yaml: Stimmprobe {probe} von {name} fehlt (mit .txt)")
    for f in list(haupt.values()) + list(neben.values()):
        if f.name in daten["eigene_stimme"]:
            continue   # bekommt eine eigene Stimme, die Beschreibung geht in den Entwurf
        for u in f.unbekannt:
            hinweise.append(f"{f.name}: „{u}“ macht das Werkzeug nicht, von Hand nacharbeiten")

    vertont = vertont_lesen()
    text_je_id = {z["ID"]: sprechtext(z, betonung) or "" for z in zeilen}
    veraltet = [i for i, v in vertont.items()
                if i in text_je_id and v["Textprüfsumme"] != pruefsumme(text_je_id[i])]
    verwaist = [i for i in vertont if i not in text_je_id]
    ordner = GAME_AUDIO / "stimmen" / SPRACHE
    ohne_beleg = [p.stem for p in ordner.glob("*.ogg") if p.stem not in vertont] if ordner.is_dir() else []

    print("Vertonung (Stand):")
    print(f"  Sprechblasen          {len(zeilen):6}   davon " +
          ", ".join(f"{k} {v}" for k, v in sorted(arten.items())))
    print(f"  zu sprechen, Zeichen  {zeichen:6}   ({bytes_gesamt} Bytes mit Anweisungen und allen "
          f"Versuchen, grob {kosten_je:.0f} $ für alles mit den eingestellten Anbietern und Preisen)")
    print(f"  mit Sprechanweisung   {mit_betonung:6}")
    print(f"  bewusst stumm         {stumm:6}   (Sprechtext „-“)")
    print(f"  vertont               {len(vertont):6}   veraltet {len(veraltet)}, ohne Zeile {len(verwaist)}")
    if ohne_stimme:
        print(f"  ohne gewählte Stimme  {len(ohne_stimme):6}   " + ", ".join(sorted(ohne_stimme)))
    for i in veraltet[:20]:
        hinweise.append(f"{i}: Text hat sich seit der Aufnahme geändert, neu erzeugen")
    for i in verwaist[:20]:
        hinweise.append(f"{i}: Aufnahme ohne Zeile im Skript (gelöscht oder umbenannt)")
    if ohne_beleg:
        hinweise.append(f"{len(ohne_beleg)} Dateien in game/audio/stimmen/{SPRACHE} ohne Eintrag in "
                        "docs/audio/vertont.csv")
    if hinweise:
        print(f"\n{len(hinweise)} Hinweise:")
        for h in hinweise:
            print("  " + h)
    if fehler:
        print(f"\n{len(fehler)} Fehler:")
        for f_ in fehler:
            print("  " + f_)
    return 1 if fehler else 0


def befehl_figuren(args) -> int:
    haupt, neben, _ = figuren_lesen()
    daten = stimmen_lesen()
    zaehler = {}
    for z in zeilen_lesen():
        fig = figur_fuer(z, haupt, neben)
        if fig:
            zaehler[(fig.name, fig.abschnitt)] = zaehler.get((fig.name, fig.abschnitt), 0) + 1
    for f in list(haupt.values()) + list(neben.values()):
        sf = stimm_figur(f, daten, haupt) if f.art == "variante" else f
        wahl = (daten["stimmen"].get(sf.name) or {}).get(daten["anbieter"], "–")
        extra = []
        if f.filter:
            extra.append("Filter " + " ".join(f"{e}{'' if w == 1.0 else w}" for e, w in f.filter))
        if f.ton:
            extra.append("Ton " + ", ".join(f.ton))
        quelle = f"Stimme von {sf.name}" if sf is not f else f.art
        print(f"{f.kuerzel:4} {f.name:28} {f.abschnitt or 'alle':8} {zaehler.get((f.name, f.abschnitt), 0):5} "
              f"Zeilen  {quelle:24} {wahl:24} {'; '.join(extra)}")
    return 0


def probe_text(fig: Figur, zeilen: list[dict], haupt, neben) -> str:
    eigene = [z["Text"] for z in zeilen if figur_fuer(z, haupt, neben) is fig and len(z["Text"]) > 25]
    eigene.sort(key=len, reverse=True)
    text = ""
    for t in eigene:
        if len(text) + len(t) > 300:
            continue
        text = f"{text} {t}".strip()
    if len(text) < 100:   # ElevenLabs verlangt mindestens 100 Zeichen
        text = (text + " Also gut. Ich sag das jetzt einmal ganz in Ruhe, damit es jeder versteht: "
                "So ist das, und nicht anders.").strip()
    return text[:1000]


def befehl_vorschlagen(args) -> int:
    haupt, neben, _ = figuren_lesen()
    daten = stimmen_lesen()
    zeilen = zeilen_lesen()
    eigene = [f for f in neben.values() if f.name in daten["eigene_stimme"]]
    kandidaten = [f for f in list(haupt.values()) + eigene if f.art == "stimme" or f in eigene]
    if args.figur:
        kandidaten = [f for f in kandidaten if f.name == args.figur or f.kuerzel == args.figur]
        if not kandidaten:
            raise SystemExit(f"Figur {args.figur} nicht gefunden oder ohne eigene Stimme")
    elif not args.neu:
        kandidaten = [f for f in kandidaten if not (daten["stimmen"].get(f.name) or {}).get(
            anbieter_name(f.name, daten, args.anbieter))]
    for f in eigene:
        if not f.prompt:
            f.prompt = f"{haupt[f.eltern].prompt}. Variation: {f.loesung}"
    gruppen = {}
    for f in kandidaten:
        gruppen.setdefault(anbieter_name(f.name, daten, args.anbieter), []).append(f)
    dollar = sum(len(fs) * PREIS_STIMMENTWURF.get(a, 0) for a, fs in gruppen.items())
    if not freigabe("Stimmen-Vorschläge für " + "; ".join(
            f"{a}: {', '.join(f.name for f in fs)}" for a, fs in sorted(gruppen.items())),
            dollar, args.grenze, args.los):
        return 0
    for name, figuren in sorted(gruppen.items()):
        anbieter = ANBIETER[name](daten)
        anbieter.bereit()
        for f in figuren:
            ordner = ARBEIT / "entwuerfe" / anbieter.name / f.name
            if ordner.exists():
                shutil.rmtree(ordner)
            ordner.mkdir(parents=True)
            probe = probe_text(f, zeilen, haupt, neben)
            for i, (audio, endung, eid) in enumerate(anbieter.entwuerfe(f, probe), start=1):
                (ordner / f"{i}.{endung}").write_bytes(audio)
                (ordner / f"{i}.id").write_text(eid, encoding="utf-8")
            (ordner / "probe.txt").write_text(probe, encoding="utf-8")
            print(f"  {f.name}: Vorschläge in {ordner.relative_to(ROOT)}")
        kosten_merken(name, "Stimmen-Vorschläge", 0,
                      len(figuren) * PREIS_STIMMENTWURF.get(name, 0))
    hoerseite_schreiben()
    return 0


def befehl_erzeugen(args) -> int:
    haupt, neben, _ = figuren_lesen()
    daten = stimmen_lesen()
    instanzen = {}

    def anbieter_fuer(name):
        if name not in instanzen:
            instanzen[name] = ANBIETER[name](daten)
        return instanzen[name]
    betonung, _ = betonung_lesen()
    vertont = vertont_lesen()
    auftraege, fehlende = [], set()
    for z in zeilen_lesen():
        if args.abschnitt and z["Abschnitt"] not in args.abschnitt.split(","):
            continue
        if args.zeilen and z["ID"] not in args.zeilen.split(",") and z["Basis"] not in args.zeilen.split(","):
            continue
        fig = figur_fuer(z, haupt, neben)
        if not fig or fig.art not in ("stimme", "variante"):
            continue
        if args.figur and args.figur not in (fig.name, fig.kuerzel):
            continue
        gesprochen = sprechtext(z, betonung)
        if gesprochen is None:
            continue
        v = vertont.get(z["ID"])
        if v and v["Textprüfsumme"] == pruefsumme(gesprochen) and not args.neu:
            continue
        sf = stimm_figur(fig, daten, haupt)
        anbieter = anbieter_fuer(anbieter_name(sf.name, daten, args.anbieter))
        stimme = (daten["stimmen"].get(sf.name) or {}).get(anbieter.name)
        if not stimme and anbieter.name != "test":
            fehlende.add(f"{sf.name} ({anbieter.name})")
            continue
        auftraege.append((z, fig, sf, stimme or f"test-{sf.kuerzel}", anbieter))
    if fehlende:
        print("Ohne gewählte Stimme übersprungen: " + ", ".join(sorted(fehlende)))
    if not auftraege:
        print("Nichts zu erzeugen.")
        return 0
    je_anbieter = {}
    for z, fig, _sf, _st, anb in auftraege:
        je_anbieter[anb.name] = je_anbieter.get(anb.name, 0) + anfrage_bytes(z, fig, betonung) * versuche_fuer(
            z, betonung, args.versuche)
    zeichen = sum(je_anbieter.values())
    dollar = sum(n / 1e6 * preis_je_mio(a, daten) for a, n in je_anbieter.items())
    if not freigabe(f"{len(auftraege)} Sprechblasen ({SPRACHE}), {zeichen} Bytes mit allen Versuchen ("
                    + ", ".join(f"{a} {n}" for a, n in sorted(je_anbieter.items())) + ")",
                    dollar, args.grenze, args.los):
        return 0
    for anb in instanzen.values():
        if anb.name in je_anbieter:
            anb.bereit()
    ffmpeg_pruefen()
    ziel_ordner = GAME_AUDIO / "stimmen" / SPRACHE
    for n, (z, fig, sf, stimme, anbieter) in enumerate(auftraege, start=1):
        ton = anweisung(z, fig, betonung)
        gesprochen = betont_text(z, betonung, anbieter)
        text = anbieter.text_mit_anweisung(gesprochen, ton, sf)
        ordner = ARBEIT / "zeilen" / z["ID"]
        if ordner.exists():
            shutil.rmtree(ordner)
        ordner.mkdir(parents=True)
        versuche = versuche_fuer(z, betonung, args.versuche)
        for i in range(1, versuche + 1):
            audio, endung = anbieter.sprechen(stimme, gesprochen, ton, sf)
            roh = ordner / f"{i}_roh.{endung}"
            roh.write_bytes(audio)
            fk = ffmpeg_filter(filter_fuer(z, fig, daten, betonung))
            nach_ogg(roh, ordner / f"{i}.ogg", fk)
            nach_flac(roh, ordner / f"{i}.flac", fk)
        (ordner / "info.json").write_text(json.dumps({
            "ID": z["ID"], "Sprecher": z["Sprecher"], "Text": z["Text"],
            "Sprechtext": sprechtext(z, betonung), "Anfrage": text,
            "Anbieter": anbieter.name, "Stimme": stimme,
            "Betonung": ton}, ensure_ascii=False, indent=1), encoding="utf-8")
        if versuche == 1:
            uebernehmen_zeile(z["ID"], 1, ziel_ordner, vertont)
        print(f"  [{n}/{len(auftraege)}] {z['ID']}  {versuche} Versuch(e)")
    vertont_schreiben(vertont)
    for a, n in je_anbieter.items():
        kosten_merken(a, "Zeilen", n, n / 1e6 * preis_je_mio(a, daten))
    hoerseite_schreiben()
    return 0


def uebernehmen_zeile(id_: str, wahl: int, ziel_ordner: Path, vertont: dict):
    ordner = ARBEIT / "zeilen" / id_
    info = json.loads((ordner / "info.json").read_text(encoding="utf-8"))
    ziel_ordner.mkdir(parents=True, exist_ok=True)
    spiel_ogg(ordner / f"{wahl}.ogg", ziel_ordner / f"{id_}.ogg")
    meister_ablegen(id_, wahl)
    vertont[id_] = {"ID": id_, "Textprüfsumme": pruefsumme(info.get("Sprechtext") or info["Text"]),
                    "Anbieter": info["Anbieter"], "Stimme": info["Stimme"],
                    "Betonung": info["Betonung"], "Datum": date.today().isoformat()}
    (ordner / "gewaehlt").write_text(str(wahl), encoding="utf-8")


def geraeusch_liste() -> list[tuple[str, str]]:
    out = []
    for kopf, zeilen in md_tabellen(DOKU):
        if kopf and kopf[0] == "Kennung":
            out += [(z[0], z[1]) for z in zeilen if len(z) > 1]
    return out


def befehl_geraeusche(args) -> int:
    daten = stimmen_lesen()
    anbieter = ANBIETER[args.anbieter or daten.get("geraeusch_anbieter", "elevenlabs")](daten)
    if not hasattr(anbieter, "geraeusch"):
        raise SystemExit(f"{anbieter.name} erzeugt keine Geräusche (elevenlabs, stableaudio oder test)")
    ordner_spiel = GAME_AUDIO / "geraeusche"
    da = {p.stem for p in ordner_spiel.glob("*")} if ordner_spiel.is_dir() else set()
    liste = [(k, p) for k, p in geraeusch_liste()
             if (args.kennung and k in args.kennung.split(",")) or (not args.kennung and k not in da)]
    dollar = len(liste) * args.varianten * PREIS_GERAEUSCH.get(anbieter.name, 0)
    if not freigabe(f"{len(liste)} Geräusche mit je {args.varianten} Varianten ({anbieter.name})",
                    dollar, args.grenze, args.los):
        return 0
    anbieter.bereit()
    ffmpeg_pruefen()
    for kennung, prompt in liste:
        m = re.search(r"(\d+(?:\.\d+)?)\s*seconds?", prompt)
        sekunden = float(m.group(1)) if m else None
        schleife = "loop" in prompt.lower()
        ordner = ARBEIT / "geraeusche" / kennung
        if ordner.exists():
            shutil.rmtree(ordner)
        ordner.mkdir(parents=True)
        for i in range(1, args.varianten + 1):
            audio, endung = anbieter.geraeusch(prompt, sekunden, schleife)
            roh = ordner / f"{i}_roh.{endung}"
            roh.write_bytes(audio)
            nach_ogg(roh, ordner / f"{i}.ogg", "loudnorm=I=-20:TP=-1.5:LRA=11")
        (ordner / "info.json").write_text(json.dumps({"Kennung": kennung, "Prompt": prompt},
                                                     ensure_ascii=False), encoding="utf-8")
        print(f"  {kennung}: {args.varianten} Varianten")
    kosten_merken(anbieter.name, "Geräusche", 0, dollar)
    hoerseite_schreiben()
    return 0


def hoerseite_schreiben() -> Path:
    """Eine Seite mit allen offenen Entwürfen, Versuchen und Geräuschen."""
    ARBEIT.mkdir(parents=True, exist_ok=True)
    abschnitte = []

    def gruppe(art, id_, titel, unter, dateien, gewaehlt):
        knoepfe = "".join(
            f'<label><input type="radio" name="{art}|{html.escape(id_)}" value="{i}"'
            f'{" checked" if str(i) == gewaehlt else ""}> {i} '
            f'<audio controls preload="none" src="{html.escape(p)}"></audio></label>'
            for i, p in dateien)
        return (f'<div class="g"><b>{html.escape(titel)}</b><div class="u">{html.escape(unter)}</div>'
                f'{knoepfe}</div>')

    teile = []
    for anb in sorted((ARBEIT / "entwuerfe").glob("*")) if (ARBEIT / "entwuerfe").is_dir() else []:
        for ordner in sorted(anb.iterdir()):
            dateien = [(int(p.stem), p.relative_to(ARBEIT).as_posix())
                       for p in sorted(ordner.glob("[0-9]*.*")) if p.suffix != ".id"]
            probe = (ordner / "probe.txt").read_text(encoding="utf-8") if (ordner / "probe.txt").exists() else ""
            teile.append(gruppe(f"stimme:{anb.name}", ordner.name, f"{ordner.name} ({anb.name})", probe,
                                dateien, ""))
    if teile:
        abschnitte.append(("Stimmen", teile))
    teile = []
    for ordner in sorted((ARBEIT / "zeilen").glob("*")) if (ARBEIT / "zeilen").is_dir() else []:
        if not (ordner / "info.json").exists():
            continue
        info = json.loads((ordner / "info.json").read_text(encoding="utf-8"))
        dateien = [(int(p.stem), p.relative_to(ARBEIT).as_posix()) for p in sorted(ordner.glob("[0-9].ogg"))
                   + sorted(ordner.glob("[0-9][0-9].ogg"))]
        if (ordner / "gewaehlt").exists():
            continue
        gew = (ordner / "gewaehlt").read_text().strip() if (ordner / "gewaehlt").exists() else ""
        teile.append(gruppe("zeile", ordner.name, f"{ordner.name} · {info['Sprecher']}",
                            f"{info['Text']}  [{info['Betonung']}]", dateien, gew))
    if teile:
        abschnitte.append(("Zeilen mit mehreren Versuchen", teile))
    teile = []
    for ordner in sorted((ARBEIT / "geraeusche").glob("*")) if (ARBEIT / "geraeusche").is_dir() else []:
        if not (ordner / "info.json").exists():
            continue
        info = json.loads((ordner / "info.json").read_text(encoding="utf-8"))
        dateien = [(int(p.stem), p.relative_to(ARBEIT).as_posix()) for p in sorted(ordner.glob("*.ogg"))]
        teile.append(gruppe("geraeusch", ordner.name, ordner.name, info["Prompt"], dateien, ""))
    if teile:
        abschnitte.append(("Geräusche", teile))

    inhalt = "".join(f"<h2>{t}</h2>{''.join(g)}" for t, g in abschnitte) or "<p>Nichts offen.</p>"
    seite = f"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Hörseite</title>
<style>
:root{{--bg:#faf8f4;--fg:#222;--mut:#666;--rand:#ddd}}
@media (prefers-color-scheme:dark){{:root{{--bg:#1c1b19;--fg:#eee;--mut:#aaa;--rand:#444}}}}
body{{font:15px system-ui,sans-serif;background:var(--bg);color:var(--fg);margin:0 auto;max-width:980px;padding:16px}}
.g{{border-bottom:1px solid var(--rand);padding:10px 0}} .u{{color:var(--mut);margin:4px 0 6px}}
label{{display:inline-flex;align-items:center;gap:4px;margin:2px 14px 2px 0}} audio{{height:30px}}
button{{position:sticky;top:8px;font-size:16px;padding:8px 14px}}
</style></head><body>
<h1>Hörseite Couch Quest</h1>
<p>Je Eintrag eine Nummer wählen, dann „Auswahl speichern“. Die Datei <code>auswahl.json</code> landet in
Downloads; danach <code>python tools/vertonung.py uebernehmen</code>.</p>
<button onclick="speichern()">Auswahl speichern</button>
{inhalt}
<script>
function speichern(){{
  const wahl=[...document.querySelectorAll('input[type=radio]:checked')].map(e=>{{
    const [art,id]=e.name.split('|');return {{art,id,wahl:+e.value}};}});
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([JSON.stringify(wahl,null,1)],{{type:'application/json'}}));
  a.download='auswahl.json';a.click();
}}
</script></body></html>"""
    pfad = ARBEIT / "hoerseite.html"
    pfad.write_text(seite, encoding="utf-8")
    print(f"Hörseite: {pfad}")
    return pfad


def befehl_hoerseite(args) -> int:
    hoerseite_schreiben()
    return 0


def befehl_uebernehmen(args) -> int:
    pfad = Path(args.datei) if args.datei else None
    if not pfad:
        kandidaten = sorted((Path.home() / "Downloads").glob("auswahl*.json"),
                            key=lambda p: p.stat().st_mtime)
        if not kandidaten:
            raise SystemExit("Keine auswahl.json in Downloads gefunden; Pfad angeben")
        pfad = kandidaten[-1]
    wahl = json.loads(pfad.read_text(encoding="utf-8"))
    haupt, neben, _ = figuren_lesen()
    figuren = dict(haupt) | {f.name: f for f in neben.values()}
    daten = stimmen_lesen()
    vertont = vertont_lesen()
    stimmen_geaendert = zeilen_geaendert = 0
    for w in wahl:
        art, id_, n = w["art"], w["id"], int(w["wahl"])
        if art.startswith("stimme:"):
            anb_name = art.split(":", 1)[1]
            anbieter = ANBIETER[anb_name](daten)
            anbieter.bereit()
            ordner = ARBEIT / "entwuerfe" / anb_name / id_
            eid = (ordner / f"{n}.id").read_text(encoding="utf-8").strip()
            datei = next(p for p in ordner.glob(f"{n}.*") if p.suffix != ".id")
            stimme = anbieter.entwurf_speichern(figuren[id_], eid, datei)
            daten["stimmen"].setdefault(id_, {})[anb_name] = stimme
            shutil.rmtree(ordner)
            stimmen_geaendert += 1
            print(f"  Stimme {id_} ({anb_name}): {stimme}")
        elif art == "zeile":
            uebernehmen_zeile(id_, n, GAME_AUDIO / "stimmen" / SPRACHE, vertont)
            zeilen_geaendert += 1
        elif art == "geraeusch":
            ziel = GAME_AUDIO / "geraeusche" / f"{id_}.ogg"
            ziel.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ARBEIT / "geraeusche" / id_ / f"{n}.ogg", ziel)
            shutil.rmtree(ARBEIT / "geraeusche" / id_)
            print(f"  Geräusch {id_}: Variante {n}")
    if stimmen_geaendert:
        stimmen_schreiben(daten)
    if zeilen_geaendert:
        vertont_schreiben(vertont)
        print(f"  {zeilen_geaendert} Zeilen übernommen")
    hoerseite_schreiben()
    return 0


def befehl_waehlen(args) -> int:
    daten = stimmen_lesen()
    haupt, neben, _ = figuren_lesen()
    if args.figur not in haupt and args.figur not in {f.name for f in neben.values()}:
        raise SystemExit(f"Figur {args.figur} gibt es in 04-audio.md nicht")
    daten["stimmen"].setdefault(args.figur, {})[args.anbieter or daten["anbieter"]] = args.id
    stimmen_schreiben(daten)
    print(f"{args.figur}: {args.id}")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--sprache", choices=SPRACHEN,
                   help="Sprache der Aufnahmen (Text, Betont/Sprechtext-Spalten, Ablage); Standard de, "
                        "die Prüfung ohne Angabe prüft alle Sprachen")
    u = p.add_subparsers(dest="befehl")
    u.add_parser("pruefen")
    u.add_parser("figuren")
    s = u.add_parser("vorschlagen")
    s.add_argument("--figur")
    s.add_argument("--anbieter", choices=ANBIETER)
    s.add_argument("--neu", action="store_true", help="auch Figuren mit gewählter Stimme")
    s.add_argument("--grenze", type=float, default=5.0)
    s.add_argument("--los", action="store_true")
    s = u.add_parser("erzeugen")
    s.add_argument("--abschnitt", help="P0, W1 … (mehrere mit Komma)")
    s.add_argument("--figur")
    s.add_argument("--zeilen", help="einzelne Zeilen-IDs mit Komma")
    s.add_argument("--anbieter", choices=ANBIETER)
    s.add_argument("--versuche", type=int, default=1)
    s.add_argument("--neu", action="store_true", help="auch schon vertonte Zeilen")
    s.add_argument("--grenze", type=float, default=10.0)
    s.add_argument("--los", action="store_true")
    s = u.add_parser("geraeusche")
    s.add_argument("--kennung", help="einzelne Kennungen mit Komma; sonst alle fehlenden")
    s.add_argument("--anbieter", choices=("elevenlabs", "stableaudio", "test"))
    s.add_argument("--varianten", type=int, default=3)
    s.add_argument("--grenze", type=float, default=10.0)
    s.add_argument("--los", action="store_true")
    u.add_parser("hoerseite")
    s = u.add_parser("uebernehmen")
    s.add_argument("datei", nargs="?")
    u.add_parser("verkleinern", help="Sprachdateien im Spiel auf die kleine Fassung bringen")
    u.add_parser("meister", help="Meister-FLACs für alle übernommenen Zeilen anlegen")
    s = u.add_parser("waehlen")
    s.add_argument("figur")
    s.add_argument("--id", required=True)
    s.add_argument("--anbieter", choices=ANBIETER)
    args = p.parse_args()
    if args.befehl in (None, "pruefen") and not args.sprache:
        ergebnis = 0
        for sprache in SPRACHEN:
            print(f"== Sprache {sprache} ==")
            sprache_setzen(sprache)
            ergebnis = max(ergebnis, befehl_pruefen(args))
        return ergebnis
    sprache_setzen(args.sprache or "de")
    befehle = {None: befehl_pruefen, "pruefen": befehl_pruefen, "figuren": befehl_figuren,
               "vorschlagen": befehl_vorschlagen, "erzeugen": befehl_erzeugen,
               "geraeusche": befehl_geraeusche, "hoerseite": befehl_hoerseite,
               "uebernehmen": befehl_uebernehmen, "waehlen": befehl_waehlen,
               "verkleinern": befehl_verkleinern, "meister": befehl_meister}
    return befehle[args.befehl](args)


if __name__ == "__main__":
    sys.exit(main())
