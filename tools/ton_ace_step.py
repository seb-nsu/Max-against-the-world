#!/usr/bin/env python3
"""Musik, Jingles, Geräusche und Sprechproben mit ACE-Step 1.5 erzeugen (Entwürfe).

ACE-Step läuft auf dem Spiele-PC über ComfyUI; das Skript der Spiele-Basis
(`werkzeuge/skripte/ace_step.py`, Doku `werkzeuge/ton.md`) erzeugt jede Datei einzeln.
Dieses Werkzeug macht daraus einen Stapel für Couch Quest:

  auftraege      schreibt die Auftragsliste (JSON) aus docs/04-audio.md und dem Skript
  erzeugen       arbeitet die Liste auf dem PC ab (überspringt fertige Dateien)
  nachbearbeiten schneidet die Rohdateien zu (Länge, Stille, Lautheit) und legt sie nach game/audio/

Beispiele (PC, Windows):
  python tools/ton_ace_step.py auftraege --aus <ordner>/auftraege.json
  python tools/ton_ace_step.py erzeugen --auftraege <ordner>/auftraege.json --roh <ordner>
  python tools/ton_ace_step.py nachbearbeiten --roh <ordner>

Lizenz: Code von ACE-Step 1.5 ist MIT; ob die Lizenz der Gewichte die finale Nutzung deckt,
ist noch offen (siehe docs/04-audio.md, „ACE-Step-Entwürfe“). Bis dahin sind alle Dateien Entwürfe.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

ACE_STEP = Path(r"E:\Claude\Spiele-Basis\werkzeuge\skripte\ace_step.py")
SPIEL_AUDIO = ROOT / "game" / "audio"

# Düstere Stücke bekommen a-Moll statt C-Dur (04-audio.md, Leitmotiv).
MOLL = {"w1_wald", "w3_unterstadt", "w3_basis", "w3_kern", "w4_testbild", "w4_mitternacht", "w4_spukhaus"}
LOOP_SEKUNDEN = 60          # Entwürfe: 60 s statt 90 s, hält das Repo klein
MUSIK_BAUSTEIN = "retro game soundtrack, warm and clean mix"

# Jingles stehen in 04-audio.md nur als Liste; Prompts nach dem dortigen Schema.
JINGLES = {
    "aufgehoben": ("short bright happy sting, plucked guitar and glockenspiel, item collected", 2),
    "geloest": ("short triumphant puzzle solved sting, pizzicato strings and a bright chime", 3),
    "welt_geschafft": ("short victorious fanfare sting, brass and timpani, world completed, cheerful", 5),
    "falsch": ("short comic failure sting, sad trombone wah wah wah", 2),
    "lachkonserve": ("studio audience laughter, 1990s sitcom laugh track, warm crowd laughing", 4),
    "gluecksrad": ("short game show prize win sting, brass fanfare, bells and applause", 4),
}

# Gesungene Stücke: Text aus dem Skript (Zeilen der Liste LIED in klang_einsatz.gd).
LIEDTEXT = {
    "lied_goblin": ["W1_BERG_GO1_0620", "W1_BERG_GO1_0630"],
    "lied_waldemar": ["W1_WALD_WAL_0490", "W1_WALD_WAL_0500"],
}

# Geräusche, die als Schleife laufen (Atmosphäre); alle anderen sind einzelne Laute.
SCHLEIFEN = {"uhr_ticken", "kuehlregal", "taverne_stimmen", "w1_atmo", "w2_atmo", "w3_atmo", "w4_atmo",
             "stadion_jubel", "regen_strasse", "laser", "rauschen"}
# Länge einzelner Laute in Sekunden (Rest: 1,5 s).
LAENGE = {"zappomat_sog": 3, "gong": 3, "dosenoeffner": 3, "radiowecker": 4, "eieruhr": 4, "muellpresse": 4,
          "schleusentor": 3, "telefonzelle": 3, "schnarchen": 4, "pixel_schnurren": 3, "sanduhr": 3,
          "stein_schleifen": 3, "fernseher_an": 2.5, "werbeblock_start": 2.5, "piepsi": 2, "loewe": 2.5,
          "zombie": 2.5, "hologramm": 2, "rueckspulen": 2, "gluecksrad_ticken": 4, "lichtroehre": 2,
          "hebel": 2, "zeitfaehre": 3, "tuergong": 2, "ziege": 2, "huhn": 2, "frosch": 1.5,
          "krokodil_platschen": 2, "badewanne": 2, "kanal_rauschen": 1.5, "portalgeraet": 1.5,
          "code_sicht": 1.5, "glitch": 1, "takt": 0.3, "tanz_schritt": 0.5, "ui_klick": 0.3, "fehler": 0.8,
          "seite": 1, "inventar": 1, "kombinieren": 1, "speichern": 1.5, "notiz": 1.5, "nahansicht": 1,
          "hinweis": 1, "wechsel": 1, "umschalten": 1, "pause": 1, "comic_schlag": 1, "amboss": 1.5,
          "korken": 1, "zauberfunken": 1.5, "diskus": 1.5, "terminal": 1.5, "gummihuhn": 1}

# Sprechproben: Figur aus der Stimmen-Tabelle, Sprecherkürzel, zwei Seeds je Figur.
SPRECHPROBEN = ["Max", "Pixel", "Opa (Konrad)", "Zeldina", "Toadi", "Waldemar (Troll)", "Gerd Glück",
                "M.U.T.T.I."]


def doku_tabellen() -> list[tuple[list[str], list[list[str]]]]:
    from vertonung import DOKU, md_tabellen   # erst hier: „erzeugen“ läuft auch ohne Repo-Umgebung
    return md_tabellen(DOKU)


def bpm_aus(text: str) -> tuple[int | None, str]:
    m = re.search(r",?\s*(?:4/4 at )?(\d{2,3})\s*BPM", text)
    if not m:
        return None, text
    return int(m.group(1)), (text[:m.start()] + text[m.end():]).strip(" ,")


def sekunden_aus(text: str) -> tuple[float | None, str]:
    m = re.search(r",?\s*(\d+)\s*seconds?", text)
    if not m:
        return None, text
    return float(m.group(1)), (text[:m.start()] + text[m.end():]).strip(" ,")


def auftraege_bauen() -> list[dict]:
    from vertonung import zeilen_lesen
    zeilen = {z["ID"]: z for z in zeilen_lesen()}
    out: list[dict] = []
    for kopf, rows in doku_tabellen():
        if kopf[:2] == ["ID", "Stück"] and kopf[-1] == "Prompt":
            for r in rows:
                id_, prompt = r[0], r[-1]
                bpm, rest = bpm_aus(prompt)
                dauer, rest = sekunden_aus(rest)
                rest = rest.replace(", not a loop", "").replace("not a loop", "").strip(" ,")
                lied = id_.startswith("lied_")
                dauer = dauer or LOOP_SEKUNDEN
                job = {"art": "musik", "id": id_, "bpm": bpm or 100,
                       "tonart": "A minor" if id_ in MOLL else "C major",
                       "sekunden": max(dauer + 4, 10) if dauer < 20 else dauer, "laenge": dauer,
                       "sprache": "de" if lied else "en"}
                if lied and id_ in LIEDTEXT:
                    job["tags"] = rest.replace("German lyrics", "German vocals").replace(", loopable", "")
                    job["lyrics"] = "[verse]\n" + "\n".join(zeilen[k]["Text"] for k in LIEDTEXT[id_] if k in zeilen)
                else:
                    # Dr. Werbepauses Jingle hat keine gesungene Zeile im Skript: Hook ohne Text.
                    rest = rest.replace(", German lyrics", "").replace("cheerful choir", "cheerful choir humming")
                    job["tags"] = f"[Instrumental] {rest}, {MUSIK_BAUSTEIN}"
                out.append(job)
        elif kopf and kopf[0] == "Kennung":
            for r in rows:
                id_, prompt = r[0], r[1]
                if id_ == "lachkonserve":       # liegt als Jingle unter audio/jingles/
                    continue
                schleife = id_ in SCHLEIFEN
                prompt = re.sub(r",?\s*loop$", "", prompt).strip()
                out.append({"art": "geraeusch", "id": id_, "schleife": schleife,
                            "tags": f"[Instrumental] sound effect, foley recording, no music, no melody, {prompt}",
                            "bpm": 90, "tonart": "C major", "sekunden": 30 if schleife else 8,
                            "laenge": None if schleife else LAENGE.get(id_, 1.5), "sprache": "en"})
    for id_, (prompt, dauer) in JINGLES.items():
        out.append({"art": "jingle", "id": id_, "tags": f"[Instrumental] {prompt}, {MUSIK_BAUSTEIN}",
                    "bpm": 110, "tonart": "C major", "sekunden": max(dauer + 4, 8), "laenge": dauer,
                    "sprache": "en"})
    out += sprechproben(zeilen)
    return out


def sprechproben(zeilen: dict) -> list[dict]:
    stimmen = {}
    for kopf, rows in doku_tabellen():
        if kopf[:3] == ["Figur", "Kürzel", "Prompt"]:
            stimmen = {r[0]: (r[1], r[2]) for r in rows}
    out = []
    for figur in SPRECHPROBEN:
        kuerzel, prompt = stimmen[figur]
        name = re.sub(r"\s*\(.*\)", "", figur)
        kandidaten = [z["Text"] for z in zeilen.values()
                      if z["Kürzel"] == kuerzel and z["Sprecher"] == name and 40 <= len(z["Text"]) <= 120]
        kandidaten.sort(key=len, reverse=True)
        text = "\n".join(kandidaten[:2]) or "Hallo."
        for n, seed in enumerate((11, 22), 1):
            out.append({"art": "sprechprobe", "id": f"{kuerzel.lower()}_{n}", "figur": name, "seed": seed,
                        "tags": f"spoken word, speech, talking voice, a cappella, no music, no singing, {prompt}",
                        "lyrics": "[verse]\n" + text, "bpm": 90, "tonart": "C major", "sekunden": 24,
                        "sprache": "de"})
    return out


def ordner(art: str) -> str:
    return {"musik": "musik", "jingle": "jingles", "geraeusch": "geraeusche", "sprechprobe": "sprechproben"}[art]


def befehl_auftraege(a) -> int:
    jobs = auftraege_bauen()
    Path(a.aus).write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
    zahl: dict[str, int] = {}
    for j in jobs:
        zahl[j["art"]] = zahl.get(j["art"], 0) + 1
    print(f"{len(jobs)} Aufträge: {zahl} → {a.aus}")
    return 0


def befehl_erzeugen(a) -> int:
    jobs = json.loads(Path(a.auftraege).read_text(encoding="utf-8"))
    roh = Path(a.roh)
    fehler = []
    for i, j in enumerate(jobs, 1):
        if a.nur and j["art"] not in a.nur.split(","):
            continue
        ziel = roh / ordner(j["art"]) / f"{j['id']}.flac"
        if ziel.exists():
            continue
        ziel.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(a.ace_step), "--tags", j["tags"], "--bpm", str(j["bpm"]),
               "--tonart", j["tonart"], "--sekunden", str(j["sekunden"]), "--sprache", j["sprache"],
               "--aus", str(ziel)]
        if j.get("lyrics"):
            lyr = ziel.with_suffix(".txt")
            lyr.write_text(j["lyrics"], encoding="utf-8")
            cmd += ["--text-datei", str(lyr)]
        if j.get("seed") is not None:
            cmd += ["--seed", str(j["seed"])]
        print(f"[{i}/{len(jobs)}] {j['art']} {j['id']}", flush=True)
        if subprocess.run(cmd).returncode != 0:
            fehler.append(j["id"])
    print("Fehlgeschlagen:", ", ".join(fehler) if fehler else "keine")
    return 1 if fehler else 0


def ffmpeg(*args: str):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], check=True)


def lautheit(pfad: Path) -> float:
    """Mittlere Lautstärke in dB (ffmpeg volumedetect); stumme Ausgaben liegen bei etwa -64 dB."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(pfad), "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"mean_volume: (-?[\d.]+)", r.stderr)
    return float(m.group(1)) if m else -99.0


def quelle_waehlen(ordner_: Path, id_: str) -> Path | None:
    """<id>.flac oder, falls stumm, die lauteste Nacherzeugung <id>_vN.flac."""
    kandidaten = [p for p in [ordner_ / f"{id_}.flac", *sorted(ordner_.glob(f"{id_}_v*.flac"))] if p.exists()]
    if not kandidaten:
        return None
    if lautheit(kandidaten[0]) > -50:
        return kandidaten[0]
    pegel = {p: lautheit(p) for p in kandidaten[1:]}
    beste = max(pegel, key=pegel.get, default=None)
    return beste if beste is not None and pegel[beste] > -50 else None


def befehl_nachbearbeiten(a) -> int:
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg fehlt")
    jobs = {(j["art"], j["id"]): j for j in auftraege_bauen()}
    roh = Path(a.roh)
    ziel_basis = Path(a.ziel)
    zahl = 0
    stumm: list[str] = []
    for (art, id_), j in jobs.items():
        if art == "sprechprobe":
            continue
        quelle = quelle_waehlen(roh / ordner(art), id_)
        if quelle is None:
            stumm.append(id_)
            continue
        ziel = ziel_basis / ordner(art) / f"{id_}.ogg"
        ziel.parent.mkdir(parents=True, exist_ok=True)
        if art == "musik":
            dauer = j["laenge"]
            aus = 1.5 if dauer >= 20 else min(0.5, dauer / 4)
            filt = (f"atrim=end={dauer},asetpts=N/SR/TB,loudnorm=I=-18:TP=-1.5,"
                    f"afade=t=out:st={max(dauer - aus, 0)}:d={aus}")
            ffmpeg("-i", str(quelle), "-af", filt, "-ac", "2", "-ar", "44100", "-c:a", "libvorbis", "-q:a", "3",
                   str(ziel))
        elif j.get("schleife"):
            # 20 s ab dem ersten hörbaren Ton (ACE-Step beginnt manchmal mit langer Stille), weiche Ränder;
            # Klang spielt die Datei von vorn, eine Naht ist erlaubt.
            filt = "silenceremove=start_periods=1:start_threshold=-45dB,atrim=start=1:end=21,asetpts=N/SR/TB," \
                   "loudnorm=I=-24:TP=-3," \
                   "afade=t=in:d=0.5,afade=t=out:st=19.5:d=0.5"
            ffmpeg("-i", str(quelle), "-af", filt, "-ac", "1", "-ar", "44100", "-c:a", "libvorbis", "-q:a", "2",
                   str(ziel))
        else:
            laenge = j["laenge"]
            aus = min(0.3, laenge / 3)
            filt = ("silenceremove=start_periods=1:start_threshold=-40dB,"
                    f"atrim=end={laenge},asetpts=N/SR/TB,loudnorm=I=-16:TP=-1.5,"
                    f"afade=t=in:d=0.01,afade=t=out:st={max(laenge - aus, 0)}:d={aus}")
            ffmpeg("-i", str(quelle), "-af", filt, "-ac", "1", "-ar", "44100", "-c:a", "libvorbis", "-q:a", "4",
                   str(ziel))
        zahl += 1
    print(f"{zahl} Dateien nach {ziel_basis}")
    if stumm:
        print("Ohne hörbare Fassung (neu erzeugen):", ", ".join(stumm))
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="befehl", required=True)
    s = sub.add_parser("auftraege")
    s.add_argument("--aus", default="ace_step_auftraege.json")
    s = sub.add_parser("erzeugen")
    s.add_argument("--auftraege", required=True)
    s.add_argument("--roh", required=True, help="Ordner für die Rohdateien (FLAC)")
    s.add_argument("--ace-step", default=str(ACE_STEP))
    s.add_argument("--nur", help="nur diese Arten, z. B. musik,jingle")
    s = sub.add_parser("nachbearbeiten")
    s.add_argument("--roh", required=True)
    s.add_argument("--ziel", default=str(SPIEL_AUDIO))
    a = p.parse_args()
    return {"auftraege": befehl_auftraege, "erzeugen": befehl_erzeugen,
            "nachbearbeiten": befehl_nachbearbeiten}[a.befehl](a)


if __name__ == "__main__":
    sys.exit(main())
