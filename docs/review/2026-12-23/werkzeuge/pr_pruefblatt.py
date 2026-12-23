#!/usr/bin/env python3
"""Prüfblätter für die Animationen eines PR-Zweigs (Review 23.12.2026, ändert nichts am Spiel).

  python3 pr_pruefblatt.py NR CHECKOUT ZIEL [--nur FIGUR[,FIGUR]] [--ohne-raum]
  python3 pr_pruefblatt.py main:ABSCHNITT CHECKOUT ZIEL [--ohne DATEI]   Bestand eines Abschnitts auf main (z. B. main:welt-4);
          DATEI nennt je Zeile „blatt/animation“, die ausgelassen werden (etwa weil ein offener PR sie ersetzt)

NR        PR-Nummer; der Stand wird als Git-Ref pr/NR gelesen (vorher holen:
          git fetch origin "+refs/pull/NR/head:pr/NR")
CHECKOUT  Arbeitsverzeichnis, in dem pr/NR ausgecheckt und in Godot importiert ist (für die Raumaufnahme);
          das Werkzeug kopiert _r6_animraum.gd dorthin nach game/tests/ (Muster _*.gd steht in .gitignore).
ZIEL      Ausgabeordner. Je geänderter oder neuer Animation entsteht ZIEL/<blatt>__<animation>.png:
            Zeile 1  Stand main: jedes Bild der Folge (höchstens 16, gleichmäßig ausgewählt), auf Grün,
                     damit durchsichtig gewordene Flächen auffallen
            Zeile 2  Stand PR: ebenso
            Zeile 3  im Raum (Godot, echte Skala, mit Max daneben): Ausschnitt um die Figur, höchstens 12 Bilder,
                     daneben ein ganzes Raumbild 640×360
          dazu ZIEL/messwerte.md mit Zahlen je Animation und den Stellen im Code, die sie abspielen.
Die Raumaufnahme stellt den Anfangszustand des Abschnitts her und spielt die Animation an der Stelle,
an der die Figur dort steht (oder neben Max, wenn sie zu Beginn fehlt). Das ist nicht die Szene aus dem Spiel.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import anim_vergleich as av  # noqa: E402

GODOT = "/home/user/werkzeug/godot-gl"
GANG = re.compile(r"^(walk|laufen|rennen|gang|schleichen|hinken|krabbeln|watscheln|trab|galopp)")
RUHE = re.compile(r"^(idle|talk|reden|stand)")
SKRIPT = {"prolog": "prolog", "welt-1": "welt_1", "welt-2": "welt_2", "welt-3": "welt_3", "welt-4": "welt_4", "finale": "finale"}


def figuren_karte():
    karte = {}
    for p in sorted(glob.glob(os.path.join(av.REPO, "game/daten/welten/*.json"))):
        ab = os.path.basename(p)[:-5]
        for f in json.load(open(p))["figuren"]:
            r = f.get("raum")
            r = [r] if isinstance(r, str) else (r or [])
            if r and f.get("kuerzel"):
                karte.setdefault(f["id"], []).append((ab, f["kuerzel"], r))
    return karte


def figur_zu_blatt(blatt, karte):
    best = None
    for i in karte:
        if blatt == i or blatt.startswith(i + "_"):
            if best is None or len(i) > len(best):
                best = i
    return best


def aufrufe(checkout, anim):
    """Stellen im Code des PR-Stands, die den Animationsnamen als Zeichenkette nennen."""
    r = subprocess.run(["grep", "-rnF", "--include=*.gd", "--include=*.json", "--include=*.tscn", f'"{anim}"',
                        "game/skripte", "game/game", "game/daten/welten"], cwd=checkout, capture_output=True, text=True)
    return [z.split(":", 2)[0][5:] + ":" + z.split(":", 2)[1] for z in r.stdout.splitlines()]


def messen(ref, blatt, anim):
    bl, ms, a = av.bilder(ref, blatt, anim)
    if not bl:
        return None
    ruhe, _, _ = av.bilder(ref, blatt, "idle")
    rk = ruhe[0].getbbox() if ruhe and ruhe[0].getbbox() else None
    rfarben = set()
    for im in ruhe[:4]:
        rfarben |= {c[1][:3] for c in im.getcolors(1 << 20) if c[1][3] > 0}
    fuss, hoch, mitte, halb, leer = [], [], [], 0, 0
    neu = set()
    for im in bl:
        k = im.getbbox()
        if not k:
            leer += 1
            continue
        fuss.append(k[3]); hoch.append(k[3] - k[1]); mitte.append((k[0] + k[2]) / 2)
        for n, c in im.getcolors(1 << 20):
            if 0 < c[3] < 255:
                halb += n
            if c[3] > 0 and c[:3] not in rfarben:
                neu.add(c[:3])

    def unterschied(x, y):
        if x is None or y is None or x.size != y.size:
            return -1
        px, py = x.load(), y.load()
        return sum(1 for i in range(0, x.width) for j in range(0, x.height) if (px[i, j][3] > 0) != (py[i, j][3] > 0))
    sprung = max((abs(mitte[i] - mitte[i - 1]) for i in range(1, len(mitte))), default=0)
    return {
        "bilder": len(bl), "zellen": len({id(x) for x in bl}) if False else len(set(a.get("folge") or range(a["bilder"]))),
        "ms": ms, "dauer": round(len(bl) * ms / 1000, 2), "schleife": a.get("schleife", False),
        "fuss": (min(fuss), max(fuss)) if fuss else None, "ruhe_fuss": rk[3] if rk else None,
        "hoehe": (min(hoch), max(hoch)) if hoch else None, "ruhe_hoehe": (rk[3] - rk[1]) if rk else None,
        "anfang_zu_ruhe": unterschied(bl[0], ruhe[0] if ruhe else None),
        "ende_zu_ruhe": unterschied(bl[-1], ruhe[0] if ruhe else None),
        "mitte_sprung": round(sprung, 1), "halbtransparent": halb, "neue_farben": len(neu), "leere_bilder": leer,
        "zelle": av.daten(ref, blatt)["bild"],
    }


def auswahl(liste, n):
    if len(liste) <= n:
        return list(liste)
    return [liste[round(i * (len(liste) - 1) / (n - 1))] for i in range(n)]


def reihe(bilder, skala, grund=(52, 104, 64, 255), hoehe=None):
    if not bilder:
        return Image.new("RGBA", (120, hoehe or 60), (40, 40, 40, 255))
    kaesten = []
    for im in bilder:
        k = Image.new("RGBA", im.size, grund)
        k.alpha_composite(im)
        kaesten.append(k.resize((im.width * skala, im.height * skala), Image.NEAREST) if skala != 1 else k)
    w = sum(k.width + 2 for k in kaesten)
    h = max(k.height for k in kaesten)
    aus = Image.new("RGBA", (w, h), (20, 20, 20, 255))
    x = 0
    for k in kaesten:
        aus.paste(k, (x, 0)); x += k.width + 2
    return aus


def zuschnitt(bilder):
    """Alle Bilder auf den gemeinsamen Inhalt zuschneiden (gleicher Ausschnitt, damit Sprünge sichtbar bleiben)."""
    kk = [im.getbbox() for im in bilder if im.getbbox()]
    if not kk:
        return bilder
    k = (max(0, min(a[0] for a in kk) - 3), max(0, min(a[1] for a in kk) - 3),
         min(bilder[0].width, max(a[2] for a in kk) + 3), min(bilder[0].height, max(a[3] for a in kk) + 3))
    return [im.crop(k) for im in bilder]


def raumaufnahme(checkout, ziel_roh, abschnitt, raum, auftraege):
    shutil.copy(os.path.join(HIER, "_r6_animraum.gd"), os.path.join(checkout, "game/tests/_r6_animraum.gd"))
    masse = {}
    for i in range(0, len(auftraege), 8):
        teil = auftraege[i:i + 8]
        try:
            # eigene Prozessgruppe, damit bei Zeitüberschreitung auch Godot unter xvfb-run endet
            pr = subprocess.Popen(["xvfb-run", "-a", GODOT, "--path", os.path.join(checkout, "game"), "--audio-driver", "Dummy",
                                   "--resolution", "640x360", "-s", "res://tests/_r6_animraum.gd", "--", ziel_roh, abschnitt, raum] + teil,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)
            try:
                aus, _ = pr.communicate(timeout=420)
            except subprocess.TimeoutExpired:
                os.killpg(pr.pid, 9)
                aus, _ = pr.communicate()
                aus = (aus or "") + "\nFEHLER Zeitüberschreitung bei " + " ".join(teil)
        except OSError as e:
            aus = f"FEHLER {e}"
        for z in aus.splitlines():
            if z.startswith("MASS "):
                t = z.split()
                masse[t[1]] = dict(x.split("=", 1) for x in t[2:])
            elif z.startswith(("FEHLT", "FEHLER", "SCRIPT ERROR")):
                masse.setdefault("_fehler", []).append(z)
    return masse


def main():
    a = sys.argv[1:]
    nr, checkout, ziel = a[0], a[1], a[2]
    nur = set(a[a.index("--nur") + 1].split(",")) if "--nur" in a else None
    ohne_raum = "--ohne-raum" in a
    ref = f"pr/{nr}"
    os.makedirs(ziel, exist_ok=True)
    karte = figuren_karte()
    if nr.startswith("main:"):
        # Bestand eines Abschnitts auf main: alle Blätter seiner Figuren, alle Animationen (ohne die in --ohne DATEI genannten "blatt/anim")
        abschnitt = nr.split(":", 1)[1]
        ref = av.MAIN
        ohne = set(open(a[a.index("--ohne") + 1]).read().split()) if "--ohne" in a else set()
        welt = json.load(open(os.path.join(av.REPO, f"game/daten/welten/{abschnitt}.json")))
        aend = {}
        for f in welt["figuren"]:
            r = f.get("raum")
            r = [r] if isinstance(r, str) else (r or [])
            if not r or not f.get("kuerzel"):
                continue
            karte[f["id"]] = [(abschnitt, f["kuerzel"], r)]
            for pf in sorted(glob.glob(os.path.join(av.REPO, f"game/daten/figuren/{f['id']}.json")) + glob.glob(os.path.join(av.REPO, f"game/daten/figuren/{f['id']}_*.json"))):
                blatt = os.path.basename(pf)[:-5]
                if figur_zu_blatt(blatt, karte) != f["id"]:
                    continue
                aend[blatt] = [("BESTAND", n, "") for n in json.load(open(pf))["animationen"] if f"{blatt}/{n}" not in ohne]
    else:
        aend = av.geaendert_liste(ref)  # {blatt: [(art, anim, text)]}
    plan = {}
    zeilen = []
    for blatt in sorted(aend):
        if nur and blatt not in nur:
            continue
        fid = figur_zu_blatt(blatt, karte)
        for art, anim, _text in aend[blatt]:
            if art == "ZELLE":
                continue
            if art == "ENTFERNT":
                zeilen.append((blatt, anim, None, None, "entfernt", [], None))
                continue
            rufe = aufrufe(checkout, anim)
            ort = None
            if fid:
                kandidaten = karte[fid]
                ort = kandidaten[0]
                for k in kandidaten if len(kandidaten) > 1 else []:
                    if any(SKRIPT.get(k[0], "?") + ".gd" in z for z in rufe):
                        ort = k
                        break
            zeilen.append((blatt, anim, None if art == "BESTAND" else messen(av.MAIN, blatt, anim), messen(ref, blatt, anim), art, rufe, ort))
            if ort and not ohne_raum:
                spiel = "gang" if GANG.match(anim) else ("halten" if RUHE.match(anim) else "geste")
                auftrag = f"{ort[1]}:{anim}:art={spiel}:name={blatt}" + (f":var={blatt}" if blatt != fid else "")
                plan.setdefault((ort[0], ort[2][0]), []).append(auftrag)
    masse = {}
    roh = os.path.join(ziel, "_roh")
    for (ab, raum), auftraege in plan.items():
        print("Raumaufnahme", ab, raum, len(auftraege), flush=True)
        masse.update(raumaufnahme(checkout, roh, ab, raum, auftraege))
    with open(os.path.join(ziel, "messwerte.md"), "w") as f:
        f.write(f"# PR {nr} ({subprocess.run(['git', '-C', av.REPO, 'rev-parse', '--short=8', ref], capture_output=True, text=True).stdout.strip()}): Messwerte je Animation\n\n")
        f.write("Fuß = unterste Zeile mit Inhalt in der Zelle (kleinster–größter Wert über die Bilder), Höhe = sichtbare Höhe; „zu Ruhe“ = Bildpunkte, "
                "deren Deckung sich zwischen erstem (letztem) Bild und dem Stand-Bild unterscheidet; Mitte-Sprung = größter Versatz der "
                "waagerechten Mitte zwischen zwei Bildern; neue Farben = Farben, die im Stand nicht vorkommen. Raum: Position, Skala und Bildschirmmaß aus Godot.\n\n")
        for blatt, anim, m0, m1, art, rufe, ort in zeilen:
            f.write(f"## {blatt} / {anim} ({art})\n")
            if m1 is None:
                f.write("- im PR entfernt\n\n")
                continue
            for name, m in (("main", m0), ("PR" if art != "BESTAND" else "main", m1)):
                if m is None:
                    if art != "BESTAND":
                        f.write(f"- {name}: nicht vorhanden\n")
                    continue
                f.write(f"- {name}: {m['bilder']} Bilder aus {m['zellen']} Zellen, {m['ms']} ms, {m['dauer']} s{', Schleife' if m['schleife'] else ''}; Zelle {m['zelle'][0]}×{m['zelle'][1]}; "
                        f"Fuß {m['fuss']} (Stand {m['ruhe_fuss']}); Höhe {m['hoehe']} (Stand {m['ruhe_hoehe']}); Anfang zu Ruhe {m['anfang_zu_ruhe']} px, Ende zu Ruhe {m['ende_zu_ruhe']} px; "
                        f"Mitte-Sprung {m['mitte_sprung']} px; halbtransparent {m['halbtransparent']} px; neue Farben {m['neue_farben']}; leere Bilder {m['leer' + 'e_bilder']}\n")
            f.write(f"- Aufrufe im Code ({len(rufe)}): {', '.join(rufe[:8]) if rufe else 'KEINE gefunden'}{' …' if len(rufe) > 8 else ''}\n")
            mm = masse.get(f"{blatt}__{anim}")
            if mm:
                f.write(f"- Raum {ort[0]}/{mm['raum']}: Position {mm['pos']}, Skala {mm['skala']}, Zelle im Bild {mm['zelle_im_bild']} px; Max daneben Skala {mm['max_skala']}\n")
            elif ort and not ohne_raum:
                f.write(f"- Raum {ort[0]}/{ort[2][0]}: KEINE Aufnahme (siehe Fehler unten)\n")
            else:
                f.write("- Raum: keine Zuordnung\n")
            f.write("\n")
        if masse.get("_fehler"):
            f.write("## Fehler bei der Raumaufnahme\n" + "\n".join("- " + z for z in masse["_fehler"]) + "\n")
    for blatt, anim, m0, m1, art, rufe, ort in zeilen:
        if m1 is None:
            continue
        b0, _, _ = av.bilder(av.MAIN, blatt, anim) if art != "BESTAND" else ([], 0, None)
        b1, _, _ = av.bilder(ref, blatt, anim)
        z0 = zuschnitt(auswahl(b0, 16)) if b0 else []
        z1 = zuschnitt(auswahl(b1, 16))
        hoechst = max([im.height for im in z0 + z1] or [60])
        sk = 2 if hoechst <= 130 and sum(im.width for im in z1) * 2 < 2400 else 1
        r0, r1 = reihe(z0, sk), reihe(z1, sk)
        teile = [("main", r0), ("PR", r1)] if art != "BESTAND" else [("main", r1)]
        ordner = os.path.join(roh, f"{blatt}__{anim}")
        mm = masse.get(f"{blatt}__{anim}")
        dateien = sorted(glob.glob(os.path.join(ordner, "b_*.png")))
        if mm and dateien:
            sx, sy = [int(float(v)) for v in mm["schirm"].split(",")]
            zw, zh = [int(float(v)) for v in mm["zelle_im_bild"].split("x")]
            links = sx - zw // 2 - (130 if GANG.match(anim) else 12)
            k = (max(0, links), max(0, sy - zh - 10), min(640, sx + zw // 2 + 12), min(360, sy + 14))
            if k[2] - k[0] > 20 and k[3] - k[1] > 20:
                aus = [Image.open(d).convert("RGBA").crop(k) for d in auswahl(dateien[6:-4] or dateien, 12)]
                teile.append(("Raum", reihe(aus, 2 if (k[3] - k[1]) <= 130 and (k[2] - k[0]) * 24 < 2400 else 1)))
            ganz = Image.open(dateien[len(dateien) // 2]).convert("RGBA")
            teile.append(("Raum ganz", ganz))
        w = max(t[1].width for t in teile) + 70
        h = sum(t[1].height + 6 for t in teile) + 16
        blattbild = Image.new("RGBA", (w, h), (20, 20, 20, 255))
        d = ImageDraw.Draw(blattbild)
        d.text((4, 2), f"PR {nr}  {blatt} / {anim}", fill=(255, 255, 255, 255))
        y = 16
        for name, im in teile:
            d.text((4, y + 2), name, fill=(255, 220, 120, 255))
            blattbild.paste(im, (66, y)); y += im.height + 6
        blattbild.convert("RGB").save(os.path.join(ziel, f"{blatt}__{anim}.png"))
    shutil.rmtree(roh, ignore_errors=True)
    print("FERTIG", ziel, len(zeilen), "Animationen")


if __name__ == "__main__":
    main()
