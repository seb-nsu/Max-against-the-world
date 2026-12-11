#!/usr/bin/env python3
"""Prüfpaket für externe KI-Modelle (Gemini, ChatGPT/Codex, Claude in frischer Sitzung) zusammenstellen.

Geprüft wird das Spiel, nicht der Code: Idee und Konzept, Rätsel, Skript und Dialoge, Sprache (DE und EN),
Grafik (Räume, Hintergründe, Figuren, Gegenstände, Oberfläche) und Animationen. Aufbau wie beim Prüfpaket
von „You are not allowed“ (11.12.2026): LIESMICH, Ordner 0_prompts mit je einem Auftrag, daneben je
Auftrag ein Ordner mit den Dateien zum Anhängen. Die Prompts und die LIESMICH-Vorlage liegen in
docs/pruefpaket/ und werden nur kopiert (Stand und Commit werden eingesetzt).

Aufruf aus dem Repo-Wurzelverzeichnis:
  python3 tools/pruefpaket.py ZIELORDNER [--oberflaeche ORDNER] [--ohne-zip]

ZIELORDNER bekommt den Ordner pruefpaket/ und pruefpaket.zip. --oberflaeche nimmt Bildschirmfotos aus dem
echten Spiel (game/tests/bildschirmfoto*.gd) mit, falls vorhanden. Alles andere kommt aus dem Repo:
docs/ (Konzept, Rätsel, Skript), game/lokalisierung/texte.csv (DE/EN), tests/bildschirm/referenz/
(Raumfotos), game/grafik/ und game/daten/figuren/ (Sprites und Animationsdaten).

Bilder sind für Chat-Uploads gebaut: Übersichtsbögen höchstens 2048 px lang (größere Bilder verkleinern
die Modelle selbst), Pixel-Art nur ganzzahlig vergrößert, jede Kachel beschriftet.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import date
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

WURZEL = Path(__file__).resolve().parent.parent
DOCS = WURZEL / "docs"
VORLAGE = DOCS / "pruefpaket"
GRAFIK = WURZEL / "game" / "grafik"
FIGUREN_DATEN = WURZEL / "game" / "daten" / "figuren"
REFERENZ = WURZEL / "tests" / "bildschirm" / "referenz"
TEXTE = WURZEL / "game" / "lokalisierung" / "texte.csv"

ABSCHNITTE = [  # (Ordnerkürzel, Welt-YAML, Skriptdatei, Rätseldatei, Name)
    ("prolog", "prolog", "prolog", "prolog-und-welt-1", "Prolog (Opas Wohnung)"),
    ("welt-1", "welt-1", "welt-1", "prolog-und-welt-1", "Welt 1 Schwurbelstein (Märchen)"),
    ("welt-2", "welt-2", "welt-2", "welt-2", "Welt 2 Antikodonien (Antike)"),
    ("welt-3", "welt-3", "welt-3", "welt-3", "Welt 3 (Zukunft)"),
    ("welt-4", "welt-4", "welt-4", "welt-4", "Welt 4 (Fernsehwelt)"),
    ("finale", "finale", "zwischenspiele-und-finale", "finale", "Zwischenspiele und Finale"),
]
ID_ABSCHNITT = {"P0": "prolog", "W1": "welt-1", "W2": "welt-2", "W3": "welt-3", "W4": "welt-4",
                "ZS1": "finale", "ZS2": "finale", "ZS3": "finale", "FI": "finale", "SYS": "prolog"}
MAX_SEITE = 2048
# Figurenfassungen, deren Grundfigur in einem früheren Abschnitt steht (Fundstellen in game/skripte)
SONDERFIGUREN = {"max_kaesemann": "welt-4", "max_testbild": "welt-4", "max_ente": "welt-3", "max_pilz": "welt-1",
                 "pixel_ziege": "welt-1", "opa_hologramm": "welt-3", "zeldina_finale": "finale"}
GRAU = (200, 200, 204, 255)
HELL = (236, 236, 238, 255)
TINTE = (20, 20, 24, 255)

_SCHRIFT: dict[int, ImageFont.FreeTypeFont] = {}


def schrift(groesse: int = 14):
    if groesse not in _SCHRIFT:
        for pfad in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/arial.ttf"):
            if Path(pfad).exists():
                _SCHRIFT[groesse] = ImageFont.truetype(pfad, groesse)
                break
        else:
            _SCHRIFT[groesse] = ImageFont.load_default()
    return _SCHRIFT[groesse]


def stand() -> str:
    try:
        commit = subprocess.run(["git", "-C", str(WURZEL), "rev-parse", "--short=8", "HEAD"],
                                capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        commit = "unbekannt"
    return commit


def welt(abschnitt: str) -> dict:
    return yaml.safe_load((DOCS / "welten" / f"{abschnitt}.yaml").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- Texte


def md_kopie(quelle: Path, ziel: Path, kopf: str = "") -> None:
    ziel.parent.mkdir(parents=True, exist_ok=True)
    text = quelle.read_text(encoding="utf-8")
    ziel.write_text((kopf + "\n\n" if kopf else "") + text, encoding="utf-8")


def yaml_als_md(quelle: Path, ziel: Path, titel: str) -> None:
    ziel.write_text(f"# {titel}\n\nDaten aus `{quelle.relative_to(WURZEL).as_posix()}` (Räume, Figuren, "
                    "Gegenstände, Nahansichten, Rätsel mit Abhängigkeiten).\n\n```yaml\n"
                    + quelle.read_text(encoding="utf-8") + "\n```\n", encoding="utf-8")


def texte_lesen() -> dict[str, tuple[str, str]]:
    with TEXTE.open(encoding="utf-8", newline="") as f:
        return {z["keys"]: (z["de"], z["en"]) for z in csv.DictReader(f)}


def sprecher_namen() -> dict[str, dict[str, str]]:
    """Kürzel → Name je Abschnitt; Kürzel gelten abschnittsweise (SCH ist in Welt 2 der Schreiber,
    in Welt 3 Schmidt). Kürzel ohne eigenen Eintrag im Abschnitt fallen auf den ersten Fund zurück."""
    alle = {"NAR": "Erzähltext", "SYS": "System"}
    je = {}
    for _, w, *_ in ABSCHNITTE:
        je[w] = {}
        for fig in welt(w).get("figuren", []):
            if fig.get("kuerzel"):
                je[w].setdefault(fig["kuerzel"], fig["name"])
                alle.setdefault(fig["kuerzel"], fig["name"])
    return {w: {**alle, **n} for w, n in je.items()}


def blasen_csv(texte: dict, ziel: Path) -> dict[str, int]:
    """Je Abschnitt eine CSV mit ID, Sprecher, Deutsch, Englisch (eine Zeile je Sprechblase)."""
    namen = sprecher_namen()
    gruppen: dict[str, list] = {}
    for key, (de, en) in texte.items():
        teile = key.split("_")
        if teile[0] not in ID_ABSCHNITT or len(teile) < 3:
            continue
        kuerzel = teile[2] if teile[0] != "SYS" else (teile[2] if len(teile) > 3 else "SYS")
        datei = "SYS" if teile[0] == "SYS" else teile[0]
        datei = {"ZS1": "ZS", "ZS2": "ZS", "ZS3": "ZS"}.get(datei, datei)
        gruppen.setdefault(datei, []).append((key, namen[ID_ABSCHNITT[teile[0]]].get(kuerzel, kuerzel), de, en))
    reihenfolge = ["P0", "W1", "W2", "W3", "W4", "ZS", "FI", "SYS"]
    zahlen = {}
    for nr, kurz in enumerate(reihenfolge, 1):
        zeilen = gruppen.get(kurz, [])
        with (ziel / f"{nr}_{kurz}_de_en.csv").open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "sprecher", "de", "en"])
            w.writerows(zeilen)
        zahlen[kurz] = len(zeilen)
    ui = [(k, de, en) for k, (de, en) in texte.items() if k.startswith("UI_")]
    with (ziel / "9_oberflaeche_de_en.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "de", "en"])
        w.writerows(ui)
    zahlen["UI"] = len(ui)
    return zahlen


def _blasen(texte: dict, zeile: str) -> str:
    """Ganze Zeile mit allen Folgeblasen (_2, _3 …), Blasen durch „ / “ getrennt."""
    teile = [texte.get(zeile, ("(fehlt)", ""))[0]]
    n = 2
    while f"{zeile}_{n}" in texte:
        teile.append(texte[f"{zeile}_{n}"][0])
        n += 1
    return " / ".join(t.replace("//", "/") for t in teile)


# Hinweise, die nicht in der Hinweis-Datei stehen, sondern im Gespräch (Prolog: Opa zum Napf,
# game/game/dialogs/opa/dialog_opa.gd, NAPF_HINWEISE).
ZUSATZ_HINWEISE = {
    "prolog": [("P1, zweiter Teil: der Napf (Opa im Gespräch, sobald Pixel die Dose abgelehnt hat)",
                ["P0_DACH_OPA_1520", "P0_DACH_OPA_1524", "P0_DACH_OPA_1528"])],
}


def hilfe_pfote_md(texte: dict, abschnitt: str, ziel: Path) -> None:
    quelle = WURZEL / "game" / "daten" / "hinweise" / f"{abschnitt}.json"
    if not quelle.exists():
        return
    daten = json.loads(quelle.read_text(encoding="utf-8"))
    aus = [f"# Hilfe-Pfote {abschnitt}: Hinweise je Rätselschritt\n",
           "Pixel gibt auf Wunsch Hinweise in Stufen (1 sanft, 2 deutlicher, 3 fast die Lösung). "
           "Mehrere Sprechblasen einer Zeile sind durch „ / “ getrennt. Steht bei einer Stufe eine "
           "Bedingung, gibt es zwei Fassungen, und das Spiel wählt die passende.\n",
           "„Voraussetzungen“ sagt, wann die Pfote einen Schritt als offen behandelt: Rätsel-IDs "
           "müssen gelöst sein, Gegenstände müssen nur erreichbar sein (ihr Fundort ist zugänglich). "
           "Man muss sie noch nicht besitzen.\n"]
    for s in daten.get("schritte", []):
        if not s.get("hinweise"):
            continue
        bed = ", ".join(s.get("offen_wenn", []))
        eins = ", ".join(s.get("offen_wenn_eins_von", []))
        if eins:
            bed = (bed + "; " if bed else "") + f"eins von: {eins}"
        aus.append(f"\n## {s['schritt']} {s.get('ziel', '')} "
                   f"(Raum: {s.get('raum', '')}; Voraussetzungen: {bed or 'keine'})\n")
        for h in s["hinweise"]:
            zusatz = f" ({h['bedingung']})" if h.get("bedingung") else ""
            aus.append(f"- Stufe {h['stufe']}{zusatz} `{h['zeile']}`: {_blasen(texte, h['zeile'])}")
    for titel, zeilen in ZUSATZ_HINWEISE.get(abschnitt, []):
        aus.append(f"\n## {titel}\n")
        for stufe, z in enumerate(zeilen, 1):
            aus.append(f"- Stufe {stufe} `{z}`: {_blasen(texte, z)}")
    ziel.write_text("\n".join(aus) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- Bilder: Hilfen


def vergroessern(bild: Image.Image, faktor: int) -> Image.Image:
    return bild if faktor == 1 else bild.resize((bild.width * faktor, bild.height * faktor), Image.NEAREST)


def kachelbogen(kacheln: list[tuple[str, Image.Image]], spalten: int, titel: str,
                hintergrund=HELL) -> Image.Image:
    """Bilder mit Beschriftung im Raster; alle Kacheln bekommen die Zellgröße der größten."""
    zb = max(b.width for _, b in kacheln)
    zh = max(b.height for _, b in kacheln)
    beschr = 20
    rand = 8
    zeilen = math.ceil(len(kacheln) / spalten)
    kopf = 34
    bogen = Image.new("RGBA", (spalten * (zb + rand) + rand, kopf + zeilen * (zh + beschr + rand) + rand),
                      hintergrund)
    d = ImageDraw.Draw(bogen)
    d.text((rand, 8), titel, fill=TINTE, font=schrift(18))
    for i, (name, b) in enumerate(kacheln):
        x = rand + (i % spalten) * (zb + rand)
        y = kopf + (i // spalten) * (zh + beschr + rand)
        d.text((x, y + 2), name, fill=TINTE, font=schrift(13))
        bogen.alpha_composite(b.convert("RGBA"), (x, y + beschr))
    return bogen


def speichern(bild: Image.Image, pfad: Path) -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    if bild.mode == "RGBA" and bild.getextrema()[3][0] == 255:
        bild = bild.convert("RGB")
    bild.save(pfad, optimize=True)


def auf_grau(bild: Image.Image, farbe=GRAU) -> Image.Image:
    grund = Image.new("RGBA", bild.size, farbe)
    grund.alpha_composite(bild.convert("RGBA"))
    return grund


def verkleinern_bis(bild: Image.Image, laenge: int = MAX_SEITE) -> Image.Image:
    f = max(bild.width, bild.height) / laenge
    if f <= 1:
        return bild
    return bild.resize((round(bild.width / f), round(bild.height / f)), Image.LANCZOS)


# ---------------------------------------------------------------- Grafik


def raumfotos(ziel: Path) -> list[str]:
    """Raumfotos aus dem Screenshot-Test (erster Besuch, mit Figuren) doppelt groß, dazu je Abschnitt ein Bogen."""
    boegen = []
    for kurz, w, *_rest, name in ABSCHNITTE:
        ordner = REFERENZ / kurz
        if not ordner.is_dir():
            continue
        raumnamen = {r["id"]: r["name"] for r in welt(w).get("raeume", [])}
        kacheln = []
        for png in sorted(ordner.glob("*.png")):
            b = Image.open(png).convert("RGBA")
            speichern(vergroessern(b, 2), ziel / "raeume" / f"{kurz}_{png.stem}.png")
            kacheln.append((f"{png.stem}: {raumnamen.get(png.stem, '')}"[:70], b))
        bogen = kachelbogen(kacheln, 3 if len(kacheln) > 4 else 2,
                            f"{name}: alle Räume beim ersten Betreten (640×360, Originalgröße)")
        datei = f"uebersicht_raeume_{kurz}.png"
        speichern(bogen, ziel / datei)
        boegen.append(datei)
    return boegen


def genutzte_hintergruende() -> set[str]:
    """Dateinamen der Hintergründe, die Raumdaten, Skripte oder Szenen laden (alte Fassungen fallen weg)."""
    namen = {p.name for p in (GRAFIK / "hintergruende").glob("*.png")}
    genutzt = set()
    for datei in (WURZEL / "game").rglob("*"):
        if datei.suffix not in (".json", ".gd", ".tscn", ".tres") or "addons" in datei.parts:
            continue
        text = datei.read_text(encoding="utf-8", errors="ignore")
        genutzt.update(n for n in namen if n in text)
    return genutzt


def hintergruende(ziel: Path) -> list[str]:
    """Hintergründe, die das Spiel lädt, mit Zuständen, je Welt Bögen in halber Größe; Einzelbilder in voller Größe."""
    gruppen = {"w0": "prolog_finale", "w1": "welt-1", "w2": "welt-2", "w3": "welt-3", "w4": "welt-4"}
    dateien = []
    genutzt = genutzte_hintergruende()
    for vorsilbe, kurz in gruppen.items():
        pngs = sorted(p for p in (GRAFIK / "hintergruende").glob(f"{vorsilbe}_*.png") if p.name in genutzt)
        kacheln = []
        for png in pngs:
            b = Image.open(png).convert("RGBA")
            shutil.copyfile(png, ziel / "hintergruende_einzeln" / png.name)
            name = png.stem.removeprefix(f"{vorsilbe}_bg_")
            kacheln.append((name, b.resize((b.width // 2, b.height // 2), Image.LANCZOS)))
        # breite Panoramen (1280) und normale (640) gemischt: zwei Spalten mit 640 px reichen
        je_bogen = 12
        for teil in range(math.ceil(len(kacheln) / je_bogen)):
            stueck = kacheln[teil * je_bogen:(teil + 1) * je_bogen]
            bogen = kachelbogen(stueck, 3, f"Hintergründe {kurz} ({teil + 1}), halbe Größe, mit allen Zuständen")
            datei = f"hintergruende_{kurz}_{teil + 1}.png"
            speichern(verkleinern_bis(bogen), ziel / datei)
            dateien.append(datei)
    return dateien


def figur_laden(name: str):
    daten = json.loads((FIGUREN_DATEN / f"{name}.json").read_text(encoding="utf-8"))
    sheet = Image.open(GRAFIK / "figuren" / f"{name}.png").convert("RGBA")
    bw, bh = daten["bild"]
    spalten = int(daten.get("spalten", sheet.width // bw))

    def bild(i: int) -> Image.Image:
        x, y = (i % spalten) * bw, (i // spalten) * bh
        return sheet.crop((x, y, x + bw, y + bh))
    return daten, bild


def figuren_abschnitt() -> dict[str, str]:
    """Figur -> erster Abschnitt, in dem sie vorkommt (für die Reihenfolge der Bögen)."""
    erst: dict[str, str] = {}
    for kurz, w, *_ in ABSCHNITTE:
        for fig in welt(w).get("figuren", []):
            erst.setdefault(fig["id"], kurz)
    # Fassungen einer Figur (Kostüm, ohne Brille …) stehen nicht in den Welt-Tabellen: erst die feste Liste,
    # sonst gilt der Abschnitt der Grundfigur (archimedes_handtuch -> archimedes)
    for p in FIGUREN_DATEN.glob("*.json"):
        n = p.stem
        if n in erst:
            continue
        if n in SONDERFIGUREN:
            erst[n] = SONDERFIGUREN[n]
            continue
        teile = n.split("_")
        for i in range(len(teile) - 1, 0, -1):
            if "_".join(teile[:i]) in erst:
                erst[n] = erst["_".join(teile[:i])]
                break
    return erst


def figurenaufstellung(ziel: Path) -> list[str]:
    """Standbild (Bild 0 der idle-Animation) aller Figuren auf einer Grundlinie, in Spielgröße."""
    erst = figuren_abschnitt()
    namen = sorted((p.stem for p in FIGUREN_DATEN.glob("*.json")),
                   key=lambda n: ([k for k, *_ in ABSCHNITTE].index(erst.get(n, "finale")), n))
    staende = []
    for n in namen:
        try:
            daten, bild = figur_laden(n)
        except FileNotFoundError:
            continue
        a = daten["animationen"].get("idle") or next(iter(daten["animationen"].values()))
        b = bild(int(a["von"]))
        box = b.getbbox()
        if box:
            staende.append((n, erst.get(n, "?"), b.crop(box)))
    dateien = []
    breite_max = 1900
    seiten: list[list] = [[]]  # hier: Zeilen
    x = 0
    for eintrag in staende:
        w = max(eintrag[2].width, len(eintrag[0]) * 7) + 24
        if x + w > breite_max and seiten[-1]:
            seiten.append([])
            x = 0
        seiten[-1].append(eintrag)
        x += w
    # Zeilen zu Seiten zusammenfassen: bis zu 4 Zeilen je Bild
    for nr in range(0, len(seiten), 4):
        zeilen = seiten[nr:nr + 4]
        zh = [max(e[2].height for e in z) + 44 for z in zeilen]
        bogen = Image.new("RGBA", (breite_max + 40, sum(zh) + 40), HELL)
        d = ImageDraw.Draw(bogen)
        d.text((10, 8), "Alle Figuren im Standbild, Originalgröße der Sprites (Spielgröße je Raum über die "
               "Tiefenskala), Name und erster Abschnitt", fill=TINTE, font=schrift(15))
        y = 34
        for z, h in zip(zeilen, zh):
            x = 12
            grund = y + h - 30
            d.line((0, grund, bogen.width, grund), fill=(150, 150, 160, 255))
            for n, absch, b in z:
                bogen.alpha_composite(b, (x, grund - b.height))
                d.text((x, grund + 3), n, fill=TINTE, font=schrift(11))
                d.text((x, grund + 15), absch, fill=(90, 90, 100, 255), font=schrift(10))
                x += max(b.width, len(n) * 7) + 24
            y += h
        datei = f"figuren_aufstellung_{nr // 4 + 1}.png"
        speichern(verkleinern_bis(bogen), ziel / datei)
        dateien.append(datei)
    return dateien


def icon_bogen(ordner: Path, titel: str, spalten: int, faktor: int, ziel: Path, vorsilbe: str,
               je_bogen: int = 60, hintergrund=HELL) -> list[str]:
    pngs = sorted(p for p in ordner.rglob("*.png"))
    dateien = []
    for teil in range(math.ceil(len(pngs) / je_bogen)):
        kacheln = []
        for p in pngs[teil * je_bogen:(teil + 1) * je_bogen]:
            b = Image.open(p).convert("RGBA")
            kacheln.append((p.stem[:26], vergroessern(b, faktor)))
        bogen = kachelbogen(kacheln, spalten, f"{titel} ({teil + 1})", hintergrund)
        datei = f"{vorsilbe}_{teil + 1}.png"
        speichern(verkleinern_bis(bogen), ziel / datei)
        dateien.append(datei)
    return dateien


def nahansichten(ziel: Path) -> list[str]:
    pngs = sorted(p for p in (GRAFIK / "nahansichten").glob("*.png") if not p.stem.endswith("_en"))
    dateien = []
    for teil in range(math.ceil(len(pngs) / 9)):
        kacheln = []
        for p in pngs[teil * 9:(teil + 1) * 9]:
            b = Image.open(p).convert("RGBA")
            f = 600 / max(b.width, b.height)
            kacheln.append((p.stem, b if f >= 1 else b.resize((round(b.width * f), round(b.height * f)),
                                                              Image.LANCZOS)))
        bogen = kachelbogen(kacheln, 3, f"Nahansichten (Zettel, Schilder, Bücher), deutsche Fassung ({teil + 1})")
        datei = f"nahansichten_{teil + 1}.png"
        speichern(verkleinern_bis(bogen), ziel / datei)
        dateien.append(datei)
    return dateien


# ---------------------------------------------------------------- Animationen


def animationsbogen(name: str) -> list[Image.Image]:
    """Jede Animation einer Figur als Bildreihe. Vorn steht das Standbild (S) zum Vergleich; alle Bilder
    einer Reihe haben denselben Ausschnitt, damit Sprünge und der Anschluss an das Stehen sichtbar sind."""
    daten, bild = figur_laden(name)
    anims = daten["animationen"]
    stand_anim = anims.get("idle") or next(iter(anims.values()))
    stand = bild(int(stand_anim["von"]))
    zeilen = []
    for an, a in anims.items():
        n = int(a["bilder"])
        bilder = [bild(i) for i in range(int(a["von"]), int(a["von"]) + n)]
        box = None
        for b in bilder + [stand]:
            bb = b.getbbox()
            if bb:
                box = bb if box is None else (min(box[0], bb[0]), min(box[1], bb[1]), max(box[2], bb[2]),
                                              max(box[3], bb[3]))
        if box is None:
            continue
        bh = box[3] - box[1]
        faktor = 3 if bh <= 70 else 2 if bh <= 130 else 1
        zb, zh = (box[2] - box[0]) * faktor, bh * faktor
        info = f"{name} · {an} · {n} Bilder · {a.get('ms', '?')} ms/Bild · " + (
            "Schleife" if a.get("schleife") else "einmal")
        if a.get("schritt_px"):
            info += f" · Schritt {a['schritt_px']} px/Zyklus"
        if a.get("folge"):
            info += f" · Abfolge {' '.join(str(x) for x in a['folge'])}"
        if faktor > 1:
            info += f" · {faktor}x vergrößert"
        kacheln = [("S", vergroessern(stand.crop(box), faktor))] + [
            (str(i), vergroessern(b.crop(box), faktor)) for i, b in enumerate(bilder)]
        je_reihe = max(2, (MAX_SEITE - 20) // (zb + 6))
        for start in range(0, len(kacheln), je_reihe):
            stueck = kacheln[start:start + je_reihe]
            z = Image.new("RGBA", (max(len(stueck) * (zb + 6) + 14, 700 if start == 0 else 0),
                                   zh + (24 if start == 0 else 6)), HELL)
            d = ImageDraw.Draw(z)
            oben = 2
            if start == 0:
                d.text((8, 4), info[:230], fill=TINTE, font=schrift(12))
                oben = 22
            for k, (nr, b) in enumerate(stueck):
                x = 8 + k * (zb + 6)
                z.alpha_composite(auf_grau(b, (176, 196, 176, 255) if nr == "S" else GRAU), (x, oben))
                d.text((x + 2, oben + 1), nr, fill=(60, 60, 70, 255), font=schrift(10))
            zeilen.append(z)
    # Zeilen auf Seiten verteilen (höchstens MAX_SEITE hoch)
    seiten, aktuell, hoehe = [], [], 0
    for z in zeilen:
        if aktuell and hoehe + z.height > MAX_SEITE:
            seiten.append(aktuell)
            aktuell, hoehe = [], 0
        aktuell.append(z)
        hoehe += z.height
    if aktuell:
        seiten.append(aktuell)
    ergebnis = []
    for s in seiten:
        b = Image.new("RGBA", (max(z.width for z in s), sum(z.height for z in s)), HELL)
        y = 0
        for z in s:
            b.alpha_composite(z, (0, y))
            y += z.height
        ergebnis.append(b)
    return ergebnis


def animationen(ziel: Path) -> dict[str, list[str]]:
    erst = figuren_abschnitt()
    tabelle = [["figur", "erster_abschnitt", "animation", "bilder", "ms_je_bild", "schleife", "abfolge",
                "schritt_px", "dauer_s"]]
    je_abschnitt: dict[str, list[str]] = {}
    for p in sorted(FIGUREN_DATEN.glob("*.json")):
        n = p.stem
        if not (GRAFIK / "figuren" / f"{n}.png").exists():
            continue
        daten = json.loads(p.read_text(encoding="utf-8"))
        for an, a in daten["animationen"].items():
            folge = a.get("folge", list(range(int(a["bilder"]))))
            tabelle.append([n, erst.get(n, ""), an, a["bilder"], a.get("ms", ""), bool(a.get("schleife")),
                            " ".join(map(str, a["folge"])) if a.get("folge") else "",
                            a.get("schritt_px", ""), round(len(folge) * float(a.get("ms", 0)) / 1000, 2)])
        seiten = animationsbogen(n)
        absch = erst.get(n, "sonstige")
        for i, s in enumerate(seiten, 1):
            datei = f"{absch}/{n}{'' if len(seiten) == 1 else f'_{i}'}.png"
            speichern(s, ziel / datei)
            je_abschnitt.setdefault(absch, []).append(datei)
    with (ziel / "animationen_tabelle.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(tabelle)
    return je_abschnitt


def spieltempo_gifs(ziel: Path, auswahl: list[tuple[str, str]]) -> list[str]:
    """Einige GIFs in Spieltempo zum Ansehen (Menschen und Modelle, die GIFs abspielen)."""
    dateien = []
    for name, an in auswahl:
        daten, bild = figur_laden(name)
        a = daten["animationen"].get(an)
        if not a:
            continue
        folge = a.get("folge", list(range(int(a["bilder"]))))
        roh = [bild(int(a["von"]) + int(i)) for i in folge]
        box = None
        for b in roh:
            bb = b.getbbox()
            if bb:
                box = bb if box is None else (min(box[0], bb[0]), min(box[1], bb[1]), max(box[2], bb[2]),
                                              max(box[3], bb[3]))
        faktor = 3 if (box[3] - box[1]) <= 70 else 2
        rahmen = [auf_grau(vergroessern(b.crop(box), faktor)).convert("RGB") for b in roh]
        datei = f"{name}_{an}.gif"
        rahmen[0].save(ziel / datei, save_all=True, append_images=rahmen[1:], duration=int(a.get("ms", 100)),
                       loop=0, optimize=True)
        dateien.append(datei)
    return dateien


# ---------------------------------------------------------------- Ablauf


def vorlage_kopieren(ziel: Path, ersetzen: dict[str, str]) -> None:
    for quelle in sorted(VORLAGE.rglob("*.md")):
        rel = quelle.relative_to(VORLAGE)
        text = quelle.read_text(encoding="utf-8")
        for k, v in ersetzen.items():
            text = text.replace("{{" + k + "}}", v)
        aus = ziel / rel
        aus.parent.mkdir(parents=True, exist_ok=True)
        aus.write_text(text, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ziel", type=Path)
    ap.add_argument("--oberflaeche", type=Path, help="Ordner mit Bildschirmfotos aus dem echten Spiel")
    ap.add_argument("--ohne-zip", action="store_true")
    args = ap.parse_args()

    paket = args.ziel / "pruefpaket"
    if paket.exists():
        shutil.rmtree(paket)
    paket.mkdir(parents=True)
    commit = stand()
    heute = date.today()
    texte = texte_lesen()

    # 1 Spiel
    o1 = paket / "1_spiel"
    o1.mkdir()
    md_kopie(DOCS / "01-konzept.md", o1 / "1_konzept.md")
    md_kopie(DOCS / "anspielungsregister.md", o1 / "2_anspielungsregister.md")
    md_kopie(DOCS / "05-spielsysteme.md", o1 / "3_spielsysteme_bedienung.md")
    md_kopie(DOCS / "entscheidungen.md", o1 / "4_entscheidungen.md")
    md_kopie(DOCS / "steam-seite.md", o1 / "5_steam_seite.md")

    # 5 Grafik zuerst, weil 1 die Raum-Übersichten mitbenutzt
    o5 = paket / "5_grafik"
    (o5 / "hintergruende_einzeln").mkdir(parents=True)
    raum_boegen = raumfotos(o5)
    for b in raum_boegen:
        shutil.copyfile(o5 / b, o1 / b)
    hg = hintergruende(o5)
    fig = figurenaufstellung(o5)
    geg = icon_bogen(GRAFIK / "gegenstaende", "Inventar-Gegenstände, doppelt groß", 10, 2, o5, "gegenstaende")
    nah = nahansichten(o5)
    ein = icon_bogen(GRAFIK / "einblendungen", "Einblendungen (Fernsehbilder, Abspann-Fotos)", 4, 1, o5,
                     "einblendungen", je_bogen=12)
    md_kopie(DOCS / "grafik" / "00-stil-und-werkzeuge.md", o5 / "stilregeln.md")
    ober = []
    if args.oberflaeche and args.oberflaeche.is_dir():
        (o5 / "oberflaeche").mkdir()
        for p in sorted(args.oberflaeche.rglob("*.png")):
            shutil.copyfile(p, o5 / "oberflaeche" / p.name)
            ober.append(p.name)

    # 2 Rätsel
    o2 = paket / "2_raetsel"
    o2.mkdir()
    md_kopie(DOCS / "raetsel" / "abhaengigkeiten.md", o2 / "0_abhaengigkeiten.md")
    gesehen = set()
    nr = 1
    for kurz, w, _s, r, _name in ABSCHNITTE:
        if r not in gesehen:
            md_kopie(DOCS / "raetsel" / f"{r}.md", o2 / f"{nr}_{r.replace('-', '_')}.md")
            gesehen.add(r)
            nr += 1
    for kurz, w, *_rest in ABSCHNITTE:
        hilfe_pfote_md(texte, kurz, o2 / f"hilfe_pfote_{kurz}.md")
        yaml_als_md(DOCS / "welten" / f"{w}.yaml", o2 / f"weltdaten_{kurz}.md", f"Weltdaten {kurz}")

    # 3 Skript
    o3 = paket / "3_skript"
    o3.mkdir()
    for i, (kurz, _w, s, _r, name) in enumerate(ABSCHNITTE, 1):
        md_kopie(DOCS / "skript" / f"{s}.md", o3 / f"{i}_{s.replace('-', '_')}.md")

    # 4 Sprache
    o4 = paket / "4_sprache"
    o4.mkdir()
    zahlen = blasen_csv(texte, o4)

    # 6 Animationen
    o6 = paket / "6_animationen"
    o6.mkdir()
    je_abschnitt = animationen(o6 / "boegen")
    (o6 / "spieltempo").mkdir()
    gifs = spieltempo_gifs(o6 / "spieltempo", [
        ("max", "walk"), ("max", "gehen_hinten"), ("max", "gehen_vorn"), ("max", "treppe_walk"),
        ("max", "talk"), ("max", "aufheben"),
        ("pixel", "walk"), ("pixel", "talk"), ("opa", "walk"), ("opa", "talk"), ("oma", "walk"),
        ("toadi", "walk"), ("leonidas", "walk"), ("hausmeister", "walk"), ("schmied", "haemmern"),
        ("zappmann", "talk")])
    shutil.move(str(o6 / "boegen" / "animationen_tabelle.csv"), o6 / "animationen_tabelle.csv")

    ersetzen = {
        "DATUM": heute.strftime("%d.%m.%Y"),
        "COMMIT": commit,
        "ZAHL_BLASEN": str(sum(v for k, v in zahlen.items() if k != "UI")),
        "ZAHL_UI": str(zahlen.get("UI", 0)),
        "ZAHL_ANIM": str(sum(1 for _ in csv.reader((o6 / "animationen_tabelle.csv").open(encoding="utf-8"))) - 1),
        "ZAHL_FIGUREN": str(len(list(FIGUREN_DATEN.glob("*.json")))),
        "ZAHL_RAEUME": str(len(list((o5 / "raeume").glob("*.png")))),
        "OBERFLAECHE": (f"{len(ober)} Bildschirmfotos aus dem echten Spiel (Sprechblase, Leiste, Inventar, "
                        "Menüs, Minispiele)") if ober else "keine (diesmal nicht aufgenommen)",
    }
    vorlage_kopieren(paket, ersetzen)

    # Übersicht der Animationsbögen je Abschnitt für Auftrag 6
    with (o6 / "boegen" / "LISTE.md").open("w", encoding="utf-8") as f:
        f.write("# Animationsbögen je Abschnitt (erster Auftritt der Figur)\n\n")
        for kurz, *_ in ABSCHNITTE + [("sonstige",)]:
            if kurz in je_abschnitt:
                f.write(f"## {kurz} ({len(je_abschnitt[kurz])} Bilder)\n\n")
                f.write("\n".join(f"- `{d}`" for d in je_abschnitt[kurz]) + "\n\n")
        f.write("## Spieltempo-GIFs\n\n" + "\n".join(f"- `spieltempo/{g}`" for g in gifs) + "\n")

    # Größenkontrolle
    zu_gross = [p for p in paket.rglob("*") if p.is_file() and p.suffix in (".md", ".csv")
                and p.stat().st_size > 260_000]
    for p in zu_gross:
        print(f"Hinweis: {p.relative_to(paket)} hat {p.stat().st_size // 1000} KB", file=sys.stderr)

    if not args.ohne_zip:
        zipname = args.ziel / "pruefpaket.zip"
        with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(paket.rglob("*")):
                if p.is_file():
                    z.write(p, Path("pruefpaket") / p.relative_to(paket))
        print(f"ZIP: {zipname} ({zipname.stat().st_size // 1_000_000} MB)")
    anzahl = sum(1 for p in paket.rglob("*") if p.is_file())
    print(f"Paket: {paket} ({anzahl} Dateien, Stand {commit})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
