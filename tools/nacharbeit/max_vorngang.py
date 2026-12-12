"""Max geht auf den Betrachter zu (`gehen_vorn`) mit acht echten Bildern (Prüffunde Nr 799 und 908, 12. Dezember 2026).

Vorher: vier fast gleiche Bilder je Seite, dann wechselte die Beinstellung schlagartig; kein Fuß zog am anderen
vorbei, die Schuhe waren unsauber (Sohle wie ein Hautfleck). Jetzt wie beim Rückengang (`max_rueckengang.py`):
die Beine kommen aus dem Meshy-Gang des 3D-Max, von vorn gerendert
(`ANSICHT=vorn tools/lauf_rig/hinten_rendern.py`), der Oberkörper bleibt die gemalte Vorderansicht mit den Händen
in den Taschen. Der aufsetzende Fuß ist ein gemalter Turnschuh von vorn (rot, weiße Sohle), ein angehobener Fuß
bleibt aus dem Render. Kein Credit: max_gehen.glb lag schon vor.

Quellen (im Repo, klein): quellen/max_vorngang/bild_N.png, hinten.json (Name wie beim Rückengang),
oberkoerper_max.png, oberkoerper_pilz.png (gemalte Vorderansicht bis zum Saum, aus dem alten Bild 0).

Aufruf:
  python3 tools/nacharbeit/max_vorngang.py                     # aus den Quellen einbauen (wiederholbar)
  python3 tools/nacharbeit/max_vorngang.py --aus-render DIR    # Quellen aus einem neuen Render erzeugen
  python3 tools/nacharbeit/max_vorngang.py --oberkoerper       # Oberkörper einmalig aus dem alten Bild 0 ziehen
danach python3 tools/grafik_w4/kaesemann.py und python3 tools/schritt.py
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
SPIEL = R / "game"
Q = Path(__file__).resolve().parent / "quellen" / "max_vorngang"
ANIM = "gehen_vorn"
MS = 120  # Sebastian 12.12.: mit 60 und 90 ms wirkte der neue Vorwärtsgang zu schnell (schritt.py: 86 px)
AUSSCHNITT = (80, 280, 400, 600)   # x0, y0, x1, y1 im Render (480×600)
BILDER = range(0, 16, 2)            # 8 von 16 Renderbildern
FARBEN = dict(J=(0x12, 0x4E, 0x89), K=(0x3A, 0x44, 0x66), D=(0x18, 0x14, 0x25), R=(0xE4, 0x3B, 0x44),
              RD=(0xA2, 0x26, 0x33), SO=(0x73, 0x3E, 0x39), O=(0x26, 0x2B, 0x44), W=(0xC0, 0xCB, 0xDC),
              G=(0x8B, 0x9B, 0xB4), F=(0x18, 0x14, 0x25))   # F: Falte in der Jeans
KL = list(FARBEN)
BEIN_SKALA = 0.392   # Spiel-px je Render-px (Hüfte bis Sohle: 251 Render-px auf 98 Spiel-px)
BREITE = 1.0         # Beinbreite wie im Render (die gemalten Beine sind ähnlich schlank)
WIPPEN = 0.35        # Hüftwippen gedämpft (Pixel-Stil, sonst ±7 px)

# Figur: Zelle, Saum (letzte Zeile des Oberkörpers), Beinmitte x, Sohle (unterste Zeile), Bild 0 im Blatt
FIGUREN = {
    "max": dict(saum=131, mitte=191.0, sohle=199),
    "max_pilz": dict(saum=164, mitte=142.0, sohle=232),
}


def klassen(b):
    r, g, bl, al = [b[..., i].astype(int) for i in range(4)]
    k = np.full(r.shape, KL.index("J"))
    blau = bl > r + 25
    k[blau & (bl < 68) & (g < 62)] = KL.index("F")   # dunkle Stellen der Jeans-Textur: Falten
    k[blau & ((g >= 62) | (bl >= 90))] = KL.index("K")
    sohle = (r > 110) & (abs(r - g) < 70)   # weiße Gummisohle (im Render grau-beige)
    k[sohle] = KL.index("G")
    k[sohle & (r >= 160)] = KL.index("W")
    rot = (r > 90) & (r > g + 50)
    k[rot] = KL.index("RD")
    k[rot & (r >= 125)] = KL.index("R")
    k[al < 128] = 15
    return k


def aus_render(ordner):
    ordner = Path(ordner)
    meta = json.loads((ordner / "hinten.json").read_text(encoding="utf-8"))
    x0, y0, x1, y1 = AUSSCHNITT
    for i, n in enumerate(BILDER):
        b = np.asarray(Image.open(ordner / f"b_{n:03d}.png").convert("RGBA"))[y0:y1, x0:x1]
        s = np.asarray(Image.open(ordner / f"s_{n:03d}.png").convert("RGBA"))[y0:y1, x0:x1].astype(int)
        seite = np.full(s.shape[:2], 3)
        seite[(s[..., 0] > s[..., 1] + 40) & (s[..., 0] > s[..., 2] + 40)] = 1
        seite[(s[..., 1] > s[..., 0] + 40) & (s[..., 1] > s[..., 2] + 40)] = 2
        k = klassen(b)
        wert = np.where((k < 15) & (s[..., 3] > 128), seite * 16 + k, 0).astype(np.uint8)
        Image.fromarray(wert, "L").save(Q / f"bild_{i}.png", optimize=True)
    m = dict(meta, bilder=[meta["bilder"][n] for n in BILDER], ausschnitt=AUSSCHNITT)
    (Q / "hinten.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
    print("Quellen geschrieben:", Q)


def blatt(fid):
    d = json.loads((SPIEL / "daten" / "figuren" / f"{fid}.json").read_text(encoding="utf-8"))
    im = Image.open(SPIEL / "grafik" / "figuren" / f"{fid}.png").convert("RGBA")
    return d, im


def bein(k, maske, f, hr, hs, boden, zelle, rechts=False):
    """Ein Bein (Maske im Renderausschnitt) auf Spielgröße: Hüfte hr→hs, Sohle des Standfußes boden→Sohlenzeile,
    Mehrheit je Pixel."""
    W, H = zelle
    meta = json.loads((Q / "hinten.json").read_text(encoding="utf-8"))
    mitte_r = meta["breite"] / 2 - AUSSCHNITT[0]
    sy = (boden - hr) / (f["sohle"] + 1 - hs)
    sx = 1 / (BEIN_SKALA * BREITE)
    lab = np.full((H, W), -1)
    for ty in range(int(hs) + 8, f["sohle"] + 1):
        r0 = hr + (ty - hs) * sy
        r1 = r0 + sy
        if r1 <= 0 or r0 >= k.shape[0]:
            continue
        ra, rb = max(0, int(r0)), max(int(r0) + 1, int(r1))
        for tx in range(int(f["mitte"]) - 45, int(f["mitte"]) + 46):
            c0 = mitte_r + (tx - f["mitte"]) * sx
            ca, cb = max(0, int(c0)), max(int(c0) + 1, int(c0 + sx))
            mb = maske[ra:rb, ca:cb]
            if mb.size == 0 or mb.mean() < 0.45:
                continue
            kb = k[ra:rb, ca:cb][mb]
            lab[ty, tx] = np.bincount(kb).argmax()
    m = lab >= 0
    teile, n = ndimage.label(m)
    if n > 1:   # nur das größte Stück (Schnürsenkel, Kantenreste weg)
        gr = ndimage.sum(m, teile, range(1, n + 1))
        lab[(teile != 1 + int(np.argmax(gr))) & m] = -1
        m = lab >= 0
    lab = schuh_malen(lab, f, rechts)
    # Falten als kurze waagerechte Striche (gemalt: 181425-Striche an Knie und über dem Bündchen)
    # Von vorn zerfasert die Render-Textur zu Streupixeln und senkrechten Balken: ohne Falten, glatte Jeans wie im Stand
    falte = lab == KL.index("F")
    lab[falte] = KL.index("J")
    m = lab >= 0
    lab[m & ~ndimage.binary_erosion(m, border_value=0)] = KL.index("O")
    return lab


# Standfuß von vorn: roter Turnschuh, Schnürung hell, weiße Gummisohle (Farben wie beim Seitengang).
# O Umriss, D Schatten, R Rot, K Bündchen, w weiße Sohle, g graue Sohlenkante, W Schnürung.
SCHUH_STEMPEL = [
    "..OKKKKKKKO..",
    ".ODRRwRwRRDO.",
    "ODRRRwRwRRRDO",
    "ODRRRRRRRRRDO",
    "OwwwwwwwwwwwO",
    ".OgggggggggO.",
    "..OOOOOOOOO..",
]
STEMPEL_KL = dict(O="O", D="D", R="R", K="K", w="W", g="G")
SCHUH = ("R", "RD", "W", "G")


def schuh_malen(lab, f, rechts):
    """Steht der Fuß (Schuh reicht bis 4 px an die Sohlenzeile), ersetzt der gemalte Schuh den Renderschuh:
    der Meshy-Schuh ist von hinten schmal und hoch (Socke, Ferse), gemalt ist er breit und flach. Eine angehobene
    Sohle bleibt aus dem Render und ist weiß; ihr Schatten (a22633) wird dunkel (181425) wie im gemalten Gang."""
    schuh = np.isin(lab, [KL.index(c) for c in SCHUH])
    lab[lab == KL.index("RD")] = KL.index("D")
    if not schuh.any():
        return lab
    ys, xs = np.nonzero(schuh)
    # von vorn auch der angehobene Fuß als gemalter Schuh (die Render-Sohle wirkte als grauer Fleck)
    unten = ys.max()
    bund = np.nonzero((lab == KL.index("K")).any(1))[0]
    bund_unten = int(bund.max()) if len(bund) else int(ys.min()) - 1
    bund_unten = min(bund_unten, unten - len(SCHUH_STEMPEL))
    bx = np.nonzero(lab[bund_unten] == KL.index("K"))[0]
    mitte = float(bx.mean()) if len(bx) else float(xs.mean())
    lab[bund_unten + 1:] = -1
    stempel = [z[::-1] for z in SCHUH_STEMPEL] if rechts else SCHUH_STEMPEL
    breite = len(stempel[0])
    x0 = int(round(mitte - breite / 2))
    y0 = unten + 1 - len(stempel)
    # Lücke zwischen Bündchen und Schuh (im Render Knöchel und Socke): die Jeans ist länger, das Bündchen rutscht
    # nach unten auf den Schuh (Max' Jeans sind zu lang)
    luecke = y0 - bund_unten - 1
    if luecke > 0 and len(bund):
        bund_oben = int(bund.min())
        alt = lab.copy()
        for ty in range(bund_oben, y0):
            quelle = bund_oben - 1 if ty < bund_oben + luecke else ty - luecke
            lab[ty] = alt[quelle]
    reste = np.isin(lab[:y0], [KL.index("W"), KL.index("G"), KL.index("R")])   # Socke, Fersenreste
    lab[:y0][reste] = KL.index("K")
    for dy, zeile in enumerate(stempel):
        for dx, c in enumerate(zeile):
            if c != "." and 0 <= y0 + dy < lab.shape[0] and 0 <= x0 + dx < lab.shape[1]:
                lab[y0 + dy, x0 + dx] = KL.index(STEMPEL_KL[c])
    return lab


def bild(i, oben, f, zelle):
    W, H = zelle
    meta = json.loads((Q / "hinten.json").read_text(encoding="utf-8"))
    px = meta["hoehe"] / meta["ortho"]
    hz = [b["huefte_z"] for b in meta["bilder"]]
    info = meta["bilder"][i]
    wert = np.asarray(Image.open(Q / f"bild_{i}.png"))
    seite, k = wert // 16, wert % 16
    hr = meta["hoehe"] / 2 - (info["huefte_z"] - meta["kamera_z"]) * px - AUSSCHNITT[1]
    off = int(round(-(info["huefte_z"] - np.mean(hz)) * px * BEIN_SKALA * WIPPEN))
    # Hüfte im Spiel: Saum liegt 52 Render-px (20 %) unter der Hüfte
    hs = (f["saum"] - 0.207 * (f["sohle"] + 1)) / 0.793 + off
    # Standfuß: unterste Renderzeile mit mindestens 6 Beinpixeln (der offene Schnürsenkel ist dünner)
    beine = (seite == 1) | (seite == 2)
    boden = int(np.nonzero(beine.sum(1) >= 6)[0].max()) + 1
    for _ in range(4):   # Standfuß genau auf die Sohlenzeile (Fußlinie springt sonst 2 bis 4 px)
        links, rechts = (bein(k, seite == s_, f, hr, hs, boden, zelle, s_ == 2) for s_ in (1, 2))
        zeilen = np.nonzero(((links >= 0) | (rechts >= 0)).sum(1) >= 5)[0]
        luecke = f["sohle"] - int(zeilen.max())
        if luecke <= 0:
            break
        boden -= luecke * (boden - hr) / (f["sohle"] + 1 - hs)
    # von vorn liegt das Bein mit dem kleineren y näher an der Kamera (beim Rückengang umgekehrt)
    nah, fern = (links, rechts) if info["links_y"] < info["rechts_y"] else (rechts, links)
    lab = fern.copy()
    lab[nah >= 0] = nah[nah >= 0]
    lab[: f["saum"] + 1 + off] = -1
    for ty in range(f["saum"] + 1 + off, f["saum"] + 6 + off):   # Schritt unter dem Saum schließen
        xs = np.nonzero(lab[ty] >= 0)[0]
        if len(xs):
            seg = lab[ty, xs[0]: xs[-1] + 1]
            seg[seg < 0] = KL.index("J")
            if ty < f["saum"] + 3 + off:
                seg[seg == KL.index("O")] = KL.index("J")
                seg[0] = seg[-1] = KL.index("O")
    out = np.zeros((H, W, 4), np.uint8)
    for j, key in enumerate(KL):
        out[lab == j] = (*FARBEN[key], 255)
    o = oben.copy()
    o[f["saum"] + 1:] = 0
    sh = np.zeros_like(o)
    if off <= 0:
        sh[: H + off] = o[-off:]
    else:
        sh[off:] = o[: H - off]
    mo = sh[..., 3] > 0
    out[mo] = sh[mo]
    return out


def einbauen(fid):
    f = FIGUREN[fid]
    d, im = blatt(fid)
    W, H = d["bild"]
    spalten = d.get("spalten", im.width // W)
    oben_datei = Q / f"oberkoerper_{fid.replace('max_', '') if fid != 'max' else 'max'}.png"
    oben = np.asarray(Image.open(oben_datei).convert("RGBA"))
    a = d["animationen"][ANIM]
    for i in range(8):
        b = Image.fromarray(bild(i, oben, f, (W, H)))
        n = a["von"] + i
        x, y = (n % spalten) * W, (n // spalten) * H
        im.paste(Image.new("RGBA", (W, H), (0, 0, 0, 0)), (x, y))
        im.paste(b, (x, y))
    a.pop("folge", None)
    a["bilder"] = 8
    a["ms"] = MS
    im.save(SPIEL / "grafik" / "figuren" / f"{fid}.png", optimize=True)
    (SPIEL / "daten" / "figuren" / f"{fid}.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n",
                                                             encoding="utf-8")
    print(fid, ANIM + ": 8 Bilder neu")


def oberkoerper_ziehen():
    """Einmalig: gemalte Vorderansicht bis zum Saum aus dem alten Bild 0 von gehen_vorn."""
    Q.mkdir(parents=True, exist_ok=True)
    for fid, f in FIGUREN.items():
        d, im = blatt(fid)
        W, H = d["bild"]
        spalten = d.get("spalten", im.width // W)
        n = d["animationen"][ANIM]["von"]
        o = np.asarray(im.crop(((n % spalten) * W, (n // spalten) * H, (n % spalten) * W + W, (n // spalten) * H + H))).copy()
        o[f["saum"] + 1:] = 0
        name = "max" if fid == "max" else fid.replace("max_", "")
        Image.fromarray(o).save(Q / f"oberkoerper_{name}.png", optimize=True)
    print("Oberkörper geschrieben:", Q)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--oberkoerper":
        oberkoerper_ziehen()
    elif len(sys.argv) > 2 and sys.argv[1] == "--aus-render":
        aus_render(sys.argv[2])
    else:
        for fid in FIGUREN:
            einbauen(fid)
