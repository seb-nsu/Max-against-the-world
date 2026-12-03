"""Tier-Bewegungen aus Meshy-Vierbeiner-Clips: Seitenansicht verpixeln, an die Farben des gemalten Sprites angleichen
und als Gang ins Spielblatt einbauen.

Die Clips rendert die PC-Sitzung mit Blender (seite_rendern.py im Meshy-Ordner von Welt 4: Profil nach rechts, Textur,
transparenter Hintergrund, b00.png …). Hier:
1. alle Bilder eines Clips mit demselben Ausschnitt (die Höhe des Körpers bleibt erhalten) auf den Spielmaßstab bringen,
2. je Farbkanal das Histogramm an die Pixel des Stand-Sprites (und seiner Varianten) angleichen, dann auf deren
   Palette runden; Rot (Stirnband) nur dort, wo der Render rot ist,
3. einen Umriss in der dunkelsten Sprite-Farbe ziehen,
4. mit tools/grafik_w3/figuren_einbau.py als Gang (Fußlinie, mittig) in game/grafik/figuren/<id>.png einbauen.

Gemalte Fassung (--gemalt): Gemini malt jedes Bild im Stil des Konzeptblatts nach, Meshy liefert nur die Beinstellung
(docs/grafik/welt-4.md, „Tiere über Meshy“). Dann liegen gemalt_1.png … auf Magenta im Ordner; die Farben stimmen schon,
deshalb nur Runden auf die Sprite-Palette. Gemini setzt das Tier nicht immer an dieselbe Stelle: jedes Bild wird an der
Mitte von Rumpf und Kopf (obere 60 %) ausgerichtet.

--gemalt-gleich bringt dabei alle Bilder auf dieselbe Höhe (Gang mit Pfoten am Boden und Ohren oben, Hyäne).

Aufruf: python3 tools/grafik_w4/tier_meshy.py [--gemalt|--gemalt-gleich] <ordner> <figur> <animation> <maßstab> <bilder> <ms> [variante …]
Beispiel (Gepard-Sprint): python3 tools/grafik_w4/tier_meshy.py <meshy>/gepard/leopard_rennen/seite gepard rennen 0.33 8 60 gepard_liegt
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WURZEL / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

FIG = WURZEL / "game" / "grafik" / "figuren"


def sprite_pixel(namen):
    px = []
    for n in namen:
        a = np.asarray(Image.open(FIG / f"{n}.png").convert("RGBA"))
        px.append(a[a[..., 3] > 200][:, :3])
    return np.concatenate(px).astype(float)


def magenta_frei(pfad):
    a = np.asarray(Image.open(pfad).convert("RGBA")).copy()
    r, g, b = (a[..., k].astype(int) for k in range(3))
    a[..., 3] = np.where((r > 150) & (b > 150) & (g < 120) & (np.abs(r - b) < 70), 0, 255)
    return Image.fromarray(a)


def verpixeln(pfad, box, s, ref, pal, umriss, angleichen=True):
    im = (magenta_frei(pfad) if not angleichen else Image.open(pfad).convert("RGBA")).crop(box)
    w, h = round(im.width * s), round(im.height * s)
    a = np.asarray(im.resize((w, h), Image.LANCZOS)).astype(float)
    al = a[..., 3] > 110
    o = a[..., :3]
    rgb = o.copy()
    for k in range(3 if angleichen else 0):
        v = rgb[..., k][al]
        rang = np.argsort(np.argsort(v)) / max(len(v) - 1, 1)
        rgb[..., k][al] = np.quantile(ref[:, k], rang)
    rot = (o[..., 0] > o[..., 1] * 2.0) & (o[..., 0] > 90)
    pal_rot = (pal[:, 0] > pal[:, 1] * 1.6) & (pal[:, 0] > 120)
    d = ((rgb[..., None, :] - pal[None, None]) ** 2).sum(-1)
    d_ohne = d.copy()
    d_ohne[..., pal_rot] = 1e12
    q = np.where(rot[..., None], pal[d.argmin(-1)], pal[d_ohne.argmin(-1)])
    out = np.zeros((h + 2, w + 2, 4), np.uint8)
    out[1:-1, 1:-1, :3] = q
    out[1:-1, 1:-1, 3] = al * 255
    voll = out[..., 3] > 0
    rand = np.zeros_like(voll)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        rand |= np.roll(np.roll(voll, dy, 0), dx, 1)
    rand &= ~voll
    out[rand, :3] = umriss
    out[rand, 3] = 255
    return out


def main():
    arg = sys.argv[1:]
    gemalt = arg[0] in ("--gemalt", "--gemalt-gleich")
    gleich = arg[0] == "--gemalt-gleich"   # Gemini malt das Tier je Bild etwas größer oder kleiner: auf gleiche Höhe
    if gemalt:
        arg = arg[1:]
    ordner, fig, anim, s, n, ms = Path(arg[0]), arg[1], arg[2], float(arg[3]), int(arg[4]), int(arg[5])
    ref = sprite_pixel([fig] + arg[6:])
    pal = np.unique(ref, axis=0)
    umriss = pal[np.argmin(pal.sum(1))]
    if gemalt:
        pfade = [ordner / f"gemalt_{i + 1}.png" for i in range(n)]
        boxen = [magenta_frei(p).getbbox() for p in pfade]
        hoehen = [b[3] - b[1] for b in boxen]
        faktor = [float(np.median(hoehen)) / h if gleich else 1.0 for h in hoehen]
        bilder = [verpixeln(p, b, s * f, ref, pal, umriss, False) for p, b, f in zip(pfade, boxen, faktor)]
        mitte = []
        for b in bilder:
            m = b[..., 3] > 0
            ys, xs = np.nonzero(m[:int(m.shape[0] * 0.6)])
            mitte.append((xs.mean(), ys.mean()))
        links = max(mx for mx, _ in mitte)
        oben = max(my for _, my in mitte)
        W = int(np.ceil(links + max(b.shape[1] - mx for b, (mx, _) in zip(bilder, mitte)))) + 2
        H = int(np.ceil(oben + max(b.shape[0] - my for b, (_, my) in zip(bilder, mitte)))) + 2
        zellen = []
        for b, (mx, my) in zip(bilder, mitte):
            z = np.zeros((H, W, 4), np.uint8)
            x0, y0 = int(round(links - mx)), int(round(oben - my))
            z[y0:y0 + b.shape[0], x0:x0 + b.shape[1]] = b
            zellen.append(z)
    else:
        pfade = [ordner / f"b{i:02d}.png" for i in range(n)]
        bs = [Image.open(p).getbbox() for p in pfade]
        box = (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs))
        bilder = [verpixeln(p, box, s, ref, pal, umriss) for p in pfade]
        H = max(b.shape[0] for b in bilder)
        W = max(b.shape[1] for b in bilder)
        zellen = []
        for b in bilder:
            z = np.zeros((H, W, 4), np.uint8)
            z[H - b.shape[0]:, :b.shape[1]] = b
            zellen.append(z)
    tmp = Path(tempfile.mkdtemp())
    png = tmp / f"{fig}_{anim}.png"
    Image.fromarray(np.concatenate(zellen, 1)).save(png)
    js = png.with_suffix(".json")
    js.write_text(json.dumps({"bilder": n, "ms": ms, "schleife": True, "bild": [W, H]}), encoding="utf-8")
    fe.GAENGE.add(anim)   # Fußlinie und mittig, nicht nach Umriss am Stand ausgerichtet
    bericht = []
    Wb, Hb, anims = fe.bestehendes_blatt(fig)
    fe.zusammensetzen(fig, Wb, Hb, anims, [(anim, js)], bericht)
    pfad = WURZEL / "game" / "daten" / "figuren" / f"{fig}.json"
    daten = json.loads(pfad.read_text(encoding="utf-8"))
    daten["quelle"] = (f"tools/grafik_w4/reden_ruhe.py ({fig}), {anim} aus dem Meshy-Clip mit tools/grafik_w4/tier_meshy.py "
                       f"({'von Gemini nachgemalt, ' if gemalt else ''}Maßstab {s})")
    pfad.write_text(json.dumps(daten, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\n".join(bericht))


if __name__ == "__main__":
    main()
