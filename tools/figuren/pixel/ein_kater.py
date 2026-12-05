"""Pixel: ein Kater statt zwei (AP-01, Review 21.11.: R5-AN-01, R5-AN-52, R5-AN-03).

Pixel hatte zwei Zeichnungen: die Ruhe (`idle`) schräg von hinten im alten Stil, Reden und alle neueren
Gesten seitlich im neuen Stil (91,6 % der Fläche änderten sich bei jedem Satz). Dieses Skript baut das
Sheet aus dem Stand vor AP-01 (sheet_vor_ap01.png/.json, nicht von Hand ändern) neu:

- Eine Zeichnung: das Sitzbild im neuen Stil (erstes Bild des alten `talk`).
- `idle` daraus per Code: Atmen (Brust und Kopf sinken 1 px), Blinzeln, Ohrzucken; 6 Bilder mit Haltepunkten.
- `talk` daraus: nur der Mund (halb, offen) und ein Nicken um 1 px; erstes Bild = Ruhebild.
- `talk_stehen` (neu) aus dem ersten Bild von `stehen`: Mund im Stehen, damit Pixel nach dem Aufwachen
  nicht für jeden Satz in die Sitzhaltung springt (character_pixel.gd wählt es, wenn er steht).
- Gesten im neuen Stil (putzen, schwanz_zucken, fauchen, kabel, morse, tasse) werden auf das Ruhebild
  ausgerichtet (beste Verschiebung) und beginnen und enden mit ihm. Bilder, die noch das alte Ruhebild
  waren (ohrfeige, hebel, schieben …), zeigen jetzt das neue.
- Das alte Ruhebild und `talk_alt` (alter Stil) fallen weg.

Aufruf: python3 tools/figuren/pixel/ein_kater.py [--vorschau ordner]
Schreibt game/grafik/figuren/pixel.png und game/daten/figuren/pixel.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parents[2]
QUELLE_PNG, QUELLE_JSON = HIER / "sheet_vor_ap01.png", HIER / "sheet_vor_ap01.json"
ZIEL_PNG, ZIEL_JSON = WURZEL / "game/grafik/figuren/pixel.png", WURZEL / "game/daten/figuren/pixel.json"

UMRISS, FELL, INNEN = "262b44", "c0cbdc", "a22633"
NEUER_STIL = ["putzen", "schwanz_zucken", "fauchen", "kabel", "morse", "tasse"]
WEG = {"talk_alt"}


def farbe(h):
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)] + [255], np.uint8)


def lesen():
    d = json.loads(QUELLE_JSON.read_text(encoding="utf-8"))
    im = np.asarray(Image.open(QUELLE_PNG).convert("RGBA"))
    W, H = d["bild"]; sp = d.get("spalten", 10 ** 9)

    def zelle(i):
        r, c = divmod(i, sp)
        return im[r * H:(r + 1) * H, c * W:(c + 1) * W].copy()
    anim = {}
    for name, a in d["animationen"].items():
        anim[name] = {"bilder": [zelle(a["von"] + j) for j in range(a["bilder"])],
                      "ms": a["ms"], "schleife": a["schleife"],
                      "folge": list(a.get("folge", range(a["bilder"])))}
    return d, anim


def setze(b, punkte, f):
    b = b.copy()
    for x, y in punkte:
        b[y, x] = farbe(f) if f else 0
    return b


def verschieben(b, maske, dx, dy):
    """Pixel in maske um (dx, dy) versetzt über den Rest legen (Verschiebung nach unten: keine Lücke)."""
    rest = b.copy(); rest[maske] = 0
    teil = np.zeros_like(b); teil[maske] = b[maske]
    teil = np.roll(np.roll(teil, dy, 0), dx, 1)
    sichtbar = teil[..., 3] > 0
    rest[sichtbar] = teil[sichtbar]
    return rest


def maske_rechteck(b, x0, y0, x1, y1):
    m = np.zeros(b.shape[:2], bool); m[y0:y1, x0:x1] = True
    return m & (b[..., 3] > 0)


# ---------------------------------------------------------------- Sitzen (Zellkoordinaten 126 × 103)

def sitz_bilder(s):
    brust = maske_rechteck(s, 52, 30, 110, 84)          # Kopf und Brust; Hinterteil und Schweif bleiben
    kopf = maske_rechteck(s, 64, 30, 110, 66)
    ohr = maske_rechteck(s, 72, 40, 80, 49)               # linkes Ohr (rosa Innenseite)
    atem = verschieben(s, brust, 0, 1)
    auge = [(x, y) for x in range(83, 88) for y in range(55, 58)] + [(85, 59), (86, 59)]
    blinzeln = setze(setze(s, auge, FELL), [(x, 58) for x in range(83, 88)], UMRISS)
    ohr_zuck = verschieben(s, ohr, -1, 1)
    mund_halb = setze(s, [(90, 63)], INNEN)
    mund_offen = setze(setze(s, [(89, 63), (90, 63), (91, 63)], INNEN), [(89, 64), (90, 64), (91, 64)], UMRISS)
    nicken_offen = verschieben(mund_offen, kopf & (mund_offen[..., 3] > 0), 0, 1)
    idle = {"bilder": [s, atem, blinzeln, ohr_zuck], "ms": 160, "schleife": True,
            # ruhig atmen (ein, halten, aus), einmal blinzeln, später einmal das Ohr
            "folge": [0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 2, 0, 0, 1, 1, 1, 1, 0, 0, 0, 3, 3, 0, 0, 0]}
    talk = {"bilder": [s, mund_offen, mund_halb, nicken_offen], "ms": 130, "schleife": True,
            "folge": [0, 1, 2, 3, 2, 0]}
    return idle, talk


def steh_talk(st):
    kopf = maske_rechteck(st, 70, 40, 110, 68)
    halb = setze(st, [(92, 66)], INNEN)
    offen = setze(setze(st, [(91, 66), (92, 66), (93, 66)], INNEN), [(91, 67), (92, 67)], UMRISS)
    nicken = verschieben(offen, kopf & (offen[..., 3] > 0), 0, 1)
    return {"bilder": [st, offen, halb, nicken], "ms": 130, "schleife": True, "folge": [0, 1, 2, 3, 2, 0]}


def schieben(b, dx, dy):
    """Ohne Umlauf verschieben; meldet, wenn dabei deckende Pixel aus der Zelle fallen."""
    out = np.zeros_like(b)
    h, w = b.shape[:2]
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yq, xq = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = b[yq, xq]
    if (out[..., 3] > 0).sum() != (b[..., 3] > 0).sum():
        sys.exit(f"Verschiebung ({dx}, {dy}) schneidet die Figur ab")
    return out


def flaeche(a, b):
    ma, mb = a[..., 3] > 0, b[..., 3] > 0
    return ((ma ^ mb) | ((a != b).any(2) & ma & mb)).sum() / max(ma.sum(), 1)


def ausrichten(bilder, ruhe, alt_ruhe, rand):
    """Beste gemeinsame Verschiebung der Gestenbilder auf das Ruhebild, gemessen an den Bildern, mit denen
    die Geste anfängt und aufhört (dort sieht man den Übergang)."""
    neu = [bilder[i] for i in rand if not np.array_equal(bilder[i], alt_ruhe)]
    neu = neu or [b for b in bilder if not np.array_equal(b, alt_ruhe)]
    best = (9.0, 0, 0)
    for b in neu:
        for dx in range(-10, 11):
            for dy in (0,):   # Fußlinie bleibt
                f = flaeche(ruhe, np.roll(np.roll(b, dy, 0), dx, 1))   # nur zum Messen
                best = min(best, (f, dx, dy))
    _, dx, dy = best
    return [ruhe if np.array_equal(b, alt_ruhe) else schieben(b, dx, dy) for b in bilder], dx, dy


def main():
    d, anim = lesen()
    alt_ruhe = anim["idle"]["bilder"][0]
    sitz = anim["talk"]["bilder"][0]
    idle, talk = sitz_bilder(sitz)
    neu = {}
    for name, a in anim.items():
        if name in WEG:
            continue
        if name == "idle":
            neu[name] = idle
        elif name == "talk":
            neu[name] = talk
        elif name in NEUER_STIL:
            bilder, dx, dy = ausrichten(a["bilder"], sitz, alt_ruhe, {a["folge"][0], a["folge"][-1]})
            folge = list(a["folge"])
            r = next((i for i, b in enumerate(bilder) if np.array_equal(b, sitz)), None)
            if r is None:
                bilder.append(sitz); r = len(bilder) - 1
            if folge[0] != r:
                folge = [r] + folge
            if folge[-1] != r:
                folge = folge + [r]
            neu[name] = dict(a, bilder=bilder, folge=folge)
            print(f"{name}: auf das Ruhebild verschoben um ({dx}, {dy})")
        else:
            bilder = [sitz if np.array_equal(b, alt_ruhe) else b for b in a["bilder"]]
            neu[name] = dict(a, bilder=bilder)
    neu["talk_stehen"] = steh_talk(anim["stehen"]["bilder"][0])

    W, H = d["bild"]; sp = d.get("spalten", 130)
    zellen, info = [], {}
    for name, a in neu.items():
        info[name] = {"von": len(zellen), "bilder": len(a["bilder"]), "ms": a["ms"], "schleife": a["schleife"]}
        if a["folge"] != list(range(len(a["bilder"]))):
            info[name]["folge"] = a["folge"]
        zellen += a["bilder"]
    zeilen = (len(zellen) + sp - 1) // sp
    blatt = np.zeros((zeilen * H, min(sp, len(zellen)) * W, 4), np.uint8)
    for i, z in enumerate(zellen):
        r, c = divmod(i, sp)
        blatt[r * H:(r + 1) * H, c * W:(c + 1) * W] = z
    Image.fromarray(blatt, "RGBA").save(ZIEL_PNG, optimize=True)
    aus = {"bild": [W, H], "animationen": info}
    if zeilen > 1:
        aus["spalten"] = sp
    ZIEL_JSON.write_text(json.dumps(aus, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(ZIEL_PNG.relative_to(WURZEL), len(zellen), "Bilder")
    m = flaeche(idle["bilder"][0], talk["bilder"][1])
    print(f"Fläche Ruhe gegen erstes offenes Redebild: {m:.1%} (vorher 91,6 %)")
    if "--vorschau" in sys.argv:
        vorschau(Path(sys.argv[sys.argv.index("--vorschau") + 1]), neu)


def vorschau(ordner, neu, z=4):
    ordner.mkdir(parents=True, exist_ok=True)
    for name in ["idle", "talk", "talk_stehen"] + NEUER_STIL:
        a = neu[name]
        fr = []
        for i in a["folge"]:
            b = a["bilder"][i]
            g = Image.new("RGB", (b.shape[1], b.shape[0]), (92, 74, 66))
            g.paste(Image.fromarray(b), (0, 0), Image.fromarray(b))
            fr.append(g.resize((b.shape[1] * z, b.shape[0] * z), Image.NEAREST))
        fr[0].save(ordner / f"pixel_{name}.gif", save_all=True, append_images=fr[1:], duration=a["ms"], loop=0)


if __name__ == "__main__":
    main()
