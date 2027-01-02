"""Albtraum auf Opas Sofa und Sturz in den Käsebottich (Fund R6-W4-215, 24.12.2026).

Quellen (tools/nacharbeit/quellen/albtraum_sturz/, PixelLab):
- albtraum_max.png: 22 Bilder 104 x 160, Max in der Haltung max_sitzend.png vor w0_bg_wohnzimmer_v03, Polster und
  Federn wachsen. Lage im Raumbild: ALB_ORT.
- sturz_max.png: 17 Bilder 128 x 128, Max mit Bettlaken in der Größe, die er auf dem Laufsteg hat, rutscht aus und
  fällt kopfüber.

Schreibt nach game/grafik/ambiente:
- w4_albtraum_raum.png (Wohnzimmer dunkel und violett), w4_albtraum_max.png, w4_albtraum_tv.png (Max im Fernseher)
- w4_sturz_max.png, w4_sturz_pixel.png (aus pixel.png, verkleinert), w4_bottich.png (aus quellen/albtraum_sturz/w4_deckel.png, Bilder
  aufeinander ausgerichtet, Bild 6 ist nur der vordere Rand)

    python3 tools/nacharbeit/albtraum_sturz.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
Q = Path(__file__).resolve().parent / "quellen" / "albtraum_sturz"
G = R / "game" / "grafik"
ZIEL = G / "ambiente"

ALB_ORT = (156, 160)
ALB_B, ALB_H = 104, 160
TV_ECKEN = [(454, 153), (500, 152), (500, 204), (454, 198)]  # Bildschirm in w0_bg_wohnzimmer_v03
TV_AUSSCHNITT = (0, 0, 104, 113)  # Teil der Max-Bilder, der im Fernseher zu sehen ist


def nacht(px, x0, y0):
    """Dunkel und violett; der Fernseher beleuchtet, was vor ihm liegt, kalt."""
    h, w = px.shape[:2]
    yy, xx = np.mgrid[y0:y0 + h, x0:x0 + w].astype(float)
    f = px.astype(float)
    grau = f @ np.array([0.3, 0.59, 0.11])
    f = f * 0.65 + grau[..., None] * 0.35
    rand = np.clip(1.15 - np.hypot((xx - 300) / 420, (yy - 210) / 260), 0.35, 1.0)
    f = f * np.array([0.66, 0.53, 0.86]) * rand[..., None]
    schein = np.clip(1 - np.hypot((xx - 440) / 300, (yy - 200) / 150), 0, 1) ** 1.5
    f += px * np.array([0.16, 0.30, 0.42]) * schein[..., None]
    return np.clip(f, 0, 255).astype(np.uint8)


def albtraum():
    bg = np.asarray(Image.open(G / "hintergruende/w0_bg_wohnzimmer_v03.png").convert("RGB"))
    raum = nacht(bg, 0, 0)
    st = np.asarray(Image.open(Q / "albtraum_max.png").convert("RGB"))
    n = st.shape[1] // ALB_B
    aus = np.zeros_like(st)
    zellen = [st[:, i * ALB_B:(i + 1) * ALB_B] for i in range(n)]
    for i, z in enumerate(zellen):
        aus[:, i * ALB_B:(i + 1) * ALB_B] = nacht(z, *ALB_ORT)
    # Fernseher: dieselbe Szene, klein, kaltes Bild mit Zeilen, auf die schräge Scheibe gezogen
    x0, y0 = min(e[0] for e in TV_ECKEN), min(e[1] for e in TV_ECKEN)
    tw, th = max(e[0] for e in TV_ECKEN) - x0, max(e[1] for e in TV_ECKEN) - y0
    tv = np.zeros((th, tw * n, 4), np.uint8)
    for i, z in enumerate(zellen):
        a = TV_AUSSCHNITT
        bild = np.asarray(Image.fromarray(z[a[1]:a[3], a[0]:a[2]]).resize((tw, th), Image.LANCZOS)).astype(float)
        bild = bild * np.array([0.80, 1.0, 1.22]) + np.array([12, 22, 34])
        bild[1::3] *= 0.84
        for x in range(tw):
            k = x / (tw - 1)
            oben = TV_ECKEN[0][1] * (1 - k) + TV_ECKEN[1][1] * k - y0
            unten = TV_ECKEN[3][1] * (1 - k) + TV_ECKEN[2][1] * k - y0
            for y in range(int(round(oben)), int(round(unten))):
                v = int((y - oben) / (unten - oben) * (th - 1))
                tv[y, i * tw + x] = (*np.clip(bild[max(0, v), x], 0, 255).astype(int), 255)
        for x, y in ((0, 1), (1, 1), (0, 2), (tw - 1, 0), (tw - 1, 1), (tw - 2, 0)):  # runde Ecken
            tv[y, i * tw + x, 3] = 0
    Image.fromarray(raum).save(ZIEL / "w4_albtraum_raum.png")
    Image.fromarray(aus).save(ZIEL / "w4_albtraum_max.png")
    Image.fromarray(tv).save(ZIEL / "w4_albtraum_tv.png")
    print(f"Albtraum: {n} Bilder, Fernseher {tw} x {th} bei ({x0}, {y0})")


def palette_von(fig):
    b = np.asarray(Image.open(G / f"figuren/{fig}.png").convert("RGBA")).reshape(-1, 4)
    b = b[b[:, 3] > 0][:, :3]
    f, z = np.unique(b, axis=0, return_counts=True)
    return f[np.argsort(-z)][:40].astype(float)


def sturz():
    s = np.asarray(Image.open(Q / "sturz_max.png").convert("RGBA")).copy()
    s[s[..., 3] < 128] = 0
    s[s[..., 3] > 0, 3] = 255
    r, g, b = (s[..., k].astype(int) for k in range(3))
    s[(b > 150) & (r < 90) & (g > 90) & (np.arange(128)[:, None] > 100)] = 0  # gemalte Wasserspritzer am Schuh
    pal = np.vstack([palette_von("max"), [[255, 255, 255], [234, 236, 244], [192, 203, 220]]])
    m = s[..., 3] > 0
    px = s[m][:, :3].astype(float)
    d = ((px[:, None] - pal[None]) ** 2 * np.array([0.9, 1.6, 0.8])).sum(-1)
    s[m, :3] = pal[d.argmin(1)].astype(np.uint8)
    Image.fromarray(s).save(ZIEL / "w4_sturz_max.png")
    print("Sturz Max:", s.shape[1] // 128, "Bilder")

    # Pixel: Stand, Schreck, Sprung, kopfüber (vorhandene Bilder, so klein wie Max auf dem Laufsteg)
    d = json.loads((R / "game/daten/figuren/pixel.json").read_text(encoding="utf-8"))
    w, h = d["bild"]
    sp = d["spalten"]
    blatt = Image.open(G / "figuren/pixel.png").convert("RGBA")
    pal = palette_von("pixel")
    aus = Image.new("RGBA", (96 * 6, 64))
    for k, (name, i) in enumerate([("idle", 0), ("vom_schrank_fallen", 4), ("vom_schrank_fallen", 6),
                                   ("springen", 10), ("springen", 13), ("springen", 15)]):
        q = d["animationen"][name]["von"] + i
        z = blatt.crop((q % sp * w, q // sp * h, q % sp * w + w, q // sp * h + h))
        z = np.asarray(z.resize((round(w * 0.58), round(h * 0.58)), Image.LANCZOS)).copy()
        z[z[..., 3] < 128] = 0
        z[z[..., 3] > 0, 3] = 255
        m = z[..., 3] > 0
        px = z[m][:, :3].astype(float)
        z[m, :3] = pal[((px[:, None] - pal[None]) ** 2).sum(-1).argmin(1)].astype(np.uint8)
        c = Image.fromarray(z)
        aus.paste(c, (k * 96 + 48 - c.width // 2, 64 - c.height))
    aus.save(ZIEL / "w4_sturz_pixel.png")

    # Bottich: in w4_deckel.png wandert er je Bild ein Stück nach rechts; hier steht er fest
    dk = np.asarray(Image.open(Q / "w4_deckel.png").convert("RGBA"))
    bw, bh, versatz = 106, dk.shape[0], (0, 5, 9, 13, 17, 21)
    aus = np.zeros((bh, 128 * 7, 4), np.uint8)
    for i, v in enumerate(versatz):
        aus[:, i * 128 + v:i * 128 + v + bw] = dk[:, i * bw:(i + 1) * bw][:, :128 - v]
    vorn = aus[:, 5 * 128:6 * 128].copy()  # alles hinter dem vorderen Innenrand weg
    yy, xx = np.mgrid[0:bh, 0:128].astype(float)
    k = np.clip(1 - ((xx - 62) / 35.0) ** 2, 0, None)
    vorn[yy < 133 + 9.5 * np.sqrt(k)] = 0
    aus[:, 6 * 128:] = vorn
    Image.fromarray(aus).save(ZIEL / "w4_bottich.png")


if __name__ == "__main__":
    albtraum()
    sturz()
