#!/usr/bin/env python3
"""Redegesten für Welt 1 und 2 auswählen (AP-02, Review 21.11.: R5-AN-11; Sebastian 2.12.: „mir fehlten die
Animationen beim Reden“, „denk auch an die anderen Figuren“).

Jede Figur mit Einträgen in REDEGESTEN bekommt grob jede dritte Zeile eine Geste, abwechselnd aus ihrer Liste.
Bevorzugt Ausrufe („!“), dann die längsten Sätze, nie zwei Zeilen derselben Figur direkt hintereinander, nie eine
Zeile, die schon eine Geste von Hand hat. `reden_pose` (altes Posen-Reden der Figuren mit Mund von Hand, steht bei ihnen vorn,
tools/mund_hand.py) läuft statt talk, alle anderen Gesten laufen mit dem Satz und gehen danach ins Reden zurück.

Das Werkzeug schreibt den Block zwischen `# <reden_pose>` und `# </reden_pose>` in der Tabelle ZEILE von
game/skripte/gesten_welt_1.gd und gesten_welt_2.gd neu; der Rest der Tabellen bleibt Handarbeit.

Aufruf:  python3 tools/reden_gesten.py            Blöcke schreiben
         python3 tools/reden_gesten.py --pruefen  nur prüfen, ob sie aktuell sind (Rückgabe 1 sonst)
"""
import csv
import json
import math
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
ANTEIL = 3          # jede dritte Zeile

# Gesten, die beim Reden passen (ohne Requisiten-Arbeit wie Rühren, Stempeln, Staken). Reihenfolge = Wechsel.
REDEGESTEN = {
    # Welt 1
    "alwin": ["kochbuch"],
    "goblin_1": ["reden_pose", "pickel"],
    "grimmzahn": ["talk_geste"],  # Prüffund 252: Faust, Daumen, Schild heben (Streik-Geste „protest“ bleibt Handarbeit)
    "goblin_2": ["reden_pose", "gaehnen"],
    "humbert": ["reden_pose", "polieren"],
    "schmied": ["reden_pose", "schweiss_abwischen"],
    "smaugi": ["schniefen"],
    "stabmacher": ["mustern"],
    "toadi": ["haende_ringen", "auf_max_zeigen"],
    "waldemar": ["regelbuch"],
    # Welt 2
    "aegypter": ["reden_pose", "schulterzucken", "klatschen"],
    "archimedes": ["gruebeln", "kopf_kratzen"],
    "beamter_1": ["reden_pose", "gaehnen"],
    "beamter_2": ["reden_pose", "haare_richten"],
    "brian": ["reden_pose", "abwehren", "reden_pose", "seufzen"],
    "cicero": ["reden_pose", "rede", "reden_pose", "toga_zupfen_rede"],  # Räuspern: Faust vor dem Mund, nur ohne Satz
    "faecherwedler": ["arm_ausschuetteln"],
    "faehrmann": ["bart_kratzen"],
    "hermes": ["reden_pose", "tasche"],
    "hieron": ["bart_streichen", "ungeduld", "finger_trommeln"],
    "leonidas": ["bruellen_satz", "pfeife_drehen"],
    "maklerin": ["notieren_reden"],  # notieren mit Mundbewegung (Stufe C, Sebastian 13.12.)
    "moderwort": ["zaubern", "nase_putzen"],
    "nebet": ["reden_pose", "abschmecken"],
    "philosoph": ["schimpfen", "bart_kratzen"],
    "ramses": ["zepter_wiegen", "unentschlossen", "kopftuch"],
    "schreiber": ["reden_pose"],  # mit dem Stift im Mund kann er nicht vorlesen (Tempo-Prüfung B25)
    "steinmetz": ["stirn_wischen"],
    "tiro": ["reden_pose", "umsehen", "reden_pose", "tafel_glaetten"],
    "tourist": ["reden_pose", "hut_faecheln", "stirn_wischen"],
    "touristin": ["reden_pose", "faecheln_mustern"],
    "zeremonienmeister": ["reden_pose", "ankuendigen", "federkrone"],
    "zeldina": ["reden_pose"],
    "strassenmusiker": ["reden_pose"],
}
ART = {"reden_pose": "statt_talk", "dort_ich": "statt_talk", "schniefen": "statt_talk", "bruellen_satz": "statt_talk"}  # sonst "mit"
AM_ENDE = {"abschmecken": 0.3}  # nach dem Satz: mit dem Löffel im Mund redet sie nicht (Runde 9, B13)
SEKUNDEN = {"haende_ringen": 2.4}  # Schleifen, die so lange mit dem Satz laufen (halten_mit)
FEST = {
    "W1_TAV_HUM_1530": "reden_pose",  # Warnruf, da poliert er nicht (Tempo-Prüfung C31)
    # Runde 11 (Sebastian 29.12.: „nicht nur nach 2. Wahl“): Wer warnt oder verkündet, hebt den Finger statt zu grübeln
    "W2_WERK_ARC_0080": "finger_heben",
    "W2_WERK_ARC_0420": "finger_heben",
    "W2_HEBL_ARC_0100": "finger_heben",
    "W2_HEBL_ARC_0190": "finger_heben",
    "W2_TRAI_ARC_0010": "finger_heben",
    "W2_TRAI_ARC_0100": "finger_heben",
    "W2_PARA_ARC_0080": "finger_heben",
    "W2_GRAB_CIC_0170": "dort_ich",  # zeigt auf die Dornen, bei „Ich!“ die Hand auf der Brust
}
ANFANG, ENDE = "\t# <reden_pose>", "\t# </reden_pose>"
WELTEN = {"welt-1": ("W1_", "gesten_welt_1.gd"), "welt-2": ("W2_", "gesten_welt_2.gd")}


def texte():
    with open(SPIEL / "lokalisierung/texte.csv", encoding="utf-8") as f:
        return {r["keys"]: r["de"] for r in csv.DictReader(f)}


def belegte_zeilen():
    ids = set()
    for p in (SPIEL / "skripte").glob("gesten_*.gd"):
        t = p.read_text(encoding="utf-8")
        t = re.sub(re.escape(ANFANG) + r".*?" + re.escape(ENDE), "", t, flags=re.S)
        ids |= set(re.findall(r'^\s*"([A-Z0-9_]+)":\s*\[', t, re.M))
    return ids


def auswahl(ab, praefix, tx, belegt):
    raum = json.loads((SPIEL / f"daten/raeume/{ab}.json").read_text(encoding="utf-8"))
    figuren = {f["kuerzel"]: f["id"] for f in raum.get("figuren", []) if f.get("kuerzel")}
    je_figur = {}
    for key in tx:
        m = re.fullmatch(praefix + r"([A-Z0-9]+)_([A-Z0-9]+)_(\d{4})", key)
        if not m or m.group(2) not in figuren:
            continue
        fid = figuren[m.group(2)]
        pfad = SPIEL / f"daten/figuren/{fid}.json"
        if fid not in REDEGESTEN or not pfad.exists():
            continue
        da = json.loads(pfad.read_text(encoding="utf-8"))["animationen"]
        gesten = [g for g in REDEGESTEN[fid] if g in da]
        if not gesten:
            continue
        je_figur.setdefault(m.group(2), (gesten, []))[1].append(key)
    gewaehlt = []
    for kz, (gesten, keys) in sorted(je_figur.items()):
        keys.sort()
        ziel = max(1, math.ceil(len(keys) / ANTEIL))
        frei = [k for k in keys if k not in belegt]
        # Ausrufe zuerst, dann lange Sätze; Text samt Folgeblasen (_2, _3 …)
        def text(k):
            return " ".join(v for kk, v in tx.items() if kk == k or kk.startswith(k + "_"))
        rang = sorted(frei, key=lambda k: (-text(k).count("!"), -len(text(k)), k))
        wahl = []
        for k in rang:
            i = keys.index(k)
            if any(abs(keys.index(w) - i) <= 1 for w in wahl):
                continue
            wahl.append(k)
            if len(wahl) >= ziel:
                break
        gewaehlt += [(k, kz, FEST.get(k, gesten[i % len(gesten)]), text(k)) for i, k in enumerate(sorted(wahl))]
    return gewaehlt


def block(gewaehlt):
    zeilen = [ANFANG + " Redegesten aus tools/reden_gesten.py (AP-02), nicht von Hand ändern"]
    for k, kz, g, t in gewaehlt:
        kurz = t if len(t) <= 40 else t[:39] + "…"
        art = f'"halten_mit", {SEKUNDEN[g]}' if g in SEKUNDEN else f'"am_ende", {AM_ENDE[g]}' if g in AM_ENDE else f'"{ART.get(g, "mit")}"'
        zeilen.append(f'\t"{k}": ["{kz}", "{g}", {art}],  # {kurz}')
    zeilen.append(ENDE)
    return "\n".join(zeilen)


def main():
    pruefen = "--pruefen" in sys.argv
    tx, belegt, fehler = texte(), belegte_zeilen(), 0
    for ab, (praefix, datei) in WELTEN.items():
        p = SPIEL / "skripte" / datei
        alt = p.read_text(encoding="utf-8")
        neu_block = block(auswahl(ab, praefix, tx, belegt))
        if ANFANG in alt:
            neu = re.sub(re.escape(ANFANG) + r".*?" + re.escape(ENDE), lambda _: neu_block, alt, flags=re.S)
        else:
            i = alt.index("\n}\n", alt.index("const ZEILE"))
            neu = alt[:i] + "\n" + neu_block + alt[i:]
        if neu != alt:
            if pruefen:
                print(f"{datei}: Redegesten nicht aktuell (python3 tools/reden_gesten.py)")
                fehler += 1
            else:
                p.write_text(neu, encoding="utf-8")
        print(f"{datei}: {neu_block.count(chr(10)) - 1} Redegesten")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
