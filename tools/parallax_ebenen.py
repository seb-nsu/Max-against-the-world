"""Parallax-Ebenen für breite Räume aus Nano-Banana-3-Zerlegungen bauen (10.12.2026).

Ablauf je Raum (Eintrag in tools/parallax_ebenen.yaml):
1. Ausschnitte des Hintergrunds (640×360, doppelt vergrößert) gehen an Nano Banana 3, einmal mit der Bitte
   um die Vordergrund-Ebene (echtes Alpha), einmal um den Hintergrund ohne diese Teile (aufgefüllt).
   Die Rohbilder liegen unter CQ_ASSETS/generiert/gemini/parallax-2026-12-10/.
2. Dieses Skript nimmt aus der Vordergrund-Ebene nur die Maske. Die sichtbaren Pixel bleiben Original;
   nur die verdeckten Stellen kommen aus dem aufgefüllten Bild, umgerechnet auf die Farben des Raums.
3. Ergebnis: game/grafik/hintergruende/ebenen/<raum>_vorn.png (eigene Ebene, an den Bildrändern um den
   Parallax-Weg gespiegelt verlängert) und der Hintergrund mit aufgefüllter Stelle. Varianten aus
   „hintergrund_nach“ bekommen dieselbe Füllung, wo sie unter der Maske dem Grundbild gleichen.
   Das unveränderte Original wird vorher unter CQ_ASSETS/quelle/ebenen/ gesichert und bei jedem Lauf von
   dort gelesen, damit ein zweiter Lauf nicht vom schon aufgefüllten Bild ausgeht.

Godot liest die Ebene über „ebenen“ im Raum-Layout (cq_raum.gd, _ebenen_setzen).

    python3 tools/parallax_ebenen.py            # alle Räume
    python3 tools/parallax_ebenen.py zauberwald # einer
"""
import shutil
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pfade import ASSETS, GEMINI, SPIEL, WURZEL  # noqa: E402

KONFIG = WURZEL / "tools" / "parallax_ebenen.yaml"
ROH = GEMINI / "parallax-2026-12-10"
ORIGINALE = ASSETS / "quelle" / "ebenen"
ZIEL = SPIEL / "grafik" / "hintergruende" / "ebenen"


def res_pfad(res: str) -> Path:
    return SPIEL / res.replace("res://", "")


def original(pfad: Path) -> Image.Image:
    """Unverändertes Bild: aus der Sicherung, beim ersten Lauf vorher dorthin kopieren."""
    sicher = ORIGINALE / pfad.name
    if not sicher.exists():
        sicher.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pfad, sicher)
    return Image.open(sicher).convert("RGBA")


def klein(pfad: Path) -> Image.Image:
    """NB3-Ausgabe (2K) zurück auf 640×360."""
    return Image.open(pfad).convert("RGBA").resize((640, 360), Image.BOX)


def palette_von(bild: Image.Image) -> Image.Image:
    return bild.convert("RGB").quantize(colors=256, method=Image.MEDIANCUT, dither=Image.NONE)


def auf_palette(bild: Image.Image, pal: Image.Image) -> np.ndarray:
    return np.asarray(bild.convert("RGB").quantize(palette=pal, dither=Image.NONE).convert("RGB"))


def wachsen(maske: np.ndarray, px: int) -> np.ndarray:
    if px <= 0:
        return maske
    m = Image.fromarray((maske * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * px + 1))
    return np.asarray(m) > 0


def flicken(o: np.ndarray, r: dict, pal: Image.Image) -> np.ndarray:
    """NB3-Ausbesserungen (Sebastian 10.12.: Wegende, Pfosten der Anschlagtafel): nur die geänderten Pixel
    in der Zone übernehmen, auf die Palette des Raums gebracht."""
    o = o.copy()
    for f in r.get("flicken", []):
        x0 = int(f["x"])
        roh = klein(ROH / f["datei"])
        neu = auf_palette(roh, pal)
        zx, zy, zw, zh = f["zone"]
        zone = np.zeros((360, 640), bool)
        zone[zy:zy + zh, zx - x0:zx - x0 + zw] = True
        alt = o[:, x0:x0 + 640, :3].astype(int)
        anders = (np.abs(np.asarray(roh.convert("RGB")).astype(int) - alt).mean(-1) > 25) & zone
        anders = wachsen(anders, 2) & zone
        teil = o[:, x0:x0 + 640]
        teil[anders, :3] = neu[anders]
    return o


def himmel_bauen(name: str, r: dict, layout: dict) -> list:
    """Ferne Ebene (Himmel, Hügel, Horizont): NB3 liefert „nah“ (alles Nahe mit Alpha) und „fern“ (nur Himmel
    und Horizont, nach unten aufgefüllt). Der Hintergrund bekommt Alpha 0, wo nur Fernes war; die ferne Ebene
    liegt dahinter und läuft mit der Kamera mit (negativer Faktor, Anker links: braucht keinen Überstand)."""
    bg_pfad = res_pfad(layout["hintergrund"])
    orig = original(bg_pfad)
    pal = palette_von(orig)
    o = flicken(np.asarray(orig), r, pal)
    h, w = o.shape[:2]
    nah = np.zeros((h, w), bool)
    fern = np.zeros((h, w, 3), np.uint8)
    for s in r["stuecke"]:
        x0 = int(s["x"])
        nah[:, x0:x0 + 640] |= np.asarray(klein(ROH / s["nah"]))[..., 3] > 127
        fern[:, x0:x0 + 640] = auf_palette(klein(ROH / s["fern"]), pal)
    if r.get("ab_y"):
        nah[int(r["ab_y"]):] = True       # unterhalb sicher nah (Boden)
    if r.get("nur_himmel"):
        # Nur der Himmel wandert (Dorfplatz, Sebastian 10.12.): Hügel und Wege hängen am Platz, sonst
        # rutschen Weganschlüsse und Anschlagtafel weg. Je Spalte von oben der zusammenhängende
        # Himmelslauf (blau oder Wolkenweiß), dazu „himmel_zusatz“ (Luftschloss auf der Wolke).
        rgb = o[..., :3].astype(int)
        r_, g_, b_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
        blau = (b_ > r_ + 25) & (b_ >= g_)
        wolke = (r_ > 150) & (g_ > 150) & (b_ > 170) & (b_ >= r_) & (b_ >= g_)
        himmel = blau | wolke
        for zx, zy, zw, zh in r.get("himmel_zusatz", []):
            himmel[zy:zy + zh, zx:zx + zw] = True
        # Wolkenrand unter dem Schloss: alles Kühle (graue Schattierung), nur Warmes (Dach) bleibt vorn
        for zx, zy, zw, zh in r.get("himmel_kalt", []):
            warm = wachsen((r_ > b_ + 15)[zy:zy + zh, zx:zx + zw], 2)   # Dach samt dunkler Kontur
            himmel[zy:zy + zh, zx:zx + zw] |= ~warm
        # Zusammenhängend vom oberen Rand aus (auch Himmel zwischen den Statuen), Fenster bleiben vorn
        from scipy import ndimage
        teile, _ = ndimage.label(himmel)
        oben = set(np.unique(teile[0])) - {0}
        lauf = np.isin(teile, list(oben))
        nah = ~lauf
        # Ferne Ebene: Himmel, nach unten zeilenweise mit dem nächsten Himmelspixel aufgefüllt
        fern = o[..., :3].copy()
        quelle = lauf & blau & (b_ > 200)   # nur heller Himmel als Füllung, keine grauen Wolkenränder
        fuell = fern.copy()
        for y in range(h):
            xs = np.nonzero(quelle[y])[0]
            if len(xs) == 0:
                fern[y] = fern[y - 1] if y else fern[y]
                fuell[y] = fuell[y - 1] if y else fuell[y]
                continue
            idx = np.searchsorted(xs, np.arange(w)).clip(0, len(xs) - 1)
            links = xs[(idx - 1).clip(0)]
            rechts = xs[idx]
            naeher = np.where(np.abs(np.arange(w) - links) <= np.abs(rechts - np.arange(w)), links, rechts)
            zeile = o[y, naeher, :3]
            fuell[y] = zeile
            fern[y] = np.where(lauf[y][:, None], o[y, :, :3], zeile)
    # Was nicht nah ist, zeigt die ferne Ebene; dort sind die Originalpixel die bessere Fassung
    fern[~nah] = o[~nah][:, :3]
    if r.get("fern_klein"):
        # Luftschloss weiter weg (Sebastian 10.12.: „wirkt zu sehr im Vordergrund“): kleiner, höher und im
        # Dunst des Himmels. Die alte Stelle füllt der Himmel.
        k = r["fern_klein"]
        zx, zy, zw, zh = k["rect"]
        teil = fern[zy:zy + zh, zx:zx + zw].copy()
        # Leerer Himmel von NB3 („leer“, Schloss samt Wolke entfernt); Schloss und Wolke = was sich davon abhebt
        lx = int(k["leer_x"])
        leer = auf_palette(klein(ROH / k["leer"]), pal)[zy:zy + zh, zx - lx:zx - lx + zw]
        maske = np.abs(teil.astype(int) - leer.astype(int)).sum(-1) > 24
        maske = wachsen(maske, 1)
        # ganzer Ausschnitt (sonst bleiben Ränder der alten Wolke), aber nur wo Himmel ist: hinter dem Dach
        # Himmelsfüllung, sonst taucht beim Scrollen ein Stück Dach in der fernen Ebene auf
        fern[zy:zy + zh, zx:zx + zw] = np.where(lauf[zy:zy + zh, zx:zx + zw, None], leer,
                                                fuell[zy:zy + zh, zx:zx + zw])
        nw, nh = max(1, round(zw * k["skala"])), max(1, round(zh * k["skala"]))
        bild = Image.fromarray(teil).resize((nw, nh), Image.BOX)
        m = Image.fromarray((maske * 255).astype(np.uint8)).resize((nw, nh), Image.BOX)
        bild = np.asarray(bild).astype(float)
        m = np.asarray(m) > 100
        from scipy import ndimage
        stuecke, anzahl = ndimage.label(m)
        if anzahl > 1:   # nur das Schloss mit Wolke, keine losen Wolkenfetzen
            groesse = ndimage.sum(m, stuecke, range(1, anzahl + 1))
            m = stuecke == (int(np.argmax(groesse)) + 1)
        nx, ny = zx + (zw - nw) // 2 + int(k.get("dx", 0)), int(k.get("ziel_y", zy))
        hinter = fern[ny:ny + nh, nx:nx + nw].astype(float)
        dunst = float(k.get("dunst", 0.35))
        neu = bild * (1 - dunst) + hinter * dunst
        neu = auf_palette(Image.fromarray(neu.astype(np.uint8)), pal)
        fern[ny:ny + nh, nx:nx + nw] = np.where(m[..., None], neu, fern[ny:ny + nh, nx:nx + nw])
    ZIEL.mkdir(parents=True, exist_ok=True)
    datei = ZIEL / f"{name}_fern.png"
    Image.fromarray(fern).save(datei)
    for pfad in [bg_pfad] + [res_pfad(v) for v in (layout.get("hintergrund_nach") or {}).values()]:
        v = flicken(np.asarray(original(pfad)), r, pal)
        v[..., 3] = np.where(nah, 255, 0)
        Image.fromarray(v).save(pfad)
    faktor = float(r.get("faktor", -0.2))
    print(f"{name}: {datei.name}, fern {int((~nah).sum())} px, Faktor {faktor}")
    return [{"bild": f"res://grafik/hintergruende/ebenen/{datei.name}", "pos": [0, 0], "faktor": faktor,
             "anker": "links", "hinten": True}]


def raum_bauen(name: str, r: dict, layout: dict) -> dict:
    if r.get("art") == "himmel":
        return himmel_bauen(name, r, layout)
    bg_res = layout["hintergrund"]
    bg_pfad = res_pfad(bg_res)
    orig = original(bg_pfad)
    o = np.asarray(orig).copy()
    h, w = o.shape[:2]
    pal = palette_von(orig)
    maske = np.zeros((h, w), bool)        # Vordergrund (Original-Pixel in die Ebene)
    fuell = o[..., :3].copy()             # Hintergrund mit aufgefüllten Stellen
    for s in r["stuecke"]:
        x0 = int(s["x"])
        vorn = np.asarray(klein(ROH / s["vorn"]))[..., 3] > 127
        if s.get("bis_y"):
            vorn[: int(s["bis_y"])] = False
        hinten_bild = klein(ROH / s["hinten"])
        hinten = auf_palette(hinten_bild, pal)
        m = wachsen(vorn, int(r.get("rand", 1)))
        if r.get("nur_gruen"):
            # Nur grüner Nebel treibt; Tür und Treppenpfosten bleiben im Hintergrund (sonst flimmern sie)
            rgb = o[:, x0:x0 + 640, :3].astype(int)
            m &= (rgb[..., 1] > rgb[..., 0] + 6) & (rgb[..., 1] > rgb[..., 2] + 6)
        for zx, zy, zw, zh in r.get("ohne", []):
            m[zy:zy + zh, max(0, zx - x0):max(0, zx - x0 + zw)] = False   # bleibt fest im Hintergrund
        maske[:, x0:x0 + 640] |= m
        teil = fuell[:, x0:x0 + 640]
        teil[m] = hinten[m]
        if s.get("zusatz"):
            # Stelle, an der das aufgefüllte Bild bewusst mehr ändert (Farn ganz gezeichnet)
            zx, zy, zw, zh = s["zusatz"]
            roh = np.asarray(hinten_bild.convert("RGB")).astype(int)
            alt = teil.astype(int)
            zone = np.zeros((360, 640), bool)
            zone[zy:zy + zh, zx - x0:zx - x0 + zw] = True
            anders = (np.abs(roh - alt).mean(-1) > 25) & zone
            anders = wachsen(anders, 2) & zone
            teil[anders] = hinten[anders]
    if r.get("ausblenden"):
        # Weicher Übergang zum festen Teil (Spukhaus: Nebel an der Treppe): im Bereich [von, bis] wird die
        # Ebene durchsichtig (ein Raster sah gepunktet aus); darunter bleibt der Hintergrund wie gemalt.
        von, bis, bis_y = (list(r["ausblenden"]) + [h])[:3]
        yy, xx = np.mgrid[0:h, 0:w]
        anteil = np.clip((xx - von) / float(bis - von), 0, 1)   # 0 = ganz Ebene, 1 = ganz fest
        band = (anteil > 0) & maske & (yy < bis_y)
        alpha_ebene = np.where(band, np.round(255 * (1 - anteil)), 255).astype(np.uint8)
        maske = maske & ~(band & (anteil >= 1))
        fuell[band] = o[band][:, :3]     # darunter der gemalte Nebel, die Ebene blendet weich aus
    else:
        alpha_ebene = np.full((h, w), 255, np.uint8)
    # Ebenen: Original-Pixel unter der Maske. „teile“ trennt nach x-Bereich, jeder Teil mit eigenem Anker:
    # links/rechts = an dieser Kamera-Endstellung liegt die Ebene genau wie im Bild (Gras am rechten Rand
    # wandert nicht über die Kiste), mitte = in der Raummitte. Wo ein Teil am Bildrand abgeschnitten ist und
    # sich nach innen schiebt, wird er um den Weg gespiegelt verlängert.
    faktor = float(r.get("faktor", 0.3))
    eintraege = []
    for i, t in enumerate(r.get("teile") or [{}]):
        t = t or {}
        tm = maske.copy()
        tm[:, : int(t.get("von_x", 0))] = False
        tm[:, int(t.get("bis_x", w)):] = False
        if not tm.any():
            continue
        anker = t.get("anker", "mitte")
        ref = {"links": 320.0, "rechts": w - 320.0}.get(anker, w / 2.0)
        cams = [320.0, max(320.0, w - 320.0)]
        dxs = [-faktor * (c - ref) for c in cams]
        amp = float((t.get("treiben") or [0])[0])
        links = int(np.ceil(max(0.0, *dxs) + amp)) + 2 if tm[:, 0].any() else 0
        rechts = int(np.ceil(max(0.0, *[-d for d in dxs]) + amp)) + 2 if tm[:, -1].any() else 0
        ebene = np.zeros((h, w + links + rechts, 4), np.uint8)
        ebene[:, links:links + w][tm] = o[tm]
        ebene[:, links:links + w][tm, 3] = alpha_ebene[tm]
        if links:
            ebene[:, :links] = ebene[:, links:2 * links][:, ::-1]
        if rechts:
            ebene[:, links + w:] = ebene[:, w + links - rechts:w + links][:, ::-1]
        ys, xs = np.nonzero(ebene[..., 3])
        x_a, x_b, y_a, y_b = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        ZIEL.mkdir(parents=True, exist_ok=True)
        datei = ZIEL / (f"{name}_vorn.png" if len(r.get("teile") or [{}]) == 1 else f"{name}_vorn_{i + 1}.png")
        Image.fromarray(ebene[y_a:y_b, x_a:x_b]).save(datei)
        e = {"bild": f"res://grafik/hintergruende/ebenen/{datei.name}", "pos": [int(x_a) - links, int(y_a)],
             "faktor": faktor}
        if anker != "mitte":
            e["anker"] = anker
        if "faktor" in t:
            e["faktor"] = float(t["faktor"])
        e.update({k: t[k] for k in ("baseline", "mitnehmen", "effekte", "treiben", "deckung") if k in t})
        eintraege.append(e)
        for kopie in t.get("kopien", []):
            eintraege.append({**e, **kopie})
        print(f"{name}: {datei.name} {x_b - x_a}×{y_b - y_a} bei {e['pos']}, Anker {anker}")
    # Hintergrund und Varianten auffüllen
    neu = o.copy()
    neu[..., :3] = fuell
    Image.fromarray(neu).convert(orig.mode if orig.mode != "RGBA" else "RGB").save(bg_pfad)
    for var_res in (layout.get("hintergrund_nach") or {}).values():
        vp = res_pfad(var_res)
        v = np.asarray(original(vp)).copy()
        gleich = (np.abs(v[..., :3].astype(int) - o[..., :3].astype(int)).max(-1) <= 8) & maske
        if gleich.sum() < 0.95 * maske.sum():
            print(f"  WARNUNG {vp.name}: unter der Maske nur {gleich.sum()}/{maske.sum()} Pixel wie im Grundbild")
        v[..., :3][maske] = fuell[maske]
        Image.fromarray(v).convert("RGB").save(vp)
    return eintraege


def main() -> None:
    konfig = yaml.safe_load(KONFIG.read_text(encoding="utf-8"))
    nur = sys.argv[1:]
    for name, r in konfig.items():
        if nur and name not in nur:
            continue
        lay = None
        name = r.get("raum", name)
        for f in sorted((WURZEL / "tools" / "layout").glob("*.yaml")):
            d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            if name in d:
                lay = d[name]
        if lay is None:
            sys.exit(f"{name}: kein Layout gefunden")
        for e in raum_bauen(name, r, lay):
            print("  Layout:   - " + yaml.safe_dump(e, default_flow_style=True, allow_unicode=True, width=200).strip())


if __name__ == "__main__":
    main()
