"""Probe: ruhigerer Gang für Kater Pixel und Minka aus der vorhandenen Zeichnung (29.12.2026).

Nur eine Blickrichtung (Seitengang nach rechts). Die Figur wird nicht neu gemalt: Aus einem gezeichneten
Laufbild werden das nahe Vorder- und Hinterbein ausgeschnitten und je Bild gebogen (oben unter dem Fell keine
Verschiebung, nach unten wächst der Ausschlag weich an, wie bei `xxl_ziege_beine.py`). Die fernen Beine sind
Kopien der nahen, um ein paar Pixel versetzt und auf die dunkleren Farben der Figur gerundet. Körper, Kopf und
Schwanz bleiben stehen und wippen höchstens um 1 px. Das nimmt die Unruhe aus den alten Gängen (Schwanz und
Kopf springen von Bild zu Bild).

Gangarten (Gedanke aus cayden970207/nb3-pixel-craft, `tools/build_quad_mannequins.py`, Commit 1da0fe1,
Code MIT; nur die Idee übernommen, neu geschrieben):
- Schritt: Viertakt mit seitlicher Folge, hinten rechts, vorn rechts, hinten links, vorn links, je eine
  Viertelperiode versetzt. In der Standphase wandert die Pfote gleichmäßig nach hinten, dadurch rutscht sie
  nicht, wenn die Figur mit schritt_px je Zyklus läuft. Der Körper wippt zweimal je Zyklus.
- Trab: diagonale Paare gleichzeitig (hinten rechts mit vorn links), kürzere Standphase, höherer Hub. Für
  schnelles Nachlaufen.

Schrittweite: In der Standphase (Anteil `stand`) legt die Pfote 2·A zurück, die Figur in derselben Zeit
schritt_px·stand. Also A = schritt_px·stand/2. Die Zyklusdauer folgt aus dem Tempo im Spiel
(walk_speed), damit der Beinfaktor in `cq_figur.gd` bei 1 liegt.

Aufruf:
  python3 tools/nacharbeit/katzen_gang_probe.py --sheet pixel.png --daten pixel.json --figur pixel \
      --schritt 24,32 --ziel build/vorschau/katzen-gang
Schreibt je Variante einen Streifen (PNG) und die Einzelbilder als Sheet. Baut nichts ins Spiel ein.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

# Je Katze: Grundbild aus "walk", Rechtecke der nahen Beine (x0, x1, Oberkante), Schnittlinie (ab hier wird
# unter dem Bauch alles gelöscht), Versatz der fernen Beine, Helligkeitsschwelle für nahe Beinpixel (Minka:
# die fernen Beine sind blaugrau, die nahen weiß), Tempo im Spiel (walk_speed aus der .tscn).
KATZEN = {
    "pixel": {"bild": 9, "beine": {"hinten": (56, 68, 92), "vorn": (89, 104, 92)}, "schnitt": 97,
              "fern_dx": -4, "hell": None, "tempo": 110.0},
    "minka": {"bild": 0, "beine": {"hinten": (35, 50, 47), "vorn": (67, 78, 50)}, "schnitt": 53,
              "fern_dx": -5, "hell": 170, "tempo": 85.0},
}

GAENGE = {
    # Phase je Bein (Anteil des Zyklus), Standanteil, Hub in px, Bilder, Wippen (Takte je Zyklus, px)
    "schritt": {"phase": {"hinten_nah": 0.0, "vorn_nah": 0.25, "hinten_fern": 0.5, "vorn_fern": 0.75},
                "stand": 0.6, "hub": 2.0, "bilder": 12, "wippen": (2, 1.0)},
    "trab": {"phase": {"hinten_nah": 0.0, "vorn_fern": 0.0, "hinten_fern": 0.5, "vorn_nah": 0.5},
             "stand": 0.5, "hub": 3.0, "bilder": 12, "wippen": (2, 1.0)},
}


def bild_aus_sheet(sheet: Image.Image, daten: dict, anim: str, i: int) -> np.ndarray:
    w, h = daten["bild"]
    spalten = daten.get("spalten") or sheet.width // w
    k = daten["animationen"][anim]["von"] + i
    x, y = (k % spalten) * w, (k // spalten) * h
    return np.asarray(sheet.convert("RGBA").crop((x, y, x + w, y + h))).copy()


def hell(rgb: np.ndarray) -> np.ndarray:
    return rgb[..., 0] * 0.299 + rgb[..., 1] * 0.587 + rgb[..., 2] * 0.114


def bein_maske(a: np.ndarray, x0: int, x1: int, top: int, schwelle) -> np.ndarray:
    m = np.zeros(a.shape[:2], bool)
    m[top:, x0:x1] = a[top:, x0:x1, 3] > 0
    if schwelle is None:
        return m
    kern = m & (hell(a[..., :3].astype(float)) >= schwelle)
    lab, n = ndimage.label(kern)
    if n == 0:
        return m
    groesse = np.bincount(lab.ravel())
    groesse[0] = 0
    kern = lab == groesse.argmax()
    # Umriss dazunehmen: dunkle Pixel direkt neben dem hellen Bein
    return m & ndimage.binary_dilation(kern, iterations=1)


def abdunkeln(t: np.ndarray, palette: np.ndarray, faktor=0.72) -> np.ndarray:
    out = t.copy()
    v = t[..., 3] > 0
    ziel = t[v][:, :3].astype(float) * faktor
    d = ((ziel[:, None, :] - palette[None, :, :].astype(float)) ** 2).sum(-1)
    out[v, :3] = palette[d.argmin(1)]
    return out


def biege(t: np.ndarray, top: int, fwd: float, hub: float, weich=4.0) -> np.ndarray:
    """Bein t verbiegen: Pfote um fwd nach vorn (+x), um hub angehoben."""
    h, w = t.shape[:2]
    ys = np.nonzero(t[..., 3].any(1))[0]
    if len(ys) == 0:
        return t
    fuss = ys.max()
    lang = max(fuss - top, 1)
    xs = np.nonzero(t[..., 3].any(0))[0]
    mitte = (xs.min() + xs.max()) / 2
    Y, X = np.mgrid[0:h, 0:w]
    # Geschert verlängert sich das Bein und wird dünn (Probe 1 bei Minka: „Nudelbeine“). Darum drehen statt
    # scheren, mit gleicher Breite quer zum Bein; der Fuß bleibt dabei auf der Bodenlinie. Oben unter dem
    # Fell wächst der Winkel weich an.
    winkel = math.atan2(fwd, lang)
    ry = np.clip(Y - top, 0, None).astype(float)
    th = winkel * np.minimum(1.0, ry / weich)
    rx = X - mitte
    tan, cos, sin = np.tan(th), np.cos(th), np.sin(th)
    u = (rx - ry * tan) * cos
    s = ry + u * sin
    # Hub: das Bein wird von unten gestaucht, die Pfote hebt sich
    s = s * lang / max(lang - hub, 1)
    sx = np.rint(mitte + u).astype(int)
    sy = np.where(Y > top, np.rint(top + s), Y).astype(int)
    ok = (sx >= 0) & (sx < w) & (sy >= 0) & (sy < h)
    out = np.zeros_like(t)
    out[ok] = t[sy[ok], sx[ok]]
    return out


def verschiebe(t: np.ndarray, dx=0, dy=0) -> np.ndarray:
    out = np.zeros_like(t)
    h, w = t.shape[:2]
    ys, yd = (slice(0, h - dy), slice(dy, h)) if dy >= 0 else (slice(-dy, h), slice(0, h + dy))
    xs, xd = (slice(0, w - dx), slice(dx, w)) if dx >= 0 else (slice(-dx, w), slice(0, w + dx))
    out[yd, xd] = t[ys, xs]
    return out


def ueber(unten: np.ndarray, oben: np.ndarray) -> np.ndarray:
    v = oben[..., 3] > 0
    unten = unten.copy()
    unten[v] = oben[v]
    return unten


def bein_stellung(p: float, a: float, stand: float, hub: float):
    if p < stand:
        return a * (1 - 2 * p / stand), 0.0  # linear: Pfote wandert gleichmäßig, kein Rutschen
    q = (p - stand) / (1 - stand)
    return -a + 2 * a * (0.5 - 0.5 * math.cos(math.pi * q)), hub * math.sin(math.pi * q)


def gang_bauen(grund: np.ndarray, kfg: dict, gang: dict, schritt_px: float) -> list:
    a = np.pad(grund, ((0, 4), (0, 0), (0, 0)))
    palette = np.unique(a[a[..., 3] > 0][:, :3], axis=0)
    koerper = a.copy()
    teile = {}
    for name, (x0, x1, top) in kfg["beine"].items():
        m = bein_maske(a, x0, x1, top, kfg["hell"])
        t = np.zeros_like(a)
        t[m] = a[m]
        teile[name + "_nah"] = (t, top)
        teile[name + "_fern"] = (abdunkeln(verschiebe(t, kfg["fern_dx"], 0), palette), top)
    koerper[kfg["schnitt"]:] = 0  # unter dem Bauch alles weg, die Beine kommen neu dazu
    amp = schritt_px * gang["stand"] / 2
    takte, wipp = gang["wippen"]
    bilder = []
    for i in range(gang["bilder"]):
        p0 = i / gang["bilder"]
        dy = int(round(wipp * 0.5 * (1 - math.cos(2 * math.pi * takte * p0))))
        o = np.zeros_like(a)
        for name in ("hinten_fern", "vorn_fern"):
            t, top = teile[name]
            fwd, hub = bein_stellung((p0 + gang["phase"][name]) % 1, amp, gang["stand"], gang["hub"])
            o = ueber(o, biege(t, top, fwd, hub))
        o = ueber(o, verschiebe(koerper, 0, dy))
        for name in ("hinten_nah", "vorn_nah"):
            t, top = teile[name]
            fwd, hub = bein_stellung((p0 + gang["phase"][name]) % 1, amp, gang["stand"], gang["hub"])
            o = ueber(o, biege(t, top, fwd, hub))
        bilder.append(o[: grund.shape[0]])
    return bilder


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", required=True)
    ap.add_argument("--daten", required=True)
    ap.add_argument("--figur", choices=sorted(KATZEN), required=True)
    ap.add_argument("--schritt", default="24,32", help="schritt_px, durch Komma getrennt")
    ap.add_argument("--gang", default="schritt,trab")
    ap.add_argument("--ziel", required=True)
    arg = ap.parse_args()
    kfg = KATZEN[arg.figur]
    daten = json.loads(Path(arg.daten).read_text(encoding="utf-8"))
    sheet = Image.open(arg.sheet)
    grund = bild_aus_sheet(sheet, daten, "walk", kfg["bild"])
    ziel = Path(arg.ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    info = {}
    for gname in arg.gang.split(","):
        gang = GAENGE[gname]
        for sp in (float(s) for s in arg.schritt.split(",")):
            faktor = 1.6 if gname == "trab" else 1.0  # Trab: längerer Schritt bei höherem Tempo
            tempo = kfg["tempo"] * (1.5 if gname == "trab" else 1.0)
            bilder = gang_bauen(grund, kfg, gang, sp * faktor)
            dauer = sp * faktor / tempo
            ms = round(dauer * 1000 / gang["bilder"])
            name = f"{arg.figur}_{gname}_{int(sp)}"
            h, w = bilder[0].shape[:2]
            streifen = Image.new("RGBA", (w * len(bilder), h))
            for k, b in enumerate(bilder):
                streifen.paste(Image.fromarray(b), (k * w, 0))
            streifen.save(ziel / f"{name}.png")
            info[name] = {"bilder": len(bilder), "ms": ms, "schritt_px": sp * faktor, "tempo": tempo}
    (ziel / f"{arg.figur}_probe.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
