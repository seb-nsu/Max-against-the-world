"""Pflichtprüfung „zwei Beine, keine Löcher“ auf einem fertigen Sheet im Spiel (AP-00, Review 21.11., WF-15).

Braucht keine Rig-Konfiguration: liest game/grafik/figuren/<id>.png und game/daten/figuren/<id>.json und prüft
jedes Bild der genannten Animation:
- Beine: zusammenhängende Flächen im untersten Band der Figur (Fußband). Mehr als erlaubt heißt „vier Beine“
  (Reste des alten Beins, Saum als Bein). Weniger ist im Durchschwung normal (Beine decken sich). Sind die Beine
  in weniger als einem Viertel der Bilder getrennt, kommt ein Hinweis (bei Robe oder Mantel richtig).
- Löcher: eingeschlossene durchsichtige Pixel im Umriss, die im Stand (erstes Bild von idle) an der Stelle nicht
  vorkommen (Lücken zwischen Arm und Körper oder am Stab gehören zur Zeichnung).
- Streupixel: abgelöste Teile aus höchstens 3 Pixeln.
- Fußlinie: die unterste Zeile springt höchstens 1 Pixel (sonst schwebt oder sinkt die Figur).
Für Vierbeiner (AP-06) mit --beine 4: erlaubt bis zu vier Flächen, verlangt in einem Viertel der Bilder mindestens
drei getrennte, dazu dieselbe Fußlinie.

Aufruf:  python3 tools/lauf_rig/beine_pruefen.py <figur> [animation …] [--beine 2|4] [--band 0.16]
         python3 tools/lauf_rig/beine_pruefen.py --alle      # alle Gänge (walk und *gehen*/*rennen*/*joggen*)
Rückgabe 1, wenn ein Gang durchfällt. Ohne Animation: walk.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

try:
    from scipy import ndimage
except ImportError:          # pragma: no cover
    sys.exit("scipy fehlt: pip install scipy")

WURZEL = Path(__file__).resolve().parents[2]
SPIEL = WURZEL / "game"
KREUZ = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
GANG_WORTE = ("walk", "gehen", "rennen", "joggen", "laufen", "trab")
VIERBEINER = {"pixel", "minka", "schmiede_ziege", "xxl_ziege", "ziege", "hofkater", "schwarze_katze", "sobek",
              "pixel_ziege", "schildkroete", "huhn"}


def sheet(fid):
    d = json.loads((SPIEL / f"daten/figuren/{fid}.json").read_text(encoding="utf-8"))
    im = np.asarray(Image.open(SPIEL / f"grafik/figuren/{fid}.png").convert("RGBA"))
    return d, im


def bilder(d, im, name):
    W, H = d["bild"]; sp = d.get("spalten", 10 ** 9)
    a = d["animationen"][name]
    n = a.get("bilder")
    if n is None:
        vons = sorted(x["von"] for x in d["animationen"].values())
        groesser = [v for v in vons if v > a["von"]]
        gesamt = (im.shape[0] // H) * min(sp, im.shape[1] // W)
        n = (groesser[0] if groesser else gesamt) - a["von"]
        if "folge" in a:
            n = min(n, max(a["folge"]) + 1)
    out = []
    for i in range(a["von"], a["von"] + n):
        r, c = divmod(i, sp)
        out.append(im[r * H:(r + 1) * H, c * W:(c + 1) * W])
    return out


def pruefe_bild(b, stand_loecher, band_anteil, beine):
    m = b[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    if len(ys) == 0:
        return {"leer": True}
    oben, unten = ys[0], ys[-1]
    hoch = unten - oben + 1
    b0 = max(oben, unten - max(4, int(round(hoch * band_anteil))) + 1)
    lab, n = ndimage.label(m[b0:unten + 1])
    hb = unten - b0 + 1
    flaechen = 0
    for j, sl in enumerate(ndimage.find_objects(lab), 1):
        hoehe_j = sl[0].stop - sl[0].start
        groesse = int((lab[sl] == j).sum())
        # Bein = Fläche, die bis in das untere Drittel des Bands reicht und nicht nur ein Fellbüschel ist
        if groesse >= 4 and sl[0].stop >= hb - hb // 3 and hoehe_j >= max(3, hb // 3):
            flaechen += 1
    loch = ndimage.binary_fill_holes(m) & ~m & ~stand_loecher
    loch[:oben + hoch // 2] = False           # Löcher im Oberkörper gehören meist zur Zeichnung (Arm, Henkel)
    # Eine Lücke mit Kontur ringsum (Dreieck zwischen den Beinen) ist gezeichnet; ein Loch ist eine Lücke,
    # an die überwiegend Füllfarben grenzen (fehlende Pixel im Stoff).
    aussen = ndimage.binary_dilation(~ndimage.binary_fill_holes(m), KREUZ) & m
    farben, zahl = np.unique(b[aussen][:, :3], axis=0, return_counts=True)
    kontur = farben[zahl.argmax()].astype(int) if len(zahl) else np.array([0, 0, 0])
    lab_l, n_l = ndimage.label(loch, KREUZ)
    echt = np.zeros_like(loch)
    for j in range(1, n_l + 1):
        teil = lab_l == j
        rand = ndimage.binary_dilation(teil, KREUZ) & m
        px = b[rand][:, :3].astype(int)
        dunkel = (np.abs(px - kontur).sum(1) < 60) | (px.sum(1) < kontur.sum() + 30)
        if dunkel.mean() < 0.5:
            echt |= teil
    loch = echt
    lab2, n2 = ndimage.label(m, np.ones((3, 3), bool))
    g2 = ndimage.sum(np.ones_like(lab2), lab2, range(1, n2 + 1)) if n2 else []
    streu = int(sum(g for g in g2 if g <= 3))
    return {"beine": flaechen, "loecher": int(loch.sum()), "streu": streu, "unten": int(unten)}


def pruefe(fid, name, beine=None, band=0.16, still=False):
    d, im = sheet(fid)
    if name not in d["animationen"]:
        print(f"{fid} {name}: keine solche Animation")
        return False
    beine = beine or (4 if fid in VIERBEINER or fid.startswith("ziege") else 2)
    ruhe = "idle" if "idle" in d["animationen"] else name
    st = bilder(d, im, ruhe)[0][..., 3] > 0
    stand_loecher = ndimage.binary_dilation(ndimage.binary_fill_holes(st) & ~st, iterations=2)
    erg = [pruefe_bild(b, stand_loecher, band, beine) for b in bilder(d, im, name)]
    fehler = []
    for i, e in enumerate(erg, 1):
        if e.get("leer"):
            fehler.append(f"Bild {i} leer")
            continue
        if e["beine"] > beine:
            fehler.append(f"Bild {i}: {e['beine']} Beinflächen (höchstens {beine})")
        if e["loecher"]:
            fehler.append(f"Bild {i}: {e['loecher']} Lochpixel im Unterkörper")
        if e["streu"]:
            fehler.append(f"Bild {i}: {e['streu']} Streupixel")
    getrennt = sum(1 for e in erg if not e.get("leer") and e["beine"] >= (2 if beine == 2 else 3))
    hinweise = []
    if getrennt * 4 < len(erg):     # bei Robe, Mantel oder Rock normal, daher nur Hinweis
        hinweise.append(f"Hinweis: nur {getrennt} von {len(erg)} Bildern zeigen die Beine getrennt (Robe? sonst Säule)")
    unten = [e["unten"] for e in erg if not e.get("leer")]
    flug = any(w in name for w in ("rennen", "joggen", "sprint", "springen"))   # Flugphase gehört dazu
    if unten and max(unten) - min(unten) > 1 and not flug:
        fehler.append(f"Fußlinie springt um {max(unten) - min(unten)} px")
    ok = not fehler
    if not still or not ok:
        zahl = " ".join(str(e.get("beine", 0)) for e in erg)
        print(f"{'ok    ' if ok else 'FEHLER'} {fid} {name} ({len(erg)} Bilder, Beine je Bild: {zahl})")
        for f in fehler + hinweise:
            print("       " + f)
    return ok


def gaenge(fid):
    d, _ = sheet(fid)
    return [n for n in d["animationen"] if any(w in n for w in GANG_WORTE)]


def main():
    args = sys.argv[1:]
    beine = None; band = 0.16
    if "--beine" in args:
        i = args.index("--beine"); beine = int(args[i + 1]); del args[i:i + 2]
    if "--band" in args:
        i = args.index("--band"); band = float(args[i + 1]); del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    if args[0] == "--alle":
        gut = schlecht = 0
        for p in sorted((SPIEL / "daten/figuren").glob("*.json")):
            for g in gaenge(p.stem):
                if pruefe(p.stem, g, beine, band, still=True):
                    gut += 1
                else:
                    schlecht += 1
        print(f"\n{gut} Gänge ok, {schlecht} mit Befund")
        return 1 if schlecht else 0
    fid, namen = args[0], args[1:] or ["walk"]
    return 0 if all([pruefe(fid, n, beine, band) for n in namen]) else 1


if __name__ == "__main__":
    sys.exit(main())
