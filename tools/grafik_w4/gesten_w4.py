"""Welt-4-Gesten: Folgen aus den umgerechneten Posen- und Halbposen-Bögen bauen und in die Spielblätter packen.

Ablauf (Regeln 1 bis 15 in docs/grafik/welt-4.md):
1. Bögen freistellen und mit tools/grafik_w4/bew_w4.py --probe umrechnen (alle Aufrufe: bash tools/grafik_w4/posen_quellen.txt).
   Das legt je Bogen einen Streifen <arbeit>/<figur>/bewegungen/<figur>_<quelle>.png an (R plus alle Posen).
2. Dieses Skript setzt nach tools/grafik_w4/gesten_folgen.txt jede Geste aus Stand, Halbposen und Posen zusammen
   (fußgenau, wie tools/grafik_w3/folgen_aus_quellen.py) und baut sie mit den Funktionen aus
   tools/grafik_w3/figuren_einbau.py in game/grafik/figuren/<id>.png und game/daten/figuren/<id>.json ein.
   Gleiche Bilder stehen nur einmal im Blatt, die Reihenfolge in „folge“; gehaltene Posen werden auf etwa 0,6 s
   gekürzt (halten_kuerzen).
Vorher muss das Grundblatt aus tools/grafik_w4/reden_ruhe.py im Spiel stehen (idle und talk); dieses Skript
ersetzt nur die Gesten, die es selbst baut.

Aufruf: python3 tools/grafik_w4/gesten_w4.py <arbeitsordner> [figur … | figur:geste …]
(figur:geste baut nur diese Geste; die übrigen Gesten im Blatt bleiben, ihre Streifen müssen nicht vorliegen.)
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WURZEL / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

SPEZ = Path(os.environ.get("GESTEN_SPEZ") or Path(__file__).with_name("gesten_folgen.txt"))   # Finale: tools/grafik_finale/gesten_folgen.txt
# Gesten, die nicht im Stand beginnen (sitzend, Schleifen am Hebel): Sie werden mit einem vorangestellten Stand
# gebaut, damit sie fußgenau zum Stand liegen (die Lage sucht figuren_einbau über den Stand), danach fällt dieses
# erste Bild aus der Abspielfolge; das erste Bild wird nicht gegen den Stand geprüft.
NICHT_AUS_DEM_STAND = {("fabrikarbeiter", "hebel"), ("zappmann", "starren"), ("zappmann", "halb_aufstehen"),
                       ("zappmann", "gesicht_haende"), ("zappmann", "fernbedienung"), ("zappmann", "aufstehen"),
                       ("zappmann", "sitzen"), ("zombie", "aufstehen"), ("gepard", "hinlegen"),
                       ("flimmer", "ploppen"),   # beginnt als Fleck im Rauschen (W4-B02)
                       ("max", "gezogen"), ("pixel", "gezogen"),   # Finale: Sog, beginnt schon schräg
                       ("pixel", "auf_schrank"),   # Finale: liegt auf dem Schrank (PF-F15)
                       ("max", "landung"), ("max", "aufrappeln"), ("pixel", "handtuch_schlafen"),
                       ("max", "pfuetze"), ("max", "pfuetze_sprung"),
                       ("max", "sneaker")}   # Welt 2: sitzt nach der Landung (W2-P64)
# Blätter, die nicht aus reden_ruhe.py kommen. Achtung: kaesemann.py baut max_kaesemann aus max.png neu; danach
# gesten_w4.py <arbeit> max_kaesemann wieder laufen lassen, sonst fehlen heldenpose, voran und maske_ab.
OHNE_QUELLE = {"pixel"}
GRUNDBLATT = {"max_kaesemann": "tools/grafik_w4/kaesemann.py"}
# Gesten, deren Zielpose gehalten wird (Ruhe-Schleifen, Erstarren): nicht auf 0,6 s kürzen
fe.HALTEN_AUSNAHMEN |= {"laecheln_einfrieren", "schaetzen", "kaugummi", "puppenspiel", "buntstift", "lesen",
                        "gesicht_haende", "starren", "amboss", "ausrutschen", "sitzen", "erstarren",
                        "sprung_krone", "ins_grab", "auf_schrank", "landung", "handtuch_schlafen", "pfuetze", "pfuetze_sprung"}


def zuschnitt(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return b[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def anker(c, art):
    h = c.shape[0]
    al = c[..., 3] > 0
    if art == "fuss":
        zone = al[int(h * 0.85):]
    elif art == "rumpf":
        zone = al[int(h * 0.25):int(h * 0.55)]
    else:
        zone = al[:int(h * 0.15)]
    xs = np.nonzero(zone)[1]
    return xs.mean() if len(xs) else c.shape[1] / 2


def folge_bauen(arbeit, ziel, zeile):
    fid, bew, ms, schl, art, quellen, folge = zeile.split("|")[:7]
    teile = {}
    for q in quellen.split(","):
        pre, name = q.split("=")
        stamm = arbeit / fid / "bewegungen" / f"{fid}_{name}"
        m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
        w, _ = m["bild"]
        a = np.asarray(Image.open(str(stamm) + ".png").convert("RGBA"))
        k = 0
        for i, key in enumerate(m["folge"]):
            if key == "R":
                teile.setdefault("R", zuschnitt(a[:, i * w:(i + 1) * w]))
            else:
                k += 1
                teile[f"{pre}{k}"] = zuschnitt(a[:, i * w:(i + 1) * w])
    if (fid, bew) in NICHT_AUS_DEM_STAND:
        folge = "R," + folge
    folge_l = []
    for t in folge.split(","):
        k, n = (t.strip().split("*") + ["1"])[:2]
        folge_l += [k] * int(n)
    # P3^12: Pose P3 um 12 Pixel angehoben (Sprung), sonst stehen alle Bilder auf der Fußlinie
    hub = {k: int(k.split("^")[1]) if "^" in k else 0 for k in folge_l}
    benutzt = {k: teile[k.split("^")[0]] for k in dict.fromkeys(folge_l)}
    ax = {k: anker(c, art) for k, c in benutzt.items()}
    links = max(ax.values())
    rechts = max(c.shape[1] - ax[k] for k, c in benutzt.items())
    W = int(np.ceil(links + rechts)) + 8
    H = max(c.shape[0] + hub[k] for k, c in benutzt.items()) + 4
    fertig = {}
    for k, c in benutzt.items():
        f = np.zeros((H, W, 4), np.uint8)
        x = int(round(4 + links - ax[k]))
        y = 2 if art == "oben" else H - 2 - c.shape[0] - hub[k]
        f[y:y + c.shape[0], x:x + c.shape[1]] = c
        fertig[k] = f
    ziel.mkdir(parents=True, exist_ok=True)
    png = ziel / f"{fid}_{bew}.png"
    Image.fromarray(np.concatenate([fertig[k] for k in folge_l], 1)).save(png)
    js = png.with_suffix(".json")
    js.write_text(json.dumps({"bilder": len(folge_l), "ms": int(ms), "schleife": schl == "S", "bild": [W, H],
                              "folge": folge_l}, ensure_ascii=False, indent=1), encoding="utf-8")
    return fid, bew, js


def main():
    arbeit = Path(sys.argv[1])
    nur = set(sys.argv[2:])
    ziel = arbeit / "gesten"
    gruppen = {}
    for zeile in SPEZ.read_text(encoding="utf-8").splitlines():
        if not zeile.strip() or zeile.startswith("#"):
            continue
        fig_bew = zeile.split("|")[:2]
        if nur and fig_bew[0] not in nur and ":".join(fig_bew) not in nur:
            continue
        fid, bew, js = folge_bauen(arbeit, ziel, zeile)
        gruppen.setdefault(fid, []).append((bew, js))
    pruefen = fe.erstes_bild_pruefen

    def erstes_bild(fig, blatt, info, namen):
        pruefen(fig, blatt, info, {n for n in namen if (fig, n) not in NICHT_AUS_DEM_STAND})
    fe.erstes_bild_pruefen = erstes_bild
    bericht = []
    for fig, neue in sorted(gruppen.items()):
        W, H, anims = fe.bestehendes_blatt(fig)
        fe.zusammensetzen(fig, W, H, anims, neue, bericht)
        pfad = WURZEL / "game" / "daten" / "figuren" / f"{fig}.json"
        daten = json.loads(pfad.read_text(encoding="utf-8"))
        for name, _ in neue:
            if (fig, name) in NICHT_AUS_DEM_STAND:
                e = daten["animationen"][name]
                e["folge"] = (e.get("folge") or list(range(e["bilder"])))[1:]
        # Finale-Gesten kommen dazu, die Quelle des Blatts bleibt; Pixels Blatt stammt aus den früheren Welten
        # (kein reden_ruhe.py) und bekommt keine Quellangabe
        if not os.environ.get("GESTEN_SPEZ") and fig not in OHNE_QUELLE:
            grund = GRUNDBLATT.get(fig, "tools/grafik_w4/reden_ruhe.py")
            daten["quelle"] = (f"tools/grafik_w4/gesten_w4.py ({fig}) auf dem Blatt aus {grund}, "
                               "Folgen in tools/grafik_w4/gesten_folgen.txt")
        pfad.write_text(json.dumps(daten, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\n".join(bericht))


if __name__ == "__main__":
    main()
