#!/usr/bin/env python3
"""Review 21.11.2026, Prüfer an-a: gemeinsame Helfer für die Animations-Prüfwerkzeuge (nur lesend).

Wird von an-a_bestand.py, an-a_messen.py, an-a_boegen.py und an-a_ambiente.py geladen:
  - Pfade (Repo-Wurzel, Spiel, Zielordner der Belege)
  - Figuren-Daten (game/daten/figuren/*.json) und Einzelbilder aus den Bögen (mit „spalten“)
  - Abschnitt je Figur (Prolog, Welt 1 bis 3, Welt 4, Finale; Max, Pixel, Opa übergreifend)
  - Art einer Animation (Stehen, Reden, Gang, Geste, Ruhe-Schleife …)
Bildmaße: belegte Fläche = Alpha > 24.
"""
import json
import re
from functools import lru_cache
from pathlib import Path

from PIL import Image

W = Path(__file__).resolve().parents[4]
SPIEL = W / "game"
REVIEW = W / "docs/review/2026-11-21"
ZIEL = REVIEW / "belege/an-a"
ALPHA = 24

VARIANTEN = {"max_pilz": "max", "max_ente": "max", "pixel_ziege": "pixel", "archimedes_handtuch": "archimedes",
             "sobek_land": "sobek", "faecherwedler_gelb": "faecherwedler", "kalle_ohne_laptop": "kalle",
             "mutti_aus": "mutti", "opa_hologramm": "opa", "schmidt_ohne_brille": "schmidt"}
UEBERGREIFEND = {"max", "pixel", "opa"}
ABSCHNITTE = ["prolog", "welt-1", "welt-2", "welt-3", "welt-4", "finale"]
PRAEFIX = {"P0": "prolog", "W1": "welt-1", "W2": "welt-2", "W3": "welt-3", "W4": "welt-4", "FI": "finale",
           "ZS1": "zwischenspiele", "ZS2": "zwischenspiele", "ZS3": "zwischenspiele", "SYS": "system"}
GAENGE = {"walk", "gehen", "gehen_vorn", "gehen_hinten", "treppe_walk", "treppe", "barfuss", "hexenschuss_gehen",
          "joggen", "kriechen", "laufen", "rennen", "weggehen", "losrennen", "heureka", "tragen", "watscheln",
          "fegen", "jagen", "fahren", "walk_alt"}


def lies(pfad):
    return (W / pfad).read_text(encoding="utf-8", errors="replace")


@lru_cache(maxsize=None)
def figuren():
    """id -> Daten der Figur (bild, animationen, spalten)."""
    out = {}
    for p in sorted((SPIEL / "daten/figuren").glob("*.json")):
        out[p.stem] = json.loads(p.read_text(encoding="utf-8"))
    return out


@lru_cache(maxsize=None)
def welten():
    out = {}
    for ab in ABSCHNITTE:
        p = SPIEL / f"daten/welten/{ab}.json"
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            f = d.get("figuren", [])
            d["_figuren"] = list(f.values()) if isinstance(f, dict) else f
            out[ab] = d
    return out


@lru_cache(maxsize=None)
def kuerzel():
    """(abschnitt, KÜRZEL) -> Figur-ID. Zwischenspiele und System: Kürzel aus dem Prolog."""
    out = {}
    for ab, d in welten().items():
        for f in d["_figuren"]:
            if f.get("kuerzel"):
                out[(ab, f["kuerzel"])] = f["id"]
    for k in ("MAX", "PIX", "OPA"):
        out[("zwischenspiele", k)] = out[("prolog", k)]
        out[("system", k)] = out[("prolog", k)]
    return out


def zeilen_abschnitt(zid):
    return PRAEFIX.get(zid.split("_")[0], "")


def figur_zu_zeile(zid, kue):
    return kuerzel().get((zeilen_abschnitt(zid), kue), "")


@lru_cache(maxsize=None)
def abschnitt(fig):
    """Abschnitt, in dem die Figur (oder ihre Grundfigur) zuerst vorkommt; Max, Pixel, Opa: übergreifend."""
    basis = VARIANTEN.get(fig, fig)
    if basis in UEBERGREIFEND:
        if fig == "max_pilz" or fig == "pixel_ziege":
            return "welt-1"
        if fig in ("max_ente", "opa_hologramm"):
            return "welt-3"
        return "übergreifend"
    for ab, d in welten().items():
        if any(f["id"] == basis for f in d["_figuren"]):
            return ab
    return "?"


def skriptname(fig):
    """Figur-ID -> Popochiu-Skriptname (xxl_ziege -> XxlZiege, strassenmusiker_w3 -> StrassenmusikerW3)."""
    return "".join(t.capitalize() for t in re.split(r"_", fig))


def art(fig, name, a):
    """Grobe Art einer Animation für die Zählung."""
    if name.endswith("_alt"):
        return "Altfassung"
    if name == "idle":
        return "Stehen"
    if name in ("talk", "talk_hand", "talk_geste", "rede_geste"):
        return "Reden"
    if name in GAENGE:
        return "Gang/Fortbewegung"
    if a.get("schleife", True):
        return "Schleife (Ruhe, Arbeit)"
    return "Geste (einmalig)"


def folge(a):
    return list(a.get("folge", range(int(a["bilder"]))))


@lru_cache(maxsize=None)
def bogen(fig):
    return Image.open(SPIEL / f"grafik/figuren/{fig}.png").convert("RGBA")


def bogen_masse(fig):
    d = figuren()[fig]
    gesamt = max(int(a["von"]) + int(a["bilder"]) for a in d["animationen"].values())
    spalten = int(d.get("spalten", gesamt))
    zeilen = -(-gesamt // spalten)
    return gesamt, spalten, zeilen


@lru_cache(maxsize=4096)
def bild(fig, nr):
    """Einzelbild nr (Sheet-Zählung) als RGBA."""
    d = figuren()[fig]
    w, h = d["bild"]
    _, spalten, _ = bogen_masse(fig)
    x0, y0 = (nr % spalten) * w, (nr // spalten) * h
    return bogen(fig).crop((x0, y0, x0 + w, y0 + h))


def anim_bilder(fig, name, abspiel=False):
    """Bilder einer Animation: wie im Bogen gespeichert oder in Abspielfolge (folge)."""
    a = figuren()[fig]["animationen"][name]
    idx = folge(a) if abspiel else range(int(a["bilder"]))
    return [bild(fig, int(a["von"]) + int(i)) for i in idx]


def maske(im):
    return im.getchannel("A").point(lambda v: 255 if v > ALPHA else 0)


def kasten(im):
    """Belegter Kasten (x0, y0, x1, y1) oder None."""
    return maske(im).getbbox()
