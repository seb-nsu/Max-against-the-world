#!/usr/bin/env python3
"""Prüft Figuren-Animationen mit sprite-check und spriteproof (tools/fremd/) und legt Prüfbögen zum Ansehen an.

Aufruf:
  python3 tools/sprite_pruefung.py --figur waldemar                      alle Bewegungen einer Figur
  python3 tools/sprite_pruefung.py --figur waldemar --animation musical --bogen out/   dazu ein Prüfbogen als PNG
  python3 tools/sprite_pruefung.py --alle [--json bericht.json]          alle Figuren (etwa eine Minute)

Gemeldet werden nur die Prüfungen, die sich an den bekannten Fehlern bewährt haben (Messung in
docs/entwicklerwerkzeuge.md): abgeschnitten am Zellrand, lose Teile, Größe, Bodenlinie und Platz gegen den Stand.
--alles zeigt auch die übrigen (Farbe, Helligkeit, Krümel, Schleifen-Naht und so weiter).

Der Prüfbogen zeigt oben jedes Bild vergrößert, links daneben den Stand, und darunter in Rot, was sich zum Bild davor
geändert hat. Falsche Hände, ein dritter Arm oder ein schwebender Gegenstand sieht keine dieser Prüfungen: Dafür
ist der Bogen da. spriteproof braucht Node.js ab 20; fehlt es, läuft nur sprite-check.

Rückgabe: 0 nichts gemeldet, 1 mindestens eine Meldung, 2 Eingabefehler.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

WURZEL = Path(__file__).resolve().parent.parent
FREMD = WURZEL / "tools" / "fremd"
sys.path[:0] = [str(FREMD / "sprite_check"), str(WURZEL / "tools")]

import sprite_check  # noqa: E402
from animation_pruefen import figur_bilder, figur_laden  # noqa: E402

# Name der fremden Prüfung -> deutsche Bezeichnung. Nur diese Prüfungen meldet der normale Lauf.
KERN = {
    "cut-off": "abgeschnitten", "touches-edge": "am Zellrand", "loose-part": "loses Teil",
    "scale": "Größe anders als im Stand", "ground": "Bodenlinie anders als im Stand",
    "position": "Platz anders als im Stand",
}
KOPF = 18


def zaehlt(fund: dict) -> bool:
    """Meldung im normalen Lauf zeigen? Füße am unteren Zellrand sind bei Max üblich und kein Fehler."""
    if fund["pruefung"] == "cut-off":
        return "at the bottom edge" not in fund["text"]
    if fund["pruefung"] == "touches-edge":
        return any(seite in fund["text"] for seite in ("(top", "(left", "(right"))
    return fund["pruefung"] in KERN


def einzelbilder(d: dict, blatt: Image.Image, name: str) -> list[Image.Image]:
    """Die gezeichneten Bilder der Reihe nach, ohne Abspielfolge und ohne leere Zellen."""
    ohne_folge = {k: v for k, v in d["animationen"][name].items() if k != "folge"}
    kopie = {**d, "animationen": {**d["animationen"], name: ohne_folge}}
    return [b for b in figur_bilder(kopie, blatt, name) if b.getbbox()]


def mit_spriteproof(node: str, ordner: Path, anzahl: int) -> list[dict]:
    r = subprocess.run([node, str(FREMD / "spriteproof" / "bin" / "spriteproof.js"), str(ordner),
                        "--grid", f"{anzahl}x1", "--json"], capture_output=True, text=True, encoding="utf-8")
    if r.returncode not in (0, 1):
        raise RuntimeError(f"spriteproof: {r.stderr.strip()[:300]}")
    return json.loads(r.stdout)


def figur_pruefen(fid: str, nur: str | None = None) -> list[dict]:
    """Alle Meldungen beider Werkzeuge zu einer Figur."""
    d, blatt = figur_laden(fid)
    bilder = {n: einzelbilder(d, blatt, n) for n in d["animationen"]}
    bilder = {n: b for n, b in bilder.items() if len(b) > 1}
    funde: list[dict] = []

    def merken(_stufe: str, name: str, pruefung: str, text: str, werkzeug: str = "sprite-check") -> None:
        if nur in (None, name):
            funde.append({"figur": fid, "animation": name, "pruefung": pruefung, "werkzeug": werkzeug, "text": text})

    masse = []
    for n, b in bilder.items():
        felder = [np.asarray(x) for x in b]
        m = sprite_check.check_one(n, felder, bool(d["animationen"][n].get("schleife")), merken)
        if m:
            masse.append(m)
    if len(masse) > 1:
        sprite_check.check_set(masse, merken)

    node = shutil.which("node")
    if node:
        with tempfile.TemporaryDirectory() as tmp:
            for n, b in bilder.items():
                if nur in (None, n):
                    ziel = Path(tmp) / str(len(b))
                    ziel.mkdir(exist_ok=True)
                    streifen = np.concatenate([np.asarray(x) for x in b], axis=1)
                    Image.fromarray(streifen).save(ziel / f"{n}.png")
            for ziel in sorted(Path(tmp).iterdir()):
                for r in mit_spriteproof(node, ziel, int(ziel.name)):
                    for f in r.get("findings", []):
                        if f["severity"] != "info":
                            merken("", Path(r["file"]).stem, f["check"], f["message"], "spriteproof")
    return funde


def unterschied(vorher: Image.Image, jetzt: Image.Image) -> Image.Image:
    """Blasses Bild, rot, wo es sich zum Bild davor geändert hat (auch dort, wo etwas verschwunden ist)."""
    a, b = np.asarray(vorher).astype(int), np.asarray(jetzt).astype(int)
    da, db = a[..., 3] > 0, b[..., 3] > 0
    anders = (da != db) | (da & db & (np.abs(a[..., :3] - b[..., :3]).sum(2) > 60))
    aus = np.zeros_like(b, dtype=np.uint8)
    aus[db] = np.concatenate([(b[..., :3] // 3 + 150), np.full(b.shape[:2] + (1,), 255)], axis=2)[db]
    aus[anders] = (225, 30, 30, 255)
    return Image.fromarray(aus)


def bogen(fid: str, name: str, ziel: Path, zoom: int = 3, je_zeile: int = 6) -> Path:
    """Prüfbogen: je Block oben die Bilder (links der Stand), darunter der Unterschied zum Bild davor."""
    d, blatt = figur_laden(fid)
    if name not in d["animationen"]:
        raise ValueError(f"Animation {name} fehlt bei {fid}")
    bilder = einzelbilder(d, blatt, name)
    stand = einzelbilder(d, blatt, "idle")[0] if "idle" in d["animationen"] else bilder[0]
    kaesten = [b.getbbox() for b in [stand, *bilder]]
    x0, y0 = min(k[0] for k in kaesten), min(k[1] for k in kaesten)
    x1, y1 = max(k[2] for k in kaesten), max(k[3] for k in kaesten)
    breite, hoehe = (x1 - x0) * zoom, (y1 - y0) * zoom

    def gross(b: Image.Image) -> Image.Image:
        return b.crop((x0, y0, x1, y1)).resize((breite, hoehe), Image.Resampling.NEAREST)

    zeilen = -(-len(bilder) // je_zeile)
    block = 2 * (hoehe + KOPF)
    aus = Image.new("RGB", ((breite + 6) * (je_zeile + 1), block * zeilen), (112, 128, 118))
    stift = ImageDraw.Draw(aus)
    for z in range(zeilen):
        oben = z * block
        stift.text((4, oben + 3), "Stand", fill="white")
        aus.paste(gross(stand), (0, oben + KOPF), gross(stand))
        for s, i in enumerate(range(z * je_zeile, min(len(bilder), (z + 1) * je_zeile)), start=1):
            x = s * (breite + 6)
            stift.text((x + 4, oben + 3), f"{fid}/{name} Bild {i}", fill="white")
            aus.paste(gross(bilder[i]), (x, oben + KOPF), gross(bilder[i]))
            rot = gross(unterschied(bilder[i - 1] if i else stand, bilder[i]))
            aus.paste(rot, (x, oben + hoehe + 2 * KOPF), rot)
    ziel.mkdir(parents=True, exist_ok=True)
    datei = ziel / f"{fid}_{name}.png"
    aus.save(datei)
    return datei


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--figur", help="Figur aus game/daten/figuren")
    p.add_argument("--animation", help="nur diese Bewegung")
    p.add_argument("--alle", action="store_true", help="alle Figuren")
    p.add_argument("--alles", action="store_true", help="auch die unzuverlässigen Prüfungen zeigen")
    p.add_argument("--bogen", type=Path, metavar="ORDNER", help="Prüfbogen als PNG schreiben (mit --figur)")
    p.add_argument("--json", type=Path, help="Bericht als JSON schreiben")
    a = p.parse_args()
    if bool(a.figur) == a.alle:
        p.error("entweder --figur <id> oder --alle angeben")
    if (a.animation or a.bogen) and a.alle:
        p.error("--animation und --bogen brauchen --figur")
    if not shutil.which("node"):
        print("Hinweis: Node.js fehlt, spriteproof wird ausgelassen.")
    daten = WURZEL / "game" / "daten" / "figuren"
    figuren = sorted(f.stem for f in daten.glob("*.json")) if a.alle else [a.figur]
    try:
        if a.animation and a.animation not in figur_laden(a.figur)[0]["animationen"]:
            raise ValueError(f"Animation {a.animation} fehlt bei {a.figur}")
        if a.alle:
            with ProcessPoolExecutor(4) as pool:
                funde = [f for liste in pool.map(figur_pruefen, figuren) for f in liste]
        else:
            funde = figur_pruefen(a.figur, a.animation)
        if a.bogen:
            namen = [a.animation] if a.animation else list(figur_laden(a.figur)[0]["animationen"])
            for n in namen:
                print(f"Prüfbogen: {bogen(a.figur, n, a.bogen)}")
    except (OSError, ValueError, RuntimeError) as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 2
    if not a.alles:
        funde = [f for f in funde if zaehlt(f)]
    for f in funde:
        print(f"{f['figur']}/{f['animation']}: {KERN.get(f['pruefung'], f['pruefung'])} ({f['werkzeug']}: {f['text']})")
    print(f"{len(figuren)} Figur(en), {len(funde)} Meldungen "
          f"an {len({(f['figur'], f['animation']) for f in funde})} Bewegungen")
    if a.json:
        a.json.write_text(json.dumps(funde, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if funde else 0


if __name__ == "__main__":
    sys.exit(main())
