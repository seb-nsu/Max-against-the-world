#!/usr/bin/env python3
"""Reden mit dem Mund statt mit Ganzkörper-Posen (AP-02, Review 21.11.: R5-AN-11, R5-AN-12, R5-AN-13).

ZURÜCKGENOMMEN (Sebastian 2.12.): Nicht mehr für Sheets laufen lassen. Neuer Weg: tools/mund_hand.py (Mundstufen
von Hand). laden(), speichern(), bilder() und verschiebung() nutzen andere Werkzeuge weiter.

In Welt 1 und 2 redeten viele Menschen über den Wechsel ganzer Posen (`talk`), die Mund-Schleife lag
ungenutzt als `talk_alt` im Sheet. Dieses Werkzeug baut je Figur ein neues `talk` aus dem Ruhebild:

- Bild 0 ist das erste Bild von `idle` (kein Sprung beim Einsetzen des Redens).
- Die Mundbilder kommen aus `talk_alt`: nur die Stelle, an der sich die `talk_alt`-Bilder voneinander
  unterscheiden (Mund, Kinn, Bart), wird auf das Ruhebild übertragen, an der Stelle, an der sie dort am
  besten passt. Der Rest der Figur bleibt still, auch das Fass des Philosophen (R5-AN-12).
- Das alte Posen-Reden bleibt als `reden_pose` im Sheet und lässt sich je Zeile als Redegeste nutzen
  (`Spiel.rede_geste` / Gesten-Tabellen). `talk_alt` bleibt als Quelle, damit das Werkzeug wiederholbar ist.

Nach einem neuen Lauf von tools/gesten_einbau.py für eine dieser Figuren dieses Werkzeug erneut laufen lassen.

Aufruf:  python3 tools/reden_mund.py [figur …]       (ohne Angabe: alle aus FIGUREN)
         python3 tools/reden_mund.py --bogen ziel.png  Kontaktbogen vorher/nachher
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
GRENZE = 16384

# Figuren mit Posen-Reden und Mund-Schleife in talk_alt (Liste aus belege/an-a/reden.csv, Review 21.11.)
FIGUREN = ["aegypter", "alwin", "archimedes", "beamter_1", "beamter_2", "brian", "cicero", "faecherwedler",
           "faehrmann", "goblin_1", "goblin_2", "hermes", "hieron", "humbert", "leonidas", "maklerin", "moderwort",
           "nebet", "philosoph", "ramses", "rotkaeppchen", "schmied", "schreiber", "smaugi", "steinmetz",
           "strassenmusiker", "tiro", "tourist", "touristin", "waldemar", "zeldina", "zeremonienmeister"]
# bewusst ohne Mund-Umbau: Opa (Reden mit Händen läuft rund, 9 Bilder), Toadi (talk_alt ohne Mund),
# Stabmacher (talk bewegt nur Arme), Hofkater und Sobek (Tiere, Pose ist das Reden)

# Bei diesen Figuren ist talk_alt Bild für Bild neu gezeichnet (Fass, Schultern, Bauch wackeln, Smaugi hat eine
# Naht im zweiten Bild). Dort zählt nur das Mundfeld (x0, y0, x1, y1 in Zellkoordinaten von talk_alt).
MUND_FELD = {"philosoph": (100, 32, 128, 56), "smaugi": (200, 66, 228, 88), "archimedes": (78, 38, 100, 60),
             "waldemar": (130, 24, 165, 46), "faecherwedler": (170, 78, 192, 96)}


def laden(fid):
    d = json.loads((SPIEL / f"daten/figuren/{fid}.json").read_text(encoding="utf-8"))
    im = np.asarray(Image.open(SPIEL / f"grafik/figuren/{fid}.png").convert("RGBA"))
    W, H = d["bild"]; sp = int(d.get("spalten", 10 ** 9))
    n = max(int(a["von"]) + int(a["bilder"]) for a in d["animationen"].values())
    zellen = []
    for i in range(n):
        r, c = divmod(i, sp)
        zellen.append(im[r * H:(r + 1) * H, c * W:(c + 1) * W].copy())
    return d, zellen


def speichern(fid, d, zellen):
    W, H = d["bild"]
    sp = len(zellen) if W * len(zellen) <= GRENZE else GRENZE // W
    reihen = -(-len(zellen) // sp)
    blatt = np.zeros((reihen * H, min(sp, len(zellen)) * W, 4), np.uint8)
    for i, z in enumerate(zellen):
        r, c = divmod(i, sp)
        blatt[r * H:(r + 1) * H, c * W:(c + 1) * W] = z
    Image.fromarray(blatt, "RGBA").save(SPIEL / f"grafik/figuren/{fid}.png", optimize=True)
    if reihen > 1:
        d["spalten"] = sp
    else:
        d.pop("spalten", None)
    aus = {"bild": d["bild"], "animationen": d["animationen"]}
    if "spalten" in d:
        aus["spalten"] = d["spalten"]
    for k, v in d.items():
        if k not in aus:
            aus[k] = v
    (SPIEL / f"daten/figuren/{fid}.json").write_text(json.dumps(aus, indent=1, ensure_ascii=False) + "\n",
                                                     encoding="utf-8")


def bilder(d, zellen, name):
    a = d["animationen"][name]
    return [zellen[int(a["von"]) + j] for j in range(int(a["bilder"]))]


def verschiebung(ruhe, b, y0, y1, x0, x1, weit=12):
    """Beste Verschiebung (dx, dy), mit der der Ausschnitt [y0:y1, x0:x1] von b auf das Ruhebild passt."""
    best = (1e9, 0, 0)
    for dy in range(-weit, weit + 1):
        for dx in range(-weit, weit + 1):
            a = ruhe[max(0, y0 + dy):y1 + dy, max(0, x0 + dx):x1 + dx]
            q = b[y0 + max(0, -(y0 + dy)):y0 + max(0, -(y0 + dy)) + a.shape[0],
                  x0 + max(0, -(x0 + dx)):x0 + max(0, -(x0 + dx)) + a.shape[1]]
            if a.shape != q.shape or a.size == 0:
                continue
            f = np.abs(a.astype(int) - q.astype(int)).sum() / a.size
            if f < best[0]:
                best = (f, dx, dy)
    return best


def mund_bilder(ruhe, alt, feld=None):
    """Mundstelle der talk_alt-Bilder (wo sie sich untereinander unterscheiden) auf das Ruhebild setzen.
    Sonst gilt die Verschiebung von talk_alt[0] für alle Bilder (ein Nicken im Mundbereich bleibt erhalten);
    mit Mundfeld wird jedes Bild für sich ausgerichtet (neu gezeichnete Bilder sitzen nicht gleich)."""
    diff = np.zeros(ruhe.shape[:2], bool)
    for b in alt[1:]:
        diff |= (b != alt[0]).any(2)
    if feld:
        fx0, fy0, fx1, fy1 = feld
        box = np.zeros_like(diff); box[fy0:fy1, fx0:fx1] = True
        diff &= box
    if not diff.any():
        return None, "talk_alt ohne Bewegung"
    lab, n = ndimage.label(ndimage.binary_dilation(diff, iterations=2))
    groesse = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    mund = lab == (int(np.argmax(groesse)) + 1)           # größte zusammenhängende Stelle = Mund
    mund = ndimage.binary_dilation(mund, iterations=1)
    if feld:
        mund &= box
    ys, xs = np.nonzero(mund)
    y0, y1, x0, x1 = max(0, ys.min() - 8), ys.max() + 9, max(0, xs.min() - 8), xs.max() + 9
    neu = [ruhe.copy()]
    reste, wege = [], []
    gemeinsam = None if feld else verschiebung(ruhe, alt[0], y0, y1, x0, x1)
    for b in alt[1:]:
        f, dx, dy = gemeinsam or verschiebung(ruhe, b, y0, y1, x0, x1)
        zy, zx = ys + dy, xs + dx
        ok = (zy >= 0) & (zy < ruhe.shape[0]) & (zx >= 0) & (zx < ruhe.shape[1])
        n_ = ruhe.copy()
        n_[zy[ok], zx[ok]] = b[ys[ok], xs[ok]]
        neu.append(n_)
        reste.append(f); wege.append((dx, dy))
    return neu, (f"Mund {xs.min()}–{xs.max()} × {ys.min()}–{ys.max()}, verschoben {sorted(set(wege))}, "
                 f"Rest {max(reste):.1f}")


def umbauen(fid):
    d, zellen = laden(fid)
    A = d["animationen"]
    if "talk_alt" not in A:
        return f"{fid}: kein talk_alt"
    ruhe = bilder(d, zellen, "idle")[0]
    neu, info = mund_bilder(ruhe, bilder(d, zellen, "talk_alt"), MUND_FELD.get(fid))
    if neu is None:
        return f"{fid}: {info}"
    ta = A["talk_alt"]
    folge = list(ta.get("folge", range(int(ta["bilder"]))))
    if "reden_pose" not in A:                  # erster Lauf: altes Posen-Reden behalten
        A["reden_pose"] = A["talk"]
        A["talk"] = {"von": len(zellen), "bilder": len(neu), "ms": int(ta.get("ms", 150)), "schleife": True}
        zellen += neu
    else:                                      # weitere Läufe: die Zellen von talk neu schreiben
        von = int(A["talk"]["von"])
        for j, b in enumerate(neu):
            zellen[von + j] = b
    if folge != list(range(len(neu))):
        A["talk"]["folge"] = folge
    speichern(fid, d, zellen)
    return f"{fid}: {info}"


def bogen(ziel):
    reihen = []
    for fid in FIGUREN:
        d, zellen = laden(fid)
        A = d["animationen"]
        r = [bilder(d, zellen, "idle")[0]] + bilder(d, zellen, "talk")[:4]
        if "reden_pose" in A:
            r += bilder(d, zellen, "reden_pose")[:3]
        h = r[0].shape[0]; s = 120 / h
        t = Image.new("RGB", (r[0].shape[1] * len(r), h), (92, 74, 66))
        for i, b in enumerate(r):
            t.paste(Image.fromarray(b), (i * b.shape[1], 0), Image.fromarray(b))
        reihen.append(t.resize((max(1, int(t.width * s)), 120), Image.NEAREST))
    W = max(t.width for t in reihen)
    out = Image.new("RGB", (W * 2, 120 * ((len(reihen) + 1) // 2)), (255, 255, 255))
    for i, t in enumerate(reihen):
        out.paste(t, ((i % 2) * W, (i // 2) * 120))
    out.save(ziel)


def main():
    if "--bogen" in sys.argv:
        bogen(sys.argv[sys.argv.index("--bogen") + 1])
        return 0
    for fid in sys.argv[1:] or FIGUREN:
        print(umbauen(fid))
    return 0


if __name__ == "__main__":
    sys.exit(main())
