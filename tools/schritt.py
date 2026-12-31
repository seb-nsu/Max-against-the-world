#!/usr/bin/env python3
"""Schrittweite je Gang messen und in die Figurendaten schreiben (AP-03, Review 21.11.: R5-AN-09).

Ein Gang im Sheet läuft auf der Stelle: Der Fuß, der am Boden steht, wandert von Bild zu Bild nach hinten. Die
Strecke, die er in einem ganzen Zyklus zurücklegt, ist die Schrittweite (`schritt_px`). Läuft die Figur im Spiel
mit `schritt_px / Zyklusdauer` Pixeln je Sekunde (bei Skala 1), bleiben die Füße am Boden stehen. Das ist die
Idee „Root Motion“ aus ozz-animation (docs/quellen.md), ohne dessen Laufzeit.

Messung: Das unterste Band der Figur (Bodenkontakt, 3 % der Höhe) wird je Bildwechsel um dieselbe Strecke nach
hinten verschoben; gesucht ist die Strecke, bei der es über alle Bildwechsel am besten auf das jeweils nächste
Bild passt (der Standfuß wandert gleichmäßig). Geprüft an Max: 150 px/s, wie im Spiel und im Review-GIF
auf dem 20-px-Raster; Max mit Hexenschuss 59 px/s (Review: etwa 55).
Wo die Messung nicht greift (Vierbeiner, deren Pfoten im Bild kaum nach hinten wandern), steht ein fester
Wert mit Grund in FEST.

`CQFigur` liest `schritt_px` und lässt die Beine so schnell laufen, wie die Figur sich bewegt
(`_bein_faktor`); weicht ein Tempo zu stark ab, gleicht `laufen_zu` das Tempo an.

Aufruf:  python3 tools/schritt.py            schritt_px in game/daten/figuren/*.json schreiben
         python3 tools/schritt.py --pruefen  nur prüfen, ob die Werte aktuell sind; meldet dazu jedes
                                             walk_speed (Popochiu-Gang), das um mehr als 15 % abweicht
         python3 tools/schritt.py --liste    Tabelle aller Gänge
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
sys.path.insert(0, str(WURZEL / "tools" / "lauf_rig"))
import beine_pruefen as bp  # noqa: E402  (Sheets lesen, Gangnamen)

GANG_WORTE = bp.GANG_WORTE + ("weggehen", "losrennen", "heureka", "barfuss", "kriechen", "rueckwaerts")
# (Figur, Gang) -> (Schrittweite in px je Zyklus, Grund)
# Im Spiel geprüft (Review 21.11., Teil 2, GIFs auf dem 20-px-Raster in belege/an-a/gang/, Urteil „Füße
# halten“): Dort gilt das Tempo des Spiels als richtig, die Messung greift bei diesen Gängen nicht sauber
# (Flugphase, 12-Bilder-Gang, Tier). Wert = Tempo × Zyklusdauer.
FEST = {
    ("sitcom_vater", "walk"): (100, "P6 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen (Knöchel im Skelett und Farbvergleich am Fuß); "
                                    "Band-Messung 48 (Hausschuhe überlappen)"),
    ("sitcom_vater", "walk_leer"): (100, "wie walk (Vater ohne Huhn, gleiche Skelette)"),
    ("dr_werbepause", "rennen"): (300, "P6 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen (Knöchel im Skelett und Farbvergleich am Fuß); "
                                       "Rennzyklus mit Flugphase, Standfuß ~25 px je Bild; das Blatt schaut nach links"),
    ("zeldina_finale", "walk"): (134, "PixelLab-Gang 25.12.2026, dritte Runde: 16 Bilder, Schuhe wandern rund 8,4 px je Bild"),
    ("maklerin", "walk"): (68, "P6 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen (Knöchel im Skelett und Farbvergleich am Fuß); "
                               "Band-Messung 84"),
    ("moderwort", "walk"): (112, "P6 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen (Knöchel im Skelett und Farbvergleich am Fuß); "
                                 "Robe schleift am Boden, Band-Messung 84"),
    ("mutter", "walk"): (108, "P6 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen (Knöchel im Skelett und Farbvergleich am Fuß); "
                              "Band-Messung 96 (Rocksaum)"),
    ("stabmacher", "walk"): (84, "P6 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen (Knöchel im Skelett und Farbvergleich am Fuß); "
                                  "Band-Messung 96"),
    ("waldemar", "walk"): (180, "PixelLab-Gang 25.12.2026, dritte Runde: 16 Bilder, Standfuß 11 bis 12 px je Bild"),
    ("zeldina", "walk"): (132, "P6 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen (Knöchel im Skelett und Farbvergleich am Fuß); "
                               "Rocksaum verdeckt die Stiefel, Band-Messung 96"),
    ("hermes", "joggen"): (132, "P6 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen (Knöchel im Skelett und Farbvergleich am Fuß); "
                                "barfuß, Flugphase"),
    ("opa", "walk"): (62, "Gang aus Sebastians Gemini-GIF (GIF-Paket 3, 20.12.2026), seit 21.12. mit PixelLab aus dem "
                          "Standbild neu gezeichnet (15 Bilder, gleiche Skelette): Standfuß wandert rund 62 px je "
                          "Zyklus; die Band-Messung (60) trifft die zwei überlappenden Pantoffeln nicht sauber"),
    ("modell_0815", "walk"): (138, "PixelLab 21.12.2026 (GIF-Liste Nr. 20): rollt auf Rädern, der Körper wippt nur; "
                                  "das Bodenband wandert nicht, deshalb das Tempo der GIF-Fassung (138 px je 1,84 s)"),
    ("max", "barfuss"): (96, "Seitengang-Bauplan (23.12.2026, seitengang_barfuss.json): 4 × schritt 24 wie walk"),
    ("max", "hexenschuss_gehen"): (60, "Seitengang-Bauplan (23.12.2026, seitengang_hexenschuss.json): 4 × schritt 15"),
    ("max_kaesemann", "barfuss"): (96, "wie max"),
    ("max_kaesemann", "hexenschuss_gehen"): (60, "wie max"),
    ("hofkater", "weggehen"): (44, "im Spiel geprüft: 55 px/s, Füße halten"),
    ("leonidas", "losrennen"): (260, "Lauf aus Sebastians Gemini-GIF (16.12.): 10 Bilder à 100 ms bei 260 px/s, "
                                                "Standbein wandert ~27 px je Bild"),
    ("leonidas", "walk"): (164, "PixelLab-Gang 30.12.2026: 16 Bilder, Standfuß wandert 9 bis 11 px je Bild (Schrittlänge und "
                                "Rumpf ausgeglichen)"),
    ("leonidas", "rueckwaerts"): (164, "sein Gang in umgekehrter Bildfolge: gleiche Schrittweite wie walk"),
    ("schwarze_katze", "walk"): (27, "PixelLab-Gang 25.12.2026, dritte Runde: 12 Bilder, Pfoten 2 bis 2,5 px je Bild"),
    ("goblin_2", "walk"): (48, "P5 23.12.2026: PixelLab-Gang aus gleichmäßigem Skelett, 12 Bilder; Standfuß in "
                               "den untersten 2 Zeilen 4 px je Bild, Band-Messung 60 (Hosenbeine im Band)"),
    ("kommissar", "walk"): (90, "P5 21.12.2026: PixelLab-Gang, 12 Bilder, Standfuß nachgemessen; "
                         "Band-Messung 72 (Mantelsaum und Schuhe überlappen)"),
    ("faehrmann", "walk"): (138, "27.12.2026: Standfuß im Blatt nachgemessen, 11,5 px je Bild über 12 Bilder (vorher 72, die Füße "
                         "rutschten); Band-Messung versagt (der Stab steht im Bodenband)"),
    ("gollo", "walk"): (53, "PixelLab-Gang 25.12.2026: Schleife ist ein Schritt, Abstand der Schuhe beim Auftreten 53 px"),
    ("alwin", "walk"): (72, "P5 23.12.2026: PixelLab-Gang aus gleichmäßigem Skelett, 12 Bilder; Standfuß "
                         "6 px je Bild in 10 von 12 Wechseln, Band-Messung 84"),
    ("grimmzahn", "walk"): (60, "P5 23.12.2026: PixelLab-Gang aus gleichmäßigem Skelett, 12 Bilder; Standfuß "
                         "im Mittel 5 px je Bild (wie Band-Messung)"),
    ("minka", "walk"): (52, "PixelLab-Gang 25.12.2026, 8 Bilder à 75 ms: Pfoten am Boden, von Hand nachgemessen"),
    ("hyaene", "walk"): (85, "Gang aus Sebastians Gemini-GIF (20.12.2026, Nr 1243): 15 Bilder, die Pfoten am Boden "
                         "wandern 4 bis 8 px je Bild (Summe 85)"),
    # CX-2 (5.12.): Weg nach vorn/hinten, die Pfoten wandern im Bild nicht seitlich, Messung 0. Gewählt so, dass die
    # Beine bei walk_speed 110 mit etwa 45 ms je Bild laufen (statt 70 ms), nahe am Takt des Seitengangs (30 ms)
    ("pixel", "gehen_vorn"): (40, "Weg nach vorn: Beine bei 110 px/s mit etwa 45 ms je Bild (CX-2)"),
    ("pixel", "gehen_hinten"): (40, "Weg nach hinten: wie gehen_vorn (CX-2)"),
    ("pixel_ziege", "gehen"): (70, "Prüffund 1410, Sebastian 12.12.: der schnelle Takt (30 ms) passte nicht, der langsame "
                                  "schon; 80 ms je Bild bei Pixels 110 px/s, die kurzen Beine gleiten dabei etwas"),
    # Animationsprüfung 10.12.2026: Max hatte für vorn/hinten keinen Wert, langsame Skriptwege liefen darum mit
    # vollem Beintempo. Wie sein Seitengang (72 px, 8 Bilder zu 60 ms): bei walk_speed 150 unverändert.
    ("max", "gehen_vorn"): (58, "Weg nach vorn (GIF-Gang 20.12.2026: 13 Bilder zu 75 ms, gleicher Zyklus): neuer Gang 12.12.2026 mit 120 ms je Bild (Sebastian: mit 60 und 90 ms "
                             "zu schnell); senkrecht gilt 0,4 × 150 px/s (CQFigur.TIEFE_TEMPO), 58 px halten Beinfaktor 1"),
    ("max", "gehen_hinten"): (58, "Weg nach hinten: GIF-Gang 20.12.2026 (15 Bilder zu 65 ms, Zyklus 0,975 s wie "
                               "gehen_vorn), daher wie gehen_vorn 58"),
    ("max", "treppe_walk"): (32, "Prüffund 862 Runde 4 (13.12.2026): Schuhe nach dem Stand neu gemalt, Beine und Takt "
                                 "gleich; die Band-Messung liefert mit der neuen Sohle 48 statt 32"),
    ("max", "treppe_ab_walk"): (80, "Beintakt wie bisher; auf der Treppe führt daten/figuren_treppe.json die Füße Stufe für Stufe"),
    ("max_kaesemann", "treppe_walk"): (32, "wie max treppe_walk (Prüffund 862)"),
    ("sobek_land", "kriechen"): (50, "Bauch am Boden, Band-Messung greift nicht; die Vorderpfote wandert im Stand 33 px "
                                     "in 12 von 18 Bildern (GIF Nr. 97, 22.12.2026)"),
    ("max_kaesemann", "gehen_vorn"): (58, "wie Max"),
    ("max_kaesemann", "gehen_hinten"): (58, "wie Max"),
    ("max_pilz", "gehen_vorn"): (58, "wie Max (Prüffund Nr 908, 12.12.2026: neuer Vorwärtsgang, Band-Messung 8)"),
    ("max_pilz", "gehen_hinten"): (58, "wie Max"),
    ("xxl_ziege", "walk"): (125, "PixelLab-Gang 25.12.2026, 12 Bilder: Hufe von Hand nachgemessen, Band-Messung 60"),
    ("xxl_ziege", "gehen"): (125, "wie walk (25.12.2026)"),
    ("schmiede_ziege", "gehen"): (66, "PixelLab-Gang 25.12.2026, 8 Bilder: Hufe wandern rund 8 px je Bild"),
    ("cicero", "walk"): (92, "PixelLab-Gang 25.12.2026: läuft nach links, Standfuß 7 bis 8 px je Bild"),
    ("tourist", "walk"): (75, "PixelLab-Gang 25.12.2026: ein Doppelschritt aus dem Stand, Standfuß nachgemessen"),
    ("touristin", "walk"): (60, "PixelLab-Gang 25.12.2026: ein Schritt aus dem Stand, Standfuß nachgemessen"),
    ("toadi", "walk"): (58, "PixelLab-Gang 25.12.2026, dritte Runde: 16 Bilder, Schuhe 3,5 bis 4 px je Bild"),
    ("dr_werbepause", "gehen"): (78, "PixelLab-Gang 31.12.2026: 12 Bilder sind ein Schritt, Abstand der Schuhe beim Auftreten 78 px"),
    ("goblin_1", "walk"): (78, "PixelLab-Gang 31.12.2026: Standfuß nachgemessen"),
    ("kommissar", "leine_gehen"): (124, "PixelLab-Gang 31.12.2026: Standfuß 9 bis 10 px je Bild, 13 Bilder; Band-Messung 130"),
    ("hyaene", "walk_leine"): (85, "wie walk, nur mit Halsband"),
    ("humbert", "gehen_leer"): (112, "PixelLab-Gang 31.12.2026: Standfuß nachgemessen"),
    ("pixel", "walk"): (42, "PixelLab-Gang 25.12.2026, dritte Runde: 12 Bilder, Pfoten 3,5 px je Bild"),
}
GRENZE = 0.15


def ist_gang(name):
    return any(w in name for w in GANG_WORTE) and not name.endswith("_posen")


def messen(d, im, name):
    a = d["animationen"][name]
    fr = bp.bilder(d, im, name)
    folge = a.get("folge", list(range(len(fr))))
    ms = [b[..., 3] > 0 for b in fr]
    zeilen = [np.nonzero(m.any(1))[0] for m in ms if m.any()]
    if not zeilen:
        return 0
    unten = max(z[-1] for z in zeilen)
    hoehe = max(z[-1] - z[0] + 1 for z in zeilen)
    band = max(2, int(round(hoehe * 0.03)))
    breite, weit = ms[0].shape[1], int(hoehe * 0.3)
    # Überdeckung des Bodenbands je Bildwechsel und Verschiebung dx (0 .. weit+1 px nach hinten)
    tab = []
    for i in range(len(folge)):
        A = ms[folge[i]][unten - band + 1:unten + 1]
        B = ms[folge[(i + 1) % len(folge)]][unten - band + 1:unten + 1]
        zeile = []
        for dx in range(weit + 2):
            As = np.zeros_like(A)
            As[:, :breite - dx] = A[:, dx:]
            u = (As | B).sum()
            zeile.append((As & B).sum() / u if u else 0.0)
        tab.append(zeile)
    tab = np.array(tab)
    # Eine gleichmäßige Geschwindigkeit für alle Bildwechsel (Zehntelpixel), die am besten passt; Fußwechsel
    # und Ausreißer zählen so nur anteilig
    best = (-1.0, 0.0)
    for z in range(weit * 10):
        v = z / 10
        f, r = int(v), v - int(v)
        summe = float((tab[:, f] * (1 - r) + tab[:, f + 1] * r).sum())
        if summe > best[0] + 1e-9:
            best = (summe, v)
    return int(round(best[1] * len(folge)))


def zyklus(a):
    return len(a.get("folge", range(int(a["bilder"])))) * int(a["ms"]) / 1000.0


def alle():
    """{fid: {gang: schritt_px}} für alle Figuren."""
    out = {}
    for p in sorted((SPIEL / "daten/figuren").glob("*.json")):
        d, im = bp.sheet(p.stem)
        werte = {}
        for name in d["animationen"]:
            if not ist_gang(name):
                continue
            if (p.stem, name) in FEST:
                werte[name] = FEST[(p.stem, name)][0]
            else:
                s = messen(d, im, name)
                if s:
                    werte[name] = s
        out[p.stem] = werte
    return out


def walk_speed(fid):
    for t in (SPIEL / "game/characters").glob(f"*/character_{fid}.tscn"):
        m = re.search(r"^walk_speed = ([\d.]+)", t.read_text(encoding="utf-8"), re.M)
        if m:
            return float(m.group(1))
    return None


def main():
    pruefen, liste = "--pruefen" in sys.argv, "--liste" in sys.argv
    werte, fehler, hinweise = alle(), 0, []
    for fid, gaenge in werte.items():
        pfad = SPIEL / f"daten/figuren/{fid}.json"
        d = json.loads(pfad.read_text(encoding="utf-8"))
        neu = json.loads(json.dumps(d))
        for name, a in neu["animationen"].items():
            if name in gaenge:
                a["schritt_px"] = gaenge[name]
            else:
                a.pop("schritt_px", None)
        if neu != d:
            if pruefen:
                print(f"{fid}: schritt_px nicht aktuell (python3 tools/schritt.py)")
                fehler += 1
            else:
                pfad.write_text(json.dumps(neu, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        A = neu["animationen"]
        for name, s in gaenge.items():
            natuerlich = s / zyklus(A[name])
            if liste:
                print(f"{fid:22} {name:18} {s:4d} px  {zyklus(A[name]):4.2f} s  {natuerlich:5.0f} px/s")
        # Popochius Gang (walk, bei den Ziegen gehen) gegen walk_speed der Figur
        haupt = "gehen" if "gehen" in gaenge and "gehen_vorn" not in A else "walk"
        ws = walk_speed(fid)
        if haupt in gaenge and ws:
            natuerlich = gaenge[haupt] / zyklus(A[haupt])
            if abs(ws / natuerlich - 1) > GRENZE:
                hinweise.append(f"{fid} {haupt}: walk_speed {ws:.0f} px/s, Schritt passt zu {natuerlich:.0f} px/s "
                                f"(Beine laufen mit {ws / natuerlich:.2f}-facher Geschwindigkeit)")
    if pruefen or liste:
        for h in hinweise:
            print("Hinweis: " + h)
    print(f"schritt_px für {sum(len(g) for g in werte.values())} Gänge"
          + (", aktuell" if pruefen and not fehler else ""))
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
