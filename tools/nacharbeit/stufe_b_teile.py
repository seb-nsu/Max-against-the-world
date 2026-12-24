"""Stufe B der Animations-Vollprüfung (24.12.2026): abgeschnittene Teile am Zellrand und innen.

Liste: /mnt/project-files/animationsfunde-2026-12-24/stufe-b/kosten-stufe-b.md (Zeilen „Zelle erweitern“).
Die Zelle wird links und rechts gleich breit (bzw. nur oben) erweitert; da die Figur unten mittig verankert
ist (CQFigur: offset = -Höhe/2, centered), bleibt sie im Raum, wo sie war. Das fehlende Stück hat PixelLab
inpaint_image_pro_flash (96 x 96, 5 Gen. je Bild) gezeichnet; die Ausschnitte liegen in
quellen/stufe_b_teile/<figur>__<bewegung>__<bild>.png und werden an (x, y) der erweiterten Zelle eingesetzt.
Wiederholbar: erweitert nur, solange die Zelle kleiner als ZELLE ist.

    python3 tools/nacharbeit/stufe_b_teile.py [figur ...]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
Q = Path(__file__).resolve().parent / "quellen" / "stufe_b_teile"

# Zellgröße nach dem Erweitern (Breite, Höhe)
ZELLE = {
    "huhn": (64, 64),               # springen: Beine und Flügel brauchen Platz (vor pixellab_funde.py laufen lassen)
    "aegypter": (130, 191),         # klatschen: rechte Hand in Bild 1 am Rand gekappt (7 Punkte)
    "grimmzahn": (170, 160),        # protest: Schild in Bild 2 rechts gekappt
    "hieron": (164, 211),           # ungeduld: Zeigefinger in Bild 4 gekappt
    "toadi": (100, 110),            # keuchen: Hutkrempe rechts in allen Bildern gekappt
    "pixel": (164, 115),            # vom_schrank_fallen: Ohren in 4–6 oben gekappt
    "schreiber": (144, 149),        # reden_pose: redende Hand reicht über den alten Rand
    "super_siegfried": (192, 224),  # zurueckschweben: Umhang links in Bild 1 gekappt
}

# (Figur, Bewegung, Bild, x, y in der erweiterten Zelle)
TEILE = [
    ("aegypter", "klatschen", 1, 34, 0),
    ("grimmzahn", "protest", 2, 74, 0),
    ("toadi", "keuchen", 0, 4, 0),
    ("toadi", "keuchen", 1, 4, 0),
    ("toadi", "keuchen", 2, 4, 0),
    ("toadi", "keuchen", 3, 4, 0),
    ("pixel", "vom_schrank_fallen", 4, 30, 0),
    ("pixel", "vom_schrank_fallen", 5, 29, 0),
    ("pixel", "vom_schrank_fallen", 6, 25, 0),
    # innen gerade abgeschnitten (Zelle bleibt): Schirm, Glatze, Kinn/Kragen und Hühnerkamm, Fuß
    ("frau_regenschirm", "schimpfen", 13, 93, 41),
    ("frau_regenschirm", "schimpfen", 14, 93, 113),
    ("frau_regenschirm", "schimpfen", 22, 93, 113),
    ("frau_regenschirm", "schimpfen", 23, 93, 80),
    ("gollo", "ringschachtel", 3, 53, 0),
    ("gollo", "ringschachtel", 4, 53, 0),
]


def erweitern(fig: str) -> None:
    jp = R / f"game/daten/figuren/{fig}.json"
    pp = R / f"game/grafik/figuren/{fig}.png"
    d = json.loads(jp.read_text(encoding="utf-8"))
    W, H = d["bild"]
    Wn, Hn = ZELLE.get(fig, (W, H))
    im = np.array(Image.open(pp).convert("RGBA"))
    sp = int(d.get("spalten", im.shape[1] // W))
    n = max(a["von"] + a["bilder"] for a in d["animationen"].values())
    if (W, H) != (Wn, Hn):
        assert Wn >= W and Hn >= H and (Wn - W) % 2 == 0, (fig, W, H)
        zeilen = (n + sp - 1) // sp
        neu = np.zeros((zeilen * Hn, sp * Wn, 4), np.uint8)
        dx, dy = (Wn - W) // 2, Hn - H
        for k in range(n):
            r, c = divmod(k, sp)
            neu[r * Hn + dy:(r + 1) * Hn, c * Wn + dx:c * Wn + dx + W] = im[r * H:(r + 1) * H, c * W:(c + 1) * W]
        im = neu
        d["bild"] = [Wn, Hn]
        jp.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for f, an, i, x, y in TEILE:
        if f != fig:
            continue
        t = np.array(Image.open(Q / f"{f}__{an}__{i}.png").convert("RGBA"))
        r, c = divmod(d["animationen"][an]["von"] + i, sp)
        im[r * Hn + y:r * Hn + y + t.shape[0], c * Wn + x:c * Wn + x + t.shape[1]] = t
    Image.fromarray(im).save(pp)
    print("ok", fig, Wn, Hn)


if __name__ == "__main__":
    for fig in sys.argv[1:] or sorted({t[0] for t in TEILE} | set(ZELLE)):
        erweitern(fig)
