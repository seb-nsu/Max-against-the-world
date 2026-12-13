#!/usr/bin/env python3
"""Bewertungspaket für externe KI-Modelle (Gemini, ChatGPT, Fable): Gesamturteil, Spaß, Verkaufbarkeit, Preis.

Anders als das Prüfpaket (tools/pruefpaket.py, sechs Fachaufträge mit vielen Dateien) ist dieses Paket für
einen einzigen Bewertungschat gebaut: Stufe 1 hat genau 10 Dateien (Upload-Grenze im Gemini-Web), reine
Textdateien und einzelne PNGs (ChatGPT liest in PDFs nur den Text). Stufe 1 ist preisblind; der geplante
Preis und die Steam-Seite kommen erst in Stufe 2. Die Prompts liegen in docs/bewertungspaket/ und werden nur
kopiert (Stand, Commit und Zahlen werden eingesetzt).

Aufruf aus dem Repo-Wurzelverzeichnis:
  python3 tools/bewertungspaket.py ZIELORDNER --oberflaeche ORDNER [--ohne-zip]

ORDNER enthält die Bildschirmfotos aus game/tests/bildschirmfoto.gd, bildschirmfoto_menues.gd und
bildschirmfoto_minispiele.gd (Aufruf im Kopf der Skripte, unter Linux mit xvfb-run).
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
import zipfile
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pruefpaket as pp  # Raumfotos, Schrift, Stand, Abschnitte wiederverwenden)

WURZEL = pp.WURZEL
DOCS = pp.DOCS
VORLAGE = DOCS / "bewertungspaket"

# Bildschirmfotos je Collage: (Dateiname, Beschriftung)
FOTOS_SPIEL = [("menue_11_steuerhilfe_maus.png", "Steuerungshilfe beim ersten Start"),
               ("foto_2_leiste.png", "Aktionsleiste mit Objektname"),
               ("foto_3_gespraech.png", "Gesprächsauswahl"), ("foto_4_reisetasche.png", "Inventar (Reisetasche)"),
               ("foto_5_notizbuch.png", "Notizbuch"), ("menue_8_pause.png", "Pausemenü")]
FOTOS_MENUES = [("menue_2_hauptmenue.png", "Hauptmenü"),
                ("menue_7_optionen_barrierefrei.png", "Optionen: Barrierefreiheit"),
                ("minispiel_1_hebel.png", "Minispiel Hebel (Welt 2)"), ("minispiel_9_tanz.png", "Minispiel Tanz")]
# Zeilen, die den geplanten Preis verraten (Stufe 1 ist preisblind)
PREIS_MUSTER = re.compile(r"17,99|Startrabatt|Wunschlisten-Ziel")


def textteil(titel: str, quelle: Path, filter_preis: bool = False) -> str:
    text = quelle.read_text(encoding="utf-8")
    if filter_preis:
        text = "\n".join(z for z in text.splitlines() if not PREIS_MUSTER.search(z))
    rel = quelle.relative_to(WURZEL).as_posix()
    return f"\n\n{'=' * 78}\n{titel}  (Quelle: {rel})\n{'=' * 78}\n\n{text.strip()}\n"


def textdatei(ziel: Path, kopf: str, teile: list[tuple[str, Path, bool]]) -> None:
    inhalt = kopf + "".join(textteil(t, q, f) for t, q, f in teile)
    rest = PREIS_MUSTER.findall(inhalt) if any(f for *_x, f in teile) else []
    if rest:
        raise SystemExit(f"{ziel.name}: Preisangaben übrig ({rest[:3]}), Stufe 1 wäre nicht blind")
    ziel.write_text(inhalt, encoding="utf-8")


def collage(fotos: list[tuple[str, str]], ordner: Path, titel: str, ziel: Path) -> int:
    """Bildschirmfotos (1920×1080) in zwei Spalten, halbe Größe, beschriftet."""
    bilder = []
    for name, text in fotos:
        p = ordner / name
        if not p.exists():
            raise SystemExit(f"Bildschirmfoto fehlt: {p}")
        bilder.append((text, Image.open(p).convert("RGB").resize((960, 540), Image.LANCZOS)))
    spalten, kopf, rand, beschr = 2, 44, 12, 28
    zeilen = -(-len(bilder) // spalten)
    breite = spalten * 960 + (spalten + 1) * rand
    hoehe = kopf + zeilen * (540 + beschr + rand) + rand
    bogen = Image.new("RGB", (breite, hoehe), pp.HELL[:3])
    d = ImageDraw.Draw(bogen)
    d.text((rand, 10), titel, fill=pp.TINTE[:3], font=pp.schrift(22))
    for i, (text, b) in enumerate(bilder):
        x = rand + (i % spalten) * (960 + rand)
        y = kopf + (i // spalten) * (540 + beschr + rand)
        d.text((x, y + 2), text, fill=pp.TINTE[:3], font=pp.schrift(18))
        bogen.paste(b, (x, y + beschr))
    bogen.save(ziel, optimize=True)
    return len(bilder)


def groesse(p: Path) -> str:
    return f"{p.stat().st_size / 1_000_000:.1f} MB".replace(".", ",")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ziel", type=Path)
    ap.add_argument("--oberflaeche", type=Path, required=True,
                    help="Ordner mit Bildschirmfotos aus game/tests/bildschirmfoto*.gd")
    ap.add_argument("--ohne-zip", action="store_true")
    args = ap.parse_args()

    paket = args.ziel / "bewertungspaket"
    if paket.exists():
        shutil.rmtree(paket)
    s1, s2, pr = paket / "stufe_1", paket / "stufe_2", paket / "prompts"
    for o in (s1, s2, pr):
        o.mkdir(parents=True)
    commit = pp.stand()
    heute = date.today().strftime("%d.%m.%Y")
    kopf = (f"Couch Quest – Max against the Worlds. Stand {heute}, Commit {commit}.\n"
            "Mehrere Dokumente aus dem Projekt hintereinander; jedes beginnt mit einer Linie aus =.\n")

    # Text 1: Spiel und Rätsel (preisblind)
    raetsel = [("Rätsel: Abhängigkeiten über das ganze Spiel", DOCS / "raetsel" / "abhaengigkeiten.md", False)]
    gesehen = []
    for *_x, r, name in pp.ABSCHNITTE:
        if r not in gesehen:
            gesehen.append(r)
            raetsel.append((f"Rätsel: {r}", DOCS / "raetsel" / f"{r}.md", False))
    t1 = s1 / "1_spiel_und_raetsel.txt"
    textdatei(t1, kopf, [
        ("Konzept: Geschichte, Figuren, Welten, Finale", DOCS / "01-konzept.md", True),
        ("Spielsysteme und Bedienung", DOCS / "05-spielsysteme.md", True),
        ("Anspielungsregister (Anspielungen, die Absicht sind)", DOCS / "anspielungsregister.md", True),
        ("Getroffene Entscheidungen mit Begründung", DOCS / "entscheidungen.md", True),
    ] + [(t, q, True) for t, q, _f in raetsel])

    # Text 2: ganzes Skript
    t2 = s1 / "2_skript.txt"
    textdatei(t2, kopf, [(f"Skript: {name}", DOCS / "skript" / f"{s}.md", False)
                         for _k, _w, s, _r, name in pp.ABSCHNITTE])

    # Bilder: Raumübersichten aus dem Screenshot-Test, je Abschnitt eines
    with tempfile.TemporaryDirectory() as tmp:
        boegen = pp.raumfotos(Path(tmp))
        zahl_raeume = len(list((Path(tmp) / "raeume").glob("*.png")))
        for i, b in enumerate(boegen, 3):
            kurz = b.removeprefix("uebersicht_raeume_").removesuffix(".png")
            shutil.copyfile(Path(tmp) / b, s1 / f"{i}_raeume_{kurz}.png")
    if len(boegen) != 6:
        raise SystemExit(f"Erwartet 6 Raumübersichten, gefunden {len(boegen)}")
    n_spiel = collage(FOTOS_SPIEL, args.oberflaeche, "Oberfläche im laufenden Spiel (1920×1080, halbe Größe)",
                      s1 / "9_oberflaeche_spiel.png")
    collage(FOTOS_MENUES, args.oberflaeche, "Menüs und Minispiele (1920×1080, halbe Größe)",
            s1 / "10_oberflaeche_menues.png")

    # Stufe 2: Steam-Seite
    textdatei(s2 / "11_steam_seite_und_markt.txt", kopf,
              [("Steam-Seite: KI-Offenlegung, Markt, Preis, Tags, Barrierefreiheit, Errungenschaften",
                DOCS / "steam-seite.md", False)])

    # Prompts und LIESMICH
    for p in ("1_bewertung.md", "2_steam_und_preis.md"):
        shutil.copyfile(VORLAGE / p, pr / p)
    zeichen = t1.stat().st_size + t2.stat().st_size
    ersetzen = {"DATUM": heute, "COMMIT": commit, "DATEIEN_1": str(len(list(s1.iterdir()))),
                "GROESSE_1": groesse(t1), "GROESSE_2": groesse(t2), "ZAHL_RAEUME": str(zahl_raeume),
                "FOTOS": f"{n_spiel} Fotos", "TOKENS": f"{round(zeichen / 3.3 / 1000, -1):.0f}.000"}
    liesmich = (VORLAGE / "LIESMICH.md").read_text(encoding="utf-8")
    for k, v in ersetzen.items():
        liesmich = liesmich.replace("{{" + k + "}}", v)
    if "{{" in liesmich:
        raise SystemExit("LIESMICH: Platzhalter nicht ersetzt")
    (paket / "LIESMICH.md").write_text(liesmich, encoding="utf-8")

    if len(list(s1.iterdir())) != 10:
        raise SystemExit(f"Stufe 1 hat {len(list(s1.iterdir()))} Dateien statt 10")

    if not args.ohne_zip:
        zipname = args.ziel / "bewertungspaket.zip"
        with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(paket.rglob("*")):
                if p.is_file():
                    z.write(p, Path("bewertungspaket") / p.relative_to(paket))
        print(f"ZIP: {zipname} ({zipname.stat().st_size // 1_000_000} MB)")
    print(f"Paket: {paket} (Stufe 1: 10 Dateien, Stand {commit})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
