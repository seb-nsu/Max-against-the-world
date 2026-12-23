#!/usr/bin/env python3
"""Review 23.12.2026, Prüfer tx: Ton am Text (nur lesen, schreibt nichts).

Vergleicht für die Zeilen W4_*, FI_* (und ZS3_*) aus game/lokalisierung/texte.csv:
  - die Textprüfsumme in docs/audio/vertont.csv / vertont-en.csv mit dem heutigen Wortlaut
    (Rechenweg wie tools/vertonung.py: sha1 des Sprechtexts, 12 Zeichen; Sprechtext kommt aus
    docs/audio/betonung/*.csv, sonst gilt der Text der Blase),
  - ob game/audio/stimmen/<sprache>/<ID>.ogg vorhanden ist,
  - wo der Sprechtext bewusst vom angezeigten Text abweicht.

Aufruf:  python3 docs/review/2026-12-23/werkzeuge/tx_ton.py [--alle-sprechtexte]
"""
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PRAEFIXE = ("W4_", "FI_", "ZS3_")
SPALTEN = {"de": "Sprechtext", "en": "Sprechtext EN"}
VERTONT = {"de": "vertont.csv", "en": "vertont-en.csv"}


def pruefsumme(text):
    return hashlib.sha1(text.strip().encode("utf-8")).hexdigest()[:12]


def texte():
    with (ROOT / "game/lokalisierung/texte.csv").open(encoding="utf-8") as f:
        return {z["keys"]: z for z in csv.DictReader(f) if z["keys"].startswith(PRAEFIXE)}


def betonung():
    out = {}
    for pfad in sorted((ROOT / "docs/audio/betonung").glob("*.csv")):
        with pfad.open(encoding="utf-8") as f:
            for z in csv.DictReader(f):
                if z.get("ID"):
                    out[z["ID"].strip()] = z
    return out


def basis(id_):
    return re.sub(r"_\d+$", "", id_) if re.search(r"_\d{4}_\d+$", id_) else id_


def blase(id_):
    m = re.search(r"_\d{4}_(\d+)$", id_)
    return int(m.group(1)) if m else 1


def sprechtext(id_, text, bet, sprache):
    """Wie tools/vertonung.py sprechtext(): None = bewusst stumm."""
    sp = SPALTEN[sprache]

    def feld(z):
        if z is None:
            return ""
        s = (z.get(sp) or "").strip()
        if not s and sprache != "de" and (z.get("Sprechtext") or "").strip() == "-":
            s = "-"
        return s
    eigen, bas = bet.get(id_), bet.get(basis(id_))
    se, sb = feld(eigen), feld(bas)
    if eigen and se and (eigen is not bas or "//" not in se):
        t = se
    else:
        if not bas or not sb:
            return text
        teile = [x.strip() for x in sb.split("//")]
        n = blase(id_)
        if len(teile) == 1:
            t = teile[0] if teile[0] == "-" else text
        else:
            t = teile[n - 1] if n <= len(teile) else ""
    return None if t in ("-", "") else t


def main():
    alle = "--alle-sprechtexte" in sys.argv
    tx, bet = texte(), betonung()
    for sprache in ("de", "en"):
        with (ROOT / "docs/audio" / VERTONT[sprache]).open(encoding="utf-8") as f:
            vertont = {z["ID"]: z for z in csv.DictReader(f)}
        ordner = ROOT / "game/audio/stimmen" / sprache
        veraltet, ohne_datei, ohne_beleg, stumm, abweichend, leer = [], [], [], [], [], []
        for id_, z in sorted(tx.items()):
            text = z[sprache]
            if not text.strip():
                leer.append(id_)
                continue
            gesprochen = sprechtext(id_, text, bet, sprache)
            datei = (ordner / f"{id_}.ogg").exists()
            if gesprochen is None:
                stumm.append((id_, text, datei))
                continue
            if gesprochen.strip() != text.strip():
                abweichend.append((id_, text, gesprochen))
            v = vertont.get(id_)
            if not datei:
                ohne_datei.append((id_, text))
            if not v:
                if datei:
                    ohne_beleg.append(id_)
            elif v["Textprüfsumme"] != pruefsumme(gesprochen):
                veraltet.append((id_, text, v["Datum"]))
        print(f"\n===== {sprache.upper()} =====")
        je = Counter(i.split("_")[0] for i in tx)
        print("Blasen:", dict(je))
        print(f"Aufnahme veraltet (Prüfsumme passt nicht zum heutigen Sprechtext): {len(veraltet)}")
        for i, t, d in veraltet:
            print(f"  {i} [{d}] {t}")
        print(f"Gesprochene Blase ohne Datei: {len(ohne_datei)}")
        je_sprecher = Counter(i.split("_")[2] for i, _ in ohne_datei)
        print("  je Sprecher:", dict(je_sprecher))
        for i, t in ohne_datei:
            print(f"  {i} {t}")
        print(f"Datei ohne Eintrag in {VERTONT[sprache]}: {len(ohne_beleg)} {ohne_beleg[:20]}")
        print(f"Bewusst stumm (Sprechtext „-“): {len(stumm)}")
        for i, t, d in stumm:
            print(f"  {i} {'(Datei da!)' if d else ''} {t}")
        print(f"Sprechtext weicht vom angezeigten Text ab: {len(abweichend)}")
        for i, t, g in abweichend:
            if alle or i.split("_")[0] in ("W4", "FI"):
                print(f"  {i}\n     Text:   {t}\n     Spricht: {g}")
        if leer:
            print(f"Leerer Text: {len(leer)} {leer}")


if __name__ == "__main__":
    main()
